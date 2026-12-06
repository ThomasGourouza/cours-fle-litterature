/* Configuration des exercices propres au texte, lue par js/views.js (le moteur ne change pas d'un cours à l'autre).
   Clés ex1, ex2… = « Exercice N » du dossier élève. Exemple complet : cours/la-parure/data/exercices.js.
   Types : classement, association, trous, tableau, colonnes, texte, temps, conjugaison, liste (docs/conventions.md). */
window.EXOS = {
  cartes: {
    avant: "Biographie, contexte, anticipation", texte: "Texte intégral annoté et cliquable",
    comprehension: "Questions, vrai/faux, schéma narratif", vocabulaire: "Glossaire, cartes mémoire, exercices",
    grammaire: "[À RÉDIGER : points de grammaire]", analyse: "Explications linéaires, axes de lecture",
    ecrit: "Sujets, éditeur, copies modèles", oral: "Lecture, jeu de rôle, débat, minuteur",
    corriges: "Tous les corrigés du dossier", plus: "Lectures et ressources"
  },
  comprehension: {
    questions: 4,                     // nombre total de questions (ol.qlist)
    titres: { question: 3 },          // question au tableau « un titre par partie » (ou supprimer la clé)
    vf: ["F", "V"],                   // clé du tableau « Affirmation »
    schema: true
  },
  vocabulaire: {
    exercices: {
      ex1: { type: "classement", classes: [{ label: "[À RÉDIGER : champ 1]", mots: ["[À RÉDIGER : mot A]"] }, { label: "[À RÉDIGER : champ 2]" }] },
      ex2: { type: "association", solution: [1, 0] },
      ex3: { type: "trous", banque: true, reponses: [["[À RÉDIGER : mot]"], ["[À RÉDIGER : mot]"]] },
      ex4: { type: "tableau", reponses: [["[À RÉDIGER]"]] },
      ex5: { type: "colonnes", colonnes: { 2: "Courant", 3: "Soutenu" } },
      ex6: { type: "texte", placeholder: "Vos phrases avec les expressions…" }
    }
  },
  grammaire: {
    blocs: [],                        // blocs sans « Exercice N » : { cle, eleve: "regex H3", livret: "regex H4" }
    exercices: {
      ex1: { type: "temps", extrait: [1, 2], placeholder: "Passé simple : … / Imparfait : …" },
      ex2: { type: "conjugaison", reponses: [["fut"], ["partit"]], notes: {} },
      ex3: { type: "texte" },
      ex4: { type: "liste" }
    }
  },
  analyse: {
    explications: [
      { id: "exp1", h3: "Explication 1", de: 1, a: 2 },
      { id: "exp2", h3: "Explication 2", de: 2, a: 3, redaction: { min: 120, cle: "ana:exp2", sujet: "Votre explication" } }
    ],
    corrigeRedaction: "Explication 2",   // mot du H3 (corrigés élève et livret) qui porte la rédaction
    frise: { parties: [1, 2], note: "" } // partie visée par chaque case de .timeline
    // chiffres: { tableau: "regex de l'en-tête", donnees: [["libellé", nombre]], note: "", label: "" }
  },
  ecrit: {
    outils: ["Soudain", "aussitôt", "le lendemain", "Certes", "cependant", "en effet", "par conséquent", "néanmoins"],
    limites: [[300, 400], [300, 400]]
  },
  oral: {
    minuteur: [["10 min", 600], ["30 min", 1800], ["5 min", 300], ["2 min", 120]],
    aide: "Minuteur : 10 min de préparation pour le jeu de rôle, 30 min pour le débat.",
    labels: { 1: "Conseils de lecture", 2: "Voir des exemples de répliques", 3: "Voir des arguments et citations" },
    ecoute: null,                     // { activite: "1", label: "Écouter le passage (§ a–b)", de: a, a: b }
    notes: { 3: { cle: "oral:debat", placeholder: "Mes trois arguments (avec citations)…" } }
  }
};
