import numpy as np, subprocess, re, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
v="""
module r_plain(input clk, input [7:0] d, output reg [7:0] q); always @(posedge clk) q<=d; endmodule
module r_hold(input clk, input [7:0] d, output reg [7:0] q); always @(posedge clk) if (d!=q) q<=d; endmodule
module r_en(input clk, input en, input [7:0] d, output reg [7:0] q); always @(posedge clk) if (en) q<=d; endmodule
"""
open('reg.v','w').write(v)
D=np.load('../02-holdgate/qwen_data.npz')
x=D['L11_q_proj_x'][:, :64].astype(float)
q=np.round(x/np.abs(x).max()*127).astype(int).T.reshape(-1)  # along tokens for each channel
N=len(q)
open('d.hex','w').write('\n'.join(f'{a&255:02x}' for a in q))
chg=np.r_[1,(q[1:]!=q[:-1]).astype(int)]
open('e.hex','w').write('\n'.join(str(c) for c in chg))
R={'change_fraction':float(chg.mean())}
lib='../tools/nangate45.lib'
for t in ('r_plain','r_hold','r_en'):
    r=subprocess.run(['yosys','-p',f"read_verilog reg.v; synth -top {t}; dfflibmap -liberty {lib}; abc -liberty {lib}; opt_clean; stat -liberty {lib}; write_verilog -noattr n_{t}.v"],capture_output=True,text=True)
    area=float(re.findall(r'Chip area for module .*?: ([0-9.]+)',r.stdout)[-1])
    en=',.en(en)' if t=='r_en' else ''
    tb=f"""module g; reg clk=0,en=0; reg [7:0] d=0; wire [7:0] q; reg [7:0] md[0:{N-1}]; reg me[0:{N-1}];
{t} u(.clk(clk),.d(d),.q(q){en}); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v.vcd"); $dumpvars(0,u); $readmemh("d.hex",md); $readmemh("e.hex",me); f=$fopen("o_{t}.txt","w");
for(i=0;i<{N};i=i+1) begin d=md[i]; en=me[i]; @(posedge clk); #1; $fwrite(f,"%0d\\n",q); end $fclose(f); $finish; end endmodule"""
    open('g.v','w').write(tb)
    subprocess.run(['iverilog','-o','g.vvp','../02-holdgate/nangate_sim.v',f'n_{t}.v','g.v'],check=True,capture_output=True)
    subprocess.run(['vvp','-n','g.vvp'],capture_output=True)
    o=np.loadtxt(f'o_{t}.txt',dtype=int)
    n=0; body=False; st={}
    for line in open('v.vcd'):
        if not body:
            body='$enddefinitions' in line; continue
        if line[0] in '01': n+=1
        elif line[0]=='b':
            val,i=line[1:].split(); cur=int(val,2) if set(val)<=set('01') else 0
            if i in st: n+=bin(st[i]^cur).count('1')
            st[i]=cur
    R[t]=dict(area=area,toggles_per_cycle=n/N,mismatches=int((o!=(q&255)).sum()))
os.remove('v.vcd')
json.dump(R,open('register_rtl.json','w'),indent=1); print(R)
