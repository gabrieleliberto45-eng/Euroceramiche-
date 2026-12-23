import bpy,sys
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]+'.blend');cam=bpy.context.scene.camera
big=[m for m in bpy.data.meshes if len(m.polygons)>300000]
for m in sorted(big,key=lambda m:-len(m.polygons)):
    us=[o for o in bpy.data.objects if o.data==m]
    print(sys.argv[1],round(len(m.polygons)/1e6,2),m.name,m.materials[0].name if m.materials else '',[tuple(round(x) for x in o.matrix_world.translation) for o in us][:9])
print(sys.argv[1],'tot',round(sum(len(m.polygons) for m in bpy.data.meshes)/1e6,2))
