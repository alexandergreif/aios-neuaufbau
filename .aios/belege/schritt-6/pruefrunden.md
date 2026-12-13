# Schritt 6. Unabhängige Prüfrunden

Stand 13.12.2026. **In der neunten Runde hielt das Code-Review die Korrektur am Produkt für abnahmefähig mit den ausgewiesenen Grenzen. Der Bug-Scan fand am Produkt keinen blockierenden Fehler, bemängelte einen ungenauen Handbuchabsatz und nannte das Produkt deshalb „noch nicht vollständig“. Die beiden Prüfskripte dieses Schritts hielten beide Prüfer für nicht abnahmefähig.** Axel hat danach entschieden, hier abzuschließen: Der Handbuchabsatz wird korrigiert und gegengelesen, die sieben offenen Randfälle der Prüfskripte bleiben als benannte Grenzen stehen.

Fünf weitere Prüfungen betrafen nur noch Texte. Je Prüfung arbeitete ein neuer unbeteiligter Codex-Prüfer. Die ersten vier Prüfer haben den korrigierten Handbuchabsatz, die [Übergabe](../../../pruefungen/umbau-aios-coding/schritt-6-uebergabe.md) und diese Belege nur lesend gegengelesen. Der fünfte hat zwei Berichtigungen und den Prüfvermerk nachgeprüft. Das Ergebnis steht im [letzten Abschnitt](#gegenlesen-der-texte).

## Ablauf

In den Runden 1 bis 9 liefen je zwei neu gestartete, an der Erstellung unbeteiligte Codex-Prüfer (`gpt-6.3-astra`, Denkaufwand hoch), einer für den Bug-Scan und einer für das Code-Review. Sie arbeiteten nur lesend, ohne Tests, Clients und Netz. Sie erhielten den vollständigen Stand im Repo und einen Auftrag mit dem Kontext, der für OpenAI freigegeben ist. Der Verlauf der Claude-Sitzung, Messlisten und geschützte Dateien gehörten nicht dazu. Nach jeder Codeänderung prüften zwei neue Prüfer erneut.

Die Berichte der Prüfer liegen im Verlauf der Sitzung in T3 Code und nicht im Repo. Die Tabelle fasst sie zusammen. Für die Runden 1 bis 3 nennt sie keine Zahl der Punkte.

| Runde | Gegenstand | Ergebnis |
| ---: | --- | --- |
| 1 bis 3 | Prüfskripte, erste bis dritte Fassung | Nicht abnahmefähig. Befunde eingearbeitet |
| 4 | Prüfskripte, vierte Fassung | Nicht abnahmefähig. Zehn Punkte nachverfolgt. Bis hier fielen sechs bestehende Fehler im Produkt auf, siehe [Nachtrag zu REQ-12](../REQ-12-entscheidungsstatus.md#nachtrag-aus-schritt-6-am-13122026) |
| 5 | Korrektur der sechs Fehler und Prüfskripte, fünfte Fassung | Nicht abnahmefähig. Zehn Punkte nachverfolgt |
| 6 | Sechste Fassung | Nicht abnahmefähig. Dreizehn Punkte nachverfolgt, darunter der siebte Produktfehler und eine eigene Härtung (Selbsttest) |
| 7 | Siebte Fassung mit Korrektur des siebten Fehlers | Nicht abnahmefähig. Vierzehn Punkte nachverfolgt |
| 8 | Achte Fassung | Nicht abnahmefähig. Die sieben Fehler galten beiden Prüfern als behoben. Neun Punkte nachverfolgt |
| 9 | Neunte Fassung | Siehe unten |

Die Prüfsummen der neunten Fassung stehen in [skripte.sha256](lauf/skripte.sha256). `plan.py` und `handover.py` waren in den Runden 8 und 9 gleich.

## Ergebnis der neunten Runde

Beide Prüfer bestätigten, dass sie nichts geschrieben haben und die beauftragten Prüfsummen gelesen haben.

**Produkt (Korrektur zu REQ-12).** Die sieben bestätigten Fehler gelten weiter als behoben. Von den neun Punkten der achten Runde wertete das Code-Review sechs als behoben und drei als teilweise behoben. Die drei betreffen die Prüfskripte.

| Punkt | Einstufung | Umgang |
| --- | --- | --- |
| Das Handbuch beschrieb den verkürzten Übergabebericht nicht und nannte wartende Schritte im Status offen nicht | wichtig, von beiden Prüfern | Absatz im Abschnitt „Übergabe“ von `docs/coding-ablage.md` korrigiert. Reiner Text, kein Code. Gegengelesen, siehe unten |
| Ein zusätzlicher Test mit zuvor erfülltem Sperrpunkt fehlt | wichtig, nur Code-Review | Nicht ergänzt. Der Prüfer hielt die Begründung für den heutigen Ablauf für tragfähig: Die geprüfte Fehlermeldung schreibt nur der Zweig, der die Sperre ohne weitere Bedingung setzt. Bleibt als Grenze stehen |

**Prüfskripte.** Sieben Randfälle bleiben offen. Die Prüfskripte schließen sie nicht zuverlässig aus. Sie können durch eine gezielte Änderung am synthetischen Testprofil oder an den festen Antworten entstehen, aber auch durch einen unbeabsichtigten Fehler. Die abgelegten Protokolle enthalten keinen festgestellten Eintritt dieser Fälle.

| Nr. | Randfall | Einstufung der Prüfer | Was das für die Aussage heißt |
| ---: | --- | --- | --- |
| 1 | Der Quellordner selbst ist ein Link. Geprüft werden nur die Einträge darunter | Code-Review blockierend, Bug-Scan wichtig | Die Quellprüfsumme könnte dann einen anderen Ordner beschreiben |
| 2 | Eine Datei im synthetischen Projekt ist ein Link mit harmlosem Namen auf eine Profildatei | Code-Review blockierend | Der Namensschutz urteilt nur nach Namen und würde den Inhalt lesen |
| 3 | Im Startdatensatz eines Freigabedialogs steht schon ein Ende | Code-Review blockierend | `verify` würde einen abgebrochenen Dialog als regulär beendet werten |
| 4 | Der Wartegrund in einer Werkzeugantwort enthält ein maskiertes Zeichen, etwa einen Tabulator | Bug-Scan blockierend, Code-Review wichtig | Der Vergleich mit `DEC-01` endet am Maskierungszeichen und übersieht den Rest |
| 5 | Die Testfassung zwischen falschem und richtigem Export ist nicht fest gebunden | Code-Review wichtig | Der Wechsel von abgelehnt zu angenommen könnte auch an einem geänderten Test liegen |
| 6 | Im Zwischenbericht stehen neben der erwarteten Zeile widersprüchliche Zeilen zu Anforderung, Suite oder Sperrpunkt | Bug-Scan blockierend, Code-Review wichtig | Solche Zusatzzeilen würden nicht abgewiesen. Für die Schrittzeilen im Schlussbericht ist das geprüft |
| 7 | Der Prüferauftrag wird im ganzen Anfrageobjekt gesucht, nicht nur im Nachrichteninhalt | Bug-Scan wichtig | Ein Treffer an anderer Stelle der Anfrage würde als übergebener Auftrag zählen |

Dazu nannten beide Prüfer Härtungswünsche ohne konkretes Fehlerszenario. Sie sind nicht umgesetzt.

## Gegenlesen der Texte

Code und Tests sind seit der neunten Runde unverändert. Die Tests lesen das Handbuch nicht. Alle fünf waren Textprüfungen gegen Code, Vertrag und die abgelegten Protokolle. Eine Prüfung von Code oder Skripten waren sie nicht.

**Zehnte Prüfung.** Der Prüfer bestätigte Laufzahlen, Prüfsummen, Testnamen und die durchgehend offene Hook-Freigabe. Er fand keinen schutzwürdigen Inhalt in Texten und Protokollen. Er hielt Handbuchabsatz und Belege aber noch nicht für fertig:

- Handbuch: Der verkürzte Bericht behält den Abschnitt zur noch nötigen Entscheidung und die Warnung zur Planlänge. Die wartenden Schritte erscheinen nur, wenn sich Plan und Notizen auswerten lassen. Beides ist jetzt so beschrieben.
- Belege, acht Aussagen zu weit gefasst: Ein Commit ganz ohne Suite ist nur in Codex gesondert geprüft. Die Wiederaufnahme selbst ist nicht geprüft, nur der Export ihrer Stände. Die Gesamtzahlen zum Rückweg der Prüferantwort stammen aus nicht abgelegten Einzelprotokollen. Der Vergleich der Einstellungsdatei von Claude Code beim Rückweg ist eingeschränkt. Der Rückweg ist nur für Profile mit einem Client geprüft. Die sieben Randfälle der Prüfskripte setzen keine gezielte Änderung voraus. Der Vertrag nennt eine der vier Grenzen des Lesers nicht. Die Aussage zur unveränderten produktiven Ablage reichte weiter als der Vergleich.
- Dazu fünfzehn ungenaue Stellen, etwa verkürzte Befehle, Angaben aus der Sitzung ohne Kennzeichnung und der einmalige Lauf von `verify`.

Die Punkte wurden in den Texten berichtigt. Code und Skripte blieben unverändert.

**Elfte Prüfung.** Ein weiterer neuer Prüfer hat die berichtigte Fassung nachgeprüft. Den Handbuchabsatz hielt er für richtig. Er kann so stehen bleiben. Von den zehn Hauptpunkten der zehnten Prüfung wertete er neun als behoben und einen als teilweise behoben: Der Nachtrag zu REQ-12 nannte den Vertrag noch vollständig. Dazu fand er in den Belegen acht weitere Stellen: eine veraltete Prüfsumme des Handbuchs im Nachtrag, den Exportordner als weiteren Schreibort der Prüfskripte, Änderungen am Testprojekt durch die Fixture beim Rückweg, die Zahl statt der Namen der geänderten Dateien im Linux-Protokoll, den Vergleichsstand der Rücknahme, die Statuszeile `veraltet oder fehlt` der Prüfberichte, die zu weit gefasste Aussage zur Vertrauensumgehung, da auch die Ladeproben ohne sie laufen, und die Beschreibung der letzten Handbuchänderung. Sie sind berichtigt.

**Zwölfte Prüfung.** Ein weiterer neuer Prüfer hat diese Berichtigungen nachgeprüft. Den Handbuchabsatz hielt auch er für richtig. Acht der neun Stellen wertete er als behoben und eine als teilweise behoben: Die Testanleitung nannte beim Rückweg noch zwei Alternativen. Dazu fand er vier weitere Stellen: den temporären Ordner des Selbsttests als weiteren Schreibort, die Angabe, das Messskript führe die neuen Einträge nur dem Namen nach, die Zahl 214 ohne Trennung vom Registervergleich und eine missverständliche Zusammenfassung der elften Prüfung. Sie sind berichtigt.

**Dreizehnte Prüfung.** Ein weiterer neuer Prüfer hat diese fünf Stellen nachgeprüft und alle als behoben gewertet. Den Handbuchabsatz hielt auch er für richtig. Einen blockierenden Befund hatte er nicht. Er nannte zwei wichtige Stellen: In der Tabelle der Sperrfälle ließ sich die Zeile zum Rückweg als Probe direkt nach der Modulentfernung lesen. Im Nachtrag zu REQ-12 klang es so, als belegten die drei Clientfälle die neuen Korrekturen am Leser. Diese drei Fälle hielt schon der Ausgangsstand an. Neu sichtbar ist im Clientlauf die Zeile der Übergabe zum wartenden Schritt S2. Beide Stellen sind mit dem Wortlaut des Prüfers berichtigt.

**Vierzehnte Prüfung.** Ein weiterer neuer Prüfer hat nur diese beiden Stellen und diesen Vermerk nachgeprüft. Beide Stellen stimmen. Am Vermerk bemängelte er einen Satz in der Einleitung, der nahelegte, auch er habe den Handbuchabsatz geprüft. Der Satz ist mit seinem Wortlaut berichtigt. Diese letzte Berichtigung hat kein weiterer Prüfer gelesen.
