# Offene Fragen halten abhängige Schritte an

13.12.2026. Separater lokaler Auftrag nach der Teilabnahme von Schritt 5. Grundlage ist `2a168e01d283580df77cc1f314a3657462d83d14` mit dem [Vertrag zu REQ-12](../contracts/REQ-12-entscheidungsstatus.md). Die Prüfung gehört zur Quelle des Moduls. Sie umfasst keine Clientabnahme.

## Fehler und Gegenprobe

Im Ausgangsstand wertete `module/aios-coding/scripts/plan.py` in den Zeilen 265 bis 269 beliebigen Text nach einer bekannten Kennung als Beschluss. Bei erfüllten übrigen Voraussetzungen gab `DEC-01: noch offen` den Schritt und die simulierten Schreibereignisse frei. Ohne den Eintrag wartete derselbe Schritt.

Vor der Korrektur scheiterten in neun gezielten Testmethoden 29 Prüfungen einschließlich Unterfällen, ohne Startfehler. Ein weiterer Durchgang deckte zwei zusätzliche Beispiele in beiden Sprachen auf. Ein eingerücktes Ende eines Codeblocks und ein zweiter Kommentar derselben Zeile mussten offen bleiben. Im korrigierten Stand bestanden alle 38 ausgewählten Testmethoden ohne Auslassungen.

| Auswahl | Methoden | Umfang |
|---|---:|---|
| `test_coding_plan` | 8 | Beide Sprachen, leere, alte und doppelte Einträge, widersprüchliche Vermerke, Beispiele, mehrere Kennungen und unabhängige Schritte |
| `test_coding_runners` | 25 | Auswertung von Testläufen |
| `test_coding_boundaries.Measurement.test_req_16_resume_response_has_exact_schema` | 1 | Unveränderter Sollvergleich der Wiederaufnahme |
| `test_coding_regressions.Regressions` | 3 | Getrennte Testumgebungen, vorzeitiges Ende und unvollständige JUnit-Berichte |
| `test_coding_hooks.Hooks.test_req_12_pending_notes_hold_start_writes_index_and_handover` | 1 | Start, Schreibereignisse, Index und Übergabe |

Für eine Wiederholung die genannten Tests im isolierten Testziel mit dem Python-Testlader aus `tests` wählen. Die drei Methoden der Klasse `Regressions` heißen `test_req_14_complete_parts_do_not_share_temporary_home`, `test_req_14_complete_unittest_detects_silent_early_return` und `test_req_14_unrelated_or_incomplete_junit_records_cannot_look_green`. Der Test zu den Hooks nutzt ein leeres temporäres Projekt. Die Prüfung des Index ruft nur den Prüfcode auf.

## Ergebnis und Grenzen der ersten Auswahl

Mit vorhandenem Vertrag und passendem Rot-Beleg sperrten die Schrittprüfung, die direkte Codeprüfung und die simulierten Ereignisse `Write` und `apply_patch` eine offene oder doppelte Zeile jeweils mit Status 2. Der eindeutige Eintrag `DEC-01 [entschieden]: CSV` ließ alle vier mit Status 0 passieren. Ohne Rot-Beleg sperrte die nächste Prüfung weiterhin. Es entstand keine Zieldatei.

In einer Zusatzprobe mit beiden echten Sprachvorlagen stimmten die Beispiele mit dem Handbuch überein. Das erneute Öffnen einer Frage stoppte das Schreiben. Die Indexprüfung wechselte erst nach dem Vormerken der geänderten Notiz zurück auf gesperrt. Die ursprüngliche offene Notiz ließ sich unverändert wiederherstellen. Es gab keinen echten Commit, keine Installation und keine Änderung bestehender Entscheidungsdaten.

Die Markierung ist eine ausdrückliche Angabe. Wer entschieden hat und ob der Beschluss inhaltlich stimmt, bleibt zu prüfen. Die drei Projektablagen des Umbaus enthielten vor der Änderung keine betroffenen Entscheidungseinträge in ihren führenden Arbeitsdateien. Weitere Projekte wurden nicht untersucht. Keine Vollsuite, kein realer Clientlauf. Der vorhandene Test in `test_coding_gates.py` mit einem eigenen Git-Commit erhielt das neue Beispiel und blieb außerhalb dieser Auswahl. Der neue Test und die Zusatzprobe prüfen den Index ohne Commit.

Der Stand umfasst den Parser, die beiden Vorlagen, die Phasen 2 und 6 beider Sprachen, `docs/coding-ablage.md` und die drei geänderten Testdateien. SHA256 über die nach relativem Pfad sortierten elf Zeilen aus Datei-SHA256, zwei Leerzeichen, Pfad und LF ergibt `627f293a18d47f5d4cc2ec5cbd77f505f3addc8ba84813ad38476e1389558e6a`. Zur Rückkehr zum alten Leser sind Code, Anleitung und Beispiele zusammen zurückzunehmen. Dann genügt wieder beliebiger Freitext, weshalb offene Fragen bis zu einer erneuten Korrektur nur im Plan stehen dürfen.

## Vollständige lokale Tests vor der GitHub-Sicherung am 13.12.2026

Nach der Einzelprüfung kam die [Gegenprobe zum falschen Rückgabewert](../../tests/test_coding_regressions.py) hinzu. Bei gleichbleibendem Test und Dateinamen mussten die Rückgabewerte 2, 1 und 2 nacheinander zu grün, rot und grün führen. Eine getrennte Kontrollprobe ersetzte den Werttest vorübergehend im Speicher durch einen reinen Dateicheck. Die Gegenprobe erkannte die Lücke auf beiden Python-Versionen.

| Python | Bestandene Methoden | Ausgelassen | Laufzeit |
| --- | ---: | ---: | ---: |
| 3.13.16 | 420 | 0 | 705,743 s |
| 3.9.6 | 420 | 0 | 905,397 s |

Beide Läufe enthielten alle 416 Methoden der [Testliste von Schritt 5](schritt-5/tests.tsv) und genau vier neue Methoden. Der in der ersten Auswahl nicht enthaltene Indextest aus `test_coding_gates.py` lief im synthetischen Testprojekt mit.

- `test_coding_plan.CodingPlanTests.test_req_12_only_an_explicit_decision_releases_its_dependents`
- `test_coding_plan.CodingPlanTests.test_req_12_decisions_are_independent`
- `test_coding_hooks.Hooks.test_req_12_pending_notes_hold_start_writes_index_and_handover`
- `test_coding_regressions.Regressions.test_req_14_existing_file_must_not_hide_wrong_value`

Zum Nachstellen im Wurzelordner auf dem Mac den [Teststarter](../../pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) mit der jeweiligen Version von `python3` im Suchpfad über `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh` aufrufen. Ein erster Start in einer verschachtelten Sandbox endete vor dem ersten Test. Die beiden gewerteten Läufe nutzten die eigene macOS-Sandbox des Starters mit separaten temporären Profilen und gesperrtem Netzwerk.

Die 246 Pfade des [vorigen Prüfstands](schritt-5/pruefstand.tsv) und die beiden neuen Dateien `tests/verhalten/ergebnispruefung.json` und `tests/verhalten/ergebnispruefung.md` waren vor und nach den Läufen identisch. SHA-256 der nach relativem Pfad sortierten 248 Zeilen aus Datei-SHA-256, vierstelligem oktalem Dateimodus und Pfad, jeweils mit Tabulator getrennt und mit LF beendet, ist `4e5cba81f6d1013359ac8d5ccf1dfc49f1ac0142f0bfcc1c45d00e7dfa7fa81a`.

Diese Läufe prüfen die Quelle im Kern-Repo. Die [praktische Clientabnahme](../../tests/verhalten/README.md), der zusätzliche Linux-Test und die offenen privaten Videobefunde bleiben gesondert zu prüfen.
