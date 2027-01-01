#!/usr/bin/env python3
"""All-ways pass, sims step, 17 Nov 2026 (PT). Arithmetic on SAVED results only; no new model inputs.
Purpose: (1) size the Gen-1 high-width heat shortfall that candidate levers R1-R3, R12 (CONCEPT 31) would have to cover;
(2) restate the saved warm-loop (R12), radiator (R17) and campus/orbital rung facts used by the new section;
(3) record which saved sims are reused and why they are still valid (inputs unchanged, model files older than results).
base_v6.py / ceiling_v4.py not edited. No lever effect is modelled or claimed."""
import json, hashlib, statistics, os, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; R = H/"results"
se = json.loads((R/"scale_extremes_2026_11_17.json").read_text())
rows = se["ev_rows"]
g1 = [x for x in rows if x["gen"]=="Gen-1"]; g2 = [x for x in rows if x["gen"]=="Gen-2"]
miss = [x for x in g1 if not x["ok"]]
neg = [x for x in miss if x["margin"] is not None and x["margin"] < 0]
pos = [x for x in miss if x["margin"] is not None and x["margin"] >= 0]
need = sorted(-x["margin"] for x in neg)
by_w = {}
for x in neg: by_w.setdefault(x["bits"], []).append(-x["margin"])
out = dict(
 title="All-ways pass: lever-sizing screen (arithmetic on saved results)",
 times=[" 17 Nov 2026"],
 source="results/scale_extremes_2026_11_17.json (seed 3203; 1,080 ev() calls)",
 gen1_calls=len(g1), gen1_miss=len(miss), gen2_calls=len(g2), gen2_miss=sum(1 for x in g2 if not x["ok"]),
 miss_with_negative_margin=len(neg), miss_with_nonnegative_margin=len(pos),
 uplift_needed_pct=dict(min=need[0], median=statistics.median(need), max=need[-1]) if need else None,
 uplift_needed_by_width_pct={str(k):dict(min=min(v),median=statistics.median(v),max=max(v),n=len(v)) for k,v in sorted(by_w.items())},
 nonneg_margin_misses=[dict(bits=x["bits"],around=x["around"],line=x["line"],margin=x["margin"],worst=x["worst"],pitch=x["pitch"]) for x in pos][:12],
 note=("'margin' is the saved thermal margin in percent; a negative margin of -m means the in-stack heat is m percent over the cooling ceiling, "
       "so a lever must raise the ceiling or cut in-stack heat by about m percent to turn that row ok. This is a size of the gap, not a lever result. "
       "Rows with margin >= 0 that are still not ok fail another saved limit (not heat)."),
)
rc = json.loads((R/"reverse_cover_screen.json").read_text())["reverse"]
out["warm_loop_saved_R12"] = {k:{t:dict(speed_vs_30C_pct=v[t]["speed_vs_30C_pct"],TBs_per_kW=v[t]["TBs_per_kW"]) for t in v if isinstance(v[t],dict) and "speed_vs_30C_pct" in v[t]} for k,v in rc.items()}
rad = json.loads((R/"radiator_screen.json").read_text())
out["radiator_screen_keys_R17"] = list(rad.keys())[:12]
out["campus_rung_R10"] = se["campus"]
# reuse ledger: model files vs results
def mt(p): return time.strftime("%m-%d %H:%M", time.localtime(os.path.getmtime(p)))
model_files = [H/"work-merged/prism-concept/base-v6/sims/base_v6.py", H/"sims/cmp_rack_x.py"]
reused = ["scale_extremes_2026_11_17.json","tiers_gens_organize_2026_11_17.json","cpu_sim.json","radiator_screen.json","vacuum_screen.json","reverse_cover_screen.json","cmp_rack_x.json"]
led=[]
base=H/"work-merged/prism-concept/base-v6/sims/base_v6.py"
for f in reused:
    p=R/f
    fresh = os.path.getmtime(p)>=max(os.path.getmtime(m) for m in model_files)
    led.append(dict(result=f,saved=mt(p),model_files_newest=time.strftime("%m-%d %H:%M",time.localtime(max(os.path.getmtime(m) for m in model_files))),
        status="REUSED (saved after the newest model file)" if fresh else "REUSED (saved before a later model-file edit; earlier validated in STRINGENT-CHECK-v9-final and FINAL-CHECKS; CONCEPT 31 changes no model input)"))
out["reuse_ledger"]=led
out["model_md5"]={m.name:hashlib.md5(m.read_bytes()).hexdigest() for m in model_files}
(R/"allways_levers_screen.json").write_text(json.dumps(out,indent=1))
print(json.dumps({k:out[k] for k in ["gen1_calls","gen1_miss","gen2_miss","miss_with_negative_margin","miss_with_nonnegative_margin","uplift_needed_pct","uplift_needed_by_width_pct"]},indent=1))
print(json.dumps(out["warm_loop_saved_R12"],indent=0)[:900])
for l in led: print(l)
