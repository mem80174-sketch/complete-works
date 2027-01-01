import re, sys, os
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20")
import msgs
MASTER = "/workspace/legal/WORDS-MASTER.txt"
def load_all():
    """returns list of dict(id, when, src, text). Part A (#0001..#1279), live t-id additions (after Part B), Part B-only fragments (those whose text is not found inside A or live)."""
    U = [dict(id="#" + a, when=b, src="A", text=t) for a, b, t in msgs.load()]
    L = open(MASTER).read().split("\n"); live = []
    for i, l in enumerate(L):
        m = re.match(r"\[(2026-11-\d+ [^\]]+PT)\] (t\d+u)(?: \(verbatim\))?: (.*)$", l)
        if m:
            txt = m.group(3).strip()
            if txt.startswith('"') and txt.endswith('"'): txt = txt[1:-1]
            live.append(dict(id=m.group(2), when=m.group(1), src="L", text=txt))
    U += live
    allt = " ".join(re.sub(r"\s+", " ", u["text"]).lower() for u in U)
    # Part B
    s = next(i for i, l in enumerate(L) if l.startswith("PART B — EARLIER")); e = next(i for i, l in enumerate(L) if i > s and re.match(r"^\[2026-11-\d+ .*PT\] t\d+u", l)) if False else len(L)
    B = []; cur = None
    for l in L[s + 15:]:
        m = re.match(r"#(\d{4}) \[([^\]]+)\]", l)
        if m: cur = dict(id="B#" + m.group(1), when=m.group(2), src="B", text=""); B.append(cur)
        elif cur is not None and l.startswith("   ") and not l.strip().startswith("<"): cur["text"] += (" " if cur["text"] else "") + l.strip()
        elif re.match(r"^\[2026", l): cur = None
    for b in B:
        tx = re.sub(r"\s+", " ", b["text"]).lower().strip("… ."); k = tx[8:48] if len(tx) > 60 else tx
        if len(k) > 8 and k not in allt: U.append(b)
    return U
if __name__ == "__main__":
    U = load_all(); import collections
    print(len(U), collections.Counter(u["src"] for u in U))
    print([ (u["id"],u["text"][:80]) for u in U if u["src"]=="L"][:3]); print([(u["id"],u["text"][:80]) for u in U if u["src"]=="B"][:5])
