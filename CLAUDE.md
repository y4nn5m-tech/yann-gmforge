# Notes pour Claude Code

`yann-gmforge` transforme un scénario du commerce en documents menables. Le dépôt contient trois
couches qu'il ne faut pas confondre : le **modèle** (`modele/`, la doctrine éditoriale — ce qui dure),
la **chaîne** (`build.py`, `filters/`, `assets/` — remplaçable), les **documents** (`src/`).

`travail/<scénario>/` est en dehors des trois, et volontairement : des notes de travail en Markdown
libre, versionnées et greppables, que `build.py` ne lit pas. Ni charte, ni contrôles, ni plafond de
volume — elles cherchent l'exhaustivité, et les documents de `src/` s'en tirent ensuite. Un
répertoire de travail ne se crée qu'à la demande ; il n'y en a pas pour la plupart des scénarios.

`archives/<scénario>/` garde les documents remplacés. **Ils ne sont plus à jour : ne pas les lire comme
source, ne pas en copier une phrase.** Rien ne les compile ni ne les publie.

Deux chemins, et ils n'ont presque rien en commun. Lis celui qui correspond à la demande.

---

# 1. Produire un document

## D'abord lire le modèle, toujours

**Ne commence pas à écrire avant d'avoir lu `modele/`.** Ce n'est pas de la documentation d'appoint :
c'est l'autorité sur le contenu, et rien dans ce dépôt ne la remplace.

Dans l'ordre :

1. `modele/instructions-projet.md` — le déroulé d'une demande, en quatre étapes. **Il s'applique ici
   aussi.** En particulier : l'analyse se fait **en conversation, sans produire aucun document**, et on
   **ne devine jamais** quel livrable est demandé — on le demande ;
2. `modele/MODELE-socle.md` — le socle commun : code couleur, charte, règles qui valent pour les deux
   livrables. Il indique en tête les autres chapitres à charger ;
3. `modele/MODELE-analyse.md` — **toujours, et en premier** parmi les chapitres : la grille de lecture
   et les typologies servent dès l'analyse ;
4. puis, selon le cas : `modele/MODELE-livrable-aide-de-jeu.md` ou
   `modele/MODELE-livrable-dossier-prep.md`, `modele/MODELE-formes.md` (selon la forme d'intrigue),
   `modele/MODELE-systemes.md` (selon le jeu), `modele/MODELE-accessoires.md` (si la demande porte
   sur un objet de table — rapport, lettre, carnet, formulaire, plan).

Après un scénario traité, le retour d'expérience se consigne dans `modele/JOURNAL-passages.md` —
jamais dans le socle. **Cette entrée s'écrit d'office, sans la demander** : dès que le dernier
livrable est validé et que ses contrôles passent, l'écrire dans la même passe que le reste, avant de
proposer le commit. Un passage sur un scénario déjà traité s'ajoute en `### Nième passage` sous sa
section, et l'en-tête de la section est mis à jour ; il ne remplace jamais ce qui précède.
Ces fichiers **sont** le modèle : le dépôt en est la seule source, il n'y a rien à reporter ailleurs.
Une règle qui change se modifie ici, une fois. Voir `modele/README.md`.

## Dépouiller la source : la passe mécanique d'abord

Quand la source est un PDF, **ne pas la lire page à page en image**. Lancer d'abord :

```
python3 scripts/extraire.py <le.pdf> --nom <nom-du-scenario>
```

Ça produit `sources/<nom>/texte.txt` — greppable, ce qui est le vrai bénéfice : toute la méthode du
modèle repose sur des croisements que l'auteur n'a pas faits, et `grep -n` les rend exhaustifs au lieu
de les faire dépendre de ce qu'on se rappelle avoir vu vingt pages plus tôt.

Et surtout `sources/<nom>/manifeste.md`, qui **signale ce que l'extraction n'a pas su lire**. Une page
dont la densité de texte s'effondre porte le plan ou une pleine page illustrée. Ces pages-là — et
elles seules — se regardent en image :

```
python3 scripts/extraire.py <le.pdf> --nom <nom> --rendre
```

Le manifeste rappelle aussi ce qu'on **ne peut pas** trancher depuis le texte à plat : le niveau
typographique (dont dépend le test « la source est-elle lisible ? »), les légendes d'illustration, les
tableaux, les colonnes. Sur ces quatre points, revenir au PDF.

`sources/` est ignoré par git : c'est le texte du scénario mot pour mot, pas une reformulation.

## Démarrer un document

Un document est un répertoire `src/<nom>/` contenant des fragments Markdown. **La numérotation est le
plan** : les fragments sont concaténés dans l'ordre alphabétique, et `00-`, `10-`, `20-` laissent la
place d'insérer une section sans tout renommer.

```
src/note-bun-and-run/
  00-couverture.md     ← porte l'en-tête YAML
  10-arbitrages.md
  20-annonces.md
  …
```

L'en-tête YAML va dans le **premier** fragment, et lui seul :

```yaml
---
title: "Bun & Run"
subtitle: "Note d'arbitrage"
scenario: "Bun & Run"        # groupe les documents d'un même scénario sur l'index
type: note                   # note | aide | annote | feuille | prep — déclaré, jamais deviné
jeu: "Fevertown — kit de découverte v1.2"
pied: "BUN & RUN — note d'arbitrage"
lang: fr
---
```

**Quatre livrables, et `type:` décide des contrôles.** `aide` — le livret de table, une unité par
page. `note` — huit à douze pages qui complètent la source. `annote` — **le scénario annoté**, la
source ramenée à son ossature dans son ordre, qui **remplace** la note quand la source est de la prose
dense. Le mesurer avant de l'écrire : sur une source déjà en mots-clés, il ne fait que doubler le
scénario. `feuille` — **la feuille de conduite**, six pages au plus, sans une ligne à dire : ce qu'on
cherche du doigt pendant que les joueurs recoupent. Elle **double** le livret, elle ne le remplace
pas — voir `modele/MODELE-livrable-feuille.md`.

**Un cinquième type, qui n'est pas un livrable.** `prep` — la page de suivi : ce qu'il reste à
préparer pour une campagne, coché entre les séances. Rien n'y est à dire, rien ne s'y cherche en
jeu ; elle vit sur le site parce qu'une ligne cochée se commite et se republie. Elle coule comme la
note et **échappe à tous les contrôles**, volume compris.

**La note s'ouvre par une explication de texte**, d'une page au plus : elle ne raconte rien du
scénario — le MJ vient de le lire — mais nomme son espèce, le verbe des joueurs, les compteurs à tenir
et les points de rupture. Le test : *chaque phrase doit apprendre quelque chose à quelqu'un qui vient
de refermer la source.*

**`type` n'est pas décoratif : c'est lui qui décide des contrôles** — le volume et le remplissage
pour une note, le débordement d'unité pour une aide de jeu. Il a été deviné un temps en reniflant le mot « note » dans `pied`, si bien qu'un pied
libellé autrement désactivait l'alarme en silence ; le reniflage reste en repli, mais un document neuf
déclare `type`.

`scenario` et `jeu` ne servent qu'à la page d'accueil du site : ils regroupent les documents d'un même
scénario et nomment le jeu au-dessus. Les omettre ne casse rien — le titre sert alors de groupe.

## Écrire

Les conventions — blocs de couleur, sections, tableaux de grille à largeurs déclarées, micro-grilles —
sont dans `README.md`, avec un exemple de chacune. Deux rappels qui coûtent cher quand on les oublie :

- **les cinq couleurs sont un langage**, pas de la mise en forme : `dire` (ce qu'on peut dire aux
  joueurs) · `jeu` (mécanique) · `mj` (réservé au MJ) · `obj` (pilotage de scène) · `warn`
  (arbitrage). N'en ajoute aucune, n'en détourne aucune ;
- **ne jamais renvoyer à un numéro de page** dans le corps du texte : la pagination bouge à chaque
  reprise. Renvoyer par le titre. Un contrôle le vérifie ;
- **dans l'aide de jeu, un encart se pose où sa matière sert**, pas en pile à la fin de l'unité. Ce
  qu'on lit avant de parler en tête (deux au plus), la descente par paliers ensuite avec le jet juste
  après la phrase qui le déclenche et la vérité juste après l'indice qu'elle explique, la sortie en
  pied. Test : un encart doit répondre à une phrase qui vient d'être dite ; s'il n'en dépend
  d'aucune, c'est un palier. Un contrôle l'avertit.

## Valider le fond avant de compiler

**L'échange sur le contenu se fait sur le Markdown, en conversation.** Ne pas compiler pour montrer le
résultat, ne pas ouvrir de navigateur, ne rien rendre en local pour faire valider : ce qui se discute
à cette étape, c'est le fond — les arbitrages retenus, les chiffres, les croisements, le découpage.
La mise en forme est arrêtée depuis longtemps et n'a pas besoin d'être revue à chaque document.

Tant que le fond n'est pas validé, on itère sur les fragments. Rien d'autre.

## Puis compiler — comme un lint, pas comme un aperçu

Une fois le fond validé :

```
python3 build.py <nom-du-document>
```

Trois sorties dans `out/`, puis les contrôles. **C'est le seul but de cette compilation locale** :
les contrôles n'existent qu'au moment du build, et sans elle on découvrirait en CI, après le push,
qu'une note fait 17 pages. Le PDF produit ne se montre pas et ne s'ouvre pas — il n'est là que pour
être mesuré.

**Un contrôle qui échoue signale un défaut du document, pas un défaut du script** — ne jamais le
désactiver pour faire passer un build. Corriger les fragments, recompiler.

Une exception à connaître : **le contrôle « charte d'impression » signale un défaut de la feuille**,
pas du document. Il existe parce qu'un commentaire CSS imbriqué a fait tomber le `@font-face` de la
police régulière sans rien casser visiblement — le texte passait sur une police système, plus large,
et les unités débordaient. WeasyPrint le disait en avertissement, et le build l'ignorait.

| Contrôle | Sur quoi | Ce qu'il attrape |
|---|---|---|
| volume | note | une note d'arbitrage de plus de 15 pages : il y a de la recopie |
| explication de texte | note | plus de 3 000 signes en tête de note : elle raconte au lieu d'exposer |
| pages presque vides | note | une page qui ne porte qu'une ou deux lignes |
| renvois d'arbitrage | note | un `(A4)` qui ne pointe sur aucun arbitrage défini |
| numéros de page | les deux | un « voir page 12 » dans le corps du texte |
| charte d'impression | les deux | un avertissement de WeasyPrint : sélecteur invalide, police introuvable |
| budget de densité | aide | une unité rendue seule qui tient sur deux pages : elle a enflé |
| encarts à leur place | aide | plus de deux encarts avant le premier palier, ou en pied d'unité |
| lignes à dire | aide | une ligne à dire de plus de 110 signes : elle est rédigée au lieu d'être notée |
| volume | feuille | plus de 6 pages : ce n'est plus une feuille, c'est une note qui a repris du texte |

**Les contrôles ne sont pas les mêmes selon `type:`.** Une aide de jeu n'est pas mesurée au
remplissage — une unité à moitié pleine y est normale — et ses renvois `— A4` pointent vers la note,
donc ils ne sont pas vérifiés. Ce qui s'y mesure, c'est le débordement, et lui seul.
La feuille et la page de suivi coulent comme la note mais **échappent à tous les contrôles du
livret** : ils mesurent un texte qu'elles n'ont pas. Leur remplissage est un avertissement, jamais un
échec — une feuille de listes finit ses pages là où la liste finit.

Un avertissement (`·`) n'arrête pas le build : une page à 27 % est souvent une fin de section
légitime. Un `ÉCHEC` sort en code 1.

**Le budget de densité est un avertissement, pas une faute.** Les documents se mènent sur écran, où
l'unité est une section et non une page : ce qui reste dur, c'est « une unité = un point de
consultation ». Quand une unité déborde, chercher d'abord ce qui a enflé — prose d'encart, aparté de
production, redondance avec la voisine —, puis scinder. **Ne jamais rogner la matière à dire pour
récupérer une page** : le PDF a le droit de couper une unité en deux, personne ne l'imprime.

## Commit, push, et c'est la CI qui publie

**Ne jamais committer ni pousser sans accord explicite.** Le fond validé et les contrôles passés, le
demander, puis committer les fragments (`src/`) — jamais `out/`, ni `sources/`, tous deux ignorés.

Le push déclenche la CI, qui recompile, rejoue les contrôles, **vérifie la reproductibilité** en
compilant deux fois et en comparant les empreintes, reconstruit la page d'accueil et déploie sur
GitHub Pages. C'est **là** que le document se regarde : sur le site déployé, pas en local.

La page d'accueil (`scripts/index.py`) se reconstruit entièrement à chaque passage, en lisant les
en-têtes YAML de `src/`. Il n'y a aucune liste à tenir à jour : ajouter un scénario, c'est ajouter un
répertoire.

---

# 2. Toucher à la chaîne

## La règle qui prime sur toutes les autres

**Le PDF est reproductible au bit près, et il doit le rester.** Ce n'est pas un confort : c'est le seul
moyen de savoir qu'une modification de contenu n'a pas déplacé la pagination. Trois choses le
garantissent, et chacune se casse en silence :

1. **la police est embarquée** dans `assets/fonts/` et appelée en `@font-face` sous le nom
   `DejaVuVendored`. Ne jamais la remplacer par un appel système, ne jamais « simplifier » le
   `font-family`. Une DejaVu absente ou d'une autre version décale les retours à la ligne, et une unité
   qui tenait tout juste déborde d'une ligne — invisible au diff, fatal au document ;
2. **`SOURCE_DATE_EPOCH` est fixé** en tête de `build.py`. Sans lui, WeasyPrint horodate le PDF et deux
   compilations identiques donnent deux empreintes différentes ;
3. **les versions sont épinglées** dans `.github/workflows/build.yml` (pandoc 3.1.3, WeasyPrint 69.0).
   Les relever est une décision à prendre exprès, suivie d'une vérification visuelle.

Vérification, après toute modification de `build.py`, des `assets/` ou du filtre :

```
python3 build.py <doc> && sha256sum out/*.pdf
python3 build.py <doc> && sha256sum out/*.pdf   # doit être identique
```

## Ce qui ne se réorganise pas

- **`assets/print.css` est une charte arrêtée**, pas une feuille à améliorer. Les corps, les couleurs,
  les marges, la taille du texte ont été réglés à l'usage, sur des documents imprimés et menés en
  partie. Ne pas y toucher sans demande explicite — et surtout pas au nom de la lisibilité à l'écran :
  ce fichier ne sert qu'à l'impression.
- **`assets/print.css` est la charte, et il n'en existe pas de copie.** Le socle en portait une, du
  temps où des documents se composaient hors dépôt ; elle avait divergé de 85 lignes avant qu'on la
  retire. Le socle garde les **valeurs arrêtées** — corps, marges, teintes, régimes — et renvoie ici
  pour le reste. Une règle de mise en forme ne s'écrit donc qu'à un seul endroit.
- **L'arborescence est stable**, et la numérotation des fragments est le plan des documents.
- **Pas de dépendance JavaScript.** La chaîne est Python + pandoc + un filtre Lua. Il n'y a pas de
  `package.json` et il n'en faut pas : un lanceur de tâches ne justifie pas un toolchain Node. Si un
  jour le rendu PDF passe à Chromium, ce sera une décision de fond, discutée d'abord.
- **`modele/` n'est pas du code** : ne pas le reformater, ne pas le linter, ne pas y passer d'outil
  automatique.

## Un piège de mesure, déjà tombé deux fois

Le taux de remplissage se calcule en parcourant l'arbre de boîtes de WeasyPrint et en prenant le bas de
la dernière `LineBox` de chaque page — **en excluant les boîtes dont le nom de type contient
`Margin`**. Sans cette exclusion, le pied de page est compté et toutes les pages sortent à 102 %. La
méthode a été fausse deux fois avant d'être juste ; ne pas la « simplifier ».

## Le site est le support de jeu

En HTML, `.unit { break-before: page }` n'existe pas : `screen.css` traduit l'unité en section. Ce
n'est pas une dégradation — c'est le régime dans lequel les documents se mènent réellement.

Ce qui remplace la page : **le panneau de navigation**, construit par `build.py` après pandoc — un
bouton flottant l'ouvre depuis n'importe où, il s'épingle en colonne sur grand écran, et il se referme
seul quand on clique une entrée. Le mécanisme est `:target`, **sans une ligne de JavaScript** (il n'y en a que
dans la page de séance, `assets/seance.html`, qui joue les sons autour de l'aide). Plus
**les tableaux défilants** sur petit écran et une media query sous 40 rem.
Le panneau ne vient pas de `--toc`, qui n'est plus passé : sur un livret pandoc ne remontait pas les
titres, imbriqués à deux niveaux (`.unit` > `.head`) ; sur la note et l'annoté, dont les `h2` sont à la
racine, son sommaire s'affichait en doublon du panneau.

L'EPUB reste une conversion : ni sommaire injecté, ni tableaux défilants — `web.css`, qui les porte,
n'est chargé que par le site.
