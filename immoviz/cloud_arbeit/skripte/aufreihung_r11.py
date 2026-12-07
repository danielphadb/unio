import sys, math
sys.path.insert(0, 'immoviz')
import bpy
from lib.assets import modelle as M
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
coll = bpy.data.collections.new("Test"); sc.collection.children.link(coll)
keys = ["lounge_designer","couchtisch_rund","beistelltisch","zimmerpflanze","zimmerpflanze_klein","pflanzkasten","feuerschale","kissen","whirlpool","grill_einbau","barhocker","stehleuchte_bogen"]
x = 0.0
for k in keys:
    t = M.vorlage(bpy, k)
    W, D, H = t[0][1]
    s = 1.0
    M.platzieren(bpy, coll, k, "t", "innenraum", (x + W * s / 2, 0), (0, -1), (W * s, None, None), 0.0, "test")
    x += W * s + 0.4
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); coll.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = x + 0.8
cam.location = (x / 2, -12, 4.2); cam.rotation_euler = (math.radians(75), 0, 0)
sc.camera = cam
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); coll.objects.link(sun); sun.rotation_euler = (0.8, 0.2, 0.3)
sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.device='CPU'; w=bpy.data.worlds.new('w'); sc.world=w; w.color=(0.6,0.6,0.6)
sc.render.resolution_x, sc.render.resolution_y = 2400, 520
sc.render.filepath = '/tmp/claude-0/noma_r11/aufreihung_r11.png'
bpy.ops.render.render(write_still=True)
print("keys", keys)
