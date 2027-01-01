"""Syldrun-style control sketch for row #316 (the #107/#302; picks #17/#18/#19 the). Test code, not a live system.
Modes: HARVEST (daily wave power) -> ALERT -> RAISE (gate/crest up, PTO in survival damping) -> RECOVER.
Irreversible actions (close ship gate, raise crest, dump storage) need a one-time token bound to that exact action (#17),
unless the owner turned on a standing emergency rule (sealed choice #43, OFF by default)."""
import secrets,hashlib
IRREV={'close_gate','raise_crest','dump_store'}
class Gate:
    def __init__(s): s.tokens={}
    def issue(s,action,arg): t=secrets.token_hex(8); s.tokens[t]=hashlib.sha256(f'{action}|{arg}'.encode).hexdigest; return t
    def check(s,t,action,arg):
        h=s.tokens.pop(t,None); return h is not None and h==hashlib.sha256(f'{action}|{arg}'.encode).hexdigest
class Ctl:
    def __init__(s,standing_emergency=False,pto_limit_MN=1.0):
        s.mode='HARVEST'; s.gate=Gate; s.standing=standing_emergency; s.lim=pto_limit_MN; s.log=[]; s.crest_up=False; s.gate_closed=False; s.pto='generate'
    def sense(s,official_warning,local_confirm,force_MN):
        if force_MN>s.lim: s.pto='survival'          # reversible: always allowed
        if official_warning and s.mode=='HARVEST': s.mode='ALERT'
        if not official_warning and s.mode in ('ALERT','RAISE') and not local_confirm: s.mode='RECOVER'
        return s.mode
    def act(s,action,arg='',token=None,vessel_in_gate=False,official_warning=False):
        if action=='close_gate' and vessel_in_gate: s.log.append(('blocked','vessel')); return False
        if action in IRREV:
            ok=(token is not None and s.gate.check(token,action,arg)) or (s.standing and official_warning and action in ('close_gate','raise_crest'))
            if not ok: s.log.append(('blocked','ask_first',action)); return False
        if action=='raise_crest': s.crest_up=True; s.mode='RAISE'
        if action=='close_gate': s.gate_closed=True
        if action=='lower_crest': s.crest_up=False
        s.log.append(('done',action)); return True
