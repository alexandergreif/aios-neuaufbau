#!/usr/bin/env python3
"""Hash-Basis der produktiven Ablage für den Umbau (PRD Abschnitt 14).

Das Skript liest nur. Es schreibt ausschließlich die Ausgabedatei, die mit
--ausgabe genannt wird. Erlaubt sind nur Ziele im Ordner dieses Skripts oder in
einem temporären Verzeichnis des Systems (/private/tmp, /private/var/folders).
Umgebungsvariablen wie TMPDIR ändern das nicht. Eine vorhandene Datei wird nur
überschrieben, wenn sie eine frühere Ausgabe dieses Skripts ist.

Erzeugen:    python3 -B hash_basis.py --ausgabe hash-basis.tsv
Vergleichen: python3 -B hash_basis.py --vergleich hash-basis.tsv

Dateien mit Zugangsdaten gehen nur mit Größe, Änderungszeit und Rechten ein.
Sie werden nie geöffnet. Das gilt auch für Konfigurationsdateien, von denen
bekannt ist, dass sie Zugangswerte in Headern enthalten (NUR_METADATEN).
Symlinks werden mit ihrem Ziel erfasst und nicht verfolgt.

Einträge der obersten Ebene, die nicht einzeln erfasst sind, gehen mit Name und
Typ als Zeilen der Art "eintrag" ein. So fällt im Vergleich auch eine neue
Datei neben den erfassten Einträgen auf.
"""
import argparse
import hashlib
import os
import re
import stat
import subprocess
import sys
import time

HOME = os.path.expanduser("~")

# Zugangsdaten: nur Metadaten, nie öffnen.
ZUGANG = re.compile(
    r"(^|/)(\.env[^/]*|[^/]*\.env|auth\.json|[^/]*credential[^/]*|[^/]*\.pem|[^/]*\.key"
    r"|[^/]*token[^/]*\.(txt|json)|\.last-token|[^/]*\.local\.[^/]*)$"
    r"|/\.local/|/\.steuerweg/|/\.config/aios/|/backup-mcp-entfernen-[^/]*/",
    re.IGNORECASE,
)
# Beispieldateien ohne Zugangsdaten, sie liegen auch im öffentlichen Paket.
KEIN_ZUGANG = re.compile(r"(^|/)\.env\.(example|sample|template)$", re.IGNORECASE)

# Konfigurationsdateien mit bekannten Zugangswerten in Headern: nur Metadaten.
NUR_METADATEN = {
    ".codex/config.toml",
    ".agent-rules/backups/codex-cli-compat-20260923T094435Z.toml",
    ".agent-rules/backups/modellwahl-20260923T093240Z/3",
}
AUSLASSEN_NAMEN = {".DS_Store", "__pycache__"}

# Bewusst nicht erfasst, mit Grund. Steht im Kopf der Ausgabe.
AUSGENOMMEN = [
    ("~/.claude.json", "Client-Zustandsdatei, der laufende Client schreibt sie ständig"),
    ("~/.claude/projects, ~/.claude/sessions, ~/.claude/history.jsonl", "Sitzungslogs und Verlauf"),
    ("~/.claude/zeiten/.raw, ~/.claude/logs", "laufende Protokolle der Zeit-Hooks und des Workhours-Snapshots"),
    ("~/.claude/plugins: cache außer aios-local, marketplaces, data, store, synced, repos und Katalogdateien", "Caches, Marktplätze und Daten fremder Plugins"),
    ("~/.claude/backups", "vom Client rollierend geschriebene Sicherungen von ~/.claude.json"),
    ("~/.claude/skills/synced, ~/.agents/skills/synced", "vom Client synchronisierte Skills"),
    ("~/.codex/sessions, ~/.codex/archived_sessions, ~/.codex/history.jsonl", "Sitzungslogs und Verlauf"),
    ("~/.codex/skills/.system", "vom Client bei jedem Start neu geschriebene Systemskills"),
    ("~/.codex/plugins außer cache/aios-local", "Caches fremder Plugins"),
    ("~/aios-output", "Arbeitsergebnisse, keine Systemablage"),
]

# Jobs von Drittprogrammen: Ihre plist schreibt das jeweilige Programm selbst.
DRITT_JOBS = (
    "Jamie.plist",
    "com.barco.clickshare.agent.plist",
    "com.barco.clickshare.autorun.plist",
    "com.google.GoogleUpdater.wake.plist",
    "com.google.keystone.agent.plist",
    "com.google.keystone.xpcservice.plist",
    "com.jetbrains.toolbox.plist",
)

# (Pfad relativ zu ~, Klasse, ausgelassene Unterpfade relativ zum Eintrag)
# fest: ändert sich im normalen Betrieb nicht.
# beweglich: Client, Drittprogramme oder normale Nutzung schreiben dort,
# Abweichungen sind zu erwarten und werden einzeln erklärt.
ERFASST = [
    (".claude/CLAUDE.md", "fest", ()),
    (".claude/settings.json", "beweglich", ()),
    (".claude/settings.json.bak-modelliste", "fest", ()),
    (".claude/settings.json.bak-vor-claude-mem-entfernen", "fest", ()),
    (".claude/settings.json.bak-vor-datadog-entfernen", "fest", ()),
    (".claude/settings.json.bak-vor-modell-aliase", "fest", ()),
    (".claude/settings.json.bak-vor-zeittracker", "fest", ()),
    (".claude/.claude", "fest", ()),
    (".claude/.spartan-forge-manifest.json", "fest", ()),
    (".claude/statusline-command.sh", "fest", ()),
    (".claude/statusline-enhanced.sh", "fest", ()),
    (".claude/agents", "fest", ()),
    (".claude/commands", "fest", ()),
    (".claude/hooks", "beweglich", ()),
    (".claude/scripts", "fest", ()),
    (".claude/skills", "fest", ("synced", ".trash")),
    (".claude/skills/.trash", "beweglich", ()),
    (".claude/zeiten", "beweglich", (".raw",)),
    (".claude/plugins/installed_plugins.json", "beweglich", ()),
    (".claude/plugins/known_marketplaces.json", "beweglich", ()),
    (".claude/plugins/cache/aios-local", "fest", ()),
    (".claude/plugins/installed_plugins.json.bak-vor-claude-mem-entfernen", "fest", ()),
    (".claude/plugins/installed_plugins.json.bak-vor-datadog-entfernen", "fest", ()),
    (".claude/plugins/backup-mcp-entfernen-2026-11-26", "fest", ()),
    (".codex/AGENTS.md", "fest", ()),
    (".codex/config.toml", "beweglich", ()),
    (".codex/hooks.json", "fest", ()),
    (".codex/hooks", "beweglich", ()),
    (".codex/agents", "fest", ()),
    (".codex/skills", "fest", (".system",)),
    (".codex/automations", "fest", ()),
    (".codex/plugins/cache/aios-local", "fest", ()),
    (".codex/auth.json", "beweglich", ()),
    (".agents/.skill-lock.json", "beweglich", ()),
    (".agents/skills", "fest", ("synced", "microsoft-foundry", ".trash")),
    (".agents/skills/.trash", "beweglich", ()),
    (".agents/skills/microsoft-foundry", "beweglich", ()),
    ("aios-runtime", "fest", ()),
    ("aios-profile/.env", "fest", ()),
    ("aios-profile/profil.md", "beweglich", ()),
    ("aios-profile/pfade.json", "beweglich", ()),
    ("aios-profile/projekte.md", "beweglich", ()),
    ("aios-profile/wissen", "beweglich", ()),
    ("aios-profile/arbeitszeit", "beweglich", ()),
    ("aios-profile/zustand", "fest", ("aktionen",)),
    ("aios-profile/zustand/aktionen", "beweglich-sammel", ()),
    ("Library/LaunchAgents", "fest", DRITT_JOBS),
    ("Library/LaunchAgents/Jamie.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.barco.clickshare.agent.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.barco.clickshare.autorun.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.google.GoogleUpdater.wake.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.google.keystone.agent.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.google.keystone.xpcservice.plist", "beweglich", ()),
    ("Library/LaunchAgents/com.jetbrains.toolbox.plist", "beweglich", ()),
    ("AGENTS.md", "fest", ()),
    ("CLAUDE.md", "fest", ()),
    (".agent-rules", "fest", ()),
    (".config/aios", "fest", ()),
    (".config/agentic-os", "fest", ()),
    (".local/bin/mcp-grafana-aios", "fest", ()),
    # Aus diesen Ordnern des Erweiterungsrepos laden die Clients direkt, Git
    # erfasst ihren Inhalt aber nicht (ungetrackt oder ignorierte Build-Ausgabe).
    ("aios-extras/skills/youtube-wissen", "beweglich", ()),
    ("aios-extras/tools/arbeitszeit-morgenlauf", "beweglich", ()),
    ("aios-extras/mcp/knowledge/dist", "beweglich", ()),
    ("aios-extras/mcp/steuerweg/dist", "beweglich", ()),
]

# Klasse mit Endung -sammel: Der Ordner geht als eine Zeile mit Sammelhash ein.
# Die Dateinamen dort können Personen- oder Kundenkürzel enthalten und stehen
# deshalb nicht einzeln in der Ausgabe.

# Wurzeln, deren nicht erfasste Einträge der obersten Ebene als Zeilen der Art
# "eintrag" eingehen (nur Name und Typ).
BENENNEN = [".claude", ".claude/plugins", ".codex", ".agents", "aios-profile"]

# Repos, aus denen Skills und MCP-Server direkt laufen: Zustand nur über Git.
REPOS = [
    ("aios-extras", "beweglich"),
    ("PycharmProjects/CodingChallanges/spartan-forge", "beweglich"),
]


def sha256_datei(pfad):
    h = hashlib.sha256()
    with open(pfad, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def zeile(pfad, klasse):
    """Eine Zeile für eine Datei oder einen Symlink. Verzeichnisse liefern None."""
    st = os.lstat(pfad)
    rel = "~/" + os.path.relpath(pfad, HOME)
    rechte = oct(stat.S_IMODE(st.st_mode))[2:]
    mtime = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(st.st_mtime))
    if stat.S_ISLNK(st.st_mode):
        return (klasse, "link", rechte, "-", mtime, "-> " + os.readlink(pfad), rel)
    if not stat.S_ISREG(st.st_mode):
        return None
    if (ZUGANG.search(pfad) and not KEIN_ZUGANG.search(pfad)) or rel[2:] in NUR_METADATEN:
        return (klasse, "zugang", rechte, str(st.st_size), mtime, "nicht-gelesen", rel)
    try:
        wert = sha256_datei(pfad)
    except OSError as fehler:
        wert = "nicht-lesbar:" + type(fehler).__name__
    return (klasse, "datei", rechte, str(st.st_size), mtime, wert, rel)


def laufen(wurzel, klasse, auslassen):
    if not os.path.lexists(wurzel):
        return
    if os.path.islink(wurzel) or not os.path.isdir(wurzel):
        z = zeile(wurzel, klasse)
        if z:
            yield z
        return
    gesperrt = {os.path.join(wurzel, a) for a in auslassen}
    for ordner, unterordner, dateien in os.walk(wurzel, followlinks=False):
        bleibt = []
        for name in sorted(unterordner):
            voll = os.path.join(ordner, name)
            if name in AUSLASSEN_NAMEN or voll in gesperrt:
                continue
            if os.path.islink(voll):
                yield zeile(voll, klasse)
                continue
            bleibt.append(name)
        unterordner[:] = bleibt
        for name in sorted(dateien):
            if name in AUSLASSEN_NAMEN or os.path.join(ordner, name) in gesperrt:
                continue
            z = zeile(os.path.join(ordner, name), klasse)
            if z:
                yield z


def sammelzeile(wurzel, klasse):
    """Ein Ordner als eine Zeile: Hash über alle Pfade, Rechte und Inhaltshashes."""
    if not os.path.isdir(wurzel):
        return
    h = hashlib.sha256()
    anzahl = 0
    for z in sorted(laufen(wurzel, klasse, ()), key=lambda z: z[6]):
        h.update("\t".join((z[1], z[2], z[3], z[5], z[6])).encode("utf-8") + b"\n")
        anzahl += 1
    rel = "~/" + os.path.relpath(wurzel, HOME)
    yield (klasse, "sammel", "-", str(anzahl), "-", h.hexdigest(), rel)


def git(repo, *argumente):
    umgebung = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    lauf = subprocess.run(["git", "-C", repo, *argumente], capture_output=True, env=umgebung)
    return lauf.stdout if lauf.returncode == 0 else None


def repo_zeilen(rel, klasse):
    repo = os.path.join(HOME, rel)
    if not os.path.isdir(os.path.join(repo, ".git")):
        return
    kopf = git(repo, "log", "-1", "--format=%H")
    status = git(repo, "status", "--porcelain=v1")
    diff = git(repo, "diff", "HEAD")
    werte = [
        ("kopf", kopf.decode().strip() if kopf else "unbekannt"),
        ("status", hashlib.sha256(status).hexdigest() if status is not None else "unbekannt"),
        ("diff", hashlib.sha256(diff).hexdigest() if diff is not None else "unbekannt"),
    ]
    for name, wert in werte:
        yield (klasse, "repo", "-", "-", "-", wert, f"~/{rel}#{name}")


def crontab_zeile():
    lauf = subprocess.run(["crontab", "-l"], capture_output=True)
    if lauf.returncode != 0 or not lauf.stdout.strip():
        wert = "keine-crontab"
    else:
        wert = hashlib.sha256(lauf.stdout).hexdigest()
    return ("fest", "crontab", "-", "-", "-", wert, "crontab")


def erfassen():
    zeilen = []
    for rel, klasse, auslassen in ERFASST:
        if klasse.endswith("-sammel"):
            zeilen.extend(sammelzeile(os.path.join(HOME, rel), klasse[: -len("-sammel")]))
        else:
            zeilen.extend(laufen(os.path.join(HOME, rel), klasse, auslassen))
    for rel, klasse in REPOS:
        zeilen.extend(repo_zeilen(rel, klasse))
    zeilen.append(crontab_zeile())
    zeilen.extend(eintrag_zeilen())
    return sorted(set(zeilen), key=lambda z: z[6])


def nicht_erfasst():
    erfasste = {rel for rel, _, _ in ERFASST}
    for wurzel in BENENNEN:
        voll = os.path.join(HOME, wurzel)
        if not os.path.isdir(voll):
            continue
        namen = []
        for name in sorted(os.listdir(voll)):
            rel = f"{wurzel}/{name}"
            if name in AUSLASSEN_NAMEN:
                continue
            if rel in erfasste or any(e.startswith(rel + "/") for e in erfasste):
                continue
            namen.append(name)
        yield wurzel, namen


def eintrag_zeilen():
    """Nicht erfasste Einträge der obersten Ebene: nur Name und Typ."""
    for wurzel, namen in nicht_erfasst():
        for name in namen:
            voll = os.path.join(HOME, wurzel, name)
            if os.path.islink(voll):
                typ = "link"
            elif os.path.isdir(voll):
                typ = "ordner"
            else:
                typ = "datei"
            yield ("beweglich", "eintrag", "-", "-", "-", typ, f"~/{wurzel}/{name}")


# Zweite Sicherung: In diese Wurzeln schreibt das Skript nie.
GESPERRT = [
    ".claude", ".codex", ".agents", ".agent-rules", ".config", ".local",
    "aios-profile", "aios-runtime", "aios-extras", "aios-backup-20261022",
    "Library", "PycharmProjects",
]
ZIEL_KOPF = "# Hash-Basis"
# Feste temporäre Wurzeln des Systems. Bewusst nicht aus TMPDIR gelesen.
TEMP_WURZELN = ["/private/tmp", "/private/var/folders"]


def gefaltet(pfad):
    """Aufgelöster Pfad ohne Unterschied in Groß- und Kleinschreibung (wie das Dateisystem)."""
    return os.path.realpath(os.path.expanduser(pfad)).casefold()


def ziel_pruefen(ziel, kopf=ZIEL_KOPF):
    """Erlaubt die Ausgabe nur im Ordner dieses Skripts oder in einem temporären Verzeichnis.

    Symlinks werden vorher aufgelöst. Verglichen wird ohne Unterschied in Groß-
    und Kleinschreibung. Eine vorhandene Datei muss mit dem erwarteten Kopf
    beginnen, sonst wird sie nicht überschrieben.
    """
    ziel_voll = os.path.realpath(os.path.expanduser(ziel))
    ziel_gefaltet = ziel_voll.casefold()
    erlaubt = [gefaltet(os.path.dirname(os.path.abspath(__file__)))] + [gefaltet(w) for w in TEMP_WURZELN]
    if not any(ziel_gefaltet.startswith(wurzel + os.sep) for wurzel in erlaubt):
        sys.exit("Abbruch: Die Ausgabe ist nur im Ordner dieses Skripts oder in einem temporären Verzeichnis erlaubt.")
    wurzeln = GESPERRT + [rel for rel, _, _ in ERFASST] + [rel for rel, _ in REPOS]
    for rel in wurzeln:
        wurzel = gefaltet(os.path.join(HOME, rel))
        if ziel_gefaltet == wurzel or ziel_gefaltet.startswith(wurzel + os.sep):
            sys.exit("Abbruch: Die Ausgabe darf nicht in der produktiven Ablage oder einem erfassten Repo liegen.")
    if os.path.lexists(ziel_voll):
        if not os.path.isfile(ziel_voll):
            sys.exit("Abbruch: Das Ziel existiert und ist keine Datei.")
        with open(ziel_voll, encoding="utf-8", errors="replace") as f:
            if not f.readline().startswith(kopf):
                sys.exit("Abbruch: Das Ziel existiert und ist keine frühere Ausgabe dieses Skripts.")
    return ziel_voll


def schreiben(ziel):
    ziel = ziel_pruefen(ziel)
    zeilen = erfassen()
    with open(ziel, "w", encoding="utf-8") as f:
        f.write("# Hash-Basis der produktiven Ablage, erzeugt " + time.strftime("%Y-%m-%dT%H:%M:%S") + "\n")
        f.write("# Spalten: klasse, art, rechte, groesse, mtime, sha256 oder linkziel, pfad\n")
        f.write("# art zugang: Datei mit Zugangsdaten, nur Metadaten, nicht gelesen\n")
        f.write("# art repo: Zustand eines Git-Repos (Kopf, Hash der Statusausgabe, Hash von git diff HEAD)\n")
        f.write("# art sammel: ganzer Ordner als eine Zeile, groesse nennt die Zahl der Dateien, Dateinamen nicht aufgeführt\n")
        f.write("# art eintrag: nicht erfasster Eintrag der obersten Ebene, nur Name und Typ (ordner, datei, link)\n")
        f.write("# ausgelassen überall: .DS_Store, __pycache__\n")
        for pfad, grund in AUSGENOMMEN:
            f.write(f"# ausgenommen: {pfad} ({grund})\n")
        eigene = {rel for rel, _, _ in ERFASST}
        for rel, _, auslassen in ERFASST:
            for a in auslassen:
                if f"{rel}/{a}" not in eigene:
                    f.write(f"# ausgelassen: ~/{rel}/{a}\n")
        for z in zeilen:
            f.write("\t".join(z) + "\n")
    print(f"{len(zeilen)} Zeilen nach {ziel} geschrieben")


def lesen(datei):
    alt = {}
    with open(datei, encoding="utf-8") as f:
        for roh in f:
            if roh.startswith("#") or not roh.strip():
                continue
            teile = roh.rstrip("\n").split("\t")
            alt[teile[6]] = teile
    return alt


def vergleichen(datei):
    alt = lesen(datei)
    neu = {z[6]: list(z) for z in erfassen()}
    befunde = {"fest": [], "beweglich": []}
    for pfad in sorted(set(alt) | set(neu)):
        a, n = alt.get(pfad), neu.get(pfad)
        if a == n:
            continue
        klasse = (a or n)[0]
        if a is None:
            art = "neu"
        elif n is None:
            art = "fehlt"
        elif a[5] != n[5] or a[1] != n[1]:
            art = "inhalt"
        elif a[2] != n[2]:
            art = "rechte"
        else:
            art = "metadaten"
        befunde.setdefault(klasse, []).append((art, pfad))
    for klasse in ("fest", "beweglich"):
        print(f"{klasse}: {len(befunde[klasse])} Abweichungen")
        for art, pfad in befunde[klasse]:
            print(f"  {art}\t{pfad}")
    return 1 if befunde["fest"] else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    gruppe = parser.add_mutually_exclusive_group(required=True)
    gruppe.add_argument("--ausgabe", help="neue Hash-Basis in diese Datei schreiben")
    gruppe.add_argument("--vergleich", help="aktuellen Stand mit dieser Hash-Basis vergleichen")
    argumente = parser.parse_args()
    if argumente.ausgabe:
        schreiben(argumente.ausgabe)
        return 0
    return vergleichen(argumente.vergleich)


if __name__ == "__main__":
    sys.exit(main())
