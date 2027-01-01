#!/usr/bin/env python3
"""
Local-only one-pass signing page for BUNDLE-05 (with 452M) and BUNDLE-06.
Modeled on the #452 local signer (/tmp/local_sign_452.py): binds ONLY to 127.0.0.1,
no external tunnel. It writes nothing until project types the S-signature and
submits the page the owner. Signed copies are saved next to the unsigned forms with
a -SIGNED suffix; the unsigned originals are never modified.
Launch:  python3 local_sign_b5_b6.py     then open  http://127.0.0.1:8756/
"""
import os, html, urllib.parse, datetime
from http.server import HTTPServer, BaseHTTPRequestHandler
import pymupdf

ROOT = "/workspace/legal/day-one-full-audit-2026-12-20/bundled-6-ready-2026-12-23"
B5 = os.path.join(ROOT, "BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M")
B6 = os.path.join(ROOT, "BUNDLE-06-MYSTERIUM-NUC-001")
FORMS = [
    ("b5_15a", "BUNDLE-05 PTO/SB/15A (Micro Entity)",
     os.path.join(B5, "03-BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M-PTO-SB-15A-UNSIGNED.pdf"),
     os.path.join(B5, "03-BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M-PTO-SB-15A-SIGNED.pdf"), 0, "Signature", "Date"),
    ("b5_16", "BUNDLE-05 PTO/SB/16 (Provisional Cover Sheet)",
     os.path.join(B5, "04-BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M-PTO-SB-16-UNSIGNED.pdf"),
     os.path.join(B5, "04-BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR-452M-PTO-SB-16-SIGNED.pdf"), 1, "signature", "DATE"),
    ("b6_15a", "BUNDLE-06 PTO/SB/15A (Micro Entity)",
     os.path.join(B6, "03-BUNDLE-06-MYSTERIUM-NUC-001-PTO-SB-15A-UNSIGNED.pdf"),
     os.path.join(B6, "03-BUNDLE-06-MYSTERIUM-NUC-001-PTO-SB-15A-SIGNED.pdf"), 0, "Signature", "Date"),
    ("b6_16", "BUNDLE-06 PTO/SB/16 (Provisional Cover Sheet)",
     os.path.join(B6, "04-BUNDLE-06-MYSTERIUM-NUC-001-PTO-SB-16-UNSIGNED.pdf"),
     os.path.join(B6, "04-BUNDLE-06-MYSTERIUM-NUC-001-PTO-SB-16-SIGNED.pdf"), 1, "signature", "DATE"),
    ("aia122_fsb", "64/205,050 (PPA-FS-B) PTO/AIA/122 (Change of Correspondence Address -> CN REDACTED_CUSTOMER_NUMBER)",
     os.path.join(ROOT, "AIA-122-64-205050-PPA-FS-B-UNSIGNED.pdf"),
     os.path.join(ROOT, "AIA-122-64-205050-PPA-FS-B-SIGNED.pdf"), 0, "Signature", "Date"),
]

def sections:
    today = datetime.date.today.strftime("%m/%d/%Y")
    out = []
    for key, label, *_ in FORMS:
        out.append(f"""
    <div class="sec">
      <h2>{html.escape(label)}</h2>
      <div class="row">
        <div>
          <label for="sig_{key}">Your USPTO S-Signature</label>
          <input id="sig_{key}" name="sig_{key}" type="text" required placeholder="/the project/" autocomplete="off">
        </div>
        <div>
          <label for="date_{key}">Date (MM/DD/YYYY)</label>
          <input id="date_{key}" name="date_{key}" type="text" required value="{today}">
        </div>
      </div>
    </div>""")
    return "".join(out)

def page_html:
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Sign BUNDLE-05 and BUNDLE-06 USPTO Forms (Local Only)</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #0f172a; color: #f8fafc; margin: 0; padding: 28px; }}
  .card {{ max-width: 760px; margin: 0 auto; background: #1e293b; border: 1px solid #334155; border-radius: 14px; padding: 26px 30px; }}
  h1 {{ margin: 0 0 8px 0; font-size: 22px; color: #38bdf8; }}
  .meta {{ font-size: 13px; color: #cbd5e1; margin-bottom: 18px; line-height: 1.5; }}
  .sec {{ background: #0f172a; border: 1px solid #334155; border-radius: 10px; padding: 16px 18px; margin-bottom: 16px; }}
  .sec h2 {{ margin: 0 0 10px 0; font-size: 16px; color: #e2e8f0; }}
  label {{ display: block; font-size: 13px; color: #94a3b8; margin-bottom: 5px; }}
  input[type=text] {{ width: 100%; box-sizing: border-box; font-size: 18px; padding: 10px 12px; border-radius: 8px; border: 1px solid #475569; background: #1e293b; color: #ffffff; margin-bottom: 12px; }}
  .row {{ display: grid; grid-template-columns: 2fr 1fr; gap: 14px; }}
  button {{ width: 100%; font-size: 18px; font-weight: 700; padding: 14px; border: none; border-radius: 10px; background: #22c55e; color: #052e16; cursor: pointer; }}
  .note {{ font-size: 12px; color: #94a3b8; margin-top: 12px; text-align: center; }}
</style></head><body><div class="card">
  <h1>Local USPTO One-Pass Signing - BUNDLE-05 (with 452M) and BUNDLE-06</h1>
  <div class="meta">
    <strong>BUNDLE-05:</strong> Docket MYSTERIUM-BUNDLE-05-452M | 22 spec + 23 drawings = 45 sheets | $65.00 Micro Entity<br>
    <strong>BUNDLE-06:</strong> Docket MYSTERIUM-BUNDLE-06 | 5 spec + 3 drawings = 8 sheets | $65.00 Micro Entity<br>
    <strong>64/205,050 (PPA-FS-B):</strong> PTO/AIA/122 | Link Customer No. 0 | $0.00<br>
    <strong>Customer No.:</strong> 0 &nbsp;|&nbsp; <strong>Privacy:</strong> running strictly locally on 127.0.0.1 (no external tunnel).<br>
    Type your USPTO S-signature (e.g. <code>/the project/</code>) in all five boxes, check each date, then save.
  </div>
  <form method="POST" action="/sign">{sections}
    <button type="submit">Save All 5 Signed PDFs</button>
    <div class="note">Nothing is signed until you press this button yourself.</div>
  </form>
</div></body></html>"""

def fill_and_save(in_path, out_path, page_idx, sig_field, date_field, sig_val, date_val):
    doc = pymupdf.open(in_path)
    page = doc[page_idx]
    found = set
    for w in page.widgets:
        if w.field_name == sig_field:
            w.field_value = sig_val; w.update; found.add("sig")
        elif w.field_name == date_field:
            w.field_value = date_val; w.update; found.add("date")
    if found != {"sig", "date"}:
        doc.close
        raise RuntimeError(f"Signature/date fields not found in {in_path}")
    doc.save(out_path, deflate=True)
    doc.close
    os.chmod(out_path, 0o600)

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body):
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers
        self.wfile.write(body.encode("utf-8"))

    def do_GET(self):
        self._send(200, page_html)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        params = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8"))
        vals = []
        for key, label, *_ in FORMS:
            s = params.get(f"sig_{key}", [""])[0].strip
            d = params.get(f"date_{key}", [""])[0].strip
            if not s or not d:
                self._send(400, "<p>All five signatures and dates are required. Nothing was saved.</p>")
                return
            vals.append((s, d))
        lines = []
        for (key, label, inp, outp, pidx, sf, df), (s, d) in zip(FORMS, vals):
            fill_and_save(inp, outp, pidx, sf, df, s, d)
            lines.append(f"<p><strong>{html.escape(label)}:</strong> {html.escape(s)} ({html.escape(d)})</p>")
        self._send(200, "<!doctype html><html><head><meta charset='utf-8'><title>Signed</title>"
                   "<style>body{font-family:system-ui,sans-serif;background:#0f172a;color:#f8fafc;padding:40px;}"
                   ".box{max-width:680px;margin:0 auto;background:#1e293b;border:2px solid #22c55e;border-radius:14px;padding:28px;}h1{color:#4ade80;margin-top:0;}</style>"
                   "</head><body><div class='box'><h1>All 4 Forms Signed and Saved</h1>" + "".join(lines) +
                   "<p style='font-size:18px;color:#38bdf8;'><strong>Tap \"Hand back to agent\"</strong> so the signed PDFs can be verified before anything is filed.</p></div></body></html>")

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8756), Handler).serve_forever
