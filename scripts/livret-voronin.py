#!/usr/bin/env python3
"""
livret-voronin.py — l'удостоверение личности du commandant Voronin.

    python3 scripts/livret-voronin.py

Produit deux PDF :

    out/livret-voronin-interieur.pdf   une A4 portrait, sur le blanc 120 g :
                                       les quatre doubles pages, l'une sous
                                       l'autre
    out/livret-voronin-couverture.pdf  une A4 portrait, sur le papier rouge :
                                       la couverture, face extérieure

**Le montage, sans recto-verso.** Découper les quatre bandes, plier
chacune en deux **face imprimée dedans**, puis coller dos à dos le dos
de la page droite d'une bande sur le dos de la page gauche de la
suivante, dans l'ordre. Le premier et le dernier dos se collent dans la
couverture, pliée elle aussi. On obtient un carnet de huit pages qui se
feuillette dans l'ordre, sans qu'aucune face ait été imprimée deux fois.

Le modèle : les scans de `rkka.ru` (travail/magnitogorsk/15-iconographie-
papiers.md, § 2), formulaire de 1940 dont la structure se transpose.
**L'en-tête est celui de 1932** : le Наркомвоенмор, pas le NKVD, qui
n'existe qu'en 1934.

Ce que le livret porte, et pourquoi :

    rubrique 2   les promotions datées. Trois en vingt-deux mois pendant
                 la guerre civile, puis la réduction de 1922 qui le
                 ramène à la compagnie : « monté trop vite », que la note
                 de l'officier traitant de Guseff lui reproche, se lit
                 d'un coup d'œil. Le document qu'il montre fièrement est
                 celui qui l'accuse
    rubrique 7   le Tokarev, avec son numéro : l'arme est écrite dans un
                 registre. Le livret dit « Токарева », sans année de
                 modèle — le TT-33 de la fiche n'existe pas en mai 1932
    page 8       la signature du commandant Tikhonoff, qui le lui a remis

**Les grades personnels n'existent pas en 1932** (septembre 1935) : le
livret porte la fonction et la **catégorie de service** (К-5, К-6),
introduites en 1924 — d'où les lignes de la guerre civile sans
catégorie. « Capitaine » est ce que la table dit ; le papier dit
« помощник командира батальона, К-6 ».

Inventés : la date et le lieu de naissance précis (Oufa), les unités,
les numéros d'ordres, le numéro du pistolet, la date de délivrance. Rien
de tout cela n'engage le joueur au-delà de son background. La rubrique 6,
célibataire ou marié, reste vide : le joueur l'écrit s'il veut
(17 décembre).

La photo est celle du prétiré, recadrée sur le visage, tirée de la page
du commerce (sources/, ignoré par git).

Rendu par Chrome : WeasyPrint ignore les textPath du cachet.
"""
import subprocess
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
    {"doc": "Le livret militaire de Voronin — l'intérieur",
     "papier": "papier blanc", "grammage": "120 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "recto seul, à 100 % · quatre bandes, pliées face imprimée dedans, "
             "collées dos à dos"},
    {"doc": "Le livret militaire de Voronin — la couverture",
     "papier": "papier rouge", "grammage": "épais", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 1,
     "note": "recto seul, à 100 % · une bande, pliée, l'intérieur collé dedans"},
]

BACKGROUND = RACINE / "sources" / "magnitogorsk-pretires" / "Prétirés - Background.pdf"
RASTER = RACINE / "out" / "_livret-voronin"
VISAGE = (1300, 220, 1900, 1020)   # px à 300 dpi, page 5 : le visage, en 3 × 4

CELIBATAIRE = None   # laissé au joueur (17 décembre)

SERVICE = [
    # fonction                                        jour      année et ordre   catégorie
    ("Красноармеец 1-го Уфимск. стрелк. полка",       "12.III",  "1918 № 9",      ""),
    ("Командир взвода",                                "3.IX",    "1918 № 41",     ""),
    ("Командир роты",                                  "20.IV",   "1919 № 112",    ""),
    ("Командир батальона",                             "8.I",     "1920 № 7",      ""),
    ("Командир роты (сокращение армии)",               "1.X",     "1922 № 230",    ""),
    ("Командир роты",                                  "1.X",     "1924 № 186",    "К-5"),
    ("Пом. командира батальона, Реутовский гарнизон",  "15.V",    "1929 № 88",     "К-6"),
]


def photo():
    from PIL import Image, ImageOps
    RASTER.mkdir(parents=True, exist_ok=True)
    if not BACKGROUND.is_file():
        sys.exit(f"source absente : {BACKGROUND}")
    base = RASTER / "p05"
    subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", "-f", "5", "-l", "5",
                    str(BACKGROUND), str(base)], check=True)
    im = Image.open(base.with_suffix(".png")).convert("L").crop(VISAGE)
    im = ImageOps.autocontrast(im, cutoff=1)
    cible = RASTER / "visage.png"
    im.save(cible)
    return cible.as_uri()


def service():
    out = []
    for i, (f, j, a, c) in enumerate(SERVICE):
        encre = i % 3 != 1
        out.append(
            f'<tr><td class="f">{ecrire(f, graine=600 + i, encre=encre)}</td>'
            f'<td>{ecrire(j, graine=620 + i, encre=encre)}</td>'
            f'<td>{ecrire(a, graine=640 + i, encre=encre)}</td>'
            f'<td>{ecrire(c, graine=660 + i, encre=encre) if c else ""}</td></tr>')
    return "\n".join(out)


CACHET = """
  <svg class="cachet" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
   <defs>
    <path id="ch{n}" d="M 22,100 A 78,78 0 0 1 178,100"/>
    <path id="cb{n}" d="M 30,100 A 70,70 0 0 0 170,100"/>
   </defs>
   <g filter="url(#encre)" fill="#b8323a">
    <g fill="none" stroke="#b8323a">
      <circle cx="100" cy="100" r="88" stroke-width="3.2"/>
      <circle cx="100" cy="100" r="76" stroke-width="1.3"/>
    </g>
    <text font-size="13" letter-spacing="1.4" font-family="PT">
      <textPath href="#ch{n}" startOffset="50%" text-anchor="middle">
        РЕУТОВСКИЙ ГАРНИЗОН М.В.О.
      </textPath>
    </text>
    <text font-size="12" letter-spacing="2.4" font-family="PT">
      <textPath href="#cb{n}" startOffset="50%" text-anchor="middle">
        ★ ШТАБ ★
      </textPath>
    </text>
    <path d="M100 52 L111 84 L145 84 L118 104 L128 137 L100 117 L72 137 L82 104 L55 84 L89 84 Z"
          fill="none" stroke="#b8323a" stroke-width="3"/>
    <text x="100" y="106" font-size="15" letter-spacing="1" text-anchor="middle"
          font-family="PT" font-weight="bold">РККА</text>
   </g>
  </svg>"""


def html_interieur():
    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A4; margin: 6mm 8mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; color: #2a2622; }}
.consigne {{ font-size: 7pt; color: #7a736a; font-style: italic; text-align: center;
             margin-bottom: 3mm; line-height: 1.45; }}

.double {{ display: flex; width: 194mm; height: 64mm; margin: 0 auto 3mm;
           border: .5px dashed #9aa0a6; position: relative; }}
.page {{ width: 97mm; height: 64mm; box-sizing: border-box; padding: 4mm 5mm;
         position: relative; font-size: 7pt; line-height: 1.35; }}
.page.g {{ border-right: .5px dotted #c2c6ca; }}

.p {{ font-family: Plume, cursive; font-size: 11.4pt; color: #1e2f55; line-height: 1.1; }}
.ligne {{ border-bottom: .5px solid #8d949b; min-height: 5mm; padding: 0 1.5mm; }}
.sous {{ font-size: 5.4pt; text-align: center; color: #4a4540; margin-bottom: 1.6mm; }}
h1 {{ font-size: 10pt; text-align: center; font-weight: bold; letter-spacing: .03em;
      margin: .5mm 0 2.5mm; }}
h2 {{ font-size: 7.6pt; text-align: center; font-weight: normal; margin: 0 0 1.6mm; }}
.num {{ font-size: 7.4pt; margin-bottom: .6mm; }}

/* page 1 : la photo, la signature du commandant, le cachet à cheval */
.photo {{ position: absolute; left: 6mm; top: 9mm; width: 24mm; height: 32mm;
          object-fit: cover; filter: sepia(.25) contrast(1.05); }}
.signes1 {{ position: absolute; left: 34mm; right: 5mm; top: 20mm; }}
.mp {{ position: absolute; left: 36mm; top: 44mm; font-size: 6.6pt; }}
svg.cachet {{ position: absolute; width: 30mm; height: 30mm; left: 19mm; top: 27mm;
              transform: rotate(-14deg); opacity: .62; mix-blend-mode: multiply; }}

table {{ width: 100%; border-collapse: collapse; }}
th {{ font-size: 5.2pt; font-weight: normal; line-height: 1.2; border: .5px solid #6e6a64;
      padding: .5mm .6mm; text-align: center; }}
td {{ border-left: .5px solid #6e6a64; border-right: .5px solid #6e6a64;
      padding: 0 .6mm; text-align: center; vertical-align: top; }}
td.f {{ text-align: left; }}
.service td {{ font-size: 8.6pt; height: 4.6mm; }}
.service td .p, .service td {{ font-family: Plume, cursive; color: #1e2f55; line-height: 1.05; }}
.service tr:last-child td {{ border-bottom: .5px solid #6e6a64; }}
.armes td {{ height: 9mm; border: .5px solid #6e6a64; font-family: Plume, cursive;
             font-size: 9.6pt; color: #1e2f55; vertical-align: middle; line-height: 1.05; }}
.armes td.r {{ font-family: PT, serif; font-size: 5.6pt; color: #2a2622; }}

.regles {{ font-size: 5.9pt; line-height: 1.32; text-align: justify; }}
.regles h3 {{ font-size: 7pt; text-align: center; margin: 0 0 1.4mm; font-weight: normal; }}
.regles p {{ margin: 0 0 .7mm; text-indent: 3mm; }}
</style></head><body>
{FILTRES}
<svg width="0" height="0" style="position:absolute">
 <filter id="encre" x="-20%" y="-20%" width="140%" height="140%">
   <feTurbulence type="fractalNoise" baseFrequency="1.05" numOctaves="3" seed="23" result="b"/>
   <feDisplacementMap in="SourceGraphic" in2="b" scale="2.1"
                      xChannelSelector="R" yChannelSelector="G" result="d"/>
   <feTurbulence type="fractalNoise" baseFrequency="0.07" numOctaves="2" seed="11" result="t"/>
   <feColorMatrix in="t" type="matrix"
     values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.6 0 0 0 -0.3" result="m"/>
   <feComposite in="d" in2="m" operator="out"/>
 </filter>
</svg>

<div class="consigne">
Découper les quatre bandes sur les tirets. Plier chacune en deux, <b>face imprimée dedans</b>.
Coller le dos de la page droite d'une bande sur le dos de la page gauche de la suivante, dans
l'ordre ; le premier et le dernier dos se collent dans la couverture rouge.
</div>

<!-- ── 1 : la photo, le nom, l'unité ─────────────────────────── -->
<div class="double">
  <div class="page g">
    <img class="photo" src="{photo()}">
    <div class="signes1">
      <div>Подписи <span class="p">{ecrire("Командир гарнизона", graine=501, encre=True)}</span></div>
      <div class="sous">начальн. или команд.</div>
      <div class="ligne p">{ecrire("Тихонов", graine=502, encre=True, amplitude=1.6)}</div>
    </div>
    <div class="mp">М. П.</div>
    {CACHET.format(n=1)}
  </div>
  <div class="page d">
    <h1>Удостоверение личности</h1>
    <div class="ligne p" style="text-align:center">{ecrire("Воронин", graine=503, encre=True)}</div>
    <div class="sous">фамилия</div>
    <div class="ligne p" style="text-align:center">{ecrire("Михаил Андреевич", graine=504, encre=True)}</div>
    <div class="sous">имя и отчество</div>
    <div class="num">1. Состоит на действительной военной службе</div>
    <div class="ligne p">{ecrire("Реутовский гарнизон М.В.О.", graine=505, encre=True)}</div>
    <div class="sous">указывается наименование части или учреждения</div>
  </div>
</div>

<!-- ── 2 : les promotions, les récompenses ───────────────────── -->
<div class="double">
  <div class="page g">
    <h2>2. Служебное положение.</h2>
    <table class="service">
      <tr><th style="width:52%">Наименование штатной должности и последующие перемены</th>
          <th style="width:13%">Число и месяц</th><th style="width:19%">Год и № прик.</th>
          <th>Служеб. катег.</th></tr>
      {service()}
    </table>
  </div>
  <div class="page d">
    <h2>3. Награды и особые права, присвоенные<br>владельцу данного удостоверения</h2>
  </div>
</div>

<!-- ── 3 : l'état civil, les armes ──────────────────────────── -->
<div class="double">
  <div class="page g">
    <div class="num" style="margin-top:3mm">4. Родился
      <span class="p">{ecrire("14 февраля 1896", graine=511, encre=True)}</span></div>
    <div class="sous" style="text-align:right">год, месяц и число</div>
    <div class="num">5. Какой местности уроженец</div>
    <div class="ligne p">{ecrire("Башкирская А.С.С.Р.", graine=512, encre=True)}</div>
    <div class="sous">город или область</div>
    <div class="ligne p">{ecrire("г. Уфа", graine=513, encre=True)}</div>
    <div class="sous">район, сельсовет</div>
    <div class="num" style="margin-top:2mm">6. Холост или женат
      <span class="p">{ecrire(CELIBATAIRE, graine=514, encre=True) if CELIBATAIRE else ""}</span></div>
  </div>
  <div class="page d">
    <h2 style="text-align:justify">7. Состоящее на руках и разрешенное к ношению холодное и
      огнестрельное оружие, а также Почетное Революционное Оружие</h2>
    <table class="armes">
      <tr><th>Род оружия</th><th style="width:11%">№</th><th>Система</th><th>Когда и кем выдано</th>
          <th>Когда и кому сдано</th></tr>
      <tr><td class="r">Холодн.</td><td></td><td></td><td></td><td></td></tr>
      <tr><td class="r">Огне-<br>стрель-<br>ное</td>
          <td>{ecrire("1873", graine=521, encre=True)}</td>
          <td>{ecrire("пист. Токарева", graine=522, encre=True)}</td>
          <td>{ecrire("Арт. склад МВО 16.III.32", graine=523, encre=True)}</td><td></td></tr>
    </table>
  </div>
</div>

<!-- ── 4 : la délivrance, le règlement ──────────────────────── -->
<div class="double">
  <div class="page g">
    <div class="num" style="margin-top:2mm">8. Подпись владельца удостоверения</div>
    <div class="ligne p">{ecrire("М. Воронин", graine=531, encre=True, amplitude=1.5)}
      &nbsp;&nbsp; {ecrire("«10» января 1931 г.", graine=532, encre=True)}</div>
    <div style="margin-top:3mm">Подпись <span class="p">{ecrire("Командир гарнизона", graine=533, encre=True)}</span></div>
    <div class="sous">начальника или командира</div>
    <div class="ligne p">{ecrire("Тихонов", graine=534, encre=True, amplitude=1.6)}</div>
    <div style="margin-top:2.5mm">Гор. <span class="p">{ecrire("Реутово", graine=535, encre=True)}</span>
      &nbsp;&nbsp;&nbsp; № <span class="p">{ecrire("47", graine=536, encre=True)}</span></div>
    {CACHET.format(n=2).replace('class="cachet"', 'class="cachet" style="left:46mm; top:24mm; transform:rotate(11deg)"')}
  </div>
  <div class="page d regles">
    <h3>Правила, действующие в отношении удостоверения личности лиц начальствующего состава.</h3>
    <p>1. Каждое лицо начальствующего состава обязано постоянно иметь удостоверение при себе и
      предъявлять таковое в необходимых случаях, как документ, удостоверяющий личность.</p>
    <p>2. Удостоверение выдается военнослужащему отдельной частью (учреждением) за подписью ее
      командира и действительно на все время состояния в списках части.</p>
    <p>3. Удостоверение может быть отобрано лишь по распоряжению соответствующего начальника.</p>
    <p>4. В случае утери удостоверение заменяется новым в установленном порядке.</p>
    <p>5. За передачу удостоверения виновный привлекается к ответственности.</p>
  </div>
</div>
</body></html>"""


def html_couverture():
    return f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@page {{ size: A4; margin: 12mm 5mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; }}
.consigne {{ font-size: 7pt; color: #3a1a1a; font-style: italic; text-align: center;
             margin-bottom: 4mm; line-height: 1.45; }}
.couv {{ display: flex; width: 200mm; height: 70mm; margin: 0 auto;
         border: .5px dashed #3a1a1a; }}
.dos {{ width: 99mm; border-right: .5px dotted #3a1a1a; }}
.tranche {{ width: 2mm; border-right: .5px dotted #3a1a1a; }}
.face {{ width: 99mm; position: relative; color: #241010; text-align: center; }}
.face svg {{ position: absolute; left: 12mm; top: 7mm; width: 17mm; height: 17mm; }}
.titre {{ position: absolute; left: 22mm; right: 4mm; top: 21mm; font-size: 17pt;
          font-weight: bold; letter-spacing: .06em; transform: rotate(-9deg); }}
.org {{ position: absolute; left: 30mm; right: 6mm; top: 38mm; font-size: 6.8pt;
        letter-spacing: .05em; line-height: 1.45; font-weight: bold; transform: rotate(-9deg); }}
</style></head><body>
<div class="consigne">
Sur le papier rouge. Découper sur les tirets, plier sur les pointillés (la tranche fait 2 mm) ;
coller dedans le premier et le dernier dos de l'intérieur.
</div>
<div class="couv">
  <div class="dos"></div><div class="tranche"></div>
  <div class="face">
    <svg viewBox="0 0 100 100"><path d="M50 4 L61 38 L97 38 L68 59 L79 94 L50 72 L21 94 L32 59
      L3 38 L39 38 Z" fill="#241010"/></svg>
    <div class="titre">УДОСТОВЕРЕНИЕ</div>
    <div class="org">НАРОДНЫЙ КОМИССАРИАТ<br>ПО ВОЕННЫМ И МОРСКИМ ДЕЛАМ<br>С.С.С.Р.</div>
  </div>
</div>
</body></html>"""


def main():
    for nom, html in (("interieur", html_interieur()), ("couverture", html_couverture())):
        cible = RACINE / "out" / f"livret-voronin-{nom}.pdf"
        rendu.pdf(html, cible, RACINE)
        print(f"· {cible.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
