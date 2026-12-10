# Abgleich alter Kontextdateien mit dem heutigen Profil

Stand: 10.12.2026. Rein lesender Abgleich. Am Profil wurde nichts geändert.

Axel hat den Abgleich am 10.12.2026 erlaubt. Ein Subagent (Opus) hat dafür `profil.md` und `projekte.md` im Profil und die drei alten Dateien K8, K9 und K12 aus der Einzelliste zum alten Repo gelesen. Die Datei nennt bewusst keine Namen, Kürzel, Uhrzeiten oder Pfade, sondern nur die Art der Angabe mit Datei und Zeile. Abschnitt 4 ist eine Empfehlung. Was nachgetragen wird, entscheidet Axel je Punkt. Das Profil ist laut PRD bis zur Freigabe von Schritt 7 gesperrt.

Kürzel der Quellen:

- K8: alte Datei zu Arbeitsrhythmus und wiederkehrenden Tätigkeiten (ungeprüfter Entwurf)
- K9: alte Datei zur Arbeitsweise (bestätigt)
- K12: altes Kundenregister (im Arbeitsbaum uncommittet geändert)
- P: heutiges `profil.md`
- R: heutiges `projekte.md`

## 1. Kurzfassung

Die meisten Lücken stecken in K9: Die bestätigte Arbeitsweise mit freiem Wochentag, Planung nach freien Slots, Kapazitätsregel, Einplanen von Aufgaben in den Kalender, Titelregel und Ton fehlt im Profil, dort steht das Feld Arbeitsweise noch auf offen. Bei der Arbeitszeit widersprechen sich K9 und P im Beginn, und Arbeitstage fehlen in P. Das muss Axel entscheiden. Im neuen Register fehlen 6 der 11 alten Kundeneinträge, darunter einer, der zwei Tage vor Einrichtung des neuen Registers ausdrücklich angelegt wurde. K8 ist ein ungeprüfter Entwurf aus Kalender-, Mail- und Repo-Statistik und liefert vor allem Belege für K9, kaum eigene Profilangaben. Systemregeln aus K9 und K12 (Ablage, Auflösung von Pfaden, Befugnisse) sind im neuen AIOS anders oder an anderer Stelle geregelt und gehören nicht ins Profil.

## 2. Tabellen je alter Datei

### K8 (alle Punkte ungeprüft)

| Fundstelle | Art der Angabe | Stand im Profil | Einschätzung |
| --- | --- | --- | --- |
| K8 3 bis 11 | Status, Recherchezeitraum und Quellenlage des Entwurfs | fehlt | ungeprüft, Metadatum, nicht nachtragen |
| K8 15 bis 26 | Wiederkehrende Terminserien mit Wochentag, Uhrzeit und Kundenbezug | fehlt | ungeprüft und veraltet, Kalender ist die Live-Quelle, nicht nachtragen |
| K8 28, 66 bis 68, 74 | Tagesmuster: Fremdtermine vormittags, eigene Blöcke nachmittags | fehlt (P 15 Arbeitsweise offen) | ungeprüft, wurde in K9 23 als Planungsregel übernommen, nachtragen nur über den K9-Punkt |
| K8 30 | Verhältnis Fremdtermine zu eigenen Blöcken über 13 Wochen | fehlt | ungeprüft, Statistik, nicht nachtragen |
| K8 32 bis 52 | Rangliste wiederkehrender Tätigkeiten mit geschätzter Wochenzeit und Skill-Folgerungen | fehlt (P 16 Prioritäten offen, das ist etwas anderes) | ungeprüft, allenfalls nach Prüfung als kurze Tätigkeitsliste |
| K8 54 bis 60 | Nutzung von Jira: überwiegend Melder, Produkt- gegen FDE-Projekt, Anlage in Schüben | teilweise: R 9 und R 10 zeigen beide Jira-Präfixe | ungeprüft, Statistik und Vermutung, nicht nachtragen |
| K8 66, 69 | Befund zu Arbeitszeit und freiem Tag mit Ausnahmen | P 14 nennt Zeitspanne ohne freie Tage | ungeprüft, stützt K9 19 und K9 21, nicht eigenständig nachtragen |
| K8 70 | Befund, dass die 30-Minuten-Regel nicht gelebt wird | fehlt | ungeprüft, widerspricht K9 42, vor einem Nachtrag von K9 42 klären |
| K8 71 | Zielauslastung laut Entwurf nicht prüfbar | fehlt | ungeprüft, nur als Hinweis zu K9 27 |
| K8 72 | Vermutung zum ruhigsten Mailtag und dessen Nutzung | fehlt | ungeprüft, Vermutung, nicht nachtragen |
| K8 76 bis 95 | Commit-Statistik je Repository und Kundenordner | teilweise: R 9 nennt das Produkt-Repository | ungeprüft und veraltet, nicht nachtragen |
| K8 97 bis 110 | Bestand an Skills und Commands im alten System | fehlt | veraltete Systeminventur, aus P und R nicht erkennbar, wie es neu geregelt ist, deshalb unklar, nicht ins Profil |
| K8 112 bis 123 | Kommunikationsmuster: interne Abstimmung über einen Chatdienst, Kunden über einen anderen | fehlt | ungeprüft, nach Bestätigung als Arbeitsweise nachtragen sinnvoll |
| K8 125 bis 141 | Dokumentationsablage in Confluence mit Seitenfamilie je Kunde | fehlt | ungeprüft, eher Wissensquelle als Profilangabe, unklar |
| K8 143 bis 145 | Hinweis auf ausgeschlossene private Serien | fehlt | kein Inhalt, nicht nachtragen |

### K9

| Fundstelle | Art der Angabe | Stand im Profil | Einschätzung |
| --- | --- | --- | --- |
| K9 3 bis 6 | Stand, Quelle und Geltungsanspruch für alle Skills | fehlt | alte Systemregel, aus P und R nicht erkennbar, unklar, nicht ins Profil |
| K9 12 | Personenbezogene Kontaktadresse | fehlt | für das Profil nicht nötig, nicht nachtragen |
| K9 13 | Rolle mit Zusatz zur Kundenverantwortung | weicht leicht ab: P 11 nennt die Rolle ohne diesen Zusatz | nachtragen sinnvoll (kleine Ergänzung) |
| K9 19 | Arbeitstage und Kernarbeitszeit | weicht ab: P 14 nennt einen früheren Beginn, gleiches Ende und keine Arbeitstage | Widerspruch, Axel muss entscheiden, welche Angabe gilt |
| K9 21 | Fester freier Wochentag, ausdrücklich hart | fehlt: P 14 heißt „Arbeitszeiten und freie Tage“, nennt aber keinen freien Tag | nachtragen sinnvoll |
| K9 20, 23 | Kein festes Fokusfenster, Planung nach tatsächlich freien Kalenderslots, bestätigt | fehlt (P 15 Arbeitsweise offen) | nachtragen sinnvoll |
| K9 27 bis 36 | Zielauslastung der Fokuszeit und Regel, dass Überlastwarnungen nur auf Fremdtermine gestützt werden | fehlt | nachtragen sinnvoll (persönliche Planungsgröße) |
| K9 40 | To Do als zentraler Aufgabenspeicher für privat und beruflich | vorhanden: R 25 | nicht nötig |
| K9 42 bis 44 | Schwelle, ab der eine Aufgabe zusätzlich ein Jira-Ticket bekommt | teilweise: R 25 nennt Projekttickets in Jira, aber keine Schwelle | vor Nachtrag klären, weil K8 70 die Praxis bestreitet |
| K9 46 | Dubletten zwischen To Do und Jira als eine Sache melden | fehlt | hängt an K9 42, eher Regel für Aufgaben-Skills, unklar |
| K9 50 bis 52 | Gewohnheit, To-Do-Aufgaben als Kalenderblöcke einzuplanen, frühere Übernahme durch einen Agenten in Blockbrain | fehlt | Gewohnheit nachtragen sinnvoll, der Teil zur Agentenübernahme ist Systemregel und unklar |
| K9 56 bis 64 | Regel für Titel von To-Dos und Kalendereinträgen mit Kundenpräfix, Beispiele und Abgrenzung Fremdtermin gegen eigenen Block | fehlt | Titelregel nachtragen sinnvoll, die Abgrenzung Fremdtermin ist eher Skillregel |
| K9 66, 84 | Verweis auf getrennte Assistenzregeln für Schreibbefugnisse | fehlt | alte Systemregel, aus P und R nicht erkennbar, unklar, nicht ins Profil |
| K9 70 | Ablageort neuer Kundenprojekte nach Muster Kunde und Projekt | im neuen AIOS anders geregelt: R 5 und R 23 verlangen je Mac bestätigte absolute Ordner, R 10 bis R 16 folgen dem Muster | nicht nachtragen |
| K9 74 bis 76 | Gewünschter Ton und Verweis auf zentrale Stilregel | fehlt (P 22 Vorlieben leer) | Ton nachtragen sinnvoll, Stilverweis ist Systemregel |
| K9 80 bis 86 | Werkzeuglage vom September und Regel, Quellenlücken offen zu nennen | fehlt | Werkzeuglage veraltet, Lückenregel ist Systemregel, aus P und R nicht erkennbar, unklar |

### K12

| Fundstelle | Art der Angabe | Stand im Profil | Einschätzung |
| --- | --- | --- | --- |
| K12 3, 5 | Stand, Herkunft der Daten, relativer Basisordner | im neuen AIOS anders geregelt: R 3, R 5, R 23 mit absoluten, je Mac zugeordneten Ordnern | nicht nachtragen |
| K12 9, 13 | Registereintrag eines Kunden mit Kundenordner, Repo und Jira ungeprüft, Altorte erwähnt | fehlt (2 Einträge) | nachtragen nur, wenn der Kunde noch aktiv ist, sonst mit Status archiviert oder zuordnen |
| K12 16, 17, 18 | Registereintrag eines Kunden mit bestehendem Altort ohne Kundenunterordner | fehlt (3 Einträge) | wie oben, Aktivität klären |
| K12 19 | Registereintrag eines Kunden mit Ordner, ohne Repo, mit Jira-Label statt Präfix, angelegt auf ausdrücklichen Auftrag zwei Tage vor Einrichtung von R | fehlt | nachtragen sinnvoll, wenn das Projekt noch läuft, Jira-Label passt nicht in die Spalte Präfix |
| K12 10, 11, 12, 14 | Registereintrag eines Kunden mit Kundenordner | vorhanden, im neuen Register je Projekt verfeinert: R 11, R 13 bis R 16 | nicht nötig |
| K12 15 | Registereintrag eines Kunden mit ungeklärtem Ziel und Altorten | weicht ab: R 10 nennt einen neuen Projektordner unter dem Kundenmuster und ein Jira-Präfix | durch R erledigt, nicht nachtragen |
| K12 23 bis 27 | Reihenfolge zur Auflösung von Zielpfaden und Ort für persönliche Betriebsdaten | im neuen AIOS anders geregelt: R 23 (keine geratenen Pfade, Zuordnung klären) | nicht nachtragen |
| K12 29 | Kundenberichte beim Projekt in einem Unterordner | fehlt | Systemregel, aus P und R nicht erkennbar, unklar |
| K12 31 bis 41 | Quellen der Ist-Aufnahme und alte Systementscheidungen zu Retro und Ausgabeort | fehlt | alte Systemregeln, aus P und R nicht erkennbar, unklar, nicht ins Profil |

## 3. Zahlen zu K12

Vergleich über Kürzel und Kundennamen. Ein neuer Eintrag, dessen Ordner unter dem alten Kundenordner liegt, gilt als übereinstimmend. Ein alter Wert „ungeprüft“ gegenüber einem neuen gefüllten Wert gilt als Ergänzung, nicht als Abweichung. Freitext-Status im alten Register und Standardwerte im neuen sind nicht direkt vergleichbar.

| Größe | Zahl |
| --- | --- |
| Einträge im alten Register (K12 9 bis 19) | 11 |
| Einträge in R (R 9 bis 20) | 12 |
| Alte Einträge, die in R fehlen | 6 (K12 9, 13, 16, 17, 18, 19) |
| Alte Einträge, die in beiden stehen | 5 (K12 10, 11, 12, 14, 15), in R auf 6 Zeilen verteilt (R 10, 11, 13 bis 16) |
| davon mit Abweichung im Pfad | 1 (K12 15 gegen R 10: alt ungeklärt mit Altorten, neu eigener Projektordner) |
| davon mit Abweichung im Repo | 0 Widersprüche. In 2 Fällen ergänzt R ein Repo, wo K12 „ungeprüft“ hatte (R 14, R 15) |
| davon mit Abweichung im Status | 0 Widersprüche. Alle 5 sind in R aktiv, K12 hat dort Freitext |
| Einträge nur in R | 6 Zeilen (R 9, R 12, R 17 bis R 20), davon 4 als privat gekennzeichnet |

Zusätzlich: In 2 Fällen ergänzt R ein Jira-Präfix, wo K12 „ungeprüft“ hatte (R 10, R 14).

## 4. Empfehlung: nachtragenswerte Punkte

Klar empfohlen (7):

1. Fester freier Wochentag (K9 21) in P 14.
2. Kein festes Fokusfenster, Planung nach freien Slots (K9 20, 23, gestützt durch K8 67 bis 68) in P 15.
3. Zielauslastung und Regel für Überlastwarnungen nur aus Fremdterminen (K9 27 bis 36) in P 15.
4. Gewohnheit, Aufgaben als Kalenderblöcke einzuplanen (K9 50) in P 15.
5. Titelregel mit Kundenpräfix für To-Dos und Kalendereinträge (K9 56 bis 62) in P 15 oder als kleine Vorliebe.
6. Gewünschter Ton (K9 74) als kleine Vorliebe in P 22.
7. Zusatz zur Kundenverantwortung in der Rolle (K9 13) in P 11.

Erst klären, dann gegebenenfalls nachtragen (4):

8. Arbeitszeit: K9 19 und P 14 widersprechen sich im Beginn und P nennt keine Arbeitstage. P ist neuer und bestätigt, das neuere Datum allein entscheidet aber nicht.
9. Ticket-Schwelle und Dublettenregel (K9 42 bis 46), weil K8 70 sie als nicht gelebt beschreibt.
10. Die 6 fehlenden Kundeneinträge (K12 9, 13, 16, 17, 18, 19), vorrangig K12 19, je nach heutigem Status als aktiv, archiviert oder zuordnen.
11. Kommunikationsmuster intern gegen Kunden (K8 112 bis 123), ungeprüft.

## 5. Nicht geprüft

- Ob die Ordner, Repositories und Jira-Präfixe aus K12 und R heute existieren. Dafür wären Zugriffe außerhalb des Auftrags nötig gewesen.
- Was die uncommittete Änderung an K12 gegenüber dem letzten Commit ist. Git wurde im alten Repo auftragsgemäß nicht benutzt.
- Ob die Zahlen und Befunde in K8 stimmen. K8 ist selbst ungeprüft.
- Ob alte Systemregeln aus K9 und K12 im neuen Regelkern, in `pfade.json` oder in Skills abgedeckt sind. Gelesen wurden nur P und R, deshalb stehen solche Punkte als unklar.
- Die in K9 und K12 verwiesenen Begleitdateien (Projektablage, Assistenzregeln, Ladeplan, Verbindungen, Geschäftskontext) und die Ist-Aufnahme, auf die K12 sich stützt.
- Aktuelle Live-Quellen wie Kalender, To Do und Jira.
