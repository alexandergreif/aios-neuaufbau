# Zweite Prüfung der Mac-Nacharbeit

**Stand vor der Korrektur des Journaltauschs am 12.12.2026.** Nach der [ersten Prüfung](pruefrunde-1.md) und zwei weiteren Regressionstests blieb auch dieser Zwischenstand lokal. Der zweite Bug-Scan fand einen Wechsel unmittelbar im Tauschaufruf. Die [aktuellen Testergebnisse](tests.txt) und die [Übergabe](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) berücksichtigen die anschließende Korrektur.

## Prüfstand vor dem Befund

- Beide frischen Codex-Prüfer erhielten den gesamten Stand ab `48dc0d0` einschließlich unversionierter Dateien und des Antwortentwurfs. Die Liste umfasste 220 vorhandene und 119 entfernte Pfade. Beide prüften die vorhandenen Dateien gegen die angegebenen Rechte und Prüfsummen. Die vollständige lokale Liste hatte SHA-256 `1d04bfe3e01bcdae0bc024af47667800e17a6a26e2f473802034827f5c1ca8ef`. Die 20 Pfade der Nacharbeit ab `eed9da2` hatten als getrennte Liste SHA-256 `4b34395ff36f9d74ae8a5bfc2796f80f5538bb4051fc16f23a9fed55f9126bc3`.
- Die Liste der 192 geprüften Dateien hatte SHA-256 `e105aec04c5feeb1e4a1efb597eb1105940d549f6a8cf479a1795ff800593ae1`. Unter Python 3.13.16 liefen alle 266 Tests in 594,553 Sekunden erfolgreich, unter Python 3.9.6 dieselben Tests in 737,238 Sekunden. Darin waren 13 neue Fälle enthalten. Die 115 Unterbrechungen auf dem Hinweg und die 114 bei der Rücknahme bestanden in 354,508 und 351,699 Sekunden. Es gelangen auch die vier separaten Proben zu Umstieg, Interpreterwechsel und abweichender Clientbindung. Die [Messung nach dieser Runde](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md#nacharbeit-auf-dem-mac) stammt von 12:11:15 Uhr.
- Die Prüfung erfolgte getrennt und rein lesend. Die Hauptsession führte die Tests und Messungen aus. Die Prüfer griffen weder auf die produktiven Ablagen noch auf das private Archiv zu. Sie verwendeten den Archivnachweis aus dem Nachtlauf.

## Zwei getrennte Urteile

Das Code-Review prüfte die Anforderungen REQ-01 bis REQ-09, die Aufrufstellen im Installer, die Statusprüfung, Update und Rücknahme sowie Tests, Belege und Übergabe. Es meldete keinen neuen belegten Fehler. Beide Prüfer hielten die Bestätigung des Pushs vor einer entsprechenden Abschlussmeldung für erforderlich.

Der Bug-Scan bestätigte den Schutz bei der Vorbereitung, wies aber auf den Abstand zwischen der letzten Prüfung und dem Tausch in `scripts/package_inventory.py` hin, damals Zeilen 453 bis 460. Beim Ersetzen des vorbereiteten Journals in diesem Zeitfenster konnte eine fremde Datei unter dem aktiven Namen landen. Der Installer bemerkte den Wechsel erst danach. Das vorherige Journal blieb erhalten, stand aber im Sicherungsordner. Die [Fehltests zu REQ-07](rot.txt) bestätigten den Befund auch für eine bytegleiche Datei, eine Verknüpfung und einen Austausch am aktiven Namen.

## Korrektur und Gegenproben

Bei der Übernahme prüft der Installer beide tatsächlich getauschten Objekte. Erkennt er genau ein erwartetes Gegenstück, kontrolliert er beide Verzeichnisse und beide Objekte erneut. Bei unverändertem Stand tauscht er einmal zurück und meldet den Konflikt. Kann er keine Seite zuordnen oder erkennt er eine weitere Änderung, stoppt er. Er löscht keines der beteiligten Objekte. Diese zusätzliche Prüfung gilt für die Übernahme. Sie ist keine allgemeine Garantie für einen gleichzeitigen Prozessabbruch und mehrere fremde Eingriffe.

Die vier zunächst fehlgeschlagenen Fälle mit dem Filter `REQ_07_journal_exchange` bestanden nach der Änderung in 13,914 Sekunden. Der anschließende fünfte Test `REQ_07_journal_exchange_stops_if_object_changes_again` bestand in 2,526 Sekunden. Beide fremden Fassungen blieben erhalten. Es gab keinen erneuten Tausch. Mit dem ersten Filter lassen sich jetzt alle fünf Tests starten.

Die Hauptsession wiederholte außerdem dieselbe isolierte Handprobe wie vor der Korrektur. Die Probe parkte das betroffene Original und legte den Ersatz unmittelbar vor dem Tausch an. Bei `slot` und `symlink` blieb nach dem Fehler das bisherige Journal aktiv. Bei `target` stand das fremde Objekt wieder an seinem vorgefundenen Platz. Die drei Ausgaben nennen die Objekte am aktiven Namen, in der Sicherung und am gesonderten Ablageort der Probe.

```text
Isolated profile. Only synthetic modules and local history.
slot BestandError active previous journal backup foreign content parked new journal
symlink BestandError active previous journal backup foreign link parked new journal
target BestandError active foreign content backup new journal parked previous journal
```
