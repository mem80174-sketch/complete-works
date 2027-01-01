"""Compare locked predictions against published measurements AFTER LOCK.txt is sealed."""
import json, csv, hashlib

work = "/workspace/legal/day-one-rebuild-2026-12-29/tests/t03-review-b"
raw_bytes = open(f"{work}/PREDICTIONS-LOCKED.json", "rb").read()
sha_now = hashlib.sha256(raw_bytes).hexdigest()
lock_txt = open(f"{work}/LOCK.txt").read()
assert sha_now in lock_txt, "LOCK.txt hash mismatch!"
P = json.loads(raw_bytes.decode("utf-8"))

# Published benchmark values with sources
benchmarks = [
    ("Raptor 3 SL Isp (s)", P["raptor3_class"]["Isp_SL_s"], 330.0, "SpaceX Raptor 3 release / Wikipedia (330 s SL)"),
    ("Raptor 3 Vac Isp (s, eps=80)", P["raptor3_class"]["Isp_vac_s"], 375.0, "SpaceX Raptor Vac published ~375-380 s (SL nozzle vac is 350 s)"),
    ("Raptor 3 SL exit diameter (m)", P["raptor3_class"]["De_SL_m"], 1.30, "SpaceX Raptor SL nozzle ~1.3 m"),
    ("Raptor 3 throat heat flux (MW/m2)", P["raptor3_class"]["q_throat_MW_m2"], 145.0, "Published high-pressure methalox throat flux range 120-170 MW/m2 (mid 145)"),
    ("RS-25 Vac Isp (s)", P["rs25_class"]["Isp_vac_s"], 452.3, "NASA / Aerojet Rocketdyne RS-25 fact sheet (452.3 s vac)"),
    ("RS-25 SL Isp (s)", P["rs25_class"]["Isp_SL_s"], 366.0, "NASA / Aerojet Rocketdyne RS-25 fact sheet (366 s SL)"),
    ("RS-25 exit diameter (m)", P["rs25_class"]["De_vac_m"], 2.40, "NASA RS-25 nozzle exit diameter 2.4 m"),
    ("Starship Block 3 LEO reusable payload (t)", P["starship_block3_leo_reusable_t"], 100.0, "SpaceX Starship Block 3 target (100 t reusable to LEO)"),
    ("Starship Mars refueled payload (t)", P["starship_mars_refueled_t"], 150.0, "SpaceX Starship Mars cargo target (100-150 t with orbital refuel)"),
    ("GE 7HA.03 combined-cycle LHV efficiency", P["ground_ccgt_lhv_efficiency"], 0.640, "GE Vernova 7HA.03 Fact Sheet (64.0% LHV combined cycle)"),
]

rows = []
for metric, pred, pub, src in benchmarks:
    err = pred - pub
    pct = 100.0 * err / pub
    rows.append({
        "metric": metric,
        "locked_prediction": pred,
        "published_value": pub,
        "miss_abs": round(err, 3),
        "miss_pct": round(pct, 2),
        "source": src,
    })

with open(f"{work}/PREDICTIONS-COMPARE.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print("VERIFIED LOCK SHA-256:", sha_now)
for r in rows:
    print(f"  {r['metric']:42s} pred={r['locked_prediction']:7} pub={r['published_value']:7} miss={r['miss_abs']:+7} ({r['miss_pct']:+6.2f}%)")
