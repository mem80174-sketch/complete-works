def face(Es,Ec=70e9,w=20,s=1.5): return (w+s)/(w/Ec+s/Es)
def D(E1,t1,c,E2,t2):
  a1,a2=E1*t1,E2*t2; d=c+(t1+t2)/2
  return a1*a2/(a1+a2)*d*d+E1*t1**3/12+E2*t2**3/12
B=[('C1',3,20,200e9,1.2,21.16),('C2',3,20,20e9,4.0,17.84),('M1',4,30,70e9,1.8,24.48),('P1',4,40,70e9,2.0,29.71)]
st=200e9*0.006**3/12
print('steel 6mm D',st,'per kg',st/47.1)
for n,tc,c,Eb,tb,m in B:
  for sn,Es in (('elastomer',1e7),('resin',1e9),('rigid',70e9)):
    d=D(face(Es),tc/1e3,c/1e3,Eb,tb/1e3)
    print(n,sn,'D',round(d),'per kg',round(d/m))
  fg=D(20e9,2e-3,c/1e3,20e9,2e-3); fm=2*0.002*1850+c/1e3*80
  print(n,'fiberglass sandwich D',round(fg),'mass',round(fm,1),'per kg',round(fg/fm))
