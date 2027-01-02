NOME='blu';PRE=['modern_arm_chair_01','pachira_aquatica_01'];exec(open('/tmp/claude-0/s/937815556084/scratchpad/ld/reel/base.py').read())
X0,X1,H,Y=-2.0,2.0,2.8,5.6;T_=R_+'/tiles/'
Mb=tmat('Mb',T_+'darkblue.png',.05,1.15,1.05,con=.08);AV=[tmat('Av%d'%i,T_+'av%d.png'%i,.06,1.25,.80,con=.16) for i in range(4)]
Lco=emi('caldo',ledm('Lco',22));Lsl=emi('lastre',ledm('Lsl',16,(1,.80,.58)))
with G('grezzo'):grezzo(X0,X1,H,Y,[])
with G('tubi'):
    for x in(-.9,.0,.9):tube([(x,-.012,H),(x+.01,-.016,1.9),(x,-.012,1.35)],.011,cavo,8)
    for x in(-.9,0,.9):box(x-.05,x+.05,-.02,0,1.25,1.35,flat('scat',(.42,.12,.05),.6))
    for z in(.42,):box(-1.95,1.95,-.012,0,z-.006,z+.006,cavo)
with G('lastre'):
    k=0
    for i,x in enumerate((-1.2,0)):
        z=0
        for h in(1.4,1.4):lastra('lastre','sl',Mb,(x,-.05,z),(1,0,0),(0,0,1),1.2,h,(.0,z/2.8,.86,(z+h)/2.8,0) if i==0 else (.14,1-(z)/2.8,1,1-(z+h)/2.8,0) if 0 else ((1,1-z/2.8,.14,1-(z+h)/2.8,0) if i else 0),.02);z+=h
leg=pbr('leg','smoked_walnut_veneer',1.1,(1,.92,.84),.9,.3,val=1.5,sat=1.0) if os.path.exists(PH+'/t/smoked_walnut_veneer/Diffuse.jpg') else b['noce']
for n,a,c in(('legnoS',X0,-1.24),('legnoD',1.24,X1)):
    with G(n):
        box(a,c,-.05,-.012,0,H,b['nocet']);w=.052;q=int((c-a)/w)
        for i in range(q):box(a+i*w+.009,a+(i+1)*w-.009,-.085,-.05,.0,H,leg,.004,seg=2)
with G('led'):
    for x in(-1.22,1.22):box(x-.006,x+.006,-.040,-.030,0,H,Lsl)
n=[1.0]*4;AVk=[0,2,1,3]
with G('pavimento'):
    y=-Y
    for j in range(5):
        for i in range(4):f=AV[AVk[(i+j*3)%4]];r=(i+j)%2;lastra('pavimento','t',f,(X0+i,y,.012),(1,0,0),(0,1,0),1.0,Y/5,(.0,.0,1,.56,r) if (i*j)%2 else (0,.44,1,1,r))
        y+=Y/5
with G('finito'):intonaco(X0,X1,H,Y,(.27,.26,.25),(.33,.325,.32))
with G('mobile'):
    box(-1.2,1.2,-.50,-.052,.20,.46,leg,.004);box(-1.21,1.21,-.51,-.052,.46,.49,flat('top',(.02,.02,.022),.25),.003)
    for i in range(1,3):box(-1.2+i*.8-.003,-1.2+i*.8+.003,-.503,-.49,.205,.455,black)
    box(-1.1,1.1,-.42,-.40,.188,.20,Lsl)
with G('camino'):
    box(-.95,.95,-.075,-.05,.78,1.22,black,.003);box(-.92,.92,-.077,-.074,.81,1.19,flat('fondo',(.012,.010,.010),.3))
    for i in range(16):ball(-.84+i*.112,-.10,.825,.030,flat('sasso',(.10,.10,.10),.8) if i==0 else D.materials['sasso'],.7)
fire.node_tree.nodes['Emission'].name='EF';fe=fire.node_tree.nodes['EF'].inputs[1];fe.default_value=1.1;[setattr(q,'color',c) for q,c in zip([n for n in fire.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp.elements,((0,0,0,1),(1,.07,0,1),(1,.27,.015,1)))]
fr=fire.node_tree.nodes['fmap'];fr.inputs['Scale'].default_value=(16,1,1.5)
with G('fuoco'):mesh('fiamma',[(-.9,-.092,.82),(.9,-.092,.82),(.9,-.092,1.17),(-.9,-.092,1.17)],[(0,1,2,3)],fire,[(0,0),(1,0),(1,1),(0,1)])
for x in(-.6,0,.6):luce('fuoco',point(x,-.22,.98,7,.09,(1,.48,.16)))
tap=cloth('tap',(.52,.49,.45),(.66,.62,.56),60,.7);boucle=cloth('boucle',(.62,.58,.52),(.80,.76,.69),90,.9)
with G('tavolino'):
    cyl(.30,-1.75,.012,.36,.40,flat('tab',(.085,.050,.032),.4),.012,96);cyl(.30,-1.75,.36,.385,.42,Mb and flat('tv',(.03,.03,.032),.12),.004,96)
    vaso('ceramic_vase_02',.40,-1.68,.385,.24);box(.05,.30,-1.98,-1.80,.385,.41,b['linen'],.003);box(.07,.29,-1.965,-1.815,.41,.432,b['noce'],.003)
with G('poltrona'):posa('modern_arm_chair_01',(-.98,-1.70,.012),.95)
with G('pianta'):lathe([(0,0),(.17,0),(.18,.01),(.215,.36),(.215,.38),(.195,.38),(.19,.34),(0,.34)],1.60,-.62,.012,flat('vasoP',(.05,.05,.055),.45),64);posa1('pachira_aquatica_01',0,(1.60,-.62,.33),.4,1.15)
Lla=emi('lampada',flat('Lla',(1,.95,.88),.6,em=(1,.74,.46),es=7))
with G('lampada'):
    x,y=-1.60,-.75;cyl(x,y,.012,.03,.15,b['gold'],.003,48);cyl(x,y,.03,1.45,.009,b['gold'],0,20);ball(x,y,1.56,.125,Lla)
luce('lampada',point(-1.60,-.75,1.56,26,.13,(1,.74,.46)))
luce('lavoro',area(-.3,-3.8,H-.2,2.2,1.4,150,(.90,.95,1)));luce('lavoro',area(.6,-5.2,1.6,3,1.8,75,(.86,.93,1),(math.pi/2,0,0)))
for x in(-.6,.6):luce('lastre',spot(x,-1.5,H-.12,80,x,0,1.3,62,(1,.93,.86),.9,.04))
luce('caldo',area(0,-3.6,H-.2,2.6,1.8,42,(1,.91,.80)));luce('caldo',area(0,-1.6,H-.12,2.2,.3,14,(1,.88,.74)))
camera(5.0,1.30,2.52,shift=-.085)
A=['grezzo','tubi'];P=['grezzo','lastre'];a1=P+['legnoS'];a2=a1+['legnoD'];Q_=a2+['led'];Q=Q_+['pavimento'];FI=Q+['finito']
W1={'lavoro':1};W2={'lavoro':.4,'lastre':1};E1={'lastre':.9,'caldo':1};E2={**E1,'fuoco':1};E3={**E2,'lampada':1}
m1=FI+['mobile'];m2=m1+['camino'];m2f=m2+['fuoco'];m4=m2f+['tavolino'];m5=m4+['poltrona'];m6=m5+['pianta'];m7=m6+['lampada'];HQ=36
ST={'s0':(A,W1,{},HQ),'s1':(P,W1,{},HQ),'s2':(a1,W1,{},HQ),'s3':(a2,W1,{},HQ),'s3L':(Q_,W2,{},HQ),'s4':(Q,W2,{},HQ),'s5':(FI,E1,{},HQ),'s6':(m1,E1,{},HQ),'s7':(m2,E1,{},HQ),'s7L':(m2f,E2,{},HQ),'s9':(m4,E2,{},HQ),'s10':(m5,E2,{},HQ),'s11':(m6,E2,{},HQ),'s12':(m7,E2,{},HQ),'s12L':(m7,E3,{},HQ*1.8)}
ST.update({**moto('legnoS',a1,W1,(-.0,-1.4,0),'scorre'),**moto('legnoD',a2,W1,(0,-1.4,0),'scorre'),**moto('mobile',m1,E1,(0,-1.1,.0),'scorre'),**moto('camino',m2,E1,(0,-.9,0),'scorre'),**moto('tavolino',m4,E2,(0,0,.55),'cade'),**moto('poltrona',m5,E2,(-1.5,0,0),'scorre'),**moto('pianta',m6,E2,(0,0,.6),'cade'),**moto('lampada',m7,E2,(0,0,.6),'cade')})
esegui(ST,.7)
