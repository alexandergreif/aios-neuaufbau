"""Probe native Stop continuation with fixed local replies and disposable profiles."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from client_fixture import ClientFixture


HOOK = '''import json
from pathlib import Path
import sys

event = json.load(sys.stdin)
path = Path(__file__).with_name("stop-events.jsonl")
with path.open("a", encoding="utf-8") as output:
    output.write(json.dumps({
        "event": event.get("hook_event_name"),
        "active": event.get("stop_hook_active"),
        "message": event.get("last_assistant_message"),
    }, ensure_ascii=False) + "\\n")
if event.get("stop_hook_active") is True:
    print("{}")
else:
    print(json.dumps({"decision": "block", "reason": "SYNTHETIC_STOP_CONTINUE"}))
'''


def probe(client: str) -> None:
    claude = shutil.which("claude")
    codex = shutil.which("codex")
    if not claude or not codex:
        raise RuntimeError("Both client executables are required by the fixture")
    with ClientFixture(claude_cli=Path(claude), codex_cli=Path(codex)) as fx:
        config_dir = fx.home / (".claude" if client == "claude" else ".codex")
        config_dir.mkdir()
        hook = fx.root / "stop-hook.py"
        hook.write_text(HOOK, encoding="utf-8")
        settings = {"hooks": {"Stop": [{"hooks": [{
            "type": "command", "command": f"/usr/bin/python3 {hook}", "timeout": 10,
        }]}]}}
        config = config_dir / ("settings.json" if client == "claude" else "hooks.json")
        config.write_text(json.dumps(settings), encoding="utf-8")
        result = fx.run(client, "Return the fixed local test reply", [],
                        final_text="SYNTHETIC_FINAL_REPLY", trust_hooks=True, timeout=45)
        log = hook.with_name("stop-events.jsonl")
        events = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        print(json.dumps({
            "client": client,
            "exit": result.exit_code,
            "requests": len(result.requests),
            "events": events,
            "reason_seen": result.contains_request_text("SYNTHETIC_STOP_CONTINUE"),
        }, ensure_ascii=False), flush=True)
        if result.exit_code != 0 or len(result.requests) < 2:
            raise RuntimeError(f"{client}: completion was not continued")
        if len(events) < 2 or events[0]["event"] != "Stop" or events[0]["active"] is not False:
            raise RuntimeError(f"{client}: initial Stop event missing")
        if events[1]["event"] != "Stop" or events[1]["active"] is not True:
            raise RuntimeError(f"{client}: follow-up Stop event missing")
        if not result.contains_request_text("SYNTHETIC_STOP_CONTINUE"):
            raise RuntimeError(f"{client}: continuation reason did not reach local model")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("codex", "claude"))
    args = parser.parse_args()
    for selected in ([args.client] if args.client else ["codex", "claude"]):
        probe(selected)
