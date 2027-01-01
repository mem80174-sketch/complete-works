#!/usr/bin/env python3
"""Static (read-only) scan of EVERY python script in the AI/invention work folders (all fresh-sim-2026-11-16/work-* except this step-2 folder): network / process / dynamic-code / pickle imports and calls, and protected file names. Nothing is run or changed."""
import os, ast, re, json, collections
W = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(W)
BADMOD = {"socket", "requests", "urllib", "urllib.request", "http.client", "ftplib", "smtplib", "telnetlib", "subprocess", "ctypes", "pickle", "marshal", "paramiko", "pexpect", "pty", "multiprocessing.connection"}
BADCALL = {"os.system", "os.popen", "os.execv", "os.execl", "os.spawnl", "eval", "exec", "compile", "__import__"}
PROT = re.compile(r"sealed-|sealed_|claims-|claims_|rb_sealed|design_backup|\.passphrase|id_rsa|\.ssh", re.I)
res = collections.defaultdict(list); nfiles = 0; nlines = 0; per_dir = collections.Counter()
for d in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, d)
    if not os.path.isdir(p) or d == os.path.basename(W) or not d.startswith("work-"): continue
    for dp, dn, fn in os.walk(p):
        dn[:] = [x for x in dn if x not in ("__pycache__",)]
        for f in fn:
            if not f.endswith(".py"): continue
            fp = os.path.join(dp, f); nfiles += 1; per_dir[d] += 1
            try: src = open(fp, errors="replace").read(); nlines += src.count("\n"); tree = ast.parse(src)
            except Exception as e: res[fp].append(("unparsable", type(e).__name__)); continue
            for n in ast.walk(tree):
                if isinstance(n, ast.Import):
                    for a in n.names:
                        if a.name in BADMOD or a.name.split(".")[0] in BADMOD: res[fp].append(("import", a.name, n.lineno))
                elif isinstance(n, ast.ImportFrom) and n.module and (n.module in BADMOD or n.module.split(".")[0] in BADMOD): res[fp].append(("import", n.module, n.lineno))
                elif isinstance(n, ast.Call):
                    f_ = n.func; nm = (f_.id if isinstance(f_, ast.Name) else (ast.unparse(f_) if isinstance(f_, ast.Attribute) else ""))
                    if nm in BADCALL or nm.startswith("subprocess."): res[fp].append(("call", nm, n.lineno))
            if PROT.search(src): res[fp].append(("names-protected-file-pattern", PROT.search(src).group(0), 0))
summary = dict(files=nfiles, lines=nlines, dirs=dict(per_dir), flagged_files=len(res), by_kind=dict(collections.Counter(k[0] + ":" + str(k[1]) for v in res.values() for k in v).most_common(40)))
flag = {os.path.relpath(k, ROOT): v[:6] for k, v in res.items()}
json.dump(dict(summary=summary, flagged=flag), open(W + "/ck/ai_scan.json", "w"), indent=1); os.chmod(W + "/ck/ai_scan.json", 0o600)
print(json.dumps(summary, indent=1)[:3000]); [print(k, v[:3]) for k, v in list(flag.items())[:25]]
