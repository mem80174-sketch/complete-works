#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
#  FULL RUN: NEW copy of q20gaps_.py (that file is NOT changed); outputs in step4/combine-/ and *- files.
""" gate: re-do the deep search for the 249 Q20 rows that still only had a generic public pointer (GAPS-GENERIC-249-.csv),
now over the words log through  (loader_) and the inventions master row text. Read-only. Finds the numbers with units only;
does not assign them to specs (that needs the row context); rows with no number from the words stay needs_sim. Nothing invented."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u  #  full write guard
import csv, re, json, os, sys
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; import sys as _sx; _sx.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); _sx.path.insert(1,OLD); sys.path.insert(0,S)
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); from loader_t4448u import load  # : all the words incl. === header form
M={m['id']:m for m in load}
MT=open('/workspace/legal/INVENTIONS-MASTER.md').read.split('\n')
rowl={}
for l in MT:
    m=re.match(r'^\| *(\d+) *\|',l)
    if m and int(m.group(1)) not in rowl: rowl[int(m.group(1))]=l
UNIT=r'(?:mm|cm|km|m|ft|feet|foot|in|inch(?:es)?|kg|g|lbs?|tons?|tonnes?|W|kW|MW|GW|TW|kWh|MWh|V|kV|A|mA|Hz|kHz|MHz|GHz|THz|°\s?[CF]?|degrees?|K|psi|bar|Pa|kPa|MPa|GPa|L|liters?|gal(?:lons)?|s|sec(?:onds)?|min(?:utes)?|hrs?|hours?|days?|years?|x|times|TB/s|GB/s|TB|GB|nm|µm|um|mph|km/h|knots?|%)'
NUM=re.compile(r'(?<![\w.])(\d+(?:[.,]\d+)?(?:\s?(?:-|to)\s?\d+(?:\.\d+)?)?)\s?('+UNIT+r')(?![\w])')
GOAL=re.compile(r'^(100|99|99\.9+)$')
out=[]; n_found=0
for r in csv.DictReader(open(OLD+'../GAPS-GENERIC-249-.csv')):
    n=int(r['row']); line=rowl.get(n,'')
    tids=sorted(set(re.findall(r't\d{3,4}u',line)))
    hits=[]
    for src,txt in [('master row #%d'%n,line)]+[(t,M[t]['txt']) for t in tids if t in M]:
        for m in NUM.finditer(txt):
            if m.group(2)=='%' and GOAL.match(m.group(1)): continue
            ctx=txt[max(0,m.start-70):m.end+40].replace('\n',' ')
            hits.append({'src':src,'num':m.group(0),'context':ctx})
    if hits: n_found+=1
    out.append({'row':n,'item':r['item'],'tids_searched':tids,'his_numbers_found':hits[:12],'n_hits':len(hits),
                'status':'the numbers found in row/cited words: listed for per-row review; NOT auto-assigned as specs' if hits else 'the words give nothing quantitative for this row: needs_sim kept (in run, not skipped)'})
json.dump({'rows':out,'rows_checked':len(out),'rows_with_his_numbers':n_found,'rows_needs_sim':len(out)-n_found,
           'note':'numbers matched by unit pattern; goal words 100%/99% excluded as before; context quoted so a reader can tell if a number is the input, a public post number, or an example'},open(S+'combine-/Q20-GAPS-249-RESEARCH-.json','w'),indent=1,ensure_ascii=False)
os.chmod(S+'combine-/Q20-GAPS-249-RESEARCH-.json',0o600)
print('rows',len(out),'with numbers',n_found)
for o in out:
    if o['n_hits']: print(o['row'],o['item'][:40],'|',[h['num']+' @'+h['src'] for h in o['his_numbers_found'][:5]])
