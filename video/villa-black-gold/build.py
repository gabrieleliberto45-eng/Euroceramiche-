import bpy,math,os,random,sys
from mathutils import Vector,Euler
import numpy as np
R=os.path.abspath('..');PH=R+'/ph'
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;D=bpy.data
def link(o):S.collection.objects.link(o);return o
# ---------- materials
def nt(name):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes.get('Principled BSDF') or n.nodes.new('ShaderNodeBsdfPrincipled');return m,n,b
def flat(name,col,r=.5,metal=0,em=None,es=0,**k):
    m,n,b=nt(name);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=metal
    if em:b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    for a,v in k.items():b.inputs[a].default_value=v
    return m
def img(p,cs=None):
    i=D.images.load(p,check_existing=True)
    if cs:i.colorspace_settings.name=cs
    return i
def pbr(name,t,scale=1,tint=(1,1,1),rm=1,ns=.6,rot=(0,0,0),val=1,sat=1):
    m,n,b=nt(name);N=n.nodes;L=n.links
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3;mp.inputs['Rotation'].default_value=rot
    geo=N.new('ShaderNodeNewGeometry');L.new(geo.outputs['Position'],mp.inputs[0])
    def tx(f,cs=None):
        x=N.new('ShaderNodeTexImage');x.image=img(f'{PH}/t/{t}/{f}.jpg',cs);x.projection='BOX';x.projection_blend=.15;L.new(mp.outputs[0],x.inputs[0]);return x
    d=tx('Diffuse');hs=N.new('ShaderNodeHueSaturation');hs.inputs['Value'].default_value=val;hs.inputs['Saturation'].default_value=sat;L.new(d.outputs[0],hs.inputs['Color'])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L.new(hs.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(*tint,1);L.new(mx.outputs[2],b.inputs['Base Color'])
    r=tx('Rough','Non-Color');mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';mm.inputs[1].default_value=rm;L.new(r.outputs[0],mm.inputs[0]);L.new(mm.outputs[0],b.inputs['Roughness'])
    nm=N.new('ShaderNodeBump');nm.inputs['Strength'].default_value=ns*.4;nm.inputs['Distance'].default_value=.004;L.new(d.outputs[0],nm.inputs['Height']);L.new(nm.outputs[0],b.inputs['Normal'])
    return m
stucco=pbr('stucco','white_stucco',.5,(1,.97,.92),1,.5,val=1.15,sat=.4)
plaster=pbr('plaster','white_plaster_02',.4,(.86,.83,.78),1,.4,sat=.4)
walnut=pbr('walnut','black_walnut_veneer_01',.6,(.80,.72,.66),.9,.3,rot=(0,math.pi/2,0),val=.62)
paving=pbr('paving','precast_stone_paving',.35,(1,.96,.9),.55,.6,val=1.05,sat=.6)
grass=pbr('grass','leafy_grass',.4,(.75,.9,.6),1,1,val=.7)
def cloth(name,c1,c2,sc,bs):
    m,n,b=nt(name);g=n.nodes.new('ShaderNodeNewGeometry');v=n.nodes.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=sc;v.inputs['Detail'].default_value=4;n.links.new(g.outputs['Position'],v.inputs['Vector'])
    c=n.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.35;c.color_ramp.elements[1].position=.65;c.color_ramp.elements[0].color=(*c1,1);c.color_ramp.elements[1].color=(*c2,1);n.links.new(v.outputs[0],c.inputs[0]);n.links.new(c.outputs[0],b.inputs['Base Color'])
    p=n.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bs;p.inputs['Distance'].default_value=.006;n.links.new(v.outputs[0],p.inputs['Height']);n.links.new(p.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;return m
boucle=cloth('boucle',(.62,.56,.47),(.80,.74,.65),70,.8)
velvet=flat('velvet',(.012,.085,.055),.55);velvet.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value=.6;velvet.node_tree.nodes['Principled BSDF'].inputs['Sheen Tint'].default_value=(.3,.9,.65,1)
black=flat('black',(.012,.012,.013),.35,.6);gold=flat('gold',(.83,.56,.25),.22,1);white=flat('white',(.8,.77,.72),.6)
trav=flat('trav',(.62,.52,.40),.45);dark=flat('grout',(.01,.01,.01),.6);rugm=cloth('rug',(.36,.31,.25),(.50,.44,.36),45,.8)
led=flat('led',(1,1,1),em=(1,.76,.48),es=12);led2=flat('led2',(1,1,1),em=(1,.78,.52),es=5);wing=flat('wing',(1,1,1),em=(1,.60,.28),es=.55);soft=flat('soft',(1,1,1),em=(1,.72,.45),es=4)
# tile
tile,n,b=nt('tile');x=n.nodes.new('ShaderNodeTexImage');x.image=img(R+'/villa/tile.png');x.interpolation='Cubic';n.links.new(x.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.045;b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.02
# glass (thin)
glass,n,b=nt('glass');n.nodes.remove(b);o=n.nodes['Material Output'];tr=n.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.96,.95,1);gl=n.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.0;fr=n.nodes.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.5;mx=n.nodes.new('ShaderNodeMixShader');n.links.new(fr.outputs[0],mx.inputs[0]);n.links.new(tr.outputs[0],mx.inputs[1]);n.links.new(gl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],o.inputs[0])
# water
water,n,b=nt('water');b.inputs['Base Color'].default_value=(.004,.035,.045,1);b.inputs['Roughness'].default_value=.015;b.inputs['IOR'].default_value=1.45
b.inputs['Emission Color'].default_value=(.03,.42,.46,1);b.inputs['Emission Strength'].default_value=.055
g=n.nodes.new('ShaderNodeNewGeometry');ma=n.nodes.new('ShaderNodeVectorMath');ma.operation='ADD';n.links.new(g.outputs['Position'],ma.inputs[0]);ma.name='drift'
nz=n.nodes.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.name='wave';nz.inputs['Scale'].default_value=1.3;nz.inputs['Detail'].default_value=2.5;n.links.new(ma.outputs[0],nz.inputs['Vector']);bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.06;n.links.new(nz.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal'])
# fire
fire,n,b=nt('fire');n.nodes.remove(b);o=n.nodes['Material Output'];tc=n.nodes.new('ShaderNodeTexCoord');nz=n.nodes.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.name='flick';mp=n.nodes.new('ShaderNodeMapping');mp.name='fmap';mp.inputs['Scale'].default_value=(9,1,1.6);n.links.new(tc.outputs['UV'],mp.inputs[0]);n.links.new(mp.outputs[0],nz.inputs['Vector']);nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=3
sp=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['UV'],sp.inputs[0]);m1=n.nodes.new('ShaderNodeMath');m1.operation='SUBTRACT';n.links.new(nz.outputs[0],m1.inputs[0]);m2=n.nodes.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=.62;n.links.new(sp.outputs[1],m2.inputs[0]);n.links.new(m2.outputs[0],m1.inputs[1])
cr=n.nodes.new('ShaderNodeValToRGB');n.links.new(m1.outputs[0],cr.inputs[0]);e=cr.color_ramp.elements;e[0].position=.13;e[0].color=(0,0,0,1);e[1].position=.55;e[1].color=(1,.40,.06,1);k=e.new(.3);k.color=(1,.13,.01,1)
em=n.nodes.new('ShaderNodeEmission');em.inputs[1].default_value=3.4;n.links.new(cr.outputs[0],em.inputs[0]);tr=n.nodes.new('ShaderNodeBsdfTransparent');ad=n.nodes.new('ShaderNodeAddShader');n.links.new(em.outputs[0],ad.inputs[0]);n.links.new(tr.outputs[0],ad.inputs[1]);n.links.new(ad.outputs[0],o.inputs[0])
# ---------- geometry
def mesh(name,v,f,mat,uv=None):
    me=D.meshes.new(name);me.from_pydata(v,[],f)
    if uv is not None:
        l=me.uv_layers.new();l.data.foreach_set('uv',np.array(uv,dtype='f').ravel())
    me.materials.append(mat);return link(D.objects.new(name,me))
def box(x0,x1,y0,y1,z0,z1,mat,bev=0,name='b',seg=3):
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    o=mesh(name,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],mat)
    if bev:
        c=Vector(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o.data.transform(__import__('mathutils').Matrix.Translation(-c));o.location=c
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=seg
        for p in o.data.polygons:p.use_smooth=True
    return o
def cyl(x,y,z0,z1,r,mat,bev=0,n=64):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=z1-z0,vertices=n,location=(x,y,(z0+z1)/2));o=bpy.context.object;o.data.materials.append(mat)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    if bev:
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=4;m.limit_method='ANGLE'
    return o
def tiles(name,O,U,V,nu,nv,mat=tile,w=.6,h=1.2,g=.0012):
    O,U,V=map(Vector,(O,U,V));v=[];f=[];uv=[]
    for i in range(nu):
        for j in range(nv):
            a=O+U*(i*w+g)+V*(j*h+g);k=len(v);v+=[a,a+U*(w-2*g),a+U*(w-2*g)+V*(h-2*g),a+V*(h-2*g)];f.append((k,k+1,k+2,k+3))
            q=[(0,0),(1,0),(1,1),(0,1)];uv+=[(1-s,1-t) for s,t in q] if (i+j)%2 else q
    return mesh(name,v,f,mat,uv)
# ground
box(-60,60,-60,60,-.5,-.25,grass)
PX,P0,P1=3.0,-21,-6.8
for a in((-9,-PX,-23,0),(PX,9,-23,0),(-PX,PX,P1,0),(-PX,PX,-23,P0)):box(a[0],a[1],a[2],a[3],-.4,-.02,paving)
mesh('water',[(-PX,P0,-.12),(PX,P0,-.12),(PX,P1,-.12),(-PX,P1,-.12)],[(0,1,2,3)],water)
for s in(-1,1):box(s*PX-.02,s*PX+.02,P0,P1,-.095,-.075,soft)
# interior floor 16 x 12 m
box(-8,8,0,12,-.3,-.004,dark);tiles('floor',(-8.1,.0,0),(1,0,0),(0,1,0),27,10)
# shell
W=.4
box(-8-W,-8,0,12,0,6,plaster);box(8,8+W,0,12,0,6,plaster);box(-8,8,12,12+W,0,6,plaster)
box(-8-W,-6,-.35,0,0,6,walnut);box(6,8+W,-.35,0,0,6,stucco)
box(-9.6,9.6,-2.6,12.8,6.12,6.55,stucco);box(-9.4,9.4,-2.4,0,6.06,6.12,walnut);box(-8,8,0,12,6.0,6.12,white)
for i in range(18):box(-8.35+i*.125,-8.35+i*.125+.06,-.42,-.35,0,6,walnut)
# upper storey
box(-4.6,9.0,1.2,11,6.55,6.75,stucco);box(-5.6,9.8,-.2,11.6,9.75,10.1,stucco);box(-5.4,9.6,0,1.6,9.70,9.75,walnut)
box(-4.6,-4.2,1.6,11,6.6,9.75,stucco);box(5.4,9.0,1.5,11,6.6,9.75,walnut);box(-4.4,9,10.8,11,6.6,9.75,plaster);box(-4.4,9,1.6,11,9.6,9.7,plaster)
for x in(-4.2,-1.8,.6,3.0,5.4):box(x-.03,x+.03,1.55,1.62,6.6,9.75,black)
mesh('pu',[(-4.2,1.6,6.6),(5.4,1.6,6.6),(5.4,1.6,9.75),(-4.2,1.6,9.75)],[(0,1,2,3)],glass)
mesh('pbal',[(-9.3,-2.3,6.55),(9.3,-2.3,6.55),(9.3,-2.3,7.5),(-9.3,-2.3,7.5)],[(0,1,2,3)],glass);box(-4.2,5.4,5.9,6,6.7,9.7,walnut);box(-4,5.2,5.86,5.88,9.4,9.43,led2)
UP=1
# side wings
box(8.4,17,2,11,0,3.5,walnut);box(8.2,17.4,1.4,11.4,3.5,3.8,stucco);box(-16.5,-8.4,2.5,11,3.3,6.3,stucco);box(-16,-8.4,3.5,11,0,3.3,plaster)
box(9.4,13.5,1.94,1.99,.4,2.9,wing);box(-15.5,-10,2.44,2.49,3.8,5.8,wing)
# glazing
for x in(-6,-3.8,-1.6,1.6,3.8,6):box(x-.035,x+.035,-.12,0,0,6,black)
for z in(0.03,3.1,5.97):box(-6,6,-.12,0,z-.035,z+.035,black) if z>1 else [box(a,b_,-.12,0,0,.05,black) for a,b_ in((-6,-1.6),(1.6,6))]
def pane(x0,x1,z0,z1,y=-.06,name='pane'):return mesh(name,[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)],[(0,1,2,3)],glass)
for a,b_ in((-6,-3.8),(-3.8,-1.6),(1.6,3.8),(3.8,6)):pane(a,b_,0,3.1);pane(a,b_,3.1,6)
pane(-1.6,1.6,3.1,6)
for s,nme in((-1,'doorL'),(1,'doorR')):
    e=link(D.objects.new(nme,None));x0,x1=(-1.6,0) if s<0 else (0,1.6)
    ps=[pane(x0,x1,.03,3.07,-.17),box(x0,x0+.05,-.2,-.14,.02,3.08,black),box(x1-.05,x1,-.2,-.14,.02,3.08,black),box(x0,x1,-.2,-.14,.02,.08,black),box(x0,x1,-.2,-.14,3.02,3.08,black),box((-.12 if s<0 else .09),(-.09 if s<0 else .12),-.24,-.2,.8,1.7,gold)]
    for p in ps:p.parent=e
# curtains
def curtain(x0,x1,y,h):
    N=140;v=[];f=[]
    for i in range(N+1):
        u=i/N;xx=x0+(x1-x0)*u;yy=y+.06*math.sin(u*(x1-x0)*42)+.015*math.sin(u*97)
        v+=[(xx,yy,.02),(xx,yy*1.0,h)]
        if i<N:f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('curt',v,f,curt)
    for p in o.data.polygons:p.use_smooth=True
curt,n,b=nt('curt');b.inputs['Base Color'].default_value=(.75,.68,.58,1);b.inputs['Roughness'].default_value=.9;tl=n.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=(.8,.7,.56,1);mx=n.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.45;n.links.new(b.outputs[0],mx.inputs[1]);n.links.new(tl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],n.nodes['Material Output'].inputs[0])
curtain(-5.95,-4.7,.22,5.95);curtain(4.7,5.95,.22,5.95)
# feature wall clad with Black Gold + fireplace
FX0,FX1,FY=-6.6,-.6,9.0
box(FX0,FX1,FY,FY+.55,0,.55,dark);box(FX0,FX1,FY+.002,FY+.55,1.25,6,dark);box(FX0,-5.4,FY+.002,FY+.55,.55,1.25,dark);box(-1.8,FX1,FY+.002,FY+.55,.55,1.25,dark);box(-5.4,-1.8,FY+.5,FY+.55,.5,1.3,black)
def wall_tiles():
    v=[];f=[];uv=[];g=.0012
    for i in range(10):
        for j in range(5):
            x0=FX0+i*.6;z0=j*1.2;x1=x0+.6;z1=z0+1.2
            cut=(-5.4-1e-6<=x0 and x1<=-1.8+1e-6)
            parts=[(z0,z1)]
            if cut:
                parts=[(a,b_) for a,b_ in((z0,min(z1,.55)),(max(z0,1.25),z1)) if b_-a>.01]
            for a,b_ in parts:
                k=len(v);v+=[(x0+g,FY,a+g),(x1-g,FY,a+g),(x1-g,FY,b_-g),(x0+g,FY,b_-g)];f.append((k,k+1,k+2,k+3))
                t0,t1=(a-z0)/1.2,(b_-z0)/1.2;q=[(0,t0),(1,t0),(1,t1),(0,t1)];uv+=[(1-s,1-t) for s,t in q] if (i+j)%2 else q
    mesh('fwall',v,f,tile,uv)
wall_tiles()
for y,s in((FY+.2,1),(FY+.3,.8)):mesh('fire',[(-5.3,y,.57),(-1.9,y,.57),(-1.9,y,.57+.62*s),(-5.3,y,.57+.62*s)],[(0,1,2,3)],fire,[(0,0),(1,0),(1,1),(0,1)])
box(-5.4,-1.8,FY+.02,FY+.5,.5,.56,black);box(FX1,FX1+.03,FY,FY+.55,0,6,gold);box(FX0-.03,FX0,FY,FY+.55,0,6,gold)
# mezzanine
box(-.6,8,9.55,12,3.05,3.3,white);box(-.55,8,9.5,9.55,3.05,3.3,walnut);box(-.55,8,9.47,9.5,3.05,3.075,led2);pg=mesh('bal',[(-.55,9.52,3.3),(8,9.52,3.3),(8,9.52,4.25),(-.55,9.52,4.25)],[(0,1,2,3)],glass);box(-.55,8,9.5,9.54,4.25,4.28,gold)
# library/back under mezz: walnut + lit shelves
box(-.5,8,11.7,12,0,3.05,walnut)
for z in(.7,1.35,2.0,2.65):box(1.0,6.5,11.45,11.7,z,z+.03,walnut);box(1.0,6.5,11.66,11.69,z-.03,z-.01,led)
# left wall slats + LED lines
for i in range(68):box(-8,-7.95,1.0+i*.115,1.0+i*.115+.065,0,6,walnut)
for y in(1.0,4.88,8.75):box(-7.99,-7.93,y-.03,y-.015,0,6,led)
# floating stair on right wall
N=15
for i in range(N):
    y=2.6+i*.46;z=(i+1)*.205
    box(6.35,8,y,y+.42,z-.07,z,walnut,.004);box(6.4,7.95,y+.02,y+.035,z-.085,z-.072,led2)
v=[(6.33,2.6,.25),(6.33,9.5,3.33),(6.33,9.5,4.25),(6.33,2.6,1.2)];mesh('sg',v,[(0,1,2,3)],glass)
# ceiling cove + downlights
for a in((-7.6,7.6,.5,.56),(-7.6,7.6,8.6,8.66)):box(a[0],a[1],a[2],a[3],5.97,5.99,led2)
def area(x,y,z,sx,sy,e,col=(1,.84,.66),rot=(0,0,0)):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=link(D.objects.new('a',l));o.location=(x,y,z);o.rotation_euler=rot;o.visible_camera=False;o.visible_glossy=False;return o
def spot(x,y,z,e,tx,ty,tz,ang=50,col=(1,.85,.67),bl=.6,r=.05):
    l=D.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(ang);l.spot_blend=bl;l.color=col;l.shadow_soft_size=r;o=link(D.objects.new('s',l));o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();return o
area(.6,3.8,9.5,8,3,170);area(2,.6,9.65,10,1,40);area(-3.6,5,5.9,5,5,260);area(3.5,5,5.9,4,6,130);area(2.5,10.8,3.0,6,1.2,16);area(0,-1.2,6.0,12,1.2,60)
for x in(-5.8,-4.4,-2.8,-1.4):spot(x,7.6,5.9,95,x,9,2.6,38)
for x,y in((-4,5.2),(-6.3,4.6),(-2,5.4),(3,3),(3,6.5),(7,7)):spot(x,y,5.9,90,x,y,0,44)
for x,y in((-4,5.2),(3,3),(3,6.5),(-6.3,2),(0,2),(0,7)):cyl(x,y,5.985,5.995,.06,led2,n=24)
for x in(-8.6,-7.4,-5,-2.4,0,2.4,5,7.4,8.6):cyl(x,-1.5,6.04,6.058,.06,led2,n=24)
for x in(-7.2,7.2):spot(x,-1.1,.05,160,x,-.2,6,55)
spot(-3.6,8,1.0,0,0,0,0)
fl=D.lights.new('firel','AREA');fl.shape='RECTANGLE';fl.size=3.2;fl.size_y=.4;fl.energy=60;fl.color=(1,.42,.12);fo=link(D.objects.new('firel',fl));fo.location=(-3.6,FY-.03,.85);fo.rotation_euler=(math.radians(90),0,math.radians(180));fo.rotation_euler=(Vector((0,-1,-.15))).to_track_quat('-Z','Y').to_euler();fo.visible_camera=False;fo.visible_glossy=False
# chandelier: gold rings with LED
def ring(x,y,z,r,tilt):
    e=link(D.objects.new('ring',None));e.location=(x,y,z);e.rotation_euler=tilt
    for (mat,ro,ri,h0,h1) in((gold,r+.02,r-.015,-.035,.035),(led,r-.016,r-.024,-.025,.025)):
        n_=128;v=[];f=[]
        for i in range(n_):
            a=2*math.pi*i/n_;c,s=math.cos(a),math.sin(a);v+=[(ro*c,ro*s,h0),(ro*c,ro*s,h1),(ri*c,ri*s,h1),(ri*c,ri*s,h0)]
            k=4*i;j=4*((i+1)%n_)
            for q in range(4):f.append((k+q,j+q,j+(q+1)%4,k+(q+1)%4))
        o=mesh('rg',v,f,mat);o.parent=e
        for p in o.data.polygons:p.use_smooth=False
    for a in(0,2.09,4.19):
        w=cyl(x+r*math.cos(a),y+r*math.sin(a),z,5.99,.0035,gold,n=8)
    l=D.lights.new('p','POINT');l.energy=55;l.color=(1,.70,.40);l.shadow_soft_size=.3;q=link(D.objects.new('p',l));q.location=(x,y,z-.05);q.visible_camera=False;q.visible_glossy=False
CX,CY=-3.4,5.2
ring(CX,CY,3.35,1.15,(.0,.06,0));ring(CX+.35,CY-.2,4.0,.8,(.08,0,0));ring(CX-.2,CY+.25,4.6,.5,(-.06,.05,0))
# rug, sofas
box(-6.0,-1.9,3.3,7.4,.002,.022,rugm,.008)
def sofa(cx,cy,L,rot,mat,nseat):
    e=link(D.objects.new('sofa',None));ob=[];d=1.05
    ob.append(box(-L/2,L/2,-d/2,d/2,.10,.30,mat,.05));ob.append(box(-L/2,L/2,d/2-.24,d/2,.2,.74,mat,.09,seg=5))
    for s in(-1,1):ob.append(box(s*L/2-(.24 if s>0 else 0),s*L/2+(.24 if s<0 else 0),-d/2,d/2,.2,.60,mat,.09,seg=5))
    w=(L-.48)/nseat
    for i in range(nseat):
        x0=-L/2+.24+i*w;ob.append(box(x0+.006,x0+w-.006,-d/2-.02,d/2-.22,.29,.47,mat,.065,seg=5));b=box(x0+.02,x0+w-.02,d/2-.42,d/2-.18,.45,.86,mat,.10,seg=5);b.rotation_euler=(-.16,0,0);ob.append(b)
    for sx in(-1,1):
        for sy in(-1,1):ob.append(cyl(sx*(L/2-.15),sy*(d/2-.12),0,.11,.018,gold,n=16))
    for i,o in enumerate(ob):o.parent=e
    e.location=(cx,cy,.02);e.rotation_euler=(0,0,rot);return e
sofa(-6.35,5.35,3.4,math.pi/2,boucle,3)
def pillow(x,y,z,rx,ry,rz,mat,s=.5):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,ry,rz));o=bpy.context.object;o.scale=(s,.17,s);o.data.materials.append(mat)
    m=o.modifiers.new('s','SUBSURF');m.levels=3;m.render_levels=3;o.data.polygons.foreach_set('use_smooth',[True]*6)
    # pinch: crease corners
    c=o.data.attributes.new('crease_vert','FLOAT','POINT');c.data.foreach_set('value',[.75]*8)
cop=flat('copper',(.40,.16,.06),.6,**{'Sheen Weight':.5});pillow(-6.52,4.15,.72,0,.0,math.pi/2+.15,velvet);pillow(-6.55,6.5,.72,0,0,math.pi/2-.12,cop);pillow(-6.38,6.2,.68,0,.1,math.pi/2-.2,velvet,.42)
# coffee tables
cyl(-4.05,5.1,.02,.30,.36,trav,.01);cyl(-4.05,5.1,.30,.37,.62,trav,.02);cyl(-3.2,5.95,.02,.46,.05,gold);cyl(-3.2,5.95,.46,.48,.34,tile if 0 else black,.004);cyl(-3.2,5.95,.02,.035,.22,gold)
# round lounge chairs (velvet)
def tub(x,y,rot,mat):
    e=link(D.objects.new('tub',None));n_=48;v=[];f=[];ro,ri=.44,.31
    for i in range(n_+1):
        a=math.radians(-28)+math.radians(236)*i/n_;h=.50+.24*math.sin(math.pi*i/n_)**.7;c,s=math.cos(a),math.sin(a)
        v+=[(ro*c,ro*s,.16),(ro*1.03*c,ro*1.03*s,h),(ri*c,ri*s,h),(ri*c,ri*s,.16)]
        if i<n_:
            k=4*i
            for q in range(4):f.append((k+q,k+4+q,k+4+(q+1)%4,k+(q+1)%4))
    f+=[(3,2,1,0),(4*n_,4*n_+1,4*n_+2,4*n_+3)];o=mesh('tubs',v,f,mat);m=o.modifiers.new('b','BEVEL');m.width=.05;m.segments=5;m.limit_method='ANGLE';m.angle_limit=.7
    for p in o.data.polygons:p.use_smooth=True
    c1=cyl(0,-.04,.18,.44,.335,mat,.07);c2=cyl(0,0,.10,.17,.38,gold,.01);c3=cyl(0,0,0,.10,.05,gold);c4=cyl(0,0,0,.015,.28,gold,.004)
    for q in(o,c1,c2,c3,c4):q.parent=e
    e.location=(x,y,.02);e.rotation_euler=(0,0,rot);e.scale=(1.08,)*3
tub(-2.25,4.35,-math.pi/2+.25,velvet);tub(-2.15,6.05,-math.pi/2-.2,velvet)
# console / plinth
box(4.6,5.1,3.0,3.5,0,1.0,black,.004);box(1.6,4.6,11.1,11.5,.55,.95,walnut,.005) if 0 else None
# ---------- PH models
def model(a,loc,rot=0,sc=1,mat=None):
    b4=set(D.objects);bpy.ops.import_scene.gltf(filepath=f'{PH}/m/{a}/{a}.gltf');new=[o for o in D.objects if o not in b4];e=link(D.objects.new(a,None))
    for o in new:
        if o.parent is None:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,rot);e.scale=(sc,)*3
    if mat:
        for o in new:
            if o.type=='MESH':
                o.data.materials.clear();o.data.materials.append(mat)
    return e,new
def inst(new,loc,rot,sc):
    e=link(D.objects.new('i',None));mp={}
    for o in new:
        c=o.copy();S.collection.objects.link(c);mp[o]=c
    for o,c in mp.items():c.parent=mp.get(o.parent,e)
    e.location=loc;e.rotation_euler=(0,0,rot);e.scale=(sc,)*3
def dim(new):
    bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in new if o.type=='MESH' for c in o.bound_box];return [round(max(p[i] for p in P)-min(p[i] for p in P),2) for i in range(3)]
info={}
for a in('horse_statue_01','potted_plant_01','potted_plant_02','pachira_aquatica_01','ceramic_vase_01','ceramic_vase_03','brass_vase_01','shrub_03','shrub_02','shrub_04','island_tree_01','island_tree_02','tree_small_02'):
    e,new=model(a,(0,0,-50));info[a]=(e,new,dim(new));print(a,info[a][2])
def put(a,loc,rot=0,h=None,k=None):
    e,new,d=info[a]
    ms=[o for o in new if o.type=='MESH']
    if len(ms)>1 and max(d[:2])>1.3*d[2] and 'tree' not in a:
        o=ms[(k if k is not None else random.randrange(len(ms)))%len(ms)];c=o.copy();S.collection.objects.link(c);c.parent=None
        bb=[Vector(q) for q in o.bound_box];mw=o.matrix_world.to_3x3();cc=mw@(sum(bb,Vector())/8);zz=min((mw@q).z for q in bb);hh=max((mw@q).z for q in bb)-zz
        kk=h/hh if h else 1;from_=__import__('mathutils').Matrix
        c.matrix_world=from_.Translation(loc)@from_.Rotation(rot,4,'Z')@from_.Scale(kk,4)@from_.Translation((-cc.x,-cc.y,-zz))@o.matrix_world.to_3x3().to_4x4();return
    inst(new,loc,rot,(h/d[2]) if h else 1)
put('horse_statue_01',(4.85,3.25,1.0),2.4,.62)
put('pachira_aquatica_01',(-7.2,2.0,0),0,2.2);put('pachira_aquatica_01',(-7.1,8.2,0),2,2.5);put('potted_plant_02',(2.75,-1.0,-.02),0,1.5);put('potted_plant_02',(-2.75,-1.0,-.02),2,1.5)
put('ceramic_vase_01',(-3.95,4.95,.37),0,.3);put('ceramic_vase_03',(2.2,11.55,2.03),0,.3);put('brass_vase_01',(-3.25,5.95,.48),0,.2)
for i,(x,z) in enumerate(((1.5,.73),(3.1,.73),(4.6,1.38),(5.8,.73),(3.9,2.03),(5.6,2.03),(1.6,1.38))):put(('ceramic_vase_01','ceramic_vase_03','brass_vase_01')[i%3],(x,11.55,z),i,.28)
for i in range(13):
    for s in(-1,1):put(('shrub_03','shrub_02','shrub_04')[i%3],(s*(9.4+random.uniform(-.2,.4)),-22+i*1.75,-.25),random.uniform(0,6),random.uniform(.8,1.5))
TR=[('island_tree_01',-5.9,-13,.5,5.6),('island_tree_02',6.3,-10.5,2,5.4),('island_tree_01',7.6,-16.5,3,6),('island_tree_02',-8.2,-6.2,4,6.4),('island_tree_01',9.4,-4.6,1,6.8),('tree_small_02',-9.8,-17,1,6)]
for a_,x,y,ro,h in TR:
    put(a_,(x,y,-.1),ro,h)
    if abs(x)<8.9:box(x-.75,x+.75,y-.75,y+.75,-.05,.32,stucco,.02)
for i in range(7):
    for s_ in(-1,1):
        for q in range(2):put(('shrub_03','shrub_02')[q],(s_*(5.6+random.uniform(0,3)),-19+i*2.4+random.uniform(-.5,.5),-.05),random.uniform(0,6),random.uniform(.4,.9)) if abs(-19+i*2.4)>7.5 else None
for i in range(11):put(('island_tree_01','tree_small_02')[i%2],(-26+i*5.2+random.uniform(-1,1),19+random.uniform(-1,3),-.3),random.uniform(0,6),random.uniform(8.5,11.5))
for a_,x,y,ro,h in TR[:5]:spot(x*.88,y-.9,.35,170,x,y,4.0,80,(1,.80,.55))
for i in range(6):
    for s in(-1,1):
        cyl(s*4.6,-20+i*2.7,-.02,.42,.03,black,n=12);cyl(s*4.6,-20+i*2.7,.33,.40,.034,led2,n=12)
# ---------- world
w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes.get('Background') or n.nodes.new('ShaderNodeBackground');en=n.nodes.new('ShaderNodeTexEnvironment');en.image=img(PH+'/h/'+os.environ.get('HDR','qwantani_dusk_2_puresky')+'.hdr');mp=n.nodes.new('ShaderNodeMapping');tc=n.nodes.new('ShaderNodeTexCoord');n.links.new(tc.outputs['Generated'],mp.inputs[0]);n.links.new(mp.outputs[0],en.inputs[0]);n.links.new(en.outputs[0],bg.inputs[0]);mp.name='skyrot';bg.name='BG'
if not n.nodes.get('World Output'):
    o=n.nodes.new('ShaderNodeOutputWorld');n.links.new(bg.outputs[0],o.inputs[0])
cam=D.cameras.new('cam');co=link(D.objects.new('cam',cam));S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_end=400
bpy.ops.wm.save_as_mainfile(filepath=R+'/villa/villa.blend',compress=False);print('saved',len(D.objects))
