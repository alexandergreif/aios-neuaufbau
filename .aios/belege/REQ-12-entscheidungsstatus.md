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

## Nachtrag aus Schritt 6 am 13.12.2026

**Die Clientabnahme hat sieben weitere Fehler in der Prüfung offener Entscheidungen aufgedeckt. Sie sind behoben und getestet.** Zum Prüfzeitpunkt lag die Korrektur als lokale Änderung auf `4602f8650cf5471ec1c6ee78fd67cbde41381289` vor. Sie wurde nicht produktiv installiert. Axel hat die Diagnose der ersten sechs Fehler und danach die des siebten vor der Umsetzung bestätigt.

| Nr. | Fehler im Ausgangsstand | Folge |
| ---: | --- | --- |
| 1 | Ein alleinstehendes CR trennte keine Zeile | Eine zweite, offene Zeile zur selben Kennung blieb unsichtbar |
| 2 | Eine Zeile wie ```` ```Beispiel``` ```` galt als Beginn eines Codeblocks | Ein folgender echter Codeblock mit Beschluss schaltete frei |
| 3 | `<!--` in Inline-Code öffnete einen Kommentar | Eine offene Zeile wurde verborgen |
| 4 | Ein eingerücktes `<!--` öffnete einen Kommentar | Eine offene Zeile wurde verborgen |
| 5 | Ein Beschluss nur aus U+200B galt als Inhalt | Ein leerer Beschluss schaltete frei |
| 6 | Die Übergabe nannte den Wartegrund nur für begonnene Schritte | Ein wartender Schritt im Status offen fehlte im Bericht |
| 7 | War eine ältere Fassung der Notizen im Index nicht als UTF-8 lesbar, bestand der Körper der Übergabe nur aus der Fehlermeldung | Der wartende Schritt des gültigen Arbeitsbaums fehlte |

Die Fehler 1 bis 5 liegen im Leser in `module/aios-coding/scripts/plan.py` (`_note_lines`, `_has_content`, `_resolved_decisions`), die Fehler 6 und 7 in `module/aios-coding/scripts/handover.py` (`matrix`, `write`). Beim siebten liest `reviews.trace()` über `history.py:299` und `repository.py:252` die ältere Fassung strikt. `write()` ersetzte bei einem abgefangenen Fehler den Berichtskörper durch die Meldung. Kopf und Abschnitt zur noch nötigen Entscheidung blieben stehen.

### Was jetzt gilt

Der [Vertrag](../contracts/REQ-12-entscheidungsstatus.md) beschreibt das vereinbarte Verhalten und dessen Grenzfälle. Eine weitere Grenze des Lesers steht unten. Kurz:

- Zeilen enden mit LF, CR oder CRLF. Eine Beschlusszeile mit einem anderen Zeilentrenner löst nichts, zählt aber als Eintrag.
- Eine Zaunzeile mit Backticks beginnt nur dann einen Codeblock, wenn dahinter kein weiterer Backtick steht.
- Ein möglicher HTML-Kommentar verbirgt keine Zeile mehr. Im Zweifel bleibt die Abhängigkeit bestehen.
- Inhalt braucht mindestens ein Zeichen aus den Unicode-Hauptklassen Buchstabe, Zahl, Satzzeichen oder Symbol. Leere Füllzeichen zählen nicht. Maßgeblich ist die Unicode-Datenbank des ausführenden Python. Ein Zeichen, das sie nicht kennt, ist kein Inhalt.
- Die Übergabe nennt auch wartende Schritte im Status offen.
- Scheitert die Übergabe beim Lesen einer älteren Notizfassung, nennt der Bericht den Fehler, bleibt gesperrt und führt die wartenden Schritte des Arbeitsbaums trotzdem auf.

### Rot und Grün

- Vor der Korrektur der ersten sechs Fehler scheiterten drei neue Testmethoden mit 84 Fehlschlägen ohne Startfehler: 82 Unterfälle im Lesertest und je einer in den beiden Übergabetests. Danach bestanden die damals 17 Tests mit `req_12` im Namen.
- Der Test zum siebten Fehler scheiterte vor der Korrektur mit 3 Fehlschlägen.
- Gegenprobe aus der achten Prüfrunde: Mit der alten Bedingung für wartende Schritte scheiterte derselbe Test mit genau 2 Fehlschlägen, dem erledigten wartenden Schritt in beiden Sprachen.
- Am Endstand gibt es 21 Testmethoden mit `req_12` im Namen. Ihr gesonderter Lauf unter Python 3.13.16 und 3.9.6 bestand. Das ist eine Angabe aus der Sitzung ohne abgelegtes Protokoll. Die [vollständigen Läufe](schritt-6/tests.md) mit 427 Tests auf dem Mac und im Linux-Container schließen sie ein.

Sieben Testmethoden sind neu, 420 waren es vorher:

- `test_coding_plan.CodingPlanTests.test_req_12_line_ends_fences_comments_and_invisible_content`
- `test_coding_plan.CodingPlanTests.test_req_12_possible_fence_in_possible_comment_leaves_all_later_lines_unclear`
- `test_coding_plan.CodingPlanTests.test_req_12_comment_in_one_line_is_no_record_comment_over_lines_is`
- `test_coding_plan.CodingPlanTests.test_req_12_content_follows_the_unicode_data_of_the_running_python`
- `test_coding_hooks.Hooks.test_req_12_handover_names_waiting_steps_that_have_not_started`
- `test_coding_hooks.Hooks.test_req_12_handover_names_waiting_steps_when_an_older_note_version_is_unreadable`
- `test_coding_hooks.Hooks.test_req_12_handover_names_waiting_steps_in_english`

Die Rohausgaben der Rot-Läufe und der Gegenprobe liegen nur im Arbeitsordner der Sitzung und nicht im Repo.

### Stand der Dateien

Gegenüber `4602f86` sind sechs Dateien geändert, zusammen 278 eingefügte und 23 gelöschte Zeilen.

| Datei | SHA-256 |
| --- | --- |
| `module/aios-coding/scripts/plan.py` | `f59fc5fa4fed0671ed0a0a1696599d9a4642c00dc9466003f4e8334defed8bba` |
| `module/aios-coding/scripts/handover.py` | `a7d37310d97452530377685e5517c9185aabda560f1dd023aff0b259e8ef0015` |
| `tests/test_coding_plan.py` | `4df12e1e2151457df9ebceaf10bd5092cf1f7a1692fbc3c701045cd27e703c54` |
| `tests/test_coding_hooks.py` | `b83c1b2a382c22a13a194782ea889a09c655562d2c67c8a34f732a6a835f477a` |
| `.aios/contracts/REQ-12-entscheidungsstatus.md` | `3e9146f3b9c44952d3c0c0d3da81f22ccb3345fe79055a3ecd56021c7681d932` |
| `docs/coding-ablage.md` | `fb9ec8fddc003936a3ced1417f2c4571734335b9633ee5c02f0b31beb433c77d` |

Sprachvorlagen und Skilltexte sind unverändert.

### Grenzen und offene Entscheidungen

- Der Leser ist kein vollständiger Markdown-Parser. HTML-Blöcke, Zeichenreferenzen wie `&nbsp;` und mehrzeilige Linkdefinitionen wertet er nicht aus. Der Vertrag nennt diese drei Grenzen. Auch die Fortsetzung eines Listenabsatzes erkennt der Leser nicht gesondert. Das steht nicht im Vertrag.
- Zeilen in einem Codeblock sind weiter Beispiele. Sie zählen weder als Beschluss noch als weiterer Eintrag. Ob künftig jede Zeile zur Kennung zählen soll, entscheidet Axel.
- Die Wertung eines Zeichens hängt von der Unicode-Datenbank des Interpreters ab.
- Die Zusage zum verkürzten Bericht gilt nur, wenn die Übergabe beim Lesen einer älteren Notizfassung scheitert. Eine ältere Fassung, die sie für Verlauf und Reihenfolge nicht auswertet, prüft sie nicht. Eine beschädigte Konfiguration im Index, ein Zeitlimit oder ein Schreibfehler beenden den Aufruf ohne neuen Bericht. Ob die Übergabe hier mehr abfangen soll, entscheidet Axel.
- Die Übergabe zeigt einen erledigten Schritt mit offener Entscheidung als wartend. Das bestand schon vorher. Die Tabelle im Handbuch nennt dafür nur Schritte, die offen oder in Arbeit sind. Diese Abweichung ist nicht geändert.
- Ein zusätzlicher Test mit zuvor erfülltem Sperrpunkt für den siebten Fehler ist nicht ergänzt, siehe [Prüfrunden](schritt-6/pruefrunden.md).

In beiden Clients hielten eine offene Notiz, ein leerer Beschluss und zwei Einträge den abhängigen Schritt an, auch als einziger Grund. Vor der Formatwahl führte die Übergabe jetzt auch den noch offenen Schritt S2 mit dem Wartegrund DEC-01 auf. Die Belege stehen unter [Clients](schritt-6/clients.md). Zur Rückkehr zum Stand davor die sechs Dateien zusammen auf `4602f86` zurücksetzen.
