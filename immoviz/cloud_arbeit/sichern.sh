#!/bin/bash
# Sichert die Arbeitsdateien der Cloud-Sitzung aus /tmp/claude-0 nach immoviz/cloud_arbeit/ (nur Text, keine Geheimnisse).
# Aufruf aus der Repo-Wurzel: bash immoviz/cloud_arbeit/sichern.sh  (danach committen und pushen)
set -e
Q=/tmp/claude-0; Z="$(cd "$(dirname "$0")" && pwd)"
[ -d "$Q" ] || { echo "nichts zu sichern ($Q fehlt)"; exit 0; }
L=$(mktemp)
( cd "$Q" && find . -type f \( -name '*.py' -o -name '*.sh' -o -name '*.json' -o -name '*.txt' -o -name '*.md' -o -name '*.yaml' \) \
    -not -path './-home-user-*' -not -path '*/__pycache__/*' -not -path './noma_plan/*' -not -path './drive_ref/*' \
    -not -path './zipbau*' -not -name '*urls.txt' -not -name 'up.txt' -not -name 'cache-break-state*' \
    -not -name 'bk_*.json' -not -name 'ph_models.json' -not -name '*_komponenten.json' -size -2M ) > "$L"
# Schutz: Dateien mit Schlüsseln, signierten Upload-Links oder Drive-Links nie sichern
( cd "$Q" && xargs -a "$L" grep -lE 'AIza[0-9A-Za-z_-]{20}|X-Amz-Security-Token|Signature=|drive\.google\.com|docs\.google\.com|ghp_[0-9A-Za-z]{20}' 2>/dev/null ) > "$L.raus" || true
grep -vxFf "$L.raus" "$L" > "$L.ok" || true
( cd "$Q" && tar -cf - -T "$L.ok" ) | tar -xf - -C "$Z"
echo "gesichert: $(wc -l < "$L.ok") Dateien, ausgelassen wegen Geheimnis: $(wc -l < "$L.raus")"
rm -f "$L" "$L.raus" "$L.ok"
