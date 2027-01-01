# : HCUPRIC2 = the cup + ricochet-path hybrid re-run properly against the CONFIRMED filed light-only path (/);  "send the 8" (SC--1..8 sent, still sealed, none picked).
from newk_t3255u import NEWK_T3255U
_X=[
('HCUPRIC2','cup + ricochet-path hybrid RE-RUN PROPERLY against the filed light-only path: split of the full light-only path and cup stacking, guide rail holds carriers the whole way, ricochet only damps ( "Feed into hybrid properly please") path cable lane link carrier structure vehicle light optic prism laser cup rail',''),
('HFSLIGHT1','the filed light-only path: light/laser shot straight through free space (air or clear window, not fiber) replacing electrical data wires; ONE big beam / MANY small parallel channels / FEWER larger hybrid all kept ( ""; PPA-FS-A, PPA-FS-C S07, PPA-16 8.3 light cable #261) light optic prism laser path cable lane link wire',' (filed)'),
('HCLEARTHRU1','clear carriers/solids so light energy can pass thru ( "";  "clear and or hollow for laser") fed into the hybrid as the through-light mode light optic path carrier cup structure mats',', fed into hybrid '),
]
_C=[('CHOICE--%d'%i,'optional design choice SC--%d %s'%(i,t),'SEALED CHOICE') for i,t in enumerate(
 ['light optic prism path lane rail carrier hybrid','clear carrier light cup path mats coating','light beam path cable laser hybrid size','cup rail path structure carrier hold','ricochet damper rail path heat carrier','cup light split duct path lane hybrid'],1)]
NEWK_T3258U=list(NEWK_T3255U); _have={k for k,_,_ in NEWK_T3258U}
NEWK_T3258U+=[x for x in _X+_C if x[0] not in _have]
