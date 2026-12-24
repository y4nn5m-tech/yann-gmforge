#!/usr/bin/env python3
"""Allège les bruits d'une aide pour le site : `ambiance/<scenario>/*.ogg`, versionnés.

    python3 ambiance/bruits.py magnitogorsk

À lancer après un bruit ajouté ou retravaillé dans `sources/`, puis compiler et pousser. Un bruit va
en ligne : sa licence doit le permettre, et son auteur se note dans `credits`, dans le JSON.
"""

import json
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def main():
    scenario = sys.argv[1]
    conf = json.loads(Path(__file__).with_name(f"{scenario}.json").read_text(encoding="utf-8"))
    cles = " ".join(f.read_text(encoding="utf-8") for f in (RACINE / "src").glob(f"aide-{scenario}*/*.md"))
    utiles = [b for c, b in {**conf["scenes"], **conf["ponctuels"]}.items() if f'.son cle="{c}"' in cles]
    noms = sorted({b[k] for b in utiles for k in ("entree", "fond", "son") if k in b})
    dossier = Path(__file__).with_name(scenario)
    dossier.mkdir(exist_ok=True)
    for nom in noms:
        source, cible = RACINE / conf["sons"] / nom, dossier / f"{Path(nom).stem}.ogg"
        if cible.exists() and cible.stat().st_mtime >= source.stat().st_mtime:
            continue
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", source, "-map_metadata", "-1", "-fflags", "+bitexact",
                        "-c:a", "libopus", "-b:a", "128k", cible], check=True)
        print(f"{cible.relative_to(RACINE)} ({cible.stat().st_size / 1e6:.1f} Mo)")
    for vieux in {*dossier.glob("*.ogg")} - {dossier / f"{Path(n).stem}.ogg" for n in noms}:
        print(f"Plus utilisé : {vieux.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
