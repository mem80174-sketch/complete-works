#!/usr/bin/env python3
"""Reusable coverage audit: maps every message in Part A of WORDS-MASTER.txt (the words record) to an idea class (coverage_lexicon.json) and a model target
(AI-combine knob, group-2 item, family sim, lock sim, VSMS first-pass sim, earlier-screen-only, nuclear, no-sim). Lists classes with NO full model (gaps) and idea-like messages that matched no class.
usage: coverage_audit.py [--out COVERAGE-AUDIT.md]   (reads the lexicon next to this file; extend the lexicon, not the code). Read-only on the words record. Writes only the md/json it is told to.
Keyword matching is a first-pass triage: a message can match several classes; 'unmapped idea-like' lines need a human look."""
import re, json, os, sys, collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import msgs
LEX=json.load(open(os.path.join(HERE,"coverage_lexicon.json")))
FULL={"AI-combine","group2","family","lock","software","nuclear","no-sim"}      # statuses counted as covered by a real model / not a sim topic
def main(out="COVERAGE-AUDIT.md"):
    M=msgs.load; cls=[(c,re.compile(c["re"],re.I)) for c in LEX["classes"]]; verbs=re.compile(LEX["ideaverbs"],re.I)
    hit=collections.defaultdict(list); unm=[]
    for mid,ts,t in M:
        got=[c["id"] for c,r in cls if r.search(t)]
        for g in got: hit[g].append(mid)
        if not got and len(t)>25 and verbs.search(t): unm.append((mid,t.replace("\n"," ")[:160]))
    rows=[]; gaps=[]
    for c,_ in cls:
        ids=hit[c["id"]]; st=c["target"]; rows.append((c["id"],len(ids),st,c["where"],", ".join("#"+i for i in ids[:6])))
        if st not in FULL: gaps.append((c["id"],len(ids),st,c["where"],ids))
    md=["# COVERAGE AUDIT (the words record -> model knob or sim)","",f"Messages read: {len(M)} (Part A of WORDS-MASTER.txt). Keyword triage; one message can match several classes.","",
        "| Idea class | Messages | Status | Where covered | First message ids |","|---|---|---|---|---|"]
    md+=[f"| {a} | {b} | {c} | {d} | {e} |" for a,b,c,d,e in rows]
    md+=["","## Gaps: classes without a model in the combine or items (status VSMS or earlier-screen)","","| Class | Messages | Status | Where | Message ids |","|---|---|---|---|---|"]
    md+=[f"| {a} | {b} | {c} | {d} | {', '.join('#'+i for i in ids[:25])}{' ...' if len(ids)>25 else ''} |" for a,b,c,d,ids in gaps]
    md+=["",f"## Idea-like messages that matched no class ({len(unm)}): please review","","| Message | Text (first 160 chars) |","|---|---|"]+[f"| #{a} | {b.replace('|','/')} |" for a,b in unm]
    open(out,"w").write("\n".join(md)+"\n"); os.chmod(out,0o600)
    json.dump(dict(rows=rows,gaps=[(a,b,c,d) for a,b,c,d,_ in gaps],unmapped=unm),open(out.rsplit(".",1)[0]+".json","w"),indent=1); os.chmod(out.rsplit(".",1)[0]+".json",0o600)
    print("classes",len(cls),"gap classes",len(gaps),"unmapped idea-like",len(unm)); [print(" gap",a,b,c) for a,b,c,d,_ in gaps]
if __name__=="__main__":
    o="COVERAGE-AUDIT.md"
    if "--out" in sys.argv: o=sys.argv[sys.argv.index("--out")+1]
    main(o)
