import json,re,os,subprocess,collections,markdown
import gen,merge,bundle_d
ROOT='/workspace/legal/09-new-ideas/chain-coverage-'
S=json.load(open('summary.json'))
TODAY='Monday, November 30, 2026, America/Los_Angeles'
FEEURL='https://www.uspto.gov/learning-and-resources/fees-and-payment/uspto-fee-schedule'
CSS='body{font-family:"Times New Roman",serif;font-size:11pt;margin:0.6in;line-height:1.35}table{border-collapse:collapse;width:100%;font-size:9.5pt}td,th{border:1px solid #444;padding:3px 5px;vertical-align:top}th{background:#eee}h1{font-size:16pt}h2{font-size:13pt;margin-top:18px}h3{font-size:11.5pt}code{font-size:9pt}'
def md2pdf(mdpath):
    h='<!doctype html><html><head><meta charset="utf-8"><style>'+CSS+'</style></head><body>'+markdown.markdown(open(mdpath).read,extensions=['tables'])+'</body></html>'
    hp=mdpath[:-3]+'.tmp.html'; open(hp,'w').write(h)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={mdpath[:-3]}.pdf',hp],check=True,capture_output=True,timeout=180)
    os.remove(hp)
def words_for(tag):
    out=[]
    for t in re.split(r'/|-',tag.replace(' ','')):
        t=t.strip
        if not t: continue
        if t.startswith('K'):
            e=gen.byid[t]; out.append((t,e['words'],e['words_src']))
        else:
            n=int(t.lstrip('#')); q,w=gen.quote(n); out.append((f'#{n} {gen.short_title(gen.rows[str(n)]["name"])[:90]}',q,w))
    if re.match(r'#66-#70',tag): out=[]; [out.append((f'#{n}',*gen.quote(n))) for n in (66,68,69,70)]
    return out
def fee(sheets):
    extra=0 if sheets<=100 else -(-(sheets-100)//50)
    return 65+90*extra, extra
PA={ # prior-art notes: what each shows, and what the section adds (plain, not legal opinion)
 'US 10,398,046 B2':'Rack leveling foot with damper. Does not show one wrap covering feet, pads, rack pieces and the whole rack (K1/K2).',
 'US 8,240,490':'Anti-vibration rack feet. No wrap over feet, pads and rack, no C/M/P wrap modes.',
 'US 6,138,979':'Isolating foot pad for heavy equipment. Pad alone; no rack-wide wrap.',
 'US 10,716,400':'Leveling of server racks. No wrap; no rack container modes.',
 'US 9,668,369 B2':'Collapsible enclosure cover for air flow. A cover, not a wrap that takes in the feet and pads; nearest for K2, so claim 1 keeps feet + pads + wrap together.',
 'CN 224459119 U':'Cable tray with vent slots top and bottom. Open tray, not an almost-closed pipe for carriers or light with a top vent strip and stacked pipes filling the space above (K3).',
 'CN 119093246 B':'Tray with cover opened into a semi-enclosed tray for heat. Closest to K3; the version adds carriers/light in the pipe and stacked pipes using the empty space above.',
 'US 4,438,340':'Domestic generator plus steam heating. Not a disconnected riser in a retrofit used to make or store power booked as tenant/owner credit (#343).',
 'US 3,913,331':'Building auxiliary power with steam supply. No disconnected-riser hookup and no tenant/owner credit account.',
 'US 2016/0215656 A1':'Quatro-generation with tenant consumers and a steam turbine. Closest to #343 credit idea; the version takes steam from a riser disconnected during the retrofit work.',
 'EP 0673798':'Each wheel driven by its own motor through a drive shaft. Close to #352; claim keeps the split-body vehicle placement of engine and battery.',
 'US 9,914,348 B2':'In-wheel electric motor assembly. Not a shaft per tire in the split-body layout.',
 'US 7,314,105 B2':'Axle with independent dual motors. Not one independent shaft per tire for all tires.',
 'US 4,305,555 A':'Solar power satellite with a relay satellite to ground. Closest to #322; the chain stores energy on each satellite and passes it on only when full, with self-driving and on-board coordination (#375) and a main ground hub (#369).',
 'Purdue SEDS 2016':'Constellation of mirrors to a hub, microwave to ground. No store-when-full relay chain.',
 'US 7,077,361':'Concentrator optics for power satellites. Optics only.',
 'DE 4008572 A1':'Desalination in concrete tunnels fed by tides. Not a tunnel network between water bodies and drought areas with canal-lock section doors for human/robot maintenance access (#321/#367).',
 'WO 1997/033832 A1':'Desalination with pipeline to shore reservoirs and aqueducts. No canal-lock access doors; no separate storage-and-desal facility arrangement as the owner describes.',
 'GB 2595270 B':'Intake-output for desalination in one tunnel. Single-plant tunnel, not a network.',
}
def packet_docs(b):
    s=S[b]; B=gen.BUN[b]; code,D,d=s['code'],s['docket'],s['dir']
    total=s['total']; f,extra=fee(total)
    sizefee='NO' if extra==0 else f'YES, {extra} × $90.00 micro (fee code 3085)'
    corr='Your home address (until counsel\'s office or a PO box is set up).'
    card=f'''# Patent Center filing card — {D} ({code})

{TODAY}. **Draft packet only. Nothing has been filed, sent, or paid.** You decide whether to file.

## Totals to say in the chat box
- Drawings PDF: **{s['draw']} sheets**, **{s['figs']} figures**
- Specification PDF: **{s['spec']} pages**
- Together for the size-fee count (specification + drawings): **{total} sheets**
- Size fee: **{sizefee}**
- Basic filing fee (if you certify micro): **$65.00 micro (fee code 3005, 37 CFR 1.16(d))**
- Total at micro: **${f:.2f}**

## What to type in each box (Patent Center, new provisional)

| Box | Type this |
|---|---|
| Application type | Provisional application for patent (35 U.S.C. 111(b)) |
| Title of invention | {code} — {B['title']} |
| Attorney docket number | {D} |
| Inventor name | the project |
| Inventor residence | California |
| Applicant | the project (inventor-applicant) |
| Entity status | Micro — only if you certify on form PTO/SB/15A. Micro is not automatic. |
| Correspondence address | {corr} |
| Benefit / priority | None. It incorporates the 27 filed provisionals by reference (listed in section 1 of the specification) but takes its own filing date. |
| First fee | Fee code 3005, $65.00 micro (37 CFR 1.16(d)). |
| Size fee | {"No. "+str(total)+" sheets, not more than 100." if extra==0 else "Fee code 3085, $90.00 micro for each additional 50 sheets over 100: "+str(extra)+" × $90.00."} |

## Document descriptions to pick for each upload
1. **{code}-specification.pdf** — choose **Specification** (it also holds the optional claims and abstract).
2. **{code}-drawings.pdf** — choose **Drawings-only black and white line drawings**.
3. **PTO/SB/15A** (micro-entity certification) — attach if you certify micro. You sign it yourself.
4. Fill the web ADS with the same title, docket, inventor, residence and correspondence. Do not upload the claim-review sheet, the prior-art check or this card.

## Fees (live, checked today)
Source: {FEEURL} — USPTO fee schedule, effective January 19, 2025 (last revised November 1, 2026)

| Code | Rule | Description | Micro amount |
|---|---|---|---|
| 3005 | 37 CFR 1.16(d) | Provisional application filing fee | $65.00 |
| 3085 | 37 CFR 1.16(s) | Provisional application size fee, each additional 50 sheets over 100 | $90.00 |

Confirm both on that page at the moment of filing.
'''
    open(f'{d}/{code}-filing-card.md','w').write(card); md2pdf(f'{d}/{code}-filing-card.md')
    # claim review
    cr=[f'# Claim-review sheet — {code} ({D})\n\n{TODAY}. For project. Tick one box per claim. Every claim below comes from your own words, quoted with the date. Optional claims only: a provisional does not need claims, and nothing here is filed.\n']
    for i,(c,tag) in enumerate(gen.CLAIMS[b],1):
        cr.append(f'## Claim {i}  [{tag}]\n\n> {c}\n\n**Your words:**\n')
        for lab,q,w in words_for(tag): cr.append(f'- {lab}: {q} — *({w})*')
        cr.append('\n☐ Approve  ☐ Change: ____________________  ☐ Drop\n')
    if not gen.CLAIMS[b]: cr.append('This packet has **no optional claims**: every section is described matter that strengthens wording already filed in general terms. Tick if you want claims drafted: ☐ yes, for: ____________\n')
    cr.append('\n## Sections without a claim\nEvery other section in the specification is kept as described matter (it still counts for priority later). Tick if you want a claim drafted for any of them: ☐ yes, which: ____________\n')
    cr.append('\n## Implementation options (section 11 of the specification)\nThese are labelled optional design choices, not your words. ☐ Keep all  ☐ Strike all  ☐ Strike these: ____________\n')
    open(f'{d}/{code}-claim-review.md','w').write('\n'.join(cr)); md2pdf(f'{d}/{code}-claim-review.md')
    # prior art
    pa=[f'# Prior-art check — {code} ({D})\n\n{TODAY}. Real references only, each found and opened by web search today using general technical terms (no claim text was searched). Not a legal opinion; counsel confirms before the nonprovisional.\n','| Reference | What it shows | What your section adds | Link |','|---|---|---|---|']
    for p,t,u in B['refs']: pa.append(f'| {p} | {t} | {PA.get(p,"")} | {u} |')
    if not B['refs']: pa.append('| (none new) | Each feature here is already named in general terms in a filed application (named under each section of the specification). No new search was run for this packet. | | |')
    pa.append('\nRows in this packet without a listed reference were not searched one by one; the incorporated applications and the chain register carry their earlier screens.')
    open(f'{d}/{code}-prior-art-check.md','w').write('\n'.join(pa)); md2pdf(f'{d}/{code}-prior-art-check.md')
    # adopted picks list (not in spec)
    ad=[f'# Adopted picks held out of {code} (your decision)\n\n{TODAY}. These {s["adopted"]} items are options you picked from test runs under your rule "?" (). They are logged in the chain register. They are **not** in the specification yet. Say "add picks" and they go in as a further section (more sheets may change the fee).\n','| ID | Pick as logged |','|---|---|']
    for v in [v for v in gen.VAR[b] if re.match(r'PICK|EXP',v['id'])]: ad.append(f"| {v['id']} | {gen.trimw(gen.vtext(v),200).replace('|','/')} |")
    open(f'{d}/{code}-adopted-picks-held.md','w').write('\n'.join(ad))
    rd=f'''# {code} packet ({D})

{TODAY}. Draft packet for the review. **Nothing filed, sent, or paid.**

- Specification: {code}-specification.pdf ({s['spec']} pages) — incorporates all 27 filed provisionals by reference; {len(B['keys'])+len(B['rows'])} new sections, each with your quoted words and date, parts with reference numerals, assembly, C/M/P modes; {s['own']} further chain versions in your words; parts list; implementation options (labelled, you accept/reject); {len(gen.CLAIMS[b])} optional claims; abstract.
- Drawings: {code}-drawings.pdf ({s['draw']} sheets, {s['figs']} figures; SVG sources in src/)
- Size-fee count: {total} sheets → ${f} micro.
- Filing card: {code}-filing-card.md / .pdf
- Claim-review sheet: {code}-claim-review.md / .pdf (Approve / Change / Drop per claim)
- Prior-art check: {code}-prior-art-check.md / .pdf
- Adopted picks held out (your call): {code}-adopted-picks-held.md
- Item numbers in this packet: {', '.join(B['keys']+['#'+str(n) for n in B['rows']])}
'''
    open(f'{d}/README.md','w').write(rd)
    return f,total
fees={b:packet_docs(b) for b in ['A','B','C','BC','D']}
json.dump(fees,open('fees.json','w'))
print(fees)
