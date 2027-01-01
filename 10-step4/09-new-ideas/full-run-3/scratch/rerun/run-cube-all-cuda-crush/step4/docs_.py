import json, sys, os
import markdown, subprocess
def html(md,title,css_extra=''):
    css='body{font-family:"Times New Roman",serif;font-size:11.5pt;line-height:1.45;margin:22mm 20mm}table{border-collapse:collapse;font-size:8.6pt;width:100%}td,th{border:1px solid #777;padding:2px 4px;vertical-align:top}th{background:#eee}h1{font-size:15pt}h2{font-size:12.5pt}h3{font-size:11.5pt}pre{white-space:pre-wrap;border:1px solid #999;padding:4px;font-size:10pt;background:#f6f6f6}'+css_extra
    return f'<html><head><meta charset="utf-8"><title>{title}</title><style>{css}</style></head><body>'+markdown.markdown(md,extensions=['tables','fenced_code'])+'</body></html>'
def pdf(md,path,title):
    h=path.replace('.pdf','.html'); hd=os.path.join(os.path.dirname(path),'src' if 'packet' in path else 'scratch',os.path.basename(h))
    open(hd,'w').write(html(md,title)); subprocess.run(['google-chrome','--headless','--no-sandbox','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={path}',hd],capture_output=True)
    os.chmod(hd,0o600); os.chmod(path,0o600)
H = os.path.dirname(os.path.abspath(__file__)) + '/..'
C = json.load(open(H + '/step4/SIM-CUBE-ALL-.json'))
V = {'helps': 'HELPS', 'neutral': 'neutral', 'hurts': 'HURTS', 'mixed': 'mixed'}
rows = []
for it in C['items']:
    for i, k in enumerate(it['knobs']):
        rows.append(f"| {it['item'] if i == 0 else ''} | {k['knob']} | **{V[k['verdict']]}** | {k['numbers']} |")
TABLE = '| Item | Cube / diode variant | Verdict | Numbers (worst / mid / best, model-only) |\n|---|---|---|---|\n' + '\n'.join(rows)
T = C['tally']
md = open(H + '/scratch/RESULTS-BODY.md').read().replace('{{TABLE}}', TABLE).replace('{{TALLY}}',
     f"{T.get('helps',0)} helps, {T.get('mixed',0)} mixed, {T.get('neutral',0)} neutral, {T.get('hurts',0)} hurts across {len(C['items'])} items")
open(H + '/RESULTS-.md', 'w').write(md)
pdf(md, H + '/RESULTS-.pdf', 'RESULTS-')
print('ok', len(rows))
