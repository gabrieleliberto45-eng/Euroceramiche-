import numpy as np,wave
SR=44100;D=17.5;N=int(SR*D);L=np.zeros(N);R=np.zeros(N);rg=np.random.default_rng(8);tt=np.arange(N)/SR
def add(x,t,g=1,p=0):
    i=int(t*SR);n=min(len(x),N-i);L[i:i+n]+=x[:n]*g*(1-p);R[i:i+n]+=x[:n]*g*(1+p)
m=lambda k:440*2**((k-69)/12)
def filt(x,lo,hi):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/np.sqrt(1+(f/hi)**6)*(1-1/np.sqrt(1+(f/max(lo,1))**6));return np.fft.irfft(X,len(x))
def piano(f,d=5,v=1):n=int(d*SR);t=np.arange(n)/SR;return v*.35*np.minimum(t/.004,1)*sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*q*(1+f/1300)) for h,a,q in((1,1,.7),(2,.42,1.3),(3,.18,2.1),(4,.07,3)))
def strs(ks,d,fc,at=1.6):
    n=int(d*SR);t=np.arange(n)/SR;y=0
    for k in ks:
        for q in(-.0035,0,.0035):y=y+2*((m(k)*(1+q)*t+.004*np.sin(2*np.pi*5*t+k)*m(k)/200+rg.random())%1)-1
    return filt(y,60,fc)/(3*len(ks))*np.minimum(t/at,1)*np.minimum((d-t)/1.6,1)
def boom(v=1):n=int(3.5*SR);t=np.arange(n)/SR;return v*(np.sin(2*np.pi*np.cumsum(34+45*np.exp(-t*5))/SR)*np.exp(-t*1.1))
nz=lambda:rg.standard_normal(N)
ext=np.clip((6.3-tt)/1.2,0,1)*np.clip(tt/.8,0,1)
w=filt(nz(),250,1100)*(.6+.4*np.sin(2*np.pi*.35*tt)*np.sin(2*np.pi*.13*tt+1));L+=w*ext*.055;R+=np.roll(w,900)*ext*.055
cr=np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*31*tt)>0)*((tt%1.1)<.42);cr=filt(cr,3000,6500);L+=cr*ext*.010;R+=np.roll(cr,20000)*ext*.013
dr=filt(nz(),180,1500);e=np.clip((tt-3.1)/.5,0,1)*np.clip((5.25-tt)/.35,0,1);L+=dr*e*.05;R+=dr*e*.05;add(boom()[:int(.5*SR)]*np.linspace(1,0,int(.5*SR)),5.2,.35)
fi=np.clip((tt-6)/2,0,1)*np.clip((17-tt)/2.5,0,1);fr=filt(nz(),80,500)*.03+filt(nz()*(rg.random(N)<.0007)*14,900,6000)*.5;L+=fr*fi;R+=np.roll(fr,300)*fi
add(strs((38,45,50),7.5,420),0,.34);add(strs((62,69),6.5,900,2.5),.4,.10)
ri=filt(nz(),500,5000)*np.clip((tt-4.4)/1.7,0,1)**3*(tt<6.1);L+=ri*.13;R+=ri*.13
add(boom(),6.1,.85)
for a,ks,fc in((6.1,(38,50,57,62,66),1500),(8.75,(35,47,54,62,66),1700),(11.3,(43,50,59,62,69),2000),(13.9,(38,50,57,62,66,74),2300)):add(strs(ks,3.6 if a<13 else 3.6,fc,.9),a,.46)
for a,k in((.7,74),(1.9,69),(3.1,66),(6.1,62),(6.75,69),(7.4,74),(8.05,78),(8.75,76),(9.4,74),(10.05,71),(10.7,78),(11.3,81),(11.95,79),(12.6,74),(13.25,78),(13.9,74),(14.5,81),(15.1,86)):add(piano(m(k)),a,.34,.22 if k%2 else -.22)
for a,k in((6.1,38),(8.75,35),(11.3,43),(13.9,38)):add(piano(m(k),6),a,.5)
add(boom(),13.9,.6)
def rev(x):n=int(3*SR);ir=rg.standard_normal(n)*np.exp(-np.arange(n)/SR*2);F=1<<21;y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:N];return y/np.abs(y).max()*np.abs(x).max()
a,b=rev(L),rev(R);L+=.38*a;R+=.38*b
s=np.stack([L,R],1);s[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR))[:,None];s=np.tanh(s/np.abs(s).max()*1.7);s*=.89/np.abs(s).max()
f=wave.open('m.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((s*32767).astype('<i2').tobytes());f.close()
