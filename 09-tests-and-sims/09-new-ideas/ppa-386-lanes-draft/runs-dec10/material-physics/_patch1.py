
import re
s = open('mp_report.py').read()
s = re.sub(r"nm = sorted\(.*?\[:0\]\n", "", s, flags=re.S)
old3 = s[s.index("A('Reading: the carbon steel, stainless and aluminum bars are set"):s.index("A('## 4. Winners per tier")]
new3 = '''
pe_t = {cn: R[cn]['bars']['PE']['t_struct']*1000 for cn in CN}
kr = m.coulomb_kp(m.PHI, m.MAT['PE']['wall_deg'])/m.coulomb_kp(m.PHI, m.MAT['CS']['wall_deg'])
bondfail = [cn for cn in CN if all(not R[cn]['bars'][i]['feasible'] for i in R[cn]['bars'] if i.startswith('MIX-A bonded'))]
bondsome = [cn for cn in CN if any(R[cn]['bars'][i]['feasible'] for i in R[cn]['bars'] if i.startswith('MIX-A bonded'))]
A(f"Reading: the carbon steel, stainless and aluminum bars are set by the 3 mm minimum thickness or close to it (stiffness is no limit); UHMW-PE needs {pe_t['best']:.1f} / {pe_t['mid']:.1f} / {pe_t['worst']:.1f} mm (best / mid / worst) for the same deflection and, in the worst case, is set by the 82.2 C limit (peak {R['worst']['bars']['PE']['T_peak']:.2f} C), so heat conduction through a plastic bar is a real size driver. The list of bonded steel-core stacks with a UHMW-PE face has no feasible variant in: {', '.join(bondfail) or 'none'} (the thermal mismatch stress of the face exceeds the strength left in the plastic at that temperature) and has at least one feasible variant in: {', '.join(bondsome)}. UHMW-PE faces draw {kr:.4f} times the drag of steel faces, because its wall friction angle in sand is higher (26.5 against 23.0 deg), the opposite of the dry sliding friction on steel quoted on the sheets (0.12 on the TIVAR sheet, kinetic 0.12-0.20 on the Redco sheet).")
A('')
'''
s = s.replace(old3, new3)
i0 = s.index("A('- MIX-A locked (steel core, UHMW-PE facing, 2 mm)")
i1 = s.index("A('- Steel edge or tips on a UHMW-PE body")
new_l = '''
bw = [(k_, v_) for k_, v_ in be.items() if v_['mix_wins_at_w0']]
gmin = min(v_['gap_at_w0'] for _, v_ in bw); gmax = max(v_['gap_at_w0'] for _, v_ in bw)
bemin = min(v_['break_even_w'] for _, v_ in bw if not isinstance(v_['break_even_w'], str)); bemax = max(v_['break_even_w'] for _, v_ in bw if not isinstance(v_['break_even_w'], str))
def gaprange(cn):
    g = [w[cn][t]['best_mix']['t'][t]-w[cn][t]['best_single']['t'][t] for t in m.TIERS]
    fam = sorted({' '.join(w[cn][t]['best_mix']['cand'].split()[:2]) for t in m.TIERS})
    return f"{f4(min(g))} to {f4(max(g))} ({', '.join(fam)})"
A(f"- MIX-A locked (steel core, UHMW-PE facing): beats the single-material winner in {len(bw)} of 18 cells when its two extra made parts are not counted (weight 0), by {f4(gmin)} to {f4(gmax)}; those cells are {'; '.join(k_ for k_, _ in bw)}. With the extra parts counted in full, the best mix is behind in every cell; gap range of the best mix: worst {gaprange('worst')}, mid {gaprange('mid')}, best {gaprange('best')}. Break-even weights of the extra parts, where the mix wins at weight 0, run from {f4(bemin)} to {f4(bemax)} (section 7). A bench count of the real work of cutting a facing strip and a locking groove would settle it.")
bar = R['worst']['bars']
A(f"- Why MIX-A is physically attractive: its steel core is {R['mid']['bars']['MIX-A locked 1-sided face 2 mm']['t_struct']*1000:.1f} mm (the minimum) while a UHMW-PE-only bar has to be {pe_t['best']:.1f} to {pe_t['worst']:.1f} mm thick, the steel core carries the heat away (peak {bar['MIX-A locked 1-sided face 2 mm']['T_peak']:.2f} C in the worst case against {bar['PE']['T_peak']:.2f} C for plain UHMW-PE), and the plastic face keeps the longest wear life ({bar['MIX-A locked 1-sided face 2 mm']['life_h']:.1f} h worst-case life against {bar['CS']['life_h']:.1f} h for carbon steel). This needs the free-sliding (bolted or locked) joint: bonded faces fail the thermal mismatch check in the worst case.")
'''
s = s[:i0] + new_l + s[i1:]
j0 = s.index("A('- Steel smooth zone plus UHMW-PE notched zone (MIX-C)")
j1 = s.index("A('- Stainless steel and aluminum never win a cell.")
s = s[:j0] + '''
cwin = [(cn, t) for cn in CN for t in m.TIERS if w[cn][t]['best_mix']['cand'].startswith('MIX-C')]
A(f"- Steel smooth zone plus UHMW-PE notched zone (MIX-C): the best mix in {len(cwin)} of 18 cells, never a winner; its gaps are in the MIX-C column above. The splice is assumed to carry bending: ASSUMED.")
''' + s[j1:]
k0 = s.index("A('- Stainless steel and aluminum never win a cell.")
k1 = s.index("A('- Not modelled, leftovers to watch")
s = s[:k0] + '''
A(f"- Stainless steel and aluminum never win a cell. Stainless costs {m.MAT['SS']['price']/m.MAT['CS']['price']:.4f} times the carbon steel per kg and its sand wear figure is 3.6 times the UHMW-PE chart value; aluminum is lightest but costs {m.MAT['AL']['price']/m.MAT['CS']['price']:.4f} times carbon steel per kg and has 60 % import reliance. Their gaps are in the table above. Leftover: aluminum wear and wall friction in sand have no published figure found (ASSUMED).")
A(f"- The published sand wall friction chart (Lanzerstorfer 2021) shows UHMW-PE with the higher wall friction angle than steel in silica sand. This reverses the usual low-friction advantage of UHMW-PE; in this model it costs UHMW-PE {(kr-1)*100:.4f} percent more drag per bar than carbon steel. Leftover: the chart was read by eye (about 1 deg), and the sand tested was a 155 micron silica sand.")
''' + s[k1:]
s = s.replace(r", as an estimate of Dec 10, 2026 runs did not find it better than the plain carbon steel or plain UHMW-PE bar in every tier", "")
open('mp_report.py','w').write(s)
