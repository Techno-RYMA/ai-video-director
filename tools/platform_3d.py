"""Optional cut rehearsal. Run in a new directory with blender -b -P /path/to/platform_3d.py."""
import bpy
from pathlib import Path
from mathutils import Vector

if not bpy.app.background or Path("angles").exists():
    raise RuntimeError("Use background mode in a fresh directory")
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 1
scene.cycles.use_denoising = False
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_end = 288
scene.view_settings.view_transform = 'Standard'
scene.world = bpy.data.worlds.new("Blue hour")
scene.world.color = (.003,.012,.021)

def shape(position, scale, color, sphere=False):
    if sphere:
        bpy.ops.mesh.primitive_uv_sphere_add(location=position)
    else:
        bpy.ops.mesh.primitive_cube_add(location=position)
    ob=bpy.context.object
    ob.scale=scale
    mat=bpy.data.materials.new("Surface")
    mat.use_nodes=True
    nodes=mat.node_tree.nodes
    shader=nodes.new("ShaderNodeEmission")
    shader.inputs[0].default_value=(*color,1)
    mat.node_tree.links.new(shader.outputs[0],nodes.get("Material Output").inputs[0])
    ob.data.materials.append(mat)
    return ob

red=(.74,.046,.014)
gold=(1,.47,.08)
navy=(.025,.08,.1)
shape((0,8,-.1),(1.5,18,.1),navy)
for x in [-2,-3.4]:
    shape((x,8,-.12),(.035,18,.045),(.13,.3,.33))
for y in range(0,23,3):
    shape((1.24,y,1.6),(.07,.07,1.6),(.11,.16,.18))
    shape((1.24,y,2.7),(.15,.15,.09),gold)
shape((0,0,.81),(.23,.18,.72),red)
shape((0,0,1.65),(.14,.14,.17),(.76,.42,.26),True)
shape((0,0,1.81),(.21,.16,.05),(.013,.018,.021))
shape((-.13,.25,1.19),(.1,.31,.08),red)
shape((-.13,.51,.97),(.086,.086,.14),gold)
shape((-2.7,23,1),(.24,.24,.24),gold,True)
bpy.ops.object.camera_add()
cam=bpy.context.object
scene.camera=cam
for frame,position,target,lens in [
    (1,(-2.4,-3.4,1.48),(-.7,.6,1.35),42),
    (96,(-2.1,-3,1.48),(-.7,.6,1.35),42),
    (97,(-1.2,.25,1.1),(-.13,.51,.99),55),
    (168,(-1,.25,1.1),(-.13,.51,.99),55),
    (169,(-1.45,-.63,1.62),(-.08,.14,1.64),54),
    (288,(-1.2,-.53,1.62),(-.08,.14,1.64),54)]:
    cam.location=position
    cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
    cam.data.lens=lens
    cam.keyframe_insert("location",frame=frame)
    cam.keyframe_insert("rotation_euler",frame=frame)
    cam.data.keyframe_insert("lens",frame=frame)
Path("angles").mkdir()
for frame in [1,96,97,168,169,288]:
    scene.frame_set(frame)
    scene.render.filepath=str(Path(f"angles/{frame:03d}.png").resolve())
    bpy.ops.render.render(write_still=True)
scene.frame_set(1)
scene.render.filepath="//frames/"
bpy.ops.wm.save_as_mainfile(filepath=str(Path("angles/platform.blend").resolve()))
