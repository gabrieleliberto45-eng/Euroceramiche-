# colonna sonora: un suono per ogni materiale + base discreta. python3 suono.py <video>
import sys,json,os,numpy as np,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import piani
H=os.path.dirname(os.path.abspath(__file__));N_=sys.argv[1];CV=piani.P[N_];C=json.load(open(f'{H}/{N_}.json'));SR=48000;D=CV['fine'];N=int(SR*D);rg=np.random.default_rng(len(N_)*7)
tt=np.arange(N)/SR
__import__('piani').CAM.update(C)
def T(d):return np.arange(int(d*SR))/SR
def filt(x,lo,hi,o=3):
    n=len(x);F=1<<int(np.ceil(np.log2(n+4096)));X=np.fft.rfft(x,F);f=np.fft.rfftfreq(F,1/SR);X*=1/np.sqrt(1+(f/hi)**(2*o));X*=np.sqrt((f/max(lo,1))**(2*o)/(1+(f/max(lo,1))**(2*o)));return np.fft.irfft(X,F)[:n]
nz=lambda d:rg.standard_normal(int(d*SR))
def modi(fs,dec,amp,d,j=.012):   # corpo che risuona: modi inarmonici
    t=T(d);y=np.zeros_like(t)
    for f,q,a in zip(fs,dec,amp):f*=1+rg.normal(0,j);y+=a*np.sin(2*np.pi*f*t+rg.random()*6.28)*np.exp(-t/q)
    return y*np.minimum(t/.0006,1)
def clic(d,lo,hi,q):t=T(d);return filt(nz(d),lo,hi)*np.exp(-t/q)
def tonfo(f0,f1,q,d=.6):t=T(d);return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*38))/SR)*np.exp(-t/q)*np.minimum(t/.002,1)*.68
def soffio(d,lo,hi,pk=.8):t=T(d)/d;e=np.where(t<pk,(t/pk)**2.2,((1-t)/(1-pk))**1.5);return filt(nz(d),lo,hi)*e
dry=[np.zeros(N),np.zeros(N)];wet=[np.zeros(N),np.zeros(N)];MU=[np.zeros(N),np.zeros(N)]
def add(x,t,g=1,p=0,r=.35,bus=None):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    a=(p+1)*np.pi/4;gl,gr=np.cos(a)*1.414,np.sin(a)*1.414
    for q,k in((0,gl),(1,gr)):
        (bus or dry)[q][i:i+n]+=x[:n]*g*k
        if r:wet[q][i:i+n]+=x[:n]*g*k*r
nrm=lambda x:x/np.abs(x).max()
# ---- materiali (t = istante del contatto)
def gres(t,p,v=1):
    k=rg.uniform(.94,1.07);add(soffio(.11,900,5200,.9),t-.11,.10*v,p,.1)
    add(nrm(clic(.05,1800,12000,.004)),t,.40*v,p);add(nrm(modi([k*q for q in(690,1240,2060,3320,4870)],(.034,.026,.018,.012,.008),(1,.75,.6,.4,.2),.25)),t,.42*v,p);add(nrm(modi([k*q for q in(1850,2930,4310,6100)],(.030,.022,.014,.008),(1,.7,.5,.3),.18)),t,.20*v,p,.5);add(tonfo(230,118,.050,.3),t,.55*v,p,.2)
    add(nrm(clic(.09,300,2200,.022)),t+.012,.09*v,p)     # colla che si schiaccia
def lastra(t,p,v=1):
    k=rg.uniform(.95,1.06);add(soffio(.20,250,2600,.92),t-.20,.17*v,p,.15);add(nrm(clic(.06,900,9000,.006)),t,.42*v,p)
    add(nrm(modi([k*q for q in(232,418,705,1130,1810,2700)],(.10,.075,.055,.035,.02,.012),(1,.8,.65,.5,.3,.18),.6)),t,.46*v,p);add(nrm(modi([k*q for q in(520,880,1490,2350,3620)],(.075,.055,.036,.022,.012),(1,.85,.7,.45,.25),.4)),t,.40*v,p,.45);add(tonfo(150,62,.12),t,.85*v,p*.5,.25);add(nrm(clic(.16,200,1400,.04)),t+.015,.10*v,p)
def piatto(t,p,v=1):
    add(soffio(.24,120,1300,.95),t-.24,.22,p,.15);add(tonfo(130,43,.24,1.1),t,1.25,p*.3,.3);add(nrm(modi((118,197,323,540,890,1420),(.16,.13,.09,.06,.035,.02),(1,.9,.7,.5,.35,.2),.9)),t,.60,p);add(nrm(clic(.07,700,7000,.009)),t,.60,p);add(nrm(modi((410,655,1010,1580,2600),(.11,.085,.06,.035,.018),(1,.9,.7,.45,.25),.5)),t,.62,p,.5)
    g=filt(nz(.4)*(rg.random(int(.4*SR))<.012)*8,900,7000)*np.exp(-T(.4)/.09);add(nrm(g),t+.03,.26,p)      # sabbia e polvere
    add(nrm(modi((205,352,610),(.05,.04,.03),(1,.7,.4),.3)),t+.085,.16,p)
def legno(t,p,v=1):
    add(soffio(.15,300,2400,.9),t-.15,.10*v,p,.1);add(nrm(modi((182,331,512,905,1480),(.055,.042,.03,.018,.01),(1,.8,.55,.35,.2),.35)),t,.50*v,p);add(tonfo(160,84,.06,.3),t,.55*v,p,.2);add(nrm(clic(.04,1200,6500,.005)),t,.32*v,p);add(nrm(modi((620,1080,1720),(.030,.020,.012),(1,.7,.4),.2)),t,.26*v,p,.4)
def mobile(t,p,v=1):
    t_=T(.24);add(filt(nz(.24),250,1900)*(.6+.4*np.sin(2*np.pi*43*t_))*(t_/.24)**1.5,t-.24,.12,p,.1);legno(t,p,1.25);add(tonfo(120,56,.13),t,.75,p*.4,.25);add(nrm(modi((640,1130,2210),(.03,.02,.012),(1,.6,.4),.2)),t+.075,.13,p)
def vetro(t,p,v=1):
    t_=T(.24);add(filt(nz(.24),1500,7000)*(t_/.24)**1.3*(.7+.3*np.sin(2*np.pi*31*t_)),t-.24,.085,p,.3);add(nrm(modi((912,1530,2380,3710,5480),(.13,.17,.14,.09,.05),(.55,1,.8,.55,.3),.9)),t,.24,p,.6);add(nrm(modi((310,540),(.03,.025),(1,.7),.2)),t,.32,p);add(tonfo(170,92,.05,.3),t,.40,p,.2);add(nrm(clic(.03,2500,12000,.002)),t,.16,p)
def specchio(t,p,v=1):vetro(t,p);add(nrm(modi((2640,4130,6280),(.2,.15,.08),(1,.5,.3),.8)),t+.02,.05,p,.7)
def metallo(t,p,v=1):
    add(soffio(.14,1200,6500,.9),t-.14,.06,p,.2);add(nrm(modi((1130,1975,3140,4720,6910),(.12,.16,.11,.07,.04),(.7,1,.7,.45,.25),.8)),t,.26,p,.5);add(nrm(clic(.03,2000,12000,.0025)),t,.28,p);add(tonfo(240,150,.03,.2),t,.32,p,.2)
    for j in range(4):add(nrm(modi((2350+j*60,4100),(.010,.006),(1,.6),.06)),t+.11+j*.042,.10,p,.3)      # chiave a cricchetto
def ferro(t,p,v=1):add(soffio(.18,200,1800,.9),t-.18,.12,p,.1);add(nrm(modi((196,412,733,1290,2230),(.13,.12,.09,.06,.035),(1,.8,.7,.45,.25),.7)),t,.42,p,.4);add(tonfo(130,66,.10),t,.7,p*.4,.25);add(nrm(clic(.04,1500,8000,.004)),t,.2,p)
def vetrini(t,p,v=1):
    for dt,k,g in((0,1,1),(.045,1.22,.7),(.10,.88,.8),(.155,1.4,.45)):add(nrm(modi([k*q for q in(2480,3940,5630,7900)],(.09,.07,.045,.025),(1,.7,.4,.2),.45)),t+dt,.24*g,p+rg.uniform(-.1,.1),.5);add(tonfo(420,260,.018,.12),t+dt,.16*g,p,.2)
def ceramica(t,p,v=1):add(soffio(.17,250,2200,.9),t-.17,.12,p,.1);add(nrm(modi((385,742,1260,2110,3350),(.12,.10,.07,.04,.02),(1,.9,.6,.4,.2),.7)),t,.42,p,.45);add(nrm(modi((640,1180,1940,2900),(.13,.09,.06,.03),(1,.8,.5,.3),.6)),t,.36,p,.5);add(tonfo(150,72,.10),t,.75,p*.5,.25);add(nrm(clic(.04,1200,8000,.004)),t,.2,p)
def vasca(t,p,v=1):
    add(soffio(.24,90,1100,.95),t-.24,.24,p,.15);add(tonfo(120,40,.30,1.3),t,1.3,p*.3,.35);add(nrm(modi((92,171,263,438,702,1190),(.42,.34,.26,.16,.09,.05),(1,.95,.8,.55,.35,.2),1.6)),t,.52,p,.5);add(nrm(clic(.07,600,6500,.008)),t,.50,p);add(nrm(modi((372,560,835,1260,1900,2900),(.36,.28,.20,.13,.07,.03),(1,.95,.8,.55,.35,.2),1.5)),t,.62,p,.6);add(nrm(modi((178,300,455),(.10,.08,.05),(1,.7,.4),.5)),t+.10,.20,p)
def tavolo(t,p,v=1):legno(t,p,1.2);add(tonfo(130,64,.10),t,.6,p*.5,.2);vetrini(t+.05,p)
def poltrona(t,p,v=1):
    t_=T(.26);add(filt(nz(.26),200,1500)*(t_/.26)**1.5,t-.26,.10,p,.1);add(tonfo(110,58,.10),t,.7,p,.15);add(nrm(clic(.14,250,1500,.035)),t,.42,p);legno(t+.02,p,.45);c=T(.22);add(filt(np.sign(np.sin(2*np.pi*np.cumsum(92+55*c/.22)/SR))*np.sin(np.pi*c/.22)**2,500,2600),t+.10,.035,p,.2)   # pelle
def vaso(t,p,v=1):add(soffio(.15,300,2500,.9),t-.15,.09,p,.1);add(nrm(modi((340,615,980,1620),(.05,.04,.025,.015),(1,.7,.5,.3),.35)),t,.38,p,.3);add(tonfo(150,80,.07),t,.55,p,.2);c=T(.5);add(filt(nz(.5)*(rg.random(len(c))<.05)*3,2500,9000)*np.exp(-c/.14),t-.05,.05,p,.3)     # foglie
def click(t,p,v=1):
    for dt,g in((0,1),(.052,.75)):add(nrm(modi((1650,2920,4600),(.006,.004,.003),(1,.7,.5),.05)),t+dt,.42*g,p,.35);add(tonfo(330,190,.014,.1),t+dt,.30*g,p,.2)
    accordo(t+.05,.5)
def tocco(t,p,v=1):add(nrm(modi((1240,1860),(.03,.05),(1,.5),.25)),t,.30,p,.5);accordo(t+.03,.55)
def accordo(t,g):     # la luce che sale
    d=1.8;c=T(d)
    for f,a,q in((523.25,1,-.4),(783.99,.7,.4),(1046.5,.45,-.2),(1567.98,.22,.3)):add(a*np.sin(2*np.pi*f*c)*np.minimum(c/.05,1)*np.exp(-c/.55),t,.082*g,q,.9)
def neon(t,p,v=1):
    for dt in(.0,.16,.31,.47):add(nrm(clic(.03,1500,9000,.004)),t+dt,.42,p,.4);add(nrm(modi((1900,3300),(.008,.005),(1,.6),.06)),t+dt,.17,p,.3)
    c=T(.55);on=np.isin((c/.55*7).astype(int),(1,3,5));hum=sum(np.sin(2*np.pi*100*k*c+k)/k**.8 for k in(1,2,3,5,7,9));add(filt(hum,150,4000)*on,t,.16,p,.2)
    c=T(2.4);hum=sum(np.sin(2*np.pi*100*k*c+k)/k**1.3 for k in(1,2,3,4,6));add(filt(hum,150,4000)*np.minimum(c/.02,1)*np.exp(-c/.75),t+.47,.13,p,.2);add(tonfo(95,44,.35,1.2),t+.47,.65,0,.3);accordo(t+.47,1.5)
def rullo(t,p,v=1):
    d=.75;c=T(d)
    for j in range(2):add(filt(nz(d/2),700,4600)*np.sin(np.pi*T(d/2)/(d/2))**1.2*(.75+.25*np.sin(2*np.pi*27*T(d/2))),t+j*d/2,.34,(-.7,.7)[j],.3)
    add(tonfo(90,42,.4,1.3),t+.30,.55,0,.3);accordo(t+.32,1.2)
def fuoco(t,p,v=1):
    for j in range(3):add(nrm(modi((3100,5200),(.004,.003),(1,.6),.04)),t-.22+j*.10,.22,p,.3)
    c=T(.9);add(filt(nz(.9),90,1800)*np.minimum(c/.05,1)*np.exp(-c/.24),t+.05,.85,p,.3);add(tonfo(80,38,.30,1.1),t+.06,.75,0,.2)
    d=D-t-.2;c=T(d);cr=filt(nz(d)*(rg.random(len(c))<.00035)*22,900,7500);fo=filt(nz(d),70,420);add((np.clip(cr*.11,-.12,.12)+fo*.075)*np.minimum(c/.4,1),t+.2,.75,p,.15)
def tenda(t,p,v=1):
    d=.42;c=T(d);add(filt(nz(d),900,6500)*np.sin(np.pi*np.minimum(c/d,1))**.8*(.7+.3*np.sin(2*np.pi*19*c)),t-.30,.42,-.6,.25)
    for j in range(9):add(nrm(modi((2700+rg.integers(0,900),4800),(.012,.008),(1,.5),.06)),t-.27+j*.034,.065,-.6,.3)
    accordo(t+.05,1.1)
def legnogres(t,p,v=1):gres(t,p,.55);add(nrm(modi((265,470,790),(.035,.026,.015),(1,.7,.4),.2)),t,.34*v,p,.2)
Ls={k:v for k,v in globals().items() if callable(v)}
W2={'mobile':-.35,'specchio':-.3,'oggetti':-.3,'doccia':.4,'vetro1':.25,'vetro2':.4,'arredo':-.75,'piatto':.45,'legnoS':-.7,'legnoD':.7,'camino':0,'tavolino':.1,'poltrona':-.45,'pianta':.7,'lampada':-.6,'tenda':-.8,'vasca':0,'colonna':0,'lavabo':.6,'sospese':-.55,'sgabello':.5}
if N_=='vasca':W2.update(specchio=.6,pianta=-.7)
colpi=[]
for e in CV['ev']:
    if e['k']=='pezzi':
        L=C['tiles'][e['g']];O=e['ord'](len(L),L)
        for j,i in enumerate(O):
            t=e['t']+j*e['p']+e.get('v',.17)-.015;x=np.mean([q[0] for q in L[i]['q']]);Ls[e['s']](t,float(np.clip(x*.42,-.8,.8)),rg.uniform(.85,1.05));colpi.append((round(t,2),e['s']))
    elif e['k']=='moto':t=e['t']+7/30-.01;Ls[e['s']](t,W2[e['g']]);colpi.append((round(t,2),e['s']))
    elif e['k'] in('luce','rullo'):Ls[e['s']](e['t'],{'neon':.3 if N_=='smeraldo' else 0,'click':-.2}.get(e['s'],0));colpi.append((e['t'],e['s']))
# ---- ambiente: vuoto del cantiere, gocce
g0=next(e['t'] for e in CV['ev'] if e['k']=='rullo');br=np.clip((g0-tt)/.8,0,1);a=filt(rg.standard_normal(N),40,320);b=filt(rg.standard_normal(N),40,320)
dry[0]+=a*br*.030/a.std()*.35;dry[1]+=b*br*.030/b.std()*.35
for t in(.22,.74):
    c=T(.12);add(np.sin(2*np.pi*np.cumsum(900+1500*c/.12)/SR)*np.exp(-c/.022),t,.10,.5,1.6)
# ---- base musicale: un basso che respira e un accordo che si apre con la luce finale
m=lambda k:440*2**((k-69)/12)
def pad(ks,t,d,fc,g,at=.9,rl=1.2):
    c=T(d);y=np.zeros((2,len(c)))
    for k in ks:
        for q,s in((-.004,0),(.004,1),(0,0),(0,1)):y[s]+=2*((m(k)*(1+q)*c+rg.random())%1)-1
    e=np.minimum(c/at,1)*np.minimum((d-c)/rl,1);i=int(t*SR)
    for s in(0,1):
        x=filt(y[s],50,fc,2)*e;n=min(len(x),N-i);MU[s][i:i+n]+=x[:n]*g/len(ks)
def battito(t,g):c=T(.5);x=np.sin(2*np.pi*np.cumsum(44+70*np.exp(-c*30))/SR)*np.exp(-c/.13)*g;i=int(t*SR);n=min(len(x),N-i);MU[0][i:i+n]+=x[:n];MU[1][i:i+n]+=x[:n]
def nota(k,t,g,p=0):
    c=T(3.2);f=m(k);x=sum(a*np.sin(2*np.pi*f*h*(1+.0004*h*h)*c)*np.exp(-c*q) for h,a,q in((1,1,.9),(2,.38,1.6),(3,.15,2.4),(4,.06,3.4)))*np.minimum(c/.005,1);i=int(t*SR);n=min(len(x),N-i)
    if n>0:MU[0][i:i+n]+=x[:n]*g*(1-p);MU[1][i:i+n]+=x[:n]*g*(1+p);wet[0][i:i+n]+=x[:n]*g*.5;wet[1][i:i+n]+=x[:n]*g*.5
K={'smeraldo':((38,45),(38,50,57,60,64),(36,48,55,59,64),(41,48,57,60,67),(74,76,81,79)),'blu':((36,43),(36,48,55,58,62),(44,51,56,60,67),(41,48,56,60,65),(72,75,79,77)),'vasca':((41,48),(41,53,57,60,67),(38,50,57,60,65),(46,53,58,62,69),(77,76,81,84))}[N_]
f=CV['firma'];pad(K[0],0,g0+1.2,300,.32,1.5,1.2);q=(D-g0)/3
pad(K[1],g0+.25,q+1.0,1300,.40);pad(K[2],g0+.25+q,q+.9,1500,.42);pad(K[3],g0+.25+2*q-.1,D-(g0+.15+2*q),1700,.48,.7,1.3)
bt=.5;t=1.0
while t<f:battito(t,.20 if t<g0 else .30);t+=bt*(2 if t<g0 else 1)
for j,k in enumerate(K[4]):nota(k,f-.05+j*.28,.13,(-.3,.3)[j%2])
for j,(t,k) in enumerate(((g0+.35,K[4][0]-12),(g0+1.35,K[4][1]-12),(g0+2.35,K[4][3]-12),(g0+3.35,K[4][0]-12))):nota(k,t,.09,.2)
add(tonfo(80,36,.6,2),f-.05,.6,0,.4)
# ---- riverbero: stanza vuota, poi arredata
def rev(x,rt,lp,s):
    r2=np.random.default_rng(s);n=int(rt*1.6*SR);c=np.arange(n)/SR;ir=filt(r2.standard_normal(n),180,lp)*np.exp(-c*6.9/rt)*np.minimum(c/.004,1);ir/=np.sqrt((ir**2).sum());F=1<<21;return np.fft.irfft(np.fft.rfft(x,F)*np.fft.rfft(ir,F),F)[:N]
k=np.clip((tt-g0)/.6,0,1);o=[]
for s in(0,1):o.append(dry[s]+rev(wet[s]*(1-k),1.7,5200,s+1)*.95+rev(wet[s]*k,.8,4200,s+5)*.75)
# la musica lascia spazio ai colpi
en=np.abs(o[0])+np.abs(o[1]);w=int(.05*SR);en=np.convolve(en,np.ones(w)/w,'same');du=1-.45*np.clip(en/.25,0,1);x=np.stack([o[s]+MU[s]*du*.62 for s in(0,1)],1)
_n=np.percentile(np.abs(x),99.9);np.save(f'{H}/mus_{N_}.npy',np.mean([MU[q]*du*.62 for q in(0,1)],0)/_n);x/=_n;x=np.tanh(x*1.05)/np.tanh(1.05);fo=int(.9*SR);x[-fo:]*=(np.cos(np.linspace(0,np.pi,fo))*.5+.5)[:,None];x*=.93/np.abs(x).max()
w=wave.open(f'{H}/a_{N_}.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
print(N_,'picco',round(np.abs(x).max(),2),'rms dB',round(20*np.log10(np.sqrt((x**2).mean())),1),len(colpi),'suoni',colpi)
