# Übergabe Schritt 1: Bestand vergleichen

Stand 07.12.2026, Branch `umbau/aios-coding`. Schritt 1 aus `docs/PRD.md`, Abschnitt 12, ist inhaltlich abgeschlossen und wartet auf Axels Durchsicht. Nichts ist gepusht. Schritt 2 beginnt erst mit Axels Freigabezeile in `.aios/PLAN.md`.

**Prüfhinweis.** Vier unbeteiligte Prüfagenten haben nacheinander geprüft, jeder neu gestartet und mit Modell Opus und hohem Denkaufwand beauftragt. Der erste hat die erste Fassung des Inventars geprüft, der zweite die überarbeitete Fassung des Inventars und diese Übergabe vollständig. Der dritte hat die danach geänderten Stellen und die beiden Skripte nachgeprüft, der vierte die zuletzt geänderten Stellen.

## 1. Was erledigt ist

| Aufgabe | Ergebnis | Beleg |
| --- | --- | --- |
| Branch-Prüfung | Arbeitsbaum war nicht sauber. Auf Axels Entscheidung zuerst Commit auf `main`, dann Branch | Commit `05efdea`, `.aios/NOTIZEN.md` |
| Branch, PRD, Plan und Notizen | `umbau/aios-coding` angelegt, PRD committet, Umbau-Plan und Notizen angelegt | Commits `94517c2`, `b529f91` |
| `docs/` aufräumen (Zusatzauftrag) | 6 erledigte Dokumente gelöscht, 17 Beschreibungen nach `docs/bestand/` gebündelt | Commit `1f1a898` |
| Bestandsabgleich | Inventar nach Herkunft gegliedert, als Delta zur Inventur vom 22.10.2026 | `inventur.md` |
| Status je Datei | 758 Zeilen mit Herkunft, Status und Beleg | `dateiliste.tsv`, erzeugt mit `dateiliste.py` |
| Hash-Basis | 883 Zeilen, Vergleichslauf ohne Abweichung | `hash-basis.tsv`, erzeugt mit `hash_basis.py` |
| Bewertung der 13 Forge-Dateien | durch Opus-Subagenten, Form der Änderung per Diff nachgeprüft | `inventur.md`, Abschnitt 6 |
| Drei Suchaufträge | alle drei beantwortet, einer braucht Axels Bestätigung | `inventur.md`, Abschnitt 11 |
| Unabhängige Prüfung | vier Durchgänge mit je einem frischen Opus-Prüfagenten | Prüfhinweis oben |

Alle Dateien dieses Schritts liegen unter `pruefungen/umbau-aios-coding/`.

## 2. Ergebnisse mit Belegen

1. Die neue AIOS-Installation 0.2.0-dev ist unverändert. Alle 118 Einträge des Eigentumsstands sind vorhanden und hashgleich, alle 73 Manifest-Dateien der Runtime sind bytegleich mit einem Probebau. Beleg: Inventar Abschnitt 5.
2. Spartan Forge ist vollständig installiert und wird geladen: 14 Agenten, 9 Befehle, 14 TOML-Fassungen. Beleg: Inventar Abschnitt 6.
3. Der Forge-Daemon läuft samstags um 08:00 und schreibt in 13 registrierte Projekt-Repos. Beleg: `sync.ts` Zeile 934 bis 941, Zeitstempel der 13 Dateien `foundry-memory.md`, Inventar Abschnitt 6.
4. Die 13 lokal geänderten Forge-Dateien unterscheiden sich nur in Modell-ID und `effort`. Urheber ist die Modellwahl des alten AIOS vom 23.09.2026. Beleg: Manifest der Modellwahl-Sicherung, Inventar Abschnitt 4 und 6.
5. Der Agent mit zwei Schreibweisen ist `architect-review` gegen `architect-reviewer`. Beleg: Inventar Abschnitt 6.
6. `~/aios-extras` hat kein Remote, 9 Commits nur auf einem lokalen Branch, 6 geänderte Dateien, 2 ungetrackte Ordner. Vorläufige Zuordnung: 110 Dateien Klasse C, 434 Klasse B, 19 offen. Beleg: Inventar Abschnitt 7.
7. Das alte Repo `theblockbrain/agentic-os` liegt nur noch im Backup, mit 7 ungepushten Commits und 9 offenen Einträgen. Beleg: Inventar Abschnitt 4.
8. `~/AGENTS.md` ist eine fehlerhafte Regelkopie und wird von Claude Code geladen. Beleg: Inventar Abschnitt 5.
9. `cleanupPeriodDays` steht auf 365. `~/.codex/sessions` enthält 977 Dateien älter als 30 Tage, 1285 von 1405 Dateien sind komprimiert. Beleg: Inventar Abschnitt 10.
10. Keine Keys in den geprüften Repos und Historien. Eine kontoähnliche claude.ai-Kennung steht in `inventar/uebersicht.md` und liegt auf `origin/main`. Beleg: Inventar Abschnitt 13.

## 3. Abweichungen

### Vom PRD

- **Branch-Prüfung und Commit auf `main`.** Der Arbeitsbaum war beim Start nicht sauber, das war ein Stoppfall. Axel hat am 07.12.2026 entschieden, die zwei uncommitteten Verlaufseinträge zuerst auf `main` zu committen (`05efdea`). Das weicht von der Regel in PRD Abschnitt 14 ab, nach der Änderungen nur per Pull Request nach `main` gelangen. Der lokale `main` steht seitdem einen Commit vor `origin/main`.
- **`docs/` aufräumen.** Dieser Auftrag kam zusätzlich zu Schritt 1. `docs/profiltransfer.md` blieb an seinem Ort, weil zwei ausgelieferte Referenzen den Pfad nennen und Paketquellen in Schritt 1 nicht geändert werden.
- **Mehr Sammler als im Startprompt genannt.** Die Datensammlung lief mit 6 statt 4 Sonnet-Subagenten. Die Zahl 4 stammt aus dem Startprompt, nicht aus dem PRD.

### Von den harten Grenzen

- **Schreibvorgang in der produktiven Ablage.** Beim Testen der Schreibsperre von `hash_basis.py` hat die Hauptsession am 07.12.2026 um 15:18 die Datei `~/.claude/x.tsv` angelegt (133589 B, eine Kopie der Hash-Basis ohne Zugangsdaten). Die Datei liegt noch dort, weil Löschen Axels Freigabe braucht. Die Sperre im Skript ist behoben und ohne Schreibversuch getestet.
- **Konfigurationsdateien zum Hashen ganz gelesen.** Bis zur ersten Prüfung hat `hash_basis.py` auch `~/.codex/config.toml` und seine zwei Kopien mit SHA256 erfasst und dafür ganz gelesen. Gespeichert wurde nur der Hash. Seither gehen sie nur mit Metadaten ein. Ein Probelauf hatte die 152 Dateinamen unter `zustand/aktionen` in eine Datei im Scratchpad geschrieben. Sie ist gelöscht.
- **Schlüsselnamen mit Werkzeugen gelesen.** Hauptsession und Sammler haben Schlüsselnamen aus `~/.claude.json`, `settings.json` und `config.toml` mit `jq` und kurzen Skripten gelesen. Diese lesen die Datei technisch ganz ein. Ausgegeben wurden nur Namen und Zählungen.
- **Zugriff auf die Secrets-Datei.** Der erste Prüfagent hat `grep -rl` mit einer Kennung auf `~/.config/aios` ausgeführt. `grep` hat dabei `secrets.env` durchsucht. Kein Treffer, keine Ausgabe, kein Wert gesehen.
- **Konfigurationsdateien ganz eingelesen.** Der erste Prüfagent hat `config.toml`, seine Kopien, `~/.claude.json` und Sicherungen ganz eingelesen und nur Schlüsselnamen ausgegeben. Erlaubt war nur gezieltes Lesen einzelner Schlüssel. Er hat außerdem `kunden.json` und die Dateinamen unter `zustand/aktionen` im Speicher verarbeitet, ohne sie auszugeben.
- **Git-Befehle außerhalb der Liste.** Im Forge-Checkout liefen `git remote -v` und `git status -sb` ohne Schutz vor Lock-Dateien. Beide lesen nur. Später liefen alle Git-Befehle in fremden Repos mit `GIT_OPTIONAL_LOCKS=0`.
- **Temporäre Datei eines Subagenten.** Ein Sammler hat in einem temporären Ordner eine Datei `placeholder` mit 1 Byte angelegt und wieder gelöscht. Die produktive Ablage war nicht betroffen.
- **Befehl nach Zeitlimit.** Ein Befehl eines Sammlers lief nach Ablauf des Zeitlimits weiter. Er war rein lesend.
- **Ignorierte Dateien gelesen.** Für Zahlen zum Daemon und zur Modellwahl hat die Hauptsession `.repos.conf` im Forge-Checkout und das Manifest der Modellwahl-Sicherung gelesen. Ausgegeben wurden nur Zahlen und Pfade ohne Kundennamen.
- **Zweiter Prüfagent.** Er hat nach eigener Meldung das Startskript von `grafana` unter `~/.local/bin` mit `grep -c` gezählt, lesende Git-Befehle außerhalb der Liste benutzt (`remote -v`, `branch -vv`, `rev-list`, `rev-parse`, `check-ignore`), Zeilen in zwei Protokollen gezählt, `.repos.conf` gelesen und `config.toml` mit `awk` auf Abschnittsköpfe und zwei Schalter gelesen. Beim Auflisten der synchronisierten Plugins hat er die kontoähnliche Kennung gesehen. Ausgegeben hat er nur Zahlen, Köpfe und anonyme Angaben.
- **Eigenes Sitzungsprotokoll.** Die Hauptsession hat einmal versucht, im Protokoll der laufenden Sitzung nach einem früheren Aufruf zu suchen. Der Befehl brach mit einem Musterfehler ab und gab nichts aus.

## 4. Offene Fragen an Axel

Die vollständige Liste mit 19 Punkten und je einer Empfehlung steht in `inventur.md`, Abschnitt 14. Vor Schritt 2 sind diese Punkte nötig:

1. **Welches Repo ist das private Erweiterungsrepo?** Empfehlung: `~/aios-extras`.
2. **Sicherung von `~/aios-extras`.** Das Repo hat kein Remote und uncommittete Arbeit. Empfehlung: Axel sichert den Stand selbst, bevor Schritt 2 beginnt.
3. **Offene Zuordnungen B oder C.** `lernvideo`, `youtube-wissen`, `tools/arbeitszeit-morgenlauf`, `blockbrain-slides`, Plan, Notizen und README. Empfehlungen in Abschnitt 7 des Inventars.
4. **Zwei Verlaufseinträge.** Sind die Einträge vom 23.10.2026 die gemeinten? Empfehlung: ja.
5. **Kennung in `inventar/uebersicht.md`.** Empfehlung: in Schritt 2 per normalem Commit maskieren, Historie unverändert lassen.
6. **Verirrte Datei `~/.claude/x.tsv`.** Empfehlung: löschen, durch Axel selbst oder nach seiner Freigabe.
7. **Forge-Daemon.** Empfehlung: Axel entlädt den Job vor Schritt 4 selbst. Das wäre eine Änderung am PRD, das den Stopp erst in Schritt 7 vorsieht.
8. **Lokale Codex-Fassungen.** Empfehlung: verwerfen, nur die Feldabbildung als Notiz für Schritt 3 behalten.

## 5. Risiken

- **Daemon schreibt weiter.** Bis zum Entladen überschreibt der Forge-Daemon jeden Samstag `.claude/agents/` und `foundry-memory.md` in 13 Projekt-Repos. Der nächste Lauf ist am 12.12.2026 um 08:00.
- **Einzige Kopie.** `~/aios-extras` existiert nur auf diesem Mac. Ein Verlust träfe 9 Commits, 6 geänderte Dateien und 2 ungetrackte Ordner.
- **Forge-Reste sind aktiv.** Die Spezialagenten werben in ihrer Beschreibung mit proaktiver Nutzung. Jede Sitzung kann sie ungefragt aufrufen. In dieser Sitzung wurden sie nicht verwendet.
- **Regelkopie.** `~/AGENTS.md` wird als Projektregel geladen und enthält fehlerhafte Ersetzungen.
- **Kennung auf `origin/main`.** Die claude.ai-Kennung ist bereits gepusht. Maskieren entfernt sie nicht aus der Historie.
- **Grenzen der Hash-Basis.** Für 14 Dateien gibt es nur Metadaten. Ignorierte Ordner in `~/aios-extras` und im Forge-Checkout, die 13 Projekt-Repos und die MCP-Einträge beider Clients sind nicht abgesichert. Neue Dateien fallen nur auf der obersten Ebene der Client-Ordner auf.
- **Checkpoint-Refs.** Die Arbeitsumgebung legt unter `refs/t3/` Schnappschüsse des Arbeitsbaums an, auch von unversionierten Dateien. Ein normaler Push überträgt sie nicht. Ein Push mit `--mirror` oder ausdrücklicher Angabe dieser Refs täte es.
- **Vergleichsquellen sind temporär.** Der Forge-Klon, der Probebau und die sieben Rohbefunde der Sammler liegen im Scratchpad der Sitzung und können verschwinden. Die Rohbefunde sind nicht im Repo, weil sie Kundennamen enthalten können. Für eine neue Dateiliste müssen der Klon von df6e151 und ein Probebau mit `scripts/build_package.py` neu in ein temporäres Verzeichnis gelegt werden.
- **Lokaler `main`.** Er steht einen Commit vor `origin/main`. Ein späterer Pull Request von `umbau/aios-coding` enthält diesen Commit mit.

## 6. Erster Schritt der nächsten Session

1. `.aios/PLAN.md`, `.aios/NOTIZEN.md` und diese Übergabe lesen.
2. Prüfen, ob Axel eine Freigabezeile für Schritt 2 eingetragen hat. Ohne sie beginnt nichts.
3. Axels Antworten auf die offenen Fragen mit Datum in `.aios/NOTIZEN.md` festhalten.
4. Die produktive Ablage gegen die Hash-Basis prüfen: `python3 -B pruefungen/umbau-aios-coding/hash_basis.py --vergleich pruefungen/umbau-aios-coding/hash-basis.tsv`. Abweichungen in Klasse `fest` zuerst klären. Hat Axel `~/.claude/x.tsv` gelöscht, meldet der Vergleich diesen Eintrag als entfallen. Das ist erwartet.
5. Erst danach mit Schritt 2 (Allgemeinen Bestand auswählen) nach PRD Abschnitt 12 beginnen.

## 7. Nachtrag vom 07.12.2026: Antworten von Axel

Axel hat die Fragen aus Abschnitt 4 teilweise beantwortet. Die Abschnitte 1 bis 6 bleiben unverändert und zeigen den Stand vor seinen Antworten. Die Entscheidungen stehen mit Datum in `.aios/NOTIZEN.md`.

| Frage aus Abschnitt 4 | Stand |
| --- | --- |
| 1 Erweiterungsrepo | entschieden: `~/aios-extras` |
| 2 Sicherung von `~/aios-extras` | Axel erlaubt ein neues privates GitHub-Repo. Vorbereitet, nicht ausgeführt. Der Scan fand keinen Key, aber Kundenbezüge. Der Push wartet auf Axels Entscheidung |
| 3 Zuordnungen B oder C | offen. Axel hat eine nummerierte Liste erhalten und entscheidet daran |
| 4 Zwei Verlaufseinträge | offen. Axel hat nachgefragt, welche Einträge gemeint sind, und eine Erklärung erhalten |
| 5 Kennung in `inventar/uebersicht.md` | offen. Neu ist, dass das Kern-Repo auf GitHub öffentlich ist und die Kennung damit öffentlich einsehbar |
| 6 `~/.claude/x.tsv` | offen |
| 7 Forge-Daemon | entschieden: Entladen und Deaktivieren vor Schritt 4. Das PRD ist geändert, siehe Abschnitt 14, „Änderungen nach Schritt 1“ |
| 8 Lokale Codex-Fassungen | entschieden: verwerfen. Nur die Feldabbildung bleibt als Notiz für Schritt 3 |

Neue Befunde seit der Übergabe:

- **Kern-Repo ist öffentlich.** Die Notizen vom 21.10.2026 nennen `alexandergreif/aios-neuaufbau` privat. GitHub meldet am 07.12.2026 die Sichtbarkeit `PUBLIC`. Ein Push von `umbau/aios-coding` würde Inventar, Dateiliste und Hash-Basis veröffentlichen. Bis zu Axels Entscheidung wird nicht gepusht.
- **Kundenbezüge in `~/aios-extras`.** Eine Evaluationsdatei des Knowledge-MCP nennt Kunden und eine Ansprechperson. In Tests und Entwurfsdokumenten des Steuerwegs stehen echt wirkende Kennungen. Einzelheiten ohne Namen stehen in `.aios/NOTIZEN.md`.
- **Scan ohne Key.** gitleaks 8.30.1 meldet über die 12 Commits und die 20 uncommitteten Dateien einen Treffer, der ein künstlicher Testwert ist.
- **Sicherung ist vorbereitet.** Ein temporärer Klon mit beiden Branches und einem zusätzlichen Branch für den uncommitteten Stand liegt im Scratchpad. Die 20 uncommitteten Dateien sind dort vorgemerkt, der Commit fehlt noch. Der Klon kann verschwinden und lässt sich neu erzeugen. `~/aios-extras` selbst ist unverändert.

Zusätzlich für spätere Sessions: Schritt 4 beginnt erst, wenn belegt ist, dass der Forge-Daemon entladen und deaktiviert ist. Die von Git ignorierten Datenordner in `~/aios-extras` sind nicht Teil der vorbereiteten Sicherung.

## 8. Nachtrag vom 10.12.2026: weitere Antworten von Axel

Abschnitt 7 zeigt den Stand vom 07.12.2026. Dieser Abschnitt ergänzt ihn. Die Entscheidungen stehen mit Datum in `.aios/NOTIZEN.md`.

| Frage aus Abschnitt 4 | Stand am 10.12.2026 |
| --- | --- |
| 2 Sicherung von `~/aios-extras` | erledigt. Axel hat Option A gewählt. Der Stand liegt im privaten Repo `alexandergreif/aios-extras` mit den Branches `main`, `persoenlich/steuerweg` und `sicherung/arbeitsstand-20261207`. Auf GitHub nachgelesen |
| 3 Zuordnungen B oder C | entschieden bis auf zwei Reste: die Variante bei `lernvideo` und die Einzelliste für `scripts/`, `tests/` und `aios/` des alten Repos |
| 4 Zwei Verlaufseinträge | bestätigt. Offen ist nur, ob Commit `05efdea` gepusht wird |
| 5 Kennung in `inventar/uebersicht.md` | offen, Axel hat um eine Erklärung gebeten |
| 6 `~/.claude/x.tsv` | offen, Axel hat um eine Erklärung gebeten |

Zum Befund „Kern-Repo ist öffentlich“ aus Abschnitt 7: Das ist Absicht und bleibt vorerst so. Vor dem ersten Push von `umbau/aios-coding` entscheidet Axel ausdrücklich, ob Inventar, Dateiliste und Hash-Basis öffentlich werden dürfen.

Die Voraussetzung „uncommittete Änderungen im Erweiterungsrepo sind gesichert“ für Schritt 2 ist damit erfüllt. Die Repos `aios-privat` und `aios-blockbrain` gibt es noch nicht.

## 9. Nachtrag vom 10.12.2026, später am Tag

Dieser Abschnitt ergänzt Abschnitt 8. Die Entscheidungen stehen mit Datum in `.aios/NOTIZEN.md`.

| Frage aus Abschnitt 4 | Stand |
| --- | --- |
| 3 Zuordnungen B oder C | Die Einzelliste für `scripts/`, `tests/` und `aios/` des alten Repos liegt vor: `altes-repo-einzelliste.md`, 72 Dateien mit Vorschlag je Datei. Axels Entscheidung dazu und die Variante bei `lernvideo` stehen aus |
| 5 Kennung in `inventar/uebersicht.md` | entschieden: Sie bleibt stehen |
| 6 `~/.claude/x.tsv` | erledigt. Axel hat das Löschen freigegeben, die Hauptsession hat die Datei am 10.12.2026 gelöscht |

Der Vergleich gegen die Hash-Basis meldet nach dem Löschen in Klasse `fest` 0 Abweichungen und in Klasse `beweglich` 244. Der entfallene Eintrag `~/.claude/x.tsv` gehört dazu. Die Hash-Basis selbst ist unverändert.

Neuer Befund aus der Sichtung des alten Repos: Drei Dateien enthalten eine Organisations-Domain im Klartext, darunter `scripts/update-blockbrain-pilot.mjs` Zeile 13. Es ist kein Key. Die Dateien liegen bereits auf dem Remote-Stand des alten Repos. Dieselbe Domain steht auch im Erweiterungsrepo, auf `main` in einer Datei und auf `persoenlich/steuerweg` in fünf Dateien, dazu zwei Organisationskennungen im Skill `agentic-workflow-bauen`. Das liegt seit dem 10.12.2026 im privaten Sicherungsrepo. Der Scan vom 07.12.2026 hatte es nicht erfasst. Im Kern-Repo kommt der Wert nicht vor. Einzelheiten stehen in `.aios/NOTIZEN.md` und in Abschnitt 2 der Einzelliste.

Weiter offen sind der Push von Commit `05efdea`, die Sicherung des alten `agentic-os`, das Anlegen von `aios-privat` und `aios-blockbrain` und die Frage, ob Domain und Kennungen im privaten Sicherungsrepo bleiben. Aus Abschnitt 14 des Inventars sind die Punkte 3, 6, 8, 9, 11, 12, 16 und 19 nicht entschieden, Punkt 5 nur noch bei `lernvideo`.

## 10. Nachtrag vom 10.12.2026, mittags: Abnahme von Schritt 1

Axel hat Schritt 1 am 10.12.2026 im Gespräch abgenommen und die offenen Punkte aus Abschnitt 9 entschieden. Die Entscheidungen stehen mit Datum in `.aios/NOTIZEN.md`.

| Punkt | Stand |
| --- | --- |
| `aios-privat` und `aios-blockbrain` | mit Axels Freigabe angelegt, beide privat und leer |
| Variante bei `lernvideo` | Der Blockbrain-Stil geht nach C. Lesart der Hauptsession: Der Skill selbst bleibt B |
| Einzelliste zum alten Repo | bestätigt. 11 Dateien nach C, 2 Kandidaten für den Kern, 56 bleiben im Backup. Der Pilot wird nicht weiter gepflegt |
| Abgleich mit dem Profil | erlaubt und erledigt, siehe `profil-abgleich.md`. Am Profil ist nichts geändert |
| Humanizer | Herkunft und Lizenz sind laut Axel geklärt, die Übernahme in den Kern ist freigegeben |
| Push von Commit `05efdea` | ausgeführt als direkter Push auf `main`, auf Axels ausdrückliche Ausnahme |
| Sicherung des alten `agentic-os` | ausgeführt nach Option B, privates Repo `alexandergreif/agentic-os-archiv` |
| Domain und Kennungen im privaten Sicherungsrepo | bleiben |
| Forge-Daemon | Zeitpunkt und Ausführender werden später entschieden. Die Voraussetzung vor Schritt 4 bleibt |

Die zwei Voraussetzungen für Schritt 2 aus dem PRD sind erfüllt. Es fehlt Axels Freigabezeile in `.aios/PLAN.md`. Axel will Schritt 2 in derselben Hauptsession nach einer Kontextverdichtung fortsetzen. Das weicht von der PRD-Regel zur neuen Hauptsession je Schritt ab und ist seine ausdrückliche Wahl. Abschnitt 6 gilt sinngemäß weiter: zuerst die Dateien lesen, die Freigabezeile prüfen und die produktive Ablage gegen die Hash-Basis vergleichen.

Noch nicht entschieden und nicht dringend:

- Aus Abschnitt 14 des Inventars die Punkte 6, 8, 9, 11, 12, 16 und 19. Punkt 3 ist mit dem Archiv-Repo entschieden und erledigt.
- Die PRD-Zeile zu den lokalen Codex-Fassungen ist noch nicht auf die Entscheidung „verworfen“ nachgezogen.
- Die PRD-Änderung für den gemeinsamen PR-Review-Skill folgt nach dem Abgleich.
- Vor dem ersten Push von `umbau/aios-coding` entscheidet Axel, ob die Prüfunterlagen öffentlich werden dürfen.
- Ob `~/aios-extras` das neue Repo als `origin` bekommt.
- Ob die Aktion für Antwort-Entwürfe im Steuerweg nachgebaut wird.
- Die Rechenregeln des Freitagslaufs, vor der Abnahme in Schritt 5.
- Ob `aios-blockbrain` in die Blockbrain-Organisation umzieht.
- Was aus dem Abgleich mit dem Profil nachgetragen wird.
- Was aus dem Steuerweg wird, wenn der Pilot gelöscht ist.

