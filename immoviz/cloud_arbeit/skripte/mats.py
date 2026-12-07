import sys; sys.path.insert(0,'immoviz')
import bpy
from lib.assets import modelle as M
for k in sys.argv[1:]:
    t=M.vorlage(bpy,k); print(k, sorted({m.name for me,_ in t for m in me.materials if m}), "STOFF:", [m.name for me,_ in t for m in me.materials if m and M.STOFF.search(m.name)])
