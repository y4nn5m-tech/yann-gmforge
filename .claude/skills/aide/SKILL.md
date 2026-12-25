---
name: aide
description: À utiliser quand Yannick veut générer, compléter ou mettre à jour l'aide de jeu d'un scénario qui a une préparation — « on fait l'aide », « l'aide de l'acte 1 », « reporte dans l'aide », ou au bilan d'une journée de jeu répétée, quand l'aide a des « à reporter ».
---

# L'aide de jeu, tirée de la préparation

**Lire d'abord la skill `scenario`** (`.claude/skills/scenario/SKILL.md`). Puis le modèle, qui dit
comment s'écrit une aide : `modele/MODELE-livrable-aide-de-jeu.md`, `MODELE-formes.md` (la forme du
scénario), `MODELE-systemes.md` (le jeu), et `MODELE-livrable-feuille.md` pour les pages de
consultation. Ici, seulement le procédé.

## Les trois règles

- **L'aide est le seul document de la séance.** C'est donc le régime « aide de jeu livrée seule »
  du modèle : la couverture garde la vérité en bref, le pilotage et le ton, et le livret finit par
  des pages de consultation. Pas de renvoi à une note : un arbitrage s'écrit comme un fait, au
  présent, comme dans la préparation.
- **Rien n'entre dans l'aide qui ne soit pas dans la préparation.** Ce qui manque se décide, s'écrit
  en préparation (phrase montrée avant), puis passe dans l'aide. L'aide n'est jamais en avance.
- **Une correction ne se fait jamais dans l'aide seule.** La préparation d'abord, l'aide ensuite,
  dans la même passe.

## Le plan de l'aide suit l'index

L'index est déjà le découpage de l'aide :

| Dans l'index | Dans l'aide |
|---|---|
| « Toujours » | la couverture : trente secondes avant de jouer, les choses à ne pas oublier, le pense-bête matériel, les règles qui reviennent, la légende |
| les scènes linéaires d'ouverture | la rampe |
| une entrée « Par lieu » | **une unité**, qui porte son titre : ce qu'on dit, qui est là, ce qu'ils disent des autres, les jets, ce que le lieu referme |
| une entrée « Par PNJ » | une unité de nœud, seulement pour le PNJ qui relie tout ; les autres vivent dans les unités de leurs lieux |
| « Par jour » | ce qui tombe à date fixe, dans l'unité où ça tombe, et une page de consultation du calendrier |
| « Par dossier » | **une page de consultation par dossier** : les indices et où les prendre, noms, heures, chiffres, pièges. C'est ce que portait la feuille de conduite : ce qu'on vérifie du doigt pendant que les joueurs recoupent |
| les actes suivants, l'épilogue | leurs unités, dans l'ordre |

Une unité se nourrit **exactement** des sections de son entrée d'index. Si elle a besoin d'une
section qui n'y est pas, on l'ajoute d'abord à l'entrée. C'est ce qui permet de retrouver, quand
une section de la préparation change, les unités à reprendre : on cherche le titre de la section
dans l'index, et les entrées qui le citent sont les unités à reprendre.

## Générer

1. **Le plan d'abord, en conversation** : la liste des unités dans l'ordre, chacune avec son entrée
   d'index. Validé avant toute écriture.
2. **Une unité à la fois** :
   - `python3 scripts/verifier-index.py <s> --entree "<titre>"`, puis lire ces plages et rien d'autre ;
   - écrire l'unité en conversation, selon le chapitre du modèle ;
   - attendre **« validé »**, puis écrire le fragment dans `src/aide-<s>/`.
3. **Compiler toutes les trois ou quatre unités**, `python3 build.py aide-<s>`, comme un lint : un
   contrôle qui échoue se corrige dans le fragment, jamais en désactivant le contrôle.
4. Une campagne n'a **qu'une aide** : elle se construit par parties (l'acte 1, puis les suivants),
   dans le même répertoire. L'ancienne aide se retire quand la nouvelle couvre ce qu'elle couvrait,
   sur demande.

## Mettre à jour

Au bilan d'une journée de jeu répétée, ou entre deux séances :

1. Prendre les « à reporter » de l'aide.
2. `python3 scripts/verifier-vues.py <s>` : il nomme les pages et les fiches de révision dont une
   section source a changé.
3. Reprendre ces unités, montrées avant d'être écrites, puis compiler.
4. Pour chaque vue relue : `python3 scripts/verifier-vues.py <s> --relu <vue>`. Une page nouvelle
   s'ajoute d'abord à `preparation/<s>/vues.md`.

## Clore l'étape

Le relevé de la skill `scenario`. Pour l'aide : « à jour » avec la liste des unités écrites ou
reprises, et la sortie des contrôles.

## Erreurs déjà faites

| Ce qui s'est passé | Ce qui l'évite |
|---|---|
| une aide tirée avant la préparation, que plus rien ne mettait à jour | l'aide se tire de la préparation, et seulement d'elle |
| une feuille de conduite à part, consultée à côté du livret | les pages de consultation par dossier, dans l'aide |
| une rampe écrite en pages autonomes, sans progression | la rampe se relit d'affilée, à voix haute, avant validation |
