from load import *
import collections
SEALED=set(n for n,x in led.items if x['filed_status']=='SEALED')|{43,303,304}
NAP=set(n for n,x in led.items if x['filed_status']=='NOT-A-PRODUCT')
KEPT=set(n for n,(s,d) in dest.items if d.startswith('kept out'))
H8={58,341,322,323,365,369,375,36,318,354,370}   # moved to held PN-8H
FILEDLOG={'PN-8A':'64/209,401','PN-8BC':'64/209,404','PN-8D':'64/209,407'}
def name(n):
    if n in SEALED: return 'Sealed item (named only)'
    t=(led[n]['plain_name'] if n in led else master[n].split(' | ')[0])
    t=re.sub(r'\*\*','',t).strip
    return (t[:118]+'…') if len(t)>120 else t
def vhead(v):
    m=re.match(r'^[A-Za-z\-]+',v.strip); return (m.group(0) if m else '').upper
ROOMRE=re.compile(r'WEAK SPOT|FLAG at|still (needs|assumption|open)|needs_sim|unless|but only|not yet|fails? |FAIL',re.I)
def filing(n):
    if n in SEALED: return ('SEALED','sealed - not for filing (trade-secret plan)','')
    if n in (380,381): return ('PN-9A','IN TODAY\'S PN-9A (unfiled draft; claims '+('19-29' if n==380 else '10-13')+' approved Dec 1, 2026)','PN-9A JX-PPA-037 (not filed)')
    if n in (378,379): return ('UNFILED','UNFILED (new in full run; not in any packet)','')
    if n in H8: return ('UNFILED','UNFILED - HELD in PN-8H for counsel (export / secrecy-order review)','PN-8H JX-PPA-036 (held)')
    if n==320: return ('UNFILED','UNFILED - HOLD (counsel first)','')
    if n in NAP: return ('NOTITEM','NOT A FILING ITEM (policy / rule / naming row)','')
    if n in KEPT: return ('UNFILED','UNFILED as its own item (policy/security note; concept already in filed text in general wording)', led[n]['filed_app']+' '+led[n]['filed_appno'] if led[n]['filed_app'] else '')
    x=led[n]; st=x['filed_status']
    if st=='FILED': return ('FILED','FILED','%s %s'%(x['filed_app'],x['filed_appno']))
    d=dest.get(n,('',''))[1]
    for k,a in FILEDLOG.items:
        if d.startswith(k): 
            lab=k
            return ('FILED','FILED (%s now; %s)'%(k,'was general wording only' if st=='GENERAL' else 'was a gap'), '%s %s'%(k,a) + ((' (+ earlier '+x['filed_app']+' '+x['filed_appno']+' general)') if st=='GENERAL' and x['filed_app'] else ''))
    return ('UNFILED','UNFILED (unclassified - check)','')
MANUAL={
 84:('AT LIMIT','Sim: pendulums keep time and store motion but cannot create energy (must be driven) - physics ceiling','SIM'),
 150:('AT LIMIT','Sim: ambient harvest only runs tiny loads; external power still needed for compute - physics-bound, no further sim gain','SIM'),
 293:('AT LIMIT','Sim: two-way transducers sense well; harvest stays micro-to-milliwatts - physics-bound','SIM'),
 210:('AT LIMIT','Heat-helps-conversions: sim 3.15 / 7.16 / 14.78% of waste heat back to work (Carnot x real fraction); reproduced exactly in the Dec 1 full run (no further sim gain); sim says low-grade heat is better used as heat. New #379 net model is stricter (mid-size chip/rack: does not pay at mid)','SIM'),
 320:('AT LIMIT','Hold item. Sims FAIL as stoppers (energy scale far too small; delivery too slow); no further sim gain; counsel first','SIM'),
 201:('ROOM TO IMPROVE','Sim: glass is near its Rayleigh floor; new-fiber gains are in hollow-core, not in shapes inside the glass','SIM'),
 264:('AT LIMIT','STRENGTHEN-PASS MAXED item 8: "#264 super cable loses less at equal copper" - sim failed; demote, do not improve (as a standalone claim)','MANUAL'),
 286:('AT LIMIT','STRENGTHEN-PASS MAXED (PPA-18 note): the H-tree SHAPE alone is maxed; value is only in the unit-chain system combination','MANUAL'),
 244:('WAITING ON REAL TESTING','Registered sim FAILS only for the storm use (neutral air barely conducts); other uses unmeasured; bench needed','SIM'),
 245:('WAITING ON REAL TESTING','Same sim as #244 (fails only for the storm use); other uses unmeasured; bench needed','SIM'),
 212:('ROOM TO IMPROVE','Sim FAILS as worded (input is analog until sampled); passes if reworded as "minimal analog" (#222) - reword at conversion','SIM'),
 126:('ROOM TO IMPROVE','Sim FAILS vs DRAM density unless ~100 layers at short wavelength; volumetric sim still needs to be built','SIM'),
 40:('WAITING ON REAL TESTING','Control layer / Syldrun: CPU bench on a 0.5B model only (learned recall level with public method; gap-trained 82 vs 80 on GSM8K, inside noise); larger-model test on hold by the word ()','BENCH'),
 107:('WAITING ON REAL TESTING','Syldrun as control layer: same small CPU bench as #40; larger-model test on hold ()','BENCH'),
 378:('ROOM TO IMPROVE','Memory stick: power cut still needed at mid 17.0x (A, DDR5 DIMM, with Syldrun) / 4.0x (B E3.S 25 W) down to 1.3x (B card slot); only path C fits as-is (1.0x). All sim, Syldrun duty ASSUMED 50-70%','SIM'),
 379:('WAITING ON REAL TESTING','Heat split cell: sim only (ZT and overhead ASSUMED). Mid-size/small chip heat does not pay at mid; ceramic ion cells below 100 C not possible; exhaust lane is the real one','SIM'),
 380:('WAITING ON REAL TESTING','Rubik\'s-cube rooms: sims reproduced exactly (capsule rooms catch 52-83% of stray light, 20-42 dB less leakage); sim only; Penn State 2013 abstract flagged vs claims 20-22','SIM'),
 381:('WAITING ON REAL TESTING','New magnetism (altermagnet) uses: sims reproduced exactly; real films / devices not yet measured','SIM'),
}
def tech(n):
    if n in SEALED: return ('SEALED','Sealed - named only; not assessed in this report','SEALED')
    if n in MANUAL: return MANUAL[n]
    if n in NAP: return ('AT LIMIT','Policy / rule row: nothing to build or simulate further','POLICY')
    if n in KEPT: return ('AT LIMIT','Policy / security / strategy note, not a build item: no further sim gain possible','POLICY')
    h=heat.get(n,{})
    if h.get('lane')=='recovery pays (sim mid)' and h.get('heat_type')=='engine_exhaust' and h.get('size')=='large':
        return ('ROOM TO IMPROVE','Exhaust-heat recovery (heat split cell / thermoelectric skin) now models net +12.375% of heat at mid, up to +19.893% best (sim, ZT and overhead ASSUMED); Carnot ceiling 55.71% mid','SIM')
    ss=sims.get(n,[])
    heads=[vhead(v) for k,v in ss]
    if ss:
        if any(re.search(r'PHYSICAL-TEST-NEEDED',v,re.I) for k,v in ss):
            return ('WAITING ON REAL TESTING','Registered sim says a physical test is needed','SIM')
        for k,v in ss:
            if vhead(v) in('PARTIAL','MIXED') or ('FAIL' in vhead(v) and any(h2=='PASS' for h2 in heads)) or re.search(r'WEAK SPOT|FLAG at|still (needs|assumption|open)|needs_sim|unless',v):
                return ('ROOM TO IMPROVE',re.sub(r'\s+',' ',v)[:170],'SIM')
        return ('WAITING ON REAL TESTING','Sim-only: registered sim(s) pass or help; needs bench / prototype','SIM')
    return ('WAITING ON REAL TESTING','No row-specific sim; covered only by the combine tag-model score and the model-wide heat/rooms/magnetism sims; needs bench','TAGMODEL')
def heatlane(n):
    h=heat.get(n)
    if not h: return ''
    if h['lane']=='private': return 'private'
    g=h.get('closable_gap_pct') or {}
    return '%s/%s: %s (net mid %s%%)'%(h.get('heat_type','').replace('_','/'),h.get('size'),h['lane'],g.get('mid'))
