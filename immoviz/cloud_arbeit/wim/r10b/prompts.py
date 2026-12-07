import json
KOPF=("Photorealistic edit of image 1, a physically based 3D render. This is a pixel-aligned retouch, not a new photo: the output must overlay image 1 exactly. "
 "Same camera position, lens, framing and crop; every facade edge, window, cornice, roofline, rooftop extension, neighbouring building, tree, street lamp, overhead cable, "
 "traffic sign, bollard and parked car at exactly the same pixel position and size. Do not zoom, do not move, add or remove any building part.")
HAUS=("The corner building: renovated Viennese Gruenderzeit house from around 1900, sand-beige lime plaster facade in the colour of image 1, white double casement windows, "
 "stucco pediments on the piano nobile, a strong main cornice. The rooftop extension is clad in anthracite grey titanium zinc standing seam (#3A3D40) on every face, "
 "never bronze, copper or brown; dark window frames.")
STRASSE="Roadway smooth asphalt, sidewalks paved exactly as in image 1, no cobblestones, no steps."
LOOK=("Look of a real editorial architectural photograph, not a rendering and not a catalogue image: a muted film palette with lifted shadows and soft contrast, "
 "warm-neutral grading, creamy rather than saturated blue sky, gentle haze and atmospheric depth so the far end of the street is lighter and softer, olive-toned greens, "
 "very fine film grain, natural light falloff. Window glass with realistic reflections; behind about a quarter of the windows curtains and soft warm interior light; "
 "the ground-floor shop fronts glow with a warm lit interior (a cafe or gallery with pendant lamps, no lettering). Plaster with fine texture and slight patina.")
LEUTE=("The grey mannequin figures are placeholders: replace each with a real pedestrian at exactly the same spot and height, dressed for the season in muted colours "
 "(camel, navy, cream, charcoal), seen from behind or in profile, faces not recognisable, nobody posing; add two or three small passers-by on the sidewalks, "
 "one of them slightly motion-blurred, so the street feels alive.")
AUTOS=("The parked cars keep their exact shape, position, size and orientation; give them understated elegant paint (graphite, dark grey, deep navy, black, a few silver) "
 "instead of bright white, photographic reflections and slight dust, no badges, plates plain without characters.")
REST=("Trees keep their position and crown outline, airy natural crowns. No readable text, no new signs, no watermark. "
 "Avoid: saturated blue sky, HDR, plastic CGI surfaces, catalogue brightness, distorted verticals.")
SICHT={
 "ecke":"View across the crossing of Wimmergasse and Stolberggasse onto the corner building.",
 "ecke_erhoeht":"Slightly raised view across the crossing of Wimmergasse and Stolberggasse onto the corner building.",
 "eg_lokal":"Close view along the sidewalk onto the ground-floor corner with the tall shop windows of the future cafe; behind the glass a warm lit cafe interior with small tables, chairs and pendant lamps, no lettering.",
 "drohne":"Aerial view from about 40 m onto the corner building with its rooftop extension and the surrounding block of 5th district Gruenderzeit houses, roofs, courtyards and streets exactly as in image 1; natural weathered roof tiles and sheet metal, chimneys.",
}
LICHT={
 "golden_hour":"Late-summer golden hour: low warm grazing sun from the west on the upper floors and the rooftop, the street in soft warm shade with long soft shadows on the pavement, a luminous pale blue to creamy sky with a soft warm glow near the horizon and a few thin clouds, gentle haze.",
 "herbst":"Autumn afternoon in mid October: the street trees in golden-yellow and rust leaves with the crown outline of image 1, fallen leaves on the sidewalk and in the gutter, soft low hazy sun from the south-west, pale creamy sky with soft high clouds, cool clear air; pedestrians in coats and scarves.",
 "blaue_stunde":"Late blue hour well after sunset, moody and quiet: a deep muted dusk-blue sky (not saturated royal blue), slightly lighter just above the rooftops; the facade lit only by the warm white street lamps and the many warmly lit windows with curtains; the ground-floor shops glowing warm; the street damp after light rain with soft reflections of the lamps and windows on asphalt and pavement; pedestrians in dark coats.",
}
BILDER={"ecke_golden_hour":("ecke","golden_hour"),"ecke_erhoeht_golden_hour":("ecke_erhoeht","golden_hour"),"eg_lokal_golden_hour":("eg_lokal","golden_hour"),
 "ecke_herbst":("ecke","herbst"),"ecke_blaue_stunde":("ecke","blaue_stunde"),"drohne_golden_hour":("drohne","golden_hour")}
out={}
for n,(s,l) in BILDER.items():
    teile=[KOPF,HAUS,SICHT[s]]+([STRASSE] if s!="drohne" else [])+[LICHT[l],LOOK,LEUTE,AUTOS,REST]
    if s=="drohne": teile[-1]=REST+" The warm light tints plaster and roof tiles, not the grey zinc."
    out[n]=" ".join(teile)
json.dump(out,open('/tmp/claude-0/wim/r10b/prompts.json','w'),ensure_ascii=False,indent=1)
for n,p in out.items(): print(n,len(p))
