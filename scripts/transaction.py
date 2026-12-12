"""Replayable local file transactions.

An immutable plan binds each target to two *specific objects*. A move changes
which of three names holds each object (target, object, new). After a process
exit the three names, identities and contents determine the next safe move.
An absent target alone never proves that an uninstall step ran.
"""

import os
from pathlib import Path
import uuid

from operation_proof import ancestors, ensure, registry_step
import package_inventory as inventory
from package_inventory import fingerprint, token
import safe_files


def directory_id(path):
    fd = safe_files.directory(path)
    try:
        info = os.fstat(fd)
        return [info.st_dev, info.st_ino]
    finally:
        os.close(fd)


def check(path, item, expected):
    ensure(token(path) == expected, f"Conflict: foreign or changed object at {path}")
    if item is not None:
        ensure(expected is not None and expected[7] == 1, f"Missing or shared target: {path}")
        ensure(list(inventory.check_target(path, item)) == expected[:4] and token(path) == expected,
               f"Target changed during verification: {path}")
    else:
        ensure(expected is None, f"Unexpected occupied target: {path}")


def describe(step):
    current = token(step["path"])
    check(step["path"], step["before"], current)
    step["identity"] = current
    return step


def snapshot_target(step, folder):
    item = step["before"]
    path = Path(step["path"])
    check(path, item, step["identity"])
    if item and item["role"] != "client_link":
        data, file_id = inventory.read_snapshot(path, None)
        ensure(list(file_id) == step["identity"][:4] and inventory.digest(data) == item["sha256"],
               f"Changed original during backup: {path}")
        safe_files.exclusive_file(folder / "before", data)


def make_folder(folder):
    parent, name = safe_files.parent(folder, create=True)
    try:
        os.mkdir(name, 0o700, dir_fd=parent)
        os.fsync(parent)
        safe_files.assert_directory_at_path(folder.parent, parent)
    finally:
        os.close(parent)


def stage(step, folder, data):
    """All stages exist and are checked before the first change in the installation."""
    make_folder(folder)
    snapshot_target(step, folder)
    item = step["after"]
    if item:
        if item["role"] == "client_link":
            safe_files.exclusive_link(item["target"], folder / "new")
        else:
            ensure(data is not None and inventory.digest(data) == item["sha256"], "Missing or inconsistent payload")
            safe_files.exclusive_file(folder / "new", data)
    prepared = token(folder / "new")
    check(folder / "new", item, prepared)
    return prepared


def describe_directories(steps, output):
    result = {}
    for key in sorted(ancestors(steps, output)):
        try:
            result[key] = directory_id(key)
        except FileNotFoundError:
            result[key] = None
    return result


def backup(planned):
    state_dir = planned["state_dir"]
    ident = str(uuid.uuid4())
    base = state_dir / "sicherungen" / ident
    make_folder(base)
    proposed = inventory.encoded(planned["new"])
    original = planned["state_snapshot"][0] if planned["state_snapshot"] else None
    for key, name in (("state_snapshot", "bestand.json"), ("operation_snapshot", "operation.json"),
                      ("history_snapshot", "installation.json")):
        if planned[key] is not None:
            safe_files.exclusive_file(base / name, planned[key][0])
    safe_files.exclusive_file(base / "next.json", proposed)
    changes = [*planned["steps"], describe(registry_step(state_dir, original, proposed))]
    identities = []
    records = []
    state_device = directory_id(base)[0]
    for index, step in enumerate(changes):
        path = step["path"]
        original_id = step["identity"]
        if step["kind"] == "keep":
            prepared = original_id
        else:
            parent = Path(path).parent
            while True:
                try:
                    device = directory_id(parent)[0]
                    break
                except FileNotFoundError:
                    parent = parent.parent
            ensure(device == state_device, "Protected moves require the profile and targets on the same filesystem")
            data = proposed if index == len(changes) - 1 else planned["writes"].get(path)
            prepared = stage(step, base / str(index), data)
        identities.append([original_id, prepared])
        records.append({"path": path, "status": "pending"})
    controls = {"activation": planned["options"]["activation"], "id": ident, "action": planned["action"], "config": inventory.digest(planned["config_snapshot"][0]),
                "before": inventory.digest(original) if original is not None else None,
                "after": inventory.digest(proposed), "identities": identities,
                "paths": [step["path"] for step in changes],
                "directories": planned["directories"], "owned_dirs": planned["owned_dirs"],
                "history": inventory.digest(planned["history_snapshot"][0]) if planned["history_snapshot"] else None,
                "previous": inventory.digest(planned["operation_snapshot"][0]) if planned["operation_snapshot"] else None}
    import directory_moves
    controls["staged_dirs"] = directory_moves.prepare(base, controls)
    raw = inventory.encoded(controls)
    safe_files.exclusive_file(base / "plan.json", raw)
    journal = {"schema_version": 2, "id": ident, "action": planned["action"], "status": "running",
               "direction": "forward", "plan_sha256": inventory.digest(raw), "steps": records,
               "created": controls["staged_dirs"], "removed": {}, "setup": "pending"}
    return journal


def position(step, verify_backup=True):
    """0 original, 1 between the two exclusive moves, 2 published."""
    path = Path(step["path"])
    left, right = step["identity"], step["prepared"]
    if step["kind"] == "keep":
        check(path, step["before"], left)
        return 2
    stage_dir = step["stage"]
    captured, staged = stage_dir / "object", stage_dir / "new"
    actual = (token(path), token(captured), token(staged))
    if actual == (left, None, right):
        phase = 0
    elif actual == (right, left, None):
        phase = 2
    elif left and right and actual == (None, left, right):
        phase = 1
    else:
        raise inventory.BestandError(f"Conflict: target or backup changed at {path}")
    if left:
        check(path if phase == 0 else captured, step["before"], left)
        if verify_backup and step["before"]["role"] != "client_link":
            raw, _ = inventory.read_snapshot(stage_dir / "before", None, private=True)
            ensure(inventory.digest(raw) == step["before"]["sha256"], f"Changed backup: {path}")
    if right:
        check(path if phase == 2 else staged, step["after"], right)
    return phase


def move(source, target, expected, record):
    """Capture by rename, then check identity *before* opening contents. Never replace."""
    source_fd, source_name = safe_files.parent(source)
    try:
        target_fd, target_name = safe_files.parent(target)
        try:
            safe_files.assert_directory_at_path(source.parent, source_fd)
            safe_files.assert_directory_at_path(target.parent, target_fd)
            ensure(fingerprint(os.stat(source_name, dir_fd=source_fd, follow_symlinks=False)) == expected,
                   f"Changed before capture: {source}")
            safe_files.exclusive_move_at(source_fd, source_name, target_fd, target_name)
            info = os.stat(target_name, dir_fd=target_fd, follow_symlinks=False)
            if fingerprint(info) != expected:
                capture = {"directory": str(target.parent), "object": str(target), "status": "foreign_retained"}
                record["capture"] = capture
                try:
                    safe_files.exclusive_move_at(target_fd, target_name, source_fd, source_name)
                    capture["status"] = "foreign_restored"
                except OSError:
                    pass
                raise inventory.BestandError(f"Foreign object during capture: {source}")
            os.fsync(source_fd)
            os.fsync(target_fd)
            safe_files.assert_directory_at_path(source.parent, source_fd)
            safe_files.assert_directory_at_path(target.parent, target_fd)
        finally:
            os.close(target_fd)
    finally:
        os.close(source_fd)


def mutate(step, data=None, *, guard, record, forward):
    """Exactly two reversible moves for replacement, one for addition or removal."""
    guard()
    phase = position(step)
    path, folder = Path(step["path"]), step["stage"]
    if forward:
        if phase == 0 and step["identity"]:
            move(path, folder / "object", step["identity"], record)
        if phase != 2 and step["prepared"]:
            guard()
            move(folder / "new", path, step["prepared"], record)
    else:
        if phase == 2 and step["prepared"]:
            move(path, folder / "new", step["prepared"], record)
        if phase != 0 and step["identity"]:
            guard()
            move(folder / "object", path, step["identity"], record)
    ensure(position(step) == (2 if forward else 0), f"Operation failed at {path}")
