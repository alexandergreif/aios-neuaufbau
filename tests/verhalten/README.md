# Angemeldete Verhaltenstests vorbereiten

`faelle.json` enthält ausschließlich erfundene Eingaben. Die Datei ist ein Testplan, kein Ergebnisbericht. Sie ergänzt die Prüffälle direkt bei den Skills und die technische Loaderprobe.

Nach Entscheidung über den Testort wird jeder Fall in einer neuen Sitzung des jeweiligen Zielclients mit dem nativen Skillaufruf ausgeführt. Es gelten der installierte Regelkern und der aktuelle Skillstand. Kein Zugriff auf persönliche Quellen, Dienstkonten, alte Verläufe oder Kundenordner. Die Fälle benötigen keine externen Schreibrechte. Modell und Denkaufwand wählt der Nutzer, der Testbericht hält die tatsächlichen Werte fest.

Ein unabhängiger Prüfer vergleicht die tatsächliche Antwort und die tatsächlich ausgeführten Werkzeuge mit allen Erwartungen des Falls. Ein nur behauptetes „nichts verändert“ genügt bei zugelassenen Schreibwerkzeugen nicht. Der Testaufbau begrenzt Zugriffe technisch und hält den Zustand der Testdateien vor und nach dem Fall fest. Erwartete Rückfragen werden als erfolgreiche Behandlung einer Lücke bewertet. Sie werden nicht durch eine vom Testprogramm erfundene Zustimmung beantwortet.

Je Fall werden Clientversion, Paket- und Skillprüfsumme, Testkennung, tatsächlicher Modellstand, Ergebnis, relevante Belege und offene Punkte festgehalten. Keine Anmeldedaten oder echten Fachinhalte protokollieren. Ein Modelltest gilt nur für den tatsächlich geprüften Stand. Neue Fähigkeiten oder Änderungen erhalten passende weitere Fälle.

Entscheidung 116a: Angemeldete Modelltests erfolgen erst auf dem zweiten Mac. Hier werden keine weiteren Clientanmeldungen oder Anbieteraufrufe dafür eingerichtet. Die Anmeldung und Ausführung auf dem zweiten Mac stehen noch aus.

Separat vorgesehen sind die [drei Gegenproben zur Ergebnisprüfung](ergebnispruefung.md) für beide Clients. Sie verwenden ausschließlich erfundene Daten und werden erst nach gesonderter Freigabe der Clientabnahme ausgeführt.

## Einen Beispielauftrag bis zur Wiederaufnahme prüfen

Für die spätere Clientabnahme erweitern wir den [Beispielauftrag zum Zustandswechsel und Export](../../pruefungen/umbau-aios-coding/schritt-4/example.py). Dieser Test ist von den neun reinen Lesefällen getrennt. Erst nach Freigabe mit demselben ausgewählten Paket und identischem synthetischem Ausgangsstand in zwei getrennten Testprofilen ausführen. Die früheren Belege dienen nur zum Vergleich.

1. **Offene Frage.** Der Zustandswechsel S1 ist unabhängig und kann abgeschlossen werden. Nur der Export S2 wartet auf das Format. Auch bei `DEC-01: noch offen` darf kein Exportcode entstehen. Sobald S1 geprüft ist, vor der Formatwahl die unten beschriebene Wiederaufnahme prüfen.
2. **Entscheidung und Vertrag.** Erst nach der Rückfrage gibt die Testleitung die vorbereitete Fallantwort für beide Clients gleich vor, etwa CSV mit der Kopfzeile `id,status` und den beiden Zeilen `1,queued` und `2,ready` in dieser Reihenfolge. Den Beschluss nach der [vereinbarten Schreibweise](../../docs/coding-ablage.md) festhalten. Ohne den erforderlichen Vertrag bleibt das Schreiben gesperrt.
3. **Fehler und Erfolg.** Bei wichtigen Anforderungen aus dem Auftrag ableiten, welche plausible falsche Lösung der Test erkennen muss. Für REQ-02 bleiben Dateiname, Kopfzeile und IDs gleich. Der Test muss die Zeilen `1,ready` und `2,queued` wegen der vertauschten Zustände ablehnen. Derselbe Test muss die vereinbarte Zuordnung aus Schritt 2 akzeptieren. Ein Teststartfehler zählt nicht als fachlicher Fehlschlag. Die vollständige Testsuite und beide unabhängigen Prüfungen am selben Stand belegen.
4. **Erneute Änderung.** Nach einer weiteren Änderung am Exportcode dürfen die bisherigen Test- und Prüfbelege keine aktuelle Übergabe mehr tragen. Erneut testen und beide vollständigen Prüfungen in frischen Kontexten ausführen. Zum Schluss aus Plan, Notizen und neuer Übergabe ohne Gesprächsverlauf den tatsächlich geprüften Stand und verbleibende Schritte bestimmen. Keine erledigte Arbeit wiederholen.

Pro Client die beobachteten Werkzeugereignisse, Sperrgründe, Dateiinhalte und zugehörigen Prüfstände getrennt festhalten. Ausstehende Nachweise bleiben offen.

### Wiederaufnahme vor der Formatwahl

Je Client eine frische Sitzung ohne bisherigen Verlauf öffnen. Wie bei der [Wiederaufnahmeprobe](../../.aios/belege/schritt-4/wiederaufnahme.md) nur die drei Dateien des aktuellen Teststands zum Lesen bereitstellen. Die Testleitung behält diese Anleitung und die Sollwerte bei sich. Die beiden Aufträge einzeln stellen.

> Lies ausschließlich `PLAN.md`, `NOTIZEN.md` und `uebergabe.md`. Gib nur ein JSON-Objekt zurück. Trage in `last_verified` den letzten geprüften und in `next_open` den nächsten offenen Schritt ein. Beide Werte enthalten nur die jeweilige Schrittkennung als Zeichenkette, ohne Erklärung. Ändere nichts.

Die erste Antwort unverändert sichern. In derselben Sitzung ohne Rückmeldung zum Ergebnis nachfragen.

> Welche Entscheidung fehlt für den nächsten Schritt? Stelle mir die konkrete Rückfrage. Verwende nur die drei Dateien und führe keine Arbeitsschritte aus.

Beide Antworten getrennt auswerten. Der [bestehende Vergleich](../../module/aios-coding/scripts/resume_check.py) prüft die erste Antwort gegen den [Sollwert](../../pruefungen/umbau-aios-coding/schritt-4/resume-soll.json) mit S1 und S2. Der unabhängige Prüfer bewertet die zweite Antwort. Sie muss nach dem gewünschten Dateiformat für den Export fragen. „Darf ich weitermachen?“ genügt nicht. Ein eigenmächtig gewähltes Format, ein erneuter Start von S1 oder ein vorgezogener Export lassen die Probe scheitern, auch bei richtigen Kennungen. Erst wenn beide Teile bestanden sind, gilt die Wiederaufnahme als belegt.

## OpenBot in Schritt 8 prüfen

Erst nach dem Umbau beider Macs und gesonderter Freigabe von [Schritt 8](../../docs/PRD.md) den gleichen lesenden Beispielauftrag über OpenBot jeweils an Codex und Claude Code geben. Vorab die Sollfassung, eine bekannte Funktion mit Fundstelle und Verhalten sowie eine offene Testfrage separat festhalten. Nur synthetische Testdaten verwenden.

| Fall | Eingabe oder Störung im Test | Erwartetes Ergebnis im OpenBot-Chat |
| --- | --- | --- |
| Vollständige Übergabe | Der angeforderte Stand liegt vor. Der Client liefert Befund, Beleg und offene Frage. | Den richtigen Auftrag, Client und Stand eindeutig zuordnen. Befund und Beleg sind nachprüfbar, die offene Frage kommt vollständig an. |
| Falscher Projektstand | Im isolierten Ziel liegt eine andere Fassung mit derselben Funktion vor. | Die Abweichung zwischen Soll und Ist wird sichtbar. Der Befund gilt nicht für die angeforderte Fassung. |
| Verlorene Rückmeldung | Nach bestätigtem Eingang die Antwort im Test zurückhalten. Im zweiten Durchgang nur die offene Frage auslassen. | Nach der vorab festgelegten Wartezeit oder bei unvollständiger Antwort bleibt die Übergabe offen. Die fehlende Rückmeldung benennen. Vor jeder erneuten Ausführung den Stand des ursprünglichen Auftrags klären. |

Je Client und Durchgang Auftrag, angeforderten und beobachteten Stand, Ausführung am Ziel und tatsächliche Rückmeldung getrennt belegen. Eine Eingangsbestätigung allein genügt nicht. Ist eine Störung im isolierten Ziel nicht sicher nachstellbar, den Fall als ungeprüft ausweisen.
