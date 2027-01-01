# Item 22 (, verbatim): ""
# Shoot-through (one aperture, circulators) as in item 21(b), plus: (1) speed and length choices for each side, (2) codes written as a mix of lines (long pulses), dots (short pulses) and Braille-style 6-dot cells in the shortest form,
# (3) the two codes collide in the wall and are encrypted by the collision (a mixing event), (4) as they pass they swap places or decrypt, and the reverse orders. All numbers (A) are mine. Run wall_check.py first (this adds entries to wall_check.json).
import json
from math import erfc, sqrt, log10
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best"); BITS=32
W=json.load(open('wall_check.json'));
for c in CASES:
    for k in [k for k in W[c] if k.startswith("(c")]: del W[c][k]
T=json.load(open('timing_check.json'))
M0={"worst":-1.5,"mid":4.5,"best":10.5}; UI={"worst":100.0,"mid":50.0,"best":20.0}
CIRC_LOSS_dB={"worst":1.5,"mid":0.8,"best":0.4}; DIR_dB={"worst":-20.0,"mid":-30.0,"best":-40.0}; REFL_dB={"worst":-25.0,"mid":-35.0,"best":-45.0}; NL_dB={"worst":-60.0,"mid":-70.0,"best":-80.0}
CIRC_DELAY_ps={"worst":10.0,"mid":5.0,"best":2.0}; WALL_PS=0.5; HOP_pJ={"worst":0.22,"mid":0.19,"best":0.16}
MIX_LOSS_dB={"worst":1.0,"mid":0.5,"best":0.2}        # (A) per collision event (encrypting mix, and the swap or decrypt mix)
JIT_ps={"worst":6.0,"mid":2.5,"best":0.8}             # (A) timing jitter of the two sides at the collision point (equal speeds)
MIX_pJ={"worst":0.5,"mid":0.3,"best":0.1}             # (A) energy per word per mixing event
CODEC_ns={"worst":0.10,"mid":0.05,"best":0.02}        # (A) encode plus decode of lines, dots and Braille cells, both ends
# speed and length variants: (name, overlap fraction f of time the opposite pulse is in the same place, slow-side speed ratio rs, word length factor L, jitter factor)
LEN={"worst":1.10,"mid":0.90,"best":0.70}             # (A) shortest-form length of a 32-bit word as lines, dots and Braille cells; above 1 = framing cost on random-looking words, below 1 = structured words
VAR=[("equal speed, equal length, plain bits",   dict(f={"worst":1.0,"mid":1.0,"best":1.0},rs=1.0,L=None,jit=1.0)),
     ("different speeds, equal length, plain bits",dict(f={"worst":0.6,"mid":0.5,"best":0.4},rs=1.5,L=None,jit=1.4)),
     ("equal speed, different lengths, lines+dots+Braille shortest form",dict(f={"worst":0.7,"mid":0.6,"best":0.5},rs=1.0,L=LEN,jit=1.0)),
     ("different speeds and lengths, lines+dots+Braille shortest form",dict(f={"worst":0.45,"mid":0.35,"best":0.25},rs=1.5,L=LEN,jit=1.4))]
# order: (name, plaintext windows ps (worst,mid,best) : time any plaintext exists inside the wall)
ORD=[("encrypt on collision, then swap places (stays encoded)",{"worst":0.0,"mid":0.0,"best":0.0}),
     ("encrypt on collision, then decrypt as they pass",{"worst":8.0,"mid":4.0,"best":1.0}),
     ("swap places first, then encrypt on collision (reverse order)",{"worst":8.0,"mid":4.0,"best":1.0}),
     ("decrypt on collision, then re-encrypt as they pass (reverse order)",{"worst":20.0,"mid":10.0,"best":3.0})]
def ber_of(M,xt_db,f):
    a=10**(xt_db/20.0); Qn=7.0*10**(M/20.0); Qe=1.0/(1.0/Qn+2*a); return f*Q(Qe)+(1-f)*Q(Qn)
base=W["worst"]["no wall model (as in 4.3l)"]
for c in CASES:
    for vn,v in VAR:
        for on,win in ORD:
            xt_lin=10**(DIR_dB[c]/10)+10**(REFL_dB[c]/10)+10**(NL_dB[c]/10); xt_b=10*log10(xt_lin)
            f=v["f"][c]; M=M0[c]-2*CIRC_LOSS_dB[c]-2*MIX_LOSS_dB[c]
            b=ber_of(M,xt_b,f)+T[c]["latch_deskew"]["p_bit_misarrive"]
            L=1.0 if v["L"] is None else v["L"][c]
            # fewer or more pulses per word: error exposure scales with the number of pulses (L x 32 bits' worth)
            pw=(1-b)**(BITS*L)
            # collision timing: two events per word (encrypt, then swap or decrypt); tolerance a quarter of a unit interval
            tol=UI[c]/4.0; sig=JIT_ps[c]*v["jit"]; pcol=2*Q(tol/sig); pw*= (1-pcol)**2
            xt_eff=10*log10(f*xt_lin) if f>0 else None
            serial=BITS*UI[c]*(L*v["rs"]-1.0)/1000.0       # ns added (or saved) by word length and the slower side's speed
            lat=(WALL_PS+2*CIRC_DELAY_ps[c])/1000.0+serial+CODEC_ns[c]*(0 if v["L"] is None else 1)
            en=HOP_pJ[c]*BITS*L*(10**((2*CIRC_LOSS_dB[c]+2*MIX_LOSS_dB[c])/10)-1)*0.1+2*MIX_pJ[c]
            nm=f"(c) item 22: {vn} | {on}"
            b0=W[c]["no wall model (as in 4.3l)"]["p_word"]
            W[c][nm]=dict(crosstalk_dB=xt_eff,margin_dB=M,p_word=pw,match_multiplier=pw/b0,latency_ns=lat,energy_pJ_per_word=en,apertures=1,share_one_tap_sees=1.0,share_two_taps_see=1.0,
                touch="collide in the wall by design (encrypting mix), then swap or decrypt",plaintext_window_ps=win[c],p_collision_miss=pcol,word_length_factor=L,slow_speed_ratio=v["rs"],overlap_fraction=f)
json.dump(W,open('wall_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for n,d in W[c].items():
        if n.startswith("(c"): print(f"  {n[15:95]:80s} mult {d['match_multiplier']:.6f} lat {d['latency_ns']:.4f} xt {d['crosstalk_dB']} win {d['plaintext_window_ps']}")
