""": item-specific models for the four rows the ledger marked ITEM-MODEL-NOT-BUILT, built only from the words (searched: , ,  for INV049;
 for INV058; - and  for INV036;  for INV329), with open properties WALKED (not invented, not asked).
not-a-device class kept ONLY for name / rule / record / statement rows; it is not used to drop option lines (every line is mapped to the item its words are about)."""
import json,collections
R='/workspace/legal/09-new-ideas/full-run-/'
IR=json.load(open(R+'IDEA-RANKS-.json'))
per=collections.defaultdict(list)
for h,v in IR['lines'].items: per[v['item (what the words are about)']].append(v)
def lines(k,model=None): return [{'n':v['n'],'model':v.get('model'),'class':v['class'],'rank_groups':v.get('rank_groups (tied options share a group)'),'walked_not_placed':v.get('walked_not_placed (reason)')} for v in per[k] if v['class'].startswith(('ranked','walked','ordered')) and (model is None or v.get('model')==model)]
B={
 'INV036':{'model':'convert036 (receive chain with / without the analog stage, energy per sample at matched SNR, Walden FOM walked) + fin_shape ( heatsink options)','his_words':', , ',
           'finding':'with the analog front end is lower energy in most walked cases; direct waves-to-bits wins only at low front-end gain and low FOM (counts in the line detail). New / improved / modified replacement: exact tie in this model (they differ only by FOM, which is walked); stated, not ordered.','lines':lines('INV036')},
 'INV049':{'model':'ba_seed (waste heat to power, Carnot-bounded; gas cycle and thermoelectric semi PUBLIC ranges; superconductor Seebeck 0 in the superconducting state; BA seed ZT walked 0..100)','his_words':', , ',
           'finding':'gas above thermoelectric semi on the PUBLIC ranges; super does not convert heat (its value is lossless carrying); the BA seed passes gas only above the crossover ZT reported per hot-side temperature; its own ZT is the (not in the words), walked, not assumed, not asked','lines':lines('INV049')},
 'INV058':{'model':'nozzle_paths (same total area and speed limit: single nozzle vs tons of pathways vs both; shapes by perimeter at equal area)','his_words':'',
           'finding':'pathways carry the most flow at the same speed limit; the nozzle gives the higher exit speed per path; circle least wall friction, triangle most wall surface (opposite metrics, both reported); no option adds energy','lines':lines('INV058')},
 'INV329':{'model':'creature (touchdown speed walked to the physical stop where crush armor is used up; rolling vs sliding reach; dig-in yes / no; every subset of armor, pill bug, mole)','his_words':'',
           'finding':'armor + pill bug and armor + pill bug + mole tie on survive speed and reach; the mole adds dig-in, so armor + pill bug + mole is the only combo not beaten on any of the three (Pareto); running speed and run time are the (open, reported, not ranked)','lines':lines('INV329')},
}
import sys; sys.path.insert(0,R+'step4/ideas-'); import models_t4454u as M
def _rank(model,opts):
    res,unit,better,key=M.MODELS[model](opts); vals={o:res[o]['metric'] for o in opts}; order=sorted(vals,key=lambda o:vals[o],reverse=(better=='higher')); return {'values':vals,'order (metric)':order,'metric':unit,'detail':res}
B['INV144']={'model':'deter (attacker acts only if (1-q)G > qC; G/C walked 0.01..100; hidden presence q PUBLIC 0.01..0.3; known presence q = the stack, walked 0.5..0.99)','his_words':' and the row words',
             'lines':[dict(_rank('deter',['known presence (everyone knows Syldrun is there)','hidden presence']),line='row #144 + : known presence vs not known')],'finding':'known presence deters a larger share of attackers at every walked catch chance in the model; the stack\'s own catch chance is walked, not invented'}
B['INV290']={'model':'mesh (reach of through-material waves / wireless / both to inside, touching and separate outside systems)','his_words':'row #290 relay of the compendium  (grounded in ); NOT the verbatim',
             'lines':[dict(_rank('mesh',['through-material waves','wireless','both']),line='row #290: through-waves / wireless')],'finding':'both reaches all three target kinds; wireless reaches outside systems; through-material alone does not reach a separate system without contact. Sealed lanes not opened.'}
for k in B: B[k]['lines_of_his_words_ranked']=len(B[k]['lines'])
NAD={'INV041':'a name (Syldrun)','INV045':'company / product names (the name line kept as an open NAME choice, not dropped)','INV089':'an inventorship hand-off rule','INV090':'a cards-and-solve working pattern',
     'INV109':'a purpose / correction record','INV357':'a backwards-compatibility rule for tiers','INV372':'a stated difference (statement)','INV373':'a stated difference (statement)'}
json.dump({'built':B,'not_a_device_row':NAD,'removed_from_not_a_device ()':{'INV144':'deterrence layer (device side): item model built instead','INV290':'mesh + opt-in help (device side; civilian lane only, sealed lanes not opened): item model built instead'}},open(R+'ITEM-MODELS-.json','w'),indent=1,default=str)
print({k:v['lines_of_his_words_ranked'] for k,v in B.items})
