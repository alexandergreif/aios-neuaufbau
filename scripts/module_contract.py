"""Read the closed, versioned module vocabulary. No dependency or module code is imported."""

import json
from pathlib import Path
import re
import shlex

from check_config import unique_object
from package_rules import allowed_source


class ContractError(ValueError):
    """Invalid or inconsistent module declaration."""


def require(condition, message):
    if not condition:
        raise ContractError(message)


def parse(raw):
    try:
        return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                          parse_constant=lambda _: require(False, "Invalid JSON constant"))
    except (ValueError, UnicodeError, RecursionError) as error:
        raise ContractError("Invalid or ambiguous module JSON") from error


def mapping(name):
    """Only bundled, fixed file names. Module input never selects an arbitrary path."""
    require(name in ("codex", "claude-code", "linux", "darwin", "modul.schema"), "Unknown mapping")
    path = Path(__file__).parent / "mapping" / (name + ".json")
    require(not path.parent.is_symlink() and not path.is_symlink() and path.is_file(), "Unsafe mapping")
    return parse(path.read_bytes())


def check_shape(value, rule, definitions, label):
    """Evaluate the exact JSON Schema keywords used by the bundled fixed schema."""
    if "$ref" in rule:
        return check_shape(value, definitions[rule["$ref"].split("/")[-1]], definitions, label)
    if "oneOf" in rule:
        matches = 0
        for choice in rule["oneOf"]:
            try:
                check_shape(value, choice, definitions, label)
                matches += 1
            except ContractError:
                continue
        require(matches == 1, f"Invalid {label}")
        return
    if "enum" in rule:
        require(value in rule["enum"], f"Unsupported {label}")
        return
    kind = rule["type"]
    require(type(value) is {"integer": int, "object": dict, "array": list, "string": str}[kind],
            f"Wrong type for {label}")
    if kind == "object":
        props = rule["properties"]
        require(set(rule["required"]) <= value.keys() <= props.keys(), f"Missing or unknown field in {label}")
        require(len(value) >= rule.get("minProperties", 0), f"Empty {label}")
        for key, item in value.items():
            check_shape(item, props[key], definitions, f"{label}.{key}")
    elif kind == "array":
        require(len(value) >= rule.get("minItems", 0), f"Empty {label}")
        seen = set()
        for index, item in enumerate(value):
            check_shape(item, rule["items"], definitions, f"{label}[{index}]")
            if rule.get("uniqueItems"):
                token = json.dumps(item, sort_keys=True)
                require(token not in seen, f"Duplicate entry in {label}")
                seen.add(token)
    elif kind == "integer":
        require(value == rule.get("const", value) and
                rule.get("minimum", value) <= value <= rule.get("maximum", value), f"Invalid {label}")
    else:
        require(re.fullmatch(rule["pattern"], value), f"Invalid {label}")
        try:
            value.encode()
        except UnicodeError as error:
            raise ContractError(f"Invalid Unicode in {label}") from error


def version(raw):
    values = tuple(int(part) for part in raw.removesuffix("-dev").split("."))
    return values + (0,) * (4 - len(values))


def command_args(item):
    raw = item["command"]
    try:
        args = shlex.split(raw) if isinstance(raw, str) else raw
    except ValueError as error:
        raise ContractError("Invalid command quoting") from error
    require(args and all(arg and not arg.startswith(("/", "~")) and "\\" not in arg and
                         ".." not in arg.split("/") and not any(c in arg for c in "\x00\r\n")
                         for arg in args), "Unsafe module command")
    return args


def python_program(name):
    return re.fullmatch(r"(?:python|pypy)(?:[0-9]+(?:\.[0-9]+)*)?[td]*", name) is not None


def python_operands(args):
    """Return the indices of a direct script or literal code, excluding its own arguments."""
    if not python_program(args[0]):
        return None, None
    index = 1
    while index < len(args) and re.fullmatch(r"-[bBdEIOqsSuv]+", args[index]):
        index += 1
    if index < len(args) and not args[index].startswith("-"):
        return index, None
    if index + 1 < len(args) and args[index] == "-c":
        return None, index + 1
    return None, None


def script_argument(args):
    """Find a direct script operand, including a file without an extension."""
    if python_program(args[0]):
        return python_operands(args)[0]
    if args[0] in {"ruby", "node", "bash", "sh", "zsh", "perl"}:
        for index, value in enumerate(args[1:], 1):
            if value in {"-c", "-m", "-e", "--eval", "-p", "--print"}:
                break  # Inline code or a module name, not a script path.
            if not value.startswith("-"):
                return index
    return None


def distinct(entries, key="id"):
    ids = {item[key] for item in entries}
    require(len(ids) == len(entries), f"Duplicate {key} in module contract")
    return ids


def components(contract):
    for group in ("skills", "agents", "resources", "tools", "extends"):
        for item in contract.get(group, []):
            yield group, item["source"]
    for group in ("hooks", "statuslines"):
        for entry in contract.get(group, []):
            yield group, entry["script"]
    if "rules" in contract:
        yield "rules", contract["rules"]


def licenses(contract):
    for item in [contract] + [entry for group in ("skills", "agents", "tools", "resources")
                              for entry in contract.get(group, [])]:
        origin = item.get("origin", contract["origin"])
        license_info = item.get("license", contract["license"])
        require(license_info["status"] != "unclear", "Unclear license")
        if origin["type"] == "third-party":
            require(license_info["status"] == "licensed", "Third-party license required")
        elif item is not contract and "origin" in item and contract["origin"]["type"] == "third-party":
            require("license" in item, "Explicit license required for a different origin")
        yield license_info


def validate(contract, expected_id, schema=None):
    schema = mapping("modul.schema") if schema is None else schema
    check_shape(contract, schema, schema["$defs"], "modul.json")
    core = expected_id == "kern"
    require(contract["id"] == expected_id, "Module ID and directory disagree")
    require(core == ("core" not in contract) and core == ("rules" in contract), "Invalid core or rules")
    if expected_id in ("kern", "aios-coding"):
        require(contract["class"] == "A", "Public modules must be class A")
    require(not core or not contract.get("requires", {}).get("modules"), "Core must remain independent")
    langs = set(contract["languages"])
    if contract["class"] == "A":
        require(langs == {"de", "en"}, "Class A needs both languages")
    for group in ("skills", "agents", "tools", "resources", "hooks", "statuslines", "mcp", "jobs", "setup"):
        entries = contract.get(group, [])
        distinct(entries)
        for item in entries:
            require(not set(item.get("needs", ())) & set(item.get("uses", ())), "Capability both needed and optional")
    if expected_id == "aios-coding":
        for hook in contract.get("hooks", []):
            require(hook["event"] in ("before-edit", "before-commit"), "Unsupported coding hook")
    declared = set()
    for group, source in components(contract):
        if isinstance(source, dict):
            require(set(source) == langs, f"Incomplete translations in {group}")
            declared.update(source)
            for code, path in source.items():
                require(path.split("/")[0] not in {"en", "de"} - {code}, "Wrong source language")
        else:
            if source.split("/")[0] in {"de", "en"}:
                declared.add(source.split("/")[0])
                require(len(langs) == 1, f"Language-specific {group} needs translations")
        for path in source.values() if isinstance(source, dict) else [source]:
            require(allowed_source(path, core=core) and path.split("/")[0] != "tests" and
                    path != "modul.json", f"Unsafe {group} source")
    require(not declared or declared == langs, "Declared and available languages disagree")
    for item in licenses(contract):
        for path in item.get("files", []):
            require(allowed_source(path, core=core) and path.split("/")[0] != "tests", "Unsafe license path")
    requires = contract.get("requires", {})
    require(expected_id not in distinct(requires.get("modules", [])), "Module cannot require itself")
    programs = distinct(requires.get("runtime", []), "name")
    for kind in ("setup", "mcp", "jobs"):
        for item in contract.get(kind, []):
            args = command_args(item)
            require(args[0] in programs, f"Undeclared executable in {kind}")
    for job in contract.get("jobs", []):
        require(job["client"] in contract["clients"], "Job client not supported by this module")
        schedule(job["schedule"])
    return contract


def schedule(raw):
    parts = raw.split(" ")
    bounds = ((0, 59), (0, 23), (1, 31), (1, 12), (0, 6))
    require(len(parts) == 5 and all(v == "*" or lo <= int(v) <= hi for v, (lo, hi) in zip(parts, bounds)),
            "Invalid schedule")
    require("*" in (parts[2], parts[4]), "Ambiguous day of month and weekday")
    return parts


def validate_selection(modules, roots, clients):
    """Check all relationships before building any target, including after removal."""
    require("kern" in modules and modules.keys() == roots.keys(), "Missing core or module source")
    core = version(modules["kern"]["version"])
    classes = {}
    pending = {}
    for name, contract in modules.items():
        require(classes.setdefault(roots[name], contract["class"]) == contract["class"],
                "Different classes in the same source")
        require((roots[name] == roots["kern"]) == (contract["class"] == "A"),
                "Module class contradicts the core source")
        require(set(contract["clients"]) & set(clients), f"No supported client for {name}")
        if name != "kern":
            limits = contract["core"]
            require(version(limits["min"]) <= core and
                    ("below" not in limits or core < version(limits["below"])), f"Incompatible core for {name}")
        deps = contract.get("requires", {}).get("modules", [])
        pending[name] = {dep["id"] for dep in deps}
        for dep in deps:
            other = dep["id"]
            require(other in modules, f"{name} requires {other}")
            require(other in ("kern", "aios-coding") and roots[other] == roots["kern"] or
                    roots[name] == roots[other], f"Forbidden cross-source dependency of {name}")
            require(version(modules[other]["version"]) >= version(dep["min"]),
                    f"Insufficient dependency version for {name}")
    while pending:
        ready = {name for name, deps in pending.items() if not deps & pending.keys()}
        require(ready, "Cyclic module dependency")
        for name in ready:
            del pending[name]


def capabilities(catalog, modules):
    require(isinstance(catalog, list) and catalog and
            all(isinstance(cap, str) and re.fullmatch(r"[a-z][a-z0-9-]*\.(read|prepare|write)", cap)
                for cap in catalog) and len(set(catalog)) == len(catalog), "Invalid capability catalog")
    for name, contract in modules.items():
        for group in ("skills", "jobs", "mcp"):
            for item in contract.get(group, []):
                for key in ("needs", "uses", "provides"):
                    require(set(item.get(key, [])) <= set(catalog), f"Unknown capability in {name}")
