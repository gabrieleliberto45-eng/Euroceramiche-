import numpy as np
from PIL import Image,ImageFilter
from scipy.ndimage import map_coordinates,gaussian_filter
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def go(f,p0,p1,t0,t1,q,out):
    im=np.asarray(Image.open(f).convert('RGB')).astype(float)/255
    p=np.array(p0)*(1-q)+np.array(p1)*q;tg=np.array(t0)*(1-q)+np.array(t1)*q
    z=p-tg;z/=np.linalg.norm(z);x=np.cross([0,1,0],z);x/=np.linalg.norm(x);y=np.cross(z,x)
    F=960/np.tan(np.radians(20));W,H=640,1280
    u=(np.arange(W)+.5)/W*.6;v=(np.arange(H)+.5)/H*1.2;U,V=np.meshgrid(u,v)
    S=[]
    for ci in range(-8,9):
        for ri in range(0,11):
            # world: col px -> x ; row: z increases with image row; tile rows start at z=-9
            X0=-4+(ci+8)*.6;Z0=-9+ri*1.2
            rot=(ci+8+ri)%2==1
            A=(.6-U) if rot else U;B=(1.2-V) if rot else V
            P=np.stack([X0+A,0*A,Z0+B],-1)-p
            zc=-(P@z);sx=540+F*(P@x)/zc;sy=960-F*(P@y)/zc
            ok=(sx>4)&(sx<1075)&(sy>300)&(sy<1795)&(zc>0)
            if ok.mean()<.15:continue
            c=np.stack([map_coordinates(im[...,k],[sy-.5,sx-.5],order=3,mode='nearest') for k in range(3)],-1)
            c[~ok]=np.nan;S.append(c)
    S=np.array(S);print(f,len(S))
    L=np.nanmean(S,-1);est=np.nanmedian(L,0)
    for it in range(4):
        G=[]
        for s,l in zip(S,L):
            m=~np.isnan(l);r=np.where(m,l,0);e=np.where(m,est,0)
            g=gaussian_filter(r,60)/np.maximum(gaussian_filter(e,60),1e-3);G.append(np.where(m,g,np.nan))
        C=S/np.clip(np.array(G),.15,8)[...,None];fin=np.nanmedian(C,0);est=np.nanmean(fin,-1)
    fin=np.nan_to_num(fin);fin/=np.percentile(fin,99.7)
    Image.fromarray((np.clip(fin,0,1)*255).astype('u1')).save(out)
go('rec/i922.jpg',[.4,4.6,-2.6],[-.1,3.4,-3.6],[0,0,-4.6],[-.2,0,-5.2],ss(1.8/3.4),'rec/t_bg.png')
go('rec/i776.jpg',[.6,4.6,-2.4],[-.2,3.6,-3.4],[0,0,-4.8],[-.3,0,-5.4],ss(2/3.5),'rec/t_db.png')
m=Image.new('RGB',(1300,1280));m.paste(Image.open('rec/t_bg.png'),(0,0));m.paste(Image.open('rec/t_db.png'),(660,0));m.save('rec/cmp.jpg',quality=92)
