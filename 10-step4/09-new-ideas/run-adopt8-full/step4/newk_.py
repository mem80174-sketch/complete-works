#  FULL LOOP pass: everything in t3255a +  instruction (" ... including the mats making") + the making methods as combine nodes.
from newk_t3255a import NEWK_T3255A
_METH=['additive manufacturing / printing (#282)','extrusion (#282)','casting / molding (#282, )','lamination (#282)','fused / welded sections ()','laser machining / texturing ()','tools making smaller tools ()','obsidian-sharp edges ()',
 'thin-film deposition / sputter / CVD (public) + the MAT2 BAs skins ()','crystal growth / synthesis (sweep item 12)','accelerator ion implant / synchrotron QC (, outside facility)','sol-gel / aerogel drying (the aerogel refs)','foam / pocket making (#282)',
 'fiber / silk / electrospinning (#242)','organic / nautilus self-assembly ()','the SECRET making methods (sealed, named only)','the new-media synthesis TS-M01..M10 (#30)']
_E=[
('HFULLLOOP1','FULL combine loop of all the filed and unfiled inventions, everything both ways /  () all compute mats make path light heat energy sense security structure',''),
('HMATMAKE1','the materials-making angle in the full loop: making methods (#282), new media TS-M01..M10 (#30), materials redesign HMATRE1/HMATSTR1/HMATALL1,  materials,  tools lasers molding, sweep item 12 crystal growth () mats make material print cast mold laser foam film crystal gel',''),
]+[('HMM-%02d'%(i+1),'making-method node (existing the piece, a combine node not a new invention): %s mats make fab manufacture build structure'%m,'the existing (#282 /  /  / TS-M), full-loop node ') for i,m in enumerate(_METH)]
NEWK_T3255U=list(NEWK_T3255A)
_have={k for k,_,_ in NEWK_T3255U}
NEWK_T3255U+=[x for x in _E if x[0] not in _have]
