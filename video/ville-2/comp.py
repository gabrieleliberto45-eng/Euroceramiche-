import numpy as np,os,sys
from PIL import Image,ImageFilter
from scipy.ndimage import gaussian_filter,zoom
W,H=1080,1920;SC=sys.argv.pop(1);k,n=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('out_'+SC,exist_ok=True);LAST=350
BL={'mare':(.30,[1,.9,.74]),'chalet':(.34,[1,.84,.62]),'notte':(.36,[.86,.92,1]),'giardino':(.32,[1,.92,.76]),'attico':(.34,[1,.88,.74]),'curva':(.22,[1,.96,.88]),'duo':(.34,[1,.90,.76])}[SC];VG={'mare':.20,'chalet':.34,'notte':.36,'giardino':.22,'attico':.32,'curva':.14,'duo':.32}[SC]
ONX={'curva':(98,[1.008,1,.98],.42,.0),'attico':(100,[.922,1.010,1.082],.12,.0),'duo':(118,[.994,1,1.006],.14,.04)}  # start frame, white balance, lift, saturation (interiors only)
W2={'duo':(240,[.952,1.004,1.060])}  # second balance: warm lounge after the portal
CL={'curva':.9,'duo':.9}  # clarity amount
BT={'curva':.90,'duo':.90}  # bloom threshold indoors (pale floor must not glow)
yy,xx=np.mgrid[0:H,0:W];vig=1-VG*np.clip(np.hypot((xx-W/2)/W,(yy-H/2)/H*.9)*1.35-.35,0,1)**1.5
ONLY=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(k,420,n)
for i in ONLY:
    o=f'out_{SC}/{i:04d}.jpg'
    if os.path.exists(o) and len(sys.argv)<4:continue
    im=Image.open(f'fr_{SC}/{min(i,LAST):04d}.png').convert('RGB').resize((W,H),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4,55,2))
    e=max(0,i-LAST)/24;x=min(1,e/1.1);x=x*x*(3-2*x)
    if e>0:
        s=1+.035*(e/3.3);w2,h2=W/s,H/s;im=im.transform((W,H),Image.AFFINE,(1/s,0,(W-w2)/2,0,1/s,(H-h2)/2),Image.BICUBIC).filter(ImageFilter.GaussianBlur(13*x))
    a=np.asarray(im).astype('f')/255
    if SC=='chalet':
        u=min(1,max(0,(i-108)/55));u=u*u*(3-2*u);L=np.clip(a@np.array([.2126,.7152,.0722],'f'),1e-3,1);a=np.clip(a*(L**(-.30*u*(1-L)))[...,None],0,1)*(1+(np.array([.99,1.0,1.03],'f')-1)*u)
    if SC=='giardino':
        u=min(1,max(0,(i-100)/55));u=u*u*(3-2*u);a=np.clip(a*(1+(np.array([.925,1.01,1.115],'f')-1)*u),0,1);l=(a@np.array([.2126,.7152,.0722],'f'))[...,None];a=np.clip((l+(a-l)*(1+.14*u))*np.clip(l,1e-3,1)**(-.18*u*(1-l)),0,1)
    if SC in ONX:
        i0,wb,sh,st=ONX[SC];u=min(1,max(0,(i-i0)/45));u=u*u*(3-2*u);a=np.clip(a*(1+(np.array(wb,'f')-1)*u),0,1);a=1-(1-a)**(1+sh*u);l=(a@np.array([.2126,.7152,.0722],'f'))[...,None];a=np.clip(l+(a-l)*(1+st*u),0,1)
        if SC in W2:
            g=min(1,max(0,(i-W2[SC][0])/45));g=g*g*(3-2*g);a=np.clip(a*(1+(np.array(W2[SC][1],'f')-1)*g),0,1)
        # clarity: brings the stone veining back after the lift; edges capped so no halos
        s8=np.asarray(Image.fromarray((a*255).astype('u1')).resize((W//4,H//4),Image.BOX)).astype('f')/255;s8=gaussian_filter(s8,(7,7,0));s8=np.asarray(Image.fromarray((s8*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype('f')/255
        d=a-s8;a=np.clip(a+(CL.get(SC,0)-(.55*g if SC in W2 else 0))*u*(1-x)*.08*np.tanh(d/.08),0,1)
    q=a[::4,::4];th=.72+(BT.get(SC,.72)-.72)*(u if SC in ONX else 0);hl=np.clip(q-th,0,1)*(.28/(1-th))*2.2;bl=sum(gaussian_filter(hl,(r,r,0))*g for r,g in((4,.30),(14,.28),(38,.22)));bl=np.asarray(Image.fromarray((np.clip(bl,0,1)*255).astype('u1')).resize((W,H),Image.BICUBIC)).astype('f')/255
    a=1-(1-a)*(1-bl*np.array(BL[1]));a*=vig[...,None]*(1-.72*x)
    a+=np.random.default_rng(i).normal(0,.011,(H,W,1))
    t=i/24
    if t<.6:a*=(t/.6)**1.5
    if t>16.9:a*=max(0,1-(t-16.9)/.55)
    p=f'ov_{SC}/{i:04d}.png'
    if os.path.exists(p):
        v=np.asarray(Image.open(p)).astype('f')/255;al=v[...,3:]*(max(0,1-(t-16.9)/.55) if t>16.9 else 1);a=a*(1-al)+v[...,:3]*al
    Image.fromarray((np.clip(a,0,1)*255).astype('u1')).save(o,quality=95,subsampling=0)
