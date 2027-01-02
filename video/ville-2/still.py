# still.py <list.json> [scale] [spp] : web stills. entries {n,s,t,p,q,l,w,h,exp?,lines?}
import bpy,sys,os,json,math,importlib,time
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from mathutils import Vector
L=json.load(open(sys.argv[1]));sc=float(sys.argv[2]);spp=int(sys.argv[3]);only=sys.argv[4:] ;cur=None
def look(m):
    n=m.node_tree.nodes
for e in L:
    if only and e['n'] not in only:continue
    if cur!=e['s']:
        cur=e['s'];v=cur=='villa';bpy.ops.wm.open_mainfile(filepath=f'{H}/../villa/villa.blend' if v else f'{H}/{cur}.blend');S=bpy.context.scene;D=bpy.data;C=S.cycles;S.render.engine='CYCLES';C.device='CPU'
        C.samples=spp;C.use_adaptive_sampling=True;C.adaptive_threshold=.03;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.max_bounces=8;C.diffuse_bounces=4;C.glossy_bounces=4;C.transparent_max_bounces=16;C.transmission_bounces=4;C.sample_clamp_indirect=4;C.sample_clamp_direct=20;C.caustics_reflective=C.caustics_refractive=False;C.use_light_tree=True;S.render.use_persistent_data=True;S.view_settings.view_transform='AgX'
        if not v:
            M=importlib.import_module(cur);G=M.CFG;S.view_settings.look='AgX - '+G.get('look','Medium High Contrast');S.view_settings.exposure=G['exp'];n=S.world.node_tree.nodes;n['BG'].inputs[1].default_value=G['sky'];n['skyrot'].inputs['Rotation'].default_value=(0,0,math.radians(G['rot']));n['gam'].inputs[1].default_value=G['gam'];n['hs'].inputs['Saturation'].default_value=G['sat']
        ex=S.view_settings.exposure
    if cur!='villa':M.anim(D,e['t'])
    c=S.camera;c.animation_data_clear();c.location=e['p'];c.rotation_euler=(Vector(e['q'])-Vector(e['p'])).to_track_quat('-Z','Y').to_euler();c.data.sensor_fit='VERTICAL';c.data.sensor_height=36;c.data.lens=e['l'];S.view_settings.exposure=ex+e.get('exp',0)
    S.render.resolution_x=int(e['w']*sc);S.render.resolution_y=int(e['h']*sc);S.render.resolution_percentage=100;S.render.image_settings.file_format='PNG';S.render.filepath=f"{H}/../web/r/{e['n']}.png";a=time.time();bpy.ops.render.render(write_still=True);print('R',e['n'],round(time.time()-a,1),flush=True)
    if e.get('lines'):
        vl=S.view_layers[0];o=(C.samples,C.use_denoising,S.view_settings.view_transform,S.view_settings.look,S.view_settings.exposure);C.samples=24;C.use_denoising=False;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.view_settings.exposure=0
        for k in('nor','dep'):
            m=D.materials.new(k);m.use_nodes=True;n=m.node_tree;n.nodes.clear();em=n.nodes.new('ShaderNodeEmission');ou=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(em.outputs[0],ou.inputs[0])
            if k=='nor':
                g=n.nodes.new('ShaderNodeNewGeometry');a=n.nodes.new('ShaderNodeVectorMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=(.5,)*3;a.inputs[2].default_value=(.5,)*3;n.links.new(g.outputs['Normal'],a.inputs[0]);n.links.new(a.outputs[0],em.inputs[0])
            else:
                g=n.nodes.new('ShaderNodeCameraData');a=n.nodes.new('ShaderNodeMath');a.operation='DIVIDE';a.inputs[1].default_value=25;n.links.new(g.outputs['View Z Depth'],a.inputs[0]);n.links.new(a.outputs[0],em.inputs[0])
            vl.material_override=m;S.render.image_settings.color_depth='16';S.render.filepath=f"{H}/../web/r/{e['n']}_{k}.png";bpy.ops.render.render(write_still=True)
        vl.material_override=None;S.render.image_settings.color_depth='8';C.samples,C.use_denoising,S.view_settings.view_transform,S.view_settings.look,S.view_settings.exposure=o
