"""Shared pre-write and staged-commit rules. The two clients only supply events."""

import evidence
import history
import plan
from paths import (CLASSES, CONFIG, PLAN, Layout, changed_code, changes, inside, local, relative, require)
from progress import completed, cycle, project_plan, status


def contract(view, step, layout=None):
    if not step.contract:
        return
    folder = (layout or view.layout).contracts
    files = {path: view.text(path) for path in view.files if inside(path, folder) and path.endswith(".md")}
    plan.validate_contracts(view.plan, step, files)


def ready(parsed, step):
    waiting = parsed.waiting(step)
    require(not waiting, f"{step.id} waits for " + ", ".join(waiting))


def step_start(repo, ident):
    current = repo.work.plan
    step = current.active
    require(step and step.id == ident, "Mark exactly the requested step in progress")
    ready(current, step)
    cycle(repo, step).check()
    if step.kind != "setup":
        require(repo.last.files.get(CONFIG) == repo.index.files.get(CONFIG) == repo.work.files.get(CONFIG),
                "Commit changed configuration before starting a step")
        previous = project_plan(repo.last)
        if previous:
            require((previous.command, previous.per_requirement) == (current.command, current.per_requirement),
                    "Commit changed test commands before starting a step")
    contract(repo.work, step)
    return step


def anchor_intact(repo, turn, view, step, layout):
    anchor = repo.view(turn.anchor)
    original = anchor.plan.steps[step.id]
    if original.kind == "behavior":
        for req in original.requirements:
            leaf = req + "/red.json"
            raw = anchor.read(anchor.layout.proof(leaf))
            require(raw and view.read(layout.proof(leaf)) == raw, "Changed anchored evidence: " + req)
    return original


def reds(repo, view, step, layout):
    require(step.requirements, "Behavior step without a requirement")
    turn = cycle(repo, step).check()
    if turn.anchor:
        original = anchor_intact(repo, turn, view, step, layout)
        require(original.kind == "behavior" and set(step.requirements) <= set(original.requirements),
                "A new requirement needs its own step after anchoring")
        source = repo.view(turn.anchor)
        code = repo.view(repo.first(turn.anchor)).fp["code"]
        rules = source.layout
    else:
        source, code, rules = view, repo.last.fp["code"], layout
    for req in step.requirements:
        record = evidence.read(source, req + "/red.json", rules)
        require(evidence.red_matches(record, req, step, turn.reopen, source.plan, rules, code),
                f"Missing or invalid red evidence for {req} in {step.id}")
        if not turn.anchor:
            for path in record["test_files"]:
                require(path in view.files and view.files[path][0].startswith("100") and
                        rules.classify(path) == "test", "Missing red test file or wrong class: " + path)


def conditions(repo, view, step, layout, suite=None):
    ready(view.plan, step)
    contract(view, step, layout)
    if step.kind == "behavior":
        reds(repo, view, step, layout)
    elif step.kind == "refactoring":
        previous = evidence.green_suite(repo.last)
        if suite is not None:
            missing = evidence.ids(previous["names"]) - evidence.ids(suite["names"])
            require(not missing, "Lost test IDs: " + ", ".join(sorted(missing)))
    else:
        require(step.kind == "setup" and not step.requirements, "Setup must have no requirements")


def implementation(repo, paths):
    """Writing depends on the work plan, but paths are interpreted as of HEAD."""
    source = repo.last if repo.head else repo.work
    language = "en" if repo.work.read(".aios/NOTES.md") is not None else "de"
    layout = Layout(source, language)
    code = False
    for name in paths:
        path = relative(name)
        target = local(repo.root, path)
        try:
            require(target.lstat().st_nlink == 1, "Ambiguous write target: " + path)
        except FileNotFoundError:
            pass
        if inside(path, "prototyp"):
            continue
        kind = layout.classify(path)
        require(kind != "evidence" and not inside(path, layout.evidence), "Evidence is script-only")
        code |= kind == "code"
    if not code:
        return
    step = repo.work.plan.active
    require(step, "Exactly one step must be in progress")
    cycle(repo, step).check()
    conditions(repo, repo.work, step, layout)


def merging(repo):
    name = repo.git("rev-parse", "--git-path", "MERGE_HEAD").decode().strip()
    return (repo.root / name).is_file()


def commit(repo):
    """Check the exact proposed tree. Never run tests from a hook."""
    before, after = repo.last, repo.index
    if before.marked:
        marker = next(line for line in before.text(PLAN).splitlines() if plan.mode(line))
        require(marker in after.text(PLAN).splitlines(), "Cannot remove or change the coding mode")
    require(after.marked, "Missing coding mode in index")
    parsed = after.plan
    previous = project_plan(before)
    if parsed.active:
        ready(parsed, parsed.active)
    merge = merging(repo)
    finished = completed(previous, parsed)
    require(merge or len(finished) <= 1, "Only one newly completed step per commit")
    for step in finished:
        contract(after, step)
    require(not any(inside(p, "prototyp") for p in after.files), "Prototype in proposed commit")
    outside = [p for p in changes(after, repo.work) if after.layout.classify(p) in CLASSES]
    require(not outside and repo.work.fp == after.fp, "Unstaged input: " + ", ".join(outside[:10]))
    code = changed_code(before, after, before.layout, after.layout)
    for step in ([parsed.active] if parsed.active else []) + finished:
        earlier = status(before, step.id)
        if earlier == "done" and step.status == "in progress":
            require(not code and not merge, "A reopen needs a separate commit without code")
        elif step.status == "in progress" or (code and not merge):
            cycle(repo, step).check()
    # Protect *all* original identifiers, also on merges and non-code commits.
    if previous and previous.active:
        original = previous.active
        step = parsed.steps.get(original.id)
        if step and step.status in ("in progress", "done"):
            turn = cycle(repo, original)
            if turn.anchor:
                anchor_intact(repo, turn, after, step, after.layout)
    suite = evidence.green_suite(after)
    if not code or merge:
        return
    step = history.assigned(previous, parsed)
    require(step, "Cannot assign code to exactly one step")
    if step.kind != "setup":
        require(after.layout.config == before.layout.config, "Commit configuration separately")
        if previous:
            require((parsed.command, parsed.per_requirement) == (previous.command, previous.per_requirement),
                    "Commit changed test commands separately")
    conditions(repo, after, step, after.layout, suite)
    for req in step.requirements:
        path = after.layout.proof(req + "/test.json")
        if path in repo.work.files:
            require(repo.work.files[path] == after.files.get(path), "Stage test result: " + req)
