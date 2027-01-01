import numpy as np, math
rng=np.random.default_rng(1)
def chain(n):
    M=[]
    for i in range(n):
        d=rng.uniform(0.01,0.1); f=rng.uniform(0.05,0.5)
        M+= [np.array([[1,d],[0,1]]), np.array([[1,0],[-1/f,1]])]
    return M
M=chain(20)
C=np.eye(2)
for m in M: C=m@C
r=np.array([1e-3,1e-3]); x=r.copy()
for m in M: x=m@x
print("composed vs sequential relative error", np.abs(C@r-x).max()/np.abs(x).max())
# Mobius map of Gaussian q parameter is the ABCD law q2=(A q+B)/(C q+D)
q=complex(0.1,0.2); A,B,Cc,Dd=C.ravel()
print("q out", (A*q+B)/(Cc*q+Dd))
# Prism: exact Snell deviation vs linear paraxial approximation
n=1.5; apex=math.radians(60)
def dev(i):
    r1=math.asin(math.sin(i)/n); r2=apex-r1
    e=math.asin(n*math.sin(r2)); return i+e-apex
for deg in (40,50,60):
    i=math.radians(deg)
    print(f"incidence {deg}: exact deviation {math.degrees(dev(i)):.2f} deg, thin-prism linear {math.degrees((n-1)*apex):.2f} deg")
