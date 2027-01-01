#  FULL run for the 18 filed provisionals +  improve loop. 3 knobs + 5 sealed choices. Nothing filed.
from newk_t3269u import NEWK_T3269U
_X=[('HFULLRUN3270','full run since day one because some things can be improved;  ( "") rule security filing update light heat cool latch path',''),
('HFULL18','which of the new results improve each of the 18 filed provisionals, by how much, and new matter or not () filing update security rule light heat cool fin latch path carrier',''),
('HIMPROVE1','the new stuff can be improved, or at  ( "") improve light relay gyro latch fin heat cool polar isolator carrier','')]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['metre relay can stabilized lane gyro pilot light beam','two-stage diverse seal latch valve strip chamber cooling channel link gpu compute neck diverse pilot-operated vote','polarization-safe light window isolator faraday polar optic','deep thin liquid fins immersion cooling copper heat rack','filing bundle new provisional security rule'],1)]
NEWK_T3270U=list(NEWK_T3269U); _h={k for k,_,_ in NEWK_T3270U}
NEWK_T3270U+=[x for x in _X+_C if x[0] not in _h]
