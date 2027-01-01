import numpy as np
from fractions import Fraction
r=np.random.default_rng(0)
x=r.uniform(1,2,1000)*2.0**r.integers(-100,100,1000)
m,e=np.frexp(x)  # m in [0.5,1)
print('mantissa range',m.min(),m.max())
y=r.uniform(1,2,1000); m2,e2=np.frexp(y)
p=m*m2; ep=e+e2
print('product equals float64 product',np.allclose(np.ldexp(p,ep),x*y))
print('bits for 48-bit mantissa and 16-bit exponent',1+48+16,'float with same fields',1+48+16)
print('rescale cycles: barrel shifter 1, exponent add 1, repeated squaring for 2^1024 10')
