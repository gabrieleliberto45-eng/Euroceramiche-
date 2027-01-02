import math,random
LAST=350
CFG=dict(hdr='qwantani_moonrise_puresky',sky=.17,rot=0,gam=1.3,sat=1.25,exp=.75)
K=[(0,3.0,-22,15.5, 0,-4,0,20),(2.8,1.4,-16,9.0, 0,0,.8,20),(5.4,0,-6.2,1.7, 0,6,2.0,19.5),(7.4,0,-.4,1.15, 0,9,1.6,19.5),(9.4,-.1,5.0,.62, .1,15,1.25,19.5),(11.2,-1.0,9.2,.9, .6,15,1.1,19.5),(13.0,-2.9,9.9,1.6, .6,14.3,.75,19),(14.6,-3.4,10.0,1.95, .6,14.1,.62,19)]
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def anim(D,t):
    D.objects['pivot'].rotation_euler=(0,0,math.radians(96)*ss((t-3.1)/2.5))
    for q in('pw','bw'):
        w=D.materials[q].node_tree.nodes;w['wave'].inputs['W'].default_value=t*.35
        if q=='pw':w['ca'].inputs['W'].default_value=t*.5
        w['drift'].inputs[1].default_value=(t*.04,t*.08,0)
    for i in range(6):D.lights[f'cn{i}'].energy=2.2*(1+.25*math.sin(t*11+i*2)+.15*math.sin(t*27+i))
def build():
    import lib as L;from lib import box,cyl,wall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,sofa,pillow,cloth,tiles,slab,pane,world,finish,gold,white,black,led,led2,soft,trav,dark,cushbox,prism,par,ring,D,link,bronze,fluted,freetub,mkwater,waterplane,curtain
    random.seed(9)
    con=pbr('con','concrete_slab_wall',.3,(.92,.94,1),.9,.6,val=.95,sat=.3);conc=pbr('conc','brushed_concrete',.4,(.9,.93,1),.8,.4,val=.8,sat=.3);pav=pbr('pav','square_concrete_pavers',.35,(.9,.93,1),.5,.5,val=.9,sat=.3);wal=pbr('wal','smoked_walnut_veneer',.7,(1,.82,.68),.7,.3,rot=(0,math.pi/2,0),val=1.0);grv=pbr('grv','gravel_floor_02',.6,(.6,.62,.7),1,1,val=.6,sat=.3);gr=pbr('gr','leafy_grass',.4,(.55,.8,.6),1,1,val=.55)
    warm=flat('warm',(1,1,1),em=(1,.74,.44),es=9);cool=flat('cool',(1,1,1),em=(.75,.86,1),es=6);tw=cloth('tw',(.74,.72,.68),(.85,.83,.80),90,.8);blu=cloth('blu',(.02,.035,.10),(.03,.05,.14),70,.5);cer=flat('cer',(.86,.85,.83),.12,**{'Coat Weight':.6});mirror=flat('mirror',(.9,.9,.9),.01,1)
    T=L.tilemat('tile','darkblue.png',.045,.35,sat=1.45,val=1.2)
    pw=mkwater('pw',(.004,.05,.10),(.02,.38,.62),.42,1.4,.12,.06);tn=pw.node_tree;bs=next(q for q in tn.nodes if q.type=='BSDF_PRINCIPLED')
    vo=tn.nodes.new('ShaderNodeTexVoronoi');vo.feature='SMOOTH_F1';vo.voronoi_dimensions='4D';vo.name='ca';vo.inputs['Scale'].default_value=1.7;nn=tn.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=1.1;mxv=tn.nodes.new('ShaderNodeVectorMath');mxv.operation='ADD';gg=tn.nodes.new('ShaderNodeNewGeometry');tn.links.new(gg.outputs['Position'],nn.inputs['Vector']);tn.links.new(gg.outputs['Position'],mxv.inputs[0]);tn.links.new(nn.outputs[1],mxv.inputs[1]);tn.links.new(mxv.outputs[0],vo.inputs['Vector'])
    cr=tn.nodes.new('ShaderNodeValToRGB');tn.links.new(vo.outputs['Distance'],cr.inputs[0]);cr.color_ramp.elements[0].position=.25;cr.color_ramp.elements[0].color=(.02,.12,.24,1);cr.color_ramp.elements[1].position=.85;cr.color_ramp.elements[1].color=(.22,.95,1,1);tn.links.new(cr.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.16
    bw=mkwater('bw',(.02,.10,.14),(.02,.2,.28),.08,3.2,.08,.03)
    # ---- exterior court
    box(-60,60,-60,40,-.6,-.3,gr)
    box(-9.5,9.5,-20,-.1,-.5,-.06,pav)
    for s in(-1,1):
        a,b=(1.35,5.6) if s>0 else (-5.6,-1.35);waterplane(a,b,-17,-3,-.02,pw)
        for x in(a,b):box(x-.06,x+.06,-17.06,-2.94,-.10,.03,conc);
        for y in(-17,-3):box(a,b,y-.06,y+.06,-.10,.03,conc)
        for x in(a+.07,b-.07):box(x-.008,x+.008,-16.9,-3.1,-.018,-.004,cool)
    for i in range(12):box(-1.05,1.05,-17+i*1.22,-17+i*1.22+1.08,-.06,.03,conc,.01);box(-1.0,1.0,-17+i*1.22+1.085,-17+i*1.22+1.11,-.05,-.02,warm)
    # facade: central tower + wings
    wall('x',-2.6,2.6,-.5,0,0,5.6,[(-1.15,1.15,0,4.0)],con)
    for s in(-1,1):
        a,b=(2.6,9.8) if s>0 else (-9.8,-2.6)
        box(a,b,-.2,.2,3.55,4.4,con);[box(a+(b-a)*i/4-.04,a+(b-a)*i/4+.04,-.12,-.02,0,3.55,black) for i in range(5)];pane(a,b,0,3.55,-.06)
        box(a,b,-1.8,8.0,3.9,4.25,con);box(a,b,-1.8,-1.78,3.88,3.9,warm);box(a,b,5,5.2,0,3.55,wal);box(a,b,0,5,-.3,0,pav);area((a+b)/2,2.4,3.45,5,3,85,(1,.82,.58));box((a+b)/2-1.4,(a+b)/2+1.4,3.5,4.3,.1,.75,tw,.1);point((a+b)/2+2.4,3.6,1.3,14)
        for i in range(3):box(a+.7+i*2.2,a+2.3+i*2.2,4.94,4.99,.5,3.0,L.flat(f'pn{s}{i}',(.10,.13,.22) if i%2 else (.35,.24,.12),.5))
    box(-2.8,2.8,-.7,8.2,5.6,5.8,con);box(-2.6,2.6,-.72,-.70,5.56,5.6,warm);box(-9.8,9.8,8.0,17.8,4.3,4.6,grv);box(-9.9,9.9,17.6,17.9,4.3,4.85,con);box(-9.9,-9.7,-1.8,17.9,4.25,4.7,con);box(9.7,9.9,-1.8,17.9,4.25,4.7,con);box(-9.8,9.8,-1.8,-1.6,4.25,4.6,con)
    box(-9.8,-2.7,-1.7,8,4.24,4.27,grv);box(2.7,9.8,-1.7,8,4.24,4.27,grv)
    for x,y in((-6.2,3),(6.2,3),(-4,11.5),(4,11.5)):box(x-.9,x+.9,y-.9,y+.9,4.5,4.75,con);box(x-.75,x+.75,y-.75,y+.75,4.75,4.77,soft)
    # LED jamb and pivot door
    for x in(-1.17,1.15):box(x,x+.02,-.52,-.5,0,4.0,warm)
    box(-1.17,1.17,-.52,-.5,4.0,4.02,warm)
    P=[box(-.35,1.80,-.045,.045,.02,3.96,wal,.004),box(1.55,1.58,-.09,-.05,.5,3.2,gold),box(1.55,1.58,.05,.09,.5,3.2,gold)]+[box(-.33+i*.12,-.31+i*.12,-.055,-.045,.02,3.96,black) for i in range(18)]
    par(P,'pivot',(-.79,-.22,0))
    # ---- corridor  x -1.7..1.7, y0..8
    box(-8,8,-.5,17.5,-.4,-.004,dark);tiles('floor',(-6.6,-.5,0),(1,0,0),(0,1,0),22,15,T)
    box(-1.95,-1.7,0,8.3,0,4.3,wal);box(1.7,1.95,0,8.3,0,4.3,wal);box(-1.7,1.7,0,8.3,4.0,4.3,black)
    fluted('y',0,8.3,-1.7,0,4.0,wal,.075,.036,1);fluted('y',0,8.3,1.7,0,4.0,wal,.075,.036,-1)
    for i in range(5):
        y=1.3+i*1.6
        for x in(-1.665,1.645):box(x,x+.02,y-.05,y+.05,0,3.985,black);box(x-.004 if x>0 else x+.004,x+.016 if x>0 else x+.024,y-.012,y+.012,0,3.975,warm)
        box(-1.66,1.66,y-.05,y+.05,3.96,4.0,black);box(-1.65,1.65,y-.012,y+.012,3.952,3.962,warm);area(0,y,3.9,2.6,.2,13,(1,.80,.55))
    # ---- spa  x-6.5..6.5  y8.3..16.5  h4.3
    wall('x',-6.5,6.5,8.0,8.3,0,4.3,[(-1.7,1.7,0,4.0)],conc);box(-6.5,6.5,8.3,16.5,4.2,4.3,flat('ceil',(.10,.10,.115),.8))
    box(-6.5,6.5,16.5,16.8,0,4.3,dark);slab((-2.4,16.44,0),(1,0,0),(0,0,1),6.0,4.2,T);box(-2.44,-2.40,16.3,16.5,0,4.2,gold);box(3.6,3.64,16.3,16.5,0,4.2,gold)
    fluted('x',-6.5,-2.44,16.46,0,4.2,wal,.075,.036,-1);fluted('x',3.64,6.5,16.46,0,4.2,wal,.075,.036,-1)
    box(-2.4,3.6,16.36,16.40,4.12,4.16,warm);area(.6,16.1,4.1,6,.3,55,(1,.84,.62),rot=(math.radians(18),0,0))
    # left glazing on garden
    for y in(8.35,10.4,12.45,14.5,16.45):box(-6.55,-6.45,y-.035,y+.035,0,4.2,black)
    pane(8.3,16.5,0,4.2,-6.5,'y')
    box(6.4,6.7,8.3,16.5,0,4.3,conc)
    # platform + tub
    box(-1.7,3.0,12.6,16.4,-.02,.14,dark);slab((-1.7,12.6,.142),(1,0,0),(0,1,0),4.7,3.8,T,1);slab((-1.7,12.598,0),(1,0,0),(0,0,1),4.7,.14,T);slab((-1.702,16.4,0),(0,-1,0),(0,0,1),3.8,.14,T);slab((3.002,12.6,0),(0,1,0),(0,0,1),3.8,.14,T);box(-1.6,2.9,12.63,12.65,.004,.016,warm) if False else box(-1.72,3.02,12.575,12.59,.003,.014,warm)
    freetub(.75,14.4,.142,cer);o=lathe([(0,0),(.41,0)],0,0,0,bw,64,'tubw');o.scale=(1.9,1,1);o.location=(.75,14.4,.142+.50)
    tube([(2.15,14.95,.142),(2.15,14.95,1.05),(2.0,14.88,1.18),(1.62,14.70,1.16),(1.55,14.67,1.05)],.016,gold);cyl(2.15,14.95,.142,.155,.06,gold);tube([(2.15,14.95,.85),(2.02,14.85,.85)],.012,gold)
    # vanity right wall
    box(5.7,6.4,9.2,13.4,.55,.90,wal,.004);slab((5.68,9.18,.905),(1,0,0),(0,1,0),.72,4.24,T);box(5.68,6.4,9.18,13.42,.88,.904,black);box(5.75,6.38,9.25,13.35,.535,.548,warm)
    for y in(10.2,12.4):
        lathe([(0,.0),(.16,0),(.235,.13),(.225,.135),(.15,.02),(0,.015)],6.02,y,.907,cer,48);tube([(6.3,y,.907),(6.3,y,1.2),(6.2,y,1.27),(6.08,y,1.2)],.012,gold)
        o=cyl(0,0,-.012,.012,.52,mirror,n=96);o.rotation_euler=(0,math.pi/2,0);o.location=(6.37,y,1.85);o=lathe([(.52,-.01),(.55,-.01),(.55,.02),(.52,.02),(.52,-.01)],0,0,0,warm,96);o.rotation_euler=(0,-math.pi/2,0);o.location=(6.38,y,1.85);point(5.9,y,1.9,16)
    # lounge / towels
    load('Ottoman_01','ceramic_vase_01','ceramic_vase_02','brass_vase_02','brass_vase_04','potted_plant_04','calathea_orbifolia_01','pachira_aquatica_01','island_tree_01','island_tree_02','fern_02','shrub_04','shrub_01','grass_medium_02','bronze_ray_statue','antique_ceramic_vase_01','rock_moss_set_01')
    box(-5.6,-3.6,13.2,14.1,.12,.36,wal,.01);cushbox(-5.55,-3.65,13.25,14.05,.36,.50,tw,.008,.05);cushbox(-5.5,-5.0,13.3,14.0,.48,.68,blu,.01,.08,2);[cyl(x,y,0,.13,.02,gold,n=12) for x in(-5.5,-3.7) for y in(13.3,14.0)]
    cyl(-3.15,13.6,0,.45,.2,gold,.004);put('ceramic_vase_02',(-3.15,13.6,.45),0,.24)
    for i in range(3):cushbox(-.95,-.45,15.1,15.45,.144+i*.10,.144+i*.10+.095,tw,.004,.045,i)
    put('potted_plant_04',(5.95,11.3,.907),0,.38);put('brass_vase_04',(6.1,9.5,.907),0,.22);put('island_tree_02',(-5.4,15.5,.42),1,2.5);lathe([(0,0),(.27,0),(.36,.3),(.38,.45),(.34,.45),(.32,.40),(0,.40)],-5.4,15.5,0,black)
    # candles
    for i,(x,y,z,h) in enumerate(((-1.35,12.95,.143,.22),(-1.15,13.12,.143,.14),(-1.42,13.25,.143,.10),(2.7,12.9,.143,.20),(2.5,13.05,.143,.12),(2.75,13.2,.143,.09))):
        cyl(x,y,z,z+h,.045,flat(f'wax{i}',(.9,.84,.72),.5,em=(1,.62,.28),es=.45),.006,24);ball(x,y,z+h+.03,.011,L.flame,2.0);l=D.lights.new(f'cn{i}','POINT');l.energy=2.2;l.color=(1,.55,.22);l.shadow_soft_size=.02;o=link(D.objects.new(f'cn{i}',l));o.location=(x,y,z+h+.05);o.visible_camera=False
    # pendant cluster over tub
    for i,(x,y,z) in enumerate(((-.35,14.6,2.7),(-.05,14.2,3.05),(1.75,14.7,2.55),(1.5,14.1,2.95),(.7,14.9,3.2))):ball(x,y,z,.10,L.globe);cyl(x,y,z+.09,4.2,.004,gold,n=8);point(x,y,z,13,.1)
    # garden left + ext
    for i in range(9):put(('fern_02','shrub_04','grass_medium_02')[i%3],(-7.4-random.random()*1.5,8.6+i*.95,-.3),i,random.uniform(.5,1.1),k=i)
    for x,y,h,r in((-9.6,11,5,0),(-9.0,15,5.5,2),(-12,-6,6.5,1),(12,-7,7,3),(-13,-15,7,4),(13,-16,6.5,5),(-14,4,7.5,2),(14,5,7.5,1),(-7,21,8,1),(5,22,9,2),(-16,14,8,2),(16,15,8,1)):
        put(('island_tree_01','island_tree_02')[int(abs(x*3))%2],(x,y,-.3),r,h);spot(x*.90,y-1.2,-.2,150 if y<8 else 90,x,y,4.5,80,(1,.82,.6))
    for i in range(10):
        for s in(-1,1):put(('grass_medium_02','shrub_04','fern_02')[i%3],(s*(6.9+random.random()*1.6),-18+i*1.7,-.1),i*s,random.uniform(.5,.95),k=i)
    area(-9,12,5,3,8,45,(.6,.75,1))
    for i in range(8):
        for s in(-1,1):cyl(s*6.4,-18+i*2.3,-.1,.45,.04,black,n=14);cyl(s*6.4,-18+i*2.3,.36,.43,.042,led2,n=14);point(s*6.5,-18+i*2.3,.6,14,.05)
    # interior light
    area(1,11.5,3.9,6,4,120,(1,.92,.80));[box(-6.5,6.5,8.5+i*.16,8.5+i*.16+.07,4.08,4.2,wal) for i in range(48)]
    for x,y in((-3.5,10),(-3.8,13.2),(2.8,10.2),(.75,14.3),(4.4,12)):spot(x,y,4.05,80,x,y,0,40,(1,.86,.68));cyl(x,y,4.06,4.075,.055,led2,n=24)
    for x in(-2.0,2.0):spot(x,-1.0,.05,110,x,-.5,6,45)
    world(CFG['hdr']);finish('notte')
if __name__=='__main__':build()
