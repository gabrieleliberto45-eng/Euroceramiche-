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
def rhodes(k,d=3.5):
    t=T(d);f=m(k);return .34*np.sin(2*np.pi*f*t+(1.5*np.exp(-t*3)+.25)*np.sin(2*np.pi*f*t)+.35*np.exp(-t*9)*np.sin(2*np.pi*f*14*t))*np.exp(-t*.95)*np.minimum(t/.004,1)*(1+.12*np.sin(2*np.pi*4.6*t))*np.minimum((d-t)/.3,1)
def ubass(k,d=1.1):t=T(d);f=m(k)*(1+.012*np.exp(-t*30));p=2*np.pi*np.cumsum(f)/SR;return .6*(np.sin(p)+.45*np.sin(2*p)*np.exp(-t*4)+.18*np.sin(3*p)*np.exp(-t*8))*np.exp(-t*1.9)*np.minimum(t/.006,1)*np.minimum((d-t)/.08,1)
def brush(d=.22,g=1):x=T(d);return g*filt(nz(len(x)),1800,9000)*np.sin(np.pi*np.minimum(x/d,1))**.6*np.exp(-x*7)
def ride():x=T(1.1);return filt(nz(len(x)),5500,12000)*np.exp(-x*5)*np.minimum(x/.002,1)+.25*np.sin(2*np.pi*5210*x)*np.exp(-x*7)
def harp(k,d=3):return guitar(k,d,.28)*np.exp(-T(d)*.6)
def cello(k,d,fc=1500,at=.09,rl=.18):
    t=T(d);v=2*np.pi*np.cumsum(m(k)*(1+.0045*np.sin(2*np.pi*5.3*t)*np.clip((t-.25)/.4,0,1)))/SR;y=sum(np.sin(h*v+h)*a for h,a in((1,1),(2,.72),(3,.52),(4,.38),(5,.24),(6,.18),(7,.10),(8,.07)));return .30*filt(y,50,fc)*np.minimum(t/at,1)*np.minimum((d-t)/rl,1)
def taiko(v=1):t=T(1.4);return v*(np.sin(2*np.pi*np.cumsum(58+60*np.exp(-t*22))/SR)*np.exp(-t*4.2)+.18*filt(nz(len(t)),200,1800)*np.exp(-t*26))
def attico():
    # late-night jazz trio above the city: electric piano, double bass, brushes
    make('attico',21);bt=60/76;sw=.66
    amb(filt(nz(),50,420),np.clip((6-tt)/2.6,.10,1)*np.clip(tt/.8,0,1)*.045,1500);door(3.1,5.4,.045);riser(5.4,6.7,.035)
    CH=[(38,(53,57,60,64)),(43,(53,57,59,64)),(36,(52,55,59,62)),(45,(49,55,58,64)),(38,(53,57,60,64)),(43,(53,57,59,64)),(36,(52,55,59,64))]
    for j,k in enumerate((76,74,69,72,67,64)):add(rhodes(k,4),.5+j*bt*.75,.34,(-.35,.35)[j%2])
    add(strs((38,45,53,57),7,700,2.5,1.5),0,.24)
    t0=6.7-4*bt
    for b,(r,c) in enumerate(CH[:3+1]):
        t=t0+b*4*bt
        if t>14.4:break
        for i,k in enumerate(c):add(rhodes(k,3.6),t+i*.018,.42,(-.3,-.1,.1,.3)[i])
        for i,k in enumerate(c[1:]):add(rhodes(k,1.4),t+(2+sw)*bt+i*.012,.24,.2)
        for i,(k,g) in enumerate(((r,1),(r+7,.8),(r+12,.75),(r+(10 if b%2 else 11),.7))):add(ubass(k),t+i*bt,.62*g)
        if b:
            for i in range(4):
                add(ride(),t+i*bt,.085,.35)
                if i%2:add(ride(),t+(i+sw)*bt,.05,.35);add(brush(.2),t+i*bt,.34,-.2)
                add(brush(.34),t+i*bt,.10,-.35)
            add(kick(),t,.34);add(kick(),t+(2+sw)*bt,.20)
        add(strs((r+12,)+c,4*bt+.8,1500,1,.9),t,.22)
    for b,k in ((0,76),(sw,79),(1.5,81),(2.4,84),(3,81),(4,79),(4+sw,76),(5.5,74),(7,72),(8,74),(8+sw,76),(9.5,79),(10.3,83)):
        t=6.7+b*bt*.93
        if t<14.5:add(rhodes(k,2.6),t,.36,.18);add(celesta(k+12,2),t+.01,.06,-.3)
    for i,k in enumerate((38,50,57,60,64,69,76)):add(rhodes(k,3.2),14.65+i*.055,.40,(-.3,.3)[i%2])
    add(boom(),6.7,.4);add(boom(),14.65,.5);add(ubass(26,2.5),14.65,.7);end('attico',.30,2.6)
def curva():
    # solo grand piano over harp and strings, opening like light
    make('curva',23);q=.2885
    amb(filt(nz(),700,3600)*(.7+.3*filt(nz(),1,5)*40),np.clip((5.4-tt)/2.4,0,1)*np.clip(tt/.7,0,1)*.022,2600)
    B=[(40,56,59,63,68),(37,56,59,64,68),(45,57,61,64,68),(47,57,59,63,66),(40,56,59,63,68),(44,56,59,63,66),(45,57,61,64,71)]
    pat=(0,1,2,3,4,3,2,1)
    for b,c in enumerate(B):
        for i in range(8):
            t=.35+(b*8+i)*q
            if t<14.5:
                g=.34+.22*min(1,max(0,(t-3)/4));add(piano(c[pat[i]],4.5),t,g*(1.25 if i==0 else .8),(-.3,-.1,.1,.2,.3)[pat[i]])
                if t>5 and i%2==0:add(harp(c[pat[i]]+12,2),t+q/2,.20,(.45,-.45)[i//2%2])
        t=.35+b*8*q
        if t>4.5:add(strs((c[0]+12,)+c[1:],8*q+.9,1500+130*b,.9,.9),t,.34)
    for t,k in((2.65,75),(3.8,76),(4.95,80),(6.1,78),(6.7,80),(7.27,83),(8.4,80),(9.0,78),(9.58,76),(10.73,75),(11.3,78),(11.9,83),(12.5,87),(13.05,85),(13.6,83)):add(piano(k,5),t,.46,.12);add(celesta(k+12),t+.01,.05,-.4)
    for i,k in enumerate((52,59,64,68,71,75,76,80,83,87,88)):add(harp(k,3),14.05+i*.055,.26,-.5+i*.1)
    add(piano(40,6),14.65,.6);add(piano(28,6),14.65,.4);add(strs((52,56,59,63,68,75),3,2300,.5),14.55,.42);riser(4.9,6.1,.03,1500,7000);add(boom(),14.65,.4);end('curva',.46,1.6)
def duo():
    # two voices: low cello ostinato (stone, dark) answered by a high one (ivory, light)
    make('duo',29);q=60/92/2
    amb(filt(nz(),150,800)*(.55+.45*np.sin(2*np.pi*.17*tt)),np.clip((6-tt)/2,.05,1)*np.clip(tt/.8,0,1)*.05);amb(filt(nz(),80,500)*.6+filt(nz()*(rg.random(N)<.0008)*14,900,6000)*7,np.clip((5.2-tt)/2,0,1)*np.clip(tt/.8,0,1)*.035,300);door(3.1,5.5,.06);riser(5.0,6.7,.09,300,6000)
    add(cello(36,3.4,500,1.2,1),.3,.5);add(cello(43,3.2,600,1.2,1),3.2,.5);add(strs((36,43,51),7,520,2,1),.2,.30)
    H=[(48,55,60,63),(44,51,60,63),(51,55,58,63),(46,53,58,62),(48,55,60,63),(44,51,60,63),(43,50,59,62)]
    t0=6.7-8*q*1
    for b,c in enumerate(H):
        for i,j in enumerate((0,0,2,0,1,0,2,1)):
            t=t0+(b*8+i)*q
            if t<14.55:add(cello(c[j],q*.86,900+(700 if t>6.6 else 0),.02,.06),t,(.46 if i%4==0 else .30)*(1 if t>6.6 else .6),-.25)
        t=t0+b*8*q
        if b and t<14.4:
            add(taiko(),t,.75);add(taiko(.6),t+3*q,.5,.25);add(taiko(.5),t+6*q,.5,-.25)
            add(strs((c[0]-12,)+c,8*q+.8,1500,.7,.8),t,.34);add(syn(c[0]-12,1.6,260),t,.7)
            for i in range(8):add(filt(nz(int(.05*SR)),5000,13000)*np.exp(-T(.05)*90),t+i*q,.09 if i%2 else .05,.4)
    for t,k,d in((6.7,67,1.2),(7.95,72,1.2),(9.3,70,.8),(10.1,68,.5),(10.6,67,1.2),(11.9,75,1.2),(13.2,74,.8),(13.95,71,.65)):add(cello(k,d+.15,2600,.14,.25),t,.42,.3);add(celesta(k+12,3),t,.10,-.3)
    for k,p in((36,-.3),(48,-.1),(55,.1),(60,.2),(64,.3),(72,.35)):add(cello(k,2.9,1900,.25,1.4),14.62,.30,p)
    add(boom(1.1),6.7,.7);add(boom(1.1),14.62,.8);add(taiko(1.2),14.62,.8);end('duo',.42,1.8)
for s in sys.argv[1:] or('mare','chalet','notte','giardino'):globals()[s]()
