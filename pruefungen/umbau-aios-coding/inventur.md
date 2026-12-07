# Inventur Schritt 1: Bestand auf dem Arbeits-Mac

Stand 07.12.2026. Grundlage ist `docs/PRD.md`, Abschnitt 12 (Schritt 1) und Abschnitt 14. Der Abgleich war rein lesend, mit einer Ausnahme, die in Abschnitt 13 steht. Ausgangspunkt ist die Inventur vom 22.10.2026 unter `pruefungen/umstieg-haupt-macbook/inventur.md`, dazu die `uebernahmeliste.md` im Wurzelordner des Repos. Dieses Dokument erfasst das Delta dazu und gliedert den Bestand nach Herkunft.

**Prüfhinweis.** Vier an der Erstellung unbeteiligte Prüfagenten haben nacheinander geprüft, jeder neu gestartet und mit Modell Opus und hohem Denkaufwand beauftragt. Der erste hat die erste Fassung gegen die Rohbefunde, die Beilagen und die harten Grenzen geprüft. Der zweite hat die überarbeitete Fassung vollständig geprüft. Der dritte hat die danach geänderten Stellen und die beiden Skripte nachgeprüft. Die Befunde aller drei sind eingearbeitet. Der vierte hat die zuletzt geänderten Stellen nachgeprüft und keinen Fehler gefunden. Auf seinen Hinweis wurden danach zwei Sätze präzisiert: einer in Abschnitt 12 bei den Grenzen der Hash-Basis (teilweise erfasste Ordner) und einer in Abschnitt 13 unter „Nicht geprüft“ (früheste Läufe). Diese zwei Sätze sind nicht erneut geprüft. Was nicht geprüft werden konnte, steht in Abschnitt 13.

**Hinweis zur Weitergabe.** Das Dokument enthält lokale Pfade und Bezüge zu Blockbrain. Kundennamen sind bewusst nicht aufgeführt, auch wo sie in Ordner- oder Dateinamen vorkommen. Gepusht wird erst nach Axels Durchsicht.

## 1. Kurzfassung

1. Die neue AIOS-Installation 0.2.0-dev ist unverändert. Alle 118 Einträge des Eigentumsstands sind vorhanden und hashgleich.
2. Die Reste von Spartan Forge sind vollständig installiert und werden weiter geladen: 14 Agenten und 9 Befehle in Claude Code, 14 lokale TOML-Fassungen in Codex.
3. Der Forge-Daemon läuft jeden Samstag um 08:00, zuletzt am 05.12.2026. Er schreibt dabei auch in 13 registrierte Projekt-Repos, davon 10 unter `~/PycharmProjects/BB Coding Projects`.
4. Die 13 lokal geänderten Forge-Dateien sind die 12 globalen Agenten und Leonidas. Geändert sind nur die Modell-ID und das Feld `effort`. Die Änderung stammt aus der Modellwahl des alten AIOS vom 23.09.2026. Der Anweisungstext ist bytegleich mit df6e151.
5. Der Agent mit zwei Schreibweisen ist `architect-review` gegen `architect-reviewer`. Beide Dateien tragen denselben Agentennamen, in beiden Clients.
6. Das alte AIOS liegt nur noch im Backup. Das Repo `theblockbrain/agentic-os` hat dort 7 ungepushte Commits und 9 offene Einträge. Der Symlink `~/aios` zeigt ins Leere.
7. Das Erweiterungsrepo `~/aios-extras` hat kein Remote. 9 Commits liegen nur auf einem lokalen Branch, 6 Dateien sind uncommittet geändert, 2 Ordner sind ungetrackt.
8. Die Regelkopie `~/AGENTS.md` ist eine fehlerhafte Kopie mit Textersetzung. Sie gehört nicht zur Installation und wird von Claude Code trotzdem als Projektregel geladen.
9. `cleanupPeriodDays` steht auf 365. In `~/.codex/sessions` sind 977 von 1405 Dateien älter als 30 Tage, 1285 Dateien sind komprimiert (`.jsonl.zst`). Die alten Zeitquellen (Zeit-Hooks, Workhours-Snapshot) laufen weiter.
10. In keinem geprüften Repo wurden Keys gefunden. In `aios-neuaufbau` steht aber seit dem 21.10.2026 eine kontoähnliche Kennung der claude.ai-Skillsynchronisierung in einer getrackten Datei, die bereits auf `origin/main` liegt. Ob das als Tenant-Angabe zählt, entscheidet Axel (Abschnitt 13).

## 2. Methode, Status und Beilagen

**Quellen des Abgleichs.**

| Bezug | Ort | Zweck |
| --- | --- | --- |
| Inventur vom 22.10.2026 | `pruefungen/umstieg-haupt-macbook/inventur.md` | Ausgangspunkt für das Delta |
| Spartan Forge df6e151 | temporärer Klon im Scratchpad der Sitzung | Vergleich der Forge-Dateien |
| Probebau des Pakets | temporärer Ordner im Scratchpad, gebaut aus Stand 1f1a898 | Vergleich der Runtime |
| Eigentumsstand | `~/aios-profile/zustand/bestand.json` | Vergleich der installierten Dateien und Links |
| Sicherung vom 22.10.2026 | `~/aios-backup-20261022` | Vergleich der Reste des alten AIOS |

`git diff --stat 18ad2e8 HEAD -- de en scripts tests install.sh` ist im Repo leer. Der Probebau aus 1f1a898 entspricht damit dem Installationsstand 18ad2e8.

**Status je Datei.**

| Status | Bedeutung |
| --- | --- |
| identisch | Bytegleich zur genannten Bezugsquelle, oder ein Link, dessen Ziel die unveränderte Quelle ist |
| verändert | Bezugsquelle bekannt, Inhalt weicht ab. Dazu zählen abgeleitete und veraltete Fassungen |
| fremd | Es gibt keine Bezugsquelle in einem Repo von AIOS, Forge oder Erweiterungsrepo. Das gilt für Drittanbieter, Client, eigene lokale Ergänzungen, Nutzerdaten, Betriebsdaten, lokal erzeugte Akten und Build-Ausgaben |
| ungeklärt | Herkunft oder Zuordnung nicht sicher bestimmt, oder ein Vergleich war nicht möglich |

Herkunft und Status sind zwei getrennte Angaben. Die Herkunft nennt, welches System eine Datei angelegt hat oder nutzt. Deshalb gibt es Zeilen mit Herkunft „neue AIOS-Installation“ oder „Erweiterungsrepo“ und Status fremd, etwa Nutzerdaten im Profil oder die Build-Ausgabe der MCP-Server.

**Beilagen in diesem Ordner.**

| Datei | Inhalt |
| --- | --- |
| `hash-basis.tsv` | Hash-Basis der produktiven Ablage, 883 Zeilen, siehe Abschnitt 12 |
| `hash_basis.py` | Erzeugt und vergleicht die Hash-Basis, rein lesend |
| `dateiliste.tsv` | Herkunft, Status und Beleg für jede der 758 Dateizeilen der Hash-Basis |
| `dateiliste.py` | Erzeugt die Dateiliste aus der Hash-Basis und den Bezugsquellen |

Die Dateiliste ist der Nachweis für die Abnahme „jede Datei als identisch, verändert, fremd oder ungeklärt erfasst“. Die Abschnitte 4 bis 9 fassen sie zusammen und ergänzen, was außerhalb der produktiven Ablage liegt.

**Zählung nach Herkunft und Status (Dateiliste).**

| Herkunft | identisch | verändert | fremd | ungeklärt | Summe |
| --- | --- | --- | --- | --- | --- |
| Altes AIOS | 85 | 0 | 1 | 0 | 86 |
| Neue AIOS-Installation | 120 | 1 | 10 | 0 | 131 |
| Spartan Forge | 9 | 30 | 0 | 3 | 42 |
| Erweiterungsrepo | 31 | 2 | 59 | 16 | 108 |
| Drittanbieter | 0 | 0 | 353 | 0 | 353 |
| Fremd | 0 | 0 | 38 | 0 | 38 |
| Summe | 245 | 33 | 461 | 19 | 758 |

Eine Zeile der Dateiliste ist eine Sammelzeile: `~/aios-profile/zustand/aktionen` mit 152 Dateien. Die Dateinamen dort können Personen- oder Kundenkürzel enthalten und stehen deshalb nicht einzeln in den Beilagen.

Die 19 ungeklärten Zeilen sind: `architect-review.md` und `architect-review.toml` (Abschnitt 6), das Forge-Manifest (Abschnitt 6), die beiden Links `youtube-wissen` und die 14 nicht versionierten Quelldateien in `skills/youtube-wissen/` und `tools/arbeitszeit-morgenlauf/` (Abschnitt 7).

## 3. Delta zur Inventur vom 22.10.2026

| Punkt | Stand 22.10.2026 | Stand 07.12.2026 |
| --- | --- | --- |
| `~/aios` | Symlink auf das Repo „Agentic OS“ | Symlink ins Leere, das Repo liegt im Backup |
| `~/aios/.env` | Rechte 644 (alter Befund 5) | nur noch im Backup, dort 600 |
| Runtime `~/aios-runtime` | alte Runtime 0.1.0 mit Plugin `aios@aios-local` | neue Runtime 0.2.0-dev, kein Plugin-Layout mehr |
| Plugin `aios@aios-local` | in beiden Clients aktiv | in beiden Clients abgeschaltet, Cache 0.1.0 und Marketplace-Verweis bestehen weiter |
| AIOS-Skills | 19 Symlinks des alten AIOS je Skillordner | 21 Links auf die neue Runtime je Skillordner |
| Erweiterungen | Skills teils als eigene Ordner, teils als Links ins alte Repo | 17 Links je Skillordner auf `~/aios-extras` |
| `~/.codex/skills/precommit-review` | vorhanden (alter Befund 4) | entfallen, liegt im Backup |
| Globale Regeldateien | generiert aus `~/.agent-rules`, 102 Zeilen | vom neuen Installer erzeugt, 37 Zeilen, in beiden Clients gleich |
| Botticelli-Abschnitt und Stilquelle | in den alten Regeldateien enthalten, Übernahme offen (alter Befund 6) | in den installierten Regeldateien nicht mehr enthalten, Übernahme weiter offen |
| `~/AGENTS.md` | nicht genannt | neu seit 06.11.2026 |
| launchd | `de.aios.retro`, `de.aios.modellreview` mit Zeitplan | beide deaktiviert und nicht geladen, Zielskripte fehlen |
| launchd | | neu: `de.aios.arbeitszeit-morgenlauf`, nicht geladen |
| MCP-Server `aios-knowledge` | startet aus `Agentic OS/mcp/knowledge` | verlegt, startet aus `~/aios-extras/mcp/knowledge` |
| MCP-Server in Claude Code | `context7` als Nutzer-Server verbunden | `context7` am 26.11.2026 entfernt. Neu oder damals nicht genannt: `aios-steuerweg`, `grafana`, `fde-mcp` |
| MCP-Server in Codex | Liste aus `codex mcp list`, darunter `context-mode`, `mcp-search`, `cua_repl`, `playwright`, `github`, `sentry`, `mcp`, `code-review`, `codex_app` | diese neun stehen nicht als eigener Eintrag in `config.toml`. Vermutlich kommen sie aus Plugins. Nicht vergleichbar, weil der Befehl nicht ausgeführt werden durfte. Neu in der Konfiguration: `aios-steuerweg`, `grafana`, `hostinger`, `fde-mcp` |
| Plugins in Codex | 23 Einträge, alle aktiv, darunter `code-review` | 25 Einträge. `code-review` nicht mehr eingetragen. Neu: `slack`, `plan`, `chrome-devtools-mcp` |
| Aus claude.ai synchronisierte Plugins | `engineering`, `productivity`, `cowork-plugin-management`, `enterprise-search` | dieselben vier, siehe Abschnitt 8 |
| claude-mem, datadog | in beiden Clients installiert | in Claude Code entfernt, in Codex weiter als aktiv eingetragen |
| `env` in `settings.json` | 5 Schlüssel | 2 Schlüssel |
| Unverändert | | 14 Forge-Agenten, 9 Forge-Befehle, 14 TOML-Agenten, Forge-Daemon, Zeit-Hooks, Workhours-Snapshot, `~/.agent-rules` |

## 4. Altes AIOS bzw. agentic-os

### Repo `theblockbrain/agentic-os`

`~/aios` ist ein Symlink auf `~/PycharmProjects/CodingChallanges/Agentic OS/aios`. Dieser Ordner existiert nicht mehr. Das Repo liegt zweimal im Backup:

| Punkt | Original | Kopie |
| --- | --- | --- |
| Pfad | `~/aios-backup-20261022/beiseitegelegt/agentic-os-ordner-20261023` | `~/aios-backup-20261022/agentic-os` |
| Remote | `https://github.com/theblockbrain/agentic-os.git` | gleich |
| Branch und HEAD | `main`, `ce052dd`, 7 Commits vor `origin/main` | gleich |
| Offene Einträge | 6 geändert, 3 ungetrackt | gleich |
| Unterschied | enthält zusätzlich `node_modules` und `__pycache__` | ohne diese Ordner |

Die 7 ungepushten Commits stammen alle vom 18.10.2026:

| Hash | Betreff |
| --- | --- |
| ce052dd | AIOS-Entscheidungen und lokale Git-Konsolidierung dokumentieren |
| d3573c3 | GPT-Prompting und Ishikawa-Prozessanalyse im AIOS integrieren |
| 49f00cf | Outlook-Inhaltstypen korrigieren und Workflow-Zugang dokumentieren |
| bf10b0b | Lernvideos um Markenstil und konfigurierbare Vertonung erweitern |
| b8a4158 | Retro-Importe belegt abgleichen und Wochenreview-Zählung berichtigen |
| 12f910c | AIOS-Plugin versioniert bereitstellen und Abnahmeprotokolle prüfen |
| 6740515 | Ablagevertrag mit Kundenregister und statischem Prüfer einführen |

Uncommittet geändert sind `.aios/NOTIZEN.md`, `.aios/PLAN.md`, `aios/context/about-business.md`, `aios/context/kunden-pfade.md`, `scripts/blockbrain_pilot.mjs` und `tests/blockbrain_pilot.test.mjs`. Ungetrackt sind `.aios/vorhaben/2026-10-18-github-fresh-install.md`, `aios/knowledge/atrio-umstellung.md` und `tmp/`.

Große, von Git ignorierte Bestände der Kopie (nicht geöffnet): `output/` (1195 Dateien, 226 MB), `.aios-knowledge/` (310 Dateien, 25,6 MB), `.aios-knowledge-backups/` (20 MB), `runtimes/blockbrain/` (13,3 MB, darin `.local` mit 253 Dateien), `aios/archives/` (11,4 MB), `aios/output/` (8 MB), `aios/.playwright-mcp/` (6,4 MB).

### Vorläufige Zuordnung des alten Repos

Das alte Repo ist ein Kandidat für Material der Klassen B und C. Die Zuordnung beruht auf Dateinamen und Skill-Köpfen.

| Bestandteil | Klasse | Begründung |
| --- | --- | --- |
| 13 Altskills (`aios-audit`, `tagesstart`, `terminvorbereitung`, `use-case-konzept`, `auftrag`, `goal-vorbereiten`, `gpt-prompting`, `aios-assistent`, `aios-wochenreview`, `aios-retro`, `aios-ishikawa-prozessanalyse`, `kundenunterlage`, `aios-skill-builder`) | A | Nachfolger liegen bereits im Kern |
| `zeiterfassung-vorbereiten`, `planhat-timetracking`, `planhat-wochenabschluss` | C | Modul Zeiterfassung laut PRD |
| `agentic-workflow-bauen` | C | Blockbrain Workflow-API, liegt auch in `~/aios-extras` |
| `blockbrain-slides` | C, unsicher | Blockbrain-Design, B wäre denkbar, liegt auch in `~/aios-extras` |
| `lernvideo` | B, Teile C | Medienablauf ist B, Markenstil und Logo sind C, liegt auch in `~/aios-extras` |
| `mcp/knowledge/` (34 Dateien) | C | Knowledge-MCP, Nachfolger in `~/aios-extras` |
| `runtimes/blockbrain/` (22 Dateien) | C | Blockbrain-Gateway, `.local` nicht geöffnet |
| `scripts/` (24), `tests/` (15) | gemischt | Plugin- und Ablageprüfung wären A, Blockbrain-Skripte C, Rest ungeklärt |
| `aios/` (32) | gemischt | Referenzen und Vorlagen teils A, persönlicher Kontext B, Geschäfts- und Kundenkontext C |
| `docs/` (36), `archiv/` (38), `nebenprojekte/` (1) | ungeklärt | Statusberichte, alte Reviews, Recherchen |
| `.aios/` (6), `install.sh`, `README.md` | ungeklärt | alte Plan- und Notizdateien, alter Installer |

### Reste in der produktiven Ablage

| Ort | Befund | Status |
| --- | --- | --- |
| `~/.claude/plugins/cache/aios-local/aios/0.1.0` | Cache des alten Plugins, 10 Dateien, 3 Skills (`auftrag`, `tagesstart`, `terminvorbereitung`) | identisch zur Sicherung |
| `~/.codex/plugins/cache/aios-local/aios/0.1.0` | derselbe Cache für Codex, 10 Dateien | identisch zur Sicherung |
| `~/.agent-rules/` | alter Regelkern mit `sync.py`, 59 Dateien: 11 Quell- und Zustandsdateien, 7 Sicherungsstände mit je 2 Dateien, die Modellwahl-Sicherung vom 23.09.2026 mit 33 Dateien und eine Kopie der Codex-Konfiguration | identisch zur Sicherung |
| `~/Library/LaunchAgents/de.aios.retro.plist` | Freitag 16:05, deaktiviert, nicht geladen, Zielskript fehlt | identisch zur Sicherung |
| `~/Library/LaunchAgents/de.aios.modellreview.plist` | stündlich und beim Laden, deaktiviert, nicht geladen, Zielskript fehlt | identisch zur Sicherung |
| `.trash/planhat-timetracking.vor-aios-20260927-planhat` und `planhat-wochenabschluss.vor-aios-20260927-planhat` | je eine `SKILL.md`, in beiden Skillordnern | identisch zur Sicherung |
| `~/.config/agentic-os/.env` | leere Zugangsdatei des alten AIOS, 0 B, 600, vom 18.09.2026, nicht geöffnet. Der Ordner enthält nur diese Datei | fremd |
| `~/.claude/projects` | Projektgedächtnis des alten Repos, nicht geöffnet | Sitzungsdaten, nicht Teil der Hash-Basis |

Zwei Dateien unter `~/.agent-rules/backups` sind Kopien der Codex-Konfiguration mit einem Header-Schlüssel. Sie gehen heute nur mit Metadaten in die Hash-Basis ein. Die Dateiliste vergleicht sie deshalb nur über die Größe, ihr Status „identisch“ beruht allein darauf. Frühere Läufe der Hash-Basis und der erste Prüfagent haben beide Dateien ganz gelesen, siehe Abschnitt 13.

### Modellwahl des alten AIOS vom 23.09.2026

Der Ordner `~/.agent-rules/backups/modellwahl-20260923T093240Z` enthält ein `manifest.json` mit 34 Einträgen und 32 Vorher-Kopien. Das Manifest nennt je Datei den Hash vorher und nachher. Betroffen waren: 14 Claude-Agenten, 14 Codex-TOML, `~/.claude/settings.json`, `~/.codex/config.toml`, drei Dateien des Regelkerns und eine Konfigurationsdatei des Modellchecks im alten Repo. Zwei der 34 Einträge haben keinen Vorher-Stand, weil die Modellwahl sie neu angelegt hat: `~/.agent-rules/modellwahl.md` und die Konfigurationsdatei des Modellchecks.

| Prüfung | Ergebnis |
| --- | --- |
| Vorher-Hash der Claude-Agenten gegen df6e151 | bei 13 von 14 gleich. Die Ausnahme ist `architect-review.md`, für die es keine Forge-Quelle gibt |
| Nachher-Hash der Claude-Agenten gegen heute | bei 14 von 14 gleich |
| Codex-TOML | alle 14 haben einen Vorher-Hash, sie existierten also schon vor dem 23.09.2026. Nachher-Hash bei 14 von 14 gleich dem heutigen Stand |

Damit ist belegt: Die 13 lokalen Änderungen an den Forge-Dateien und der heutige Stand der TOML-Dateien stammen aus dieser Modellwahl. Die Abbildung der Modelle steht in `~/.agent-rules/modellwahl.md`.

**Marketplace-Verweis.** Der Marketplace `aios-local` ist an drei Stellen eingetragen und zeigt überall auf `~/aios-runtime`: in `~/.claude/settings.json` unter `extraKnownMarketplaces`, in `~/.claude/plugins/known_marketplaces.json` und in `~/.codex/config.toml` unter `marketplaces`. Der Ordner enthält seit der Neuinstallation kein Plugin-Manifest mehr. Das Plugin `aios@aios-local` steht in beiden Clients auf `false`, ist in `installed_plugins.json` aber weiter als installiert geführt.

**Weitere Altlast.** `~/.codex/config.toml` führt unter `projects` noch den alten Pfad „…/CodingChallanges/Agentic OS“ und einen Testpfad unter `/private/tmp`.

### Backup-Ordner

`~/aios-backup-20261022` hat die Rechte 700 und enthält: `MANIFEST.tsv`, `README.md`, `agentic-os` (9099 Dateien, 430 MB), `beiseitegelegt` (11898 Dateien, 500 MB), `aios-knowledge-sicherung-20261023`, `agent-rules`, `aios-runtime` (alte Runtime 0.1.0, 15 Dateien), `claude-gedaechtnis`, `vor-neuinstallation-20261023`, `nach-schritt-6`, `trash-planhat`, `regeln`, `launchd`, `botticelli-lokal`, `codex-skills`, `skill-links`.

## 5. Neue AIOS-Installation

### Runtime und Eigentumsstand

| Punkt | Befund |
| --- | --- |
| `~/aios-runtime/paket.json` | Version 0.2.0-dev, Sprache `de`, 73 Dateieinträge mit SHA256, Datei vom 23.10.2026 16:13 |
| Dateien in der Runtime | 79: 73 laut Manifest, `paket.json`, dazu 3 `.DS_Store` und 2 `.pyc` als Fremddateien. Diese 5 Fremddateien lässt die Hash-Basis aus |
| `bestand.json` | `schema_version` 2, Status `installed`, Clients `claude-code` und `codex`, 118 Einträge: 74 `runtime_file`, 42 `client_link`, 2 `client_rule` |
| `installation.json` | `schema_version` 1, Version 0.2.0-dev, 118 angelegte Einträge |
| `operation.json` | fehlt, es gibt keinen offenen Vorgang |
| Prüfung aller 118 Einträge | 76 Dateien vorhanden und hashgleich, 42 Links mit hinterlegtem Ziel, keine Abweichung |
| Vergleich mit dem Probebau | alle 73 Manifest-Dateien bytegleich |
| `paket.json` gegen Probebau | weicht ab, weil der Probebau zwei `.DS_Store` aus dem Quellordner mitzählt. Kein Inhaltsunterschied. Gegen den Eigentumsstand ist die Datei hashgleich |

### Regeldateien

| Datei | Größe, Rechte, Zeit | Befund | Status |
| --- | --- | --- | --- |
| `~/.claude/CLAUDE.md` | 10129 B, 600, 23.10.2026 16:13 | vom Installer erzeugt, Kopf mit SHA256 von `kern.md`, absolute Links | identisch |
| `~/.codex/AGENTS.md` | 10129 B, 600, 23.10.2026 16:13 | gleicher Hash wie die Claude-Fassung | identisch |
| `~/aios-runtime/CLAUDE.md`, `AGENTS.md` | je 9864 B | Quellfassung, gleich dem Probebau | identisch |
| `~/AGENTS.md` | 10122 B, 644, 06.11.2026 19:21 | Regelkopie im Home-Verzeichnis, siehe unten | verändert |

**Regelkopie im Home-Verzeichnis.** `~/AGENTS.md` ist eine Kopie von `~/.codex/AGENTS.md`, in der „Claude“ blind durch „Codex“ ersetzt wurde. Dadurch stehen dort „in Codex und Codex“, „`AGENTS.md` und `AGENTS.md`“ und der Ordner `.Codex/`. Der Generiert-Kopf ist vorhanden, die Kopie unterscheidet sich nur in 2 Zeilen (Zeile 9 und 13). Die Datei steht weder in `bestand.json` noch in `installation.json`. `~` ist kein Git-Repo, eine `~/CLAUDE.md` gibt es nicht. Claude Code lädt die Datei als Projektregel für jede Arbeit unterhalb von `~`. In dieser Sitzung war sie zusätzlich zur globalen Regeldatei geladen.

### Skill-Links

Je 21 Symlinks in `~/.claude/skills` und `~/.agents/skills` zeigen auf `~/aios-runtime/allgemein/skills/<name>`. Alle Ziele existieren, alle Links stehen im Eigentumsstand, der Inhalt entspricht `de/skills`.

Die 21 Skills: `aios-audit`, `aufgabenassistenz`, `auftrag-vorbereiten`, `frontend-gestaltung`, `planhat-zeiterfassung`, `pr-review`, `precommit-review`, `prompt-berater`, `prozessanalyse`, `recherche`, `review-kommentare`, `skill-builder`, `system-retro`, `tagesstart`, `terminnachbereitung`, `terminvorbereitung`, `unterlagen`, `use-case-konzept`, `wochenplanung`, `wochenreview`, `zeiterfassung-vorbereiten`.

### AIOS-Skills, die laut Abschnitt 14 angepasst werden

Alle Skills sind in beiden Clients installiert und gleich der Quelle. Der Kopfteil enthält bei allen nur `name` und `description`. Jeder Skill hat `references/prueffaelle.md`, englisch `references/test-cases.md`.

| Skill deutsch | Skill englisch | Zeilen und Bytes de | Rolle laut PRD |
| --- | --- | --- | --- |
| `precommit-review` | `precommit-review` | 14, 1794 | wird Code-Review-Skill von Phase 5, bleibt im Kern |
| `pr-review` | `pr-review` | 16, 2721 | bleibt für eingehende Pull Requests, hat zusätzlich `references/allgemeiner-pr-review.md` |
| `wochenreview` | `weekly-review` | 14, 1744 | abgleichen und anpassen |
| `wochenplanung` | `weekly-planning` | 14, 1879 | abgleichen und anpassen |
| `system-retro` | `system-retro` | 14, 1647 | abgleichen und anpassen |
| `skill-builder` | `skill-builder` | 20, 2717 | abgleichen und anpassen, übernimmt die Aufgabe von Leonidas |
| `aios-audit` | `aios-audit` | 27, 2885 | nur angleichen |
| `zeiterfassung-vorbereiten` | `prepare-time-entries` | 14, 1850 | wandert in Schritt 2 nach Klasse C |
| `planhat-zeiterfassung` | `planhat-time-tracking` | 14, 2268 | wandert in Schritt 2 nach Klasse C |

Die englischen Namen sind nach Bedeutung und gleicher Zeilenzahl zugeordnet. Eine Namenstabelle gibt es im Repo nicht.

**Bug-Scan.** Im Kern gibt es keinen passenden vorhandenen Skill. Am nächsten liegen `precommit-review` und `pr-review`, beide sind Review-Skills. Nach der Regel im PRD wäre der Bug-Scan-Skill damit neu zu bauen.

**Feste Zählung 21.** Tests und Dokumente, die in Schritt 2 angepasst werden müssen: `tests/test_english_package.py:236`, `tests/test_update_compatibility.py:129` und `:139`, `README.md:3` und `:10`, `README.de.md:3` und `:28`, `docs/bestand/english-full-test.md:3`, `docs/bestand/english-pilot.md:63`, `docs/architektur-bilder/README.md:8` und `:25`, `docs/architektur-bilder/index.html:20`, `docs/praesentation/README.md:10`, `docs/praesentation/build_diagram.py` in den Zeilen 52, 64, 65, 77, 92, 104, 105, 116, 213 und 214. Dazu kommen die daraus erzeugten Zeichnungen: die Excalidraw-Dateien und PNGs unter `docs/praesentation/` und, soweit sie die Zahl zeigen, unter `docs/architektur-bilder/`. Nicht anzupassen sind `.aios/NOTIZEN.md:31` (Verlaufseintrag), `docs/PRD.md:373` (Abnahmetext) und die Prüfberichte unter `pruefungen/`.

**Bekannte Lücke im Installer.** `scripts/install.py` Zeile 71 bis 77 (`check_profile`) bricht ab, wenn `bestand.json`, `operation.json` oder `installation.json` schon im Zustandsordner liegen. Ein vorhandener Runtime-Ordner gilt in `scripts/install_plan.py` Zeile 126 bis 131 als Konflikt. Eine Neuinstallation mit vorhandenem Profil ist damit heute nicht möglich. Das ist Abnahmestoff für Schritt 3.

### Profil und Ausgabe

| Eintrag | Befund | Status |
| --- | --- | --- |
| `~/aios-profile/.env` | 92 B, 600, 23.10.2026, nicht geöffnet | fremd (Nutzerdaten) |
| `pfade.json`, `profil.md`, `projekte.md` | vom Installer angelegt, `pfade.json` und `projekte.md` am 29.11.2026 gepflegt | fremd (Nutzerdaten) |
| `wissen/` | 2 Dateien, später hinzugekommen | fremd (Nutzerdaten) |
| `arbeitszeit/` | 33 Dateien, Ausgabe und Testdaten des Arbeitszeit-Morgenlaufs aus dem Erweiterungsrepo | fremd, Herkunft Erweiterungsrepo |
| `zustand/bestand.json`, `installation.json`, `betrieb.lock` | Akten des Installers | fremd (lokal erzeugt) |
| `zustand/sicherungen/` | 2 Dateien, je 9480 B, vom Installer am 23.10.2026 gesicherte frühere Regeldateien. Welche Fassung der Regeln darin liegt, ist nicht bestimmt | identisch zur Profilsicherung vor der Neuinstallation |
| `zustand/aktionen/` | 152 Dateien: Ausführungsspur externer Schreibaktionen und Journal des Steuerweg-MCP | fremd (Betriebsdaten) |
| `~/aios-output` | 66 Einträge, 3340 Dateien, Arbeitsergebnisse | nicht Teil der Hash-Basis |

Der Eigentumsstand enthält keinen Eintrag im Profil. Alles dort gehört dem Nutzer.

## 6. Spartan Forge

### Checkout und Vergleichsbasis

Der lokale Checkout liegt unter `~/PycharmProjects/CodingChallanges/spartan-forge`, Remote `https://github.com/alexandergreif/spartan-forge.git`, Branch `main` auf df6e151, 0 voraus und 0 zurück, keine geänderten getrackten Dateien. Verglichen wurde gegen einen temporären Klon von df6e151.

Im Checkout liegen außerdem:

| Bestand | Befund |
| --- | --- |
| Lokale Branches | `fix/audit-p0-hardening` (1 Commit vor `origin/main`), `fix/audit-p0.5-p0.8-pipeline-leonidas` (auf df6e151) |
| Ungetrackt, nicht ignoriert | 8 Dateien: `.foundry/decay-archive.md` (1,3 MB), ein Workshop-Briefing unter `docs/`, 5 Analysen unter `docs/analysis/`, ein Master-Plan unter `docs/plans/` |
| Ignoriert | `.repos.conf` (14 registrierte Repos), `raw/` (8239 Dateien), `foundry-lessons.md` (6,8 MB), `playbooks/_drafts/` (19 Entwürfe, Namen mit Kundenbezug), `wiki/` (31 Dateien), `.foundry/` (Zustand des Daemons), `.claude/settings.local.json` |

### Zuordnung Quelle zu Ziel laut `sync.ts`

| Quelle in df6e151 | Ziel | Installiert |
| --- | --- | --- |
| `global-agents/*.md` (12) | `~/.claude/agents/` | ja, alle 12 |
| `.claude/agents/leonidas.md` | `~/.claude/agents/leonidas.md` | ja |
| `commands/*.md` (9) | `~/.claude/commands/` | ja, alle 9 |
| `agents/generic/**` (6 FDE-Rollen) | `<Projekt>/.claude/agents/` | in 13 registrierten Projekt-Repos, global nicht vorhanden |
| `templates/**`, `foundry-memory.md` | `<Projekt>/CLAUDE.md`, `tasks/`, `wiki/`, `foundry-memory.md` | in 13 registrierten Projekt-Repos |
| `templates/launchd/com.spartanforge.daemon.plist` | von Hand nach `~/Library/LaunchAgents/` | ja |

### Die 13 lokal geänderten Forge-Dateien

Alle 13 Änderungen haben dieselbe Form: Die Zeile `model:` trägt eine neue Modell-ID, dazu kommt `effort: high`. Der Anweisungstext ist in allen 13 Dateien bytegleich mit df6e151. Alle Dateien liegen in `~/.claude/agents/` und tragen die Zeit 23.09.2026 11:32. Geändert hat sie die Modellwahl des alten AIOS, siehe Abschnitt 4.

| Datei | Änderung | Verbesserung | Empfehlung |
| --- | --- | --- | --- |
| `architect-reviewer.md` | `claude-opus-4-6` auf `claude-opus-5-5`, `effort: high` | nein, Versionspflege | verwerfen, Spezialagent ist gestrichen |
| `archivist.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen, Gedächtnis und Wiki sind gestrichen |
| `backend-architect.md` | `claude-sonnet-4-6` auf `claude-opus-5-5`, `effort: high` | nein | verwerfen |
| `code-reviewer.md` | `claude-sonnet-4-6` auf `claude-opus-5-5`, `effort: high` | teilweise | Die Prüfung auf das stärkste Modell mit hohem Aufwand zu legen passt zum festen Reviewer-Agenten. Übernehmen als Kopffelder über die Mapping-Datei, nicht als feste ID im Text |
| `database-admin.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen |
| `expert-troubleshooter.md` | `claude-sonnet-4-6` auf `claude-opus-5-5`, `effort: high` | nein | verwerfen |
| `frontend-developer.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen |
| `leonidas.md` | `model: claude-sonnet-5` und `effort: high` neu eingefügt | nein | verwerfen, Leonidas ist gestrichen |
| `performance-engineer.md` | `claude-opus-4-6` auf `claude-opus-5-5`, `effort: high` | nein | verwerfen |
| `security-auditor.md` | `claude-opus-4-6` auf `claude-opus-5-5`, `effort: high` | nein, Versionspflege | verwerfen |
| `test-automator.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen |
| `typescript-pro.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen |
| `ui-ux-designer.md` | `claude-sonnet-4-6` auf `claude-sonnet-5`, `effort: high` | nein | verwerfen |

**Übergreifende Idee.** Feste Modell-IDs in 13 Dateien waren nach wenigen Monaten veraltet und mussten von einem eigenen Werkzeug nachgezogen werden. Für AIOS Coding folgt daraus: Modell und Aufwand stehen an genau einer Stelle im Mapping des Installers, und ein Test prüft die Kopfteile der Agenten gegen eine Liste erlaubter Werte.

Die Bewertung stammt von einem Opus-Subagenten. Die Form der Änderung wurde von der Hauptsession per Diff gegen df6e151 nachgeprüft.

### Befehle

Alle 9 Befehle in `~/.claude/commands/` sind bytegleich mit df6e151: `commit`, `distill`, `e2e`, `fde-workflow`, `leonidas`, `mcp-builder`, `repo-recon`, `review`, `wiki`. Sie tragen die Zeit 21.09.2026 17:27.

### Agent mit zwei Schreibweisen

| Datei | `name` im Kopf | Quelle |
| --- | --- | --- |
| `~/.claude/agents/architect-review.md` (2278 B) | `architect-reviewer` | keine in df6e151 und in keinem Forge-Commit, nicht im Manifest |
| `~/.claude/agents/architect-reviewer.md` (2873 B) | `architect-reviewer` | `global-agents/architect-reviewer.md` |
| `~/.codex/agents/architect-review.toml` (2295 B) | `architect-reviewer` | lokale Fassung der Datei ohne Quelle |
| `~/.codex/agents/architect-reviewer.toml` (2890 B) | `architect-reviewer` | lokale Fassung der Forge-Datei |

`architect-review.md` entspricht der ältesten Forge-Fassung (ba35208), aber ohne den Block „File Obligations“ und mit den lokalen Zeilen für Modell und Aufwand. Vermutlich ist die Datei ein Rest aus der Zeit vor der Forge-Historie. Das ist nicht belegt. Beide Clients sehen damit zwei Definitionen für denselben Namen. Welche gewinnt, ist nicht festgelegt. In dieser Sitzung führt Claude Code den Agenten `architect-reviewer` einmal in der Liste. `sync.ts uninstall` kennt die Datei nicht, sie bliebe bei einer Deinstallation liegen.

### Manifest

`~/.claude/.spartan-forge-manifest.json` (1665 B, 14.06.2026) enthält 22 Einträge mit SHA-1 des Dateiinhalts. Alle Werte passen gemeinsam nur zum Repo-Stand vom 23.05.2026. Gegen die heutigen Dateien stimmt nur `commands/distill.md`. Kein Commit der Forge-Historie enthält Code, der diese Datei schreibt. Die Herkunft des Manifests ist ungeklärt, als Beleg für den installierten Stand taugt es nicht.

### Lokale Codex-Fassungen

In `~/.codex/agents/` liegen 14 TOML-Dateien, alle mit Änderungszeit 23.09.2026 11:32, Rechte 600. Sie nutzen genau die Felder `model`, `model_reasoning_effort`, `name`, `description` und `developer_instructions`.

| Punkt | Befund |
| --- | --- |
| Quelle oder Generator | keiner im Repo. Weder Forge noch `aios-neuaufbau` enthalten einen TOML-Export. Im Stand df6e151 kommt das Wort „codex“ in keiner Datei vor |
| Entstehung | vor dem 23.09.2026, Werkzeug und Zeitpunkt sind nicht belegt. Am 23.09.2026 hat die Modellwahl des alten AIOS die Dateien zuletzt geändert und dabei die Modellfelder gesetzt |
| Text | bei 13 Dateien gleich dem Rumpf der Claude-Fassung |
| `leonidas.toml` | 3 Zeilen blind ersetzt: `CLAUDE.md` wurde `AGENTS.md`, Modellbeispiele wurden zu „Codex-opus-4-6“ |
| Modellabbildung | `claude-opus-5-5` wird `gpt-6-astra` mit `high`, `claude-sonnet-5` wird `gpt-6-sol` mit `medium`. Beide Modellnamen stehen in `~/.agent-rules/modellwahl.md` |
| Feld `tools` | kein Gegenstück. Die Lesebeschränkung der Prüfagenten geht in Codex verloren |

Die TOML-Dateien enthalten gegenüber den Claude-Fassungen keinen eigenen Inhalt. Als Material taugen nur die beobachtete Feldabbildung und die Modellmatrix, und beides ist laut PRD noch gegen die offizielle Dokumentation zu prüfen. Abschnitt 10 des PRD lässt die Entscheidung bis nach dem Bestandsabgleich offen, nach Abschnitt 14 trifft sie Axel. Die Empfehlung steht in Abschnitt 14, Punkt 13.

### Weitere Forge-Spuren

| Ort | Befund | Status |
| --- | --- | --- |
| `~/.claude/skills/mcp-builder.md` | lose Kopie einer älteren Fassung von `commands/mcp-builder.md` (246 gegen 267 Zeilen), wird nicht als Skill geladen | verändert |
| `~/.claude/skills/repo-recon.md` | lose Kopie einer älteren Fassung von `commands/repo-recon.md` (56 gegen 78 Zeilen) | verändert |
| `~/.agents/skills/source-command-distill/SKILL.md` | Inhalt von `commands/distill.md` plus 7 Zeilen Hülle | verändert |
| `~/Library/LaunchAgents/com.spartanforge.daemon.plist` | aus der Vorlage erzeugt, Pfade eingesetzt | verändert |
| MCP-Server `fde-mcp` | in beiden Clients eingetragen, HTTP, Blockbrain-interne Adresse | Konfigurationseintrag |

### Forge-Daemon

| Punkt | Befund |
| --- | --- |
| Job | `com.spartanforge.daemon`, plist vom 23.05.2026, geladen, nicht deaktiviert |
| Zeitplan | Samstag 08:00, kein Start beim Laden |
| Programm | `/opt/homebrew/bin/bun run sync.ts dream` im Forge-Checkout |
| Ablauf | fünfstufige Pipeline aus `daemon.ts`. Phase 2 ruft `syncRepo` für jedes Repo aus `.repos.conf` auf (`sync.ts` Zeile 934 bis 941). Danach folgen Aggregation, Destillation, Archiv veralteter Regeln und Playbook-Entwürfe. Der Daemon committet und pusht nicht |
| Schreibt im Checkout | `.foundry/` und `foundry-memory.md` |
| Schreibt in Projekt-Repos | je registriertem Repo: `.claude/agents/` wird aus `agents/generic/` überschrieben, `foundry-memory.md` wird neu kopiert, dazu ein Zeiger in `CLAUDE.md` und ein Eintrag in `.gitignore`. Der Ordner `.claude/resources/` wird angelegt, und wo es ein passendes Profil gibt, wird `repo-profile.md` dorthin kopiert (`sync.ts` Zeile 95 bis 102). Vorlagen für `CLAUDE.md`, `tasks/` und `wiki/` werden nur angelegt, wenn sie fehlen |
| Protokoll | `/tmp/spartan-forge-daemon.log` (8853 B) und `.err` (412 B), beide vom 05.12.2026 08:01 |
| Liest | laut Code auch `~/.claude-mem/claude-mem.db` |
| Letzter Lauf | 05.12.2026 08:01, Exit 0, 6 Läufe seit dem Laden |

**Betroffene Projekt-Repos.** `.repos.conf` führt 14 Einträge, 13 der Ordner existieren. 10 davon liegen unter `~/PycharmProjects/BB Coding Projects`. Alle 13 enthalten `.claude/agents/` (zusammen 95 Dateien), `.claude/resources/`, `foundry-memory.md`, `CLAUDE.md`, `tasks/` und `wiki/`. In einem Repo liegt zusätzlich `.claude/resources/repo-profile.md`. Die 13 Dateien `foundry-memory.md` tragen alle die Zeit 05.12.2026 08:00. Das Protokoll des letzten Laufs enthält 13 Zeilen zum Abgleich der Agenten. Der Daemon verändert diese Repos also jede Woche. Die Namen der Repos sind hier bewusst nicht aufgeführt. `aios-neuaufbau`, `aios-extras`, Runtime und Profil sind nicht registriert.

### Vorschlag für die Entfernliste in Schritt 7

Laut PRD werden Leonidas und Daemon nur erfasst, um sie später gezielt zu entfernen. Entfernt wird erst nach Axels Freigabe. Allgemein nutzbare Befehle wie `commit`, `review` und `e2e` werden laut PRD Abschnitt 10 vorher als Skill neu gefasst.

- `~/.claude/agents/leonidas.md`, `~/.claude/commands/leonidas.md`, `~/.codex/agents/leonidas.toml`
- `~/Library/LaunchAgents/com.spartanforge.daemon.plist` und der geladene Job
- `/tmp/spartan-forge-daemon.log` und `.err`, dazu der Zustand unter `.foundry/` im Forge-Checkout
- die übrigen 13 Agenten in `~/.claude/agents/`, die 8 weiteren Befehle, die 13 weiteren TOML-Dateien, das Manifest und die drei losen Kopien aus der Tabelle oben
- in den 13 Projekt-Repos: `.claude/agents/` mit den FDE-Rollen, `.claude/resources/` samt `repo-profile.md`, `foundry-memory.md`, der Zeiger in `CLAUDE.md` und der Eintrag in `.gitignore`. Ob `tasks/` und `wiki/` dort Projektinhalt geworden sind, ist je Repo zu entscheiden

### Tests als Anregung

Unter `tests/` liegen 10 Testdateien und 2 Fixtures. Die Zahl zehn im PRD stimmt.

| Datei | Verwendbar |
| --- | --- |
| `p0-hardening.test.ts` | teilweise: gemeinsames Statusvokabular zwischen Bug-Scan und Review, Schleifenzähler je Feature, Plan und Contract in Dateien, Lese-Agenten ohne Schreibwerkzeuge, `commit` ohne `git add .`, fremde Inhalte als Daten |
| `wiki-integration.test.ts` | nur als Muster: Idempotenz des Installers und „Uninstall erhält Nutzerdaten“ |
| `anti-drift-v03.test.ts` | nur als Muster: Zeilen- und Diff-Grenze |
| `aggregation-v03`, `daemon-v03`, `distillation-v03`, `extract-playbook-v03`, `foundation-v03`, `sync-injection-v03`, `usability-v03` | nein, gehören zu gestrichenen Teilen |

Keine Testdatei prüft direkt die Reihenfolge Contract vor Implementierung oder Tests vor Code.

## 7. Privates Erweiterungsrepo

### Hauptkandidat `~/aios-extras`

| Punkt | Befund |
| --- | --- |
| Remote | keiner |
| Branch | `persoenlich/steuerweg`, HEAD d19eb9b vom 24.11.2026, kein Upstream |
| Weiterer Branch | `main` auf c6e0dbf vom 23.10.2026 |
| Ungepushte Commits | alle, weil es kein Remote gibt. 9 Commits liegen nur auf `persoenlich/steuerweg` |
| Uncommittet geändert (6) | `.aios/NOTIZEN.md`, `.gitignore`, `README.md`, `skills/agentic-workflow-bauen/SKILL.md`, `skills/agentic-workflow-bauen/references/engine.md`, `skills/agentic-workflow-bauen/references/workflow-agent-prompts.md` |
| Ungetrackt (2 Ordner) | `skills/youtube-wissen/` (5 Dateien), `tools/arbeitszeit-morgenlauf/` (9 Dateien) |
| Getrackte Dateien | 563 |

Der gesamte Stand existiert nur auf diesem Mac. Vor Schritt 2 müssen die uncommitteten Änderungen und die ungetrackten Ordner gesichert sein.

### Inhalt und vorläufige Zuordnung zu B oder C

Die Tabelle deckt alle 563 getrackten und 14 ungetrackten Dateien ab. Wo die Zuordnung offen ist, steht eine Empfehlung dabei. Die Entscheidung trifft Axel.

| Pfad | Dateien | Klasse | Begründung |
| --- | --- | --- | --- |
| `mcp/steuerweg/` | 30 | C | Steuerweg in die Blockbrain-Umgebung |
| `mcp/knowledge/` | 36 | C | Knowledge-MCP mit Blockbrain-Anbindung. Enthält eine Evaluationsdatei, deren Name auf einen Kunden hindeutet, nicht geöffnet |
| `lib/bbapi/` | 6 | C | gemeinsamer Blockbrain-Client für Kundenskripte |
| `tools/route-audit/` | 16 | C | prüft Blockbrain-Routen |
| `referenzen/blockbrain-api.md` | 1 | C | Blockbrain-API |
| `docs/superpowers/` | 2 | C | Plan und Design des Steuerwegs |
| `skills/agentic-workflow-bauen/` | 12 | C | Blockbrain Agentic Workflows für Kunden, 3 Dateien uncommittet geändert |
| `skills/blockbrain-slides/` | 7 | C, unsicher | Blockbrain-Design und Logo, keine Kundendaten sichtbar. Empfehlung: C |
| 9 Ordner `skills/hyperframes*` | 278 | B | Medienabläufe, Fremdquelle `heygen-com/hyperframes` |
| `skills/media-use/`, `faceless-explainer/`, `general-video/` | 145 | B | Medienabläufe, gleiche Fremdquelle |
| `skills/HERKUNFT-video-skills.json` | 1 | B | Herkunftsnachweis der Video-Skills |
| `skills/excalidraw-diagram/` | 9 | B | allgemeines Diagrammwerkzeug aus Fremdquelle, Herkunft und Lizenz offen |
| `.gitleaksignore` | 1 | B | Ausnahme für den öffentlichen Telemetrieschlüssel in `media-use` |
| `skills/lernvideo/` | 15 | offen | Medienablauf (B) mit Blockbrain-Stil und Logo (C). Empfehlung: B, die Stilreferenz und die Marken-Dateien nach C |
| `skills/youtube-wissen/` (ungetrackt) | 5 | offen | nennt Blockbrain und FDE, hängt am Fremd-Checkout `.yt-transcript-cli`. Empfehlung: C, falls der Skill über den Knowledge-MCP in die Blockbrain-Wissensbasis schreibt, sonst B. Das ist nicht geprüft |
| `tools/arbeitszeit-morgenlauf/` (ungetrackt) | 9 | offen | laut README persönlicher Arbeitszeitnachweis, schreibt in kein Firmensystem. Empfehlung: B, getrennt vom Modul Zeiterfassung |
| `.aios/PLAN.md`, `.aios/NOTIZEN.md`, `README.md` | 3 | offen | beschreiben B und C gemischt. Empfehlung: nicht verteilen, je Repo neu schreiben, die alte Fassung bleibt in der Historie von `aios-extras` |
| `.gitignore` | 1 | beide | wird in beiden Repos gebraucht |

Summe getrackt: 110 Dateien Klasse C, 434 Dateien Klasse B, 19 Dateien offen.

**Nicht im Erweiterungsrepo.** Die Zeiterfassungs-Skills liegen nicht dort, sondern im Kern. Persönliche Hooks liegen ebenfalls nicht dort, sondern unter `~/.claude/scripts` (Abschnitt 9).

### Von Git ignorierte Bestände (nicht geöffnet)

| Ordner | Dateien, Größe, Rechte | Hinweis |
| --- | --- | --- |
| `.aios-knowledge/` | 91, 21 MB, 700 | Wissensdaten, darin `config.json` und `setup.json` |
| `.steuerweg/` | 249, 1,0 MB, 700 | Belege (155) und Nutzdaten (97) des Steuerwegs, dazu `config.json` |
| `.yt-transcript-cli/` | 1220, 19 MB | Fremd-Checkout mit eigenem `.git`, Quelle `krishnakanthb13/yt-transcript-cli` |
| `.superpowers/` | 640, 9,6 MB | Arbeitsstand eines Plugins |
| `mcp/*/node_modules` | je 56 MB | Abhängigkeiten |
| `mcp/knowledge/dist`, `mcp/steuerweg/dist` | 14 und 11 Dateien | Build-Ausgabe. Die laufenden MCP-Server starten von dort. Diese 25 Dateien stehen in der Hash-Basis |
| `skills/excalidraw-diagram/references/.venv` | 136 MB | Python-Umgebung |

### Verknüpfungen in die produktive Ablage

| Ort | Befund | Status |
| --- | --- | --- |
| `~/.claude/skills`, `~/.agents/skills` | je 17 Symlinks auf `~/aios-extras/skills/<name>`: `agentic-workflow-bauen`, `blockbrain-slides`, `excalidraw-diagram`, `faceless-explainer`, `general-video`, `hyperframes`, `hyperframes-animation`, `-audio`, `-cli`, `-core`, `-creative`, `-keyframes`, `-registry`, `-studio`, `lernvideo`, `media-use`, `youtube-wissen` | 15 identisch, `agentic-workflow-bauen` verändert, `youtube-wissen` ungeklärt |
| `~/.claude.json`, `~/.codex/config.toml` | MCP-Server `aios-knowledge` und `aios-steuerweg` starten `node` mit `~/aios-extras/mcp/<name>/dist/cli.js` | Konfigurationseintrag |
| dieselben Einträge | Argument `--env-file` zeigt auf `~/.config/aios/secrets.env`, der Steuerweg nutzt zusätzlich `~/aios-extras/.steuerweg/config.json` | nur Pfade gelesen |
| `~/Library/LaunchAgents/de.aios.arbeitszeit-morgenlauf.plist` | bytegleich mit der Vorlage in `tools/arbeitszeit-morgenlauf/` | identisch, Quelle nicht versioniert |
| `~/aios-profile/arbeitszeit/` | Ausgabeordner des Morgenlaufs, bisher nur Testdaten und `korrekturen.csv` | fremd |
| `~/aios-profile/zustand/aktionen/steuerweg/` | Journal des Steuerweg-MCP, 144 Dateien | fremd (Betriebsdaten) |

Weil Skills und MCP-Server direkt aus dem Arbeitsbaum laufen, wirkt jede Änderung in `~/aios-extras` sofort auf beide Clients.

### Weitere Kandidaten

| Pfad | Remote | Branch | Ungepusht | Uncommittet | Einschätzung |
| --- | --- | --- | --- | --- | --- |
| `~/aios-extras` | keiner | `persoenlich/steuerweg` | 9 nur lokal | 6 geändert, 2 Ordner ungetrackt | Hauptkandidat |
| `~/aios` | | | | | Symlink ins Leere, früher `theblockbrain/agentic-os` |
| `~/aios-backup-20261022/beiseitegelegt/agentic-os-ordner-20261023` | `theblockbrain/agentic-os` | `main` | 7 | 6 geändert, 3 ungetrackt | altes AIOS, Material für C und teils B, siehe Abschnitt 4 |
| `~/aios-backup-20261022/agentic-os` | `theblockbrain/agentic-os` | `main` | 7 | 6 geändert, 3 ungetrackt | Kopie des Originals |
| `~/PycharmProjects/CodingChallanges/AIOS-Neuaufbau` | `alexandergreif/aios-neuaufbau` | `main` | 0 | 1 | ältere Kopie des Kernrepos, kein Erweiterungsrepo |
| `~/aios-output/archiv/2026-10-migration/aios-neuaufbau` | `alexandergreif/aios-neuaufbau` | `main` | 0 | 0 | archivierte Kopie des Kernrepos |
| `~/PycharmProjects/BB Coding Projects/Agentic_Workflows_Demos` | keiner | `main` | kein Upstream | 4 | kundennahe Demos, C-Material, kein AIOS-Teil |
| ein Kundenprojekt unter `~/PycharmProjects/BB Coding Projects/` | `theblockbrain/blockbrain-mcp` | `uc1` | kein Upstream | 0 | Kunden-Demo, kein AIOS-Teil |
| ein weiteres Repo unter `~/PycharmProjects/CodingChallanges/` | Repo der Organisation `theblockbrain` | `main` | 0 | 1 | Zweck unklar, nicht eingeordnet. Der Name ist hier nicht genannt, weil er einen Vornamen enthalten kann |

Unter `~` wurden bis Tiefe 5 insgesamt 97 Git-Ordner gefunden. Die Tabelle zeigt die Auswahl mit Bezug zu AIOS, Forge oder Erweiterungen. Die übrigen sind Produkt- und Kundencode ohne AIOS-Bezug.

## 8. Drittanbieter

### Plugins in Claude Code

Quelle: `~/.claude/plugins/installed_plugins.json` (19 Einträge) und `enabledPlugins` in `settings.json`.

| Plugin | Fassung und Geltung | Aktiv |
| --- | --- | --- |
| `context-mode@context-mode` | 1.0.151, user | ja |
| `chrome-devtools-mcp@chrome-devtools-plugins` | 1.2.0, user | ja |
| `superpowers@claude-plugins-official` | 7.0.2 user, dazu 6.1.1, 6.4.1 und 7.0.2 projektbezogen | ja |
| `sentry@claude-plugins-official` | 1.4.0 user, dazu 1.0.0 und zweimal 1.4.0 projektbezogen | ja |
| `slack@claude-plugins-official` | 1.9.0, user | ja |
| `frontend-design@claude-plugins-official` | 1.1.1, user | ja |
| `claude-md-management@claude-plugins-official` | 1.0.0, user | ja |
| `skill-creator`, `github`, `playwright` (alle `@claude-plugins-official`) | Pin 669039194fe2, user | ja |
| `context7@claude-plugins-official` | Pin 669039194fe2, user | nein |
| `aikido@claude-plugins-official` | 1.2.1, projektbezogen | nicht in `enabledPlugins` |
| `aios@aios-local` | 0.1.0, user | nein, altes AIOS |

Marktplätze laut `known_marketplaces.json`: `claude-plugins-official`, `thedotmack` (claude-mem), `context-mode`, `chrome-devtools-plugins`, `aios-local`. claude-mem und datadog sind in Claude Code entfernt. Reste liegen unter `plugins/data` und im Marktplatz `thedotmack`.

### Aus claude.ai synchronisierte Plugins und Konnektoren

Unter `~/.claude/plugins/synced/` liegt ein Ordner je claude.ai-Konto. Sein Name besteht aus zwei kontoähnlichen Kennungen und ist hier nicht genannt. Darin liegen vier Plugins. Ihre Ordner stammen vom 26.10.2026. Sie stehen nicht in `installed_plugins.json`, werden aber geladen. Ihre Skills erscheinen in der Skillliste dieser Sitzung.

| Plugin | Version | Dateien |
| --- | --- | --- |
| `engineering` | 1.2.0 | 14 |
| `productivity` | 1.3.1 | 10 |
| `enterprise-search` | 1.3.0 | 10 |
| `cowork-plugin-management` | 0.2.2 | 10 |

Dazu kommt je Plugin eine Markerdatei unter `.in_use/`, die der laufende Client heute angelegt hat.

In drei der vier Plugins wurde die Datei `.mcp.json` am 26.11.2026 um 15:58 lokal geändert: in `engineering`, `productivity` und `enterprise-search`. Das passt zeitlich zu den drei Sicherungen im Ordner `backup-mcp-entfernen-2026-11-26` (Abschnitt 9). Die heutigen Dateien sind kleiner als die Sicherungen. Vermutlich wurden dort MCP-Einträge entfernt. Die Inhalte wurden nicht gelesen. Eine neue Synchronisierung durch den Client könnte diese Änderung zurücknehmen.

Diese vier Plugins verwaltet der Client über das claude.ai-Konto. Sie sind von der Hash-Basis ausgenommen und gehören nicht zum Umbau.

**Konnektoren aus claude.ai.** Sie hängen am Konto und stehen in keiner lokalen Konfigurationsdatei. Belegt ist nur, was der Client in dieser nicht interaktiven Sitzung gemeldet hat. Mit Werkzeugen verfügbar waren Atlassian, Claude Data, Claude Docs, Excalidraw, GitHub, Meetings und Microsoft 365. 23 weitere Konnektoren meldete der Client als nicht angemeldet, darunter Gmail, Google Calendar, Google Drive, Slack, Notion, Linear, Figma, Miro und Sentry. Die alte Inventur führte zehn Konnektoren als verbunden. Sechs davon meldete der Client jetzt als nicht angemeldet: Gmail, Google Calendar, Google Drive, Slack, draw.io und Infisical Docs. Neu verfügbar sind Claude Data, GitHub und Meetings. Der dritte Prüfagent sah in seiner Sitzung dieselbe Meldung. Vorbehalt: „Nicht angemeldet“ in einer nicht interaktiven Sitzung heißt nicht sicher, dass der Konnektor getrennt ist. `claude mcp list` durfte nicht ausgeführt werden.

### Plugins in Codex

Quelle: Tabellen `plugins` und `marketplaces` in `~/.codex/config.toml`. 25 Einträge, alle aktiv außer `aios@aios-local`.

| Marktplatz | Plugins |
| --- | --- |
| `openai-bundled` | `browser`, `codex-app-tools`, `computer-use`, `plan`, `unified-computer-use`, `visualize` |
| `openai-primary-runtime` | `documents`, `pdf`, `presentations`, `spreadsheets`, `template-creator` |
| `claude-plugins-official` | `claude-md-management`, `context7`, `datadog`, `frontend-design`, `github`, `playwright`, `sentry`, `skill-creator`, `slack`, `superpowers` |
| `context-mode` | `context-mode` |
| `chrome-devtools-plugins` | `chrome-devtools-mcp` |
| `claude-mem-local` | `claude-mem` |
| `aios-local` | `aios`, abgeschaltet |

In Codex sind `claude-mem` (Cache 13.26.0) und `datadog` (Cache 0.7.19) weiter als aktiv eingetragen, obwohl beide in Claude Code entfernt wurden. Unter `hooks.state` stehen dazu 5 Einträge für claude-mem und 2 für datadog.

### Drittskills

| Skill | Ort | Herkunft | Lizenzdatei |
| --- | --- | --- | --- |
| `microsoft-foundry` | Ordner in `~/.agents/skills`, 231 Dateien, Version 1.2.39 laut `SKILL.md` | `microsoft/azure-skills` laut `.skill-lock.json`, zuletzt aktualisiert 03.12.2026 | keine gefunden |
| `hyperframes`, `hyperframes-animation`, `-audio`, `-cli`, `-core`, `-creative`, `-keyframes`, `-registry`, `-studio` | Links auf `~/aios-extras/skills` | `heygen-com/hyperframes` laut `.skill-lock.json` und `HERKUNFT-video-skills.json` | keine gefunden |
| `media-use`, `faceless-explainer`, `general-video` | Links auf `~/aios-extras/skills` | `heygen-com/hyperframes` | keine gefunden |
| `excalidraw-diagram` | Link auf `~/aios-extras/skills` | Fremdquelle, nicht in der Lock-Datei, Herkunft nicht belegt | keine gefunden |
| 20 Skills unter `synced/` | `~/.claude/skills/synced`. Der gleichnamige Ordner in `~/.agents/skills` wurde nicht vertieft | Skill-Synchronisierung von claude.ai, vom Client verwaltet | nicht geprüft |
| Systemskills unter `.system` | `~/.codex/skills/.system`, 53 Dateien | Codex, bei jedem Start neu geschrieben | bei 4 von 6 vorhanden |

`.skill-lock.json` (Version 3) führt 13 Einträge mit Quelle und Ordner-Hash, aber ohne Commit und ohne Version. Die Lizenzsuche lief nur über Dateinamen bis Ordnertiefe 3. Für eine Weitergabe müssen Lizenztext und Copyright-Hinweis der Hyperframes-Skills und von `excalidraw-diagram` noch im Wortlaut beschafft werden.

**pstack und Matt Pocock Skills** sind auf diesem Mac nicht installiert, weder als Plugin noch als Skill.

**claude-mem und context-mode**, die das PRD ausdrücklich nennt: context-mode ist in beiden Clients aktiv (Claude Code 1.0.151, Codex-Cache 2.2.7). claude-mem ist nur noch in Codex eingetragen.

### Weitere Drittbestandteile

| Ort | Befund |
| --- | --- |
| `~/.claude/hooks/context-mode-cache-heal.mjs`, `~/.codex/hooks/context-mode-cache-heal.mjs` | Hilfsskripte von context-mode, hängen an `SessionStart` |
| Plugin-Hooks | context-mode (5 Ereignisse) und superpowers (`SessionStart`), sonst keine |
| `.trash/` in beiden Skillordnern | Papierkorb des Skill-Installers mit entfernten synchronisierten Skills, 14 und 10 Ordner mit Zeitstempelnamen, zusammen 109 Dateien |
| MCP-Server `chrome-devtools`, `context7`, `node_repl`, `computer-use` | Drittanbieter, `context7` mit Header-Schlüssel `X-Api-Key`, Wert nicht gelesen |
| `~/aios-extras/.yt-transcript-cli/` | Fremd-Checkout für `youtube-wissen` |
| 7 launchd-Jobs | Jamie, ClickShare (2), Google Updater, Keystone (2), JetBrains Toolbox, siehe Abschnitt 10 |

## 9. Fremd

Fremd heißt hier: weder AIOS noch Forge noch Erweiterungsrepo noch Drittanbieter, also eigene lokale Ergänzungen und Client-Konfiguration.

| Ort | Befund |
| --- | --- |
| `external-pr-review`, `fable-mode`, `fable-prompting`, `humanizer` | persönliche Skills als eigene Ordner in beiden Skillordnern, je eine `SKILL.md`. `external-pr-review` und `fable-mode` weichen zwischen den Clients ab, die beiden anderen sind gleich. `humanizer` trägt die Version 2.8.2, die Herkunft der Vorlage ist nicht belegt. Kandidaten für Klasse B |
| `~/.claude/skills/brauerei-bild.md`, `brauerei-video.md` | lose Dateien, werden nicht als Skill geladen |
| `~/.claude/scripts/` | persönlicher Zeittracker: `zeit-hook.py`, `zeit_aggregat.py`, `zeit_selftest.py`, dazu `work-hours-report.mjs`. Älter als das AIOS, Details in Abschnitt 10 |
| `~/.claude/zeiten/` | `kunden.json`, ein Bericht vom 14.08.2026 als `.md` und `.xlsx`, Rohdaten unter `.raw/` |
| `~/Library/LaunchAgents/com.alexandergreif.workhours-snapshot.plist` | persönlicher Job, siehe Abschnitt 10 |
| Hooks mit `afplay` | Tonsignale an `Stop`, `SubagentStop`, `Notification` in Claude Code und an `Stop`, `SubagentStop` in Codex |
| `~/.claude/statusline-command.sh`, `statusline-enhanced.sh` | eigene Statuszeilen |
| `~/.claude/settings.json` und 5 Sicherungen `settings.json.bak-*` | Client-Konfiguration mit Einträgen mehrerer Herkünfte |
| `~/.claude/.claude/settings.local.json` | lokale Einstellungsdatei in einem verschachtelten Ordner, 96 B, vom 02.09.2025, nicht geöffnet |
| `~/.claude/plugins/backup-mcp-entfernen-2026-11-26/` | eigene Sicherung vom 26.11.2026 mit 5 Dateien: eine Kopie von `~/.claude.json`, drei `.mcp.json`, eine Kopie von `settings.json`. Nur Metadaten erfasst |
| `~/.claude/plugins/installed_plugins.json.bak-*` (2) | eigene Sicherungen vom 26.10.2026 vor dem Entfernen von claude-mem und datadog |
| `~/.codex/config.toml`, `hooks.json`, `automations/` | Client-Konfiguration. `automations/` enthält nur `.run-jitter-salt` |
| `~/.local/bin/mcp-grafana-aios` | eigenes Startskript des MCP-Servers `grafana`, 623 B, 755, 08.11.2026. Es verweist auf `~/.config/aios/secrets.env` und ist damit der dritte Nutzer der Secrets-Datei. AIOS-nah, Zuordnung offen |
| MCP-Server `RepoPrompt`, `knowledge-bots-api`, `hostinger` | eigene Einträge ohne AIOS-Bezug. `RepoPrompt` und `grafana` waren in dieser Sitzung nicht erreichbar |
| 13 Projekte in `~/.claude.json` mit eigenen MCP-Servern | projektbezogen, ohne AIOS-Bezug |
| 29 Projekte in `~/.codex/config.toml` | alle `trusted`, darunter 2 Kundenordner |

## 10. Querschnitt

### Alle launchd-Jobs

In `~/Library/LaunchAgents` liegen 12 Dateien, alle mit Rechten 644. Die crontab ist leer. Unter `/Library/LaunchAgents` und `/Library/LaunchDaemons` gibt es keine Einträge mit Bezug zu AIOS, Forge, Claude oder Codex.

| Label | Programm | Zeitplan | Geladen | Ziel vorhanden | Herkunft |
| --- | --- | --- | --- | --- | --- |
| `com.spartanforge.daemon` | `bun run sync.ts dream` im Forge-Checkout | Samstag 08:00 | ja | ja | Spartan Forge |
| `com.alexandergreif.workhours-snapshot` | `node ~/.claude/scripts/work-hours-report.mjs --snapshot` | stündlich und beim Laden | ja | ja | fremd |
| `de.aios.arbeitszeit-morgenlauf` | `python3.13 ~/aios-extras/tools/arbeitszeit-morgenlauf/lauf.py` | täglich 07:00 | nein | ja | Erweiterungsrepo |
| `de.aios.retro` | `retro.py` im alten Repo | Freitag 16:05 | nein, deaktiviert | nein | altes AIOS |
| `de.aios.modellreview` | `model_review.py` im alten Repo | stündlich und beim Laden | nein, deaktiviert | nein | altes AIOS |
| `Jamie` | Programmstarter | beim Laden | ja | ja | Drittanbieter |
| `com.barco.clickshare.user.agent` | Aktualisierungsprüfung | 00:00, 08:00, 16:00 | ja | nein, App fehlt | Drittanbieter |
| `com.barco.clickshare.user.autorun` | Programmstarter | beim Laden | ja | nein, App fehlt | Drittanbieter |
| `com.google.GoogleUpdater.wake` | Aktualisierung | stündlich | ja | ja | Drittanbieter |
| `com.google.keystone.agent`, `.xpcservice` | Reste von 2024, je 181 B | | nein | | Drittanbieter |
| `com.jetbrains.toolbox` | Programmstarter | beim Laden | ja | ja | Drittanbieter |

**Arbeitszeit-Morgenlauf.** Die plist stammt vom 06.11.2026. Der Job ist nicht geladen und laut Dateilage nie produktiv gelaufen. Er würde täglich externe Quellen über `claude -p` abfragen, mit einem Limit von 4 USD je Aufruf, und nach `~/aios-profile/arbeitszeit` schreiben. Er überschneidet sich mit dem geplanten Freitagslauf.

### Zeit-Hooks und Workhours-Snapshot

| Punkt | Zeit-Hooks | Workhours-Snapshot |
| --- | --- | --- |
| Skript | `~/.claude/scripts/zeit-hook.py`, 7115 B, 14.08.2026, SHA256 beginnt mit b22a7f91 | `~/.claude/scripts/work-hours-report.mjs`, 7371 B, 11.07.2026, SHA256 beginnt mit e3aadd6b |
| Auslöser | Hooks `PostToolUse`, `UserPromptSubmit`, `SessionEnd` in `settings.json` | launchd-Job, stündlich und beim Laden |
| Liest | Hook-Payload, Kundenzuordnung aus `~/.claude/zeiten/kunden.json` | Zeitstempel aus `~/.claude/projects/**/*.jsonl` |
| Schreibt | `~/.claude/zeiten/.raw/<session_id>.jsonl`, 1179 Dateien seit 14.08.2026 | `~/.claude/logs/work-hours-log.csv`, 131 Zeilen, zuletzt 07.12.2026 13:36 |
| Zustand | aktiv | geladen, 959 Läufe, Exit 0 |
| Codex | kein Gegenstück | liest keine Codex-Sitzungen |

Beide werden laut PRD durch den Freitagslauf abgelöst und erst in Schritt 7 nach Axels Freigabe abgeschaltet.

### Hooks

| Client | Ereignis | Befehl | Herkunft |
| --- | --- | --- | --- |
| Claude Code | `Stop`, `SubagentStop`, `Notification` | `afplay` mit Tondatei aus `~/Documents/hooks/` | fremd |
| Claude Code | `SessionStart` | `~/.claude/hooks/context-mode-cache-heal.mjs` | Drittanbieter |
| Claude Code | `PostToolUse`, `UserPromptSubmit`, `SessionEnd` | `python3 ~/.claude/scripts/zeit-hook.py` | fremd |
| Codex | `SessionStart` | `~/.codex/hooks/context-mode-cache-heal.mjs` | Drittanbieter |
| Codex | `Stop`, `SubagentStop` | `afplay` | fremd |

Aus dem AIOS stammt kein Hook. Git-Hooks gibt es weder in `aios-neuaufbau` noch in `aios-extras` noch im Forge-Checkout, `core.hooksPath` ist nicht gesetzt.

### MCP-Server

Gelesen wurden nur Servernamen, Typ und Startbefehl aus der Konfiguration. Kein Server wurde gestartet oder abgefragt.

| Server | Claude Code | Codex | Herkunft |
| --- | --- | --- | --- |
| `aios-knowledge` | ja | ja | Erweiterungsrepo |
| `aios-steuerweg` | ja | ja | Erweiterungsrepo |
| `fde-mcp` | ja | ja | Blockbrain, Forge-nah |
| `grafana` | ja | ja | fremd, AIOS-nah über das Startskript und die Secrets-Datei |
| `knowledge-bots-api` | ja | ja | fremd |
| `RepoPrompt` | ja | ja | fremd |
| `chrome-devtools` | ja | ja | Drittanbieter |
| `context7` | nein | ja | Drittanbieter |
| `hostinger` | nein | ja | fremd |
| `node_repl`, `computer-use` | nein | ja, `computer-use` abgeschaltet | Drittanbieter |

### Dateien mit Zugangsdaten

Erfasst sind nur Pfad, Größe, Änderungszeit und Rechte. Keine Datei dieser Tabelle wurde von der Hauptsession geöffnet. Eine Ausnahme durch den ersten Prüfagenten steht in Abschnitt 13. Die Tabelle deckt den Umfang des Abgleichs ab: Clients, AIOS, Erweiterungsrepo, Forge und Backup. Allgemeine Zugangsdaten des Rechners, etwa SSH-Schlüssel oder die Anmeldung der GitHub-CLI, gehören nicht zum Abgleich und sind nicht aufgeführt.

| Pfad | Größe | Geändert | Rechte |
| --- | --- | --- | --- |
| `~/.config/aios/secrets.env` | 2174 B | 18.11.2026 | 600 |
| `~/aios-profile/.env` | 92 B | 23.10.2026 | 600 |
| `~/.config/agentic-os/.env` | 0 B | 18.09.2026 | 600 |
| `~/.codex/auth.json` | 4615 B | 05.12.2026 | 600 |
| `~/aios-extras/.steuerweg/config.json` | 244 B | 27.10.2026 | 600 |
| `~/aios-extras/.aios-knowledge/config.json` | 316 B | 23.10.2026 | 600 |
| `~/aios-extras/.aios-knowledge/setup.json` | 336 B | 23.10.2026 | 600 |
| `~/.claude/daemon/control.key` | 32 B | 13.06.2026 | 600 |
| `~/.claude/sessions/*.key` (2 Dateien) | je 108 B | 07.12.2026 | 600 |
| `~/.claude/.claude/settings.local.json` | 96 B | 02.09.2025 | 644 |
| Forge-Checkout: `.claude/settings.local.json` | 554 B | 14.03.2026 | 644 |
| Backup: `agentic-os/aios/.env`, auch im Original | 68 B | 02.10.2026 | 600 |
| Backup: `vor-neuinstallation-20261023/aios-profile/.env` | 92 B | 23.10.2026 | 600 |
| Backup: `agentic-os/runtimes/blockbrain/.local/`, auch im Original | 253 Dateien, 13 MB | 04.10.2026 | Ordner 700, `config.json` 644 |
| Backup: `agentic-os/skills/planhat-timetracking/mapping.local.md`, auch im Original | 8296 B | 27.09.2026 | 644 |
| Backup: `agentic-os/.superpowers/brainstorm/.last-token`, auch im Original | 64 B | 23.09.2026 | 600 |
| Backup: `agentic-os/aios/.playwright-mcp/sessiontoken.txt`, auch im Original | 13 B | 04.10.2026 | 644 |

**Konfigurationsdateien mit eingebetteten Zugangswerten.** Werte aus `env`-Blöcken oder Headern wurden nie ausgegeben. Ausgegeben wurden nur Schlüsselnamen, Abschnittsköpfe und Zählungen. Technisch ganz eingelesen wurden einzelne dieser Dateien trotzdem, siehe Abschnitt 13.

| Pfad | Größe | Geändert | Rechte | Befund |
| --- | --- | --- | --- | --- |
| `~/.codex/config.toml` | 13183 B | 06.12.2026 | 600 | Header-Schlüssel `X-Api-Key` bei `context7`. In frühen Läufen der Hash-Basis ganz gelesen |
| `~/.claude.json` | 363207 B | 07.12.2026, ändert sich laufend | 644 | 5 MCP-Server mit `env`-Block |
| `~/.claude/plugins/backup-mcp-entfernen-2026-11-26/claude.json.vor-context7` | 353390 B | 26.11.2026 | 600 | Kopie von `~/.claude.json` vor dem Entfernen von `context7`, von der Hauptsession nicht geöffnet |
| derselbe Ordner: 3 Dateien `.mcp.json` und `settings.json` | 1007, 707, 880 und 3568 B | 26.11.2026 | 644, `settings.json` 600 | Kopien von MCP-Einträgen und Einstellungen, von der Hauptsession nicht geöffnet |
| `~/.agent-rules/backups/codex-cli-compat-20260923T094435Z.toml` | 10330 B | 23.09.2026 | 600 | Kopie der Codex-Konfiguration, in frühen Läufen der Hash-Basis ganz gelesen |
| `~/.agent-rules/backups/modellwahl-20260923T093240Z/3` | 10126 B | 23.09.2026 | 600 | Kopie der Codex-Konfiguration, in frühen Läufen der Hash-Basis ganz gelesen |
| `~/.local/bin/mcp-grafana-aios` | 623 B | 08.11.2026 | 755 | Startskript, verweist zweimal auf die Secrets-Datei |

`~/.claude/settings.json` und seine Sicherungen enthalten einen `env`-Block. Seine Schlüssel sind Modell- und Funktionsschalter, keine Zugangsdaten.

Beispieldateien ohne Zugangsdaten: `~/aios-runtime/allgemein/konfiguration/.env.example` (311 B), `~/aios-extras/mcp/knowledge/.env.example` (150 B) und drei `.env.example` im Backup.

**Ort der Secrets-Datei.** `~/.config/aios/secrets.env` liegt außerhalb jedes Repos und außerhalb der Runtime, mit Rechten 600. Der Ordner `~/.config/aios` enthält nur diese Datei. Drei Stellen verweisen auf sie: die MCP-Server `aios-knowledge` und `aios-steuerweg` und das Startskript von `grafana`. Die im PRD genannte `~/aios/.env` ist über den toten Symlink nicht mehr erreichbar und liegt nur noch im Backup.

Der Backup-Ordner hat die Rechte 700. Einzelne Dateien darin sind mit 644 lesbarer als nötig, was durch den Elternordner abgefangen wird. `~/.claude.json` hat die Rechte 644, obwohl die Datei `env`-Blöcke enthält.

### Sitzungslogs und Aufbewahrung

| Punkt | Befund |
| --- | --- |
| `cleanupPeriodDays` in `~/.claude/settings.json` | 365, nur gelesen |
| `~/.claude/projects` | 111 Projektordner, 5496 Dateien `.jsonl`, älteste Änderungszeit 03.07.2026, 4861 älter als 30 Tage |
| `~/.codex/sessions` | 1405 Dateien, älteste 10.08.2025, neueste 06.12.2026 |
| davon älter als 30 Tage | 977, Stichtag 07.11.2026 00:00 |
| Dateiformat in `~/.codex/sessions` | 120 Dateien `.jsonl` (10.08.2025 bis 06.12.2026), 1285 Dateien `.jsonl.zst` (18.09.2025 bis 18.11.2026) |
| `~/.codex/archived_sessions` | 8 Dateien, alle älter als 30 Tage |

Von den Sitzungslogs wurden nur Dateinamen und Zeitstempel erfasst.

Zwei Folgen für den Freitagslauf: Codex löscht Sitzungen offenbar nicht nach 30 Tagen, der Bestand reicht 16 Monate zurück. Der überwiegende Teil der Codex-Sitzungen liegt aber komprimiert als `.jsonl.zst` vor. Der Freitagslauf muss dieses Format lesen können. Wann Codex komprimiert, ist nicht geprüft.

## 11. Suchaufträge aus Abschnitt 14

### Zwei fehlende AIOS-Verlaufseinträge

Sehr wahrscheinlich sind das die zwei Einträge vom 23.10.2026 in `.aios/NOTIZEN.md`: das Aufräumen des alten Ordners „Agentic OS“ mit dem neuen Repo `~/aios-extras`, und die frische deutsche Neuinstallation auf dem Haupt-MacBook aus Quelle 18ad2e8. Beide lagen beim Start dieser Sitzung uncommittet im Arbeitsbaum. Auf Axels Entscheidung vom 07.12.2026 sind sie mit Commit 05efdea auf dem lokalen `main` gesichert, bevor der Umbau-Branch angelegt wurde.

Gegenprobe: Die Inventur vom 22.10.2026, die Übernahmeliste und die 7 ungepushten Commits des alten Repos nennen keine anderen Kandidaten. Die uncommittete Fassung der alten `.aios/NOTIZEN.md` endet am 18.10.2026. Ob genau diese zwei Einträge gemeint waren, bestätigt Axel.

### Agent mit zwei Schreibweisen

Gefunden: `architect-review` gegen `architect-reviewer`, siehe Abschnitt 6. Inventur, Übernahmeliste und die ungepushten Commits nennen den Namen nicht. Die Quelle sind allein die Clientordner.

### Weekly-Referenzen aus Eintrag 103

Eintrag 103 der Übernahmeliste nennt als Quelle `~/.agents/skills/aios-wochenreview/SKILL.md` samt Referenzen. Der Link existiert nicht mehr. Die Dateien liegen im Backup des alten Repos.

| Alte Datei | Größe | Inhalt | Gegenstück im neuen Paket |
| --- | --- | --- | --- |
| `skills/aios-wochenreview/SKILL.md` | 8222 B | Coach-Skill und Modellcheck | `de/skills/wochenreview/SKILL.md` |
| `skills/aios-wochenreview/references/betrieb.md` | 2762 B | Datenregel, Wochenpaket aus `retro.py`, Ablage der Berichte, Experimentstatus | keines |
| `skills/aios-wochenreview/scripts/model_review.py` | 20973 B | monatlicher Check öffentlicher Modellquellen gegen `modellwahl.md` | keines |
| `aios/references/wochenreview.md` | 2931 B | drei Wochenroutinen (Coach, Retro, Wochenplanung), Retro-Job freitags, Ablage | keines |
| `aios/references/modellreview.md` | 4716 B | Ablauf und Grenzen des Monatschecks | keines |

Der neue Skill `wochenreview` enthält nur `SKILL.md` und `references/prueffaelle.md`. Die drei alten Referenzen und das Skript haben kein Gegenstück. `wochenreview.md` und `betrieb.md` beschreiben auch das Sammeln durch `retro.py` und den launchd-Job, den das neue Paket nicht kennt.

Eintrag 103 enthält bereits eine bestätigte Entscheidung: Coaching-Kern übernehmen, feste Pfade und automatische Zeitpläne entfernen, „Monatlichen Modellcheck nicht automatisch übernehmen“. Offen ist damit nur die Restfrage, ob der Modellcheck privat weitergeführt oder verworfen wird.

## 12. Hash-Basis

`hash-basis.tsv` wurde am 07.12.2026 mit `hash_basis.py` erzeugt. Ein sofortiger Vergleichslauf ergab 0 Abweichungen.

| Punkt | Befund |
| --- | --- |
| Zeilen | 883: 667 Dateien mit SHA256, 76 Symlinks mit Ziel, 14 Dateien nur mit Metadaten, 118 Einträge der obersten Ebene nur mit Name und Typ, 1 Sammelzeile, 6 Zeilen zum Git-Zustand zweier Repos, 1 Zeile zur crontab |
| Klasse `fest` | 319 Zeilen. Diese Dateien ändern sich im normalen Betrieb nicht. Jede Abweichung ist ein Befund und wird geklärt |
| Klasse `beweglich` | 564 Zeilen. Dort schreiben Client, Drittprogramme oder normale Nutzung, etwa `settings.json`, `config.toml`, `auth.json`, Profil, `microsoft-foundry`, die Ordner aus `~/aios-extras`, die Jobs von Drittprogrammen, der Papierkorb `.trash` der Skillordner und die Hilfsskripte von context-mode. Abweichungen sind zu erwarten und werden einzeln erklärt |
| Einträge der obersten Ebene | Für `~/.claude`, `~/.claude/plugins`, `~/.codex`, `~/.agents` und `~/aios-profile` steht jeder Eintrag der obersten Ebene, der weder ganz noch teilweise erfasst ist, mit Name und Typ in der Basis. Das sind 118 Zeilen: 40 unter `~/.claude`, 12 unter `~/.claude/plugins`, 66 unter `~/.codex`. Unter `~/.agents` und `~/aios-profile` ist alles einzeln erfasst. Der Vergleich meldet damit auch eine neue oder entfallene Datei neben den erfassten Einträgen. Inhalte dieser Einträge werden nicht gelesen |
| Erfasst | Regeldateien, Skills, Agenten, Befehle, Hooks, Skripte, `settings.json` samt Sicherungen, `config.toml`, die beiden Plugin-Listen samt Sicherungen, der Cache des alten Plugins, Runtime, Profil, `~/Library/LaunchAgents`, `~/AGENTS.md`, `~/.agent-rules`, `~/.config/aios`, `~/.config/agentic-os`, das Startskript von `grafana`, Ausgabe von `crontab -l` |
| Aus `~/aios-extras` zusätzlich | die beiden ungetrackten Ordner und die Build-Ausgabe der beiden MCP-Server, zusammen 39 Dateien, weil die Clients von dort laden und Git ihren Inhalt nicht erfasst |
| Nur Metadaten (14) | `secrets.env`, `~/aios-profile/.env`, `~/.config/agentic-os/.env`, `auth.json`, `~/.codex/config.toml` und seine zwei Kopien wegen des Header-Schlüssels, die 5 Dateien des Sicherungsordners `backup-mcp-entfernen-2026-11-26`, `~/.claude/.claude/settings.local.json` und das Startskript von `grafana`, weil es unter `~/.local` liegt. Diese 14 Dateien werden vom Skript in der heutigen Fassung nie geöffnet |
| Mit Hash trotz `env`-Block | `~/.claude/settings.json` und seine Sicherungen. Begründung: Die `env`-Schlüssel sind dem Namen nach keine Zugangsdaten, und die Datei ist für den Nachweis zentral |
| Überall ausgelassen | `.DS_Store` und `__pycache__` |
| Ausgenommen und benannt | `~/.claude.json` als Client-Zustandsdatei und die rollierenden Sicherungen unter `~/.claude/backups`, Sitzungslogs und Verlauf beider Clients, Protokolle der Zeit-Hooks und des Snapshots, Caches, Marktplätze und Daten fremder Plugins, synchronisierte Skills unter `synced/`, Systemskills von Codex, `~/aios-output`. Die Ausnahmen stehen mit Grund im Kopf der Datei |
| Repos | `~/aios-extras` und der Forge-Checkout gehen mit HEAD, Hash der Statusausgabe und Hash von `git diff HEAD` ein. Das erfasst auch gestagte Änderungen |

**Grenzen der Hash-Basis.**

- Für die 14 Dateien mit reinen Metadaten fällt nur eine Änderung von Größe, Zeit oder Rechten auf.
- In `~/aios-extras` sind ignorierte Datenordner wie `.aios-knowledge`, `.steuerweg` und `node_modules` nicht erfasst.
- Im Forge-Checkout sind ignorierte und ungetrackte Inhalte nicht erfasst. Der Daemon schreibt jeden Samstag dorthin. Das fällt in der Hash-Basis nicht auf, weil die Statusausgabe nur Dateinamen nennt.
- Die 13 Projekt-Repos, in die der Daemon schreibt, sind nicht erfasst. Sie gehören nicht zur produktiven Ablage im Sinn des PRD.
- Neue Dateien innerhalb der ausgenommenen Ordner fallen nicht auf, etwa unter `~/.claude/plugins/data` oder in den Sitzungsordnern. Erkannt werden nur neue Einträge der obersten Ebene.
- Dasselbe gilt für Ordner, die nur teilweise erfasst sind: `~/.claude/plugins/cache`, `~/.codex/plugins`, `~/.config` und `~/.local`. Erfasst sind dort nur der Cache des alten Plugins, die Ordner `aios` und `agentic-os` und das Startskript von `grafana`. Eine neue Datei daneben fällt nicht auf.
- Die Meldungen zu Einträgen der obersten Ebene laufen in der Klasse `beweglich`. Sie ändern den Rückgabewert des Vergleichs nicht und müssen in seiner Ausgabe gelesen werden.
- Die MCP-Konfiguration beider Clients ist inhaltlich nicht abgesichert. `~/.claude.json` ist nach dem PRD als Zustandsdatei ausgenommen, `~/.codex/config.toml` geht nur mit Metadaten ein und ändert sich laufend. Eine Option dazu steht in Abschnitt 14, Punkt 16.
- Die Basis wurde nach dem Vorfall aus Abschnitt 13 neu erzeugt. Die dabei entstandene Datei `~/.claude/x.tsv` steht deshalb als bekannter Eintrag in der Basis. Nach dem Löschen meldet der Vergleich sie als entfallen. Das ist dann erwartet.
- Das Skript schreibt nur in den eigenen Ordner oder unter `/private/tmp` und `/private/var/folders`. Die Variable `TMPDIR` ändert das nicht. Es löst Symlinks vorher auf, vergleicht ohne Unterschied in Groß- und Kleinschreibung und überschreibt eine vorhandene Datei nur, wenn sie eine frühere Ausgabe des Skripts ist. `dateiliste.py` nutzt dieselbe Prüfung. Die frühere Sperre ließ sich über abweichende Großschreibung umgehen, das hat der zweite Prüfagent am Code gezeigt.

Die Kommandos zum Wiederholen stehen im Kopf von `hash_basis.py`.

## 13. Sicherheitsprüfung und Grenzen dieser Inventur

### Suche nach Keys

| Repo | Getrackte Dateien mit Zugangsnamen | Schlüsselmuster in Dateien | Schlüsselmuster in der Historie |
| --- | --- | --- | --- |
| `aios-neuaufbau` | nur `de/konfiguration/.env.example` und `en/configuration/.env.example` | 0 Treffer | 0 Treffer in 44 Commits über alle Refs |
| `~/aios-extras` | nur `mcp/knowledge/.env.example` | 0 Treffer | 0 Treffer |
| Forge-Checkout | keine | 0 Treffer | 0 Treffer |
| `agentic-os` im Backup | 2 Dateien `.env.example` | 0 Treffer | 0 Treffer mit Wortgrenze |

Geprüft wurden die Muster für `sk-`, `ghp_`, `xox`, `AKIA` und JWT. Ausgegeben wurden nur Dateinamen und Commit-Kennungen, nie Inhalte. Von den 44 Commits in `aios-neuaufbau` sind 18 über Branches und Remotes erreichbar. Die übrigen 26 hängen nur an 27 Checkpoint-Refs unter `refs/t3/`. Diese Refs legt die Arbeitsumgebung der Sitzung an. Sie enthalten Schnappschüsse des Arbeitsbaums samt unversionierter Dateien und werden von einem normalen Push nicht übertragen.

**Fehlalarm im alten Repo.** Ein erstes Muster für `sk-` traf 480 von 1291 Commits. Mit Wortgrenze davor sind es 0 Treffer. Das Muster traf Wortenden wie `task-`. Kein Wert wurde gesehen. Das ist kein Stoppfall nach PRD.

`.gitleaksignore` in `~/aios-extras` nimmt genau einen Fingerabdruck aus, den öffentlichen Telemetrieschlüssel in `media-use`.

### Kennungen im UUID-Format in `aios-neuaufbau`

Die erste Suche der Hauptsession verlangte das Wort „tenant“ vor einer Kennung und fand nichts. Der Prüfagent hat allgemein nach Kennungen im UUID-Format gesucht. Die Hauptsession hat das Ergebnis nachgeprüft:

| Fundort | Art | Stand |
| --- | --- | --- |
| `inventar/uebersicht.md` Zeile 25 | voller Ordnername der claude.ai-Skillsynchronisierung, zwei Kennungen, vermutlich Organisation und Benutzer des claude.ai-Kontos | seit Commit 275599b vom 21.10.2026, liegt auf `origin/main` und auf `origin/feature/0.1.7-ablage-sprache-englisch` |
| 19 Dateien unter `pruefungen/modelltests-en-0-2-0`, 4 unter `pruefungen/modelltests-mac2` | Thread-Kennungen von Codex in Testprotokollen | Sitzungskennungen, kein Konto- oder Mandantenbezug |

Es ist kein Key. Nach dem Fundort ist es auch kein Tenant der Blockbrain-Plattform. Die erste der beiden Kennungen kann aber die claude.ai-Organisation des Arbeitgebers bezeichnen. Ob das als Tenant-Angabe im Sinn des PRD zählt, ist mehrdeutig und wird Axel vorgelegt (Abschnitt 14, Punkt 15). Die Hauptsession hat dazu nichts verändert. In den Beilagen dieses Ordners steht eine weitere Kennung im UUID-Format: der Name des Sicherungsordners unter `~/aios-profile/zustand/sicherungen`. Das ist nach der Lage im Zustandsordner eine Vorgangskennung des Installers und keine Konto- oder Mandantenangabe.

### Abweichungen von den Grenzen

- **Hauptsession, Schreibvorgang in der produktiven Ablage.** Beim Testen der Schreibsperre von `hash_basis.py` hat die Hauptsession am 07.12.2026 um 15:18 die Datei `~/.claude/x.tsv` angelegt (133589 B, 644). Sie ist eine Kopie der Hash-Basis und enthält keine Zugangsdaten. Die Sperre deckte damals nur erfasste Unterordner ab. Die Datei liegt noch dort, weil Löschen in der produktiven Ablage Axels Freigabe braucht. Die Sperre ist behoben und wurde ohne Schreibversuch getestet.
- **Hauptsession, Konfigurationsdateien zum Hashen ganz gelesen.** Bis zur ersten Prüfung hat `hash_basis.py` auch `~/.codex/config.toml` und seine zwei Kopien unter `~/.agent-rules/backups` mit SHA256 erfasst. Das Skript hat diese drei Dateien dafür ganz gelesen. Gespeichert und ausgegeben wurde nur der Hash, kein Inhalt. Seit der ersten Prüfung gehen sie nur mit Metadaten ein. Ein Probelauf von 14:49 Uhr hatte außerdem die 152 Dateinamen unter `zustand/aktionen` einzeln in eine Datei im Scratchpad geschrieben. Diese Datei ist gelöscht, in den Beilagen standen die Namen nie.
- **Hauptsession und Sammler, Schlüsselnamen aus Konfigurationsdateien.** Schlüsselnamen aus `~/.claude.json`, `settings.json` und `config.toml` wurden mit `jq` und mit kurzen Skripten gelesen. Solche Werkzeuge lesen die Datei technisch ganz ein. Ausgegeben wurden nur Namen und Zählungen.
- **Erster Prüfagent, Zugriff auf die Secrets-Datei.** Er hat `grep -rl` mit einer Kennung auf `~/.config/aios` ausgeführt. Dabei hat `grep` den Inhalt von `secrets.env` durchsucht. Es gab keinen Treffer und keine Ausgabe, kein Wert wurde gesehen.
- **Erster Prüfagent, Konfigurationsdateien.** Er hat `config.toml`, seine Kopien, `~/.claude.json` und Sicherungen ganz eingelesen und daraus nur Schlüsselnamen ausgegeben. Zwei Hilfsskripte dafür liegen im Scratchpad. Nach ihrer Entstehungszeit stammen sie aus seinem Lauf, belegt ist die Urheberschaft nicht.
- **Zweiter Prüfagent.** Er hat nach eigener Meldung das Startskript von `grafana` unter `~/.local/bin` mit `grep -c` gezählt, in fremden Repos zusätzlich lesende Git-Befehle außerhalb der Liste benutzt (`remote -v`, `branch -vv`, `rev-list`, `rev-parse`, `check-ignore`), Zeilen in zwei Protokollen gezählt, `.repos.conf` gelesen und `config.toml` mit `awk` auf Abschnittsköpfe und zwei Schalter gelesen. Ausgegeben wurden nur Zahlen, Köpfe und anonyme Angaben.
- **Dritter Prüfagent.** Er hat keine Abweichung gemeldet. Offengelegt hat er, dass sein Vergleichslauf der Hash-Basis technisch auch `settings.json` samt Sicherungen und die Dateien unter `zustand/aktionen` zum Hashen liest. Das gilt für jeden Lauf des Skripts.
- Weitere kleinere Abweichungen aus der Datensammlung stehen in der Übergabe.

### Nicht geprüft

- Die Muster erfassen keine Kundennamen, keine API-Adressen und keine ungewöhnlichen Schlüsselformate.
- Die Historien von `~/aios-extras`, Forge und `agentic-os` wurden nicht auf Kennungen im UUID-Format durchsucht.
- Eine Evaluationsdatei in `~/aios-extras/mcp/knowledge/evaluation/` und die Prototypen in `skills/lernvideo/` wurden nicht auf Kundendaten geprüft.
- Die ignorierten Datenordner `.aios-knowledge`, `.steuerweg` und `runtimes/blockbrain/.local` wurden nicht geöffnet. Die Dateien unter `.trash/` wurden für die Hash-Basis gehasht, aber nicht gesichtet.
- Die Inhalte der vier synchronisierten Plugins wurden nicht gesichtet. Zu den Konnektoren aus claude.ai gibt es nur die Meldung des Clients aus dieser Sitzung.
- Die Schlüsselsuche in `~/aios-extras`, im Forge-Checkout und im alten Repo stammt aus der Datensammlung. Der zweite Prüfagent hat sie nicht wiederholt, weil ein rekursives Durchsuchen dort für ihn gesperrt war. Für `aios-neuaufbau` hat er sie wiederholt.
- Mit welchem Denkaufwand die Prüfagenten tatsächlich liefen, lässt sich nicht belegen. Belegt ist nur der Auftrag.
- Ob die frühesten Läufe von `hash_basis.py` vor 14:49 Uhr außer den drei genannten Konfigurationsdateien weitere Zugangsdateien gehasht haben, ist nicht belegt. Der Probelauf von 14:49 Uhr hat von den Zugangs- und Konfigurationsdateien nur diese drei mit Hash erfasst.
- `~/.claude/projects` und alle Sitzungslogs wurden nicht geöffnet. Das Projektgedächtnis des alten Repos ist nur dem Namen nach erfasst.
- Welche Forge-Dateien in den 13 Projekt-Repos im Einzelnen liegen und ob sie dort committet sind, ist nicht geprüft. Erfasst sind nur Zahlen.
- Welcher der beiden `architect`-Agenten in Codex geladen wird, ist nicht geprüft.
- Ob Codex die in der Konfiguration verbliebenen Hook-Einträge für claude-mem und datadog noch ausführt, ist nicht geprüft.
- Welche MCP-Server tatsächlich laufen, ist nicht geprüft, weil kein Server gestartet oder abgefragt werden durfte.
- Lizenztexte der Drittskills wurden nicht im Wortlaut gelesen. Die Suche lief nur über Dateinamen.
- Das private MacBook ist nicht erfasst. Das geschieht laut PRD vor Schritt 7.

## 14. Offene Punkte für Axel

Jeder Punkt nennt eine Empfehlung. Die Entscheidung trifft Axel.

1. **Privates Erweiterungsrepo.** Ist `~/aios-extras` das private Erweiterungsrepo, das auf `aios-privat` und `aios-blockbrain` verteilt wird? Empfehlung: ja. Das alte `theblockbrain/agentic-os` im Backup wäre dann nur noch Materialquelle.
2. **Sicherung vor Schritt 2.** `~/aios-extras` hat kein Remote, 6 geänderte Dateien und 2 ungetrackte Ordner. Empfehlung: Axel committet oder sichert den Stand selbst, bevor Schritt 2 beginnt.
3. **Alte ungepushte Commits.** Die 7 Commits und 9 offenen Einträge in `agentic-os` liegen nur im Backup. Möglich sind Push, Sicherung als Git-Bundle oder Verbleib im Backup. Empfehlung: im Backup belassen und zusätzlich als Git-Bundle sichern. Ein Push in das Organisations-Repo nur, wenn Axel es als Archiv weiterführen will.
4. **Zwei Verlaufseinträge.** Sind die beiden Einträge vom 23.10.2026 die gemeinten? Empfehlung: ja, andere Kandidaten gibt es nicht.
5. **Offene Zuordnungen im Erweiterungsrepo.** `lernvideo`, `youtube-wissen`, `tools/arbeitszeit-morgenlauf`, `blockbrain-slides` sowie Plan, Notizen und README. Die Empfehlungen stehen in der Tabelle in Abschnitt 7.
6. **Arbeitszeit-Morgenlauf.** Der Job überschneidet sich mit dem Freitagslauf. Möglich sind: im Modul Zeiterfassung aufgehen, als privates Werkzeug bleiben oder entfallen. Empfehlung: nicht aktivieren, bis der Freitagslauf steht, und dann entscheiden. Ein Lauf kostet bis zu 4 USD je Aufruf.
7. **Modellcheck.** Eintrag 103 hat bestätigt, dass er nicht automatisch übernommen wird. Offen ist nur, ob `model_review.py` und die drei alten Referenzen privat weiterleben. Empfehlung: nicht ins AIOS übernehmen, im Backup belassen. Die Modellmatrix wird in Schritt 3 ohnehin durch das Mapping des Installers ersetzt.
8. **Regelkopie `~/AGENTS.md`.** Sie ist fehlerhaft und wird geladen. Empfehlung: in Schritt 7 entfernen, bis dahin unverändert lassen.
9. **`architect-review`.** Empfehlung: zusammen mit den übrigen Spezialagenten in Schritt 7 entfernen, keine Übernahme.
10. **Persönliche Skills.** `external-pr-review`, `fable-mode`, `fable-prompting`, `humanizer` und die losen `brauerei`-Dateien. Empfehlung: `fable-mode`, `fable-prompting` und `humanizer` nach `aios-privat`. `external-pr-review` mit `pr-review` abgleichen und danach entfernen. Die `brauerei`-Dateien außerhalb des AIOS lassen.
11. **Reste in Codex.** claude-mem und datadog sind in Codex noch aktiv eingetragen. Empfehlung: Axel bereinigt das selbst, es gehört nicht zum Umbau.
12. **Lizenzen.** Für Hyperframes und `excalidraw-diagram` liegen lokal keine Lizenzdateien vor. Empfehlung: Lizenztexte vor Schritt 5 beschaffen, weil `aios-privat` sie bei einer Weitergabe mitliefern muss.
13. **Lokale Codex-Fassungen.** Das PRD verlangt die Entscheidung nach dem Bestandsabgleich. Empfehlung: verwerfen. Sie enthalten keinen eigenen Inhalt, verlieren die Lesebeschränkung und haben keine Quelle. Künftige Fassungen erzeugt der Installer aus einer Quelle. Nur die Feldabbildung wandert als Notiz in die Mapping-Arbeit von Schritt 3.
14. **Forge-Daemon.** Er überschreibt jeden Samstag Dateien in 13 Projekt-Repos. Laut PRD wird er erst in Schritt 7 gestoppt. Möglich sind: bis dahin weiterlaufen lassen, oder Axel entlädt den Job vorher selbst. Empfehlung: vorher entladen, spätestens vor Schritt 4, damit er die Erprobung von AIOS Coding in Projekt-Repos nicht stört. Das wäre eine Änderung am PRD.
15. **Kennung in `inventar/uebersicht.md`.** Möglich sind: belassen, in der aktuellen Datei per normalem Commit maskieren, oder die Historie umschreiben. Empfehlung: in Schritt 2 maskieren und die Historie unverändert lassen. Die Kennung ist kein Geheimnis, eine Rotation gibt es dafür nicht. Die Thread-Kennungen in den Testprotokollen können bleiben.
16. **Hash-Basis und MCP-Konfiguration.** `config.toml` geht wegen des Header-Schlüssels nur mit Metadaten ein, `~/.claude.json` ist nach dem PRD ausgenommen. Die MCP-Einträge beider Clients sind damit nicht abgesichert. Möglich sind: so belassen, oder zusätzlich je Client eine Zeile mit dem Hash der Servernamen aufnehmen. Die zweite Option braucht Axels ausdrückliche Ausnahme von der Regel in PRD Abschnitt 14, nach der Dateien mit Zugangsdaten nur mit Metadaten eingehen und `~/.claude.json` ausgenommen ist. Das Skript müsste beide Dateien technisch ganz einlesen. Gespeichert würde nur der Hash der Servernamen. Empfehlung: die Zeile mit den Servernamen aufnehmen, wenn Axel die Ausnahme erteilt, einen vollen Hash weiter nicht. Ohne Ausnahme bleibt es beim heutigen Stand.
17. **Startskript von `grafana`.** Es nutzt die Secrets-Datei des AIOS. Empfehlung: als Klasse C führen und in Schritt 2 mit zuordnen, falls es Blockbrain-Systeme abfragt. Das bestätigt Axel.
18. **Verirrte Datei `~/.claude/x.tsv`.** Sie stammt aus einem Fehler dieser Sitzung. Empfehlung: löschen, durch Axel selbst oder nach seiner Freigabe. Der nächste Vergleich meldet sie dann als entfallen.
19. **Botticelli-Abschnitt.** Der alte Befund 6 ist weiter offen. Empfehlung: nicht in den Kern, bei Bedarf als Projektregel im Botticelli-Repo.
