import math,random
LAST=350
CFG=dict(hdr='qwantani_dawn_puresky',sky=.30,rot=150,gam=1.5,sat=1.25,exp=.45)
K=[(0,-7.6,-17,3.9, .6,0,2.9,20),(2.6,-4.2,-11.5,2.5, .4,0,2.7,20),(5.0,-.3,-4.0,1.5, .1,4,2.4,20),(6.9,.35,.9,1.05, -1.2,6.5,1.55,19.5),(8.9,1.0,3.0,.62, -1.1,7.6,1.3,19.5),(10.9,1.75,5.6,.95, 1.5,11,1.1,19.5),(12.8,2.5,8.0,1.5, -.5,12.6,1.0,19),(14.6,2.9,8.3,1.75, -1.0,12.4,.9,18.5)]
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
def anim(D,t):
    x=ss((t-3.1)/2.2);D.objects['doorL'].location.x=-1.42*x;D.objects['doorR'].location.x=1.42*x
    f=D.materials['fire'].node_tree.nodes;f['flick'].inputs['W'].default_value=t*.7;f['fmap'].inputs['Location'].default_value[1]=-t*1.3
    D.lights['firel'].energy=70*(1+.12*math.sin(t*9)+.08*math.sin(t*23+1))
    for i in range(3):
        v=(.55,.75,.95)[i];o=D.objects[f'snow{i}'];z=(t*v)%12;o.location=(.25*math.sin(t*.7+i)-t*.10,0,-z);q=D.objects[f'snowb{i}'];q.location=(o.location.x,0,12-z)
def build():
    import lib as L;from lib import box,cyl,wall,pbr,flat,mesh,put,load,area,spot,point,ball,tube,lathe,sofa,pillow,cloth,tiles,slab,pane,sun,world,finish,gold,white,black,led,led2,soft,trav,dark,cushbox,prism,par,bed,ring,D,link,nt,bronze,curtain,Vector,bpy
    import numpy as np
    from mathutils import noise
    random.seed(5)
    stone=pbr('stone','stacked_stone_wall',.45,(1,.95,.88),1,1.2,val=1.0,sat=.6);tim=pbr('tim','weathered_brown_planks',.5,(1,.80,.62),.9,.6,val=1.0,rot=(0,math.pi/2,0));larch=pbr('larch','japanese_cedar_planks',.45,(1,.90,.78),.8,.4,val=1.0,sat=.62,rot=(0,math.pi/2,0));beam=pbr('beam','dark_wooden_planks',.6,(1,.85,.7),.9,.5,val=1.3);oak=pbr('oak','oak_veneer_01',.7,(1,.88,.72),.8,.3)
    plas=pbr('plas','white_stucco',.5,(1,.94,.86),1,.3,val=1.1,sat=.3);snow=cloth('snow',(.74,.79,.88),(.80,.85,.93),3.5,.9);roof=pbr('roof','roof_slates_02',.5,(1,1,1),.8,1,val=.7)
    lin=cloth('lin',(.64,.58,.48),(.80,.75,.66),75,.7);fur=cloth('fur',(.66,.62,.56),(.86,.83,.77),26,1.6);rust=cloth('rust',(.36,.12,.05),(.46,.18,.08),60,.6);grey=cloth('grey',(.17,.17,.17),(.26,.255,.25),70,.6);wh=cloth('wh',(.80,.78,.74),(.88,.86,.82),50,.25);olive=cloth('olive',(.13,.14,.08),(.19,.20,.12),60,.5)
    T=L.tilemat('tile','vmiele.png',.36,.12,sat=1.08,val=.92,bump=.12)
    W=5.2;EZ=3.3;RZ=7.4;Y1=13.6  # half width, eave, ridge
    # snow terrain
    n=150;v=[];f=[]
    for i in range(n+1):
        for j in range(n+1):
            x=-45+90*i/n;y=-45+90*j/n;h=.55*noise.noise(Vector((x*.12,y*.12,3)))+.10*noise.noise(Vector((x*.7,y*.7,1)))+.25
            d=max(0,min(1,(max(abs(x)-7.2,(-5.0-y))/3.5)));pth=max(0,1-abs(x-(.0+.10*(y+5)*0))/1.5) if y<-4 else 0
            z=-.42+h*d+.35*d-.35*pth*d+max(0,(abs(x)-13)*.10)+max(0,(y-18)*.10);
            if abs(x)<10 and y>-3.5 and y<17:z=-.7
            v.append((x,y,z))
    for i in range(n):
        for j in range(n):k=i*(n+1)+j;f.append((k,k+n+1,k+n+2,k+1))
    g=mesh('terrain',v,f,snow)
    for p in g.data.polygons:p.use_smooth=True
    # mountains
    n=420;NJ=110;v=[];f=[]
    for i in range(n+1):
        for j in range(NJ+1):
            a=math.radians(-20+220*i/n);r=120+j*2.6;x=r*math.cos(a);y=r*math.sin(a);q=Vector((x*.012,y*.012,7));h=(1-abs(noise.noise(q)))**2*62+(1-abs(noise.noise(q*2.6)))**2*24+(1-abs(noise.noise(q*6)))*9+noise.noise(q*15)*3.2+noise.noise(q*34)*1.3
            v.append((x,y,-12+h*math.sin(math.pi*min(1,j/82+.02))))
    for i in range(n):
        for j in range(NJ):k=i*(NJ+1)+j;f.append((k,k+NJ+1,k+NJ+2,k+1))
    mt,nn,b=nt('mount');ge=nn.nodes.new('ShaderNodeNewGeometry');sp=nn.nodes.new('ShaderNodeSeparateXYZ');cr=nn.nodes.new('ShaderNodeValToRGB');nn.links.new(ge.outputs['Normal'],sp.inputs[0]);nn.links.new(sp.outputs[2],cr.inputs[0]);nn.links.new(cr.outputs[0],b.inputs['Base Color']);cr.color_ramp.elements[0].position=.55;cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[0].color=(.10,.115,.145,1);cr.color_ramp.elements[1].color=(.70,.78,.90,1);b.inputs['Roughness'].default_value=1
    mo=mesh('mounts',v,f,mt)
    for p in mo.data.polygons:p.use_smooth=True
    # deck + floor
    box(-7.0,7.0,-3.6,0,-.5,-.05,tim);box(-W,W,0,Y1,-.4,-.004,dark);L.tilesr('floor',(-5.4,0,0),(1,0,0),(0,1,0),18,12,T,rot=False)
    box(-7.0,-1.8,-3.6,-1.0,-.05,.13,snow,.06);box(1.8,7.0,-3.6,-1.0,-.05,.12,snow,.06)
    # side walls, stone wings
    box(-W-.4,-W,0,Y1,0,EZ+.2,stone);box(W,W+.4,0,Y1,0,EZ+.2,stone);box(-W-.42,-W+.55,-.6,.0,-.3,EZ+.1,stone);box(W-.55,W+.42,-.6,.0,-.3,EZ+.1,stone)
    box(-W,-W+.02,0,Y1,0,EZ+.1,larch)
    # roof slabs
    def rf(x0,z0,x1,z1,th,y0,y1,m):return prism([(x0,z0),(x1,z1),(x1,z1+th),(x0,z0+th)],'x',y0,y1,m)
    sl=(RZ-EZ)/W
    for s in(-1,1):
        E=W+1.5;ze=RZ-sl*E
        rf(s*E,ze,0,RZ,.10,-2.2,Y1+1,larch);rf(s*E,ze+.10,0,RZ+.10,.16,-2.2,Y1+1,beam);rf(s*(E+.03),ze+.26,0,RZ+.26,.42,-2.12,Y1+1,snow)
        rf(s*(E+.02),ze-.02,0,RZ-.02,.36,-2.26,-2.18,beam)
    # trusses
    for y in(.12,2.7,5.3):
        for s in(-1,1):rf(s*W,EZ-.18,0,RZ-.18,.22,y-.09,y+.09,beam)
        box(-W,W,y-.09,y+.09,EZ-.1,EZ+.12,beam);box(-.09,.09,y-.09,y+.09,EZ+.1,RZ-.1,beam)
    # front glazing
    for x in(-W+.6,-3.0,-1.5,1.5,3.0,W-.6):box(x-.04,x+.04,-.10,.02,0,EZ+ (W-abs(x))*sl-.05,black)
    box(-W+.5,W-.5,-.10,.02,2.72,2.80,black)
    mesh('gl',[(-W,-.04,2.8),(W,-.04,2.8),(W,-.04,EZ),(0,-.04,RZ),(-W,-.04,EZ)],[(0,1,2,3,4)],L.glass);pane(-W+.55,-1.5,0,2.72,-.04);pane(1.5,W-.55,0,2.72,-.04)
    for s,nm in((-1,'doorL'),(1,'doorR')):
        a,b_=(-1.5,0) if s<0 else (0,1.5);P=[pane(a,b_,.03,2.7,-.15),box(a,a+.05,-.18,-.12,.02,2.72,black),box(b_-.05,b_,-.18,-.12,.02,2.72,black),box(a,b_,-.18,-.12,.02,.08,black),box(a,b_,-.18,-.12,2.66,2.72,black)];par(P,nm)
    # divider wall living/bedroom at y=7.6 with opening
    P=[(-W,0),(.7,0),(.7,2.65),(3.3,2.65),(3.3,0),(W,0),(W,EZ),(0,RZ),(-W,EZ)];prism(P,'x',7.6,7.85,plas)
    for a,b_,c,d in((.62,.72,0,2.72),(3.28,3.38,0,2.72),(.62,3.38,2.64,2.74)):box(a,b_,7.56,7.89,c,d,oak)
    # stone chimney + suspended fireplace
    box(-W+.02,-3.1,6.9,7.6,0,6.0,stone) if False else None
    slabx=box(-W+.02,-1.9,7.25,7.62,0,5.9,stone)
    fx,fy=-2.35,5.35
    lathe([(0,.38),(.52,.40),(.72,.60),(.74,.78),(.70,.80),(.68,.62),(.50,.47),(0,.46)],fx,fy,0,black);lathe([(.74,1.28),(.76,1.30),(.62,1.62),(.30,1.92),(.13,2.05),(.13,6.6)],fx,fy,0,black);lathe([(.70,1.28),(.60,1.60),(.28,1.88),(0,1.9)],fx,fy,0,black)
    for a in(0,2.1,4.2):cyl(fx+.70*math.cos(a+.3),fy+.70*math.sin(a+.3),.78,1.30,.018,black,n=12)
    for a in(0,1.05,2.1):
        c,s_=math.cos(a)*.42,math.sin(a)*.42;mesh('fire',[(fx-c,fy-s_,.50),(fx+c,fy+s_,.50),(fx+c,fy+s_,1.22),(fx-c,fy-s_,1.22)],[(0,1,2,3)],L.fire,[(.3,0),(.62,0),(.62,1),(.3,1)])
    for i,a in enumerate((.2,1.3,2.4)):
        o=cyl(0,0,-.28,.28,.055,tim,n=16);o.rotation_euler=(math.pi/2,0,a);o.location=(fx,fy,.53+.03*i)
    l=D.lights.new('firel','POINT');l.energy=70;l.color=(1,.45,.15);l.shadow_soft_size=.25;o=link(D.objects.new('firel',l));o.location=(fx,fy,1.0);o.visible_camera=False;o.visible_glossy=False
    cyl(fx,fy,.0,.02,.95,black,.003)
    # living furniture
    sofa(-4.35,3.2,3.0,math.pi/2,lin,3);cushbox(-3.9,-1.5,1.7,4.4,.002,.045,fur,.01,.02,3)
    for (x,y,r,h) in((-2.75,3.0,.36,.36),(-2.25,3.45,.24,.46)):cyl(x,y,.03,h,r,tim,.012)
    pillow(-4.52,2.1,.73,0,0,math.pi/2+.15,rust);pillow(-4.5,4.3,.73,0,0,math.pi/2-.12,olive);pillow(-4.36,2.5,.70,0,.1,math.pi/2+.1,grey,.42)
    load('mid_century_lounge_chair','ceramic_vase_01','ceramic_vase_02','ceramic_vase_04','brass_vase_02','wooden_bowl_01','wooden_candlestick','potted_plant_02','pachira_aquatica_01','fir_sapling_medium','island_tree_02','book_encyclopedia_set_01','hanging_picture_frame_01','potted_plant_04','bronze_whale_statue','modern_arm_chair_01')
    put('modern_arm_chair_01',(3.7,3.2,0),-math.pi/2-.35,.82);put('modern_arm_chair_01',(3.8,5.2,0),-math.pi/2+.25,.82);cyl(4.35,4.2,0,.45,.22,tim,.01);put('ceramic_vase_02',(4.35,4.2,.45),0,.28)
    put('wooden_bowl_01',(-2.75,3.0,.36),0,.09);put('ceramic_vase_04',(-2.25,3.45,.46),0,.26);put('pachira_aquatica_01',(4.5,6.9,0),2,2.1);put('potted_plant_02',(4.5,1.0,0),0,1.0)
    for i in range(9):   # log niche
        for j in range(6):o=cyl(0,0,-.2,.2,.075,tim,n=14);o.rotation_euler=(math.pi/2,0,0);o.location=(-4.95+i*.155+(j%2)*.07,7.18,.10+j*.135)
    for i,(x,z) in enumerate(((0,4.6),(-1.2,4.1),(1.1,4.2),(.4,3.7))):   # pendant globes
        ball(x*.8,3.9+.4*math.sin(i*2),z,.13,L.globe);point(x*.8,3.9+.4*math.sin(i*2),z,26,.13);cyl(x*.8,3.9+.4*math.sin(i*2),z+.12,RZ-abs(x*.8)*sl-.1,.005,black,n=8)
    # wall console + art
    box(-1.5,.35,7.18,7.6,.42,.80,oak,.006);box(-1.48,.33,7.17,7.185,.60,.606,black);put('ceramic_vase_01',(-1.2,7.4,.80),0,.36);put('ceramic_vase_02',(-.9,7.42,.80),1,.24);put('book_encyclopedia_set_01',(-.1,7.4,.80),0,.22);put('bronze_whale_statue',(-.45,7.38,.80),0,.16)
    art=L.D.materials.new('art');art.use_nodes=True;tx=art.node_tree.nodes.new('ShaderNodeTexImage');tx.image=L.img(L.R+'/v4/art.jpg');pb=next(q for q in art.node_tree.nodes if q.type=='BSDF_PRINCIPLED');art.node_tree.links.new(tx.outputs[0],pb.inputs['Base Color']);pb.inputs['Roughness'].default_value=.7
    mesh('art',[(-1.4,7.555,1.35),(.25,7.555,1.35),(.25,7.555,2.75),(-1.4,7.555,2.75)],[(0,1,2,3)],art,[(0,0),(1,0),(1,1),(0,1)]);[box(a,b_,7.54,7.6,c,d,black) for a,b_,c,d in((-1.43,-1.4,1.32,2.78),(.25,.28,1.32,2.78),(-1.4,.25,1.32,1.35),(-1.4,.25,2.75,2.78))];spot(-.55,6.3,4.2,45,-.55,7.6,1.8,42)
    # bedroom
    slats=[box(-W+.02+i*.13,-W+.02+i*.13+.075,13.38,13.45,0,EZ+min(i*.13,2*W-i*.13)*sl-.1,oak) for i in range(int(2*W/.13)) if abs(-W+.02+i*.13-(-1.0))<2.15]
    wall('x',-W,W,13.45,Y1,0,EZ,[(1.6,4.4,.5,2.75)],plas);mesh('gb',[(-W,13.45,EZ),(W,13.45,EZ),(0,13.45,RZ)],[(0,1,2)],plas)
    for x in(1.6,3.0,4.4):box(x-.03,x+.03,13.5,13.58,.5,2.75,black)
    for z in(.5,2.75):box(1.6,4.4,13.5,13.58,z-.03,z+.03,black)
    pane(1.6,4.4,.5,2.75,13.55);box(1.4,4.6,13.0,13.45,.38,.46,oak);cushbox(1.5,4.5,12.98,13.42,.46,.56,lin,.004,.04)
    bed(-1.0,13.22,0,2.0,2.15,grey,wh,wh,rust);cushbox(-2.9,1.1,10.3,12.6,.002,.05,fur,.01,.02,8)
    for x in(-2.55,.55):
        box(x-.27,x+.27,12.85,13.3,.18,.52,tim,.006);ball(x,13.05,1.42,.095,L.globe);cyl(x,13.05,1.5,3.6,.005,black,n=8);point(x,13.05,1.42,16,.1)
    put('ceramic_vase_01',(-2.6,13.0,.52),0,.26);put('book_encyclopedia_set_01',(.6,13.05,.52),0,.2)
    box(-1.75,-.25,10.35,10.8,.30,.46,lin,.05);[cyl(x,y,0,.31,.02,oak,n=12) for x in(-1.65,-.35) for y in(10.42,10.73)]
    box(-W+.03,-W+.6,8.3,11.6,0,2.4,oak);[box(-W+.6,-W+.606,8.3+i*.55,8.3+i*.55+.545,.05,2.35,oak) for i in range(6)];put('potted_plant_02',(4.4,9.0,0),1,1.1)
    # exterior trees
    for x,y,h,r in((-9.5,-6,6.5,0),(9.2,-5,7.5,2),(-11.5,1,8,4),(11,2,9,1),(-13,-11,7.5,3),(12.6,-11,8,5),(-16,-2,9.5,2),(16,-4,10,4),(4.8,-10.5,3.2,1),(-6.8,-3.9,2.6,2),(3.6,19.5,5,2),(6.5,21,7,1),(1.0,22,7.5,3),(-8,20,9,0),(-20,8,11,1),(20,8,11,3),(-14,14,10,4),(14,15,10,2),(8.5,-16,6,4)):
        put('fir_sapling_medium',(x,y,-.15),r,h,k=int(abs(x)*7))
    
    # snow on foliage
    for m in D.materials:
        if ('fir' in m.name.lower() or 'boulder' in m.name.lower()) and m.use_nodes:
            t=m.node_tree;b=next((q for q in t.nodes if q.type=='BSDF_PRINCIPLED'),None)
            if not b:continue
            ge=t.nodes.new('ShaderNodeNewGeometry');sp=t.nodes.new('ShaderNodeSeparateXYZ');cr=t.nodes.new('ShaderNodeMapRange');cr.inputs[1].default_value=.35;cr.inputs[2].default_value=.9;t.links.new(ge.outputs['Normal'],sp.inputs[0]);ab=t.nodes.new('ShaderNodeMath');ab.operation='ABSOLUTE';t.links.new(sp.outputs[2],ab.inputs[0]);t.links.new(ab.outputs[0],cr.inputs[0])
            mx=t.nodes.new('ShaderNodeMix');mx.data_type='RGBA';s=b.inputs['Base Color'];
            if s.is_linked:t.links.new(s.links[0].from_socket,mx.inputs[6])
            t.links.new(cr.outputs[0],mx.inputs[0]);mx.inputs[7].default_value=(.80,.86,.94,1);t.links.new(mx.outputs[2],s)
    # lanterns along the path
    for i in range(6):
        for s in(-1,1):
            y=-15+i*2.1;box(s*1.75-.09,s*1.75+.09,y-.09,y+.09,-.1,.18,black);box(s*1.75-.11,s*1.75+.11,y-.11,y+.11,.36,.40,black);box(s*1.75-.11,s*1.75+.11,y-.11,y+.11,.40,.46,snow,.02);box(s*1.75-.07,s*1.75+.07,y-.07,y+.07,.18,.36,led);point(s*1.75,y,.55,9,.07)
    # snowfall
    fl=flat('flake',(.9,.95,1),.6,em=(.7,.8,1),es=.35)
    for i in range(3):
        v=[];f=[];oc=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)];fc=[(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]
        for q in range(1500):
            x,y,z=random.uniform(-14,14),random.uniform(-19,-2.6),random.uniform(0,12);r=random.uniform(.006,.013)
            if min(math.hypot(x-(k0[1]+(k1[1]-k0[1])*w),y-(k0[2]+(k1[2]-k0[2])*w)) for k0,k1 in zip(K[:3],K[1:4]) for w in(0,.25,.5,.75,1))<1.5:continue
            k=len(v);v+=[(x+a*r,y+b*r,z+c*r) for a,b,c in oc];f+=[(a+k,b+k,c+k) for a,b,c in fc]
        o=mesh(f'snow{i}',v,f,fl);o2=o.copy();o2.name=f'snowb{i}';link(o2)
    # lights
    area(0,3.6,5.6,5,5,165,(1,.88,.72));area(0,10.6,4.6,5,4,105,(1,.88,.72))
    for x,y in((-3.2,2.6),(1.6,2.2),(2.0,5.6),(3.6,4.2)):spot(x,y,4.9,75,x,y,0,46)
    for x,y in((-1,11.6),(2.4,9.6),(2.6,12)):spot(x,y,4.4,50,x,y,0,50)
    spot(-3.4,6.3,.1,70,-3.4,7.3,4,60);
    for x in(-5.2,5.2):spot(x,-1.0,.05,60,x,-.6,4,50)
    for y in(1.0,3.0,5.0,7.0):box(-W+.02,-W+.05,y,y+.02,0,EZ,led2) if False else None
    world(CFG['hdr']);finish('chalet')
if __name__=='__main__':build()
