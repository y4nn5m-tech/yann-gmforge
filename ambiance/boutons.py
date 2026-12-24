#!/usr/bin/env python3
"""Sert l'aide au téléphone ; ses boutons jouent les sons sur le Mac.

Une ambiance dure jusqu'à « Couper le son », qui l'éteint en fondu ; la musique continue. Une `duree`
en secondes, dans le .json, l'arrête toute seule. Lancer une autre ambiance remplace la première. La
sirène va jusqu'au bout si on ne la coupe pas.

    python3 ambiance/boutons.py magnitogorsk            séance 1 : « La musique » lance l'ouverture
    python3 ambiance/boutons.py magnitogorsk --piste    autres séances : la piste seule, tout de suite

Le téléphone et le Mac partagent un réseau, celui du partage de connexion par exemple. Rien ne
passe par internet. Les pages sont celles que `build.py` a écrites dans out/.
"""

import argparse
import json
import os
import re
import subprocess
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from ambiance import RACINE, VOLUME_PISTE, Lecteur, Regie, compiler, dire

OUT = RACINE / "out"
QR = OUT / "ambiance-qr"


class Table:
    def __init__(self, conf, lecteur):
        self.conf, self.lecteur = conf, lecteur
        self.regie = Regie(conf, lecteur)
        self.piste_lancee = False

    def lancer_piste(self, ouverture=False):
        """Une seule fois : un second appui ne doit pas faire repartir quatre heures de musique."""
        if self.piste_lancee:
            return
        self.piste_lancee = True
        piste = RACINE / self.conf["piste"]
        if ouverture:
            self.lecteur("ouverture", VOLUME_PISTE, RACINE / self.conf["ouverture"], "|", piste)
        else:
            self.lecteur("piste", VOLUME_PISTE, piste)
        dire(">> l'ouverture, puis la piste" if ouverture else ">> la piste")

    def jouer(self, cle):
        with self.regie.verrou:
            if cle == "musique":
                self.lancer_piste(ouverture=True)
            elif cle == "couper":
                self.lecteur("couper")
                dire(">> couper")
            elif "fond" in self.conf["scenes"].get(cle, {}):
                s = self.conf["scenes"][cle]
                sons = RACINE / self.conf["sons"]
                entree = [sons / s["entree"], "|"] if "entree" in s else []
                self.lecteur("couleur", s["volume"], s.get("duree", 0), *entree, sons / s["fond"])
                dire(f">> {cle}")
            elif cle in self.conf["ponctuels"]:
                self.regie.jouer(cle)
            else:
                return False
        return True


def servir(table, port):
    accueil = table.conf["accueil"]
    pages = re.compile(re.escape(Path(accueil).stem) + r"[\w-]*\.html|assets/[\w./-]+")

    class Requete(SimpleHTTPRequestHandler):
        def __init__(self, *a):
            super().__init__(*a, directory=str(OUT))

        def do_GET(self):
            chemin = self.path.split("?")[0].lstrip("/")
            if chemin in ("", "index.html"):
                self.send_response(302)
                self.send_header("Location", f"/{accueil}")
                self.end_headers()
            elif pages.fullmatch(chemin) and ".." not in chemin:
                super().do_GET()
            else:
                self.send_error(404)

        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            connu = self.path.startswith("/son/") and table.jouer(self.path.removeprefix("/son/"))
            self.send_response(204 if connu else 404)
            self.end_headers()

        def end_headers(self):
            self.send_header("Cache-Control", "no-cache")
            super().end_headers()

        def log_message(self, *a):
            pass

    return ThreadingHTTPServer(("0.0.0.0", port), Requete)


def adresses(port):
    """L'adresse chiffrée d'abord : un téléphone Android ne comprend pas toujours le nom en .local."""
    interfaces = subprocess.run(["ifconfig", "-l"], capture_output=True, text=True).stdout.split()
    locales = []
    for interface in interfaces:
        if interface.startswith(("en", "bridge")):
            ip = subprocess.run(["ipconfig", "getifaddr", interface], capture_output=True, text=True)
            locales += [ip.stdout.strip()] if ip.stdout.strip() else []
    if locales:
        nom = subprocess.run(["scutil", "--get", "LocalHostName"], capture_output=True, text=True)
        locales += [f"{nom.stdout.strip()}.local"] if nom.stdout.strip() else []
    return [f"http://{a}:{port}" for a in locales]


def inviter(port):
    urls = adresses(port)
    if not urls:
        return dire("Le Mac n'est sur aucun réseau : connecte-le au partage du téléphone, puis relance.")
    compiler("qr.swift", QR)
    dire("Avec l'appareil photo du téléphone :")
    subprocess.run([str(QR), urls[0]], check=True)
    dire("Ou à la main : " + "  ou  ".join(urls))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("scenario")
    a.add_argument("--piste", action="store_true")
    a.add_argument("--port", type=int, default=8000)
    a.add_argument("--muet", action="store_true")
    o = a.parse_args()
    conf = json.loads(Path(__file__).with_name(f"{o.scenario}.json").read_text())
    lecteur = Lecteur(o.muet)
    table = Table(conf, lecteur)
    serveur = servir(table, o.port)
    # Le Mac ne doit pas s'endormir pendant la séance.
    subprocess.Popen(["caffeinate", "-i", "-w", str(os.getpid())])
    if o.piste:
        table.lancer_piste()
    inviter(o.port)
    dire("Ctrl-C pour tout arrêter.")
    try:
        serveur.serve_forever()
    except KeyboardInterrupt:
        pass
    lecteur("quitter")


if __name__ == "__main__":
    main()
