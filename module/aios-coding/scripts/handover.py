"""Produce a derived handover even if the workflow cannot be signed off."""
import ast

import evidence
from paths import PLAN, put
from progress import completion_rank, cycle
import reviews


def unittest_classes(tree):
    """Conservative static hints. Only an executed suite establishes coverage."""
    modules, bases = set(), set()
    names = {"TestCase", "IsolatedAsyncioTestCase"}
    for node in tree.body:
        if isinstance(node, ast.Import):
            modules.update(item.asname or item.name for item in node.names if item.name == "unittest")
        if isinstance(node, ast.ImportFrom) and node.module == "unittest" and not node.level:
            bases.update(item.asname or item.name for item in node.names if item.name in names)
        if isinstance(node, ast.ClassDef) and any(
                (isinstance(base, ast.Name) and base.id in bases) or
                (isinstance(base, ast.Attribute) and isinstance(base.value, ast.Name)
                 and base.value.id in modules and base.attr in names) for base in node.bases):
            bases.add(node.name)
            yield node


def observed_ids(view, suite, records):
    result = set()
    for data in [suite, *records.values()]:
        if (data and isinstance(data.get("fingerprint"), dict) and
                data["fingerprint"].get("test") == view.fp["test"] and
                data.get("config") == view.layout.config and isinstance(data.get("names"), list)
                and all(isinstance(n, str) for n in data["names"])):
            result.update(evidence.ids(data["names"]))
    # Before the first run, static unittest methods can already be visible.
    # Do not execute test code to populate the report. Dynamic names require
    # a real run whose test tree still matches.
    for path, (mode, _) in view.files.items():
        if not (mode.startswith("100") and path.endswith(".py") and
                path.rsplit("/", 1)[-1].startswith("test") and view.layout.classify(path) == "test"):
            continue
        try:
            tree = ast.parse(view.read(path))
        except (SyntaxError, UnicodeError, ValueError):
            continue
        for cls in unittest_classes(tree):
            result.update(evidence.ids(method.name for method in cls.body
                                       if isinstance(method, (ast.FunctionDef, ast.AsyncFunctionDef))
                                       and method.name.startswith("test")))
    return result


def red_note(repo, req, step, de):
    if not step:
        return ""
    turn = cycle(repo, step, finishing=True)
    label = step.id + " · "
    if turn.problem.startswith("Uncommitted"):
        return label + ("Wiederöffnung noch nicht committet, kein passender Rot-Beleg" if de else
                        "Reopening not committed, no matching red evidence")
    view = repo.work
    data = evidence.read(view, req + "/red.json")
    if (turn.problem or not evidence.shape(data, "red", req) or data.get("step") != step.id
            or data.get("reopen_commit") != turn.reopen):
        return label + ("kein passender Rot-Beleg" if de else "no matching red evidence")
    changed = [p for p, oid in data["test_files"].items() if view.files.get(p, (None, None))[1] != oid]
    label += "vorhanden" if de else "present"
    if changed:
        label += (" · Testdateien geändert " if de else " · test files changed ") + ", ".join(changed)
    else:
        label += " · Testdateien unverändert" if de else " · test files unchanged"
    return label


KINDS = {"behavior": "Verhalten", "setup": "Einrichtung", "refactoring": "Refactoring"}


def step_line(step, state, de):
    kind = KINDS[step.kind] if de else step.kind
    contract = (("ja" if de else "yes") if step.contract else ("nein" if de else "no"))
    return f"- {step.id} · {kind} · Contract {contract} · {state}"


def waits_for(waiting, de):
    return ("wartet auf " if de else "waiting for ") + ", ".join(waiting)


def waiting_steps(view, de):
    """The steps of the working copy that wait, the same ones matrix() names. Reads no older version."""
    parsed = view.plan
    lines = [step_line(step, waits_for(parsed.waiting(step), de), de) for step in parsed.steps.values()
             if step.status != "dropped" and parsed.waiting(step)]
    return lines and ["", "## Schritte" if de else "## Steps", ""] + lines


def matrix(repo, reports, de):
    view = repo.work
    parsed = view.plan
    suite = evidence.read(view, "suite.json")
    matched = evidence.current(view, suite)
    green = matched and suite["result"] == "green"
    records = {req: evidence.read(view, req + "/test.json") for req in parsed.requirements}
    names = observed_ids(view, suite, records)
    lines = ["## Anforderungen" if de else "## Requirements", "",
             "| Kennung | Stand | Rot-Beleg |" if de else "| ID | State | Red evidence |",
             "| --- | --- | --- |"]
    implemented = set()
    behaviors = {req: s for s in parsed.steps.values() if s.kind == "behavior" for req in s.requirements}
    for req, result in records.items():
        if req not in names:
            status = "kein Test gefunden" if de else "no test found"
        elif not evidence.current(view, result, req):
            status = "veraltet" if de else "stale"
        elif result["result"] == "green":
            status = "grün" if de else "green"
            implemented.add(req)
        else:
            status = "rot" if de else "red"
        if result and result.get("result") == "error":
            status += " (error)"
        red = red_note(repo, req, behaviors.get(req), de).replace("|", r"\|")
        lines.append(f"| {req} | {status} | {red} |")
    lines.extend(["", "## Schritte" if de else "## Steps", ""])
    ranks = completion_rank(repo, parsed)
    verified = []
    pending = []
    for pos, step in enumerate(parsed.steps.values()):
        done = step.status == "done"
        waiting = parsed.waiting(step)
        if step.status in ("open", "in progress"):
            pending.append((bool(waiting), step.status != "in progress", pos, step.id))
        if step.status == "dropped" or step.status == "open" and not waiting:
            continue
        built = set(step.requirements) <= implemented if step.requirements else green
        if waiting:
            state = waits_for(waiting, de)
        elif built and done and all(reports.values()):
            state = "geprüft" if de else "verified"
            verified.append((ranks[step.id], -pos, step.id))
        elif built:
            state = "umgesetzt" if de else "implemented"
        else:
            state = "nicht umgesetzt" if de else "not implemented"
        lines.append(step_line(step, state, de))
    none = "keiner" if de else "none"
    last = min(verified)[2] if verified else none
    if verified and ranks[last] == 0:
        last += " (vorläufig)" if de else " (provisional)"
    next_step = min(pending)[3] if pending else none
    summary = [("Letzter geprüfter Schritt: " if de else "Last verified step: ") + last,
               ("Nächster offener Schritt: " if de else "Next open step: ") + next_step]
    if suite:
        match = ("aktuell" if de else "current") if matched else ("veraltet" if de else "stale")
        count = suite.get("tests_run", "?")
        unit = "Test" if count == 1 else "Tests"
        summary.append(f"Suite: {suite.get('result', '?')} · {count} {unit} · {match}")
    else:
        summary.append("Suite: fehlt" if de else "Suite: missing")
    return summary, lines


def write(repo, decision):
    view = repo.work
    de = view.language == "de"
    destination = view.layout.proof("uebergabe.md" if de else "handover.md")
    try:
        reports = reviews.current(view)
        header, events, entries, signature = reviews.trace(repo)
        summary, lines = matrix(repo, reports, de)
        ok = all(reports.values())
        for kind, report in reports.items():
            label = "Bug-Scan" if kind == "bug-scan" else "Code-Review"
            status = report["result"] if report else ("veraltet oder fehlt" if de else "stale or missing")
            summary.append(f"{label}: {status}")
            if report and signature != report["history"]:
                summary.append(label + (". Verlauf nach der Prüfung geändert. Markierte Einträge sind neu "
                                        "oder ihre Prüfung ist nicht zuordenbar." if de else
                                        ". History changed after review. Marked entries are new or unverified."))
                for pos, key in entries.items():
                    if key not in report["entries"]:
                        events[pos] += (" [nach " if de else " [after ") + label + (" oder offen]" if de else " or unknown]")
        body = header + summary + repo.warnings + [""] + lines + [""] + events
    except (ValueError, KeyError, OSError) as exc:
        body = [str(exc)]
        ok = False
        try:
            # An older version that cannot be read must not hide what waits in the working copy.
            body += waiting_steps(view, de)
        except (ValueError, KeyError, OSError):
            pass
    content = view.read(PLAN) or b""
    if len(content.decode("utf-8", "replace")) > 12000:
        body.insert(0, "Warnung: PLAN.md hat mehr als 12.000 Zeichen." if de else
                   "Warning: PLAN.md exceeds 12,000 characters.")
    state = ("erfüllt" if de else "passed") if ok else ("gesperrt" if de else "blocked")
    title = "# Übergabe" if de else "# Handover"
    gate = ("Sperrpunkt: " if de else "Gate: ") + state
    section = "## Noch nötige Entscheidung" if de else "## Remaining decision"
    text = [title, "", gate, "", *body, "", section, "", decision.strip() or ("Nicht angegeben" if de else "Unspecified")]
    put(repo.root, destination, "\n".join(text) + "\n")
    print(gate, destination)
    return 0 if ok else 1
