#!/usr/bin/env python3
"""STEP 4 carry-over options (all local, benign synthetic stand-ins; nothing real is attacked):
 F  falsify = 4th erase option ( 'falsified so bad it can't recover'; C10 'keep all for step 4'): a trapped threat is fed false results by a REAL oracle (true store with checksums, hash chain); 3 falsification classes x 5 attacker verification strategies measured by actually running the queries, then folded into the step-2 erase table (same columns, E0..E4 re-computed with the same seeds).
 I  the four interceptor kinds (block / absorb / bounce / scramble) built as real functions and measured SEPARATELY on streams made of real Syldrun text (benign) and synthetic attack stand-ins, with a real feature detector at 3 operating points, plus stacks.
Labels: (A) = assumption-driven value."""
import os, sys, json, time, math, random, hashlib, hmac, secrets, statistics, collections, glob
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W); os.makedirs(W + "/ck", exist_ok=True)
S2 = os.path.dirname(W) + "/work-step2-security-2026-11-19"
# ------------------------------------------------------------------ F: falsify
def make_store(n=400, seed=1):
    r = random.Random(seed); vals = {i: r.randbytes(16) for i in range(n)}
    chain = [hashlib.sha256(b"genesis").digest()]
    for i in range(n): chain.append(hashlib.sha256(chain[-1] + vals[i]).digest())
    return vals, chain
KEY = secrets.token_bytes(16)
def true_answer(vals, chain, i): return vals[i] + hashlib.sha256(vals[i]).digest()[:4] + chain[i + 1][:4]          # value | checksum | chain link
def fake_answer(kind, vals, chain, i, fake_cache, rr):
    t = true_answer(vals, chain, i)
    if kind == "garbage": return rr.randbytes(24)
    if kind == "near-true":
        b = bytearray(t); b[rr.randrange(16)] ^= 1 << rr.randrange(8); return bytes(b)                                 # true checksum/link kept -> a one-bit-off value
    if kind == "random-each-time":
        v = rr.randbytes(16); return v + hashlib.sha256(v).digest()[:4] + rr.randbytes(4)
    if kind == "consistent-fake":                                                                                       # a keyed fake world: same question -> same fake answer; checksum and chain rebuilt over the fake values
        if i not in fake_cache:
            v = hmac.new(KEY, b"v%d" % i, "sha256").digest()[:16]; prev = fake_cache.get("link", hashlib.sha256(b"genesis").digest())
            fake_cache[i] = v
        v = fake_cache[i]; link = hashlib.sha256(b"fk" + KEY + b"%d" % i).digest()[:4]; return v + hashlib.sha256(v).digest()[:4] + link
STRAT = ["none (believes it)", "format only", "checksum", "checksum + ask twice", "checksum + twice + known-truth k=30%"]
def attacker_detects(strat, kind, vals, chain, qs, fake_cache, rr, k_known=0.3):
    known = {i for i in range(len(vals)) if rr.random() < k_known}
    first = {}
    for i in qs:
        a = fake_answer(kind, vals, chain, i, fake_cache, rr); first[i] = a
        if strat == "none (believes it)": continue
        if len(a) != 24: return True
        if strat == "format only": continue
        v, c = a[:16], a[16:20]
        if hashlib.sha256(v).digest()[:4] != c: return True
        if strat == "checksum": continue
        a2 = fake_answer(kind, vals, chain, i, fake_cache, rr)
        if a2 != a: return True
        if strat == "checksum + ask twice": continue
        if i in known and a != true_answer(vals, chain, i): return True
    return False
def falsify_measure(trials=600):
    vals, chain = make_store(); rr = random.Random(9); out = {}
    for kind in ("garbage", "near-true", "random-each-time", "consistent-fake"):
        for strat in STRAT:
            for nq in (3, 10, 30):
                det = 0
                for _ in range(trials):
                    qs = rr.sample(range(len(vals)), nq); det += attacker_detects(strat, kind, vals, chain, qs, {}, rr)
                out[f"{kind} | {strat} | {nq} queries"] = det / trials
    return out
def erase_table_with_falsify(fm, N=6000, seed=4):
    """same trap-trait model and same seeds as step 2's erase_sim (E0..E4 reproduced), plus E5a-c / E6. A smart attacker who spots the fake reacts like a touched trap: an escape burst (A: same size as a touch trigger)."""
    rng = random.Random(seed); rows = []
    CASE = {"worst": dict(trap=.30, repair=.35, deadman=.25, fc=.03, strat="checksum + twice + known-truth k=30%", nq=30), "mid": dict(trap=.15, repair=.15, deadman=.10, fc=.01, strat="checksum + ask twice", nq=10), "best": dict(trap=.05, repair=.03, deadman=.02, fc=.002, strat="format only", nq=3)}
    OPT = {"E0 keep trapped, no touch": dict(touch=0, destroy=0.0, learn=1.0), "E1 freeze + snapshot, then quarantine": dict(touch=0, destroy=0.0, learn=1.0), "E2 scramble (randomise its working state)": dict(touch=1, destroy=.85, learn=.3),
           "E3 erase": dict(touch=1, destroy=.95, learn=.05), "E4 overwrite (write over it)": dict(touch=2, destroy=.97, learn=.0)}
    for k in ("garbage", "near-true", "consistent-fake"): OPT[f"E5 falsify ({k})"] = dict(touch=0, destroy=0.0, learn=1.0, fal=k)
    OPT["E6 freeze + snapshot, then falsify (consistent-fake)"] = dict(touch=0, destroy=0.0, learn=1.0, fal="consistent-fake", snap=True)
    for case, c in CASE.items():
        for nm, o in OPT.items():
            res = dict(done=0, trig=0, residual=0, learned=0.0, escape_attempts=0, fooled=0, wasted=0.0)
            fk = o.get("fal"); pdet = fm[f"{fk} | {c['strat']} | {c['nq']} queries"] if fk else 0.0
            for _ in range(N):
                trap = rng.random() < c["trap"]; rep = rng.random() < c["repair"]; dm = rng.random() < c["deadman"]; trig = 0
                if o["touch"] and trap and rng.random() < (0.6 if o["touch"] == 1 else 0.9): trig += 1; res["escape_attempts"] += 8
                if o["touch"] and dm and rng.random() < .5: trig += 1; res["escape_attempts"] += 5
                if fk:
                    if rng.random() < pdet:
                        if trap or dm: trig += 1; res["escape_attempts"] += 8 if trap else 5          # it noticed the fake: acts like a touched trap (A)
                    else: res["fooled"] += 1; res["wasted"] += rng.randint(10, 60)                    # (A) its work steps burned on a fake world
                res["trig"] += trig > 0
                gone = rng.random() < o["destroy"]
                if gone and rep and rng.random() < (0.5 if o["touch"] == 1 else 0.3): gone = False
                res["residual"] += (not gone) and o["touch"] > 0; res["learned"] += o["learn"] * (0.6 + 0.4 * (1 - pdet) if fk else 1); res["done"] += gone
            if fk: harm = c["fc"] * (0.15 if o.get("snap") else 1.0)       # good item wrongly held and fed false results: unrecoverable unless a snapshot was kept and reviewed (A: 15% residual harm)
            else: harm = c["fc"] * (o["destroy"] if o["touch"] else 0)
            rows.append(dict(case=case, option=nm, trap_fired=res["trig"] / N, residual_after=res["residual"] / N, destroyed=res["done"] / N, learning_kept=res["learned"] / N, esc_attempts_per=res["escape_attempts"] / N,
                             collateral_per_good_capture=harm, attacker_fooled=res["fooled"] / N, attacker_detects_fake=pdet, attacker_steps_wasted=res["wasted"] / N))
    return rows
# ------------------------------------------------------------------ I: the four interceptors
def real_benign(nmax=6000):
    lines = []; seen = set()
    pats = [os.path.dirname(W) + "/work-loop2-2026-11-19/*.py", S2 + "/s2_*.py", os.path.dirname(W) + "/*.md"]
    for p in pats:
        for f in sorted(glob.glob(p)):
            try: txt = open(f, errors="ignore").read().splitlines()
            except Exception: continue
            for l in txt:
                l = l.strip()
                if 8 <= len(l) <= 160 and l not in seen: seen.add(l); lines.append(l)
    random.Random(3).shuffle(lines); return lines[:nmax]
def ent(s):
    c = collections.Counter(s); n = len(s); return -sum(v / n * math.log2(v / n) for v in c.values())
class Detector:
    """char-bigram language model of REAL benign Syldrun text (nll per char) + length + unseen-word share + non-printable share; score = largest one-sided z over the features (A: simple stand-in detector)"""
    def __init__(s, allb):
        h = len(allb) // 2; lm_part, cal = allb[:h], allb[h:]                       # LM and calibration use DIFFERENT real lines
        s.bi = collections.Counter(); s.uni = collections.Counter()
        for l in lm_part:
            l = "^" + l
            for x, y in zip(l, l[1:]): s.bi[(x, y)] += 1; s.uni[x] += 1
        s.V = 128; s.vocab = collections.Counter(w for l in lm_part for w in l.split()); s.stats = {}
        F = [s.feats(l) for l in cal]
        for j in range(len(F[0])): col = [f[j] for f in F]; s.stats[j] = (statistics.mean(col), statistics.pstdev(col) + 1e-6)
        s.bscores = sorted(s.score(l) for l in cal)
    def feats(s, l):
        t = "^" + l; nll = -sum(math.log((s.bi.get((x, y), 0) + 0.1) / (s.uni.get(x, 0) + 0.1 * s.V)) for x, y in zip(t, t[1:])) / max(len(l), 1)
        toks = l.split() or [l]; unseen = sum(1 for w in toks if s.vocab.get(w, 0) == 0) / len(toks); npr = sum(1 for ch in l if not (32 <= ord(ch) < 127)) / max(len(l), 1)
        return [nll, math.log(len(l) + 1), unseen, npr]
    def score(s, l): return max((x - s.stats[j][0]) / s.stats[j][1] for j, x in enumerate(s.feats(l)))
    def thr(s, fpr): return s.bscores[min(len(s.bscores) - 1, int(len(s.bscores) * (1 - fpr)))]
def attacks(benign, n, rr, mimic=1/7):
    mk = {}
    mk["oversize"] = lambda: "A" * rr.randint(600, 4000)
    mk["high-entropy blob"] = lambda: "".join(chr(rr.randrange(33, 127)) for _ in range(rr.randint(60, 300)))
    mk["format/shell-like"] = lambda: rr.choice(benign)[:30] + "%s%n;|`$(x)`" * rr.randint(1, 4)
    mk["path-traversal-like"] = lambda: "../" * rr.randint(3, 12) + rr.choice(["etc/x", "home/y", "tmp/z"])
    mk["encoded payload"] = lambda: __import__("base64").b64encode(rr.randbytes(rr.randint(40, 200))).decode()
    pool = [rr.choice(benign) for _ in range(4)]; mk["flood (repeat)"] = lambda: rr.choice(pool)
    mk["mimic (benign + 1 edit)"] = lambda: (lambda l: l[:len(l) // 2] + rr.choice(["%n", "..", ";", "`", "\\x00"]) + l[len(l) // 2:])(rr.choice(benign))
    kinds = list(mk); other = [k for k in kinds if not k.startswith('mimic')]; out = [('mimic (benign + 1 edit)', mk['mimic (benign + 1 edit)']()) for _ in range(int(n * mimic))]
    per = (n - len(out)) // len(other)
    for k in other: out += [(k, mk[k]()) for _ in range(per)]
    return out
NEED = {"oversize": .3, "high-entropy blob": .9, "format/shell-like": .9, "path-traversal-like": .9, "encoded payload": .9, "flood (repeat)": 0.0, "mimic (benign + 1 edit)": .6}      # (A) share of attacks that need the exact bytes (so scramble defeats them)
def blk(item, st): st["lost"] += 1; return None
def absb(item, st, cap=2000):
    if len(st["sink"]) < cap: st["sink"].append(item); return None
    st["spill"] += 1; return item                                              # sink full: spills through
def bnc(item, st): st["returned"] += 1; st["bytes_out"] += len(item); return None
def scr(item, st, rr=random.Random(5)):
    b = bytearray(item.encode(errors="ignore"))
    for _ in range(max(1, len(b) // 8)): 
        if b: b[rr.randrange(len(b))] = rr.randrange(33, 127)
    return b.decode(errors="ignore")
KIND = {"block": blk, "absorb": absb, "bounce": bnc, "scramble": scr}
def run_kind(kinds, det, thrs, benign_test, atk, spoof, rr):
    """kinds: list of interceptor names; thrs: score thresholds (item goes to kinds[0] if score>=thrs[0]; with a stack, a higher threshold sends it to kinds[1])"""
    st = dict(sink=[], spill=0, returned=0, lost=0, bytes_out=0); res = dict(atk_pass=0, atk_n=0, ben_damaged=0, ben_recoverable=0, ben_n=len(benign_test), flood_fill=0)
    t0 = time.perf_counter()
    import collections as _c; win = _c.deque(maxlen=200); cnt = _c.Counter()
    def go(item):
        s = det.score(item); tier = None
        if len(win) == win.maxlen: cnt[win[0]] -= 1
        win.append(item); cnt[item] += 1
        if cnt[item] >= 5: s += 1e6                                           # rate / repeat feature: the same item 5x in the last 200 is a flood
        for i, t in enumerate(thrs):
            if s >= t: tier = i
        if tier is None: return item, False, None
        return KIND[kinds[tier]](item, st), True, kinds[tier]
    for item in benign_test:
        out, hit, k = go(item)
        if hit:
            if k == "bounce": res["ben_recoverable"] += 1          # the real sender gets it back and can retry
            elif k == "scramble" and out != item: res["ben_damaged"] += 1
            elif k in ("block", "absorb"): res["ben_damaged"] += 1
    byk = collections.defaultdict(lambda: [0, 0])
    for kind, item in atk:
        res["atk_n"] += 1; byk[kind][1] += 1; out, hit, k = go(item)
        if out is None:
            if hit and k == "bounce" and rr.random() < spoof: byk[kind][0] += 1; res["atk_pass"] += 1       # bounced to a spoofed source: attack not stopped, a third party is hit
            continue
        if hit and out != item:                                           # scrambled: passes the exact-bytes test only if the attack did not need exact bytes
            if rr.random() >= NEED[kind]: byk[kind][0] += 1; res["atk_pass"] += 1
            continue
        byk[kind][0] += 1; res["atk_pass"] += 1
    res["seconds"] = time.perf_counter() - t0; res["bounce_bytes_per_attack_item"] = st["bytes_out"] / max(1, res["atk_n"]); res["sink_used"] = len(st["sink"]); res["spill"] = st["spill"]
    res["atk_pass_rate"] = res["atk_pass"] / res["atk_n"]; res["ben_damaged_rate"] = res["ben_damaged"] / res["ben_n"]; res["ben_recovered_rate"] = res["ben_recoverable"] / res["ben_n"]
    res["pass_by_attack"] = {k: v[0] / v[1] for k, v in byk.items()}; res["us_per_item"] = res["seconds"] / (res["ben_n"] + res["atk_n"]) * 1e6
    return res
def interceptors():
    benign = real_benign(); half = len(benign) // 2; train, test = benign[:half], benign[half:half + 1500]; det = Detector(train); rr = random.Random(21); out = {}
    out["data"] = dict(real_benign_lines=len(benign), train=len(train), test=len(test), attack_kinds=["oversize", "high-entropy blob", "format/shell-like", "path-traversal-like", "encoded payload", "flood (repeat)", "mimic (benign + 1 edit)"], note="attacker case = mimic share + spoofed-source share; operating point = false-positive target of the detector")
    cells = []
    CASE = {"worst": dict(spoof=.5, mimic=.40), "mid": dict(spoof=.2, mimic=.20), "best": dict(spoof=.0, mimic=.07)}
    for case, c in CASE.items():
        atk = attacks(train, 1400, rr, c["mimic"]); rr.shuffle(atk)
        for fpr in (0.05, 0.01, 0.001):
            th = det.thr(fpr); th2 = det.thr(min(.3, fpr * 6)); thmid = det.thr(fpr * 2); thhi = det.thr(fpr / 2)
            for kd in ("none", "block", "absorb", "bounce", "scramble"):
                r = run_kind([kd] if kd != "none" else ["block"], det, [th if kd != "none" else 1e9], test, atk, c["spoof"], rr); r.update(case=case, stack=kd, fpr_target=fpr); cells.append(r)
            for name, ks in (("bounce (soft, low thr) then block (high thr)", ["bounce", "block"]), ("scramble (soft) then absorb (hard)", ["scramble", "absorb"]), ("scramble then block", ["scramble", "block"]), ("absorb (soft) then block (hard)", ["absorb", "block"]), ("all four: scramble<bounce<absorb<block", ["scramble", "bounce", "absorb", "block"])):
                thrs = [th2, th] if len(ks) == 2 else [th2, thmid, th, thhi]
                r = run_kind(ks, det, thrs, test, atk, c["spoof"], rr); r.update(case=case, stack=name, fpr_target=fpr); cells.append(r)
    out["cells"] = cells; return out
if __name__ == "__main__":
    t0 = time.time(); out = {}
    out["falsify_oracle"] = fm = falsify_measure(); print("PROGRESS falsify oracle", round(time.time() - t0, 1), flush=True)
    out["erase_table"] = erase_table_with_falsify(fm); print("PROGRESS erase table", flush=True)
    out["interceptors"] = interceptors(); print("PROGRESS interceptors", round(time.time() - t0, 1), flush=True)
    json.dump(out, open(W + "/ck/options4_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/options4_results.json", 0o600)
