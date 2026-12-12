# Bug-Scan der Zustandsübergänge

**Schritt 3, 12.12.2026.** Die fünfte Prüfung übernahm ein neu gestarteter, an der Umsetzung unbeteiligter Codex-Agent in eigenem Kontext. Der Auftrag war getrennt vom Code-Review und ausschließlich lesend. Der Prüfer erhielt den vollständigen ungestagten Stand, die zuvor vorhandenen lokalen Änderungen, die Anforderungen, die Testbelege, die Übergabe und den vorgesehenen Antworttext. Die Hauptsession führte die Tests aus.

## Umfang

- 326 betroffene Pfade im Kern ab `48dc0d0`, einschließlich der neuen Dateien und der alten Pfade der Umzüge. Dazu sieben Pfade der gesondert zugelassenen Archivübernahme ab `6c4d009`. Das private Archiv gehört nicht zum Installationspaket.
- SHA-256 der gemeinsamen Pfadliste einschließlich der sieben privaten Einträge zum Prüfzeitpunkt `37c8d386f91f4b0552f42546c92d525e3b5fc0e26ea07eb0a60d373baa10c70c`. Die Liste enthält je Pfad die Prüfsumme, Rechte und relativen Namen. Bei entfernten Pfaden stehen zwei Minuszeichen in den ersten beiden Spalten. Die gemeinsame Liste bleibt lokal außerhalb der Repos.
- SHA-256 der [Liste der 190 getesteten Dateien](pruefstand.tsv) `a1c48bd6a3b54d3cca937ac137e54e58f9199c45c70d81f2c1ab60bf55264afd`. Der Stand ist den [Tests](tests.txt), der [Abbruchmatrix](abbruchmatrix.txt) und der [Rücknahmematrix](ruecknahmematrix.txt) zugeordnet. Frühere Befunde, Änderungen und Versuche stehen im [Prüfverlauf](korrekturen.md).
- [Vorgaben für den Nachtlauf](../../../docs/PRD.md#erster-nachtlauf-für-schritt-3), [Arbeitsliste](../../../docs/zielstruktur.md#8-eingaben-für-schritt-3), [Contract](../../contracts/schritt-3.md) und [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md).

## Ergebnis

Der Prüfer fand keinen neuen belegten Fehler der Zustandsübergänge. Er verfolgte Planung und Ausführung der Installation, des Updates, der Teilentfernung und Deinstallation sowie der Neuinstallation nach einem abgeschlossenen alten Vorgang. Er prüfte Aktivierung und Einrichtung, Journal und Sicherungen, Ordnerbewegungen, Wiederaufnahme und Rücknahme, Status und Profiltransfer einschließlich der Aufrufstellen und der Fehlerfälle. Er glich die 190 Dateien des Teststands in Inhalt und Rechten ab. Es gab keine Abweichung. Auch die vier Archivübernahmen waren bytegleich mit den bezeichneten Ursprungsdaten.

**Offene Altlast in REQ-07.** [Die Betriebssperre](../../../scripts/package_inventory.py#L396) bleibt an das geöffnete Dateiobjekt gebunden. Wer während eines Laufs den Namen `betrieb.lock` austauscht, kann damit eine zweite gleichzeitige Sperrvergabe ermöglichen. Die [Gegenprobe](rot-pruefrunde-2.txt) belegt diesen Fall bereits in `48dc0d0`. Ein Verlust von Nutzdaten ist dadurch nicht nachgewiesen. Für den Eingriff steht Axels Bestätigung der Diagnose aus. Empfehlung bis dahin ist, nur einen Vorgang gleichzeitig auszuführen und die Sperrdatei währenddessen unverändert zu lassen.

## Prüfgrenzen

Der Prüfer hat die Testläufe und Matrizen inhaltlich nachvollzogen, sie selbst nicht ausgeführt. Er hat die produktive Ablage nicht gelesen. Er verlangte, Aussagen zum Schlussvergleich und den lokalen Commits erst nach deren Vollzug zu treffen. Die Ursache der beobachteten Abweichungen lässt sich aus den Zwischenmessungen nicht ableiten. Die [Nachmessung](../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) und die abschließende Prüfung der Commit-Inhalte liegen in der Verantwortung der Hauptsession.
