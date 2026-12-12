"""Execute explicitly configured tests and return complete, checked results."""
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET


_MAX_REPORT = 8 * 1024 * 1024


def _empty():
    return dict(exit_code=0, tests_run=0, tests_failed=[], names=[], messages=[],
                output_tail=[], error="", files={}, unmapped=[])


def _parts(command):
    lexer = shlex.shlex(command, posix=True, punctuation_chars=";&|<>")
    lexer.whitespace_split = True
    lexer.commenters = ""
    tokens = list(lexer)
    if not tokens:
        raise ValueError("Leerer Testbefehl")
    parts = [[]]
    for token in tokens:
        if token == "&&":
            if not parts[-1]:
                raise ValueError("Leerer Teilbefehl")
            parts.append([])
        elif token.startswith("#") or re.fullmatch(r"[;&|<>]+", token) or any(c in token for c in "\n\r\x00"):
            raise ValueError("Nicht unterstützter Befehlsoperator")
        else:
            parts[-1].append(token)
    if not parts[-1]:
        raise ValueError("Leerer Teilbefehl")
    return parts


def _env(home):
    return {"HOME": str(home), "TMPDIR": str(home), "TMP": str(home),
            "TEMP": str(home), "PATH": os.defpath, "LANG": "C.UTF-8",
            "LC_ALL": "C.UTF-8", "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONNOUSERSITE": "1", "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_TERMINAL_PROMPT": "0",
            "GIT_NO_LAZY_FETCH": "1"}


def _execute(argv, root, home):
    executable = shutil.which(argv[0]) if not os.path.isabs(argv[0]) else argv[0]
    if not executable:
        raise ValueError("Testprogramm nicht gefunden")
    try:
        process = subprocess.run([executable] + argv[1:], cwd=root, env=_env(home),
                                 capture_output=True, text=True, errors="replace", timeout=60)
        if process.returncode < 0:
            raise ValueError(f"Testprogramm durch Signal {-process.returncode} abgebrochen")
        return process
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError("Testprogramm konnte nicht vollständig laufen: " + type(exc).__name__) from exc


def _unittest_args(argv):
    if len(argv) < 6 or argv[1:5] != ["-m", "unittest", "discover", "-s"]:
        return None
    if "{junit}" in argv:
        return None
    start = argv[5]
    rest = argv[6:]
    if rest and (len(rest) != 2 or rest[0] != "-k" or not rest[1]):
        raise ValueError("Nicht unterstützter unittest-Befehl")
    return start, rest[1] if rest else ""


def _file(root, value):
    if not value:
        return []
    try:
        candidate = (root / value).resolve()
        relative = candidate.relative_to(root.resolve())
        return [relative.as_posix()] if candidate.is_file() else []
    except (OSError, ValueError):
        return []


def _tag(element):
    return element.tag.rsplit("}", 1)[-1]


def _number(element, key, required=False):
    raw = element.get(key)
    if raw is None:
        if required:
            raise ValueError("JUnit-Summenfeld fehlt: " + key)
        return None
    if not re.fullmatch(r"\d+", raw):
        raise ValueError("Ungültiges JUnit-Summenfeld: " + key)
    return int(raw)


def _junit(report, root, code):
    if report.is_symlink() or not report.is_file() or report.stat().st_size == 0:
        raise ValueError("JUnit-Bericht fehlt oder ist leer")
    if report.stat().st_size > _MAX_REPORT:
        raise ValueError("JUnit-Bericht zu groß")
    raw = report.read_bytes()
    if b"\x00" in raw or re.search(rb"<!\s*(?:DOCTYPE|ENTITY)\b", raw, re.I):
        raise ValueError("JUnit-Dokumenttyp oder Entity nicht erlaubt")
    try:
        document = ET.fromstring(raw)
    except ET.ParseError as exc:
        raise ValueError("JUnit-Bericht ist unvollständig oder ungültig") from exc
    if _tag(document) not in ("testsuites", "testsuite"):
        raise ValueError("JUnit-Wurzel ungültig")
    # Every test and result must be counted by its direct parent. In particular
    # a suite-wide error must not disappear behind a successful testcase.
    metadata = {"properties", "system-out", "system-err"}
    children = {"testsuites": metadata | {"testsuite"},
                "testsuite": metadata | {"testsuite", "testcase"},
                "testcase": metadata | {"failure", "error", "skipped"},
                "properties": {"property"}}
    for node in document.iter():
        if any(_tag(child) not in children.get(_tag(node), ()) for child in node):
            raise ValueError("JUnit-Element unbekannt oder falsch zugeordnet")
    suites = [node for node in document.iter() if _tag(node) == "testsuite"]
    cases = [node for node in document.iter() if _tag(node) == "testcase"]
    if not suites or not cases:
        raise ValueError("JUnit-Bericht enthält keine Tests")
    for suite in ([document] if _tag(document) == "testsuites" else []) + suites:
        descendants = [n for n in suite.iter() if _tag(n) == "testcase"]
        failures = sum(any(_tag(c) == "failure" for c in n) for n in descendants)
        errors = sum(any(_tag(c) == "error" for c in n) for n in descendants)
        skipped = sum(any(_tag(c) == "skipped" for c in n) for n in descendants)
        for field, actual in (("tests", len(descendants)), ("failures", failures),
                              ("errors", errors), ("skipped", skipped)):
            # A testsuites wrapper (as emitted by pytest) need not aggregate
            # its children. Each testsuite must still carry its own count.
            stated = _number(suite, field, required=field == "tests" and _tag(suite) == "testsuite")
            if stated is not None and stated != actual:
                raise ValueError("JUnit-Summenfeld widerspricht den Testfällen: " + field)
    result = _empty()
    for case in cases:
        name = case.get("name", "").strip()
        if not name:
            raise ValueError("JUnit-Testname fehlt")
        full = name
        states = [c for c in case if _tag(c) in ("failure", "error", "skipped")]
        if len(states) > 1:
            raise ValueError("JUnit-Testfall hat widersprüchliche Ergebnisse")
        if case.get("status", "run") != "run" or case.get("result", "completed") != "completed":
            raise ValueError("JUnit-Testfall ohne eindeutigen Abschluss")
        if states and _tag(states[0]) == "skipped":
            continue
        result["tests_run"] += 1
        result["names"].append(full)
        existing = result["files"].setdefault(full, [])
        paths = _file(root, case.get("file"))
        if not paths:
            # A different class or command can have the same test name.
            # Its known path must not hide this missing association.
            result["unmapped"].append(full)
        for path in paths:
            if path not in existing:
                existing.append(path)
        if states:
            message = states[0].get("message", "").strip()
            if not message:
                message = next((line.strip() for line in (states[0].text or "").splitlines()
                                if line.strip() and not line.lstrip().startswith(("File ", "Traceback ", "at "))), "")
            if not message:
                raise ValueError("JUnit-Fehlermeldung fehlt")
            result["tests_failed"].append(full)
            result["messages"].append(message)
    if not result["tests_run"]:
        raise ValueError("Kein Test ausgeführt")
    if (code == 0) != (not result["tests_failed"]):
        raise ValueError("JUnit-Bericht und Exit-Code widersprechen sich")
    return result


def run(root: Path, command: str) -> dict:
    """Run each command part and return a checked result, never a traceback."""
    result = _empty()
    try:
        root = Path(root).resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Projektordner fehlt")
        parts = _parts(command)
        with tempfile.TemporaryDirectory(prefix="aios-runner-") as temporary:
            for index, argv in enumerate(parts):
                home = Path(tempfile.mkdtemp(dir=temporary, prefix="part-"))
                process = None
                report = home / ("report-%d.xml" % index)
                try:
                    unittest_spec = _unittest_args(argv)
                    if unittest_spec is not None:
                        start, match = unittest_spec
                        start_path = (root / start).resolve()
                        start_path.relative_to(root)
                        if not start_path.is_dir():
                            raise ValueError("unittest-Startordner fehlt")
                        report = home / ("unittest-%d.json" % index)
                        wrapper = Path(__file__).with_name("unittest_runner.py")
                        cmd = [argv[0], "-I", "-B", str(wrapper), str(root), str(start_path),
                               "test*.py", str(report), match]
                        # unittest discovery uses the loader's match before import.
                        process = _execute(cmd, root, home)
                        if not report.is_file():
                            raise ValueError("unittest-Bericht fehlt")
                        payload = json.loads(report.read_text(encoding="utf-8"))
                        required = ("tests_run", "names", "failed", "messages", "files", "unmapped", "error")
                        if any(key not in payload for key in required):
                            raise ValueError("unittest-Bericht unvollständig")
                        part = _empty()
                        part.update(tests_run=payload["tests_run"], names=payload["names"],
                                    tests_failed=payload["failed"], messages=payload["messages"],
                                    files=payload["files"], unmapped=payload["unmapped"], error=payload["error"])
                        if (process.returncode == 0) != (not part["tests_failed"] and not part["error"]):
                            raise ValueError("unittest-Bericht und Exit-Code widersprechen sich")
                    else:
                        if sum(token.count("{junit}") for token in argv) != 1:
                            raise ValueError("JUnit-Teilbefehl braucht genau einen {junit}-Platzhalter")
                        cmd = [token.replace("{junit}", str(report)) for token in argv]
                        process = _execute(cmd, root, home)
                        part = _junit(report, root, process.returncode)
                    result["tests_run"] += part["tests_run"]
                    result["tests_failed"].extend(part["tests_failed"])
                    result["names"].extend(part["names"])
                    result["messages"].extend(part["messages"])
                    result["unmapped"].extend(part["unmapped"])
                    for name, paths in part["files"].items():
                        current = result["files"].setdefault(name, [])
                        for path in paths:
                            if path not in current:
                                current.append(path)
                    if part["error"]:
                        result["error"] = part["error"]
                except Exception as exc:
                    result["error"] = (result["error"] + ", " if result["error"] else "") + str(exc)
                    break
                finally:
                    if process is not None:
                        if process.returncode:
                            result["exit_code"] = process.returncode
                        result["output_tail"].extend((process.stdout + process.stderr).splitlines())
                        result["output_tail"] = result["output_tail"][-40:]
                    if result["error"] and result["exit_code"] == 0:
                        result["exit_code"] = 1
    except Exception as exc:
        result["error"] = str(exc)
        result["exit_code"] = result["exit_code"] or 1
    return result
