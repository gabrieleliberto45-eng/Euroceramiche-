# piastrelle alla definizione originale (1280x2560 per lastra)
from PIL import Image,ImageFilter;import os
B='/tmp/claude-0/s/937815556084/scratchpad/';W=B+'ld/site/a/'
def at(fs,n,w=1280,h=2560,q=94):
    S=Image.new('RGB',(w*len(fs),h))
    for i,f in enumerate(fs):
        a=Image.open(B+'tiles/'+f+'.png').convert('RGB')
        if a.size!=(w,h):a=a.resize((w,h),Image.LANCZOS)
        S.paste(a.filter(ImageFilter.UnsharpMask(1.1,45,1)),(i*w,0))
    S.save(W+n+'.webp',quality=q,method=6);print(n,S.size,os.path.getsize(W+n+'.webp')//1024,'KB')
at(['av0','av1','av2','av3'],'avorio');at(['gr0','gr2','gr4','gr6'],'brown',q=92)
for a,b in(('onixgold','gold'),('smeraldo','smeraldo'),('darkblue','blu'),('vmiele','miele')):at([a],b,q=95)
