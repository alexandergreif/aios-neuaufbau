# Bestandsaufnahme Kern für Schritt 2b

Stand: 10.12.2026, Repo `aios-neuaufbau`, Branch `umbau/aios-coding`, letzter Commit 64f8845. Rein lesend erhoben mit `git ls-files`, `grep`, `sed`, `cat` und einer eigenen Zählung per `python3 -B`. Keine Tests oder Repo-Skripte ausgeführt. Dateien `.env.example` wurden weder geöffnet noch durchsucht. Vermutungen sind als solche gekennzeichnet.

## 1. Paketaufbau

Versionierte Dateien unter `de/` (60) und `en/` (60):

> Berichtigung der Hauptsession vom 10.12.2026: `git ls-files de` und `git ls-files en` ergeben je 58 Dateien, nicht 60. Die Zeilen der Tabelle (40, 6, 5, 4, 2 und 1) summieren sich ebenfalls auf 58. Die Größen aus Frage 7 hat die Hauptsession nachgemessen und bestätigt.

| Unterordner de | Dateien | Unterordner en | Dateien |
| --- | --- | --- | --- |
| `de/skills/` (19 Skills) | 40 | `en/skills/` (19 Skills) | 40 |
| `de/vorlagen/` | 6 | `en/templates/` | 6 |
| `de/werkzeuge/` | 5 | `en/tools/` | 5 |
| `de/referenzen/` | 4 | `en/references/` | 4 |
| `de/konfiguration/` | 2 | `en/configuration/` | 2 |
| `de/regeln/` | 1 | `en/rules/` | 1 |

Je Skill: `SKILL.md` plus `references/prueffaelle.md` (en: `references/test-cases.md`). Drei Skills haben eine dritte Datei: `pr-review/references/allgemeiner-pr-review.md` (en `general-pr-review.md`) und `auftrag-vorbereiten/agents/openai.yaml` (en `prepare-brief/agents/openai.yaml`).

Inhalte:
- `de/werkzeuge/`: `unterlagen/render.py` (Renderer für Offline-Unterlagen, „using only the stdlib“, Zeile 2), `unterlagen/assets/layout.html`, `assets/interaction.js`, `assets/profiles/hausformat.css`, `praesentationen/check_html.py` (HTML-Prüfer ohne Zusatzpakete, Zeile 2). Beschrieben in `docs/bestand/renderer.md:3-27`. Kein Skill unter `de/skills` verweist auf `werkzeuge/`, `render.py` oder `check_html` (grep ohne Treffer).
- `de/konfiguration/`: `pfade.vorlage.json` (Schlüssel `schema_version`, `confirmed`, `language`, `clients`, `paths`) und `.env.example` (nicht geöffnet).
- `de/vorlagen/`: `profil.md`, `projekte.md`, `wissen/INDEX.md`, `wissen/notiz.md`, `projekt/PLAN.md`, `projekt/NOTIZEN.md`.
- `de/referenzen/`: `ablage.md`, `externes-schreiben.md`, `profil-und-wissen.md`, `verbindungen.md`.
- `de/regeln/kern.md`: Regelkern mit vier Abschnitten (Zeilen 5, 11, 19, 27).

Namenstabelle der Skills de/en steht in `docs/bestand/englische-fassung.md:43-63` (19 Paare, freigegeben 23.10.2026). Die beiden Zeiterfassungs-Skills sind seit 10.12.2026 entfernt (`englische-fassung.md:65`, `README.de.md:52`).

## 2. Modell des Installers

**Paketbeschreibung.** Es gibt keine handgepflegte Manifest- oder Dateiliste. Die Sprachtabelle `scripts/languages.py:112-176` legt je Sprache Quellordner (`de`/`en`), Runtime-Wurzel (`allgemein`/`general`), Kernpfad, Referenz- und Skillordner, Vorlagendateien, Konfigurations- und Profilnamen fest. Der Paketbau scannt den Sprachordner rekursiv (`scripts/build_package.py:81-136`) und filtert jede Datei über die Pfadregel `scripts/package_rules.py:36-83`. Dazu kommen genau neun feste Runtime-Skripte (`package_rules.py:8-11`, eingelesen in `build_package.py:126-134`). Erst beim Bau entsteht ein Manifest `paket.json` mit `schema_version`, `version`, `language` und `files` (Pfad plus SHA256) (`build_package.py:141-151`).

**Paketversion.** `VERSION = "0.2.0-dev"` in `scripts/build_package.py:22`. Wird in `paket.json` und in `installation.json` übernommen (`scripts/install.py:211`).

**Eigentumsstand.** Alle drei Dateien liegen im Profilordner unter `zustand/` (en `state/`), Name aus `languages.py:45,123,156`.
- `installation.json` (Erstinstallationsjournal): `schema_version` 1, `version`, `status` (installing, installed, failed), `runtime`, `clients`, `created_directories`, `created` mit Einträgen `type` (file/link), `path`, `sha256`, `inode`, `device`, `target`, `incomplete` (`scripts/install.py:210-264`). Feldprüfung in `scripts/setup_status.py:122`. Beschrieben in `docs/bestand/erstinstallation.md:23`.
- `bestand.json` (bestätigter Eigentumsstand): `schema_version` 2, `status` (installed, uninstalled), `home`, `paths`, `clients`, `bindings`, `manifest`, `manifest_sha256`, `owned`. `owned` bildet Zielpfad auf Rolle ab: `runtime_file` mit `sha256`, `client_rule` mit `client` und `sha256`, `client_link` mit `client` und `target` (`scripts/package_inventory.py:148-221`). Beschrieben in `docs/bestand/erstinstallation.md:25` und `docs/bestand/paketbetrieb.md:22-26`.
- `operation.json` (Journal für Update und Deinstallation): `schema_version` 1, `id` (UUID), `action`, `status`, `old_manifest`, `new_manifest`, `steps` je mit `status` (`scripts/package_operations.py:237-240`). Beschrieben in `docs/bestand/paketbetrieb.md:38`. Dazu `betrieb.lock` (`package_inventory.py:260-283`) und Sicherungen unter `zustand/sicherungen/<id>` (`package_operations.py:281`).

**Zielpfade.**
- Runtime: `paths.runtime` (Standard `~/aios-runtime`, `scripts/setup_profile.py:174`) mit `allgemein/...` bzw. `general/...`, `scripts/<9 Skripte>`, `AGENTS.md`, `CLAUDE.md`, `paket.json` (`build_package.py:141-151`).
- Regeldateien: `~/.claude/CLAUDE.md` und `~/.codex/AGENTS.md`, Ordner über `--claude-config-dir`/`--codex-home` änderbar (`package_inventory.py:163-176`, `install_plan.py:91-92`).
- Skill-Links (Symlinks auf `runtime/allgemein/skills/<name>`): Claude `~/.claude/skills/<name>`, Codex fest `~/.agents/skills/<name>` (`package_inventory.py:120-121,130,172-175`).
- Profil: `paths.profile` (Standard `~/aios-profile`, `setup_profile.py:175`) mit Konfiguration, `profil.md`, `projekte.md`, `wissen/INDEX.md`, `.env` (`setup_profile.py:143-154`). Ausgabe: `paths.output` (Standard `~/aios-output`, `setup_profile.py:176`), nur angelegt (`install.py:225`).

**Skill-Aufzählung.** `install_plan.skill_names` liest die direkten Unterordner von `<Paket>/<de|en>/skills`, die eine reguläre `SKILL.md` enthalten und dem Muster `[a-z0-9]+(-[a-z0-9]+)*` folgen (`scripts/install_plan.py:53-73`). Bei Update und Status werden die Namen aus dem Manifest per Regex `<skills_path>/<name>/SKILL.md` abgeleitet (`package_inventory.py:154-157`). Die Benennung je Sprache ergibt sich allein aus den Ordnernamen in `de/skills` bzw. `en/skills`. Eine Namenstabelle im Code gibt es nicht. Einzige Ausnahme ist `manual_skill` (`languages.py:142,175`). Die Tabelle existiert nur als Doku (`docs/bestand/englische-fassung.md:43-63`).

**Python.** Dokumentiert ist nur „Python 3“ (`README.md:18`, `docs/bestand/english-pilot.md:20`). `install.sh:4` ruft `python3` auf. Im Code genutzt: `str.removeprefix` (`scripts/check_local_installation.py:100`, `scripts/check_skill_loader.py:71`) setzt Python 3.9 voraus, Walross-Operator (`install.py:182`) 3.8. Vermutung: tatsächliches Minimum 3.9. Nur Standardbibliothek (Importliste: argparse, ctypes, dataclasses, fcntl, hashlib, http.server, json, pathlib, subprocess, uuid u. a., sonst nur eigene Module). Plattformbindung: `fcntl`, `ctypes` mit `renameatx_np` (macOS) bzw. `renameat2` (Linux) in `scripts/safe_files.py:105-125` und `scripts/setup_profile.py:114-128`, `sandbox-exec` in `scripts/check_client_loader.py:70`.

**Datenformate.** Gelesen und geschrieben: JSON (Konfiguration, `paket.json`, die drei Zustandsdateien), Markdown (`profil.md`, Register `projekte.md` mit Tabellenparser `scripts/check_register.py:29`), `.env` als Textzeile `BLOCKBRAIN_API_KEY=` (`setup_profile.py:148-154`). TOML und YAML werden nicht gelesen oder geschrieben. `~/.codex/config.toml`, `~/.claude/settings.json` und `~/.claude/.mcp.json` werden nur auf Existenz geprüft (`install_plan.py:139,150,179-184`).

## 3. Feste Annahmen über die Struktur

Skripte:
- `scripts/languages.py:112-176`: alle Ordner- und Dateinamen je Sprache, Runtime-Wurzel, Vorlagenliste, Pflichtreferenzen `client_test_references`, Profil- und Registerspalten, `manual_skill`.
- `scripts/languages.py:79-81,102-105`: Kern verlinkt Referenzen nur als `](../referenzen/<name>)`, wird beim Erzeugen umgeschrieben.
- `scripts/package_rules.py:8-11`: feste Liste von neun Runtime-Skripten. `:14-17` Altnamen. `:18-23` private Datei- und Ordnernamen (u. a. `projekt`, `wissen`, `zustand`), nur Vorlagenordner aus `languages.py` sind ausgenommen (`:48-61`).
- `scripts/package_rules.py:64-83`: zulässig sind nur `AGENTS.md`, `CLAUDE.md`, `scripts/<Liste>` und Pfade unter der Runtime-Wurzel.
- `scripts/build_package.py:121-134`: Paket = ein Sprachordner plus `scripts/`. `:144-147` Kern wird als `AGENTS.md` und `CLAUDE.md` erzeugt.
- `scripts/install_plan.py:53-73`: Skills nur eine Ebene tief unter `<sprache>/skills`, je Ordner `SKILL.md`.
- `scripts/package_inventory.py:104-105`: Manifest ohne Kernpfad ist ungültig. `:154-157` ohne Skill im Manifest ungültig. `:120-130` Codex-Skillbasis fest `~/.agents/skills`. `:170-172` Regeldateinamen `AGENTS.md`/`CLAUDE.md`, Claude-Skills unter `<claude>/skills`.
- `scripts/prepare_client.py:24-27`: Testarbeitsplatz aus Kern plus zwei festen Referenzen.
- `scripts/check_skill_loader.py:18-29,43,98`: liest `<sprache>/skills` rekursiv, erwartet, dass genau der `manual_skill` nicht automatisch erkannt wird.
- `scripts/check_config.py:13-17`: feste Konfigurationsfelder und Pfadbereiche.
- `scripts/setup_profile.py:174-176`: Standardpfade `~/aios-runtime`, `~/aios-profile`, `~/aios-output`.

Tests mit Zählungen oder festen Namen:
- `tests/test_english_package.py:236`: genau 19 Skill-Links je Client im echten englischen Paket.
- `tests/test_english_package.py:103`: je Client genau 1 Skill im synthetischen Paket. `:122` und `tests/test_package_operations.py:111`: genau 2 Sicherungsdateien.
- `tests/test_english_package.py:218-220`: exakte Liste des Profilordners (`.env`, `knowledge`, `paths.json`, `profile.md`, `projects.md`, `state`). `:224-225` Skillname `prepare-brief`.
- `tests/test_install_plan.py:186-196`: `prepare-brief` vorhanden, `auftrag-vorbereiten` nicht. `:57,64`: Skillnamen `tagesstart`, `terminvorbereitung`. `:53,196`: Quellpfad `runtime/allgemein/skills/` bzw. `general/skills/`.
- `tests/test_prepare_client.py:13,46,53,108`: Pfad `de/regeln/kern.md` und exakte Dateimenge des Testarbeitsplatzes.
- `tests/test_build_package.py:38,70,146-171,181-209`, `tests/test_install.py:91,94,168`, `tests/test_english_package.py:36-39,83,91,227`, `tests/test_package_operations.py:34-36,132,152,177`: Kernpfade `de/regeln/kern.md`, `allgemein/regeln/kern.md`, `en/rules/core.md`, `general/rules/core.md` und Kopfzeile „Generiert aus …“.
- `tests/test_package_rules.py:48`, `tests/test_package_inventory.py:44,202`: feste Runtime-Pfade.
- `tests/test_setup_status.py:71,89,101,109`: nur `skills > 0`, keine feste Zahl.

## 4. Agenten, Hooks, Jobs, MCP

Das Paket enthält heute keine Agentendefinitionen, keine Hooks, keine Zeitplan-Jobs und keine MCP-Server.
- Gesucht mit `git ls-files de en | grep -iE "agent|hook|cron|launch|plist|mcp|job|\.toml|\.yaml|\.yml|\.json"`: Treffer nur `de/konfiguration/pfade.vorlage.json`, `en/configuration/paths.template.json` und die zwei `agents/openai.yaml` (Codex-Skillmetadaten, keine Agenten, siehe Frage 8).
- `grep -rniE "hook|launchagent|crontab|mcpServers|\.mcp\.json|plist" de en`: nur `object_pairs_hook` in `render.py:116,224`.
- In `scripts/` werden Client-Metadaten nur beobachtet (`install_plan.py:139,150`). `check_client_loader.py:188-189` schaltet für die Ladeprobe MCP und Hooks ab.
- MCP wird nur als Dienstweg erwähnt: Planhat „per MCP als Entwurf“ in `de/referenzen/externes-schreiben.md:24` und `de/referenzen/verbindungen.md:16`.
- Geplant, nicht umgesetzt: Agenten- und Zeitplan-Mapping im Installer (`docs/PRD.md:53-55,156,202`). Es gibt keine Mapping-Datei im Repo (`git ls-files | grep -i mapping` leer).

## 5. Fähigkeiten der sechs Konnektor-Skills

Keiner der sechs Skills deklariert Fähigkeiten in einem Kopfteilfeld. Kopfteil ist nur `name` und `description` (Frage 8). Die Quellen stehen als Fließtext:
- In der `description`: `tagesstart/SKILL.md:3` (Termine, To-Dos, Jira, Nachrichten), `aufgabenassistenz/SKILL.md:3` (To Do, Kalender), `wochenplanung/SKILL.md:3` (Aufgaben, Kalender), `terminnachbereitung/SKILL.md:3` (Notizen, Transkript).
- Im Text, jeweils mit derselben Formel „nur freigegebene Quellen, fehlt eine, Lücke benennen und zuerst fragen“: `tagesstart/SKILL.md:8,10,14` (Quellenabdeckung zeigen), `terminvorbereitung/SKILL.md:8,10`, `terminnachbereitung/SKILL.md:8`, `aufgabenassistenz/SKILL.md:8,10` (Microsoft To Do als führende Liste), `wochenplanung/SKILL.md:8,10`, `wochenreview/SKILL.md:8` (alle unter `de/skills/`).
- Referenzdatei: `de/referenzen/verbindungen.md:5-24` listet gewünschte Dienste mit Umfang und Grenze und die Regel „fehlende Quelle benennen und fragen“ (`:24`). Sie wird von keinem Skill und nicht vom Kern verlinkt. Der Kern verlinkt nur `ablage.md`, `externes-schreiben.md`, `profil-und-wissen.md`. Das englische Gegenstück `en/references/connections.md` ist ebenfalls unverlinkt.

Laufzeitmeldung: keine. `scripts/setup_status.py:357` meldet nur Dateieinbindung und sagt ausdrücklich „Functional behavior, models and services unchecked“. Der Skill `aios-audit` ordnet auf Aufruf je Fähigkeit und Client einen Status zu (`de/skills/aios-audit/SKILL.md:10-19`), das ist eine Modellprüfung, kein Mechanismus. Die Deklaration je Skill und eine Laufzeitmeldung sind nur geplant (`docs/PRD.md:33`).

## 6. Projektvorlage

`de/vorlagen/projekt/PLAN.md`:

```
# Projektplan

## Ziel

Gewünschtes Ergebnis und prüfbares Abschlusskriterium.

## Aktueller Stand

Was ist belegt fertig, was bleibt offen?

## Nächster Schritt

Nächste konkrete Arbeit mit ihrem Zweck.

## Grenzen

Auftragsumfang, ausgeschlossene Aktionen und offene Freigaben.
```

`de/vorlagen/projekt/NOTIZEN.md`:

```
# Projektnotizen

## Kern

Gültige Entscheidungen, wichtige Befunde und bekannte Fehler mit nötigen Belegen. Vorschläge ausdrücklich als unbestätigt markieren.

## Verlauf

Nur wichtige Übergänge und Änderungen festhalten. Kein vollständiges Chatprotokoll.
```

`en/templates/project/PLAN.md`:

```
# Project Plan

## Goal

Desired result and a verifiable completion criterion.

## Current State

What is finished and evidenced, and what remains open?

## Next Step

Next concrete piece of work and its purpose.

## Limits

Scope of the task, excluded actions and open approvals.
```

`en/templates/project/NOTES.md`:

```
# Project Notes

## Core

Valid decisions, important findings and known errors with the necessary evidence. Mark proposals explicitly as unconfirmed.

## History

Record only important transitions and changes. No complete chat log.
```

Regel: `de/regeln/kern.md:7` (Lesen von `.aios/PLAN.md` und `.aios/NOTIZEN.md`) und `:9` (Plan und Notizen für mehrstufige Projekte führen). Englisch `en/rules/core.md:7` mit `.aios/NOTES.md`. Keine Referenz unter `de/referenzen/` nennt `.aios/` oder die Projektvorlage. `ablage.md` regelt nur Projektordner und Register (`:3-19`). Der Vorlagenpfad steht nur im Code (`scripts/languages.py:117-119,150-152`) und in `docs/bestand/englische-fassung.md:27-28`. Die Entscheidung dazu steht in `README.de.md:105,119`.

## 7. Größen für die Kontextschonung

Zählung per Python über die Dateien in Git. Beschreibungslänge in Zeichen (Unicode).

| Skill de | Zeilen | Wörter | Bytes | description |
| --- | --- | --- | --- | --- |
| aios-audit | 27 | 346 | 2885 | 163 |
| aufgabenassistenz | 14 | 234 | 2003 | 167 |
| auftrag-vorbereiten | 19 | 348 | 2859 | 181 |
| frontend-gestaltung | 14 | 213 | 1896 | 175 |
| pr-review | 16 | 320 | 2721 | 147 |
| precommit-review | 14 | 202 | 1794 | 150 |
| prompt-berater | 16 | 256 | 2162 | 220 |
| prozessanalyse | 16 | 250 | 2238 | 158 |
| recherche | 14 | 206 | 1859 | 140 |
| review-kommentare | 14 | 210 | 1743 | 165 |
| skill-builder | 20 | 309 | 2717 | 145 |
| system-retro | 14 | 184 | 1647 | 147 |
| tagesstart | 16 | 272 | 2230 | 203 |
| terminnachbereitung | 14 | 201 | 1747 | 213 |
| terminvorbereitung | 14 | 211 | 1804 | 167 |
| unterlagen | 14 | 204 | 1785 | 146 |
| use-case-konzept | 16 | 235 | 2147 | 137 |
| wochenplanung | 14 | 209 | 1879 | 150 |
| wochenreview | 14 | 184 | 1744 | 153 |

de: Beschreibung Maximum 220 (`prompt-berater`), Median 158, Summe 3127 Zeichen.

| Skill en | Zeilen | Wörter | Bytes | description |
| --- | --- | --- | --- | --- |
| aios-audit | 27 | 392 | 2635 | 160 |
| daily-briefing | 16 | 324 | 2073 | 211 |
| meeting-follow-up | 14 | 242 | 1656 | 211 |
| meeting-prep | 14 | 241 | 1678 | 178 |
| pr-review | 16 | 373 | 2595 | 156 |
| precommit-review | 14 | 254 | 1720 | 156 |
| prepare-brief | 19 | 412 | 2640 | 178 |
| presentation-materials | 14 | 236 | 1687 | 133 |
| process-analysis | 16 | 296 | 2164 | 155 |
| prompt-advisor | 16 | 296 | 1987 | 179 |
| research | 14 | 238 | 1769 | 152 |
| review-comments | 14 | 243 | 1647 | 168 |
| skill-builder | 20 | 356 | 2490 | 142 |
| system-retro | 14 | 204 | 1566 | 159 |
| task-assistant | 14 | 257 | 1840 | 167 |
| ui-design | 14 | 250 | 1737 | 174 |
| use-case-concept | 16 | 286 | 2048 | 137 |
| weekly-planning | 14 | 245 | 1713 | 142 |
| weekly-review | 14 | 216 | 1631 | 148 |

en: Beschreibung Maximum 211 (`daily-briefing`, `meeting-follow-up`), Median 159, Summe 3106 Zeichen.

Regelkern: `de/regeln/kern.md` 31 Zeilen, 1254 Wörter, 9720 Bytes. `en/rules/core.md` 31 Zeilen, 1468 Wörter, 9314 Bytes.

Startkontext: Der Installer bettet den ganzen Kern ein, er verlinkt ihn nicht. `scripts/install.py:195-206` erzeugt `~/.claude/CLAUDE.md` und `~/.codex/AGENTS.md` identisch aus Kopfkommentar „Generiert aus allgemein/regeln/kern.md. SHA256: …“ (`languages.py:99-100`), Zeile „Lokale Konfiguration: [pfade.json](…)“, Zeile „Profil: [profil.md](…)“ und dem vollständigen Kerntext mit auf absolute Runtime-Pfade umgeschriebenen Referenzlinks. Referenzen und Skills werden nicht eingebettet. Skills kommen als Symlinks hinzu. Die Runtime-Kopien `AGENTS.md`/`CLAUDE.md` nutzen nur relative Pfade (`prepare_client.py:55-60`). Vermutung zum Clientverhalten: beim Start laden beide Clients die Regeldatei und Name plus Beschreibung jedes Skills, also etwa 9,7 KB Kern plus rund 3,1 Tausend Zeichen Beschreibungen. Den Skilltext laden sie erst beim Aufruf. Das ist im Repo nicht gemessen.

Größte Zusatzdateien in Skill-Ordnern (Bytes): `de/skills/prompt-berater/references/prueffaelle.md` 2709, `en/skills/prompt-advisor/references/test-cases.md` 2569, `de/skills/auftrag-vorbereiten/references/prueffaelle.md` 2364. Größte nicht-Prüffall-Datei: `de/skills/pr-review/references/allgemeiner-pr-review.md` 1726.

## 8. Kopfteil der Skills

Alle 38 `SKILL.md` nutzen `name` und `description`. Einziges weiteres Feld ist `disable-model-invocation: true` in `de/skills/auftrag-vorbereiten/SKILL.md:4` und `en/skills/prepare-brief/SKILL.md:4`.

Nur-auf-Aufruf je Client:
- Claude Code: Kopfteilfeld `disable-model-invocation: true` (Fundstellen oben).
- Codex: `de/skills/auftrag-vorbereiten/agents/openai.yaml:1-2` und `en/skills/prepare-brief/agents/openai.yaml:1-2` mit `policy: allow_implicit_invocation: false`.
- Installer: behandelt den Skill nicht gesondert, er wird wie alle verlinkt. Der Name steht als `manual_skill` in `scripts/languages.py:142,175`. Die Ladeprobe erwartet, dass er nicht automatisch erkannt wird (`scripts/check_skill_loader.py:43,98`, `scripts/check_local_installation.py:73`).

## 9. Erweiterungspunkte

Im Paket (`de/`, `en/`) gibt es keinen Erweiterungspunkt. Die Suche nach „erweiter“, „extension“, „extras“, „zusätzliche skill“ trifft dort nur Fachtext in `skill-builder` (`de/skills/skill-builder/SKILL.md:10`, `references/prueffaelle.md:5`) und `review-kommentare`. Ein neutraler Erweiterungspunkt für Zeiterfassung, wie ihn `docs/PRD.md:28` für den Kern vorsieht, existiert nicht. Es gibt nur die Dienstzeilen zu Planhat in `externes-schreiben.md:24` und `verbindungen.md:16`.

Nennungen außerhalb des Pakets: `README.de.md:52` (Zeiterfassung als firmeninterne Erweiterung außerhalb des Repos), `docs/PRD.md:28-40,125,324,356` (Klassen A, B, C, „einzeln aktivierbare Module“, B „aus einem privaten lokalen Verzeichnis eingebunden“), `paketumfang-und-umsetzung.md:62,115` (damals: keine installierbaren Wahlmodule).

Installer: Es gibt keinen Weg für ein zweites Skill-Verzeichnis. Quelle ist fest `<Paket>/<de|en>/skills` (`install_plan.py:55`, `check_skill_loader.py:20`, `build_package.py:121-125`). Die Pfadregel lässt nur Pfade unter der einen Runtime-Wurzel und die feste Skriptliste zu (`package_rules.py:64-83`). Ein Manifest kann keine fremden Runtime-Dateien beanspruchen (Test `tests/test_package_inventory.py:135`).

## 10. Frühere Pläne zur Quellstruktur

- `docs/architektur-bilder/02-ordner.excalidraw` (Spalte „03 Strukturvorschlag“) und `docs/architektur-bilder/README.md:27,60`: ein Paket-Repository mit `allgemein/` als einziger gemeinsamer Quelle (regeln, skills, referenzen, vorlagen, konfiguration, werkzeuge), neu `allgemein/verbindungen/` für gemeinsame Dienstbeschreibungen, je ein Ordner `claude-code/` und `codex/` mit README, Adaptern und Vorlagen, `docs/einrichtung/` für Anleitungen, `docs/entwicklung/` für Entscheidungen, Inventare und Prüfungen, dazu `scripts/`, `tests/`, `install.sh`.
- Status laut README Zeile 60: „Vorschlag aus dem Gespräch, noch keine umgesetzte Migration“. Zeile 27: Zuordnung der Dateien und Prüfung von Imports, Tests und Links fehlen. Zeile 29: ein markierter verwalteter AIOS-Abschnitt in den Regeldateien ist ein nicht umgesetzter Vorschlag.
- Umgesetzt wurde stattdessen die Sprachaufteilung `de/` und `en/` mit Runtime-Wurzel `allgemein/`/`general/` (`docs/bestand/paketbau.md:12`, `docs/bestand/englische-fassung.md:3`).
- `paketumfang-und-umsetzung.md:62` hält fest, dass Gruppen nur die Entwicklungsreihenfolge bestimmen, keine Wahlmodule. `:115` verwirft „Wählbare Funktionsmodule, Basis zuerst und Erweiterung später“ zugunsten aller bestätigten Fähigkeiten (Entscheidungen 74, 75).
- `docs/bestand/` enthält keinen eigenen Strukturvorschlag, nur Beschreibungen des Ist-Stands.

## Nicht geklärt

- Tatsächliche Mindestversion von Python. Nur aus Sprachmerkmalen auf 3.9 geschlossen, nirgends festgelegt.
- Was die Clients beim Start konkret in den Kontext laden (Kern ganz, Skillbeschreibungen). Nur Vermutung aus dem Clientverhalten, im Repo nicht gemessen.
- Genaue Byte-Größe der erzeugten `CLAUDE.md`/`AGENTS.md`. Hängt von den lokalen absoluten Pfaden ab, nicht erzeugt.
- Ob `verbindungen.md` absichtlich unverlinkt ist. Keine Begründung gefunden.
- Inhalt von `.env.example` wurde bewusst nicht geprüft.
