import json
G='/workspace/legal/11-go-to-market'
rows=json.load(open(G+'/tiers-/TIERS--ROWS.json'))
LV={'system':3,'subsystem':2,'component':1,'know-how':0,'—':-1}
def fs(r):
    f=r['filed']
    if f.startswith('FILED') or 'filed Nov 24' in f: return 2
    if 'likely' in f or 'referenced' in f or 'trade secret' in f: return 1
    return 0
def key(r):
    t=set(r['tiers'].split)
    return (('MAX' in t and 'MAXPROFIT' in t), r['lp']=='PARTNER-ABLE', len(t&{'UPPER','MAX','MAXPROFIT'}), fs(r), LV.get(r['level'],0), -r['n'])
order=sorted(rows,key=key,reverse=True)
pos={r['n']:i+1 for i,r in enumerate(order)}
json.dump({'order':[r['n'] for r in order]},open('RANK-ORDER.json','w'))
NOV20={7:'1 (prism optical memory)',8:'1 (prism optical memory)',9:'1 (prism optical memory)',10:'1 (prism optical memory)',11:'3 (CPU/GPU, package board, racks)',3:'8 (power and compute campus)',1:'7 (service vehicle)',5:'9 (fab park)',2:'10 (cold module and hull)',4:'11 (orbital compute)',40:'2 (control software)',107:'2 (control software)'}
def tag(r): return r['tiers']+(' · '+r['lp'] if r['lp']!='—' else '')
out=[]
out.append('''# Ranking — Nov 23–24 work vs all prior inventions ()

PRIVATE.  (America/Los_Angeles). Nothing filed, sent, posted or paid by me. No new scores were invented. Every label below is cited from an existing file.

## How this ranking works (cited labels only)

- **Tier labels** for all 266 rows come from `TIERS--ROWS.json`, built by `tiers-/build_tiers_.py` (tags MAX, MAXPROFIT, UPPER, MID, FAST, CHEAP, SUPPLY, OPTIONS, M-GATED; and PARTNER-ABLE vs LICENSE-ONLY).
- **Sort rule, applied mechanically to every row** (the rule makes no value judgment of its own):
  1. MAX and MAXPROFIT both present (the TIERS "max" and "max profit" headline tiers);
  2. then PARTNER-ABLE ahead of LICENSE-ONLY;
  3. then the number of ceiling tags present among UPPER, MAX and MAXPROFIT;
  4. then filing status (filed, then likely or referenced, then OPEN);
  5. then level (system, subsystem, component);
  6. then row number.
- **Cross-checks:**
  - the Nov 20 overall strength ranking (`work-step4b-2026-11-20/THINGS-RANKING-2026-11-20.md`), which uses words, not scores;
  - the step-4 combine scores for cores and converters (`09-new-ideas/coreconv-step4-/RESULTS-CORECONV-.md`; formula stated there);
  - the energy-combo reach counts and physics bounds (`09-new-ideas/energyconv-step4-/RESULTS-ENERGYCONV-.md`);
  - prior-art overlap (`ppa-17-packet-2026-11-24/private-notes/PRIOR-ART-PPA17.md`).
- **Core A, converter Z and the energy combos have no tier row yet.** Where they land is shown by their parent rows' tags plus their own cited scores. Formal tags are **OPEN** until PPA-17's receipt and the or counsel's confirmation.
- These are rankings of how far each item reaches as a deal. They are not valuations. Paper and sims are not lab proof (lab-gated).

## Top 15 of all 266 rows

| Pos | Row | Item | Filed | Tags (cited) | Nov 20 rank (cited) | Nov 23–24 work? |
|---|---|---|---|---|---|---|
''')
for r in order[:15]:
    new='**YES (PPA-16)**' if r['n']>=258 else 'no'
    out.append(f"| {pos[r['n']]} | #{r['n']} | {r['title']} | {r['filed']} | {tag(r)} | {NOV20.get(r['n'],'—')} | {new} |\n")
out.append('\n## Where the Nov 23–24 work lands\n\n| Item | Lands at | Basis (cited) |\n|---|---|---|\n')
for n in range(258,267):
    r=next(x for x in rows if x['n']==n)
    out.append(f"| PPA-16 #{n} {r['title']} | position {pos[n]} of 266 | {tag(r)}; {r['filed']} |\n")
out.append('''| **Core A** colour-decode hybrid core (the PICK ; PPA-17 claims 1–20) | **No tier row yet.** By its parent rows #7–#11 (FS-A optical memory, path and package, positions 1–6 here), it sits with the top group. Formal tag OPEN. | Step-4 core score **40.8, rank 1 of 5 cores** (next best 19.3); 40 of the knobs, 18 not yet filed, no physics flags. Prior art: the colour code, k-of-M codes and equal-path clocks are HIGH alone; the combination is drafted narrow. |
| **Converter Z** three-way honeycomb converter (the PICK ; PPA-17 claims 21–35) | **No tier row yet.** By its parent rows #250/#252/#253 (converter and semi-core stack; #252 is UPPER · PARTNER-ABLE), it sits in the UPPER partner-able group, positions 16–28 here (#252 is at 28). Formal tag OPEN. | Step-4 converter score **39.7, rank 1 of 6 converters** (next best 17.2); 46 of the knobs, 16 not yet filed. Prior art: the converter-body arrangement was not found (MEDIUM); EO ADC, photonic sampling and optical DAC are each HIGH alone. |
| Energy combo 1: waste-heat cascade (PPA-17 claim 36) | Add-on option that rides on #265/#266 (positions above) | Reaches 110 inventions; Carnot 6.3 / 10.5 / 16.8% and thermoelectric 1.1 / 1.9 / 2.9% of waste heat (worst / mid / best); prior art HIGH alone, narrowed by the store-timed harvest and the ledger cap. |
| Energy combo 3: laser power over the cable (claim 39) | Add-on to #261/#264 | Reaches 120 inventions; photon ceiling 92.8–96.1%, real laser efficiency OPEN; prior art HIGH. |
| Energy combo 4: boil-condense / immersion with the gels (claim 38) | Add-on to cooling rows | Reaches 110; 0.1 / 4 / 400 W/cm² at ΔT 40 K; prior art HIGH. |
| Energy combo 5: night radiative skin + refreeze (claim 37) | Add-on to cooling and campus rows | Reaches 110; 99.7 / 190 / 263 W/m²; prior art HIGH. |
| Energy combo 6: superconductors only where they pay (claim 43) | Add-on to #264/#265 | Reaches 60; cooling cost 70.4 / 14 / 2.9 W per W removed. |
| Energy combo 8: fuel cell / electrolysis / catalytic body (claim 42) | Low as a standalone | Reaches 107; prior art VERY HIGH. |
| Energy combo 7: regen braking (claim 41) | Low as a standalone | Reaches 60; 12.5 / 112 / 450 kJ per tonne per stop; prior art VERY HIGH. |
| Energy combo 2: prism-split solar (claim 40) | Lowest licensing value of the new items | Reaches 83; 30.5% → 42.2% ideal; prior art VERY HIGH (counsel may drop it). |
| Control-layer energy loops (claim 45) | Rides on control rows #40/#107 (CHEAP FAST UPPER MAXPROFIT) | Nov 20 rank 2 (control software); 20 loops; Lean ledger proofs. |
| **PPA-17 as a family** | Joins the core suite as a 17th family once filed; proposed B10 pack | Every element is public alone; strength is in the combinations (independents 1, 14, 21, 30, 36, 45, 51; own power unit merged ). |

## Plain reading

- **The top of the portfolio is still the filed optical memory / path / package family (FS-A, rows #7–#11) and the campus (#3).** These are the rows carrying every ceiling tag and partner-able.
- **Yesterday's and today's work reaches the top tier:** PPA-16's superunit (#265) and super cable (#264) are in the top 15 (positions shown above). Its stripped thick path (#261) and rack link (#266) are next, in the UPPER group.
- **Core A and converter Z** are the strongest core and converter by a wide margin in their own step-4 runs (40.8 vs 19.3; 39.7 vs 17.2). By their parent rows, core A sits with the top group (positions 1–6) and converter Z in the UPPER group (positions 16–28). Both stay OPEN until PPA-17 is filed and tagged.
- **The energy combos are add-ons, not flagships.** They make the superunit, campus and cooling rows stronger. On their own, prior art is HIGH to VERY HIGH. The waste-heat cascade with its ledger cap (claim 36) is the strongest of them as a claim.
- Lab-gated: nothing here is measured yet.
''')
open('RANKING-NOV23-24-VS-ALL-.md','w').write(''.join(out))
print([ (r['n'],pos[r['n']]) for r in order[:15]]); print({n:pos[n] for n in list(range(258,267))+[12,152,153,154,250,252,253,40,107]})
