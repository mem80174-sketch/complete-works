p='CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py'
s=open(p).read()
old='''    swap_teu = swap_t / DECK_TEU_T
'''
s=s.replace(old, old+'''    # also restore enough GM to satisfy the wind-heel limit (steady heel <= min(16 deg, 0.8 deck-edge angle))
    deck_edge_pre = math.degrees(math.atan((Dpt - T) / (B / 2.0)))
''',1)
old2='''    gm_after_swap = GM_OP_LO if swap_t > 0 else GM
    heel_after_swap = math.degrees(math.asin(min(1.0, lw1 / gm_after_swap))) if gm_after_swap > 0 else 90.0
'''
assert old2 in s
s=s.replace(old2,'''    lim_ang = min(WIND_LIMIT_DEG, 0.8 * deck_edge)
    gm_wind = lw1 / math.sin(math.radians(lim_ang))
    gm_need = max(GM_OP_LO, gm_wind)
    if GM < gm_need:
        swap_t = min(deck_w, (gm_need - GM) * disp / (kg_deck - kg_bal))
        swap_teu = swap_t / DECK_TEU_T
    gm_after_swap = gm_need if swap_t > 0 else GM
    heel_after_swap = math.degrees(math.asin(min(1.0, lw1 / gm_after_swap))) if gm_after_swap > 0 else 90.0
''',1)
s=s.replace('heel_after_swap_deg=heel_after_swap,','heel_after_swap_deg=heel_after_swap, gm_needed=gm_need,',1)
open(p,'w').write(s)
print('ok')
