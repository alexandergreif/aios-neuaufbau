# Schritt 6 vorbereiten · Clients auf dem Mac

Axel trägt die [Freigabe im Plan](../../.aios/PLAN.md) selbst ein. Danach den folgenden Text in eine neue Codex-Hauptsitzung im Kern-Repo kopieren. Der Text erteilt keine Startbestätigung.

```text
Übernimm ausschließlich Schritt 6 „Clients auf dem Mac“. Arbeite für Planung, Umsetzung und Prüfung mit Codex. Beginne nur lesend im Repo aios-neuaufbau auf dem Zweig umbau/aios-coding.

Vor dem Start

Prüfe Branch, letzten Commit, Index, Arbeitsbaum und neue Dateien. Erhalte alle lokalen Änderungen, insbesondere die persönlichen Freigaben und die früheren Nachträge zu Schritt 4. Lies docs/PRD.md, .aios/PLAN.md, .aios/NOTIZEN.md und pruefungen/umbau-aios-coding/schritt-5-uebergabe.md vollständig. Abschnitt 14 des PRD hat Vorrang. Prüfe meine persönliche Freigabezeile für Schritt 6. Trage sie nie selbst ein. Halte bei fehlender Freigabe, fehlendem Zugriff oder widersprüchlichen Vorgaben an und melde mir den konkreten Befund.

Fasse den abgenommenen Teilstand von Schritt 5, die Videoausnahmen, den Umfang von Schritt 6, offene Entscheidungen und Schutzgrenzen zusammen. Unterscheide je Client den geprüften, auf GitHub gesicherten, installierten und im Betrieb beobachteten Stand. Warte vor Tests und Änderungen auf meine separate Startbestätigung in dieser Sitzung.

Nach meiner Startbestätigung

Verwende auf dem Arbeits-Mac getrennte, isolierte Testprofile für Codex und Claude Code mit demselben ausgewählten Quellstand einschließlich der Korrektur zu REQ-12. Pro Profil schreibt höchstens ein Vorgang. Vergleiche die produktive Ablage vor und nach den Arbeiten gemäß PRD. Halte die Messlisten privat. Keine Änderung der laufenden Installation, echter Profile, Jobs oder Dienste. Keine echten Sitzungsinhalte, Schlüssel oder Kundendaten. Keine Übertragung an Anthropic oder zusätzliche KI-Anbieter. Ist eine Anmeldung, eine weitere Berechtigung oder ein gesonderter Anbieteraufruf nötig, melde den offenen Nachweis und warte auf meine Entscheidung.

Prüfe je Client das native Laden der Regeln und Skills sowie die Durchsetzung der Hooks über die normalen Einstiegspunkte. Belege in Codex die reguläre Hook-Freigabe in einer frischen Sitzung. Prüfe den erlaubten Fall und die Sperren. Ohne erforderlichen Vertrag oder fachlichen Rot-Beleg darf die Implementierung nicht beginnen. Ein Teststartfehler gilt nicht als Rot-Beleg. Eine offene Entscheidung hält nur abhängige Schritte an. Eine rote Suite verhindert den Commit. Ein direkter Skriptaufruf allein belegt keine native Durchsetzung. Lege mir fehlende Fähigkeiten und mögliche Alternativen vor.

Nutze tests/verhalten/README.md und tests/verhalten/ergebnispruefung.md für die vorgesehenen synthetischen Fälle. Halte die Sollwerte von den Testeingaben getrennt. Prüfe die Wiederaufnahme einschließlich der offenen Rückfrage, den fehlerhaften und den richtigen Export sowie die Entwertung alter Belege nach Änderungen. Ziehe die im Testplan für den zweiten Mac vorgesehenen angemeldeten Modelltests nicht vor. Weise ausstehende Nachweise ausdrücklich aus. Prüfe den Installer zusätzlich im Linux-Container ohne launchd. Belege, wie sich das jeweilige Testziel zurücknehmen lässt.

Beachte die Diagnosefreigabe bei bestehenden Fehlern. Beauftrage für Bug-Scan und Code-Review zwei frische, unbeteiligte Codex-Prüfer mit dem gesamten relevanten Stand und den Schutzgrenzen. Beide arbeiten nur lesend. Dokumentiere die Ergebnisse, Grenzen, offenen Entscheidungen und den Rückweg gemäß PRD in Plan, Notizen und pruefungen/umbau-aios-coding/schritt-6-uebergabe.md. Stoppe vor Schritt 7 und warte auf meine Abnahme. Keine produktive Umschaltung und kein OpenBot-Test.
```
