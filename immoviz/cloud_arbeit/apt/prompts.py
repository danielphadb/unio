import json
KOPF=("Photorealistic edit of image 1, a 3D render of a small apartment interior. Pixel-aligned retouch, not a new photo: "
"the output must overlay image 1 exactly. Same camera, lens, framing and crop; every wall, corner, ceiling edge, window, "
"door, built-in, shelf, lamp and piece of furniture at exactly the same pixel position and size. Do not widen the room, "
"do not move, add or remove anything.")
FARBE=("Colour correction: image 1 has a strong orange cast from the renderer. Output neutral natural colours: walls and "
"ceiling soft warm white (not peach, not orange), oak veneer and herringbone parquet in a natural light honey oak, accents "
"in deep matte wine bordeaux #5C1727 (not brick red, not orange), olive-green upholstery, light-blue table, brass details.")
VAR={"v1":"Wall above the bed panelling warm white. Kitchen splashback of small square tiles in cream, light blue and terracotta with fine grout lines.",
     "v2":"Wall above the bed panelling painted matte bordeaux #5C1727 up to the ceiling. Kitchen splashback of glossy bordeaux vertical fluted tiles with fine grout lines."}
GESAMT=("View from the entrance through the room to the window: on the right the oak wardrobe and the oak kitchen run with open "
"oak shelves and LED strips, at the back the window with linen curtains, the round light-blue pedestal table with two "
"olive-green chairs and three bordeaux pendant lamps; on the left the bordeaux bathroom door and the partition wall with "
"rounded corner, the bed area behind it.")
BETT=("the double bed against the bed wall with oak panelling up to 1.40 m, an LED line on top and an olive upholstered "
"headboard band, a floating oak night shelf, a round bordeaux stool, a striped bench at the foot end, an abstract painting "
"above the bed.")
OBJ={
 "gesamt":GESAMT,"gesamt_morgen":GESAMT,"gesamt_abend":GESAMT,
 "eingang_tiefe":"Deep view from the apartment door through the whole room to the window: "+GESAMT.split(": ",1)[1],
 "bett":"View onto the bed wall: "+BETT+" Oak panelled partition wall on the left.",
 "bett_abend":"View onto the bed wall: "+BETT+" Oak panelled partition wall on the left.",
 "bett_diagonal":"Diagonal view from the kitchen side onto the bed: "+BETT,
 "kueche":("View across the room to the oak kitchen run: 2-zone induction hob with a plain door below (no drawers), sink with "
  "brass tap, oak tall cabinet, open oak shelves with LED strips, the oak wardrobe at the back right; front left the round "
  "light-blue table with olive chairs and three bordeaux pendants by the window with linen curtain; on the right the bed with the olive headboard band."),
 "kueche_fliesen":("Frontal view of the oak kitchen run: glossy bordeaux fluted tile splashback, sink with brass tap, 2-zone hob "
  "with a plain door below, oak tall cabinet, open oak shelves with LED strips, the oak wardrobe at the back right."),
 "essplatz":("Close view of the dining corner by the window: round light-blue pedestal table, olive-green upholstered chairs, "
  "three bordeaux pendant lamps, linen curtains; through the window the green garden strip."),
 "fenster_gegenlicht":("Diagonal view from the bed corner towards the window: the round light-blue table with olive chairs "
  "and three bordeaux pendants against the bright window, linen curtains, the oak kitchen run with the tall cabinet on the right, a low bench on the left, the foot of the bed in the foreground."),
 "bad":("Bathroom: grooved oak vanity with round countertop basin, brass tap and mirror, WC, walk-in shower with a frameless "
  "glass screen with slim brass fittings, beige wall tiles with fine grout lines up to 2.21 m, beige porcelain floor tiles, "
  "ceiling and upper wall band matte bordeaux #5C1727."),
}
DETAIL_STD=("Refine only: the dining chairs stand on four slim oak legs (seat and back unchanged), real fabrics with soft "
"folds, fine wood grain, crisp white bedding with a light linen throw, two or three small natural details (a vase with a "
"branch, a few books), no clutter.")
DETAIL_BAD=("Refine only: real ceramic and glass, fine tile grout, a folded white towel, no clutter. Keep the vanity, basin "
"and WC exactly where image 1 shows them.")
LICHT={
 "tag":"Soft natural daylight from the window, gentle soft shadows, bright and airy, ceiling lights off.",
 "morgen":("Early morning, soft low sunlight falling through the window in long warm stripes across the floor and the "
  "built-ins, fresh and airy, gentle bounce light."),
 "abend":("Evening at blue hour: deep blue dusk outside the window, interior lights on (warm pendant lights over the table, "
  "LED lines on the shelves and above the bed panelling), cosy warm 2700 K glow, soft pools of light on the oak, calm, "
  "no harsh contrast. White balance neutral for the walls, only the lamp light is warm."),
 "gegenlicht":("Bright daylight from the window behind the table, soft backlight glow on the table and chairs, the room "
  "softly lit by bounce light, window not blown out: the green garden strip stays visible."),
}
SCHLUSS=("High-end interior photograph, natural colours, no HDR look, vertical lines straight, no stucco or cornices, "
"no people, no text, no watermark.")
cams={"v1":["bad","bett","bett_abend","bett_diagonal","eingang_tiefe","essplatz","fenster_gegenlicht","gesamt","gesamt_abend","gesamt_morgen","kueche"]}
cams["v2"]=cams["v1"]+["kueche_fliesen"]
out={}
for v,cs in cams.items():
  for c in cs:
    l="morgen" if c.endswith("morgen") else "abend" if c.endswith("abend") else "gegenlicht" if c=="fenster_gegenlicht" else "tag"
    var="" if c=="bad" else VAR[v]
    det=DETAIL_BAD if c=="bad" else DETAIL_STD
    if c in ("kueche_fliesen",): det=det.replace("crisp white bedding with a light linen throw, ","")
    out[f"apt06_{v}_{c}"]=" ".join(x for x in [KOPF,FARBE,var,OBJ[c],det,LICHT[l],SCHLUSS] if x)
json.dump(out,open("/tmp/claude-0/apt/kompakt.json","w"),indent=1,ensure_ascii=False)
print(len(out),max(len(p) for p in out.values()))
print(out["apt06_v2_essplatz"])
