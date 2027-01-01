"""Syldrun knowledge pack (offline). Data: ./data/*.json built from public sources (see build_pack.py in the step-2 folder; NIST CODATA 2022, NIST/IUPAC atomic weights, PubChem, NIST WebBook, MITRE ATT&CK/CWE, OWASP, SPDX; all public domain or permissive/CC-BY-SA noted in LICENSES-NOTE).
RUNTIME RULES: standard library only, no network, read-only access to its own data folder, integrity manifest checked on load. Every datum carries a grade: G2 = two independent sources agree, G1 = one source (flagged, not used by default)."""
import json, os, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "data")
NETWORK_USED = False
LICENSES_NOTE = "Facts/numbers are not copyrightable; NIST data public domain (US Gov); PubChem public domain; MITRE ATT&CK and CWE: free licence to use with attribution; OWASP: CC-BY-SA lists (names only kept); SPDX: CC0 list; Wikipedia text NOT copied, only numeric facts cross-checked."
_cache = {}
def manifest():
    """sha256 of every data file (used by the integrity self-test; the builder writes MANIFEST.json)."""
    return {f: hashlib.sha256(open(os.path.join(DATA, f), "rb").read()).hexdigest() for f in sorted(os.listdir(DATA)) if f.endswith(".json") and f != "MANIFEST.json"}
def seal():
    p = os.path.join(DATA, "MANIFEST.json"); open(p, "w").write(json.dumps(manifest(), indent=1, sort_keys=True)); os.chmod(p, 0o600)
def verify():
    p = os.path.join(DATA, "MANIFEST.json"); m = json.load(open(p)); return manifest() == m
def data(name):
    if name not in _cache:
        if not name.isidentifier(): raise ValueError("bad name")
        if not verify(): raise RuntimeError("knowledge pack integrity check failed")
        _cache[name] = json.load(open(os.path.join(DATA, name + ".json")))
    return _cache[name]
