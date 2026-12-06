#!/usr/bin/env python3
"""Construit un cours : dossier élève (HTML puis PDF), livret du professeur (HTML puis PDF), données du site.

Usage :
    python3 outils/construire.py cours/<slug>            # tout : HTML, PDF, data/*.js
    python3 outils/construire.py cours/<slug> --sans-pdf # sans passer par Chrome

Entrées (dans cours/<slug>/) :
    data/cours.js              paramètres (objet JSON après « window.COURS = »)
    sources/paras.json         paragraphes du texte ; « ⁂ » sépare les parties
    sources/notes.json         [[§, "extrait exact", "<b>mot</b> : note"], …] notes de bas de texte du dossier
    sources/template.html      dossier élève, avec {{TEXTE}} et {{NOTES}} ; sections balisées <!-- ==== NOM ==== -->
    sources/teacher_body*.html livret du professeur (concaténés dans l'ordre), avec {{TEXTE}}
    sources/site_rewrites.py   facultatif : REWRITES = [(ancien, nouveau)] appliqués au livret pour le site
Sorties :
    sources/_build/dossier.html, sources/_build/livret.html (ignorés par git)
    pdf/<fichiers déclarés dans cours.js>
    data/texte.js, data/eleve.js, data/explications.js
"""
import json, re, sys, html, pathlib, subprocess, importlib.util

SRC_TEMPLATE = ""
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# Titres des sections (commentaires <!-- ==== … ==== -->) → identifiants des onglets du site
SECTIONS_ELEVE = {"SOMMAIRE / OBJECTIFS": "accueil", "AVANT LA LECTURE": "avant", "1. COMPRÉHENSION": "comprehension",
                  "2. VOCABULAIRE": "vocabulaire", "3. GRAMMAIRE": "grammaire", "4. ANALYSE": "analyse",
                  "5. PRODUCTION ÉCRITE": "ecrit", "6. PRODUCTION ORALE": "oral", "CORRIGÉS": "corriges",
                  "POUR ALLER PLUS LOIN": "plus"}
SECTIONS_LIVRET = {"MODE D'EMPLOI": "accueil", "0. AVANT LA LECTURE": "avant", "1. COMPRÉHENSION": "comprehension",
                   "2. VOCABULAIRE": "vocabulaire", "3. GRAMMAIRE": "grammaire", "4. ANALYSE": "analyse",
                   "5. PRODUCTION ÉCRITE": "ecrit", "6. PRODUCTION ORALE": "oral", "ANNEXES": "annexes"}

LIVRET_CSS = """
.q { font-family: "Avenir Next", "Helvetica Neue", sans-serif; font-size: 9.6pt; color: #5b5650; font-weight: 500; margin: 4.5mm 0 1.5mm; break-after: avoid; }
.answer, .why, .tip, .model { padding: 2.6mm 4mm; margin: 1.5mm 0 3mm; border-radius: 0 3px 3px 0; break-inside: avoid; }
.answer { border-left: 4px solid #2f6b4f; background: #eef5f0; }
.answer .box-title { color: #2f6b4f; }
.why { border-left: 4px solid var(--gold); background: #faf6ec; }
.why .box-title { color: var(--gold); }
.tip { border-left: 4px solid #3d5a80; background: #eef2f7; }
.tip .box-title { color: #3d5a80; }
.model { border: 1px solid var(--rule); border-left: 4px solid var(--accent); background: #fff; break-inside: auto; font-size: 10.4pt; }
.model .box-title { color: var(--accent); }
.answer p:last-child, .why p:last-child, .tip p:last-child, .model p:last-child, .answer ul:last-child, .why ul:last-child, .tip ul:last-child, .answer ol:last-child { margin-bottom: 0; }
.answer table, .why table { background: #fff; }
.teacher-badge { display: inline-block; margin-top: 2mm; font-family: "Avenir Next", sans-serif; font-weight: 600; font-size: 10pt; letter-spacing: .18em; text-transform: uppercase; color: #fff; background: #2f6b4f; padding: 1.6mm 4mm; border-radius: 1mm; }
.cover .subtitle { margin-top: 8mm; }
h4 { break-after: avoid; }
</style>"""


def roman(n):
    out = ""
    for r, v in (("M", 1000), ("CM", 900), ("D", 500), ("CD", 400), ("C", 100), ("XC", 90), ("L", 50), ("XL", 40), ("X", 10), ("IX", 9), ("V", 5), ("IV", 4), ("I", 1)):
        while n >= v:
            out += r; n -= v
    return out


def fix(seg):
    """Typographie française sur un fragment de texte (hors balises)."""
    seg = seg.replace("'", "’")
    seg = re.sub(r"«\s+", "«\u00a0", seg); seg = re.sub(r"\s+»", "\u00a0»", seg)
    seg = re.sub(r"\s+([;:!?])", "\u202f\\1", seg)
    seg = re.sub(r"(\d) (\d{3})", "\\1\u202f\\2", seg)
    return seg


def typo(markup):
    parts = re.split(r"(<!--.*?-->|<[^>]+>)", markup, flags=re.S)
    return "".join(x if x.startswith("<") else fix(x) for x in parts)


def lire_cours(root):
    js = (root / "data/cours.js").read_text()
    m = re.search(r"window\.COURS\s*=\s*(\{.*\})\s*;?\s*$", js, re.S)
    if not m:
        sys.exit("data/cours.js : objet « window.COURS = {…} » introuvable")
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError as e:
        sys.exit(f"data/cours.js doit rester du JSON valide (clés entre guillemets, pas de commentaires) : {e}")


def remplir(markup, cours):
    """Remplace les {{CLÉS}} des sources par les valeurs de data/cours.js."""
    v = {"TITRE": cours["titre"], "TITRE_MAJ": cours["titre"].upper(), "AUTEUR": cours["auteur"],
         "AUTEUR_COURT": cours["auteur"].split()[-1], "NIVEAU": cours["niveau"], "NIVEAU_PDF": cours["niveau"].replace("–", "/"),
         "PARUTION": cours["parution"], "SOURCE": cours["source"], "SOURCE_LONGUE": cours["sourceLongue"], "DUREE": cours["duree"]}
    for k, val in v.items():
        markup = markup.replace("{{" + k + "}}", val)
    return markup


def split_sections(markup):
    out = {}
    for m in re.finditer(r"<!-- =+ (.+?) =+ -->(.*?)(?=<!-- =+ |\Z)", markup, re.S):
        name, body = m.group(1).strip(), m.group(2).strip()
        body = re.sub(r"^<section[^>]*>", "", body).strip()
        body = re.sub(r"</section>\s*(</body>\s*</html>\s*)?$", "", body).strip()
        out[name] = typo(body)
    return out


def dossier_html(src, paras, notes):
    global SRC_TEMPLATE
    bypar = {}
    for n, (p, w, _) in enumerate(notes, 1):
        bypar.setdefault(p, []).append((w, n))
    out, num, part = [f'<div class="part">{roman(1)}</div>'], 0, 1
    for p in paras:
        if p == "⁂":
            part += 1; out.append(f'<div class="sep">⁂</div><div class="part">{roman(part)}</div>'); continue
        num += 1
        h = html.escape(p, quote=False)
        for w, n in bypar.get(num, []):
            wh = html.escape(w.replace("'", "’"), quote=False)
            if wh not in h:
                sys.exit(f"notes.json : « {w} » introuvable au § {num}")
            h = h.replace(wh, f'{wh}<sup class="fn">{n}</sup>', 1)
        out.append(f'<p class="par"><span class="n">{num}</span>{h}</p>')
    nt = "\n".join(f'<p><b>{n}.</b> {txt.split("</b>", 1)[0]}</b>{txt.split("</b>", 1)[1]}</p>' for n, (_, _, txt) in enumerate(notes, 1))
    t = SRC_TEMPLATE.replace("{{TEXTE}}", "\n".join(out)).replace("{{NOTES}}", nt)
    head, body = t.split("<body>", 1)
    return head + "<body>" + "".join(x if x.startswith("<") else fix(x) for x in re.split(r"(<[^>]+>)", body)), num


def livret_html(src, dossier, cours):
    head = SRC_TEMPLATE.split("<body>")[0]
    head = re.sub(r'(@top-right \{ content: )"[^"]*"', lambda m: m.group(1) + f'"Livret du professeur · « {cours["titre"]} » · {cours["niveau"].replace("–", "/")}"', head, count=1)
    head = re.sub(r"<title>.*?</title>", f"<title>{cours['titre']} — Livret du professeur</title>", head, count=1)
    head = head.replace("</style>", LIVRET_CSS, 1)
    m = re.search(r'<section class="chapter texte">.*?</section>', dossier, re.S)
    if not m:
        sys.exit('template.html : <section class="chapter texte"> introuvable (le livret reprend le texte)')
    body = remplir("".join(f.read_text() for f in sorted(src.glob("teacher_body*.html"))), cours).replace("{{TEXTE}}", m.group(0))
    return head + "<body>\n" + typo(body) + "\n</body>\n</html>\n"


def pdf(html_file, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={out}", html_file.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pages = len(re.findall(rb"/Type\s*/Page[^s]", out.read_bytes()))
    return pages


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1:
        sys.exit(__doc__)
    root = pathlib.Path(args[0]).resolve(); src = root / "sources"; build = src / "_build"; build.mkdir(exist_ok=True)
    cours = lire_cours(root)
    paras = json.loads((src / "paras.json").read_text())
    notes = json.loads((src / "notes.json").read_text()) if (src / "notes.json").exists() else []

    global SRC_TEMPLATE
    SRC_TEMPLATE = remplir((src / "template.html").read_text(), cours)
    dossier, n = dossier_html(src, paras, notes)
    (build / "dossier.html").write_text(dossier)
    (build / "livret.html").write_text(livret_html(src, dossier, cours))
    print(f"HTML : {n} §, {len(notes)} notes")

    if "--sans-pdf" not in sys.argv:
        for k, f in (("eleve", "dossier.html"), ("prof", "livret.html")):
            dest = root / cours["pdf"][k]["fichier"]
            p = pdf(build / f, dest)
            print(f"PDF  : {dest.relative_to(root)} ({p} p.)" + ("" if p == cours["pdf"][k]["pages"] else f"  ← mettre « pages »: {p} dans data/cours.js"))

    # Données du site
    rewrite = lambda s: s
    if (src / "site_rewrites.py").exists():
        spec = importlib.util.spec_from_file_location("site_rewrites", src / "site_rewrites.py")
        mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        rewrite = mod.apply
    eleve = split_sections(SRC_TEMPLATE.split("<body>", 1)[1])
    prof = split_sections(rewrite(remplir("".join(f.read_text() for f in sorted(src.glob("teacher_body*.html"))), cours)))
    manque = [k for k in SECTIONS_ELEVE if k not in eleve] + [k for k in SECTIONS_LIVRET if k not in prof]
    if manque:
        sys.exit("Sections manquantes : " + ", ".join(manque))
    E = {v: eleve[k] for k, v in SECTIONS_ELEVE.items()}
    P = {v: prof[k] for k, v in SECTIONS_LIVRET.items()}
    parts, cur, num = [], {"n": 1, "paras": []}, 0
    for p in paras:
        if p == "⁂":
            parts.append(cur); cur = {"n": len(parts) + 1, "paras": []}; continue
        num += 1; cur["paras"].append(num)
    parts.append(cur)
    texte = [fix(p) for p in paras if p != "⁂"]
    (root / "data/texte.js").write_text("window.TEXTE = " + json.dumps({"paras": texte, "parts": parts}, ensure_ascii=False) + ";\n")
    (root / "data/eleve.js").write_text("window.ELEVE = " + json.dumps(E, ensure_ascii=False) + ";\n")
    (root / "data/explications.js").write_text("window.EXPL = " + json.dumps(P, ensure_ascii=False) + ";\n")
    print(f"Site : data/texte.js ({len(texte)} §, {len(parts)} parties), data/eleve.js, data/explications.js")


if __name__ == "__main__":
    main()
