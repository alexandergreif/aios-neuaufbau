"""Explicitly rebind restored files without writing to any managed target."""

import copy
from pathlib import Path
import uuid

import directory_moves
import operation_proof as proof
from operation_proof import ensure
import package_inventory as inventory
import safe_files
import transaction


def inspect(ctx, journal, selection):
    """Check all endpoints, including the rollback slots, against a terminal plan."""
    state = inventory.validate(inventory.decode(ctx["state_snapshot"][0]), ctx["config"], ctx["home"],
                               ctx["codex"], ctx["claude"])
    ensure(state["schema_version"] == 3 and state["status"] == "installed", "No current installation")
    forward, controls, steps = proof.terminal(ctx, journal, state)
    ensure(set(selection) <= state["owned"].keys(), "Specify exact absolute paths of managed files")
    base = ctx["state_dir"] / "sicherungen" / journal["id"]
    directory_moves.state(base, controls, journal)
    changes = {}
    for index, step in enumerate(steps):
        path = step["path"]
        if path in selection:
            side = "prepared" if forward or step["kind"] == "keep" else "identity"
            stamp = inventory.token(path)
            ensure(stamp != step[side], f"Target already matches the recorded object: {path}")
            item = proof.bind_restored(step, side, stamp)
            changes[index] = {"path": path, "side": side, "stamp": stamp, "item": item}
        phase = transaction.position(step)
        ensure(phase == (2 if forward or step["kind"] == "keep" else 0), f"Unexpected position: {path}")
    inventory.verify_manifest(state)
    ensure(len(changes) == len(selection), "Incomplete restoration selection")
    return changes


def directory_ids(base):
    return {path: transaction.directory_id(path) for path in (base.parent.parent, base.parent, base)}


def check_directories(planned):
    ensure(directory_ids(planned["base"]) == planned["directories"], "State or backup directory changed")


def plan(ctx, selection):
    ensure(ctx["state_snapshot"] and ctx["operation_snapshot"], "Missing inventory or operation journal")
    ensure(selection and len(set(selection)) == len(selection), "Select each restored file exactly once")
    journal = inventory.decode(ctx["operation_snapshot"][0])
    changes = inspect(ctx, journal, selection)
    base = ctx["state_dir"] / "sicherungen" / journal["id"]
    return {"action": "adopt", "context": ctx, "state_dir": ctx["state_dir"], "base": base,
            "directories": directory_ids(base),
            "journal": journal, "selection": tuple(selection), "changes": changes}


def display(planned):
    print("Adopt restored files. These objects will be managed again, including replacement or removal.")
    for entry in planned["changes"].values():
        item = entry["item"]
        print(f"  {entry['path']} (owner={item.get('owner', 'kern')}, SHA256 {item['sha256']})")
    print(f"Private backup under {planned['base']}. Files stay in place. The last operation is preserved.")


def apply(planned, reload_context):
    """Publish all confirmations in one journal exchange. Never relax recovery checks."""
    ensure(plan(reload_context(), planned["selection"]) == planned, "Restoration inputs changed since preview")
    ctx = planned["context"]
    journal = copy.deepcopy(planned["journal"])
    ident = str(uuid.uuid4())
    base = planned["base"]
    expected = planned["directories"][base]
    for index, change in planned["changes"].items():
        path, side, stamp = change["path"], change["side"], change["stamp"]
        data, opened = inventory.read_snapshot(Path(path), None, private=True)
        ensure(list(opened) == stamp[:4] and inventory.token(path) == stamp
               and inventory.digest(data) == change["item"]["sha256"], f"Changed during backup: {path}")
        file_path, receipt_path = proof.restoration_paths(base, ident, index)
        safe_files.exclusive_file(file_path, data, expected_parent=expected)
        reference = {"id": ident, "stamp": stamp}
        receipt = proof.restoration_receipt(journal, path, side, reference)
        safe_files.exclusive_file(receipt_path, receipt, expected_parent=expected)
        journal["steps"][index].setdefault("restored", {})[side] = reference

    def verify(expected):
        # Re-read the new receipts as a future status or recovery command would.
        check_directories(planned)
        current = reload_context()
        ensure(current == dict(ctx, operation_snapshot=expected), "State changed during restoration")
        inspect(current, journal, ())

    prepared = []

    def before_exchange(snapshot):
        verify(ctx["operation_snapshot"])
        prepared.append(snapshot)

    inventory.publish(ctx["state_dir"] / "operation.json", journal, ctx["operation_snapshot"],
                      prepared=before_exchange, directories=planned["directories"])
    verify(prepared[0])
