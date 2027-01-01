import numpy as np
def diff(depths,f):
  N=len(depths); w=0.05
  ph=np.exp(-2j*2*np.pi*f/343*2*depths)
  th=np.linspace(-np.pi/2,np.pi/2,181)
  x=np.arange(N)*w
  I=np.abs((ph[None,:]*np.exp(1j*2*np.pi*f/343*x[None,:]*np.sin(th)[:,None])).sum(1))**2
  s=I.sum(); return (s*s-(I**2).sum())/((len(I)-1)*(I**2).sum())
N=17; D=0.1
qrd=np.array([(n*n)%N for n in range(N)])/N*D
g=(1+5**0.5)/2
gold=np.array([(n*g)%1 for n in range(N)])*D
fib=[1,1]
while len(fib)<N: fib.append(fib[-1]+fib[-2])
fib=np.array([v%N for v in fib])/N*D
c=[0.3]
for _ in range(N-1): c.append(3.9*c[-1]*(1-c[-1]))
ch=np.array(c)*D
fs=np.linspace(500,4000,36)
for n,s in (('qrd',qrd),('golden',gold),('fibonacci',fib),('chaos',ch)):
  print(n,round(np.mean([diff(s,f) for f in fs]),3))
for spl in (60,80,100): print(spl,'dB acoustic W/m2',10**((spl-120)/10))
print('passive linear walls cannot move energy to a new frequency')
