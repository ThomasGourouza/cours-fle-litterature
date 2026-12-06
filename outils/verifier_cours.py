#!/usr/bin/env python3
"""Vérifie la cohérence d'un cours avant publication.

Usage :
    python3 outils/verifier_cours.py cours/<slug>
    python3 outils/verifier_cours.py --tous

Erreurs (bloquantes) : JSON ou JS invalide, sections manquantes, citations introuvables dans le texte,
plages de § hors texte, nombre de questions ou de réponses incohérent, PDF absents, « [À RÉDIGER » restants.
Avertissements : moteur (js/, css/, index.html) différent de modele/, pages des PDF à mettre à jour.
"""
import json, pathlib, re, subprocess, sys

RACINE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
import construire as C  # noqa: E402

MOTEUR = ["index.html", "css/style.css", "js/app.js", "js/reader.js", "js/exercises.js", "js/tools.js", "js/views.js"]
DUMP = r"""
const fs = require("fs"), vm = require("vm"); const ctx = { window: {} }; vm.createContext(ctx);
for (const f of process.argv.slice(1)) vm.runInContext(fs.readFileSync(f, "utf8"), ctx, { filename: f });
process.stdout.write(JSON.stringify(ctx.window));
"""


def norm(s):
    return re.sub(r"[   ]+", " ", s.replace("'", "’"))


def verifier(root):
    err, warn = [], []
    E = err.append; W = warn.append
    d = root / "data"; src = root / "sources"

    # 1. Données JS (évaluées par node)
    files = [d / f for f in ("cours.js", "texte.js", "lexique.js", "annotations.js", "eleve.js", "explications.js", "exercices.js")]
    manquants = [f.name for f in files if not f.exists()]
    if manquants:
        E("data/ : fichiers absents : " + ", ".join(manquants) + " (lancer outils/construire.py)")
        return err, warn
    try:
        g = json.loads(subprocess.run(["node", "-e", DUMP, *map(str, files)], check=True, capture_output=True, text=True).stdout)
    except subprocess.CalledProcessError as e:
        E("JS invalide : " + e.stderr.strip().splitlines()[0] if e.stderr else "JS invalide")
        return err, warn
    cours = C.lire_cours(root)
    T, EXOS, LEX, ANN, QP, CAL = g["TEXTE"], g["EXOS"], g["LEXIQUE"], g["ANNOTATIONS"], g["QUESTIONS_PAR"], g["CALQUES"]
    paras = [norm(p) for p in T["paras"]]; N = len(paras)
    src_paras = json.loads((src / "paras.json").read_text())
    if sum(p != "⁂" for p in src_paras) != N:
        E("data/texte.js n'est pas à jour avec sources/paras.json (relancer outils/construire.py)")

    def dans(par, quote, ou):
        if not (1 <= par <= N):
            E(f"{ou} : § {par} hors du texte (1–{N})"); return
        if norm(quote).lower() not in paras[par - 1].lower():
            E(f"{ou} : « {quote[:60]} » introuvable au § {par}")

    for a in ANN:
        dans(a["par"], a["quote"], f"annotations {a.get('id')}")
        for n in a.get("notions", []):
            if n not in g.get("NOTIONS", {}):
                E(f"annotations {a.get('id')} : notion « {n} » absente de NOTIONS")
    for x in CAL.get("dil", []):
        dans(x["par"], x["quote"], "calque dil")
    for x in LEX:
        for p in x.get("par", []):
            if not (1 <= p <= N):
                E(f"lexique {x.get('id')} : § {p} hors du texte")
        for f in x.get("forms", []):
            if not any(norm(f).lower() in paras[p - 1].lower() for p in x.get("par", []) if 1 <= p <= N):
                W(f"lexique {x.get('id')} : forme « {f} » absente des § {x.get('par')}")
    for q, (a, b) in QP.items():
        if not (1 <= a <= b <= N):
            E(f"QUESTIONS_PAR {q} : [{a}, {b}] hors du texte")
    notes = json.loads((src / "notes.json").read_text()) if (src / "notes.json").exists() else []
    for p, w, _ in notes:
        dans(p, w, "notes.json")
    if len(CAL.get("titresParties", [])) not in (0, len(T["parts"])):
        E(f"CALQUES.titresParties : {len(CAL['titresParties'])} titres pour {len(T['parts'])} parties")

    # 2. Dossier élève ↔ exercices.js
    tpl = C.remplir((src / "template.html").read_text(), cours)
    el = C.split_sections(tpl.split("<body>", 1)[1])
    lv = C.split_sections("".join(f.read_text() for f in sorted(src.glob("teacher_body*.html"))))
    for k in C.SECTIONS_ELEVE:
        if k not in el: E(f"template.html : section « {k} » absente")
    for k in C.SECTIONS_LIVRET:
        if k not in lv: E(f"teacher_body*.html : section « {k} » absente")
    comp = el.get("1. COMPRÉHENSION", "")
    nq = 0
    for m in re.finditer(r'<ol class="qlist"(?: start="(\d+)")?>(.*?)</ol>', comp, re.S):
        nq = max(nq, int(m.group(1) or 1) - 1 + len(re.findall(r"<li>", m.group(2))))
    if nq != EXOS["comprehension"]["questions"]:
        E(f"exercices.js : comprehension.questions = {EXOS['comprehension']['questions']}, le dossier en compte {nq}")
    vf = EXOS["comprehension"].get("vf")
    if vf:
        t = re.search(r"<table>(?:(?!</table>).)*Affirmation.*?</table>", comp, re.S)
        rows = len(re.findall(r"<tr>", t.group(0))) - 1 if t else 0
        if rows != len(vf): E(f"exercices.js : {len(vf)} réponses V/F pour {rows} affirmations")
    for x in EXOS["analyse"]["explications"]:
        if not (1 <= x["de"] <= x["a"] <= N): E(f"exercices.js : {x['id']} § {x['de']}–{x['a']} hors du texte")
        if x["h3"] not in el.get("4. ANALYSE", ""): E(f"exercices.js : « {x['h3']} » absent de l'analyse du dossier")
    for sec, cle in (("2. VOCABULAIRE", "vocabulaire"), ("3. GRAMMAIRE", "grammaire")):
        nums = set(re.findall(r">\s*Exercice (\d+)", el.get(sec, "")))
        decl = {k for k in EXOS[cle]["exercices"] if re.fullmatch(r"ex\d+", k)}
        for k in sorted(decl - {"ex" + n for n in nums}): E(f"exercices.js : {cle}.{k} sans « Exercice {k[2:]} » dans le dossier")
        for n in sorted(nums - {k[2:] for k in decl}, key=int): W(f"{cle} : Exercice {n} non déclaré dans exercices.js (zone de texte par défaut)")
    ex_temps = [c for c in EXOS["grammaire"]["exercices"].values() if c.get("type") == "temps"]
    for c in ex_temps:
        if not (1 <= c["extrait"][0] <= c["extrait"][-1] <= N): E(f"exercices.js : extrait {c['extrait']} hors du texte")
    ec = (EXOS.get("oral") or {}).get("ecoute")
    if ec and not (1 <= ec["de"] <= ec.get("a", N) <= N): E("exercices.js : oral.ecoute hors du texte")

    # 3. Texte restant à rédiger
    for f in [*src.glob("*.html"), src / "paras.json", *d.glob("*.js")]:
        if f.name in ("eleve.js", "explications.js", "texte.js"): continue
        t = f.read_text()
        n = len(re.findall(r"\[À (?:RÉDIGER|REMPLACER)", t)) + len(re.findall(r"\{\{(?!TEXTE|NOTES)[A-Z_]+\}\}", t) if f.suffix != ".html" else [])
        if n: E(f"{f.relative_to(root)} : {n} élément(s) « [À RÉDIGER » ou {{{{…}}}} restant(s)")

    # 4. PDF et moteur
    for k in ("eleve", "prof"):
        f = root / cours["pdf"][k]["fichier"]
        if not f.exists():
            E(f"PDF absent : {cours['pdf'][k]['fichier']}")
        else:
            p = len(re.findall(rb"/Type\s*/Page[^s]", f.read_bytes()))
            if p != cours["pdf"][k]["pages"]: W(f"cours.js : pdf.{k}.pages = {cours['pdf'][k]['pages']}, le PDF en a {p}")
    for f in MOTEUR:
        a, b = root / f, RACINE / "modele" / f
        if a.exists() and b.exists() and a.read_bytes() != b.read_bytes():
            W(f"{f} diffère de modele/{f} (reporter la correction dans modele/ ou lancer outils/synchroniser_moteur.py)")
    cat = json.loads((RACINE / "cours/catalogue.json").read_text())
    if not any(c["slug"] == root.name for c in cat): E("absent de cours/catalogue.json")
    return err, warn


def main():
    a = sys.argv[1:]
    if a == ["--tous"]:
        roots = sorted(p for p in (RACINE / "cours").iterdir() if p.is_dir())
    elif len(a) == 1:
        roots = [pathlib.Path(a[0]).resolve()]
    else:
        sys.exit(__doc__)
    total = 0
    for r in roots:
        err, warn = verifier(r)
        print(f"== {r.name} : {len(err)} erreur(s), {len(warn)} avertissement(s)")
        for e in err: print("  ✗ " + e)
        for w in warn: print("  ! " + w)
        total += len(err)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
