#!/usr/bin/env python3
"""Results outline for the instructor paper, with its tables built from the verified data (site/data/roles.json).

Reads v2/RESULTS_INSTRUCTORS.md (outline with {{FIGURE1}} and {{TABLE:<stance>}} placeholders), fills the tables,
and writes v2/exports/print/Results_Outline_Instructors.pdf (headless Chrome) and .docx (pandoc).
"""
import html
import json
import re
import subprocess
from pathlib import Path

V2 = Path(__file__).resolve().parents[1]
OUT = V2 / "exports" / "print"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
e = html.escape
SH = {"before-course": "Before the course", "course-start": "At the start", "during-work": "During the course", "during-assessment": "During assessment",
      "when-misuse": "When misuse is suspected", "over-time": "Over time", "background": "Background"}
TAG = {"asked": "Expected", "choice": "Choice", "fact": "Fact"}

d = json.loads((V2 / "site" / "data" / "roles.json").read_text())
INST = next(p for p in d["roles"]["instructor"]["parts"] if p["layer"] == "inst")
SYL = next(p for p in d["roles"]["student"]["parts"] if p["layer"] == "course")
STG = [g for g, _ in d["stages"]]
LAB = d["stance_labels"]
ntab = [0]


def caption(text):
    ntab[0] += 1
    return f"<p class='cap'><b>Table {ntab[0]}.</b> {text}</p>"


def chip(t):
    return f"<span class='kb kb-{t}'>{TAG[t]}</span>"


def figure1():
    def table(S, first, tot):
        mx = max(len(g["policies"]) for x in INST["stances"] if x["id"] not in ("context",) for g in x["stages"])
        h = [f"<table class='fig'><tr><th>{first}</th>" + "".join(f"<th>{SH[g]}</th>" for g in STG) + "<th>All</th></tr>"]
        for x in S:
            row = f"<tr><th>{e(LAB[x['id']])}</th>"
            for g in STG:
                sg = next((z for z in x["stages"] if z["id"] == g), None)
                n = len(sg["policies"]) if sg else 0
                row += f"<td style='background:rgba(31,90,115,{0.06 + 0.4 * (n / mx) ** 0.5:.2f})'><b>{n}</b></td>" if n else "<td></td>"
            h.append(row + f"<td class='tot'><b>{x['n']}</b></td></tr>")
        if tot:
            col = lambda g: sum(len(z["policies"]) for x in S for z in x["stages"] if z["id"] == g)
            h.append("<tr class='tot'><th>All stances</th>" + "".join(f"<td>{col(g) or '–'}</td>" for g in STG) + f"<td>{sum(x['n'] for x in S)}</td></tr>")
        return "".join(h) + "</table>"
    S = [x for x in INST["stances"] if x["id"] not in ("context", "none")]
    D = [x for x in INST["stances"] if x["id"] == "none"]
    n = sum(x["n"] for x in S)
    return (f"<p class='cap'><b>Figure 1.</b> What institutions ask of instructors: the {n} policies that take a stance on AI, by stance (rows) and when in the course they apply (columns). "
            "Each cell: number of policies; empty cells: no policy.</p>" + table(S, "Stance", True)
            + f"<p class='cap'>Below it, shown apart because they hold whatever stance is taken: the {D[0]['n']} cross-cutting duties, at {D[0]['n_unis']} universities. Not shown: 5 facts and warnings.</p>"
            + table(D, "", False))


def rows_for(x, with_stance=False):
    out = []
    for g in x["stages"]:
        first = True
        for gr in g["groups"]:
            lead = max(gr["items"], key=lambda it: it["n_unis"])
            stage = f"{SH[g['id']]} ({len(g['policies'])})" if first else ""
            st = f"<td>{e(LAB[x['id']])}</td>" if with_stance else ""
            out.append(f"<tr>{st}<td class='when'>{stage}</td><td>{e(gr['label'].rstrip('.'))}</td><td>{chip(gr['tag'])}</td><td class='n'>{gr['n']}</td>"
                       f"<td class='n'>{e(lead['ids'][0])}, {lead['n_unis']}</td></tr>")
            first = False
    return out


def stance_table(sid):
    if sid == "prohibit_require":
        xs = [x for x in INST["stances"] if x["id"] in ("prohibit", "require")]
        cap = caption("Prohibit and Require: every theme, by when it applies.")
        head = "<tr><th>Stance</th><th>When</th><th>Theme</th><th>Tag</th><th>Policies</th><th>Lead policy, universities</th></tr>"
        body = [r for x in xs for r in rows_for(x, True)]
    else:
        x = next(x for x in INST["stances"] if x["id"] == sid)
        a = sum(q["tag"] == "asked" for g in x["stages"] for q in g["policies"])
        c = sum(q["tag"] == "choice" for g in x["stages"] for q in g["policies"])
        cap = caption(f"{e(LAB[sid])}: every theme, by when it applies ({x['n']} policies at {x['n_unis']} universities; {a} Expected, {c} Choice). "
                      "Policies: how many policies the theme holds. Lead policy: the theme's most widely stated policy and how many universities state it.")
        head = "<tr><th>When</th><th>Theme</th><th>Tag</th><th>Policies</th><th>Lead policy, universities</th></tr>"
        body = rows_for(x)
    return cap + f"<table class='tb'>{head}{''.join(body)}</table>"


def syllabi_table():
    def share(n, t):
        return f"{n} ({100 * n / t:.0f}%)" if n else "–"
    ins = {x["id"]: x for x in INST["stances"]}
    syl = {x["id"]: x for x in SYL["stances"]}
    h = [caption("Institutions to instructors (249 policies, 303 universities) against CS syllabi to students (173 policies, 131 universities): "
                 "policies (share of the layer) and universities, by stance and by when they apply."),
         "<table class='tb'><tr><th></th><th>Institutions to instructors: policies</th><th>universities</th><th>Syllabi to students: policies</th><th>universities</th></tr>"]
    for sid in ["prohibit", "restrict", "permit", "encourage", "require", "delegates", "none", "context"]:
        a, b = ins.get(sid), syl.get(sid)
        h.append(f"<tr><td>{e(LAB[sid])}</td><td class='n'>{share(a['n'], INST['n']) if a else '–'}</td><td class='n'>{a['n_unis'] if a else '–'}</td>"
                 f"<td class='n'>{share(b['n'], SYL['n']) if b else '–'}</td><td class='n'>{b['n_unis'] if b else '–'}</td></tr>")
    h.append("<tr class='sep'><th colspan=5>When in the course</th></tr>")
    for g in STG:
        h.append(f"<tr><td>{SH[g]}</td><td class='n'>{share(INST['stage_n'][g], INST['n'])}</td><td></td><td class='n'>{share(SYL['stage_n'][g], SYL['n'])}</td><td></td></tr>")
    kk = lambda p, t: p["kinds"].get(t, 0)
    h.append("<tr class='sep'><th colspan=5>Tag</th></tr>")
    for t in ("asked", "choice", "fact"):
        h.append(f"<tr><td>{TAG[t]}</td><td class='n'>{share(kk(INST, t), INST['n'])}</td><td></td><td class='n'>{share(kk(SYL, t), SYL['n'])}</td><td></td></tr>")
    return "".join(h) + "</table>"


def main():
    md = (V2 / "RESULTS_INSTRUCTORS.md").read_text()
    body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html"], input=md, capture_output=True, text=True, check=True).stdout

    def fill(m):
        k = m.group(1)
        if k == "FIGURE1":
            return figure1()
        if k == "TABLE:syllabi":
            return syllabi_table()
        return stance_table(k.split(":", 1)[1])
    body = re.sub(r"<p>\{\{([A-Z0-9:_a-z]+)\}\}</p>", fill, body)
    css = """@page{size:letter;margin:0.7in}body{font:10.5pt/1.45 Georgia,serif;color:#1c2126}h1{font-size:18pt;margin:0 0 6pt}
h2{font-size:13.5pt;border-bottom:1pt solid #1f5a73;padding-bottom:2pt;margin:20pt 0 6pt;break-after:avoid}p{margin:5pt 0}ul{margin:2pt 0 6pt}li{margin:1pt 0}
p strong:first-child{color:#1f3b4d}.cap{font-size:9pt;color:#3d4650;margin:8pt 0 3pt;break-after:avoid}
table{border-collapse:collapse;width:100%;font:8.3pt/1.3 -apple-system,Helvetica,Arial,sans-serif;margin:0 0 10pt}th,td{border:0.5pt solid #cfc9bd;padding:2.5pt 4pt;vertical-align:top;text-align:left}
th{background:#efece5}td.n{text-align:right;white-space:nowrap}td.when{white-space:nowrap;color:#1f5a73;font-weight:600}tr{break-inside:avoid}
table.fig td{text-align:center}table.fig th:first-child{width:1in}.sm{font-size:7pt;color:#3d4650}td.tot,tr.tot td{background:#f6f4ef}
tr.sep th{background:#f3f1ec;color:#1f5a73}.kb{display:inline-block;font:600 7pt/1.4 -apple-system,Helvetica,Arial,sans-serif;padding:0 3pt;border-radius:2.5pt;white-space:nowrap;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.kb-asked{background:#1f3b4d;color:#fff}.kb-choice{background:#fff;color:#2f6b3a;border:0.6pt solid #6aa476}.kb-fact{background:#ecebe6;color:#5d6670}*{-webkit-print-color-adjust:exact;print-color-adjust:exact}"""
    page = f"<!doctype html><html><head><meta charset='utf-8'><title>Results outline</title><style>{css}</style></head><body>{body}</body></html>"
    OUT.mkdir(parents=True, exist_ok=True)
    f = OUT / "Results_Outline_Instructors.html"
    f.write_text(page, encoding="utf-8")
    pdf = OUT / "Results_Outline_Instructors.pdf"
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", f.as_uri()], check=True, capture_output=True, timeout=120)
    subprocess.run(["pandoc", str(f), "-f", "html", "-o", str(OUT / "Results_Outline_Instructors.docx")], check=True)
    print(pdf.name, pdf.stat().st_size, "tables:", ntab[0])


if __name__ == "__main__":
    main()
