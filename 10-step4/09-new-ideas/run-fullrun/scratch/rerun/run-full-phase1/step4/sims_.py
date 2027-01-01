#!/usr/bin/env python3
"""First-order sims/tests for  Phase 1. Honest worst/mid/best. No over-unity.
Model-only / assumed inputs flagged. needs_bench never blocks. Sim kW/MW never into claims.
P20 is held () and is not simmed as a closed extra.
Deep prior-art screens are Phase 2 and are not run here.
"""
import json, math
from pathlib import Path
OUT = Path("/workspace/legal/09-new-ideas/run-fullrun-/scratch/rerun/run-full-phase1-/step4")
results = []

def rec(name, serves, inputs, worst, mid, best, unit, notes, needs_bench=True, model_only=True):
    results.append({
        "sim": name, "serves": serves, "inputs": inputs,
        "worst": worst, "mid": mid, "best": best, "unit": unit,
        "notes": notes, "needs_bench": needs_bench, "model_only": model_only,
        "over_unity": False, "claim_use": "never put these figures in claims",
    })

# --- P27 vortex-bath mixing time (). Mixing scale only, NOT a decon kill-rate. ---
# Public stirred-tank mix time ~ k * (T/N) for impeller, or a circulation time V/Q for a pumped loop.
# ASSUMED bath volume and circulation. Hedge: "might" stays. No efficacy claim.
def mix_time(V_m3, Q_m3s):
    return V_m3 / max(Q_m3s, 1e-12)

rec("sim_p27_vortex_bath_mix_",
    ["INV-376","P27","Q53",""],
    {"model":"circulation time T=V/Q, ASSUMED volumes and flow; not a kill-rate",
     "worst":"V=2.0 m3, Q=0.002 m3/s", "mid":"V=0.5 m3, Q=0.01 m3/s", "best":"V=0.1 m3, Q=0.02 m3/s",
     "hedge":" not sure / might"},
    round(mix_time(2.0, 0.002),1), round(mix_time(0.5, 0.01),1), round(mix_time(0.1, 0.02),1),
    "s circulation time (model, ASSUMED V and Q)",
    "Pointer only. Does not measure decontamination. Cleaners and cellular-breakdown chemistry stay modes and are needs_sim / needs bench. Ions () are a separate mode with no dose modeled here. Standard government practice () remains the baseline. No claimed superiority.")

rec("sim_p27_ion_mode_flag_",
    ["INV-376","P27","Q53",""],
    {"model":"mode flag only: ions listed as an option, no dose or species invented",
     "values":"0 = not selected, 1 = selected as a test mode"},
    0, 1, 1, "mode flag (model; not a performance number)",
    " is only 'Or ions'. No ion species, voltage, or current is in the words. This sim records the mode, it does not invent a performance figure. needs bench and Phase 2 prior-art screen.")

# --- P41 replacement logistics (). Inventory vs downtime, ASSUMED demand. ---
# Simple: expected wait ≈ 0 if spare on hand, else cart-off + fetch time. Fill rate ASSUMED.
def wait_min(spare_frac, cart_min, people_min, fetch_min):
    # spare_frac = probability a backup is immediately available (ASSUMED)
    return (1.0 - spare_frac) * (cart_min + fetch_min) + 0.0 * people_min

rec("sim_p41_replacement_wait_",
    ["INV-377","P41","Q54",""],
    {"model":"expected wait (1-p_spare)*(cart+fetch); ASSUMED times; spider-chain vs unit-cart vs people-move are modes",
     "worst":"p_spare=0.2, cart=20 min, fetch=60 min (people-move heavier)",
     "mid":"p_spare=0.6, cart=10 min, fetch=20 min (unit-cart-off)",
     "best":"p_spare=0.95, cart=5 min, fetch=5 min (spider-chain + backup store)",
     "hedge":"backup storage is a must in the view, up to buyers, I would"},
    round(wait_min(0.2, 20, 45, 60),1), round(wait_min(0.6, 10, 30, 20),1), round(wait_min(0.95, 5, 20, 5),1),
    "min expected replacement wait (model, ASSUMED)",
    "Logistics only. Does not model repair or sharpening (not claimed). Ground-leader decision is a mode, not scored as a time. Buyer may omit the backup store. needs bench on a real line. Syldrun may coordinate as a control mode without an invented utilization number.")

# --- HelioMesh chain one-way light time between nodes (public c). Not a power claim. ---
c_km_s = 299792.458
def light_s(km):
    return km / c_km_s

rec("sim_heliomesh_chain_lighttime_",
    ["INV-375","HCHAINORB1","#322","#323","P23","Q50","Q51","",""],
    {"c_km_s":299792.458, "public":"speed of light",
     "worst":"earth-moon ~384000 km one way",
     "mid":"LEO relay hop ~4000 km ASSUMED example hop, not a chosen orbit",
     "best":"near-node hop ~400 km ASSUMED example",
     "note":"which bodies merit a node is test-chosen; Mercury/Venus/L1 from the shared pitch are not the named picks"},
    round(light_s(384000),3), round(light_s(4000),4), round(light_s(400),4),
    "s one-way light time (public c; hop distances ASSUMED except earth-moon mean distance is public)",
    "Coordination delay pointer only. Not a power, bandwidth, or throughput claim. On-board comms are for function and coordination (), not a standalone relay product. Sun ring stays a hedged far-future mode (). Syldrun remains a control mode. needs bench. No kW/MW in claims.")

# --- P19 depot/store: restock interval coverage, ASSUMED use rate. ---
def days_cover(store_units, use_per_day):
    return store_units / max(use_per_day, 1e-9)

rec("sim_p19_depot_cover_",
    ["INV-374","P19","Q48","",""],
    {"model":"days of cover = stored units / use per day; BOTH ASSUMED; company-from-depot is the hedged default",
     "worst":"store=2, use=1 /day", "mid":"store=10, use=1 /day", "best":"store=30, use=0.5 /day",
     "flown_resupply_":"kept as a mode", "later_restock_":"kept as a mode"},
    round(days_cover(2,1),1), round(days_cover(10,1),1), round(days_cover(30,0.5),1),
    "days of cover (model, ASSUMED stock and use)",
    "Does not choose which fuel goes to which machine (that stays a test). Enclosure type and size stay test-chosen. 'Most likely' company-from-depot stays hedged. needs bench. No fire or hazmat code decision here (counsel only).")

# --- Q20 placement helper: C/M/P tier flag is not a measured score. ---
rec("sim_tier_placement_flag_",
    ["Q20","HSYLCTL1"],
    {"model":"placement is test-chosen by tier C<M<P presented Commercial, Military, Private; this is a bookkeeping flag",
     "values":"1=C, 2=M, 3=P as catalog tags, not performance"},
    1, 2, 3, "tier tag (C/M/P), not a measured figure",
    "Military stays general; sealed items named only. Syldrun as control layer (HSYLCTL1) may place and time work; no invented TB/s or utilization. Actual per-item placement is in Q20-TABLE-.md.")

OUT.mkdir(parents=True, exist_ok=True)
path = OUT / "SIM-RESULTS-.json"
path.write_text(json.dumps(results, indent=2), encoding="utf-8")
path.chmod(0o600)
print("wrote", path, "n_sims", len(results))
for r in results:
    print(r["sim"], r["worst"], r["mid"], r["best"], r["unit"][:40])
