/* Paramètres du cours : seul fichier à modifier pour les informations générales.
   Le reste du site (app.js, reader.js, tools.js, views.js, index.html) lit ces valeurs. */
window.COURS = {
  slug: "la-parure",
  titre: "La Parure",
  auteur: "Guy de Maupassant",
  genre: "conte",                         // conte, nouvelle, fable, poème, extrait de roman, scène…
  niveau: "B2–C1",
  ns: "parure:",                          // préfixe localStorage : ne jamais le changer après publication
  initiale: "P",                          // lettre de l'icône d'onglet
  parution: "Conte paru dans <i>Le Gaulois</i>, 17 février 1884",
  source: "<i>Contes du jour et de la nuit</i>, 1885",                                   // sous le titre du texte
  sourceLongue: "<i>Contes du jour et de la nuit</i>, Marpon et Flammarion, 1885, Wikisource (domaine public)",
  credit: "Guy de Maupassant, « La Parure », <i>Contes du jour et de la nuit</i>, 1885 (domaine public, Wikisource)",
  duree: "4 séances de 1 h 30 + travail personnel",
  description: "Étude interactive de « La Parure » de Guy de Maupassant (FLE B2–C1) : texte annoté, compréhension, vocabulaire, grammaire, analyse, production écrite et orale, espace enseignant.",
  pdf: {
    eleve: { fichier: "pdf/La_Parure_dossier_eleve_B2-C1.pdf", pages: 37 },
    prof: { fichier: "pdf/La_Parure_livret_professeur_B2-C1.pdf", pages: 50 }
  }
};
