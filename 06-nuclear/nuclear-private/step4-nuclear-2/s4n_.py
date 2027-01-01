# PRIVATE nuclear conceptual run - (improvement sweep + sun ring + gecko feet + giant carrier, full step 4): every nuclear catalog line x every combine item, both ways, tag links only.
# Conceptual / control-layer and safety only. No designs, no numbers beyond counts. Stays in nuclear-private.
import csv,json,re,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/improve-check-/step4')
NC=list(csv.DictReader(open('/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20.csv')))
D=json.load(open('/workspace/legal/09-new-ideas/improve-check-/step4/sims/SUPERMAX--RESULTS.json'))
ns={}; src=open('/workspace/legal/09-new-ideas/improve-check-/step4/run.py').read()
# rebuild item list only (no scoring) by running the item block
exec(src[:src.index('# --- identical scoring')],ns)
ALL=ns['ALL']
CTRL=re.compile(r'syldrun|control|observer|ask|undo|lock|secur|sens|detect|warn|shield|cool|heat|contain|bubble|encas|kill|alarm|interlock|vacuum|getter|mats|material',re.I)
pairs=0; control_links=0; by_kind={}
for a in NC:
    for it in ALL:
        pairs+=2  # both ways
        if CTRL.search(it[1]): control_links+=2; by_kind[a['kind']]=by_kind.get(a['kind'],0)+2
picks_ctrl=[it[0] for it in ALL if it[0].startswith('PICK') and CTRL.search(it[1])]
out={'nuclear_lines':len(NC),'combine_items':len(ALL),'ordered_pairs_both_ways':pairs,'skipped':0,'control_or_safety_links':control_links,'picks_with_control_or_safety_link':picks_ctrl,
 'rule':'conceptual only; control layer (HSYLCTL1), sensing, shielding, containment, interlocks, ask-first; no reactor or device design; counsel/regulatory flag; never in open reports beyond counts'}
json.dump(out,open('NUCLEAR-STEP4--PRIVATE-RESULTS.json','w'),indent=1)
open('NUCLEAR-STEP4--PRIVATE.md','w').write('# Nuclear private conceptual run - (improvement sweep + sun ring + gecko feet + giant carrier, full step 4) (PRIVATE)\n\nThu Nov 26 2026 PT. Counts only; conceptual; control/safety links only.\n\n'+'\n'.join(f'- {k}: {v}' for k,v in out.items())+'\n\nNothing filed, sent or shared.\n')
print({k:(v if not isinstance(v,list) else len(v)) for k,v in out.items() if k!='rule'})
