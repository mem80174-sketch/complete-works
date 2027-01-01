"""TOOL (piece 3). A command-line front end over the implemented pieces, for mid-level companies and products: tier/region access, running a test kit,
and running a program through the translator on the CPU stand-in with a fresh 2- or 3-key DMZ session.

Per the brief (sections 5, 6A) the tool belongs to S7 and up and is paid; payment is not enforced in this local build (prices stay open), the unlock is checked by `unlock` below.
CLOSED  by the definition (brief 8A item 3, 9:48 AM answer): the tool is 'for mid level companies and products'; it is the command-line way to use every piece below the translator: tier access, the kits, unlock check, learning runs and a translate demo.
"""
from __future__ import annotations
import argparse, json, random, sys
import numpy as np
from .. import tiers
from ..common import CASES
from ..kits import run_kit, summarize

def _tiers_cmd(a):
    for t in tiers.LADDER:
        print(f"{t.id:<4} {t.band:<7} {t.price:<5} {t.line:<10} {', '.join(t.pieces):<22} {t.region}")

def _access_cmd(a):
    r = tiers.access(a.tier, a.region, a.special_agreement, a.s4_free_abroad)
    print(json.dumps(r.__dict__))

def _kit_cmd(a):
    res = run_kit(a.tier, a.seed)
    if a.json:
        print(json.dumps([r.as_dict for r in res], default=str, indent=1))
    else:
        for r in res:
            print(f"{r.suite:<9} {r.case:<7} {'PASS' if r.passed else 'FAIL'}")
        s = summarize(res)
        print(f"{s['passed']}/{s['suites']} passed")
    return 0 if all(r.passed for r in res) else 1

def _translate_cmd(a):
    from ..fixtures import fixture_registry
    from ..translator.pipeline import Translator
    from ..translator.dmz import make_key
    rnd = random.Random(a.seed)
    reg = fixture_registry(a.list_size)
    keys = None
    if a.mode == "dmz":
        k1 = make_key("the", [rnd.randrange(256) for _ in range(8)])
        keys = [k1, make_key("vendor", [255 - t for t in k1.teeth])]
        if a.keys == 3:
            keys.append(make_key("check", [rnd.randrange(256) for _ in range(8)]))
    T = Translator(reg, code=a.code, mode=a.mode, keys=keys, check=a.check)
    prog = json.load(open(a.program)) if a.program else [{"op": "fixture.sum", "x": [0.1] * 10}, {"op": "far.sum", "x": [1e8, 1.0, -1e8, 1.0]}]
    out = []
    for step in prog:
        args = {k: (np.asarray(v, np.float32) if isinstance(v, list) else np.float32(v)) for k, v in step.items if k != "op"}
        o = T.run(step["op"], **args)
        v = o.value
        out.append(dict(op=o.op, id=o.instr_id, path=o.path, attempts=o.attempts, mode=o.mode,
                        vendor=float(getattr(v, "vendor", getattr(v, "rounded", 0.0))), his_difference_bits=getattr(v, "diff_bits", lambda: None),
                        his_exact=str(getattr(v, "exact", getattr(v, "wide_exact", "")))[:60]))
    print(json.dumps({"stand_in": "CPU numpy, not Nvidia hardware", "results": out}, indent=1))

def _unlock_cmd(a):
    """Check a tier unlock against a main-server stand-in (a dev server is built from --secret; real servers are not in this build)."""
    srv = tiers.UnlockServer(a.secret, up=not a.server_down)
    tok = a.token or srv.issue(a.user, a.grant or a.tier, a.expires)
    ok, why = srv.check(tok, a.tier, a.user)
    print(json.dumps({"tier": a.tier, "unlocked": ok, "why": why}))
    return 0 if ok else 1

def _learn_cmd(a):
    from ..learning import LearnedStore, learning_run
    st = LearnedStore(a.store, a.key)
    for k in range(a.runs):
        print(json.dumps(learning_run(st, a.case, a.seed + k)))

def main(argv=None):
    p = argparse.ArgumentParser(prog="swstack.tool", description="PRIVATE local build. CPU stand-ins only.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("tiers").set_defaults(fn=_tiers_cmd)
    q = sub.add_parser("access"); q.add_argument("--tier", required=True); q.add_argument("--region", default="US")
    q.add_argument("--special-agreement", action="store_true"); q.add_argument("--s4-free-abroad", action="store_true"); q.set_defaults(fn=_access_cmd)
    q = sub.add_parser("kit"); q.add_argument("--tier", default="S4"); q.add_argument("--seed", type=int, default=1); q.add_argument("--json", action="store_true"); q.set_defaults(fn=_kit_cmd)
    q = sub.add_parser("translate"); q.add_argument("--program"); q.add_argument("--mode", choices=("dmz", "direct"), default="dmz")
    q.add_argument("--keys", type=int, choices=(2, 3), default=2); q.add_argument("--code", default="binary"); q.add_argument("--check", default="domino")
    q.add_argument("--list-size", type=int, default=500); q.add_argument("--seed", type=int, default=1); q.set_defaults(fn=_translate_cmd)
    q = sub.add_parser("unlock"); q.add_argument("--tier", required=True); q.add_argument("--user", default="dev"); q.add_argument("--secret", required=True)
    q.add_argument("--token"); q.add_argument("--grant"); q.add_argument("--expires", type=float, default=4102444800.0); q.add_argument("--server-down", action="store_true"); q.set_defaults(fn=_unlock_cmd)
    q = sub.add_parser("learn"); q.add_argument("--store", required=True); q.add_argument("--runs", type=int, default=1); q.add_argument("--case", choices=("worst", "middle", "best"), default="worst")
    q.add_argument("--seed", type=int, default=1); q.add_argument("--key"); q.set_defaults(fn=_learn_cmd)
    a = p.parse_args(argv)
    return a.fn(a) or 0

if __name__ == "__main__":
    sys.exit(main)
