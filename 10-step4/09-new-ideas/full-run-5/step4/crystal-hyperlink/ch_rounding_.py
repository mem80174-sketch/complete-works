""" ROUNDING TRICK,  () and  (, 'It could also be used for negatives').
Wording from Nov 18 2026 (file lines 3007, 3010, 3013, 3016, 3025, 3028, 3046; the #0983-#0996 cites are the log's message labels of the same words):
rounding goes to their side, totaled; the side takes the difference back in whole; primes / odds / evens / 1s 0s; Roman, dots, Braille
map to the same integers (not double-counted); recombine and try all again; set all values to 0 and restamp; and use it for negatives.
Applied to shadow-map leftovers and the 3/7/9 ratio module, with exact rationals. Writes ROUNDING-TRICK-.json."""
import json,math,os,sys,itertools,collections
from fractions import Fraction
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_noise_t4460u as N, ch_dent_t4460u as D
g=S.g
# PUBLIC / the frequencies as exact rationals at the STATED precision (terminating decimals -> exact tenths, hundredths, ...)
EXACT={
    '5.82 Hz': Fraction(582,100), '7.83 Hz': Fraction(783,100), '5.82 MHz': Fraction(582,100)*Fraction(1000000,1),
    '528 Hz': Fraction(528,1),
    'Schumann F1': Fraction(783,100), 'Schumann F2': Fraction(143,10), 'Schumann F3': Fraction(208,10),
    'Schumann F4': Fraction(273,10), 'Schumann F5': Fraction(338,10),
    'solar p-mode 3.10 mHz': Fraction(31,10000),
    'sidereal day (86164.0905 s)': 1/Fraction('86164.0905'),
    'mean solar day': Fraction(1,86400),
    'M2 tide (12.4206012 h)': 1/(Fraction('12.4206012')*3600),
    'synodic month (29.530588853 d)': 1/(Fraction('29.530588853')*86400),
    'tropical year (365.24219 d)': 1/(Fraction('365.24219')*86400),
    'Io (1.769137 d)': 1/(Fraction('1.769137')*86400),
    'Jupiter (4332.589 d)': 1/(Fraction('4332.589')*86400),
    'heartbeat low 1 Hz (rhythm only)': Fraction(1,1),
    'heartbeat high 100/60 Hz (rhythm only)': Fraction(100,60),
    'breathing low 10/60 Hz (rhythm only)': Fraction(10,60),
    'breathing high 20/60 Hz (rhythm only)': Fraction(20,60),
    'DNA bp/turn 10.5': Fraction(105,10), 'planets 8': Fraction(8,1),
}
INTS=(1,3,7,9)
FAMILY=[]
for p,q in itertools.product(INTS,INTS):
    if p==q: continue
    g0=math.gcd(p,q); FAMILY.append((p//g0,q//g0, '%d:%d'%(p,q)))
for p,q in itertools.product(range(1,10),repeat=2):
    if p==q: continue
    g0=math.gcd(p,q)
    FAMILY.append((p//g0,q//g0, '%d:%d'%(p,q)))  # other small-integer ratios
# unique (p,q)
_seen=set; FAM=[]
for p,q,lab in FAMILY:
    if (p,q) in _seen: continue
    _seen.add((p,q)); FAM.append((p,q, '%d:%d'%(p,q)))
def nearest_ratio(r: Fraction):
    best=None
    for p,q,lab in FAM:
        t=Fraction(p,q); err=r-t  # signed remainder
        rel=abs(err)/t if t!=0 else abs(err)
        rec=(rel, abs(err), err, p, q, lab, t)
        if best is None or rec[0]<best[0] or (rec[0]==best[0] and rec[1]<best[1]):
            best=rec
    rel,aerr,err,p,q,lab,t=best
    return dict(target=lab,p=p,q=q,target_exact=t,remainder=err,rel_err=rel)
def ratio_trick:
    names=list(EXACT); hits=[]
    them=Fraction(0)   # totaled signed remainders
    wholes=[]          # exact ratios and exact differences (the side)
    for a,b in itertools.combinations(names,2):
        ra,rb=EXACT[a],EXACT[b]
        if rb==0 or ra==0: continue
        r=abs(ra)/abs(rb) if abs(ra)>=abs(rb) else abs(rb)/abs(ra)
        aa,bb=(a,b) if abs(ra)>=abs(rb) else (b,a)
        fit=nearest_ratio(r)
        them += fit['remainder']
        # "difference back in whole": keep the exact rational r and the exact remainder as an unreduced integer pair
        diff=fit['remainder']  # r - p/q, already a Fraction
        wholes.append(dict(a=aa,b=bb,exact_ratio=r,nearest=fit['target'],remainder_exact=diff,
                           remainder_num=diff.numerator,remainder_den=diff.denominator,
                           rel_err=float(fit['rel_err']),within_0p5pct=float(fit['rel_err'])<=0.005))
    # also the headline 7.83/5.82
    r783=EXACT['7.83 Hz']/EXACT['5.82 Hz']  # 783/582 = 261/194
    fit0=nearest_ratio(r783)
    return dict(n_pairs=len(wholes),
                seven83_over_582=dict(exact=str(r783),as_unreduced='%d/%d'%(783,582),nearest=fit0['target'],
                    remainder_exact=str(fit0['remainder']),remainder_as_fraction='%d/%d'%(fit0['remainder'].numerator,fit0['remainder'].denominator),
                    note='7.83/5.82 at stated hundredths is exactly 783/582 = 261/194. Nearest 3/7/9 or small-integer ratio is %s; the exact remainder is %s (about %s). This is unit-free.'%(fit0['target'],fit0['remainder'],float(fit0['remainder']))),
                them_totaled_signed=str(them),them_totaled_float=g(float(them)),
                them_totaled_abs=g(float(sum(abs(h['remainder_exact']) for h in wholes))),
                his_side='exact ratios kept as rationals; each remainder kept exact (numerator/denominator), not rounded again',
                n_within_0p5pct=sum(1 for h in wholes if h['within_0p5pct']),
                hits_0p5=[dict(a=h['a'],b=h['b'],nearest=h['nearest'],rel_err=g(h['rel_err']),remainder=str(h['remainder_exact'])) for h in wholes if h['within_0p5pct']],
                # compact signed-remainder list for structure tests (floats only in the summary file; exact fractions are in remainder_exact of hits)
                remainder_sample=[dict(a=h['a'],b=h['b'],nearest=h['nearest'],remainder=str(h['remainder_exact'])) for h in sorted(wholes,key=lambda h:abs(h['remainder_exact']))[:12]])
def leftover_trick:
    pts,Z=N.residuals
    # four channels; "whole" = nearest integer (or 0 if rounding to 0 is closer — nearest integer already covers 0)
    X=Z.reshape(-1)  # all leftovers kept
    n=np.rint(X)     # the side: the whole
    rem=X-n          # their side: the rounding, signed
    them=float(rem.sum); him=float(n.sum); total=float(X.sum)
    # by sign, branch, counter-current, below-zero settings
    br=np.array([p[0] for p in pts]); cc=np.array([p[3] for p in pts])
    # below-zero: any setting value < 0
    below=np.array([any((isinstance(v,float) or isinstance(v,int)) and v<0 for v in p[4].values) for p in pts])
    def pack(mask, Zs):
        x=Zs.reshape(len(Zs),-1)[mask].reshape(-1) if mask is not None else Zs.reshape(-1)
        nn=np.rint(x); rr=x-nn
        return dict(n=int(x.size),them_signed=g(float(rr.sum)),him_wholes=g(float(nn.sum)),
                    mean_remainder=g(float(rr.mean)),rms_remainder=g(float(np.sqrt((rr**2).mean))))
    # expand branch/cc/below masks to 4 channels
    by_br={b:pack(br==b,Z) for b in sorted(set(br.tolist))}
    pos=rem[rem>0]; neg=rem[rem<0]
    # mirror / cancel
    cancel=dict(sum_positive=g(float(pos.sum) if pos.size else 0),sum_negative=g(float(neg.sum) if neg.size else 0),
                net=g(them),n_pos=int(pos.size),n_neg=int(neg.size),
                mean_pos=g(float(pos.mean) if pos.size else 0),mean_neg=g(float(neg.mean) if neg.size else 0),
                # a perfect mirror of a symmetric rounding error on zero-mean Gaussian is: n_pos~n_neg, mean_pos ~ -mean_neg, net~0
                reading='')
    cancel['reading']=('Negative remainders are kept signed. Sum of positive remainders %s vs sum of negative %s (net %s). '
                       'Mean +remainder %s, mean -remainder %s. If they mirrored and cancelled, the net would sit near 0 at the 1/sqrt(N) level. '
                       'N=%s remainders, so a net of order %s is the noise scale.')%(
                        cancel['sum_positive'],cancel['sum_negative'],cancel['net'],cancel['mean_pos'],cancel['mean_neg'],
                        int(rem.size), g(float(rem.std/math.sqrt(rem.size))))
    # structure: mean remainder by branch, by cc, by below-zero; LEE
    means=[by_br[b]['mean_remainder'] for b in by_br]
    cc_pack={0:pack(cc==0,Z),1:pack(cc==1,Z)}
    bz_pack={'below_zero_settings':pack(below,Z),'non_negative_settings':pack(~below,Z)}
    # zero-and-restamp: subtract channel means (re-zero baselines) and repeat
    Z0=Z-Z.mean(0,keepdims=True)
    X0=Z0.reshape(-1); n0=np.rint(X0); rem0=X0-n0
    restamp=dict(them_signed=g(float(rem0.sum)),him_wholes=g(float(n0.sum)),mean_remainder=g(float(rem0.mean)),
                 note='baselines re-zeroed per channel, then the same whole/remainder split is applied again')
    # LEE on branch-mean remainders + cc contrast + below-zero contrast
    vals=[abs(by_br[b]['mean_remainder'])/(by_br[b]['rms_remainder']/math.sqrt(max(by_br[b]['n'],1))) for b in by_br]
    vals += [abs(cc_pack[1]['mean_remainder']-cc_pack[0]['mean_remainder'])/math.hypot(cc_pack[0]['rms_remainder']/math.sqrt(cc_pack[0]['n']), cc_pack[1]['rms_remainder']/math.sqrt(cc_pack[1]['n']))]
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(len(vals),1)))/2)
    surv=int(sum(1 for v in vals if v>zthr))
    # encodings of the wholes: prime / odd-even / binary — same integers, one trial family
    # (Roman, dots, Braille are the same integers written differently: not extra trials)
    wholes_int=n.astype(int)
    parity=dict(n_even=int((wholes_int%2==0).sum),n_odd=int((wholes_int%2!=0).sum))
    return dict(n_leftovers=int(X.size),identity_check=dict(them_plus_him=g(them+him),sum_of_leftovers=g(total),holds=abs((them+him)-total)<1e-9),
                them_totaled_signed=g(them),his_wholes_sum=g(him),
                by_branch=by_br,counter_current=cc_pack,below_zero=bz_pack,negatives=cancel,
                zero_and_restamp=restamp,
                encodings=dict(odd_even=parity,note='primes, odd/even and binary (1s and 0s) describe the same integer wholes. Roman numerals, dots and Braille are the same integers in other marks, so they are not extra trials. Recombine = use the wholes and the totaled remainders together and repeat the tests (the restamp is that repeat after re-zeroing).'),
                trials=len(vals),z_local_threshold_5sigma_global=g(zthr),survivors=surv,
                strongest_branch_z=g(float(max(vals))),
                honest='rounding remainders of Gaussian leftovers are themselves almost uniform on (-0.5,0.5) and should total near 0. A structured remainder would show up as a branch, counter-current or below-zero mean that survives the trials factor, or as positive and negative remainders that fail to cancel at that level.')
if __name__=='__main__':
    def build:
        return dict(what='/ ROUNDING TRICK applied to leftovers and 3/7/9 ratios',
            his_t4635u='"...."',
            his_t4636u='"It could also be used for negatives"',
            his_nov18=['',
                       '','Braille','Then recombine and try all again',
                       '',
                       '',
                       ''],
            method='exact rationals at stated precision; each ratio is fitted to the nearest small-integer or 3/7/9 ratio; the signed remainder is totaled on their side; the exact ratio and the exact remainder (as a fraction) stay whole on the side. The same split (nearest integer vs signed remainder) is applied to every kept leftover. Negative remainders stay signed. Encodings that only rewrite the same integers are not extra trials.',
            ratios=ratio_trick,leftovers=leftover_trick,tier='the')
    a=build; b=build
    a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'ROUNDING-TRICK-.json',a)
    r,L=a['ratios'],a['leftovers']
    print(a['pass2'])
    print('7.83/5.82',r['seven83_over_582'])
    print('them ratios',r['them_totaled_signed'],r['them_totaled_float'],'hits',r['n_within_0p5pct'],r['hits_0p5'])
    print('leftovers them',L['them_totaled_signed'],'him',L['his_wholes_sum'],'id',L['identity_check'],'surv',L['survivors'],'zthr',L['z_local_threshold_5sigma_global'],'strongest',L['strongest_branch_z'])
    print('negatives',L['negatives'])
    print('restamp',L['zero_and_restamp'])
    print('cc',L['counter_current'])
    print('below',L['below_zero'])
