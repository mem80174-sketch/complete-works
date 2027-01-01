import numpy as np, subprocess, json, os, re
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('qwen_data.npz')
def q(M):
    s=np.abs(M).max(1,keepdims=True); return np.round(M/s*127).astype(np.int64)
X=q(D['L11_q_proj_x'].astype(float)); Wt=q(D['L11_q_proj_w'].astype(float))
A=np.concatenate([X[i] for i in range(4)]); Bv=np.concatenate([Wt[i] for i in range(4)])
open('a.hex','w').write('\n'.join(f'{v&255:02x}' for v in A)); open('b.hex','w').write('\n'.join(f'{v&255:02x}' for v in Bv))
N=len(A)
tb=f"""module tb; reg clk=0, clr=1; reg signed [7:0] a=0,b=0; reg [7:0] ma[0:{N-1}]; reg [7:0] mb[0:{N-1}];
wire signed [31:0] y0; wire signed [25:0] y1; wire signed [25:0] y2; wire signed [26:0] y3;
top_int32 u0(clk,clr,a,b,y0); top_int26 u1(clk,clr,a,b,y1); mac_hg_split u2(clk,clr,a,b,y2); mac_hg_literal u3(clk,clr,a,b,y3);
integer i,f; always #5 clk=~clk;
initial begin $readmemh("a.hex",ma); $readmemh("b.hex",mb); f=$fopen("rtl_out.txt","w");
 @(posedge clk); #1; clr=0;
 for(i=0;i<{N};i=i+1) begin
   if(i%896==0 && i>0) begin clr=1; @(posedge clk); #1; clr=0; end
   a=ma[i]; b=mb[i]; @(posedge clk); #1; $fwrite(f,"%0d %0d %0d %0d\\n",y0,y1,y2,y3); end
 $fclose(f); $finish; end endmodule"""
open('tb.v','w').write(tb)
subprocess.run(['iverilog','-g2005','-o','tb.vvp','mac.v','tb.v'],check=True)
subprocess.run(['vvp','-n','tb.vvp'],check=True,capture_output=True)
o=np.loadtxt('rtl_out.txt',dtype=np.int64)
exp=np.concatenate([np.cumsum((A*Bv)[i*896:(i+1)*896]) for i in range(4)])
R={'rtl_cycles':N,'rtl_mismatches':{n:int((o[:,j]!=exp).sum()) for j,n in enumerate(['int32','int26','hg_split','hg_literal'])}}
# register toggle counts
R['output_bit_toggles_per_mac']={n:float(np.mean([bin(int(x)^int(y)).count('1') for x,y in zip(o[:-1,j]&0xffffffff,o[1:,j]&0xffffffff)])) for j,n in enumerate(['int32','int26','hg_split','hg_literal'])}
lib='../tools/nangate45.lib'
def syn(top):
    cmd=f"read_verilog -sv mac.v; hierarchy -top {top}; synth -top {top} -flatten; dfflibmap -liberty {lib}; abc -liberty {lib}; opt_clean; stat -liberty {lib}; write_verilog -noattr net_{top}.v"
    r=subprocess.run(['yosys','-p',cmd],capture_output=True,text=True)
    open(f'syn_{top}.log','w').write(r.stdout+r.stderr)
    m=re.findall(r'Chip area for module .*?: ([0-9.]+)',r.stdout)
    return top,float(m[-1]) if m else None
with ThreadPoolExecutor(4) as ex: R['area_um2_nangate45']=dict(ex.map(syn,['top_int32','top_int26','mac_hg_split','mac_hg_literal']))
json.dump(R,open('rtl_results.json','w'),indent=1); print(R)
