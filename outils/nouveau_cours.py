#!/usr/bin/env python3
"""Crée un nouveau cours à partir de modele/.

Usage :
    python3 outils/nouveau_cours.py <slug> --titre "Le Horla" --auteur "Guy de Maupassant" --genre nouvelle

Copie modele/ dans cours/<slug>/, remplit data/cours.js et ajoute le cours à cours/catalogue.json
(statut « en préparation » : il n'apparaît pas sur la page d'accueil publique tant qu'il n'est pas « publié »).
"""
import argparse, json, pathlib, re, shutil, sys, unicodedata

RACINE = pathlib.Path(__file__).resolve().parent.parent


def ascii_(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("slug", help="identifiant court, minuscules et tirets : le-horla")
    ap.add_argument("--titre", required=True)
    ap.add_argument("--auteur", required=True)
    ap.add_argument("--genre", default="texte", help="conte, nouvelle, fable, poème, extrait de roman, scène…")
    a = ap.parse_args()
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", a.slug):
        sys.exit("slug : minuscules, chiffres et tirets uniquement (ex. le-horla)")
    dest = RACINE / "cours" / a.slug
    if dest.exists():
        sys.exit(f"{dest.relative_to(RACINE)} existe déjà")
    shutil.copytree(RACINE / "modele", dest, ignore=shutil.ignore_patterns("_build", "__pycache__", ".DS_Store"))

    titre_sans_article = re.sub(r"^(?:Le|La|Les|L’|L')\s*", "", a.titre)
    valeurs = {
        "SLUG": a.slug, "TITRE": a.titre, "AUTEUR": a.auteur, "GENRE": a.genre,
        "INITIALE": ascii_(titre_sans_article)[:1].upper() or "T",
        "FICHIER": re.sub(r"[^A-Za-z0-9]+", "_", ascii_(a.titre)).strip("_"),
    }
    cj = dest / "data/cours.js"; s = cj.read_text()
    for k, v in valeurs.items():
        s = s.replace("{{" + k + "}}", v)
    cj.write_text(s)

    cat_f = RACINE / "cours/catalogue.json"
    cat = json.loads(cat_f.read_text()) if cat_f.exists() else []
    cat.append({"slug": a.slug, "titre": a.titre, "auteur": a.auteur, "genre": a.genre, "niveau": "B2–C1",
                "resume": "[À RÉDIGER : une phrase]", "statut": "en préparation"})
    cat_f.write_text(json.dumps(cat, ensure_ascii=False, indent=2) + "\n")

    print(f"Créé : cours/{a.slug}/  (ajouté au catalogue, statut « en préparation »)")
    print("Suite : skill « nouveau-cours », étape 2 (texte) :")
    print(f'  python3 outils/recuperer_texte.py chercher "{a.titre} {a.auteur.split()[-1]}"')


if __name__ == "__main__":
    main()
