import sys, subprocess, markdown, os
CSS = "<style>body{font-family:Helvetica,Arial,sans-serif;font-size:10.5px;line-height:1.35;margin:18px} table{border-collapse:collapse;margin:6px 0;font-size:9.5px} td,th{border:1px solid #999;padding:2px 5px;vertical-align:top} th{background:#eee} h1{font-size:19px} h2{font-size:15px;border-bottom:1px solid #888;margin-top:16px} h3{font-size:12.5px} code{font-size:9.5px} pre{font-size:9px;white-space:pre-wrap}</style>"
def conv(md, pdf, mode=None):
    html = pdf[:-4] + ".html"
    open(html, "w").write("<html><head><meta charset='utf-8'>" + CSS + "</head><body>" + markdown.markdown(open(md).read(), extensions=["tables", "fenced_code"]) + "</body></html>")
    subprocess.run(["google-chrome", "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--print-to-pdf=" + pdf, "file://" + html], capture_output=True, timeout=240)
    if mode: os.chmod(pdf, mode); os.chmod(html, mode)
if __name__ == "__main__": conv(sys.argv[1], sys.argv[2], int(sys.argv[3], 8) if len(sys.argv) > 3 else None)
