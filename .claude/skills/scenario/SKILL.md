---
name: scenario
description: À utiliser quand Yannick pose une question sur la préparation d'un scénario ou sur la conduite du MJ (« je ne me souviens plus… », « est-ce que je dois… ? », « qu'est-ce qu'on avait décidé pour… ? »), et en premier par toute skill qui touche à un scénario préparé (répétition, préparation, séance, document de table).
---

# Le socle d'un scénario

Ce qui vaut pour tout travail sur un scénario préparé, quelle que soit l'étape. Les skills d'étape
(`repetition`, et celles qui viendront) commencent par lire celle-ci et ne la recopient pas.

## Les documents, par rôle

Les fichiers se trouvent par leur rôle, jamais par leur numéro : la numérotation change d'un
scénario à l'autre. `<s>` est le nom du scénario.

| Rôle | Où le trouver | Ce qu'il contient, et rien d'autre |
|---|---|---|
| **la source** | `sources/<s>/` (ignoré par git) | le scénario du commerce, mot pour mot. Se vérifie par `grep`, ne se reformule pas |
| **la préparation** | `preparation/<s>/` | **ce qu'on mène à la table, et elle fait foi.** Une décision qui n'y est pas n'existe pas le jour de la partie. Jamais le fichier de même nom dans `travail/`. Les scénarios préparés avant ce dossier n'en ont pas : leurs documents dans `src/` font foi |
| **l'index** | `preparation/<s>/*-index.md` | par lieu, par PNJ, par jour, par dossier : les sections de la préparation à lire, désignées par leur **titre**, jamais par un numéro de ligne |
| **les vues** | `preparation/<s>/vues.md` | pour chaque page de l'aide et chaque fiche de révision, les sections de la préparation dont elle se tire. `vues.json` garde leur état à la dernière relecture ; il ne s'écrit que par le script |
| **le dialogue** | `travail/<s>/*-repetitions-dialogue.md` | ce qui se dit à la table pendant une répétition, et rien d'autre |
| **le carnet** | `travail/<s>/*-repetitions.md` (pas le dialogue) | le pourquoi des répétitions : règle mère, règles dégagées, fil, fautes relevées, encarts de conduite |
| **les questions de conduite** | `modele/QUESTIONS-conduite.md` | les questions sur le métier de meneur, valables pour tout scénario : la règle seule, sans exemple tiré d'un scénario |
| **les questions** | `travail/<s>/*-questions.md` | les questions propres au scénario : sa formulation, la réponse retenue en deux ou trois lignes, la source. Une question générale n'y garde que son application, avec un renvoi à la règle |
| **la page de suivi** | `src/prep-<s>/` | ce qu'il reste à faire, **et les points ouverts** : c'est leur seule place |
| **la campagne** | `src/campagne-<s>/` | principes, arbitrages, journal |
| **l'aide** | `src/aide-<s>*` | **le seul document que le meneur a sous les yeux le jour de la séance.** Elle se tire de la préparation, jamais l'inverse ; une campagne n'en a qu'une, mise à jour entre les séances |
| **les accessoires** | `scripts/`, listés dans la page de suivi | les objets de table : dossiers, cartons, planches, prétirés |
| **les anciens documents** | `archives/<s>/` | la note, l'annoté, la feuille et l'aide écrits avant la préparation. **Ne jamais les lire comme source, ni en copier une phrase** : ils ne sont plus à jour. Dès que le scénario a une préparation, ils quittent `src/`, sur demande, et ce qui sert encore passe d'abord en préparation |
| **les règles du jeu** | résumé : la section du jeu dans `modele/MODELE-systemes.md` · livre : `sources/<jeu>/`, retrouvé par l'index | |

Un rôle absent pour ce scénario se dit (« pas de campagne pour ce scénario ») et ne se crée pas,
sauf par l'étape qui le fait naître : le dialogue et le carnet à la première répétition, les
questions à la première question.

## Lire juste ce qu'il faut

On ne charge jamais un fichier de préparation entier « au cas où ». On passe par l'index :

```
python3 scripts/verifier-index.py <s>                                     # contrôle : 0 renvoi cassé
python3 scripts/verifier-index.py <s> --entree "<lieu>" --entree "<PNJ>"  # les lignes à lire
```

Avec `--entree` (le début d'un titre de l'index suffit, un par lieu, PNJ, jour ou dossier), le
script donne `fichier:début-fin` pour chaque section : lire exactement ces plages. Les lignes se
recalculent à chaque fois et ne se recopient nulle part : elles bougent à chaque écriture.

Un détail de la source se vérifie par `grep` dans `sources/<s>/`. Une règle du jeu se relit dans le
résumé ; une règle de détail, dans les pages du livre que l'index désigne.

## Les règles qui valent partout

- **Chaque chose a une seule place**, celle que lui donne le tableau des rôles. C'est ce qui dérive
  quand on écrit vite.
- **La préparation fait foi.** Ce qui est décidé ailleurs y descend, ou n'existe pas.
- **Montrer avant d'écrire.** Une phrase qui entre en préparation se montre telle quelle, sauf si
  Yannick l'a déjà validée mot pour mot.
- **Ne prêter aux PJ que ce qu'ils savent.** Relire chaque encart et chaque description avec
  « qu'est-ce qu'ils savent, eux ? ».
- **N'inventer rien qui les pénalise sans nécessité**, et dire ce qui est inventé.
- **Pas de commit sans demande.**
- **Les chemins** se donnent en absolu ou en lien cliquable.

## Clore une étape

L'étape n'est finie que quand **chaque ligne de ce relevé a une réponse**, et le relevé s'affiche
en fin de message. La skill d'étape peut préciser ce qu'on fait sur une ligne ; elle n'en retire
aucune.

| Document | Ce qu'on y fait |
|---|---|
| **le dialogue** | voir la skill `repetition` ; hors répétition, « rien à faire » |
| **le carnet** | voir la skill `repetition` ; hors répétition, une règle de conduite dégagée y va |
| **la préparation** | chaque décision validée, dans le fichier qui la mène, phrase montrée avant |
| **l'index** | une section créée ou renommée en préparation y est reportée, puis `python3 scripts/verifier-index.py <s>` doit sortir sans renvoi cassé |
| **les vues** | `python3 scripts/verifier-vues.py <s>` nomme les pages de l'aide et les fiches à relire. Chacune se relit contre la section citée, se corrige, puis `--relu <vue>`. **Jamais `--relu` sans avoir relu** ; ce qui reste est « à reporter » |
| **les questions** | les questions posées pendant l'étape, classées ; les questions de conduite si l'une est générale |
| **la page de suivi** | les points ouverts ajoutés ou retirés, les tâches cochées |
| **la campagne** | un arbitrage touché, une séance jouée au journal |
| **l'aide** | « à reporter » : elle se met à jour en une passe, au moment que fixe la skill d'étape, depuis la préparation déjà corrigée, puis on compile pour les contrôles |
| **les accessoires** | un objet touché : le script corrigé, la ligne de la page de suivi |

Chaque ligne se clôt par **« à jour »** (avec le chemin), **« rien à faire »** ou **« à reporter »**.

## Mode question

1. Chercher d'abord dans les questions de conduite, puis dans celles du scénario : si elle y est,
   redonner la réponse retenue et dire qu'elle a déjà été posée.
2. Sinon, répondre depuis la préparation par l'index, puis le carnet, en citant fichier et titre.
3. **La classer** : générale (le métier de meneur, vrai pour tout scénario), propre au scénario, ou
   les deux. Générale : la règle dans les questions de conduite. Propre : dans celles du scénario.
   Les deux : la règle d'un côté, l'application de l'autre avec un renvoi.
4. L'écrire avec sa formulation à lui, la réponse, la source.
5. Répondre en conversation. Pas de fiche à relire : il retient en discutant.

## Erreurs déjà faites

| Ce qui s'est passé | Ce qui l'évite |
|---|---|
| une décision validée restée dans le carnet, absente de la préparation | la ligne « préparation » du relevé |
| une note et une aide tirées avant la préparation, que plus rien ne mettait à jour | une seule aide, tirée de la préparation |
| les points ouverts tenus à deux endroits | la page de suivi est leur seule place |
| des copies de la préparation dans `travail/`, qui divergeaient | la préparation fait foi, jamais le fichier de même nom ailleurs |
| une réponse donnée en conversation, jamais retrouvée | le mode question écrit dans le fichier des questions |
| un PNJ inventé faute d'avoir lu la bonne section | l'index avant chaque scène, et dire ce qui est inventé |
| les règles relues de mémoire | le résumé des règles, le livre par l'index |
