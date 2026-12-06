/* Phrases clés cliquables : analyse tirée des explications de texte du dossier et du livret.
   quote : extrait EXACT du paragraphe (vérifié par outils/verifier_cours.py). Exemple : cours/la-parure/data/annotations.js. */
window.ANNOTATIONS = [
  // { id: "a1", par: 1, quote: "extrait exact", titre: "…", notions: ["anaphore"], analyse: "…" },
];

/* Paragraphes liés à chaque question de compréhension : { n° de question: [premier §, dernier §] } */
window.QUESTIONS_PAR = {
  1: [1, 3], 2: [1, 3], 3: [1, 3], 4: [1, 1]
};

/* Calques de lecture (onglet « Le texte ») : voir docs/conventions.md. */
window.CALQUES = {
  titresParties: ["[À RÉDIGER : titre de la partie I]", "[À RÉDIGER : titre de la partie II]"],
  champ1: "[À RÉDIGER : Champ lexical de …]",
  champ2: "[À RÉDIGER : Champ lexical de …]",
  luxe: [],               // formes du champ 1
  misere: [],             // formes du champ 2
  ps: [],                 // formes du passé simple
  conditionnels: [],      // formes en -ait/-aient qui sont des conditionnels
  pasImparfait: ["fait", "sait"],
  pasPlusQueParfait: [],
  dil: []                 // [{ par, quote }]
};
