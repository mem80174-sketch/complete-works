import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
items=[
('DI-N1','48','Tray processor (FS-A, tray 18); mechanical load-retention device (PPA-1, on lift 28); distribution piping (PPA-6, from island 40 to each building)','Three parts share numeral 48 in PPA-20A','Three part views, one per application, each a callout on a view of the parent assembly','Numeral collision: renumber two of the three in the combined set (e.g. 48a, 48b, 48c) — flagged for the OK'),
('DI-N2','55','Rail (PPA-1, along bay 20, guides robot arm 54)','PPA-1 bay section','Bay plan view showing rail 55 and arms 54','New drawing item'),
('DI-N3','58','Bay and lift actuators (PPA-1, at bins 22, ramp 24, wall 26, lift 28)','PPA-1 bay section','Bay actuator layout view with bins, ramp, wall, lift','New drawing item'),
('DI-N4','60','Care space (PPA-1); closed cooling loop (PPA-4); tool-staging hall (PPA-6)','Three parts share numeral 60 in PPA-20A','Three part views: care space in the bay, closed loop in the campus, tool hall on the park site','Numeral collision: renumber two of the three (e.g. 60a, 60b, 60c) — flagged for the OK'),
('DI-N5','150','Satellite-internet links (PPA-5, on block 100, backup data path)','PPA-5 orbital block','Block view with the link terminals and the backup path','New drawing item'),
('DI-N6','180','Ground computing facility (PPA-5, on the ground; draws less power as jobs move to orbit)','PPA-5 orbital block','Ground-to-orbit system view with facility 180 and block 100','New drawing item'),
('DI-N7','702','Best-in-slot tier row (FS-A FIG. 49; PPA-20A text lists it as "tiers")','FS-A tier/line grid','NONE NEEDED: numeral 702 IS on FS-A FIG. 49 (found by eye; OCR had missed it). Optional: a stand-alone tier-ladder view','Already drawn; counted in the 8 so the count stays 8'),
('DI-N8','956','Wall rack (FS-F/FS-G: walls of a room, warehouse, factory or data-centre area; the wall is the rack structure)','FS-G container and wall racks (954, 956)','Room view showing walls 956 as racks 954 and floor 958','New drawing item'),
]
md=['# The 8 numerals not on any drawing sheet: new drawing items for the new filings ()\n',
'**PRIVATE. Drawing LIST only. Production of every drawing is HELD with assembly drawings A-1 to A-4 until "get all ready to file".** Prepared Sat Nov 28, 2026 (Pacific time).\n',
'These 8 numerals appear in the PPA-20A or PPA-20B part tables but were not found on any drawing sheet of the filed set (, FS-A: 48, 55, 58, 60, 150, 180, 702; FS-F: 956). Result of the re-check this turn: **7 need a new drawing item (DI-N1 to N6 and N8); 1 (702) is already drawn on FIG. 49** (found by eye). Two numerals (48 and 60) are each used for three different parts in PPA-20A, found by this check.\n',
'The drawing items go into the new filing PN-2 (PPA-20 combined) as new figures; where a part also belongs to a standalone draft (PN-3, PN-4, PN-5) it is already covered there.\n',
'| Item | Numeral | Part(s) named in PPA-20 | Source | Proposed drawing | Status / flag |','|---|---|---|---|---|---|']
for r in items: md.append('| %s | %s | %s | %s | %s | %s |'%r)
md.append('\n**New figure numbers (proposed):** N1 to N6 and N8 become FIG. 90 to FIG. 96 of the combined PPA-20 set (7 figures). Assembly drawings A-1 to A-4 stay HELD.\n')
md.append('**Numeral-collision rule (strength item):** one numeral should name one part within a drawing set. 48 and 60 break that rule in the PPA-20 combined text. Option: suffix letters (48a/48b/48c, 60a/60b/60c) in the new figures and in the addendum text. Needs the OK; the filed provisionals are not edited.\n')
open(R+'drawings/EIGHT-MISSING-DRAWING-ITEMS-.md','w').write('\n'.join(md))
json.dump({'items':len(items),'new_needed':7,'already_drawn':1,'collisions':['48','60']},open(R+'drawings/drawing-items-stats.json','w'))
topdf(R+'drawings/EIGHT-MISSING-DRAWING-ITEMS-.md')
