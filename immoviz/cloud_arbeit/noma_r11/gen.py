# Erzeugt die wohnungen.yaml-Bloecke fuer Noma Runde 11 (Top 24, Top 25, Top 23-2, Top 26-2 neu) aus den
# vermessenen Werten (EIN S. 12/13 Vektor, 1:100, Transformation x = (738,5 - Ypt)/28,346, y = -(Xpt - 278,2)/28,346).
FL = lambda v: f"{v:.3f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)
def L(xs): return "[" + ", ".join(FL(float(x)) if isinstance(x, (int, float)) else x for x in xs) + "]"

S12 = "EIN S. 12 (1. DG, Vektor 1:100)"
S13 = "EIN S. 13 (2. DG, Vektor 1:100)"

def schraege(xa, xb, oeffnungen, floor, yw=-14.646, rh_w=1.62, rh_c=2.52):
    """Schraege an der Hofwand 1. DG (RH-Linien 2,10/2,50 EIN S. 12, 45 Grad) mit Nischen ueber den Oeffnungen."""
    zl, zh = floor + rh_w, floor + rh_c
    yc = yw + (rh_c - rh_w)
    slopes, fl = [], []
    q = f"{S12}: RH 2,10 / 2,50 an der Hofwand (45 Grad), Nischen ueber Fenster und HST (gestrichelt)"
    cur = xa
    for o0, o1, head in sorted(oeffnungen):
        o0, o1 = max(o0, xa), min(o1, xb)
        if o0 - cur > 0.02:
            slopes.append((cur, o0, (yw, zl), (yc, zh)))
        zk = floor + head
        yn = yw + (zk - zl)
        fl.append(([[o0, yw, zk], [o1, yw, zk], [o1, yn, zk], [o0, yn, zk]], [0, 0, -1]))
        slopes.append((o0, o1, (yn, zk), (yc, zh)))
        if o0 > xa + 0.02:
            fl.append(([[o0, yw, zl], [o0, yw, zk], [o0, yn, zk]], [1, 0, 0]))
        if o1 < xb - 0.02:
            fl.append(([[o1, yw, zl], [o1, yw, zk], [o1, yn, zk]], [-1, 0, 0]))
        cur = o1
    if xb - cur > 0.02:
        slopes.append((cur, xb, (yw, zl), (yc, zh)))
    out = ["    slopes:"]
    for a, b, f, t in slopes:
        out.append(f"      - {{x: {L([a, b])}, from: {L(f)}, to: {L(t)}, quelle: \"{q}\"}}")
    out.append("    flaechen:")
    for pts, n in fl:
        out.append(f"      - {{pts: [{', '.join(L(p) for p in pts)}], mat: decke, normal: {L(n)}, quelle: \"{q}\"}}")
    return out

def wand(rect, quelle, openings=None, h=None):
    s = f"      - {{rect: {L(rect)}"
    if h: s += f", h: {FL(h)}"
    if openings:
        s += ", openings: [" + ", ".join(f"{{span: {L(o[0])}, z: {L(o[1])}, type: {o[2]}}}" for o in openings) + "]"
    return s + f", quelle: \"{quelle}\"}}"

def eb(rect, z, mat, quelle):
    return f"      - {{rect: {L(rect)}, z: {L(z)}, mat: {mat}, quelle: \"{quelle}\"}}"

def zyl(c, r, z, mat, quelle):
    return f"      - {{c: {L(c)}, r: {FL(r)}, z: {L(z)}, mat: {mat}, seg: 24, quelle: \"{quelle}\"}}"

def mo(**k):
    parts = []
    for key in ["modell", "px", "c_px", "d", "front", "skalierung", "h", "anlegen", "haengend", "farbe"]:
        if key in k:
            v = k[key]
            if isinstance(v, (list, tuple)): v = L(v)
            elif isinstance(v, bool): v = "true" if v else "false"
            elif isinstance(v, str) and v.startswith("#"): v = f"\"{v}\""
            elif isinstance(v, float): v = FL(v)
            parts.append(f"{key}: {v}")
    if "stuehle" in k:
        st = k["stuehle"]
        parts.append("stuehle: {" + ", ".join(f"{a}: {('\"'+b+'\"') if isinstance(b,str) and b.startswith('#') else (FL(b) if isinstance(b,float) else b)}" for a, b in st.items()) + "}")
    parts.append(f"quelle: \"{k['quelle']}\"")
    return "      - {" + ", ".join(parts) + "}"

LEUCHTE = "Ausstattung (Staging), Innenlicht fuer das Abendbild"
MQ = "Lage und Mass laut {s} (Moeblierung), Modell modelle_bibliothek.yaml"
blocks = []

# ---------------------------------------------------------------- Top 24
F = 18.94
b = ["  # Runde 11 (Nutzer 24.11.2026: Wohnzimmer und Terrasse Top 24/25): 1. DG Strassenhaus hofseitig aus EIN S. 12 (Vektor),",
     "  # Lage im Projektsystem wie top26_2. FOK +18,94, RDUK +21,46 (RH 2,52) [EIN S. 23]. Oeffnungen als Loecher (type tuer):",
     "  # Rahmen und Glas kommen aus der Hoffassade (project.yaml neubau, gleiche Lage aus EIN S. 12/26).",
     "  top24:",
     "    plan: manuell",
     "    titel: \"Top 24, 1. DG hofseitig, 59,44 m2, Terrasse 5,45 m2, Balkon 8,54 m2, WoKue 25,52 m2 [EIN S. 12]\"",
     f"    floor_z: {F}",
     "    height: 2.52                     # FOK +18,94, RDUK +21,46 [EIN S. 23]",
     "    fenster_stil: modern",
     "    slab_rects: [[10.34, -14.646, 15.08, -9.47], [10.34, -9.47, 12.69, -8.87]]",
     "    huelle_rect: [10.08, -14.99, 15.27, -8.76]",
     "    walls:",
     wand([10.27, -14.98, 15.26, -14.646], f"{S12}: Aussenwand Hof 0,35, HST 248/230 FPH 0,00, Fenster 118/136 FPH 0,60",
          [([10.35, 12.93], [0, 2.30], "tuer"), ([13.40, 14.68], [0.60, 1.96], "tuer")]),
     wand([15.08, -14.65, 15.26, -9.37], f"{S12}: Wand zum Zimmer (tragend), Tuer 80/200 am Gang", [([-10.40, -9.50], [0, 2.0], "tuer")]),
     wand([10.09, -14.65, 10.34, -8.77], f"{S12}: Wohnungstrennwand Top 24/25 mit Vorsatzschale"),
     wand([13.79, -9.47, 15.13, -9.37], f"{S12}: Wand Gang/AR"),
     wand([12.78, -9.47, 13.79, -9.37], f"{S12}: Durchgang zum Vorraum (Tuer geschlossen dargestellt)", [([12.84, 13.74], [0, 2.0], "tuer")]),
     wand([12.69, -9.47, 12.78, -8.77], f"{S12}: Wand Vorraum/Kuechennische"),
     wand([10.34, -8.87, 12.69, -8.77], f"{S12}: Rueckwand Kuechennische"),
     ] + schraege(10.34, 15.08, [(10.35, 12.93, 2.30), (13.40, 14.68, 1.96)], F) + [
     "    einbauten:",
     eb([10.34, -11.47, 12.04, -10.48], [0, 0.88], "t34_eiche", f"{S12} (Kuechenblock mit Kochfeld 1,0 x 1,7)"),
     eb([10.34, -11.47, 12.04, -10.48], [0.88, 0.92], "t34_marmor", f"{S12} (Kuechenblock, Arbeitsplatte)"),
     eb([10.77, -9.30, 12.67, -8.87], [0, 2.30], "creme_wand", f"{S12} (Kuechennische 1,90 x 0,43, Hochschraenke)"),
     eb([10.34, -9.69, 10.77, -9.00], [0, 2.52], "innen_wand", f"{S12} (Schacht MR-Lue, DD 0,20/0,33)"),
     eb([15.10, -10.40, 15.14, -9.50], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Zimmer 80/200)"),
     eb([12.84, -9.45, 13.74, -9.41], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Vorraum)"),
     "    zylinder:",
     zyl([11.42, -11.64], 0.18, [0, 0.65], "t34_eiche", f"{S12} (Barhocker am Kuechenblock)"),
     zyl([10.82, -11.64], 0.18, [0, 0.65], "t34_eiche", f"{S12} (Barhocker am Kuechenblock)"),
     "    moebel:",
     mo(modell="sideboard", px=[14.68, -14.64, 15.08, -12.64], front="-x", skalierung="frei", h=0.50, anlegen=True, quelle=MQ.format(s=S12) + " (TV-Board)"),
     mo(modell="sofa_cloud", px=[10.34, -14.48, 11.37, -12.21], front="+x", anlegen=True, farbe="#D9D2C5", quelle=MQ.format(s=S12) + " (Sofa 2,40)"),
     mo(modell="couchtisch", px=[11.53, -13.95, 12.13, -12.74], front="+x", skalierung="frei", h=0.40, quelle=MQ.format(s=S12)),
     mo(modell="esstisch_aussen", px=[13.28, -11.54, 15.07, -10.75], front="-y", skalierung="frei", h=0.75, quelle=MQ.format(s=S12) + " (Esstisch 0,80 x 1,80, Eiche)"),
     ] + [mo(modell="stuhl_boucle", c_px=[x, y], front=f, skalierung="hoehe", h=0.78, farbe="#E9E1D6", quelle=MQ.format(s=S12))
          for y, f in ((-10.55, "-y"), (-11.74, "+y")) for x in (14.78, 14.17, 13.58)] + [
     mo(modell="pendelleuchte", c_px=[14.18, -11.15], d=0.43, h=0.95, haengend=True, quelle="Ausstattung (Staging), Lage ueber dem Esstisch laut EIN S. 12"),
     "    leuchten:",
     f"      - {{pos: [14.18, -11.15, 1.75], w: 90, quelle: \"{LEUCHTE}\"}}",
     f"      - {{pos: [11.20, -10.95, 2.30], w: 60, quelle: \"{LEUCHTE}\"}}",
     f"      - {{pos: [10.75, -14.30, 1.50], w: 60, quelle: \"{LEUCHTE}\"}}",
     "    material_ersatz: {innen_wand: creme_wand, decke: creme_decke}",
     "    objekt_ausblenden: [nb_shg_innen]   # Innenraumkarten der Hoffassade aus, Rahmen und Glas bleiben",
     "    light: morgen                       # Hof liegt nach Suedost: Morgensonne durch HST und Fenster",
     "    exposure: 1.0",
     "    kameras:",
     "      wohnzimmer:    {pos: [14.85, -9.80], target: [11.20, -14.50], lens: 18, h: 1.45}     # vom Gang ueber den Esstisch zu Sofa, HST und Terrasse",
     "      wohnzimmer_tv: {pos: [11.30, -9.75], target: [14.60, -14.20], lens: 18, h: 1.45}     # von der Kueche zu Fenster, TV-Board und Esstisch",
     "      terrasse:      {pos: [14.90, -16.90], target: [11.00, -14.70], lens: 18, h: 1.50, exposure: 0.4}   # auf dem Balkon, Blick auf HST und Wohnraum",
     "      terrasse_abend: {pos: [14.90, -16.90], target: [11.00, -14.70], lens: 18, h: 1.50, light: blaue_stunde, exposure: 1.8}",
]
blocks += b

# ---------------------------------------------------------------- Top 25
b = ["  top25:",
     "    plan: manuell",
     "    titel: \"Top 25, 1. DG hofseitig, 58,38 m2, Terrasse 5,95 m2, Balkon 8,75 m2, WoKue 24,65 m2 [EIN S. 12]\"",
     f"    floor_z: {F}",
     "    height: 2.52",
     "    fenster_stil: modern",
     "    slab_rects: [[4.53, -14.646, 10.09, -10.93], [4.38, -10.93, 7.75, -9.47]]",
     "    huelle_rect: [4.34, -14.99, 10.28, -9.36]",
     "    walls:",
     wand([4.35, -14.98, 10.27, -14.646], f"{S12}: Aussenwand Hof 0,35, Fenster 118/136 FPH 0,60, HST 260/230 FPH 0,00",
          [([5.13, 6.41], [0.60, 1.96], "tuer"), ([7.39, 10.09], [0, 2.30], "tuer")]),
     wand([4.35, -14.65, 4.53, -10.50], f"{S12}: Wand zum Zimmer (tragend)"),
     wand([4.35, -10.50, 4.53, -9.47], f"{S12}: Tuer Zimmer 80/200 am Gang", [([-10.40, -9.57], [0, 2.0], "tuer")]),
     wand([10.09, -14.65, 10.27, -10.84], f"{S12}: Wohnungstrennwand Top 24/25"),
     wand([7.75, -10.93, 10.09, -10.66], f"{S12}: Liftschacht mit Vorsatzschale"),
     wand([4.53, -10.60, 5.13, -10.50], f"{S12}: Wandstueck am Kuechenende"),
     wand([4.38, -9.47, 7.75, -9.37], f"{S12}: Vorraum, Wohnungstuer zum Stiegenhaus (geschlossen)", [([6.30, 7.20], [0, 2.10], "tuer")]),
     wand([7.75, -10.66, 7.85, -9.47], f"{S12}: Liftschacht Westseite"),
     ] + schraege(4.53, 10.09, [(5.13, 6.41, 1.96), (7.39, 10.09, 2.30)], F) + [
     "    einbauten:",
     eb([4.53, -14.646, 5.13, -10.60], [0, 0.88], "t34_nuss", f"{S12} (Kuechenzeile 4,05 an der Zimmerwand: Spuele, Kochfeld)"),
     eb([4.53, -14.646, 5.13, -10.60], [0.88, 0.92], "t34_terrazzo", f"{S12} (Kuechenzeile, Arbeitsplatte)"),
     eb([5.13, -11.30, 6.54, -10.60], [0, 0.88], "t34_nuss", f"{S12} (Kuecheninsel/Tresen)"),
     eb([5.13, -11.30, 6.54, -10.60], [0.88, 0.92], "t34_terrazzo", f"{S12} (Tresen, Platte)"),
     eb([7.75, -11.33, 10.09, -10.93], [0, 2.30], "creme_wand", f"{S12} (Einbauschrank vor dem Lift, IW03)"),
     eb([4.37, -10.40, 4.41, -9.57], [0, 2.0], "tuer_eiche", f"{S12} (Tuer Zimmer)"),
     eb([6.30, -9.45, 7.20, -9.41], [0, 2.10], "tuer_eiche", f"{S12} (Wohnungstuer)"),
     "    zylinder:",
     zyl([6.13, -10.43], 0.18, [0, 0.65], "t34_nuss", f"{S12} (Barhocker am Tresen)"),
     zyl([5.54, -10.43], 0.18, [0, 0.65], "t34_nuss", f"{S12} (Barhocker am Tresen)"),
     "    moebel:",
     mo(modell="sofa_cloud", px=[9.07, -14.24, 10.09, -11.96], front="-x", anlegen=True, farbe="#CDBFAE", quelle=MQ.format(s=S12) + " (Ecksofa, Hauptteil an der Trennwand)"),
     mo(modell="couchtisch", px=[8.25, -13.70, 8.85, -12.50], front="-x", skalierung="frei", h=0.40, quelle=MQ.format(s=S12)),
     mo(modell="esstisch_aussen", px=[6.19, -14.18, 6.98, -12.38], front="-x", skalierung="frei", h=0.75, quelle=MQ.format(s=S12) + " (Esstisch 0,80 x 1,80, Nuss)"),
     ] + [mo(modell="stuhl_samt", c_px=[x, y], front=f, skalierung="hoehe", h=0.75, farbe="#7A5A44", quelle=MQ.format(s=S12))
          for x, f in ((7.12, "-x"), (6.05, "+x")) for y in (-12.69, -13.28, -13.88)] + [
     mo(modell="pendelleuchte", c_px=[6.585, -13.28], d=0.43, h=0.95, haengend=True, quelle="Ausstattung (Staging), Lage ueber dem Esstisch laut EIN S. 12"),
     "    leuchten:",
     f"      - {{pos: [6.585, -13.28, 1.75], w: 90, quelle: \"{LEUCHTE}\"}}",
     f"      - {{pos: [4.90, -12.50, 2.30], w: 60, quelle: \"{LEUCHTE}\"}}",
     f"      - {{pos: [9.60, -11.75, 1.50], w: 60, quelle: \"{LEUCHTE}\"}}",
     "    material_ersatz: {innen_wand: creme_wand, decke: creme_decke}",
     "    objekt_ausblenden: [nb_shg_innen]",
     "    light: morgen",
     "    exposure: 1.0",
     "    kameras:",
     "      wohnzimmer: {pos: [5.45, -11.55], target: [9.60, -14.00], lens: 18, h: 1.45}     # vom Tresen ueber den Esstisch zu Sofa und HST",
     "      essplatz:   {pos: [9.40, -11.55], target: [5.00, -14.30], lens: 18, h: 1.45}     # vom Sofa zu Esstisch, Kuechenzeile und Fenster",
     "      terrasse:   {pos: [4.75, -16.90], target: [8.80, -14.70], lens: 18, h: 1.50, exposure: 0.4}   # auf dem Balkon, Blick auf HST und Wohnraum",
     "      terrasse_abend: {pos: [4.75, -16.90], target: [8.80, -14.70], lens: 18, h: 1.50, light: blaue_stunde, exposure: 1.8}",
]
blocks += b

# ---------------------------------------------------------------- Top 26-2 (neu vermessen) und Top 23-2
def penthaus(name, titel, walls, slope, einbauten, zylinder, moebel, kameras, slab, huelle, kommentar):
    out = kommentar + [f"  {name}:", "    plan: manuell", f"    titel: \"{titel}\"",
           "    floor_z: 21.82                   # FOK 2. DG +21,82 [EIN S. 13, S. 23]",
           "    height: 2.80                     # Flachteil 2,80 [ANN, RH 2,50 liegt noch in der Schraege]",
           "    fenster_stil: modern", f"    slab_rects: {slab}", f"    huelle_rect: {L(huelle)}", "    walls:"] + walls
    out += ["    slopes:", slope, "    einbauten:"] + einbauten + ["    zylinder:"] + zylinder + ["    moebel:"] + moebel
    out += ["    material_ersatz: {innen_wand: creme_wand, decke: creme_decke}",
            "    objekt_ausblenden: [nb_shg_dach_innen, nb_shg_dach_hof]   # Dach nach Plan bleibt sichtbar (Terrasse, Dachfenster), aus: Innenkarten und aeussere Hofschraegen",
            "    light: spaetsommer_mittag", "    exposure: 1.6", "    kameras:"] + kameras
    return out

QS = f"{S13}, S. 14/26 (Dachflaechenfenster 94/252)"
rw = lambda xs: "[" + ", ".join(f"{{x: {L(x)}, t: [0.02, 0.80]}}" for x in xs) + "]"
blocks += penthaus(
    "top26_2", "Top 26-2, 2. DG, Wohnkueche 46,47 m2 unter der Hofschraege, Terrasse 6,08 m2 im Dacheinschnitt [EIN S. 13]",
    [wand([0.32, -9.50, 0.52, -7.12], f"{S13}: Feuermauer Suedwest (Innenflaeche schraeg 0,32 bis 0,82, gestuft)"),
     wand([0.52, -12.65, 0.80, -9.50], f"{S13}: Feuermauer Suedwest (gestuft)"),
     wand([0.32, -7.22, 6.83, -7.12], f"{S13}: Wand zu Bad, WC und Zimmer (Runde 11: vorher y -7,60, 0,47 zu weit innen), Tuer 80/200",
          [([1.96, 2.76], [0, 2.0], "tuer")]),
     wand([7.73, -8.27, 7.83, -7.22], f"{S13}: Durchgang vom Gang (Tuer geschlossen dargestellt)", [([-8.20, -7.29], [0, 2.0], "tuer")]),
     wand([7.73, -10.93, 7.82, -8.27], f"{S13}: Liftschacht mit Vorsatzschale (Runde 11: keine Tuer, vorher Tuer y -9,70 bis -8,80)"),
     wand([7.73, -10.93, 10.07, -10.84], f"{S13}: Liftschacht Suedseite"),
     wand([10.07, -12.83, 10.25, -10.84], f"{S13}: Trennwand zu Top 23 (Runde 11: vorher x 10,20)"),
     wand([6.85, -12.98, 10.25, -12.65], f"{S13}: Wand zum Dacheinschnitt, HST 260/230 FPH 0,00 (Rahmen und Glas aus der Dachwand)",
          [([7.37, 10.07], [0, 2.30], "tuer")]),
     wand([0.52, -12.68, 5.63, -12.40], f"{S13}: Kniestock 0,86 unter der Hofschraege", h=0.86),
     wand([5.63, -12.60, 7.07, -10.90], f"{S13}: Treppe 17 Stg. aufs Dach, Einhausung [ANN Lage aus S. 13]")],
    f"      - {{x: [0.52, 5.63], from: [-12.40, 22.68], to: [-10.46, 24.62], quelle: \"{S13} (RH 1,50/2,10/2,50), S. 14/26\", roof_windows: {rw([[1.93, 2.87], [2.97, 3.91], [4.01, 4.95]])}}}",
    [eb([0.52, -10.91, 1.12, -7.98], [0, 0.88], "t34_eiche", f"{S13} (Kuechenzeile an der Feuermauer)"),
     eb([0.52, -10.91, 1.12, -7.98], [0.88, 0.92], "t34_marmor", f"{S13} (Arbeitsplatte)"),
     eb([2.07, -10.03, 3.09, -8.23], [0, 0.88], "t34_eiche", f"{S13} (Kochinsel 1,0 x 1,8)"),
     eb([2.07, -10.03, 3.09, -8.23], [0.88, 0.92], "t34_marmor", f"{S13} (Kochinsel, Platte)"),
     eb([7.75, -8.20, 7.79, -7.29], [0, 2.0], "tuer_eiche", f"{S13} (Tuer zum Gang)"),
     eb([0.32 + 1.64, -7.20, 2.76, -7.16], [0, 2.0], "tuer_eiche", f"{S13} (Tuer Bad/WC)")],
    [zyl([2.86, -10.18], 0.18, [0, 0.65], "t34_eiche", f"{S13} (Barhocker an der Insel)"),
     zyl([2.32, -10.18], 0.18, [0, 0.65], "t34_eiche", f"{S13} (Barhocker an der Insel)")],
    [mo(modell="esstisch_rund", c_px=[3.51, -11.33], d=1.20, h=0.75, skalierung="frei", quelle=MQ.format(s=S13) + " (runder Tisch D 1,20, sechs Stuehle)",
        stuehle={"modell": "stuhl_boucle", "anzahl": 6, "radius": 0.80, "h": 0.78, "start_grad": 30, "farbe": "#E9E1D6"}),
     mo(modell="pendelleuchte", c_px=[3.51, -11.33], d=0.43, h=0.95, haengend=True, quelle="Ausstattung (Staging), Lage ueber dem Esstisch laut EIN S. 13"),
     mo(modell="sofa_cloud", px=[4.29, -10.13, 6.69, -9.25], front="+y", farbe="#E7DFD1", quelle=MQ.format(s=S13) + " (Ecksofa 2,40, Ruecken zur Hofschraege; Runde 11: Lehne vorher auf der falschen Seite)"),
     mo(modell="couchtisch", px=[5.31, -9.00, 6.09, -8.61], front="+y", skalierung="frei", h=0.40, quelle=MQ.format(s=S13))],
    ["      wohnkueche_dachfenster: {pos: [7.2, -9.0], target: [2.5, -12.0], lens: 20, h: 1.45}   # neben dem Sofa, Dachflaechenfenster links, Kueche rechts",
     "      wohnkueche_terrasse: {pos: [1.6, -8.0], target: [8.7, -12.8], lens: 20, h: 1.40}     # Gegenblick zu HST und Terrasse im Dacheinschnitt",
     "      wohnkueche_morgen: {pos: [7.2, -9.0], target: [2.5, -12.0], lens: 20, h: 1.45, light: morgen, exposure: 1.2}   # Runde 11: Morgensonne durch die Dachfenster"],
    "[[0.32, -12.65, 7.73, -7.22], [7.73, -12.65, 10.07, -10.93]]", [0.31, -12.99, 10.26, -7.11],
    ["  # Runde 11 (Nutzer 24.11.2026, Penthaeuser): Top 26-2 neu aus EIN S. 12/13 (Vektor) vermessen; Waende, Tueren und",
     "  # Moebel nach Plan, echte Moebelmodelle statt Platzhalter. Schraege, Kniestock und Treppe wie Runde 7."])

blocks += penthaus(
    "top23_2", "Top 23-2, 2. DG, Wohnkueche 50,87 m2 unter der Hofschraege, Terrasse 5,93 m2 im Dacheinschnitt [EIN S. 13]",
    [wand([18.64, -10.94, 18.84, -7.13], f"{S13}: Feuermauer Nordost (Innenflaeche schraeg 18,64 bis 19,01, gestuft)"),
     wand([18.88, -12.65, 19.08, -10.94], f"{S13}: Feuermauer Nordost (gestuft)"),
     wand([10.33, -7.22, 18.64, -7.12], f"{S13}: Wand zu Zimmer, Bad und AR, Tuer 80/200 zum Zimmer", [([15.92, 16.73], [0, 2.0], "tuer")]),
     wand([10.07, -12.83, 10.33, -6.77], f"{S13}: Trennwand zu Top 26 mit Vorsatzschale"),
     wand([10.33, -12.98, 13.45, -12.65], f"{S13}: Wand zum Dacheinschnitt, HST 248/230 FPH 0,00 (Rahmen und Glas aus der Dachwand)",
          [([10.35, 12.93], [0, 2.30], "tuer")]),
     wand([14.77, -12.68, 18.88, -12.40], f"{S13}: Kniestock 0,86 unter der Hofschraege", h=0.86),
     wand([13.33, -12.60, 14.77, -10.90], f"{S13}: Treppe 17 Stg. aufs Dach, Einhausung [ANN wie Top 26-2, gespiegelt]")],
    f"      - {{x: [14.77, 18.88], from: [-12.40, 22.68], to: [-10.46, 24.62], quelle: \"{S13} (RH 1,50/2,10/2,50), S. 14/26\", roof_windows: {rw([[15.27, 16.21], [16.31, 17.25], [17.35, 18.29]])}}}",
    [eb([18.04, -10.94, 18.64, -7.94], [0, 0.88], "t34_nuss", f"{S13} (Kuechenzeile an der Feuermauer)"),
     eb([18.04, -10.94, 18.64, -7.94], [0.88, 0.92], "t34_marmor", f"{S13} (Arbeitsplatte)"),
     eb([16.13, -10.11, 17.14, -8.32], [0, 0.88], "t34_nuss", f"{S13} (Kochinsel 1,0 x 1,8)"),
     eb([16.13, -10.11, 17.14, -8.32], [0.88, 0.92], "t34_marmor", f"{S13} (Kochinsel, Platte)"),
     eb([10.33, -12.07, 10.76, -7.94], [0, 2.40], "creme_wand", f"{S13} (Einbauschraenke 0,43 tief an der Trennwand, Schacht MR-Lue)"),
     eb([15.92, -7.20, 16.73, -7.16], [0, 2.0], "tuer_eiche", f"{S13} (Tuer Zimmer)")],
    [zyl([16.95, -10.27], 0.18, [0, 0.65], "t34_nuss", f"{S13} (Barhocker an der Insel)"),
     zyl([16.33, -10.27], 0.18, [0, 0.65], "t34_nuss", f"{S13} (Barhocker an der Insel)")],
    [mo(modell="esstisch_aussen", px=[14.69, -10.13, 15.48, -8.32], front="-x", skalierung="frei", h=0.75, quelle=MQ.format(s=S13) + " (Esstisch 0,80 x 1,80, Nuss)")]
    + [mo(modell="stuhl_boucle", c_px=[x, y], front=f, skalierung="hoehe", h=0.78, farbe="#E9E1D6", quelle=MQ.format(s=S13))
       for x, f in ((15.62, "-x"), (14.55, "+x")) for y in (-8.61, -9.21, -9.81)]
    + [mo(modell="pendelleuchte", c_px=[15.085, -9.225], d=0.43, h=0.95, haengend=True, quelle="Ausstattung (Staging), Lage ueber dem Esstisch laut EIN S. 13"),
       mo(modell="sofa_cloud", px=[11.58, -10.58, 13.84, -9.66], front="+y", farbe="#D8CFC2", quelle=MQ.format(s=S13) + " (Ecksofa 2,26, Ruecken zur Hofschraege)"),
       mo(modell="couchtisch", px=[12.17, -9.45, 12.95, -9.05], front="+y", skalierung="frei", h=0.40, quelle=MQ.format(s=S13))],
    ["      wohnkueche_dachfenster: {pos: [14.05, -8.00], target: [17.90, -12.20], lens: 20, h: 1.45}   # vom Esstisch zu Dachflaechenfenstern und Kueche",
     "      wohnkueche_terrasse: {pos: [17.70, -7.60], target: [11.60, -12.80], lens: 20, h: 1.40}     # von der Kueche zu Sofa, HST und Terrasse",
     "      wohnkueche_morgen: {pos: [14.05, -8.00], target: [17.90, -12.20], lens: 20, h: 1.45, light: morgen, exposure: 1.2}"],
    "[[10.33, -12.65, 18.64, -7.22]]", [10.06, -12.99, 19.09, -7.11],
    ["  # Runde 11: Top 23-2 (Maisonette 23, Wohnkueche im 2. DG) aus EIN S. 13 (Vektor), Aufbau wie Top 26-2 (gespiegelt)."])
open("/tmp/claude-0/noma_r11/bloecke.yaml", "w").write("\n".join(blocks) + "\n")
print(len(blocks))
