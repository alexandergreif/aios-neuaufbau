# Zweitmeinung zu Schritt 3 am Morgen

**Die Hauptsession empfiehlt, den Teststand zu behalten und die vollständige Abnahme zurückzustellen.** Beide unabhängigen Opus-Prüfer halten einen Einsatz in isolierten Testprofilen unter Vorbehalten für vertretbar. Der Bug-Scan empfiehlt eine Korrektur vor der Abnahme. Eine normale Bearbeitung mit anschließender Wiederherstellung des ursprünglichen Inhalts kann den Installer dauerhaft an weiteren Schritten hindern. Ohne das unveränderte Originalobjekt fehlt ein unterstützter Weg, diesen Konflikt zu lösen. Die [lokalen Gegenproben](gegenproben-morgen.txt) bestätigen die Sperre und zeigen die Grenzen einzelner Aussagen der Prüfer.

Für den [Nachtauftrag](../../../docs/PRD.md#erster-nachtlauf-für-schritt-3) sind das Prüfergebnisse und Empfehlungen. Axel entscheidet über die Abnahme. Der Installer wurde bei dieser Nachprüfung nicht geändert. Die bisherige Entscheidung zur Betriebssperre gilt weiter. Schritt 4 bleibt gesperrt.

## Geprüfter Stand und Freigabe

Am 12.12.2026 nach dem Nachtlauf hat Axel genau zwei lesende Prüfungen durch Anthropic einschließlich eines möglichen Kontingentverbrauchs oder nutzungsabhängiger Kosten freigegeben. Für beide lautete die Einstellung Claude Opus 5.5 mit hohem Denkaufwand und ausgeschaltetem Fast Mode. Die Aufträge liefen getrennt und ohne Übergabe des bisherigen Gesprächs. Die Freigabe umfasst keine weitere Übermittlung. Die verfügbaren Laufdaten weisen weder den tatsächlichen Kontingentverbrauch noch einen verlässlichen Betrag aus.

Beide Aufträge verwiesen auf dieselbe bereinigte, schreibgeschützte Kopie von `1509615`. Der Installer stammt aus `c8d74ef`. Der Nachtrag zur Betriebssperre änderte ausschließlich die Dokumentation. Der Bug-Scan sollte die Zustandsübergänge untersuchen. Das Code-Review sollte Umsetzung, Tests und den vollständigen damaligen [Übergabebericht](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) gegen die Anforderungen prüfen.

- Die Kopie umfasste 221 Dateien. Darunter waren alle 190 Dateien des [Prüfstands](pruefstand.tsv) mit unverändertem Inhalt. Die Hauptsession verglich vorab die Prüfsummen und Rechte der Originale mit dem Testbeleg. In der Lesekopie waren die Ausführungs- und Schreibrechte entfernt.
- Dazu kamen relevante Auszüge aus [PRD](../../../docs/PRD.md#erster-nachtlauf-für-schritt-3), [Zielstruktur](../../../docs/zielstruktur.md#8-eingaben-für-schritt-3), Auswahl und Arbeitsstand sowie der [Contract](../../contracts/schritt-3.md), Anleitungen, der bereinigte Bericht und anonymisierte Belege. Ein lokaler Scan mit `gitleaks --redact` meldete im Paket keinen Treffer.
- Das Paket enthielt weder private Archivtexte noch produktive Konfigurationen, Zugangsdaten, Hash-Rohlisten, Git-Historie oder Sitzungsverläufe. Zum [Produktivvergleich](../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) und Archiv lagen nur zusammengefasste Ergebnisse vor. Die Prüfaufträge schlossen eigene Testläufe und Zugriffe außerhalb der Kopie aus. Die Prüfungen können weder den Originalvergleich wiederholen noch die zwei Testläufe aus der Nacht unabhängig bescheinigen.

## Bug-Scan der Zustandsübergänge

Der Prüfer hält den Umgang mit Prozessabbrüchen, Zwischenständen und fremden Änderungen im untersuchten Umfang für robust. Er leitete keinen Verlust fremder Nutzdaten ab. Er stuft den fehlenden Weg zur Auflösung eines Konflikts als wichtig ein und empfiehlt, ihn vor der Abnahme zu schaffen. Der Scan dauerte rund sieben Minuten und überlappte sich mit dem Code-Review.

Gelesen wurden insbesondere Transaktionen, Verzeichniswechsel, Dateizugriffe, Journal und Register, Planung, Einrichtung und Aktivierung, Profiltransfer, die Tests zu Wiederaufnahme und Paketoperationen, die Matrix und die bereitgestellten Belege. Status und weitere Modultests wurden nur auszugsweise geprüft. Schema, Sprache, Neutralisierung und die Kerntexte waren kein eigenständiger Nachweis dieses Prüfers für REQ-01, REQ-02 oder REQ-09.

### Wenn der Originalinhalt wiederhergestellt ist

**REQ-04 und REQ-07.** Der [Abgleich nach Abschluss](../../../scripts/package_operations.py#L75) verlangt weiter die gespeicherten [Dateimerkmale](../../../scripts/package_inventory.py#L35). Dazu zählen die Dateikennung und die Änderungszeit in Nanosekunden. Die [Statusprüfung](../../../scripts/setup_status.py#L297) und die [Lageprüfung für die Rücknahme](../../../scripts/transaction.py#L143) vergleichen ebenfalls die Identität. Eine bytegleiche Datei mit denselben Rechten genügt nicht. Das schützt auch ein fremdes Ersatzobjekt. Der Installer bietet keinen Befehl, mit dem der Nutzer den Konflikt ausdrücklich prüfen und auflösen kann.

Die Hauptsession hat in zwei frischen Testprofilen das [Testmodul mit Einrichtung](../../../tests/test_module_selection.py#L228) installiert. In beiden meldete der Status zuerst `present`. Nach einer lokalen Bearbeitung von `.codex/AGENTS.md` stoppten Update und Deinstallation wie gefordert. Anschließend wurden Inhalt und Dateirechte exakt wiederhergestellt.

| Variante der Gegenprobe | Ergebnis |
| --- | --- |
| Der Test legt eine neue Datei mit dem Originalinhalt an. Das ursprüngliche Objekt liegt unverändert beiseite. | Status `limited`. Update, Deinstallation, Aktivierung von `setup/check` und Rücknahme stoppen jeweils mit 1. |
| Der Test schreibt den Originalinhalt in dieselbe bearbeitete Datei zurück. Die Dateikennung bleibt gleich, die Änderungszeit ist neu. | Dieselben vier Stopps und Status `limited`. Bei beiden Varianten blieben Dateien und Links im Testprofil nach den abgelehnten Aufrufen unverändert. |
| Der Test bewahrt Bearbeitung und Kopie getrennt auf und benennt das ursprüngliche, unveränderte Objekt an seinen Platz zurück. | Status `present`. Alle vier Vorschauen gelingen. Die anschließend ausgeführte Rücknahme gelingt, die beiden beiseitegelegten Dateien bleiben erhalten. |

Der Befund betrifft auch einen vom Installer angelegten Ausgabeordner. Die Hauptsession hat dazu in einem weiteren Profil ohne Ausgabeordner installiert und den erzeugten Ordner beiseitegelegt. Bei fehlendem Ordner wurden die Vorschauen für Update, Deinstallation und Rücknahme abgewiesen. Nach dem Anlegen eines Ersatzordners stoppten dieselben drei Befehle mit `--apply` bereits vor der Bestätigung. Die fremde Testdatei blieb erhalten. Mit dem ursprünglichen Ordner gelang die Deinstallationsvorschau wieder.

**Zusätzlicher Befund der Hauptsession.** Beim Ersatzordner meldete [der Status](../../../scripts/setup_status.py#L339) trotzdem `present`. Er prüft dort, ob sich das Verzeichnis öffnen lässt. Die [Planung](../../../scripts/package_operations.py#L126) und die [Rücknahme](../../../scripts/directory_moves.py#L41) prüfen weiter die gespeicherte Ordnerkennung. Der Dateistatus allein belegt daher keine mögliche Deinstallation.

**Vorschlag zur Entscheidung.** Der Bug-Scan erwägt, bei abgeschlossenen Vorgängen die Inhaltsprüfung genügen zu lassen. Die Hauptsession empfiehlt die ebenfalls vorgeschlagene ausdrückliche Übernahme nach geprüfter Vorschau. Identische Bytes beweisen kein Eigentum. Ein neuer Vorgang müsste die Unterschiede anzeigen, beide Stände sichern, unmittelbar vor der Übernahme erneut prüfen und die bestätigte Zuordnung protokollieren. Fremde Ersatzordner dürfen dabei nicht automatisch als eigene gelten. Status und Planung sollten denselben Konflikt melden. Bei offenen Vorgängen bleibt der Schutz vor [bytegleichen Ersatzobjekten](../../../tests/test_recovery.py#L75) zwingend. Für diesen Vorschlag gibt es weder eine Umsetzungsfreigabe noch einen Funktionsnachweis.

Bis dahin bei einem Konflikt beide Fassungen, die Sicherung und das Journal aufbewahren. Keinen Fortschritt durch Löschen, Ändern der Zeitstempel oder Bearbeiten des Journals erzwingen. Wenn das unveränderte Original nicht mehr vorhanden ist, für weitere Versuche ein eigenes frisches Testprofil verwenden.

### Weitere Aussagen des Bug-Scans

| Aussage | Ergebnis der Gegenprüfung durch die Hauptsession |
| --- | --- |
| Eine nachträgliche `AGENTS.override.md` blockiert die Entfernung und auch die Rücknahme. | **Teilweise bestätigt.** Die [Pfadprüfung](../../../scripts/module_plan.py#L51) sperrte Update und Deinstallation. Die [Rücknahme](../../../scripts/package_operations.py#L177) der ersten Installation gelang mit vorher bestehendem und mit neu angelegtem Codex-Ordner. Die fremde Datei blieb in beiden Fällen mit gleicher Kennung und gleichem Inhalt erhalten. |
| Nach einer Deinstallation kann eine geänderte Konfiguration die Neuinstallation sperren. | **Bestätigt.** Nach vollständiger Deinstallation je eine andere Clientauswahl und einen anderen Ausgabepfad probiert. Beide Vorschauen scheiterten am [Bestandsabgleich](../../../scripts/package_inventory.py#L323). Mit der ursprünglichen Konfiguration gelang die Vorschau. Die Neuinstallation mit unveränderten Bindungen bleibt belegt. |
| Nach einem Schreibfehler im separaten Profiltransfer können sich die Rechte ändern. | **Bestätigt.** Ein absichtlich ausgelöster Fehler beim [Veröffentlichen](../../../scripts/profile_transfer.py#L261) nach dem Sichern ließ dieselbe Testdatei mit demselben Inhalt zurück. Ihre Rechte waren von `0640` auf `0600` eingeschränkt. Das ist eine Nebenwirkung des Schutzes der Sicherung. Der Profiltransfer ist vom Installer getrennt. |
| Der Nachtbericht beschreibt die fremde Datei und die Sicherung ungenau. | Die [durchgehende Probe](ablauf.txt) und der [einzelne Regressionstest](../../../tests/test_recovery.py#L92) sind verschiedene Fälle. Der Einzeltest unterbricht die Entfernung einer Skill-Verknüpfung. Nach beiden abgelehnten Aufrufen löscht er seine künstliche Datei selbst. Im erneuten Versuch hat die Hauptsession die Datei separat aufbewahrt. Danach kehrte die ursprüngliche Verknüpfung mit derselben Kennung zurück. |

### Zusätzliche Abbrüche beim Journaltausch

Die [Abbruchmatrix](../../../tests/abbruchmatrix.py#L23) zählt nur exklusive Verschiebungen. Für eine getrennte Handprobe wurde im Testprozess der Abbruch stattdessen unmittelbar nach dem ersten [atomaren Austausch eines bestehenden Journals](../../../scripts/package_inventory.py#L445) ausgelöst. Die Hauptsession hat dafür in der isolierten Testumgebung nur die im Speicher verwendete Unterbrechungsstelle im Kindprozess von `exclusive_move_at` auf `exchange_move_at` gesetzt. Die geprüften Dateien blieben unverändert.

Bei Update und Deinstallation gelang die Fortsetzung nach dem ersten Tausch vor dem ersten Eingriff in verwaltete Ziele. Danach gelang die Rücknahme. Drei weitere Abbrüche trafen den ersten Tausch während der Rücknahme einer Installation, eines Updates und einer Deinstallation. Die Fortsetzung behielt die Rückwärtsrichtung bei. In allen fünf Fällen endete der erste Prozess mit 73. Register, reguläre Dateien, Verknüpfungen und private Testmarker stimmten am Ende mit dem Ausgangszustand überein. Diese Proben zählen separat von den 115 und 114 Positionen der Nacht.

Die Vorbereitung temporärer Dateien und ein nach dem Abbruch des Elternprozesses möglicherweise weiterlaufender Einrichtungsprozess wurden damit nicht systematisch unterbrochen. Der zweite Fall ist ein offenes Prüfszenario. Aus der statischen Prüfung folgt kein Nachweis eines Schadens oder eines solchen Ablaufs in einer realen Installation.

## Code-Review und Aussagekraft des Berichts

**Das Code-Review empfiehlt die Abnahme für isolierte Testprofile unter Auflagen.** Es meldet zwei wichtige neue Einschränkungen, die der Prüfer für diesen Einsatz nicht als blockierend einstuft. Das Review dauerte nach den Start- und Abschlusszeiten rund sechs Minuten.

Der Prüfer las den bereinigten Bericht, die Anforderungsauszüge, den Vertrag, die Anleitung, Schema und Zuordnungen, die wesentlichen Skripte für Auswahl, Aktivierung, Dateischutz, Journal und Rücknahme sowie den Testaufruf, die Abbruchmatrix und die mitgelieferten Belege. Die übrigen Tests und die Neutralisierung prüfte er auszugsweise. Paketbau, Installationsplanung, Status, Profiltransfer, Sprache, weitere Prüfsysteme und die meisten Skilltexte untersuchte er nicht vertieft.

| Bereich | Urteil des Code-Reviews |
| --- | --- |
| REQ-01, REQ-02 | Kernumzug, Sprache, Herkunft, Lizenz, Schema, Fähigkeiten und Kontextgrenzen sind nachvollziehbar. Die Voraussetzungen und das unterstützte Format brauchen eine Klarstellung. |
| REQ-03 | Regeln und Skills sind belegt. Für Agenten ist nur die [synthetische Zuordnung](../../../tests/test_module_selection.py#L187) geprüft. Die [echte Zuordnung](../../../scripts/client_mapping.py#L49) bleibt gesperrt. |
| REQ-04, REQ-05 | Eigentum, geänderte Ziele, Altstände, Projektgrenzen, Abhängigkeiten, Beiträge und getrennte Freigaben sind abgedeckt. Aktivierte Hooks, Jobs und MCP sind in Schritt 3 nur Registerzustände. |
| REQ-06, REQ-07, REQ-08 | Der Prüfer hält Fortsetzung, Rücknahme und Neuinstallation unter den beschriebenen Bedingungen für belegt. Die bekannte Lücke bei der Betriebssperre bleibt bestehen. |
| REQ-09 | Struktur und Stichproben sind plausibel. Entfernte Namen und private Originale ließen sich in der Kopie nicht unabhängig abgleichen. |

### Umgebungsvariablen

Die [Prüfung der Voraussetzungen](../../../scripts/client_mapping.py#L126) fragt ausschließlich ab, ob der Name in der Prozessumgebung vorkommt. Sie läuft beim [Einlesen der Quellen](../../../scripts/module_sources.py#L167) und bei der [Aktivierung](../../../scripts/activation.py#L47). Der [Einrichtungsprozess](../../../scripts/activation.py#L146) übernimmt keine beliebigen Variablen aus der aufrufenden Shell. Der [bestehende Test](../../../tests/test_module_selection.py#L40) verlangt bei fehlendem Namen eine Sperre.

Die Hauptsession hat das mit einem synthetischen Testmodul in einem isolierten Profil nachgestellt. Dafür im [Einrichtungsbeispiel](../../../tests/test_module_selection.py#L228) unter `requires.env` den Namen `SYNTHETIC_X` ergänzen. Das Testskript für `setup/check` prüft, dass dieser Name im Kindprozess fehlt.

1. Ohne die Variable stoppen Vorschau und Installation. Die vorhandenen Dateien bleiben unverändert.
2. Mit vorhandenem Namen und leerem Wert gelingt die Installation.
3. Ohne die Variable stoppt die Aktivierung von `setup/check`.
4. Mit einer erfundenen Zeichenfolge in der aufrufenden Umgebung gelingt die Aktivierung. Die Prüfung im Kindprozess bestätigt, dass die Variable fehlt.

Der Prüfer befürchtete, dass ein echtes Geheimnis exportiert werden müsste. Die Gegenprobe widerlegt diese Folgerung. Ein leerer Eintrag reicht aus. Die Prüfung sagt daher nichts über einen verfügbaren Zugang aus. Zu entscheiden ist, ob der fehlende Name die Installation weiter sperrt oder nur eine Warnung auslöst. Die Hauptsession empfiehlt für reine Laufzeitvoraussetzungen einen Hinweis in der Vorschau und die Zugangsprüfung erst bei der betreffenden Funktion. Keine Geheimnisse an den Installer oder das Setup durchreichen. Bis zur Entscheidung gilt die vorhandene Sperre.

### Kopfzeilen von Skills

Der [Parser](../../../scripts/client_mapping.py#L18) erwartet pro Feld eine einzelne Textzeile mit einem Wert. Auch die [Skillprüfung](../../../scripts/module_layout.py#L137) verwendet ihn. In der [Anleitung](../../../docs/installer.md#L94) ist die Einschränkung im Zusammenhang mit Agenten beschrieben. Sie betrifft auch übernommene Skills.

Die Hauptsession hat in einem zweiten isolierten Profil das [Testmodul der Klasse B](../../../tests/test_module_lifecycle.py#L81) verwendet. Ein zusätzliches Feld `metadata:` mit eingerücktem `category: test` stoppte die Installation des ganzen Moduls. Dasselbe geschah bei `description: |` mit zwei eingerückten Textzeilen. Die Dateien im Testprofil blieben in beiden Fällen unverändert. Ein einzelnes zusätzliches Feld `category: test` auf einer Zeile ließ sich installieren. Die installierte Datei war bytegleich mit der Quelle.

Für Schritt 3 empfiehlt die Hauptsession, den Einzeilenumfang ausdrücklich als Grenze auszuweisen. Vor der Übernahme fremder Skills deren Kopfzeilen abgleichen. Falls strukturierte Felder nötig sind, den unterstützten Umfang festlegen und mit gültigen und ungültigen Beispielen testen. Eingerückte Inhalte nicht still verwerfen.

### Weitere Hinweise aus dem Review

- Die [Nachstellanleitung](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#bei-bedarf-nachstellen) nennt nun auch die vorausgesetzten Git-Stände und die Grenzen der Abbruchmatrizen. Die erste Übergabe beschrieb den Stand vor der Freigabe zur Übermittlung.
- Die [Bestandskontrolle](../../../scripts/package_operations.py#L75) prüft den verwalteten Bestand vor der Auswahl der Operation. Eine lokale Änderung kann daher auch die Entfernung eines anderen Moduls verhindern. Für Updates müssen die [gebundenen Quellen](../../../scripts/module_plan.py#L20) verfügbar sein. Für die Entfernung anhand des Registers braucht der Installer die Zusatzquelle nicht.
- Der Prüfer empfiehlt, die Agententabelle vor Schritt 4 zu klären und die Sperrdatei vor automatisiertem oder parallelem Betrieb sowie vor einer produktiven Umstellung abzusichern. Das sind Empfehlungen. Die [Entscheidung zur Betriebssperre](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#betriebssperre) und die offene Agentenzuordnung bleiben bestehen. [Abschnitt 14](../../../docs/PRD.md#L298) verlangt für die Abnahme von Schritt 4 Mapping- und Ladetests. Er setzt für die Tabelle keinen eigenen Starttermin fest.
- Ein eigenes Betriebssystemfeld und der Umgang mit den vier beweglichen Abweichungen des Nachtlaufs bleiben Teil der Abnahmeentscheidung. Der Linux-Containerlauf und die native Clientabnahme gehören laut [Schrittfolge](../../../docs/PRD.md#L191) zu Schritt 6.

## Eigene Gegenprüfung am 12.12.2026

Die Hauptsession hat unter macOS mit Python 3.13.16 in isolierten Testprofilen alle elf gezielten Aufrufe der [Anleitung](../../../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#bei-bedarf-nachstellen) wiederholt. Jeder Aufruf traf genau die erwarteten Testnamen aus der [Ergebnistabelle](tests.tsv). Alle 19 unterschiedlichen Tests bestanden. Die Zeiten stammen aus `unittest` und enthalten die Vorbereitung des Testprofils nicht.

| Argument für `testprofil.sh` | Tests | Sekunden | Ergebnis |
| --- | ---: | ---: | --- |
| `hard_exit_after_publication` | 1 | 2,573 | OK |
| `foreign_file_after_capture` | 1 | 3,935 | OK |
| `interrupted_update` | 1 | 4,329 | OK |
| `real_legacy_uninstall` | 1 | 26,764 | OK |
| `ProjectBoundary` | 3 | 3,443 | OK |
| `verified_bytes` | 3 | 7,887 | OK |
| `setup_blocks_indirect` | 1 | 2,833 | OK |
| `contribution_change` | 1 | 8,705 | OK |
| `provider_install_and_removal` | 1 | 6,566 | OK |
| `same_incomplete` | 1 | 2,961 | OK |
| `test_staging` | 5 | 0,008 | OK |

Erneut nachgestellt sind unter anderem die Fortsetzung nach einem harten Abbruch und der Stopp beider Richtungen bei einer zwischenzeitlich entstandenen fremden Datei. Die [253 Tests je Python-Version](tests.txt) und die zusätzlichen [115 Abbrüche](abbruchmatrix.txt) und [114 Abbrüche im Rückweg](ruecknahmematrix.txt) stammen aus der Nacht. Die Hauptsession hat alle 253 protokollierten Namen einschließlich der acht geerbten Renderer-Tests mit dem Quellstand abgeglichen und die Summen sowie die Zuordnung der beiden Matrizen zur Prüfsummenliste kontrolliert. Die beiden vollständigen Testläufe und Matrizen wurden am Morgen nicht wiederholt.

### Vergleich der produktiven Ablage zu diesen 19 Tests

Das unveränderte [Messskript](../../../pruefungen/umbau-aios-coding/hash_basis.py) erfasste am 12.12.2026 um 10:55:13 Uhr und 10:56:49 Uhr Berliner Zeit jeweils 896 Einträge. Alle 319 festen und 577 beweglichen Einträge stimmten im direkten Vergleich überein. Für 14 Dateien mit Zugangsdaten wurden nur Metadaten erfasst. Kein Eintrag war als unlesbar vermerkt.

Die SHA-256-Summe der Datenzeilen beider Aufnahmen in Skriptreihenfolge einschließlich Zeilenenden und ohne Kommentare lautet `a10c27bd7d8a34ca49db9437e1446cb3e89a89e696dea6de9576d7830fb7490a`. Die Rohlisten bleiben außerhalb des Repos. Die Messung begann nach dem Start der Prüfaufträge und bezieht sich nur auf die Gegenprobe im Testprofil. Sie ersetzt nicht die [Messung des Nachtlaufs](../../../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) mit ihren vier beweglichen Abweichungen. Zwei Momentaufnahmen können zwischenzeitlich rückgängig gemachte Änderungen nicht erkennen.

### Wechsel der Python-Version

Die Hauptsession hat die [Handprobe der Nacht](abbruchmatrix.txt) in beiden Richtungen wiederholt. Dafür wie beim [harten Abbruch](../../../tests/test_recovery.py#L62) je Richtung ein frisches Testprofil in der isolierten Quellkopie verwenden. Den ersten Interpreter für `Recovery.kill("install", "published", target)` mit der Claude-Regel als Ziel verwenden. Der Prozess muss mit 73 enden. Anschließend die Objektkennung der geschriebenen Regel festhalten. Mit dem zweiten Interpreter `recover --resume` und `setup_status --json` ausführen. Für `recover --rollback` wieder den ersten Interpreter verwenden. Jeder Aufruf läuft in einem eigenen Prozess mit denselben Profiloptionen.

| Abbruch und Rücknahme | Fortsetzung und Status | Beobachtung |
| --- | --- | --- |
| Python 3.13.16 | Python 3.9.6 | Dieselbe Regel, Status `present`, Rücknahme erfolgreich |
| Python 3.9.6 | Python 3.13.16 | Dieselbe Regel, Status `present`, Rücknahme erfolgreich |

Nach der Rücknahme fehlten die installierte Regel, die Runtime und das Register. Die Testdateien in Profil, Projekten, Ausgabe und fremdem Skill blieben unverändert. Alle ergänzenden Handproben nutzten die Quellkopie, die eingeschränkte Umgebung und die macOS-Sandbox aus [testprofil.sh](../../../pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) mit einem separaten Prüfaufruf. Die Prüfungen ergänzen die reguläre Suite und sind keine neuen Tests im Repo.

### Vergleich zu den ergänzenden Proben

Für die fünf [ergänzenden Prüfblöcke](gegenproben-morgen.txt) von 11:00:56 bis 11:05:40 Uhr stimmten jeweils alle 896 Einträge vorher und nachher überein. Alle zehn Aufnahmen haben nach dem oben beschriebenen Verfahren die Summe `f61e095a0f8bdd30f23e4f73c22ff7e63999355c353b9e83bd4995732596927f`. Zwischen der Messung um 10:56:49 Uhr und der um 11:00:56 Uhr änderten sich Hash und Änderungszeit der als beweglich eingestuften Claude-Pluginliste. Der Vergleich lässt keinen Rückschluss auf den Verursacher zu. Die 319 festen Einträge stimmten auch über diese Pause hinweg überein.
