#!/bin/bash
# Nachbearbeitung Wimmergasse r10: schutz ki_verzogen; $1 = Renderordner (r8_kreuzung|r10_aussen), dann name:variante ...
D=immoviz/projects/wimmergasse-20/renders/$1; shift
cd /home/user/unio-immoviz
for nv in "$@"; do
  name=${nv%%:*}; V=${nv##*:}
  ki=/tmp/claude-0/wim/ki/${name}_$V.png
  .venv-immoviz/bin/python immoviz/immoviz.py schutz --render $D/wimmergasse-20_${name}_final.jpg --ki $ki --ebenen $D/${name}_ebenen --ohne-vordergrund --modus ki_verzogen --out /tmp/claude-0/wim/out/${name}_$V.jpg > /tmp/claude-0/wim/out/${name}_$V.log 2>&1 || { echo "$name FEHLER"; tail -3 /tmp/claude-0/wim/out/${name}_$V.log; continue; }
  python3 -c "
import json; d=json.load(open('/tmp/claude-0/wim/out/${name}_$V.json')); a=d.get('abweichung',{})
print('$name $V', 'M', d['ausrichtung']['massstab_ki_zu_render'], 'S%', d['ausrichtung']['schiebung_prozent'], 'Kanten%', a.get('anteil_architekturkanten_prozent'), 'p90', a.get('p90_4k_px'))"
done
