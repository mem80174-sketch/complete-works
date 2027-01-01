# -*- coding: utf-8 -*-
import json,re,subprocess,os,datetime
import qr_d1,qr_d2,qr_d3,qr_k
D={}
for m in (qr_d1,qr_d2,qr_d3): D.update(m.D)
Q=json.load(open('questions.json')); order=[]; QT={}
for q in Q:
    if q['id'] not in QT: order.append(q['id']); QT[q['id']]=q
DUP={"F1":"Q47","F2":"Q53","F3":"Q74"}
K=qr_k.K
VS=json.load(open('vs_summary.json'))
def short(t,n=200):
    t=re.sub(r'\*+','',t); s=t
    return s if len(s)<=n else s[:n-1].rstrip+'…'
def md(s): return s.replace('|','/')
widx={}
def W(k):
    if k not in widx: widx[k]=len(widx)+1
    return widx[k]
def ex(k,n=150):
    t=K[k][1]; return t if len(t)<=n else t[:n].rsplit(' ',1)[0]+' …'
R=[i for i in order if D[i][0]=='R']; A=[i for i in order if D[i][0]=='A']; H=[i for i in order if D[i][0]=='H']
nuniq=len(order)-len(DUP)
cnt=lambda L:len([i for i in L if i not in DUP])
extraH=[("Q27b","Moon-module regolith burial as an insulator (optional idea held back from Q27): keep or drop?"),("Q74b","Which of worst, normal or best leads in front of a buyer, and which do you plan on?")]
TS=datetime.datetime.now.strftime("%-I:%M %p")+" PT 18 Nov 2026"
L=[]; w=L.append
w("# QUESTIONS RESOLVED BY the WORDS (18 Nov 2026), PRIVATE\n")
w("> **Simple version**")
w(f"> At 10:59 AM project said: \".\"")
w(">")
w(f"> I went through all **{len(order)} open question entries ({nuniq} distinct, because F1, F2 and F3 repeat Q47, Q53 and Q74)**: F1 to F5, Q1 to Q101 and P-001 to P-070. Results: **{cnt(R)} resolved by the words** (Section 1), **{cnt(A)} answered in analysis as non-inventive** (Section 2), and **{cnt(H)+len(extraH)} still the** (Section 3, includes two parts split out of other questions).")
w(">")
w("> Only the words count. Every quote below was checked against the logs. No optional idea was folded into any build or headline number. Where an old question mixed the idea with an optional design choice, I split it: the part is resolved, the optional part stays open.")
w(">")
w("> Nothing was filed, sent, paid or published. Claims v9 to v11 were not touched. No drawings, no catalog.\n")
w("## How this was done\n")
w("1. **Pooled the words.** Read every dated verbatim entry in the idea log (12 Nov to 18 Nov 10:46 AM), the decision-round file, the software brief and the journal memory. Quotes are word for word, with the spelling. The 7:17 AM filing words come from the journal memory; the 7:18 AM \"wait\" is a summary of the words and is flagged as such.")
w("2. **Matched each question to the words** on the same subject. A question counts as resolved only if the words answer the same question. The 6:43 AM replies were numbered by the second digit the owner could see, so \"15\" to \"19\" mean Q35 to Q39 and \"0\" to \"6\" mean Q40 to Q46; I used that mapping, as logged at the time.")
w("3. **Ran the usual sims (worst, normal, best)** on variants made only from values named or saved: hollow-core sizes and shapes, coolant inlet (30, 40, 45 C), and laser on or off the package. 111 package runs, four of the saved sets (Gen-1 today, near, ceiling, and Gen-2 near). The all-combos searches requested for earlier are in FULL-REPORT-REDO2 (five sets, five objectives each, worst/normal/best). Table in Section 1b.")
w("4. **Sorted what was left** into (a) optional may answer and (b) project only. Every (a) was checked against the guardrail: no claims, patents, inventive content, inventorship, legal or export decisions, spending or filing. One answer failed the check and was moved to (b) (Q76).\n")
# 1
w("## 1. Resolved by the words\n")
w(f"{cnt(R)} questions. Column 'The words' gives the quote number [W#] with date; full quotes are in Appendix A. 'Evidence' names the sim or report where the 'try all and combos' was run.\n")
w("| # | Question (short) | Resolution | The words | Evidence |\n|---|---|---|---|---|")
for i in R:
    st,ans,keys,ref=D[i]
    cites="; ".join(f"[W{W(k)}] {K[k][0].split(' (')[0]}" for k in keys)
    if keys: cites+=": “"+ex(keys[0],110)+"”"
    note=" (same as "+DUP[i]+")" if i in DUP else ""
    w(f"| {i}{note} | {md(short(QT[i]['text']))} | {md(ans)} | {md(cites)} | {md(ref)} |")
w("\n### 1b. New variant sims this pass (the values only; TB/s per kW, package level, P line)\n")
w("Ratio = variant divided by the saved design in the same case. Worst / normal / best.\n")
w("| Set | Variant | Worst | Normal | Best | Worst x | Normal x | Best x |\n|---|---|---|---|---|---|---|---|")
base={o['set']:o for o in VS if o['kind']=='base'}
f=lambda x:'infeasible' if not x else f"{x[0]:.1f}"
for o in VS:
    b=base[o['set']]; rr=lambda c:'n/a' if not o[c] or not b[c] else f"{o[c][0]/b[c][0]:.2f}"
    lab="saved design" if o['kind']=='base' else {'shape':'shape ','inlet':'inlet C ','laser':'laser '}[o['kind']]+o['var']
    w(f"| {o['set'].replace('|',' ')} | {lab} | {f(o['worst'])} | {f(o['mid'])} | {f(o['best'])} | {rr('worst')} | {rr('normal') if False else rr('mid')} | {rr('best')} |")
w("\nReading it: hollow-core size and shape change TB/s per kW by 2% or less (so core size can be set by fit); inlet matters at build-today Gen-1 (30 C is 1.09x normal) and almost nowhere later; moving the laser off the package costs about 5% to 14% (the 'tray lasers plus rack backup' versions). These are facts for the choices, not picks.\n")
# 2
w("## 2. Optional-answered (non-inventive)\n")
w("Each is labeled **optional answer: non-inventive, project can override.** The reason it is allowed is in the last column. None touches claims, patents, inventive content, inventorship, legal or export calls, spending or filing.\n")
w("| # | Question (short) | optional answer: non-inventive, project can override | Why it is allowed |\n|---|---|---|---|")
for i in A:
    st,ans,keys,ref=D[i]
    a=ans.replace("optional answer: non-inventive, project can override. ","")
    w(f"| {i} | {md(short(QT[i]['text']))} | {md(a)} | {md(ref.replace('Reason allowed: ',''))} |")
w("\n**Double-check against the guardrail.** Every (a) is ordering, sorting, naming, a label definition, a reporting threshold or a checklist, built from numbers already in the reports. Q76 (which inlet the first product is built for) was first placed here and moved to Section 3, because a design condition sets the numbers a buyer sees. When unsure, the item is in Section 3.\n")
# 3
w("## 3. Still the\n")
w("Open problems, no hints. Category: **I** adds or picks inventive content, **L** legal, export or filing call, **S** spending or business call, **M** a measurement only the lab can give.\n")
cat={}
for i in H:
    t=D[i][1]
    c="I"
    if i in("Q15",): c="M"
    elif i in("F4","Q69","Q89"): c="S"
    elif i in("Q46","Q98","Q99","Q101","F2","Q53","Q87","Q17"): c="L" if i in("Q46","Q98","Q99","Q101","F2","Q53") else "S"
    cat[i]=c
w("| # | Open problem (short) | Cat |\n|---|---|---|")
for i in H:
    if i in DUP: continue
    w(f"| {i} | {md(short(QT[i]['text'],200))} | {cat[i]} |")
for i,t in extraH: w(f"| {i} | {t} | {'I' if i=='Q27b' else 'S'} |")
w(f"\nThe five must-answer items now: **F1 (resolved, wait; the filing itself still needs the OK), F2 = Q53, F3 = Q74 (resolved except the lead-with call, Q74b), F4, F5 (resolved).**\n")
# top 10
w("## Top 10 resolutions in plain words\n")
top=["1. **Wait on filing.** the owner files once the inventions are right and not before the core and qubits are where required them (F1, Q47).",
"2. **Safer coolant.** required a coolant that is not toxic and does not burn, scored for speed, power, heat, cooling, bits and light; natural fills only where safe (Q23, Q60, P-015, P-050).",
"3. **Rotating keys, locks and clocks: everything is in.** All sizes, meshed and not, touching and contactless, in space and on Earth, tried alone and in combos; 'no rotors could be best' stays the baseline (Q35 to Q45, Q54, Q56 to Q59, P-025 to P-036).",
"4. **Each place gets its own setting.** Hot, cold, space, sea, underground: no single default (Q20, P-003, P-023).",
"5. **Recipes are trade secrets.** Pastes, settings, cutoffs, suppliers stay under NDA; counsel makes the final cut (Q32).",
"6. **Three cases always.** Worst, normal and best beside paper in every report; honest numbers (Q82, part of Q74/F3).",
"7. **Counsel looks at export before outside contact.** Nothing goes to the lawyer or anyone outside without the OK (F5).",
"8. **Hollow-core size is free to fit.** New sims: it moves TB/s per kW by 2% or less, so size it to leave no empty space (Q18, P-008).",
"9. **Latch and laser versions stay.** All three latch placements are offered; off-package lasers (tray plus rack backup) are kept as versions at a cost of about 5% to 14% TB/s per kW (P-009, P-069).",
"10. **More steps up and down the ladder.** In-between sizes, levels below the smallest product and more gens above 'best' are in, with organic and natural fills and magnet-plus-organic combos (P-001, P-002, P-004, Q22, P-037, P-043)."]
for t in top: w(t)
w("")
w("## Appendix A. The words used (word for word, dated)\n")
for k,n in sorted(widx.items,key=lambda x:x[1]):
    d,t=K[k]; w(f"- **[W{n}]** {d}: “{t}”")
w("\n## Appendix B. Checks and files\n")
w("- Quotes: each quote was checked as an exact text match against the idea log, the decision-round file, the software brief and the journal; the 7:17 AM filing words come from the journal memory.")
w("- New sims: `work-qr-2026-11-18/vs_run.py`, `vs_summary.json` (111 runs). Questions pulled from the source lists into `questions.json` (180 entries).")
w("- Sealed file: this pass appended a section; the earlier sections are untouched.")
w("- Private; not a filing; not legal advice. Nothing was filed, sent, paid, published or shared.")
txt="\n".join(L)
open('../QUESTIONS-RESOLVED-2026-11-18.md','w',encoding='utf-8').write(txt)
json.dump({i:dict(status=D[i][0],ans=D[i][1],keys=D[i][2],ref=D[i][3]) for i in order},open('qr_final.json','w'),indent=1,ensure_ascii=False)
print(len(txt),cnt(R),cnt(A),cnt(H),len(order),nuniq)
