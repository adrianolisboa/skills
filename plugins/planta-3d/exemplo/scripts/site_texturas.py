"""Texturas que no Blender são contas viram imagens que se repetem. Grava em renders/site/tex."""
import json, os, numpy as np
from PIL import Image
from scipy.spatial import cKDTree
os.makedirs('renders/site/tex', exist_ok=True); rng = np.random.default_rng(52)
srgb = lambda a: (np.where(a <= .0031308, a * 12.92, 1.055 * np.clip(a, 0, None) ** (1 / 2.4) - .055).clip(0, 1) * 255 + .5).astype(np.uint8)
def salva(n, k, a): Image.fromarray(a).save(f'renders/site/tex/{n}_{k}.png')
def normal(n, h, forca):
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * forca; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * forca; v = np.dstack([-dx, dy, np.ones_like(h)]); v /= np.linalg.norm(v, axis=2, keepdims=True); salva(n, 'nor', ((v * .5 + .5) * 255 + .5).astype(np.uint8))
def azulejo(nome, cor, junta, w, h, gap, rough, nx, ny, px=1024):
    """nx por ny peças por imagem; a UV do modelo é dividida por (nx*w, ny*h)."""
    W = px; H = round(px * ny * h / (nx * w)); H = 2 ** round(np.log2(H)); x = (np.arange(W) + .5) / W * nx; y = (np.arange(H) + .5) / H * ny; X, Y = np.meshgrid(x, y)
    fx = np.minimum(X % 1, 1 - X % 1) * w; fy = np.minimum(Y % 1, 1 - Y % 1) * h; d = np.minimum(fx, fy); m = 1 - np.clip((d - gap * .7) / (gap * .5), 0, 1)
    tom = 1 - .12 * rng.random((ny, nx)); t = tom[Y.astype(int), X.astype(int)]; c = np.array(cor)[None, None] * t[..., None]; c = c * (1 - m[..., None]) + np.array(junta) * m[..., None]
    salva(nome, 'diff', srgb(c)[::-1]); salva(nome, 'rough', ((rough + (.8 - rough) * m) * 255).astype(np.uint8)[::-1]); normal(nome, (1 - m)[::-1], .9)
azulejo('azulejo_ban', (.47, .54, .45), (.62, .60, .55), .075, .225, .0025, .14, 12, 4); azulejo('azulejo', (.72, .71, .66), (.52, .50, .46), .10, .10, .003, .18, 8, 8); azulejo('piso_ban', (.40, .42, .40), (.5, .49, .46), .20, .20, .003, .3, 6, 6); azulejo('piso_var', (.50, .42, .34), (.38, .35, .31), .30, .30, .004, .5, 4, 4)
# granilite: 60 cm que se repetem, com lascas de três tamanhos
n = 1024; L = .6; g = (np.arange(n) + .5) / n * L; P = np.stack(np.meshgrid(g, g), -1).reshape(-1, 2); cor = np.tile(np.array([.74, .72, .68]), (n * n, 1))
for e, th, cs in zip((62, 105, 210), (.30, .30, .33), [((.10, .095, .09), (.42, .24, .15), (.55, .50, .44)), ((.33, .17, .10), (.16, .15, .14), (.88, .86, .82)), ((.45, .42, .38), (.12, .11, .10), (.60, .36, .22))]):
    k = round(L * e); pts = (np.stack(np.meshgrid(np.arange(k), np.arange(k)), -1).reshape(-1, 2) + rng.random((k * k, 2))) / k * L % L; d, i = cKDTree(pts, boxsize=L).query(P); r = rng.random(k * k) * th / e * 1.5; on = d < r[i]; cc = np.array(cs)[rng.integers(0, 3, k * k)]; cor[on] = cc[i[on]]
salva('granilite', 'diff', srgb(cor.reshape(n, n, 3)))
json.dump({'azulejo_ban': [.9, .9], 'azulejo': [.8, .8], 'piso_ban': [1.2, 1.2], 'piso_var': [1.2, 1.2], 'granilite': [.6, .6]}, open('renders/site/tex/tamanho.json', 'w'))
