---
name: publier-cours
description: Publier un cours terminé sur le site GitHub Pages de l'atelier : vérification finale, catalogue, commit, push, contrôle en ligne. À employer quand un cours est prêt, ou pour republier après une correction.
---

# Publier un cours

Site : `https://thomasgourouza.github.io/cours-fle-litterature/` (GitHub Pages, branche `main`, racine). Un cours est servi à `…/cours/<slug>/`.

## Étapes

1. **Vérification** : `python3 outils/verifier_cours.py cours/<slug>` doit afficher 0 erreur. Traiter aussi les avertissements, en particulier le nombre de pages des PDF et un moteur différent de `modele/`.
2. **PDF à jour** : `python3 outils/construire.py cours/<slug>` si une source a changé depuis la dernière génération.
3. **Catalogue** (`cours/catalogue.json`) : `"statut": "publié"`, et un `resume` d'une ou deux phrases (intrigue et contenu du cours, avec les vrais chiffres).
4. **README** de l'atelier : ajouter le cours à la liste.
5. **Commit** en français, qui décrit le cours (texte, volumes). Ne pas committer `sources/_build/` (déjà ignoré).
6. **Push** : seulement si l'utilisateur l'a demandé ou a lancé la publication. `git push origin main`.
7. **Contrôle en ligne** : Pages met une à deux minutes. Vérifier ensuite que `curl -sI https://thomasgourouza.github.io/cours-fle-litterature/cours/<slug>/` renvoie 200, puis ouvrir la page (accueil de l'atelier et cours) dans le navigateur.

## Republier après correction

Mêmes étapes. **Ne jamais changer `ns` dans `data/cours.js`** : la progression des élèves serait perdue. Si la numérotation des § change, les surlignages et notes des élèves seront décalés : l'éviter après publication, ou le signaler à l'utilisateur.
