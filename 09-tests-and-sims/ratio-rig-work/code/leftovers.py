import numpy as np
from scipy.integrate import quad
from scipy.stats import binom
P=dict(Om=0.3153,eOm=0.0073,OL=0.6847,eOL=0.0073,H0=67.36,wc=0.1200,ewc=0.0012,wb=0.02237,ewb=0.00015)
r=P['OL']/P['Om']; er=r*np.sqrt((P['eOL']/P['OL'])**2+(P['eOm']/P['Om'])**2)
print('OL/Om Planck', repr(r), 'err(uncorrelated)',er, 'flat-correlated err', P['eOm']/P['Om']**2)
R=P['wc']/P['wb']; eR=R*np.sqrt((P['ewc']/P['wc'])**2+(P['ewb']/P['wb'])**2); print('wc/wb',repr(R),eR)
zeq=r**(1/3)-1; ezq=(1/3)*r**(-2/3)*(P['eOm']/P['Om']**2); print('z_eq planck',repr(zeq),'err(flat, from Om)',ezq)
t=(2/3)/2.23; print('2/3/2.23',repr(t),'gap',t-zeq)
print('2.1716/(2/3)',2.1716*1.5,'exact r*1.5',r*1.5,'gap to 3.23',3.23-r*1.5)
diff=R-r; print('diff',repr(diff),'gap to 3.23',3.23-diff, 'err', np.sqrt(eR**2+(P['eOm']/P['Om']**2)**2))
print('8/3-r',8/3-r)
for lab,Om,eOm,H0 in [('DESI DR2 BAO alone',0.2975,0.0086,None),('DESI DR2 BAO+CMB',0.3027,0.0036,68.17)]:
    OL=1-Om; rr=OL/Om; err=eOm/Om**2; z=rr**(1/3)-1; ez=(1/3)*rr**(-2/3)*err
    print(lab,'OL/Om',rr,'+/-',err,'z_eq',z,'+/-',ez,'gap(2/3/2.23 - z)',t-z,'rr*1.5',rr*1.5,'gap 3.23-',3.23-rr*1.5,'Planck R - rr',R-rr,'gap 3.23-(R-rr)',3.23-(R-rr),'8/3-rr',8/3-rr)
# lookback time to z_eq (flat LCDM, radiation neglected), Planck
def lb(z,H0,Om):
    f=lambda zz:1/((1+zz)*np.sqrt(Om*(1+zz)**3+1-Om))
    return quad(f,0,z)[0]*977.792221/H0
print('lookback to z_eq Planck (Gyr)',lb(zeq,67.36,0.3153), 'age-ish',lb(1e4,67.36,0.3153))
print('lookback to z_eq DESI+CMB',lb(0.3027**-1*(1-0.3027)**0 and ((1-0.3027)/0.3027)**(1/3)-1,68.17,0.3027))
# neutrino
n5=2.517e-3/7.42e-5; e5=n5*np.sqrt(((0.026+0.028)/2/2.517)**2+((0.21+0.20)/2/7.42)**2)
n6=2.513e-3/7.49e-5; e6=n6*np.sqrt(((0.021+0.019)/2/2.513)**2+(0.19/7.49)**2)
print('NuFIT5.0',repr(n5),e5,'NuFIT6.0 IC24+SK NO',repr(n6),e6,'change',n6-n5,'gap to 34:',34-n5,34-n6)
# CODATA
mnmp18,mnmp22=1.00137842,1.00137841946; mpme18,mpme22=1836.15267343,1836.152673426
print('mn/mp 2022-used',mnmp22-mnmp18,'mp/me 2022-2018',mpme22-mpme18)
dm22=1.29333251; me=0.51099895069; print('(mn-mp)/me 2022',repr(dm22/me),' vs notes 2.53098829 diff',dm22/me-2.53098829, ' me/mp 2022',repr(1/mpme22))
# binomial for pair families
print('binom P(X>=7|27,0.10)',binom.sf(6,27,0.10),' with 0.1:', binom.sf(6,27,0.1))
