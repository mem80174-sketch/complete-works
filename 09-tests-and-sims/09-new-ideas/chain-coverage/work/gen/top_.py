import json,re,os,shutil,sys
from docs2 import md2pdf
ROOT='/workspace/legal/09-new-ideas/chain-coverage-'
FP=json.load(open('final_packets3.json')); H=json.load(open('held_.json'))
import split_t3650u as SP; gen=SP.gen
order=['A','BC','D','X1','X2']
tot=sum(FP[k]['total'] for k in order); fee=sum(FP[k]['fee'] for k in order)
S3=json.load(open('summary3.json'))
def rowname(n): return gen.trimw(gen.clean_name(gen.short_title(gen.rows[str(n)]['name'])),80)
mv_rows='\n'.join(f'| #{n} | {rowname(n)} | {v[0]} | {v[1]} |' for n,v in H['rows'].items)
mv_ids='\n'.join(f'| {a} | {b} | {c} ({o}) | {t.replace("|","/")} | {w} |' for a,b,c,o,w,t in H['ids'])
from collections import Counter
cnt=Counter(c for _,_,c,_,_,_ in H['ids'])
tab='| Packet | Docket | Spec pages | Drawing sheets | Total sheets | Micro fee | Claims | §9 entries |\n|---|---|---|---|---|---|---|---|\n'+''.join(f"| {FP[k]['code']} | {FP[k]['docket']} | {FP[k]['spec']} | {FP[k]['draw']} | {FP[k]['total']} | ${FP[k]['fee']} | {FP[k]['claims']} | {FP[k]['n']} |\n" for k in order)+f'| **Total ready to file** | | | | **{tot}** | **${fee}** | | |\n'+f"| PN-8H (HELD, not to be filed) | JX-PPA-036 | {FP['H']['spec']} | {FP['H']['draw']} | {FP['H']['total']} | ($65 only if counsel clears it) | {FP['H']['claims']} | {FP['H']['n']} |\n"
upd=f'''
## Update  /  (Mon Nov 30, 2026, about 8:10–): export / secrecy-order split and H5

project (, verbatim): ""

**Nothing filed, paid or sent.** Every export- or secrecy-order-sensitive item was moved out of the five filing packets into **PN-8H (JX-PPA-036), HELD and not to be filed** until counsel finishes an export-control and secrecy-order (35 USC 181) review. Moved: **{len(H['rows'])} item rows** and **{len(H['ids'])} section-9 entries** ({', '.join(f'{v} from {k}' for k,v in cnt.items)}). The three HelioMesh optional claims moved with #322/#369/#375/#323; PN-8BC now has 13 claims (renumbered; chat approval  still stands).

**Screen used:** space power beaming / HelioMesh, space platforms and orbit, launch / re-entry / propulsion / rocket wording, qubit / trapped-ion / quantum, shield-type intercept items, radiation-hardened "outer space" parts, and anything fitted to a held row. Directed-energy, nuclear-adjacent and warship-like structures: none left in the five packets. (PPA-3 hull and PPA-5 return packs are already filed; see secrecy-review-.)

**Spec scrub:** no packet prints "(UNFILED DRAFT)", "optional design choice … not the words", or a sealed / secret / nuclear / military listing. Section 11 is now titled "Optional implementations" in neutral wording. Item #113's quote stops before the "secrets … nuclear" list (marked with …).

**H5 / TS-M02 prism-face spacer:** project first said trade secret (, : ""), then changed to file it (, : "."). It is now **PN-8E2 section 8.1** (numerals 6810–6815, FIG. 1), with parts, assembly, C/M/P modes, a line drawing and six real prior-art references (US 7,576,932; US 2009/0067072 A1; WO 2010/121054 A1; US 7,505,208 B1; US 9,110,153 B2; US 11,106,018 B2). The 0.5 µm MgF2-on-silica and silicon-face notes sit only under section 11 "Optional implementations" to accept or reject. It is not on any trade-secret list.

**Also removed from filing:** PICK261 (entry text says "optional specifics, OPEN", so it is not the words; logged VERIFY).

### Ready to file (five packets)
{tab}
Fees: provisional filing fee code 3005 $65 micro; size fee code 3085 $90 micro per extra 50 sheets over 100 (uspto.gov fee schedule, checked Nov 30, 2026). Every packet is at or under 100 sheets, so there are no size fees.

Next free docket: **JX-PPA-037**.

### Moved item rows
| Item | Plain name | From | Reason |
|---|---|---|---|
{mv_rows}

### Moved section-9 entries (new PN-8H numeral)
| New numeral | ID | From (old numeral) | Version | Reason |
|---|---|---|---|---|
{mv_ids}
'''
open(f'{ROOT}/UPDATE--EXPORT-SPLIT.md','w').write('# UPDATE  /  — export / secrecy split (PN-8H held) and H5 filed in PN-8E2\n'+upd); md2pdf(f'{ROOT}/UPDATE--EXPORT-SPLIT.md')
def app(p,head,body,marker='## Update '):
    s=open(p).read; s=s.split('\n'+marker)[0]; open(p,'w').write(s.rstrip+'\n\n'+body)
short=f'''## Update  /  ()
- **Ready to file:** {', '.join(f"{FP[k]['code']} ({FP[k]['docket']}, {FP[k]['total']} sheets, ${FP[k]['fee']})" for k in order)}. Total {tot} sheets, **${fee} micro**. None is over 100 sheets.
- **HELD, not to be filed:** PN-8H (JX-PPA-036, {FP['H']['total']} sheets): {len(H['rows'])} rows and {len(H['ids'])} entries that are export- or secrecy-order-sensitive. They wait for counsel (project ).
- **H5 prism-face spacer is FILED-READY** in PN-8E2 §8.1 ( words). It is not a trade secret.
- Next free docket: **JX-PPA-037**. Full list: `UPDATE--EXPORT-SPLIT.md`.
'''
# ledger md
p=f'{ROOT}/CHAIN-LEDGER-.md'; s=open(p).read
note=f'> **Update /:** {len(H["rows"])} rows and {len(H["ids"])} versions moved to the held PN-8H (JX-PPA-036, not to be filed) for export / secrecy-order review. H5 (TS-M02 prism-face spacer) is in PN-8E2 §8.1 from  words. The CSV "bundle" column carries each move. See UPDATE--EXPORT-SPLIT.md.\n\n'
if 'Update ' not in s:
    i=s.index('\n')+1; s=s[:i]+'\n'+note+s[i:]
open(p,'w').write(s)
app(p,'',upd.lstrip('\n'))
# bundling plan
p=f'{ROOT}/BUNDLING-PLAN-.md'; app(p,'',upd.lstrip('\n')); 
s=open(p).read; s=re.sub(r'^# BUNDLING PLAN.*?\n','# BUNDLING PLAN (updated  — see the last section for the current packet list)\n',s,count=1,flags=re.S); open(p,'w').write(s); md2pdf(p)
# README
app(f'{ROOT}/README-.md','',short)
# sealed list
app(f'{ROOT}/SEALED-LIST-.md','',f'''## Update  / 
- **PN-8H (JX-PPA-036) HELD, not to be filed:** the export- and secrecy-order-sensitive rows and versions (names and IDs in UPDATE--EXPORT-SPLIT.md and packets/JX-PPA-036-PN-8H/README.md). They are held for counsel, not sealed.
- **H5 / TS-M02 prism-face spacer:** briefly logged as a trade secret (, ). project changed this to file it (, ). It is in PN-8E2 §8.1 and is **not** on the trade-secret list.
''')
# future log
app(f'{ROOT}/FUTURE-LOG-RULES-.md','',f'''## Update : export / secrecy screen before every packet
Before any new packet is built, screen every entry (name, the quoted words, host, and the sim that chose it) for: space power beaming / HelioMesh, space platforms / orbit / lunar, launch / re-entry / propulsion / rocket, qubit / trapped-ion / quantum, crypto, directed energy, nuclear-adjacent, warship-like structures, and shield / intercept items. Matches go to a HELD packet for counsel, not into a filing (project ). Specs never print "(UNFILED DRAFT)", "optional design choice … not the words", or any sealed / secret / nuclear / military listing. Section 11 is titled "Optional implementations". **Next free docket: JX-PPA-037.**
''')
# gap list note
app(f'{ROOT}/GAP-LIST-.md','',short); md2pdf(f'{ROOT}/GAP-LIST-.md')
# E2 README
p=f'{FP["X2"]["dir"]}/README.md'; app(p,'','''## Update : H5 prism-face spacer (section 8.1)
The words (, ): "." Earlier context (): "?"
- Parts 6810–6815 (prism or pillar, reflecting face, light-interference spacer, spacer edge seal, outer light shield, protected beam path), assembly per section 7, FIG. 1 line drawing.
- Prior art fetched by general terms on Nov 30, 2026 (low-index optical coatings, frustrated total internal reflection, prism stray-light protection): US 7,576,932; US 2009/0067072 A1; WO 2010/121054 A1; US 7,505,208 B1; US 9,110,153 B2; US 11,106,018 B2.
- The MgF2 0.5 µm on silica and silicon-face notes appear only in section 11 "Optional implementations", for project to accept or reject.
''')
print(tot,fee)
