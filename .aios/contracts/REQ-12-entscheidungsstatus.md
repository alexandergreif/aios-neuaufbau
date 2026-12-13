# Eindeutige Entscheidungen in AIOS Coding

Anforderungen: REQ-12
Schnittstelle: Die Auswertung des Coding-Plans liest die zugehörigen Notizen in der Projektsprache.

## Sollfall

Nur eine ausdrücklich getroffene Entscheidung mit Inhalt löst eine Abhängigkeit. In deutschen Notizen steht zum Beispiel `DEC-01 [entschieden]: CSV`, auf Englisch `DEC-01 [decided]: CSV`. Die Kennung muss im Plan vorkommen. Eine Entscheidung zu einer anderen Frage genügt nicht. Die Umstellung betrifft keine persönlichen Freigaben von Migrationsschritten.

## Fehler- und Grenzfälle

Eine offene Frage, ein leerer Beschluss, der alte Freitext, ein eingerücktes Beispiel, ein Codeblock oder ein Widerspruch darf keinen abhängigen Schritt freischalten. Unabhängige Schritte bleiben nutzbar. Die Prüfung vor dem Schreiben liest den Arbeitsbaum. Die Prüfung vor dem Commit liest den Index. Die Übergabe kennzeichnet noch wartende Arbeit.

## Bestand und Rückfallweg

Es gibt keine automatische Änderung vorhandener Notizen oder produktiver Profile. Für alte Einträge zuerst den Beschluss prüfen und gegebenenfalls die betreffende Zeile von Hand eindeutig fassen. Ohne eindeutige Klärung bleibt die Abhängigkeit bestehen. Bei einer Rückkehr zum alten Leser dessen schwächere Prüfung beachten und offene Fragen nur im Plan führen.

## Tests

`test_coding_plan.py` prüft beide Sprachen, eindeutige und mehrdeutige Zeilen sowie die Trennung von Kennungen. `test_coding_hooks.py` prüft Schrittstart, die Schreibereignisse beider Clients, die Indexprüfung und die Anzeige der Abhängigkeit im temporären Projekt. `test_coding_gates.py` trennt fortbestehende Indexentscheidungen von Änderungen im Arbeitsbaum.
