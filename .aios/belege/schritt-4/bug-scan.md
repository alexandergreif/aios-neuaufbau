# Bug-Scan der Zustandsübergänge

Am 12.12.2026 erhielt dieser Codex-Prüfer ohne Gesprächsverlauf den vollständigen Auftrag, das PRD mit Vorrang von Abschnitt 14, die Detailregeln, Plan, Notizen, Contract, Testbelege, Übergabe und den gesamten Vergleich seit `8a604f5`. Er war an der Umsetzung unbeteiligt und arbeitete nur lesend im Projekt. Er führte keine Tests aus und übermittelte keine Daten an weitere Anbieter.

## Erste vollständige Prüfung

Der Index enthielt 100 Pfade. Es gab keine weiteren ungestagten oder unversionierten Änderungen. Die SHA-256-Summe von `git --no-optional-locks diff --no-ext-diff --binary HEAD --` betrug `c77de7aa743b3cdf49714f643f999bed368591d81e80e776860a11893db62b49`. Die Prüfliste der Quellen hatte den Wert `a508155a0bdd78405f8222053630e6f698a7aacf298fcff3c9d866b741abba3d`. Die damaligen vollständigen Testwiederholungen waren bei dieser Prüfung noch offen.

Der Kontext `/root/bugscan_gesamt_1` prüfte nach dem [Auftrag für den Bug-Scan](../../../module/aios-coding/de/skills/bug-scan/SKILL.md) unter anderem Plan, Testbelege, Wiederöffnung, Merge, Aktualität der Prüfungen und Modulbetrieb.

**Befund.** In der damaligen Fassung normalisierte `client_hooks.py` die Pfade nur lexikalisch, Zeilen 37 bis 40. `gates.py` übersprang die Ausnahme `prototyp/` bereits vor der Prüfung auf Links, Zeilen 92 bis 96. Eine symbolische Verknüpfung auf einen Codeordner ließ Schreiben vor Contract und Rot-Beleg zu. Die spätere Commitprüfung konnte den Schreibzugriff nicht verhindern. Der Prüfer empfahl, das Ziel vor der Ausnahme zu prüfen.

## Nacharbeit der Hauptsession

Drei [Regressionstests](../../../tests/test_coding_hooks.py) mit dem damaligen Namensteil `REQ_17_write_targets`, heute `req_17_write_targets`, zeigten vor der Korrektur acht Fehlschläge einschließlich Teilfällen. Die Proben betreffen das Prüfsystem selbst, `Write`, `Edit` und `apply_patch`, Ordner und Einzeldateien, Pfade mit `..` und harte Links. Die [Auflösung der Werkzeugpfade](../../../module/aios-coding/scripts/client_hooks.py) prüft nun auch die Komponenten vor `..`. Die [gemeinsame Sperre](../../../module/aios-coding/scripts/gates.py) verwirft verlinkte oder mehrfach gebundene Ziele vor Anwendung der Ausnahme.

Danach bestanden alle neun Hook-Tests im isolierten Profil. Die [beiden Clientläufe](clientlaeufe.txt) ließen die wirkliche Beispieldatei unter `prototyp/` zu und sperrten die Weiterleitung nach `source/` vor dem Schreiben. Die Zieldatei entstand in keinem der beiden Durchläufe. Im selben Beispiel sperrten beide Clients eine umbenannte Testdatei vor der Implementierung und beim ersten Code-Commit trotz grüner Suite.

## Zweite vollständige Prüfung

Am 12.12.2026 verglich ein neuer, an der Umsetzung unbeteiligter Codex-Kontext ausschließlich lesend alle 104 Pfade seit `8a604f5`. Arbeitsbaum und Index hatten beide die SHA-256-Summe `04ae89f206fb22533252331c001af293185c940ebe74c5015080a73db2f50927` für den oben genannten Git-Vergleich. Es gab keine weiteren unversionierten Änderungen. Die Prüfliste der 256 Dateien hatte zu diesem Zeitpunkt den Wert `63de241c83bba1472210c95b6183e76b4f5cc7dcc8ef388c6e4a524b575754b3`. Der Prüfer wertete die vorhandenen Belege aus und startete keine Tests.

Der Kontext `/root/bugscan_gesamt_2` meldete keinen weiteren blockierenden Befund. Er prüfte die Wege für Schreiben, Rot-Beleg, Commit, Merge, Aktualität und Übergabe. Die Prüfung auf Verknüpfungen findet vor der Prototyp-Ausnahme statt. Die fehlende Testdatei vor dem ersten Code-Commit sperrt weiteres Schreiben von Code und den Commit.

## Zusätzliche Gegenproben der Hauptsession

Danach zeigten drei weitere [Tests zur Abgrenzung von Git-Aufrufen](../../../tests/test_coding_hooks.py) mit dem damaligen Namensteil `REQ_17_scope_`, heute `req_17_scope_`, neun fehlgeschlagene Teilfälle. Ein Suchwort im Verlauf löste fälschlich die Sperre aus. In unmarkierten Projekten störte ein Verzeichnis, das sich nicht aus dem eingegebenen Text bestimmen ließ. Der frühe Vergleich erkannte zudem einzelne Schreibweisen des wörtlichen Programmnamens nicht. Eine weitere Gegenprobe zeigte, dass ein erstes Git-Kommando außerhalb eines Repos die Prüfung des nächsten beenden konnte.

Der [Hook](../../../module/aios-coding/scripts/client_hooks.py) trennt jetzt das Unterkommando von seinen Argumenten und ordnet jedes erkannte Git-Kommando einzeln zu. Eine nicht auflösbare Verzeichnisoption bleibt im unmarkierten Projekt still und sperrt im markierten Projekt. Der Hook wertet keine Shell-Ausdrücke aus. Alle zwölf gezielten Tests bestanden nach der Änderung. Damit war erneut eine vollständige Prüfung beider Aufträge nötig.

## Dritte vollständige Prüfung

Am 12.12.2026 verglich ein weiterer frischer Codex-Kontext den vollständigen Stand ab `8a604f5` nur lesend. Der Vergleich umfasste 104 Pfade, alle im Index. Es gab keine weiteren ungestagten oder unversionierten Änderungen. Die SHA-256-Summe des Git-Vergleichs war `e1a65d38acafddd77cd8b0aace486ec6078951093d84fc77155061fdfa5df356`. Die Prüfliste mit 256 Dateien hatte zu diesem Zeitpunkt den Wert `39fbbef1524401c6f267c77a8b8fa503eac4d229f787bc9f84219ab7488d18d1`. Der Prüfer war an der Umsetzung unbeteiligt und führte keine Tests aus.

**Befund zu REQ-17.** Der Kontext `/root/bugscan_gesamt_3` fand in der damaligen Zeile 123 von `client_hooks.py` eine falsche Sperre. Das Wort `git` wurde unabhängig von seiner Stellung als möglicher Programmaufruf behandelt. So sperrte der Hook in markierten Projekten `echo git commit`. Der Befehl gibt nur Text aus. Der Prüfer empfahl, die Position des Befehls auszuwerten und mehrdeutige Varianten weiterhin zu sperren. Er bestätigte den Schutz der Prototyp-Ausnahme und der im Rot-Beleg erfassten Testdateien.

**Nacharbeit.** Im [Test zur Git-Suche](../../../tests/test_coding_hooks.py) scheiterten vor der Korrektur acht weitere Teilfälle, etwa `printf` und `grep` mit dem Wort `git` als Argument. Der [Hook](../../../module/aios-coding/scripts/client_hooks.py) erkennt nun, wo der nächste Befehl beginnt. Einleitende Variablenzuweisungen, Umleitungen und bekannte Programme zum Start anderer Befehle bleiben mehrdeutig. Die Gegenproben umfassen einen echten Git-Aufruf nach einer Textausgabe, einem Zeilenwechsel und einer Verknüpfung von Befehlen. Anschließend bestanden alle zwölf Hook-Tests. Der Hook ist weiterhin keine allgemeine Kontrolle beliebiger Shell-Ausdrücke.

## Vierte vollständige Prüfung

Am 12.12.2026 verglich ein weiterer frischer Codex-Kontext den vollständigen Stand ab `8a604f5` nur lesend. Der Vergleich umfasste 104 Pfade, alle im Index. Es gab keine weiteren ungestagten oder unversionierten Änderungen. Die SHA-256-Summe des Git-Vergleichs war `3137bf25c1d114e407fd8293eb49e0dd106593cbc55a4d544459624292fe7b9c`. Die Prüfliste mit 256 Dateien hatte zu diesem Zeitpunkt den Wert `23aea44c9499be9099ca5f9c5a306963f9baece4c307e0071e8c04a27c3816f1`. Der Prüfer war an der Umsetzung unbeteiligt und führte keine Tests aus.

Der Kontext `/root/bugscan_gesamt_4` meldete keinen neuen belegten blockierenden Fehler. Er verfolgte die Pfadklassen und das Schreiben, Rot-Beleg und Testdateien, Testauswertung, Commit des Index, Merge, Aktualität der Prüfungen und Übergabe mit ihren Aufrufern. Er bestätigte die Sperre bei verlinkten Prototyppfaden und die Prüfung der ursprünglichen Testpfade bis zum ersten Code-Commit. Die [korrigierte Erkennung](../../../module/aios-coding/scripts/client_hooks.py) lässt `echo git commit` als Textausgabe zu und prüft direkte Git-Aufrufe weiter.

Die [Clientproben](clients.md) belegen das Verhalten in den getesteten Werkzeugen. Fachliche Claude-Tests, die reguläre Codex-Freigabe und ein neuer Linux-Lauf sind damit nicht belegt.
