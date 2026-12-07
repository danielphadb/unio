#!/bin/bash
# Wartet bis zu 2 h auf neue Mac-Renders (r12h_4k, r13_tapete, r11_fern) oder eine Nachricht an cloud-neu.
cd /home/user/unio-immoviz
git fetch -q origin claude/elegant-euler-opd1o5 2>/dev/null; start=$(git rev-parse FETCH_HEAD)
m0=$(git show $start:immoviz/SITZUNGEN.md | grep -c '^- an cloud-neu')
for i in $(seq 1 23); do
  if git fetch -q origin claude/elegant-euler-opd1o5 2>/dev/null && git rev-parse -q --verify FETCH_HEAD >/dev/null; then
    r=$(git log --oneline --author=danielphadb $start..FETCH_HEAD -- immoviz/projects/noma-shg13/renders/r12h_4k immoviz/projects/noma-shg13/renders/r13_tapete immoviz/projects/wimmergasse-20/renders/r11_fern | wc -l)
    m=$(git show FETCH_HEAD:immoviz/SITZUNGEN.md | grep -c '^- an cloud-neu')
    echo "$(date +%H:%M) renders=$r nachrichten=$m/$m0"
    if [ "$r" -ge 1 ] || [ "$m" -gt "$m0" ]; then echo NEU; git log --format='%h %an %s' $start..FETCH_HEAD | head; exit 0; fi
  else echo "$(date +%H:%M) github nicht erreichbar"; fi
  sleep 300
done
echo ZEITLIMIT
