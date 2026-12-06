/* Lexique du texte : glossaire du dossier, notes du texte et compléments.
   { id, mot, forms: [formes exactes repérées dans le texte], par: [§], def, ex }
   Exemple complet : cours/la-parure/data/lexique.js. */
window.LEXIQUE = [
  { id: "exemple", mot: "[À RÉDIGER]", forms: [], par: [1], def: "[À RÉDIGER]", ex: "" }
];

/* Notions littéraires (livret, annexe 2) : clés utilisées par ANNOTATIONS[].notions */
window.NOTIONS = {
  anaphore: { nom: "Anaphore", def: "Répétition d’un mot en début de phrases ou de segments." },
  enumeration: { nom: "Énumération / accumulation", def: "Suite de termes de même nature." },
  gradation: { nom: "Gradation", def: "Énumération d’intensité croissante (ou décroissante)." },
  hyperbole: { nom: "Hyperbole", def: "Exagération expressive." },
  antithese: { nom: "Antithèse", def: "Opposition de deux idées dans un même passage." },
  oxymore: { nom: "Oxymore", def: "Association de deux termes de sens opposés ou inattendus." },
  personnification: { nom: "Personnification", def: "Attribuer des traits humains à une chose." },
  focalisation: { nom: "Focalisation interne / zéro", def: "Récit vu par un personnage / par un narrateur qui sait tout." },
  dil: { nom: "Discours indirect libre", def: "Pensées d’un personnage intégrées au récit sans verbe introducteur, avec les temps du récit mais le ton du personnage." },
  ellipse: { nom: "Ellipse / sommaire / scène", def: "Temps passé sous silence / raconté en résumé / raconté au rythme réel (dialogue)." },
  ironie: { nom: "Ironie dramatique", def: "Le lecteur (ou un personnage) sait ce qu’un autre ignore." },
  chute: { nom: "Chute", def: "Fin brève et inattendue qui renverse le sens du récit." },
  reel: { nom: "Effet de réel", def: "Détail concret qui donne l’illusion de la réalité." },
  verite: { nom: "Présent de vérité générale", def: "Présent qui énonce une idée valable en tout temps ; il fait entendre la voix du narrateur." }
};
