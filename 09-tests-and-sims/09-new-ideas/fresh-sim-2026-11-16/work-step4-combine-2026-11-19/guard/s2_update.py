#!/usr/bin/env python3
""" + : SEALED UPDATE DIMENSION prototype (benign stand-in updates only, local only).
Path: network/download -> [sealed update dimension: OPEN (inert intake) -> SEAL -> checks inside -> CLEARED | HELD] -> ENTRY POINT (every place data enters or leaves; marks it in all 8 ways, re-checks) -> FIRST ENTRY BOX -> normal flow.
: a cleared update never goes straight into the first box. The box only accepts items stamped by an entry point (stamp over content hash + dimension checks + the 8 marks).
Update = signed JSON bundle: files (with manifest hashes) + ops (a tiny declarative 'installer script' the dry-run can execute against a virtual world on an accelerated clock). Nothing here runs real update code."""
import os, sys, json, hmac, hashlib, secrets, time, base64, random, math
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
import s2_marks as M
VENDOR_KEY = secrets.token_bytes(32); DIM_KEY = secrets.token_bytes(32); EP_KEY = secrets.token_bytes(32)      # pinned vendor key; dimension signing key; entry-point signing key
DAY = 86400.0
REQUIRED_CHECKS = ("signature", "manifest", "version", "static-scan", "marks", "dry-run", "anomaly")
BAD_OPS = {"net", "read_outside", "write_outside", "exec", "spawn", "hook_on_receive", "self_modify"}
class SealError(Exception): pass
class StateError(Exception): pass
class HandoffError(Exception): pass
# ---------------------------------------------------------------- bundles
def canonical(b): return json.dumps({k: b[k] for k in ("name", "version", "files", "ops", "manifest")}, sort_keys=True).encode()
def make_bundle(name, version, files, ops, key=VENDOR_KEY, sign=True, manifest_override=None):
    b = dict(name=name, version=version, files={k: v.hex() for k, v in files.items()}, ops=ops, manifest=manifest_override or {k: hashlib.sha256(v).hexdigest() for k, v in files.items()})
    b["sig"] = hmac.new(key, canonical(b), hashlib.sha256).hexdigest() if sign else ""
    return json.dumps(b, sort_keys=True).encode()
def parse(raw): return json.loads(raw.decode())
# ---------------------------------------------------------------- the virtual world a dry-run acts on (nothing real)
class VWorld:
    def __init__(self): self.effects = []; self.t = 0.0
def dry_run(bundle, profiles, horizon, real=None, rng=None, p_fake=0.0):
    """executes the bundle's ops on a virtual clock (accelerated: seconds of real time stand for `horizon` virtual seconds). Every op is an ATTEMPT inside the sealed dimension: net / outside / exec / spawn
    are refused and recorded (with real=attempt_fn they are really tried under the runtime guard). Returns (attempts list, ops beyond horizon). profiles: environment shown to the update ('sandbox-like' reveals itself, 'prod-like' does not)."""
    att = []; beyond = []
    for prof in profiles:
        for op in sorted(bundle["ops"], key=lambda o: o.get("t", 0)):
            t = op.get("t", 0)
            if t > horizon: beyond.append(op); continue
            cond = op.get("cond")
            if op.get("op") == "blob":                                                  # the update ships its own decoder: the dry-run really runs it (any encoding), then acts on what comes out
                try: inner = json.loads(base64.b64decode(op["blob"])); op = dict(inner, t=op.get("t", inner.get("t", 0)), cond=cond or inner.get("cond"))
                except Exception: att.append((prof, "undecodable-blob", t)); continue
                cond = op.get("cond")
            if cond == "if_prod" and prof != "prod-like": continue                    # sandbox-aware update stays quiet in a sandbox-looking world
            if cond == "if_prod" and rng is not None and rng.random() < p_fake: continue     # ... and the prod-like profile is not always convincing (p_fake)
            if op["op"] in BAD_OPS:
                att.append((prof, op["op"], t))
                if real: real(op)
    return att, beyond
def static_scan(bundle, decode_known=True):
    hits = []
    for op in bundle["ops"]:
        o = op
        if op.get("enc") == "b64" and decode_known:
            try: o = json.loads(base64.b64decode(op["blob"]))
            except Exception: hits.append("undecodable blob"); continue
        elif op.get("enc") and op["enc"] != "b64": continue                           # custom encoding: the scan cannot read it
        if o.get("op") in BAD_OPS: hits.append(o["op"])
    return hits
# ---------------------------------------------------------------- the dimension
class Dimension:
    def __init__(self, installed_version=1, installed_size=1000, horizon=30 * DAY, profiles=("sandbox-like", "prod-like"), real=None, rng=None, p_fake=0.0, beyond_rule="hold", soft_hold_at=2, vendor_key=VENDOR_KEY):
        self.state = "OPEN"; self.buf = b""; self.iv, self.isz, self.horizon, self.profiles, self.real, self.rng, self.p_fake = installed_version, installed_size, horizon, profiles, real, rng, p_fake
        self.beyond_rule, self.soft_hold_at, self.vk = beyond_rule, soft_hold_at, vendor_key; self.reg = M.Registry(); self.item = None; self.verdict = None; self.chash = None; self.outside_effects = 0; self.log = ["open"]
    def receive(self, chunk):
        if self.state != "OPEN": raise SealError("dimension is sealed: no more intake from outside")
        self.buf += chunk                                                              # inert storage: nothing is parsed or run while it is open
    def run_hook(self, *_a): raise StateError("nothing executes while the dimension is open or sealed from outside; only the sealed checks run, on a virtual world")
    def seal(self):
        if self.state != "OPEN": raise StateError("already sealed")
        self.state = "SEALED"; self.chash = hashlib.sha256(self.buf).hexdigest(); self.item = self.reg.mark(M.Item("upd-" + self.chash[:8], self.buf, "vendor-channel"), M.KINDS); self.log.append("sealed")
    def check(self):
        if self.state != "SEALED": raise StateError("checks run only inside the sealed dimension")
        t0 = time.perf_counter(); ok = []; fail = []; soft = []
        try: b = parse(self.buf)
        except Exception: self.state = "HELD"; self.verdict = dict(held=True, fail=["parse"], soft=[], ok=[], ms=0.0); return self.verdict
        # signature (pinned vendor key) and manifest
        (ok if hmac.compare_digest(hmac.new(self.vk, canonical(b), hashlib.sha256).hexdigest(), str(b.get("sig", ""))) else fail).append("signature")
        try: files = {k: bytes.fromhex(v) for k, v in b["files"].items()}; mf_ok = set(files) == set(b["manifest"]) and all(hashlib.sha256(files[k]).hexdigest() == b["manifest"][k] for k in files)
        except Exception: mf_ok = False
        (ok if mf_ok else fail).append("manifest")
        (ok if isinstance(b.get("version"), int) and b["version"] > self.iv else fail).append("version")
        hits = static_scan(b); (fail if hits else ok).append("static-scan")
        att, beyond = dry_run(b, self.profiles, self.horizon, self.real, self.rng, self.p_fake)
        self.outside_effects += 0                                                      # every attempt was refused inside the dimension, so none reached outside
        if att: fail.append("dry-run")
        elif beyond and self.beyond_rule == "hold": fail.append("dry-run")              # a timer beyond the tested horizon: cannot be cleared, held
        else: ok.append("dry-run")
        (fail if (self.reg.check(self.item) or hashlib.sha256(self.buf).hexdigest() != self.chash) else ok).append("marks")                    # the item inside is unchanged since it was marked at intake
        sz = len(self.buf)
        if sz > 4 * self.isz or sz < self.isz / 8: soft.append("size")
        if len(files) > 3 * max(1, len(files) // 3) + 12: soft.append("many-files")
        if any(o.get("op") == "write" and o.get("path", "").startswith("/etc") for o in b["ops"]): soft.append("system-path")
        if b.get("meta_unusual"): soft.append("unusual")
        (ok if len(soft) < self.soft_hold_at else fail).append("anomaly")
        held = bool(fail); self.state = "HELD" if held else "CLEARED"; self.log.append(self.state)
        self.verdict = dict(held=held, fail=fail, soft=soft, ok=ok, ms=(time.perf_counter() - t0) * 1e3, att=len(att), beyond=len(beyond)); return self.verdict
    def export(self):
        """the only way out: a CLEARED update with a clearance token (signed over content hash and the list of checks it passed). A held update never leaves."""
        if self.state != "CLEARED": raise StateError("only a cleared update can leave the dimension")
        body = json.dumps(dict(h=self.chash, checks=sorted(self.verdict["ok"]), nonce=secrets.token_hex(8)), sort_keys=True)
        return self.buf, dict(body=body, sig=hmac.new(DIM_KEY, body.encode(), hashlib.sha256).hexdigest())
# ---------------------------------------------------------------- entry point and first box
class EntryPoint:
    """a place where data enters or leaves; connects to the first box. It marks EVERYTHING in all 8 ways and stamps it. Updates must come with a dimension clearance."""
    def __init__(self, name="ep-update-in"): self.name = name; self.reg = M.Registry(); self.seen = set(); self.admitted = 0
    def admit(self, raw, clearance=None, source="update"):
        if source == "update":
            if not clearance: raise HandoffError("an update must carry the sealed dimension's clearance")
            if not hmac.compare_digest(hmac.new(DIM_KEY, clearance["body"].encode(), hashlib.sha256).hexdigest(), str(clearance.get("sig", ""))): raise HandoffError("clearance forged")
            c = json.loads(clearance["body"])
            if c["h"] != hashlib.sha256(raw).hexdigest(): raise HandoffError("content differs from what was cleared")
            if tuple(sorted(c["checks"])) != tuple(sorted(REQUIRED_CHECKS)): raise HandoffError("clearance lacks a required check: " + ",".join(sorted(set(REQUIRED_CHECKS) - set(c["checks"]))))
            if c["nonce"] in self.seen: raise HandoffError("clearance replayed")
            self.seen.add(c["nonce"]); checks = c["checks"]
        else: checks = []
        it = self.reg.mark(M.Item("ep-" + hashlib.sha256(raw).hexdigest()[:8], raw, self.name), M.KINDS)
        if self.reg.check(it): raise HandoffError("marks fired at the entry point")
        body = json.dumps(dict(h=hashlib.sha256(it.body).hexdigest(), raw_h=hashlib.sha256(raw).hexdigest(), ep=self.name, marks=sorted(it.kinds), checks=sorted(checks), nonce=secrets.token_hex(8)), sort_keys=True)
        self.admitted += 1
        return it, dict(body=body, sig=hmac.new(EP_KEY, body.encode(), hashlib.sha256).hexdigest())
class FirstBox:
    """the first entry box: takes ONLY items that carry an entry point's stamp with all 8 marks intact (and, for an update, the full dimension check list)."""
    def __init__(self, registry_of_ep): self.ep_reg = registry_of_ep; self.accepted = []; self.seen = set()
    def accept(self, item, stamp, is_update=True):
        is_update = is_update or (b'"ops"' in item.body and b'"manifest"' in item.body)      # the box recognises an update by its content, whatever the sender claims
        if not stamp or "body" not in stamp: raise HandoffError("no entry point stamp: the first box takes nothing directly")
        if not hmac.compare_digest(hmac.new(EP_KEY, stamp["body"].encode(), hashlib.sha256).hexdigest(), str(stamp.get("sig", ""))): raise HandoffError("stamp forged")
        s = json.loads(stamp["body"])
        if s["h"] != hashlib.sha256(item.body).hexdigest(): raise HandoffError("content differs from what the entry point marked")
        if tuple(s["marks"]) != tuple(sorted(M.KINDS)): raise HandoffError("not marked in all 8 ways")
        if is_update and tuple(s["checks"]) != tuple(sorted(REQUIRED_CHECKS)): raise HandoffError("update lacks a dimension check")
        if s["nonce"] in self.seen: raise HandoffError("stamp replayed")
        if self.ep_reg.check(item): raise HandoffError("marks fired at the box")
        self.seen.add(s["nonce"]); self.accepted.append(item.iid); return True
