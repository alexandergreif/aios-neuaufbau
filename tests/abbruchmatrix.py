"""Optional REQ-06/07 sweeps. Use testprofil.sh --abbruchmatrix or --ruecknahmematrix."""

import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time
from unittest.mock import patch

from test_package_operations import PackageOperationTests, PACKAGE, betrieb, einrichtungsstatus

# No failpoint in the installer itself. Stop immediately after the Nth exclusive move.
CHILD = """
import os, sys
from pathlib import Path
sys.path.insert(0, "scripts")
import build_package, package_operations, safe_files
source, config, home, action, limit = sys.argv[1:]
build_package.PACKAGE = Path(source)
move = safe_files.exclusive_move_at
moves = 0

def stop(*args, **kwargs):
    global moves
    result = move(*args, **kwargs)
    moves += 1
    if moves == int(limit):
        os._exit(73)
    return result

safe_files.exclusive_move_at = stop
if action == "rollback":
    plan = package_operations.recovery_plan(Path(config), Path(home), rollback=True)
else:
    plan = package_operations.plan(action, Path(config), Path(home))
package_operations.execute(plan, Path(config), Path(home))
"""


def snapshot(case):
    """Include the register. Exclude only the intentionally retained technical evidence."""
    records = {}
    for path in case.home.rglob("*"):
        if case.state_dir in path.parents and path != case.state_dir / "bestand.json":
            continue
        info = path.lstat()
        if path.is_symlink():
            content = os.readlink(path)
        elif stat.S_ISREG(info.st_mode):
            content = hashlib.sha256(path.read_bytes()).digest()
        else:
            continue
        records[path.relative_to(case.home)] = content, info.st_dev, info.st_ino, info.st_mode
    return records


def seed(action):
    case = PackageOperationTests()
    case.setUp()
    if action != "install":
        case.install()
        if action == "update":
            case.changed_source()
    return case


def count_moves(action, reverse):
    case = seed(action)
    try:
        if reverse:
            case.run_operation(action)
        with patch.object(betrieb.sicher, "exclusive_move_at", wraps=betrieb.sicher.exclusive_move_at) as move:
            if reverse:
                plan = betrieb.recovery_plan(case.config_path, case.home, rollback=True)
                betrieb.execute(plan, case.config_path, case.home)
            else:
                case.run_operation(action)
        case.assertGreater(move.call_count, 0)
        return move.call_count
    finally:
        case.doCleanups()


def interrupt_and_check(action, index, reverse):
    case = seed(action)
    try:
        before = snapshot(case)
        expected = case.plan(action)["new"]
        if reverse:
            case.run_operation(action)
            case.assertNotEqual(snapshot(case), before)
            case.assert_private_unchanged()
        process = subprocess.run(
            [sys.executable, "-B", "-c", CHILD, str(case.source), str(case.config_path),
             str(case.home), "rollback" if reverse else action, str(index)], cwd=PACKAGE, stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, timeout=90)
        case.assertEqual(process.returncode, 73)
        case.assert_private_unchanged()
        # A plain resume during rollback must keep moving backward.
        for rollback in ((False,) if reverse else (False, True)):
            plan = betrieb.recovery_plan(case.config_path, case.home, rollback=rollback)
            case.assertEqual(plan["direction"], "backward" if reverse or rollback else "forward")
            betrieb.execute(plan, case.config_path, case.home)
            case.assert_private_unchanged()
            if not reverse and not rollback:
                actual = json.loads((case.state_dir / "bestand.json").read_bytes())
                case.assertEqual(actual, expected)
                status = einrichtungsstatus.inspect(case.config_path, case.home)
                case.assertEqual(status["status"], "uninstalled" if action == "uninstall" else "present")
        case.assertEqual(snapshot(case), before)
        journal = json.loads((case.state_dir / "operation.json").read_bytes())
        case.assertEqual((journal["direction"], journal["status"]), ("backward", "rolled_back"))
    finally:
        case.doCleanups()


def main():
    if Path.home().resolve() != PACKAGE.parent / "home" or not PACKAGE.parent.name.startswith("aios-step3-"):
        raise SystemExit("Use the isolated testprofil.sh runner")
    reverse = sys.argv[1:] == ["--ruecknahmematrix"]
    if not reverse and sys.argv[1:] != ["--abbruchmatrix"]:
        raise SystemExit("Choose --abbruchmatrix or --ruecknahmematrix")
    start = time.monotonic()
    print("REQ-06 / REQ-07", sys.platform, sys.version.split()[0], flush=True)
    total = 0
    for action in ("install", "update", "uninstall"):
        count = count_moves(action, reverse)
        for index in range(1, count + 1):
            try:
                interrupt_and_check(action, index, reverse)
            except Exception:
                print(f"{action} failed after move {index}/{count}", flush=True)
                raise
        total += count
        outcome = ("exit 73 during rollback, resume backward, rolled_back" if reverse
                   else "exit 73, resume, rollback")
        print(f"{action}  {count}/{count}  {outcome}, original files and register OK", flush=True)
    print(f"OK  {total}  {time.monotonic() - start:.3f}s", flush=True)


if __name__ == "__main__":
    main()
