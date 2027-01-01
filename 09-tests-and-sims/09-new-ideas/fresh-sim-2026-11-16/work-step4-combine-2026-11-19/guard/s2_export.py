#!/usr/bin/env python3
""" offline export: the whole safety box (every cloud / box / sandbox folder, core state, marks registry, logs) -> ONE encrypted drive-image file (AES-256-GCM, chunked, authenticated) + a separate key file, then the live copy is removed and the removal verified.
The image file stands in for the removable drive: a human copies it to a physical drive and can destroy the drive (and the key) by hand. Simulation only: nothing is written outside this work folder, no network, no process start. Uses the `cryptography` package (Apache-2.0 / BSD)."""
import os, sys, io, json, time, hashlib, tarfile, struct, secrets, shutil, gzip, itertools
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
MAGIC = b"S2DRIVE1"; CHUNK = 256 * 1024
BOX = W + "/sandbox_world/safetybox"; DRIVE = W + "/OFFLINE-DRIVE-SIM"
def build_box(root, mb=1, seed=7, nest=("temp-cloud-1", "box-1", "temp-cloud-2", "sandbox")):
    """the nested folders with each layer's own copy of the full setup (marks registry, gate table, core state, filters) as  (a) asks"""
    import random; rg = random.Random(seed); shutil.rmtree(root, ignore_errors=True); p = root
    for lvl in nest:
        p = os.path.join(p, lvl); os.makedirs(p + "/setup", exist_ok=True)
        for f, c in (("marks_registry.json", {"marks": ["tag", "hash", "canary", "watermark", "honeyfield", "provenance", "timenonce", "shadowtest"], "layer": lvl}), ("gates.json", {"one_way": True, "layer": lvl}), ("core_state.json", {"bandit": {"x": rg.random()}, "layer": lvl}), ("phantom_filters.json", {"filters": 7, "layer": lvl}), ("shadow_commands.json", {"timeout_s": 0.01, "accel": 10000})):
            open(p + "/setup/" + f, "w").write(json.dumps(c))
        open(p + "/log.txt", "w").write(f"EXPORT-TEST-MARKER-{lvl} " + "x" * 100)
    n = int(mb * 2**20); blobdir = p + "/payload"; os.makedirs(blobdir, exist_ok=True); i = 0
    while n > 0:
        k = min(n, 2**20); open(f"{blobdir}/blob{i}.bin", "wb").write(rg.randbytes(k)); n -= k; i += 1
    return root
def tree_digest(root):
    h = hashlib.sha256(); files = []
    for d, ds, fs in os.walk(root):
        ds.sort()
        for f in sorted(fs): files.append(os.path.join(d, f))
    for f in files: h.update(os.path.relpath(f, root).encode() + b"\0" + hashlib.sha256(open(f, "rb").read()).digest())
    return h.hexdigest(), len(files)
def pack(root, compress=False):
    bio = io.BytesIO()
    with tarfile.open(fileobj=bio, mode="w") as tf:
        for d, ds, fs in os.walk(root):
            ds.sort()
            for f in sorted(fs):
                p = os.path.join(d, f); ti = tf.gettarinfo(p, os.path.relpath(p, root)); ti.mtime = 0; ti.uid = ti.gid = 0; ti.uname = ti.gname = ""; ti.mode = 0o600
                with open(p, "rb") as fh: tf.addfile(ti, fh)
    raw = bio.getvalue(); return gzip.compress(raw, 6, mtime=0) if compress else raw
def derive_key(mode, secret=None, salt=None):
    if mode == "raw": return secrets.token_bytes(32), None
    if mode == "xor3":
        k = secrets.token_bytes(32); a, b = secrets.token_bytes(32), secrets.token_bytes(32); c = bytes(x ^ y ^ z for x, y, z in zip(k, a, b)); return k, [a, b, c]
    if mode == "scrypt": return Scrypt(salt=salt, length=32, n=2**14, r=8, p=1).derive(secret.encode()), None
def export(root, outdir, mode="raw", compress=False, secret=None):
    os.makedirs(outdir, exist_ok=True); salt = secrets.token_bytes(16); dig, nfiles = tree_digest(root); data = pack(root, compress)
    key, parts = derive_key(mode, secret, salt); aes = AESGCM(key); prefix = secrets.token_bytes(4); n = (len(data) + CHUNK - 1) // CHUNK or 1
    hdr = MAGIC + struct.pack(">BIQ", 1 | (2 if compress else 0), n, len(data)) + salt + bytes.fromhex(dig) + prefix
    hh = hashlib.sha256(hdr).digest(); out = [hdr]
    for i in range(n):
        ct = aes.encrypt(prefix + struct.pack(">Q", i), data[i * CHUNK:(i + 1) * CHUNK], hh + struct.pack(">II", i, n)); out.append(struct.pack(">I", len(ct)) + ct)
    img = outdir + f"/safetybox-{mode}{'-gz' if compress else ''}.s2img"; open(img, "wb").write(b"".join(out))
    keyfiles = []
    if mode == "raw": open(outdir + "/KEY-raw.key", "wb").write(key); keyfiles = [outdir + "/KEY-raw.key"]
    elif mode == "xor3":
        for i, pt in enumerate(parts): open(outdir + f"/KEY-share{i+1}of3.key", "wb").write(pt); keyfiles.append(outdir + f"/KEY-share{i+1}of3.key")
    for f in keyfiles + [img]: os.chmod(f, 0o600)
    return dict(image=img, keyfiles=keyfiles, key=key, files=nfiles, digest=dig, plain_bytes=len(data), image_bytes=os.path.getsize(img), chunks=n)
def load(img, key):
    b = open(img, "rb").read(); assert b[:8] == MAGIC, "bad magic"
    flags, n, total = struct.unpack(">BIQ", b[8:21]); hl = 8 + 13 + 16 + 32 + 4; hdr = b[:hl]; prefix = hdr[-4:]; dig = hdr[8 + 13 + 16:8 + 13 + 16 + 32].hex(); hh = hashlib.sha256(hdr).digest(); aes = AESGCM(key); pos = hl; parts = []
    for i in range(n):
        if pos + 4 > len(b): raise ValueError("truncated image")
        ln = struct.unpack(">I", b[pos:pos + 4])[0]; ct = b[pos + 4:pos + 4 + ln]; pos += 4 + ln
        if len(ct) != ln: raise ValueError("truncated chunk")
        parts.append(aes.decrypt(prefix + struct.pack(">Q", i), ct, hh + struct.pack(">II", i, n)))
    if pos != len(b): raise ValueError("trailing bytes after the last chunk")
    data = b"".join(parts)
    if len(data) != total: raise ValueError("length mismatch")
    return gzip.decompress(data) if flags & 2 else data, dig
def restore(img, key, dest):
    data, dig = load(img, key); shutil.rmtree(dest, ignore_errors=True); os.makedirs(dest)
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        for m in tf.getmembers():
            tgt = os.path.realpath(os.path.join(dest, m.name))
            if not tgt.startswith(os.path.realpath(dest) + os.sep): raise ValueError("path escape in image")      # a hostile image must not write outside the restore folder
        tf.extractall(dest, filter="data")
    return tree_digest(dest), dig
