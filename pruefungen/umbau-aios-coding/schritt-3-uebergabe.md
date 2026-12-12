# Schritt 3 auf dem Mac nach Nachtlauf und Nacharbeit

## Kurzbericht für Axel

**Axel hat Schritt 3 am 12.12.2026 offiziell abgeschlossen.** Grundlage ist Commit `38fa7cd` auf `umbau/aios-coding` einschließlich der mehrzeiligen und strukturierten Skill-Felder. Nach der Abnahme für isolierte Mac-Testprofile bestand derselbe Stand den [Linux-Vergleich](#linux-vergleich-nach-der-abnahme). Axel hat die [Agentenzuordnung](#agentenzuordnung-nach-der-abnahme) für REQ-03 entschieden. Ihre Umsetzung und die Prüfung in den Clients stehen aus.

**Fremde Skills.** Die [Kopfzeilen](../../docs/installer.md#kopfzeilen-von-skills) dürfen jetzt unter anderem mehrzeilige Beschreibungen, Listen und verschachtelte Metadaten enthalten. Ein Eintrag unter `metadata` kann die Aufrufregel nicht ersetzen. Bei doppelten Schlüsseln stoppt das Update. Im Test blieben die installierten Dateien und der bisherige Zustand erhalten. Beide Clientpfade lieferten die ursprünglichen Bytes samt Zeilenenden.

**Aktuelle Mac-Prüfung.** Python 3.13.16 und 3.9.6 bestanden je [292 Tests](../../.aios/belege/schritt-3/skill-kopfzeilen/tests.txt) ohne Auslassungen. In den [229 Abbruchfällen](../../.aios/belege/schritt-3/skill-kopfzeilen/matrizen.txt) gelangen 115 Fortsetzungen mit anschließender Rücknahme und 114 Fortsetzungen einer unterbrochenen Rücknahme. Bei diesen Prüfungen wurden die verglichenen Dateien, Verknüpfungen und das Register wiederhergestellt.

**Unabhängige Prüfung.** Nach der Korrektur der Aufrufregel fanden zwei neue Codex-Prüfer im [Bug-Scan](../../.aios/belege/schritt-3/skill-kopfzeilen/bug-scan.md) und im getrennten [Code-Review](../../.aios/belege/schritt-3/skill-kopfzeilen/code-review.md) keinen neuen blockierenden Fehler. Beide prüften nur lesend und glichen jeweils alle 354 betroffenen Pfade seit `48dc0d0` ab. Danach blieben die 194 Dateien des Teststands in Inhalt und Rechten gleich.

**Produktive Ablage.** Beim [Schlussvergleich um 13:50:33 Uhr](schritt-3/produktiv.md#skill-kopfzeilen-auf-dem-mac) stimmten alle 319 festen Einträge und die erfassten Metadaten der 14 Zugangsdateien mit der Ausgangsmessung um 13:08:47 Uhr überein. Nur bei der Claude-Pluginliste wichen Inhalt und Änderungszeit ab. Die Ursache ist offen. Für die Erweiterung der Skill-Felder vergingen zwischen diesen beiden Messungen knapp 42 Minuten einschließlich Nacharbeit und erneuter Prüfung.

**Betriebsgrenze.** Pro Testprofil darf nur ein Vorgang schreiben. Die Korrektur der [Betriebssperre](#betriebssperre) ist zurückgestellt. Die produktive Umstellung und die native Clientabnahme stehen aus.

Die [Anleitung zur Übernahme](../../docs/installer.md#wiederhergestellte-dateien-übernehmen) und die [Befehle zum Nachstellen](#bei-bedarf-nachstellen) sind für Testprofile bestimmt. Bei einer Installation vom Nachtstand bis zum Update die Statusabfrage der aktuellen Quelle verwenden. Schritt 4 hat nicht begonnen.

## Nacharbeit für die Skill-Kopfzeilen

Im Ausgangsstand `366cb6a` nutzten Skills und Agenten dieselbe Einzeilenprüfung. Der [Fehltest](../../.aios/belege/schritt-3/skill-kopfzeilen/rot.txt) belegt beide Fehlrichtungen. Mehrzeiliger Text und eingerückte Metadaten blockierten das Hinzufügen des Moduls. Eine Liste anstelle der Beschreibung wurde als Text angenommen. Die [neue Prüfung](../../scripts/skill_frontmatter.py) liest die Skill-Felder nur in der Quelle. Die [Erwartungswerte für die spätere Ladeprüfung](../../scripts/check_skill_loader.py) nutzen dieselbe Auswertung. Für die verwendeten Clients wurde ausschließlich der Dateistand geprüft.

Der [erste Bug-Scan nach der Erweiterung](../../.aios/belege/schritt-3/skill-kopfzeilen/pruefrunde-1.md) deckte einen Fehler in der Prüfung der [Aufrufart eines Skills](../../docs/installer.md#aufrufart-eines-skills) auf. Eine Zeile in einer Notiz konnte die Regel in `agents/openai.yaml` ersetzen. Die Korrektur wertet dort nur den Wahrheitswert direkt unter `policy.allow_implicit_invocation` aus. Die Aufrufprüfung für einen Skill und die noch offene Übersetzung von Agenten sind getrennte Aufgaben.

Die [19 neuen Tests](../../tests/test_skill_frontmatter.py) prüfen unter anderem die genaue Zeichenzahl nach dem Zusammenfassen von Zeilen, die Grenzen für A, B und C, doppelte Schlüssel, die Aufrufart, die Trennung von Agenten und Skills sowie Installation, fehlerhaftes und erfolgreiches Update und Entfernung. Die [Anleitung](../../docs/installer.md#kopfzeilen-von-skills) grenzt die unterstützte YAML-Auswahl ein. Zusätzliche Angaben gehen unverändert an beide Clientpfade. Der Installer verspricht keine Auswertung jedes Felds durch den jeweiligen Client.

Die [sechs Zusatzproben](../../.aios/belege/schritt-3/skill-kopfzeilen/zusatzproben.md) umfassen die 40 Sprachfassungen der Kern-Skills, erzeugte Eingaben, Codex-Aufrufregeln, einen Durchlauf mit zwei Abbrüchen, den Übergang von `366cb6a` und das Beispiel aus der Anleitung. Bei 288 Textblöcken mit strukturierten Feldern und 400 künstlichen Aufrufvorgaben stimmten die Ergebnisse mit einer getrennten Auswertung über den YAML-Leser des Mac überein. Das Update mit einem strukturierten Skill ließ sich nach einem Abbruch erst zurücknehmen, nachdem die zwischenzeitlich entstandene fremde Datei separat gesichert worden war. Alle 64 verglichenen Kerneinträge stimmten nach Entfernung des Zusatzmoduls wieder überein.

Die [Ergebnisliste](../../.aios/belege/schritt-3/skill-kopfzeilen/tests.tsv) enthält alle 273 Fälle aus `366cb6a` und die 19 neuen Tests. Die vollständigen Läufe überlappten sich. Python 3.13.16 benötigte 541,171 Sekunden, Python 3.9.6 benötigte 684,683 Sekunden. Die [194 erfassten Dateien](../../.aios/belege/schritt-3/skill-kopfzeilen/pruefstand.tsv) stimmten vor und nach den Läufen in Inhalt und Rechten überein. Das erste Messfenster für diese Nacharbeit begann um 13:08:47 Uhr. Verbrauch und Kosten für Codex sind nicht verlässlich messbar. Die beiden freigegebenen Anthropic-Prüfungen betrafen den früheren Nachtstand `1509615`.

## Verhalten im Mac-Testprofil

**Eine wiederhergestellte Datei bleibt zunächst gesperrt.** Wenn ein Editor eine Datei ersetzt oder ihre Änderungszeit verändert hat, kann der Nutzer die Datei nach einem abgeschlossenen oder vollständig zurückgenommenen Vorgang [ausdrücklich wieder dem Installer zuordnen](../../docs/installer.md#wiederhergestellte-dateien-übernehmen). Der Installer prüft die ausgewählten Pfade, Rechte und Inhalte, sichert jede bestätigte Datei und vermerkt alle Freigaben zusammen im Journal. Er schreibt nichts in die betroffenen Dateien. Die Rücknahme des letzten abgeschlossenen Vorgangs bleibt möglich. Bei offenem Vorgang oder einem weiteren ungelösten Konflikt bleibt die Übernahme gesperrt.

**Ein ausgetauschter Ausgabeordner bleibt fremd.** Wurde der Ordner vom Installer angelegt, melden die Statusabfragen in Quelle und neuer Runtime den Austausch mit `limited`. Ein fehlender Ordner führt zu `missing`. Im Test blieb der fremde Inhalt erhalten. Mit dem ursprünglichen Ordner wurde die Planung wieder möglich.

**Übergang vom Nachtstand.** Das alte Statusskript in der Runtime versteht den neuen Beleg erst nach dem Update. Bis dahin den Status mit der aktuellen Quelle prüfen. Die [vier Zusatzproben](../../.aios/belege/schritt-3/nacharbeit-mac/zusatzproben.txt) belegen den Wechsel vom vorherigen Stand, die Fortsetzung einer unterbrochenen Rücknahme mit beiden Python-Versionen im Wechsel und die Bindung eines abweichenden Clientordners.

**Durchgehende Probe mit Zusatzmodul.** Im [isolierten Mac-Profil](../../.aios/belege/schritt-3/nacharbeit-mac/ablauf.txt) gelang die Fortsetzung der Installation nach einem Prozessabbruch. Nach Aufnahme des Testmoduls `demo` blockierte eine lokale Änderung das Update. Erst nach gesonderter Aufbewahrung, Wiederherstellung und bestätigter Übernahme ging es weiter. Eine fremde Datei, die während eines zweiten Abbruchs am Ziel entstand, blockierte Fortsetzung, Übernahme und Rücknahme. Nachdem die Probe sie separat gesichert hatte, gelang die Rücknahme des Updates. Die Prüfsummen über 64 Kerneinträge stimmten vor dem Hinzufügen und nach der Entfernung des Moduls überein.

Die neue Probe mit zwei wiederhergestellten Dateien beendete den Prozess direkt vor und direkt nach dem atomaren Journaltausch. Vor dem Tausch blieb die alte Sperre bestehen. Danach galten beide Bestätigungen gemeinsam und die Rücknahme gelang. Eine spätere Änderung, ein fehlender oder ausgetauschter Zustandsordner bei der Bestätigung und beschädigte Nachweise stoppten die getesteten Vorgänge.

## Was die unabhängigen Prüfungen geändert haben

**Stand vor der Erweiterung der Skill-Felder.** Am Stand `366cb6a` bestanden [273 Tests je Python-Version](../../.aios/belege/schritt-3/nacharbeit-mac/tests.txt) und [115 und 114 Abbruchfälle](../../.aios/belege/schritt-3/nacharbeit-mac/matrizen.txt). Der [Bug-Scan](../../.aios/belege/schritt-3/nacharbeit-mac/bug-scan.md) und das getrennte [Code-Review](../../.aios/belege/schritt-3/nacharbeit-mac/code-review.md) ergaben nach den folgenden Korrekturen keinen neuen blockierenden Befund. Bei der [Schlussmessung um 12:49:16 Uhr](schritt-3/produktiv.md#nacharbeit-auf-dem-mac) wich nur die Claude-Pluginliste vom Stand zu Beginn der damaligen Nacharbeit ab. Der [Nachtvergleich](schritt-3/produktiv.md#erster-nachtlauf) mit vier beweglichen Abweichungen bleibt davon getrennt.

**Befund der ersten Mac-Prüfrunde.** Nach 264 bestandenen Tests je Python-Version meldete der unabhängige Bug-Scan ein Zeitfenster direkt vor dem Sperraufruf. Die [erste Prüfrunde](../../.aios/belege/schritt-3/nacharbeit-mac/pruefrunde-1.md) und die [Fehltests](../../.aios/belege/schritt-3/nacharbeit-mac/rot.txt) dokumentieren, wie der Installer dabei in einen fremden Ersatzordner schreiben konnte. Zwei zusätzliche Tests decken den Austausch unmittelbar beim Schreibzugriff und den Wechsel einer vorbereiteten Journaldatei ab. Die Übernahme prüft nun den geöffneten Ordner und benötigt die vorhandene Sperrdatei. Vor dem Tausch vergleicht sie die vorbereitete Journaldatei erneut.

**Befund der zweiten Mac-Prüfrunde.** Nach 266 bestandenen Tests je Python-Version stellte der [zweite Bug-Scan](../../.aios/belege/schritt-3/nacharbeit-mac/pruefrunde-2.md) einen möglichen Wechsel direkt beim Journaltausch fest. Vier Fehltests bestätigten ihn. Bei der Übernahme prüft der Installer jetzt auch die tatsächlich getauschten Objekte. Erkennt er genau ein erwartetes Gegenstück und bestätigt die erneute Kontrolle beide Objekte und Ordner, tauscht er einmal zurück und meldet den Konflikt. Bei einer weiteren erkannten Änderung stoppt er. Die fünf Gegenproben decken fremde Dateien, eine bytegleiche Ersatzdatei, eine Verknüpfung und einen weiteren Wechsel vor dem Rücktausch ab.

**Befund der dritten Mac-Prüfrunde.** Nach 271 bestandenen Tests je Python-Version wies der [dritte Bug-Scan](../../.aios/belege/schritt-3/nacharbeit-mac/pruefrunde-3.md) auf eine Verschiebung des geöffneten Sicherungsordners hin. Die Übernahme prüft den Pfad deshalb vor der Dateianlage und zusammen mit der geöffneten Datei nochmals vor dem Schreiben. Beim erkannten Wechsel während der Anlage blieb im verschobenen Original nur eine leere private Datei zurück. Der fremde Ersatzordner blieb unberührt. Ein automatisches Löschen unter dem inzwischen austauschbaren Namen könnte eine fremde Datei treffen. Ordner und Namen während des Vorgangs an ihrem Platz lassen.

Vom ersten Vergleich um 11:30 Uhr bis zum Abschluss der vierten Mac-Testrunde vergingen rund 76 Minuten. Die beiden vollständigen Läufe des korrigierten Stands überlappten sich. Python 3.13.16 benötigte 600,580 Sekunden und Python 3.9.6 benötigte 748,247 Sekunden. Die [einzelnen Tests](../../.aios/belege/schritt-3/nacharbeit-mac/tests.tsv) enthalten alle 253 früheren Fälle und 20 neue. Die [192 geprüften Dateien](../../.aios/belege/schritt-3/nacharbeit-mac/pruefstand.tsv) stimmten vor und nach den Läufen in Inhalt und Rechten überein. Verbrauch und Kosten für Codex sind nicht verlässlich messbar.

## Ergebnisse des Nachtlaufs und der ersten Gegenproben

**Normalfall.** Der Kern lässt sich auf Deutsch und Englisch installieren. Ein Testmodul lässt sich hinzufügen, aktualisieren und einzeln entfernen. Die [durchgehende Probe](../../.aios/belege/schritt-3/ablauf.txt) ergab vor und nach dem Zusatzmodul denselben Hash für den Kern. Profil, Projekte, Ausgaben und ein fremder Skill blieben erhalten.

- **Abbruch.** Nach einem harten Prozessende unmittelbar nach dem Schreiben der ersten Clientregel setzte ein neuer Prozess die Installation fort. Die bereits veröffentlichte Regel blieb dasselbe Dateiobjekt.
- **Abbruchmatrix.** Im kleinen Testpaket gelangen Fortsetzung und anschließende Rücknahme an [allen 115 überprüften Stellen](../../.aios/belege/schritt-3/abbruchmatrix.txt). Geprüft wurden 46 exklusive Verschiebungen der Installation, 23 des Updates und 46 der Deinstallation. Eine [separate Handprobe](../../.aios/belege/schritt-3/zweitmeinung.md#wechsel-der-python-version) bestätigte den Wechsel zwischen Python 3.9 und 3.13 nach dem Abbruch in beiden Richtungen.
- **Fremde Änderung.** Nach der Sicherung einer Skill-Verknüpfung blockierte eine neu am Ziel angelegte fremde Datei beide Richtungen. Der [Einzeltest](../../tests/test_recovery.py#L92) entfernte seine künstliche Datei erst nach beiden Kontrollen selbst. In der [Gegenprobe am Morgen](../../.aios/belege/schritt-3/gegenproben-morgen.txt) bewahrte der Test die Datei separat auf. Danach stellte die Rücknahme die ursprüngliche Verknüpfung wieder her.
- **Rücknahme.** In der durchgehenden Probe stimmten Runtime und Register wieder mit dem Ausgangszustand überein. Auch bei den [114 gesonderten Abbrüchen während der Rücknahme](../../.aios/belege/schritt-3/ruecknahmematrix.txt) setzte der neue Prozess die Rücknahme jeweils in Rückwärtsrichtung fort. Das waren 45 Fälle bei der Rücknahme einer Installation, 23 bei einem Update und 46 bei der Deinstallation.
- **Alte Installation.** Ein abweichender früherer Verweis blockierte das Update. Mit dem ursprünglichen Link gelangen der Wechsel von `0.2.0-dev` und die Rücknahme für beide Sprachfassungen. Eine abgeschlossene frühere Deinstallation mit leerer Runtime erlaubte nach Sicherung die Neuinstallation. Widersprüchliche Belege und nicht leere Ziele blieben gesperrt.
- **Produktive Ablage.** Alle 319 festen Einträge sind unverändert. Von den ursprünglich 577 beweglichen Einträgen wichen vier ab. Die Claude-Pluginliste hatte einen anderen Hash. Bei `~/.codex/config.toml` änderte sich die Zeitangabe, Größe und Rechte blieben gleich. Für diese Datei wurden ausschließlich Metadaten erfasst. Außerdem fehlten zwei SQLite-Begleitdateien von Codex, für die das Skript nur Namen und Typ erfasst. Der Vergleich belegt weder die Ursache noch den Inhalt der Konfiguration oder der Datenbank. Der [Hash-Vergleich](schritt-3/produktiv.md) trennt diese Beobachtungen von den bereits vor Beginn vorhandenen Unterschieden.
- **Zurückgestellt.** Axel hat die Korrektur der [Betriebssperre](#betriebssperre) am 12.12.2026 zurückgestellt. Pro Testprofil nur einen schreibenden Vorgang gleichzeitig ausführen und `betrieb.lock` währenddessen unverändert lassen.
- **Gegenprobe am Morgen.** Alle [19 Tests der elf gezielten Aufrufe](../../.aios/belege/schritt-3/zweitmeinung.md#eigene-gegenprüfung-am-12122026) bestanden erneut. Vor und nach jedem Prüfblock stimmten die 896 erfassten Einträge überein. Für 14 Dateien mit Zugangsdaten umfasst das ausschließlich Metadaten. [Zwischen zwei Prüfblöcken](../../.aios/belege/schritt-3/zweitmeinung.md#vergleich-zu-den-ergänzenden-proben) änderte sich die Claude-Pluginliste. Die Ursache bleibt offen.
- **Code-Review durch Anthropic.** Der Prüfer empfahl eine Abnahme für isolierte Testprofile unter Auflagen. Die Hauptsession bestätigte zwei [Einschränkungen des Modulvertrags](../../.aios/belege/schritt-3/zweitmeinung.md#code-review-und-aussagekraft-des-berichts). Ein fehlender Variablenname sperrt die Installation, ein leerer Wert reicht aus. Ein mehrzeiliges Feld im Kopf einer `SKILL.md` konnte damals die Installation des ganzen Moduls verhindern. Diesen Punkt behandelt die [Nacharbeit für die Skill-Kopfzeilen](#nacharbeit-für-die-skill-kopfzeilen).
- **Zum Zeitpunkt der Zweitmeinung** waren die Betriebssystemvorgabe und die Abnahme noch offen. Die [späteren Entscheidungen](#grenzen-und-entscheidungen-für-den-morgen) sehen vorerst kein Betriebssystemfeld vor. Die Agentenzuordnung blieb bis nach der Abnahme offen.

## Aufwand und Prüfstand vor der Nacharbeit

In der Nacht liefen die identischen 253 Tests in getrennten Testprofilen unter macOS vollständig und ohne Auslassungen. Python 3.13.16 benötigte 439,821 Sekunden, Python 3.9.6 benötigte 540,752 Sekunden. Die Laufzeiten überlappen sich. Der [Ergebnisbeleg](../../.aios/belege/schritt-3/tests.txt) verweist auf die [einzelnen Tests](../../.aios/belege/schritt-3/tests.tsv) und die [SHA-256-Liste](../../.aios/belege/schritt-3/pruefstand.tsv). Dieselben Prüfungen liefen mit denselben Quellbytes. Die [Fehler und Nacharbeit](../../.aios/belege/schritt-3/korrekturen.md) sind getrennt dokumentiert.

Der erste Git-Abgleich begann gegen 00:13 Uhr Berliner Zeit. Die Aufnahme der produktiven Ablage vor der ersten Änderung stammt von 00:16:39 Uhr. Bis zur Zusammenstellung der lokalen Prüfbelege um 02:25 Uhr vergingen rund 132 Minuten einschließlich der Rückfragen und Nacharbeit. Für die Codex-Sitzung und die Prüfer liegen keine verlässlichen Verbrauchs- oder Kostenangaben vor.

Am Morgen folgten zwei gesondert freigegebene, parallel laufende Leseprüfungen durch Anthropic mit Claude Opus 5.5, hohem Denkaufwand und ohne Fast Mode. Der Bug-Scan dauerte rund sieben Minuten, das Code-Review rund sechs Minuten. Der tatsächliche Verbrauch und ein abgerechneter Betrag sind aus den vorliegenden Laufdaten nicht ersichtlich. Die [Ergebnisse und Gegenproben](../../.aios/belege/schritt-3/zweitmeinung.md) beziehen sich auf `1509615`. Der Nachtrag `eed9da2` änderte nur Berichte, Belege und Arbeitsstand. Die nachfolgenden Codeänderungen wurden ausschließlich mit Codex bearbeitet und geprüft.

Den abschließenden [Bug-Scan des Nachtlaufs](../../.aios/belege/schritt-3/bug-scan.md) und das getrennte [Code-Review](../../.aios/belege/schritt-3/code-review.md) führten zwei neue Codex-Prüfer am selben Stand aus. Sie prüften lesend und unabhängig voneinander. Die Berichte nennen ihre Befunde und Prüfgrenzen. Beide Prüfer fanden keinen neuen belegten blockierenden oder wichtigen Fehler. Die bekannte Lücke bei einem Austausch der Sperrdatei ist davon ausgenommen. Die Hauptsession hat die damaligen Tests mit dem nächtlichen Dateistand abgeglichen. Der lokale Scan mit `gitleaks --redact` meldete im Kern-Arbeitsbaum, in den 41 vom Ausgangscommit erreichbaren Commits des Kerns und im übernommenen Archiv keinen Treffer. Das ist keine Garantie für die Abwesenheit sensibler Inhalte.

## Bei Bedarf nachstellen

Im Wurzelordner des vollständigen Kern-Checkouts mit Python ab 3.9, Git und tar arbeiten. Die [Testumgebung](schritt-3/testprofil.sh) braucht die beiden alten Commits `48dc0d0` und `e9c9133` lokal. Fehlt einer in der lokalen Historie, stoppt der Aufruf vor dem ersten Test. Auf macOS sperrt die Testumgebung externe Schreibzugriffe und das Netz. Unter Linux ist ein isolierter Container erforderlich. Keine persönlichen Konfigurationen oder Schlüssel verwenden.

Die ersten beiden Befehle starten die vollständige Suite mit dem Standard-Python und mit dem System-Python des geprüften Mac. Der dritte Aufruf prüft gezielt die Skill-Köpfe. Danach folgen die Fälle zu Ordnerstatus, Übernahme und Rücknahme, elf weitere gezielte Aufrufe und zwei gesonderte Abbruchmatrizen. Die Zusatzproben zum Wechsel der Python-Version und zu den Vertragsgrenzen sind im [Morgenbericht](../../.aios/belege/schritt-3/zweitmeinung.md) beschrieben. Die [vier Handproben zur Nacharbeit](../../.aios/belege/schritt-3/nacharbeit-mac/zusatzproben.txt) sind ebenfalls separat dokumentiert. Auch die [durchgehende Probe mit zwei Abbrüchen](../../.aios/belege/schritt-3/nacharbeit-mac/ablauf.txt) ist gesondert beschrieben. Die folgenden Befehle führen die Handproben nicht aus.

```sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
PATH=/usr/bin:/bin:/usr/sbin:/sbin sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh test_skill_frontmatter
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh test_restored_files
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh hard_exit_after_publication
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh foreign_file_after_capture
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh interrupted_update
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh real_legacy_uninstall
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh ProjectBoundary
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh verified_bytes
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh setup_blocks_indirect
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh contribution_change
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh provider_install_and_removal
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh same_incomplete
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh test_staging
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --abbruchmatrix
sh pruefungen/umbau-aios-coding/schritt-3/testprofil.sh --ruecknahmematrix
```

Erwartet wird jeweils `OK` mit mindestens einem ausgeführten Test. Die optionale [Abbruchmatrix](../../tests/abbruchmatrix.py) zählt die tatsächlich ausgeführten exklusiven Verschiebungen in einem kleinen Testpaket. Pro Position erzeugt sie ein neues Profil, beendet den ausführenden Prozess unmittelbar nach der Verschiebung, prüft die Fortsetzung und vergleicht nach Rücknahme Dateien, Rechte, Linkziele, Objektkennungen und Register mit dem Ausgangszustand. Mit `--ruecknahmematrix` beginnt der Versuch nach einem vollständig ausgeführten Vorgang und unterbricht die anschließende Rücknahme. Eine einfache Fortsetzung muss dann den Rückweg beibehalten, den Status `rolled_back` erreichen und denselben Vergleich mit dem ursprünglichen Stand bestehen. Der Abbruch mit Rückgabewert 73 ist Teil der Testanordnung. Bei einem Konflikt muss der aufgerufene Installer mit 1 stoppen und der Test den unveränderten Stand bestätigen. Für den normalen Betrieb im isolierten Profil enthält die [Anleitung](../../docs/installer.md) Vorschau, Bestätigung, Status, Sicherung und Rücknahme mit einem vollständigen kleinen Modulbeispiel. Ein weiterer Versuch durch Axel ist für den Nachweis der Dateifunktionen nicht erforderlich.

Die beiden Matrizen prüfen das kleine [Kern-Testpaket](../../tests/module_fixture.py#L10). Ihr [Vergleich](../../tests/abbruchmatrix.py#L43) erfasst reguläre Dateien und Links einschließlich Register. Verzeichnisse selbst und die übrigen technischen Belege sind ausgenommen. Die Fallzahlen beziehen sich ausschließlich auf die gezählten exklusiven Verschiebungen. Zusatzmodule, Teilentfernung, Erweiterungen, Aktivierungen und vorbereitende Schreibvorgänge sind damit nicht systematisch abgedeckt.

Am Morgen gelangen [fünf zusätzliche Abbrüche beim ersten Austausch eines vorhandenen Journals](../../.aios/belege/schritt-3/zweitmeinung.md#zusätzliche-abbrüche-beim-journaltausch) mit Fortsetzung in der vorgesehenen Richtung und Rücknahme. Der Fall eines weiterlaufenden Einrichtungsprozesses nach Abbruch des Elternprozesses ist offen.

### Linux-Vergleich nach der Abnahme

Am 12.12.2026 konnte OpenBot in seinem eigenen Container die geforderte Isolation nicht herstellen. Auf dem VPS lief der abgenommene Stand `38fa7cd6f6bcc96c28e09aad004b1e3ee5dc68c1` anschließend in einem gesonderten Linux-Container mit Python 3.13.18. Die Tests liefen ohne Netz, ohne produktive Verzeichnisse, ohne Zugangsdaten und ohne Zugriff auf den Containerdienst.

Im ersten Lauf bestanden die 115 Abbruchfälle mit Wiederaufnahme und die 114 Abbrüche während der Rücknahme. Das [Testskript](schritt-3/testprofil.sh) meldete auch für die reguläre Suite Exitcode 0. Die gemeinsame Auswertung von Testbericht und Vorschautexten blieb jedoch uneindeutig. Die erste Rohausgabe liegt nicht vor. Die Wiederholung mit getrennten Ausgaben bestätigte genau die [292 Testnamen vom Mac](../../.aios/belege/schritt-3/skill-kopfzeilen/tests.tsv) ohne Auslassungen. Alle sechs Vergleiche mit der [Liste der 194 Dateien](../../.aios/belege/schritt-3/skill-kopfzeilen/pruefstand.tsv) ergaben denselben Inhalt und Dateimodus. Alle Testcontainer wurden entfernt.

Zum Nachstellen den Branch `umbau/aios-coding` mit vollständiger Git-Historie holen, den genannten Commit auschecken und seine Kennung vor und nach dem Test prüfen. Die alten Stände `48dc0d0` und `e9c9133` müssen lokal verfügbar sein. Der Container muss vor dem Aufruf des Testskripts isoliert sein. Darin die Suite ohne Filter und beide Matrizen wie oben ausführen.

### Agentenzuordnung nach der Abnahme

Axel hat am 12.12.2026 drei Entscheidungen für den unabhängigen Prüfer von AIOS Coding getroffen.

1. Name, Beschreibung und knappe Grundanweisungen sind in beiden Clients gleich. Der Anweisungstext steht bei Claude Code im Markdown-Rumpf, bei Codex in `developer_instructions`. Die fachlichen Prüffragen bleiben in den jeweiligen Skills.
2. In Claude Code übernimmt der Prüfer das Modell der Hauptsession.
3. In Codex übernimmt er Modell und Denkaufwand der Hauptsession.

Die Auswahl bleibt damit unabhängig von festen Modellnamen. Im geprüften Stand sind die Zuordnungstabellen für [Claude Code](../../scripts/mapping/claude-code.json) und [Codex](../../scripts/mapping/codex.json) noch leer. Der [Formattest](../../tests/test_module_selection.py) verwendet Testdaten. Die tatsächliche Übernahme der Einstellungen muss in beiden Clients geprüft werden.

Eine optionale Gegenprüfung durch eine andere Modellfamilie oder einen anderen Anbieter ist für die Zeit nach dem AIOS-Umbau vorgemerkt. Eine weitere Übermittlung an Anthropic ist nicht freigegeben.

## Umfang und technische Entscheidungen

Maßgeblich sind [PRD, Abschnitt 14](../../docs/PRD.md#erster-nachtlauf-für-schritt-3), [Zielstruktur, Abschnitt 8](../../docs/zielstruktur.md#8-eingaben-für-schritt-3), [Plan](../../.aios/PLAN.md) und [Contract](../../.aios/contracts/schritt-3.md). Ausgangsstand war `48dc0d002724b85aee7cb9f2d4af82353fd9ef47` auf `umbau/aios-coding`. Die lokale Vorarbeit an PRD, Plan und Notizen ist im Stand enthalten. Axels Freigabezeile vom 12.12.2026 blieb bytegleich. Die einzige Änderung am vorgefundenen PRD betrifft den Pfad zur Projektvorlage in Abschnitt 8.

| Arbeitsbereich | Ergebnis | Prüfung |
| --- | --- | --- |
| REQ-01 | [Kern](../../module/kern/modul.json) unter `module/kern`, Version `0.3.0-dev` aus dem Vertrag. Je 20 Skills. Sprache und Herkunft je Modul im Manifest. | [Kernvertrag](../../tests/test_core_contract.py), [Bau](../../tests/test_build_package.py) |
| REQ-02 | [Vollständiges Schema](../../scripts/mapping/modul.schema.json), getrennte Zuordnungen für Hosts und Clients, [Fähigkeiten](../../module/kern/capabilities.json), Abhängigkeiten, Sprachabgleich, Lizenzen, strukturierte Skill-Felder und Kontextgrenzen. | [Auswahl und Grenzfälle](../../tests/test_module_selection.py), [Kopfzeilen und Zeichenzählung](../../tests/test_skill_frontmatter.py) |
| REQ-03 | Der Kern und jedes weitere Modul haben in der Runtime einen eigenen Ordner `modules/<id>`. Das Register weist Pfade und Aufrufnamen zu. Beide Clients erhalten die Skills einschließlich ihrer Metadaten bytegleich. Die [Agentenzuordnung](#agentenzuordnung-nach-der-abnahme) ist entschieden, die Formate sind nur mit Testdaten belegt. | [Installation und Vorschau](../../tests/test_module_lifecycle.py), [Skill-Update und Entfernung](../../tests/test_skill_frontmatter.py), [Agentenformate](../../tests/test_module_selection.py) |
| REQ-04 | Nur eigene, unveränderte oder nach Wiederherstellung ausdrücklich bestätigte Ziele wechseln. Der Status erkennt ersetzte verwaltete Ordner. Abweichende Clientordner dürfen weder Programmier- noch Kundenprojekte berühren. | [Altstand 0.1.7](../../tests/test_update_compatibility.py), [Altstand 0.2.0](../../tests/test_legacy020.py), [Eigentum](../../tests/test_package_inventory.py), [Ordner und Übernahme](../../tests/test_restored_files.py) |
| REQ-05 | Entfernung anhand des geprüften Registers funktioniert auch bei nicht erreichbarer Zusatzquelle. Ein neuer, geänderter oder entfallender Beitrag hebt die Freigaben des beitragenden Moduls auf. Die Rücknahme stellt sie wieder her. Einrichtung und Aktivierungen sind einzeln bestätigt. | [Modullebenslauf](../../tests/test_module_lifecycle.py), [Erweiterungen und Einrichtung](../../tests/test_module_selection.py) |
| REQ-06, REQ-07 | Das [Journal](../../scripts/transaction.py) bindet vor dem ersten Eingriff alte und neue Objekte. [Ordner](../../scripts/directory_moves.py) werden ebenfalls vorab vorbereitet. Ein Prozesswechsel braucht keinen alten Gesprächsstand oder unveränderte Quellen. | [Harte Abbrüche, Rücknahme und fremde Änderungen](../../tests/test_recovery.py), [gleichzeitige Eingriffe](../../tests/test_package_inventory.py), [Übernahme vor und nach dem Journaltausch](../../tests/test_restored_files.py) |
| REQ-08 | Vorhandene Profildaten und die frühere Installationshistorie bleiben erhalten. Die fünf bestätigten Altfehler sind im [Korrekturprotokoll](../../.aios/belege/schritt-3/korrekturen.md) beschrieben. | [Deinstallation und erneute Installation](../../tests/test_legacy020.py), [Profiltransfer](../../tests/test_profile_transfer.py) |
| REQ-09 | Die in Schritt 2 erfassten Firmenbezüge sind in beiden Sprachen neutralisiert. Das persönliche Protokoll und drei Inventardateien sind privat archiviert. | [Quellenprüfung](../../tests/test_core_contract.py), [Archivvergleich](../../.aios/belege/schritt-3/archiv.txt) |

**Kern und Archiv.** Die sechs Konnektor-Skills unterscheiden fehlende optionale Verbindungen von einer zwingend benötigten Quelle. Für die Nachrichtensuche gibt es die [deutsche](../../module/kern/de/referenzen/nachrichtensuche.md) und [englische](../../module/kern/en/references/message-search.md) Referenz. Der neutrale PR-Review verwendet die vier festgelegten Stufen. Die bedingte Zeiterfassung läuft über `extensions/kern/timetracking/`. Der Renderer verlangt eine ausdrücklich gewählte Farbpalette. Die beiden Kurzfassungen von Humanizer enthalten die unveränderte MIT-Lizenz. Stand und Herkunft sind im Kernvertrag belegt.

Das private Ziel liegt auf `umbau/verteilung` in `aios-privat` unter `archiv/kern-48dc0d0/`. Ausgangspunkt dort war `6c4d0090ad1859b1ba79cbde158e3c99f9cb49b0`. Alle vier Übernahmen mit zusammen 87.075 Bytes sind bytegleich. Die deutsche README enthält die 19 bisherigen Skillzeilen unverändert und eine zusätzliche Zeile für Humanizer. Für den privaten Commit hat Axel nur das Archiv mit Herkunftsliste und die zugehörigen Arbeitsnotizen erlaubt. Der Archiv-Commit bleibt lokal. Die Freigabe für den anschließenden Push gilt hier nur für den Umbau-Branch des Kern-Repos. Frühere öffentliche Commits werden durch diesen Umzug nicht verändert.

## Abweichungen und Ausnahmen

Der Lauf bleibt bei Schritt 3. Axel hat zwei eng begrenzte Ausnahmen ausdrücklich bestätigt. Seine vorhandene Freigabezeile gilt in der persönlichen Satzform. Im privaten Repo ist zusätzlich zum Kern-Commit ausschließlich der lokale Archiv-Commit mit der Herkunftsliste und den beiden Arbeitsdateien erlaubt. Weder Freigabe noch PRD-Regeln wurden durch den Agenten umformuliert. Der in Abschnitt 8 aktualisierte Pfad war gesondert erlaubt. Die Agentenzuordnung bleibt absichtlich unbesetzt. Für die spätere native Funktionsprüfung reicht der synthetische Test allein nicht aus.

Die fünf bestätigten Altfehler betreffen Neuinstallation, Python 3.9, Projektwurzeln, Profiltransfer und Bereinigung. Frühere Journalstände und ungeklärte Arbeitsverzeichnisse können zusätzlichen Speicher belegen. Bei einem Konflikt nichts unter dem betreffenden Namen automatisch entfernen. [Sicherung und Rückweg](../../docs/installer.md#abbruch-konflikt-und-rücknahme) und [Grenzen des separaten Profiltransfers](../../docs/profiltransfer.md) sind dokumentiert.

Eine gesonderte Kontrollprobe mit einer künstlichen Datei außerhalb des Testordners bestätigte, dass macOS einen Schreibzugriff des Testprozesses dort verweigert. Für Vorher und Nachher gilt der [genaue Umfang der Messung](schritt-3/produktiv.md). Bei der produktiven Codex-Konfiguration ist ausschließlich eine neue Änderungszeit belegt. Axel hat diese Messgrenze für Testprofile akzeptiert. Die Ursache bleibt offen.

## Grenzen und Entscheidungen für den Morgen

Axel hat am 12.12.2026 alle fünf Rückfragen beantwortet und nach der Nacharbeit am selben Tag Schritt 3 für isolierte Mac-Testprofile abgenommen.

| Thema | Entscheidung | Folge |
| --- | --- | --- |
| [Produktivvergleich](schritt-3/produktiv.md) | Die dokumentierten Messgrenzen sind für isolierte Testprofile akzeptiert. | Die beobachteten Abweichungen bleiben mit offener Ursache dokumentiert. Keine Aussage über die vollständige Unverändertheit aller produktiven Dateien. |
| Agenten | Bei der Abnahme noch offen, anschließend [von Axel entschieden](#agentenzuordnung-nach-der-abnahme). | Der Formattest belegt die Erzeugung und den unveränderten Text mit Testdaten. Bis zur Umsetzung der Zuordnung sperrt der Installer weiterhin Module mit echten Agenten. |
| Betriebssystem | Der Installer prüft die vom Modul benannten Werkzeuge über die zentrale Hostzuordnung. Vorerst kein zusätzliches Betriebssystemfeld. | Ein auf beiden Systemen verfügbares Werkzeug erfordert keine Bindung an einen bestimmten Host. |
| [Umgebungsvariablen](../../.aios/belege/schritt-3/zweitmeinung.md#umgebungsvariablen) | Für Schritt 3 bleibt die Sperre bei fehlendem Variablennamen bestehen. Bei reinen Laufzeitvoraussetzungen soll die Installation künftig warnen und erst die betroffene Nutzung blockieren. | Heute blockiert ein fehlender Name bereits die Vorschau. Ein leerer Wert genügt und belegt keinen Zugang. Das Setup erhält die Testvariable nicht. Keine echten Schlüssel verwenden. |
| [Kopfzeilen von Skills](#nacharbeit-für-die-skill-kopfzeilen) | Mehrzeilige und strukturierte Felder vor der Abnahme unterstützen und prüfen. | Der Installer prüft [die unterstützten Schreibweisen](../../docs/installer.md#kopfzeilen-von-skills), lässt die Quelldatei unverändert und hält die Einzeilenregel für Agenten getrennt. |

Weitere bereits bekannte Grenzen bleiben bestehen.

| Thema | Verhalten | Empfehlung |
| --- | --- | --- |
| [Dateien und Ordner](../../.aios/belege/schritt-3/zweitmeinung.md#wenn-der-originalinhalt-wiederhergestellt-ist) | Axel hat die ausdrückliche Übernahme bytegleicher Dateien nach Abschluss und die Korrektur der Ordneranzeige bestätigt. Ersatzordner lassen sich nicht übernehmen. | Vor der Bestätigung Pfad und Herkunft prüfen. Bei offenem Vorgang das unveränderte Ausgangsobjekt erhalten. |
| [Weitere Befunde](../../.aios/belege/schritt-3/zweitmeinung.md#weitere-aussagen-des-bug-scans) | Eine neue Codex-Override-Datei blockierte Update und Deinstallation. Die Rücknahme der Installation gelang. Nach einer Deinstallation sperrten eine andere Clientauswahl oder ein anderer Ausgabepfad die Neuinstallation. Ein gescheiterter separater Profilimport konnte die bisherigen Rechte auf `0600` einschränken. | Die ursprünglichen Bindungen im Testprofil beibehalten, fremde Dateien schützen und nach einem gescheiterten Profiltransfer die Rechte mitprüfen. |

Beim Mac-Lauf wurden die Zuordnungen für macOS und Linux mit Testdaten geprüft. Der lokale Docker-Zugang antwortete beim Abruf der vorhandenen Images nicht rechtzeitig. Der spätere [Linux-Vergleich auf dem VPS](#linux-vergleich-nach-der-abnahme) gilt für den abgenommenen Installer. Für Schritt 6 bleiben der Linux-Test am dann aktuellen Stand und die native Clientabnahme vorgesehen. Für Schritt 3 sind nur Dateioperationen, Testeinrichtungen und Freigabezustände nachgewiesen. Weder echte Jobs noch Hooks, MCP-Server oder Modelle wurden durch den Installer gestartet.

Der bestätigte Einrichtungsbefehl startet direkt benannte Skripte mit den geprüften Bytes. Eine indirekte Python-Einrichtung über `-m` bleibt gesperrt, weil der spätere Import eine zwischenzeitlich ausgetauschte Datei auswählen könnte. Die [Anleitung](../../docs/installer.md#clients-und-freigaben) beschreibt die unterstützten Varianten.

Die Rücknahme gilt für die letzte Operation, ihre verwalteten Dateien und das Register. Sie setzt ein gemeinsames Dateisystem mit den benötigten atomaren Umbenennungen voraus. Sicherungen bleiben erhalten. Die Wiederaufnahme ist nach einem Prozessabbruch geprüft. Eine beliebige externe Nebenwirkung eines freigegebenen Einrichtungsbefehls oder ein Ausfall des Datenträgers ist davon nicht abgedeckt.

Die ergänzende statische Prüfung `ruff check --isolated --no-cache --select F,E9 scripts tests` meldete einen ungenutzten Import `copy` in `tests/test_check_register.py:1`. Die Datei ist gegenüber `48dc0d0` unverändert. Ohne diese Datei ergab dieselbe Prüfung keinen Befund. Dieser Hinweis war außerhalb des beauftragten Umbaus und blieb offen.

### Betriebssperre

Axel hat am 12.12.2026 nach der Übergabe entschieden, den Befund zu REQ-07 festzuhalten und die Korrektur zurückzustellen. Die [Dateisperre](../../scripts/package_inventory.py#L397) gilt für das geöffnete Dateiobjekt. Wird `betrieb.lock` während des Vorgangs ausgetauscht, kann ein zweiter Prozess die Ersatzdatei sperren. Die [Gegenprobe](../../.aios/belege/schritt-3/rot-pruefrunde-2.txt) belegt die gleichzeitige Sperrvergabe bereits in `48dc0d0`. Ein Verlust von Nutzdaten ist nicht belegt.

Die vorgeschlagene zusätzliche Sperre des geöffneten Zustandsverzeichnisses blockierte in einer separaten Probe den zweiten Zugriff. Sie wurde nicht eingebaut. Die Übernahme prüft die Identität des Zustandsordners beim Öffnen und verwendet die dort vorhandene Dateisperre. Das verhindert keine zweite Sperrvergabe, wenn jemand den Namen der Datei austauscht. Die früheren Prüfberichte geben den Stand vor Axels Entscheidung wieder.

## Freigabe und Rückfallweg

Ein fehlgeschlagener Testlauf sperrt den lokalen Commit und die Übergabe als geprüften Stand. Für einen späteren Merge müssen die relevanten Prüfungen am dann aktuellen Stand grün sein. Der Nachtlauf endete lokal. Nach der Nacharbeit ist ausschließlich ein normaler Push des geprüften Stands auf `origin/umbau/aios-coding` im öffentlichen Kern-Repo beauftragt. Kein Push auf `main`, kein Pull Request, keine Änderung an Branchregeln und kein Push des privaten Archivs.

Bei einem Fehler im Testprofil zählt der letzte gesicherte Vorgang. Zuerst `recover.py --rollback` mit den ursprünglichen Profiloptionen ohne `--apply` ansehen. Nur einen konfliktfreien, geprüften Plan ausdrücklich bestätigen. Danach Register und Dateien mit dem vorherigen Stand abgleichen. Eine produktive Installation wurde nicht umgeschaltet. Dort ist kein Rückbau beauftragt.

## Was als Nächstes ansteht

Axels [Freigabe für Schritt 4](../../docs/PRD.md#abschluss-von-schritt-3-und-freigabe-für-schritt-4) ist im PRD dokumentiert. Der [Startauftrag](schritt-4-startprompt.md) ist für eine neue Codex-Hauptsession mit GPT-6.3 Astra und `Persistent` vorgesehen. Sie prüft Axels persönliche Freigabezeile im Plan und wartet nach ihrer Startmeldung auf die separate Startbestätigung. Ab Schritt 4 gilt die [neue Rollenverteilung](../../docs/PRD.md#modelle-und-sessions-während-des-umbaus) ausschließlich mit Codex.

Die nächste Session beginnt mit dem lesenden Abgleich von Git-Stand, PRD, Plan, Notizen, dieser Übergabe und der [Zweitmeinung](../../.aios/belege/schritt-3/zweitmeinung.md). Sie berücksichtigt die [entschiedene Agentenzuordnung](#agentenzuordnung-nach-der-abnahme) und die sieben [Punkte aus der zehnten Prüfung](../../docs/coding-ablage.md#aus-der-zehnten-prüfung-durch-codex). Nach jeder weiteren Codeänderung an Schritt 3 sind die Tests und beide vollständigen Codex-Prüfungen mit frischen Prüfern zu wiederholen. Die Freigabe für Anthropic war auf die beiden abgeschlossenen Prüfungen begrenzt.
