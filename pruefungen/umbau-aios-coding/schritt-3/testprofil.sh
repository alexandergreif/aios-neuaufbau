#!/bin/sh
# Run only this checkout's file-level tests. No installation in the caller's home.
set -eu
umask 077
cd -P "$(dirname "$0")/../../.."
exec python3 -I -B -S - "$@" <<'PYTHON'
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile

if sys.version_info < (3, 9):
    raise SystemExit("Python 3.9 or later required")
matrices = ("--abbruchmatrix", "--ruecknahmematrix")
if len(sys.argv) > 2 or (len(sys.argv) == 2 and sys.argv[1].startswith("-") and sys.argv[1] not in matrices):
    raise SystemExit("Usage: testprofil.sh [unittest-name-substring | --abbruchmatrix | --ruecknahmematrix]")
root = Path.cwd()
sys.path.insert(0, str(root / "scripts"))
from package_rules import allowed_source


def boundary(directory, names):
    ignored = []
    for name in names:
        source = Path(directory) / name
        info = source.lstat()
        if name in (".DS_Store", "__pycache__"):
            ignored.append(name)
            continue
        if not (stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode) and info.st_nlink == 1):
            raise SystemExit("Unexpected file type in the test sources")
        path = source.relative_to(root)
        core = len(path.parts) > 2 and path.parts[:2] == ("module", "kern")
        local = Path(*path.parts[2:]) if core else path
        if not allowed_source(local.as_posix(), directory=stat.S_ISDIR(info.st_mode), core=core):
            raise SystemExit("Refusing private files in the test sources")
    return ignored


with tempfile.TemporaryDirectory(prefix="aios-step3-", dir=Path("/tmp").resolve()) as tmp:
    work = Path(tmp)
    home, scratch, source = (work / key for key in ("home", "tmp", "source"))
    for path in (home, scratch, source):
        path.mkdir(mode=0o700)
    for name in ("scripts", "tests", "module"):
        if (root / name).is_symlink():
            raise SystemExit("Unexpected source link")
        shutil.copytree(root / name, source / name, ignore=boundary)
    boundary(root, ["install.sh"])
    shutil.copyfile(root / "install.sh", source / "install.sh")
    env = {"HOME": str(home), "TMPDIR": str(scratch), "PATH": os.pathsep.join(
               [str(Path(sys.executable).parent), "/usr/bin", "/bin", "/usr/sbin", "/sbin"]),
           "PYTHONUTF8": "1", "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1",
           "GIT_OPTIONAL_LOCKS": "0", "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": "/dev/null",
           "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"}
    env["GIT_DIR"] = subprocess.check_output(
        ["git", "rev-parse", "--absolute-git-dir"], env=env, text=True).strip()
    prefix = []
    if sys.platform == "darwin":
        # No client reads or network, writes restricted to this temporary directory.
        protected = (".claude", ".agents", ".codex", "aios-runtime", "aios-profile", "Library/LaunchAgents")
        paths = " ".join("(subpath " + json.dumps(str(Path.home() / name), ensure_ascii=False) + ")"
                         for name in protected)
        profile = (f'(version 1)(allow default)(deny network*)(deny file-write*)'
                   f'(allow file-write* (subpath "{work}") (literal "/dev/null") (literal "/dev/tty"))'
                   f'(deny file-read* {paths})')
        prefix = ["/usr/bin/sandbox-exec", "-p", profile]
    elif not sys.platform.startswith("linux"):
        raise SystemExit("Unsupported test host")
    for revision in ("48dc0d002724b85aee7cb9f2d4af82353fd9ef47", "e9c9133454ab8bd109e4645db384cb6abba3a048"):
        subprocess.run(prefix + ["git", "cat-file", "-e", revision + "^{commit}"],
                       cwd=source, env=env, check=True)
    tests = [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"]
    if len(sys.argv) == 2 and sys.argv[1] in matrices:
        tests = [sys.executable, "-B", "tests/abbruchmatrix.py", sys.argv[1]]
    elif len(sys.argv) == 2:
        tests += ["-k", sys.argv[1]]
    print("Isolated profile. Only synthetic modules and local history.", flush=True)
    raise SystemExit(subprocess.run(prefix + tests, cwd=source, env=env).returncode)
PYTHON
