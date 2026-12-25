# Reprise — l'aide des sabotages

Note provisoire, écrite le 25 décembre 2026. À lire au début d'une session, à supprimer quand les pages
des sabotages sont écrites. Ce qui est déjà noté ailleurs est seulement désigné ici.

## Où on en est

Tout est commité et poussé au 25 décembre. Le menu de l'aide a quatre entrées :

- **Séance 1 — jusqu'au premier soir** (`src/aide-magnitogorsk/`), linéaire ;
- **La filature** (`src/aide-magnitogorsk-filature/`), seulement si le Bagou chez Igor donne 1 ou 2 ;
- **Le premier soir** (`src/aide-magnitogorsk-premier-soir/`), des chambres à la sirène ;
- **Les sabotages** (`src/aide-magnitogorsk-sabotages/`), en cours.

**Yannick relit les pages déjà écrites des sabotages.** Attendre ses remarques ou son accord avant le
hangar.

## Les pages des sabotages

Faites : l'accueil, l'arrivée, la cabane de Faddei, le bureau d'Anna et Larissa, Anna dehors, la voie,
quitter le secteur. Il reste, dans cet ordre :

1. **Le hangar aux wagonnets** — Udovenko, les traces ;
2. **L'écurie** — Plotnikova, la porte de derrière au verrou forcé ;
3. **Le quai et le dépôt** — Moskalev, Bondarenko, Shcherbakov, Bakhytov, les casiers ;
4. **Plus loin** — les baraquements, le palais, le carré des tombes ;
5. **La nuit de veille** — linéaire, du guet aux aveux ;
6. **« Où en sont-ils ? »** — les indices, qui les donne, ce qu'on peut en conclure.

Orloff ira sur la future page de la gare. À chaque page écrite, la relier depuis `00-accueil.md`, où le
hangar, l'écurie et le quai sont encore du texte sans lien.

**Où prendre la matière** : `preparation/magnitogorsk/85-secteur-transport.md` et `80-sabotages.md` ;
les descriptions dans `20-descriptions.md` ; la répétition 1 dans `36-repetitions-dialogue.md`, sous
« Le secteur transport — l'après-midi du jour 1 », « Jour 2 — le 4 mai » et « La nuit du 5 au 6 — la
veille ». En cas de contradiction, la répétition 1 sert de référence ; la préparation se corrige dans la
même passe.

## Comment ces pages s'écrivent

**À l'essai depuis le 25 décembre, sur Faddei seulement.** Pendant une discussion, Yannick doit répondre
tout de suite et n'a pas le temps de lire. L'aide ne garde que des mots-clés, un sujet par ligne, avec les
tests, les dates et les papiers à donner. Les répliques complètes vont dans `scripts/revision_donnees.py`
(champ `entretien`, onglet « À voix haute »). Attendre son avis avant de passer aux autres discussions, y
compris celles des trois autres aides. Si l'essai est retenu, la ligne « Les réponses en rouge » plus bas
ne vaut plus.

Les règles de lecture (bleu, rouge, pas de titre d'encart, ordre de l'oral, seulement le perceptible) et la
méthode (écrire directement, mettre l'aperçu à jour, corriger ensemble) sont dans la mémoire du projet.
En plus :

- **Un petit bac à sable** : des scènes, des personnages, des choses à savoir. Rien d'autre.
- **Une page web par dossier.** Chaque unité commence par une entrée selon d'où ils viennent, et finit par
  une sortie selon le cas et l'heure. Rien ne suppose qu'ils arrivent l'après-midi.
- **Matin ou après-midi** : marquer la différence quand elle change qui est là ou ce qu'on voit.
- **Les réponses en rouge**, rangées sous la question : « **S'ils demandent…** ».
- **Les tests entre crochets**, sur la ligne de la condition : `**S'ils examinent les pièces \[Torche\]**`.
  Tout le monde lance le dé, Krasnoff et Petrenko compris.
- **Un indice qui demande une initiative se signale** : Anna se retient de parler, en regardant Larissa
  puis la porte, pour qu'ils pensent à la faire sortir.
- **Rien d'imposé que les joueurs refuseraient** : c'est pour ça que la filature a remplacé l'agent d'Igor.
- Tutoiement, « camarade » et le nom quand plusieurs personnages sont là. Pas de chiffres trop précis,
  pas de mots rares.

## Les sons

Le fonctionnement est dans `README.md` (le bouton de son), les réglages dans `ambiance/magnitogorsk.json`,
le mode d'emploi du soir de la partie dans `preparation/magnitogorsk/30-scenes-introduction.md`.

- **Une ambiance seulement sur les scènes marquantes**, au mot qui la déclenche : le train, l'arrivée en
  gare, les chevaux et les wagonnets, le poêle et les voix, la sirène. Pas une par lieu.
- L'arrivée au secteur transport a déjà la sienne (`10-arrivee.md`). Elle tourne en boucle : un bouton
  la coupe en entrant chez Faddei, au bureau et en quittant le secteur. En mettre un aussi au hangar et à
  l'écurie.
- **La sirène reste seule** : la foule affolée a été écartée le 25 décembre, le temps manque.
- La musique n'est jamais publiée. Les bruits le sont, avec leur licence et leur auteur dans `credits`.
- Restent à faire par Yannick : vérifier sur le Pixel que c'est bien la dernière version, une répétition
  entière en mode avion (la musique dure quatre heures), et le volume sur l'enceinte.
- Les sons d'origine sont seulement sur le Mac (`sources/`, hors de git). La recette du mixage de la gare
  est, d'après l'autre session, dans un dossier temporaire qui peut disparaître.

## Les commandes

```
python3 scripts/verifier-index.py magnitogorsk
/opt/homebrew/bin/python3.14 build.py aide-magnitogorsk-sabotages
python3 scripts/apercu-magnitogorsk.py
```

Si un titre du menu change, recompiler les quatre aides : chacune liste les autres. L'aperçu privé est à
https://claude.ai/artifact/CRwcmtitkJEUmWtKL1LJS2 ; relire sa version avant de le mettre à jour.

Le contrôle de débordement ne mesure pas ces aides : leurs unités sortent en `<section>`, il cherche des
`<div>`. Un build sans échec ne dit donc rien de leur longueur.
