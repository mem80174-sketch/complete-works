import re,sys,collections
def extract(text):
    text=re.sub(r'\s+',' ',text)
    out=collections.OrderedDict()
    for m in re.finditer(r'((?:[A-Za-z][a-z\-]+ ){0,4}[A-Za-z][a-z\-]+) (\d{1,3}[a-z]?)\b(?![\.\d]*\s?(?:%|mm|cm|m\b|kW|kWh|t\b|µm|nm|°|K\b|V\b|A\b|Hz|MW|GW|bar|psi|in|ft|km|kg|W\b|s\b|ms|h\b))',text):
        name,num=m.group(1),m.group(2)
        if int(re.sub(r'\D','',num))<10: continue
        name=re.sub(r'^(?:the|a|an|each|of|and|or|in|to|by|with|from|at|on|for|is|are|that|which|this|its|their|has|have) ','',name.lower())
        name=re.sub(r'^(?:the|a|an|each) ','',name)
        if num not in out: out[num]=name
    return out
if __name__=='__main__':
    t=open(sys.argv[1]).read()
    for k,v in sorted(extract(t).items(),key=lambda x:int(re.sub(r'\D','',x[0]))): print(k,v)
