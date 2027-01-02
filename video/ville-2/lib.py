import bpy,math,os,random,sys
from mathutils import Vector,Euler
import numpy as np
R=os.environ.get('EURO_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)));PH=R+'/ph';QUI=os.path.dirname(os.path.abspath(__file__))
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
def cloth(name,c1,c2,sc,bs):
    m,n,b=nt(name);g=n.nodes.new('ShaderNodeNewGeometry');v=n.nodes.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=sc;v.inputs['Detail'].default_value=4;n.links.new(g.outputs['Position'],v.inputs['Vector'])
    c=n.nodes.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.35;c.color_ramp.elements[1].position=.65;c.color_ramp.elements[0].color=(*c1,1);c.color_ramp.elements[1].color=(*c2,1);n.links.new(v.outputs[0],c.inputs[0]);n.links.new(c.outputs[0],b.inputs['Base Color'])
    p=n.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bs;p.inputs['Distance'].default_value=.006;n.links.new(v.outputs[0],p.inputs['Height']);n.links.new(p.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.95;b.inputs['Sheen Weight'].default_value=.3;return m

black=flat('black',(.012,.012,.013),.35,.6);gold=flat('gold',(.83,.56,.25),.22,1);white=flat('white',(.8,.78,.74),.6);bronze=flat('bronze',(.20,.12,.06),.35,1)
trav=pbr('trav','marble_01',.6,(.95,.86,.74),.6,.3,sat=.5) if False else flat('trav',(.62,.52,.40),.45);dark=flat('grout',(.01,.01,.01),.6);chrome=flat('chrome',(.8,.8,.82),.08,1)
led=flat('led',(1,1,1),em=(1,.76,.48),es=12);led2=flat('led2',(1,1,1),em=(1,.78,.52),es=5);soft=flat('soft',(1,1,1),em=(1,.72,.45),es=4)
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
curt,n,b=nt('curt');b.inputs['Base Color'].default_value=(.75,.68,.58,1);b.inputs['Roughness'].default_value=.9;tl=n.nodes.new('ShaderNodeBsdfTranslucent');tl.inputs[0].default_value=(.8,.7,.56,1);mx=n.nodes.new('ShaderNodeMixShader');mx.inputs[0].default_value=.45;n.links.new(b.outputs[0],mx.inputs[1]);n.links.new(tl.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],n.nodes['Material Output'].inputs[0])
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
def tiles(name,O,U,V,nu,nv,mat=None,w=.6,h=1.2,g=.0012):
    O,U,V=map(Vector,(O,U,V));v=[];f=[];uv=[]
    for i in range(nu):
        for j in range(nv):
            a=O+U*(i*w+g)+V*(j*h+g);k=len(v);v+=[a,a+U*(w-2*g),a+U*(w-2*g)+V*(h-2*g),a+V*(h-2*g)];f.append((k,k+1,k+2,k+3))
            q=[(0,0),(1,0),(1,1),(0,1)];uv+=[(1-s,1-t) for s,t in q] if (i+j)%2 else q
    return mesh(name,v,f,mat,uv)
def curtain(x0,x1,y,h):
    N=140;v=[];f=[]
    for i in range(N+1):
        u=i/N;xx=x0+(x1-x0)*u;yy=y+.06*math.sin(u*(x1-x0)*42)+.015*math.sin(u*97)
        v+=[(xx,yy,.02),(xx,yy*1.0,h)]
        if i<N:f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('curt',v,f,curt)
    for p in o.data.polygons:p.use_smooth=True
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
def pillow(x,y,z,rx,ry,rz,mat,s=.5):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(rx,ry,rz));o=bpy.context.object;o.scale=(s,.17,s);o.data.materials.append(mat)
    m=o.modifiers.new('s','SUBSURF');m.levels=3;m.render_levels=3;o.data.polygons.foreach_set('use_smooth',[True]*6)
    # pinch: crease corners
    c=o.data.attributes.new('crease_vert','FLOAT','POINT');c.data.foreach_set('value',[.75]*8)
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
def area(x,y,z,sx,sy,e,col=(1,.84,.66),rot=(0,0,0)):
    l=D.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=link(D.objects.new('a',l));o.location=(x,y,z);o.rotation_euler=rot;o.visible_camera=False;o.visible_glossy=False;return o
def spot(x,y,z,e,tx,ty,tz,ang=50,col=(1,.85,.67),bl=.6,r=.05):
    l=D.lights.new('s','SPOT');l.energy=e;l.spot_size=math.radians(ang);l.spot_blend=bl;l.color=col;l.shadow_soft_size=r;o=link(D.objects.new('s',l));o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();return o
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

from mathutils import Matrix
flame=flat('flame',(1,1,1),em=(1,.55,.18),es=40)
globe=flat('globe',(1,1,1),em=(1,.80,.55),es=6)
def tilemat(name,file,rough=.045,coat=.35,con=1,sat=1,val=1,bump=0):
    m,n,b=nt(name);x=n.nodes.new('ShaderNodeTexImage');x.image=img(next(p for p in (R+'/tiles/'+file,QUI+'/tiles/'+file[:-4]+'.jpg') if os.path.exists(p)));x.interpolation='Cubic';h=n.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;n.links.new(x.outputs[0],h.inputs['Color']);n.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.02
    if bump:
        p=n.nodes.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.002;n.links.new(x.outputs[0],p.inputs['Height']);n.links.new(p.outputs[0],b.inputs['Normal'])
    return m
def tilesr(name,O,U,V,nu,nv,mat,rot=True):
    """tiles; rot=False keeps the chevron direction"""
    global tile
    if rot:return tiles(name,O,U,V,nu,nv,mat)
    O,U,V=map(Vector,(O,U,V));v=[];f=[];uv=[];g=.0012
    for i in range(nu):
        for j in range(nv):
            a=O+U*(i*.6+g)+V*(j*1.2+g);k=len(v);v+=[a,a+U*(.6-2*g),a+U*(.6-2*g)+V*(1.2-2*g),a+V*(1.2-2*g)];f.append((k,k+1,k+2,k+3));uv+=[(0,0),(1,0),(1,1),(0,1)]
    return mesh(name,v,f,mat,uv)
def slab(O,U,V,w,h,mat,off=0):
    """slab wall of arbitrary size, cut tiles at far edges"""
    O,U,V=map(Vector,(O,U,V));v=[];f=[];uv=[];g=.001
    i=0
    while i*.6<w-1e-4:
        j=0
        while j*1.2<h-1e-4:
            a=min(.6,w-i*.6);b=min(1.2,h-j*1.2);p=O+U*(i*.6);k=len(v)
            for q,r in((g,g),(a-g,g),(a-g,b-g),(g,b-g)):v.append(p+U*q+V*(j*1.2+r))
            f.append((k,k+1,k+2,k+3));q=[(0,0),(a/.6,0),(a/.6,b/1.2),(0,b/1.2)];uv+=[(1-s,1-t) for s,t in q] if (i+j+off)%2 else q
            j+=1
        i+=1
    return mesh('slab',v,f,mat,uv)
def wall(ax,a0,a1,c0,c1,z0,z1,holes,mat):
    """ax='x': wall runs along x, thickness c0..c1 in y. holes=[(h0,h1,hz0,hz1)]"""
    def bx(p0,p1,q0,q1):
        if p1-p0<1e-3 or q1-q0<1e-3:return
        box(p0,p1,c0,c1,q0,q1,mat) if ax=='x' else box(c0,c1,p0,p1,q0,q1,mat)
    p=a0
    for h0,h1,q0,q1 in sorted(holes):
        bx(p,h0,z0,z1);bx(h0,h1,z0,q0);bx(h0,h1,q1,z1);p=h1
    bx(p,a1,z0,z1)
def prism(P,ax,c0,c1,mat,smooth=False):
    """extrude polygon P[(a,z)] between c0,c1 along the other axis"""
    n=len(P);mk=(lambda a,c,z:(a,c,z)) if ax=='x' else (lambda a,c,z:(c,a,z))
    v=[mk(a,c0,z) for a,z in P]+[mk(a,c1,z) for a,z in P];f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=mesh('prism',v,f,mat);import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4]);bm.to_mesh(o.data);bm.free();return o
def archpts(cx,w,h,n=28,rise=None):
    r=w/2;rz=rise or r;return [(cx-w/2,0)]+[(cx-r*math.cos(math.pi*i/n),h-rz+rz*math.sin(math.pi*i/n)) for i in range(n+1)]+[(cx+w/2,0)]
def archwall(ax,a0,a1,c0,c1,z1,arches,mat):
    P=[(a0,0)]
    for cx,w,h in sorted(arches):P+=archpts(cx,w,h)
    P+=[(a1,0),(a1,z1),(a0,z1)];return prism(P,ax,c0,c1,mat)
def archframe(ax,cx,w,h,c0,c1,mat,t=.05):
    A=archpts(cx,w,h);B=archpts(cx,w-2*t,h-t);return prism(A+B[::-1],ax,c0,c1,mat)
def archfill(ax,cx,w,h,c0,c1,mat):return prism(archpts(cx,w,h),ax,c0,c1,mat)
def lathe(pr,x,y,z,mat,n=72,name='lathe'):
    v=[];f=[];m=len(pr)
    for i in range(n):
        a=2*math.pi*i/n
        for r,h in pr:v.append((r*math.cos(a),r*math.sin(a),h))
    for i in range(n):
        for j in range(m-1):k=i*m+j;l=((i+1)%n)*m+j;f.append((k,l,l+1,k+1))
    o=mesh(name,v,f,mat);o.location=(x,y,z)
    for p in o.data.polygons:p.use_smooth=True
    try:o.data.set_sharp_from_angle(angle=.7)
    except Exception:pass
    return o
def ball(x,y,z,r,mat,sz=1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=40,ring_count=24,location=(x,y,z));o=bpy.context.object;o.scale=(1,1,sz);o.data.materials.append(mat)
    for p in o.data.polygons:p.use_smooth=True
    return o
def tube(pts,r,mat,res=10):
    c=D.curves.new('tube','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4;c.resolution_u=res;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    c.materials.append(mat);return link(D.objects.new('tube',c))
def point(x,y,z,e,r=.08,col=(1,.78,.52),vis=False):
    l=D.lights.new('p','POINT');l.energy=e;l.color=col;l.shadow_soft_size=r;o=link(D.objects.new('p',l));o.location=(x,y,z);o.visible_camera=False;o.visible_glossy=vis;return o
def sun(az,el,e,col,ang=1.2):
    """az: degrees, direction the sun is at, from +x ccw"""
    l=D.lights.new('sun','SUN');l.energy=e;l.color=col;l.angle=math.radians(ang);o=link(D.objects.new('sun',l));a,b=math.radians(az),math.radians(el);d=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)));o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
def par(objs,name,loc=(0,0,0),rot=0,sc=1):
    e=link(D.objects.new(name,None))
    for o in objs:o.parent=e
    e.location=loc;e.rotation_euler=(0,0,rot);e.scale=(sc,)*3;return e
def pane(x0,x1,z0,z1,y=0,ax='x',m=None):
    P=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
    if ax=='y':P=[(b,a,c) for a,b,c in P]
    return mesh('pane',P,[(0,1,2,3)],m or glass)
def waterplane(x0,x1,y0,y1,z,mat):return mesh('water',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],mat)
def mkwater(name,col,em,es,scale=1.3,bs=.12,bd=.06,rough=.015):
    w,n,b=nt(name);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['IOR'].default_value=1.4;b.inputs['Emission Color'].default_value=(*em,1);b.inputs['Emission Strength'].default_value=es
    g=n.nodes.new('ShaderNodeNewGeometry');ma=n.nodes.new('ShaderNodeVectorMath');ma.operation='ADD';n.links.new(g.outputs['Position'],ma.inputs[0]);ma.name='drift'
    nz=n.nodes.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.name='wave';nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=3;n.links.new(ma.outputs[0],nz.inputs['Vector']);bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bs;bp.inputs['Distance'].default_value=bd;n.links.new(nz.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal']);return w
def soften(o,lv=2):
    m=o.modifiers.new('s','SUBSURF');m.levels=lv;m.render_levels=lv
    for p in o.data.polygons:p.use_smooth=True
def cushbox(x0,x1,y0,y1,z0,z1,mat,amp=.02,r=.09,seed=0):
    """soft cloth-like volume: bevelled, subdivided, noisy"""
    import bmesh
    o=box(x0,x1,y0,y1,z0,z1,mat);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,(z1-z0)*.45),segments=4,profile=.5,affect='EDGES')
    bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.12],cuts=14,use_grid_fill=True)
    from mathutils import noise
    for v in bm.verts:
        q=v.co*2.3+Vector((seed*7.1,seed*3.3,0));v.co+=v.normal*amp*(noise.noise(q)+.5*noise.noise(q*2.7))
    bm.to_mesh(o.data);bm.free()
    for p in o.data.polygons:p.use_smooth=True
    return o
def bed(cx,cy,rot,w,l,head,sheet,duvet,acc):
    ob=[box(-w/2-.06,w/2+.06,-l,0,.12,.34,head,.04),cushbox(-w/2,w/2,-l+.02,-.04,.33,.58,sheet,.006,.08),cushbox(-w/2-.09,w/2+.09,-l-.05,-.75,.40,.67,duvet,.035,.12,1),cushbox(-w/2-.10,w/2+.10,-l-.06,-l+.75,.44,.715,acc,.03,.12,2)]
    n=int(w/.35)
    for i in range(n):ob.append(box(-w/2-.25+i*(w+.5)/n+.006,-w/2-.25+(i+1)*(w+.5)/n-.006,0,.12,.1,1.35,head,.035,seg=4))
    e=par(ob,'bed',(cx,cy,0),rot)
    for i,(px,py,pz,s,m) in enumerate(((-w/4,-.20,.86,.62,sheet),(w/4,-.20,.86,.62,sheet),(-w/4+.05,-.38,.80,.52,duvet),(w/4-.05,-.38,.80,.52,duvet),(0,-.50,.76,.42,acc))):
        pillow(px,py,pz,-.35,0,0,m,s);bpy.context.object.parent=e
    return e
def freetub(x,y,z,mat,rot=0):
    """freestanding bathtub, elliptical shell"""
    pr=[(.0,0),(.30,0),(.335,.03),(.37,.25),(.42,.48),(.455,.60),(.445,.612),(.425,.60),(.39,.46),(.34,.22),(.28,.12),(0,.10)]
    o=lathe(pr,0,0,0,mat,96,'tub');o.scale=(1.95,1,1);o.rotation_euler=(0,0,rot);o.location=(x,y,z);return o
def fluted(ax,a0,a1,c,z0,z1,mat,step=.07,r=.035,side=1):
    P=[];n=int((a1-a0)/step)
    for i in range(n):
        for k in range(7):t=math.pi*k/6;P.append((a0+(i+.5)*step-r*math.cos(t),c+side*r*math.sin(t)))
    v=[];f=[]
    for a,q in P:v+=[(a,q,z0),(a,q,z1)] if ax=='x' else [(q,a,z0),(q,a,z1)]
    for i in range(len(P)-1):f.append((2*i,2*i+2,2*i+3,2*i+1))
    o=mesh('flute',v,f,mat)
    for p in o.data.polygons:p.use_smooth=(p.index%7)!=6
    return o
def world(hdr):
    w=D.worlds.new('w');S.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes.get('Background') or n.nodes.new('ShaderNodeBackground');bg.name='BG'
    en=n.nodes.new('ShaderNodeTexEnvironment');en.image=img(PH+'/h/'+hdr+'.hdr');mp=n.nodes.new('ShaderNodeMapping');mp.name='skyrot';tc=n.nodes.new('ShaderNodeTexCoord');mn=n.nodes.new('ShaderNodeVectorMath');mn.operation='MINIMUM';mn.name='clamp';mn.inputs[1].default_value=(9,9,9);g=n.nodes.new('ShaderNodeGamma');g.name='gam';h=n.nodes.new('ShaderNodeHueSaturation');h.name='hs'
    for a,b in((tc.outputs['Generated'],mp.inputs[0]),(mp.outputs[0],en.inputs[0]),(en.outputs[0],mn.inputs[0]),(mn.outputs[0],g.inputs[0]),(g.outputs[0],h.inputs['Color']),(h.outputs[0],bg.inputs[0])):n.links.new(a,b)
    o=n.nodes.get('World Output') or n.nodes.new('ShaderNodeOutputWorld');n.links.new(bg.outputs[0],o.inputs[0])
def finish(name):
    cam=D.cameras.new('cam');co=link(D.objects.new('cam',cam));S.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_end=3000;cam.clip_start=.02
    bpy.ops.wm.save_as_mainfile(filepath=f'{QUI}/{name}.blend',compress=False);print('saved',len(D.objects))
info={}
def load(*names):
    for a in names:
        e,new=model(a,(0,0,-90));info[a]=(e,new,dim(new));print(a,info[a][2],sum(len(o.data.polygons) for o in new if o.type=='MESH'),flush=True)
def put(a,loc,rot=0,h=None,k=None):
    e,new,d=info[a]
    ms=[o for o in new if o.type=='MESH']
    if len(ms)>1 and max(d[:2])>1.3*d[2] and 'tree' not in a:
        o=ms[(k if k is not None else random.randrange(len(ms)))%len(ms)];c=o.copy();S.collection.objects.link(c);c.parent=None
        bb=[Vector(q) for q in o.bound_box];mw=o.matrix_world.to_3x3();cc=mw@(sum(bb,Vector())/8);zz=min((mw@q).z for q in bb);hh=max((mw@q).z for q in bb)-zz
        kk=h/hh if h else 1;from_=__import__('mathutils').Matrix
        c.matrix_world=from_.Translation(loc)@from_.Rotation(rot,4,'Z')@from_.Scale(kk,4)@from_.Translation((-cc.x,-cc.y,-zz))@o.matrix_world.to_3x3().to_4x4();return
    inst(new,loc,rot,(h/d[2]) if h else 1)
