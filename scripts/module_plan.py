"""Compute desired package state without touching a client, scheduler or server."""

import copy
from module_contract import validate_selection
import os
from pathlib import Path

import build_package
import check_config
from client_mapping import mapping, render_agent, rule_content
import install_plan
import languages
from module_contract import require
import module_layout
import module_sources
import package_inventory as inventory
from operation_proof import active


def source_roots(config, paths, home, bound, old, sources, selected):
    roots = old.get("sources", {}) if active(old) else {}
    ids = set(roots) | set(selected)
    require(len(selected) == len(set(selected)), "Repeated module selection")
    require(Path(paths["source"]) == build_package.PACKAGE.resolve(strict=True),
            "paths.source must point to this source package")
    extras = {raw for raw in roots.values() if raw != paths["source"]}
    protected = [*paths.values(), *bound.values()]
    for group in check_config.ROOT_FIELDS:
        protected.extend(check_config.parse_path(path, group, home) for path in config["paths"][group])
    for raw in sources:
        path = Path(raw)
        require(str(path) not in extras or str(path) in roots.values(), "Duplicate module source")
        extras.add(str(path))
    for raw in extras:
        path = Path(raw)
        require(path.is_absolute() and ".." not in path.parts and
                not any(check_config.overlaps(path, Path(area)) for area in protected),
                "Module source overlaps a protected area or is not absolute")
    found = module_sources.discover(build_package.PACKAGE, sorted(extras), ids)
    require(all(found[name] == raw for name, raw in roots.items()), "Installed module source changed")
    return found


def preview_install(config, home, bound, reinstall):
    result = install_plan.plan(config, home, bound.get("codex"), bound.get("claude-code"),
                               allow_empty_runtime=reinstall)
    problems = result["conflicts"] + result["clarifications"]
    require(not problems, "Pre-installation plan contains conflicts: " + " | ".join(problems))


def check_client_paths(bound, explicit):
    for client, variable in (("codex", "CODEX_HOME"), ("claude-code", "CLAUDE_CONFIG_DIR")):
        if client not in bound:
            continue
        if client == "codex":
            conflict = install_plan.inspect_path(Path(bound[client]) / "AGENTS.override.md")
            require(not conflict, "Occupied Codex override")
        if not explicit.get(client) and os.environ.get(variable):
            require(os.environ[variable] == bound[client], f"Confirm the client path for {variable}")


def build(config, home, paths, bound, old, sources, selected, config_path):
    lang = languages.of_config(config)
    roots = source_roots(config, paths, home, bound, old, sources, selected)
    snapshot = build_package.source_snapshot(lang.code, roots=roots, clients=config["clients"])
    contents = build_package.package_contents(snapshot, lang.code)
    runtime = Path(paths["runtime"])
    manifest_bytes = contents[Path("paket.json")]
    manifest = inventory.decode(manifest_bytes)
    owned = inventory.targets(paths, config["clients"], bound, manifest)
    writes = {str(runtime / rel): data for rel, data in contents.items()}
    generated = rule_content(contents[Path(lang.core_path)], runtime, config_path, lang.code)
    require(len(generated.decode()) <= 12000, "Generated client rule exceeds 12000 characters")
    for path, target in owned.items():
        if target["role"] == "client_rule":
            writes[path] = generated
        elif target["role"] == "client_agent":
            client = target["client"]
            writes[path] = render_agent(contents[Path(target["source"])], client, mapping(client), snapshot.warnings)
        if target["role"] != "client_link":
            target["sha256"] = inventory.digest(writes[path])
    state = {"schema_version": 3, "status": "installed", "home": str(home), "paths": paths,
             "clients": config["clients"], "bindings": bound, "manifest": manifest,
             "manifest_sha256": inventory.digest(manifest_bytes), "owned": owned, "sources": roots,
             "commands": inventory.commands_for(manifest, paths, config["clients"], bound),
             "activation": continued_activation(old, manifest)}
    return state, writes, snapshot


def module_payloads(manifest):
    """Contributions outside modules/<id> still belong to their contributing module."""
    result = {name: {} for name in manifest["modules"]}
    for entry in manifest["files"]:
        result[entry["owner"]][entry["path"]] = entry["sha256"]
    return result


def continued_activation(old, manifest):
    activation = inventory.inactive(inventory.module_contracts(manifest))
    if active(old) and old["schema_version"] == 3:
        before = module_payloads(old["manifest"])
        for name, files in module_payloads(manifest).items():
            if before.get(name) == files:
                activation[name] = copy.deepcopy(old["activation"][name])
    return activation


def remove(old, selected):
    """Use only the verified installed manifest. Uninstall also works with offline sources."""
    state = copy.deepcopy(old)
    if not selected:
        state["status"] = "uninstalled"
        if "activation" in state:
            state["activation"] = inventory.inactive(inventory.module_contracts(state["manifest"]))
        return state, {}
    require(old["schema_version"] == 3, "Only a full removal is supported for old packages")
    require("kern" not in selected and set(selected) <= state["sources"].keys(), "Invalid module selection")
    manifest = state["manifest"]
    for name in set(selected):
        del state["sources"][name], manifest["modules"][name]
    modules = inventory.module_contracts(manifest)
    validate_selection(modules, state["sources"], state["clients"])
    points = module_layout.active_points(modules)
    manifest["files"] = [entry for entry in manifest["files"] if entry["owner"] in modules and
                         (not entry["path"].startswith("extensions/") or
                          "/".join(entry["path"].split("/")[1:3]) in points)]
    state["activation"] = continued_activation(old, manifest)
    paths = state["paths"]
    expected = inventory.targets(paths, state["clients"], state["bindings"], manifest)
    state["owned"] = {path: state["owned"][path] for path in expected}
    state["commands"] = inventory.commands_for(manifest, paths, state["clients"], state["bindings"])
    manifest_path = str(Path(paths["runtime"]) / "paket.json")
    data = build_package.manifest_bytes(manifest)
    state["manifest_sha256"] = state["owned"][manifest_path]["sha256"] = inventory.digest(data)
    return state, {manifest_path: data}
