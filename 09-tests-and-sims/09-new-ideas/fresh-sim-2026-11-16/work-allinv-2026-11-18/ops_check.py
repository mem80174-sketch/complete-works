#  (verbatim): ""
# Vendor op classes (math incl. divide, data move, compare, convert, overflow handling) run through the methods only: exact whole difference with the vendor's total (: "").
# Operands (A): best = values in [1,2); middle = exponents within +-20; worst = exponents within +-300 and many near-cancelling pairs. 20,000 operations per class per case.
import random, math, struct, json
from fractions import Fraction as Fr
random.seed(11); N=20000; CASES=("worst","mid","best"); out={}
def gen(c):
    if c=="best": return random.uniform(1,2)*random.choice((1,-1))
    if c=="mid": return random.uniform(1,2)*2.0**random.randint(-20,20)*random.choice((1,-1))
    return random.uniform(1,2)*2.0**random.randint(-300,300)*random.choice((1,-1))
def isdouble(fr):
    try: return Fr(float(fr))==fr
    except OverflowError: return False
def f32(x):
    try: return struct.unpack('f',struct.pack('f',x))[0]
    except OverflowError: return math.copysign(math.inf,x)
for c in CASES:
    r={}
    ops=[]
    for _ in range(N):
        a=gen(c); b=gen(c)
        if c=="worst" and random.random<0.3: b=-a*(1+random.choice((1,-1))*2.0**-random.randint(30,52))   # near-cancelling pair
        ops.append((a,b))
    # math: add, multiply, divide: vendor total q, the whole difference d, exact
    for name,fx,fv in (("add",lambda a,b:Fr(a)+Fr(b),lambda a,b:a+b),("multiply",lambda a,b:Fr(a)*Fr(b),lambda a,b:a*b),("divide",None,lambda a,b:a/b)):
        ok=0; ovf=0; n=0
        for a,b in ops:
            if name=="divide" and b==0: continue
            q=fv(a,b); n+=1
            if math.isinf(q) or q==0.0: ovf+=1; continue
            if name=="divide": d=Fr(a)-Fr(q)*Fr(b)     # the whole remainder: the dividend minus the vendor quotient times the divisor
            else: d=fx(a,b)-Fr(q)
            ok+= isdouble(d)
        r[name]=dict(his_whole_difference_fits_one_double_pct=100.0*ok/max(1,n-ovf),vendor_overflow_or_underflow_pct=100.0*ovf/n)
    # divide by zero and not-a-number inputs: the vendor answer is infinity or not-a-number; the method has no whole difference for them
    r["divide_by_zero"]=dict(covered_by_his_methods=False)
    # compare: a*b against c where c is the vendor product moved by k units in the last place (near ties)
    dis=0; n=0
    for a,b in ops:
        p=a*b
        if math.isinf(p) or p==0.0: continue
        k=random.choice((-1,0,1)); cc=p
        for _ in range(abs(k)): cc=math.nextafter(cc,math.inf if k>0 else -math.inf)
        vendor=(p>cc)-(p<cc); exact=(Fr(a)*Fr(b)>Fr(cc))-(Fr(a)*Fr(b)<Fr(cc)); n+=1; dis+= (vendor!=exact)
    r["compare"]=dict(vendor_rounded_answer_differs_from_his_exact_answer_pct=100.0*dis/n)
    # convert: double to single (vendor rounds), integer to double
    ok=0;ov=0;n=0
    for a,b in ops:
        s=f32(a); n+=1
        if math.isinf(s) or s==0.0: ov+=1; continue
        ok+=isdouble(Fr(a)-Fr(s))
    r["convert_double_to_single"]=dict(his_whole_difference_fits_one_double_pct=100.0*ok/max(1,n-ov),vendor_overflow_or_underflow_pct=100.0*ov/n)
    ok=0;n=0
    for _ in range(N):
        v=random.randint(-2**63,2**63-1) if c!="best" else random.randint(-2**53,2**53); n+=1; ok+= (Fr(v)-Fr(float(v))).denominator==1
    r["convert_integer_to_double"]=dict(his_whole_difference_is_whole_integer_pct=100.0*ok/n)
    out[c]=r
json.dump(out,open('ops_check.json','w'),indent=1)
for c in CASES: print(c,json.dumps(out[c]))
