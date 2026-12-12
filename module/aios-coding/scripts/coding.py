"""AIOS Coding. An explicit command is the only way to start a coding project."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan
import startup
from paths import (CLASSES, MODULE, NOTES, PLAN, changes, put, require)
from repository import Repository


def start(repo, language, inventory=None, client=None):
    existing = [key for key, path in NOTES.items() if repo.work.read(path) is not None]
    require(not existing or existing == [language], "Check project language and notes")
    source = repo.work.text(PLAN)
    if repo.mode():
        require(plan.mode(source), "Restore the marked plan first")
        current = plan.parse(source, repo.work.text(NOTES[repo.work.language]),
                             language, allow_empty_commands=True)
        base = current.base
    else:
        require("## Coding" not in source.splitlines(), "Resolve the existing Coding section first")
        for a, b in ((repo.last, repo.index), (repo.index, repo.work)):
            dirty = [path for path in changes(a, b)
                     if (path in a.files and a.layout.classify(path) in CLASSES)
                     or (path in b.files and b.layout.classify(path) in CLASSES)]
            require(not dirty, "Uncommitted project files: " + ", ".join(dirty[:10]))
        base = repo.git("rev-parse", "--short=7", "HEAD").decode().strip() if repo.head else ""
        folder, key, empty, notes, header = {
            "de": ("vorlagen", "Basis", "leer", "# Notizen\n", "# Plan\n\n## Ziel\n\n## Aktueller Stand\n\n## Nächster Schritt\n\n## Grenzen\n"),
            "en": ("templates", "Base", "empty", "# Notes\n", "# Plan\n\n## Goal\n\n## Current state\n\n## Next step\n\n## Limits\n"),
        }[language]
        template = (MODULE / language / folder / "coding.md").read_text(encoding="utf-8")
        template = template.replace(key + ":\n", key + ": " + (base or empty) + "\n", 1)
        if not existing:
            put(repo.root, NOTES[language], notes, new=True)
        before = source if source else header
        result = before + ("\n" if before.endswith("\n") else "\n\n") + template
        plan.parse(result, repo.work.text(NOTES[language]), language, allow_empty_commands=True)
        require(repo.work.text(PLAN) == source, "Plan changed during start")
        put(repo.root, PLAN, result)
    print(("Basis: " if language == "de" else "Base: ") + (base or ("leer" if language == "de" else "empty")))
    startup.message(inventory, client, language)


def execute(args):
    repo = Repository()
    if args.action == "start":
        return start(repo, args.language, args.inventory, args.client)
    if args.action == "fingerprint":
        print(json.dumps({"fingerprint": repo.work.fp, "warnings": repo.warnings}))
        return
    require(repo.mode(), "AIOS Coding mode required")
    if args.action in ("step", "check", "commit"):
        import gates
        if args.action == "step":
            gates.step_start(repo, args.step)
        elif args.action == "check":
            gates.implementation(repo, args.paths)
        else:
            gates.commit(repo)
    elif args.action in ("red", "test", "suite"):
        from evidence import run
        return run(repo, args.action, getattr(args, "req", None), getattr(args, "expected", None))
    else:
        import reviews
        if args.action == "snapshot":
            print(reviews.snapshot(repo))
        elif args.action == "record":
            reviews.record(repo, args.kind, args.snapshot, args.author, args.context,
                           args.result, sys.stdin.buffer.read().decode("utf-8"))
        else:
            import handover
            return handover.write(repo, args.decision)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    start_parser = sub.add_parser("start")
    start_parser.add_argument("--language", choices=tuple(NOTES), required=True)
    start_parser.add_argument("--client", choices=("codex", "claude-code"))
    start_parser.add_argument("--inventory", type=Path)
    for name in ("fingerprint", "suite", "commit", "snapshot"):
        sub.add_parser(name)
    sub.add_parser("step").add_argument("step")
    sub.add_parser("check").add_argument("paths", nargs="+")
    for kind in ("red", "test"):
        target = sub.add_parser(kind)
        target.add_argument("req")
        if kind == "red":
            target.add_argument("--expected", required=True)
    record = sub.add_parser("record")
    record.add_argument("kind", choices=("bug-scan", "review"))
    for name in ("snapshot", "author", "context"):
        record.add_argument("--" + name, required=True)
    record.add_argument("--result", choices=("clean", "findings"), required=True)
    sub.add_parser("handover").add_argument("--decision", default="")
    try:
        return execute(parser.parse_args())
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print("AIOS Coding: " + str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
