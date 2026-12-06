#!/usr/bin/env python3
"""Récupère un texte du domaine public sur fr.wikisource.org et écrit sources/paras.json.

Usage :
    python3 outils/recuperer_texte.py chercher "la parure maupassant"
    python3 outils/recuperer_texte.py page "La Parure (Maupassant)" cours/<slug>
    python3 outils/recuperer_texte.py page "…" cours/<slug> --apercu      # affiche sans écrire

Format de sortie : liste JSON de paragraphes ; « ⁂ » sépare deux parties.
Les séparateurs de Wikisource (*, * * *, ⁂, chiffres romains seuls) deviennent « ⁂ ».
Toujours relire le résultat : titres, notes de l'éditeur ou numéros de page peuvent rester.
L'API « action=parse » résout la transclusion des éditions fac-similé (ce que « action=raw » ne fait pas).
"""
import html, json, re, sys, pathlib, subprocess, urllib.parse

API = "https://fr.wikisource.org/w/api.php"
UA = "cours-fle-litterature/1.0 (outil pédagogique)"
SEP = re.compile(r"^(?:[*⁂∗✱]\s*){1,3}$|^[IVXLC]+\.?$")


def get(params):
    url = API + "?" + urllib.parse.urlencode({**params, "format": "json", "formatversion": 2})
    # curl plutôt qu'urllib : le Python de python.org n'a pas toujours les certificats racine installés.
    out = subprocess.run(["curl", "-sS", "--fail", "-A", UA, "--max-time", "60", url], check=True, capture_output=True)
    return json.loads(out.stdout.decode("utf-8"))


def chercher(q):
    res = get({"action": "query", "list": "search", "srsearch": q, "srnamespace": 0, "srlimit": 10})
    for h in res["query"]["search"]:
        print(f"- {h['title']}  ({h['wordcount']} mots)")


def paragraphes(titre):
    d = get({"action": "parse", "page": titre, "prop": "text", "redirects": 1})
    if "error" in d:
        sys.exit(f"Wikisource : {d['error'].get('info')}")
    h = d["parse"]["text"]
    h = re.sub(r"<(script|style|table)\b.*?</\1>", "", h, flags=re.S | re.I)            # tableaux d'en-tête
    h = re.sub(r'<sup[^>]*class="[^"]*reference[^"]*"[^>]*>.*?</sup>', "", h, flags=re.S)  # appels de note (garde M<sup>me</sup>)
    h = re.sub(r'<(div|span)[^>]*class="[^"]*(?:ws-noexport|noprint|mw-editsection|ws-summary|pagenum|reference)[^"]*"[^>]*>.*?</\1>', "", h, flags=re.S)
    blocs = re.findall(r"<(p|center|div)\b[^>]*>((?:(?!<(?:p|center|div)\b).)*?)</\1>", h, flags=re.S)
    out = []
    for _, b in blocs:
        t = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<br\s*/?>", " ", b)))
        t = re.sub(r"\s+", " ", t).strip()
        if not t or "►" in t or "◄" in t:                       # vide, navigation entre pages
            continue
        if not out and t == titre.split("/")[-1].split(" (")[0]:  # titre répété en tête
            continue
        if SEP.match(t):
            if out and out[-1] != "⁂":
                out.append("⁂")
            continue
        out.append(t.replace("'", "’"))
    while out and out[-1] == "⁂":
        out.pop()
    return out


def main():
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "chercher":
        return chercher(a[1])
    if len(a) >= 3 and a[0] == "page":
        paras = paragraphes(a[1])
        n = sum(p != "⁂" for p in paras); parts = paras.count("⁂") + 1
        print(f"{n} paragraphes, {parts} parties, {sum(len(p.split()) for p in paras)} mots")
        if "--apercu" in a:
            for i, p in enumerate(paras[:8]):
                print(f"  {p[:110]}")
            return
        dest = pathlib.Path(a[2]) / "sources/paras.json"
        dest.write_text(json.dumps(paras, ensure_ascii=False, indent=1) + "\n")
        print(f"Écrit : {dest}  (relire début et fin : titre, signature, notes de l'éditeur)")
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
