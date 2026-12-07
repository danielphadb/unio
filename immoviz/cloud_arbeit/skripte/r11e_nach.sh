#!/bin/bash
# Nachbearbeitung Noma Runde 11: schutz ki_verzogen; $1 Variante, dann Namen (top24_wohnzimmer, dachterrasse_23_hof, ...)
V=${1:-a}; shift
cd /home/user/unio-immoviz
R=immoviz/projects/noma-shg13/renders
H=/tmp/claude-0/noma_r11/hf
for name in "$@"; do
  ki=$H/ki/${name}_$V.png
  if [[ $name == dachterrasse_* ]]; then
    case $name in *blaue_stunde) base=${name%_blaue_stunde}; licht=blaue_stunde;; *) base=$name; licht=golden_hour;; esac
    render=$R/${DACH:-r11d_dach}/noma-shg13_${base}_${licht}_final.jpg; e=$R/${DACH:-r11d_dach}/${base}_${licht}_ebenen; ohne=""
  else
    D=$R/r11_innen; [ -n "$INNEN" ] && D=$R/$INNEN
    render=$D/${name}_final.jpg; e=$(ls -d $D/${name}_*_ebenen | grep -E "${name}_(morgen|blaue_stunde|spaetsommer_mittag|spaetsommer)_ebenen$" | head -1)
    case $name in *terrasse_hst|*terrasse_abend) ohne="";; *) ohne="--ohne fenster_glas";; esac
  fi
  .venv-immoviz/bin/python immoviz/immoviz.py schutz --render $render --ki $ki --ebenen $e --ohne-vordergrund --modus ki_verzogen $ohne --out $H/out/${name}_$V.jpg > $H/out/${name}_$V.log 2>&1 || { echo "$name FEHLER"; tail -3 $H/out/${name}_$V.log; continue; }
  python3 -c "
import json; d=json.load(open('$H/out/${name}_$V.json')); a=d.get('abweichung',{})
print('$name', 'M', d['ausrichtung']['massstab_ki_zu_render'], 'S%', d['ausrichtung']['schiebung_prozent'], 'Kanten%', a.get('anteil_architekturkanten_prozent'), 'p90', a.get('p90_4k_px'))"
done
