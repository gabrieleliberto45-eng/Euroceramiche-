# scalette dei tre reel (tempi in secondi). ogni evento ha il suo suono: 's'
def basso(n,T):return sorted(range(n),key=lambda i:(round(min(q[2] for q in T[i]['q']),2),T[i]['q'][0][0]))
def alto(n,T):return basso(n,T)[::-1]
CAM={}
def fondo(n,T):   # pavimento: dal fondo verso chi guarda, solo i pezzi che entrano nell'inquadratura
    C=CAM;v=lambda q:C['f']*(C['z']-q[2])/(q[1]+C['d'])+C['shift']*2   # sotto il centro, in mezze larghezze
    L=[]
    for i in range(n):
        q=max(T[i]['q'],key=lambda q:q[1])
        if q[1]+C['d']>.05 and v(q)<16/9 and min(abs(C['f']*(k[0]-C['x'])/(q[1]+C['d'])) for k in T[i]['q'] if abs(k[1]-q[1])<.01)<1.25:L.append(i)
    return sorted(L,key=lambda i:(-round(max(q[1] for q in T[i]['q']),1),T[i]['q'][0][0]))
def ease(t,a,b):z=min(1,max(0,(t-a)/(b-a)));return z*z*(3-2*z)
def P7(g,t,a,b,peso,s):return dict(t=t,k='moto',g=g,a=a,b=b,peso=peso,s=s)
P={}
P['smeraldo']=dict(fine=15.0,firma=12.3,zoom=lambda t:1.0+.05*ease(t,0,15),ev=[
 dict(t=0,k='base',a='s0'),
 dict(t=1.0,k='pezzi',g='parete',a='s0',b='s1',ord=basso,p=.20,peso=.6,s='gres'),
 dict(t=2.5,k='pezzi',g='lastra',a='s1',b='s2',ord=alto,p=.40,v=.22,peso=1.1,s='lastra'),
 dict(t=4.0,k='luce',a='s2',b='s2L',d=.55,flick=1,s='neon'),
 P7('piatto',4.95,'s2L','s2P',1.8,'piatto'),
 dict(t=5.75,k='pezzi',g='pavimento',a='s2P',b='s3L',ord=fondo,p=.125,v=.15,peso=.5,s='gres'),
 dict(t=7.55,k='rullo',a='s3L',b='s4',d=.65,s='rullo'),
 P7('mobile',8.35,'s4','s5',1.0,'mobile'),
 P7('specchio',8.95,'s5','s6',.5,'specchio'),
 dict(t=9.40,k='luce',a='s6',b='s6L',d=.30,s='tocco'),
 P7('oggetti',9.85,'s6L','s7',.3,'vetrini'),
 P7('doccia',10.35,'s7','s8',.6,'metallo'),
 P7('vetro1',10.85,'s8','s9',.7,'vetro'),
 P7('vetro2',11.35,'s9','s10',.7,'vetro'),
 P7('arredo',11.85,'s10','s11',.5,'legno')])
P['blu']=dict(fine=15.0,firma=12.3,zoom=lambda t:1.0+.05*ease(t,0,15),ev=[
 dict(t=0,k='base',a='s0'),
 dict(t=1.0,k='pezzi',g='lastre',a='s0',b='s1',ord=basso,p=.40,v=.22,peso=1.2,s='lastra'),
 P7('legnoS',2.85,'s1','s2',.8,'legno'),P7('legnoD',3.30,'s2','s3',.8,'legno'),
 dict(t=4.0,k='luce',a='s3',b='s3L',d=.55,flick=1,s='neon'),
 dict(t=4.95,k='pezzi',g='pavimento',a='s3L',b='s4',ord=fondo,p=.115,v=.15,peso=.6,s='gres'),
 dict(t=6.95,k='rullo',a='s4',b='s5',d=.65,s='rullo'),
 P7('mobile',7.75,'s5','s6',1.0,'mobile'),
 P7('camino',8.35,'s6','s7',.7,'ferro'),
 dict(t=8.95,k='luce',a='s7',b='s7L',d=.45,s='fuoco'),
 P7('tavolino',9.75,'s7L','s9',.8,'tavolo'),
 P7('poltrona',10.35,'s9','s10',.6,'poltrona'),
 P7('pianta',10.95,'s10','s11',.5,'vaso'),
 P7('lampada',11.45,'s11','s12',.3,'metallo'),
 dict(t=11.95,k='luce',a='s12',b='s12L',d=.25,s='click')])
P['vasca']=dict(fine=15.0,firma=12.4,zoom=lambda t:1.0+.05*ease(t,0,15),ev=[
 dict(t=0,k='base',a='s0'),
 dict(t=1.0,k='pezzi',g='lastre',a='s0',b='s1',ord=basso,p=.30,v=.20,peso=1.0,s='lastra'),
 dict(t=3.05,k='luce',a='s1',b='s1L',d=.40,s='click'),
 dict(t=3.75,k='pezzi',g='pavimento',a='s1L',b='s2',ord=fondo,p=.09,v=.14,peso=.45,s='legnogres'),
 dict(t=6.15,k='rullo',a='s2',b='s3',d=.75,s='rullo'),
 P7('tenda',7.05,'s3','s4',0,'tenda'),
 P7('vasca',7.75,'s4','s5',2.2,'vasca'),
 P7('colonna',8.45,'s5','s6',.5,'metallo'),
 P7('lavabo',8.95,'s6','s7',1.0,'ceramica'),
 P7('specchio',9.50,'s7','s8',.4,'specchio'),
 dict(t=9.95,k='luce',a='s8',b='s8L',d=.30,s='tocco'),
 P7('pianta',10.40,'s8L','s9',.5,'vaso'),
 P7('sospese',10.90,'s9','s10',.2,'vetrini'),
 dict(t=11.30,k='luce',a='s10',b='s10L',d=.30,s='tocco'),
 P7('sgabello',11.80,'s10L','s11',.4,'legno')])
