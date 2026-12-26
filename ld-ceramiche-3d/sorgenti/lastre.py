# da nuove/*.png ai file del sito (computer e -m per telefono)
from PIL import Image,ImageFilter,ImageEnhance;import os
from concurrent.futures import ThreadPoolExecutor as P
W='site/a/l/';os.makedirs(W,exist_ok=True);A='lume marquinia verde rovere cotto terrazzo'.split();B='grigio rosa statuario quarzite travertino cemento'.split()
SAT=dict(cotto=.78,verde=.80,rovere=.86,lume=.92)   # nella scena la luce ravviva i colori: si torna a quelli delle foto
def f(a):
    n,w,s=a;i=Image.open(f'nuove/{n}.png').convert('RGB')
    if n in SAT:i=ImageEnhance.Color(i).enhance(SAT[n])
    if i.width!=w:i=i.resize((w,w*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8,40,1))
    i.save(W+n+s+'.webp',quality=86 if n=='terrazzo' else 91,method=5);return n+s,os.path.getsize(W+n+s+'.webp')//1024
with P(4) as p:print(list(p.map(f,[(n,1280,'')for n in A]+[(n,1024,'-m')for n in A]+[(n,1024,'')for n in B]+[(n,768,'-m')for n in B])))
