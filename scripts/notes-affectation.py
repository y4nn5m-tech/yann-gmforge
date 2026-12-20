#!/usr/bin/env python3
"""
notes-affectation.py — les quatre notes d'affectation.

    python3 scripts/notes-affectation.py

Produit out/notes-affectation.pdf : une A4, quatre A6 à découper, **une
par joueur**. Chacune va dans l'enveloppe à son prénom, avec la fiche,
le background et les papiers du personnage : c'est elle qui lui apprend
qui il joue (`preparation/magnitogorsk/30-scenes-introduction.md`,
« 0. Avant la première scène », décidé le 20 décembre).

**Le prénom du joueur s'écrit à la main**, sur la ligne laissée en
blanc : le régime affecte un citoyen, pas un personnage.

Le texte est celui validé le 20 décembre. **Inventés** : le service du
tampon (« bureau d'enregistrement et de répartition ») et la signature,
illisible exprès.

Rendu par Chrome : le tampon a besoin de textPath et de feTurbulence.
"""
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import rendu  # noqa: E402
from plume import FILTRES, ecrire  # noqa: E402

ROLES = [
    "PETRENKO Borislav, bureaucrate",
    "KRASNOFF Sergeï, scientifique",
    "VORONIN Mikhaïl, militaire",
    "GUSEFF Alekseï, ingénieur",
]

# Sur quoi ça s'imprime, et où. `python3 scripts/papiers.py` en fait la
# liste de courses — il lit cette constante sans exécuter le script.
PAPIER = [
    {"doc": "Les quatre notes d'affectation",
     "papier": "papier blanc", "grammage": "120 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "quatre A6 à découper · une par enveloppe d'attribution"},
]

F = (RACINE / "assets" / "fonts").as_uri()

TAMPON = """
<svg class="tampon" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <path id="haut{n}" d="M 18,100 A 82,82 0 0 1 182,100"/>
  <path id="bas{n}"  d="M 24,100 A 76,76 0 0 0 176,100"/>
  <filter id="encre{n}" x="-20%" y="-20%" width="140%" height="140%">
    <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" seed="{g1}" result="b"/>
    <feDisplacementMap in="SourceGraphic" in2="b" scale="2.1"
                       xChannelSelector="R" yChannelSelector="G" result="d"/>
    <feTurbulence type="fractalNoise" baseFrequency="0.055" numOctaves="2" seed="{g2}" result="t"/>
    <feColorMatrix in="t" type="matrix"
      values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 -0.28" result="m"/>
    <feComposite in="d" in2="m" operator="out"/>
  </filter>
 </defs>
 <g filter="url(#encre{n})" fill="#2b4a8c">
  <g fill="none" stroke="#2b4a8c">
    <circle cx="100" cy="100" r="92" stroke-width="4.6"/>
    <circle cx="100" cy="100" r="80" stroke-width="1.7"/>
  </g>
  <text font-size="11.6" letter-spacing="1.2" font-family="PT">
    <textPath href="#haut{n}" startOffset="50%" text-anchor="middle">
      УЧЁТНО-РАСПРЕДЕЛИТЕЛЬНЫЙ ОТДЕЛ
    </textPath>
  </text>
  <text font-size="11.4" letter-spacing="2.4" font-family="PT">
    <textPath href="#bas{n}" startOffset="50%" text-anchor="middle">
      ★ МОСКВА ★ 1932 ★
    </textPath>
  </text>
  <text x="100" y="108" font-size="30" letter-spacing="3" text-anchor="middle"
        font-family="PT" font-weight="bold">ОГПУ</text>
 </g>
</svg>"""


def note(n, role):
    tampon = TAMPON.format(n=n, g1=31 + n, g2=47 + n)
    signature = ecrire("Кзрнв", graine=301 + n, encre=True, amplitude=1.7)
    return f"""<div class="note">
  <h1>AFFECTATION</h1>
  <p class="appel">Citoyen <span class="blanc"></span>,</p>
  <p>Par décision de l'autorité compétente, vous êtes affecté au rôle de <b>{role}</b>.</p>
  <p>Les pièces jointes vous sont confiées. Vous en répondez.</p>
  <p>Aucune réclamation ne sera reçue.</p>
  <div class="bas">
    <div class="date">Moscou, le 25 avril 1932</div>
    <div class="plume sign">{signature}</div>
  </div>
  {tampon}
</div>"""


HTML = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@font-face {{ font-family: Machine; src: url({F}/SpecialElite-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A4; margin: 0; }}
html, body {{ margin: 0; padding: 0; }}
body {{ display: grid; grid-template-columns: 105mm 105mm; grid-template-rows: 148.5mm 148.5mm;
        width: 210mm; height: 297mm; font-family: Machine, serif; color: #1a1713; }}

.note {{ position: relative; box-sizing: border-box; padding: 16mm 12mm 12mm;
         border: .3px dashed #bbb; font-size: 10.4pt; line-height: 1.5; }}
h1 {{ font-family: PT, serif; font-size: 13pt; font-weight: normal; letter-spacing: .3em;
      text-align: center; margin: 0 0 9mm; border-bottom: 1.6px solid #1a1713;
      padding-bottom: 2mm; }}
p {{ margin: 0 0 4mm; }}
.appel {{ margin-bottom: 6mm; }}
.blanc {{ display: inline-block; width: 42mm; border-bottom: .6px solid #1a1713; }}
.bas {{ position: absolute; left: 12mm; right: 12mm; bottom: 14mm;
        display: flex; justify-content: space-between; align-items: flex-end; }}
.date {{ font-size: 9pt; }}
.plume {{ font-family: Plume, cursive; color: #233a66; }}
.sign {{ font-size: 22pt; transform: rotate(-6deg); }}
svg.tampon {{ position: absolute; width: 30mm; height: 30mm; right: 14mm; bottom: 15mm;
              transform: rotate(-14deg); opacity: .55; mix-blend-mode: multiply; }}
</style></head><body>
{FILTRES}
{"".join(note(i, r) for i, r in enumerate(ROLES))}
</body></html>"""

cible = RACINE / "out" / "notes-affectation.pdf"
rendu.pdf(HTML, cible, RACINE)
print(f"· {cible.relative_to(RACINE)}")
