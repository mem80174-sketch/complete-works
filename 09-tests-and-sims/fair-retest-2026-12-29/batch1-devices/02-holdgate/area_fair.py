# Fair-style resynthesis: the first signed-style baseline was inflated by a Yosys coding-style effect.
# All designs here use the same unsigned bit-vector style.
import subprocess, re, json, os
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)))
v=""
for W in (32,26,18,16):
    v+=f"""module u{W}(input clk, input clr, input signed [7:0] a, input signed [7:0] b, output [{W-1}:0] y);
  wire signed [15:0] p = a*b; reg [{W-1}:0] acc; wire [{W-1}:0] pe = {{{{ {W-16}{{p[15]}} }},p}};
  always @(posedge clk) if (clr) acc<=0; else acc<=acc+pe; assign y=acc; endmodule
"""
v=v.replace("{ { 0{p[15]} },p}","p").replace("{{ 0{p[15]} },p}","p")
open('mac_u.v','w').write(v)
def syn(args):
    f,t,lib=args
    r=subprocess.run(['yosys','-p',f"read_verilog -sv {f}; synth -top {t} -flatten; dfflibmap -liberty ../tools/{lib}; abc -liberty ../tools/{lib}; opt_clean; stat -liberty ../tools/{lib}; write_verilog -noattr netu_{lib[:2]}_{t}.v"],capture_output=True,text=True)
    open(f'synu_{lib[:2]}_{t}.log','w').write(r.stdout+r.stderr)
    return (lib,t,float(re.findall(r'Chip area for module .*?: ([0-9.]+)',r.stdout)[-1]))
jobs=[(f,t,l) for l in ('nangate45.lib','sky130.lib') for f,t in (('mac_u.v','u32'),('mac_u.v','u26'),('mac_u.v','u18'),('mac_u.v','u16'),('mac.v','mac_hg_split'),('mac.v','mac_hg_literal'))]
with ThreadPoolExecutor(4) as ex: out=list(ex.map(syn,jobs))
R={}
for l,t,a in out: R.setdefault(l,{})[t]=a
json.dump(R,open('area_fair.json','w'),indent=1); print(json.dumps(R,indent=1))
