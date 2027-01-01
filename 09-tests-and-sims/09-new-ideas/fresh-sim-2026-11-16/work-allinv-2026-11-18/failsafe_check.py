#  (verbatim): ""
# Failsafe stack built only from the pieces: the latch (deskew,  family), the checks (domino chain), retries (the return fire), the interference monitor and cutoff (), self diagnostic with spares ().
# Wrong value = a wrong word delivered as if right. Cutoff = detected bad after the retries are used, the word is not delivered (capacity, not correctness). Every parameter marked (A) is mine.
import json
T=json.load(open('../work-match-2026-11-18/timing_check.json')); RT=json.load(open('runtime_check.json'))
CASES=("worst","mid","best"); COV=0.9999999877; SLOT=11*0.002   # domino chain: coverage from the saved checks, 11 slots (A) 0.002 ns each
BURST={"worst":1e-3,"mid":1e-5,"best":1e-7}; HIT={"worst":0.6,"mid":0.4,"best":0.2}; MON={"worst":0.90,"mid":0.99,"best":0.999}; DUTY={"worst":0.02,"mid":0.005,"best":0.001}
out={}
for c in CASES:
    wt=T[c]['cost']['word_time_ns']; latch_frac=T[c]['cost']['extra_glass_for_skew_budget_mm']*0.005/wt   # 5 ps per mm of glass
    rows={}
    def stack(name,latch,check,retries,monitor=False,diag=False):
        pw=(1-(T[c]['latch_deskew' if latch else 'no_latch']['p_word_exact']))
        lam=BURST[c]*HIT[c]*((1-MON[c]) if monitor else 1.0); p=pw+lam
        if not check:
            wrong=p; cut=0.0; resend=0.0
        else:
            q=p*COV; wrong=p*(1-COV)*sum(q**k for k in range(retries+1)); cut=q**(retries+1); resend=sum(q**k for k in range(1,retries+1))
        speed=(latch_frac if latch else 0.0)+((SLOT/wt) if check else 0.0)+resend+(DUTY[c] if diag else 0.0)
        # a cutoff word is lost capacity: count it in the speed cost as the share of words that must be redone by a slower route (A: costs one extra word time each)
        speed+=cut
        rows[name]=dict(wrong_value_rate=wrong,cut_off_rate=cut,speed_cost_pct=speed*100)
    stack("no failsafe (no latch, no check)",False,False,0)
    stack("latch only",True,False,0)
    stack("no latch + check + 2 retries",False,True,2)
    stack("latch + check, cut off on detection (0 retries)",True,True,0)
    for r in (1,2,3): stack(f"latch + check + {r} retries",True,True,r)
    stack("latch + check + 2 retries + monitor + self diagnostic with spares",True,True,2,True,True)
    out[c]=rows
json.dump(out,open('failsafe_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for k,v in out[c].items: print(f"  {k[:68]:68s} wrong {v['wrong_value_rate']:.2e} cut {v['cut_off_rate']:.2e} speed {v['speed_cost_pct']:.3f}%")
