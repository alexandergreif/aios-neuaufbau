# Parität de und en, Schritt 2

Stand: 10.12.2026, Branch `umbau/aios-coding`, Stand des Arbeitsbaums sauber. Rein lesende Prüfung durch einen unabhängigen Prüfagenten.

## Ergebnis in Kürze

Alle 62 Dateien in `de/` haben genau ein Gegenstück in `en/`. Es gibt keine Datei ohne Gegenstück. 60 Paare haben gleichen fachlichen Umfang. Ein Paar weicht fachlich ab (Rückfallsprache im Regelkern), und diese Abweichung ist als gewollt dokumentiert. Ein Paar (`.env.example`) war laut Auftrag nicht inhaltlich prüfbar.

## Prüfweg

1. Paare aus `git ls-files de en` gebildet und über die belegte Zuordnung (siehe unten) abgeglichen. Ergebnis 62 zu 62, kein Rest.
2. Struktur je Textpaar maschinell verglichen: Zeilenzahl, nichtleere Zeilen, Überschriften, nummerierte Listenpunkte, Aufzählungspunkte, Tabellenzeilen und Linkzahl. Alle 54 Markdown-Paare sind in diesen Werten identisch. Zahl der Links und der Codeabschnitte stimmt zusätzlich in jeder einzelnen Zeile überein.
3. Alle 87 Markdown-Links aufgelöst und geprüft, ob der deutsche Zielpfad über die Zuordnung genau auf den englischen Zielpfad abbildet. Keine Abweichung.
4. Alle 54 Markdown-Paare Zeile für Zeile nebeneinander gelesen und auf Regeln, Schritte, Prüffälle, Grenzen, Verbote und Verweise verglichen.
5. Code und Daten mit `diff` verglichen.
6. `.env.example` nur nach Größe und Zeilenzahl.

## Belege für die Skillzuordnung

- `docs/bestand/englische-fassung.md` Zeilen 39 bis 65: Abschnitt „Skillnamen“, Tabelle mit allen 21 Paaren, Zeile 41 vermerkt die Freigabe vom 23.10.2026.
- `docs/bestand/englische-fassung.md` Zeilen 14 bis 37: Zuordnung aller Dateien außerhalb der Skills sowie die Umbenennung `references/prueffaelle.md` zu `references/test-cases.md` und `references/allgemeiner-pr-review.md` zu `references/general-pr-review.md` (Zeile 37).
- `scripts/languages.py` Zeilen 113 bis 176: Ordner und Vorlagen je Sprache (`regeln/kern.md` zu `rules/core.md`, `vorlagen/...` zu `templates/...`, `konfiguration/pfade.vorlage.json` zu `configuration/paths.template.json`) und das Paar `manual_skill` (Zeile 142 `auftrag-vorbereiten`, Zeile 175 `prepare-brief`).
- Frontmatter `name:` in Zeile 2 jeder `SKILL.md` entspricht in beiden Sprachen dem Ordnernamen der Zuordnung.
- Gegenseitige Verweise stützen die Zuordnung: zum Beispiel `de/skills/planhat-zeiterfassung/SKILL.md` Zeile 10 verweist auf `../zeiterfassung-vorbereiten/SKILL.md`, das Gegenstück `en/skills/planhat-time-tracking/SKILL.md` Zeile 10 auf `../prepare-time-entries/SKILL.md`. Alle 87 Links bilden konsistent ab.
- `tests/test_english_package.py` arbeitet mit synthetischen Skills und enthält keine eigene Zuordnungstabelle.

## Dateien ohne Gegenstück

Keine. 62 Dateien in `de/`, 62 in `en/`, jede genau einmal zugeordnet.

## Paartabelle

| Datei de | Datei en | Urteil | Abweichung mit Zeilen |
| --- | --- | --- | --- |
| `de/konfiguration/.env.example` | `en/configuration/.env.example` | nicht prüfbar | Inhalt laut Auftrag nicht geöffnet. Je 5 Zeilen, Größe 311 zu 285 Byte. |
| `de/konfiguration/pfade.vorlage.json` | `en/configuration/paths.template.json` | gleicher Umfang | diff: nur Wert von language (Zeile 4), sprachbedingt. |
| `de/referenzen/ablage.md` | `en/references/storage.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/referenzen/externes-schreiben.md` | `en/references/external-writes.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/referenzen/profil-und-wissen.md` | `en/references/profile-and-knowledge.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/referenzen/verbindungen.md` | `en/references/connections.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/regeln/kern.md` | `en/rules/core.md` | Abweichung | Rückfallsprache ohne Profilangabe: de Zeile 31 Deutsch, en Zeile 31 Englisch. Dokumentiert gewollt in docs/bestand/englische-fassung.md Zeile 110. |
| `de/skills/aios-audit/SKILL.md` | `en/skills/aios-audit/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/aios-audit/references/prueffaelle.md` | `en/skills/aios-audit/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/aufgabenassistenz/SKILL.md` | `en/skills/task-assistant/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/aufgabenassistenz/references/prueffaelle.md` | `en/skills/task-assistant/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/auftrag-vorbereiten/SKILL.md` | `en/skills/prepare-brief/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/auftrag-vorbereiten/agents/openai.yaml` | `en/skills/prepare-brief/agents/openai.yaml` | gleicher Umfang | Byte-gleich. |
| `de/skills/auftrag-vorbereiten/references/prueffaelle.md` | `en/skills/prepare-brief/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/frontend-gestaltung/SKILL.md` | `en/skills/ui-design/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/frontend-gestaltung/references/prueffaelle.md` | `en/skills/ui-design/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/planhat-zeiterfassung/SKILL.md` | `en/skills/planhat-time-tracking/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/planhat-zeiterfassung/references/prueffaelle.md` | `en/skills/planhat-time-tracking/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/pr-review/SKILL.md` | `en/skills/pr-review/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/pr-review/references/allgemeiner-pr-review.md` | `en/skills/pr-review/references/general-pr-review.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/pr-review/references/prueffaelle.md` | `en/skills/pr-review/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/precommit-review/SKILL.md` | `en/skills/precommit-review/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/precommit-review/references/prueffaelle.md` | `en/skills/precommit-review/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/prompt-berater/SKILL.md` | `en/skills/prompt-advisor/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/prompt-berater/references/prueffaelle.md` | `en/skills/prompt-advisor/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/prozessanalyse/SKILL.md` | `en/skills/process-analysis/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/prozessanalyse/references/prueffaelle.md` | `en/skills/process-analysis/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/recherche/SKILL.md` | `en/skills/research/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/recherche/references/prueffaelle.md` | `en/skills/research/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/review-kommentare/SKILL.md` | `en/skills/review-comments/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/review-kommentare/references/prueffaelle.md` | `en/skills/review-comments/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/skill-builder/SKILL.md` | `en/skills/skill-builder/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/skill-builder/references/prueffaelle.md` | `en/skills/skill-builder/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/system-retro/SKILL.md` | `en/skills/system-retro/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/system-retro/references/prueffaelle.md` | `en/skills/system-retro/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/tagesstart/SKILL.md` | `en/skills/daily-briefing/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/tagesstart/references/prueffaelle.md` | `en/skills/daily-briefing/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/terminnachbereitung/SKILL.md` | `en/skills/meeting-follow-up/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/terminnachbereitung/references/prueffaelle.md` | `en/skills/meeting-follow-up/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/terminvorbereitung/SKILL.md` | `en/skills/meeting-prep/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/terminvorbereitung/references/prueffaelle.md` | `en/skills/meeting-prep/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/unterlagen/SKILL.md` | `en/skills/presentation-materials/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/unterlagen/references/prueffaelle.md` | `en/skills/presentation-materials/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/use-case-konzept/SKILL.md` | `en/skills/use-case-concept/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/use-case-konzept/references/prueffaelle.md` | `en/skills/use-case-concept/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/wochenplanung/SKILL.md` | `en/skills/weekly-planning/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/wochenplanung/references/prueffaelle.md` | `en/skills/weekly-planning/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/wochenreview/SKILL.md` | `en/skills/weekly-review/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/wochenreview/references/prueffaelle.md` | `en/skills/weekly-review/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/zeiterfassung-vorbereiten/SKILL.md` | `en/skills/prepare-time-entries/SKILL.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/skills/zeiterfassung-vorbereiten/references/prueffaelle.md` | `en/skills/prepare-time-entries/references/test-cases.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/profil.md` | `en/templates/profile.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/projekt/NOTIZEN.md` | `en/templates/project/NOTES.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/projekt/PLAN.md` | `en/templates/project/PLAN.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/projekte.md` | `en/templates/projects.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/wissen/INDEX.md` | `en/templates/knowledge/INDEX.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/vorlagen/wissen/notiz.md` | `en/templates/knowledge/note.md` | gleicher Umfang | Zeilen 1:1 deckungsgleich, keine fachliche Abweichung. |
| `de/werkzeuge/praesentationen/check_html.py` | `en/tools/presentations/check_html.py` | gleicher Umfang | diff: nur Docstring und drei Fehlermeldungen (Zeilen 2, 62, 64, 66). Prüflogik identisch. |
| `de/werkzeuge/unterlagen/assets/interaction.js` | `en/tools/materials/assets/interaction.js` | gleicher Umfang | diff: nur zwei Anzeigetexte (Zeilen 76, 88). |
| `de/werkzeuge/unterlagen/assets/layout.html` | `en/tools/materials/assets/layout.html` | gleicher Umfang | diff: lang-Attribut (Zeile 2) und Kommentar (Zeile 8). |
| `de/werkzeuge/unterlagen/assets/profiles/hausformat.css` | `en/tools/materials/assets/profiles/house-style.css` | gleicher Umfang | Byte-gleich, nur Dateiname verschieden. |
| `de/werkzeuge/unterlagen/render.py` | `en/tools/materials/render.py` | gleicher Umfang | diff: nur Meldungen und sichtbare Texte, dazu Standardprofil Zeile 260 auf den umbenannten CSS-Dateinamen. Validierung, Ausgabedateien und Schlüssel identisch. |

Summe: 60 gleicher Umfang, 1 Abweichung, 1 nicht prüfbar.

## Abweichungen nach Gewicht

### Wesentlich (fachlicher Unterschied)

1. Rückfallsprache im Regelkern. `de/regeln/kern.md` Zeile 31: „Ist es offen oder nicht lesbar, schreibe Deutsch.“ `en/rules/core.md` Zeile 31: „If it is open or not readable, write English.“ Das ist ein echter Verhaltensunterschied. Er ist aber als Entscheidung festgehalten: `docs/bestand/englische-fassung.md` Zeile 110 („Ausgabesprache ohne Profilangabe: Deutsch im deutschen Paket, Englisch im englischen Paket.“). Kein Handlungsbedarf, sofern diese Entscheidung weiter gilt.

### Klein (fehlender Satz oder Beispiel)

Keine gefunden. Alle Prüffalllisten haben dieselbe Zahl von Fällen (14 Listen mit je 8 nummerierten Fällen, 7 Tabellen mit 8 oder 9 Fällen, dazu der zusätzliche Übernahmefall in `pr-review`, jeweils in beiden Sprachen gleich). Kein Satz, keine Grenze und kein Verbot fehlt in einer Sprache.

### Sprachbedingte Anpassungen ohne Abweichung im Umfang

Diese Unterschiede folgen der dokumentierten Namensgebung (`docs/bestand/englische-fassung.md` Zeilen 14 bis 37 und 95 bis 110, `scripts/languages.py` Zeilen 113 bis 176) und sind in sich stimmig:

- Datei- und Ordnernamen in Texten: `pfade.json` zu `paths.json`, `profil.md` zu `profile.md`, `projekte.md` zu `projects.md`, `wissen/` zu `knowledge/`, `zustand/aktionen/` zu `state/actions/`, `archiv/` zu `archive/`, `.aios/NOTIZEN.md` zu `.aios/NOTES.md` (zum Beispiel `kern.md` und `core.md` Zeile 7, `ablage.md` und `storage.md` Zeile 15, `externes-schreiben.md` und `external-writes.md` Zeile 9).
- Registerstatus `aktiv`, `zuordnen` zu `active`, `to-assign` (`ablage.md` und `storage.md` Zeile 11, `projekte.md` und `projects.md` Zeilen 10 und 11).
- `render.py` Zeile 260: Standardprofil `profiles/hausformat.css` zu `profiles/house-style.css`, passend zur Umbenennung der CSS-Datei. Die Namen der erzeugten Dateien (`inhalt.json`, `01_praesentation.html` und weitere, Zeilen 233 bis 245) sind in beiden Fassungen gleich.

## Punkt 4: Paarung der zwei Kernaustritte

Bestätigt:

- `de/skills/zeiterfassung-vorbereiten` entspricht `en/skills/prepare-time-entries` (`docs/bestand/englische-fassung.md` Zeile 65, Frontmatter `name:` jeweils Zeile 2, gegenseitige Verweise `de/skills/planhat-zeiterfassung/SKILL.md` Zeile 10 und `en/skills/planhat-time-tracking/SKILL.md` Zeile 10).
- `de/skills/planhat-zeiterfassung` entspricht `en/skills/planhat-time-tracking` (`docs/bestand/englische-fassung.md` Zeile 49, Verweise `de/skills/zeiterfassung-vorbereiten/SKILL.md` Zeile 12 und `en/skills/prepare-time-entries/SKILL.md` Zeile 12).
- Beide Paare haben selbst gleichen Umfang (siehe Tabelle).

Nach dem Wegfall: je Sprache 4 Dateien weniger, also je 58 Dateien und je 19 Skills. Die Erwartung von je 19 Skills trifft zu. Die beiden wegfallenden Skills verweisen nur aufeinander. Kein anderer Skill in `de/` oder `en/` verweist auf sie.

Hinweise für den Wegfall, nicht Teil der Parität:

- Planhat bleibt in beiden Sprachen in den Referenzen erwähnt: `de/referenzen/externes-schreiben.md` Zeile 24, `de/referenzen/verbindungen.md` Zeile 16, `en/references/external-writes.md` Zeile 24, `en/references/connections.md` Zeile 16. Die Erwähnung ist symmetrisch. Ob sie im Kern bleiben soll, ist eine fachliche Entscheidung.
- Tests zählen noch 21 Skills: `tests/test_english_package.py` Zeile 236 und `tests/test_update_compatibility.py` Zeile 139. Die Skilltabelle in `docs/bestand/englische-fassung.md` Zeilen 49 und 65 nennt beide Paare noch. Das deckt sich mit der Abnahme in `docs/PRD.md` Zeile 374.

## Nicht geprüft

- Inhalt von `de/konfiguration/.env.example` und `en/configuration/.env.example` (laut Auftrag nicht geöffnet). Beide haben 5 Zeilen, die Größe unterscheidet sich (311 zu 285 Byte). Ob die Schlüsselnamen gleich sind, ist offen.
- Keine Ausführung von Code oder Tests. Die funktionale Gleichheit der Werkzeuge beruht auf `diff`, nicht auf einem Lauf.
- Das Verhalten der Skills im Modell ist nicht geprüft, nur der Text.
