"""Pure layout shared by the package builder and the installed-state verifier."""

from pathlib import Path, PurePosixPath
import re

import check_config
from client_mapping import frontmatter, mapping
from module_contract import ContractError, command_args, components, licenses, python_operands, require, script_argument
from package_rules import allowed_source, valid_relative


def effective(contract, preferred):
    return preferred if preferred in contract["languages"] else contract["languages"][0]


def selection(modules, language):
    return {name: {"contract": module, "language": effective(module, language)}
            for name, module in sorted(modules.items())}


def active_points(modules):
    return {f"{name}/{point}" for name, contract in modules.items()
            for point in contract.get("extension_points", [])}


def selected(source, lang):
    return source[lang] if isinstance(source, dict) else source


def roots(contract, lang):
    """Every allowed source and its kind. Duplicate destinations are never merged."""
    for group, source in components(contract):
        if group != "extends":
            yield group, selected(source, lang)


def matches(raw, prefix):
    return raw == prefix or raw.startswith(prefix + "/")


def license_paths(contract):
    return {path for info in licenses(contract) for path in info.get("files", [])}


def install_paths(contract, files, lang, points, warnings):
    name = contract["id"]
    destinations = {}

    def add(source, destination):
        require(source not in destinations, f"Overlapping declarations in {name}: {source}")
        destinations[source] = destination

    prefix = f"modules/{name}/"
    add("modul.json", prefix + "modul.json")
    for group, path in roots(contract, lang):
        found = [raw for raw in files if matches(raw, path)]
        require(found, f"{name}: declared path missing: {path}")
        if group in ("agents", "rules", "hooks", "statuslines"):
            require(found == [path], f"Expected a single {group} file")
        if group == "skills":
            require(path + "/SKILL.md" in found, f"{name}: SKILL.md missing")
        for raw in found:
            add(raw, prefix + raw)
    for group in ("setup", "jobs", "mcp"):
        for item in contract.get(group, []):
            args = command_args(item)
            script = script_argument(args)
            _, literal = python_operands(args)
            for index, arg in enumerate(args[1:], 1):
                if index == literal:
                    continue
                path = arg.removeprefix("./")
                if index == script:
                    require(path in destinations, f"Missing installed command path in {name}/{group}: {path}")
                elif "/" in arg or arg.endswith((".py", ".js", ".sh", ".mjs", ".rb")):
                    require(any(matches(raw, path) for raw in destinations),
                            f"Missing installed command path in {name}/{group}: {path}")
    for agent in contract.get("agents", []):
        path = agent["source"][lang]
        fields, body = frontmatter(files[path][0])
        require(fields["name"] == agent["id"], f"Agent name differs from declared ID: {path}")
        require(body.strip() and "model_class" in fields, f"Incomplete agent source: {path}")
    for item in contract.get("extends", []):
        path = selected(item["source"], lang)
        require(path in files, f"Extension file missing in {name}")
        point = item["point"]
        if point not in points:
            warnings.append(f"{name}: contribution to {point} deferred until the provider is installed")
            add(path, None)
        else:
            add(path, f"extensions/{point}/{name}/{PurePosixPath(path).name}")
    for path in license_paths(contract):
        require(path in files, f"Missing license file: {path}")
        code, sep, relative = path.partition("/")
        localized = lang + "/" + relative
        if (sep and code in {"de", "en"} - {lang} and localized in license_paths(contract)
                and localized in files and files[path][0] == files[localized][0]):
            # Only collapse two byte-identical notices for the same translated skill.
            continue
        if path not in destinations:
            add(path, prefix + path)
        require(destinations[path] == prefix + path, "License cannot be a conditional contribution")
    return destinations


def check_files(contract, files, preferred, points, warnings):
    name = contract["id"]
    tables = {}
    covered = set()
    for lang in contract["languages"]:
        report = warnings if lang == preferred else []
        table = install_paths(contract, files, lang, points, report)
        used = {value for value in table.values() if value is not None}
        require(len(used) == sum(value is not None for value in table.values()), "Duplicate module destination")
        tables[lang] = table
        covered.update(table)
    for raw in sorted(files.keys() - covered):
        allowed = re.fullmatch(r"(?:README|NOTICE|LICENSE)(?:[.-][A-Za-z0-9._-]+)?", raw)
        require(allowed, f"Undeclared file in {name}: {raw}")
    for info in licenses(contract):
        if info["status"] == "licensed":
            notice = b"\n".join(files[path][0] for path in info["files"]).lower()
            require(b"copyright" in notice and len(notice.strip()) > 60, f"Incomplete copyright or license in {name}")
            if info["spdx"] == "MIT":
                require(all(s in notice for s in (b"permission is hereby granted", b"without warranty",
                                                  b"the above copyright notice")), "Incomplete MIT license")
    return tables[preferred]


def limit(contract, actual, bound, label, warnings):
    if actual > bound:
        message = f"{contract['id']}: {label} exceeds {bound} characters ({actual})"
        require(contract["class"] != "A", message)
        warnings.append(message)


def inspect_skills(contract, files, lang, warnings):
    # Only the source checkout inspects skill text. The installed verifier checks
    # the manifest and hashes and must still work with the original runtime file set.
    from skill_frontmatter import implicit_invocation, parse

    count = 0
    invocation = {}
    for skill in contract.get("skills", []):
        path = skill["source"][lang]
        raw = files[path + "/SKILL.md"][0]
        try:
            fields, body = parse(raw)
        except ContractError as error:
            raise ContractError(f"{contract['id']}/{path}/SKILL.md: {error}") from error
        require(body.strip() and fields["name"] == PurePosixPath(path).name,
                f"Skill name and directory differ: {path}")
        if lang == "de" and contract["class"] == "A":
            require(fields["name"] == skill["id"], "Class A skill ID must be the German name")
        limit(contract, len(raw.decode()), 6000, path + "/SKILL.md", warnings)
        size = len(fields["description"])
        limit(contract, size, 300, path + " description", warnings)
        count += size
        policy = files.get(path + "/agents/openai.yaml")
        disabled = fields.get("disable-model-invocation", "false") == "true"
        implicit = True
        if policy:
            try:
                implicit = implicit_invocation(policy[0])
            except ContractError as error:
                raise ContractError(f"{contract['id']}/{path}/agents/openai.yaml: {error}") from error
        require(disabled != implicit, f"Inconsistent invocation policy in {path}")
        invocation[skill["id"]] = implicit
        for other, (data, _) in files.items():
            if other.startswith(path + "/") and other != path + "/SKILL.md":
                relative = other[len(path) + 1:]
                if PurePosixPath(other).suffix.lower() == ".woff2":
                    require(data.startswith(b"wOF2"), f"Invalid WOFF2 signature in {other}")
                else:
                    try:
                        length = len(data.decode("utf-8"))
                    except UnicodeError as error:
                        raise ContractError(f"Invalid UTF-8 in {contract['id']}/{other}") from error
                    limit(contract, length, 12000, other, warnings)
                if relative not in body:
                    message = f"{path}: missing reference to {relative} in SKILL.md"
                    require(contract["class"] != "A", message)
                    warnings.append(message)
    return count, invocation


def context(modules, files, clients, language, warnings):
    totals = {client: 0 for client in clients}
    core_counts = {"de": 0, "en": 0}
    for name, contract in modules.items():
        invocation = None
        for code in contract["languages"]:
            size, current = inspect_skills(contract, files[name], code, warnings)
            require(invocation is None or current == invocation, f"Invocation differs by language in {name}")
            invocation = current
            if name in ("kern", "aios-coding"):
                core_counts[code] += size
            if code == effective(contract, language):
                for client in set(clients) & set(contract["clients"]):
                    totals[client] += size
    for code, size in core_counts.items():
        require(size <= 5000, f"Combined core and coding descriptions exceed 5000 characters for {code}")
    for client, size in totals.items():
        if size > 8000:
            warnings.append(f"{client}: skill descriptions exceed 8000 characters ({size})")
    return totals


def unique_paths(paths):
    """Guard against case, Unicode and file-vs-directory aliases across all owners."""
    seen, parents = set(), set()
    for raw in paths:
        key = check_config.comparable_parts(Path(raw))
        ancestors = {key[:i] for i in range(1, len(key))}
        require(key not in seen and key not in parents and not ancestors & seen, f"Target collision: {raw}")
        seen.add(key)
        parents.update(ancestors)


def client_layout(modules, runtime, clients, bound, language, entries):
    targets, commands = {}, {}
    points = active_points(modules)

    def put(path, **item):
        require(str(path) not in targets, f"Duplicate client path {path}")
        targets[str(path)] = item

    for client in clients:
        adapter = mapping(client)
        put(Path(bound[client]) / adapter["rule"], owner="kern", role="client_rule", client=client)
    for name, contract in sorted(modules.items()):
        lang = effective(contract, language)
        prefix = f"modules/{name}/"
        for group in ("skills", "agents"):
            for item in contract.get(group, []):
                source = item["source"][lang]
                skill = group == "skills"
                command = PurePosixPath(source).name if skill else item["id"]
                require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", command), "Unsafe command")
                require(command not in commands, f"Command collision: {command}")
                commands[command] = name
                rel = prefix + source
                require(rel + ("/SKILL.md" if skill else "") in entries, "Missing command source in manifest")
                for client in sorted(set(clients) & set(contract["clients"])):
                    adapter = mapping(client)
                    if skill:
                        base = (Path(bound["codex_skills"]) if client == "codex" else
                                Path(bound[client]) / Path(adapter["skills"]).name)
                        put(base / command, owner=name, role="client_link", client=client,
                            target=str(runtime / rel))
                    else:
                        path = Path(bound[client]) / adapter["agents"] / (command + adapter["agent_suffix"])
                        put(path, owner=name, role="client_agent", client=client, source=rel)
        for extension in contract.get("extends", []):
            point = extension["point"]
            if point in points:
                filename = PurePosixPath(selected(extension["source"], lang)).name
                require(f"extensions/{point}/{name}/{filename}" in entries, "Missing active extension")
    return targets, commands


def declared_target(raw, owner, modules, language):
    """Re-derive the permitted scope from the contract, never from an owned path."""
    if owner not in modules or not valid_relative(raw):
        return False
    contract = modules[owner]
    lang = effective(contract, language)
    prefix = f"modules/{owner}/"
    if raw.startswith(prefix):
        relative = raw[len(prefix):]
        if not allowed_source(relative, core=owner == "kern") or "tests" in relative.casefold().split("/"):
            return False
        return (relative == "modul.json" or relative in license_paths(contract) or
                any(relative == path or (group in ("skills", "tools", "resources") and matches(relative, path))
                    for group, path in roots(contract, lang)))
    for extension in contract.get("extends", []):
        point = extension["point"]
        filename = PurePosixPath(selected(extension["source"], lang)).name
        if point in active_points(modules) and raw == f"extensions/{point}/{owner}/{filename}":
            return True
    return False
