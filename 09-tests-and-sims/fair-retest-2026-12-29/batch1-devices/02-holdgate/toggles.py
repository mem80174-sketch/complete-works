import subprocess, re, json, os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def run(a):
    t,w=a
    tb=f"""module g; reg clk=0,clr=1; reg [7:0] a=0,b=0; wire signed [{w-1}:0] y; reg [7:0] ma[0:3583]; reg [7:0] mb[0:3583];
{t} u(.clk(clk),.clr(clr),.a(a),.b(b),.y(y)); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v_{t}.vcd"); $dumpvars(0,u); $readmemh("a.hex",ma); $readmemh("b.hex",mb); f=$fopen("gu_{t}.txt","w"); @(posedge clk); #1; clr=0;
for(i=0;i<896;i=i+1) begin a=ma[i]; b=mb[i]; @(posedge clk); #1; $fwrite(f,"%0d\\n",y); end $fclose(f); $finish; end endmodule"""
    open(f'gtb_{t}.v','w').write(tb)
    subprocess.run(['iverilog','-o',f'g_{t}.vvp','nangate_sim.v',f'netu_na_{t}.v',f'gtb_{t}.v'],check=True,capture_output=True)
    subprocess.run(['vvp','-n',f'g_{t}.vvp'],capture_output=True)
    g=[int(x) for x in open(f'gu_{t}.txt')]
    e=[int(x.split()[0]) for x in open('rtl_out.txt')][:896]
    mm=sum(x!=y for x,y in zip(g,e))
    # count toggles on unique nets
    ids={}; n=0; body=False
    for line in open(f'v_{t}.vcd'):
        if not body:
            if line.startswith('$var'):
                p=line.split(); ids[p[3]]=int(p[2])
            if '$enddefinitions' in line: body=True
            continue
        c=line[0]
        if c in '01': n+=1
        elif c=='b':
            val,i=line[1:].split()
            prev=ids.get('v'+i)
            cur=int(val,2) if set(val)<=set('01') else 0
            if prev is not None: n+=bin(prev^cur).count('1')
            ids['v'+i]=cur
    os.remove(f'v_{t}.vcd')
    return t,dict(mismatches=mm,net_toggles_per_mac=n/896)
with ThreadPoolExecutor(4) as ex: R=dict(ex.map(run,[('u32',32),('u26',26),('mac_hg_split',26),('mac_hg_literal',27)]))
json.dump(R,open('toggles.json','w'),indent=1); print(R)
