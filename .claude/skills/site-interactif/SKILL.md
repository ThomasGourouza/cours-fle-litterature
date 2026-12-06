---
name: site-interactif
description: Rendre un cours interactif : générer les données du site, écrire data/exercices.js (clés de correction), data/lexique.js, data/annotations.js (phrases clés, § des questions, calques), puis vérifier chaque onglet dans le navigateur. À employer après les PDF, ou pour corriger un exercice du site.
---

# Site interactif

Le moteur (`index.html`, `css/`, `js/`) est commun à tous les cours : **ne pas le modifier dans un cours**. Une évolution du moteur se fait dans `modele/`, puis `python3 outils/synchroniser_moteur.py --tous`, puis on vérifie tous les cours. Référence complète : `cours/la-parure/data/`. Contrat de balisage : `docs/conventions.md`.

## 1. Générer

`python3 outils/construire.py cours/<slug> --sans-pdf` écrit `data/texte.js`, `eleve.js` et `explications.js`. Ne jamais les modifier à la main.

## 2. data/exercices.js

- `comprehension` : nombre exact de questions ; question « titres » ; clé V/F dans l'ordre des affirmations.
- `vocabulaire.exercices` et `grammaire.exercices` : une entrée par « Exercice N », avec son type (tableau des types dans `docs/conventions.md`). Pour les exercices corrigés automatiquement, `reponses` liste **toutes** les variantes acceptables : accord, article, temps possible, avec ou sans négation. La comparaison ignore la casse, la ponctuation et les espaces multiples ; une réponse juste à un accent près est signalée « presque » (accent à corriger).
- `analyse.explications` : `h3` (début du titre), `de` et `a` (§), `redaction` pour l'explication à rédiger ; `corrigeRedaction` ; `frise.parties` (partie visée par chaque case de `.timeline`) ; `chiffres` facultatif.
- `ecrit.limites` : nombres de mots de chaque sujet, comme dans le dossier.
- `oral` : minuteur, libellés des boutons par activité, `ecoute` (passage à lire à voix haute), `notes`.
- `cartes` : sous-titres de l'accueil, avec les vrais chiffres.

## 3. data/lexique.js

Le glossaire du dossier, enrichi des notes du texte. `forms` contient les formes **exactes** du texte, qui y seront soulignées et cliquables ; `par` les § où elles apparaissent ; `def` le sens **dans le texte** ; `ex` un exemple d'emploi. `NOTIONS` reprend l'annexe 2 du livret.

## 4. data/annotations.js

- `ANNOTATIONS` : 20 à 30 phrases clés tirées des explications et des axes. `quote` est copié depuis `paras.json` ; `analyse` fait 2 ou 3 phrases ; `notions` donne les clés de `NOTIONS`.
- `QUESTIONS_PAR` : la plage de § de chaque question, notée pendant la rédaction du dossier.
- `CALQUES` :
  - titres des parties, deux champs lexicaux (libellés et formes) ;
  - formes du passé simple ;
  - exceptions au repérage de l'imparfait et du plus-que-parfait : afficher le calque « Temps verbaux », puis corriger les faux positifs ;
  - passages au discours indirect libre.

## 5. Vérifier dans le navigateur

1. `python3 outils/verifier_cours.py cours/<slug>` : corriger toutes les erreurs.
2. Depuis la racine du dépôt : `python3 -m http.server 8000`, puis `http://localhost:8000/cours/<slug>/`.
3. Dans Chrome (Claude in Chrome), onglet par onglet :
   - **console sans erreur** ;
   - chaque exercice auto-corrigé testé avec une réponse juste **et** une réponse fausse ;
   - « Voir la réponse » et « Comprendre la réponse » affichent le bon contenu (le corrigé de la question N, pas de la N+1) ;
   - liens § vers le texte, mots et phrases cliquables, calques ;
   - copie modèle débloquée après rédaction ;
   - Espace enseignant (`#enseignant`) : conseils et clé rapide.
4. Sans navigateur piloté : `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --enable-logging=stderr --v=0 --virtual-time-budget=4000 --dump-dom "http://localhost:8000/cours/<slug>/#<onglet>"`, en cherchant `CONSOLE` dans la sortie d'erreur.
