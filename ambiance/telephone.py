#!/usr/bin/env python3
"""Rassemble les sons d'une aide et les copie dans le téléphone, par le câble USB.

    python3 ambiance/telephone.py magnitogorsk             ce qui a changé depuis la dernière copie
    python3 ambiance/telephone.py magnitogorsk --tout      la musique et les bruits
    python3 ambiance/telephone.py magnitogorsk --sur-le-mac  fabrique les fichiers sans les copier

Deux fichiers, dans les téléchargements du téléphone : la musique, lourde, qui ne change guère, et
les bruits, légers, avec leurs volumes. La page « Ouvrir avec les sons » les lit et les garde. Rien ne
passe par internet.

Un fichier : la signature, la longueur de l'en-tête, l'en-tête JSON, puis les sons bout à bout.
"""

import argparse
import hashlib
import json
import re
import struct
import subprocess
import tempfile
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
OUT = RACINE / "out"
SIGNATURE = b"GMSONS1\n"
DEBIT_PISTE = "160k"


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True)


def duree(fichier):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        str(fichier)], capture_output=True, text=True, check=True)
    return float(r.stdout)


def cles_de_l_aide(scenario):
    """Les sons qui ont un bouton dans l'aide : les autres restent sur le Mac."""
    textes = (f.read_text(encoding="utf-8") for d in (RACINE / "src").glob(f"aide-{scenario}*")
              for f in d.glob("*.md"))
    return {c for t in textes for c in re.findall(r'\{\.son cle="([^"]+)"', t)} - {"couper", "musique"}


def ecrire(cible, infos, fichiers):
    infos["sons"] = [{"nom": nom, "octets": f.stat().st_size, "type": mime} for nom, f, mime in fichiers]
    tete = json.dumps(infos, ensure_ascii=False).encode()
    with cible.open("wb") as s:
        s.write(SIGNATURE + struct.pack(">I", len(tete)) + tete)
        for _, f, _ in fichiers:
            with f.open("rb") as e:
                while bloc := e.read(1 << 20):
                    s.write(bloc)


def musique(scenario, conf, cible, tmp):
    """L'ouverture et la piste dans un seul morceau : elles s'enchaînent sans rien demander au téléphone."""
    ouverture, liste, seance = tmp / "ouverture.mp3", tmp / "liste.txt", tmp / "seance.mp3"
    piste = RACINE / conf["piste"]
    ffmpeg("-i", RACINE / conf["ouverture"], "-ar", 44100, "-ac", 2, "-b:a", DEBIT_PISTE, ouverture)
    liste.write_text(f"file '{ouverture}'\nfile '{piste}'\n")
    ffmpeg("-f", "concat", "-safe", 0, "-i", liste, "-c", "copy", seance)
    ecrire(cible, {"livret": scenario, "role": "musique", "debutPiste": duree(ouverture)},
           [("piste", seance, "audio/mpeg")])


def bruits(scenario, conf, cible, tmp):
    cles = cles_de_l_aide(scenario)
    scenes = {c: {k: s[k] for k in ("entree", "fond", "volume") if k in s}
              for c, s in conf["scenes"].items() if c in cles}
    ponctuels = {c: {k: p[k] for k in ("son", "volume")} for c, p in conf["ponctuels"].items() if c in cles}
    if inconnus := cles - scenes.keys() - ponctuels.keys():
        raise SystemExit(f"Un bouton de l'aide n'a pas de son : {', '.join(sorted(inconnus))}")
    noms = sorted({s[k] for s in scenes.values() for k in ("entree", "fond") if k in s}
                  | {p["son"] for p in ponctuels.values()})
    fichiers = []
    for nom in noms:
        leger = tmp / f"{Path(nom).stem}.ogg"
        ffmpeg("-i", RACINE / conf["sons"] / nom, "-c:a", "libopus", "-b:a", "128k", leger)
        fichiers.append((nom, leger, "audio/ogg"))
    ecrire(cible, {"livret": scenario, "role": "bruits", "scenes": scenes, "ponctuels": ponctuels}, fichiers)


def empreinte(fichier):
    with fichier.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def fabriquer(scenario):
    conf = json.loads(Path(__file__).with_name(f"{scenario}.json").read_text(encoding="utf-8"))
    cibles = {role: OUT / f"{scenario}-{role}.sons" for role in ("musique", "bruits")}
    with tempfile.TemporaryDirectory() as d:
        sources = [RACINE / conf["piste"], RACINE / conf["ouverture"], Path(__file__)]
        date = max(s.stat().st_mtime for s in sources)
        if not cibles["musique"].exists() or cibles["musique"].stat().st_mtime < date:
            musique(scenario, conf, cibles["musique"], Path(d))
        bruits(scenario, conf, cibles["bruits"], Path(d))
    return cibles


def adb(*args):
    return subprocess.run(["adb", *args], capture_output=True, text=True)


def attendre_le_telephone():
    dit = None
    while True:
        trouves = [l.split("\t")[1] for l in adb("devices").stdout.splitlines()[1:] if "\t" in l]
        if trouves == ["device"]:
            return
        message = ("Branche le téléphone, avec « Débogage USB » activé." if not trouves else
                   "Un seul téléphone à la fois." if len(trouves) > 1 else
                   "Sur le téléphone, accepte « Autoriser le débogage USB ».")
        if message != dit:
            print(message, flush=True)
            dit = message
        time.sleep(1)


def copier(scenario, cibles, tout):
    memoire = OUT / f"{scenario}-telephone.json"
    connus = json.loads(memoire.read_text()) if memoire.exists() else {}
    nouveaux = {role: empreinte(f) for role, f in cibles.items()}
    a_copier = [r for r in cibles if tout or connus.get(r) != nouveaux[r]]
    if not a_copier:
        return print("Rien n'a changé depuis la dernière copie (--tout pour recopier).")
    attendre_le_telephone()
    for role in a_copier:
        f = cibles[role]
        print(f"Copie de {f.name} ({f.stat().st_size / 1e6:.0f} Mo)…", flush=True)
        r = adb("push", str(f), f"/sdcard/Download/{f.name}")
        if r.returncode:
            raise SystemExit(f"La copie a échoué : {r.stderr.strip()}")
        connus[role] = nouveaux[role]
        memoire.write_text(json.dumps(connus))
    noms = " et ".join(cibles[r].name for r in a_copier)
    print(f"Copié. Dans l'aide, « Ouvrir avec les sons », puis « Sons » : choisis {noms}.")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("scenario")
    a.add_argument("--tout", action="store_true")
    a.add_argument("--sur-le-mac", action="store_true")
    o = a.parse_args()
    cibles = fabriquer(o.scenario)
    if o.sur_le_mac:
        for f in cibles.values():
            print(f"{f} ({f.stat().st_size / 1e6:.0f} Mo)")
    else:
        copier(o.scenario, cibles, o.tout)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArrêté.")
