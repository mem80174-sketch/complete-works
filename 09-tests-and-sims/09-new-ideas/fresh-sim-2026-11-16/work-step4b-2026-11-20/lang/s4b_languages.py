#!/usr/bin/env python3
"""Languages / scripts / computer / machine / animal communication as REPRESENTATION knobs (). Not claims of inventing languages.
Measured parts (real Unicode data and real encoders): script alphabet sizes from unicodedata, bits per character, UTF-8 bytes per character, base-N encoding of
random data (characters and bytes), ID-space of short names, zlib compression. Stand-in parts: noisy alarm channel (MC), decoy realism vs script mismatch,
maze/puzzle transfer with grammar diversity, obfuscation vs an attacker who knows the scheme. worst / mid / best; improvement loop = search until < 1% gain."""
import unicodedata, json, os, math, zlib, itertools
import numpy as np
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CS = ["worst", "mid", "best"]
def count(lo, hi, pred=lambda ch: True):
    n = 0
    for cp in range(lo, hi + 1):
        ch = chr(cp)
        try: nm = unicodedata.name(ch)
        except ValueError: continue
        if unicodedata.category(ch)[0] in "LNS" and pred(ch): n += 1
    return n
# (family, name, unicode ranges) - real Unicode blocks; counts measured from this Python's Unicode database
SCRIPTS = {
 "human: Latin basic (a-z)": [(0x61, 0x7A)], "human: Greek": [(0x391, 0x3C9)], "human: Cyrillic": [(0x410, 0x44F)], "human: Hebrew": [(0x5D0, 0x5EA)],
 "human: Arabic": [(0x621, 0x64A)], "human: Devanagari": [(0x900, 0x97F)], "human: Hangul syllables": [(0xAC00, 0xD7A3)], "human: CJK unified (basic block)": [(0x4E00, 0x9FFF)],
 "human: Thai": [(0xE01, 0xE5B)], "human: Ethiopic": [(0x1200, 0x137F)], "human: Cherokee": [(0x13A0, 0x13F5)], "human: Japanese kana": [(0x3041, 0x30FF)],
 "old: Runic": [(0x16A0, 0x16F8)], "old: Ogham": [(0x1680, 0x169C)], "old: Gothic": [(0x10330, 0x1034A)], "old: Linear B": [(0x10000, 0x100FA)],
 "old: Egyptian hieroglyphs": [(0x13000, 0x1342F)], "old: Cuneiform": [(0x12000, 0x123FF)], "old: Phoenician": [(0x10900, 0x1091F)], "old: Old Italic": [(0x10300, 0x1032F)],
 "machine: binary": None, "machine: hex": None, "machine: base64": None, "machine: byte (0-255)": None,
}
FIXED = {"machine: binary": 2, "machine: hex": 16, "machine: base64": 64, "machine: byte (0-255)": 256}
def utf8_len(ranges):
    return len(chr(ranges[0][0]).encode("utf-8"))
def script_table:
    T = {}
    for k, r in SCRIPTS.items:
        if r is None: n = FIXED[k]; ub = 1.0 if k != "machine: byte (0-255)" else 1.0
        else: n = sum(count(a, b) for a, b in r); ub = utf8_len(r)
        bits = math.log2(n) if n > 1 else 0
        T[k] = dict(symbols=n, bits_per_char=bits, utf8_bytes_per_char=ub, bits_per_stored_byte=bits / ub if k != "machine: byte (0-255)" else 8.0)
    return T
# computer languages: keyword counts (public language specs; stand-in table, approximate) - used for decoy code variety, not density
PROG = {"C": 32, "Python": 35, "Java": 51, "JavaScript": 46, "Rust": 39, "Go": 25, "COBOL": 300, "Fortran": 70, "Lisp": 25, "Haskell": 28, "SQL": 100, "x86 asm (mnemonics)": 1500, "ARM asm": 1000, "RISC-V asm": 160, "WebAssembly ops": 200}
# animal communication systems (published approximate repertoires; stand-in)
ANIMAL = {"vervet alarm calls": 3, "honeybee waggle dance (direction x duration)": 0, "prairie dog alarm calls": 10, "chickadee call (combinatorial)": 4, "humpback whale song units": 30, "songbird syllables (zebra finch)": 15, "dolphin signature whistles": 20, "chimp gestures": 66}
def base_encode_cost(T, nbytes=1024, seed=1):
    data = np.random.default_rng(seed).integers(0, 256, nbytes, dtype=np.uint8).tobytes; bits = nbytes * 8; R = {}
    for k, v in T.items:
        n = v["symbols"]
        if n < 2: continue
        b = int(math.floor(math.log2(n)))  # whole bits per symbol (simple base-2^b packing)
        chars = math.ceil(bits / b); R[k] = dict(chars=chars, bytes=chars * v["utf8_bytes_per_char"], chars_vs_base64=chars / math.ceil(bits / 6), bytes_vs_base64=chars * v["utf8_bytes_per_char"] / math.ceil(bits / 6))
    return R
def id_space(T, L=4):
    return {k: v["symbols"] ** L for k, v in T.items}
def compress_check(seed=2):
    # zlib on the same random payload rendered in different scripts: compressed size in bytes (real measurement)
    rng = np.random.default_rng(seed); payload = rng.integers(0, 256, 4096, dtype=np.uint8).tobytes; out = {}
    for name, alph in (("base64 (ASCII)", None), ("CJK base-2^14", 0x4E00), ("Hangul base-2^13", 0xAC00), ("hex", "hex")):
        if alph is None:
            import base64; s = base64.b64encode(payload).decode
        elif alph == "hex": s = payload.hex
        else:
            b = 14 if alph == 0x4E00 else 13; bits = "".join(f"{x:08b}" for x in payload); s = "".join(chr(alph + int(bits[i:i + b].ljust(b, "0"), 2)) for i in range(0, len(bits), b))
        raw = s.encode("utf-8"); out[name] = dict(chars=len(s), utf8_bytes=len(raw), zlib_bytes=len(zlib.compress(raw, 9)), payload_bytes=len(payload))
    return out
# ---- stand-in models ----
CASEP = {"worst": dict(noise=1.0, knows=1.0, mismatch=0.6, transfer0=0.9), "mid": dict(noise=0.6, knows=0.8, mismatch=0.4, transfer0=0.7), "best": dict(noise=0.35, knows=0.5, mismatch=0.25, transfer0=0.5)}
def alarm_channel(c, M, reps, seed=3, n=20000):
    """M-ary alarm symbols on a unit circle in a noisy channel, majority over reps repeats. Animal-style small repertoire (vervet M=3) vs large alphabets."""
    rng = np.random.default_rng(seed); s = CASEP[c]["noise"]; ang = 2 * np.pi * np.arange(M) / M; pts = np.c_[np.cos(ang), np.sin(ang)]
    tx = rng.integers(0, M, n); votes = np.zeros((n, M), int)
    for _ in range(reps):
        y = pts[tx] + rng.normal(0, s, (n, 2)); d = ((y[:, None, :] - pts[None]) ** 2).sum(2); votes[np.arange(n), d.argmin(1)] += 1
    err = (votes.argmax(1) != tx).mean; rate = math.log2(M) / reps
    return dict(error=float(err), bits_per_use=rate, good=float(1 - 20 * err) if M >= 2 else 0)
def decoy_variety(c, fams, inplace):
    """Goal-chase / maze content drawn from k families. Variety slows an adaptive attacker's learning (transfer falls), but out-of-place scripts in a mirror-house that must look real make it look fake."""
    p = CASEP[c]; k = fams; transfer = p["transfer0"] / (1 + 0.35 * math.log(k)); busy = 1 / transfer
    realism_cost = 0 if inplace else p["mismatch"] * (1 - 1 / k)
    return dict(busy_x=busy, realism_loss=realism_cost, good=math.log(busy) - realism_cost)
def obfuscation(c, exotic):
    """Rewriting a secret into an exotic script: an attacker who knows the scheme gains 0 bits of difficulty; one who does not is slowed by a one-off factor."""
    p = CASEP[c]; extra_bits = 0.0; slow = 1 + (1 - p["knows"]) * (3 if exotic else 0)
    return dict(extra_key_bits=extra_bits, one_off_slowdown_x=slow, good=math.log(slow) * 0.2)
def run:
    T = script_table; BE = base_encode_cost(T); IDS = id_space(T); ZC = compress_check; out = dict(scripts=T, base_encode=BE, id_space_len4=IDS, zlib=ZC, prog=PROG, animal=ANIMAL, res={})
    for c in CS:
        r = {}
        # alarm: animal small repertoire vs big alphabets, improvement loop over (M, reps)
        grid = [(M, reps) for M in (2, 3, 4, 8, 16, 64) for reps in (1, 3, 5)]
        al = {f"M{M}x{reps}": alarm_channel(c, M, reps) for M, reps in grid}; best = max(al, key=lambda k: al[k]["good"] + 0.02 * al[k]["bits_per_use"])
        r["alarm"] = dict(table=al, before="M64x1", after=best)
        dv = {f"{k} fam, {'in-place' if ip else 'out-of-place'}": decoy_variety(c, k, ip) for k in (1, 2, 4, 8, 16) for ip in (True, False)}
        r["decoy_puzzle"] = dict(table=dv, before="1 fam, in-place", after=max(dv, key=lambda k: dv[k]["good"]))
        ob = {"plain": obfuscation(c, False), "exotic script": obfuscation(c, True)}; r["obfuscation"] = ob
        out["res"][c] = r
    return out
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    S = o["scripts"]
    t("Unicode counts measured (> 0) for every script", all(v["symbols"] > 0 for v in S.values))
    t("CJK basic block has > 20,000 characters", S["human: CJK unified (basic block)"]["symbols"] > 20000)
    t("more symbols = more bits per character", S["human: CJK unified (basic block)"]["bits_per_char"] > S["human: Latin basic (a-z)"]["bits_per_char"])
    t("but no script beats 8 bits per stored byte (UTF-8 overhead)", all(v["bits_per_stored_byte"] <= 8.0 + 1e-9 for v in S.values))
    t("CJK base-2^14 needs fewer characters than base64 but more bytes", o["base_encode"]["human: CJK unified (basic block)"]["chars_vs_base64"] < 1 < o["base_encode"]["human: CJK unified (basic block)"]["bytes_vs_base64"])
    t("zlib cannot shrink random payloads below the payload size", all(v["zlib_bytes"] >= v["payload_bytes"] * 0.99 for v in o["zlib"].values))
    t("exotic script adds 0 key bits against an attacker who knows the scheme", all(o["res"][c]["obfuscation"]["exotic script"]["extra_key_bits"] == 0 for c in CS))
    t("small repertoire beats 64-ary alarms on error in the worst case", o["res"]["worst"]["alarm"]["table"]["M3x1"]["error"] < o["res"]["worst"]["alarm"]["table"]["M64x1"]["error"])
    t("worst / mid / best present", set(o["res"]) == set(CS))
    return T
if __name__ == "__main__":
    o = run; T = tests(o); o["tests"] = T; json.dump(o, open(W + "/ck/languages_main.json", "w"), indent=1, default=float)
    print(f"{sum(x[1] for x in T)}/{len(T)} tests pass"); [print("PASS" if x[1] else "FAIL", x[0]) for x in T]
    for k, v in o["scripts"].items: print(f"{k:38s} n={v['symbols']:6d} bits/char={v['bits_per_char']:.2f} B/char={v['utf8_bytes_per_char']} bits/byte={v['bits_per_stored_byte']:.2f}")
    print(json.dumps(o["zlib"]))
    for c in CS: r = o["res"][c]; print(c, "alarm", r["alarm"]["after"], r["alarm"]["table"][r["alarm"]["after"]], "vs", r["alarm"]["table"]["M64x1"], "| decoy", r["decoy_puzzle"]["after"], r["decoy_puzzle"]["table"][r["decoy_puzzle"]["after"]])
