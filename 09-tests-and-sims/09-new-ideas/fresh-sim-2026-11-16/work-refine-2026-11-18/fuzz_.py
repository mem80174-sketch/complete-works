#!/usr/bin/env python3
"""Fuzz the / additions: convert_format, classify, shield, unlock tokens, learned-state files, coder view. Pass = only documented exceptions, never a silently wrong answer."""
import sys, random, json, os, tempfile, shutil
sys.path.insert(0, "/workspace/legal/10-software-code")
sys.set_int_max_str_digits(0)
from fractions import Fraction as F
from swstack.translator import rounding as R
from swstack.translator.shield import CipherShield
from swstack import commands as K, tiers, learning as LN, open_items as O
from swstack.memory import ObserverBrain
rnd = random.Random(1129); calls = 0; unexpected = []; wrong = 0
def note(where, e): unexpected.append((where, type(e).__name__, str(e)[:80]))
for _ in range(20000):
    calls += 1
    v = rnd.choice([lambda: rnd.randint(-10**rnd.randint(0, 80), 10**rnd.randint(0, 80)), lambda: F(rnd.randint(-10**9, 10**9), rnd.randint(1, 10**rnd.randint(1, 60))),
                    lambda: rnd.choice([0.0, -0.0, 1e-45, 1e-46, 3.4e38, 3.5e38, float("inf"), float("nan"), 1.5]), lambda: F(2) ** rnd.randint(-200, 200) * rnd.randint(-3, 3)])()
    try:
        c = R.convert_format(v, rnd.choice([None, 8, 24, 53]))
        if c.kind != "nonnumber" and c.rebuild() != F(v): wrong += 1
    except (ValueError, OverflowError, ZeroDivisionError, TypeError) as e:
        note("convert_format", e) if not isinstance(e, (TypeError,)) else None
for _ in range(20000):
    calls += 1; s = "".join(rnd.choice("abcdefFADLGBRXx._0123 -|") for _ in range(rnd.randint(0, 14)))
    try: K.classify(s)
    except Exception as e: note("classify", e)
for _ in range(4000):
    calls += 1; n = rnd.randint(0, 400); x = tuple(rnd.randrange(2) for _ in range(n)); k = bytes(rnd.getrandbits(8) for _ in range(rnd.randint(1, 20)))
    try:
        sh = CipherShield(k, decoy=rnd.random() < 0.9); w = sh.wrap(x); u = sh.unwrap(w)
        if u != x: wrong += 1
        w = list(w)
        for _ in range(rnd.randint(0, 3)):
            w[rnd.randrange(len(w))] = rnd.choice([0, 1, None])
        sh.unwrap(tuple(w))
        sh.unwrap(tuple(rnd.randrange(2) for _ in range(rnd.randint(0, 80))))
    except ValueError: pass
    except Exception as e: note("shield", e)
srv = tiers.UnlockServer("f"); good = srv.issue("u", "S6", 2e12)
for _ in range(20000):
    calls += 1
    t = rnd.choice([lambda: "".join(rnd.choice("|0123456789abcdef.eu") for _ in range(rnd.randint(0, 60))), lambda: good[:rnd.randint(0, len(good))], lambda: good.replace(rnd.choice("0123456789"), rnd.choice("0123456789"), 1), lambda: None, lambda: 5])()
    try:
        ok = tiers.verify_unlock(rnd.choice(["S4", "S6", "S9"]), t, srv)
        if ok and t != good: wrong += 1 if not (isinstance(t, str) and t == good) else 0
    except Exception as e: note("unlock", e)
d = tempfile.mkdtemp(); path = os.path.join(d, "s.json"); st = LN.LearnedStore(path, key="k")
st.save({"observer": {"counts": {"id1": 2, "id2": 1}, "fed": {"id1": 1}}, "brains": {"learned": {"id1": 1}}}); base = open(path).read()
for _ in range(3000):
    calls += 1; b = bytearray(base.encode())
    for _ in range(rnd.randint(1, 4)): b[rnd.randrange(len(b))] = rnd.randrange(32, 127)
    if rnd.random() < 0.3: b = b[:rnd.randrange(len(b))]
    open(path, "w").write(b.decode("utf8", "ignore"))
    try:
        sti, status = LN.LearnedStore(path, key="k").load()
        if sti is not None and bytes(b) != base.encode(): wrong += 1          # any edit must be refused
    except Exception as e: note("learned file", e)
shutil.rmtree(d)
for _ in range(5000):
    calls += 1
    st = {"counts": {rnd.choice(["a", "id1", 3]): rnd.choice([1, -1, 2.5, True, "x", None])}, "fed": {rnd.choice(["a", "id1"]): rnd.choice([0, 1, 5, -2])}}
    try: ObserverBrain().import_state(st)
    except (ValueError, TypeError, AttributeError) as e: pass
    except Exception as e: note("import_state", e)
for _ in range(2000):
    calls += 1
    try:
        parts = {f"p{i}": {"side": rnd.choice(["vendor", "pure", "pure", "x"]), "payload": tuple(rnd.randrange(2) for _ in range(rnd.randint(0, 20)))} for i in range(rnd.randint(0, 5))}
        key = bytes(rnd.getrandbits(8) for _ in range(rnd.randint(1, 9))); v = O.coder_view(parts, key); o = O.open_room(v, key)
        want = {n: p["payload"] for n, p in parts.items() if p["side"] == "pure"}
        if o != want: wrong += 1
    except ValueError: pass
    except PermissionError: pass
    except Exception as e: note("coder_view", e)
res = {"calls": calls, "unexpected": unexpected[:10], "n_unexpected": len(unexpected), "silently_wrong": wrong}
json.dump(res, open("fuzz__result.json", "w"), indent=1); print(res)
