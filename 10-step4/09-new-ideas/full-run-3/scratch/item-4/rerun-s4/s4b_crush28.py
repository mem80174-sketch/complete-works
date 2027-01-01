#!/usr/bin/env python3
""" 'How to crush the 2.8?' -- optical lanes x rate x WDM needed to beat HBM4 (PUBLIC >2.8 TB/s per stack).
Model values (A). PUBLIC baselines marked. Bandwidth comes from lanes x rate; TwinPath shortens flight time only."""
import json, math, os
W = os.path.dirname(os.path.abspath(__file__)); CS = ["worst", "mid", "best"]
HBM4_TBps = 2.8  # PUBLIC (Micron: 2048 pins x >11 Gb/s)
C = {  # per case assumptions
 "worst": dict(target_x=1.10, rate=32,  lam=8,  overhead=1.12, derate=0.90, write_frac=0.5, shore=0.9, pJ=5.0, ring_mW=5.0, loss_dB=dict(laser_couple=2.0, mod=5.0, wg=2.0, mux=2.0, rx_couple=2.0, margin=3.0), laser_dBm=10.0, sens_dBm=-10.0),
 "mid":   dict(target_x=1.25, rate=64,  lam=16, overhead=1.08, derate=0.95, write_frac=0.5, shore=1.5, pJ=2.0, ring_mW=2.0, loss_dB=dict(laser_couple=1.5, mod=4.0, wg=1.0, mux=1.5, rx_couple=1.5, margin=3.0), laser_dBm=10.0, sens_dBm=-9.0),
 "best":  dict(target_x=2.00, rate=128, lam=32, overhead=1.06, derate=0.98, write_frac=0.5, shore=3.0, pJ=0.6, ring_mW=1.0, loss_dB=dict(laser_couple=1.0, mod=3.5, wg=0.5, mux=1.0, rx_couple=1.0, margin=2.0), laser_dBm=10.0, sens_dBm=-7.0),
}
def run():
    out = {}
    for cs, a in C.items():
        tgt_TBps = HBM4_TBps * a["target_x"]
        read_Tbps = tgt_TBps * 8 * a["overhead"] / a["derate"]  # full target in the read direction (HBM bus can go all one way)
        write_Tbps = read_Tbps * a["write_frac"]
        tot = read_Tbps + write_Tbps
        lanes = math.ceil(tot * 1000 / a["rate"])
        guides = math.ceil(lanes / a["lam"])
        shore_mm = read_Tbps / a["shore"]  # mm of edge, per direction (read side)
        loss = sum(a["loss_dB"].values()); rx = a["laser_dBm"] - loss
        power_W = tot * 1e12 * a["pJ"] * 1e-12 + lanes * a["ring_mW"] / 1000
        out[cs] = dict(target_TBps=round(tgt_TBps, 2), read_Tbps=round(read_Tbps, 1), write_Tbps=round(write_Tbps, 1), lane_rate_Gbps=a["rate"], wdm_lambdas=a["lam"],
                       total_lambda_lanes=lanes, read_lanes=math.ceil(read_Tbps*1000/a["rate"]), waveguides_or_fibres=guides, shoreline_mm_read=round(shore_mm, 1),
                       link_loss_dB=loss, rx_dBm=round(rx, 1), sens_dBm=a["sens_dBm"], link_closes=rx >= a["sens_dBm"], margin_dB=round(rx - a["sens_dBm"], 1),
                       pJ_per_bit=a["pJ"], ring_tuning_W=round(lanes*a["ring_mW"]/1000, 2), power_W=round(power_W, 1),
                       hbm4_edge_mm_ref="~10-12 mm per die edge (PUBLIC-class HBM die size)")
    ref = dict(PUBLIC_HBM4="2.8 TB/s = 22.4 Tb/s per stack, 2048 pins x >11 Gb/s (Micron)",
               PUBLIC_Intel_OCI_gen1="8 fibre pairs x 8 lambdas x 32 Gb/s NRZ = 2 Tb/s per direction, ~5 pJ/b (2024)",
               PUBLIC_Ayar_TeraPHY_gen3="8 ports x 16 lambdas x 32 Gb/s = 4 Tb/s per direction (OFC / Hot Chips 2025)",
               PUBLIC_Intel_roadmap="8 fibres x 16 lambdas x 128 Gb/s, ~1.5 Tb/s/mm/direction, 3 pJ/b target",
               PUBLIC_silicon_ring_drift="~0.07-0.1 nm/K resonance drift -> active heater tuning per ring")
    return dict(cases=out, ref=ref)
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("every case target exceeds 2.8 TB/s", all(v["target_TBps"] > 2.8 for v in o["cases"].values()))
    t("lanes x rate covers read+write", all(v["total_lambda_lanes"]*v["lane_rate_Gbps"]/1000 >= v["read_Tbps"]+v["write_Tbps"] - 1e-6 for v in o["cases"].values()))
    t("worst/mid/best present", set(o["cases"]) == set(CS))
    t("mid power above 50 W flagged (honest)", o["cases"]["mid"]["power_W"] > 50)
    return T
if __name__ == "__main__":
    o = run(); T = tests(o)
    json.dump(dict(res=o, tests=T), open(os.path.join(W, "ck", "crush28_main.json"), "w"), indent=1)
    print(f"tests {sum(ok for _,ok in T)}/{len(T)}"); print(json.dumps(o["cases"], indent=1))
