#!/bin/bash
# encolhe os glb: junta o que repete, arredonda as posições e comprime
cd "$(dirname "$0")/.."; mkdir -p site/public/casa/glb; export G="$PWD/site/node_modules/.bin/gltf-transform"
um() { n=$(basename "$1"); t=renders/site/glb/_$n; "$G" weld "$1" "$t" >/dev/null 2>&1 && "$G" meshopt "$t" "site/public/casa/glb/$n" --level high --quantization-volume scene --quantize-position 16 --quantize-texcoord 14 --quantize-color 8 --quantize-normal 10 >/dev/null 2>&1 || echo "FALHOU $n"; rm -f "$t"; }; export -f um
ls renders/site/glb/[a-z]*.glb | xargs -P 3 -I{} bash -c 'um {}'; du -ch site/public/casa/glb/*.glb | sort -h | tail -12
