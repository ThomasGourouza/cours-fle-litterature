# Études de texte interactives : littérature française classique (FLE B2–C1)

Un atelier pour fabriquer, avec Claude Code, des cours complets d'étude de texte sur des classiques français du domaine public. Chaque cours comprend :

- un **dossier élève** (PDF) : texte intégral annoté, compréhension, vocabulaire, grammaire, analyse, productions écrite et orale, corrigés ;
- un **livret du professeur** (PDF) : réponses complètes et expliquées, conseils, explication rédigée, copies modèles, grilles ;
- un **site interactif** qui reprend tout le contenu des deux PDF : texte cliquable, exercices auto-corrigés, « Comprendre la réponse », éditeur, minuteur, progression enregistrée dans le navigateur.

**Site en ligne :** https://thomasgourouza.github.io/cours-fle-litterature/

## Cours

| Cours | Auteur | Genre | Lien |
|---|---|---|---|
| La Parure | Guy de Maupassant | conte (1884) | [cours/la-parure](https://thomasgourouza.github.io/cours-fle-litterature/cours/la-parure/) |
| Jeannot et Colin | Voltaire | conte philosophique (1764) | [cours/jeannot-et-colin](https://thomasgourouza.github.io/cours-fle-litterature/cours/jeannot-et-colin/) |

## Créer un cours

Ouvrir Claude Code dans ce dossier et demander, par exemple : « Crée un cours sur *Le Horla* de Maupassant ». Le skill `nouveau-cours` conduit les six phases : texte, dossier élève, livret, PDF, site, publication. Le rôle, les règles et la méthode sont décrits dans [`CLAUDE.md`](CLAUDE.md).

Les commandes sous-jacentes :

```
python3 outils/nouveau_cours.py le-horla --titre "Le Horla" --auteur "Guy de Maupassant" --genre nouvelle
python3 outils/recuperer_texte.py page "<page Wikisource>" cours/le-horla
python3 outils/construire.py cours/le-horla       # PDF + données du site
python3 outils/verifier_cours.py cours/le-horla
```

Prérequis : Python 3, Node.js (vérifications), Google Chrome (génération des PDF).

## Organisation

```
CLAUDE.md            rôle, règles, méthode (lu par Claude Code)
.claude/skills/      nouveau-cours, dossier-eleve, livret-professeur, site-interactif, publier-cours
.claude/agents/      verificateur-texte, relecteur-pedagogique
docs/                methode.md, conventions.md (balisage lu par le site), charte.md
modele/              gabarit d'un cours : moteur du site + squelettes des sources
cours/               un dossier par cours, et catalogue.json (page d'accueil)
outils/              scripts Python
index.html           page d'accueil (liste des cours publiés)
```

## Lancer en local

```
python3 -m http.server 8000
```

Ouvrir ensuite http://localhost:8000. Chaque cours fonctionne aussi seul, en ouvrant son `index.html`.

Textes : domaine public, d'après Wikisource.
