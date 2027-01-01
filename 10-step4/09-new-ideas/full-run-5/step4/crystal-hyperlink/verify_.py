import json, os, wave, hashlib, subprocess
from pathlib import Path
import numpy as np
P = Path("PUBLIC-SONG"); bad = []; nj = 0
for f in list(P.rglob("*.json")):
    if "salt-key" in str(f) or ".lake" in str(f): continue
    try: json.load(open(f)); nj += 1
    except Exception as e: bad.append(("json", str(f), str(e)[:80]))
pngs = [f for f in P.rglob("*.png") if ".lake" not in str(f)]
for f in pngs:
    if f.stat().st_size < 5000: bad.append(("png-small", str(f)))
wavs = sorted(P.glob("PUBLIC-STEM-*.wav")) + sorted((P/"noise-song").glob("*.wav")) + [P/"v3/KNOWN-FAINT-REFERENCE-TRUNCATED-V3-.wav"]
wl = []
for f in wavs:
    with wave.open(str(f)) as w: n = w.getnframes(); sr = w.getframerate(); x = np.frombuffer(w.readframes(n), np.int16)
    pk = int(np.abs(x.astype(int)).max()); mp3 = f.with_suffix(".mp3")
    wl.append((f.name, round(n/sr, 2), pk, True if mp3.exists() else ("no mp3 by design: lossless calibration reference" if "KNOWN-FAINT" in f.name else False)))
    if not mp3.exists() and "KNOWN-FAINT" not in f.name: bad.append(("missing mp3", f.name))
    if pk >= 32767 and "KNOWN-FAINT" not in f.name: bad.append(("clip?", f.name))
hs = []
for f in sorted((P/"science-layer").glob("*.sha256")) + sorted((P/"deep-dig").glob("*.sha256")):
    r = subprocess.run(["sha256sum", "-c", f.name], cwd=f.parent, capture_output=True, text=True); hs.append((f.name, r.returncode == 0))
print("json ok", nj, "| png", len(pngs), "| bad", bad); print("hashes", hs)
for w_ in wl: print(w_)
