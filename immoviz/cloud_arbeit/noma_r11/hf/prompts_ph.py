import json
exec(open('/tmp/claude-0/noma_r11/hf/prompts.py').read().split('P={')[0])
KP=("Photorealistic edit of image 1, a 3D render of a penthouse living-kitchen under the roof. Pixel-aligned retouch, not a new photo: the output must overlay image 1 exactly. "
    "Same camera, lens, framing and crop; every wall, sloped ceiling, roof window opening and its mullions, lift-and-slide door, kitchen island, tall unit, shelf, pendant, table, chair and sofa at exactly the same pixel position and size. "
    "Do not widen the room, do not move, add or remove anything. ")
FARBE_P=("Colour correction: image 1 has a peach-orange cast. Output neutral natural colours: walls and sloped ceilings soft warm white, light oak plank parquet in a natural honey tone. ")
SICHT=("Views through the glass: keep every building, roof and distant high-rise exactly where and how it is in image 1, same outlines and heights, do not invent, add or remove any building or tower; "
       "render them as real Viennese facades and roofs in soft bright daylight haze, slightly overexposed as in real interior photography, so the room stays the focus. ")
R26=("High-end designer kitchen: island with handleless smoked-oak fronts in a deep warm brown with fine grain and a 6 cm Calacatta marble worktop with soft grey veining, the marble wrapping down the side as a waterfall; "
     "flush black induction hob; tall units and backsplash in matching marble and smoked oak, a slim oak floating shelf. "
     "Designer furniture: round dining table with a dark marble top, sculptural walnut chairs with cream boucle seats, white glass globe pendants; a curved cream boucle sofa in the foreground. "
     "Roof windows: large frameless glazing, clear glass with thin dark frames, no blinds. ")
R23=("High-end designer kitchen: handleless matt anthracite fronts and a tall anthracite column unit, island with a 6 cm Calacatta marble worktop with soft grey veining and a marble waterfall side, "
     "full-height marble backsplash, flush black induction hob, a slim oak floating shelf. "
     "Designer furniture: walnut bar stools with cream boucle seats at the island, solid oak dining table, white glass globe pendants. "
     "Roof windows: large frameless glazing, clear glass with thin dark frames, no blinds. ")
HST26=("Lift-and-slide door with slim black frames onto the roof terrace with light grey stone tiles, black railing and teak lounge furniture; a terracotta pot with a green plant inside by the door. ")
HST23=HST26
MITTAG="Bright late-summer midday light: sunlight streaming through the roof windows, crisp sun patches on floor and island, very bright and airy, natural daylight white balance. "
MORGEN_P="Morning light: soft low warm sun through the roof windows, long gentle sun patches on the floor and island, bright and airy, natural daylight white balance. "
P={
 "top26_2_wohnkueche_dachfenster": KP+FARBE_P+R26+MITTAG+SICHT+LOOKI,
 "top26_2_wohnkueche_morgen":      KP+FARBE_P+R26+MORGEN_P+SICHT+LOOKI,
 "top26_2_wohnkueche_terrasse":    KP+FARBE_P+HST26+MITTAG+SICHT+LOOKI,
 "top23_2_wohnkueche_dachfenster": KP+FARBE_P+R23+MITTAG+SICHT+LOOKI,
 "top23_2_wohnkueche_morgen":      KP+FARBE_P+R23+MORGEN_P+SICHT+LOOKI,
 "top23_2_wohnkueche_terrasse":    KP+FARBE_P+HST23+MITTAG+SICHT+LOOKI,
}
json.dump(P,open('/tmp/claude-0/noma_r11/hf/prompts_ph.json','w'),ensure_ascii=False,indent=1)
for k,v in P.items(): print(k,len(v))
