# reel "dal grezzo al finito": stanza a camera fissa, stati successivi. python3 <video>.py render <stato...> | blend
import sys,os,json,math
R_='/tmp/claude-0/s/937815556084/scratchpad';ARG=sys.argv[:]
sys.argv=['x'];src=open(R_+'/ld/arredi.py').read().split("def luci(")[0];exec(src)
sys.argv=ARG;Z=0
def base(*a,**k):pass
OUTR=R_+'/ld/reel'
load('ceramic_vase_01','ceramic_vase_02',*globals().get('PRE',[]));ORIG=set(D.objects);GR={};TILE={}
for o in ORIG:o.hide_render=True
class G:   # tutto quello che nasce qui dentro appartiene al gruppo
    def __init__(s,n,loc=(0,0,0),rot=0):s.n,s.l,s.r=n,loc,rot
    def __enter__(s):s.b=set(D.objects);return s
    def __exit__(s,*a):
        new=[o for o in D.objects if o not in s.b and o not in ORIG];bpy.context.view_layer.update()
        e=link(D.objects.new('G_'+s.n,None))
        for o in new:
            if o.parent is None or o.parent not in new:
                m=o.matrix_world.copy();o.parent=e;o.matrix_world=m
        e.location=s.l;e.rotation_euler=(0,0,s.r);GR.setdefault(s.n,[]).append((e,new,Vector(s.l)))
def lastra(gr,nome,mat,O,U,V,w,h,uv,sp=.012):   # pezzo di rivestimento, con bordo; uv=(u0,v0,u1,v1,ruotata)
    O,U,V=map(Vector,(O,U,V));N=U.cross(V);g=.0009;a=O+U*g+V*g;W=U*(w-2*g);H=V*(h-2*g);P=[a,a+W,a+W+H,a+H];v=P+[p-N*sp for p in P]
    u0,v0,u1,v1,r=uv;q=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
    if r:q=[(1-s,1-t) for s,t in q]
    UV=q+sum([[q[i],q[i],q[(i+1)%4],q[(i+1)%4]] for i in range(4)],[])
    o=mesh(nome,v,[(0,1,2,3)]+[(i,i+4,(i+1)%4+4,(i+1)%4) for i in range(4)],mat,UV)
    TILE.setdefault(gr,[]).append({'q':[list(p) for p in P],'n':list(N)});return o
def griglia(gr,mat,O,U,V,cw,rh,uvf):
    k=0;x=0;O,U,V=map(Vector,(O,U,V))
    for i,w in enumerate(cw):
        y=0
        for j,h in enumerate(rh):lastra(gr,'t',mat,O+U*x+V*y,U,V,w,h,uvf(i,j));y+=h
        x+=w
def tmat(name,file,rough=.06,sat=1.12,val=1,coat=.3,con=0):
    m,n,bs=nt(name);x=n.nodes.new('ShaderNodeTexImage');x.image=img(file);x.interpolation='Cubic';h=n.nodes.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;n.links.new(x.outputs[0],h.inputs['Color']);c=n.nodes.new('ShaderNodeBrightContrast');c.inputs['Contrast'].default_value=con;n.links.new(h.outputs[0],c.inputs[0]);n.links.new(c.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=rough;bs.inputs['Coat Weight'].default_value=coat;bs.inputs['Coat Roughness'].default_value=.03;return m
LU={}
def luce(gr,o):LU.setdefault(gr,[]).append((o,o.data.energy));return o
def emi(gr,m):LU.setdefault(gr,[]).append((m,m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value));return m
def ledm(name,es,col=(1,.72,.44)):return flat(name,(.9,.85,.8),em=col,es=es)
def applica(vis,luci,off={}):
    for n,L in GR.items():
        on=n in vis
        for e,new,l in L:
            for o in new:o.hide_render=not on
            if e.animation_data:e.animation_data_clear()
            q=off.get(n)
            e.location=l
            if q and not isinstance(q[0],(int,float)):
                for fr,p in enumerate(q):e.location=l+Vector(p);e.keyframe_insert('location',frame=fr)
                for c in (e.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(e.animation_data.action,'layers') else e.animation_data.action.fcurves):
                    for k in c.keyframe_points:k.interpolation='LINEAR'
    for n,L in LU.items():
        k=luci.get(n,0)
        for o,e in L:
            if isinstance(o,bpy.types.Material):o.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=e*k
            else:o.data.energy=e*k;o.hide_render=k==0
def moto(n,vis,luci,D_,modo,nf=7,q=12):   # stati di movimento: il gruppo n arriva da D_ e si ferma
    # modo 'cade' accelera fino al colpo, 'scorre' rallenta
    f=(lambda t:1-t*t) if modo=='cade' else (lambda t:(1-t)**2.4)
    o={}
    for i in range(nf):
        k=[max(0,f(min(1,max(0,(i+d)/nf)))) for d in(-.5,0,.5)]
        o[f'm_{n[0] if isinstance(n,list) else n}_{i}']=(vis,luci,{g:[tuple(c*x for c in D_) for x in k] for g in(n if isinstance(n,list) else [n])},q)
    return o
def camera(d,z,hw,shift=0,x=0):   # hw = semi-larghezza inquadrata a y=0
    c=D.cameras.new('cam');o=link(D.objects.new('cam',c));S.camera=o;o.location=(x,-d,z);o.rotation_euler=(math.pi/2,0,0);c.sensor_fit='HORIZONTAL';c.sensor_width=36;c.lens=18*d/hw;c.shift_y=shift;c.clip_start=.05;c.clip_end=60
    json.dump({'d':d,'z':z,'x':x,'f':d/hw,'shift':shift,'tiles':TILE},open(f'{OUTR}/{NOME}.json','w'))
def prepara(w,exp,look='AgX - Medium High Contrast'):
    S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_adaptive_sampling=True;C.adaptive_threshold=.04;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.max_bounces=8;C.diffuse_bounces=3;C.glossy_bounces=4;C.transparent_max_bounces=16;C.transmission_bounces=4;C.sample_clamp_indirect=3;C.sample_clamp_direct=30;C.caustics_reflective=C.caustics_refractive=False;C.use_light_tree=True
    S.render.resolution_x=w;S.render.resolution_y=w*16//9;S.render.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look=look;S.view_settings.exposure=exp;S.render.image_settings.file_format='PNG'
    if not S.world:S.world=D.worlds.new('w')
    S.world.use_nodes=True;g=S.world.node_tree.nodes.get('Background') or S.world.node_tree.nodes.new('ShaderNodeBackground');g.inputs[1].default_value=0
def zona(o):   # rettangolo (0-1, alto-sinistra) che contiene il pezzo in movimento con ombra e riflesso
    C=json.load(open(f'{OUTR}/{NOME}.json'));xs=[];ys=[];bpy.context.view_layer.update()
    for g,K in o.items():
        for e,objs,loc in GR[g]:
            P=[ob.matrix_world@Vector(c) for ob in objs if hasattr(ob,'bound_box') and ob.type=='MESH' for c in ob.bound_box];b0=e.matrix_world.translation.copy()
            for d in K:
                for p in P:
                    w=p-b0+Vector(loc)+Vector(d)
                    for z in(w.z,0,-w.z):
                        q=max(.15,w.y+C['d']);xs.append(.5+C['f']*(w.x-C['x'])/q/2);ys.append(.5-(C['f']*(z-C['z'])/q/2-C['shift'])*9/16)
    cl=lambda v:min(1,max(0,v));z=[cl(min(xs)-.07),cl(min(ys)-.05),cl(max(xs)+.07),cl(max(ys)+.05)]
    for i in(0,1):   # mai una zona nulla: il pezzo puo' essere ancora fuori campo
        if z[i+2]-z[i]<.12:z[i]=min(z[i],.88);z[i+2]=z[i]+.12
    return [0,0,1,1] if 'tenda' in o else z
def esegui(ST,exp):   # ST: nome -> (visibili, luci, spostamenti, qualita)
    import time;W=int(os.environ.get('W','1134'));k=float(os.environ.get('Q','1'));prepara(W,exp);os.makedirs(f'{OUTR}/{NOME}_{W}',exist_ok=True)
    L=ARG[1:] or list(ST);n,i=map(int,os.environ.get('PART','1/0').split('/'))
    if 'THR' in os.environ:S.render.threads_mode='FIXED';S.render.threads=int(os.environ['THR'])
    ZONE=json.load(open(f'{OUTR}/{NOME}_zone.json')) if os.path.exists(f'{OUTR}/{NOME}_zone.json') else {}
    for s in L[i::n]:
        p=f'{OUTR}/{NOME}_{W}/{s}.png'
        if os.path.exists(p) and 'RIFAI' not in os.environ:continue
        v,l,o,q=ST[s];applica(v,l,o);S.render.use_motion_blur=bool(o);S.render.motion_blur_shutter=1.0;S.render.use_border=False
        if o:   # si ricalcola solo la zona toccata dal movimento (oggetto, ombra e riflesso)
            z=zona(o);ZONE[s]=z;json.dump(ZONE,open(f'{OUTR}/{NOME}_zone.json','w'));S.render.use_border=True;S.render.use_crop_to_border=False;S.render.border_min_x,S.render.border_max_x=z[0],z[2];S.render.border_min_y,S.render.border_max_y=1-z[3],1-z[1]
        S.frame_set(1);S.cycles.samples=max(4,int(q*k));t=time.time();S.render.filepath=p[:-4]+'_tmp.png';bpy.ops.render.render(write_still=True);os.replace(p[:-4]+'_tmp.png',p);print('T',s,round(time.time()-t,1),flush=True)
def tubo_rame(P,r=.011):return tube(P,r,rame,8)
rame=flat('rame',(.72,.36,.20),.32,1);blug=flat('blug',(.05,.13,.42),.5);rosso=flat('rosso',(.5,.05,.04),.5);cavo=flat('cavo',(.03,.03,.03),.6)
def grezzo(X0,X1,H,Y,tubi):   # muri e massetto al grezzo, con impianti
    c1=pbr('cw','concrete_wall_008',.42,(.92,.94,1),1,1.2,val=1.0,sat=.35);c2=pbr('cf','brushed_concrete',.5,(.95,.95,.98),1,1,val=.95,sat=.3);c3=pbr('cs','grey_plaster_02',.55,(.80,.81,.84),1,1.2,val=.95,sat=.35)
    box(X0-.2,X1+.2,.0,.2,0,H,c1);box(X0-.2,X0,-Y,0,0,H,c3);box(X1,X1+.2,-Y,0,0,H,c3);box(X0-.2,X1+.2,-Y,.2,-.2,0,c2);box(X0-.2,X1+.2,-Y,.2,H,H+.2,c3);box(X0-.2,X1+.2,-Y-.2,-Y,0,H,c3)
    for x,z in tubi:
        for d,m in((-.075,rosso),(.075,blug)):
            c=cyl(0,0,0,.05,.012,rame,0,20);c.rotation_euler=(math.pi/2,0,0);c.location=(x+d,-.025,z);c=cyl(0,0,0,.012,.02,m,0,20);c.rotation_euler=(math.pi/2,0,0);c.location=(x+d,-.052,z)
        c=cyl(0,0,-.001,.004,.055,cavo,0,30);c.rotation_euler=(math.pi/2,0,0);c.location=(x,-.002,z-.32)
def posa(a,loc,rot=0,h=None):inst(info[a][1],loc,rot,(h/info[a][2][2]) if h else 1)
def posa1(a,k,loc,rot=0,h=None):   # un solo soggetto di un modello che ne contiene piu' d'uno
    ms=[o for o in info[a][1] if o.type=='MESH'];o=ms[k%len(ms)];bpy.context.view_layer.update();c=o.copy();S.collection.objects.link(c);c.parent=None;m3=o.matrix_world.to_3x3();P=[m3@v.co for v in o.data.vertices];z=min(p.z for p in P);H_=max(p.z for p in P)-z;B=[p for p in P if p.z<z+.06*H_];cx_=sum(p.x for p in B)/len(B);cy_=sum(p.y for p in B)/len(B);k_=h/H_ if h else 1
    n_=len(ms)//2;f_=ms[(k%n_)+n_].copy();S.collection.objects.link(f_);f_.parent=None;d_=ms[(k%n_)+n_].matrix_world.translation-o.matrix_world.translation   # tronco + foglie
    TR_=Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')@Matrix.Scale(k_,4)@Matrix.Translation((-cx_,-cy_,-z));c.matrix_world=TR_@m3.to_4x4();f_.matrix_world=TR_@Matrix.Translation(d_)@ms[(k%n_)+n_].matrix_world.to_3x3().to_4x4()
def intonaco(X0,X1,H,Y,cs,cc,porta=(.16,.09,.05),lato=True):   # pareti laterali e controsoffitto finiti con gola luminosa
    side=flat('side',cs,.8);ceil=flat('ceil',cc,.8)
    if lato:box(X0,X0+.012,-Y,-.012,.012,H,side)
    box(X1-.012,X1,-Y,-.012,.012,H,side);box(X0,X1,-Y,-Y+.012,.012,H,side);box(-.5,.5,-Y+.012,-Y+.05,.012,2.15,flat('porta',porta,.4))
    box(X0,X1,-Y,-.20,H-.10,H-.085,ceil);box(X0+.02,X1-.02,-.215,-.20,H-.10,H-.04,ceil);box(X0+.02,X1-.02,-.19,-.17,H-.05,H-.035,Lco)
