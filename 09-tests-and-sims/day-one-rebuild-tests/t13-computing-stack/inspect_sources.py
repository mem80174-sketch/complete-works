"""Discover hardware, dossiers, filed texts, prior tests, and the messages for t13-computing-stack, and write SNAPSHOT.txt."""
import csv, glob, hashlib, json, os, platform, re, subprocess

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t13-computing-stack"
os.makedirs(f"{work}/raw", exist_ok=True)
os.makedirs(f"{work}/private", exist_ok=True)

def run_cmd(cmd):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        return r.returncode, (r.stdout + r.stderr).strip()
    except Exception as e:
        return -1, str(e)

gpu_rc, gpu_out = run_cmd("nvidia-smi --query-gpu=name,memory.total --format=csv,noheader")
cpu_rc, cpu_out = run_cmd(r"lscpu | grep -E 'Model name|CPU(s):|Thread|Core|Socket|Flags' | head -n 10")
mem_rc, mem_out = run_cmd("free -h | head -n 2")
py_pkgs = []
for pkg in ["numpy", "scipy", "torch", "numba", "cython"]:
    try:
        m = __import__(pkg)
        py_pkgs.append(f"{pkg}={getattr(m, '__version__', '?')}")
    except Exception:
        pass

print("=== HARDWARE ===")
print("GPU (nvidia-smi rc=" + str(gpu_rc) + "):", gpu_out[:200])
print("CPU:\n" + cpu_out)
print("RAM:\n" + mem_out)
print("Python pkgs:", ", ".join(py_pkgs))

dossiers = {}
for code in ["008", "012", "024", "025", "047", "048", "049"]:
    dossiers[code] = sorted(glob.glob(f"{base}/dossiers/{code}*"))

extra_dossiers = []
for p in sorted(glob.glob(f"{base}/dossiers/*")):
    bn = os.path.basename(p).lower()
    if any(k in bn for k in ["crystal", "hyperid", "syldrun", "cuda", "optical", "memory-stick", "potted", "four-mode"]):
        extra_dossiers.append(p)

prior_dirs = []
for pat in ["t02-review-*", "t08a-review*", "t09*", "t12*", "t04-combos*"]:
    prior_dirs.extend(sorted(glob.glob(f"{base}/tests/{pat}")))

pat60 = sorted(glob.glob(f"{base}/patents/**/60*.txt", recursive=True))
print("\n=== SOURCES FOUND ===")
print("Core dossiers:", {k: [os.path.basename(x) for x in v] for k, v in dossiers.items()})
print("Extra dossiers:", [os.path.basename(x) for x in extra_dossiers][:20])
print("Prior test dirs:", [os.path.basename(x) for x in prior_dirs])
print("Filing 60:", pat60)

msgs_key = []
with open(f"{base}/WORDS-COMPLETE.jsonl") as f:
    for i, line in enumerate(f):
        if i == 2633:
            continue
        d = json.loads(line)
        mid = d.get("id", "")
        txt = d.get("text") or ""
        tl = txt.lower()
        if mid in ("", "", "") or any(k in tl for k in ["syldrun", "heat-measur", "wrong-size", "energy-frequency", "flashpoint", "ncc", "scc", "all-in-one crystal", "whole rack"]):
            msgs_key.append((mid, d.get("time_pt", ""), txt[:260].replace("\n", " ")))

print(f"\n=== KEY project MESSAGES ({len(msgs_key)} hits, last 25) ===")
for mid, tpt, ex in msgs_key[-25:]:
    print(f"  {mid} [{tpt}]: {ex}")

snap_files = [f"{base}/WORDS-COMPLETE.jsonl", f"{base}/MESSAGE-MAP.csv", f"{base}/REGISTER.csv"]
for v in dossiers.values():
    snap_files.extend(v[:1])
snap_files.extend(pat60[:1])
for pd in prior_dirs:
    rm = os.path.join(pd, "RESULT.md")
    if os.path.exists(rm):
        snap_files.append(rm)

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

snap_lines = [
    "SNAPSHOT.txt - Frozen input SHA-256 hashes for tests/t13-computing-stack/",
    f"Hardware: GPU_rc={gpu_rc}, Python_pkgs={','.join(py_pkgs)}",
    "",
]
for p in sorted(set(snap_files)):
    if os.path.isfile(p):
        snap_lines.append(f"{sha256_file(p)}  {os.path.relpath(p, base)}")
open(f"{work}/SNAPSHOT.txt", "w").write("\n".join(snap_lines) + "\n")
print(f"\nWrote SNAPSHOT.txt with {len(snap_lines)-3} frozen input hashes.")
