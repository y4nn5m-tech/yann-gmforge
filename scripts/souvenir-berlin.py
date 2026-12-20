#!/usr/bin/env python3
"""
souvenir-berlin.py — la carte de participant que Krasnoff a gardée de Berlin.

    python3 scripts/souvenir-berlin.py

Produit out/souvenir-berlin.pdf : une A4 portant les deux faces d'une
carte de 95 × 135 mm, côte à côte.

**Le montage.** Découper le rectangle entier (190 × 135), plier sur le
pointillé du milieu **face imprimée dehors**, coller l'intérieur. On
obtient une carte épaisse, recto-verso, qui se retourne comme une page.

## Ce que c'est

La préparation dit « congrès de Berlin, 1927 » (`10`, « Les personnes
qui comptent ») : c'est là que Krasnoff a rencontré Werner Halle. **Aucun
congrès international de mécanique, de chemins de fer ni d'énergie ne
s'est tenu à Berlin en 1927** (recherche du 17 décembre). La carte est
donc celle de la manifestation réelle la plus proche, qui convient à un
ingénieur des transports :

    Werkstoffschau und Werkstofftagung, Berlin, ouverte le 22 octobre
    1927 — VDI, Verein deutscher Eisenhüttenleute, Deutsche Gesellschaft
    für Metallkunde, ZVEI, par une Werkstoff-Tagung G.m.b.H. installée
    à l'Ingenieurhaus. Environ 7 200 auditeurs aux conférences, « de
    l'intérieur et de l'étranger ».
    Stahl und Eisen n° 42 et n° 51, 1927 (delibra.bg.polsl.pl).

Une manifestation nationale ouverte aux étrangers, pas un congrès
international : « congrès » est le mot de Krasnoff, pas celui de la carte.

## Pourquoi elle vaut la peine

**Le recto est un souvenir, le verso est une pièce à charge.** Au dos,
au crayon, d'une autre main que la sienne, l'adresse de Werner Halle à
Charlottenburg. En 1932, après le procès du « Parti industriel » (1930),
un ingénieur qui garde dans son portefeuille l'adresse d'un Allemand
tient une phrase toute prête pour qui le fouille. Accepté le 17 décembre.

## Inventé

Le numéro de la carte, la date du tampon, l'adresse de Halle (la rue
existe, le numéro est inventé), la mention « Berlin NW 7 » — supposée
d'après l'adresse de l'Ingenieurhaus, non vérifiée. La forme : aucune
carte de 1927 n'a été trouvée en image ; le format (environ 14 × 10 cm,
carton) et la composition en Antiqua, allemand seul, suivent les cartes
de participant de l'époque conservées au DHM.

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
    {"doc": "La carte de participant de Krasnoff (Berlin 1927)",
     "papier": "Mi-Teintes ivoire", "grammage": "160 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "recto seul, à 100 % · plier au milieu face imprimée dehors, coller l'intérieur"},
]

NUMERO = "3418"
TAMPON = "24. OKT. 1927"

HTML = f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A4; margin: 12mm 10mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; color: #26241f; }}

.consigne {{ font-size: 7.4pt; color: #7a736a; font-style: italic; text-align: center;
             margin-bottom: 6mm; line-height: 1.5; }}

.carte {{ display: flex; width: 190mm; height: 135mm; border: .6px solid #a9a49a; }}
.face {{ position: relative; width: 95mm; height: 135mm; box-sizing: border-box;
         padding: 7mm 7.5mm; }}
.face.r {{ border-right: .5px dashed #9a958b; }}

.cadre {{ height: 100%; box-sizing: border-box; border: 1.6px solid #2b2924;
          outline: .5px solid #2b2924; outline-offset: -2.4mm;
          padding: 6mm 6mm 5mm; display: flex; flex-direction: column; }}

.ev {{ text-align: center; font-size: 8.6pt; font-weight: bold; letter-spacing: .12em;
       line-height: 1.45; }}
.ville {{ text-align: center; font-size: 15pt; font-weight: bold; letter-spacing: .2em;
          margin: 1.6mm 0 2.4mm; }}
.filet {{ border-top: .6px solid #2b2924; width: 22mm; margin: 0 auto 2.4mm; }}
.orga {{ text-align: center; font-size: 5.8pt; line-height: 1.5; color: #3b3832; }}
h1 {{ text-align: center; font-size: 13pt; letter-spacing: .26em; font-weight: bold;
      margin: 6mm 0 1mm; }}
.nr {{ text-align: center; font-size: 9pt; letter-spacing: .08em; margin-bottom: 5mm; }}
.nr b {{ color: #8c2f25; font-size: 11pt; letter-spacing: .12em; }}

.champ {{ font-size: 7pt; margin-bottom: 3mm; }}
.champ .val {{ font-family: Plume, cursive; font-size: 13pt; color: #22325a;
               border-bottom: .5px dotted #6d685f; display: block; padding: 0 1mm;
               min-height: 6mm; line-height: 1.3; }}
.mention {{ font-size: 6.4pt; line-height: 1.5; text-align: center; margin-top: 3mm; }}
.pied {{ margin-top: auto; text-align: center; font-size: 5.8pt; letter-spacing: .05em;
         color: #3b3832; }}

svg.tampon {{ position: absolute; width: 33mm; height: 22mm; right: 11mm; bottom: 12mm;
              transform: rotate(-9deg); mix-blend-mode: multiply; }}

/* ── le verso ─────────────────────────────────────────────── */
.verso .cadre {{ border-width: .6px; outline: none; }}
.verso h2 {{ text-align: center; font-size: 7pt; letter-spacing: .2em; font-weight: normal;
             margin: 0 0 4mm; color: #3b3832; }}
.lignes {{ flex: 1; background: repeating-linear-gradient(to bottom, transparent 0,
           transparent 7.6mm, #b9b4aa 7.6mm, #b9b4aa 7.9mm); }}
.crayon {{ font-family: Plume, cursive; color: #55534f; font-size: 13.4pt;
           line-height: 7.9mm; padding: .6mm 2mm 0; }}
.crayon .k {{ font-size: 12pt; color: #5d5b57; display: block; margin-top: 7.9mm; }}
</style></head><body>
{FILTRES}
<svg width="0" height="0" style="position:absolute">
 <defs>
  <filter id="encre" x="-20%" y="-20%" width="140%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="1.05" numOctaves="3" seed="23" result="b"/>
    <feDisplacementMap in="SourceGraphic" in2="b" scale="2.1"
                       xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11" result="t"/>
    <feColorMatrix in="t" type="matrix"
      values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 -0.3" result="m"/>
    <feComposite in="d" in2="m" operator="out"/>
  </filter>
 </defs>
</svg>

<div class="consigne">Découper le rectangle entier, plier sur le pointillé <b>face imprimée
dehors</b>, coller l'intérieur. Sur le Mi-Teintes ivoire.</div>

<div class="carte">
 <div class="face r"><div class="cadre">
  <div class="ev">WERKSTOFFSCHAU<br>UND WERKSTOFFTAGUNG</div>
  <div class="ville">BERLIN 1927</div>
  <div class="filet"></div>
  <div class="orga">Veranstaltet vom Verein deutscher Ingenieure, dem Verein deutscher
   Eisenhüttenleute, der Deutschen Gesellschaft für Metallkunde und dem Zentralverband
   der deutschen elektrotechnischen Industrie</div>

  <h1>TEILNEHMERKARTE</h1>
  <div class="nr">Nr. <b>{NUMERO}</b></div>

  <div class="champ">für Herrn
   <span class="val">{ecrire("Ing. S. P. Krassnow", graine=901, encre=True, amplitude=.8)}</span></div>
  <div class="champ">aus
   <span class="val">{ecrire("Leningrad (U.d.S.S.R.)", graine=902, encre=True, amplitude=.8)}</span></div>

  <div class="mention">Berechtigt zum Besuch der Vorträge und der Werkstoffschau.<br>
   Nicht übertragbar. — Auf Verlangen vorzuzeigen.</div>

  <div class="pied">WERKSTOFF-TAGUNG G. M. B. H. · BERLIN NW 7 · INGENIEURHAUS</div>
 </div>

  <svg class="tampon" viewBox="0 0 300 200" xmlns="http://www.w3.org/2000/svg">
   <g filter="url(#encre)" fill="#5b3f7a">
    <g fill="none" stroke="#5b3f7a">
     <ellipse cx="150" cy="100" rx="140" ry="90" stroke-width="5"/>
     <ellipse cx="150" cy="100" rx="122" ry="74" stroke-width="2"/>
    </g>
    <text x="150" y="72" font-size="17" letter-spacing="1.5" text-anchor="middle"
          font-family="PT" font-weight="bold">WERKSTOFFTAGUNG</text>
    <text x="150" y="111" font-size="25" letter-spacing="2" text-anchor="middle"
          font-family="PT" font-weight="bold">{TAMPON}</text>
    <text x="150" y="143" font-size="17" letter-spacing="4" text-anchor="middle"
          font-family="PT">BERLIN</text>
   </g>
  </svg>
 </div>

 <div class="face verso"><div class="cadre">
  <h2>RAUM FÜR VERMERKE</h2>
  <div class="lignes"><div class="crayon">
   {ecrire("Dipl.-Ing. Werner Halle", graine=911, amplitude=1.5)}<br>
   {ecrire("Bln.-Charlottenburg", graine=912, amplitude=1.5)}<br>
   {ecrire("Knesebeckstr. 21", graine=913, amplitude=1.5)}<br>
   {ecrire("— schreiben Sie mir! W.H.", graine=914, amplitude=1.6)}
   <span class="k">{ecrire("Халле — тормоза, писать", graine=915, amplitude=1.1)}</span>
  </div></div>
 </div></div>
</div>

</body></html>"""

cible = RACINE / "out" / "souvenir-berlin.pdf"
rendu.pdf(HTML, cible, RACINE)
print(f"· {cible.relative_to(RACINE)}")
