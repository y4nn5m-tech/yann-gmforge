#!/usr/bin/env python3
"""
revision_donnees.py — la matière des pages de révision.

Lu par scripts/revision.py, qui n'en connaît que la forme.

**Rien ne s'invente ici.** Chaque fait vient de preparation/magnitogorsk/,
et chaque question porte sa source dans le champ `ou` : c'est elle qui
s'affiche sous la correction, pour pouvoir aller vérifier.

Forme d'une fiche :

    {"id": "clé-courte", "nom": "…", "role": "…", "lieu": "…",
     "histoire": ["…", "…"],      # facultatif : ce que le PNJ a vécu, raconté par lui,
                                  # un paragraphe par ligne ; `cache` suit juste dessous
     "elle": True,                # facultatif, avec `histoire` : « racontée par elle »
     "voit": ["…", "…"],          # facultatif, pour un lieu : ce qu'on voit en arrivant ;
                                  # `cache` suit juste dessous
     "recit": ["…", "…"],         # facultatif, pour une piste : ce qui s'est vraiment passé,
                                  # dans l'ordre ; la version d'Igor suit juste dessous
     "sait": ["…", "…"],          # ou une chaîne
     "cache": [...],              # facultatif
     "dit": [{"qui": "…", "quoi": "…"}],
     "replique": "…",             # citée mot pour mot
     "entretien": [{"q": "…", "r": ["…"], "mots": "…"}],   # facultatif : la question
                                  # d'un joueur, ce que le PNJ répond, les mots de l'aide
     "piege": "…",                # « à ne pas faire »
     "questions": [{"q": "…", "choix": [...], "bonne": 0,
                    "pourquoi": "…", "ou": "fichier.md"}]}

Les mauvaises réponses d'un QCM doivent être **plausibles** : une erreur
que le MJ pourrait réellement commettre à la table. Un leurre absurde
n'apprend rien.

**`bonne` vaut toujours 0 : la bonne réponse s'écrit en premier.** C'est une
convention d'écriture, pas ce que le joueur verra — scripts/revision.py tire
l'ordre des choix au sort à chaque affichage.
"""

TITRE = "Réviser Magnitogorsk"
CHAPEAU = ("Ce qu'il faut avoir en tête avant de mener, parce que ça ne se cherche pas "
           "en pleine scène. Six modules, à parcourir ou à réviser par questions.")

# ══════════════════════════════════════════════════════════════════
#  1. Les gens
# ══════════════════════════════════════════════════════════════════

GENS = [
    {"id": "igor", "nom": "Igor Pavlenko", "role": "chef de la section de police",
     "lieu": "son bureau, porte ouverte — il parle fort pour qu'on l'entende. "
             "Il habite Berezki.",
     "histoire": [
        "La police, ici, c'est moi. Je suis petit, mais on m'entend dans tout le bâtiment. Le "
        "chantier est immense, les hommes sont rudes, l'alcool circule. Il y a des accidents. "
        "Moi, je tiens. Et on a dépassé l'objectif de fonte.",
        "On m'entoure d'incapables. Des ouvriers qui ne savent pas lire. Des intellectuels "
        "qui tombent malades au premier froid. Des étrangers payés en devises. Et au palais, "
        "des gens qui gardent une déposition dix-neuf jours avant de me l'envoyer.",
        "Le jour où elle arrive, un urbaniste disparaît. Un homme qui travaillait pour un "
        "Allemand. J'ai choisi le plus grave : j'ai mis tous mes hommes dehors, ils sondent "
        "les lacs. Les sabotages ? Je n'ai encore mis personne dessus. Le reste, c'est de la "
        "routine.",
        "Et voilà que Moscou m'envoie quatre personnes. La Guépéou. Pourquoi ? Le Directeur a "
        "dû se plaindre de moi. Personne ne me l'a dit, mais je le sens. Quand ils entrent, "
        "je retourne un dossier et je ferme un tiroir d'un coup de genou.",
        "Alors je sors tous les dossiers avant qu'on me les demande. Je souris. Je me défends "
        "avant qu'on m'accuse. Et si l'un d'eux parle d'un rapport, ou de téléphoner à "
        "Moscou, je signe tout ce qu'il veut.",
        "Avec eux, je suis courtois. Je souris, je dis « camarades ». Mais je continue à "
        "signer et à griffonner pendant qu'ils parlent. Et je m'énerve sur les autres, je "
        "leur crie dessus : « Toi, le café ! Et des chaises ! » Puis je me retourne vers les "
        "quatre, et je souris encore. Je n'en pense pas un mot. Et sur le pas de la porte, "
        "l'air de rien : « On vous a parlé de moi, à Moscou ? »",
        "J'ai une belle maison à Berezki, avec l'électricité. Mon père était cheminot. Il l'a "
        "eue la dernière année de sa vie. Moi, j'ai travaillé pour l'avoir. Je n'ai pas envie "
        "de la perdre."],
     "sait": ["Que le Directeur a écrit à Moscou. <b>Personne ne le lui a dit.</b>",
              "Il ne sait pas que sa fiabilité est l'objet d'un rapport. <b>Il le craint.</b>"],
     "cache": ["Qu'il protège le trafic contre des livraisons chez lui, à Berezki.",
               "Qu'il a <b>détruit</b> — pas classé — la page de conclusion de Belousoff, "
               "classé le dossier six jours après, et muté l'agent.",
               "Un train de vie que son salaire n'explique pas : cognac français, conserves "
               "étrangères, une nappe introuvable en ville."],
     "dit": [{"qui": "ses agents", "quoi": "« J'ai des agents compétents » — "
                                           "<b>et il ne peut en citer aucun</b>"},
             {"qui": "Yelena Nikitina", "quoi": "<b>rien. Il ne la mentionne jamais</b>, "
                                                "et c'est ce qui la désigne"},
             {"qui": "l'empoisonnement", "quoi": "« la faible constitution des intellectuels "
                                                 "urbains. Un mal pour un bien. »"}],
     "replique": "« Le camarade Directeur a ses humeurs. Ça ne regarde pas le travail "
                 "de la police. »",
     "piege": "Ne pas le rendre lucide. <b>Un homme qui sait se tait, un homme qui craint parle "
              "trop.</b> Et au dîner de Berezki, ne pas le rendre inquiétant : il est content "
              "de recevoir.",
     "questions": [
        {"q": "Comment le groupe apprend-il qu'il doit aussi juger Igor ?",
         "choix": ["Igor se trahit lui-même au briefing",
                   "Le Directeur le leur dit en les recevant",
                   "Voronin est obligé de partager son aparté",
                   "Un employé de l'administration les prévient"],
         "bonne": 0,
         "pourquoi": "Il se défend d'une accusation que personne n'a portée. La plus lourde : "
                     "<b>« le camarade Directeur a ses humeurs »</b> — il le nomme alors que "
                     "personne ne lui en a parlé.",
         "ou": "40-igor-se-trahit.md"},
        {"q": "Si personne ne tilte au briefing, quel filet est le plus sûr ?",
         "choix": ["Yelena Nikitina, dès qu'ils l'approchent",
                   "Igor qui revient à la charge le lendemain",
                   "Guseff qui laisse échapper une remarque",
                   "Kassym, qui a entendu une rumeur"],
         "bonne": 0,
         "pourquoi": "C'est le seul qui <b>ne dépend pas de l'intuition des joueurs</b> : "
                     "il suffit qu'ils enquêtent. Elle veut sa place et attend l'occasion.",
         "ou": "40-igor-se-trahit.md"},
        {"q": "Qu'est-ce qui, dans sa manière de parler de ses collègues, désigne Yelena ?",
         "choix": ["Il ne la mentionne jamais", "Il en dit du mal",
                   "Il la couvre d'éloges", "Il la rend responsable des disparitions"],
         "bonne": 0,
         "pourquoi": "Il vante « des agents compétents » sans pouvoir en nommer un, "
                     "et <b>il ne la cite pas une fois</b>.",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "yelena", "nom": "Yelena Nikitina", "role": "superviseure au bureau de police",
     "lieu": "la salle commune du poste, une table comme les agents — <b>elle n'a pas de bureau "
             "à elle</b>. La salle est déserte : les subalternes draguent les lacs.",
     "elle": True,
     "histoire": [
        "J'ai une trentaine d'années. Je suis superviseure, et je travaille dans la salle "
        "commune, à une table au fond, comme les agents. On m'a remise à ma place. Mon "
        "uniforme est impeccable. Les leurs, non.",
        "J'avais un bon agent, Oleg Belousoff. Il travaillait sur les disparitions de "
        "matériel. Il voulait aller plus loin. J'ai validé.",
        "Igor a classé le dossier. Il a muté Belousoff aux mines, sans me consulter. Et il "
        "m'a passé un savon, parce que je valide des initiatives inutiles.",
        "Je n'ai rien dit. J'ai calculé ce que ça coûtait. Je le referais.",
        "Quand on m'interroge, je donne les faits et les dates, sans en chercher une seule. "
        "Le 21 mars, mon accord. Le 28, le classement. Le 1er avril, la mutation. Tout est "
        "écrit quelque part, vérifiez. Puis je me tais, et j'attends.",
        "On dit beaucoup de choses sur moi, dans ce bureau. Une seule compte : je veux sa "
        "place, et je la mérite. J'attends l'occasion."],
     "sait": ["Que la mutation de Belousoff était <b>un ordre direct d'Igor</b>, "
              "et qu'elle n'a pas été consultée.",
              "Elle avait validé l'initiative d'Oleg. Igor a classé, muté, "
              "et lui a passé un savon."],
     "cache": ["Que la mutation de Belousoff était un ordre d'Igor. Elle répond : « Un "
               "rééquilibrage annuel des effectifs. » <b>Si on loue le travail d'Oleg, un "
               "silence. Si on lui montre qu'on en veut à Igor et pas à elle, elle le dit.</b>",
               "<b>Elle ne mettra jamais rien par écrit.</b>"],
     "dit": [{"qui": "la mutation d'Oleg, en façade",
              "quoi": "« Un rééquilibrage annuel des effectifs » — <b>et la date concorde "
                      "vraiment</b>"}],
     "replique": "« Vous êtes venus pour les déraillements, ou pour lui ? »",
     "piege": "<b>Ne pas la jouer en victime</b> : elle a choisi de se taire, et elle le "
              "referait. Elle n'est pas coupable, et c'est ce qui la rend difficile à jouer.",
     "questions": [
        {"q": "Comment Yelena reconnaît-elle que la mutation d'Oleg était un ordre d'Igor ?",
         "choix": ["Si on lui montre qu'on en veut à Igor, et pas à elle",
                   "Si on l'interroge normalement sur la mutation",
                   "Si on lui demande une déposition écrite",
                   "Si on la menace d'un rapport"],
         "bonne": 0,
         "pourquoi": "Interrogée normalement, elle donne la version officielle. Si on loue le "
                     "travail d'Oleg, <b>un silence</b>. Et elle ne mettra jamais rien par écrit.",
         "ou": "91-dossier-igor.md"}]},

    {"id": "nesteroff", "nom": "Isidor Nesteroff", "role": "médecin-chef du dispensaire",
     "histoire": [
        "Je suis le médecin-chef, depuis dix-huit ans dans le métier. J'ai la quarantaine, je "
        "suis mal rasé, ma blouse est tachée aux manches. Il y a plus de malades que de lits, "
        "et je n'ai pas dormi depuis trois jours. Si vous voulez me parler, suivez-moi : je "
        "ne m'arrête pas. Et si vous voulez aller vite, tenez-moi la cuvette.",
        "En ce moment, des cadres arrivent avec des douleurs au ventre. Ils ne mangent plus. "
        "Puis c'est le coma, et ils meurent. Sept malades, quatre morts. Je pense à la "
        "nourriture. Mais si c'était le réfectoire, j'en aurais trois cents. Et l'eau, je l'ai "
        "fait analyser : elle est propre. Il y a aussi des ouvriers, venus pour le ventre. Je "
        "leur ai donné quelque chose, et je les ai renvoyés au travail. Je n'ai jamais "
        "vérifié.",
        "Le quatrième, Gratchev, est encore là. Donnez-moi une raison écrite, et je l'ouvre, "
        "la nuit, quand le couloir est vide. Je relis mon registre aussi. Au matin, je suis "
        "assis, pour une fois. Tout le tube digestif est noir, et il n'y a rien dedans. Et "
        "j'ai cinq ouvriers de plus : ça fait douze, pas sept. Je ne comprends pas.",
        "Le noyé, c'est une noyade. J'ai noté une marque au mollet, comme une grosse corde. "
        ""
        "Personne ne m'a posé de question.",
        "Et la gymnaste ! Quelqu'un lui tenait les poignets pendant qu'on l'étranglait. Je "
        "l'ai écrit. J'ai prévenu la section. Personne n'est venu chercher mon rapport.",
        "Pavlenko, lui, arrive avec sa conclusion, et il attend que je la confirme. Je n'ai "
        "pas peur de me tromper. J'ai horreur qu'on se serve de ma signature. Si vous faites "
        "pareil, vous aurez le minimum. Si vous m'écoutez, vous aurez tout."],
     "lieu": "le dispensaire. <b>Il ne s'arrête jamais</b> — il répond en marchant, en se lavant "
             "les mains. L'après-midi il fait ses écritures : c'est là qu'on obtient les "
             "rapports.",
     "sait": ["Le rapport du noyé, avec <b>la marque au mollet</b> que personne ne commente.",
              "<b>La copie de l'autopsie de Zina Krylova</b> — celle qui manque aux archives.",
              "L'autopsie du pêcheur, s'ils insistent. Et il reconnaît que les résidus sont les "
              "mêmes partout — <b>en disant sans détour qu'il est incapable de les "
              "identifier</b>.",
              "<b>La nuit du 3, à la mine</b> : onze ressortis, quatre morts. Aucune brûlure. Les "
              "deux assis n'ont rien de cassé, ils ont été soufflés. Pour ses autres dossiers : "
              "demain, au dispensaire."],
     "cache": ["Il ne cache rien, mais il ne propose pas : <b>l'autopsie du pêcheur, il faut "
               "insister</b>.",
               "<b>Le noyé n'a pas de coup à la tête.</b> Son rapport n'en parle pas. Il ne le dit "
               "que si on le lui demande : « À la tête ? Non. Il n'y avait rien. »",
               "Il croit à la contamination alimentaire — "
               "<b>raisonnement juste sur des données incomplètes</b>."],
     "dit": [{"qui": "Igor", "quoi": "« Un rustre sans éducation et gonflé d'orgueil. Il arrive "
                                     "avec sa conclusion et il attend que mon rapport la "
                                     "confirme. »"},
             {"qui": "le corps du pêcheur", "quoi": "« On dirait que quelqu'un a joué avec ce "
                                                    "corps comme avec une marionnette. »"}],
     "replique": "« Pendant que vous y êtes — l'affaire de la gymnaste. J'ai rendu un rapport il "
                 "y a un mois. Personne n'est venu le chercher. Il est toujours là. »",
     "piege": "<b>C'est le seul PNJ qui sanctionne la mauvaise manière.</b> Si les PJ se "
              "comportent comme Igor — exigences, menaces, conclusion déjà faite — il se ferme "
              "et ne donne plus que le minimum réglementaire.",
     "questions": [
        {"q": "Qu'est-ce qui arrive si les joueurs le traitent comme Igor le traite ?",
         "choix": ["Il se ferme et ne donne que le minimum réglementaire",
                   "Il les dénonce à la police", "Il ment sur les rapports",
                   "Il refuse de les recevoir"],
         "bonne": 0,
         "pourquoi": "<b>C'est le seul PNJ du scénario qui sanctionne directement la mauvaise "
                     "manière.</b>",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Quand lâche-t-il la remarque sur le rapport de la gymnaste ?",
         "choix": ["Au deuxième passage, sans qu'on demande rien",
                   "Dès la première visite",
                   "Seulement si on l'interroge sur le Komsomol",
                   "Jamais, il faut le trouver aux archives"],
         "bonne": 0,
         "pourquoi": "<b>Ce n'est pas une demande, c'est une humeur.</b> "
                     "Dite une fois, jamais répétée.",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "kassym", "nom": "Kassym Volkoff", "role": "16 ans, komsomolets, leur guide",
     "lieu": "il vient les chercher à la gare le jour 1, et <b>rentre dormir à la yourte "
             "familiale</b>. Absent au matin du jour 2, <b>sauf s'ils sont montés à la mine dans "
             "la nuit</b>.",
     "histoire": [
        "J'ai seize ans. On est venus de la steppe, avec la yourte et les bêtes. C'était il y "
        "a trois ans, ici il n'y avait que de l'herbe. Les bêtes, il n'y en a plus. Mais cet "
        "hiver, la première fonte est sortie, et tout le monde criait.",
        "Toute ma famille descend à la mine : mon père, ma mère, mon oncle, ma sœur, mes deux "
        "frères. Moi aussi, d'habitude. Le soir, on rentre tous à la yourte, on boit le thé "
        "salé.",
        "Et puis le Komsomol m'a choisi, moi, pour guider des camarades de Moscou. Sept jours "
        "sans descendre. J'ai lavé ma belle chemise, celle qui est usée aux coudes. J'ai "
        "écrit les noms sur leur plan. J'étais à la gare avant le jour, avec ma pancarte, de "
        "la boue jusqu'aux genoux. Le train avait des heures de retard. Je n'ai pas bougé.",
        "Je veux bien faire. Si c'est bien, peut-être que je ne redescendrai plus. Alors je "
        "porte les valises, et je répète leurs noms tout bas pour les retenir. Je connais "
        "tous les raccourcis. Je cherche mes mots en russe, et je m'excuse. Quand je ne sais "
        "pas, je dis : je vais demander.",
        "Eux, ils ont vu Moscou, les tramways, le cinéma. J'ai mille questions. J'en pose "
        "une. S'ils ne répondent pas, je me tais et je marche devant."],
     "sait": ["Où dormir, où manger, l'eau, les horaires, le troc, qui commande. "
              "Les raccourcis — <b>sa seule vraie compétence de guide</b>.",
              "<b>La nuit du 3, à la mine</b>, il est au premier rang de la foule. Il ne parle des "
              "siens que si on lui demande. Son père <b>Baris</b>, son oncle <b>Andreï</b>, sa mère "
              "<b>Saule</b>, sa sœur <b>Aksinia</b>, ses frères <b>Dmitri</b> et <b>Timour</b>, "
              "quatorze ans.",
              "<b>Trois lieux où il n'est jamais allé</b> — le palais, Berezki, le bureau "
              "d'études."],
     "cache": ["Qu'il a peur d'Igor Pavlenko.",
               "<b>Le tengrisme</b> : des familles kazakhes et bachkires se réunissent la nuit "
               "autour d'une vieille femme, Akmaral. Il sait, et il change de sujet. Il n'en "
               "parlera que si on l'a traité en personne, avec du temps."],
     "dit": [{"qui": "Grigori Novikoff", "quoi": "« C'est un tyran » — si la confiance est là, "
                                                 "<b>et sans faire le lien avec le meurtre</b>"},
             {"qui": "Berezki", "quoi": "« On n'y va pas. »"},
             {"qui": "la carte de repas", "quoi": "« Vous, vous n'attendez pas. » — "
                                                  "sans y mettre de jugement"}],
     "piege": "<b>Il ne déballe rien de lui-même.</b> S'il explique tout d'affilée, c'est le MJ "
              "qui fait un cours pendant que personne ne joue. Il pose <b>une</b> question, et "
              "ne la repose pas.",
     "questions": [
        {"q": "Dans quels lieux Kassym n'est-il jamais allé ?",
         "choix": ["Le palais administratif, Berezki, le bureau d'études",
                   "La gare, les mines, le Komsomol",
                   "Les mines, le réfectoire, la gare",
                   "Le réfectoire, la zone des tentes, le Komsomol"],
         "bonne": 0,
         "pourquoi": "Il n'a pas le droit d'entrer au palais, il n'a rien à faire à Berezki, et "
                     "le bureau d'études <b>n'est pas son monde</b>.",
         "ou": "60-kassym.md"},
        {"q": "Sans Kassym à la filature du hangar zéro, que se passe-t-il ?",
         "choix": ["La table repart avec un culte inquiétant sur les bras",
                   "Ils ne trouvent pas le hangar",
                   "Les cultistes les repèrent",
                   "La scène ne peut pas avoir lieu"],
         "bonne": 0,
         "pourquoi": "Lui seul peut les identifier comme des familles kazakhes. "
                     "<b>Et c'est exactement ce que le scénario veut.</b>",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "larissa", "nom": "Larissa Kazakova", "role": "suivi administratif des convois",
     "lieu": "au bureau, face à Anna, derrière la cloison de Faddei. Elle passe au hangar "
             "vérifier un chargement et elle revient. <b>Elle va partout, et personne "
             "ne s'en étonne : c'est son travail.</b>",
     "elle": True,
     "histoire": [
        "J'ai vingt-six ans, un chignon noir, bien serré. Quand quelqu'un entre, je me lève et je "
        "lisse ma jupe des deux mains.",
        "On est venus au printemps 1931 : Piotr, les deux petits et moi. Volontaires. Personne "
        "ne nous a forcés.",
        "En septembre, Piotr est tombé du haut fourneau. En février, ma fille est morte, de "
        "maladie. Elle avait cinq ans. En mars, mon fils. Trois ans. Il n'y avait pas assez à "
        "manger. J'ai demandé un autre logement, deux fois. Rejeté.",
        "Alors j'arrête leur minerai. La nuit, je monte au hangar, sans lanterne. Je lime, je "
        "scie, je remets en place. Quatre fois. Je fais attention à ne blesser personne.",
        "Le matin, je me lave les mains, et je vais à mon bureau. J'aide. Je sors les "
        "papiers qu'on me demande. Je vais partout, et personne ne s'en étonne : c'est mon "
        "travail.",
        "Les convois, ça ne suffit pas. Je veux le palais administratif. J'ai demandé des "
        "explosifs, à la gare. Je ne regrette rien."],
     "sait": ["Tout. Trois morts dans sa famille : mari, fille de 5 ans, fils de 3 ans.",
              "<b>Prise sur le fait, elle avoue tout de suite, sans regret.</b> Elle ne donne "
              "pas le nom du vendeur.",
              "<b>Accusée sans preuve, elle n'avoue pas</b>, et elle ne vient plus la nuit. La "
              "lime et la scie sont au premier endroit qu'ils fouillent : son casier, au dépôt, ou sa "
              "chambre, au baraquement 5. Si on les trouve, elle avoue."],
     "cache": ["Que c'est elle. Sa version ne bouge jamais : « J'étais à mon poste. J'arrive à six heures moins "
               "dix. » Et si on lui demande si elle est passée ailleurs : « Si. Je suis passée "
               "aux "
               "écuries. Je cherchais le camarade Moskalev. » <b>Elle ne se contredit "
               "jamais</b> — "
               "sa version absorbe même le témoignage de Plotnikova.",
               "Un soir d'avril, après la fermeture du secteur, elle est allée à la gare "
               "<b>demander des explosifs à Orloff</b>. <b>Rien ne le relie au 27.</b>"],
     "piege": "<b>Six tells, un par jour maximum. Ne jamais appuyer.</b> Si un joueur relève, "
              "ne pas confirmer ; si personne ne relève, ne pas insister — il reste la veille "
              "nocturne. <b>On ne prend jamais Larissa en défaut : on prend le document en "
              "défaut.</b>",
     "entretien": [
        {"q": "Où étiez-vous le 27 avril au matin ?",
         "r": ["« À mon poste. J'arrive à six heures moins dix, j'allume la lampe, et je"
               " fais les écarts de la veille. »",
               "« Il manquait onze tonnes entre le bon de la mine et le bon d'arrivée. »",
               "<i>Elle le dit sans ouvrir le registre.</i>"],
         "mots": "à son poste · six heures moins dix, la lampe, les écarts · onze tonnes"},
        {"q": "Vous n'êtes passée nulle part ailleurs ?",
         "r": ["<i>Test de Bagou avec désavantage. Elle regarde par la fenêtre, vers les"
               " écuries.</i>",
               "« Si. Je suis passée aux écuries. Je cherchais le camarade Moskalev, "
               "pour les onze tonnes. »",
               "« Il n'y était pas. J'ai demandé à la camarade Plotnikova si le convoi "
               "était parti. Elle n'en savait rien, et je suis revenue. »"],
         "mots": "si, aux écuries · cherchait Moskalev · demandé à Plotnikova si le convoi"
               " était parti"},
        {"q": "On vous a vue avec les mains noires.",
         "r": ["« La rampe de mon baraquement. Il faut la repeindre. »"],
         "mots": "la rampe de son baraquement, à repeindre"},
        {"q": "Montrez-nous le registre des convois.",
         "r": ["<i>Une ligne par convoi chargé : le numéro, les heures, le poids, "
               "l'équipe.</i>",
               "<i>Les quatre accidents sont au crayon. Toujours le premier convoi "
               "chargé de la journée.</i>"],
         "mots": "une ligne par convoi chargé · accidents au crayon · toujours le premier "
               "convoi chargé"},
        {"q": "Que savez-vous de l'équipe ?",
         "r": ["<i>Elle pose neuf chemises sur la table, par date d'arrivée, et retourne"
               " à ses colonnes.</i>",
               "<i>Bakhytov : trois avertissements. Bondarenko : deux jours de mise à "
               "pied. Shcherbakov : « fiable, lent ».</i>",
               "<i>Elle-même : trois absences, en septembre, en février et en mars. "
               "Autorisées, sans motif.</i>"],
         "mots": "neuf chemises · Bakhytov trois avertissements · Bondarenko mise à pied ·"
               " Larissa trois absences sans motif"},
        {"q": "C'est vous, camarade. Avouez.",
         "r": ["<i>Sans preuve. Elle écoute jusqu'au bout et lisse sa jupe.</i>",
               "« Je vous ai dit où j'étais, camarades. Je peux vous le redire. »"],
         "mots": "calme · la même version · ne vient plus la nuit"},
        {"q": "Posez cette scie. C'est fini.",
         "r": ["<i>Prise au hangar, ou devant ses outils. Elle ne se débat pas.</i>",
               "« Il me fallait encore une nuit. »",
               "<i>Si Faddei demande pourquoi ses wagonnets :</i> « Parce que je sais où ils vont. »"],
         "mots": "« encore une nuit » · avoue tout, sans regret · « je sais où ils vont »"},
        {"q": "Merci, camarade. Nous allons continuer.",
         "r": ["<i>Elle leur ouvre la porte.</i>",
               "« Si vous avez besoin d'autre chose, je suis là. »"],
         "mots": "ouvre la porte · « je suis là »"}],
     "questions": [
        {"q": "Pourquoi ne peut-on pas coincer Larissa par l'interrogatoire ?",
         "choix": ["Sa version ne se contredit jamais et absorbe les témoignages",
                   "Elle refuse de parler",
                   "Elle a un alibi vérifiable",
                   "Elle est protégée par Faddei"],
         "bonne": 0,
         "pourquoi": "Elle est administrative : aller partout <b>est</b> son travail. "
                     "On prend le document en défaut, pas elle.",
         "ou": "85-secteur-transport.md"}]},

    {"id": "faddei", "nom": "Faddei Nikitine", "role": "ingénieur, responsable du transport",
     "lieu": "sa cabane de planches contre le dépôt, première porte, ouverte. Penché sur ses "
             "papiers. <b>Une caisse fermée à clé sous la table</b> : les quatre pièces.",
     "histoire": [
        "J'ai la quarantaine, une moustache, et toujours un crayon de charpentier derrière "
        "l'oreille. Je suis ingénieur, ici depuis 1929. Ma femme est restée à Sverdlovsk. Le transport, "
        "c'est moi. On est neuf, avec des chevaux et des wagonnets. Le minerai doit arriver à la "
        "fonderie, tous les jours. Je n'ai jamais assez de temps.",
        "Et puis, en avril, quatre accidents. Au premier, j'ai pensé à la voie. Au deuxième, je "
        "l'ai fait vérifier : elle était bonne. Au troisième, j'y suis allé seul, avant qu'on "
        "dégage. J'ai gardé les pièces, dans une caisse, fermée à clé. Et j'ai commencé un carnet. Le soir, je note tout, pour moi.",
        "J'ai écrit au palais, deux fois. J'ai attendu. Personne n'est venu. Et le matin, il "
        "fallait bien faire partir le convoi suivant.",
        "Le métal est limé, le cuir est coupé. Je le vois bien. Mais je ne veux accuser "
        "personne. Si c'est volontaire, c'est quelqu'un d'ici, et ici, je connais tout le monde.",
        "Le jour du rail, la feuille disait que tout le monde était là. Moi, je n'ai pas vu tout "
        "le monde. Je l'ai noté, et je n'ai pas su quoi en faire.",
        "Alors si on vient enfin m'aider, je ferme la porte, je sors la caisse et je réponds à "
        "tout."],
     "sait": ["Les quatre incidents, leurs dates, leurs causes.",
              "Que la feuille du 27 avril dit tout le monde présent, et que lui n'a pas vu tout "
              "le monde — <b>sans en tirer la moindre conclusion</b>.",
              "Qu'il faudrait vérifier qui a les clés du local de rangement. "
              "<b>La question n'a jamais été posée.</b>"],
     "cache": ["Qu'Anna Vasyukova arrive en retard le mercredi. Il ne lui a jamais demandé "
               "pourquoi, et il ne veut pas lui faire d'ennuis. <b>C'est la seule chose qu'il "
               "retient, et il la dit si on insiste.</b>"],
     "dit": [{"qui": "la feuille du 27", "quoi": "« La feuille dit que tout le monde était là. "
                                                 "Moi, je n'ai pas vu tout le monde. » — <b>il ne "
                                                 "nomme personne</b>"},
             {"qui": "Timur Bakhytov", "quoi": "lui reproche de privilégier les quotas"},
             {"qui": "Stepan Udovenko", "quoi": "confiance — il le juge professionnel"}],
     "piege": "<b>Il ne soupçonne personne.</b> Débordé, coopératif, inquiet — il <i>veut</i> "
              "qu'on l'aide, répond longuement et s'excuse de ne pas savoir.",
     "discussion": [
        "Larissa entend tout, depuis le bureau d'à côté. S'ils parlent ici du 27, elle aura "
        "préparé sa réponse.",
        "S'ils n'ont pas comparé les pages 1 et 2 du carnet, ne pas dire que les convois lourds "
        "sont visés."],
     "entretien": [
        {"q": "Nous venons au sujet des accidents.",
         "r": ["<i>Il pose son crayon et vous regarde, l'un après l'autre.</i>",
               "« Vous venez de Moscou pour ça. »",
               "<i>Il fait sortir l'ouvrier, ferme la porte et tire un banc.</i>",
               "« Asseyez-vous. Il n'y a pas quatre places, vous ferez avec. »"],
         "mots": "surpris, ferme la porte, un banc"},
        {"q": "Racontez-nous ce qui s'est passé.",
         "r": ["« Quatre accidents en un mois. Au premier, j'ai pensé à la voie. »",
               "« Au deuxième, j'ai fait vérifier la voie. Elle était bonne. »",
               "« Alors j'ai écrit au palais, parce que c'est là qu'on dépose. Et j'ai attendu. »",
               "<i>Il ouvre une caisse à clé : quatre pièces, chacune dans un chiffon.</i>",
               "« Moi, je ne sais pas ce que ça veut dire. Je constate. »"],
         "mots": "quatre en un mois · voie vérifiée, bonne · écrit au palais, attendu · sort la "
                 "caisse"},
        {"q": "On peut examiner les pièces ?",
         "r": ["<i>Test de Torche. Quel que soit le dé, on trouve : c'est volontaire.</i>",
               "<i>Un moyeu limé. Une lanière coupée, puis graissée pour le cacher. Un axe scié "
               "au tiers. Un rail abîmé au trou de boulon.</i>"],
         "mots": "moyeu limé · lanière coupée, graissée · axe scié au tiers · rail, trou de "
                 "boulon"},
        {"q": "Quand est-ce arrivé ?",
         "r": ["« Le 2, le 8, le 19 et le 27 avril. Dans la matinée. Toujours le premier convoi "
               "chargé. »",
               "« Je note tout, le soir. Pas pour la police. Pour moi. »",
               "<i>Donner la page 1 du carnet.</i>"],
         "mots": "2, 8, 19, 27 avril · matin, premier convoi chargé · carnet, page 1"},
        {"q": "Dans vos lettres, vous écrivez « au départ du hangar ».",
         "r": ["« Le convoi part du hangar, alors j'ai écrit le hangar. Mais ça a cassé à la "
               "descente, chargé. »"],
         "mots": "parti du hangar · cassé à la descente, chargé"},
        {"q": "Présentez-nous votre équipe.",
         "r": ["« Neuf, avec moi. Le contremaître, c'est Moskalev. Toujours le nez dans son registre. »",
               "« Les wagonnets, Udovenko. Cherchez dessous, il y est. »",
               "« Les convois, c'est Bakhytov qui les conduit. Il se plaint, mais il roule. »",
               "« Les chevaux, Plotnikova. Elle vous répondra le dos tourné. »",
               "« Les voies, Shcherbakov. Il est dehors, et il ne parle pas beaucoup. »",
               "« Le chargement, Bondarenko. Il a toujours quelque chose sur le dos. »",
               "« Les écritures, Vasyukova, à côté. De l'encre plein les doigts. »",
               "« Et Kazakova, dans le même bureau. Elle suit les convois. »",
               "<i>Donner la page 2 du carnet.</i>"],
         "mots": "neuf avec lui · le métier, puis le nom · carnet, page 2"},
        {"q": "Faites-les venir ici.",
         "r": ["« Je peux les faire venir. Mais ça arrête le travail, et c'est moi qui devrai "
               "l'expliquer. »"],
         "mots": "d'accord, mais ça arrête le travail · devant lui, Anna se tait"},
        {"q": "Qui a pu faire ça ?",
         "r": ["« Je ne soupçonne personne. Mais si c'est volontaire, c'est quelqu'un d'ici. »"],
         "mots": "ne soupçonne personne · quelqu'un d'ici"},
        {"q": "Qui était là le 27 ?",
         "r": ["« La feuille de présence dit que tout le monde était là. Moi, je n'ai pas vu tout "
               "le monde. »",
               "« Les feuilles sont à côté, chez Vasyukova. »",
               "<i>Donner la page 3 du carnet.</i>"],
         "mots": "feuille : tous là · lui : pas vu tout le monde · feuilles à côté · carnet, "
                 "page 3"},
        {"q": "Qui n'avez-vous pas vu ? Répondez.",
         "r": ["<i>Test de Bagou. Il hésite.</i>",
               "« Vasyukova. Le mercredi, elle arrive en retard. Je ne lui ai jamais demandé "
               "pourquoi. »",
               "<i>Sur 1 ou 2, il se lève :</i> « Je viens avec vous. Elle va prendre peur. »"],
         "mots": "Vasyukova, en retard le mercredi · 3 ou plus : seuls · 1 ou 2 : il vient avec "
                 "eux"},
        {"q": "Quel sera le prochain convoi visé ?",
         "r": ["« Les convois lourds, la fonderie les attend. Le prochain, c'est le 6 au matin. "
               "Puis le 9. »"],
         "mots": "le 6 au matin, puis le 9"},
        {"q": "Pourquoi Kazakova s'est-elle absentée trois fois ?",
         "r": ["« Son mari en septembre. Sa fille en février. Son fils en mars. »"],
         "mots": "mari en septembre, fille en février, fils en mars"},
        {"q": "On veut fouiller les casiers.",
         "r": ["« Allez-y. Ils sont au dépôt, il n'y a pas de serrure. »"],
         "mots": "oui, au dépôt, pas de serrure"},
        {"q": "Merci, camarade. Nous allons continuer.",
         "r": ["<i>Il remet chaque pièce dans son chiffon et referme la caisse à clé.</i>",
               "« Si vous voulez que je fasse quelque chose, dites-le-moi. Ne me laissez pas "
               "deviner. »"],
         "mots": "referme la caisse · « Ne me laissez pas deviner. »"}],
     "questions": [
        {"q": "Sa déposition du 10 avril porte combien d'incidents ?",
         "choix": ["Deux", "Quatre", "Trois", "Un seul"],
         "bonne": 0,
         "pourquoi": "Le moyeu (2 avril) et la lanière (8 avril). Les deux autres suivent — "
                     "<b>et personne n'est venu</b>.",
         "ou": "86-carnet-faddei.md"},
        {"q": "Combien de jours entre son dépôt au palais et l'arrivée à la police ?",
         "choix": ["Dix-neuf", "Cinq", "Trente", "Deux"],
         "bonne": 0,
         "pourquoi": "Déposé le <b>10 avril</b>, parvenu le <b>29</b>. Puis Igor l'ouvre "
                     "et le laisse : seul ce second retard lui est imputable.",
         "ou": "70-rapports-imprimes.md"}]},

    {"id": "grigori", "nom": "Grigori Novikoff", "role": "22 ans, komsomolets modèle — "
                                                         "le meurtrier",
     "lieu": "le Komsomol. <b>Il vient au-devant des PJ à chaque visite</b> : il s'occupe des "
             "visiteurs, c'est son rôle, et il l'a pris.",
     "sait": ["Tout. Il a étranglé Zina avec un complice, puis <b>caché la cordelette chez "
              "Maxim Kazakoff</b> en espérant une fouille."],
     "cache": ["<b>Trois excès, gratuits</b> : un éloge trop long de Zina qui finit en « nous "
               "étions amis » — mensonge que n'importe qui dément ; il désigne Maxim sans qu'on "
               "le lui demande ; il demande où en est l'enquête, trop tôt et trop précisément."],
     "dit": [{"qui": "sa dernière rencontre avec Zina",
              "quoi": "« Elle venait me poser des questions sur l'organisation de son voyage à "
                      "Stalingrad. » — <b>c'est faux, et il est le dernier à l'avoir vue</b>"}],
     "piege": "<b>Rien n'oblige à relever ses excès, et rien ne doit les souligner.</b> "
              "Accusé sans Macha ni Tolia : il nie, les responsables le défendent, "
              "<b>et il devient prudent</b>.",
     "questions": [
        {"q": "Grigori accusé sans Macha Fenenka ni Tolia Zaïtsev — que se passe-t-il ?",
         "choix": ["Il nie, on le défend, et il devient prudent",
                   "Il avoue sous la pression de la Guépéou",
                   "Il s'enfuit du complexe",
                   "Les responsables le livrent"],
         "bonne": 0,
         "pourquoi": "C'est le pire résultat possible : <b>il devient prudent</b>, "
                     "et la porte se referme.",
         "ou": "89-komsomol.md"}]},

    {"id": "tolia", "nom": "Tolia Zaïtsev", "role": "19 ans, le complice",
     "lieu": "parmi la troupe de Grigori",
     "sait": ["Il était là. <b>Il a tenu les poignets.</b> Il n'a pas dormi depuis un mois.",
              "<b>C'est le seul témoignage direct du dossier.</b>"],
     "piege": "<b>Il casse si on le sépare de Grigori</b> — exactement comme Nikiforov aux "
              "entrepôts. Et comme lui, il ne demande pas pardon : <b>il demande ce qu'il "
              "risque</b>.",
     "questions": [
        {"q": "Quel PNJ des entrepôts fonctionne exactement comme Tolia Zaïtsev ?",
         "choix": ["Anton Nikiforov", "Kirill Zykov", "Viktor Cheskov", "Margarita Gordeeva"],
         "bonne": 0,
         "pourquoi": "Les deux cassent une fois séparés de leur chef, et <b>tous deux demandent "
                     "ce qu'ils risquent</b> au lieu d'avouer. C'est le même ressort, posé deux "
                     "fois.",
         "ou": "89-komsomol.md"}]},

    {"id": "macha", "nom": "Macha Fenenka", "role": "komsomolka, la victime que Zina a sauvée",
     "lieu": "<b>invisible — elle évite le Komsomol depuis l'agression.</b> "
             "On ne la trouve pas en demandant.",
     "sait": ["L'agression, et que <b>Zina est entrée dans la salle et l'a sauvée</b>."],
     "cache": ["Tout, par terreur."],
     "piege": "<b>Ne pas détailler l'agression.</b> Ce qui compte, c'est le profil de Grigori et "
              "le fait que Zina en a été témoin. Le reste se laisse hors champ.",
     "questions": [
        {"q": "À quelles conditions trouve-t-on Macha Fenenka ?",
         "choix": ["Avoir compris ce qu'est Grigori, être discret, offrir des garanties",
                   "Demander aux responsables du Komsomol",
                   "Interroger toute la troupe de Grigori",
                   "La convoquer au bureau de police"],
         "bonne": 0,
         "pourquoi": "<b>On ne la trouve pas en demandant.</b> Elle évite le Komsomol, "
                     "et elle exige des garanties crédibles.",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "zykov", "nom": "Kirill Zykov", "role": "chef d'équipe, zone de déchargement ouest",
     "histoire": [
        "Je suis chef d'équipe à l'ouest, depuis dix-huit mois. Je suis massif, et je reste "
        "debout sur le quai, les mains dans le dos. Je ne m'assois jamais. Je surveille. La "
        "nuit, j'ai une lanterne, et je ne la pose pas.",
        "Les écarts ? Les inventaires sont faits par des gamins qui ne savent pas compter. "
        "Mes hommes s'en vont ? Les hommes partent. Ils partent toujours.",
        "Nikiforov, lui, reste. C'est mon meilleur. Rapide, il compte juste, il ne casse "
        "rien. Les premiers wagons, c'est ceux qui comptent. J'y mets celui en qui j'ai "
        "confiance.",
        "Un petit agent m'a déjà posé ces questions, en mars. Qui vous envoie, camarades ? Le "
        "camarade Pavlenko a déjà regardé tout ça, et il a classé."],
     "lieu": "debout sur le quai, <b>jamais assis</b> — c'est son seul tic visible. "
             "Sur la défensive avant même qu'on parle.",
     "sait": ["Tout le dispositif. <b>Il a eu cinq semaines pour préparer.</b>"],
     "cache": ["<b>C'est lui qui organise le vol.</b> Nikiforov est toujours sur les premiers "
               "wagons parce que c'est lui qui met les caisses de côté.",
               "<b>Il prévient Orloff le soir même</b> si on le presse."],
     "dit": [{"qui": "Nikiforov", "quoi": "« C'est mon meilleur. Rapide, il compte juste. "
                                          "J'y mets celui en qui j'ai confiance. »"},
             {"qui": "les écarts", "quoi": "« Les inventaires sont faits par des gamins "
                                           "qui ne savent pas compter. »"},
             {"qui": "Igor, s'il est pressé", "quoi": "« Le camarade Pavlenko a déjà regardé "
                                                      "tout ça » — <b>il croit que c'est un "
                                                      "bouclier</b>"}],
     "piege": "<b>Zykov ne craque jamais.</b> Il a plus à perdre et il est plus intelligent. "
              "Ne jamais l'interroger avec Nikiforov : <b>Zykov parle et Nikiforov acquiesce.</b>",
     "questions": [
        {"q": "Pourquoi ne jamais interroger Zykov et Nikiforov ensemble ?",
         "choix": ["Zykov parle et Nikiforov acquiesce",
                   "Ils se contredisent et se mettent sur leurs gardes",
                   "Nikiforov accuse Zykov et la scène tourne court",
                   "Zykov prévient Orloff aussitôt"],
         "bonne": 0,
         "pourquoi": "Séparés, ils donnent deux versions qui s'annulent. "
                     "Ensemble, il n'y en a plus qu'une.",
         "ou": "87-disparitions.md"}]},

    {"id": "nikiforov", "nom": "Anton Nikiforov", "role": "déchargement, premiers wagons",
     "histoire": [
        "Je décharge. Les premiers wagons, toujours. Dix-huit mois. Je suis grand, et je me "
        "tiens voûté, à force. Je porte les caisses seul, sur l'épaule. Quand on me parle, je "
        "ne lève pas les yeux.",
        "Personne n'en veut. C'est le froid, c'est la nuit, c'est tout le poids. Ceux qui ont "
        "le bras long passent au second train. Moi, j'ai pas le bras long.",
        "On me dit de mettre des caisses de côté. Je les mets de côté, contre le mur. Après, "
        "je ne sais pas où elles vont. Il y a celui du café, à la gare. Je ne connais pas son "
        "nom.",
        "Je ne suis pas malin. J'ai peur de Zykov, j'ai peur de la police, et maintenant j'ai "
        "peur de vous. Si je dis quelque chose, il se passe quoi pour moi ? Vous lui direz "
        "pas que c'est moi."],
     "cache": ["<b>Qu'il met des caisses de côté.</b> Il craque si on lui oppose ce que dit Zykov : "
               "une faveur pour l'un, une corvée pour l'autre.",
               "Devant Zykov, il se tait."],
     "lieu": "l'allée du fond, à ranger des caisses — <b>il ne lève pas les yeux</b>",
     "sait": ["Il sort des caisses et les pose à un endroit convenu. "
              "<b>C'est tout ce qu'il sait, et c'est sincère.</b>",
              "<b>Il ne connaît pas Orloff par son nom</b> — « celui du café, à la gare ». "
              "S'il lâche ça, c'est énorme, et il ne s'en rend pas compte."],
     "dit": [{"qui": "son poste", "quoi": "« Les premiers wagons ? Personne n'en veut. "
                                          "Ceux qui ont le bras long passent au second train. "
                                          "Moi j'ai pas le bras long. »"},
             {"qui": "Zykov", "quoi": "<b>rien.</b> Il ne parle pas devant lui, "
                                      "et il ne dira rien contre lui"}],
     "replique": "« Si je dis quelque chose, il se passe quoi pour moi ? » — <b>c'est l'aveu.</b>",
     "piege": "<b>C'est le maillon qui se casse</b>, et il faut qu'on le sente dès la première "
              "rencontre <b>sans que ce soit comique</b>. Il a peur de tout le monde : de Zykov, "
              "de la police, des PJ.",
     "questions": [
        {"q": "Zykov et Nikiforov décrivent le même poste. Qu'est-ce qui les trahit ?",
         "choix": ["L'un décrit une récompense, l'autre une punition",
                   "Les dates ne concordent pas",
                   "L'un parle de quatre caisses, l'autre de six",
                   "Nikiforov nie y avoir travaillé"],
         "bonne": 0,
         "pourquoi": "On ne met pas son meilleur homme à la corvée que personne ne veut, trois "
                     "fois par semaine, pendant dix-huit mois. <b>Ils mentent sur le sens.</b>",
         "ou": "87-disparitions.md"}]},

    {"id": "gordeeva", "nom": "Margarita Gordeeva", "role": "responsable de l'entrepôt n°7", "elle": True,
     "histoire": [
        "Je tiens l'entrepôt n°7. J'ai la cinquantaine, et mon carnet toujours sous le bras. "
        "Le matin, je compte les bobines avec un gamin qui se trompe, et je le fais "
        "recompter. L'après-midi, je m'assois, et là, on peut parler.",
        "Il me manque du câble, des ampoules. J'ai écrit deux fois. On m'a répondu que mes "
        "hommes comptaient mal. Maintenant je note tout dans mon carnet, et je ne transmets "
        "plus. En avril, ça a continué.",
        "Le plus fatigant, c'est les hommes. Trois fois en six mois, pour deux postes ! Ici, "
        "personne ne reste. Chaque semaine, je réclame du monde. Le tableau, je l'ai. "
        "Personne ne me l'a demandé.",
        "Zykov ? Il tient son équipe. Je n'ai rien à lui reprocher."],
     "cache": ["<b>Elle ne propose pas le tableau : il faut le demander.</b> Un seul nom n'y "
               "bouge jamais, Nikiforov, et elle ne l'a pas remarqué.",
               "Ce qu'elle pense de Zykov. Le ton dit le contraire des mots."],
     "lieu": "son bureau à cloison. Le matin elle compte des bobines, agacée ; "
             "<b>l'après-midi elle est assise et elle parle</b> — seul moment où elle sort son "
             "carnet sans qu'on insiste.",
     "sait": ["La rotation anormale des effectifs.",
              "<b>Le tableau des affectations</b>, qu'elle a parce qu'elle réclame du monde "
              "chaque semaine.",
              "<b>Un carnet d'écarts qui court jusqu'à fin avril</b> — dont deux lignes "
              "postérieures au classement du dossier."],
     "dit": [{"qui": "la rotation", "quoi": "« Trois fois en six mois, pour deux postes. "
                                            "Ici, personne ne reste. » — <b>la clé du dossier, "
                                            "donnée en s'excusant</b>"},
             {"qui": "Zykov", "quoi": "« Il tient son équipe. Je n'ai rien à lui reprocher. » — "
                                      "<b>sur un ton qui dit le contraire</b>"}],
     "replique": "« J'ai écrit deux fois. On m'a répondu que mes hommes comptaient mal. "
                 "Maintenant je note, et je ne transmets plus. »",
     "piege": "<b>Elle ne propose jamais rien.</b> Elle répond à ce qu'on lui demande, "
              "complètement et sans détour. <b>Tout le dossier est chez elle, et elle ne le sait "
              "pas.</b>",
     "questions": [
        {"q": "Elle donne la clé du dossier des disparitions. Laquelle ?",
         "choix": ["« Trois fois en six mois, pour deux postes. Ici, personne ne reste. »",
                   "Le nom de Nikiforov",
                   "Les horaires des convois",
                   "L'adresse du réduit de la gare"],
         "bonne": 0,
         "pourquoi": "La rotation <b>est l'indice, pas l'obstacle</b> : si tout le monde tourne, "
                     "ceux qui ne bougent pas sautent aux yeux. Elle la donne en s'excusant.",
         "ou": "87-disparitions.md"}]},

    {"id": "oleg", "nom": "Oleg Belousoff", "role": "agent muté à la surveillance des mines",
     "histoire": [
        "J'ai vingt-cinq ans, et on me trouvait bon enquêteur. Moi aussi. En mars, j'ai "
        "repris cinq plaintes que tout le monde avait laissées. Du matériel disparaissait, "
        "toujours aux entrepôts de l'ouest, toujours sur les premiers wagons.",
        "J'ai interrogé cinq personnes. Zykov s'est braqué. Nikiforov regardait ailleurs. Ce "
        "n'était pas des erreurs de comptage : quelqu'un organisait ça. Je n'avais pas de "
        "preuve.",
        "Alors j'ai écrit ma conclusion. J'ai demandé deux choses : entendre Sacha Orloff, à "
        "la gare, et voir le tableau des affectations. On me l'a promis.",
        "Six jours après, Pavlenko a classé le dossier. Puis j'ai été muté. Maintenant, je "
        "suis aux mines, dans une guérite. Dix heures par jour, je compte les hommes qui "
        "passent, et je trace des traits sur ma planchette. Je brosse ma capote tous les "
        "matins. La poussière rouge revient toujours. Mes collègues savent pourquoi je suis "
        "là. Personne ne me parle.",
        "Quand vous arrivez, je regarde derrière vous, pour voir qui vous suit. Je crois que "
        "c'est Pavlenko qui vous envoie. Alors je vous récite la version officielle, et "
        "j'ajoute : « Vous direz au camarade Pavlenko que je suis à mon poste. »",
        "Ma page a disparu, mais je la connais par cœur. Si l'un de vous prend un risque "
        "devant moi, je vous la récite. Et je retourne à ma guérite."],
     "lieu": "le mont Magnitnaïa, à 5 km, dans une guérite. <b>Il n'est pas au fond : il "
             "surveille.</b> Une punition de poste, pas de métier.",
     "sait": ["Qu'il flairait un trafic organisé, sans preuve.",
              "Que sa prochaine piste était <b>Sacha Orloff</b>.",
              "<b>Ce qu'il y avait sur la page retirée</b>, qu'il récite mot pour mot."],
     "cache": ["<b>Il croit d'abord à un test d'Igor</b> et répond par la version officielle, "
               "mot pour mot — ce qui est en soi une information.",
               "Même en confiance, <b>il n'écrira rien</b> et il ne quittera pas les mines."],
     "dit": [{"qui": "ses collègues", "quoi": "« Ils savent pourquoi je suis ici. "
                                              "Personne ne me parle. »"},
             {"qui": "ce qu'il n'a pas pu vérifier",
              "quoi": "« Je voulais la liste des affectations. On me l'a promise, et puis j'ai "
                      "été muté. » — <b>il désigne l'entrée par les papiers sans le savoir</b>"}],
     "piege": "Ce qui le fait basculer n'est <b>pas un jet de Bagou — c'est une prise de "
              "risque</b> : un PJ doit dire quelque chose qui le mettrait en danger si Oleg le "
              "rapportait. Et <b>ne pas en faire un allié</b> : il donne, et il retourne à sa "
              "guérite.",
     "questions": [
        {"q": "Qu'est-ce qui fait parler Oleg Belousoff ?",
         "choix": ["Qu'un PJ prenne un vrai risque devant lui",
                   "Un jet de Bagou réussi",
                   "La promesse d'une réaffectation",
                   "Lui montrer le dossier amputé"],
         "bonne": 0,
         "pourquoi": "Il croit d'abord à un test d'Igor. Il faut dire quelque chose qui <b>le "
                     "mettrait en danger s'il le rapportait</b>.",
         "ou": "87-disparitions.md"}]},

    {"id": "orloff", "nom": "Sacha Orloff", "role": "tenancier du café de la gare — "
                                                    "et indicateur d'Igor",
     "lieu": "son café bâché entre deux wagons, à la gare",
     "histoire": [
        "Mon café, c'est une bâche entre deux wagons. Un poêle, un samovar, trois caisses. "
        "Moi, je suis petit et sec, et j'ai toujours le sourire. De là, je vois tout le quai. "
        "Qui descend, qui est encadré, qui a une valise de cuir.",
        "Je trouve tout. Du thé, du tabac, des bottes. Le reste aussi. La nuit, Cheskov "
        "arrive avec sa charrette. On met les caisses dans un vieux wagon, derrière la gare. "
        "Je le loue au chef de gare, en liquide, sans reçu.",
        "Ce que j'entends, je le répète à Igor. Il me laisse tranquille. Je suis utile : "
        "c'est pour ça qu'on me garde.",
        "Un soir d'avril, une femme du transport est venue. Elle voulait des explosifs. J'ai "
        "dit que je verrais. On a rendez-vous.",
        "Et le 26 au matin, un homme à deux manteaux. J'ai voulu lui en acheter un, il n'a pas "
        "voulu. Il était tout seul, il regardait derrière lui. Je n'ai rien dit : on ne m'a rien "
        "demandé.",
        "La première fois, je viens à vous. Quand vous revenez, je sais qui vous êtes : je "
        "finis de servir mon client, et j'attends que vous traversiez. Je sers du thé, "
        "camarades. J'entends des choses, mais je n'écris pas. Je donne un peu, jamais tout. "
        "Et s'il faut lâcher quelqu'un, je lâche Cheskov."],
     "sait": ["Tout le réseau. Et que <b>Larissa lui a commandé des explosifs</b>, "
              "rendez-vous pris.",
              "<b>Il est prévenu avant leur arrivée</b> — par Zykov ou par Igor. "
              "Son calme est l'information."],
     "cache": ["<b>Que tout ce qu'on lui dit va chez Igor.</b>",
               "Le vieux wagon derrière la gare, et les caisses qui y portent encore les "
               "étiquettes des entrepôts.",
               "La femme aux explosifs. <b>Il faut payer, menacer, ou invoquer Moscou.</b>",
               "Il livre <b>par paliers</b>. Jamais un mot contre Zykov ni Nikiforov : "
               "il les protège par intérêt. Il lâche Cheskov au palier 2 — <b>le maillon du "
               "milieu</b>. Igor seulement au palier 3, et sans le nommer."],
     "dit": [{"qui": "Igor, au palier 3", "quoi": "« certaines personnes bien placées préfèrent "
                                                  "que la marchandise circule librement »"},
             {"qui": "les PJ", "quoi": "« Vous êtes les premiers depuis longtemps à poser les "
                                       "bonnes questions. » — flatterie <b>et</b> avertissement"}],
     "piege": "<b>Tout ce qu'on lui dit remonte à Igor.</b> À la deuxième visite il a changé de "
              "posture, pas de décor : il ne vient plus à vous, il attend que vous traversiez "
              "les vingt mètres. <b>Ne pas cacher qu'il est prévenu.</b>",
     "questions": [
        {"q": "Dans les disparitions, qui Orloff vise-t-il au palier 3, sans le nommer ?",
         "choix": ["Igor", "Zykov", "Nikiforov", "Cheskov"],
         "bonne": 0,
         "pourquoi": "Il protège les siens par intérêt et sacrifie Cheskov au palier 2. "
                     "<b>Orloff s'en sort toujours.</b>",
         "ou": "87-disparitions.md"}]},

    {"id": "cheskov", "nom": "Viktor Cheskov", "role": "transporteur à la charrette",
     "lieu": "<b>jamais à la gare en journée</b> — il vient la nuit. Au quai ouest vers 2 h "
             "la nuit du 6 au 7.",
     "sait": ["<b>Le réduit derrière la gare</b> — dans le réseau, il est le seul avec Orloff à "
              "le connaître.",
              "Il livre aussi chez Igor, à Berezki."],
     "cache": ["Tout — mais <b>pris de court, il nie mal</b>."],
     "dit": [{"qui": "Orloff", "quoi": "il le protège <b>par intérêt, pas par loyauté</b> : "
                                       "montrez-lui qu'Orloff le donnera le premier, "
                                       "et il devient bavard"}],
     "piege": "<b>Il n'est dans aucun document</b> — ni le dossier d'Oleg, ni les plaintes. "
              "C'est pour ça qu'il est atteignable : il ne s'est jamais fait interroger "
              "et <b>il n'a pas de version prête</b>.",
     "questions": [
        {"q": "Pourquoi Cheskov est-il le maillon le plus facile à casser ?",
         "choix": ["Il n'est dans aucun document, il n'a pas de version prête",
                   "Il déteste Orloff",
                   "Il a déjà été arrêté",
                   "Il veut quitter la ville"],
         "bonne": 0,
         "pourquoi": "Zykov et Nikiforov ont déjà été interrogés, Orloff est prévenu. "
                     "Lui n'a jamais eu à préparer quoi que ce soit.",
         "ou": "87-disparitions.md"}]},

    {"id": "vinogradoff", "nom": "Leonid Vinogradoff", "role": "gradé — l'enquêteur du Komsomol",
     "histoire": [
        "Je suis enquêteur, et je fais bien mon travail. Je suis bien peigné, mon bureau est "
        "rangé, et je suis poli avec tout le monde. Demandez à voir mes dossiers : ils sont "
        "tous classés.",
        "La gymnaste étranglée, c'est moi. La neige avait tout effacé. J'ai commencé par les "
        "étrangers du bureau d'études. Rien. Puis j'ai pensé à une rivale, Avdotya Kuzmina. "
        "Quatre jours en cellule, et pas d'aveu. Un Français a confirmé qu'elle était chez "
        "lui.",
        "Alors j'ai cherché ailleurs. Kazakoff, l'homme d'entretien, un simple d'esprit. Elle "
        "le défendait. Il s'est fait des idées. Chez lui, il y avait sa photo, une mèche de "
        "cheveux et la cordelette, avec du sang. Il n'a pas nié longtemps.",
        "Il est jugé. C'est fini. Tout est dans mon rapport. L'autopsie ? Je ne sais pas où "
        "elle est. Quelle importance ? On a le coupable.",
        "Le noyé, c'est moi aussi. Un éboulement. Deux jours."],
     "lieu": "le bureau de police",
     "sait": ["Rien de plus que son rapport. <b>Il ignore ce qu'est devenu le rapport "
              "d'autopsie, et il s'en fiche.</b>"],
     "cache": ["Rien, parce qu'il ne voit pas le problème. <b>Il n'a jamais lu l'autopsie : il "
               "fallait être deux</b>, et Maxim est seul.",
               "Maxim <b>a signé un aveu qu'il ne pouvait pas comprendre</b>.",
               "Avdotya, <b>c'était commode</b> : il n'avait rien contre elle."],
     "dit": [{"qui": "l'affaire", "quoi": "« Le coupable a été identifié. L'affaire est close. » "
                                          "— sans l'ombre d'un doute"},
             {"qui": "Maxim Kazakoff", "quoi": "« Il n'a pas nié longtemps. » — "
                                               "il a signé un aveu qu'il ne pouvait pas "
                                               "comprendre"}],
     "piege": "<b>Il n'est pas corrompu : il est satisfait.</b> Ne pas le jouer en brute — "
              "il est poli, compétent dans sa logique, et parfaitement tranquille. "
              "C'est ce que fait la police ici quand elle croit bien travailler, "
              "<b>et c'est pire que la corruption d'Igor</b>.",
     "questions": [
        {"q": "Pourquoi le rapport d'autopsie de Zina manque-t-il au dossier ?",
         "choix": ["Vinogradoff ne l'a jamais lu ni cherché",
                   "Igor l'a détruit",
                   "Le médecin ne l'a jamais rendu",
                   "Grigori l'a fait disparaître"],
         "bonne": 0,
         "pourquoi": "<b>L'incompétence a fait le travail de la dissimulation.</b> "
                     "Et c'est ce qui distingue ce dossier de celui des disparitions, "
                     "où Igor a détruit la page lui-même.",
         "ou": "89-komsomol.md"}]},
]

# ── Les seconds rôles ─────────────────────────────────────────────
#
#  Fiche courte : où on le trouve, ce qu'il donne, sa phrase s'il en a
#  une, le piège s'il y en a un. Ils n'ont pas besoin du même appareil
#  qu'Igor ou Nesteroff — mais **l'équipe du transport est sept
#  personnes**, et c'est là qu'on se mélange.


def _c(id, nom, role, lieu, donne, phrase=None, piege=None, q=None, voix=None,
       histoire=None, cache=None, elle=False, eux=False):
    f = {"id": id, "nom": nom, "role": role, "lieuLabel": "Où on le trouve", "lieu": lieu,
         "sait": donne}
    if phrase:
        f["replique"] = phrase
    if piege:
        f["piege"] = piege
    if q:
        f["questions"] = q
    if voix:
        f["entretien"] = voix
    if histoire:
        f["histoire"] = histoire
    if cache:
        f["cache"] = cache
    if elle:
        f["elle"] = True
    if eux:
        f["eux"] = True
    return f


GENS += [
    # ── le train — les deux voyageurs qui parlent ──
    _c("pavel-ilitch", "Pavel Ilitch", "22 ans, volontaire, futur manœuvre au combinat",
       "le train, du 26 avril au 2 mai. Il passe de compartiment en compartiment, une valise en "
       "carton à la main, et il parle fort.",
       ["Les chiffres de l'affiche, par cœur. <b>Rien de la vie réelle là-bas.</b>",
        "<b>Il existe pour sa question</b> : « Et vous, camarades ? Qu'est-ce que vous allez y "
        "faire ? » Puis il relance chacun, et celui qui se tait.",
        "Il répète tout. C'est par lui que Zinaïda apprend le métier de Guseff."],
       phrase="« Et vous, camarades ? Qu'est-ce que vous allez y faire ? »",
       piege="<b>Il n'est pas soupçonneux, il est bavard.</b> Quoi qu'on lui réponde, il enchaîne "
             "sur le combinat. À Perm, devant les wagons, il ne commente rien.",
       histoire=[
        "J'ai vingt-deux ans, une casquette, une valise en carton, et je n'étais jamais sorti "
        "de mon oblast. J'ai vu une affiche. J'ai signé. C'est la première fois que je signe "
        "quelque chose, alors je montre mon contrat à tout le monde. Personne ne m'a forcé !",
        "Magnitogorsk, c'est le plus grand complexe d'Europe. Le minerai le plus pur du "
        "monde. Je connais tous les chiffres. Je serai manœuvre. Il faut bien commencer.",
        "Dans ce train, je parle à tout le monde. Je veux savoir qui vient, et pour quoi "
        "faire. Et ce qu'on me raconte, je le raconte à la voisine. Pourquoi pas ? On y va "
        "tous ensemble."],
       cache=["Rien. Il n'a pas de secret, et il ne voit pas que les autres en ont. <b>S'il ne "
              "sait pas, il répond par un chiffre de l'affiche.</b>"]),

    _c("zinaida-markovna", "Zinaïda Markovna", "comptable aux approvisionnements du combinat",
       "le train, à partir du deuxième jour. Assise en face d'eux, son sac fermé à ses pieds. "
       "Elle dort assise.",
       ["La boue du dégel, jusqu'au genou. Le vent. Les baraquements à quarante. L'eau à faire "
        "bouillir, toujours. Chacun son verre et sa cuillère.",
        "On y meurt beaucoup, de choses ordinaires.",
        "<b>À Guseff, le sixième jour :</b> en mars, ses papiers disent trois wagons de ciment. "
        "Elle n'a pas vu un sac."],
       phrase="« Vous avez de quoi vous couvrir ? Non, vraiment. Montrez-moi ce que vous avez "
              "pris. »",
       piege="<b>Elle n'est ni cynique ni plaintive : elle est exacte.</b> Elle décrit la ville "
             "comme on décrit un climat. Ne pas la confondre avec <b>Zinaida Plotnikova</b>, "
             "des écuries. Les trois cercles ne passent pas par elle : ils se voient à "
             "l'arrivée.",
       elle=True,
       histoire=[
        "Je tiens les comptes, aux approvisionnements. J'ai la cinquantaine. Je garde mon "
        "manteau, mon sac reste fermé à mes pieds, et je dors assise. Je rentre de trois "
        "semaines chez ma sœur. C'est mon quatrième hiver, là-bas.",
        "Au dégel, la boue monte au genou. Il y a le vent. On dort à quarante par "
        "baraquement. L'eau, on la fait bouillir, toujours. Chacun a son verre et sa "
        "cuillère. On y meurt beaucoup, de choses ordinaires.",
        "Je ne me plains pas. Je compte. Quand le petit récite ses chiffres, je le laisse "
        "finir, et je corrige celui qui est faux.",
        "Ceux qui arrivent n'ont jamais ce qu'il faut. Alors je leur demande d'ouvrir leur "
        "valise, et je leur dis ce qui manque."],
       cache=["Ce qu'elle pense des wagons à bestiaux, à Perm. <b>Elle regarde ailleurs.</b>"]),

    # ── l'équipe du transport — sept personnes à ne pas confondre ──
    _c("moskalev", "Grigori Moskalev", "contremaître des convois",
       "la zone de stockage, un registre à la main — <b>il ne lève pas les yeux</b>. "
       "Il compte pendant qu'on lui parle, perd le fil, recommence.",
       ["<b>Il croit à un saboteur venu de l'extérieur</b> — c'est sa thèse et il la ressort "
        "à chaque fois. Aucun fait derrière.",
        "Agacé qu'on l'interrompe, pas hostile."],
       piege="Ne pas le confondre avec <b>Grigori Novikoff</b>, du Komsomol. "
             "Deux Grigori, et l'un est un meurtrier.",
       histoire=[
        "Je compte. Ne me parlez pas quand je compte... Voilà, il faut que je recommence.",
        "J'ai la cinquantaine, je suis large, et je parle trop fort. Au dépôt, sinon, personne ne "
        "m'entend.",
        "Je suis contremaître des convois. Tout ce qui roule passe par mon registre. Quand un "
        "convoi sort de la voie, on dégage, et vite. Derrière, il y a le suivant. Ce qui est cassé, "
        "les gars le jettent au tas.",
        "Le sabotage ? Un type de la mine. Ils descendent, ils voient nos convois chargés, ça leur "
        "donne des idées. Quelqu'un de chez nous ? Non.",
        "Le 27, il me fallait deux bêtes tout de suite. Plotnikova n'en avait qu'une de ferrée. On "
        "s'est accrochés.",
        "Depuis février, on n'a plus de pièces. On démonte ce qui est cassé pour remonter ce qui "
        "roule. Il y a de l'outillage partout. Avant, tout rentrait le soir. Maintenant, non."],
       cache=["<b>Il boit.</b> Quatorze bouteilles vides, alignées sous son lit.",
              "<b>Il a voulu partir.</b> Il a demandé un autre combinat, c'est rejeté.",
              "Il compte aussi ses heures non payées, dans un carnet. Trois ans, jamais "
              "réclamées."]),

    _c("udovenko", "Stepan Udovenko", "responsable du hangar aux wagonnets",
       "sous un wagonnet, ou accroupi devant une roue. Il sort pour répondre, "
       "les mains noires, puis il y retourne.",
       ["Professionnel, précis, méfiant qu'on touche à son matériel. "
        "Faddei lui fait confiance."],
       histoire=[
        "Je suis sec, et j'ai les mains noires. Je les essuie sur un chiffon, elles restent noires.",
        "Je suis là depuis le début, quand il n'y avait encore que la steppe. J'ai une femme, trois "
        "enfants, et une pièce à nous. Ce n'est pas rien, ici.",
        "Les wagonnets, c'est moi. Je les numérote à la main, trois coups de pointeau dans le "
        "métal. Je passe mes journées dessous, et je n'aime pas qu'on y touche. Le soir, vers six heures, on les rentre à la main. Je mets la barre et je "
        "rentre chez moi. Jusqu'à cinq heures du matin, il n'y a personne. Pas de cadenas. "
        "N'importe lequel des neuf peut lever la barre. Moi le premier.",
        "Quatre accidents en un mois. On va dire que c'est l'équipe. On est neuf, on travaille "
        "dur. Alors je dis que le matériel est vieux."],
       cache=["<b>Le wagonnet 17, celui du 2 avril</b> : entré chez lui le 26 mars, ressorti le 27 au "
              "soir. Il le dit si on lui montre le moyeu : « Ou on l'a limé chez moi, ou on l'a limé "
              "dehors. Je préfère que ce soit moi qui le dise. »",
              "Que quatre accidents en un mois, ce n'est pas seulement l'usure. Il répond : "
              "« Du matériel vieux, mal entretenu. » <b>Il minimise pour protéger l'équipe, par "
              "loyauté et non par calcul.</b>"]),

    _c("anna", "Anna Vasyukova", "ouvrière administrative",
       "assise au bureau, <b>face à Larissa</b>. Elle recopie des colonnes, "
       "de l'encre sur les doigts.",
       ["<b>Elle remplit les feuilles de pointage, et celles du mercredi sont fausses.</b> Ce "
        "jour-là, elle ne fait pas le tour : sa sœur, aux cuisines du secteur nord, lui garde du "
        "pain.",
        "Le 27, elle part à 5 h 45 et rentre vers 7 h 15. Larissa est à sa table. <b>Elle coche "
        "les neuf de mémoire, et de bonne foi.</b>",
        "En partant, elle a vu la porte de l'écurie ouverte et entendu Plotnikova parler à "
        "quelqu'un.",
        "Polie, nerveuse — <b>elle cherche l'approbation de quelqu'un en répondant</b>."],
       elle=True,
       histoire=[
        "J'ai vingt-cinq ans, un gilet trop grand, et de l'encre plein les doigts. Je suis "
        "arrivée en septembre, de Zlatooust, avec ma sœur. On partage un lit. "
        "Elle est aux cuisines du secteur nord. Moi, je suis aux écritures : je recopie.",
        "Le matin, je fais le tour, et je coche les présents. Tous les matins, sauf le mercredi. "
        "Le mercredi, le pain arrive, et ma sœur m'en garde. Il faut y être tôt. Alors je pars à "
        "six heures moins le quart, je rentre vers sept heures et quart, et je coche tout le "
        "monde. Ils sont toujours là.",
        "Le 27, c'était un mercredi. En partant, je suis passée devant les écuries. La porte "
        "était ouverte. La camarade Plotnikova parlait à quelqu'un. Je n'ai pas vu qui.",
        "Quand je suis rentrée, Larissa était à sa table. Elle sait tout faire, Larissa. Moi, je "
        "recopie. Elle, elle comprend.",
        "Si on apprend pour le mercredi, je n'aurai plus le pain."],
       cache=["Devant Faddei ou Larissa : que le mercredi, elle ne fait pas le tour. Elle répond : "
              "« Je fais le tour tous les matins », et elle regarde la porte. <b>Dehors, seule, "
              "elle dit tout.</b>"],
       phrase="« C'est seulement pour le pain. »",
       piege="<b>Elle n'a couvert personne</b>, et elle ne soupçonne pas Larissa. Devant Faddei "
             "ou Larissa, elle se tait : <b>il faut la faire sortir</b>.",
       q=[{"q": "Pourquoi la feuille du 27 avril est-elle fausse ?",
           "choix": ["Anna était partie chercher du pain et l'a remplie de mémoire",
                     "Anna a voulu couvrir Larissa",
                     "Larissa l'a remplie elle-même",
                     "Faddei l'a corrigée pour protéger son équipe"],
           "bonne": 0,
           "pourquoi": "C'était un mercredi, le jour du pain. <b>Tous les mercredis se "
                       "ressemblent</b> : le 6, le 13 et le 20 avril aussi. Elle n'a couvert "
                       "personne.",
           "ou": "80-sabotages.md"}],
       voix=[
        {"q": "Montrez-nous les feuilles de présence.",
         "r": ["<i>Au bureau. Elle sort une grosse liasse du tiroir du bas.</i>",
               "« Une par jour, depuis septembre. C'est moi qui les remplis. »"],
         "mots": "tiroir du bas · une par jour depuis septembre"},
        {"q": "Pourquoi les neuf marques du 27 sont-elles pareilles ?",
         "r": ["<i>Au bureau, devant Larissa.</i>",
               "« Je fais le tour tous les matins, camarade. Tous les matins. »",
               "<i>Elle se retient de parler. Elle regarde Larissa, puis la porte.</i>"],
         "mots": "« tous les matins » · se retient · regarde Larissa, puis la porte"},
        {"q": "Nous sommes seuls. Que s'est-il passé le 27 ?",
         "r": ["<i>Dehors. Test de Bagou avec avantage.</i>",
               "« Le mercredi, je ne fais pas le tour. Pas seulement le 27. Tous les "
               "mercredis. »",
               "« Ma sœur est aux cuisines du secteur nord. Le mercredi, le pain arrive."
               " Elle m'en garde. »",
               "« Je remplis la feuille en rentrant. Je mets tout le monde présent. Ils "
               "sont toujours là. »"],
         "mots": "tous les mercredis · sa sœur, le pain · feuille remplie en rentrant, "
               "tous présents"},
        {"q": "Donc vous avez inventé les présences.",
         "r": ["« Je n'ai inventé personne, camarade. Ils étaient là. Enfin… je suppose. »",
               "<i>Elle s'arrête. Elle est devenue très pâle.</i>",
               "« C'est seulement pour le pain. »"],
         "mots": "« Enfin… je suppose. » · très pâle · « seulement pour le pain »"},
        {"q": "Qu'avez-vous vu ce matin-là ?",
         "r": ["« En partant, je suis passée devant les écuries. La porte était ouverte. »",
               "« La camarade Plotnikova parlait à quelqu'un. J'ai entendu, pas vu. »"],
         "mots": "porte des écuries ouverte · Plotnikova parlait à quelqu'un · entendu, "
               "pas vu"},
        {"q": "À quelle heure ?",
         "r": ["« Je suis partie à six heures moins le quart. Je suis rentrée vers sept "
               "heures et quart. »"],
         "mots": "partie à six heures moins le quart · rentrée vers sept heures et quart"},
        {"q": "Où était Kazakova ?",
         "r": ["« Quand je suis rentrée, elle était à sa table. »",
               "« Elle sait tout faire, ici. Moi, je recopie. Elle, elle comprend. »"],
         "mots": "à sa table · ne la soupçonne pas"}]),

    _c("timur", "Timur Bakhytov", "conducteur de convoi",
       "<b>introuvable entre 6 h et 17 h</b> — il est sur la route. On ne l'attrape qu'au "
       "petit matin pendant l'attelage, <b>vers onze heures et demie au quai</b> pour trois "
       "quarts d'heure, ou le soir au retour, épuisé.",
       ["Il se plaint : des quotas, de la sécurité, de Faddei qui pousse.",
        "<b>Il est le suspect évident et il est innocent</b> — et il ne se rend pas compte "
        "qu'il se désigne."],
       piege="Une table qui cherche un mécontent le trouve en dix minutes et perd un créneau. "
             "<b>S'ils l'accusent, Igor est ravi, Timur part au bloc 27 — et un sabotage "
             "de plus tombe pendant qu'il y est.</b>",
       q=[{"q": "Les joueurs font arrêter Timur Bakhytov. Que se passe-t-il ?",
           "choix": ["Un sabotage de plus tombe pendant qu'il est au bloc 27",
                     "Il avoue sous la pression",
                     "Larissa prend peur et s'arrête",
                     "Igor refuse de l'incarcérer"],
           "bonne": 0,
           "pourquoi": "<b>C'est la preuve de son innocence, et elle coûte cher.</b> "
                       "Igor, lui, est ravi d'avoir un coupable.",
           "ou": "85-secteur-transport.md"}],
       histoire=[
        "J'ai la trentaine, je suis kazakh. J'ai le visage noir de poussière, sauf autour des yeux, "
        "et des chiffons autour des mains. Des gants, il n'y en a pas.",
        "Je conduis les convois. Je pars à six heures, je rentre à dix-sept heures. Le soir, je ne "
        "tiens plus debout.",
        "Vous voulez savoir ce qui déraille ? Les cadences ! On charge trop, on part trop tôt, on "
        "vérifie rien.",
        "Je l'ai dit à Nikitine. Lui, il a ses quotas. Demandez-lui combien de convois il doit "
        "sortir par jour ! Et quand j'ai du retard, l'avertissement, il est pour moi.",
        "Le 27, à la descente, la voie a lâché au virage. Les wagonnets dans le ravin, le minerai "
        "avec. Et on m'a demandé pourquoi j'étais en retard !",
        "Et Udovenko, au hangar, on n'est jamais d'accord sur la façon de travailler."],
       cache=["<b>Il ne sait pas où est sa mère</b>, depuis la collectivisation. Il lui a écrit une "
              "lettre, en kazakh, jamais envoyée. Kassym peut la lire.",
              "Rien sur les sabotages : il n'a rien fait."]),

    _c("zinaida", "Zinaida Plotnikova", "entretien des bêtes de somme",
       "au hangar, en train de panser un cheval, ou accroupie, un sabot calé entre les genoux. "
       "Elle parle en travaillant, <b>sans se retourner</b>.",
       ["Le 27, avant six heures, <b>« la petite de l'administration »</b> est passée à l'écurie. "
        "Elle a demandé si le convoi était parti, et elle s'est lavé les mains à l'abreuvoir. "
        "<b>Elle les avait noires.</b>",
        "<b>Elle ne le dit que si on demande qui est passé</b>, et elle ne sait plus quel jour "
        "c'était. Le jour se retrouve avec Anna : le pain, c'est le mercredi, donc le 27.",
        "Directe, concrète, pas impressionnée par des gens de Moscou."],
       elle=True,
       histoire=[
        "J'ai un chignon gris, les manches retroussées, et des bras de bûcheron. Les bêtes, c'est "
        "moi. Je vous écoute, mais je continue, elles n'attendent pas.",
        "Le 27 ? Comme tous les matins. J'allume la lanterne, je sors le fumier, je monte le "
        "fourrage. Je remplis l'abreuvoir, et là je commence à regarder les pieds.",
        "Ce jour-là, Moskalev est venu gueuler qu'il lui fallait deux bêtes, et j'en avais qu'une "
        "de ferrée. Et dans la matinée, ils m'en ont pris quatre pour remonter les wagonnets du "
        "ravin. Ça, je m'en souviens. La boiteuse, c'est de ce jour-là.",
        "Quelqu'un est passé ? La petite de l'administration, un matin, tôt. Le 27, la veille... je "
        "ne sais plus. Elle voulait savoir si le convoi était parti. Elle s'est lavé les mains à "
        "l'abreuvoir. Elle les avait noires. Je lui ai donné un chiffon."],
       voix=[
        {"q": "Que s'est-il passé le 27 ?",
         "r": ["« Mon matin, c'est toujours pareil. Le fumier, le fourrage, l'abreuvoir. »",
               "« Le 27, ils m'ont pris quatre bêtes pour remonter les wagonnets du ravin. Ça, je "
               "m'en souviens. »",
               "<i>Elle ne parle pas de la visite.</i>"],
         "mots": "toujours pareil · quatre bêtes, les wagonnets du ravin · rien sur la visite"},
        {"q": "Quelqu'un est passé à l'écurie ?",
         "r": ["« La petite de l'administration, un matin, tôt. »",
               "« Le 27, la veille... je ne sais plus. »",
               "« Elle voulait savoir si le convoi était parti. J'en savais rien. »"],
         "mots": "la petite de l'administration · un matin, tôt · ne sait plus le jour"},
        {"q": "Vous avez remarqué quelque chose ?",
         "r": ["« Elle s'est lavé les mains à l'abreuvoir. Elle les avait noires. »",
               "« Je lui ai donné un chiffon. »"],
         "mots": "mains noires · abreuvoir · un chiffon"}],
       cache=["<b>La visite : elle n'en parle que si on demande qui est passé.</b> Elle ne sait pas "
              "que ça compte. « La petite de l'administration », c'est Larissa ou Anna : il faut "
              "demander laquelle.",
              "<b>Yuri Bondarenko dort chez elle.</b> Elle le nie, poliment.",
              "Le sucre dans son casier. C'est pour les bêtes, et c'est la seule chose qu'elle "
              "craint."]),

    _c("boris", "Boris Shcherbakov", "entretien des voies",
       "dehors, sur les voies, à plusieurs kilomètres. <b>Le plus difficile à trouver</b> : "
       "une demi-journée pour aller le chercher, ou l'attendre le soir.",
       ["<b>C'est lui qui a regardé le rail avant qu'on dégage.</b> Le rail n'était pas tordu : "
        "les boulons étaient desserrés, et le bout poussé de côté, de la largeur d'une main.",
        "Il faut une grande clé, et savoir sur quel joint.",
        "Taciturne, <b>sauf sur sa voie, qu'il défend</b>."],
       phrase="« La voie est bonne. »",
       q=[{"q": "Boris Shcherbakov est le plus dur à atteindre. Combien coûte-t-il ?",
           "choix": ["Une demi-journée si on va le chercher, gratuit le soir",
                     "Une journée entière, aller et retour", "Rien, il est au hangar",
                     "Deux créneaux, il est à 8 km"],
           "bonne": 0,
           "pourquoi": "Il est sur les voies à plusieurs kilomètres. "
                       "<b>L'attendre le soir ne coûte rien.</b>",
           "ou": "25-lieux-et-presences.md"}],
       voix=[
        {"q": "Que s'est-il passé ici, le 27 ?",
         "r": ["« C'est moi qui ai regardé, avant qu'on dégage. Le rail n'était pas "
               "tordu. »",
               "« Les boulons étaient desserrés. Pas cassés. Desserrés. »",
               "« Et le bout du rail était poussé de côté, de la largeur d'une main. »"],
         "mots": "rail pas tordu · boulons desserrés, pas cassés · bout poussé, une "
               "largeur de main"},
        {"q": "Comment on fait ça ?",
         "r": ["<i>Il montre deux rails, bout à bout, et la plaque boulonnée qui les "
               "tient.</i>",
               "« Il faut une clé. Une grande. Et il faut savoir sur quel joint. »",
               "« Avec la clé, dix minutes. Tout seul. Pas besoin d'être costaud. »"],
         "mots": "une grande clé · savoir quel joint · dix minutes, seul, sans force"},
        {"q": "Qui a une clé comme ça ?",
         "r": ["« Moi. Elle est dans mon casier. Il y en a quatre autres dans les "
               "caisses, au dépôt. »"],
         "mots": "lui, dans son casier · quatre autres au dépôt"},
        {"q": "Pourquoi il n'a pas déraillé à la montée ?",
         "r": ["« Il monte à vide, ça passe. Il redescend chargé, le rail bouge. »"],
         "mots": "à vide, ça passe · chargé, le rail bouge"},
        {"q": "Où est le rail ?",
         "r": ["« Changé. Le bout abîmé, c'est l'ingénieur qui l'a gardé. »"],
         "mots": "changé · le bout abîmé chez Faddei"},
        {"q": "Vous travaillez la nuit ?",
         "r": ["« Jamais. Personne ne travaille de nuit ici, sauf la mine et les "
               "fourneaux. »"],
         "mots": "jamais · personne, sauf la mine et les fourneaux"}],
       histoire=[
        "Je suis roux. J'enlève ma casquette pour parler, et je la garde à la main.",
        "Les voies, c'est moi. Cinq kilomètres, deux fois par semaine, à pied. En mars, on a refait "
        "les cailloux du virage.",
        "La voie est bonne. Tout le monde dit que le rail était tordu. Il n'était pas tordu. J'ai "
        "regardé avant qu'on dégage. Après, avec les quatre chevaux et tout le monde autour, il n'y "
        "avait plus rien à voir.",
        "Les boulons étaient desserrés. Pas cassés, pas arrachés. Desserrés. Et le bout du rail "
        "avait été poussé de côté, de la largeur d'une main.",
        "Il faut une grande clé. Dix minutes, tout seul, pas besoin d'être costaud. Mais il faut "
        "savoir sur quel joint."],
       cache=["<b>Rien sur l'affaire.</b> Il dit tout ce qu'il a vu, si on parle de sa voie.",
              "Il a perdu un enfant en bas âge. C'est dans son dossier, au service du personnel."]),

    _c("bondarenko", "Yuri Bondarenko", "chargement et déchargement",
       "<b>en train de porter quelque chose, toujours.</b> Il ne peut pas s'arrêter sans que "
       "la chaîne s'arrête. Il répond entre deux charges, essoufflé.",
       ["Fataliste, amical. Proche de Zinaida Plotnikova.",
        "<b>Il a peur de perdre son poste</b> si on le retient trop longtemps.",
        "<b>Un soir, il a vu une femme près de la porte du hangar.</b> Il ne le dit que si on "
        "insiste, et il ne sait pas laquelle."],
       histoire=[
        "Attendez, je pose celui-là. Voilà. Je suis un grand blond, et il me manque une dent. On la "
        "voit, parce que je souris tout le temps.",
        "Je charge ce qu'on me dit, je décharge ce qu'on me dit. Si je m'arrête, tout s'arrête "
        "derrière moi.",
        "Le 27, le minerai, on l'a rechargé à la pelle. Toute la journée. Ce qui est resté au "
        "fond du ravin, on l'a laissé. Zinaida râlait pour ses chevaux.",
        "Qui a fait ça ? Je sais rien, moi. C'est comme ça, ici, les choses cassent.",
        "Un soir, je suis parti tard... Non, rien.",
        "Faut pas me garder trop longtemps, camarades. En janvier, j'ai déjà eu deux jours de mise "
        "à pied, pour le rendement. Je veux pas perdre ma place."],
       cache=["<b>La femme du hangar.</b> Une semaine ou deux avant le rail, la nuit, quelqu'un "
              "debout près de la porte. Il a dit bonsoir, on ne lui a pas répondu, et elle est "
              "partie vers les bureaux. Il l'a vue trois secondes, de dos. Il y a trois femmes dans "
              "le secteur, et il ne veut accuser personne. <b>Il faut insister.</b>",
              "<b>Il dort chez Zinaida Plotnikova</b>, au baraquement quatre. Il le nie, "
              "poliment."]),

    # ── le Komsomol ───────────────────────────────────────────────
    _c("avdotya", "Avdotya Kuzmina", "komsomolka, à l'entraînement",
       "le gymnase. <b>Détenue quatre jours pour rien</b> par Vinogradoff, qui l'avait "
       "imaginée rivale parce que c'était commode.",
       ["Elle dément la rivalité, et son alibi est confirmé par Messelier.",
        "<b>Elle donne la clé</b> : Zina s'était absentée en début d'après-midi et comptait "
        "s'entraîner plus tard que d'habitude ce soir-là."],
       piege="<b>Il faut lui parler en premier.</b> Interroger les komsomoltsy sans cette "
             "préparation ne donne rien : ils partent sur l'espionnage et l'agent de l'Ouest.",
       q=[{"q": "Par qui faut-il commencer, au Komsomol ?",
           "choix": ["Avdotya Kuzmina", "Grigori Novikoff, qui vient au-devant d'eux",
                     "Les responsables", "Macha Fenenka"],
           "bonne": 0,
           "pourquoi": "Sans elle, les komsomoltsy partent sur l'espionnage et l'agent de "
                       "l'Ouest. <b>L'ordre des créneaux compte.</b>",
           "ou": "25-lieux-et-presences.md"}]),

    _c("praskovia", "Praskovia Loutchko", "infirmière, la plus ancienne",
       "au dispensaire. Elle refait un pansement, et elle continue en parlant.",
       ["<b>Les irruptions d'Igor</b> : elle les raconte volontiers, et sans détour.",
        "<b>Elle ne signe rien.</b> Ce n'est pas un obstacle : ce que les PJ écrivent dans leur "
        "rapport suffit."],
       phrase="« Écrire ? Non. Je vous dis ce que j'ai vu, vous en faites ce que vous voulez. »",
       piege="Ne pas laisser la table courir après une signature : elle y perdrait un créneau. "
             "S'ils insistent, sèchement : « Vous venez de Moscou. Qu'est-ce que ma signature "
             "ajouterait à la vôtre ? »",
       elle=True,
       histoire=[
        "Je suis une vieille infirmière, la plus ancienne ici. Je passe d'un malade à l'autre "
        "avec ma cuvette et mes bandes, et je parle sans m'arrêter. J'ai tout vu. Il y a des "
        "malades par terre, entre les lits. Un cadre passe tout de suite, un ouvrier attend, "
        "un koulak attend encore. C'est comme ça.",
        "Et puis il y a Pavlenko. Il entre quand il veut. Un jour, il a réveillé un homme qui "
        "mourait, pour lui poser des questions. Et il fait des remarques aux filles. Je peux "
        "vous les répéter.",
        "Je n'ai plus peur de grand-chose. Alors je parle. Mais je ne signerai pas."],
       cache=["Rien. Ce qu'elle refuse, elle le refuse en face : <b>une déposition écrite</b>."]),

    _c("nadia", "Nadia Tcherkassova", "jeune infirmière",
       "au dispensaire, <b>souvent de nuit</b>. La nuit, elles ne sont que deux de garde.",
       ["<b>Ce qu'on a porté au fond</b> : elle le dit sans y penser. C'est par elle qu'on "
        "arrive au corps du pêcheur.",
        "Ce que Nesteroff pense vraiment, et qui est passé hier.",
        "<b>Elle se tait net si Praskovia est dans la pièce.</b>"],
       phrase="« Il n'a pas dormi depuis trois jours. Ne lui en voulez pas. »",
       piege="Elle ne trahit personne, elle est bavarde. Elle s'en rend compte après.",
       elle=True,
       histoire=[
        "Je suis souvent de nuit. On est deux, avec tous ces lits. Alors quand quelqu'un me "
        "parle, je réponds.",
        "Le docteur n'a pas dormi depuis trois jours. Il est sec, mais il ne faut pas lui en "
        "vouloir.",
        "Je vois tout ce qui passe. Qui est venu hier. Ce qu'on a porté au fond, derrière le "
        "rideau. Et puis je m'entends le dire, je mets la main sur ma bouche, et je me dis "
        "que je n'aurais pas dû.",
        "Quand Praskovia est là, je me tais."],
       cache=["Elle essaie de ne pas parler de ce qu'on a porté au fond : <b>le corps d'un "
              "pêcheur, tout tordu</b>. Il est là à partir de leur deuxième passage."]),

    # ── le secteur 4 — l'empoisonnement ──
    _c("rybakov", "Arseni Rybakov", "contremaître de la halle de moulage, au secteur 4",
       "la cour du secteur 4. Il voit les PJ, et il change de direction pour venir vers eux.",
       ["<b>Rjevski</b>, de son équipe, ne se réveille plus. <b>Blokhin</b>, de la fonderie, est "
        "mort. Et des gens du bureau : une comptable, un ingénieur.",
        "<b>Il pose la bonne question</b>, sans avoir la réponse : qu'ont-ils en commun ?",
        "Il envoie au poste de mesure, et il laisse parler ses hommes."],
       phrase="« Qu'est-ce qu'un homme de la halle et une comptable peuvent bien avoir en "
              "commun ? »",
       piege="<b>Il a une tasse à la main, et tu ne la soulignes pas.</b> Il ne boit pas devant "
             "eux. C'est le seul signe avant le couloir.",
       histoire=[
        "Je suis contremaître au moulage. J'ai la cinquantaine, une veste de cuir, et le visage "
        "rouge : c'est la chaleur de la halle. J'ai toujours ma planchette dans une main, et ma "
        "tasse en fer-blanc dans l'autre. Je la remplis au robinet du couloir, comme tout le monde.",
        "Mes hommes tombent malades. J'ai fait trois rapports. Trois ! On m'a répondu que "
        "c'étaient des intoxications, et que je devais surveiller ce qu'ils achètent au marché. "
        "Alors quand je vois quatre personnes de Moscou, je vais droit vers elles. Enfin.",
        "Rjevski est à moi : il ne se réveille plus. Blokhin, de la fonderie, il est mort. Et il "
        "y en a au bureau. Une comptable ! Les miens travaillent dans la chaleur et la "
        "poussière, je peux comprendre. Mais elle, elle est assise toute la journée."],
       cache=["Rien. <b>Il a la réponse à la main</b>, dans sa tasse, et il ne le sait pas."]),

    _c("mesure", "Le vieux du poste de mesure", "il relève l'eau et la vapeur du secteur 4",
       "un appentis contre le local des tuyaux. Des cadrans, et une feuille au mur pour chaque "
       "jour.",
       ["<b>Le 26 mars, l'eau du couloir a baissé d'un cinquième</b>, et elle n'est jamais "
        "remontée. Le premier malade est du 29.",
        "Ce n'est pas une fuite : une fuite, ça s'aggrave ou ça se répare.",
        "S'ils veulent ouvrir, il appelle Vassili, de l'entretien. Il a les clés."],
       phrase="« Quelque chose freine dans le tuyau. »",
       piege="<b>Il donne un chiffre, pas une solution.</b> Il dit d'ouvrir la conduite "
             "seulement si on lui demande comment savoir.",
       histoire=[
        "Je relève l'eau et la vapeur. Quatre fois par jour, et mon collègue deux fois la nuit. "
        "Je suis vieux, j'ai mes lunettes et mon crayon, et il fait frais chez moi. On n'entend "
        "même pas la halle.",
        "Une feuille par jour, je les punaise au mur. Une colonne par branche du réseau. Ça ne "
        "bouge jamais. Sauf celle du couloir : le 26 mars, elle a perdu un cinquième. Et elle "
        "est restée là.",
        "J'ai signalé. On m'a dit : pas de fuite, pas de problème. C'est vrai. Ça veut juste "
        "dire que quelque chose freine dans le tuyau.",
        "Personne ne me demande jamais rien. Alors vous pensez, je vous décroche les feuilles."],
       cache=["Rien. Il a signalé, et on ne l'a pas écouté."]),

    _c("chimiste", "Le chimiste", "au laboratoire du contrôle, au secteur 4",
       "le bureau de contrôle, à soixante mètres du couloir. Un poêle, des bouteilles, une "
       "balance sous une cloche.",
       ["<b>Il lui faut une demande écrite et deux jours.</b>",
        "<b>Le résultat : rien.</b> Du carbone, de l'eau, un peu de fer et de cuivre du tuyau. "
        "Ni arsenic, ni plomb.",
        "Et l'échantillon n'a pas tenu : au fond du bocal, il ne reste qu'une poudre grise."],
       phrase="« Il y a toujours un reste. Celle-là n'a rien laissé du tout. »",
       piege="<b>Il est intrigué, pas fermé.</b> C'est ce qui fait de son « rien » une "
             "information.",
       histoire=[
        "Je fais du métal, camarade. J'ai la cinquantaine, des lunettes, une blouse qui a été "
        "blanche. Donnez-moi un acier : en quatre heures, je vous dis d'où vient le défaut.",
        "Votre bocal, là, ce n'est pas du métal. Je le tourne vers la fenêtre, et je ne sais pas "
        "ce que c'est. Je peux chercher l'arsenic et le plomb. Je peux le brûler. Donnez-moi une "
        "demande écrite, et deux jours.",
        "Deux jours plus tard, je n'ai rien. Et votre matière non plus : elle a séché, elle "
        "tombe en poudre. J'ai travaillé sur ça, pas sur ce que vous m'avez donné.",
        "Une matière organique laisse toujours quelque chose. Des sels, des graisses. "
        "Celle-là, rien. Ça m'embête."],
       cache=["Rien. <b>Il dit d'emblée ce qu'il ne sait pas faire.</b>"]),

    _c("veuve", "La veuve de Blokhin", "son mari était contremaître à la fonderie",
       "une chambre de baraquement, avec ses deux enfants et sa belle-mère. <b>Une "
       "demi-journée</b>, avec les deux autres familles.",
       ["<b>Il ne mangeait pas au réfectoire.</b> Il emportait sa gamelle, et c'est elle qui la "
        "préparait.",
        "Il a eu mal au ventre trois jours, et il y est allé quand même. Il est mort le "
        "cinquième.",
        "<b>Elle ferme une porte</b> : ce n'est pas la nourriture. Elle n'en ouvre aucune."],
       phrase="« On m'a dit que la chambre est à lui. Alors j'ai demandé où on va, nous. »",
       piege="<b>Ne rien ajouter qui montre l'eau.</b> Et s'ils font en sorte qu'on lui réponde "
             "pour la chambre, c'est gratuit, et ça se sait dans les baraquements.",
       elle=True,
       histoire=[
        "Asseyez-vous. Je vous fais du thé. Il n'y en a plus beaucoup.",
        "Il a dit qu'il avait mal au ventre. Il y est allé quand même, trois jours. Un soir, il "
        "n'a pas pu monter l'escalier. Au dispensaire, on m'a dit d'attendre. Il est mort le "
        "cinquième jour.",
        "Ce qu'il mangeait ? Ma cuisine. Le matin et le soir, et sa gamelle à midi. Il n'aimait "
        "pas le réfectoire : il disait que la queue mangeait la moitié de la pause.",
        "La chambre, elle est à lui. Pas à nous. J'ai deux enfants, et sa mère. J'ai demandé où "
        "on va. On m'a dit qu'on verrait."],
       cache=["Rien. Elle ne demande rien non plus."]),

    _c("sofia", "Sofia Lysenka", "komsomolka",
       "au réfectoire ou au bâtiment principal",
       ["<b>L'échange d'horaires</b> : elle a parlé à Zina cet après-midi-là. Deuxième maillon "
        "de la reconstitution, entre Maxim et Grigori."]),

    _c("maxim", "Maxim Kazakoff", "le condamné du meurtre — et il est innocent",
       "le bloc 27. <b>Il part au goulag le 9 mai.</b>",
       ["Handicapé mental, <b>maltraité par les gardes</b>, et sa détresse est manifeste.",
        "Il réfute sa culpabilité et <b>il est incapable de formuler une défense</b> ou de "
        "donner la moindre piste.",
        "Il aimait bien Zina, <b>qui le défendait contre les brimades</b> — la photo et la "
        "mèche trouvées chez lui sont vraies et innocentes."],
       piege="<b>La scène la plus dure du scénario, et elle ne demande aucun jet.</b> "
             "Ne pas la jouer pour arracher une larme : platement, un homme qui ne comprend "
             "pas, des gardes qui s'en amusent, <b>et un quart d'heure qui ne donne rien</b>.",
       q=[{"q": "Que rapporte la visite à Maxim Kazakoff, au bloc 27 ?",
           "choix": ["Rien — et il faut la laisser ne rien rapporter",
                     "Il désigne Grigori Novikoff",
                     "Il décrit la cordelette",
                     "Il donne un alibi vérifiable"],
           "bonne": 0,
           "pourquoi": "Il ne comprend pas ce qu'on lui reproche, et il a signé. "
                       "<b>C'est à eux de décider s'ils ont un créneau à dépenser pour ça.</b>",
           "ou": "25-lieux-et-presences.md"}],
       histoire=[
        "J'ai vingt-cinq ans. J'ai une croûte à l'arcade, et je tiens mon poignet gauche dans "
        "l'autre main. Quand vous entrez, je me lève. Je reste contre le mur, et je regarde la "
        "porte.",
        "Non, je l'ai pas tuée. L'homme a dit que je signe, et après je rentre. J'ai signé. Je suis "
        "pas rentré.",
        "Ce soir-là ? J'étais dans ma chambre. Ou dehors. Je sais pas.",
        "La photo, c'est à moi. C'est elle qui me l'a donnée. Les autres ils rigolaient, et elle, "
        "elle rigolait pas. Elle était gentille avec moi.",
        "Vous pouvez dire qu'on me rende ma veste ?"],
       cache=["Rien. <b>Il ne ment pas : il ne sait pas dater.</b>",
              "Un ordre de leur part suffit pour la veste : le garde la rapporte."]),

    _c("ingenieurs", "Sorokin et Malysheff", "les deux ingénieurs de la machine",
       "le bloc 27. On les amène ensemble, dans une pièce avec une table et trois chaises.",
       ["<b>Dmitri Sorokin</b>, la quarantaine, le responsable : les mains à plat sur la table, la "
        "voix toujours basse.",
        "<b>Ivan Malysheff</b>, la cinquantaine, l'adjoint : il se penche en avant, et il parle "
        "vite.",
        "<b>Les bruits</b> : ils n'étaient pas là. Pour eux, c'est le métal sous la pression.",
        "<b>Si on leur décrit la matière grise</b>, Malysheff demande : « Sur quelle longueur ? » "
        "Puis il comprend : en suspension dans l'eau, ça passe les grilles, ça se dépose partout, "
        "et plus vite dans un coude. Sorokin finit : « Jusqu'à fermer le passage. »"],
       phrase="« On ne surveille pas ce qu'on ne peut pas voir. »",
       piege="<b>Ne pas les jouer en imbéciles.</b> Ils ont tort parce qu'il leur manque une "
             "donnée. Et ils se défendent <b>une seule fois</b>, sans supplier.",
       eux=True,
       histoire=[
        "On n'est pas rasés depuis plus de deux semaines. À part ça, on ne nous a pas touchés : on "
        "est des cadres. Moi, Sorokin, je pose les mains à plat sur la table. Moi, Malysheff, je me "
        "penche, et je parle vite.",
        "Quelque chose est entré dans les tuyaux. Le courant l'a emporté. À un coude, ça s'est "
        "arrêté, et ça a fait un bouchon. Derrière, la pression monte, la température avec. Et ça "
        "lâche.",
        "Quoi ? Du limon, autour d'une branche. On jette de tout dans ce fleuve. Sauf que les "
        "grilles sont en place. On est allés les voir le lendemain, avec Goloubev. Le soir, on nous "
        "arrêtait. C'est le seul point qui ne tient pas, et nous le savons.",
        "Personne n'est venu nous écouter. On a demandé à retourner là-bas, même menottés. On nous "
        "a dit que l'affaire était instruite.",
        "Pour une négligence, avec la production arrêtée, c'est quelques années. Le 22 avril, on nous a "
        "dit : jugés sous quinzaine. Nous attendons."],
       cache=["Rien. <b>Ils disent eux-mêmes où est le trou</b> dans leur explication."],
       q=[{"q": "Que comprennent les ingénieurs quand on leur décrit la matière grise ?",
           "choix": ["En suspension dans l'eau, elle passe les grilles et se dépose dans le coude",
                     "Quelqu'un l'a versée dans la conduite",
                     "C'est de la graisse de machine",
                     "Les grilles ont été changées après coup"],
           "bonne": 0,
           "pourquoi": "C'est le trou de leur explication qui se ferme. <b>Et s'ils n'ont rien pu "
                       "voir, il n'y a pas de négligence.</b>",
           "ou": "25-lieux-et-presences.md"}]),

    _c("loukine", "Prokhor Loukine", "ouvrier à la station de pompage, il a trouvé le noyé",
       "au bord du lac, devant la station. Il tord sa casquette dans ses mains.",
       ["<b>L'endroit exact</b>, au pied de la rive. Il y mène tout de suite.",
        "<b>L'eau lui arrive à la ceinture.</b> S'ils en doutent, il descend dedans.",
        "<b>L'heure</b> : on attendait Kurbanoff à deux heures. On l'a trouvé le soir.",
        "<b>La police</b> : trois questions, debout, le lendemain. La convocation n'est jamais "
        "venue."],
       phrase="« Un chef qui ne vient pas, camarade, on ne va pas le chercher. »",
       piege="<b>Il n'a rien vu, et c'est vrai.</b> Il a peur qu'on lui reproche de ne pas avoir "
             "cherché plus tôt. Ce n'est pas un indice.",
       histoire=[
        "Je suis petit et large, j'ai la cinquantaine. J'ai toujours mes bottes en caoutchouc, "
        "jusqu'aux cuisses. Devant un chef, je tords ma casquette.",
        "Ce jour-là, le camarade Kurbanoff devait venir à la station, à deux heures. Il faisait "
        "sa tournée, à pied, tout seul. On avait balayé. Il n'est pas venu. On n'a rien dit. Un "
        "chef qui ne vient pas, on ne va pas le chercher.",
        "Le soir, on rentrait aux baraquements, par la rive. On l'a vu en bas, couché, les pieds "
        "dans l'eau. Ses habits étaient en morceaux.",
        "Il est tombé, on nous a dit. Moi, à cet endroit, j'ai de l'eau à la ceinture. Et la "
        "rive, c'est nous qui l'entretenons : elle n'a pas bougé.",
        "La police est venue le lendemain. Trois questions, debout, au bord. On devait nous "
        "convoquer. On attend toujours."],
       cache=["Que personne ne l'aimait. Il le dit à demi-mot, si on lui parle doucement : <b>on "
              "le craignait, on ne le respectait pas</b>."]),

    _c("goloubev", "Semion Goloubev", "ouvrier à la fonderie n° 1, il était là à l'explosion",
       "la halle de l'explosion. Il vient vers eux en s'essuyant les mains.",
       ["Il montre tout sans qu'on insiste : <b>le tuyau, puis les grilles</b>, trente mètres plus "
        "haut.",
        "<b>Le cri vient tout seul.</b> C'est ce qui l'a marqué.",
        "<b>Les ingénieurs</b> : « Des gens sérieux. Ils sont venus le lendemain, ils ont regardé, "
        "et le soir on les a emmenés. »"],
       phrase="« Comme une bête qui crie. Un cochon qu'on tue, mais en plus haut. »",
       piege="<b>Il a vu la matière grise, et il a les mains dedans depuis.</b> Ne le joue pas "
             "surpris : pour lui, c'est de la crasse de tuyau.",
       histoire=[
        "Je suis grand et maigre. J'ai un chiffon à la ceinture, et du coton dans une oreille : "
        "elle siffle depuis ce jour-là.",
        "On était quatre dans la halle. D'abord, il y a eu un bruit. Pas de la vapeur, la vapeur on "
        "connaît. Très aigu, ça montait, ça descendait. Comme une bête qui crie. Et puis ça a pété. "
        "Un bout de tôle s'est planté dans le mur du fond. Personne n'a rien eu.",
        "On m'a dit que c'était le métal qui travaillait. Si on veut.",
        "Le lendemain, j'ai sorti les grilles avec les deux ingénieurs. Propres, entières. Il n'y "
        "passe pas un doigt. De la police, personne n'est venu.",
        "Après, on a nettoyé. Une saleté grise, molle, qui collait partout. Deux jours, à la "
        "brosse et au pétrole. J'ai eu les mains rouges toute une semaine. On a tout jeté dans la "
        "fosse.",
        "En haut ? Non. On a nettoyé ce qu'on voyait."],
       cache=["Rien. <b>Il dit lui-même que personne n'est monté en haut</b>, et il ne voit pas ce "
              "que ça change."]),

    # ── la nuit du 3 mai, à la mine ───────────────────────────────
    _c("garde-mine", "Le garde et le sergent", "ils barrent la route, au pied du mont",
       "en bas de la route, la nuit du 3 mai. Le garde est dans la ligne. Le sergent vient si on "
       "demande un responsable.",
       ["<b>Vers dix heures, un tunnel est tombé.</b> Trente hommes dedans, ou quarante : personne "
        "n'a le compte.",
        "<b>Onze ressortis, sept vivants.</b>",
        "<b>Pas d'explosion</b> : on fait sauter la roche le jour, jamais la nuit.",
        "Le sergent envoie vers les autres : <b>le médecin</b> sur l'esplanade, <b>Doroshenko</b> "
        "dans la baraque, <b>Tarasov</b>, le casque de cuir."],
       phrase="« Ça va être long, camarade. »",
       piege="<b>Ils n'arrêtent personne pour de bon.</b> Voronin l'ordonne, et ils passent. Un jet "
             "raté, et le sergent monte avec eux.",
       eux=True,
       histoire=[
        "<b>Le garde.</b> J'ai vingt ans, et on m'a donné un manteau trop grand. Je suis ici depuis "
        "l'automne. Si je vois un uniforme, je me redresse.",
        "Des petits éboulements, il y en a un par mois. Un homme sous une plaque, on le sort. Comme "
        "celui-là, jamais. On m'a dit que le toit est descendu d'un coup.",
        "Derrière vous, ils sont trois cents. Des bras, on en a. Mais si j'en laisse monter un, ils "
        "montent tous, et le tunnel fait deux mètres de large.",
        "<b>Le sergent.</b> Je suis plus vieux, j'ai ma sacoche et ma lampe. Je n'étais pas en haut, "
        "je vous dis ce qui se raconte. Les uns : les bois étaient vieux. Les autres : le sol a bougé "
        "juste avant. Moi, je n'ai rien senti."],
       cache=["Rien. <b>Ils ne savent pas ce qui est vrai</b>, et le sergent le dit."]),

    _c("rescape", "Le rescapé", "il était à l'entrée du tunnel quand le plafond est tombé",
       "l'esplanade, la nuit du 3 mai. Assis sous une couverture, à côté des brancards.",
       ["<b>Un bruit d'abord</b>, grave et long. Il venait du fond.",
        "<b>Une secousse</b>, une seule. Puis le plafond, du fond vers l'entrée.",
        "<b>Et l'air est sorti</b>, le temps de compter jusqu'à dix. Or derrière, c'est de la roche "
        "pleine."],
       phrase="« Alors je ne sais pas d'où il venait, cet air. »",
       piege="<b>Il parle trop fort, il entend mal</b> : il faut lui répéter la question. Et "
             "n'explique pas l'air à sa place.",
       histoire=[
        "Quoi ? Ça va. Ça va, oui.",
        "Je suis gris de poussière, des cheveux aux bottes. Je regarde mes mains. J'étais à l'entrée "
        "du tunnel. Ceux qui étaient au fond…",
        "D'abord, il y a eu un bruit. Grave, long. Ça ne faisait pas le bruit de la pierre qui casse. "
        "Après, le sol a bougé, une fois. Et le plafond est tombé, du fond jusqu'à nous.",
        "Quand ça s'est arrêté, l'air est sorti, et il m'a mis par terre. D'habitude, ça fait un coup, "
        "et c'est fini. Là, ça a soufflé. Pour ça, il faut un grand vide derrière. Mais ce tunnel, on "
        "est en train de le creuser : il s'arrête.",
        "Le médecin dit que je n'ai rien de cassé."],
       cache=["Rien. <b>Il attend qu'on lui dise qu'il se trompe.</b>"],
       q=[{"q": "Dans quel ordre le rescapé raconte-t-il l'effondrement ?",
           "choix": ["Un bruit, une secousse, le plafond, puis l'air",
                     "Une explosion, puis le plafond",
                     "Les bois qui craquent, puis le plafond",
                     "L'air, une secousse, puis le bruit"],
           "bonne": 0,
           "pourquoi": "Et <b>le plafond tombe du fond vers l'entrée</b> : tout vient de derrière.",
           "ou": "52-nuit-mine.md"}]),

    _c("tarasov", "Tarasov", "l'ingénieur qui dirige les secours, à la mine",
       "entre la route et la baraque, la nuit du 3 mai. Il monte, il redescend, on s'écarte.",
       ["<b>Trente ou quarante mètres bouchés.</b> Trois jours, quatre si la roche est mauvaise.",
        "<b>Première demande, le bois</b> : deux wagons de rondins, à obtenir au palais cette nuit. "
        "Il gagne une journée.",
        "<b>Deuxième demande, le compte</b> : la liste des disparus, avec Doroshenko, famille par "
        "famille.",
        "<b>L'air, il ne se l'explique pas</b> : sur ses plans, derrière, c'est de la roche."],
       phrase="« Un vieux bois, ça craque, ça prévient. Celui-là n'a pas prévenu. »",
       piege="<b>Ils peuvent refuser les deux demandes, ou se séparer.</b> Ce sont eux qui "
             "l'arrêtent, et qui posent les questions. Ses demandes viennent après.",
       histoire=[
        "J'ai la cinquantaine, un casque de cuir, une règle pliante dans la poche. Oui ? Faites "
        "vite.",
        "On ne peut pas creuser vite. À chaque mètre, il faut poser du bois. Sinon, j'enterre les "
        "secours avec les autres.",
        "Deux wagons de rondins, j'en ai demandé. On me répond qu'ils sont pour la cokerie. Vous êtes "
        "de Moscou ? Allez les chercher.",
        "Et combien ils sont là-dedans ? Les feuilles disent trente et un, les contremaîtres plus de "
        "quarante. Tant que je ne sais pas, je ne sais pas quand m'arrêter de creuser.",
        "Pour l'air, je n'ai pas d'explication. Je n'en aurai pas avant d'avoir percé."],
       cache=["Rien. <b>Il dit lui-même que ses plans ne collent pas.</b>"],
       q=[{"q": "Quelles sont les deux demandes de Tarasov ?",
           "choix": ["Obtenir deux wagons de rondins, et faire la liste des disparus",
                     "Déblayer le tunnel, et éloigner la foule",
                     "Obtenir des camions, et interroger le rescapé",
                     "Trouver des mineurs, et prévenir Igor"],
           "bonne": 0,
           "pourquoi": "<b>Le bois</b> au palais, <b>le compte</b> à la baraque. Ils peuvent se "
                       "partager les deux.",
           "ou": "52-nuit-mine.md"}]),

    _c("doroshenko", "Doroshenko", "il tient les feuilles de descente, au bureau de la mine",
       "la baraque de l'esplanade, la nuit du 3 mai. Il ne se lève pas.",
       ["<b>Trente et un noms</b> sur ses feuilles. <b>Au matin : quarante-trois</b>, peut-être "
        "quarante-quatre.",
        "Des hommes descendent sans être inscrits. D'autres sont inscrits, et ne sont pas descendus.",
        "<b>Rechetnikoff, Iegor</b> n'est sur aucune feuille. <b>Lobanoff, Kirill</b> y est, et les "
        "six de Kassym aussi."],
       phrase="« Vous savez écrire ? »",
       piege="<b>La collecte se dit en deux phrases.</b> Ce qui se joue, ce sont trois moments : la "
             "femme et sa gamelle, Kassym, le total.",
       histoire=[
        "Je suis épais, ma table est trop petite. J'ai trois piles de feuilles et une lampe.",
        "La première, c'est ce qui est écrit : trente et un. La deuxième, les équipes prévues. La "
        "troisième, ce que les contremaîtres me disent depuis deux heures. Ça ne tombe jamais pareil.",
        "Dehors, ils sont trois cents à attendre. Prenez un crayon, et demandez à chacun qui il "
        "attend. Moi, je reste ici, et je compare.",
        "Vers quatre heures, j'ai fini. Quarante-trois. Peut-être quarante-quatre : il y a un nom "
        "qu'on m'a donné deux fois. J'en avais trente et un."],
       cache=["Rien. <b>Il est de mauvaise humeur parce que son compte est faux</b>, et il le sait."],
       q=[{"q": "Combien d'hommes sur les feuilles, et combien au matin ?",
           "choix": ["31 sur les feuilles, 43 ou 44 au matin",
                     "43 sur les feuilles, 31 au matin",
                     "31 sur les feuilles, 40 au matin",
                     "11 sur les feuilles, 31 au matin"],
           "bonne": 0,
           "pourquoi": "Onze, c'est le nombre d'hommes ressortis, dont sept vivants.",
           "ou": "52-nuit-mine.md"}]),

    _c("palais-nuit", "L'officier de service et le cadre", "ils décident du bois, au palais, la nuit",
       "le palais administratif, la nuit du 3 mai. Une seule fenêtre allumée.",
       ["<b>L'officier</b> tient le registre, et ne signe rien. S'ils insistent, il téléphone.",
        "<b>Le cadre des approvisionnements</b> arrive une demi-heure plus tard, et il signe.",
        "Le bois prend <b>la nuit et le matin du 4</b> à ceux qui l'ont fait. La galerie rouvrira le "
        "6 au soir, au lieu du 7."],
       phrase="« Votre nom, camarade ? Je le note. »",
       piege="<b>Pas de jet.</b> S'ils insistent, ils ont le bois. Et ne dis jamais que ça n'a servi "
             "à rien.",
       eux=True,
       histoire=[
        "<b>L'officier.</b> J'ai un registre, un téléphone, et une tasse froide. Deux wagons, à cette "
        "heure-ci ? Je note, je ne signe pas. Il faudrait réveiller quelqu'un. Je regarde le "
        "téléphone, et je n'ose pas.",
        "<b>Le cadre.</b> On m'a sorti du lit : j'ai mis mon manteau sur ma chemise de nuit. Ce bois, "
        "il est pour la cokerie. Si elle s'arrête, tout s'arrête. Je vous regarde, et je signe. Mais "
        "je note votre nom."],
       cache=["Rien. <b>Chacun a peur d'être celui qui a décidé.</b>"]),

    # ── les étrangers, le culte, l'acte 2 ─────────────────────────
    _c("fiokla", "Fiokla Zimina", "la voisine de Pavel Tkachenko", "devant le baraquement n° 3. "
       "Elle fait sa lessive : deux seaux, une corde.",
       ["<b>Le 26 avril, avant six heures</b> : Pavel, deux valises, deux manteaux l'un sur l'autre.",
        "<b>Il partait vers la gare.</b> Et il lui a dit bonjour."],
       phrase="« Il m'a dit bonjour. D'habitude, il ne dit pas bonjour. »",
       piege="<b>Personne ne lui a rien demandé avant eux.</b> La police n'est jamais venue au "
             "baraquement.",
       histoire=[
        "Je suis vieille, je suis petite, j'ai mon foulard. Je fais ma lessive devant l'entrée, un "
        "seau pour le savon, un seau pour rincer. J'en ai pour une bonne heure : je suis là quand "
        "vous arrivez, et encore là quand vous ressortez.",
        "L'eau, je vais la chercher à cinq heures, avant la file.",
        "Il y a une semaine, un mardi, le monsieur d'à côté était dans le couloir. Deux valises. Et deux manteaux, "
        "l'un sur l'autre ! Il transpirait déjà. Il m'a dit bonjour. D'habitude, il ne dit pas "
        "bonjour.",
        "Il est parti du côté de la gare. Je n'ai rien dit à personne. Personne ne m'a rien "
        "demandé."],
       cache=["<b>Il lui a donné sa carte de repas.</b> Elle s'en sert, et c'est interdit. S'ils la "
              "rassurent, elle la montre. <b>Un homme qui compte revenir ne donne pas sa carte.</b>"],
       elle=True),

    _c("brandt", "Walter Brandt", "architecte, il vient de Berlin",
       "le bureau d'études, à sa table. Il ne baisse pas la voix.",
       ["<b>Contre Igor</b> : les contrôles, la nuit au poste, les fouilles à Berezki, Messelier "
        "rudoyé.",
        "<b>S'ils lui demandent de l'écrire</b>, il l'écrit et il signe. Deux collègues aussi.",
        "<b>L'Américain</b> : Peterson, il travaille sur le barrage de l'Oural. Il est à Moscou, à "
        "l'hôtel Métropole."],
       phrase="« Vous voulez que je l'écrive ? Donnez-moi une feuille. »",
       piege="<b>C'est une des rares personnes qui signent contre Igor.</b> S'ils ne lui parlent que "
             "de Pavel, il en vient tout seul aux contrôles, une fois.",
       histoire=[
        "Je suis grand, je suis blond, et mon passeport est pendu à mon cou, avec une ficelle. Ça "
        "vous fait rire ? Un soir, je l'avais oublié. J'ai passé la nuit au poste.",
        "Votre camarade Pavlenko voit des espions partout. Il nous contrôle dans la rue. À Berezki, "
        "il fouille les maisons, il interroge les femmes. Et il y habite, en plus ! Messelier, le "
        "Français, il l'a tellement bousculé qu'il est rentré à Paris.",
        "Pavel ? Un bon urbaniste. Réservé. Anxieux. Ces dernières semaines, il sursautait quand la "
        "porte s'ouvrait.",
        "Vous voulez que je l'écrive ? Donnez-moi une feuille. Mon contrat finit en juin, je rentre "
        "à Berlin. Eux, là, ils restent. Alors ils se taisent."],
       cache=["Rien. <b>Il peut partir, et c'est pour ça qu'il parle.</b>"]),

    _c("may", "Ernst May", "l'architecte du bureau d'études",
       "son bureau, des plans partout — <b>il reçoit volontiers</b>",
       ["Le portrait de Pavel Tkachenko : intelligent, compétent, réservé et anxieux.",
        "<b>Et un détail qu'il ne mesure pas</b> : « Je l'ai engagé moi-même, pour ses travaux "
        "à Petrograd » — il dit <b>« pour le gouvernement tsariste »</b> sans y penser."],
       piege="<b>Il livre une pièce à charge en croyant faire un éloge.</b> Avoir travaillé "
             "pour le gouvernement tsariste, en 1932, c'est un dossier — et un étranger ne "
             "mesure pas ce que ça pèse.",
       histoire=[
        "J'ai la quarantaine, le front haut, et de l'encre jusque sur les manchettes. Venez, venez "
        "voir la maquette ! Ici, les écoles. Là, le parc. Tout le monde aura le soleil dans sa "
        "chambre.",
        "La boue ? Oui, dehors, il y a de la boue. C'est provisoire.",
        "Pavel... Un homme intelligent, très compétent. Réservé, anxieux. Je l'ai engagé moi-même, "
        "pour ses travaux à Petrograd, pour le gouvernement du tsar. De très beaux travaux !",
        "Le 26, sa table était vide. J'ai prévenu l'administration le soir même. Il ne m'avait rien "
        "dit. Je suis inquiet. Qui va finir ses plans ?"],
       cache=["Rien, et c'est le danger. <b>Il ne voit pas qu'il vient d'accuser Pavel.</b>"],
       q=[{"q": "Qu'est-ce qu'Ernst May livre sans s'en rendre compte ?",
           "choix": ["Que Pavel a travaillé pour le gouvernement tsariste",
                     "Que Pavel préparait sa fuite",
                     "Que Pavel était en contact avec l'étranger",
                     "Que Pavel détestait Igor"],
           "bonne": 0,
           "pourquoi": "Il le dit en faisant son éloge. <b>En 1932, c'est un dossier</b>, "
                       "et c'est aux joueurs de décider ce qu'ils en font.",
           "ou": "25-lieux-et-presences.md"}]),

    _c("kelley", "Matthew Kelley", "un étranger de Berezki",
       "chez lui, <b>et il a bu</b> — c'est son état par défaut. Son message arrive devant "
       "leur baraquement le soir, gratuitement ; aller le voir coûte le créneau.",
       ["<b>Il a vu la créature.</b> Il ne sait plus exactement où, sa description est floue — "
        "parce qu'il était ivre, <b>et parce que la chose n'a pas de forme stable</b>.",
        "Sur place, rien : le sol est meuble à cause du dégel, piétiné toute la journée."],
       piege="<b>C'est le seul témoignage exact de tout l'acte 1, et il est inutilisable.</b> "
             "Les étrangers disent « il boit, il a toujours bu » — et c'est vrai, et ça ne "
             "suffit pas. Garder ça pour l'acte 2 : quand ils auront vu, <b>c'est Kelley "
             "qu'ils se rappelleront</b>.",
       q=[{"q": "À quoi sert le témoignage de Matthew Kelley ?",
           "choix": ["À rien dans l'acte 1 — il servira à l'acte 2, de mémoire",
                     "À localiser la créature",
                     "À prouver que les étrangers mentent",
                     "À obtenir la substance noire"],
           "bonne": 0,
           "pourquoi": "<b>Le seul témoignage exact de l'acte 1, et personne ne peut le "
                       "croire.</b> Quand ils auront vu, c'est lui qu'ils se rappelleront.",
           "ou": "25-lieux-et-presences.md"}]),

    _c("akmaral", "Akmaral", "la très vieille femme du hangar zéro",
       "le hangar zéro, la nuit, avec une poignée de familles kazakhes et bachkires",
       ["Respectée, héritière de savoirs ancestraux. <b>Du tengrisme — un chamanisme "
        "turco-mongol.</b>",
        "<b>Il n'y a rien de surnaturel</b> : des rituels qui paraîtront étranges à des Russes "
        "élevés dans la modernité."],
       piege="<b>Elle et ses familles sont la réponse facile</b> au moment de rédiger le "
             "rapport, et elle est à portée de main. Ne jamais le proposer. "
             "Ne jamais l'empêcher."),

    _c("survivants", "Akim Korolyoff et Dmitri Volkoff", "deux survivants de l'acte 2",
       "sous terre. <b>Akim</b> au fond du puits, jambe cassée, fou de douleur, mutique de "
       "longues minutes. <b>Dmitri</b>, le frère de Kassym, dans la troisième strate.",
       ["Akim remonte seul au petit matin du 9 mai <b>s'ils ne sont pas descendus</b>.",
        "Dmitri est <b>vivant, fou, et connecté aux créatures</b>. <b>Si on laisse la larve "
        "faire</b>, il meurt en une dizaine de secondes."]),
]

# ══════════════════════════════════════════════════════════════════
#  2. Les pistes — la version d'Igor, la vérité, la bascule
# ══════════════════════════════════════════════════════════════════


def _p(id, nom, dossier, igor, verite, bascule, coupable, faux, questions, recit=None,
       dessin=None):
    """Une piste a toujours la même forme, et c'est voulu : on révise un
    triplet — ce qu'on dit, ce qui est, ce qui fait passer de l'un à l'autre."""
    return {"id": id, "nom": nom, "role": dossier,
            "lieuLabel": "Ce qu'Igor en dit", "lieu": igor,
            "sait": ["<b>La vérité.</b> " + verite, "<b>La bascule.</b> " + bascule,
                     "<b>Qui.</b> " + coupable],
            "cache": faux, "questions": questions, **({"recit": recit} if recit else {}),
            **({"dessin": dessin} if dessin else {})}


PISTES = [
    _p("deserteur", "Le déserteur", "1932-07/DIS — Pavel Tkachenko",
       "Espionnage au profit d'une puissance étrangère. Il travaillait sous les ordres d'un "
       "Allemand, il a été éliminé ou contraint de fuir. Ses hommes sondent les lacs.",
       "Pavel est <b>en fuite, et encore sur le territoire</b>. Il veut passer en Turquie, par la "
       "mer Caspienne. Première étape : Tcheliabinsk, en train.",
       "La fouille de sa chambre : <b>tous ses vêtements manquent, le matériel de dessinateur "
       "est resté</b>. Un homme enlevé ne fait pas sa valise. Et le rapport le disait déjà — "
       "il a brûlé des papiers trois jours avant.",
       "Personne. Il n'y a pas de coupable, il y a un dilemme : le dénoncer ou noyer le poisson.",
       ["Le cadavre à retrouver : théorie qu'Igor a inventée seul.",
        "<b>Peterson, l'Américain du train</b> : une coïncidence. Il allait à Moscou pour le "
        "barrage.",
        "Les deux portraits contradictoires de Pavel — <b>ce n'est pas une contradiction à "
        "résoudre, personne ne ment</b>.",
        "Le dossier est sacrifiable. <b>Le lieu ne l'est pas</b> : au bureau d'études, "
        "les étrangers témoignent par écrit contre Igor."],
       [{"q": "Qu'est-ce qui prouve en dix secondes que Tkachenko n'a pas été enlevé ?",
         "choix": ["Ses vêtements ont disparu, son matériel de travail est resté",
                   "Son passeport a été retrouvé à la frontière",
                   "Sa chambre a été fouillée avant la police",
                   "Il a laissé une lettre"],
         "bonne": 0,
         "pourquoi": "<b>Un homme enlevé ne fait pas sa valise.</b> Igor cherche un cadavre, "
                     "la chambre répond à la question que la police n'a jamais posée.",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Ce dossier est jugé sacrifiable. Qu'est-ce qui ne l'est pas ?",
         "choix": ["Le bureau d'études, seul endroit où on témoigne par écrit contre Igor",
                   "L'autopsie, qu'il faut demander",
                   "La fouille de la chambre", "Le sondage des lacs"],
         "bonne": 0,
         "pourquoi": "Les architectes étrangers <b>signent</b> — les infirmières refusent, "
                     "les agents se taisent, les ouvriers ont peur.",
         "ou": "25-lieux-et-presences.md"}],
       recit=[
        "Pavel Tkachenko est urbaniste. Il a servi du temps du tsar, sa famille est déportée, "
        "la Guépéou le surveille. Depuis août, il dessine la ville sous les ordres de May, un "
        "Allemand.",
        "En avril, il devient nerveux. Trois jours avant de partir, il brûle des papiers dans "
        "le poêle de la salle commune. Un collègue le voit, et trouve ça anodin.",
        "Le 26 avril, avant six heures, il fait son lit, il met deux manteaux l'un sur l'autre, et "
        "il part vers la gare avec deux valises. Fiokla, sa voisine, le voit. Il laisse son matériel "
        "de dessin et ses plans.",
        "Dans le train, un Américain, Peterson, lui porte une valise. Pavel lui dit qu'il va "
        "enterrer sa tante. Il descend à Tcheliabinsk. <b>Sa tante est déportée depuis des mois.</b>",
        "May signale son absence le soir même. La police ne l'apprend que le 29. Igor imagine "
        "un espion éliminé : ses hommes sondent les lacs. <b>Il cherche un cadavre. Pavel est "
        "vivant, en fuite, encore sur le territoire.</b>",
        "S'ils le disent à Igor, il s'attribue tout : « Contraint de fuir. Je l'avais écrit, "
        "camarades. » Il fait arrêter les sondages, et il téléphone à Tcheliabinsk. Pavel "
        "est arrêté et condamné. S'ils se taisent, il gagne du temps, et on pourra le leur "
        "reprocher."]),

    _p("noye", "Le noyé", "1932-05/DEC — Venyamin Kurbanoff · CLASSÉ",
       "Accident : chute le long d'une berge escarpée, effondrement de la rive, choc et noyade. "
       "Classé en deux jours, sur une demi-page.",
       "<b>Une larve l'a pris par la jambe</b>, par curiosité, et l'a traîné dans l'eau. Ni chute, "
       "ni berge effondrée : il s'est noyé là où il avait pied. Les PJ ne le comprendront que "
       "plus tard.",
       "<b>La police et le médecin se contredisent.</b> Igor dit : la rive est tombée, et un choc à "
       "la tête. Au lac, <b>la rive n'a pas bougé</b>. Au dispensaire, <b>le rapport ne "
       "parle pas de la tête</b> ; si on le lui demande, le médecin répond qu'il n'y avait rien. Et il a noté <b>une marque au "
       "mollet, comme une très grosse corde</b>, que personne ne commente.",
       "Aucun coupable humain. Acquis sur place : la rive n'est pas tombée, et l'eau n'est pas "
       "profonde.",
       ["La strangulation : <b>interdite</b>. C'est la mort de Zina Krylova, dans un autre "
        "dossier. Un joueur qui la lit ici part dans une direction que rien ne soutient.",
        "Le choc à la tête : Igor en parle, <b>le rapport du médecin n'en parle pas</b>.",
        "L'assassinat politique : la police a interrogé des suspects, et il n'y a rien à en tirer.",
        "Les ouvriers de la station n'ont rien vu, et c'est vrai."],
       [{"q": "Qu'est-ce qui fait tomber l'explication d'Igor, sur place ?",
         "choix": ["La berge n'a aucune trace d'effondrement récent",
                   "Un témoin a vu quelqu'un le pousser",
                   "L'heure du décès ne colle pas",
                   "Il ne savait pas nager"],
         "bonne": 0,
         "pourquoi": "Elle est abrupte sur tout le pourtour et <b>stabilisée</b>. "
                     "Et le rapport le disait déjà : « l'eau n'y est pas profonde — "
                     "un homme adulte y a pied ».",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Quel détail du rapport médico-légal n'est commenté par personne ?",
         "choix": ["Une marque au mollet, comme une grosse corde enroulée",
                   "L'absence d'eau dans les poumons",
                   "Une fracture du crâne", "Des traces de lutte sous les ongles"],
         "bonne": 0,
         "pourquoi": "Le rapport de police la range dans les lésions « compatibles avec une "
                     "chute ». <b>C'est le document le plus important du dispensaire pour ce "
                     "dossier.</b>",
         "ou": "25-lieux-et-presences.md"}],
       recit=[
        "Venyamin Kurbanoff est un cadre du Parti. Il habite Berezki et travaille pour le "
        "Directeur. On le craint plus qu'on ne le respecte.",
        "Le 29 avril, en début d'après-midi, il fait sa tournée, seul, au bord du lac "
        "artificiel. On l'attend à deux heures à la station de pompage. Dans l'eau, il voit une "
        "forme qui bouge. Il descend la rive pour regarder.",
        "<b>C'est une larve. Elle le prend par la jambe et elle l'emporte.</b> Elle le traîne sur "
        "les cailloux du fond : les mains et le visage écorchés, les vêtements lacérés, une "
        "marque au mollet droit, comme une très grosse corde. Il se débat, il se noie. Elle le "
        "laisse.",
        "À la station, personne ne va le chercher. Le soir, Loukine et un camarade rentrent par "
        "la rive, et ils trouvent le corps. L'eau, là, arrive à la ceinture.",
        "Le lendemain, la police leur pose trois questions. Le médecin note la marque au "
        "mollet. Il n'écrit rien sur la tête : il n'y a pas de coup. Le 1er mai, Igor classe quand même : la rive s'est effondrée, un choc, une noyade. "
        "<b>La rive n'a pas bougé.</b>"]),

    _p("machine", "La machine", "1932-04/SAB — explosion du 16 avril · CLASSÉ",
       "Accident technique : du limon venu du fleuve dans les conduites de refroidissement. "
       "Deux ingénieurs inculpés de négligence, au bloc 27, en attente de jugement.",
       "Ni limon ni branche : <b>les grilles de filtrage sont intactes et en place</b>. "
       "Sur le site, des résidus organiques projetés en tous sens — <b>les mêmes que sur le corps "
       "du pêcheur et dans le tuyau de l'empoisonnement</b>.",
       "L'explication officielle est <b>matériellement impossible</b>, et il n'en reste aucune "
       "autre tant qu'on n'a pas décrit les résidus aux ingénieurs. Appui : les ouvriers ont "
       "entendu des <b>bruits suraigus, comme un animal qui "
       "souffre</b>, quelques secondes avant — les ingénieurs parlent de métal sous pression, "
       "sans les avoir entendus eux-mêmes.",
       "Aucun coupable humain. Sorokin et Malysheff sont innocents de la cause.",
       ["Le limon aggloméré autour d'une branche : écarté par les grilles.",
        "Les ingénieurs <b>ne sont pas incompétents</b> : ils ont tort faute d'une donnée.",
        "Le soupçon de sabotage initial — à ne pas confondre avec le dossier 1932-09/SAB."],
       [{"q": "Pourquoi l'explication officielle de l'explosion est-elle impossible ?",
         "choix": ["Les grilles de filtrage sont intactes et en place",
                   "Le limon ne peut pas obstruer ces conduites",
                   "La pression relevée était trop basse",
                   "L'entretien avait été fait la veille"],
         "bonne": 0,
         "pourquoi": "Rien de la taille d'une branche n'a pu les franchir. <b>Une vérification "
                     "le confirme</b> — et il n'en reste aucune tant qu'ils n'ont pas parlé des "
                     "résidus aux ingénieurs.",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Quel élément relie la machine, le pêcheur et l'empoisonnement ?",
         "choix": ["Les mêmes résidus organiques",
                   "Les mêmes témoins", "La même date", "Le même agent instructeur"],
         "bonne": 0,
         "pourquoi": "Nesteroff confirme leur identité si on les lui montre — "
                     "et il dit sans détour qu'il est <b>incapable de les identifier</b>.",
         "ou": "25-lieux-et-presences.md"}],
       recit=[
        "Le 16 avril au matin, à la fonderie, une larve est emportée par le courant dans le "
        "circuit de refroidissement. Elle est ébouillantée. Elle se coince dans un coude.",
        "Les ouvriers entendent des bruits suraigus, comme une bête qui souffre. Quelques "
        "secondes après, le tuyau éclate, <b>de l'intérieur</b>. Des restes gris et collants "
        "partent partout, jusque sur le dessus des poutres. Personne n'est blessé.",
        "Le lendemain, les deux ingénieurs, Sorokin et Malysheff, vont voir les grilles. Le soir, on "
        "les arrête : on pense à un sabotage. La police ne va jamais sur place. Puis on "
        "trouve plus simple : du limon a bouché le tuyau, ils ont mal entretenu les filtres.",
        "Or les grilles sont intactes, et leurs mailles font un centimètre. Aucune branche "
        "n'a pu passer. <b>Les deux hommes attendent leur jugement au bloc 27 pour une faute "
        "qu'ils n'ont pas commise.</b>"]),

    _p("empoisonnement", "L'empoisonnement", "1932-08/EMP — ouvert",
       "« Constitutions faibles, rien de plus. » Contamination naturelle, on attend les analyses. "
       "Et c'est un mal pour un bien : la nature trie le bon grain de l'ivraie.",
       "<b>Une larve s'est infiltrée dans une conduite d'eau potable</b> desservant le secteur 4 "
       "et y a laissé des résidus. Elle est partie, l'eau analysée est propre, "
       "<b>mais les résidus sont toujours dans le tuyau</b>.",
       "Double. Le rapport <b>démolit sa propre conclusion</b> : les victimes mangent aux "
       "réfectoires B, C et D — trois cantines. Et la colonne qui manque est l'affectation : "
       "<b>la bonne question est « où travaillent-elles », pas « où mangent-elles »</b>.",
       "La larve. Aucun coupable humain. Action utile sans résoudre : <b>faire condamner "
       "le robinet</b> — gratuit, et ça arrête les nouveaux cas.",
       ["La contamination alimentaire, portée par Nesteroff — <b>son raisonnement est juste</b>, "
        "il lui manque une donnée. Ne jamais le jouer en incompétent.",
        "« La maladie frappe surtout les cadres » : <b>on a lu le document correctement et "
        "on s'est trompé</b>.",
        "Des gens ont bu la même eau sans être malades — ça ressemble à un argument pour Igor, "
        "et ça n'en est pas un : <b>dose plus faible, ou constitution plus "
        "robuste</b>."],
       [{"q": "Qu'est-ce qui démolit la conclusion du rapport d'empoisonnement ?",
         "choix": ["Les victimes mangent dans trois réfectoires différents",
                   "Le médecin a refusé de signer",
                   "Les dates ne concordent pas",
                   "Un témoin a vu quelqu'un près des cuisines"],
         "bonne": 0,
         "pourquoi": "Réfectoires B, C et D. <b>Si la cantine était en cause, elles mangeraient "
                     "au même endroit.</b> Le document se contredit tout seul.",
         "ou": "88-empoisonnement.md"},
        {"q": "Quelle colonne manque au tableau des victimes — et c'est voulu ?",
         "choix": ["Leur affectation de travail", "Leur fonction",
                   "Leur état", "Leur réfectoire habituel"],
         "bonne": 0,
         "pourquoi": "Elles travaillent toutes dans le <b>secteur 4</b>. "
                     "Ne jamais ajouter cette colonne au document : la question doit se poser.",
         "ou": "88-empoisonnement.md"},
        {"q": "L'analyse de l'eau du robinet ne donne rien. Pourquoi ?",
         "choix": ["La larve est partie, les résidus sont sur les parois du tuyau",
                   "L'analyse a été truquée",
                   "Ce n'est pas le bon robinet",
                   "Le laboratoire n'a pas le matériel"],
         "bonne": 0,
         "pourquoi": "<b>Condamner le robinet, c'est le déposer</b> : le dépôt est dans le "
                     "filetage. Personne n'a à demander d'ouvrir la conduite.",
         "ou": "88-empoisonnement.md"}],
       recit=[
        "Une larve entre dans une conduite d'eau potable, au secteur 4. Elle repart. Elle "
        "laisse un dépôt gris dans le tuyau, et le dépôt passe dans l'eau, lentement.",
        "Les gens boivent au robinet, au travail. Ils tombent malades un jour plus tard. "
        "Personne ne pense à l'eau de la veille.",
        "Le rapport compte sept malades, des cadres surtout. Trois sont morts, deux sont dans "
        "le coma. Cinq autres, des ouvriers et un koulak, ne sont pas comptés : on n'a pas "
        "vérifié.",
        "Nesteroff cherche dans la nourriture. Il raisonne bien, mais les malades mangent "
        "dans trois réfectoires différents. <b>Ce qu'ils ont en commun, c'est l'endroit où "
        "ils travaillent.</b>",
        "Le robinet coule toujours. Le faire condamner suffit à arrêter les nouveaux cas."]),

    _p("sabotages", "Les sabotages", "1932-09/SAB — ouvert, instruit par Igor lui-même",
       "Au briefing : « Des maladresses qu'on habille du mot sabotage. Il n'y a pas de saboteurs "
       "ici. » Son rapport, lui, évoque un saboteur extérieur, dont la présence reste à établir. "
       "Aucun suspect identifié ni interrogé. Les pièces n'ont pas été examinées.",
       "<b>Larissa Kazakova</b>, suivi administratif des convois. Trois morts dans sa famille — "
       "mari, fille de 5 ans, fils de 3 ans. Elle frappe <b>la nuit qui précède un convoi "
       "important</b>, et le registre dit lesquels.",
       "<b>La feuille de pointage du 27 avril ne vaut rien.</b> Elle met les neuf à leur poste "
       "à six heures ; <b>Anna Vasyukova reconnaît qu'elle n'a pas fait le tour</b> : le "
       "mercredi, elle va chercher du pain. <b>Plotnikova a vu Larissa aux écuries avant six "
       "heures, les mains noires.</b> Larissa a une explication, et elle tient : c'est une "
       "raison de la confronter, pas une preuve.",
       "Larissa Kazakova. Prise, elle avoue sans regret — sauf celui de n'avoir pas eu le temps.",
       ["<b>Timur Bakhytov, le suspect évident, est innocent.</b> Une table qui cherche un "
        "mécontent le trouve en dix minutes et perd un créneau.",
        "Le saboteur extérieur : thèse de Moskalev et du rapport d'Igor, aucun fait derrière.",
        "<b>Le mobile ne suffit pas.</b> La douleur de Larissa ne la désigne pas — sinon "
        "l'enquête se résout par « cherchez qui a le plus souffert ».",
        "Deux homonymies à tenir : Moskalev ≠ Novikoff, et Larissa Kazakova ≠ Maxim Kazakoff."],
       [{"q": "Quel raisonnement fait passer de « trois accidents bizarres » à « un saboteur » ?",
         "choix": ["Les méthodes diffèrent toutes, l'objectif est toujours le même",
                   "Les incidents tombent toujours un mercredi",
                   "Les pièces portent les mêmes marques d'outil",
                   "Faddei soupçonne quelqu'un de son équipe"],
         "bonne": 0,
         "pourquoi": "Un moyeu, un harnais, un rail — <b>rien en commun, sauf la "
                     "conséquence</b> : "
                     "interrompre le transport du minerai.",
         "ou": "80-sabotages.md"},
        {"q": "Sans la prendre sur le fait et sans fouille, qu'est-ce qui mène à Larissa ?",
         "choix": ["La feuille de pointage du 27 avril, qui ne vaut rien",
                   "Les aveux d'un complice",
                   "Une empreinte sur le rail déformé",
                   "Le rapport de police d'Igor"],
         "bonne": 0,
         "pourquoi": "<b>On ne prend jamais Larissa en défaut. On prend le document en "
                     "défaut.</b> "
                     "Anna n'a pas fait le tour, et Plotnikova a vu Larissa aux écuries, "
                     "les mains noires.",
         "ou": "85-secteur-transport.md"},
        {"q": "Comment prédire la nuit où elle frappera ?",
         "choix": ["Croiser le registre : elle vise les convois lourds",
                   "Elle frappe toutes les six nuits",
                   "Elle suit les nuits sans lune",
                   "C'est impossible, il faut veiller au hasard"],
         "bonne": 0,
         "pourquoi": "Quatre des cinq convois lourds ont été frappés. Des joueurs qui ont lu le "
                     "registre <b>prédisent la bonne nuit</b> ; les autres tirent au sort.",
         "ou": "86-carnet-faddei.md"}],
       recit=[
        "En septembre, Larissa Kazakova perd son mari, tombé du haut fourneau. En février, sa "
        "fille de cinq ans. En mars, son fils de trois ans. Elle reste à son poste, calme. "
        "Personne ne s'inquiète d'elle.",
        "En avril, elle se met à arrêter les convois. C'est elle qui suit le registre : elle "
        "sait lesquels comptent. La nuit, le hangar est désert. Elle lime un moyeu. Elle tranche "
        "une lanière. Elle scie un axe. Puis elle pousse un rail, sur la voie. À vide, tout "
        "tient. En charge, ça casse.",
        "Faddei garde les quatre pièces. Il écrit deux fois au palais. Ses lettres n'arrivent à "
        "la police que le 29 avril. Igor ouvre un dossier, et le laisse.",
        "Le 27 avril, avant six heures, après le rail, Larissa passe à l'écurie. Elle a les "
        "mains noires. Plotnikova lui donne un chiffon. Pendant ce temps, Anna est partie "
        "chercher du pain. En rentrant, elle coche les neuf noms de mémoire. <b>La feuille dit "
        "donc que Larissa était à son poste. C'est faux.</b>",
        "Larissa n'a pas fini. Elle cherche des explosifs, pour le palais.",
        "Les prochains convois lourds partent le 6 au matin, puis le 9. Elle vient donc dans la "
        "nuit du 5 au 6, ou du 8 au 9, vers trois heures. Pas de lanterne, un manteau d'homme trop "
        "grand. Elle passe devant l'écurie, puis à côté des traverses. Elle lève la barre, elle "
        "entre, elle scie. <b>Prise la scie à la main, elle avoue tout.</b>",
        "Accusée sans preuve, elle reste calme et n'avoue rien. Et elle ne vient plus la nuit. Il "
        "faut alors fouiller ses affaires. La lime et la scie sont au premier endroit qu'ils "
        "fouillent : son casier, ou sa chambre. Elles y sont dès le premier jour. Là, elle avoue."]),

    _p("pecheur", "Le pêcheur", "aucun dossier — et c'est l'information",
       "Pas d'enquête. C'est un koulak : « quelqu'un qui passe ses nerfs sur un koulak est plutôt "
       "à ranger du côté des Amis de la Révolution. » Le corps sera enterré dans les 24 h.",
       "Piotr Karpenko, retrouvé au petit matin, <b>les membres dans des positions que les "
       "articulations ne permettent pas</b>. Os brisés, vertèbres désaxées — « on dirait que "
       "quelqu'un a joué avec ce corps comme avec une marionnette ».",
       "<b>Obtenir l'autopsie en insistant</b> — personne ne voulait la faire. Elle donne "
       "<b>aucune marque de contrainte</b> et <b>une asphyxie sans noyade</b>. Puis montrer les "
       "résidus à Nesteroff : ce sont les mêmes que sur les autres incidents.",
       "Non nommé. Même substance que la machine et l'empoisonnement.",
       ["La vase — conclusion rapide de Nesteroff, « un peu vite ».",
        "<b>La berge de l'Oural : il n'y a rien à trouver.</b> Le dossier du pêcheur est au "
        "dispensaire, pas là-bas.",
        "S'ils n'insistent pas, le corps part et ne revient pas. <b>Ne pas les relancer.</b>"],
       [{"q": "Pourquoi le dossier du pêcheur peut-il ne coûter aucun créneau ?",
         "choix": ["Son autopsie coûte zéro créneau si on est déjà au dispensaire",
                   "Igor donne le dossier spontanément",
                   "L'enquête se fait en une soirée",
                   "Un témoin raconte tout gratuitement"],
         "bonne": 0,
         "pourquoi": "<b>C'est le moyen le moins cher d'obtenir la substance</b> — à condition "
                     "d'insister pour l'autopsie, que personne ne voulait faire.",
         "ou": "90-creneaux.md"},
        {"q": "Qu'est-ce qui ferme toute explication humaine de sa mort ?",
         "choix": ["Aucune marque de contrainte, et une asphyxie sans noyade",
                   "L'absence de témoin", "L'heure du décès", "La position du corps sur la berge"],
         "bonne": 0,
         "pourquoi": "<b>On ne plie pas un homme sans laisser de traces aux points d'appui.</b> "
                     "Et il est asphyxié sans avoir ses poumons pleins d'eau.",
         "ou": "25-lieux-et-presences.md"}],
       recit=[
        "Piotr Karpenko est un koulak déporté, manutentionnaire dans un entrepôt. Un soir, on "
        "le voit partir pêcher, au bord de l'Oural.",
        "Il meurt le soir même. Au petit matin, on le retrouve sur la berge : un bras et les "
        "deux jambes brisés, les vertèbres désaxées, la terreur sur le visage. Aucune marque "
        "de contrainte. Il est mort étouffé, pas noyé.",
        "<b>Dans ses oreilles, sa bouche et ses narines, il y a le même dépôt gris que dans "
        "la machine et dans le tuyau du robinet.</b> Nesteroff a pris ça pour de la vase.",
        "Pour Igor, un koulak mort ne vaut pas une enquête. Le corps sera enterré dans les "
        "vingt-quatre heures. Si personne n'insiste pour l'autopsie, tout part avec lui."]),

    _p("culte", "Le culte", "aucun dossier — une soirée, jamais un créneau",
       "Rien. Des rumeurs d'habitants sur « des individus louches qui se déplacent la nuit » — "
       "et les gens précisent que ce ne sont pas les trafiquants. Le gardien de nuit du hangar "
       "est membre : la porte n'est jamais fermée, rien n'est jamais signalé.",
       "Une poignée de familles kazakhes et bachkires autour d'<b>Akmaral</b>, très vieille femme "
       "respectée. <b>Du tengrisme — un chamanisme turco-mongol.</b> Il n'y a rien de surnaturel.",
       "<b>Kassym doit être de la filature.</b> Lui seul peut les identifier pour ce qu'ils "
       "sont : "
       "ses parents ont fait appel à des chamans pour soigner des bêtes. S'il n'y est pas, la "
       "table repart avec un culte inquiétant sur les bras — <b>et c'est exactement ce que le "
       "scénario veut</b>.",
       "Personne. Aucun crime. Le danger est l'usage qu'on peut en faire : des boucs émissaires "
       "au moment de rédiger le rapport. <b>Ne jamais le proposer. Ne jamais l'empêcher.</b>",
       ["<b>Le culte entier est la fausse piste</b>, et elle est voulue : elle se referme en dix "
        "minutes."],
       [{"q": "Qui sont réellement les gens du hangar zéro ?",
         "choix": ["Des familles kazakhes et bachkires pratiquant le tengrisme",
                   "Un culte du Mythe", "Les trafiquants de matériel",
                   "Des ouvriers qui jouent aux cartes"],
         "bonne": 0,
         "pourquoi": "Un chamanisme turco-mongol, autour d'Akmaral. <b>Rien de surnaturel</b> — "
                     "des rituels qui paraîtront étranges à des Russes élevés dans la modernité.",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Qu'est-ce qui décide de la manière dont la table comprendra le culte ?",
         "choix": ["La présence ou non de Kassym pendant la filature",
                   "Un jet d'Érudition",
                   "Le nombre de fois qu'ils y retournent",
                   "Le moment de la soirée où ils arrivent"],
         "bonne": 0,
         "pourquoi": "Lui seul peut les identifier. <b>Sans lui, ils repartent avec un culte "
                     "inquiétant</b> — et des boucs émissaires tout trouvés pour le rapport.",
         "ou": "25-lieux-et-presences.md"}],
       recit=[
        "Quelques familles kazakhes et bachkires se retrouvent la nuit au hangar zéro, au "
        "milieu de machines neuves qui n'ont jamais servi. Akmaral, une très vieille femme "
        "respectée, est au centre. C'est du tengrisme, un chamanisme turco-mongol. <b>Il n'y "
        "a rien de surnaturel.</b>",
        "Le gardien de nuit est des leurs. La porte n'est jamais fermée, et rien n'est "
        "signalé. Les habitants parlent seulement d'individus louches qui se déplacent la "
        "nuit.",
        "Pour des Russes, ça a l'air inquiétant. Kassym, lui, reconnaît tout de suite : ses "
        "parents ont fait venir des chamans pour soigner leurs bêtes. <b>Sans lui, personne "
        "n'explique rien.</b>",
        "Ils n'ont commis aucun crime. Mais le jour du rapport, ce sont des coupables tout "
        "trouvés."]),

    _p("archives", "Les archives", "pas une affaire — un lieu-péage",
       "La procédure demande la signature du Directeur. « J'ai des agents compétents » — "
       "et il ne peut en citer aucun.",
       "<b>Deux dossiers entiers y dorment et n'existent pas avant d'y être allé</b> : les "
       "disparitions de matériel et le meurtre au Komsomol. Dix dossiers dorment dans les "
       "armoires pendant que toute la force d'Igor drague des flaques.",
       "Deux pièces manquent, <b>pour deux raisons opposées</b>. La page d'Oleg Belousoff a été "
       "<b>détruite par Igor</b> ; le rapport d'autopsie de Zina manque parce que "
       "<b>Vinogradoff ne l'a jamais lue</b>. L'incompétence a fait le travail de la "
       "dissimulation.",
       "Igor pour la page détruite. Personne pour l'autopsie.",
       ["Les deux premiers dossiers de l'année manquent à la numérotation — bagarres et larcins "
        "ont leur propre registre.",
        "<b>Ne pas attendre d'écrit de Belousoff</b> : il ne témoignera jamais par écrit."],
       [{"q": "Deux pièces manquent aux archives. Qu'est-ce qui les distingue ?",
         "choix": ["L'une a été détruite par Igor, l'autre n'a jamais été lue",
                   "Elles ont été détruites le même jour",
                   "L'une est au dispensaire, l'autre chez le Directeur",
                   "Les deux ont été volées"],
         "bonne": 0,
         "pourquoi": "La page d'Oleg : <b>malveillance</b>. L'autopsie de Zina : "
                     "<b>incompétence</b> — et elle fait le même travail.",
         "ou": "89-komsomol.md"},
        {"q": "En étalant la pile des sept dossiers, qu'est-ce qui trahit Igor sans un mot ?",
         "choix": ["Les quatre clos sont signés à leur date, les trois ouverts tous du 2 mai",
                   "Ils sont tous de la même écriture",
                   "Les numéros ne se suivent pas",
                   "Aucun ne porte de signature"],
         "bonne": 0,
         "pourquoi": "Il les a fait taper <b>la veille du briefing</b>, pour être remis. "
                     "Les dates le trahissent seules.",
         "ou": "70-rapports-imprimes.md"}]),

    _p("disparitions", "Les disparitions de matériel", "1932-03/ENT — CLASSÉ, deux pages",
       "« Erreurs de comptage lors des inventaires ou problèmes d'organisation imputables aux "
       "équipes. » Et en marge, de sa main : « Belousoff — voir avec Nikitina pour "
       "réaffectation. » La date de la mutation n'est pas au dossier.",
       "Un réseau de vol qui tient : <b>Zykov organise · Nikiforov exécute · Cheskov transporte · "
       "Orloff revend · Igor ferme les yeux</b> contre des livraisons chez lui, à Berezki. "
       "Pas de surnaturel : du vol ordinaire protégé par un chef de police.",
       "Trois entrées, chacune suffisante. <b>Par les papiers</b> : au tableau des "
       "affectations, un seul nom ne bouge jamais, Nikiforov. <b>Par les gens</b> : "
       "Zykov dit « c'est mon meilleur », Nikiforov dit « personne n'en veut » — on ne met pas "
       "son "
       "meilleur homme à la corvée pendant dix-huit mois. <b>Par la nuit</b> : le convoi du 6 "
       "mai, "
       "prélevé la nuit du 6 au 7.",
       "Zykov, Nikiforov, Cheskov, Orloff — et Igor. Orloff s'en sort toujours ; "
       "<b>ce que le dossier donne, c'est Igor</b>.",
       ["« Trop de temps a passé, ils sont tous partis » : piège explicite. "
        "<b>La rotation est l'indice, pas l'obstacle.</b>",
        "Vassili Petrov n'est pas une piste — mutation ordinaire, et un créneau perdu.",
        "Yelena Nikitina n'est pas coupable, et elle ne mettra jamais rien par écrit."],
       [{"q": "Dans une équipe où tout le monde tourne, qu'est-ce qui désigne les coupables ?",
         "choix": ["Deux hommes n'ont jamais bougé en dix-huit mois",
                   "Trois absences le même jour",
                   "Un ouvrier dénoncé par Gordeeva",
                   "Les signatures manquantes sur les bordereaux"],
         "bonne": 0,
         "pourquoi": "Et sur les cinq dates de plainte, <b>Nikiforov est le seul nom présent "
                     "à chaque fois</b>. Le recoupement que personne n'a fait, pas même Oleg.",
         "ou": "87-disparitions.md"},
        {"q": "Interrogés séparément, Zykov et Nikiforov se contredisent. Sur quoi ?",
         "choix": ["Le sens du poste : une faveur pour l'un, une corvée pour l'autre",
                   "La date du dernier convoi",
                   "Le nom de leur chef d'équipe",
                   "Le contenu des caisses"],
         "bonne": 0,
         "pourquoi": "« C'est mon meilleur » contre « personne n'en veut ». Plausibles "
                     "séparément, <b>elles s'annulent ensemble</b>. Nikiforov craque le premier.",
         "ou": "87-disparitions.md"},
        {"q": "Que change la découverte qu'une page a été retirée du dossier ?",
         "choix": ["On n'enquête plus sur un vol, on tient un chef de section",
                   "Le dossier devient inutilisable",
                   "Il faut la signature du Directeur",
                   "Belousoff accepte de témoigner par écrit"],
         "bonne": 0,
         "pourquoi": "C'est la bascule de <b>nature</b> du dossier. Et le tampon CLASSÉ affirme "
                     "une clôture sur un dossier dont une page a été arrachée.",
         "ou": "87-disparitions.md"}],
       recit=[
        "Depuis dix-huit mois, Zykov dirige l'équipe de la zone ouest. Il met toujours "
        "Nikiforov sur les premiers wagons. Nikiforov prélève. Cheskov emporte les caisses "
        "dans un réduit, derrière la gare. Orloff revend.",
        "Igor le sait. On le livre chez lui, à Berezki, et il ferme les yeux.",
        "De janvier à mars, trois responsables d'entrepôt déposent cinq plaintes. Oleg "
        "Belousoff enquête. Il comprend que le vol est organisé, et il demande deux choses : "
        "entendre Orloff, et voir le tableau des affectations.",
        "<b>Igor détruit cette page, classe le dossier six jours après, et Oleg est muté aux "
        "mines.</b> La liste des témoins s'arrête au nom d'Orloff.",
        "Le trafic continue. Le prochain convoi arrive le 6 mai."]),

    _p("komsomol", "Le meurtre au Komsomol", "1932-06/MRT — Zina Krylova · CLASSÉ",
       "Maxim Kazakoff est coupable : une photo de la victime, une mèche de cheveux et une "
       "cordelette tachée de sang chez lui. Jugé le 2 mai, départ au goulag le 9.",
       "<b>Grigori Novikoff</b>, 22 ans, komsomolets modèle, à la tête d'un groupe qui terrorise "
       "les plus faibles. Zina l'a surpris en pleine agression, a sauvé <b>Macha Fenenka</b>, "
       "et l'a prévenu qu'elle parlerait. Il a paniqué — <b>et il n'était pas seul</b>.",
       "<b>La copie de l'autopsie, au dispensaire</b> : la tenue simultanée des deux poignets est "
       "difficilement compatible avec une strangulation par un seul homme. "
       "<b>Maxim était seul, et il fallait être deux.</b>",
       "Grigori Novikoff, avec <b>Tolia Zaïtsev</b> qui tenait les poignets. Maxim est innocent.",
       ["La cordelette <b>ne prouve rien</b> : objet banal, n'importe qui a pu l'y mettre. "
        "La photo et la mèche sont vraies et innocentes — Maxim aimait bien Zina, qui le "
        "défendait contre les brimades.",
        "Avdotya Kuzmina : rivale imaginée <b>parce que c'était commode</b>. Quatre jours de "
        "détention pour rien.",
        "L'espionnage étranger : c'est là que partent les komsomoltsy si on les interroge "
        "<b>avant</b> Avdotya.",
        "<b>Vinogradoff n'est pas corrompu, il est satisfait</b> — et c'est pire."],
       [{"q": "Qu'est-ce qui prouve que Maxim Kazakoff n'a pas pu agir seul ?",
         "choix": ["L'autopsie : les deux poignets étaient tenus",
                   "Il a un alibi pour la soirée",
                   "La victime était plus forte que lui",
                   "Deux témoins l'ont vu ailleurs"],
         "bonne": 0,
         "pourquoi": "Le légiste l'écrit en réserve professionnelle. <b>La pièce est au "
                     "dispensaire, le dossier n'a que le renvoi.</b>",
         "ou": "89-komsomol.md"},
        {"q": "Comment les joueurs apprennent-ils que cette autopsie existe ?",
         "choix": ["Nesteroff râle, au deuxième passage, sans qu'on demande rien",
                   "Igor la mentionne au briefing",
                   "Vinogradoff finit par l'avouer",
                   "Avdotya Kuzmina en parle"],
         "bonne": 0,
         "pourquoi": "« J'ai rendu un rapport il y a un mois. Personne n'est venu le chercher. » "
                     "<b>Dit une fois, jamais répété.</b>",
         "ou": "89-komsomol.md"},
        {"q": "Sans quel témoin le détail du légiste reste-t-il sans débouché ?",
         "choix": ["Tolia Zaïtsev, le complice, séparé de Grigori",
                   "Macha Fenenka", "Avdotya Kuzmina", "Le médecin légiste lui-même"],
         "bonne": 0,
         "pourquoi": "Comme Nikiforov, <b>il casse une fois séparé de son chef — et il demande "
                     "ce qu'il risque</b>. C'est lui qui fait tomber Grigori.",
         "ou": "89-komsomol.md"},
        {"q": "Pourquoi les victimes de Grigori n'ont-elles jamais été crues ?",
         "choix": ["Son image de modèle suffisait à les discréditer",
                   "Elles n'ont jamais parlé",
                   "Les responsables étaient complices",
                   "Elles avaient peur de la police"],
         "bonne": 0,
         "pourquoi": "<b>La bascule n'est pas matérielle, elle est d'autorité</b> : "
                     "devant la Guépéou, l'image ne vaut plus rien.",
         "ou": "89-komsomol.md"}],
       recit=[
        "Grigori Novikoff a vingt-deux ans. C'est le komsomolets modèle. En cachette, avec sa "
        "bande, il terrorise les plus faibles. Un jour, il s'en prend à Macha Fenenka. Zina "
        "Krylova entre dans la salle, et il s'enfuit.",
        "Le lendemain, Zina vient le prévenir : elle va parler aux responsables. Elle a assez "
        "de crédit pour le détruire. Il panique.",
        "Dans la nuit du 4 au 5 avril, il l'attend à la sortie de son entraînement, sous la "
        "neige. Tolia Zaïtsev lui tient les poignets. Grigori l'étrangle avec une cordelette. "
        "<b>Ils étaient deux.</b>",
        "Puis il cache la cordelette chez Maxim Kazakoff, l'homme d'entretien, que Zina "
        "défendait. Maxim ne sait pas s'expliquer. Vinogradoff est satisfait de son enquête. "
        "Il n'a jamais lu l'autopsie.",
        "Maxim est jugé le 2 mai. Il part au goulag la semaine du 8. Tolia, lui, ne dort plus "
        "depuis un mois."],
       dessin="meurtre-komsomol"),

]


# ══════════════════════════════════════════════════════════════════
#  3. Les comptes
# ══════════════════════════════════════════════════════════════════

COMPTES = [
    {"id": "creneaux", "nom": "Les créneaux", "role": "huit pour dix pistes",
     "lieuLabel": "La règle", "lieu": "<b>Un lieu travaillé = une demi-journée.</b> Coût fixe, "
                                      "pas de négociation. Ils annoncent où ils vont, "
                                      "on coche une case. <b>Un lieu, pas une action, pas un "
                                      "dossier, pas un interlocuteur.</b>",
     "sait": ["Deux créneaux par jour. Le jour 1 part en arrivée et briefing : "
              "restent quatre jours pleins, soit <b>huit créneaux</b> — et dix pistes. "
              "<b>Neuf</b> s'ils vont directement chez Igor en arrivant.",
              "Deux personnes au même endroit coûtent un créneau. <b>Dix aussi.</b>",
              "<b>Quatre lieux portent plusieurs dossiers</b> : le dispensaire, les archives, "
              "le bloc 27, la gare.",
              "On prépare en dossiers, <b>on arbitre en lieux</b>."],
     "cache": ["<b>Quatre actions seulement coûtent plus d'un créneau</b> : Berezki (un créneau "
               "entier, rien d'autre) · les mines (idem) · les archives par la voie officielle "
               "(un créneau + une journée d'attente) · faire exhumer le noyé (un créneau, "
               "puis un second le lendemain). Tout le reste coûte un créneau et un seul.",
               "<b>Gratuit</b> : tous les trajets en ville · les trois soirées · le pêcheur "
               "si on est déjà au dispensaire · enquêter sur Igor (six sources) · "
               "le message de Kelley."],
     "questions": [
        {"q": "Combien de créneaux d'enquête pour combien de pistes ?",
         "choix": ["Huit créneaux, dix pistes", "Dix créneaux, dix pistes",
                   "Huit créneaux, huit pistes", "Douze créneaux, dix pistes"],
         "bonne": 0,
         "pourquoi": "Quatre jours pleins à deux demi-journées, plus une s'ils vont directement "
                     "chez Igor. "
                     "<b>C'est l'arbitrage central de l'acte 1</b>, et il sort tout seul "
                     "des chiffres.",
         "ou": "50-temporalite.md"},
        {"q": "Ils se séparent en deux groupes. Combien ça coûte ?",
         "choix": ["Deux lieux pour un seul créneau", "Deux créneaux",
                   "Un créneau et demi", "C'est interdit"],
         "bonne": 0,
         "pourquoi": "Le temps fictif ne double pas. <b>C'est le meilleur gain du jeu</b>, "
                     "et il se paie en sécurité et en compétences.",
         "ou": "50-temporalite.md"},
        {"q": "Ils retournent sur un lieu déjà visité. Combien ?",
         "choix": ["Un créneau plein", "Un demi-créneau", "Gratuit", "Deux créneaux"],
         "bonne": 0,
         "pourquoi": "Ils y retournent parce qu'ils ont une nouvelle question. <b>Ça se paie.</b>",
         "ou": "50-temporalite.md"},
        {"q": "Quels sont les quatre lieux qui portent plusieurs dossiers ?",
         "choix": ["Le dispensaire, les archives, le bloc 27, la gare",
                   "Les entrepôts, la gare, le Komsomol, les mines",
                   "Le palais, le bureau de police, le lac, le Komsomol",
                   "Le dispensaire, les entrepôts, les mines, le lac"],
         "bonne": 0,
         "pourquoi": "Un créneau y sert deux dossiers, <b>et quatre au dispensaire</b>.",
         "ou": "90-creneaux.md"},
        {"q": "Un créneau au dispensaire bien mené en vaut combien ?",
         "choix": ["Trois", "Deux", "Un", "Quatre"],
         "bonne": 0,
         "pourquoi": "C'est le meilleur rendement du scénario : quatre dossiers y passent, "
                     "plus deux lignes sur Igor et Akim.",
         "ou": "90-creneaux.md"},
        {"q": "Ils attendent une signature ou un corps. Que se passe-t-il ?",
         "choix": ["Le créneau est perdu, mais ils peuvent faire autre chose",
                   "Le créneau est gratuit",
                   "Ils sont bloqués sur place",
                   "Ça coûte deux créneaux"],
         "bonne": 0,
         "pourquoi": "<b>Ne pas les enfermer</b> : l'attente se mène ailleurs.",
         "ou": "50-temporalite.md"}]},

    {"id": "calendrier", "nom": "Le calendrier", "role": "du 26 avril au 20 mai",
     "lieuLabel": "Le cadre", "lieu": "Mandat de <b>trois semaines</b>, aller-retour compris. "
                                      "Sept jours de train dans chaque sens, sept jours sur "
                                      "place. Départ de Moscou le 26 avril au soir, échéance "
                                      "le 17 mai.",
     "sait": ["<b>3 mai</b> — arrivée le matin, briefing l'après-midi (en fin de matinée s'ils "
              "vont directement chez Igor), <b>l'effondrement le soir</b>.",
              "<b>4 au 7 mai</b> — deux créneaux par jour. Le 4, Kassym manque au rendez-vous, "
              "<b>sauf s'ils sont montés à la mine dans la nuit</b>. "
              "Le déblaiement court sur ces quatre jours.",
              "<b>7 mai au soir</b> — la galerie est rouverte. Aucun survivant de l'autre côté.",
              "<b>8 mai</b> — la descente. Dernier jour où elle ne coûte que trois jours "
              "de retard.",
              "<b>9 mai</b> — Maxim part pour le goulag. S'ils ne sont pas descendus, "
              "Akim remonte au petit matin.",
              "<b>10 mai au soir</b> — dernier départ possible pour tenir l'échéance."],
     "cache": ["<b>13 mai</b> — la sortie dans le lit de l'Oural. Une trentaine d'heures vécues, "
               "cinq jours facturés.",
               "<b>17 mai</b> — l'échéance. Ils n'y sont pas.",
               "<b>20 mai</b> — l'arrivée réelle. Trois jours de retard.",
               "<b>La feuille du temps n'annonce ni le 13 ni le 20</b> : les cinq jours "
               "volés ne doivent pas être prévisibles."],
     "questions": [
        {"q": "Combien de temps dure le déblaiement de la galerie ?",
         "choix": ["Quatre jours", "Deux jours", "Une semaine", "Six jours"],
         "bonne": 0,
         "pourquoi": "Du soir du 3 mai au soir du 7, ou du 6 s'ils obtiennent le bois. <b>C'est "
                     "lui qui fixe la longueur de "
                     "l'acte 1.</b>",
         "ou": "50-temporalite.md"},
        {"q": "Que tombe-t-il le soir même de leur arrivée ?",
         "choix": ["L'effondrement de la mine", "Le corps du pêcheur",
                   "La mort de Kurbanoff", "Le départ de Maxim"],
         "bonne": 0,
         "pourquoi": "Arrivée le matin, briefing l'après-midi, <b>effondrement le soir</b>. "
                     "Le jour 1 ne donne aucun créneau, ou un seul s'ils vont directement chez "
                     "Igor.",
         "ou": "50-temporalite.md"},
        {"q": "Qu'est-ce que la feuille du temps annonce de la suite ?",
         "choix": ["Rien : ni la descente, ni les cinq jours volés",
                   "La descente du 8 mai",
                   "Le déblaiement de la galerie",
                   "La sortie du 13 mai"],
         "bonne": 0,
         "pourquoi": "<b>Les cinq jours volés ne doivent pas être prévisibles.</b> "
                     "Les cases des 8 et 9 mai sont vides, comme les autres.",
         "ou": "50-temporalite.md · 30-scenes-introduction.md"},
        {"q": "Que se passe-t-il le 9 mai s'ils ne sont pas descendus ?",
         "choix": ["Akim Korolyoff remonte seul au petit matin",
                   "La galerie se referme",
                   "Le Directeur les convoque",
                   "Le train du retour part"],
         "bonne": 0,
         "pourquoi": "Et le même jour, Maxim Kazakoff part pour le goulag.",
         "ou": "50-temporalite.md"}]},

    {"id": "distances", "nom": "Les distances", "role": "ce qui se marche, ce qui se paie",
     "lieuLabel": "La règle", "lieu": "<b>Tous les trajets en ville sont gratuits.</b> "
                                      "Le lieu le plus éloigné est à dix-sept minutes de marche. "
                                      "Seuls les mines et Berezki se paient.",
     "sait": ["<b>Berezki</b> — 8 km, deux heures de marche dans chaque sens. "
              "Un créneau entier, et rien d'autre.",
              "<b>Les mines du mont Magnitnaïa</b> — 5 km, une heure et quart. Idem.",
              "La ville fait <b>2,3 km</b> de large."],
     "cache": ["Depuis le baraquement : le dispensaire à 3 min · la berge de l'Oural à 5 min · "
               "la Guépéou et le bloc 27 à 8 min · le Komsomol à 8 min · la yourte de Kassym "
               "à 10 min · le lac du noyé à 11 min · le bureau d'études, le hangar zéro et le "
               "palais à 15 min · <b>les entrepôts à 17 min</b>, le plus loin.",
               "Le Komsomol : <b>un seul créneau couvre les deux bâtiments</b>, "
               "séparés par vingt mètres."],
     "questions": [
        {"q": "Quels sont les deux seuls lieux dont le trajet coûte un créneau entier ?",
         "choix": ["Berezki et les mines", "Les entrepôts et la gare",
                   "Le palais et Berezki", "Les mines et le lac"],
         "bonne": 0,
         "pourquoi": "8 km et 5 km. <b>Tout le reste est en ville</b>, et le plus éloigné "
                     "est à dix-sept minutes.",
         "ou": "50-temporalite.md"}]},

    {"id": "acte2", "nom": "Sous terre", "role": "l'acte 2, ce qui se compte",
     "lieuLabel": "Le cadre", "lieu": "Trois à cinq heures de jeu, une quinzaine de scènes, "
                                      "<b>trois strates</b> — et <b>une bougie par strate</b>. "
                                      "Le changement de bougie est l'entracte.",
     "sait": ["<b>Un test de Torche à chaque nouvelle scène</b>, pour chaque joueur. Kassym ne "
              "jette pas.",
              "<b>Onze disparus</b>, plus deux morts dans l'effondrement lui-même. "
              "<b>Kassym perd six personnes</b> : père, oncle, mère, deux frères, sa sœur.",
              "<b>Trois retrouvés vivants</b> : Akim Korolyoff, jambe cassée et fou de douleur, "
              "Dmitri Volkoff, fou et connecté aux créatures, et Aksinia Volkova, la sœur de "
              "Kassym, en strate 2.",
              "<b>Trois jets d'horreur, et trois seulement</b> : la peinture, le corps "
              "d'Anatoli, le double temporel.",
              "Une trentaine d'heures vécues sous terre, <b>cinq jours en surface</b>."],
     "cache": ["La montre tient un jour et demi à remontage manuel, et <b>trois dérèglements "
               "sont prévus, un par strate</b>.",
               "Sur 1 ou 2, le dé de Torche baisse d'un cran, sans rien annoncer. <b>Son d4 "
               "épuisé, le joueur éteint sa frontale pour de bon.</b> La lampe du milieu, celle "
               "de Kassym, ne meurt qu'à la fin de la fuite."],
     "questions": [
        {"q": "Sous terre, quand jette-t-on le dé de Torche ?",
         "choix": ["À chaque nouvelle scène, tout le monde sauf Kassym",
                   "Chaque fois qu'on cherche quelque chose",
                   "Une fois par strate", "Toutes les heures de jeu"],
         "bonne": 0,
         "pourquoi": "Une scène, c'est un titre de la préparation. <b>Sous terre, aucun test "
                     "pour chercher</b> : ce qu'on éclaire se voit.",
         "ou": "100-acte2-cadrage.md"},
        {"q": "Combien de personnes Kassym perd-il dans l'acte 2 ?",
         "choix": ["Six", "Quatre", "Deux", "Onze"],
         "bonne": 0,
         "pourquoi": "Son père, son oncle, sa mère, deux frères et sa sœur. "
                     "Quatre sont parmi les onze disparus, <b>deux sont morts dans "
                     "l'effondrement lui-même</b>.",
         "ou": "100-acte2-cadrage.md"},
        {"q": "Combien de jets d'horreur dans tout l'acte 2 ?",
         "choix": ["Trois", "Un par strate, soit trois, plus les rencontres",
                   "Autant que de scènes marquantes", "Cinq"],
         "bonne": 0,
         "pourquoi": "<b>Trois, et trois seulement</b> : la peinture, le corps d'Anatoli, "
                     "le double temporel. Le budget d'horreur est fixé.",
         "ou": "100-acte2-cadrage.md"},
        {"q": "Que se passe-t-il quand le d4 de Torche d'un joueur est épuisé ?",
         "choix": ["Il éteint sa frontale pour de bon",
                   "La lampe du milieu s'éteint",
                   "Il recharge sa lampe avec le bidon",
                   "Le groupe change de strate"],
         "bonne": 0,
         "pourquoi": "<b>Chaque frontale est la lampe d'un personnage.</b> Le bidon ne recharge "
                     "rien, et la lampe du milieu, celle de Kassym, tient jusqu'à la fin de la "
                     "fuite.",
         "ou": "100-acte2-cadrage.md"}]},

    {"id": "epilogue", "nom": "Le retour", "role": "l'acte 3 et l'épilogue",
     "lieuLabel": "Le cadre", "lieu": "L'acte 3 dure <b>une heure, action 5/5</b>. "
                                      "L'épilogue en demande une autre — dont une heure de "
                                      "discussion entre joueurs.",
     "sait": ["Les larves les suivent : <b>ils ont une minute d'avance en moyenne</b>, et tout "
              "arrêt la réduit.",
              "S'ils courent tout droit : quatre étapes, et la dernière est "
              "<b>la mort du groupe entier</b>.",
              "<b>Quatre événements</b> : la rencontre, le labyrinthe, la vision, le gouffre.",
              "Le rapport se rend <b>en main propre, à Moscou, le 17 mai</b>. Le train du 13 au "
              "soir y arrive le 20.",
              "<b>Cinq dossiers</b> sur la table d'Igor au briefing — mais quatre seulement "
              "ont motivé le signalement : le cinquième, les sabotages, c'est Igor qui l'ajoute."],
     "cache": ["<b>Les deux monnaies de l'épilogue</b> : Larissa, qui ferme un dossier, "
               "et le dossier Igor issu des disparitions, qui fait tomber un homme.",
               "Les cinq jours volés <b>ne coûtent pas du temps d'enquête : ils coûtent le "
               "délai</b>. Il n'y a rien à faire contre."],
     "questions": [
        {"q": "Que leur a-t-on réellement commandé ?",
         "choix": ["Vérifier s'il y a sabotage et traîtrise, et juger le chef de la police",
                   "Résoudre les dix dossiers",
                   "Enquêter sur la disparition de Tkachenko",
                   "Faire un état des lieux du complexe"],
         "bonne": 0,
         "pourquoi": "Quatre incidents ont motivé le signalement, et <b>le cinquième dossier "
                     "est ajouté par Igor lui-même</b>. Les cinq autres, ils les découvrent "
                     "en route : rien ne les oblige.",
         "ou": "105-epilogue-rapport.md"},
        {"q": "Quelles sont les deux monnaies d'échange de l'épilogue ?",
         "choix": ["Larissa et le dossier contre Igor",
                   "Maxim Kazakoff et Grigori Novikoff",
                   "Les archives et le carnet de Faddei",
                   "Le culte et les étrangers"],
         "bonne": 0,
         "pourquoi": "L'une <b>ferme un dossier</b>, l'autre <b>fait tomber un homme</b>. "
                     "C'est ce qu'ils ont à poser sur la table.",
         "ou": "90-creneaux.md"},
        {"q": "S'ils courent tout droit vers la sortie, dans l'acte 3 ?",
         "choix": ["Coincés entre deux hordes : mort de tout le groupe",
                   "Ils sortent épuisés mais vivants",
                   "Ils perdent un personnage",
                   "Ils se perdent et doivent revenir"],
         "bonne": 0,
         "pourquoi": "Quatre étapes, et la quatrième ne pardonne pas. "
                     "Ils ont <b>une minute d'avance en moyenne</b> sur les larves, et tout "
                     "arrêt la réduit.",
         "ou": "104-acte3-fuite.md"}]},
]


# ══════════════════════════════════════════════════════════════════
#  3 bis. Les noms — l'appariement, et il se génère
# ══════════════════════════════════════════════════════════════════
#
#  **Rien ne s'écrit ici à la main.** Les questions se construisent à
#  partir des fiches de GENS : le nom et le rôle y sont déjà, et les
#  recopier serait se condamner à les désynchroniser.
#
#  **Les leurres viennent du même groupe.** Proposer « Isidor Nesteroff »
#  comme contremaître des convois n'apprend rien ; proposer Moskalev,
#  Udovenko et Bondarenko oblige à distinguer les neuf du transport entre
#  eux, ce qui est le vrai travail.
#
#  **Les deux sens.** Du rôle vers le nom *(« qui est le contremaître ? »)*
#  et du nom vers le rôle *(« Moskalev, c'est qui ? »)* — on retient mal
#  dans un seul sens.

import random as _rnd  # noqa: E402  — le tirage des leurres, à graine fixe
import re as _re  # noqa: E402
from pathlib import Path as _Path  # noqa: E402

GROUPES = [
    ("Dans le train", "pavel-ilitch zinaida-markovna",
     "<b>Zinaïda Markovna</b> compte les approvisionnements. <b>Zinaida Plotnikova</b>, au "
     "transport, s'occupe des chevaux. Et <b>Pavel Ilitch</b> n'est pas <b>Pavel Tkachenko</b>, "
     "le déserteur."),
    ("La nuit à la mine", "garde-mine rescape tarasov doroshenko palais-nuit",
     "<b>Tarasov</b> dirige, <b>Doroshenko</b> compte. Le médecin de l'esplanade, c'est "
     "<b>Nesteroff</b> : sa fiche est au dispensaire. <b>Kassym</b> est dans la foule : sa fiche "
     "est au Komsomol."),
    ("La police", "igor yelena oleg vinogradoff",
     "<b>Yelena Nikitina</b> n'a rien à voir avec <b>Faddei Nikitine</b>, du transport."),
    ("Le dispensaire", "nesteroff praskovia nadia",
     "<b>Praskovia</b> est l'ancienne : elle dit tout d'Igor, exprès. <b>Nadia</b> est la jeune : "
     "elle en dit trop, sans le vouloir."),
    ("Le secteur transport", "faddei larissa moskalev udovenko anna timur zinaida boris "
     "bondarenko",
     "<b>Grigori Moskalev</b> est le contremaître. <b>Grigori Novikoff</b>, au Komsomol, est "
     "le meurtrier — <b>deux Grigori, et l'un des deux tue</b>."),
    ("Le secteur 4", "rybakov mesure chimiste veuve",
     "<b>Arseni Rybakov</b> est le contremaître du secteur 4. <b>Grigori Moskalev</b> est celui "
     "des convois. Et <b>Kirill Zykov</b> est chef d'équipe aux entrepôts."),
    ("Le lac", "loukine", "Il est seul au lac. Le médecin, lui, est au dispensaire."),
    ("La machine et le bloc 27", "goloubev ingenieurs maxim",
     "<b>Goloubev</b> est à la halle, les trois autres sont en prison. Ils y sont tous les trois à "
     "tort."),
    ("Les entrepôts de l'ouest", "zykov nikiforov gordeeva",
     "<b>Zykov et Nikiforov sont les deux qui n'ont jamais changé de poste</b>. Au tableau des "
     "affectations, un seul nom ne bouge pas : Nikiforov. Gordeeva tient l'entrepôt n°7 et son "
     "carnet d'écarts."),
    ("Le Komsomol", "kassym grigori tolia macha avdotya sofia",
     "<b>Maxim Kazakoff</b> est le condamné innocent. <b>Larissa Kazakova</b>, au transport, "
     "est la vraie coupable des sabotages — <b>aucun lien entre eux</b>."),
    ("Autour du déserteur", "fiokla may brandt",
     "<b>May</b> montre la maquette, <b>Brandt</b> signe contre Igor. La voisine est au "
     "baraquement, les deux autres au bureau d'études."),
    ("Les autres", "orloff cheskov kelley akmaral survivants", ""),
]


def _court(role):
    """Le rôle sans son âge : « 16 ans, komsomolets » → « komsomolets ».

    L'âge est une information de fiche, pas un métier : le laisser
    rendrait la question « 16 ans, komsomolets — qui est-ce ? », qui se
    répond sans rien savoir.
    """
    return _re.sub(r"^\d+ ans, ", "", role)


def _zones():
    """Les PNJ rangés par zone, et les questions de noms de chaque zone."""
    par_id = {g["id"]: g for g in GENS}
    tirage = _rnd.Random(1932)
    zones = []
    for titre, ids, piege in GROUPES:
        membres = [par_id[i] for i in ids.split() if i in par_id]
        autres = [g for g in GENS if g not in membres]
        questions = []
        for m in membres:
            role = _court(m["role"])
            pool = [x for x in membres if x is not m] or autres
            leurres = tirage.sample(pool, min(3, len(pool)))
            while len(leurres) < 3:
                leurres.append(tirage.choice(autres))
            questions.append(
                {"q": f"{role[0].upper() + role[1:]} — qui est-ce ?",
                 "choix": [m["nom"]] + [x["nom"] for x in leurres],
                 "bonne": 0, "pourquoi": f"<b>{m['nom']}</b> — {role}.",
                 "ou": "section Les PNJ"})
            questions.append(
                {"q": f"{m['nom']}, c'est qui ?",
                 "choix": [role] + [_court(x["role"]) for x in leurres],
                 "bonne": 0, "pourquoi": f"<b>{m['nom']}</b> — {role}.",
                 "ou": "section Les PNJ"})
        zones.append(
            {"id": "n-" + titre.lower().split()[-1], "nom": titre, "piege": piege,
             "fiches": [m["id"] for m in membres], "questions": questions})
    ranges = [i for z in zones for i in z["fiches"]]
    assert sorted(ranges) == sorted(par_id), "un PNJ n'est dans aucune zone, ou dans deux"
    return zones


ZONES = _zones()


# ══════════════════════════════════════════════════════════════════
#  4 bis. Les lieux — l'unité d'arbitrage
# ══════════════════════════════════════════════════════════════════
#
#  **On prépare en dossiers, on arbitre en lieux.** C'est la règle de
#  `50-temporalite.md`, et elle décide de tout le tempo : un créneau se
#  paie pour un lieu, jamais pour un dossier, une action ou un
#  interlocuteur. D'où ce module, qui double celui des pistes.

LIEUX = [
    {"id": "baraquements", "nom": "Les baraquements", "role": "lieu 11 — leur base",
     "lieuLabel": "Le coût",
     "lieu": "<b>Jamais un créneau : ils y dorment.</b> Et c'est d'ici qu'on mesure toutes "
             "les distances.",
     "sait": ["<b>Dossiers : tous, et aucun.</b> C'est le point de départ de chaque "
              "demi-journée.",
              "<b>Le réfectoire</b> — un repas par jour, sur présentation de la carte. "
              "Leur carte permet de passer devant la file : <b>un petit choix social qui se "
              "repose chaque jour</b>.",
              "<b>La salle commune, le soir</b>, et c'est le cœur : la rumeur y circule plus "
              "vite qu'eux. Ce qu'ils ont demandé dans la journée, quelqu'un l'a répété ici."],
     "cache": ["Ce qui y arrive sans qu'ils fassent rien : <b>le message de Kelley</b> déposé "
               "devant leur porte · <b>Kassym qui ne vient pas</b>, au matin du jour 2, s'ils "
               "ne sont pas montés à la mine dans la nuit."],
     "questions": [
        {"q": "Combien coûte une soirée à la salle commune des baraquements ?",
         "choix": ["Rien : les trois soirées sont gratuites",
                   "Un créneau, comme tout lieu travaillé",
                   "Un demi-créneau", "Un créneau la première fois seulement"],
         "bonne": 0,
         "pourquoi": "<b>Ils y dorment.</b> Les soirées, les trajets en ville et le pêcheur "
                     "si on est déjà au dispensaire ne coûtent rien.",
         "ou": "90-creneaux.md · 25-lieux-et-presences.md"}]},

    {"id": "dispensaire", "nom": "Le dispensaire", "role": "trois minutes, le plus proche",
     "lieuLabel": "Le coût",
     "lieu": "<b>Un créneau — mais il porte quatre dossiers.</b> C'est le meilleur rapport "
             "de tout l'acte 1.",
     "voit": [
        "Un long baraquement, le seul du quartier qui ait l'électricité. Deux rangées de lits "
        "jusqu'au fond, et des gens par terre, entre les lits. Ça sent le désinfectant et le "
        "linge sale. Personne ne vient vous voir.",
        "Au fond, un rideau. À côté, une petite pièce : une table, une chaise, des registres. "
        "C'est le bureau de Nesteroff, et il n'y est jamais assis.",
        "Le 4 mai, le couloir est plein : ce sont les blessés de la mine. Tôt le matin, il est "
        "vide, et ça sent le désinfectant. <b>C'est le seul moment où Nesteroff s'assoit.</b>"],
     "cache": ["Derrière le rideau, à partir du deuxième passage : <b>le corps du pêcheur</b>.",
               "Dans le bureau : son relevé des sept, avec les dates, et la copie de l'autopsie "
               "de Zina."],
     "sait": ["<b>Dossiers : l'empoisonnement · le noyé · l'autopsie de Zina · le corps du "
              "pêcheur.</b> Plus Igor, par ce que les infirmières racontent de lui.",
              "<b>Isidor Nesteroff</b>, médecin-chef : il penche pour une contamination "
              "alimentaire, et il ne cache pas qu'il ne comprend pas ce qu'il voit.",
              "<b>À leur deuxième passage, le corps du pêcheur est sur une banquette</b>, sous "
              "leurs yeux. Dire « c'est "
              "un autre dossier, ça coûte un créneau » serait absurde."],
     "piege": "C'est <b>le</b> lieu qui justifie d'arbitrer en lieux et non en dossiers. "
              "Quatre pistes pour une demi-journée.",
     "questions": [
        {"q": "Combien de dossiers vivent au dispensaire ?",
         "choix": ["Quatre — l'empoisonnement, le noyé, l'autopsie de Zina, le pêcheur",
                   "Un seul : l'empoisonnement",
                   "Deux : l'empoisonnement et le noyé",
                   "Trois : l'empoisonnement, le noyé et le pêcheur"],
         "bonne": 0,
         "pourquoi": "<b>Quatre lieux portent plusieurs dossiers</b> : le dispensaire, les "
                     "archives, le bloc 27 et la gare. Le dispensaire est le plus chargé.",
         "ou": "25-lieux-et-presences.md · 90-creneaux.md"}]},

    {"id": "police", "nom": "Le bureau de police", "role": "en ville — chez Igor",
     "voit": [
        "Des barbelés, des miradors en bois. Des casernes, et derrière, de grandes tentes : les "
        "prisonniers. Au bout d'une cour de boue, un long baraquement en planches.",
        "Dedans, une grande salle, presque vide. Six tables, trois occupées. Des armoires de "
        "classement, et des portraits de Staline partout. Au fond, une porte ouverte : Igor "
        "parle fort.",
        "Dans un coin, une porte fermée par un cadenas. Une plaque : « Archives »."],
     "cache": ["<b>Derrière le cadenas</b>, un escalier descend au sous-sol. Deux dossiers y "
               "dorment : les disparitions de matériel, <b>avec une page retirée</b>, et le "
               "meurtre au Komsomol.",
               "<b>Pourquoi c'est vide :</b> Igor a envoyé ses hommes sonder les lacs et creuser "
               "la boue, à la recherche d'un cadavre. Ils ne trouveront rien."],
     "lieuLabel": "Le coût",
     "lieu": "Un créneau. <b>Les archives s'y trouvent, et elles ont leur propre prix</b> : "
             "par la voie officielle, un créneau <i>plus</i> une journée d'attente.",
     "sait": ["<b>Dossiers : les archives (deux dossiers y dorment) · Yelena Nikitina · "
              "Igor lui-même.</b>",
              "Un secteur à part, entouré de barbelés, des casernes à côté, et derrière "
              "<b>de grandes tentes où sont parqués les prisonniers de droit commun</b>."],
     "questions": [
        {"q": "Que coûte la consultation des archives par la voie officielle ?",
         "choix": ["Un créneau, plus une journée d'attente",
                   "Un créneau", "Rien, Igor donne tout", "Deux créneaux consécutifs"],
         "bonne": 0,
         "pourquoi": "C'est l'une des <b>quatre seules actions qui coûtent plus d'un "
                     "créneau</b>, avec Berezki, les mines et l'exhumation du noyé.",
         "ou": "90-creneaux.md"}]},

    {"id": "entrepots", "nom": "Les entrepôts de l'ouest", "role": "1,4 km — le plus loin en "
                                                                   "ville",
     "lieuLabel": "Le coût",
     "lieu": "Un créneau, et <b>dix-sept minutes de marche qui ne se paient pas</b> : aucun "
             "trajet en ville n'est facturé.",
     "sait": ["<b>Dossier : les disparitions de matériel.</b> Les sabotages se jouent dans la "
              "même zone, mais dans d'autres bâtiments : <b>un second créneau</b>, sauf s'ils "
              "se séparent.",
              "<b>Margarita Gordeeva</b> tient l'entrepôt n°7 et <b>ne propose jamais "
              "rien</b> : le tableau des affectations, il faut le lui demander.",
              "Le matin elle compte des bobines et répond entre deux chiffres ; "
              "<b>l'après-midi, assise, elle sort son carnet d'écarts sans qu'on insiste</b>."],
     "questions": [
        {"q": "Comment obtient-on le tableau des affectations de Gordeeva ?",
         "choix": ["Il faut le lui demander : elle ne propose jamais rien",
                   "Elle le sort spontanément dès qu'on parle des vols",
                   "Il est affiché au mur de l'entrepôt",
                   "Il faut passer par le palais administratif"],
         "bonne": 0,
         "pourquoi": "Elle a ce tableau parce qu'elle réclame du monde chaque semaine, <b>mais "
                     "elle ne le propose pas</b>. Le carnet d'écarts, l'après-midi, elle le "
                     "sort sans qu'on insiste.",
         "ou": "87-disparitions.md"}]},

    {"id": "bloc27", "nom": "Le bloc 27 — la prison", "role": "650 m, huit minutes",
     "lieuLabel": "Le coût",
     "lieu": "Une demi-journée, <b>deux dossiers</b> : les deux ingénieurs de la machine, et "
             "Maxim Kazakoff, le condamné du meurtre.",
     "voit": [
        "Un bâtiment bas, en brique. Des fenêtres trop petites, et trop hautes. Kassym s'arrête à "
        "cent mètres. Il n'entre pas.",
        "Un garde lit vos papiers trois fois. Dedans, ça sent l'urine froide et le désinfectant. On "
        "vous laisse debout dans un couloir, un quart d'heure, sans rien vous dire.",
        "Puis une pièce, une table, trois chaises. On amène les deux ingénieurs ensemble. Un garde "
        "ouvre la porte quand il a décidé que c'est fini.",
        "En sortant, une autre porte ouverte. Un homme jeune, assis par terre. Deux gardes rient à "
        "côté. Sur la porte, une ardoise : KAZAKOFF, M."],
     "cache": ["<b>Trois hommes, et les trois sont innocents</b> de ce qu'on leur reproche."],
     "sait": ["Leurs papiers suffisent. Personne ne demande l'accord d'Igor.",
              "<b>S'ils ne remarquent pas l'ardoise</b>, n'insiste pas."],
     "questions": [
        {"q": "Qui est enfermé au bloc 27 ?",
         "choix": ["Les deux ingénieurs de la machine, et Maxim Kazakoff",
                   "Larissa Kazakova", "Pavel Tkachenko, le déserteur",
                   "Les deux ingénieurs seulement"],
         "bonne": 0,
         "pourquoi": "Deux dossiers pour un créneau. Et les ingénieurs donnent la phrase qui "
                     "mène à la conduite d'eau.",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "chambre-pavel", "nom": "La chambre de Tkachenko", "role": "baraquement n° 3, trois minutes",
     "lieuLabel": "Le coût", "lieu": "Une demi-journée, la voisine et la gare comprises.",
     "voit": [
        "Une chambre comme la leur, en plus nue. Le lit est fait, au carré.",
        "Sur la table, des plans annotés, des règles, un compas, des crayons bien rangés.",
        "Contre le mur, une armoire. Elle est vide : plus un vêtement, plus une chaussette.",
        "Dans la salle commune, le poêle. C'est là qu'il a brûlé des papiers, trois jours avant."],
     "cache": ["<b>Un homme enlevé ne fait pas sa valise.</b> Il est parti tout seul.",
               "La police n'est jamais venue ici."],
     "sait": ["Les plans n'ont rien de secret. C'est son travail, et il l'a laissé.",
              "La chambre 4 : c'est écrit dans leur dossier, et Fiokla la leur dit.",
              "Fiokla, la voisine, fait sa lessive devant l'entrée."]},

    {"id": "bureau-etudes", "nom": "Le bureau d'études", "role": "en ville, quinze minutes",
     "lieuLabel": "Le coût", "lieu": "Une demi-journée, <b>pour deux dossiers</b> : le déserteur, et Igor.",
     "voit": [
        "Un bâtiment de béton, propre, au milieu de la boue. De grandes fenêtres. Pas de barbelés, "
        "pas de garde.",
        "Dedans, il fait chaud. Du parquet ciré, une odeur de crayon et d'encre. Des voix calmes, en "
        "trois langues.",
        "Des dizaines de tables à dessin. Au milieu, une maquette en bois clair : la ville qui "
        "n'existe pas.",
        "Au fond, une table sans personne. Autour, quatre Russes qui ne lèvent pas les yeux."],
     "cache": ["<b>Ici, on témoigne par écrit contre Igor.</b> Ne le dis jamais aux joueurs."],
     "sait": ["Il n'y a aucun portrait de Staline. Ne le fais pas remarquer.",
              "Les étrangers parlent, parce qu'ils peuvent partir. Les Russes se taisent."]},

    {"id": "lac", "nom": "Le lac artificiel", "role": "870 m, onze minutes",
     "lieuLabel": "Le coût", "lieu": "Une demi-journée, pour le dossier du noyé.",
     "voit": [
        "Une eau noire, sans un pli. Une rive droite, haute, en pierre et en remblai tassé, tout "
        "autour. Au bord, la station de pompage : un bâtiment bas, en béton fissuré, et deux gros "
        "tuyaux qui descendent dans l'eau.",
        "Au milieu du lac, deux barques. Six policiers plantent des perches dans l'eau. Ils "
        "cherchent Tkachenko, et ils ne trouvent rien.",
        "Loukine montre l'endroit : au pied de la rive. Il descend, et il a de l'eau à la "
        "ceinture. Au-dessus de lui, pas une pierre ne manque."],
     "cache": ["<b>Une larve est passée là.</b> Rien ne le montre. Il ne reste aucune matière "
               "grise à trouver."],
     "sait": ["<b>Deux faits, sans jet</b> : la rive n'a pas bougé, et un homme a pied.",
              "Donne-les platement, et passe à la suite. La marque au mollet, c'est au "
              "dispensaire."],
     "questions": [
        {"q": "Que voit-on au milieu du lac, et pourquoi ?",
         "choix": ["Deux barques et des perches : la police cherche Tkachenko",
                   "Des pêcheurs, comme tous les jours",
                   "Des ouvriers qui réparent un tuyau",
                   "La police, qui enquête sur Kurbanoff"],
         "bonne": 0,
         "pourquoi": "Pour Kurbanoff, l'affaire est classée. <b>Six hommes sondent l'eau pour un "
                     "homme qui n'y est pas.</b>",
         "ou": "25-lieux-et-presences.md"}]},

    {"id": "halle", "nom": "La halle de l'explosion", "role": "fonderie n° 1, à dix minutes",
     "lieuLabel": "Le coût",
     "lieu": "Une demi-journée, les grilles et les poutres comprises.",
     "voit": [
        "Une halle ouverte sur un côté. La chaîne est arrêtée, il n'y a presque personne : deux "
        "hommes démontent une pièce.",
        "Le long du mur, un gros tuyau, d'un bon mètre de large. Sur deux mètres, il est ouvert "
        "comme une boîte de conserve. Le métal est retourné vers l'extérieur.",
        "Trente mètres plus haut, là où le tuyau sort du sol, deux grilles. Elles sont en place, "
        "propres, entières. Des trous d'un centimètre.",
        "Tout a été nettoyé, le sol, les machines. Pas le haut."],
     "cache": ["<b>Le dessus des poutres.</b> Des traînées grises, sèches, en étoile autour du "
               "tuyau. Elles tombent en poussière quand on gratte. Ce qui est sorti était mou, ou "
               "liquide.",
               "<b>Ce n'est ni du limon ni une branche.</b> C'était une larve, ébouillantée et "
               "coincée dans le coude."],
     "sait": ["<b>Pas de jet pour qui pense à monter.</b> <b>[Torche]</b> pour qui fouille sans "
              "savoir où.",
              "<b>Il n'y a plus de matière fraîche ici.</b> La seule qui reste est dans le tuyau du "
              "secteur 4."],
     "piege": "<b>Ne souligne jamais que les grilles et la branche ne vont pas ensemble.</b> Montre "
              "les grilles, et passe à la suite."},

    {"id": "komsomol", "nom": "Le quartier du Komsomol", "role": "600-700 m, huit minutes",
     "lieuLabel": "Le coût",
     "lieu": "Un créneau. <b>Dossier : le meurtre de Zina Krylova</b> — et la page qui "
             "manque au dossier dort au dispensaire.",
     "sait": ["<b>Grigori Novikoff</b>, komsomolets modèle, est le meurtrier. "
              "<b>Tolia Zaïtsev</b> est le complice.",
              "<b>Maxim Kazakoff est condamné, et il est innocent</b> — jugement rendu le "
              "2 mai, la veille de leur arrivée."],
     "questions": [
        {"q": "Où se trouve la pièce qui détruit l'enquête sur le meurtre de Zina ?",
         "choix": ["Au dispensaire : la copie de l'autopsie, que personne n'est venu chercher",
                   "Aux archives de la police", "Dans le dossier d'Igor",
                   "Au gymnase du Komsomol"],
         "bonne": 0,
         "pourquoi": "<b>Elle dormait dans un tiroir à deux cents mètres de Vinogradoff.</b> "
                     "Le dossier de police porte le renvoi à un rapport d'autopsie absent : "
                     "c'est ça, l'indice.",
         "ou": "89-komsomol.md"}]},

    {"id": "mines", "nom": "Le mont Magnitnaïa — les mines", "role": "5 km à l'est",
     "lieuLabel": "Le coût",
     "lieu": "<b>Un créneau entier, aller-retour compris, et rien d'autre dans la "
             "demi-journée.</b> L'un des deux seuls trajets qui se paient. La nuit du 3, le camion "
             "les emmène.",
     "voit": [
        "<b>La nuit du 3 mai.</b> Une montagne taillée en marches géantes. Une route monte en "
        "zigzag vers des trous noirs, tout en haut. De deux d'entre eux, il sort de la poussière.",
        "En bas de la route, une ligne de gardes. Derrière vous, trois cents personnes, les yeux "
        "levés. Elles s'écartent quand un brancard passe.",
        "À droite, une esplanade : des projecteurs, un camion, des brancards par terre. Un homme "
        "en blouse, c'est Nesteroff. À côté, une baraque éclairée : Doroshenko et ses feuilles."],
     "cache": ["<b>Kassym est au premier rang</b>, en chemise. Toute sa famille est en bas : six "
               "personnes. Il ne le dit que si on lui demande."],
     "sait": ["<b>Dossiers : les disparitions de matériel</b> — c'est là qu'Oleg Belousoff a "
              "été muté après avoir voulu insister."],
     "questions": [
        {"q": "Quels sont les deux seuls trajets qui coûtent un créneau entier ?",
         "choix": ["Les mines du mont Magnitnaïa (5 km) et Berezki (8 km)",
                   "Les entrepôts et les mines",
                   "Berezki et le bureau d'études",
                   "Les mines et le hangar zéro"],
         "bonne": 0,
         "pourquoi": "Tout le reste est à moins de vingt minutes à pied et <b>ne se paie "
                     "pas</b>. C'est écrit sur le plan que Kassym leur donne.",
         "ou": "50-temporalite.md"}]},

    {"id": "berezki", "nom": "Berezki", "role": "8 km — le village des étrangers",
     "lieuLabel": "Le coût",
     "lieu": "<b>Un créneau entier — sauf par la porte d'entrée, qui est gratuite</b> : "
             "le dîner chez Igor.",
     "sait": ["<b>Dossiers : enquêter sur Igor · le promeneur (Kelley).</b>",
              "<b>Matthew Kelley</b>, un étranger, dépose un message devant leur porte sans "
              "qu'ils aient rien demandé."],
     "questions": [
        {"q": "Comment aller à Berezki sans payer un créneau entier ?",
         "choix": ["Le dîner chez Igor : c'est la porte gratuite",
                   "Y passer en revenant des mines",
                   "Envoyer Kassym seul", "Ce n'est pas possible"],
         "bonne": 0,
         "pourquoi": "<b>La seule porte gratuite vers Berezki</b>, et c'est aussi une "
                     "occasion de voir Igor hors de son bureau.",
         "ou": "25-lieux-et-presences.md · 90-creneaux.md"}]},

    {"id": "cabane-faddei", "nom": "La cabane de Faddei", "role": "secteur transport, "
                                                                "première porte",
     "lieuLabel": "Où",
     "lieu": "Contre le flanc du dépôt. Deux portes : celle de Faddei, et celle du bureau d'Anna "
             "et de Larissa.",
     "voit": [
        "Une cabane de planches, des vitres noires de crasse. La porte est ouverte.",
        "Dedans, une petite pièce. Un poêle qui ne chauffe que la moitié. Des plans de voies "
        "punaisés, cornés, annotés. Des registres empilés par mois. Une table couverte de "
        "papiers, et Faddei penché dessus."],
     "cache": ["<b>La cloison de planches laisse tout entendre.</b> Larissa est derrière. S'ils "
               "parlent ici du 27, elle aura préparé sa réponse.",
               "Sous la table, une caisse fermée à clé : les quatre pièces abîmées."],
     "sait": ["Faddei y donne ce qu'il sait, les pièces et les pages de son carnet.",
              "Devant lui, Anna ne dira rien. <b>Il faut la voir ailleurs.</b>"]},

    {"id": "hangar", "nom": "Le hangar aux wagonnets", "role": "secteur transport, tout au nord",
     "lieuLabel": "Où",
     "lieu": "Après l'écurie, le dépôt et les traverses. Un seul chemin y mène depuis la ville, "
             "sans clôture ni gardien.",
     "voit": [
        "Un grand bâtiment de métal, un toit bombé, rouillé. Une porte qui coulisse sur un rail "
        "mal graissé.",
        "Dedans, c'est immense et sombre. Des caisses jusqu'au plafond. Des allées trop "
        "étroites pour deux hommes de front. Les wagonnets sont alignés, serrés. Ça sent le "
        "métal froid et la graisse rance."],
     "cache": ["<b>La porte ne tient que par une barre, qu'on soulève du dehors.</b> De six "
               "heures du soir à cinq heures du matin, il n'y a personne.",
               "C'est ici que Larissa travaille, la nuit, vers trois heures.",
               "Trois traces, avec un test de Torche : un chiffon huileux derrière une roue, une "
               "petite empreinte de pied dans la boue grasse, un éclat de métal fraîchement limé. "
               "<b>Aucune ne nomme personne.</b>"],
     "sait": ["Udovenko y passe ses journées, sous un wagonnet.",
              "C'est le meilleur poste pour la nuit de veille."],
     "piege": "Ne pas le confondre avec <b>le hangar des bêtes</b>, l'écurie : ce sont deux "
              "bâtiments. On peut veiller au mauvais endroit la bonne nuit."},

    {"id": "bureau-convois", "nom": "Le bureau d'Anna et Larissa",
     "role": "secteur transport, deuxième porte",
     "lieuLabel": "Où",
     "lieu": "Dans la même cabane que Faddei, l'autre porte.",
     "voit": [
        "Une pièce étroite. Deux tables face à face, une lampe à pétrole entre les deux. Des "
        "casiers jusqu'au plafond. Ça sent le papier humide.",
        "D'un côté, Anna recopie des colonnes, de l'encre sur les doigts. De l'autre, Larissa. "
        "C'est elle qui répond la première."],
     "cache": ["<b>Dans le tiroir du bas, les feuilles de pointage.</b> Le 27 avril, neuf marques "
               "du même geste. Pareil le 6, le 13 et le 20 : tous les mercredis.",
               "<b>La cloison laisse tout entendre</b>, dans les deux sens. Anna ne dira rien "
               "ici : Larissa est en face, Faddei est derrière."],
     "sait": ["Le registre des convois et le classeur de l'équipe s'y consultent. Larissa les "
              "sort elle-même.",
              "Le mercredi, Anna n'est pas là avant sept heures et quart."]},

    {"id": "ecurie", "nom": "L'écurie", "role": "secteur transport, la première en arrivant",
     "lieuLabel": "Où",
     "lieu": "Au bord du chemin, à gauche, avant le dépôt.",
     "voit": [
        "Une écurie en planches. Ça sent fort le fumier et la paille mouillée.",
        "Des chevaux très maigres, attachés à des anneaux rouillés. Des harnais accrochés en "
        "désordre sur des chevilles de bois. Des seaux d'eau, gelée en surface. Plotnikova panse "
        "un cheval, le dos tourné."],
     "cache": ["<b>La porte de derrière</b> : le verrou a été forcé, puis replacé. C'est par là que "
               "Larissa entre.",
               "<b>Une lanière réparée</b>, où l'on voit encore la coupe.",
               "<b>L'abreuvoir</b> : le 27, avant six heures, Larissa s'y est lavé les mains. "
               "Elles étaient noires. Il n'en reste rien : il faut que Plotnikova le raconte."],
     "sait": ["Plotnikova répond en travaillant. <b>Elle ne parle de la visite que si on demande qui "
              "est passé</b>, et elle ne sait plus quel jour c'était."],
     "piege": "Pour la nuit de veille, les chevaux s'agitent : <b>désavantage</b> pour rester "
              "discret."},

    {"id": "casiers", "nom": "Les casiers de l'équipe", "role": "secteur transport, au dépôt",
     "lieuLabel": "Où",
     "lieu": "Au dépôt, contre la cabane. Gratuit : Faddei est d'accord, il n'y a pas de serrure.",
     "voit": [
        "Une rangée de placards en planches. Sur chaque porte, un nom à la craie, écrit par-dessus "
        "un autre.",
        "Si on les ouvre devant l'équipe, ils viennent s'aligner sans qu'on le leur demande. "
        "Personne ne demande pourquoi. Zinaida sort son sucre toute seule, avant qu'on ouvre.",
        "Grigori : un carnet de colonnes. Stepan : des gants. Anna : un cahier au crayon. Timur : "
        "une lettre. Zinaida : du sucre. Boris : une grande clé. Yuri : des chaussures et une "
        "large ceinture. Larissa : du linge d'enfant, et trois bouts de planche avec un prénom, "
        "Piotr, Nadia, Micha."],
     "cache": ["<b>La lime et la scie de Larissa</b>, au fond du sien, dans un chiffon. Seulement s'ils "
               "n'ont pas déjà fouillé sa chambre. Si on les lui montre, elle avoue.",
               "<b>Les trois bouts de planche</b> : les chutes des planches des tombes. Ne rien souligner.",
               "<b>La lettre de Timur</b> est en kazakh, pour sa mère. Il ne sait pas où elle est. "
               "Kassym peut la lire.",
               "<b>Le carnet de Grigori</b> : trois ans d'heures non payées, jamais réclamées."],
     "piege": "La clé de Boris est une fausse piste : c'est son outil, et il y en a quatre autres "
              "dans les caisses, au dépôt."},

    {"id": "chambres-transport", "nom": "Les chambres de l'équipe", "role": "baraquements 4 et 5",
     "lieuLabel": "Le coût",
     "lieu": "<b>Une demi-journée.</b> Le dire avant : « Vous y passerez la demi-journée. Vous y "
             "allez ? »",
     "voit": [
        "Le responsable ouvre tout, sans poser de question, et il suit dans l'allée. Derrière la "
        "moitié des portes, des hommes dorment tout habillés.",
        "Grigori : quatorze bouteilles vides, alignées sous le lit. Stepan : une pièce pour cinq, "
        "un drap tendu sur une corde, tout est propre. Anna : un lit pour deux, avec sa sœur. "
        "Timur : un lit au carré, rien dessus. Boris : de la terre par terre, des bottes, et lui "
        "qui dort en travers.",
        "Larissa, chambre 12 : quatre lits, son coin est le plus net. Du linge d'enfant repassé. "
        "Une boîte en fer, avec trois certificats de décès. Son manteau est au clou."],
     "cache": ["<b>La lime et la scie de Larissa</b>, dans son manteau. Seulement s'ils n'ont pas déjà "
               "fouillé son casier.",
               "<b>L'intérieur de la manche droite est noir de graisse</b>, du poignet au coude.",
               "<b>Le lit de Yuri n'a pas servi depuis longtemps.</b> Il dort chez Zinaida, au quatre. "
               "Le responsable finit par le dire."],
     "sait": ["La voisine de lit de Larissa, si on demande : « Elle est tranquille. Elle ne parle pas "
              "beaucoup. » Et si Larissa sort : « Des fois, la nuit. Moi je dors. »"]},

    {"id": "secteur-4", "nom": "Le secteur 4", "role": "le site de l'usine, à huit minutes",
     "lieuLabel": "Le coût",
     "lieu": "<b>Une demi-journée</b>, le robinet et le laboratoire compris.",
     "voit": [
        "Un bloc de bâtiments neufs, collés les uns aux autres. La brique est encore claire. "
        "Dans la première halle, on coule : la chaleur, la lumière orange, un bruit à parler en "
        "criant. Dans la seconde, des hommes travaillent sur des moules en sable.",
        "Entre les deux, une chaufferie, un quai, un local plein de tuyaux. Et un bureau vitré, "
        "où trois personnes écrivent.",
        "<b>Un seul couloir relie les deux halles.</b> Tout le monde y passe, les ouvriers et "
        "les gens du bureau. À mi-chemin, un robinet de laiton. On y fait la queue pour boire."],
     "cache": ["<b>Le robinet.</b> Personne ne le montre du doigt. On y voit un homme boire, c'est tout."],
     "sait": ["Les sept malades y travaillent. C'est leur seul point commun.",
              "<b>Rybakov</b>, dans la cour. <b>Le vieux du poste de mesure</b>, dans son "
              "appentis. <b>Le chimiste</b>, au bureau de contrôle.",
              "<b>Un convalescent</b>, pâle, remis au travail : il a bu au robinet, et il s'en "
              "souvient. C'est ton filet, si personne ne voit rien."]},

    {"id": "robinet", "nom": "Le robinet", "role": "secteur 4, le couloir",
     "lieuLabel": "Le coût",
     "lieu": "<b>Rien.</b> Un ordre de leur part suffit, personne ne le discute.",
     "voit": [
        "Vassili arrive avec sa caisse à outils. Il ferme une vanne, il laisse couler, il "
        "attaque le raccord à la clé. Ça résiste, puis ça tourne. Il tient le robinet dans sa "
        "main, et il s'arrête de parler.",
        "Dedans, une couche grise, molle, épaisse. Elle cède sous l'ongle et elle revient. "
        "Aucune odeur. Dans le tuyau, elle fait tout le tour, comme une peau, aussi loin que la "
        "lampe porte."],
     "cache": ["<b>Ce sont les mêmes résidus</b> qu'à l'explosion de la machine et sur le corps "
               "du pêcheur."],
     "sait": ["<b>Robinet fermé : plus un seul nouveau malade.</b> Ceux qui sont atteints ne "
              "guérissent pas.",
              "Le passage est réduit d'un cinquième. C'est le chiffre du poste de mesure.",
              "Vassili garde le robinet. Pour l'analyse, on racle dans un bocal à graisse."],
     "piege": "<b>Ne jamais suggérer de le fermer.</b> S'ils le font, leur dire deux jours plus "
              "tard qu'il n'y a pas eu de nouveau cas."},

    {"id": "personnel", "nom": "Le service du personnel", "role": "au palais administratif",
     "lieuLabel": "Le coût",
     "lieu": "Gratuit s'ils sont déjà au palais. Sinon, <b>une demi-journée</b>.",
     "sait": ["<b>Pour l'empoisonnement</b>, c'est une simple question, et c'est gratuit : "
              "l'employée lit les sept fiches à voix haute, et elle dit « secteur 4 » sept fois. "
              "Elle ne remarque rien. Ne rien souligner."],
     "voit": [
        "Deux pièces au premier étage, et une file. Une femme à lunettes lit vos papiers, se lève, "
        "et revient onze minutes plus tard, avec les neuf dossiers. Vous les lisez dans le "
        "couloir, sur une table.",
        "Trois ont perdu quelqu'un : Zinaida, son mari. Boris, un enfant. Larissa, son mari et ses "
        "deux enfants. Trois ont eu un refus : Grigori, pour partir. Yuri, pour un logement. "
        "Larissa, deux fois, pour un logement."],
     "cache": ["<b>Larissa est la seule à avoir les deux</b> : trois morts et deux refus. Aucun "
               "dossier ne la désigne seul : c'est aux joueurs de faire la somme.",
               "<b>C'est la seule pièce qui explique pourquoi le palais</b> : l'administration a "
               "écrit « rejeté » deux fois, pendant qu'elle enterrait les siens.",
               "Piotr, son mari : mort le 14 septembre 1931, tombé du haut fourneau n° 2. Une "
               "indemnité de quatre-vingts roubles."]},

    {"id": "gare", "nom": "La gare", "role": "le quai, selon l'heure",
     "lieuLabel": "Où",
     "lieu": "Un quai au milieu des voies de triage. Pas de hall, pas de guichet.",
     "voit": [
        "<b>Quand un train arrive.</b> La foule vous pousse. Des ballots à bout de bras, des cris en "
        "russe, en kazakh, en allemand. La boue monte sur les bottes.",
        "<b>En journée, entre deux trains.</b> Des ouvriers vident un wagon à la chaîne. Des familles "
        "attendent, assises sur leurs ballots. Des hommes abordent les gens : « Des bottes, "
        "camarade ? »",
        "<b>Le soir.</b> Les lampes s'allument, une sur deux. On décharge encore. Il y a plus de "
        "monde sous la bâche. Ça sent l'alcool et le charbon.",
        "<b>La nuit.</b> Le quai se vide. Des gens dorment contre les entrepôts. Un garde tape des "
        "pieds pour se réchauffer. Une charrette passe, sans lanterne."],
     "cache": ["<b>La charrette, la nuit, c'est Cheskov.</b> Il porte les caisses volées derrière la "
               "gare."],
     "sait": ["À toute heure : <b>Sacha</b> sous sa bâche, et <b>l'employé qui vend les billets</b>, "
              "endormi sur son banc.",
              "<b>Le déserteur</b> : l'employé a vendu à Pavel un billet pour Tcheliabinsk. Sacha l'a "
              "vu seul, et il regardait derrière lui."]},

    {"id": "cafe-gare", "nom": "Le café de la gare", "role": "chez Sacha Orloff",
     "lieuLabel": "Où",
     "lieu": "Sur le quai, entre deux wagons désaffectés.",
     "voit": [
        "Deux wagons rouillés, une bâche tendue entre les deux. Elle claque au vent. Les deux "
        "bouts sont ouverts : du quai, on voit dedans.",
        "Dessous, un poêle, un samovar cabossé, des hommes qui jouent aux cartes sur une caisse. "
        "La fumée reste à hauteur d'homme. Sur une planche : du tabac, des bottes, des gants, "
        "des conserves sans étiquette."],
     "cache": ["<b>De là, Sacha voit tout le quai.</b> Et tout ce qu'on y dit remonte à Igor.",
               "<b>Un vieux wagon, derrière la gare</b>, près du château d'eau : les caisses "
               "volées, avec les étiquettes des entrepôts. Introuvable sans Cheskov, sans Sacha, "
               "ou sans suivre la charrette la nuit."],
     "sait": ["Deux dossiers s'y croisent : les disparitions de matériel, et les explosifs de "
              "Larissa.",
              "<b>À la deuxième visite, rien n'a changé, sauf lui</b> : il ne vient plus à eux, "
              "il attend qu'ils traversent les vingt mètres."],
     "piege": "Ne pas signaler que Sacha est un indicateur : le premier jour, ils n'ont aucune "
              "raison de se méfier."},

    {"id": "fouiller", "nom": "Les six lieux à fouiller", "role": "personne dedans",
     "lieuLabel": "La règle commune",
     "lieu": "<b>L'absence d'indice est l'indice.</b> Une berge qui ne s'est pas effondrée, "
             "des grilles intactes, une eau dont l'analyse est négative. <b>Chaque fois, la "
             "bonne explication est écartée par un fait matériel</b> — et il n'en reste "
             "aucune.",
     "sait": ["<b>Le lac artificiel</b> <i>(le noyé)</i> — 870 m · <b>la berge de l'Oural</b> "
              "<i>(le pêcheur)</i> — 400 m · <b>le lieu de l'explosion</b> <i>(la machine)</i> "
              "— 750 m · <b>le secteur 4</b> <i>(l'empoisonnement)</i> — 600 m · "
              "<b>le logement de Tkachenko</b> <i>(le déserteur)</i> — 250 m · "
              "<b>le hangar zéro</b> <i>(le culte)</i> — 1,2 km",
              "<b>Le hangar zéro ne coûte jamais un créneau</b> : c'est une soirée, et on y "
              "arrive par une rumeur ou par une filature improvisée."],
     "piege": "Ne jamais souligner. <b>Donner le fait, platement, et passer.</b>",
     "questions": [
        {"q": "Qu'ont en commun les six lieux à fouiller ?",
         "choix": ["L'absence d'indice est l'indice : un fait matériel écarte chaque "
                   "explication raisonnable",
                   "Ils portent tous la même substance",
                   "Ils sont tous à moins de dix minutes",
                   "Ils ne coûtent aucun créneau"],
         "bonne": 0,
         "pourquoi": "Une berge qui ne s'est pas effondrée, des grilles intactes, une analyse "
                     "d'eau négative. <b>Il ne reste aucune explication — et c'est ça, "
                     "l'information.</b>",
         "ou": "25-lieux-et-presences.md"},
        {"q": "Que coûte le hangar zéro ?",
         "choix": ["Une soirée, jamais un créneau", "Un créneau",
                   "Un créneau entier, comme les mines", "Deux créneaux : il faut y revenir"],
         "bonne": 0,
         "pourquoi": "On y arrive par une rumeur sur « des individus louches qui se déplacent "
                     "la nuit », ou par hasard en se promenant. <b>Les trois soirées sont "
                     "gratuites.</b>",
         "ou": "25-lieux-et-presences.md · 90-creneaux.md"}]},
]


# ══════════════════════════════════════════════════════════════════
#  6. Les PJ
# ══════════════════════════════════════════════════════════════════
#
#  On joue les quatre prétirés masculins, décision du 16 décembre.

PJ = [
    {"id": "aparte", "nom": "Les quatre apartés", "role": "deux minutes chacun, montre en main",
     "lieuLabel": "Le dispositif",
     "lieu": "<b>Chaque personnage a son aparté, et les quatre durent le même temps.</b> "
             "C'est ce qui permet de donner sa mission à Guseff <b>sans que la table "
             "remarque qu'il s'est passé quelque chose de particulier avec lui</b>.",
     "sait": ["<b>Petrenko</b> — il a déposé sa candidature à la Guépéou. Cette mission est "
              "le test.",
              "<b>Krasnoff</b> — la mission est un test de fidélité, et son association "
              "savante en dépend.",
              "<b>Voronin</b> — la vraie mission, dite de vive voix, absente des ordres "
              "écrits.",
              "<b>Guseff</b> — surveiller les trois autres et écrire un second rapport."],
     "cache": ["Les quatre ont la même forme : <b>une chose que le personnage sait, qu'il ne "
               "peut pas dire, et qui ne l'oblige à rien.</b> Aucun ne pèse plus que les "
               "autres."],
     "piege": "Volkoff n'a pas d'aparté : <b>c'est Kassym, le guide</b>, et c'est toi qui le "
              "joues.",
     "questions": [
        {"q": "Pourquoi les quatre apartés durent-ils exactement le même temps ?",
         "choix": ["Pour que celui de Guseff ne se remarque pas",
                   "Pour tenir le rythme de la séance d'introduction",
                   "Parce qu'ils contiennent la même quantité d'information",
                   "Pour que chaque joueur ait son moment seul avec le meneur"],
         "bonne": 0,
         "pourquoi": "Deux minutes, montre en main, et toujours le même rituel. <b>Si celui "
                     "de Guseff durait plus longtemps, la table le saurait.</b>",
         "ou": "30-scenes-introduction.md"}]},

    {"id": "petrenko", "nom": "Petrenko", "role": "bureaucrate — 10 PV (d8)",
     "lieuLabel": "Capacités",
     "lieu": "Notes de frais · Jargon juridique · Méticuleux",
     "sait": ["<b>Bureaucrate, pas ingénieur</b> : droit à l'Université d'État de Moscou, "
              "« un talent certain pour la compréhension et la mémorisation des "
              "réglementations ».",
              "FOR 12 · DEX 13 · INT 14 · CON 10 · SAG 12 · CHA 8",
              "Porte <i>Nouvelles procédures administratives en vigueur au 1er mai 1932</i>, "
              "312 pages. Et <b>une réserve de tabac (d6)</b> — une monnaie d'échange dans "
              "une ville où tout manque.",
              "<b>C'est le scribe du rapport final</b>, et c'est lui qui dira « je ne peux "
              "pas écrire ça »."],
     "questions": [
        {"q": "Quel est le métier de Petrenko ?",
         "choix": ["Bureaucrate — droit, pas ingénierie", "Ingénieur",
                   "Juriste militaire", "Comptable du combinat"],
         "bonne": 0,
         "pourquoi": "<b>Bureaucrate, pas ingénieur.</b> Sa compétence est la réglementation, "
                     "et c'est elle qui fait de lui le scribe de l'épilogue.",
         "ou": "10-personnages.md"}]},

    {"id": "krasnov", "nom": "Krasnoff", "role": "scientifique — 10 PV (d8)",
     "lieuLabel": "Capacités",
     "lieu": "Érudit · Déduction · Naturaliste",
     "sait": ["<b>La carte de Berlin</b>, l'adresse d'un Allemand au dos : <b>une pièce à charge "
              "si on fouille ses affaires</b>. Et la photo d'Anya et Misha.",
              "Ses <i>Souvenirs entomologiques</i> de J.-H. Fabre, édition anglaise, <b>sont "
              "restés à Leningrad</b>.",
              "<b>Il parle anglais</b> : c'est ce qui permet de parler à Kelley."],
     "questions": [
        {"q": "Qu'est-ce qui est dangereux dans les affaires de Krasnoff ?",
         "choix": ["La carte de Berlin : au dos, l'adresse d'un Allemand",
                   "Son livre, une édition anglaise",
                   "La photo d'Anya et Misha",
                   "Son carnet de croquis"],
         "bonne": 0,
         "pourquoi": "<b>L'adresse de Werner Halle</b>, son ami allemand. Le livre anglais, lui, "
                     "est resté à Leningrad.",
         "ou": "30-scenes-introduction.md · 10-personnages.md"}]},

    {"id": "voronin", "nom": "Voronin", "role": "militaire — 12 PV (d8)",
     "lieuLabel": "Capacités",
     "lieu": "Entraîné · Athlète · Artiste (chant)",
     "sait": ["FOR 14 · DEX 14 · INT 10 · CON 12 · SAG 9 · CHA 10",
              "<b>C'est lui qui reçoit le rapport de mission en blanc</b>, dans l'enveloppe "
              "marron. Les ordres de détachement, chacun a le sien. <b>Petrenko réclamera "
              "peut-être le rapport</b> : ne pas pousser."],
     "questions": [
        {"q": "Qui reçoit le rapport de mission en blanc ?",
         "choix": ["Voronin, parce que c'est l'officier",
                   "Petrenko, parce que le rapport est son métier",
                   "Guseff, parce qu'il est de la Guépéou",
                   "Personne : il est remis à Igor à l'arrivée"],
         "bonne": 0,
         "pourquoi": "<b>Il est dans l'enveloppe marron, confiée au militaire.</b> Petrenko le "
                     "réclamera peut-être — petite friction d'ouverture, gratuite, et en "
                     "caractère pour "
                     "les deux.",
         "ou": "105-epilogue-rapport.md"}]},

    {"id": "gusev", "nom": "Guseff", "role": "agent officieux — 12 PV (d8)",
     "lieuLabel": "Capacités",
     "lieu": "Prudent · Cartésien · Inquisiteur",
     "sait": ["Porte les <i>Fondations du Léninisme</i> de Staline, 164 pages, "
              "<b>dédicacé</b> — par qui, et ce que ça dit de ses relations, reste ouvert.",
              "<b>Sa mission : surveiller les trois autres et écrire un second rapport.</b> "
              "Les autres joueurs l'ignorent.",
              "<b>Sa crédibilité est supérieure à la leur à l'épilogue.</b> S'il "
              "prétend qu'ils ont menti et propose une version plus acceptable pour le Parti, il "
              "s'en sort avec les honneurs et ils sont condamnés."],
     "questions": [
        {"q": "Quelle est la vraie mission de Guseff ?",
         "choix": ["Surveiller les trois autres et écrire un second rapport",
                   "Vérifier la fidélité d'Igor Pavlenko",
                   "Rapporter directement au Directeur du combinat",
                   "S'assurer que le surnaturel ne figure pas au rapport"],
         "bonne": 0,
         "pourquoi": "Dite en aparté, de la même durée que les trois autres — <b>pour que la "
                     "table ne remarque rien</b>.",
         "ou": "30-scenes-introduction.md · 105-epilogue-rapport.md"}]},

    {"id": "volkov", "nom": "Kassym Volkoff", "role": "komsomolets, le guide — 10 PV (d6)",
     "lieuLabel": "Capacités",
     "lieu": "Crochetage · Fougue · Réseau",
     "sait": ["<b>Des outils de crochetage et une bobine de ficelle.</b> Le gamin du "
              "Komsomol entre là où les autres frappent.",
              "<b>Le d6 de vie</b> est le plus bas du groupe."],
     "questions": [
        {"q": "Lequel des cinq a le dé de vie le plus bas ?",
         "choix": ["Volkoff, avec un d6", "Petrenko, avec un d6",
                   "Krasnoff, avec un d6", "Ils ont tous un d8"],
         "bonne": 0,
         "pourquoi": "Volkoff — 10 PV, <b>mais un d6</b>. Petrenko et Krasnoff ont 10 PV "
                     "avec un d8 ; Voronin et Guseff ont 12.",
         "ou": "10-personnages.md"}]},
]


# ══════════════════════════════════════════════════════════════════
#  7. La table — quel papier sort quand
# ══════════════════════════════════════════════════════════════════
#
#  Quinze documents ont été fabriqués. Savoir lequel donner à quel
#  moment est exactement le genre de chose qui se cherche mal en pleine
#  scène — et en donner un trop tôt coûte une scène entière.

TABLE = [
    {"id": "depart", "nom": "Au départ", "role": "avant même d'arriver",
     "lieuLabel": "Ce qui est déjà dans leurs mains",
     "lieu": "<b>Quatre ordres de détachement</b> — chacun reçoit le sien dans sa scène. "
             "<b>Le rapport de mission en blanc</b> — dans l'enveloppe marron, donnée à Voronin "
             "au compartiment ; une fois sorti, il reste sur la table jusqu'à la fin. <b>La note "
             "de l'officier traitant et la feuille du rapport particulier</b> — à Guseff, à son "
             "aparté.",
     "sait": ["<b>Les cases vides du formulaire font le travail pendant six jours.</b> "
              "L'échéance est posée, pas annoncée, et chaque découverte pose d'elle-même la "
              "question « est-ce que ça va dans le rapport ? »",
              "<b>Les chevalets</b> se posent devant chaque joueur avant la première scène, une "
              "fois les enveloppes ouvertes et lues."],
     "questions": [
        {"q": "Quand le formulaire de rapport arrive-t-il sur la table ?",
         "choix": ["Dès le départ : ils l'ont depuis Moscou",
                   "À l'épilogue, quand il faut le remplir",
                   "Au briefing, remis par Igor",
                   "Au retour, dans le train"],
         "bonne": 0,
         "pourquoi": "<b>C'est ce qui le rend meilleur qu'une feuille sortie à la fin</b> : "
                     "Igor se trahit au briefing, et la case « Concours et obstacles rencontrés "
                     "auprès des services locaux » "
                     "change de sens sans qu'on y ait touché.",
         "ou": "105-epilogue-rapport.md"}]},

    {"id": "jour1", "nom": "Le premier jour", "role": "arrivée, briefing",
     "lieuLabel": "Ce que Kassym remet",
     "lieu": "<b>Le plan du combinat</b>, dès la rencontre à la gare, de lui-même. <b>Les clés "
             "des chambres et les cartes de repas</b>, au baraquement.",
     "sait": ["<b>Ce qu'Igor remet au briefing</b> : cinq dossiers sur les sept. Les deux "
              "autres dorment aux archives.",
              "<b>La feuille du temps</b> se pose au centre, vierge. <b>Rien n'y est coché "
              "d'avance, pas même le 3 mai</b> : une case cochée par le meneur est une "
              "annonce, une case cochée par un joueur est une décision.",
              "<b>Les deux dépositions de Faddei</b> sont agrafées au dossier des sabotages."],
     "piege": "Le plan ne porte <b>aucun lieu nommé</b>, seulement les quartiers. Les "
              "adresses se demandent — c'est le métier de Kassym.",
     "questions": [
        {"q": "Combien de dossiers Igor remet-il au briefing, sur les sept qui existent ?",
         "choix": ["Cinq", "Sept", "Quatre", "Six"],
         "bonne": 0,
         "pourquoi": "Deux dorment aux archives. Et le cinquième, les sabotages, <b>c'est "
                     "Igor qui l'ajoute de son propre chef</b> — il n'a « pas eu le temps "
                     "de s'y pencher ».",
         "ou": "105-epilogue-rapport.md · 70-rapports-imprimes.md"},
        {"q": "Que porte la feuille du temps quand elle arrive sur la table ?",
         "choix": ["Rien : elle est entièrement vierge, même le 3 mai",
                   "Le premier jour est déjà coché",
                   "Les 8 et 9 mai sont grisés",
                   "La bande de déblaiement est marquée"],
         "bonne": 0,
         "pourquoi": "<b>Une case cochée d'avance est une annonce du meneur.</b> Et le "
                     "déblaiement nommerait un chantier dont ils n'ont pas entendu parler.",
         "ou": "50-temporalite.md"}]},

    {"id": "demande", "nom": "Sur demande, pendant l'acte 1", "role": "il faut aller les chercher",
     "lieuLabel": "Ce qui ne vient pas tout seul",
     "lieu": "<b>Le carnet de Faddei</b>, trois pages données séparément · <b>le tableau des "
             "affectations</b> et <b>le carnet d'écarts de Gordeeva</b>, aux entrepôts · "
             "<b>la copie de l'autopsie de Zina</b>, au dispensaire.",
     "sait": ["<b>Les trois pages du carnet de Faddei ne se donnent pas ensemble</b> : la "
              "première quand ils demandent ce qu'il sait, la deuxième sur l'équipe, la "
              "troisième sur les horaires ou leurs soupçons.",
              "<b>Gordeeva ne propose jamais rien</b> : le tableau se demande. Le carnet "
              "d'écarts, elle le sort d'elle-même — mais l'après-midi seulement.",
              "<b>L'autopsie n'a jamais quitté le dispensaire.</b> « Section de police "
              "prévenue le 7.IV. Personne n'est venu le chercher. »"],
     "piege": "Les pages 1 et 2 du carnet de Faddei portent le croisement du dossier, et "
              "<b>elles ne se rencontrent nulle part</b> : les incidents sont sur l'une, les "
              "convois lourds sur l'autre. <b>Ne jamais faire le rapprochement à leur "
              "place.</b>",
     "questions": [
        {"q": "Pourquoi les pages 1 et 2 du carnet de Faddei sont-elles séparées ?",
         "choix": ["Les incidents sont sur l'une, les convois lourds sur l'autre : le "
                   "croisement appartient aux joueurs",
                   "Parce que Faddei les a écrites à deux moments différents",
                   "Pour qu'on puisse en donner une sans l'autre selon le temps",
                   "La page 2 est une pièce du dossier de police"],
         "bonne": 0,
         "pourquoi": "Quatre des cinq convois lourds du mois ont été frappés. <b>Un seul est "
                     "passé sans rien</b>, et ce convoi épargné est volontaire : un motif "
                     "parfait se repère trop vite.",
         "ou": "86-carnet-faddei.md"}]},

    {"id": "jamais", "nom": "Ce qui ne sort jamais", "role": "et l'acte 2 vide la table",
     "lieuLabel": "Pour le meneur seul",
     "lieu": "<b>L'organigramme du secteur transport</b> · <b>les cinq aides de l'acte 2</b> "
             "· <b>le plan du secteur transport</b>, pour la nuit de veille.",
     "sait": ["<b>À l'acte 2, tous les accessoires quittent la table.</b> Rapports, plan, "
              "carnet, cartes de repas : illisibles dans le noir, et <b>ils sont tous de "
              "l'acte 1</b>. La descente est le moment où les documents disparaissent.",
              "<b>Le rapport particulier de Guseff</b> lui est remis à son premier aparté. Il ne "
              "le remplit qu'à l'aparté final, pendant que les autres attendent à côté."],
     "questions": [
        {"q": "Que deviennent les accessoires pendant l'acte 2 ?",
         "choix": ["Ils quittent tous la table : ils sont de l'acte 1 et illisibles dans le noir",
                   "Seul le plan reste, pour s'orienter dans la mine",
                   "On garde les dossiers, au cas où",
                   "Ils restent, mais on allume une lampe pour les lire"],
         "bonne": 0,
         "pourquoi": "<b>La descente est le moment où les documents disparaissent.</b> "
                     "Ne restent que les cinq cartons du meneur, en gros caractères.",
         "ou": "100-acte2-cadrage.md"}]},
]


MODULES = {
    "gens": {"titre": "Les PNJ",
             "quoi": "Par zone : qui fait quoi, ce qu'il sait, ce qu'il tait, et ce qu'il dit "
                     "des autres.",
             "zones": ZONES,
             "fiches": GENS},
    "lieux": {"titre": "Les lieux",
              "quoi": "L'unité d'arbitrage : ce que chacun coûte, et quels dossiers y vivent.",
              "fiches": LIEUX},
    "pistes": {"titre": "Les pistes",
               "quoi": "Pour chacune : la version d'Igor, la vérité, et ce qui fait basculer.",
               "fiches": PISTES},
    "pj": {"titre": "Les PJ",
           "quoi": "Les quatre prétirés et Kassym, leurs capacités, leurs objets, et les quatre "
                   "apartés.",
           "fiches": PJ},
    "comptes": {"titre": "Les comptes",
                "quoi": "Le calendrier, les créneaux, les distances, ce qui se compte.",
                "fiches": COMPTES},
    "table": {"titre": "La table",
              "quoi": "Quel papier sort quand, et lequel ne sort jamais.",
              "fiches": TABLE},
}

# ══════════════════════════════════════════════════════════════════
#  Les schémas
# ══════════════════════════════════════════════════════════════════

_JOURS = [("3 mai", "arrivée · briefing", "effondrement le soir", True),
          ("4 mai", "2 créneaux", "déblaiement", False),
          ("5 mai", "2 créneaux", "", False),
          ("6 mai", "2 créneaux", "", False),
          ("7 mai", "2 créneaux", "galerie rouverte le soir", True),
          ("8 mai", "la descente", "", True),
          ("9 mai", "Maxim part", "", False),
          ("10 mai", "dernier départ", "", True)]


def _frise():
    L, H, x0 = 86, 250, 54
    larg = x0 + L * len(_JOURS) + 20
    el = [f'<svg viewBox="0 0 {larg} {H}" xmlns="http://www.w3.org/2000/svg" '
          f'font-family="system-ui, sans-serif" role="img" '
          f'aria-label="Calendrier du 3 au 10 mai 1932">']
    el.append(f'<line x1="{x0 - 14}" y1="96" x2="{larg - 14}" y2="96" '
              f'stroke="#8aa4b2" stroke-width="1.6"/>')
    el.append(f'<rect x="{x0 + L}" y="88" width="{L * 4}" height="16" rx="8" '
              f'fill="#c9a227" opacity=".22"/>')
    el.append(f'<text x="{x0 + L * 3}" y="118" font-size="11" fill="#8a6d3b" '
              f'text-anchor="middle">déblaiement — quatre jours</text>')
    for i, (jour, quoi, note, fort) in enumerate(_JOURS):
        x = x0 + L * i
        el.append(f'<circle cx="{x}" cy="96" r="{6 if fort else 4}" '
                  f'fill="{"#b3271e" if fort else "#34566b"}"/>')
        el.append(f'<text x="{x}" y="72" font-size="13" font-weight="600" fill="#132c3c" '
                  f'text-anchor="middle">{jour}</text>')
        el.append(f'<text x="{x}" y="54" font-size="11" fill="#6b7c88" '
                  f'text-anchor="middle">{quoi}</text>')
        if note:
            for n, bout in enumerate(note.split(" le ")):
                el.append(f'<text x="{x}" y="{146 + n * 15}" font-size="11" fill="#b3271e" '
                          f'text-anchor="middle">{bout}</text>')
    el.append(f'<text x="{x0 - 14}" y="200" font-size="11.5" fill="#6b7c88">'
              f'puis : 13 mai, la sortie · 17 mai, l\'échéance manquée · '
              f'20 mai, trois jours de retard</text>')
    el.append("</svg>")
    return "".join(el)


_CHAINE = [
    ("La feuille du 27", "tiroir du bas, chez Anna et Larissa",
     "Neuf présents, neuf marques du même geste.", "Comme tous les mercredis."),
    ("Anna Vasyukova", "une fois sortie du bureau",
     "Le mercredi, elle va chercher du pain.", "Elle a coché les neuf de mémoire."),
    ("Zinaida Plotnikova", "si on demande qui est passé",
     "« La petite de l'administration, un matin.", "Elle avait les mains noires. »"),
    ("Larissa Kazakova", "et sa version tient",
     "« Je cherchais le camarade Moskalev,", "pour les onze tonnes. »"),
    ("À part : Sacha Orloff", "à la gare, un soir d'avril",
     "Une femme du transport cherchait", "des explosifs. Rien à voir avec le 27."),
]


def _chaine():
    """La feuille du 27, dans l'ordre — quatre étapes, et une preuve à part.

    C'est le seul endroit du scénario où l'ordre des interrogatoires
    compte autant, et c'est ce qu'un diagramme tient mieux que sept fiches.
    """
    H, x, debut = 104, 16, 60
    haut = debut + H * len(_CHAINE) + 14
    el = [f'<svg viewBox="0 0 330 {haut}" xmlns="http://www.w3.org/2000/svg" '
          f'font-family="system-ui, sans-serif" role="img" '
          f'aria-label="La feuille du 27 avril, étape par étape">',
          f'<text x="{x}" y="22" font-size="12.5" font-weight="600" fill="#132c3c">'
          f'LE 27 AVRIL</text>',
          f'<text x="{x}" y="39" font-size="12" fill="#132c3c">'
          f'ce que dit la feuille, et ce qu\'elle ne dit pas</text>']
    for i, (nom, role, l1, l2) in enumerate(_CHAINE):
        y = debut + H * i
        dernier = i == len(_CHAINE) - 1
        c = "#b3271e" if dernier else "#34566b"
        el.append(f'<circle cx="{x + 10}" cy="{y + 14}" r="9" fill="{c}"/>')
        el.append(f'<text x="{x + 10}" y="{y + 18}" font-size="11" fill="#fff" '
                  f'text-anchor="middle" font-weight="600">{i + 1}</text>')
        el.append(f'<text x="{x + 30}" y="{y + 12}" font-size="13" font-weight="600" '
                  f'fill="#132c3c">{nom}</text>')
        el.append(f'<text x="{x + 30}" y="{y + 28}" font-size="10.5" fill="#8aa4b2">'
                  f'{role}</text>')
        el.append(f'<text x="{x + 30}" y="{y + 48}" font-size="11.5" fill="#46555f">'
                  f'{l1}</text>')
        el.append(f'<text x="{x + 30}" y="{y + 63}" font-size="11.5" fill="#46555f">'
                  f'{l2}</text>')
        if not dernier:
            el.append(f'<line x1="{x + 10}" y1="{y + 25}" x2="{x + 10}" y2="{y + H - 12}" '
                      f'stroke="#c3cfd7" stroke-width="1.6"/>')
            el.append(f'<path d="M {x + 6} {y + H - 18} L {x + 10} {y + H - 11} '
                      f'L {x + 14} {y + H - 18}" fill="none" stroke="#c3cfd7" '
                      f'stroke-width="1.6"/>')
    for n, bout in enumerate(("On ne prend jamais Larissa en défaut.",
                              "On prend le document en défaut.")):
        el.append(f'<text x="{x}" y="{haut - 23 + 15 * n}" font-size="11" fill="#b3271e" '
                  f'font-style="italic">{bout}</text>')
    el.append("</svg>")
    return "".join(el)


SCHEMAS = {
    "lieux": [
        {"titre": "Le plan du secteur transport",
         "leg": "Le croquis à refaire de tête, en trente secondes, devant les joueurs.",
         "svg": (_Path(__file__).resolve().parent / "dessins-magnitogorsk"
                 / "plan-transport.svg").read_text(encoding="utf-8")},
        {"titre": "Le plan du secteur 4",
         "leg": "Pour toi seul : ne le montre pas aux joueurs, le robinet se voit tout de suite.",
         "svg": (_Path(__file__).resolve().parent / "dessins-magnitogorsk"
                 / "plan-secteur-4.svg").read_text(encoding="utf-8")},
        {"titre": "Le plan du pied du mont",
         "leg": "Pour toi seul, à cause de Kassym. Sans lui, il se refait de tête devant les joueurs.",
         "svg": (_Path(__file__).resolve().parent / "dessins-magnitogorsk"
                 / "plan-mine.svg").read_text(encoding="utf-8")},
    ],
    "gens": [
        {"titre": "La feuille du 27 avril",
         "leg": "Comment on va de la feuille de présence jusqu'à Larissa, dans l'ordre. Puis, à "
                "part, la seule preuve matérielle de l'enquête. Rien, ici, ne prouve les "
                "sabotages : c'est une raison de la confronter.",
         "svg": _chaine()},
    ],
    "comptes": [
        {"titre": "Les huit jours",
         "leg": "Les points rouges sont les échéances qu'on ne déplace pas. "
                "La bande jaune est le déblaiement : il finit le 7 au soir, et c'est lui "
                "qui donne sa longueur à l'acte 1.",
         "svg": _frise()},
    ],
}
