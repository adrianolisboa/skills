"""Mistura, em 10 quadros, a parede cortada (preta) com a parede pronta (branca), para a troca não piscar."""
import os, numpy as np
from PIL import Image
A, B = 'renders/filme_1080/1_planta/', 'renders/parede_preta/'
if not os.path.exists(B + 'feito'):
    for k, f in enumerate(range(57, 67)):
        t = (k + 1) / 11; t = t * t * (3 - 2 * t); a, b = (np.asarray(Image.open(d + f'{f:04d}.png').convert('RGB'), np.float32) for d in (A, B))
        Image.fromarray((b * (1 - t) + a * t + .5).astype(np.uint8)).save(A + f'{f:04d}.png')
    open(B + 'feito', 'w').close(); print('emenda feita')
