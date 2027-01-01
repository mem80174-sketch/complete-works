import csv, re, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
L='/workspace/legal/'
B10=L+'bundle-10-tensor-ceramic-overflow-2026-12-27/'
B11=L+'bundle-11-3d-conical-stack-2026-12-27/'
FR=L+'fair-retest-2026-12-29/'
T=L+'day-one-rebuild-2026-12-29/tests/'
Q=chr(96)
P=[
('lane tolls round 1',L+'private-tensor-lane-code-2026-12-26/lane_tolls_sim.py','carry bucket bounds sum drift near one quantum','carry_modes'),
('lane tolls round 2',L+'private-tensor-lane-code-2026-12-26/lane_tolls_round2.py','scale-down and boost, trays, pyramid, cube','scale_boost;trays;pyramid;cube'),
('bundle 10 sims',B10+'step4/sim_bundle10.py','zero drift vs quantized product; 3D cube 59% fewer hops; optical core 0.07-0.42 pJ/MAC; overflow saves 11-27% static power','carry_modes;cube;combos;overflow'),
('bundle 10 combine',B10+'step4/run_bundle10_combine.py','keyword-ranked partners for carry, cube, overflow, hybrid core','search'),
('part 4 lanes and Collatz',B10+'part4_sim/sim_part4.py','85% energy saving vs wide promotion; in-road 2.5x; inverse paths 73% wire energy; Collatz exact round trip','lanes;inroad;collatz'),
('part 4 upgrade 2',B10+'part4_sim/sim_part4_upgrade2.py','every-lane 40-48% fewer drain cycles; prime banks; multiple-of-4; Fibonacci windows','lanes;banks;collatz'),
('part 6 security and GEM',B10+'part6_sim/sim_part6_security_gem.py','99.5% probe detection at 3.8% energy; fallback planes','security;combos'),
('conical entry',B11+'sim_bundle11_conical.py','cone 22% shorter path than T-bus; hex prism fewest hops; ceramic frame; 8-door exits','hub;clusters;combos;exits'),
('cone H-tree W',B11+'sim_cone_htree_w.py','cone with mini H-trees and W overlay','hub'),
('3D X-hub hybrids',B11+'sim_bundle11_3d_xhub_hybrids.py','cone + X-hub + W 29% less energy than H-tree; morphing exits; D/P bypass','hub;letters;bypass;exits'),
('bundle 11 combine',B11+'step4/run_bundle11_combine.py','keyword-ranked partners','search'),
('bundle 11 family ranking',B11+'step4/b11_tag_family_ranking.py','compute-family partner ranking','search'),
('part 5 all vs all',B11+'step4/run_step4_all_vs_all_with_secrets.py','top synergies among hub knobs','search'),
('part 6 all vs all and underlanes',B11+'step4/run_step4_part6_all_vs_all.py','top security synergies; underlanes','security;underlanes'),
('negative exponent scaling',B11+'sim_negexp_scaling_.py','80-90% transport energy saving and 64-3640x multiply vs 512/1024-bit','negexp'),
('negative exponent step 4',B11+'step4/run_step4_negexp_.py','partner ranking','search'),
('Flashpoint roots',B11+'sim_flashpoint_roots_maxloops.py','up to 99% saving vs uniform 512-bit tree','flashpoint;roots'),
('Flashpoint roots step 4',B11+'step4/run_step4_flashpoint_roots_.py','partner ranking','search'),
('three-tier interconnect',B11+'sim_3tier_optical_wave_maxloops.py','optical crossover 1.9-3.4 mm; cladding cuts resistance','interconnect'),
('three-tier step 4',B11+'step4/run_step4_3tier_.py','partner ranking','search'),
('crystal wrap path cut',B11+'sim_crystal_wrap_pathcut_maxloops.py','containment near 99.9%','security'),
('crystal wrap step 4',B11+'step4/run_step4_crystal_wrap_.py','partner ranking','search'),
('temp cloud undo',B11+'sim_tempcloud_undo_.py','containment 99.95% middle','security'),
('full security audit',B11+'sim_full_security_audit_.py','full stack 99.99% middle from assumed fractions','security'),
('four-way sensing and power jumps',B11+'sim_4modality_telemetry_.py','11.8% perf/W lift; repeated squaring up to 102x fewer steps than linear','sensing;power_jump'),
('four-way sensing step 4',B11+'step4/run_step4_4modality_.py','partner ranking','search'),
('sealed backups, color hop, carrier b^k',B11+'ncc_ssc_reference_sim_.py','carrier b^k 3.1-11.1x throughput; hopping','backups;carrier'),
('Nov 18 software rounding and split',L+'10-software-code/swstack/translator/rounding.py','whole-difference rounding and split-and-grow conversion','carry_modes;split_grow'),
('Nov 18 software tests',L+'10-software-code/tests/test_all.py','unit tests of the software stack','split_grow'),
('GPU block catch-net',L+'09-new-ideas/run-gpu-block-/step4/sims_improve_.py','catch-net keeps worst values per block','safety_net'),
('cube all CUDA run',L+'09-new-ideas/run-cube-all-cuda-crush-/RESULTS-.md','hex rooms about 10% fewer hops; turning cubes hurt in chips','cube;clusters'),
('2-bit catch-net bench',L+'09-new-ideas/bench-sw-cuda-/step4/kvq.py','catch-net recovers 39-59% of lost perplexity','safety_net'),
('learned recall rerun',L+'09-new-ideas/bench-sw-cuda-/RESULTS-.md','learned recall level with public method','safety_net'),
('FP64 emulation run',L+'09-new-ideas/run-bloom-fp64-/RESULTS-.md','high precision built from low-precision slices','split_grow'),
('8 open items run',L+'09-new-ideas/run-8open-/RESULTS-.md','cube and packing options','cube'),
('fair retest HoldGate',FR+'batch1-reviewed/02-holdgate/hg2.py','same as standard accumulator','carry_modes'),
('fair retest HoldGate stream',FR+'batch1-reviewed/02-holdgate/stream.py','error-feedback quantizer matches carry','carry_modes'),
('fair retest HoldGate first pass',FR+'batch1-devices/02-holdgate','earlier HoldGate retest','carry_modes'),
]
for d,s in [('028_overflow','overflow'),('029_sandwich','lanes;collatz'),('030_xhub','hub'),('031_underlanes','underlanes'),('032_negexp','negexp;power_jump'),('033_roots','roots;flashpoint'),('034_threetier','interconnect'),('049_security','security'),('050_wrap','security'),('051_tempcloud','security'),('052_sensing','sensing'),('053_backup','backups')]:
    P.append(('fair retest '+d,FR+'batch3-devices/tests/'+d+'/test.py','matches standard practice',s))
P+= [('t04 three-tier interconnect',T+'t04/034-three-tier-interconnect/interconnect_test.py','copper vs optics crossover','interconnect'),
('t04-combos interconnect combos',T+'t04-combos/interconnect_combos.py','negative exponent only; about even with shared-exponent format','negexp;interconnect'),
('t04-combos GEM combos',T+'t04-combos/gem_combos.py','GEM with tensor engine and security','combos'),
('t08a-review HyperID system',T+'t08a-review/system_test.py','HyperIDs with interconnect','combos'),
('zero-drift tester audit',L+'competitive/ZERO-DRIFT-TESTER-SECURITY-AUDIT-2026-12-28.md','black-box leak audit of the tester','carry_modes'),
]
for p in P: assert os.path.exists(p[1]), p[1]
with open('PRIOR-TESTS.csv','w',newline='') as f:
    c=csv.writer(f); c.writerow(['test','path','earlier_claim','retested_in','retest_finding'])
    for p in P: c.writerow(list(p)+['pending'])
print('prior',len(P))
C=[]
def add(src,combo,knobs): C.append([src,combo,knobs])
add('STEP4-XHUB-HYBRIDS-ADDENDUM rank 1','cone + scaled 3D X-hub + global W + K taps + D/P bypass + morphing exits','hub=xhub_w;bypass=1;exits=morph')
add('STEP4-XHUB-HYBRIDS-ADDENDUM rank 2','cone + scaled 3D X-hub + 2-zone W','hub=xhub_2zone')
add('STEP4-XHUB-HYBRIDS-ADDENDUM rank 3','pure 3D cone','hub=cone')
add('STEP4-XHUB-HYBRIDS-ADDENDUM rank 4','X-hub with hollow-hex pairings and 8-door exit','hub=xhub_w;cluster=hollow_hex;doors=8')
add('BENCHMARK-FLASHPOINT-ROOTS loop 6','compact transit + exit-pad Flashpoint + tapered roots + unequal direct paths + D/P + control','fmt=negexp;flash=exit;roots=taper;bypass=1;ctrl=1')
add('bundle 11 STEP4-RESULTS P2','crystal core + hex cluster + cone + sandwiched lanes + in-road + Collatz','hub=cone;cluster=hex;lanes=triad;inroad=1;collatz=1')
add('bundle 11 STEP4-RESULTS M2','hollow hex ring with door pairings + overflow layers','cluster=hollow_hex;overflow=1')
add('bundle 10 STEP4-RESULTS','8-bit carry + early-exit flush + 3D cube + overflow','carry=1;cluster=cube;overflow=1')
add('part 4 upgrade 2','every-lane sub-1 + prime banks','lanes=every;banks=prime')
add('BENCHMARK-NEGEXP','compact negative exponent with residual carry','fmt=negexp;carry=1')
add('BENCHMARK-4MODALITY','squared exponent jumps + sensing closed loop','jump=2;sense=1')
add('BENCHMARK-SEALED-COLOR-HOP','carrier b^k + sealed backups + hopping','carrier=1;backup=1')
add('part 6 security','full security stack + 3 fallback planes','sec=1;fallback=3')
add('BENCHMARK-3TIER','three-tier interconnect + compact payload + Flashpoint','link=3tier;fmt=negexp;flash=exit')
add('lane tolls round 2','scale-down and boost + trays + pyramid','fmt=block;trays=1;lanes=pyramid')
add(' catch-net','low-bit packing + catch-net','fmt=block;net=1')
for fn in ['STEP4-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md','STEP4-PART6-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md']:
    s=open(B11+fn).read()
    for sec in re.split(r'\n## ',s):
        if 'Top Synergies' in sec.split('\n')[0]:
            for m in re.findall(r'\| *(\d+) *\| *'+Q+r'(\w+)'+Q+r' *\| *'+Q+r'(\w+)'+Q,sec)[:5]:
                add(fn+' '+sec.split('\n')[0][:30], m[1]+' + '+m[2], 'knob:'+m[1]+','+m[2])
for fn in sorted(glob.glob(B11+'STEP4-*MAXLOOPS-PRIVATE.md')):
    s=open(fn).read()
    for sec in re.split(r'\n## ',s)[1:]:
        k=sec.split('\n')[0].strip()
        m=re.search(r'Cross[^:]*: (.*)',sec)
        if m:
            pr=sorted(re.findall(r'(\w+) ([\d.]+)',m.group(1)),key=lambda x:-float(x[1]))
            if pr: add(os.path.basename(fn), k+' + '+pr[0][0], 'knob:'+k+','+pr[0][0])
add('STEP4-NEGEXP-SCALING','B10_NEGEXP_SCALE + B10_3D_CUBE','knob:B10_NEGEXP_SCALE,B10_3D_CUBE')
add('STEP4-NEGEXP-SCALING','B10_NEGEXP_SCALE + P5_HOLLOW_HEX_STACK','knob:B10_NEGEXP_SCALE,P5_HOLLOW_HEX_STACK')
add('STEP4-NEGEXP-SCALING','B10_NEGEXP_SCALE + B10_HG_CARRY','knob:B10_NEGEXP_SCALE,B10_HG_CARRY')
add('bundle 11 family ranking','B11_3D_HEX_CUBE_STACK + B10_HG_CARRY','knob:B11_3D_HEX_CUBE_STACK,B10_HG_CARRY')
s10=open(B10+'STEP4-RESULTS.md').read()
for sec in re.split(r'\n### ',s10)[1:]:
    k=sec.split('\n')[0].strip()
    if k=='B10_CER_HEX': continue
    m=re.search(r'1\. \*\*([\w-]+)\*\*',sec)
    if m: add('bundle 10 STEP4-RESULTS', k+' + '+m.group(1), 'ext:'+k+','+m.group(1))
for k,e in re.findall(Q+r'(B10_\w+)'+Q+r' \(top open: '+Q+r'([\w-]+)'+Q,s10): add('bundle 10 STEP4-RESULTS part 4',k+' + '+e,'ext:'+k+','+e)
add('bundle 10 upgrade 2','B10_EVERY_LANE_SUB1 + HWRING-T4537U1','ext:B10_EVERY_LANE_SUB1,HWRING-T4537U1')
for fn in ['STEP4-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md','STEP4-PART6-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md']:
    s=open(B11+fn).read()
    for k,e in re.findall(r'### '+Q+r'(\w+)'+Q+r' \(Civilian-Safe Winners\)\n- \*\*'+Q+r'([\w-]+)'+Q,s): add(fn,k+' + '+e,'ext:'+k+','+e)
add('STEP4-NEGEXP-SCALING','B10_NEGEXP_SCALE + INV434','ext:B10_NEGEXP_SCALE,INV434')
add('bundle 11 family ranking','B11_3D_HEX_CUBE_STACK + HSYSCOOL1','ext:B11_3D_HEX_CUBE_STACK,HSYSCOOL1')
add('bundle 11 family ranking','B11_3D_HEX_CUBE_STACK + HLANE2','ext:B11_3D_HEX_CUBE_STACK,HLANE2')
isp=lambda c: any(x in c[1] for x in ('P7_','HFUELBATT','HWRING','CHOICE--6'))
privc=[c for c in C if isp(c)]
pub=[c for c in C if not isp(c)]
hdr=['source','combo','settings','retest_result']
with open('BEST-COMBOS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(hdr)
    for c in pub: w.writerow(c+['pending'])
    if privc: w.writerow(['private step 4 runs','%d combos with private items, see private/BEST-COMBOS-PRIVATE.csv'%len(privc),'private','see private'])
with open('private/BEST-COMBOS-PRIVATE.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(hdr)
    for c in privc: w.writerow(c+['pending'])
print(len(pub),len(privc))
ex=sorted({c[2].split(',')[1] for c in C if c[2].startswith('ext:')})
items={i['id']:i for i in csv.DictReader(open(L+'day-one-rebuild-2026-12-29/tests/all-things/ITEMS.csv'))}
for e in ex:
    i=items.get(e)
    print(e, (i['mapped_dossier']+' '+i['private']+' '+i['name'][:90]) if i else '?')
