#!/usr/bin/env python3
import os, sys, json, shutil, hashlib, subprocess, datetime

os.umask(0o077)
OUT = "/workspace/legal/step4-dayone-2026-12-31"
for sub in ["", "backups", "words", "private", "work", "sim_results"]:
    p = os.path.join(OUT, sub) if sub else OUT
    os.makedirs(p, mode=0o700, exist_ok=True)
    os.chmod(p, 0o700)

ts = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

# 1. Verify protected claim checksums (check SHA256SUMS files that exist in legal/)
checksum_files = [
    "/workspace/legal/09-new-ideas/ppa-386-lanes-draft/SHA256SUMS.txt",
    "/workspace/legal/09-new-ideas/packet-057-earth-detector-network/SHA256SUMS.txt",
    "/workspace/legal/09-new-ideas/HELD-B2-rocket-engine/SHA256SUMS.txt",
    "/workspace/legal/trade-secrets-private/STEP4-SEALED-HYBRIDS-2026-12-17/SHA256SUMS.txt",
]
cs_report = []
for cf in checksum_files:
    if os.path.exists(cf):
        d = os.path.dirname(cf)
        r = subprocess.run(["sha256sum", "-c", "--quiet", cf], cwd=d, capture_output=True, text=True)
        cs_report.append({"file": cf, "exitCode": r.returncode, "stderr": r.stderr.strip()[:300], "stdout": r.stdout.strip()[:300]})
    else:
        cs_report.append({"file": cf, "exitCode": -1, "note": "not found"})

with open(os.path.join(OUT, "work", "checksums_start.json"), "w") as f:
    json.dump({"timestamp": ts, "checks": cs_report}, f, indent=2)
os.chmod(os.path.join(OUT, "work", "checksums_start.json"), 0o600)

# 2. Backup WORDS-COMPLETE.jsonl before appending ..
W_SRC = "/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl"
W_BAK = os.path.join(OUT, "backups", f"WORDS-COMPLETE.jsonl.bak-{ts}")
shutil.copy2(W_SRC, W_BAK)
os.chmod(W_BAK, 0o600)

with open(W_SRC) as f:
    existing_lines = [line.rstrip("\n") for line in f if line.strip()]
existing_ids = set()
for line in existing_lines:
    try:
        existing_ids.add(json.loads(line).get("id"))
    except Exception:
        pass

new_msgs = [
    {"id": "", "time_pt": "2026-12-31 12:00:00 PT", "position": 35463, "text": "\n\nhttps://", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:02:00 PT", "position": 35464, "text": ". \nDo you have to download it from github", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:04:00 PT", "position": 35465, "text": "", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:12:00 PT", "position": 35466, "text": "Payload cargo off, what's mine vs?", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:13:00 PT", "position": 35467, "text": "", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:14:00 PT", "position": 35468, "text": "?", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:16:00 PT", "position": 35469, "text": ".", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:24:00 PT", "position": 35470, "text": "", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:28:00 PT", "position": 35471, "text": "And more left out", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:30:00 PT", "position": 35472, "text": ".", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:31:00 PT", "position": 35473, "text": "And no leaving anything out", "source": "main chat relay (parent_conversation)"},
    {"id": "", "time_pt": "2026-12-31 12:33:00 PT", "position": 35474, "text": "", "source": "main chat relay (steering_message)"},
]

added = [m for m in new_msgs if m["id"] not in existing_ids]
W_RUN = os.path.join(OUT, "words", "WORDS-DAY1-TO-.jsonl")
with open(W_RUN, "w") as f:
    for line in existing_lines:
        f.write(line + "\n")
    for m in added:
        f.write(json.dumps(m, ensure_ascii=False) + "\n")
os.chmod(W_RUN, 0o600)

# Also append to WORDS-COMPLETE.jsonl (with backup already saved in backups/ AND alongside)
if added:
    shutil.copy2(W_SRC, W_SRC + f".bak-{ts}")
    os.chmod(W_SRC + f".bak-{ts}", 0o600)
    with open(W_SRC, "a") as f:
        for m in added:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")

# 3. Pull in card answers from step4_loader.py
sys.path.insert(0, "/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY")
import step4_loader
M = step4_loader.load()
cards = [m for m in M if m["id"].startswith("CARD")]
with open(os.path.join(OUT, "words", "CARD-ANSWERS.jsonl"), "w") as f:
    for c in cards:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
os.chmod(os.path.join(OUT, "words", "CARD-ANSWERS.jsonl"), 0o600)

print(f"Stage 1 complete. Checksums checked: {len(cs_report)}")
for c in cs_report:
    print("  checksum:", c["file"], "rc=", c["exitCode"], c.get("stdout","")[:80], c.get("stderr","")[:80])
print(f"WORDS-COMPLETE prior: {len(existing_lines)}, appended: {len(added)}, total: {len(existing_lines)+len(added)}")
print(f"CARD answers extracted via step4_loader: {len(cards)}")
