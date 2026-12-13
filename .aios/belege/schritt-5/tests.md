# Schritt 5 im isolierten Profil prüfen

Stand 12.12.2026. Der [Plan](../../PLAN.md#schritt-5-im-isolierten-profil) ordnet REQ-18 dem öffentlichen Installer zu. Die privaten Repos führen REQ-19 bis REQ-26 mit eigenen Verträgen, Tests und Belegen. Die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-5-uebergabe.md) fasst die Zuordnung zusammen.

## REQ-18

Auf dem Ausgangsstand `2494047` liefen die [sechs neuen Methoden](../../../tests/test_module_additions.py) nach dem [Contract](../../contracts/REQ-18-module.md) zuerst gegen den bisherigen Installer. Der [Rotlauf](rot.txt) belegt 14 fehlgeschlagene Prüfungen einschließlich Teilfällen. Die künstliche Schrift scheiterte beim Dekodieren als Text. Der Installer kannte das neue Statuszeilenfeld noch nicht. Die Fehlerproben verlangten die jeweils konkrete Ablehnungsursache. Beschädigter Text wurde schon zuvor abgewiesen.

Der [gezielte Lauf](gruen.txt) nach der Anpassung prüft die registrierten Dateien und die Wirkung der öffentlichen Befehle auf das Testprofil.

| Methode | Beobachtung |
| --- | --- |
| `test_req_18_font` | WOFF2 bleibt bytegleich. Lokale Änderung sperrt Aktualisierung und Entfernung. |
| `test_req_18_text` | Beschädigter Text und falsche WOFF2-Signatur stoppen. Die Signaturprüfung ersetzt keine vollständige Prüfung der Schriftdaten. |
| `test_req_18_switches` | Gruppierte Ereignisse und Anzeige sind getrennt schaltbar. Vorschau, Konflikt, Änderung und Rücknahme sind geprüft. |
| `test_req_18_unsupported` | Eine fehlende Zuordnung ist sichtbar. Eine Variante ohne unterstützten Client lässt sich nicht aktivieren. |
| `test_req_18_setup` | Die Freigabe wartet auf die Einrichtung. Eine aktive Anzeige schützt die Einrichtung vor vorzeitigem Abschalten. |
| `test_req_18_invalid` | Ungültige Pfade, doppelte Kennungen, unzulässige Zeitgrenzen und Ereignislisten werden abgelehnt. |

Die Ausnahme bei der Zeichenzählung gilt nur für die Endung `.woff2` mit der Signatur `wOF2`. Verweise, Dateibesitz und Hashvergleich bleiben in Kraft. Eine aktive Anzeige wird je unterstütztem Client nur einmal vergeben. Module ohne Anzeige behalten die bisherige Form des Registers. Die Schalter im Test schreiben keine native Clientkonfiguration.

## Nachstellen auf dem Mac

Im Wurzelordner des öffentlichen Repos den bestehenden [Teststarter](../../../pruefungen/umbau-aios-coding/schritt-3/testprofil.sh) verwenden. Er erzeugt für jeden Aufruf ein eigenes temporäres Home, übernimmt nur Testquellen und sperrt Netzwerk und produktive Ziele. Er braucht Zugriff auf die lokale Testhistorie. Eine verschachtelte macOS-Sandbox lehnte den ersten Start vor dem Test ab. Die gewerteten Aufrufe liefen mit der eigenen Sandbox des Teststarters. Es gab keinen Ersatzlauf an einem echten Profil.

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh req_18
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
PATH=/usr/bin:/bin:/usr/sbin:/sbin sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --abbruchmatrix
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --ruecknahmematrix
```

Der [Vorwärtslauf](abbruch.txt) prüfte 46 Abbrüche bei der Installation, 23 bei der Aktualisierung und 46 bei der Entfernung. Bei der [Rücknahme](ruecknahme.txt) waren es 45, 23 und 46. Alle 229 künstlichen Abbrüche mit Status 73, die Fortsetzung in der vorgesehenen Richtung und der Vergleich von Dateien und Register bestanden mit Python 3.13.16. Die Matrizen verwenden das synthetische Paket aus Schritt 3 und zählen gesondert.

## Regression und geprüfter Stand

| Testlauf auf dem Arbeits-Mac | Bestanden | Laufzeit |
| --- | ---: | ---: |
| REQ-18 mit Python 3.13.16 | 6 | 20,645 s |
| Gesamtlauf mit Python 3.13.16 | 416 | 1.087,498 s |
| Gesamtlauf mit Python 3.9.6 | 416 | 1.431,616 s |
| Abbruchmatrix mit Python 3.13.16 | 115 | 391,933 s |
| Rücknahmematrix mit Python 3.13.16 | 114 | 384,629 s |

In beiden Gesamtläufen gab es keine ausgelassenen Methoden. Die [Testliste](tests.tsv) führt dieselben 416 Namen auf. Der Vergleich mit der [vorigen Liste](../schritt-4/tests.tsv) ergab alle 410 bisherigen Methoden und die sechs neuen zu REQ-18. Die gezielte Probe ist darin enthalten. Für die Zuordnung zählt die Kennung im Methodennamen nach `evidence.ids`, nicht der Dateiname.

Der [Prüfstand](pruefstand.tsv) nennt je Datei SHA-256, Modus und relativen Pfad. Er umfasst 246 Dateien aus `install.sh`, `module/`, `scripts/` und `tests/` ohne Cache-Dateien und die zwei unveränderten Konfigurationsvorlagen mit dem Namen `.env.example`. Die Liste wurde während der beiden Gesamtläufe erzeugt und nach ihrem Ende erneut bytegleich berechnet. Ihr SHA-256-Wert ist `294ce55c312b2a5b3668e446d0d64152a5ad3874e0359f40884c3aace12f7506`. Gegenüber den entsprechenden Pfaden im vorherigen Prüfstand unterscheiden sich die neun geänderten Dateien unter `scripts/` und die neu hinzugekommene Testdatei. Die Liste gilt nur für die lokalen Testquellen. Die produktive Ablage wird durch die Hauptsitzung gesondert verglichen.

## Gemeinsames Testprofil für REQ-19 bis REQ-26

Die [zusätzliche Installerprobe](gemeinsam.txt) mit Python 3.13.16 dauerte 151,747 Sekunden. Sie ist eine einzelne, gesonderte Integrationsprobe. Ihr temporäres Prüfskript mit den privaten Modulnamen gehört nicht zum öffentlichen Paket. Der Ablauf lässt sich mit dem Testhelfer `ModuleCase` und `snapshot` aus [test_module_lifecycle.py](../../../tests/test_module_lifecycle.py) sowie den beiden privaten Quellen nachstellen.

1. In einem neuen privaten Test-Home beide Clientziele wählen. Kern und AIOS Coding installieren. Für jede private Quelle nur die bestätigten Modulordner in einen eigenen lokalen Testquellordner kopieren. Für die Lizenzsperre reicht die unklare Deklaration. Den Bestand der Ausgangsquellen am Ende mit den Kopien vergleichen.
2. In der Testkopie des Medienpakets eine fehlende Laufzeit angeben. Die Aktualisierung muss sperren. Nach Wiederherstellung der Deklaration beide lokalen Wurzeln per `--source` und alle sieben Kennungen per `--module` übergeben. Die erste Bestätigung ablehnen. Nach beiden Negativfällen muss das ganze Test-Home unverändert sein. Anschließend die Auswahl bestätigen. Die installierten privaten Module enthalten keine eingebetteten Tests und keine archivierten Töne.
3. Beide Jobs, die Benachrichtigung und die Anzeige einzeln von aus auf an stellen. Keine native Clientkonfiguration erzeugen. Danach die weitere Auswahl mit ungeklärter Lizenz sowie die Entfernung des noch benötigten Medienpakets versuchen. Beide Sperren müssen das gesamte Test-Home erhalten.
4. Die Module einzeln in umgekehrter Reihenfolge der Kennungen entfernen. Nach jeder Entfernung Kern, AIOS Coding, alle verbliebenen Nachbarn, private Profildateien, Projekt, Ausgabe und fremde Skilldateien vergleichen. Sofortige Rücknahme muss die vorherigen Moduldateien und das Register einschließlich der gesetzten Schalter wiederherstellen. Dann erneut entfernen. Vor der letzten Entfernung eine installierte Schrift im Testprofil ändern. Aktualisierung und Entfernung müssen den Konflikt bewahren. Erst nach Wiederherstellung der ursprünglichen Bytes den wiederhergestellten Eintrag bestätigen.
5. Am Ende müssen genau Kern und AIOS Coding im Ausgangszustand verbleiben. Der Vergleich umfasst Dateiinhalte, Dateimodi und Linkziele. Die Kontrolle bestätigte alle sieben Rücknahmen und die unveränderten Quellkopien.

Ein früherer Versionsversuch hielt bereits an der gesperrten Versionsabfrage des Laufzeitprogramms. Erst das ausdrücklich fehlende Programm prüfte den beabsichtigten Fehlerfall. Zwischenläufe mit nachträglich geänderten Modulquellen wurden verworfen. Die hier genannte Probe lief nach Abschluss der Korrekturen.

## Ergänzende Offline-Proben

Die privaten Belege zu REQ-20 und REQ-26 ergänzen die automatisierten Läufe um eine Videodatei mit synthetischem Ton und um die Sichtprüfung von drei Folien und zwei Konzeptfassungen. Der separate Offline-Renderer verwendete die installierte Komposition. Nach der Kodierung meldete der Browser beim Schließen Status 2. Die Datei bestand die unabhängige vollständige Dekodierprüfung. Die reguläre Render-CLI war lokal nicht verfügbar. Die Designprobe endete mit Status 0. Die Proben verwendeten frische Testprofile und eine äußere macOS-Sandbox mit Netzsperre. Sie zählen nicht als zusätzliche Methoden der Testsuite oder als native Clienttests.

## Gesamtläufe nach der ersten unabhängigen Prüfung

Am 13.12.2026 wurden alle Gruppen nach den Korrekturen zur [ersten Runde](runde-1.md) erneut geprüft. Die 246 Einträge des öffentlichen Prüfstands stimmten einschließlich Dateimodi und SHA-256 mit der obigen Liste überein. Beide vollständigen Läufe ergaben die 416 eindeutigen Methoden aus der Testliste ohne Auslassungen oder zusätzliche Namen. Die einzelnen Laufzeiten können sich wegen gleichzeitig laufender Proben in getrennten Testprofilen überschneiden.

| Probe | Bestanden | Laufzeit |
| --- | ---: | ---: |
| Python 3.13.16 | 416 | 878,645 s |
| Python 3.9.6 | 416 | 1.046,270 s |
| [Vorwärtslauf](runde-2/abbruch.txt) | 115 | 283,362 s |
| [Rücknahme](runde-2/ruecknahme.txt) | 114 | 281,463 s |
| [Gemeinsames Testprofil](runde-2/gemeinsam.txt) | 1 | 261,294 s |

Die beiden privaten Läufe ergaben 31 und 36 bestandene Methoden. Ihr jeweiliger Prüfstand stimmte vor und nach den Läufen überein. Die gemeinsame Probe bestätigte die sieben Auswahlen, alle Rücknahmen, die Sperren und die Unversehrtheit der Ausgangsquellen. Die erneute Erzeugung der Videokomposition, der Folien und beider Konzeptfassungen lieferte bytegleiche Ergebnisse zu den Sichtproben. Beide Spuren des bereits erzeugten Videos wurden erneut vollständig dekodiert. Die Browserläufe wurden nicht wiederholt. Die Einschränkungen der Offline-Proben gelten weiterhin.

## Gesamtläufe nach der zweiten unabhängigen Prüfung

Am 13.12.2026 bestätigte der Vergleich nach den Korrekturen zur [zweiten Runde](runde-2.md) wieder die 246 unveränderten Dateien des öffentlichen Prüfstands mit ihren Modi und SHA-256-Werten. Beide Python-Versionen bestanden dieselben 416 Methoden der Testliste ohne zusätzliche oder fehlende Namen. Die zwei privaten Klassen bestätigten die unveränderten Quellstände ihrer jeweiligen Läufe mit 37 und 44 bestandenen Methoden. Die gesonderte gemeinsame Installation prüfte die korrigierten Pakete und verglich die Quellen anschließend vollständig mit den zu Beginn angelegten Testkopien.

| Probe | Bestanden | Laufzeit |
| --- | ---: | ---: |
| Python 3.13.16 | 416 | 963,228 s |
| Python 3.9.6 | 416 | 1.112,138 s |
| [Vorwärtslauf](runde-3/abbruch.txt) | 115 | 350,204 s |
| [Rücknahme](runde-3/ruecknahme.txt) | 114 | 353,622 s |
| [Gemeinsames Testprofil](runde-3/gemeinsam.txt) | 1 | 280,740 s |

Alle Testprofile blieben getrennt. Die einzelnen Laufzeiten überschneiden sich. Die privaten Klassen dokumentieren die Prüfung der Schreibkonflikte im installierten Zustand und die bytegleichen Ergebnisse zu den bisherigen Sichtproben. Es gab keinen erneuten Browserlauf. Die gesonderten Bestandsproben und die Einschränkungen aus der Übergabe sind in den Zahlen nicht enthalten.

## Zwischenstand nach der dritten unabhängigen Prüfung

Am 13.12.2026 bestätigte der Vergleich nach den Korrekturen zur [dritten Runde](runde-3.md) die 246 unveränderten Dateien des öffentlichen Prüfstands mit ihren Modi und SHA-256-Werten. Beide Python-Versionen bestanden dieselben 416 Methoden der Testliste ohne zusätzliche oder fehlende Namen. Die privaten Klassen bestätigten die Quellstände ihrer jeweiligen Läufe mit 43 und 47 bestandenen Methoden. Die gespeicherten Listen stimmen mit den beim jeweiligen Test erfassten Listen vor und nach der Ausführung überein.

| Probe | Bestanden | Laufzeit |
| --- | ---: | ---: |
| Python 3.13.16 | 416 | 920,083 s |
| Python 3.9.6 | 416 | 1.101,666 s |
| [Vorwärtslauf](runde-4/abbruch.txt) | 115 | 348,640 s |
| [Rücknahme](runde-4/ruecknahme.txt) | 114 | 348,112 s |
| [Gemeinsames Testprofil](runde-4/gemeinsam.txt) | 1 | 206,977 s |

Die sieben Entfernungen und Rücknahmen, die Sperrprobe und der abschließende Abgleich mit den Eingangsquellen bestanden. Die Sichtproben wurden für die unveränderten Ausgabewege nicht wiederholt. Ein ergänzender roter Installationstest in B erfolgte erst nach Beginn der Korrektur an einer gesicherten, anhand der Prüfsummen verglichenen Vorgängerfassung. Einzelheiten stehen im dortigen Beleg. Die Testzahlen besagen nichts über den zusätzlich festgestellten, noch offenen Altfehler. Der Ordner `runde-4` bezeichnet hier die Testvorbereitung für die nächste unabhängige Prüfung. Sie wurde noch nicht begonnen.

## Wiederholung vor der vierten unabhängigen Prüfung am 13.12.2026

Beide vollständigen Kernläufe bestanden. Die Namen aller 416 Methoden stimmten in beiden Läufen ohne fehlende oder zusätzliche Einträge mit der [Testliste](tests.tsv) überein. Alle 246 Dateien des [Prüfstands](pruefstand.tsv) stimmten in Inhalt und Modus überein. SHA-256 der Liste ist `294ce55c312b2a5b3668e446d0d64152a5ad3874e0359f40884c3aace12f7506`. Der gemeinsame Installerlauf verwendete die korrigierten lokalen Paketquellen. Die Liste der Eingangsdateien blieb in jeder Klasse während ihres jeweiligen Laufs unverändert.

| Isolierter Lauf | Bestanden | Dauer |
| --- | ---: | ---: |
| Python 3.13.16 | 416 | 877,796 s |
| Python 3.9.6 | 416 | 1.036,157 s |
| [Vorwärtslauf](runde-4/abschluss/abbruch.txt) | 115 | 336,932 s |
| [Rücknahme](runde-4/abschluss/ruecknahme.txt) | 114 | 338,485 s |
| [Gemeinsames Testprofil](runde-4/abschluss/gemeinsam.txt) | 1 | 254,327 s |

Alle sieben Installationen, Entfernungen und Rücknahmen bestanden einschließlich der Nachbarvergleiche und der Lizenzsperre. Die zusätzliche Schutzprobe zu REQ-19 im privaten Repo schlug fehl. Sie prüft einen anderen Weg als die gemeinsame Installation. Die Korrektur des übernommenen Fehlers wurde ausdrücklich vertagt. Die betroffene Funktion ist nicht produktiv freigegeben. Die Diagnose bleibt neben den regulären Ergebnissen in der zuständigen Klasse erhalten. Der ursprüngliche Nachweis zur Installation der früheren Tonkorrektur bleibt mit seiner zeitlichen Abweichung dokumentiert.

## Wiederholung nach der vierten unabhängigen Prüfung am 13.12.2026

Nach der Korrektur der Zeitangabe in C bestanden die 47 Methoden der dortigen Suite erneut. Die erweiterte Prüfung am installierten Ziel bestand gesondert unter Python 3.13 und 3.9. Der [gemeinsame Lauf](runde-5/gemeinsam.txt) mit allen sieben Modulen, der Lizenzsperre, den Entfernungen und den Rücknahmen bestand in 125,519 Sekunden. Die mit den Testläufen verglichenen Listen umfassen 246 Dateien in A, 433 in B und 37 in C. Nur in C änderten sich das betroffene Skript und die zugehörige Testdatei. Die aktuellen Prüfstände in A und B stimmen mit den vollständigen Läufen vor der vierten Prüfung überein. Die zusätzliche rote Probe in B bleibt davon unberührt.
