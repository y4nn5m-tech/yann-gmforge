---
name: repetition
description: À utiliser quand Yannick reprend, joue ou consigne une répétition à blanc d'un scénario — « on continue la répétition », « validé, continue », « consigne », « on joue les deux branches ».
---

# Répétition à blanc

**Lire d'abord la skill `scenario`** (`.claude/skills/scenario/SKILL.md`) : les documents par rôle, la lecture par l'index, les règles
qui valent partout, le relevé de clôture et le mode question y sont, et ne se recopient pas ici.

Le procédé d'une répétition : jouer un morceau, le faire valider, puis mettre à jour **tous** les
documents qu'il touche.

## Ce que la répétition précise sur deux rôles

- **le dialogue** : titres de scène, répliques nommées, didascalies courtes `*(un temps)*`.
  **Aucune ligne qui commence par `>`.**
- **le carnet** : en fin de fichier, la section « Les encarts de conduite, scène par scène ».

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

- **Avant la scène** : `verifier-index.py <s> --entree …` pour le lieu, les PNJ présents et le jour,
  puis lire ces plages-là (voir la skill `scenario`).
- **Un morceau à la fois**, en conversation. Rien n'est écrit dans un fichier à ce stade.
- Dire le régime : **table** (Yannick tient les PJ) ou **maquette** (je tiens le MJ, les PJ et les
  PNJ ; je décide pour les PJ et je signale chaque embranchement).
- **On répète aide en main** : le MJ mène depuis l'aide, comme le jour de la séance, et va en
  préparation seulement quand l'aide ne suffit pas. C'est l'aide qu'on teste autant que la conduite.
  Tant qu'une partie du scénario n'a pas encore son aide, on mène depuis la préparation et on le dit.
- Chaque prise de parole est nommée : `**MJ** —`, `**<NOM DU PJ OU DU PNJ>** —`.
- Recadrer l'heure à chaque bascule.
- Un jet de dés : relire le résumé des règles avant.
- Les encarts de meneur s'écrivent sous le morceau, en conversation.
- Le morceau se termine par ce pied, dans cet ordre :
  - **De la préparation** — ce qui vient des sections lues, avec le fichier et le titre ;
  - **Inventé** — tout le reste ;
  - **Écarts et points à trancher** — contradictions, embranchements, propositions ;
  - **Aide** — ce qu'on y a cherché sans le trouver, trouvé trop loin, ou qui n'y sert à rien ;
  - **Oral** — les phrases trop écrites, avec une variante.

Puis attendre **« validé »**. Une correction demandée se rejoue en conversation avant d'être écrite.

## Clore l'étape, après « validé »

Le relevé de la skill `scenario`, avec ces précisions :

| Document | Ce que la répétition y fait |
|---|---|
| **le dialogue** | la scène remplace le marqueur de fin, suivie de `---` et d'un nouveau marqueur qui dit où on s'arrête. Écrire la scène dans le scratchpad, vérifier que l'ancien marqueur apparaît une seule fois, remplacer par un script. Contrôle : aucune ligne `>` ajoutée |
| **le carnet** | les encarts, sous `### <titre de journée> · <titre de scène>` dans la section des encarts ; le fil mis à jour ; une règle dégagée à sa place |
| **l'aide** | les remarques de la rubrique « Aide », « à reporter » ; la passe se fait au bilan de la journée de jeu |

Deux branches d'une même scène se consignent l'une après l'autre sous `## Branche A — …` et
`## Branche B — …`, chacune avec son marqueur.

## Le bilan d'une journée de jeu

Il se **montre** en conversation avant d'être écrit dans le carnet : fil de la journée, règles
dégagées, fautes de conduite, liste de ce qui descend en préparation, et les « à reporter » de
l'aide. Dans la même passe : la préparation d'abord, puis l'aide tirée d'elle (skill `aide`, « Mettre à jour »),
puis la compilation.

## Erreurs déjà faites

En plus de celles de la skill `scenario` :

| Ce qui s'est passé | Ce qui l'évite |
|---|---|
| des encarts écrits dans le dialogue pendant quarante scènes | le contrôle « aucune ligne `>` » en clôture |
| un bilan qui attend depuis plusieurs jours | le bilan à la fin de chaque journée de jeu |
| un encart qui prête aux PJ un nom qu'ils ne connaissent pas | relire chaque encart avec « qu'est-ce qu'ils savent, eux ? » |
