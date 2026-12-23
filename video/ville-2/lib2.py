# geometry and materials for the three onyx villas (extends lib)
import lib as L
from lib import *
from lib import D,S,Vector,math,random,np,bpy
import bmesh
from mathutils import Matrix
def ss(x):x=min(1,max(0,x));return x*x*(3-2*x)
# ---- porcelain with all the real faces of the collection
def faces(pre,n,rough=.045,coat=.35,sat=1,val=1):return [L.tilemat(f'{pre}{i}',f'{pre}{i}.png',rough,coat,1,sat,val) for i in range(n)]
def _asg(o,M,ids):
    for m in M[1:]:o.data.materials.append(m)
    o.data.polygons.foreach_set('material_index',ids);o.data.update();return o
def tilesm(name,O,U,V,nu,nv,M,seed=1,g=.0011,w=.6,h=1.2,W=None,H=None):
    """grid of tiles, random face per tile (never equal to its neighbours), random 180 turn; W,H = optional cut size"""
    r=random.Random(seed);O,U,V=map(Vector,(O,U,V));v=[];f=[];uv=[];ids=[];last={}
    for i in range(nu):
        for j in range(nv):
            a=min(w,W-i*w) if W else w;b=min(h,H-j*h) if H else h
            if a<.02 or b<.02:continue
            bad={last.get((i-1,j)),last.get((i,j-1)),last.get((i-1,j-1)),last.get((i-1,j+1))};c=[q for q in range(len(M)) if q not in bad] or [q for q in range(len(M)) if q not in(last.get((i-1,j)),last.get((i,j-1)))];q=r.choice(c);last[i,j]=q;ids.append(q)
            p=O+U*(i*w)+V*(j*h);k=len(v)
            for x,y in((g,g),(a-g,g),(a-g,b-g),(g,b-g)):v.append(p+U*x+V*y)
            f.append((k,k+1,k+2,k+3));t=[(0,0),(a/w,0),(a/w,b/h),(0,b/h)];uv+=[(1-s,1-z) for s,z in t] if r.random()<.5 else t
    return _asg(mesh(name,v,f,M[0],uv),M,ids)
def tilesc(name,x0,y0,nu,nv,M,seed,keep,cut=None,g=.0011,z=0):
    """floor of tiles cut to the outline `keep`, minus the outline `cut`"""
    from shapely.geometry import Polygon,box as sb;import shapely
    A=Polygon(keep)
    if cut:A=A.difference(Polygon(cut))
    r=random.Random(seed);v=[];f=[];uv=[];ids=[];last={}
    for i in range(nu):
        for j in range(nv):
            c=[q for q in range(len(M)) if q not in(last.get((i-1,j)),last.get((i,j-1)))];q=r.choice(c);last[i,j]=q;fl=r.random()<.5;X,Y=x0+i*.6,y0+j*1.2
            G=A.intersection(sb(X+g,Y+g,X+.6-g,Y+1.2-g))
            for p in getattr(G,'geoms',[G]):
                if p.geom_type!='Polygon' or p.area<1e-4:continue
                for t in ([p] if not p.interiors and p.equals(p.convex_hull) or p.area/p.convex_hull.area>.9999 else [t for t in shapely.constrained_delaunay_triangles(p).geoms]):
                    c=list(shapely.geometry.polygon.orient(t).exterior.coords)[:-1];k=len(v);v+=[(a,b,z) for a,b in c];f.append(tuple(range(k,k+len(c))));ids.append(q);uv+=[(1-(a-X)/.6,1-(b-Y)/1.2) if fl else ((a-X)/.6,(b-Y)/1.2) for a,b in c]
    return _asg(mesh(name,v,f,M[0],uv),M,ids)
def slabm(O,U,V,W,H,M,seed=1):return tilesm('slab',O,U,V,math.ceil(W/.6-1e-4),math.ceil(H/1.2-1e-4),M,seed,W=W,H=H)
def cutter(P,z0,z1):
    o=ext(P,z0,z1,L.dark);o.hide_render=True;o.hide_set(True) if False else None;return o
def boolean(o,c,op='DIFFERENCE'):
    m=o.modifiers.new('bo','BOOLEAN');m.object=c;m.operation=op;m.solver='EXACT'
    try:m.material_mode='INDEX'
    except Exception:pass
    bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);o.modifiers.clear();o.data=me;return o
# ---- curved architecture
def sup(cx,cy,rx,ry,p=2.0,n=128,a0=0,a1=360):
    k=n if a1-a0>=360 else n+1;R=[]
    for i in range(k):
        a=math.radians(a0+(a1-a0)*i/n);c,s=math.cos(a),math.sin(a);R.append((cx+rx*math.copysign(abs(c)**(2/p),c),cy+ry*math.copysign(abs(s)**(2/p),s)))
    return R
def smooth(o,ang=.6):
    for p in o.data.polygons:p.use_smooth=True
    try:o.data.set_sharp_from_angle(angle=ang)
    except Exception:pass
    return o
def ext(P,z0,z1,mat,bev=0,seg=4):
    n=len(P);v=[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P];o=mesh('ext',v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],mat);smooth(o)
    if bev:
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=.9
    return o
def ringext(A,B,z0,z1,mat,bev=0,seg=4):
    """extruded ring between outline A (outer) and B (inner), same point count"""
    n=len(A);v=[(x,y,z0) for x,y in A]+[(x,y,z1) for x,y in A]+[(x,y,z0) for x,y in B]+[(x,y,z1) for x,y in B];f=[]
    for i in range(n):
        j=(i+1)%n;f+=[(i,j,j+n,i+n),(j+2*n,i+2*n,i+3*n,j+3*n),(i+n,j+n,j+3*n,i+3*n),(j,i,i+2*n,j+2*n)]
    o=mesh('ring',v,f,mat);smooth(o)
    if bev:
        m=o.modifiers.new('b','BEVEL');m.width=bev;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=.9
    return o
def cwall(P,z0,z1,t,mat):
    """wall that follows the open polyline P, thickness t to its left"""
    P=[Vector((*p,0)) for p in P];n=len(P);Q=[]
    for i in range(n):
        d=(P[min(i+1,n-1)]-P[max(i-1,0)]).normalized();Q.append(P[i]+Vector((-d.y,d.x,0))*t)
    v=[(p.x,p.y,z0) for p in P]+[(p.x,p.y,z1) for p in P]+[(p.x,p.y,z0) for p in Q]+[(p.x,p.y,z1) for p in Q];f=[]
    for i in range(n-1):f+=[(i,i+1,i+1+n,i+n),(i+1+2*n,i+2*n,i+3*n,i+1+3*n),(i+n,i+1+n,i+1+3*n,i+3*n),(i+1,i,i+2*n,i+1+2*n)]
    f+=[(0,n,3*n,2*n),(n-1,3*n-1,4*n-1,2*n-1)];return smooth(mesh('cwall',v,f,mat))
def csheet(P,z0,z1,mat,name='csheet'):
    n=len(P);return smooth(mesh(name,[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P],[(i,i+1,i+1+n,i+n) for i in range(n-1)],mat))
def sweep(prof,path,mat,caps=True,name='sweep',ang=.7):
    """closed profile [(across,up)] swept along path [(x,y,z,nx,ny)] where n is the across direction"""
    m=len(prof);v=[];f=[]
    for x,y,z,nx,ny in path:v+=[(x+nx*a,y+ny*a,z+b) for a,b in prof]
    for i in range(len(path)-1):
        for k in range(m):j=(k+1)%m;f.append((i*m+k,i*m+j,(i+1)*m+j,(i+1)*m+k))
    if caps:f+=[tuple(range(m-1,-1,-1)),tuple(range((len(path)-1)*m,len(path)*m))]
    o=mesh(name,v,f,mat);bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free();return smooth(o,ang)
def arcpath(cx,cy,r,a0,a1,n=48,z0=0,z1=0):
    R=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n);R.append((cx+r*math.cos(a),cy+r*math.sin(a),z0+(z1-z0)*i/n,math.cos(a),math.sin(a)))
    return R
def rrect(a0,a1,b0,b1,r,k=5):
    R=[]
    for cx,cy,s in((a1-r,b0+r,-90),(a1-r,b1-r,0),(a0+r,b1-r,90),(a0+r,b0+r,180)):
        for i in range(k+1):q=math.radians(s+90*i/k);R.append((cx+r*math.cos(q),cy+r*math.sin(q)))
    return R
def helix(cx,cy,r0,r1,h,a0,turn,n,mat,tread,rail,ledm):
    """sculptural helical stair: one white ribbon (soffit + two balustrades) and separate treads"""
    N=n*6;P=[(r0,-.24),(r1,-.24),(r1,.98),(r1-.055,.98),(r1-.055,-.02),(r0+.055,-.02),(r0+.055,.98),(r0,.98)]
    path=[(cx,cy,h*i/N,math.cos(math.radians(a0+turn*i/N)),math.sin(math.radians(a0+turn*i/N))) for i in range(N+1)];sweep(P,path,mat,name='stair')
    for (r,q,m,dz) in((r1-.0275,.022,rail,1.0),(r0+.0275,.018,rail,1.0),(r1-.075,.010,ledm,.16)):
        prof=[(r+q*math.cos(2*math.pi*k/10),dz+q*math.sin(2*math.pi*k/10)) for k in range(10)];sweep(prof,path,m,name='hrail',ang=3)
    for i in range(n):
        a,b=a0+turn*i/n,a0+turn*(i+1.06)/n;z=h*(i+1)/n
        for (z0,z1,m) in((z-.045,z,tread),(z-h/n-.02,z-.045,mat)):
            v=[];K=5
            for r in(r0+.058,r1-.058):
                for k in range(K+1):t=math.radians(a+(b-a)*k/K);v+=[(cx+r*math.cos(t),cy+r*math.sin(t),z0),(cx+r*math.cos(t),cy+r*math.sin(t),z1)]
            f=[];q=2*(K+1)
            for k in range(K):e=2*k;f+=[(e+1,e+3,q+e+3,q+e+1),(e,q+e,q+e+2,e+2),(e,e+2,e+3,e+1),(q+e,q+e+1,q+e+3,q+e+2)]
            f+=[(0,1,q+1,q),(2*K,q+2*K,q+2*K+1,2*K+1)];mesh('step',v,f,m)
def csofa(cx,cy,r,a0,a1,mat,base,seg=.95,dep=.98,back=True,h=.80):
    """curved modular sofa, open side towards the centre"""
    L_=math.radians(abs(a1-a0))*(r+.3);n=max(2,round(L_/seg));e=math.degrees(.008/r);d=(a1-a0)/n
    for i in range(n):
        a,b=a0+d*i+e,a0+d*(i+1)-e
        o=sweep(rrect(0,dep-.20,.16,.44,.09),arcpath(cx,cy,r,a,b,12),mat);m=o.modifiers.new('b','BEVEL');m.width=.05;m.segments=4;m.limit_method='ANGLE';m.angle_limit=1.0
        if back:
            o=sweep([(x+max(0,y-.4)*.18,y) for x,y in rrect(dep-.30,dep,.16,h,.12,6)],arcpath(cx,cy,r,a,b,12),mat);m=o.modifiers.new('b','BEVEL');m.width=.05;m.segments=4;m.limit_method='ANGLE';m.angle_limit=1.0
    sweep(rrect(.08,dep-.08,.02,.15,.02,2),arcpath(cx,cy,r,a0+3,a1-3,40),base)
def roundtable(x,y,r,h,top,leg,tt=.03):
    cyl(x,y,h-tt,h,r,top,.008,96);lathe([(r*.42,0),(r*.40,.03),(r*.20,h*.3),(r*.17,h*.5),(r*.22,h*.8),(r*.5,h-tt)],x,y,0,leg)
# ---- objects
def piano(cx,cy,rot,blk,ivory,gold_,z=.70):
    B=[(0,0),(1.5,0),(1.5,.62)];p0,p1,p2,p3=(1.5,.62),(1.5,1.20),(.98,1.12),(.86,1.72)
    for i in range(1,17):t=i/16;B.append(tuple((1-t)**3*p0[k]+3*(1-t)**2*t*p1[k]+3*(1-t)*t*t*p2[k]+t**3*p3[k] for k in(0,1)))
    for i in range(1,17):a=math.radians(180*i/16);B.append((.44+.42*math.cos(a),1.72+.46*math.sin(a)))
    B.append((0,1.72));O=[];off=lambda P,q:[(.75+(x-.75)*q,1.0+(y-1.0)*q) for x,y in P]
    O.append(ringext(B,off(B,.965),z,z+.30,blk,.004,2));O.append(ext(off(B,.97),z+.02,z+.05,flat('pno',(.55,.36,.14),.3)));O.append(ext(off(B,.93),z+.17,z+.19,gold_))
    for i in range(26):x=.10+i*.05;O.append(tube([(x,.42,z+.22),(.12+i*.028,2.02-.0006*i*i-.028*i,z+.22)],.0016,gold_,2))
    O.append(box(0,1.5,-.36,.02,z-.03,z+.06,blk,.01));O.append(box(.10,1.40,-.33,-.17,z+.06,z+.078,ivory,.002));O.append(box(0,.10,-.36,.02,z+.05,z+.16,blk,.01));O.append(box(1.40,1.5,-.36,.02,z+.05,z+.16,blk,.01));O.append(box(.10,1.40,-.17,-.14,z+.06,z+.20,blk))
    k=0
    for i in range(52):
        x=.10+i*.025;O.append(box(x-.0008,x+.0008,-.332,-.17,z+.0775,z+.0795,blk))
        if i%7 in(0,2,3,5,6) and i<51:O.append(box(x+.018,x+.031,-.27,-.17,z+.078,z+.092,blk))
    O.append(box(.35,1.15,.10,.12,z+.30,z+.56,blk,.004))
    lid=ext(B,0,.022,blk,.004,2);e=link(D.objects.new('lid',None));lid.parent=e;e.location=(0,0,z+.31);e.rotation_euler=(0,math.radians(-38),0);O.append(e);O.append(tube([(1.32,.75,z+.30),(1.06,.75,z+.30+.80)],.009,blk))
    for x,y in((.14,.05),(1.36,.05),(.45,1.80)):O.append(lathe([(.055,z),(.05,z-.1),(.032,.16),(.045,.12),(.03,.07),(.03,.05)],x,y,0,blk,24));O.append(cyl(x,y,.0,.05,.028,gold_,n=20))
    O.append(tube([(.75,.12,z),(.75,.10,.12)],.018,blk));O.append(box(.66,.84,-.02,.06,.10,.13,gold_,.01))
    O.append(cushbox(.35,1.15,-.98,-.64,.42,.52,blk,.002,.03));[O.append(cyl(x,y,0,.43,.016,gold_,n=14)) for x in(.40,1.10) for y in(-.93,-.69)]
    return par(O,'piano',(cx,cy,0),rot)
def garment(x,y,z,w,h,mat,ax='y',t=.05):
    """hanging garment seen from the side; ax = rod direction"""
    P=[(-w*.10,0),(w*.10,0),(w*.46,-.10),(w*.5,-.22),(w*.44,-h),(-w*.44,-h),(-w*.5,-.22),(-w*.46,-.10)];o=prism([(a+(x if ax=='y' else y),b+z) for a,b in P],'x' if ax=='y' else 'y',(y if ax=='y' else x)-t/2,(y if ax=='y' else x)+t/2,mat)
    m=o.modifiers.new('b','BEVEL');m.width=.018;m.segments=3;m.limit_method='ANGLE';smooth(o,1.2);return o
def bag(x,y,z,w,h,mat,met,rot=0):
    O=[];d=w*.40;o=box(-w/2,w/2,-d/2,d/2,0,h,mat);
    for v in o.data.vertices:
        if v.co.z>h/2:v.co.y*=.55;v.co.x*=.88
    m=o.modifiers.new('b','BEVEL');m.width=.014;m.segments=4;smooth(o);O.append(o);O.append(box(-w*.10,w*.10,-d*.40,-d*.33,h*.58,h*.68,met,.004))
    for s in(-1,1):O.append(tube([(-w*.24,s*d*.2,h*.96),(-w*.20,s*d*.2,h*1.42),(w*.20,s*d*.2,h*1.42),(w*.24,s*d*.2,h*.96)],.007,mat))
    return par(O,'bag',(x,y,z),rot)
def bottle(x,y,z,mat,foil,label,h=.31,lying=None):
    r=.038;pr=[(0,0),(r,0),(r,h*.60),(r*.9,h*.66),(r*.40,h*.74),(r*.36,h*.80)];o=lathe(pr,0,0,0,mat,20,'bot');c=lathe([(r*.38,h*.80),(r*.40,h*.99),(0,h)],0,0,0,foil,16);l=lathe([(r*1.01,h*.18),(r*1.01,h*.46)],0,0,0,label,20);return par([o,c,l],'bottle',(x,y,z))
def flames(x0,x1,y,z,h,n=1,ax='x'):
    for k in range(n):
        q=y+k*.09;P=[(x0,q,z),(x1,q,z),(x1,q,z+h),(x0,q,z+h)]
        if ax=='y':P=[(b,a,c) for a,b,c in P]
        mesh('fire',P,[(0,1,2,3)],L.fire,[(k*.37,0),(k*.37+(x1-x0)*.55,0),(k*.37+(x1-x0)*.55,1),(k*.37,1)])
def firelight(name,x,y,z,e):
    l=D.lights.new(name,'POINT');l.energy=e;l.color=(1,.45,.15);l.shadow_soft_size=.3;o=link(D.objects.new(name,l));o.location=(x,y,z);o.visible_camera=False;o.visible_glossy=False;return o
def fireanim(D,t):
    f=D.materials['fire'].node_tree.nodes;f['flick'].inputs['W'].default_value=t*.7;f['fmap'].inputs['Location'].default_value[1]=-t*1.3
def wavewater(D,q,t,a=.35,dx=.04,dy=.08):
    w=D.materials[q].node_tree.nodes;w['wave'].inputs['W'].default_value=t*a;w['drift'].inputs[1].default_value=(t*dx,t*dy,0)
def nosample(*M):
    for m in M:m.cycles.emission_sampling='NONE'
# ---- city
def citymat(name='city',haze=(.10,.12,.20),hd=700,lit=.60,es=2.2):
    m,n,b=nt(name);N=n.nodes;K=n.links;b.inputs['Base Color'].default_value=(.018,.022,.032,1);b.inputs['Roughness'].default_value=.18;b.inputs['Specular IOR Level'].default_value=.6
    def M(op,a,c=None,v=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,c)):
            if x is None:continue
            if isinstance(x,(int,float)):q.inputs[i].default_value=x
            else:K.new(x,q.inputs[i])
        return q.outputs[0]
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],s.inputs[0]);no=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Normal'],no.inputs[0]);isl=g.outputs['Random Per Island']
    u=M('DIVIDE',M('ADD',s.outputs[0],s.outputs[1]),M('ADD',M('MULTIPLY',isl,1.5),1.5));v=M('DIVIDE',s.outputs[2],3.5)
    c=N.new('ShaderNodeCombineXYZ');K.new(M('FLOOR',u),c.inputs[0]);K.new(M('FLOOR',v),c.inputs[1]);K.new(M('MULTIPLY',isl,971.0),c.inputs[2]);w=N.new('ShaderNodeTexWhiteNoise');K.new(c.outputs[0],w.inputs[0])
    fu,fv=M('FRACT',u),M('FRACT',v);mask=M('MULTIPLY',M('MULTIPLY',M('GREATER_THAN',fu,.10),M('LESS_THAN',fu,.90)),M('MULTIPLY',M('GREATER_THAN',fv,.24),M('LESS_THAN',fv,.80)))
    c2=N.new('ShaderNodeCombineXYZ');K.new(M('FLOOR',M('DIVIDE',u,7.0)),c2.inputs[0]);K.new(M('FLOOR',v),c2.inputs[1]);K.new(M('MULTIPLY',isl,517.0),c2.inputs[2]);w2=N.new('ShaderNodeTexWhiteNoise');K.new(c2.outputs[0],w2.inputs[0])
    on=M('GREATER_THAN',M('ADD',M('MULTIPLY',w.outputs[0],.62),M('MULTIPLY',w2.outputs[0],.38)),M('ADD',lit-.12,M('MULTIPLY',isl,.26)));side=M('LESS_THAN',M('ABSOLUTE',no.outputs[2]),.5)
    sc=N.new('ShaderNodeSeparateColor');K.new(w.outputs[1],sc.inputs[0]);k=M('MULTIPLY',M('MULTIPLY',mask,on),M('MULTIPLY',side,M('ADD',M('MULTIPLY',M('POWER',sc.outputs[1],3.0),es),.12)))
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(1,.50,.20,1);e[1].color=(.80,.88,1,1);x=e.new(.7);x.color=(1,.72,.44,1);K.new(sc.outputs[0],cr.inputs[0]);K.new(cr.outputs[0],b.inputs['Emission Color']);K.new(k,b.inputs['Emission Strength'])
    cd=N.new('ShaderNodeCameraData');fg=M('SUBTRACT',1.0,M('EXPONENT',M('DIVIDE',cd.outputs['View Distance'],-hd)));em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*haze,1);mx=N.new('ShaderNodeMixShader');K.new(fg,mx.inputs[0]);K.new(b.outputs[0],mx.inputs[1]);K.new(em.outputs[0],mx.inputs[2]);K.new(mx.outputs[0],N['Material Output'].inputs[0]);nosample(m);return m
def boxes(name,B,mat):
    v=[];f=[]
    for x0,x1,y0,y1,z0,z1 in B:
        k=len(v);v+=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)];f+=[tuple(k+q for q in F) for F in((0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3))]
    return mesh(name,v,f,mat)
def pool(name,col,es,cs=1.6):
    """pool water with a slow caustic pattern (4D voronoi) under the surface"""
    pw=L.mkwater(name,col,(.02,.38,.52),es,1.3,.10,.05);tn=pw.node_tree;bs=next(q for q in tn.nodes if q.type=='BSDF_PRINCIPLED')
    vo=tn.nodes.new('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';vo.voronoi_dimensions='4D';vo.name='ca';vo.inputs['Scale'].default_value=cs;nn=tn.nodes.new('ShaderNodeTexNoise');nn.inputs['Scale'].default_value=1.1;mxv=tn.nodes.new('ShaderNodeVectorMath');mxv.operation='ADD';gg=tn.nodes.new('ShaderNodeNewGeometry');tn.links.new(gg.outputs['Position'],nn.inputs['Vector']);tn.links.new(gg.outputs['Position'],mxv.inputs[0]);tn.links.new(nn.outputs[1],mxv.inputs[1]);tn.links.new(mxv.outputs[0],vo.inputs['Vector'])
    cr=tn.nodes.new('ShaderNodeValToRGB');tn.links.new(vo.outputs['Distance'],cr.inputs[0]);cr.color_ramp.interpolation='EASE';cr.color_ramp.elements[0].position=.0;cr.color_ramp.elements[0].color=(.155,.62,.68,1);cr.color_ramp.elements[1].position=.20;cr.color_ramp.elements[1].color=(.055,.36,.43,1);tn.links.new(cr.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=es;return pw
def lounger(x,y,rot,mat,base):
    """white sculptural chaise"""
    P=[(-.95,.52),(-.62,.33),(-.30,.24),(.10,.28),(.45,.36),(.75,.33),(1.0,.27)];Z=np.interp(np.linspace(-.95,1.0,40),[p[0] for p in P],[p[1] for p in P]);X=np.linspace(-.95,1.0,40);k=np.ones(5)/5;Z=np.convolve(np.pad(Z,2,mode='edge'),k,'valid');Zb=np.interp(X,(-.95,-.5,.2,1),(.40,.05,.05,.17))
    pr=[(a,z+.09) for a,z in zip(X,Z)]+[(a,min(zb,z+.02)) for a,z,zb in list(zip(X,Z,Zb))[::-1]];o=sweep(pr,[(0,-.36,0,1,0),(0,.36,0,1,0)],base);pr2=[(a,z+.16) for a,z in zip(X[1:-1],Z[1:-1])]+[(a,z+.09) for a,z in zip(X[1:-1][::-1],Z[1:-1][::-1])];q=sweep(pr2,[(0,-.33,0,1,0),(0,.33,0,1,0)],mat)
    for w in(o,q):
        m=w.modifiers.new('b','BEVEL');m.width=.02;m.segments=3;m.limit_method='ANGLE';m.angle_limit=1.0
    return par([o,q],'chaise',(x,y,0),rot)
# ---- the villa's own tower seen from above: glazed rooms, bronze fins, lit slab edges, and a dark street with traffic
def _math(N,K):
    def M(op,a,c=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,x in enumerate((a,c)):
            if x is None:continue
            if isinstance(x,(int,float)):q.inputs[i].default_value=x
            else:K.new(x,q.inputs[i])
        return q.outputs[0]
    return M
def roommat(name='rooms',rw=3.3,fh=3.5,off=0,lit=.42,es=1.5):
    m,n,b=nt(name);N=n.nodes;K=n.links;M=_math(N,K);b.inputs['Base Color'].default_value=(.010,.012,.018,1);b.inputs['Roughness'].default_value=.10;b.inputs['Specular IOR Level'].default_value=.45
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],s.inputs[0]);u=M('DIVIDE',M('ADD',M('ADD',s.outputs[0],s.outputs[1]),500.0),rw);v=M('DIVIDE',M('ADD',s.outputs[2],700.0+off),fh)
    def rnd(a,c,z):
        o=N.new('ShaderNodeCombineXYZ');K.new(a,o.inputs[0]);K.new(c,o.inputs[1]);o.inputs[2].default_value=z;w=N.new('ShaderNodeTexWhiteNoise');K.new(o.outputs[0],w.inputs[0]);return w.outputs[0]
    fu,fv=M('FRACT',u),M('FRACT',v);U,V=M('FLOOR',u),M('FLOOR',v);on=M('LESS_THAN',rnd(U,V,1.5),lit);br=rnd(U,V,4.5);cu=rnd(U,V,7.5)
    # curtains cover a random share of the bay, ceiling line brighter than the floor
    drape=M('ADD',.38,M('MULTIPLY',M('GREATER_THAN',fu,M('MULTIPLY',cu,.75)),.62));fold=M('ADD',.88,M('MULTIPLY',M('SINE',M('MULTIPLY',u,95.0)),.12));grad=M('ADD',.22,M('POWER',fv,1.8));furn=M('ADD',.30,M('MULTIPLY',M('GREATER_THAN',M('ADD',fv,M('MULTIPLY',M('GREATER_THAN',M('ABSOLUTE',M('SUBTRACT',fu,cu)),.22),.4)),.34),.70))
    k=M('MULTIPLY',M('MULTIPLY',on,M('MULTIPLY',drape,fold)),M('MULTIPLY',M('MULTIPLY',grad,furn),M('MULTIPLY',M('ADD',.35,br),es)))
    cr=N.new('ShaderNodeValToRGB');e=cr.color_ramp.elements;e[0].color=(1,.50,.20,1);e[1].color=(1,.80,.58,1);K.new(rnd(U,V,9.5),cr.inputs[0]);K.new(cr.outputs[0],b.inputs['Emission Color']);K.new(k,b.inputs['Emission Strength']);nosample(m);return m
def tower(x0,x1,y0,y1,z0,z1,glass,fin,led,fh=3.5,fw=1.65):
    box(x0,x1,y0,y1,z0,z1,glass,0,'twglass');F=[];S=[];E=[];d=.42;z=z1-.6
    nx=round((x1-x0)/fw);ny=round((y1-y0)/fw)
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx;F+=[(x-.05,x+.05,y0-d,y0,z0,z1)]
    for i in range(ny+1):
        y=y0+(y1-y0)*i/ny;F+=[(x0-d,x0,y-.05,y+.05,z0,z1),(x1,x1+d,y-.05,y+.05,z0,z1)]
    while z>z0:
        S.append((x0-d*.8,x1+d*.8,y0-d*.8,y1,z-.34,z));E+=[(x0-d*.8,x1+d*.8,y0-d*.8-.02,y0-d*.8,z-.19,z-.14),(x0-d*.8-.02,x0-d*.8,y0-d*.8,y1,z-.19,z-.14)];z-=fh
    boxes('twfin',F,fin);boxes('twslab',S,fin);boxes('twled',E,led)
def streetmat(name='street',step=52):
    m,n,b=nt(name);N=n.nodes;K=n.links;M=_math(N,K);b.inputs['Base Color'].default_value=(.012,.012,.016,1);b.inputs['Roughness'].default_value=.5
    g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');K.new(g.outputs['Position'],s.inputs[0]);tot=[];glow=[]
    for a,c in((0,1),(1,0)):
        p=M('ADD',s.outputs[a],step*20.5);q=M('ADD',s.outputs[c],5000.0);r=M('SUBTRACT',M('MULTIPLY',M('FRACT',M('DIVIDE',p,step)),step),step/2);r=M('SUBTRACT',step/2,M('ABSOLUTE',r)) # distance from the axis of the street
        lane=M('FLOOR',M('DIVIDE',p,3.2));car=M('FLOOR',M('DIVIDE',q,9.0));o=N.new('ShaderNodeCombineXYZ');K.new(lane,o.inputs[0]);K.new(car,o.inputs[1]);o.inputs[2].default_value=a+.5;w=N.new('ShaderNodeTexWhiteNoise');K.new(o.outputs[0],w.inputs[0])
        h=M('MULTIPLY',M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',p,3.2)),.5)),.28),M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',M('FRACT',M('DIVIDE',q,9.0)),.5)),.10));tot.append(M('MULTIPLY',M('MULTIPLY',h,M('GREATER_THAN',w.outputs[0],.55)),M('LESS_THAN',r,6.4)))
        lamp=M('POWER',M('ABSOLUTE',M('COSINE',M('MULTIPLY',q,math.pi/24))),6.0);glow.append(M('MULTIPLY',M('LESS_THAN',r,8.0),M('ADD',.02,M('MULTIPLY',lamp,.10))))
    car=M('MAXIMUM',*tot);gl=M('MAXIMUM',*glow);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';K.new(car,mx.inputs[0]);mx.inputs[6].default_value=(1,.50,.20,1);mx.inputs[7].default_value=(1,.84,.62,1);K.new(mx.outputs[2],b.inputs['Emission Color']);K.new(M('ADD',gl,M('MULTIPLY',car,2.2)),b.inputs['Emission Strength']);nosample(m);return m
