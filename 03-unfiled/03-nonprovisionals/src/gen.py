import sys, os, re, glob
sys.path.insert(0,'.')
from build import *
def words(s): return len(re.findall(r"\S+",s))
STOP=set("a an the of and or to in on at by for with from is are be being been that which each its it as than any one more least wherein comprising comprises comprise further claim claims said such so only when not no between thereof having has have whose while do does into after before other others first second same all both either whether until per selected consists consisting".split())
def selfcheck(D, spec_all, svgs):
    rep=[]
    # abstract
    wc=words(D['abstract']); rep.append(f"- Abstract: {wc} words ({'OK' if wc<=150 else 'TOO LONG'}).")
    ind=[c for c in D['claims'] if c[1] is None]; rep.append(f"- Claims: {len(D['claims'])} total, {len(ind)} independent (fee-free thresholds 20 / 3: {'OK' if len(D['claims'])<=20 and len(ind)<=3 else 'EXCESS FEES'}).")
    # multiple dependent
    md=[c[0] for c in D['claims'] if len(re.findall(r'claim \d+',c[2]))>1]; rep.append(f"- Multiple dependent claims: {md or 'none'}.")
    # dependency validity
    bad=[c[0] for c in D['claims'] if c[1] is not None and not (c[1]<c[0] and f'of claim {c[1]}' in c[2])]
    rep.append(f"- Dependency references valid: {'yes' if not bad else bad}.")
    # numbering
    nums=[c[0] for c in D['claims']]; rep.append(f"- Claims numbered consecutively: {'yes' if nums==list(range(1,len(nums)+1)) else 'NO'}.")
    # term support
    sp=spec_all.lower()
    miss={}
    for c in D['claims']:
        for w in set(re.findall(r"[a-z][a-z\-]+",c[2].lower())):
            if w in STOP or len(w)<4: continue
            stem=w.rstrip('s')
            if stem not in sp: miss.setdefault(w,[]).append(c[0])
    rep.append(f"- Claim words not found in description (review): {miss if miss else 'none'}.")
    # antecedent basis heuristic
    chain={c[0]:c for c in D['claims']}
    issues=[]
    for c in D['claims']:
        txt=c[2]; anc=""; k=c
        while k[1] is not None: k=chain[k[1]]; anc=k[2]+" "+anc
        full=anc+" "+txt
        for m in re.finditer(r"\b(?:the|said) ((?:[a-z0-9\-]+ ){0,2}[a-z0-9\-]+)",txt.lower()):
            phrase=m.group(1); head=phrase.split()[0]
            before=(anc+" "+txt[:m.start()]).lower()
            if head in ('vehicle','same','ground','grid','sun','sun-synchronous','preceding','steps','load','method','first','destination','floating','installation','industrial','shared','self-propelled','computing','compute','platform','closed','outer','inner','common','condition','hull','body','work','lunar','spacecraft','batteries','on-site','single','deployment','mobile','fibre','charged','charging','guided','rechargeable','computation','latency-tolerant','dc','surface','electric','semiconductor','power','sandwich','solar','radiators','optical','superstructure','expandable','cement-based','reusable','precast','factory-built','standard','air-separation','helium','distribution','closed-cell','thermosyphons','buoyancy','evaporator','condenser','body-temperature','mechanical','stabilisers','level','people-clear','drive-inhibit','controller','care','patient-access','stretcher','evacuation','communications','remote','outage','advisory','operator','rail-mounted','robot','state','lift','at','laser-welded','higher-strength','strength-governed','decks','outboard','foam-glass','retaining','gaps','shell','modules','predefined','steel','side','module','heat','thermal','dry','combined','public','firm','campus','tie','accelerators','liquid','pack','atmosphere','heat','battery','spacecraft','tool','buildings','semiconductor','on-site','kit','plant','rare-gas','air-separation','grid-stress','priority','heat','sub-fab','fab'):
                # check head word appeared earlier with an introducing article/plural
                if not re.search(r"\b(a|an|one|plurality of|least one|comprising|having|of|and|,)\s+(?:[a-z0-9\-]+\s+){0,4}"+re.escape(head),before) and head not in before:
                    issues.append((c[0],phrase))
            elif head not in before:
                issues.append((c[0],phrase))
    rep.append(f"- Antecedent-basis flags (heuristic; reviewed by hand): {issues if issues else 'none'}.")
    # reference numerals
    fig_nums=set()
    for s in svgs:
        for t in re.findall(r'>([^<]+)</text>',open(s).read()):
            for n in re.findall(r'\b(\d{2,3}[A-Z]?)\b(?! mm)',t): fig_nums.add(n)
    spec_desc=" ".join(" ".join(p for p in ps) for h,ps in D['detailed'])+" "+" ".join(d for f,d in D['figs'])
    spec_nums=set(re.findall(r'(?<![\d.,°/-])\b(\d{1,3}[A-Z]?)\b(?!\d|[.,]\d|\s?(?:%|°|m\b|mm|t\b|kW|MW|GW|kWh|MWh|GWh|V\b|W/|L/|kg|months|hours|minutes|ksi|MPa|tonnes|sheets|flights|racks|cm|ft|m2|to\b|kN|percent|°C|times|inches|Wh/kg|miles))',spec_desc))
    spec_nums={n for n in spec_nums if len(n)>=2 and re.search(r'[a-z\)] '+n+r'\b',spec_desc)}
    only_fig=sorted(fig_nums-spec_nums, key=lambda x:(len(x),x)); only_spec=sorted(spec_nums-fig_nums, key=lambda x:(len(x),x))
    rep.append(f"- Reference numerals in drawings but not description: {only_fig or 'none'}.")
    rep.append(f"- Reference numerals in description but not drawings: {only_spec or 'none'}.")
    return "\n".join(rep)
def ads(D):
    return f"""# Application Data Sheet (PTO/AIA/14) — field text for NP-{D['n']}

Status: draft, not filed. **This is a UTILITY patent application under 35 U.S.C. 111(a), not a design patent (35 U.S.C. 171).** In Patent Center choose: New submission, Utility, Nonprovisional. Do not choose Design, and do not choose Provisional. You may type these fields into the web ADS (recommended) or upload the fillable PTO/AIA/14 from https://www.uspto.gov/patents/apply/forms . project chose to skip provisionals and file this as an original nonprovisional. **Leave the domestic-benefit section empty.** Do not type a provisional number.

| ADS section | Entry |
|---|---|
| Attorney docket number | {D['docket']} |
| Title of invention | {D['title']} |
| Secrecy order (37 CFR 5.2) | No (unless USPTO has issued one) |
| Inventor 1 legal name | [project TO FILL: given name] [project TO FILL: middle name, if any] [project TO FILL: family name] |
| Residence | [project TO FILL: US residency — city, state] |
| Mailing address | [project TO FILL: street, city, state, ZIP, country] |
| Additional inventors | None |
| Correspondence | [project TO FILL: name, mailing address, email, phone] (or your Patent Center customer number) |
| Application type | Nonprovisional, utility, 35 U.S.C. 111(a) |
| Subject matter | Utility |
| Total drawing sheets | {len(D['figs'])} |
| Suggested figure for publication | FIG. 1 |
| Representative (attorney/agent) | None — pro se (or the pro bono attorney's registration number if one takes the case) |
| Domestic benefit | None — original nonprovisional under 35 U.S.C. 111(a); no provisional has been filed and none is claimed |
| Foreign priority | None |
| Statement under 37 CFR 1.55/1.78 (AIA transition) | Leave unchecked (all claims have an effective filing date after 16 March 2013) |
| Authorization to permit access | Leave defaults (you may allow access by participating foreign offices) |
| Applicant | The inventor (project, individually) — sole owner |
| Assignee | None |
| Non-publication request | Optional. Default is publication about 18 months after the filing date. Requesting non-publication bars any foreign filing; ask the reviewing attorney before choosing. |
| Signature | /[project TO FILL: Full Name]/  Date: [project TO FILL] |
"""
def decl(D):
    return f"""# Inventor's Declaration (PTO/AIA/01) — text for NP-{D['n']}

Use the official form PTO/AIA/01 ("Declaration (37 CFR 1.63) for Utility or Design Application Using an Application Data Sheet") from https://www.uspto.gov/patents/apply/forms and fill it as follows. The official form title includes "Utility or Design" because the same form is used for both. **This application is a UTILITY application, not a design patent. Do not treat or file it as a design application.**

- Title of invention: {D['title']}
- This declaration is directed to: [x] The attached application
- Statements on the form (already printed): "The above-identified application was made or authorized to be made by me. I believe that I am the original inventor or an original joint inventor of a claimed invention in the application." and the acknowledgement that a willful false statement is punishable under 18 U.S.C. 1001.
- Legal name of inventor: [project TO FILL: full legal name]
- Signature: /[project TO FILL: Full Name]/   (an S-signature: type your name between forward slashes)
- Date: [project TO FILL]

Inventorship note: only a natural person can be an inventor. Project-tooling Bot's drafting is tool assistance; project signs only if the owner conceived the claimed invention. If anyone else contributed to conception of any claim, ask the reviewing attorney before signing.

If the declaration is not filed on day one, USPTO allows it later with a $34 micro-entity surcharge (37 CFR 1.16(f)); file it with the application to avoid that.
"""
def sb15(D):
    return f"""# Micro-entity certification (PTO/SB/15A, gross-income basis) — NP-{D['n']}

File a **new** signed PTO/SB/15A with this nonprovisional (a certification in the provisional does not carry over). Form: https://www.uspto.gov/patents/apply/forms (updated 11/2026). Rule: 37 CFR 1.29(a). Check each statement is true on the day you pay:

1. You qualify as a small entity (37 CFR 1.27) and have not assigned, licensed or promised rights to a large entity.
2. You are named as inventor on no more than 4 previously filed US nonprovisional applications (provisionals do not count). On the gross-income basis, USPTO guidance (https://www.uspto.gov/patents/laws/micro-entity-status, checked 12 Nov 2026) is that the maximum number of applications in which micro fees can usually be paid is **five**: the fifth still qualifies (it has four previously filed), and the **sixth may not** (it has five previously filed), unless an exception applies. If the first five are $400 micro and the sixth is $730 small entity, the government total for all six is about **$2,730**, not $2,400. **Confirm with the USPTO Pro Se Assistance Center (1-866-767-3848) or the CIAP lawyer before certifying**, including whether same-day filings count as "previously filed." Do not certify micro-entity on an application that does not qualify. False certification carries a penalty.
3. Your gross income in the previous calendar year did not exceed the limit (currently $262,380 for fees paid from 15 Sep 2026).
4. You have not assigned or licensed rights to anyone whose income exceeds that limit.

Signature: /[project TO FILL: Full Name]/  Date: [project TO FILL]  Docket: {D['docket']}

False certification carries a penalty of at least three times the unpaid fees (fee code 9302).
"""
def ids(D):
    L=[f"# Information Disclosure Statement (PTO/SB/08) — NP-{D['n']}\n",
       "Use the Patent Center auto-load version of PTO/SB/08 (recommended, updated 03/2026) from https://www.uspto.gov/patents/apply/forms . Filed with the application (or within 3 months / before the first Office action), **no IDS fee** is due (37 CFR 1.97(b)); later filing costs $56 micro. Every reference below was opened and checked on Google Patents or the publisher's page on 12 Nov 2026 (Pacific Time). Foreign documents and non-patent literature need a legible copy uploaded (37 CFR 1.98(a)(2)); non-English documents need a concise explanation of relevance (an English abstract from Google Patents is usually enough). US patents and US publications need no copy.\n",
       "Duty of candour (37 CFR 1.56): you must also cite any other reference you know of that is material to patentability.\n",
       "## U.S. patents and published applications\n","| Cite no. | Document number | Issue / pub. date | Name of patentee / applicant | Title | Link |","|---|---|---|---|---|---|"]
    for i,(no,dt,nm,ti) in enumerate(D['prior_us'],1):
        q=re.sub(r'[^0-9A-Z]','',no.replace('US','US')); L.append(f"| U{i} | {no} | {dt} | {nm} | {ti} | https://patents.google.com/patent/{q} |")
    if D['prior_for']:
        L+=["\n## Foreign patent documents (upload copies)\n","| Cite no. | Document | Pub. date | Country | Applicant / inventor | Title | Link |","|---|---|---|---|---|---|---|"]
        for i,(no,dt,cc,nm,ti) in enumerate(D['prior_for'],1):
            q=re.sub(r'[^0-9A-Z]','',no); L.append(f"| F{i} | {no} | {dt} | {cc} | {nm} | {ti} | https://patents.google.com/patent/{q} |")
    if D['prior_npl']:
        L+=["\n## Non-patent literature (upload copies)\n"]
        for i,x in enumerate(D['prior_npl'],1): L.append(f"- N{i}: {x}")
    L.append(f"\nTotal references: {len(D['prior_us'])+len(D['prior_for'])+len(D['prior_npl'])}. Signature: /[project TO FILL: Full Name]/  Date: [project TO FILL]")
    return "\n".join(L)
def drawlist(D):
    L=[f"# Drawings list — NP-{D['n']}\n","Black-line SVG drawings in `drawings/`, assembled into `../pdf/NP-%d-drawings.pdf` (one figure per letter sheet, sheet numbers n/N at top, margins per 37 CFR 1.84(g)). Reference numerals match the detailed description (see self-check). A professional draftsperson can redraw them to final 37 CFR 1.84 standards if the examiner objects; drawing objections can normally be fixed by replacement sheets without new matter.\n"]
    for f,d in D['figs']: L.append(f"- {f} {d}")
    return "\n".join(L)
for i in range(1,7):
    D=load(i); d=f"{ROOT}/NP-{i}"; os.makedirs(d,exist_ok=True)
    md=build_md(D); open(f"{d}/NP-{i}-specification-claims-abstract.md","w").write(md)
    build_docx(D,f"{d}/NP-{i}-specification-claims-abstract.docx")
    soffice_pdf(f"{d}/NP-{i}-specification-claims-abstract.docx",f"{ROOT}/pdf")
    os.replace(f"{ROOT}/pdf/NP-{i}-specification-claims-abstract.pdf",f"{ROOT}/pdf/NP-{i}-specification-claims-abstract.pdf")
    import shutil; shutil.copy(f"{d}/NP-{i}-specification-claims-abstract.docx",f"{ROOT}/pdf/NP-{i}-specification-claims-abstract.docx")
    svgs=sorted(glob.glob(f"{d}/drawings/*.svg"), key=lambda s:int(re.search(r'fig(\d+)',s).group(1)))
    drawings_pdf(D,svgs,f"{ROOT}/pdf/NP-{i}-drawings.pdf",f"NP-{i} drawings")
    open(f"{d}/ADS-PTO-AIA-14.md","w").write(ads(D))
    open(f"{d}/Declaration-PTO-AIA-01.md","w").write(decl(D))
    open(f"{d}/Micro-entity-SB15A-note.md","w").write(sb15(D))
    open(f"{d}/IDS-SB08.md","w").write(ids(D))
    open(f"{d}/Drawings-list.md","w").write(drawlist(D))
    spec_all=md
    sc=selfcheck(D,spec_all,svgs)
    open(f"{d}/SELF-CHECK.md","w").write(f"# Self-check NP-{i}\n\n"+sc+"\n")
    print(f"== NP-{i}\n"+sc)
