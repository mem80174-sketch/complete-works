#!/usr/bin/env python3
"""md -> html -> pdf (headless chrome). usage: s4_pdf.py in.md out.pdf"""
import sys, os, markdown, subprocess, tempfile
src, out = sys.argv[1:3]; h = markdown.markdown(open(src, errors="replace").read(), extensions=["tables", "fenced_code"])
css = "<style>body{font-family:Arial,sans-serif;font-size:9.5pt;margin:12mm}table{border-collapse:collapse;margin:6px 0;font-size:8pt}td,th{border:1px solid #999;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:17pt}h2{font-size:13pt;border-bottom:1px solid #888}h3{font-size:11pt}code{font-size:8pt}</style>"
t = tempfile.NamedTemporaryFile("w", suffix=".html", delete=False); t.write("<html><head><meta charset='utf-8'>" + css + "</head><body>" + h + "</body></html>"); t.close()
subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + out, "file://" + t.name], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300); os.unlink(t.name); os.chmod(out, 0o600); print(out, os.path.getsize(out))
