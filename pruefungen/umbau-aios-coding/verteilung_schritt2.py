#!/usr/bin/env python3
"""Verteilung des Erweiterungsrepos auf B und C (Umbau, Schritt 2).

Das Skript ordnet jede Datei eines exportierten Standes einer Klasse zu und
kopiert sie unverändert in das Zielrepo. Der Pfad bleibt gleich. Ohne
`--kopieren` prüft es nur, ob die Ziele den Quellen entsprechen.

Aufruf:
    python3 -B verteilung_schritt2.py --extras <Export> --alt <Export> --kern <Export> \
        --privat <Zielordner> --blockbrain <Zielordner> [--kopieren] [--herkunft]

Die Exporte entstehen mit `git archive <Commit> | tar -x -C <Ordner>` aus den
Sicherungsständen. Dateien mit Zugangsdaten-Namen (etwa `.env.example`) werden
kopiert, aber nicht gelesen. Für sie zählt nur die Größe.
"""
import argparse
import hashlib
import shutil
import sys
from pathlib import Path

B, C = "B", "C"

# Reihenfolge zählt: der erste passende Eintrag gilt.
EXTRAS_REGELN = [
    ("skills/lernvideo/scripts/brand.mjs", (C,)),
    ("skills/lernvideo/references/blockbrain-stil.md", (C,)),
    ("skills/lernvideo/prototypes/04-dojo-brief.md", (C,)),
    ("skills/lernvideo/prototypes/04-dojo.json", (C,)),
    ("skills/lernvideo/prototypes/05-dojo-elevenlabs.json", (C,)),
    ("skills/lernvideo/prototypes/05-dojo-stimme.md", (C,)),
    ("skills/lernvideo/", (B,)),
    ("mcp/steuerweg/", (C,)),
    ("mcp/knowledge/", (C,)),
    ("lib/bbapi/", (C,)),
    ("tools/route-audit/", (C,)),
    ("referenzen/blockbrain-api.md", (C,)),
    ("docs/superpowers/", (C,)),
    ("skills/agentic-workflow-bauen/", (C,)),
    ("skills/blockbrain-slides/", (C,)),
    ("skills/youtube-wissen/", (C,)),
    ("skills/hyperframes/", (B,)),
    ("skills/hyperframes-animation/", (B,)),
    ("skills/hyperframes-audio/", (B,)),
    ("skills/hyperframes-cli/", (B,)),
    ("skills/hyperframes-core/", (B,)),
    ("skills/hyperframes-creative/", (B,)),
    ("skills/hyperframes-keyframes/", (B,)),
    ("skills/hyperframes-registry/", (B,)),
    ("skills/hyperframes-studio/", (B,)),
    ("skills/media-use/", (B,)),
    ("skills/faceless-explainer/", (B,)),
    ("skills/general-video/", (B,)),
    ("skills/HERKUNFT-video-skills.json", (B,)),
    ("skills/excalidraw-diagram/", (B,)),
    ("tools/arbeitszeit-morgenlauf/", (B,)),
    (".gitleaksignore", (B,)),
    (".gitignore", (B, C)),
    (".aios/PLAN.md", ()),
    (".aios/NOTIZEN.md", ()),
    ("README.md", ()),
]

ALT_DATEIEN = [
    "scripts/pruefe_wissensaufbau.py",
    "tests/test_pruefe_wissensaufbau.py",
    "tests/test_arbeitsspuren.py",
    "aios/references/aios-wissensretriever-systemprompt.md",
    "aios/references/wissen.md",
    "aios/references/kundenfarben.md",
    "aios/references/schulungsquellen.md",
    "aios/context/about-business.md",
    "aios/context/schulungen.md",
    "aios/knowledge/atrio-umstellung.md",
    "aios/knowledge/team-brain-lesefassung.md",
    # Nachtrag vom 10.12.2026 nach Axels Antworten: Sammelskript zum Test und Konzept-Renderer als Firmenmodul.
    "skills/zeiterfassung-vorbereiten/scripts/arbeitsspuren.py",
    "skills/use-case-konzept/scripts/render.py",
    "skills/use-case-konzept/assets/konzept.css",
    "tests/test_use_case_konzept.py",
]
ALT_ZIEL = "altbestand/agentic-os/"

KERN_ORDNER = [
    "de/skills/zeiterfassung-vorbereiten/",
    "de/skills/planhat-zeiterfassung/",
    "en/skills/prepare-time-entries/",
    "en/skills/planhat-time-tracking/",
]

ZUGANGSNAMEN = (".env", "secrets.env", "auth.json")


def zugangsdatei(pfad):
    name = pfad.rsplit("/", 1)[-1].lower()
    return (name.startswith(".env") or name in ZUGANGSNAMEN or name.startswith("credentials")
            or "/.local/" in "/" + pfad.lower() + "/")


def klassen(pfad):
    for muster, ziel in EXTRAS_REGELN:
        if pfad == muster or (muster.endswith("/") and pfad.startswith(muster)):
            return ziel, muster
    return None, None


def dateien(wurzel):
    return sorted(p.relative_to(wurzel).as_posix() for p in wurzel.rglob("*")
                  if (p.is_file() or p.is_symlink()) and ".git" not in p.relative_to(wurzel).parts)


def kennzahl(pfad_objekt, relativ):
    """Hash und Größe. Dateien mit Zugangsdaten-Namen werden nicht gelesen."""
    if pfad_objekt.is_symlink():
        return "link", 0
    groesse = pfad_objekt.stat().st_size
    if zugangsdatei(relativ):
        return "nicht-gelesen", groesse
    return hashlib.sha256(pfad_objekt.read_bytes()).hexdigest(), groesse


def plan(args):
    """Liste aus (Klasse, Zielpfad, Quellname, Quellwurzel, Quellpfad, Regel)."""
    eintraege, unverteilt, unbekannt = [], [], []
    extras = Path(args.extras)
    for pfad in dateien(extras):
        ziel, regel = klassen(pfad)
        if ziel is None:
            unbekannt.append(pfad)
        elif not ziel:
            unverteilt.append(pfad)
        else:
            for klasse in ziel:
                eintraege.append((klasse, pfad, "aios-extras", extras, pfad, regel))
    alt = Path(args.alt)
    for pfad in ALT_DATEIEN:
        if not (alt / pfad).is_file():
            unbekannt.append("alt:" + pfad)
            continue
        eintraege.append((C, ALT_ZIEL + pfad, "agentic-os-archiv", alt, pfad, ALT_ZIEL))
    kern = Path(args.kern)
    for pfad in dateien(kern):
        ordner = next((o for o in KERN_ORDNER if pfad.startswith(o)), None)
        if ordner is None:
            unbekannt.append("kern:" + pfad)
            continue
        eintraege.append((C, pfad, "aios-neuaufbau", kern, pfad, ordner))
    return eintraege, unverteilt, unbekannt


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for name in ("extras", "alt", "kern", "privat", "blockbrain"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--kopieren", action="store_true", help="Dateien kopieren statt nur prüfen")
    parser.add_argument("--herkunft", action="store_true", help=".aios/herkunft.tsv in beide Ziele schreiben")
    parser.add_argument("--stand", action="append", default=[], metavar="QUELLE=COMMIT",
                        help="Commit je Quelle für die Herkunftsliste")
    args = parser.parse_args()
    ziele = {B: Path(args.privat), C: Path(args.blockbrain)}
    staende = dict(eintrag.split("=", 1) for eintrag in args.stand)

    eintraege, unverteilt, unbekannt = plan(args)
    if unbekannt:
        print("Nicht zugeordnet, Abbruch:", len(unbekannt))
        for pfad in unbekannt:
            print("  ", pfad)
        return 2
    doppelt = {}
    for klasse, zielpfad, *_ in eintraege:
        doppelt[(klasse, zielpfad)] = doppelt.get((klasse, zielpfad), 0) + 1
    if any(zahl > 1 for zahl in doppelt.values()):
        print("Zielpfad doppelt belegt, Abbruch")
        return 2

    fehler, summen, herkunft = 0, {}, {B: [], C: []}
    for klasse, zielpfad, quellname, wurzel, quellpfad, regel in eintraege:
        quelle, ziel = wurzel / quellpfad, ziele[klasse] / zielpfad
        if args.kopieren:
            ziel.parent.mkdir(parents=True, exist_ok=True)
            if quelle.is_symlink():
                if ziel.is_symlink() or ziel.exists():
                    ziel.unlink()
                ziel.symlink_to(quelle.readlink())
            else:
                shutil.copy2(quelle, ziel)
        soll = kennzahl(quelle, quellpfad)
        ist = kennzahl(ziel, zielpfad) if (ziel.exists() or ziel.is_symlink()) else ("fehlt", -1)
        if soll != ist:
            fehler += 1
            print("ABWEICHUNG", klasse, zielpfad)
        schluessel = (klasse, quellname, regel)
        summen[schluessel] = summen.get(schluessel, 0) + 1
        herkunft[klasse].append((zielpfad, quellname + "@" + staende.get(quellname, "?"), quellpfad,
                                 soll[0], str(soll[1])))

    print("Klasse\tQuelle\tRegel\tDateien")
    for (klasse, quellname, regel), zahl in sorted(summen.items()):
        print(f"{klasse}\t{quellname}\t{regel}\t{zahl}")
    for klasse in (B, C):
        print(f"Summe {klasse}: {len(herkunft[klasse])}")
    print("Nicht verteilt:", len(unverteilt), ", ".join(unverteilt))
    print("Abweichungen:", fehler)

    if args.herkunft:
        for klasse in (B, C):
            ausgabe = ziele[klasse] / ".aios" / "herkunft.tsv"
            ausgabe.parent.mkdir(parents=True, exist_ok=True)
            zeilen = ["zielpfad\tquelle\tquellpfad\tsha256\tbytes"]
            zeilen += ["\t".join(zeile) for zeile in sorted(herkunft[klasse])]
            ausgabe.write_text("\n".join(zeilen) + "\n", encoding="utf-8")
            print("Herkunftsliste:", ausgabe, len(zeilen) - 1, "Zeilen")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
