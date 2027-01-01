""" item-specific models for rows that ran only on generic family kernels. A row gets 'item model built' only when its OWN words name a function the
idea models compute (listed per row, with the lines of the words that drive it); the models were executed in IDEA-RANKS- / IDEA-RANKS-EXTRA-.
Rows that are a name, a rule or a record carry no physical function: they are listed as such (fact), and nothing is modelled for them.
Rows whose function needs a number of the that the words do not give (the BA crystal, the nozzle / engine thrust, mass, Isp, the CPU / qubit device) stay needs_sim (not invented)."""
import sys,json,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u as G
R='/workspace/legal/09-new-ideas/full-run-/'
I=json.load(open(R+'IDEA-RANKS-.json'))['lines']
BUILT={'INV119':('recapture of unused returns (Carnot bound) + the path / optics / conversion pieces the cited words name',{'recapture','optics','throughput','ber','cooling','conduct','link','adc','orient','fin_shape','loop_shape','energy'}),
 'INV122':('the materials: conductivity / anti-conductivity, heat duty, cell layout, path',{'conduct','duty','cells','path','optics'}),
 'INV128':('marked list / partner code inside the sealed layers: layered escape, fast time-out, code entry',{'layers','timeout','code'}),
 'INV129':('decompose-to-smallest and rebuild: layered filtering',{'layers'}),
 'INV133':('dream-world replica / false placement: layered escape and time-out',{'layers','timeout'}),
 'INV134':('kill-switch stamp: layered stamping and code',{'layers','code'}),
 'INV141':('retrieval bubbles with spares: layers and code',{'layers','code'}),
 'INV142':('carried re-entry key: code entry',{'code'}),
 'INV143':('multi-copy clone bubbles both ways: layers',{'layers'}),
 'INV181':('electronics roads: lanes / buffers / paths / cooling',{'queue','buffer','path','cooling'}),
 'INV186':('serdes / DAC / ADC: throughput, bit errors, links, cooling, buffers, recapture',{'throughput','ber','link','cooling','buffer','path','recapture','optics'}),
 'INV193':('new fibre / cable: link loss, refocus elements, bit errors, buffers',{'link','optics','ber','buffer'}),
 'INV195':('ADC analog weak link: converter SNR, throughput, heat reuse',{'adc','throughput','recapture'}),
 'INV255':('owner-only stop: code entry and backup channels',{'code','channels'}),
 'INV328':('space-unit retrieve / reroute / toss: stacked handling layers',{'layers'}),
 'INV341':('trapped-ion first try with the Q answers: control placement path, optical media, lattice',{'path','media','lattice'}),
 'INV354':('factory unit hitches a ride / rents launch / returns: launch share and return mass',{'launch_share','return'}),
 'INV370':('ground site by spiders or crew, space parts connect / detach: modules',{'modules'}),
 'INV386':('lanes: layout (+, x, stars, zigzag) and beam optics / sensing / recapture',{'layout','optics','sense','recapture'})}
NOTDEV={'INV041':'a name (Syldrun)','INV045':'company / product names','INV089':'an inventorship hand-off rule','INV090':'a cards-and-solve working pattern','INV109':'a purpose / correction record','INV357':'a backwards-compatibility rule for tiers',
        'INV372':'a stated difference (a question about space energy)','INV373':'a stated difference (old + new combo)','INV290':'a mesh / opt-in help record whose cited lines are relay text','INV144':'a deterrence layer whose cited lines name no alternative'}
OPEN={'INV036':'the CPU / core / qubit device has no numbers in the words; only the heat-sink shape lines were ranked (fin model)','INV049':'the BA seed crystal has no numbers in the words (the-OPEN)','INV058':'the rocket-engine / nozzle concept: thrust / mass / Isp are the numbers (needs_sim, not invented)',
      'INV329':'creature-form combos: the cited lines name delivery only; the combo bodies have no model variable in the words'}
out={'built':{},'not_a_device_row':NOTDEV,'stays_needs_sim':OPEN}
for k,(fn,mods) in BUILT.items:
    rows=[(h,r) for h,r in I.items if k in r['items'] and r.get('model') in mods]
    out['built'][k]={'function':fn,'idea_models_executed':sorted(set(r['model'] for h,r in rows)),'lines_of_his_words_ranked':len(rows),
                     'ranks':[{'his_words':r['his_words'],'line':r['line'][:120],'model':r['model'],'rank':r.get('rank_groups (tied options share a group)')} for h,r in rows]}
    if not rows: out['built'][k]['status']='NO LINES - not built'
json.dump(out,open(R+'ITEM-MODELS-.json','w'),indent=1)
print({k:v['lines_of_his_words_ranked'] for k,v in out['built'].items},G.report)
