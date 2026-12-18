#!/usr/bin/env python3
"""
billet-komsomol.py — le комсомольский билет de Kassym, modèle 1932.

    python3 scripts/billet-komsomol.py

Produit deux PDF :

    out/billet-komsomol-kassym-interieur.pdf    une A4 portrait, sur le
                                                Mi-Teintes ivoire : la
                                                double page
    out/billet-komsomol-kassym-couverture.pdf   une page de 162 × 229 mm,
                                                sur un panneau découpé
                                                dans une enveloppe C5
                                                kraft : la couverture,
                                                dos et face

**Le carton brun, c'est le kraft.** Le modèle 1932 a une couverture de
carton rigide brun clair : on l'imprime sur une face d'enveloppe C5
kraft ouverte (162 × 229, par l'alimentation manuelle), et seule l'encre
— brun sombre, et le rouge de l'ordre — s'imprime. Pas d'aplat brun.

**Le montage, sans recto-verso.** Découper la couverture au trait,
plier au milieu, imprimé dehors. Découper la double page, la plier
imprimée dedans, puis coller le dos de la page gauche dans le premier
plat et le dos de la page droite dans le second. Un petit livret de
deux pages, comme la carte du Parti.

## Ce qui est sourcé

`travail/magnitogorsk/15-iconographie-papiers.md` § 3, et l'article de
Gužavina (lien ci-dessous) :

- décidé par le CC du Komsomol en **février 1929**, l'échange a lieu
  **en 1932** : un komsomolets de mai 1932 porte un billet tout neuf ;
- **imprimé à Moscou, numérotation unique, le numéro imprimé** dans le
  billet — plus de numérotation locale ;
- couverture de **carton rigide brun clair, profil de Lénine**, et sur
  **chaque face l'ordre du Drapeau rouge** (reçu en 1928) ;
- les rubriques : le billet de 1938 **garde celles du modèle 1932** —
  nom, prénom et patronyme, année de naissance, date d'entrée,
  organisation qui délivre, signature personnelle, secrétaire du
  raïkom. Le tableau des cotisations de l'année est imprimé dans le
  billet depuis 1924 ;
- **pas de photo** : elle n'apparaît qu'en 1938, et facultative.

**Pour Kassym** : il ne maîtrise pas encore bien le russe. Tout est
rempli par le secrétaire, à l'encre noire, d'une main appliquée ; **sa
signature est la seule chose de sa main**, et elle se voit.

## Ce qui est inventé

Le numéro (1874306), l'année d'entrée (1930 — il est à Magnitogorsk
depuis bientôt trois ans), l'organisation (le **горком** de
Magnitogorsk, ville depuis 1931), les noms des secrétaires (Шабанов au
горком, Ермолаев à la cellule), la cotisation (20 kopecks par mois),
le dessin de la couverture. Le patronyme vient du père, Baris Volkoff
(`100-acte2-cadrage.md`) ; l'année de naissance, de ses seize ans.

## Sources

- https://bc.umcs.pl/Content/39963/download — А. М. Гужавина, l'évolution
  du комсомольский билет (l'échange de 1932, la couverture, les
  rubriques)
- https://www.prlib.ru/item/405964 — un billet de 1939, via
  15-iconographie-papiers.md (la disposition de la double page)

Rendu par Chrome : WeasyPrint ignore les textPath du cachet.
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
    {"doc": "Le billet du Komsomol de Kassym — l'intérieur",
     "papier": "Mi-Teintes ivoire", "grammage": "160 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "recto seul, à 100 % · la double page, pliée imprimée dedans"},
    {"doc": "Le billet du Komsomol de Kassym — la couverture",
     "papier": "enveloppe C5 kraft brun", "grammage": "120 g", "ou": "maison", "stock": True,
     "format": "C5", "feuilles": 1,
     "note": "une face de l'enveloppe ouverte, 162 × 229, alimentation manuelle, à 100 % · "
             "**le kraft fait le carton brun**, seule l'encre s'imprime"},
]

NUM = "1874306"
NOM = "ВОЛКОВ"
PRENOM = "Касым Барисович"
NE = "1916"
ENTRE = "1930"
ORG = "Магнитогорский ГК ВЛКСМ"
GORKOM = "Шабанов"
CELLULE = "Ермолаев"
VERSEMENT = "20 к."

MOIS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
        "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
PAYES = 4

BRUN = "#4a2e1c"
ROUGE = "#a3261f"


def main_secretaire(texte, graine):
    return ecrire(texte, graine=graine, encre=True, amplitude=.7)


def lignes():
    out = []
    for i, m in enumerate(MOIS):
        if i < PAYES:
            out.append(f"""<tr><td class="m">{m}</td>
 <td class="p">{main_secretaire(VERSEMENT, 720 + i)}</td>
 <td class="p">{ecrire(CELLULE, graine=730 + i, encre=True, amplitude=1.3)}</td></tr>""")
        else:
            out.append(f'<tr><td class="m">{m}</td><td></td><td></td></tr>')
    return "\n".join(out)


ORDRE = f"""
<svg class="ordre" viewBox="0 0 100 110" xmlns="http://www.w3.org/2000/svg">
 <g fill="none" stroke="{BRUN}" stroke-width="1.3">
  <path d="M 18,62 C 10,48 14,28 28,18" />
  <path d="M 82,62 C 90,48 86,28 72,18" />
  {"".join(f'<ellipse cx="{x}" cy="{y}" rx="4.2" ry="2" transform="rotate({r} {x} {y})"/>'
           for x, y, r in [(14, 50, -70), (15, 40, -55), (19, 31, -40), (24, 23, -25),
                           (86, 50, 70), (85, 40, 55), (81, 31, 40), (76, 23, 25)])}
 </g>
 <path d="M 50,14 L 59,41 L 87,41 L 64,58 L 73,85 L 50,68 L 27,85 L 36,58 L 13,41 L 41,41 Z"
       fill="{ROUGE}" stroke="{BRUN}" stroke-width=".8"/>
 <path d="M 34,30 L 70,30 L 64,38 L 70,46 L 34,46 Z" fill="{ROUGE}" stroke="{BRUN}" stroke-width=".7"
       transform="translate(0,-22)"/>
 <line x1="34" y1="6" x2="34" y2="60" stroke="{BRUN}" stroke-width="1.2"/>
 <circle cx="50" cy="52" r="10.5" fill="#f3ead8" stroke="{BRUN}" stroke-width="1"/>
 <g stroke="{BRUN}" stroke-width="1.6" fill="none">
  <path d="M 44,57 L 56,47"/><path d="M 45,47 C 49,51 53,55 57,56"/>
 </g>
 <path d="M 22,92 Q 50,102 78,92 L 78,100 Q 50,110 22,100 Z" fill="{ROUGE}" stroke="{BRUN}" stroke-width=".6"/>
 <text x="50" y="101" font-family="PT" font-size="4.3" letter-spacing=".2" text-anchor="middle"
       fill="#f3ead8">ПРОЛЕТАРИИ ВСЕХ СТРАН</text>
</svg>"""

LENINE = f"""
<svg class="lenine" viewBox="0 0 120 140" xmlns="http://www.w3.org/2000/svg">
 <ellipse cx="60" cy="70" rx="56" ry="66" fill="none" stroke="{BRUN}" stroke-width="2.4"/>
 <ellipse cx="60" cy="70" rx="51" ry="61" fill="none" stroke="{BRUN}" stroke-width=".8"/>
 <clipPath id="ov"><ellipse cx="60" cy="70" rx="51" ry="61"/></clipPath>
 <g clip-path="url(#ov)">
  <path fill="{BRUN}" d="M 80,23
     C 62,16 46,21 41,35
     C 39,41 39,46 38,50
     C 37,52 37,54 38,56
     C 35,60 32,63 30,66
     C 29,68 31,69 35,69
     C 33,71 32,73 33,75
     C 34,76 35,77 37,77
     C 38,80 38,84 37,88
     C 36,92 35,96 36,100
     C 41,99 46,97 50,96
     C 54,95 56,95 58,95
     C 59,101 60,106 59,110
     C 50,114 42,122 39,140
     L 116,140
     C 114,124 106,114 96,108
     C 95,102 96,96 99,90
     C 104,82 105,72 103,62
     C 101,44 95,29 80,23 Z"/>
  <g fill="none" stroke="#e9dcc3" stroke-linecap="round">
   <path d="M 84,58 C 89,55 92,60 90,66 C 89,70 86,71 84,69" stroke-width="1.2"/>
   <path d="M 59,110 C 64,118 68,128 69,140" stroke-width="1.4"/>
   <path d="M 59,110 C 56,118 54,128 55,140" stroke-width="1"/>
  </g>
 </g>
</svg>"""

CACHET = f"""
<svg class="cachet" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <path id="kh" d="M 24,100 A 76,76 0 0 1 176,100"/>
  <path id="kb" d="M 30,100 A 70,70 0 0 0 170,100"/>
 </defs>
 <g filter="url(#tampon)" fill="#5b3f8c">
  <g fill="none" stroke="#5b3f8c">
   <circle cx="100" cy="100" r="88" stroke-width="3.2"/>
   <circle cx="100" cy="100" r="75" stroke-width="1.2"/>
  </g>
  <text font-size="12.6" letter-spacing="1" font-family="PT">
   <textPath href="#kh" startOffset="50%" text-anchor="middle">МАГНИТОГОРСКИЙ ГОРОДСКОЙ КОМИТЕТ</textPath>
  </text>
  <text font-size="12" letter-spacing="1.6" font-family="PT">
   <textPath href="#kb" startOffset="50%" text-anchor="middle">★ УРАЛЬСКАЯ ОБЛАСТЬ ★</textPath>
  </text>
  <text x="100" y="98" font-size="22" letter-spacing="2.4" text-anchor="middle"
        font-family="PT" font-weight="bold">ВЛКСМ</text>
  <text x="100" y="118" font-size="10" letter-spacing="1.6" text-anchor="middle"
        font-family="PT">★ 1932 ★</text>
 </g>
</svg>"""

FILTRE_TAMPON = """
<svg width="0" height="0" style="position:absolute">
 <filter id="tampon" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="1.05" numOctaves="3" seed="31" result="b"/>
  <feDisplacementMap in="SourceGraphic" in2="b" scale="2"
                     xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="9" result="t"/>
  <feColorMatrix in="t" type="matrix"
    values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 -0.3" result="m"/>
  <feComposite in="d" in2="m" operator="out"/>
 </filter>
</svg>"""

STYLE_COMMUN = f"""
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; }}
.consigne {{ font-size: 7.2pt; color: #7a736a; font-style: italic; text-align: center;
             line-height: 1.5; }}
"""

INTERIEUR = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>
{STYLE_COMMUN}
@page {{ size: A4; margin: 14mm 15mm; }}
body {{ color: #2a2420; }}
.consigne {{ margin-bottom: 5mm; }}

.double {{ position: relative; display: flex; width: 146mm; height: 104mm;
           border: .6px solid #a49c90; }}
.page {{ width: 50%; box-sizing: border-box; padding: 4.5mm 6mm 4mm; position: relative; }}
.page.g {{ border-right: .5px dashed #a49c90; }}

.devise {{ text-align: center; font-size: 5.4pt; letter-spacing: .08em; }}
.union {{ text-align: center; font-size: 6.2pt; letter-spacing: .05em; line-height: 1.4;
          margin-top: 1.4mm; font-weight: bold; }}
h1 {{ text-align: center; font-size: 10.2pt; letter-spacing: .1em; margin: 2.6mm 0 .8mm; }}
.num {{ text-align: center; font-size: 12.4pt; font-weight: bold; color: {ROUGE};
        letter-spacing: .12em; margin-bottom: 3mm; }}

.champ {{ font-size: 6.2pt; margin-bottom: 2.2mm; }}
.champ .val {{ font-family: Plume, cursive; font-size: 11.4pt; color: #1a1a1a;
               border-bottom: .5px solid #8d867c; display: block; margin-top: .3mm;
               padding: 0 1mm .2mm; min-height: 5mm; line-height: 1.2; }}

.signes {{ display: flex; justify-content: space-between; align-items: flex-end;
           margin-top: 3.4mm; }}
.signes > div {{ font-size: 5.8pt; text-align: center; width: 45%; }}
.signes .plume {{ font-family: Plume, cursive; font-size: 12pt; color: #1a1a1a;
                  display: block; border-bottom: .5px solid #8d867c; min-height: 6mm; }}
.signes .maladroit {{ font-size: 13.5pt; }}

.page.d h2 {{ text-align: center; font-size: 7.8pt; letter-spacing: .05em; margin: 0 0 2mm; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ border: .5px solid #7f786e; padding: .5mm .8mm; }}
th {{ font-size: 5.3pt; line-height: 1.25; text-align: center; font-weight: bold; }}
td.m {{ font-size: 6pt; width: 30%; }}
td.p {{ font-family: Plume, cursive; font-size: 10.2pt; color: #1a1a1a; text-align: center;
        line-height: 1.05; }}
td:not(.m) {{ height: 5.1mm; }}
.statut {{ font-size: 4.9pt; line-height: 1.35; margin-top: 2mm; text-align: justify; }}

svg.cachet {{ position: absolute; width: 25mm; height: 25mm; left: 4mm; bottom: 3mm;
              transform: rotate(8deg); opacity: .5; mix-blend-mode: multiply; }}
</style></head><body>
{FILTRES}{FILTRE_TAMPON}
<div class="consigne">Mi-Teintes ivoire. Découper au trait, plier au pointillé imprimé dedans ;
le dos de chaque page se colle dans un plat de la couverture kraft.</div>

<div class="double">
 <div class="page g">
  <div class="devise">ПРОЛЕТАРИИ ВСЕХ СТРАН, СОЕДИНЯЙТЕСЬ!</div>
  <div class="union">ВСЕСОЮЗНЫЙ ЛЕНИНСКИЙ<br>КОММУНИСТИЧЕСКИЙ СОЮЗ МОЛОДЕЖИ</div>
  <h1>КОМСОМОЛЬСКИЙ БИЛЕТ</h1>
  <div class="num">№ {NUM}</div>

  <div class="champ">Фамилия
   <span class="val">{main_secretaire(NOM, 701)}</span></div>
  <div class="champ">Имя и отчество
   <span class="val">{main_secretaire(PRENOM, 702)}</span></div>
  <div class="champ">Год рождения
   <span class="val">{main_secretaire(NE, 703)}</span></div>
  <div class="champ">Время вступления в ВЛКСМ
   <span class="val">{main_secretaire(ENTRE, 704)}</span></div>
  <div class="champ">Наименование организации, выдавшей билет
   <span class="val">{main_secretaire(ORG, 705)}</span></div>

  <div class="signes">
   <div><span class="plume maladroit">{ecrire("К Волков", graine=706, encre=True, amplitude=2.6)}</span>Личная подпись</div>
   <div><span class="plume">{ecrire(GORKOM, graine=707, encre=True, amplitude=1.3)}</span>Секретарь Райкома</div>
  </div>
  {CACHET}
 </div>

 <div class="page d">
  <h2>УПЛАТА ЧЛЕНСКИХ ВЗНОСОВ ЗА 1932 г.</h2>
  <table>
   <tr><th>Месяц</th><th>Сумма<br>взноса</th><th>Подпись<br>секретаря ячейки</th></tr>
   {lignes()}
  </table>
  <div class="statut">Член ВЛКСМ обязан ежемесячно уплачивать членские взносы. Неуплата
  взносов в течение трех месяцев без уважительных причин рассматривается как выбытие
  из союза. Билет предъявляется по первому требованию комсомольской организации.</div>
 </div>
</div>
</body></html>"""

COUVERTURE = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>
{STYLE_COMMUN}
@page {{ size: 162mm 229mm; margin: 0; }}
body {{ color: {BRUN}; }}
.consigne {{ position: absolute; top: 130mm; left: 10mm; right: 10mm; color: #6b5a48; }}

.couv {{ position: absolute; top: 12mm; left: 7mm; width: 148mm; height: 106mm;
         border: .5px solid #6b5a48; display: flex; }}
.plat {{ width: 50%; box-sizing: border-box; padding: 4mm 5mm; position: relative;
         display: flex; flex-direction: column; align-items: center; text-align: center; }}
.plat.dos {{ border-right: .5px dashed #6b5a48; justify-content: center; }}
.filet {{ position: absolute; inset: 2.6mm; border: 1.2px solid {BRUN}; }}

.devise {{ font-size: 5.4pt; letter-spacing: .08em; margin-top: 2.4mm; }}
svg.lenine {{ width: 30mm; height: 35mm; margin-top: 3mm; }}
.union {{ font-size: 7pt; font-weight: bold; letter-spacing: .06em; line-height: 1.4;
          margin-top: 3mm; }}
svg.ordre {{ width: 15mm; height: 16.5mm; margin-top: 2.6mm; }}
.dos svg.ordre {{ width: 22mm; height: 24mm; margin: 0; }}
.ck {{ font-size: 7pt; letter-spacing: .14em; margin-top: auto; margin-bottom: 1.4mm; }}
.dos .ck {{ position: absolute; bottom: 5.4mm; margin: 0; }}
</style></head><body>
<div class="couv">
 <div class="plat dos">
  <div class="filet"></div>
  {ORDRE}
  <div class="ck">ЦК ВЛКСМ · МОСКВА</div>
 </div>
 <div class="plat">
  <div class="filet"></div>
  <div class="devise">ПРОЛЕТАРИИ ВСЕХ СТРАН, СОЕДИНЯЙТЕСЬ!</div>
  {LENINE}
  <div class="union">ВСЕСОЮЗНЫЙ ЛЕНИНСКИЙ<br>КОММУНИСТИЧЕСКИЙ<br>СОЮЗ МОЛОДЕЖИ</div>
  {ORDRE}
  <div class="ck">ЦК ВЛКСМ</div>
 </div>
</div>
<div class="consigne">Couverture du billet de Kassym — sur une face d'enveloppe C5 kraft,
alimentation manuelle, à 100 %. Découper au trait, plier au pointillé, imprimé dehors.</div>
</body></html>"""

for nom, html in (("interieur", INTERIEUR), ("couverture", COUVERTURE)):
    cible = RACINE / "out" / f"billet-komsomol-kassym-{nom}.pdf"
    rendu.pdf(html, cible, RACINE)
    print(f"· {cible.relative_to(RACINE)}")
