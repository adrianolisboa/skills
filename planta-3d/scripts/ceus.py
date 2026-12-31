"""Acha no Poly Haven um céu com o sol na altura pedida. Uso: ceus.py <altura em graus> [quantos]
Lê ceus.json, com céus de sol nítido já medidos. "direcao" é onde o sol está na imagem, em graus,
da borda esquerda (0) à direita (360): gire o céu até o sol cair na direção que o sol.py deu.
"""
import json, os, sys
if len(sys.argv) < 2: sys.exit(__doc__)
alvo, n = float(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 6
C = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ceus.json'), encoding='utf-8'))
for k, v in sorted(C.items(), key=lambda i: abs(i[1]['altura'] - alvo))[:n]:
    print(f"{v['altura']:5.1f} graus ({v['altura'] - alvo:+.1f})  direcao {v['direcao']:5.1f}  {k:38} {v['tipo']}")
