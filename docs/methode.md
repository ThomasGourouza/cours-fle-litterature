# Méthode : d'un texte classique à un cours complet

Méthode tirée de la construction de « La Parure » (novembre 2026). Les chiffres entre parenthèses sont ceux de La Parure : un ordre de grandeur, pas une obligation.

## 1. Choisir le texte

- **Domaine public** : l'auteur est mort depuis plus de 70 ans, et le texte se trouve sur Wikisource avec une édition identifiée.
- **Longueur** : un texte bref et complet (conte, nouvelle, fable, scène, chapitre autonome), lisible en une séance. Entre 1 500 et 5 000 mots (La Parure : 2 800 mots, 129 §). Au-delà, choisir un extrait cohérent et le dire.
- **Intérêt pour le FLE B2–C1** : une langue riche mais accessible, des temps du récit, des dialogues, un enjeu de sens (chute, ironie, débat moral) qui nourrit l'oral et l'écrit.
- **Découpage en parties** (7 pour La Parure) : il suit la structure du récit et sert partout (questions par partie, titres, frise, lecteur).

## 2. Dossier élève (37 p.)

| Section | Contenu type |
|---|---|
| Couverture | auteur, titre, parution, niveau, durée, source |
| Sommaire et objectifs | objectifs linguistiques et littéraires, déroulement en séances, conventions, personnages |
| 0. Avant la lecture | biographie utile, contexte historique, genre ; activité d'anticipation (4 questions) |
| Texte intégral | § numérotés, parties en chiffres romains, notes de bas de texte (30) |
| 1. Compréhension | A. globale (5 q.), B. détaillée par partie (26 q.), C. vrai/faux justifié (10), D. schéma narratif |
| 2. Vocabulaire | glossaire (45 entrées), 6 exercices variés : champs lexicaux, définitions, phrases à trous, familles, registres, expressions |
| 3. Grammaire | 4 à 5 points tirés du texte (temps du récit, plus-que-parfait, discours rapporté, hypothèse, ponctuation expressive), rappel + exercices (9) |
| 4. Analyse | méthode de l'explication linéaire, explication de l'incipit (guidée), explication du dénouement (à préparer), 8 axes transversaux, sujets C1 |
| 5. Production écrite | 3 sujets (récit, changement de point de vue, essai), boîte à outils, grille /25 |
| 6. Production orale | 5 activités (lecture expressive, jeu de rôle, débat, monologue suivi, discussion), grille /25 |
| Corrigés | réponses courtes de tout ce qui est fermé |
| Pour aller plus loin | autres œuvres, œuvres en écho, ressources |

Principes :

- Chaque question renvoie au texte (§).
- Les questions C1 sont signalées (`<span class="tag c1">C1</span>`).
- Les exercices de langue partent **toujours** de phrases du texte.
- Les consignes sont courtes, et la forme de la réponse attendue est indiquée.

## 3. Livret du professeur (50 p.)

Même ordre et même numérotation que le dossier. Pour chaque question ou exercice :

- **Réponse** : complète, avec citations et § ;
- **Pourquoi ?** : comment trouver la réponse, quel raisonnement suivre, quel piège éviter ;
- **Conseil pédagogique** : quand c'est utile (mise en œuvre, différenciation, durée).

S'y ajoutent :

- un mode d'emploi, la correspondance entre dossier et livret, la différenciation B2 et C1 ;
- l'explication du dénouement entièrement rédigée, les plans des sujets C1 ;
- 3 copies modèles commentées, des grilles à descripteurs par niveau ;
- pour l'oral : des répliques de jeux de rôle, un tableau d'arguments pour le débat, des plans de monologue ;
- en annexe : une clé rapide des réponses fermées et un glossaire des notions littéraires.

## 4. PDF

`python3 outils/construire.py cours/<slug>` produit les deux PDF (Chrome headless, A4). Ensuite, relire les PDF : mise en page, sauts de page, accents, tableaux coupés, texte complet. Corriger les sources et relancer. Reporter dans `data/cours.js` le nombre de pages indiqué.

## 5. Site

Les données du site sont générées par la même commande. Restent à écrire à la main :

- `data/exercices.js` : clés de correction (réponses acceptées, variantes), plages de §, réglages ;
- `data/lexique.js` : le glossaire enrichi (formes exactes à souligner dans le texte, exemples) ;
- `data/annotations.js` : les phrases clés analysées (20 à 30, tirées des explications), les § liés à chaque question, les calques (champs lexicaux, passé simple, discours indirect libre, titres des parties) ;
- `sources/site_rewrites.py` : les phrases du livret adressées au professeur, reformulées pour l'élève.

Puis vérifier dans le navigateur chaque onglet, chaque exercice auto-corrigé (réponses justes **et** fausses), les liens § vers texte, la console.

## 6. Publication

`verifier_cours.py` sans erreur → catalogue (`"statut": "publié"`, résumé) → commit → push → contrôle de la page en ligne.

## Leçons de La Parure

- Écrire les sources **une seule fois** : le site est généré, jamais rédigé à part.
- Les réponses acceptées des exercices à trous doivent prévoir les variantes légitimes (accord, temps possible, article).
- Les citations de l'analyse doivent être **exactes au caractère près** (apostrophe ’, espaces) pour devenir cliquables : copier depuis `paras.json`.
- Les copies modèles ne s'affichent qu'après rédaction, pour ne pas court-circuiter le travail de l'élève.
- La reformulation du livret pour l'élève (`site_rewrites.py`) évite de faire deux livrets.
