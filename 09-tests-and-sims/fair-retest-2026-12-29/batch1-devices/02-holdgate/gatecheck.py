import re, subprocess, os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
lib=open('../tools/nangate45.lib').read()
cells=re.split(r'\n\s*cell\s*\(',lib)[1:]
mods=[]
for c in cells:
    name=re.match(r'\s*"?(\w+)',c).group(1)
    pins=re.findall(r'pin\s*\(\s*"?(\w+)"?\s*\)\s*\{(.*?)\n\s{4}\}',c,re.S)
    # simpler parse
    parts=re.split(r'\bpin\s*\(',c)[1:]
    ins=[];outs=[]
    for p in parts:
        pn=re.match(r'\s*"?(\w+)',p).group(1)
        d=re.search(r'direction\s*:\s*"?(\w+)',p)
        if not d: continue
        if d.group(1)=='input': ins.append(pn)
        elif d.group(1)=='output':
            f=re.search(r'function\s*:\s*"([^"]+)"',p); outs.append((pn,f.group(1) if f else None))
    ff=re.search(r'ff\s*\(\s*"?(\w+)"?\s*,\s*"?(\w+)"?\s*\)\s*\{(.*?)\}',c,re.S)
    ports=ins+[o for o,_ in outs]
    s=f"module {name}({','.join(ports)});\n"+''.join(f"input {i};\n" for i in ins)
    if ff:
        q,qn,body=ff.groups()
        ck=re.search(r'clocked_on\s*:\s*"([^"]+)"',body).group(1)
        ns=re.search(r'next_state\s*:\s*"([^"]+)"',body).group(1)
        s+=f"reg {q}; wire {qn}=~{q}; always @(posedge {ck}) {q}<={ns};\n"
    for o,f in outs:
        if f is None: s+=f"output {o};\n"; continue
        f2=f.replace('!','~').replace('*','&').replace('+','|')
        s+=f"output {o}; assign {o}={f2};\n"
    if "IQ" in s and not ff: continue
    mods.append(s+"endmodule\n")
open('nangate_sim.v','w').write(''.join(mods))
res={}
for t,w in (('top_int32',32),('top_int26',26),('mac_hg_split',26),('mac_hg_literal',27)):
    tb=f"""module g; reg clk=0,clr=1; reg [7:0] a=0,b=0; wire signed [{w-1}:0] y; reg [7:0] ma[0:3583]; reg [7:0] mb[0:3583];
{t} u(.clk(clk),.clr(clr),.a(a),.b(b),.y(y)); integer i,f; always #5 clk=~clk;
initial begin $readmemh("a.hex",ma); $readmemh("b.hex",mb); f=$fopen("g_{t}.txt","w"); @(posedge clk); #1; clr=0;
for(i=0;i<896;i=i+1) begin a=ma[i]; b=mb[i]; @(posedge clk); #1; $fwrite(f,"%0d\\n",y); end $fclose(f); $finish; end endmodule"""
    open('gtb.v','w').write(tb)
    r=subprocess.run(['iverilog','-o','g.vvp','nangate_sim.v',f'net_{t}.v','gtb.v'],capture_output=True,text=True)
    if r.returncode: print(r.stderr[:800]); break
    subprocess.run(['vvp','-n','g.vvp'],capture_output=True)
    g=[int(x) for x in open(f'g_{t}.txt')]
    e=[int(x.split()[0]) for x in open('rtl_out.txt')][:896]
    res[t]=sum(a!=b for a,b in zip(g,e))
print(res); json.dump(res,open('gate_level_check.json','w'))
