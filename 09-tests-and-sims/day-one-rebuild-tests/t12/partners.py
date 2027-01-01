import json, os, math, io, contextlib
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()):
    import system as S
R=S.R; M=S.M
b=S.results['ordinary']['baseline']; br=S.system(b,'ordinary',0.01)
P={}
# memory stick and shared memory pool: distance to memory
P['012 memory stick']={f'{mm}mm_pJ_per_MAC':br['bits']*M.e_wire(1,mm)/16 for mm in (1,5,20)}
P['024 shared memory pool']={'sram_read_pJ_per_value':M.E['sram8k_64b']*br['bits']/64,'vs_math':M.E['sram8k_64b']*br['bits']/64/br['math_pJ']}
# cooling partners: leakage saving
P['013/020/023 cooling']={f'{d}K':br['static_pJ']*(1-2**(-d/30))/br['total_pJ'] for d in (2,5,10)}
# crystal hyperlink and LightGate: optical link break-even
P['017/018 optical links']={'break_even_fJ_bit_at_5mm':M.FJ_BIT_MM*5,'break_even_fJ_bit_at_1mm':M.FJ_BIT_MM}
# cone intake
P['002 cone intake']={'cone_vs_tbus_mean_path':R['hub']['cone']['mean_mm']/R['hub']['tbus']['mean_mm']}
# probe stack golden-ratio timing: bank conflicts
P['043 golden-ratio timing']={'golden_bank_depth':R['banks']['golden_16'],'prime':R['banks']['prime_17']}
# AI vision and synthetic brain as workloads: heavy-tailed activations
P['026/135 workloads']={'heavy_tail_best_vs_base':S.results['heavy_tail']['best_pJ']/S.results['heavy_tail']['baseline_pJ']}
# consoles: power budget
P['039/041 consoles']={'TMAC_s_in_10W':10/(br['total_pJ'])}
# split cells: waste heat recovery upper bound
P['021 split cells']={'carnot_at_350K_300K':1-300/350}
# battery and capacitor store: burst buffering
a=M.traffic(); P['111 hybrid store']={'peak_to_mean_load':float(a.max()/a.mean()),'p99_to_mean':float(np.percentile(a,99)/a.mean())}
P['116/126/102-104 power supply']={'watts_at_100_TMAC_s':br['total_pJ']*100}
# security neighbors
P['019/025/054/057/058 security']={'check_share_per_512_ops':R['security']['overhead_total_pJ']/512/br['total_pJ']}
# radiation shielding: bit error rate effect on ECC
P['124 radiation shielding']={'secded_overhead':8/64}
# quantum: classical control math
P['035-038 quantum control']={'note':'classical control of qubits needs this kind of math; no quantum speedup modeled','fp_energy_pJ':S.system({'fmt':'float'},'wide',0.01)['total_pJ']}
# ceramic
P['122/123 ceramic']={'saving_per_3K':br['static_pJ']*(1-2**(-3/30))/br['total_pJ']}
# catalog lanes
P['142 nested lanes']={'under_width':R['lanes']['under']['width_tracks'],'every_width':R['lanes']['every']['width_tracks']}
P['145 cross-cutting']={'safety_net_outlier_gain':1-S.results['outliers']['best_pJ']/S.results['outliers']['baseline_pJ']}
P['045 prism spacer']={'carrier_channels':8}
P['076 dataplex']={'kW_per_1000_chips_at_100TMAC':br['total_pJ']*100}
json.dump(P,open('raw/partners.json','w'),indent=1,default=float)
print(json.dumps(P,default=float))
