import re
DROP_NUMS={'5897','5903','5904','5944','5946'}   # S1, S3 + approved scrub of 5904, 5944, 5946
SPEC=[
 (r'\s*-\s*it is the only shared processor core\s*-\s*', ', a single shared processor core, '),
 (r'it is the only shared processor core', 'a single shared processor core'),
 (r'lighting sprites read as lightning sprites\s*-?\s*', ''),
 (r'\ba Carvana-style tower', 'an automated multi-bay vending-tower'),
 (r'Carvana-style tower', 'automated multi-bay vending-tower'),
 (r'\ba Carvana-style', 'an automated multi-bay vending-tower'),
 (r'Carvana-style', 'automated multi-bay vending-tower'),
 (r'bypassing the DMZ', 'operating outside the screened perimeter network'),
 (r'\bDMZ\b', 'screened perimeter network'),
 (r'\b[Cc]ard [12]\s+', ''),
 (r'\s*\(picked[^)\]]*[\])]?', ''),
 (r'\s*\(adopted\)', ''),
 (r"the pick[;,]\s*", ''),
 (r'\s*\(;[^)\]]*[\])]?', ''),
 (r";*\s*the chain version\s*\]?", ''),
 (r'\s*\((?:v\d+ )?turns? [\d/ ]+\+?\)', ''),
 (r"\s*\(the turn \d+\)", ''),
 (r'\s*\(\s*#\d+[^)]*\)?', ''),
 (r'(?:pick )?#\d+(?:/#\d+)*\s*', ''),
 (r'HPC1\s*', ''),
 (r'\s*\(?TS-M\d+(?:\.\.M?\d+)?\)?', ''),          # S2
 (r"\s*\(,\s*it's the thing[^)]*\)?", ''),
 (r'or whatever helps wobble', 'or another device that reduces wobble'),
 (r'or whatever of', 'or whichever of'),
 (r'\s*or whatever it was', ''),
 (r'use whatever gives', 'use whichever gives'),
 (r'to bits or whatever', 'to bits or other digital values'),
 (r'whether 45 or whatever', 'whether 45 or another length'),
 (r',\s*whatever;', ';'),
 (r'grab whatever needed', 'grab what is needed'),
 (r'and whatever else it needs', 'and any other parts it needs'),
 (r'whatever', 'any other'),
 (r',?\s*maybe via colors', ', for example via colors'),
 (r'in other places too maybe', 'in other places as an option'),
 (r'rejoin maybe it even comes apart', 'rejoin; it may also come apart'),
 (r'\bmaybe\b', 'optionally'),
 (r'this is to be checked', 'this is to be checked by test'),
]
TAGSTRIP=[(r'\s*\(named only\)', ''), (r'\s*;\s*deep-sea named only if sensitive', '')]   # residual internal tag on unapproved row 6080
def polish(s):
    if not isinstance(s,str): return s
    for a,b in SPEC+TAGSTRIP: s=re.sub(a,b,s)
    s=re.sub(r'\s*\((?:with|and|or|of|for|to|in|on)(?: the| a)?\s*\)','',s)
    s=re.sub(r'\s*\((?:the|a|an)\)','',s)
    s=re.sub(r'(?:[,;]?\s+(?:for|or|and|the|a|an|of|to|with|in|on))+\)',')',s)
    s=re.sub(r'\(\s*[,;]*\s*\)','',s); s=re.sub(r'\[\s*\]','',s)
    s=re.sub(r'\s+([,;.)])',r'\1',s); s=re.sub(r'\(\s+','(',s)
    s=re.sub(r';\s*;',';',s); s=re.sub(r',\s*,',',',s)
    s=re.sub(r'\s{2,}',' ',s).strip()
    return s
TAIL=re.compile(r'(?:\s+(?:and|or|the|a|an|with|of|to|for|in|on|by|as|at|-|via|from|into|its|their))+$',re.I)
def trim_trunc(t):
    """source chain lines were cut at a fixed width; drop a cut final fragment"""
    if len(t)>=118 and not re.search(r'[.)\]!?]$',t):
        t=t.rsplit(' ',1)[0]
        t=TAIL.sub('',t).rstrip(' ,;:-/(')
        if t.count('(')>t.count(')'): t+=')'
    return t
def walk(x,cell=False):
    if isinstance(x,str) and x in ('mining surface underground quarry','mining surface underground quarry; deep-sea named only if sensitive'): return 'mining surface, underground, quarry, and deep-sea'   # row 5995 wording approved by inventor
    if isinstance(x,str): return polish(x)
    if isinstance(x,list): return [walk(y) for y in x]
    if isinstance(x,tuple): return tuple(walk(y) for y in x)
    return x
