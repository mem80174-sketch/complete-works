#!/usr/bin/env python3
"""Free public-domain religious texts as a knob family (: ""). Source material only, no claims.
Corpus (Project Gutenberg mirror gutenberg.pglaf.org, public domain): KJV Bible (pg10), Koran tr. Rodwell 1861 (pg2800), Bhagavad-Gita tr. Arnold 1885 (pg2388),
Dhammapada tr. Mueller 1881 (pg2017), Tao Teh King tr. Legge 1891 (pg216). Gutenberg licence header/footer stripped. MEASURED: compression (zlib, lzma), preset-dictionary
cross-mapping, vocabulary / trigram diversity, and how easily a simple attacker classifier tells these lines from the real system's text (the repo text) at three
attacker training sizes (worst / mid / best). Stand-in: puzzle / goal-chase busy time with extra content families (same formula as the language knobs)."""
import os, re, glob, json, zlib, lzma, math, collections, random
import numpy as np
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); C = W + "/lang/corpus"; CS = ["worst", "mid", "best"]
NAMES = {"kjv.txt": "Bible (KJV)", "koran_rodwell.txt": "Koran (Rodwell 1861)", "gita_arnold.txt": "Bhagavad-Gita (Arnold 1885)", "dhammapada_muller.txt": "Dhammapada (Mueller 1881)", "taoteching_legge.txt": "Tao Teh King (Legge 1891)"}
def strip(t):
    a = re.search(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG[^\n]*\n", t); b = re.search(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG", t)
    return t[a.end if a else 0: b.start if b else len(t)]
def lines(t): return [l.strip for l in t.split("\n") if 30 <= len(l.strip) <= 200]
def corpora:
    R = {NAMES[f]: strip(open(f"{C}/{f}", errors="replace").read) for f in NAMES if os.path.exists(f"{C}/{f}")}
    repo = ""
    for p in sorted(glob.glob("/workspace/legal/10-software-code/**/*", recursive=True)):
        if os.path.isfile(p) and p.endswith((".md", ".py", ".txt")) and ".pre-" not in p: repo += open(p, errors="replace").read + "\n"
    return R, repo
def comp(t):
    b = t.encode("utf-8"); return dict(bytes=len(b), zlib=len(zlib.compress(b, 9)) / len(b), lzma=len(lzma.compress(b, preset=9)) / len(b))
def zdict_gain(target, src, size):
    d = src.encode("utf-8")[-size:] if src else b""; tb = target.encode("utf-8")
    co = zlib.compressobj(9, zdict=d) if d else zlib.compressobj(9); n = len(co.compress(tb) + co.flush); return n / len(tb)
def tri(s): s = " " + s.lower + " "; return [s[i:i + 3] for i in range(len(s) - 2)]
def nb_auc(pos_train, neg_train, pos_test, neg_test):
    cp = collections.Counter(g for l in pos_train for g in tri(l)); cn = collections.Counter(g for l in neg_train for g in tri(l)); V = len(set(cp) | set(cn)) + 1; sp = sum(cp.values); sn = sum(cn.values)
    sc = lambda l: sum(math.log((cp[g] + 1) / (sp + V)) - math.log((cn[g] + 1) / (sn + V)) for g in tri(l)) / max(1, len(l))
    a = np.array([sc(l) for l in pos_test]); b = np.array([sc(l) for l in neg_test])
    return float((a[:, None] > b[None, :]).mean + 0.5 * (a[:, None] == b[None, :]).mean)
ATT = {"worst": 2000, "mid": 500, "best": 100}   # attacker's training lines (more = stronger attacker = worse for the decoy)
def run:
    R, repo = corpora; rnd = random.Random(7); out = dict(corpus={k: dict(chars=len(v)) for k, v in R.items}, repo_chars=len(repo))
    out["compression"] = {k: comp(v) for k, v in R.items}; out["compression"]["the repo text"] = comp(repo)
    rl = lines(repo); rnd.shuffle(rl); target_repo = "\n".join(rl[:200]); src_repo = "\n".join(rl[200:2000])
    allrel = "\n".join(R.values); tgt_rel = "\n".join(lines(R["Dhammapada (Mueller 1881)"])[:150])
    zd = {}
    for name, tgt in (("repo sample", target_repo), ("Dhammapada sample", tgt_rel)):
        for src_name, src in (("none", ""), ("the repo", src_repo), ("all religious", "\n".join(l for k, v in R.items if k != "Dhammapada (Mueller 1881)" for l in [v])), ("KJV", R["Bible (KJV)"])):
            zd[f"{name} | dict {src_name}"] = min(zdict_gain(tgt, src, s) for s in (8192, 32768))
    out["zdict"] = zd
    div = {}
    for k, v in R.items:
        w = re.findall(r"[a-z]+", v.lower); div[k] = dict(words=len(w), vocab=len(set(w)), distinct_trigrams=len(set(tri(v[:200000]))))
    out["diversity"] = div
    rel = [l for v in R.values for l in lines(v)]; rnd.shuffle(rel); rpl = rl[:]
    res = {}
    for c in CS:
        n = ATT[c]; tr_r, te_r = rpl[:n], rpl[2000:2400]; tr_g, te_g = rel[:n], rel[5000:5400]
        auc_rel = nb_auc(tr_g, tr_r, te_g, te_r)
        # control: real repo lines vs other real repo lines (what a perfectly in-place decoy would score)
        m = min(n, (len(rpl) - 400) // 2); auc_ctrl = nb_auc(rpl[:m], rpl[m:2 * m], rpl[2 * m:2 * m + 200], rpl[2 * m + 200:2 * m + 400])
        k_before, k_after = 16, 21; busy = lambda k: 1 / ({"worst": 0.9, "mid": 0.7, "best": 0.5}[c] / (1 + 0.35 * math.log(k)))
        res[c] = dict(attacker_train_lines=n, auc_religious_vs_real=auc_rel, auc_control_real_vs_real=auc_ctrl, busy_16fam=busy(k_before), busy_21fam=busy(k_after), busy_gain_pct=100 * (busy(k_after) / busy(k_before) - 1))
    out["res"] = res; out["repo_lines"] = len(rpl); return out
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("5 public-domain texts loaded", len(o["corpus"]) == 5)
    t("all compress (zlib ratio < 0.5) - natural language is redundant", all(v["zlib"] < 0.5 for k, v in o["compression"].items))
    t("lzma beats zlib on every text", all(v["lzma"] <= v["zlib"] for v in o["compression"].values))
    t("religious lines are easier to tell from real text than real-vs-real (all cases)", all(o["res"][c]["auc_religious_vs_real"] > o["res"][c]["auc_control_real_vs_real"] for c in CS))
    t("stronger attacker (more training lines) tells them apart at least as well", o["res"]["worst"]["auc_religious_vs_real"] >= o["res"]["best"]["auc_religious_vs_real"] - 0.01)
    t("worst / mid / best present", set(o["res"]) == set(CS))
    return T
if __name__ == "__main__":
    o = run; T = tests(o); o["tests"] = T; json.dump(o, open(W + "/ck/religious_main.json", "w"), indent=1)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass"); [print("PASS" if x[1] else "FAIL", x[0]) for x in T]
    print(json.dumps(o["compression"], indent=0)); print(json.dumps(o["zdict"], indent=0)); print(json.dumps(o["diversity"])); print(json.dumps(o["res"], indent=0))
