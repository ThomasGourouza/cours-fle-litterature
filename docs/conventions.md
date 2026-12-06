# Conventions : ce que le moteur attend des sources

Le site n'a aucun contenu codé en dur. `js/views.js` découpe le HTML du dossier élève (`ELEVE`) et du livret (`EXPL`) selon les conventions ci-dessous, puis applique les réglages de `data/exercices.js`. Si une convention n'est pas respectée, l'exercice s'affiche quand même, mais sans interactivité (zone de texte par défaut) ou sans corrigé.

## Sections

Les sections sont délimitées par des commentaires `<!-- ============ NOM ============ -->` (au moins un `=` de chaque côté).

| Dossier élève (`template.html`) | Livret (`teacher_body*.html`) | Onglet |
|---|---|---|
| COUVERTURE | COUVERTURE | (PDF seulement) |
| SOMMAIRE / OBJECTIFS | MODE D'EMPLOI | Accueil / Espace enseignant |
| AVANT LA LECTURE | 0. AVANT LA LECTURE | Avant la lecture |
| TEXTE (`{{TEXTE}}`, `{{NOTES}}`) | TEXTE (`{{TEXTE}}`) | Le texte |
| 1. COMPRÉHENSION … 6. PRODUCTION ORALE | idem | un onglet chacun |
| CORRIGÉS | ANNEXES | Corrigés / Espace enseignant (clé rapide) |
| POUR ALLER PLUS LOIN | | Pour aller plus loin |

Clés remplies depuis `data/cours.js` : `{{TITRE}} {{TITRE_MAJ}} {{AUTEUR}} {{AUTEUR_COURT}} {{NIVEAU}} {{NIVEAU_PDF}} {{PARUTION}} {{SOURCE}} {{SOURCE_LONGUE}} {{DUREE}}`.

## Dossier élève

- **Sommaire** : `ol.toc` de 10 `<li>`, dans l'ordre des onglets. Le premier tableau (déroulement) transforme en liens les mots Compréhension, Grammaire, Explication linéaire, Production orale, production écrite, Glossaire.
- **Avant la lecture** : les `<li>` de `.box.gold ol` reçoivent une zone de réponse.
- **Compréhension** :
  - questions dans des `ol.qlist`, numérotées en continu avec `start="N"` ;
  - une question peut contenir un tableau « un titre par partie », déclaré dans `comprehension.titres` ;
  - tableau dont l'en-tête contient **Affirmation** : vrai/faux, clé dans `comprehension.vf` ;
  - schéma narratif : `.schema` avec un `<div>` par étape.
- **Vocabulaire** : le premier tableau est le glossaire (remplacé par `LEXIQUE`). Exercices titrés `<h4>Exercice N — …</h4>`.
- **Grammaire** : exercices `<h4>Exercice N — …</h4>`. Un bloc sans numéro (ex. « B. Le plus-que-parfait ») est déclaré dans `grammaire.blocs`.
- **Analyse** :
  - `<h3>Explication N — …</h3>` : le texte qui suit s'affiche à côté de l'extrait (§ de… à…), et les `<i>« citations »</i>` deviennent cliquables ;
  - `<h3>Axes …</h3>` : chaque `<h4>` qui suit devient un panneau dépliable ;
  - `.timeline` : une case par partie ;
  - la dernière `.box.gold` (sujets) reçoit une zone de travail et les plans du livret.
- **Production écrite** : une `.box` par sujet, enfant direct de la section. Le dernier tableau est la grille d'auto-évaluation.
- **Production orale** : `<h3>Activité N — …</h3>` ; `<h3>Grille …</h3>` avec son tableau.
- **Corrigés** :
  - `ol` (avec `start`) pour les questions ;
  - `<p><b>Ex. N.</b> …</p>` sous `<h3>2. Vocabulaire</h3>` et `<h3>3. Grammaire</h3>` ;
  - sous « 1. Compréhension », un `<h4>C. …</h4>` (vrai/faux) et un `<h4>D. …</h4>` (schéma) ;
  - le `<h3>` qui contient le mot de `analyse.corrigeRedaction` porte les éléments de réponse de l'explication à rédiger.

## Livret

- Encadrés : `.answer` (Réponse), `.why` (Pourquoi ?), `.tip` (Conseil pédagogique, regroupé dans l'Espace enseignant), `.model` (copie modèle).
- Compréhension : `<p class="q">N. …</p>`, puis les encadrés. `<h3>…Vrai ou faux…</h3>` contient un tableau dont la 3e colonne donne la justification. `<h3>…Schéma…</h3>`.
- Avant la lecture : `<h4>N. …</h4>` par question.
- Vocabulaire et grammaire : `<h4>Exercice N — …</h4>`, avec les mêmes numéros que le dossier.
- Analyse :
  - `<h3>` contenant le mot de `corrigeRedaction` : explication rédigée, débloquée après rédaction par l'élève ;
  - `<h3>Plans…</h3>` ;
  - `<h3>…éléments de réponse…</h3>`.
- Production écrite : `<h3>Sujet N — …</h3>`, critères puis `.model` ; `<h3>Grille…</h3>`.
- Production orale : `<h3>Activité N — …</h3>`, `<h3>Grille…</h3>`.
- Annexes : `<h2>Annexe 1 — …</h2>` (clé rapide), `<h2>Annexe 2 — …</h2>` (notions : 2e tableau, affiché dans l'onglet Analyse).

`sources/site_rewrites.py` reformule pour l'élève les phrases du livret qui s'adressent au professeur (« Faites remarquer que… » devient « Remarquez que… »). Le PDF n'est pas modifié.

## data/cours.js (JSON valide)

| Clé | Rôle |
|---|---|
| `slug` | identifiant (= nom du dossier) |
| `titre`, `auteur`, `genre`, `niveau` | affichage ; `genre` sert au bouton « Lire le {genre} » |
| `ns` | préfixe du stockage local. **Ne plus le changer après publication.** |
| `initiale` | lettre de l'icône d'onglet |
| `parution`, `source`, `sourceLongue`, `credit` | lignes de référence (HTML court autorisé : `<i>`) |
| `duree`, `description` | accueil, balise meta |
| `pdf.eleve` / `pdf.prof` | `fichier` (chemin) et `pages` (affiché sur l'accueil ; `construire.py` indique la valeur) |

## data/exercices.js : types d'exercices

| Type | Balisage attendu dans le bloc de l'exercice | Réglages |
|---|---|---|
| `classement` | `p.cit` : mots séparés par ` · ` | `classes: [{label, mots?}]` ; la classe sans `mots` reçoit le reste |
| `association` | `.grid2` avec deux `ol` | `solution: [i → index à droite]` |
| `trous` | `ol > li` contenant `……` | `reponses: [[acceptées]]`, `notes: {i: "…"}`, `banque: true` (mots dans `p.small` « Mots : a · b »), `label` |
| `tableau` | cases `<td>` contenant `…` | `reponses`, `label` |
| `colonnes` | tableau, colonnes libres | `colonnes: {index: "libellé"}` |
| `texte` | rien | `placeholder` |
| `temps` | rien (ajoute un extrait aux temps colorables) | `extrait: [§ début, § fin]`, `placeholder` |
| `conjugaison` | `.box.grey` avec `(infinitif) ……` | `reponses`, `notes` ; le tableau du livret sert de justification |
| `liste` | dernière `ol` du bloc | une zone de texte par `<li>` |

Autres réglages : `cartes` (sous-titres de l'accueil), `comprehension` (`questions`, `titres`, `vf`, `schema`), `analyse` (`explications`, `corrigeRedaction`, `frise`, `chiffres`), `ecrit` (`outils`, `limites`), `oral` (`minuteur`, `aide`, `labels`, `ecoute`, `notes`).

## data/annotations.js

- `ANNOTATIONS` : `{id, par, quote, titre, notions: [clés de NOTIONS], analyse}`. `quote` est un extrait **exact** du §.
- `QUESTIONS_PAR` : `{n° de question: [§ début, § fin]}`. Le lecteur relie les § aux questions, et chaque question affiche un lien « Voir § … ». `[1, dernier §]` signifie « tout le texte » : dans ce cas, pas de lien.
- `CALQUES` :
  - `titresParties` : un titre par partie ;
  - `champ1` / `champ2` : libellés des deux champs lexicaux, dont les formes vont dans `luxe` / `misere` (identifiants internes, quel que soit le champ) ;
  - `ps` : formes du passé simple ;
  - `conditionnels`, `pasImparfait`, `pasPlusQueParfait` : exceptions au repérage automatique de l'imparfait (-ait, -aient) et du plus-que-parfait ;
  - `dil` : `[{par, quote}]` pour le discours indirect libre.

## data/lexique.js

`LEXIQUE` : `{id, mot, forms: [formes exactes à souligner dans le texte], par: [§], def, ex}`. `NOTIONS` : `{clé: {nom, def}}`.
