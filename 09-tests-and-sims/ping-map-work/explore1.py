import numpy as np, glob, os
from scipy.io import wavfile
from scipy import signal
def load(n):
    sr,x=wavfile.read(f'wav/{n}.wav'); x=x.astype(float)
    return sr,x
for n in ['PUBLIC-COMPOSE-EQUATION','PUBLIC-SYMPHONY','PUBLIC-CHORD','PUBLIC-FORWARD-INVERSE','PUBLIC-BAO-REWIND','PUBLIC-STEM-MIST-12s','PUBLIC-TRACK-MOON-SONG','PUBLIC-STEM-BIG-SMALL-12s']:
    sr,x=load(n); m=x if x.ndim==1 else x.mean(1)
    N=len(m); w=np.hanning(N); S=np.abs(np.fft.rfft(m*w))**2; f=np.fft.rfftfreq(N,1/sr)
    tot=S.sum()
    bands=[(0,20),(20,60),(60,120),(120,500),(500,2000),(2000,8000),(8000,22050)]
    print(n, ' '.join(f"{a}-{b}:{100*S[(f>=a)&(f<b)].sum()/tot:.2f}%" for a,b in bands))
    # top peaks
    Sd=10*np.log10(S/S.max()+1e-30)
    pk,pr=signal.find_peaks(Sd,prominence=20,distance=int(2*N/sr))
    top=sorted(pk,key=lambda i:-Sd[i])[:14]
    print('  peaks:',[(round(f[i],1),round(Sd[i],1)) for i in top])
