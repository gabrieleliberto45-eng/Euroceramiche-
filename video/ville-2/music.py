# original scores, one per villa (pure synthesis)
import numpy as np,wave,sys
SR=44100;D=17.5;N=int(SR*D);tt=np.arange(N)/SR
def make(name,seed):
    global L,R,rg;L=np.zeros(N);R=np.zeros(N);rg=np.random.default_rng(seed)
def add(x,t,g=1,p=0):
    i=int(t*SR);n=min(len(x),N-i)
    if n>0:L[i:i+n]+=x[:n]*g*(1-p);R[i:i+n]+=x[:n]*g*(1+p)
m=lambda k:440*2**((k-69)/12)
def filt(x,lo,hi):X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/np.sqrt(1+(f/hi)**6)*(1-1/np.sqrt(1+(f/max(lo,1))**6));return np.fft.irfft(X,len(x))
nz=lambda n=N:rg.standard_normal(n)
def T(d):return np.arange(int(d*SR))/SR
def piano(k,d=5):t=T(d);f=m(k);return .35*np.minimum(t/.004,1)*sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*t)*np.exp(-t*q*(1+f/1300)) for h,a,q in((1,1,.7),(2,.42,1.3),(3,.18,2.1),(4,.07,3)))
def guitar(k,d=3.2,br=.5):
    f=m(k);p=int(SR/f);n=int(d*SR);b=filt(np.tile(rg.standard_normal(p),4),40,1200+4200*br)[p:2*p];b/=abs(b).max();y=np.zeros(n+p+1);y[:p]=b
    for s in range(p,n,p):
        a=y[s-p:s];c=np.concatenate(([y[s-p-1] if s>p else 0],a[:-1]));e=min(p,n-s);y[s:s+e]=(.996*(.5*a+.5*c))[:e]
    y=y[:n];return .55*y*np.minimum(np.arange(n)/60,1)*np.minimum((n-np.arange(n))/4000,1)
def celesta(k,d=3):t=T(d);f=m(k);return .3*(np.sin(2*np.pi*f*t)*np.exp(-t*2.2)+.35*np.sin(2*np.pi*f*4*t)*np.exp(-t*6)+.16*np.sin(2*np.pi*f*9.1*t)*np.exp(-t*14))*np.minimum(t/.002,1)
def pizz(k):t=T(.9);f=m(k);return .5*sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(6+h*3.2))/h for h in range(1,8))*np.minimum(t/.003,1)
def strs(ks,d,fc,at=1.6,rl=1.6):
    t=T(d);y=0
    for k in ks:
        for q in(-.0035,0,.0035):y=y+2*((m(k)*(1+q)*t+.004*np.sin(2*np.pi*5*t+k)*m(k)/200+rg.random())%1)-1
    return filt(y,60,fc)/(3*len(ks))*np.minimum(t/at,1)*np.minimum((d-t)/rl,1)
def boom(v=1):t=T(3.5);return v*np.sin(2*np.pi*np.cumsum(34+45*np.exp(-t*5))/SR)*np.exp(-t*1.1)
def kick():t=T(.45);return np.sin(2*np.pi*np.cumsum(46+110*np.exp(-t*32))/SR)*np.exp(-t*8)
def syn(k,d,fc):t=T(d);f=m(k);y=sum((2*((f*(1+q)*t)%1)-1) for q in(-.004,.004))/2;return filt(y,40,fc)*np.exp(-t*5)*np.minimum(t/.003,1)
def riser(a,b,g,lo=500,hi=5000):
    global L,R;x=filt(nz(),lo,hi)*np.clip((tt-a)/(b-a),0,1)**3*(tt<b)*g;L+=x;R+=np.roll(x,400)
def door(a,b,g=.05):
    global L,R;x=filt(nz(),160,1300)*np.clip((tt-a)/.5,0,1)*np.clip((b-tt)/.35,0,1)*g;L+=x;R+=x
def amb(x,env,sh=900):
    global L,R;L+=x*env;R+=np.roll(x,sh)*env
def end(name,wet=.38,tail=2):
    global L,R
    def rev(x):n=int(3*SR);ir=rg.standard_normal(n)*np.exp(-np.arange(n)/SR*tail);F=1<<21;y=np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:N];return y/np.abs(y).max()*np.abs(x).max()
    a,b=rev(L),rev(R);l,r=L+wet*a,R+wet*b;s=np.stack([l,r],1);s[-int(1.6*SR):]*=np.linspace(1,0,int(1.6*SR))[:,None];s=np.tanh(s/np.abs(s).max()*1.6);s*=.89/np.abs(s).max()
    f=wave.open(f'm_{name}.wav','wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(SR);f.writeframes((s*32767).astype('<i2').tobytes());f.close();print(name,'peak',round(abs(s).max(),2),'rms',round(20*np.log10(np.sqrt((s**2).mean())),1))
def mare():
    make('mare',3)
    w=filt(nz(),120,1500)*np.clip(np.sin(2*np.pi*tt/4.4-1.2),0,1)**1.6;amb(w,np.clip(tt/1,0,1)*np.clip((8.5-tt)/3,.16,1)*.075,2600)
    q=.375;P=[(50,57,62,66),(50,57,62,66),(55,59,62,67),(55,59,62,67),(47,54,62,66),(47,54,59,62),(52,57,61,64),(45,57,61,64),(50,57,62,66),(55,59,62,67),(50,57,62,66)]
    pat=(0,2,1,3)
    for b,c in enumerate(P):
        for i in range(4):
            t=.5+(b*4+i)*q
            if t<15.2:add(guitar(c[pat[i]]+ (12 if i==3 and b%2 else 0)),t,.62 if i else .8,(-.25,.2,-.1,.3)[i])
    for t,k in((5,78),(5.75,81),(6.5,83),(7.25,81),(8,78),(9.5,76),(10.25,78),(11,81),(12.5,78),(13.25,76),(14.75,74)):add(guitar(k,3,.75),t,.62,.15);add(celesta(k),t,.12,-.3)
    add(strs((50,57,62,66),6,1300,2),4.4,.32);add(strs((47,54,62,66),3.4,1500,1),9.5,.34);add(strs((45,57,61,64),2.4,1600,.8),12.4,.32);add(strs((50,57,62,66,74),4,2100,.8),14.2,.44);add(boom(),4.9,.35);add(boom(),14.6,.5);riser(3.4,4.9,.05);end('mare',.34,2.3)
def chalet():
    make('chalet',5)
    w=filt(nz(),180,900)*(.55+.45*np.sin(2*np.pi*.21*tt)*np.sin(2*np.pi*.09*tt+1));amb(w,np.clip((6.4-tt)/1.3,.05,1)*np.clip(tt/.8,0,1)*.08)
    fi=np.clip((tt-5.5)/1.6,0,1)*np.clip((11.5-tt)/2,.2,1);amb(filt(nz(),80,500)*.03+filt(nz()*(rg.random(N)<.0008)*14,900,6000)*.55,fi,300);door(3.1,5.3);riser(4.6,6.3,.06)
    for i,k in enumerate((77,84,81,88,86,84,81,79)):add(celesta(k),.5+i*.62,.62,(-.3,.3)[i%2])
    add(strs((41,48,53),7,480),0,.3)
    for t,ks in((6.3,(41,53,57,60,65)),(8.7,(38,50,57,62,65)),(11.1,(46,53,58,62,65)),(13.4,(41,53,57,60,69))):add(strs(ks,3.8,1500,1),t,.42);add(piano(ks[0],6),t,.5)
    for t,k in((6.3,69),(6.9,72),(7.5,77),(8.1,76),(8.7,74),(9.3,72),(9.9,69),(10.5,72),(11.1,74),(11.7,77),(12.3,81),(12.9,79),(13.5,77),(14.6,81),(15.2,84)):add(piano(k),t,.34,-.2);add(celesta(k+12),t+.02,.2,.3)
    add(boom(),6.3,.6);add(boom(),14.6,.5);end('chalet',.44,1.7)
def notte():
    make('notte',7);bt=60/96
    cr=filt(np.sin(2*np.pi*4400*tt)*(np.sin(2*np.pi*31*tt)>0)*((tt%1.2)<.4),3000,6500);amb(cr,np.clip((5.6-tt)/1.5,0,1)*.012,20000)
    add(strs((26,38,45),17,260,2.5,3),0,.42);door(3.1,5.5,.04);riser(5,6.9,.10,400,7000)
    arp=[(50,57,60,65,69,65,60,57),(46,53,58,62,65,62,58,53),(43,50,58,62,67,62,58,50),(45,52,57,61,64,61,57,52)]
    n=0;t=1.2
    while t<16:
        c=arp[int(max(0,t-6.9)//(4*bt))%4] if t>6.9 else arp[0];g=.13 if t<6.9 else .30;fc=500+1900*np.clip((t-1)/9,0,1);add(syn(c[n%8]+12,.7,fc),t,g,(-.4,.4)[n%2]);n+=1;t+=bt/2
    t=6.9;b=0
    while t<14.7:add(kick(),t,.62);add(filt(nz(int(.08*SR)),6000,14000)*np.exp(-T(.08)*60),t+bt/2,.12,.2);b+=1;t+=bt
    for j in range(4):
        t=6.9+j*4*bt
        if t<14.6:add(strs([k for k in arp[j][:5]],4*bt+.9,1500,.5,.8),t,.40);add(syn(arp[j][0]-24,2.4,300),t,.8)
    for t,k in((7.5,81),(8.8,84),(10,82),(11.2,79),(12.5,81),(13.7,76),(14.7,74)):add(celesta(k,3.5),t,.30,.3);add(celesta(k,3.5),t+.31,.12,-.5)
    add(boom(1.1),6.9,.9);add(boom(),14.7,.7);add(strs((38,50,57,62,65),3,1900,.4),14.6,.4);end('notte',.36,1.8)
def giardino():
    make('giardino',11);q=.40
    wa=filt(nz(),900,5200)*(.7+.3*filt(nz(),1,7)*40);amb(wa,np.clip((4.8-tt)/2.2,0,1)*np.clip(tt/.7,0,1)*.032,3000)
    for t,f in((.6,3300),(1.1,3900),(1.9,3500),(2.05,4100),(2.9,3000),(3.6,3700),(3.75,4200)):
        x=T(.16);add(np.sin(2*np.pi*np.cumsum(f+700*np.sin(2*np.pi*17*x))/SR)*np.sin(np.pi*x/.16)**2,t,.035,(-.6,.6)[int(t*10)%2])
    B=[(43,59,62),(47,59,62),(48,60,64),(50,60,66),(43,62,67),(40,59,64),(45,60,64),(50,60,66),(43,59,67),(48,60,64),(50,60,66),(43,59,62)]
    for b,(r,x,y) in enumerate(B):
        t=.4+b*3*q
        if t>14.6:break
        add(pizz(r),t,.75);[add(pizz(k),t+j*q,.36,(-.25,.25)[j-1]) for j in(1,2) for k in(x,y)]
        if t>4.8:add(strs((r+12,x,y),3*q+.5,1700,.25,.45),t,.30)
    for t,k in((1.6,74),(2.8,79),(4.0,78),(5.2,79),(6.0,83),(6.4,86),(7.6,84),(8.4,83),(8.8,81),(10,79),(10.8,83),(11.2,86),(12.4,88),(13.2,86),(13.6,84),(14.4,83),(14.8,79)):add(strs((k,),1.25,3200,.12,.5),t,.16 if t<5 else .26,.15);add(piano(k),t,.22,-.2)
    door(3.3,5.6,.035);riser(5.4,6.9,.04);add(boom(),6.9,.45);add(boom(),14.6,.55);add(strs((43,55,59,62,67,74),3.2,2300,.4),14.5,.46);add(piano(43,6),14.5,.5);end('giardino',.40,2)
for s in sys.argv[1:] or('mare','chalet','notte','giardino'):globals()[s]()
