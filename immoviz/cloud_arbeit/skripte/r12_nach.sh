#!/bin/bash
# Nachbearbeitung Noma Runde 12: schutz ki_verzogen; $1 Variante, dann Namen (top24_eingang_weit, ...)
V=${1:-a}; shift
cd /home/user/unio-immoviz
D=immoviz/projects/noma-shg13/renders/${INNEN:-r12h_4k}
H=/tmp/claude-0/noma_r12/hf
for name in "$@"; do
  ki=$H/ki/${name}_$V.png
  render=$D/${name}_final.jpg
  e=$(ls -d $D/*_ebenen | grep -E "/${name}_(hell_vormittag|hell_nachmittag|morgen|goldene_stunde|abend|blaue_stunde|golden_hour|tag|spaetsommer[a-z_]*)_ebenen$" | head -1)
  [ -z "$e" ] && { echo "$name keine Ebenen"; continue; }
  case $name in *terrasse_tag|*terrasse_abend|*terrasse_hst) ohne="";; *) ohne="--ohne fenster_glas";; esac
  .venv-immoviz/bin/python immoviz/immoviz.py schutz --render $render --ki $ki --ebenen $e --ohne-vordergrund --modus ki_verzogen $ohne --out $H/out/${name}_$V.jpg > $H/out/${name}_$V.log 2>&1 || { echo "$name FEHLER"; tail -3 $H/out/${name}_$V.log; continue; }
  python3 -c "
import json; d=json.load(open('$H/out/${name}_$V.json')); a=d.get('abweichung',{})
print('$name', 'M', d['ausrichtung']['massstab_ki_zu_render'], 'S%', d['ausrichtung']['schiebung_prozent'], 'Kanten%', a.get('anteil_architekturkanten_prozent'), 'p90', a.get('p90_4k_px'))"
done
