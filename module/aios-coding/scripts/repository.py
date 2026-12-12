"""Read the three Git views without staging, checking out, or running project scripts."""
from functools import cached_property
import hashlib
import os
from pathlib import Path
import re
import stat
import subprocess

from paths import PLAN, NOTES, Layout, fingerprint, local, require
import plan

WORK = "work"
INDEX = "index"
EMPTY = ""
OID = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})\Z")


class NoProject(ValueError):
    pass


def invoke(root, args, data=None, allowed=(0,), *, status=False):
    # Do not let the calling process redirect these queries to another worktree
    # or index. Do not fetch missing objects, invoke fsmonitor, or refresh the index.
    # Keep the profile's actual attributes and normalization rules. Replacing
    # these with defaults would make hash-object disagree with git add.
    settings = {"GIT_CONFIG_GLOBAL", "GIT_CONFIG_SYSTEM", "GIT_CONFIG_NOSYSTEM", "GIT_ATTR_NOSYSTEM"}
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") or k in settings}
    env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1",
               GIT_TERMINAL_PROMPT="0",
               GIT_ALLOW_PROTOCOL="", LC_ALL="C")
    result = subprocess.run(["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=" + os.devnull,
                             *args], cwd=root, env=env, input=data or b"", capture_output=True, timeout=30)
    if result.returncode not in allowed:
        raise ValueError(f"Git {args[0]} failed ({result.returncode})")
    return result.returncode if status else result.stdout


def records(data):
    return data.removesuffix(b"\0").split(b"\0") if data else []


def entries(raw, *, index=False):
    for line in records(raw):
        header, name = line.split(b"\t", 1)
        mode, middle, last = header.decode("ascii").split()
        if index:
            require(last == "0", "Unmerged index: " + os.fsdecode(name))
        oid = middle if index else last
        require(OID.fullmatch(oid) and int(oid, 16), "Invalid object in Git index")
        yield os.fsdecode(name), (mode, oid)


class Repository:
    def __init__(self, root=None):
        here = Path(root or os.getcwd()).resolve(strict=True)
        top = invoke(here, ["rev-parse", "--show-toplevel"], allowed=(0, 128))
        if not top:
            raise NoProject("Git working tree required")
        self.root = Path(os.fsdecode(top.removesuffix(b"\n"))).resolve(strict=True)
        self.head = self.git("rev-parse", "--verify", "--quiet", "HEAD", allowed=(0, 1)).decode().strip()
        require(not self.head or OID.fullmatch(self.head), "Invalid HEAD")
        self.warnings = []
        self._views = {}
        self._blobs = {}
        self._parents = {}
        self._ancestry = {}

    def git(self, *args, **kwargs):
        return invoke(self.root, args, **kwargs)

    def commit_id(self, name):
        if not name:
            return ""
        require(re.fullmatch(r"[a-f0-9]{4,64}", name), "Invalid base")
        oid = self.git("rev-parse", "--verify", "--quiet", name + "^{commit}",
                       allowed=(0, 1, 128)).decode().strip()
        return oid if OID.fullmatch(oid) and oid.startswith(name) else ""

    def parents(self, oid):
        if not oid:
            return []
        if oid not in self._parents:
            require(OID.fullmatch(oid), "Invalid commit")
            data = self.git("rev-list", "--parents", "-1", oid).decode().split()
            # Shallow clones must not turn a missing parent into a first commit.
            if len(data) == 1 and self.git("rev-parse", "--is-shallow-repository").strip() == b"true":
                headers = self.git("cat-file", "commit", oid).split(b"\n\n", 1)[0].splitlines()
                require(not any(h.startswith(b"parent ") for h in headers), "Incomplete Git history")
            self._parents[oid] = data[1:]
        return self._parents[oid]

    def first(self, oid):
        return next(iter(self.parents(oid)), "")

    def ancestor(self, base, tip):
        if not base:
            return True
        if not tip:
            return False
        if (base, tip) not in self._ancestry:
            self._ancestry[base, tip] = base == tip or self.git(
                "merge-base", "--is-ancestor", base, tip, allowed=(0, 1), status=True) == 0
        return self._ancestry[base, tip]

    def view(self, ref=WORK):
        if ref not in self._views:
            self._views[ref] = View(self, ref)
        return self._views[ref]

    @property
    def work(self):
        return self.view()

    @property
    def index(self):
        return self.view(INDEX)

    @property
    def last(self):
        return self.view(self.head)

    def mode(self):
        # A normal non-coding invocation should not hash the entire project.
        for ref in (WORK, INDEX, self.head):
            raw = self.control(ref, PLAN)
            if raw is not None and plan.mode(raw.decode("utf-8", "replace")):
                return True
        return False

    def control(self, ref, path):
        if ref == WORK:
            file = local(self.root, path)
            if not file.exists():
                return None
            require(file.is_file(), "Expected a file: " + path)
            return file.read_bytes()
        if ref == INDEX:
            raw = self.git("ls-files", "-s", "-z", "--", path)
            entry = dict(entries(raw, index=True)).get(path)
        elif ref:
            entry = dict(entries(self.git("ls-tree", "-z", ref, "--", path))).get(path)
        else:
            return None
        if entry:
            require(entry[0].startswith("100"), "Expected a normal file: " + path)
            return self.blob(entry[1])
        return None

    def blob(self, oid):
        if oid not in self._blobs:
            self._blobs[oid] = self.git("cat-file", "blob", oid)
        return self._blobs[oid]

    def setting(self, key, default):
        output = self.git("config", "--type=bool", "--get", key, allowed=(0, 1))
        return output.strip() == b"true" if output else default

    def current_files(self):
        tracked = self.index.files
        raw = self.git("ls-files", "--cached", "--others", "--exclude-standard", "-z")
        names = {os.fsdecode(name).rstrip("/") for name in records(raw)}
        has_modes = self.setting("core.filemode", True)
        has_links = self.setting("core.symlinks", True)
        fmt = self.git("rev-parse", "--show-object-format").decode().strip()
        result, batch = {}, {}
        missing = set()
        for path in sorted(names):
            current = self.root / path
            # A tracked directory can be replaced by a symlink in the worktree.
            # Do not descend into its target, even to compute the fingerprint.
            parent = current.parent
            while parent != self.root:
                if parent.is_symlink() or parent in missing:
                    missing.add(current.parent)
                    break
                parent = parent.parent
            else:
                try:
                    info = current.lstat()
                except (FileNotFoundError, NotADirectoryError):
                    continue
                prev = tracked.get(path, ("", ""))[0]
                if stat.S_ISLNK(info.st_mode):
                    link = os.fsencode(os.readlink(current))
                    oid = hashlib.new(fmt, b"blob %d\0" % len(link) + link).hexdigest()
                    result[path] = ("120000", oid)
                elif stat.S_ISDIR(info.st_mode):
                    if (current / ".git").exists():
                        sub = Repository(current)
                        require(sub.root == current and sub.head, "Missing submodule commit: " + path)
                        # Do not let ignore=all, fsmonitor or an external clean filter
                        # decide whether a submodule's working tree is verified.
                        require(sub.work.files == sub.index.files == sub.last.files,
                                "Uncommitted submodule contents: " + path)
                        self.warnings.extend(path + ": " + note for note in sub.warnings)
                        result[path] = ("160000", sub.head)
                    elif prev == "160000":
                        raise ValueError("Unresolved submodule: " + path)
                else:
                    require(stat.S_ISREG(info.st_mode), "Unsupported file: " + path)
                    actual = "100755" if info.st_mode & stat.S_IXUSR else "100644"
                    mode = actual if has_modes else ("100755" if prev == "100755" else "100644")
                    if not has_links and prev == "120000":
                        mode = prev
                    if actual != mode:
                        self.warnings.append("Git mode differs: " + path)
                    batch[path] = mode
        names = list(batch)
        for offset in range(0, len(names), 128):
            chunk = names[offset:offset + 128]
            data = b"".join(os.fsencode(name) + b"\0" for name in chunk)
            attributes = records(self.git("check-attr", "-z", "--stdin", "filter", data=data))
            require(all(v in (b"unspecified", b"unset") for v in attributes[2::3]),
                    "External Git filters require separate verification")
            oids = self.git("hash-object", "--", *chunk).decode().split()
            raw_oids = self.git("hash-object", "--no-filters", "--", *chunk).decode().split()
            require(len(oids) == len(raw_oids) == len(chunk), "Incomplete Git fingerprint")
            for name, oid, raw_oid in zip(chunk, oids, raw_oids):
                if raw_oid != oid:
                    self.warnings.append("Git normalizes content: " + name)
                result[name] = (batch[name], oid)
        return result


class View:
    def __init__(self, repo, ref):
        self.repo = repo
        self.ref = ref

    @cached_property
    def files(self):
        if self.ref == WORK:
            return self.repo.current_files()
        if self.ref == INDEX:
            return dict(entries(self.repo.git("ls-files", "--stage", "-z"), index=True))
        if not self.ref:
            return {}
        require(OID.fullmatch(self.ref), "Expected commit ID")
        return dict(entries(self.repo.git("ls-tree", "-r", "-z", self.ref)))

    def read(self, path):
        if self.ref == WORK:
            return self.repo.control(WORK, path)
        entry = self.files.get(path)
        if entry is None:
            return None
        require(entry[0].startswith("100"), "Non-regular input: " + path)
        return self.repo.blob(entry[1])

    def text(self, path):
        return (self.read(path) or b"").decode("utf-8")

    @cached_property
    def language(self):
        langs = [key for key, path in NOTES.items() if self.read(path) is not None]
        require(len(langs) == 1, "Expected exactly one of NOTIZEN.md and NOTES.md")
        return langs[0]

    @cached_property
    def plan(self):
        args = (self.text(PLAN), self.text(NOTES[self.language]), self.language)
        parsed = plan.parse(*args, allow_empty_commands=self.ref == WORK)
        if not (parsed.command and parsed.per_requirement):
            step = parsed.active
            if not (step and step.kind == "setup" and not step.requirements and not self.repo.last.marked):
                return plan.parse(*args)
        return parsed

    @cached_property
    def marked(self):
        return plan.mode(self.text(PLAN))

    @cached_property
    def layout(self):
        source = self.repo.index if self.ref == WORK else self
        lang = "en" if self.read(NOTES["en"]) is not None else "de"
        return Layout(source, lang)

    @cached_property
    def fp(self):
        return fingerprint(self, self.layout)
