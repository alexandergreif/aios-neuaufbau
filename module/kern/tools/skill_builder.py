"""Emit one authoring source to stdout. Never edit profiles or generated client files."""
import argparse
import json
import re
import sys


def render(kind, name, description, body):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid source name")
    if not description.strip() or len(description) > 300 or not description.isprintable():
        raise ValueError("Expected one description line, up to 300 characters")
    if not body.strip() or body.lstrip().startswith("---") or "\0" in body:
        raise ValueError("Expected a Markdown body without front matter")
    head = ["---", "name: " + name, "description: " + json.dumps(description, ensure_ascii=False)]
    if kind == "agent":
        head.append("model_class: inherit")
    text = "\n".join(head + ["---", "", body.strip(), ""])
    if len(text) > 6000:
        raise ValueError("Source exceeds 6000 characters")
    return text


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("skill", "agent"))
    parser.add_argument("name")
    parser.add_argument("description")
    args = parser.parse_args()
    try:
        sys.stdout.buffer.write(render(args.kind, args.name, args.description,
                                       sys.stdin.buffer.read().decode("utf-8")).encode("utf-8"))
    except ValueError as exc:
        parser.error(str(exc))
