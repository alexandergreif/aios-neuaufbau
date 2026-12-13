"""Read the AIOS Coding section of a project plan without touching the project."""

from dataclasses import dataclass
import hashlib
import re
import unicodedata


_REQ = re.compile(r"REQ-\d{2,}$")
_DEC = re.compile(r"DEC-\d{2,}$")
_STEP = re.compile(r"S\d+$")
_HASH = re.compile(r"[0-9a-f]{7,64}$")

_WORDS = {
    "de": {
        "mode": "Modus", "base": "Basis", "empty": "leer",
        "command": "Testbefehl", "per_requirement": "Testbefehl je Kennung",
        "requirements": ("Anforderungen", ("Kennung", "Anforderung", "Abnahme")),
        "decisions": ("Offene Entscheidungen", ("Kennung", "Entscheidung")),
        "decided": "entschieden",
        "steps": ("Schritte", ("Nr.", "Schritt", "Anforderungen", "Art", "Contract", "Wartet auf", "Status")),
        "kinds": {"Verhalten": "behavior", "Einrichtung": "setup", "Refactoring": "refactoring"},
        "statuses": {"offen": "open", "in Arbeit": "in progress", "erledigt": "done", "entfällt": "dropped"},
        "yes": "ja", "no": "nein",
        "contract_requirements": "Anforderungen", "contract_step": "Schritt", "interface": "Schnittstelle",
        "contract_sections": ("Sollfall", "Fehler- und Grenzfälle", "Bestand und Rückfallweg", "Tests"),
    },
    "en": {
        "mode": "Mode", "base": "Base", "empty": "empty",
        "command": "Test command", "per_requirement": "Test command per requirement",
        "requirements": ("Requirements", ("ID", "Requirement", "Acceptance")),
        "decisions": ("Open decisions", ("ID", "Decision")),
        "decided": "decided",
        "steps": ("Steps", ("No.", "Step", "Requirements", "Type", "Contract", "Waits for", "Status")),
        "kinds": {"behavior": "behavior", "setup": "setup", "refactoring": "refactoring"},
        "statuses": {"open": "open", "in progress": "in progress", "done": "done", "dropped": "dropped"},
        "yes": "yes", "no": "no",
        "contract_requirements": "Requirements", "contract_step": "Step", "interface": "Interface",
        "contract_sections": ("Expected behavior", "Error and edge cases", "Existing state and rollback", "Tests"),
    },
}


def _error(line, message):
    raise ValueError(f"line {line}: {message}")


def _cell_row(line, number):
    """Split Markdown cells, preserving the literal escaping used in the plan."""
    if not line.startswith("|") or not line.endswith("|"):
        _error(number, "invalid table row")
    cells, cell, escaped = [], [], False
    for char in line[1:-1]:
        if char == "|" and not escaped:
            cells.append("".join(cell).strip())
            cell = []
        else:
            cell.append(char)
        if char == "\\" and not escaped:
            escaped = True
        else:
            escaped = False
    cells.append("".join(cell).strip())
    if any("\t" in item for item in cells):
        _error(number, "tab inside table cell")
    return tuple(cells)


def _csv(value, pattern, number):
    if not value:
        return ()
    items = tuple(part.strip() for part in value.split(","))
    if any(not pattern.fullmatch(part) for part in items) or len(set(items)) != len(items):
        _error(number, "invalid or duplicate identifier")
    return items


def _plain(value):
    if len(value) >= 2 and value[0] == value[-1] == "`":
        return value[1:-1]
    return value


@dataclass(frozen=True)
class Step:
    id: str
    title: str
    requirements: tuple
    kind: str
    contract: bool
    depends: tuple
    status: str


@dataclass
class Plan:
    base: str
    command: str
    per_requirement: str
    requirements: dict
    decisions: dict
    resolved: set
    steps: dict
    active: object
    checksum: str
    language: str

    def waiting(self, step):
        if isinstance(step, str):
            if step not in self.steps:
                _error(1, "unknown step " + step)
            step = self.steps[step]
        return [item for item in step.depends if
                (item.startswith("DEC-") and item not in self.resolved) or
                (item.startswith("S") and self.steps[item].status != "done")]

    def for_req(self, req):
        if req not in self.requirements:
            _error(1, f"unknown requirement {req}")
        return self.per_requirement.replace("{req_ident}", req.lower().replace("-", "_"))\
            .replace("{req}", req)


def mode(text):
    """Whether either exact, standalone mode line occurs."""
    return any(line in ("Modus: aios-coding", "Mode: aios-coding")
               for line in text.splitlines())


_OPENING = re.compile(r" {0,3}(?:(`{3,})[^`]*|(~{3,}).*)")
_BREAKS = frozenset("\v\f\x1c\x1d\x1e\x85\u2028\u2029")
_BLANK = frozenset("\u115f\u1160\u2800\u3164\uffa0")


def _note_lines(notes):
    """Yield the start of each line outside fenced code and whether it may settle a decision.

    A possible HTML comment never hides a line. It only keeps the line from
    settling anything, so a second record always counts. Once something that
    looks like a fence appears inside a possible comment, both readings of the
    remaining notes are plausible. From there on every line is yielded, also
    inside what looks like fenced code, and none of them settles a decision.
    A line with an unusual line separator anywhere in it settles nothing either.
    """
    fence = ""
    comment = unclear = False
    for line in re.split(r"\r\n?|\n", notes):
        if unclear:
            yield line, False
            continue
        if fence:
            closing = re.fullmatch(r" {0,3}(`{3,}|~{3,})[ \t]*", line)
            if closing and closing[1].startswith(fence):
                fence = ""
            continue
        opening = _OPENING.fullmatch(line)
        if opening and not comment:
            fence = opening[1] or opening[2]
            continue
        unclear = bool(opening)
        # The separator is looked for in the whole line, before a comment cuts it short.
        yield (line if comment else line.partition("<!--")[0]), not comment and _BREAKS.isdisjoint(line)
        for marker in re.findall(r"<!--|-->", line):
            comment = marker == "<!--"


def _has_content(text):
    """Spaces, control and format characters, lone marks and blank fillers are no content.

    Follows the Unicode data of the running Python. A code point it does not know yet is no content.
    """
    return any(unicodedata.category(char)[0] in "LNPS" and char not in _BLANK for char in text)


def _resolved_decisions(notes, decisions, status):
    """Only one explicit, top-level record may settle a known decision."""
    seen, resolved = set(), set()
    prefix = f" [{status}]: "
    for line, clear in _note_lines(notes):
        match = re.match(r"(DEC-\d{2,})\b(.*)$", line)
        if not match or match[1] not in decisions:
            continue
        ident, tail = match.groups()
        if ident in seen:
            resolved.discard(ident)
        elif clear and tail.startswith(prefix) and _has_content(tail[len(prefix):]):
            resolved.add(ident)
        seen.add(ident)
    return resolved


def parse(text, notes, language, *, allow_empty_commands=False):
    if language not in _WORDS:
        _error(1, "language must be de or en")
    words = _WORDS[language]
    lines = text.splitlines()
    headings = [i for i, line in enumerate(lines) if line.strip() == "## Coding"]
    if not headings:
        _error(1, "Coding section missing")
    if len(headings) > 1:
        _error(headings[1] + 1, "duplicate Coding section")
    coding = headings[0]
    end = next((i for i in range(coding + 1, len(lines)) if
                lines[i].startswith("## ")), len(lines))
    fields = {}
    tables = {}
    table_lines = {}
    section = None
    table_started = False
    table_done = False
    for index in range(coding + 1, end):
        raw = lines[index]
        line = raw.strip()
        number = index + 1
        heading = next((key for key in ("requirements", "decisions", "steps")
                        if line == "### " + words[key][0]), None)
        if heading:
            if heading in tables:
                _error(number, "duplicate table")
            section = heading
            tables[heading] = []
            table_lines[heading] = number
            table_started = False
            table_done = False
            continue
        if line.startswith("### "):
            section = None
            continue
        if section:
            if not line:
                if table_started:
                    table_done = True
                continue
            if line.startswith("|"):
                if table_done:
                    _error(number, "table continues after a gap")
                cells = _cell_row(line, number)
                if not table_started:
                    if cells != words[section][1]:
                        _error(number, "unexpected table header")
                    table_started = True
                elif len(cells) == len(words[section][1]) and all(
                        re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    if tables[section]:
                        _error(number, "duplicate separator")
                    # A separator is only valid directly below the header.
                    tables[section].append((None, number))
                else:
                    if not tables[section] or tables[section][0][0] is not None:
                        _error(number, "table separator missing")
                    if len(cells) != len(words[section][1]):
                        _error(number, "wrong number of table cells")
                    tables[section].append((cells, number))
                continue
            if "|" in line:
                _error(number, "invalid table row")
            if table_started:
                table_done = True
            continue
        for key in ("mode", "base", "command", "per_requirement"):
            prefix = words[key] + ":"
            if line.startswith(prefix):
                if key in fields:
                    _error(number, "duplicate " + words[key])
                fields[key] = (line[len(prefix):].strip(), number)
                break

    for key in ("mode", "base", "command", "per_requirement"):
        if key not in fields:
            _error(coding + 1, "missing " + words[key])
    if lines[fields["mode"][1] - 1] != words["mode"] + ": aios-coding":
        _error(fields["mode"][1], "invalid mode")
    for key in ("requirements", "decisions", "steps"):
        if key not in tables or not tables[key] or tables[key][0][0] is not None:
            _error(table_lines.get(key, coding + 1), "missing table or separator")
    base, base_line = fields["base"]
    base = _plain(base)
    if base == words["empty"]:
        base = ""
    elif not _HASH.fullmatch(base):
        _error(base_line, "invalid base")
    command = _plain(fields["command"][0])
    per_requirement = _plain(fields["per_requirement"][0])
    if not allow_empty_commands and (not command or not per_requirement):
        _error(fields["command"][1] if not command else fields["per_requirement"][1],
               "test commands are required")

    requirements = {}
    for cells, number in tables["requirements"][1:]:
        ident, requirement, acceptance = cells
        if not _REQ.fullmatch(ident) or not requirement or not acceptance or ident in requirements:
            _error(number, "invalid or duplicate requirement")
        requirements[ident] = (requirement, acceptance)
    widths = {len(ident.split("-", 1)[1]) for ident in requirements}
    if len(widths) > 1:
        _error(table_lines["requirements"], "inconsistent requirement ID width")
    decisions = {}
    for cells, number in tables["decisions"][1:]:
        ident, question = cells
        if not _DEC.fullmatch(ident) or not question or ident in decisions:
            _error(number, "invalid or duplicate decision")
        decisions[ident] = question
    steps = {}
    active = None
    for cells, number in tables["steps"][1:]:
        ident, title, reqs, kind, contract, depends, status = cells
        if not _STEP.fullmatch(ident) or not title or ident in steps:
            _error(number, "invalid or duplicate step")
        reqs = _csv(reqs, _REQ, number)
        dependencies = _csv(depends, re.compile(r"(?:DEC-\d{2,}|S\d+)$"), number)
        if any(req not in requirements for req in reqs):
            _error(number, "unknown requirement")
        if kind not in words["kinds"] or status not in words["statuses"]:
            _error(number, "invalid kind or status")
        if contract not in (words["yes"], words["no"]):
            _error(number, "invalid contract value")
        step = Step(ident, title, reqs, words["kinds"][kind], contract == words["yes"],
                    dependencies, words["statuses"][status])
        steps[ident] = step
        if step.status == "in progress":
            if active is not None:
                _error(number, "more than one active step")
            active = step
    for cells, number in tables["steps"][1:]:
        for dependency in steps[cells[0]].depends:
            if dependency not in steps and dependency not in decisions:
                _error(number, "unknown dependency " + dependency)
            if dependency == cells[0]:
                _error(number, "step depends on itself")
    resolved = _resolved_decisions(notes, decisions, words["decided"])
    checksum_text = "".join("\t".join((ident, *requirements[ident])) + "\n"
                            for ident in sorted(requirements))
    checksum = "sha256:" + hashlib.sha256(checksum_text.encode("utf-8")).hexdigest()
    return Plan(base, command, per_requirement, requirements, decisions, resolved,
                steps, active, checksum, language)


def validate_contracts(parsed_plan, step, documents):
    """Raise ValueError for an incomplete required contract, otherwise return None."""
    if isinstance(step, str):
        if step not in parsed_plan.steps:
            _error(1, "unknown step " + step)
        step = parsed_plan.steps[step]
    if not step.contract:
        return None
    words = _WORDS[parsed_plan.language]
    covered = set()
    for filename, content in documents.items():
        if not filename.endswith(".md"):
            continue
        lines = content.splitlines()
        owner = None
        for number, line in enumerate(lines, 1):
            for label, kind in ((words["contract_requirements"], "requirements"),
                                (words["contract_step"], "step")):
                if line.startswith(label + ":"):
                    if owner is not None:
                        _error(number, f"{filename}: duplicate owner")
                    items = _csv(line[len(label) + 1:].strip(),
                                 _REQ if kind == "requirements" else _STEP, number)
                    if not items:
                        _error(number, f"{filename}: empty owner")
                    owner = (kind, items)
                    known = parsed_plan.requirements if kind == "requirements" else parsed_plan.steps
                    if any(item not in known for item in items):
                        _error(number, f"{filename}: unknown owner")
        if owner is None:
            _error(1, f"{filename}: missing owner")
        if not filename.rsplit("/", 1)[-1].startswith(owner[1][0] + "-"):
            _error(1, f"{filename}: filename must start with first owner ID")
        for number, line in enumerate(lines, 1):
            for ident in re.findall(r"(?<![A-Za-z0-9_])REQ-\d+(?!\d)", line):
                if ident not in parsed_plan.requirements:
                    _error(number, f"{filename}: unknown requirement {ident}")
            for ident in re.findall(r"(?<![A-Za-z0-9_])S\d+(?!\d)", line):
                if ident not in parsed_plan.steps:
                    _error(number, f"{filename}: unknown step {ident}")
        headings = [(i, line[3:].strip()) for i, line in enumerate(lines)
                    if line.startswith("## ")]
        for title in words["contract_sections"]:
            matches = [i for i, heading in headings if heading == title]
            if len(matches) != 1:
                _error(1, f"{filename}: missing or duplicate section {title}")
            start = matches[0]
            end = next((i for i, _ in headings if i > start), len(lines))
            if not any(line.strip() for line in lines[start + 1:end]):
                _error(start + 1, f"{filename}: empty section {title}")
        kind, items = owner
        if kind == "requirements":
            covered.update(items)
        elif step.id in items:
            covered.add(step.id)
    needed = set(step.requirements) if step.requirements else {step.id}
    if not needed <= covered:
        _error(1, "missing contract for " + ", ".join(sorted(needed - covered)))
    return None
