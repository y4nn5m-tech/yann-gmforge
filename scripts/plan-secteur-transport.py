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
