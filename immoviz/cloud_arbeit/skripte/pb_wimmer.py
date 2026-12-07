import sys, os
from pathlib import Path
sys.path.insert(0, 'immoviz')
os.environ["IMMOVIZ_PLANBELEG"] = "warnen"
import bpy
from lib import build as B, planbeleg as PB
pd = Path('immoviz/projects/wimmergasse-20')
cfg, ctx = B.load_project(pd)
scene = B.build_scene(cfg, ctx)
for cam in ["ecke"]:
    B.setup_camera(scene, cfg, cam)
    r = PB.pruefen(scene, cfg, cam, None, raster=(96, 64))
    for z in r["sichtbar"][:12]:
        print("  ", z["objekt"], z["anteil_prozent"], z["herkunft"], z.get("gruppe", ""))
