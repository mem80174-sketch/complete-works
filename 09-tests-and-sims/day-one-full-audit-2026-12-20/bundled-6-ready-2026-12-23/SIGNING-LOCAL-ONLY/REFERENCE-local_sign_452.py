import os, html, urllib.parse
from http.server import HTTPServer, BaseHTTPRequestHandler
import pymupdf

BASE = "/workspace/legal/09-new-ideas/catcher-v2-planetary-ppa-452"
IN_15A = os.path.join(BASE, "PTO-SB-15A-452-UNSIGNED.pdf")
IN_16  = os.path.join(BASE, "PTO-SB-16-452-UNSIGNED.pdf")
OUT_15A = os.path.join(BASE, "PTO-SB-15A-452-SIGNED.pdf")
OUT_16  = os.path.join(BASE, "PTO-SB-16-452-SIGNED.pdf")

FORM_HTML = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Sign #452 USPTO Forms (Local Only)</title>
<style>
  body { font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 28px; }
  .card { max-width: 720px; margin: 0 auto; background: #1e293b; border: 1px solid #334155; border-radius: 14px; padding: 26px 30px; }
  h1 { margin: 0 0 8px 0; font-size: 22px; color: #38bdf8; }
  .meta { font-size: 13px; color: #cbd5e1; margin-bottom: 18px; line-height: 1.5; }
  .sec { background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 16px 18px; margin-bottom: 16px; }
  .sec h2 { margin: 0 0 10px 0; font-size: 16px; color: #e2e8f0; }
  label { display: block; font-size: 13px; color: #94a3b8; margin-bottom: 5px; }
  input[type=text] { width: 100%; box-sizing: border-box; font-size: 18px; padding: 10px 12px; border-radius: 8px; border: 1px solid #475569; background: #1e293b; color: #ffffff; margin-bottom: 12px; }
  .row { display: grid; grid-template-columns: 2fr 1fr; gap: 14px; }
  button { width: 100%; font-size: 18px; font-weight: 700; padding: 14px; border: none; border-radius: 10px; background: #22c55e; color: #052e16; cursor: pointer; }
  button:hover { background: #16a34a; }
  .note { font-size: 12px; color: #94a3b8; margin-top: 12px; text-align: center; }
</style>
</head>
<body>
<div class="card">
  <h1>Local USPTO One-Pass Signing - #452 Catcher v2</h1>
  <div class="meta">
    <strong>Title:</strong> MODULAR SPLIT-ARCH PLANETARY VEHICLE CATCHER, ORBITAL SELF-DEPLOYMENT SYSTEM, ZERO-BOIL-OFF SOLAR PROPELLANT DEPOT, AND AUTONOMOUS REGOLITH CONSTRUCTION ARCHITECTURE<br>
    <strong>Docket:</strong> ROW-452-CATCHER-V2-MOON-MARS &nbsp;|&nbsp; <strong>Customer No.:</strong> 0 &nbsp;|&nbsp; <strong>Sheets:</strong> 15 spec + 11 drawings (31 total, $65.00 Micro Entity)<br>
    <strong>Privacy:</strong> Running strictly locally on 127.0.0.1 (no external tunnel). Type your USPTO S-signature (e.g. <code>/the project/</code>) in both boxes below.
  </div>
  <form method="POST" action="/sign">
    <div class="sec">
      <h2>1. PTO/SB/15A - Certification of Micro Entity Status (Gross Income Basis)</h2>
      <div class="row">
        <div>
          <label for="sig15a">Your USPTO S-Signature</label>
          <input id="sig15a" name="sig15a" type="text" required placeholder="/the project/" autocomplete="off">
        </div>
        <div>
          <label for="date15a">Date (MM/DD/YYYY)</label>
          <input id="date15a" name="date15a" type="text" required value="12/22/2026">
        </div>
      </div>
    </div>
    <div class="sec">
      <h2>2. PTO/SB/16 - Provisional Application for Patent Cover Sheet</h2>
      <div class="row">
        <div>
          <label for="sig16">Your USPTO S-Signature</label>
          <input id="sig16" name="sig16" type="text" required placeholder="/the project/" autocomplete="off">
        </div>
        <div>
          <label for="date16">Date (MM/DD/YYYY)</label>
          <input id="date16" name="date16" type="text" required value="12/22/2026">
        </div>
      </div>
    </div>
    <button type="submit">Save Both Signed PDFs</button>
    <div class="note">After saving, tap "Hand back to agent" so I can verify both signed PDFs and stage #452 in USPTO Patent Center.</div>
  </form>
</div>
</body>
</html>
"""

def fill_and_save(in_path, out_path, page_idx, sig_field, date_field, sig_val, date_val):
    doc = pymupdf.open(in_path)
    page = doc[page_idx]
    for w in page.widgets():
        if w.field_name == sig_field:
            w.field_value = sig_val
            w.update()
        elif w.field_name == date_field:
            w.field_value = date_val
            w.update()
    doc.save(out_path, deflate=True)
    doc.close()
    os.chmod(out_path, 0o600)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(FORM_HTML.encode("utf-8"))

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length).decode("utf-8")
        params = urllib.parse.parse_qs(body)
        s15a = params.get("sig15a", [""])[0].strip()
        d15a = params.get("date15a", ["12/22/2026"])[0].strip()
        s16  = params.get("sig16", [""])[0].strip()
        d16  = params.get("date16", ["12/22/2026"])[0].strip()
        if not s15a or not s16:
            self.send_response(400)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.end_headers()
            self.wfile.write(b"Both signatures are required.")
            return
        fill_and_save(IN_15A, OUT_15A, 0, "Signature", "Date", s15a, d15a)
        fill_and_save(IN_16, OUT_16, 1, "signature", "DATE", s16, d16)
        done = (
            "<!doctype html><html><head><meta charset='utf-8'><title>Signed</title>"
            "<style>body{font-family:system-ui,sans-serif;background:#0f172a;color:#f8fafc;padding:40px;}"
            ".box{max-width:640px;margin:0 auto;background:#1e293b;border:2px solid #22c55e;border-radius:14px;padding:28px;}"
            "h1{color:#4ade80;margin-top:0;}</style></head><body><div class='box'>"
            "<h1>Both #452 Forms Signed & Saved!</h1>"
            f"<p><strong>PTO/SB/15A:</strong> {html.escape(s15a)} ({html.escape(d15a)})</p>"
            f"<p><strong>PTO/SB/16:</strong> {html.escape(s16)} ({html.escape(d16)})</p>"
            "<p style='font-size:18px;color:#38bdf8;'><strong>Tap \"Hand back to agent\" now</strong> so I can inspect both signed PDFs and stage #452 in USPTO Patent Center.</p>"
            "</div></body></html>"
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(done.encode("utf-8"))

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8752), Handler).serve_forever()
