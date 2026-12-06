---
name: nouveau-cours
description: Créer un cours complet (dossier élève PDF, livret du professeur PDF, site interactif) sur un texte de la littérature française classique, sur le modèle de « La Parure ». À employer dès qu'on demande un nouveau cours, une nouvelle étude de texte, ou « le même cours que La Parure pour … ».
---

# Nouveau cours

Orchestration des six phases. Chaque phase se termine par une vérification. Le cours de référence est `cours/la-parure/`, et les conventions sont dans `docs/conventions.md`.

Tenir une liste de tâches (une par phase) et la mettre à jour au fil du travail : un cours représente plusieurs heures de travail.

## Phase 1 : le texte

1. Si l'utilisateur n'a pas choisi de texte, proposer 3 textes adaptés (domaine public, 1 500 à 5 000 mots, intérêt FLE B2–C1, voir `docs/methode.md` §1), avec une phrase de justification chacun.
2. Créer le cours :
   `python3 outils/nouveau_cours.py <slug> --titre "…" --auteur "…" --genre <genre>`
3. Récupérer le texte :
   `python3 outils/recuperer_texte.py chercher "<titre> <auteur>"` pour trouver la page. Préférer l'édition originale ou la première édition en recueil.
   `python3 outils/recuperer_texte.py page "<titre exact de la page>" cours/<slug>`
4. Relire `sources/paras.json` du début à la fin :
   - retirer les titres, signatures et notes de l'éditeur ;
   - vérifier les dialogues (un § par réplique, tiret « — ») ;
   - placer les séparateurs de parties `"⁂"`. Si le texte n'a pas de séparateurs, découper selon la structure du récit et le signaler à l'utilisateur.
5. Remplir `data/cours.js` : parution, source, sourceLongue, credit, durée. **Vérifier les dates** (première publication en revue ou en journal, recueil, éditeur) sur Wikisource ou data.bnf.fr.
6. `python3 outils/construire.py cours/<slug> --sans-pdf` doit indiquer le bon nombre de § et de parties.

**Point d'étape avec l'utilisateur** : texte, nombre de §, découpage en parties, et les grandes lignes du cours (points de grammaire, axes d'analyse, sujets d'écriture envisagés). C'est le seul moment où ses choix pédagogiques engagent toute la suite.

## Phase 2 : dossier élève

Skill `dossier-eleve`. Écrire `sources/template.html` (et `sources/notes.json`).

## Phase 3 : livret du professeur

Skill `livret-professeur`. Écrire `sources/teacher_body1.html` à `teacher_body3.html` et `sources/site_rewrites.py`.

## Phase 4 : PDF

1. `python3 outils/construire.py cours/<slug>`
2. Reporter dans `data/cours.js` les nombres de pages affichés.
3. Relire les deux PDF avec l'outil Read, par lots de 10 à 20 pages : couverture, sauts de page, tableaux coupés, notes du texte, accents, typographie. Corriger les sources et relancer jusqu'à obtenir un rendu propre.

## Phase 5 : site

Skill `site-interactif`.

## Phase 6 : contrôle et publication

1. `python3 outils/verifier_cours.py cours/<slug>` : 0 erreur.
2. Lancer en parallèle les agents `verificateur-texte` (citations et §) et `relecteur-pedagogique` (cohérence, niveau, corrigés). Corriger ce qu'ils signalent.
3. Skill `publier-cours`. Push seulement avec l'accord de l'utilisateur.

## Fin

Faire un compte rendu à l'utilisateur :
- les liens (local, et en ligne s'il y a eu publication) ;
- les volumes (§, questions, exercices, pages des PDF) ;
- ce qui reste éventuellement à affiner.
