"""Offline CLI fixture for installed, synthetic Claude Code and Codex profiles.

The caller installs clients' skills, agents and hooks into ``home`` and
``project``. This module writes only a temporary model catalog and sandbox
policy. All client requests receive scripted replies from 127.0.0.1. No model
or remote service is involved. Requires macOS sandbox-exec.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import wraps
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import threading
from typing import Any


@dataclass
class RunResult:
    client: str
    exit_code: int
    stdout: str
    stderr: str
    requests: list[dict[str, Any]]
    tool_results: list[Any]
    models: list[str | None]
    efforts: list[str | None]
    thread_ids: list[str]
    session_ids: list[str]
    agent_ids: list[str]
    skill_loaded: bool
    reviewer_loaded: bool
    reviewer_text_loaded: bool | None
    ids_distinct: bool | None

    def contains_request_text(self, text: str) -> bool:
        return any(text in json.dumps(body, ensure_ascii=False) for body in self.requests)


def _claude_sse(blocks: list[dict[str, Any]], stop: str) -> bytes:
    events: list[tuple[str, dict[str, Any]]] = [("message_start", {"type": "message_start", "message": {
        "id": "msg_fixture", "type": "message", "role": "assistant", "model": "synthetic-local",
        "content": [], "stop_reason": None, "stop_sequence": None,
        "usage": {"input_tokens": 1, "output_tokens": 1}}})]
    for index, block in enumerate(blocks):
        if block["type"] == "text":
            start = {"type": "text", "text": ""}
            delta = {"type": "text_delta", "text": block["text"]}
        else:
            start = {"type": "tool_use", "id": block["id"], "name": block["name"], "input": {}}
            delta = {"type": "input_json_delta", "partial_json": json.dumps(block["input"])}
        events.extend((("content_block_start", {"type": "content_block_start", "index": index,
                                                "content_block": start}),
                       ("content_block_delta", {"type": "content_block_delta", "index": index,
                                                "delta": delta}),
                       ("content_block_stop", {"type": "content_block_stop", "index": index})))
    events.extend((("message_delta", {"type": "message_delta", "delta": {
        "stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}}),
                   ("message_stop", {"type": "message_stop"})))
    return "".join(f"event: {event}\ndata: {json.dumps(body)}\n\n" for event, body in events).encode()


def _codex_sse(item: dict[str, Any], index: int, model: str) -> bytes:
    response = {"id": f"resp_synthetic_{index}", "object": "response", "created_at": 0,
                "status": "completed", "model": model, "output": [item],
                "parallel_tool_calls": False, "usage": {"input_tokens": 1,
                "output_tokens": 1, "total_tokens": 2}}
    frames = ({"type": "response.created", "response": {**response, "status": "in_progress", "output": []}},
              {"type": "response.output_item.added", "output_index": 0, "item": item},
              {"type": "response.output_item.done", "output_index": 0, "item": item},
              {"type": "response.completed", "response": response})
    return "".join(f"event: {frame['type']}\ndata: {json.dumps(frame)}\n\n" for frame in frames).encode()


def _one_writer(method):
    @wraps(method)
    def guarded(self, *args, **kwargs):
        if not self._busy.acquire(blocking=False):
            raise RuntimeError("Another operation is already writing this test profile")
        try:
            return method(self, *args, **kwargs)
        finally:
            self._busy.release()
    return guarded


class ClientFixture:
    """One freshly created synthetic profile, with sequential ``run`` calls.

    ``fx.local`` runs installer or project commands under the same OS write
    boundary, without network. ``read_roots`` grants read access to explicit
    source trees for these commands. It never grants write access there.
    """

    def __init__(self, *, claude_cli: Path, codex_cli: Path,
                 parent: Path = Path("/private/tmp"), real_home: Path | None = None,
                 read_roots: tuple[Path, ...] = ()):
        self.claude_cli = Path(claude_cli).resolve()
        self.codex_cli = Path(codex_cli).resolve()
        self.real_home = (real_home or Path.home()).resolve()
        self.parent = Path(parent).resolve()
        self.read_roots = tuple(Path(path).resolve() for path in read_roots)
        self._busy = threading.Lock()
        for path in self.read_roots:
            if (path == self.real_home or self.real_home.is_relative_to(path) or
                (path.is_relative_to(self.real_home) and
                 path.relative_to(self.real_home).parts[0] in
                 (".codex", ".claude", ".agents", "Library"))):
                raise ValueError("read_roots must exclude personal configuration")
        self._temporary: tempfile.TemporaryDirectory[str] | None = None
        self.root: Path
        self.home: Path
        self.project: Path
        self.temp: Path
        self.env: dict[str, str]

    def __enter__(self) -> ClientFixture:
        if not Path("/usr/bin/sandbox-exec").is_file():
            raise RuntimeError("macOS sandbox-exec is required")
        if not self.parent.is_dir() or self.parent.is_symlink():
            raise RuntimeError("Test parent must be a real directory")
        if not self.parent.is_relative_to(Path("/private/tmp")):
            raise RuntimeError("Test parent must be under /private/tmp")
        for binary in (self.claude_cli, self.codex_cli):
            if not binary.is_file() or not os.access(binary, os.X_OK):
                raise RuntimeError("Client executable missing")
        self._temporary = tempfile.TemporaryDirectory(prefix="aios-client-", dir=self.parent)
        self.root = Path(self._temporary.name).resolve()
        self.home, self.project, self.temp = (self.root / name for name in ("home", "project", "temp"))
        for path in (self.home, self.project, self.temp):
            path.mkdir(mode=0o700)
        self.env = {"PATH": "/opt/homebrew/opt/node@24/bin:/usr/bin:/bin",
                    "LANG": "en_US.UTF-8", "TERM": "dumb", "NO_COLOR": "1",
                    "HOME": str(self.home), "CODEX_HOME": str(self.home / ".codex"),
                    "CLAUDE_CONFIG_DIR": str(self.home / ".claude"),
                    "TMPDIR": str(self.temp), "CLAUDE_CODE_TMPDIR": str(self.temp),
                    "XDG_CONFIG_HOME": str(self.home), "DISABLE_AUTOUPDATER": "1",
                    "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1",
                    "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1", "CLAUDE_CODE_AUTO_CONNECT_IDE": "0"}
        return self

    def __exit__(self, *_exc: object) -> None:
        if self._temporary is not None:
            self._temporary.cleanup()
            self._temporary = None

    def _inside(self, path: Path) -> bool:
        return path.resolve().is_relative_to(self.root)

    def _preflight(self) -> None:
        if self._temporary is None or not self.root.is_dir():
            raise RuntimeError("Fixture is not active")
        for path in self.root.rglob("*"):
            name = path.name.lower()
            template = path.relative_to(self.root).as_posix()
            if template in ("home/runtime/modules/kern/de/konfiguration/.env.example",
                            "home/runtime/modules/kern/en/configuration/.env.example",
                            "source/module/kern/de/konfiguration/.env.example",
                            "source/module/kern/en/configuration/.env.example") and not path.is_symlink():
                continue
            if name == "auth.json" or name.startswith(".env") or "credential" in name:
                raise RuntimeError("Synthetic profile contains a forbidden file name")
            if path.is_symlink() and not self._inside(path):
                raise RuntimeError("Synthetic profile contains a link outside the fixture")
        for path in (self.home, self.project, self.temp):
            if not path.is_dir() or not self._inside(path):
                raise RuntimeError("Fixture directories changed unexpectedly")

    def _policy(self, port: int | None, *, source_reads: bool = False) -> Path:
        def quote(path):
            return json.dumps(str(path))

        lines = ["(version 1)", "(allow default)", "(deny network*)",
                 f"(deny file-read-data (subpath {quote(self.real_home)}))",
                 '(deny file-read-data (subpath "/Library/Keychains"))',
                 '(deny mach-lookup (global-name "com.apple.securityd"))',
                 "(deny file-write*)", f"(allow file-write* (subpath {quote(self.root)}))",
                 '(allow file-write* (literal "/dev/null"))',
                 f"(allow file-read-data (subpath {quote(self.root)}))"]
        for binary in (self.claude_cli, self.codex_cli):
            lines.append(f"(allow file-read-data (literal {quote(binary)}))")
        npm = self.real_home / ".npm-global/lib/node_modules/@openai"
        if self.codex_cli.is_relative_to(npm):
            lines.append(f"(allow file-read-data (subpath {quote(npm)}))")
        if source_reads:
            for path in self.read_roots:
                lines.append(f"(allow file-read-data (subpath {quote(path)}))")
        if port is not None:
            lines.append(f'(allow network-outbound (remote ip "localhost:{port}"))')
        policy = self.temp / "client-isolation.sb"
        policy.write_text("\n".join(lines) + "\n", encoding="utf-8")
        return policy

    @_one_writer
    def local(self, argv: list[str], *, cwd: Path | None = None,
              input: str | None = None, timeout: int = 60) -> subprocess.CompletedProcess[str]:
        self._preflight()
        directory = Path(cwd or self.project).resolve()
        if not self._inside(directory):
            raise ValueError("cwd must stay inside the fixture")
        policy = self._policy(None, source_reads=True)
        return subprocess.run(["/usr/bin/sandbox-exec", "-f", str(policy), *map(str, argv)],
                              cwd=directory, env=self.env, input=input, text=True,
                              capture_output=True, timeout=timeout)

    def _action(self, client: str, action: dict[str, Any], number: int) -> dict[str, Any]:
        kind = action["kind"]
        call_id = f"call_synthetic_{number}"
        if kind in ("read", "edit") and client == "claude":
            path = (self.project / action["path"]).resolve()
            if not path.is_relative_to(self.project):
                raise ValueError("File outside the test project")
            payload = {"file_path": str(path)}
            if kind == "edit":
                payload.update(old_string=action["old"], new_string=action["new"])
            return {"type": "tool_use", "id": call_id, "name": kind.title(), "input": payload}
        if kind == "write":
            # Validate the resolved target, but send the user's path to the
            # client so the hook itself has to detect links in the project.
            path = self.project / action["path"]
            if (not path.is_relative_to(self.project) or ".." in path.parts
                    or not path.resolve().is_relative_to(self.project)):
                raise ValueError("write path must stay inside the project")
            if client == "claude":
                return {"type": "tool_use", "id": call_id, "name": "Write",
                        "input": {"file_path": str(path), "content": action["content"]}}
            patch = action.get("patch")
            if not isinstance(patch, str) or not patch.startswith("*** Begin Patch\n"):
                raise ValueError("Codex write requires a supplied patch")
            for line in patch.splitlines():
                if line.startswith(("*** Add File: ", "*** Update File: ", "*** Delete File: ", "*** Move to: ")):
                    target = (self.project / line.split(": ", 1)[1]).resolve()
                    if not target.is_relative_to(self.project):
                        raise ValueError("Patch path escapes the project")
            return {"type": "custom_tool_call", "id": f"ctc_synthetic_{number}",
                    "call_id": call_id, "name": "apply_patch", "input": patch}
        if kind == "bash":
            command = action["command"]
            if client == "claude":
                return {"type": "tool_use", "id": call_id, "name": "Bash",
                        "input": {"command": command, "description": "Synthetic local fixture"}}
            return {"type": "function_call", "id": f"fc_synthetic_{number}",
                    "call_id": call_id, "name": "exec_command",
                    "arguments": json.dumps({"cmd": command, "login": False})}
        if kind == "reviewer":
            task = action.get("task", "Return the fixed local fixture reply")
            if client == "claude":
                return {"type": "tool_use", "id": call_id, "name": "Agent", "input": {
                    "description": "Synthetic review", "prompt": task,
                    "subagent_type": "reviewer", "run_in_background": False}}
            return {"type": "function_call", "id": f"fc_synthetic_{number}",
                    "call_id": call_id, "namespace": "multi_agent_v1", "name": "spawn_agent",
                    "arguments": json.dumps({"agent_type": "reviewer", "message": task})}
        raise ValueError(f"Unsupported synthetic action: {kind}")

    @_one_writer
    def run(self, client: str, prompt: str, actions: list[dict[str, Any]], *,
            model: str = "aios-local-test", effort: str = "high",
            final_text: str = "SYNTHETIC_DONE", timeout: int = 30,
            trust_hooks: bool = False, expected_skill_text: str | None = None,
            expected_reviewer_text: str | None = None) -> RunResult:
        self._preflight()
        if client not in ("claude", "codex"):
            raise ValueError("client must be claude or codex")
        if not isinstance(actions, list):
            raise TypeError("actions must be a list")
        (self.home / (".codex" if client == "codex" else ".claude")).mkdir(exist_ok=True)
        items = [self._action(client, action, i + 1) for i, action in enumerate(actions)]
        # A custom model catalog is required for Codex to advertise apply_patch.
        catalog = {"models": [{"slug": model, "display_name": "Synthetic Local",
            "description": "Synthetic model metadata only", "shell_type": "shell_command",
            "apply_patch_tool_type": "freeform", "visibility": "list",
            "supported_in_api": True, "priority": 1, "base_instructions": "Synthetic fixture only",
            "supported_reasoning_levels": [], "default_reasoning_level": "low",
            "truncation_policy": {"mode": "tokens", "limit": 10000},
            "supports_parallel_tool_calls": True, "support_verbosity": False,
            "supports_reasoning_summaries": True, "experimental_supported_tools": []}]}
        catalog_path = self.temp / "synthetic-models.json"
        catalog_path.write_text(json.dumps(catalog), encoding="utf-8")
        seen: list[dict[str, Any]] = []
        index = 0
        lock = threading.Lock()

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *_args: object) -> None:
                pass

            def do_POST(self) -> None:
                nonlocal index
                size = int(self.headers.get("Content-Length", 0))
                if size > 2_000_000:
                    self.send_error(413)
                    return
                try:
                    body = json.loads(self.rfile.read(size))
                except json.JSONDecodeError:
                    self.send_error(400)
                    return
                with lock:
                    seen.append(body)
                    subagent = (client == "codex" and body.get("client_metadata", {}).get("x-openai-subagent") == "collab_spawn")
                    if client == "claude":
                        subagent = "cc_is_subagent=true" in json.dumps(body.get("system", []))
                    if subagent:
                        reply = next((a.get("reply", "SYNTHETIC_REVIEW_DONE") for a in actions
                                      if a["kind"] == "reviewer"), "SYNTHETIC_REVIEW_DONE")
                        item = {"type": "message", "id": "msg_synthetic_child", "status": "completed",
                                "role": "assistant", "content": [{"type": "output_text", "text": reply,
                                "annotations": []}]}
                    elif index < len(items):
                        item = items[index]
                        index += 1
                    else:
                        item = {"type": "message", "id": "msg_synthetic_final", "status": "completed",
                                "role": "assistant", "content": [{"type": "output_text",
                                "text": final_text, "annotations": []}]}
                if client == "claude":
                    if item["type"] == "message":
                        payload = _claude_sse([{"type": "text", "text": item["content"][0]["text"]}], "end_turn")
                    else:
                        payload = _claude_sse([item], "tool_use")
                else:
                    payload = _codex_sse(item, len(seen), model)
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        port = server.server_address[1]
        policy = self._policy(port)
        env = dict(self.env)
        if client == "claude":
            env.update({"ANTHROPIC_API_KEY": "synthetic-placeholder-only",
                        "ANTHROPIC_BASE_URL": f"http://127.0.0.1:{port}",
                        "API_TIMEOUT_MS": "10000"})
            command = [str(self.claude_cli), "--print", "--model", model,
                       "--setting-sources", "project,user", "--strict-mcp-config",
                       "--mcp-config", '{"mcpServers":{}}',
                       "--tools", "Skill,Agent,Read,Edit,Write,Bash",
                       "--no-session-persistence", "--output-format", "json",
                       "--permission-mode", "bypassPermissions", prompt]
        else:
            provider = ('model_providers.aios_test={name="AIOS local fixture",'
                        f'base_url="http://127.0.0.1:{port}/v1",wire_api="responses",'
                        'requires_openai_auth=false,supports_websockets=false,'
                        'request_max_retries=0,stream_max_retries=0}')
            command = [str(self.codex_cli), "exec", "--ephemeral", "--skip-git-repo-check",
                       "--sandbox", "danger-full-access", "--json",
                       "-c", 'model_provider="aios_test"', "-c", provider,
                       "-c", "model=" + json.dumps(model),
                       "-c", "model_reasoning_effort=" + json.dumps(effort),
                       "-c", "model_catalog_json=" + json.dumps(str(catalog_path)),
                       "-c", "mcp_servers={}"]
            if trust_hooks and (self.home / ".codex/hooks.json").is_file():
                command.append("--dangerously-bypass-hook-trust")
            command.append(prompt)
        try:
            completed = subprocess.run(["/usr/bin/sandbox-exec", "-f", str(policy), *command],
                                       cwd=self.project, env=env, text=True,
                                       capture_output=True, timeout=timeout)
            stdout, stderr, exit_code = completed.stdout, completed.stderr, completed.returncode
        except subprocess.TimeoutExpired as exc:
            stdout, stderr, exit_code = str(exc.stdout or ""), str(exc.stderr or "") + "\nTIMEOUT", 124
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)
        self._preflight()
        return self._result(client, exit_code, stdout, stderr, seen,
                            expected_skill_text, expected_reviewer_text)

    @staticmethod
    def _result(client: str, exit_code: int, stdout: str, stderr: str,
                requests: list[dict[str, Any]], expected_skill_text: str | None,
                expected_reviewer_text: str | None) -> RunResult:
        models, efforts, threads, sessions, tool_results = [], [], [], [], []
        for body in requests:
            models.append(body.get("model"))
            if client == "codex":
                efforts.append(body.get("reasoning", {}).get("effort"))
                metadata = body.get("client_metadata", {})
                threads.append(metadata.get("thread_id", ""))
                sessions.append(metadata.get("session_id", ""))
                tool_results.extend(item for item in body.get("input", [])
                                    if item.get("type") in ("function_call_output", "custom_tool_call_output"))
            else:
                efforts.append(None)
                metadata = body.get("metadata", {}).get("user_id", "{}")
                try:
                    sessions.append(json.loads(metadata).get("session_id", ""))
                except json.JSONDecodeError:
                    sessions.append("")
                threads.append("")
                for message in body.get("messages", []):
                    for item in message.get("content", []):
                        if isinstance(item, dict) and item.get("type") == "tool_result":
                            tool_results.append(item)
        text = json.dumps(requests, ensure_ascii=False)
        skill_loaded = (expected_skill_text in text if expected_skill_text else
                        "<skill>" in text)
        reviewer_loaded = ('cc_is_subagent=true' in text or
                           any(body.get("client_metadata", {}).get("x-openai-subagent") == "collab_spawn"
                               for body in requests))
        reviewer_text_loaded = (expected_reviewer_text in text
                                if expected_reviewer_text is not None else None)
        agent_ids = re.findall(r"agentId:\s*([a-zA-Z0-9_-]+)", stdout + text)
        distinct = None
        if reviewer_loaded:
            if client == "codex" and threads:
                distinct = len(set(x for x in threads if x)) >= 2
            elif client == "claude":
                distinct = bool(agent_ids and sessions and agent_ids[0] != sessions[0])
        return RunResult(client, exit_code, stdout, stderr, requests, tool_results,
                         models, efforts, [x for x in threads if x], [x for x in sessions if x],
                         agent_ids, skill_loaded, reviewer_loaded, reviewer_text_loaded, distinct)
