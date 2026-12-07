#!/bin/bash
# Nachbearbeitung Runde 10: je Bild schutz --modus ki_verzogen
V=${1:-a}
cd /home/user/unio-immoviz
D=immoviz/projects/noma-shg13/renders/r10_terrassen
while read name render ebenen; do
  ki=/tmp/claude-0/r10b/ki/${name}_$V.png
  [ -f "$ki" ] || { echo "$name fehlt"; continue; }
  .venv-immoviz/bin/python immoviz/immoviz.py schutz --render $D/$render --ki $ki --ebenen $D/$ebenen --ohne-vordergrund --modus ki_verzogen --out /tmp/claude-0/r10b/out/${name}_$V.jpg > /tmp/claude-0/r10b/out/${name}_$V.log 2>&1
  python3 -c "
import json; d=json.load(open('/tmp/claude-0/r10b/out/${name}_$V.json')); a=d.get('abweichung',{})
print('$name', 'Massstab', d['ausrichtung']['massstab_ki_zu_render'], 'Schieb%', d['ausrichtung']['schiebung_prozent'], 'Abw>6px %Schutz', a.get('anteil_schutz_prozent'), 'p90', a.get('p90_4k_px'))"
done <<'L'
top3_terrasse_garten noma-shg13_top3_terrasse_garten_spaetsommer_final.jpg top3_terrasse_garten_spaetsommer_ebenen
top4_terrasse_garten noma-shg13_top4_terrasse_garten_spaetsommer_final.jpg top4_terrasse_garten_spaetsommer_ebenen
top3_pergola_detail noma-shg13_top3_pergola_detail_spaetsommer_final.jpg top3_pergola_detail_spaetsommer_ebenen
top4_pergola_detail noma-shg13_top4_pergola_detail_spaetsommer_final.jpg top4_pergola_detail_spaetsommer_ebenen
top03_terrasse_hst top03_terrasse_hst_final.jpg top03_terrasse_hst_spaetsommer_ebenen
top03_terrasse_abend top03_terrasse_abend_final.jpg top03_terrasse_abend_blaue_stunde_ebenen
top04_terrasse_hst top04_terrasse_hst_final.jpg top04_terrasse_hst_spaetsommer_ebenen
top04_terrasse_abend top04_terrasse_abend_final.jpg top04_terrasse_abend_blaue_stunde_ebenen
L
