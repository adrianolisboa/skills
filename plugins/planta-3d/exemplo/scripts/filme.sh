#!/bin/bash
# Filme final: um plano por vez, 1080x810, 24 quadros por segundo. Se parar, rodar de novo continua de onde parou.
cd "$(dirname "$0")/.." || exit 1
[ -f renders/filme-final.blend ] || cp renders/casa.blend renders/filme-final.blend
for p in 1_planta 2_entrada 3_cozinha 4_filtro 5_quarto 6_escritorio 7_banheiro 8_fim; do
  for t in 1 2 3; do   # tenta de novo se o Blender cair no meio
    blender -b renders/filme-final.blend -P scripts/film.py -- $p 1080 48 1 2>&1 | grep --line-buffered -E "QUADRO|PLANO|Error|line " | tee renders/ultimo.log
    grep -q "^PLANO $p" renders/ultimo.log && break
  done
done
[ -f renders/parede_preta/feito ] || { PAREDE_PRETA=1 blender -b renders/filme-final.blend -P scripts/film.py -- 1_planta 1080 48 1 2>&1 | grep -E 'PLANO|Error|line '; python3 scripts/emenda.py; }
n=$(ls renders/filme_1080/*/*.png | wc -l | tr -d ' '); echo "TOTAL $n quadros"
[ "$n" = 821 ] || { echo "FALTAM quadros"; exit 1; }
# tira as manchas que mudam de quadro para quadro (precisa de renders/.venv com opencv e OpenEXR)
for p in 1_planta 2_entrada 3_cozinha 4_filtro 5_quarto 6_escritorio 7_banheiro 8_fim; do
  [ "$(ls renders/firme_1080/$p 2>/dev/null | wc -l)" -eq "$(ls renders/filme_1080/$p | wc -l)" ] && continue
  [ -f renders/fundo_1080/$p/cameras.json ] || FUNDO=1 blender -b renders/filme-final.blend -P scripts/film.py -- $p 1080 48 1 2>&1 | grep -E 'PLANO|Error|line '
  renders/.venv/bin/python scripts/estabiliza.py 1080 6 $p && renders/.venv/bin/python scripts/mede_mancha.py 1080 $p renders/filme_1080 renders/firme_1080; rm -rf renders/fundo_1080/$p
done
cat renders/firme_1080/*/*.png | ffmpeg -v error -y -f image2pipe -framerate 24 -c:v png -i - -vf format=yuv420p -c:v libx264 -crf 14 -preset slow -movflags +faststart renders/filme.mp4
f=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 renders/filme.mp4); echo "$f quadros no filme"
[ "$f" = 821 ] && echo FILME PRONTO
