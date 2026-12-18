#!/usr/bin/env python3
"""
photo-anya.py — la photo d'Anya et de Misha que Krasnoff garde sur lui.

    python3 scripts/photo-anya.py

Produit out/photo-anya.jpg, le tirage recadré et réchauffé, **qui
s'imprime sur la quatrième planche de `planches-photos.py`**, à une place
libre (18 décembre) — lancer ce script avant celui des planches. Produit
aussi out/photo-anya.pdf, deux tirages de 90 × 68 mm, si on la veut au
format d'une photo de portefeuille.

**Le dos s'écrit à la main**, au crayon, de la main d'Anya :
« Серёже — Аня и Миша, лето 1931 ». Une inscription tracée par un vrai
crayon vaut mieux qu'une imprimée, et le papier photo ne passe pas deux
fois dans la Brother.

## L'image

Une vraie photographie d'époque : une femme et un garçon de six à huit
ans qui lisent près d'une fenêtre, à Moscou, fin des années 1920 ou
début des années 1930. Anonymes. Les cheveux relevés de la femme sont
ceux d'Anya à la porte (`30`, scène de Krasnoff : « Tablier, cheveux
relevés »).

    « History of Moscow mothers 03 », Главархив Москвы, photographe
    inconnu — Wikimedia Commons, licence CC BY 4.0.
    https://commons.wikimedia.org/wiki/File:History_of_Moscow_mothers_03.jpg

Téléchargée le 17 décembre dans `sources/magnitogorsk-iconographie/
photo-anya/` (ignoré par git). Recadrée sur les deux personnages,
légèrement réchauffée : un tirage argentique de 1931 n'est pas d'un gris
neutre.

Rendu par Chrome — voir scripts/rendu.py.
"""
import sys
from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
import rendu  # noqa: E402

# Sur quoi ça s'imprime, et où. `python3 scripts/papiers.py` en fait la
# liste de courses — il lit cette constante sans exécuter le script.
# Rien : elle s'imprime sur la quatrième planche de planches-photos.py,
# dont la déclaration compte déjà la feuille.
PAPIER = []

SOURCE = (RACINE / "sources" / "magnitogorsk-iconographie" / "photo-anya"
          / "History_of_Moscow_mothers_03.jpg")
CADRAGE = (360, 200, 1520, 1070)
TIRAGE = RACINE / "out" / "photo-anya.jpg"


def tirer():
    if not SOURCE.exists():
        sys.exit(f"image absente : {SOURCE.relative_to(RACINE)} — voir la docstring")
    im = Image.open(SOURCE).convert("L").crop(CADRAGE)
    im = ImageOps.autocontrast(im, cutoff=0.5)
    im = ImageEnhance.Contrast(im).enhance(0.92)
    chaud = ImageOps.colorize(im, black="#1b1410", white="#f4ecdc", mid="#8a7a66")
    TIRAGE.parent.mkdir(parents=True, exist_ok=True)
    chaud.save(TIRAGE, quality=94)


def html():
    une = """<div class="tirage"><img src="out/photo-anya.jpg"></div>"""
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>
@page {{ size: A4; margin: 15mm; }}
html, body {{ margin: 0; padding: 0; }}
.consigne {{ font: italic 7.4pt serif; color: #7a736a; text-align: center; margin-bottom: 8mm; }}
.rang {{ display: flex; gap: 12mm; justify-content: center; }}
.tirage {{ width: 90mm; height: 68mm; box-sizing: border-box; padding: 3mm;
           background: #fbf8f1; outline: .3px solid #c9c4ba; }}
.tirage img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
</style></head><body>
<div class="consigne">Papier photo mat, à 100 %. Découper au ras du bord blanc. Au dos, au
crayon : « Серёже — Аня и Миша, лето 1931 ».</div>
<div class="rang">{une}{une}</div>
</body></html>"""


tirer()
cible = RACINE / "out" / "photo-anya.pdf"
rendu.pdf(html(), cible, RACINE)
print(f"· {cible.relative_to(RACINE)}")
