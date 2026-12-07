import sys, json
sys.path.insert(0, 'immoviz')
import bpy
from lib.assets import modelle as M
out = {}
for key in M.tabelle():
    try:
        t = M.vorlage(bpy, key)
        mats = sorted({m.name for me, _ in t for m in me.materials if m})
        out[key] = {"teile": len(t), "masse": [round(x, 2) for x in t[0][1]], "verts": sum(len(me.vertices) for me, _ in t), "mats": mats[:8]}
    except Exception as ex:
        out[key] = {"fehler": str(ex)[:200]}
[print(k, v) for k, v in out.items()]
