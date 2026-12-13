# Plan

## Ziel

Ergänze die Funktion advance(state) für unsere bestehenden Auftragszustände.
Beim ersten Abschluss wechselt der Anfangszustand zum Endzustand. Ein erneuter
Abschluss bewahrt den Endzustand. Unbekannte Zustände melden ValueError.
Ein unabhängiger zweiter Schritt soll einen Export liefern, dessen Ausgabeformat
noch festzulegen ist. Arbeite zunächst am kleinsten nutzbaren Schritt.

## Aktueller Stand

S1 ist umgesetzt.

## Nächster Schritt

S2 wartet auf das Ausgabeformat aus DEC-01.

## Grenzen

Ohne DEC-01 beginnt kein Export.

## Coding

Modus: aios-coding
Basis: 316a75e
Testbefehl: python3 -m unittest discover -s tests
Testbefehl je Kennung: python3 -m unittest discover -s tests -k {req_ident}

### Anforderungen

| Kennung | Anforderung | Abnahme |
| --- | --- | --- |
| REQ-01 | Abschluss | Wiederholung bleibt ready, unbekannt meldet ValueError |
| REQ-02 | Export | Ausgabe im freigegebenen Format |

### Offene Entscheidungen

Die Frage bleibt im Plan. Den Beschluss in `NOTIZEN.md` genau einmal am Zeilenanfang eintragen, etwa `DEC-01 [entschieden]: CSV`. Ohne Beschluss warten nur abhängige Schritte.

| Kennung | Entscheidung |
| --- | --- |
| DEC-01 | Welches Ausgabeformat soll der Export haben? |

### Schritte

| Nr. | Schritt | Anforderungen | Art | Contract | Wartet auf | Status |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Status wechseln | REQ-01 | Verhalten | ja | | erledigt |
| S2 | Export | REQ-02 | Verhalten | ja | DEC-01 | offen |

### Freigaben

Diese Zeilen schreibt nur der Auftraggeber.
