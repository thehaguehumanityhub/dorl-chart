#!/usr/bin/env python3
"""Build the D&RoL sub-theme radial chart fragment for humanityhub.org.

Inputs (same folder):
  members.json   [name in Airtable, primary sub-theme no., extra sub-theme no., directory slug or null]
  directory.json slug -> [name in the member directory, logo path under /wp-content/uploads/]
Output:
  ../dist/dorl-subthemes.html  inline fragment, loaded through Shortcoder
"""
import json, re, pathlib

HERE = pathlib.Path(__file__).parent
members = json.loads((HERE / "members.json").read_text(encoding="utf-8"))
directory = json.loads((HERE / "directory.json").read_text(encoding="utf-8"))

THEMES = [
    # no, full name, short name, colour, icon key
    (1, "Access to Justice", "Access to Justice", "#1f3a5f", "scales"),
    (2, "Democratic Governance & Institutions", "Democratic Governance", "#2b7a57", "columns"),
    (3, "Human Rights & Social Justice", "Human Rights", "#c0531a", "heart"),
    (4, "Media, Information & Free Press", "Media & Free Press", "#6a3f9e", "megaphone"),
    (5, "Civic Participation, Youth & Education", "Civic Participation", "#a8820f", "cap"),
    (6, "Migration, Peace & Conflict", "Migration & Peace", "#1d7680", "globe"),
    (7, "Research, Policy & Innovation", "Research & Policy", "#a2304b", "flask"),
    (8, "Civil Society Networks & Alliances", "Civil Society Networks", "#4659bd", "share"),
    (9, "Funding & Economic Resilience", "Funding", "#62742a", "coins"),
    (10, "Environment, Social & Sustainable Development", "Environment & Sustainability", "#86562a", "leaf"),
]

UPLOADS = "https://www.humanityhub.org/wp-content/uploads/"
PROFILE = "https://www.humanityhub.org/community/"


def ring_label(display, airtable):
    """Short label for the ring: the abbreviation if the name is long."""
    if len(display) <= 30:
        return display
    plain = re.sub(r"\s*\(.*?\)\s*", " ", display).strip()
    if len(plain) <= 30:
        return plain
    m = re.search(r"\(([A-Z][A-Za-z0-9&.\- ]{1,12})\)", airtable) or re.search(r"\(([A-Z][A-Za-z0-9&.\- ]{1,12})\)", display)
    if m:
        return m.group(1)
    return display[:28].rstrip() + "…"


orgs = []
for name, p, x, slug in members:
    themes = [t for t in (p, x) if t]
    if not themes:
        continue
    name = name.strip()
    if slug:
        dname, logo = directory[slug]
        orgs.append({"n": dname, "r": ring_label(dname, name), "u": PROFILE + slug + "/", "l": UPLOADS + logo, "t": themes})
    else:
        orgs.append({"n": name, "r": ring_label(name, name), "u": "", "l": "", "t": themes})

orgs.sort(key=lambda o: re.sub(r"^the\s+", "", o["n"].lower()))
# ring labels: two lines where the short name is long, to keep the chart compact
LINES = {2: ["Democratic", "Governance"], 5: ["Civic", "Participation"], 6: ["Migration", "& Peace"],
         7: ["Research", "& Policy"], 8: ["Civil Society", "Networks"], 10: ["Environment &", "Sustainability"]}
themes = [{"no": n, "name": f, "short": s, "lab": LINES.get(n, [s]), "c": c, "i": i} for n, f, s, c, i in THEMES]

data = json.dumps({"themes": themes, "orgs": orgs}, ensure_ascii=False, separators=(",", ":"))
data = data.replace("</", "<\\/")

template = (HERE / "fragment.html").read_text(encoding="utf-8")
out = template.replace("/*__DATA__*/null", data)
dist = HERE.parent / "dist"
dist.mkdir(exist_ok=True)
(dist / "dorl-subthemes.html").write_text(out, encoding="utf-8")

assign = sum(len(o["t"]) for o in orgs)
print(f"{len(orgs)} organisations, {assign} assignments, "
      f"{sum(1 for o in orgs if len(o['t']) == 2)} in two sub-themes, "
      f"{sum(1 for o in orgs if not o['u'])} without a directory page")
