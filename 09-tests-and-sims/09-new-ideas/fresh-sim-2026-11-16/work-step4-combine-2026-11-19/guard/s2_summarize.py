import json, os, collections, statistics as st
W = os.path.dirname(os.path.abspath(__file__)); d = json.load(open(W + "/ck/world_results.json"))
def agg(rows):
    out = {}
    for case in ("worst", "mid", "best", "stress"):
        rs = [r for r in rows if r["case"] == case]
        if not rs: continue
        f = lambda k: sum(r[k] * r["N"] for r in rs) / sum(r["N"] for r in rs)
        med = lambda k: (st.mean([r[k] for r in rs if r.get(k) is not None]) if any(r.get(k) is not None for r in rs) else None)
        pt = sum(r.get("pull_try", 0) * r["N"] for r in rs); po = sum(r.get("pull_ok", 0) * r["N"] for r in rs)
        out[case] = dict(escape=f("escape"), missed=f("missed"), caught=f("caught"), cap=f("cap"), esc_after_capture=f("esc_cap"), fc=(f("fc")), fpull=f("fpull"), ttd=med("ttd_med"), ttd_entry=med("ttde_med"), ttt=med("ttt_med"), cost=f("cost"), pre_act=f("pre_act"), seen=f("seen"), core_steps=f("core_steps"), fake_win=f("fake_win"), N=sum(r["N"] for r in rs), pull_ok_rate=(po / pt if pt else None))
    return out
S = dict(presets={k: dict(cfg=v["cfg"], **{"agg": agg(v["rows"])}) for k, v in d["presets"].items()}, fuzz={k: agg(v) if isinstance(v, list) else None for k, v in d["fuzz"].items()},
         factorial=[dict(cfg=x["cfg"], agg=agg(x["rows"])) for x in d["factorial"]], sweeps={})
for k, v in d["sweeps"].items():
    if isinstance(v, list): S["sweeps"][k] = [dict(value=x["value"], agg=agg(x["rows"])) for x in v]
json.dump(S, open(W + "/ck/world_summary.json", "w"), indent=1, default=str); os.chmod(W + "/ck/world_summary.json", 0o600)
def line(n, a): return f"{n[:75]:75s} " + " | ".join(f"{c}: esc {a[c]['escape']*100:.2f}% miss {a[c]['missed']*100:.1f}% fc {a[c]['fc']*100:.1f}%" for c in a)
for n, v in S["presets"].items(): print(line(n, v["agg"]))
print("--fuzz"); [print(line(n, v)) for n, v in S["fuzz"].items() if v]
print("--sweeps", list(S["sweeps"]))
