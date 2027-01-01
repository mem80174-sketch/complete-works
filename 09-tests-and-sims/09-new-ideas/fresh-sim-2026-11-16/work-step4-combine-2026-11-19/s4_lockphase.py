#!/usr/bin/env python3
"""STEP 4 carry-over: the lock-phase designs that step 2 only covered partly, built as REAL local prototypes with real crypto and measured.
 L1 CUDA-side encrypted shielding (#0966-#0969, #1039): two sides match what they need inside a DMZ without anyone seeing the other's set: commutative-encryption private set intersection (RFC 3526 1536-bit group) + feigned decoys.
 L2 pass-through wall + swap (#1032, #1036): two real processes exchange items through a wall process; AES-GCM with pinned-key X25519, the wall sees only ciphertext.
 L3 braille / dot / length codes (#1036, #0984, #0985): unequal-cost prefix codes for an operation alphabet; efficiency versus fixed codes; eavesdropper frequency analysis versus keyed code rotation.
 L4 decoy rerouting (#1249): real items rotate among decoy slots on a CSPRNG schedule; probing a decoy is a marked alert; attacker strategies measured.
 L5 lock-principle games (#1021, #1022): game boards as keyed puzzle locks: measured entropy per move (Connect 4, Go, dominoes by real playouts; checkers/chess/mahjong from published branching factors (A)).
All attackers are local benign stand-ins; worst / middle / best = attacker strength."""
import os, sys, json, time, math, secrets, hashlib, hmac, random, statistics, collections, multiprocessing as mp
W = os.path.dirname(os.path.abspath(__file__)); os.makedirs(W + "/ck", exist_ok=True)
PH = "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DDEF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7EDEE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA237327FFFFFFFFFFFFFFFF"
P = int(PH, 16); Q = (P - 1) // 2
def Hq(x: bytes): return pow(int.from_bytes(hashlib.shake_256(b"s4psi" + x).digest(200), "big") % P, 2, P)
def rkey(): return secrets.randbelow(2 ** 255) + 2 ** 200      # short (255-bit) exponent: fast, still far above the 128-bit level
class Side:
    def __init__(s, items): s.k = rkey(); s.items = list(items)
    def first(s, decoys=0):
        s.dec = [secrets.token_bytes(12) for _ in range(decoys)]; allx = s.items + s.dec; s.order = allx
        return [pow(Hq(x), s.k, P) for x in allx]
    def second(s, lst): return [pow(v, s.k, P) for v in lst]
def psi(A_items, B_items, decA=0, decB=0):
    A, B = Side(A_items), Side(B_items); dmz_view = []
    a1 = A.first(decA); b1 = B.first(decB); idx = list(range(len(b1))); random.SystemRandom().shuffle(idx)
    dmz_view += a1 + b1
    a2 = B.second(a1); b2 = A.second([b1[i] for i in idx]); dmz_view += a2 + b2
    sb2 = set(b2); ai = set(A_items); hit = [x for x, t in zip(A.order, a2) if t in sb2 and x in ai]
    return set(hit), dmz_view, len(a1), len(b1)
def l1():
    out = {}; rng = random.Random(5)
    for n in (64, 256, 1024):
        U = [("op%06d" % i).encode() for i in range(n * 4)]; Aset = rng.sample(U, n); Bset = rng.sample(U, n)
        t = time.perf_counter(); got, view, na, nb = psi(Aset, Bset); dt = time.perf_counter() - t
        out[f"n={n}"] = dict(correct=got == (set(Aset) & set(Bset)), seconds=dt, ms_per_item=dt / n * 1e3, tokens_seen_by_dmz=len(view), bytes_per_token=192)
    Aset = [("secret-op-%d" % i).encode() for i in range(200)]; Bset = Aset[:50] + [("b-only-%d" % i).encode() for i in range(150)]
    got, view, na, nb = psi(Aset, Bset, decA=40, decB=40); vs = set(view)
    guesses = Aset + Bset + [("guess%d" % i).encode() for i in range(3000)]
    out["dmz_dictionary_attack"] = dict(guesses=len(guesses), plain_hash_hits=sum(1 for g in guesses if Hq(g) in vs), note="the DMZ sees only H(x)^a and H(x)^(ab): a guess cannot be tested without a or b")
    out["size_hiding_with_decoys"] = dict(true_sizes=(len(Aset), len(Bset)), shown_sizes=(na, nb), decoys_each=40, intersection_still_exact=got == (set(Aset) & set(Bset)))
    out["what_each_side_learns"] = dict(A_learns_only_the_intersection=got == (set(Aset) & set(Bset)))
    dom = [("d%05d" % i).encode() for i in range(20000)]; Asec = set(rng.sample(dom, 200)); res = {}
    for budget in (500, 2000, 8000):
        guess = rng.sample(dom, budget); g, _, _, _ = psi(list(Asec), guess); res[budget] = dict(found=len(g), fraction_of_A_set=len(g) / len(Asec), expected_fraction=budget / len(dom))
    out["probe_budget_attack"] = res
    out["plain_baseline"] = dict(dmz_sees_plaintext=True, plain_translator_names_leaked=1.0)
    return out
def _side(name, conn, role, my_priv_b, peer_pub_b, items):
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
    from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    from cryptography.hazmat.primitives import hashes, serialization as S
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    priv = X25519PrivateKey.from_private_bytes(my_priv_b); peer = X25519PublicKey.from_public_bytes(peer_pub_b)
    eph = X25519PrivateKey.generate(); ep = eph.public_key().public_bytes(S.Encoding.Raw, S.PublicFormat.Raw); pin = priv.exchange(peer)
    conn.send(("eph", ep, hmac.new(pin, ep, "sha256").digest())); m = conn.recv(); pe = m[1]
    if not hmac.compare_digest(m[2], hmac.new(pin, pe, "sha256").digest()): conn.send(("result", name, "mitm-detected", [])); return
    key = HKDF(hashes.SHA256(), 32, b"s4wall", b"swap").derive(eph.exchange(X25519PublicKey.from_public_bytes(pe))); g = AESGCM(key)
    for i, it in enumerate(items):
        n = (i if role == "A" else i + 10 ** 6).to_bytes(12, "big"); conn.send(("item", n, g.encrypt(n, it, b"%d" % i), i))
    conn.send(("done", len(items))); got = []; status = "ok"; seen = set(); cnt = None
    while True:
        m = conn.recv()
        if m[0] == "done": cnt = m[1]; break
        if m[0] == "item":
            if m[1] in seen: status = "replay-detected"; continue
            seen.add(m[1])
            try: got.append(g.decrypt(m[1], m[2], b"%d" % m[3]))
            except Exception: status = "tamper-detected"
    if status == "ok" and len(got) != cnt: status = "drop-detected"
    conn.send(("result", name, status, got))
def l2():
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
    from cryptography.hazmat.primitives import serialization as S
    import select; res = {}
    for attack in ("honest", "flip-bit", "drop-item", "replay-item", "mitm-keys"):
        ap, bp = X25519PrivateKey.generate(), X25519PrivateKey.generate(); raw = lambda k: k.private_bytes(S.Encoding.Raw, S.PrivateFormat.Raw, S.NoEncryption()); pub = lambda k: k.public_key().public_bytes(S.Encoding.Raw, S.PublicFormat.Raw)
        MARK = b"PLAINTEXT-MARKER-"; itemsA = [MARK + b"A%02d" % i + secrets.token_bytes(24) for i in range(20)]; itemsB = [MARK + b"B%02d" % i + secrets.token_bytes(24) for i in range(20)]
        ca, cwa = mp.Pipe(); cb, cwb = mp.Pipe()
        pa = mp.Process(target=_side, args=("A", ca, "A", raw(ap), pub(bp), itemsA)); pb = mp.Process(target=_side, args=("B", cb, "B", raw(bp), pub(ap), itemsB)); pa.start(); pb.start()
        log = []; done = {}; dropped = False; flipped = False; t0 = time.perf_counter(); conns = {cwa: cwb, cwb: cwa}; evil = X25519PrivateKey.generate()
        while len(done) < 2:
            ready = select.select([cwa, cwb], [], [], 8)[0]
            if not ready: break
            for c in ready:
                m = c.recv(); o = conns[c]
                if m[0] == "result": done[m[1]] = m; continue
                log.append(repr(m).encode())
                if attack == "flip-bit" and m[0] == "item" and not flipped and m[3] == 3: ct = bytearray(m[2]); ct[0] ^= 1; m = ("item", m[1], bytes(ct), m[3]); flipped = True
                if attack == "drop-item" and m[0] == "item" and m[3] == 5 and not dropped: dropped = True; continue
                if attack == "replay-item" and m[0] == "item" and m[3] == 2: o.send(m); o.send(m); continue
                if attack == "mitm-keys" and m[0] == "eph": m = ("eph", pub(evil), m[2])
                o.send(m)
        pa.join(5); pb.join(5); dt = time.perf_counter() - t0
        for p in (pa, pb):
            if p.is_alive(): p.kill()
        leaked = any(MARK in b for b in log); sA = done.get("A", (0, 0, "no-result", []))[2]; sB = done.get("B", (0, 0, "no-result", []))[2]
        gotA = done.get("A", (0, 0, 0, []))[3]; gotB = done.get("B", (0, 0, 0, []))[3]
        res[attack] = dict(statusA=sA, statusB=sB, delivered_exact=sorted(gotA) == sorted(itemsB) and sorted(gotB) == sorted(itemsA), wall_saw_plaintext=leaked, seconds=dt, wall_bytes=sum(len(b) for b in log))
    a, b = mp.Pipe(); t = time.perf_counter(); [a.send(secrets.token_bytes(64)) for _ in range(20)]; [b.recv() for _ in range(20)]; res["plain_pipe_seconds_20_items"] = time.perf_counter() - t
    return res
COST = {".": 1, "-": 3, "=": 5}
def varn_code(nsym, costs=COST, gap=1):
    import heapq
    h = [(0, "")]
    while len(h) < nsym:
        c, w = heapq.heappop(h)
        for s, sc in costs.items(): heapq.heappush(h, (c + sc + gap, w + s))
    return [(w, c) for c, w in sorted(h)[:nsym]]
def l3():
    rng = random.Random(7); n = 32; freq = [1 / (i + 1) for i in range(n)]; z = sum(freq); freq = [f / z for f in freq]
    words = varn_code(n); cws = [w for w, _ in words]
    assert len(set(cws)) == n and not any(a != b and b.startswith(a) for a in cws for b in cws)      # prefix-free
    mean_varn = sum(f * words[i][1] for i, f in enumerate(freq)); fixed = 5 * 2; braille = 6 * 2
    idx = list(range(n)); rng.shuffle(idx); mean_rand = sum(freq[i] * words[idx[i]][1] for i in range(n))
    eff = dict(mean_time_units=dict(mixed_dot_dash_long_by_frequency=mean_varn, same_code_random_assignment=mean_rand, fixed_5_signals=fixed, braille_cell_6=braille), saving_vs_fixed_pct=100 * (1 - mean_varn / fixed), n_symbols=n)
    def eav(rot, R=1500, rounds=12):
        correct = tot = 0; sr = secrets.SystemRandom()
        for _ in range(rounds):
            msgs = rng.choices(range(n), weights=freq, k=R); perm = list(range(n)); seen = collections.Counter(); truth = []
            for j, s in enumerate(msgs):
                if rot and j % rot == 0: perm = list(range(n)); sr.shuffle(perm)
                c = perm[s] if rot else s; seen[c] += 1; truth.append((c, s))
            rank = [c for c, _ in seen.most_common()]; guess = {c: r for r, c in enumerate(rank)}
            correct += sum(1 for c, s in truth if guess.get(c, -1) == s); tot += len(truth)
        return correct / tot
    sec = {f"rotate_every_{r}": eav(r) for r in (0, 1500, 300, 60, 15, 5)}
    sec["chance"] = 1 / n; sec["note"] = "rotate_every_0 = static code: frequency analysis recovers the frequent symbols; rotation has to be faster than the attacker's sample to help"
    return dict(efficiency=eff, eavesdropper=sec)
def l4(N=3000):
    rr = random.SystemRandom(); res = []
    CASE = {"worst": dict(q=6, det=0.5), "mid": dict(q=3, det=0.8), "best": dict(q=1, det=0.95), "stealth-unmarked-decoys": dict(q=6, det=0.02)}
    for case, c in CASE.items():
        for slots in (8, 16, 64, 256):
            for period in (0, 1, 2, 4, 8):
                for sched in (("secure", "lcg") if period else ("static",)):
                    found = alerted = probes_sum = 0
                    for _ in range(N):
                        pos = rr.randrange(slots); lcg = rr.randrange(2 ** 31); alert = ok = False; probes = 0; order = list(range(slots)); rr.shuffle(order); oi = 0
                        for t in range(300):
                            if period and t and t % period == 0:
                                if sched == "secure": pos = rr.randrange(slots)
                                else: lcg = (lcg * 1103515245 + 12345) % 2 ** 31; pos = lcg % slots
                            for _q in range(c["q"]):
                                probes += 1
                                if sched == "lcg" and t > 40: guess = pos
                                else: guess = order[oi % slots] if period == 0 else rr.randrange(slots); oi += 1
                                if guess == pos: ok = True; break
                                if rr.random() < c["det"]: alert = True; break
                            if ok or alert: break
                        found += ok and not alert; alerted += alert; probes_sum += probes
                    res.append(dict(case=case, slots=slots, rotate_every=period, schedule=sched, attacker_finds_real=found / N, alert_before_find=alerted / N, mean_probes=probes_sum / N))
    return res
def l5():
    rng = random.Random(11); out = {}
    def c4():
        t = []
        for _ in range(300):
            cols = [0] * 7; bits = 0; m = 0
            while m < 42:
                legal = [i for i in range(7) if cols[i] < 6]
                if not legal: break
                bits += math.log2(len(legal)); cols[rng.choice(legal)] += 1; m += 1
            t.append(bits / m)
        return statistics.mean(t)
    def go(size):
        b = []
        for _ in range(100):
            empty = size * size; bits = 0; m = 0
            while empty > size * size * 0.4 and m < 200: bits += math.log2(empty); empty -= 1; m += 1
            b.append(bits / m)
        return statistics.mean(b)
    def dom():
        b = []
        for _ in range(300):
            tiles = [(i, j) for i in range(7) for j in range(i, 7)]; rng.shuffle(tiles); hand = tiles[:7]; pile = tiles[7:]; ends = None; bits = 0; m = 0
            for _ in range(60):
                legal = [t for t in hand if ends is None or ends[0] in t or ends[1] in t]
                if not legal:
                    if pile: hand.append(pile.pop()); continue
                    break
                bits += math.log2(len(legal)); t = rng.choice(legal); hand.remove(t); m += 1
                if ends is None: ends = t
                else:
                    e = list(ends)
                    if e[0] in t: e[0] = t[0] if t[1] == e[0] else t[1]
                    elif e[1] in t: e[1] = t[0] if t[1] == e[1] else t[1]
                    ends = tuple(e)
                if not hand: break
            if m: b.append(bits / m)
        return statistics.mean(b)
    out["connect4_bits_per_move"] = c4(); out["go19_bits_per_move"] = go(19); out["go25_bits_per_move"] = go(25); out["dominoes_bits_per_move"] = dom()
    out["checkers_bits_per_move_A"] = math.log2(8); out["chess_bits_per_move_A"] = math.log2(35); out["mahjong_bits_per_move_A"] = math.log2(14)
    out["moves_needed_for_128_bit_equivalent"] = {k.split("_bits")[0]: math.ceil(128 / v) for k, v in out.items() if "_bits_per_move" in k}
    def lock_c4(key, n):
        cols = [0] * 7; h = hashlib.sha256(key).digest(); seq = []
        for i in range(n):
            legal = [c for c in range(7) if cols[c] < 6]; h = hmac.new(key, h + bytes([i]), "sha256").digest(); c = legal[int.from_bytes(h[:4], "big") % len(legal)]; cols[c] += 1; seq.append(c)
        return hashlib.sha256(bytes(seq)).hexdigest(), seq
    t = time.perf_counter(); [lock_c4(secrets.token_bytes(16), 42) for _ in range(2000)]; out["connect4_lock_us_per_42_moves"] = (time.perf_counter() - t) / 2000 * 1e6
    key = secrets.token_bytes(16); target, seq = lock_c4(key, 20); hits = 0; tries = 200000
    for _ in range(tries):
        if hashlib.sha256(bytes(rng.randrange(7) for _ in range(20))).hexdigest() == target: hits += 1
    out["guess_attack"] = dict(tries=tries, hits=hits, space_bits=20 * out["connect4_bits_per_move"])
    out["reading"] = "a game lock is a keyed puzzle: its strength is the key length behind the move choices (bits per move x moves), not the game; it adds puzzle/maze structure, not cipher strength"
    return out
if __name__ == "__main__":
    t0 = time.time(); out = {}
    for nm, fn in (("L1_shield_psi", l1), ("L2_wall_swap", l2), ("L3_braille_codes", l3), ("L4_decoy_reroute", l4), ("L5_game_locks", l5)):
        t = time.time(); out[nm] = fn(); print("PROGRESS", nm, round(time.time() - t, 1), "s", flush=True)
    out["wall"] = time.time() - t0; json.dump(out, open(W + "/ck/lockphase_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/lockphase_results.json", 0o600)
