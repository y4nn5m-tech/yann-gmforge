#!/usr/bin/env python3
"""
affectations-ouest.py — les deux pièces qui ouvrent les disparitions
par les papiers.

    python3 scripts/affectations-ouest.py

Produit deux fichiers :

    out/affectations-ouest.pdf   le tableau des affectations, A4 à l'italienne
    out/carnet-gordeeva.pdf      son carnet d'écarts, A5

**Les deux se trouvent dans le bureau à cloison de Gordeeva**, aux
entrepôts. Elle a les affectations parce qu'elle réclame du monde chaque
semaine — mais *« Gordeeva ne propose jamais rien »* : il faut les lui
demander. Le carnet, elle le sort de son propre chef l'après-midi, quand
elle est assise ; le matin elle compte des bobines et répond entre deux
chiffres.

## Le tableau

**Ce n'est pas un imprimé du service du personnel, c'est son registre à
elle.** Gordeeva réclame du monde à chaque six-jours : elle tient un tableau
pour savoir qui elle a eu, et pour argumenter quand elle redemande. Même
tiroir, même encre que son carnet d'écarts.

**Il s'imprime rempli, de sa main** : près de deux cents inscriptions,
trop pour les porter au crayon. Ni bandeau, ni numéro
de formulaire : une grille tracée à la règle et ce qu'elle y a écrit.
Les cases vides (un poste qu'on ne lui a pas pourvu) et les deux noms
barrés (un homme remplacé en cours de six-jours) ne sont pas du décor :
ils rendent la grille pénible à lire, comme la note le demande, pour
que la permanence ne saute aux yeux que de qui la cherche.

**La forme du tableau n'est pas négociable**, en revanche. Le document
n'existe que pour permettre un recoupement : voir d'un coup que deux
colonnes ne bougent jamais pendant que les autres tournent. Sur dix-neuf
pages séparées, personne ne le verrait — et la note demande que ce soit
trouvable **en deux minutes** par qui le cherche.

Le retournement du dossier tient là : dans une équipe où tout le monde
tourne, **Zykov et Nikiforov n'ont jamais bougé** — et sur les cinq dates
de plainte, Nikiforov est le seul nom présent à chaque fois. **Rien sur
la feuille ne le souligne** : les joueurs croisent eux-mêmes avec les
dates du dossier `1932-03/ENT`.

## Le carnet

Quatre lignes, et **deux sont postérieures au classement du 28 mars** —
dont un écart sur le convoi du 24 avril. C'est ce qui prouve que le
trafic continue et désamorce le « tout ça est vieux ».

**Il ne se pose pas imprimé** : le MJ le recopie à la main sur un feuillet
volant (17 décembre), plus vrai qu'une page composée. Le PDF sert de
modèle.

Fond blanc : l'impression se fait sur papier déjà jauni.
Rendu par Chrome — voir scripts/rendu.py.
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import rendu  # noqa: E402
from plume import FILTRES, ecrire  # noqa: E402

F = (RACINE / "assets" / "fonts").as_uri()

# Sur quoi ça s'imprime, et où. `python3 scripts/papiers.py` en fait la
# liste de courses — il lit cette constante sans exécuter le script.
PAPIER = [
    {"doc": "Le tableau des affectations",
     "papier": "papier jauni", "grammage": "160 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "à l'italienne · imprimé rempli, de la main du carnet"},
]

# ══════════════════════════════════════════════════════════════════
#  Le tableau
# ══════════════════════════════════════════════════════════════════

_P = "Panfilov"; _Y = "Yegorov"; _L = "Loukine"; _D = "Doubov"
_R = "Romanenko"; _S = "Chiriaev"; _I = "Ivatchenko"; _T = "Tarassov"
_B = "Borodine"; _K = "Kalinine"; _C = "Tchernov"; _Z = "Zotov"
_F = "Fomine"; _G = "Goloubev"
X = None  # poste non pourvu

# Le six-jours : les jours chômés tombent aux 6, 12, 18, 24 et 30, comme
# sur le calendrier de mai que les joueurs ont en main. Une ligne par
# six-jours, nommée par son premier jour ; le 31, hors cycle, va avec le 25.
_MOIS = ["nov.", "déc.", "janv.", "févr.", "mars", "avril"]
PERIODES = [f"{'1ᵉʳ' if j == 1 else j} {m}" for m in _MOIS for j in (1, 7, 13, 19, 25)]
PERIODES.append("1ᵉʳ mai")
PERIODES[PERIODES.index("1ᵉʳ janv.")] = "1ᵉʳ janv. 1932"

# Qui tient chaque poste, à partir de quelle ligne. Le dossier 1932-03/ENT
# fixe la règle : Gordeeva y signale « deux ouvriers remplacés trois fois
# en six mois ». Ce sont les postes 2 et 3, et leurs trois remplacements
# tombent tous avant son audition du 14 mars. Les postes 4 à 6 changent
# une fois, comme partout : personne d'autre que Nikiforov ne tient
# tout le semestre, et personne d'autre n'est là aux cinq convois des
# plaintes (31 déc., 15 janv., 6 févr., 24 févr., 10 mars).
# `True` : remplacé en cours de six-jours, l'ancien est barré.
TITULAIRES = [
    [("1ᵉʳ nov.", _P), ("7 déc.", _Y), ("13 janv.", _L), ("13 févr.", X), ("19 févr.", _D)],
    [("1ᵉʳ nov.", _R), ("25 déc.", _S), ("1ᵉʳ févr.", _I, True), ("7 mars", _T)],
    [("1ᵉʳ nov.", _B), ("13 févr.", _K), ("19 avril", X), ("25 avril", _K)],
    [("1ᵉʳ nov.", _C), ("7 janv.", _Z, True)],
    [("1ᵉʳ nov.", _F), ("25 févr.", X), ("1ᵉʳ mars", _G)],
]


def SEMAINES():
    """(période, les cinq postes) — un nom barré s'écrit (ancien, nouveau)."""
    lignes = []
    for periode in PERIODES:
        postes = []
        for releves in TITULAIRES:
            debuts = [PERIODES.index(r[0]) for r in releves]
            i = max(k for k, d in enumerate(debuts) if d <= PERIODES.index(periode))
            r = releves[i]
            if len(r) == 3 and debuts[i] == PERIODES.index(periode):
                postes.append((releves[i - 1][1], r[1]))
            else:
                postes.append(r[1])
        lignes.append((periode, postes))
    return lignes


# Nikiforov n'a pas de colonne à son nom : il est au poste 1, parmi ceux
# qui tournent. Une colonne « premiers wagons » désignerait ce qu'il faut
# trouver ; la permanence doit se voir à qui descend la colonne.
TETE = ["Six-jours", "Chef d'équipe"] + [f"Poste {i}" for i in range(1, 7)]


def lignes():
    graine = iter(range(500, 2000))

    def main(texte):
        return ecrire(texte, graine=next(graine))

    def case(v):
        if v is None:
            return "<td></td>"
        if isinstance(v, tuple):
            barre, final = v
            return f'<td><span class="barre">{main(barre)}</span> {main(final)}</td>'
        return f"<td>{main(v)}</td>"

    out = [f'<tr class="tete">{"".join(f"<td>{main(t)}</td>" for t in TETE)}</tr>']
    for sem, postes in SEMAINES():
        out.append(f"<tr><td>{main(sem)}</td><td>{main('Zykov')}</td>"
                   f"<td>{main('Nikiforov')}</td>{''.join(case(v) for v in postes)}</tr>")
    return "\n".join(out)


TABLEAU = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A4 landscape; margin: 10mm 14mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: Plume, cursive; color: #1f2c3d; position: relative; }}

/* La grille qu'elle a tirée à la règle : un trait de crayon, rien
   d'autre. Pas de bandeau, pas de numéro de formulaire — ce n'est pas
   un imprimé du service du personnel, c'est son registre à elle, du
   même tiroir que son carnet d'écarts. */
table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
td {{ border: .55px solid #9aa4b0; height: 5.55mm; padding: 0 1.6mm;
      vertical-align: middle; font-size: 11pt; line-height: 1; white-space: nowrap; overflow: hidden; }}
/* Remplacé en cours de semaine : un trait de travers, et le nouveau à côté. */
.barre {{ position: relative; display: inline-block; }}
.barre::after {{ content: ""; position: absolute; left: -1px; right: -1px; top: 52%;
                 border-top: 1px solid #1f2c3d; transform: rotate(-2deg); }}
/* Le trait du haut et celui de gauche sont appuyés : c'est par là
   qu'on commence quand on trace. */
tr:first-child td {{ border-top-width: 1.1px; }}
td:first-child {{ border-left-width: 1.1px; }}
/* La ligne d'en-tête : ses intitulés, de la même main. */
tr.tete td {{ height: 8mm; border-bottom-width: 1.1px; }}

</style></head><body>

{FILTRES}
<table>
<colgroup><col style="width:11%"><col style="width:12.7%"><col style="width:12.7%">
<col style="width:12.7%"><col style="width:12.7%"><col style="width:12.7%">
<col style="width:12.7%"><col style="width:12.8%"></colgroup>
{lignes()}
</table>

</body></html>"""

# ══════════════════════════════════════════════════════════════════
#  Le carnet d'écarts
# ══════════════════════════════════════════════════════════════════

ECARTS = [
    ("14.I", "n°7", "2 bobines de câble", "tr. du 11"),
    ("23.III", "n°7", "1 lot d'ampoules, 6 m de gaine", "tr. du 20"),
    ("11.IV", "n°7", "4 bobines, 1 boîte de fusibles", "tr. du 8"),
    ("27.IV", "n°7", "9 m de gaine, 2 lots d'ampoules", "tr. du 24"),
]

CARNET = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A5; margin: 14mm 15mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: Plume, cursive; font-size: 14.5pt; line-height: 9mm;
        color: #1f2c3d; position: relative; }}

/* Pas de réglure : calée au millimètre elle dérive quand même sous le
   rendu, et une ligne qui ne tombe pas sous le texte se voit plus
   qu'elle ne sert. Reste le filet de marge, qui dit « carnet ». */
.marge {{ position: absolute; left: 11mm; top: 0; bottom: 0; width: .3mm;
          background: #d9b7b7; opacity: .8; }}

.dedans {{ position: relative; padding-left: 4mm; }}
.titre {{ font-size: 16pt; margin-bottom: 9mm; display: inline-block;
          border-bottom: .7px solid #41536b; padding-bottom: .6mm; }}
.l {{ margin-bottom: 0; white-space: nowrap; }}
.l .d {{ display: inline-block; width: 14mm; }}
.l .o {{ display: inline-block; width: 10mm; }}
.trait {{ border-top: .5px solid #93a3b5; width: 58%; margin: 9mm 0 0; }}
.fin {{ font-size: 14pt; padding-top: 4mm; }}
</style></head><body>

{FILTRES}
<div class="marge"></div>

<div class="dedans">
  <div class="titre">{ecrire("Manques constatés — entrepôt 7", graine=71,
                             amplitude=1.1)}</div>

  {"".join(f'<div class="l"><span class="d">{ecrire(d, graine=80 + i)}</span>'
           f'<span class="o">{ecrire(o, graine=90 + i)}</span>'
           f'{ecrire(q, graine=100 + i, amplitude=1.1)} '
           f'<i>{ecrire("(" + c + ")", graine=110 + i)}</i></div>'
           for i, (d, o, q, c) in enumerate(ECARTS))}

  <div class="trait"></div>
  <div class="fin">{ecrire("Plus rien transmis depuis mars.", graine=72, amplitude=1.2)}<br>
  {ecrire("Je note, c'est tout.", graine=73, amplitude=1.2)}</div>
</div>

</body></html>"""


def main():
    for nom, html in (("affectations-ouest", TABLEAU), ("carnet-gordeeva", CARNET)):
        cible = RACINE / "out" / f"{nom}.pdf"
        rendu.pdf(html, cible, RACINE)
        print(f"· {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
