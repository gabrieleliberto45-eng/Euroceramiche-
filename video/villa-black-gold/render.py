import bpy,sys,os,math,time
from mathutils import Vector
import numpy as np
from scipy.interpolate import PchipInterpolator,CubicSpline
H=os.path.dirname(os.path.abspath(__file__));bpy.ops.wm.open_mainfile(filepath=H+'/villa.blend')
S=bpy.context.scene;D=bpy.data;E=os.environ
K=[(0,0,-20.5,2.1, 0,0,4.9,19),(2.4,0,-15.2,1.15, 0,0,4.3,19),(4.8,0,-6.6,1.35, 0,3,2.7,19),(6.6,0,-.7,1.45, -.3,6,1.9,19),(8.6,.25,1.9,.55, -1.7,8,1.15,19),(10.6,1.3,2.5,.60, -3.2,8,1.25,19),(12.6,2.1,1.7,1.55, -3.9,7.2,1.75,19),(14.2,2.3,1.35,1.9, -4.0,7.0,1.75,19)]
K=np.array(K);P=CubicSpline(K[:,0],K[:,1:],bc_type='clamped')
def setup(t):
    v=P(t);c=S.camera;c.location=v[:3];c.rotation_euler=(Vector(v[3:6])-Vector(v[:3])).to_track_quat('-Z','Y').to_euler();c.data.lens=float(v[6])
    x=min(1,max(0,(t-3.0)/2.2));x=x*x*(3-2*x)
    D.objects['doorL'].location.x=-1.5*x;D.objects['doorR'].location.x=1.5*x
    w=D.materials['water'].node_tree.nodes;w['wave'].inputs['W'].default_value=t*.35;w['drift'].inputs[1].default_value=(t*.05,t*.12,0)
    f=D.materials['fire'].node_tree.nodes;f['flick'].inputs['W'].default_value=t*.7;f['fmap'].inputs['Location'].default_value=(0,0,0);f['fmap'].inputs['Location'].default_value[1]=-t*1.3
    D.lights['firel'].energy=60*(1+.12*math.sin(t*9)+.08*math.sin(t*23+1))
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(E.get('SPP','32'));C.use_adaptive_sampling=True;C.adaptive_threshold=float(E.get('TH','.03'));C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL'
C.max_bounces=6;C.diffuse_bounces=3;C.glossy_bounces=4;C.transparent_max_bounces=12;C.transmission_bounces=4;C.sample_clamp_indirect=4;C.sample_clamp_direct=20;C.caustics_reflective=False;C.caustics_refractive=False;C.use_light_tree=True
w=int(E.get('W','360'));S.render.resolution_x=w;S.render.resolution_y=w*16//9;S.render.resolution_percentage=100;S.render.use_persistent_data=True;S.render.threads_mode='FIXED';S.render.threads=int(E.get('TH_N','4'))
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=float(E.get('EXP','0.35'))
n=S.world.node_tree.nodes;n['BG'].inputs[1].default_value=float(E.get('SKY','.13'));n['skyrot'].inputs['Rotation'].default_value=(0,0,math.radians(float(E.get('ROT','-122'))))
_t=S.world.node_tree;_e=[x for x in n if x.type=='TEX_ENVIRONMENT'][0];_e.image=D.images.load(H+'/../ph/h/'+E.get('HDR','belfast_sunset_puresky')+'.hdr')
_g=n.new('ShaderNodeGamma');_g.inputs[1].default_value=float(E.get('GAM','1.7'));_h=n.new('ShaderNodeHueSaturation');_h.inputs['Saturation'].default_value=float(E.get('SAT','1.35'));_t.links.new(_e.outputs[0],_g.inputs[0]);_t.links.new(_g.outputs[0],_h.inputs['Color']);_t.links.new(_h.outputs[0],n['BG'].inputs[0])
if E.get('MB','1')=='1':S.render.use_motion_blur=False
S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='8'
def go(t,p):
    a=time.time();setup(t);C.seed=int(t*24);S.render.filepath=p;bpy.ops.render.render(write_still=True);print('T',t,round(time.time()-a,1),flush=True)
if 'TS' in E:
    for t in E['TS'].split(','):go(float(t),f"{H}/{E.get('OUT','k')}_{float(t):05.1f}.png")
else:
    i0,i1,st=map(int,E['FR'].split(','));os.makedirs(H+'/fr',exist_ok=True)
    for i in range(i0,i1,st):
        p=f'{H}/fr/{i:04d}.png'
        if not os.path.exists(p):go(i/24,p[:-4]+'_tmp.png');os.replace(p[:-4]+'_tmp.png',p)
