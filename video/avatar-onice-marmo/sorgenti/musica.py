# base originale 108 bpm, 4 accordi caldi, cassa morbida, clap, basso, pluck. Uscita: musica.wav
import numpy as np,sys
from scipy.signal import butter,sosfilt
sr=48000; D=float(sys.argv[1]); n=int(sr*(D+1)); t=np.arange(n)/sr; b=60/108; rng=np.random.default_rng(4)
L=np.zeros(n);R=np.zeros(n)
def put(x,at,g=1,p=0):
    i=int(at*sr); e=min(n,i+len(x)); 
    if e<=i: return
    L[i:e]+=x[:e-i]*g*(1-p)**.5; R[i:e]+=x[:e-i]*g*(1+p)**.5
f=lambda m:440*2**((m-69)/12)
def flt(x,c,k): return sosfilt(butter(2,c,k,fs=sr,output='sos'),x)
def kick():
    q=np.arange(int(.32*sr))/sr; return np.sin(2*np.pi*(48*q+10*(1-np.exp(-q*32))/1.0*.55))*np.exp(-q*11)
def clap():
    q=np.arange(int(.2*sr))/sr; x=flt(rng.normal(size=len(q)),[900,6500],'band'); return x*(np.exp(-q*28)+.5*np.exp(-np.maximum(q-.012,0)*40)*(q>.012))*.5
def hat(d=45):
    q=np.arange(int(.09*sr))/sr; return flt(rng.normal(size=len(q)),7500,'high')*np.exp(-q*d)
def pl(m,d=.5):
    q=np.arange(int(d*sr))/sr; w=f(m); x=sum(np.sin(2*np.pi*w*k*q)*np.exp(-q*(5+3*k))/k**1.4 for k in range(1,7)); return x*np.minimum(q*400,1)
def pad(ms,d):
    q=np.arange(int(d*sr))/sr; x=sum(np.sin(2*np.pi*f(m)*(1+c)*q+m)+.3*np.sin(4*np.pi*f(m)*(1-c)*q) for m in ms for c in(-.0015,.0015)); return flt(x,1800,'low')*np.minimum(q/.15,1)*np.minimum((d-q)/.2,1)
def bass(m,d):
    q=np.arange(int(d*sr))/sr; return (np.sin(2*np.pi*f(m)*q)+.35*np.sin(4*np.pi*f(m)*q)+.15*np.sin(6*np.pi*f(m)*q))*np.minimum(q*200,1)*np.minimum((d-q)*30,1)*np.exp(-q*1.5)
ch=[([57,60,64,67],33),([53,57,60,64],29),([48,55,60,64],36),([55,59,62,67],31)]
bars=int(D/(4*b))+1
for i in range(bars):
    T=i*4*b; c,r=ch[i%4]; put(pad(c,4*b),T,.05)
    for s in (0,1.5,2.5,3.5): put(bass(r+12,.45*b if s%1 else .8*b),T+s*b,.30)
    for s in range(4): put(kick(),T+s*b,.55)
    for s in (1,3): put(clap(),T+s*b,.33)
    for s in range(8): put(hat(60 if s%2==0 else 30),T+s*b/2,.07 if s%2 else .035,.25)
    for k,s in enumerate((0,.75,1.5,2,2.75,3.25)): put(pl(c[(k*2+i)%4]+12),T+s*b,.085,(-1)**k*.45)
x=np.stack([L,R],1)
d=np.zeros_like(x); 
for k,g in((.75*b,.25),(1.5*b,.12)): o=int(k*sr); d[o:]+=x[:-o,::-1]*g
x=np.tanh((x+d*.5)*1.1); x/=abs(x).max(); x=x[:int(D*sr)]; e=int(.6*sr); x[-e:]*=np.linspace(1,0,e)[:,None]
import wave; w=wave.open('musica.wav','wb'); w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*.9*32767).astype('<i2').tobytes())
