"""Project layout, matching, secure writes and the portable Git fingerprint."""
from functools import lru_cache
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import stat

MODULE = Path(__file__).resolve().parents[1]
DEFAULT = json.loads((MODULE / "config/classes.json").read_bytes())
PLAN = ".aios/PLAN.md"
NOTES = {"de": ".aios/NOTIZEN.md", "en": ".aios/NOTES.md"}
CONFIG = ".aios/config.json"
CLASSES = ("code", "build", "test", "contract")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON field: " + key)
        result[key] = value
    return result


def relative(path):
    require(isinstance(path, str) and path and "\\" not in path and
            not any(c in path for c in "\x00\r\n") and
            all(x and x not in (".", "..") and x.casefold() != ".git" for x in path.split("/")),
            "Unsafe project path")
    return path


def local(root, path):
    """AIOS inputs must not cross a link or silently redirect to a linked file."""
    current = root
    for part in relative(path).split("/"):
        current = current / part
        require(not current.is_symlink(), "Unexpected symbolic link: " + path)
    return current


def put(root, path, data, *, new=False):
    """Only replace regular, single-link files. Keep writes in an open directory."""
    parts = relative(path).split("/")
    flags = os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY
    fd = os.open(root, flags)
    tmp = ".aios-" + secrets.token_hex(12)
    created = False
    try:
        for directory in parts[:-1]:
            try:
                os.mkdir(directory, 0o700, dir_fd=fd)
            except FileExistsError:
                pass
            child = os.open(directory, flags, dir_fd=fd)
            os.close(fd)
            fd = child
        name = parts[-1]
        mode = 0o600
        try:
            old = os.stat(name, dir_fd=fd, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            require(not new and stat.S_ISREG(old.st_mode) and old.st_nlink == 1, "Unsafe target: " + path)
            mode = stat.S_IMODE(old.st_mode) & 0o777
        handle = os.open(tmp, os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_WRONLY, 0o600, dir_fd=fd)
        created = True
        with os.fdopen(handle, "wb") as stream:
            stream.write(data if isinstance(data, bytes) else data.encode("utf-8"))
            os.fchmod(handle, mode)
        if new:
            os.link(tmp, name, src_dir_fd=fd, dst_dir_fd=fd, follow_symlinks=False)
        else:
            os.replace(tmp, name, src_dir_fd=fd, dst_dir_fd=fd)
            created = False
    finally:
        if created:
            os.unlink(tmp, dir_fd=fd)
        os.close(fd)


@lru_cache(maxsize=512)
def glob(pattern):
    """Git-style path components. A double star can also match zero folders."""
    relative(pattern)
    pieces = []
    for part in pattern.split("/"):
        if part == "**":
            pieces.append("(?:[^/]+/)*")
        else:
            pieces.append(re.escape(part).replace(r"\*", "[^/]*").replace(r"\?", "[^/]") + "/")
    return re.compile("".join(pieces)).fullmatch


def rules(groups):
    require(isinstance(groups, dict), "Expected an object for paths")
    for group, patterns in groups.items():
        require(group in set(DEFAULT["paths"]) | {"code"} and isinstance(patterns, list),
                "Unknown class or invalid pattern list: " + group)
        for pattern in patterns:
            require(isinstance(pattern, str), "Path pattern must be text")
            yield group, glob(pattern)


class Layout:
    def __init__(self, view, language):
        self.language = language
        raw = view.read(CONFIG)
        self.config = view.files[CONFIG][1] if raw is not None else "default"
        data = {} if raw is None else json.loads(raw, object_pairs_hook=unique)
        require(isinstance(data, dict), "Invalid project configuration")
        options = data.get("aios-coding", {})
        require(isinstance(options, dict) and set(options) <= {"paths", "contracts", "evidence"},
                "Invalid aios-coding settings")
        self.contracts = relative(options.get("contracts", DEFAULT["contracts"]))
        self.evidence = relative(options.get("evidence", DEFAULT["evidence"][language]))
        protected = DEFAULT["paths"]["work"] + ["prototyp"]
        for directory in (self.contracts, self.evidence):
            require(not any(inside(directory, p) or inside(p, directory) for p in protected)
                    and not set("*?[]").intersection(directory), "Overlapping project directory")
        require(not inside(self.contracts, self.evidence) and not inside(self.evidence, self.contracts),
                "Overlapping evidence and contract directories")
        self.patterns = list(rules(options.get("paths", {}))) + list(rules(DEFAULT["paths"]))

    def classify(self, path):
        if inside(path, self.evidence):
            return "evidence"
        if inside(path, self.contracts):
            return "contract"
        for group, match in self.patterns:
            if match(path + "/"):
                return group
        return "code"

    def proof(self, leaf):
        return self.evidence + "/" + relative(leaf)


def inside(path, folder):
    return path == folder or path.startswith(folder + "/")


def combined(values):
    total = "".join(f"{key} {values[key][7:]}\n" for key in CLASSES)
    return "sha256:" + hashlib.sha256(total.encode("ascii")).hexdigest()


def fingerprint(view, layout):
    digests = {key: hashlib.sha256() for key in CLASSES}
    for path in sorted(view.files, key=os.fsencode):
        group = layout.classify(path)
        if group in digests:
            mode, oid = view.files[path]
            digests[group].update(f"{mode} {oid}\t".encode() + os.fsencode(path) + b"\0")
    values = {key: "sha256:" + digest.hexdigest() for key, digest in digests.items()}
    values["total"] = combined(values)
    return values


def changes(old, new):
    return sorted(path for path in old.files.keys() | new.files.keys()
                  if old.files.get(path) != new.files.get(path))


def changed_code(old, new, before, after):
    return [p for p in changes(old, new)
            if (p in old.files and before.classify(p) == "code")
            or (p in new.files and after.classify(p) == "code")]
