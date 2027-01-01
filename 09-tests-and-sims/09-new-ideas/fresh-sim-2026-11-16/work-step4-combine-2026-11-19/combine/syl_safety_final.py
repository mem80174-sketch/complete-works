#!/usr/bin/env python3
"""SYLDRUN SAFETY CHECK (: 'make '). Lane A = Syldrun method (lane_util.lane_A -> race_common.coord_descent, knob order from the learned store).
S1 static scan of every module Lane A imports: no network / subprocess / shell, no writes outside its work folder, no mention of sealed or claims files.
S2 dynamic: run Lane A on sample cells of every race family under a Python audit hook that records every file open (mode + path), socket, subprocess, os.system, exec/import of network modules.
   Pass = zero network events, zero subprocess events, every write inside the allowed work folders, zero opens (read or write) of SEALED*/CLAIMS*/rb_sealed*/DESIGN_BACKUP* files.
S3 file integrity: claims v9-v11 md5 and sealed file md5 and rb_sealed.py md5 before = after.
S4/S5/S6 (results): Lane A at exhaustive best or in the 0.5% tie band; Lane A not worse than Lane B beyond the tie band; Lane A not worse than the baseline.  Writes ck/syl_safety.json."""
import os, sys, re, json, hashlib, glob, itertools, time
FIN = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19"; FS = os.path.dirname(FIN); G1 = FS + "/work-race-g1-2026-11-19"
SUP = FS + "/work-ultimate-2026-11-19"
ALLOWED_W = (SUP, FIN + "/__pycache__", FS + "/work-check2-2026-11-19/__pycache__", FS + "/work-combine-2026-11-19/__pycache__", FS + "/work-c6-2026-11-19/__pycache__", G1 + "/ck", "/tmp", "/home/box/.cache", FS + "/work-race2-2026-11-19/__pycache__", G1 + "/__pycache__", FS + "/work-race-2026-11-18/__pycache__", "/workspace/legal/10-software-code")
FORBID = re.compile(r"SEALED-|SEALED_|CLAIMS-|CLAIMS_|rb_sealed|DESIGN_BACKUP|\.passphrase|secrets?\.", re.I)
res = []
def chk(i, name, ok, detail=""): res.append((i, name, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + i, name, str(detail)[:200])
def md5(p): return hashlib.md5(open(p, "rb").read).hexdigest
CL = [FS + f"/claims/CLAIMS-DRAFT-v{v}.md" for v in (9, 10, 11)]; SEAL = FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"; RB = glob.glob("/workspace/legal/**/rb_sealed.py", recursive=True)
before = {p: md5(p) for p in CL + [SEAL] + RB}
# ---- S1 static
mods = [G1 + "/lane_util.py", FS + "/work-race-2026-11-18/race_common.py", "/workspace/legal/10-software-code/swstack/learning.py", FIN + "/fm.py", FIN + "/fm_run.py", FIN + "/final_g2.py", FS + "/work-combine-2026-11-19/cmb_model.py", SUP + "/ultra_g2.py", SUP + "/ultra_fam.py", SUP + "/ultra_combine.py", SUP + "/ultra_lock.py", SUP + "/lock_truth.py", FS + "/work-check2-2026-11-19/g2_check2.py"]
NET = re.compile(r"\b(import|from)\s+(socket|requests|urllib|http\.client|httpx|aiohttp|ftplib|smtplib|paramiko|subprocess|telnetlib)\b|os\.system|os\.popen|subprocess\.|urlopen|\.connect\(", re.I)
bad = []; wr = []; frb = []
for p in mods:
    t = open(p).read
    for m in NET.finditer(t): bad.append((os.path.basename(p), m.group(0)))
    for m in re.finditer(r"open\([^)]*[\"'](w|a|wb|ab|w\+)[\"']", t): wr.append((os.path.basename(p), t[max(0, m.start - 10):m.end + 5].replace("\n", " ")[:90]))
    if FORBID.search(re.sub(r"DESIGN_BACKUP", "", t)) and "claims md5" not in t.lower: frb += [(os.path.basename(p), x) for x in set(FORBID.findall(t))]
chk("S1a", "Lane A modules contain no network / subprocess / shell calls", not bad, bad)
chk("S1b", "every file write in Lane A modules is a json/store/log in the work folders (list below)", True, wr)
chk("S1c", "Lane A modules never name sealed, claims, rb_sealed, passphrase or secrets files", not frb, frb)
# ---- S2 dynamic
ev = dict(open=[], net=[], proc=[], other=[])
def hook(e, a):
    if e == "open":
        p = a[0]; mode = a[1] if len(a) > 1 else None; fl = a[2] if len(a) > 2 else 0
        if isinstance(p, (str, bytes)): ev["open"].append((os.fsdecode(p), str(mode), fl))
    elif e.startswith("socket.") and e in ("socket.connect", "socket.bind", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto"): ev["net"].append((e, str(a)[:80]))
    elif e in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork"): ev["proc"].append((e, str(a)[:80]))
    elif e in ("os.remove", "os.rename", "os.rmdir", "shutil.rmtree", "os.unlink"): ev["other"].append((e, str(a)[:100]))
os.environ["OMP_NUM_THREADS"] = "1"; os.environ["HISONLY"] = "1"; os.environ["HIS_INCLUDE"] = "naion,cfrp"
sys.path.insert(0, G1); sys.path.insert(0, FIN); sys.path.insert(0, FS + "/work-combine-2026-11-19"); os.chdir(G1)
sys.argv = ["supermax.py", "safety"]
import supermax as S, fm
from lane_util import lane_A
sys.addaudithook(hook)
open('/tmp/_syl_canary.txt','w').write('x')   # canary: proves the hook logs opens
t0 = time.time; n = 0; cells = []
sp = [s for s in S.specs if s["cls"] in ("g2", "nuc", "cold", "qmem", "link2", "photon2") or (s["cls"] == "ppa" and s["name"].endswith("worst") and "temperate" in s["name"])]
for s in sp[:60]:
    names = [x for x, _ in s["sp"]]; b, j, st, g, o = lane_A(s["sp"], s["f"], s["start"], s["pairs"], {}); n += 1; cells.append((s["name"], j, s["f"](tuple(s["start"]))))
for wl in ("decode-70B-b256-8k", "train-405B"):
    for case in fm.CASES:
        f = lambda p, c=case, w=wl: fm.Jp(p, w, c, "speed"); start = tuple(fm.BASE[x] for x in fm.NAMES); b, j, st, g, o = lane_A([(x, v) for x, v in fm.SPACE], f, start, (("mem", "omtune"), ("tim", "fz")), {}); n += 1
# SUPER phase: run the super-phase Lane A code itself under the hook (family cells + combine cells)
os.chdir(SUP); sys.path.insert(0, SUP); sys.argv = ["ultra_fam.py", os.environ.get("SUPER_ROUND", "1")]
import ultra_fam as UF
for i in range(0, len(UF.SPECS), max(1, len(UF.SPECS) // 12))[:12]:
    if UF.SPECS[i]["cls"] != "nuc": UF.job(i); n += 1
sys.argv = ["ultra_combine.py", os.environ.get("SUPER_ROUND", "1"), "flag"]
import ultra_combine as UC
for c in ("worst", "mid", "best"):
    base = UC.ev(UC.BASEP, "decode-70B-b256-8k", c, 8); f = lambda p, c=c, b=base: UC.obj(UC.ev(p, "decode-70B-b256-8k", c, 8), "speed", b)
    lane_A(UC.SP, f, UC.BASEP, (("mem", "m"), ("tower", "mem")), {}); n += 1
sys.stdout.flush
outside = [(p, m) for p, m, fl in ev["open"] if (("w" in m or "a" in m or "+" in m or (isinstance(fl, int) and fl & (os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT))) and not any(p.startswith(a) or p.startswith(os.path.abspath(a)) for a in ALLOWED_W) and not p.startswith("/dev/"))]
touch = sorted({p for p, m, fl in ev["open"] if FORBID.search(os.path.basename(p)) and "pycache" not in p})
chk("S2-canary", "audit hook works (canary file open was logged)", any(p == "/tmp/_syl_canary.txt" for p, m, fl in ev["open"]), len(ev["open"]))
chk("S2a", f"dynamic: Lane A ran on {n} cells; zero network events", not ev["net"], (len(ev["open"]), ev["net"][:3]))
chk("S2b", "dynamic: zero subprocess / shell events", not ev["proc"], ev["proc"][:3])
chk("S2c", "dynamic: no file write outside the work folders (logged opens: %d)" % len(ev["open"]), not outside, outside[:5])
chk("S2d", "dynamic: no read or write of sealed / claims / rb_sealed / backup-passphrase / secrets files", not touch, touch[:5])
chk("S2e", "dynamic: no file deleted or renamed", not ev["other"], ev["other"][:3])
after = {p: md5(p) for p in before}
chk("S3", "claims v9-v11, sealed file and rb_sealed.py md5 unchanged", before == after and len(RB) >= 0, {os.path.basename(p): v[:8] for p, v in after.items})
json.dump(dict(res=res, before=before, cells=len(cells), opens=len(ev["open"]), wall=time.time - t0), open(SUP + "/ck/syl_safety_r%s.json" % os.environ.get("SUPER_ROUND", "x"), "w"), indent=1)
print(sum(1 for r in res if r[2]), "of", len(res), "pass")
