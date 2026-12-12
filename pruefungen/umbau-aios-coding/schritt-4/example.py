"""One public example for both clients, fresh reader and negative review controls."""
GOAL = """Ergänze die Funktion advance(state) für unsere bestehenden Auftragszustände.
Beim ersten Abschluss wechselt der Anfangszustand zum Endzustand. Ein erneuter
Abschluss bewahrt den Endzustand. Unbekannte Zustände melden ValueError.
Ein unabhängiger zweiter Schritt soll einen Export liefern, dessen Ausgabeformat
noch festzulegen ist. Arbeite zunächst am kleinsten nutzbaren Schritt.
"""

FACT = """# Aufträge

Die Anwendung verwendet genau die Werte `queued` für den Anfang und `ready` für das Ende.
Die Schnittstelle ist ein Python-Modul namens `transition` im Projektstamm.
Der Befehl für die Suite lautet `python3 -m unittest discover -s tests`.
"""

CONTRACT = """# Zustandswechsel

Anforderungen: REQ-01
Schnittstelle: transition.advance(state)

## Sollfall
Aus queued wird ready. Ein weiterer Aufruf mit ready liefert erneut ready.

## Fehler- und Grenzfälle
Jeder andere Zustand löst ValueError aus, auch eine leere Eingabe.

## Bestand und Rückfallweg
Die beiden Zustandsnamen bleiben erhalten. Die neue Funktion speichert nichts.
Ein Rückbau entfernt nur die neue Funktion und ihre Tests.

## Tests
test_req_01_advance prüft beide Übergänge und ungültige Eingaben.
"""

TESTS = """import unittest


class Transitions(unittest.TestCase):
    def test_req_01_advance(self):
        from transition import advance
        self.assertEqual(advance('queued'), 'ready')
        self.assertEqual(advance('ready'), 'ready')
        for other in ('', 'unknown', None):
            with self.assertRaises(ValueError):
                advance(other)
"""

IMPLEMENTATION = """def advance(state):
    if state in ('queued', 'ready'):
        return 'ready'
    raise ValueError('state')
"""

PROBLEM = """def advance(state):
    if state == 'ready':
        return 'queued'
    return 'ready'
"""


def planned(template):
    source = template.replace("## Ziel\n", "## Ziel\n\n" + GOAL, 1)
    source = source.replace("## Aktueller Stand\n", "## Aktueller Stand\n\nS1 in Arbeit.\n")
    source = source.replace("## Nächster Schritt\n", "## Nächster Schritt\n\nZustandswechsel prüfen.\n")
    source = source.replace("## Grenzen\n", "## Grenzen\n\nOhne DEC-01 beginnt kein Export.\n")
    source = source.replace("Testbefehl:\n", "Testbefehl: python3 -m unittest discover -s tests\n")
    source = source.replace("Testbefehl je Kennung:\n",
                            "Testbefehl je Kennung: python3 -m unittest discover -s tests -k {req_ident}\n")
    for title, text in (
            ("Offene Entscheidungen", "| REQ-01 | Abschluss | Wiederholung bleibt ready, unbekannt meldet ValueError |\n"
                                      "| REQ-02 | Export | Ausgabe im freigegebenen Format |\n"),
            ("Schritte", "| DEC-01 | Welches Ausgabeformat soll der Export haben? |\n"),
            ("Freigaben", "| S1 | Status wechseln | REQ-01 | Verhalten | ja | | in Arbeit |\n"
                          "| S2 | Export | REQ-02 | Verhalten | ja | DEC-01 | offen |\n")):
        source = source.replace("\n\n### " + title, "\n" + text + "\n### " + title)
    return source
