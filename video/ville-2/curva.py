import math,random
LAST=350
CFG=dict(hdr='kloofendal_43d_clear_puresky',sky=.80,rot=150,gam=1.12,sat=1.12,exp=-.02,look='Medium High Contrast')
K=[(0,13,-24.5,9.0, 1.8,-2,.9,24),(2.8,5.4,-14.6,3.1, .3,2,1.9,21),(5.2,.5,-4.0,1.35, -.6,9,2.3,20),(7.2,.1,1.4,.95, -1.9,9.6,1.35,19.5),(9.2,.6,3.9,.85, 1.5,12.2,1.0,19.5),(11.0,3.6,6.9,1.05, 14,9.6,1.0,19.5),(13.0,9.4,7.3,1.45, 18.8,10.2,.75,19),(14.6,10.6,7.3,1.7, 18.8,10.2,.55,19)]
from lib2 import wavewater
def anim(D,t):
    wavewater(D,'pond',t,.30,.05,.06);D.materials['pond'].node_tree.nodes['ca'].inputs['W'].default_value=t*.4;wavewater(D,'spa',t,.35,.04,.03);D.materials['spa'].node_tree.nodes['ca'].inputs['W'].default_value=t*.45
def build():
    import lib as L,lib2 as Q
    from lib2 import (box,cyl,wall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,pillow,cloth,tub,sun,world,finish,gold,white,black,bronze,led,led2,soft,dark,cushbox,par,ring,D,link,nt,mkwater,waterplane,Vector,
        faces,tilesm,tilesc,slabm,csofa,roundtable,sup,ext,ringext,cwall,csheet,cutter,boolean,helix,piano,pool,lounger,sweep,arcpath,rrect,np)
    random.seed(31)
    T=faces('av',4,.045,.35,sat=1.40,val=.86)
    st=flat('st',(.84,.835,.82),.55);inn=flat('inn',(.86,.845,.815),.6);gr=pbr('gr','leafy_grass',.4,(.62,1,.45),1,1.1,val=.95);wh=flat('wh',(.86,.85,.83),.28,**{'Coat Weight':.3});boucle=cloth('boucle',(.74,.71,.66),(.88,.86,.81),85,.9);camel=cloth('camel',(.46,.30,.17),(.58,.40,.24),70,.5);rug=cloth('rug',(.66,.62,.55),(.78,.74,.67),42,1);blk=flat('blk',(.008,.008,.009),.06,**{'Coat Weight':1.0,'Coat Roughness':.02});ivory=flat('ivory',(.86,.83,.74),.25);warm=flat('warm',(1,1,1),em=(1,.84,.62),es=5);stone=pbr('stone','large_sandstone_blocks_01',.3,(1,.96,.90),1,.5,val=1.25,sat=.35);grout=flat('groutl',(.60,.55,.47),.7);gd=flat('gd',(.80,.60,.32),.16,1)
    # ---- garden + reflecting pond
    box(-90,90,-70,80,-.8,-.12,gr);pond=pool('pond',(.005,.075,.095),.26,1.9);P=sup(.8,-13,12.5,7.2,2.2,160);ext(P,-.6,-.08,pond);ringext(sup(.8,-13,12.95,7.65,2.2,160),P,-.5,.02,wh,.02)
    for x,y,r in((3.9,-17.4,1.05),(2.5,-15.3,1.0),(1.4,-13.1,.95),(.8,-10.9,.95),(.4,-8.6,1.05)):cyl(x,y,-.5,.06,r,wh,.02,96);cyl(x,y,-.07,-.045,r+.012,warm,n=96)
    ringext(sup(0,-2.6,4.6,2.7,2.0,96),sup(0,-2.6,.4,.3,2,96),-.3,-.022,wh,.01);ext(sup(1,8.5,17.5,12.8,2.2,160),-.4,-.03,wh,.03)
    # ---- main volume: ellipse c(0,9) 11x9, wing c(17,9.4) 8.4x6.9
    fb=ext(sup(0,8.2,12.6,11.0,2.3,160),-.3,-.004,grout)
    PX,PY,PR,PS=18.7,10.0,4.7,3.1;tilesc('floor',-12.9,-3.3,66,20,T,5,sup(8.6,8.7,21.4,11.6,2.6,200),sup(PX,PY,PR,PS,2.3,120));ringext(sup(17,9.4,9.4,7.9,2.2,120),sup(PX,PY,PR+.0,PS+.0,2.3,120),-.3,-.004,grout)
    H=4.7;OX,OY,OR=-4.3,9.0,1.95
    # roof slabs with oculus
    oc=[(OX+OR*math.cos(2*math.pi*i/160),OY+OR*math.sin(2*math.pi*i/160)) for i in range(160)]
    ringext(sup(0,8.4,14.6,12.6,2.35,160),oc,H,H+.62,st,.16,5);ringext(sup(17.2,9.4,10.4,8.8,2.2,160),sup(PX,PY,4.5,2.95,2.3,160),4.05,4.62,st,.16,5)
    ringext(sup(0,8.4,14.35,12.35,2.35,160),sup(0,8.4,14.31,12.31,2.35,160),H-.012,H+.004,warm);ringext(sup(17.2,9.4,10.15,8.55,2.2,160),sup(17.2,9.4,10.11,8.51,2.2,160),4.038,4.054,warm)
    cr=lambda r:[(OX+r*math.cos(2*math.pi*i/120),OY+r*math.sin(2*math.pi*i/120)) for i in range(120)]
    ringext(cr(2.62),cr(2.57),H-.014,H+.002,warm);ringext(sup(2.2,7.4,5.9,4.6,2.0,140),sup(2.2,7.4,5.85,4.55,2.0,140),H-.014,H+.002,warm)
    # upper level
    ext(sup(5.2,11.2,7.0,6.6,2.2,140),H+.6,8.25,flat('up',(.05,.055,.06),.05));csheet(sup(5.2,11.2,7.05,6.65,2.2,160)+sup(5.2,11.2,7.05,6.65,2.2,160)[:1],H+.6,8.25,L.glass);ext(sup(4.6,10.7,9.2,8.6,2.3,160),8.25,8.82,st,.16,5);ringext(sup(4.6,10.7,8.95,8.35,2.3,160),sup(4.6,10.7,8.91,8.31,2.3,160),8.238,8.254,warm)
    for i in range(60):
        a=math.radians(170+i*3.4);x,y=5.2+7.35*math.cos(a),11.2+6.95*math.sin(a);o=box(-.03,.03,-.16,.16,H+.6,8.25,wh);o.location=(x,y,0);o.rotation_euler=(0,0,a+math.pi/2)
    # curved glazing, entrance gap at the front (a=270)
    def glaz(cx,cy,rx,ry,a0,a1,h,n):
        Pp=sup(cx,cy,rx,ry,2.0,max(8,n*6),a0,a1);csheet(Pp,0,h,L.glass)
        for i in range(n+1):
            a=math.radians(a0+(a1-a0)*i/n);o=box(-.025,.025,-.07,.07,0,h,wh);o.location=(cx+rx*math.cos(a),cy+ry*math.sin(a),0);o.rotation_euler=(0,0,math.atan2(ry*math.sin(a),rx*math.cos(a))+math.pi/2)
    glaz(0,9,11,9,176,261,H,11);glaz(0,9,11,9,279,331,H,7);glaz(17,9.4,8.4,6.9,212,414,4.05,20)
    for s in(-1,1):
        o=box(-.05,.05,-.16,.16,0,H,gd);a=math.radians(270+s*9);o.location=(11*math.cos(a),9+9*math.sin(a),0)
    # inner walls: long curved plaster wall at the back, wing back wall
    cwall(sup(0,9,10.9,8.9,2,90,24,177),0,H,.35,inn);cwall(sup(17,9.4,8.3,6.8,2,60,54,150),0,4.05,.3,inn)
    for a in(24.5,):
        x,y=10.9*math.cos(math.radians(a)),9+8.9*math.sin(math.radians(a));cyl(x,y,0,H,.24,inn,.02)
    for a in(331,):
        x,y=11*math.cos(math.radians(a)),9+9*math.sin(math.radians(a));cyl(x,y,0,H,.24,inn,.02)
    # recessed fluted niche + light slots on the back wall
    for i in range(44):
        a=math.radians(100+i*1.05);x,y=10.52*math.cos(a),9+8.52*math.sin(a);cyl(x,y,.0,H,.085,wh,n=20)
    sw=sup(0,9,10.55,8.55,2,90,24,177);sweep([(0,0),(.05,0),(.05,.05),(0,.05)],[(x,y,H-.16,-math.cos(math.radians(24+153*i/90)),-math.sin(math.radians(24+153*i/90))) for i,(x,y) in enumerate(sw)],warm)
    # ---- helical stair under the oculus
    helix(OX,OY,.42,1.72,H+.62,-62,400,26,wh,flat('tread',(.80,.74,.63),.3),gd,warm);ringext([(OX+(OR+.02)*math.cos(2*math.pi*i/96),OY+(OR+.02)*math.sin(2*math.pi*i/96)) for i in range(96)],[(OX+(OR-.03)*math.cos(2*math.pi*i/96),OY+(OR-.03)*math.sin(2*math.pi*i/96)) for i in range(96)],H-.02,H+.0,gd)
    # ---- furniture
    load('ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','brass_vase_02','potted_plant_04','pachira_aquatica_01','island_tree_01','island_tree_02','shrub_01','shrub_03','shrub_04','grass_medium_02','fern_02','calathea_orbifolia_01','wooden_bowl_01','bronze_whale_statue','marble_bust_01')
    piano(4.2,11.0,math.radians(-24),blk,ivory,gd)
    csofa(-1.6,12.0,1.7,62,175,boucle,wh);cyl(-1.6,12.0,.001,.018,1.65,rug,.006,96);roundtable(-1.55,11.95,.55,.34,wh,gd);roundtable(-.95,11.45,.32,.44,gd,gd);put('ceramic_vase_04',(-1.65,12.05,.34),0,.34);tub(-.1,10.4,math.radians(-150),camel)
    csofa(-8.0,7.0,1.35,120,262,boucle,wh);roundtable(-7.7,7.0,.42,.42,wh,gd);put('wooden_bowl_01',(-7.7,7.0,.42),0,.1);tub(6.7,5.2,math.radians(95),camel)
    ring(4.9,11.9,3.3,1.35,(.05,.03,0));ring(4.9,11.9,3.72,.85,(-.04,.05,0))
    def urn(x,y,r,h):lathe([(0,0),(r*.6,0),(r*.97,h*.4),(r,h*.62),(r*.86,h*.93),(r*.8,h),(r*.74,h),(r*.8,h*.9),(0,h*.86)],x,y,0,wh)
    urn(8.4,4.4,.44,.62);put('island_tree_01',(8.4,4.4,.5),1,2.9);urn(-1.9,15.6,.46,.66);put('island_tree_02',(-1.9,15.6,.55),1,3.0)
    # ---- spa wing
    spa=pool('spa',(.004,.07,.085),.34,3.0);ext(sup(PX,PY,PR-.01,PS-.01,2.3,120),-.9,-.018,spa);ringext(sup(PX,PY,PR+.30,PS+.30,2.3,120),sup(PX,PY,PR,PS,2.3,120),-.2,.035,wh,.012);ringext(sup(PX,PY,PR+.0,PS+.0,2.3,120),sup(PX,PY,PR-.015,PS-.015,2.3,120),-.014,-.002,warm)
    for x,y,r in((14.2,14.0,2.35),(17.0,15.0,1.75),(20.0,14.9,1.4)):lounger(x,y,r,boucle,wh)
    roundtable(15.7,14.75,.26,.42,gd,gd);put('potted_plant_04',(15.7,14.75,.42),0,.34);urn(23.9,12.6,.42,.6);put('island_tree_02',(23.9,12.6,.5),2,2.7);urn(12.6,13.2,.36,.55);put('calathea_orbifolia_01',(12.6,13.2,.48),0,1.0)
    ringext(sup(PX,PY,4.95,3.4,2.3,120),sup(PX,PY,4.90,3.35,2.3,120),4.035,4.052,warm)
    # golden sun on the back wall, halo behind, long console
    e=[];e.append(lathe([(0,.16),(.35,.15),(.75,.10),(1.15,.02),(1.30,-.02),(1.33,.0),(1.15,.05),(0,.19)],0,0,0,flat('sun_',(.86,.62,.30),.24,1),128));e.append(lathe([(1.18,-.06),(1.24,-.06)],0,0,0,warm,96));o=par(e,'sundisc',(1.9,17.22,2.45));o.rotation_euler=(math.radians(90),0,math.radians(-3))
    area(1.9,16.6,.9,2.6,.3,26,(1,.86,.66),rot=(math.radians(160),0,0))
    box(.1,3.9,16.5,16.98,.46,.60,wh,.02);box(.5,3.5,16.6,16.9,0,.46,wh,.02);put('ceramic_vase_01',(.7,16.74,.60),0,.42);put('ceramic_vase_02',(1.05,16.72,.60),1,.26);put('bronze_whale_statue',(3.2,16.74,.60),2.6,.36)
    # ---- planting
    for x,y,h,r,k in((-15,-5,6.5,1,0),(-19,2,7.5,3,1),(17,-6,5.6,2,0),(23,-9,6.5,4,1),(-12,-20,6,2,1),(16,-20,5.5,0,0),(-24,14,9,1,1),(30,3,7.5,2,1),(31,14,8,1,0),(27,20,7,3,1),(14,24,9,1,1),(-10,26,10,2,0),(3,28,10,4,1),(22,27,9,5,0)):put(('island_tree_01','island_tree_02')[k],(x,y,-.12),r,h)
    put('island_tree_01',(-14.5,9,-.12),2.2,7.5)
    for i in range(30):
        a=math.radians(188+i*5.6);
        if 262<math.degrees(a)<292:continue
        x,y=1+18.4*math.cos(a),8.5+13.6*math.sin(a)
        if (x-.8)**2/13.4**2+(y+13)**2/8.1**2<1:continue
        put(('grass_medium_02','shrub_01','shrub_03','fern_02','shrub_04')[i%5],(x,y,-.12),i,random.uniform(.5,1.0),k=i)
    for i in range(16):
        a=math.radians(200+i*22);x,y=.8+13.6*math.cos(a),-13+8.3*math.sin(a);put(('grass_medium_02','shrub_04','grass_medium_02','shrub_01')[i%4],(x,y,-.12),i*2,random.uniform(.4,.85),k=i)
    for i in range(14):
        a=math.radians(-60+i*11);put(('fern_02','shrub_03','grass_medium_02')[i%3],(17+10.3*math.cos(a),9.4+8.6*math.sin(a),-.12),i,random.uniform(.6,1.2),k=i)
    # ---- light
    sun(248,47,4.2,(1,.93,.82),.6);area(0,8,H-.1,13,11,420,(1,.98,.95));area(0,8,.6,10,8,230,(1,.97,.93),rot=(math.pi,0,0));area(17,9.4,3.95,9,8,170,(1,.98,.95));area(17,9.4,.5,8,6,90,(1,.97,.93),rot=(math.pi,0,0))
    spot(OX+.6,OY-1.2,H+3,420,OX,OY,0,40,(1,.95,.86))
    for a in range(200,341,20):
        x,y=10.2*math.cos(math.radians(a)),9+8.2*math.sin(math.radians(a));cyl(x,y,H-.012,H+.001,.05,led2,n=20)
    world(CFG['hdr']);finish('curva')
if __name__=='__main__':build()
