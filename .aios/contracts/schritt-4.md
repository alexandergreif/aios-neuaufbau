# Contract für Schritt 4

Anforderungen: REQ-10, REQ-11, REQ-12, REQ-13, REQ-14, REQ-15, REQ-16, REQ-17

## Sollfall

Der Nutzer ergänzt den Kern wahlweise in Deutsch oder Englisch um AIOS Coding. Erst sein Aufruf startet die sechs Phasen. Arbeit, Commit und Übergabe prüfen jeweils die dafür maßgebliche Fassung. Der fachliche Auftrag an die beiden frischen Prüfkontexte kommt aus den Skills. Der Agent selbst bleibt knapp und übernimmt die Vorgaben der Hauptsitzung. Eine neue Sitzung findet mit Plan, Notizen und Übergabe den überprüften Stand.

## Fehler- und Grenzfälle

Fehlende native Möglichkeiten, nicht nachgewiesene Aktivierung und fehlende Berechtigungen bleiben sichtbar. Kein stiller Ersatz. Bei einer offenen Entscheidung, einem unvollständigen Contract, unerwartetem Scheitern oder veralteten Belegen greift der jeweilige Sperrpunkt. Die sieben Fälle aus Abschnitt 13 der [Coding-Ablage](../../docs/coding-ablage.md) gehören zur Abnahme. Ein lokal geänderter Prüfer wird weder überschrieben noch entfernt.

## Bestand und Rückfallweg

Es gibt keinen produktiven Rollout. Im isolierten Profil lässt sich das Modul mit der bestehenden Paketverwaltung entfernen. Kern, Profil, andere Module, fremde Clientdateien und Projektstände bleiben erhalten. Bei einem Konflikt bleibt der Bestand stehen. Die Tests schreiben je Profil nacheinander. Der Rückweg bei einer nicht abgenommenen Fassung ist die vorige Paketversion in einem frischen Testziel. Der Umbau-Branch und Axels Einträge bleiben erhalten.

## Tests

Die Ausgangssuite, zusätzliche Regressionstests und zwei lokale Client-Durchläufe prüfen REQ-10 bis REQ-17. Die Durchläufe verwenden denselben Beispielauftrag. Der Vergleich für die Wiederaufnahme prüft eine strukturierte Antwort gegen einen getrennten Sollwert. Die Übergabe unterscheidet Testantworten über die lokale Schnittstelle, echte Modellarbeit, überprüfte Sperren und noch offene Nachweise. Zwei unbeteiligte Codex-Prüfer prüfen getrennt den gesamten Stand. Ein Hashvergleich prüft die produktive Ablage.
