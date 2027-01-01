import sys,re,glob;sys.path.insert(0,'.');from lib import *
src='\n'.join(W)
for f in glob.glob('/workspace/legal/private-log/*/CONVERSATION*.txt'):
    src+='\n'+open(f,errors='ignore').read()
S=src.replace(',','')
U=r'(?:mm|cm|km|m|nm|µm|um|kW|MW|GW|W|kWh|MWh|V|kV|A|°C|C|K|%|kPa|MPa|bar|psi|t|kg|g|h|s|ms|min|GB/s|TB/s|Gb/s|pJ/bit|GHz|MHz|x|×|L|m3|m²|m2|days?|years?)'
rx=re.compile(r'(?<![\w.])(\d+(?:[.,]\d+)?)\s?('+U+r')(?![\w])')
out=open('numtrace.tsv','w');out.write('filing\tn_numbers\tfound_in_his_words_or_shares\tnot_found_examples\n')
for n in ORDER:
    t='\n'.join(pages[n]); seen={}
    for m in rx.finditer(t):
        v=m.group(1).replace(',',''); u=m.group(2)
        k=v+' '+u
        if k in seen: continue
        if re.fullmatch(r'\d',v) and u in('x','s','t','g','A','V','C','K','m','h','L'): continue
        p=re.compile(r'(?<![\d.])'+re.escape(v)+r'\s?'+re.escape(u)+r'(?![\w])',re.I)
        seen[k]=bool(p.search(S))
    f=[k for k,b in seen.items() if b]; nf=[k for k,b in seen.items() if not b]
    out.write(f"{n}\t{len(seen)}\t{len(f)}: {', '.join(f[:15])}\t{', '.join(nf[:12])}\n")
    print(n,len(seen),len(f),'| found:',', '.join(f[:8]),'| nf:',', '.join(nf[:6]))
