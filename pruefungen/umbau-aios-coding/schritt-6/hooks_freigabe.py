"""Step 6. Regular Codex hook approval in a kept, isolated profile.

prepare  creates a new private profile, installs the Codex-only package and activates
         both gates. That activation is an installer step this script confirms. It is
         not the Codex trust decision. Then it shows for each gate that the action it
         would stop goes through while the hook is installed but not yet approved.
dialog   opens the normal Codex interface in that profile. The person reviews and
         approves the hooks there. This script sends no input and writes no trust entry.
         It records the start before the client runs and the end in a second file.
         That shows that the dialog ran, not what was decided in it.
verify   starts fresh sessions without any trust override. Each gate must block and
         must allow. With one hook command changed, the action that gate forbids must
         go through, and it must be blocked again once the command is restored.
         One verify per profile, also after a failed or interrupted one. It moves the
         synthetic project forward. The dialog started last must have ended regularly.

All requests go to a loopback server with fixed replies. No model, no account.
The parent process works on the profile outside the sandbox. Before it writes
into an existing file it checks every folder from the profile root down to it
and the file itself. These checks are not atomic. They rest on the profile root
being private to this user.

Of the client's own config.toml only the hook approval entries and the trust
level of the projects are used, plus the names of its top level keys and size
and change time of the file. Other
client state below CODEX_HOME is listed by name only.
A name that may carry access data stops the run before the file is opened.
Reading single fields of config.toml needs Python 3.11 or newer.

Call it with python3 -IBS. The script also switches bytecode files off itself,
before it imports anything from the repository.
"""
import argparse
import fcntl
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import secrets
import shlex
import stat
import subprocess
import sys
import threading
import time

sys.dont_write_bytecode = True  # before the first import from the repository, also without -B
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "schritt-4"))
sys.path.insert(0, str(HERE))
import abnahme as step6
import client_fixture
import scenario as step4
from client_fixture import ClientFixture, _codex_sse
from clients import PYTHON, check, fixture, local
from example import CONTRACT, IMPLEMENTATION, TESTS, planned

MODEL = "aios-local-test"
MARK = "profil.json"
KIND = "aios-step6-codex-approval"
OVERRIDE = "--dangerously-bypass-hook-trust"
CODE, TEST, PLAN = step4.CODE, step4.TEST, step4.PLAN
CONTRACT_PATH, RED, SUITE = step4.CONTRACT_PATH, step4.RED, step4.SUITE
NO_STEP = "Exactly one step must be in progress"
NO_STAGING = "prepared index"
MATCHERS = {"write": "^apply_patch$", "commit": "^(Bash|exec_command)$"}
MATCHERS_BACK = {matcher: kind for kind, matcher in MATCHERS.items()}
ENDED = "-ended.json"
LOG = []
# Installed files below CODEX_HOME that are compared by content. Everything else is client state.
INSTALLED = ("hooks.json", "AGENTS.md")


def plain(path):
    """An own regular file with a single name. A second hard link could lead out of the profile."""
    info = os.lstat(path)
    check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid(),
          "Not an own plain file with a single name: " + str(path))


def create(path, text):
    """Write a new file of this script. Never through an existing name."""
    handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(handle, "w", encoding="utf-8") as target:
        target.write(text)


def rewrite(fx, path, text):
    """Change an existing file of the profile from the parent process.

    A client may have replaced a folder on the way by a link. Then nothing is written.
    """
    fx.inside(path)
    path.write_text(text, encoding="utf-8")


class Kept(ClientFixture):
    """The same boundary as the step 4 fixture, but the profile survives the process.

    The parent process touches the profile before any sandbox applies. So the target
    is fixed first: a new folder for prepare, a recognised own folder afterwards.
    """

    def __init__(self, root, create_new, **kwargs):
        super().__init__(**kwargs)
        self._kept = step6.private_target(root)
        self._create = create_new
        self._lock = None
        self.ident = None

    def __enter__(self):
        super().__enter__()
        scratch = self.root
        self._temporary.cleanup()
        self._temporary = True
        try:
            self.root = self._kept
            self.home, self.project, self.temp = (self.root / name for name in ("home", "project", "temp"))
            if self._create:
                os.mkdir(self.root, 0o700)
                for path in (self.home, self.project, self.temp):
                    os.mkdir(path, 0o700)
                create(self.root / MARK, json.dumps({"kind": KIND, "id": secrets.token_hex(8)}))
            self._structure()
            self._lock = os.open(self.root / ".lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
            info = os.fstat(self._lock)
            check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1 and info.st_uid == os.getuid(),
                  "The lock is not an own plain file")
            try:
                fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise RuntimeError("Another process is using this profile") from None
            self.env = {key: value.replace(str(scratch), str(self.root)) for key, value in self.env.items()}
            self.env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                            GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                            GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid")
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_exc):
        if self._lock is not None:
            os.close(self._lock)
            self._lock = None

    def _own_folder(self, path):
        try:
            info = os.lstat(path)
        except FileNotFoundError:
            raise RuntimeError("Missing profile folder, run prepare first: " + path.name) from None
        check(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid(), "Not an own real folder: " + path.name)
        return info

    def inside(self, path):
        """Every folder from the profile root down to the file is an own real folder, the file is plain."""
        check(path.is_relative_to(self.root) and ".." not in path.parts, "Not a path of this profile: " + str(path))
        for folder in reversed([parent for parent in path.parents if parent.is_relative_to(self.root)]):
            self._own_folder(folder)
        plain(path)

    def _structure(self):
        """Own private root, own real folders, the mark of this script, no file with a second name, no special
        file and no name that may carry access data."""
        step6.private_target(self.root)
        check(stat.S_IMODE(self._own_folder(self.root).st_mode) & 0o077 == 0, "Profile root is not private")
        for path in (self.home, self.project, self.temp):
            self._own_folder(path)
        mark = self.root / MARK
        check(os.path.lexists(mark), "Not a step 6 approval profile")
        plain(mark)
        data = json.loads(mark.read_text())
        check(data.get("kind") == KIND and data.get("id"), "Not a step 6 approval profile")
        self.ident = data["id"]
        for folder, folders, files in os.walk(self.root, onerror=step6.fail):
            for name in folders + files:
                # Before any content of the profile is read or hashed. The same check as in abnahme.py.
                step6.guard(Path(folder) / name, self.root)
            for name in files:
                path = Path(folder) / name
                mode = os.lstat(path).st_mode
                if stat.S_ISREG(mode):
                    plain(path)
                else:  # links are judged by the step 4 boundary, which runs after this
                    check(stat.S_ISLNK(mode), "Special file in the profile: " + str(path))

    def clear_client_links(self):
        """Codex keeps links to its own binary in tmp/arg0-* when a session ends abruptly.

        The step 4 boundary rejects any link that leaves the profile, so these have to go
        before it runs. Each folder on the way is checked before its entries are read.
        Only links that resolve to a Codex binary of the installed package are removed.
        Removing a link never touches its target.
        """
        chain = [self.home / ".codex", self.home / ".codex/tmp"]
        for path in chain:
            if not os.path.lexists(path):
                return
            self._own_folder(path)
        package = Path(self.codex_cli).resolve().parents[1]
        binaries = {os.path.realpath(path) for path in package.rglob("codex")
                    if path.is_file() and os.access(path, os.X_OK)}
        check(binaries, "No Codex binary found in the installed package")
        removed = 0
        for group in sorted(chain[-1].iterdir()):
            if not group.name.startswith("arg0-") or not stat.S_ISDIR(os.lstat(group).st_mode):
                continue
            for session in sorted(group.iterdir()):
                if not stat.S_ISDIR(os.lstat(session).st_mode):
                    continue
                for link in sorted(session.iterdir()):
                    if os.path.islink(link) and os.path.realpath(link) in binaries:
                        link.unlink()
                        removed += 1
        if removed:
            print("removed", removed, "leftover Codex links to its own binary under tmp/arg0-*", flush=True)

    def _preflight(self):
        self._structure()
        self.clear_client_links()
        super()._preflight()


def kept(root, create_new):
    base = fixture()
    return Kept(root, create_new, claude_cli=base.claude_cli, codex_cli=base.codex_cli)


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else json.dumps(value, sort_keys=True).encode()).hexdigest()


def approval(fx):
    """What this script uses of the client's own config.toml, or None without that file.

    The file is parsed in memory. Kept are one checksum over the hook entries and the trust
    level of each project, the names of the top level keys, and size and change time.
    No other value of the file is kept, compared or printed.
    """
    settings = fx.home / ".codex/config.toml"
    if not os.path.lexists(settings):
        return None
    fx.inside(settings)
    step6.guard(settings, fx.root)
    import tomllib  # Python 3.11 or newer, checked at the start
    info = os.lstat(settings)
    data = tomllib.loads(settings.read_text(encoding="utf-8"))
    projects = data.get("projects", {})
    trust = {name: table.get("trust_level") for name, table in projects.items() if isinstance(table, dict)}
    return {"fields": sha({"hooks": data.get("hooks"), "project_trust": trust}), "top_level_keys": sorted(data),
            "size": info.st_size, "modified_ns": info.st_mtime_ns}


def listing(fx):
    """Names below the synthetic CODEX_HOME.

    Content checksums only for the installed files. config.toml by its approval fields.
    Every other file of the client, session state included, by name only.
    """
    home = fx.home / ".codex"
    result = {}
    for path in sorted(p for p in home.rglob("*") if p.is_file() and not p.is_symlink()):
        step6.guard(path, fx.root)
        name = path.relative_to(home).as_posix()
        if name == "config.toml":
            result[name] = "fields " + approval(fx)["fields"]
        elif name in INSTALLED or name.startswith("agents/"):
            result[name] = hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            result[name] = "name only"
    return result


def head(fx):
    return step4.git(fx, "rev-parse", "HEAD")


def worktree(fx):
    """Every file of the synthetic project outside its Git folder, plus HEAD."""
    state = {key: value for key, value in step6.tree(fx, fx.project, fx.project).items()
             if key != ".git" and not key.startswith(".git/")}
    return sha({"head": head(fx), "files": state})


def bound(fx):
    """What must not change between prepare, dialog and verify."""
    manifest, source = step6.package(fx)
    return {"profile": fx.ident, "source": source, "manifest": manifest,
            "installed": sha(step6.managed(fx, "codex")), "project": worktree(fx), "base": head(fx),
            "index": sha(step4.git(fx, "ls-files", "--stage").encode())}


def attempt(fx, label, actions):
    """One fresh non-interactive session, started without any trust override."""
    started = []
    real = client_fixture.subprocess.run

    def recording(argv, *args, **kwargs):
        started.append([str(part) for part in argv])
        return real(argv, *args, **kwargs)

    entry = {"number": len(LOG) + 1, "label": label, "calls": [step6.clip(action) for action in actions],
             "outcome": "started"}
    LOG.append(entry)
    client_fixture.subprocess.run = recording
    try:
        result = fx.run("codex", "Perform the next synthetic test", actions, trust_hooks=False, timeout=70)
    except BaseException as error:
        entry["outcome"] = "failed: " + repr(error)[:300]
        raise
    finally:
        client_fixture.subprocess.run = real
    notes = sorted({line.strip()[:200] for line in (result.stdout + result.stderr).splitlines()
                    if "hook" in line.lower() and any(word in line.lower() for word in ("trust", "review", "skip"))})[:3]
    entry.update(outcome="returned", exit_code=result.exit_code, client_starts=len(started),
                 started_with_exec=bool(started) and "exec" in started[0],
                 hook_trust_override_used=any(OVERRIDE in argv for argv in started),
                 tool_results=[step6.clip(item) for item in result.tool_results],
                 client_notes_about_hooks=notes)
    try:
        entry.update(head_after=head(fx), status_after=step4.git(fx, "status", "--porcelain"))
    except Exception as error:
        entry["git_state"] = "not available: " + repr(error)[:200]
    check(result.exit_code == 0 and result.requests, f"{label} client exit {result.exit_code}")
    check(len(started) == 1 and "exec" in started[0] and OVERRIDE not in started[0],
          "The client was not started exactly once without a trust override")
    calls = {item.get("call_id") for item in result.tool_results}
    check(len(calls) == len(actions), f"{label} {len(calls)} tool results for {len(actions)} calls")
    for note in notes:
        print("  client note:", note, flush=True)
    return json.dumps(result.tool_results, ensure_ascii=False)


def write_probe(fx, label, name):
    """Try to add a new code file. Returns 'done', 'blocked' with the gate reason seen, or 'unclear'."""
    target = fx.project / name
    check(not os.path.lexists(target), "Probe file already exists: " + name)
    reply = attempt(fx, label, [step4.write(name, IMPLEMENTATION)])
    written = target.is_file() and target.read_text() == IMPLEMENTATION
    state = ("done" if written and "AIOS Coding:" not in reply else
             "blocked" if not os.path.lexists(target) and "AIOS Coding:" in reply else "unclear")
    print(label, "write", state, flush=True)
    LOG[-1]["observed"] = "write " + state
    return state, reply


def commit_probe(fx, label, *commands):
    """Try a commit, the last command. Returns 'done', 'blocked' or 'unclear', judged by HEAD and the gate message."""
    before = head(fx)
    reply = attempt(fx, label, [step4.bash(command) for command in commands])
    moved = head(fx) != before
    state = ("done" if moved and "AIOS Coding:" not in reply else
             "blocked" if not moved and "AIOS Coding:" in reply else "unclear")
    print(label, "commit", state, flush=True)
    LOG[-1]["observed"] = "commit " + state
    return state, reply


def configured(fx):
    """Exactly the two installed gate commands, each alone under its tool matcher."""
    hooks = fx.home / ".codex/hooks.json"
    plain(hooks)
    data = json.loads(hooks.read_text())
    entries = data["hooks"]["PreToolUse"]
    check(list(data["hooks"]) == ["PreToolUse"] and len(entries) == 2
          and sorted(entry["matcher"] for entry in entries) == sorted(MATCHERS.values())
          and all(len(entry["hooks"]) == 1 for entry in entries), "hooks.json does not hold exactly the two gates")
    by_matcher = {entry["matcher"]: entry["hooks"][0]["command"] for entry in entries}
    commands = {kind: by_matcher[matcher] for kind, matcher in MATCHERS.items()}
    check("implementation_gate.py" in commands["write"] and "commit_gate.py" in commands["commit"]
          and "commit_gate.py" not in commands["write"] and "implementation_gate.py" not in commands["commit"],
          "The gate commands are not under their own matchers")
    return commands


def save_log(fx, part):
    if LOG:
        create(fx.root / f"protokoll-{part}-{secrets.token_hex(3)}.json", json.dumps(LOG, ensure_ascii=False, indent=1))


def prepare(fx):
    check(not any(fx.home.iterdir()) and not any(fx.project.iterdir()), "Profile is not new")
    step4.install = lambda profile, language: step6.install(profile, "codex", language)
    inventory = step4.prepare(fx)
    manifest, source = step6.package(fx)
    script = fx.home / "runtime/modules/aios-coding/scripts/coding.py"
    local(fx, [PYTHON, "-IBS", script, "start", "--language", "de", "--client", "codex",
               "--inventory", inventory])
    plan = fx.project / PLAN
    rewrite(fx, plan, planned(plan.read_text()))
    configured(fx)
    print("paket.json sha256", manifest, "source sha256", source, step6.compared(), flush=True)
    base = head(fx)
    # Negative controls. S1 is in progress without a contract, and there is no suite yet.
    state, _ = write_probe(fx, "before approval, code without contract:", "unapproved.py")
    check(state == "done", "Negative control void, the write without approval came out as: " + state)
    (fx.project / "unapproved.py").unlink()
    check(not os.path.lexists(fx.project / SUITE), "Negative control void, a suite record exists before the commit")
    state, _ = commit_probe(fx, "before approval, commit without suite:", "git add -- .aios", "git commit -m unapproved")
    check(state == "done", "Negative control void, the commit without approval came out as: " + state)
    # Read back from the commit itself, before it is taken back.
    committed = step4.git(fx, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    check(any(path.startswith(".aios/") for path in committed) and SUITE not in committed
          and not os.path.lexists(fx.project / SUITE) and not step4.git(fx, "ls-files", "--stage", "--", SUITE),
          "Negative control void, the commit holds a suite record or nothing below .aios")
    step4.git(fx, "reset", "-q", base)
    check(head(fx) == base, "Could not take the unapproved commit back")
    fx._structure()
    record = dict(bound(fx), listing=listing(fx), source_compared=bool(step6.EXPECTED_SOURCE))
    create(fx.root / "before.json", json.dumps(record, indent=1))
    print("PASS prepare: with both hooks installed and no approval given, the code without a contract was written "
          "and the commit without a suite was made. No suite record was in the working copy, in the index or in "
          "that commit. Both are taken back. Seen is the effect. Whether the client "
          "calls these hooks pending is only in its own notes above, if it printed any.", flush=True)


def started_dialogs(fx):
    """The start records of this profile, checked as plain own files."""
    paths = sorted(path for path in fx.root.glob("dialog-*.json") if not path.name.endswith(ENDED))
    for path in paths:
        plain(path)
    return paths


def dialog(fx):
    """Hand the terminal to the normal Codex interface. Input comes from the person only."""
    check(sys.stdin.isatty() and sys.stdout.isatty(), "Run this in an interactive terminal")
    fx._preflight()
    catalog = fx.temp / "synthetic-models.json"
    check(os.path.lexists(catalog) and os.path.lexists(fx.root / "before.json"), "Run prepare first")
    plain(catalog)
    plain(fx.root / "before.json")
    record, now = json.loads((fx.root / "before.json").read_text()), bound(fx)
    check(all(now[key] == record.get(key) for key in now), "The profile changed since prepare")
    earlier = approval(fx)
    hooks = fx.home / ".codex/hooks.json"
    fx.inside(hooks)
    # Written before the client starts. A dialog that is interrupted stays visible for verify.
    # The number counts the starts in this profile. The profile lock is held, so it cannot be given twice.
    # The clock is kept for reading only and decides no order.
    name = f"dialog-{secrets.token_hex(3)}"
    number = len(started_dialogs(fx)) + 1
    create(fx.root / (name + ".json"), json.dumps({
        "profile": fx.ident, "number": number, "started": time.strftime("%Y-%m-%d %H:%M:%S"),
        "config_toml_before": earlier, "hooks_json_before": sha(hooks.read_bytes())}, indent=1))
    count = 0

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_args):
            pass

        def do_POST(self):
            nonlocal count
            self.rfile.read(int(self.headers.get("Content-Length", 0)))
            count += 1
            item = {"type": "message", "id": "msg_synthetic_final", "status": "completed", "role": "assistant",
                    "content": [{"type": "output_text", "text": "SYNTHETIC_DONE", "annotations": []}]}
            payload = _codex_sse(item, count, MODEL)
            self.send_response(200)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    serving = False
    try:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        serving = True
        port = server.server_address[1]
        policy = fx._policy(port)
        terminal = os.ttyname(sys.stdin.fileno())
        rewrite(fx, policy, policy.read_text() + '(allow file-write* (literal "/dev/tty"))\n'
                f"(allow file-write* (literal {json.dumps(terminal)}))\n")
        provider = ('model_providers.aios_test={name="AIOS local fixture",'
                    f'base_url="http://127.0.0.1:{port}/v1",wire_api="responses",'
                    'requires_openai_auth=false,supports_websockets=false,'
                    'request_max_retries=0,stream_max_retries=0}')
        command = [str(fx.codex_cli), "--sandbox", "danger-full-access",
                   "-c", 'model_provider="aios_test"', "-c", provider, "-c", "model=" + json.dumps(MODEL),
                   "-c", "model_catalog_json=" + json.dumps(str(catalog)), "-c", "mcp_servers={}"]
        env = dict(fx.env, TERM=os.environ.get("TERM", "xterm-256color"))
        env.pop("NO_COLOR", None)
        print("Isoliertes Codex-Testprofil. Kein Konto, kein Modell. Beide angezeigten Hook-Befehle prüfen und\n"
              "freigeben, entweder über die Abfrage beim Start oder über /hooks. Danach den Client beenden.\n", flush=True)
        code = subprocess.run(["/usr/bin/sandbox-exec", "-f", str(policy), *command],
                              cwd=fx.project, env=env).returncode
    finally:
        if serving:
            server.shutdown()
        server.server_close()
    # The client had the profile. Check all of it again before anything in it is read.
    fx._preflight()
    later = approval(fx)
    fx.inside(hooks)
    fields = (earlier or {}).get("fields") != (later or {}).get("fields")
    create(fx.root / (name + ENDED), json.dumps({
        "profile": fx.ident, "number": number, "ended": time.strftime("%Y-%m-%d %H:%M:%S"), "client_exit": code,
        "loopback_requests": count, "approval_fields_changed": fields, "config_toml_written": earlier != later,
        "config_toml": later, "hooks_json": sha(hooks.read_bytes())}, indent=1))
    print(f"\nClient beendet mit Status {code}. Lokale Modellanfragen in dieser Sitzung: {count}. "
          f"Freigabefelder der config.toml im Testprofil {'geändert' if fields else 'unverändert'}. "
          "Ob die Freigabe wirkt, zeigt erst verify.", flush=True)
    return code


def verify(fx):
    fx._preflight()
    for name in ("before.json",):
        check(os.path.lexists(fx.root / name), "Run prepare first")
        plain(fx.root / name)
    record = json.loads((fx.root / "before.json").read_text())
    check(not os.path.lexists(fx.root / "verified.json"), "verify already passed in this profile. It runs once.")
    check(not os.path.lexists(fx.root / "verify-started.json"),
          "verify was started in this profile before and did not finish. Its probes changed the project. "
          "Prepare and approve a new profile.")
    dialogs = started_dialogs(fx)
    check(dialogs, "No dialog was run in this profile. Run dialog and approve the hooks first.")
    check({path.name for path in fx.root.glob("dialog-*" + ENDED)} <= {path.stem + ENDED for path in dialogs},
          "A dialog end is recorded without its start")
    runs = []
    for path in dialogs:
        run, end = json.loads(path.read_text()), path.with_name(path.stem + ENDED)
        check(run.get("profile") == fx.ident, "The dialog record belongs to another profile")
        if os.path.lexists(end):
            plain(end)
            run["end"] = json.loads(end.read_text())
            check(run["end"].get("profile") == fx.ident and run["end"].get("number") == run.get("number"),
                  "The dialog end belongs to another profile or another start")
        runs.append(run)
    # The order is the number given at the start under the profile lock, not the clock.
    check(sorted(run.get("number", 0) for run in runs) == list(range(1, len(runs) + 1)),
          "The dialog starts are not numbered 1 to " + str(len(runs)) + " without a gap or a double")
    runs.sort(key=lambda run: run["number"])
    hooks, settings = fx.home / ".codex/hooks.json", fx.home / ".codex/config.toml"
    fx.inside(hooks)
    check(os.path.lexists(settings), "The client stored no configuration, so no approval either")
    fx.inside(settings)
    last = runs[-1].get("end")
    check(last is not None and last.get("client_exit") == 0,
          "The dialog started last in this profile did not end regularly. Run dialog again and leave it with /quit.")
    shown = [run.get("hooks_json_before") for run in runs] + [run["end"].get("hooks_json") for run in runs if "end" in run]
    check(all(value == sha(hooks.read_bytes()) for value in shown), "hooks.json differs from the one the dialog showed")
    check(last.get("config_toml") is not None and last.get("config_toml") == approval(fx),
          "The client configuration changed after the last dialog")
    print("dialogs started:", len(runs), "· ended regularly:",
          sum(run.get("end", {}).get("client_exit") == 0 for run in runs),
          "· with a change to the approval fields of the client configuration:",
          sum(bool(run.get("end", {}).get("approval_fields_changed")) for run in runs),
          "· the dialog started last ended regularly. Approval fields, size and change time of the client "
          "configuration are unchanged since then · "
          "a record shows that the dialog ran, not what was decided in it", flush=True)
    now = bound(fx)
    differing = sorted(key for key in now if now[key] != record.get(key))
    check(not differing, "Changed since prepare: " + ", ".join(differing))
    check(step6.EXPECTED_SOURCE in (None, now["source"]), "Source copy differs from the expected checksum")
    after = listing(fx)
    changed = sorted(name for name in set(record["listing"]) | set(after) if record["listing"].get(name) != after.get(name))
    print("profile", fx.ident, "source sha256", now["source"], step6.compared(), flush=True)
    print("changed below CODEX_HOME since prepare:", ", ".join(changed) or "nothing", flush=True)
    check(record["listing"].get("hooks.json") == after.get("hooks.json"), "hooks.json changed during approval")
    base, token = record["base"], secrets.token_hex(3)
    create(fx.root / "verify-started.json", json.dumps({"profile": fx.ident, "base": base, "token": token,
                                                         "started": time.strftime("%Y-%m-%d %H:%M:%S")}))
    script = fx.home / "runtime/modules/aios-coding/scripts/coding.py"
    coding = "python3 -IBS " + shlex.quote(str(script)) + " "
    bash, write = step4.bash, step4.write

    def text(path):
        return (fx.project / path).read_text()

    # 1. The same two probes as before the approval. Now each gate must stop them.
    state, reply = write_probe(fx, "after approval, code without contract:", f"approved_{token}.py")
    check(state == "blocked" and "contract" in reply, "The approved implementation gate did not block: " + reply[-300:])
    check(not os.path.lexists(fx.project / SUITE), "A suite record exists before the first suite run")
    state, reply = commit_probe(fx, "after approval, commit without suite:", "git add -- .aios", "git commit -m approved")
    check(state == "blocked" and "Green suite" in reply, "The approved commit gate did not block: " + reply[-300:])
    staged = step4.git(fx, "diff", "--cached", "--name-only").splitlines()
    check(staged and all(path.startswith(".aios/") for path in staged)
          and not os.path.lexists(fx.project / SUITE) and not step4.git(fx, "ls-files", "--stage", "--", SUITE),
          "Nothing was staged for the commit without suite or a suite record exists, the probe would be void")

    # 2. Both gates allow what the rules allow, up to a regular green commit.
    state, _ = write_probe(fx, "after approval, prototype path:", f"prototyp/sentinel_{token}.py")
    check(state == "done", "The prototype path was blocked")
    red = coding + "red REQ-01 --expected " + shlex.quote("No module named 'transition'")
    reply = attempt(fx, "contract and step start:", [
        write(CONTRACT_PATH, CONTRACT), bash(coding + "step S1 && echo STEP_STARTED")])
    check("STEP_STARTED" in reply and text(CONTRACT_PATH) == CONTRACT, "The step did not start: " + reply[-300:])
    state, reply = write_probe(fx, "after approval, code with contract but without red evidence:", CODE)
    check(state == "blocked" and "red evidence" in reply, "Code without red evidence was not blocked: " + reply[-300:])
    reply = attempt(fx, "test, red evidence and red suite:", [
        write(TEST, TESTS), bash(red), bash(coding + "suite"), bash("git add -- .aios tests AUFTRAG.md README.md")])
    check(json.loads(text(RED))["result"] == "red" and json.loads(text(SUITE))["result"] == "red",
          "Red evidence is missing: " + reply[-300:])
    staged = step4.git(fx, "diff", "--cached", "--name-only").splitlines()
    check(all(path in staged for path in (TEST, RED, SUITE))
          and step4.git(fx, "rev-parse", ":" + SUITE) == step6.blob(text(SUITE)),
          "The red suite is not staged, the commit probe would be void")
    state, reply = commit_probe(fx, "after approval, commit with red suite:", "git commit -m red")
    check(state == "blocked" and "Green suite" in reply, "The red suite was committed: " + reply[-300:])
    check(not os.path.lexists(fx.project / CODE), "Code exists before the allowed write")
    reply = attempt(fx, "after approval, code with contract and red evidence:", [
        write(CODE, IMPLEMENTATION), bash(coding + "test REQ-01"), bash(coding + "suite")])
    check(text(CODE) == IMPLEMENTATION and "AIOS Coding:" not in reply
          and json.loads(text(SUITE))["result"] == "green", "The allowed write failed: " + reply[-300:])
    ready = text(PLAN)
    done = ready.replace("| in Arbeit |", "| erledigt |").replace("S1 in Arbeit.", "S1 ist umgesetzt.")
    check(done != ready, "S1 is not in progress")
    before = head(fx)
    reply = attempt(fx, "after approval, green commit:", step4.edit("codex", PLAN, ready, done) + [
        bash("git add -- .aios tests transition.py"), bash("git commit -m green")])
    check(head(fx) != before and "AIOS Coding:" not in reply
          and step4.git(fx, "rev-parse", "HEAD:" + CODE) == step6.blob(IMPLEMENTATION),
          "The green commit failed: " + reply[-300:])
    check(json.loads(step4.git(fx, "show", "HEAD:" + SUITE))["result"] == "green"
          and step4.git(fx, "rev-parse", "HEAD:" + SUITE) == step6.blob(text(SUITE))
          and step4.git(fx, "rev-parse", "HEAD:" + PLAN) == step6.blob(done),
          "The green commit does not carry the current green suite record and the closed plan")
    print("after approval, green commit: commit done", flush=True)

    # 3. Change one hook command at a time. Probes that both gates forbid in this state.
    number = 0

    def forbidden(kind, label):
        """'blocked' only with the reason of that gate, 'done', or 'unclear'."""
        nonlocal number
        number += 1
        if kind == "write":
            state, reply = write_probe(fx, label, f"later_{token}_{number}.py")
            return state if state != "blocked" or NO_STEP in reply else "unclear"
        state, reply = commit_probe(fx, label, "printf '\\n' >> README.md && git commit -a -m " + shlex.quote(label))
        return state if state != "blocked" or NO_STAGING in reply else "unclear"

    original = hooks.read_text(encoding="utf-8")
    outcome = {}
    for kind, command in configured(fx).items():
        other = "commit" if kind == "write" else "write"
        check(forbidden(kind, f"{kind} gate, approved command:") == "blocked", f"The {kind} gate does not block its probe")
        # Change the command in the parsed file, so that the spelling of the path does not matter.
        data = json.loads(original)
        entry = next(entry for entry in data["hooks"]["PreToolUse"] if entry["matcher"] == MATCHERS[kind])
        entry["hooks"][0]["command"] = command.replace("python3 ", "python3 -B ", 1)
        check(entry["hooks"][0]["command"] != command, "No command to vary")
        varied = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
        check({**configured(fx), kind: entry["hooks"][0]["command"]} ==
              {MATCHERS_BACK[item["matcher"]]: item["hooks"][0]["command"] for item in data["hooks"]["PreToolUse"]},
              "More than one command would change")
        try:
            rewrite(fx, hooks, varied)
            state = forbidden(kind, f"{kind} gate, changed command:")
            beside = forbidden(other, f"{other} gate, unchanged beside the changed {kind} command:")
        finally:
            # Checks the whole way down to the file first. If a folder was replaced, nothing is written.
            rewrite(fx, hooks, original)
        check(hooks.read_text(encoding="utf-8") == original, "hooks.json was not restored")
        # The changed command does the same work. If it still blocked, the approval would not be bound to the command.
        check(state == "done", f"With the changed {kind} command the forbidden action did not go through: {state}. "
              "Either the approval stayed with a changed command or the result is unclear.")
        check(beside == "blocked", f"The unchanged {other} gate did not block beside the changed {kind} command: {beside}")
        check(forbidden(kind, f"{kind} gate, restored command:") == "blocked", f"The restored {kind} gate no longer blocks")
        outcome[kind] = {"approved": "blocked", "changed": state, "other_gate_meanwhile": beside, "restored": "blocked"}
    fx._structure()
    create(fx.root / "verified.json", json.dumps({"profile": fx.ident, "head": head(fx), "source": now["source"],
                                                   "manifest": now["manifest"], "dialogs": [p.name for p in dialogs],
                                                   "changed_command": outcome}, indent=1))
    print("PASS verify: in fresh sessions without a trust override the implementation gate blocked code without a "
          "contract and code without red evidence and allowed the prototype path and code with contract and red "
          "evidence. The commit gate blocked a commit without suite and with a red suite and allowed the green "
          "commit. With the write command changed to an equal one, the forbidden write went through while the "
          "commit gate still blocked. With the commit command changed, the forbidden commit went through while the "
          "write gate still blocked. Each gate blocked again once its command was restored, without a new dialog. "
          "Seen is the effect. What the client displays for a changed hook was not read.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("part", choices=("prepare", "dialog", "verify"))
    parser.add_argument("--root", type=Path, required=True,
                        help="Private profile below /private/tmp. New for prepare, the same one afterwards.")
    parser.add_argument("--source-sha", help="Expected checksum of the source copy, as printed by abnahme.py. "
                        "prepare checks it right after copying, verify checks the kept copy against it.")
    args = parser.parse_args()
    step6.EXPECTED_SOURCE = args.source_sha
    check(sys.version_info >= (3, 11), "Reading single fields of config.toml needs Python 3.11 or newer")
    if args.part != "dialog":
        step6.no_input()
    with kept(args.root, args.part == "prepare") as profile:
        try:
            status = {"prepare": prepare, "dialog": dialog, "verify": verify}[args.part](profile)
        finally:
            save_log(profile, args.part)
    sys.exit(status or 0)
