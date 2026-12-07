#!/usr/bin/env python3
"""Ordnet jede Datei der Hash-Basis einer Herkunft und einem Status zu.

Abnahme von Schritt 1 (PRD Abschnitt 12): jede Datei als identisch, verändert,
fremd oder ungeklärt erfasst. Das Skript liest nur. Es schreibt ausschließlich
die Datei, die mit --ausgabe genannt wird. Für das Ziel gilt dieselbe Sperre
wie in hash_basis.py. Zeilen der Art eintrag, repo und crontab bleiben außen vor.

Status:
  identisch   bytegleich zur genannten Bezugsquelle, oder Link auf die
              unveränderte Quelle
  verändert   Bezugsquelle bekannt, Inhalt weicht ab (auch abgeleitete und
              veraltete Fassungen)
  fremd       es gibt keine Bezugsquelle in einem Repo von AIOS, Forge oder
              Erweiterungsrepo: Drittanbieter, Client, eigene lokale
              Ergänzungen, Nutzerdaten, Betriebsdaten, lokal erzeugte Akten
              und Build-Ausgaben. Die Herkunft nennt dann, welches System die
              Datei angelegt hat oder nutzt
  ungeklärt   Herkunft oder Zuordnung nicht sicher bestimmt, oder Vergleich
              nicht möglich

Aufruf:
  python3 -B dateiliste.py --basis hash-basis.tsv --forge <Klon df6e151> \
      --paket <Probebau> --sicherung ~/aios-backup-20261022 --ausgabe dateiliste.tsv
"""
import argparse
import collections
import hashlib
import json
import os
import subprocess
import sys

from hash_basis import ziel_pruefen

HOME = os.path.expanduser("~")

ALT = "altes AIOS"
NEU = "neue AIOS-Installation"
FORGE = "Spartan Forge"
EXTRAS = "Erweiterungsrepo"
DRITT = "Drittanbieter"
FREMD = "fremd"

PERSOENLICHE_SKILLS = ("external-pr-review", "fable-mode", "fable-prompting", "humanizer")
DRITT_JOBS = ("Jamie", "com.barco.", "com.google.", "com.jetbrains.")


def sha256_datei(pfad):
    if not os.path.isfile(pfad) or os.path.islink(pfad):
        return None
    h = hashlib.sha256()
    with open(pfad, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def vergleich(zeile, bezug, quelle):
    """Status einer Datei gegen eine Bezugsdatei. Zugangsdateien nur über die Größe."""
    art, groesse, wert = zeile[1], zeile[3], zeile[5]
    if not os.path.isfile(bezug):
        return "ungeklärt", f"kein Gegenstück in {quelle}"
    if art == "zugang":
        gleich = str(os.path.getsize(bezug)) == groesse
        return ("identisch" if gleich else "verändert"), f"{quelle}, nur Größe verglichen"
    return ("identisch" if sha256_datei(bezug) == wert else "verändert"), quelle


class Zuordnung:
    def __init__(self, zeilen, forge, paket, sicherung):
        self.forge, self.paket, self.sicherung = forge, paket, sicherung
        self.werte = {z[6]: z[5] for z in zeilen}
        with open(os.path.join(HOME, "aios-profile/zustand/bestand.json"), encoding="utf-8") as f:
            self.eigentum = json.load(f)["owned"]
        lauf = subprocess.run(
            ["git", "-C", os.path.join(HOME, "aios-extras"), "status", "--porcelain=v1"],
            capture_output=True, text=True, env=dict(os.environ, GIT_OPTIONAL_LOCKS="0"),
        )
        self.extras_status = [(z[:2], z[3:].strip('"')) for z in lauf.stdout.splitlines()]

    def eigen(self, zeile, text):
        eintrag = self.eigentum.get(os.path.join(HOME, zeile[6][2:]))
        if not eintrag:
            return FREMD, "fremd", "liegt in der Installation, steht nicht im Eigentumsstand"
        if zeile[1] == "link":
            ok = zeile[5] == "-> " + eintrag.get("target", "")
        elif zeile[1] == "zugang":
            return NEU, "ungeklärt", text + ", als Zugangsdatei nicht geöffnet"
        else:
            ok = zeile[5] == eintrag.get("sha256")
        return NEU, ("identisch" if ok else "verändert"), text

    def extras_link(self, ziel):
        rel = os.path.relpath(ziel, os.path.join(HOME, "aios-extras"))
        treffer = [k for k, p in self.extras_status if p.rstrip("/") == rel or p.startswith(rel + "/")]
        if any(k == "??" for k in treffer):
            return EXTRAS, "ungeklärt", "Link auf aios-extras, Ziel dort nicht versioniert"
        if treffer:
            return EXTRAS, "verändert", "Link auf aios-extras, Ziel hat uncommittete Änderungen"
        return EXTRAS, "identisch", "Link auf aios-extras, Ziel versioniert und unverändert"

    def skill(self, zeile, wurzel, rest):
        kopf, _, unter = rest.partition("/")
        if zeile[1] == "link" and not unter:
            ziel = zeile[5][3:]
            if ziel.startswith(os.path.join(HOME, "aios-runtime") + "/"):
                return self.eigen(zeile, "Link laut Eigentumsstand, Ziel in der Runtime")
            if ziel.startswith(os.path.join(HOME, "aios-extras") + "/"):
                return self.extras_link(ziel)
            return FREMD, "ungeklärt", "Link mit unbekanntem Ziel"
        if kopf in ("mcp-builder.md", "repo-recon.md"):
            status, _ = vergleich(zeile, os.path.join(self.forge, "commands", kopf), "Forge df6e151")
            return FORGE, status, "lose Kopie eines Forge-Befehls, entspricht einer älteren Fassung von commands/" + kopf
        if kopf.startswith("brauerei-"):
            return FREMD, "fremd", "lose persönliche Datei, wird nicht als Skill geladen"
        if kopf == "source-command-distill":
            return FORGE, "verändert", "Hülle um commands/distill.md, lokal erzeugt"
        if kopf == "microsoft-foundry":
            return DRITT, "fremd", "Drittskill laut .skill-lock.json (microsoft/azure-skills)"
        if kopf in PERSOENLICHE_SKILLS:
            anderer = ".agents/skills" if wurzel == ".claude/skills" else ".claude/skills"
            gegen = self.werte.get(f"~/{anderer}/{rest}")
            lage = "in beiden Clients gleich" if gegen == zeile[5] else "weicht zwischen den Clients ab"
            return FREMD, "fremd", f"persönlicher Skill außerhalb der Installation, {lage}"
        if kopf == ".trash":
            name = unter.split("/")[0]
            if name.startswith("planhat-"):
                ordner = "claude" if wurzel == ".claude/skills" else "agents"
                status, quelle = vergleich(
                    zeile, os.path.join(self.sicherung, "trash-planhat", ordner, unter), "Sicherung vom 22.10.2026"
                )
                return ALT, status, "Planhat-Sicherung aus früherer Umstellung, " + quelle
            return DRITT, "fremd", "Papierkorb des Skill-Installers"
        return FREMD, "ungeklärt", "Eintrag im Skillordner ohne Zuordnung"

    def job(self, zeile, name):
        if name == "com.spartanforge.daemon.plist":
            status, _ = vergleich(zeile, os.path.join(self.forge, "templates/launchd", name), "Forge df6e151")
            return FORGE, status, "aus templates/launchd erzeugt, Pfade eingesetzt"
        if name in ("de.aios.retro.plist", "de.aios.modellreview.plist"):
            status, quelle = vergleich(zeile, os.path.join(self.sicherung, "launchd", name), "Sicherung vom 22.10.2026")
            return ALT, status, quelle
        if name == "de.aios.arbeitszeit-morgenlauf.plist":
            bezug = os.path.join(HOME, "aios-extras/tools/arbeitszeit-morgenlauf", name)
            status, _ = vergleich(zeile, bezug, "aios-extras")
            return EXTRAS, status, "Vorlage in tools/arbeitszeit-morgenlauf, dort nicht versioniert"
        if name == "com.alexandergreif.workhours-snapshot.plist":
            return FREMD, "fremd", "persönlicher Workhours-Snapshot, älter als das AIOS"
        if name.startswith(DRITT_JOBS):
            return DRITT, "fremd", "Job eines Drittprogramms"
        return FREMD, "ungeklärt", "Job ohne Zuordnung"

    def profil(self, zeile, rest):
        if rest in ("zustand/bestand.json", "zustand/installation.json", "zustand/betrieb.lock"):
            return NEU, "fremd", "Installer-Akte, lokal erzeugt"
        if rest.startswith("zustand/sicherungen/"):
            bezug = os.path.join(self.sicherung, "vor-neuinstallation-20261023/aios-profile", rest)
            status, quelle = vergleich(zeile, bezug, "Profilsicherung vor der Neuinstallation vom 23.10.2026")
            return NEU, status, "vom Installer am 23.10.2026 gesicherte frühere Regeldatei, " + quelle
        if rest == "zustand/aktionen":
            return NEU, "fremd", (
                f"Betriebsdaten als Sammelzeile über {zeile[3]} Dateien: Ausführungsspur externer Schreibaktionen "
                "und Journal des Steuerweg-MCP aus aios-extras, Dateinamen bewusst nicht aufgeführt"
            )
        if rest.startswith("arbeitszeit/"):
            return EXTRAS, "fremd", "Ausgabe und Testdaten des Arbeitszeit-Morgenlaufs"
        return NEU, "fremd", "Nutzerdaten, kein Eigentumseintrag"

    def zuordnen(self, zeile):
        p = zeile[6][2:]
        if p.startswith("aios-runtime/"):
            herkunft, status, text = self.eigen(zeile, "Eigentumsstand")
            if status == "identisch" and zeile[1] == "datei" and p != "aios-runtime/paket.json":
                gebaut = sha256_datei(os.path.join(self.paket, p[len("aios-runtime/"):]))
                text += " und Probebau aus 1f1a898" if gebaut == zeile[5] else ", Probebau weicht ab"
            return herkunft, status, text
        if p in (".claude/CLAUDE.md", ".codex/AGENTS.md"):
            return self.eigen(zeile, "Eigentumsstand, vom Installer erzeugte Regeldatei")
        if p == "AGENTS.md":
            return NEU, "verändert", "Kopie von ~/.codex/AGENTS.md mit Textersetzung, nicht im Eigentumsstand"
        for wurzel in (".claude/skills", ".agents/skills"):
            if p.startswith(wurzel + "/"):
                return self.skill(zeile, wurzel, p[len(wurzel) + 1:])
        if p.startswith(".claude/agents/"):
            name = os.path.basename(p)
            for ordner in ("global-agents", ".claude/agents"):
                bezug = os.path.join(self.forge, ordner, name)
                if os.path.isfile(bezug):
                    status, quelle = vergleich(zeile, bezug, "Forge df6e151")
                    text = f"{quelle}, {ordner}/{name}"
                    if status == "verändert":
                        text += ", Modell und Aufwand am 23.09.2026 durch die Modellwahl des alten AIOS geändert"
                    return FORGE, status, text
            return FORGE, "ungeklärt", "kein Gegenstück in df6e151 und in keinem Forge-Commit, nicht im Manifest"
        if p.startswith(".claude/commands/"):
            name = os.path.basename(p)
            status, quelle = vergleich(zeile, os.path.join(self.forge, "commands", name), "Forge df6e151")
            return FORGE, status, f"{quelle}, commands/{name}"
        if p == ".claude/.spartan-forge-manifest.json":
            return FORGE, "ungeklärt", "veraltetes Manifest, kein Forge-Commit enthält den schreibenden Code"
        if p.startswith(".codex/agents/"):
            if os.path.basename(p) == "architect-review.toml":
                return FORGE, "ungeklärt", "lokale Codex-Fassung der Datei architect-review.md ohne Quelle"
            return FORGE, "verändert", (
                "lokale Codex-Fassung ohne Generator im Repo, Ursprung vor dem 23.09.2026 offen, "
                "Modellfelder am 23.09.2026 durch die Modellwahl des alten AIOS gesetzt"
            )
        for cache in (".claude/plugins/cache/aios-local/aios/0.1.0/", ".codex/plugins/cache/aios-local/aios/0.1.0/"):
            if p.startswith(cache):
                bezug = os.path.join(self.sicherung, "aios-runtime/releases/0.1.0/aios", p[len(cache):])
                status, quelle = vergleich(zeile, bezug, "Sicherung vom 22.10.2026")
                return ALT, status, "Cache des alten Plugins aios 0.1.0, " + quelle
        if p.startswith(".agent-rules/"):
            bezug = os.path.join(self.sicherung, "agent-rules", p[len(".agent-rules/"):])
            status, quelle = vergleich(zeile, bezug, "Sicherung vom 22.10.2026")
            return ALT, status, "alter Regelkern, " + quelle
        if p.startswith("Library/LaunchAgents/"):
            return self.job(zeile, os.path.basename(p))
        if p.startswith("aios-profile/"):
            return self.profil(zeile, p[len("aios-profile/"):])
        if p == ".local/bin/mcp-grafana-aios":
            return FREMD, "fremd", "eigenes Startskript des MCP-Servers grafana, verweist auf ~/.config/aios/secrets.env"
        if p.startswith(".claude/plugins/backup-mcp-entfernen-") or p.startswith(".claude/plugins/installed_plugins.json.bak-"):
            return FREMD, "fremd", "eigene Sicherung vor dem Entfernen von Plugins und MCP-Einträgen"
        if p.startswith(("aios-extras/skills/youtube-wissen/", "aios-extras/tools/arbeitszeit-morgenlauf/")):
            return EXTRAS, "ungeklärt", "Quelldatei im Erweiterungsrepo, nicht versioniert, daher ohne Vergleichsstand"
        if p.startswith(("aios-extras/mcp/knowledge/dist/", "aios-extras/mcp/steuerweg/dist/")):
            return EXTRAS, "fremd", "Build-Ausgabe des MCP-Servers, lokal erzeugt, nicht gegen einen Neubau verglichen"
        if p.startswith(".config/aios/"):
            return EXTRAS, "fremd", "Zugangsdaten für die MCP-Server aus aios-extras, nicht gelesen, außerhalb jedes Repos"
        if p.startswith(".config/agentic-os/"):
            return ALT, "fremd", "leere Zugangsdatei des alten AIOS, nicht gelesen, außerhalb jedes Repos"
        if p in (".claude/plugins/installed_plugins.json", ".claude/plugins/known_marketplaces.json", ".agents/.skill-lock.json"):
            return DRITT, "fremd", "Plugin- und Skillverwaltung des Clients"
        if p.startswith((".claude/hooks/", ".codex/hooks/")):
            return DRITT, "fremd", "Hilfsskript des Plugins context-mode"
        if p.startswith(".claude/scripts/") or p.startswith(".claude/zeiten/"):
            return FREMD, "fremd", "persönlicher Zeittracker, älter als das AIOS"
        if p == ".codex/auth.json":
            return DRITT, "fremd", "Anmeldedaten des Clients, nicht gelesen"
        if p.startswith((".claude/settings", ".claude/.claude/", ".claude/statusline", ".codex/config.toml", ".codex/hooks.json", ".codex/automations/")):
            return FREMD, "fremd", "Client-Konfiguration, Einträge mehrerer Herkünfte siehe Inventar"
        return FREMD, "ungeklärt", "ohne Zuordnungsregel"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--basis", required=True)
    parser.add_argument("--forge", required=True)
    parser.add_argument("--paket", required=True)
    parser.add_argument("--sicherung", required=True)
    parser.add_argument("--ausgabe", required=True)
    a = parser.parse_args()
    ausgabe = ziel_pruefen(a.ausgabe, kopf="# Dateiliste")
    for ordner in (a.forge, a.paket, a.sicherung):
        if not os.path.isdir(ordner):
            sys.exit(f"Abbruch: Vergleichsordner fehlt: {ordner}")
    with open(a.basis, encoding="utf-8") as f:
        zeilen = [z.rstrip("\n").split("\t") for z in f if not z.startswith("#") and z.strip()]
    zeilen = [z for z in zeilen if z[1] in ("datei", "link", "zugang", "sammel")]
    zuordnung = Zuordnung(zeilen, a.forge, a.paket, os.path.expanduser(a.sicherung))
    ergebnis = sorted((*zuordnung.zuordnen(z), z[1], z[6]) for z in zeilen)
    with open(ausgabe, "w", encoding="utf-8") as f:
        f.write("# Dateiliste zur Hash-Basis: Herkunft und Status je Datei der produktiven Ablage\n")
        f.write("# Spalten: herkunft, status, art, pfad, beleg\n")
        for herkunft, status, text, art, pfad in ergebnis:
            f.write("\t".join((herkunft, status, art, pfad, text)) + "\n")
    zaehler = collections.Counter((e[0], e[1]) for e in ergebnis)
    for (herkunft, status), anzahl in sorted(zaehler.items()):
        print(f"{anzahl:5d}  {herkunft:24s} {status}")
    print(f"{len(ergebnis):5d}  gesamt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
