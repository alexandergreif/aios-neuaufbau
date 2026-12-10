# Schritt 2: Prüfung von drei Kandidaten für den Kern

Stand 10.12.2026. Unabhängige Prüfung, nur lesend. Grundlage: `docs/PRD.md` Abschnitt 2 (Zeilen 14 bis 20), Abschnitt 4 (Zeilen 35 bis 43), Abschnitt 14 (Zeilen 306 bis 313). Klon des alten Repos im Folgenden `KLON`. Nichts ausgeführt, keine Tests gestartet.

## Kandidat 1: Referenz zur Slack-Suche (K28)

**Quelle:** `KLON/aios/references/slack-suche.md`, 22 Zeilen, 4190 Bytes.

**B- und C-Inhalt, Zeile für Zeile:**
- Zeile 1 und 3: Titel und Einsatzbereich nennen „Kundenrecherche“ und „Kundenarbeit“ nur als Arbeitsart. Kein Kunde, keine Person.
- Zeile 7 bis 9: Werkzeugwahl und Freigabe. Zeile 8 nennt generische Connector-Werkzeugnamen und den Produktnamen Blockbrain. Keine Konto- oder Arbeitsbereichskennung.
- Zeile 13: Filter mit Platzhaltern (`NUTZER_ID`, `DATUM`), keine echte Kennung.
- Zeile 14: verlangt „bestätigte Kanalzuordnungen und Aliasse“ und „bekannte Kanal-IDs“. Das setzt eine persönliche oder firmeninterne Zuordnungsliste voraus (B oder C), enthält aber selbst keine Daten.
- Zeile 15 bis 22: allgemeines Vorgehen und ein neutrales Beispielergebnis.
- Ergebnis: Die Datei ist frei von B- und C-Daten. Einzige Abhängigkeit ist der Verweis in Zeile 14 auf eine Kanalzuordnung, die im Kern nur als neutraler Erweiterungspunkt stehen dürfte.

**Was ein aktuelles Modell nicht verlässlich von selbst leistet:**
1. Eine reine öffentliche Suche deckt Erwähnungen, private Kanäle und DMs nicht ab, auch wenn sie Treffer liefert. Ein kombinierter Werkzeugname belegt keinen Vollzugriff (Zeile 7).
2. Bei ausstehender Bestätigung für private Bereiche nicht still auf die öffentliche Suche zurückfallen und diese als vollständig melden (Zeile 9).
3. Suchsyntax nur bei belegter Unterstützung, echte geprüfte Kennung, Zeitzone des Auftrags, bei reinem Tagesfilter die Zeitstempel gegen die genaue Grenze prüfen (Zeile 13).
4. Kanalnamen können vom Thema abweichen. Namensmuster oder eine leere Kanalsuche beweisen nicht, dass es keinen Kanal gibt (Zeile 14).
5. Aufgaben stehen auch ohne Erwähnung in Kanälen. Threadantworten nachlesen (Zeile 15).
6. Seitenlimits beachten, unvollständig gelesene Ergebnisse als begrenzt führen (Zeile 16).
7. Ergebnis nennt geprüfte Bereiche und Lücken, keine pauschale Aussage „keine offenen Aufgaben“ (Zeile 20 bis 22).

Ein belegter Fehlerfall zu diesen Regeln liegt im Kern-Repo nicht vor. Dass sie aus beobachteten Fehlern stammen, ist eine Annahme.

**Was der Kern schon abdeckt:**
- `de/referenzen/verbindungen.md` Zeile 3: Ein Skill oder Zugang in einem anderen Client belegt keinen Dienstzugang. Zeile 19: Lücke benennen, vor eingeschränkter Grundlage fragen, ein ähnliches Werkzeug ersetzt die Quelle nicht stillschweigend. Das deckt Regel 2 sinngemäß. Zeile 13 nennt Slack nur mit Umfang und Schreibgrenze.
- `de/skills/tagesstart/SKILL.md` Zeile 10 (gezielt nach Zeitraum und Thema suchen), Zeile 12 (fehlende Treffer beweisen keine Erledigung) und Zeile 14 (Quellenabdeckung und Lücken zeigen). Das deckt Regel 7 und den Schluss von Regel 6 weitgehend.
- `de/skills/aufgabenassistenz/SKILL.md` Zeile 8 und 10: Lücken benennen, aus Nachrichten abgeleitete Aufgaben nur als Vorschlag.
- `de/skills/recherche/SKILL.md`: keine Regel zu Nachrichtenquellen. Die englischen Gegenstücke (`en/references/connections.md` Zeile 13, `daily-briefing`, `task-assistant`, `research`) entsprechen inhaltlich.
- Nicht abgedeckt: Regeln 1, 3, 4, 5 und die Seitenlimits aus Regel 6. Keine Referenz und kein Prüffall im Kern behandelt private Kanäle, DMs oder Paginierung.

**Wer würde laden, Kontextschonung:** Tagesstart, Aufgabenassistenz und Terminvorbereitung bei Slack als Quelle. Heute verlinkt kein Kern-Skill eine solche Referenz. Mit rund 1000 Tokens ist die Datei als bedingt geladene Zusatzdatei vertretbar, aber zu lang für eine Aufnahme in `SKILL.md` oder `verbindungen.md`. Regeln 1 bis 6 gelten sinngemäß auch für Microsoft Teams und Outlook Mail. Eine Slack-only-Datei würde dort eine zweite Pflegestelle nahelegen.

**Klasse-A-Urteil:** Ja, nach Entfernen der Kanalzuordnung aus Zeile 14 oder deren Umformung in einen neutralen Erweiterungspunkt.

**Empfehlung:** hängt an einer Entscheidung von Axel.
Frage: In welcher Form kommen die Suchregeln in den Kern?
- A: Eigene gekürzte Referenz `de/referenzen/slack-suche.md` und englisches Gegenstück, nur bei Slack als Quelle aus Tagesstart und Aufgabenassistenz verlinkt.
- B: Die Regeln 1 bis 6 dienstneutral als kurze Referenz zur Nachrichtensuche (Slack, Teams, Mail) mit Slack als Beispiel, bedingt verlinkt aus denselben Skills. Doppelungen mit `verbindungen.md` und Tagesstart entfallen.
- C: Nicht aufnehmen, weil kein Fehlerbeleg vorliegt.
- Meine Empfehlung: B. Sie deckt die echten Lücken, hält eine Quelle für alle Nachrichtendienste und lädt nur bei Bedarf.

**Vor einer Aufnahme:** Zeile 14 neutralisieren, Doppelungen zu `verbindungen.md` und Tagesstart streichen, englische Fassung, je ein Prüffall in `tagesstart/references/prueffaelle.md` (nur öffentliche Suche verfügbar, Ergebnis nennt die Lücke) und im englischen Gegenstück.

## Kandidat 2: Test zum Konzept-Renderer (T15)

**Quelle:** `KLON/tests/test_use_case_konzept.py`, 272 Zeilen, 14817 Bytes. Er ruft `KLON/skills/use-case-konzept/scripts/render.py` (381 Zeilen) als Unterprozess auf (Zeile 14, 69 bis 72).

**B- und C-Inhalt:**
- Testdaten sind synthetisch: Zeile 35 bis 37 („Synthetischer Musterkunde“, „Testredaktion“), Zeile 62 und 135 bis 137 nur `example.org` und `evil.example`, Zeile 219 eine synthetische Notiz. Keine Kunden, keine Personen, keine echten Adressen.
- Zeile 71 übergibt als Palettendatei `aios/references/kundenfarben.md` des alten Repos. Das ist eine Kundenfarbdatei, also C. Sie wurde nicht gelesen, nur ihr Vorhandensein geprüft.
- Zeile 108 erwartet den Palettennamen „blockbrain“. Der Name ist erlaubt, macht den Test aber von einer firmeninternen Palette abhängig.
- Alter Renderer: Zeile 371 setzt „blockbrain“ als Standardpalette, Zeile 372 einen persönlichen Pfad im Home-Verzeichnis als Standard-Palettendatei. Zeile 323 lädt `assets/konzept.css` aus dem alten Skill.

**Wert ohne alten Renderer:** keiner. Der Test prüft ausschließlich Verhalten dieses Renderers: Kurz- und Langfassung aus einer Inhaltsdatei, Hash-Manifest, Escaping in jedem Kontext, Ablehnung unsicherer Links, Quellenverweise je Fassung, SVG-Diagramme mit Sanitizing, keine Teilausgabe, Erhalt vorhandener Ziele und Symlinks. Die Prüfideen sind gut und allgemein, als Datei ohne Prüfling aber nicht lauffähig.

**Deckt der Kern-Renderer dieselbe Aufgabe?** Nein. `de/werkzeuge/unterlagen/render.py` erzeugt Präsentation, Handout und Beispiele (Zeile 20) aus einem anderen Schema, ohne Kurz- und Langfassung, ohne Quellenverweise je Fassung und ohne SVG-Diagramme. Gemeinsam sind Palettenprüfung (`palette_from`, Zeile 113 dort, Zeile 158 alt), Hash-Manifest und das Erhalten vorhandener Ziele. Der Kern nutzt dafür `scripts/safe_files.py` (Zeile 16 und 250), der alte Renderer eine eigene Lösung mit `tempfile` (Zeile 343 bis 352). `tests/test_renderer_adoption.py` prüft nur den Unterlagenrenderer, für Deutsch und Englisch.

**Lage im Kern:** `de/skills/use-case-konzept/SKILL.md` Zeile 14 und `references/prueffaelle.md` Zeile 9 sagen ausdrücklich, ein alter Renderer sei keine ungeprüfte Vorgabe. `uebernahmeliste.md` Zeile 20 (Eintrag 105) führt „Renderer separat prüfen“ als offen.

**Klasse-A-Urteil:** Der Test selbst ist A-fähig nach zwei Änderungen (synthetische Palette statt Kundenfarbdatei, keine feste Erwartung „blockbrain“). Er ist aber nur zusammen mit dem Renderer sinnvoll.

**Empfehlung:** hängt an einer Entscheidung von Axel (sie ist zugleich der offene Teil von Eintrag 105).
Frage: Bekommt der Skill `use-case-konzept` im Kern wieder einen HTML-Renderer?
- A: Ja. Renderer, `konzept.css` und Test kommen als eine Einheit in die Auswahl. Umsetzung ab Schritt 3.
- B: Nein. Konzepte entstehen als Markdown oder über den vorhandenen Unterlagenrenderer. Test und Renderer entfallen.
- Meine Empfehlung: A, falls Axel HTML-Konzepte für Kunden weiter nutzt. Der Renderer ist deterministischer Code mit Sicherheitsprüfungen, die ein Modell nicht verlässlich von selbst leistet (PRD Zeile 17). Sonst B.

**Vor einer Aufnahme (bei A):** Renderer nach `de/werkzeuge/konzept/` und `en/tools/` legen. `--palette-file` zur Pflicht machen, Standardpfad und Standardpalette entfernen wie im Unterlagenrenderer. Zielschutz auf `safe_files` umstellen und Palettenprüfung mit dem Unterlagenrenderer teilen (eine Quelle). `konzept.css` auf B- und C-Inhalt prüfen (nicht gelesen). Test auf Kernpfade und eine synthetische Palette umstellen, für beide Sprachen wie `test_renderer_adoption.py`. Skilltext Zeile 14 und Prüffall 5 anpassen. Visuelle Abnahme im Browser bleibt offen wie beim Unterlagenrenderer.

## Kandidat 3: Skill `humanizer`

**Tatsachen:**
- `~/.claude/skills/humanizer/SKILL.md` und `~/.agents/skills/humanizer/SKILL.md` sind bytegleich. SHA-256 `243aecdafecb5e11c2d45e2e088b7876e3f6eee34aa50c53f624d8468039afa8`, gleich dem Wert in `inventar/uebersicht.md` Zeile 33.
- Größe 34017 Bytes, 622 Zeilen, rund 5200 Wörter. Sprache Englisch.
- Kopf (Zeile 1 bis 20): `name` humanizer, `version` 2.8.2, `description` (mehrzeilig, englisch, Bezug auf den Wikipedia-Leitfaden zu Merkmalen von KI-Text), `license` MIT, `compatibility` any-agent, `allowed-tools` mit Read, Write, Edit, Grep, Glob und AskUserQuestion. Kein Autor- und kein Copyright-Feld. Quelle laut Abschnitt „Reference“ (Zeile 618 bis 622) die Wikipedia-Seite „Signs of AI writing“ als inhaltliche Grundlage, nicht als Herkunft der Datei.
- Aufbau: Aufgabe (Zeile 26), optionale Stimmkalibrierung an einer Schreibprobe (38), Abschnitt zu Persönlichkeit (59), 33 nummerierte Muster in fünf Gruppen (Inhalt 1 bis 6, Sprache und Grammatik 7 bis 13, Stil 14 bis 19, Kommunikation 20 bis 22, Füllwörter und Absicherung 23 bis 33, ab Zeile 88), Erkennungshinweise mit Fehlalarmen (523), Ablauf Entwurf, Selbstprüfung und Endfassung (561), ausführliches Beispiel (571), Quelle (618).
- Persönliche oder firmeninterne Angaben: keine gefunden. Das Beispiel ist ein erfundener Reisebericht. Keine Pfade, Namen oder internen Adressen.
- Beispiele und Vorher-Texte enthalten Gedankenstriche und Semikolons (11 und 8 Zeilen), als zitierte Fehlerbeispiele zulässig.

**Verweis im Regelkern:** `de/regeln/kern.md` Zeile 31: „Prüfe Texte an andere Personen vor einem beauftragten Versand zusätzlich mit dem Humanizer. Diese Textprüfung ersetzt keine Versandbefugnis.“ `en/rules/core.md` Zeile 31 sinngleich. Der Verweis nennt den Skill nur namentlich, ohne Link. Im Kern existiert der Skill nicht, der Verweis läuft heute ins Leere.

**Was für den Kern fehlt:**
- Deutsche Fassung. Deutsch ist maßgeblich (PRD Zeile 37). Die Muster sind auf englische Texte zugeschnitten (etwa Muster 7 KI-Vokabular, 8 Kopula, 17 Title Case, 19 Anführungszeichen). Für deutsche Texte, den Standardfall, braucht es angepasste Muster, nicht nur eine Übersetzung.
- Englische Fassung im Kernformat unter `en/skills/`.
- Prüffälle in `references/prueffaelle.md` und `references/test-cases.md` wie bei allen anderen Kern-Skills.
- Länge: Die Kern-`SKILL.md` haben 14 bis 27 Zeilen und 1647 bis 2885 Bytes. Der Humanizer ist mit 622 Zeilen und 34017 Bytes rund zwölfmal so groß wie der größte. Nach PRD Zeile 18 gehören die Musterliste, die Erkennungshinweise und das Beispiel in Zusatzdateien unter `references/`.
- Kopf: Kern-Skills führen nur `name` und `description`. `allowed-tools` mit AskUserQuestion ist Claude-spezifisch und passt nicht zu Codex.
- Lizenzhinweis: Der Kopf nennt MIT, aber keinen Copyright-Inhaber. MIT verlangt, den Copyright- und Lizenzhinweis bei Weitergabe beizulegen. Laut `.aios/NOTIZEN.md` Zeile 176 muss ein nötiger Hinweis mit in den öffentlichen Kern, die Quelle nennt Axel bei der Aufnahme.
- Abgleich mit Regelkern Zeile 31: Muster 14 (Gedankenstriche streichen) deckt sich mit der Kernregel. Eine Regel zu Semikolons fehlt im Skill.

**Klasse-A-Urteil:** A, wie entschieden. Kein B- oder C-Inhalt.

**Empfehlung:** in die Auswahl für den Kern.

**Vor einer Aufnahme:** Herkunftsangabe und vollständigen MIT-Hinweis von Axel übernehmen und im Kern ablegen. Kurze deutsche `SKILL.md` mit Auftrag, Ablauf und Grenze (prüft Text, versendet nichts), Muster und Beispiele in `references/`, deutsche Muster ergänzen, Semikolonregel aus dem Regelkern aufnehmen. Englische Fassung mit gleichem Umfang. Prüffälle für beide Sprachen. Den Verweis im Regelkern Zeile 31 auf den Skill verlinken, sobald er im Kern liegt.

## Prüfhinweis

Diese Datei ist das Ergebnis eines unabhängigen Prüfagenten. Nicht gelesen wurden die Kundenfarbdatei, `konzept.css` und der alte Skilltext von `use-case-konzept`. Keine Tests ausgeführt.
