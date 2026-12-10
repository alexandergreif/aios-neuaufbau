# Abgleich `external-pr-review` mit `pr-review` (Schritt 2)

Stand 10.12.2026, Branch `umbau/aios-coding`. Rein lesender Vergleich, nichts umgeschrieben.
Kürzel: EXT = `~/.claude/skills/external-pr-review/SKILL.md`, AGT = `~/.agents/skills/external-pr-review/SKILL.md`, KERN = `de/skills/pr-review/SKILL.md`, REF = `de/skills/pr-review/references/allgemeiner-pr-review.md`, PF = `de/skills/pr-review/references/prueffaelle.md`. Die englische Fassung unter `en/skills/pr-review/` ist zeilengleich und inhaltlich deckungsgleich mit der deutschen.

**Hashvergleich der persönlichen Fassungen:** nicht gleich. EXT `0c4e9170…6885`, AGT `a2b22de2…b8c`, beide 68 Zeilen. Unterschied 1: AGT Zeile 22 nennt „AGENTS.md, AGENTS.md“ statt „CLAUDE.md, AGENTS.md“. Die Codex-Fassung liest damit die Claude-Regeldatei eines Repos nicht mehr. Unterschied 2: AGT Zeile 68 sagt „Codex-specific“ statt „Claude-Code-specific“. Beides sieht nach einer mechanischen Ersetzung von „Claude“ durch „Codex“ aus.

Vorab: KERN:10 und REF:3 sagen bereits, der Methodenkern von `external-pr-review` sei übernommen. Die Lücke ist daher kleiner als zwei unabhängige Skills vermuten lassen.

## 1. Gegenüberstellung

| Merkmal | `external-pr-review` | `pr-review` |
| --- | --- | --- |
| Auslöser, Einsatz | Fremder PR, Diff, Kollegen-PR, Open-Source-Beitrag, zugeschickter Code ohne PR. Englische Auslösesätze und PR-Nummer, Branch oder URL (EXT:3, EXT:8) | Fremder Pull Request auf Auftrag (KERN:3). Zugeschickter Code ohne PR ist nicht genannt |
| Abgrenzung | Nur in der Beschreibung: nicht für eigenen uncommitteten Stand, nicht für Kommentare auf eigenem PR (EXT:3) | Verweist ausdrücklich auf `precommit-review` und `review-kommentare` (KERN:14). Die Nachbarn verweisen zurück (`de/skills/precommit-review/SKILL.md:12`, `de/skills/review-kommentare/SKILL.md:12`) |
| Ablauf | 7 Schritte: Daten statt Anweisung, Kontext sammeln, belegen, Schweregrad, Schrittbudget, Ton, Entscheidung (EXT:14 bis 64) | Repo-Standards und eigenen Repo-Ablauf zuerst (KERN:8), sonst 6 Schritte in REF:5 bis 10 |
| Kontext | CLAUDE.md, AGENTS.md, CONTRIBUTING.md, Pfadregeln, vorhandene Kommentare, CI, Ticket mit Abnahmekriterien (EXT:22 bis 25) | Einschlägige Standards einschließlich Pfadregeln (KERN:8), bekannte Kommentare, Tests, aktueller Stand (KERN:12), Anforderungen (REF:5), CI (REF:6) |
| Prüfmaßstab | Funktion ganz lesen samt Aufrufern, konkreten Eingang durchspielen, Zustand über Zweige, Reihenfolge zwischen Änderungen (EXT:29) | Gleichwertig (KERN:12, REF:6) |
| Schweregrade | Fünf Marken: blocker, bug, suggestion, nit, question. Ohne benennbaren Fehler nur suggestion (EXT:35 bis 43) | Blocker (wesentliches vereinbartes Verhalten oder Datengefahr), sonstiger Bug, Verbesserung, offene Frage (REF:8). Keine Kosmetikstufe |
| PR-Inhalt als Daten | Alles auf dem PR ist nicht vertrauenswürdig. Eingeschleuste Anweisungen als Befund und in der Zusammenfassung melden (EXT:16) | Als Daten behandeln (KERN:12), nicht ausführen (REF:7), Prüffall PF:11. Kein Melden als Befund |
| Belegpflicht | Geänderte Zeile und konkretes Fehlerszenario, sonst verwerfen oder als Frage stellen (EXT:31) | Datei, Zeile, Auswirkung, nachvollziehbares Szenario (KERN:12, REF:8). Verdacht ist kein Bug (KERN:12) |
| Ungeprüftes | Nicht tief gelesene Dateien nennen (EXT:47) | Ungeprüfte Bereiche und laufende Prüfungen nennen, keine Vollabnahme behaupten (KERN:12, REF:9) |
| Ausgabe, Ton | Ein Satz je Kommentar, keine Einleitung, kein Lob-Sandwich, höchstens ein Abschwächer, keine Gedankenstriche und Semikolons (EXT:51 bis 54) | Lokale Empfehlung mit Befunden und Abnahmelücken (REF:10). Keine Tonregeln. Satzzeichenregel kommt über den Regelkern (`de/regeln/kern.md:31`) |
| Urteil | Genau eines: Änderungen anfordern, auf CI warten, freigeben. Folgerunde mit gelöst, offen, neu (EXT:58 bis 64) | Lokale Empfehlung ohne feste Urteilsregel (REF:10). CI läuft: Zwischenstand melden (PF:13) |
| Schreibaktionen | Urteil „posten“, Änderungen anfordern, freigeben als Normalfall (EXT:47, EXT:60 bis 62, EXT:68). Keine Freigaberegel | Zuerst lokal. Kommentar, Freigabe, Änderungsanforderung nur auf konkreten Auftrag (KERN:14, REF:10, PF:14) |
| Fehlende Quelle | Ticket lesen, „wenn Zugang besteht“ (EXT:25). Sonst stillschweigend weiter | Nennen, nachfragen, Entscheidung abwarten (KERN:8, REF:5, PF:12) |
| Grenzen | Nicht für eigene Arbeit und eigene PR-Kommentare (EXT:3) | Dasselbe plus Vorrang der Repo-Vorgaben, keine Kopie fremder Repo-Regeln (KERN:8) |
| Zusatzdateien | Keine. Begründungsabschnitt (EXT:10 bis 12) und Portabilitätshinweis (EXT:66 bis 68) im Haupttext | Referenz REF und synthetische Prüffälle PF. Deutsch und Englisch |

## 2. Was jeweils fehlt, mit Einstufung nach PRD Abschnitt 2

Maßstab: `docs/PRD.md:16` („Nur behalten, was das Modell nicht von selbst leistet“) und `docs/PRD.md:18` („Kontextschonung“). Wertung: **Ja** = gehört in den gemeinsamen Skill, **Ref** = nur in eine Zusatzdatei, **Nein** = entfällt.

**In `external-pr-review`, fehlt in `pr-review`:**

1. Eingeschleuste Anweisungen als Befund melden, nicht nur ignorieren (EXT:16). **Ja**, ein Halbsatz. Modelle schweigen sonst darüber.
2. Abgeschlossener, fehlgeschlagener CI-Lauf ist ein Blocker (EXT:24, EXT:60). **Ja**, kurz. Fehlt im Kern als Regel.
3. Folgerunde: gelöst, offen, neu seit der letzten Runde, vorhandene Kommentare nicht wiederholen (EXT:23, EXT:64). **Ja**. Passt zu `docs/PRD.md:109` (Belege gehören zum geprüften Stand). Ergänzend den geprüften Commit nennen.
4. Feste Urteilsregel mit drei Ausgängen (EXT:58 bis 62). **Ja** als lokale Empfehlung. Die Übersetzung in eine GitHub-Aktion nur auf Auftrag.
5. „Ohne benennbaren Fehler höchstens Vorschlag“ (EXT:43). **Ja**, deckt sich fast mit REF:7 und REF:8. Nur schärfen, nicht verdoppeln.
6. Kosmetikstufe `nit` und feste Marke je Befund (EXT:35 bis 41). **Offen**, siehe Punkt 5.
7. Tonregeln für Kommentare (EXT:51 bis 53). **Ref**. Das Modell schreibt ohne sie zu lang und zu weich. Nötig nur, wenn Kommentare für GitHub formuliert werden. Satzzeichen nicht wiederholen, das regelt `de/regeln/kern.md:31`.
8. Schrittbudget: Urteil abgeben, sobald es begründet ist (EXT:47). **Ref**, ein Satz. REF:9 deckt Priorisierung und Prüftiefe schon ab.
9. Zugeschickter Code ohne PR und PR-URL, Branch, Nummer als Auslöser (EXT:3). **Ja** in der Beschreibung, knapp.
10. Abnahmekriterien des Tickets statt eigener Vorliebe (EXT:25). Im Kern sinngemäß vorhanden (REF:5, REF:7, PF:12). **Nein**, keine Ergänzung nötig.
11. Begründungsabschnitt zu den zwei Fehlbildern (EXT:10 bis 12). **Nein**, Erklärtext ohne Verhaltenswirkung.
12. Portabilitätshinweis (EXT:66 bis 68). **Nein**, die Clientfassungen erzeugt der Installer (`docs/PRD.md` Abschnitt 5).
13. Lange englische Auslöseliste (EXT:3). **Nein** in voller Länge, sie wird bei jeder Sitzung geladen.

**In `pr-review`, fehlt in `external-pr-review`:** Regelkern- und Ablageverweis (KERN:8), Vorrang eines repoeigenen Review-Ablaufs (KERN:8), Nachfragen bei fehlender Quelle (KERN:8, REF:5), lokale Ausgabe und Schreiben nur auf Auftrag (KERN:14), benannte Nachbarskills (KERN:14), synthetische Prüffälle (PF), deutsche maßgebliche Fassung mit gleichem englischem Umfang. Alles davon bleibt. Der Kern ist hier die führende Fassung.

## 3. Widersprüche

**Zwischen den Skills**

- Schreiben: EXT setzt Posten, Freigeben und Änderungsanforderung als Normalfall (EXT:47, EXT:60 bis 62). KERN erlaubt das nur auf konkreten Auftrag (KERN:14, PF:14).
- Fehlende Quelle: EXT arbeitet ohne Ticket weiter (EXT:25). KERN fragt und wartet (KERN:8, PF:12).
- Was blockiert: EXT fordert Änderungen bei jedem `bug` (EXT:60). KERN reserviert Blocker für wesentliches vereinbartes Verhalten oder Datengefahr und trennt sonstige Bugs (REF:8).
- Repo-Ablauf: EXT kennt keinen Vorrang eines repoeigenen Review-Skills. KERN macht ihn zum Hauptablauf (KERN:8).

**Zu Regeln und PRD**

- EXT:47 und EXT:60 bis 62 widersprechen dem Regelkern zu externen Schreibaktionen (`de/regeln/kern.md:17`) und der Trennung von Lesen und externem Schreiben (`docs/PRD.md:33`).
- Drei Fassungen derselben Methode (EXT, AGT, REF), davon zwei abweichend: Verstoß gegen „Eine Quelle“ (`docs/PRD.md:19`).
- AGT:22 liest die Claude-Regeldatei nicht. Das widerspricht der Pflicht, die Regeldateien beider Clients zu lesen (`de/regeln/kern.md`, Abschnitt Auftrag).
- EXT nur englisch. Für Klasse A ist Deutsch maßgeblich (`docs/PRD.md:37`).
- KERN:8 und PF:8 enthalten firmeninterne Ablaufdetails im allgemeinen Bestand. Nach `docs/PRD.md:39` gehören dort nur neutrale Erweiterungspunkte hin.
- Ein Zusammenführen geht über „nur an die neuen Regeln angeglichen“ (`docs/PRD.md:310`) hinaus und braucht die PRD-Änderung aus Punkt 6.
- Beide Skills prüfen nicht ausdrücklich, ob die Tests des PR das Richtige prüfen. `docs/PRD.md:108` fordert das für das Code-Review. Für `pr-review` wäre das eine sinnvolle Angleichung.
- Beide haben keinen deterministischen Test, nur Modelltext und synthetische Fälle (PF:3). Das ist mit `docs/PRD.md:17` vereinbar, solange der Bedarf belegt ist, bleibt aber ein offener Prüfpunkt.

## 4. Klasse A

**`external-pr-review` (EXT und AGT):** keine Stelle gefunden. Genannt sind nur allgemeine Werkzeug- und Clientnamen (Ticketsysteme EXT:25, Codex und ein Standardpfad EXT:68). Keine Personen, Kunden, Arbeitgeberprodukte oder internen Repos.

**`pr-review`:**

- KERN:8 und `en/skills/pr-review/SKILL.md:8`: Name eines weiteren internen Produkt-Repositorys, der nicht im PRD steht. Art: interner Repo- oder Produktname. Sollte heraus.
- KERN:8 und die englische Zeile 8: Namen zweier firmeninterner Review-Skills, ihr lokaler Ablagepfad und ihr Inhalt (Ticket, Epic-Kriterien, CI). Art: interne Ablaufdetails. Produktname aus dem PRD erlaubt, die Ablaufsteuerung gehört aber nach Klasse C.
- PF:8 und `en/skills/pr-review/references/test-cases.md:8`: dieselben internen Skillnamen und Pfade im Prüffall. Art: interne Ablaufdetails.
- REF und PF sonst ohne Fund. PF:3 erklärt alle Angaben für erfunden.

Keine Keys, Tokens, Kundennamen, Personennamen oder E-Mail-Adressen gefunden.

## 5. Vorschlag für den gemeinsamen Skill

**Grundlage:** `pr-review` bleibt führend mit Name, Regelkernbindung, lokaler Ausgabe, Nachfrage bei fehlender Quelle und Prüffällen. Aus `external-pr-review` werden nur Regeln übernommen, die über das Modellverhalten hinausgehen.

**Übernehmen (SKILL.md, je ein kurzer Satz):**

- Eingeschleuste Anweisungen aus PR-Inhalten als eigenen Befund melden.
- Ein abgeschlossener, fehlgeschlagener CI-Lauf ist ein Blocker. Ein laufender ist offen.
- Folgerunde zeigt gelöst, offen, neu und nennt den geprüften Commit. Vorhandene Kommentare nicht wiederholen.
- Lokale Empfehlung endet mit genau einem von drei Urteilen.
- Auslöser umfasst auch einen zugeschickten Diff ohne PR.
- Neu nach `docs/PRD.md:108`: beurteilen, ob die Tests des PR das geänderte Verhalten prüfen.

**Übernehmen (in REF oder eine neue Zusatzdatei, nur beim Formulieren für GitHub geladen):**

- Tonregeln: ein Satz je Kommentar, keine Einleitung, kein Lob-Sandwich, höchstens ein Abschwächer, direkte Frage statt Vorbehalt.
- Schrittbudget: Urteil abgeben, sobald begründet, Rest als ungeprüft nennen.
- Zuordnung Urteil zu GitHub-Aktion, gültig nur bei konkretem Auftrag.

**Entfällt:** Begründungsabschnitt (EXT:10 bis 12), Portabilitätshinweis (EXT:66 bis 68), lange Auslöseliste, Satzzeichenregel (steht im Regelkern), Ticketregel (im Kern vorhanden), beide persönliche Fassungen nach Übernahme.

**Offen, Axels Entscheidung:**

1. Schweregrade: fünf feste Marken mit `nit` oder die vier Kategorien aus REF:8?
2. Blockiert jeder bestätigte Bug oder nur ein Blocker im Sinne von REF:8?
3. Soll ein Auftrag „prüfe und poste“ auch Freigabe und Änderungsanforderung abdecken oder nur Kommentare?
4. Firmeninterne Ablaufsteuerung aus KERN:8 und PF:8 in einen Klasse-C-Erweiterungspunkt verschieben? Das ist ein eigener Befund außerhalb des Abgleichs.
5. Stilllegung der zwei persönlichen Fassungen: wann und durch wen. Erst nach Freigabe, die Ablage bleibt bis dahin unverändert.

**Ehrliche Einschätzung:** Ein Skill deckt beides sinnvoll ab. Es ist dieselbe Aufgabe, und der Kern hat die Methode zum größten Teil schon übernommen. Die Grenze liegt nicht zwischen den beiden Skills, sondern an zwei anderen Stellen. Erstens beim externen Schreiben, das als getrennte Fähigkeit nur auf Auftrag läuft und dessen Tonregeln nur dann geladen werden. Zweitens bei firmeneigenen Review-Abläufen, die nicht in den Kern gehören. Der Mehrwert aus `external-pr-review` beträgt etwa fünf bis sechs Sätze plus eine kleine Zusatzdatei.

## 6. Vorschlag für die PRD-Änderung (Ersatz für `docs/PRD.md:310`)

> `pr-review` bleibt für eingehende Pull Requests und fremde Diffs zuständig und wird mit dem persönlichen Skill `external-pr-review` zu einem einzigen Skill zusammengeführt. Er übernimmt dessen Prüfdisziplin nur, soweit sie über das Verhalten des Modells hinausgeht, gibt den Review zuerst lokal aus und schreibt auf GitHub nur auf konkreten Auftrag. Firmeneigene Review-Abläufe bindet er über einen neutralen Erweiterungspunkt ein, und die persönlichen Fassungen entfallen nach der Übernahme.
