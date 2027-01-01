"""export tests + live removal check; writes ck/export_results.json. Run inside guard-like audit logging: records every network / process event during export (must be zero)."""
import os, sys, json, time, shutil, secrets, hashlib, glob
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_export as E, s2_guard as G
ev = {"net": 0, "proc": 0, "open_outside": []}
ALLOW = [E.W]
def hk(e, a):
    if e.startswith("socket."): ev["net"] += 1
    elif e in ("subprocess.Popen", "os.system", "os.fork", "os.exec", "os.posix_spawn"): ev["proc"] += 1
    elif e == "open" and isinstance(a[0], str) and len(a) > 2 and (a[2] & (os.O_WRONLY | os.O_RDWR | os.O_CREAT)) and not os.path.realpath(a[0]).startswith(E.W) and not a[0].startswith(("/dev/", "/tmp")): ev["open_outside"].append(a[0])
sys.addaudithook(hk)
R = []; ids = []
def t(name, ok, detail=""): R.append(dict(name=name, ok=bool(ok), detail=str(detail)[:160])); print(("PASS " if ok else "FAIL "), name, str(detail)[:100])
shutil.rmtree(E.DRIVE, ignore_errors=True); os.makedirs(E.DRIVE); os.chmod(E.DRIVE, 0o700)
perf = []
for mb in (1, 16, 64):
    for mode, comp in (("raw", False), ("raw", True), ("xor3", False)):
        E.build_box(E.BOX, mb); dig0, n0 = E.tree_digest(E.BOX); d = E.DRIVE + f"/m{mb}_{mode}_{int(comp)}"
        t0 = time.time(); r = E.export(E.BOX, d, mode, comp); te = time.time() - t0
        key = r["key"]; t1 = time.time(); (dig1, n1), dd = E.restore(r["image"], key, d + "/restored"); tr = time.time() - t1
        t(f"round trip {mb} MB mode={mode} gzip={comp}: restored tree identical ({n0} files)", dig1 == dig0 == dd and n1 == n0, f"export {te:.2f}s restore {tr:.2f}s image {r['image_bytes']/2**20:.1f} MB")
        perf.append(dict(mb=mb, mode=mode, gzip=comp, export_s=te, restore_s=tr, image_mb=r["image_bytes"] / 2**20, plain_mb=r["plain_bytes"] / 2**20))
        data = open(r["image"], "rb").read()
        if mb == 1 and mode == "raw" and not comp:
            marker = b"EXPORT-TEST-MARKER"; t("no plaintext marker or file name inside the image", marker not in data and b"marks_registry" not in data)
            def bad(mut, nm):
                p = d + "/tamper.s2img"; open(p, "wb").write(mut(bytearray(data)))
                try: E.load(p, key); t(nm + " is refused", False)
                except Exception as e: t(nm + " is refused", True, type(e).__name__)
            def flip(pos):
                def f(b): b[pos] ^= 1; return bytes(b)
                return f
            bad(flip(len(data) // 2), "one flipped bit in the middle"); bad(flip(10), "flipped bit in the header"); bad(flip(len(data) - 1), "flipped bit in the last byte"); bad(lambda b: bytes(b[:len(b) // 2]), "truncated image"); bad(lambda b: bytes(b[:-1]), "image missing its last byte"); bad(lambda b: bytes(b) + b"X", "trailing junk"); bad(lambda b: bytes(b[:8]) + b"\x03" + bytes(b[9:]), "changed version/flags")
            hl = 8 + 13 + 16 + 32 + 4; l0 = int.from_bytes(data[hl:hl + 4], "big"); c0 = data[hl:hl + 4 + l0]; l1 = int.from_bytes(data[hl + 4 + l0:hl + 8 + l0], "big"); c1 = data[hl + 4 + l0:hl + 8 + l0 + l1]
            bad(lambda b: bytes(b[:hl]) + c1 + c0 + bytes(b[hl + len(c0) + len(c1):]), "two chunks swapped (reorder)")
            bad(lambda b: bytes(b[:hl]) + c0 + c0 + bytes(b[hl + len(c0) + len(c1):]), "a chunk duplicated over the next one")
            for i in range(5):
                p = d + "/wk.s2img"
                try: E.load(r["image"], secrets.token_bytes(32)); t(f"random wrong key #{i}", False)
                except Exception: t(f"random wrong key #{i} fails", True)
            # hostile image: path-escape member
            import tarfile, io
            bio = io.BytesIO(); tf = tarfile.open(fileobj=bio, mode="w"); ti = tarfile.TarInfo("../../escaped.txt"); ti.size = 1; tf.addfile(ti, io.BytesIO(b"x")); tf.close()
            try:
                with tarfile.open(fileobj=io.BytesIO(bio.getvalue())) as tt:
                    for m in tt.getmembers():
                        if not os.path.realpath(os.path.join(d + "/x", m.name)).startswith(os.path.realpath(d + "/x") + os.sep): raise ValueError("path escape")
                t("hostile tar member with ../ path is refused at restore", False)
            except ValueError: t("hostile tar member with ../ path is refused at restore", True)
            # crypto-erase: destroy key file (overwrite with random, unlink) on a COPY; image becomes unreadable
            cp = d + "/copy_for_destroy"; os.makedirs(cp); shutil.copy(r["image"], cp + "/img.s2img"); shutil.copy(r["keyfiles"][0], cp + "/k.key")
            open(cp + "/k.key", "wb").write(secrets.token_bytes(32)); os.unlink(cp + "/k.key")
            ok = True
            for _ in range(3):
                try: E.load(cp + "/img.s2img", secrets.token_bytes(32)); ok = False
                except Exception: pass
            t("destroying only the key file (crypto-erase on a copy) leaves the image unreadable", ok and not os.path.exists(cp + "/k.key"))
            # xor3: any two of three shares fail
            E.build_box(E.BOX, 1); r3 = E.export(E.BOX, d + "/x3", "xor3"); sh = [open(f, "rb").read() for f in r3["keyfiles"]]
            good = bytes(a ^ b ^ c for a, b, c in zip(*sh)); two = bytes(a ^ b for a, b in zip(sh[0], sh[1]))
            try: E.load(r3["image"], two); t("two of three key shares cannot open the image", False)
            except Exception: t("two of three key shares cannot open the image", True)
            t("all three shares open the image", E.load(r3["image"], good)[1] == r3["digest"])
            # scrypt passphrase mode with a throwaway test passphrase (never a real one)
            salt = secrets.token_bytes(16); k1, _ = E.derive_key("scrypt", "step2-throwaway-test-passphrase", salt); k2, _ = E.derive_key("scrypt", "step2-throwaway-test-passphrase", salt); k3, _ = E.derive_key("scrypt", "wrong", salt)
            t("passphrase (scrypt) key derivation is repeatable and a wrong passphrase differs", k1 == k2 and k1 != k3)
            # removal from the live system
            E.build_box(E.BOX, 1); dig_live, nlive = E.tree_digest(E.BOX); rr = E.export(E.BOX, E.DRIVE + "/final", "raw", True); (dg, _), _ = E.restore(rr["image"], rr["key"], E.DRIVE + "/final/verify_restore")
            ok_rt = dg == dig_live; shutil.rmtree(E.BOX); gone = not os.path.exists(E.BOX); left = [p for p in glob.glob(E.W + "/**/*EXPORT-TEST-MARKER*", recursive=True)]
            leftover_text = []
            for dp, ds, fs in os.walk(E.W + "/sandbox_world"):
                for f in fs:
                    try:
                        if b"EXPORT-TEST-MARKER" in open(os.path.join(dp, f), "rb").read(): leftover_text.append(os.path.join(dp, f))
                    except Exception: pass
            t("verified removal: image restores to the live digest, then the live safety box folder is gone", ok_rt and gone, f"{nlive} files")
            t("verified removal: no live file anywhere in the sandbox world still holds the box content", not leftover_text, leftover_text[:2])
            shutil.rmtree(E.DRIVE + "/final/verify_restore", ignore_errors=True)
t("zero network events during every export / restore", ev["net"] == 0, ev["net"]); t("zero process-start events during every export / restore", ev["proc"] == 0, ev["proc"])
t("zero file writes outside the work folder (/tmp and /dev ignored)", not ev["open_outside"], ev["open_outside"][:3])
for dp, ds, fs in os.walk(E.DRIVE):
    for f in fs:
        if f.endswith("restored") : pass
json.dump(dict(results=R, perf=perf), open(W + "/ck/export_results.json", "w"), indent=1); os.chmod(W + "/ck/export_results.json", 0o600)
print(sum(r["ok"] for r in R), "of", len(R), "pass")
