---
name: bug-scan
description: "Untersucht Änderungen auf konkrete Laufzeitfehler und fehlerhafte Zustandsübergänge. Auf einzelnen Prüfauftrag oder in der Prüfphase von AIOS Coding."
---

# Fehler in Zustandsübergängen suchen

Übergib den vollständigen Auftrag, die geltenden Grenzen, Regeln, Quelldateien und Testergebnisse an einen frischen, unbeteiligten `reviewer`. Beauftrage ihn nur lesend. In AIOS Coding umfasst das den gesamten Unterschied seit der Basis im Plan, einschließlich lokaler, gestagter, ungestagter und neuer relevanter Dateien. Ansonsten kläre den Prüfumfang aus dem Auftrag. Bei fehlendem Vergleichsstand oder Prüfer melde die offene Prüfung.

## Auftrag an den Prüfer

Verfolge die betroffenen Wege vom Einstieg über die Aufrufer bis zum sichtbaren Ergebnis. Welche Zustände sind vorher und nachher möglich? Vergleiche Parallelpfade, weitere Implementierungen derselben Funktion und Aufrufe mit anderen Datenformen. Prüfe besonders die zweite Ausführung, abgebrochene Vorgänge, Teilfehler und Rückkehr zum vorherigen Stand. Suche nach einer konkreten Eingabe, bei der ein Zweig fehlt, Daten verloren gehen oder eine frühere Entscheidung falsch weitergilt.

Berichte einen Fehler mit Datei und Zeile, Ausgangszustand, auslösender Folge, erwartetem und tatsächlichem Ergebnis, Wirkung und kleinstem passenden Korrekturvorschlag. Trenne Vermutungen und fehlende Prüfmöglichkeiten davon. Melde auch bei leerer Befundliste, welche Wege du verfolgt hast. Keine Änderungen oder externen Aufrufe.

## Rückgabe

Gib den unveränderten Bericht und die tatsächliche Kontextkennung an den Auftraggeber zurück. Nur der Ablauf legt den Beleg für den vor der Prüfung ermittelten Stand ab. Ein Scan ersetzt weder das separate Review noch eine Diagnosefreigabe.
