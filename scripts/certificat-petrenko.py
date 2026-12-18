#!/usr/bin/env python3
"""
certificat-petrenko.py — l'удостоверение de fin d'études de Petrenko.

    python3 scripts/certificat-petrenko.py

Produit out/certificat-petrenko.pdf : deux A4 paysage, recto seul.

    feuille 1   l'extérieur du livret — page 4 à gauche, page 1 à droite
    feuille 2   l'intérieur — pages 2 et 3

**Le montage, sans recto-verso.** Découper les deux feuillets au trait
plein. Les poser l'un sur l'autre dos à dos, en tournant le second
comme une page de livre (de gauche à droite, le haut reste en haut), et
les coller sur toute la surface, à la colle en bâton. Plier au milieu,
sur les petits traits du bord. On obtient un livret de quatre pages
dans l'ordre : le titre, la liste, la suite, les signatures. Deux 120 g
collés font un papier de 240 g, qui tient comme un document qu'on a
gardé trois ans dans une serviette.

## Pourquoi ce document-là

`travail/magnitogorsk/15-iconographie-papiers.md` § 4 : au milieu des
années 1920, **le mot « diplôme » a disparu**. L'université délivre une
`удостоверение`, par le conseil de faculté ; trois signatures — le
doyen, le chef de chancellerie, le président du cycle — et le nom du
chef de l'université ; un formulaire d'imprimerie au **cachet d'angle**
de la faculté ; **presque rien de manuscrit** — le numéro et la date ;
**aucune note** : les notes différenciées sont supprimées, le document
porte **la liste des matières validées** (`зачёты`). Un livret de
quatre pages, en grand format.

**Et c'est le document de Petrenko** : un bureaucrate dont le talent
est la mémorisation des réglementations tient un papier qui est lui-même
une liste de règlements.

## Ce qui est réel

- **Le факультет советского права du 1-й МГУ** existe de 1925 à 1931,
  en quatre отделения. Petrenko sort de l'**отделение советского
  строительства** — l'ancien государственно-административное, renommé
  à l'automne 1926 —, qui forme les cadres de l'НКВД, de la РКИ et des
  comités exécutifs : la place d'un futur bureaucrate.
- **Pas de droit civil** : le plan d'études n'en prévoyait pas, il
  enseignait le хозяйственное право à la place. La liste l'omet.
- **Les matières** sont celles que Tomsinov relève dans les plans et les
  предметные комиссии : histoire du Parti et léninisme, histoire
  économique, statistique, constitution, droit d'État, administratif,
  du travail, financier, foncier, économique, coopératif, pénal,
  судоустройство, contrôle du procureur, histoire des doctrines
  politiques, droit international public.
- **Le doyen de 1925 à 1929** : Я. Н. Бранденбургский
  (letopis.msu.ru). **Le chef de l'université** : И. Д. Удальцов,
  ректор par intérim depuis septembre 1928, puis **директор** à partir
  de mars 1929 — d'où « Директор » et non « Ректор » sur un document de
  juin 1929.

## Ce qui est inventé

Le numéro (2416), la date du conseil (18 juin) et de
délivrance (24 juin 1929), l'année d'entrée (1925), les noms du
président du cycle (Н. Волженский) et du chef de chancellerie
(С. Ракитин), la langue étrangère (l'allemand), l'ordre de la liste, le
dessin du livret. Le texte du formulaire est composé d'après la
description, **aucun scan n'ayant été trouvé**.

## Sources

- https://letopis.msu.ru/node/1388 — les doyens du факультет
  советского права
- https://tomsinov.com/Istoriaotechest/tomsinov_v.a-juridicheskoe_obrazovanie_v_mgu_vo_vt.pdf
  — В. А. Томсинов, les отделения, le plan d'études, les commissions
- https://en.wikipedia.com/wiki/List_of_rectors_of_the_Moscow_State_University
  et https://ru.ruwiki.ru/wiki/Удальцов,_Иван_Дмитриевич — Удальцов
- Ю. Ю. Фролова, *Оформление дипломов о высшем образовании в советский
  период* (Tambov, 2018), via 15-iconographie-papiers.md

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
    {"doc": "Le certificat de fin d'études de Petrenko",
     "papier": "papier blanc", "grammage": "120 g", "ou": "maison", "stock": True,
     "format": "A4", "feuilles": 2,
     "note": "à l'italienne, recto seul, à 100 % · deux feuillets découpés, collés dos à "
             "dos, pliés en livret de quatre pages"},
]

NUMERO = "2416"
DATE = "«24» июня 1929 г."

ZACHETY = [
    "История ВКП(б) и ленинизм",
    "Диалектический материализм",
    "Политическая экономия",
    "История хозяйственного развития России",
    "История хозяйственного развития Западной Европы",
    "Общий курс статистики",
    "Основы советской Конституции",
    "Государственное право СССР и союзных республик",
    "Административное право",
    "Советское строительство",
    "Трудовое право",
    "Финансовое право",
    "Земельное право",
    "Хозяйственное право",
    "Кооперация и кооперативное законодательство",
    "Уголовное право",
    "Судоустройство",
    "Уголовный процесс",
    "Прокурорский надзор",
    "Госустройство буржуазных стран",
    "История политических учений",
    "Международное публичное право",
    "Немецкий язык",
]
COUPE = 12


def liste(debut, fin):
    return "\n".join(f"<li value='{i + 1}'>{m}</li>"
                     for i, m in enumerate(ZACHETY) if debut <= i < fin)


CACHET_ANGLE = f"""
<div class="angle">
  Р. С. Ф. С. Р.<br>НАРКОМПРОС<br>
  <b>1-й Московский Государственный<br>Университет</b><br>
  ФАКУЛЬТЕТ СОВЕТСКОГО ПРАВА<br>
  «<span class="ligne c">{ecrire("24", graine=611, encre=True, amplitude=.8)}</span>»
  <span class="ligne">{ecrire("июня", graine=613, encre=True, amplitude=.8)}</span>
  192<span class="ligne u">{ecrire("9", graine=614, encre=True, amplitude=.8)}</span> г.<br>
  № <span class="ligne">{ecrire(NUMERO, graine=612, encre=True, amplitude=.8)}</span>
</div>"""

SCEAU = """
<svg class="sceau" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <path id="sh" d="M 24,100 A 76,76 0 0 1 176,100"/>
  <path id="sb" d="M 30,100 A 70,70 0 0 0 170,100"/>
 </defs>
 <g filter="url(#tampon)" fill="#5b3f8c">
  <g fill="none" stroke="#5b3f8c">
   <circle cx="100" cy="100" r="88" stroke-width="3"/>
   <circle cx="100" cy="100" r="74" stroke-width="1.2"/>
  </g>
  <text font-size="11.6" letter-spacing=".9" font-family="PT">
   <textPath href="#sh" startOffset="50%" text-anchor="middle">1-й МОСКОВСКИЙ ГОСУДАРСТВЕННЫЙ</textPath>
  </text>
  <text font-size="12" letter-spacing="2.2" font-family="PT">
   <textPath href="#sb" startOffset="50%" text-anchor="middle">★ УНИВЕРСИТЕТ ★</textPath>
  </text>
  <text x="100" y="86" font-size="11" letter-spacing="1.2" text-anchor="middle" font-family="PT">ФАКУЛЬТЕТ</text>
  <text x="100" y="104" font-size="11" letter-spacing="1.2" text-anchor="middle" font-family="PT">СОВЕТСКОГО</text>
  <text x="100" y="122" font-size="11" letter-spacing="1.2" text-anchor="middle" font-family="PT">ПРАВА</text>
 </g>
</svg>"""


def signe(titre, nom, texte, graine):
    return f"""<div class="signe">
  <div class="qui">{titre}</div>
  <div class="trait"><span class="main">{ecrire(texte, graine=graine, encre=True, amplitude=1.4)}</span></div>
  <div class="imp">{nom}</div>
</div>"""


HTML = f"""<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8"><style>
@font-face {{ font-family: PT; src: url({F}/PTSerif-Regular.ttf); }}
@font-face {{ font-family: PT; src: url({F}/PTSerif-Bold.ttf); font-weight: bold; }}
@font-face {{ font-family: Plume; src: url({F}/Caveat.ttf); }}

@page {{ size: A4 landscape; margin: 7mm 13mm; }}
html, body {{ margin: 0; padding: 0; }}
body {{ font-family: PT, serif; color: #241f1c; }}

.consigne {{ font-size: 7pt; color: #7a736a; font-style: italic; text-align: center;
             height: 7mm; line-height: 1.4; }}
.feuille {{ break-after: page; }}
.feuille:last-child {{ break-after: auto; }}

.planche {{ position: relative; width: 268mm; height: 181mm; margin: 0 auto;
            border: .5px solid #8b8f94; display: flex; }}
.planche::before, .planche::after {{ content: ""; position: absolute; left: 50%;
            width: 0; height: 4mm; border-left: .5px solid #8b8f94; }}
.planche::before {{ top: -5mm; }}
.planche::after {{ bottom: -5mm; }}

.page {{ width: 50%; height: 100%; box-sizing: border-box; padding: 8mm 9mm; position: relative; }}
.cadre {{ height: 100%; box-sizing: border-box; border: 1.6px solid #3a332e;
          outline: .5px solid #3a332e; outline-offset: -2.6mm; padding: 7mm 9mm;
          display: flex; flex-direction: column; position: relative; }}

/* ── page 1 ── */
.angle {{ position: absolute; top: 5mm; left: 6mm; width: 52mm; font-size: 5.6pt;
          line-height: 1.5; text-align: center; color: #5b3f8c; letter-spacing: .03em;
          border: 1px solid #5b3f8c; padding: 1.6mm 1.4mm; transform: rotate(-1.2deg);
          opacity: .82; filter: url(#tampon); }}
.angle b {{ font-size: 6pt; }}
.angle .ligne {{ font-family: Plume, cursive; font-size: 10pt; color: #1e2a4a;
                 display: inline-block; min-width: 14mm; border-bottom: .4px solid #5b3f8c; }}
.angle .ligne.c {{ min-width: 5mm; }}
.angle .ligne.u {{ min-width: 3mm; }}
.titre {{ margin-top: 37mm; text-align: center; }}
.titre .dev {{ font-size: 7pt; letter-spacing: .12em; }}
.titre .rsfsr {{ font-size: 9pt; letter-spacing: .3em; margin-top: 7mm; }}
.titre .nk {{ font-size: 7.6pt; letter-spacing: .14em; margin-top: 1.5mm; }}
.titre h1 {{ font-size: 25pt; letter-spacing: .2em; margin: 13mm 0 2mm; }}
.titre .num {{ font-size: 11pt; }}
.titre .num > span {{ font-family: Plume, cursive; font-size: 16pt; color: #1e2a4a;
                    display: inline-block; min-width: 22mm; border-bottom: .5px solid #3a332e; }}
.titre .objet {{ font-size: 9.6pt; line-height: 1.6; margin-top: 10mm; letter-spacing: .04em; }}
.pied {{ margin-top: auto; text-align: center; font-size: 8pt; letter-spacing: .3em; }}

/* ── pages 2 et 3 ── */
.texte {{ font-size: 8.9pt; line-height: 1.55; text-align: justify; hyphens: auto;
          text-indent: 7mm; }}
.texte b {{ letter-spacing: .04em; }}
.intro {{ font-size: 8.9pt; line-height: 1.5; margin: 3mm 0 2mm; text-indent: 7mm; }}
ol {{ margin: 0; padding-left: 9mm; font-size: 8.5pt; line-height: 1.62; }}
ol li::marker {{ font-size: 8pt; }}
.total {{ font-size: 8.5pt; margin: 3mm 0 0 9mm; }}
.suite {{ font-size: 7.6pt; text-align: center; letter-spacing: .1em; margin-bottom: 3mm; }}
.fin {{ font-size: 8.6pt; line-height: 1.55; text-indent: 7mm; margin-top: auto;
        text-align: justify; }}

/* ── page 4 ── */
.lieu {{ font-size: 8.4pt; text-align: center; margin: 2mm 0 7mm; }}
.lieu > span {{ font-family: Plume, cursive; font-size: 13pt; color: #1e2a4a; }}
.signe {{ margin-bottom: 5.6mm; }}
.signe .qui {{ font-size: 7.6pt; letter-spacing: .03em; }}
.signe .trait {{ border-bottom: .5px solid #3a332e; height: 8mm; margin-left: 34mm;
                 position: relative; }}
.signe .main {{ position: absolute; left: 6mm; bottom: -.6mm; font-family: Plume, cursive;
                font-size: 16pt; color: #1e2a4a; }}
.signe .imp {{ font-size: 7.4pt; text-align: right; margin-top: .6mm; }}
.mp {{ font-size: 7pt; letter-spacing: .2em; margin-top: 2mm; }}
svg.sceau {{ position: absolute; width: 36mm; height: 36mm; left: 13mm; bottom: 15mm;
             transform: rotate(-11deg); opacity: .62; mix-blend-mode: multiply; }}
.verso {{ font-size: 6.4pt; color: #5d554e; line-height: 1.45; margin-top: auto;
          border-top: .5px solid #3a332e; padding-top: 2mm; }}
</style></head><body>
{FILTRES}
<svg width="0" height="0" style="position:absolute">
 <filter id="tampon" x="-20%" y="-20%" width="140%" height="140%">
  <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="3" seed="23" result="b"/>
  <feDisplacementMap in="SourceGraphic" in2="b" scale="1.8"
                     xChannelSelector="R" yChannelSelector="G" result="d"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.08" numOctaves="2" seed="5" result="t"/>
  <feColorMatrix in="t" type="matrix"
    values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.5 0 0 0 -0.32" result="m"/>
  <feComposite in="d" in2="m" operator="out"/>
 </filter>
</svg>

<!-- ═══ feuille 1 : l'extérieur — page 4 | page 1 ═══ -->
<div class="feuille">
<div class="consigne">Feuille 1 sur 2 — l'extérieur. Découper au trait plein ; coller dos à dos
avec la feuille 2 en la tournant comme une page ; plier au milieu, sur les petits traits.</div>
<div class="planche">

 <div class="page"><div class="cadre">
  <div class="lieu">гор. Москва, <span>{DATE}</span></div>
  {signe("Директор Университета", "(И. Удальцов)", "Удальцов", 621)}
  {signe("Декан факультета", "(Я. Бранденбургский)", "Я. Бранденбург", 622)}
  {signe("Председатель государственно-<br>административного цикла", "(Н. Волженский)", "Волженский", 623)}
  {signe("Заведующий канцелярией", "(С. Ракитин)", "С. Ракитин", 624)}
  <div class="mp">М. П.</div>
  {SCEAU}
  <div class="verso">Удостоверение выдается один раз. В случае утраты дубликат выдается
  канцелярией факультета по представлении публикации об утере в местной газете.
  Подчистки и поправки, не оговоренные подписью и печатью, делают удостоверение
  недействительным.</div>
 </div></div>

 <div class="page"><div class="cadre">
  {CACHET_ANGLE}
  <div class="titre">
   <div class="dev">ПРОЛЕТАРИИ ВСЕХ СТРАН, СОЕДИНЯЙТЕСЬ!</div>
   <div class="rsfsr">Р. С. Ф. С. Р.</div>
   <div class="nk">НАРОДНЫЙ КОМИССАРИАТ ПРОСВЕЩЕНИЯ</div>
   <h1>УДОСТОВЕРЕНИЕ</h1>
   <div class="num">№ <span>{ecrire(NUMERO, graine=601, encre=True, amplitude=.8)}</span></div>
   <div class="objet">об окончании<br><b>ФАКУЛЬТЕТА СОВЕТСКОГО ПРАВА</b><br>
   Первого Московского Государственного Университета</div>
  </div>
  <div class="pied">МОСКВА · 1929</div>
 </div></div>

</div>
</div>

<!-- ═══ feuille 2 : l'intérieur — page 2 | page 3 ═══ -->
<div class="feuille">
<div class="consigne">Feuille 2 sur 2 — l'intérieur. Face imprimée dehors : c'est le dos blanc
qui se colle contre celui de la feuille 1.</div>
<div class="planche">

 <div class="page"><div class="cadre">
  <div class="texte">Настоящее удостоверение выдано гражданину <b>ПЕТРЕНКО Бориславу
  Петровичу</b>, родившемуся в 1906 году, в том, что он в 1925 году поступил на
  факультет советского права Первого Московского Государственного Университета,
  был зачислен на <b>отделение советского строительства</b> и, выполнив полностью
  учебный план означенного отделения, в 1929 году окончил факультет.</div>
  <div class="intro">За время пребывания на факультете гр. Петренко Б. П. сдал
  установленные учебным планом зачеты по следующим предметам:</div>
  <ol>{liste(0, COUPE)}</ol>
 </div></div>

 <div class="page"><div class="cadre">
  <div class="suite">(продолжение)</div>
  <ol>{liste(COUPE, len(ZACHETY))}</ol>
  <div class="total">Всего зачетов — двадцать три (23).</div>
  <div class="fin">Удостоверение выдано на основании постановления Совета факультета
  советского права от 18 июня 1929 года и дает право на работу в органах
  советского строительства, суда и прокуратуры, а также в учреждениях и
  предприятиях по юридической части.</div>
 </div></div>

</div>
</div>
</body></html>"""

cible = RACINE / "out" / "certificat-petrenko.pdf"
rendu.pdf(HTML, cible, RACINE)
print(f"· {cible.relative_to(RACINE)}")
