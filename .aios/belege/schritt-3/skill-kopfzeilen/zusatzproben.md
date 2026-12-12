# Zusätzliche Mac-Proben für Skill-Kopfzeilen

Am 12.12.2026 auf macOS mit Python 3.13.16, Zeiten in Berlin. Alle sechs Proben liefen getrennt und außerhalb der regulären Suite. Bis zur Auswahl des Testaufrufs kam der unveränderte Aufbau von [testprofil.sh](../../../../pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) zum Einsatz. Im isolierten Prozess lief jeweils ein lokaler Python-Aufruf mit synthetischen Eingaben. Die drei Installationsproben verwendeten die Hilfen aus [test_restored_files.py](../../../../tests/test_restored_files.py) und [test_module_lifecycle.py](../../../../tests/test_module_lifecycle.py). Kein Clientstart, kein Netz, keine echten Zugänge. Die Auszüge geben die Ausgabe der Handproben wieder.

Der [Prüfstand](pruefstand.tsv) für die vollständigen Läufe hat die SHA-256-Summe `6b15e355c85233243d75369c050d3f5bd081780b6f7866188ca42cfeeeee76e1`. Die Zusatzproben liefen nach der Erfassung mit identischem Quellstand.

## REQ-01 bis REQ-03. Vorhandene Skills in beiden Sprachen

13:36:38 bis 13:36:38 Uhr. Die Probe vergleicht für alle 40 Sprachfassungen der Kern-Skills die Felder und den vollständigen Markdown-Rumpf der bisherigen [Einzeilenprüfung](../../../../scripts/client_mapping.py) mit der neuen Prüfung. Die berechneten Beschreibungen und die für die spätere Ladeprüfung vorgesehenen Rümpfe stimmen ebenfalls mit den bisherigen Inhalten überein. Kein Aufruf eines Modells oder Clients.

```text
Isolated profile. Only synthetic modules and local history.
REQ-01/02/03 de 20 core skill headers and bodies match previous parser and new loader inputs. 3275 description characters.
REQ-01/02/03 en 20 core skill headers and bodies match previous parser and new loader inputs. 3227 description characters.
```

## REQ-02. Erzeugte Beispiele und unabhängiger Vergleich

13:36:33 bis 13:36:34 Uhr. Der Zufallsgenerator `random.Random(366)` erzeugte mit `choices` je 0 bis 74 Zeichen für 25.000 Eingaben. Abwechselnd stand die Zeichenfolge nach `description` oder nach `metadata` unter einer festen gültigen Beschreibung. Enthalten waren Text, Leerraum, Zeilenumbrüche, Steuerzeichen, Anführungszeichen, Klammern und YAML-Sonderzeichen. Jede Eingabe musste entweder mit einem Vertragsfehler stoppen oder einen unveränderten Namen, eine nicht leere Beschreibung und den erwarteten Rumpf liefern. Die Probe prüft Robustheit. Sie entscheidet nicht, ob jede Eingabe gültiges YAML ist.

Im zweiten Teil wurden Beschreibungen mit `|`, `>`, `|+`, `>+`, `|-`, `>-`, `|2-` und `>+2` kombiniert. Die Eingaben hatten zwei oder vier Leerzeichen Einrückung, jeweils null bis zwei Leerzeilen im und am Ende des Texts und wahlweise zwei weitere Leerzeichen in einer Textzeile. Dazu kamen ein Kommentarzeichen im Text, eine Liste sowie ein verschachteltes Objekt. Für alle 288 Kombinationen stimmten die von der [Skill-Prüfung](../../../../scripts/skill_frontmatter.py) gelesenen Werte mit `Psych.safe_load` aus dem System-Ruby des Mac überein. Ruby wurde nur für diesen getrennten Vergleich gebraucht. Das ist kein Nachweis für beliebiges YAML oder die Auswertung durch die Clients.

```text
Isolated profile. Only synthetic modules and local history.
Mutations 1388 accepted 23612 rejected, no uncaught exceptions
Reference 288 structures compared to macOS Psych 0 differences
[]
```

## REQ-02. Pfad und Typ der Codex-Vorgabe

13:38:10 bis 13:38:11 Uhr. Ein zweiter Vergleich mit `Psych.safe_load` prüfte 400 künstliche Dokumente für `agents/openai.yaml`. Fünf Varianten für den Beginn der Datei wurden mit vier Schlüsselschreibweisen, vier Werten und fünf Strukturen kombiniert. Dazu gehörten Textblöcke, weitere Felder, eine Liste, eine zusätzliche Schachtelung, eine eingerückte und eine kompakte Zuordnung. Gezählt wurde nur ein echter Wahrheitswert auf dem direkten Pfad `policy.allow_implicit_invocation`.

Die [Aufrufprüfung](../../../../docs/installer.md#aufrufart-eines-skills) ergab in 30 Fällen einen erlaubten und in 30 Fällen einen gesperrten impliziten Aufruf. Sie wies die übrigen 340 Eingaben ab. In diesen 400 Fällen gab es keine Abweichung von der getrennten Auswertung.

```text
Isolated profile. Only synthetic modules and local history.
REQ-02: compared 400 policy documents with the strict Boolean path in macOS Psych.
Implicit 30 Manual 30 Rejected 340 No differences.
```

## REQ-03 bis REQ-07. Zwei Abbrüche mit strukturiertem Skill

13:36:41 bis 13:37:07 Uhr. Die [Abbruchhilfe](../../../../tests/test_recovery.py) beendet die Installation nach der Veröffentlichung der Codex-Regel. Nach der Fortsetzung bleibt das Dateiobjekt erhalten. Ein B-Modul mit `description: >-`, verschachtelten Metadaten und CRLF-Zeilenenden kommt hinzu. Beide Clientpfade liefern dieselben Bytes. Eine lokale Änderung der Regel sperrt Update und Übernahme. Nach separater Aufbewahrung, Wiederherstellung und bestätigter Übernahme lässt sich das Update auf einen Skill mit `description: |` und einer eingerückten Liste starten.

Die zweite Unterbrechung folgt nach der Verschiebung der älteren `SKILL.md` in die Sicherung. Eine am Ziel angelegte fremde Datei blockiert Fortsetzung, Übernahme und Rücknahme. Die verglichenen Dateien und Links bleiben bei jedem Versuch unverändert. Erst nach gesonderter Aufbewahrung der fremden Datei gelingt die Rücknahme. Danach stimmen Dateien, Rechte, Linkziele und Register mit dem Stand vor dem Update überein. Die übrigen technischen Belege sind ausgenommen. Nach Entfernung des Moduls stimmen die Prüfsummen über alle 64 verglichenen Kerneinträge überein. Beide separat gesicherten Änderungen sind erhalten.

```text
Isolated profile. Only synthetic modules and local history.
REQ-06: exit 73 when publishing Codex rule, resume retains its inode. Core 64 6e9b1473330514c76adf52149aa1ba20302c84ae62794531e440058ac8adc468
REQ-03: CRLF skill with folded description and nested metadata available unchanged on both paths.
REQ-04: changed rule blocks update and adoption. Explicit adoption after restoration retains new object.
REQ-07: exit 73 after capture. Foreign file blocks resume, rollback and adoption without changes. After preserving it separately, rollback restores files, links and inventory.
REQ-05: demo removed. Both edits kept separately. Core 64 6e9b1473330514c76adf52149aa1ba20302c84ae62794531e440058ac8adc468
Protected profile, projects, output and external skill unchanged.
```

## REQ-03, REQ-04, REQ-05, REQ-07, REQ-08. Übergang von 366cb6a

13:36:44 bis 13:37:06 Uhr. Die Probe installiert `scripts`, `module/kern` und `install.sh` aus einem lokalen Git-Archiv von `366cb6a` im Testprofil. Nur die Quellkopie von `scripts` und `module` wechselt danach zum neuen Stand. Die Statusabfragen der Quelle und der installierten Fassung melden `present`. Ein zusätzliches C-Modul mit Textblock und Metadaten lässt sich hinzufügen. Die Dateien unter beiden Clientpfaden stimmen mit der Quelle überein. Der neue Leser bleibt in der Quelle. In der Runtime kommt kein weiteres Skript hinzu. Nach der Rücknahme stimmen das Register und alle verglichenen Runtime-Dateien und Verknüpfungen mit dem alten Stand überein. Anschließend gelingt die Deinstallation.

```text
Isolated profile. Only synthetic modules and local history.
REQ-03/04/07: Install from 366cb6a, new source accepts previous register. Add C module with structured fields. Both client links match. Runtime status present, rollback returns original registry and files.
REQ-05/08: Uninstall after rollback OK.
Protected profile, projects, output and external skill unchanged.
```

## REQ-02, REQ-03 und REQ-05. Beispiel aus der Anleitung

13:36:47 bis 13:36:59 Uhr. Die Probe verwendet beide Codeblöcke aus der [zusätzlichen Testquelle](../../../../docs/installer.md#kleinste-zusätzliche-testquelle) mit den dortigen Zeilenenden. Das Modul wird in einer leeren Testinstallation ausgewählt. Die Vorschau belässt die verglichenen Dateien und Verknüpfungen unverändert. Beide Clientpfade liefern nach Bestätigung dieselben Bytes. Der Status aus der Runtime meldet vor und nach Entfernung des B-Moduls `present`. In den Installationsproben blieben Profil, Projekte, Ausgabe und fremder Test-Skill erhalten.

```text
Isolated profile. Only synthetic modules and local history.
Docs: preview unchanged, B skill byte identical via both clients, bundled status present before and after module removal.
Example: SHA-256 modul.json f9b80a3c5d9d2b6823488fc405b835413b08151e97c50ffcec3917a0234b2d86 SKILL.md 95af5527a25a165cbc686831a80d55ac177fde46d2cdf60fa0cfbb5fac25ee8e
```
