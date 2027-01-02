NOME='vasca';PRE=['pachira_aquatica_01'];exec(open('/tmp/claude-0/s/937815556084/scratchpad/ld/reel/base.py').read())
X0,X1,H,Y=-1.8,1.8,2.8,5.2;T_=R_+'/tiles/'
GRM=[tmat('Gr%d'%i,T_+'gr%d.png'%k,.05,1.18,1.12,con=.10) for i,k in enumerate((0,4,7,2,1,8))];Mw=tmat('Mw',T_+'vmiele.png',.34,1.05,.92,coat=.05)
Lco=emi('caldo',ledm('Lco',22));FIN=(-3.4,-1.0,.35,2.45)   # finestra: y0,y1,z0,z1 sulla parete sinistra
def muri():
    grezzo(X0,X1,H,Y,[])
muri_b=set(D.objects)
with G('grezzo'):
    c1=None;grezzo(X0,X1,H,Y,[])
    m=D.materials['cs'];o=[q for q in D.objects if q not in muri_b and q.type=='MESH' and q.data.materials and q.data.materials[0]==m and max(v.co.x for v in q.data.vertices)<=X0+.001][0];D.objects.remove(o,do_unlink=True)
    wall('y',-Y,0,X0-.2,X0,0,H,[(FIN[0],FIN[1],FIN[2],FIN[3])],m)
with G('tubi'):
    for x in(-1.35,-.45,.45,1.35):tube([(x,-.012,H),(x+.008,-.016,1.6),(x,-.012,.3)],.011,rame if abs(x)<1 else cavo,8)
    tube([(-1.7,-.014,.42),(0,-.018,.425),(1.7,-.014,.42)],.011,rame,8)
with G('sacchi'):
    sa=pbr('sa','grey_plaster_02',2,(.86,.80,.68),1,1)
    for i,(x,z,r) in enumerate(((1.25,.012,.1),(1.28,.135,-.08),(1.23,.255,.05))):o=cushbox(-.30,.30,-.20,.20,0,.13,sa,.012,.05,i);o.location=(x,-.75,z);o.rotation_euler=(0,0,r)
with G('lastre'):
    k=0
    for i in range(3):
        z=0
        for j,h in enumerate((1.4,1.4)):lastra('lastre','sl',GRM[(i*2+j)%6],(X0+i*1.2,-.03,z),(1,0,0),(0,0,1),1.2,h,((0,.02,1,.60,0),(0,.40,1,.98,1))[(i+j)%2],.018);z+=h
with G('pavimento'):
    y=-Y
    for j in range(5):
        for i in range(6):lastra('pavimento','t',Mw,(X0+i*.6,y,.012),(1,0,0),(0,1,0),.6,Y/5,(0,0,1,.8667,0))
        y+=Y/5
with G('finito'):
    intonaco(X0,X1,H,Y,(.50,.46,.41),(.60,.575,.54),lato=False);wall('y',-Y,-.012,X0,X0+.012,.012,H,[(FIN[0],FIN[1],FIN[2],FIN[3])],D.materials['side'])
    fr=flat('infisso',(.05,.045,.04),.4)
    for a,c in((FIN[0],FIN[0]+.05),((FIN[0]+FIN[1])/2-.025,(FIN[0]+FIN[1])/2+.025),(FIN[1]-.05,FIN[1])):box(X0-.12,X0-.07,a,c,FIN[2],FIN[3],fr)
    for z in(FIN[2],FIN[3]-.05):box(X0-.12,X0-.07,FIN[0],FIN[1],z,z+.05,fr)
with G('tenda'):
    N=120;v=[];f=[]
    for i in range(N+1):u=i/N;y=-1.35+.55*u;x=X0+.10+.035*math.sin(u*62)+.01*math.sin(u*151);v+=[(x,y,.02),(x,y,H-.11)];f+=[(2*i,2*i+2,2*i+3,2*i+1)] if i<N else []
    o=mesh('tenda',v,f,curt)
    for p in o.data.polygons:p.use_smooth=True
i0=len(F)
with G('vasca',(-.10,-1.42,.012)):tino(1.75,.82,.60,2.3,'white',.05)
with G('colonna',(-.10,-.68,.012)):colonna(0,0,0,1.02,'gold')
with G('lavabo'):
    x,y=1.22,-.34;T(lath([(0,0),(.222,0),(.225,.004),(.225,.585),(.221,.588),(.221,.594),(.225,.597),(.225,.862),(.221,.868),(.208,.868),(.204,.862),(.200,.80),(.18,.755),(.12,.735),(0,.73)],x,y,.012,'white',72))
    tb([(x,-.03,1.09),(x,-.14,1.09),(x,-.24,1.088),(x,-.275,1.075),(x,-.285,1.04)],.0125,'gold')
    for dx in(0,.12):c=cyl(0,0,0,.012,.030,b['gold'],.002,32);c.rotation_euler=(math.pi/2,0,0);c.location=(x+dx,-.030,1.09)
    tb([(x+.12,-.04,1.09),(x+.12,-.085,1.09),(x+.12,-.09,1.15)],.007,'gold')
Lsp=emi('specchio',ledm('Lsp',26))
with G('specchio'):
    P_=[(.27*math.cos(a),.27*math.sin(a)+(.36 if a<=math.pi else -.36)) for a in [2*math.pi*i/64 for i in range(65)]]
    for m_,s_,ya,yb in((b['mirror'],1,-.075,-.065),(b['gold'],1.03,-.066,-.056),(Lsp,.95,-.050,-.040)):
        n_=len(P_);v=[(1.22+u*s_,yy,1.78+w*s_) for yy in(ya,yb) for u,w in P_];mesh('sp',v,[tuple(range(n_)),tuple(range(n_,2*n_))[::-1]]+[(i+n_,(i+1)%n_+n_,(i+1)%n_,i) for i in range(n_)],m_)
Lpe=emi('sospese',flat('Lpe',(1,.95,.88),.6,em=(1,.76,.50),es=7))
with G('sospese'):
    for x,y,z in((-1.28,-.62,1.62),(-1.02,-.50,1.95),(-1.42,-.42,2.18)):cyl(x,y,z+.09,H-.10,.003,black,0,8);cyl(x,y,z+.085,z+.13,.022,b['gold'],.003,24);ball(x,y,z,.095,Lpe)
for x,y,z in((-1.28,-.62,1.62),(-1.02,-.50,1.95),(-1.42,-.42,2.18)):luce('sospese',point(x,y,z,9,.10,(1,.76,.50)))
with G('sgabello'):
    cyl(.98,-1.95,.012,.45,.17,flat('sg',(.10,.06,.038),.45),.02,48);telo(.98,-1.95,.45,.21);bott(.90,-1.86,.555,.0001,.0001,'white') if 0 else None
with G('pianta'):
    lathe([(0,0),(.17,0),(.18,.01),(.215,.36),(.215,.38),(.195,.38),(.19,.34),(0,.34)],-1.38,-.55,.012,flat('vasoP',(.05,.05,.055),.45),64);posa1('pachira_aquatica_01',1,(-1.38,-.55,.33),.4,.95)
luce('lavoro',area(-.1,-3.6,H-.2,2,1.4,120,(.90,.95,1)));luce('lavoro',area(.4,-4.9,1.6,2.8,1.8,60,(.86,.93,1),(math.pi/2,0,0)));luce('lavoro',area(X0-.5,-2.2,1.5,2.4,2.2,60,(.82,.91,1),(0,-math.pi/2,0)))
luce('sole',sun(200,28,3.6,(1,.80,.58),1.0));luce('sole',area(X0-.45,-2.2,1.6,2.3,2.1,95,(1,.93,.84),(0,-math.pi/2,0)))
for x in(-1.2,0,1.2):luce('lastre',spot(x,-1.1,H-.12,55,x,0,1.4,64,(1,.92,.83),.9,.04))
luce('caldo',area(0,-3.4,H-.2,2.4,1.8,30,(1,.90,.79)))
camera(4.6,1.36,2.28,shift=-.085)
A=['grezzo','tubi'];P=['grezzo','sacchi','lastre'];P0=['grezzo','lastre'];Q=P0+['pavimento'];FI=Q+['finito']
W1={'lavoro':1};W2={'lavoro':.45,'lastre':1};E1={'lastre':.75,'caldo':1,'sole':1};E2={**E1,'specchio':1};E3={**E2,'sospese':1}
m1=FI+['tenda'];m2=m1+['vasca'];m3=m2+['colonna'];m4=m3+['lavabo'];m5=m4+['specchio'];m6=m5+['pianta'];m7=m6+['sospese'];m8=m7+['sgabello'];HQ=36
ST={'s0':(A,W1,{},HQ),'s1':(P0,W1,{},HQ),'s1L':(P0,W2,{},HQ),'s2':(Q,W2,{},HQ),'s3':(FI,E1,{},HQ),'s4':(m1,E1,{},HQ),'s5':(m2,E1,{},HQ),'s6':(m3,E1,{},HQ),'s7':(m4,E1,{},HQ),'s8':(m5,E1,{},HQ),'s8L':(m5,E2,{},HQ),'s9':(m6,E2,{},HQ),'s10':(m7,E2,{},HQ),'s10L':(m7,E3,{},HQ),'s11':(m8,E3,{},HQ*1.8)}
ST.update({**moto('tenda',m1,E1,(0,-1.6,0),'scorre'),**moto('vasca',m2,E1,(0,0,.75),'cade'),**moto('colonna',m3,E1,(0,0,.7),'cade'),**moto('lavabo',m4,E1,(0,0,.6),'cade'),**moto('specchio',m5,E1,(0,-.9,0),'scorre'),**moto('pianta',m6,E2,(0,0,.6),'cade'),**moto('sospese',m7,E2,(0,0,.7),'scorre'),**moto('sgabello',m8,E3,(0,0,.6),'cade')})
esegui(ST,.25)
