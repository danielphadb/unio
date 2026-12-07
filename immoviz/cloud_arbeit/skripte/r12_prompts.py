#!/usr/bin/env python3
"""Prompts Noma Runde 12 (Dachgeschoss high-end, Japandi-Nachtrag). Aufruf: r12_prompts.py <render_dir> name... > prompts.json
Licht aus dem Ebenen-Ordner, Personen aus dem Namen, TrIIIple nur, wenn es laut landmarken --innen im Blick liegt."""
import json, os, re, sys

LM = json.load(open('/tmp/claude-0/noma_r12/landmarken_innen.json'))['kameras']

def licht(d, name):
    for e in os.listdir(d):
        m = re.match(re.escape(name) + r'_(hell_vormittag|hell_nachmittag|morgen|goldene_stunde|abend|blaue_stunde|golden_hour|tag|spaetsommer\w*)_ebenen$', e)
        if m:
            return m.group(1)
    return 'hell_vormittag'

def triiiple(name):
    keys = [name]
    m = re.match(r'(top\d+(?:_2)?(?:_b)?)_(.+)', name)
    if m:
        keys.append(f'{m.group(1)}/{m.group(2)}')
    m = re.match(r'(top\d+(?:_2)?_terrasse)_(.+)', name)
    if m:
        keys.append(f'{m.group(1)}/{m.group(2)}')
    for k in keys:
        if any(l.get('name') == 'TrIIIple' for l in (LM.get(k) or [])):
            return True
    return False

KOPF = ("Photorealistic edit of image 1, a 3D render of an apartment interior. Pixel-aligned retouch, not a new photo: the "
        "output must overlay image 1 exactly. Same camera, same lens, framing and crop; every wall, corner, ceiling "
        "edge, sloped ceiling, roof window, door, kitchen unit, shelf, lamp and piece of furniture at exactly the same pixel "
        "position and size. Keep the full sense of space and the composition of image 1; do not crop, do not move, add or remove "
        "anything. Colour: output clean, bright, natural colours with a neutral to very slightly warm white balance, no yellow or peach cast and never bluish or cold: walls "
        "and ceilings pure soft white, light oak plank parquet in a natural honey tone, frames dark anthracite as in image 1. ")

PENTHAUS = ("Penthouse living-kitchen of a high-end Viennese new-build under the roof, sloped ceilings and large roof windows. ")
DG = ("Living-kitchen of a high-end Viennese attic apartment, ceiling 2.5 m with a sloped strip along the window wall. ")

EINRICHTUNG = (
    "Bright, white, light-flooded high-end interior in a calm light Japandi style, like the developer's interior "
    "visualisations: white walls and ceilings, light natural oak parquet, handleless kitchen fronts in white or very light "
    "oak, light natural stone worktop with soft grey veining and a matching waterfall side, flush black induction hob. "
    "Door leaves white, flush with the wall, slim black handles. A low curved kidney-shaped sofa in cream teddy boucle "
    "with soft rounded cushions and a matching round boucle pouf; no armchair facing the sofa. Opposite the sofa a slim "
    "flat TV on the wall above a low light-oak lowboard. Lighting kept sparse: one group of white rice-paper lantern "
    "pendants per zone (dining table, island), lamps switched off in daylight; no free-standing floor lamp in the room. "
    "Solid smooth light-oak dining table with a seamless top (no slats) and cream upholstered chairs with light oak frames. "
    "Styling, few and well placed: a light natural wool rug linking sofa and TV, a knit throw and linen cushions, one large "
    "olive tree or fiddle-leaf plant in a stone pot as the green accent, a few books, handmade ceramics, a wooden bowl, one "
    "calm abstract artwork in soft sand and sage tones in a slim light oak frame, sheer white linen curtains beside the "
    "glazing. Tidy, airy, never cluttered, no dark wood. ")

LICHT = {
    'hell_vormittag': "Bright late-summer morning: direct sunshine streaming into the room, crisp sun patches on the light "
                      "floor, white walls glowing, very bright and airy, clean neutral daylight white balance (no yellow or "
                      "orange cast), lamps off. ",
    'hell_nachmittag': "Bright late-summer afternoon: direct sunshine into the room, clear sun patches on the light floor, "
                       "very bright and airy, clean neutral daylight white balance (no yellow or orange cast), lamps off. ",
    'spaetsommer_mittag': "Bright late-summer midday, clear sky, crisp sunshine, clean neutral white balance. ",
    'morgen': "Bright morning: soft low sun through the glazing, sun patches on the light floor, bright and airy, neutral "
              "daylight white balance, lamps off. ",
    'goldene_stunde': "Bright late afternoon: warm low sun patches on the light floor, the room still bright and white, "
                      "neutral white balance (not yellow), lamps off. ",
    'golden_hour': None,
    'abend': "Evening at blue hour: deep blue dusk sky outside, the interior lit only by the warm 2700 K glow of the paper "
             "lantern pendants and the LED strip under the shelves; white walls stay clean and light, cosy and high-end, "
             "soft realistic reflections of the lights in the glass. ",
    'blaue_stunde': None,
    'tag': "Bright late-summer daylight, soft sun, neutral white balance. ",
}
LICHT['golden_hour'] = LICHT['goldene_stunde']; LICHT['blaue_stunde'] = LICHT['abend']

DETAIL = ("Detail shot in the style of a high-end interior magazine: shallow depth of field exactly as in image 1 (sharp "
          "subject, softly blurred background), few deliberately placed objects, refined composition. ")

TERRASSE = ("Roof terrace of a high-end penthouse: large-format light stone tiles, planters with lush grasses, lavender and "
            "olive trees, an outdoor lounge with cushions in sand and terracotta tones, lanterns and candles, Viennese "
            "rooftops around. ")

AUSSEN = ("Everything seen through the windows and beyond the railing is surveyed and must stay exactly as in image 1: "
          "neighbouring facades, roofs, chimneys and any high-rise keep their exact outline, height, position and facade "
          "colour; do not add, remove, enlarge, reshape or invent any building or tower, only give them realistic materials "
          "(Viennese render facades, grey and red tiled roofs, glass and stone), slightly overexposed as in real interior "
          "photography so the room stays the focus. ")
TRIIIPLE = ("The nearby high-rise visible through the glass is the TrIIIple tower: keep its exact outline; burgundy-red "
            "facade behind continuous frameless glass balcony bands, with the side steps per height zone exactly as in image 1. ")
SPERRE = ("SKYLINE LOCK: the distant skyline stays exactly as flat and sparse as in image 1: do not add any tower, high-rise, "
          "dome, gasometer, chimney, TV tower, hills or mountains that image 1 does not show. ")
PERSONEN = ("The grey placeholder figures in image 1 become one or two real, relaxed, stylish people in natural linen and "
            "knit clothing at exactly the placeholder positions and sizes (e.g. at the island with a glass of wine, on the "
            "sofa with a book); seen from the side or behind, no recognisable faces, natural poses. ")
OHNE_PERSONEN = "No people. "
FUSS = ("Editorial interior photograph for a luxury real estate brochure: refined muted palette, soft natural contrast, "
        "lifted shadows, fine textures (stone veining, oak grain, boucle loops, rice paper, linen, wool), realistic "
        "reflections, vertical lines perfectly straight, no HDR, no readable text, no logos, no brand names, no watermark.")
STIL2 = ("Image 2 is the interior designer's visualisation of this penthouse: use it only as the reference for material "
         "quality, bright white palette, kitchen and styling mood; never copy its layout, windows, camera or furniture positions, "
         "and do not add its armchair. ")

def prompt(d, name):
    l = licht(d, name)
    pent = name.startswith(('top23_2', 'top26_2'))
    terr = 'terrasse_tag' in name or 'terrasse_abend' in name or name.endswith('terrasse_hst')
    p = KOPF + (PENTHAUS if pent else DG)
    if pent:
        p += STIL2
    p += (TERRASSE if terr else EINRICHTUNG)
    if name.startswith('top26_2_b'):
        p += ("Furniture layout as in image 1: kitchen run under the roof windows, a cooking island in front of it, the "
              "dining table in front of the island, TV on the wall towards the lift with the sofa facing it. ")
    p += LICHT.get(l) or LICHT['hell_vormittag']
    if re.search(r'_detail|essplatz_', name):
        p += DETAIL
    p += AUSSEN + (TRIIIPLE if triiiple(name) else '') + SPERRE
    p += PERSONEN if 'personen' in name else OHNE_PERSONEN
    return p + FUSS

if __name__ == '__main__':
    d = sys.argv[1]
    print(json.dumps({n: prompt(d, n) for n in sys.argv[2:]}, ensure_ascii=False, indent=1))
