# Schritt 4 auf dem Arbeits-Mac prüfen

Die [Testliste](tests.tsv) führt jede gelaufene Testmethode einmal. Die neuen Tests tragen die Kennungen aus [Plan](../../PLAN.md#abnahme-von-schritt-4) und [Contract](../../contracts/schritt-4.md) direkt im Methodennamen. Der [Auswerter](../../../module/aios-coding/scripts/evidence.py) hat sie aus den Namen beider vollständigen Durchläufe zugeordnet. Die früheren Tests sind als Bestand gekennzeichnet.

## Ergebnisse vom 12.12.2026

| Prüfung | Umfang und Ergebnis | Laufzeit |
| --- | --- | --- |
| Ausgangslauf auf `8a604f5` mit Axels Ergänzung | 292 Tests mit Python 3.13.16 bestanden | 354,141 s |
| Vollständiger Lauf, Python 3.13.16 | 410 bestanden, keine ausgelassen | 732,989 s |
| Vollständiger Lauf, Python 3.9.6 | Dieselben 410 bestanden, keine ausgelassen | 902,786 s |
| Abbrüche beim Ausführen, Python 3.13.16 | 115 bestanden. Installation 46, Update 23, Entfernung 46 | 302,683 s |
| Abbrüche bei der Rücknahme, Python 3.13.16 | 114 bestanden. Installation 45, Update 23, Entfernung 46 | 299,743 s |

Der vorherige Bestand von 292 Testmethoden ist enthalten. Ein Test zur Agentenzuordnung hat jetzt einen anderen Namen und verlangt die Ablehnung einer unbekannten Modellklasse. Die erlaubte Klasse `inherit` ist inzwischen definiert. Die Paketliste enthält den Generator des Skill-Builders. 118 Tests sind hinzugekommen. Die Abbruchmatrizen prüfen das kleine synthetische Paket aus Schritt 3 nach den Änderungen am Installer. Sie zählen getrennt von den Tests des echten Zusatzmoduls. Der Abbruch mit Status 73, die Fortsetzung in der richtigen Richtung, die Rücknahme und der Vergleich von Dateien und Register gelangen an allen 229 Stellen.

Der [Prüfstand](pruefstand.tsv) enthält je Datei SHA-256, Rechte und relativen Pfad von `install.sh`, `module/`, `scripts/`, `tests/` und den [Clientproben](../../../pruefungen/umbau-aios-coding/schritt-4/), ohne Cache-Dateien. Die Liste mit 256 Dateien hat den SHA-256-Wert `23aea44c9499be9099ca5f9c5a306963f9baece4c307e0071e8c04a27c3816f1`. Die Liste vor und nach den beiden vollständigen Läufen war bytegleich. Die [Wechselprobe](../../../pruefungen/umbau-aios-coding/schritt-4/wechsel.py), die Clientproben und die Abbruchmatrizen liefen gesondert am selben Quellstand. Die Momentaufnahme enthält weder die Ergebnisdateien noch den veränderlichen Gesprächsverlauf. Die Tests von Schritt 4 liefen auf macOS. Der Linux-Nachweis aus Schritt 3 betrifft nur den damaligen Stand.

### Kennungen in den Testnamen

Eine frühe Auswertung hatte die Zuordnung für diese Projektprüfung aus der älteren Schreibweise `REQ_14` und teilweise der Testdatei abgeleitet. Der neue Auswerter erkennt in Python nach [Abschnitt 4](../../../docs/coding-ablage.md#4-kennung-im-testnamen) die Schreibweise `req_14`. Bei einer Gegenprüfung des Zwischenstands mit 116 neuen Methoden erkannte er deshalb keine der acht Kennungen. Die Namen aller 116 Methoden wurden korrigiert, ohne die Testkörper zu ändern. Zwei Gegenproben zu Testpfaden kamen als reguläre Tests hinzu.

Bei beiden endgültigen Läufen stimmten die 118 ausgeführten neuen Methodennamen mit den Testdefinitionen überein. Für jede Methode liefert `evidence.ids([name])` genau die in Spalte eins genannte Kennung. Im Ergebnis entfallen auf REQ-10 bis REQ-17 in dieser Reihenfolge 1, 4, 11, 9, 38, 18, 21 und 16 Tests. Eine Methode kann mehrere Prüfschritte enthalten.

Zum Abgleich der gespeicherten Testliste in der isolierten Testkopie aus der Projektwurzel starten. Für den Nachweis der tatsächlichen Ausführung zusätzlich die Methodennamen mit den beiden vollständigen Testläufen vergleichen.

```sh
python3 -IBS - <<'PY'
from collections import Counter
import csv
from pathlib import Path
import sys
sys.path.insert(0, str(Path("module/aios-coding/scripts").resolve()))
from evidence import ids

counts = Counter()
with Path(".aios/belege/schritt-4/tests.tsv").open(encoding="utf-8") as file:
    rows = csv.reader(file, delimiter="\t")
    next(rows)
    for req, case, newer, older in rows:
        assert newer == older == "ok"
        if req != "Bestand":
            assert ids([case.rsplit(".", 1)[-1]]) == {req}, case
            counts[req] += 1
assert set(counts) == {f"REQ-{n}" for n in range(10, 18)}
assert sum(counts.values()) == 118
print(dict(sorted(counts.items())))
PY
```

## Was die Tests nachweisen

| Anforderung | Nachweis |
| --- | --- |
| REQ-10 | [Modulbetrieb](../../../tests/test_coding_module.py) installiert den Kern, prüft die reine Vorschau, ergänzt AIOS Coding, ändert beide Agentenziele einzeln und vergleicht bei abgelehntem Update und Entfernen den Bestand. Erst nach geprüfter Wiederherstellung und ausdrücklicher Übernahme gelingt das Update beider Fassungen. Die Entfernung erhält Kern, Profil und Projekte. Die [Wechselprobe](wechsel.md) geht in beiden Sprachen vom abgenommenen Kern aus Schritt 3 aus. |
| REQ-11 | Derselbe Testbestand erzeugt Phasen-Skill und Prüferquelle bytegenau, prüft beide Sprachen, gemeinsame Texte, Modellfelder und freie Zielpfade. Die [Ladeprobe](clients.md) vergleicht die tatsächlichen Anforderungen beider Clients an den lokalen Testserver. |
| REQ-12 | [Plan](../../../tests/test_coding_plan.py) und [Gegenproben](../../../tests/test_coding_regressions.py) prüfen Start, Sprachen, mehrdeutige Markierung, Abhängigkeit, fehlende Befehle, Einrichtung und Contract. |
| REQ-13 | [Git](../../../tests/test_coding_git.py) und [Grenzfälle](../../../tests/test_coding_boundaries.py) prüfen Pfadbytes, Klassenwechsel, Index, Dateimodus, Normalisierung, unversionierte Dateien, Untermodul und Verarbeitung über mehrere Gruppen hinweg. |
| REQ-14 | [Auswertung](../../../tests/test_coding_runners.py), [Sperren](../../../tests/test_coding_gates.py) und [Gegenproben](../../../tests/test_coding_regressions.py) prüfen tatsächliche Testnamen, mehrere Teilbefehle, abweichenden Fehlertext, unvollständiges XML, Startfehler, Signale und geänderte Eingaben. Zusätzlich lief [pytest 8.4.1](../../../pruefungen/umbau-aios-coding/schritt-4/junit_probe.py) mit echtem JUnit-XML und englischem Plan von Rot über Schreiben bis Grün. |
| REQ-15 | Die Schreibprüfung liest den Arbeitsplan. Der Commit prüft den Index und die Übereinstimmung der relevanten Eingaben mit der Arbeitskopie. [Merge-Tests](../../../tests/test_coding_merge.py) arbeiten mit eigenen Git-Verläufen. Sie trennen die Linie der ersten Elternteile von der Linie zur Basis. |
| REQ-16 | [Übergabe](../../../tests/test_coding_handover.py), [Verlauf](../../../tests/test_coding_history.py) und [Wiederaufnahme](wiederaufnahme.md) prüfen die vier Ergebnisstände, Wiederverwendung, neue Prüfungen, fehlende Basis und nachträgliche Änderungen. |
| REQ-17 | [Hook-Eingaben](../../../tests/test_coding_hooks.py) und [Clientläufe](clients.md) prüfen getrennt die Reichweite der Werkzeuge. Die Aktivierung hat eigene Fälle für Konflikt, Rücknahme, Deaktivierung und Modulwechsel. Die fachliche Claude-Prüfung und die reguläre Codex-Freigabe bleiben offen. |

### Zeichengrenzen im installierten Paket

Je Sprache und Client enthielt das Testprofil die 20 Skills des aktuellen Kerns und die zwei Skills des Moduls. Eine erste Kontrollrechnung verwendete versehentlich den älteren Bestand von 19 Kern-Skills. Der Abgleich mit den beiden aktuellen Modulverträgen ergab 22 installierte Skills. In einem weiteren Paar von Testprofilen stimmten die Summen aus beiden Verzeichnissen überein.

| Größe in Zeichen | Deutsch | Englisch | Grenze |
| --- | ---: | ---: | ---: |
| Größte `SKILL.md` | 3.511 | 3.265 | 6.000 |
| Längste Beschreibung | 220 | 211 | 300 |
| Alle Beschreibungen | 3.572 | 3.508 | 5.000 |
| Erzeugte Regeldatei | 10.068 | 9.809 | 12.000 |
| Größte Zusatzdatei | 2.632 | 2.569 | 12.000 |

Nach dem [Testaufbau](../../../pruefungen/umbau-aios-coding/schritt-4/clients.py) je Sprache beide Skillordner im temporären Home auswerten. `len` zählt Zeichen nach UTF-8-Dekodierung. Für Beschreibungen zählt das Feld `description` nach dem [Lesen der Kopfzeile](../../../scripts/skill_frontmatter.py). Für Zusatzdateien den aufgelösten Ordner des jeweiligen Skills verwenden. Die Längen der erzeugten Regeln hängen von den bestätigten Pfaden ab. Die [Paketprüfung](../../../scripts/module_layout.py) erzwingt die Grenzwerte für Skills und Zusatzdateien. Die [Hook-Tests](../../../tests/test_coding_hooks.py) verlangen Stille im Erfolgsfall und höchstens 15 Zeilen bei Sperre. Ein zu langer Coding-Plan löst im [Übergabetest](../../../tests/test_coding_handover.py) nur eine Warnung aus.

### Sieben Vorgaben der zehnten Prüfung

Die [Detailregeln](../../../docs/coding-ablage.md#aus-der-zehnten-prüfung-durch-codex) wurden vor dem jeweiligen Bauteil ergänzt. Über die folgenden eindeutigen Namensteile lassen sich die Tests in der Testliste oder als Filter im Testprofil finden.

| Nr. | Erwartetes Verhalten | Testname enthält |
| --- | --- | --- |
| 1 | Offen, entfallen und fehlende Zeile setzen die Pflicht zur gesonderten Wiederöffnung nicht zurück. | `tenth_1_open_dropped_or_missing` |
| 2 | Eine nur im Arbeitsbaum entschiedene Frage sperrt den wartenden Schritt auch beim Commit ohne Code. | `tenth_2_waiting_in_index` |
| 3 | Bei reiner Einrichtung mit Contract prüfen Start und Abschluss die jeweils richtige Fassung. | `tenth_3_setup_start` |
| 4 | Auch eine vorgemerkte Wiederöffnung gilt vor dem Commit als unbestätigt. | `tenth_4_reopen_staged` |
| 5 | Ein laufender Seitenzweig öffnet den abgeschlossenen Schritt auf der Ziellinie nicht selbst wieder. | `tenth_5_6_incoming_active`, `tenth_5_7_reopen_on_target` |
| 6 | Der Vermerk zum Rot-Beleg kann vom Wiederöffnungsverlauf abweichen. | `tenth_6_status_route`, `tenth_5_6_incoming_active` |
| 7 | Die Konfiguration am Anker bleibt maßgeblich. Verankerte Belege bleiben auch bei Abschluss und Merge geschützt. Die Regeln unterscheiden Code, Commit ohne Code und Merge. | `tenth_7_anchor_uses_original`, `merge_may_not_swap`, `tenth_7_suite_command_change`, `tenth_5_7_reopen_on_target` |

### Nacharbeit im neuen Modul

Die erste Schreibprüfung ließ eine nachträglich gelöschte Testdatei durch. Mit Axels Entscheidung vom 12.12. prüfen `removed_red_test_before_first_write` und `removed_red_test_in_first_code_commit` denselben Fehler an beiden Eingängen. Die zweite Probe bleibt trotz grüner Suite nach Umbenennen der Testdatei gesperrt. Bei dynamisch zugeordneten Testmethoden zählen die Datei der Methode und die der Testklasse. Der Test `dynamic_test_needs_method_and_test_case_files` bildet diesen Fall nach. Geänderte Inhalte bleiben im Prüfbericht sichtbar.

Drei weitere zunächst fehlgeschlagene Gegenproben mit `req_14_complete_` decken den Fall gleicher Testnamen bei unvollständiger JUnit-Dateizuordnung, zwei Teilbefehle mit getrenntem temporären Home und das vorzeitige Ende einer unittest-Suite ab. Fehlt bei nur einem der gleichnamigen Fälle die Zuordnung, erfasst der Rot-Beleg alle Testdateien. Ein stiller Abbruch vor dem Ende der angekündigten Testzahl zählt als Fehler.

Die drei Tests mit `req_17_scope_` unterscheiden zwischen einer Suche nach dem Wort `commit`, einer reinen Textausgabe wie `echo git commit` und einem Git-Aufruf. Sie prüfen auch mehrere Arbeitsordner, Ausdrücke im Verzeichnisargument, Anführungszeichen, einen Zeilenumbruch und mehrere Befehle im selben Werkzeugereignis. Die [Ergebnisse vor und nach der Korrektur](bug-scan.md#zusätzliche-gegenproben-der-hauptsession) und die [Läufe beider Clients](clients.md) ergänzen die Testliste.

Weitere Gegenproben betreffen etwa widersprüchliche Zähler im Testbericht, eine bloße Klasse ohne Testfall, entfernte und wiederhergestellte Tabellen, einen unklaren Untermodulstand sowie ein unlesbares Werkzeugereignis mit und ohne Markierung. Die [Zuordnung der ursprünglichen offenen Punkte](../../../docs/coding-ablage.md#bearbeitungsstand-vom-12122026) beschreibt die Grenzen.

### Geprüfte Testdateien vor dem ersten Code-Commit

Zwei zunächst getrennte Gegenproben auf beiden Python-Versionen sind inzwischen Teil der [Regressionstests](../../../tests/test_coding_regressions.py). Sie lassen sich über `sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh req_15_recorded_path` nachstellen. Beide beginnen mit einem gültigen Rot-Beleg und erlaubter Schreibprüfung. Danach verändern sie im synthetischen Testprojekt jeweils eine Bedingung.

| Fall | Geänderte Bedingung |
| --- | --- |
| Symbolischer Link | Der Test wird verschoben. Am bisherigen Pfad liegt ein Link auf die verschobene Datei. Der Test ist weiter ausführbar. |
| Falsche Pfadklasse | Der künstlich veränderte Beleg nennt eine vorhandene Dokumentationsdatei samt korrekter Objektkennung. Der richtige Test bleibt liegen. |

Beide Fälle sperrten das Schreiben. Für die unabhängige Gegenprobe zum Commit bereitete der Testaufbau den Index mit einer grünen Suite vor. Der erste Code-Commit sperrte jeweils aus demselben Grund. Die geforderte reguläre Datei der Klasse Test fehlte am angegebenen Pfad.

## Vollständigkeit des Prüfstands nachstellen

In einer isolierten Testkopie im Wurzelordner ausführen. Die Dateirechte beziehen sich auf den geprüften Mac. Ein anderer umask-Wert kann die Rechte einer neuen Arbeitskopie ändern.

```sh
python3 -IBS - <<'PY'
from pathlib import Path
import hashlib, stat
manifest = Path('.aios/belege/schritt-4/pruefstand.tsv')
files = [Path('install.sh')]
for root in ('module', 'scripts', 'tests', 'pruefungen/umbau-aios-coding/schritt-4'):
    files.extend(p for p in Path(root).rglob('*') if p.is_file()
                 and p.name != '.DS_Store' and '__pycache__' not in p.parts)
assert not any(p.is_symlink() or p.stat().st_nlink != 1 for p in files)
data = ''.join(f'{hashlib.sha256(p.read_bytes()).hexdigest()}\t'
               f'{stat.S_IMODE(p.stat().st_mode):04o}\t{p.as_posix()}\n'
               for p in sorted(files)).encode()
if data != manifest.read_bytes():
    raise SystemExit('Prüfstand weicht ab')
print(len(files), hashlib.sha256(data).hexdigest())
PY
```

Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-4-uebergabe.md#nachstellen) enthält die Aufrufe für die Tests und die getrennten Clientproben.
