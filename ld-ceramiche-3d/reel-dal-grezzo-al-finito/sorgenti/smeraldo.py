NOME='smeraldo';exec(open('/tmp/claude-0/s/937815556084/scratchpad/ld/reel/base.py').read())
X0,X1,H,Y=-1.55,1.55,2.6,4.6;PY=-1.30;XS=.35;T_=R_+'/tiles/';N_=R_+'/ld/nuove/'
Msm=tmat('Msm',T_+'smeraldo.png',.05,1.28,.80,con=.14);Mnq=tmat('Mnq',N_+'marquinia.png',.07,1,1.25);Mfl=tmat('Mfl',N_+'marquinia.png',.10,1,1.35)
with G('grezzo'):
    grezzo(X0,X1,H,Y,[(-1.06,.58),(-.18,.58)])
    box(0,0,0,0,0,0,black)
with G('tubi1'):tubo_rame([(-.62,-.012,2.6),(-.60,-.03,2.1),(-.62,-.05,1.9)],.006);tubo_rame([(-1.13,-.012,.6),(-1.13,-.014,1.4),(-1.13,-.012,2.6)],.010);tubo_rame([(-.25,-.012,.6),(-.25,-.014,1.4),(-.25,-.012,2.6)],.010)
with G('tubi2'):
    tubo_rame([(.95,-.02,1.17),(.95,-.02,1.7),(.95,-.02,2.6)])
    for d,m in((-.05,rosso),(.05,blug)):c=cyl(0,0,0,.075,.012,rame,0,20);c.rotation_euler=(math.pi/2,0,0);c.location=(.95+d,-.037,1.13)
_U=[(0,0,0),(.46,.47,1),(.02,.45,1),(.44,.03,0),(.22,.24,1),(.46,.22,0),(.0,.24,0),(.24,.0,1),(.2,.47,0),(.45,.45,0),(.05,.05,1),(.4,.1,1)]
uvm=lambda i,j:(lambda q:(q[0],q[1],q[0]+.54,q[1]+.53,q[2]))(_U[(i*5+j*3+(i*j)%2*2)%12])
with G('parete'):griglia('parete',Mnq,(X0,-.012,0),(1,0,0),(0,0,1),[(XS-X0)/3]*3,[1.3,1.3],uvm)
with G('lastra'):
    h=[.80,.80,1.0];z=0
    for k in h:lastra('lastra','sl',Msm,(XS+.035,-.045,z),(1,0,0),(0,0,1),X1-XS-.07,k,(0,z/2.6,1,(z+k)/2.6,0),.02);z+=k
with G('pavimento'):
    griglia('pavimento',Mfl,(X0,-Y,.012),(1,0,0),(0,1,0),[(XS-X0)/3]*3,[Y/4]*4,uvm);griglia('pavimento',Mfl,(XS,-Y,.012),(1,0,0),(0,1,0),[(X1-XS)/2]*2,[(Y+PY)/3]*3,uvm)
piat=pbr('piat','grey_plaster_02',1.2,(.40,.385,.36),.55,.8,val=1.0,sat=.3)
with G('piatto'):
    box(XS+.004,X1-.004,PY+.004,-.046,0,.040,piat,.006);box(.95-.30,.95+.30,-.20,-.13,.039,.0425,bronze,.001);box(.95-.285,.95+.285,-.185,-.145,.0425,.0432,black)
Lsl=emi('verde',ledm('Lsl',9,(1,.92,.80)));Lco=emi('gola',ledm('Lco',30));Lni=emi('gola',ledm('Lni',9))
side=flat('side',(.36,.335,.30),.75);ceil=flat('ceil',(.36,.32,.28),.75)
with G('led'):   # profili luminosi attorno alla lastra
    for x in(XS+.012,X1-.012):box(x-.005,x+.005,-.020,-.012,.04,H,Lsl)
with G('finito'):
    box(X0,X0+.012,-Y,-.012,.012,H,side);box(X1-.012,X1,-Y,-.012,.012,H,side)
    box(X0,X1,-Y,-Y+.012,.012,H,side);box(-.5,.5,-Y+.012,-Y+.05,.012,2.15,flat('porta',(.16,.09,.05),.4));box(X0,X1,-Y,-.20,H-.10,H-.085,ceil);box(X0+.02,X1-.02,-.215,-.20,H-.10,H-.04,ceil);box(X0+.02,X1-.02,-.19,-.17,H-.05,H-.035,Lco)
    for y in(-1.4,-2.8):box(-.95,.95,y-.012,y+.012,H-.102,H-.099,black)
    # nicchia nella parete della doccia
    box(X1-.03,X1-.010,-1.05,-.45,.98,1.34,bronze);box(X1-.034,X1-.012,-1.03,-.47,1.0,1.32,Mnq);box(X1-.036,X1-.030,-1.0,-.50,1.300,1.312,Lni)
i0=len(F)
with G('mobile',(-.61,-1.212,0)):
    i0=len(F);noce()
    kill=F[-3:];[D.objects.remove(q[0],do_unlink=True) for q in kill];del F[-3:]
sp=[q[0] for q in F[i0:]]
# lo specchio e' un gruppo a se'
def sposta(objs,da,a,led_=None):
    e,new,l=GR[da][0]
    for o in objs:new.remove(o)
    e2=link(D.objects.new('G_'+a,None));e2.location=l
    bpy.context.view_layer.update();MW=[o.matrix_world.copy() for o in objs]
    for o,m in zip(objs,MW):o.parent=e2;o.matrix_parent_inverse=Matrix();bpy.context.view_layer.update();o.matrix_world=m
    GR[a]=[(e2,objs,l)]
bpy.context.view_layer.update()
mir=[o for o in GR['mobile'][0][1] if o.type=='MESH' and o.data.materials and (o.data.materials[0]==b['mirror'] or (o.data.materials[0]==b['led'] and max((o.matrix_world@v.co).z for v in o.data.vertices)>1.5))]
Lsp=emi('specchio',ledm('Lsp',30))
for o in mir:
    if o.data.materials[0]==b['led']:o.data.materials[0]=Lsp
Lso=emi('specchio',ledm('Lso',16))
for o in GR['mobile'][0][1]:
    if o.type=='MESH' and o.data.materials and o.data.materials[0]==b['led']:o.data.materials[0]=Lso
def cx(o):P=[(o.matrix_world@Vector(c)) for c in o.bound_box];return (min(p.x for p in P)+max(p.x for p in P))/2,min(p.z for p in P),max(p.z for p in P)
acc=[o for o in GR['mobile'][0][1] if o.type in('MESH','CURVE') and o not in mir and abs(cx(o)[0]+.61)<.17 and .90<cx(o)[1] and cx(o)[2]<1.35]
sposta(mir,'mobile','specchio');sposta(acc,'mobile','oggetti')
GR['specchio'][0][0].location.y-=.035;GR['specchio'][0]=(GR['specchio'][0][0],mir,GR['specchio'][0][0].location.copy());
Lfr=emi('specchio',ledm('Lfr',5,(1,.80,.58)))
bpy.context.view_layer.update();P_=[o.matrix_world@v.co for o in mir if o.data.materials[0]==b['mirror'] for v in o.data.vertices];x0,x1,y0,z0,z1=min(p.x for p in P_),max(p.x for p in P_),min(p.y for p in P_),min(p.z for p in P_),max(p.z for p in P_);i_=.028;w_=.009
b4=[o for o in D.objects];fr_=[box(x0+i_,x1-i_,y0-.0015,y0-.0005,z,z+w_,Lfr) for z in(z0+i_,z1-i_-w_)]+[box(x,x+w_,y0-.0015,y0-.0005,z0+i_,z1-i_,Lfr) for x in(x0+i_,x1-i_-w_)]
e_=GR['specchio'][0][0]
for o in fr_:o.parent=e_;o.matrix_parent_inverse=e_.matrix_world.inverted();mir.append(o)
with G('doccia'):
    x,y=.95,-.72;zt=H-.10;box(x-.19,x+.19,y-.19,y+.19,zt-.022,zt+.004,bronze,.003);box(x-.175,x+.175,y-.175,y+.175,zt-.025,zt-.021,flat('ug',(.10,.07,.05),.5,1))
    box(x-.055,x+.055,-.062,-.045,1.02,1.28,bronze,.004)
    for z in(1.09,1.21):c=cyl(0,0,0,.035,.021,b['bronze'],.002,32);c.rotation_euler=(math.pi/2,0,0);c.location=(x,-.062,z)
    cyl(x-.32,-.09,.95,1.65,.009,b['bronze'],0,20)
    for z in(.97,1.63):tb([(x-.32,-.09,z),(x-.32,-.045,z)],.008,'bronze')
    tb([(x-.32,-.12,1.42),(x-.32,-.16,1.54),(x-.32,-.21,1.62)],.010,'bronze');c=cyl(0,0,-.010,.010,.055,b['bronze'],.003,40);c.rotation_euler=(-.9,0,0);c.location=(x-.32,-.235,1.635)
    tb([(x-.32,-.12,1.41),(x-.36,-.13,1.05),(x-.27,-.14,.66),(x-.13,-.10,.62),(x-.04,-.07,.85),(x-.02,-.05,1.04)],.006,'bronze')
vt,n_,b_=nt('vt');n_.nodes.remove(b_);o_=n_.nodes['Material Output'];tr=n_.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.94,.965,.955,1);gl=n_.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=0;fr=n_.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.45;mx=n_.nodes.new('ShaderNodeMixShader');n_.links.new(fr.outputs[0],mx.inputs[0]);n_.links.new(tr.outputs[0],mx.inputs[1]);n_.links.new(gl.outputs[0],mx.inputs[2]);n_.links.new(mx.outputs[0],o_.inputs[0])
edge=flat('edge',(.25,.42,.36),.15,0,em=(.35,.7,.55),es=.05)
with G('vetro1'):
    pane(-1.28,-.05,.05,2.22,XS+.03,'y',vt);box(XS+.024,XS+.036,-1.29,-1.28,.05,2.22,edge);box(XS+.022,XS+.038,-1.285,-.05,.040,.055,bronze);box(XS+.024,XS+.036,-1.30,-.05,2.215,2.225,edge)
with G('vetro2'):
    pane(XS+.03,XS+.62,.05,2.22,-1.28,'x',vt);box(XS+.615,XS+.625,-1.286,-1.274,.05,2.22,edge);box(XS+.03,XS+.62,-1.288,-1.272,.040,.055,bronze);box(XS+.03,XS+.62,-1.286,-1.274,2.215,2.225,edge)
with G('arredo'):
    c=cyl(-1.22,-1.75,.012,.45,.17,b['walnut'],.02,48);telo(-1.22,-1.75,.45,.21)
with G('nicchia'):
    for y_,h_,m_ in((-.92,.19,'ambra'),(-.82,.15,'white'),(-.60,.17,'white')):bott(X1-.07,y_,1.0,h_,.030,m_)
load('potted_plant_01') if 0 else None
# luci
luce('lavoro',area(-.2,-3.2,H-.25,1.8,1.2,95,(.90,.95,1)));luce('lavoro',area(.6,-4.2,1.5,2.4,1.6,50,(.86,.93,1),(math.pi/2,0,0)))
luce('verde',area((XS+X1)/2,-.30,H-.13,1.0,.05,24,(1,.96,.88),(.62,0,0)));luce('verde',spot(.95,-1.5,H-.13,105,.95,0,.95,58,(1,.96,.90),.9,.04))
for x in(-1.05,-.2):luce('gola',spot(x,-1.0,H-.12,60,x,-.1,.7,50,(1,.80,.58),.8,.03))
luce('gola',area(0,-3.3,H-.2,2,1.4,26,(1,.80,.60)))
camera(4.0,1.32,2.0,shift=-.085)
A=['grezzo','tubi1','tubi2'];P=['grezzo','tubi2','parete'];Q_=['grezzo','parete','lastra','led'];QP=Q_+['piatto'];Q=QP+['pavimento'];FI=Q+['finito'];W1={'lavoro':1};W2={'lavoro':.45,'verde':.60};E1={'verde':.50,'gola':2.0,'lavoro':.18};E2={**E1,'specchio':1}
m1=FI+['mobile'];m2=m1+['specchio'];m3=m2+['oggetti','nicchia'];m4=m3+['doccia'];m5=m4+['vetro1'];m6=m5+['vetro2'];m7=m6+['arredo']
HQ=36;ST={'s0':(A,W1,{},HQ),'s1':(P,W1,{},HQ),'s2':(Q_,W1,{},HQ),'s2L':(Q_,W2,{},HQ),'s2P':(QP,W2,{},HQ),'s3L':(Q,W2,{},HQ),'s4':(FI,E1,{},HQ),'s5':(m1,E1,{},HQ),'s6':(m2,E1,{},HQ),'s6L':(m2,E2,{},HQ),'s7':(m3,E2,{},HQ),'s8':(m4,E2,{},HQ),'s9':(m5,E2,{},HQ),'s10':(m6,E2,{},HQ),'s11':(m7,E2,{},HQ*1.8)}
ST.update({**moto('piatto',QP,W2,(0,0,.55),'cade'),**moto('mobile',m1,E1,(0,-1.1,.10),'scorre'),**moto('specchio',m2,E1,(0,-.9,0),'scorre'),**moto('oggetti',m3,E2,(0,0,.32),'cade'),**moto('doccia',m4,E2,(0,-.7,0),'scorre'),**moto('vetro1',m5,E2,(0,-1.7,0),'scorre'),**moto('vetro2',m6,E2,(-1.5,0,0),'scorre'),**moto('arredo',m7,E2,(0,0,.6),'cade')})
esegui(ST,.85)
