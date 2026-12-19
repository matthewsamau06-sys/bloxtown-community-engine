"""Run inside Blender 4.2+ to create a simple animated block-character scene."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
out=Path(args[0] if args else 'output').resolve(); out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
s.render.engine='BLENDER_EEVEE_NEXT'; s.render.resolution_x=540; s.render.resolution_y=960; s.render.resolution_percentage=100; s.render.fps=24; s.frame_end=120

def box(name,loc,size,color,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=size
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); o.data.materials.append(m)
    if parent: o.parent=parent
    return o
box('Ground',(0,0,-.15),(24,24,.3),(.32,.48,.28))
box('Path',(0,0,.01),(4,24,.04),(.55,.53,.48))
for i in range(4):
    for side in [-1,1]:
        x=side*5; y=i*4-6
        box('House',(x,y,1.5),(3,3,3),(.65,.43,.28)); box('Roof',(x,y,3.1),(3.3,3.3,.3),(.22,.27,.36))
        box('Door',(x-side*1.51,y,.9),(.05,.8,1.8),(.22,.15,.1))
root=bpy.data.objects.new('Traveler',None); s.collection.objects.link(root)
skin=(.82,.59,.4); shirt=(.18,.48,.42); pants=(.18,.22,.32)
box('Torso',(0,0,1.65),(.85,.45,.85),shirt,root); box('Head',(0,0,2.38),(.68,.65,.68),skin,root)
for x in [-.16,.16]: box('Eye',(x,-.331,2.43),(.07,.025,.08),(.03,.03,.03),root)
box('Mouth',(0,-.332,2.23),(.19,.025,.04),(.15,.06,.04),root)
limbs=[]
for side in [-1,1]:
    for kind,x,z,length,col in [('Arm',side*.58,2.02,.82,skin),('Leg',side*.23,1.22,1.15,pants)]:
        pivot=bpy.data.objects.new(kind+str(side),None); s.collection.objects.link(pivot); pivot.parent=root; pivot.location=(x,0,z)
        box(kind,(0,0,-length/2),(.32,.36,length),col,pivot); limbs.append((pivot,side*(1 if kind=='Arm' else -1)))
for f in range(1,121):
    root.location=(0,3-6*(f-1)/119,0); root.keyframe_insert(data_path='location',frame=f)
    for pivot,sign in limbs:
        pivot.rotation_euler.x=sign*.48*math.sin((f-1)*math.tau/24); pivot.keyframe_insert(data_path='rotation_euler',frame=f)
bpy.ops.object.camera_add(location=(7,-10,5)); cam=bpy.context.object; s.camera=cam; cam.data.lens=38; cam.rotation_euler=(Vector((0,0,1.2))-cam.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.light_add(type='SUN',location=(0,0,8)); bpy.context.object.rotation_euler=(.45,-.55,-.4); bpy.context.object.data.energy=2.5
s.world=bpy.data.worlds.new('Sky'); s.world.use_nodes=True; s.world.node_tree.nodes['Background'].inputs[0].default_value=(.55,.7,.9,1); s.world.node_tree.nodes['Background'].inputs[1].default_value=.45
s.frame_set(1); s.render.image_settings.file_format='PNG'; s.render.filepath=str(out/'frame_'); bpy.ops.wm.save_as_mainfile(filepath=str(out/'community_demo.blend'))
if '--render' in args: bpy.ops.render.render(animation=True)
