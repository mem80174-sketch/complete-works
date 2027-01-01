# : re-test every idea of the against the 19 open items in /workspace/legal/10-software-code/STUBS-AWAITING-project.md. No design is filled in; this only runs the ideas and reports.
# Every parameter marked (A) is my assumption.
import json, math, random
random.seed(7)
CASES=("worst","mid","best"); out={}
M='../work-match-2026-11-18/'
TOT=json.load(open(M+'totaled_check.json')); RS=json.load(open(M+'restamp_check.json')); RL=json.load(open(M+'relay_check.json')); FS=json.load(open(M+'full_space.json')); FT=json.load(open(M+'final_tables.json'))
# T3/T4: the rounding and arithmetic ideas (, , ): exactness and word sizes, from the saved tests
out['T34']={c:dict(vendor_total_plus_whole_difference_matches_vendor=TOT[c]['B_vendor_side_matches_vendor_pct'],sum_exact=TOT[c]['sum_exact_reconstructs_pct'],difference_bits_max=TOT[c]['B_difference_bits']['max_bits'],overflow32_pct=TOT[c]['B_overflow32_pct'],overflow64_pct=TOT[c]['B_overflow64_pct'],rounding_on_their_side_only_matches_pct=TOT[c]['A_vendor_side_matches_vendor_sequential_pct'],muladd_diff_bits=TOT[c]['muladd_unfused_difference_bits']['max_bits'],muladd_overflow32=TOT[c]['muladd_diff_overflow32_pct'],restamp_round_once_matches_pct=RS[c]['his_side_whole_round_once_at_boundary_vs_vendor_sequential']['match_pct']) for c in CASES}
# T7: strength plus or times duration (the words: "strength of task plus or times duration") on random jobs, 1..10 each (A); top share sent to the brain 40 / 20 / 5 percent (A)
N=20000; jobs=[(random.randint(1,10),random.randint(1,10)) for _ in range(N)]
out['T7']={}
for c,share in zip(CASES,(0.40,0.20,0.05)):
    k=int(N*share); a=sorted(range(N),key=lambda i:(-(jobs[i][0]+jobs[i][1]),i))[:k]; b=sorted(range(N),key=lambda i:(-(jobs[i][0]*jobs[i][1]),i))[:k]
    inter=len(set(a)&set(b))/k
    # jobs both would never send but a mismatch: short-but-intense vs long-but-light
    out['T7'][c]=dict(share_sent=share,jobs_sent_by_both=inter,sum_only=1-inter,times_only=1-inter)
# T8: unlock availability with the ideas: HoldGate (a grant is held until changed), spare server with reroute, lowest hybrid as fallback. Server uptime 99 / 99.9 / 99.99 percent, servers independent (A)
out['T8']={}
for c,u in zip(CASES,(0.99,0.999,0.9999)):
    out['T8'][c]=dict(uptime=u,new_unlock_one_server=u,new_unlock_two_servers=1-(1-u)**2,new_unlock_three_servers=1-(1-u)**3,already_unlocked_with_held_grant=1.0,downtime_min_per_year_one=(1-u)*525960,downtime_min_per_year_two=(1-u)**2*525960)
# T12: size of TwinPath short path n: instruction frequency Zipf over 1,000 instructions with exponent 1.3 / 1.0 / 0.8 (A); coverage of lookups by the n commonest, lookup time factor = cov*0.3 + (1-cov) (the TwinPath as in engine.py)
out['T12']={}
for c,s in zip(("best","mid","worst"),(1.3,1.0,0.8)):
    w=[1.0/(i**s) for i in range(1,1001)]; tot=sum(w); rows=[]
    for n in (4,8,16,32,64,128,256):
        cov=sum(w[:n])/tot; rows.append(dict(n=n,coverage=cov,lookup_time_factor=cov*0.3+(1-cov)))
    out['T12'][c]=rows
# pulled from the saved tests
out['T11']={k:dict(guess_bits=v['guess_bits'][0],match=v['chain'][0],latency_ns=v['latency_ns']) for k,v in FT['20000']['by_family'].items if not k.endswith('+ ink')}
out['T14']=FS['20000']['check_params']
out['T15']={n:{c:RL[c][n] for c in CASES} for n in RL['names']}
json.dump(out,open('stubs_test.json','w'),indent=1)
for k in ('T7','T8'): print(k,json.dumps(out[k])[:500])
print(json.dumps(out['T12']['mid']))
print(json.dumps(out['T34']['worst']))
