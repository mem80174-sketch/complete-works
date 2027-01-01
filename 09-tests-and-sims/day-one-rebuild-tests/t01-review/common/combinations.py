"""System-level combinations for the fin block and the lanes."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from search import *
FR = json.load(open(os.path.join(HERE, '..', '013-liquid-cooling-fin-block', 'results.json')))
sc = SCALES['chip']; f = FLUIDS['water_35C']
base = FR['shapes_equal_freedom']['chip|water_35C']['plain']
comb = FR['combined_latest']['chip|water_35C']
out = {}
# Ground engine exhaust recapture feeding the salt dryer regenerator
eng = {}
for kw in (10, 40, 100):
    for eff in (0.5, 0.7, 0.85):
        kgh = kw*1000*eff/2.45e6*3600
        eng[f'exhaust_{kw}kW_eff{eff}'] = dict(water_driven_out_kg_per_h=kgh, latent_cooling_kW=kw*eff)
out['engine_exhaust_to_salt_dryer'] = eng
# Hybrid store as a thermal hold: how long a store can absorb a load spike
out['thermal_hold'] = {f'{kg}kg_water_10K_minutes_at_1kW': kg*4178*10/1000/60 for kg in (1, 5, 20)}
# Crystal unit gelled water burst buffer
out['gel_burst_buffer_seconds_for_1kW_spike'] = {f'{ml}ml_10K': ml*1e-3*4178*10/1000 for ml in (50, 100, 500)}
# Roots and veins: Murray-law branching versus a flat header
def murray(Q, levels, L0, d0):
    dp = 0.0; d = d0; q = Q; L = L0
    for _ in range(levels):
        u = q/(math.pi*d*d/4); Re = f['rho']*u*d/f['mu']
        dp += (duct_friction(Re, 64)*L/d+0.5)*0.5*f['rho']*u*u   # 0.5 velocity head per junction
        d /= 2**(1/3); q /= 2; L /= 2**0.5
    return 2*dp
out['roots_veins_manifold_dp_Pa'] = {f'{lv}_levels': murray(base['Q'], lv, 0.03, 0.006) for lv in (2, 3, 4, 6)}
out['flat_header_dp_Pa'] = header_dp(sc, f, base['Q'], 2)[0]
# Redundant dual feed (hybrid rocket feed pattern): two pumps in parallel, each at half duty
out['dual_feed'] = dict(note='Two independent pump feeds give redundancy. At the same total flow the hydraulic power is unchanged.')
# Super battery thermal hold loop: heat available from coolant outlet
out['coolant_outlet_C_at_2W'] = 35+1000/(f['rho']*f['cp']*base['Q'])
# Honeycomb battery cells in chamber walls: extra heat load on the same plate
out['wall_cells_extra_load'] = {f'{p}pct_more_heat_rise_K': 1000*(1+p/100)*base['R'] for p in (2, 5, 10)}
# Control layer on the lanes: forecasting lets the shaper switch before a load step
out['lane_switch_latency'] = {f'bed_turn_{s}s_{k}_shapers_max_wait_s': s/k for s in (1, 5, 30) for k in (1, 8)}
# Overflow lane surge: see lanes path mode
# Flood enclosure: immersion of the whole board adds a second heat path
out['immersion_second_path'] = {f'h{h}_W_per_board_side_at_10K': h*0.063**2*10 for h in (100, 500, 1000)}
json.dump(out, open(os.path.join(HERE, 'combinations.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
