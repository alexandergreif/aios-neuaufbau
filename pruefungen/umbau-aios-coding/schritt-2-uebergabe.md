# Übergabe Schritt 2: Allgemeinen Bestand auswählen

Stand: 10.12.2026. Grundlage ist [docs/PRD.md](../../docs/PRD.md), Abschnitt 12 (Schritt 2) und Abschnitt 14. Die Ergebnisse im Einzelnen stehen in [schritt-2-auswahl.md](schritt-2-auswahl.md) und den dort genannten Beilagen.

Schritt 2 ist bearbeitet. Die Abschnitte 1 bis 7 zeigen den Stand des ersten Commits von Schritt 2 (`717ba98`). Damals war nichts gepusht und die Abnahme stand aus. Axels Antworten vom 10.12.2026, seine Freigabezeile für Schritt 2b und die Folgearbeiten stehen in Abschnitt 8.

## 1. Was erledigt ist

1. **Start.** Axel hat die Freigabezeile eingetragen und die Startmeldung nach PRD bestätigt. Der Vergleich gegen die Hash-Basis meldete 0 Abweichungen in Klasse `fest` und 244 in Klasse `beweglich`.
2. **Kern geprüft.** Jede Datei von Paket, Installer und Tests ist auf Klasse A geprüft, dazu die Wurzeldateien und die Dokumentation. Deutsch und Englisch sind Paar für Paar verglichen.
3. **Vier Skills entfernt.** `zeiterfassung-vorbereiten`, `planhat-zeiterfassung`, `prepare-time-entries` und `planhat-time-tracking` sind aus dem Kern genommen und liegen in `aios-blockbrain`. Tests und Dokumente zum aktuellen Stand zählen jetzt 19 Skills. Die Übersichtszeichnung ist neu erzeugt.
4. **Erweiterungsrepo verteilt.** Der gesicherte Stand von `aios-extras` ist auf `aios-privat` (453 Dateien) und `aios-blockbrain` (122 Dateien) verteilt. Nach `aios-blockbrain` gingen außerdem die 8 Dateien der vier Skills und die 11 bestätigten Dateien des alten AIOS.
5. **Kandidaten geprüft.** `humanizer` ist als ausgewählt erfasst. Die Referenz zur Slack-Suche und der Test zum Konzept-Renderer hängen an je einer Entscheidung von Axel.
6. **PR-Review abgeglichen.** `external-pr-review` ist mit `pr-review` verglichen, ein Vorschlag und ein Satz für das PRD liegen vor.
7. **PRD nachgezogen.** Die Zeile zu den lokalen Codex-Fassungen führt sie jetzt als verworfen, mit Axels Zustimmung vom 10.12.2026.

## 2. Ergebnisse mit Belegen

| Ergebnis | Beleg |
| --- | --- |
| Paket: 104 Dateien A sauber, 10 mit Stelle, 8 nicht A (die vier Skills), 2 offen | `schritt-2-auswahl.tsv`, `schritt-2/kern-de.md`, `schritt-2/kern-en.md` |
| Installer und Tests: 34 A sauber, 5 mit Stelle | `schritt-2/kern-code-doku.md`, Teil 1 |
| Deutsch und Englisch: 60 von 62 Paaren deckungsgleich, eine gewollte Abweichung, ein Paar nicht geöffnet | `schritt-2/paritaet.md` |
| Steuerweg, Knowledge-MCP und Zugangsdaten liegen nicht im Paket | `schritt-2/kern-de.md`, `schritt-2/kern-en.md` |
| Je Sprache 19 Skills und 58 Dateien | `git ls-files de en` |
| Testsuite: 179 Tests fehlerfrei, vor und nach der Änderung. Den Lauf vor dem Entfernen belegt nur ein Protokoll der Hauptsession | `python3 -B -m unittest discover -s tests` |
| Update vom alten Paket entfernt die zwei Zeiterfassungs-Skills samt Links | neue Prüfung in `tests/test_update_compatibility.py` |
| gitleaks 8.30.1 im Kern: kein Treffer im aktuellen Stand | `gitleaks dir .` |
| Verteilung: 453 Dateien nach B, 141 nach C, 0 Abweichungen zur Quelle | `verteilung_schritt2.py`, `.aios/herkunft.tsv` in beiden Repos |
| Quelle der Verteilung stimmt mit dem lebenden `~/aios-extras` überein | 576 Dateien nach SHA-256, eine nach Größe |
| `aios-privat`: Commit `ce6e6b2` (Verteilung) und `c35a93a` (Notiz berichtigt) auf `umbau/verteilung`, 457 Dateien, nicht gepusht | `git -C ~/aios-privat log` |
| `aios-blockbrain`: Commit `21d3148` (Verteilung) und `75e87e8` (Notiz berichtigt) auf `umbau/verteilung`, 145 Dateien, nicht gepusht | `git -C ~/aios-blockbrain log` |
| Produktive Ablage unverändert: am Ende wieder 0 Abweichungen in `fest` und dieselben 244 in `beweglich` | `hash_basis.py --vergleich` |

## 3. Abweichungen

### Vom PRD

- **Keine neue Hauptsession.** Schritt 2 lief nach einer Kontextverdichtung in der Session von Schritt 1. Das ist Axels ausdrückliche Wahl.
- **Freigabezeile mit Zusatz.** Die Zeile trägt hinter dem Datum einen Zusatz, den das Format nicht vorsieht. Die Hauptsession hat sie als gültig gelesen.
- **Umsetzung durch die Hauptsession.** Das PRD sieht Opus-Subagenten für die Umsetzung vor. Entfernen der Skills, Anpassen der Tests und Dokumente, das Verteilskript und die Verteilung hat die Hauptsession selbst ausgeführt. Bewertet haben unabhängige Opus-Prüfagenten.
- **Mehr als Zählstellen geändert.** Der Update-Test hat eine zusätzliche Prüfung bekommen: Die alte Installation enthält die zwei Zeiterfassungs-Skills samt Links, nach dem Update sind sie weg. `README.de.md` und `docs/bestand/englische-fassung.md` haben je einen Hinweissatz bekommen, dass die Zeiterfassungs-Skills den Kern verlassen haben.
- **Datierte Belege nicht angepasst.** 31 der 74 Folgestellen stehen in Dokumenten, die einen früheren Stand festhalten. Sie nennen weiter 21 Skills. Das ist eine Annahme der Hauptsession.
- **Acht Stellen zum aktuellen Stand nicht angepasst.** Von den 43 Folgestellen zum aktuellen Stand sind 35 angepasst. Vier sind Stellen mit Firmenbezug im Paket und gehen in Schritt 3. Zwei stehen in `paketumfang-und-umsetzung.md` (Frage 13). Zwei weitere bleiben bewusst stehen: der Linktext „Unterlagen-/Zeiterfassungsreview“ in `README.de.md` Zeile 56, der auf einen datierten Prüfbericht zeigt, und Planhat in der Liste der Eigennamen in `docs/bestand/englische-fassung.md` Zeile 168. Die Einzelheiten stehen in der Auswahl in Abschnitt 3.
- **Stellen mit Firmenbezug bleiben im Kern.** Zehn Dateien des Pakets und fünf in Installer und Tests enthalten solche Stellen. Sie sind erfasst, aber nicht geändert, weil Schritt 2 nichts umschreibt. Bis zur Neutralisierung liegt damit Firmenbezug im allgemeinen Bestand.
- **Vorläufiger Aufbau in B und C.** Die Dateien liegen unter ihrem Quellpfad. Den Ordner `altbestand/agentic-os/`, die Herkunftsliste `.aios/herkunft.tsv` und den Branchnamen `umbau/verteilung` hat die Hauptsession gewählt.
- **Projektregister nicht ergänzt.** Die zwei neuen Ordner stehen nicht im Register, weil das Profil gesperrt ist.

### Von den harten Grenzen

- **Renderer aus `~/aios-extras` ausgeführt.** Für die zwei neuen PNG-Bilder lief `render_excalidraw.py` mit der dort vorhandenen Python-Umgebung, ohne `uv` und mit Ausgabe im Scratchpad. Der Git-Status von `~/aios-extras` ist danach unverändert. Die Rendervorlage enthält eine Netzadresse. Was sie beim Lauf geladen hat, ist nicht geprüft.
- **Wortzählung in zwei Vorlagen.** Eine Suche mit `git grep -c` hat in `de/konfiguration/.env.example` und `en/configuration/.env.example` das Wort „blockbrain“ gezählt. Ausgegeben wurde nur die Zahl, kein Inhalt.
- **Vorlage kopiert.** `mcp/knowledge/.env.example` ging mit dem Ordner nach `aios-blockbrain`. Ihr Inhalt wurde nicht gelesen, verglichen wurde nur die Größe.
- **Dateien in `~/aios-extras` gelesen.** Für den Vergleich mit dem Sicherungsstand hat die Hauptsession 576 Dateien des Arbeitsbaums gehasht. Geschrieben wurde dort nichts.
- **Zwischendatei eines Prüfagenten.** Der Prüfagent für `de/` hat im Scratchpad kurz eine Datei `teil2.txt` angelegt und wieder gelöscht.
- **Gelesen in der produktiven Ablage.** Zwei Prüfagenten haben je zwei Dateien gelesen: `SKILL.md` von `external-pr-review` und von `humanizer`, jeweils unter `~/.claude/skills` und `~/.agents/skills`.
- **Testordner im Home.** Die Testsuite legt ihre Testordner unter `~` an und räumt sie wieder ab. Ein älterer Ordner `~/.aios-test-claude-…` vom 23.10.2026 liegt dort weiter. Er stammt nicht aus dieser Sitzung und ist nicht angefasst.
- **Neue Ordner.** `~/aios-privat` und `~/aios-blockbrain` sind mit Axels Zustimmung angelegt.

## 4. Offene Fragen an Axel

Die ersten drei hängen an der Abnahme. Die übrigen können warten.

1. **Erster Push von `aios-privat` und `aios-blockbrain`.** Beide Repos sind auf GitHub leer, ein Pull Request nach `main` ist deshalb noch nicht möglich. Optionen: A, der Branch `umbau/verteilung` wird gepusht und bleibt Arbeitsbranch, `main` entsteht später mit der Modulstruktur. B, der Stand wird einmalig direkt als `main` gepusht. C, noch nicht pushen. Empfehlung: A, weil das keine Ausnahme von den Git-Regeln braucht und der Aufbau noch vorläufig ist.
2. **Organisationsangaben in `aios-blockbrain`.** Die Organisations-Domain und die Organisationskennungen liegen mit den Dateien jetzt auch dort. Dürfen sie in diesem privaten Repo bleiben, wie für `aios-extras` entschieden? Empfehlung: ja.
3. **Vier Dateien im Kern sind nicht A.** Das Entscheidungsprotokoll in `README.de.md` (ab Zeile 62) und die drei Dateien unter `inventar/` sind persönlich. Optionen: A, in Schritt 3 nach `aios-privat` verschieben und den Kopf von `README.de.md` als deutsche README neu fassen. B, als Verlauf im Kern lassen. C, aus dem Kern entfernen, die Historie behält sie. Empfehlung: A.
4. **Zwei Vorlagen `.env.example` im Kern.** Darf die Hauptsession sie öffnen? Sie liegen im öffentlichen Repo und sind als leere Vorlagen gedacht. Empfehlung: ja, damit das Urteil nicht offen bleibt.
5. **Slack-Suche (K28).** A, eigene gekürzte Referenz zur Slack-Suche. B, die Regeln dienstneutral als kurze Referenz zur Nachrichtensuche für Slack, Teams und Mail. C, nicht aufnehmen. Empfehlung des Prüfagenten: B.
6. **Konzept-Renderer (T15).** Bekommt `use-case-konzept` im Kern wieder einen HTML-Renderer? A, ja, dann kommen Renderer, Stildatei und Test als Einheit in die Auswahl. B, nein, Test und Renderer entfallen. Empfehlung des Prüfagenten: A, falls Axel HTML-Konzepte weiter nutzt, sonst B.
7. **PR-Review.** Fünf Fragen aus dem Abgleich: fünf Schweregrade mit `nit` oder die vier Kategorien von `pr-review`? Blockiert jeder bestätigte Bug oder nur ein Blocker? Deckt ein Auftrag zum Posten auch Freigabe und Änderungsanforderung ab? Gehen die firmeneigenen Review-Abläufe in einen Erweiterungspunkt der Klasse C? Wann werden die zwei persönlichen Fassungen stillgelegt?
8. **PRD-Satz zum PR-Review.** Vorschlag als Ersatz für den Satz in Abschnitt 14: „`pr-review` bleibt für eingehende Pull Requests und fremde Diffs zuständig und wird mit dem persönlichen Skill `external-pr-review` zu einem einzigen Skill zusammengeführt. Er übernimmt dessen Prüfdisziplin nur, soweit sie über das Verhalten des Modells hinausgeht, gibt den Review zuerst lokal aus und schreibt auf GitHub nur auf konkreten Auftrag. Firmeneigene Review-Abläufe bindet er über einen neutralen Erweiterungspunkt ein, und die persönlichen Fassungen entfallen nach der Übernahme.“ Eingetragen wird er erst mit Axels Zustimmung.
9. **Datierte Belege.** Bleiben die 31 Stellen in datierten Dokumenten unverändert? Empfehlung: ja.
10. **„Privat“ in aktuellen Dokumenten.** Die Übersichtszeichnung und ihr Generator nennen das Kern-Repo noch ein privates Repository. Es ist öffentlich. Jetzt berichtigen oder mit Schritt 3? Empfehlung: jetzt, es sind zwei Stellen im Generator.
11. **Sammelskript der Zeiterfassung.** `tests/test_arbeitsspuren.py` liegt in `aios-blockbrain`, das zugehörige Skript `arbeitsspuren.py` des alten AIOS nicht. Soll es aus dem Archiv dazukommen? Empfehlung: ja.
12. **Hooks, Statuszeilen und Startskript von `grafana`.** Sie sind als B und C entschieden, liegen aber in der Ablage der Clients. Annahme der Hauptsession: Sie kommen in Schritt 5 in die Repos.
13. **`paketumfang-und-umsetzung.md`.** Die Datei nennt Zeiterfassung und Planhat als Teil des geplanten Umfangs. Bleibt sie als Plan vom Oktober stehen? Empfehlung: ja, bis Schritt 3.

Weiter offen aus der Übergabe von Schritt 1 (Abschnitt 10) und nicht dringend: die Inventarpunkte 6, 8, 9, 11, 12, 16 und 19, der Push von `umbau/aios-coding`, `origin` für `~/aios-extras`, die Antwort-Entwürfe im Steuerweg, die Rechenregeln des Freitagslaufs, der Umzug von `aios-blockbrain`, die Nachträge aus dem Profil-Abgleich und das Ziel des Steuerwegs.

## 5. Risiken

- **Update entfernt die Zeiterfassung.** Ein Update einer echten Installation aus diesem Stand entfernt die zwei Zeiterfassungs-Skills. Das Modul in `aios-blockbrain` gibt es erst ab Schritt 5. Bis dahin darf die produktive Installation nicht aus dem Umbau-Branch aktualisiert werden. Sie ist ohnehin bis Schritt 7 gesperrt.
- **Firmenbezug im Kern.** Die erfassten Stellen stehen weiter im öffentlichen Repo. Sie standen dort schon vor Schritt 2.
- **`lernvideo` ist geteilt.** Der Skill in `aios-privat` läuft ohne den Stil aus `aios-blockbrain` nicht vollständig. Produktiv läuft er weiter aus `~/aios-extras`.
- **Links ins Leere.** Die vier Zeiterfassungs-Skills verlinken auf den Regelkern, der im Repo `aios-blockbrain` nicht liegt.
- **Drei Stände nur lokal.** `umbau/aios-coding`, `aios-privat` und `aios-blockbrain` sind nur auf diesem Mac committet. Die Inhalte der zwei neuen Repos lassen sich aus den Sicherungen neu verteilen.
- **Steuerweg ohne Ziel.** Der Steuerweg liegt in `aios-blockbrain`, sein Ziel ist der Pilot, den Axel löschen will.
- **Beilagen werden öffentlich.** Ein Push von `umbau/aios-coding` veröffentlicht auch die Unterlagen von Schritt 2. Axel entscheidet das vor dem ersten Push.
- **Secret-Scan vor dem Push meldet einen bekannten Treffer.** Die Ausnahme in `.gitleaksignore` von `aios-privat` ist an den Commit des Quellrepos gebunden. gitleaks meldet den öffentlichen Telemetrieschlüssel in `skills/media-use/scripts/lib/telemetry.mjs` Zeile 12 deshalb im neuen Repo wieder. Vor dem ersten Push braucht die Datei einen neuen Eintrag oder der Treffer wird bewusst hingenommen.
- **Prüflauf des Verteilskripts hat Grenzen.** `verteilung_schritt2.py` vergleicht jede erwartete Datei mit ihrer Quelle. Überzählige Dateien im Ziel erkennt der Prüflauf nicht, und symbolische Links vergleicht er nicht nach ihrem Ziel. Der Abschlussprüfagent hat deshalb zusätzlich die Git-Prüfsummen aller Dateien verglichen und keine Abweichung gefunden.
- **Interner Projektname in den Unterlagen.** Die Auswahl, die Auswahlliste und drei Beilagen nennen den Namen eines firmeninternen Projekts, weil er an den erfassten Stellen im Paket steht. Er steht schon heute im öffentlichen Kern, neu offengelegt wird nichts. Wird er in Schritt 3 aus dem Paket genommen, bleibt er in diesen Unterlagen stehen.
- **Vergleichsquellen sind temporär.** Die Exporte der Sicherungsstände liegen im Scratchpad. Sie lassen sich mit `git archive` aus den privaten Repos neu erzeugen, die Aufrufe stehen im Kopf von `verteilung_schritt2.py`.

## 6. Erster Schritt der nächsten Session

1. `docs/PRD.md`, `.aios/PLAN.md`, `.aios/NOTIZEN.md` und diese Übergabe lesen.
2. Prüfen, ob Axel Schritt 2 abgenommen und eine Freigabezeile für Schritt 2b eingetragen hat. Ohne sie beginnt nichts.
3. Axels Antworten auf die offenen Fragen mit Datum in `.aios/NOTIZEN.md` festhalten.
4. Die produktive Ablage gegen die Hash-Basis prüfen: `python3 -B pruefungen/umbau-aios-coding/hash_basis.py --vergleich pruefungen/umbau-aios-coding/hash-basis.tsv`.
5. Erst danach mit Schritt 2b (Zielstruktur und Modulvertrag) nach PRD Abschnitt 12 und Abschnitt 14 („Umfang von Schritt 2b“) beginnen. Die Liste der Stellen mit Firmenbezug aus `schritt-2-auswahl.md` geht als Eingabe in Schritt 3.

## 7. Prüfung

Sechs unabhängige Opus-Prüfagenten haben den Kern, den Gleichstand der Sprachen, die Kandidaten und den PR-Review-Abgleich bewertet. Ihre Berichte liegen unter `schritt-2/`. Ein weiterer, an der Umsetzung unbeteiligter Prüfagent hat danach die Änderungen im Kern, die Verteilung in beiden neuen Repos, die Auswahlliste, diese Übergabe und den Entwurf der Antwort an Axel gegen PRD und Quellen geprüft. Er hat keinen blockierenden Befund gemeldet, drei wichtige und neun geringe. Die Zahlen zu Skills, Dateien, Tests, Auswahlliste und Verteilung hat er selbst nachgerechnet und bestätigt. Die Befunde und die Korrekturen stehen in `.aios/NOTIZEN.md` unter „Schritt 2“. Ein neu gestarteter Prüfagent hat die Korrekturen nachgeprüft. Er hat alle zwölf Befunde als behoben oder als offen geführt bestätigt und drei neue gemeldet, einen wichtigen und zwei geringe. Auch sie sind berichtigt und von einem weiteren neu gestarteten Prüfagenten nachgeprüft. Die Ergebnisse stehen ebenfalls dort.

Nicht unabhängig geprüft sind der Bildinhalt der fünf früheren Architekturbilder und des englischen Übersichtsbilds, der Inhalt der drei Vorlagen `.env.example` und das Verhalten der Skills im Modell. Den Testlauf vor dem Entfernen der Skills belegt nur ein Protokoll der Hauptsession, das der Nachprüfagent gelesen hat. Der Abschlussprüfagent hat die sechs Beilagen nicht erneut gegen ihre Quellen geprüft und die produktive Ablage nicht gelesen. Die Hash-Basis hat er nach den Protokollen der Hauptsession beurteilt, nicht neu gerechnet. Das gilt auch für die Aussage, dass die produktive Ablage unverändert ist. Die Hauptsession hat den Vergleich nach allen Korrekturen wiederholt, das Protokoll ist bytegleich mit dem vom Start. Ob der Renderlauf unter `~/aios-extras` von Git ignorierte Dateien angelegt hat, ist nicht geprüft.

## 8. Nachtrag vom 10.12.2026: Axels Antworten und Folgearbeiten

Nach dem ersten Commit von Schritt 2 (`717ba98`) hat Axel alle 13 Fragen aus Abschnitt 4 beantwortet. Er hat außerdem in `.aios/PLAN.md` eine Freigabezeile für Schritt 2b eingetragen. Sie lautet „Freigabe Schritt 2b: Axel hat das am 10.12.2026 persönlich freigegeben.“ und weicht damit vom Format des PRD ab. Die Hauptsession liest sie als gültige Freigabe und als Abnahme von Schritt 2 und hat Axel das gemeldet.

### Antworten

| Nr. | Frage | Antwort von Axel | Folge |
| --- | --- | --- | --- |
| 1 | Erster Push der zwei neuen Repos | Option A | `umbau/verteilung` ist in beiden Repos gepusht. `main` entsteht später mit der Modulstruktur |
| 2 | Organisationsangaben in `aios-blockbrain` | dürfen bleiben | keine |
| 3 | Vier persönliche Dateien im Kern | Option A | Schritt 3 verschiebt Protokoll und Inventar nach `aios-privat` und fasst den Kopf von `README.de.md` als deutsche README neu |
| 4 | Zwei Vorlagen `.env.example` öffnen | ja | geöffnet, Urteil „A mit Stelle“ |
| 5 | Slack-Suche (K28) | Option B, dienstneutral für Slack, Teams und Mail | für den Kern ausgewählt, Umsetzung ab Schritt 3 |
| 6 | Konzept-Renderer (T15) | als Firmenmodul nach `aios-blockbrain`, nicht in den Kern | Renderer, Stildatei und Test sind dorthin kopiert |
| 7.1 | Schweregrade im PR-Review | vier Stufen ohne `nit`, feste Marke je Befund | Vorgabe für den gemeinsamen Skill |
| 7.2 | Wann eine Änderungsanforderung | der Skill empfiehlt sie bei jedem bestätigten Bug | Vorgabe. Der Kern zählt bisher nur Blocker als blockierend und hat keine eigene Regel dafür, wann er eine Änderungsanforderung empfiehlt. Auf GitHub gesetzt wird sie nach 7.3 weiter nur auf Auftrag |
| 7.3 | Umfang von „prüfe und poste“ | nur Kommentare. Freigabe oder Änderungsanforderung auf GitHub nur bei ausdrücklichem Auftrag | Vorgabe |
| 7.4 | Firmeneigener Review-Ablauf | Modul in `aios-blockbrain` | Der Kern behält nur den neutralen Satz. Annahme der Hauptsession zum Zeitpunkt: Kern ab Schritt 3, Modul in Schritt 5 |
| 7.5 | Persönliche Fassungen von `external-pr-review` | entfallen in Schritt 7 | Die Ablage bleibt bis dahin unverändert |
| 8 | PRD-Satz zum PR-Review | so eintragen | eingetragen |
| 9 | Datierte Belege | bleiben unverändert | Annahme bestätigt |
| 10 | „Privat“ in der Übersichtszeichnung | jetzt berichtigen | berichtigt |
| 11 | Sammelskript der Zeiterfassung | aus dem Archiv dazuholen | nach `aios-blockbrain` kopiert |
| 12 | Hooks, Statuszeilen und Startskript von `grafana` | in Schritt 5 | Annahme bestätigt |
| 13 | `paketumfang-und-umsetzung.md` | bleibt bis Schritt 3 | keine |

Bei Frage 7.2 hat Axel anders entschieden als von der Hauptsession empfohlen. Bei Frage 6 hat er eine dritte Option gewählt, die in Abschnitt 4 nicht stand.

### Folgearbeiten

- **Push.** Der Branch `umbau/verteilung` liegt in beiden Repos auf GitHub: `aios-privat` auf `c35a93a` mit 457 Dateien, `aios-blockbrain` auf `75e87e8` mit 145 Dateien. Beide Repos sind privat. GitHub führt den Branch als Standardbranch, weil es der erste ist. Die Ausführungsspur steht in `.aios/NOTIZEN.md` unter „Externe Schreibaktionen“.
- **Vorlagen.** Die zwei `.env.example` des Kerns sind leere Vorlagen mit einer Variablen für den Blockbrain-Schlüssel. Sie zählen jetzt zu den Dateien mit Stelle. Im Paket sind das zwölf statt zehn, sechs je Sprache.
- **PRD.** Der Satz zu `pr-review` in Abschnitt 14 ist durch den Vorschlag aus Frage 8 ersetzt. Ein neuer Absatz „Änderungen nach Schritt 2“ vermerkt die Änderung.
- **Zeichnung.** Der Generator nennt die Quelle jetzt ein öffentliches GitHub-Repository. Beide Zeichnungen und beide Bilder sind neu erzeugt und angesehen.
- **Vier Dateien nach `aios-blockbrain`.** Das Sammelskript `arbeitsspuren.py` und der Konzept-Renderer mit Stildatei und Test liegen unverändert unter `altbestand/agentic-os/`. `aios-blockbrain` enthält damit 145 Dateien aus den Quellen und 149 insgesamt. Der Prüflauf des Verteilskripts meldet 0 Abweichungen.
- **Lokale Commits nach dem Push.** `aios-privat` `22afc60` und `aios-blockbrain` `73a9522` und `c986b9a` sind nicht gepusht. Axels Freigabe galt dem ersten Push.

Die Einzelheiten stehen in der Auswahl in Abschnitt 7.

### Was sich an den Abschnitten 3, 5 und 6 ändert

- **Abweichungen.** Der Renderer aus `~/aios-extras` lief ein zweites Mal, wieder mit Ausgabe im Scratchpad. Die Liste der geänderten, ungetrackten und ignorierten Einträge von `git status` ist dort vorher und nachher gleich. Neue Dateien innerhalb schon ignorierter Ordner zeigt diese Liste nicht. Auch die Folgearbeiten hat die Hauptsession selbst umgesetzt.
- **Hash-Basis.** Vergleich gegen die Hash-Basis am 10.12.2026 abends, nach den Folgearbeiten: 0 Abweichungen in Klasse `fest`, 245 in Klasse `beweglich`. Gegenüber dem Start von Schritt 2 ist eine dazugekommen: Die Änderungszeit von `~/.codex/config.toml` ist jetzt der 10.12.2026, 14:32:25. Größe und Rechte sind unverändert. Die Datei ist als beweglich geführt, weil der Client sie selbst schreibt, und wird als Zugangsdatei nie geöffnet. Zu dieser Uhrzeit lief in der Hauptsession kein Befehl, sie wartete zwischen etwa 14:10 und 16:05 auf Axel. Die Ursache ist nicht geprüft.
- **Risiken.** Zwei der drei Stände liegen jetzt auf GitHub. Nur `umbau/aios-coding` ist weiter nur lokal. Der Secret-Scan hat vor dem Push die bekannten Treffer gemeldet, einen in `aios-privat` und drei in `aios-blockbrain`. Die Hauptsession hat ohne neuen Eintrag in `.gitleaksignore` gepusht und den bekannten Treffer in `aios-privat` damit hingenommen. Sie stützt sich auf Axels Freigabe des Pushs, vor der sie den Treffer genannt hatte. Der öffentliche Telemetrieschlüssel liegt damit auch in diesem privaten Repo auf GitHub. Neu ist: Für den späteren Pull Request nach `main` muss `main` in den zwei Repos erst entstehen, und der Standardbranch auf GitHub ist bis dahin `umbau/verteilung`.
- **Erster Schritt der nächsten Session.** Die Punkte 2 und 3 aus Abschnitt 6 sind erledigt: Die Freigabezeile steht, und Axels Antworten stehen mit Datum in den Notizen. Es bleiben das Lesen der Unterlagen, die Startmeldung an Axel nach PRD und der Vergleich gegen die Hash-Basis.
- **Modelle.** Axels Erlaubnis, Opus oder Fable als Subagenten zu verwenden, galt nur für den 10.12.2026. Ab der nächsten Session gilt wieder die Modelltabelle des PRD.

### Prüfung des Nachtrags

Ein an der Umsetzung unbeteiligter Prüfagent hat den Nachtrag, die Änderungen im Kern nach `717ba98`, die vier Dateien in `aios-blockbrain`, den Push und den Entwurf der Antwort an Axel geprüft. Er hat keinen blockierenden und keinen wichtigen Befund gemeldet, aber sieben geringe. Sechs Korrekturen sind eingearbeitet, einen Befund hat die Hauptsession auf Vorschlag des Prüfagenten bewusst belassen. Ein neu gestarteter Prüfagent hat das nachgeprüft und ohne blockierenden oder wichtigen Befund bestätigt. Seine zwei geringen Hinweise sind eingearbeitet und nicht erneut geprüft. Befunde und Korrekturen stehen in `.aios/NOTIZEN.md` unter „Schritt 2“. Nicht unabhängig geprüft ist, ob der Test zum Sammelskript und der Test zum Renderer an ihrem neuen Ort laufen. Axels Antworten konnte der Prüfagent nur gegen die Abschrift der Hauptsession prüfen.
