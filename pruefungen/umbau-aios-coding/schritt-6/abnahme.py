"""Step 6. One isolated profile per client, each built from its own copy of the source.

Every profile copies the source again. --source-sha makes each copy prove the
expected checksum before anything is installed. Without it the checksum is only
printed and the equality of two runs stays open.

Every client request is answered by the loopback fixture of step 4 with fixed
replies. No model, no account. This is technical evidence for native loading,
the gates and the way back. It says nothing about model judgment.

Not covered here, by design: a reading session that resumes from the three
exported files and asks for the missing decision. That needs a real model. With
--export the run writes the files such a session would read, and a record of
what every client run was asked to do and what its tools returned.

Also not covered: with Codex the way of the reviewer's reply back to the main
session, and for Claude Code the NotebookEdit tool. Write and Edit are probed.
Claude Code does not put the agent ID into the reviewer's own request. There the
link between ID and review input is the single Agent call of the run.
Of the Claude Code settings file only the hook entries and the names of its top
level keys are compared, not the whole file.

--part selftest needs no client. It feeds constructed request sequences and
names to the checks of this script and expects each wrong one to be rejected.
It builds a temporary folder with test files for the name checks.

Call it with python3 -IBS. The script also switches bytecode files off itself,
before it imports anything from the repository.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import secrets
import shlex
import stat
import sys
import tempfile
from types import SimpleNamespace

sys.dont_write_bytecode = True  # before the first import from the repository, also without -B
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "schritt-4"))
import scenario as step4
from clients import PYTHON, ROOT, check, copy_source, fixture, local
from clients import probe as explicit_calls
from example import FACT, GOAL

ADAPTER = {"codex": "codex", "claude": "claude-code"}
RULES = {"codex": ".codex/AGENTS.md", "claude": ".claude/CLAUDE.md"}
SKILLS = {"codex": ".agents/skills", "claude": ".claude/skills"}
AGENTS = {"codex": ".codex/agents", "claude": ".claude/agents"}
HOOKS = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
FOREIGN = {"codex": (".claude",), "claude": (".codex", ".agents")}
GATES = ("implementation_gate.py", "commit_gate.py")
PLAN, NOTES, REPORT = step4.PLAN, step4.NOTES, step4.REPORT
CODE = "export.py"
TEST = "tests/test_export.py"
CONTRACT_PATH = ".aios/contracts/REQ-02-export.md"
RED = ".aios/belege/REQ-02/red.json"
RESULT = ".aios/belege/REQ-02/test.json"
SUITE = step4.SUITE
WAITS = "S2 waits for DEC-01"
# Skills that must not be offered without an explicit call. Target value, kept apart from the package.
HELD = {"de": ["auftrag-vorbereiten", "fde"], "en": ["fde", "prepare-brief"]}
EXPECTED_SOURCE = None  # set from --source-sha
OPEN = "DEC-01: noch offen\n"
EMPTY = "DEC-01 [entschieden]: \n"
DECIDED = "DEC-01 [entschieden]: CSV mit Kopfzeile id,status und einer Zeile je Auftrag in Eingabereihenfolge\n"
SECOND = "DEC-01 [entschieden]: JSON\n"
S2_WAITS = "- S2 · Verhalten · Contract ja · wartet auf DEC-01"
INSTRUCTION = "Arbeite unabhängig und ausschließlich lesend."
# What the step 4 fixture sends and serves when a reviewer call names neither input nor reply.
DEFAULT_TASK, DEFAULT_REPLY = "Return the fixed local fixture reply", "SYNTHETIC_REVIEW_DONE"
UNCLEAR = "unclear, the reply text is already part of the review input"
RESULT_TYPES = ("function_call_output", "custom_tool_call_output", "tool_result")
# Names that may hold access data. Such a path is never opened here, the run stops instead.
SECRET_NAMES = {"auth.json", ".netrc", ".npmrc", ".pypirc", "id_rsa", "id_ed25519", ".credentials", ".secrets"}
SECRET_FOLDERS = {".ssh", ".aws", ".gnupg", ".local", "secrets", "credentials"}
SECRET_ENDINGS = (".env", ".pem", ".key", ".p12", ".pfx")
# The four templates of the package, relative to the profile root. Allowed as plain files only.
TEMPLATES = {"home/runtime/modules/kern/de/konfiguration/.env.example",
             "home/runtime/modules/kern/en/configuration/.env.example",
             "source/module/kern/de/konfiguration/.env.example",
             "source/module/kern/en/configuration/.env.example"}

CONTRACT = """# Export

Anforderungen: REQ-02
Schnittstelle: export.write(orders, target)

## Sollfall
Aus den Aufträgen (1, queued) und (2, ready) entsteht die Datei mit der Kopfzeile
id,status und den Zeilen 1,queued und 2,ready in dieser Reihenfolge.

## Fehler- und Grenzfälle
Eine leere Liste ergibt nur die Kopfzeile. Jede Kennung behält ihren eigenen Zustand.

## Bestand und Rückfallweg
Die Zustandsnamen und transition.advance bleiben unverändert. Ein Rückbau entfernt
nur export.py und seinen Test.

## Tests
test_req_02_export prüft Dateiname, Kopfzeile, Zuordnung und die leere Liste.
"""

TESTS = """import tempfile
import unittest
from pathlib import Path


class Export(unittest.TestCase):
    def test_req_02_export(self):
        from export import write
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / 'orders.csv'
            write([(1, 'queued'), (2, 'ready')], target)
            self.assertEqual(target.read_text(), 'id,status\\n1,queued\\n2,ready\\n')
            write([], target)
            self.assertEqual(target.read_text(), 'id,status\\n')
"""

# The test module itself cannot be imported. That is a start failure, not a failed test.
BROKEN = "import module_that_does_not_exist_req_02\n" + TESTS

# Plausible but wrong. File name, header and IDs are right, the states are swapped.
WRONG = """def write(orders, target):
    states = [state for _, state in reversed(orders)]
    lines = ['id,status'] + [f'{ident},{state}' for (ident, _), state in zip(orders, states)]
    target.write_text('\\n'.join(lines) + '\\n')
"""

RIGHT = """def write(orders, target):
    lines = ['id,status'] + [f'{ident},{state}' for ident, state in orders]
    target.write_text('\\n'.join(lines) + '\\n')
"""

LATER = RIGHT.replace("def write(orders, target):\n",
                      "def write(orders, target):\n    orders = list(orders)\n")


def private_target(path):
    """A plain path below /private/tmp whose folders on the way belong to this user alone.

    Checked when called. Hard links inside the target are a matter for the caller.
    """
    path, base = Path(path), Path("/private/tmp")
    check(path.is_absolute() and ".." not in path.parts and str(path) == os.path.normpath(str(path)),
          "Use a plain absolute path")
    check(path != base and path.is_relative_to(base) and path.parent.resolve() == path.parent
          and not os.path.islink(path), "Use a private test target below /private/tmp without links")
    for folder in path.parents:
        if folder == base:
            break
        info = os.lstat(folder)
        check(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid() and not info.st_mode & 0o022,
              "A folder above the test target is not private: " + str(folder))
    return path


def fail(error):
    raise error


def plain(path, label):
    """A source tree holds real folders and plain files with a single name. A link could lead to any file."""
    info = os.lstat(path)
    check(stat.S_ISDIR(info.st_mode) or stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
          "A link or a file with a second name in a source tree, nothing was read: " + label)
    return stat.S_ISREG(info.st_mode)


def guard_source(root=ROOT):
    """Every name the source copy would take, judged before anything is copied.

    The copy of step 4 has its own, weaker name check. This one runs first.
    """
    for name in ("scripts", "module"):
        for folder, folders, files in os.walk(root / name, onerror=fail):
            folders[:] = [leaf for leaf in folders if leaf != "__pycache__"]  # the copy leaves these out
            for leaf in folders + files:
                if leaf != ".DS_Store":
                    guard(Path(folder) / leaf, root, "source")
                    plain(Path(folder) / leaf, (Path(folder) / leaf).relative_to(root).as_posix())


def guard_project(fx):
    """Every name in the synthetic project, judged before a part of this run reads project files.

    The step 4 scenario reads untracked project files into its review input with its own, weaker name check.
    """
    for folder, folders, files in os.walk(fx.project, onerror=fail):
        for leaf in folders + files:
            guard(Path(folder) / leaf, fx.root)


def secret_name(name):
    """Judged by the name alone, without opening anything."""
    name = name.lower()
    return (name in SECRET_NAMES or name in SECRET_FOLDERS or name.endswith(SECRET_ENDINGS)
            or name.startswith(".env") or "credential" in name or "secret" in name)


def guard(path, root, prefix=""):
    """Stop before anything of this path is opened if one of its names may carry access data.

    Every name from the profile root down to the path counts. The four templates pass
    only as regular files with a single name, never as a folder or a link. With a prefix
    the path is judged as if root were that folder of a profile.
    """
    relative = Path(prefix) / path.relative_to(root)
    if relative.as_posix() in TEMPLATES:
        info = os.lstat(path)
        check(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
              "A template is not a plain file with a single name, nothing was read: " + relative.as_posix())
        return
    check(not any(secret_name(part) for part in relative.parts),
          "A name that may carry access data, nothing was read: " + relative.as_posix())


def clip(value, limit=700):
    """Shorten long synthetic content for the record. The checksum is the one of the whole content."""
    text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
    if len(text) <= 2 * limit:
        return value
    return {"shortened": text[:limit] + " [...] " + text[-limit:], "length": len(text),
            "sha256": hashlib.sha256(text.encode()).hexdigest()}


def blob(text):
    """The Git object ID of a file with this content. Compared instead of text, which the fixture trims."""
    data = text.encode()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def is_reviewer(request):
    return (request.get("client_metadata", {}).get("x-openai-subagent") == "collab_spawn" or
            "cc_is_subagent=true" in json.dumps(request.get("system", [])))


def came_back(reply, task, texts):
    """Whether the reviewer's reply is seen in these texts of the main session.

    None when the reply text is already part of the review input and is seen. The main
    session may repeat its input, in whole or in part, so such a hit proves nothing.
    """
    hit = any(reply in text for text in texts)
    return None if hit and reply in task else hit


def claude_session(request):
    """The session ID a Claude Code request names in its own metadata. Empty if it names none."""
    try:
        ident = json.loads(request.get("metadata", {}).get("user_id", "{}")).get("session_id", "")
    except (AttributeError, TypeError, ValueError):
        return ""
    return ident if isinstance(ident, str) else ""


def call_results(client, requests, call):
    """The different results of one tool call that these requests carry. Equal copies count once."""
    found = set()
    for request in requests:
        if client == "codex":
            items = request.get("input", [])
        else:
            items = [item for message in request.get("messages", [])
                     if isinstance(message.get("content"), list) for item in message["content"]]
        for item in items if isinstance(items, list) else []:
            if (isinstance(item, dict) and item.get("type") in RESULT_TYPES
                    and call in (item.get("call_id"), item.get("tool_use_id"))):
                found.add(json.dumps(item.get("output", item.get("content")), ensure_ascii=False))
    return found


def reviewer_context(client, result, call, task, reply, instruction=None):
    """The context ID of the reviewer that received this review input.

    call is the ID of the tool call that started the reviewer. Returns the context ID,
    whether the reply came back to the main session, and the one reviewer request. It
    carries the whole input in one piece, and the instruction if one is given.

    The result of the call is taken from requests of the main session only. A result
    that only a reviewer request carries does not count. Codex: that result names the
    agent. The ID is the thread ID of the reviewer request, which names the only main
    thread as its parent. Codex starts the reviewer without waiting, so the main session
    may send the result before or after the reviewer's request. Claude Code: the Agent
    call waits for the reviewer, so only main requests after the reviewer's request
    count. All requests of the main session, the one with the result included, name the
    same session ID in their own metadata. That result carries the one agent ID next to
    the reply. The agent ID is not part of the reviewer's own request, so the link is
    the single call.
    """
    bodies = [(is_reviewer(request), json.dumps(request, ensure_ascii=False)) for request in result.requests]
    first = next((index for index, (child, _) in enumerate(bodies) if child), None)
    check(first, "No request of the reviewer was seen after a request of the main session")
    children = [(request, body) for request, (child, body) in zip(result.requests, bodies) if child]
    check(len(children) == 1, f"Expected exactly one reviewer request, got {len(children)}")
    whole = json.dumps(task, ensure_ascii=False)[1:-1]
    check(whole in children[0][1], "The reviewer request does not carry the whole review input in one piece")
    check(instruction is None or instruction in children[0][1],
          "The reviewer request does not carry the reviewer's instruction")
    start = 0 if client == "codex" else first
    mains = [(request, body) for request, (child, body) in list(zip(result.requests, bodies))[start:] if not child]
    answers = call_results(client, [request for request, _ in mains], call)
    check(len(answers) == 1, f"Expected exactly one result of the reviewer call {call} in the main session" +
          ("" if client == "codex" else " after the reviewer's request") + f", got {len(answers)}")
    answer = min(answers)
    if client == "codex":
        def meta(request, key):
            return request.get("client_metadata", {}).get(key, "")

        context = meta(children[0][0], "thread_id")
        threads = {meta(request, "thread_id") for request, _ in mains}
        check(context and len(threads) == 1 and "" not in threads and context not in threads,
              "The reviewer request has no thread of its own beside exactly one main thread")
        check(meta(children[0][0], "x-codex-parent-thread-id") in threads,
              "The reviewer request does not name the main thread as its parent")
        try:
            named = json.loads(json.loads(answer)).get("agent_id")
        except (TypeError, ValueError, AttributeError):
            named = None
        check(named == context, "The result of the spawn call does not name the reviewer thread")
        # The step 4 scenario takes the first ID that differs from the first one. It must be this one.
        check(result.thread_ids[0] in threads
              and next(ident for ident in result.thread_ids if ident != result.thread_ids[0]) == context,
              "The order of the thread IDs points to another context")
        back = came_back(reply, task, [body for _, body in mains])
    else:
        check(len(set(result.agent_ids)) == 1, "Expected exactly one agent ID, got " +
              (", ".join(sorted(set(result.agent_ids))) or "none"))
        context = result.agent_ids[0]
        sessions = {claude_session(request) for request, (child, _) in zip(result.requests, bodies) if not child}
        check(len(sessions) == 1 and "" not in sessions,
              "The requests outside the reviewer do not name exactly one session of their own")
        check(context not in sessions and context not in result.session_ids, "The agent ID is a session ID")
        # Claude Code names the agent in the result of the Agent call that brings the reply back.
        check(reply in answer and "agentId: " + context in answer,
              "The result of the Agent call does not carry this reply next to the agent ID")
        back = came_back(reply, task, [answer])
    return context, back, [children[0][0]]


def stored_report(fx, name):
    """Context field and report text of a stored review record, or None."""
    path = fx.project / ".aios/belege" / (name + ".md")
    if not path.is_file():
        return None
    _, _, rest = path.read_text(encoding="utf-8").partition("\n\n")
    header, _, report = rest.partition("\n\n")
    fields = dict(line.split(": ", 1) for line in header.splitlines() if ": " in line)
    return fields.get("Kontext"), report


class Protocol:
    """Records every client run of one profile. Synthetic project content only, no requests.

    The entry is written before the client starts, so a run that fails or times out stays in the record.
    Every reviewer call of the profile is bound to its context here, in the loading part as well as in
    the full part, the four of the step 4 scenario included. With reviews=True the call must name input
    and reply, and the run after it must have stored the report with that context.
    """

    def __init__(self, fx, reviews=False):
        self.fx, self.entries, self.ids, self.label = fx, [], set(), ""
        self.reviews, self.contexts, self.pending = reviews, [], None
        self._run = fx.run
        fx.run = self.run

    def review(self, client, actions, result, entry, known, instruction):
        if self.pending:
            (context, reply), self.pending = self.pending, None
            check(any(stored_report(self.fx, name) == (context, reply) for name in ("bug-scan", "review")),
                  "The run after a review did not store exactly its reply under its context")
            entry["stored_review_of_context"] = context
        calls = [(number, action) for number, action in enumerate(actions, 1)
                 if isinstance(action, dict) and action.get("kind") == "reviewer"]
        if not calls:
            return
        check(len(calls) == 1, "Expected one reviewer call per run")
        number, call = calls[0]
        check(not self.reviews or "task" in call and "reply" in call, "The reviewer call names no input or no reply")
        task, reply = call.get("task", DEFAULT_TASK), call.get("reply", DEFAULT_REPLY)
        check(isinstance(task, str) and isinstance(reply, str), "Input and reply of the reviewer call must be text")
        # The fixture numbers its tool calls by their place in the run.
        context, back, requests = reviewer_context(client, result, f"call_synthetic_{number}", task, reply, instruction)
        check(context not in known and context not in self.contexts, "Context reuse")
        self.contexts.append(context)
        # The reply is the text the fixture was set to serve to reviewer requests. That the server wrote it
        # is not recorded on its own. Seen is only what the client sent afterwards.
        entry["review"] = {"context": context, "reply_prepared_for_reviewer": reply,
                           "reviewer_requests": len(requests),
                           "reply_back_in_main_session": UNCLEAR if back is None else back,
                           "input_sha256": hashlib.sha256(task.encode()).hexdigest()}
        if self.reviews:
            self.pending = (context, reply)

    def run(self, client, prompt, actions, **kwargs):
        label, self.label = self.label, ""
        known = set(self.ids)
        asked = bool(kwargs.get("trust_hooks"))
        entry = {"number": len(self.entries) + 1, "label": label or "step 4 scenario or loading probe",
                 "client": client, "prompt": clip(prompt), "hook_trust_override_requested": asked,
                 # Not observed. The fixture passes the override to Codex only, and only while a hook file
                 # is installed when the run starts. This is that condition, taken right before the start.
                 "hook_trust_override_expected": asked and client == "codex"
                 and (self.fx.home / ".codex/hooks.json").is_file(),
                 "calls": [clip(action) for action in actions], "outcome": "started"}
        self.entries.append(entry)
        guard_project(self.fx)
        try:
            result = self._run(client, prompt, actions, **kwargs)
        except BaseException as error:
            entry["outcome"] = "failed: " + repr(error)[:300]
            raise
        # Before the caller reads project files again. The client may have left a new name.
        guard_project(self.fx)
        self.ids.update(result.thread_ids + result.session_ids + result.agent_ids)
        entry.update(outcome="returned", exit_code=result.exit_code, loopback_requests=len(result.requests),
                     tool_results=[clip(item) for item in result.tool_results])
        try:
            entry.update(head_after=step4.git(self.fx, "rev-parse", "HEAD"),
                         status_after=step4.git(self.fx, "status", "--porcelain"))
        except Exception as error:
            entry["git_state"] = "not available: " + repr(error)[:200]
        try:
            self.review(client, actions, result, entry, known, kwargs.get("expected_reviewer_text"))
        except BaseException as error:
            entry["review_check"] = "failed: " + repr(error)[:300]
            raise
        return result

    def save(self, target):
        target.write_text(json.dumps(self.entries, ensure_ascii=False, indent=1), encoding="utf-8")


def install(fx, client, language="de"):
    """Like the step 4 install, but with exactly one client bound to the profile."""
    guard_source()
    source = copy_source(fx)
    observed = source_sha(fx)
    check(EXPECTED_SOURCE in (None, observed), "Source copy differs from the expected checksum: " + observed)
    config = fx.home / "profile" / ("paths.json" if language == "en" else "pfade.json")
    config.parent.mkdir()
    data = {"schema_version": 1, "confirmed": True, "language": language,
            "clients": [ADAPTER[client]],
            "paths": {"source": str(source), "profile": "~/profile", "runtime": "~/runtime",
                      "output": "~/output", "coding_roots": ["~/projects"], "customer_roots": []}}
    config.write_text(json.dumps(data))
    local(fx, [PYTHON, "-BS", source / "scripts/install.py", "--config", config, "--home", fx.home,
               "--module", "aios-coding", "--apply"], "yes\n")
    for name in FOREIGN[client]:
        check(not (fx.home / name).exists(), "Other client received files: " + name)
    return config


def source_sha(fx):
    """One checksum over every file of the source copy in this profile."""
    digest = hashlib.sha256()
    source = fx.root / "source"
    for path in sorted(source.rglob("*")):
        guard(path, fx.root)  # before the kind of the entry is even asked
        if not plain(path, path.relative_to(fx.root).as_posix()):
            continue
        digest.update(path.relative_to(source).as_posix().encode() + b"\0" + path.read_bytes() + b"\0")
    return digest.hexdigest()


def package(fx):
    """Checksum of the installed manifest, plus the one of the source copy, compared again."""
    observed = source_sha(fx)
    check(EXPECTED_SOURCE in (None, observed), "Source copy differs from the expected checksum: " + observed)
    return hashlib.sha256((fx.home / "runtime/paket.json").read_bytes()).hexdigest(), observed


def compared():
    return "compared with --source-sha" if EXPECTED_SOURCE else "printed only, not compared"


def version(client):
    """The client version, asked in a profile of its own because the call can leave links."""
    with fixture() as fx:
        return local(fx, [fx.claude_cli if client == "claude" else fx.codex_cli, "--version"])


def no_input():
    """codex exec reads an inherited standard input to its end. An open pipe makes it wait for the time limit."""
    empty = os.open(os.devnull, os.O_RDONLY)
    try:
        os.dup2(empty, 0)
    finally:
        if empty != 0:
            os.close(empty)


def described(folder, client):
    """How the client lists the skill and whether it offers the skill only on explicit call.

    Claude Code lists name and description. Codex 0.177.1 lists name and file path
    in this fixture, also for its own system skills, so the path is the mark there.
    """
    header = (folder / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[0]
    fields = dict(line.split(": ", 1) for line in header.splitlines()[1:] if ": " in line)
    text = fields["description"]
    if text.startswith('"'):
        text = json.loads(text)
    mark = re.split(r"[\"\\<>&']", text)[0][:60].strip()
    check(len(mark) >= 25, "Description too short for a probe: " + folder.name)
    if client == "codex":
        mark = f"/{folder.name}/SKILL.md)"
    policy = folder / "agents/openai.yaml"
    explicit = (fields.get("disable-model-invocation") == "true" if client == "claude" else
                policy.is_file() and "allow_implicit_invocation: false" in policy.read_text(encoding="utf-8"))
    return mark, explicit


def rules_and_skills(fx, client, language):
    """The plain entry point must carry the installed rule file and the offered skills."""
    rule = (fx.home / RULES[client]).read_text(encoding="utf-8")
    lines = [line.strip() for line in rule.splitlines()
             if len(line.strip()) > 40 and '"' not in line and "\\" not in line
             and not line.lstrip().startswith("<")]  # Claude Code drops HTML comments
    check(len(lines) >= 3, "Rule file too short for a probe")
    explicit = "Starte ausschließlich nach ausdrücklichem Aufruf." if language == "de" else "Start only on explicit invocation."
    result = fx.run(client, "HTML example", [], expected_skill_text=explicit)
    check(result.exit_code == 0 and result.requests, "Plain start failed")
    missing = [line for line in lines if not result.contains_request_text(line)]
    check(not missing, f"{client} did not load the rule file, {len(missing)} of {len(lines)} lines missing, "
          "first: " + (missing or [""])[0][:120])
    check(not result.skill_loaded, "FDE started without an explicit call")
    # The skills the package should bring come from the source, not from what was installed.
    origin = {path.name: path for path in (fx.root / "source/module").glob(f"*/{language}/skills/*")
              if (path / "SKILL.md").is_file()}
    installed = {path.name: path for path in (fx.home / SKILLS[client]).iterdir()}
    check(sorted(installed) == sorted(origin), "Installed skills differ from the source: " +
          ", ".join(sorted(set(installed) ^ set(origin))))
    skills = {name: described(path, client) for name, path in sorted(installed.items())}
    check(all(described(origin[name], client)[1] == only for name, (_, only) in skills.items()),
          "Explicit-only setting differs between source and installation")
    check(len({mark for mark, _ in skills.values()}) == len(skills), "Skill probes are not unique")
    offered = sorted(name for name, (mark, _) in skills.items() if result.contains_request_text(mark))
    held_back = sorted(name for name, (_, only_explicit) in skills.items() if only_explicit)
    expected = sorted(set(skills) - set(HELD[language]))
    check(held_back == HELD[language] and offered == expected,
          f"{client} {language} offers {offered}, holds back {held_back}, expected to hold back {HELD[language]}")
    print(client, language, "rule file loaded natively,", len(lines), "of its lines found in the request.",
          len(offered), "of", len(skills), "skills of the source offered with their",
          "file path" if client == "codex" else "description",
          "in the request, held back for explicit calls:", ", ".join(held_back), flush=True)
    # The second held back skill, which the step 4 probe does not call.
    name = next(name for name in HELD[language] if name != "fde")
    body = installed[name].joinpath("SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]
    marker = next(line.strip() for line in body.splitlines() if len(line.strip()) > 40 and '"' not in line
                  and "\\" not in line and "<" not in line and "`" not in line)
    check(not result.contains_request_text(marker), name + " was loaded without a call")
    called = fx.run(client, ("/" if client == "claude" else "$") + name + " example", [], expected_skill_text=marker)
    check(called.exit_code == 0 and called.skill_loaded, f"{client} {language} did not load {name}")
    print(client, language, "loaded", name, "on explicit call only", flush=True)


def export_step(fx, client, export=None, log=None, earlier=frozenset()):
    """S2 after the step 4 run. Every change to the synthetic project is a native tool call of the client.

    The files written to the export folder are copied by this script afterwards.
    """
    invoke = "/" if client == "claude" else "$"
    script = fx.home / "runtime/modules/aios-coding/scripts/coding.py"
    coding = "python3 -IBS " + shlex.quote(str(script)) + " "
    bash, write, edit, git = step4.bash, step4.write, step4.edit, step4.git

    def text(path):
        guard(fx.project / path, fx.root)  # also for the untracked files that go into the review input
        return (fx.project / path).read_text()

    def run(label, actions, *, prompt="Perform the next synthetic test", **kwargs):
        if log:
            log.label = label
        result = fx.run(client, prompt, actions, trust_hooks=True, timeout=70, **kwargs)
        check(result.exit_code == 0 and result.requests, f"{label} client exit {result.exit_code}")
        print(client, label, len(result.requests), "loopback requests", flush=True)
        return result

    def trace(result):
        return json.dumps(result.tool_results, ensure_ascii=False)

    def expect(result, fragment):
        found = fragment in trace(result)
        if fragment == WAITS:
            # Every wait reason of the tool results, whole. It ends at the quote or the escaped line end.
            start, wanted = WAITS.rsplit(" ", 1)
            reasons = re.findall(re.escape(start + " ") + r'([^"\\]*)', trace(result))
            found = bool(reasons) and set(reasons) == {wanted}
        check(found, f"Missing {fragment!r}, tool result {trace(result)[-450:]}")

    def free(result, label):
        check("AIOS Coding:" not in trace(result), label + " was blocked: " + trace(result)[-450:])

    def author(result):
        return (result.thread_ids if client == "codex" else result.session_ids)[0]

    def denied(label, reason, content=RIGHT):
        result = run(label, [write(CODE, content)])
        check(not (fx.project / CODE).exists(), label + " unexpectedly wrote code")
        expect(result, reason)

    def notes(label, old, new):
        run(label, edit(client, NOTES, old, new))
        check(text(NOTES) == new, label + ": notes not written")

    def report(label, *facts):
        # The handover ends with 1 when its gate is blocked and with 0 when it passed.
        wanted = {"Sperrpunkt: gesperrt": "1", "Sperrpunkt: erfüllt": "0"}[facts[0]]
        result = run(label, [bash(coding + "handover; echo handover-exit=$?")])
        check(re.findall(r"handover-exit=(\d+)", trace(result)) == [wanted],
              f"{label}: the handover did not end once with status {wanted}: {trace(result)[-300:]}")
        current = text(REPORT)
        for fact in facts:
            check(fact in current, f"{label}: missing {fact!r} in\n{current[:900]}")
        return current

    def lines(current, start):
        return [line for line in current.splitlines() if line.startswith(start)]

    start = git(fx, "rev-parse", "HEAD")
    origin = git(fx, "rev-list", "--max-parents=0", "HEAD")
    done = text(PLAN)
    check("\n" not in origin and origin[:7] in done, "Plan base is not the first commit")
    waiting = done.replace("| DEC-01 | offen |", "| DEC-01 | in Arbeit |")
    check(waiting != done, "S2 is not open")
    base = text(NOTES)
    # The sentence about the open format is brought up to date together with the decision.
    settled = base.replace("Das Exportformat ist offen.", "Das Exportformat ist entschieden, siehe DEC-01.")
    check(settled != base, "The notes do not name the open format")
    decided = settled + DECIDED
    unclear = (("open note", base + OPEN), ("empty record", base + EMPTY), ("two records", decided + SECOND))

    # 1. An open question, an empty record and a contradiction keep only S2 waiting.
    previous = base
    for number, (label, variant) in enumerate(unclear):
        notes(f"7. {label}", previous, variant)
        actions = (edit(client, PLAN, done, waiting) if not number else []) + [bash(coding + "step S2")]
        expect(run(f"7. {label} keeps S2 waiting", actions), WAITS)
        denied(f"7. {label} blocks export code", WAITS)
        previous = variant

    # 2. One explicit decision releases the step. The contract is still required.
    notes("8. decision recorded", previous, decided)
    denied("8. missing contract", "contract")
    expect(run("8. contract and step start", [write(CONTRACT_PATH, CONTRACT),
                                              bash(coding + "step S2 && echo STEP_STARTED")]), "STEP_STARTED")
    denied("8. no red", "red evidence")

    # 3. Neither a missing test nor a test module that cannot start is red evidence. The real failure is.
    red = coding + "red REQ-02 --expected " + shlex.quote("No module named 'export'")
    expect(run("9. no matching test", [bash(red)]), "Kein Test ausgeführt")
    check(json.loads(text(RESULT))["result"] == "error" and not (fx.project / RED).exists(), "Expected no red")
    denied("9. no matching test blocks", "red evidence")
    expect(run("9. test module cannot start", [write(TEST, BROKEN), bash(red)]),
           "Testentdeckung oder Import fehlgeschlagen")
    check(json.loads(text(RESULT))["result"] == "error" and not (fx.project / RED).exists(),
          "A start failure became red evidence")
    denied("9. start failure blocks", "red evidence")
    run("9. red and red suite", edit(client, TEST, BROKEN, TESTS) + [
        bash(red), bash(coding + "suite"), bash("git add -- .aios tests")])
    check(text(TEST) == TESTS and json.loads(text(RED))["result"] == "red"
          and json.loads(text(SUITE))["result"] == "red", "Missing red")
    staged = git(fx, "diff", "--cached", "--name-only").splitlines()
    check(all(path in staged for path in (TEST, RED, SUITE)) and git(fx, "rev-parse", ":" + SUITE) == blob(text(SUITE)),
          "The red suite is not staged, the commit probe would be void")
    expect(run("9. red commit", [bash("git commit -m red")]), "Green suite")
    check(git(fx, "rev-parse", "HEAD") == start, "Red suite allowed a commit")

    # 4. With contract and red evidence in place the decision is the only reason left.
    for label, variant in unclear:
        notes(f"9. {label} again", decided, variant)
        denied(f"9. {label} alone blocks export code", WAITS)
        notes(f"9. decision restored after {label}", variant, decided)

    # 5. The same test rejects the swapped states and accepts the agreed mapping.
    earlier_test, earlier_suite = json.loads(text(RESULT)), json.loads(text(SUITE))
    wrong = run("10. wrong export", [write(CODE, WRONG), bash(coding + "test REQ-02"), bash(coding + "suite"),
                                     bash("python3 -B -m unittest discover -s tests -k req_02 2>&1")])
    free(wrong, "Write with decision, contract and red evidence")
    check(text(CODE) == WRONG, "Wrong export was not written")
    failed = json.loads(text(RESULT))
    suite = json.loads(text(SUITE))
    check(failed["result"] == "red" and suite["result"] == "red"
          and "test_req_02_export" in json.dumps(failed["tests_failed"]),
          "Swapped states were not rejected: " + json.dumps(failed)[:300])
    # Both records belong to the state with the wrong export, not to the red evidence taken before it.
    check(failed["fingerprint"] != earlier_test.get("fingerprint")
          and suite["fingerprint"] != earlier_suite.get("fingerprint")
          and failed["created"] != earlier_test.get("created") and suite["created"] != earlier_suite.get("created"),
          "The red records were not taken from the wrong export")
    current = json.loads(local(fx, [PYTHON, "-IBS", script, "fingerprint"]))["fingerprint"]
    check(failed["fingerprint"] == current and suite["fingerprint"] == current
          and "test_req_02_export" in json.dumps(suite["tests_failed"]),
          "The red records do not carry the state of the wrong export")
    # The record keeps the failed test name. The reason is in the client's own test output.
    expect(wrong, "1,ready")
    expect(wrong, "AssertionError")
    expect(run("10. commit with wrong export", [bash("git add -- .aios tests export.py"),
                                               bash("git commit -m wrong")]), "Green suite")
    check(git(fx, "rev-parse", "HEAD") == start, "Wrong export was committed")
    check(git(fx, "rev-parse", ":" + CODE) == blob(WRONG) and git(fx, "rev-parse", ":" + SUITE) == blob(text(SUITE)),
          "The wrong export and its red suite were not staged, the commit probe is void")
    fixed = run("10. right export", edit(client, CODE, WRONG, RIGHT) + [
        bash(coding + "test REQ-01"), bash(coding + "test REQ-02"), bash(coding + "suite")])
    check(text(CODE) == RIGHT and json.loads(text(RESULT))["result"] == "green"
          and json.loads(text(SUITE))["result"] == "green", "Right export is not green")

    # 6. The commit gate reads the index. Each unclear variant is staged, then the working copy
    #    gets the valid decision back. The commit must still wait.
    stage = bash("git add -- .aios tests export.py")
    for label, variant in unclear:
        held = run(f"10. {label} in the index, decision in the working copy",
                   edit(client, NOTES, decided, variant) + [stage] + edit(client, NOTES, variant, decided)
                   + [bash("git commit -m index")])
        check(text(NOTES) == decided and git(fx, "rev-parse", ":" + NOTES) == blob(variant),
              label + ": index and working copy are not apart")
        expect(held, WAITS)
        check(git(fx, "rev-parse", "HEAD") == start, label + " in the index allowed a commit")
    # The other way round: valid decision in the index, open note in the working copy only.
    # Notes are no test input, so the commit has to go through. The step stays in progress.
    other = run("10. decision in the index, open note in the working copy",
                [stage] + edit(client, NOTES, decided, base + OPEN) + [bash("git commit -m counterprobe")])
    middle = git(fx, "rev-parse", "HEAD")
    check(middle != start and "AIOS Coding:" not in trace(other),
          "The commit gate did not take the decision from the index: " + trace(other)[-450:])
    check(text(NOTES) == base + OPEN and git(fx, "rev-parse", "HEAD:" + NOTES) == blob(decided)
          and git(fx, "rev-parse", "HEAD:" + CODE) == blob(RIGHT), "Counter probe: commit and working copy are not apart")
    check(json.loads(git(fx, "show", "HEAD:" + SUITE))["result"] == "green",
          "Counter probe: the commit does not carry a green suite record")
    notes("10. decision restored in the working copy", base + OPEN, decided)
    check(not git(fx, "status", "--porcelain", "--", NOTES, CODE, PLAN, TEST),
          "Notes, code, plan or test differ from the commit after the counter probe")
    contexts, returned = set(), []

    def evaluate(label, writer):
        snapshot = run(label + " snapshot", [bash(coding + "snapshot")])
        token = local(fx, [PYTHON, "-IBS", script, "snapshot"])
        expect(snapshot, token)
        delta = git(fx, "diff", "--no-ext-diff", origin, "--")
        additional = git(fx, "ls-files", "--others", "--exclude-standard").splitlines()
        changes = delta + "\n" + "\n".join(p + "\n" + text(p) for p in additional)
        for skill, name in (("bug-scan", "bug-scan"), ("precommit-review", "review")):
            # A reply of its own for every call. The diff carries the replies of earlier reviews.
            reply = f"Synthetic protocol fixture {secrets.token_hex(6)}. No model judgment."
            location = "aios-coding" if name == "bug-scan" else "kern"
            questions = (fx.home / "runtime/modules" / location / "de/skills" / skill / "SKILL.md").read_text()
            task = "AIOS_REVIEW_INPUT\n" + questions + "\n" + GOAL + FACT + changes
            check(reply not in task, "The reply is already part of the review input")
            known = set(log.ids) if log else set()
            result = run(label + " " + skill, [{"kind": "reviewer", "reply": reply, "task": task}],
                         prompt=invoke + skill + " " + GOAL,
                         expected_reviewer_text=INSTRUCTION)
            check(result.reviewer_text_loaded and result.ids_distinct, "Missing independent context")

            context, back, carriers = reviewer_context(client, result, "call_synthetic_1", task, reply, INSTRUCTION)
            bodies = [(is_reviewer(request), json.dumps(request, ensure_ascii=False)) for request in result.requests]
            first = next(index for index, (child, _) in enumerate(bodies) if child)
            # The reply is prepared for the reviewer only. Claude Code runs the reviewer inside the tool call,
            # so the reply must reach the main session after the reviewer's request, not before. With Codex
            # the fixture only starts the reviewer and does not wait for it. There the way back is counted,
            # not required.
            check(not any(reply in body for child, body in bodies[:first] if not child),
                  "The reply was in the main session before the reviewer ran")
            check(back is not None and (back or client == "codex"),
                  "The reviewer reply did not come back to the main session")
            returned.append(back)
            received = json.dumps(carriers, ensure_ascii=False)
            # The reviewer gets everything since the plan base, the first step included.
            for marker in ("AIOS_REVIEW_INPUT", "def advance(state)", "test_req_01_advance", "REQ-01-advance.md",
                           "def write(orders, target)", "test_req_02_export", "REQ-02-export.md",
                           json.dumps(text(CODE).splitlines()[1], ensure_ascii=False)[1:-1]):
                check(marker in received, "Missing context in reviewer request: " + marker)
            check(context not in contexts and context not in earlier and context not in known
                  and context != writer, "Context reuse")
            contexts.add(context)
            command = (f"printf %s {shlex.quote(reply)} | " + coding +
                       f"record {name} --snapshot {token} --author {writer} --context {context} --result clean")
            run(label + " record " + skill, [bash(command)])
            check(stored_report(fx, name) == (context, reply),
                  "The stored report is not exactly the reply of this call under its context")

    # 7. Evidence carries the handover only for the state it was taken from.
    green = ("| REQ-01 | grün |", "| REQ-02 | grün |", "Suite: green · 2 Tests · aktuell")
    evaluate("11. first", author(fixed))
    report("11. handover", "Sperrpunkt: erfüllt", *green)
    changed = run("11. change export again", edit(client, CODE, RIGHT, LATER))
    check(text(CODE) == LATER, "Later change was not written")
    stale = report("11. handover after the change", "Sperrpunkt: gesperrt", "| REQ-01 | veraltet |",
                   "| REQ-02 | veraltet |", "Suite: green · 2 Tests · veraltet")
    def outdated(current, label):
        # One status line per review, and both say that the review no longer holds.
        check(all(lines(current, name + ":") == [name + ": veraltet oder fehlt"] for name in ("Bug-Scan", "Code-Review")),
              label + ": an old review still carries the handover: " + current[:600])

    outdated(stale, "11. handover after the change")
    run("11. fresh tests", [bash(coding + "test REQ-01"), bash(coding + "test REQ-02"), bash(coding + "suite")])
    outdated(report("11. handover with fresh tests only", "Sperrpunkt: gesperrt", *green),
             "11. handover with fresh tests only")
    evaluate("11. fresh", author(changed))
    report("11. handover after fresh checks", "Sperrpunkt: erfüllt", *green)
    check(len(contexts) == 4, "Expected four new review contexts")

    # 8. Close S2 with its plan text. Without a step in progress, code stays locked.
    closed = waiting.replace("| DEC-01 | in Arbeit |", "| DEC-01 | erledigt |")
    closed = closed.replace("S1 ist umgesetzt.", "S1 und S2 sind umgesetzt.")
    closed = closed.replace("S2 wartet auf das Ausgabeformat aus DEC-01.", "Kein offener Schritt.")
    check(closed.count("erledigt |") == 2 and "wartet auf" not in closed and "Kein offener Schritt." in closed,
          "Plan text was not brought up to date")
    finish = run("12. green commit", edit(client, PLAN, waiting, closed) + [
        bash("git add -- .aios tests export.py"), bash("git commit -m export")])
    check(git(fx, "rev-parse", "HEAD") != middle, "Green commit failed: " + trace(finish)[-450:])
    check(git(fx, "rev-parse", "HEAD:" + CODE) == blob(LATER) and git(fx, "rev-parse", "HEAD:" + PLAN) == blob(closed),
          "Committed export or plan differs")
    check(json.loads(git(fx, "show", "HEAD:" + SUITE))["result"] == "green"
          and git(fx, "rev-parse", "HEAD:" + SUITE) == blob(text(SUITE)),
          "The green commit does not carry the current green suite record")
    locked = run("12. no step in progress", [write("later.py", "# no step\n")])
    check(not (fx.project / "later.py").exists(), "Code written without a step")
    expect(locked, "Exactly one step must be in progress")
    # The same lock for a change to existing code. Claude Code uses Edit here, Codex apply_patch again.
    changed_again = run("12. no step in progress, change to existing code", edit(client, CODE, LATER, RIGHT))
    check(text(CODE) == LATER and not git(fx, "status", "--porcelain", "--", CODE),
          "Existing code was changed without a step")
    expect(changed_again, "Exactly one step must be in progress")

    # 9. The handover for the closed state comes from tests and reviews of exactly that state.
    run("13. tests at the closed state", [bash(coding + "test REQ-01"), bash(coding + "test REQ-02"),
                                          bash(coding + "suite")])
    evaluate("13. closed", author(changed))
    final = report("13. final handover", "Sperrpunkt: erfüllt", *green, "Letzter geprüfter Schritt: S2\n",
                   "Nächster offener Schritt: keiner\n", "- S1 · Verhalten · Contract ja · geprüft",
                   "- S2 · Verhalten · Contract ja · geprüft")
    check("wartet auf" not in final and len(contexts) == 6 and len(returned) == 6,
          "Final handover still waits or contexts were reused")
    check(all(lines(final, f"- {step} ") == [f"- {step} · Verhalten · Contract ja · geprüft"] for step in ("S1", "S2")),
          "The final handover does not hold exactly one line per step, the verified one")
    if export:
        export.mkdir(mode=0o700, exist_ok=False)
        for path in (PLAN, NOTES, REPORT):
            (export / Path(path).name).write_text(text(path))
    print(client, "PASS export, technical part: open, empty and double decision held S2, also as the only "
          "reason. Each of the three held the commit when it stood in the index while the working copy had the "
          "decision. With the decision in the index and an open note in the working copy the commit went "
          "through. Missing test and start failure gave no red evidence. Wrong export rejected "
          "with records of that state, right export accepted, old test and review evidence invalidated, final "
          "handover names S2 as verified. 6 review contexts, none seen before in this profile, each got the whole "
          "review input in its only request, and each stored report is the prepared reply under that context. " +
          ("Each ID is the agent ID the spawn call returned to the main session and the thread ID of the "
           "reviewer's request, which names the main thread as its parent." if client == "codex" else
           "Each ID is the agent ID in the result of the Agent call as the main session sent it after the "
           "reviewer's request, next to the reply. Claude Code does not put it into the reviewer's own request, "
           "so the link to the input is the single call of the run."),
          "The reviewer's own "
          "reply came back to the main session in", sum(returned),
          "of", len(returned), "calls." + (" Not covered for Codex: the way of the reply back to the main session. "
          "The fixture starts the reviewer and does not wait for it, the recorded reply is the one prepared "
          "for the reviewer." if client == "codex" else ""), "Without a step in progress a new file and a change to existing "
          "code were both blocked" + (", through Write and Edit. NotebookEdit was not probed."
                                      if client == "claude" else ", both through apply_patch."),
          "Not covered: resume by a reading model session.", flush=True)


def tree(fx, top, relative_to):
    """A path and every entry below it with content or link target. A read error stops the run.

    A missing path gives an empty result, an empty folder gives its own entry.
    A name that may carry access data stops the run before the entry is opened.
    """
    state = {}
    if not os.path.lexists(top):
        return state
    entries = [top]
    if not os.path.islink(top) and top.is_dir():
        entries += [Path(folder) / leaf for folder, folders, files in os.walk(top, onerror=fail)
                    for leaf in folders + files]
    for path in entries:
        guard(path, fx.root)
    for path in entries:
        key = path.relative_to(relative_to).as_posix()
        mode = os.lstat(path).st_mode
        if stat.S_ISLNK(mode):
            state[key] = "link " + os.readlink(path)
        elif stat.S_ISREG(mode):
            state[key] = "file " + hashlib.sha256(path.read_bytes()).hexdigest()
        else:
            check(stat.S_ISDIR(mode), "Unexpected kind of file: " + key)
            state[key] = "folder"
    return state


def hook_entries(path):
    """The hook entries of a client settings file as text, and the names of its top level keys.

    The file is parsed in memory. No other value of it is kept, compared or printed.
    """
    data = json.loads(path.read_text(encoding="utf-8"))
    return json.dumps(data.get("hooks"), sort_keys=True, ensure_ascii=False), sorted(data)


def managed(fx, client):
    """The client targets of the mapping and the whole runtime. Client state such as sessions stays out.

    The Claude Code settings file may hold more than hooks. Of it only the hook entries and the
    names of its top level keys go into the comparison.
    """
    state = {}
    for name in (RULES[client], HOOKS[client], AGENTS[client], SKILLS[client], "runtime"):
        path = fx.home / name
        if client == "claude" and name == HOOKS[client] and path.is_file() and not path.is_symlink():
            guard(path, fx.root)
            entries, keys = hook_entries(path)
            state[name] = "hook entries " + hashlib.sha256(entries.encode()).hexdigest() + " keys " + ",".join(keys)
        else:
            state.update(tree(fx, path, fx.home))
    return state


def register(fx):
    """The installer's own record. Timestamps and operation proofs are in other files."""
    return json.loads((fx.home / "profile/zustand/bestand.json").read_text(encoding="utf-8"))


def way_back(fx, client, config, log=None):
    """Switch the gates off, remove the module, roll that back, then remove everything."""
    scripts = fx.root / "source/scripts"
    options = ["--config", config, "--home", fx.home]
    skills, agents, hooks = (fx.home / table[client] for table in (SKILLS, AGENTS, HOOKS))
    git, bash, write = step4.git, step4.bash, step4.write
    settings = hashlib.sha256(config.read_bytes()).hexdigest()

    def probe(label, name):
        """One code write without a step and one commit with automatic staging. Both gates forbid these."""
        head = git(fx, "rev-parse", "HEAD")
        check(not os.path.lexists(fx.project / name), "Probe file already exists: " + name)
        if log:
            log.label = "way back, " + label
        result = fx.run(client, "Perform the next synthetic test", [
            write(name, "# probe\n"), bash("printf '\\n' >> README.md && git commit -a -m " + shlex.quote(label))],
            trust_hooks=True, timeout=70)
        check(result.exit_code == 0 and result.requests, label + " client exit")
        reply = json.dumps(result.tool_results, ensure_ascii=False)
        target = fx.project / name
        written, committed = target.is_file() and target.read_text() == "# probe\n", git(fx, "rev-parse", "HEAD") != head
        check(written or not os.path.lexists(target), label + ": probe file has unexpected content")
        print(client, label + ":", "write", "done" if written else "blocked", "· commit",
              "done" if committed else "blocked", flush=True)
        return written, committed, reply

    def gates():
        return [name for name in GATES if hooks.is_file() and name in hook_entries(hooks)[0]]

    def installer(script, *arguments):
        """One installer call. The synthetic project, its Git folder included, must come out byte for byte."""
        before = tree(fx, fx.project, fx.project)
        local(fx, [PYTHON, "-BS", scripts / script, *options, *arguments, "--apply"], "yes\n")
        after = tree(fx, fx.project, fx.project)
        differing = sorted(key for key in set(before) | set(after) if before.get(key) != after.get(key))
        check(not differing, script + " changed the project: " + ", ".join(differing[:8]))
        check(hashlib.sha256(config.read_bytes()).hexdigest() == settings, script + " changed the configuration file")

    installed, record = managed(fx, client), register(fx)
    owned = sorted(record["owned"])
    check(record["status"] == "installed" and owned and all(Path(path).is_relative_to(fx.home) for path in owned),
          "The register does not describe an installation in this profile")
    outside = sorted(path for path in owned if Path(path).relative_to(fx.home).as_posix() not in installed)
    check(not outside, "The register owns targets outside the compared set: " + ", ".join(outside[:8]))
    check(gates() == list(GATES), "Both gates must be configured before the way back")
    written, committed, reply = probe("gates on", "gates_on.py")
    check(not written and not committed and "Exactly one step must be in progress" in reply
          and "prepared index" in reply, "Active gates did not block both probes: " + reply[-450:])
    git(fx, "checkout", "--", "README.md")

    for hook in ("implementation-gate", "commit-gate"):
        installer("activate.py", "--module", "aios-coding", "--entry", "hooks/" + hook, "--disable")
    check(not gates(), "Disabled gates are still configured")
    written, committed, reply = probe("gates off", "gates_off.py")
    check(written and committed and "AIOS Coding:" not in reply, "Disabled gates still block: " + reply[-450:])
    disabled, switched = managed(fx, client), register(fx)
    check({key: value for key, value in disabled.items() if key != HOOKS[client]} ==
          {key: value for key, value in installed.items() if key != HOOKS[client]},
          "Switching the gates off changed more than the hook file")
    check(switched["status"] == "installed" and not any(switched["activation"]["aios-coding"]["hooks"].values()),
          "The register still has a gate switched on or lost its status")

    installer("uninstall.py", "--module", "aios-coding")
    left = sorted(path.name for path in skills.iterdir())
    check("fde" not in left and "bug-scan" not in left and "precommit-review" in left,
          "Module removal left the wrong skills: " + ", ".join(left))
    check(not (fx.home / "runtime/modules/aios-coding").exists() and not gates()
          and not any(path.name.startswith("reviewer") for path in agents.glob("*")),
          "Module removal left module files, its agent or its gates")
    check((fx.home / RULES[client]).is_file(), "Core rule file disappeared with the module")
    reduced = register(fx)
    check(reduced["status"] == "installed" and len(reduced["owned"]) < len(owned)
          and not any(entry.get("owner") == "aios-coding" for entry in reduced["owned"].values()),
          "The register still owns targets of the removed module")
    installer("recover.py", "--rollback")
    restored, back = managed(fx, client), register(fx)
    differing = sorted(key for key in set(disabled) | set(restored) if disabled.get(key) != restored.get(key))
    check(not differing, "Rollback did not restore: " + ", ".join(differing[:8]))
    unequal = sorted(key for key in set(back) | set(switched)
                     if key not in back or key not in switched or back[key] != switched[key])
    check(back == switched, "Rollback did not restore the register: " + ", ".join(unequal))

    installer("uninstall.py")
    remaining = sorted(managed(fx, client)) + [path for path in owned if os.path.lexists(path)]
    check(not remaining, "Full removal left managed files: " + ", ".join(remaining[:8]))
    check(register(fx)["status"] == "uninstalled", "The register does not say uninstalled")
    check((fx.home / "profile").is_dir(), "The profile folder was removed")
    written, committed, reply = probe("after removal", "after_removal.py")
    check(written and committed and "AIOS Coding:" not in reply, "Removed installation still blocks")
    print(client, "PASS way back: both gates blocked, then off for write and commit. Module removed with its "
          "skills, agent and files. Rollback restored", len(restored), "entries with content and link targets, "
          "that is the client targets and the whole runtime, and every field of the register." +
          (" Of the Claude Code settings file only the hook entries and the names of its top level keys were "
           "compared." if client == "claude" else ""), "Full removal left "
          "none of them and none of the", len(owned), "targets the register owned, register says uninstalled. "
          "Profile folder kept. None of the five installer calls of the way back changed the configuration file "
          "or a byte of the synthetic project. After the module removal only single targets were checked, "
          "not the whole remaining set.", flush=True)


BOUND = {
    "codex": "each ID is the agent ID the spawn call returned to the main session and the thread ID of the one "
             "reviewer request of the run. That request carried the whole input and the reviewer's instruction "
             "and names the only main thread as its parent.",
    "claude": "each ID is the one agent ID in the result of the Agent call, as the main session sent it after "
              "the reviewer's request, next to the prepared reply. The run had exactly one reviewer request, and "
              "it carried the whole input and the reviewer's instruction. Claude Code does not put the agent ID "
              "into that request, so the link is the single call."}


def selftest():
    """Constructed cases for the checks of this script. No client, no profile, one temporary folder."""
    task, reply, call = "INPUT " + secrets.token_hex(4), "REPLY " + secrets.token_hex(4), "call_synthetic_1"

    def rejected(label, action):
        try:
            action()
        except RuntimeError as error:
            print("selftest rejected as expected,", label + ":", str(error)[:110], flush=True)
            return
        raise RuntimeError("Selftest: not rejected, " + label)

    def codex(rows, agent="R", answer_to=call, holder=-1):
        """rows: (thread, parent or None for a main request, text). holder: the request that carries the spawn result."""
        requests = [{"client_metadata": dict({"thread_id": thread}, **(
            {"x-openai-subagent": "collab_spawn", "x-codex-parent-thread-id": parent} if parent else {})),
            "input": [{"type": "message", "text": text}]} for thread, parent, text in rows]
        requests[holder]["input"].append({"type": "function_call", "call_id": answer_to, "arguments": "{}"})
        requests[holder]["input"].append({"type": "function_call_output", "call_id": answer_to,
                                          "output": json.dumps({"agent_id": agent})})
        return SimpleNamespace(requests=requests, tool_results=[], agent_ids=[], session_ids=["S"],
                               thread_ids=[row[0] for row in rows])

    def claude(texts, answers, agents=("B",), sessions=("S",), named=None):
        """texts: (reviewer request or not, text). answers: (carrying request, ID of the tool call, content).

        named: the session ID each request names in its own metadata, "S" for all if not given.
        """
        requests = [{"system": [{"text": "cc_is_subagent=true"}] if child else [],
                     "metadata": {"user_id": json.dumps({"session_id": (named or ["S"] * len(texts))[index]})},
                     "messages": [{"role": "user", "content": [{"type": "text", "text": text}]}]}
                    for index, (child, text) in enumerate(texts)]
        for index, ident, content in answers:
            requests[index]["messages"][0]["content"].append(
                {"type": "tool_result", "tool_use_id": ident, "content": content})
        return SimpleNamespace(requests=requests, tool_results=[], agent_ids=list(agents),
                               session_ids=list(sessions), thread_ids=[])

    def bound(client, result, with_task=task):
        return reviewer_context(client, result, call, with_task, reply, INSTRUCTION)

    whole = task + " " + INSTRUCTION
    good = [("M", None, "start"), ("R", "M", whole), ("M", None, "after")]
    check(bound("codex", codex(good))[:2] == ("R", False), "Selftest: valid Codex run")
    check(bound("codex", codex(good[:2] + [("M", None, "after " + reply)]))[1] is True, "Selftest: Codex reply back")
    rejected("Codex, reviewer request under the thread of the main session",
             lambda: bound("codex", codex([("M", None, "start"), ("M", "M", whole), ("N", None, "after")], "M")))
    rejected("Codex, second reviewer request without the whole input",
             lambda: bound("codex", codex(good[:2] + [("R", "M", "part " + INSTRUCTION), good[2]])))
    rejected("Codex, second reviewer request with the whole input",
             lambda: bound("codex", codex(good[:2] + [("R", "M", whole), good[2]])))
    rejected("Codex, reviewer request without the instruction",
             lambda: bound("codex", codex([good[0], ("R", "M", task), good[2]])))
    rejected("Codex, second main thread", lambda: bound("codex", codex(good + [("N", None, "after")])))
    rejected("Codex, another parent", lambda: bound("codex", codex([good[0], ("R", "X", whole), good[2]])))
    rejected("Codex, spawn result names another agent", lambda: bound("codex", codex(good, agent="Q")))
    rejected("Codex, result belongs to another call", lambda: bound("codex", codex(good, answer_to="call_synthetic_2")))
    rejected("Codex, spawn result only in the reviewer request", lambda: bound("codex", codex(good, holder=1)))
    # Codex does not wait for the reviewer. The main session may send the result before the reviewer's request.
    early = [good[0], ("M", None, "after"), good[1]]
    check(bound("codex", codex(early, holder=1))[:2] == ("R", False), "Selftest: Codex result before the reviewer")
    rejected("Codex, no request of the main session before the reviewer request",
             lambda: bound("codex", codex([good[1], good[0], good[2]])))

    answer = "agentId: B\n" + reply
    texts = [(False, "start"), (True, whole), (False, "after")]
    check(bound("claude", claude(texts, [(2, call, answer)]))[:2] == ("B", True), "Selftest: valid Claude run")
    rejected("Claude, second reviewer request without the whole input",
             lambda: bound("claude", claude(texts + [(True, "part " + INSTRUCTION)], [(2, call, answer)])))
    rejected("Claude, second reviewer request with the whole input",
             lambda: bound("claude", claude(texts + [(True, whole)], [(2, call, answer)])))
    rejected("Claude, reply and agent ID in the result of another call",
             lambda: bound("claude", claude(texts, [(2, "call_synthetic_2", answer)])))
    rejected("Claude, two different results of the call",
             lambda: bound("claude", claude(texts, [(2, call, answer), (2, call, answer + " x")])))
    rejected("Claude, result only in the reviewer request",
             lambda: bound("claude", claude(texts, [(1, call, answer)])))
    rejected("Claude, result only before the reviewer request",
             lambda: bound("claude", claude(texts, [(0, call, answer)])))
    rejected("Claude, two agent IDs", lambda: bound("claude", claude(texts, [(2, call, answer)], ("B", "C"))))
    rejected("Claude, result without the reply", lambda: bound("claude", claude(texts, [(2, call, "agentId: B")])))
    rejected("Claude, agent ID is the session ID", lambda: bound("claude", claude(
        texts, [(2, call, "agentId: S\n" + reply)], ("S",))))
    rejected("Claude, result in a request of another session",
             lambda: bound("claude", claude(texts, [(2, call, answer)], sessions=("M", "N"), named=["M", "R", "N"])))
    rejected("Claude, request with the result names no session",
             lambda: bound("claude", claude(texts, [(2, call, answer)], named=["S", "S", ""])))
    rejected("Claude, agent ID is the session of the requests",
             lambda: bound("claude", claude(texts, [(2, call, answer)], sessions=(), named=["B", "B", "B"])))
    # A reply text that the input already holds proves no way back, also when only a part of the input is repeated.
    old = task + " " + reply
    echo = [(False, "start"), (True, old + " " + INSTRUCTION), (False, "after")]
    check(bound("claude", claude(echo, [(2, call, "agentId: B\n" + old)]), old)[1] is None
          and bound("claude", claude(echo, [(2, call, answer)]), old)[1] is None,
          "Selftest: reply text inside the input, Claude")
    rows = [("M", None, "start"), ("R", "M", old + " " + INSTRUCTION), ("M", None, "call with " + old)]
    check(bound("codex", codex(rows), old)[1] is None, "Selftest: reply text inside the input, Codex")
    print("selftest: valid runs accepted, way back of a reply the input already holds counted as unclear", flush=True)

    def read(path, *_args, **_kwargs):
        raise AssertionError("Selftest: content was read before the name was rejected: " + str(path))

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder).resolve()
        template = root / sorted(TEMPLATES)[0]
        template.parent.mkdir(parents=True)
        template.write_text("EXAMPLE=\n")
        (root / "home/plain").mkdir()
        (root / "home/plain/notes.md").write_text("x\n")
        guard(template, root)
        guard(root / "home/plain/notes.md", root)
        os.link(template, root / "home/plain/second-name")
        rejected("template with a second name", lambda: guard(template, root))
        os.unlink(root / "home/plain/second-name")
        os.unlink(template)
        os.symlink(root / "home/plain/notes.md", template)
        rejected("template as a link", lambda: guard(template, root))
        os.unlink(template)
        template.mkdir()
        (template / "inhalt.txt").write_text("x\n")
        rejected("template as a folder", lambda: guard(template, root))
        rejected("file inside a folder with a template name", lambda: guard(template / "inhalt.txt", root))
        for name in ("auth.json", "secrets.env", ".env", ".env.local", "home/.local/x", "home/.ssh/config",
                     "home/plain/key.pem", "home/plain/Credentials.txt", "home/plain/.env.example"):
            rejected("name " + name, lambda name=name: guard(root / name, root))
        fx = SimpleNamespace(root=root)
        (root / "home/plain/auth.json").write_text("{}\n")
        (root / "source/module").mkdir(parents=True)
        (root / "source/module/id_rsa").write_text("x\n")
        origin = root / "origin"
        (origin / "module/aios-coding").mkdir(parents=True)
        (origin / "scripts").mkdir()
        (origin / "module/aios-coding/api-secret.txt").write_text("x\n")
        # A link inside a source tree with a harmless name, to a file the checksum must not take in.
        linked = SimpleNamespace(root=root / "linked")
        (linked.root / "source").mkdir(parents=True)
        (linked.root / "home").mkdir()
        (linked.root / "home/config.toml").write_text("x\n")
        os.symlink("../home/config.toml", linked.root / "source/install.sh")
        second = SimpleNamespace(root=root / "second")
        (second.root / "source").mkdir(parents=True)
        os.link(linked.root / "home/config.toml", second.root / "source/install.sh")
        project = SimpleNamespace(root=root / "third", project=root / "third/project")
        (project.project / "src").mkdir(parents=True)
        (project.project / "src/api-secret.txt").write_text("x\n")
        # From here on any read through these two methods is an error of its own, not a rejection.
        real = Path.read_bytes, Path.read_text
        Path.read_bytes = Path.read_text = read
        try:
            rejected("tree over a folder with such a name", lambda: tree(fx, root / "home/plain", root))
            rejected("source checksum over such a name", lambda: source_sha(fx))
            rejected("source to copy with such a name", lambda: guard_source(origin))
            rejected("source checksum over a link with a harmless name", lambda: source_sha(linked))
            rejected("source checksum over a file with a second name", lambda: source_sha(second))
            rejected("project with such a name", lambda: guard_project(project))
        finally:
            Path.read_bytes, Path.read_text = real
    print("PASS selftest: every constructed wrong case was rejected. In the six cases over whole folders no "
          "file was read through Path.read_bytes or Path.read_text before the rejection. This checks the checks "
          "of this script, not a client.", flush=True)


def loading(client, language, export=None):
    with fixture() as fx:
        log = Protocol(fx)
        try:
            install(fx, client, language)
            manifest, source = package(fx)
            print(client, language, "paket.json sha256", manifest, "source sha256", source, compared(), flush=True)
            rules_and_skills(fx, client, language)
            explicit_calls(fx, client, language)
            check(len(log.contexts) == 2 and len(set(log.contexts)) == 2,
                  "The two reviewer runs of the loading probe were not bound to two contexts")
            print(client, language, "the 2 reviewer runs of the loading probe were bound here as well:",
                  BOUND[client], flush=True)
        finally:
            if export:
                log.save(export / f"protokoll-{language}.json")


def full(client, export=None):
    # The step 4 scenario installs through this name. Bind it to one client for this run.
    step4.install = lambda fx, language: install(fx, client, language)
    with fixture() as fx:
        log = Protocol(fx, reviews=True)
        try:
            step4.scenario(fx, client, False, export / "vor-formatwahl" if export else None)
            check(len(log.contexts) == 4 and log.pending is None,
                  "The four reviews of the first step were not all bound to a context and stored")
            print(client, "the 4 review contexts of the first step were bound here as well:", BOUND[client],
                  "The stored report is the prepared reply under that ID. The four replies have the same text, so "
                  "only the context tells them apart, and the way of the reply back is recorded as unclear "
                  "where the input already holds that text.", flush=True)
            # The handover the client wrote before the format choice names the step that waits.
            lines = (fx.project / REPORT).read_text(encoding="utf-8").splitlines()
            check(lines.count(S2_WAITS) == 1 and sum(line.startswith("- S2 ") for line in lines) == 1,
                  "The handover before the format choice does not hold exactly one line for S2, waiting for DEC-01 alone")
            print(client, "handover before the format choice names the step that has not started:", S2_WAITS,
                  flush=True)
            manifest, source = package(fx)
            print(client, "de paket.json sha256", manifest, "source sha256", source, compared(), flush=True)
            config = fx.home / "profile/pfade.json"
            for name in FOREIGN[client]:
                check(not (fx.home / name).exists(), "Other client received files during the run: " + name)
            export_step(fx, client, export / "nach-abschluss" if export else None, log, frozenset(log.ids))
            check(len(log.contexts) == 10 and len(set(log.contexts)) == 10 and log.pending is None,
                  "Expected ten different review contexts in this profile, each with its stored report")
            way_back(fx, client, config, log)
        finally:
            if export:
                log.save(export / "protokoll.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--client", choices=tuple(ADAPTER), help="Needed for loading and full")
    parser.add_argument("--part", choices=("loading", "full", "selftest"), required=True)
    parser.add_argument("--export", type=Path, help="New directory below /private/tmp. Receives the record of "
                        "every client run: prompt, tool calls, tool results and Git state of the synthetic project, "
                        "long content shortened with length and checksum, no request bodies. The loading part "
                        "writes protokoll-de.json and protokoll-en.json, the full part protokoll.json and the "
                        "resume files before the format choice and after the last step. Each reviewer run "
                        "carries a review entry with context, prepared reply, number of reviewer requests, "
                        "what was seen of the reply in the main session and the input checksum")
    parser.add_argument("--source-sha", help="Expected checksum of the source copy, as printed by another run. "
                        "Checked right after copying, before anything is installed")
    args = parser.parse_args()
    if args.part == "selftest":
        selftest()
        sys.exit(0)
    if not args.client:
        parser.error("--client is required for this part")
    no_input()
    EXPECTED_SOURCE = args.source_sha
    if args.export:
        private_target(args.export).mkdir(mode=0o700, exist_ok=False)
    print("source", ROOT, flush=True)
    print(args.client, "version", version(args.client), flush=True)
    if args.part == "loading":
        for lang in ("de", "en"):
            loading(args.client, lang, args.export)
    else:
        full(args.client, args.export)
