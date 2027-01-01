p='CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py'
s=open(p).read()
old='''    swap_teu = swap_t / DECK_TEU_T
'''
assert old in s
s=s.replace(old, old+'''    gm_after_swap = GM_OP_LO if swap_t > 0 else GM
    heel_after_swap = math.degrees(math.asin(min(1.0, lw1 / gm_after_swap))) if gm_after_swap > 0 else 90.0
''',1)
s=s.replace('teu_after_swap=teu0 + teu_extra - swap_teu,','teu_after_swap=teu0 + teu_extra - swap_teu, gm_after_swap=gm_after_swap, heel_after_swap_deg=heel_after_swap,',1)
# restored acceptance
old3='''        max_stab_only = max_ok(lambda r: r["stable_ok"])'''
assert old3 in s
s=s.replace(old3, old3+'''
        for r in rows:
            r["restorable"] = (r["swap_teu_lost"] > 0 and r["heel_after_swap_deg"] <= min(WIND_LIMIT_DEG, 0.8 * r["deck_edge_deg"])
                               and r["teu_after_swap"] > rows[0]["teu"] and r["swap_deck_cargo_to_ballast_t"] <= r["cargo_deck_t"])
            r["usable"] = r["stable_ok"] or r["restorable"]
            r["teu_usable"] = r["teu"] if r["stable_ok"] else (r["teu_after_swap"] if r["restorable"] else None)
        max_usable = {}
        for k in lims:
            m = None
            for r in rows:
                if r["usable"] and r["air_ok"][k]:
                    if m is None or r["teu_usable"] >= next(x["teu_usable"] for x in rows if x["extra"] == m):
                        m = r["extra"]
            max_usable[k] = m''',1)
s=s.replace('max_extra_stability_only=max_stab_only,','max_extra_stability_only=max_stab_only, max_extra_usable_by_limit=max_usable,',1)
open(p,'w').write(s)
print('ok')
