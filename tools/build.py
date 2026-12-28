"""Write the people cards and the publication list into index.html.

Usage: python tools/build.py
Reads data/people.json and data/publications.json. Edit those, then run this.
Photos are square WebP files in assets/people/. Without one, the card shows initials.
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


def card(p):
    if p.get("photo"):
        pic = f'<img loading="lazy" src="assets/people/{p["photo"]}.webp" width="184" height="184" alt="">'
    else:
        w = p["name"].split()
        pic = f'<span class="ph" aria-hidden="true">{w[0][0]}{w[-1][0]}</span>'
    out = f'<li class="person">{pic}<div><b>{esc(p["name"])}</b>'
    if p.get("role"):
        out += f'<span>{esc(p["role"])}</span>'
    if p.get("work"):
        out += f'<span class="w">{esc(p["work"])}</span>'
    if p.get("now"):
        out += f'<span>Now: {esc(p["now"])}</span>'
    links = []
    if p.get("scholar"):
        links.append(f'<a href="https://scholar.google.com/citations?user={p["scholar"]}">Scholar</a>')
    if p.get("linkedin"):
        links.append(f'<a href="https://www.linkedin.com/in/{p["linkedin"]}/">LinkedIn</a>')
    if links:
        out += f'<span class="ln">{" ".join(links)}</span>'
    return out + "</div></li>"


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def fill(page, mark, rows):
    page, n = re.subn(rf"(<!-- {mark} START -->).*?(<!-- {mark} END -->)",
                      lambda m: m[1] + "\n" + "\n".join(rows) + "\n" + m[2], page, flags=re.S)
    assert n == 1, f"{mark} markers not found in index.html"
    return page


pubs, people = load("publications.json"), load("people.json")
years = []
for y in sorted({p["year"] for p in pubs}, reverse=True):
    rows = "\n".join(item(p) for p in pubs if p["year"] == y)
    years.append(f'<section class="year"><h3>{y}</h3>\n<ol>\n{rows}\n</ol></section>')
f = ROOT / "index.html"
s = f.read_text(encoding="utf-8")
s = fill(s, "PUBS", years)
s = fill(s, "CURRENT", map(card, people["current"]))
s = fill(s, "PAST", map(card, people["past"]))
f.write_text(s, encoding="utf-8", newline="\n")
print(len(pubs), "papers,", len(people["current"]), "current and", len(people["past"]), "past members written")
