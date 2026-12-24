import bpy,sys,os,math,time,importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from mathutils import Vector
import numpy as np
from scipy.interpolate import CubicSpline
H=os.path.dirname(os.path.abspath(__file__));N=sys.argv[1];M=importlib.import_module(N);G=M.CFG;E=os.environ
bpy.ops.wm.open_mainfile(filepath=f'{H}/{N}.blend');S=bpy.context.scene;D=bpy.data
K=np.array(M.K);P=CubicSpline(K[:,0],K[:,1:],bc_type='clamped')
def setup(t):
    v=M.fix(t,P(t)) if hasattr(M,'fix') else P(t);c=S.camera;c.location=v[:3];q=(Vector(v[3:6])-Vector(v[:3])).to_track_quat('-Z','Y').to_euler();c.rotation_euler=q;c.data.lens=float(v[6]);M.anim(D,t)
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.samples=int(E.get('SPP','6'));C.use_adaptive_sampling=True;C.adaptive_threshold=float(E.get('TH','.08'));C.use_denoising=E.get('DN','1')=='1';C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL'
C.max_bounces=7;C.diffuse_bounces=3;C.glossy_bounces=4;C.transparent_max_bounces=16;C.transmission_bounces=4;C.sample_clamp_indirect=4;C.sample_clamp_direct=20;C.caustics_reflective=False;C.caustics_refractive=False;C.use_light_tree=E.get('TREE','1')=='1';C.denoising_quality='BALANCED'
w=int(E.get('W','360'));S.render.resolution_x=w;S.render.resolution_y=w*16//9;S.render.resolution_percentage=100;S.render.use_persistent_data=True
if 'THR' in E:S.render.threads_mode='FIXED';S.render.threads=int(E['THR'])
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - '+G.get('look','Medium High Contrast');S.view_settings.exposure=float(E.get('EXP',G['exp']))
n=S.world.node_tree.nodes;n['BG'].inputs[1].default_value=float(E.get('SKY',G['sky']));n['skyrot'].inputs['Rotation'].default_value=(0,0,math.radians(float(E.get('ROT',G['rot']))));n['gam'].inputs[1].default_value=float(E.get('GAM',G['gam']));n['hs'].inputs['Saturation'].default_value=float(E.get('SAT',G['sat']))
S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='8'
def go(t,p):
    a=time.time();C.seed=int(t*24);setup(t);S.render.filepath=p;bpy.ops.render.render(write_still=True);print('T',round(t,2),round(time.time()-a,1),flush=True)
if 'TS' in E:
    os.makedirs(f'{H}/k_{N}',exist_ok=True)
    for t in E['TS'].split(','):go(float(t),f"{H}/k_{N}/{float(t):05.1f}.png")
else:
    os.makedirs(f'{H}/fr_{N}',exist_ok=True)
    for i in range(int(E.get('OFF','0')),M.LAST+1,int(E.get('STEP','1'))):
        p=f'{H}/fr_{N}/{i:04d}.png'
        if not os.path.exists(p):go(i/24,p[:-4]+'_tmp.png');os.replace(p[:-4]+'_tmp.png',p)
