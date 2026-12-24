import sys,numpy as np,os
from PIL import Image
B='/tmp/claude-0/s/937815556084/scratchpad/';W=B+'ld/site/a/'
def sv(im,n,q=82):im.save(W+n+'.webp',quality=q,method=6);print(n,im.size,os.path.getsize(W+n+'.webp')//1024,'KB')
o=lambda f:Image.open(B+'tiles/'+f+'.png').convert('RGB')
def at(fs,n,w,h):
    S=Image.new('RGB',(w*len(fs),h))
    for i,f in enumerate(fs):S.paste(o(f).resize((w,h),Image.LANCZOS),(i*w,0))
    sv(S,n,91)
if 'tiles' in sys.argv:
    at(['av0','av1','av2','av3'],'avorio',1024,2048);at(['gr0','gr2','gr4','gr6'],'brown',1024,2048)
    for a,b in(('onixgold','gold'),('smeraldo','smeraldo'),('darkblue','blu'),('vmiele','miele')):at([a],b,1024,2048)
    m=lambda p,n,s=512:sv(Image.open(B+'ph/'+p).convert('RGB').resize((s,s),Image.LANCZOS),n,80)
    T='m/pachira_aquatica_01/textures/pachira_aquatica_01_';m(T+'bark_diff_1k.jpg','bark');m(T+'leaves_diff_1k.jpg','leaves');m('t/brushed_concrete/Diffuse.jpg','massetto',1024)
    for a in('ceramic_vase_01','ceramic_vase_02','wooden_bowl_01'):m(f'm/{a}/textures/{a}_diff_1k.jpg',a)
if 'lm' in sys.argv:
    import oidn,ctypes
    for g in 'LKBE':
        if not os.path.exists(B+f'ld/out/lm_{g}.npy'):continue
        a=(np.clip(np.load(B+f'ld/out/lm_{g}.npy')[:,:,:3],0,5)/5)**(1/2.2);a=a.astype('f').copy(order='C');N=a.shape[0];r=np.zeros_like(a)
        d=oidn.NewDevice();oidn.CommitDevice(d);f=oidn.NewFilter(d,'RT');oidn.SetSharedFilterImage(f,'color',a,oidn.FORMAT_FLOAT3,N,N);oidn.SetSharedFilterImage(f,'output',r,oidn.FORMAT_FLOAT3,N,N);oidn.CommitFilter(f);oidn.ExecuteFilter(f);print(g,a.mean(),r.mean(),np.abs(a-r).mean())
        v=np.clip(r,0,1)*255;v=np.clip(v+np.random.rand(*v.shape)*.6+.2,0,255).astype('u1');sv(Image.fromarray(v),'lm_'+g,88)
