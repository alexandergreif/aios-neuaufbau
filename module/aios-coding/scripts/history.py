"""Read-only, chronological evidence for the AIOS Coding handover."""

import re

import plan
from paths import CONFIG, NOTES, PLAN, changed_code
from repository import INDEX, WORK


def _words(language):
    return ({
        "de": ("Verlauf und Änderungen", "keine", "uncommittet: Index", "uncommittet: Arbeitsbaum",
               "Basisobjekt fehlt", "Basis ist kein Vorfahr von HEAD", "Linie weicht am Merge vom ersten Elternteil ab"),
        "en": ("History and changes", "none", "uncommitted: index", "uncommitted: working tree",
               "Base object is missing", "Base is not an ancestor of HEAD", "Route departs from the first parent at merge"),
    })[language]


def _line(text, label):
    match = re.search(r"^" + re.escape(label) + r":[ \t]*(.*)$", text, re.M)
    return match.group(1).strip() if match else None


def _plan(view):
    if not view.marked:
        return None
    try:
        return view.plan
    except ValueError:
        return None


def _step_fields(before, after):
    old = before.steps if before else {}
    new = after.steps if after else {}
    for ident in sorted(old.keys() | new.keys()):
        yield ident, old.get(ident), new.get(ident)


def assigned(before_plan, after_plan):
    """The sole step of a non-merge code commit, or None if ambiguous."""
    if after_plan is None:
        return None
    completed = [new for _, old, new in _step_fields(before_plan, after_plan)
                 if new and new.status == "done" and (not old or old.status != "done")]
    started = [new for _, old, new in _step_fields(before_plan, after_plan)
               if new and new.status == "in progress" and (not old or old.status != "in progress")]
    if len(completed) > 1 or (completed and started):
        return None
    if completed:
        return completed[0]
    active = [step for step in after_plan.steps.values() if step.status == "in progress"]
    return active[0] if len(active) == 1 else None


def route(repo, base_oid):
    """Return the chronological route after base, choosing a parent reaching it."""
    if base_oid and (not repo.head or not repo.ancestor(base_oid, repo.head)):
        return []
    backward = []
    current = repo.head
    while current and current != base_oid:
        backward.append(current)
        parents = repo.parents(current)
        current = parents[0] if len(parents) == 1 else next(
            (oid for oid in parents if not base_oid or repo.ancestor(base_oid, oid)), "")
        if base_oid and not current and backward[-1] != base_oid:
            return []
    return list(reversed(backward))


def _diff_names(repo, left, right):
    """Git's rename detection, then the snapshot delta for untracked paths."""
    old_files, new_files = repo.view(left).files, repo.view(right).files
    if right == INDEX:
        args = ("diff", "--cached", "--name-status", "-z", "-M", "--no-ext-diff")
    elif right == WORK:
        args = (("diff", "--name-status", "-z", "-M", "--no-ext-diff") if left == INDEX else
                ("diff", "--name-status", "-z", "-M", "--no-ext-diff", left))
    elif not left:
        args = ("diff-tree", "--no-commit-id", "--root", "--name-status", "-z", "-r", "-M", right)
    else:
        args = ("diff", "--name-status", "-z", "-M", "--no-ext-diff", left or "--root", right)
    data = repo.git(args[0], "--no-textconv", *args[1:])
    fields = data.split(b"\0")
    result = []
    i = 0
    while i < len(fields) and fields[i]:
        status = fields[i].decode("ascii")
        if status[0] in "RC":
            old, new = fields[i + 1:i + 3]
            result.append((status[0], old.decode("utf-8", "surrogateescape"),
                           new.decode("utf-8", "surrogateescape")))
            i += 3
        else:
            name = fields[i + 1].decode("utf-8", "surrogateescape")
            result.append((status[0], name, name))
            i += 2
    covered = {p for _, a, b in result for p in (a, b)}
    for path in sorted(old_files.keys() | new_files.keys()):
        if path not in covered and old_files.get(path) != new_files.get(path):
            result.append(("A" if path not in old_files else "D" if path not in new_files else "M", path, path))
    return result


def _display_change(kind, old, new):
    if kind == "R":
        return old + " → " + new
    return ("- " if kind == "D" else "+ " if kind == "A" else "~ ") + new


def _numstat(repo, left, right):
    args = (("diff-tree", "--no-commit-id", "--root", "--numstat", "-z", "-r", "-M", right)
            if not left else ("diff", "--numstat", "-z", "-M", left, right))
    parts = repo.git(args[0], "--no-textconv", "--no-ext-diff", *args[1:]).split(b"\0")
    result = {}
    i = 0
    while i < len(parts) and parts[i]:
        fields = parts[i].split(b"\t", 2)
        if len(fields) != 3:
            break
        added, removed, path = fields
        if not path:
            old, new = parts[i + 1:i + 3]
            name = old.decode("utf-8", "surrogateescape") + " → " + new.decode("utf-8", "surrogateescape")
            i += 3
        else:
            name = path.decode("utf-8", "surrogateescape")
            i += 1
        result[name] = (added.decode(), removed.decode())
    return result


def _notes_decisions(text):
    return [line.strip() for line in text.splitlines()
            if re.match(r"^\s*(?:[-*]\s*)?DEC-\d{2,}\b", line)]


def _approvals(text, language):
    prefix = "Freigabe" if language == "de" else "Approval"
    return [line.strip() for line in text.splitlines()
            if re.match(r"^\s*(?:[-*]\s*)?" + prefix + r"\b", line)]


def _base_line(repo, language, base_oid, route_oids):
    label = "Basis" if language == "de" else "Base"
    earlier = (repo.git("log", "--first-parent", "--format=%H", base_oid, "--", PLAN)
               .decode().splitlines() if base_oid else [])
    refs = list(reversed(earlier)) + route_oids
    first = ("", None)
    prior = None
    transitions = []
    for oid in refs:
        raw = (repo.control(oid, PLAN) or b"").decode("utf-8", "replace")
        value = _line(raw, label) if plan.mode(raw) else None
        if value is not None:
            if first[1] is None:
                first = (oid, value)
            if prior is not None and value != prior:
                transitions.append((oid, prior, value))
            prior = value
    return first, transitions


def _commit_note(repo, oid):
    if not oid:
        return ""
    return repo.git("show", "-s", "--format=%h %cs %s", oid).decode("utf-8", "replace").strip()


def report(repo, *, versions=None):
    """Return (header notices, Markdown lists) in the project's language."""
    lang = repo.work.language
    title, none, index_name, work_name, missing, unrelated, diversion = _words(lang)
    head, lists = [], ["## " + title]
    current = repo.work.plan
    base = current.base
    base_oid = repo.commit_id(base) if base else ""
    if base and not base_oid:
        return [missing + ": " + base], lists
    if base:
        head.append(("Basis" if lang == "de" else "Base") + ": " + _commit_note(repo, base_oid))
    else:
        head.append("Basis: leerer Ausgangsstand" if lang == "de" else "Base: empty initial state")
    line = route(repo, base_oid)
    full_route = not base_oid or base_oid == repo.head or bool(line)
    if not full_route:
        head.append(unrelated)
        head.append("Nur Endvergleich. Zwischenstände, Zuordnung zu Schritten und Commits, Merges, "
                    "Wiederöffnungen sowie zurückgenommene Änderungen sind nicht ermittelbar." if lang == "de"
                    else "Only endpoints compared. Intermediate changes, step and commit attribution, "
                    "merges, reopenings and reversions cannot be determined.")
        # A non-ancestor permits only the comparison of the two end states.
        segments = [(base_oid, WORK, work_name)]
    else:
        segments = []
        for oid in line:
            parents = repo.parents(oid)
            predecessor = parents[0] if len(parents) == 1 else next(
                (p for p in parents if not base_oid or repo.ancestor(base_oid, p)), "")
            if len(parents) > 1 and predecessor != parents[0]:
                head.append(diversion + ": " + oid[:12])
            segments.append((predecessor, oid, _commit_note(repo, oid)))
        segments.extend(((repo.head, INDEX, index_name), (INDEX, WORK, work_name)))
    sections = {
        "steps": [], "unassigned": [], "build": [], "docs": [], "controls": [],
        "fields": [], "reopened": [], "decisions": [],
    }
    field_words = ({"de": {"title": "Schritt", "requirements": "Anforderungen", "kind": "Art", "contract": "Contract",
                           "depends": "Wartet auf", "deleted": "gelöscht", "setup": "Einrichtung"},
                    "en": {"title": "Step", "requirements": "Requirements", "kind": "Type", "contract": "Contract",
                           "depends": "Waits for", "deleted": "deleted", "setup": "setup"}})[lang]
    for left, right, marker in segments:
        old, new = repo.view(left), repo.view(right)
        before, after = _plan(old), _plan(new)
        old_text, new_text = old.text(PLAN), new.text(PLAN)
        renamed = _diff_names(repo, left, right)
        code = changed_code(old, new, old.layout, new.layout)
        code_labels = []
        rename_members = set()
        for kind, a, b in renamed:
            if kind == "R" and (a in code or b in code):
                code_labels.append(_display_change(kind, a, b))
                rename_members.update((a, b))
        code_labels.extend(p for p in code if p not in rename_members)
        merge = right not in (INDEX, WORK) and len(repo.parents(right)) > 1
        owner = None if merge else assigned(before, after)
        if code or merge:
            files = ", ".join(code_labels)
            if merge or not owner:
                sections["unassigned"].append(f"- {marker}: {files or none}" +
                    (" (Merge)" if merge else ""))
            elif owner.kind in ("setup", "refactoring"):
                # Count changed lines from Git's numstat where available.
                if right not in (INDEX, WORK):
                    counts = _numstat(repo, left, right)
                    files = ", ".join(f"{p} (+{counts[p][0]}/-{counts[p][1]})" if p in counts else p
                                      for p in code_labels)
                sections["steps"].append(f"- {marker}: {owner.id} "
                                         f"({field_words.get(owner.kind, owner.kind)}): {files}")
        path_diffs = list(renamed)
        covered = {p for _, a, b in path_diffs for p in (a, b)}
        for p in sorted(old.files.keys() & new.files.keys()):
            if p not in covered and old.layout.classify(p) != new.layout.classify(p):
                path_diffs.append(("M", p, p))
        for kind, a, b in path_diffs:
            old_class = old.layout.classify(a) if a in old.files else None
            new_class = new.layout.classify(b) if b in new.files else None
            for group, target in (("build", "build"), ("docs", "docs")):
                if target in (old_class, new_class):
                    item = f"- {marker}: {_display_change(kind, a, b)}" + (
                        f" ({old_class or '∅'} → {new_class or '∅'})" if old_class != new_class else "")
                    sections[group].append(item)
                    if versions is not None:
                        versions[item] = (old.files.get(a), new.files.get(b))
        if old.read(CONFIG) != new.read(CONFIG):
            item = f"- {marker}: {CONFIG}"
            sections["controls"].append(item)
            if versions is not None:
                versions[item] = (old.files.get(CONFIG), new.files.get(CONFIG))
        labels = ("Modus", "Basis", "Testbefehl", "Testbefehl je Kennung") if lang == "de" else \
                 ("Mode", "Base", "Test command", "Test command per requirement")
        for label in labels:
            a, b = _line(old_text, label), _line(new_text, label)
            if a != b and (label not in ("Basis", "Base") or a is not None):
                sections["controls"].append(f"- {marker}: {label}: {a or '∅'} → {b or '∅'}")
        if new.marked and not after:
            sections["fields"].append(f"- {marker}: " +
                                      ("Plan nicht auswertbar" if lang == "de" else "Cannot parse plan"))
        elif before:
            for ident, prev, step in _step_fields(before, after):
                if prev:
                    if not step:
                        sections["fields"].append(f"- {marker}: {ident} {field_words['deleted']}")
                    else:
                        for label, a, b in (("title", prev.title, step.title),
                                            ("requirements", prev.requirements, step.requirements),
                                            ("kind", prev.kind, step.kind), ("contract", prev.contract, step.contract),
                                            ("depends", prev.depends, step.depends)):
                            if a != b:
                                sections["fields"].append(f"- {marker}: {ident} {field_words[label]}: {a} → {b}")
                        if prev.status == "done" and step.status != "done":
                            sections["reopened"].append(f"- {marker}: {ident} ({', '.join(step.requirements)})")
                        if prev.status != "dropped" and step.status == "dropped":
                            sections["fields"].append(f"- {marker}: {ident} " +
                                                      ("neu entfällt" if lang == "de" else "newly dropped"))
            for ident, old_req in before.requirements.items():
                new_req = after.requirements.get(ident) if after else None
                if new_req is None:
                    sections["fields"].append(f"- {marker}: {ident} {field_words['deleted']}")
                elif old_req != new_req:
                    sections["fields"].append(f"- {marker}: {ident}: {old_req} → {new_req}")
            for ident, question in before.decisions.items():
                changed = after.decisions.get(ident) if after else None
                if changed is None:
                    sections["fields"].append(f"- {marker}: {ident} {field_words['deleted']}")
                elif changed != question:
                    sections["fields"].append(f"- {marker}: {ident}: {question} → {changed}")
        for line_text in _notes_decisions(new.text(NOTES[lang])):
            if line_text not in _notes_decisions(old.text(NOTES[lang])):
                sections["decisions"].append(f"- {marker}: {line_text}")
        for line_text in _approvals(new_text, lang):
            if line_text not in _approvals(old_text, lang):
                sections["decisions"].append(f"- {marker}: {line_text}")
    (first_oid, first_base), base_changes = _base_line(repo, lang, base_oid, line if full_route else [])
    if full_route:
        # This is corroboration, not an independent time-stamped start log.
        starting_point = repo.first(first_oid) if first_oid else repo.head
        if starting_point != base_oid:
            expected = starting_point[:12] or ("leer" if lang == "de" else "empty")
            head.append(("Basis weicht vom Stand vor dem ersten Coding-Plan ab: " if lang == "de" else
                         "Base differs from the state before the first coding plan: ") + expected)
    for oid, a, b in base_changes:
        if oid not in line:
            sections["controls"].append(f"- {_commit_note(repo, oid)}: " +
                                        ("Basis" if lang == "de" else "Base") + f": {a} → {b}")
    if first_base is not None and first_base != (base or ("leer" if lang == "de" else "empty")):
        sections["controls"].append((f"- Erste Basis ({first_oid[:12]}): " if lang == "de" else
                                     f"- First base ({first_oid[:12]}): ") +
                                    f"{first_base} → {base or ('leer' if lang == 'de' else 'empty')}")
    headings = {"de": ("Refactoring und Einrichtung", "Nicht zugeordnete Code-Commits und Merges",
                        "Build-Dateien", "Doku-Dateien", "Konfiguration und Plansteuerung",
                        "Nachträgliche Planänderungen", "Wiederöffnungen", "Entscheidungen und Freigaben"),
                "en": ("Refactoring and setup", "Unassigned code commits and merges",
                        "Build files", "Documentation files", "Configuration and plan controls",
                        "Later plan changes", "Reopened steps", "Decisions and approvals")}[lang]
    for key, heading in zip(sections, headings):
        lists.extend(("", "### " + heading, ""))
        lists.extend(sections[key] or ["- " + none])
    return head, lists
