import cv2,numpy as np
k1=cv2.imread('k1.png'); b=cv2.imread('k2b.png'); H,W=b.shape[:2]
s=2720/1300; q=np.float32([[806-731,521],[1102-731,520],[1101-731,1107],[808-731,1106]])*s
cv2.polylines(d:=k1.copy(),[q.astype(int)],True,(0,0,255),2); cv2.imwrite('d.jpg',cv2.resize(d[1040:2360],None,fx=.5,fy=.5))
S=(1200,2400); q+=np.float32([[3,4],[-5,4],[-5,-5],[3,-5]])
t=cv2.warpPerspective(k1,cv2.getPerspectiveTransform(q,np.float32([[0,0],[S[0],0],[S[0],S[1]],[0,S[1]]])),S,flags=cv2.INTER_LANCZOS4)
t=cv2.addWeighted(t,1.55,cv2.GaussianBlur(t,(0,0),2.2),-.55,0)
# via le mani in alto: copio dal ritaglio reale le zone coperte
r=cv2.resize(cv2.imread('onice.jpg'),S,interpolation=cv2.INTER_CUBIC)
hm=np.zeros(S[::-1],np.float32); hm[0:110,600:1000]=1; hm=cv2.GaussianBlur(hm,(0,0),14)[...,None]
t=(t*(1-hm)+r*hm).astype(np.uint8); cv2.imwrite('onice_hd.png',t)
k=2720/1400; Q=np.float32([[434,412],[960,383],[956,1650],[388,1560]])*k
w=cv2.warpPerspective(t,cv2.getPerspectiveTransform(np.float32([[0,0],[S[0],0],[S[0],S[1]],[0,S[1]]]),Q),(W,H),flags=cv2.INTER_LANCZOS4).astype(np.float32)
# maschera mano/manica con grabcut
m=np.full((H,W),cv2.GC_BGD,np.uint8); poly=(np.float32([[434,412],[790,392],[790,1400],[405,1400]])*k).astype(int)
P=np.zeros((H,W),np.uint8); cv2.fillPoly(P,[poly],255)
hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); R=(int(810*k),int(1075*k),int(395*k),int(620*k))
g=np.full((H,W),cv2.GC_BGD,np.uint8); g[R[0]:R[1],R[2]:R[3]]=cv2.GC_PR_BGD
skin=((hsv[...,1]>85)&(hsv[...,0]<20)).astype(np.uint8); skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((9,9)))
sub=g[R[0]:R[1],R[2]:R[3]]; sub[skin[R[0]:R[1],R[2]:R[3]]>0]=cv2.GC_FGD
bg,fg=np.zeros((1,65)),np.zeros((1,65))
x0=int(380*k);cv2.grabCut(b,g,None,bg,fg,4,cv2.GC_INIT_WITH_MASK)
h=((g==1)|(g==3)).astype(np.uint8)*255
# manica: sinistra del polso
sl=(np.float32([[395,930],[424,922],[442,1058],[405,1066],[395,1066]])*k).astype(int); cv2.fillPoly(h,[sl],255)
h=cv2.morphologyEx(h,cv2.MORPH_CLOSE,np.ones((9,9)))
M=cv2.GaussianBlur(cv2.erode(cv2.bitwise_and(P,cv2.bitwise_not(h)),np.ones((3,3))),(0,0),1.3).astype(np.float32)/255
# luce: bassa frequenza dell'originale / innesto
v=(M>.5).astype(np.float32); bl=lambda a,sg:cv2.GaussianBlur(a*v[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(v,(0,0),sg),1e-3)[...,None]
L=lambda a:cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)[...,None].repeat(3,2)
gain=np.clip(bl(L(b),45)/np.maximum(bl(L(w),45),1),.8,1.2); w=w*gain
hi=np.clip((L(b)-238)/14,0,1); hi[int(480*k):]=0; w=w*(1-hi)+b*hi
o=(b*(1-M[...,None])+np.clip(w,0,255)*M[...,None]).astype(np.uint8); cv2.imwrite('k2c.png',o); cv2.imwrite('k.jpg',cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
