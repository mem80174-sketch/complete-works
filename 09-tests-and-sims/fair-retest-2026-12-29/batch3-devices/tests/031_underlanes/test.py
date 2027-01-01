prim,rnd=16*512,16*16
print('total tracks both designs',prim+rnd)
print('underlane vias',2*rnd,'standard router vias if it also uses the lower layer',2*rnd)
print('main-layer share freed',rnd/(prim+rnd))
