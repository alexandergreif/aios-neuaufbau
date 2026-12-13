"""Deterministic client files and host checks. No discovery by calling a client or service."""

import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys

from urllib.parse import quote

import languages
from module_contract import ContractError, mapping, require, schedule, version


def frontmatter(data):
    """AIOS authoring subset: one plain or JSON quoted string per key."""
    try:
        raw = data.decode("utf-8")
    except UnicodeError as error:
        raise ContractError("Invalid UTF-8 in client source") from error
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", raw, re.DOTALL)
    require(match, "Missing client front matter")
    fields = {}
    for line in match[1].splitlines():
        key, sep, value = line.partition(":")
        require(sep and re.fullmatch(r"[a-z][a-z0-9_-]*", key) and key not in fields, "Invalid client field")
        value = value.strip()
        if value.startswith('"'):
            value = json.loads(value)
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1].replace("''", "'")
        require(isinstance(value, str) and value.strip() and not any(ord(c) < 32 for c in value),
                "Empty or invalid client field")
        fields[key] = value
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", fields.get("name", "")) and
            "description" in fields, "Name and description are required")
    return fields, raw[match.end():]


def render_agent(data, client, settings, warnings):
    fields, body = frontmatter(data)
    expected = {"name", "description", "model_class"}
    require(expected <= fields.keys() and body.strip(), "Incomplete agent source")
    for extra in sorted(fields.keys() - expected):
        warnings.append(f"{client}: unsupported agent field {extra} omitted")
    names = settings["agent_fields"]
    model = settings["models"].get(fields["model_class"])
    require(set(names) == {"name", "description", "body"} and model is not None,
            f"Warning: {client} agent mapping not approved. No agent file generated")
    rule = settings["format"]
    require(rule in ("markdown", "toml") and all(re.fullmatch("[a-z_]+", item) for item in names.values())
            and len(set(names.values())) == 3 and not set(names.values()) & set(model),
            "Invalid agent field mapping")
    output = {names[key]: fields[key] for key in ("name", "description")}
    for key, value in sorted(model.items()):
        require(re.fullmatch("[a-z_]+", key) and isinstance(value, str), "Invalid model mapping")
        output[key] = value
    if rule == "toml":
        output[names["body"]] = body
        # JSON basic strings are TOML basic strings when literal DEL is escaped.
        return "".join(f"{key} = {quoted(value)}\n" for key, value in output.items()).encode()
    header = "".join(f"{key}: {quoted(value)}\n" for key, value in output.items())
    return ("---\n" + header + "---\n" + body).encode()


def quoted(value):
    return json.dumps(value, ensure_ascii=False).replace("\x7f", "\\u007f")


def runtime_program(name, host):
    """Use only the declared executable name, never a path from a module."""
    actual = host["tools"].get(name, name)
    exe = sys.executable if actual == "python3" else shutil.which(actual)
    require(exe and Path(exe).is_absolute(), f"Required tool unavailable: {name}")
    return exe


def check_tool(tool, host):
    name = tool["name"]
    exe = runtime_program(name, host)
    if "min" not in tool:
        return
    if name == "python3":
        found = ".".join(str(number) for number in sys.version_info[:3])
    else:
        flags = host["versions"].get(name)
        require(flags, f"No safe version check for {name}")
        # Never launch a module or arbitrary search-path executable during preview.
        require(Path(exe).parent in [Path("/usr/bin"), Path("/bin"), Path("/opt/homebrew/bin"),
                                      Path("/usr/local/bin")], f"Untrusted version probe for {name}")
        try:
            result = subprocess.run([exe, *flags], stdin=subprocess.DEVNULL, capture_output=True,
                                    cwd="/", env={"PATH": os.defpath}, timeout=5)
        except (OSError, subprocess.TimeoutExpired) as error:
            raise ContractError(f"Unable to check {name} version") from error
        part = re.search(rb"\b[vV]?(\d+(?:\.\d+){0,3})", result.stdout)
        require(result.returncode == 0 and part, f"Unknown {name} version")
        found = part[1].decode("ascii")
    require(version(found) >= version(tool["min"]), f"Required tool is too old: {name}")


def host_mapping(platform=None):
    platform = platform or sys.platform
    require(platform == "darwin" or platform.startswith("linux"), "Unsupported installer host")
    return mapping("darwin" if platform == "darwin" else "linux")


def scheduler_entry(expression, host):
    parts = schedule(expression)
    if host["scheduler"] == "cron":
        return {"cron": expression}
    require(host["scheduler"] == "launchd", "Unknown scheduler")
    keys = ("Minute", "Hour", "Day", "Month", "Weekday")
    return {"StartCalendarInterval": {key: int(part) for key, part in zip(keys, parts) if part != "*"}}


def hook_route(settings, module, event):
    if module == "aios-coding":
        return settings["coding_hooks"].get(event)
    return settings["events"].get(event)


def registry_routes(contract, clients, group, item):
    """Resolve each explicitly declared variant without creating client settings."""
    events = item.get("event", "statusline")
    if isinstance(events, str):
        events = [events]
    routes, skipped = {}, []
    for client in sorted(set(clients) & set(contract["clients"])):
        adapter = mapping(client)
        for event in events:
            if group == "statuslines":
                native = adapter["statusline"]
            else:
                route = hook_route(adapter, contract["id"], event)
                native = route and route["event"]
            if native:
                routes.setdefault(client, []).append(native)
            else:
                skipped.append(f"{contract['id']}: {event} unsupported in {client}, variant remains off")
    return routes, skipped


def coding_hooks(state):
    """Project the explicitly enabled gates into otherwise vacant client files."""
    module = "aios-coding"
    enabled = state.get("activation", {}).get(module, {}).get("hooks", {})
    if not any(enabled.values()) or state["status"] != "installed":
        return
    contract = state["manifest"]["modules"][module]["contract"]
    base = Path(state["paths"]["runtime"]) / "modules" / module
    for client in sorted(set(state["clients"]) & set(contract["clients"])):
        settings = mapping(client)
        hooks = {}
        for item in contract["hooks"]:
            if not enabled[item["id"]]:
                continue
            route = hook_route(settings, module, item["event"])
            require(route and item["on_error"] == "block", "Unsupported coding hook")
            command = shlex.join(["python3", "-IBS", str(base / item["script"])])
            entry = {"type": "command", "command": command, "timeout": item["timeout_seconds"]}
            hooks.setdefault(route["event"], []).append({"matcher": route["matcher"], "hooks": [entry]})
        leaf = settings["coding_hooks"]["file"]
        require(leaf == {"claude-code": "settings.json", "codex": "hooks.json"}[client],
                "Unexpected coding hook destination")
        yield client, str(Path(state["bindings"][client]) / leaf), {"hooks": hooks}


def prerequisites(modules, clients, warnings, host=None):
    host = host or host_mapping()
    for name, contract in modules.items():
        required = contract.get("requires", {})
        for tool in required.get("runtime", []):
            check_tool(tool, host)
        for key in required.get("env", []):
            require(key in os.environ, f"{name} requires environment variable {key}")
        for group in ("hooks", "statuslines"):
            for item in contract.get(group, []):
                _, skipped = registry_routes(contract, clients, group, item)
                warnings.extend(skipped)
        for job in contract.get("jobs", []):
            schedule_info = scheduler_entry(job["schedule"], host)
            warnings.append(f"{name}: {host['scheduler']} {schedule_info}, job remains off")
            if not shutil.which(host["scheduler_tool"]):
                warnings.append(f"{name}: scheduler unavailable on this host")


def local_link(path):
    return f"(<{quote(str(path), safe='/')}>)"


def rule_content(core, runtime, config_path, language=languages.DEFAULT):
    """Global client rule: language header plus core rules with absolute reference links."""
    lang = languages.get(language)
    digest = hashlib.sha256(core).hexdigest()
    text = core.decode("utf-8")
    references = Path(runtime) / lang.references_path
    text = lang.rewrite_core_links(text, lambda name: local_link(references / name))
    profile = Path(config_path).parent / lang.profile_name
    header = (lang.generated_header(digest) +
              f"{lang.local_config_label}: [{lang.config_name}]{local_link(config_path)}\n\n"
              f"{lang.profile_link_label}: [{lang.profile_name}]{local_link(profile)}\n\n")
    return (header + text).encode("utf-8")
