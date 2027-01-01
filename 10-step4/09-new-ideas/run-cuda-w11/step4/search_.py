import sys,re,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
from step4_loader import load
M=load()
print('messages',len(M),M[0]['id'],M[-1]['id'])
KW={
 'bounce_divert_store':r'bounce|divert|unneeded|not needed|unnecessary bits',
 'culdesac_buffer':r'cul.?de.?sac|caldesac|buffer|turnaround|pocket',
 'prefetch_store':r'prefetch|pre.?fetch|pre.?load|ahead of time|store.{0,10}(n|and) feed|stroe|store door|store.?feed',
 'cache':r'\bcache|\bkv\b|memory block|paged|fragment',
 'packing_format':r'number.?pack|pack(ing)? (the )?(numbers|bits)|fewer bits|bit.?width|quantiz|catch.?net|4.?bit|6.?bit|8.?bit',
 'super_path':r'super path|superpath|k4|light path that removes',
 'htree':r'h.?tree',
 'gating':r'gat(e|ing)|syldrun.{0,40}(control|time|schedul|order)',
 'archive_library':r'archive|librar',
 'tiers':r'\btiers?\b|lower tier|c.?<.?m|not everyone',
 'compact_defrag':r'compact|defrag|consolidat|squeez|condens|pack (them|it) (together|tight)|fill (the )?(gaps|holes|empty)',
 'recycle_reuse':r'recycl|reuse|re.?use|recaptur',
 'variable_size':r'variable|different sizes?|any shapes?|resiz|flexible',
}
out={}
for k,p in KW.items():
    hits=[m for m in M if re.search(p,m['txt'],re.I)]
    out[k]=[{'id':m['id'],'date':m['date'],'txt':m['txt'][:400]} for m in hits]
    print(k,len(hits))
json.dump(out,open('WORDS-HITS-.json','w'),indent=1,ensure_ascii=False)
