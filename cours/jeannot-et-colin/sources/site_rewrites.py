"""Reformulations appliquées au livret du professeur pour le site : les explications s'adressent
à l'élève qui travaille seul (« Faites remarquer que… » → « Remarquez que… »).
Le livret PDF n'est pas modifié. Chaque remplacement doit s'appliquer exactement une fois.
Exemple : cours/la-parure/sources/site_rewrites.py."""

REWRITES = [
    ('Notez les propositions au tableau en deux colonnes, sans les nommer :',
     'Classez vos propositions en deux colonnes :'),
    ("Faites remarquer que les personnages secondaires n'ont",
     "Remarquez que les personnages secondaires n'ont"),
    ("Les apprenants n'ont pas besoin de connaître chaque impôt : la note suffit",
     'Inutile de connaître chaque impôt : la note suffit'),
    ('Les apprenants passent souvent à côté de cette ironie : faites relire la phrase en demandant « Est-ce un compliment ? ».',
     'On passe souvent à côté de cette ironie : relisez la phrase en vous demandant « Est-ce un compliment ? ».'),
    ('Les apprenants C1 peuvent rapprocher cet argument',
     'Au niveau C1, on peut rapprocher cet argument'),
    ('Faites aussi remarquer la phrase',
     'Remarquez aussi la phrase'),
    ('Les apprenants peuvent confondre',
     'On peut confondre'),
    ('Faites comparer avec le départ de Jeannot au § 3',
     'Comparez avec le départ de Jeannot au § 3'),
    ("(Colin tire le père de prison) : accepter, si c'est justifié.",
     "(Colin tire le père de prison) : c'est acceptable, si c'est justifié."),
    ('<div class="why"><div class="box-title">Critères de correction</div>',
     '<div class="why"><div class="box-title">Pour vous auto-corriger</div>'),
    ("signalez la variante nominale avec traits d'union",
     "notez la variante nominale avec traits d'union"),
    ("Acceptez aussi l'idée que la voix est celle du narrateur lui-même",
     'On peut aussi considérer que la voix est celle du narrateur lui-même'),
    ("Les apprenants n'ont pas à produire ces formes, seulement à les reconnaître",
     "Vous n'avez pas à produire ces formes, seulement à les reconnaître"),
    ('<div class="answer"><div class="box-title">Pour animer la discussion</div>',
     '<div class="answer"><div class="box-title">Éléments de réponse</div>'),
    ('faites mesurer la longueur de chaque partie',
     'mesurez la longueur de chaque partie'),
    ('demandez aux groupes de trouver un exemple de chaque procédé',
     'cherchez un exemple de chaque procédé'),
    ("C'est l'occasion d'expliquer en quelques mots la société d'ordres", "Rappel : la société d'ordres"),
    ("Pour <i>créancier</i>, rappelez la paire", "Pour <i>créancier</i>, retenez la paire"),
    ('<div class="box-title">Conseils à donner</div>', '<div class="box-title">Conseils de lecture</div>'),
]


def apply(text):
    for old, new in REWRITES:
        n = text.count(old)
        assert n == 1, f"{n} occurrence(s) pour : {old[:70]}"
        text = text.replace(old, new)
    return text
