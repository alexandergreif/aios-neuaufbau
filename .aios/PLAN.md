# Plan: Umbau zum AIOS mit Modul AIOS Coding

Stand: 13.12.2026. Verbindliche Grundlage ist [docs/PRD.md](../docs/PRD.md). Innerhalb des PRD hat Abschnitt 14 Vorrang vor den Abschnitten 1 bis 13. Der frühere Plan zum AIOS-Neuaufbau bleibt auf `main` und in der Historie erhalten.

## Ziel

Das AIOS wird zu einem modularen KI-Betriebssystem für Claude Code und Codex. Spartan Forge geht als Modul AIOS Coding (Kennung `aios-coding`) im AIOS auf. Regelkern, Tests, Installer und Zuständigkeiten liegen zentral im AIOS. Einzelheiten stehen in den Abschnitten 1 bis 3 des PRD.

## Aktueller Stand

**Axel hat Schritt 6 am 13.12.2026 als Teilstand abgenommen.** Codex und Claude Code luden in getrennten Testprofilen Regeln und Skills selbst. Beide Sperren griffen mit den geprüften Werkzeugen. Die Antworten waren vorgegeben. Sieben Fehler bei offenen Entscheidungen sind behoben und getestet. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-6-uebergabe.md) hält die Grenzen fest. Für Schritt 7 ist nur die Vorbereitung beauftragt.

**Schritt 5 ist seit dem 13.12.2026 als Teilstand abgenommen.** Das neutrale Lernvideo bleibt Beta. Die Schutzprobe für den Videoablauf ist fehlgeschlagen. Die [Übergabe zu Schritt 5](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) dokumentiert die Ausnahmen. Es gibt keine produktive Freigabe.

Die Prüfung offener Entscheidungen in AIOS Coding wurde nach der Teilabnahme korrigiert. Alle 13 Lernkarten sind besprochen. Der [Testplan](../tests/verhalten/README.md) enthält die ausgewählten Gegenproben. Der technische Nachweis in beiden Clients liegt seit Schritt 6 vor. Der Nachweis mit echtem Modell steht aus.

### Frühere Prüfstände

Schritt 4 wurde am 12.12.2026 abgenommen. Ausgangsstand war `8a604f5` mit Axels persönlicher Ergänzung unter „Freigaben“. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-4-uebergabe.md) ordnet die [Abnahmebedingungen](contracts/schritt-4.md) den Ergebnissen zu. Der [Vergleich der produktiven Ablage](belege/schritt-4/produktiv.md) zeigt 319 unveränderte feste Einträge. In der beweglichen Gruppe wich die Claude-Pluginliste ab und bei mehreren Messungen fehlten die Namen zweier Codex-Begleitdateien.

### Abgeschlossener Installer

Der Installer liest [mehrzeilige und strukturierte Skill-Felder](../docs/installer.md#kopfzeilen-von-skills) in der Quelle. Die [Zusatzproben](belege/schritt-3/skill-kopfzeilen/zusatzproben.md) belegen den Übergang von `366cb6a`, den Erhalt der bisherigen Kern-Skills und den Schutz fremder Änderungen bei Abbruch und Rücknahme. Die [frühere Nacharbeit](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#was-die-unabhängigen-prüfungen-geändert-haben) löste die Sperre bei wiederhergestellten Dateien durch eine ausdrückliche Übernahme nach Prüfung und Sicherung.

Im isolierten Mac-Profil bestanden auf beiden Python-Versionen je [292 Tests](belege/schritt-3/skill-kopfzeilen/tests.txt). Dazu kamen [229 Abbruchfälle](belege/schritt-3/skill-kopfzeilen/matrizen.txt) mit Python 3.13. Der [Kurzbericht](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md) enthält die Ergebnisse und die Anleitung zum Nachstellen.

Der [Bug-Scan](belege/schritt-3/skill-kopfzeilen/bug-scan.md) und das getrennte [Code-Review](belege/schritt-3/skill-kopfzeilen/code-review.md) meldeten nach der Korrektur der Aufrufprüfung keinen neuen blockierenden Fehler. Beim [Schlussvergleich](../pruefungen/umbau-aios-coding/schritt-3/produktiv.md#skill-kopfzeilen-auf-dem-mac) wich nur die Claude-Pluginliste von der Ausgangsmessung der Erweiterung ab. Die Ursache bleibt offen.

Axel hat Schritt 3 am 12.12.2026 nach der Mac-Abnahme und dem [Linux-Vergleich](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#linux-vergleich-nach-der-abnahme) offiziell abgeschlossen. Derselbe Stand `38fa7cd` bestand auf beiden Systemen alle 292 regulären Tests und 229 Abbruchfälle. Die [ausdrückliche Freigabe für Schritt 4](../docs/PRD.md#abschluss-von-schritt-3-und-freigabe-für-schritt-4) ist im PRD dokumentiert.

Schritt 1 (Bestand vergleichen) ist auf dem Branch `umbau/aios-coding` bearbeitet. Axel hat ihn am 10.12.2026 im Gespräch abgenommen. Die Ergebnisse liegen unter `pruefungen/umbau-aios-coding/`: [Inventar](../pruefungen/umbau-aios-coding/inventur.md), Dateiliste, Hash-Basis und [Übergabe](../pruefungen/umbau-aios-coding/schritt-1-uebergabe.md). Der Umbau-Branch liegt seit dem 11.12.2026 auch auf GitHub, mit Axels Dauerfreigabe für diesen Branch.

Am 07.12.2026 hat Axel drei Fragen entschieden: `~/aios-extras` ist das private Erweiterungsrepo, die lokalen Codex-Fassungen werden verworfen, der Forge-Daemon wird vor Schritt 4 entladen. Für den Daemon ist das PRD geändert (Abschnitt 14, „Änderungen nach Schritt 1“). Am 10.12.2026 hat Axel die Zuordnungen entschieden, die zwei Verlaufseinträge bestätigt und die Sicherung von `~/aios-extras` freigegeben. Sie liegt seitdem im privaten Repo `alexandergreif/aios-extras`. Das Kern-Repo bleibt mit Absicht öffentlich. Ebenfalls am 10.12.2026 entschieden: `~/.claude/x.tsv` ist gelöscht, die Kennung in `inventar/uebersicht.md` bleibt stehen. Die [Einzelliste](../pruefungen/umbau-aios-coding/altes-repo-einzelliste.md) für 72 Dateien des alten Repos liegt mit Vorschlägen vor. Am 10.12.2026 mittags hat Axel auch diese Punkte entschieden. Die Liste ist bestätigt, der Pilot wird nicht weiter gepflegt, der Blockbrain-Stil von `lernvideo` geht nach C. Commit `05efdea` ist auf `main` gepusht, `aios-privat` und `aios-blockbrain` sind angelegt, das alte `agentic-os` liegt im privaten Repo `alexandergreif/agentic-os-archiv`. Die Organisations-Domain und die Kennungen bleiben im privaten Sicherungsrepo. Ein [Abgleich](../pruefungen/umbau-aios-coding/profil-abgleich.md) alter Kontextdateien mit dem Profil liegt vor. Der Stand je Frage steht in den Nachträgen der Übergabe (Abschnitte 7 bis 10), die Repos stehen in den Notizen unter „Repos im Überblick“.

Schritt 2 (Allgemeinen Bestand auswählen) ist am 10.12.2026 bearbeitet. Der Kern ist Datei für Datei auf Klasse A geprüft, Deutsch und Englisch haben denselben Umfang. Die vier Zeiterfassungs-Skills sind aus dem Kern entfernt, jede Sprache hat jetzt 19 Skills, die 179 Tests laufen fehlerfrei. Der Inhalt von `~/aios-extras` ist auf `~/aios-privat` (Klasse B) und `~/aios-blockbrain` (Klasse C) verteilt. Der Branch `umbau/verteilung` liegt in beiden Repos seit dem 10.12.2026 auf GitHub. Im Kern bleiben Stellen mit Firmenbezug, die ab Schritt 3 neutralisiert werden. Am 10.12.2026 abends hat Axel alle 13 Fragen der Übergabe beantwortet. Die Antworten stehen in den Notizen und in Abschnitt 8 der Übergabe.

## Schritte

Inhalt, Abnahme und Rückfallweg je Schritt stehen in Abschnitt 12 des PRD, Ergänzungen in Abschnitt 14. Die Tabelle zeigt den Stand am 13.12.2026. Für Freigaben gilt Axels persönlicher Eintrag unter [Freigaben](#freigaben).

| Schritt | Inhalt | Status |
| --- | --- | --- |
| 1 | Bestand vergleichen | abgenommen von Axel am 10.12.2026 |
| 2 | Allgemeinen Bestand auswählen | bearbeitet am 10.12.2026. Axel hat am selben Tag die Freigabezeile für Schritt 2b eingetragen, die Hauptsession liest das als Abnahme |
| 2b | Zielstruktur und Modulvertrag | bearbeitet am 10.12.2026 und 11.12.2026 in derselben Hauptsession. Von Axel am 11.12.2026 im Dialog abgenommen, mit der Liste offener Punkte aus Abschnitt 13 der Coding-Ablage |
| 3 | Installer in Testprofilen | Am 12.12.2026 von Axel nach den Prüfungen auf macOS und Linux abgeschlossen. Die [Korrektur der Betriebssperre](../pruefungen/umbau-aios-coding/schritt-3-uebergabe.md#betriebssperre) bleibt zurückgestellt. |
| 4 | AIOS Coding übernehmen | Am 12.12.2026 abgenommen. Der Forge-Daemon ist entladen und deaktiviert. |
| 5 | Persönliche und firmeninterne Module | Am 13.12.2026 als Teilstand abgenommen. Die Videobefunde und das neutrale Lernvideo bleiben ausgenommen. |
| 6 | Clients auf dem Mac | Am 13.12.2026 als Teilstand abgenommen. Die [offenen Nachweise](#zurückgestellt-aus-schritt-6) bleiben erhalten. |
| 7 | Kontrolliert umschalten | [Vorbereitung](../pruefungen/umbau-aios-coding/schritt-7-vorbereitung.md) beauftragt. Freigabe und Startbestätigung fehlen. |
| 8 | VPS und OpenBot | offen |

## Freigaben

Einen Schritt gibt nur Axel frei. Format und Regeln der Freigabezeile stehen im PRD, Abschnitt 14, Absatz „Freigabe“. Der Agent schreibt diese Zeile nie selbst. Ohne sie beginnt kein Schritt.

- Schritt 1 per Startprompt beauftragt (07.12.2026), von Axel am 10.12.2026 im Gespräch abgenommen.

Hier trägt Axel die Freigabezeilen ab Schritt 2 ein:
Freigabe Schritt 2: Axel, 10.12.2026 wurde von Axel persönlich freigegeben.

Freigabe Schritt 2b: Axel hat das am 10.12.2026 persönlich freigegeben. 

Freigabe Schritt 3: Axel hat das am 12.12.2026 freigegeben.

Freigabe Schritt 4: Axel, 12.12.2026

## Nächster Schritt

**Schritt 7 vorbereiten.** Die [Checkliste für beide Macs](../pruefungen/umbau-aios-coding/schritt-7-vorbereitung.md) beginnt mit der offenen Frage, wie sich bei gemeinsamer Installation ein Client abschalten lässt, während der andere geschützt weiterläuft. Vor der Umschaltung den Rückweg und die Wiederherstellung aus der Sicherung tatsächlich nachweisen. Zuerst kommt das private MacBook, danach der Arbeits-Mac.

Die neue Codex-Hauptsitzung für Schritt 7 beginnt nur lesend. Erst nach Axels eigener Freigabezeile in diesem Plan und seiner separaten Bestätigung nach der Startmeldung darf sie Schritt 7 ausführen. Bis dahin bleiben Installationen, echte Profile, Jobs und Dienste unberührt. Die strategische Planung für OpenBot ist von der späteren Erprobung in Schritt 8 getrennt.

### Abnahme von Schritt 4

Die [sieben Festlegungen](belege/schritt-4/tests.md#sieben-vorgaben-der-zehnten-prüfung) sind mit Tests belegt. Beide [Clientläufe](belege/schritt-4/clients.md) und die [Wiederaufnahme](belege/schritt-4/wiederaufnahme.md) sind technisch nachgewiesen. Weitere Anbieteraufrufe sind nicht freigegeben. Die reguläre Codex-Freigabe über `/hooks` ist für Schritt 6 vorgemerkt. Für den Skill-Builder zählen laut Axel in Schritt 4 der Phasen-Skill und die Prüferquelle. Der zusätzliche Befehlsnachweis ist vor der Entfernung von Leonidas in Schritt 7 erforderlich und bleibt offen. Die automatische Gegenprüfung über eine andere Modellfamilie bleibt zurückgestellt.

| Kennung | Prüfbares Ziel |
| --- | --- |
| REQ-10 | Kern allein, optionales Modul in Deutsch und Englisch, Hinzufügen, Update, Konflikt und Entfernen |
| REQ-11 | Ein gemeinsamer Prüfer je Sprache, Skill-Builder, gleiche Texte, native Ladung und Modellübernahme |
| REQ-12 | Ausdrücklicher Start, sechs Phasen, Projektvorlage, Entscheidungen, Abhängigkeiten und Contracts |
| REQ-13 | Stand nach Git, Pfadklassen, Konfiguration, laufende und geänderte Testbefehle |
| REQ-14 | Fachlicher Rot-Beleg, Testname, Fehlerfälle und Schutz verankerter Belege |
| REQ-15 | Schreib- und Commit-Sperre mit Ausnahmen, Index, Wiederöffnung und Merge |
| REQ-16 | Zwei unabhängige Prüfungen, Aktualität, Übergabe je Kennung, Wiederaufnahme mit Sollvergleich |
| REQ-17 | Derselbe synthetische Auftrag über beide Clients, tatsächliche Reichweite der Hooks und Grenzen |

Der [Startauftrag](../pruefungen/umbau-aios-coding/schritt-4-startprompt.md) galt für Schritt 4. Pro isoliertem Profil nur ein schreibender Vorgang. Die Betriebssperre bleibt unverändert.

### Bisheriger Ablauf

Schritt 2 ist am 10.12.2026 bearbeitet. Die Ergebnisse stehen in [schritt-2-auswahl.md](../pruefungen/umbau-aios-coding/schritt-2-auswahl.md), die Übergabe mit Abweichungen, offenen Fragen und Risiken in [schritt-2-uebergabe.md](../pruefungen/umbau-aios-coding/schritt-2-uebergabe.md).

Axel hat die Fragen aus Abschnitt 4 der Übergabe beantwortet, der erste Push von `aios-privat` und `aios-blockbrain` ist erledigt, und die Freigabezeile für Schritt 2b steht oben unter „Freigaben“. Axel hat sie selbst eingetragen. Schritt 2b (Zielstruktur und Modulvertrag) läuft seit dem 10.12.2026 abends. Axel hat angewiesen, ihn nach einer Kontextverdichtung in derselben Hauptsession zu beginnen. Die Unterlagen sind gelesen, die Startmeldung ist gegeben, der Vergleich gegen die Hash-Basis zeigt keine Abweichung in den festen Dateien.

Schritt 2b ist am 10.12.2026 und 11.12.2026 bearbeitet. Die Entwürfe [zielstruktur.md](../docs/zielstruktur.md) und [coding-ablage.md](../docs/coding-ablage.md) liegen vor. Axel hat am 11.12.2026 acht Wahlen entschieden, sie sind eingearbeitet. Die Zweitmeinung von Codex hielt die Entwürfe für nicht abnahmefähig, ihre Befunde sind eingearbeitet oder offen benannt. Die Stilfrage zum bestehenden PRD ist seit Axels Antwort vom 11.12.2026 erledigt. Drei neu gestartete Opus-Agenten haben die Fassung und die Korrekturen danach geprüft. Stand, Abweichungen und offene Fragen stehen in der [Übergabe](../pruefungen/umbau-aios-coding/schritt-2b-uebergabe.md).

Axel hat die fünf Fragen der Übergabe am 11.12.2026 beantwortet. Das PRD ist danach an einer Stelle angeglichen und im Stil bereinigt. Codex hat die korrigierte Fassung nachgeprüft und sie erneut abgelehnt, mit drei neuen blockierenden, vier wichtigen und einem geringen Befund. Sechs sind eingearbeitet, einer teilweise, einer ist offen benannt. Drei neu gestartete Opus-Agenten haben die Einarbeitung danach nacheinander geprüft. Der Stand steht im Nachtrag der Übergabe, Abschnitt 11.

Axel hat am 11.12.2026 auch die zwei Fragen des Nachtrags beantwortet: Der Fingerprint bleibt wie im Entwurf, und Codex darf ohne Begrenzung als Prüfer eingesetzt werden.

Codex hat die Fassung am 11.12.2026 zum dritten Mal geprüft und erneut abgelehnt, mit drei blockierenden, fünf wichtigen und drei geringen Befunden. Zehn sind eingearbeitet, einer ist offen benannt. Der Stand steht in der Übergabe, Abschnitt 12.

Codex hat die Fassung am 11.12.2026 zum vierten Mal geprüft und erneut abgelehnt, mit drei blockierenden, drei wichtigen und einem geringen Befund. Sie betreffen fast alle den Rot-Beleg über mehrere Commits, den Merge und den Wechsel der Konfiguration. Sechs sind eingearbeitet, einer ist offen benannt. Der Stand steht in der Übergabe, Abschnitt 13.

Codex hat die Fassung am 11.12.2026 zum fünften Mal geprüft und erneut abgelehnt, mit drei blockierenden, zwei wichtigen und einem geringen Befund. Die Verankerung der Rot-Belege hat es bestätigt. Alle sechs Befunde sind eingearbeitet. Der Stand steht in der Übergabe, Abschnitt 14.

Codex hat die Fassung am 11.12.2026 zum sechsten Mal geprüft und erneut abgelehnt, mit drei blockierenden, zwei wichtigen und einem geringen Befund. Alle Befunde der fünften Prüfung nennt es geschlossen. Fünf der neuen sind eingearbeitet, einer ist offen benannt. Auf Empfehlung von Codex fasst die Coding-Ablage den Commit je Art jetzt an einer Stelle. Der Stand steht in der Übergabe, Abschnitt 15.

Codex hat die Fassung am 11.12.2026 zum siebten Mal geprüft und erneut abgelehnt, mit drei blockierenden, drei wichtigen und einem geringen Befund. Alle sind eingearbeitet. Der Stand steht in der Übergabe, Abschnitt 16.

Codex hat die Fassung am 11.12.2026 zum achten Mal geprüft und erneut abgelehnt, mit vier blockierenden, zwei wichtigen und einem geringen Befund. Alle Befunde der siebten Prüfung nennt es geschlossen. Alle neuen sind eingearbeitet. Zwei unbeteiligte Prüfagenten haben diese Korrekturen nacheinander eng nachgeprüft und bestätigt. Drei kleine Formulierungen aus der zweiten Nachprüfung sind nicht erneut geprüft. Der Stand steht in der Übergabe, Abschnitt 17.

Axel ist am 11.12.2026 nachmittags alle offenen Punkte im Dialog durchgegangen. Er hat Schritt 2b mit der Liste offener Punkte aus Abschnitt 13 der Coding-Ablage abgenommen. Seine Antworten sind eingearbeitet, geändert ist dabei eine Regel: Ein Commit, der kein Merge-Commit ist, schließt höchstens einen Schritt ab. Die Modelltabelle des PRD nennt jetzt die Dauerfreigabe für Codex. Der Forge-Daemon ist entladen und deaktiviert. Der Stand steht in der Übergabe, Abschnitt 18.

Codex hat die Fassung am 11.12.2026 zum neunten Mal geprüft, mit dem Urteil „Vor Schritt 4 zu klären“ und vier blockierenden, einem wichtigen und einem geringen Befund. Axels Abnahme bleibt bestehen. Die vier blockierenden Befunde hat Axel einzeln entschieden, alle sechs sind eingearbeitet. Der Stand steht in der Übergabe, Abschnitt 19.

Herkunft und Lizenzen sind am 11.12.2026 geklärt: `humanizer` stammt aus `blader/humanizer` (MIT), die zwölf Video-Skills aus `heygen-com/hyperframes` (Apache-2.0, Lizenztext liegt in `aios-privat`), `excalidraw-diagram` hat keine Lizenz und gilt als ungeklärt. Einzelheiten stehen in der Übergabe, Abschnitt 19.

Codex hat die Fassung am 11.12.2026 zum zehnten und letzten Mal geprüft, mit dem Urteil „Vor Schritt 4 zu klären“ und vier blockierenden, zwei wichtigen und zwei geringen Befunden. Axels Abnahme bleibt bestehen. Die Befunde sind nicht in den Regeltext eingearbeitet. Drei hat Axel als Vorgabe für Schritt 4 entschieden, vier stehen als Korrekturen daneben, einer ist in der Übergabe ergänzt. Der Stand steht in der Übergabe, Abschnitt 20.

Für den [Nachtlauf](../docs/PRD.md#erster-nachtlauf-für-schritt-3) gilt die [Arbeitsliste](../docs/zielstruktur.md#8-eingaben-für-schritt-3). Der Kern ist umgezogen. Die [isolierten Prüfungen](belege/schritt-3/tests.txt) sind unter Python 3.13.16 und 3.9.6 mit je 253 Tests grün. Die [Abbruchmatrix](belege/schritt-3/abbruchmatrix.txt) belegt 115 Unterbrechungen mit Fortsetzung und anschließender Rücknahme. Bei [114 weiteren Abbrüchen](belege/schritt-3/ruecknahmematrix.txt) während der Rücknahme blieb die Richtung erhalten. Die [Nacharbeit](belege/schritt-3/korrekturen.md) ist festgehalten. Zwei neue Codex-Prüfer haben den gesamten Stand einzeln im [Bug-Scan](belege/schritt-3/bug-scan.md) und im [Code-Review](belege/schritt-3/code-review.md) geprüft. Der [Hash-Vergleich](../pruefungen/umbau-aios-coding/schritt-3/produktiv.md) zeigt keine Änderung der 319 festen Einträge und getrennt ausgewiesene bewegliche Abweichungen. Die Abnahme erfolgte nach der Zweitmeinung und der Nacharbeit auf dem Mac.

### Schritt 3 im Testprofil

[Contract](contracts/schritt-3.md) und [Belege](belege/schritt-3/). Der Befehl `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh` führt `python3 -B -m unittest discover -s tests -v` in einer isolierten Quellkopie aus. Die Kennung im Python-Testnamen hat einen Unterstrich anstelle des Bindestrichs.

| Kennung | Abnahme |
| --- | --- |
| REQ-01 | Kernumzug, Version aus dem Vertrag, vollständige und sichere Quellen in beiden Sprachen |
| REQ-02 | Schema, Fähigkeiten, Lizenzen, Host, Voraussetzungen, strukturierte Skill-Felder und Kontextgrenzen |
| REQ-03 | Bestätigte Vorschau, mehrere Modulquellen, eindeutige Pfade und Befehle, deterministische Clientdateien und bytegleiche Skills |
| REQ-04 | Update einschließlich alter Verweise, Konfliktanzeige bei Ordnerwechsel, Schutz von Symlinks und fremden Änderungen |
| REQ-05 | Einzelne Module hinzufügen und entfernen, Abhängigkeiten und Erweiterungen prüfen, Aktivierungen trennen |
| REQ-06 | Abbruch und Fortsetzung im neuen Prozess mit überprüftem Journal |
| REQ-07 | Gesicherten Stand zurückholen, zwischenzeitliche Änderungen schützen, wiederhergestellte Dateien nach Abschluss einzeln bestätigen |
| REQ-08 | Neuinstallation nach belegter Deinstallation, privates Profil, Projekte und Ausgaben erhalten |
| REQ-09 | Firmenbezüge neutralisieren, Zeitvorschlag nur bei Beitrag, persönliche Unterlagen ins lokale Archiv |

Eine weitere Prüfrunde von Codex zur Coding-Ablage gibt es vor Schritt 4 nicht. Schritt 4 arbeitet die sieben Punkte aus der zehnten Prüfung vor dem Bau des betroffenen Teils ein, siehe Abschnitt 13 der Coding-Ablage. Die Quelle für `humanizer` ist neu gelesen und geprüft. Die gekürzten Fassungen enthalten die Originallizenz. Über `excalidraw-diagram` entscheidet Axel beim Modulschnitt in Schritt 5.

## Grenzen

- Produktive Ablagen sind bis zur Freigabe von Schritt 7 gesperrt: `~/.claude`, `~/.codex`, `~/.agents`, AIOS-Profil und Runtime, `~/Library/LaunchAgents`, crontab.
- Dateien mit Zugangsdaten nur nach Pfad, Größe, Änderungszeit und Rechten erfassen.
- In allen Repos außer `aios-neuaufbau` nur `git status`, `git diff`, `git log` und `git ls-files`. Ausgenommen sind seit dem 10.12.2026 die zwei neuen Repos `aios-privat` und `aios-blockbrain`. Für sie gelten laut PRD dieselben Git-Regeln wie für `aios-neuaufbau`.
- Gebaut wird nur im Repo auf `umbau/aios-coding`. Kein Force-Push, keine geänderte Historie. Nach `main` nur per Pull Request mit Axels Freigabe.
- Seit dem 11.12.2026 gilt Axels Dauerfreigabe für Pushes auf `umbau/verteilung` in `aios-privat` und `aios-blockbrain`, nie mit Force und nie auf `main`.
- Die Ausnahme für Schritt 6 ist beendet. Für Planung, Umsetzung und Prüfung gilt wieder [ausschließlich Codex](../docs/PRD.md#modelle-und-sessions-während-des-umbaus). Zwei frische, unbeteiligte Codex-Prüfer übernehmen Bug-Scan und Code-Review getrennt und nur lesend. Die Unterstützung und die Abnahmekriterien für beide Clients bleiben bestehen. Fehlende Nachweise sind offen auszuweisen.
- Das Kern-Repo ist auf GitHub öffentlich. Seit dem 11.12.2026 gilt Axels Dauerfreigabe für Pushes von `umbau/aios-coding` nach `origin`, nie mit Force und nie auf `main`. Die Prüfunterlagen sind damit öffentlich. Der Push von `05efdea` auf `main` am 10.12.2026 war eine einmalige Ausnahme auf Axels Auftrag.
- Der Forge-Daemon ist seit dem 11.12.2026 auf Axels ausdrücklichen Auftrag entladen und deaktiviert. Der Auftrag galt für diese eine Aktion. `~/Library/LaunchAgents` bleibt sonst gesperrt, auch der Rückweg braucht Axels Auftrag.
- Bei einer offenen Wahl oder einem mehrdeutigen Befund Optionen mit Empfehlung vorlegen und warten. Im ersten Nachtlauf von Schritt 3 dürfen unabhängige Arbeiten nach Abschnitt 14 des PRD weiterlaufen.

## Schritt 5 im isolierten Profil

**Aktualisierung vom 12.12.2026 nach der Startmeldung.** Axel hat den Start separat bestätigt. Die frühere Angabe zur ausstehenden Bestätigung beschreibt den Übergabestand. Maßgeblich ist die [Auswahl in Abschnitt 14](../docs/PRD.md#auswahl-für-schritt-5). Im Kern gilt der [Contract](contracts/REQ-18-module.md). Die privaten Repos führen die übrigen Contracts, Testdaten und Einzelbelege selbst.

| Kennung | Prüfbares Ziel |
| --- | --- |
| REQ-18 | Binäre Skillbeigaben erhalten, beschädigten Text sperren. Ereignisse und Statuszeilen gezielt freigeben, Konflikte und Rücknahme prüfen |
| REQ-19 | Zwölf Video-Skills gemeinsam mit Lizenzen und ohne zusätzlichen Server |
| REQ-20 | Neutrales Lernvideo mit lokalem Medienziel |
| REQ-21 | Sperre bei ungeklärter Lizenz bleibt wirksam |
| REQ-22 | Eigenständiger persönlicher Morgenlauf |
| REQ-23 | Signale und Statusanzeige unabhängig schalten |
| REQ-24 | Zeitvorschlag mit maschinellem Wochenvergleich und getrenntem Export |
| REQ-25 | Lesender Wissenszugriff und lokaler Rückfall |
| REQ-26 | Gemeinsames Design für Folien und Konzepte, Kern bleibt eigenständig |

Zuerst die Fehlerfälle belegen, dann die Module einzeln mit dem Installer prüfen. Nur synthetische Testprofile, ein Schreiber je Profil. Keine produktive Aktivierung. Die Hauptsitzung koordiniert Schlussprüfungen, Nachhervergleich und Abnahme.

**Stand der Eigenprüfung am 12.12.2026.** REQ-18 bis REQ-26 sind in den isolierten Zielen umgesetzt und getestet. Die [Übergabe im Entwurf](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) ordnet die Ergebnisse den einzelnen Kennungen zu und nennt die nicht ausgeführten Prüfungen. Die [Testliste des öffentlichen Repos](belege/schritt-5/tests.tsv) und die beiden privaten Listen liegen vor. Der Schritt bleibt in Arbeit. Als Nächstes koordiniert die Hauptsitzung den getrennten Bug-Scan und das Code-Review über alle drei aktuellen Arbeitsbäume, danach den Nachhervergleich und die Vorlage an Axel. Die Abnahme steht aus.

**Nachprüfung am 13.12.2026.** Die privaten Korrekturen zur [ersten Runde](belege/schritt-5/runde-1.md) und die erneute gemeinsame Installationsprobe liegen vor. Vor den beiden frischen, unabhängigen Prüfungen müssen die vollständigen Testläufe beendet und ihre Stände abgeglichen sein. Die Hauptsitzung koordiniert danach den getrennten Nachhervergleich, die lokalen Commits und die Abnahme. Keine produktive Aktivierung oder Arbeit am nächsten Schritt.

**Zweite Nachprüfung am 13.12.2026.** Der [öffentliche Stand](belege/schritt-5/runde-2/stand.tsv) der zweiten Prüfung blieb beim Lesen unverändert. Die vier Befunde betreffen die privaten Module. Axel bestätigte die beiden übernommenen Fehler. Die Korrekturen und ihre Tests bleiben in der jeweiligen Klasse. Danach werden alle sieben Module gemeinsam geprüft und beide unabhängigen Prüfungen am vollständigen Stand wiederholt. Keine produktive Aktivierung oder Abnahme.

**Vor der dritten unabhängigen Prüfung am 13.12.2026.** Die vier Korrekturen sind in den isolierten Zielen geprüft. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) ordnet die aktuellen Belege zu. Als Nächstes folgen die beiden getrennten Prüfungen des aktuellen Gesamtstands, anschließend der Vergleich der lokalen Prüflisten. Der produktive Nachhervergleich, die örtlichen Commits und die Abnahme bleiben der Hauptsitzung vorbehalten.

**Nach der dritten Prüfung am 13.12.2026.** Die Prüflisten vor und nach beiden Prüfungen sind bytegleich. Die fünf Befunde betreffen persönliche und firmeninterne Module. Die erforderliche Entscheidung liegt vor. Als Nächstes folgen die Fehlerproben, Korrekturen und die erneute gemeinsame Installation. Anschließend prüfen zwei unbeteiligte Codex-Kontexte den Gesamtstand. Produktivvergleich, Commits und Abnahme bleiben der Hauptsitzung vorbehalten.

**Zwischenstand am 13.12.2026.** Die [Gesamtläufe](belege/schritt-5/tests.md) und die gemeinsame Rücknahmeprobe sind abgeschlossen. Eine neue Diagnose aus der Durchsicht weiterer Aufrufstellen in einem persönlichen Modul wartet auf Axels Bestätigung in der Hauptsitzung. Nach der Entscheidung stehen die betroffenen Korrekturen, erneuten Testläufe und zwei frische unabhängige Prüfungen aus. Der produktive Vergleich, Commits und Abnahme bleiben der Hauptsitzung vorbehalten.

**Nach der Entscheidung vom 13.12.2026.** Die erneute gemeinsame Probe der sieben Module und alle Rücknahmen bestanden. Die abgesprochene Änderung in REQ-19 ist getestet. Eine getrennte Diagnose am installierten Ziel belegt einen weiteren unsicheren Schreibweg. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) ordnet die Belege zu. Vor dem Eingriff und der vierten unabhängigen Gesamtprüfung steht die Diagnoseentscheidung in der Hauptsitzung aus. Kein Produktivvergleich und keine Umschaltung.

**Fortsetzung am 13.12.2026.** Die Hauptsitzung stellt den zusätzlich belegten Fehler in REQ-19 ausdrücklich zurück. Die fehlgeschlagene Probe und die Einschränkung für den produktiven Einsatz bleiben in der [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) sichtbar. Es folgen die beiden unabhängigen Gesamtprüfungen einschließlich des Risikos. Keine Änderung der Schutzvorgaben. Der Nachhervergleich, zulässige lokale Commits und die Abnahme bleiben der Hauptsitzung vorbehalten.

**Nach der vierten Prüfung am 13.12.2026.** Die Zeitangabe in REQ-24 ist korrigiert und erneut am installierten Ziel geprüft. Die [gemeinsamen Proben](belege/schritt-5/tests.md) bestanden. Die zurückgestellten Videorisiken und die rote Schutzprobe bleiben offen. Als Nächstes folgen die fünfte vollständige Prüfung durch zwei neue Codex-Kontexte und der Vergleich der Prüflisten. Keine Produktivfreigabe und kein Commit.

**Nach der fünften unabhängigen Prüfung am 13.12.2026.** Der [Prüfbeleg](belege/schritt-5/runde-5.md) und die [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) ordnen alle neun Kennungen zu. Kein weiterer belegter Fehler. Die rote Schutzprobe in REQ-19 und zwei statische Risiken bleiben offen. In B fehlt die grüne Suite für einen Commit. Die Hauptsitzung koordiniert als Nächstes den Nachhervergleich, die zulässigen lokalen Commits und die Abnahme. Letzter abgenommener Schritt bleibt Schritt 4. Keine produktive Aktivierung und kein Beginn des nächsten Schritts.

**Schlussmessung vom 13.12.2026.** Der [direkte Vergleich](belege/schritt-5/produktiv.md) ist für den erreichten Teilstand abgeschlossen. Alle festen Einträge und die Zugangsmetadaten blieben gleich. Eine bewegliche Dateizeile änderte sich. Der offene Schutzfall in REQ-19 bleibt rot. Der [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) folgen die getrennte Beurteilung zulässiger lokaler Commits durch die Hauptsitzung und die Entscheidung über die Abnahme. Schritt 4 bleibt der letzte abgenommene Schritt.

**Vorlage zur Abnahme am 13.12.2026.** Axel hat die lokalen Commits in A und C beauftragt. Die Ursache der einzelnen beweglichen Abweichung bleibt offen. Der [Teilstand](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) wird mit dem offenen Schutzfall und zwei statischen Risiken in B vorgelegt. B bleibt vollständig außerhalb des Index. Die Entscheidung über die Abnahme steht aus. Schritt 4 bleibt der letzte abgenommene Schritt.

## 13.12.2026. Schritt 5 als Teilstand abgenommen

**Axel hat zuerst die gemeinsame Installation, Einzelentfernung und Rücknahme aller sieben Module im isolierten Profil und anschließend Schritt 5 mit den genannten Ausnahmen abgenommen.** Dieser Stand ersetzt die frühere Angabe zur ausstehenden Abnahme. [Umfang, Belege und offene Punkte](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) sind in der Übergabe zusammengefasst. Das neutrale Lernvideo bleibt Beta. Die zurückgestellten Videobefunde einschließlich der fehlgeschlagenen Schutzprobe bleiben offen. Es gibt keine produktive Freigabe.

Die lokalen Commits `b330361` in A und `508c116` in C halten den ursprünglichen Prüfstand fest. Der fachlich akzeptierte Textnachtrag in C wurde nur statisch geprüft. Bei der Abnahme waren er und die Abnahmedokumentation noch lokal. B bleibt ohne Commit zu Schritt 5.

**Stand bei der Teilabnahme von Schritt 5.** Damals endete der Auftrag vor Schritt 6. Für die spätere Wahl der Hauptsitzung und den Start gelten der [aktuelle nächste Schritt](#nächster-schritt) und [PRD §14](../docs/PRD.md#modelle-und-sessions-während-des-umbaus).

**Sicherungsauftrag vom 13.12.2026 nach der Teilabnahme.** Axel hat die Sicherung der Ergebnisse auf den bestehenden GitHub-Arbeitsbranches von A und C beauftragt. Der geprüfte Funktionsumfang in A bleibt unverändert. Die früheren lokalen Nachträge zu Schritt 4, die persönlichen Freigaben und der vorgefundene Startauftrag bleiben außerhalb dieses Commits. Die [Übergabe](../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) hält die Ausnahmen fest. Keine Freigabe für Schritt 6.

## 13.12.2026. Einzelkorrektur vor der Clientabnahme

Auf gesonderten Auftrag ist die Prüfung offener Entscheidungen in AIOS Coding korrigiert. Der [Vertrag](contracts/REQ-12-entscheidungsstatus.md) und die [Prüfbelege](belege/REQ-12-entscheidungsstatus.md) halten Verhalten, Grenzen und Rückweg fest. Die Korrektur ist nicht produktiv installiert. Vor einer Clientabnahme den ausgewählten Stand einschließlich der Korrektur neu prüfen. Die Freigabe und der Start von Schritt 6 bleiben offen.

**Für die spätere Clientabnahme ausgewählt.** Die [drei Gegenproben zur Ergebnisprüfung](../tests/verhalten/ergebnispruefung.md) liegen als Testdaten mit getrennten Sollwerten vor. Ihre Durchführung in beiden Clients steht aus. Schritt 6 bleibt ohne Startfreigabe.

**Lernkarten vom 13.12.2026.** Alle 13 Karten sind besprochen. Die [Entscheidungen](NOTIZEN.md) und der [Testplan](../tests/verhalten/README.md) halten fest, was übernommen oder zurückgestellt ist. Bei der späteren Clientabnahme im Beispielauftrag die Wiederaufnahme vor der Formatwahl und den Export mit vertauschten Zuständen prüfen. Die zusätzlichen OpenBot-Fälle gehören zu Schritt 8.

## 13.12.2026. Schritt 6 als Teilstand abgenommen

**Claude hat in T3 Code die Clientabnahme auf dem Mac geführt.** Grundlage war `4602f8650cf5471ec1c6ee78fd67cbde41381289`. Axel hatte die Freigabezeile selbst eingetragen und den Start im Gespräch bestätigt.

- [Clients](belege/schritt-6/clients.md): natives Laden und Hook-Durchsetzung in beiden Clients, Beispielauftrag mit Export der Wiederaufnahmestände und Rückweg im Testprofil, alles mit festen Antworten. Die Wiederaufnahme selbst einschließlich JSON-Antwort, Sollvergleich und Rückfrage steht aus.
- [Tests](belege/schritt-6/tests.md): 427 Tests auf dem Mac und im Linux-Container ohne `launchd`, je Python 3.13 und 3.9.
- [Nachtrag zu REQ-12](belege/REQ-12-entscheidungsstatus.md#nachtrag-aus-schritt-6-am-13122026) mit sieben nach bestätigter Diagnose behobenen Fehlern.
- [Prüfrunden](belege/schritt-6/pruefrunden.md): neun Runden mit je zwei neuen Codex-Prüfern. Nach der neunten hat Axel entschieden, hier abzuschließen. Sieben Randfälle der Prüfskripte bleiben benannte Grenzen.
- [Produktive Ablage](belege/schritt-6/produktiv.md): feste Einträge, Zugangsmetadaten und Git-Einträge unverändert, fünf bewegliche Abweichungen mit offener Ursache.

Bei der ersten Übergabe fehlte der Abschlusscommit. Danach hat Axel die Teilabnahme erklärt, die Sicherung auf dem bestehenden GitHub-Zweig beauftragt und die Auswahl der Prüfskripte der Hauptsitzung überlassen. Beide [Nachweiswerkzeuge](../pruefungen/umbau-aios-coding/schritt-6/README.md) gehören mit ihren bekannten Grenzen zum Teilstand. Eine produktive Umschaltung und ein OpenBot-Test sind nicht erfolgt.

### Zurückgestellt aus Schritt 6

Die Nummern aus der ersten Übergabe bleiben erhalten. Die Teilabnahme und der Auftrag zur Sicherung sind geklärt. Den Erfolg der Sicherung zeigt der Abgleich der Commit-Kennungen. Punkte 3 bis 10 bleiben offen, bis sie erledigt oder ausdrücklich gestrichen sind.

| Nr. | Punkt | Wann |
| ---: | --- | --- |
| 1 | Korrektur zu REQ-12, Belege, Übergabe, zugehörige Teile von Plan und Notizen sowie beide Prüfskripte auf `umbau/aios-coding` sichern | Beauftragt am 13.12.2026 |
| 2 | Schritt 6 als Teilstand abgenommen | Entschieden am 13.12.2026 |
| 3 | Hook-Freigabe in Codex über `/hooks` mit Gegenprobe. Ohne Freigabe sperren die Hooks in Codex nichts | Spätestens bei der Umschaltung in Schritt 7, auf jedem Mac |
| 4 | Rückweg bei gemeinsamer Installation beider Clients. Geprüft ist er nur mit je einem Client | Vor der Umschaltung in Schritt 7 |
| 5 | Verhaltensfälle mit echtem Modell und die Wiederaufnahme mit frischer Sitzung und Rückfrage | Auf dem zweiten Mac oder nach Axels Entscheidung |
| 6 | Commit ganz ohne Suite bei Claude Code, `NotebookEdit`, Normalbetrieb mit Berechtigungsabfragen | Bei Gelegenheit, spätestens vor der Abnahme des Umbaus |
| 7 | Rückweg der Prüferantwort bei Codex | Bei Gelegenheit |
| 8 | Drei Produktfragen: zählen Zeilen im Codeblock als Eintrag, Handbuchtabelle gegen Code bei erledigten wartenden Schritten, breitere Fehlerbehandlung der Übergabe | Axels Entscheidung |
| 9 | Sieben Randfälle der Prüfskripte härten oder so belassen | Axels Entscheidung |
| 10 | Aufräumen: Testordner unter `/private/tmp`, zwei lokale Docker-Abbilder, ein `__pycache__` unter `pruefungen/umbau-aios-coding/schritt-4` | Axels Entscheidung |

Einzelheiten zu jedem Punkt stehen in der [Übergabe zu Schritt 6](../pruefungen/umbau-aios-coding/schritt-6-uebergabe.md).
