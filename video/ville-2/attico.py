import math,random
LAST=350
CFG=dict(hdr='qwantani_dusk_2_puresky',sky=.30,rot=70,gam=1.35,sat=1.2,exp=.70)
K=[(0,-15.5,-31,10.5, 1.5,1,2.2,21),(2.8,-5.5,-19.5,4.6, .6,3,2.3,20),(5.2,-.6,-5.6,1.45, .5,8,2.1,20),(7.2,-.5,.9,.92, 1.7,9.6,1.55,19.5),(9.2,-1.7,4.2,.78, -.6,11,1.35,19.5),(11.0,-4.6,6.5,1.05, -13,7.0,1.25,19.5),(13.0,-8.7,6.95,1.5, -14,6.9,.80,19),(14.6,-9.5,6.95,1.75, -14,6.9,.62,19)]
from lib2 import ss,fireanim,wavewater
def anim(D,t):
    x=1.55*ss((t-3.1)/2.3);D.objects['sl'].location.x=-x;D.objects['sr'].location.x=x
    wavewater(D,'pw',t,.35,.05,.03);D.materials['pw'].node_tree.nodes['ca'].inputs['W'].default_value=t*.5;fireanim(D,t)
    for i in range(2):D.lights[f'fl{i}'].energy=(60,34)[i]*(1+.12*math.sin(t*9+i)+.08*math.sin(t*23+1))
def build():
    import lib as L,lib2 as Q
    from lib2 import (box,cyl,wall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,pillow,cloth,tub,pane,world,finish,gold,white,black,bronze,led,led2,soft,dark,cushbox,prism,par,ring,D,link,nt,fluted,mkwater,waterplane,
        faces,tilesm,slabm,csofa,roundtable,garment,bag,flames,firelight,citymat,boxes,sup,ext,rrect)
    random.seed(21);R=random.Random(5)
    T=faces('gr',9,.045,.35,sat=1.0,val=1.12)
    wal=pbr('wal','smoked_walnut_veneer',.7,(.92,.86,.80),.7,.3,rot=(0,math.pi/2,0),val=.62,sat=.62);walh=pbr('walh','smoked_walnut_veneer',.7,(.92,.86,.80),.6,.3,val=.62,sat=.62);pav=pbr('pav','precast_stone_paving',.4,(.82,.86,.95),.55,.5,val=.62,sat=.3);conc=pbr('conc','brushed_concrete',.4,(.92,.94,1),.8,.4,val=.62,sat=.3)
    metal=flat('metal',(.022,.021,.022),.38,.7);boucle=cloth('boucle',(.70,.66,.60),(.84,.80,.74),85,.9);cognac=flat('cognac',(.30,.105,.035),.42,**{'Coat Weight':.15});rug=cloth('rug',(.30,.28,.27),(.40,.38,.36),46,1);warm=flat('warm',(1,1,1),em=(1,.76,.48),es=9);smoke=flat('smoke',(.03,.03,.034),.05,**{'Coat Weight':.6})
    # ---- city
    city=citymat('city',(.075,.095,.165),820,.66,2.6);tow=citymat('tow',(.075,.095,.165),4000,.74,.5)
    B=[];TOPS=[]
    for i in range(-15,16):
        for j in range(-9,24):
            x,y=i*52+R.uniform(-9,9),j*52+R.uniform(-9,9);d=math.hypot(x,y)
            if d<95 or (y<0 and d<120) or R.random()<.08:continue
            w,l=R.uniform(11,19),R.uniform(11,19);h=-172+R.uniform(40,150)*(1.0 if d>150 else .8)
            if R.random()<.16 and y>150:h=R.uniform(-5,62)
            B.append((x-w,x+w,y-l,y+l,-175,h))
            if R.random()<.4:B.append((x-w*.6,x+w*.6,y-l*.6,y+l*.6,h,h+R.uniform(5,14)))
            if h>-60:TOPS.append((x,y,h))
    boxes('citym',B,city);red=flat('red',(1,0,0),em=(1,.05,.02),es=30);Q.nosample(red,L.fire)
    for x,y,h in TOPS[:40]:cyl(x,y,h,h+16,.35,metal,n=8);ball(x,y,h+16.5,.8,red)
    g,n,b=nt('street');b.inputs['Base Color'].default_value=(.01,.01,.014,1);nz=n.nodes.new('ShaderNodeTexBrick');gg=n.nodes.new('ShaderNodeNewGeometry');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/52,)*3;mp.inputs['Location'].default_value=(.5,.5,0);n.links.new(gg.outputs['Position'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs[0]);nz.offset=0;nz.inputs['Scale'].default_value=1;nz.inputs['Brick Width'].default_value=1;nz.inputs['Row Height'].default_value=1;nz.inputs['Mortar Size'].default_value=.12;nz.inputs['Color1'].default_value=nz.inputs['Color2'].default_value=(0,0,0,1);nz.inputs['Mortar'].default_value=(1,.42,.12,1);n.links.new(nz.outputs[0],b.inputs['Emission Color']);Q.nosample(g);b.inputs['Emission Strength'].default_value=.9
    mesh('gr',[(-900,-600,-174),(900,-600,-174),(900,1400,-174),(-900,1400,-174)],[(0,1,2,3)],g)
    box(-13.2,13.2,-15.6,14.4,-174,-.5,tow)
    # ---- terrace
    box(-13.4,13.4,-9.0,.05,-.5,-.02,pav);box(4.2,13.4,-15.8,-9.0,-.5,-.02,pav);box(-13.4,-11.2,-15.8,-9.0,-.5,-.02,pav)
    pw=Q.pool('pw',(.004,.05,.07),.12,2.2);waterplane(-11.2,4.2,-15.62,-9.0,-.035,pw);box(-11.2,4.2,-15.8,-15.6,-1.4,-.05,metal);box(-11.2,4.2,-9.02,-8.94,-.05,-.012,metal);box(-11.2,4.2,-8.93,-8.91,-.02,-.008,warm)
    for x,y0,y1 in((-13.3,-15.7,0),(13.3,-15.7,0)):pane(y0,y1,0,1.1,x,'y');box(x-.02,x+.02,y0,y1,1.1,1.13,gold)
    pane(4.2,13.3,0,1.1,-15.7);box(4.2,13.3,-15.72,-15.68,1.1,1.13,gold)
    # fire lounge outside
    csofa(8.8,-10.6,1.75,150,390,boucle,metal,h=.72);cyl(8.8,-10.6,-.02,.42,.70,metal,.01);cyl(8.8,-10.6,.42,.425,.52,dark);flames(8.35,9.25,-10.65,.42,.55,3);firelight('fl1',8.8,-10.6,.95,34)
    # ---- shell   x-9..9 y0..12 h5.6
    box(-9.3,9.3,-.35,12.3,-.45,-.004,dark);tilesm('floor',(-9.0,-.3,0),(1,0,0),(0,1,0),31,11,T,7,W=18.6,H=12.6);tilesm('floor2',(-17.4,2.3,0),(1,0,0),(0,1,0),14,8,T,11,W=8.4,H=9.3);box(-17.5,-9,2.2,11.7,-.45,-.004,dark)
    box(-12.4,12.4,-5.2,13.2,5.75,6.25,metal,.02);box(-12.2,12.2,-5.0,-.1,5.71,5.76,walh);box(-9.2,9.2,.1,12.2,5.62,5.75,flat('ceil',(.42,.40,.38),.8));box(-12.4,12.4,-5.215,-5.2,5.80,5.83,warm);box(-12.415,-12.4,-5.2,13.2,5.80,5.83,warm);box(12.4,12.415,-5.2,13.2,5.80,5.83,warm)
    box(-4.5,8.5,1.5,12.5,9.5,9.9,metal,.02);box(-4.5,8.5,1.485,1.5,9.55,9.58,warm);pane(-4,8,6.25,9.5,2.2);pane(2.2,12,6.25,9.5,-4,'y')
    for x in(-4,-1,2,5,8):box(x-.04,x+.04,2.14,2.26,6.25,9.5,bronze)
    box(-4,8,7.2,7.4,6.25,9.5,wal);area(2,4.8,9.3,9,3,120,(1,.80,.55));csofa(1.5,5.4,1.2,20,160,boucle,metal)
    for x in(-9,-5.4,-1.75,1.75,5.4,9):box(x-.055,x+.055,-.10,.10,0,5.62,bronze)
    for a,b in((-9,-5.4),(-5.4,-1.75),(1.75,5.4),(5.4,9)):pane(a,b,0,5.62,0)
    for s,nm in((-1,'sl'),(1,'sr')):
        a,b=(-1.72,0) if s<0 else (0,1.72);par([box(a,a+.05,-.17,-.12,0,5.6,bronze),box(b-.05,b,-.17,-.12,0,5.6,bronze),pane(a,b,0,5.6,-.145)],nm)
    # back: glass on skyline + hearth monolith
    for x in(-9,-6.1,6.1,9):box(x-.05,x+.05,11.95,12.05,0,5.62,bronze)
    pane(-9,-3.2,0,5.62,12);pane(3.2,9,0,5.62,12)
    box(-3.2,3.2,11.5,12.2,0,5.62,metal);fluted('x',-3.2,3.2,11.48,1.35,5.62,wal,.08,.038,-1);box(-3.2,3.2,11.36,11.5,1.26,1.35,gold);box(-3.2,3.2,11.3,11.5,.0,.34,metal,.004);box(-3.0,3.0,11.42,11.47,.36,1.24,black);box(-3.2,3.2,11.30,11.52,.34,.36,gold);flames(-2.7,2.7,11.36,.37,.62,2);firelight('fl0',0,11.0,.8,60)
    # right: suspended stair on concrete wall
    box(9.0,9.4,0,12.2,0,5.62,conc);box(6.0,9,8.6,12,3.4,3.62,metal);box(6.0,9,8.585,8.6,3.44,3.46,warm);pane(6.0,9,3.62,4.6,8.62);box(6,9,8.60,8.64,4.6,4.63,gold)
    for i in range(17):
        y,z=3.3+i*.31,.2*(i+1);box(7.55,9.0,y,y+.34,z-.07,z,walh,.004);box(7.6,8.98,y+.02,y+.035,z-.082,z-.07,warm)
    mesh('bal',[(7.55,3.3,.35),(7.55,8.6,3.72),(7.55,8.6,4.6),(7.55,3.3,1.20)],[(0,1,2,3)],L.glass);tube([(7.55,3.3,1.20),(7.55,8.6,4.6)],.018,gold)
    for y in(4.0,6.0,8.0):spot(8.2,y,5.55,80,9.0,y,1.0,46)
    # left: walnut wall + portal to the dressing
    wall('y',0,12.0,-9.3,-9.0,0,5.62,[(5.3,8.6,0,3.3)],wal);fluted('y',0,5.2,-8.98,0,5.62,wal,.08,.038,1);fluted('y',8.7,12,-8.98,0,5.62,wal,.08,.038,1)
    for y in(5.3,8.54):box(-9.34,-8.90,y,y+.06,0,3.36,gold)
    box(-9.34,-8.90,5.3,8.6,3.30,3.36,gold);box(-9.32,-8.92,5.37,8.53,3.285,3.30,warm)
    # ---- living
    load('horse_head','ceramic_vase_01','ceramic_vase_02','brass_vase_02','brass_vase_04','bronze_ray_statue','pachira_aquatica_01','calathea_orbifolia_01','island_tree_01','modern_coffee_table_02','antique_ceramic_vase_01','potted_plant_04','shrub_01','grass_medium_02','brass_goblets','chess_set','throw_pillows_01')
    cyl(3.0,7.4,.001,.02,2.75,rug,.006,96);csofa(3.0,7.5,1.75,195,345,boucle,metal);roundtable(2.7,7.7,.62,.34,smoke,gold);roundtable(3.55,8.25,.38,.46,smoke,gold);tub(1.35,9.75,math.radians(-60),cognac);tub(4.9,9.7,math.radians(-120),cognac)
    pillow(1.75,6.55,.70,-.1,0,-.7,cognac);pillow(4.35,6.6,.70,-.1,0,.8,cognac);put('brass_vase_04',(2.6,7.6,.34),0,.24);put('brass_goblets',(3.5,8.2,.46),0,.16)
    # rod chandelier
    box(1.7,4.3,6.4,8.6,5.56,5.62,metal,.01)
    for i in range(34):
        a=i*2.399963;r=.17*math.sqrt(i)*1.12;x,y=3+r*1.25*math.cos(a),7.5+r*math.sin(a);z=2.75+.55*math.sin(i*1.7)+.02*i;h=.62+.3*((i*7)%5)/5;cyl(x,y,z,z+h,.017,warm,n=12);cyl(x,y,z+h,z+h+.34,.019,gold,n=12);cyl(x,y,z+h+.34,5.56,.003,gold,n=6)
    point(3,7.5,3.1,120,.5,(1,.80,.58));point(3,7.5,4.2,90,.5,(1,.80,.58))
    # sculpture + greenery
    box(-7.9,-7.2,9.9,10.6,0,1.05,metal,.006);put('horse_head',(-7.55,10.25,1.05),2.4,.78);spot(-6.6,8.8,5.4,150,-7.55,10.25,1.5,24)
    lathe([(0,0),(.30,0),(.40,.35),(.42,.52),(.38,.52),(.36,.46),(0,.46)],-7.6,1.6,0,metal);put('pachira_aquatica_01',(-7.6,1.6,.48),0,2.3);lathe([(0,0),(.30,0),(.40,.35),(.42,.52),(.38,.52),(.36,.46),(0,.46)],7.0,1.3,0,metal);put('island_tree_01',(7.0,1.3,.48),1,2.6)
    # ---- dressing room  x-17.2..-9.3  y2.6..11.4  h3.3
    ce=flat('ce2',(.30,.28,.26),.8);box(-17.5,-9.3,2.3,11.7,3.3,3.5,ce);box(-17.5,-17.2,2.3,11.7,0,3.3,metal);box(-17.5,-9.3,2.3,2.0,0,3.3,metal);box(-17.5,-9.3,11.7,12.0,0,3.3,metal)
    back=pbr('back','smoked_walnut_veneer',.7,(.92,.86,.80),.7,.3,rot=(0,math.pi/2,0),val=.6,sat=.62);pal=[flat(f'g{i}',c,.85) for i,c in enumerate(((.015,.015,.018),(.06,.06,.068),(.22,.21,.20),(.42,.31,.20),(.72,.67,.58),(.10,.02,.025),(.035,.05,.085),(.60,.57,.53)))]
    def bay(o,ax,s,k,w=1.32):
        """wardrobe bay: o start along axis, s=+1 opens towards +"""
        d0=.62
        def bx(a0,a1,d,e,z0,z1,m,bv=0):
            c0,c1=sorted((k+s*d,k+s*e));return box(o+a0,o+a1,c0,c1,z0,z1,m,bv) if ax=='x' else box(c0,c1,o+a0,o+a1,z0,z1,m,bv)
        bx(0,w,0,.02,.08,3.2,back);bx(-.015,.015,0,d0,0,3.24,bronze);bx(w-.015,w+.015,0,d0,0,3.24,bronze);bx(0,w,0,d0,0,.08,metal);bx(0,w,0,d0,3.2,3.3,metal)
        for z in(.62,2.72):bx(.015,w-.015,.02,d0-.03,z,z+.03,back);bx(.03,w-.03,d0-.05,d0-.035,z-.008,z,warm)
        bx(.03,w-.03,d0-.05,d0-.035,3.19,3.2,warm);bx(.02,.032,.10,.115,.7,2.70,warm);bx(w-.032,w-.02,.10,.115,.7,2.70,warm)
        return bx
    def fill(o,ax,s,k,mode,seed,w=1.32):
        r=random.Random(seed);bx=bay(o,ax,s,k,w);c=k+s*.33
        P=lambda a,d,z:(o+a,k+s*d,z) if ax=='x' else (k+s*d,o+a,z)
        if mode=='hang':
            cyl2=tube([P(.02,.33,2.50),P(w-.02,.33,2.50)],.013,gold,2);n=17;t=r.choice((0,1,2))
            for i in range(n):x,y,z=P(.10+i*(w-.2)/(n-1),.33,2.47);garment(x,y,z,.46,1.05+r.uniform(-.1,.55) if t else 1.15+r.uniform(-.05,.1),pal[r.choice(((0,1,1,2),(3,4,4,7),(5,6,0,2))[t])],'x' if ax=='x' else 'y',.035)
        else:
            for z in(1.10,1.62,2.16):bx(.015,w-.015,.02,.56,z,z+.022,back);bx(.03,w-.03,.52,.535,z-.008,z,warm)
            for z in(.65,1.122,1.642,2.182,2.75):
                for q in range(3):
                    a=(q+.5)*w/3;x,y,zz=P(a,.30,z)
                    if mode=='bags':bag(x,y,z,r.uniform(.27,.34),r.uniform(.19,.24),(cognac,pal[0],pal[4],pal[5],pal[3],pal[2])[r.randrange(6)],gold,(0 if ax=='x' else math.pi/2)+r.uniform(-.15,.15))
                    else:
                        for u in range(r.randint(3,5)):bx(a-.16,a+.16,.12,.46,z+u*.055,z+u*.055+.05,pal[r.choice((2,4,7,3,1))],.018)
    for i in range(5):
        fill(-16.4+i*1.36,'x',1,2.35,('hang','fold','hang','bags','hang')[i],i);fill(-16.4+i*1.36,'x',-1,11.65,('hang','bags','hang','fold','hang')[i],20+i)
    for i in range(5):fill(3.55+i*1.36,'y',1,-17.2,('fold','bags','mirror' if 0 else 'bags','bags','fold')[i],40+i)
    # island
    box(-14.9,-11.7,6.15,7.75,.06,.90,walh,.01);box(-14.8,-11.8,6.25,7.65,0,.06,metal);box(-14.92,-11.68,6.13,7.77,.90,.93,metal,.004);pane(-1,-1,0,0) if 0 else mesh('gt',[(-14.92,6.13,.985),(-11.68,6.13,.985),(-11.68,7.77,.985),(-14.92,7.77,.985)],[(0,1,2,3)],L.glass);box(-14.9,-11.7,6.15,6.17,.93,.985,gold);box(-14.9,-11.7,7.73,7.75,.93,.985,gold);box(-11.72,-11.70,6.15,7.75,.93,.985,gold);box(-14.8,-11.8,6.18,6.19,.955,.965,warm);box(-14.88,-11.72,6.26,6.27,.03,.045,warm);box(-11.69,-11.685,6.3,7.6,.045,.055,warm)
    for i in range(4):
        for z in(.10,.38,.64):box(-11.70,-11.685,6.2+i*.385,6.2+i*.385+.375,z,z+(.27 if z<.6 else .24),walh,.002);box(-11.685,-11.67,6.32+i*.385,6.46+i*.385,z+.19,z+.20,gold)
    for i in range(10):
        for j in range(4):box(-14.7+i*.29,-14.7+i*.29+.25,6.27+j*.35,6.27+j*.35+.31,.931,.94,flat(f'vel{(i+j)%3}',((.05,.05,.055),(.09,.02,.03),(.24,.19,.13))[(i+j)%3],.95));ball(-14.57+i*.29,6.42+j*.35,.955,.022,(gold,L.chrome)[(i*3+j)%2],.6)
    bag(-12.2,6.75,.987,.34,.24,cognac,gold,.5);put('ceramic_vase_02',(-13.9,7.2,.987),0,.36);put('brass_vase_04',(-13.55,6.7,.987),0,.2)
    ring(-13.3,6.95,2.55,.95,(0,0,0));cushbox(-10.95,-10.25,8.6,9.7,.14,.46,boucle,.005,.09);box(-10.9,-10.3,8.65,9.65,.02,.14,gold,.01)
    # ---- light
    area(-1.5,6,5.5,12,8,210,(1,.985,.965));area(-13.3,7,3.25,5,5,100,(1,.985,.965));area(0,-2.6,5.6,14,3,70,(1,.82,.60))
    for x,y in((-6,3),(-2.5,3),(-6,7),(-2.5,8.5),(1.5,2.2),(5,3)):spot(x,y,5.55,75,x,y,0,44,(1,.975,.945));cyl(x,y,5.605,5.62,.055,led2,n=24)
    for x in(-15.5,-13.3,-11.1):
        for y in(4.4,9.6):spot(x,y,3.25,38,x,y,0,62,(1,.975,.945));cyl(x,y,3.285,3.30,.045,led2,n=20)
    for i in range(9):
        x=-11.8+i*2.95
        if x<-11 or x>4.4:put(('grass_medium_02','shrub_01')[i%2],(x,-14.6,-.02),i,.6,k=i)
    for x in(-12.6,12.4):box(x-.45,x+.45,-6.5,-.8,-.02,.55,metal,.006);[put(('grass_medium_02','shrub_01')[i%2],(x,-6.0+i*.95,.5),i,.85,k=i) for i in range(6)]
    for x in(-7.5,7.5):spot(x,-.8,.03,70,x,-.3,5,50)
    world(CFG['hdr']);finish('attico')
if __name__=='__main__':build()
