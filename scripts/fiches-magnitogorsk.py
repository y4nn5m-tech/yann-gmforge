#!/usr/bin/env python3
"""
fiches-magnitogorsk.py — les quatre prétirés et Kassym sur la fiche
alternative de Cthulhu Hack VF, à plastifier en A5.

    python3 scripts/fiches-magnitogorsk.py

Produit out/fiches-magnitogorsk.pdf : cinq pages A4 paysage, une par
personnage. Chaque page se coupe en deux sur les repères : la moitié
gauche (caractéristiques, ressources, Vie, équipement) et la moitié
droite (capacités, notes) font chacune un A5 portrait exact.
**Les deux moitiés se plastifient dos à dos dans la même pochette A5** :
pas d'impression recto-verso, donc pas de décalage entre les faces.

Plastifiée, la fiche se marque au feutre effaçable à l'eau : les dés de
ressource se barrent l'un après l'autre, comme sur la fiche du commerce,
où les dés au-dessus de la valeur de départ sont déjà barrés.

Les valeurs sont relevées sur les fiches du commerce, une à une
(sources/magnitogorsk-pretires/fiche-0{1,3,5,7,9}.png), et recoupées
avec preparation/magnitogorsk/10-personnages.md : les dés de ressource
y sont identiques. Les noms suivent la décision du 16 décembre — Krasnoff,
Volkoff, **Guseff** là où la fiche du commerce dit « Guseva ». La photo
de la fiche du commerce n'est pas reprise : le chevalet la montre.

La fiche vierge est celle de Jean-Baptiste 'jbfr' Fylicz, éditée par les
XII Singes, la même que pour fiches-or-rochelle.py. Elle vit dans
sources/, que git ignore : le script est versionné, sa matière non.
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1700000000")

# Sur quoi ça s'imprime, et où. `python3 scripts/papiers.py` en fait la
# liste de courses — il lit cette constante sans exécuter le script.
PAPIER = [
    {"doc": "Les fiches des prétirés et de Kassym",
     "papier": "papier blanc", "grammage": "80 g", "ou": "imprimerie", "stock": True,
     "format": "A4", "feuilles": 5,
     "note": "à l'italienne, recto seul · couper en deux, plastifier les moitiés "
             "**dos à dos** en pochette A5, en magasin"},
]

RACINE = Path(__file__).resolve().parent.parent
ASSETS = RACINE / "assets"
OUT = RACINE / "out"
FICHE = RACINE / "sources" / "cthulhu-hack" / "fiche-vierge.jpg"

# Positions, en pourcentage de la page A4, relevées sur le scan (les
# mêmes que fiches-or-rochelle.py, sauf le nom et le métier, centrés dans
# le cartouche une fois le filet caché).
CHAMPS = {
    "nom":         (12.0, 9.05, 15.0),
    "metier":      (26.5, 9.05, 13.5),
    "pv":          (5.0, 66.8, 6.0),
    "de_vie":      (20.9, 70.7, 5.0),
    "arme":        (31.5, 66.5, 6.0),
    "mains_nues":  (40.2, 66.5, 6.0),
    "richesse":    (25.3, 76.0, 5.9),
    "equipement":  (6.0, 83.6, 39.0),
    "capacites":   (56.0, 8.5, 38.2),
    "notes":       (56.0, 46.6, 38.2),
}

CARACS = {
    "FOR": (7.7, 26.6), "DEX": (17.4, 26.6),
    "INT": (7.7, 38.1), "CON": (17.4, 38.1),
    "SAG": (7.7, 49.6), "CHA": (17.4, 49.6),
}

RESSOURCES = {"Torche": 26.4, "Bagou": 38.0, "Santé mentale": 49.8}
DES = {"d12": 30.4, "d10": 33.9, "d8": 37.4, "d6": 40.9, "d4": 44.4}
ORDRE = list(DES)

# Ce que la fiche vierge porte et que la fiche du commerce a effacé :
# « Archétype », « Description », « et sortilèges » dans l'en-tête, et le
# filet orné au milieu du cartouche, qui couperait le nom.
# (gauche, haut, largeur, hauteur), en pourcentage.
CACHES = [
    (12.0, 13.6, 6.5, 3.0),
    (32.0, 13.4, 6.8, 3.0),
    (62.7, 4.4, 5.1, 2.1),
    (16.4, 9.4, 17.3, 1.8),
]

PERSONNAGES = [
    {
        "nom": "Borislav Petrenko", "metier": "Bureaucrate",
        "caracs": {"FOR": 12, "DEX": 13, "INT": 14, "CON": 10, "SAG": 12, "CHA": 8},
        "des": {"Torche": "d10", "Bagou": "d6", "Santé mentale": "d8"},
        "pv": 10, "de_vie": "d8", "degats": ("d6", "d4"), "richesse": "d4",
        "equipement": ["Vêtements de ville", "Réserve de tabac (d6)", "Carte du Parti",
                       "Nécessaire d'écriture", "Livre *"],
        "capacites": [
            ("Notes de frais", "une fois par scénario, vous réussissez automatiquement "
                               "un jet de richesse."),
            ("Jargon juridique", "une fois par session, vous convainquez un interlocuteur "
                                 "de la régularité d'une demande."),
            ("Méticuleux", "vous bénéficiez d'un avantage sur vos jets de torche "
                           "impliquant la lecture de documents."),
        ],
        "notes": ["* <i>Nouvelles procédures administratives en vigueur au 1er mai "
                  "1932</i>, 312 pages."],
    },
    {
        "nom": "Sergei Krasnoff", "metier": "Scientifique",
        "caracs": {"FOR": 10, "DEX": 9, "INT": 16, "CON": 10, "SAG": 12, "CHA": 12},
        "des": {"Torche": "d8", "Bagou": "d8", "Santé mentale": "d8"},
        "pv": 10, "de_vie": "d8", "degats": ("d4", "1"), "richesse": "d4",
        "equipement": ["Vêtements chauds", "Livre *", "Flacons à insectes",
                       "Pince à insectes", "Carnet de croquis"],
        "capacites": [
            ("Érudit", "une fois par session, vous réussissez automatiquement un jet "
                       "d'intelligence ou de sagesse."),
            ("Déduction", "une fois par session, vous pouvez demander un indice au MJ "
                          "(à la discrétion de ce dernier)."),
            ("Naturaliste (amateur)", "vous bénéficiez d'un avantage aux jets visant à "
                                      "comprendre un comportement animal."),
        ],
        "notes": ["* <i>Souvenirs entomologiques</i>, VII<sup>e</sup> série, J.-H. Fabre "
                  "(édition anglaise), 396 pages — <b>resté à Leningrad</b>."],
    },
    {
        "nom": "Mikhaïl Voronin", "metier": "Militaire",
        "caracs": {"FOR": 14, "DEX": 14, "INT": 10, "CON": 12, "SAG": 9, "CHA": 10},
        "des": {"Torche": "d8", "Bagou": "d6", "Santé mentale": "d10"},
        "pv": 12, "de_vie": "d8", "degats": ("d8", "d4"), "richesse": "d4",
        "equipement": ["Uniforme de capitaine", "Pistolet Tokarev TT 33 (d8)",
                       "Papiers militaires", "Couteau", "Montre de poche"],
        "capacites": [
            ("Entraîné", "à chaque session, vous réussissez automatiquement votre "
                         "premier test de combat."),
            ("Athlète", "vous bénéficiez d'un avantage sur toutes vos sauvegardes "
                        "athlétiques (grimper, sauter, nager…)."),
            ("Artiste (chant)", "vous bénéficiez d'un avantage lorsque vous divertissez "
                                "un auditoire."),
        ],
        "notes": [],
    },
    {
        "nom": "Alekseï Guseff", "metier": "Ingénieur",
        "caracs": {"FOR": 9, "DEX": 11, "INT": 14, "CON": 10, "SAG": 13, "CHA": 12},
        "des": {"Torche": "d10", "Bagou": "d8", "Santé mentale": "d6"},
        "pv": 12, "de_vie": "d8", "degats": ("d4", "1"), "richesse": "d4",
        "equipement": ["Vêtements chauds", "Carte du Parti", "Nécessaire d'écriture",
                       "Livre *", "Photo de Natacha"],
        "capacites": [
            ("Prudent", "vous bénéficiez d'un avantage sur les tests contre la surprise "
                        "ou les pièges."),
            ("Cartésien", "une fois par session, vous réussissez automatiquement un test "
                          "de santé mentale."),
            ("Inquisiteur", "vous bénéficiez d'un avantage aux tests visant à déterminer "
                            "si l'on vous ment."),
        ],
        "notes": ["* <i>Fondations du Léninisme</i>, Joseph Staline, 164 pages, "
                  "dédicacé."],
    },
    {
        "nom": "Kassym Volkoff", "metier": "Komsomolets",
        "caracs": {"FOR": 8, "DEX": 14, "INT": 14, "CON": 10, "SAG": 12, "CHA": 11},
        "des": {"Torche": "d6", "Bagou": "d8", "Santé mentale": "d10"},
        "pv": 10, "de_vie": "d6", "degats": ("d4", "1"), "richesse": "d4",
        "equipement": ["Vêtements usés", "Bobine de ficelle solide", "Canif",
                       "Carte du Komsomol", "Outils de crochetage"],
        "capacites": [
            ("Crochetage", "vous ouvrez les serrures avec le bagou. En cas d'échec, la "
                           "capacité est perdue pour la session."),
            ("Fougue", "une fois par session, vous réussissez un test sans lancer le dé, "
                       "même pour une ressource épuisée."),
            ("Réseau", "une fois par session, vous évitez les conséquences d'une "
                       "sauvegarde de charisme ratée."),
        ],
        "notes": [],
    },
]

CSS = """
@font-face { font-family:"DejaVuVendored"; font-weight:normal; font-style:normal;
             src:url("fonts/DejaVuSans.ttf") format("truetype"); }
@font-face { font-family:"DejaVuVendored"; font-weight:bold; font-style:normal;
             src:url("fonts/DejaVuSans-Bold.ttf") format("truetype"); }
@font-face { font-family:"DejaVuVendored"; font-weight:normal; font-style:italic;
             src:url("fonts/DejaVuSans-Oblique.ttf") format("truetype"); }
@page { size: A4 landscape; margin: 0; }
body { font-family:"DejaVuVendored"; margin:0; color:#1a2227; }
.fiche { position:relative; width:297mm; height:210mm; overflow:hidden;
         page-break-after:always; }
.fiche:last-child { page-break-after:auto; }
.fond { position:absolute; left:0; top:0; width:297mm; height:210mm; }
.cache { position:absolute; background:#fff; }
.ch { position:absolute; font-size:10pt; line-height:1.3; }
.ch.c { text-align:center; }
.cartouche { font-size:10.5pt; font-weight:bold; }
.carac { position:absolute; width:4%; text-align:center; font-size:15pt;
         font-weight:bold; }
.barre { position:absolute; width:7mm; height:7mm; margin-left:-3.5mm;
         margin-top:-3.5mm; }
.barre::before, .barre::after { content:""; position:absolute; left:-0.6mm; top:3.1mm;
         width:8.2mm; height:0.9mm; background:#1a2227; }
.barre::before { transform:rotate(45deg); }
.barre::after { transform:rotate(-45deg); }
.gros { font-size:14pt; font-weight:bold; }
.equip { columns:2; column-gap:4mm; }
.equip div { margin:0 0 1.6mm 0; break-inside:avoid; }
.cap { margin:0 0 3mm 0; font-size:10.5pt; line-height:1.35; }
.note { margin:0 0 2mm 0; font-size:8.5pt; }
.coupe { position:absolute; left:50%; width:0; height:6mm;
         border-left:0.4pt solid #888; }
"""


def bloc(cle, contenu, classe=""):
    x, y, l = CHAMPS[cle]
    return (f'<div class="ch {classe}" style="left:{x}%;top:{y}%;width:{l}%">'
            f"{contenu}</div>")


def page(p):
    out = [f'<img class="fond" src="file://{FICHE}">']
    for x, y, l, h in CACHES:
        out.append(f'<div class="cache" style="left:{x}%;top:{y}%;width:{l}%;'
                   f'height:{h}%"></div>')

    out.append(bloc("nom", p["nom"], "cartouche c"))
    out.append(bloc("metier", p["metier"], "cartouche c"))

    for nom, valeur in p["caracs"].items():
        x, y = CARACS[nom]
        out.append(f'<div class="carac" style="left:{x - 2}%;top:{y - 1.8}%">'
                   f"{valeur}</div>")

    for ressource, y in RESSOURCES.items():
        depart = ORDRE.index(p["des"][ressource])
        for de in ORDRE[:depart]:
            out.append(f'<div class="barre" style="left:{DES[de]}%;top:{y}%"></div>')

    arme, nu = p["degats"]
    out.append(bloc("pv", f'<span class="gros">{p["pv"]}</span>', "c"))
    out.append(bloc("de_vie", f'<span class="gros">{p["de_vie"]}</span>', "c"))
    out.append(bloc("arme", f'<span class="gros">{arme}</span>', "c"))
    out.append(bloc("mains_nues", f'<span class="gros">{nu}</span>', "c"))
    out.append(bloc("richesse", f'<b>{p["richesse"]}</b>'))

    equip = "".join(f"<div>{e}</div>" for e in p["equipement"])
    out.append(bloc("equipement", f'<div class="equip">{equip}</div>'))

    caps = "".join(f'<div class="cap"><b>{n} :</b> {t}</div>' for n, t in p["capacites"])
    out.append(bloc("capacites", caps))
    if p["notes"]:
        out.append(bloc("notes", "".join(f'<div class="note">{n}</div>'
                                         for n in p["notes"])))

    out.append('<div class="coupe" style="top:0"></div>')
    out.append('<div class="coupe" style="bottom:0"></div>')
    return f'<div class="fiche">{"".join(out)}</div>'


def main():
    try:
        from weasyprint import HTML
    except ImportError:
        print("weasyprint manquant : pip install weasyprint --break-system-packages")
        return 1
    if not FICHE.is_file():
        print(f"fiche vierge absente : {FICHE}")
        return 1

    html = (f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
            f"<style>{CSS}</style></head><body>"
            f'{"".join(page(p) for p in PERSONNAGES)}</body></html>')

    OUT.mkdir(exist_ok=True)
    cible = OUT / "fiches-magnitogorsk.pdf"
    doc = HTML(string=html, base_url=str(ASSETS)).render()
    doc.write_pdf(cible)
    for p in PERSONNAGES:
        if p["pv"] > 8 + int(p["de_vie"][1:]):
            print(f"  INCOHÉRENT {p['nom']} : {p['pv']} PV > 8 + {p['de_vie']}")
    print(f"· fiches-magnitogorsk — {len(PERSONNAGES)} fiches, {len(doc.pages)} page(s)")
    print(f"  {cible}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
