import bpy,sys,os,numpy as np,time,json
O='/tmp/claude-0/s/937815556084/scratchpad/ld/out/';bpy.ops.wm.open_mainfile(filepath=O+'casa.blend');S=bpy.context.scene;D=bpy.data
what=sys.argv[1:]
S.cycles.use_denoising=False
bk=S.render.bake;bk.use_pass_direct=True;bk.use_pass_indirect=True;bk.use_pass_color=False;bk.margin=3;bk.margin_type='EXTEND'
def sel(o):
    bpy.ops.object.select_all(action='DESELECT');o.hide_set(False);o.select_set(True);bpy.context.view_layer.objects.active=o
for w in what:
    t=time.time()
    if w=='fu':
        S.cycles.samples=160
        for o in [o for o in D.objects if o.name.startswith('fu_')]:
            sel(o);me=o.data
            for n in [a.name for a in me.color_attributes]:me.color_attributes.remove(me.color_attributes[n])
            c=me.color_attributes.new('luce','FLOAT_COLOR','CORNER');me.color_attributes.active_color=c
            bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},target='VERTEX_COLORS')
            a=np.zeros(len(me.loops)*4,'f');me.color_attributes['luce'].data.foreach_get('color',a);np.save(O+o.name+'.npy',a.reshape(-1,4)[:,:3]);print(o.name,a.mean(),round(time.time()-t),flush=True)
    else:
        S.cycles.samples=int(os.environ.get('SPP','144'));o=D.objects['ar_'+w];sel(o);N=2048
        im=D.images.new('lm',N,N,float_buffer=True,alpha=True);im.colorspace_settings.name='Non-Color'
        for m in o.data.materials:
            n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
        o.data.uv_layers['LM'].active=True;o.data.uv_layers.active=o.data.uv_layers['LM']
        # la texture della piastrella deve continuare a usare la mappa metrica
        for m in o.data.materials:
            for x in list(m.node_tree.nodes):
                if x.type=='TEX_IMAGE' and x.image is not im:
                    u=m.node_tree.nodes.new('ShaderNodeUVMap');u.uv_map='UVMap';m.node_tree.links.new(u.outputs[0],x.inputs[0])
        bpy.ops.object.bake(type='DIFFUSE',pass_filter={'DIRECT','INDIRECT'},uv_layer='LM')
        a=np.zeros(N*N*4,'f');im.pixels.foreach_get(a);np.save(O+'lm_'+w+'.npy',a.reshape(N,N,4)[::-1]);print('lm',w,round(time.time()-t),flush=True)
