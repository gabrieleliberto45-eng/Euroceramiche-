# montaggio: python3 comp.py <video> [W dei render] [larghezza uscita] [t1,t2.. solo prove]
import sys,json,math,os,numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__));N=sys.argv[1];W=int(sys.argv[2]);OW=int(sys.argv[3]);TS=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else None
CV=__import__('piani').P[N];C=json.load(open(f'{H}/{N}.json'));h=W*16//9;OH=OW*16//9;FPS=30
__import__('piani').CAM.update(C)
cache={}
ZONE=json.load(open(f'{H}/{N}_zone.json')) if os.path.exists(f'{H}/{N}_zone.json') else {}
def im(s,base=None):
    if s not in cache:
        a=cv2.imread(f'{H}/{N}_{W}/{s}.png');assert a is not None,s;a=a.astype('f')/255
        if N=='blu' and s not in('s0','s1','s2','s3','s3L','s4') and not s.startswith('m_legno'):a=a*np.array([1.045,1.01,.985],'f')
        if N=='vasca' and s not in('s0','s1','s1L','s2'):   # solo il legno al sole: meno rosa, piu' miele; i bianchi restano bianchi
            mx=a.max(2);sa=(mx-a.min(2))/np.maximum(mx,.01);yy=np.arange(h)[:,None]/h;k_=np.clip((sa-.15)/.12,0,1)*np.clip((yy-.615)/.03,0,1);k_=cv2.GaussianBlur(k_.astype('f'),(0,0),2)[...,None];a=a*(1+k_*np.array([-.012,.011,-.006],'f'))
        if base and s in ZONE:   # la zona ricalcolata sfuma sul fotogramma fermo
            x0,y0,x1,y1=ZONE[s];r=.035*W;X=np.arange(W)[None];Y=np.arange(h)[:,None];big=1e9;m=np.minimum(np.minimum(X-x0*W-2 if x0>0 else big,x1*W-3-X if x1<1 else big),np.minimum(Y-y0*h-2 if y0>0 else big,y1*h-3-Y if y1<1 else big));m=(np.clip(m/r,0,1)*np.ones((h,W))).astype('f')[...,None];m=m*m*(3-2*m);a=a*m+im(base)*(1-m)
        cache[s]=a
        if len(cache)>14:cache.pop(next(iter(cache)))
    return cache[s]
lin=lambda a:a**2.2
def mixl(a,b,k):return a if k<=0 else b if k>=1 else ((1-k)*lin(a)+k*lin(b))**(1/2.2)
def pr(P):   # 3D -> pixel
    P=np.asarray(P,float);d=P[:,1]+C['d'];f=C['f']*W/2;return np.stack([W/2+f*(P[:,0]-C['x'])/d,h/2-f*(P[:,2]-C['z'])/d+C['shift']*W],1).astype('f')
def poly(q,soft=.6):
    m=np.zeros((h,W),'u1');cv2.fillConvexPoly(m,np.round(q*16).astype('i4'),255,cv2.LINE_AA,4);return cv2.GaussianBlur(m,(0,0),soft*W/1134).astype('f')[...,None]/255
def clipq(q3):   # tiene il pezzo davanti alla camera
    q=np.array(q3,float);q[:,1]=np.maximum(q[:,1],-C['d']+.12);return q
def tessera(fr,B,t,k):   # il pezzo arriva da davanti e si posa
    q3=clipq(t['q']);n=np.array(t['n']);q0=pr(q3)
    if k>=1:m=poly(q0);return fr*(1-m)+B*m
    e=(1-k)**2;off=n*(.55*e);q1=pr(clipq(q3+off));c=q1.mean(0)
    M=cv2.getPerspectiveTransform(q0,q1);w=cv2.warpPerspective(B,M,(W,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    sh=poly(q0+np.array([.0,.02*W])*e,2+26*e);fr=fr*(1-.55*(1-e*.6)*sh)
    a=min(1,k*3.5);m=poly(q1,.6+2.2*e)*a;return fr*(1-m)+w*(1.0+.10*e)*m
def pannello(k,ax):   # maschera "rullo" per pareti e soffitto
    y=np.linspace(0,1,h)[:,None];x=np.linspace(0,1,W)[None];u=(x*.75+y*.25)+.012*np.sin(y*38);return np.clip((k*1.14-u)/.07,0,1).astype('f')[...,None]
def stato(t):
    fr=None;scossa=0
    for e in CV['ev']:
        t0=e['t']
        if t<t0 and e['k']!='base':break
        k=e['k'];d=e.get('d',0)
        if k=='base':fr=im(e['a']).copy()
        elif k=='pezzi':
            A,B=im(e['a']),im(e['b']);T=C['tiles'][e['g']];O=e['ord'](len(T),T);n=len(O);done=min(1,max(0,(t-t0)/(n*e['p']+.2)));fr=A.copy()
            tm=np.zeros((h,W,1),'f')
            for i in O:tm=np.maximum(tm,poly(pr(clipq(T[i]['q']))))
            fr=mixl(A,B,done)*(1-tm)+A*tm
            for j,i in enumerate(O):
                k_=(t-t0-j*e['p'])/e.get('v',.17)
                if k_>0:fr=tessera(fr,B,T[i],min(1,k_))
                q=t-t0-j*e['p']-e.get('v',.17)
                if 0<=q<.13:scossa+=e.get('peso',.6)*math.cos(q*75)*math.exp(-q*26)
            if done>=1:fr=B.copy()
        elif k=='luce':
            q=(t-t0)/d;f=e.get('flick');z=min(1,q)
            if f and q<1:z=[.0,.85,.1,.55,.2,.75,1][min(6,int(q*7))]
            else:z=z*z*(3-2*z)
            fr=mixl(im(e['a']),im(e['b']),z)
        elif k=='rullo':fr=(lambda m:im(e['a'])*(1-m)+im(e['b'])*m)(pannello(min(1,(t-t0)/d),0))
        elif k=='moto':
            i=int((t-t0)*FPS+1e-3);nf=7;fr=im(f"m_{e['g']}_{i}",e['a']).copy() if i<nf else im(e['b']).copy();q=t-t0-nf/FPS
            if 0<=q<.16 and e.get('peso'):scossa+=e['peso']*math.cos(q*70)*math.exp(-q*22)
    return fr,scossa
def _on(x,s):   # rumore morbido 1D
    i=np.floor(x).astype(int);f=x-i;f=f*f*(3-2*f);h_=lambda n:np.modf(np.abs(np.sin(n*12.9898+s*78.233))*43758.5453)[0];return h_(i)*(1-f)+h_(i+1)*f
def fuoco(fr,t):   # fiamma viva nel camino del salotto
    k=min(1,max(0,(t-8.95)/.45))
    if N!='blu' or k<=0:return fr
    fr=fr.copy()   # mai toccare i fotogrammi in memoria
    A=pr([(-.915,-.092,1.185),(.915,-.092,.812)]);x0,y0,x1,y1=[int(round(v)) for v in A.ravel()];c0=fr[y0:y1,x0:x1].copy();c=im('s7L')[y0:y1,x0:x1].copy();hh,ww=c.shape[:2]
    X=np.arange(ww)[None]*np.ones((hh,1));Y=np.arange(hh)[:,None]*np.ones((1,ww));u=X/ww*22;v=1-Y/hh
    g=.62+.55*_on(u*.8+t*1.3,1+0)*1.0+.40*_on(u*2.1-t*2.2+7*np.floor(0),2)*1.0;g=g*(.86+.28*_on(np.full_like(u,t*7),5));b_=hh*.90
    # l'altezza di ogni lingua cambia nel tempo, le punte ondeggiano
    p_=_on(u*1.3+3.1,3)*6.28;g=g*(.88+.22*np.sin(t*9.1+p_)+.10*np.sin(t*15.7+2*p_));sy=b_-(b_-Y)/np.clip(g,.45,1.35);sx=X+v*hh*.10*np.sin(t*6.3+u*1.9+v*5)
    m=cv2.remap(c,sx.astype('f'),np.where(Y>b_,Y,sy).astype('f'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);e=np.clip((m[...,2]-.16)/.84,0,1)**.95;ca=np.clip(m[...,2]-m[...,0],0,1);w=np.clip(ca*3,0,1)[...,None]
    col=np.stack([.03+.50*e**4,.08+.80*e**1.7,.15+.92*e**.8],-1).astype('f');m=m*(1-w)+np.clip(col,0,1)*w
    f=np.minimum(np.minimum(X,ww-1-X),np.minimum(Y,hh-1-Y));f=np.clip(f/5,0,1)[...,None].astype('f')*k;oc=np.abs(c0-c).max(2) if t>9.75 else np.zeros((hh,ww),'f');oc=cv2.GaussianBlur(cv2.dilate((oc>.07).astype('f'),np.ones((5,5))),(0,0),1.6)[...,None];f=f*(1-oc);fr[y0:y1,x0:x1]=c0*(1-f)+m.astype('f')*f   # cio' che passa davanti resta intatto
    # il chiarore respira sulla stanza vicina
    global _al
    if _al is None:
        P=pr([(0,-.1,.95)])[0];yy,xx=np.mgrid[0:h,0:W];_al=np.exp(-(((xx-P[0])/(W*.34))**2+((yy-P[1])/(W*.30))**2)).astype('f')[...,None]
    q=.045*(_on(np.array([t*6.5]),9)[0]-.5)*2*k;return fr*(1+_al*q*np.array([.4,.8,1.2],'f'))
_al=None
_logo=None
def logo():
    global _logo
    if _logo is None:_logo=cv2.imread(f'{H}/{os.environ.get('FIRMA','firma')}_{N}.png',cv2.IMREAD_UNCHANGED).astype('f')/255
    return _logo
def frame(t):
    fr,sc=stato(t);fr=fuoco(fr,t);z=CV['zoom'](t);R=W/OW
    s=(1/z)*R;cx,cy=W/2,h*CV.get('cy',.47);M=np.array([[s,0,cx-OW/2*s],[0,s,cy-OH*CV.get('cy',.47)*s+sc*5.5*R]],'f')
    o=cv2.warpAffine(fr,M,(OW,OH),flags=(cv2.INTER_AREA if s>1.3 else cv2.INTER_CUBIC)|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REFLECT)
    gl=cv2.GaussianBlur(np.clip(cv2.resize(o,(OW//4,OH//4),interpolation=cv2.INTER_AREA)-.72,0,1),(0,0),OW/54);o=o+cv2.resize(gl,(OW,OH))*.55   # alone delle luci
    ko=np.clip((t-CV['firma'])/.6,0,1);ko=ko*ko*(3-2*ko)
    if ko>0 and os.path.exists(f'{H}/{os.environ.get('FIRMA','firma')}_{N}.png'):
        L=cv2.resize(logo(),(OW,OH),interpolation=cv2.INTER_AREA);a=L[...,3:]*ko;dy=int((1-ko)*18*OW/1080);L=np.roll(L,dy,0);a=np.roll(a,dy,0);o=o*(1-a)+L[...,:3]*a
    o=o*min(1,(t+.001)/.12) if 0 else o
    g=np.random.default_rng(int(t*FPS)).normal(0,.0045,(OH,OW,1)).astype('f');return (np.clip(o+g,0,1)*255+.5).astype('u1')
if TS:
    for t in TS:cv2.imwrite(f'{H}/p{os.environ.get('MARCA','')}_{N}_{t:05.2f}.png',frame(t))
else:
    n,i=map(int,os.environ.get('PART','1/0').split('/'));os.makedirs(f'{H}/fr{os.environ.get('MARCA','')}_{N}_{OW}',exist_ok=True)
    F=int(CV['fine']*FPS);a,b=F*i//n,F*(i+1)//n
    for f in range(a,b):
        p=f'{H}/fr{os.environ.get('MARCA','')}_{N}_{OW}/{f:04d}.'+('jpg' if OW<1000 else 'png')
        if not os.path.exists(p) or 'RIFAI' in os.environ:cv2.imwrite(p,frame(f/FPS),[cv2.IMWRITE_PNG_COMPRESSION,1])
