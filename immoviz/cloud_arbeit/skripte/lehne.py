import sys
sys.path.insert(0, 'immoviz')
import bpy, numpy as np
from lib.assets import modelle as M
for k in ["k_soren","k_reni","k_albenga"]:
    t = M.vorlage(bpy, k)
    co = np.concatenate([np.array([v.co[:] for v in me.vertices]) for me, _ in t])
    H = co[:, 2].max()
    hoch = co[co[:, 2] > 0.6 * H]
    print(k, "Lehne/oben mittleres y:", round(float(hoch[:, 1].mean()), 3), "(positiv = hinten, also Front -Y richtig)")
