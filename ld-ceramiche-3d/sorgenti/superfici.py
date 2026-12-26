# Lastre 160x320 dei prodotti del negozio, disegnate (marmi, onici, cotto, terrazzo) o montate da scansioni libere (rovere, cemento).
# python3 superfici.py nome...   -> nuove/nome.png (1280x2560)
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter as G
P='/tmp/claude-0/s/937815556084/scratchpad/';W,H=1280,2560
Y,X=np.mgrid[0:H,0:W].astype('f')/800.
import numba as nb
_G={}
@nb.njit(parallel=True,fastmath=True,cache=True)
def _n(x,y,gx,gy):
    H,W=x.shape;o=np.empty((H,W),np.float32)
    for r in nb.prange(H):
        for c in range(W):
            a=x[r,c];b=y[r,c];fa=np.floor(a);fb=np.floor(b);xf=a-fa;yf=b-fb;i=int(fa);j=int(fb)
            u=xf*xf*xf*(xf*(xf*6-15)+10);v=yf*yf*yf*(yf*(yf*6-15)+10)
            i0=i&255;i1=(i+1)&255;j0=j&255;j1=(j+1)&255
            p=gx[j0,i0]*xf+gy[j0,i0]*yf;q=gx[j0,i1]*(xf-1)+gy[j0,i1]*yf
            s=gx[j1,i0]*xf+gy[j1,i0]*(yf-1);t=gx[j1,i1]*(xf-1)+gy[j1,i1]*(yf-1)
            o[r,c]=((p*(1-u)+q*u)*(1-v)+(s*(1-u)+t*u)*v)*1.5
    return o
def noise(x,y,s):
    if s not in _G:
        g=np.random.RandomState(s).rand(256,256).astype('f')*6.2832;_G[s]=(np.cos(g),np.sin(g))
    return _n(np.asarray(x,'f'),np.asarray(y,'f'),*_G[s])
def fbm(x,y,s,o=5,g=.5):
    t=0;a=1;n=0
    for i in range(o):t=t+a*noise(x*2**i+i*17.3,y*2**i+i*9.1,s+i);n+=a;a*=g
    return t/n
def rot(a,sx=1,sy=1,x=None,y=None):
    x=X if x is None else x;y=Y if y is None else y;a=np.radians(a);c,s=np.cos(a),np.sin(a);return (x*c+y*s)*sx,(-x*s+y*c)*sy
def dist(n):gy,gx=np.gradient(n,1/800.);return np.abs(n)/np.maximum(np.hypot(gx,gy),.25)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))   # vale anche con a>b
col=lambda *c:np.array(c,'f')
def mix(a,b,t):return a+(b-a)*t[...,None]
def vene(ang,f,s,strappo=.10,allunga=.2,fine=1.):   # distanza (m) da una famiglia di vene lunghe: ansa larga + bordo appena spezzato
    wx=fbm(X*1.1,Y*1.1,s+50,3,.45)*strappo*2.6+fbm(X*6,Y*6,s+55,4,.5)*.030*fine+fbm(X*26,Y*26,s+57,3,.5)*.0045*fine
    wy=fbm(X*1.1+9,Y*1.1+4,s+60,3,.45)*strappo*2.6+fbm(X*6+3,Y*6,s+65,4,.5)*.030*fine
    u,v=rot(ang,f,f*allunga,X+wx,Y+wy);n=noise(u,v,s)+.22*noise(u*1.9+5,v*1.9,s+7)
    k=G(n,14);gy,gx=np.gradient(k);r=np.radians(ang);al=np.abs(gx*np.cos(r)+gy*np.sin(r))/np.maximum(np.hypot(gx,gy),1e-6)
    return dist(n)+.05*sm(.80,.45,al)   # dove la vena farebbe una forcina, svanisce
def fili(ang,a,b,s,o=5):u,v=rot(ang,a,b,X+.10*fbm(X*1.1,Y*1.1,s+50,3,.45),Y);return fbm(u,v,s,o,.55)
def salva(n,a,q=0):
    r=np.random.RandomState(1);a=a+(r.rand(H,W,1).astype('f')-.5)*.012;Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save(P+f'ld/nuove/{n}.png');print(n,flush=True)
def lume():
    c=fbm(X*1.1,Y*1.1,3,5);a=mix(col(.968,.96,.945),col(.905,.892,.868),sm(-.05,.45,c))
    for f,s,o in((.95,11,1.),(1.9,81,.6)):
        d=vene(-34,f,s,.12);m=sm(-.28,.3,fbm(X*1.2+s,Y*1.2,s+5,3));g=fili(-34,15,2.6,s+8)
        a=mix(a,col(.87,.72,.47),np.exp(-d/(.03+.13*m))*sm(-.30,.32,g)*(.25+.75*m)*o);a=mix(a,col(.76,.54,.27),np.exp(-d/(.008+.03*m))*sm(-.25,.3,g)*(.3+.7*m)*.8*o)
        a=mix(a,col(.42,.32,.24),np.exp(-(d/(.0018+.0022*m))**1.3)*sm(-.15,.25,fili(-34,3,.8,s+31,3))*.8*o)
    for ang,f,s,w,o in((-40,2.3,21,.0024,.75),(-26,3.4,41,.0015,.55),(30,2.4,61,.0012,.35)):
        d=vene(ang,f,s,.10);k=sm(-.12,.3,fbm(X*1.6+s,Y*1.6,s+4,3));a=mix(a,col(.58,.54,.51),(np.exp(-(d/w)**1.2)+np.exp(-d/.02)*.22)*k*o)
    return a
def marquinia():
    c=fbm(X*3,Y*3,3,6,.6);a=mix(col(.05,.05,.055),col(.12,.12,.125),sm(-.1,.55,c))
    for ang,f,s,w,o in((-50,1.7,11,.0036,1.),(-44,3.0,21,.0020,.9),(-56,5.0,31,.0012,.7),(24,1.1,41,.0014,.4),(-48,8.0,51,.0008,.35)):
        d=vene(ang,f,s,.06,.12,.8);m=sm(-.2,.3,fili(ang,2.2,.7,s+3,3));a=mix(a,col(.90,.89,.87),np.clip(np.exp(-(d/(w*(.35+1.1*m)))**1.3)*m*o,0,1));a=mix(a,col(.40,.40,.41),np.exp(-d/(w*5))*m*o*.2)
    return a
def grigio():
    c=fili(-30,3.4,.8,3,6);a=mix(col(.44,.445,.455),col(.655,.66,.665),sm(-.45,.45,c+.25*fbm(X*2,Y*2,90,5)));a*=(1+.05*fbm(X*30,Y*30,9,3))[...,None]
    for ang,f,s,w,o in((-32,1.5,14,.0030,.9),(-26,2.9,22,.0016,.65),(-38,4.6,43,.0010,.45),(30,1.8,33,.0011,.35)):
        d=vene(ang,f,s,.10,.18,.8);m=sm(-.15,.32,fili(ang,2,.7,s+3,3));a=mix(a,col(.90,.895,.885),np.exp(-(d/w)**1.1)*m*o+np.exp(-d/.025)*m*o*.25)
    return a
def verde():
    c=fbm(X*1.6+.3*fbm(X*2,Y*2,80,4),Y*1.6,3,6,.55);a=mix(col(.37,.53,.465),col(.57,.70,.635),sm(-.4,.4,c))
    r=1-np.abs(fili(-30,2.4,1.1,7,6)+.2*c)*3.4;a=mix(a,col(.83,.90,.87),sm(.5,1.05,r)*sm(-.3,.3,fbm(X*1.2,Y*1.2,17,3))*.75)
    for ang,f,s,w in((-32,2.2,12,.0020),(42,1.5,22,.0013),(-46,3.6,32,.0010)):
        d=vene(ang,f,s,.08,.2,.9);a=mix(a,col(.90,.95,.92),(np.exp(-(d/w)**1.1)*.75+np.exp(-d/.02)*.2)*sm(-.25,.3,fbm(X*2+s,Y*2,s+2,3)))
    d=vene(-18,.8,45,.14);g=fbm(X*14,Y*14,51,5,.65);b=np.exp(-(d/.036)**1.5)*sm(-.18,.2,g);a=mix(a,col(.93,.93,.88),np.exp(-d/.08)*.45);a=mix(a,mix(col(.84,.70,.42),col(.55,.40,.19),sm(-.2,.4,fbm(X*22,Y*22,57,4))),b*.88);return a
def rosa():
    c=fbm(X*1.2+.3*fbm(X*1.7,Y*1.7,80,4),Y*1.2,3,5);a=mix(col(.82,.735,.72),col(.94,.885,.87),sm(-.38,.32,c));r=1-np.abs(fili(-32,1.7,.7,7,5)+.25*c)*3;a=mix(a,col(.97,.945,.935),sm(.55,1.05,r)*.65)
    for f,s,o in((1.0,16,1.),(2.1,86,.55)):
        d=vene(-32,f,s,.13);m=sm(-.28,.3,fbm(X*1.6+s,Y*1.6,s+3,3));g=fili(-32,12,2.4,s+7);a=mix(a,col(.87,.70,.61),np.exp(-d/(.02+.10*m))*.65*sm(-.3,.3,g)*o);a=mix(a,col(.70,.47,.36),np.exp(-(d/(.0020+.0035*m))**1.2)*(.2+.6*m)*o)
    d=vene(-40,2.6,26,.10);return mix(a,col(.76,.59,.53),np.exp(-d/.002)*sm(-.1,.35,fbm(X*2,Y*2,29,3))*.5)
def statuario():
    c=fbm(X*1.2,Y*1.2,3,5);a=mix(col(.965,.965,.962),col(.90,.905,.91),sm(0,.5,c))
    for ang,f,s,w,o in((-34,1.25,13,.0060,.95),(-28,2.1,27,.0028,.8),(-42,3.4,57,.0014,.55),(36,.9,36,.0015,.35)):
        d=vene(ang,f,s,.10,.17);m=sm(-.28,.25,fili(ang,1.8,.6,s+3,3));a=mix(a,col(.53,.565,.59),np.exp(-(d/(w*(.35+1.2*m)))**1.1)*m*o+np.exp(-d/(.02+.05*m))*m*o*.27)
    return a
def quarzite():
    wx=.30*fbm(X*1.0,Y*1.0,70,4);u,v=rot(-24,4.2,.7,X+wx,Y);c=fbm(u,v,3,7,.6);d=fbm(u*2.3,v*2.3,13,6,.6);a=mix(col(.60,.56,.43),col(.86,.83,.74),sm(-.4,.35,c));a=mix(a,col(.70,.58,.36),sm(.05,.45,d)*.6);a=mix(a,col(.50,.52,.45),sm(.1,.5,-d)*.5)
    e=dist(noise(u*1.4,v*1.4,33)+.3*d);a=mix(a,col(.93,.91,.85),np.exp(-e/.004)*.55*sm(-.1,.4,c));e=dist(noise(u*2.2+4,v*2.2,43)+.35*c);return mix(a,col(.42,.36,.25),np.exp(-e/.0022)*.45*sm(-.1,.4,d))
def travertino():
    u=X+.05*fbm(X*1.2,Y*.5,70,4)+.012*fbm(X*6,Y*2,71,4);c=fbm(u*7,Y*.22,3,6,.62);a=mix(col(.72,.59,.43),col(.92,.84,.71),sm(-.42,.38,c));a=mix(a,col(.62,.48,.33),sm(.12,.5,fbm(u*19,Y*.5,13,4,.6))*.45)
    p=fbm(X*34,Y*9,23,3,.6)+.55*fbm(u*9,Y*.4,24,3);t=sm(.47,.58,p);s=np.roll(t,(3,2),(0,1));a=mix(a,col(.95,.88,.77),np.clip(s-t,0,1)*.5);return mix(a,col(.46,.35,.24),t*.75)*(1+.03*fbm(X*50,Y*50,33,2))[...,None]
def cemento():
    b=np.asarray(Image.open(P+'ph/t/brushed_concrete/Diffuse.jpg').convert('L').resize((1600,1600),Image.LANCZOS)).astype('f')/255;b=np.tile(b,(2,1))[:H,:W];hp=b-G(b,60);c=fbm(X*.9,Y*.9,3,6,.55);a=mix(col(.60,.595,.575),col(.72,.715,.695),sm(-.4,.4,c));return a+(hp*.55)[...,None]
def terrazzo():
    from scipy.spatial import cKDTree
    r=np.random.RandomState(4);a=np.ones((H,W,3),'f')*col(.875,.86,.83)*(1+.02*fbm(X*40,Y*40,5,3))[...,None];q=np.stack([X.ravel()+.004*fbm(X*30,Y*30,8,3).ravel(),Y.ravel()+.004*fbm(X*30,Y*30,9,3).ravel()],1)
    pal=np.array([(.66,.64,.61),(.52,.50,.47),(.78,.72,.63),(.95,.94,.91),(.66,.50,.38),(.42,.42,.43),(.72,.62,.50),(.62,.65,.66)],'f')
    for n,den,gap in((60000,.20,.0012),(14000,.26,.0020),(3600,.22,.0030)):
        pt=r.rand(n,2)*[1.7,3.3]-.05;d,i=cKDTree(pt).query(q,k=2,workers=1);e=(d[:,1]**2-d[:,0]**2)/(2*np.linalg.norm(pt[i[:,1]]-pt[i[:,0]],axis=1));si=r.rand(n)<den;c=pal[r.randint(0,len(pal),n)]*(1+.12*(r.rand(n,1)-.5));al=(np.clip((e-gap)*800+.5,0,1)*si[i[:,0]]).reshape(H,W).astype('f');a=a+(c[i[:,0]].reshape(H,W,3).astype('f')-a)*al[...,None]
    return a
def cotto():
    r=np.random.RandomState(7);j=np.floor(Y/.4).astype(int);x=X+(j%2)*.4;i=np.floor(x/.8).astype(int);fx=x-i*.8;fy=Y-j*.4;e=np.minimum(np.minimum(fx,.8-fx),np.minimum(fy,.4-fy))+.0012*fbm(X*25,Y*25,6,3);t=r.rand(12,6,3).astype('f')
    k=t[j%12,i%6];n=fbm(X*2.5+k[...,0]*40,Y*2.5+k[...,1]*40,3,7,.62);m=fbm(X*11+k[...,1]*30,Y*11,13,5,.6);a=mix(col(.62,.34,.23),col(.80,.52,.37),np.clip(sm(-.45,.45,n)*.75+k[...,2]*.32,0,1));a=mix(a,col(.90,.66,.48),sm(.1,.5,m)*.35);a=mix(a,col(.45,.20,.13),sm(.22,.55,-m)*.4);p=fbm(X*70,Y*70,23,2);a=a*(1-.35*sm(.42,.55,p))[...,None]
    a*=(1-.18*np.exp(-np.maximum(e-.003,0)/.006))[...,None];return mix(col(.77,.72,.64)*(1+.06*fbm(X*60,Y*60,31,2))[...,None],a,np.clip((e-.003)*800+.5,0,1))
def rovere():
    v=np.asarray(Image.open(P+'ph/nt/oak_veneer_01.jpg').convert('RGB')).astype('f')/255;r=np.random.RandomState(11);a=np.zeros((H,W,3),'f');s=4096/1.83/800;lw,ll=160,960
    v=v/v.mean((0,1))*col(.70,.575,.43)
    for i in range(8):
        y=-int((i*.37%1)*ll)
        while y<H:
            x0=r.randint(0,4096-int(lw*s)-1);y0=r.randint(0,4096-int(ll*s)-1);t=Image.fromarray((np.clip(v[y0:y0+int(ll*s),x0:x0+int(lw*s)],0,1)*255).astype('u1')).resize((lw,ll),Image.LANCZOS);t=np.asarray(t).astype('f')/255
            if r.rand()<.5:t=t[::-1,::-1]
            m=t.mean();t=(t.mean((0,1))+(t-t.mean((0,1)))*.85)*(.94+.12*r.rand())*(1+(r.rand(3)-.5)*.02);t[:, :1]*=.45;t[:,-1:]*=.6;t[:1]*=.45;t[-1:]*=.6
            p=max(y,0);q=min(y+ll,H);a[p:q,i*lw:(i+1)*lw]=t[p-y:q-y];y+=ll
    return a
for n in sys.argv[1:]:salva(n,globals()[n]())
