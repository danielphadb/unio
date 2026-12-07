import sys; sys.path.insert(0,'immoviz')
import bpy
from lib.assets import modelle as M
for k in ["strauch_trog","strauch_klein"]:
    t=M.vorlage(bpy,k); print(k, len(t), [round(x,2) for x in t[0][1]], sum(len(me.vertices) for me,_ in t), [m.name for me,_ in t for m in me.materials])
