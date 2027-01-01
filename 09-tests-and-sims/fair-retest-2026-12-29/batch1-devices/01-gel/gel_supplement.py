import json, math, subprocess, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R={}
# supplementary: module power density for the spec example
for d in (200,500,1000):
    A=math.pi*(d/2*1e-4)**2
    R[f'W_per_cm2_d{d}um']=0.01/A
R['record_ppc_W_cm2']=21
# lower supply cascade
net="c\nVin n0 0 DC 1.8\n"
for i in range(1,5): net+=f"D{i} n{i-1} n{i} dm\nR{i} n{i} 0 10k\n"
net+=".model dm D(IS=1e-14 N=1)\n.control\nop\nprint v(n1) v(n2) v(n3) v(n4)\n.endc\n.end\n"
open('d1_cascade_1p8.cir','w').write(net)
o=subprocess.run(['ngspice','-b','d1_cascade_1p8.cir'],capture_output=True,text=True).stdout
R['cascade_1p8V']=[float(re.search(rf'v\(n{i}\) = ([-0-9.e+]+)',o).group(1)) for i in range(1,5)]
json.dump(R,open('supplement.json','w'),indent=1); print(R)
