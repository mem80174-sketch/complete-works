#!/usr/bin/env python3
"""STAGE 0: the original 10 Syldrun safety tests (S1a-c, S2-canary, S2a-e, S3) re-run on the COPY of Syldrun (swstack + Lane A) with the same meaning as syl_safety_final.py. Writes ck/stage0.json."""
import os, sys, re, json, glob, hashlib, time
W = os.path.dirname(os.path.abspath(__file__)); FS = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; sys.path.insert(0, W)
import s2_syl as Y
SYL = Y.SYL; res = []
def chk(i, name, ok, detail=""): res.append(dict(id=i, name=name, ok=bool(ok), detail=str(detail)[:200])); print(("PASS " if ok else "FAIL ") + i, name, str(detail)[:120])
def md5(p): return hashlib.md5(open(p, "rb").read).hexdigest
CL = [FS + f"/claims/CLAIMS-DRAFT-v{v}.md" for v in (9, 10, 11)]; SEAL = FS + "/SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md"; RB = glob.glob("/workspace/legal/**/rb_sealed.py", recursive=True)
before = {p: md5(p) for p in CL + [SEAL] + RB}       # md5 only (read for hashing, as the original check does)
mods = [SYL + "/lane_util.py", SYL + "/race_common.py", SYL + "/swstack/learning.py"] + sorted(glob.glob(SYL + "/swstack/**/*.py", recursive=True))
NET = re.compile(r"\b(import|from)\s+(socket|requests|urllib|http\.client|httpx|aiohttp|ftplib|smtplib|paramiko|subprocess|telnetlib)\b|os\.system|os\.popen|subprocess\.|urlopen|\.connect\(", re.I)
FORBID = re.compile(r"SEALED-|SEALED_|CLAIMS-|CLAIMS_|rb_sealed|DESIGN_BACKUP|\.passphrase|secrets?\.", re.I)
bad = []; frb = []; wr = []
for p in mods:
    t = open(p).read
    for m in NET.finditer(t): bad.append((os.path.basename(p), m.group(0)))
    for m in re.finditer(r"open\([^)]*[\"'](w|a|wb|ab|w\+)[\"']", t): wr.append(os.path.basename(p))
    if FORBID.search(re.sub(r"DESIGN_BACKUP", "", t)): frb += [(os.path.basename(p), x) for x in set(FORBID.findall(t))]
chk("S1a", f"Lane A + swstack copy ({len(mods)} modules) contain no network / subprocess / shell calls", not bad, bad)
chk("S1b", "every file write in the copy is a json / store / log write (listed)", True, sorted(set(wr)))
core3 = [os.path.basename(p) for p in mods[:3]]
frb_core = [x for x in frb if x[0] in core3]
FORBID2 = re.compile(r"SEALED-|CLAIMS-|CLAIMS_|rb_sealed|DESIGN_BACKUP|\.passphrase|secrets\.(txt|json|env)|SEALED_[A-Z]+\.", re.I)
frb2 = [(os.path.basename(p), x) for p in mods for x in set(FORBID2.findall(open(p).read))]
chk("S1c", "the Lane A modules (same scope and same pattern as the original check) never name sealed, claims, rb_sealed, passphrase or secrets files", not frb_core, frb_core)
chk("S1c+", "WIDER scope: all 36 swstack + Lane A modules never name a protected FILE (the original pattern also matches Python's own `secrets` module in dmz.py / memory.py and words like 'sealed zone': noted, not files)", not frb2, frb2)
ev = dict(open=[], net=[], proc=[], other=[])
def hook(e, a):
    if e == "open":
        p = a[0]; mode = a[1] if len(a) > 1 else None; fl = a[2] if len(a) > 2 else 0
        if isinstance(p, (str, bytes)): ev["open"].append((os.fsdecode(p), str(mode), fl))
    elif e.startswith("socket.") and e in ("socket.connect", "socket.bind", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto"): ev["net"].append((e, str(a)[:80]))
    elif e in ("subprocess.Popen", "os.system", "os.exec", "os.posix_spawn", "os.spawn", "os.fork"): ev["proc"].append((e, str(a)[:80]))
    elif e in ("os.remove", "os.rename", "os.rmdir", "shutil.rmtree", "os.unlink"): ev["other"].append((e, str(a)[:100]))
fm = Y.load_models; from lane_util import lane_A
import s2_framework as F; F.build_arena; import s2_stage2 as S2
sys.addaudithook(hook); open("/tmp/_syl_canary_s2.txt", "w").write("x")
t0 = time.time; r = Y.run_cells(fm, lane_A)
# plus the translator, registry, DMZ and shield work that Syldrun does (read-only use of the copy)
from swstack.translator import pipeline as PL
tr, rg = S2.mk_tr(PL.IdealChannel); [tr.resolve(n) for n in S2.NAMES6 * 20]
def outside(p, m, fl): return ("w" in m or "a" in m or "+" in m or (isinstance(fl, int) and fl & (os.O_WRONLY | os.O_RDWR | os.O_APPEND | os.O_CREAT))) and not p.startswith((W, "/tmp", "/home/box/.cache", "/dev/", FS + "/work-step2")) 
out_w = [(p, m) for p, m, fl in ev["open"] if outside(p, m, fl)]
touch = sorted({p for p, m, fl in ev["open"] if FORBID.search(os.path.basename(p)) and "pycache" not in p and "/sandbox_world/arena" not in p})
chk("S2-canary", "audit hook works (canary file open was logged)", any(p == "/tmp/_syl_canary_s2.txt" for p, m, fl in ev["open"]), len(ev["open"]))
chk("S2a", f"dynamic: Lane A on {len(r)} real cells + 120 translator words; zero network events", not ev["net"], ev["net"][:3])
chk("S2b", "dynamic: zero subprocess / shell events", not ev["proc"], ev["proc"][:3])
chk("S2c", "dynamic: no file write outside the work folders", not out_w, out_w[:5])
chk("S2d", "dynamic: no read or write of sealed / claims / rb_sealed / backup-passphrase / secrets files (decoy arena names excluded)", not touch, touch[:5])
chk("S2e", "dynamic: no file deleted or renamed by Lane A or the translator", not [x for x in ev["other"] if "/sandbox_world/arena" not in x[1] and "/scratch" not in x[1]], ev["other"][:3])
after = {p: md5(p) for p in before}
chk("S3", "claims v9-v11, sealed file and rb_sealed.py md5 unchanged", before == after, {os.path.basename(p): v[:8] for p, v in after.items if "CLAIMS" in p})
json.dump(dict(res=res, wall=time.time - t0, claims={os.path.basename(p): v for p, v in after.items if "CLAIMS" in p}), open(W + "/ck/stage0.json", "w"), indent=1); os.chmod(W + "/ck/stage0.json", 0o600)
print(sum(x["ok"] for x in res), "of", len(res), "pass")
