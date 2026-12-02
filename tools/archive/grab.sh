#!/bin/bash
# grab.sh <slug> <fromMs> <toMs>: assemble the TA.part() tool-result files saved between those times
S=$1; A=$2; B=$3; F=()
for f in /tmp/claude-tool-results/*/mcp-remote-devices-Claude_Browser__javascript_tool-*.txt; do
  t=$(basename $f | sed -E 's/.*javascript_tool-([0-9]+)-.*/\1/'); [ $t -ge $A ] && [ $t -le $B ] && F+=($f)
done
mkdir -p $S && python3 assemble.py $S "${F[@]}"
