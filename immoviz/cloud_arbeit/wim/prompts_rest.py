import json
KOPF=("Photorealistic edit of image 1, a physically based 3D render of a Viennese street corner. This is a pixel-aligned retouch, "
"not a new photo: the output must overlay image 1 exactly. Same camera position, lens, framing and crop; every facade edge, "
"window, cornice, roofline, rooftop extension, neighbouring building, tree, street lamp, overhead cable, traffic sign, bollard "
"and parked car at exactly the same pixel position and size. Do not zoom, do not move, add or remove anything.")
OBJ=("The corner building: renovated Gruenderzeit house from around 1900, sand-beige lime plaster facade in the colour of "
"image 1, white double casement windows, stucco pediments on the piano nobile, a strong main cornice. The rooftop extension "
"is clad in anthracite grey titanium zinc standing seam (#3A3D40) on every face, never bronze, copper or brown; dark window "
"frames.")
LEBEN=("The grey mannequin figures are placeholders: replace each with a real pedestrian at exactly the same spot and height, "
"muted seasonal clothes, seen from behind or in profile, no recognisable faces. The parked cars are real car models: keep "
"each exactly, photographic finish, plain plates without characters. Trees keep their position and crown outline. No "
"readable text, no new signs.")
SCHLUSS="High-end architectural photograph, natural colours, fine plaster texture, realistic reflections in the glass, vertical lines straight, no HDR, no watermark."
P={
"ecke_herbst": [ "View across the crossing of Wimmergasse and Stolberggasse onto the corner building; roadway smooth asphalt, paved sidewalks, no cobblestones.",
  "Autumn afternoon in mid October: the street tree in golden-yellow and rust autumn leaves with the crown outline of image 1, a few fallen leaves on the sidewalk and in the gutter, soft low sun from the south-west, cool clear air, pale blue sky with soft clouds; pedestrians in coats and scarves (camel, navy, grey)."],
"ecke_blaue_stunde": [ "View across the crossing of Wimmergasse and Stolberggasse onto the corner building; roadway smooth asphalt, paved sidewalks, no cobblestones.",
  "Blue hour shortly after sunset, keep the darkness of image 1: deep soft blue sky, the hanging street lamps on with warm pools of light, warm light behind about a third of the windows and in the ground-floor shop, facade in soft blue shade with warm accents, wet-free dry street with gentle reflections of the lamps, calm and elegant; few pedestrians in coats."],
"drohne_golden_hour": [ "Aerial view from about 40 m onto the corner building with its rooftop extension and the surrounding block of 5th district Gruenderzeit houses, courtyards, roofs and streets exactly as in image 1; roof tiles and sheet metal roofs with natural weathering, chimneys, courtyard trees.",
  "Late-summer golden hour, low warm sun from the west, long soft shadows across roofs and courtyards, gentle haze over the city towards the horizon, luminous pale blue to creamy sky; the warm light tints plaster and roof tiles, not the grey zinc."],
}
out={k:" ".join([KOPF,OBJ,v[0],LEBEN,v[1],SCHLUSS]) for k,v in P.items()}
json.dump(out,open('/tmp/claude-0/wim/prompts_rest.json','w'),indent=1)
print({k:len(v) for k,v in out.items()})
