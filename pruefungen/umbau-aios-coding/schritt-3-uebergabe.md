# Übergabe zu Schritt 3 im ersten Nachtlauf

## Kurzbericht für Axel

**Der modulare Installer ist ein lokaler Zwischenstand für isolierte Testprofile.** Der Kern lässt sich auf Deutsch und Englisch installieren. Ein Testmodul lässt sich hinzufügen, aktualisieren und einzeln entfernen. Die [durchgehende Probe](../../.aios/belege/schritt-3/ablauf.txt) ergab vor und nach dem Zusatzmodul denselben Hash für den Kern. Profil, Projekte, Ausgaben und ein fremder Skill blieben erhalten.

- **Abbruch.** Nach einem harten Prozessende unmittelbar nach dem Schreiben der ersten Clientregel setzte ein neuer Prozess die Installation fort. Die bereits veröffentlichte Regel blieb dasselbe Dateiobjekt.
- **Abbruchmatrix.** Im kleinen Testpaket gelangen Fortsetzung und anschließende Rücknahme an [allen 115 überprüften Stellen](../../.aios/belege/schritt-3/abbruchmatrix.txt). Geprüft wurden 46 exklusive Verschiebungen der Installation, 23 des Updates und 46 der Deinstallation. Auch ein Wechsel zwischen Python 3.9 und 3.13 nach dem Abbruch gelang in beiden Richtungen.
- **Fremde Änderung.** Bei einem weiteren Abbruch lag die alte Skilldatei schon in der Sicherung. Eine zwischenzeitlich am Ziel angelegte fremde Datei stoppte Fortsetzung und Rücknahme. Beide Versuche ließen den vorgefundenen Stand unverändert. Erst der Test selbst legte die fremde Datei separat ab.
- **Rücknahme.** Danach stimmten Runtime und Register wieder mit dem Ausgangszustand überein. Auch bei den [114 gesonderten Abbrüchen während der Rücknahme](../../.aios/belege/schritt-3/ruecknahmematrix.txt) setzte der neue Prozess die Rücknahme jeweils in Rückwärtsrichtung fort. Das waren 45 Fälle bei der Rücknahme einer Installation, 23 bei einem Update und 46 bei der Deinstallation.
- **Alte Installation.** Ein abweichender früherer Verweis blockierte das Update. Mit dem ursprünglichen Link gelangen der Wechsel von `0.2.0-dev` und die Rücknahme für beide Sprachfassungen. Eine abgeschlossene frühere Deinstallation mit leerer Runtime erlaubte nach Sicherung die Neuinstallation. Widersprüchliche Belege und nicht leere Ziele blieben gesperrt.
- **Produktive Ablage.** Alle 319 festen Einträge sind unverändert. Von den ursprünglich 577 beweglichen Einträgen wichen vier ab. Die Claude-Pluginliste hatte einen anderen Hash. Bei `~/.codex/config.toml` änderte sich die Zeitangabe, Größe und Rechte blieben gleich. Für diese Datei wurden ausschließlich Metadaten erfasst. Außerdem fehlten zwei SQLite-Begleitdateien von Codex, für die das Skript nur Namen und Typ erfasst. Der Vergleich belegt weder die Ursache noch den Inhalt der Konfiguration oder der Datenbank. Der [Hash-Vergleich](schritt-3/produktiv.md) trennt diese Beobachtungen von den bereits vor Beginn vorhandenen Unterschieden.
- **Zurückgestellt.** Axel hat die Korrektur der [Betriebssperre](#betriebssperre) am 12.12.2026 zurückgestellt. Pro Testprofil nur einen schreibenden Vorgang gleichzeitig ausführen und `betrieb.lock` währenddessen unverändert lassen.
- **Offen.** Die echte Agentenzuordnung bleibt auf Axels Wunsch leer. Eine gesonderte Vorgabe für Betriebssysteme ist unentschieden. Für die unabhängige Zweitmeinung hat keine Übermittlung an Anthropic stattgefunden. Axel entscheidet über die Abnahme. Schritt 4 ist nicht begonnen.

## Prüfstand und Aufwand

Die identischen 253 Tests liefen in getrennten Testprofilen unter macOS vollständig und ohne Auslassungen. Python 3.13.16 benötigte 439,821 Sekunden, Python 3.9.6 benötigte 540,752 Sekunden. Die Laufzeiten überlappen sich. Der [Ergebnisbeleg](../../.aios/belege/schritt-3/tests.txt) verweist auf die [einzelnen Tests](../../.aios/belege/schritt-3/tests.tsv) und die [SHA-256-Liste](../../.aios/belege/schritt-3/pruefstand.tsv). Dieselben Prüfungen liefen mit denselben Quellbytes. Die [Fehler und Nacharbeit](../../.aios/belege/schritt-3/korrekturen.md) sind getrennt dokumentiert.

Der erste Git-Abgleich begann gegen 00:13 Uhr Berliner Zeit. Die Aufnahme der produktiven Ablage vor der ersten Änderung stammt von 00:16:39 Uhr. Bis zur Zusammenstellung der lokalen Prüfbelege um 02:25 Uhr vergingen rund 132 Minuten einschließlich der Rückfragen und Nacharbeit. Für die Codex-Sitzung und die Prüfer liegen keine verlässlichen Verbrauchs- oder Kostenangaben vor.

Den letzten vollständigen [Bug-Scan](../../.aios/belege/schritt-3/bug-scan.md) und das getrennte [Code-Review](../../.aios/belege/schritt-3/code-review.md) führten zwei neue Codex-Prüfer am selben Stand aus. Sie prüften lesend und unabhängig voneinander. Die Berichte nennen ihre Befunde und Prüfgrenzen. Beide Prüfer fanden keinen neuen belegten blockierenden oder wichtigen Fehler. Die bekannte Lücke bei einem Austausch der Sperrdatei ist davon ausgenommen. Die Hauptsession hat die ausgeführten Tests mit dem aktuellen Dateistand abgeglichen. Der lokale Scan mit `gitleaks --redact` meldete im Kern-Arbeitsbaum, in den 41 vom Ausgangscommit erreichbaren Commits des Kerns und im übernommenen Archiv keinen Treffer. Das ist keine Garantie für die Abwesenheit sensibler Inhalte.

## Bei Bedarf nachstellen

Vom Wurzelordner des vollständigen Kern-Checkouts aus den ersten Befehl für die gesamte Prüfung verwenden. Die weiteren Aufrufe wiederholen einzelne Fälle und die beiden ausführlichen Prüfungen zum Abbruch. Der Testaufruf stellt eigene, vorübergehende Profile her. Er braucht weder persönliche Konfiguration noch Schlüssel.

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh hard_exit_after_publication
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh foreign_file_after_capture
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh interrupted_update
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh real_legacy_uninstall
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh ProjectBoundary
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh verified_bytes
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh setup_blocks_indirect
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh contribution_change
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh provider_install_and_removal
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh same_incomplete
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh test_staging
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --abbruchmatrix
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --ruecknahmematrix
```

Erwartet wird jeweils `OK` mit mindestens einem ausgeführten Test. Die optionale [Abbruchmatrix](../../tests/abbruchmatrix.py) zählt die tatsächlich ausgeführten exklusiven Verschiebungen in einem kleinen Testpaket. Pro Position erzeugt sie ein neues Profil, beendet den ausführenden Prozess unmittelbar nach der Verschiebung, prüft die Fortsetzung und vergleicht nach Rücknahme Dateien, Rechte, Linkziele, Objektkennungen und Register mit dem Ausgangszustand. Mit `--ruecknahmematrix` beginnt der Versuch nach einem vollständig ausgeführten Vorgang und unterbricht die anschließende Rücknahme. Eine einfache Fortsetzung muss dann den Rückweg beibehalten, den Status `rolled_back` erreichen und denselben Vergleich mit dem ursprünglichen Stand bestehen. Der Abbruch mit Rückgabewert 73 ist Teil der Testanordnung. Bei einem Konflikt muss der aufgerufene Installer mit 1 stoppen und der Test den unveränderten Stand bestätigen. Für den normalen Betrieb im isolierten Profil enthält die [Anleitung](../../docs/installer.md) Vorschau, Bestätigung, Status, Sicherung und Rücknahme mit einem vollständigen kleinen Modulbeispiel. Ein weiterer Versuch durch Axel ist für den Nachweis der Dateifunktionen nicht erforderlich.

## Umfang und technische Entscheidungen

Maßgeblich sind [PRD, Abschnitt 14](../../docs/PRD.md#erster-nachtlauf-für-schritt-3), [Zielstruktur, Abschnitt 8](../../docs/zielstruktur.md#8-eingaben-für-schritt-3), [Plan](../../.aios/PLAN.md) und [Contract](../../.aios/contracts/schritt-3.md). Ausgangsstand war `48dc0d002724b85aee7cb9f2d4af82353fd9ef47` auf `umbau/aios-coding`. Die lokale Vorarbeit an PRD, Plan und Notizen ist im Stand enthalten. Axels Freigabezeile vom 12.12.2026 blieb bytegleich. Die einzige Änderung am vorgefundenen PRD betrifft den Pfad zur Projektvorlage in Abschnitt 8.

| Arbeitsbereich | Ergebnis | Prüfung |
| --- | --- | --- |
| REQ-01 | [Kern](../../module/kern/modul.json) unter `module/kern`, Version `0.3.0-dev` aus dem Vertrag. Je 20 Skills. Sprache und Herkunft je Modul im Manifest. | [Kernvertrag](../../tests/test_core_contract.py), [Bau](../../tests/test_build_package.py) |
| REQ-02 | [Vollständiges Schema](../../scripts/mapping/modul.schema.json), getrennte Zuordnungen für Hosts und Clients, [Fähigkeiten](../../module/kern/capabilities.json), Abhängigkeiten, Sprachabgleich, Lizenzen und Kontextgrenzen. | [Auswahl und Grenzfälle](../../tests/test_module_selection.py) |
| REQ-03 | Der Kern und jedes weitere Modul haben in der Runtime einen eigenen Ordner `modules/<id>`. Das Register weist Pfade und Aufrufnamen zu. Die Skills sind bytegleich verknüpft. Die Agentenformate werden ausschließlich mit Testdaten geprüft. | [Installation und Vorschau](../../tests/test_module_lifecycle.py), [Agentenformate](../../tests/test_module_selection.py) |
| REQ-04 | Nur eigene unveränderte Ziele wechseln. Abweichende Clientordner dürfen weder Programmier- noch Kundenprojekte berühren. | [Altstand 0.1.7](../../tests/test_update_compatibility.py), [Altstand 0.2.0](../../tests/test_legacy020.py), [Eigentum](../../tests/test_package_inventory.py) |
| REQ-05 | Entfernung anhand des geprüften Registers funktioniert auch bei nicht erreichbarer Zusatzquelle. Ein neuer, geänderter oder entfallender Beitrag hebt die Freigaben des beitragenden Moduls auf. Die Rücknahme stellt sie wieder her. Einrichtung und Aktivierungen sind einzeln bestätigt. | [Modullebenslauf](../../tests/test_module_lifecycle.py), [Erweiterungen und Einrichtung](../../tests/test_module_selection.py) |
| REQ-06, REQ-07 | Das [Journal](../../scripts/transaction.py) bindet vor dem ersten Eingriff alte und neue Objekte. [Ordner](../../scripts/directory_moves.py) werden ebenfalls vorab vorbereitet. Ein Prozesswechsel braucht keinen alten Gesprächsstand oder unveränderte Quellen. | [Harte Abbrüche, Rücknahme und fremde Änderungen](../../tests/test_recovery.py), [gleichzeitige Eingriffe](../../tests/test_package_inventory.py) |
| REQ-08 | Vorhandene Profildaten und die frühere Installationshistorie bleiben erhalten. Die fünf bestätigten Altfehler sind im [Korrekturprotokoll](../../.aios/belege/schritt-3/korrekturen.md) beschrieben. | [Deinstallation und erneute Installation](../../tests/test_legacy020.py), [Profiltransfer](../../tests/test_profile_transfer.py) |
| REQ-09 | Die in Schritt 2 erfassten Firmenbezüge sind in beiden Sprachen neutralisiert. Das persönliche Protokoll und drei Inventardateien sind privat archiviert. | [Quellenprüfung](../../tests/test_core_contract.py), [Archivvergleich](../../.aios/belege/schritt-3/archiv.txt) |

**Kern und Archiv.** Die sechs Konnektor-Skills unterscheiden fehlende optionale Verbindungen von einer zwingend benötigten Quelle. Für die Nachrichtensuche gibt es die [deutsche](../../module/kern/de/referenzen/nachrichtensuche.md) und [englische](../../module/kern/en/references/message-search.md) Referenz. Der neutrale PR-Review verwendet die vier festgelegten Stufen. Die bedingte Zeiterfassung läuft über `extensions/kern/timetracking/`. Der Renderer verlangt eine ausdrücklich gewählte Farbpalette. Die beiden Kurzfassungen von Humanizer enthalten die unveränderte MIT-Lizenz. Stand und Herkunft sind im Kernvertrag belegt.

Das private Ziel liegt auf `umbau/verteilung` in `aios-privat` unter `archiv/kern-48dc0d0/`. Ausgangspunkt dort war `6c4d0090ad1859b1ba79cbde158e3c99f9cb49b0`. Alle vier Übernahmen mit zusammen 87.075 Bytes sind bytegleich. Die deutsche README enthält die 19 bisherigen Skillzeilen unverändert und eine zusätzliche Zeile für Humanizer. Für den privaten Commit hat Axel nur das Archiv mit Herkunftsliste und die zugehörigen Arbeitsnotizen erlaubt. Beide Repos bleiben lokal. Frühere öffentliche Commits werden durch diesen Umzug nicht verändert.

## Abweichungen und Ausnahmen

Der Lauf bleibt bei Schritt 3. Axel hat zwei eng begrenzte Ausnahmen ausdrücklich bestätigt. Seine vorhandene Freigabezeile gilt in der persönlichen Satzform. Im privaten Repo ist zusätzlich zum Kern-Commit ausschließlich der lokale Archiv-Commit mit der Herkunftsliste und den beiden Arbeitsdateien erlaubt. Weder Freigabe noch PRD-Regeln wurden durch den Agenten umformuliert. Der in Abschnitt 8 aktualisierte Pfad war gesondert erlaubt. Die Agentenzuordnung bleibt absichtlich unbesetzt. Für die spätere native Funktionsprüfung reicht der synthetische Test allein nicht aus.

Die fünf bestätigten Altfehler betreffen Neuinstallation, Python 3.9, Projektwurzeln, Profiltransfer und Bereinigung. Frühere Journalstände und ungeklärte Arbeitsverzeichnisse können zusätzlichen Speicher belegen. Bei einem Konflikt nichts unter dem betreffenden Namen automatisch entfernen. [Sicherung und Rückweg](../../docs/installer.md#abbruch-konflikt-und-rücknahme) und [Grenzen des separaten Profiltransfers](../../docs/profiltransfer.md) sind dokumentiert.

Eine gesonderte Kontrollprobe mit einer künstlichen Datei außerhalb des Testordners bestätigte, dass macOS einen Schreibzugriff des Testprozesses dort verweigert. Für Vorher und Nachher gilt der [genaue Umfang der Messung](schritt-3/produktiv.md). Bei der produktiven Codex-Konfiguration ist ausschließlich eine neue Änderungszeit belegt. Zur Wahl stehen das Festhalten dieser Grenze oder eine spätere separate Ursachenklärung anhand ausdrücklich freigegebener Metadaten. Empfohlen ist, den Befund unverändert zu dokumentieren und keine Inhalte der Konfiguration auszulesen.

## Grenzen und Entscheidungen für den Morgen

| Thema | Wahl und Folge | Empfehlung |
| --- | --- | --- |
| Agenten | Die Zuordnung offenlassen sperrt Module mit Agenten. Eine spätere Freigabe muss die Felder und die konkrete Modellwahl je Client festlegen. Der synthetische Formattest belegt nur die Erzeugung und den unveränderten Text. | Die Sperre beibehalten, bis Axel eine konkrete Tabelle vorab freigibt. Keine stillen Modellvorgaben übernehmen. |
| Betriebssystem | Der aktuelle Vertrag benennt Werkzeuge. Der Installer prüft sie über die Hostzuordnung. Ein eigenes Betriebssystemfeld könnte auch dann sperren, wenn das Werkzeug auf einem weiteren Host verfügbar ist. | Bei den Werkzeugen bleiben. Ein Betriebssystemfeld erst anhand eines konkreten, technisch zwingenden Falls entscheiden. |
| Unabhängige Zweitmeinung | Ohne gesonderte Freigabe bleibt der Zwischenstand lokal. Für eine Prüfung durch Anthropic wären die relevanten bereinigten Anforderungen, der geänderte Installer einschließlich Vertrag, Kern- und Teständerungen sowie anonymisierte Prüfergebnisse vorgesehen. Je nach Zugang können Nutzungskosten oder Kontingentverbrauch entstehen. | Zuerst Anbieter, Modell, genauen Umfang und Kostenrahmen mit Axel festlegen. Keine privaten Archivtexte, produktiven Konfigurationen, Zugangsdaten, Hash-Rohlisten oder Sitzungsverläufe weitergeben. Erst nach Freigabe übermitteln. |

Die Zuordnungen für macOS und Linux wurden mit Testdaten geprüft. Der lokale Docker-Zugang antwortete beim Abruf der vorhandenen Images nicht rechtzeitig. Es wurde kein Dienst gestartet und kein Image geladen. Einen Linux-Containerlauf und die native Clientabnahme verlangt Schritt 6. Für Schritt 3 sind nur Dateioperationen, Testeinrichtungen und Freigabezustände nachgewiesen. Weder echte Jobs noch Hooks, MCP-Server oder Modelle wurden durch den Installer gestartet.

Der bestätigte Einrichtungsbefehl startet direkt benannte Skripte mit den geprüften Bytes. Eine indirekte Python-Einrichtung über `-m` bleibt gesperrt, weil der spätere Import eine zwischenzeitlich ausgetauschte Datei auswählen könnte. Die [Anleitung](../../docs/installer.md#clients-und-freigaben) beschreibt die unterstützten Varianten.

Die Rücknahme gilt für die letzte Operation, ihre verwalteten Dateien und das Register. Sie setzt ein gemeinsames Dateisystem mit den benötigten atomaren Umbenennungen voraus. Sicherungen bleiben erhalten. Die Wiederaufnahme ist nach einem Prozessabbruch geprüft. Eine beliebige externe Nebenwirkung eines freigegebenen Einrichtungsbefehls oder ein Ausfall des Datenträgers ist davon nicht abgedeckt.

Die ergänzende statische Prüfung `ruff check --isolated --no-cache --select F,E9 scripts tests` meldete einen ungenutzten Import `copy` in `tests/test_check_register.py:1`. Die Datei ist gegenüber `48dc0d0` unverändert. Ohne diese Datei ergab dieselbe Prüfung keinen Befund. Dieser Hinweis war außerhalb des beauftragten Umbaus und blieb offen.

### Betriebssperre

Axel hat am 12.12.2026 nach der Übergabe entschieden, den Befund zu REQ-07 festzuhalten und die Korrektur zurückzustellen. Die [Dateisperre](../../scripts/package_inventory.py#L397) gilt für das geöffnete Dateiobjekt. Wird `betrieb.lock` während des Vorgangs ausgetauscht, kann ein zweiter Prozess die Ersatzdatei sperren. Die [Gegenprobe](../../.aios/belege/schritt-3/rot-pruefrunde-2.txt) belegt die gleichzeitige Sperrvergabe bereits in `48dc0d0`. Ein Verlust von Nutzdaten ist nicht belegt.

Die vorgeschlagene zusätzliche Sperre des geöffneten Zustandsverzeichnisses blockierte in einer separaten Probe den zweiten Zugriff. Sie wurde nicht eingebaut. Die früheren Prüfberichte geben den Stand vor Axels Entscheidung wieder.

## Freigabe und Rückfallweg

Ein fehlgeschlagener Testlauf sperrt den lokalen Commit und die Übergabe als geprüften Stand. Für einen späteren Merge müssen die relevanten Prüfungen am dann aktuellen Stand grün sein. Es gab in diesem Auftrag keinen Push, keinen Pull Request und keine Änderung an entfernten Branchregeln.

Bei einem Fehler im Testprofil zählt der letzte gesicherte Vorgang. Zuerst `recover.py --rollback` mit den ursprünglichen Profiloptionen ohne `--apply` ansehen. Nur einen konfliktfreien, geprüften Plan ausdrücklich bestätigen. Danach Register und Dateien mit dem vorherigen Stand abgleichen. Eine produktive Installation wurde nicht umgeschaltet. Dort ist kein Rückbau beauftragt.

## Was als Nächstes ansteht

Der erste Schritt der nächsten Session ist der lesende Abgleich von Git-Stand, PRD, Plan, Notizen und dieser Übergabe. Danach sind die offenen Entscheidungen und die gesondert freizugebende Zweitmeinung zu klären. Nur Axel nimmt Schritt 3 ab. Schritt 4 erfordert eine neue Hauptsession, seine eigene Freigabezeile und eine separate Startbestätigung.
