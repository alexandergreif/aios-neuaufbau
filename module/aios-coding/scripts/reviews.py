"""Record verbatim reports against a snapshot taken before, never after, review."""
import hashlib
import json
import re

from evidence import now, utc
import history
from paths import put, require

KINDS = {"bug-scan": "Bug-Scan", "review": "Review"}
LABELS = {
    "de": ("Stand", "Anforderungen", "Basis", "Konfiguration", "Ergebnis", "Kontext", "Erstellt",
           "Schreibkontext", "Verlauf", "Verlaufseinträge"),
    "en": ("State", "Requirements", "Base", "Configuration", "Result", "Context", "Created",
           "Writer", "History", "History entries"),
}
RESULT = {"de": {"clean": "ohne Befund", "findings": "Befunde"},
          "en": {"clean": "no findings", "findings": "findings"}}
CONTEXT = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,255}\Z")


def digest(values):
    return hashlib.sha256(json.dumps(values, separators=(",", ":"), sort_keys=True).encode()).hexdigest()


def trace(repo):
    """Keep provenance advisory. History is not part of the review subject."""
    versions = {}
    head, events = history.report(repo, versions=versions)
    entries = {}
    heading = ""
    for pos, event in enumerate(events):
        if event.startswith("### "):
            heading = event
        elif event.startswith("- ") and event not in ("- keine", "- none"):
            entries[pos] = digest((heading, event, versions.get(event)))
    signature = digest((head, events, entries))
    return head, events, entries, signature


def snapshot(repo):
    return stamp(repo.work) + "." + trace(repo)[-1]


def subject(view):
    lang = view.language
    config = view.layout.config
    base = view.plan.base or ("leer" if lang == "de" else "empty")
    if lang == "de" and config == "default":
        config = "standard"
    return (view.fp["total"], view.plan.checksum, base, config)


def stamp(view):
    require(not view.plan.base or view.repo.commit_id(view.plan.base), "Missing base commit")
    return digest(subject(view))


def parse(view, kind):
    raw = view.read(view.layout.proof(kind + ".md"))
    if not raw:
        return None
    try:
        text = raw.decode("utf-8")
        header, separator, body = text.partition("\n\n")
        lines = header.splitlines()
        if not separator or lines != ["# " + KINDS[kind]] or not body:
            return None
        fields, separator, report = body.partition("\n\n")
        keys = LABELS[view.language]
        entries = fields.splitlines()
        if not separator or not report.strip() or len(entries) != len(keys):
            return None
        values = []
        for label, line in zip(keys, entries):
            prefix = label + ": "
            if not line.startswith(prefix):
                return None
            values.append(line[len(prefix):])
        result, context, created, author, signature, items = values[4:]
        if (result not in RESULT[view.language].values() or not CONTEXT.fullmatch(context)
                or not CONTEXT.fullmatch(author) or author == context or not utc(created)
                or not re.fullmatch("[0-9a-f]{64}", signature)
                or any(not re.fullmatch("[0-9a-f]{64}", item) for item in items.split())):
            return None
        return {"subject": tuple(values[:4]), "result": result, "context": context,
                "created": created, "author": author, "history": signature, "entries": set(items.split())}
    except (UnicodeError, ValueError):
        return None


def current(view):
    reports = {kind: parse(view, kind) for kind in KINDS}
    if view.plan.base and not view.repo.commit_id(view.plan.base):
        return {key: None for key in KINDS}
    for key, report in reports.items():
        if report and report["subject"] != subject(view):
            reports[key] = None
    scan, review = reports.values()
    if scan and review:
        if scan["context"] == review["context"]:
            later = max(reports, key=lambda k: reports[k]["created"])
            reports[later] = None
        if scan["context"] == review["author"]:
            reports["bug-scan"] = None
        if review["context"] == scan["author"]:
            reports["review"] = None
    return reports


def record(repo, kind, token, author, context, result, text):
    view = repo.work
    signature, _, start_history = token.partition(".")
    require(signature == stamp(view) and re.fullmatch("[0-9a-f]{64}", start_history),
            "Snapshot no longer matches the review subject")
    require(CONTEXT.fullmatch(author) and CONTEXT.fullmatch(context) and author != context,
            "Distinct writer and reviewer IDs required")
    require(text.strip(), "Missing reviewer report")
    for previous in KINDS:
        other = parse(view, previous)
        if other:
            require(context not in (other["context"], other["author"]) and author != other["context"],
                    "Reviewer IDs must be fresh and independent")
    # A document may have changed between snapshot and record. In that case
    # never attribute the later history to this review.
    _, _, entries, end_history = trace(repo)
    items = " ".join(sorted(set(entries.values()))) if start_history == end_history else ""
    fields = (*subject(view), RESULT[view.language][result], context, now(), author, start_history, items)
    header = "\n".join(f"{key}: {value}" for key, value in zip(LABELS[view.language], fields))
    put(repo.root, view.layout.proof(kind + ".md"), f"# {KINDS[kind]}\n\n{header}\n\n{text}")
