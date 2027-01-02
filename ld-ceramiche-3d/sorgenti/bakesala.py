# Showroom al chiuso: luce calcolata su pavimento, soffitto, pareti (F C N S E W) e sugli arredi (A). Uso: python3 bakesala.py F C N S E W A  -> out/sala_*.npy, out/ar_*.npy
import bpy,sys,os,math,time,numpy as np
O='/tmp/claude-0/s/937815556084/scratchpad/ld/out/'
bpy.ops.wm.open_mainfile(filepath=O+'arredi.blend');S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(os.environ.get('SPP','96'));S.cycles.use_denoising=False;S.cycles.max_bounces=6;S.cycles.diffuse_bounces=5
X0,X1,Y0,Y1,Z0,Z1=-86,12,-9.5,16.5,-1.05,5.6
def mat(n,c,e=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial')
    b=t.nodes.new('ShaderNodeEmission' if e else 'ShaderNodeBsdfDiffuse');b.inputs[0].default_value=(*c,1)
    if e:b.inputs[1].default_value=e
    t.links.new(b.outputs[0],o.inputs[0]);return m
def quad(n,p,m):
    me=bpy.data.meshes.new(n);me.from_pydata(p,[],[(0,1,2,3)]);u=me.uv_layers.new(name='LM')
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):u.data[i].uv=c
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o);me.materials.append(m);return o
def box(c,s,m,r=0):
    a=[(x,y,z) for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)];f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new('b');k,q=math.cos(r),math.sin(r);me.from_pydata([(c[0]+x*s[0]*k-y*s[1]*q,c[1]+x*s[0]*q+y*s[1]*k,c[2]+z*s[2]) for x,y,z in a],[],f);me.materials.append(m);o=bpy.data.objects.new('b',me);S.collection.objects.link(o)
Q={'F':([(X0,Y0,Z0),(X1,Y0,Z0),(X1,Y1,Z0),(X0,Y1,Z0)],(.62,.58,.52),2048,544),'C':([(X0,Y1,Z1),(X1,Y1,Z1),(X1,Y0,Z1),(X0,Y0,Z1)],(.82,.81,.79),1024,272),
'N':([(X0,Y1,Z0),(X1,Y1,Z0),(X1,Y1,Z1),(X0,Y1,Z1)],(.76,.74,.70),2048,144),'S':([(X1,Y0,Z0),(X0,Y0,Z0),(X0,Y0,Z1),(X1,Y0,Z1)],(.76,.74,.70),2048,144),
'E':([(X1,Y1,Z0),(X1,Y0,Z0),(X1,Y0,Z1),(X1,Y1,Z1)],(.20,.22,.30),512,128),'W':([(X0,Y0,Z0),(X0,Y1,Z0),(X0,Y1,Z1),(X0,Y0,Z1)],(.76,.74,.70),512,128)}
ob={k:quad(k,p,mat(k,c)) for k,(p,c,w,h) in Q.items()}
lu=mat('luce',(1,.93,.82),16)
for k in range(-4,10):
    x=-53.25+6.5*k
    if x<X0 or x>X1:continue
    box((x,(Y0+Y1)/2,Z1-.02),(.16,Y1-Y0,.04),lu)
    for y in(Y0+.02,Y1-.02):box((x,y,(Z0+Z1)/2),(.16,.04,Z1-Z0),lu)
g=mat('g',(.6,.56,.5));w,h=1.6,3.2
import json
for _,x,y,a in json.load(open(O+'giro.json'))['lastre']:box((x,y,Z0+.05+h/2),(w,.03,h),g,a)
n=mat('n',(.04,.055,.11));box((-62,3.6,Z0+.408),(.68,5.7,.816),n);k=.034
for u,v,a,b in[(-70,0,14,64),(-52,-26,30,12),(-22,0,16,64),(-6,28,26,10),(-6,-28,26,10),(10,0,12,50)]:box((-62,3.6-u*k,Z0+57.5*k+v*k+.1),(.3,a*k,b*k),n)
for v in(-1,1):
    for q in(-1,1):box((-62,3.6-(47+v*15+q*0)*k,Z0+57.5*k+q*13*k),(.3,17*k,17*k),n)
S.world=bpy.data.worlds.new('w');bk=S.render.bake;bk.margin=2;bk.use_pass_direct=True;bk.use_pass_indirect=True;bk.use_pass_color=False
def sel(o):bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
def arredi(quali):
    for o in [o for o in bpy.data.objects if o.name.startswith('ar_') and o.name.split('_')[1] in quali]:
        t=time.time();sel(o);me=o.data
        for n in [a.name for a in me.color_attributes]:me.color_attributes.remove(me.color_attributes[n])
        me.color_attributes.active_color=me.color_attributes.new('luce','FLOAT_COLOR','CORNER');bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS')
        a=np.zeros(len(me.loops)*4,'f');me.color_attributes['luce'].data.foreach_get('color',a);np.save(O+o.name+'.npy',a.reshape(-1,4)[:,:3]);print(o.name,a.mean(),round(time.time()-t),flush=True)
    for q in quali:
        for k,W,H in(('W',256,256),('P',256,192)):
            o=bpy.data.objects.get(k+'_'+q)
            if not o:continue
            sel(o);im=bpy.data.images.new(k+q,W,H,float_buffer=True);im.colorspace_settings.name='Non-Color';nt=o.data.materials[0].node_tree
            u=nt.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap'
            for x in list(nt.nodes):
                if x.type=='TEX_IMAGE':nt.links.new(u.outputs[0],x.inputs[0])
            n=nt.nodes.new('ShaderNodeTexImage');n.image=im;nt.nodes.active=n;o.data.uv_layers.active=o.data.uv_layers['LM'];bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM')
            a=np.zeros(W*H*4,'f');im.pixels.foreach_get(a);np.save(O+f'am_{k}_{q}.npy',a.reshape(H,W,4)[:,:,:3]);print(k,q,a.mean(),flush=True)
for z in sys.argv[1:]:
    for o in bpy.data.objects:
        if 'tonda' in o.name:o.hide_render=len(z)==1   # al suo posto, dopo, c'è la posa: niente ombra fissa a terra
    if len(z)>1:arredi([z]);continue
    t=time.time();_,_,W,H=Q[z];o=ob[z];bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
    im=bpy.data.images.new(z,W,H,float_buffer=True);im.colorspace_settings.name='Non-Color';nt=o.data.materials[0].node_tree;q=nt.nodes.new('ShaderNodeTexImage');q.image=im;nt.nodes.active=q
    bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'});a=np.zeros(W*H*4,'f');im.pixels.foreach_get(a);a=a.reshape(H,W,4)[:,:,:3];np.save(O+'sala_'+z+'.npy',a);print(z,a.mean((0,1)),round(time.time()-t),flush=True)
