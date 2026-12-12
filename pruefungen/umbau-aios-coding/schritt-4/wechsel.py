"""Replay a real step 3 upgrade on macOS, with synthetic user data and no network."""

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clients import PYTHON, ROOT, ClientFixture, check, copy_source

BASE = "38fa7cd6f6bcc96c28e09aad004b1e3ee5dc68c1"
MODULE = ("--module", "aios-coding")
AGENTS = (".claude/agents/reviewer.md", ".codex/agents/reviewer.toml")
SETTINGS = (".claude/settings.json", ".codex/hooks.json")


def snapshot(root):
    """Compare modes, contents and literal link targets without dereferencing links."""
    result = {}
    for path in sorted(root.rglob("*")):
        name = path.relative_to(root).as_posix()
        if path.is_symlink():
            result[name] = ["link", os.readlink(path)]
        elif path.is_file():
            result[name] = [stat.S_IMODE(path.stat().st_mode), hashlib.sha256(path.read_bytes()).hexdigest()]
    return result


def signature(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def previous(fx, src):
    """Read only local historical blobs that also have admitted paths in the source copy."""
    def git(*args):
        env = dict(fx.env, GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                   GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="")
        return subprocess.check_output(["git", "--no-optional-locks", *args], env=env, cwd=ROOT, timeout=30)

    current = snapshot(src)
    entries = git("ls-tree", "-rz", BASE, "--", "install.sh", "scripts/", "module/kern/")
    before = {}
    for row in entries.rstrip(b"\0").split(b"\0"):
        header, name = row.decode("utf-8").split("\t", 1)
        mode, kind, oid = header.split()
        check(kind == "blob" and mode in ("100644", "100755") and name in current, "Unexpected historical source")
        before[name] = (oid, int(mode[-3:], 8))
    additions = set(current) - before.keys()
    check({n for n in additions if not n.startswith("module/aios-coding/")} ==
          {"module/kern/tools/skill_builder.py"}, "Unexpected changes to installer inputs")
    parked = fx.root / "parked"
    parked.mkdir()
    new_files = ("module/aios-coding", "module/kern/tools/skill_builder.py")
    for name in new_files:
        (src / name).rename(parked / Path(name).name)
    saved = {}
    for name, (oid, mode) in before.items():
        path = src / name
        blob = git("cat-file", "blob", oid)
        if path.read_bytes() != blob or current[name][0] != mode:
            saved[path] = (path.read_bytes(), current[name][0])
            path.write_bytes(blob)
            path.chmod(mode)
    check(set(snapshot(src)) == set(before), "Historical source incomplete")

    def restore():
        for path, (data, mode) in saved.items():
            path.write_bytes(data)
            path.chmod(mode)
        for name in new_files:
            (parked / Path(name).name).rename(src / name)
        check(snapshot(src) == current, "Current source differs from the original copy")

    return len(before), restore


def run(fx, language):
    home = fx.home
    src = copy_source(fx)
    count, switch = previous(fx, src)
    config = home / "profile" / ("pfade.json" if language == "de" else "paths.json")
    config.parent.mkdir()
    config.write_text(json.dumps({
        "schema_version": 1, "confirmed": True, "language": language, "clients": ["codex", "claude-code"],
        "paths": {"source": str(src), "profile": "~/profile", "runtime": "~/runtime",
                  "output": "~/output", "coding_roots": ["~/projects"], "customer_roots": []}}))
    state = config.parent / ("zustand" if language == "de" else "state") / "bestand.json"
    files = ("profile/profil.md", "profile/projekte.md", "projects/demo/.aios/PLAN.md",
             "projects/demo/main.py", ".agents/skills/foreign/SKILL.md", "output/result.md")
    for name in files:
        path = home / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("unchanged " + name + "\n")
    protected = {p: p.read_bytes() for p in (config, *(home / n for n in files))}
    runtime = home / "runtime"
    core = runtime / "modules/kern"

    def operate(command, *args, apply=True, ok=True):
        argv = [PYTHON, "-BS", src / "scripts" / (command + ".py"), "--config", config, "--home", home, *args]
        if apply:
            argv.append("--apply")
        result = fx.local(argv, input="yes\n" if apply else "")
        check(result.returncode == (0 if ok else 1), f"{language} {command}: {result.stderr[-240:]}")
        check(all(p.read_bytes() == v for p, v in protected.items()), "Protected data changed")
        return result.stdout + result.stderr

    def present(names, expected):
        for name in names:
            path = home / name
            check(path.is_file() if expected else not os.path.lexists(path), "Unexpected client state: " + name)

    operate("install")
    old_registry, old_runtime, old_core = state.read_bytes(), snapshot(runtime), snapshot(core)
    print(language, "former inputs", count, "core", len(old_core), signature(old_core), flush=True)
    present(AGENTS + SETTINGS, False)
    switch()
    before = snapshot(home)
    operate("update", *MODULE, apply=False)
    check(snapshot(home) == before, "Preview changed home")
    operate("update", *MODULE)
    present(AGENTS, True)
    present(SETTINGS, False)
    new_core = snapshot(core)
    changed = {k for k in new_core.keys() | old_core.keys() if new_core.get(k) != old_core.get(k)}
    check(changed == {"modul.json", "tools/skill_builder.py", f"{language}/skills/precommit-review/SKILL.md",
                      f"{language}/skills/skill-builder/SKILL.md"}, "Unexpected core changes")
    print(language, "upgraded core", len(new_core), signature(new_core), sorted(changed), flush=True)
    operate("recover", "--rollback")
    check(old_registry == state.read_bytes() and snapshot(runtime) == old_runtime, "Upgrade rollback failed")
    present(AGENTS + SETTINGS, False)
    print(language, "rollback to former runtime and registry OK", flush=True)

    operate("update", *MODULE)
    check(snapshot(core) == new_core, "Different core after second upgrade")
    for name in ("implementation-gate", "commit-gate"):
        operate("activate", *MODULE, "--entry", "hooks/" + name)
    present(AGENTS + SETTINGS, True)
    for name in AGENTS:
        target = home / name
        original = target.read_bytes()
        target.write_bytes(original + b"\n# modified locally\n")
        for command in ("update", "uninstall"):
            before = snapshot(home)
            error = operate(command, *MODULE, ok=False)
            check(snapshot(home) == before and "reviewer." in error, "Agent conflict did not protect the installation")
        target.write_bytes(original)
        operate("recover", "--adopt-restored", target)

    active, registry = snapshot(runtime), state.read_bytes()
    client_files = {home / n: (home / n).read_bytes() for n in AGENTS + SETTINGS}
    operate("uninstall", *MODULE)
    check(snapshot(core) == new_core, "Module removal damaged the new core")
    present(AGENTS + SETTINGS, False)
    operate("recover", "--rollback")
    check(registry == state.read_bytes() and active == snapshot(runtime), "Removal rollback failed")
    check(all(p.read_bytes() == v for p, v in client_files.items()), "Rollback changed the agent or hook files")
    operate("uninstall", *MODULE)
    present(AGENTS + SETTINGS, False)
    check(snapshot(core) == new_core and not (runtime / "modules/aios-coding").exists(), "Second removal failed")
    print(language, "PASS. Both modified agents block update and uninstall. Removal, rollback and second removal OK.",
          len(protected), "protected fixtures unchanged", flush=True)


if __name__ == "__main__":
    for lang in ("de", "en"):
        with ClientFixture(claude_cli=PYTHON, codex_cli=PYTHON) as profile:
            run(profile, lang)
