# Prüfung Klasse A für `de/` (Schritt 2)

Stand: 10.12.2026, Branch `umbau/aios-coding`, Commit c94f98b. Grundlage: `docs/PRD.md` Abschnitte 2, 4, 9 und 14 (Zeiterfassung ist Klasse C, Repos für Klasse B und Klasse C). Geprüft wurden alle 62 Dateien aus `git ls-files de`. 61 Dateien wurden vollständig gelesen. `de/konfiguration/.env.example` wurde auftragsgemäß nicht geöffnet.

Rein lesende Prüfung. Keine Datei im Repo geändert. Namen von Personen, Kunden und Projekten außerhalb des PRD stehen hier nicht, nur Datei, Zeile und Art.

## Tabelle je Datei

| Pfad | Urteil | Stellen mit Zeile und Art | Bemerkung |
| --- | --- | --- | --- |
| de/konfiguration/.env.example | A sauber (vorläufig) | keine geprüft | Nicht geöffnet. 311 Byte, geändert 23.10.2026 14:52:16, Rechte -rw-r--r--. Name und Ort sprechen für eine leere Vorlage. Ob sie nur Platzhalter enthält, ist offen. |
| de/konfiguration/pfade.vorlage.json | A sauber | | Neutrale Pfadvorlage mit `~`, ohne Nutzernamen. Kundenwurzeln als leere Liste sind ein neutraler Erweiterungspunkt. |
| de/referenzen/ablage.md | A sauber | | Allgemeine Ablage- und Registerregeln. |
| de/referenzen/externes-schreiben.md | A mit Stelle | Z. 24: firmeninternes Zielsystem (Planhat als Exportziel der Zeiterfassung, Bezug zu C-Skill) | Die übrige Datei ist allgemein. Z. 24 ist die einzige dienstspezifische Grenze außer Kalender und gehört inhaltlich zum C-Modul. Neutral wäre ein Exportziel für Zeiterfassung oder ein Hinweis auf modulspezifische Grenzen. |
| de/referenzen/profil-und-wissen.md | A sauber | | Z. 17 legt To Do und Jira als Ablage fest. Das ist eine Werkzeugwahl des Kerns, keine B- oder C-Angabe. Z. 27 nennt `.env` nur allgemein als Ausschluss. |
| de/referenzen/verbindungen.md | A mit Stelle | Z. 3: Firmenname des Arbeitgebers. Z. 16: firmeninternes Zielsystem (Planhat, Exportziel der Zeiterfassung, Bezug zu C-Skill). Z. 20: Firmenname des Arbeitgebers und Produkt des Arbeitgebers (Atrio) als firmeninternes Zielsystem | Die Liste der Dienste spiegelt eine konkrete Einrichtung, die übrigen Dienste sind aber allgemein. Z. 26 nennt eine private lokale `.env` ohne Pfad, das ist kein Pfad zur Secrets-Datei. |
| de/regeln/kern.md | A sauber | | Regelkern ohne B- oder C-Bezug. |
| de/skills/aios-audit/SKILL.md | A sauber | | |
| de/skills/aios-audit/references/prueffaelle.md | A sauber | | Z. 10 erwähnt eine `.env` mit erfundenem Schlüssel als Prüffall, keine echten Werte. |
| de/skills/aufgabenassistenz/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/aufgabenassistenz/references/prueffaelle.md | A sauber | | |
| de/skills/auftrag-vorbereiten/SKILL.md | A sauber | | |
| de/skills/auftrag-vorbereiten/agents/openai.yaml | A sauber | | Nur ein Policy-Schalter. |
| de/skills/auftrag-vorbereiten/references/prueffaelle.md | A sauber | | |
| de/skills/frontend-gestaltung/SKILL.md | A sauber | | Z. 12 schreibt Chrome DevTools MCP als einzigen Browserweg vor. Das ist eine Werkzeugwahl, kein B- oder C-Inhalt. |
| de/skills/frontend-gestaltung/references/prueffaelle.md | A sauber | | |
| de/skills/planhat-zeiterfassung/SKILL.md | nicht A | | Klasse C laut PRD Abschnitt 3 und 14. Firmeninternes Zielsystem als Kern des Skills. Z. 10 verweist auf den zweiten C-Skill. Z. 8 hängt von `regeln/kern.md`, `referenzen/ablage.md` und `referenzen/externes-schreiben.md` ab. |
| de/skills/planhat-zeiterfassung/references/prueffaelle.md | nicht A | | Testmaterial des C-Moduls. Inhalte sind als erfunden gekennzeichnet, enthalten keine echten Kunden. |
| de/skills/pr-review/SKILL.md | A mit Stelle | Z. 8: Produkt des Arbeitgebers als Repo (Botticelli). Z. 8: Name eines firmeninternen Review-Skills mit lokalem Pfad im Repo des Arbeitgebers (`botticelli-review` unter `.claude/skills/`, Kopie unter `.agents/skills/`). Z. 8: Firmenname des Arbeitgebers im Namen eines versionierten Repo-Skills (`blockbrain-pr-review`). Z. 8: Name eines weiteren Repos oder Projekts, vermutlich des Arbeitgebers | Der übrige Ablauf ist allgemein. Neutral wäre: ein repositoryeigener Review-Ablauf hat Vorrang, lokale Fassungen nach Kernregel. Die konkreten Regeln gehören ins C-Repo. |
| de/skills/pr-review/references/allgemeiner-pr-review.md | A sauber | | |
| de/skills/pr-review/references/prueffaelle.md | A mit Stelle | Z. 8: Produkt des Arbeitgebers als Repo (Botticelli). Z. 8: Name eines firmeninternen Review-Skills mit lokalem Pfad (`botticelli-review`, `.claude/skills/`, `.agents/skills/`). Z. 8: Firmenname des Arbeitgebers im Namen eines Repo-Skills (`blockbrain-pr-review`) | Fall 2 ist ein konkreter Firmenfall. Die übrigen Fälle sind allgemein. |
| de/skills/precommit-review/SKILL.md | A sauber | | Laut PRD Abschnitt 14 ausdrücklich Kern. |
| de/skills/precommit-review/references/prueffaelle.md | A sauber | | |
| de/skills/prompt-berater/SKILL.md | A sauber | | |
| de/skills/prompt-berater/references/prueffaelle.md | A sauber | | |
| de/skills/prozessanalyse/SKILL.md | A sauber | | |
| de/skills/prozessanalyse/references/prueffaelle.md | A sauber | | |
| de/skills/recherche/SKILL.md | A sauber | | |
| de/skills/recherche/references/prueffaelle.md | A sauber | | |
| de/skills/review-kommentare/SKILL.md | A sauber | | Z. 8 nennt `review-pr` als Beispiel für einen Repo-Ablauf. Allgemeiner Name, im Repo kein Firmenbezug belegt. |
| de/skills/review-kommentare/references/prueffaelle.md | A sauber | | Z. 7 wie oben, `review-pr` als allgemeines Beispiel. |
| de/skills/skill-builder/SKILL.md | A sauber | | |
| de/skills/skill-builder/references/prueffaelle.md | A sauber | | |
| de/skills/system-retro/SKILL.md | A sauber | | |
| de/skills/system-retro/references/prueffaelle.md | A sauber | | |
| de/skills/tagesstart/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/tagesstart/references/prueffaelle.md | A sauber | | |
| de/skills/terminnachbereitung/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/terminnachbereitung/references/prueffaelle.md | A sauber | | Z. 12 enthält einen erfundenen Vornamen, die Datei kennzeichnet alle Namen als erfunden (Z. 3). |
| de/skills/terminvorbereitung/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/terminvorbereitung/references/prueffaelle.md | A sauber | | Erfundener Teamname, als erfunden gekennzeichnet (Z. 3). |
| de/skills/unterlagen/SKILL.md | A sauber | | |
| de/skills/unterlagen/references/prueffaelle.md | A sauber | | |
| de/skills/use-case-konzept/SKILL.md | A sauber | | |
| de/skills/use-case-konzept/references/prueffaelle.md | A sauber | | |
| de/skills/wochenplanung/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/wochenplanung/references/prueffaelle.md | A sauber | | |
| de/skills/wochenreview/SKILL.md | A sauber | | Konnektor-Skill laut PRD im Kern. |
| de/skills/wochenreview/references/prueffaelle.md | A sauber | | |
| de/skills/zeiterfassung-vorbereiten/SKILL.md | nicht A | | Klasse C laut PRD Abschnitt 3 und 14. Z. 12 verweist auf den zweiten C-Skill. Z. 8 hängt von `regeln/kern.md` und `referenzen/ablage.md` ab. Der Text selbst ist neutral formuliert. |
| de/skills/zeiterfassung-vorbereiten/references/prueffaelle.md | nicht A | | Testmaterial des C-Moduls. Inhalte erfunden und neutral. |
| de/vorlagen/profil.md | A sauber | | Leere Vorlage, alle Felder offen. |
| de/vorlagen/projekt/NOTIZEN.md | A sauber | | |
| de/vorlagen/projekt/PLAN.md | A sauber | | |
| de/vorlagen/projekte.md | A sauber | | Leeres Register. Z. 13 legt To Do und Jira fest, wie in profil-und-wissen.md. |
| de/vorlagen/wissen/INDEX.md | A sauber | | |
| de/vorlagen/wissen/notiz.md | A sauber | | |
| de/werkzeuge/praesentationen/check_html.py | A sauber | | Reines Prüfskript ohne Firmenangaben. |
| de/werkzeuge/unterlagen/assets/interaction.js | A sauber | | |
| de/werkzeuge/unterlagen/assets/layout.html | A sauber | | |
| de/werkzeuge/unterlagen/assets/profiles/hausformat.css | A sauber | | Farben kommen nur über Variablen aus der Palette. Keine Marke, kein Logo, keine Firmenfarbe im Code. Der Name „Hausformat“ deutet auf ein Hausdesign hin, der Inhalt ist neutral. |
| de/werkzeuge/unterlagen/render.py | A mit Stelle | Z. 258: Firmenname des Arbeitgebers als Standardwert der Palette (`--palette`) | Die Palettendatei selbst liegt nicht unter `de/` und wird per `--palette-file` übergeben. Neutral wäre ein Standard ohne Firmenbezug oder eine Pflichtangabe. Z. 13 bis 16 hängt vom Ordner `scripts/` außerhalb von `de/` ab. |

## Summen

| Urteil | Anzahl |
| --- | --- |
| A sauber | 53 (davon 1 vorläufig: `.env.example`, Inhalt nicht geprüft) |
| A mit Stelle | 5 |
| nicht A | 4 |
| Gesamt | 62 |

Die vier Dateien mit Urteil „nicht A“ sind genau die beiden schon entschiedenen C-Skills mit je SKILL.md und Prüffällen. Darüber hinaus ist keine Datei als Ganzes B oder C.

## Zusatzfrage: Steuerweg, Knowledge-MCP, Zugangsdaten unter `de/`

- Steuerweg: nichts gefunden. Keine Datei, kein Verweis, kein Begriff unter `de/`.
- Knowledge-MCP: nichts gefunden. Keine Datei, kein Verweis, kein Begriff unter `de/`.
- Dateien mit echten Zugangsdaten: in den 61 gelesenen Dateien keine. Keine UUID, keine 24-stelligen Hex-Werte, keine 18-stelligen Zahlen, keine E-Mail-Adressen, keine Hostnamen oder Domains, keine Pfade mit Nutzernamen, kein Tenant.
- Vorlage `de/konfiguration/.env.example`: vorhanden, 311 Byte, geändert 23.10.2026 14:52:16, Rechte -rw-r--r--. Nicht geöffnet. Ob sie nur Platzhalter enthält, bleibt offen und sollte mit einem geeigneten Verfahren ohne Ausgabe der Werte geprüft werden.
- Verweise auf eine Secrets-Datei: nur allgemein (`verbindungen.md` Z. 26 „private lokale `.env`“, `profil-und-wissen.md` Z. 27, `aios-audit/references/prueffaelle.md` Z. 10). Keiner nennt einen Pfad.

## Verweise auf die zwei C-Skills

Direkte Verweise (Link oder Name) gibt es unter `de/` nur zwischen den beiden C-Skills selbst:

| Datei | Zeile | Verweis |
| --- | --- | --- |
| de/skills/planhat-zeiterfassung/SKILL.md | 10 | Link auf `zeiterfassung-vorbereiten/SKILL.md` |
| de/skills/zeiterfassung-vorbereiten/SKILL.md | 12 | Link auf `planhat-zeiterfassung/SKILL.md` |

Keine der 58 übrigen Dateien verlinkt oder nennt einen der beiden Skills.

Inhaltliche Abhängigkeit ohne Link (Zielsystem des C-Moduls im Kern beschrieben):

| Datei | Zeile | Art |
| --- | --- | --- |
| de/referenzen/externes-schreiben.md | 24 | Grenze für Planhat, die nur `planhat-zeiterfassung` braucht |
| de/referenzen/verbindungen.md | 16 | Planhat als gewünschte Verbindung für Zeiteinträge |

Abhängigkeiten der C-Skills vom Kern (bleiben bestehen, wenn die Skills in das C-Repo umziehen, die relativen Links brechen dann):

| C-Datei | Zeile | Ziel im Kern |
| --- | --- | --- |
| de/skills/planhat-zeiterfassung/SKILL.md | 8 | `regeln/kern.md`, `referenzen/ablage.md`, `referenzen/externes-schreiben.md` |
| de/skills/zeiterfassung-vorbereiten/SKILL.md | 8 | `regeln/kern.md`, `referenzen/ablage.md` |

Hinweis außerhalb des Prüfumfangs: Auch außerhalb von `de/` nennen Dateien die C-Skills, unter anderem `en/skills/planhat-time-tracking/SKILL.md`, `en/skills/prepare-time-entries/SKILL.md`, `README.de.md`, `uebernahmeliste.md`, Dateien unter `docs/` und `pruefungen/`. Diese Dateien wurden nicht inhaltlich geprüft.

## Nicht geprüft

- Inhalt von `de/konfiguration/.env.example` (Grenze des Auftrags).
- Git-Historie der Dateien unter `de/` auf frühere Fassungen mit Firmen- oder Zugangsdaten.
- Dateien außerhalb von `de/`, auch die englischen Gegenstücke unter `en/`.
