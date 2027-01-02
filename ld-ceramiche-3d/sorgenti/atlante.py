# compone la luce dello showroom in una sola immagine (denoise + gamma)
import numpy as np,oidn
from PIL import Image
O='/tmp/claude-0/s/937815556084/scratchpad/ld/';A=np.zeros((1104,2048,3),'f')
for k,x,y in[('F',0,0),('C',0,544),('E',1024,544),('W',1536,544),('N',0,816),('S',0,960)]:
    a=np.clip(np.load(O+f'out/sala_{k}.npy'),0,4).astype('f').copy(order='C');h,w=a.shape[:2];r=np.zeros_like(a)
    d=oidn.NewDevice();oidn.CommitDevice(d);f=oidn.NewFilter(d,'RT');oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,w,h);oidn.SetSharedFilterImage(f,'output',r,oidn.FORMAT_FLOAT3,w,h);oidn.CommitFilter(f);oidn.ExecuteFilter(f)
    if k in'CNSEW':  # superfici lisce: via le macchie residue
        from scipy.ndimage import gaussian_filter
        r=gaussian_filter(r,(1.6,1.6,0),mode='nearest')
    A[y:y+h,x:x+w]=r[:,:,:]*.93;print(k,r.mean())
# luce meno gialla: a meta' strada verso il bianco
g=A@np.array([.3,.6,.1],'f');A=A*.2+g[...,None]*.8
v=(np.clip(A,0,4)/4)**(1/2.2)*255;v=np.clip(v+np.random.rand(*v.shape[:2],1)*.8+.1,0,255).astype('u1')
Image.fromarray(v).save(O+'site/a/sala.webp',quality=99,method=6)
