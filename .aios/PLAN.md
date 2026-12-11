# Plan: Umbau zum AIOS mit Modul AIOS Coding

Stand: 11.12.2026. Verbindliche Grundlage ist [docs/PRD.md](../docs/PRD.md). Innerhalb des PRD hat Abschnitt 14 Vorrang vor den Abschnitten 1 bis 13. Der frühere Plan zum AIOS-Neuaufbau bleibt auf `main` und in der Historie erhalten.

## Ziel

Das AIOS wird zu einem modularen KI-Betriebssystem für Claude Code und Codex. Spartan Forge geht als Modul AIOS Coding (Kennung `aios-coding`) im AIOS auf. Regelkern, Tests, Installer und Zuständigkeiten liegen zentral im AIOS. Einzelheiten stehen in den Abschnitten 1 bis 3 des PRD.

## Aktueller Stand

Schritt 1 (Bestand vergleichen) ist auf dem Branch `umbau/aios-coding` bearbeitet. Axel hat ihn am 10.12.2026 im Gespräch abgenommen. Die Ergebnisse liegen unter `pruefungen/umbau-aios-coding/`: [Inventar](../pruefungen/umbau-aios-coding/inventur.md), Dateiliste, Hash-Basis und [Übergabe](../pruefungen/umbau-aios-coding/schritt-1-uebergabe.md). Der Umbau-Branch liegt seit dem 11.12.2026 auch auf GitHub, mit Axels Dauerfreigabe für diesen Branch.

Am 07.12.2026 hat Axel drei Fragen entschieden: `~/aios-extras` ist das private Erweiterungsrepo, die lokalen Codex-Fassungen werden verworfen, der Forge-Daemon wird vor Schritt 4 entladen. Für den Daemon ist das PRD geändert (Abschnitt 14, „Änderungen nach Schritt 1“). Am 10.12.2026 hat Axel die Zuordnungen entschieden, die zwei Verlaufseinträge bestätigt und die Sicherung von `~/aios-extras` freigegeben. Sie liegt seitdem im privaten Repo `alexandergreif/aios-extras`. Das Kern-Repo bleibt mit Absicht öffentlich. Ebenfalls am 10.12.2026 entschieden: `~/.claude/x.tsv` ist gelöscht, die Kennung in `inventar/uebersicht.md` bleibt stehen. Die [Einzelliste](../pruefungen/umbau-aios-coding/altes-repo-einzelliste.md) für 72 Dateien des alten Repos liegt mit Vorschlägen vor. Am 10.12.2026 mittags hat Axel auch diese Punkte entschieden. Die Liste ist bestätigt, der Pilot wird nicht weiter gepflegt, der Blockbrain-Stil von `lernvideo` geht nach C. Commit `05efdea` ist auf `main` gepusht, `aios-privat` und `aios-blockbrain` sind angelegt, das alte `agentic-os` liegt im privaten Repo `alexandergreif/agentic-os-archiv`. Die Organisations-Domain und die Kennungen bleiben im privaten Sicherungsrepo. Ein [Abgleich](../pruefungen/umbau-aios-coding/profil-abgleich.md) alter Kontextdateien mit dem Profil liegt vor. Der Stand je Frage steht in den Nachträgen der Übergabe (Abschnitte 7 bis 10), die Repos stehen in den Notizen unter „Repos im Überblick“.

Schritt 2 (Allgemeinen Bestand auswählen) ist am 10.12.2026 bearbeitet. Der Kern ist Datei für Datei auf Klasse A geprüft, Deutsch und Englisch haben denselben Umfang. Die vier Zeiterfassungs-Skills sind aus dem Kern entfernt, jede Sprache hat jetzt 19 Skills, die 179 Tests laufen fehlerfrei. Der Inhalt von `~/aios-extras` ist auf `~/aios-privat` (Klasse B) und `~/aios-blockbrain` (Klasse C) verteilt. Der Branch `umbau/verteilung` liegt in beiden Repos seit dem 10.12.2026 auf GitHub. Im Kern bleiben Stellen mit Firmenbezug, die ab Schritt 3 neutralisiert werden. Am 10.12.2026 abends hat Axel alle 13 Fragen der Übergabe beantwortet. Die Antworten stehen in den Notizen und in Abschnitt 8 der Übergabe.

## Schritte

Inhalt, Abnahme und Rückfallweg je Schritt stehen in Abschnitt 12 des PRD, Ergänzungen in Abschnitt 14.

| Schritt | Inhalt | Status |
| --- | --- | --- |
| 1 | Bestand vergleichen | abgenommen von Axel am 10.12.2026 |
| 2 | Allgemeinen Bestand auswählen | bearbeitet am 10.12.2026. Axel hat am selben Tag die Freigabezeile für Schritt 2b eingetragen, die Hauptsession liest das als Abnahme |
| 2b | Zielstruktur und Modulvertrag | bearbeitet am 10.12.2026 und 11.12.2026 in derselben Hauptsession. Von Axel am 11.12.2026 im Dialog abgenommen, mit der Liste offener Punkte aus Abschnitt 13 der Coding-Ablage |
| 3 | Installer in Testprofilen | offen |
| 4 | AIOS Coding übernehmen | offen. Der Forge-Daemon ist seit dem 11.12.2026 entladen und deaktiviert. Vor dem Bau des betroffenen Teils arbeitet Schritt 4 die sieben Punkte aus der zehnten Prüfung durch Codex ein, siehe Abschnitt 13 der Coding-Ablage |
| 5 | Persönliche und firmeninterne Module | offen |
| 6 | Clients auf dem Mac | offen |
| 7 | Kontrolliert umschalten | offen |
| 8 | VPS und OpenBot | offen |

## Freigaben

Einen Schritt gibt nur Axel frei. Format und Regeln der Freigabezeile stehen im PRD, Abschnitt 14, Absatz „Freigabe“. Der Agent schreibt diese Zeile nie selbst. Ohne sie beginnt kein Schritt.

- Schritt 1 per Startprompt beauftragt (07.12.2026), von Axel am 10.12.2026 im Gespräch abgenommen.

Hier trägt Axel die Freigabezeilen ab Schritt 2 ein:
Freigabe Schritt 2: Axel, 10.12.2026 wurde von Axel persönlich freigegeben.

Freigabe Schritt 2b: Axel hat das am 10.12.2026 persönlich freigegeben. 

## Nächster Schritt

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

Nächste Arbeit: Schritt 3 beginnt in einer neuen Hauptsession, sobald Axel die Freigabezeile für Schritt 3 eingetragen hat. Eine weitere Prüfrunde von Codex zur Coding-Ablage gibt es vor Schritt 4 nicht. Schritt 4 arbeitet die sieben Punkte aus der zehnten Prüfung vor dem Bau des betroffenen Teils ein, siehe Abschnitt 13 der Coding-Ablage. Vor der Aufnahme von `humanizer` in den Kern wird der heutige Stand der Quelle neu gelesen und geprüft. Über `excalidraw-diagram` entscheidet Axel beim Modulschnitt in Schritt 5.

## Grenzen

- Produktive Ablagen sind bis zur Freigabe von Schritt 7 gesperrt: `~/.claude`, `~/.codex`, `~/.agents`, AIOS-Profil und Runtime, `~/Library/LaunchAgents`, crontab.
- Dateien mit Zugangsdaten nur nach Pfad, Größe, Änderungszeit und Rechten erfassen.
- In allen Repos außer `aios-neuaufbau` nur `git status`, `git diff`, `git log` und `git ls-files`. Ausgenommen sind seit dem 10.12.2026 die zwei neuen Repos `aios-privat` und `aios-blockbrain`. Für sie gelten laut PRD dieselben Git-Regeln wie für `aios-neuaufbau`.
- Gebaut wird nur im Repo auf `umbau/aios-coding`. Kein Force-Push, keine geänderte Historie. Nach `main` nur per Pull Request mit Axels Freigabe.
- Seit dem 11.12.2026 gilt Axels Dauerfreigabe für Pushes auf `umbau/verteilung` in `aios-privat` und `aios-blockbrain`, nie mit Force und nie auf `main`.
- Seit dem 11.12.2026 gilt Axels Dauerfreigabe für Codex als Prüfer der Arbeit der Hauptsession, ohne Begrenzung der Zahl der Aufträge. Codex prüft nur lesend.
- Das Kern-Repo ist auf GitHub öffentlich. Seit dem 11.12.2026 gilt Axels Dauerfreigabe für Pushes von `umbau/aios-coding` nach `origin`, nie mit Force und nie auf `main`. Die Prüfunterlagen sind damit öffentlich. Der Push von `05efdea` auf `main` am 10.12.2026 war eine einmalige Ausnahme auf Axels Auftrag.
- Der Forge-Daemon ist seit dem 11.12.2026 auf Axels ausdrücklichen Auftrag entladen und deaktiviert. Der Auftrag galt für diese eine Aktion. `~/Library/LaunchAgents` bleibt sonst gesperrt, auch der Rückweg braucht Axels Auftrag.
- Offene Wahl oder mehrdeutiger Befund: Optionen mit Empfehlung vorlegen und warten.
