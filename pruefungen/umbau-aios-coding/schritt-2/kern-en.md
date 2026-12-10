# Prüfung Klasse A: getrackte Dateien unter `en/`

Repo `aios-neuaufbau`, Branch `umbau/aios-coding`, Stand c94f98b. Grundlage ist `docs/PRD.md` mit den Abschnitten 2, 4 und 9 sowie in Abschnitt 14 den Absätzen „Zeiterfassung ist Klasse C“ und „Repos für Klasse B und Klasse C“. Geprüft wurden 61 von 62 Dateien vollständig gelesen. `en/configuration/.env.example` wurde nach den Grenzen des Auftrags nicht geöffnet. Zusätzlich lief eine Mustersuche über alle Dateien außer dieser Vorlage (Firmen- und Produktnamen, Steuerweg, Knowledge-MCP, Secrets, Domains, E-Mail, UUID, 24-stellige Hex-Werte, 18-stellige Zahlen, Token-Präfixe, Pfade mit Nutzernamen).

## Urteile je Datei

| Pfad | Urteil | Stellen mit Zeile und Art | Bemerkung |
| --- | --- | --- | --- |
| en/configuration/.env.example | offen | nicht geprüft | Nicht geöffnet. 285 Bytes, geändert 23.10.2026 14:52:16, Rechte -rw-r--r--. Als Vorlage gehört sie der Lage nach zum Kern. Ob Variablennamen einen Bezug zu C haben, ist ungeprüft. |
| en/configuration/paths.template.json | A sauber | keine | Nur Platzhalterpfade mit `~`, `customer_roots` ist ein neutraler Schlüssel. |
| en/references/connections.md | A mit Stelle | Z.3 Firmenname des Arbeitgebers. Z.16 firmeninternes Zielsystem der Zeiterfassung (Planhat) als fester Konnektor, gehört fachlich zum C-Modul. Z.20 Firmenname des Arbeitgebers als eigener Konnektor und Produkt des Arbeitgebers (Atrio). | Z.26 nennt allgemein eine private lokale `.env`. Das ist neutral und kein Pfad zur Secrets-Datei. Die übrigen Dienste (Outlook, To Do, Jira, Slack, Teams, Confluence, GitHub, Sentry, Datadog) sind allgemeine Drittanbieter. |
| en/references/external-writes.md | A mit Stelle | Z.24 firmeninternes Zielsystem der Zeiterfassung (Planhat) als eigene Grenzregel. | Sonst allgemeines Journalverfahren. Die beiden C-Skills hängen von dieser Datei ab, nicht umgekehrt. |
| en/references/profile-and-knowledge.md | A sauber | keine | Z.17 nennt To Do und Jira als führende Listen. Allgemeine Drittprodukte, kein Firmenbezug. |
| en/references/storage.md | A sauber | keine | Kunden- und Coding-Wurzeln neutral beschrieben. |
| en/rules/core.md | A sauber | keine | Englische Fassung des Regelkerns ohne persönliche oder firmeninterne Angaben. |
| en/skills/aios-audit/SKILL.md | A sauber | keine | |
| en/skills/aios-audit/references/test-cases.md | A sauber | keine | Z.10 behandelt eine `.env` mit erfundenem Schlüssel als Testfall, kein echter Wert. |
| en/skills/daily-briefing/SKILL.md | A sauber | keine | |
| en/skills/daily-briefing/references/test-cases.md | A sauber | keine | |
| en/skills/meeting-follow-up/SKILL.md | A sauber | keine | |
| en/skills/meeting-follow-up/references/test-cases.md | A sauber | keine | Z.12 enthält einen erfundenen Vornamen, Z.3 kennzeichnet alle Namen als erfunden. |
| en/skills/meeting-prep/SKILL.md | A sauber | keine | |
| en/skills/meeting-prep/references/test-cases.md | A sauber | keine | Erfundener Teamname, Z.3 kennzeichnet die Beispiele als fiktiv. |
| en/skills/planhat-time-tracking/SKILL.md | nicht A | ganze Datei | Klasse C laut PRD Abschnitt 14. Überträgt Zeiteinträge nach Planhat. Z.10 verweist auf den C-Skill prepare-time-entries. |
| en/skills/planhat-time-tracking/references/test-cases.md | nicht A | ganze Datei | Testmaterial des C-Skills, gehört laut PRD Abschnitt 4 ebenfalls nach außen. |
| en/skills/pr-review/SKILL.md | A mit Stelle | Z.8 Produkt und Repo des Arbeitgebers (Botticelli), Name eines firmeninternen Review-Skills samt lokalem Pfad unter `.claude/skills/`, Name eines firmeninternen Review-Skills mit Firmenname des Arbeitgebers, Name eines weiteren internen Projekts des Arbeitgebers, Bezug auf Kollegen beim Arbeitgeber. | Der übrige Ablauf ist allgemein. Die Stelle ist ein ganzer Absatzteil mit firmeninternen Repo-Regeln und müsste durch einen neutralen Hinweis auf repo-eigene Review-Abläufe ersetzt werden. |
| en/skills/pr-review/references/general-pr-review.md | A sauber | keine | Nennt nur die frühere allgemeine Vorlage `external-pr-review`. |
| en/skills/pr-review/references/test-cases.md | A mit Stelle | Z.8 Produkt und Repo des Arbeitgebers (Botticelli), Name eines firmeninternen Review-Skills samt lokalem Pfad, Name eines firmeninternen Review-Skills mit Firmenname des Arbeitgebers. | Testfall 2 ist vollständig firmenbezogen und müsste neutral gefasst oder entfernt werden. |
| en/skills/precommit-review/SKILL.md | A sauber | keine | |
| en/skills/precommit-review/references/test-cases.md | A sauber | keine | |
| en/skills/prepare-brief/SKILL.md | A sauber | keine | |
| en/skills/prepare-brief/agents/openai.yaml | A sauber | keine | Nur Aufrufrichtlinie. |
| en/skills/prepare-brief/references/test-cases.md | A sauber | keine | |
| en/skills/prepare-time-entries/SKILL.md | nicht A | ganze Datei | Klasse C laut PRD Abschnitt 14 (zeiterfassung-vorbereiten). Z.12 nennt Planhat und verweist auf den C-Skill planhat-time-tracking. |
| en/skills/prepare-time-entries/references/test-cases.md | nicht A | ganze Datei | Testmaterial des C-Skills. Inhalt selbst ist synthetisch und ohne Firmenangaben. |
| en/skills/presentation-materials/SKILL.md | A sauber | keine | „customer“ nur als allgemeiner Begriff. |
| en/skills/presentation-materials/references/test-cases.md | A sauber | keine | |
| en/skills/process-analysis/SKILL.md | A sauber | keine | |
| en/skills/process-analysis/references/test-cases.md | A sauber | keine | |
| en/skills/prompt-advisor/SKILL.md | A sauber | keine | |
| en/skills/prompt-advisor/references/test-cases.md | A sauber | keine | |
| en/skills/research/SKILL.md | A sauber | keine | |
| en/skills/research/references/test-cases.md | A sauber | keine | |
| en/skills/review-comments/SKILL.md | A sauber | keine | Z.8 nennt `review-pr` als Beispiel eines Repo-Workflows. Neutral formuliert, die Herkunft des Namens ist aus der Datei nicht prüfbar. |
| en/skills/review-comments/references/test-cases.md | A sauber | keine | Z.7 nennt dasselbe neutrale Beispiel `review-pr`. |
| en/skills/skill-builder/SKILL.md | A sauber | keine | |
| en/skills/skill-builder/references/test-cases.md | A sauber | keine | |
| en/skills/system-retro/SKILL.md | A sauber | keine | |
| en/skills/system-retro/references/test-cases.md | A sauber | keine | |
| en/skills/task-assistant/SKILL.md | A sauber | keine | Z.10 legt Microsoft To Do und Jira fest. Allgemeine Drittprodukte, kein Firmenbezug. |
| en/skills/task-assistant/references/test-cases.md | A sauber | keine | |
| en/skills/ui-design/SKILL.md | A sauber | keine | Z.12 nennt Chrome DevTools MCP. Das ist ein allgemeines Werkzeug, kein Knowledge-MCP. |
| en/skills/ui-design/references/test-cases.md | A sauber | keine | |
| en/skills/use-case-concept/SKILL.md | A sauber | keine | |
| en/skills/use-case-concept/references/test-cases.md | A sauber | keine | |
| en/skills/weekly-planning/SKILL.md | A sauber | keine | |
| en/skills/weekly-planning/references/test-cases.md | A sauber | keine | |
| en/skills/weekly-review/SKILL.md | A sauber | keine | |
| en/skills/weekly-review/references/test-cases.md | A sauber | keine | |
| en/templates/knowledge/INDEX.md | A sauber | keine | Leere Vorlage. |
| en/templates/knowledge/note.md | A sauber | keine | Leere Vorlage. |
| en/templates/profile.md | A sauber | keine | Leere Vorlage, alle Felder offen. |
| en/templates/project/NOTES.md | A sauber | keine | Leere Vorlage. |
| en/templates/project/PLAN.md | A sauber | keine | Leere Vorlage. |
| en/templates/projects.md | A sauber | keine | Leeres Register, Spalte Jira-Präfix optional. |
| en/tools/materials/assets/interaction.js | A sauber | keine | Reine Bedienlogik, keine Netzaufrufe. |
| en/tools/materials/assets/layout.html | A sauber | keine | Z.8 nennt die deutschen Dateinamen `inhalt.json` und `build.json`, kein Klassenbezug. |
| en/tools/materials/assets/profiles/house-style.css | A sauber | keine | Neutrale Gestaltung. Markenfarben kommen über Variablen aus einer externen Palette, Schriften sind allgemeine Systemschriften. |
| en/tools/materials/render.py | A mit Stelle | Z.258 Firmenname des Arbeitgebers als Standardwert der Farbpalette. | Die Palettendatei selbst liegt außerhalb und ist Pflichtparameter. Der Standardwert setzt aber eine firmenbezogene Palette voraus. Das deutsche Gegenstück `de/werkzeuge/unterlagen/render.py` hat denselben Standardwert in Z.258. |
| en/tools/presentations/check_html.py | A sauber | keine | Reine Prüflogik ohne Firmenbezug. |

## Summen

| Urteil | Anzahl |
| --- | --- |
| A sauber | 52 |
| A mit Stelle | 5 |
| nicht A | 4 |
| offen (nicht geöffnete Vorlage) | 1 |
| Gesamt | 62 |

Die Datei `en/configuration/.env.example` hat kein inhaltliches Urteil, weil sie nach den Grenzen des Auftrags nicht geöffnet werden durfte.

## Zusatzfrage: Steuerweg, Knowledge-MCP, Zugangsdaten unter `en/`

- Steuerweg: nichts gefunden. Kein Treffer für Steuerweg, Tenant-Administration oder die zugehörigen Funktionen in den 61 gelesenen Dateien.
- Knowledge-MCP: nichts gefunden. Treffer für „MCP“ betreffen nur den Planhat-Zugang (in den C-Skills, in `connections.md` Z.16 und in `external-writes.md` Z.24) und Chrome DevTools MCP in `ui-design`.
- Dateien mit echten Zugangsdaten: in den 61 gelesenen Dateien keine. Die Mustersuche nach UUIDs, 24-stelligen Hex-Werten, 18-stelligen Zahlen, gängigen Token-Präfixen, E-Mail-Adressen, Domains und Pfaden mit Nutzernamen ergab keinen Treffer.
- Vorlage `en/configuration/.env.example`: 285 Bytes, geändert 23.10.2026 14:52:16, Rechte -rw-r--r--, nicht geöffnet. Ob sie nur Platzhalter enthält, ist ungeprüft.

## Verweise auf die zwei C-Skills

Innerhalb von `en/`:

| Datei | Zeile | Art |
| --- | --- | --- |
| en/skills/planhat-time-tracking/SKILL.md | 10 | Link auf prepare-time-entries (Verweis innerhalb des C-Moduls) |
| en/skills/prepare-time-entries/SKILL.md | 12 | Link auf planhat-time-tracking (Verweis innerhalb des C-Moduls) |

Keine A-Datei unter `en/` verweist mit Namen oder Link auf einen der beiden C-Skills. Fachlich verwandt sind zwei Stellen, die das Zielsystem des C-Moduls als festen Bestandteil des Kerns beschreiben: `en/references/connections.md` Z.16 und `en/references/external-writes.md` Z.24. Diese Stellen müssten zum neutralen Erweiterungspunkt für Zeiterfassung und Exportziel werden.

Abhängigkeit in Gegenrichtung: Beide C-Skills verlinken auf `en/rules/core.md` und `en/references/storage.md`, planhat-time-tracking zusätzlich auf `en/references/external-writes.md` (jeweils Z.8). Nach dem Umzug nach `aios-blockbrain` brauchen diese Links einen stabilen Bezug auf den installierten Kern.

Außerhalb von `en/` (nur Dateiliste, Zeilen nicht im Einzelnen geprüft, außer wo genannt): `docs/PRD.md`, `docs/bestand/englische-fassung.md`, `docs/bestand/english-full-test.md`, `docs/praesentation/aios-overview.excalidraw`, `docs/praesentation/build_diagram.py`, `pruefungen/umbau-aios-coding/inventur.md` (Z.227 und Z.228), `pruefungen/umstieg-haupt-macbook/belege/en-ladeprobe-20261023.json` (mehrere Zeilen). In `scripts/`, `tests/` und `install.sh` gab es keinen Treffer auf die Skillnamen oder auf Planhat.
