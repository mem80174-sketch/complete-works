#!/usr/bin/env python3
""": reproduce the  Step 4 all-3-quantum combine item by item.
Executes the saved run_step4_all3_quantum.py unchanged except for its two output-path
constants (OUT_DIR / R), which are pointed at this folder so the original outputs are not overwritten.
Then saves per-item arrays and the reproduced aggregate JSON."""
import builtins, json, os, sys
import numpy as np
RUN = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-"
HERE = RUN + "/item-level-"
REP = HERE + "/reproduced-outputs"
os.makedirs(REP + "/step4", mode=0o700, exist_ok=True)
src = open(RUN + "/step4/run_step4_all3_quantum.py").read()
a = 'OUT_DIR = "/workspace/legal/09-new-ideas/run-step4-all3-quantum-"'
b = 'R = OUT_DIR + "/step4/"'
assert src.count(a) == 1 and src.count(b) == 1
src2 = src.replace(a, 'OUT_DIR = ' + repr(REP)).replace(b, 'R = OUT_DIR + "/step4/"')
g = {"__name__": "__main__", "__file__": RUN + "/step4/run_step4_all3_quantum.py"}
exec(compile(src2, "run_step4_all3_quantum.py[paths redirected]", "exec"), g)
# the fin35 prefix installs a write guard on builtins.open; restore the real open for our own writes
real_open = g["ns"].get("_open0", builtins.open)
builtins.open = real_open

ids = g["ids"]; ALL = g["ALL"]; n = g["n"]
with open(HERE + "/reproduced-arrays-ITEM-LEVEL-.npz", "wb") as _fh:
    np.savez(_fh, S=g["S"], S_OLD=g["S_OLD"], TW=g["TW"], neg=g["neg"], X=g["X"],
             ispub=g["ispub"], ispriv=g["ispriv"], okj=g["okj"])
meta = {
    "ids": ids,
    "desc": [x[1] for x in ALL],
    "origin": [str(x[2]) for x in ALL],
    "flag4": [bool(x[3]) if len(x) > 3 else None for x in ALL],
    "rows": sorted(int(r) for r in g["rows"]),
    "SEALROWS": sorted(g["SEALROWS"]),
    "TSROWS": sorted(g["TSROWS"]),
    "type_groups": g["type_groups"],
    "row_inc": g["row_inc"],
    "loader_msgs": [{"id": m["id"], "date": m.get("date", "")} for m in g["M"]],
}
with open(HERE + "/reproduced-meta-ITEM-LEVEL-.json", "w") as f:
    json.dump(meta, f)
# loader message texts (may contain private words): stored only in the private folder
PRIV = "/workspace/legal/trade-secrets-private/step4-item-level-"
os.makedirs(PRIV, mode=0o700, exist_ok=True); os.chmod(PRIV, 0o700)
with open(PRIV + "/loader-messages-PRIVATE-.json", "w") as f:
    json.dump([{"id": m["id"], "date": m.get("date", ""), "txt": m["txt"]} for m in g["M"]], f)
os.chmod(PRIV + "/loader-messages-PRIVATE-.json", 0o600)
for fn in ("reproduced-arrays-ITEM-LEVEL-.npz", "reproduced-meta-ITEM-LEVEL-.json"):
    os.chmod(HERE + "/" + fn, 0o600)
print("n", n, "msgs", len(g["M"]))
