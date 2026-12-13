"""Preview, apply and recover a single operation over an explicitly bound local profile."""

import argparse
import copy
import os
from pathlib import Path
import sys
import uuid

import languages
import directory_moves
import activation as activation_steps
import module_plan
import operation_proof as proof
import package_inventory as bestand
import restored_files
import safe_files as sicher
import transaction
from operation_proof import ensure, optional
from transaction import mutate, token


def context(config_path, home, codex=None, claude=None):
    ensure(all(path.is_absolute() and ".." not in path.parts and not str(path).startswith("//")
               for path in (home, config_path)), "--config and --home must be absolute")
    bestand.reject_symlink_components(home)
    ensure(home != Path("/") and home.is_dir(), "Invalid home folder")
    raw = bestand.read_snapshot(config_path, private=True)
    config = bestand.decode(raw[0])
    paths = bestand.areas(config, home)
    lang = languages.of_config(config)
    profile = Path(paths["profile"])
    ensure(config_path == profile / lang.config_name, languages.config_name_mismatch(config_path, profile, lang)
           or "Configuration is not in the confirmed profile")
    state_dir = profile / lang.state_dir
    return {"config": config, "paths": paths, "config_path": config_path, "config_snapshot": raw,
            "state_dir": state_dir, "home": home, "codex": codex, "claude": claude,
            "state_snapshot": optional(state_dir / "bestand.json"),
            "operation_snapshot": optional(state_dir / "operation.json"),
            "history_snapshot": optional(state_dir / "installation.json")}


def completed_legacy(old, journal, history):
    """Recognize only the former installer's exact, completed uninstall evidence."""
    ensure(old["schema_version"] == 2, "Unexpected legacy operation")
    if old["status"] == "installed":
        ensure(journal is None or journal.get("status") == "completed" and
               journal.get("action") == "update" and journal.get("new_manifest") == old["manifest_sha256"],
               "Missing completed update proof")
        return
    ensure(isinstance(journal, dict) and journal.get("schema_version") == 1 and
           journal.get("status") == "completed" and journal.get("action") == "uninstall" and
           journal.get("old_manifest") == old["manifest_sha256"] and journal.get("new_manifest") is None
           and str(uuid.UUID(journal["id"])) == journal["id"], "Missing completed uninstall proof")
    if history:
        first = bestand.decode(history[0])
        ensure(first.get("schema_version") == 1 and first.get("status") == "installed" and
               first.get("runtime") == old["paths"]["runtime"] and first.get("clients") == old["clients"],
               "Contradictory installation history")
    steps = journal["steps"]
    ensure(isinstance(steps, list) and len(steps) == len(old["owned"]) and
           {s["path"] for s in steps} == old["owned"].keys(), "Incomplete uninstall proof")
    for step in steps:
        ensure(step.get("status") == "done" and step.get("kind") == "remove" and
               step.get("before") == old["owned"][step["path"]] and step.get("after") is None,
               "Unfinished uninstall step")
        capture = step["capture"]
        identity = step["identity"]
        directory = Path(capture["directory"])
        ensure(capture["status"] == "discarded" and capture["identity"] == identity and
               isinstance(identity, list) and len(identity) == 4 and all(type(v) is int for v in identity)
               and directory.parent == Path(step["path"]).parent and directory.name.startswith(".aios-aufnahme-")
               and capture["object"] == str(directory / "object"), "Missing final uninstall capture")


def completed(ctx):
    state = ctx["state_snapshot"]
    old = (bestand.validate(bestand.decode(state[0]), ctx["config"], ctx["home"], ctx["codex"], ctx["claude"])
           if state else None)
    journal = bestand.decode(ctx["operation_snapshot"][0]) if ctx["operation_snapshot"] else None
    owned_dirs = {}
    if journal and journal.get("schema_version") == 2:
        forward, controls, steps = proof.terminal(ctx, journal, old)
        for step in steps:
            if step["kind"] == "keep" or step["after" if forward else "before"] is not None:
                stamp = step["prepared" if forward else "identity"]
                ensure(token(step["path"]) == stamp, f"Conflict: changed or replaced target: {step['path']}")
        owned_dirs.update(controls["owned_dirs"])
        owned_dirs.update(journal["created"])
        for path in journal["removed"]:
            owned_dirs.pop(path, None)
    elif old:
        completed_legacy(old, journal, ctx["history_snapshot"])
        # Older builds installed a complete new runtime directory atomically.
        if old["status"] == "installed":
            runtime = Path(old["paths"]["runtime"])
            for raw in old["owned"]:
                for parent in Path(raw).parents:
                    if runtime in parent.parents:
                        owned_dirs[str(parent)] = transaction.directory_id(parent)
    else:
        ensure(not ctx["operation_snapshot"] and not ctx["history_snapshot"], "Unrecognized previous state")
    if old and old["status"] == "installed":
        bestand.verify_manifest(old)
    return old, owned_dirs


def plan(action, config_path, home, codex=None, claude=None, *, sources=(), modules=(), activation=None):
    ctx = context(config_path, home, codex, claude)
    old, owned_dirs = completed(ctx)
    config, paths = ctx["config"], ctx["paths"]
    ensure((action == "install") != bool(proof.active(old)),
           "No installed package" if action != "install" else "Already installed. Use update.py")
    bound = bestand.bindings(config, home, paths, codex, claude, old["bindings"] if old else None)
    module_plan.check_client_paths(bound, {"codex": codex, "claude-code": claude})
    if action == "install":
        module_plan.preview_install(config, home, bound, bool(old))
    snapshot = None
    if action in ("install", "update"):
        new, writes, snapshot = module_plan.build(config, home, paths, bound, old, sources, modules, config_path)
    elif action == "uninstall":
        new, writes = module_plan.remove(old, modules)
    else:
        new, writes = activation_steps.proposal(old, activation, action), {}
    if new["schema_version"] == 3:
        writes.update(bestand.project_hooks(new))
    bestand.validate(new, config, home, codex, claude)
    steps = [transaction.describe(step) for step in proof.differences(old, new)]
    directories = transaction.describe_directories(steps, paths["output"])
    for path in directories.keys() & owned_dirs.keys():
        ensure(directories[path] == owned_dirs[path], f"Owned directory changed: {path}")
    return dict(ctx, action=action, old=old, new=new, steps=steps, writes=writes, source_snapshot=snapshot,
                directories=directories, owned_dirs={key: owned_dirs[key] for key in directories.keys() & owned_dirs.keys()},
                options={"sources": sources, "modules": modules, "activation": activation})


def recheck(planned, config_path, home, codex, claude):
    fresh = plan(planned["action"], config_path, home, codex, claude, **planned["options"])
    ensure(fresh == planned, "Sources, configuration, inventory or targets changed since the preview")


def check_install_tree(new):
    """An interrupted first install may leave only its planned paths in the runtime."""
    runtime = Path(new["paths"]["runtime"])
    allowed = set()
    for raw in new["owned"]:
        path = Path(raw)
        if runtime in path.parents:
            allowed.add(path)
            allowed.update(parent for parent in path.parents if runtime in parent.parents)

    def visit(directory):
        fd = sicher.directory(directory)
        try:
            for name in os.listdir(fd):
                child = directory / name
                ensure(child in allowed, f"Conflict: foreign content in installation runtime: {child}")
                if str(child) not in new["owned"]:
                    visit(child)
            sicher.assert_directory_at_path(directory, fd)
        finally:
            os.close(fd)

    if token(runtime) is not None:
        visit(runtime)


def preflight(ctx, journal, *, rollback=False):
    old, new, controls, steps = proof.read_plan(ctx, journal)
    base = ctx["state_dir"] / "sicherungen" / journal["id"]
    directory_moves.state(base, controls, journal)
    if journal["action"] == "install" and journal["direction"] == "forward" and not rollback:
        check_install_tree(new)
    phases = [transaction.position(step) for step in steps]
    if journal["status"] == "completed":
        ensure(all(phase == 2 for phase in phases), "Completed operation changed")
    return old, new, controls, steps, phases


def recovery_plan(config_path, home, codex=None, claude=None, *, rollback):
    ctx = context(config_path, home, codex, claude)
    ensure(ctx["operation_snapshot"], "No operation journal")
    journal = bestand.decode(ctx["operation_snapshot"][0])
    ensure(journal["status"] in (("completed", "running", "interrupted") if rollback else ("running", "interrupted")),
           "Operation cannot be recovered in this direction")
    old, new, controls, steps, phases = preflight(ctx, journal, rollback=rollback)
    direction = "backward" if rollback else journal["direction"]
    if direction == "forward" and activation_steps.setup_needed(journal["action"], controls["activation"]):
        ensure(journal["setup"] == "succeeded", "Setup result uncertain. Check effects and roll back. Never replay")
    return dict(ctx, old=old, new=new, journal=journal, direction=direction, action="recover",
                controls=controls, steps=steps, phases=phases, rollback=rollback)


class Journal:
    def __init__(self, planned, journal):
        self.target = planned["state_dir"] / "operation.json"
        self.directory = transaction.directory_id(self.target.parent)
        self.snapshot = planned["operation_snapshot"]
        self.value = journal

    def save(self):
        ensure(transaction.directory_id(self.target.parent) == self.directory, "State directory changed")
        prepared = []
        try:
            bestand.publish(self.target, self.value, self.snapshot, prepared=prepared.append)
        finally:
            # Publication can precede an I/O error. Identical bytes alone do not prove ownership.
            actual = optional(self.target)
            if actual and prepared == [actual]:
                self.snapshot = actual
        ensure(actual and prepared == [actual], "Journal was replaced")


def run(planned, journal):
    old, new, controls, steps, phases = preflight(planned, journal)
    forward = journal["direction"] == "forward"
    base = planned["state_dir"] / "sicherungen" / journal["id"]
    expected = directory_moves.state(base, controls, journal)
    log = Journal(planned, journal)
    journal["status"] = "running"
    log.save()
    state_dir = planned["state_dir"]
    config_path = planned["config_path"]
    current = {step["path"]: token(step["path"]) for step in steps}
    if forward:
        # Output is preserved on uninstall even when it is still empty.
        desired = [{"path": key} for key in proof.active(new)]
        needed = proof.ancestors(desired, new["paths"]["output"])
    else:
        # Restore exactly the directories present before this operation.
        # Nonempty new directories remain untouched even on rollback.
        needed = {key for key, stamp in controls["directories"].items() if stamp is not None}
    order = list(range(len(steps) - 1))
    if not forward:
        order.reverse()
    order.append(len(steps) - 1)

    def verify_metadata():
        ensure(bestand.read_snapshot(config_path) == planned["config_snapshot"], "Configuration changed")
        ensure(bestand.read_snapshot(log.target, private=True) == log.snapshot, "Journal changed")
        ensure(optional(state_dir / "installation.json") == planned["history_snapshot"], "History changed")
        ensure(transaction.directory_id(state_dir) == log.directory, "State directory changed")

    try:
        verify_metadata()
        if (forward and planned["action"] != "recover" and
                activation_steps.setup_needed(journal["action"], controls["activation"])):
            # An ambiguous process exit must never implicitly run a setup command again.
            journal["setup"] = "started"
            log.save()
            for item in steps:
                transaction.position(item)
            activation_steps.run_setup(new, controls["activation"], controls, steps, base)
            verify_metadata()
            for item in steps:
                transaction.position(item)
            sicher.exclusive_file(base / "setup.json", proof.setup_receipt(journal, controls))
            journal["setup"] = "succeeded"
            log.save()
        directory_moves.ensure_parents(base, controls, expected, needed)
        for index in order:
            step = steps[index]
            record = journal["steps"][index]
            destination = "done" if forward else "undone"
            if step["kind"] == "keep" or phases[index] == (2 if forward else 0):
                record["status"] = destination
                continue
            record["status"] = "intent"

            def guard():
                verify_metadata()
                for path, stamp in current.items():
                    if path != step["path"]:
                        try:
                            info = transaction.fingerprint(os.lstat(path))
                        except FileNotFoundError:
                            info = None
                        ensure(info == stamp, f"Changed during operation: {path}")
                parent = Path(step["path"]).parent
                if str(parent) in expected:
                    ensure(transaction.directory_id(parent) == expected[str(parent)], "Replaced parent folder")

            if index == len(steps) - 1:
                if forward and journal["action"] == "install":
                    check_install_tree(new)
                for other in steps[:-1]:
                    transaction.position(other)
            mutate(step, guard=guard, record=record, forward=forward)
            current[step["path"]] = step["prepared" if forward else "identity"]
            record["status"] = destination
            if index % 12 == 0:
                log.save()
        verify_metadata()
        directory_moves.retire(base, controls, expected, needed, journal)
        directory_moves.state(base, controls, journal)
        for step in steps:
            phase = transaction.position(step)
            ensure(phase == (2 if forward else 0) or step["kind"] == "keep", "Operation not complete")
        verify_metadata()
        journal["status"] = "completed" if forward else "rolled_back"
        log.save()
    except BaseException:
        journal["status"] = "interrupted"
        try:
            log.save()
        except (OSError, ValueError):
            pass
        raise


def execute(planned, config_path, home, codex=None, claude=None):
    # Do not let the lock call populate an already stale state directory.
    if planned["action"] == "install":
        recheck(planned, config_path, home, codex, claude)
    state_dir = planned["state_dir"]
    expected = planned["directories"][state_dir] if planned["action"] == "adopt" else None
    with bestand.operation_lock(state_dir, expected_directory=expected):
        if planned["action"] == "adopt":
            return restored_files.apply(planned, lambda: context(config_path, home, codex, claude))
        if planned["action"] == "recover":
            fresh = recovery_plan(config_path, home, codex, claude, rollback=planned["rollback"])
            ensure(fresh == planned, "Recovery inputs changed since preview")
            journal = copy.deepcopy(planned["journal"])
            journal["direction"] = planned["direction"]
        else:
            recheck(planned, config_path, home, codex, claude)
            journal = transaction.backup(planned)
        run(planned, journal)


def display_step(step, reverse, phase=None):
    before, after = step["before"], step["after"]
    kind = step["kind"]
    if reverse:
        before, after = after, before
        kind = {"add": "remove", "remove": "add"}.get(kind, kind)
    if phase == (0 if reverse else 2) and kind != "keep":
        kind = "done"
    elif phase == 1:
        kind = "restore" if reverse else "publish"
    item = after or before
    owner = "register" if item["role"] == "registry" else item.get("owner", "kern")
    details = [f"owner={owner}"]
    if before and before["role"] == "client_link" and before != after:
        details.append(f"previous_link={before['target']}")
    if after and after["role"] == "client_link":
        details.append(f"link={after['target']}")
    print(f"{kind}: {step['path']} ({', '.join(details)})")


def display(planned):
    if planned["action"] == "adopt":
        return restored_files.display(planned)
    reverse = planned.get("direction") == "backward"
    if planned["action"] == "recover":
        print("Rollback" if reverse else "Resume", planned["journal"]["action"], planned["journal"]["id"])
    print(f"Language of rules and skills: {languages.code_of_config(planned['config'])}")
    old, new = planned["old"], planned["new"]
    if reverse:
        old, new = new, old
    for label, state in (("old", old), ("new", new)):
        if state is None:
            print(f"{label}: no inventory")
            continue
        manifest = state["manifest"]
        print(f"{label}: {manifest['version']} ({bestand.manifest_language(manifest)}), "
              f"{state['status']}, manifest SHA256 {state['manifest_sha256']}")
        for name, item in manifest.get("modules", {}).items():
            print(f"  {name} {item['contract']['version']} ({item['language']}), class {item['contract']['class']}")
    for module, groups in (new or {}).get("activation", {}).items():
        for group, items in groups.items():
            for name, enabled in items.items():
                print(f"  {module} {group}/{name}: {'on' if enabled else 'off'}")
        contract = new["manifest"]["modules"][module]["contract"]
        for category in ("skills", "jobs", "mcp"):
            for item in contract.get(category, []):
                for label in ("needs", "uses", "provides"):
                    if item.get(label):
                        print(f"  {module}/{item['id']} {label}: {', '.join(item[label])}")
    if planned["action"] in ("activate", "deactivate"):
        activation_steps.describe(new, planned["options"]["activation"])
    snapshot = planned.get("source_snapshot")
    if snapshot:
        for message in snapshot.warnings:
            print("Warning:", message)
        for client, size in snapshot.description_sizes.items():
            print(f"{client}: {size} description characters")
    for index, step in enumerate(planned["steps"]):
        phase = planned["phases"][index] if "phases" in planned else None
        display_step(step, reverse, phase)
    print("Preview. Client and service function unchecked.")


def main(action, argv=None):
    parser = argparse.ArgumentParser(description=f"AIOS local package: {action}")
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--codex-home")
    parser.add_argument("--claude-config-dir")
    parser.add_argument("--apply", action="store_true")
    if action in ("install", "update"):
        parser.add_argument("--source", type=Path, default=[], action="append")
    if action in ("install", "update", "uninstall"):
        parser.add_argument("--module", default=[], action="append")
    if action == "activate":
        parser.add_argument("--module", required=True)
        parser.add_argument("--entry", required=True, help="setup/id, hooks/id, statuslines/id, jobs/id or mcp/id")
        parser.add_argument("--disable", action="store_true")
    if action == "recover":
        group = parser.add_mutually_exclusive_group(required=True)
        group.add_argument("--resume", action="store_true")
        group.add_argument("--rollback", action="store_true")
        group.add_argument("--adopt-restored", action="append", metavar="ABSOLUTE_PATH",
                           help="Confirm a restored managed file after completion. Repeat for each file.")
    args = parser.parse_args(argv)
    common = args.config, args.home, args.codex_home, args.claude_config_dir
    try:
        if action == "recover" and args.adopt_restored:
            planned = restored_files.plan(context(*common), args.adopt_restored)
        elif action == "recover":
            planned = recovery_plan(*common, rollback=args.rollback)
        elif action == "activate":
            kind, _, name = args.entry.partition("/")
            planned = plan("deactivate" if args.disable else "activate", *common,
                           activation=[args.module, kind, name])
        else:
            planned = plan(action, *common, sources=getattr(args, "source", ()), modules=args.module)
        display(planned)
        if not args.apply:
            print("Preview. No files or folders created.")
            return 0
        question = "Run the first installation?" if action == "install" else "Run the operation?"
        if planned["action"] == "adopt":
            question = "Back up and adopt these restored files?"
        try:
            answer = input(question + " Type exactly 'yes': ").strip()
        except (KeyboardInterrupt, EOFError):
            answer = ""
        if answer != "yes":
            print("Cancelled. No files changed.")
            return 0
        execute(planned, *common)
        print("Package operation completed. Client and service function unchecked.")
        return 0
    except (ValueError, OSError, KeyError, TypeError, AttributeError, EOFError, KeyboardInterrupt) as error:
        print(f"Package operation stopped: {error}. No automatic retry.", file=sys.stderr)
        return 1
