# out/arredi.blend + luci -> site/a/arredi.json (geometria, posizioni) e site/a/arredi.webp (luce di quinte e pedane)
import bpy,numpy as np,json,os,base64,oidn
from PIL import Image
O='/tmp/claude-0/s/937815556084/scratchpad/ld/out/';W='/tmp/claude-0/s/937815556084/scratchpad/ld/site/a/'
FM=None;src=open('arredi.py').read();i=src.index("FM={");j=src.index("b={k:flat");exec(src[i:j])
e=open('export.py').read();e=e[:e.index("for g in 'LKBE':")];e=e[e.index("R=5.0"):]
bpy.ops.wm.open_mainfile(filepath=O+'arredi.blend');D=bpy.data;exec(e)
SOFT|={'tortora','sabbia','plaster','pietrac','noce','walnut','crema','ink','nero','pietran'}
GJ=json.load(open(O+'giro.json'));H.update(lastre=GJ['lastre'],ambienti=GJ['ambienti'])
neutro=lambda a:a*.2+(a@np.array([.3,.6,.1]))[:,None]*.8      # la stessa correzione della luce della sala
for o in sorted((o for o in D.objects if o.name.startswith('ar_')),key=lambda o:o.name):
    _,g,tex=o.name.split('_',2);me,T,tm,P,N,lm=geo(o);nm=[m.name for m in me.materials];L=neutro(np.load(O+o.name+'.npy').astype('f8')*.93)
    L_=enc(liscia(P,T,[n[2:] in SOFT for n in nm],lm,L,tex));L_=np.c_[L_,np.full(len(L_),255,'u1')]
    if tex:U=uvs(me,'UVMap').copy();U[:,1]=1-U[:,1];emit({'g':g,'k':'x','tex':tex},P,N,[('uv',U.astype('f4'),2,'f'),('li',L_,4,'B')],T.ravel())
    else:
        C,MR=fl([s[2:].split('.')[0] for s in nm]);C=(C*255+.5).astype('u1');MR=(MR*255+.5).astype('u1');emit({'g':g,'k':'v'},P,N,[('li',L_,4,'B'),('col',C[lm],4,'B'),('mr',MR[lm],4,'B')],T.ravel())
NA=len(GJ['ambienti']);A=np.zeros((448,256*NA,3),'f')
for i,a in enumerate(GJ['ambienti']):
    for k,y in(('W',0),('P',256)):
        if k=='W' and not a[1]:continue
        q=(np.clip(np.load(O+f'am_{k}_{a[0]}.npy'),0,5)/5).astype('f').copy(order='C');h,w=q.shape[:2];r=np.zeros_like(q);d=oidn.NewDevice();oidn.CommitDevice(d);f=oidn.NewFilter(d,'RT');oidn.SetSharedFilterImage(f,'color',q,oidn.FORMAT_FLOAT3,w,h);oidn.SetSharedFilterImage(f,'output',r,oidn.FORMAT_FLOAT3,w,h);oidn.CommitFilter(f);oidn.ExecuteFilter(f);A[y:y+h,i*256:i*256+w]=r*5*.93;print(k,a[0],r.mean()*5,r.max()*5)
A=A*.2+(A@np.array([.3,.6,.1],'f'))[...,None]*.8;v=(np.clip(A,0,4)/4)**(1/2.2)*255;v=np.clip(v+np.random.rand(448,256*NA,1)*.8+.1,0,255).astype('u1');Image.fromarray(v).save(W+'arredi.webp',quality=97,method=6)
H['b64']=base64.b64encode(bytes(blob)).decode();json.dump(H,open(W+'arredi.json','w'),separators=(',',':'));print(len(blob)/1e6,'MB',os.path.getsize(W+'arredi.json')/1e6,os.path.getsize(W+'arredi.webp')/1e3)
