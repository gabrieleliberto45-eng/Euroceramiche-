import cv2,numpy as np,subprocess,sys
from piano import *
W,H=1080,1920
ease=lambda x:x*x*(3-2*x)
vids={}
def carica(n):
    c=cv2.VideoCapture(n+'.mp4'); o=[]
    while 1:
        ok,f=c.read()
        if not ok: return o
        o.append(f)
def zoom(im,z,cx,cy):
    w,h=W/z,H/z; x=np.clip(cx-w/2,0,im.shape[1]-w); y=np.clip(cy-h/2,0,im.shape[0]-h)
    M=np.float32([[z,0,-x*z],[0,z,-y*z]]); o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(o,1.25,cv2.GaussianBlur(o,(0,0),1.6),-.25,0) if z>1.15 else o
def over(f,p,y0=0,a=1,s=1,cy=110):
    if s!=1: M=np.float32([[s,0,540*(1-s)],[0,s,cy*(1-s)]]); p=cv2.warpAffine(p,M,(p.shape[1],p.shape[0]),flags=cv2.INTER_AREA)
    r=f[y0:y0+p.shape[0]]; m=p[...,3:].astype(np.float32)/255*a; r[:]=(r*(1-m)+p[...,:3]*m).astype(np.uint8)
foto=cv2.imread('foto.jpg')[:,178:1077]; foto=cv2.resize(foto,(W,H),interpolation=cv2.INTER_LANCZOS4); foto=cv2.addWeighted(foto,1.35,cv2.GaussianBlur(foto,(0,0),2),-.35,0)
g=np.clip((705-np.arange(H))/120,0,1)[:,None,None]*.9; foto=(foto*(1-g)+np.array([238,243,247])*g).astype(np.uint8)
tx={n:cv2.imread(n+'_hd.png') for n in('onice','marmo')}; firma=cv2.imread('firma.png',-1); dietro=cv2.imread('dietro.png',-1)
cap={(i,j):cv2.imread(f'cap_{i}_{j}.png',-1) for i,c in enumerate(C) for j in range(len(c[1]))}
def frame(n):
    t=n/FPS; i=min(np.searchsorted(T,t+1e-6,'right')-1,len(S)-1); s=S[i]; u=t-T[i]; p=u/(T[i+1]-T[i])
    if s[0] in tx:
        a=tx[s[0]]; y=230+230*p if s[0]=='onice' else 470-230*p; z=1.0+.03*p; f=cv2.warpAffine(a,np.float32([[z,0,-60*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_CUBIC)
        # riflesso morbido che attraversa la lastra
        X,Y=np.meshgrid(np.arange(W),np.arange(H)); d=(X+Y*.35-(-400+2400*p))/190; f=np.clip(f+(np.exp(-d*d)*26)[...,None],0,255).astype(np.uint8)
    elif s[0]=='fine':
        f=zoom(foto,1+.035*ease(p),540,1100); q=np.clip((u-.15)/.4,0,1); over(f,firma,0,float(ease(q)))
    else:
        if s[0] not in vids: vids[s[0]]=carica(s[0])
        v=vids[s[0]]; k=min(round((s[1]+u)*FPS),len(v)-1); f=zoom(v[k],s[3]+(s[4]-s[3])*p,s[5],s[6])
    if s[0]=='c4': over(f,dietro,170,min(1,u/.15))
    for ci,(si,w,e) in enumerate(C):
        if si!=i: continue
        st=s[1]+u+.04
        if w[0][1]<=st<e:
            j=max(k for k in range(len(w)) if w[k][1]<=st); q=min((st-w[0][1])/.12,1); over(f,cap[ci,j],1390,float(min(1,.4+q)),.9+.1*float(ease(q)))
    return f
N=round(T[-1]*FPS)
if __name__=='__main__':
    if len(sys.argv)>1:
        cv2.imwrite('x.jpg',np.hstack([cv2.resize(frame(round(float(a)*FPS)),(330,587),interpolation=cv2.INTER_AREA) for a in sys.argv[1:]])); sys.exit()
    P=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset medium -crf 17 -maxrate 18M -bufsize 30M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 muto.mp4'.split(),stdin=subprocess.PIPE)
    for n in range(N): P.stdin.write(frame(n).tobytes())
    P.stdin.close(); P.wait(); print(N)
