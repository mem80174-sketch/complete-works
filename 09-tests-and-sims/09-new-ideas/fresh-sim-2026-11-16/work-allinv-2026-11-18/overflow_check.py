#  (verbatim): ""
# The four statements run exactly as written, on the method (: vendor total, the whole difference): (1) too big: split into equal parts; (2) ops by 0 or 1 or the correct number; (3) not a number: one of the ideas (all codes and carriers checked); (4) too small: increase to optimal size.
# Operands (A): see CASE_* below. 20,000 operations per case. Every parameter marked (A) is mine.
import random, math, struct, json, sys
from fractions import Fraction as Fr
sys.path.insert(0,'../work-match-2026-11-18')
import engine as E
random.seed(1050); N=20000; CASES=("worst","mid","best"); out={}
MAXD=Fr(2)**1024-Fr(2)**971          # largest finite double
MIN_NORMAL=Fr(2)**-1022
def isdouble(fr):
    try: return Fr(float(fr))==fr
    except OverflowError: return False
def rnd53(fr):       # round a positive-or-negative exact value to 53 significant bits (the stored size), exactly
    if fr==0: return fr
    s=-1 if fr<0 else 1; a=abs(fr); e=a.numerator.bit_length-a.denominator.bit_length
    if Fr(2)**e>a: e-=1
    q=a/Fr(2)**(e-52); n=int(q); r=q-n
    if r>Fr(1,2) or (r==Fr(1,2) and n%2): n+=1
    return s*Fr(n)*Fr(2)**(e-52)
# ---------- (1) too big: split into k equal parts so each fits
FACT={"best":2.0,"mid":8.0,"worst":2.0**20}      # (A) how far beyond the largest number the result goes
out['big']={}
for c in CASES:
    kk=[];fit=0;exact=0;dfit=0;eq_int=0;n_int=0;int_diff_fit=0
    for _ in range(N):
        f=random.uniform(1.0001,float(FACT[c])) if FACT[c]<1e300 else 2.0**random.uniform(1,20)
        e1=random.randint(500,1000); a=random.uniform(1,2)*2.0**e1; b=float(Fr(f)*MAXD/Fr(a)) if Fr(f)*MAXD/Fr(a)<MAXD else 1e300
        v=Fr(a)*Fr(b)*random.choice((1,-1))
        k=-(-abs(v)//MAXD) if abs(v)>MAXD else 1     # smallest whole number of equal parts that fits
        k=int(k); p=Fr(float(v/k))                    # each part is the nearest double to v/k
        kk.append(k); fit+= (abs(p)<=MAXD); d=v-k*p; exact+=(d==0); dfit+=isdouble(d)
    # integers: a 64-bit sum that overflows, split into k equal parts; what does not divide is the whole difference
    for _ in range(N):
        s=random.randint(2**63, int(2**63*FACT[c]) if FACT[c]<1e3 else 2**63*FACT[c].__int__//1)
        k=-(-s//(2**63-1)); part=s//k; rem=s-part*k; n_int+=1; eq_int+=(rem==0); int_diff_fit+=(abs(rem)<2**63)
    kk.sort
    out['big'][c]=dict(parts_median_log2=math.log2(kk[len(kk)//2]),parts_median=(kk[len(kk)//2] if kk[len(kk)//2]<10**12 else None),parts_max_log2=max(kk).bit_length-1,parts_mean_log2=sum(math.log2(x) for x in kk)/len(kk),each_part_fits_pct=100.0*fit/N,float_parts_rebuild_exactly_pct=100.0*exact/N,float_difference_fits_one_double_pct=100.0*dfit/N,integer_split_exactly_equal_pct=100.0*eq_int/n_int,integer_remainder_fits_pct=100.0*int_diff_fit/n_int)
# ---------- (2) ops by 0, by 1 or the correct number
out['zero_one']={}
for c in CASES:
    cnt={k:[0,0] for k in ("x+0","x-0","x*1","x/1","x*0","0/x","x-x","x/0","0/0","inf*0")}
    for _ in range(N):
        x=random.uniform(1,2)*2.0**random.randint(-300 if c=="worst" else -20,300 if c=="worst" else 20)*random.choice((1,-1))
        cases={"x+0":(x+0.0,Fr(x)),"x-0":(x-0.0,Fr(x)),"x*1":(x*1.0,Fr(x)),"x/1":(x/1.0,Fr(x)),"x*0":(x*0.0,Fr(0)),"0/x":(0.0/x,Fr(0)),"x-x":(x-x,Fr(0))}
        for k,(v,ex) in cases.items:
            cnt[k][1]+=1; cnt[k][0]+= (Fr(v)==ex)
    out['zero_one'][c]={k:100.0*a/b for k,(a,b) in cnt.items if b}
    out['zero_one'][c].update({'x/0':None,'0/0':None,'inf*0':None})   # the vendor answer is infinity or not-a-number: no number to compare
# ---------- (3) not a number: the codes and carriers
MARK=["NaN (quiet)","NaN (signalling)","+infinity","-infinity","divide by zero","too big","too small","invalid"]
CS=json.load(open('../work-match-2026-11-18/code_single.json'))
sys.path.insert(0,'../work-match-2026-11-18'); import codes
out['codes']={}
for key,nm in codes.NAMES.items:
    if key not in CS['codes']: continue
    r=CS['codes'][key]['20000'] if '20000' in CS['codes'][key] else None
    if r is None: continue
    out['codes'][nm]={c:dict(covers=r[c]['covers'],slots_max=r[c]['slots_max'],latency_ns_max=r[c]['latency_ns_max'],err=r[c]['err']) for c in CASES}
out['carriers']={}
CARN={"C":"colour / frequency (colours)","S":"sound / vibration","F":"flashes (time slots)","B":"bounce / echo bins","D":"1s and 0s code","M":"magnetic tag","H":"helix turns"}
for k,nm in CARN.items:
    row={}
    for c in CASES:
        r=E.evaluate(((k,'f'),),("none",1,"-"),(0,0,0),8,c); row[c]=dict(covers=bool(r['covers']),success=r['success'],latency_ns=r['latency_ns'])
    out['carriers'][nm]=row
# ---------- (4) too small: increase to optimal size (scale up by a power of two, keep the scale)
LOW={"best":(-1074,-1023),"mid":(-1100,-1023),"worst":(-1500,-1023)}   # (A) exponent range of the exact product
out['small']={}
for c in CASES:
    lost=0;ve=[];he=[];re_match=0;n=0;sub=0;scales=[]
    for _ in range(N):
        e=random.randint(*LOW[c]); ea=random.randint(e//2-200,e//2+200) if False else random.randint(-600,600); a=random.uniform(1,2)*2.0**ea if abs(ea)<1000 else 1.0; b=random.uniform(1,2)*2.0**(e-ea) if -1022<=e-ea<=1023 else random.uniform(1,2); v=Fr(a)*Fr(b)*random.choice((1,-1)); e=v.numerator.bit_length-v.denominator.bit_length; n+=1
        vend=Fr(float(v))                             # what the vendor format gives (subnormal or zero)
        s=-(e)+0; scales.append(s)
        the=rnd53(v)                                  # the size: full 53 bits kept, the scale is stored
        ve.append(abs(vend-v)/abs(v)); he.append(abs(the-v)/abs(v)); lost+= (vend==0); sub+=(vend!=0)
        re_match+= (Fr(float)==vend)             # re-round the value to the vendor format: does it equal the vendor's own answer
    out['small'][c]=dict(vendor_lost_to_zero_pct=100.0*lost/n,vendor_mean_rel_error=float(sum(ve)/n),vendor_max_rel_error=float(max(ve)),his_max_rel_error=float(max(he)),his_rebuilt_in_vendor_format_equals_vendor_pct=100.0*re_match/n,scale_bits_max=max(scales))
json.dump(out,open('overflow_check.json','w'),indent=1,default=str)
print(json.dumps(out['big'],indent=0)[:1500]); print(json.dumps(out['zero_one'])[:900]); print(json.dumps(out['small'])[:1200]); print(json.dumps(out['carriers'])[:1500])
print({k:v['worst'] for k,v in list(out['codes'].items)[:25]})
