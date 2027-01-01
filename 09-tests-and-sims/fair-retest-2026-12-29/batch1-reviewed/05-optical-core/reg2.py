import numpy as np, subprocess, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
B='/workspace/legal/fair-retest-2026-12-29/batch1-devices/'
rng=np.random.default_rng(0); N=4000; R={}
for frac in (0.01,0.05,0.2,0.5,0.94):
    q=np.zeros(N,int)
    for i in range(1,N):
        q[i]=q[i-1]^int(rng.integers(1,256)) if rng.random()<frac else q[i-1]
    open('d.hex','w').write('\n'.join(f'{a:02x}' for a in q))
    row={}
    for t in ('r_plain','r_hold'):
        tb=f"""module g; reg clk=0; reg [7:0] d=0; wire [7:0] q; reg [7:0] md[0:{N-1}];
{t} u(.clk(clk),.d(d),.q(q)); integer i,f; always #5 clk=~clk;
initial begin $dumpfile("v.vcd"); $dumpvars(0,u); $readmemh("d.hex",md); f=$fopen("o.txt","w");
for(i=0;i<{N};i=i+1) begin d=md[i]; @(posedge clk); #1; $fwrite(f,"%0d\\n",q); end $fclose(f); $finish; end endmodule"""
        open('g.v','w').write(tb)
        subprocess.run(['iverilog','-o','g.vvp',B+'02-holdgate/nangate_sim.v',B+f'05-optical-core/n_{t}.v','g.v'],check=True,capture_output=True)
        subprocess.run(['vvp','-n','g.vvp'],capture_output=True)
        o=np.loadtxt('o.txt',dtype=int); assert (o==q).all()
        n=0; body=False; st={}
        for line in open('v.vcd'):
            if not body: body='$enddefinitions' in line; continue
            if line[0] in '01': n+=1
            elif line[0]=='b':
                val,i=line[1:].split(); cur=int(val,2) if set(val)<=set('01') else 0
                if i in st: n+=bin(st[i]^cur).count('1')
                st[i]=cur
        row[t]=n/N
    R[str(frac)]=row
os.remove('v.vcd')
json.dump(R,open('reg2.json','w'),indent=1); print(R)
