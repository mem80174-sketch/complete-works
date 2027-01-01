"""PRIVATE: held rows #318 / #322 (PN-8H, export / secrecy-order review). Results go only to PRIVATE-HELD-ROWS-.md."""
import sys, math, io, contextlib, json
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
def q(f, *a, **k):
    with contextlib.redirect_stdout(io.StringIO): return f(*a, **k)
sp = q(S.spin_ring_78); hm = q(S.hm_store_per_sat_301)
drop = {n: round(100 * (1 - math.cos(math.pi / n)), 1) for n in (6, 8, 12, 24)}
rt = [p['round_trip_eff'] for p in hm['per_sat']]
pas = [round(100 * (1 / r - 1), 1) for r in rt]
out = {'318': dict(before=dict(hex_floor_drop_pct=sp['hex_side_gravity_drop_pct'], ring_R_m=dict(worst=sp['worst'], mid=sp['mid'], best=sp['best'])),
                   modes={'C 8 sides': drop[8], 'M 12 sides': drop[12], "P curved floor modules ( : '')": 0.0},
                   physics='1 g still needs ~224 m radius at 2 rpm (g = w^2 R): physics-bound'),
       '322': dict(before=dict(fill_h=dict(worst=hm['worst'], mid=hm['mid'], best=hm['best'])),
                   modes={'pass-through for bulk power, store only as a minutes buffer (library verdict)': f'avoids the store round-trip loss: +{pas} % more delivered (worst/mid/best)'},
                   physics='storage never adds energy; physics-bound')}
json.dump(out, open('/workspace/legal/09-new-ideas/improve-sizing-/outputs/private_held.json', 'w'), indent=1)
print(json.dumps(out, indent=1))
