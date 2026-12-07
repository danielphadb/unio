import json
KI=("Photorealistic edit of image 1, a 3D render of an apartment interior. Pixel-aligned retouch, not a new photo: the output must overlay image 1 exactly. "
    "Same camera, lens, framing and crop; every wall, corner, ceiling edge, sloped ceiling strip, window, door, kitchen unit, shelf, lamp and piece of furniture at exactly the same pixel position and size. "
    "Do not widen the room, do not move, add or remove anything. ")
FARBE=("Colour correction: image 1 has a strong orange-peach cast from the renderer. Output neutral natural colours: walls and ceiling soft warm white (not peach, not orange), "
       "oak plank parquet in a natural light honey tone, window and door frames dark anthracite as in image 1. ")
LOOKI=("Editorial interior photograph for a luxury real estate brochure: refined muted palette, soft natural contrast, lifted shadows, fine textures (stone veining, oak grain, boucle loops, wool rug), "
       "realistic reflections in the glass, vertical lines straight, no HDR, no people, no readable text, no logos, no watermark.")
MORGEN="Morning light: soft low sun from the left through the large glazing, gentle warm sun patches on floor and rug, bright and airy, natural daylight white balance. "
RAUM24=("Living-kitchen of a high-end Viennese attic apartment, ceiling 2.5 m with a sloped strip along the window wall and niches above the window and the lift-and-slide door. "
        "Kitchen: handleless smoked-oak fronts, 6 cm white natural stone worktop with soft grey veining (Calacatta type) and a matching stone waterfall side panel, flush black induction hob, stone backsplash, oak wall shelf; "
        "bar stools with white seats and oak legs; two white glass globe pendants above the kitchen block. Dining: solid oak table with cream boucle chairs and a large white glass globe pendant. "
        "Lounge: curved boucle sofa in warm greige, round white coffee table, natural wool rug, mid-century leather lounge chair with walnut shell, black floor lamp, low oak TV sideboard, lush green potted plants. "
        "Through the glass: the balcony with teak lounge chairs and an olive tree, the courtyard and Viennese rooftops. ")
RAUM25=("Living-kitchen of a high-end Viennese attic apartment, ceiling 2.5 m with a sloped strip along the window wall and niches above the window and the lift-and-slide door. "
        "Kitchen: long run of handleless matt cream fronts with a tall unit, honed travertine worktop and travertine backsplash, flush black induction hob, oak wall shelf; "
        "peninsula with travertine top and waterfall side, bar stools with white seats and oak legs, two small white globe pendants; cream built-in wardrobe wall. "
        "Dining: solid oak table with muted sage-green velvet chairs and a large white glass globe pendant. Lounge: curved boucle sofa in cream-camel, round white coffee table, natural wool rug, black floor lamp, potted green plants. "
        "Through the glass: the balcony with teak lounge chairs and an olive tree, the courtyard and Viennese rooftops. ")
KB=("Photorealistic edit of image 1, a 3D render of a balcony of a Viennese attic apartment. Pixel-aligned retouch, not a new photo: the output must overlay image 1 exactly. "
    "Same camera, lens, framing and crop; every facade edge, window and door frame, railing, wall, balcony slab, furniture piece, pot and plant at exactly the same pixel position and size. Do not move, add or remove anything. ")
BALK=("Cosy balcony: light grey large-format tiles, black steel bar railing, facade render in the colour of image 1, dark anthracite window and lift-and-slide door frames. "
      "Two teak lounge chairs with grey rope seats and soft linen cushions, a small round side table, a natural outdoor rug, an olive tree in an anthracite pot, a smaller green plant. "
      "Through the large glazing the warm living-kitchen is visible (curved boucle sofa, oak dining table, globe pendant, stone kitchen). Courtyard, neighbouring buildings and Viennese rooftops beyond. ")
LOOKA=("Editorial architectural photograph: refined muted palette, soft natural contrast, lifted shadows, creamy rather than saturated sky, gentle haze, fine textures, realistic reflections in the glass, "
       "vertical lines straight, no HDR, no people, no readable text, no logos, no watermark.")
TAG_B="Morning: soft low sun from the left, long gentle shadows of the railing on the tiles, pale creamy blue sky. "
ABEND_B=("Blue hour shortly after sunset, moody and cosy: deep muted dusk-blue sky, the facade in soft blue shade, warm 2700 K light glowing from the living-kitchen through the glazing "
         "(pendant and floor lamp on), warm reflections on the tiles, a small lantern glow on the side table. ")
KD=("Photorealistic edit of image 1, a 3D render of a private roof terrace of a Viennese penthouse. Pixel-aligned retouch, not a new photo: the output must overlay image 1 exactly. "
    "Same camera, lens, framing and crop; every railing, parapet, roof edge, neighbouring building, furniture piece, pot, tree, hot tub and outdoor kitchen at exactly the same pixel position and size. Do not move, add or remove anything. ")
DACH=("Luxurious and cosy roof terrace: light grey large-format stone tiles, black steel railings, natural outdoor rugs. Teak lounge sofa with light linen cushions and soft throws, teak-and-rope lounge chairs, "
      "a low dark stone fire table with a gentle live flame on its glass ember bed, solid teak dining table with rope dining chairs, olive trees in anthracite pots. ")
KUECHE=("Outdoor kitchen: anthracite stone body with a light stone worktop, a built-in stainless gas grill and a small sink. ")
POOL=("Hot tub in warm teak cladding with a white acrylic rim, filled to the brim with clear turquoise water, the water surface clearly visible with soft light reflections and a faint wisp of steam. ")
STADT="Beyond the railing the Viennese rooftops and distant skyline exactly as in image 1. "
HOF="Beyond the railing the courtyard side with neighbouring roofs and facades exactly as in image 1. "
GOLD="Late-summer golden hour: low warm sun from the west, long soft shadows across the tiles, warm light on cushions and teak, luminous pale blue to creamy sky with a soft glow near the horizon. "
BLAU=("Blue hour shortly after sunset, a little brighter than image 1 (image 1 is too dark): deep luminous blue sky with a warm glow low on the horizon, city lights twinkling, "
      "the fire table glowing warmly, soft warm light on the cushions, cosy and elegant. ")
P={
 "top24_wohnzimmer":    KI+FARBE+RAUM24+MORGEN+LOOKI,
 "top24_wohnzimmer_tv": KI+FARBE+RAUM24+MORGEN+LOOKI,
 "top25_wohnzimmer":    KI+FARBE+RAUM25+MORGEN+LOOKI,
 "top25_essplatz":      KI+FARBE+RAUM25+MORGEN+LOOKI,
 "top24_terrasse_hst":  KB+BALK+TAG_B+LOOKA,
 "top24_terrasse_abend":KB+BALK+ABEND_B+LOOKA,
 "top25_terrasse_hst":  KB+BALK+TAG_B+LOOKA,
 "top25_terrasse_abend":KB+BALK+ABEND_B+LOOKA,
 "dachterrasse_stadt":  KD+DACH+STADT+GOLD+LOOKA,
 "dachterrasse_stadt_blaue_stunde": KD+DACH+STADT+BLAU+LOOKA,
 "dachterrasse_hof":    KD+DACH+HOF+GOLD+LOOKA,
 "dachterrasse_23":     KD+DACH+KUECHE+STADT+GOLD+LOOKA,
 "dachterrasse_23_hof": KD+DACH+KUECHE+POOL+HOF+GOLD+LOOKA,
}
json.dump(P,open('/tmp/claude-0/noma_r11/hf/prompts.json','w'),ensure_ascii=False,indent=1)
for k,v in P.items(): print(k,len(v))
