# Bestand Forge (Stand df6e151) für AIOS Coding

Rein lesende Bestandsaufnahme im Klon `forge-df6e151` (Scratchpad). Grundlage sind die 69 versionierten Dateien laut `git ls-files`. Nichts ausgeführt, keine Tests gestartet, keine Subagenten. Vorbefund `befund-forge.md` wurde gelesen und an den Stellen genutzt, die ihn betreffen (Tests, Installationsziele). Zeilen- und Wortzahlen stammen aus `wc -l` und `wc -w`. Belege stehen als `Datei:Zeile`. Vermutungen sind als solche gekennzeichnet. Eine unabhängige Prüfung dieses Berichts ist offen, weil der Auftrag Subagenten ausschließt.

## 1. Überblick

### Arten und Anzahl

| Art | Anzahl | Ort |
| --- | --- | --- |
| Befehle (Slash-Commands) | 9 | `commands/*.md` |
| FDE-Rollenagenten (projektbezogen) | 6 | `agents/generic/<rolle>/agent.md` (planner, developer, tester, bug-scanner, reviewer, documenter) |
| Gemeinsame Agentenpflichten | 1 | `agents/_shared/file-obligations.md` |
| Globale Spezialagenten | 12 | `global-agents/*.md` |
| Agentenbauer Leonidas | 1 | `.claude/agents/leonidas.md` |
| Skills (`SKILL.md`) | 0 | keine Datei mit `skill` im Pfad |
| Claude-Code-Hooks | 0 | kein `settings.json`, kein `hooks`-Ordner (Suche `git ls-files \| grep -iE 'skill\|hook\|settings'` leer) |
| Skripte (Bun/TypeScript) | 6 | Wurzel: `sync.ts` (1272 Z.), `distillation.ts` (680), `usability.ts` (478), `daemon.ts` (373), `anti-drift.ts` (229), `extract-playbook.ts` (194) |
| Tests | 10 plus 2 Fixtures | `tests/*.test.ts`, `tests/fixtures/*.md` |
| Vorlagen | 8 | `templates/` (CLAUDE.md, agent.md, launchd-Plist, 3 × tasks, 2 × wiki) |
| Dokumente | 9 | `README.md`, `README.en.md`, `CHANGELOG.md`, `CLAUDE.md`, `WORKFLOW.md`, 4 unter `docs/superpowers/` |
| Sonstiges | 5 | `.gitignore`, `.repos.conf.example`, `package.json`, `.foundry/.gitkeep`, `playbooks/_drafts/.gitkeep` |

### Ordnerbaum (zwei Ebenen, Dateizahl je Ordner direkt)

```
./                      14  (Skripte, package.json, README x2, CHANGELOG, CLAUDE.md, WORKFLOW.md, .gitignore, .repos.conf.example)
.claude/agents/          1  leonidas.md
.foundry/                1  .gitkeep
agents/_shared/          1  file-obligations.md
agents/generic/          6  je Rolle ein Unterordner mit agent.md
commands/                9
docs/superpowers/        4  (darunter plans/ und specs/ mit je 1 Datei, plus 2 Dateien direkt)
global-agents/          12
playbooks/_drafts/       1  .gitkeep
templates/               2  CLAUDE.md.template, agent.md.template
templates/launchd/       1
templates/tasks/         3
templates/wiki/          2
tests/                  10
tests/fixtures/          2
                        --
                        69
```

Die FDE-Rollenagenten haben keine `tools:`-Zeile im Kopfteil (`agents/generic/*/agent.md:1-5`), erben also alle Werkzeuge. Alle 12 globalen Agenten haben eine `tools:`-Zeile, Prüfagenten wie `code-reviewer`, `security-auditor`, `architect-reviewer`, `performance-engineer` nur `Read, Grep, Glob, Bash` (z. B. `global-agents/code-reviewer.md:5`).

## 2. Ablauf (`commands/fde-workflow.md`, 419 Zeilen)

Der Hauptthread ist „FDE Orchestrator“ und startet jede Rolle als echten Subagenten (`fde-workflow.md:6-9`). Er schreibt selbst keine Contracts, Code, Tests oder Doku (`:28`) und startet den nächsten Agenten erst nach Prüfung der STATUS-Zeile (`:29`).

Zwei Modi (`:11-24`): Neuplanung (volles Socratic Gate) oder Plan-Import (Pfad zu einer `.md` oder langer eingefügter Plan, dann nur Lückenprüfung mit 0 bis 2 Fragen, `:63-73`).

Alle Artefakte liegen im Zielprojekt unter `tasks/`. Es gibt keine eigenen Dateien je Feature, alles wird als Markdown-Abschnitt an `tasks/notes.md` angehängt.

| Phase | Wer | Entstehende Datei bzw. Abschnitt | Beleg |
| --- | --- | --- | --- |
| 0 Socratic Gate | Orchestrator inline | keine Datei, 3 bis 5 Fragen, Zusammenfassung in einem Absatz | `:53-73` |
| 1 Anforderungen | Orchestrator | `tasks/notes.md` → `## Requirements: <feature name> (YYYY-MM-DD)` mit `- Mode: …`. Im Import-Modus zusätzlich `## Supplied Plan (YYYY-MM-DD)` (wörtlich) oder Pfad im Requirements-Block. Legt `tasks/todo.md` (Gerüst Active/Completed) und `tasks/lessons.md` an, falls fehlend | `:77-107` |
| 2 Planer | `fde-planner` | Contract und Architekturentscheidungen in `tasks/notes.md` oder als Projektdateien, Aufgaben als Checkboxen in `tasks/todo.md`, Handoff `## Handoff: Planner → Developer (YYYY-MM-DD)`, STATUS `READY_FOR_DEVELOPER \| BLOCKED` | `:113-159`, `planner/agent.md:58-78` |
| 3 Spezialisten (optional) | `security-auditor`, `database-admin`, `ui-ux-designer` je nach Stichwort im Contract | `## Specialist Review: <name> (YYYY-MM-DD)` in `tasks/notes.md`. Fehlt der Agent: `## Specialist Unavailable: <agent> (YYYY-MM-DD)` | `:154-178`, `:39-49` |
| 4 Entwickler | `fde-developer` | Code im Projekt, Handoff `## Handoff: Developer → Tester`, STATUS `READY_FOR_TESTER \| BUILD_FAILED \| BLOCKED`. Planerfrage führt zurück zu Phase 2, beim zweiten Mal Abbruch | `:182-209`, `developer/agent.md:81-95` |
| 5 Build-Fehler (optional) | `expert-troubleshooter` | `## Troubleshooting: <YYYY-MM-DD>` (Root cause, Fix applied, QA result), Zähler `## Build-Fix Loop: N (YYYY-MM-DD)`, Abbruch bei N > 2 | `:213-236` |
| 6 Tester | `fde-tester` | Testdateien `<module>.test.ts`, Handoff `## Handoff: Tester → Bug-Scanner`, STATUS `TESTS_PASSING \| TESTS_FAILING \| INFRA_MISSING`. `TESTS_FAILING` hält an | `:240-267`, `tester/agent.md:96-115` |
| 7 Testinfrastruktur (optional) | `test-automator` | `## Test Infrastructure Setup: <YYYY-MM-DD>` | `:271-287` |
| 7.5 Bug-Scan | `fde-bug-scanner` | `### FINDING-{N}` Blöcke und Handoff `## Handoff: Bug-Scanner → Reviewer`, STATUS `SCAN_CLEAN \| SCAN_CLEAN_WITH_NOTES \| BUGS_FOUND`. Bei MEDIUM/HIGH Schleife Entwickler → Tester → Scanner, Zähler `## Bug-Scanner Loop: <feature> N (YYYY-MM-DD)`, Abbruch bei N > 2 | `:291-328` |
| 8 Review | `fde-reviewer` | Handoff `## Handoff: Reviewer → Documenter`, STATUS `APPROVE \| REQUEST_CHANGES_MINOR \| REQUEST_CHANGES`. `REQUEST_CHANGES` hält an. MINOR löst genau eine Schleife aus, Zähler `## Reviewer-Minor Loop: <feature> N (YYYY-MM-DD)` | `:332-370` |
| 9 Doku | `fde-documenter` | README, Inline-Doku, CHANGELOG im Projekt, alle Aufgaben `[x]`, Sitzungszusammenfassung in `tasks/lessons.md` | `:374-389`, `documenter/agent.md:45-55` |
| 10 Abschluss | Orchestrator | keine Datei. Prüft `tasks/todo.md` auf `[x]` und die Kette in `tasks/notes.md`: nach der letzten Codeänderung muss ein Tester- und ein Scannerlauf vor dem `APPROVE` stehen. Sonst Ausgabe `Status: UNVERIFIED …` statt `STABLE AND VERIFIED` | `:393-419` |

Lesen der Handoffs: Der Orchestrator sucht in `tasks/notes.md` von unten den letzten Block, dessen Titel die Rolle enthält (`:149`, `:201`, `:314`). Der Reviewer prüft selbst als „Scanner Gate“ den letzten Bug-Scanner-Block und schreibt bei fehlendem oder schlechtem Status einen `GATE HALT`-Block (`reviewer/agent.md:16-42`).

Reihenfolge Test und Code: Der Tester läuft nach dem Entwickler und schreibt „characterizing tests“, erwartet also Grün (`fde-workflow.md:252-258`, `tester/agent.md:26-31`). Die Vorlage `templates/CLAUDE.md.template:57` und `:65` nennt dagegen „Red → Green → Refactor“ als Iron Law. Der Tester-Kopftext nennt ebenfalls „Iron Law of TDD: Red → Green → Refactor“ (`tester/agent.md:7-8`). Beides steht nebeneinander, testgetrieben im Sinne von Test vor Code ist im Ablauf nicht umgesetzt.

## 3. Contracts

Es gibt keine eigene Contract-Vorlagendatei unter `templates/`. Das Format ist in den Agenten und Befehlen beschrieben.

- **Begriff:** „C-DAD (Contract-Driven AI Development)“. Für APIs, Datenmodelle und Integrationen muss zuerst ein maschinenlesbarer Contract entstehen: Zod-Typen, OpenAPI-YAML (3.1) oder Prisma-Schema. Reines Markdown gilt als unzureichend (`planner/agent.md:28-31`, `:39-42`, `:49`). Für UI zusätzlich Komponenten-API (props, events, slots) (`:42`).
- **Ablage:** „Save contract artifacts to `tasks/notes.md` or create files in the project“ (`planner/agent.md:58-59`). Der Handoff nennt nur den Ort: `- Contract location: tasks/notes.md#<section>` (`:73`).
- **Benennung:** Der Planer schreibt keine feste Überschrift vor. Die Überschriften `## C-DAD Contract: <title> (YYYY-MM-DD)` und `## C-DAD Content Contract: <title> (YYYY-MM-DD)` sind nur im Parser `extract-playbook.ts:20-24` definiert (Gedächtnisfunktion, sucht danach in `tasks/notes.md`). Testbeispiel `tests/extract-playbook-v03.test.ts:45`.
- **Ausgabeabschnitte des Planers** (`planner/agent.md:85-90`): 1 Contract, 2 Task list, 3 Architecture notes, 4 Dependencies.
- **Plan-Import:** Planer „transformiert“ einen gelieferten Plan in Contract plus Checkliste und markiert nicht abbildbare Schritte als `[GAP]` (`fde-workflow.md:140-145`).
- **Einzige wörtliche Vorlage** steht in `commands/mcp-builder.md:44-65` (MCP-Werkzeuge):

```typescript
// Contract: every tool must have this structure BEFORE implementation
{
  name: "kebab-case-action-noun", // e.g., "search-issues", "create-document"
  description: "Clear, specific description for the AI client",
  inputSchema: z.object({
    // Zod schema — this IS the contract
  }),
  outputSchema: "text | structured JSON", // What the tool returns
}
```

  dazu Ressourcen mit `uri`, `name`, `mimeType` und der Satz „Write these contracts to `tasks/notes.md`. They are the source of truth.“ (`:67`).
- **Prüfung gegen Contract:** Entwickler implementiert dagegen (`developer/agent.md:28-31`), Tester leitet Tests daraus ab (`tester/agent.md:32-34`), Reviewer prüft Konformität (`reviewer/agent.md:53-54`, Checkliste `:88`).

## 4. Belege

- **Ablage:** Alle Prüfergebnisse stehen als Markdown-Abschnitte in `tasks/notes.md`. Es gibt keine separaten Belegdateien, kein JSON, keine Logdateien je Lauf.
- **Testergebnis:** Tester-Handoff mit `Tests written`, `Coverage: <%>`, `All tests passing: yes/no`, `Notable findings`, `Coverage gaps`, STATUS (`tester/agent.md:96-105`). Ausgabeformat verlangt ein Testprotokoll je Test (`:114-117`). Entwickler-Handoff nennt `QA commands run: <results>` (`developer/agent.md:85`), Troubleshooter `QA result after fix: pass/fail` (`fde-workflow.md:229`).
- **Rot-Beleg:** Nicht vorgesehen. Tests sollen Grün ergeben. Die Prüfung, dass ein Test fehlschlagen kann, geschieht „mentally or by temporarily inverting an assumption“ und wird nicht festgehalten (`tester/agent.md:69-71`).
- **Bug-Scan:** Strenges Format `### FINDING-{N}` mit Severity, File (`path:line`), Category, Description, Evidence, Suggested Fix (`bug-scanner/agent.md:73-83`) und Handoff mit Zählung je Schwere (`:99-106`).
- **Review:** Handoff mit `Bug-scanner status verified`, STATUS, `Blocking issues resolved`, `Docs to update` (`reviewer/agent.md:95-102`). Bericht in drei Abschnitten Blocking, Warnings, Suggestions mit Datei und Zeile (`:109-117`).
- **Fingerabdruck des geprüften Stands:** Keiner. Kein Hash über Diff, Dateien oder Commit. Die einzigen Hashes sind SHA-1 für Gedächtnis-Deduplizierung: `sync.ts:405-406` und `:415`/`:427` (Schlüssel `category::erste 30 Zeichen der Beschreibung` eines FINDING), `distillation.ts:503-504` (Cache der Destillation). Ein Bezug zwischen Review und geprüftem Stand besteht nur über die Reihenfolge der Abschnitte in `tasks/notes.md` (Phase 10, `fde-workflow.md:397-408`).
- **Weiterverwendung:** `findings-aggregate` sammelt die FINDING-Blöcke aller Projekte per Regex (`sync.ts:374`) in `foundry-findings.md` (`sync.ts:57`). Das gehört zum Gedächtnis.

## 5. Hooks und Durchsetzung

- **Claude-Code-Hooks:** Keine. Ein „Stop-Hook in W1.1“ ist ausdrücklich als zurückgestellt vermerkt (`agents/_shared/file-obligations.md:24-27`, `documenter/agent.md:61-62`), ein Test sichert nur, dass dieser Hinweis erhalten bleibt (`tests/p0-hardening.test.ts:139`).
- **Durchsetzung im Ablauf** erfolgt nur textuell: STATUS-Zeilen, die der Orchestrator liest (Abschnitt 2), Schleifenzähler, Reviewer-Gate, Phase-10-Kettenprüfung. Nichts davon ist Code.
- **„Hooks“ im Code** sind Funktionsparameter des Daemons, keine Ereignis-Hooks: `daemon.ts:126-140` (Phase 2 bis 5 als injizierbare Funktionen).
- **Skripte** (alle Bun, `package.json` Skripte nur für `sync.ts`):

| Skript | Auslöser | Zweck | Blockiert |
| --- | --- | --- | --- |
| `sync.ts` | manuell, Unterbefehle `sync.ts:1152-1242` (setup, sync, sync-all, install, list, check, findings-aggregate, lessons-aggregate, mem-consolidate, distill-prepare, distill-finalize, lessons-deduplicate, doctor, status, maintenance, save-playbook, dream, audit, uninstall) | Installation, Projekt-Sync (`syncRepo` `:78-163`), Gedächtnis-Aggregation | nichts |
| `daemon.ts` | launchd, `templates/launchd/com.spartanforge.daemon.plist:22-25` (StartCalendarInterval, Weekday 6), plus Doppelauslöser 24 h und 5 Pipelineläufe (`daemon.ts:75-97`) | 5-Phasen-Gedächtnispflege, Lockfile (`:98-115`) | nichts |
| `distillation.ts` | über `sync.ts`/Daemon | Clustering, Stufen, Index `foundry-memory.md` | nichts |
| `anti-drift.ts` | über `sync.ts`/Daemon | Verfall von Regeln, Prüfung der Destillatausgabe (`:53`, `:176`) | nichts |
| `extract-playbook.ts` | `lessons-aggregate`, Daemon Phase 5 | Playbook-Entwürfe aus `tasks/notes.md` | nichts |
| `usability.ts` | `doctor`, `status`, `maintenance`, `save-playbook`, `dream`, `audit` | Bedienbefehle und Veraltungsprüfung der Agenten (`:452`) | nichts |

- **Code, Tests, Dokumente unterscheiden:** Kein Skript und keine Regel arbeitet mit Pfadmustern oder Endungen für diese Unterscheidung. Einzige Spuren: Tester-Benennung `<module>.test.ts` (`tester/agent.md:114`), globaler Reviewer teilt „code files, configuration files, infrastructure files“ ohne Muster (`global-agents/code-reviewer.md:20`), `sync.ts check` liest Agenten per Endung `.md` (`sync.ts:347-350`).
- **Testbefehl ermitteln:** Kein Skript ermittelt ihn. Der Entwickler soll „the project's QA commands (type-check, lint, build)“ ausführen (`developer/agent.md:61`), der Tester nennt vitest, jest, bun:test (`tester/agent.md:40`). Der Befehl `/repo-recon` beschreibt die Ermittlung als Text: Paketmanager über Lockfiles `bun.lockb` → Bun, `pnpm-lock.yaml` → pnpm, `yarn.lock` → Yarn, sonst npm (`commands/repo-recon.md:51`), QA-Befehle aus den `scripts` (`:54`, `:41`), Ergebnis als Tabelle „QA Commands“ im Profil (`:69`). Das Profil landet in `repo-profiles/<gruppe>.md` im Forge-Checkout und wird bei `sync` nach `<Projekt>/.claude/resources/repo-profile.md` kopiert (`sync.ts:94-101`). Keiner der sechs Rollenagenten und nicht `templates/CLAUDE.md.template` nennt `repo-profile` (Suche über `*.md` ohne docs, README, CHANGELOG findet nur `WORKFLOW.md`, `CLAUDE.md`, `.claude/agents/leonidas.md`, `commands/repo-recon.md`).

## 6. Anforderungskennungen, Status, Abhängigkeiten

- **Kennungen wie `REQ-01`:** Keine. Suche nach `REQ-`, `AC-` ohne Treffer. Anforderungen stehen als Fließtext im Block `## Requirements: <feature name> (YYYY-MM-DD)` (`fde-workflow.md:81-85`).
- **Feature-Kennung:** Nur der „feature slug“ für Schleifenzähler, mit Ganzwort-Abgleich (`fde-workflow.md:324`, `:352-355`).
- **Status je Planschritt:** Nur Checkbox `[ ]` bzw. `[x]` mit Zeit und Datum: `[ ] Description (~N min) (added YYYY-MM-DD)` und `[x] Description (completed YYYY-MM-DD)` (`agents/_shared/file-obligations.md:31-35`, `templates/tasks/todo.md.template:5-9`). Arbeitspakete sollen 2 bis 5 Minuten groß sein (`planner/agent.md:34`, `:60`). Status je Agentenlauf über STATUS-Zeilen im Handoff.
- **Markierungen:** `[BLAST-RADIUS]` für zusätzlich gefundene Fundstellen gleichen Musters (`planner/agent.md:61-64`), `[GAP]` für nicht als Contract abbildbare Planschritte (`fde-workflow.md:143-144`), Abschnitt `### Missed Spot Warnings` beim Entwickler (`developer/agent.md:65-77`), `### Coverage Gap Report` beim Tester (`tester/agent.md:76-92`).
- **Abhängigkeiten:** Nur als Auftrag „Identify blocked-by dependencies between packages“ (`planner/agent.md:65`) und Ausgabeabschnitt „Dependencies — Which tasks block which others“ (`:90`). Kein festes Markierungsformat.

## 7. Bug-Scanner und Reviewer

| Datei | Zeilen | Wörter |
| --- | --- | --- |
| `agents/generic/bug-scanner/agent.md` | 115 | 747 |
| `agents/generic/reviewer/agent.md` | 117 | 828 |
| `global-agents/code-reviewer.md` (globaler Prüfer, gestrichener Spezialagent) | 170 | 949 |
| `commands/review.md` (Befehl) | 26 | 219 |

**fde-bug-scanner** (nur Laufzeitfehler, keine Stilfragen, `:19-26`):
- Pass 1 Änderung verstehen, geänderte Dateien aus dem Entwickler-Handoff (`:30-34`).
- Pass 2 Geschwisterfunktionen: ganzes Modul nach ähnlichen Funktionen durchsuchen, gleiche Varianten, Parameter und Antwortformen prüfen (`:36-45`).
- Pass 3 Typsicherheit zur Laufzeit bei `as`-Casts gegen echte Datenform (`:47-53`).
- Pass 4 fehlende Zweige: alle Enum-Werte, stille Defaults, `undefined` (`:55-62`).
- Pass 5 Aufrufer: alle Aufrufer geänderter Signaturen (`:64-71`).
- Kategorien `sibling-inconsistency | type-mismatch | missing-branch | caller-impact`, Schwere HIGH, MEDIUM, LOW (`:78-80`). Nur bestätigte Befunde mit Beleg (`:75`, `:82`).

**fde-reviewer** (adversarial, Maßstab „staff engineer“, `:7-8`):
- Scanner-Gate vor dem Review (`:16-42`).
- Schwerpunkte Contract-Konformität, Architektur, Sicherheit (OWASP Top 10, Auth, Injection), Projektregeln. Bug-Suche ausdrücklich dem Scanner überlassen (`:52`).
- Konfigurationsänderungen (Pools, Timeouts, Speichergrenzen, Cache-TTL, Env-Defaults) automatisch blockierend (`:57-59`).
- Checkliste: kein `any`, kein `console.log`, kein `// TODO` ohne Aufgabe, keine Geheimnisse, kein OWASP-Top-10-Fehler, Contract geprüft, Tests vorhanden und grün, Conventional Commits (`:82-90`).
- Kein Code umschreiben, nicht auf Stil blockieren, nicht ohne grüne Tests freigeben (`:68-73`). Ausgabe Blocking, Warnings, Suggestions (`:109-117`).

**global-agents/code-reviewer** (kurz): Fokus Konfigurationsrisiken mit Abschnitten zu Pools, Timeouts, Speichergrenzen (`:24-117`), allgemeine Checkliste (`:119-130`), Ausgabe CRITICAL, HIGH PRIORITY, SUGGESTIONS (`:132-150`), fünf Ausfallmuster (`:161-168`).

**/review** (`commands/review.md`): `git diff` und `git diff --cached`, überspringt mit `[bug-scanner]` markierte Prüfungen, wenn der letzte Scanner-Status `SCAN_CLEAN` ist (`:16-24`), Ergebnis „Ready for /commit“ (`:26`).

## 8. Entwicklungsbefehle

| Befehl | Zeilen | Zweck | Bindung |
| --- | --- | --- | --- |
| `fde-workflow` | 419 | Führt die FDE-Pipeline mit sechs Rollenagenten als Subagenten aus. | an die festen FDE-Rollenagenten und optional globale Spezialagenten gebunden, nicht an Gedächtnis, Wiki, Leonidas oder Daemon. Dateien nur `tasks/*` |
| `review` | 26 | Prüft den aktuellen Diff kritisch auf Sicherheit, Korrektheit und Contract vor dem Commit. | unabhängig (liest `tasks/notes.md` nur optional) |
| `commit` | 37 | Staget nur analysierte Pfade, schreibt Conventional Commit und schlägt bis zu drei Lessons vor. | weitgehend unabhängig. Schreibt bestätigte Lessons in `tasks/lessons.md` (`commit.md:33`), das später vom Gedächtnis aggregiert wird (`sync.ts:548`) |
| `e2e` | 24 | Testet Nutzerwege im Frontend über einen Headless-Browser. | unabhängig, setzt das Werkzeug `agent-browser` voraus (`e2e.md:16`) |
| `mcp-builder` | 267 | Baut einen MCP-Server in Phasen Discovery, Contract, Scaffold, Implementierung, Test, Clientkonfiguration. | unabhängig. Nutzt `tasks/notes.md` für Contract und `--resume` (`mcp-builder.md:12-14`, `:67`) |
| `repo-recon` | 78 | Erhebt Stack, QA-Befehle, Commit- und Branch-Stil eines Repos und schreibt ein Profil. | an den Forge-Checkout gebunden (Ziel `repo-profiles/`, `repo-recon.md:11-14`, `:47`, `:61`), Inhalt aber allgemein |
| `distill` | 104 | Baut `foundry-memory.md` aus Lessons und Findings per Haiku-Subagenten neu. | Gedächtnis und Daemon (`distill.md:1-25`, `:95-99`) |
| `wiki` | 33 | Leitet Wiki-Unterbefehle an den Agenten `archivist` weiter. | Wiki |
| `leonidas` | 12 | Startet Leonidas für Agenten, Befehle und Skills. | Leonidas |

Unabhängig nutzbar ohne Gedächtnis, Wiki, Leonidas oder Daemon: `review`, `commit` (mit dem genannten Schreibziel), `e2e`, `mcp-builder`, inhaltlich `repo-recon` nach Änderung des Ablageorts. `fde-workflow` hängt an den Rollenagenten.

## 9. Tests

Anzahl Testfälle gezählt über `test(`-Aufrufe je Datei. Inhalte aus `describe`-Titeln und Vorbefund.

| Datei | Fälle | Prüft |
| --- | --- | --- |
| `aggregation-v03.test.ts` | 5 | Sammeln von Findings und Lessons aus Projekten und claude-mem samt SHA-1-Deduplizierung (`:118-291`). |
| `anti-drift-v03.test.ts` | 11 | Verfall der Gedächtnisregeln und Plausibilitätsprüfung der Destillatausgabe (`:45`, `:137`). |
| `daemon-v03.test.ts` | 21 | Auslöselogik, Lockfile, Phasenfunktionen, Log und Zähler des Daemons (`:51-252`). |
| `distillation-v03.test.ts` | 21 | Parser, Trigramm-Clustering, Stufeneinteilung und Widerspruchserkennung der Destillation (`:68-252`). |
| `extract-playbook-v03.test.ts` | 16 | Erkennung von Requirements- und C-DAD-Contract-Abschnitten in `tasks/notes.md` und Erzeugen von Playbook-Entwürfen (`:52-146`). |
| `foundation-v03.test.ts` | 37 | Verzeichnisse, `.gitkeep`, `foundry-findings.md`, `.gitignore`, CLAUDE.md-Baum und CHANGELOG-Eintrag (`:15-232`). |
| `p0-hardening.test.ts` | 67 | Textprüfungen an Agenten und Befehlen: Leonidas ladbar, gemeinsames STATUS-Vokabular, entfernte Fiktionen, Planer ohne Nutzerfreigabe, Lese-Agenten ohne Write/Edit (R9, `:307-332`), `commit` ohne Pauschal-`add`, Doku-Drift (`:18-367`). |
| `sync-injection-v03.test.ts` | 12 | Kopieren von `foundry-memory.md` in Projekte, Zeigerblock in CLAUDE.md, `.gitignore`-Eintrag (`:37-134`). |
| `usability-v03.test.ts` | 16 | `doctor`, `status`, Playbook-Entwurf, Slug, Tier-1-Auswertung und Stichprobe (`:34-227`). |
| `wiki-integration.test.ts` | 69 | Inhalt von Archivist, `/wiki`, Wiki-Vorlagen, CLAUDE.md und CHANGELOG sowie Installer-Funktionen (`:30-266`). |
| `fixtures/lessons-sample.md` | – | Testdaten Lessons. |
| `fixtures/notes-with-findings.md` | – | Testdaten `notes.md` mit FINDING-Blöcken. |

Keine Testdatei prüft im Verhalten, dass Contract vor Code oder Test vor Code kommt (Vorbefund, `befund-forge.md:153`).

## 10. Planung und Notizen im Projekt

| Datei | Ort | Inhalt laut Forge | Beleg |
| --- | --- | --- | --- |
| `tasks/todo.md` | Projekt | Aufgabenliste Active/Completed mit Checkbox, Zeit, Datum | `templates/tasks/todo.md.template`, `WORKFLOW.md:88-96` |
| `tasks/notes.md` | Projekt | Requirements, Contract, Architekturentscheidungen, alle Handoffs, Findings, Schleifenzähler. Vorlage: „Clear this file when the feature ships.“ | `templates/tasks/notes.md.template:3-5` |
| `tasks/lessons.md` | Projekt | Lernjournal `## YYYY-MM-DD — <Agent> — <Short title>`, „NEVER delete entries“ | `templates/tasks/lessons.md.template:3-6`, `file-obligations.md:37-41` |
| `CLAUDE.md` | Projekt, nur wenn fehlend | Iron Laws, Pflichten, Wiki-First | `sync.ts:104-111`, `templates/CLAUDE.md.template` |
| `.claude/agents/` | Projekt, wird überschrieben | FDE-Rollen | `sync.ts:89-93` |
| `.claude/resources/repo-profile.md` | Projekt | Repo-Profil aus `/repo-recon` | `sync.ts:95-102` |
| `raw/research`, `raw/drafts`, `wiki/concepts`, `wiki/sources`, `wiki/index.md` | Projekt | Wiki | `sync.ts:129-160` |
| `foundry-memory.md` plus Zeigerblock in CLAUDE.md plus `.gitignore` | Projekt | Tier-1-Regeln aus dem Gedächtnis | `sync.ts:162`, `:167-175` |
| `foundry-lessons.md`, `foundry-findings.md`, `foundry-memory.md`, `.foundry/` (Cache, Batches, Daemon-Status und -Log), `playbooks/_drafts/`, `repo-profiles/`, `raw/` | Forge-Checkout | zentrales Gedächtnis | `sync.ts:57-67`, `.gitignore:2-31` |

Im Forge-Checkout selbst sind `/tasks/` und `/wiki/` ignoriert (`.gitignore:6-7`).

## Nicht geklärt

- Wer das nach `.claude/resources/repo-profile.md` kopierte Profil im Projekt liest. Rollenagenten und Projektvorlage nennen es nicht. Vermutung: nur Leonidas nutzt es beim Agentenbau.
- Inhalt der vier Dokumente unter `docs/superpowers/` und der READMEs nur über Suchtreffer gestreift, nicht vollständig gelesen.
- `global-agents/` außer `code-reviewer.md` nur über Kopfzeilen erfasst.
- Testfallzahlen sind über das Muster `test(` gezählt. `it(`-Aufrufe oder verschachtelte Formen könnten fehlen.
- Ob die Tests grün laufen, ist nicht geprüft (Ausführen untersagt).
- Unabhängige Prüfung dieses Berichts ist offen.
