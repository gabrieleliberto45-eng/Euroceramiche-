# Arredi dello showroom (vasca, mobili, lavabi, doccia, rubinetteria), modellati sulle foto del negozio. python3 arredi.py [preview nome...]
import sys,os,json,math;sys.path.insert(0,'/tmp/claude-0/s/937815556084/scratchpad/v4')
from lib import *
OUT=R+'/ld/out';GJ=json.load(open(OUT+'/giro.json'));G=-1.05
FM={'gold':((.80,.55,.22),.28,1,0),'bronze':((.42,.27,.15),.36,1,0),'chrome':((.80,.81,.82),.12,1,0),'nero':((.035,.035,.038),.42,0,0),'pietran':((.022,.021,.022),.22,0,0),
 'white':((.86,.85,.82),.25,0,0),'noce':((.56,.27,.135),.45,0,0),'nocet':((.030,.017,.011),.7,0,0),'canna':((.52,.42,.32),.55,0,0),'pietrac':((.72,.66,.58),.25,0,0),'tortora':((.36,.325,.285),.6,0,0),
 'mirror':((.9,.9,.92),.03,1,0),'led':((1,.86,.66),1,0,3.2),'lamp':((1,.84,.62),1,0,1.0),'plaster':((.80,.77,.72),.85,0,0),'ink':((.018,.023,.045),.5,0,0),'linen':((.72,.67,.59),.95,0,0),'sabbia':((.46,.34,.24),.9,0,0),'walnut':((.36,.24,.16),.45,0,0),'ambra':((.30,.13,.03),.15,0,0),'crema':((.80,.72,.60),.4,0,0)}
b={k:flat('F_'+k,c,r,m,em=c if e else None,es=e*1.6 if e else 0) for k,(c,r,m,e) in FM.items()}
for n in sorted({t for a in GJ['ambienti'] for t in a[1:3] if t}):
    src={'smeraldo':R+'/tiles/smeraldo.png'}.get(n,R+'/ld/nuove/%s.png'%n);m,nn,bs=nt('T_'+n);x=nn.nodes.new('ShaderNodeTexImage');x.image=img(src);nn.links.new(x.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.2;b['T_'+n]=m
F=[]
def T(o,n=None,tex=None):F.append([o,n,tex,None]);return o
def lath(pr,x,y,z,m,n=56):return lathe(pr,x,y,z,b[m],n)
def tb(P,k,m):o=tube(P,k,b[m],6);return o
def arco(x,y,z,r,a0,a1,d,n=10):return [(x+d[0]*r*(1-math.cos(math.radians(a0+(a1-a0)*i/n))),y+d[1]*r*(1-math.cos(math.radians(a0+(a1-a0)*i/n))),z+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def rub(x,y,z,k,m,alto=0,n=900):   # monocomando come in foto: corpo a cupola, bocca ad arco, leva sottile (guarda verso -y)
    h=(.15+alto)*k;r=.026*k
    T(lath([(0,0),(r*1.32,0),(r*1.32,.008*k),(r*1.05,.011*k),(r,.012*k),(r,h),(r*.93,h+r*.42),(r*.70,h+r*.74),(r*.38,h+r*.94),(0,h+r)],x,y,z,m,40))
    y0=y-r*.6;z0=z+h-.012*k;P=[(x,y0,z0),(x,y0-.035*k,z0+.012*k),(x,y0-.075*k,z0-.002*k),(x,y0-.105*k,z0-.040*k),(x,y0-.112*k,z0-.062*k)];T(tb(P,.0125*k,m),n)
    T(cyl(x,P[-1][1],P[-1][2]-.016*k,P[-1][2]+.002*k,.0155*k,b[m],.002*k,28));T(tb([(x,y,z+h+r*.7),(x,y+.012*k,z+h+r+.03*k),(x,y+.026*k,z+h+r+.066*k)],.0055*k,m),300)
def colonna(x,y,z,k,m,d=(0,-1)):    # colonna a pavimento con doccetta
    T(cyl(x,y,z,z+.012*k,.065*k,b[m],.003*k,40));T(cyl(x,y,z,z+.86*k,.021*k,b[m],0,28));T(cyl(x,y,z+.74*k,z+.79*k,.029*k,b[m],.003*k,28));T(tb([(x,y,z+.85*k)]+arco(x,y,z+.96*k,.085*k,0,165,d)+[],.0145*k,m),900)
    sx=.055*k;T(tb([(x,y,z+.765*k),(x+sx,y,z+.765*k)],.008*k,m),200);T(tb([(x,y,z+.55*k),(x+sx,y,z+.55*k)],.007*k,m),200);T(cyl(x+sx,y,z+.44*k,z+.70*k,.0095*k,b[m],0,20));T(lath([(0,0),(.010*k,0),(.021*k,.045*k),(.021*k,.05*k),(0,.05*k)],x+sx,y,z+.69*k,m,28))
def bott(x,y,z,h,r,m,t='gold'):T(lath([(0,0),(r,0),(r,h*.72),(r*.45,h*.80),(r*.45,h*.84),(0,h*.84)],x,y,z,m,28));T(cyl(x,y,z+h*.84,z+h,r*.5,b[t],0,20))
def base(led=True,muro=True):   # pedana, quinta e profili di bronzo
    T(box(-1.6,1.6,-1.2,1.2,.0,.058,b['plaster']));T(box(-1.625,1.625,-1.225,-1.2,0,.062,b['bronze']));T(box(-1.625,-1.6,-1.2,1.3,0,.062,b['bronze']));T(box(1.6,1.625,-1.2,1.3,0,.062,b['bronze']))
    if not muro:T(box(-1.625,1.625,1.2,1.225,0,.062,b['bronze']));return
    T(box(-1.6,1.6,1.205,1.30,.06,3.26,b['plaster']));T(box(-1.625,-1.6,1.19,1.31,.06,3.26,b['bronze']));T(box(1.6,1.625,1.19,1.31,.06,3.26,b['bronze']));T(box(-1.625,1.625,1.19,1.31,3.26,3.285,b['bronze']))
def specchio(x,z,w,h,led=1):T(box(x-w/2,x+w/2,1.165,1.18,z,z+h,b['mirror'],.004));T(box(x-w/2+.03,x+w/2-.03,1.183,1.198,z+.03,z+h-.03,b['led']))if led else 0
Z=.06
def telo(x,y,z,s=.2):T(cushbox(x-s*.75,x+s*.75,y-s*.5,y+s*.5,z,z+.055,b['linen'],.004,.02),500);T(cushbox(x-s*.70,x+s*.70,y-s*.46,y+s*.46,z+.055,z+.105,b['crema'],.004,.02,3),500)
def vaso(a,x,y,z,h):
    load(a) if a not in info else 0
    b4=set(D.objects);put(a,(x,y,z),0,h,None)
    for q in [o for o in D.objects if o not in b4 and o.type=='MESH']:T(q,2200,a)
def vasca():
    base();n=96;pr=[(.0,.02),(.30,.0),(.345,.02),(.385,.16),(.425,.36),(.448,.52),(.452,.575),(.446,.588),(.436,.588),(.428,.575),(.412,.46),(.375,.28),(.32,.17),(.24,.125),(0,.115)]
    v=[];f=[];m=len(pr)
    for i in range(n):
        a=2*math.pi*i/n
        for r,h in pr:
            e=.062*(abs(math.cos(a))**3)*(h/.588)**2;v.append((r*1.88*math.cos(a),r*.885*math.sin(a),h*1.0+e))
    for i in range(n):
        for j in range(m-1):k=i*m+j;l=((i+1)%n)*m+j;f.append((k,l,l+1,k+1))
    o=mesh('tub',v,f,b['white']);o.location=(-.1,.10,Z)
    for p in o.data.polygons:p.use_smooth=True
    T(o);T(cyl(-.1,.10,Z+.118,Z+.124,.032,b['bronze'],0,28));colonna(-.1,.80,Z,1.0,'bronze')
    T(lath([(0,0),(.17,0),(.165,.02),(.125,.15),(.118,.22),(.135,.32),(.17,.43),(.17,.45),(0,.45)],1.17,-.35,Z,'sabbia',48));telo(1.17,-.35,Z+.45,.2);bott(-1.25,.85,Z,.24,.045,'ambra');bott(-1.12,.95,Z,.17,.036,'white')
    T(cyl(-1.28,.93-.35,Z,Z+.10,.045,b['crema'],.004,28))
def tino(L,W,H,n,fuori,rialzo=0,a0=0,N=112):   # vasca: contorno a superellisse, dentro sempre bianca
    pr=[(0,.02),(.62,0),(.80,.012),(.86,.06),(.905,.25),(.955,.60),(.992,.90),(1,.975),(.988,1),(.962,1),(.945,.975),(.90,.78),(.82,.42),(.72,.27),(.55,.215),(0,.205)];m=len(pr);v=[];f=[]
    for i in range(N):
        t=2*math.pi*i/N;c,s=math.cos(t),math.sin(t);x=math.copysign(abs(c)**(2/n),c);y=math.copysign(abs(s)**(2/n),s)
        for r,h in pr:v.append((r*x*L/2,r*y*W/2,h*H+rialzo*abs(c)**3*h*h))
    for i in range(N):
        for j in range(m-1):k=i*m+j;l=((i+1)%N)*m+j;f.append((k,l,l+1,k+1))
    o=mesh('tino',v,f,b[fuori]);o.data.materials.append(b['white']);o.location=(0,-.05,Z);o.rotation_euler=(0,0,a0)
    for i,p in enumerate(o.data.polygons):p.use_smooth=True;p.material_index=int(i%(m-1)>=8)
    T(o);T(cyl(0,-.05,Z+.207*H,Z+.215*H,.032,b['bronze'],0,28))
def sgabello(x,y,m):T(cyl(x,y,Z,Z+.42,.17,b[m],.02,40));telo(x,y,Z+.42,.21)
def nera():base(muro=False);tino(1.70,.80,.60,2.3,'nero',.05);colonna(0,.72,Z,1.0,'gold');sgabello(1.22,-.45,'sabbia')
def tonda():base(muro=False);tino(1.50,1.50,.58,2,'white');colonna(0,.96,Z,1.0,'bronze');sgabello(1.22,-.55,'canna');bott(-1.2,.75,Z,.24,.045,'ambra');bott(-1.05,.85,Z,.17,.036,'white')
def retta():base(muro=False);tino(1.70,.80,.58,5.5,'white');colonna(0,.72,Z,1.0,'nero');sgabello(-1.22,-.45,'walnut')
def stadio(w,d,k,n=14):   # contorno con i capi tondi: fronte e fianchi
    r=k;P=[(-w/2,d/2)];
    for i in range(n+1):a=math.pi+math.pi/2*i/n;P.append((-w/2+r+r*math.cos(a),-d/2+r+r*math.sin(a)))
    for i in range(n+1):a=1.5*math.pi+math.pi/2*i/n;P.append((w/2-r+r*math.cos(a),-d/2+r+r*math.sin(a)))
    P.append((w/2,d/2));return P
def ricampiona(P,s):
    P=[Vector((*p,0)) for p in P];o=[];d=0;L=[0]
    for a,c in zip(P,P[1:]):L.append(L[-1]+(c-a).length)
    N=max(2,round(L[-1]/s));j=0
    for i in range(N+1):
        t=L[-1]*i/N
        while j<len(L)-2 and t>L[j+1]:j+=1
        k=(t-L[j])/max(L[j+1]-L[j],1e-6);p=P[j].lerp(P[j+1],k);q=(P[j+1]-P[j]).normalized();o.append((p,Vector((q.y,-q.x,0))))
    return o
def estr(P,z0,z1,m,cy,cap=1,sm=False):
    n=len(P);v=[(x,y+cy,z) for z in(z0,z1) for x,y in P];f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    if cap:f+=[tuple(range(n))[::-1],tuple(range(n,2*n))]
    o=mesh('es',v,f,b[m]);return T(o)
def cannettato():
    base();w,d=1.20,.50;cy=1.2-d/2;P=stadio(w,d,.20);S=ricampiona(P,.0065);Q=[];
    for i,(p,nn) in enumerate(S):
        t=(i%4)/4;h=.011*abs(math.sin(math.pi*t));q=p+nn*h;Q.append((q.x,q.y))
    estr(Q,Z+.46,Z+.90,'canna',cy);T(box(-.0025,.0025,cy-d/2-.013,cy-d/2-.004,Z+.462,Z+.898,b['nocet']))
    P2=[(x*1.018,y*1.05 if y<0 else y) for x,y in stadio(w,d,.215,18)];estr(P2,Z+.90,Z+.935,'pietrac',cy);P3=[(x*.99,y*.98 if y<0 else y) for x,y in P];estr(P3,Z+.448,Z+.46,'pietrac',cy)
    T(lath([(0,0),(.12,0),(.19,.085),(.205,.115),(.196,.117),(.175,.085),(.10,.020),(0,.016)],0,cy-.03,Z+.935,'white',64));rub(0,cy+.185,Z+.935,1.25,'gold',.03)
    for k in(-1,1):T(cyl(k*.035,cy-d/2-.018,Z+.80,Z+.83,.011,b['gold'],.002,20));T(tb([(k*.035,cy-d/2-.022,Z+.815),(k*.10,cy-d/2-.024,Z+.815)],.005,'gold'),200)
    c=cyl(0,0,0,.022,.46,b['mirror'],0,80);c.rotation_euler=(math.pi/2,0,0);c.location=(0,1.165,Z+1.62);T(c)
    q=lathe([(.462,0),(.476,0),(.476,.032),(.462,.032)],0,0,0,b['gold'],80);q.rotation_euler=(math.pi/2,0,0);q.location=(0,1.185,Z+1.62);T(q)
    q=lathe([(.42,0),(.455,0),(.455,.006),(.42,.006)],0,0,0,b['led'],64);q.rotation_euler=(math.pi/2,0,0);q.location=(0,1.198,Z+1.62);T(q)
    for k in(-1,1):T(ball(k*.86,1.09,Z+1.66,.068,b['lamp']),700);T(cyl(k*.86,1.09,Z+1.725,Z+1.80,.05,b['gold'],.004,32));T(cyl(k*.86,1.09,Z+1.52,Z+1.595,.05,b['gold'],.004,32));T(box(k*.86-.012,k*.86+.012,1.10,1.20,Z+1.76,Z+1.785,b['gold']))
    vaso('ceramic_vase_02',-.42,cy+.02,Z+.935,.26);bott(.38,cy+.05,Z+.935,.17,.032,'ambra');bott(.46,cy+.09,Z+.935,.13,.028,'white');telo(-1.18,.55,Z+.42,.21);T(cyl(-1.18,.55,Z,Z+.42,.17,b['sabbia'],.02,40))
def noce():
    base();w,d=1.8,.50;y0,y1=1.2-d,1.2;x0=-w/2;T(box(x0+.02,-x0-.02,y0+.03,y1,Z+.44,Z+.86,b['nocet']))
    n=46;s=w/n
    for i in range(n):T(box(x0+i*s+.006,x0+(i+1)*s-.006,y0,y0+.03,Z+.445,Z+.858,b['noce'],.003,seg=1))
    for k in(-1,1):T(box(k*w/2-(.02 if k>0 else 0),k*w/2+(.02 if k<0 else 0),y0+.005,y1,Z+.44,Z+.86,b['noce']))
    T(box(x0-.015,-x0+.015,y0-.02,y1,Z+.86,Z+.905,b['pietran'],.004));T(box(x0+.06,-x0-.06,y0+.10,y0+.14,Z+.425,Z+.44,b['led']))
    for k in(-1,1):
        x=k*.46;T(lath([(0,0),(.19,0),(.205,.008),(.208,.13),(.206,.136),(.196,.136),(.194,.13),(.188,.03),(.15,.018),(0,.016)],x,y0+.24,Z+.905,'white',64));T(cyl(x,y0+.24,Z+.921,Z+.925,.022,b['nero'],0,24));rub(x,y0+.455,Z+.905,1.15,'nero',.12)
    specchio(0,Z+1.22,1.72,.98);bott(0,y0+.30,Z+.905,.19,.036,'ambra','nero');bott(.09,y0+.34,Z+.905,.14,.03,'white','nero');vaso('ceramic_vase_01',-.02,y0+.42,Z+.905,.27)
    T(cyl(1.25,.35,Z,Z+.44,.17,b['noce'],.02,40));telo(1.25,.35,Z+.44,.21)
def doccia():
    base();T(box(-1.35,1.35,.05,1.2,2.95,3.02,b['plaster'],.006));T(box(-1.36,1.36,.035,.05,2.94,3.03,b['bronze']));T(box(-1.2,1.2,1.14,1.16,2.935,2.95,b['led']))
    T(cyl(-.1,.58,2.42,2.95,.011,b['bronze'],0,20));T(lath([(0,0),(.17,0),(.172,.008),(.165,.016),(.03,.03),(.022,.05),(0,.05)],-.1,.58,2.39,'bronze',64))
    # nicchia luminosa
    T(box(.42,.98,1.188,1.2,Z+.98,Z+1.62,b['bronze']));T(box(.44,.96,1.183,1.19,Z+1.0,Z+1.60,b['pietrac']));T(box(.44,.96,1.10,1.19,Z+1.28,Z+1.295,b['bronze']));T(box(.44,.96,1.10,1.19,Z+1.0,Z+1.012,b['bronze']));T(box(.46,.94,1.176,1.182,Z+1.575,Z+1.59,b['led']))
    for x,z,h,m in((.54,1.012,.19,'ambra'),(.64,1.012,.15,'white'),(.85,1.012,.17,'white'),(.56,1.295,.16,'white'),(.68,1.295,.20,'ambra')):bott(x,1.145,Z+z,h,.030,m)
    # piastra da incasso cromata, asta e doccetta
    for z,r in((1.12,.085),):
        c=cyl(0,0,0,.010,r,b['chrome'],.002,56);c.rotation_euler=(math.pi/2,0,0);c.location=(-.1,1.192,Z+z);T(c);c=cyl(0,0,0,.05,.028,b['chrome'],.003,36);c.rotation_euler=(math.pi/2,0,0);c.location=(-.1,1.165,Z+z+.012);T(c);T(box(-.108,-.092,1.128,1.142,Z+z-.10,Z+z+.02,b['chrome'],.002))
    T(cyl(-.62,1.14,Z+.95,Z+1.72,.010,b['bronze'],0,20))
    for z in(.97,1.70):T(tb([(-.62,1.14,Z+z),(-.62,1.20,Z+z)],.009,'bronze'),200)
    T(tb([(-.62,1.10,Z+1.50),(-.62,1.06,Z+1.62),(-.62,1.01,Z+1.70)],.010,'bronze'),250);c=cyl(0,0,-.010,.010,.055,b['bronze'],.003,40);c.rotation_euler=(-.9,0,0);c.location=(-.62,.985,Z+1.715);T(c)
    T(tb([(-.62,1.10,Z+1.49),(-.66,1.06,Z+1.1),(-.60,1.05,Z+.72),(-.50,1.09,Z+.62),(-.42,1.15,Z+.80),(-.40,1.19,Z+.95)],.006,'bronze'),500);T(cyl(-.40,1.17,Z+.94,Z+.98,.016,b['bronze'],0,20))
    T(box(-.45,.25,.52,.56,Z+.0005,Z+.004,b['bronze']))
    # profili della lastra di vetro (il vetro lo aggiunge il sito) e sgabello
    T(box(-1.36,-1.335,.10,1.2,Z,Z+.03,b['bronze']));T(box(-1.36,-1.335,.10,.125,Z,2.94,b['bronze']))
    T(cyl(1.18,-.25,Z,Z+.44,.17,b['walnut'],.02,40));telo(1.18,-.25,Z+.44,.21)
def lavabi():
    base()
    for k in(-1,1):
        x=k*.52;y=.72;T(lath([(0,0),(.222,0),(.225,.004),(.225,.585),(.221,.588),(.221,.594),(.225,.597),(.225,.862),(.221,.868),(.208,.868),(.204,.862),(.200,.80),(.18,.755),(.12,.735),(0,.73)],x,y,Z,'tortora',72));T(cyl(x,y,Z+.732,Z+.737,.024,b['gold'],0,28))
        T(cyl(x,y+.05,Z+1.10,3.24,.0125,b['gold'],0,24));T(cyl(x,y+.05,3.20,3.24,.035,b['gold'],0,32))
        # leva a parete
        c=cyl(0,0,0,.012,.032,b['gold'],.002,32);c.rotation_euler=(math.pi/2,0,0);c.location=(x+.20*k,1.20,Z+1.10);T(c);T(tb([(x+.20*k,1.19,Z+1.10),(x+.20*k,1.13,Z+1.10),(x+.20*k,1.12,Z+1.17)],.007,'gold'),250)
        # specchio a pillola
        P=[(.27*math.cos(a),.27*math.sin(a)+(.38 if a<=math.pi else -.38)) for a in [2*math.pi*i/64 for i in range(65)]]
        for q,(m,s,ya,yb) in enumerate((('mirror',1,1.166,1.176),('gold',1.03,1.176,1.186),('led',.96,1.188,1.198))):
            n=len(P);v=[(x+u*s,yy,Z+1.80+w*s) for yy in(ya,yb) for u,w in P];T(mesh('sp',v,[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i+n,(i+1)%n+n,(i+1)%n,i) for i in range(n)],b[m]))
    T(box(-1.6,1.6,.70,1.2,3.24,3.262,b['bronze']));vaso('ceramic_vase_01',1.2,.75,Z,.55);bott(-.52-.08,1.02,Z+.0,.0001,.0001,'white') if 0 else None
def rubinetti():
    base()
    for x,y,h,m in((-1.10,.35,.62,'white'),(-.36,.62,.40,'ink'),(1.12,.45,.80,'white')):T(box(x-.27,x+.27,y-.27,y+.27,Z,Z+h,b[m],.006))
    rub(-1.10,.43,Z+.62,3.4,'gold');rub(-.36,.70,Z+.40,3.4,'nero',.115);colonna(.42,.75,Z,1.75,'bronze')
    c=cyl(0,0,0,.03,.24,b['chrome'],.006,72);c.rotation_euler=(math.pi/2,0,0);c.location=(1.12,.57,Z+.80+.25);T(c);c=cyl(0,0,0,.12,.075,b['chrome'],.006,48);c.rotation_euler=(math.pi/2,0,0);c.location=(1.12,.49,Z+.80+.29);T(c);T(box(1.098,1.142,.40,.435,Z+.80+.0,Z+.80+.31,b['chrome'],.004));T(box(1.08,1.16,.56,.62,Z+.80,Z+.84,b['chrome'],.004))
    T(box(-1.5,1.5,1.186,1.20,Z+2.50,Z+2.515,b['led']))
def luci(e,k=1):  # faretti morbidi puntati sull'ambiente
    for x in(-.9,.9):
        l=D.lights.new('fa','AREA');l.shape='DISK';l.size=.55;l.energy=e*k;l.color=(1,.93,.84);o=link(D.objects.new('fa',l));o.location=(x,-1.0,5.2);o.rotation_euler=(Vector((x*.4,.7,.7))-o.location).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;yield o
Mat={}
for nome,muro,pav,x,y,a in GJ['ambienti']:
    i0=len(F);globals()[nome]()
    TR=Matrix.Translation((x,y,G))@Matrix.Rotation(a,4,'Z')
    bpy.context.view_layer.update()
    for q in F[i0:]:q[3]=TR;q.append(nome)
    S1=muro and mesh('W_'+nome,[(-1.6,1.2,.06),(1.6,1.2,.06),(1.6,1.2,3.26),(-1.6,1.2,3.26)],[(0,1,2,3)],b['T_'+(muro or pav)],[(0,0),(2,0),(2,1),(0,1)]);S2=mesh('P_'+nome,[(-1.6,-1.2,.06),(1.6,-1.2,.06),(1.6,1.2,.06),(-1.6,1.2,.06)],[(0,1,2,3)],b['T_'+pav],[(0,0),(2,0),(2,.75),(0,.75)])
    for o in filter(None,(S1,S2)):
        l=o.data.uv_layers.new(name='LM');l.data.foreach_set('uv',[0,0,1,0,1,1,0,1]);o.matrix_world=TR
    for o in luci(0,0) if 0 else list(luci(55)):o.matrix_world=TR@o.matrix_basis
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();JO={}
import collections
for o,n,tex,TR,nome in F:
    me=D.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);M=TR@o.matrix_world;me.transform(M)
    if M.determinant()<0:me.flip_normals()
    c=link(D.objects.new('X',me));mm=[s.material for s in o.material_slots];c.data.materials.clear();[c.data.materials.append(m) for m in mm]
    me.calc_loop_triangles();t=len(me.loop_triangles)
    if n and t>n:
        m=c.modifiers.new('d','DECIMATE');m.ratio=n/t;bpy.context.view_layer.update();d2=bpy.context.evaluated_depsgraph_get();m2=D.meshes.new_from_object(c.evaluated_get(d2),preserve_all_data_layers=True,depsgraph=d2);c.modifiers.clear();c.data=m2
    JO.setdefault((nome,tex or ''),[]).append(c)
for o,*_ in F:D.objects.remove(o,do_unlink=True) if o.name in D.objects else 0
for o in list(D.objects):
    if o.name.split('.')[0] in info or o.name in info:
        for c in [o,*o.children_recursive]:c.hide_render=True
for k,ob in JO.items():
    for o in ob:
        if not o.data.uv_layers:o.data.uv_layers.new(name='UVMap')
        else:o.data.uv_layers[0].name='UVMap'
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in ob];bpy.context.view_layer.objects.active=ob[0]
    if len(ob)>1:bpy.ops.object.join()
    o=bpy.context.object;o.name='ar_%s_%s'%k;o.data.calc_loop_triangles();print(o.name,len(o.data.loop_triangles),flush=True)
S.render.engine='CYCLES';S.cycles.device='CPU'
bpy.ops.wm.save_as_mainfile(filepath=OUT+'/arredi.blend',compress=False)
if 'preview' in sys.argv:
    w=D.worlds.new('w');S.world=w;w.use_nodes=True;g=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');g.inputs[0].default_value=(.8,.78,.74,1);g.inputs[1].default_value=.7
    cam=D.cameras.new('c');co=link(D.objects.new('c',cam));S.camera=co;cam.lens=34;S.cycles.samples=20;S.cycles.use_denoising=True;S.render.resolution_x=560;S.render.resolution_y=560;S.view_settings.view_transform='AgX'
    for nome,_,_,x,y,a in GJ['ambienti']:
        if len(sys.argv)>2 and nome not in sys.argv:continue
        TR=Matrix.Translation((x,y,G))@Matrix.Rotation(a+.17,4,'Z');p=TR@Vector((0,-5.0,1.65));co.location=p;co.rotation_euler=(TR@Vector((0,.5,1.35))-p).to_track_quat('-Z','Y').to_euler();S.render.filepath=f'{OUT}/a_{nome}.png';bpy.ops.render.render(write_still=True)
