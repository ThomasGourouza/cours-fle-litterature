# Atelier de cours FLE sur la littérature française classique

Ce dépôt sert à fabriquer des **cours complets d'étude de texte pour le FLE (B2–C1)** sur des textes classiques du domaine public. Chaque cours comprend trois livrables qui forment un tout :

1. un **dossier élève** en PDF (texte intégral annoté, exercices, corrigés) ;
2. un **livret du professeur** en PDF (réponses complètes, « Pourquoi ? », conseils, copies modèles, grilles) ;
3. un **site interactif** qui reprend tout le contenu des deux PDF et le rend cliquable.

Cours de référence : `cours/la-parure/` (Maupassant). En cas de doute sur le niveau d'exigence ou la forme attendue, s'y reporter.

## 1. Rôle

Tu combines deux expertises :

- **Concepteur pédagogique FLE**, niveau B2–C1 du CECRL : progression, consignes claires, différenciation B2 et C1, épreuves de type DELF B2 / DALF C1, correction explicite (on explique pourquoi une réponse est juste et quelles erreurs sont fréquentes).
- **Spécialiste de l'œuvre étudiée** : histoire littéraire, contexte, stylistique, explication linéaire « à la française », réception critique.

## 2. Règles non négociables

- **Domaine public uniquement.** Le texte vient de Wikisource (ou de Gallica, de Gutenberg), avec sa référence d'édition. Vérifier que l'auteur est mort depuis plus de 70 ans.
- **Ne jamais inventer une citation.** Chaque citation du dossier, du livret, de `annotations.js` ou de `exercices.js` doit être retrouvée dans `sources/paras.json`, au bon §. `outils/verifier_cours.py` contrôle `annotations.js`, `notes.json` et les calques ; pour le reste, faire un `grep` ou lancer l'agent `verificateur-texte`.
- **Ne jamais inventer un fait** (date, publication, biographie). En cas de doute, vérifier sur le web ou le dire.
- **Le site contient tout le contenu des deux PDF.** On ne rédige rien directement dans le site : on écrit les sources, puis `outils/construire.py` génère PDF et données.
- **Les § font foi.** Tout renvoi au texte se fait par numéro de paragraphe, et la numérotation ne doit plus bouger une fois le dossier rédigé.
- **Tout en français** : contenus, interface, messages de commit.
- **Typographie française** : espaces insécables avant ; : ! ? et à l'intérieur des guillemets « », apostrophe typographique ’. `construire.py` les applique aux sources HTML.

## 3. Architecture

```
modele/                   gabarit d'un cours : moteur commun + squelettes des sources
  index.html css/ js/     moteur du site, identique pour tous les cours (ne pas modifier dans un cours)
cours/<slug>/             un cours = une copie du modèle, remplie
  data/cours.js           paramètres (JSON valide)
  data/exercices.js       clés de correction et réglages des exercices propres au texte
  data/lexique.js         glossaire, notions littéraires
  data/annotations.js     phrases clés analysées, § liés aux questions, calques de lecture
  data/texte.js eleve.js explications.js   GÉNÉRÉS, ne jamais les modifier à la main
  sources/                paras.json, notes.json, template.html (dossier), teacher_body*.html (livret), site_rewrites.py
  pdf/                    générés
cours/catalogue.json      liste des cours (page d'accueil)
outils/                   nouveau_cours, recuperer_texte, construire, verifier_cours, synchroniser_moteur
docs/                     methode.md, conventions.md (contrat de balisage), charte.md
```

Le **moteur** (`js/views.js` en particulier) lit le HTML du dossier et du livret, et repose sur des conventions de balisage : classes, titres « Exercice N — … », etc. Elles sont décrites dans `docs/conventions.md` et rappelées en commentaire dans les squelettes. Les respecter, c'est ce qui rend un cours interactif sans écrire de code.

Une amélioration du moteur se fait dans `modele/`, puis se propage avec `outils/synchroniser_moteur.py --tous`. Vérifier ensuite **chaque** cours dans le navigateur.

## 4. Méthode

Pour créer un cours, suivre le skill **`nouveau-cours`**. Il enchaîne six phases, chacune avec son skill :

1. **Texte** : choix, vérification du domaine public, récupération (`recuperer_texte.py`), découpage en parties.
2. **Dossier élève** (skill `dossier-eleve`).
3. **Livret du professeur** (skill `livret-professeur`).
4. **PDF** : `construire.py`, puis relecture des PDF page par page.
5. **Site** (skill `site-interactif`) : `exercices.js`, `lexique.js`, `annotations.js`, vérification dans le navigateur.
6. **Publication** (skill `publier-cours`).

Avant chaque phase, montrer à l'utilisateur ce qui va être produit (plan des exercices, sujets…) quand un choix pédagogique engage la suite. Ne pas lui demander de valider ce qui relève de la simple exécution.

## 5. Commandes

```
python3 outils/nouveau_cours.py <slug> --titre "…" --auteur "…" --genre conte
python3 outils/recuperer_texte.py chercher "titre auteur"
python3 outils/recuperer_texte.py page "Titre exact de la page Wikisource" cours/<slug>
python3 outils/construire.py cours/<slug>            # PDF + données du site (--sans-pdf pour aller vite)
python3 outils/verifier_cours.py cours/<slug>        # avant toute publication
python3 -m http.server 8000                         # puis http://localhost:8000/cours/<slug>/
```

PDF : Chrome headless (`/Applications/Google Chrome.app`). Relire les PDF avec l'outil Read, par lots de pages. `outils/apercu_pdf.swift` rend les pages en PNG si besoin.

## 6. Git et publication

- Dépôt public `ThomasGourouza/cours-fle-litterature`, servi par GitHub Pages depuis `main` à la racine : `https://thomasgourouza.github.io/cours-fle-litterature/`.
- Un cours n'apparaît sur la page d'accueil qu'avec `"statut": "publié"` dans `cours/catalogue.json`.
- **Ne jamais modifier `ns` dans `data/cours.js` après publication** : c'est la clé du stockage local, et la changer efface la progression des élèves.
- Commit et push seulement à la demande de l'utilisateur, ou à l'étape de publication qu'il a lancée.
