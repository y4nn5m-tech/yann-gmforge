"""Vérifie l'index d'un scénario, ou donne les lignes à lire pour une entrée.

    python3 scripts/verifier-index.py <scénario>
    python3 scripts/verifier-index.py <scénario> --entree "La gare" [--entree "Igor"]

Un renvoi s'écrit `fichier` › « Titre » › « Sous-titre » : le fichier sans extension, puis une chaîne
de titres, chacun descendant du précédent. La chaîne peut commencer à n'importe quel niveau.

Sans --entree : contrôle tous les renvois, sort en code 1 si l'un ne mène nulle part.
Avec --entree : prend les titres de l'index qui commencent par ce texte, et donne pour chacun de
leurs renvois le fichier et la plage de lignes de la section, calculée à l'instant.
"""

import argparse
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
# Un titre peut lui-même contenir une citation entre guillemets.
_TITRE = r"«\s*((?:[^«»]|«[^«»]*»)+?)\s*»"
RENVOI = re.compile(r"`([^`]+)`((?:\s*›\s*" + _TITRE.replace("((", "(?:(") + r")+)")
TITRE = re.compile(_TITRE)
ENTETE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")


def normaliser(texte):
    texte = re.sub(r"\{[^}]*\}", "", texte)
    texte = re.sub(r"[*_`]", "", texte)
    return re.sub(r"\s+", " ", texte).strip().lower()


def entetes(lignes):
    return [
        (num, len(m.group(1)), normaliser(m.group(2)))
        for num, ligne in enumerate(lignes, 1)
        if (m := ENTETE.match(ligne))
    ]


def fin_de_section(liste, i, total):
    niveau = liste[i][1]
    for num, n, _ in liste[i + 1 :]:
        if n <= niveau:
            return num - 1
    return total


def trouver(liste, chaine):
    for i, (_, niveau, titre) in enumerate(liste):
        if titre != chaine[0]:
            continue
        if len(chaine) == 1:
            return i
        sous = []
        for j in range(i + 1, len(liste)):
            if liste[j][1] <= niveau:
                break
            sous.append(j)
        trouve = trouver([liste[j] for j in sous], chaine[1:])
        if trouve is not None:
            return sous[trouve]
    return None


def renvois(lignes):
    for num, ligne in enumerate(lignes, 1):
        for m in RENVOI.finditer(ligne):
            yield num, m


def resoudre(dossier, m):
    cible = dossier / f"{m.group(1)}.md"
    if not cible.exists():
        return cible, None
    lignes = cible.read_text(encoding="utf-8").splitlines()
    liste = entetes(lignes)
    i = trouver(liste, [normaliser(t) for t in TITRE.findall(m.group(2))])
    if i is None:
        return cible, None
    return cible, (liste[i][0], fin_de_section(liste, i, len(lignes)))


def controler(dossier, index):
    erreurs, total = [], 0
    for num, m in renvois(index.read_text(encoding="utf-8").splitlines()):
        total += 1
        cible, plage = resoudre(dossier, m)
        if not cible.exists():
            erreurs.append(f"{index.name}:{num} — fichier absent : {m.group(1)}")
        elif plage is None:
            erreurs.append(f"{index.name}:{num} — titre introuvable : {m.group(0)}")
    for e in erreurs:
        print(e)
    print(f"{total} renvois, {len(erreurs)} cassés")
    return not erreurs


def lignes_a_lire(dossier, index, entree):
    lignes = index.read_text(encoding="utf-8").splitlines()
    liste = entetes(lignes)
    cle = normaliser(entree)
    choisies = [i for i, (_, _, t) in enumerate(liste) if t.startswith(cle)]
    if not choisies:
        print(f"Aucune entrée de l'index ne commence par « {entree} »")
        return False
    ok = True
    for i in choisies:
        debut, fin = liste[i][0], fin_de_section(liste, i, len(lignes))
        print(f"## {lignes[debut - 1].lstrip('#').strip()}")
        for num, m in renvois(lignes[debut:fin]):
            cible, plage = resoudre(dossier, m)
            titres = " › ".join(TITRE.findall(m.group(2)))
            if plage is None:
                ok = False
                print(f"   CASSÉ                {m.group(1)} › {titres}")
            else:
                chemin = cible.relative_to(RACINE)
                print(f"{chemin}:{plage[0]}-{plage[1]}   {titres}")
    return ok


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("scenario")
    parser.add_argument("--entree", action="append", default=[])
    args = parser.parse_args()
    dossier = RACINE / "preparation" / args.scenario
    index = sorted(dossier.glob("*-index.md"))
    if not index:
        sys.exit(f"Pas d'index dans {dossier}")
    if args.entree:
        ok = all([lignes_a_lire(dossier, index[0], e) for e in args.entree])
    else:
        ok = controler(dossier, index[0])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
