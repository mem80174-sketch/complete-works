import markdown, subprocess, os
from PIL import Image, ImageDraw, ImageFont
G='/workspace/legal/11-go-to-market'
md=open(G+'/TIERS--2026-11-24.md').read()
html="<html><head><meta charset='utf-8'><style>body{font-family:DejaVu Sans;font-size:9pt}table{border-collapse:collapse;font-size:6.5pt}td,th{border:1px solid #999;padding:2px}</style></head><body>"+markdown.markdown(md,extensions=['tables'])+"</body></html>"
open('/tmp/.html','w').write(html)
subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer','--print-to-pdf='+G+'/TIERS--ADDENDUM.pdf','/tmp/.html'],capture_output=True)
os.chmod(G+'/TIERS--ADDENDUM.pdf',0o600)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',32); B=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
COL={'green':(20,120,50),'lime':(90,140,20),'yellow':(170,140,0),'orange':(200,100,0),'red':(180,30,30)}
def wrap(d,t,f,w):
    out=[];
    for para in t.split('\n'):
        line=''
        for word in para.split(' '):
            tt=(line+' '+word).strip()
            if d.textlength(tt,font=f)<=w: line=tt
            else: out.append(line); line=word
        out.append(line)
    return out
cards=[
('green','1 · Your tiers, floor to ceiling',"Cheapest: control / software / design licenses + paid evaluations (easy, low cost).\nFastest to build: container superunit on public rack parts, hose/snake on fluid lines, rack links on public transceivers.\nSupply chain: US / allied / world parts lists for every hardware item. Licensees US companies only.\nMid: add-on options on paths, chambers, materials.\nUpper: superunit + rack links + super cable in a container.\nMax: full superunit stack + campus / fab / orbital (hardest, priciest).\nMax profit: license the core suites to many US companies, no exclusivity, plus your Build package.\nMost options: full portfolio look + packs B1–B9.\nBuild package (your manufacturing know-how, NDA): add-on to any hardware tier."),
('green','2 · Best max-tier combo',"Superunit Full Stack (P, NDA flagship):\nPPA-16 #258–#266 + optical memory (64/205,038) + paths (,061) + energy door (,050) + rack frame (,075) + container / flood / gel (,090) + control (,084) + campus (64/204,991).\nYour picks 1 and 3, choice 2 BOTH.\nPlus your Build package: your manufacturing methods, incl. using your things to build your things (NDA know-how license; value OPEN).\nRunner-ups: superunit + campus + fab park; superunit + orbital (export review first)."),
('lime','3 · Combos for the other tiers',"Upper: superunit + rack links + super cable in a 40 ft container + control.\nMid: super cable + chambers (#261–#264) on your paths; or stack-cup fill as a path add-on.\nFastest: box-cell superunit in a standard container.\nCheapest: control layer + GPU software platform evaluations; light-only thick cable license.\nMilitary (counsel / export gated): service vehicle, marine / hull, control-only, fieldable container superunit."),
('yellow','4 · License, partner, sell',"License = default for everything.\nPartner-able (needs a build): 22 rows, incl. #11 rack board, #12, the campus / fab / orbital / vehicle / marine systems, #261, #264, #265, #266.\nLicense-only: trade-secret pointers (NDA fee only), software and security rows, rows still needing a coverage check, and the add-on options (239 rows).\nSell = lawyer flag: it ends your royalties and counts as exclusivity."),
('yellow','5 · Normal vs yours (40 ft container)',"Worst: 15 racks vs about 24 racks' worth of yours (1.6×).\nMid: 16 racks vs about 44.5 racks' worth (2.8×).\nBest: 18 racks vs about 66 racks' worth (3.7×).\nOther spaces (worst–best): 20 ft 1.7–3.2×; your cases 2.8–5.1×; open room 2.4–4.3×; flood/gel 2.2–3.8×; wall unit 0.7–1.7× and one cabinet 0.5–1.4× (loses at worst/mid). Geometry from example sizes, not measured.\nAverage hop to a part: 1.7 m → 0.4 m (mid).\nRack links lose about 13 dB less than tray-fed racks, about 24 dB less than end-fed (public math).\nHeat and power at that density: OPEN."),
('orange','6 · Supply chain outside the US',"Three parts lists per your #20: United States, allied (China-free), world.\nOutside the US = parts suppliers only, for now.\nLicensing stays with US companies (your rule).\nLawyer flag: export-control check (EAR / ITAR) before any military or foreign talk.\nCountry list and supplier names: OPEN."),
('red','7 · Still open / kept out',"Official efficiency numbers unchanged (energy door 1.875 vs your 2.8 bar, and the rest).\nRoyalty bands are estimates only; real deal floor is $0 until a deal.\nKept out (not yours): CHOICE 1, R1, A, and the stack-cup / stripath / losscut choices.\nNo step4 run needed. PPA-16: filed Nov 24, 2026, 64/205,358 (28 pp + 34 sheets, 59 claims)."),
]
paths=[]
for i,(c,t,body) in enumerate(cards,1):
    tmp=Image.new('RGB',(1080,10)); d=ImageDraw.Draw(tmp)
    lines=wrap(d,body,F,1000); h=40+60+30+len(lines)*44+40
    im=Image.new('RGB',(1080,h),'white'); d=ImageDraw.Draw(im)
    d.rectangle([0,0,1080,110],fill=COL[c]); d.text((40,32),t,font=B,fill='white')
    y=140
    for ln in lines: d.text((40,y),ln,font=F,fill=(20,20,20)); y+=44
    p='/workspace/cards/TIERS--%02d.png'%i; im.save(p); os.chmod(p,0o600); paths.append((p,h))
print(paths)
