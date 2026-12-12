"""Bind observed test results to plan commands, actual names and the measured tree."""
from datetime import datetime, timezone
import json
import re

from paths import CLASSES, changes, combined, put, relative, require, unique
from progress import cycle
from repository import Repository
import runners

IDENT = re.compile(r"(?:REQ-|req_)([0-9]{2,})(?![0-9])")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def ids(names):
    return {"REQ-" + digits for name in names for digits in IDENT.findall(name)}


def matches(name, req):
    return req in ids([name])


def utc(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{6})?Z", value):
        return False
    try:
        datetime.fromisoformat(value[:-1])
        return True
    except ValueError:
        return False


def read(view, leaf, layout=None):
    raw = view.read((layout or view.layout).proof(leaf))
    if not raw:
        return None
    try:
        data = json.loads(raw, object_pairs_hook=unique)
    except (ValueError, UnicodeError):
        return None
    return data if isinstance(data, dict) else None


def shape(data, kind, req=None):
    """Treat incomplete, wrongly typed and contradictory records as missing."""
    if not isinstance(data, dict) or type(data.get("schema")) is not int or data["schema"] != 1:
        return False
    if data.get("kind") != kind or data.get("requirement") != req:
        return False
    if not all(type(data.get(k)) is int for k in ("tests_run", "exit_code")):
        return False
    if not all(isinstance(data.get(k), list) and all(isinstance(n, str) for n in data[k])
               for k in ("names", "tests_failed", "output_tail")):
        return False
    if (len(data["names"]) != data["tests_run"] or len(data["output_tail"]) > 40 or
            not all(isinstance(data.get(k), str) and data[k] for k in ("config", "created", "command"))):
        return False
    if (not utc(data["created"]) or any(not name.strip() for name in data["names"])
            or not set(data["tests_failed"]) <= set(data["names"])):
        return False
    fp = data.get("fingerprint")
    if not isinstance(fp, dict) or not all(isinstance(fp.get(k), str) and
                                            re.fullmatch("sha256:[0-9a-f]{64}", fp[k])
                                            for k in (*CLASSES, "total")):
        return False
    if fp["total"] != combined(fp):
        return False
    if req and (type(data.get("tests_matched")) is not int or
                data["tests_matched"] != sum(matches(name, req) for name in data["names"])):
        return False
    if data.get("result") == "error":
        return kind != "red"
    if data.get("error") or data["exit_code"] < 0:
        return False
    if not data["tests_run"] or (req and (not data["tests_matched"] or
                                         not all(matches(n, req) for n in data["tests_failed"]))):
        return False
    if data.get("result") == "green":
        return kind != "red" and data["exit_code"] == 0 and not data["tests_failed"]
    if data.get("result") != "red" or not data["exit_code"] or not data["tests_failed"]:
        return False
    if kind == "red":
        expected = data.get("expected")
        errors = data.get("messages")
        files = data.get("test_files")
        try:
            if not isinstance(files, dict) or not files or not all(relative(path) for path in files):
                return False
        except ValueError:
            return False
        return (isinstance(expected, str) and bool(expected.strip()) and isinstance(errors, list)
                and len(errors) == len(data["tests_failed"])
                and all(isinstance(e, str) and expected in e for e in errors)
                and isinstance(data.get("step"), str) and re.fullmatch(r"S\d+", data["step"])
                and isinstance(data.get("reopen_commit"), str)
                and (not data["reopen_commit"] or re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", data["reopen_commit"]))
                and all(isinstance(v, str) and re.fullmatch(r"[a-f0-9]{40}(?:[a-f0-9]{24})?", v)
                        for v in files.values()))
    return True


def current(view, data, req=None):
    kind = "test" if req else "suite"
    return (shape(data, kind, req) and data["fingerprint"] == view.fp
            and data["command"] == (view.plan.for_req(req) if req else view.plan.command)
            and data["config"] == view.layout.config)


def green_suite(view):
    data = read(view, "suite.json")
    require(current(view, data) and data["result"] == "green",
            "Green suite required for this state, command and configuration")
    return data


def red_matches(data, req, step, reopen, parsed, layout, code):
    return (shape(data, "red", req) and data.get("step") == step.id
            and data.get("reopen_commit") == reopen and data["config"] == layout.config
            and data["command"] == parsed.for_req(req) and data["fingerprint"]["code"] == code)


def result_of(out, req, expected, matched):
    failed = out["tests_failed"]
    if out["error"] or not out["tests_run"] or (out["exit_code"] == 0) != (not failed):
        return "error"
    if req and (not matched or any(not matches(name, req) for name in failed)):
        return "error"
    if expected is not None and (not expected.strip() or len(out["messages"]) != len(failed)
                                 or any(expected not in message for message in out["messages"])):
        return "error"
    return "red" if failed else "green"


def test_files(view, req, out):
    paths = {path for name, files in out["files"].items() if matches(name, req) for path in files}
    tests = {p: oid for p, (_, oid) in view.files.items() if view.layout.classify(p) == "test"}
    require(tests and paths <= tests.keys(), "Match the test files to the Test path class")
    # Some JUnit dialects omit the file field. Retain the entire test set in that
    # case so later changes cannot slip through as an unchanged test.
    if not paths or any(matches(name, req) for name in out["unmapped"]):
        return tests
    return {path: tests[path] for path in sorted(paths)}


def run(repo, kind, req, expected):
    view = repo.work
    parsed = view.plan
    command = parsed.for_req(req) if req else parsed.command
    original_plan = view.text(".aios/PLAN.md")
    before = view.fp
    layout = view.layout
    target = layout.proof((req + "/test.json") if req else "suite.json")
    issue = ""
    if kind == "red":
        try:
            from gates import step_start
            step = parsed.active
            require(step and step.kind == "behavior" and req in step.requirements, "No active behavior step for ID")
            step_start(repo, step.id)
            turn = cycle(repo, step).check()
            require(not turn.anchor, "Anchored red evidence is immutable")
            require(before["code"] == repo.last.fp["code"], "Run red before changing code")
            require(expected.strip(), "Expected failure message required")
        except ValueError as exc:
            issue = str(exc)
    if issue:
        out = {"exit_code": 1, "names": [], "tests_run": 0, "tests_failed": [], "files": {},
               "messages": [], "output_tail": [], "error": issue}
    else:
        out = runners.run(repo.root, command)
    after = Repository(repo.root)
    changed = [p for p in changes(view, after.work)
               if layout.classify(p) in CLASSES or after.work.layout.classify(p) in CLASSES]
    if (changed or before != after.work.fp or repo.head != after.head
            or layout.config != after.work.layout.config or after.work.text(".aios/PLAN.md") != original_plan):
        out["error"] = "Changed during test: " + (", ".join(changed[:10]) or "plan, config or HEAD")
    matched = sum(matches(name, req) for name in out["names"]) if req else 0
    result = result_of(out, req, expected, matched)
    record = {key: out[key] for key in ("exit_code", "tests_run", "tests_failed", "output_tail", "names")}
    record.update(schema=1, kind="test" if req else "suite", config=layout.config, command=command,
                  result=result, fingerprint=before, created=now())
    if req:
        record.update(requirement=req, tests_matched=matched)
    red = None
    if kind == "red" and result == "red":
        try:
            files = test_files(view, req, out)
            red = dict(record, kind="red", step=step.id, reopen_commit=turn.reopen,
                       test_files=files, expected=expected, messages=out["messages"])
        except ValueError as error:
            out["error"] = str(error)
            record["result"] = result = "error"
    if out["error"]:
        record["error"] = out["error"]
    put(repo.root, target, encode(record))
    if red:
        put(repo.root, layout.proof(req + "/red.json"), encode(red))
    print(result, record["tests_run"], out["error"])
    return 0 if (result == "green" and kind != "red") or red else 1


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
