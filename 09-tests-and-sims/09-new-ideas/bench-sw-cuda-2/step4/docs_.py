import os, sys, subprocess, markdown
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tables_t3777u as T
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
css = 'body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}'
md = open(os.path.join(H, 'scratch', 'RESULTS-BODY.md')).read()
md = md.replace('{{T1PPL}}', T.t1_ppl()).replace('{{T1GSM}}', T.t1_gsm()).replace('{{T1REC}}', T.t1_rec()).replace('{{T2}}', T.t2())
import re
L = md.split('\n'); o = []
for i, l in enumerate(L):
    if re.match(r'\s*- ', l) and o and o[-1].strip() and not re.match(r'\s*- ', o[-1]): o.append('')
    o.append(l)
md = '\n'.join(('  ' + l) if l.startswith('  - ') else l for l in o)
out = os.path.join(H, 'RESULTS-.md'); open(out, 'w').write(md)
hd = os.path.join(H, 'scratch', 'RESULTS-.html')
open(hd, 'w').write('<html><head><meta charset="utf-8"><style>' + css + '</style></head><body>' + markdown.markdown(md, extensions=['tables']) + '</body></html>')
pdf = os.path.join(H, 'RESULTS-.pdf')
subprocess.run(['google-chrome', '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', f'--print-to-pdf={pdf}', hd], capture_output=True)
for p in (out, hd, pdf): os.chmod(p, 0o600)
print('ok')
