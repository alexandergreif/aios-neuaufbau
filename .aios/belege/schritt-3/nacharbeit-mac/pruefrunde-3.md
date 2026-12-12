# Dritte Prüfung der Mac-Nacharbeit

**Stand vor der zusätzlichen Pfadprüfung beim Öffnen einer Sicherungsdatei.** Die dritte Runde vom 12.12.2026 bestätigte den korrigierten Journaltausch. Der Bug-Scan fand eine verbleibende Möglichkeit, im ursprünglich bestätigten Ordner Daten abzulegen, nachdem er verschoben worden war. Der Stand blieb lokal.

## Geprüfter Umfang

- Zwei neue unbeteiligte Codex-Prüfer lasen den Gesamtstand seit `48dc0d0` einschließlich der elf unversionierten Dateien, der [Übergabe](../../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) und des Antwortentwurfs. Beide bestätigten Prüfsummen und Rechte von 222 vorhandenen und den Wegfall von 119 entfernten Dateien. Die private Liste dieser 341 Pfade hatte SHA-256 `88d8f1daee1234cb2bdcd800253a6d75601dc7e8a21fb0dc5b4feff1ffd79479`. Die 22 Pfade der Nacharbeit ab `eed9da2` hatten als getrennte Liste SHA-256 `28646cc5771387907e8c04980b4fefe464095835a2ecd070fd8ac7df2aff46d1`.
- Die damalige Liste von 192 Dateien hatte SHA-256 `0ea1070072804424dee0025b79bf078586155c3d27585dfd35200f0b5aab6d71`. Python 3.13.16 benötigte für die 271 Tests 588,995 Sekunden, Python 3.9.6 für dieselben Tests 735,373 Sekunden. Alle Tests waren grün, darunter 18 neue. Die 115 Abbruchfälle auf dem Hinweg bestanden in 341,617 Sekunden und die 114 bei der Rücknahme in 338,115 Sekunden. Die vier Zusatzproben und der Durchlauf mit zwei Abbrüchen bestanden ebenfalls. Die [Messung nach den Tests](../../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md#nacharbeit-auf-dem-mac) stammt von 12:29:17 Uhr.
- Die Hauptsession führte die Tests und Messungen aus. Beide Prüfungen waren nur lesend. Die Prüfer griffen weder auf die produktive Ablage noch auf das private Archiv zu. Sie verwendeten die vorhandenen Belege. Ein erfolgreicher Push war noch kein belegter Teil des Antwortentwurfs.

## Zwei getrennte Urteile

Das Code-Review prüfte REQ-01 bis REQ-09 anhand von Anforderungen, Vertrag, Plan, Notizen, Nacharbeitsbelegen, Umsetzung, Aufrufstellen und relevanten Tests. Es las besonders die Pfade für Journal, Übernahme, Sperre, Verzeichnisse und Status. Die übrigen Dateien erfasste es über Prüfsummen und thematische Gegenproben anhand der Belege. Es fand keinen neuen belegten Fehler.

Der Bug-Scan las Installer, Zustandsprüfung, Journal, Sicherung, Übernahme, Tests und Übergabe. Er fand einen wichtigen Fall zu REQ-07 in `scripts/safe_files.py`, damals Zeilen 67 bis 99. Die Prüfung galt dem tatsächlich geöffneten Ordner. Wurde dieser vor dem Anlegen der Sicherungsdatei verschoben, blieb der Ersatzordner geschützt. Im verschobenen Originalordner landeten aber bereits Inhalte, bevor der Installer den Konflikt meldete. Die [Fehltests](rot.txt) bestätigten den Fall bei Kopie, Bestätigung und Journal sowie beim Verschieben der leeren Datei.

## Korrektur und Gegenproben

Bei der Übernahme prüft der Installer den Pfad des geöffneten Ordners unmittelbar vor der Dateianlage. Vor der ersten Datenübergabe prüft er auch den reservierten Dateinamen, die Objektkennung, die Anzahl der Verweise, die leere Datei, die Zugriffsrechte für Gruppe und andere sowie den Ordnerpfad. Meldet eine Prüfung einen Wechsel, stoppt er.

Der vom Prüfer vorgeschlagene automatische Löschversuch entfällt. Zwischen einem Vergleich der Kennung und dem Löschen unter diesem Namen könnte schon wieder ein fremdes Objekt an seine Stelle getreten sein. Diese Gefahr ist in den [früheren Gegenproben zur Bereinigung](../korrekturen.md) beschrieben. Beim Wechsel vor der Anlage entstand in der Probe keine Datei. Beim Wechsel während des Öffnens blieb eine leere Datei mit Rechten `0600` am verschobenen Original erhalten. Keine der Proben legte etwas im fremden Ersatzordner an. Die alte Zuordnung und die zu übernehmende Datei blieben unverändert.

Der Filter `REQ_07_adoption_rechecks_` bestand nach der Korrektur mit allen drei Tests in 10,067 Sekunden. Die zusätzliche Handprobe verschob den Ordner direkt im Aufruf zum Anlegen der Datei. Sie prüfte auch den erneuten Versuch nach Rückkehr des Originalordners.

```text
Isolated profile. Only synthetic modules and local history.
copy ESTALE, empty reservation only in confirmed directory, mode 0600, replacement directory clean, active journal and rule unchanged
receipt ESTALE, empty reservation only in confirmed directory, mode 0600, replacement directory clean, active journal and rule unchanged
journal ESTALE, empty reservation only in confirmed directory, mode 0600, replacement directory clean, active journal and rule unchanged
All three cases permit a fresh adoption after the original directory is put back.
```

Drei zusätzliche Handproben prüften die bereits reservierte Kopie am selben Namen. Im Aufruf von `os.open` schrieb die Probe unmittelbar nach der exklusiven Anlage fremden Inhalt hinein, erweiterte die Leserechte auf `0644` oder legte einen zweiten Namen für dieselbe Datei an. In allen drei Fällen blieb der Eingriff der Probe erhalten und es kamen keine Daten des Installers hinzu. Der Status meldete weiter `limited`. Die Proben liefen außerhalb der regulären Suite.

```text
Isolated profile. Only synthetic modules and local history.
contents ESTALE, intervening change preserved, no backup bytes written, active journal and rule unchanged
rights ESTALE, intervening change preserved, no backup bytes written, active journal and rule unchanged
hardlink ESTALE, intervening change preserved, no backup bytes written, active journal and rule unchanged
```

Die Prüfungen belegen diese konkreten Zeitpunkte. Pfadprüfung und Schreiben sind getrennte Systemaufrufe. Das Verfahren verhindert keine spätere Verschiebung des geöffneten Originals durch einen weiteren Prozess. Deshalb nur einen schreibenden Vorgang pro Profil ausführen und die Sicherungsordner währenddessen an ihrem Ort lassen.
