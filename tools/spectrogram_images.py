import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.signal import stft
rng=np.random.default_rng(1)
fs=16000;T=2.0;n=int(fs*T);t=np.arange(n)/fs
x=np.zeros(n)
def vowel(t0,t1,f0a,f0b,forms,bws):
    global x
    i0,i1=int(t0*fs),int(t1*fs);tt=np.arange(i1-i0)/fs
    f0=np.linspace(f0a,f0b,len(tt));ph=2*np.pi*np.cumsum(f0)/fs
    sig=np.zeros(len(tt))
    for h in range(1,60):
        fh=f0*h;amp=np.zeros(len(tt))
        for fc,bw in zip(forms,bws): amp+=1/(1+((fh-fc)/bw)**2)
        amp*=(fh<7500)/h**0.3
        sig+=amp*np.sin(h*ph)
    env=np.minimum(1,np.minimum(tt/0.03,(tt[-1]-tt)/0.03))
    x[i0:i1]+=0.5*sig/np.max(np.abs(sig))*env
vowel(0.15,0.70,120,150,[700,1200,2600],[120,150,250])
vowel(0.80,1.20,150,110,[300,2200,3000],[80,200,250])
# plosive burst
i0,i1=int(0.76*fs),int(0.785*fs);x[i0:i1]+=0.4*rng.standard_normal(i1-i0)*np.hanning(i1-i0)
# fricative s: high-pass noise
i0,i1=int(1.30*fs),int(1.80*fs);nz=rng.standard_normal(i1-i0)
N=np.fft.rfft(nz);f=np.fft.rfftfreq(i1-i0,1/fs);N*=1/(1+np.exp(-(f-4500)/300));nz=np.fft.irfft(N,i1-i0)
x[i0:i1]+=0.25*nz/np.max(np.abs(nz))*np.hanning(i1-i0)**0.3
x+=0.003*rng.standard_normal(n)
def spec(win_ms,hop_ms=5):
    nper=int(fs*win_ms/1000);hop=int(fs*hop_ms/1000)
    f,tt,Z=stft(x,fs,nperseg=nper,noverlap=nper-hop,nfft=max(1024,nper),window="hann")
    return f,tt,np.abs(Z)**2
f,tt,P=spec(25,10)
dB=10*np.log10(P+1e-10);dB=np.maximum(dB,dB.max()-80)
# mel
def melfb(nm,nfft_bins,fmax):
    mel=lambda h:2595*np.log10(1+h/700);inv=lambda m:700*(10**(m/2595)-1)
    pts=inv(np.linspace(0,mel(fmax),nm+2));fb=np.zeros((nm,nfft_bins))
    for i in range(nm):
        l,c,r=pts[i:i+3]
        fb[i]=np.clip(np.minimum((f-l)/(c-l),(r-f)/(r-c)),0,None)
    return fb,pts[1:-1]
fb,cent=melfb(80,len(f),8000)
M=fb@P;Mdb=10*np.log10(M+1e-10);Mdb=np.maximum(Mdb,Mdb.max()-80)
# Fig1: types
fig,ax=plt.subplots(2,2,figsize=(13,8.5),constrained_layout=True)
a=ax[0,0];a.imshow(P,origin="lower",aspect="auto",extent=[0,T,0,8000],cmap="viridis");a.set_title("A  Linear amplitude (power), linear Hz\nonly the loudest vowel is visible")
a=ax[0,1];a.imshow(dB,origin="lower",aspect="auto",extent=[0,T,0,8000],cmap="viridis");a.set_title("B  Log (dB) spectrogram, linear Hz\nquiet parts (burst, 's') now visible")
a=ax[1,0];a.imshow(Mdb,origin="lower",aspect="auto",extent=[0,T,0,80],cmap="viridis");a.set_title("C  Log-MEL spectrogram (80 mel bands)\nlow frequencies get more space")
tk=[0,200,500,1000,2000,4000,8000];mel=lambda h:2595*np.log10(1+h/700)
a.set_yticks([mel(h)/mel(8000)*80 for h in tk]);a.set_yticklabels([str(h) for h in tk])
a=ax[1,1];a.imshow(dB,origin="lower",aspect="auto",extent=[0,T,0,8000],cmap="viridis");a.set_yscale("symlog",linthresh=500);a.set_ylim(0,8000)
a.set_yticks([0,250,500,1000,2000,4000,8000]);a.set_yticklabels(["0","250","500","1000","2000","4000","8000"]);a.set_title("D  Log-FREQUENCY axis (ticks double: 500,1000,2000,...)\nSame data as B, only the y-axis spacing differs")
for a in ax.flat:a.set_xlabel("Time (s)");a.set_ylabel("Frequency (Hz)" if a is not ax[1,0] else "mel band (labels = Hz)")
fig.suptitle("How to tell the types apart: look at colour scale (power vs dB) and y-axis spacing (linear vs mel/log)",fontsize=13)
fig.savefig("/home/user/SRSL/spectrogram_images/1_types.png",dpi=110)
# Fig2: narrow vs wide
fig,ax=plt.subplots(1,2,figsize=(13,4.8),constrained_layout=True)
for a,w,name in [(ax[0],50,"NARROWBAND (50 ms window)\nharmonic stripes visible = pitch"),(ax[1],5,"WIDEBAND (5 ms window)\nvertical striations (pitch pulses), thick formant bands")]:
    f2,t2,P2=spec(w,2 if w==5 else 5);d=10*np.log10(P2+1e-10);d=np.maximum(d,d.max()-70)
    a.imshow(d,origin="lower",aspect="auto",extent=[0,T,0,8000]);a.set_ylim(0,5000);a.set_title(name);a.set_xlabel("Time (s)");a.set_ylabel("Hz")
fig.savefig("/home/user/SRSL/spectrogram_images/2_narrow_vs_wide.png",dpi=110)
# Fig3: annotated
fig,a=plt.subplots(figsize=(13,6),constrained_layout=True)
f3,t3,P3=spec(40,5);d=10*np.log10(P3+1e-10);d=np.maximum(d,d.max()-75)
a.imshow(d,origin="lower",aspect="auto",extent=[0,T,0,8000]);a.set_ylim(0,6000)
kw=dict(color="white",fontsize=10,ha="center",bbox=dict(boxstyle="round",fc="black",alpha=.6),arrowprops=dict(arrowstyle="->",color="white"))
a.annotate("silence (dark)",(0.07,300),(0.2,5200),**kw)
a.annotate("voiced vowel:\nharmonic stripes\n(spacing = pitch)",(0.45,800),(0.5,3600),**kw)
a.annotate("formants:\nbroad bright bands",(0.55,1250),(0.9,2900),**kw)
a.annotate("plosive burst\n(after short gap)",(0.77,3000),(0.76,5300),**kw)
a.annotate("2nd vowel,\npitch falling\n(stripes slope down)",(1.0,500),(1.15,4000),**kw)
a.annotate("fricative 's':\nnoise only above ~4 kHz,\nno stripes",(1.55,5000),(1.55,2300),**kw)
a.set_xlabel("Time (s)");a.set_ylabel("Frequency (Hz)");a.set_title("How to read a spectrogram (synthetic speech-like signal)")
fig.savefig("/home/user/SRSL/spectrogram_images/3_annotated.png",dpi=110)
print("ok")
