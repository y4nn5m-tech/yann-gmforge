#!/usr/bin/env python3
"""
plan-secteur-transport.py — l'entrepôt et le hangar, pour le meneur.

    python3 scripts/plan-secteur-transport.py

Produit out/plan-secteur-transport.pdf : une A5 à l'italienne, vue de
dessus, **pour le meneur seul** — comme l'organigramme du transport.

**C'est le lieu 6 du plan de la source, en zone C — « gare et
entrepôts »**, tout au nord-est, à 1,4 km du logement des personnages
et dix-sept minutes de marche. La voie ferrée du mont *(y)* arrive
juste à côté, et les entrepôts du dossier des disparitions *(lieu 7)*
sont les voisins.

**Donc les hauts-fourneaux sont au sud-ouest**, pas au nord : le site
de l'usine est la zone F, de l'autre côté. C'est de ce côté-là que se
lève le reflet orange quand on coule, et c'est la seule lumière de la
nuit.

**Il sert à une chose : la nuit de veille.** Quand les joueurs
demandent où ils se postent, il faut pouvoir répondre en deux secondes
— qui voit quoi, qui entend quoi, et par où on entre dans ce secteur.
Le redessiner à main levée devant eux prend trente secondes et vaut
mieux que trois minutes de description.

Ce que le plan doit rendre lisible, et rien d'autre :

    deux portes forcées l'écurie a derrière elle une porte dont le
                        verrou a été forcé puis replacé — c'est par là
                        qu'on entre chez les bêtes sans passer par le
                        chemin, et c'est un indice de jour autant qu'un
                        abri de nuit
    une seule porte     le hangar aux wagonnets ferme par une barre
                        posée à l'extérieur. Pas de cadenas
    une voie dedans     un embranchement quitte la voie de garage et
                        entre par cette porte. **Les wagonnets sont
                        juste derrière** — le saboteur n'a pas à
                        s'enfoncer dans le bâtiment
    un seul accès       le chemin de la ville, au sud. La voie du mont
                        ferme le secteur au nord. **Ni clôture ni
                        gardien**
    elle monte du sud   Larissa loge au baraquement 5 : elle prend le
                        chemin de la ville, **passe devant l'écurie**,
                        longe le dépôt et coupe vers la porte. Les trois
                        postes sont donc sur son trajet, à des distances
                        différentes — c'est là qu'est le choix
    un seul couvert     la pile de traverses, d'où l'on voit la porte
                        de face à vingt-cinq mètres. Elle passe à côté
    les distances       écurie → dépôt 60 m · dépôt → hangar 40 m ·
                        écurie → hangar 100 m

Échelle approximative : 1 mètre ≈ 2,2 points. Les bâtiments ne sont pas
mesurés, ils sont proportionnés — c'est un croquis, pas un relevé.

Rendu par Chrome — voir scripts/rendu.py.
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import rendu  # noqa: E402

F = (RACINE / "assets" / "fonts").as_uri()

PAPIER = [
    {"doc": "Le plan du secteur transport",
     "papier": "papier blanc", "grammage": "80 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "**pour le meneur seul** · se redessine à main levée devant les joueurs"},
]

HTML = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}

@page {{ size: A5 landscape; margin: 0; }}
*, *::before, *::after {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; color: #241f1a; }}

.p {{ position: relative; width: 210mm; height: 148mm; padding: 8mm 10mm; }}

h1 {{ font-size: 10pt; letter-spacing: .22em; margin: 0 0 1mm; }}
.sous {{ font-size: 7pt; color: #6b6356; letter-spacing: .06em; margin: 0 0 3mm; }}

.plan {{ position: absolute; left: 10mm; top: 18mm; right: 10mm; bottom: 8mm; }}

/* ── les bâtiments ─────────────────────────────────────────────── */
.b {{ position: absolute; border: 1.1px solid #241f1a; background: #fff;
      font-size: 7.4pt; display: flex; align-items: center;
      justify-content: center; text-align: center; line-height: 1.25; }}
.b .pet {{ font-size: 6.2pt; color: #6b6356; }}

/* ── les voies ─────────────────────────────────────────────────── */
.voie {{ position: absolute; height: 0; border-top: 1.1px solid #241f1a; }}
.voie::after {{ content: ""; position: absolute; left: 0; right: 0; top: 1.4mm;
                border-top: 1.1px solid #241f1a; }}
.garage {{ position: absolute; height: 0; border-top: .8px dashed #8a8276; }}

/* l'embranchement qui entre au hangar : les wagonnets roulent sur rail */
.voiev {{ position: absolute; width: 0; border-left: 1.1px solid #241f1a; }}
.voiev::after {{ content: ""; position: absolute; top: 0; bottom: 0; left: 1.4mm;
                 border-left: 1.1px solid #241f1a; }}

/* ── chemins, cotes, repères ───────────────────────────────────── */
.chemin {{ position: absolute; border-top: .9px dotted #8a8276; height: 0; }}
.cheminv {{ position: absolute; border-left: .9px dotted #8a8276; width: 0; }}
.cote {{ position: absolute; font-size: 6.2pt; color: #6b6356;
         letter-spacing: .04em; white-space: nowrap; }}
.lab {{ position: absolute; font-size: 7pt; white-space: nowrap; }}
.lab b {{ letter-spacing: .08em; }}

.tas {{ position: absolute; border: 1px solid #241f1a; background:
        repeating-linear-gradient(45deg, #fff 0 2px, #d8d2c6 2px 4px); }}

.porte {{ position: absolute; background: #8c2b22; }}
.guet {{ position: absolute; border: 1.4px solid #2b3a52; border-radius: 50%;
         color: #2b3a52; font-size: 6.6pt; font-weight: bold;
         display: flex; align-items: center; justify-content: center; }}

.fleche {{ position: absolute; font-size: 7.4pt; color: #241f1a; white-space: nowrap; }}

.leg {{ position: absolute; right: 10mm; bottom: 7mm; font-size: 6.4pt;
        color: #4a443c; line-height: 1.6; text-align: right; }}
.leg .c {{ color: #2b3a52; font-weight: bold; }}
</style></head><body>
<div class="p">
  <h1>ENTREPÔT ET HANGAR — LIEU 6, ZONE C</h1>
  <div class="sous">pour le meneur · la nuit de veille · nord en haut ·
  1,4 km du logement, 17 min</div>

  <div class="plan">

    <!-- la voie du mont, au nord : la zone C est au nord-est du site -->
    <div class="voie" style="left:0mm; top:4mm; width:190mm"></div>
    <div class="fleche" style="left:120mm; top:0mm">→ le mont Magnitnaïa · la MINE (5 km)</div>
    <div class="garage" style="left:20mm; top:11mm; width:170mm"></div>
    <div class="cote" style="left:20mm; top:6.5mm">voie de garage</div>

    <!-- quai -->
    <div class="b" style="left:8mm; top:15mm; width:40mm; height:10mm">
      QUAI de chargement</div>

    <!-- hangar aux wagonnets, au nord-est, contre la voie -->
    <div class="b" style="left:112mm; top:24mm; width:38mm; height:28mm">
      HANGAR<div class="pet">&nbsp;wagonnets</div></div>
    <div class="porte" style="left:111mm; top:36mm; width:1.6mm; height:8mm"></div>
    <div class="lab" style="left:115mm; top:40mm; color:#8c2b22">porte + barre</div>

    <!-- l'embranchement : de la voie de garage à la porte -->
    <div class="voiev" style="left:102mm; top:11mm; height:29mm"></div>
    <div class="voie" style="left:102mm; top:38.6mm; width:10mm"></div>
    <div class="cote" style="left:86mm; top:14mm">embranchement</div>

    <!-- dépôt + cabane + administration -->
    <div class="b" style="left:8mm; top:32mm; width:58mm; height:26mm"></div>
    <div class="lab" style="left:10mm; top:28mm"><b>DÉPÔT</b></div>
    <div class="b" style="left:10mm; top:35mm; width:24mm; height:20mm">
      cabane<div class="pet">&nbsp;Faddei</div></div>
    <div class="b" style="left:38mm; top:35mm; width:26mm; height:20mm">
      admin.<div class="pet">&nbsp;Kazakova<br>Vasyukova</div></div>
    <div class="cote" style="left:8mm; top:59mm">▪ tableau de service (craie)</div>

    <!-- distance dépôt → hangar -->
    <div class="chemin" style="left:66mm; top:30mm; width:46mm"></div>
    <div class="cote" style="left:80mm; top:25mm">40 m</div>

    <!-- pile de traverses -->
    <div class="tas" style="left:80mm; top:56mm; width:18mm; height:9mm"></div>
    <div class="lab" style="left:80mm; top:66mm">traverses</div>
    <div class="chemin" style="left:98mm; top:58mm; width:22mm;
         transform:rotate(-50deg); transform-origin:left"></div>
    <div class="cote" style="left:101mm; top:50mm">25 m</div>

    <!-- écurie, au sud, sur le chemin de la ville -->
    <div class="b" style="left:36mm; top:86mm; width:36mm; height:16mm">
      ÉCURIE<div class="pet">&nbsp;· Plotnikova</div></div>
    <div class="porte" style="left:71mm; top:90mm; width:1.6mm; height:8mm"></div>
    <div class="lab" style="left:76mm; top:99mm; color:#8c2b22">porte<div
      class="pet">&nbsp;sur le chemin</div></div>
    <div class="porte" style="left:35mm; top:90mm; width:1.6mm; height:8mm"></div>
    <div class="lab" style="left:2mm; top:87mm; color:#8c2b22">porte de derrière<div
      class="pet">&nbsp;verrou forcé, replacé</div></div>

    <!-- le chemin de la ville : elle monte par là -->
    <div class="cheminv" style="left:74mm; top:58mm; height:48mm"></div>
    <div class="cote" style="left:60mm; top:70mm">60 m</div>
    <div class="chemin" style="left:74mm; top:58mm; width:44mm;
         transform:rotate(-24deg); transform-origin:left"></div>
    <div class="cote" style="left:84mm; top:44mm">100 m</div>
    <div class="fleche" style="left:36mm; top:108mm">↓ la ville, les baraquements (20 min)</div>
    <div class="lab" style="left:36mm; top:113mm; color:#8c2b22">elle monte par là,
      vers trois heures</div>

    <!-- postes de guet -->
    <div class="guet" style="left:85mm; top:57mm; width:7mm; height:7mm">1</div>
    <div class="guet" style="left:127mm; top:54mm; width:7mm; height:7mm">2</div>
    <div class="guet" style="left:77mm; top:88mm; width:7mm; height:7mm">3</div>

  </div>

  <div class="leg">
    <span class="c">① traverses</span> — la porte de face à 25 m · <b>elle passe à côté</b><br>
    <span class="c">② flanc du hangar</span> — on n'y voit pas la porte, on l'entend ·
    à deux pas de l'angle<br>
    <span class="c">③ mur de l'écurie</span> — on la voit de près, à 100 m de la porte ·
    <b>les bêtes s'agitent</b><br>
    ni clôture ni gardien · le grondement de l'usine couvre les pas<br>
    seule lumière : les hauts-fourneaux, au sud-ouest (zone F)<br>
    <i>croquis : les distances sont écrites, le dessin n'est pas à l'échelle</i>
  </div>
</div>
</body></html>"""

cible = RACINE / "out" / "plan-secteur-transport.pdf"
rendu.pdf(HTML, cible, RACINE)
print(f"· {cible.relative_to(RACINE)}")


# ── la version d'écran, pour l'aide en ligne et les révisions ─────────
# Les mêmes emplacements, en millimètres du plan ci-dessus ; seul le style est celui des dessins.
ENCRE, SOURD, ROUGE, BLEU = "#2B2320", "#6B5A4C", "#B3271E", "#2C3E70"


def px(mm):
    return round(5 + mm * 3.53, 1)


def py(mm):
    return round(62 + mm * 3.53, 1)


def txt(x, y, s, c=ENCRE, taille=19, ancre="start"):
    return (f'<text x="{px(x)}" y="{py(y)}" text-anchor="{ancre}" class="t" '
            f'style="font-size:{taille}px;fill:{c}">{s}</text>')


def bat(x, y, w, h, fond):
    return (f'<rect x="{px(x)}" y="{py(y)}" width="{w * 3.53:.1f}" height="{h * 3.53:.1f}" rx="3" '
            f'fill="{fond}" stroke="{ENCRE}" stroke-width="2.5"/>')


def ligne(points, c, e, plus=""):
    d = "L".join(f"{px(x)} {py(y)}" for x, y in points)
    return f'<path d="M{d}" stroke="{c}" stroke-width="{e}" fill="none" {plus}/>'


def poste(x, y, n):
    return (f'<circle cx="{px(x)}" cy="{py(y)}" r="14" fill="#FFFFFF" stroke="{BLEU}" stroke-width="3.5"/>'
            f'<text x="{px(x)}" y="{py(y) + 7}" text-anchor="middle" class="th" '
            f'style="font-size:20px;fill:{BLEU}">{n}</text>')


POINTS = 'stroke-dasharray="2 6" stroke-linecap="round"'
CHEMIN = [(74, 106), (74, 58), (112, 41)]
ECRAN = "".join([
    # le chemin de la ville, et la voie du mont
    ligne([(74, 118), *CHEMIN[1:]], "#DCCDB2", 17, 'stroke-linejoin="round"'),
    "".join(ligne([(x, 2.6), (x, 6.8)], "#7A4E2C", 4) for x in range(3, 190, 6)),
    ligne([(0, 4), (190, 4)], ENCRE, 2.5), ligne([(0, 5.4), (190, 5.4)], ENCRE, 2.5),
    txt(188, 0.4, "→ la mine, 5 km", ENCRE, 19, "end"),
    ligne([(20, 11), (190, 11)], SOURD, 2, 'stroke-dasharray="8 5"'),
    txt(148, 16.6, "voie de garage", SOURD, 17),
    ligne([(102, 11), (102, 40), (112, 40)], ENCRE, 2.5),
    ligne([(103.4, 11), (103.4, 38.6), (112, 38.6)], ENCRE, 2.5),
    txt(100, 20, "embranchement", SOURD, 17, "end"),
    # le quai, le dépôt
    bat(8, 15, 40, 10, "#E3D8C3"), txt(28, 21.8, "le quai", ancre="middle"),
    txt(8, 30.6, "le dépôt"), bat(8, 32, 58, 26, "#E3D8C3"),
    bat(10, 35, 24, 20, "#FFFFFF"), txt(22, 43.4, "cabane", SOURD, 17, "middle"),
    txt(22, 50, "Faddei", ancre="middle"),
    bat(38, 35, 26, 20, "#FFFFFF"), txt(51, 40.8, "bureau", SOURD, 17, "middle"),
    txt(51, 46.6, "Larissa", ancre="middle"), txt(51, 52.4, "Anna", ancre="middle"),
    txt(8, 63.4, "tableau de service", SOURD, 17),
    # le hangar, un wagonnet juste derrière la porte
    bat(112, 24, 38, 28, "#FFFFFF"), txt(131, 31, "le hangar", SOURD, 17, "middle"),
    txt(131, 37, "Stepan", ancre="middle"),
    f'<path d="M{px(135)} {py(41)}h40l-7 15h-26Z" fill="#8F3F2B"/>'
    f'<circle cx="{px(135) + 13}" cy="{py(46.2)}" r="4.5" fill="{ENCRE}"/>'
    f'<circle cx="{px(135) + 27}" cy="{py(46.2)}" r="4.5" fill="{ENCRE}"/>',
    txt(115, 49, "une barre", ROUGE, 17),
    # les traverses
    "".join(f'<rect x="{px(80)}" y="{py(56 + i * 3)}" width="63.5" height="10.6" fill="#B98350" '
            f'stroke="#5E3F28" stroke-width="2"/>' for i in range(3)),
    txt(80, 70, "les traverses"),
    # l'écurie
    bat(36, 86, 36, 16, "#F1DDBE"), txt(54, 92.6, "l'écurie", SOURD, 17, "middle"),
    txt(54, 98.8, "Zinaida", ancre="middle"),
    txt(33, 92.6, "porte arrière,", ROUGE, 17, "end"), txt(33, 97.6, "forcée", ROUGE, 17, "end"),
    # les portes
    *(ligne([(x, y), (x, y + 8)], ROUGE, 7) for x, y in ((111.8, 36), (71.8, 90), (35.8, 90))),
    # les distances
    ligne([(66, 30), (112, 30)], SOURD, 2, POINTS), txt(80, 28.4, "40 m", SOURD, 17),
    ligne([(98, 58), (112, 42)], SOURD, 2, POINTS), txt(107, 57.6, "25 m", SOURD, 17),
    txt(71, 74, "60 m", SOURD, 17, "end"), txt(80, 47.4, "100 m", SOURD, 17),
    # elle monte par là
    ligne([(74, 116), (74, 58), (109, 42.4)], ROUGE, 3, 'stroke-dasharray="10 7"'),
    ligne([(105.4, 41.6), (109.4, 42.2), (107, 45.6)], ROUGE, 3),
    txt(71, 109, "↓ la ville, vingt minutes", ENCRE, 17, "end"),
    txt(71, 115, "Larissa monte vers trois heures", ROUGE, 17, "end"),
    # les postes
    poste(88.5, 60.5, 1), poste(130.5, 57.5, 2), poste(80.5, 91.5, 3),
    txt(100, 84, "1", BLEU), txt(105, 84, "voit la porte de face, à 25 m", taille=17),
    txt(100, 90.5, "2", BLEU), txt(105, 90.5, "entend la barre, ne voit rien", taille=17),
    txt(100, 97, "3", BLEU), txt(105, 97, "la reconnaît, à 100 m de la porte", taille=17),
    txt(100, 107, "ni clôture ni gardien", SOURD, 17),
    txt(100, 113, "lumière : l'usine, au sud-ouest", SOURD, 17),
])
ecran = RACINE / "scripts" / "dessins-magnitogorsk" / "plan-transport.svg"
ecran.write_text(
    '<svg width="100%" viewBox="0 0 680 490" role="img">'
    "<title>Le plan du secteur transport</title>"
    "<desc>Vu de dessus, le nord en haut : le quai et le dépôt à gauche, le hangar à droite, les "
    "traverses au milieu, l'écurie en bas, sur le chemin de la ville.</desc>\n"
    '<rect x="2" y="2" width="676" height="486" rx="8" fill="#F3EBDC"/>'
    f'<text x="16" y="34" class="th" style="font-size:24px;fill:{ENCRE}">Le secteur transport</text>\n'
    f"{ECRAN}\n</svg>\n", encoding="utf-8")
print(f"· {ecran.relative_to(RACINE)}")
