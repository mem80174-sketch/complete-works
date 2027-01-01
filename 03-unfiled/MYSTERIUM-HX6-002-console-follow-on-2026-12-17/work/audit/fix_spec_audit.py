import docx, re, copy
from docx.shared import Pt
P='/workspace/legal/MYSTERIUM-HX6-002-console-follow-on-2026-12-17/MYSTERIUM-HX6-002_Provisional_Specification.docx'
d=docx.Document(P)

def fix_runs_text(container_paras):
    n=0
    for p in container_paras:
        if 'optical optical' in p.text.lower():
            # join runs approach: replace within runs if possible
            full=p.text
            new=re.sub(r'[Oo]ptical optical','Optical',full)
            if p.runs:
                p.runs[0].text=new
                for r in p.runs[1:]: r.text=''
            n+=1
    return n
cnt=fix_runs_text(d.paragraphs)
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            cnt+=fix_runs_text(c.paragraphs)
print('optical fixed',cnt)

bill=d.tables[6]
rows={r.cells[0].text.strip():r for r in bill.rows[1:]}
for k,v in (('7606A','First direct-current inlet of the dock case'),('7606B','Second direct-current inlet of the dock case')):
    c=rows[k].cells[1]; c.paragraphs[0].runs[0].text=v
    for r in c.paragraphs[0].runs[1:]: r.text=''

def unit_of(n):
    k=int(re.sub(r'[A-Z]','',n))
    if n in ('7606A','7606B'): return 'Dock case 80'
    if n in ('7600','7602','7604'): return 'Console; dock case 80 for the sharing controller'
    if 7620<=k<=7633: return 'Console and units with moving parts, as fitted'
    if 7640<=k<=7643: return 'Each screen: companion 200, handheld 202, display unit 1300'
    if k in (7650,7652,7653,7654,7655,7660,7670,7680) : return 'Companion screen 200'
    if k in (7651,7661,7671,7681): return 'Handheld 202'
    if 7662<=k<=7665 or 7672<=k<=7674 or 7684<=k<=7690: return 'Companion screen 200 and handheld 202'
    if k==7682: return 'Each controller half 100'
    if k==7683: return 'Dock case 80'
    if k==7707: return 'Companion screen 200 and handheld 202'
    if 7700<=k<=7781 or 9170<=k<=9176: return 'Console, display unit or HyperID module, as described'
    if k<40 or 60<=k<=76 or 400<=k<=432 or 500<=k<=508 or 600<=k<=816 or k in (450,451,452,453,454,455,456,457,458,459,460,461,462,463,464,467): return 'Console'
    if 41<=k<=53: return 'Console, I/O bay panel 76'
    if k in (465,466) or k in (90,92): return 'Cartridge 90 or 92'
    if 80<=k<=86: return 'Dock case 80'
    if 100<=k<=156: return 'Controller'
    if k in (200,204,206,208): return 'Companion screen 200'
    if k in (202,246): return 'Handheld 202'
    if 238<=k<=248 and k!=246: return 'Companion screen 200 and handheld 202'
    if 210<=k<=236: return 'Forearm holsters'
    if 5500<=k<=5534: return 'Link, mesh or drone relay'
    if 1300<=k<=4034: return 'All-in-one display unit 1300, screen or stand'
    return 'As described'

def material(name,cat):
    s=name.lower()
    rules=[
     (r'potting|gel host','Two-part epoxy, silicone or polyurethane potting compound, generic'),
     (r'filler','Pigment, carbon, barium sulfate or tungsten powder filler, generic'),
     (r'trace|loop in the|seal-break|tamper-evident seal','Conductive trace film, printed trace, mesh, foil or void-pattern label, generic'),
     (r'secure element|secure core|stored key|tamper detector|keys and firmware|ledger|event recorder','Secure element or security monitor with key store, generic'),
     (r'stored-energy|battery|coin','Coin cell, supercapacitor or rechargeable pack, generic'),
     (r'sensor|photodiode|pin diode|contacts|monitor|reader','Sensor or monitor circuit, generic'),
     (r'fan','Axial fan, generic'),
     (r'vapor chamber|spreader|heat pipe|fin|heat-sink|heat link|cooling|cold|thermal|heat','Metal, graphite laminate or heat-pipe part, generic'),
     (r'board|processor|chiplet|logic|system-on-chip|memory|controller|module|circuit|power|converter|regulator|readout|delay|driver|actuator','Electronic board, chip, module or electromechanical part, generic'),
     (r'port|inlet|connector|cable|jack|link|radio|wireless|antenna|tether|feed','Electrical connector, cable, radio or converter, generic'),
     (r'prism|light|optical|reflector|emitter|display|panel|visual|glass|window|diffus','Optical, display or transparent part, generic'),
     (r'medium|liquid|paste|gas|coolant|water|ballast','Fluid, gel, paste or ballast material, generic'),
     (r'pump|valve|manifold|channel|reservoir|vent','Fluid-handling part, generic'),
     (r'spring|pin|screw|latch|pawl|hinge|pivot|rail|guide|lock|lever|cam|stop|boss|button|trigger|switch','Metal or molded polymer mechanical part, generic'),
     (r'shell|case|housing|frame|cover|facet|ceiling|base|foot|feet|stand|bezel|wall|skin|plate|body|structure|band|outline|pocket|strap|brace|cuff|grip|flange|holster|dock|cartridge|container','Polymer, metal, glass or fabric structural part, generic'),
     (r'stage|position|direction|mode|stow','Label of a stage, position, direction or mode'),
    ]
    for pat,m in rules:
        if re.search(pat,s): return m
    return cat

def setcell(c,txt):
    p=c.paragraphs[0]
    if p.runs:
        p.runs[0].text=txt
        for r in p.runs[1:]: r.text=''
    else:
        p.add_run(txt)
    for r in p.runs: r.font.size=Pt(8)

for r in bill.rows[1:]:
    n=r.cells[0].text.strip(); name=r.cells[1].text.strip()
    setcell(r.cells[2], 'Serves as the '+name[0].lower()+name[1:]+' of its unit, as described in the specification')
    setcell(r.cells[3], material(name, r.cells[3].text))
    setcell(r.cells[4], unit_of(n)+'; quantity as stated in the description or the bill of materials')

# assembly expansion
paras=d.paragraphs
anchor=[p for p in paras if p.text.startswith('[0414]')][0]
model=[p for p in paras if p.text.startswith('[0413]')][0]
new=[
"[0415] Console, detailed sequence (FIG. A1, FIG. A2, FIG. F1). (1) Prepare the base: fit the feet 26 and bond the full-base spreader 24 to the base inner face with thermal interface material (Step 1). (2) Mount the hot-core board 22 on standoffs over the spreader 24 with the voltage regulator module 816 and the core module 467, and fit the console secure core 450 with its frame 462 (Steps 2 and F6 as applied to the console). (3) Lower the vapor chamber 18 onto the dies and seat the fin stack 20 (Steps 3 and 4), and fit the sealed storage plane 428 where it is used. (4) Install the fans 28, 36 and 38 and the filter cartridge 32, and fit the I/O bay panel 76 with the ports 41 to 53 (Steps 5 to 7). (5) Install the cartridge bay 34, with its side walls 94, springs 96, locks 98 and shared back connector 99, or the drop-in pocket 400, and check the keying bulge 506 against the keying notch 508 of the side guide 504 (Step 8). (6) Fit the direct-current inlets 812 and 7600, each through its protection module 7604 to the inlet-sharing controller 7602, and fit each chosen actuator 7621 to 7630 with its driver 7631, position sensor 7632 and manual override 7633 (Steps F1 and F2). (7) Fit the HyperID bay 7705 with its bay connector 7706. (8) Test the bay with the cartridges 90 and 92 (Step 9), close the shell 10 with the ceiling 12, fit the top fan 14 and the louvers 16 (Step 10), and fit the tamper-evident seals 461 over the seams, lid screws and latches. (9) Run the pressure and purge checks (Step 11) and the inlet tests (Step F7).",
"[0416] Controller and holsters, detailed sequence. Controller (Steps 12 and 13): (1) form the two halves 100 with the grip 128, the finger pockets 122 and the palm flange 124; (2) press the pivot pin 142 through the first boss 144, the trigger hub 140 and the second boss 144, and fit the stop 148; (3) fit the thumbstick 110 on its gimbal 134 in the bore 132, then the skirt 126, the button ring 112, the bumpers 116 and 118 and the trigger 120 or 150; (4) fit the ports 152 and 154 and the wireless charging receiver 156; (5) fit the controller secure core 7682, prepared as in Step F6, inside each half; (6) snap the halves 100 to the bridge 104 along the seam 106. Holsters (Step 14): fit the cuff strap 212 and the brace 214, attach the swivel pivot 216 or the flip-back hinge 218, and mount the latch 220 with its rail 230, pawl 236, button 232 and tabs 234.",
"[0417] Dock case 80, detailed sequence (FIG. 2, FIG. F1). (1) Form the case with the screen pocket 82. (2) Fit the charging pad 84 and the tether 86. (3) Fit the direct-current inlets 7606A and 7606B on the two sides and wire each through its protection to the inlet-sharing controller 7602 (Step F1). (4) Fit the dock case secure core 7683, prepared as in Step F6. (5) Close the case and fit its tamper-evident seal.",
"[0418] All-in-one display unit 1300, detailed sequence (FIG. A3, FIG. A4, FIG. A7, FIG. A8). (1) Fit the panel 1301 to the back plate 1304 and mount the board with its spreader or vapor chamber 1363, or the stacked processor unit 1310 or the medium all-in-one 1370 in the later version (Step 15). (2) Bond the layered stack in the order of FIG. A7A inside the perimeter band 1552 (Steps 17 to 19). (3) Bond the finned zones 1360, fans 1361 and shroud 1362, and bond the perimeter heat-sink strip 7640 to each bezel edge (Steps 16 and 22). (4) Fit the swappable core 1350 on the guide rails 1353 and the back connector 1351, with the release latch 1352. (5) Fit the tamper protection of the core module 1400: the trace 1482, the secure element 1483 and the stored-energy source 1484, with the seal 461 on the core latch (FIG. A3B). (6) Assemble the stand of strips 4000 with its foot 4002, or the chosen stand, and seat the converter 4014, the thermal break 4015, the venting 4016 and the port block 1801; pot the stand controller with the compound 4027 and the detector 4028 (Steps 25 to 29). (7) Fit the direct-current inlets 1601A and 1601B of the two faces (FIG. A8D). (8) Run the thermal, tip and wobble checks (Steps 28 and 34).",
"[0419] Companion screen 200, handheld 202, controllers and dock case, secure-core preparation (Step F6). Before the core is placed in its unit, wind the tamper trace 7685 around the secure core 7680, 7681, 7682 or 7683, wire it with the seal-break sensor 7689 and the light sensor 7690 to the tamper detector 7686 and the stored-energy source 7688, place the core in its frame, pour the potting compound 7684 and cure it. Then fit the prepared core in the back cover as item (1) of paragraph [0413]. On the companion screen 200 and the handheld 202, bond the perimeter heat-sink strip 7640 around the bezel on the thermal interface pad 7641 and join it to the system-on-chip by the heat link 7643 (Step F3).",
"[0420] Final commissioning and owner service. After the tests of Steps 11, 12, 34 and F7 pass, load the stored key of each secure core, encrypt the data and firmware of the unit with it, arm each tamper detector, fit the tamper-evident seals and record the unit and its serial data. If a unit later erases its key after a tamper event, the owner replaces or re-seals the affected core and re-keys the unit only through its service port with the owner credentials, then repeats the drop test and the tamper test of Step F7 on a test unit of the same build.",
]
prev=anchor._p
for t in new:
    el=copy.deepcopy(model._p)
    prev.addnext(el); prev=el
    from docx.text.paragraph import Paragraph
    p=Paragraph(el,anchor._parent)
    p.runs[0].text=t
    for r in p.runs[1:]: r.text=''
d.save(P)
print('saved')
