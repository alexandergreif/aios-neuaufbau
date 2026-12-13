"""Synthetic checks for the bilingual coding plan reader."""

import hashlib
from pathlib import Path
import sys
import unittest


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "module" / "aios-coding" / "scripts"))
import plan


DE = """# Projekt

## Ziel

Ein Export.

## Coding

Modus: aios-coding
Basis: `a1b2c3d`
Testbefehl: `python3 -m unittest discover`
Testbefehl je Kennung: `python3 -m unittest -k {req_ident} --req {req}`

### Anforderungen

| Kennung | Anforderung | Abnahme |
| --- | --- | --- |
| REQ-02 | Zeichen \\| erhalten | Datei \\| sichtbar |
| REQ-01 | Export | Datei geschrieben |

### Offene Entscheidungen

| Kennung | Entscheidung |
| --- | --- |
| DEC-01 | Welches Format? |

### Schritte

| Nr. | Schritt | Anforderungen | Art | Contract | Wartet auf | Status |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Gerüst | | Einrichtung | nein | | erledigt |
| S2 | Export | REQ-01, REQ-02 | Verhalten | ja | DEC-01, S1 | in Arbeit |

### Freigaben

Diese Zeilen schreibt nur der Auftraggeber.
"""

EN = """## Coding

Mode: aios-coding
Base: empty
Test command: pytest
Test command per requirement: pytest -k {req_ident}

### Requirements

| ID | Requirement | Acceptance |
| --- | --- | --- |
| REQ-01 | Export | File exists |

### Open decisions

| ID | Decision |
| --- | --- |
| DEC-01 | Format? |

### Steps

| No. | Step | Requirements | Type | Contract | Waits for | Status |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Export | REQ-01 | behavior | yes | DEC-01 | open |
"""

CONTRACT_DE = """# Contract: Export

Anforderungen: REQ-01, REQ-02
Schnittstelle: export()

## Sollfall

Eine Datei erscheint.

## Fehler- und Grenzfälle

Ein Fehler wird angezeigt.

## Bestand und Rückfallweg

entfällt

## Tests

test_req_01_export
"""

CONTRACT_EN = """# Contract: Export

Requirements: REQ-01
Interface: export()

## Expected behavior

File exists.

## Error and edge cases

Error reported.

## Existing state and rollback

not applicable

## Tests

test_req_01_export
"""


class CodingPlanTests(unittest.TestCase):
    def test_req_12_de_fields_dependencies_checksum_and_escaping(self):
        parsed = plan.parse(DE, "DEC-01 [entschieden]: CSV\n", "de")
        self.assertEqual(parsed.base, "a1b2c3d")
        self.assertEqual(parsed.active.id, "S2")
        self.assertEqual(parsed.steps["S2"].kind, "behavior")
        self.assertEqual(parsed.steps["S2"].requirements, ("REQ-01", "REQ-02"))
        self.assertEqual(parsed.requirements["REQ-02"], ("Zeichen \\| erhalten", "Datei \\| sichtbar"))
        self.assertEqual(parsed.waiting("S2"), [])
        self.assertEqual(parsed.for_req("REQ-01"), "python3 -m unittest -k req_01 --req REQ-01")
        checksum_input = ("REQ-01\tExport\tDatei geschrieben\n"
                          "REQ-02\tZeichen \\| erhalten\tDatei \\| sichtbar\n")
        self.assertEqual(parsed.checksum, "sha256:" + hashlib.sha256(checksum_input.encode()).hexdigest())
        self.assertIsNone(plan.validate_contracts(parsed, parsed.active,
                                                   {"REQ-01-export.md": CONTRACT_DE}))

    def test_req_12_en_waiting_and_contract(self):
        parsed = plan.parse(EN, "# Notes\n\nDEC-01: not a decision yet in prose\n", "en")
        self.assertEqual(parsed.base, "")
        self.assertIsNone(parsed.active)
        self.assertEqual(parsed.waiting("S1"), ["DEC-01"])
        self.assertIsNone(plan.validate_contracts(parsed, "S1", {"REQ-01-export.md": CONTRACT_EN}))
        parsed = plan.parse(EN, "The DEC-01 question is open.\n", "en")
        self.assertEqual(parsed.waiting("S1"), ["DEC-01"])
        parsed = plan.parse(EN, "DEC-01:\n", "en")
        self.assertEqual(parsed.waiting("S1"), ["DEC-01"])

    def test_req_12_only_an_explicit_decision_releases_its_dependents(self):
        for language, text, step, status, other, pending in (
                ("de", DE, "S2", "entschieden", "decided", "noch offen"),
                ("en", EN, "S1", "decided", "entschieden", "still open")):
            answer = f"DEC-01 [{status}]: CSV"
            for note in ("", "DEC-01:", f"DEC-01: {pending}", "DEC-01 CSV",
                         "DEC-01: CSV", f"DEC-01 [{status}]:  \t",
                         f"DEC-01 [{other}]: CSV", f"DEC-01 [pending]: CSV",
                         "See " + answer, "    " + answer, "- " + answer, "> " + answer,
                         "```text\n" + answer + "\n```", "~~~~\n~~~\n" + answer + "\n~~~~",
                         "```\n    ```\n" + answer + "\n```", "<!--\n" + answer + "\n-->",
                         "<!-- example --> <!--\n" + answer + "\n-->", answer.replace("CSV", "<!-- -->"),
                         answer.replace("DEC-01", "DEC-010"), answer + "\n" + answer,
                         answer + "\n" + answer.replace("CSV", "JSON"),
                         answer + f"\nDEC-01: {pending}", f"DEC-01: {pending}\n" + answer):
                with self.subTest(language=language, note=note):
                    parsed = plan.parse(text, note, language)
                    self.assertEqual(parsed.waiting(step), ["DEC-01"])
                    if language == "de":
                        self.assertEqual(parsed.waiting("S1"), [])
            with self.subTest(language=language, resolved=True):
                notes = "```\n" + answer + "\n```\n" + answer + "\n"
                self.assertEqual(plan.parse(text, notes, language).waiting(step), [])

    def test_req_12_decisions_are_independent(self):
        text = DE.replace("| DEC-01 | Welches Format? |",
                          "| DEC-01 | Welches Format? |\n| DEC-02 | Welche Farbe? |")
        text = text.replace("DEC-01, S1", "DEC-01, DEC-02, S1")
        notes = "DEC-02 [entschieden]: Blau\nDEC-01: noch offen\n"
        self.assertEqual(plan.parse(text, notes, "de").waiting("S2"), ["DEC-01"])
        self.assertEqual(plan.parse(text, notes.replace(": noch offen", " [entschieden]: PDF"),
                                    "de").waiting("S2"), [])

    def test_req_12_mode_exact_and_empty_commands_during_setup(self):
        self.assertTrue(plan.mode("Mode: aios-coding\n"))
        self.assertTrue(plan.mode("Modus: aios-coding\n"))
        self.assertFalse(plan.mode(" Mode: aios-coding\nMode: aios-coding extra\n"))
        empty = EN.replace("Test command: pytest", "Test command:").replace(
            "Test command per requirement: pytest -k {req_ident}", "Test command per requirement:")
        with self.assertRaisesRegex(ValueError, r"line \d+"):
            plan.parse(empty, "", "en")
        self.assertEqual(plan.parse(empty, "", "en", allow_empty_commands=True).command, "")

    def test_req_12_invalid_rows_and_references_report_line(self):
        cases = [
            (DE + "\n## Coding\n", "duplicate Coding section"),
            (DE.replace("Modus: aios-coding", "Modus:  aios-coding"), "invalid mode"),
            (DE.replace("REQ-02 | Zeichen", "REQ-02 | Zeichen\t"), "tab"),
            (DE.replace("REQ-01 | Export", "REQ-02 | Export"), "duplicate"),
            (DE.replace("DEC-01, S1", "DEC-09, S1"), "unknown dependency"),
            (DE.replace("REQ-01, REQ-02", "REQ-03"), "unknown requirement"),
            (DE.replace("| S2 | Export", "| S1 | Export"), "duplicate step"),
            (DE.replace("REQ-01 | Export", "REQ-001 | Export"), "inconsistent requirement ID width"),
            (DE.replace("| REQ-01 | Export | Datei geschrieben |",
                        "REQ-01 | Export | Datei geschrieben |"), "invalid table row"),
        ]
        for source, reason in cases:
            with self.subTest(reason=reason):
                with self.assertRaisesRegex(ValueError, r"line \d+: .*" + reason):
                    plan.parse(source, "", "de")

    def test_req_12_multiple_active_steps_and_contract_failures(self):
        duplicate_active = DE.replace("| S1 | Gerüst | | Einrichtung | nein | | erledigt |",
                                      "| S1 | Gerüst | | Einrichtung | nein | | in Arbeit |")
        with self.assertRaisesRegex(ValueError, "more than one active"):
            plan.parse(duplicate_active, "", "de")
        parsed = plan.parse(DE, "", "de")
        with self.assertRaisesRegex(ValueError, "missing contract"):
            plan.validate_contracts(parsed, "S2", {})
        with self.assertRaisesRegex(ValueError, "empty section"):
            plan.validate_contracts(parsed, "S2", {"REQ-01-export.md": CONTRACT_DE.replace(
                "Eine Datei erscheint.", "")})
        with self.assertRaisesRegex(ValueError, "unknown owner"):
            plan.validate_contracts(parsed, "S2", {"REQ-01-export.md": CONTRACT_DE.replace(
                "REQ-01, REQ-02", "REQ-99")})
        with self.assertRaisesRegex(ValueError, "filename"):
            plan.validate_contracts(parsed, "S2", {"export.md": CONTRACT_DE})

    def test_req_12_setup_contract_without_requirement_uses_step_header(self):
        source = DE.replace("| S1 | Gerüst | | Einrichtung | nein | | erledigt |",
                            "| S1 | Gerüst | | Einrichtung | ja | | erledigt |")
        parsed = plan.parse(source, "", "de")
        content = CONTRACT_DE.replace("Anforderungen: REQ-01, REQ-02", "Schritt: S1")
        self.assertIsNone(plan.validate_contracts(parsed, "S1", {"S1-geruest.md": content}))
        with self.assertRaisesRegex(ValueError, "unknown owner"):
            plan.validate_contracts(parsed, "S1", {"S1-geruest.md": content.replace(
                "Schritt: S1", "Schritt: S9")})


if __name__ == "__main__":
    unittest.main()
