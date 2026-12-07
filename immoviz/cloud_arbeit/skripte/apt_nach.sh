#!/bin/bash
# Nachbearbeitung APT. 06: schutz ki_verzogen je Bild; Bad ohne fenster_glas (Duschwand)
V=${1:-a}; shift
cd /home/user/unio-immoviz
D=immoviz/projects/noma-shg13/renders/r10_apartments
for name in "$@"; do
  ki=/tmp/claude-0/apt/ki/${name}_$V.png
  [ -f "$ki" ] || { echo "$name fehlt"; continue; }
  e=$(ls -d $D/${name}_*_ebenen | head -1)
  # Ebenenordner eindeutig: name + licht (bett vs bett_abend, gesamt vs gesamt_morgen)
  for c in $D/${name}_spaetsommer_ebenen $D/${name}_blaue_stunde_ebenen $D/${name}_morgen_ebenen; do [ -d "$c" ] && e=$c; done
  ohne="--ohne fenster_glas"   # Innenraum: Fensterausblick aus der KI (Render-Glas wirkt flach, Spiegelungen)
  .venv-immoviz/bin/python immoviz/immoviz.py schutz --render $D/${name}_final.jpg --ki $ki --ebenen $e --ohne-vordergrund --modus ki_verzogen $ohne --out /tmp/claude-0/apt/out/${name}_$V.jpg > /tmp/claude-0/apt/out/${name}_$V.log 2>&1 || { echo "$name FEHLER"; tail -3 /tmp/claude-0/apt/out/${name}_$V.log; continue; }
  python3 -c "
import json; d=json.load(open('/tmp/claude-0/apt/out/${name}_$V.json')); a=d.get('abweichung',{})
print('$name', '$(basename $e)', 'M', d['ausrichtung']['massstab_ki_zu_render'], 'S%', d['ausrichtung']['schiebung_prozent'], 'Kanten%', a.get('anteil_architekturkanten_prozent'), 'p90', a.get('p90_4k_px'))"
done
