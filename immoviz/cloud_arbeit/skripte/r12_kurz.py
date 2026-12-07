#!/usr/bin/env python3
"""Kompakte Prompts r12h (gleiche Inhalte, kuerzer). Aufruf: r12_kurz.py <render_dir> name..."""
import json, sys, re, os
sys.path.insert(0, '/tmp/claude-0/skripte')
import importlib.util
spec = importlib.util.spec_from_file_location('p', '/tmp/claude-0/skripte/r12_prompts.py'); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
K = ("Pixel-aligned photorealistic retouch of image 1 (3D render of an apartment interior): same camera, lens, crop; every wall, "
     "door, window, kitchen unit, lamp and furniture piece stays at exactly the same position and size; add, move or remove nothing, no new plants or objects. ")
FARBE = ("Bright, white, light-flooded high-end Japandi interior like a luxury developer brochure: pure soft white walls and "
         "ceiling, light natural oak floor, light stone with soft grey veining, white flush doors with black handles, cream "
         "teddy boucle on the curved kidney sofa and pouf, white rice-paper lanterns (off in daylight), light oak table, linen, "
         "wool rug, green plants as accent; white balance neutral to very slightly warm, never yellow, peach or bluish. ")
LICHT = {'hell_vormittag': "Late-summer morning sun streams in with crisp sun patches on the floor, very bright and airy. ",
         'hell_nachmittag': "Late-summer afternoon sun streams in with crisp sun patches, very bright and airy. ",
         'spaetsommer_mittag': "Bright late-summer midday, crisp sunshine. ",
         'abend': "Blue hour: deep blue dusk outside, interior lit only by the warm 2700 K glow of the paper lanterns and LED strips, white walls stay clean, cosy and high-end. "}
AUSSEN = ("Views outside stay exactly as in image 1: every building, roof and tower keeps its outline, height and position; invent "
          "no tower, high-rise, dome, gasometer, chimney or hills; render real Viennese facades and tiled roofs, slightly overexposed. ")
TRI = "The nearby tower is TrIIIple: burgundy facade behind frameless glass balcony bands, outline exactly as in image 1. "
DET = "Magazine detail shot: keep the shallow depth of field of image 1, sharp subject, softly blurred background. "
PERS = "Turn the grey placeholder figures into one or two relaxed stylish people in linen at exactly those positions, seen from side or behind, no recognisable faces. "
STIL2 = "Image 2 is the interior designer's visualisation: use only its material quality and mood, never its layout or furniture positions. "
TERR = "Penthouse roof terrace: light stone tiles, lush planters with grasses, lavender and olive trees, outdoor lounge in sand tones. "
FUSS = "Editorial interior photography, fine real textures, soft natural contrast, verticals straight, no HDR, no text, no logos, no watermark."
def prompt(d, n):
    l = P.licht(d, n); p = K + (TERR if re.search(r'terrasse_(tag|abend|hst)', n) else FARBE)
    if n.startswith(('top23_2', 'top26_2')): p += STIL2
    p += LICHT.get(l, LICHT['hell_vormittag'])
    if re.search(r'_detail|essplatz_', n): p += DET
    p += AUSSEN + (TRI if P.triiiple(n) else '')
    p += PERS if 'personen' in n else 'No people. '
    return p + FUSS
if __name__ == '__main__':
    d = sys.argv[1]; print(json.dumps({n: prompt(d, n) for n in sys.argv[2:]}, ensure_ascii=False, indent=1))
