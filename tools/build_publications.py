"""Rewrite the publication list in index.html from data/publications.json.

Usage: python tools/build_publications.py
To add a paper: add an entry at the top of data/publications.json, then run this.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
AT = {"iitb": "IIT Bombay", "hzb": "Helmholtz-Zentrum Berlin", "imec": "imec",
      "ibm": "IBM Research Zurich", "cea": "CEA-Leti"}
esc = lambda s: html.escape(str(s), quote=True)


def title(t):  # only <sub>/<sup> are allowed through
    return re.sub(r"&lt;(/?su[bp])&gt;", r"<\1>", html.escape(t, quote=False))


def is_pi(name):
    return re.fullmatch(r"V(eeresh|\.)?( ?V(idyadhar|\.)?)? Deshpande", name) is not None


def authors(names):
    fmt = lambda n: f"<b>{esc(n)}</b>" if is_pi(n) else esc(n)
    if len(names) <= 14:
        return ", ".join(map(fmt, names))
    shown = [fmt(n) for n in names[:4]]
    if not any(is_pi(n) for n in names[:4]):
        shown += ["…"] + [fmt(n) for n in names if is_pi(n)]
    return ", ".join(shown) + f", … ({len(names)} authors)"


def item(p):
    ref = f"<i>{esc(p['venue'])}</i>"
    if p.get("volume"):
        ref += f" {esc(p['volume'])}" + (f" ({esc(p['issue'])})" if p.get("issue") else "")
    if p.get("pages"):
        ref += f", {esc(p['pages']).replace('-', '–')}"
    badge = "" if p["at"] == "iitb" else f' <span class="at">at {AT[p["at"]]}</span>'
    return (f'<li data-at="{"iitb" if p["at"] == "iitb" else "earlier"}">'
            f'<a class="t" href="https://doi.org/{esc(p["doi"])}">{title(p["title"])}</a>'
            f'<span class="a">{authors(p["authors"])}</span>'
            f'<span class="r">{ref}, {p["year"]}.{badge}</span></li>')


pubs = json.loads((ROOT / "data/publications.json").read_text(encoding="utf-8"))
out = []
for y in sorted({p["year"] for p in pubs}, reverse=True):
    rows = "\n".join(item(p) for p in pubs if p["year"] == y)
    out.append(f'<section class="year"><h3>{y}</h3>\n<ol>\n{rows}\n</ol></section>')
f = ROOT / "index.html"
s = f.read_text(encoding="utf-8")
new, n = re.subn(r"(<!-- PUBS START -->).*?(<!-- PUBS END -->)",
                 lambda m: m[1] + "\n" + "\n".join(out) + "\n" + m[2], s, flags=re.S)
assert n == 1, "PUBS markers not found in index.html"
f.write_text(new, encoding="utf-8", newline="\n")
missing = [p["doi"] for p in pubs if not any(map(is_pi, p["authors"]))]
print(len(pubs), "papers written;", "PI not matched in:", missing)
