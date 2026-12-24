#!/usr/bin/env python3
"""Copie la musique d'une aide dans le téléphone, par le câble USB. Une seule fois : elle ne change guère.

    python3 ambiance/telephone.py magnitogorsk               la copie dans les téléchargements
    python3 ambiance/telephone.py magnitogorsk --sur-le-mac  fabrique le fichier sans le copier

La page « Ouvrir avec les sons » le lit et le garde. La musique ne passe jamais par internet ; les
bruits, eux, sont sur le site (`ambiance/bruits.py`).

Le fichier : la signature, la longueur de l'en-tête, l'en-tête JSON, puis les sons bout à bout.
"""

import argparse
import json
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


def fabriquer(scenario):
    conf = json.loads(Path(__file__).with_name(f"{scenario}.json").read_text(encoding="utf-8"))
    cible = OUT / f"{scenario}-musique.sons"
    date = max(s.stat().st_mtime for s in (RACINE / conf["piste"], RACINE / conf["ouverture"]))
    if not cible.exists() or cible.stat().st_mtime < date:
        with tempfile.TemporaryDirectory() as d:
            musique(scenario, conf, cible, Path(d))
    return cible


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


def copier(cible):
    attendre_le_telephone()
    print(f"Copie de {cible.name} ({cible.stat().st_size / 1e6:.0f} Mo)…", flush=True)
    r = adb("push", str(cible), f"/sdcard/Download/{cible.name}")
    if r.returncode:
        raise SystemExit(f"La copie a échoué : {r.stderr.strip()}")
    print(f"Copié. Dans l'aide, « Ouvrir avec les sons », puis « Sons » : choisis {cible.name}.")


def main():
    a = argparse.ArgumentParser()
    a.add_argument("scenario")
    a.add_argument("--sur-le-mac", action="store_true")
    o = a.parse_args()
    cible = fabriquer(o.scenario)
    if o.sur_le_mac:
        print(f"{cible} ({cible.stat().st_size / 1e6:.0f} Mo)")
    else:
        copier(cible)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nArrêté.")
