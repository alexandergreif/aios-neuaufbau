# Code-Review nach der Korrektur der Aufrufprüfung

**Urteil des unabhängigen Prüfers.** Kein neuer belegter blockierender oder wichtiger Fehler im geprüften Stand. Für die isolierten Mac-Testprofile decken Contract, Implementierung und passende Testfälle die Anforderungen REQ-01 bis REQ-09 im vereinbarten Umfang ab. Die echte Agentenzuordnung bleibt als Teil von REQ-03 offen.

## Prüfauftrag und Stand

Zwei neue, voneinander unabhängige Codex-Prüfer erhielten am 12.12.2026 den vollständigen korrigierten Stand von Schritt 3 ab `48dc0d0` samt lokalen Änderungen, Prüfbelegen und dem vorgesehenen Antworttext. Beide waren an der Erstellung unbeteiligt und arbeiteten nur lesend. Die [erste Prüfrunde](pruefrunde-1.md) mit dem Befund zur Aufrufart ist getrennt dokumentiert.

Der Prüfindex vor Aufnahme der beiden Urteile enthielt 354 Pfade einschließlich neun noch unversionierter Dateien. Davon waren 235 Dateien vorhanden und 119 Altpfade entfernt. Seine SHA-256-Summe war `c2d8250c7b361548d35b17787fc0555ac57aae37b39c71ad7869a6b7de578427`. Die [194 Dateien des Teststands](pruefstand.tsv) sind mit SHA-256 und Rechten erfasst. Die Liste hat die SHA-256-Summe `6b15e355c85233243d75369c050d3f5bd081780b6f7866188ca42cfeeeee76e1`. Die [Ergebnisse](tests.tsv) enthalten 292 eindeutige Testnamen mit zwei dokumentierten Erfolgen je Test.

## Abgleich mit Anforderungen und Tests

Der Prüfer glich alle 354 Pfade mit der Prüfliste und den [Teststand](pruefstand.tsv) mit den aktuellen Dateien ab. Er bestätigte den Erhalt aller 273 früheren Fälle sowie 19 zusätzliche [Tests für die Skill-Felder und Aufrufregeln](../../../../tests/test_skill_frontmatter.py). Er prüfte den Ablauf von Quelle, Vertrag, Clientabbildung, Vorschau, Status, Journal, Rücknahme und Übernahme sowie Anleitung, Übergabe, Messbericht und Antwortentwurf.

Die [Skill-Prüfung](../../../../scripts/skill_frontmatter.py) liest in der Codex-Datei nur den direkten Schalter `policy.allow_implicit_invocation` als Aufrufvorgabe. Die [Agentenprüfung](../../../../scripts/client_mapping.py) ist weiterhin getrennt. Es wurden keine Agentenfelder oder Modellvorgaben freigegeben.

## Prüfgrenzen

Der Prüfer führte die Tests nicht selbst aus und las weder produktive Ablagen noch entfernte private Archivtexte oder das Netz. Die gemeldeten Testergebnisse und der [Produktivvergleich](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) sind anhand der Belege beurteilt. Die Ursache der geänderten Claude-Pluginliste ist nicht nachgewiesen.

Der Austausch von `betrieb.lock` kann weiter zwei gleichzeitige Sperren ermöglichen. Axel hat die Korrektur zurückgestellt. Native Clientfunktionen, Linux, OpenBot und externe Nebenwirkungen der Einrichtung sind durch das Review nicht nachgewiesen. Die formelle Abnahme bleibt bei Axel.
