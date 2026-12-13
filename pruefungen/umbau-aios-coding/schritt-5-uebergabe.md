# Schritt 5. Persönliche und firmeninterne Module

**Am 13.12.2026 hat Axel Schritt 5 als Teilstand abgenommen.** Zuerst akzeptierte er die [gemeinsame Installation, Einzelentfernung und Rücknahme aller sieben Module](../../.aios/belege/schritt-5/runde-5/gemeinsam.txt) im isolierten Profil. Ihm genügte die Erläuterung der technischen Nachweise. Er führte die Probe nicht persönlich aus. Anschließend bestätigte er die Teilabnahme mit den folgenden Grenzen.

## Was die Teilabnahme umfasst

| Bereich | Entscheidung und Grenze |
| --- | --- |
| REQ-18, REQ-21 bis REQ-23 | Gemeinsamer Installer, eigenständiger Morgenlauf und getrennte Schalter für Töne und Statuszeile sind akzeptiert. Die gezeigte Tagesansicht veranschaulichte die Darstellung. Eine fertige Oberfläche und ein automatischer Betrieb sind nicht belegt. Die Lizenzfrage bleibt offen und die betroffene Auswahl gesperrt. |
| REQ-24 | Zeiterfassung mit Freitagslauf und beleggestützte Leistungstexte in der manuellen privaten Prüfung sind akzeptiert. Die erzeugte Wochendatei und die Zeitberechnung blieben unverändert. Der spätere Textnachtrag wurde nur statisch geprüft. Eine Übernahme ins Zielsystem erfordert einen gesonderten Auftrag. |
| REQ-25 und REQ-26 | Akzeptiert sind die Wissensanbindung mit lokalen Ersatzquellen und die gegenwärtige Gestaltung von HTML-Folien und Konzeptausgabe. Eine spätere Änderung des Erscheinungsbilds kommt nur bei Bedarf infrage. |
| REQ-19 und REQ-20 | **Ausgenommen** sind die offenen Videobefunde und das neutrale Lernvideo. Das Lernvideo bleibt Beta. Die zusätzliche Schutzprobe bleibt rot. Zwei weitere Risiken sind nur statisch belegt. Vor einer späteren Reparatur sind die Diagnosen und die zulässigen Ziele zu klären. |

Die privaten Wiedereinstiege liegen unter `.aios/belege/schritt-5/` im jeweiligen Repo. In B führt `video-offen.md` zu Befunden, Reproduktion und nächsten Prüfschritten. In C trennt `leistungstext.md` die manuelle Nachbearbeitung vom Rohbericht. Es gibt keine automatische Erweiterung der Quellen. Sollzeitfenster und frühere Zurückstellungen bleiben unverändert. Aus der Teilabnahme folgt keine produktive Freigabe und kein zusätzlicher Nachweis für native Clients oder echte Dienste.

## Prüfstand und spätere Nachträge

Die lokalen Commits `b330361` in A und `508c116` in C halten den ursprünglichen Stand mit seinen Prüfnachweisen fest. In B liegt die Arbeit zu Schritt 5 weiterhin ungestagt auf dem Ausgangsstand `c17ec1c`. Der spätere Textnachtrag in C und die Dokumentation der Teilabnahme in allen drei Repos sind lokale Ergänzungen. Die früheren Laufproben belegen keine Ausführung der geänderten Anweisungen. Es gab dafür keinen neuen Test-, Installations- oder Messlauf.

**Sicherungsauftrag nach der Teilabnahme am 13.12.2026.** Die Angaben zur lokalen Ablage und zur Prüfung ohne neuen Lauf beschreiben den Stand bei der Abnahme. Danach beauftragte Axel die Sicherung auf den bestehenden GitHub-Arbeitsbranches von A und C. Für den Sicherungscommit in C bestand die reguläre Suite mit allen 47 Methoden erneut, ohne gesonderte Ausführung der manuellen Textanweisung. In A entsprechen alle 246 erfassten Quell- und Testdateien dem geprüften Stand. Die Unterlagen aus Schritt 4, die schon vor Beginn von Schritt 5 lokal geändert oder neu waren, die persönlichen Freigabezeilen und der vorgefundene Startauftrag bleiben außerhalb des Nachtrags. Für B ist eine getrennte private Sicherung ohne Commit oder Branchänderung vorgesehen. Die offene Schutzprobe bleibt rot.

### Ausgangsstand je Client vor der Sicherung der Entscheidungskorrektur

| Client | Erste lokale Prüfung | GitHub-Stand nach der Sicherung von Schritt 5 | Auf dem Arbeits-Mac installiert | Im normalen Clientlauf beobachtet |
| --- | --- | --- | --- | --- |
| Codex | [Entscheidungskorrektur, 38 ausgewählte Tests](../../.aios/belege/REQ-12-entscheidungsstatus.md) | `2a168e01d283` ohne Korrektur | Bei der Bestandsaufnahme AIOS `0.2.0-dev` ohne Korrektur | Wirkung der Korrektur noch offen |
| Claude Code | [Entscheidungskorrektur, 38 ausgewählte Tests](../../.aios/belege/REQ-12-entscheidungsstatus.md) | `2a168e01d283` ohne Korrektur | Bei der Bestandsaufnahme AIOS `0.2.0-dev` ohne Korrektur | Wirkung der Korrektur noch offen |

Die 38 ausgewählten Tests prüften die gemeinsame Quelle. Durch die zusätzliche Gegenprobe zum falschen Rückgabewert stieg die Auswahl auf 39 Tests. Danach bestanden alle 420 regulären Tests auf Python 3.13.16 und 3.9.6. Die [früheren Clientproben](../../.aios/belege/schritt-4/clients.md) betreffen einen älteren Stand. Bei der späteren Abnahme je Client die tatsächlich verwendete Revision einschließlich lokaler Abweichungen, die Paketprüfsumme, das Installationsziel und den Beleg der beobachteten Aktion festhalten.

Für den [Einstieg in Schritt 6](schritt-6-startprompt.md) den [Testplan](../../tests/verhalten/README.md) und die [Prüfbelege zur Entscheidungskorrektur](../../.aios/belege/REQ-12-entscheidungsstatus.md) heranziehen. Die lokalen Tests belegen keine native Durchsetzung. Die Videobefunde bleiben offen.

**Hier endet der Auftrag.** Schritt 6 ist weder freigegeben noch begonnen. Erst nach Axels eigener gesonderter Freigabezeile liest eine neue Codex-Hauptsession gemäß [PRD §14](../../docs/PRD.md#modelle-und-sessions-während-des-umbaus) das PRD, den Plan, die Notizen und diese Übergabe. Sie gleicht die Angaben ab, meldet den erreichten Teilstand, den freigegebenen Umfang, offene Punkte und Grenzen und wartet auf Axels separate Startbestätigung. Bei fehlender Freigabe oder Widersprüchen stoppt sie.

## Historischer Prüfverlauf vor der Teilabnahme

Die folgenden Angaben beziehen sich auf die damaligen Arbeits- und Prüfstände. Der heutige Abnahmeumfang steht oben. Nach der Abnahme von Schritt 4 hatte Axel Schritt 5 persönlich freigegeben, den Start im Gespräch bestätigt und die [Auswahl in Abschnitt 14](../../docs/PRD.md#auswahl-für-schritt-5) entschieden.

Am 13.12.2026 um 09:09 Uhr Berliner Zeit entschied Axel nach dem Vergleich „Ursache offen dokumentieren und die beiden lokalen Commits abschließen“. Die Ursache der einzigen beweglichen Abweichung bleibt offen. Der Auftrag umfasste ausschließlich je einen lokalen Commit in A und C auf den bestehenden Arbeitsbranches. Es gab keinen Push und keine produktive Aktivierung.

Die [fünfte unabhängige Prüfung](../../.aios/belege/schritt-5/runde-5.md) umfasst 644 Pfade. Vor und nach Bug-Scan und Code-Review waren die Prüflisten bytegleich. Die Kennung ist `302ed931e59d214d6ecbf0a8a927ea8c2cfecad340d5bd54b2b0a9284fdafd62`. Beide Rollen fanden keinen zusätzlichen belegten Fehler. Ein tatsächlich fehlgeschlagener Schutzfall und zwei weitere statische Risiken in B bleiben ausdrücklich offen. Die Belege und Arbeitsdateien wurden nach dem Vergleich um das Prüfergebnis ergänzt.

## Ergebnis der Schlussmessung

Der [direkte Vorher-Nachher-Vergleich](../../.aios/belege/schritt-5/produktiv.md) vom 12. und 13.12.2026 ergab bei jeweils 896 Datenzeilen keine Abweichung der 319 festen Einträge, der 14 Zugangsmetadaten oder der sechs Git-Einträge. Bei einer beweglichen Datei im Verzeichnis der bekannten Plugin-Marktplätze änderten sich Inhaltshash und Änderungszeit. Die Ursache ist aus den Messungen nicht ableitbar. Die 250 vorbestehenden beweglichen Abweichungen zur Basis aus Schritt 1 sind gesondert ausgewiesen. Es gab keine unbekannten oder unlesbaren Einträge.

Vor der Messung stimmten die 644 geprüften Pfade bis auf die nachträgliche Ergebnisdokumentation mit dem Stand der fünften Prüfung überein. Der dokumentierte Zwischenstand mit 650 Pfaden hatte die Kennung `b987e2580236bdf030177b11da9e440855b3f4c8c0be85e0feeb57e202b688d0`. Alle 716 erfassten Quell- und Testdateien waren unverändert. Für die Schlussmessung wurden weder Tests noch Installationen wiederholt. Damit war der Vergleich abgeschlossen. Zum Messzeitpunkt stand die Abnahme noch aus.

## Umfang des damaligen Prüfstands

Die [Zielstruktur](../../docs/zielstruktur.md) sieht vier persönliche und drei firmeninterne Module vor. Eine weitere Auswahl bleibt wegen der ungeklärten Lizenz gesperrt. Die privaten Implementierungen, Testeingaben und Einzelergebnisse bleiben bei ihren Eigentümern. Die öffentlichen Änderungen betreffen den Modulvertrag, die Zuordnung zu den Clients, den Installer, das Register, die Prüfungen und die Dokumentation.

Die [Anleitung](../../docs/installer.md#benachrichtigungen-und-statuszeilen) beschreibt die getrennten Schalter und den lesenden Wissensvertrag. Ein installierter Skill ist über das jeweilige Clientziel erreichbar. Ein freigeschalteter Job, ein gewöhnlicher Hook oder eine Statuszeile hat einen Eintrag im Register. Die lokale Ausführung gegen ein künstliches Ziel prüft die Funktion des installierten Skripts. Sie belegt keine native Aktivierung. Die beiden Coding-Hooks behalten ihren bisherigen Schutz.

## Zuordnung der damaligen Eigenprüfung

Die regulären Prüfungen erfassen alle neun Kennungen. Eine zusätzliche Fehlerprobe in REQ-19 scheiterte am installierten Paket. Die Korrektur des unsicheren Kopierwegs ist zurückgestellt. Der betroffene Zusammenbau ist für den produktiven Einsatz nicht freigegeben. In A bestanden mit Python 3.13.16 und 3.9.6 jeweils dieselben 416 Methoden sowie gesondert 229 Abbruchproben unter 3.13.16. In B bestanden 44 und in C 47 Methoden mit Python 3.13.16. Die erneute Ausführung der 13 Wochenproben am installierten Skript ist in diesen Zahlen nur einmal erfasst.

Die [erste](../../.aios/belege/schritt-5/runde-1.md), [zweite](../../.aios/belege/schritt-5/runde-2.md) und [dritte unabhängige Prüfung](../../.aios/belege/schritt-5/runde-3.md) führten zu Korrekturen in B und C. Beide Klassen dokumentieren ihre Befunde und Gegenproben in `runde-1.md`, `runde-2.md` und `runde-3.md`. Die [erneute gemeinsame Installationsprobe](../../.aios/belege/schritt-5/runde-5/gemeinsam.txt) umfasst alle sieben Module. Die in der vorherigen Runde erneut erzeugten HTML-Dateien waren bytegleich zu den Sichtproben. Diese Ausgabewege blieben seither unverändert. Die neuen Schutzproben decken auch zwischenzeitlich entstandene Konflikte bei der Ausgabe ab.

Die [vierte unabhängige Prüfung](../../.aios/belege/schritt-5/runde-4.md) bestätigte den roten Schutzfall in REQ-19. Weitere statische Hinweise zu Kopierwegen und Metadatenzielen sind in B für die spätere Bearbeitung festgehalten. Für REQ-24 bestand die korrigierte Ausgabe am installierten Ziel nach sechs roten Teilfällen mit beiden Python-Versionen. Die ursprüngliche Beispielwoche blieb bytegleich. Die Belege stehen in beiden privaten Klassen in `runde-4.md`.

Für A stehen die Ergebnisse bei der [öffentlichen Testliste](../../.aios/belege/schritt-5/tests.md). Für B und C gelten die lokalen Dateien des jeweiligen Repos. Der Pfad `.aios/belege/schritt-5/` ist in jeder Klasse relativ zum eigenen Wurzelordner. Dort verzeichnet `tests.tsv` die Tests je Kennung und `pruefstand.tsv` den Quellstand. Die privaten Repos nennen ihre Testbefehle in `eigenpruefung.md`. Die Namen wertet die Funktion `ids` aus [AIOS Coding](../../module/aios-coding/scripts/evidence.py) aus. Ein grüner Test der Lizenzsperre bedeutet, dass der Installer die Auswahl abgewiesen hat.

| Kennung | Klasse | Gegenstand der Prüfung | Beleg |
| --- | --- | --- | --- |
| REQ-18 | A | Schriftbeigaben, Textfehler, Schalter und Rücknahme | [Contract](../../.aios/contracts/REQ-18-module.md), [Rotlauf](../../.aios/belege/schritt-5/rot.txt), [Grünlauf](../../.aios/belege/schritt-5/gruen.txt) |
| REQ-19 | B | Gemeinsames Medienpaket, Lizenztexte, installierte Erstanlage, Sperre automatischer Tonaktualisierungen, unveränderte Hintergrundmusik, lokale Voraussetzungen und offener Kopierfehler | `musik.md`, `medien.md`, `rot-medien.md`, `runde-1.md`, `runde-2.md`, `runde-3.md` |
| REQ-20 | B | Neutrale Komposition und Offline-Video mit synthetischem Ton, abgewiesener Firmenstil und Schutz des Ergebnisses | `medien.md`, `rot-medien.md`, `render.md` |
| REQ-21 | B | Ungeklärte Lizenz sperrt die Installation bei erhaltenem Nachbarn | `medien.md`, `rot-medien.md` |
| REQ-22 | B | Vortag aus ausdrücklich übergebenen Belegen, getrennter Jobschalter | `persoenlich.md`, `rot-personal.txt` |
| REQ-23 | B | Getrennte Freigaben, lokale Tonausgabe in eine Testdatei und Textanzeige | `persoenlich.md`, `rot-personal.txt` |
| REQ-24 | C | Installierter Wochenlauf gegen vorher festgelegtes Soll, Quellwechsel, Unterläufe und Wiederholung | `zeit.md`, `bestand.md`, `rot-zeit.txt`, `runde-1.md`, `runde-2.md`, `runde-3.md` |
| REQ-25 | C | Suche und Lesen über eine lokale Transportattrappe, Rückfall und Fehlerfall | `wissen.md`, `bestand.md`, `rot-transport.txt` |
| REQ-26 | C | Installierte Folienprüfung und Konzeptausgabe, Schutz fremder Dateien und ausdrückliche Auswahl eigener Farben | `design.md`, `bestand.md`, `rot-design.txt`, `sichtprobe.md`, `runde-2.md` |

Die Auswahl ist in [Abschnitt 6 der Zielstruktur](../../docs/zielstruktur.md#6-inhalt-der-module) festgehalten. Bei neu angelegten Modulen erreichten die ersten roten Proben teilweise nur die fehlende Moduldatei oder die abgewiesene Auswahl. Die privaten Belege unterscheiden diese frühen Fehler von den fachlichen Regressionen der späteren Modulfassungen. Eine ergänzende Offline-Probe führte die installierte Komposition mit synthetischem Ton bis zur fertigen Videodatei. Alle 900 Bilder und beide Spuren ließen sich prüfen. Der Browser meldete beim Schließen nach der Kodierung einen Fehler. Die Datei wurde unabhängig davon vollständig dekodiert. Die reguläre Render-CLI war lokal nicht verfügbar. Eine echte Stimme und ein Modellaufruf wurden nicht geprüft.

Im privaten Medienbestand bestanden zusätzlich sechs ausgewählte lokale Tests und 43 der 44 älteren Lernvideotests. Der ausgelassene Test erwartet den entfallenen Firmenabspann. Die Ablehnung eines ausdrücklich verlangten Firmenstils ist am installierten Ziel geprüft. Die übrigen Drittanbieter-Tests mit zusätzlichen Paketen, früheren Quellpfaden oder gesperrten Dienstwegen wurden nicht gestartet. Einzelheiten stehen im privaten Medienbeleg. Die Sichtprobe umfasste drei synthetische Folien und zwei Konzeptfassungen im isolierten Offline-Browser. Vollbild, PDF und native Clientaktivierung wurden dabei nicht geprüft.

## Gemeinsames Profil

Die [gemeinsame Installerprobe](../../.aios/belege/schritt-5/tests.md#gemeinsames-testprofil-für-req-19-bis-req-26) ergänzte Kern und AIOS Coding um alle sieben gewählten Module. Zwei Jobschalter, Benachrichtigung und Anzeige waren getrennt schaltbar. Absage, fehlende Laufzeit, Lizenzsperre, benötigte Abhängigkeit und eine lokal geänderte Schrift bewahrten den jeweiligen Bestand. Nach jeder einzelnen Entfernung stellte die Rücknahme die Moduldateien und das vorherige Register wieder her. Nachbarn, Profil, Projekt, fremde Dateien und Ausgangsquellen blieben erhalten.

## Nachstellen und Rückfallweg

1. Im öffentlichen Repo die [Testanleitung](../../.aios/belege/schritt-5/tests.md) verwenden. Sie nennt den Teststarter, beide Python-Läufe und die zwei Abbruchmatrizen. Die privaten Anleitungen setzen jeweils eine überprüfte lokale Kernquelle voraus.
2. In einem leeren Test-Home nur die dafür erstellte Profilkonfiguration verwenden. Ein Schreiber je Profil. Den Kern mit `install.py` installieren. Die lokalen Quellen über `update.py --source <Quelle> --module <Kennung>` ergänzen. Jeden Aufruf mit `--config` und `--home` auf das künstliche Ziel begrenzen. Erst die Vorschau lesen, dann denselben Aufruf mit `--apply` bestätigen. Benötigte Module zuerst auswählen.
3. Schalter einzeln über `activate.py --module <Kennung> --entry <Gruppe>/<Eintrag>` prüfen. Zum Abschalten `--disable` ergänzen. Die separaten Funktionsproben und ihre Fehlerfälle stehen in den jeweiligen privaten Repos. Kein Clientstart, keine echten Sitzungen, keine Dienste, Buchungen oder Tonwiedergabe.
4. Zum Entfernen `uninstall.py --module <Kennung>` verwenden. Eine benötigte Abhängigkeit bleibt geschützt. Unmittelbar nach einem abgeschlossenen Vorgang stellt `recover.py --rollback` die vorherigen verwalteten Dateien und den Registerstand wieder her. Auch hier gelten die Profiloptionen, Vorschau und Bestätigung. Bei Abbruch zuerst den Journalstand prüfen. Bei fremden Änderungen den Konflikt klären und keine Dateien überschreiben. Außerhalb der Runtime erzeugte Arbeitsergebnisse bleiben erhalten.

## Grenzen der damaligen Prüfungen

- Axel hat die automatische Musikverlängerung zurückgestellt. Die neue Musikprobe lief vor und nach der Änderung am installierten Paket. Ein davon unabhängiger übernommener Kopierweg kann eine Datei im Nachbarordner anlegen. Die Hauptsitzung hat die Zurückstellung ausdrücklich auch auf diesen nachgewiesenen Fehler angewandt. Die Kopierfunktion bleibt unverändert. Die zusätzliche Probe bleibt rot. Weitere optionale Videoarbeiten sind vertagt. Eine rote Installationsprobe für die vorherige Korrektur wurde nach Beginn der Bearbeitung mit der gesicherten Vorgängerfassung nachgeholt. Der Beleg in B dokumentiert die zeitliche Abweichung und beide Vergleichsläufe. Die fünfte Prüfung erfasst die Korrektur und die verbleibenden Risiken.

- Die bestehende Betriebssperre aus Schritt 3 bleibt zurückgestellt. Es gab keine produktive Umschaltung. Native Client- und Vertrauensprüfungen, Linux-Nachweise und laufende Zeitpläne sind durch diese Proben nicht abgedeckt.
- Die Lizenzfrage bleibt offen. Der Steuerweg ist zurückgestellt. Für projektspezifische PR-Regeln gilt der Vorrang der aktuellen Regeln des Zielprojekts. Der Kern bleibt unabhängig. Die zurückgestellten Bestände und die privaten Altquellen sind keine Installationsziele.
- Die Hauptsitzung erhielt den geprüften Teilstand mit abgeschlossenem Vergleich. Die Messlisten bleiben privat. Nach weiteren Codeänderungen sind Bug-Scan und Code-Review mit zwei neuen unbeteiligten Prüfern vollständig zu wiederholen.
- Nach [PRD §14](../../docs/PRD.md#durchsetzung-präzisiert) setzt ein Commit die grüne Suite für den aktuellen Stand und das Fehlen von Dateien unter `prototyp/` voraus. Zum Prüfzeitpunkt fehlte dieser Ordner in allen drei Repos. Für die damaligen Commits in A und C lagen grüne Testläufe vor. In B bestanden die 44 regulären Methoden. Wegen der zusätzlichen fehlgeschlagenen Schutzprobe zu REQ-19 fehlt B die grüne Suite für einen Commit. Die ebenfalls zurückgestellten statischen Risiken sind getrennt dokumentiert. Keine Ausnahme von der Prüfung und keine produktive Freigabe.
- Die Ausgangsstände waren in A `2494047`, in B `c17ec1c` und in C `c986b9a`. Die vorhandenen Nachträge zu Schritt 4, der Startauftrag und Axels Freigabezeilen blieben außerhalb der Commits.

## Trennung der lokalen Änderungen in A

Die beiden gemischten Arbeitsdateien wurden ab ihrem gesicherten Stand nur ergänzt. Vor dem Commit endete der vorherige Bestand in `.aios/PLAN.md` nach Zeile 147 und in `.aios/NOTIZEN.md` nach Zeile 427. Einschließlich der trennenden Leerzeile begannen die eigenen Abschnitte in Zeile 148 und 428. Der Commit `b330361` enthält die beiden Fassungen aus `2494047` zuzüglich ausschließlich der eigenen damaligen Anhänge. Der Abgleich mit den gesicherten Präfixen und der Vergleich des Index mit den getrennt gebildeten Fassungen bestätigten die Trennung. Die Arbeitskopien mit den früheren Nachträgen blieben erhalten. Die übrigen acht vorbestehenden Pfade einschließlich Startauftrag und sämtliche persönlichen Freigabezeilen blieben außen vor. Die späteren Einträge zur Teilabnahme sind ebenfalls außerhalb dieses Commits.
