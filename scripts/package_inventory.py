"""Validated completed package inventory. Creation histories grant no authority."""

from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import uuid

import check_config as pruefer
import languages
import safe_files as sicher
from setup_profile import reject_symlink_components
from package_rules import allowed_old_file, MAPPING_FILES, SCRIPT_NAMES
import module_contract
import module_layout
from client_mapping import coding_hooks, mapping, registry_routes


class BestandError(ValueError):
    pass


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def identity(info):
    return info.st_dev, info.st_ino, info.st_mtime_ns, info.st_size


def fingerprint(info):
    return [*identity(info), info.st_mode, info.st_uid, info.st_gid, info.st_nlink,
            getattr(info, "st_birthtime_ns", 0)]


def token(path):
    """Metadata only. Never open an unexpected file or follow even a temporary parent link."""
    try:
        fd, name = sicher.parent(Path(path))
    except FileNotFoundError:
        return None
    try:
        try:
            return fingerprint(os.stat(name, dir_fd=fd, follow_symlinks=False))
        except FileNotFoundError:
            return None
    finally:
        os.close(fd)


def read_snapshot(path, limit=4 * 1024 * 1024, *, private=False):
    parent, name = sicher.parent(path)
    try:
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        try:
            before = os.fstat(fd)
            if not stat.S_ISREG(before.st_mode):
                raise BestandError("Not a regular file")
            if private and before.st_nlink != 1:
                raise BestandError("Shared state file")
            chunks = []
            size = 0
            while chunk := os.read(fd, 65536):
                size += len(chunk)
                if limit is not None and size > limit:
                    raise BestandError("Metadata file too large")
                chunks.append(chunk)
            current = os.stat(name, dir_fd=parent, follow_symlinks=False)
            if (identity(before) != identity(os.fstat(fd)) or identity(before) != identity(current)
                    or private and current.st_nlink != 1):
                raise BestandError("File changed during the check")
            sicher.assert_directory_at_path(Path(path).parent, parent)
            return b"".join(chunks), identity(before)
        finally:
            os.close(fd)
    finally:
        os.close(parent)


def decode(raw):
    try:
        return json.loads(raw.decode(), object_pairs_hook=pruefer.unique_object)
    except (UnicodeError, ValueError) as error:
        raise BestandError("Invalid metadata") from error


def fields(value, expected):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise BestandError("Invalid inventory schema")


def manifest_language(manifest):
    """Language of a package manifest. Manifests up to 0.1.7-dev have no field and mean de."""
    if isinstance(manifest, dict) and set(manifest) == {"schema_version", "version", "files"}:
        return languages.DEFAULT
    names = {"schema_version", "version", "language", "files"}
    if isinstance(manifest, dict) and manifest.get("schema_version") == 2:
        names.add("modules")
    fields(manifest, names)
    if not isinstance(manifest["language"], str) or manifest["language"] not in languages.CODES:
        raise BestandError("Invalid manifest language")
    return manifest["language"]


def manifest_entries(manifest):
    language = manifest_language(manifest)
    if manifest["schema_version"] == 2:
        return module_entries(manifest)
    # Old German script names only in manifests without a language field (0.1.7-dev and older).
    legacy = "language" not in manifest
    if type(manifest["schema_version"]) is not int or manifest["schema_version"] != 1 or not isinstance(manifest["version"], str) or not manifest["version"]:
        raise BestandError("Invalid manifest version")
    if not isinstance(manifest["files"], list) or not manifest["files"]:
        raise BestandError("Manifest files missing")
    entries = {}
    comparable = set()
    for item in manifest["files"]:
        fields(item, ("path", "sha256"))
        raw, sha = item["path"], item["sha256"]
        if not allowed_old_file(raw, language, legacy) or not isinstance(sha, str) or not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise BestandError("Invalid manifest path or hash")
        key = pruefer.comparable_parts(Path(raw))
        if key in comparable:
            raise BestandError("Duplicate manifest path")
        comparable.add(key)
        entries[raw] = sha
    lang = languages.get(language)
    if f"{lang.old_root}/{lang.core}" not in entries:
        raise BestandError("Core rules missing")
    return entries


def areas(config, home):
    pruefer.validate(config, home)
    result = {}
    for name in pruefer.AREA_FIELDS:
        raw = config["paths"][name]
        reject_symlink_components(home / raw[2:] if raw.startswith("~/") else Path(raw))
        result[name] = str(pruefer.parse_path(raw, name, home))
    return result


def bindings(config, home, paths, codex=None, claude=None, saved=None):
    defaults = {name: str(home / mapping(name)["root"]) for name in ("codex", "claude-code")}
    defaults["codex_skills"] = str(home / mapping("codex")["skills"])
    wanted = set(config["clients"]) | ({"codex_skills"} if "codex" in config["clients"] else set())
    if saved is not None and not isinstance(saved, dict):
        raise BestandError("Invalid bindings")
    result = {key: defaults[key] for key in sorted(wanted)} if saved is None else saved.copy()
    fields(result, wanted)
    for key, override in (("codex", codex), ("claude-code", claude)):
        if override is not None and key in wanted:
            if saved is not None and override != result[key]:
                raise BestandError("Client binding differs. No automatic migration")
            result[key] = override
    if "codex_skills" in result and result["codex_skills"] != defaults["codex_skills"]:
        raise BestandError("Codex skill base must be inside the confirmed home folder")
    project_roots = [pruefer.parse_path(raw, group, home)
                     for group in pruefer.ROOT_FIELDS for raw in config["paths"][group]]
    checked = []
    for key, raw in result.items():
        if not isinstance(raw, str) or not raw.startswith("/"):
            raise BestandError("Client binding must be absolute")
        reject_symlink_components(Path(raw))
        path = pruefer.parse_path(raw, "Client binding", home)
        if str(path) != raw:
            raise BestandError("Client binding is not canonical")
        if any(pruefer.overlaps(path, Path(value)) for value in paths.values()):
            raise BestandError("Client binding overlaps a protected area")
        if any(pruefer.overlaps(path, root) for root in project_roots):
            raise BestandError("Client binding overlaps a project root")
        if any(pruefer.overlaps(path, prior) for prior in checked):
            raise BestandError("Client bindings overlap")
        checked.append(path)
    return result


def targets(paths, clients, bound, manifest):
    entries = manifest_entries(manifest)
    language = manifest_language(manifest)
    lang = languages.get(language)
    runtime = Path(paths["runtime"])
    result = {str(runtime / raw): {"role": "runtime_file", "sha256": sha} for raw, sha in entries.items()}
    if manifest["schema_version"] == 2:
        modules = module_contracts(manifest)
        result = {str(runtime / entry["path"]): {"role": "runtime_file", "sha256": entry["sha256"],
                  "owner": entry["owner"]} for entry in manifest["files"]}
        client_files, _ = module_layout.client_layout(modules, runtime, clients, bound, language, entries)
        result.update(client_files)
        result[str(runtime / "paket.json")] = {"role": "runtime_file", "owner": "kern"}
        module_layout.unique_paths(result)
        return result
    pattern = re.escape(f"{lang.old_root}/{lang.skills}") + r"/([a-z0-9]+(?:-[a-z0-9]+)*)/SKILL\.md"
    names = sorted({match.group(1) for raw in entries for match in [re.fullmatch(pattern, raw)] if match})
    if not names:
        raise BestandError("Skill sources missing")
    result.update(client_targets(runtime, clients, names, bound, language, legacy=True))
    result[str(runtime / "paket.json")] = {"role": "runtime_file"}
    return result


def client_targets(runtime, clients, names, bound, language=languages.DEFAULT, legacy=False):
    """Compute only the own global rules and skill links."""
    runtime = Path(runtime)
    lang = languages.get(language)
    skills = runtime / (lang.old_root if legacy else lang.root) / lang.skills
    result = {}
    for client in clients:
        root = Path(bound[client])
        rule = root / mapping(client)["rule"]
        result[str(rule)] = {"role": "client_rule", "client": client}
        base = Path(bound["codex_skills"]) if client == "codex" else root / "skills"
        for name in names:
            result[str(base / name)] = {"role": "client_link", "client": client,
                                      "target": str(skills / name)}
    return result


def module_contracts(manifest):
    return {name: entry["contract"] for name, entry in manifest["modules"].items()}


def module_entries(manifest):
    language = manifest["language"]
    if (type(manifest["schema_version"]) is not int or not isinstance(manifest["modules"], dict)
            or "kern" not in manifest["modules"] or not isinstance(manifest["files"], list)):
        raise BestandError("Invalid module manifest")
    schema = mapping("modul.schema")
    for name, entry in manifest["modules"].items():
        fields(entry, ("language", "contract"))
        module_contract.validate(entry["contract"], name, schema)
        if entry["language"] != module_layout.effective(entry["contract"], language):
            raise BestandError("Invalid module language")
    modules = module_contracts(manifest)
    if manifest["version"] != modules["kern"]["version"]:
        raise BestandError("Core version does not match the contract")
    required = {f"modules/{name}/modul.json" for name in modules}
    required.update({"modules/kern/capabilities.json", languages.get(language).core_path})
    shared = {"scripts/" + name for name in SCRIPT_NAMES + MAPPING_FILES} | {"AGENTS.md", "CLAUDE.md"}
    entries = {}
    for entry in manifest["files"]:
        fields(entry, ("path", "sha256", "owner"))
        raw, owner, sha = entry["path"], entry["owner"], entry["sha256"]
        if (not isinstance(raw, str) or not isinstance(owner, str) or raw in entries or
                not isinstance(sha, str) or not re.fullmatch(r"[a-f0-9]{64}", sha)):
            raise BestandError("Invalid manifest entry")
        if not (raw in shared and owner == "kern" or module_layout.declared_target(raw, owner, modules, language)):
            raise BestandError("Undeclared manifest path or owner")
        entries[raw] = sha
    module_layout.unique_paths(entries)
    if not (required | shared) <= entries.keys():
        raise BestandError("Missing essential module files")
    return entries


def commands_for(manifest, paths, clients, bound):
    _, commands = module_layout.client_layout(module_contracts(manifest), Path(paths["runtime"]),
                                               clients, bound, manifest["language"],
                                               {entry["path"] for entry in manifest["files"]})
    return commands


def inactive(modules):
    # Preserve the exact shape of existing schema 3 inventories and their journals.
    return {name: {group: {item["id"]: False for item in contract.get(group, [])}
                   for group in ("setup", "hooks", "mcp", "jobs", "statuslines")
                   if group != "statuslines" or group in contract} for name, contract in modules.items()}


def dependents_enabled(status):
    return any(any(items.values()) for group, items in status.items() if group != "setup")


def hook_targets(state):
    owned, writes = {}, {}
    for client, path, config in coding_hooks(state):
        writes[path] = encoded(config)
        owned[path] = {"role": "client_hooks", "owner": "aios-coding",
                       "client": client, "sha256": digest(writes[path])}
    return owned, writes


def project_hooks(state):
    """Derive hook files from the same registry transition as all other targets."""
    owned = state["owned"]
    for path in list(owned):
        if owned[path]["role"] == "client_hooks":
            del owned[path]
    targets, writes = hook_targets(state)
    module_layout.unique_paths([*owned, *targets])
    owned.update(targets)
    return writes


def validate_module_state(state, paths, bound):
    manifest = state["manifest"]
    modules = module_contracts(manifest)
    roots = state["sources"]
    fields(roots, modules)
    if roots["kern"] != paths["source"]:
        raise BestandError("Core source changed")
    for name, raw in roots.items():
        if (not isinstance(raw, str) or not raw.startswith("/") or raw.startswith("//") or
                ".." in Path(raw).parts or str(Path(raw)) != raw or raw == "/"):
            raise BestandError("Invalid module source binding")
        if raw != paths["source"] and any(pruefer.overlaps(Path(raw), Path(area))
                                          for area in [*paths.values(), *bound.values()]):
            raise BestandError("Module source overlaps a protected area")
    module_contract.validate_selection(modules, roots, state["clients"])
    if state["commands"] != commands_for(manifest, paths, state["clients"], bound):
        raise BestandError("Invalid command ownership")
    expected = inactive(modules)
    fields(state["activation"], expected)
    displays = set()
    for name, groups in expected.items():
        status = state["activation"][name]
        fields(status, groups)
        for group, items in groups.items():
            fields(status[group], items)
            if not all(type(v) is bool for v in status[group].values()):
                raise BestandError("Invalid activation state")
        if not all(status["setup"].values()) and dependents_enabled(status):
            raise BestandError("Activation before successful setup")
        for item in modules[name].get("statuslines", []):
            if status["statuslines"][item["id"]]:
                routes, _ = registry_routes(modules[name], state["clients"], "statuslines", item)
                if not routes or displays.intersection(routes):
                    raise BestandError("Unsupported statusline or statusline collision")
                displays.update(routes)


def validate(state, config, home, codex=None, claude=None):
    try:
        return _validate(state, config, home, codex, claude)
    except (module_contract.ContractError, TypeError, KeyError, AttributeError) as error:
        raise BestandError(f"Invalid inventory: {error}") from error


def _validate(state, config, home, codex=None, claude=None):
    required = {"schema_version", "status", "home", "paths", "clients", "bindings", "manifest",
                "manifest_sha256", "owned"}
    current = isinstance(state, dict) and state.get("schema_version") == 3
    if current:
        required.update(("commands", "sources", "activation"))
    fields(state, required)
    paths = areas(config, home)
    if type(state["schema_version"]) is not int or state["schema_version"] not in (2, 3) or state["status"] not in ("installed", "uninstalled"):
        raise BestandError("Unsupported completed inventory")
    if state["home"] != str(home) or state["paths"] != paths or state["clients"] != config["clients"]:
        raise BestandError("Inventory and confirmed areas contradict each other")
    if manifest_language(state["manifest"]) != languages.code_of_config(config):
        raise BestandError("Installed package language does not match the configuration language. "
                           "An update cannot change the language")
    bound = bindings(config, home, paths, codex, claude, state["bindings"])
    if current != (state["manifest"]["schema_version"] == 2):
        raise BestandError("Inventory/manifest version mismatch")
    expected = targets(paths, config["clients"], bound, state["manifest"])
    if current:
        validate_module_state(state, paths, bound)
        expected.update(hook_targets(state)[0])
        if state["manifest_sha256"] != digest(encoded(state["manifest"])):
            raise BestandError("Manifest digest does not match declared ownership")
    if not isinstance(state["manifest_sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", state["manifest_sha256"]):
        raise BestandError("Invalid manifest hash")
    fields(state["owned"], expected)
    for path, contract in expected.items():
        item = state["owned"][path]
        keys = set(contract) | ({"sha256"} if contract["role"] != "client_link" else set())
        fields(item, keys)
        if any(item[key] != value for key, value in contract.items()):
            raise BestandError("Ownership role, target or manifest hash contradicts the contract")
        if "sha256" in item and (not isinstance(item["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", item["sha256"])):
            raise BestandError("Invalid ownership hash")
    if state["owned"][str(Path(paths["runtime"]) / "paket.json")]["sha256"] != state["manifest_sha256"]:
        raise BestandError("Manifest hash contradicts ownership")
    return state


def verify_manifest(state):
    """Bind ownership to the actually installed manifest before accessing target files."""
    if state["status"] != "installed":
        raise BestandError("No installed inventory with a verifiable runtime manifest")
    path = Path(state["paths"]["runtime"]) / "paket.json"
    raw, token = read_snapshot(path)
    if digest(raw) != state["manifest_sha256"] or decode(raw) != state["manifest"]:
        raise BestandError("Inventory manifest contradicts the verified runtime manifest")
    return token


def check_target(path, item):
    path = Path(path)
    if item is None:
        try:
            fd, name = sicher.parent(path)
        except FileNotFoundError:
            return None
        try:
            try:
                os.stat(name, dir_fd=fd, follow_symlinks=False)
            except FileNotFoundError:
                return None
        finally:
            os.close(fd)
        raise BestandError(f"Unknown occupied target: {path}")
    parent, name = sicher.parent(path)
    try:
        info = os.stat(name, dir_fd=parent, follow_symlinks=False)
        if item["role"] == "client_link":
            if not stat.S_ISLNK(info.st_mode) or os.readlink(name, dir_fd=parent) != item["target"]:
                raise BestandError(f"Link changed: {path}")
        else:
            if not stat.S_ISREG(info.st_mode):
                raise BestandError(f"File type changed: {path}")
            raw, opened = read_snapshot(path, None)
            if opened != identity(info) or digest(raw) != item["sha256"]:
                raise BestandError(f"Own file changed: {path}")
        sicher.assert_directory_at_path(path.parent, parent)
        return identity(info)
    finally:
        os.close(parent)


@contextmanager
def operation_lock(state_dir, *, expected_directory=None):
    """Cooperative lock in the confirmed technical profile area."""
    parent = sicher.directory(state_dir, create=expected_directory is None)
    try:
        flags = os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK
        if expected_directory is None:
            flags |= os.O_CREAT
        else:
            # Restoration requires an existing installation. Never create objects to acquire its lock.
            sicher.check_directory_id(parent, expected_directory)
        fd = os.open("betrieb.lock", flags, 0o600, dir_fd=parent)
    except BaseException:
        os.close(parent)
        raise
    try:
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise BestandError("Operation lock is not a regular file")
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise BestandError("Another AIOS operation is running") from error
        current = os.stat("betrieb.lock", dir_fd=parent, follow_symlinks=False)
        if not stat.S_ISREG(current.st_mode) or identity(current) != identity(os.fstat(fd)):
            raise BestandError("Operation lock changed")
        sicher.assert_directory_at_path(Path(state_dir), parent)
        yield
    finally:
        os.close(fd)
        os.close(parent)


def check_restoration_exchange(parent, path, archive, slot, previous, prepared):
    """A swap preserves both objects but does not condition the move on their identities."""
    def observe():
        return (fingerprint(os.stat(path.name, dir_fd=parent, follow_symlinks=False)),
                fingerprint(os.stat(slot.name, dir_fd=archive, follow_symlinks=False)))

    def matches(location, stamp, expected):
        # Never open an unexpected object, including a symlink substituted at the last instant.
        return (stat.S_ISREG(stamp[4]) and stamp[7] == 1 and tuple(stamp[:4]) == expected[1]
                and read_snapshot(location, private=True) == expected)

    live, held = observe()
    published = matches(path, live, prepared)
    captured = matches(slot, held, previous)
    if published and captured:
        return
    if not (published or captured):
        raise BestandError(f"Unrecognized journal objects. Check both {path} and {slot}")

    # One verified counterpart anchors a single compensating swap. Do not retry
    # if another writer has changed either name or directory in the meantime.
    sicher.assert_directory_at_path(path.parent, parent)
    sicher.assert_directory_at_path(slot.parent, archive)
    if observe() != (live, held):
        raise BestandError(f"Journal objects changed again. Check both {path} and {slot}")
    sicher.exchange_move_at(parent, path.name, archive, slot.name)
    os.fsync(archive)
    os.fsync(parent)
    if observe() != (held, live):
        raise BestandError(f"Journal reversal uncertain. Check both {path} and {slot}")
    raise BestandError(f"Journal conflict. Exchange reversed, both objects retained at {path} and {slot}")


def publish(path, value, previous=None, *, prepared=None, directories=None):
    """Publish a journal atomically, retaining its predecessor inside this operation's backup."""
    path = Path(path)
    base = path.parent / "sicherungen" / str(uuid.UUID(value["id"]))
    slot = base / ("journal-" + uuid.uuid4().hex + ".json")
    parent, name = sicher.parent(path)
    try:
        if directories is not None:
            sicher.check_directory_id(parent, directories[path.parent])
        archive = sicher.directory(base)
        try:
            expected = directories[base] if directories is not None else None
            if expected is not None:
                sicher.check_directory_id(archive, expected)
            data = encoded(value)
            created = sicher.exclusive_file(slot, data, expected_parent=expected)
            snapshot = read_snapshot(slot, private=True)
            if snapshot[0] != data or snapshot[1][:2] != (created.st_dev, created.st_ino):
                raise BestandError("Prepared metadata was changed")
            if prepared is not None:
                prepared(snapshot)
            sicher.assert_directory_at_path(path.parent, parent)
            sicher.assert_directory_at_path(base, archive)
            if previous is None:
                sicher.exclusive_move_at(archive, slot.name, parent, name)
            else:
                if read_snapshot(path, private=True) != previous:
                    raise BestandError("Journal was changed")
                if directories is not None and read_snapshot(slot, private=True) != snapshot:
                    raise BestandError("Prepared restoration journal was changed")
                sicher.exchange_move_at(archive, slot.name, parent, name)
                if directories is not None:
                    check_restoration_exchange(parent, path, archive, slot, previous, snapshot)
                else:
                    captured = os.stat(slot.name, dir_fd=archive, follow_symlinks=False)
                    if identity(captured) != previous[1] or read_snapshot(slot, private=True) != previous:
                        raise BestandError(f"Unexpected metadata object retained at {slot}")
            if read_snapshot(path, private=True) != snapshot:
                raise BestandError("Published metadata was replaced")
            os.fsync(archive)
            os.fsync(parent)
            sicher.assert_directory_at_path(base, archive)
            sicher.assert_directory_at_path(path.parent, parent)
        finally:
            os.close(archive)
    finally:
        os.close(parent)
