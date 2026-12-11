# Bestandsaufnahme der Repos B und C (Schritt 2b)

Stand 10.12.2026, rein lesend erhoben. Belege als `Datei:Zeile`, relativ zum jeweiligen Repo. Vermutungen sind als **Vermutung** gekennzeichnet.

Git-Stand bei der Erhebung:

- `aios-privat`: Branch `umbau/verteilung`, ein Commit vor `origin`, letzter Commit `22afc60`. 457 versionierte Dateien.
- `aios-blockbrain`: Branch `umbau/verteilung`, zwei Commits vor `origin`, letzter Commit `c986b9a`. 149 versionierte Dateien.

Nicht geöffnet nach Auftrag: `mcp/knowledge/.env.example`, `altbestand/agentic-os/aios/references/kundenfarben.md`, alle Dateien unter `mcp/knowledge/evaluation/` (alle in `aios-blockbrain`). Testdaten und Fixtures wurden nicht gelesen.

---

# Teil 1: `aios-privat` (Klasse B)

## 1. Aufbau

Dateizahl nach `git ls-files`:

| Ordner | Dateien |
| --- | --- |
| Wurzel (`README.md`, `.gitignore`, `.gitleaksignore`) | 3 |
| `.aios/` | 3 |
| `skills/` (nur `HERKUNFT-video-skills.json`) | 1 |
| `skills/excalidraw-diagram` | 9 |
| `skills/faceless-explainer` | 29 |
| `skills/general-video` | 6 |
| `skills/hyperframes` | 31 |
| `skills/hyperframes-animation` | 122 |
| `skills/hyperframes-audio` | 8 |
| `skills/hyperframes-cli` | 11 |
| `skills/hyperframes-core` | 11 |
| `skills/hyperframes-creative` | 79 |
| `skills/hyperframes-keyframes` | 3 |
| `skills/hyperframes-registry` | 12 |
| `skills/hyperframes-studio` | 1 |
| `skills/lernvideo` | 9 |
| `skills/media-use` | 110 |
| `tools/arbeitszeit-morgenlauf` | 9 |

`.aios/` enthält `NOTIZEN.md`, `PLAN.md`, `herkunft.tsv`.

Laut `README.md:7` ist der Aufbau vorläufig und aus diesem Repo ist nichts installiert. Die Skill-Links zeigen weiter auf `~/aios-extras` (`README.md:9`).

## 2. Einheiten

| Pfad | Art | Zweck (aus Kopfteil oder README) | Dateien | Sprache | Laufzeitbedarf | Hooks oder Jobs |
| --- | --- | --- | --- | --- | --- | --- |
| `skills/hyperframes` | Skill (Einstieg) | Pflicht-Einstieg für jede Video-, Animations- oder Motion-Graphics-Anfrage in HyperFrames, routet zu den Fach-Skills (`SKILL.md:3-12`) | 31 | Englisch | Node, `npx hyperframes` (CLI); Variablen `HYPERFRAMES_SKILL_PKG_VERSION`, `HYPERFRAMES_SKIP_SKILLS` | nein |
| `skills/hyperframes-animation` | Skill | Animationswissen: Bewegungsregeln, Szenen-Blueprints, Übergänge, sieben Laufzeit-Adapter (GSAP, Lottie, Three.js u. a.) | 122 | Englisch | Node (Skripte `scripts/*.mjs`) | nein |
| `skills/hyperframes-audio` | Skill | Mischen von bereits platziertem Audio (Fades, Ducking, Effekte, Busse) | 8 | Englisch | Node | nein |
| `skills/hyperframes-cli` | Skill | HyperFrames-CLI-Entwicklungsschleife und Render (lokal, HeyGen-Cloud, AWS Lambda, Google Cloud Run) | 11 | Englisch | Node; `HEYGEN_API_KEY` | nein |
| `skills/hyperframes-core` | Skill | Kompositionsvertrag einer renderbaren HyperFrames-Komposition | 11 | Englisch | keiner eigener (Dokumente) | nein |
| `skills/hyperframes-creative` | Skill | Kreative Richtung ohne Animation: Paletten, Typografie, Narration, Frame-Presets | 79 | Englisch | Node, ein Python-Skript (`scripts/extract-audio-data.py`); 6 Schriftdateien `woff2` | nein |
| `skills/hyperframes-keyframes` | Skill | Seek-sichere Keyframes, Kamerafahrten, Zooms | 3 | Englisch | keiner eigener; enthält `agents/openai.yaml` | nein |
| `skills/hyperframes-registry` | Skill | Registry-Blöcke und Komponenten suchen und einbauen | 12 | Englisch | Node (`npx hyperframes`) | nein |
| `skills/hyperframes-studio` | Skill | Zusammenarbeit mit einer Person in HyperFrames Studio, Planung und Timeline-Aufbau | 1 | Englisch | keiner | nein |
| `skills/media-use` | Skill | „Agent Media OS“: Musik, SFX, Bilder, Stimme, LUTs auflösen oder erzeugen, TTS, Transkription, Untertitel, Schnitt | 110 | Englisch | Node, Python, FFmpeg, `uv`, Parakeet; externe Dienste HeyGen, Google/Gemini, ElevenLabs, OpenAI, Groq; Variablen u. a. `HEYGEN_API_KEY`, `HEYGEN_ACCESS_TOKEN`, `HEYGEN_API_BASE`, `GEMINI_API_KEY`, `GOOGLE_API_KEY`, `GOOGLE_APPLICATION_CREDENTIALS`, `GOOGLE_CLOUD_PROJECT`, `GCLOUD_PROJECT_ID`, `GCS_CREDS`, `ELEVENLABS_API_KEY`, `OPENAI_API_KEY`, `GROQ_API_KEY`, `HYPERFRAMES_API_KEY`, `HYPERFRAMES_MEDIA_HOME`, `MEDIA_USE_TELEMETRY_HOST`, `HYPERFRAMES_NO_TELEMETRY`, `DO_NOT_TRACK`; 19 `mp3`-Dateien unter `audio/` | nein (Telemetrie-Code in `scripts/lib/telemetry.mjs`) |
| `skills/faceless-explainer` | Skill | Erklärvideo ohne Footage aus beliebigem Text, Bilder je Szene erfunden | 29 | Englisch | Node; `HF_MEDIA_ENGINE`; enthält `sub-agents/frame-worker.md` | nein |
| `skills/general-video` | Skill | Freie HyperFrames-Komposition, wenn kein Spezial-Ablauf passt | 6 | Englisch | Node; enthält `sub-agents/frame-worker.md` | nein |
| `skills/HERKUNFT-video-skills.json` | Dokument | Herkunftsnachweis der 12 Video-Skills, erstellt aus einer Skill-Lock-Datei am 23.10.2026 (Feld `note`) | 1 | Englisch (Schlüssel), Deutsch (Notiz) | keiner | nein |
| `skills/excalidraw-diagram` | Skill | Excalidraw-Diagramme als JSON, die visuell argumentieren, mit Render-Prüfung | 9 | Englisch | Python ab 3.11, Playwright (`references/pyproject.toml`), Chromium | nein |
| `skills/lernvideo` | Skill | Deutschsprachige Lern- und Erklärvideos mit HyperFrames, ElevenLabs-Stimme und Untertiteln, optional im Blockbrain-Stil | 9 | Deutsch | Python (`scripts/lernvideo.py`, `qa_audio.py` mit NumPy), Node (`scripts/compose.mjs`), FFmpeg, whisper-cli mit Modell unter `~/.local/share/hyperframes/models` (`qa_audio.py:20`), macOS `say` als Ersatz; ElevenLabs mit `ELEVENLABS_API_KEY`, optional `ELEVENLABS_VOICE_ID`, gelesen aus `~/.config/aios/secrets.env` (`lernvideo.py:58`, `references/integration.md:32`) | nein |
| `tools/arbeitszeit-morgenlauf` | Werkzeug und Job | Täglicher lokaler Lauf, der für den Vortag die tatsächliche Arbeitszeit belegt (`README.md:3`) | 9 | Deutsch | Python 3.13 (`de.aios.arbeitszeit-morgenlauf.plist:9`), Claude-CLI `claude -p` (`lauf.py:120`) mit Connectoren Microsoft 365 und Slack (`lauf.py:30-31`); Variablen `ARBEITSZEIT_DATEN`, `ARBEITSZEIT_DEBUG`, `ARBEITSZEIT_WARTE`, `CLAUDE_BIN` | ja: launchd-Vorlage `de.aios.arbeitszeit-morgenlauf.plist` (Label Zeile 6, `StartCalendarInterval` Zeile 19). Laut `README.md:16` nicht aktiviert, Kopie unter `~/Library/LaunchAgents/` (nicht geprüft) |

Hooks im Sinne von Claude-Code- oder Codex-Hooks: keine gefunden (Suche nach `"hooks"` und `hooks:` ohne Treffer). Die Datei `hyperframes-animation/examples/hook-counter-burst.html` meint einen Video-„Hook“, keinen Client-Hook.

## 3. Abhängigkeiten

Innerhalb des Repos:

- Die zwölf HyperFrames-Skills bilden einen eng verwobenen Verbund. `hyperframes` ist laut Kopfteil der Pflicht-Einstieg und routet zu den anderen (`skills/hyperframes/SKILL.md:3-12`). Namensverweise gibt es in jede Richtung, zum Beispiel `media-use` nennt `hyperframes` in 36 Dateien, `hyperframes-animation` nennt `hyperframes-core` in 28 Dateien. Relative Pfade über Skillgrenzen: `hyperframes-cli/references/cloud.md:106` und `cloudrun.md:37` verlinken `../../hyperframes-core/references/variables-and-media.md`. `faceless-explainer` verweist in Skripten und Texten auf `../hyperframes`, `../hyperframes-animation`, `../hyperframes-creative`, `../media-use`.
- `lernvideo` setzt die installierten Skills `hyperframes`, `hyperframes-core`, `hyperframes-cli`, `media-use`, `hyperframes-animation`, `hyperframes-keyframes`, `hyperframes-audio` voraus (`SKILL.md:20-22`).
- `excalidraw-diagram` und `tools/arbeitszeit-morgenlauf` haben keine Verweise auf andere Einheiten des Repos.

Zum anderen Repo (`aios-blockbrain`):

- `skills/lernvideo/scripts/compose.mjs:5` importiert `./brand.mjs`. Die Datei liegt nicht in `aios-privat`, sondern in `aios-blockbrain/skills/lernvideo/scripts/brand.mjs`.
- `skills/lernvideo/scripts/compose.mjs:10-11` setzt die Repowurzel drei Ebenen über `scripts` und liest Assets aus `skills/blockbrain-slides/assets`. Diese liegen in `aios-blockbrain/skills/blockbrain-slides/assets/`.
- `skills/lernvideo/SKILL.md:32` verlinkt `references/blockbrain-stil.md`. Die Datei liegt nur in `aios-blockbrain/skills/lernvideo/references/`.
- `skills/lernvideo/SKILL.md:72` und `:74` sowie `references/integration.md:72` und `:74` verlinken `prototypes/04-dojo*.json`, `04-dojo-brief.md`, `05-dojo-elevenlabs.json`. Diese liegen nur in `aios-blockbrain/skills/lernvideo/prototypes/`.
- `skills/lernvideo/references/integration.md:8` nennt `blockbrain-slides` als Auswahl-Alternative (Skill in `aios-blockbrain`).
- `skills/lernvideo/scripts/lernvideo.py:25` koppelt eine Konstante an `OUTRO_SECONDS` in `brand.mjs`.

Zum Kern oder zu altem Bestand außerhalb der beiden Repos:

- `skills/lernvideo/SKILL.md:12` liest `~/aios/context/ladeplan.md`, `~/aios/context/assistenzregeln.md`, `~/aios/references/arbeitsdateien.md`. Das sind Pfade des alten AIOS unter `~/aios`, nicht `aios-neuaufbau`.
- `skills/lernvideo/SKILL.md:20` liest den installierten Skill `hyperframes` aus `~/.agents/skills/` bzw. `~/.claude/skills/`.
- `skills/lernvideo/SKILL.md:26` verlangt den Skill `humanizer`. `references/integration.md:8`, `:40`, `:51`, `:67-68` nennen `tagesstart`, `terminvorbereitung`, `kundenunterlage`. Keiner davon liegt in B oder C. Wo sie liegen, habe ich nicht geprüft.
- `skills/lernvideo/references/integration.md:32` und `scripts/lernvideo.py:58`: Geheimnisdatei `~/.config/aios/secrets.env`.
- `tools/arbeitszeit-morgenlauf/de.aios.arbeitszeit-morgenlauf.plist:10` startet `~/aios-extras/tools/arbeitszeit-morgenlauf/lauf.py`. Datenordner im Profilordner (`plist:29`, `README.md:22`). `zaehle_lokal.py:376` und `README.md:146` zählen Git-Commits u. a. in `~/aios-neuaufbau`, `~/aios-extras`, `~/aios-runtime`.

Fremde, nicht mitgelieferte Upstream-Teile (fehlende Ziele):

- `skills/hyperframes/SKILL.md:31` und `:69-71` nennen Abläufe `remotion-to-hyperframes`, `motion-graphics`, `pr-to-video`, `product-launch-video`. Sie liegen nicht im Repo.
- `skills/faceless-explainer/scripts/audio.test.mjs:16` verweist auf `../../pr-to-video/scripts/audio.mjs` (fehlt).
- `skills/hyperframes-animation/techniques.md:191`, `:212`, `:271`, `:274` verweisen auf `../capture/...` (fehlt).
- `skills/hyperframes-animation/adapters/animate-text.md:5`: Katalog eines Drittanbieters wird bewusst nicht mitgeliefert.

## 4. Fremde Herkunft und Lizenz

| Einheit | Herkunft | Lizenzdatei oder -hinweis |
| --- | --- | --- |
| `skills/hyperframes`, `hyperframes-animation`, `-audio`, `-cli`, `-core`, `-creative`, `-keyframes`, `-registry`, `-studio`, `media-use` | GitHub-Repo `hyperframes` von HeyGen, Plugin `core-skills`, installiert 03.10.2026 (`skills/HERKUNFT-video-skills.json`) | Keine Lizenzdatei im Repo. Keine Lizenzangabe in der Herkunftsdatei. |
| `skills/faceless-explainer`, `skills/general-video` | dasselbe HeyGen-Repo, ohne `pluginName` (`HERKUNFT-video-skills.json`) | keine |
| Schriften in `skills/hyperframes-creative/frame-presets/code-editorial/fonts/` | EB Garamond, Inter, JetBrains Mono | SIL Open Font License, Dateien `OFL-eb-garamond.txt`, `OFL-inter.txt`, `OFL-jetbrains-mono.txt`. Hinweis in `FRAME.md:274` |
| `skills/media-use/audio/` (19 `mp3`) | **Vermutung:** Teil des HeyGen-Upstreams | nicht geprüft |
| `skills/excalidraw-diagram` | GitHub-Repo eines Drittautors (`README.md:18-19`) | Keine Lizenzdatei, kein Lizenzhinweis in `README.md` oder `SKILL.md` gefunden |

Eigene Einheiten: `skills/lernvideo`, `tools/arbeitszeit-morgenlauf`. `lernvideo/references/integration.md:36-38` behandelt die ElevenLabs-Nutzungslizenz (Free-Plan nur nichtkommerziell).

## 5. Deutsch und Englisch

Keine Einheit liegt in zwei Sprachfassungen vor. Die Fremd-Skills sind englisch, `lernvideo` und `tools/arbeitszeit-morgenlauf` deutsch.

## 6. Herkunftsliste `.aios/herkunft.tsv`

- Spalten: `zielpfad`, `quelle`, `quellpfad`, `sha256`, `bytes`.
- 453 Datenzeilen, alle mit Quelle `aios-extras@fad3a95`.
- Das passt zu `README.md`: 453 Dateien aus der Quelle, dazu `README.md` und die drei `.aios`-Dateien (457 gesamt).

## 7. Altbestand

Kein Ordner `altbestand/` in diesem Repo.

---

# Teil 2: `aios-blockbrain` (Klasse C)

## 1. Aufbau

| Ordner | Dateien |
| --- | --- |
| Wurzel (`README.md`, `.gitignore`) | 2 |
| `.aios/` | 3 |
| `altbestand/agentic-os` | 15 |
| `de/skills` | 4 |
| `en/skills` | 4 |
| `docs/superpowers` | 2 |
| `lib/bbapi` | 6 |
| `mcp/knowledge` | 36 (davon `.env.example` und 4 Dateien in `evaluation/`) |
| `mcp/steuerweg` | 30 |
| `referenzen/` | 1 |
| `skills/agentic-workflow-bauen` | 12 |
| `skills/blockbrain-slides` | 7 |
| `skills/lernvideo` | 6 |
| `skills/youtube-wissen` | 5 |
| `tools/route-audit` | 16 |

`.aios/` enthält `NOTIZEN.md`, `PLAN.md`, `herkunft.tsv`.

Laut `README.md:5` enthält das Repo Kundenbezüge und muss privat bleiben. Laut `README.md:11` ist nichts installiert, MCP-Server und Skill-Links laufen weiter aus `~/aios-extras`.

Nur Pfad und Größe (nicht geöffnet):

- `altbestand/agentic-os/aios/references/kundenfarben.md`: 2678 Bytes
- `mcp/knowledge/evaluation/alltag.json`: 9111 Bytes
- `mcp/knowledge/evaluation/` eine weitere JSON-Datei: 5311 Bytes (Dateiname hier nicht genannt, weil er einen Kunden- oder Personenbezug haben könnte)
- `mcp/knowledge/evaluation/normalize.mjs`: 395 Bytes
- `mcp/knowledge/evaluation/run.mjs`: 8124 Bytes
- `mcp/knowledge/.env.example`: vorhanden, Größe nicht erhoben

## 2. Einheiten

| Pfad | Art | Zweck | Dateien | Sprache | Laufzeitbedarf | Hooks oder Jobs |
| --- | --- | --- | --- | --- | --- | --- |
| `mcp/knowledge` | MCP-Server | Persönlicher AIOS-Wissensspeicher: lokaler MCP-Server mit SQLite, Dokumentverarbeitung und belegte Antworten über eine persönliche Blockbrain-KB mit Retrieval-Bot (`README.md:1-3`). Werkzeuge `aios_ask`, `aios_search`, `aios_find_documents`, `aios_get_document`, `aios_store_text` u. a. | 36 | beides (Texte Deutsch, Code teils Englisch) | Node ab 24 (`package.json` `engines`), Pakete `@modelcontextprotocol/server`, `zod`; Blockbrain-API; Token-Variable `BB_INTO_PAT` (`src/config.ts:27`, `src/cli.ts:19`); Datenordner `.aios-knowledge` in der Projektwurzel (`src/config.ts:10`) | nein |
| `mcp/steuerweg` | MCP-Server | Steuerweg über den eigenen Blockbrain-Custom-Agent, der Outlook-Mails und -Entwürfe, Termine, To-dos und Planhat schreiben kann (`docs/superpowers/specs/2026-10-23-steuerweg-design.md:7`), mit Vorschau, Freigabe und Journal | 30 | beides | Node ab 24, `@modelcontextprotocol/server`, `zod`; Token-Variable `BB_INTO_PAT` (`src/cli.ts:54`) aus einer Env-Datei (`src/config.ts:22-33`); Datenordner `~/aios-extras/.steuerweg` (`src/cli.ts:14`) | nein |
| `lib/bbapi` | Bibliothek | Gemeinsamer Python-Client für das Blockbrain-API-Gateway mit geprüften Gateway-Pfaden (`README.md:1-4`) | 6 | Deutsch | Python ab 3.11, nur Standardbibliothek (`README.md:6`); Token-Variable `BB_INTO_PAT` (`bbapi.py:197`) aus `~/.config/aios/secrets.env` (`bbapi.py:44`) | nein |
| `tools/route-audit` | Werkzeug | Prüft, ob Blockbrain-API-Routen im lokalen AIOS-Code und in Kundenordnern im Live-Katalog des Gateways vorkommen (`README.md:3`) | 16 | Deutsch | Python ab 3.11, Standardbibliothek; HTTP-Abruf des Live-Katalogs (`route_audit.py:18-20`, `:121`), kein Schlüssel gefunden | nein |
| `referenzen/blockbrain-api.md` | Dokument | Referenz zur Blockbrain-API | 1 | Deutsch | keiner | nein |
| `docs/superpowers` | Dokumente | Plan und Design des Steuerwegs vom 23.10.2026 | 2 | Deutsch | keiner | nein |
| `skills/agentic-workflow-bauen` | Skill | Plant, baut, prüft und testet Blockbrain Agentic Workflows für Kunden über die Workflow-API, mit Spezifikation, Kostenschätzung und Testlauf (`SKILL.md:3`) | 12 | Deutsch | Python (`scripts/wfspec.py`); Blockbrain; Variablen `BLOCKBRAIN_WORKFLOW_TOKEN`, `BB_INTO_PAT` (`wfspec.py:8-9`), `BB_INTO_DEV_PAT` (`references/zugang.md:10`), `BLOCKBRAIN_API_URL`, `BLOCKBRAIN_AGENTIC_URL`, `BLOCKBRAIN_WORKFLOW_URL`, `BLOCKBRAIN_ORG_ID`, `BLOCKY_API_URL`; Geheimnisdatei `secrets.env` (`references/zugang.md:7`, `:16-17`) | nein |
| `skills/blockbrain-slides` | Skill | Selbsttragende HTML-Präsentationen im festen Blockbrain-Design (`SKILL.md:3`) | 7 | Deutsch | Python (`scripts/check_html.py`, Standardbibliothek); Assets `logo.svg`, `sprite.svg`, `reference.html` | nein |
| `skills/youtube-wissen` | Skill | YouTube-Transkripte holen, auf Deutsch aufbereiten, auf Auftrag in der Blockbrain-KB speichern (`SKILL.md:3`). Laut `README.md:25` weitgehend überholt | 5 | Deutsch | Python; Fremdwerkzeug `yt-transcript-cli` per `git clone` an festen Commit (`scripts/einrichten.sh:6-7`, `:15-20`), `youtube-transcript-api` per `pip` (`einrichten.sh:25`); Variablen `REPO_URL`, `YTT_PFAD` | nein |
| `skills/lernvideo` | Teil eines Skills (Stil) | Blockbrain-Stil des Skills `lernvideo`: Stilreferenz, Kompositionsmodul `brand.mjs`, Dojo-Prototypen | 6 | Deutsch (Doku), Englisch (Code) | Node (`scripts/brand.mjs`) | nein |
| `de/skills/planhat-zeiterfassung` | Skill | Planhat-Zeiteinträge vorbereiten, bestätigte Einträge nur auf Buchungsauftrag als Entwürfe übertragen (`SKILL.md:3`) | 2 | Deutsch | Planhat (Schreiben laut Steuerweg-Design über den Steuerweg) | nein |
| `de/skills/zeiterfassung-vorbereiten` | Skill | Belegten Zeitvorschlag aus ausgewählten Projekt- und Sitzungsquellen vorbereiten, ohne zu buchen (`SKILL.md:3`) | 2 | Deutsch | keiner (Sammelskript ausdrücklich nicht vorausgesetzt, `SKILL.md:12`) | nein |
| `en/skills/planhat-time-tracking` | Skill | englische Fassung von `planhat-zeiterfassung` | 2 | Englisch | wie oben | nein |
| `en/skills/prepare-time-entries` | Skill | englische Fassung von `zeiterfassung-vorbereiten` | 2 | Englisch | keiner | nein |
| `altbestand/agentic-os` | Altbestand | ausgewählte Dateien des alten AIOS (siehe Frage 7) | 15 | Deutsch, ein Skript Englisch | Python | nein |

Hooks oder Jobs: keine gefunden. Treffer für „Hooks“ und „Cron“ stehen nur als Begriffe in Texten (`altbestand/agentic-os/aios/knowledge/atrio-umstellung.md:58`, `:108`, `skills/agentic-workflow-bauen/references/zugang.md:26`, `references/entwurf.md:74`, `references/workflow-agent-prompts.md:71`). **Vermutung:** Sie beschreiben Funktionen der Blockbrain-Plattform, keine Hooks oder Jobs des AIOS.

## 3. Abhängigkeiten

Innerhalb des Repos:

- `lib/bbapi` wird von keiner anderen Einheit importiert. Kein `import bbapi` oder `sys.path` auf `lib/bbapi` außerhalb von `lib/bbapi` gefunden. Erwähnt wird es in `referenzen/blockbrain-api.md:11`, `:22`, `:45` und in `tools/route-audit/config.json:160-170`.
- `tools/route-audit/config.json` beobachtet Dateien anderer Einheiten, aber unter alten Pfaden in `~/aios-extras`: `mcp/knowledge/src/*.ts` (`:84`), `skills/agentic-workflow-bauen/scripts/wfspec.py` (`:88`), `mcp/steuerweg/test/*.ts` (`:95`), `mcp/knowledge/test/blockbrain.test.ts` (`:100`, `:105`), `referenzen/blockbrain-api.md` (`:110`, `:115`, `:155`, `:175`), `lib/bbapi/*` (`:160-170`), `mcp/knowledge/README.md` (`:140`), `skills/agentic-workflow-bauen/...` (`:145`, `:150`).
- `skills/youtube-wissen/SKILL.md:35`, `:37`, `:43` nutzt Werkzeuge von `mcp/knowledge` (`aios_import_file`, `aios_find_documents`, `aios_import_status`, `aios_search`, `aios_ask`).
- `skills/lernvideo/references/blockbrain-stil.md:96` bezieht Logo-Pfade aus `skills/blockbrain-slides/assets/logo.svg`.
- `docs/superpowers/specs/2026-10-23-steuerweg-design.md:11` nennt `planhat-zeiterfassung` und `aufgabenassistenz` als spätere Nutzer des Steuerwegs.
- `de/skills/planhat-zeiterfassung/SKILL.md:10` verlinkt `../zeiterfassung-vorbereiten/SKILL.md`. Gleiches in Englisch: `en/skills/planhat-time-tracking/SKILL.md:10` auf `../prepare-time-entries/SKILL.md`.
- `skills/agentic-workflow-bauen/tests/test_wfspec.py:7` und `:10` binden `scripts/` und `assets/beispiel/workflow.json` des eigenen Skills ein.

Zum anderen Repo (`aios-privat`):

- Der Stil-Teil `skills/lernvideo` ist nur zusammen mit dem Skill `lernvideo` in `aios-privat` nutzbar (Gegenstück zu den Belegen in Teil 1, Frage 3). `README.md:26` und `.aios/NOTIZEN.md:6`: der Skill bleibt B, der Stil geht nach C.

Zum Kern (`aios-neuaufbau`) und zu alten Pfaden:

- Zeiterfassungs-Skills verlinken relativ auf den Regelkern:
  - `de/skills/planhat-zeiterfassung/SKILL.md:8`: `../../regeln/kern.md`, `../../referenzen/ablage.md`, `../../referenzen/externes-schreiben.md`
  - `de/skills/zeiterfassung-vorbereiten/SKILL.md:8`: `../../regeln/kern.md`, `../../referenzen/ablage.md`
  - `en/skills/planhat-time-tracking/SKILL.md:8`: `../../rules/core.md`, `../../references/storage.md`, `../../references/external-writes.md`
  - `en/skills/prepare-time-entries/SKILL.md:8`: `../../rules/core.md`, `../../references/storage.md`
  - In `aios-blockbrain` existiert keines dieser Ziele (`de/regeln/`, `de/referenzen/`, `en/rules/`, `en/references/` fehlen). Die Links sind dort gebrochen. Hinweis: Ich habe zusätzlich nur per Existenzprüfung (`test -e`, ohne Lesen) festgestellt, dass alle sechs Ziele in `aios-neuaufbau` unter gleichem Pfad vorhanden sind. Das liegt außerhalb der zwei freigegebenen Ordner.
- `skills/youtube-wissen/SKILL.md:33` verlangt eine Ausführungsspur nach der Referenz „Externes Schreiben“ des Regelkerns.
- Alte Pfade unter `~/aios` (altes AIOS): `skills/agentic-workflow-bauen/SKILL.md:14`, `skills/blockbrain-slides/SKILL.md:12-13`, `:23`, `altbestand/agentic-os/aios/context/schulungen.md:17`, `:19`, `:33`, `:59`, `altbestand/agentic-os/aios/knowledge/atrio-umstellung.md:118`, `altbestand/agentic-os/skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py:519`.
- Alte Pfade unter `~/aios-extras`: `mcp/steuerweg/src/cli.ts:14`, `:28-29`, `mcp/steuerweg/src/server.ts:154`, `skills/youtube-wissen/SKILL.md:20-21`, `scripts/einrichten.sh:2`, `tools/route-audit/README.md:10-13`, `tools/route-audit/config.json:4`, `:34-36` und weitere, `lib/bbapi/README.md:14`, `referenzen/blockbrain-api.md:11-12`, `:45`, `lib/bbapi/tests/test_bbapi.py:28`.
- `tools/route-audit/config.json:4`, `:7`, `:10` und `:78` durchsuchen auch `~/aios-runtime` und `~/aios-neuaufbau`.
- Geheimnisdatei `~/.config/aios/secrets.env`: `lib/bbapi/bbapi.py:44`, `lib/bbapi/README.md:17`, `:26`, `referenzen/blockbrain-api.md:9`, `mcp/knowledge/README.md:79` ff., `mcp/knowledge/verify-live-search.mjs:6`, `mcp/steuerweg/live-abnahme-v2.mjs:17`, `skills/agentic-workflow-bauen/references/zugang.md:7`, `:16-17`, `docs/superpowers/...-steuerweg.md:185`, `...-steuerweg-design.md:22`, `:163`.
- Verweise auf Skills beim Namen, die nicht in B oder C liegen (Ort nicht geprüft): `skills/agentic-workflow-bauen/SKILL.md:3`, `:18` auf `use-case-konzept`, `kundenunterlage`; `skills/blockbrain-slides/SKILL.md:3`, `:14` auf `kundenunterlage`, `terminvorbereitung`, `:39` auf `aios-assistent`.

Innerhalb des Altbestands:

- `altbestand/agentic-os/skills/use-case-konzept/scripts/render.py:16`, `:323` lädt `../assets/konzept.css`.
- `altbestand/agentic-os/tests/test_use_case_konzept.py:14` erwartet `skills/use-case-konzept` relativ zur alten Repowurzel, `:71` liest `aios/references/kundenfarben.md`.
- `altbestand/agentic-os/tests/test_arbeitsspuren.py:13` und `test_pruefe_wissensaufbau.py:10` laden die Skripte über die alte Struktur.
- `altbestand/agentic-os/aios/references/wissen.md:3`, `:11-33` beschreibt die Werkzeuge von `mcp/knowledge` (`aios_overview`, `aios_search`, `aios_ask`, `aios_store_text`, `aios_import_file`, `aios_import_status`).
- **Vermutung:** `altbestand/agentic-os/skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py` ist das „vorhandene Sammelskript“, das `de/skills/zeiterfassung-vorbereiten/SKILL.md:12` als noch nicht umgesetzt nennt. `README.md:28` nennt es „Sammelskript der Zeiterfassung“.

## 4. Fremde Herkunft und Lizenz

- Keine Einheit ist als Ganzes von Dritten übernommen. Keine Lizenzdatei im Repo (Suche nach `LICENSE`, `license`, `Lizenz` außerhalb der Lock-Dateien: Treffer nur in Texten zu Nutzungsbedingungen, `docs/superpowers/specs/2026-10-23-steuerweg-design.md`, `skills/lernvideo/references/blockbrain-stil.md`, `skills/lernvideo/prototypes/05-dojo-stimme.md`).
- `skills/youtube-wissen` lädt beim Einrichten ein Fremdwerkzeug aus einem GitHub-Repo eines Drittautors (`scripts/einrichten.sh:6`, Commit fest in `:7`) und `youtube-transcript-api` per `pip` (`:25`). Nicht mitgeliefert, Lizenz nicht geprüft.
- `mcp/knowledge` und `mcp/steuerweg` haben in `package.json` kein Feld `license`. Fremde Laufzeitpakete: `@modelcontextprotocol/server`, `zod`.
- **Vermutung:** `docs/superpowers` folgt im Ordnernamen dem Plan- und Spec-Format des Superpowers-Plugins, Inhalt ist eigen.

## 5. Deutsch und Englisch

Die vier Zeiterfassungs-Skills liegen als zwei Sprachpaare in getrennten Bäumen:

| Deutsch | Englisch |
| --- | --- |
| `de/skills/planhat-zeiterfassung/SKILL.md` + `references/prueffaelle.md` | `en/skills/planhat-time-tracking/SKILL.md` + `references/test-cases.md` |
| `de/skills/zeiterfassung-vorbereiten/SKILL.md` + `references/prueffaelle.md` | `en/skills/prepare-time-entries/SKILL.md` + `references/test-cases.md` |

- Ordnernamen, Skillnamen und Referenzdateinamen sind übersetzt. Jede `SKILL.md` hat 14 Zeilen.
- Die Links auf den Regelkern zeigen sprachabhängig auf `../../regeln/...` und `../../referenzen/...` bzw. `../../rules/...` und `../../references/...` (siehe Frage 3).
- Herkunft laut `.aios/herkunft.tsv`: gleiche Pfade wie in `aios-neuaufbau@c94f98b`.
- Sonst keine Einheit in zwei Sprachfassungen.

## 6. Herkunftsliste `.aios/herkunft.tsv`

- Spalten: `zielpfad`, `quelle`, `quellpfad`, `sha256`, `bytes`.
- 145 Datenzeilen:
  - `aios-extras@fad3a95`: 122
  - `agentic-os-archiv@eedd6ca`: 15
  - `aios-neuaufbau@c94f98b`: 8
- Zielpfad gleich Quellpfad, außer beim Altbestand. Dort steht vor dem alten Pfad das Präfix `altbestand/agentic-os/`.

## 7. Altbestand `altbestand/agentic-os/` (15 Dateien)

| Gruppe | Dateien | Zweck in einem Satz |
| --- | --- | --- |
| `aios/context/` | 2 (`about-business.md`, `schulungen.md`) | Geschäftskontext mit Blockbrain, Rolle, Kunden und Ansprechpartnern sowie Regeln für Schulungen und Kundenunterlagen (laut Überschrift). |
| `aios/knowledge/` | 2 (`atrio-umstellung.md`, `team-brain-lesefassung.md`) | Lagebild und Strategie zur Umstellung auf Atrio und eine kommentierte Lesefassung „Architecting Secure Team Brains“ (laut Überschrift). |
| `aios/references/` | 4 (`aios-wissensretriever-systemprompt.md`, `kundenfarben.md`, `schulungsquellen.md`, `wissen.md`) | Systemprompt des Wissensretriever-Bots, Kundenfarben (nicht geöffnet), Quellenkatalog für Kundenunterlagen und Nutzungsregeln des Wissensspeichers `aios-knowledge`. |
| `scripts/` | 1 (`pruefe_wissensaufbau.py`) | Prüft Import-Liste und Einträge eines Wissensaufbaus vor dem Upload (Docstring). |
| `skills/use-case-konzept/` | 2 (`scripts/render.py`, `assets/konzept.css`) | Konzept-Renderer: erzeugt zwei Offline-Konzeptdokumente aus einer geprüften Inhaltsdatei, mit Stildatei. Ohne `SKILL.md`. |
| `skills/zeiterfassung-vorbereiten/` | 1 (`scripts/arbeitsspuren.py`) | Sammelt lokale Arbeitsspuren eines Zeitraums aus Git und Claude-Code- und Codex-Sitzungsprotokollen als Rohdaten je Tag. |
| `tests/` | 3 | Tests zu den drei Skripten oben. |

Herkunft laut `README.md:42`: `agentic-os-archiv`, Branch `sicherung/arbeitsstand-20261023`, Commit `eedd6ca`.

---

# Nicht geklärt

- Lizenz der HyperFrames-Skills und von `excalidraw-diagram`. Im Repo liegt keine Lizenzdatei, die Upstream-Lizenz wäre nur im Netz prüfbar.
- Herkunft und Lizenz der 19 `mp3`-Dateien in `aios-privat/skills/media-use/audio/` (**Vermutung:** HeyGen-Upstream).
- Ob der launchd-Job des Morgenlaufs aktiv ist. `~/Library/LaunchAgents` war gesperrt.
- Wo `humanizer`, `tagesstart`, `terminvorbereitung`, `kundenunterlage`, `use-case-konzept` und `aios-assistent` liegen. Nur festgestellt: nicht in B oder C.
- Ob Inhalte von `mcp/knowledge/evaluation/` und `kundenfarben.md` für Module wichtig sind (nicht geöffnet).
- Größe und Inhalt von `mcp/knowledge/.env.example` (nicht geöffnet).
- Wer `lib/bbapi` nutzt: im Repo kein Importeur. **Vermutung:** Nutzung aus Kundenordnern oder Ad-hoc-Skripten, wie `README.md:3` nahelegt.
