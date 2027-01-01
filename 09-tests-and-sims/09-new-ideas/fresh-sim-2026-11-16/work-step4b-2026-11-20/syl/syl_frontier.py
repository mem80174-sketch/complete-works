import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_sim as S, syl_search as SS
fr = json.load(open(os.path.join(HERE, "syl_search_6_8_12_16_24_48_96_192_400.json"))); fr["96.0"] = json.load(open(os.path.join(HERE, "syl_search_96.json")))["96.0"]
caps = sorted(float(k) for k in fr); out = {}; best = None
for cap in caps:
    d = fr[str(cap)]
    if best is None or d["J"] > best["J"]: best = d                                        # a config feasible at a lower budget stays feasible at a higher one
    c = dict(best["cfg"]); c["brains"] = tuple(c["brains"])
    out[cap] = dict(cfg=SS.cfgstr(c), tune_J=best["J"], test_legacy={k: S.evaluate(c, k, cap, "testL_") for k in S.D.CASES}, test_ext={k: S.evaluate(c, k, cap, "test_") for k in S.D.CASES})
json.dump({str(k): v for k, v in out.items()}, open(os.path.join(HERE, "SYL-FRONTIER.json"), "w"), indent=1, default=float)
for cap, v in out.items(): print(cap, round(v["tune_J"], 4), {k: (round(x["catch"], 3), round(x["fpr"], 3), round(x["units"], 1)) for k, x in v["test_legacy"].items()})
