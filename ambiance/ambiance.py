#!/usr/bin/env python3
"""Maquette : écoute le meneur, reconnaît la scène, met le son par-dessus la piste.

    python3 ambiance/ambiance.py magnitogorsk            au micro
    python3 ambiance/ambiance.py magnitogorsk --clavier  on tape la narration au lieu de la dire

Tout reste sur le Mac : ni le son ni la transcription ne sont enregistrés.
"""

import argparse
import array
import atexit
import collections
import difflib
import io
import itertools
import json
import math
import queue
import re
import subprocess
import sys
import termios
import threading
import time
import tty
import unicodedata
import urllib.request
import wave
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
LECTEUR = RACINE / "out" / "ambiance-lecteur"
MODELE_WHISPER = RACINE / "sources" / "modeles-whisper" / "ggml-large-v3-turbo-q5_0.bin"
MODELE_SCENE = "qwen2.5:14b"
OLLAMA = "http://127.0.0.1:11434/api/chat"
MOTS_GARDES = 45
MOTS_JUGES = 12
MOTS_NEUFS = 8
OUBLI = 3  # avis « aucune » de suite avant d'oublier une scène vue une seule fois
CONFIRMATIONS = 2
VOLUME_PISTE = 0.5
PORT_WHISPER = 8793
MARGE_VOIX = 12  # écart, en décibels, entre la voix du meneur et ce qu'on ignore
# Ce que Whisper écrit quand personne ne parle.
FANTOMES = ("sous-titr", "sous titr", "amara.org", "merci d'avoir regard", "abonnez-vous")


def mots(texte):
    plat = unicodedata.normalize("NFD", texte.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in plat if not unicodedata.combining(c)))


def contient(texte, phrase, seuil=0.8, intrus=2):
    """Vrai si les mots de la phrase se suivent dans le texte, à une ou deux lettres près.

    Whisper coupe parfois la phrase en plein mot et reprend à la ligne suivante : « Dehors, une
    circonstance » puis « une sirène ». D'où les quelques mots en trop admis entre deux.
    """
    t, p = mots(texte), mots(phrase)

    def pareil(a, b):
        return difflib.SequenceMatcher(None, a, b).ratio() >= seuil

    for debut, mot in enumerate(t):
        if not pareil(mot, p[0]):
            continue
        attendus = iter(p[1:])
        attendu = next(attendus, None)
        for suivant in t[debut + 1 : debut + len(p) + intrus]:
            if attendu is not None and pareil(suivant, attendu):
                attendu = next(attendus, None)
        if attendu is None:
            return True
    return False


def compiler(source, cible):
    source = Path(__file__).with_name(source)
    if not cible.exists() or cible.stat().st_mtime < source.stat().st_mtime:
        cible.parent.mkdir(exist_ok=True)
        subprocess.run(["swiftc", "-O", str(source), "-o", str(cible)], check=True)


class Lecteur:
    def __init__(self, muet=False):
        compiler("lecteur.swift", LECTEUR)
        self.p = subprocess.Popen(
            [str(LECTEUR)] + (["--muet"] if muet else []),
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
        )
        threading.Thread(target=self._erreurs, daemon=True).start()

    def _erreurs(self):
        for ligne in self.p.stdout:
            if ligne.startswith("ERREUR"):
                dire(ligne.strip())

    def __call__(self, *commande):
        self.p.stdin.write(" ".join(map(str, commande)) + "\n")
        self.p.stdin.flush()


class Regie:
    """Décide de ce qui joue. Ne sait ni écouter, ni reconnaître."""

    def __init__(self, conf, lecteur):
        self.scenes, self.ponctuels = conf["scenes"], conf["ponctuels"]
        self.sons = RACINE / conf["sons"]
        self.lecteur = lecteur
        self.scene, self.precedente = None, None
        self.candidate, self.vues, self.rien = None, 0, 0
        self.joues = set()
        self.auto = True
        self.verrou = threading.RLock()

    def proposer(self, nom):
        with self.verrou:
            self.rien = self.rien + 1 if nom not in self.scenes else 0
            if not self.auto or nom == self.scene or self.rien >= OUBLI:
                self.candidate, self.vues = None, 0
            if not self.auto or nom == self.scene or self.rien:
                return
            self.vues = self.vues + 1 if nom == self.candidate else 1
            self.candidate = nom
            if self.vues >= CONFIRMATIONS:
                self.passer(nom)

    def passer(self, nom):
        with self.verrou:
            if nom == self.scene:
                return
            self.precedente, self.scene = self.scene, nom
            self.candidate, self.vues = None, 0
            s = self.scenes.get(nom, {})
            if "fond" in s:
                self.lecteur("fond", s["volume"], self.sons / s["fond"])
            else:
                self.lecteur("silence")
            dire(f">> scène : {nom or 'aucune'}")

    def entendre(self, texte):
        """Les phrases dites telles quelles : une seule fois, et seulement dans leurs scènes."""
        with self.verrou:
            for nom, s in self.ponctuels.items():
                attendu = self.auto and nom not in self.joues and self.scene in s["scenes"]
                if attendu and any(contient(texte, p) for p in s["phrases"]):
                    self.jouer(nom)

    def jouer(self, nom):
        with self.verrou:
            self.joues.add(nom)
            s = self.ponctuels[nom]
            self.lecteur("son", s["volume"], self.sons / s["son"])
            dire(f">> son : {nom}")

    def touche(self, t):
        if t == "0":
            self.passer(None)
        elif t == "r":
            self.passer(self.precedente)
        elif t == "p":
            self.auto = not self.auto
            dire(">> automatique" if self.auto else ">> manuel : l'écoute ne change plus rien")
        for nom, s in self.scenes.items():
            if s["touche"] == t:
                self.passer(nom)
        for nom, s in self.ponctuels.items():
            if s["touche"] == t:
                self.jouer(nom)


def demarrer_ollama():
    """Rend le serveur lancé, ou None s'il tournait déjà."""
    def repond():
        try:
            return urllib.request.urlopen(OLLAMA.replace("/api/chat", "/api/version"), timeout=2)
        except OSError:
            return None

    if repond():
        return None
    p = subprocess.Popen(
        ["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        start_new_session=True,
    )
    for _ in range(40):
        if repond():
            return p
        time.sleep(0.5)
    p.terminate()
    sys.exit("Ollama ne démarre pas")


def reconnaitre(texte, neufs, scenes):
    """La scène où les personnages se trouvent d'après les derniers mots, ou « aucune »."""
    tous = texte.split()
    coupe = max(MOTS_JUGES, neufs)
    avant, maintenant = " ".join(tous[:-coupe]), " ".join(tous[-coupe:])
    liste = "\n".join(f"- {n} : {s['description']}" for n, s in scenes.items())
    corps = {
        "model": MODELE_SCENE,
        "stream": False,
        "keep_alive": "6h",
        "options": {"temperature": 0, "num_predict": 50},
        "format": {
            "type": "object",
            "properties": {
                "lieu": {"type": "string", "enum": [*scenes, "aucune"]},
                "moment": {"type": "string", "enum": ["evoque", "trajet", "sur_place"]},
            },
            "required": ["lieu", "moment"],
        },
        "messages": [
            {
                "role": "system",
                "content": "Un meneur de jeu de rôle parle à ses joueurs. Lieux possibles :\n"
                f"{liste}\n\n"
                "Lis MAINTENANT (AVANT aide seulement à comprendre). La transcription contient "
                "des fautes.\n"
                "D'abord le lieu que MAINTENANT décrit ou nomme, « aucune » si c'est une règle, "
                "un dé, une plaisanterie. Puis le moment :\n"
                "- evoque : on parle du lieu sans y être : on veut y aller, on hésite, on y "
                "renonce, on s'en souvient, un personnage raconte ce qui s'y passe ;\n"
                "- trajet : ils marchent vers un lieu ou le voient de loin ;\n"
                "- sur_place : ils y sont, le meneur décrit ce qu'il y a autour d'eux, ou "
                "quelqu'un leur parle.",
            },
            {"role": "user", "content": f"AVANT : « {avant} »\n\nMAINTENANT : « {maintenant} »"},
        ],
    }
    requete = urllib.request.Request(
        OLLAMA, json.dumps(corps).encode(), {"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(requete, timeout=60) as r:
        avis = json.loads(json.load(r)["message"]["content"])
    if avis["moment"] == "trajet":
        return "ailleurs"
    return avis["lieu"] if avis["moment"] == "sur_place" else "aucune"


class Ecoute:
    """Reçoit le texte au fil de l'eau : phrases exactes tout de suite, scène en arrière-plan."""

    def __init__(self, regie):
        self.regie = regie
        self.fini = []
        self.vus, self.juges = 0, 0  # mots pas encore jugés, mots déjà jugés de la phrase
        self.recent = ""
        self.a_juger = queue.Queue(maxsize=1)
        threading.Thread(target=self._juger, daemon=True).start()

    def recevoir(self, texte, definitif):
        """Un morceau provisoire grandit jusqu'à sa version définitive : on juge les deux."""
        if any(f in texte.lower() for f in FANTOMES):
            return
        phrase = texte.split()
        tout = self.fini + phrase
        self.recent = " ".join(tout[-20:])
        self.regie.entendre(self.recent)
        neufs = self.vus + len(phrase) - self.juges
        if neufs >= MOTS_NEUFS:
            self.vus, self.juges = 0, len(phrase)
            try:
                self.a_juger.get_nowait()
            except queue.Empty:
                pass
            self.a_juger.put((" ".join(tout[-MOTS_GARDES:]), neufs))
        if definitif:
            self.fini = tout[-MOTS_GARDES:]
            self.vus, self.juges = self.vus + len(phrase) - self.juges, 0

    def _juger(self):
        while True:
            texte, neufs = self.a_juger.get()
            debut = time.time()
            try:
                scene = reconnaitre(texte, neufs, self.regie.scenes)
            except OSError as e:
                dire(f"ERREUR Ollama : {e}")
                continue
            dire(f"   [{scene}, {time.time() - debut:.1f} s]")
            self.regie.proposer(scene)
            # La phrase a pu être dite juste avant que sa scène soit reconnue.
            self.regie.entendre(self.recent)


def niveau(bloc):
    """Volume d'un bloc, en décibels."""
    x = array.array("h", bloc)
    return 20 * math.log10(max(1.0, math.sqrt(sum(v * v for v in x) / max(1, len(x)))) / 32768)


class Decoupe:
    """Ne garde que la voix proche du micro, et la coupe aux silences plutôt qu'en plein mot.

    Les joueurs sont plus loin du micro, donc plus faibles : sous le seuil, un bloc est ignoré.
    """

    def __init__(self, seuil):
        self.seuil = seuil
        self.avant = collections.deque(maxlen=3)
        self.voix, self.silence, self.depuis, self.forts = [], 0, 0, 0

    def avaler(self, bloc):
        """Rend (son, définitif) quand il y a quelque chose à transcrire, sinon None."""
        fort = niveau(bloc) >= self.seuil
        if not self.voix:
            self.avant.append(bloc)
            self.forts = self.forts + 1 if fort else 0
            if self.forts == 2:
                self.voix, self.silence, self.depuis = list(self.avant), 0, 0
                self.avant.clear()
                self.forts = 0
            return None
        self.voix.append(bloc)
        self.silence = 0 if fort else self.silence + 1
        self.depuis += 1
        long = len(self.voix)
        # Un mot isolé se transcrit très mal : une phrase courte attend un silence plus long.
        if self.silence >= (6 if long > 40 else 15) or (long > 80 and self.silence >= 2) or long > 140:
            son, self.voix = b"".join(self.voix), []
            return son, True
        if self.depuis >= 10:
            self.depuis = 0
            return b"".join(self.voix), False
        return None


def etalonner(lire):
    """Mesure la voix du meneur pendant cinq secondes et place le seuil en dessous."""
    while True:
        dire(">> Parle normalement pendant cinq secondes, pour que je reconnaisse ta voix…")
        niveaux = sorted(niveau(b) for b in itertools.islice(iter(lire, b""), 50))
        if len(niveaux) < 50:
            return None
        fond, voix = niveaux[5], niveaux[40]
        if voix - fond >= 10:
            dire(f">> C'est bon (voix {voix:.0f} dB, seuil {voix - MARGE_VOIX:.0f} dB).")
            return voix - MARGE_VOIX
        dire(">> Je n'entends pas assez ta voix par rapport au bruit. On recommence.")


def transcrire(son):
    tampon = io.BytesIO()
    with wave.open(tampon, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(16000)
        w.writeframes(son)
    borne = "----ambiance"
    corps = (
        f'--{borne}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\n\r\n'
    ).encode() + tampon.getvalue() + f"\r\n--{borne}--\r\n".encode()
    requete = urllib.request.Request(
        f"http://127.0.0.1:{PORT_WHISPER}/inference", corps,
        {"Content-Type": f"multipart/form-data; boundary={borne}"},
    )
    with urllib.request.urlopen(requete, timeout=60) as reponse:
        return " ".join(json.load(reponse)["text"].split())


def demarrer_whisper(vocabulaire):
    p = subprocess.Popen(
        ["whisper-server", "-m", str(MODELE_WHISPER), "-l", "fr", "-t", "6",
         "--port", str(PORT_WHISPER), "--prompt", vocabulaire],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True,
    )
    atexit.register(p.terminate)
    for _ in range(60):
        try:
            transcrire(bytes(32000))
            return
        except OSError:
            time.sleep(0.5)
    sys.exit("whisper-server ne démarre pas")


class Micro:
    def __init__(self, ecoute, entree):
        self.ecoute, self.entree = ecoute, entree
        self.decoupe = None
        self.a_transcrire = queue.Queue()

    def lancer(self):
        self.p = subprocess.Popen(
            ["ffmpeg", "-v", "error", *self.entree, "-ac", "1", "-ar", "16000",
             "-f", "s16le", "-flush_packets", "1", "-"],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        )
        atexit.register(self.p.terminate)
        threading.Thread(target=self._transcrire, daemon=True).start()
        threading.Thread(target=self._capter, daemon=True).start()

    def _capter(self):
        def lire():
            return self.p.stdout.read(3200)

        seuil = etalonner(lire)
        if seuil is not None:
            self.decoupe = Decoupe(seuil)
            while bloc := lire():
                demande = self.decoupe.avaler(bloc)
                if demande and (demande[1] or self.a_transcrire.empty()):
                    self.a_transcrire.put(demande)
        dire(">> le micro s'est arrêté")

    def _transcrire(self):
        while True:
            son, definitif = self.a_transcrire.get()
            try:
                texte = transcrire(son)
            except OSError as e:
                dire(f"ERREUR transcription : {e}")
                continue
            if not texte or re.fullmatch(r"[\[(*].*[\])*]|[.… ]+", texte):
                continue
            if definitif:
                dire(f"   {texte}")
            self.ecoute.recevoir(texte, definitif)

    def regler(self, pas):
        if self.decoupe:
            self.decoupe.seuil += pas
            dire(f">> seuil {self.decoupe.seuil:.0f} dB")


def dire(texte):
    print(texte, end="\r\n", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("scenario")
    a.add_argument("--clavier", action="store_true")
    a.add_argument("--micro", default="default", help="nom ou numéro du micro")
    a.add_argument("--fichier", help="un enregistrement à la place du micro, pour les essais")
    a.add_argument("--sans-piste", action="store_true")
    a.add_argument("--muet", action="store_true")
    o = a.parse_args()
    if not o.clavier and not MODELE_WHISPER.exists():
        sys.exit(f"Il manque le modèle de transcription : {MODELE_WHISPER}")

    conf = json.loads(Path(__file__).with_name(f"{o.scenario}.json").read_text())
    ollama = demarrer_ollama()
    if ollama:
        atexit.register(ollama.terminate)
    dire("Chargement du modèle…")
    reconnaitre("Bonjour.", 1, conf["scenes"])
    lecteur = Lecteur(o.muet)
    regie = Regie(conf, lecteur)
    ecoute = Ecoute(regie)
    if not o.sans_piste:
        lecteur("piste", VOLUME_PISTE, RACINE / conf["piste"])

    touches = {s["touche"]: n for n, s in (conf["scenes"] | conf["ponctuels"]).items()}
    aide = " · ".join(f"{t} {n}" for t, n in touches.items())
    dire(f"{aide} · 0 aucun fond · r retour · p pause de l'écoute · q quitter")
    dire("+ si des joueurs sont entendus · - si ta voix ne l'est pas")

    if o.clavier:
        for ligne in sys.stdin:
            t = ligne.strip()
            if t == "q":
                break
            regie.touche(t) if len(t) == 1 else ecoute.recevoir(t, definitif=True)
        lecteur("quitter")
        return

    demarrer_whisper(conf["vocabulaire"])
    entree = ["-re", "-i", o.fichier] if o.fichier else ["-f", "avfoundation", "-i", f":{o.micro}"]
    micro = Micro(ecoute, entree)
    micro.lancer()
    reglage = termios.tcgetattr(sys.stdin)
    try:
        tty.setcbreak(sys.stdin)
        while (t := sys.stdin.read(1)) != "q":
            micro.regler({"+": 2, "-": -2}[t]) if t in "+-" else regie.touche(t)
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, reglage)
        lecteur("quitter")


if __name__ == "__main__":
    main()
