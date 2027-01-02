# Disposizione dello showroom: anello di visita, coppie di lastre e ambienti arredati. Scrive out/giro.json (usato da arredi.py, bakesala.py, esporta_arredi.py)
import json,math
YC,RA,XE,XO=3.6,4.2,-17.0,-66.0            # asse, raggio delle curve, centri delle due curve (come in percorso.js)
TH,BIAS=math.radians(42),math.radians(10)
SUD=[-57.5+6.6*i for i in range(6)];NORD=[-21-6.6*i for i in range(6)]
P=[]                                          # dodici tappe: x,y del centro, angolo (0 = guarda a sud)
for i in range(12):
    D=5.2 if i%2 else 6.1;f,r=D*math.cos(TH),D*math.sin(TH);s=1 if i<6 else -1;x=(SUD+NORD)[i];px=x+s*f;py=YC-s*RA-s*r
    h=math.atan2(s*r,-s*f)-BIAS               # verso la camera, un po' girato verso la passerella
    P.append((round(px,3),round(py,3),round(math.atan2(math.cos(h),-math.sin(h)),4)))
COPPIE=[('avorio','marquinia'),('lume','smeraldo'),('miele','rovere'),('brown','blu'),('cotto','terrazzo'),('gold','verde')]
AMB=[('vasca','smeraldo','marquinia'),('cannettato','statuario','rovere'),('doccia','travertino','cemento'),('noce','lume','grigio'),('lavabi','rosa','cemento'),('rubinetti','quarzite','marquinia')]
L=[];A=[]
for i,(x,y,a) in enumerate(P):
    if i%2==0:
        for k,n in zip((-1,1),COPPIE[i//2]):L.append([n,round(x+k*.88*math.cos(a),3),round(y+k*.88*math.sin(a),3),round(a+k*.14,4)])
    else:A.append([*AMB[i//2],x,y,a])
# isola centrale, tra andata e ritorno
for i,n in enumerate(['travertino','rosa','grigio','cotto','quarzite','blu','statuario','miele']):L.append([n,-54.5+4.7*i,3.6+(.95 if i%2 else -.95),round(-math.pi/2+(.22 if i%2 else -.22),4)])
# in fondo alla curva
for n,x,y in(('verde',-8.3,-6.5),('cemento',-6.6,-6.0),('statuario',-6.4,11.2),('travertino',-8.1,11.9)):L.append([n,x,y,round(math.atan2(-(14-3*(y>0))-x,-(-(3.6+(2 if y>0 else -2))+y)) if 0 else math.atan2(-14.5-x,y-3.6),4)])
# vasche davanti alla parete di fondo: [nome, quinta, pedana, x, y, angolo]; quella al centro lascia il posto alla posa (p>2)
A+=[['nera',None,'statuario',6.6,10.6,round(-math.pi/2+.32,4)],['tonda',None,'rovere',-2.0,3.5,round(-math.pi/2,4)],['retta',None,'marquinia',6.6,-3.6,round(-math.pi/2-.32,4)]]
json.dump({'lastre':L,'ambienti':A},open('/tmp/claude-0/s/937815556084/scratchpad/ld/out/giro.json','w'));print(*A,sep='\n');print(*L,sep='\n')
