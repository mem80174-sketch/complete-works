# Item 21 ( summary: a thin, very secure wall both sides' full codes cross, encrypted once over the line, direct to the other side) and  (verbatim):
# ""
# Variant (a) BYPASS: the two sides' codes cross on separate paths (two lanes, two apertures) and never touch.
# Variant (b) SHOOT THROUGH: both cross the same space in opposite directions without interacting (one aperture, direction split at each end by a circulator or directional coupler).
# All numbers (A) are mine. Word = 32 bits. Compared worst / middle / best on crosstalk, match rate, latency, energy and exposure.
import json
from math import erfc, sqrt, log10
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best"); BITS=32
T=json.load(open('timing_check.json')); V2=json.load(open('volley_check2.json'))
M0={"worst":-1.5,"mid":4.5,"best":10.5}; UI={"worst":100.0,"mid":50.0,"best":20.0}
# bypass: two close lanes in a thin wall
LANE_XT_dB={"worst":-18.0,"mid":-27.0,"best":-36.0}     # (A) coupling between the two lanes (power, interferer over signal)
LANE_SKEW_ps={"worst":4.0,"mid":2.0,"best":0.5}          # (A) length mismatch between the two lanes
LANE_EXTRA_PS=0.25                                       # (A) extra path of the second aperture (0.05 mm of glass)
# shoot through: shared space, directions split at the ends
CIRC_LOSS_dB={"worst":1.5,"mid":0.8,"best":0.4}          # (A) per end
DIR_dB={"worst":-20.0,"mid":-30.0,"best":-40.0}          # (A) own transmit leaking into own receiver (directivity)
REFL_dB={"worst":-25.0,"mid":-35.0,"best":-45.0}         # (A) facet and backscatter reflection into own receiver
NL_dB={"worst":-60.0,"mid":-70.0,"best":-80.0}           # (A) cross-phase and other nonlinear interaction of two counter-propagating pulses at pJ energies
CIRC_DELAY_ps={"worst":10.0,"mid":5.0,"best":2.0}        # (A) per end, fixed
WALL_PS=0.5                                              # (A) 0.1 mm glass
HOP_pJ={"worst":0.22,"mid":0.19,"best":0.16}
def ber_of(M,xt_db):
    a=10**(xt_db/20.0); Qn=7.0*10**(M/20.0); Qe=1.0/(1.0/Qn+2*a); return Q(Qe)
base_ber={c:Q(7.0*10**(M0[c]/20.0))+T[c]["latch_deskew"]["p_bit_misarrive"] for c in CASES}
out={}
for c in CASES:
    out[c]={}
    # (0) as before: no explicit wall model
    out[c]["no wall model (as in 4.3l)"]=dict(crosstalk_dB=None,margin_dB=M0[c],p_word=(1-base_ber[c])**BITS,match_multiplier=1.0,latency_ns=0.0,energy_pJ_per_word=0.0,apertures=0,share_one_tap_sees=1.0,share_two_taps_see=1.0,touch="n/a")
    # (a) bypass
    xt=LANE_XT_dB[c]; M=M0[c]; b=ber_of(M,xt)+T[c]["latch_deskew"]["p_bit_misarrive"]; skew=2*Q((UI[c]/2)/LANE_SKEW_ps[c])
    pw=((1-b)*(1-skew))**BITS
    out[c]["(a) bypass: separate lanes, never touch"]=dict(crosstalk_dB=xt,margin_dB=M,p_word=pw,match_multiplier=pw/out[c]["no wall model (as in 4.3l)"]["p_word"],latency_ns=(WALL_PS+LANE_EXTRA_PS)/1000.0,energy_pJ_per_word=0.0,apertures=2,share_one_tap_sees=0.5,share_two_taps_see=1.0,touch="never",p_skew_extra=skew)
    # (b) shoot through
    xt_lin=10**(DIR_dB[c]/10)+10**(REFL_dB[c]/10)+10**(NL_dB[c]/10); xt_b=10*log10(xt_lin); loss=2*CIRC_LOSS_dB[c]; M=M0[c]-loss
    b=ber_of(M,xt_b)+T[c]["latch_deskew"]["p_bit_misarrive"]
    pw2=(1-b)**BITS
    out[c]["(b) shoot through: same space, opposite directions"]=dict(crosstalk_dB=xt_b,margin_dB=M,p_word=pw2,match_multiplier=pw2/out[c]["no wall model (as in 4.3l)"]["p_word"],latency_ns=(WALL_PS+2*CIRC_DELAY_ps[c])/1000.0,energy_pJ_per_word=HOP_pJ[c]*BITS*(10**(loss/10)-1)*0.1,apertures=1,share_one_tap_sees=1.0,share_two_taps_see=1.0,touch="crosses the same space; interacts only through reflection and nonlinear terms",p_skew_extra=0.0)
json.dump(out,open('wall_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for n,d in out[c].items(): print(f"  {n[:55]:55s} xt {d['crosstalk_dB']} margin {d['margin_dB']:.2f} p_word {d['p_word']:.9f} mult {d['match_multiplier']:.9f} lat {d['latency_ns']:.4f} ap {d['apertures']} tap1 {d['share_one_tap_sees']}")
