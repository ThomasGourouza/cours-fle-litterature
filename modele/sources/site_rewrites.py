"""Reformulations appliquées au livret du professeur pour le site : les explications s'adressent
à l'élève qui travaille seul (« Faites remarquer que… » → « Remarquez que… »).
Le livret PDF n'est pas modifié. Chaque remplacement doit s'appliquer exactement une fois.
Exemple : cours/la-parure/sources/site_rewrites.py."""

REWRITES = [
    # ("texte exact du livret", "reformulation pour l'élève"),
]


def apply(text):
    for old, new in REWRITES:
        n = text.count(old)
        assert n == 1, f"{n} occurrence(s) pour : {old[:70]}"
        text = text.replace(old, new)
    return text
