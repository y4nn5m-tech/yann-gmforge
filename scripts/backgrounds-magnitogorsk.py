#!/usr/bin/env python3
"""
backgrounds-magnitogorsk.py — les quatre backgrounds des prétirés en A5.

    python3.14 scripts/backgrounds-magnitogorsk.py

Produit out/backgrounds-magnitogorsk.pdf : quatre pages A4 paysage, une
par prétiré. À gauche le recto d'un A5 (la photo, le bandeau, le début
du texte), à droite son verso (la suite). Couper la feuille en deux, et
plastifier les deux moitiés dos à dos en pochette A5, comme les fiches :
pas d'impression recto-verso, donc pas de décalage entre les faces.

Les backgrounds s'imprimaient au dos des anciennes fiches A4. Les fiches
sont passées en A5 plastifié, et leurs deux faces sont prises (17
décembre) : le background devient une feuille à part, au même format.

Les pages sont celles du commerce : les impaires portent les versions
masculines, et leurs noms sont déjà Krasnoff, Voronin, Guseff. **Le texte
garde son corps d'origine, 11 points** : la page du commerce réduite
d'un bloc en A5 tombait à 8, trop petit à la table (17 décembre). La photo
et le bandeau sont réduits à 71 %, comme le format ; le texte est relu
dans le PDF (pdftotext, césures recollées) et recomposé en Palatino, dont
Book Antiqua est le clone.

**Sauf celle de Guseff, qui est refaite** (17 décembre). Celle du
commerce s'intitule « L'agent officieux » et raconte la Guépéou : posée
à côté de sa fiche, elle se lit de la chaise voisine. Celle-ci raconte
sa couverture — l'ingénieur du Bureau de la Logistique Industrielle,
comme sa fiche le dit. La page du commerce ne se remet pas : l'aparté lui
dit sa vraie mission de vive voix, avec la note de l'officier traitant
(décidé le 17 décembre). Même photo, même bandeau, même
longueur : le titre est recomposé avec les lettres mêmes des bandeaux du
commerce (le R vient de celui de Petrenko).

Le PDF du commerce vit dans sources/, que git ignore : le script est
versionné, sa matière non.
"""
import os
import subprocess
import sys
from pathlib import Path

os.environ.setdefault("SOURCE_DATE_EPOCH", "1700000000")

from weasyprint import HTML  # noqa: E402  (après SOURCE_DATE_EPOCH)

# Sur quoi ça s'imprime, et où. `python3 scripts/papiers.py` en fait la
# liste de courses — il lit cette constante sans exécuter le script.
PAPIER = [
    {"doc": "Les backgrounds des prétirés",
     "papier": "papier blanc", "grammage": "80 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 4,
     "note": "à l'italienne, recto seul, à 100 % · couper en deux, "
             "plastifier les moitiés **dos à dos** en pochette A5"},
]

RACINE = Path(__file__).resolve().parent.parent
OUT = RACINE / "out"
BACKGROUND = RACINE / "sources" / "magnitogorsk-pretires" / "Prétirés - Background.pdf"
PAGES_DU_COMMERCE = [1, 3, 5, 7]   # Petrenko, Krasnoff, Voronin, Guseff
RASTER = OUT / "_backgrounds-magnitogorsk"

CSS = """
@page { size: A4 landscape; margin: 0; }
body { margin: 0; }
.feuille { width: 297mm; height: 210mm; display: flex; page-break-after: always; }
.feuille:last-child { page-break-after: auto; }
.feuille img { width: 148.5mm; height: 210mm; display: block; }
"""


def pages():
    if not BACKGROUND.is_file():
        sys.exit(f"source absente : {BACKGROUND}")
    RASTER.mkdir(parents=True, exist_ok=True)
    faites = []
    for p in PAGES_DU_COMMERCE:
        base = RASTER / f"p{p:02d}"
        subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile",
                        "-f", str(p), "-l", str(p), str(BACKGROUND), str(base)], check=True)
        faites.append(base.with_suffix(".png"))
    return faites


BANDEAU = (1762, 1878)   # px à 300 dpi : la bande du titre, sous la photo
TITRE = "ALEKSEI GUSEFF – 30 ANS – L'INGENIEUR"
COUVERTURE = [
    "Moscovite de naissance, Alekseï a quinze ans quand la Révolution éclate. Adolescent "
    "sans direction, il trouve dans l'agitation de ces années-là une raison d'être : il court "
    "les rues de la capitale pour porter des plis aux comités bolcheviques et gagne l'estime "
    "de militants plus âgés, qui le poussent à reprendre ses études. La guerre civile "
    "terminée, il entre à l'École technique supérieure de Moscou, dont il sort ingénieur, "
    "spécialisé dans les transports et l'organisation industrielle.",
    "En 1928, il rejoint le Bureau de la Logistique Industrielle, un service chargé de "
    "planifier l'acheminement des matériaux et des machines vers les grands chantiers du plan "
    "quinquennal. Depuis trois ans, son dossier principal s'appelle Magnitogorsk : il a suivi "
    "la construction du combinat depuis son bureau, épluché les plans, les tableaux de "
    "livraison et les rapports de la direction, sans jamais avoir mis les pieds dans l'Oural. "
    "Il connaît la ville comme on la connaît depuis la capitale : sur le papier, jusque dans "
    "ses moindres chiffres. Ses notes de synthèse remontent jusqu'au commissariat du peuple "
    "à l'Industrie lourde, sans que son nom y figure jamais.",
    "Membre du Parti depuis ses vingt ans, Alekseï est un fonctionnaire discret, méthodique "
    "et poli, que ses collègues décrivent comme fiable plutôt que brillant. Esprit cartésien, "
    "prudent jusqu'à la méfiance, il écoute plus qu'il ne parle, prend des notes en toute "
    "circonstance et a la réputation de ne jamais égarer un document. On lui confie volontiers "
    "les dossiers délicats, ceux où un chiffre mal recopié coûte un mois de retard à un "
    "chantier. Il parle volontiers de "
    "son travail, beaucoup moins de lui-même.",
    "Lorsqu'on lui annonce qu'il est détaché pour trois semaines auprès d'une commission "
    "envoyée à Magnitogorsk, il y voit l'occasion de confronter enfin ses tableaux à la "
    "réalité du terrain. Il a consacré les deux jours qui précédaient son départ à relire ses "
    "dossiers et à préparer soigneusement sa valise.",
    "En dehors du bureau, Alekseï nourrit une passion qui amuse ses collègues : les chemins "
    "de fer. Il collectionne les indicateurs horaires et peut réciter de mémoire les "
    "correspondances du Transsibérien. La semaine de train qui l'attend jusqu'à l'Oural est "
    "pour lui presque une récompense.",
]
CSS_A5 = """
@page { size: A5; margin: 12mm 0 13mm; }
@page :first { margin-top: 0; }
body { margin: 0; }
.tete { width: 148mm; display: block; margin-bottom: 3mm; }
.texte { padding: 0 12.5mm; font-family: Palatino; font-size: 11pt; line-height: 14pt;
         color: #231f20; text-align: justify; hyphens: auto; }
p { margin: 0 0 6pt; text-indent: 14.2pt; orphans: 2; widows: 2; }
"""
HAUT_DE_PAGE = 1880       # px à 300 dpi : la photo et le bandeau, marges comprises


def _segments(bande):
    """Les colonnes d'encre de la bande du titre : une lettre par segment."""
    from PIL import ImageOps
    encre = ImageOps.invert(bande).point(lambda v: 255 if v > 100 else 0)
    pleines = [encre.crop((x, 0, x + 1, encre.height)).getbbox() is not None
               for x in range(encre.width)]
    out, debut = [], None
    for x, plein in enumerate(pleines + [False]):
        if plein and debut is None:
            debut = x
        if not plein and debut is not None:
            out.append((debut, x))
            debut = None
    return out


def couverture_guseff(p07, p01):
    """La page de Guseff, refaite sur sa couverture, au gabarit du commerce."""
    from PIL import Image
    y0, y1 = BANDEAU
    page = Image.open(p07).convert("RGB")
    b7 = page.convert("L").crop((0, y0, page.width, y1))
    b1 = Image.open(p01).convert("L").crop((0, y0, page.width, y1))
    s7, s1 = _segments(b7), _segments(b1)
    if len(s7) != 36:
        sys.exit(f"bandeau de Guseff : {len(s7)} lettres lues au lieu de 36")
    lettres = {c: b7.crop((a, 0, z, b7.height))
               for c, (a, z) in zip("ALEKSEIGUSEFF–30ANS–L'AGENTOFFICIEUX", s7)}
    lettres["R"] = b1.crop((s1[2][0], 0, s1[2][1], b1.height))   # BO(R)ISLAV
    # « ALEKSEI GUSEFF – 30 ANS – L' » se garde d'un bloc, avec ses approches
    debut = b7.crop((s7[0][0], 0, s7[21][1], b7.height))
    approche = s7[22][0] - s7[21][1]
    fin = [lettres[c] for c in TITRE.split("L'", 1)[1]]
    largeur = debut.width + sum(approche + g.width for g in fin)
    titre = Image.new("L", (largeur, b7.height), 255)
    titre.paste(debut, (0, 0))
    x = debut.width
    for g in fin:
        x += approche
        titre.paste(g, (x, 0))
        x += g.width
    page.paste((255, 255, 255), (0, y0, page.width, page.height))
    page.paste(titre.convert("RGB"), ((page.width - largeur) // 2, y0))
    fond = RASTER / "p07-fond.png"
    page.save(fond)
    return fond


def paragraphes(p):
    """Le texte d'une page du commerce, césures recollées, un paragraphe par bloc.

    Les deux colonnes se lisent dans l'ordre ; un bloc qui ne finit pas sur
    une ponctuation forte se poursuit en haut de la colonne suivante.
    """
    import html
    import re
    x = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), "-bbox-layout",
                        str(BACKGROUND), "-"], capture_output=True, text=True, check=True).stdout
    blocs = []
    for b in re.findall(r"(<block .*?</block>)", x, re.S):
        xmin, ymin = map(float, re.search(r'xMin="([\d.]+)" yMin="([\d.]+)"', b).groups())
        if ymin < 455:            # le bandeau
            continue
        texte = ""
        for ligne in re.findall(r"<line.*?</line>", b, re.S):
            mots = " ".join(html.unescape(m) for m in re.findall(r"<word[^>]*>(.*?)</word>", ligne))
            texte = texte[:-1] + mots if texte.endswith("-") else f"{texte} {mots}".strip()
        blocs.append((xmin >= 300, ymin, texte))
    out = []
    for _, _, t in sorted(blocs):
        if out and not re.search(r"[.!?»)]$", out[-1]):
            out[-1] = out[-1][:-1] + t if out[-1].endswith("-") else f"{out[-1]} {t}"
        else:
            out.append(t)
    return out


def recto_verso(nom, haut, paras):
    """Un background en A5 recto-verso, rendu en deux PNG à 300 dpi."""
    from PIL import Image
    tete = RASTER / f"{nom}-tete.png"
    Image.open(haut).convert("RGB").crop((0, 0, 2481, HAUT_DE_PAGE)).save(tete)
    corps = "".join(f"<p>{t.replace(chr(39), '’')}</p>" for t in paras)
    html = (f'<!DOCTYPE html><html lang="fr"><head><style>{CSS_A5}</style></head><body>'
            f'<img class="tete" src="{tete.as_uri()}"><div class="texte">{corps}</div>'
            f"</body></html>")
    pdf = RASTER / f"{nom}.pdf"
    doc = HTML(string=html).render()
    if len(doc.pages) != 2:
        sys.exit(f"{nom} : {len(doc.pages)} faces au lieu de deux")
    doc.write_pdf(pdf)
    base = RASTER / nom
    subprocess.run(["pdftoppm", "-r", "300", "-png", str(pdf), str(base)], check=True)
    return sorted(RASTER.glob(f"{nom}-[12].png"))


def main():
    images = pages()
    hauts = images[:3] + [couverture_guseff(images[3], images[0])]
    textes = [paragraphes(p) for p in PAGES_DU_COMMERCE[:3]] + [COUVERTURE]
    noms = ["petrenko", "krasnoff", "voronin", "guseff"]
    feuilles = "".join(
        '<div class="feuille">'
        + "".join(f'<img src="{f.as_uri()}">' for f in recto_verso(n, h, t))
        + "</div>"
        for n, h, t in zip(noms, hauts, textes))
    html = f'<!DOCTYPE html><html><head><style>{CSS}</style></head><body>{feuilles}</body></html>'
    cible = OUT / "backgrounds-magnitogorsk.pdf"
    HTML(string=html).write_pdf(cible)
    print(f"· {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
