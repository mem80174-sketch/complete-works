#  (the commands for the whole stack, verbatim): ""
# Three rules read as acceptance tests on the combinations already run (20,000 instructions): R1 never take others' data, keep only yours (the other side never sees plaintext during the match; nothing of theirs is left behind: relay residue zero);
# R2 always protect all data (a tap reads at most 0.1% of the signal (A threshold) and no plaintext exists inside a wall); R3 always run perfectly (the side exact, and the match is perfect in all three cases: strict 100%, practical at least 99.99%).
import json
F=json.load(open('../work-match-2026-11-18/full_space.json'))['20000']; W=json.load(open('../work-match-2026-11-18/wall_check.json'))
rows=[]
def add(name,m,win=None,res=None,pt=None):
    ch=m['chain_worst_mid_best']; tap=max(m.get('eavesdropper_one_detector_reads_share',m.get('eavesdropper_one_tap_reads_share',[1,1,1])))
    plain=m.get('other_side_sees_plaintext_during_match',False)
    r1=(not plain) and (res is None or max(res)==0)
    r2=(tap<=1e-3) and (win is None or max(win)==0)
    r3s=min(ch)>=1.0-1e-12; r3p=min(ch)>=0.9999 and m.get('exact_his_side_min',1.0)>=0.9999
    rows.append(dict(name=name,match=ch,tap=tap,plaintext_to_other_side=plain,residue=res,window=win,R1=r1,R2=r2,R3_strict=r3s,R3_practical=r3p,all_three_practical=bool(r1 and r2 and r3p),all_three_strict=bool(r1 and r2 and r3s)))
for k,v in F['classes'].items: add(k,v)
wn=list(F['wall'].keys); NR="two-way volleys as before (no relay)"
def wmeta(n): return [W[c][n].get('plaintext_window_ps',0.0) or 0.0 for c in ('worst','mid','best')]
for n in wn[1:3]+[k for k in wn if k.startswith('(c)') and 'different speeds and lengths' in k]:
    add("FULL DMZ + wall: "+n.replace(' | encrypt on collision, then swap places (stays encoded)',' (order i)').replace(' | ',' | order: '),F['wall'][n][NR],win=wmeta(n))
the='DMZ wipe to placeholder, the takeover erases the CUDA while taking over ()'
add("FULL DMZ + the one-way relay (), no wall",F['relay']['FULL DMZ (key mesh + shielded moving volleys)'][the],res=F['relay']['FULL DMZ (key mesh + shielded moving volleys)'][the]['relay_p_any_residue'])
add("the relay + bypass wall",F['wall'][wn[1]][the],res=F['wall'][wn[1]][the]['relay_p_any_residue'],win=wmeta(wn[1]))
# brain add-ons: lateral inhibition lifts the winner's worst case
for k,m in F['brain'].items:
    if k.startswith('S2') and 'G3' in k and k.endswith('| whole'):
        base=dict(F['classes']['FULL DMZ (key mesh + shielded moving volleys)']); base['chain_worst_mid_best']=m['chain_worst_mid_best']; add("FULL DMZ winner + lateral inhibition + mirrored halves (item 18)",base)
json.dump(rows,open('rules_check.json','w'),indent=1)
for r in rows: print(f"{r['name'][:95]:95s} worst {r['match'][0]*100:.4f}% tap {r['tap']:.1e} R1 {r['R1']} R2 {r['R2']} R3p {r['R3_practical']} R3s {r['R3_strict']}")
