# -*- coding: utf-8 -*-
"""The exact codes (the words, 12:48 to 12:51 PM 18 Nov): primes, odds/evens, 1s/0s, alphabet, tally lines, Roman numerals, dots, Braille.
Each code spells an instruction ID as wire slots (on/off light slots, one per slot) so all codes are compared on the same footing.
All parameters (A) = optional assumptions: word-length cap W, Zipf(1) popularity, slot times."""
from math import ceil, log, log2
import numpy as np
CASES=("worst","mid","best")
WCAP={"worst":256,"mid":1024,"best":4096}                  # (A) longest word the sealed zone accepts, in slots
SLOT_NS={"worst":0.100,"mid":0.050,"best":0.020}             # (A) from the flash-slot cases
def primes_upto(n):
    s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
PR=primes_upto(300000)[:20010]
def roman(n):
    vals=[(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),(50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
    s=""
    for v,r in vals:
        while n>=v: s+=r; n-=v
    return s
def roman_slots(n):
    if n<4000: return 3*len(roman(n))
    return 4*(len(roman(n//1000))+len(roman(n%1000)))        # thousands written with barred letters (14 symbols, 4 bits each)
N0=40000
SORTED={}
SORTED["T"]=np.array([r+ceil(r/5) for r in range(1,20001)])                    # tally: marks plus a gap after each group of 5
SORTED["D"]=np.array([r+1 for r in range(1,20001)])                           # dots: r dots plus an end marker
SORTED["P"]=np.array([int(p).bit_length for p in PR[:20000]])                # k-th prime written in binary
SORTED["R"]=np.sort(np.array([roman_slots(n) for n in range(1,N0)]))[:20000]   # shortest numerals go to the most common instructions
FIXED={"B":lambda k:max(1,ceil(log2(max(k,2)))),                                # 1s/0s
       "O":lambda k:max(1,ceil(log2(max(k,2)))),                                # odds/evens: parity string, same length as binary
       "A":lambda k:5*max(1,ceil(log(max(k,2))/log(26))),                       # alphabet: 5 slots per letter
       "K":lambda k:6*max(1,ceil(log(max(k,2))/log(63)))}                        # Braille: 6 dots per cell, 63 non-blank cells
# ----  /  additions (the organic, periodic-table, molecule and weight ideas)
def _symbols_len(alpha,slots_per_symbol,n=20000):
    out=[];k=1;cap=alpha;used=0
    r=1
    while r<=n:
        # rank r gets the shortest symbol string that is still unused: strings of length k number alpha**k
        while r>used+alpha**k: used+=alpha**k;k+=1
        out.append(k*slots_per_symbol); r+=1
    return np.array(out)
SORTED["E"]=_symbols_len(118,8)          # periodic-table code: one cell of the 18 group x 7 period grid per symbol (5 + 3 slots), elements strung into compounds, shortest to the most common
SORTED["M"]=_symbols_len(118*11*3,12)     # molecule code: one node = element (118) x bond geometry (11 shapes) x bond order (3), 12 slots per node, nodes strung into molecules
SORTED["W"]=np.array([2*int(np.floor(np.log2(r)))+1 for r in range(1,20001)])   # weight code: each piece of info gets an assigned weight 1..N (lightest = most common), written as a self-delimiting binary mass number
def _fib_len(r):
    F=[1,2]
    while F[-1]<r: F.append(F[-1]+F[-2])
    k=max(i for i,f in enumerate(F) if f<=r)+1
    return k+1                                       # Fibonacci (golden-ratio) code: sum of non-adjacent Fibonacci numbers plus a closing 1
SORTED["F"]=np.array([_fib_len(r) for r in range(1,20001)])       # / golden-ratio code (self-delimiting, a single slot error cannot run past the next word)
SORTED["Q"]=np.array([4*len(str(r))+4 for r in range(1,20001)])  #  pi code: the ID is written as decimal digits (4 slots each) with a pi-digit end marker
SORTED["X"]=_symbols_len(768,10)          #  chess code: one piece-on-square per symbol (64 squares x 12 piece kinds), 6 + 4 slots, strung into positions, shortest to the most common
SORTED["Y"]=_symbols_len(128,7)           # checkers code: one piece-on-square (32 dark squares x 4 piece kinds), 7 slots
SORTED["G"]=_symbols_len(361,9)           # go code: one point of the 19 x 19 board per symbol, 9 slots
SORTED["J"]=_symbols_len(34,6)            # mahjong code: one tile kind of 34 per symbol, 6 slots
SORTED["N"]=_symbols_len(7,3)             # domino code: tiles chained end to end, only the new end (0-6) is written, 3 slots per tile; Connect-4 drops (7 columns) are the same length so they share this row
SORTED["U"]=_symbols_len(44,6)            #  Dos-card code: one card (4 colours x numbers 0-9, plus wild cards), 6 slots
NAMES={"P":"primes","O":"odds/evens","B":"1s/0s","A":"alphabet","T":"tally lines","R":"Roman numerals","D":"dots","K":"Braille","E":"periodic-table cells","M":"molecule nodes","W":"assigned weights","F":"golden-ratio (Fibonacci) code","Q":"pi-digit code","X":"chess squares","Y":"checkers squares","G":"go points","J":"mahjong tiles","N":"domino chain / Connect-4 drops","U":"Dos cards"}
def zipf_avg(arr):
    w=1.0/np.arange(1,len(arr)+1); return float((arr*w).sum/w.sum)
def lmax(code,k):
    k=max(1,int(k))
    if code in FIXED: return FIXED[code](k)
    return int(SORTED[code][k-1])
def lavg(code,k):
    k=max(1,int(k))
    if code in FIXED: return float(FIXED[code](k))
    return zipf_avg(SORTED[code][:k].astype(float))
def kmax(code,case):
    """largest number of distinct IDs whose longest word fits the cap W (fixed-length codes: effectively unlimited, capped at 10**9)"""
    if code in FIXED: return 10**9
    return int((SORTED[code]<=WCAP[case]).sum)
if __name__=="__main__":
    for c in NAMES:
        print(c,NAMES[c],[kmax(c,k) for k in CASES],[lmax(c,300),lmax(c,2000),lmax(c,20000)],[round(lavg(c,300),1),round(lavg(c,2000),1),round(lavg(c,20000),1)])
