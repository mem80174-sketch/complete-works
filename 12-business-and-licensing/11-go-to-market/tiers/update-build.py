import os,re
G='/workspace/legal/11-go-to-market'; W='/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/TIERS--2026-11-24.md'
TAG=''
NAMES='#30 Reserved heating / cooling or process media; DM line (diamond-replacement making methods); NM line (new media making); growth / making chamber line; Pockets line; coated-channel recipe line'
BLOCK=f"""
## Build package — the manufacturing know-how, licensable add-on ({TAG})

Source (the idea): , Tue Nov 24 2026 (): "". : "?" Earlier root: #0701, : "".

- **What it is:** a know-how license, under NDA, to the manufacturing methods, including using the inventions to build the inventions (the filed families can serve as the build tools: fab-shell kit 64/205,021, enclosures / flood / empty / seal 64/205,090, material regions 64/205,075, control layer 64/205,084, plus PPA-16 64/205,358).
- **Method names (names only; no details, recipes, settings, sizes or steps):** {NAMES}. Details stay sealed in the private trade-secret files for project and counsel only.
- **Where it sits:** included in the MAX combo and the MAX PROFIT combo; add-on to every hardware tier (fastest to build, supply chain, mid, upper, military — counsel / export gated); cheapest tier = paid NDA evaluation of the package; most options = à-la-carte add-on.
- **Deal mode:** trade-secret / know-how license under NDA, non-exclusive (design rule), field-of-use limited; never sold; never in a marketing PDF.
- **Value uplift:** OPEN (no sourced number).
- **Counsel flag:** know-how license terms (confidentiality and NDA scope, improvements / grant-back, term and survival, field of use, audit, return or destruction), reasonable-secrecy measures so the methods stay protectable as trade secrets, and export-control review of process know-how before any foreign or military talk.
"""
TROW="| Build package (add-on) | the manufacturing know-how, incl. using the inventions to build the inventions; add to any hardware tier ("+TAG+") | counsel / NDA gated; cost OPEN | know-how license (NDA) |"
def upd(p):
    s=open(p).read
    if 'Build package — the manufacturing know-how' in s: return 0
    n=0
    s,k=re.subn(r'(\n- \*\*MAX tier — best combo[^\n]*)',r'\1 **+ Build package** (the manufacturing know-how, NDA know-how license; '+TAG+').',s); n+=k
    s,k=re.subn(r'(\n- \*\*MAX PROFIT \(licensing, not building\):\*\*[^\n]*)',r'\1 **+ Build package** know-how license to each licensee (NDA; counsel flag; '+TAG+').',s); n+=k
    s,k=re.subn(r'(\n- \*\*MOST OPTIONS:\*\*[^\n]*)',r'\1 **+ Build package** add-on ('+TAG+').',s); n+=k
    s,k=re.subn(r'(\n\| Most options \|[^\n]*)',r'\1\n'+TROW.replace('\\','\\\\'),s); n+=k
    s=s.rstrip('\n')+'\n'+BLOCK; n+=1
    open(p,'w').write(s); os.chmod(p,0o600); return n
for f in ['CATALOG-FULL-PRIVATE.md','CATALOG-BUYERS-SELLERS-PRIVATE.md','CATALOG.md','MARKET-TIER-TREES.md','TIERS--2026-11-24.md']:
    print(f,upd(G+'/'+f))
open(W,'w').write(open(G+'/TIERS--2026-11-24.md').read); os.chmod(W,0o600)
p=G+'/INDEX.md'; s=open(p).read
if 'Build package' not in s:
    s=s.replace("| `TIERS--2026-11-24.md` |","| Build package () | The manufacturing know-how as a licensable NDA add-on (incl. using the inventions to build the inventions): in MAX and MAX PROFIT combos, add-on to every hardware tier. Private files use method names only; buyer-safe has one generic line. Value OPEN; counsel flag on know-how license terms. |\n| `TIERS--2026-11-24.md` |",1)
    open(p,'w').write(s); os.chmod(p,0o600); print('INDEX ok')
p=G+'/CATALOG-BUYER-SAFE.md'; s=open(p).read
L='Manufacturing know-how package available under NDA.'
if L not in s:
    s=s.replace('Deal modes: non-exclusive license, paid evaluation, joint development. US companies only.','Deal modes: non-exclusive license, paid evaluation, joint development. US companies only. '+L,1)
    open(p,'w').write(s); os.chmod(p,0o600); print('SAFE', s.count(L))
