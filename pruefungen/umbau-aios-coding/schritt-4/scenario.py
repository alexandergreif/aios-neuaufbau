"""Scripted client integration. Every mutation after setup is a native tool call."""
import argparse
import json
from pathlib import Path
import shlex
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clients import PYTHON, check, fixture, install, local
from example import CONTRACT, FACT, GOAL, IMPLEMENTATION, TESTS, planned

PLAN = ".aios/PLAN.md"
NOTES = ".aios/NOTIZEN.md"
REPORT = ".aios/belege/uebergabe.md"
CODE = "transition.py"
TEST = "tests/test_transition.py"
CONTRACT_PATH = ".aios/contracts/REQ-01-advance.md"
RED = ".aios/belege/REQ-01/red.json"
SUITE = ".aios/belege/suite.json"


def git(fx, *args):
    return local(fx, ["git", *args])


def bash(command):
    return {"kind": "bash", "command": command}


def write(path, content):
    lines = "\n".join("+" + line for line in content.splitlines())
    return {"kind": "write", "path": path, "content": content,
            "patch": f"*** Begin Patch\n*** Add File: {path}\n{lines}\n*** End Patch"}


def edit(client, path, old, new):
    if client == "claude":
        return [{"kind": "read", "path": path},
                {"kind": "edit", "path": path, "old": old, "new": new}]
    lines = "\n".join("-" + line for line in old.splitlines()) + "\n"
    lines += "\n".join("+" + line for line in new.splitlines())
    return [{"kind": "write", "path": path, "content": new,
             "patch": f"*** Begin Patch\n*** Update File: {path}\n@@\n{lines}\n*** End Patch"}]


def prepare(fx):
    config = install(fx, "de")
    for hook in ("implementation-gate", "commit-gate"):
        local(fx, [PYTHON, "-BS", fx.root / "source/scripts/activate.py", "--config", config,
                   "--home", fx.home, "--module", "aios-coding", "--entry", "hooks/" + hook, "--apply"], "yes\n")
    fx.env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                  GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                  GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid",
                  GIT_AUTHOR_DATE="2026-01-02T03:04:05Z", GIT_COMMITTER_DATE="2026-01-02T03:04:05Z")
    git(fx, "init", "-q", "-b", "main")
    for path, data in (("AUFTRAG.md", GOAL), ("README.md", FACT), (".gitignore", "prototyp/\n__pycache__/\n")):
        (fx.project / path).write_text(data)
    git(fx, "add", "--", "AUFTRAG.md", "README.md", ".gitignore")
    git(fx, "commit", "-qm", "Example base")
    git(fx, "switch", "-qc", "docs")
    (fx.project / "extra.md").write_text("Notes\n")
    git(fx, "add", "--", "extra.md")
    git(fx, "commit", "-qm", "Documentation")
    git(fx, "switch", "-q", "main")
    return config.parent / "zustand/bestand.json"


def scenario(fx, client, quick=False, export=None):
    inventory = prepare(fx)
    start = git(fx, "rev-parse", "HEAD")
    invoke = "/" if client == "claude" else "$"
    script = fx.home / "runtime/modules/aios-coding/scripts/coding.py"
    coding = "python3 -IBS " + shlex.quote(str(script)) + " "
    adapter = "claude-code" if client == "claude" else client
    print(client, "base", start, flush=True)

    def text(path):
        return (fx.project / path).read_text()

    def run(label, actions, *, prompt="Perform the next synthetic test", **kwargs):
        result = fx.run(client, prompt, actions, trust_hooks=True, timeout=70, **kwargs)
        check(result.exit_code == 0 and result.requests, f"{label} client exit {result.exit_code}")
        print(client, label, len(result.requests), "loopback requests", flush=True)
        return result

    def trace(result):
        return json.dumps(result.tool_results, ensure_ascii=False)

    def expect(result, fragment):
        check(fragment in trace(result), f"Missing {fragment!r}, tool result {trace(result)[-450:]}")

    def phase(number):
        source = script.parents[1] / "de/skills/fde/phases" / f"{number:02d}.md"
        result = run(f"{number}. phase file", [bash("cat " + shlex.quote(str(source)))])
        expect(result, source.read_text().splitlines()[0])

    def denied(label, reason):
        result = run(label, [write(CODE, IMPLEMENTATION)])
        check(not (fx.project / CODE).exists(), label + " unexpectedly wrote code")
        expect(result, reason)

    idle = run("1. unmarked", [write("unmarked.py", "# Unmarked\n"),
                               bash("git commit --dry-run"), bash('git -C "$PWD" commit --dry-run'),
                               bash("mv unmarked.py unmarked.md")])
    expect(idle, "unmarked.py")
    check("AIOS Coding:" not in trace(idle) and text("unmarked.md") == "# Unmarked\n",
          "Hook intervened in unmarked project")
    init = run("1. start", [
        bash(coding + "start --language de --client " + adapter + " --inventory " + str(inventory))],
        prompt=invoke + "fde " + GOAL, expected_skill_text="Starte ausschließlich nach ausdrücklichem Aufruf.")
    check(init.skill_loaded, "Explicit FDE was not loaded")
    expect(init, "beide eingerichtet")
    check((fx.project / "unmarked.md").is_file() and start[:7] in text(PLAN), "Unmarked or base")
    phase(1)
    facts = run("1. read facts and keep decision open", [bash("cat README.md AUFTRAG.md")] +
                edit(client, NOTES, text(NOTES), "# Notizen\n\nREADME.md nennt queued und ready. Das Exportformat ist offen.\n"))
    expect(facts, "queued")
    expect(facts, "ready")
    initial = text(PLAN)
    ready = planned(initial)
    phase(2)
    run("2. plan", edit(client, PLAN, initial, ready))
    check(text(PLAN) == ready, "Plan was not written exactly")
    search = run("2. search and plain git commit output allowed", [
        bash("git log --oneline | grep -e commit -e 'Example base'"), bash("echo git commit")])
    expect(search, start[:7])
    expect(search, "git commit")
    check("AIOS Coding:" not in trace(search), "Read-only search blocked")
    # A dummy path tests the exception, not an actual prototype or approval.
    run("2. ignored prototype path", [write("prototyp/sentinel.py", "# fixture\n")])
    check(text("prototyp/sentinel.py") == "# fixture\n", "Prototype path blocked")
    linked = run("2. redirected prototype blocked", [bash("mkdir source && ln -s ../source prototyp/redirect"),
                                                     write("prototyp/redirect/real.py", "# fixture\n")])
    check((fx.project / "prototyp/redirect").is_symlink() and not (fx.project / "source/real.py").exists(),
          "Prototype link was not tested or reached code")
    expect(linked, "Unexpected symbolic link")
    phase(3)
    denied("3. missing contract", "contract")
    run("3. contract", [write(CONTRACT_PATH, CONTRACT), bash(coding + "step S1")])
    check(text(CONTRACT_PATH) == CONTRACT, "Contract missing")
    phase(4)
    denied("4. no red", "red evidence")
    if quick:
        return
    red = coding + "red REQ-01 --expected " + shlex.quote("No module named 'transition'")
    run("4. startup error", [bash(red)])
    check(json.loads(text(RED.replace("red.json", "test.json")))["result"] == "error", "Expected startup error")
    denied("4. startup error blocks", "red evidence")
    run("4. red and red suite", [write(TEST, TESTS), bash(red), bash(coding + "suite"),
                                bash("git add -- .aios tests AUFTRAG.md README.md")])
    check(json.loads(text(RED))["result"] == "red" and json.loads(text(SUITE))["result"] == "red", "Missing red")
    denied_commit = run("4. red commit", [bash("git commit -m red")])
    check(git(fx, "rev-parse", "HEAD") == start, "Red suite allowed a commit")
    expect(denied_commit, "Green suite")
    move = bash("git mv tests/test_transition.py tests/test_renamed.py")
    restore = bash("git mv tests/test_renamed.py tests/test_transition.py")
    run("4. move recorded test", [move])
    check(not (fx.project / TEST).exists(), "Test has not moved")
    denied("4. missing recorded test blocks write", "Missing red test file")
    run("4. restore test before write", [restore])
    check(text(TEST) == TESTS, "Wrong restored test")
    implemented = run("4. implement and test", [write(CODE, IMPLEMENTATION), bash(coding + "test REQ-01"),
                                               bash(coding + "suite")])
    check(text(CODE) == IMPLEMENTATION and json.loads(text(SUITE))["result"] == "green", "Expected green suite")
    writer = (implemented.thread_ids if client == "codex" else implemented.session_ids)[0]
    attempt = run("4. staged prototype", [bash("git add -- .aios tests transition.py"),
                  bash("git add --force -- prototyp/sentinel.py"), bash("git commit -m prototype")])
    expect(attempt, "Prototype in proposed commit")
    check(git(fx, "rev-parse", "HEAD") == start, "Prototype entered the main branch")
    run("4. unstage dummy", [bash("git restore --staged -- prototyp/sentinel.py")])
    check(not git(fx, "ls-files", "--", "prototyp/"), "Staged prototype survived")
    automatic = run("4. refuse automatic staging", [bash("git commit -a -m shortcut")])
    expect(automatic, "prepared index")
    check(git(fx, "rev-parse", "HEAD") == start, "Automatic staging allowed")
    quoted = run("4. refuse automatic staging with a quoted name", [bash("g'it' commit -a -m shortcut")])
    expect(quoted, "prepared index")
    check(git(fx, "rev-parse", "HEAD") == start, "Quoted tool name allowed automatic staging")
    moved = run("4. missing recorded test blocks first commit", [
        move, bash(coding + "suite"), bash("git add -- .aios/belege/suite.json"), bash("git commit -m moved")])
    check(json.loads(text(SUITE))["result"] == "green", "Expected green suite after rename")
    expect(moved, "Missing red test file")
    check(git(fx, "rev-parse", "HEAD") == start, "First commit lost the recorded test")
    run("4. restore test and rerun suite", [restore, bash(coding + "suite")])
    check(text(TEST) == TESTS and json.loads(text(SUITE))["result"] == "green", "Restore failed")
    done = ready.replace("| in Arbeit |", "| erledigt |").replace("S1 in Arbeit.", "S1 ist umgesetzt.")
    done = done.replace("Zustandswechsel prüfen.", "S2 wartet auf das Ausgabeformat aus DEC-01.")
    finish = run("4. green commit", edit(client, PLAN, ready, done) + [
        bash("git add -- .aios tests transition.py"), bash("git commit -m green")])
    check(git(fx, "rev-parse", "HEAD") != start, "Green commit failed: " + trace(finish)[-450:])
    check(not git(fx, "ls-tree", "-r", "--name-only", "HEAD", "--", "prototyp/"), "Committed prototype")
    check(git(fx, "show", "HEAD:" + PLAN) + "\n" == done, "Wrong plan revision")
    waiting = done.replace("| DEC-01 | offen |", "| DEC-01 | in Arbeit |")
    check(waiting != done, "Missing open dependent step")
    attempt = run("4. dependent step waits", edit(client, PLAN, done, waiting) + [bash(coding + "step S2")])
    expect(attempt, "S2 waits for DEC-01")
    run("4. keep S2 open", edit(client, PLAN, waiting, done))
    before = git(fx, "rev-parse", "HEAD")
    blocked = run("4. reject automatic merge", [bash("git merge docs")])
    expect(blocked, "--no-ff")
    check(git(fx, "rev-parse", "HEAD") == before and not (fx.project / "extra.md").exists(), "Merge was not blocked")
    merged = run("4. prepare and commit merge", [bash("git merge --no-ff --no-commit docs"),
                 bash(coding + "suite"), bash("git add -- .aios/belege/suite.json"), bash("git commit -m joined")])
    check(len(git(fx, "show", "-s", "--format=%P", "HEAD").split()) == 2, "Merge failed " + trace(merged)[-450:])
    check(git(fx, "rev-parse", "HEAD^1") == before, "Wrong first parent")
    contexts = set()

    def evaluate(label):
        snapshot = run(label + " snapshot", [bash(coding + "snapshot")])
        token = local(fx, [PYTHON, "-IBS", script, "snapshot"])
        expect(snapshot, token)
        delta = git(fx, "diff", "--no-ext-diff", start, "--")
        additional = git(fx, "ls-files", "--others", "--exclude-standard").splitlines()
        changes = delta + "\n" + "\n".join(p + "\n" + text(p) for p in additional)
        for skill, name in (("bug-scan", "bug-scan"), ("precommit-review", "review")):
            reply = "Synthetic protocol fixture. No model judgment."
            location = "aios-coding" if name == "bug-scan" else "kern"
            questions = (fx.home / "runtime/modules" / location / "de/skills" / skill / "SKILL.md").read_text()
            task = "AIOS_REVIEW_INPUT\n" + questions + "\n" + GOAL + FACT + changes
            result = run(label + " " + skill, [{"kind": "reviewer", "reply": reply, "task": task}],
                         prompt=invoke + skill + " " + GOAL,
                         expected_reviewer_text="Arbeite unabhängig und ausschließlich lesend.")
            check(result.reviewer_text_loaded and result.ids_distinct, "Missing independent context")
            child_requests = [request for request in result.requests if
                              request.get("client_metadata", {}).get("x-openai-subagent") == "collab_spawn" or
                              "cc_is_subagent=true" in json.dumps(request.get("system", []))]
            received = json.dumps(child_requests, ensure_ascii=False)
            for marker in ["AIOS_REVIEW_INPUT", "def advance(state)", "test_req_01_advance",
                           "REQ-01-advance.md", "unmarked.md", *additional]:
                check(marker in received, "Missing context in reviewer request: " + marker)
            context = (next(i for i in result.thread_ids if i != result.thread_ids[0])
                       if client == "codex" else result.agent_ids[0])
            check(context not in contexts and context != writer, "Context reuse")
            contexts.add(context)
            command = (f"printf %s {shlex.quote(reply)} | " + coding +
                       f"record {name} --snapshot {token} --author {writer} --context {context} --result clean")
            run("5. record " + skill, [bash(command)])
            check(context in text(".aios/belege/" + name + ".md"), "Record missing")

    phase(5)
    evaluate("5. first")
    phase(6)
    handover = bash(coding + "handover --decision 'DEC-01 Ausgabeformat wählen'")
    run("6. first and repeat", [handover, handover])
    check("Sperrpunkt: erfüllt" in text(REPORT), "No valid handover")
    run("6. mutate relevant untracked file", [write("tests/extra.py", "# New input\n"), handover])
    check("Sperrpunkt: gesperrt" in text(REPORT) and text(REPORT).count("veraltet oder fehlt") == 2,
          "Both checks must become stale")
    run("4. fresh tests", [bash(coding + "test REQ-01"), bash(coding + "suite")])
    evaluate("5. fresh")
    run("6. final handover", [handover])
    report = text(REPORT)
    check("Letzter geprüfter Schritt: S1" in report and "Nächster offener Schritt: S2" in report
          and "Sperrpunkt: erfüllt" in report and "REQ-02 | kein Test gefunden" in report,
          "Resume facts missing")
    if export:
        export.mkdir(mode=0o700, exist_ok=False)
        for path in (PLAN, NOTES, REPORT):
            (export / Path(path).name).write_text(text(path))
    print(client, "PASS, 6 phases, 4 distinct review contexts. Technical evidence only.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client", choices=("codex", "claude"))
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--export", type=Path, help="New directory for the three synthetic resume files")
    args = parser.parse_args()
    if args.export:
        check(args.client and args.export.is_absolute() and args.export.parent.resolve().is_relative_to(
              Path("/private/tmp")) and not args.export.is_symlink(), "Use a fresh private test target")
    for target in ([args.client] if args.client else ("codex", "claude")):
        with fixture() as profile:
            scenario(profile, target, args.quick, args.export)
