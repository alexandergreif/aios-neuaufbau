"""Read a bounded YAML subset for SKILL.md and its Codex invocation policy.

Only the inspection uses these values. The package always contains the original bytes.
"""

from collections import deque
import json
import re

from module_contract import ContractError, require


_KEY = re.compile(r"""(?P<quote>["']?)(?P<key>[a-zA-Z0-9_][a-zA-Z0-9_./-]*)(?P=quote) *:""")
_STRING = re.compile(r"""'(?:[^']|'')*'|"(?:[^"\\]|\\[^\n])*" """, re.VERBOSE)
_ITEM = re.compile(r"-(?: +|$)")
_BLOCK = re.compile(r"([|>])([1-9]?[+-]?|[+-][1-9])(?: +#.*)? *$")
_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
_CONTROL = re.compile(r"[\x00-\x09\x0b-\x1f\x7f-\x9f\ud800-\udfff\u2028\u2029]")
_DEPTH = 32


class _Plain(str):
    """Keep unquoted values distinct from quoted strings and block text for Boolean switches."""


def _pair(text):
    match = _KEY.match(text)
    if match and (match.end() == len(text) or text[match.end()] == " "):
        return match
    return None


def _plain(text):
    require(text and text[0] not in """!&*{}[]#|>'"%@`""" and
            not re.match(r"[?:-](?: |$)", text) and not re.search(r":(?: |$)", text),
            "Invalid plain skill value. Quote text with special characters")
    return text


def _quoted(text, start):
    match = _STRING.match(text, start)
    require(match, "Unterminated skill string")
    literal = _fold([line.strip() for line in match[0].split("\n")])
    if literal[0] == "'":
        return literal[1:-1].replace("''", "'"), match.end()
    try:
        value = json.loads(literal.replace("\n", r"\n"))
    except ValueError as exc:
        raise ContractError("Invalid quoted skill string") from exc
    require(not _CONTROL.search(value), "Invalid character in skill string")
    return value, match.end()


class _Inline:
    """Quoted strings, bracketed lists and braced mappings on one logical line."""

    def __init__(self, text):
        self.text = text
        self.pos = 0

    def space(self):
        while self.text.startswith((" ", "\n"), self.pos):
            self.pos += 1
            if self.text.startswith("#", self.pos):
                end = self.text.find("\n", self.pos)
                self.pos = end if end >= 0 else len(self.text)

    def take(self, char):
        self.space()
        if self.text.startswith(char, self.pos):
            self.pos += 1
            return True
        return False

    def read(self, depth):
        require(depth <= _DEPTH and self.pos < len(self.text), "Missing or too deeply nested skill field")
        if self.text[self.pos] in "\"'":
            value, self.pos = _quoted(self.text, self.pos)
            return value
        if self.text[self.pos] not in "[{":
            start = self.pos
            while self.pos < len(self.text) and self.text[self.pos] not in ",[]{}\n":
                self.pos += 1
            value = self.text[start:self.pos].rstrip()
            require(" #" not in value, "Invalid comment inside inline skill field")
            return _Plain(_plain(value))
        mapping = self.text[self.pos] == "{"
        result, close = ({}, "}") if mapping else ([], "]")
        self.pos += 1
        while not self.take(close):
            if mapping:
                match = _KEY.match(self.text, self.pos)
                require(match and match["key"] not in result, "Invalid or duplicate inline skill key")
                self.pos = match.end()
                require(match["quote"] or self.text.startswith((" ", "\n"), self.pos),
                        "A plain inline key needs a space after the colon")
                self.space()
                result[match["key"]] = self.read(depth + 1)
            else:
                result.append(self.read(depth + 1))
            if self.take(close):
                break
            require(self.take(","), "Invalid inline skill collection")
        return result

    def parse(self, depth):
        value = self.read(depth)
        self.space()
        require(self.pos == len(self.text), "Unexpected text after skill value")
        return value


def _fold(lines):
    """Fold a single line break to a space, retaining paragraphs and indented lines."""
    parts = []
    previous = None
    blanks = 0
    for line in lines:
        if not line:
            blanks += 1
            continue
        if previous is not None and (previous.startswith(" ") or line.startswith(" ")):
            blanks += 1
        parts.append("\n" * blanks if previous is None or blanks else " ")
        parts.append(line)
        previous, blanks = line, 0
    return "".join(parts) + "\n" * blanks


def _indent(line):
    return len(line) - len(line.lstrip(" "))


class _Header:
    def __init__(self, header):
        require(not _CONTROL.search(header), "Invalid character in skill fields")
        self.lines = deque(header.split("\n"))

    def next_indent(self):
        while self.lines and (not self.lines[0].strip() or self.lines[0].lstrip().startswith("#")):
            self.lines.popleft()
        return _indent(self.lines[0]) if self.lines else -1

    def block_text(self, marker, parent):
        match = _BLOCK.fullmatch(marker)
        require(match, "Invalid skill block indicator")
        flags = match[2]
        width = next((parent + int(c) for c in flags if c.isdigit()), None)
        lines = []
        while self.lines:
            line = self.lines[0]
            if line.strip():
                indent = _indent(line)
                if indent <= parent or width and indent < width:
                    break
                width = width or indent
            self.lines.popleft()
            lines.append(line[width:] if width else "")
        value = ("\n".join(lines) if match[1] == "|" else _fold(lines)) + "\n"
        if "+" in flags:
            return value
        return value.rstrip("\n") + ("" if "-" in flags else "\n")

    def inline_text(self, text, indent):
        lines = [text]
        closer = {"[": "]", "{": "}"}.get(text[0])
        while self.lines:
            line = self.lines[0]
            if line.strip() and _indent(line) <= indent:
                # The closing bracket may be aligned with the key.
                if closer and _indent(line) == indent and line.lstrip().startswith(closer):
                    lines.append(self.lines.popleft().strip())
                break
            lines.append(self.lines.popleft().strip())
        return "\n".join(lines)

    def value(self, text, indent, depth, *, field=None):
        if not text or text.startswith("#"):
            child = self.next_indent()
            # A sequence under a mapping key may start at the key's own column.
            require(child > indent or child == indent and field and _ITEM.match(self.lines[0][child:]),
                    "Missing skill field value")
            text = self.lines[0][child:]
            if _pair(text) or _ITEM.match(text):
                return self.collection(child, depth + 1)
            self.lines.popleft()
        if field in ("name", "disable-model-invocation") and depth == 0:
            require(text[0] not in "|>[{", "Invalid skill name or invocation flag")
        if text[0] in "|>":
            return self.block_text(text, indent)
        if text[0] in "\"'[{":
            return _Inline(self.inline_text(text, indent)).parse(depth)
        lines = []
        while True:
            value, comment, _ = text.partition(" #")
            lines.append(_plain(value.rstrip()))
            if comment:
                break
            while self.lines and not self.lines[0].strip():
                self.lines.popleft()
                lines.append("")
            if not self.lines:
                break
            line = self.lines[0]
            if _indent(line) <= indent or line.lstrip().startswith("#"):
                break
            text = self.lines.popleft().strip()
        value = _fold(lines).rstrip("\n")
        if depth == 0 and field in ("name", "description"):
            require(value.lower() not in ("null", "~", "true", "false") and not _NUMBER.fullmatch(value),
                    "Quote non-text skill names or descriptions")
        return _Plain(value)

    def collection(self, indent, depth):
        require(depth <= _DEPTH, "Skill fields nested too deeply")
        sequence = bool(_ITEM.match(self.lines[0][indent:]))
        result = [] if sequence else {}
        while self.next_indent() == indent:
            line = self.lines[0][indent:]
            item = _ITEM.match(line)
            if bool(item) != sequence:
                break
            self.lines.popleft()
            if sequence:
                text = line[item.end():]
                if _pair(text) or _ITEM.match(text):
                    # Compact list items such as "- name: example" start a nested collection.
                    self.lines.appendleft(" " * (indent + item.end()) + text)
                    text = ""
                result.append(self.value(text, indent, depth))
            else:
                match = _pair(line)
                require(match and match["key"] not in result, "Invalid or duplicate skill field")
                key = match["key"]
                result[key] = self.value(line[match.end():].lstrip(" "), indent, depth, field=key)
        return result

    def parse(self):
        require(self.next_indent() == 0, "Missing or indented skill fields")
        fields = self.collection(0, 0)
        require(isinstance(fields, dict) and not self.lines, "Invalid skill field indentation")
        return fields


def _decode(data):
    try:
        return data.decode("utf-8")
    except UnicodeError as exc:
        raise ContractError("Invalid UTF-8 in skill source") from exc


def _switch(value):
    require(isinstance(value, _Plain) and value in ("true", "false"), "Missing or invalid invocation flag")
    return value == "true"


def implicit_invocation(data):
    """Only policy.allow_implicit_invocation can authorize the Codex setting."""
    header = _Header(_decode(data).replace("\r\n", "\n"))
    if header.next_indent() == 0 and header.lines[0].rstrip() == "---":
        header.lines.popleft()
    policy = header.parse().get("policy")
    require(isinstance(policy, dict), "Missing or invalid invocation policy")
    return _switch(policy.get("allow_implicit_invocation"))


def parse(data):
    raw = _decode(data)
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|\Z)", raw, re.DOTALL)
    require(match, "Missing skill front matter")
    header = match[1].replace("\r\n", "\n")
    fields = _Header(header).parse()
    name, description = fields.get("name"), fields.get("description")
    require(isinstance(name, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
            and isinstance(description, str) and description.strip(), "Skill name and description are required")
    if "disable-model-invocation" in fields:
        _switch(fields["disable-model-invocation"])
    return fields, raw[match.end():]
