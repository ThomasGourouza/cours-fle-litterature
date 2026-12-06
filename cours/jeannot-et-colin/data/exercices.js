/* Configuration des exercices propres au texte, lue par js/views.js (le moteur ne change pas d'un cours à l'autre).
   Clés ex1, ex2… = « Exercice N » du dossier élève. Exemple complet : cours/la-parure/data/exercices.js.
   Types : classement, association, trous, tableau, colonnes, texte, temps, conjugaison, liste (docs/conventions.md). */
window.EXOS = {
  cartes: {
    avant: "Voltaire, les Lumières, le conte philosophique", texte: "Texte intégral annoté et cliquable",
    comprehension: "31 questions, vrai/faux, schéma narratif", vocabulaire: "Glossaire, cartes mémoire, 6 exercices",
    grammaire: "Temps du récit, discours rapporté, subjonctif, négation", analyse: "Explications linéaires, axes de lecture",
    ecrit: "3 sujets, éditeur, copies modèles", oral: "Lecture, jeux de rôle, débat, monologue, minuteur",
    corriges: "Tous les corrigés du dossier", plus: "Lectures et ressources"
  },
  comprehension: {
    questions: 31,
    titres: { question: 4 },
    vf: ["F", "F", "F", "F", "F", "V", "F", "F", "V", "F"],
    schema: true
  },
  vocabulaire: {
    exercices: {
      ex1: { type: "classement", classes: [
        { label: "Le monde de l’apparence", mots: ["habit de velours", "miroir", "pompe", "marquisat", "bel air", "carrosse", "vaudevilles", "régiment", "beau monde"] },
        { label: "Le monde du travail" }] },
      ex2: { type: "association", solution: [4, 6, 2, 7, 3, 5, 1, 0] },
      ex3: { type: "trous", banque: true, reponses: [["gouverneur"], ["arbitre"], ["bel esprit"], ["créanciers"], ["à point nommé"], ["éperdument"], ["subjuguer"], ["parvenir"]] },
      ex4: { type: "tableau", reponses: [["méprisant", "méprisable", "méprisé"], ["ignorer"], ["l’éblouissement", "éblouissement", "un éblouissement"], ["la trahison", "trahison", "une trahison"], ["ruiner"], ["la consolation", "consolation", "une consolation"], ["l’abandon", "abandon", "un abandon"], ["abandonné", "abandonnée", "abandonné(e)"]] },
      ex5: { type: "colonnes", colonnes: { 2: "Sens dans le texte", 3: "Sens courant aujourd’hui" } },
      ex6: { type: "texte", placeholder: "Pour chaque expression : son sens, puis une phrase personnelle…" }
    }
  },
  grammaire: {
    blocs: [],
    exercices: {
      ex1: { type: "temps", extrait: [3, 3], placeholder: "Passé simple : … / Imparfait : … / Présent : … / Effet : …" },
      ex2: { type: "conjugaison", reponses: [["fut"], ["fut"], ["apprit"], ["était"], ["vit"], ["avait"], ["était"], ["respirait"], ["était"], ["allait"], ["eut"], ["fit"], ["tira"], ["retourna"], ["reprirent"]],
        notes: { 0: "« était prêt » se comprend (un état), mais Voltaire choisit le passé simple : une réaction ponctuelle au départ du théatin", 1: "passé simple passif : « il fut traité »", 8: "« était cahotée » : imparfait passif", 14: "« reprenaient » se comprendrait, mais le texte raconte un changement achevé" } },
      ex3: { type: "texte", placeholder: "Verbes au présent : … / Moments du récit : … / Réécriture : …" },
      ex4: { type: "liste" },
      ex5: { type: "texte", placeholder: "Qui parle ? Indices : … / Discours direct : … / Effet : …" },
      ex6: { type: "liste" },
      ex7: { type: "trous", reponses: [["réussisse"], ["sache"], ["apprenne"], ["ait"], ["revienne"], ["ait abandonné", "l’ait abandonné"]], label: "Verbe au subjonctif" },
      ex8: { type: "liste" },
      ex9: { type: "liste" }
    }
  },
  analyse: {
    explications: [
      { id: "exp1", h3: "Explication 1", de: 6, a: 10 },
      { id: "exp2", h3: "Explication 2", de: 31, a: 33, redaction: { min: 120, cle: "ana:den", sujet: "Votre explication du dénouement" } }
    ],
    corrigeRedaction: "dénouement",
    frise: { parties: [1, 2, 3, 4], note: "La partie II, une seule conversation, occupe dix-sept paragraphes ; la ruine de la partie III tient en une journée." }
  },
  ecrit: {
    outils: ["Dès ce moment", "quelque temps après", "bientôt", "aussitôt", "enfin", "un matin", "Certes", "cependant", "en effet", "par conséquent", "d’ailleurs", "ainsi", "en outre", "néanmoins", "En définitive"],
    limites: [[300, 400], [300, 400], [450, 600]]
  },
  oral: {
    minuteur: [["5 min", 300], ["10 min", 600], ["30 min", 1800], ["7 min", 420], ["2 min", 120]],
    aide: "Minuteur : 5 min de préparation pour la lecture, 10 min pour les jeux de rôle, 30 min pour le débat ou le monologue, 5 à 7 min d’exposé.",
    labels: { 1: "Conseils de lecture", 2: "Voir des exemples de répliques", 3: "Voir des arguments et citations", 4: "Voir des plans modèles", 5: "Voir des pistes" },
    ecoute: { activite: "1", label: "Écouter le dialogue du blason (§ 19–22)", de: 19, a: 22 },
    notes: { 3: { cle: "oral:debat", placeholder: "Mes trois arguments (avec citations)…" }, 4: { cle: "oral:monologue", placeholder: "Mon plan d’exposé…" } }
  }
};
