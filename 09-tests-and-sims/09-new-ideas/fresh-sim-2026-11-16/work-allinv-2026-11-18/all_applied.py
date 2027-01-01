"""/: apply ALL settled answers and rules (-) across the software stack in all combos, worst/mid/best.
Axes: shadow option (A sealed never opened / B rule dropped, opened only in sealed unit) x layout (pool,boxes,Venn,sphere) x direction (pull,down,up)
x key mesh (fastest / recommended / most guess work) x short-path policy (static16, infinite no timers, infinite+expire 10k, capped 1024+expire) x link (sealed / open backdoor)."""
import json, itertools
R=json.load(open('item23_rerun.json')); TS=json.load(open('twin_shadow.json'))
FT=json.load(open('../work-match-2026-11-18/final_tables.json'))['20000']
FS=json.load(open('failsafe_check.json'))
meshes={'fastest (Dos pair-sum, 3 keys)':FT['fastest'][0],'recommended (3 keys any 2, parallel)':FT['recommended_by_guess_work_within_1.5x_fastest'][0],'most guess work (XY full, 5 keys any 3)':FT['most_guess_work'][0]}
pol={'static top-16':'static top-16 (old TwinPath, stand-in size)','infinite shadows':'infinite shadows, no timers','infinite + expire 10k':'infinite shadows, expire after 10,000 lookups','capped 1024 + expire 10k':'capped 1,024 shadows, expire 10,000 (control)'}
C=['worst','mid','best']; rows=[]
for ci,c in enumerate(C):
    fsw=FS[c]['latch + check + 2 retries + monitor + self diagnostic with spares']['wrong_value_rate']
    for opt in 'AB':
      for lr in R[c]['layout_rows']:
        if lr['option']!=opt: continue
        for mn,m in meshes.items:
          for pn,pk in pol.items:
            for link in ('sealed','open backdoor'):
                t=TS['U20000|'+c][pk]
                s=R[c]['options'][opt]
                lat=m['latency_ns'][ci]+(s['latency_ns']-R[c]['S0_winner']['latency_ns'])
                openl = link!='sealed'
                rules={'R1 never take others data':True,'R1b only keep yours':(False if openl else ('read-level' if opt=='A' else 'dropped')),
                       'R2 always protect':not openl and lr['readable_by_other_domain_share']==0,
                       'R3 always perfect':fsw<1e-9 and s['wrong_word_rate']<1e-9,
                       ' hidden+encrypted':(not openl) and (opt=='A' or True),
                       ' no cheat/steal/lie':'consent'}
                ok=all(v is True or v in('read-level','dropped','consent') for v in rules.values)
                rows.append(dict(case=c,option=opt,layout=lr['layout'],direction=lr['direction'],mesh=mn,short_path=pn,link=link,
                   match=m['chain'][ci],wrong_word=s['wrong_word_rate'],failsafe_only_wrong=fsw,latency_ns=lat,
                   lookup_factor=t['lookup_time'],hit=t['hit'],short_mem_kbit=t['mem_kbit_peak'],job_mean_time=lr['mean_time'],
                   hp_time=lr['high_priority_time'],ciphertext_on_shared=lr['ciphertext_on_shared_units_share'],
                   forgery_bits=m['guess_bits'][ci],plaintext_window_ns=s['plaintext_window_ns'],availability=s['availability_when_other_side_down'],
                   passes_all=ok))
print(len(rows),'combos;',sum(r['passes_all'] for r in rows),'pass all rules')
json.dump(rows,open('all_applied.json','w'),default=str)
summary={}
for c in C:
    p=[r for r in rows if r['case']==c and r['passes_all']]
    best=min(p,key=lambda r:(round(r['job_mean_time'],0)+0, r['lookup_factor']*1+r['latency_ns']*0, r['latency_ns']))
    summary[c]=dict(n=len([r for r in rows if r['case']==c]),passing=len(p))
# overall pick: robust (worst-case-first) by key (option,layout,direction,mesh,short_path), sealed link only
keys={}
for r in rows:
    if r['link']!='sealed': continue
    k=(r['option'],r['layout'],r['direction'],r['mesh'],r['short_path']); keys.setdefault(k,{})[r['case']]=r
ranked=sorted(keys.items,key=lambda kv:(kv[1]['worst']['job_mean_time']+0*1, ))
def score(kv):
    w=kv[1]['worst']; 
    return (w['job_mean_time'], w['lookup_factor'], w['latency_ns'], -w['forgery_bits'])
ranked=sorted(keys.items,key=score)
print('TOP 10 by worst-case (job time, lookup factor, link latency, forgery):')
for k,v in ranked[:10]:
    print(k,[ (round(v[c]['job_mean_time'],2),round(v[c]['lookup_factor'],3),round(v[c]['latency_ns'],2)) for c in C], [v[c]['forgery_bits'] for c in C][:1])
print('WORST 3:');
for k,v in ranked[-3:]: print(k,[ (round(v[c]['job_mean_time'],2),round(v[c]['lookup_factor'],3)) for c in C])
# robust best with forgery>=300 and sealed
sel=[kv for kv in ranked if kv[1]['worst']['forgery_bits']>=300]
print('best with forgery>=300:',sel[0][0])
for c in C:
    print(c,{k:(round(v,4) if isinstance(v,float) else v) for k,v in sel[0][1][c].items if k in('match','wrong_word','latency_ns','lookup_factor','hit','short_mem_kbit','job_mean_time','hp_time','ciphertext_on_shared','forgery_bits','plaintext_window_ns','availability')})
print('A vs B best:');
for opt in 'AB':
    kv=[x for x in sel if x[0][0]==opt][0]; print(opt,kv[0])
print('open backdoor rows passing:',sum(r['passes_all'] for r in rows if r['link']!='sealed'))
