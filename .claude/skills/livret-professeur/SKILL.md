---
name: livret-professeur
description: Rédiger le livret du professeur d'un cours (sources/teacher_body*.html) : réponses complètes, « Pourquoi ? », conseils pédagogiques, explication rédigée, plans C1, copies modèles, grilles à descripteurs, annexes ; puis les reformulations pour l'élève (site_rewrites.py). À employer après le dossier élève, ou pour réviser les corrigés.
---

# Livret du professeur

Fichiers : `cours/<slug>/sources/teacher_body1.html` à `teacher_body3.html` (ils sont concaténés dans l'ordre ; on peut les découper autrement, mais en gardant les sections). Référence : `cours/la-parure/sources/teacher_body*.html`.

Le livret suit **exactement** l'ordre et la numérotation du dossier élève : relire `template.html` en entier avant d'écrire.

## Pour chaque question ou exercice

```html
<p class="q">N. Énoncé repris du dossier</p>            <!-- compréhension -->
<h4>Exercice N — Titre identique au dossier</h4>        <!-- vocabulaire, grammaire -->
<div class="answer"><div class="box-title">Réponse</div>…</div>
<div class="why"><div class="box-title">Pourquoi ?</div>…</div>
<div class="tip"><div class="box-title">Conseil pédagogique</div>…</div>   <!-- si utile -->
```

- **Réponse** : complète, avec citations exactes et §. Pour les exercices fermés, toutes les réponses acceptables.
- **Pourquoi ?** : où se trouve l'information, quel raisonnement suivre, quelle erreur est fréquente et pourquoi. C'est ce que l'élève qui travaille seul lit dans « Comprendre la réponse » : c'est le cœur de la valeur du site.
- **Conseil pédagogique** : mise en œuvre, durée, différenciation B2 et C1. Ces encadrés sont regroupés dans l'Espace enseignant du site.

## Contenus propres au livret

- **Mode d'emploi** : correspondance entre dossier et livret, différenciation B2 et C1.
- **Vrai/faux** : tableau à 3 colonnes ; la 3e donne la justification et le piège.
- **Grammaire, exercice de conjugaison** : un tableau qui justifie chaque verbe (temps, raison). Le site l'affiche après vérification.
- **Analyse** :
  - l'explication à préparer, **entièrement rédigée** (introduction, mouvements, conclusion), sous un `<h3>` qui contient le mot de `corrigeRedaction` ;
  - les plans des sujets C1 (`<h3>Plans…</h3>`) ;
  - les éléments de réponse pour la frise et les tableaux.
- **Production écrite** : pour chaque sujet, les critères de réussite, puis une **copie modèle** `.model`, au niveau visé, commentée. Grille à descripteurs B2 / C1.
- **Production orale** : conseils de lecture, exemples de répliques, tableau d'arguments avec citations, plans de monologue, descripteurs.
- **Annexes** :
  - Annexe 1 : clé rapide des réponses fermées, sur une page ;
  - Annexe 2 : notions littéraires utilisées, avec un exemple tiré du texte (ce tableau s'affiche sur le site).

## Reformulations pour le site (`sources/site_rewrites.py`)

Le site montre les explications du livret à l'élève. Les phrases adressées au professeur (« Faites remarquer », « Notez au tableau », « les apprenants ») doivent devenir des phrases adressées à l'élève. Chaque entrée `(ancien, nouveau)` doit apparaître **une seule fois** dans le livret. Pour les repérer :
`grep -n -i "faites\|vos élèves\|apprenants\|en classe\|au tableau\|demandez" cours/<slug>/sources/teacher_body*.html`

## Vérification

- `python3 outils/construire.py cours/<slug> --sans-pdf` passe (les reformulations s'appliquent).
- Chaque numéro du dossier a sa réponse dans le livret (compter les `p.q` et les `Exercice N`).
- Les citations sont vérifiées par l'agent `verificateur-texte`.
