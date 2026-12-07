#!/bin/bash
# r12_laden.sh <variante> name=stempel_jobid ...   (stempel z.B. 20261125_231557)
V=$1; shift; B=https://d8j0ntlcm91z4.cloudfront.net/user_3Ez8E638Ul09GwvORv6Cds0K89F
for a in "$@"; do n=${a%%=*}; t=${a#*=}; curl -s -o /tmp/claude-0/noma_r12/hf/ki/${n}_$V.png "$B/hf_$t.png" && echo "$n ok $(stat -c %s /tmp/claude-0/noma_r12/hf/ki/${n}_$V.png)"; done
