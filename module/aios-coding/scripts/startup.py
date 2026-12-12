"""Verify configured, owned hook files without running a client or assuming trust."""
import hashlib
import json
import os
from pathlib import Path
import stat

from paths import MODULE, require, unique


def regular(path):
    path = Path(path)
    require(path.is_absolute() and ".." not in path.parts and path.resolve(strict=True) == path,
            "Unexpected installation path")
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "Unexpected installation file")
    return path.read_bytes()


def activation(inventory, client):
    require(inventory and client, "Specify --inventory and --client")
    inventory = Path(inventory)
    state = json.loads(regular(inventory), object_pairs_hook=unique)
    require(state["status"] == "installed" and
            Path(state["paths"]["runtime"]) / "modules/aios-coding" == MODULE,
            "Wrong runtime")
    require(Path(state["paths"]["profile"]) == inventory.parent.parent and inventory.name == "bestand.json",
            "Wrong profile")
    require(client in state["clients"], "Client not installed")
    name = "CODEX_HOME" if client == "codex" else "CLAUDE_CONFIG_DIR"
    default = ".codex" if client == "codex" else ".claude"
    actual = Path(os.environ.get(name) or Path.home() / default).resolve()
    require(str(actual) == state["bindings"][client], "Different active client profile")
    enabled = state["activation"]["aios-coding"]["hooks"]
    if not any(enabled.values()):
        return False
    file = actual / ("hooks.json" if client == "codex" else "settings.json")
    target = state["owned"][str(file)]
    require(target["role"] == "client_hooks" and target["owner"] == "aios-coding", "Not owned")
    for path, entry in state["owned"].items():
        if entry.get("owner") == "aios-coding" and (path == str(file) or
                Path(path).is_relative_to(MODULE) and Path(path).suffix in (".py", ".json")):
            require(hashlib.sha256(regular(path)).hexdigest() == entry["sha256"], "Changed hook configuration")
    return enabled.get("implementation-gate") and enabled.get("commit-gate")


def message(inventory, client, language):
    de = language == "de"
    try:
        active = activation(inventory, client)
        label = ("beide eingerichtet" if de else "both configured") if active else (
            "nicht vollständig eingerichtet" if de else "not fully configured")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        active = False
        label = ("Einrichtung ungeprüft" if de else "configuration unverified") + f" ({error})"
    print("Hooks: " + label)
    if not active:
        print("Sperren nicht gesichert." if de else "Enforcement not assured.")
    commands = {"codex": "apply_patch", "claude-code": "Write, Edit"}
    if client:
        tools = commands[client] + ", Bash (git commit, git merge)"
        print(("Im isolierten Testprofil bei erlaubten Hooks belegt: " if de else
               "Verified in isolation with trusted test hooks: ") + tools)
        if client == "codex":
            print("Reguläre Freigabe über /hooks getrennt prüfen." if de else
                  "Verify normal approval through /hooks separately.")
        print("Nur direkter Index-Commit und vorbereiteter Merge mit --no-ff --no-commit." if de else
              "Direct index commits and merges prepared with --no-ff --no-commit only.")
        print("Vertrauen und Wirkung dieser Sitzung ungeprüft." if de else "Session trust and enforcement unverified.")
