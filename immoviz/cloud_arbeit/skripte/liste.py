import sys
import bpy
for key in sys.argv[1:]:
    p = f"immoviz/assets/modelle/{key}/modell.blend"
    with bpy.data.libraries.load(p, link=False) as (src, dst):
        dst.objects = list(src.objects)
    print("==", key)
    for ob in dst.objects:
        if ob is None: continue
        print("  ", ob.name, ob.type, ob.data.name if ob.data else "", [m.type for m in ob.modifiers], ob.instance_type, ob.instance_collection.name if ob.instance_collection else "", tuple(round(x,2) for x in ob.dimensions), ob.parent.name if ob.parent else "")
