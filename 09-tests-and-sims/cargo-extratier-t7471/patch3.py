p='CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py'
s=open(p).read()
blk='''    gm_after_swap = GM_OP_LO if swap_t > 0 else GM
    heel_after_swap = math.degrees(math.asin(min(1.0, lw1 / gm_after_swap))) if gm_after_swap > 0 else 90.0
'''
assert blk in s
s=s.replace(blk,'',1)
anchor='''    deck_edge = math.degrees(math.atan(freeboard / (B / 2.0)))
'''
assert anchor in s
s=s.replace(anchor, anchor+blk,1)
open(p,'w').write(s)
print('ok')
