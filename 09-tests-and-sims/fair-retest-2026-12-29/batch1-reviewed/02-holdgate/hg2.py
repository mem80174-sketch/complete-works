import subprocess, re, json, os, statistics, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
LIB='/workspace/legal/fair-retest-2026-12-29/batch1-devices/tools/nangate45.lib'
def std(n,b,W):
    return f"""module {n}(input clk,input clr,input signed [{b-1}:0] a,input signed [{b-1}:0] c,output [{W-1}:0] y);
wire signed [{2*b-1}:0] p=a*c; reg [{W-1}:0] acc; wire [{W-1}:0] pe={{{{{W-2*b}{{p[{2*b-1}]}}}},p}};
always @(posedge clk) if(clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
"""
def hg(n,b,W):
    L=W-b
    return f"""module {n}(input clk,input clr,input signed [{b-1}:0] a,input signed [{b-1}:0] c,output [{W-1}:0] y);
wire signed [{2*b-1}:0] p=a*c; wire [{W-1}:0] pe={{{{{W-2*b}{{p[{2*b-1}]}}}},p}};
reg [{b-1}:0] acc; reg [{L-1}:0] buc; wire [{L}:0] bs={{1'b0,buc}}+{{1'b0,pe[{L-1}:0]}};
always @(posedge clk) if(clr) begin acc<=0;buc<=0;end else begin buc<=bs[{L-1}:0]; acc<=acc+pe[{W-1}:{L}]+bs[{L}]; end
assign y={{acc,buc}}; endmodule
"""
cases=[(8,22),(4,14),(8,26)]
v=''.join(std(f's{b}_{W}',b,W)+hg(f'h{b}_{W}',b,W) for b,W in cases)
open('m.v','w').write(v)
rng=np.random.default_rng(3); R={}
for b,W in cases:
    lim=2**(b-1); a=rng.integers(-lim,lim,64); c=rng.integers(-lim,lim,64)
    exp=np.cumsum(a*c)&((1<<W)-1)
    for t in (f's{b}_{W}',f'h{b}_{W}'):
        body=''.join(f"a={x&((1<<b)-1)};c={y&((1<<b)-1)};@(posedge clk);#1;$fwrite(f,\"%0d\\n\",y);\n" for x,y in zip(a,c))
        open('tb.v','w').write(f"""module tb; reg clk=0,clr=1; reg [{b-1}:0] a=0,c=0; wire [{W-1}:0] y; {t} u(.*); integer f; always #5 clk=~clk;
initial begin f=$fopen("o.txt","w"); @(posedge clk); #1; clr=0; {body} $fclose(f); $finish; end endmodule""")
        subprocess.run(['iverilog','-g2005-sv','-o','tb.vvp','m.v','tb.v'],check=True,capture_output=True)
        subprocess.run(['vvp','-n','tb.vvp'],capture_output=True)
        o=np.loadtxt('o.txt',dtype=np.int64); assert (o==exp).all(),t
        ar=[]
        for opt in ('','-D 500','-D 2000'):
            r=subprocess.run(['yosys','-p',f"read_verilog m.v; synth -top {t}; dfflibmap -liberty {LIB}; abc {opt} -liberty {LIB}; opt_clean; stat -liberty {LIB}"],capture_output=True,text=True)
            ar.append(float(re.findall(r'Chip area for module .*?: ([0-9.]+)',r.stdout)[-1]))
        R[t]=dict(areas=ar,median=statistics.median(ar))
    R[f'ratio_{b}_{W}']=R[f'h{b}_{W}']['median']/R[f's{b}_{W}']['median']
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
