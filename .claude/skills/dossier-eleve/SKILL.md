---
name: dossier-eleve
description: Rédiger le dossier élève d'un cours (sources/template.html et sources/notes.json) : objectifs, avant la lecture, texte annoté, compréhension, vocabulaire, grammaire, analyse, productions écrite et orale, corrigés. À employer pour écrire ou réviser le contenu élève d'un cours.
---

# Dossier élève

Fichier : `cours/<slug>/sources/template.html`, à partir du squelette copié du modèle. Avant d'écrire, lire :
- `cours/la-parure/sources/template.html` : la référence de ton, de densité et de forme ;
- `docs/conventions.md` : le balisage lu par le site ;
- `docs/methode.md` §2 : le contenu attendu de chaque section.

## Règles de rédaction

- Remplacer **tous** les `[À RÉDIGER : …]`. Garder les commentaires de convention du squelette (ils ne s'impriment pas).
- Garder tels quels les commentaires de sections `<!-- ==== NOM ==== -->`, les classes et la forme des titres (« Exercice N — … », « Explication N — … », « Activité N — … », « Sujet N — … »).
- Chaque question renvoie au texte par § ; noter les questions d'approfondissement `<span class="tag c1">C1</span>`.
- Les exercices de langue partent de phrases **du texte**, recopiées exactement (vérifier dans `paras.json`).
- Les citations analysées sont en `<i>« … »</i>`, au caractère près : c'est ce qui les rend cliquables dans l'onglet Analyse.
- Écrire `'` ou `’` indifféremment : `construire.py` applique la typographie française.

## Ordre de travail

1. **Notes du texte** (`sources/notes.json`) : `[§, "extrait exact", "<b>mot</b> : explication."]`. Mots rares, réalités d'époque, lieux. Un extrait introuvable bloque `construire.py`.
2. **Avant la lecture** : biographie et contexte **utiles à la lecture** (pas une encyclopédie), genre, activité d'anticipation.
3. **Compréhension** :
   - questions globales, puis questions par partie (le titre `<h4>` donne les §) ;
   - vrai/faux : chaque affirmation se justifie par une citation précise ;
   - schéma narratif.
   Noter pour chaque question la plage de § : elle ira dans `QUESTIONS_PAR`.
4. **Vocabulaire** : glossaire (30 à 50 mots : sens dans le texte, pas sens général), puis 5 ou 6 exercices de types variés.
5. **Grammaire** : 3 à 5 points que le texte illustre vraiment. Pour chacun, un rappel bref, puis des exercices du plus guidé au plus libre.
6. **Analyse** :
   - méthode de l'explication linéaire ;
   - explication 1 guidée (souvent l'incipit) et explication 2 à préparer (souvent le dénouement), en mouvements avec citations ;
   - axes transversaux ;
   - sujets C1 dans la dernière `.box.gold`.
7. **Productions** : 2 ou 3 sujets écrits (récit, point de vue, essai) avec un nombre de mots ; activités orales variées ; deux grilles /25.
8. **Corrigés** : réponses courtes de tout ce qui est fermé, au format décrit dans les conventions (`<p><b>Ex. N.</b> …</p>`).
9. **Pour aller plus loin**.

## Vérification

- `python3 outils/construire.py cours/<slug> --sans-pdf` passe (sections présentes, notes trouvées).
- `grep -c "À RÉDIGER" cours/<slug>/sources/template.html` renvoie 0.
- Mettre à jour `comprehension.questions` dans `data/exercices.js` avec le nombre réel de questions.
