#!/bin/bash
# preview.sh <versao> <largura> <amostras> camera...   um render por vez, para não disputar memória
v=$1; w=$2; n=$3; shift 3; for c in "$@"; do blender -b renders/casa.blend -P scripts/shot.py -- $c renders/${v}_$c.png $w $n 2>&1 | grep -E "RENDER|Error|line "; done
