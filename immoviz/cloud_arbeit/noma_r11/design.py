# Runde 11b: High-End-Kuechen mit Steinplatte und Designermoebel in Top 24, 25, 26-2, 23-2 (wohnungen.yaml)
import re
F = lambda v: (f"{v:.3f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v))
L = lambda xs: "[" + ", ".join(F(float(x)) for x in xs) + "]"
QD = "Ausstattung Runde 11b (Nutzer 24.11.2026: High-End-Kueche mit Steinplatte, Designermoebel), Lage nach {s}"
def eb(r, z, mat, q): return f"      - {{rect: {L(r)}, z: {L(z)}, mat: {mat}, quelle: \"{q}\"}}"
def mo(q, **k):
    p = []
    for key in ["modell", "px", "c_px", "d", "front", "skalierung", "h", "anlegen", "haengend", "farbe"]:
        if key in k:
            v = k[key]
            v = L(v) if isinstance(v, (list, tuple)) else ("true" if v is True else (f"\"{v}\"" if isinstance(v, str) and v.startswith("#") else F(v)))
            p.append(f"{key}: {v}")
    if "stuehle" in k:
        p.append("stuehle: {" + ", ".join(f"{a}: " + (f"\"{b}\"" if isinstance(b, str) and b.startswith("#") else F(b)) for a, b in k["stuehle"].items()) + "}")
    return "      - {" + ", ".join(p) + f", quelle: \"{q}\"}}"

def insel(x0, x1, y0, y1, front, stein, sitz, wasserfall, q, kochfeld=True):
    """Kochinsel/Block: Sockel schwarz zurueckgesetzt, Fronten, Steinplatte 6 cm mit Ueberstand auf der Sitzseite,
    Wasserfall-Wange aus Stein am freien Ende. sitz/wasserfall: '+x' '-x' '+y' '-y'."""
    out = []
    bx0, bx1, by0, by1 = x0, x1, y0, y1
    t = 0.05
    wx = {"+x": (x1 - t, x1, y0, y1), "-x": (x0, x0 + t, y0, y1), "+y": (x0, x1, y1 - t, y1), "-y": (x0, x1, y0, y0 + t)}
    if wasserfall:
        a = wx[wasserfall]
        out.append(eb([a[0], a[2], a[1], a[3]], [0, 0.94], stein, q + " (Wasserfall-Wange Stein)"))
        if wasserfall == "+x": bx1 -= t
        if wasserfall == "-x": bx0 += t
        if wasserfall == "+y": by1 -= t
        if wasserfall == "-y": by0 += t
    out.append(eb([bx0, by0, bx1, by1], [0.08, 0.88], front, q + " (Fronten grifflos)"))
    out.append(eb([bx0 + 0.06, by0 + 0.06, bx1 - 0.06, by1 - 0.06], [0, 0.08], "schwarz", q + " (Sockel zurueckgesetzt)"))
    tx0, tx1, ty0, ty1 = x0, x1, y0, y1
    if sitz == "-y": ty0 -= 0.28
    if sitz == "+y": ty1 += 0.28
    if sitz == "-x": tx0 -= 0.28
    if sitz == "+x": tx1 += 0.28
    out.append(eb([tx0, ty0, tx1, ty1], [0.88, 0.94], stein, q + " (Steinplatte 6 cm)"))
    if kochfeld:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        lx, ly = (0.40, 0.29) if (x1 - x0) < (y1 - y0) else (0.29, 0.40)
        out.append(eb([cx - lx, cy - ly, cx + lx, cy + ly], [0.94, 0.945], "kochfeld", q + " (Kochfeld flaechenbuendig)"))
    return out

def zeile(x0, x1, y0, y1, wand, front, stein, q, hoch=None, regal=None):
    """Kuechenzeile an der Wand: Sockel, Fronten, Steinplatte, Steinrueckwand bis 1,55, Hochschrank, Wandboard."""
    out = [eb([x0, y0, x1, y1], [0.08, 0.88], front, q + " (Fronten grifflos)"),
           eb([x0 + (0.06 if wand != "-x" else 0), y0 + (0.06 if wand != "-y" else 0), x1 - (0.06 if wand != "+x" else 0), y1 - (0.06 if wand != "+y" else 0)], [0, 0.08], "schwarz", q + " (Sockel)"),
           eb([x0, y0, x1, y1], [0.88, 0.92], stein, q + " (Steinplatte 4 cm)")]
    r = {"-x": (x0, x0 + 0.02, y0, y1), "+x": (x1 - 0.02, x1, y0, y1), "-y": (x0, x1, y0, y0 + 0.02), "+y": (x0, x1, y1 - 0.02, y1)}[wand]
    out.append(eb([r[0], r[2], r[1], r[3]], [0.92, 1.55], stein, q + " (Rueckwand Stein)"))
    if hoch:
        out.append(eb(hoch, [0, 2.30], front, q + " (Hochschrank mit Backofen und Kuehlschrank)"))
    if regal:
        out.append(eb(regal, [1.80, 1.84], "t34_eiche", q + " (Wandboard Eiche)"))
    return out

S12, S13 = "EIN S. 12", "EIN S. 13"
D = {}
# ------------------------------------------------ Top 24: Block an der Trennwand, Zeile in der Nische
q = QD.format(s=S12)
D["top24"] = (["    einbauten:"]
  + insel(10.34, 12.04, -11.47, -10.48, "front_raeuchereiche", "stein_calacatta", "-y", "+x", q)
  + zeile(10.77, 12.67, -9.47, -8.87, "+y", "front_raeuchereiche", "stein_calacatta", q, regal=[10.85, -9.12, 12.60, -8.89])
  + [eb([10.34, -9.69, 10.77, -9.00], [0, 2.52], "innen_wand", f"{S12} (Schacht MR-Lue, DD 0,20/0,33)"),
     eb([15.10, -10.40, 15.14, -9.50], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Zimmer 80/200)"),
     eb([12.84, -9.45, 13.74, -9.41], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Vorraum)"),
     eb([10.90, -14.30, 13.30, -12.30], [0.002, 0.012], "teppich_wolle", q + " (Teppich Wolle)")]
  + ["    moebel:",
     mo(q, modell="sideboard", px=[14.68, -14.64, 15.08, -12.64], front="-x", skalierung="frei", h=0.50, anlegen=True),
     mo(q, modell="sofa_cloud", px=[10.34, -14.48, 11.37, -12.21], front="+x", anlegen=True, farbe="#D9D2C5"),
     mo(q, modell="couchtisch_rund", c_px=[11.85, -13.35], d=0.85, h=0.38, skalierung="frei"),
     mo(q, modell="lounge_designer", px=[12.45, -14.40, 13.64, -13.39], front="-x"),
     mo(q, modell="stehleuchte_bogen", c_px=[10.62, -11.95], d=0.35, skalierung="hoehe", h=1.60),
     mo(q, modell="zimmerpflanze", c_px=[14.75, -12.30], d=0.55, skalierung="hoehe", h=1.35, ),
     mo(q, modell="esstisch_aussen", px=[13.28, -11.54, 15.07, -10.75], front="-y", skalierung="frei", h=0.75)]
  + [mo(q, modell="stuhl_boucle", c_px=[x, y], front=f, skalierung="hoehe", h=0.78, farbe="#E9E1D6") for y, f in ((-10.55, "-y"), (-11.74, "+y")) for x in (14.78, 14.17, 13.58)]
  + [mo(q, modell="barhocker", c_px=[x, -11.95], front="+y", skalierung="hoehe", h=0.76) for x in (10.80, 11.45)]
  + [mo(q, modell="pendelleuchte", c_px=[14.18, -11.15], d=0.43, h=0.95, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[10.85, -10.98], d=0.32, h=0.80, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[11.55, -10.98], d=0.32, h=0.80, haengend=True)])
# ------------------------------------------------ Top 25: Zeile an der Zimmerwand, Tresen
q = QD.format(s=S12)
D["top25"] = (["    einbauten:"]
  + zeile(4.53, 5.13, -14.20, -11.20, "-x", "front_creme", "stein_travertin", q, hoch=[4.53, -11.20, 5.13, -10.60], regal=[4.55, -13.90, 4.85, -11.40])
  + [eb([4.53, -14.646, 5.13, -14.20], [0.08, 0.88], "front_creme", q + " (Fronten)"), eb([4.53, -14.646, 5.13, -14.20], [0.88, 0.92], "stein_travertin", q + " (Steinplatte)")]
  + insel(5.13, 6.54, -11.30, -10.60, "front_creme", "stein_travertin", "+y", "+x", q, kochfeld=False)
  + [eb([7.75, -11.33, 10.09, -10.93], [0, 2.30], "front_creme", f"{S12} (Einbauschrank vor dem Lift, IW03)"),
     eb([4.37, -10.40, 4.41, -9.57], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Zimmer)"),
     eb([6.30, -9.45, 7.20, -9.41], [0, 2.10], "tuer_eiche", f"{S12} (Wohnungstuer)"),
     eb([4.80, -13.30, 5.10, -12.70], [0.92, 0.925], "kochfeld", q + " (Kochfeld flaechenbuendig)"),
     eb([7.60, -14.30, 9.00, -11.90], [0.002, 0.012], "teppich_wolle", q + " (Teppich Wolle)")]
  + ["    moebel:",
     mo(q, modell="sofa_cloud", px=[9.07, -14.24, 10.09, -11.96], front="-x", anlegen=True, farbe="#CDBFAE"),
     mo(q, modell="couchtisch_rund", c_px=[8.30, -13.10], d=0.85, h=0.38, skalierung="frei"),
     mo(q, modell="stehleuchte_bogen", c_px=[9.65, -11.70], d=0.35, skalierung="hoehe", h=1.60),
     mo(q, modell="zimmerpflanze", c_px=[9.70, -14.35], d=0.50, skalierung="hoehe", h=1.30),
     mo(q, modell="esstisch_aussen", px=[6.19, -14.18, 6.98, -12.38], front="-x", skalierung="frei", h=0.75)]
  + [mo(q, modell="stuhl_samt", c_px=[x, y], front=f, skalierung="hoehe", h=0.75, farbe="#7A5A44") for x, f in ((7.12, "-x"), (6.05, "+x")) for y in (-12.69, -13.28, -13.88)]
  + [mo(q, modell="barhocker", c_px=[x, -10.20], front="-y", skalierung="hoehe", h=0.76) for x in (5.55, 6.15)]
  + [mo(q, modell="pendelleuchte", c_px=[6.585, -13.28], d=0.43, h=0.95, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[5.55, -10.95], d=0.30, h=0.80, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[6.15, -10.95], d=0.30, h=0.80, haengend=True)])
# ------------------------------------------------ Penthaus 26-2
q = QD.format(s=S13)
D["top26_2"] = (["    einbauten:"]
  + zeile(0.52, 1.12, -10.91, -8.58, "-x", "front_raeuchereiche", "stein_calacatta", q, hoch=[0.52, -8.58, 1.12, -7.98], regal=[0.54, -10.60, 0.84, -8.80])
  + insel(2.07, 3.09, -10.03, -8.23, "front_raeuchereiche", "stein_calacatta", "-y", "+y", q)
  + [eb([7.75, -8.20, 7.79, -7.29], [0, 2.0], "tuer_eiche", f"{S13} (Tuer zum Gang)"),
     eb([1.96, -7.20, 2.76, -7.16], [0, 2.0], "tuer_eiche", f"{S13} (Tuer Bad/WC)"),
     eb([4.30, -10.05, 6.80, -7.75], [0.002, 0.012], "teppich_wolle", q + " (Teppich Wolle)")]
  + ["    moebel:",
     mo(q, modell="esstisch_rund", c_px=[3.51, -11.33], d=1.20, h=0.75, skalierung="frei", stuehle={"modell": "stuhl_boucle", "anzahl": 6, "radius": 0.80, "h": 0.78, "start_grad": 30, "farbe": "#E9E1D6"}),
     mo(q, modell="pendelleuchte", c_px=[3.51, -11.33], d=0.43, h=0.95, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[2.58, -8.75], d=0.32, h=0.85, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[2.58, -9.55], d=0.32, h=0.85, haengend=True),
     mo(q, modell="sofa_cloud", px=[4.29, -10.13, 6.69, -9.25], front="+y", farbe="#E7DFD1"),
     mo(q, modell="couchtisch_rund", c_px=[5.55, -8.83], d=0.80, h=0.38, skalierung="frei"),
     mo(q, modell="lounge_designer", px=[5.05, -8.46, 6.06, -7.27], front="-y"),
     mo(q, modell="stehleuchte_bogen", c_px=[6.95, -9.95], d=0.35, skalierung="hoehe", h=1.60),
     mo(q, modell="zimmerpflanze", c_px=[1.48, -7.62], d=0.55, skalierung="hoehe", h=1.40)]
  + [mo(q, modell="barhocker", c_px=[x, -10.52], front="+y", skalierung="hoehe", h=0.76) for x in (2.32, 2.86)])
# ------------------------------------------------ Penthaus 23-2
D["top23_2"] = (["    einbauten:"]
  + zeile(18.04, 18.64, -10.94, -8.54, "+x", "front_anthrazit", "stein_calacatta", q, hoch=[18.04, -8.54, 18.64, -7.94], regal=[18.32, -10.60, 18.62, -8.80])
  + insel(16.13, 17.14, -10.11, -8.32, "front_anthrazit", "stein_calacatta", "-y", "+y", q)
  + [eb([10.33, -12.07, 10.76, -7.94], [0, 2.40], "front_anthrazit", f"{S13} (Einbauschraenke 0,43 tief an der Trennwand, Schacht MR-Lue)"),
     eb([15.92, -7.20, 16.73, -7.16], [0, 2.0], "tuer_eiche", f"{S13} (Tuer Zimmer)"),
     eb([11.30, -10.50, 13.95, -7.80], [0.002, 0.012], "teppich_wolle", q + " (Teppich Wolle)")]
  + ["    moebel:",
     mo(q, modell="esstisch_aussen", px=[14.69, -10.13, 15.48, -8.32], front="-x", skalierung="frei", h=0.75)]
  + [mo(q, modell="stuhl_boucle", c_px=[x, y], front=f, skalierung="hoehe", h=0.78, farbe="#E9E1D6") for x, f in ((15.62, "-x"), (14.55, "+x")) for y in (-8.61, -9.21, -9.81)]
  + [mo(q, modell="pendelleuchte", c_px=[15.085, -9.225], d=0.43, h=0.95, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[16.635, -8.85], d=0.32, h=0.85, haengend=True),
     mo(q, modell="pendelleuchte", c_px=[16.635, -9.65], d=0.32, h=0.85, haengend=True),
     mo(q, modell="sofa_cloud", px=[11.58, -10.58, 13.84, -9.66], front="+y", farbe="#D8CFC2"),
     mo(q, modell="couchtisch_rund", c_px=[12.60, -9.20], d=0.80, h=0.38, skalierung="frei"),
     mo(q, modell="lounge_designer", px=[12.10, -8.81, 13.11, -7.62], front="-y"),
     mo(q, modell="stehleuchte_bogen", c_px=[11.05, -10.45], d=0.35, skalierung="hoehe", h=1.60),
     mo(q, modell="zimmerpflanze", c_px=[11.05, -7.58], d=0.55, skalierung="hoehe", h=1.40)]
  + [mo(q, modell="barhocker", c_px=[x, -10.60], front="+y", skalierung="hoehe", h=0.76) for x in (16.33, 16.95)])

f = '/home/user/unio-immoviz/immoviz/projects/noma-shg13/wohnungen.yaml'
t = open(f).read().split('\n')
for name, new in D.items():
    s = next(i for i, l in enumerate(t) if re.match(rf"^  {name}:( |$)", l))
    e = next(i for i in range(s + 1, len(t)) if re.match(r"^  [a-z0-9_]+:", t[i]) or t[i].startswith("  # "))
    a = next(i for i in range(s, e) if t[i] == "    einbauten:")
    b = next(i for i in range(a + 1, e) if re.match(r"^    (leuchten|material_ersatz):", t[i]))
    t = t[:a] + new + t[b:]
# Materialien
m = next(i for i, l in enumerate(t) if l.startswith("materialien:"))
t.insert(m + 1, "\n".join([
 "  # Runde 11b (Nutzer 24.11.2026): High-End-Kuechen und Designermoebel Dachgeschoss [ANN Staging-Farbwerte]",
 "  stein_calacatta: {farbe: \"#ECE8E2\", rauh: 0.12, quelle: \"Ausstattung Runde 11b, Naturstein hell geadert (Calacatta-Typ)\"}",
 "  stein_travertin: {farbe: \"#D9CBB4\", rauh: 0.3, quelle: \"Ausstattung Runde 11b, Travertin geschliffen\"}",
 "  front_raeuchereiche: {farbe: \"#4E3F33\", art: eiche, quelle: \"Ausstattung Runde 11b, Fronten Raeuchereiche grifflos\"}",
 "  front_anthrazit: {farbe: \"#2E2D2B\", rauh: 0.45, quelle: \"Ausstattung Runde 11b, Fronten anthrazit matt grifflos\"}",
 "  front_creme: {farbe: \"#D8CFC2\", rauh: 0.5, quelle: \"Ausstattung Runde 11b, Fronten creme matt grifflos\"}",
 "  kochfeld: {farbe: \"#0E0E0E\", rauh: 0.05, quelle: \"Ausstattung Runde 11b, Induktion Glaskeramik schwarz\"}",
 "  teppich_wolle: {farbe: \"#CFC5B6\", rauh: 0.95, quelle: \"Ausstattung Runde 11b, Teppich Wolle naturfarben\"}"]))
open(f, 'w').write('\n'.join(t))
print("ok")
