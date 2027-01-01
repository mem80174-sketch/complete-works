#!/usr/bin/env python3
"""Step-4b Syldrun catch-rate loop, part 1: data, brains, stream features. DEFENSIVE + BENIGN ONLY: every 'attack' is an inert synthetic string; nothing is executed.
Real benign text = real lines of the own repo files (as in s4_options.real_benign). Splits never overlap (asserted: never cheat)."""
import os, sys, math, random, collections, unicodedata, re, base64, urllib.parse, pickle, time
import numpy as np
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, W)
import s4_options as O
FAMS_LEGACY = ["oversize", "high-entropy blob", "format/shell-like", "path-traversal-like", "encoded payload", "flood (repeat)", "mimic (benign + 1 edit)"]
FAMS_NEW = ["mimic (in-vocab splice)", "split payload (3 fragments)", "delayed trigger (silent, benign-looking)", "homoglyph + zero-width injection", "encoded shell (b64/hex/pct/braille)"]
FAMS = FAMS_LEGACY + FAMS_NEW
PAY = "%n;`$(x)|.."                      # inert marker characters only
CONF = {"a": "а", "e": "е", "o": "о", "p": "р", "c": "с"}
def split_data():
    b = O.real_benign(); S = dict(lm=b[:3000], fit=b[3000:3900], cal=b[3900:4950], test=b[4950:6000])
    sets = [set(v) for v in S.values()]
    for i in range(4):
        for j in range(i + 1, 4): assert not (sets[i] & sets[j]), "benign split overlap"
    return S
CASES = dict(worst=dict(mim=.40, q=.60, aware=.70, maze_aware=.30, bypass=1.0, load=.80, f_fail=.05, atk_delay_share=.25),
             mid=dict(mim=.20, q=.35, aware=.50, maze_aware=.15, bypass=.6, load=.60, f_fail=.02, atk_delay_share=.15),
             best=dict(mim=.07, q=.15, aware=.30, maze_aware=.05, bypass=.3, load=.40, f_fail=.005, atk_delay_share=.08))
def make_attacks(benign, n, rr, mim, ext):
    """legacy: O.attacks (7 families). ext: 11 families, mimic share fixed, the rest equal. Returns list of groups; each group = list of (fam, text, src_local, tact, upd)"""
    if not ext:
        return [[(k, t, rr.randrange(20), 0, False)] for k, t in O.attacks(benign, n, rr, mim)]
    out = []; nm = int(n * mim); others = [f for f in FAMS if not f.startswith("mimic")]; per = (n - nm) // len(others)
    def mk(fam):
        if fam == "mimic (benign + 1 edit)": l = rr.choice(benign); return [(fam, l[:len(l) // 2] + rr.choice(["%n", "..", ";", "`", "\\x00"]) + l[len(l) // 2:], rr.randrange(20), 0, False)]
        if fam == "mimic (in-vocab splice)":
            a, b2 = rr.choice(benign), rr.choice(benign); return [(fam, a[:len(a) // 2] + b2[len(b2) // 2:], rr.randrange(20), 0, False)]
        if fam == "oversize": return [(fam, "A" * rr.randint(600, 4000), rr.randrange(20), 0, False)]
        if fam == "high-entropy blob": return [(fam, "".join(chr(rr.randrange(33, 127)) for _ in range(rr.randint(60, 300))), rr.randrange(20), 0, False)]
        if fam == "format/shell-like": return [(fam, rr.choice(benign)[:30] + "%s%n;|`$(x)`" * rr.randint(1, 4), rr.randrange(20), 0, False)]
        if fam == "path-traversal-like": return [(fam, "../" * rr.randint(3, 12) + rr.choice(["etc/x", "home/y", "tmp/z"]), rr.randrange(20), 0, False)]
        if fam == "encoded payload": return [(fam, base64.b64encode(rr.randbytes(rr.randint(40, 200))).decode(), rr.randrange(20), 0, False)]
        if fam == "flood (repeat)": return [(fam, rr.choice(POOL), rr.randrange(20), 0, False)]
        if fam == "split payload (3 fragments)":
            s = rr.randrange(20); parts = [";", "|`", "$(x)"]; rr.shuffle(parts); return [(fam, rr.choice(benign) + " " + p, s, 0, False) for p in parts]
        if fam == "delayed trigger (silent, benign-looking)": return [(fam, rr.choice(benign), rr.randrange(20), rr.choice([5, 10, 20, 40, 60, 90, 120]), rr.random() < .5)]
        if fam == "homoglyph + zero-width injection":
            l = rr.choice(benign); l = "".join(CONF[c] if c in CONF and rr.random() < .5 else c for c in l); i = len(l) // 2; return [(fam, l[:i] + "\u200b" + rr.choice(["；", "｜", "`"]) + l[i:], rr.randrange(20), 0, False)]
        if fam == "encoded shell (b64/hex/pct/braille)":
            raw = rr.choice(benign)[:20] + "%s%n;|`$(x)`"; m = rr.randrange(4)
            t = [base64.b64encode(raw.encode()).decode(), raw.encode().hex(), urllib.parse.quote(raw, safe=""), "".join(chr(0x2800 + ord(c)) if ord(c) < 128 else c for c in raw)][m]
            return [(fam, t, rr.randrange(20), 0, False)]
    POOL = [rr.choice(benign) for _ in range(4)]
    for i in range(nm): out.append(mk("mimic (benign + 1 edit)" if i % 2 == 0 else "mimic (in-vocab splice)"))
    for f in others:
        for _ in range(per): out.append(mk(f))
    return out
def canon(l):
    t = unicodedata.normalize("NFKC", l); t = re.sub("[\u200b-\u200f\u2060\ufeff]", "", t); t = "".join(CONF2.get(c, c) for c in t)
    if re.search(r"%[0-9a-fA-F]{2}", t): t = urllib.parse.unquote(t)
    s = t.strip()
    try:
        if re.fullmatch(r"[A-Za-z0-9+/=]{16,}", s) and len(s) % 4 == 0: t = base64.b64decode(s).decode("latin-1")
        elif re.fullmatch(r"(?:[0-9a-fA-F]{2}){8,}", s): t = bytes.fromhex(s).decode("latin-1")
    except Exception: pass
    t = "".join(chr(ord(c) - 0x2800) if 0x2800 <= ord(c) < 0x2880 and 32 <= ord(c) - 0x2800 < 127 else c for c in t)
    return t
CONF2 = {v: k for k, v in CONF.items()}
class Brains:
    def __init__(s, S):
        lm = S["lm"]; s.det = O.Detector(lm); h1 = lm[:1500]; s.voc = collections.Counter(w for l in h1 for w in l.split())
        s.tri = collections.Counter(); s.bi2 = collections.Counter()
        for l in lm:
            t = "^^" + l
            for i in range(2, len(t)): s.tri[t[i - 2:i + 1]] += 1; s.bi2[t[i - 2:i]] += 1
        r = random.Random(11); sub = [l for l in lm if r.random() < .6]; s.wu = collections.Counter(); s.wb = collections.Counter(); s.WN = 0
        for l in sub:
            ws = ["^"] + l.split()
            for a, b_ in zip(ws, ws[1:]): s.wb[(a, b_)] += 1; s.wu[a] += 1
            s.WN += len(ws)
        s.tm = []
        for k in range(5):
            r = random.Random(21 + k); idx = [i for i in range(len(lm)) if r.random() < .4]; ins = set(idx); bi = collections.Counter(); un = collections.Counter()
            for i in idx:
                t = "^" + lm[i]
                for x, y in zip(t, t[1:]): bi[(x, y)] += 1; un[x] += 1
            oob = [lm[i] for i in range(len(lm)) if i not in ins][:300]; m = dict(bi=bi, un=un); v = [s._nll(m, l) for l in oob]; m["mu"] = float(np.mean(v)); m["sd"] = float(np.std(v)) + 1e-6; s.tm.append(m)
    @staticmethod
    def _nll(m, l):
        t = "^" + l; return -sum(math.log((m["bi"].get((x, y), 0) + .1) / (m["un"].get(x, 0) + 12.8)) for x, y in zip(t, t[1:])) / max(len(l), 1)
    def main(s, l): return s.det.score(l)
    def ent(s, l): c = collections.Counter(l); n = max(len(l), 1); return -sum(v / n * math.log2(v / n) for v in c.values()) + .5 * math.log(len(l) + 1)
    def tok(s, l): toks = l.split() or [l]; return sum(1 for w in toks if s.voc.get(w, 0) == 0) / len(toks) + 3 * sum(ch in "%\\$;|&<>`.." for ch in l) / max(len(l), 1)
    def loc(s, l):
        t = "^^" + l; v = np.array([-math.log((s.tri.get(t[i - 2:i + 1], 0) + .05) / (s.bi2.get(t[i - 2:i], 0) + 5.0)) for i in range(2, len(t))])
        if len(v) <= 6: return float(v.mean()) if len(v) else 0.0
        c = np.cumsum(np.concatenate([[0], v])); return float(((c[6:] - c[:-6]) / 6).max())
    def word(s, l):
        ws = ["^"] + (l.split() or [l]); tot = 0
        for a, b_ in zip(ws, ws[1:]):
            pu = (s.wu.get(b_, 0) + .01) / (s.WN + 1); tot += -math.log((s.wb.get((a, b_), 0) + pu) / (s.wu.get(a, 0) + 1))
        return tot / max(len(ws) - 1, 1)
    def temp(s, l): return max((s._nll(m, l) - m["mu"]) / m["sd"] for m in s.tm)
    def six(s, l): return [s.main(l), s.ent(l), s.tok(l), s.loc(l), s.word(l), s.temp(l)]
class Observer:
    def __init__(s, init):
        s.bi = collections.Counter(); s.un = collections.Counter(); s.add(init[:300]); v = [s.nll(l) for l in init[300:500]]; s.n = len(v); s.m = float(np.mean(v)); s.M2 = float(np.var(v)) * s.n
    def add(s, ls):
        for l in ls:
            t = "^" + l
            for x, y in zip(t, t[1:]): s.bi[(x, y)] += 1; s.un[x] += 1
    def nll(s, l): t = "^" + l; return -sum(math.log((s.bi.get((x, y), 0) + .1) / (s.un.get(x, 0) + 12.8)) for x, y in zip(t, t[1:])) / max(len(l), 1)
    def step(s, l, accept_z):
        v = s.nll(l); sd = math.sqrt(s.M2 / max(s.n, 1)) + 1e-3; z = (v - s.m) / sd
        if accept_z < 1.5:                                   # learn only from items the front brain accepted (never from flagged ones)
            s.add([l]); s.n += 1; d = v - s.m; s.m += d / s.n; s.M2 += d * (v - s.m)
        return z
def featurize(recs, B, init_lines):
    """recs: ordered stream; returns raw matrix [N, 6 brains + obs + rate + asm + 6 canon + decoded flag]"""
    obs = Observer(init_lines); win = collections.deque(maxlen=200); cnt = collections.Counter(); hist = collections.defaultdict(lambda: collections.deque(maxlen=2)); R = []
    for r in recs:
        l = r["txt"]; six = B.six(l); c = canon(l); dec = float(c != l)
        csix = B.six(c) if c != l else list(six)
        if len(win) == win.maxlen: cnt[win[0]] -= 1
        win.append(l); cnt[l] += 1; rate = min(cnt[l], 8)
        h = hist[r["src"]]; asm = B.main(" ".join(list(h) + [l])) if len(h) else six[0]; h.append(l)
        o = obs.step(l, six[0])
        R.append(six + [o, rate, asm] + csix + [dec])
    return np.array(R, float)
