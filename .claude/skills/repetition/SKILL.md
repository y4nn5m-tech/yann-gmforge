---
name: repetition
description: À utiliser quand Yannick reprend, joue ou consigne une répétition à blanc d'un scénario — « on continue la répétition », « validé, continue », « consigne », « on joue les deux branches » — ou quand il pose une question sur sa préparation ou sur la conduite du MJ (« je ne me souviens plus… », « est-ce que je dois… ? »).
---

# Répétition à blanc

Le procédé d'une répétition : jouer un morceau, le faire valider, puis mettre à jour **tous** les
documents qu'il touche. **Chaque chose a une seule place**, et c'est ce qui dérive quand on consigne
vite.

## Les documents, par rôle

Les fichiers se trouvent par leur rôle, jamais par leur numéro : la numérotation change d'un
scénario à l'autre. `<s>` est le nom du scénario.

| Rôle | Où le trouver | Ce qu'il contient, et rien d'autre |
|---|---|---|
| **le dialogue** | `travail/<s>/*-repetitions-dialogue.md` | ce qui se dit à la table : titres de scène, répliques nommées, didascalies courtes `*(un temps)*`. **Aucune ligne qui commence par `>`** |
| **le carnet** | `travail/<s>/*-repetitions.md` (pas le dialogue) | le pourquoi : règle mère, règles dégagées, fil de la répétition, fautes relevées, et en fin de fichier la section « Les encarts de conduite, scène par scène » |
| **la préparation** | `preparation/<s>/` | **ce qu'on mène à la table, et elle fait foi.** Une décision qui n'y est pas n'existe pas le jour de la partie. Jamais le fichier de même nom dans `travail/` |
| **l'index** | `preparation/<s>/*-index.md` | par lieu, par PNJ, par jour : les sections de la préparation à lire, désignées par leur **titre**, jamais par un numéro de ligne |
| **les questions** | `travail/<s>/*-questions.md` | chaque question de Yannick : sa formulation, la réponse retenue en deux ou trois lignes, la source |
| **la page de suivi** | `src/prep-<s>/` | ce qu'il reste à faire, **et les points ouverts** : c'est leur seule place |
| **la campagne** | `src/campagne-<s>/` | principes, arbitrages, journal |
| **les documents de table** | `src/aide-<s>*`, `src/note-<s>`, `src/annote-<s>`, `src/feuille-<s>`, `src/pretires-<s>` | ce que le meneur a sous les yeux en jouant |
| **les règles du jeu** | résumé : la section du jeu dans `modele/MODELE-systemes.md` · livre : `sources/<jeu>/`, retrouvé par l'index | |

Un rôle absent pour ce scénario se dit (« pas de campagne pour ce scénario ») et ne se crée pas,
sauf le dialogue, le carnet et les questions, qui naissent à la première répétition.

## Démarrer

1. **Le scénario** : l'argument de la commande, sinon les dossiers `travail/*/` qui ont un carnet.
   S'il n'y en a qu'un, l'annoncer sans demander ; sinon, demander.
2. **La répétition** : par défaut, on reprend au marqueur de fin du dialogue. Une nouvelle
   répétition s'ouvre seulement si Yannick le dit, par une partie `# Répétition N` dans le dialogue
   et dans le carnet, pas par de nouveaux fichiers.
3. **Charger le noyau**, et seulement lui :
   - l'index, après `python3 scripts/verifier-index.py <s>` : un renvoi cassé se signale et se
     corrige avant de jouer ;
   - dans le carnet : la règle mère, les règles dégagées, le fil ;
   - les points ouverts de la page de suivi ;
   - la fin du dialogue ;
   - le résumé des règles du jeu.
4. Annoncer en deux lignes d'où on repart et ce qui attend une validation.

**Après une reprise sur résumé** (la conversation a été compressée), recharger le noyau avant de
jouer quoi que ce soit.

## Jouer un morceau

- **Avant la scène** : `python3 scripts/verifier-index.py <s> --entree "<lieu>" --entree "<PNJ>"`
  (un `--entree` par lieu, PNJ présent, jour ; le début du titre de l'index suffit). Le script donne
  `fichier:début-fin` pour chaque section : lire exactement ces plages, et rien d'autre. Les lignes
  sont calculées à l'instant, jamais recopiées : elles bougent à chaque écriture. Vérifier un détail
  de la source par `grep` dans `sources/<s>/`. Ne jamais charger un fichier de préparation entier
  « au cas où ».
- **Un morceau à la fois**, en conversation. Rien n'est écrit dans un fichier à ce stade.
- Dire le régime : **table** (Yannick tient les PJ) ou **maquette** (je tiens le MJ, les PJ et les
  PNJ ; je décide pour les PJ et je signale chaque embranchement).
- Chaque prise de parole est nommée : `**MJ** —`, `**<NOM DU PJ OU DU PNJ>** —`.
- Ne prêter aux PJ que ce qu'ils savent. N'inventer rien qui les pénalise sans nécessité. Recadrer
  l'heure à chaque bascule.
- Un jet de dés : relire le résumé des règles ; pour une règle de détail, ouvrir les pages que
  l'index désigne.
- Les encarts de meneur s'écrivent sous le morceau, en conversation.
- Le morceau se termine par ce pied, dans cet ordre :
  - **De la préparation** — ce qui vient des sections lues, avec le fichier et le titre ;
  - **Inventé** — tout le reste ;
  - **Écarts et points à trancher** — contradictions, embranchements, propositions ;
  - **Oral** — les phrases trop écrites, avec une variante.

Puis attendre **« validé »**. Une correction demandée se rejoue en conversation avant d'être écrite.

## Clore l'étape, après « validé »

L'étape n'est finie que quand **chaque ligne de ce relevé a une réponse**, et le relevé s'affiche
en fin de message :

| Document | Ce qu'on y fait |
|---|---|
| **le dialogue** | la scène remplace le marqueur de fin, suivie de `---` et d'un nouveau marqueur qui dit où on s'arrête. Écrire la scène dans le scratchpad, vérifier que l'ancien marqueur apparaît une seule fois, remplacer par un script. Contrôle : aucune ligne `>` ajoutée |
| **le carnet** | les encarts, sous `### <titre de journée> · <titre de scène>` dans la section des encarts ; le fil mis à jour ; une règle dégagée à sa place |
| **la préparation** | chaque décision validée, dans le fichier qui la mène. Montrer la phrase exacte avant de l'écrire, sauf si Yannick l'a déjà validée mot pour mot |
| **l'index** | une section créée ou renommée en préparation y est reportée, puis `python3 scripts/verifier-index.py <s>` doit sortir sans renvoi cassé |
| **les questions** | les questions posées pendant l'étape |
| **la page de suivi** | les points ouverts ajoutés ou retirés, les tâches cochées |
| **la campagne** | un arbitrage touché |
| **les documents de table** | noter « à reporter » ; ils se mettent à jour en une passe à la fin de chaque journée de jeu répétée, puis on compile pour les contrôles |

Chaque ligne se clôt par **« à jour »** (avec le chemin), **« rien à faire »** ou **« à reporter »**.
Pas de commit sans demande.

Deux branches d'une même scène se consignent l'une après l'autre sous `## Branche A — …` et
`## Branche B — …`, chacune avec son marqueur.

## Le bilan d'une journée de jeu

Il se **montre** en conversation avant d'être écrit dans le carnet : fil de la journée, règles
dégagées, fautes de conduite, liste de ce qui descend en préparation, et les « à reporter » des
documents de table, qu'on traite dans la même passe.

## Mode question

1. Chercher d'abord dans les questions : si elle y est, redonner la réponse retenue et dire qu'elle
   a déjà été posée.
2. Sinon, répondre depuis la préparation par l'index, puis le carnet, en citant fichier et titre.
3. Ajouter la question au fichier des questions : sa formulation à lui, la réponse, la source.
4. Répondre en conversation. Pas de fiche à relire : il retient en discutant.

## Erreurs déjà faites

| Ce qui s'est passé | Ce qui l'évite |
|---|---|
| des encarts écrits dans le dialogue pendant quarante scènes | le contrôle « aucune ligne `>` » en clôture |
| une décision validée restée dans le carnet, absente de la préparation | la ligne « préparation » du relevé |
| les points ouverts tenus à deux endroits | la page de suivi est leur seule place |
| un bilan qui attend depuis plusieurs jours | le bilan à la fin de chaque journée de jeu |
| une réponse donnée en conversation, jamais retrouvée | le mode question écrit dans le fichier des questions |
| un PNJ inventé faute d'avoir lu la bonne section | l'index avant chaque scène, et « Inventé » dans le pied |
| un encart qui prête aux PJ un nom qu'ils ne connaissent pas | relire chaque encart avec « qu'est-ce qu'ils savent, eux ? » |
| les règles relues de mémoire | le résumé dans le noyau, le livre par l'index |
