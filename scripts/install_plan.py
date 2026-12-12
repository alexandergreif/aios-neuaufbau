#!/usr/bin/env python3
"""Create a read-only pre-installation plan for a later AIOS installation."""

import argparse
import json
import os
from pathlib import Path
import re
import stat
import sys

import build_package
from client_mapping import mapping
import safe_files
import check_config as pruefer
import languages
import package_inventory as bestand
from setup_profile import reject_symlink_components


class PlanError(ValueError):
    pass


def existing_mode(path):
    try:
        return path.lstat().st_mode
    except FileNotFoundError:
        return None


def inspect_path(path, expected="absent"):
    """Check only target and parent metadata, without opening their contents."""
    path = Path(path)
    current = Path(path.anchor)
    for component in path.parts[1:-1]:
        current /= component
        mode = existing_mode(current)
        if mode is None:
            break
        if stat.S_ISLNK(mode):
            return f"Symlink in parent path: {current}"
        if not stat.S_ISDIR(mode):
            return f"File instead of folder in parent path: {current}"
    mode = existing_mode(path)
    if mode is None:
        return None
    if stat.S_ISLNK(mode):
        return f"Symlink at target: {path}"
    if expected == "directory":
        return None if stat.S_ISDIR(mode) else f"File instead of folder: {path}"
    return f"Target already exists: {path}"


def skill_names(language=languages.DEFAULT):
    lang = languages.get(language)
    skills = build_package.PACKAGE / lang.source / lang.skills
    reject_symlink_components(skills)
    if not skills.is_dir() or skills.is_symlink():
        raise PlanError("Package skill folder missing or a symlink")
    names = []
    for child in sorted(skills.iterdir()):
        mode = existing_mode(child)
        if stat.S_ISLNK(mode):
            raise PlanError("Symlink in the package skill folder")
        if not stat.S_ISDIR(mode):
            continue
        source = child / "SKILL.md"
        source_mode = existing_mode(source)
        if source_mode is None:
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", child.name) or not stat.S_ISREG(source_mode):
            raise PlanError("Invalid package skill source")
        names.append(child.name)
    return names


def client_dir(raw, default, label):
    if raw is None:
        return default
    path = Path(raw)
    if not path.is_absolute() or str(path).startswith("//") or ".." in path.parts:
        raise PlanError(f"{label} must be an absolute path")
    return path


def plan(config, home, codex_home=None, claude_config_dir=None, environ=None, allow_empty_runtime=None):
    environ = os.environ if environ is None else environ
    pruefer.validate(config, home)
    language = languages.code_of_config(config)
    paths = {name: pruefer.parse_path(config["paths"][name], f"paths.{name}", home)
             for name in ("source", "runtime", "profile", "output")}
    codex = client_dir(codex_home, home / mapping("codex")["root"], "--codex-home")
    claude = client_dir(claude_config_dir, home / mapping("claude-code")["root"], "--claude-config-dir")
    names = skill_names(language)
    conflicts = []
    clarifications = []
    observations = []
    rules = []
    links = []

    if allow_empty_runtime is None:
        # Standalone preview and the applying command share the same proof.
        import package_operations
        profile_config = paths["profile"] / languages.get(language).config_name
        state_dir = paths["profile"] / languages.get(language).state_dir
        allow_empty_runtime = False
        if inspect_path(state_dir, "directory"):
            conflicts.append("Unsafe state directory")
        elif state_dir.exists():
            try:
                ctx = package_operations.context(profile_config, home, codex_home, claude_config_dir)
                if ctx["config"] != config:
                    raise PlanError("Configuration differs from the profile")
                old, _ = package_operations.completed(ctx)
                if old and old["status"] == "installed":
                    raise PlanError("Package already installed")
                allow_empty_runtime = bool(old)
                if old:
                    codex = Path(old["bindings"].get("codex", codex))
                    claude = Path(old["bindings"].get("claude-code", claude))
            except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
                conflicts.append(f"Unverified installation state: {error}")

    selected_dirs = []
    if "claude-code" in config["clients"]:
        selected_dirs.append(("Claude", claude))
    if "codex" in config["clients"]:
        selected_dirs.append(("Codex", codex))
    for label, directory in selected_dirs:
        if pruefer.comparable_parts(directory) in (pruefer.comparable_parts(Path("/")),
                                                    pruefer.comparable_parts(home)):
            conflicts.append(f"{label} folder must be neither the system root nor the home folder: {directory}")
        for area, area_path in paths.items():
            if pruefer.overlaps(directory, area_path):
                conflicts.append(f"{label} folder overlaps with paths.{area}: {directory}")
    if len(selected_dirs) == 2 and pruefer.overlaps(claude, codex):
        conflicts.append("Claude and Codex folders overlap")
    if "codex" in config["clients"]:
        codex_skill_base = home / mapping("codex")["skills"]
        issue = inspect_path(codex_skill_base, "directory")
        if issue:
            conflicts.append(f"Codex skill base: {issue}")
        for area, area_path in paths.items():
            if pruefer.overlaps(codex_skill_base, area_path):
                conflicts.append(f"Codex skill base overlaps with paths.{area}: {codex_skill_base}")
        for label, directory in selected_dirs:
            if pruefer.overlaps(codex_skill_base, directory):
                conflicts.append(f"Codex skill base overlaps with the {label} folder: {codex_skill_base}")

    for label, path, expected in (("Runtime", paths["runtime"], "directory" if allow_empty_runtime else "absent"),
                                  ("Output", paths["output"], "directory"),
                                  ("Profile", paths["profile"], "directory")):
        issue = inspect_path(path, expected)
        if issue:
            conflicts.append(f"{label}: {issue}")
        elif path.exists():
            if label == "Runtime" and allow_empty_runtime:
                directory = safe_files.directory(path)
                try:
                    if os.listdir(directory):
                        conflicts.append("Runtime is not empty")
                finally:
                    os.close(directory)
            else:
                observations.append(f"{label} exists, content unchecked: {path}")

    if "claude-code" in config["clients"]:
        issue = inspect_path(claude, "directory")
        if issue:
            conflicts.append(f"Claude folder: {issue}")
        metadata = [claude / "settings.json", claude / ".mcp.json"]
    else:
        metadata = []
    if "codex" in config["clients"]:
        issue = inspect_path(codex, "directory")
        if issue:
            conflicts.append(f"Codex folder: {issue}")
        override = codex / "AGENTS.override.md"
        issue = inspect_path(override)
        if issue:
            conflicts.append(f"Codex override: {issue}")
        metadata.append(codex / "config.toml")

    try:
        bound = bestand.bindings(config, home, {key: str(value) for key, value in paths.items()},
                                 str(codex), str(claude))
    except (ValueError, OSError) as error:
        conflicts.append(str(error))
        bound = {}

    if bound:
        for target, item in bestand.client_targets(paths["runtime"], config["clients"], names, bound, language).items():
            if item["role"] == "client_rule":
                rules.append({"client": item["client"], "target": target,
                              "source": str(paths["runtime"] / Path(target).name)})
            else:
                links.append({"client": item["client"], "name": Path(target).name,
                              "target": target, "source": item["target"]})

    for item in rules + links:
        issue = inspect_path(item["target"])
        if issue:
            conflicts.append(f"{item['client']} {item.get('name', 'rule')}: {issue}")
    targets = {}
    for item in rules + links:
        key = pruefer.comparable_parts(Path(item["target"]))
        if key in targets:
            conflicts.append(f"Duplicate target for {targets[key]} and {item['client']}: {item['target']}")
        else:
            targets[key] = item["client"]
    for path in metadata:
        issue = inspect_path(path, "directory")
        if issue and not issue.startswith("Target already exists") and "File instead of folder:" not in issue:
            conflicts.append(f"Client metadata: {issue}")
        elif existing_mode(path) is not None:
            observations.append(f"Exists, content and connections unchecked: {path}")

    for key, explicit, default, selected in (("CODEX_HOME", codex_home, codex, "codex"),
                                             ("CLAUDE_CONFIG_DIR", claude_config_dir, claude, "claude-code")):
        env_value = environ.get(key)
        if selected in config["clients"] and explicit is None and env_value and env_value != str(default):
            clarifications.append(f"Clarification needed: {key} differs from the planned client folder: {env_value}. Not adopted automatically.")


    return {"schema_version": 1, "language": language, "clients": config["clients"], "runtime": str(paths["runtime"]),
            "output": str(paths["output"]), "profile": str(paths["profile"]),
            "rules": rules, "skills": links, "observations": observations, "bindings": bound,
            "clarifications": clarifications, "conflicts": conflicts}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path)
    parser.add_argument("--home", type=Path, default=Path.home())
    parser.add_argument("--codex-home")
    parser.add_argument("--claude-config-dir")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        if not args.home.is_absolute() or str(args.home).startswith("//"):
            raise PlanError("--home must be an absolute home folder")
        home = pruefer.resolve_directory_candidate(args.home, "--home")
        if not home.is_dir() or home == Path("/"):
            raise PlanError("--home must be an existing home folder")
        config = bestand.decode(bestand.read_snapshot(args.config.absolute())[0])
        result = plan(config, home, args.codex_home, args.claude_config_dir)
    except (ValueError, OSError) as error:
        print(f"Invalid installation plan: {error}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"Planned runtime: {result['runtime']}")
        print(f"Language of rules and skills: {result['language']}")
        print(f"Output: {result['output']}. Profile stays untouched: {result['profile']}")
        for item in result["rules"]:
            print(f"Rule {item['client']}: {item['source']} -> {item['target']}")
        for item in result["skills"]:
            print(f"Skill {item['client']} {item['name']}: {item['source']} -> {item['target']}")
        for message in result["observations"] + result["clarifications"] + result["conflicts"]:
            print(message)
        print("Pre-installation plan only. No installation or functional check performed.")
    return 1 if result["conflicts"] or result["clarifications"] else 0


if __name__ == "__main__":
    sys.exit(main())
