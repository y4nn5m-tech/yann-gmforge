#!/usr/bin/env python3
"""
revision.py — les pages de révision, à lire sur un téléphone.

    python3 scripts/revision.py            # out/revision-magnitogorsk.html

Ce n'est pas un document de table : c'est un outil pour **apprendre avant**
la séance. Il se consulte dans les transports, debout, une main.

Six modules, et le découpage vient de ce qu'un MJ doit avoir en tête
parce que ça ne se cherche pas en pleine scène.

    les PNJ       une trentaine, rangés par zone — poste, ce qu'ils savent, ce
                  qu'ils cachent, et surtout **ce qu'ils disent des
                  autres**, qui est ce qui se perd le plus vite
    les pistes    pour chacune des dix : la version d'Igor, la vérité,
                  et le point de bascule
    les comptes   le calendrier, les huit créneaux, les distances,
                  les étapes du dé de Torche

Quatre manières de s'en servir :

    parcourir     la fiche entière, repliée ; on déplie ce qu'on veut
    réviser       des questions tirées au sort, corrigées sur place.
                  **Une question ratée revient** — dans la même série,
                  puis en priorité à la session suivante
    à voix haute  un joueur pose une question, on répond tout haut, puis on
                  compare avec la réplique et avec les mots-clés de l'aide.
                  **C'est là que vivent les répliques** : à la table, l'aide
                  ne porte que les mots
    les schémas   la chronologie et la carte des relations, en SVG

Dans les données, **la bonne réponse s'écrit toujours en premier** : c'est
lisible à la relecture. **La page tire l'ordre au sort à chaque affichage**,
et il change d'une série à l'autre.

**Le JavaScript est écrit à la main, dans la page.** Pas de paquet, pas
de CDN, pas de package.json : la règle du dépôt vise un toolchain Node,
et il n'y en a pas ici. La page fonctionne hors ligne une fois chargée.

La progression vit dans le localStorage du téléphone. Elle n'est jamais
envoyée nulle part, et l'effacer ne casse rien.

La charte vient de web/page.css, copiée dans out/ par scripts/modele.py.
Seul ce qui est propre à la révision est dans la page.
"""
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "scripts"))
from revision_donnees import MODULES, SCHEMAS, TITRE, CHAPEAU  # noqa: E402

# Le dessin de mémoire d'un PNJ ou d'un lieu : un SVG au nom de l'identifiant de sa fiche.
# Ce qui est caché y est entouré de rouge (groupe `cache`).
DESSINS = {f.stem: f.read_text(encoding="utf-8")
           for f in sorted((Path(__file__).resolve().parent / "dessins-magnitogorsk").glob("*.svg"))
           if not f.stem.startswith("plan-")}

OUT = RACINE / "out"

# ══════════════════════════════════════════════════════════════════
#  Ce qui est propre à la révision — le reste est dans page.css
# ══════════════════════════════════════════════════════════════════

CSS = """
*, *::before, *::after { box-sizing: border-box; }
body { margin: 0; padding: 0; font-family: var(--texte);
       background: var(--ground); color: var(--corps);
       -webkit-text-size-adjust: 100%; }
.enveloppe { max-width: 40rem; margin: 0 auto; padding: 0 1rem 5rem; }

/* ── la barre du haut, toujours là ──────────────────────────── */
header { position: sticky; top: 0; z-index: 10; background: var(--ground);
         border-bottom: 1px solid var(--filet); padding: .7rem 1rem .6rem;
         display: flex; align-items: baseline; gap: .8rem; }
header .marque { font-family: var(--display); font-size: 1.05rem; color: var(--encre);
                 font-weight: 600; }
header .ou { font-size: .8rem; color: var(--tres-sourd); margin-left: auto; }
header .retour { font: inherit; font-size: .85rem; background: none; border: none;
                       color: var(--lien); padding: 0; cursor: pointer; }

h1 { font-family: var(--display); font-size: 1.6rem; color: var(--encre);
     margin: 1.4rem 0 .4rem; line-height: 1.2; }
.chapeau { color: var(--sourd); margin: 0 0 1.6rem; font-size: .95rem; line-height: 1.5; }

/* ── les cartes de module, sur l'accueil ────────────────────── */
.module { display: block; width: 100%; text-align: left; font: inherit; cursor: pointer;
          background: var(--surface); border: 1px solid var(--regle); border-radius: 10px;
          padding: 1rem 1.1rem; margin-bottom: .9rem; color: inherit; }
.module:active { background: var(--voile); }
.module .nom { font-family: var(--display); font-size: 1.2rem; color: var(--encre);
               font-weight: 600; }
.module .quoi { font-size: .88rem; color: var(--sourd); margin-top: .25rem; line-height: 1.45; }
.module .jauge { height: 5px; background: var(--voile); border-radius: 3px; margin-top: .8rem;
                 overflow: hidden; }
.module .jauge i { display: block; height: 100%; background: var(--jeu-b); width: 0; }
.module .compte { font-size: .76rem; color: var(--tres-sourd); margin-top: .4rem;
                  font-variant-numeric: tabular-nums; }

/* ── les trois manières de s'en servir ──────────────────────── */
.modes { display: flex; gap: .5rem; margin: 0 0 1.4rem; }
.modes button { flex: 1; font: inherit; font-size: .88rem; padding: .6rem .3rem;
                background: var(--surface); border: 1px solid var(--regle);
                border-radius: 8px; color: var(--sourd); cursor: pointer; }
.modes button[aria-pressed="true"] { background: var(--encre); border-color: var(--encre);
                                     color: #fff; font-weight: 600; }

/* ── parcourir : les fiches ─────────────────────────────────── */
details.fiche { background: var(--surface); border: 1px solid var(--regle);
                border-radius: 9px; margin-bottom: .6rem; overflow: hidden; }
details.fiche > summary { padding: .85rem 1rem; cursor: pointer; list-style: none;
                          display: flex; align-items: baseline; gap: .6rem; }
details.fiche > summary::-webkit-details-marker { display: none; }
details.fiche > summary::after { content: "+"; margin-left: auto; color: var(--tres-sourd);
                                 font-size: 1.1rem; line-height: 1; }
details.fiche[open] > summary::after { content: "–"; }
details.fiche > summary .nom { font-weight: 600; color: var(--encre); }
details.fiche > summary .role { font-size: .82rem; color: var(--tres-sourd); }
.corps { padding: 0 1rem 1rem; font-size: .92rem; line-height: 1.55; }
.corps dl { margin: 0; }
.corps dt { font-size: .74rem; text-transform: uppercase; letter-spacing: .07em;
            color: var(--tres-sourd); margin-top: .85rem; }
.corps dd { margin: .2rem 0 0; }
.corps ul { margin: .2rem 0 0; padding-left: 1.1rem; }
.corps li { margin-bottom: .25rem; }
.corps dd p { margin: 0 0 .7rem; }
.dessin { display: block; position: relative; width: 100%; padding: 0; border: 0;
          background: none; color: inherit; font: inherit; cursor: pointer; overflow: hidden;
          border-radius: 8px; }
.dessin svg { display: block; width: 100%; height: auto; }
.dessin[aria-pressed="false"] svg { filter: blur(28px) grayscale(1); opacity: .45; }
.dessin[aria-pressed="false"]::after { content: "Dessin caché. Touche pour le voir.";
          position: absolute; inset: 0; display: flex; align-items: center;
          justify-content: center; color: var(--encre); font-size: .95rem; }
.dessin-aide { font-size: .8rem; color: var(--tres-sourd); margin-top: .35rem; }
.dessin text { font-family: var(--display); }
.corps .dit b { color: var(--encre); }
.replique { font-style: italic; color: var(--dire-t); background: var(--dire-f);
            border-left: 3px solid var(--dire-b); padding: .5rem .7rem; border-radius: 0 5px 5px 0;
            margin-top: .3rem; }
.piege { color: var(--mj-t); background: var(--mj-f); border-left: 3px solid var(--mj-b);
         padding: .5rem .7rem; border-radius: 0 5px 5px 0; margin-top: .3rem; }

.zone { font-family: var(--display); font-size: 1.15rem; color: var(--encre);
        margin: 1.8rem 0 .5rem; }
.zone:first-child { margin-top: 0; }
.zone, details.fiche { scroll-margin-top: 4rem; }
.confondre { font-size: .85rem; color: var(--sourd); margin: 0 0 .7rem; line-height: 1.45; }

/* ── réviser : le quiz ──────────────────────────────────────── */
.quiz { background: var(--surface); border: 1px solid var(--regle); border-radius: 10px;
        padding: 1.1rem; }
.quiz .ou-en { font-size: .78rem; color: var(--tres-sourd); display: flex;
               justify-content: space-between; font-variant-numeric: tabular-nums; }
.quiz .barre { height: 4px; background: var(--voile); border-radius: 2px; margin: .5rem 0 1.1rem;
               overflow: hidden; }
.quiz .barre i { display: block; height: 100%; background: var(--bleu); width: 0;
                 transition: width .25s; }
.quiz .question { font-size: 1.08rem; line-height: 1.4; color: var(--encre);
                  font-weight: 600; margin-bottom: 1rem; }
.quiz .ctx { font-size: .82rem; color: var(--tres-sourd); margin-bottom: .3rem; }
.choix { display: block; width: 100%; text-align: left; font: inherit; font-size: .95rem;
         background: var(--ground); border: 1px solid var(--regle); border-radius: 8px;
         padding: .75rem .9rem; margin-bottom: .5rem; color: inherit; cursor: pointer;
         line-height: 1.4; }
.choix:active { background: var(--voile); }
.choix[data-etat="bon"] { background: var(--jeu-f); border-color: var(--jeu-b);
                          color: var(--jeu-t); font-weight: 600; }
.choix[data-etat="rate"] { background: var(--mj-f); border-color: var(--mj-b);
                           color: var(--mj-t); }
.choix[disabled] { cursor: default; }
.pourquoi { margin-top: .9rem; padding: .8rem .9rem; background: var(--voile);
            border-radius: 8px; font-size: .9rem; line-height: 1.5; }
.pourquoi .ou { display: block; margin-top: .5rem; font-size: .76rem;
                color: var(--tres-sourd); font-family: var(--mono); }
.suite { width: 100%; font: inherit; font-size: .95rem; font-weight: 600; margin-top: .9rem;
         padding: .8rem; background: var(--encre); color: #fff; border: none;
         border-radius: 8px; cursor: pointer; }

/* ── à voix haute ───────────────────────────────────────────── */
.quiz .reponse p { margin: 0 0 .5rem; line-height: 1.5; }
.quiz .mots { margin-top: .9rem; font-size: .88rem; color: var(--mj-t); background: var(--mj-f);
              border-left: 3px solid var(--mj-b); padding: .5rem .7rem;
              border-radius: 0 5px 5px 0; }
.quiz .juge { display: flex; gap: .5rem; }
.quiz .juge .suite.non { background: var(--surface); color: var(--encre);
                         border: 1px solid var(--regle); }

/* ── le bilan ───────────────────────────────────────────────── */
.bilan { text-align: center; padding: 1.5rem 1rem; }
.bilan .score { font-family: var(--display); font-size: 3rem; color: var(--encre);
                line-height: 1; font-variant-numeric: tabular-nums; }
.bilan .sur { color: var(--tres-sourd); font-size: 1rem; }
.bilan .mot { margin: .8rem 0 1.4rem; color: var(--sourd); line-height: 1.5; }
.arevoir { text-align: left; margin-top: 1.4rem; }
.arevoir h3 { font-size: .78rem; text-transform: uppercase; letter-spacing: .07em;
              color: var(--tres-sourd); margin: 0 0 .5rem; }
.arevoir li { margin-bottom: .45rem; font-size: .9rem; line-height: 1.4; }

/* ── les schémas ────────────────────────────────────────────── */
.schema { background: var(--surface); border: 1px solid var(--regle); border-radius: 10px;
          padding: 1rem; margin-bottom: 1rem; }
.schema h3 { font-family: var(--display); font-size: 1.1rem; color: var(--encre);
             margin: 0 0 .2rem; }
.schema p.leg { font-size: .85rem; color: var(--sourd); margin: 0 0 .9rem; line-height: 1.45; }
.schema .cadre { overflow-x: auto; -webkit-overflow-scrolling: touch; }
.schema svg { display: block; min-width: 20rem; height: auto; }

.pied { margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid var(--filet);
        font-size: .8rem; color: var(--tres-sourd); line-height: 1.5; }
.pied button { font: inherit; font-size: .8rem; background: none; border: none; padding: 0;
               color: var(--lien); text-decoration: underline; cursor: pointer; }

@media (min-width: 34rem) { .enveloppe { padding-bottom: 3rem; } h1 { font-size: 1.9rem; } }
"""

# ══════════════════════════════════════════════════════════════════
#  La mécanique — écrite à la main, sans rien installer
# ══════════════════════════════════════════════════════════════════

JS = r"""
const $ = s => document.querySelector(s);
const CLE = "revision-magnitogorsk-v1";

/* Ce qu'on retient d'une session à l'autre : par question, le nombre de
   réussites d'affilée. Une question ratée repart à zéro et redevient
   prioritaire. Rien ne sort du téléphone. */
let acquis = {};
try { acquis = JSON.parse(localStorage.getItem(CLE) || "{}"); } catch (e) { acquis = {}; }
const garder = () => {
  try { localStorage.setItem(CLE, JSON.stringify(acquis)); } catch (e) {}
};

/* Un dessin arrive toujours caché, pour le refaire de tête avant de comparer.
   Un clic le montre, un autre le cache ; rien ne se retient. */
document.addEventListener("click", e => {
  const d = e.target.closest(".dessin");
  if (d) d.setAttribute("aria-pressed", d.getAttribute("aria-pressed") !== "true");
});
const dessin = f => DESSINS[f.dessin || f.id] ? `<button type="button" class="dessin"
    aria-label="Dessin de mémoire : ${f.nom}. Montrer ou cacher."
    aria-pressed="false">${DESSINS[f.dessin || f.id]}</button>
    <div class="dessin-aide">Touche le dessin pour le voir ou le cacher.</div>` : "";

/* Les PNJ ont deux familles de questions : les noms, portés par les zones, et
   ce que chacun sait, porté par les fiches. Sans famille, on prend tout. */
const questions = (m, famille) => [
  ...(famille === "savoir" ? [] : DONNEES[m].zones || []),
  ...(famille === "noms" ? [] : DONNEES[m].fiches)].flatMap(
  f => (f.questions || []).map(q => ({ ...q, ctx: f.nom, id: f.id + "/" + q.q.slice(0, 24) })));

const su = (m, famille) => questions(m, famille).filter(q => (acquis[q.id] || 0) >= 2).length;

/* Le tirage : les moins sues d'abord, et du hasard à score égal pour que
   deux séries ne se ressemblent pas. */
function serie(m, n, famille) {
  const tout = questions(m, famille).map(q => ({ q, poids: (acquis[q.id] || 0) + Math.random() }));
  tout.sort((a, b) => a.poids - b.poids);
  return tout.slice(0, Math.min(n, tout.length)).map(x => x.q);
}

let vue = { ecran: "accueil", module: null, mode: "parcourir" };
let jeu = null;

/* ── l'accueil ─────────────────────────────────────────────── */
function accueil() {
  $("#barre-retour").hidden = true;
  $("#ou").textContent = "";
  const cartes = Object.entries(DONNEES).map(([k, m]) => {
    const tot = questions(k).length, ok = su(k);
    const pct = tot ? Math.round(100 * ok / tot) : 0;
    return `<button class="module" data-module="${k}">
      <span class="nom">${m.titre}</span>
      <span class="quoi">${m.quoi}</span>
      <span class="jauge"><i style="width:${pct}%"></i></span>
      <span class="compte">${ok} sur ${tot} questions sues · ${m.fiches.length} fiches</span>
    </button>`;
  }).join("");
  $("#page").innerHTML = `<h1>${TITRE}</h1><p class="chapeau">${CHAPEAU}</p>${cartes}
    <div class="pied">Une question est « sue » après deux bonnes réponses d'affilée.
    La progression reste sur ce téléphone.
    <button id="oublier">Tout remettre à zéro</button></div>`;
  $("#page").querySelectorAll(".module").forEach(b =>
    b.onclick = () => { vue = { ecran: "module", module: b.dataset.module, mode: "parcourir" };
                        rendre(); });
  $("#oublier").onclick = () => {
    if (confirm("Effacer toute la progression ?")) { acquis = {}; garder(); rendre(); }
  };
}

/* ── un module : trois manières ────────────────────────────── */
function module_() {
  const m = DONNEES[vue.module];
  $("#barre-retour").hidden = false;
  $("#ou").textContent = m.titre;
  const onglet = (k, l) =>
    `<button data-mode="${k}" aria-pressed="${vue.mode === k}">${l}</button>`;
  const schemas = (SCHEMAS[vue.module] || []).length
    ? onglet("schemas", "Schémas") : "";
  const voix = m.fiches.some(f => f.entretien) ? onglet("voix", "À voix haute") : "";
  $("#page").innerHTML = `<h1>${m.titre}</h1><p class="chapeau">${m.quoi}</p>
    <div class="modes">${onglet("parcourir", "Parcourir")}${onglet("reviser", "Réviser")}${voix}${schemas}</div>
    <div id="zone"></div>`;
  $("#page").querySelectorAll(".modes button").forEach(b =>
    b.onclick = () => { vue.mode = b.dataset.mode; module_(); });
  if (vue.mode === "parcourir") parcourir(m);
  else if (vue.mode === "schemas") schemasDe(vue.module);
  else if (vue.mode === "voix") entretiens(m);
  else if (m.zones) familles(vue.module);
  else demarrer(vue.module);
}

/* ── parcourir ─────────────────────────────────────────────── */
function parcourir(m) {
  const par = Object.fromEntries(m.fiches.map(f => [f.id, f]));
  $("#zone").innerHTML = m.zones
    ? m.zones.map(z => `<h2 class="zone" id="${z.id}">${z.nom}</h2>
        ${z.piege ? `<p class="confondre">${z.piege}</p>` : ""}
        ${dessin(z)}
        ${fichesDe(z.fiches.map(i => par[i]))}`).join("")
    : fichesDe(m.fiches);
}

function fichesDe(fiches) {
  return fiches.map(f => {
    const bloc = (titre, html) => html ? `<dt>${titre}</dt><dd>${html}</dd>` : "";
    const liste = t => Array.isArray(t) ? `<ul>${t.map(x => `<li>${x}</li>`).join("")}</ul>` : t;
    const dits = (f.dit || []).map(d => `<li class="dit"><b>${d.qui}</b> — ${d.quoi}</li>`).join("");
    return `<details class="fiche" id="${f.id}"><summary>
        <span class="nom">${f.nom}</span><span class="role">${f.role || ""}</span></summary>
      <div class="corps"><dl>
        ${f.histoire ? bloc(`Son histoire, racontée par ${f.eux ? "eux" : f.elle ? "elle" : "lui"}`,
            f.histoire.map(p => `<p>${p}</p>`).join("")) : ""}
        ${f.histoire ? bloc(f.eux ? "Ils ne diront pas" : `${f.elle ? "Elle" : "Il"} ne dira pas`, liste(f.cache)) : ""}
        ${f.voit ? bloc("Ce qu'on voit", f.voit.map(p => `<p>${p}</p>`).join("")) : ""}
        ${f.voit ? bloc("Ce que le lieu cache", liste(f.cache)) : ""}
        ${f.recit ? bloc("L'histoire", f.recit.map(p => `<p>${p}</p>`).join("")) : ""}
        ${f.recit ? bloc(f.lieuLabel, f.lieu) : ""}
        ${bloc("Son dessin", dessin(f))}
        ${f.recit ? "" : bloc(f.lieuLabel || "Où", f.lieu)}
        ${bloc("Ce qu'il faut savoir", liste(f.sait))}
        ${f.histoire || f.voit ? "" : bloc("Ce qu'il tait", liste(f.cache))}
        ${f.discussion ? bloc("Discussion",
            f.entretien.map(e => `<p><b>${e.q}</b></p>${liste(e.r)}`).join("")
            + `<p><b>À retenir</b></p>${liste(f.discussion)}`) : ""}
        ${dits ? `<dt>Ce qu'il dit des autres</dt><dd><ul>${dits}</ul></dd>` : ""}
        ${f.replique ? `<dt>Sa phrase</dt><dd class="replique">${f.replique}</dd>` : ""}
        ${f.piege ? `<dt>À ne pas faire</dt><dd class="piege">${f.piege}</dd>` : ""}
      </dl></div></details>`;
  }).join("");
}

/* ── réviser ───────────────────────────────────────────────── */
function familles(m) {
  const carte = (famille, nom, quoi) => `<button class="module" data-famille="${famille}">
    <span class="nom">${nom}</span><span class="quoi">${quoi}</span>
    <span class="compte">${su(m, famille)} sur ${questions(m, famille).length} questions sues</span>
    </button>`;
  $("#zone").innerHTML = carte("noms", "Les noms", "Qui fait quoi. Des questions rapides.")
    + carte("savoir", "Ce qu'ils savent", "Ce que chacun sait, tait, et dit des autres.");
  $("#zone").querySelectorAll(".module").forEach(b =>
    b.onclick = () => demarrer(m, b.dataset.famille));
}

function demarrer(m, famille) {
  jeu = { famille, file: serie(m, 10, famille), i: 0, bons: 0, rates: [], repondu: false };
  if (!jeu.file.length) { $("#zone").innerHTML = `<p class="chapeau">Pas encore de question ici.</p>`;
                          return; }
  poser();
}

/* Les choix sont écrits avec la bonne réponse en tête — c'est lisible à
   l'écriture, et illisible à la révision : on coche la première sans lire.
   L'ordre est donc tiré à chaque affichage, et il change d'une série à
   l'autre pour qu'on ne mémorise pas une position. */
function melange(t) {
  for (let i = t.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [t[i], t[j]] = [t[j], t[i]];
  }
  return t;
}

function poser() {
  if (jeu.i >= jeu.file.length) return bilan();
  const q = jeu.file[jeu.i];
  jeu.repondu = false;
  const ordre = melange(q.choix.map((_, i) => i));
  const pct = Math.round(100 * jeu.i / jeu.file.length);
  $("#zone").innerHTML = `<div class="quiz">
    <div class="ou-en"><span>Question ${jeu.i + 1} sur ${jeu.file.length}</span>
      <span>${jeu.bons} bonne${jeu.bons > 1 ? "s" : ""}</span></div>
    <div class="barre"><i style="width:${pct}%"></i></div>
    ${q.ctx ? `<div class="ctx">${q.ctx}</div>` : ""}
    <div class="question">${q.q}</div>
    <div id="choix">${ordre.map(i =>
      `<button class="choix" data-i="${i}">${q.choix[i]}</button>`).join("")}</div>
    <div id="apres"></div></div>`;
  $("#choix").querySelectorAll(".choix").forEach(b => b.onclick = () => repondre(+b.dataset.i));
}

function repondre(choisi) {
  if (jeu.repondu) return;
  jeu.repondu = true;
  const q = jeu.file[jeu.i], juste = choisi === q.bonne;
  $("#choix").querySelectorAll(".choix").forEach(b => {
    b.disabled = true;
    const i = +b.dataset.i;
    if (i === q.bonne) b.dataset.etat = "bon";
    else if (i === choisi) b.dataset.etat = "rate";
  });
  if (juste) { jeu.bons++; acquis[q.id] = (acquis[q.id] || 0) + 1; }
  else { acquis[q.id] = 0; jeu.rates.push(q); }
  garder();
  $("#apres").innerHTML = `<div class="pourquoi">${q.pourquoi}
      ${q.ou ? `<span class="ou">${q.ou}</span>` : ""}</div>
    <button class="suite">${jeu.i + 1 < jeu.file.length ? "Suivante" : "Terminer"}</button>`;
  $("#apres").querySelector(".suite").onclick = () => { jeu.i++; poser(); };
}

function bilan() {
  const n = jeu.file.length, mot =
    jeu.bons === n ? "Rien à revoir." :
    jeu.bons >= n * 0.7 ? "Ce qui a été raté revient à la prochaine série." :
    "Les questions ratées reviendront en priorité.";
  const revoir = jeu.rates.length ? `<div class="arevoir"><h3>À revoir</h3><ul>${
    jeu.rates.map(q => `<li><b>${q.q}</b><br>${q.choix[q.bonne]}</li>`).join("")}</ul></div>` : "";
  $("#zone").innerHTML = `<div class="quiz bilan">
    <div class="score">${jeu.bons}<span class="sur"> / ${n}</span></div>
    <p class="mot">${mot}</p>
    <button class="suite" id="encore">Une autre série</button>${revoir}</div>`;
  $("#encore").onclick = () => demarrer(vue.module, jeu.famille);
}

/* ── à voix haute ──────────────────────────────────────────── */
const cleVoix = (f, e) => f.id + "/voix/" + e.q.slice(0, 40);

function entretiens(m) {
  const fiches = m.fiches.filter(f => f.entretien);
  $("#zone").innerHTML = `<p class="chapeau">Un joueur te parle. Réponds à voix haute, puis
    regarde ce que le personnage dit.</p>` + fiches.map((f, i) => {
    const ok = f.entretien.filter(e => (acquis[cleVoix(f, e)] || 0) >= 2).length;
    return `<button class="module" data-f="${i}"><span class="nom">${f.nom}</span>
      <span class="quoi">${f.role}</span>
      <span class="compte">${ok} sur ${f.entretien.length} réponses sues</span></button>`;
  }).join("");
  $("#zone").querySelectorAll(".module").forEach(b =>
    b.onclick = () => entretien(m, fiches[+b.dataset.f]));
}

function entretien(m, f) {
  const file = f.entretien.map(e => ({ e, poids: (acquis[cleVoix(f, e)] || 0) + Math.random() }))
    .sort((a, b) => a.poids - b.poids).map(x => x.e);
  const n = file.length;
  let faites = 0;
  const demander = () => {
    if (!file.length) return entretiens(m);
    const e = file[0];
    $("#zone").innerHTML = `<div class="quiz">
      <div class="ou-en"><span>${f.nom}</span><span>${faites} sur ${n}</span></div>
      <div class="barre"><i style="width:${Math.round(100 * faites / n)}%"></i></div>
      <div class="question">« ${e.q} »</div>
      <div id="apres"><button class="suite">Voir sa réponse</button></div></div>`;
    $("#apres .suite").onclick = () => {
      $("#apres").innerHTML = `<div class="reponse">${e.r.map(x => `<p>${x}</p>`).join("")}</div>
        <div class="mots">${e.mots}</div>
        <div class="juge"><button class="suite non">À revoir</button>
          <button class="suite oui">Je l'avais</button></div>`;
      const juger = su => {
        acquis[cleVoix(f, e)] = su ? (acquis[cleVoix(f, e)] || 0) + 1 : 0;
        garder();
        file.shift();
        if (su) faites++; else file.push(e);
        demander();
      };
      $("#apres .non").onclick = () => juger(false);
      $("#apres .oui").onclick = () => juger(true);
    };
  };
  demander();
}

/* ── les schémas ───────────────────────────────────────────── */
function schemasDe(m) {
  $("#zone").innerHTML = (SCHEMAS[m] || []).map(s => `<div class="schema">
    <h3>${s.titre}</h3><p class="leg">${s.leg}</p>
    <div class="cadre">${s.svg}</div></div>`).join("");
}

function rendre() {
  window.scrollTo(0, 0);
  if (vue.ecran === "accueil") accueil(); else module_();
}
$("#barre-retour").onclick = () => { vue = { ecran: "accueil", module: null, mode: "parcourir" };
                                     rendre(); };

/* Arrivé d'un dessin de l'aide, l'adresse dit d'où : #fiokla~aide-magnitogorsk-deserteur. Le retour
   est un vrai lien vers ce dessin : l'historique ne répond pas partout. */
const [venuFiche, venuPage] = decodeURIComponent(location.hash.slice(1)).split("~");
if (/^[\w-]+$/.test(venuPage || ""))
  $("#barre-retour").outerHTML = `<a class="retour" id="barre-retour"
    href="${venuPage}.html#dessin-${encodeURIComponent(venuFiche)}">‹ Retour à l’aide</a>`;

/* L'aide ouvre une fiche ou une zone par son adresse : revision-….html#nesteroff. */
function ouvrir(id) {
  const trouve = Object.entries(DONNEES).find(([, m]) =>
    [...m.fiches, ...(m.zones || [])].some(f => f.id === id));
  if (!trouve) return rendre();
  vue = { ecran: "module", module: trouve[0], mode: "parcourir" };
  rendre();
  const cible = document.getElementById(id);
  if (cible.tagName === "DETAILS") cible.open = true;
  cible.scrollIntoView();
}
const adresse = () => ouvrir(decodeURIComponent(location.hash.slice(1)).split("~")[0]);
window.addEventListener("hashchange", adresse);
adresse();
"""


def page():
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<title>{TITRE} — révision</title>
<link rel="stylesheet" href="page.css">
<style>{CSS}</style>
</head>
<body>
<header>
  <button class="retour" id="barre-retour" hidden>‹ Les modules</button>
  <span class="marque">Magnitogorsk</span>
  <span class="ou" id="ou"></span>
</header>
<main class="enveloppe" id="page"></main>
<script>
const TITRE = {json.dumps(TITRE)};
const CHAPEAU = {json.dumps(CHAPEAU)};
const DONNEES = {json.dumps(MODULES, ensure_ascii=False)};
const SCHEMAS = {json.dumps(SCHEMAS, ensure_ascii=False)};
const DESSINS = {json.dumps(DESSINS, ensure_ascii=False)};
{JS}
</script>
</body>
</html>"""


def main():
    OUT.mkdir(exist_ok=True)
    cible = OUT / "revision-magnitogorsk.html"
    cible.write_text(page(), encoding="utf-8")
    n_f = sum(len(m["fiches"]) for m in MODULES.values())
    n_q = sum(len(f.get("questions", [])) for m in MODULES.values() for f in m["fiches"])
    print(f"· {cible.relative_to(RACINE)} — {len(MODULES)} modules, "
          f"{n_f} fiches, {n_q} questions, {cible.stat().st_size // 1024} Ko")


if __name__ == "__main__":
    main()
