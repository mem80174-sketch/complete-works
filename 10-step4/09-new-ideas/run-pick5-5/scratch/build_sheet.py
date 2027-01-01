import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from narrow_data import NAR4,DEMOTE4,NAR5,G,GNAME
from ppa21_data import FAM
from twin_data import ITEMS
from art_pn4 import ART4
from art_pn5 import ART5
from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
BOX='☑ **Yes** (: "yes to all") &nbsp; ☐ No &nbsp; ☐ My own idea'
def arts(a,n=3): return '<br>'.join('%s: %s'%(x[0],x[1]) for x in a[:n])
def opt(t,lim=None):
    nm,wh,do,mk=t
    s='**%s** (%s) — it would %s. Built as: %s.'%(nm,wh[0].lower+wh[1:],do,mk[0].lower+mk[1:])
    return s
L=[];w=L.append
w('# PARTS AND PROBLEMS SHEET —  (ANSWERED : yes to all 55 rows)')
w('> **DECISION (, , verbatim):** " 😌". All 55 rows are recorded as **accepted by project**. Each proposal below stays labelled **optional design choice, accepted by project **: accepted them, the owner did not conceive them, and they are not reworded as the ideas. **Inventorship flag stays** (USPTO revised guidance of Nov 28, 2025, Fed. Reg. 2025-21457): counsel decides who is an inventor. Rows: PN-3 4, PN-4 10, PN-5 28, PN-6 6, PN-7 7.\n')
w('**PRIVATE. Draft aid. Nothing filed, sent or paid.** Sat Nov 28, 2026 (Pacific time). You asked () what "restated" meant. It does not mean typing anything again. This sheet turns each open point into a **problem for you to solve**, and shows the analysis\'s idea next to it so you can accept it, reject it, or replace it with your own.\n')
w('## How to use it\n')
w('- Each row says: this claim is close to this named older document (a free web screen, not a legal opinion). **What extra part or feature, one you could point to on a drawing, would make your version different?**')
w('- The row then shows **the analysis\'s option**. It is the analysis\'s proposal, **not your idea**, and it stays labelled that way unless you adopt it. Tick one box: **Yes** (I accept this as the extra part), **No** (drop it; the claim stays broader and weaker), or **My own idea** (write it, or just tell me, and your words go in the files as yours).')
w('- You can skip rows. A skipped row stays an optional design choice, flagged. Under the USPTO guidance of Nov 28, 2025 (Fed. Reg. 2025-21457) only a person who conceives the complete invention is an inventor, so your own ideas matter most; counsel decides inventorship.')
w('- Nothing here is sealed. Sealed and military items are not on this sheet.\n')
n=0
def sec(title,intro,rows,cols=('#','Draft / claim','The problem to solve','Closest older documents (named)','optional design choice (accept / reject / replace)','Your answer')):
    global n
    w('\n## '+title+'\n'); w(intro+'\n')
    w('| '+' | '.join(cols)+' |'); w('|'+'---|'*len(cols))
    for r in rows:
        n+=1; r=list(r); r[3]="optional design choice, accepted by project  (not the idea; counsel decides inventorship): "+r[3]; w('| %d | %s |'%(n,' | '.join(r+[BOX])))
# PN-3
P3=[('PN-3 claim 1 (fin block)','A liquid cooling block whose fin shape is chosen from the pump curve is already patented. What extra decision rule or part would make your fin block differ?','US 5,983,997 (fin pitch from the pump curve); US 2026/0047035 A1 (fin density from hot spots)','**Mode table** keyed by liquid class AND pump class (three classes each), so the shape follows both, not the pump curve alone. (optional proposal.)'),
('PN-3 claim 6 (thin header)','Thin manifolds of 0.5 to 2 mm are old. What header width should your claim cover?','US 7,353,859 (0.5 to 2 mm)','Wider than 2 mm and not wider than 6 mm in claim 6; your approved 2.5 to 4.5 mm in claim 7. (Decided on your "do what you think is best"; you can change it. See header/HEADER-DECISION-.)'),
('PN-3 hybrid claim','A fin block that also carries a heat pipe or phase change layer is common. How low should the pump pressure be before the hybrid counts?','CN107146938A and others (tree headers); hybrid cold plates','Hybrid only at about 1 kPa or less, with a 5 kPa fallback. (optional proposal.)'),
('PN-3 claim 13 (pump classes)','The three pump classes 2, 10 and 50 kPa are model assumptions. Are these the right classes?','none (a definition)','About 2, 10 and 50 kPa for classes C, M and P. (ASSUMED; optional proposal.)')]
sec('1. PN-3 fin block — the open choices','Four points where made a choice for you.',[[a,b,c,d] for a,b,c,d in P3])
# PN-4
rows=[]
for fid,title,*_ in FAM:
    if fid in DEMOTE4: continue
    v,a=ART4[fid]; t,lim=NAR4[fid]
    rows.append(['PN-4 family %s: %s'%(fid,title),'The main claim is close to the art named (verdict: %s). What extra part would make this family differ?'%v,arts(a),opt(t)])
sec('2. PN-4 (improvements) — the 10 independent families with a 4th part','Six more families (%s) were made dependent features because the art is crowded; they have no 4th part to choose.'%', '.join(sorted(DEMOTE4)),rows)
# PN-5
rows=[]
for tw,sid,title,*_ in ITEMS:
    v,a=ART5[tw]; t,lim=NAR5[tw]
    rows.append(['PN-5%s %s: %s'%(G[tw],tw,title),'The main claim is close to the art named (verdict: %s). What extra part would make this system differ?'%v,arts(a),opt(t)])
sec('3. PN-5A to PN-5D — the 28 systems with a 4th distinguishing part','PN-5A, 5B and 5C need an export review before anything is filed; no sealed system is on this sheet.',rows)
# PN-6
P6=[('PN-6 claim 1 (steam-riser retrofit)','Turning a steam building into a low-pressure vapor system with heat pumps is public. What extra part lets you run one riser at a time beside live steam?','US 2011/0198406 A1; US 11,131,465 B2; US 2007/0000267 A1','**Swing connection (1424) with a feed interlock (1426)** so a riser can never be fed from both sources. (optional proposal.)'),
('PN-6 claim 9 (pilot riser)','Nothing found says when a riser may be switched. What test should decide?','none found','**Leak-up gate (1430)**: feed only after a pressure-decay test of the zone passes a set rate; start with one pilot riser. (optional proposal.)'),
('PN-6 claim 3','Vacuum-rated radiator vents are crowded. Keep as a dependent only?','US 2011/0198406 A1; US 9,046,896','**Vacuum check vent (1432)** on each radiator, dependent only. (optional proposal.)'),
('PN-6 lead mode','Do you lead with the staged one-riser mode (B1b) or the whole-building mode (B1a)?','US 8,702,013 B2; US 2021/0333007 A1 (whole building)','Lead with B1b (staged); keep B1a in claim 13. (optional choice.)'),
('PN-6 hot-water options','Should hot water be in at all?','dispatch patents (crowded)','Heat-pump water heater add-on (1446) and preheat coil (1448), both optional design choices, dependent only.'),
('PN-6 energy modes','Which energy modes stay as modes?','dispatch patents (crowded)','Energy options E-auto, E-HP, E-gas and E-hybrid kept as modes, not independent claims. (optional choice.)')]
sec('4. PN-6 — steam-riser retrofit: 4th parts and design choices','You picked B1 (). The parts below are the analysis\'s way of building it.',[[a,b,c,d] for a,b,c,d in P6])
# PN-7
P7=[('PN-7 claim 1 (sewage ride-through)','Battery backup for sewage ejector pumps is a listed product, and robots that clean wet wells are published. What extra part makes yours differ?','SEC America 1733 (product); US 9,525,309 B2; US 10,954,661 B2; WO 2021/072459 A1; US 6,189,811 B1','**Spider service unit (1616) docking at a pit docking port (1618)** to haul solids, plus a solar trickle input (1612) and a held last-cycle reserve. (optional proposal; the spider family itself is not yet described anywhere.)'),
('PN-7 claim 11 (flooded vault sink)','Water cooling of underground transformers is public. What extra part makes yours differ?','JP H03150813 A; US 6,842,718 B2; US 9,620,276 B1; CN 106876097 A','**Protective mat set (1642)** around the controls plus a **condition interlock (1648)** that allows flood-water flow only when a pressure test and a water-level condition are met. (optional proposal.)'),
('PN-7 claim 12 (hydro)','Should the small flood-flow wheel be in? It makes only tens of watts.','none specific','Micro-hydro wheel (1644) and power store (1646) for lights and sensors only; never runs the pump. (optional proposal, dependent.)'),
('PN-7 claim 21 (in-unit heat pump loop)','Heat-pump water loops, ice storage and isolating exchangers are each public. What extra part makes yours differ?','US 6,041,613 A; US 8,707,723 B2; US 2024/0361045 A1; US 10,767,936 B2','**Remainder cap controller (1674)** so each draw (cooling, hot water, store charge) takes only the unused remainder of a shared capacity, plus an isolating exchanger (1664) and backflow break (1666) and no outdoor condenser. (optional proposal.)'),
('PN-7 claims 27-29 (hypocaust wall loop)','Wall channels with natural flow are old (hypocaust). How should it link to the ice store?','US 7,066,239 B2; US 4,411,255 A; DE 10019931 C1; US 2018/0283711 A1','**Wall loop link (1692)** from the fibre-ice store to the wall channel set (1686), with dampers and valves (1690) and optional gel-pad packing (1688); dependent only. (optional proposal.)'),
('PN-7 claim 25 (hot water preheat)','Should the isolated loop also preheat domestic hot water?','US 2018/0356130 A1 (cascaded recovery)','Hot water preheat coil (1684). optional design choice, dependent.'),
('PN-7 tiers C, M, P','What sizes should the three tiers be?','none (a definition)','Pit store about 4 / 16 / 60 hours; vault sink about 1 / 3 / 10 kW; ice store about 0.5 / 1 / 2.5 cubic metres. (ASSUMED; optional proposal.)')]
sec('5. PN-7 — water-side retrofits: 4th parts and design choices','You said yes () to a seventh provisional for C1, C6, C2+C3 and the hypocaust coupling. The parts are the analysis\'s.',[[a,b,c,d] for a,b,c,d in P7])
w('\n## Totals\n')
w('%d rows: PN-3 %d, PN-4 %d, PN-5 %d (28 systems), PN-6 %d, PN-7 %d. All options are the analysis\'s until you tick Yes or write your own; **nothing was reworded as yours**.'%(n,len(P3),len(rows)*0+10,28,len(P6),len(P7)))
w('\nIf a faster way helps: reply with the row numbers you accept, reject, or want to replace (for example "accept 1-10, reject 14, own idea on 33").')
open(R+'sheet/PARTS-AND-PROBLEMS-SHEET-.md','w').write('\n'.join(L)+'\n')
topdf(R+'sheet/PARTS-AND-PROBLEMS-SHEET-.md',landscape=True,css_extra='td,th{font-size:8px}')
print(n)
