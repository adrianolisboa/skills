"""Folha com os quadros de um teste. Uso: tira.py saida.png pasta colunas"""
import glob, sys
from PIL import Image
f = sorted(glob.glob(sys.argv[2] + '/*/*.png')); n = int(sys.argv[3]); im = Image.new('RGB', (n * 400, ((len(f) + n - 1) // n) * 300))
for i, p in enumerate(f): im.paste(Image.open(p).convert('RGB').resize((400, 300)), (i % n * 400, i // n * 300))
im.save(sys.argv[1]); print(len(f), 'quadros')
