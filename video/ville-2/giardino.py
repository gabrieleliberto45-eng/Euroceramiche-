import math,random
LAST=350
CFG=dict(hdr='belfast_sunset_puresky',sky=.34,rot=58,gam=1.2,sat=1.25,exp=.45)
K=[(0,3.4,-16.5,.75, -.5,-3,2.7,20),(2.6,2.3,-11.6,1.15, -.1,0,2.8,20),(5.2,.1,-4.4,1.65, 0,6,2.2,19.5),(7.0,0,.3,1.25, 0,10,1.7,19.5),(8.9,-.6,4.2,.62, .3,12,1.35,19.5),(10.8,-1.9,8.0,.95, .5,12.6,1.3,19.5),(12.8,-3.1,9.3,1.75, .3,12.2,.85,19),(14.6,-3.5,9.9,2.1, .3,12.1,.7,19)]
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def anim(D,t):
    a=math.radians(100)*ss((t-3.3)/2.4);D.objects['dl'].rotation_euler=(0,0,a);D.objects['dr'].rotation_euler=(0,0,-a)
    w=D.materials['fw'].node_tree.nodes;w['wave'].inputs['W'].default_value=t*1.3;w['drift'].inputs[1].default_value=(t*.1,t*.1,0)
    for i in range(4):D.objects[f'jet{i}'].scale=(1,1,1+.05*math.sin(t*9+i*1.7))
def build():
    import lib as L;from lib import box,cyl,wall,archwall,archframe,archfill,archpts,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,pillow,cloth,tiles,slab,pane,sun,world,finish,gold,white,black,led,led2,soft,trav,dark,cushbox,prism,par,ring,D,link,mkwater,curtain,tub,nt
    random.seed(12)
    st=pbr('st','white_stucco',.4,(1,.96,.90),1,.6,val=1.3,sat=.25);inn=pbr('inn','white_stucco',.5,(.93,.95,.90),1,.25,val=1.1,sat=.2);sage=flat('sage',(.33,.40,.32),.55);mold=flat('mold',(.80,.79,.74),.5);lime=pbr('lime','white_plaster_rough_01',.8,(1,.90,.74),.9,.7,val=1.55,sat=.25);gr=pbr('gr','leafy_grass',.4,(.55,1,.45),1,1.2,val=.8);grav=pbr('grav','gravel_floor_02',.5,(1,.95,.86),1,1,val=1.25,sat=.5);oak=pbr('oak','mocha_oak_veneer',.7,(1,.88,.76),.7,.3)
    steel=flat('steel',(.015,.022,.018),.35,.5);crem=cloth('crem',(.70,.64,.54),(.82,.77,.68),75,.6);emer=cloth('emer',(.015,.10,.06),(.025,.15,.09),60,.4);brass=flat('brass',(.78,.55,.26),.18,1);rugm=cloth('rugm',(.62,.58,.48),(.74,.70,.60),40,1);hedge=None;cer=flat('cer',(.86,.85,.82),.15,**{'Coat Weight':.5});gl2=flat('gl2',(.95,.97,.95),.02,**{'Transmission Weight':1.0,'IOR':1.45})
    T=L.tilemat('tile','smeraldo.png',.045,.35,sat=1.28,val=.88)
    fw=mkwater('fw',(.02,.12,.10),(.02,.2,.16),.06,4,.25,.05)
    box(-70,70,-70,60,-.8,-.35,gr);box(-2.6,2.6,-40,-2,-.5,-.33,grav);cylp=cyl(0,-9.5,-.5,-.325,5.0,grav,n=96);box(-7.4,7.4,-2.6,0,-.5,-.02,lime)
    for i in range(2):box(-2.4,2.4,-2.6-.38*(i+1),-2.6-.38*i,-.5,-.02-.11*(i+1),lime,.01)
    # fountain
    cx,cy=0,-9.5
    lathe([(1.95,-.33),(1.95,-.2),(1.88,-.12),(1.88,.18),(2.0,.22),(2.0,.30),(1.72,.30),(1.72,.0),(0,.0)],cx,cy,0,lime,96);o=lathe([(0,.2),(1.73,.2)],cx,cy,0,fw,96)
    lathe([(0,0),(.34,0),(.34,.1),(.17,.22),(.13,.55),(.2,.72),(.5,.86),(.86,1.02),(.9,1.08),(.84,1.08),(.5,.95),(.0,.93)],cx,cy,0,lime,72);lathe([(0,1.04),(.80,1.04)],cx,cy,0,fw,64);lathe([(0,.93),(.12,.95),(.08,1.3),(.12,1.42),(.34,1.52),(.47,1.6),(.48,1.64),(.43,1.63),(0,1.56)],cx,cy,0,lime,64)
    wj=flat('wj',(.85,.95,.95),.05,**{'Transmission Weight':.9,'IOR':1.2})
    for i,(rr,z0,z1) in enumerate(((.90,.2,1.07),(.48,1.05,1.63),(.0,1.6,2.0),(0,0,0))):
        v=[];f=[]
        if i<2:
            for k in range(40):
                a=2*math.pi*k/40+random.random()*.05;c,s=math.cos(a),math.sin(a);w_=.010
                for q in range(6):
                    u=q/5;r=rr+.16*u**.6;z=z1-(z1-z0)*u**1.8;v+=[(r*c-w_*s,r*s+w_*c,z),(r*c+w_*s,r*s-w_*c,z)]
                    if q<5:b=len(v)-2;f.append((b,b+1,b+3,b+2))
        elif i==2:
            for k in range(8):
                a=2*math.pi*k/8;c,s=math.cos(a),math.sin(a)
                for q in range(8):
                    u=q/7;r=.02+.30*u;z=1.6+1.5*u*(1-u)*1.0;v+=[(r*c-.007*s,r*s+.007*c,z),(r*c+.007*s,r*s-.007*c,z)]
                    if q<7:b=len(v)-2;f.append((b,b+1,b+3,b+2))
        else:v=[(0,0,-.3),(.01,0,-.3),(0,.01,-.3)];f=[(0,1,2)]
        o=mesh(f'jet{i}',v,f,wj);o.location=(cx,cy,0)
    # facade
    AR=[(-5.6,1.7,3.9),(-3.1,1.7,3.9),(0,2.5,4.2),(3.1,1.7,3.9),(5.6,1.7,3.9)]
    archwall('x',-7.2,7.2,-.45,0,5.4,AR,st)
    for cx_,w,h in AR:
        archframe('x',cx_,w+.34,h+.17,-.53,-.45,lime,.17)
        if cx_:
            archframe('x',cx_,w,h,-.25,-.18,steel,.055);mesh('g',[(x,-.21,z) for x,z in archpts(cx_,w,h)],[tuple(range(len(archpts(cx_,w,h))))],L.glass)
            box(cx_-.02,cx_+.02,-.25,-.18,0,h-.04,steel);[box(cx_-w/2,cx_+w/2,-.25,-.18,z-.018,z+.018,steel) for z in(.75,1.5,2.25,3.05)]
    box(-7.5,7.5,-.75,.2,5.4,5.62,lime,.02);box(-7.35,7.35,-.62,.2,5.25,5.4,lime,.02);wall('x',-7.2,7.2,-.45,-.1,5.62,9.0,[(-5.0,-3.6,6.3,8.3),(-2.2,-.9,6.3,8.3),(.9,2.2,6.3,8.3),(3.6,5.0,6.3,8.3)],st)
    for a,b in((-5.0,-3.6),(-2.2,-.9),(.9,2.2),(3.6,5.0)):
        pane(a,b,6.3,8.3,-.2);box(a-.1,b+.1,-.53,-.45,8.3,8.45,lime);box(a-.1,b+.1,-.6,-.45,6.18,6.3,lime);box((a+b)/2-.02,(a+b)/2+.02,-.23,-.17,6.3,8.3,steel);box(a,b,-.23,-.17,7.55,7.59,steel);curtain(a,a+.4,.0,.1) if False else None;point((a+b)/2,1.2,7.4,26);box(a,b,2.5,2.6,5.7,8.8,inn)
    box(-7.6,7.6,-.85,.2,9.0,9.3,lime,.03);box(-7.2,7.2,-.45,16,8.9,9.05,st);box(-7.2,-6.8,0,16,0,9,st);box(6.8,7.2,0,16,0,9,st)
    for x in(-7.0,-4.35,-1.75,1.75,4.35,7.0):box(x-.22,x+.22,-.56,-.45,0,5.25,lime,.01);box(x-.27,x+.27,-.60,-.45,0,.35,lime,.01);box(x-.27,x+.27,-.60,-.45,5.0,5.25,lime,.01)
    # double door (steel+glass) - arch halves hinged
    for s,nm in((-1,'dl'),(1,'dr')):
        A=[p for p in archpts(0,2.4,4.14) if (p[0]*s>=-1e-6)];B=[p for p in archpts(0,2.24,4.06) if (p[0]*s>=.05)]
        hx=s*1.2;sh=lambda P:[(x-hx,z) for x,z in P]
        F=[prism(sh([(x,z) for x,z in archpts(0,2.4,4.14) if x*s>0]+[(x,z) for x,z in archpts(0,2.26,4.07) if x*s>0][::-1]),'x',-.03,.03,steel),box(min(-hx,-hx+s*.06),max(-hx,-hx+s*.06),-.03,.03,0,4.12,steel)]
        F+=[box(min(-hx,0),max(-hx,0),-.025,.025,z-.018,z+.018,steel) for z in(.05,.8,1.55,2.3,3.05)];F.append(box(-hx/2-.012,-hx/2+.012,-.02,.02,0,3.9,steel));q=[(x-hx,0,z) for x,z in archpts(0,2.36,4.12) if x*s>0]+[(-hx,0,4.12),(-hx,0,0)];F.append(mesh('dg',q,[tuple(range(len(q)))],L.glass));xh=-hx+s*.10;F.append(box(xh-.012,xh+.012,-.09,-.03,.95,1.7,brass))
        par(F,nm,(hx,-.2,0))
    # interior hall y0..7 , dining y7.4..16
    box(-6.9,6.9,-.5,16,-.4,-.004,dark);tiles('floor',(-6.9,-.5,0),(1,0,0),(0,1,0),23,14,T)
    box(-6.8,6.8,0,16,5.2,5.4,inn);box(-6.8,-6.7,0,16,0,5.2,inn);box(6.7,6.8,0,16,0,5.2,inn)
    archwall('x',-6.8,6.8,7.0,7.4,5.2,[(0,4.4,4.4),(-4.7,1.7,3.6),(4.7,1.7,3.6)],inn);archframe('x',0,4.7,4.55,6.95,7.0,mold,.15)
    archwall('x',-6.8,6.8,15.6,16,5.2,[(-4.2,1.9,4.0),(-1.4,1.9,4.0),(1.4,1.9,4.0),(4.2,1.9,4.0)],inn)
    for cx_ in(-4.2,-1.4,1.4,4.2):
        archframe('x',cx_,1.9,4.0,15.75,15.82,steel,.05);box(cx_-.018,cx_+.018,15.75,15.82,0,3.95,steel);[box(cx_-.95,cx_+.95,15.75,15.82,z-.016,z+.016,steel) for z in(.75,1.5,2.25,3.05)]
        mesh('g',[(x,15.8,z) for x,z in archpts(cx_,1.9,4.0)],[tuple(range(len(archpts(cx_,1.9,4.0))))],L.glass)
    # cornice, panels
    for y0,y1 in((0,7.0),(7.4,15.6)):
        for s in(-1,1):
            x=s*6.7;box(min(x,x-s*.12),max(x,x-s*.12),y0,y1,5.0,5.2,mold,.02);box(min(x,x-s*.03),max(x,x-s*.03),y0,y1,0,.18,mold);n=3;w=(y1-y0)/n
            for i in range(n):
                a,b=y0+i*w+.25,y0+(i+1)*w-.25
                for c,d,e,f_ in((a,b,.45,.49),(a,b,4.5,4.54),(a,a+.04,.45,4.54),(b-.04,b,.45,4.54)):box(min(x,x-s*.03),max(x,x-s*.03),c,d,e,f_,mold)
        box(-6.7,6.7,y0,y0+.1,5.0,5.2,mold);box(-6.7,6.7,y1-.1,y1,5.0,5.2,mold)
    for y in(1.6,5.4):
        for x in(-2.15,2.15):
            lathe([(.0,0),(.34,0),(.34,.1),(.28,.16),(.30,.2),(.24,.26),(.215,2.6),(.20,4.7),(.25,4.75),(.25,4.8),(.34,4.95),(.34,5.2)],x,y,0,cer,64);lathe([(.247,.26),(.252,.30),(.247,.34)],x,y,0,brass);lathe([(.205,4.62),(.215,4.66),(.205,4.70)],x,y,0,brass)
    load('Chandelier_03','dining_chair_02','ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','brass_vase_02','brass_vase_04','ClassicConsole_01','ornate_mirror_01','potted_plant_02','calathea_orbifolia_01','potted_plant_04','pachira_aquatica_01','island_tree_01','island_tree_02','island_tree_03','tree_small_02','shrub_01','shrub_02','shrub_03','shrub_04','grass_medium_02','fern_02','marble_bust_01','wooden_bowl_01','brass_candleholders','horse_statue_01','antique_ceramic_vase_01')
    for s in(-1,1):
        x=s*6.3;box(min(x,s*6.68),max(x,s*6.68),2.4,4.6,.74,.80,trav,.01);[box(min(s*6.36,s*6.4),max(s*6.36,s*6.4),y,y+.04,0,.74,brass) for y in(2.5,4.46)];put('marble_bust_01',(s*6.45,3.5,.80),-s*math.pi/2,.55);put('ceramic_vase_02',(s*6.45,2.8,.80),0,.36)
        put('island_tree_02',(s*5.7,6.2,.5),s,2.6);lathe([(0,0),(.28,0),(.40,.28),(.42,.5),(.37,.5),(.36,.46),(0,.46)],s*5.7,6.2,0,trav)
    # dining: round marble table
    tx,ty=.5,12.0
    lathe([(0,0),(.62,0),(.60,.04),(.34,.16),(.26,.42),(.34,.66),(.55,.72),(0,.72)],tx,ty,0,brass,72);lathe([(0,.72),(1.36,.72),(1.40,.735),(1.40,.755),(1.37,.77),(0,.77)],tx,ty,0,flat('mt',(.75,.73,.68),.08,**{'Coat Weight':.4}),96)
    for i in range(8):
        a=2*math.pi*i/8+.2;tub(tx+1.75*math.cos(a),ty+1.75*math.sin(a),a-math.pi/2,emer if i%1==0 else crem);e=[o for o in D.objects if o.name.startswith('tub') and o.type=='EMPTY'][-1];e.scale=(.82,.82,1.02)
        px,py=tx+1.02*math.cos(a),ty+1.02*math.sin(a);lathe([(0,0),(.09,0),(.155,.018),(.15,.02),(.085,.006),(0,.006)],px,py,.771,cer,40);lathe([(.105,.02),(.108,.025),(.0,.021)],px,py,.771,brass,32)
        gx,gy=tx+.78*math.cos(a+.17),ty+.78*math.sin(a+.17);lathe([(0,0),(.035,0),(.034,.004),(.005,.01),(.004,.10),(.03,.13),(.042,.18),(.034,.24),(.032,.24),(.040,.18),(.028,.133),(0,.115)],gx,gy,.771,gl2,28)
    put('ceramic_vase_04',(tx,ty,.771),0,.34);put('island_tree_01',(tx,ty,1.02),1,.75);put('brass_vase_04',(tx+.35,ty-.1,.771),0,.16);put('ceramic_vase_01',(tx-.32,ty+.15,.771),0,.2)
    # ring chandelier with globes
    for k,(r_,z,n_) in enumerate(((1.15,2.75,14),(.72,3.2,9),(.36,3.6,5))):
        lathe([(r_-.012,-.02),(r_+.012,-.02),(r_+.012,.02),(r_-.012,.02),(r_-.012,-.02)],tx,ty,z,brass,96)
        for i in range(n_):a=2*math.pi*i/n_;ball(tx+r_*math.cos(a),ty+r_*math.sin(a),z+.075,.055,L.globe)
        for a in(.3,2.4,4.5):cyl(tx+r_*math.cos(a),ty+r_*math.sin(a),z,5.2,.004,brass,n=8)
        point(tx,ty,z,48,.4)
    lathe([(0,0),(.2,0),(.18,.05),(0,.06)],tx,ty,5.14,brass)
    for y in(3.5,):
        for k,(r_,z) in enumerate(((.62,3.7),(.36,4.05))):
            lathe([(r_-.012,-.02),(r_+.012,-.02),(r_+.012,.02),(r_-.012,.02),(r_-.012,-.02)],0,y,z,brass,72);[ball(r_*math.cos(2*math.pi*i/8),y+r_*math.sin(2*math.pi*i/8),z+.07,.05,L.globe) for i in range(8)];[cyl(r_*math.cos(a),y+r_*math.sin(a),z,5.2,.004,brass,n=8) for a in(.3,2.4,4.5)]
        point(0,y,3.8,60,.3)
    # sideboard sage
    box(6.05,6.68,9.4,13.6,.12,.92,sage,.01);box(6.0,6.69,9.35,13.65,.92,.96,trav,.008);[box(6.035,6.05,9.45+i*.83,9.45+i*.83+.80,.16,.88,sage,.004) for i in range(5)];[ball(6.02,10.2+i*.83,.62,.018,brass) for i in range(4)];put('brass_vase_02',(6.4,10,.96),0,.45);put('ceramic_vase_01',(6.4,12.9,.96),0,.4);put('antique_ceramic_vase_01',(6.4,11.6,.96),0,.36)
    for x in(-5.75,5.85):put('pachira_aquatica_01',(x,14.8,0),x,2.3)
    for cx_ in(-5.35,-2.8,2.8,5.35):pass
    curtain(-6.6,-5.3,15.45,4.9);curtain(-3.15,-2.45,15.45,4.9);curtain(-.35,.35,15.45,4.9);curtain(2.45,3.15,15.45,4.9);curtain(5.3,6.6,15.45,4.9)
    # garden: hedges, topiary, trees
    hg=pbr('hg','leafy_grass',1.1,(.55,.85,.5),1,1.6,val=.75)
    from mathutils import noise,Vector
    def topi(x,y,z,r,sz=1):
        o=ball(x,y,z,r,hg,sz);m=o.modifiers.new('s','SUBSURF');m.levels=2;m.render_levels=2;tex=L.bpy.data.textures.get('tp') or L.bpy.data.textures.new('tp','CLOUDS');tex.noise_scale=.07;d=o.modifiers.new('d','DISPLACE');d.texture=tex;d.strength=.09
    for x,y,r in((-3.7,-3.5,.55),(3.7,-3.5,.55),(-6,-4.2,.7),(6,-4.2,.7),(-4.4,-6.0,.42),(4.6,-6.0,.42),(5.6,-8.5,.6),(-5.6,-8.5,.6),(5.0,-13,.5),(-5,-13,.6)):topi(x,y,-.35+r*.85,r)
    for x in(-1.95,1.95):lathe([(0,0),(.24,0),(.2,.06),(.32,.5),(.36,.54),(.32,.56),(.29,.5),(0,.5)],x,-1.3,-.02,lime);topi(x,-1.3,.90,.40);cyl(x,-1.3,.5,1.7,.025,oak,n=10);topi(x,-1.3,1.72,.28)
    for s in(-1,1):
        for i in range(7):put(('shrub_01','shrub_03','fern_02','grass_medium_02')[i%4],(s*(3.3+random.random()*3),-17+i*1.9,-.35),i,random.uniform(.4,.8),k=i)
    for x,y,h,r in((-8.6,-7,7,1),(9.2,-6,7.5,3),(-9.8,-14,7.5,2),(9.4,-15,8,5),(-11,-1,8,4),(12,0,8.5,0),(-15,-9,9,1),(15,-10,9,3)):put(('tree_small_02','island_tree_02','island_tree_01')[int(abs(x*7))%3],(x,y,-.4),r,h)
    for i in range(9):put(('tree_small_02','island_tree_02')[i%2],(-16+i*4+random.uniform(-1,1),24+random.uniform(-2,3),-.5),i,random.uniform(7,9))
    for i in range(6):topi(-7+i*2.8,18.6,.1,.65)
    # light
    sun(218,24,6.0,(1,.80,.56),1.2)
    area(0,3.5,5.1,8,5,130,(1,.92,.80));area(0,11.5,5.1,9,6,170,(1,.92,.80));area(0,17,3,12,4,120,(.9,.96,1),rot=(math.radians(80),0,math.pi)) if False else None
    for x,y in((-4.5,3.5),(4.5,3.5),(-4,9.5),(-4,13),(4.6,9.5)):spot(x,y,5.1,50,x,y,0,45)
    world(CFG['hdr']);finish('giardino')
if __name__=='__main__':build()
