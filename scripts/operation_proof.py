"""One read-only operation proof for the installer, recovery and bundled status command."""

from pathlib import Path
import stat
import uuid

import package_inventory as inventory


def ensure(ok, message):
    if not ok:
        raise inventory.BestandError(message)


def optional(path):
    try:
        return inventory.read_snapshot(path, private=True)
    except FileNotFoundError:
        return None


def registry_step(state_dir, original, proposed):
    def item(data):
        return None if data is None else {"role": "registry", "sha256": inventory.digest(data)}
    return {"path": str(state_dir / "bestand.json"), "kind": "add" if original is None else "replace",
            "before": item(original), "after": item(proposed)}


def ancestors(steps, output):
    result = set()
    for path in [Path(item["path"]).parent for item in steps] + [Path(output)]:
        result.update(str(p) for p in (path, *path.parents) if p != Path("/"))
    return result


def verified_bytes(path, signature):
    value = optional(path)
    ensure((value is None and signature is None) or
           (value is not None and inventory.digest(value[0]) == signature), f"Missing or changed backup: {path.name}")
    return value[0] if value else None


def setup_receipt(journal, controls):
    return inventory.encoded({"plan": journal["plan_sha256"], "entry": controls["activation"],
                              "operation": journal["id"], "returncode": 0})


def bind_restored(step, side, stamp):
    """Only the identity and times of an ordinary, singly linked file may change."""
    ensure(side in ("identity", "prepared") and (step["kind"] != "keep" or side == "prepared"),
           "Invalid restoration endpoint")
    item = step["after" if side == "prepared" else "before"]
    expected = step[side]
    ensure(item and item["role"] in ("client_rule", "client_agent", "client_hooks", "runtime_file") and expected
           and isinstance(stamp, list) and len(stamp) == 9 and all(type(v) is int for v in stamp)
           and stat.S_ISREG(stamp[4]) and stamp[7] == 1
           and stamp[0] == expected[0] and stamp[3:8] == expected[3:8],
           f"Restored file type, size, permissions, owner or link count differ: {step['path']}")
    step[side] = stamp
    if step["kind"] == "keep":
        step["identity"] = stamp
    return item


def restoration_receipt(journal, path, side, reference):
    return inventory.encoded({"operation": journal["id"], "plan": journal["plan_sha256"],
                              "path": path, "side": side, "reference": reference})


def restoration_paths(base, ident, index):
    prefix = f"restored-{ident}-{index}"
    return base / (prefix + ".file"), base / (prefix + ".json")


def read_restorations(base, journal, index, step, restored):
    """Derive backup names locally. A journal entry alone cannot authorize an object."""
    ensure(isinstance(restored, dict) and restored and
           (journal["status"] == "completed" or journal["direction"] == "backward"),
           "Unexpected restoration record")
    for side, reference in restored.items():
        inventory.fields(reference, ("id", "stamp"))
        ident = reference["id"]
        ensure(isinstance(ident, str) and str(uuid.UUID(ident)) == ident, "Invalid restoration ID")
        ensure(side != "identity" or journal["status"] == "rolled_back", "Unexpected original restoration")
        item = bind_restored(step, side, reference["stamp"])
        file_path, receipt_path = restoration_paths(base, ident, index)
        receipt = inventory.read_snapshot(receipt_path, private=True)[0]
        ensure(receipt == restoration_receipt(journal, step["path"], side, reference),
               "Restoration receipt changed")
        data = inventory.read_snapshot(file_path, None, private=True)[0]
        ensure(inventory.digest(data) == item["sha256"], "Restoration backup changed")


def read_plan(context, journal):
    """Derive all endpoints anew from validated inventories. Journal paths grant no rights."""
    state_dir = context["state_dir"]
    fields = ("schema_version", "id", "action", "status", "direction", "plan_sha256", "steps", "created", "removed", "setup")
    inventory.fields(journal, fields)
    ensure(journal["schema_version"] == 2 and isinstance(journal["id"], str)
           and str(uuid.UUID(journal["id"])) == journal["id"], "Invalid journal ID")
    ensure(journal["action"] in ("install", "update", "uninstall", "activate", "deactivate")
           and journal["direction"] in ("forward", "backward")
           and journal["status"] in ("running", "interrupted", "completed", "rolled_back"), "Invalid operation")
    base = state_dir / "sicherungen" / journal["id"]
    controls = inventory.decode(verified_bytes(base / "plan.json", journal["plan_sha256"]))
    inventory.fields(controls, ("activation", "id", "action", "config", "before", "after", "identities", "paths", "directories",
                                "owned_dirs", "history", "previous", "staged_dirs"))
    ensure(controls["id"] == journal["id"] and controls["action"] == journal["action"], "Operation mismatch")
    ensure(inventory.digest(context["config_snapshot"][0]) == controls["config"], "Configuration changed")
    old_raw = verified_bytes(base / "bestand.json", controls["before"])
    new_raw = verified_bytes(base / "next.json", controls["after"])
    verified_bytes(base / "operation.json", controls["previous"])
    verified_bytes(base / "installation.json", controls["history"])
    history = context["history_snapshot"]
    ensure((inventory.digest(history[0]) if history else None) == controls["history"], "Changed creation history")

    def validate(raw):
        return inventory.validate(inventory.decode(raw), context["config"], context["home"],
                                  context["codex"], context["claude"])

    old = validate(old_raw) if old_raw else None
    new = validate(new_raw)
    require_transition(journal["action"], old, new)
    selection = controls["activation"]
    is_setup = journal["action"] == "activate" and isinstance(selection, list) and selection[1:2] == ["setup"]
    if is_setup:
        ensure(journal["setup"] in ("pending", "started", "succeeded"), "Invalid setup status")
        if journal["setup"] == "succeeded":
            receipt = optional(base / "setup.json")
            ensure(receipt and receipt[0] == setup_receipt(journal, controls), "Missing successful setup evidence")
    else:
        ensure(journal["setup"] == "pending", "Unexpected setup result")
    if journal["action"] in ("activate", "deactivate"):
        ensure(isinstance(selection, list) and len(selection) == 3, "Missing activation selection")
        module, kind, name = selection
        import copy
        expected = copy.deepcopy(old)
        expected["activation"][module][kind][name] = journal["action"] == "activate"
        inventory.project_hooks(expected)
        ensure(new == expected, "Unexpected activation change")
        if kind == "setup" and journal["action"] == "activate" and journal["status"] == "completed":
            ensure(journal["setup"] == "succeeded", "Missing successful setup evidence")
    else:
        ensure(selection is None, "Unexpected activation")
    changes = differences(old, new)
    ensure(isinstance(controls["directories"], dict) and isinstance(controls["staged_dirs"], dict)
           and set(controls["directories"]) == ancestors(changes, new["paths"]["output"]), "Invalid directory scope")
    for group in (controls["owned_dirs"], journal["created"], journal["removed"]):
        ensure(isinstance(group, dict) and group.keys() <= controls["directories"].keys(), "Invalid directory owner")
    validate_directories(controls, journal)
    changes.append(registry_step(state_dir, old_raw, new_raw))
    ensure([item["path"] for item in changes] == controls["paths"], "Changed plan paths")
    ensure(isinstance(journal["steps"], list) and isinstance(controls["identities"], list)
           and len(changes) == len(journal["steps"]) == len(controls["identities"]), "Invalid operation length")
    for index, step in enumerate(changes):
        record = journal["steps"][index]
        ensure(isinstance(record, dict) and {"path", "status"} <= record.keys() <=
               {"path", "status", "capture", "restored"},
               "Invalid step record")
        ensure(record["path"] == step["path"] and record["status"] in ("pending", "intent", "done", "undone"),
               "Invalid step path or status")
        step["identity"], step["prepared"] = controls["identities"][index]
        for key, item in (("identity", step["before"]), ("prepared", step["after"])):
            stamp = step[key]
            ensure((stamp is None and item is None) or
                   (item is not None and isinstance(stamp, list) and len(stamp) == 9
                    and all(type(value) is int for value in stamp)), "Invalid identity")
        if step["kind"] != "keep":
            step["stage"] = base / str(index)
        if "restored" in record:
            read_restorations(base, journal, index, step, record["restored"])
    return old, new, controls, changes


def require_transition(action, old, new):
    installed = bool(active(old))
    ensure((action == "install") != installed, "Invalid starting inventory")
    ensure(new["status"] == "installed" or action == "uninstall", "Invalid destination inventory")
    if old:
        ensure(old["bindings"] == new["bindings"], "Client bindings changed during operation")


def active(state):
    return state["owned"] if state and state["status"] == "installed" else {}


def differences(old, new):
    before, after = active(old), active(new)
    runtime = Path(new["paths"]["runtime"])
    entries = []
    for path in sorted(before.keys() | after.keys()):
        left, right = before.get(path), after.get(path)
        if left is not None and right is not None:
            ensure(left.get("owner", "kern") == right.get("owner", "kern"), f"Owner conflict: {path}")
        kind = "add" if left is None else "remove" if right is None else "keep" if left == right else "replace"
        entries.append({"path": path, "before": left, "after": right, "kind": kind})
    # Materialize files before publishing client links. Remove links before their sources.
    def order(item):
        path = Path(item["path"])
        inside = runtime in path.parents
        if item["kind"] == "remove":
            return (0 if not inside else 3, str(path))
        return (4 if path == runtime / "paket.json" else 1 if inside else 2, str(path))
    return sorted(entries, key=order)


def owners(controls):
    return {**controls["owned_dirs"], **controls["staged_dirs"]}


def validate_directories(controls, journal):
    original = controls["directories"]
    staged = controls["staged_dirs"]
    ensure(set(staged) == {key for key, value in original.items() if value is None},
           "Invalid directory preparation")
    ensure(journal["created"] == staged, "Journal cannot claim existing directories")
    for raw, stamp in controls["owned_dirs"].items():
        ensure(stamp and stamp == original[raw], "Invalid starting directory ownership")
    known = owners(controls)
    for raw, stamp in journal["removed"].items():
        ensure(stamp and stamp == known.get(raw), "Journal cannot retire foreign directories")


class DirectoryConflict(inventory.BestandError):
    def __init__(self, path, missing):
        self.missing = missing
        super().__init__(f"Owned directory changed: {path}")


def check_owned_directories(controls, state):
    """Check only directories still required by the installed inventory."""
    if not active(state):
        return
    needed = ancestors([{"path": path} for path in active(state)], state["paths"]["output"])
    owned = owners(controls)
    for path in sorted(needed & owned.keys()):
        stamp = inventory.token(path)
        if stamp is None or not stat.S_ISDIR(stamp[4]) or stamp[:2] != owned[path]:
            raise DirectoryConflict(path, stamp is None)


def terminal(ctx, journal, old):
    """Match the register and every step against the same immutable plan."""
    ensure(journal["status"] in ("completed", "rolled_back"), "Open operation. Use recover.py")
    previous, current, controls, steps = read_plan(ctx, journal)
    forward = journal["status"] == "completed"
    expected = current if forward else previous
    ensure(old == expected, "Inventory contradicts completed operation")
    ensure(journal["direction"] == ("forward" if forward else "backward"), "Inconsistent journal direction")
    ensure(all(record["status"] == ("done" if forward else "undone") for record in journal["steps"]),
           "Incomplete operation proof")
    if old and old["status"] == "uninstalled":
        ensure((forward and journal["action"] == "uninstall") or
               (not forward and journal["action"] == "install" and controls["previous"]),
               "Missing prior uninstall")
    registry = ctx["state_snapshot"]
    ensure((inventory.digest(registry[0]) if registry else None) == controls["after" if forward else "before"],
           "Completed registry bytes changed")
    check_owned_directories(controls, old)
    return forward, controls, steps
