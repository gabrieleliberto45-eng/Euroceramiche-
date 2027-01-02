import math
LAST=350
CFG=dict(hdr='qwantani_sunset_puresky',sky=.42,rot=-20,gam=1.25,sat=1.2,exp=.45)
K=[(0,-3.2,-19,2.6, .3,0,2.7,20),(2.6,-1.2,-12,1.6, 0,2,2.5,20),(5.0,.1,-3.4,1.45, -.3,8,1.9,20),(7.0,.9,1.4,.72, -2.0,8.6,1.2,19.5),(8.9,2.0,3.4,.8, .6,10.4,1.3,19.5),(10.9,4.4,5.0,1.2, 11.5,7.6,1.3,19.5),(13.0,8.2,4.5,1.65, 12.8,7.3,1.15,19),(14.6,8.7,3.8,1.85, 12.6,7.2,1.1,19)]
def anim(D,t):
    for q in('sea','poolw'):
        w=D.materials[q].node_tree.nodes;w['wave'].inputs['W'].default_value=t*.4;w['drift'].inputs[1].default_value=(t*.06,-t*.12,0)
def build():
    import lib as L;from lib import box,cyl,wall,archwall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,sofa,pillow,cloth,archframe,archfill,tiles,slab,pane,waterplane,mkwater,sun,world,finish,gold,white,black,led,led2,soft,trav,dark,cushbox,ring,curtain
    import random;random.seed(2)
    st=pbr('st','white_stucco',.4,(1,.97,.93),1,.8,val=1.45,sat=.2);inn=pbr('inn','white_stucco',.5,(1,.96,.90),1,.35,val=1.15,sat=.3)
    oak=pbr('oak','oak_veneer_01',.7,(1,.9,.78),.8,.3,rot=(0,math.pi/2,0));beam=pbr('beam','weathered_brown_planks',.5,(1,.86,.7),1,.6,val=1.2)
    pav=pbr('pav','stone_tiles_02',.3,(1,.90,.76),.8,.5,val=1.8,sat=.4);gr=pbr('gr','gravel_floor_02',.5,(1,.95,.86),1,1,val=1.2,sat=.6)
    lin=cloth('lin',(.66,.60,.50),(.82,.77,.68),75,.7);sand=cloth('sand',(.50,.40,.28),(.62,.51,.37),60,.7);rugm=cloth('rugm',(.60,.53,.42),(.72,.66,.55),38,1);terra=cloth('terra',(.45,.17,.08),(.56,.24,.12),60,.6)
    T=L.tilemat('tile','onixgold.png',.05,.35,val=.93,sat=1.35)
    sea=mkwater('sea',(.008,.10,.17),(0,.10,.16),.12,.55,.5,.5,.06);poolw=mkwater('poolw',(.01,.22,.27),(.02,.34,.40),.10,1.5,.12,.06)
    # ground
    box(-70,70,-60,-.6,-.6,-.12,gr);box(-1.9,1.9,-40,-.6,-.3,-.05,pav);box(-9,9,-4.6,-.5,-.3,-.02,pav)
    box(-7.5,15,-.6,11.6,-.4,-.004,dark);tiles('floor',(-7.5,-.6,0),(1,0,0),(0,1,0),38,11,T)
    # facade arches + portico
    archwall('x',-8.2,8.2,-.55,0,5.3,[(-5.6,2.1,3.5),(-2.85,2.1,3.5),(0,2.5,3.75),(2.85,2.1,3.5),(5.6,2.1,3.5)],st)
    box(-8.4,8.4,-.75,.1,5.3,5.42,st);box(-8.2,8.2,.02,11.5,4.75,5.3,inn)
    # upper volume + side volumes
    wall('x',-4.4,6.2,2.2,2.6,5.3,8.2,[(-3.2,-1.6,6.0,7.6),(-.2,1.4,6.0,7.6),(2.8,4.4,6.0,7.6)],st);box(-4.4,-4.0,2.6,10,5.3,8.2,st);box(5.8,6.2,2.6,10,5.3,8.2,st);box(-4.6,6.4,2.0,10.2,8.2,8.45,st);box(-4,5.8,5,5.1,5.3,8.2,inn)
    for x in(-2.4,.6,3.6):box(x-.82,x+.82,2.62,2.68,6.0,7.6,L.glass);box(x-.03,x+.03,2.6,2.68,6,7.6,oak);point(x,3.9,6.9,35)
    box(8.2,15.4,.4,.9,0,4.4,st);box(8.2,15.6,.2,11.5,4.4,4.7,st);box(-13.5,-8.2,1.6,9,0,3.6,st)
    archfill('x',11.6,1.5,2.7,.36,.42,oak);archfill('x',-10.8,1.5,2.6,1.55,1.62,oak)
    # back wall arches to sea
    archwall('x',-7.6,7.4,11,11.5,4.75,[(-4.9,3.4,3.7),(-.6,3.4,3.7),(3.7,3.4,3.7)],inn)
    for cx in(-4.9,-.6,3.7):archframe('x',cx,3.4,3.7,11.2,11.27,oak,.06)
    # side walls
    archwall('y',0,11,-8.0,-7.4,4.75,[],inn);archwall('y',0,11.0,7.0,7.4,4.75,[(5.9,3.0,3.6)],inn)
    for i in range(8):box(-7.4,7.0,.9+i*1.38,1.08+i*1.38,4.5,4.75,beam)
    # niches (left wall)
    for y in(3.0,5.0,7.0):
        archframe('y',y,1.15,2.5,-7.42,-7.32,inn,.07);archfill('y',y,1.0,2.43,-7.415,-7.40,flat('nz%d'%y,(.60,.47,.32),.8))
        for z in(.95,1.6):box(-7.42,-7.12,y-.5,y+.5,z,z+.035,oak)
        spot(-7.0,y,2.7,14,-7.4,y,1.2,60)
    # terrace, pool, sea
    box(-14,20,11.5,14,-.4,-.02,pav);box(-14,20,14,20.5,-3,-.10,pav);waterplane(-9,12,13.9,20.45,-.045,poolw);box(-14,20,20.45,20.6,-3,-.07,pav)
    waterplane(-1500,1500,21,2600,-14,sea)
    for x,h in((-60,22),(95,30),(150,45)):
        o=lathe([(0,h),(h*.7,h*.8),(h*1.6,h*.45),(h*3,h*.12),(h*4,0)],x*4.2,900,-14,flat('hill%d'%x,(.10,.13,.15),.95),40)
    # kitchen  x7.4-15 y.9-11
    box(14.9,15.3,.9,11.5,0,4.4,inn);wall('x',7.4,15.3,11,11.5,0,4.4,[(8.4,14.0,1.05,3.3)],inn);box(7.4,15,.9,11,4.15,4.4,inn)
    for x in(8.4,10.27,12.13,14):box(x-.03,x+.03,11.2,11.27,1.05,3.3,oak)
    for i in range(12):box(14.26,14.9,1.4+i*.78,1.4+i*.78+.772,.1,3.35,oak,.003)
    for i in range(12):box(14.235,14.26,1.4+i*.78+.70,1.4+i*.78+.715,.9,1.9,gold)
    box(14.2,14.9,1.3,10.8,3.35,3.42,inn);box(14.3,14.9,1.4,10.76,0,.1,black);box(14.2,14.25,1.4,10.7,3.42,3.44,led2)
    box(8.4,14.0,10.4,11,0,.9,oak);box(8.35,14.05,10.36,11,.9,.94,white);tube([(11.2,10.8,.94),(11.2,10.8,1.35),(11.2,10.62,1.45),(11.2,10.5,1.30)],.014,gold)
    # island clad with the tile
    X0,X1,Y0,Y1=11.3,12.5,5.3,8.7
    box(X0+.01,X1-.01,Y0+.01,Y1-.01,.08,.93,dark);box(X0+.06,X1-.06,Y0+.06,Y1-.06,0,.08,black)
    slab((X0,Y1,.08),(0,-1,0),(0,0,1),3.4,.86,T);slab((X1,Y0,.08),(0,1,0),(0,0,1),3.4,.86,T);slab((X0,Y0,.08),(1,0,0),(0,0,1),1.2,.86,T);slab((X1,Y1,.08),(-1,0,0),(0,0,1),1.2,.86,T)
    box(X0-.0,X1,Y0,Y1,.935,.9405,dark);slab((X0-.03,Y0-.03,.96),(1,0,0),(0,1,0),1.26,3.46,T);box(X0-.03,X1+.03,Y0-.03,Y1+.03,.94,.959,flat('edge',(.78,.70,.60),.2))
    load('bar_chair_round_01','wooden_bowl_01','ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','antique_ceramic_vase_01','potted_plant_04','pachira_aquatica_01','quiver_tree_01','island_tree_01','island_tree_03','shrub_01','shrub_03','planter_pot_clay','coast_rocks_01','Ottoman_01','fern_02','grass_medium_02','wooden_bowl_02')
    for y in(5.9,7.0,8.1):put('bar_chair_round_01',(10.85,y,0),-math.pi/2,.80)
    for y in(6.0,7.0,8.0):
        lathe([(0,.26),(.05,.26),(.16,.20),(.24,.08),(.26,0),(.25,0),(.23,.08),(.15,.19),(0,.24)],11.9,y,2.15,gold);tube([(11.9,y,2.4),(11.9,y,4.15)],.006,black);ball(11.9,y,2.2,.07,led);point(11.9,y,2.1,22)
    put('wooden_bowl_01',(11.9,7.5,.96),0,.12);put('ceramic_vase_04',(11.8,6.2,.96),0,.36);put('ceramic_vase_02',(12.9,10.7,.94),0,.34);put('wooden_bowl_02',(9.4,10.7,.94),0,.12);put('potted_plant_04',(13.4,10.72,.94),0,.45)
    # living
    sofa(-3.4,8.6,3.2,0,lin,3);sofa(-6.4,5.4,2.8,math.pi/2,lin,3);box(-5.6,-1.6,4.0,8.4,.002,.02,rugm,.008)
    cyl(-3.5,6.2,.02,.30,.34,trav,.01);cyl(-3.5,6.2,.30,.38,.66,trav,.03);cyl(-2.7,5.5,.02,.44,.24,sand,.03)
    pillow(-4.5,8.72,.74,-.2,0,.1,terra);pillow(-2.35,8.72,.74,-.2,0,-.12,sand);pillow(-6.52,4.5,.74,0,0,math.pi/2+.1,terra);put('wooden_bowl_02',(-3.4,6.3,.38),0,.10);put('ceramic_vase_01',(-3.75,6.05,.38),0,.26)
    put('island_tree_03',(5.9,9.5,.45),1,2.7);lathe([(0,0),(.26,0),(.40,.25),(.42,.45),(.36,.62),(.33,.62),(.36,.45),(.0,.44)],5.9,9.5,0,trav)
    put('island_tree_01',(-6.5,9.9,.45),2,2.5);lathe([(0,0),(.24,0),(.37,.25),(.39,.45),(.33,.6),(.30,.6),(.33,.45),(0,.44)],-6.5,9.9,0,trav)
    for i,(y,z) in enumerate(((2.8,.985),(3.2,.985),(3.05,1.635),(4.85,.985),(5.2,1.635),(6.8,.985),(7.2,.985),(7.0,1.635))):put(('ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','antique_ceramic_vase_01')[i%4],(-7.26,y,z),i,.30)
    ring(-3.5,6.4,3.1,1.0,(.03,.05,0));ring(-3.4,6.3,3.65,.62,(-.04,.03,0))
    # garden
    for x,y,r,h in((-5.4,-7.4,1,4.6),(5.6,-8.6,3,5.0),(-7.4,-13,2,5.4),(8.2,-14,5,5.6),(11.5,-4.5,1,4.8),(-12,-3.5,4,5.2)):put(('island_tree_01','island_tree_03')[int(abs(x)*10)%2],(x,y,-.1),r,h)
    for x,y,h in((-3.1,-9.6,1.5),(3.2,-6.4,1.7),(-7.8,-3.6,1.9),(8.3,-3.4,1.7),(3.6,-13.5,1.6)):put('quiver_tree_01',(x,y,-.12),x,h)
    for i in range(16):
        s=-1 if i%2 else 1;put(('shrub_01','shrub_03','grass_medium_02','fern_02')[i%4],(s*(2.7+random.random()*1.2),-17+i*.85,-.12),i,random.uniform(.35,.7),k=i)
    for x,h in((-1.75,.95),(1.75,.95),(-4.2,.8),(4.25,.8)):
        lathe([(0,0),(.22,0),(.36,h*.45),(.34,h*.75),(.20,h*.92),(.24,h),(.20,h),(.17,h*.9),(0,h*.85)],x,-1.0,-.02,pbr('jar%d'%int(x*10),'white_plaster_rough_01',1,(.85,.55,.36),1,1));put('shrub_01',(x,-1.0,h*.85),x,.55,k=1)
    for i in range(7):
        for s in(-1,1):cyl(s*2.15,-18+i*2.3,-.1,.28,.035,black,n=14);cyl(s*2.15,-18+i*2.3,.2,.27,.037,led2,n=14)
    # lights
    sun(222,24,4.6,(1,.80,.56),1.0)
    area(0,5.6,4.4,9,7,170,(1,.90,.76));area(11,6,4.1,5,7,120,(1,.90,.76));area(0,12.5,3.2,10,3,130,(.85,.93,1),rot=(math.radians(68),0,math.pi)) if False else None
    for x,y in((-3.5,6),(2.5,4),(2.5,8)):spot(x,y,4.45,55,x,y,0,48)
    for x in(-4.2,-1.4,1.4,4.2):spot(x,-.95,.05,30,x,-.6,4,60)
    world(CFG['hdr']);finish('mare')
if __name__=='__main__':build()
