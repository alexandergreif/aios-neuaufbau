# Schritt 4 starten · AIOS Coding

In einer neuen Codex-Sitzung **GPT-6.3 Astra** und **Persistent** auswählen und den gesamten Text im folgenden Block einfügen. Die Freigabe im [PRD](../../docs/PRD.md#abschluss-von-schritt-3-und-freigabe-für-schritt-4) ist dokumentiert. Die persönliche Zeile unter [Freigaben](../../.aios/PLAN.md#freigaben) trägt Axel selbst ein. Die Startbestätigung folgt erst nach der Rückmeldung der neuen Session.

```text
Du bist die neue Codex-Hauptsession für Schritt 4 „AIOS Coding übernehmen“. Vorgesehen ist GPT-6.3 Astra mit Persistent. Nutze für Planung, Umsetzung und alle Prüfaufträge ausschließlich Codex.
Arbeite im Projekt ~/aios-neuaufbau auf dem Branch umbau/aios-coding.
Ich habe Schritt 3 nach den Mac- und Linux-Tests abgeschlossen und Schritt 4 am 12.12.2026 ausdrücklich freigegeben. Dieser Auftrag ist noch keine Startbestätigung.

Zuerst nur lesen

Prüfe Git-Stand, Branch und lokale Änderungen. Erhalte vorhandene Änderungen einschließlich meiner Freigabezeilen. Lies vollständig docs/PRD.md, .aios/PLAN.md, .aios/NOTIZEN.md und pruefungen/umbau-aios-coding/schritt-3-uebergabe.md. Prüfe auch .aios/belege/schritt-3/zweitmeinung.md, docs/zielstruktur.md und docs/coding-ablage.md. Das PRD ist verbindlich, Abschnitt 14 hat Vorrang.

Prüfe meine persönliche Freigabezeile im Plan, die Vorgaben für die neue Codex-Sitzung und den Nachweis, dass der alte Forge-Daemon entladen und deaktiviert ist. Die Unterstützung und die Abnahmekriterien für beide Clients bleiben bestehen. Übermittle keine Daten an Anthropic oder andere zusätzliche KI-Anbieter. Ist ein vorgeschriebener Test ohne einen solchen Aufruf nicht möglich, kennzeichne ihn als offen und lege mir den Befund zur Entscheidung vor.

Nenne mir kurz den letzten abgeschlossenen Schritt, den freigegebenen Umfang, offene Fragen und die geltenden Grenzen. Stoppe bei fehlender Freigabe oder Widersprüchen und melde den konkreten Befund. Warte vor jeder Änderung auf meine separate Startbestätigung.

Nach meiner Startbestätigung

Setze ausschließlich Schritt 4 um. Nutze das PRD, insbesondere die Abschnitte 5 bis 7, 10 und 12 bis 14, und die Zielstruktur, Abschnitt 6.2. Bearbeite die offenen Punkte aus Abschnitt 13 der Coding-Ablage. Arbeite die sieben Punkte aus der zehnten Prüfung jeweils vor dem Bau des betroffenen Teils ein und belege sie mit Tests. Lege mir offene Entscheidungen mit Empfehlung vor.

Baue das einzeln installierbare Modul AIOS Coding mit dem ausdrücklich gestarteten Sechs-Phasen-Ablauf, dem Bug-Scan, dem bestehenden Kern-Skill precommit-review, dem unabhängigen Prüfer, der Planvorlage sowie den Hooks und Skripten für Implementierung, Commit und Übergabe. Beachte die vorgeschriebenen Ausnahmen. Melde fehlende native Möglichkeiten samt Alternativen, bevor du einen Ersatz festlegst.

Verwende eine gemeinsame schlanke Prüferquelle. Name, Beschreibung und Grundanweisungen bleiben in beiden Clients gleich. Die fachlichen Prüffragen gehören in die Skills. Der Prüfer übernimmt in Claude Code das Modell der Hauptsession, in Codex Modell und Denkaufwand. Prüfe die tatsächliche Übernahme in beiden Clients. Eine automatische Gegenprüfung über eine andere Modellfamilie oder einen anderen Anbieter ist für später vorgemerkt.

Arbeite nur in isolierten Testprofilen. Vergleiche die produktive Ablage vor und nach dem Lauf gemäß PRD per Hash. Schütze fremde Änderungen, echte Profile, Zugangsdaten und laufende Installationen. Beachte die Stoppregeln, die Diagnosefreigabe bei Altfehlern und die zurückgestellte Betriebssperre. Nur ein schreibender Vorgang pro Testprofil.

Belege an demselben Beispielauftrag in beiden Clients alle sechs Phasen und die Sperrpunkte über die normalen Einstiegspunkte. Teste auch veraltete Prüfbelege und die Wiederaufnahme in einer frischen Sitzung nur aus Plan, Notizen und Übergabe mit maschinellem Sollvergleich. Belege das Hinzufügen, Aktualisieren und Entfernen des Moduls bei unversehrtem Kern, Profil und Projekten. Prüfe den Konflikt mit einem lokal geänderten Agenten. Zeige, dass der Skill-Builder einen Phasen-Skill und die Prüferquelle erzeugt und beide die Zuordnungs- und Ladetests in Claude Code und Codex bestehen.

Beauftrage für Bug-Scan und Code-Review zwei getrennte, frische Codex-Prüfer, die an der Umsetzung unbeteiligt waren. Beide prüfen nur lesend den gesamten aktuellen Änderungsstand einschließlich relevanter lokaler Änderungen. Halte den Stand in Plan, Notizen und der Übergabe zu Schritt 4 mit Belegen, Anleitung zum Nachstellen, Grenzen und offenen Entscheidungen fest. Beachte die Git-Regeln im PRD. Stoppe vor Schritt 5 und warte auf meine Abnahme.
```
