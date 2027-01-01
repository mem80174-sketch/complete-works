# -*- coding: utf-8 -*-
import re, sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from combos import *
ROOT = Path("/workspace/legal/09-new-ideas")
FS = ROOT/"fresh-sim-2026-11-16"
CONCEPT = ROOT/"prism-concept"/"CONCEPT-PRISM-OPTICAL-STACK.md"

CHOICE_MAP = {  # all choices are resolved (17 Nov 2026, 9:11 PM, 9:23 PM, ); no open cells remain
 "A1":([],[]), "A2":([],[]), "A3":([],[]), "A4":([],[]), "A5":([],[]), "A6":([],[]), "A7":([],[]), "A8":([],[]),
 "A9":([],[]), "A10":([],[]), "A11":([],[]), "A12":([],[]), "A13":([],[]),
}
rows = ["P1","P2","P3","P4","P5","P6","CH","FM","CP","FQ","SC","TI","NU"]
cols = ["G","CP","FQ","Q","SC","TI","FM","P1","P2","P3","P4","P5","P6","NU"]
cell = {(r,c):{"c":[], "a":[]} for r in rows for c in cols}
for cid,g,srcs,tg,b,fl,t,txt,tag,tr in COMBOS:
    for s in srcs:
        for c in tg:
            if (s,c) in cell and cid not in cell[(s,c)]["c"]: cell[(s,c)]["c"].append(cid)
for k,(srcs,tg) in CHOICE_MAP.items:
    for s in srcs:
        for c in tg:
            if (s,c) in cell: cell[(s,c)]["a"].append(k)

def sortkey(x): return int(re.sub(r"\D","",x))
def matrix_md:
    h = "| Source \\ Target | " + " | ".join(TGT[c] for c in cols) + " |\n|---|" + "---|"*len(cols) + "\n"
    out = h
    for r in rows:
        line = f"| **{SRC[r]}** |"
        for c in cols:
            if r=="NU" or c=="NU":
                line += " sep. |"; continue
            v = sorted(cell[(r,c)]["c"],key=sortkey)
            a = cell[(r,c)]["a"]
            txt = ",".join(v)
            if a: txt += (" " if txt else "") + "(" + ",".join(a) + ")"
            line += f" {txt or '·'} |"
        out += line + "\n"
    return out

def stats:
    applied = [c for c in COMBOS if c[0] not in ("R36","R37")]  # includes inventor picks
    recorded = [c for c in COMBOS if c[0] in ("R36","R37")]
    byg = {}
    for c in COMBOS: byg[c[1]] = byg.get(c[1],0)+1
    pieces = set
    return dict(total=len(COMBOS), applied=len(applied), recorded=len(recorded), byg=byg,
                W=sum(1 for c in COMBOS if c[4]=="W"), D=sum(1 for c in COMBOS if c[4]=="D"), P=sum(1 for c in COMBOS if c[4]=="P"), older_newer_sideways=sum(1 for c in COMBOS if c[4]!="P" and c[0] not in ("R36","R37")),
                X=[c[0] for c in COMBOS if c[5]=="X"], choices=len(CHOICES))
ST = stats
GN = {"O>N":"A. Older original-6 pieces applied to the newer chip family","N>O":"B. Newer pieces applied back to the original-6 structures (this direction rechecked)",
      "S":"C. Sideways between the original 6","N>N":"D. Newer pieces applied to newer builds (cross-check)"}

def section31:
    L = []
    L.append("## 31. All-ways improvement pass: older pieces applied to newer builds, newer to older, and sideways (already-described pieces only)\n")
    L.append("Added 17 November 2026, , America/Los_Angeles (section number 31 because Section 30 was already taken by the tiers and generations text). project asked : “?” and then “”. This section joins only pieces already on record: the recorded words, or pieces in the draft files (PPA-1 to PPA-6, Sections 3-30 of this written concept). Each item gives its source and the tradeoff when two options compete. It adds no processor core, qubit, new mechanism, new part, or new performance number; any figure quoted is an example from the earlier draft, tagged to it. Anything that would need a new idea from someone else is not here; it is a numbered choice in `ALLWAYS-PASS-CHOICES-2026-11-17.md`. Military stays the generic line already flagged for counsel. Recipes, tool settings, cutoffs, suppliers, cost and yield models, and exact tuning stay trade secrets. Nuclear is not part of this section; its site-level cross note is in a separate file (`reactor-and-portfolio/ALLWAYS-NUCLEAR-SITE-NOTE-2026-11-17.md`).\n")
    L.append("**Basis marks.** W = the words carry the idea. D = the piece is in the draft file; the specific detail was not found in the chat-word excerpts searched, and the origin is confirmed by the owner (17 Nov 2026, , verbatim “1. Yes 2. Yes go”; choice A12 resolved; counsel still decides inventorship). P = an inventor pick: the card value ( or  17 Nov 2026, verbatim in the choices file) adopted a combination that needed a decision, written at a generic level. X = the older draft carries an export or secrecy flag, so the item is written at a civil, generic level, kept, and held for counsel export review (inventor, 17 Nov 2026, , verbatim “1. Yes 2. Yes go”; choice A11 resolved).\n")
    cur=None
    for g in ["O>N","N>O","S","N>N"]:
        L.append(f"### 31.{['O>N','N>O','S','N>N'].index(g)+1} {GN[g]}\n")
        for cid,gg,srcs,tg,b,fl,t,txt,tag,tr in COMBOS:
            if gg!=g: continue
            n = cid[1:]
            L.append(f"**{n}. {t}.** [{b}{'/X' if fl else ''}] {txt}")
            L.append(f"*Source:* {tag}")
            L.append(f"*Tradeoff:* {tr}\n")
    L.append("### 31.5 Which source improves which target (matrix)\n")
    L.append("Numbers are the items above (R-numbers). All choices are resolved, so no choice letters remain in the matrix; items 42-51 are the picks. “sep.” means nuclear, which stays separate.\n")
    L.append(matrix_md)
    L.append("### 31.6 Status\n")
    L.append(f"{ST['older_newer_sideways']} older, newer, or sideways combinations and {ST['P']} inventor picks (items 42-51) are written above, and {ST['recorded']} existing links are only recorded: {ST['total']} items in all. All choices A1-A13 are resolved: A11 and A12  17 Nov 2026 (verbatim “1. Yes 2. Yes go”), A1-A6, A8-A10 and A13 , and A7  (verbatim “”). Items 42-51 are the picks, folded into the count and the matrix at the  refresh. Drawings, claims (v11), and the market and money text were refreshed in the order after the content, sims, tests and math, and checks.\n")
    L.append("*Source:*  17 Nov 2026, together with the  “use them anywhere possible across all inventions”,  “”,  scale, and  order of operations.\n")
    _pk = FS/"allways"/"picks-31.7.md"
    if _pk.exists: L.append(_pk.read_text)
    return "\n".join(L)

def choices_md:
    L = ["# ALLWAYS-PASS-CHOICES-2026-11-17 — choices for project (PRIVATE)\n",
         "> **Simple version**\n> These are ideas that would need something new from me, so they are NOT in your drafts. Pick a letter for each. Your pick, logged word for word, is what makes it yours. Skip any you do not want.\n",
         "**17 Nov 2026,  (America/Los_Angeles).** Private. Not a filing. Nothing was sent, paid, or filed. Source: the all-ways pass (CONCEPT 31). Default if you say nothing: nothing is added.\n"]
    for k,t,why,opts,src,tr in CHOICES:
        txt = why
        if k=="A11":
            txt += " Flagged items: " + ", ".join(ST["X"]) + "."
        L.append(f"## {k}. {t}\n")
        L.append(txt+"\n")
        L.append("Options:\n"+"\n".join(f"- {o}" for o in opts)+"\n")
        L.append(f"Source pieces: {src}\n")
        L.append(f"Tradeoff: {tr}\n")
    return "\n".join(L)

def matrix_file:
    L = ["# ALLWAYS-MATRIX-2026-11-17 — which source improves which target (PRIVATE)\n",
         "> **Simple version**\n> Rows are where a piece comes from. Columns are what it improves. Numbers are the combinations in CONCEPT 31. All choices are now resolved; items R42-R51 are your picks.\n",
         "**17 Nov 2026 PT.** Private. Not a filing.\n", matrix_md,
         "\n## Every combination, one line each\n","| R | Direction | From | To | Basis | Export flag | What |\n|---|---|---|---|---|---|---|"]
    for cid,g,srcs,tg,b,fl,t,txt,tag,tr in COMBOS:
        L.append(f"| {cid} | {g} | {', '.join(srcs)} | {', '.join(tg)} | {b} | {'X' if fl else ''} | {t} |")
    L.append("\nKey: P1-P6 = PPA-1 to PPA-6; CH = older chip pieces; FM = factory methods; CP = CPU package v2; FQ = fanless and quantum build; Q = quantum rack; SC = scale ranges; TI = tiers x C/M/P; G = chip Gen-1 to Gen-4; NU = nuclear (separate).")
    return "\n".join(L)

if __name__=="__main__":
    if not (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md").exists: (FS/"ALLWAYS-PASS-CHOICES-2026-11-17.md").write_text(choices_md)  # resolved blocks are hand-written; never overwrite
    (FS/"ALLWAYS-MATRIX-2026-11-17.md").write_text(matrix_file)
    sec = section31
    t = CONCEPT.read_text
    if "## 31. All-ways improvement pass" in t:
        t = re.sub(r"## 31\. All-ways improvement pass.*?(?=\n## Figure list \(files\))", sec.rstrip+"\n\n---\n", t, flags=re.S)
    else:
        t = t.replace("## Figure list (files)", sec.rstrip+"\n\n---\n\n## Figure list (files)",1)
    CONCEPT.write_text(t)
    json.dump(ST, open(FS/"allways"/"stats.json","w"), indent=1)
    print(ST)
