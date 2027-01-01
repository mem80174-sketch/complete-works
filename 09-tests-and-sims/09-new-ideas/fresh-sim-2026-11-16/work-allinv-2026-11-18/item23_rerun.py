"""Item 23 rerun under : shadows and layouts encrypted on entry.
Option A:  kept, shadows sealed and never opened.  Option B: 'only keep yours' dropped, everything hidden and encrypted.
Reads item23_check.json (earlier runs) and final_tables.json; adds encryption-on-entry cost. (A)= assumption."""
import json
o=json.load(open('item23_check.json'))
FT=json.load(open('../work-match-2026-11-18/final_tables.json'))['20000']
mesh=FT['recommended_by_guess_work_within_1.5x_fastest'][0]
fast=FT['fastest'][0]
CASES=['worst','mid','best']
ENC_JOB={'worst':0.04,'mid':0.02,'best':0.01}   # (A) extra job time per encrypt-on-entry hop, same units as mean_time
OPEN_JOB={'worst':0.04,'mid':0.02,'best':0.01}  # (A) extra when a shadow is opened inside the sealed unit
OUT_WINDOW_NS={'worst':5.0,'mid':1.0,'best':0.1}# plaintext window inside the sealed zone ( relay window numbers)
UPTIME={'worst':0.99,'mid':0.999,'best':0.9999}  # (A) link/server uptime
res={}
layouts=['pool','boxes','Venn','sphere']
for ci,c in enumerate(CASES):
    rows=[]
    for k,v in o['b'][c].items:
        lay,direc=k.split(' | ');name=lay.split(' ')[0]
        if not direc.startswith('pull') and not direc.startswith('down'): continue
        for opt in ('A','B'):
            ex=ENC_JOB[c]+(OPEN_JOB[c] if opt=='B' else 0)
            plain_other=0.0       # readable by other domain: encrypted on entry, units open only their own job
            rows.append(dict(layout=name,direction=direc.split(':')[0],option=opt,
                mean_time=v['mean_time']+ex,high_priority_time=v['high_priority_time']+ex,
                utilization=v['utilization'],ciphertext_on_shared_units_share=v['exposure_shared_share'],
                readable_by_other_domain_share=plain_other,energy_per_job=v.get('energy_per_job',None)))
    # best layout per option by mean time (pull), tie-break by ciphertext-on-shared share
    best={}
    for opt in ('A','B'):
        cand=[r for r in rows if r['option']==opt and r['direction']=='pull']
        cand.sort(key=lambda r:(round(r["mean_time"],0),r['ciphertext_on_shared_units_share']))
        best[opt]=cand[0]
    # shadow link numbers: S1 = A (never opened), S2 = B (opened only inside sealed unit; kept encrypted at rest instead of wiped)
    s1=o['a'][c]['S1: each side holds the other\'s instructions only as ciphertext it cannot open; used inside the sealed zone']
    s2=o['a'][c]['S2: copies opened only inside the sealed zone to run, then wiped ( wipe)']
    s0=o['a'][c]['S0: no copies, sealed matching only (the current winner)']
    idx=ci
    forge=mesh['guess_bits'][idx]; forge_fast=fast['guess_bits'][idx]
    opts={}
    for opt,s in (('A',s1),('B',s2)):
        opts[opt]=dict(match=s['match'],latency_ns=s['latency_ns'],wrong_word_rate=s['wrong_value_rate'],energy_pJ=s['energy_pJ'],
          link_load=s['link_load'],plaintext_window_ns=0.0 if opt=='A' else OUT_WINDOW_NS[c],
          plaintext_seen_by_other_side=0.0,
          holds_other_side_ciphertext=True,
          forgery_work_bits_mesh=forge, forgery_work_bits_fast_mesh=forge_fast,
          availability_when_other_side_down=UPTIME[c] if opt=='A' else 1.0,
          rules={'_never_take_others_data':True,
                 '_only_keep_yours':'READ-LEVEL PASS / LITERAL FAIL (ciphertext of the other side is held at rest)' if opt=='A' else 'DROPPED by  option B',
                 '_always_protect':True,'_always_perfect': s['wrong_value_rate']<1e-9,
                 '_hidden_and_encrypted_always':True if opt=='A' else 'YES except inside the sealed unit while it runs (window above)',
                 '_never_cheat_steal_lie':'depends on consent for holding the copies (the to confirm)'})
    res[c]=dict(S0_winner=dict(match=s0['match'],latency_ns=s0['latency_ns'],wrong_word_rate=s0['wrong_value_rate'],energy_pJ=s0['energy_pJ']),
                options=opts,layout_rows=rows,best_layout=best)
json.dump(res,open('item23_rerun.json','w'),indent=1,default=str)
for c in CASES:
    r=res[c]
    print(c,'winner S0',r['S0_winner']['latency_ns'])
    for opt in 'AB':
        b=r['best_layout'][opt];p=r['options'][opt]
        print(' ',opt,'best layout',b['layout'],b['direction'],round(b['mean_time'],3),'hp',round(b['high_priority_time'],3),'cipher-on-shared',round(b['ciphertext_on_shared_units_share'],3),'| link',round(p['latency_ns'],2),'ns wrong',p['wrong_word_rate'],'win',p['plaintext_window_ns'],'avail',p['availability_when_other_side_down'],'forge',p['forgery_work_bits_mesh'],p['forgery_work_bits_fast_mesh'])
    # boxes no-encryption comparison
    print('   boxes pull plain',round(o['b'][c]['boxes (3 disjoint, one brain each) | pull: idle units take from the brains']['mean_time'],3))
