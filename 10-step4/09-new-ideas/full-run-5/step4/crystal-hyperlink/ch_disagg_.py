""" Crystal hyperlink: disaggregated option (the words: one crystal per part - HBM/memory, GPU, CPU core, core, converters - interconnected with the
metamaterial structure and the superlink/bridges so any process can link, packed in the best way and shapes). Same total silicon (one 4P unit, 5,773 mm2, 3.6 kW)
for every comparison. the values from PN-9A; role shares of area the-OPEN -> swept over a simplex grid; HBM:GPU count ratio walked. Writes CRYSTAL-HYPERLINK-DISAGG-.json."""
import math, json, os, sys, itertools, collections, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ch_model_t4460u as M
from ch_inputs_t4460u import PDN, VERS
ROLES=['HBM / memory crystal','GPU crystal','CPU core crystal','core crystal','converter crystal']
Y_MONO=(0.21,0.50,0.87); Y_SUB=(0.76,0.89,0.98); N_DIES=107; N_SUB=19     # the PN-9A 6.1
MEM_BW={'microbump-class joint (marker for a longer / coarser memory path)':0.73,'hybrid bond (in-crystal)':1.0}   # the PN-9A 6.6 bandwidth factors
def yields(shares):
    out={}
    for lab,Ys in (('no pre-test (107 dies)',Y_MONO),('pre-tested sub-stacks (19)',Y_SUB)):
        n_all=N_DIES if lab.startswith('no') else N_SUB
        per=[Y**(1.0/n_all) for Y in Ys]   # per die / per sub-stack bond yield implied by the numbers
        single=[Y for Y in Ys]; silicon_per_good_single=[1.0/Y for Y in Ys]
        parts=[]
        for i,s in enumerate(shares):
            n=s*n_all; parts.append([p**n for p in per])
        sil_sep=[sum(s/parts[i][j] for i,s in enumerate(shares)) for j in range(3)]   # tested role crystals, bad ones discarded / swapped
        out[lab]=dict(single_unit_yield=[M.R4(x) for x in single], role_crystal_yields=[[M.R4(x) for x in p] for p in parts],
                      silicon_per_good_system_single=[M.R4(x) for x in silicon_per_good_single], silicon_per_good_system_separate=[M.R4(x) for x in sil_sep],
                      separate_over_single=[M.R4(sil_sep[j]/silicon_per_good_single[j]) for j in range(3)])
    return out
def hex_hops(arr):
    # arr: dict role->list of hex cells (axial coords); graph = hex neighbours; mean shortest hops between every pair of crystals of different roles
    cells={c:r for r,cs in arr.items for c in cs}
    nb=lambda q,r:[(q+1,r),(q-1,r),(q,r+1),(q,r-1),(q+1,r-1),(q-1,r+1)]
    def bfs(s):
        d={s:0}; Q=[s]
        while Q:
            x=Q.pop(0)
            for y in nb(*x):
                if y in cells and y not in d: d[y]=d[x]+1; Q.append(y)
        return d
    hops=[]; pair=collections.defaultdict(list)
    cl=list(cells)
    for i,a in enumerate(cl):
        d=bfs(a)
        for b in cl[i+1:]:
            if cells[a]!=cells[b]: hops.append(d.get(b,99)); pair[tuple(sorted((cells[a],cells[b])))].append(d.get(b,99))
    return sum(hops)/len(hops), {('%s-%s'%k):sum(v)/len(v) for k,v in pair.items}
def arrangements:
    ring=[(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]
    A={}
    A['GPU centre, 1 each of the other roles around + 2 spare ring sites HBM (hex, the tiling shape)']={'GPU crystal':[(0,0)],'HBM / memory crystal':[ring[0],ring[3],ring[5]],'CPU core crystal':[ring[1]],'core crystal':[ring[2]],'converter crystal':[ring[4]]}
    A['line (worst packing)']={'converter crystal':[(0,0)],'core crystal':[(1,0)],'CPU core crystal':[(2,0)],'GPU crystal':[(3,0)],'HBM / memory crystal':[(4,0)]}
    A['GPU centre, ring of 6 HBM, CPU/core/converter outside']={'GPU crystal':[(0,0)],'HBM / memory crystal':ring,'CPU core crystal':[(2,-1)],'core crystal':[(-2,1)],'converter crystal':[(1,1)]}
    out={}
    for k,a in A.items:
        m,p=hex_hops(a); out[k]=dict(mean_hops_between_roles=M.R4(m),GPU_HBM_mean_hops=M.R4(p.get('GPU crystal-HBM / memory crystal',p.get('HBM / memory crystal-GPU crystal',None))) if True else None,pairs={kk:M.R4(v) for kk,v in p.items})
    P=M.P_of({k:{'x':v['mean_hops_between_roles']} for k,v in out.items},'x',-1)
    return dict(arrangements=out,P_mean_hops=P,his_marker='the PN-9A room lattice: hex-prism rooms with 8 doors 5.38 mean hops vs cube 6.0 (512 rooms) - 3D hex-prism stacking adds top/under neighbours (8 per crystal)')
def hbm_ratio:
    rows=[]
    for r in [1,2,3,4,5,6,7,8,9,10,12,16]:
        direct=min(r,8)   # hex-prism neighbours: 6 in plane + top + under (the 8-door room lattice)
        rows.append(dict(HBM_crystals_per_GPU=r,direct_neighbours=direct,multi_hop_HBM=r-direct,memory_capacity_rel=r,GPU_edge_share_per_HBM=M.R4(1.0/direct),
            note='capacity grows with r; bandwidth per HBM crystal falls as the GPU faces are shared; beyond 8 the extra HBM crystals are 2+ hops away (latency up)'))
    return dict(rows=rows,physical_end='8 direct neighbours (6 sides + top + under of a hex prism, the 8-door room lattice); P (capacity vs bandwidth per HBM) depends on the workload mix: the-OPEN -> ties kept across r = 1..8; r > 8 ranked lower on latency')
def power:
    return dict(separate_converter_crystal=dict(pdn_loss_pct=PDN['lateral'],note='a converter crystal beside the GPU crystal feeds it sideways: the lateral value 21.3 % at 1.8 kW'),
        converter_under_load=dict(pdn_loss_pct=PDN['base only'],note='converters under the load (the base converters 2.1 %; base+pads+H-tree 1.4 %)'),
        verdict='a separate converter crystal LOSES on power delivery (21.3 % vs 1.4-2.1 % of the model) unless it is stacked under its load, which is the joined-stack option (under placement), not a side-by-side role crystal')
def compare(shares):
    y=yields(shares); v=VERS['4P single crystal package (improved P)']
    return {
      'single all-in-one PN-9A':dict(throughput='PF %s'%(v['PF'],),memory_bandwidth='full (hybrid bond, memory-cooling layer: ~32 C, 1x refresh)',latency='in-crystal vertical bonds',power_pdn_pct=PDN['base+pads+H-tree'],heat='the tunnels + hollow core; memory ~32 C',yield_mid=y['pre-tested sub-stacks (19)']['single_unit_yield'][1],swap='whole unit'),
      'separate role crystals (hex cluster, metamaterial / superlink links)':dict(throughput='same silicon -> same peak PF; memory-bound work drops with link bandwidth (the 0.73 factor for a coarser memory path is the marker; side links scale with edge length, face bonds with area)',
          memory_bandwidth='lower than in-crystal unless HBM crystals are joined face-to-face (= the stack option)',latency='>= 1 hop between crystals (crystal pitch, mm) vs in-crystal bonds',power_pdn_pct=PDN['lateral'],heat='ties: memory kept off logic heat either way (the memory-cooling layer already gives ~32 C)',
          yield_silicon_per_good_vs_single=y['pre-tested sub-stacks (19)']['separate_over_single'],swap='one role crystal at a time (best)'),
      'joined / bridged stack of role crystals (converter under GPU, HBM face-to-face)':dict(memory_bandwidth='face-to-face bonds keep full-class bandwidth',power_pdn_pct=PDN['base only'],latency='one joint',yield_note='each role crystal tested before joining (same yield gain as separate)',swap='swap needs the joint opened (replaceable coupler)'),
      'giant crystal':dict(yield_note='falls as Y^n with size (see giant section)',memory_bandwidth='full in-crystal',swap='none')}
def run:
    grid=[s for s in itertools.product(*[range(1,10)]*5) if sum(s)==10]
    ys={}; better=collections.Counter
    for s in grid:
        sh=[x/10 for x in s]; y=yields(sh)['pre-tested sub-stacks (19)']['separate_over_single']
        ys[str(s)]=y
        better['separate uses less silicon per good system (mid)' if y[1]<1 else ('tie' if y[1]==1 else 'single uses less')]+=1
    sh0=[0.2]*5
    return dict(roles=ROLES,share_grid_points=len(grid),yield_over_share_grid=dict(counts=dict(better),min_mid=min(v[1] for v in ys.values),max_mid=max(v[1] for v in ys.values)),
        yields_equal_shares=yields(sh0),arrangements=arrangements,hbm_per_gpu=hbm_ratio,power=power,head_to_head=compare(sh0),
        standalone=dict(note='each role crystal alone: HBM crystal = memory only (no compute), GPU crystal = compute needing memory links, CPU / core crystals = control, converter crystal = power only; standalone throughput of a role crystal is not a system figure; the "newest tech" per role (tunnels, hollow core, gel, prisms) applies to each the same way as in the single unit'),
        verdict='separate role crystals WIN on yield (less silicon per good system at every share point, the numbers) and on swap/repair; LOSE on memory bandwidth and latency (edge links and hops vs face bonds) and badly on power delivery if the converter crystal sits beside its load (the 21.3 % lateral vs 1.4-2.1 %); TIE on heat and peak PF. Best mix: role crystals joined (converter under GPU, HBM face-to-face or as the 6+2 hex-prism neighbours) = the joined-stack option built from tested role crystals.')
if __name__=='__main__':
    R1=run; importlib.reload(M); R2=run; R1['pass2']='unchanged' if json.dumps(R1,sort_keys=True,default=str)==json.dumps(R2,sort_keys=True,default=str) else 'moved'
    s=json.dumps(R1,indent=1,default=str); fd=os.open('CRYSTAL-HYPERLINK-DISAGG-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,s.encode); os.close(fd)
    print(R1['pass2'],R1['yield_over_share_grid'],json.dumps(R1['arrangements']['P_mean_hops']),json.dumps(R1['yields_equal_shares']['pre-tested sub-stacks (19)']))
