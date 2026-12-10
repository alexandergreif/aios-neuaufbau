# Plan: Umbau zum AIOS mit Modul AIOS Coding

Stand: 10.12.2026. Verbindliche Grundlage ist [docs/PRD.md](../docs/PRD.md). Innerhalb des PRD hat Abschnitt 14 Vorrang vor den Abschnitten 1 bis 13. Der frühere Plan zum AIOS-Neuaufbau bleibt auf `main` und in der Historie erhalten.

## Ziel

Das AIOS wird zu einem modularen KI-Betriebssystem für Claude Code und Codex. Spartan Forge geht als Modul AIOS Coding (Kennung `aios-coding`) im AIOS auf. Regelkern, Tests, Installer und Zuständigkeiten liegen zentral im AIOS. Einzelheiten stehen in den Abschnitten 1 bis 3 des PRD.

## Aktueller Stand

Schritt 1 (Bestand vergleichen) ist seit dem 07.12.2026 auf dem Branch `umbau/aios-coding` bearbeitet und wartet auf Axels Durchsicht. Die Ergebnisse liegen unter `pruefungen/umbau-aios-coding/`: [Inventar](../pruefungen/umbau-aios-coding/inventur.md), Dateiliste, Hash-Basis und [Übergabe](../pruefungen/umbau-aios-coding/schritt-1-uebergabe.md). Alles ist nur lokal committet, nichts ist gepusht.

Am 07.12.2026 hat Axel drei Fragen entschieden: `~/aios-extras` ist das private Erweiterungsrepo, die lokalen Codex-Fassungen werden verworfen, der Forge-Daemon wird vor Schritt 4 entladen. Für den Daemon ist das PRD geändert (Abschnitt 14, „Änderungen nach Schritt 1“). Am 10.12.2026 hat Axel die Zuordnungen entschieden, die zwei Verlaufseinträge bestätigt und die Sicherung von `~/aios-extras` freigegeben. Sie liegt seitdem im privaten Repo `alexandergreif/aios-extras`. Das Kern-Repo bleibt mit Absicht öffentlich. Ebenfalls am 10.12.2026 entschieden: `~/.claude/x.tsv` ist gelöscht, die Kennung in `inventar/uebersicht.md` bleibt stehen. Die [Einzelliste](../pruefungen/umbau-aios-coding/altes-repo-einzelliste.md) für 72 Dateien des alten Repos liegt mit Vorschlägen vor. Offen sind Axels Entscheidung zu dieser Liste, die Variante bei `lernvideo`, der Push von Commit `05efdea`, die Sicherung des alten `agentic-os`, das Anlegen von `aios-privat` und `aios-blockbrain` und die Frage, ob eine Organisations-Domain und zwei Organisationskennungen im privaten Sicherungsrepo `alexandergreif/aios-extras` bleiben. Der Stand je Frage steht in den Nachträgen der Übergabe (Abschnitte 7 bis 9).

## Schritte

Inhalt, Abnahme und Rückfallweg je Schritt stehen in Abschnitt 12 des PRD, Ergänzungen in Abschnitt 14.

| Schritt | Inhalt | Status |
| --- | --- | --- |
| 1 | Bestand vergleichen | bearbeitet, Durchsicht durch Axel offen |
| 2 | Allgemeinen Bestand auswählen | offen |
| 2b | Zielstruktur und Modulvertrag | offen |
| 3 | Installer in Testprofilen | offen |
| 4 | AIOS Coding übernehmen | offen, vorher Forge-Daemon entladen und deaktivieren |
| 5 | Persönliche und firmeninterne Module | offen |
| 6 | Clients auf dem Mac | offen |
| 7 | Kontrolliert umschalten | offen |
| 8 | VPS und OpenBot | offen |

## Freigaben

Einen Schritt gibt nur Axel frei. Format und Regeln der Freigabezeile stehen im PRD, Abschnitt 14, Absatz „Freigabe“. Der Agent schreibt diese Zeile nie selbst. Ohne sie beginnt kein Schritt.

- Schritt 1 per Startprompt beauftragt (07.12.2026).

Hier trägt Axel die Freigabezeilen ab Schritt 2 ein:

## Nächster Schritt

Axel sieht Inventar und Übergabe durch und beantwortet die noch offenen Fragen. Sie stehen im Inventar in Abschnitt 14 und in der Übergabe in Abschnitt 4, der Stand je Frage in den Nachträgen in Abschnitt 7 bis 9. Schritt 2 setzt laut PRD voraus, dass `aios-privat` und `aios-blockbrain` angelegt sind. Das tut Axel, oder er gibt das Anlegen ausdrücklich frei. Schritt 2 beginnt erst mit seiner Freigabezeile. Die nächste Session prüft zuerst die produktive Ablage gegen die Hash-Basis, der Aufruf steht in der Übergabe in Abschnitt 6.

## Grenzen

- Produktive Ablagen sind bis zur Freigabe von Schritt 7 gesperrt: `~/.claude`, `~/.codex`, `~/.agents`, AIOS-Profil und Runtime, `~/Library/LaunchAgents`, crontab.
- Dateien mit Zugangsdaten nur nach Pfad, Größe, Änderungszeit und Rechten erfassen.
- In allen Repos außer `aios-neuaufbau` nur `git status`, `git diff`, `git log` und `git ls-files`.
- Gebaut wird nur im Repo auf `umbau/aios-coding`. Kein Force-Push, keine geänderte Historie. Nach `main` nur per Pull Request mit Axels Freigabe.
- Gepusht wird erst nach Axels Durchsicht. Das Kern-Repo ist auf GitHub öffentlich (Stand 07.12.2026).
- Der Forge-Daemon wird vor Schritt 4 entladen und deaktiviert, durch Axel selbst oder auf seinen ausdrücklichen Auftrag. Ohne diesen Auftrag bleibt `~/Library/LaunchAgents` gesperrt.
- Offene Wahl oder mehrdeutiger Befund: Optionen mit Empfehlung vorlegen und warten.
