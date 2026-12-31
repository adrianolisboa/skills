#!/bin/bash
# monta o site inteiro a partir de renders/casa.blend. O que já foi gravado em renders/site não é refeito.
set -e; cd "$(dirname "$0")/.."; B="blender -b renders/site/site.blend -P"; lim() { grep -E "^(LUZ|SONDA|GLB|LUT|GRUPO|TOTAL)|Error|line [0-9]" || true; }
[ -f renders/site/site.blend ] || blender -b renders/casa.blend -P scripts/site_prepara.py 2>&1 | lim
[ -f renders/site/tex/tamanho.json ] || renders/.venv/bin/python scripts/site_texturas.py
[ -f renders/site/materiais.json ] || $B scripts/site_dump.py 2>&1 | lim
$B scripts/site_luz.py -- 384 2>&1 | lim
[ -f renders/site/sondas/lut.png ] || $B scripts/site_sondas.py -- 2>&1 | lim
$B scripts/site_exporta.py 2>&1 | lim; [ -f site/public/casa/chao.json ] || $B scripts/site_chao.py >/dev/null 2>&1
scripts/site_comprime.sh; renders/.venv/bin/python scripts/site_empacota.py; du -sh site/public/casa
