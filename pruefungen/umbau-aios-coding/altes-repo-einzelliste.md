# Altes Repo `agentic-os`: Einzelliste für `scripts/`, `tests/` und `aios/`

Stand: 10.12.2026. Axel hat am 10.12.2026 entschieden, dass bei diesen Ordnern des alten Repos einzeln entschieden wird, was noch gebraucht wird und wohin es gehört. Diese Liste ist die Grundlage dafür. Sie ändert nichts am Bestand.

Quelle ist die beiseitegelegte Kopie unter `~/aios-backup-20261022/beiseitegelegt/agentic-os-ordner-20261023`, gelesen im Arbeitsbaum. Erfasst sind 24 Dateien unter `scripts/`, 15 unter `tests/`, 32 getrackte unter `aios/` und die ungetrackte `aios/knowledge/atrio-umstellung.md`, zusammen 72 Dateien.

Zwei Subagenten (Opus) haben die Dateien rein lesend gesichtet. Ihre Tabellen stehen in Abschnitt 3 und 4, jeweils mit ihrem eigenen Vorschlag. Nach der unabhängigen Prüfung sind dort zehn Zellen und zwei Anmerkungen berichtigt und mit „berichtigt“ gekennzeichnet. Abschnitt 1 enthält den zusammengeführten Vorschlag der Hauptsession. Wo er vom Vorschlag der Sammler abweicht, steht der Grund dabei. Die Entscheidung trifft Axel.

Klassen: A ist der allgemeine Bestand im öffentlichen Kern-Repo, B geht nach `aios-privat`, C nach `aios-blockbrain`. „Backup“ heißt: Die Datei bleibt, wo sie ist, und wird nicht übernommen.

## Entscheidung von Axel am 10.12.2026

Axel hat den Vorschlag aus Abschnitt 1 am 10.12.2026 mittags entschieden. Die Abschnitte 1 bis 4 bleiben als Grundlage dieser Entscheidung unverändert stehen.

| Gruppe | Dateien | Entscheidung |
| --- | --- | --- |
| 1 | 11 | bestätigt, geht nach C |
| 2 | 6 | bleibt im Backup. Der „AIOS Blockbrain Pilot“ wird nicht weiter gepflegt. Axel löscht ihn später und baut im nächsten Jahr mit dem neuen AIOS etwas Neues |
| 3 | 3 | Abgleich erlaubt und erledigt, siehe `profil-abgleich.md`. Kopiert wird nichts |
| 4 | 2 | bestätigt, wird in Schritt 2 geprüft |
| 5 | 50 | bestätigt, bleibt im Backup |

Damit bleiben 56 der 72 Dateien im Backup. Lesart der Hauptsession: Auch das Pilotpaket `runtimes/blockbrain/` bleibt im Backup. Die ganze beiseitegelegte Kopie ist seit dem 10.12.2026 zusätzlich im privaten Repo `alexandergreif/agentic-os-archiv` gesichert.

## 1. Vorschlag der Hauptsession

| Gruppe | Dateien | Vorschlag |
| --- | --- | --- |
| 1 | 11 | nach C |
| 2 | 6 | Pilotpaket, eine Frage an Axel |
| 3 | 3 | Abgleich mit dem Profil |
| 4 | 2 | Kandidaten für den Kern, Entscheidung in Schritt 2 |
| 5 | 50 | bleibt im Backup |

### Gruppe 1: nach C

| Nr. | Datei | Grund |
| --- | --- | --- |
| S14 | `scripts/pruefe_wissensaufbau.py` | prüft Importliste und Einträge eines Wissensaufbaus vor dem Upload, auch auf Geheimnisse. Gehört zum Knowledge-MCP. Der Kunden-Standardwert muss vorher heraus |
| T14 | `tests/test_pruefe_wissensaufbau.py` | Test zu S14 |
| T7 | `tests/test_arbeitsspuren.py` | Test zum Sammelskript der Zeiterfassung. Zeiterfassung ist C. Nur zusammen mit `skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py` sinnvoll, dessen Übernahme Eintrag 109 der Übernahmeliste bestätigt hat |
| K21 | `aios/references/aios-wissensretriever-systemprompt.md` | Systemprompt des Retrieval-Bots, gehört zum Knowledge-MCP |
| K29 | `aios/references/wissen.md` | Nutzungs- und Aufnahmeregeln für den Knowledge-MCP, ergänzt dessen README |
| K25 | `aios/references/kundenfarben.md` | Farbpaletten von Arbeitgeber und Kunden als Datenquelle für den Renderer |
| K27 | `aios/references/schulungsquellen.md` | Katalog interner Fundorte für Kundenunterlagen |
| K7 | `aios/context/about-business.md` | Geschäfts- und Kundenkontext, ungeprüfter Entwurf vom September |
| K16 | `aios/context/schulungen.md` | Arbeitsstand für Schulungspakete mit Hausformat |
| K33 | `aios/knowledge/atrio-umstellung.md` | Lagebild zur neuen Plattform des Arbeitgebers, bisher ungetrackt |
| K19 | `aios/knowledge/team-brain-lesefassung.md` | kommentierte Lesefassung eines Foliensatzes aus dem Arbeitsumfeld zu einem Produktthema des Arbeitgebers |

K7, K16, K19 und K33 sind Wissen und kein Werkzeug. Ob sie als Dateien in `aios-blockbrain` liegen oder nur in den Wissensspeicher gehen, wird in Schritt 5 entschieden. K7 ist vorher auf Aktualität zu prüfen.

Abweichung von den Sammlern: K19 stand dort auf B als Wissensnotiz für das Profil. Der Inhalt betrifft ein Produktthema des Arbeitgebers und stammt aus einem Dokument eines Kollegen, deshalb steht die Datei hier bei C. Das README des Knowledge-MCP belegt für das Ausgangsdokument nur einen Verarbeitungstest vom 20.09. Ob Dokument oder Lesefassung heute im Wissensspeicher liegen, ist nicht geprüft.

### Gruppe 2: Pilotpaket

| Nr. | Datei | Aufgabe |
| --- | --- | --- |
| S4 | `scripts/blockbrain_persoenliche_skills.py` | schreibt die persönlichen Blockbrain-Skills aus `runtimes/blockbrain/personal-skills` |
| T8 | `tests/test_blockbrain_persoenliche_skills.py` | Test zu S4 |
| S6 | `scripts/check-aios-prompt-readback.mjs` | vergleicht Prompt und Skills des Piloten zeichengenau mit dem lokalen Paket |
| S20 | `scripts/test-blockbrain-aios.mjs` | Rauchtests des installierten Piloten mit synthetischen Fällen |
| S11 | `scripts/lib/blockbrain-gateway.mjs` | Gateway-Zugang, den S6 und S20 brauchen |
| T1 | `tests/blockbrain_gateway.test.mjs` | Test zu S11 |

Diese sechs Dateien pflegen und prüfen den Agenten „AIOS Blockbrain Pilot“. Er ist das Ziel des Steuerwegs. Seine Definition (Systemprompt, Manifest, Installationsskript, Skills) liegt nur im alten Repo unter `runtimes/blockbrain/` und nicht in `~/aios-extras`. Dieser Ordner ist als C zugeordnet.

Frage an Axel: Wird der Pilot weiter aus diesem Paket gepflegt? Empfehlung: ja, und dann gehen die sechs Dateien zusammen mit `runtimes/blockbrain/` als eine Einheit nach C. Sonst bleiben sie im Backup. S4 schreibt über das alte Aktionsjournal `aktionen.py`. Bei einer Übernahme wird es auf das Journal des Steuerwegs umgestellt. Die Sammler hatten S6, S11 und T1 dem Backup zugeordnet, weil sie am alten Pilotpaket hängen. Das stimmt, spricht aber für eine gemeinsame Entscheidung mit dem Paket. S20 und T1 enthalten ein Kundenkürzel in Testtexten und Variablennamen. Das ist bei einer Übernahme zu bereinigen.

### Gruppe 3: Abgleich mit dem Profil

| Nr. | Datei | Inhalt |
| --- | --- | --- |
| K8 | `aios/context/about-me.md` | ungeprüfter Entwurf zu Arbeitsrhythmus und wiederkehrenden Tätigkeiten |
| K9 | `aios/context/arbeitsweise.md` | bestätigte Arbeitsweise: Zeiten, Kapazität, Aufgabenlogik, Ton |
| K12 | `aios/context/kunden-pfade.md` | altes Kundenregister mit Kürzel, Ordner, Repo und Status |

Das sind persönliche Daten. Sie gehören in das Profil außerhalb jedes Repos. Das Profil ist seit dem Neuaufbau neu aufgebaut und enthält bereits `profil.md` und `projekte.md`. Empfehlung: nichts kopieren. Stattdessen einmal lesend mit dem heutigen Profil abgleichen. Das Ergebnis ist eine Liste dessen, was dort nachweislich fehlt. Dafür braucht die Hauptsession Axels Erlaubnis, `profil.md` und `projekte.md` im Profil zu lesen. Nachgetragen wird erst nach Axels Bestätigung je Punkt. Das Profil ist laut PRD bis zur Freigabe von Schritt 7 gesperrt, ein früheres Nachtragen bräuchte seine ausdrückliche Ausnahme. Die Sammler hatten die drei Dateien pauschal dem Profil zugeordnet.

### Gruppe 4: Kandidaten für den Kern

| Nr. | Datei | Stand |
| --- | --- | --- |
| K28 | `aios/references/slack-suche.md` | allgemeines Vorgehen für die Slack-Suche, frei von Kunden- und persönlichen Daten, im Kern ohne Gegenstück. Offen ist, ob der Kern es nach dem PRD-Grundsatz „Nur behalten, was das Modell nicht von selbst leistet“ braucht |
| T15 | `tests/test_use_case_konzept.py` | Test zum Konzept-Renderer des alten Skills. Der Kern hat den Skill ohne Renderer. Eintrag 105 der Übernahmeliste führt die Rendererprüfung als offen |

Über den allgemeinen Bestand entscheidet Schritt 2. Empfehlung: beide dort als Kandidaten prüfen. T15 kommt nur mit, wenn der Konzept-Renderer übernommen wird. Zwei Ideen ohne Dateiübernahme kommen dazu: die Prüfer für feste Ausgabeziele und für den Aufbau der Arbeitsdateien (S12, S13), die für den Kern neu geschrieben werden müssten, und die Detailregeln zu Längen und Verdichtung der Arbeitsdateien aus K22.

### Gruppe 5: bleibt im Backup

| Grund | Dateien |
| --- | --- |
| einmalige Läufe, Diagnosen, Reparaturen und Spikes am alten Piloten | S2, S3, S7, S8, S9, S10, S15, S16, S17, S18, S19, S23 |
| durch den Kern ersetzt (Paketbau, Installer, Ladeprüfungen, Renderer, Regeln, Vorlagen, Skills) | S1, S21, S22, T3, T4, T9, T10, K1, K2, K4, K6, K10, K13, K15, K22, K24, K30, K31, K32 |
| durch `~/aios-extras` ersetzt (Steuerweg, Knowledge-MCP) | S5, T2, T6, S24, K23 |
| Format passt nicht mehr zum Kern | S12, S13, T12, T13 |
| Modellcheck entfällt laut Entscheidung vom 10.12.2026 | T11, K26 |
| Historie oder alte Struktur des alten Repos | K3, K5, K11, K14, K17, K18, K20 |
| folgt einem Skript ohne Übernahmeentscheidung | T5 |

Abweichungen von den Sammlern: T5 stand dort auf B, weil es dem Sammelskript `retro.py` folgt. Für `retro.py` gibt es keine Übernahmeentscheidung, und die Kern-Skills `system-retro` und `wochenreview` arbeiten ohne Skript.

Eine offene Einzelfrage zu S5: Die uncommittete Aktion für Antwort-Entwürfe (`mail.reply-draft`) hat im Steuerweg-MCP kein Gegenstück. Wer sie braucht, müsste sie dort nachbauen.

## 2. Funde der Sichtung

Keys oder Tokens im Klartext wurden nicht gefunden. Gemeldet werden nur Datei und Zeile.

- Hosts unter der Domain des Arbeitgebers stehen in zwölf Dateien, zusammen acht verschiedene. Ob ein Host nur intern erreichbar ist, ist nicht geprüft. Nicht mitgezählt sind die öffentliche Website in `aios/references/kundenfarben.md` (Zeilen 9 und 26) und die Jira-Adresse beim Anbieter in `aios/connections.md` (Zeile 25). Die Fundstellen der zwölf Dateien: `scripts/lib/blockbrain-gateway.mjs` (Zeilen 3 bis 6, 26 und 29), `scripts/inspect-blockbrain-runtime.mjs` (Zeile 6), `scripts/read-pilot-files.mjs` (Zeile 15), `scripts/read-aios-native-files.mjs` (Zeile 20), `scripts/blockbrain_persoenliche_skills.py` (Zeile 176), `scripts/spike_kb_access.py` (Zeile 96), `scripts/update-blockbrain-pilot.mjs` (Zeile 13), `tests/blockbrain_gateway.test.mjs` (Zeilen 8, 18 und 20), `tests/blockbrain_pilot.test.mjs` (Zeilen 48 und 49), `aios/connections.md` (Zeilen 33 und 34), `aios/references/blockbrain-steuerung.md` (Zeilen 3, 9, 13 bis 16 und 18) und `aios/knowledge/atrio-umstellung.md` (Zeilen 7 und 122).
- Einer dieser Hosts ist eine Organisations-Domain. Sie steht als fester Wert in drei Dateien: `scripts/update-blockbrain-pilot.mjs` Zeile 13 (dort als erwarteter Vergleichswert), `aios/connections.md` Zeile 33 und `aios/references/blockbrain-steuerung.md` Zeile 3. Alle drei liegen mit Commit `9b47a19` auf dem Remote-Stand des alten Repos. Es ist kein Zugang. Im Kern-Repo kommt der Wert weder im aktuellen Stand noch in der Historie vor. In `~/aios-extras` steht er auf `main` in einer Datei und auf `persoenlich/steuerweg` in fünf Dateien, dazu kommen dort zwei Zahlenkennungen, die als Organisation bezeichnet sind. Die Fundstellen stehen in `.aios/NOTIZEN.md`.
- Kundenkürzel stehen in `scripts/pruefe_wissensaufbau.py`, `tests/test_pruefe_wissensaufbau.py`, `tests/test_arbeitsspuren.py` (Zeilen 42 und 116) und `tests/blockbrain_pilot.test.mjs` (Zeile 28).
- Ein weiteres Kürzel steht im Dateinamen von S10 und ist dort mit `<Kunde>` maskiert. Es ist als Kunde belegt, weil es auch im alten Kundenregister `aios/context/kunden-pfade.md` Zeile 13 steht. Dasselbe Kürzel steht in `scripts/restore-aios-tool-mode.mjs` (Zeile 14), `scripts/test-blockbrain-aios.mjs` (Zeilen 31, 36 und 134), `tests/blockbrain_gateway.test.mjs` (Zeilen 25 und 30), `tests/blockbrain_pilot.test.mjs` (Zeilen 48 und 50), `tests/test_kundenunterlage.py` (Zeile 97) und in elf Dateien unter `aios/`.
- Personenbezug: `scripts/aios_plugin.py` Zeile 62 (eigener Name), `scripts/test_aios_plugin_live.py` Zeile 17 (persönlicher Pfad), `aios/references/blockbrain-steuerung.md` ab Zeile 68 (eine dritte Person mit vollem Namen, von der Prüfung nicht nachgeprüft).
- `aios/references/schulungsquellen.md` enthält zwei lange Zahlenkennungen, vermutlich interne Dokumentkennungen.

Für alles, was aus dieser Liste nach C geht, gilt deshalb: Es bleibt in privaten Repos. In den Kern kommt nichts davon ohne Bereinigung.

Grenzen der Sichtung: Die Skripte, denen T5, T7 und T15 folgen (`retro.py`, `arbeitsspuren.py`, Konzept-Renderer), und der Ordner `runtimes/blockbrain/` lagen außerhalb des Umfangs. Das Profil wurde nicht gelesen. Der Personenbezug bei K8, K16, K25 und K27 ist nur über einen Namensabgleich geprüft. Bei den Sammlern sind in einzelnen Werkzeugausgaben Kunden- und Personennamen erschienen, in den Tabellen und Berichten steht davon nichts.

## 3. Tabelle der Sammler: `scripts/` und `tests/`

Quelle: `~/aios-backup-20261022/beiseitegelegt/agentic-os-ordner-20261023`, getrackte Dateien unter `scripts/` (24) und `tests/` (15). Größe in Bytes im Arbeitsbaum. Stand der Sichtung: 10.12.2026, rein lesend.

Abkürzungen: BB = Blockbrain-API oder Blockbrain-Systeme. „Pilot-Ordner“ = `runtimes/blockbrain/.local/` mit Zustand und Konfiguration des alten Pilots. „knowledge-src“ = `mcp/knowledge/src/` im alten Repo (heute in aios-extras). „Gegenstück“ meint gleiche oder ähnliche Aufgabe.

| Nr. | Pfad | Größe | letzter Commit | Zweck | hängt ab von | Gegenstück im Kern | Gegenstück in aios-extras | Kundenbezug | Vorschlag und Grund |
|---|---|---|---|---|---|---|---|---|---|
| S1 | `scripts/aios_plugin.py` | 12636 | 2026-10-18 | Stellt ein geprüftes AIOS-Plugin-Release aus `distribution/aios/plugins/aios` versioniert und unveränderlich in `~/aios-runtime` bereit. | alte Pfade (`distribution/`, `~/aios-runtime/releases`), Plugin-Mechanik von Claude Code, persönlicher Name in Zeile 62 | `scripts/build_package.py`, `scripts/install.py`, `scripts/update.py`, `scripts/package_operations.py` | keins | nein | bleibt im Backup, weil der Kern einen eigenen Paketbau und Installer hat |
| S2 | `scripts/audit-blockbrain-aios.mjs` | 2350 | 2026-10-03 | Einmalige Bestandsaufnahme von Agent, Bot und Skills des Blockbrain-Piloten vor dem Upgrade auf 0.2. | BB, Pilot-Ordner, knowledge-src, `scripts/lib/blockbrain-gateway.mjs`, Token aus der Secrets-Datei | keins | keins (nutzt `mcp/knowledge/src/blockbrain.ts`, das jetzt dort liegt) | nein | bleibt im Backup, weil einmaliger Lauf für eine alte Pilotversion |
| S3 | `scripts/audit-portable-pilot.mjs` | 1774 | 2026-10-03 | Einmaliger Abgleich des Pilot-Soll-Stands aus `distribution/aios/blockbrain` mit dem Ist-Stand in Blockbrain, Basis 0.3. | BB, Pilot-Ordner, `distribution/aios/blockbrain/install.mjs`, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil einmalige Basisaufnahme einer alten Pilotversion |
| S4 | `scripts/blockbrain_persoenliche_skills.py` | 9517 | 2026-10-03 | Plant und schreibt persönliche Blockbrain-Skills aus `runtimes/blockbrain/personal-skills` über das Aktionsjournal. | BB (Gateway, interne Adresse in Zeile 176), Planhat (Standard-Auftragskennung für Planhat-Skills), persönlicher Token, `skills/aios-assistent/scripts/aktionen.py`, alte Pfade `runtimes/` | keins | keins (`lib/bbapi/bbapi.py` ist nur ein allgemeiner Gateway-Client) | nein | C, weil Blockbrain-Anbindung mit Planhat-Bezug |
| S5 | `scripts/blockbrain_pilot.mjs` | 26655 | 2026-10-18, dazu uncommittete Änderung | Alter Steuerweg aus Claude Code und Codex in den Blockbrain-Piloten: lesen, Aktionen planen, ausführen und nachlesen. Uncommittet kommen `mail.draft` und `mail.reply-draft` dazu. | BB, Secrets-Datei, Pilot-Ordner, `aktionen.py`, Outlook-Werkzeuge des Piloten | keins | `mcp/steuerweg/` (`src/actions.ts`, `src/runner.ts`, `src/journal.ts`, `src/gateway.ts`) | nein | bleibt im Backup, weil das Steuerweg-MCP (C) ihn ersetzt. Ausnahme: der Antwort-Entwurf fehlt dort |
| S6 | `scripts/check-aios-prompt-readback.mjs` | 2310 | 2026-10-03 | Liest Prompt und Skills des Piloten zurück und vergleicht sie zeichengenau mit dem lokalen Paket. | BB, Pilot-Ordner, `runtimes/blockbrain/system-prompt.md` und `manifest.json`, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil an das alte Pilotpaket gebunden |
| S7 | `scripts/inspect-aios-owner.mjs` | 1022 | 2026-10-03 | Prüft einmalig, ob das eigene Konto Eigentümer des Pilot-Skills ist. | BB, Pilot-Ordner, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil einmalige Diagnose |
| S8 | `scripts/inspect-blockbrain-pilot.mjs` | 1338 | 2026-10-03 | Gibt die Struktur der ersten Pilot-Unterhaltung und des gewählten Skills aus. | BB, Pilot-Ordner, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil einmalige Diagnose |
| S9 | `scripts/inspect-blockbrain-runtime.mjs` | 2002 | 2026-10-03 | Prüft lesend Erreichbarkeit und Antwortform zentraler Blockbrain-Routen für das eigene Konto. | BB (interne Adresse in Zeile 6), Konfiguration des Knowledge-MCP, knowledge-src, Gateway-Lib | keins | keins (`tools/route-audit/route_audit.py` prüft Routen statisch) | nein | bleibt im Backup, weil einmalige Diagnose mit altem Hostnamen |
| S10 | `scripts/inspect-<Kunde>-training-runs.mjs` | 3679 | 2026-10-03 | Sichert zwei benannte Test-Unterhaltungen eines Trainingsfalls aus dem Piloten als private JSON-Datei. | BB, Pilot-Ordner, knowledge-src, Gateway-Lib | keins | keins | ja (berichtigt: Das Kürzel in Dateiname und Suchbegriff steht auch im alten Kundenregister K12) | bleibt im Backup, weil einmalige Beweissicherung |
| S11 | `scripts/lib/blockbrain-gateway.mjs` | 1853 | 2026-10-03 | Gemeinsamer Gateway-Zugang der alten Blockbrain-Skripte: Token laden und alte Direkt-Hosts auf Gateway-Pfade abbilden. | BB (interne Adressen in Kommentarzeilen 3 bis 6, berichtigt: auch in den Zeilen 26 und 29), Secrets-Datei, `scripts/blockbrain_pilot.mjs` | keins | `lib/bbapi/bbapi.py`, `mcp/steuerweg/src/gateway.ts`, `tools/route-audit/route_audit.py` | nein | bleibt im Backup, weil nur alte Skripte es nutzen und aios-extras eigene Gateway-Clients hat |
| S12 | `scripts/pruefe_ablage.py` | 12771 | 2026-10-18 | Statischer Prüfer, der feste Ausgabeziele (`output/`, alte Archive) in Skills und das Projektregister meldet. | alte Pfade (`~/aios/archives`, `output/`, Registerspalten des alten Formats) | teilweise `scripts/check_register.py` (nur Registerprüfung) | keins | nein (nur allgemeine Kundenregeln) | bleibt im Backup, weil Regeln und Registerformat auf das alte Repo zugeschnitten sind |
| S13 | `scripts/pruefe_arbeitsdateien.py` | 4724 | 2026-10-03 | Prüft Aufbau und Länge von `.aios/PLAN.md` und `.aios/NOTIZEN.md` eines Projekts. | alte Arbeitsdatei-Vorgaben (Abschnitte „Aktuell“, „Später“, Kopfzeile mit Branch und Commit), Git | keins (nur Vorlagen `de/vorlagen/projekt/PLAN.md` und `NOTIZEN.md` mit anderen Abschnitten) | keins | nein | bleibt im Backup, weil das Format nicht mehr zu den Kernvorlagen passt |
| S14 | `scripts/pruefe_wissensaufbau.py` | 8066 | 2026-10-03 | Prüft Import-Liste und Einträge eines Wissensaufbaus vor dem Upload, auch auf Geheimnisse. | Knowledge-Import, Kundenkürzel als Standardwert | keins | keins | ja | C, weil Wissensaufbau für den Knowledge-MCP mit Kundenvorgabe |
| S15 | `scripts/read-aios-native-files.mjs` | 2542 | 2026-10-03 | Lädt von Pilot-Testläufen erzeugte Dateien herunter und legt sie privat ab. | BB (Media-Route, berichtigt: Adresse in Zeile 20), Pilot-Ordner, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil an alte Testläufe gebunden |
| S16 | `scripts/read-pilot-files.mjs` | 1723 | 2026-10-03 | Lädt die drei Ergebnisdateien der ersten Pilot-Testläufe 0.1.0 und 0.1.1 herunter. | BB (interne Adresse in Zeile 15, berichtigt), Pilot-Ordner, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil an alte Testläufe gebunden |
| S17 | `scripts/restore-aios-tool-mode.mjs` | 3037 | 2026-10-03 | Einmalige Reparatur des Werkzeugmodus im Piloten nach dem Prompt-Update 0.2.3. | BB, Pilot-Ordner, `runtimes/blockbrain/install.mjs`, knowledge-src, Gateway-Lib | keins | keins | ja (berichtigt: Kundenkürzel in Zeile 14) | bleibt im Backup, weil einmalige Reparatur |
| S18 | `scripts/run-blockbrain-pilot.mjs` | 6476 | 2026-10-03 | Startet den ersten synthetischen Funktionstest im Piloten und hält den Verlauf fest. | BB, Pilot-Ordner, knowledge-src, Gateway-Lib | keins | keins | nein | bleibt im Backup, weil Test einer alten Pilotversion |
| S19 | `scripts/spike_kb_access.py` | 7581 | 2026-10-03 | Spike, ob ein persönlicher Token die Knowledge-Service-Route mit v2-Suchparametern durchläuft. | BB (interne Adresse in Zeile 96), Secrets-Datei | keins | `mcp/knowledge/src/blockbrain.ts` (ähnliche Aufgabe im fertigen MCP) | nein | bleibt im Backup, weil abgeschlossener Spike |
| S20 | `scripts/test-blockbrain-aios.mjs` | 19975 | 2026-10-03 | Native Rauchtests des installierten Piloten mit synthetischen Fällen, je Lauf eine isolierte Unterhaltung. | BB, Pilot-Ordner, `runtimes/blockbrain/install.mjs`, knowledge-src, Gateway-Lib | keins | keins | ja (berichtigt: Kundenkürzel in den Zeilen 31, 36 und 134, sonst fiktive Musterfirma) | C, weil wiederverwendbare Testfälle für den Blockbrain-Piloten |
| S21 | `scripts/test-skill-behavior.mjs` | 3914 | 2026-10-03 | Verhaltenstest zweier alter Skills über `claude -p` mit synthetischen Szenarien. | Claude-Code-CLI, alte Pfade (`skills/`, `output/`), alte Skills ohne Gegenstück | `tests/verhalten/faelle.json`, `pruefungen/modelltests-en-0-2-0/claude/run_claude.py` | keins | nein | bleibt im Backup, weil die getesteten Skills und der Ablauf ersetzt sind |
| S22 | `scripts/test_aios_plugin_live.py` | 13396 | 2026-10-18 | Native Claude-Skilltests eines bereitgestellten Plugin-Releases in einer Sandbox mit gesperrtem Altbestand. | Plugin-Mechanik von Claude Code, `~/aios-runtime/releases`, persönliche Pfade (Zeile 17), `sandbox-exec` | `scripts/check_skill_loader.py`, `scripts/check_local_installation.py`, `pruefungen/modelltests-en-0-2-0/claude/run_claude.py` | keins | nein | bleibt im Backup, weil der Kern eigene Ladeprüfungen und Modelltests hat |
| S23 | `scripts/update-blockbrain-pilot.mjs` | 4415 | 2026-10-03 | Einmalige Pilot-Revision auf 0.1.1 mit Journal. | BB, Pilot-Ordner, `runtimes/blockbrain/install.mjs`, Tenant-Domain im Klartext (Zeile 13, danach nicht weitergelesen) | keins | keins | nein | bleibt im Backup, weil einmaliges Upgrade |
| S24 | `scripts/verify-direct-retrieval.mjs` | 2795 | 2026-10-03 | Live-Nachweis, dass die direkte Dokumentsuche des Knowledge-MCP ohne Bot funktioniert. | BB, knowledge-src (`blockbrain.ts`, `store.ts`, `service.ts`), Gateway-Lib | keins | `mcp/knowledge/verify-live-search.mjs` | nein | bleibt im Backup, weil das MCP in aios-extras eine eigene Live-Prüfung hat |
| T1 | `tests/blockbrain_gateway.test.mjs` | 1877 | 2026-10-03 | Testet Pfadabbildung und Token-Laden von `scripts/lib/blockbrain-gateway.mjs`. | S11, BB-Adressen als Testwerte | keins | teilweise `lib/bbapi/tests/test_bbapi.py` | ja (berichtigt: Kundenkürzel in Variablennamen, Zeilen 25 und 30) | bleibt im Backup, weil es S11 folgt |
| T2 | `tests/blockbrain_pilot.test.mjs` | 14506 | 2026-10-18, dazu uncommittete Änderung | Testet Planung, Stream-Auswertung und Nachlesen des alten Steuerwegs, uncommittet zusätzlich die Entwürfe. | S5, `aktionen.py`, berichtigt: BB-Adresse in den Zeilen 48 und 49 | keins | `mcp/steuerweg/test/` (`actions`, `runner`, `journal`, `stream`) | ja (Kundenkürzel in einem Variablennamen, Zeile 28, berichtigt: ein weiteres in den Zeilen 48 und 50) | bleibt im Backup, weil es S5 folgt |
| T3 | `tests/test_aios_plugin.py` | 12174 | 2026-10-18 | Testet Release-Bereitstellung, Unveränderlichkeit und Transaktionen von S1. | S1 | `tests/test_build_package.py`, `tests/test_package_operations.py`, `tests/test_update_compatibility.py` | keins | nein | bleibt im Backup, weil es S1 folgt |
| T4 | `tests/test_aios_plugin_live.py` | 2278 | 2026-10-18 | Testet die Auswertung der Live-Belege von S22 ohne echten Lauf. | S22, alter Pfad `output/` | keins direkt (Ladeprüfungen siehe S22) | keins | nein | bleibt im Backup, weil es S22 folgt |
| T5 | `tests/test_aios_retro.py` | 27959 | 2026-10-18 | Testet `skills/aios-retro/scripts/retro.py`, das Claude- und Codex-Sitzungsprotokolle für Retro und Wochenreview auswertet. | `retro.py` (nicht im Sichtungsumfang), Protokollformate von Claude Code und Codex. Zeile 416 enthält nur einen Platzhalter-Schlüssel für einen Schwärzungstest | keins (Skill `system-retro` und `wochenreview` ohne Skript) | keins | nein | B, weil es dem persönlichen Sammeljob `retro.py` folgt (unsicher) |
| T6 | `tests/test_aktionen.py` | 11893 | 2026-10-03 | Testet das alte Aktionsjournal `skills/aios-assistent/scripts/aktionen.py` mit isolierten Journalen. | `aktionen.py` | keins | `mcp/steuerweg/test/journal.test.ts` | nein | bleibt im Backup, weil das Steuerweg-Journal es ersetzt (unsicher wegen S4) |
| T7 | `tests/test_arbeitsspuren.py` | 12103 | 2026-10-03 | Testet das Sammelskript der Zeiterfassung `skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py`. | `arbeitsspuren.py`, Zeiterfassung | keins (Skill `zeiterfassung-vorbereiten` ohne Skript) | keins | ja (Kundenkürzel im Testpfad, Zeilen 42 und 116) | C, weil Zeiterfassung |
| T8 | `tests/test_blockbrain_persoenliche_skills.py` | 5179 | 2026-10-03 | Testet S4 mit gefälschter API und temporärem Journal. | S4, `aktionen.py` | keins | keins | nein | C, weil es S4 folgt |
| T9 | `tests/test_install.py` | 3429 | 2026-10-03 | Testet das alte `install.sh` mit Verlinkung für Claude und Codex. | altes `install.sh` | `tests/test_install.py` (eigener Installer) | keins | nein | bleibt im Backup, weil der Kern eigene Installer-Tests hat |
| T10 | `tests/test_kundenunterlage.py` | 8698 | 2026-10-03 | Testet den alten Renderer `skills/kundenunterlage/scripts/render.py` mit synthetischen Daten. | alter Renderer | `tests/test_renderer_adoption.py` für `de/werkzeuge/unterlagen/render.py` | keins | ja (berichtigt: Kundenkürzel in Zeile 97, sonst Musterkunde) | bleibt im Backup, weil der Renderer samt Tests im Kern übernommen ist |
| T11 | `tests/test_model_review.py` | 9110 | 2026-10-03 | Testet den monatlichen Modellcheck `skills/aios-wochenreview/scripts/model_review.py`. | `model_review.py`, Claude-CLI | keins | keins | nein | bleibt im Backup, weil `model_review.py` laut Notizen im Backup bleibt |
| T12 | `tests/test_pruefe_ablage.py` | 9067 | 2026-10-18 | Testet S12 an künstlichen Skills. | S12, alter Pfad `output/` | keins | keins | nein | bleibt im Backup, weil es S12 folgt |
| T13 | `tests/test_pruefe_arbeitsdateien.py` | 5788 | 2026-10-03 | Testet S13 mit Beispiel-Plänen. | S13, Git | keins | keins | nein | bleibt im Backup, weil es S13 folgt |
| T14 | `tests/test_pruefe_wissensaufbau.py` | 8174 | 2026-10-03 | Testet S14 mit Beispiel-Importlisten. | S14 | keins | keins | ja (Kundenkürzel vielfach) | C, weil es S14 folgt |
| T15 | `tests/test_use_case_konzept.py` | 14817 | 2026-10-03 | Testet Ausgabe und Sicherheit des Konzept-Renderers `skills/use-case-konzept/scripts/render.py` mit synthetischen Daten. | Konzept-Renderer (nicht im Sichtungsumfang) | keins (Skill `use-case-konzept` ohne Renderer) | keins | nein (Musterkunde) | A, falls der Konzept-Renderer in den Kern kommt (unsicher) |

**Summe je Vorschlag:** A 1, B 1, C 6, bleibt im Backup 31 (scripts: C 3, Backup 21. tests: A 1, B 1, C 3, Backup 10).

### Unsichere Fälle

- S5 `blockbrain_pilot.mjs` und T2: Der Steuerweg ist als C entschieden, das Steuerweg-MCP in aios-extras ersetzt das alte Skript aber weitgehend. Die uncommittete Aktion `mail.reply-draft` hat dort kein Gegenstück, `mail.draft` schon. Wer den Antwort-Entwurf braucht, müsste ihn ins MCP übernehmen, sonst reicht das Backup.
- S11 `lib/blockbrain-gateway.mjs` und T1: Das Blockbrain-Gateway ist als C entschieden. Diese JS-Hilfsdatei nutzen aber nur die alten Pilotskripte, und aios-extras hat mit `lib/bbapi/bbapi.py` und `mcp/steuerweg/src/gateway.ts` eigene Clients.
- S20 `test-blockbrain-aios.mjs`: C nur sinnvoll, wenn das alte Pilotpaket `runtimes/blockbrain/` ebenfalls nach C wandert, sonst fehlt seine Grundlage. Datei nur stichprobenartig auf Kundennamen geprüft. Berichtigt: Das Kürzel aus S10 steht dort in drei Zeilen.
- S4 und T6: S4 schreibt über `aktionen.py`. Geht S4 nach C, braucht es entweder `aktionen.py` samt T6 dort oder einen Umbau auf das Steuerweg-Journal.
- S10: Berichtigt. Das Kürzel im Dateinamen steht auch im alten Kundenregister (K12) und ist damit als Kunde belegt. Es bleibt mit `<Kunde>` maskiert.
- S12 und S13: Die Prüfidee (feste Ausgabeziele, Aufbau der Arbeitsdateien) wäre allgemein nützlich, die Dateien passen aber nicht zum heutigen Kernformat. Für A wäre eine Neufassung nötig.
- T5: Richtet sich nach `retro.py`, das nicht im Umfang lag. Dafür gibt es keine belegte Entscheidung. Als allgemeiner Sammler wäre auch A denkbar.
- T15: Richtet sich nach dem Konzept-Renderer, der im Kern fehlt. Bleibt er draußen, gehört der Test ins Backup.

## 4. Tabelle der Sammler: `aios/`

Quelle: `~/aios-backup-20261022/beiseitegelegt/agentic-os-ordner-20261023`, 32 getrackte Dateien unter `aios/` plus die ungetrackte `aios/knowledge/atrio-umstellung.md`. `about-business.md` und `kunden-pfade.md` im uncommitteten Stand des Arbeitsbaums gelesen. Größe in Bytes im Arbeitsbaum. Kern = `~/aios-neuaufbau`, Extras = `~/aios-extras` (nur getrackte Dateien). Das Profil wurde nicht gelesen.

| Nr. | Pfad | Größe | letzter Commit | Zweck | Art des Inhalts | Gegenstück im Kern | Gegenstück in aios-extras oder Profil | Kundenbezug | Personenbezug | Vorschlag und Grund |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| K1 | `aios/ZIEL.md` | 4404 | 2026-10-03 | Zielbild des alten AIOS mit vier Fähigkeiten, Abgrenzung zu Spartan Forge und Installationsorten | sonstiges (Projektziel des alten Repos) | `docs/PRD.md` | keins | nein | nein | bleibt im Backup, weil das PRD das Zielbild ablöst |
| K2 | `aios/archives/README.md` | 1355 | 2026-10-03 | Beschreibt die Unterordner des alten Archivs und welcher Skill was schreibt | technische Konfiguration (Ablagestruktur) | `de/referenzen/ablage.md` | keins | nein | nein | bleibt im Backup, weil die Ablage im Kern über `pfade.json` und Profil neu geregelt ist |
| K3 | `aios/archives/aktionen/.gitignore` | 25 | 2026-10-03 | Hält das Aktionsjournal aus Git heraus | technische Konfiguration | keins | keins | nein | nein | bleibt im Backup, weil es nur für die alte Ordnerstruktur Sinn ergibt |
| K4 | `aios/archives/aktionen/README.md` | 707 | 2026-10-03 | Erklärt die lokale Ausführungsspur externer Änderungen über das alte Journal-Skript | allgemeine Referenz | `de/referenzen/externes-schreiben.md` | `mcp/steuerweg/src/journal.ts` | nein | nein | bleibt im Backup, weil Kern und Steuerweg die Ausführungsspur abdecken |
| K5 | `aios/archives/termine/README.md` | 1795 | 2026-10-03 | Namens- und Zuordnungsregeln für das alte Terminarchiv samt Gedächtnis über Termine | allgemeine Referenz mit einem persönlichen Beispiel | `de/skills/terminvorbereitung/SKILL.md` (ohne Archivregeln) | keins | nein | ja (ein Vorname als Beispielkürzel) | bleibt im Backup, weil das Archiv an die alte Struktur gebunden ist |
| K6 | `aios/connections.md` | 14488 | 2026-10-18 | Prüfstand der Quellen und Scopes vom September plus ElevenLabs- und HyperFrames-Einrichtung | technische Konfiguration mit Geschäftskontext | `de/referenzen/verbindungen.md` | `skills/lernvideo/SKILL.md` (Videoteil) | ja (eine Erwähnung) | nein | bleibt im Backup, weil der Prüfstand veraltet und durch Verbindungsreferenz und Audit ersetzt ist |
| K7 | `aios/context/about-business.md` | 12538 | 2026-10-03 (uncommittet geändert) | Ungeprüfter Entwurf zu Arbeitgeber, Rolle, Kunden, Ansprechpartnern, Repos und Kanälen je Kunde | Geschäftskontext des Arbeitgebers und Kundenkontext | keins | keins in Extras | ja | ja | C, weil es reiner Geschäfts- und Kundenkontext für die Blockbrain-Arbeit ist |
| K8 | `aios/context/about-me.md` | 15396 | 2026-10-03 | Ungeprüfter Entwurf zu Arbeitsrhythmus und wiederkehrenden Tätigkeiten, abgeleitet aus Kalender, Mail, Jira und Chats | persönlicher Kontext mit Kundenbezügen | `de/vorlagen/profil.md` (nur leere Vorlage) | Profil nicht geprüft | ja | nein (unsicher) | B ins Profil, weil es persönliche Daten sind und keine Vorlage |
| K9 | `aios/context/arbeitsweise.md` | 5684 | 2026-10-03 | Bestätigte Arbeitsweise: Zeiten, Kapazität, Aufgabenlogik, Titelregel, Ton | persönlicher Kontext | `de/vorlagen/profil.md` (nur leere Vorlage) | Profil nicht geprüft | ja (Titelbeispiele) | nein | B ins Profil, weil es persönliche Vorlieben und Arbeitsregeln sind |
| K10 | `aios/context/assistenzregeln.md` | 9025 | 2026-10-03 | Befugnisse, Ablauf und Wiederaufnahme des alten aktiven Assistenten inklusive Schreibweg über den Pilot | allgemeine Referenz mit Blockbrain-Anbindung | `de/regeln/kern.md`, `de/referenzen/externes-schreiben.md`, `de/skills/aufgabenassistenz/SKILL.md` | `mcp/steuerweg/` | nein | nein | bleibt im Backup, weil Regelkern, Referenz und Steuerweg die Inhalte übernommen haben |
| K11 | `aios/context/konzepte.md` | 6357 | 2026-10-03 | Qualitätsmaßstab für Use-Case-Konzepte mit Rückmeldung zu einem Kundenentwurf | Geschäftskontext mit Kundenbezug | `de/skills/use-case-konzept/SKILL.md` | keins | ja | nein | bleibt im Backup, weil der allgemeine Maßstab im Skill steckt und der Rest kundenbezogene Historie ist |
| K12 | `aios/context/kunden-pfade.md` | 4605 | 2026-10-18 (uncommittet geändert) | Kundenregister mit Kürzel, lokalem Ordner, Repo, Jira-Präfix und Status | Kundenkontext und persönliche Ablagepfade | `de/vorlagen/projekte.md` (nur leere Vorlage) | Profil nicht geprüft | ja | nein | B ins Profil als `projekte.md`, weil der Kern das Register dort vorsieht |
| K13 | `aios/context/ladeplan.md` | 7612 | 2026-10-18 | Ordnet jedem Auftrag die zu ladenden Kontextdateien und Skills des alten Systems zu | technische Konfiguration | `de/referenzen/profil-und-wissen.md` (sagt ausdrücklich, es gibt keinen Ladeplan) | keins | nein | nein | bleibt im Backup, weil Skills ihre Quellen im neuen Kern selbst nennen |
| K14 | `aios/context/priorities.md` | 3723 | 2026-10-03 | Ungeprüfter Entwurf, was Vorrang hat und was liegen bleibt, aus Zeitverwendung abgeleitet | persönlicher Kontext mit viel Kundenkontext | `de/vorlagen/profil.md` (Feld Prioritäten) | Profil nicht geprüft | ja | nein | bleibt im Backup, weil der Stand vom September veraltet und ungeprüft ist |
| K15 | `aios/context/projektablage.md` | 6096 | 2026-10-18 | Standard für Kundenprojektordner, Sitzungsstart und Ablage von AIOS-Ausgaben | persönlicher Kontext (lokale Pfade) | `de/referenzen/ablage.md` | Profil nicht geprüft (Pfade in `pfade.json`) | nein | nein | bleibt im Backup, weil Ablagereferenz und Pfadkonfiguration es ersetzen |
| K16 | `aios/context/schulungen.md` | 5603 | 2026-10-03 | Arbeitsstand für Schulungspakete, aus einer Kundensession abgeleitet, mit Hausformat und lokalen Referenzen | Geschäftskontext mit Kundenbezug | `de/skills/unterlagen/SKILL.md` | `skills/blockbrain-slides/` (teilweise) | ja | nein (unsicher) | C, weil Hausformat und Kundenreferenzen firmengebunden sind |
| K17 | `aios/decisions/entscheidungen.md` | 10372 | 2026-10-03 | Entscheidungsprotokoll des alten AIOS vom 18.09. bis 03.10. | sonstiges (Projekthistorie) mit Kundenbezügen | `docs/PRD.md`, `.aios/NOTIZEN.md` | keins | ja | nein | bleibt im Backup, weil es Historie des alten Repos ist und PRD und Notizen gelten |
| K18 | `aios/knowledge/arbeitskontext.md` | 4046 | 2026-10-03 | Zusammenfassung alter Kontextdateien als erster Wissensbestand | persönlicher Kontext | keins | `mcp/knowledge/` (Wissensspeicher), Profil nicht geprüft | ja (ein Kürzel) | nein | bleibt im Backup, weil es nur alte Quelldateien verdichtet |
| K19 | `aios/knowledge/team-brain-lesefassung.md` | 7236 | 2026-10-03 | Kommentierte Lesefassung eines Foliensatzes eines Kollegen zu sicheren Team-Brains | persönliches Wissen zu einem Fremddokument | keins | `mcp/knowledge/README.md` (nennt den Import), Profil nicht geprüft | nein | nein | B ins Profil unter Wissen, weil es eine persönliche Wissensnotiz zu einem fremden Dokument ist |
| K20 | `aios/references/README.md` | 864 | 2026-10-03 | Beschreibt, was in den alten Referenzordner gehört | sonstiges | keins | keins | nein | nein | bleibt im Backup, weil es nur den alten Ordner erklärt |
| K21 | `aios/references/aios-wissensretriever-systemprompt.md` | 2570 | 2026-10-03 | Systemprompt des Retrieval-Bots für den persönlichen Wissensspeicher | technische Konfiguration der Blockbrain-Anbindung | keins | keins (README in `mcp/knowledge/` nennt den Bot, nicht den Prompt) | nein | nein | C, weil es zum Knowledge-MCP mit Blockbrain-RAG gehört |
| K22 | `aios/references/arbeitsdateien.md` | 3193 | 2026-10-03 | Detailregeln für `.aios/PLAN.md` und `NOTIZEN.md`: Ort, Längen, Verdichtung, Subagenten, Prüfskript | allgemeine Referenz | `de/regeln/kern.md`, `de/vorlagen/projekt/PLAN.md`, `de/vorlagen/projekt/NOTIZEN.md` | keins | nein | nein | bleibt im Backup, weil Regelkern und Vorlagen die Aufgabe übernehmen |
| K23 | `aios/references/blockbrain-steuerung.md` | 6693 | 2026-10-03 | Ablauf, Befehle und Stolpersteine des alten Pilot-Schreibwegs | technische Konfiguration der Blockbrain-Anbindung | keins | `mcp/steuerweg/`, `docs/superpowers/specs/2026-10-23-steuerweg-design.md` (nennt die Datei als Quelle) | nein | ja | bleibt im Backup, weil der Steuerweg in Extras den Pilot ersetzt |
| K24 | `aios/references/eddy-briefing-vorbild.md` | 4321 | 2026-10-03 | Auswertung des bisherigen automatischen Briefings als Vorbild für den Tagesstart | Geschäftskontext (internes Produkt) | `de/skills/tagesstart/SKILL.md` | keins | ja (eine Erwähnung) | nein | bleibt im Backup, weil die Folgerungen im Tagesstart umgesetzt sind |
| K25 | `aios/references/kundenfarben.md` | 2678 | 2026-10-03 | Farbpaletten von Arbeitgeber und Kunden als Datenquelle für den Renderer | Kundenkontext und Geschäftskontext | `de/werkzeuge/unterlagen/assets/profiles/hausformat.css` (neutral) | `skills/blockbrain-slides/references/design.md` (nur Arbeitgeberdesign) | ja | nein (unsicher) | C, weil es Kunden- und Firmenpaletten sind |
| K26 | `aios/references/modellreview.md` | 4716 | 2026-10-03 | Monatlicher Check der öffentlichen Modellwahl über alten Skill und launchd-Job | technische Konfiguration | keins | keins | nein | nein | bleibt im Backup, weil Skripte und Job an das alte System gebunden sind |
| K27 | `aios/references/schulungsquellen.md` | 2558 | 2026-10-03 | Katalog interner Fundorte für Kundenunterlagen | Geschäftskontext mit Kundenbezug und internen Kennungen | keins | keins | ja | nein (unsicher) | C, weil es interne Quellen der Firma für Kundenarbeit sind |
| K28 | `aios/references/slack-suche.md` | 4190 | 2026-10-03 | Vorgehen für Slack-Suche nach Aufgaben, Erwähnungen und Kundenthemen mit Abdeckungsangabe | allgemeine Referenz | keins (`de/referenzen/verbindungen.md` nennt Slack nur als Verbindung) | keins | nein | nein | A, weil es frei von Kunden- und persönlichen Daten ist und der Kern kein Gegenstück hat |
| K29 | `aios/references/wissen.md` | 7680 | 2026-10-03 | Nutzungs- und Aufnahmeregeln für den Knowledge-MCP | technische Konfiguration der Blockbrain-Anbindung | keins (PRD nennt nur den neutralen Zugriffsvertrag) | `mcp/knowledge/README.md` (teilweise) | ja (eine Erwähnung) | nein | C, weil es zum Knowledge-MCP gehört und dessen README ergänzt |
| K30 | `aios/references/wochenreview.md` | 2931 | 2026-10-03 | Betrieb der drei Wochenroutinen mit Sammeljob und Datenregel | technische Konfiguration | `de/skills/wochenreview/SKILL.md`, `de/skills/system-retro/SKILL.md` | keins | nein | nein | bleibt im Backup, weil die Kern-Skills die Routinen ersetzen |
| K31 | `aios/vorlagen/NOTIZEN.md` | 277 | 2026-10-03 | Leere Vorlage für Projektnotizen | allgemeine Vorlage | `de/vorlagen/projekt/NOTIZEN.md` | keins | nein | nein | bleibt im Backup, weil der Kern eine eigene Vorlage hat |
| K32 | `aios/vorlagen/PLAN.md` | 299 | 2026-10-03 | Leere Vorlage für Projektpläne | allgemeine Vorlage | `de/vorlagen/projekt/PLAN.md` | keins | nein | nein | bleibt im Backup, weil der Kern eine eigene Vorlage hat |
| K33 | `aios/knowledge/atrio-umstellung.md` (ungetrackt) | 12223 | ungetrackt, geändert 2026-10-15 | Lagebild zur neuen Plattform des Arbeitgebers und Folgen für FDE-Arbeit und AIOS | Geschäftskontext des Arbeitgebers mit Kundenbezug | keins | keins (`skills/agentic-workflow-bauen/SKILL.md` erwähnt die Plattform nur) | ja | ja | C, weil es interner Geschäftskontext von Blockbrain ist |

**Summe je Vorschlag:** A 1, B 4, C 7, bleibt im Backup 21 (zusammen 33).

### Unsichere Fälle

- K12 `kunden-pfade.md`: B ins Profil folgt der Kernvorlage `projekte.md`. Weil der Inhalt reiner Kundenkontext ist, wäre auch C denkbar.
- K7 `about-business.md`: C passt zum Inhalt. Nach PRD bleiben Rohdaten außerhalb der Repos, deshalb ist offen, ob die Datei als Daten außerhalb von `aios-blockbrain` liegen sollte.
- K8 `about-me.md` und K14 `priorities.md`: beide sind ungeprüfte Entwürfe vom September. K8 steht auf B, K14 auf Backup. Ob etwas davon ins Profil gehört, lässt sich ohne Blick ins Profil nicht entscheiden.
- K19 `team-brain-lesefassung.md`: Herkunft ist ein Dokument eines Kollegen. Ist es firmenintern, gehört es eher zu C.
- K28 `slack-suche.md`: inhaltlich allgemein. Offen ist, ob der Kern nach dem PRD-Grundsatz „nur behalten, was das Modell nicht von selbst leistet“ eine eigene Slack-Referenz braucht oder ob das in einen Konnektor-Skill gehört.
- K22 `arbeitsdateien.md`: Längenlimits, Verdichtung und Prüfskript fehlen im Kern. Falls gewünscht, wäre das ein Zusatz zu einem vorhandenen Gegenstück, kein eigenes A.
- K23 `blockbrain-steuerung.md`: Die Stolpersteine zu Gateway-Pfaden könnten für den Steuerweg in C noch nützlich sein, falls sie dort fehlen.
- K29 `wissen.md` und K21 Systemprompt: in Extras gibt es nur die README des Knowledge-MCP. Ob diese die Nutzungsregeln schon vollständig enthält, habe ich nur über Stichworte geprüft.
- K26 `modellreview.md`: Der Ablauf ist allgemein. Er wäre als persönliches Werkzeug in B denkbar, ist aber an alte Skripte und Jobs gebunden.
- Personenbezug bei K8, K16, K25 und K27 nur heuristisch geprüft (Namensabgleich), nicht Zeile für Zeile.
