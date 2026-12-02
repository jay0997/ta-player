#!/bin/bash
# publish.sh <slug>: copy data.json + eq.bin to the repo under archive/<id>/, save picks/turns/meta, commit, push
set -e; S=$1; R=/home/claude/ta-player; ID=$(python3 -c "import json;print(json.load(open('$S/meta.json'))['id'])")
mkdir -p $R/archive/$ID $R/tools/archive/$S
cp $S/data.json $S/eq.bin $R/archive/$ID/
for f in meta.json turns.py picks.py; do [ -f $S/$f ] && cp $S/$f $R/tools/archive/$S/; done
cd $R && git add -A archive/$ID tools/archive/$S && git commit -qm "Words pass: $S

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01J6G311ZnPYEE8u7YmyyqUD" && git -c push.negotiate=true push -q origin main && echo pushed $ID
