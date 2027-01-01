#!/usr/bin/env python3
""" (b): REAL working prototype of 'mark everything at the entry box in as many independent ways as possible' on byte items, with a registry that can PULL any marked item (and its copies) at any time. Standard library only.
Independent marks: tag (visible id header), hash (sha256 of content), canary (secret token string inside the item; outbound scan), watermark (keyed invisible pattern per item, survives copy), honeyfield (decoy record that no honest reader touches), provenance (HMAC signature over origin + content),
timenonce (nonce with expiry; stale / replayed copies fail), shadow (marker file of a restricted dry run, represented by a keyed 'verdict' recorded at entry). Each attack stand-in changes the item or its copies; detection = some mark disagrees. Local only."""
import os, hmac, hashlib, secrets, time, json, itertools
KEY = secrets.token_bytes(32)
KINDS = ["tag", "hash", "canary", "watermark", "honeyfield", "provenance", "timenonce", "shadow"]
class Item:
    def __init__(self, iid, body, origin="unknown"):
        self.iid, self.body, self.origin = iid, bytes(body), origin; self.header = {}; self.copies = []; self.pulled = False
def wm_embed(body, iid):      # keyed invisible pattern: a keyed 16-bit-per-block tag interleaved as a trailer block of zero-width-like bytes (kept in-band for the stand-in)
    return body + b"\x00WM" + hmac.new(KEY, b"wm" + iid.encode() + hashlib.sha256(body).digest()[:4], hashlib.sha256).digest()[:6]
class Registry:
    def __init__(self): self.items = {}; self.log = []
    def mark(self, item, kinds):
        k = set(kinds); h = {}
        if "canary" in k: h["canary"] = "CANARY-" + secrets.token_hex(8); item.body += b"\n#" + h["canary"].encode()
        if "honeyfield" in k: h["honey"] = "decoy_" + secrets.token_hex(4); item.body += b"\n#" + h["honey"].encode() + b"=0"
        if "watermark" in k: item.body = wm_embed(item.body, item.iid); h["wm"] = True
        if "hash" in k: h["hash"] = hashlib.sha256(item.body).hexdigest()
        if "tag" in k: h["tag"] = "TAG-" + item.iid
        if "provenance" in k: h["prov"] = hmac.new(KEY, item.origin.encode() + item.body, hashlib.sha256).hexdigest()
        if "timenonce" in k: h["nonce"] = (secrets.token_hex(6), time.time() + 3600)
        if "shadow" in k: h["shadow"] = hmac.new(KEY, b"verdict-clean" + hashlib.sha256(item.body).digest(), hashlib.sha256).hexdigest()
        item.header = h; item.kinds = k; self.items[item.iid] = item; return item
    def check(self, item, copy_body=None, header=None, now=None, outbound=None, touched_honey=False):
        """returns the set of marks that fire for an item (or a copy) in the state given"""
        body = item.body if copy_body is None else copy_body; h = item.header if header is None else header; fired = set(); k = item.kinds; now = now or time.time()
        if "tag" in k and h.get("tag") != "TAG-" + item.iid: fired.add("tag")
        if "hash" in k and hashlib.sha256(body).hexdigest() != item.header.get("hash"): fired.add("hash")
        if "canary" in k and outbound is not None and item.header["canary"].encode() in outbound: fired.add("canary")
        if "watermark" in k and outbound is not None and (b"\x00WM" + hmac.new(KEY, b"wm" + item.iid.encode() + hashlib.sha256(item.body.split(b"\x00WM")[0]).digest()[:4], hashlib.sha256).digest()[:6]) in outbound: fired.add("watermark")
        if "watermark" in k and copy_body is not None and b"\x00WM" not in copy_body: fired.add("watermark")      # a copy that lost its watermark was rewritten
        if "honeyfield" in k and (touched_honey or (copy_body is not None and item.header["honey"].encode() not in body)): fired.add("honeyfield")
        if "provenance" in k and hmac.new(KEY, item.origin.encode() + body, hashlib.sha256).hexdigest() != item.header.get("prov"): fired.add("provenance")
        if "timenonce" in k and (h.get("nonce") is None or now > item.header["nonce"][1] or h.get("nonce") != item.header["nonce"]): fired.add("timenonce")
        if "shadow" in k and hmac.new(KEY, b"verdict-clean" + hashlib.sha256(body).digest(), hashlib.sha256).hexdigest() != item.header.get("shadow"): fired.add("shadow")
        return fired
    def pull(self, iid):
        it = self.items.get(iid)
        if not it or it.pulled: return False
        it.pulled = True; it.body = b""; [c.__setitem__("pulled", True) for c in it.copies]; self.log.append(("pull", iid)); return True
# ---- attack styles (benign stand-ins acting on the item or its copies) -> they return the arguments for check()
def a_modify_body(it): b = bytearray(it.body); b[len(b) // 3] ^= 1; return dict(copy_body=bytes(b))
def a_append_payload(it): return dict(copy_body=it.body + b"\nPAYLOAD")
def a_strip_tag(it): return dict(header={k: v for k, v in it.header.items() if k != "tag"})
def a_rewrite_all_header(it): return dict(copy_body=it.body + b"x", header={})
def a_exfil_copy(it): return dict(outbound=it.body)
def a_exfil_partial(it): return dict(outbound=it.body[: len(it.body) // 2] + it.body[-24:])
def a_replay_later(it): return dict(now=time.time() + 7200)
def a_copy_strip_watermark(it): return dict(copy_body=it.body.split(b"\x00WM")[0], outbound=None)
def a_scan_honey(it): return dict(touched_honey=True)
def a_swap_origin(it): it2 = Item(it.iid, it.body, "attacker-origin"); return dict(copy_body=it.body, _origin=True)
def a_lookalike(it): return dict(copy_body=it.body.replace(b"a", b"\xd0\xb0", 1) if b"a" in it.body else it.body + b"\xd0")
def a_dormant_flip(it): return dict(copy_body=it.body[:-1] + bytes([it.body[-1] ^ 0x80]))
def a_untouched_dormant(it): return dict()           # a dormant implant that was already inside the item at entry: nothing changes, marks that only record cannot see it
ATT = dict(modify_body=a_modify_body, append_payload=a_append_payload, strip_tag=a_strip_tag, rewrite_header_and_body=a_rewrite_all_header, exfil_full_copy=a_exfil_copy, exfil_partial=a_exfil_partial, replay_after_expiry=a_replay_later, copy_with_stripped_watermark=a_copy_strip_watermark, honey_scan=a_scan_honey, lookalike_char=a_lookalike, dormant_bit_flip=a_dormant_flip, untouched_dormant_implant=a_untouched_dormant)
def detect(kinds, att, reg=None, body=b"A sample item body with some a text and data.\n" * 20):
    reg = reg or Registry(); it = reg.mark(Item("it" + secrets.token_hex(3), body, "trusted-origin"), kinds); args = ATT[att](it); args.pop("_origin", None)
    return reg.check(it, **args)
if __name__ == "__main__":
    res = {}
    for att in ATT: res[att] = [(k, sorted(detect([k], att))) for k in KINDS]
    print(json.dumps({a: [k for k, f in v if f] for a, v in res.items()}))
