/* Configuration des exercices propres au texte, lue par js/views.js.
   Tout ce qui dépend du texte (clés de correction, plages de §, listes de mots) est ici :
   views.js reste identique d'un cours à l'autre.
   Les clés d'exercices (ex1, ex2…) suivent la numérotation « Exercice N » du dossier élève. */
window.EXOS = {
  /* Accueil : sous-titre de chaque carte du parcours */
  cartes: {
    avant: "Biographie, contexte, anticipation", texte: "Texte intégral annoté et cliquable",
    comprehension: "31 questions, vrai/faux, schéma narratif", vocabulaire: "Glossaire, cartes mémoire, 6 exercices",
    grammaire: "Temps du récit, discours rapporté, hypothèse", analyse: "Explications linéaires, axes de lecture",
    ecrit: "3 sujets, éditeur, copies modèles", oral: "Jeux de rôle, débat, monologue, minuteur",
    corriges: "Tous les corrigés du dossier", plus: "Lectures et ressources"
  },

  comprehension: {
    questions: 31,                                   // nombre de questions numérotées (ol.qlist)
    titres: { question: 4 },                         // question dont le tableau reçoit un titre par partie (facultatif)
    vf: ["F", "V", "F", "F", "F", "F", "F", "F", "V", "F"], // clé du tableau « Affirmation » (facultatif)
    schema: true                                     // bloc .schema présent (facultatif)
  },

  /* Types disponibles : classement, association, trous, tableau, colonnes, texte,
     temps, conjugaison, liste. Un exercice absent de la liste reçoit une zone de texte. */
  vocabulaire: {
    exercices: {
      ex1: { type: "classement", classes: [
        { label: "Le luxe (le rêve)", mots: ["tentures orientales", "argenteries reluisantes", "fourrures", "bibelots inestimables", "soie ancienne", "torchères de bronze", "truite", "rivière de diamants"] },
        { label: "La pauvreté (la réalité)" }] },
      ex2: { type: "association", solution: [5, 7, 4, 6, 1, 3, 0, 2] },
      ex3: { type: "trous", banque: true, reponses: [["dot"], ["juraient", "jurent"], ["usurier"], ["pris son parti"], ["écrin"], ["Grisé"], ["nous retourner"], ["parure"]] },
      ex4: { type: "tableau", reponses: [["paré", "parée", "paré(e)"], ["ruiner"], ["un emprunt", "emprunt", "l’emprunt", "un emprunteur", "emprunteur"], ["humilier"], ["l’envie", "envie", "une envie"], ["envieux", "enviable", "envié", "envieuse"], ["le désespoir", "désespoir"], ["séduire"]] },
      ex5: { type: "colonnes", colonnes: { 2: "Courant", 3: "Soutenu" } },
      ex6: { type: "texte", placeholder: "Vos phrases avec les expressions…" }
    }
  },

  grammaire: {
    /* Blocs sans « Exercice N » : clé, titre H3 dans le dossier élève, titre H4 dans le livret */
    blocs: [{ cle: "pqp", eleve: "^\\s*B\\.", livret: "plus-que-parfait" }, { cle: "E", eleve: "^\\s*E\\.", livret: "^E\\." }],
    exercices: {
      ex1: { type: "temps", extrait: [53, 54], placeholder: "Passé simple : … / Imparfait : … / Effet du § 54 : …" },
      ex2: { type: "conjugaison", reponses: [["écoutait"], ["descendait", "descendit"], ["furent"], ["trouvèrent"], ["se mirent"], ["voyaient"], ["descendaient"], ["trouvèrent"], ["ramena"], ["remontèrent"], ["était"], ["songeait"], ["ôta"], ["s’était enveloppé", "s’était enveloppée"], ["poussa"], ["avait"]],
        notes: { 1: "« descendit » est possible", 13: "pas d’accord : COD après le verbe" } },
      ex3: { type: "texte" },
      pqp: { type: "liste" },
      ex4: { type: "liste" }, ex5: { type: "liste" },
      ex6: { type: "texte" },
      ex7: { type: "liste" }, ex8: { type: "liste" },
      ex9: { type: "trous", reponses: [["soit"], ["s’aperçoive", "ne s’aperçoive"], ["remboursions"], ["ait"], ["ait dit", "ait"]],
        notes: { 3: "ait changé (subjonctif passé)", 4: "ne lui ait pas dit" }, label: "Verbe au subjonctif" },
      E: { type: "texte" }
    }
  },

  analyse: {
    /* Explications linéaires : titre H3 du dossier, plage de §, rédaction facultative */
    explications: [
      { id: "exp1", h3: "Explication 1", de: 1, a: 6 },
      { id: "exp2", h3: "Explication 2", de: 107, a: 129,
        redaction: { min: 120, cle: "ana:den", sujet: "Votre explication du dénouement" } }
    ],
    corrigeRedaction: "dénouement",            // H3 du corrigé élève et du livret pour la rédaction ci-dessus
    frise: { parties: [1, 2, 4, 5, 6, 7], note: "La partie IV raconte une seule nuit ; la partie VI, dix ans." },
    chiffres: { tableau: "Somme", donnees: [["10 F (roses)", 10], ["400 F (robe)", 400], ["500 F (le faux)", 500], ["18 000 F (héritage)", 18000], ["36 000 F (la rivière)", 36000]],
      note: "À la même échelle, le vrai prix du bijou (500 F) est presque invisible à côté de la dette (36 000 F).", label: "Voir les éléments de réponse (frise et sommes)" }
  },

  ecrit: {
    outils: ["Soudain", "tout à coup", "aussitôt", "le lendemain", "peu à peu", "Certes", "cependant", "en effet", "par conséquent", "d’ailleurs", "ainsi", "en outre", "néanmoins", "En définitive"],
    limites: [[300, 400], [300, 400], [450, 600]]   // [min, max] mots par sujet
  },

  oral: {
    minuteur: [["10 min", 600], ["30 min", 1800], ["7 min", 420], ["5 min", 300], ["2 min", 120]],
    aide: "Minuteur : 10 min de préparation pour les jeux de rôle, 30 min pour le monologue, 5 à 7 min d’exposé.",
    labels: { 1: "Conseils de lecture", 2: "Voir des exemples de répliques", 3: "Voir des arguments et citations", 4: "Voir des plans modèles", 5: "Voir des pistes" },
    ecoute: { activite: "1", label: "Écouter le dialogue final (§ 110–129)", de: 110 },   // facultatif
    notes: { 3: { cle: "oral:debat", placeholder: "Mes trois arguments (avec citations)…" }, 4: { cle: "oral:monologue", placeholder: "Mon plan d’exposé…" } }
  }
};
