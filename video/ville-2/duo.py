import math,random
LAST=350
CFG=dict(hdr='belfast_sunset_puresky',sky=.55,rot=0,gam=1.2,sat=1.1,exp=.62)
K=[(0,-9.5,-22.5,3.4, .8,0,2.1,24),(2.8,-3.0,-13.6,1.5, .2,2,2.2,21),(5.0,.35,-5.0,1.4, 0,8,2.0,20),(6.9,1.35,.5,1.0, -2.1,6.6,1.2,19.5),(8.9,-.9,4.6,.95, .8,13,1.05,19.5),(10.6,0,9.0,1.2, .2,18,1.0,19.5),(12.6,2.1,12.6,1.5, -.7,19.6,.85,19),(14.6,2.9,13.1,1.72, -.9,19.6,.62,19)]
from lib2 import ss,fireanim,wavewater
def fix(t,v):
    # keeps the camera inside the doorway (the spline overshoots into the jamb between 5 and 9 s)
    q=lambda x:(lambda u:u*u*u*(u*(6*u-15)+10))(min(1,max(0,x)));b=q((t-4.6)/1.6)*(1-q((t-6.9)/2.1));v=list(v);v[0]-=.98*b;v[3]-=.35*b;return v
def anim(D,t):
    D.objects['door'].rotation_euler=(0,0,math.radians(94)*ss((t-3.1)/2.4))
    wavewater(D,'pond',t,.28,.03,.05);fireanim(D,t)
    for i in range(3):D.lights[f'fl{i}'].energy=(46,46,40)[i]*(1+.12*math.sin(t*9+i*2)+.08*math.sin(t*23+i))
def build():
    import lib as L,lib2 as Q
    from lib2 import (box,cyl,wall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,pillow,cloth,tub,pane,world,finish,gold,white,black,bronze,led,led2,soft,dark,cushbox,par,ring,D,link,nt,fluted,mkwater,waterplane,
        faces,tilesm,slabm,csofa,roundtable,flames,firelight,bottle,boxes,sup,ext,sweep,arcpath,rrect)
    random.seed(17);R=random.Random(8)
    G=faces('gr',9,.045,.35,sat=1.0,val=1.12);A=faces('av',4,.045,.35,sat=1.12,val=.95)
    stone=pbr('stone','stacked_stone_wall',.35,(.62,.64,.68),.9,1,val=.55,sat=.35);conc=pbr('conc','brushed_concrete',.35,(.80,.82,.86),.8,.4,val=.36,sat=.3);pav=pbr('pav','rectangular_paving',.4,(.75,.78,.85),.5,.5,val=.5,sat=.3);gr=pbr('gr','leafy_grass',.4,(.50,.72,.45),1,1,val=.55)
    wal=pbr('wal','smoked_walnut_veneer',.7,(.92,.86,.80),.7,.3,rot=(0,math.pi/2,0),val=.55,sat=.62);walh=pbr('walh','smoked_walnut_veneer',.7,(.92,.86,.80),.6,.3,val=.55,sat=.62);metal=flat('metal',(.020,.019,.019),.36,.75);warm=flat('warm',(1,1,1),em=(1,.80,.55),es=9);ox=flat('ox',(.13,.012,.018),.40,**{'Coat Weight':.2});crem=cloth('crem',(.70,.66,.60),(.84,.80,.74),85,.9);gd=flat('gd',(.80,.58,.30),.18,1);smoke=flat('smoke',(.03,.03,.034),.05,**{'Coat Weight':.6})
    Q.nosample(L.fire)
    # ---- forest court
    box(-90,90,-70,80,-.8,-.10,gr);pond=mkwater('pond',(.004,.014,.016),(.01,.05,.06),.02,.8,.08,.05,.01);waterplane(-14,-1.75,-20,-1.6,-.05,pond);box(-14.2,-1.55,-20.2,-20,-.4,.02,metal);box(-14.2,-14,-20.2,-1.4,-.4,.02,metal);box(-14.2,-1.55,-1.6,-1.4,-.4,.02,metal);box(-1.75,-1.55,-20.2,-1.4,-.4,.02,metal);box(-1.77,-1.755,-20,-1.6,-.045,-.03,warm)
    box(-1.5,3.6,-40,-.4,-.3,.0,pav)
    for i in range(10):box(-1.5,3.6,-19+i*1.9,-18.985+i*1.9,.0,.003,warm)
    # rising side wall with linear fire
    box(4.2,4.7,-19,-.6,-.2,.62,conc,.01);box(4.25,4.65,-18.6,-1.2,.62,.64,metal);flames(-17.5,-2.2,4.42,.62,.42,2,'y');firelight('fl0',3.9,-13,1.1,46);firelight('fl1',3.9,-6,1.1,46)
    # ---- monolith
    wall('x',-15,16,-.7,.0,0,4.9,[(-1.35,1.35,0,4.2)],stone);box(-15.2,16.2,-.8,22,4.9,5.15,conc);box(-15.2,16.2,-.815,-.8,4.93,4.96,warm)
    slabm((-1.35,-.7,0),(0,1,0),(0,0,1),.72,4.2,A,3);slabm((1.35,0,0),(0,-1,0),(0,0,1),.72,4.2,A,4);box(-1.35,1.35,-.7,0,4.18,4.2,metal)
    for x in(-1.36,1.345):box(x,x+.015,-.715,-.70,0,4.2,warm)
    box(-1.36,1.36,-.715,-.70,4.2,4.215,warm)
    par([box(-.32,1.70,-.05,.05,.015,4.16,metal,.004),box(1.42,1.46,-.12,-.05,.4,3.6,gd),box(1.42,1.46,.05,.12,.4,3.6,gd)],'door',(-1.0,-.12,0))
    # upper floating volume with bronze fins
    box(-9,12,1.6,13,5.9,6.15,metal,.01);box(-9,12,1.6,13,8.9,9.2,metal,.01);box(-7,10,4,11,5.15,5.9,conc);box(-9,12,1.585,1.6,5.93,5.96,warm);pane(-8.9,11.9,6.15,8.9,1.75);box(-9,12,5.2,5.4,6.15,8.9,walh);area(1.5,3.5,8.8,19,2.6,210,(1,.80,.55))
    for i in range(71):box(-8.95+i*.297,-8.92+i*.297,1.60,1.86,6.15,8.9,bronze)
    # ---- gallery: ivory floor, grey walls   x-3.2..3.2 y0..11 h4.5
    box(-3.3,3.3,-.72,11.1,-.4,-.004,flat('gl',(.58,.53,.45),.7));tilesm('fA',(-3.3,-.70,0),(1,0,0),(0,1,0),11,10,A,9,W=6.6,H=11.76)
    for s in(-1,1):
        x=3.2*s;box(min(x,x+.3*s),max(x,x+.3*s),0,11.4,0,4.6,dark)
        slabm((x-.004*s,11.05 if s<0 else .0,0),(0,-1 if s<0 else 1,0),(0,0,1),11.05,4.5,G,20+s);box(x-.05*s-.012,x-.05*s+.012,.05,11,.0,.012,warm);box(*sorted((x-.36*s,x-.34*s)),.05,11,4.40,4.42,warm)
        area(x-.40*s,5.5,4.38,.12,10.6,260,(1,.95,.89),rot=(0,math.radians(18)*-s,0))
    box(-3.2,3.2,0,11.4,4.5,4.6,metal);box(-2.8,2.8,.05,11.05,4.36,4.44,flat('cg',(.22,.21,.20),.7))
    wall('x',-3.2,3.2,.0,.12,0,4.5,[(-1.35,1.35,0,4.2)],metal)
    # portal to the lounge
    wall('x',-9,9,11.05,11.4,0,4.6,[(-1.9,1.9,0,3.6)],metal)
    for x in(-1.9,1.84):box(x,x+.06,10.98,11.47,0,3.6,gd)
    box(-1.9,1.9,10.98,11.47,3.54,3.6,gd);box(-1.84,1.84,11.0,11.45,3.525,3.54,warm);box(-1.9,1.9,11.0,11.09,-.003,.004,gd)
    load('horse_head','lion_head','marble_bust_01','ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','brass_vase_04','brass_goblets','wine_bottles_01','fir_sapling_medium','boulder_01','rock_moss_set_01','grass_medium_02','fern_02','shrub_04','island_tree_01','chess_set','bar_chair_round_01','namaqualand_boulder_04','bronze_ray_statue','potted_plant_04')
    for x,y,a,h,r in((-2.35,3.6,'marble_bust_01',.78,.7),(2.35,6.2,'horse_head',.72,-2.3),(-2.35,8.8,'bronze_ray_statue',.7,.6)):
        box(x-.24,x+.24,y-.24,y+.24,0,1.02,metal,.004);box(x-.22,x+.22,y-.22,y+.22,0,.008,warm);put(a,(x,y,1.02),r,h);spot(x*.45,y-1.0,4.3,420,x,y,1.4,22,(1,.95,.89))
    # ---- lounge bar: grey floor, ivory walls   x-8..8 y11.4..21 h4.3
    box(-8.2,8.2,11.09,21.2,-.4,-.004,dark);tilesm('fB',(-8.1,11.09,0),(1,0,0),(0,1,0),27,9,G,14,W=16.2,H=10)
    box(-8.2,8.2,11.4,21.2,4.3,4.6,flat('cb',(.26,.25,.24),.75));box(-8.2,8.2,20.95,21.2,0,4.3,dark)
    slabm((-8.0,20.945,0),(1,0,0),(0,0,1),4.6,4.3,A,31);slabm((3.4,20.945,0),(1,0,0),(0,0,1),4.6,4.3,A,32);area(-5.7,20.5,4.2,4.4,.12,70,(1,.94,.86),rot=(math.radians(16),0,0));area(5.7,20.5,4.2,4.4,.12,70,(1,.94,.86),rot=(math.radians(16),0,0))
    # bottle wall
    box(-3.4,3.4,20.60,20.95,0,4.3,walh);box(-3.4,3.4,20.40,20.95,0,.9,walh);box(-3.45,-3.40,20.3,20.96,0,4.3,gd);box(3.40,3.45,20.3,20.96,0,4.3,gd)
    glb=[flat(f'bt{i}',c,.05,**{'Coat Weight':.8,'Transmission Weight':.0}) for i,c in enumerate(((.012,.03,.014),(.24,.085,.012),(.03,.008,.008),(.42,.24,.06),(.20,.24,.26)))];foil=[flat(f'fo{i}',c,.3,.8) for i,c in enumerate(((.6,.42,.18),(.18,.01,.015),(.03,.03,.03)))];lab=[flat(f'lb{i}',c,.7) for i,c in enumerate(((.75,.71,.62),(.05,.05,.055),(.55,.42,.22)))]
    for z in(1.25,1.85,2.45,3.05,3.62):
        box(-3.38,3.38,20.30,20.62,z,z+.025,gd);box(-3.36,3.36,20.585,20.598,z+.03,z+.045,warm)
        x=-3.22
        while x<3.25:
            if R.random()<.86 and abs(x)>.02:bottle(x,20.45,z+.025,R.choice(glb),R.choice(foil),R.choice(lab),R.uniform(.28,.35))
            x+=R.uniform(.105,.16)
    area(0,20.35,2.5,6.4,2.6,34,(1,.80,.55),rot=(math.radians(-90),0,0))
    # bar counter clad in ivory, monolithic, halo at the base
    box(-3.0,2.6,17.35,18.15,.10,1.08,dark);box(-2.9,2.5,17.45,18.05,0,.10,metal);box(-2.98,2.58,17.36,17.375,.075,.092,warm);slabm((-3.0,17.345,.10),(1,0,0),(0,0,1),5.6,.98,A,41);slabm((2.605,17.35,.10),(0,1,0),(0,0,1),.8,.98,A,42);slabm((-3.005,18.15,.10),(0,-1,0),(0,0,1),.8,.98,A,43)
    box(-3.12,2.72,17.12,18.22,1.085,1.115,metal,.003);slabm((-3.12,17.12,1.1165),(1,0,0),(0,1,0),5.84,1.1,G,44);box(-3.0,2.6,17.30,17.31,1.07,1.084,warm);tube([(-2.9,17.16,.24),(2.5,17.16,.24)],.018,gd);[tube([(x,17.16,.24),(x,17.34,.24)],.010,gd) for x in(-2.6,-.9,.8,2.3)]
    for x in(-2.3,-1.25,-.2,.85,1.9):
        lathe([(0,0),(.22,0),(.225,.012),(.05,.03),(.026,.06),(.026,.62),(.10,.66),(0,.66)],x,16.72,0,gd,48);cyl(x,16.72,.64,.76,.205,ox,.035);sweep(rrect(-.03,.03,0,.24,.025),arcpath(x,16.72,.205,200,340,24,.76,.76),ox)
    for x in(-2.4,-1.3,-.2,.9,2.0):lathe([(0,.30),(.02,.30),(.03,.24),(.085,.10),(.09,0),(.082,0),(.075,.09),(.02,.22)],x,17.6,2.12,gd,40);ball(x,17.6,2.15,.045,L.globe);cyl(x,17.6,2.42,4.3,.004,gd,n=6);point(x,17.6,2.05,17)
    put('brass_goblets',(-1.7,17.75,1.118),0,.2);put('brass_vase_04',(1.7,17.8,1.118),0,.26);put('wine_bottles_01',(.3,17.85,1.118),.1,.33)
    # left: wine cellar behind glass
    box(-8.2,-7.9,11.4,21,0,4.3,metal);n=0;bots=[]
    for i in range(38):
        for j in range(15):
            if R.random()<.1:continue
            y,z=12.0+i*.215,.45+j*.24;bots.append((y,z))
    ov=[];of=[];cv=[];cf=[]
    for y,z in bots:
        for V,F,r,x0,x1 in((ov,of,.040,-7.85,-7.52),(cv,cf,.016,-7.52,-7.40)):
            k=len(V);N=10
            for a in range(N):c,s=math.cos(2*math.pi*a/N),math.sin(2*math.pi*a/N);V+=[(x0,y+r*c,z+r*s),(x1,y+r*c,z+r*s)]
            F+=[(k+2*a,k+2*a+1,k+2*((a+1)%N)+1,k+2*((a+1)%N)) for a in range(N)];F.append(tuple(k+2*a+1 for a in range(N)))
    mesh('wine',ov,of,glb[0]);mesh('caps',cv,cf,foil[1])
    for j in range(16):box(-7.86,-7.45,11.9,20.1,.385+j*.24,.40+j*.24,metal)
    for i in range(10):box(-7.4,-7.36,11.9+i*.91,11.93+i*.91,0,4.3,gd);box(-7.44,-7.42,11.92+i*.91,11.94+i*.91,.1,4.2,warm)
    pane(11.4,20.9,0,4.3,-7.30,'y')
    # right: hearth lounge on the forest window
    for y in(11.45,14.5,17.6,20.9):box(7.95,8.05,y-.04,y+.04,0,4.3,bronze)
    pane(11.4,21,0,4.3,8,'y');csofa(5.6,16.2,1.35,-100,70,crem,metal,h=.74);roundtable(5.6,16.2,.50,.36,smoke,gd);tub(4.0,14.2,math.radians(60),ox);cyl(5.6,16.2,.001,.018,1.9,cloth('rug',(.20,.18,.17),(.28,.26,.24),46,1),.006,96);put('ceramic_vase_04',(5.5,16.3,.36),0,.32);firelight('fl2',6.8,16,1,40)
    ring(5.6,16.2,2.9,.8,(.04,.02,0));lathe([(0,0),(.28,0),(.38,.35),(.40,.52),(.36,.52),(.34,.46),(0,.46)],7.0,19.9,0,metal);put('island_tree_01',(7.0,19.9,.46),1,2.7)
    area(0,15,4.2,12,6,190,(1,.94,.88));area(0,5.5,4.3,3,9,60,(1,.95,.90))
    for x,y in((-4.5,13.2),(-1.5,13.4),(1.8,13.8),(-4.5,16),(3.4,16.4)):spot(x,y,4.25,75,x,y,0,44,(1,.93,.85));cyl(x,y,4.285,4.30,.05,led2,n=24)
    # ---- forest
    k=0
    for x,y,h in((-17,-8,13),(-20,-2,16),(-16.5,2,12),(-22,-14,14),(-19,-19,11),(-25,5,18),(-13,16,15),(-10,24,17),(-4,27,19),(3,26,16),(9,25,18),(15,20,15),(19,10,17),(18,-3,14),(21,-9,16),(12,-13,11),(16,-17,13),(10,-20,10),(24,3,18),(-28,-5,17),(27,-14,15),(13,30,20),(-17,28,20),(12.5,16,11),(14,13,9),(22,17,16),(-32,-14,18),(31,-4,19),(8,-25,12)):
        put('fir_sapling_medium',(x,y,-.15),k*1.3,h*.8,k=k);k+=1
    for i in range(22):
        x=-17+i*2.3+R.uniform(-1,1);put("fir_sapling_medium",(x,40+R.random()*12,-.15),i*1.7,R.uniform(19,31),k=i)
    for i in range(26):
        s=-1 if i%2 else 1;x=(6.0+R.random()*6) if s>0 else (-15.2-R.random()*3);put(('fern_02','grass_medium_02','shrub_04','fir_sapling_medium')[i%4],(x,-19+i*.72,-.12),i,R.uniform(.5,1.3) if i%4<3 else R.uniform(1.2,2.4),k=i)
    for x,y,h,r in((-6.2,-6.5,1.0,1),(-9.5,-11,1.3,2),(-4.2,-15.5,.7,4),(8.0,-4.5,1.4,3)):put('namaqualand_boulder_04',(x,y,-.35),r,h)
    for x,y in((-16,-8),(-19,-2),(18,-3),(12,-13),(-15.5,3)):spot(x*.92,y-1.5,-.05,190,x,y,6,70,(1,.80,.56))
    for x in(-12,-9,-6,-3.4,3.4,6.5,9.5,12.5):spot(x,-1.15,.02,85,x,-.7,4.6,58,(1,.80,.56))
    world(CFG['hdr']);finish('duo')
if __name__=='__main__':build()
