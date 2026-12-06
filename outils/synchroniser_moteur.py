#!/usr/bin/env python3
"""Recopie le moteur commun de modele/ (index.html, css/, js/) dans un cours ou dans tous.

Usage :
    python3 outils/synchroniser_moteur.py cours/<slug>
    python3 outils/synchroniser_moteur.py --tous

Toute amélioration du moteur se fait dans modele/, puis se propage ainsi.
Vérifier ensuite chaque cours dans le navigateur (le moteur lit data/exercices.js de chaque cours).
"""
import pathlib, shutil, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
MOTEUR = ["index.html", "css/style.css", "js/app.js", "js/reader.js", "js/exercises.js", "js/tools.js", "js/views.js"]

a = sys.argv[1:]
if a == ["--tous"]:
    roots = sorted(p for p in (RACINE / "cours").iterdir() if p.is_dir())
elif len(a) == 1:
    roots = [pathlib.Path(a[0]).resolve()]
else:
    sys.exit(__doc__)
for r in roots:
    changes = [f for f in MOTEUR if not (r / f).exists() or (r / f).read_bytes() != (RACINE / "modele" / f).read_bytes()]
    for f in changes:
        (r / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RACINE / "modele" / f, r / f)
    print(f"{r.name} : {len(changes)} fichier(s) mis à jour" + (" (" + ", ".join(changes) + ")" if changes else ""))
