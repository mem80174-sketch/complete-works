import numpy as np
from scipy.io import wavfile
from scipy import signal
L='/workspace/legal/09-new-ideas/full-run-/step4/crystal-hyperlink-/PUBLIC-SONG/'
sr,xm=wavfile.read('wav/PUBLIC-COMPOSE-EQUATION.wav'); 
sr2,xw=wavfile.read(L+'PUBLIC-COMPOSE-EQUATION-.wav'); print(sr,sr2,xw.dtype,xw.shape,xm.shape)
xw=xw/32768.0
# align lengths
n=min(len(xm),len(xw)); a=xm[:n].mean(1); b=xw[:n].mean(1)
# find delay by xcorr on first 5 s
c=signal.correlate(a[:sr*5],b[:sr*5],'full',method='fft'); lag=np.argmax(c)-(sr*5-1); print('mp3 delay samples',lag)
print('wav peak dBFS',20*np.log10(np.abs(xw).max()), 'mp3 peak',20*np.log10(np.abs(xm).max()))
# gate-edge discontinuity analysis on WAV (source, no codec): HP>1k
sos=signal.butter(4,1000,'hp',fs=sr,output='sos')
for name,sig in [('wav',b),('mp3',a)]:
    h=signal.sosfilt(sos,sig); 
    # per 10 ms bins rms around integer seconds vs elsewhere
    t=np.arange(len(h))/sr
    ph=(t%1.0)
    near0=(ph<0.01)|(ph>0.995); near5=(ph>0.495)&(ph<0.51)
    print(name,'HF>1k rms: overall %.2e near-sec-edge(rise) %.2e near-0.5(fall) %.2e other %.2e'%(np.sqrt(np.mean(h**2)),np.sqrt(np.mean(h[near0]**2)),np.sqrt(np.mean(h[near5]**2)),np.sqrt(np.mean(h[~near0&~near5]**2))))
# low band content
f,P=signal.welch(b,sr,nperseg=sr*4)
for lo,hi in [(0,5),(5,20),(20,60),(60,120)]:
    print(lo,hi,'dB rel full-scale rms', 10*np.log10(P[(f>=lo)&(f<hi)].sum()*(f[1]-f[0])+1e-30))
print('total rms dBFS',20*np.log10(np.sqrt(np.mean(b**2))), 'crest',np.abs(b).max()/np.sqrt(np.mean(b**2)))
# stereo channels
for ch in (0,1):
    s=xw[:,ch]; print('ch',ch,'peak',20*np.log10(np.abs(s).max()),'rms',20*np.log10(np.sqrt(np.mean(s**2))))
