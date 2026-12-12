# Bug-Scan nach der Korrektur der Aufrufprüfung

**Urteil des unabhängigen Prüfers.** Kein neuer belegbarer blockierender Fehler. Die Korrektur prüft den direkten Wahrheitswert auf dem vorgesehenen Pfad in der Codex-Datei.

## Prüfauftrag und Stand

Zwei neue, voneinander unabhängige Codex-Prüfer erhielten am 12.12.2026 den vollständigen korrigierten Stand von Schritt 3 ab `48dc0d0` samt lokalen Änderungen, Prüfbelegen und dem vorgesehenen Antworttext. Beide waren an der Erstellung unbeteiligt und arbeiteten nur lesend. Die [erste Prüfrunde](pruefrunde-1.md) mit dem Befund zur Aufrufart ist getrennt dokumentiert.

Der Prüfindex vor Aufnahme der beiden Urteile enthielt 354 Pfade einschließlich neun noch unversionierter Dateien. Davon waren 235 Dateien vorhanden und 119 Altpfade entfernt. Seine SHA-256-Summe war `c2d8250c7b361548d35b17787fc0555ac57aae37b39c71ad7869a6b7de578427`. Die [194 Dateien des Teststands](pruefstand.tsv) sind mit SHA-256 und Rechten erfasst. Die Liste hat die SHA-256-Summe `6b15e355c85233243d75369c050d3f5bd081780b6f7866188ca42cfeeeee76e1`. Die [Ergebnisse](tests.tsv) enthalten 292 eindeutige Testnamen mit zwei dokumentierten Erfolgen je Test.

## Ergebnis zu REQ-02 bis REQ-07

Der Prüfer glich die vollständige Pfadliste einschließlich Prüfsummen und Rechten ab. Er las Anforderungen, Übergaben, Antwortvorlage und Belege sowie die zentralen Wege für Auswahl, Installation, Status, Journal, Sicherung, Wiederaufnahme, Rücknahme, Übernahme und Aktivierung.

Die [Prüfung der Aufrufart](../../../../scripts/skill_frontmatter.py) liest `policy.allow_implicit_invocation` als direkten Wahrheitswert. Die [Quellprüfung](../../../../scripts/module_layout.py) erfasst die deklarierten Sprachfassungen vor dem Schreiben. [Installation und Update](../../../../scripts/package_operations.py) gleichen die Quellen erneut ab. Die [Gegenproben](../../../../tests/test_skill_frontmatter.py) umfassen den falschen Pfad, Textblöcke, ungültige Werte, abgelehnte Installation und abgelehntes Update.

## Prüfgrenzen

Der Prüfer führte keine Projektprogramme oder Tests aus. Der [Produktivvergleich](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) wurde ausschließlich anhand der vorliegenden Messberichte beurteilt. Der Prüfer las keine Produktivpfade oder entfernten Archivtexte und griff nicht auf das Netz zu.

Die [Betriebssperre](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#betriebssperre) bleibt zurückgestellt. Die tatsächliche Agentenzuordnung, der native Clientbetrieb, Linux und externe Nebenwirkungen der Einrichtung sind durch diese Prüfung nicht abgenommen. Die Abnahme von Schritt 3 liegt bei Axel.
