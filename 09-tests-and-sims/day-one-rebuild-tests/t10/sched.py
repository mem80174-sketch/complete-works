import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
rng=np.random.default_rng(5457)
PHI=(1+5**0.5)/2; G=PHI-1
def vdc(i,b=2):
    r=0.0; f=1/b
    while i: r+=f*(i%b); i//=b; f/=b
    return r
def chaos(n,x=0.1234):
    o=[]
    for _ in range(n):
        x=3.99*x*(1-x); o.append(x)
    return np.array(o)
def mobius(n):
    mu=[1]*(n+1); pr=[True]*(n+1)
    for i in range(2,n+1):
        if pr[i]:
            for j in range(i,n+1,i):
                if j>i: pr[j]=False
                mu[j]=-mu[j]
            for j in range(i*i,n+1,i*i): mu[j]=0
    return np.array(mu[1:])
def fibword(n):
    a,b='0','01'
    while len(b)<n: a,b=b,b+a
    return np.array([int(ch) for ch in b[:n]])
def seq(kind,n,off=0.0):
    k=np.arange(1,n+1)
    if kind=='golden': return (k*G+off)%1
    if kind=='fib': return ((k*610)%987)/987
    if kind=='chaos': return chaos(n,0.1+off%0.8)
    if kind=='golden+chaos': return (k*G+0.1*chaos(n)+off)%1
    if kind=='mobius':
        m=mobius(n); return (np.cumsum(0.381966+0.1*m)+off)%1
    if kind=='golden+fib+chaos+mobius':
        m=mobius(n); fw=fibword(n)
        return (k*G+0.05*chaos(n)+0.03*m+0.02*fw+off)%1
    if kind=='root2': return (k*(2**0.5-1)+off)%1
    if kind=='plastic': return (k*(1.3247179572-1)+off)%1
    if kind=='vdc': return np.array([vdc(i) for i in k])
    if kind=='random': return rng.random(n)
    if kind=='even': return (np.arange(n)/n+off)%1
    if kind=='periodic': return np.full(n,off%1)
    raise ValueError(kind)
KINDS=['golden','fib','chaos','golden+chaos','mobius','golden+fib+chaos+mobius','root2','plastic','vdc','random','even','periodic']
