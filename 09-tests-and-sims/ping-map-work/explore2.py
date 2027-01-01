import numpy as np
from scipy.io import wavfile
from scipy import signal
sr,x=wavfile.read('wav/PUBLIC-COMPOSE-EQUATION.wav'); m=x.mean(1)
# HF click band 1.8-2.2k bandpass envelope for perc
b=signal.butter(4,[1900,2100],'bp',fs=sr,output='sos'); y=signal.sosfiltfilt(b,m); env=np.abs(signal.hilbert(y))
env=signal.savgol_filter(env,101,2)
pk,_=signal.find_peaks(env,height=np.percentile(env,99)*0.5,distance=int(0.3*sr))
t=pk/sr
pred=np.arange(0,60,1/1.58208)
print(len(pk),'peaks; first 12',np.round(t[:12],3)); print('pred',np.round(pred[:12],3))
# match
d=[np.min(np.abs(pred-tt)) for tt in t]; print('median abs dev to pred',np.median(d), 'max',np.max(d))
# broadband click: derivative energy >6k in short windows
sos=signal.butter(6,6000,'hp',fs=sr,output='sos'); h=signal.sosfilt(sos,m)
e=np.sqrt(signal.convolve(h**2,np.ones(64)/64,'same'))
print('HF>6k rms overall',np.sqrt(np.mean(h**2)),'peak env',e.max())
pk2,_=signal.find_peaks(e,height=e.max()*0.2,distance=int(0.2*sr))
print([round(p/sr,3) for p in pk2][:40])
