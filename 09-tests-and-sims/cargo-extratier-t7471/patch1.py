p='CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py'
s=open(p).read()
old='for label, key, ekey in [("Stretched (smallest stretch)", "smallest",'
assert old in s
s=s.replace('    for label, key, ekey in [("Stretched (smallest stretch)", "smallest",', '    skey = "lengthened" if name.startswith("300") else "smallest"\n    for label, key, ekey in [("Stretched (smallest stretch)", skey,',1)
old2='    bal_cap = BALLAST_CAP_FRAC * disp'
assert old2 in s
s=s.replace(old2, '''    # GM restoration at fixed displacement: swap high deck cargo for low ballast (loses containers)
    swap_t = 0.0
    if GM < GM_OP_LO:
        lever = kg_deck - kg_bal
        swap_t = min(deck_w, (GM_OP_LO - GM) * disp / lever)
    swap_teu = swap_t / DECK_TEU_T
''' + old2, 1)
s=s.replace('ballast_total_t=ballast + bal_needed_target,','ballast_total_t=ballast + bal_needed_target,\n                swap_deck_cargo_to_ballast_t=swap_t, swap_teu_lost=swap_teu, teu_after_swap=teu0 + teu_extra - swap_teu,',1)
open(p,'w').write(s)
print("patched")
