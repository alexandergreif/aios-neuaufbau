# Dokumentierte Grenzen: Claude Code und Codex CLI (Abruf 10.12.2026)

Quellen: S1 https://code.claude.com/docs/en/skills, S2 https://agentskills.io/specification, S3 https://code.claude.com/docs/en/memory, C1 https://developers.openai.com/codex/skills, C2 https://developers.openai.com/codex/guides/agents-md, C3 https://developers.openai.com/codex/hooks, C4 https://developers.openai.com/codex/subagents, C5 https://developers.openai.com/codex/config-reference

## Claude Code und Agent Skills

**1. Pflichtfelder, Längen.**
Offener Standard (S2): `name` und `description` sind Pflicht. `name` max. 64 Zeichen (a-z, 0-9, Bindestrich, nicht am Rand, keine doppelten, muss zum Ordnernamen passen), `description` max. 1024 Zeichen. Weitere optionale Felder: `license`, `compatibility` (max. 500), `metadata`, `allowed-tools`.
Claude Code selbst (S1): `name` ist "No", `description` ist "Recommended". Zusätzlich `when_to_use`.
Zitat S2: "`description` | Yes | Max 1024 characters. Non-empty."
Zitat S1: "`name` | No | Command name shown in the `/` menu. Defaults to the directory name."
Hinweis: Die Claude-Code-Seite nennt in den abgerufenen Abschnitten keine 64/1024-Grenze, sondern die 1.536-Zeichen-Kappung aus Frage 3. Eine Maximallänge für `name` in Claude Code selbst: nicht belegt (abgesehen von S2).

**2. Länge der SKILL.md, stufenweises Laden.**
S1: "Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files." S2 nennt zusätzlich: Instructions "< 5000 tokens recommended". Stufen laut S2: Metadaten (~100 Token je Skill beim Start), Body beim Aktivieren, Ressourcen (`scripts/`, `references/`, `assets/`) nur bei Bedarf. S1: Nach Auto-Compaction werden je Skill die ersten 5.000 Token behalten, gemeinsam max. 25.000.
Zitat S2: "Metadata (~100 tokens): The `name` and `description` fields are loaded at startup for all skills".
Zitat S1: "Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each."

**3. Beschreibungsbudget.**
S1: Beschreibung plus `when_to_use` werden im Listing auf 1.536 Zeichen gekappt. Das Listing hat ein Zeichenbudget von 1 % des Kontextfensters. Anpassbar über Einstellung `skillListingBudgetFraction` (z. B. 0.02) oder Umgebungsvariable `SLASH_COMMAND_TOOL_CHAR_BUDGET` (feste Zeichenzahl). Bei Überschreitung werden Beschreibungen gestrichen, zuerst bei den am seltensten genutzten Skills. Namen bleiben immer. Warnung im Debug-Log. `skillOverrides` kennt `"name-only"`.
Zitat: "The budget scales at 1% of the model's context window. When the listing overflows, Claude Code drops descriptions starting with the skills you invoke least".
Zitat: "the combined `description` and `when_to_use` text is truncated at 1,536 characters in the skill listing".

**4. Nur auf ausdrücklichen Aufruf.**
Feld `disable-model-invocation: true`. Beschreibung wird dann nicht in den Kontext geladen.
Zitat S1 (Tabelle): "disable-model-invocation: true | Yes | Not on its own | Description not in context, full skill loads when invoked".
Alternative ohne Dateiänderung: `skillOverrides` mit `"user-invocable-only"` (für Claude versteckt).

**5. CLAUDE.md-Größe, Importe, Regeln.**
S3: "target under 200 lines per CLAUDE.md file". Importe `@pfad`: werden mit der importierenden Datei geladen, max. Tiefe vier Hops, sparen keinen Kontext. Zitat: "Imports help you organize a long file but don't reduce its context cost, because imported files load together with the CLAUDE.md that imports them."
Regeln unter `.claude/rules/`: ohne `paths`-Frontmatter beim Start geladen. Zitat: "Rules without `paths` frontmatter are loaded at launch with the same priority as `.claude/CLAUDE.md`." Mit `paths`: "A path-scoped rule loads when Claude uses the Read, Write, or Edit tool on a matching file." `paths` ist das einzige gelesene Frontmatter-Feld.
Nachladbare Dateien (CLAUDE.md in Unterordnern samt Importen, Regeln mit `paths`, Regeln in Unterordnern): Pro-Datei-Limit, bei 200K-Kontext 40.000 Zeichen, bei 1M-Kontext 200.000 bzw. 150.000 Zeichen (je nach Modell). Darüber erhält Claude nur den Anfang. Auto-Memory MEMORY.md: erste 200 Zeilen oder 25 KB. CLAUDE.md über 4 MiB wird übersprungen. Eine Zeichengrenze für das Wurzel-CLAUDE.md beim Start: nicht belegt (nur die Zeilenempfehlung).

## Codex CLI

**6. Skills-Orte, Pflichtfelder, Budget (C1, C5).**
Orte: `$CWD/.agents/skills`, `$CWD/../.agents/skills`, `$REPO_ROOT/.agents/skills`, `$HOME/.agents/skills`, `/etc/codex/skills`, plus System-Skills. Symlinks werden verfolgt. Pflicht: `name` und `description`. Budget: standardmäßig 2 % des Kontextfensters (8.000 Zeichen bei unbekanntem Fenster), einstellbar über `skills.max_context_tokens` (max. 10.000 Token). Die Startliste enthält auch den Dateipfad. Bei Überschreitung zuerst gekürzte Beschreibungen, dann ggf. ausgelassene Skills mit Warnung.
Zitat C1: "The `SKILL.md` file must include `name` and `description`."
Zitat C1: "this list uses at most 2% of the model's context window, or 8,000 characters when the context window is unknown. If many skills are installed, Codex shortens skill descriptions first."
Längengrenzen für `name`/`description` und Zeilenempfehlung für SKILL.md in der Codex-Doku: nicht belegt (Codex verweist auf den offenen Standard agentskills.io).

**7. Nur auf ausdrücklichen Aufruf (C1).**
Datei `agents/openai.yaml` neben der SKILL.md mit `policy: allow_implicit_invocation: false`. Zitat: "When `false`, Codex won't implicitly invoke the skill based on user prompt; explicit `$skill` invocation still works." Ob die Beschreibung dann aus der Startliste entfällt: nicht belegt. Deaktivieren ganz: `[[skills.config]]` mit `path` oder `name` und `enabled = false` in `~/.codex/config.toml`.

**8. AGENTS.md (C2, C5).**
Einstellung `project_doc_max_bytes`, Standard 32 KiB. Reihenfolge: global (`AGENTS.override.md`, sonst `AGENTS.md` in `~/.codex`), dann vom Projektwurzelordner abwärts bis zum Arbeitsordner, je Ordner höchstens eine Datei (`AGENTS.override.md`, `AGENTS.md`, dann `project_doc_fallback_filenames`).
Zitat: "Codex concatenates files from the root down, joining them with blank lines. Files closer to your current directory override earlier guidance because they appear later in the combined prompt."
Zitat: "stops adding files once the combined size reaches the limit defined by `project_doc_max_bytes` (32 KiB by default)".

**9. Hooks (C3).**
Ja. Konfiguration in `hooks.json` (System `/etc/codex/hooks.json`, Nutzer `$CODEX_HOME/hooks.json`, vertrauenswürdiges Projekt `.codex/hooks.json`) oder inline unter `[hooks]` in `config.toml`. Ereignisse: PreToolUse, PermissionRequest, PostToolUse, PreCompact, PostCompact, UserPromptSubmit, SubagentStop, Stop, PreModelRequest, PostModelRequest, Interrupt, SessionStart, SubagentStart, SessionEnd. Blockieren: ja, PreToolUse mit `permissionDecision: "deny"`, älter `decision: "block"` oder Exit-Code 2 mit Grund auf stderr.
Status: Zitat: "Hooks are enabled by default." Abschalten per `[features] hooks = false`, `codex_hooks` ist veralteter Alias. Als "experimental" geführt: in den abgerufenen Textstellen nicht belegt (Suchbegriff "experimental" trifft nichts Einschlägiges).

**10. Subagenten (C4).**
Eigenständige TOML-Dateien unter `~/.codex/agents/` (persönlich) oder `.codex/agents/` (Projekt), eine Datei je Agent. Pflichtfelder: `name`, `description`, `developer_instructions`. Optional u. a. `model`, `model_reasoning_effort`.
Zitat: "Every standalone custom agent file must define: name description developer_instructions".

## Nicht belegt
- Maximallänge von `name` in Claude Code selbst (nur S2: 64).
- Zeichen- oder Token-Grenze für das Wurzel-CLAUDE.md beim Start (nur Zeilenempfehlung 200).
- Längengrenzen für `name`/`description` und Zeilenempfehlung für SKILL.md in der Codex-Doku.
- Ob bei Codex `allow_implicit_invocation: false` die Beschreibung aus der Startliste nimmt.
- Kennzeichnung der Codex-Hooks als experimentell (Seite sagt "enabled by default").
