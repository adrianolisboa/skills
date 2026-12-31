"""Tira as manchas que mudam de quadro para quadro. A cena é parada e a câmera é conhecida: cada pixel é
procurado nos quadros vizinhos pela posição no espaço, e a média dos vizinhos substitui a mancha.
Uso: estabiliza.py <largura> <raio> plano...   lê renders/filme_L e renders/fundo_L, grava renders/firme_L"""
import sys, os, json, glob, numpy as np, cv2, OpenEXR
from multiprocessing import Pool
cv2.setNumThreads(2); L = int(sys.argv[1]); RAIO = int(sys.argv[2]); LIM = 13.; INICIO = {'1_planta': 67}   # antes disso a casa ainda está crescendo
def ler(p, f): return cv2.imread(f'renders/filme_{L}/{p}/{f:04d}.png').astype(np.float32)
def fundo(p, f): return np.minimum(next(iter(OpenEXR.File(f'renders/fundo_{L}/{p}/{f:04d}.exr').parts[1].channels.values())).pixels.astype(np.float32), 2000)
def baixa(a, s): return cv2.GaussianBlur(a, (0, 0), s)
def trecho(arg):
    p, a, b, N = arg; cams = {f: (np.array(m), l) for f, m, l in json.load(open(f'renders/fundo_{L}/{p}/cameras.json'))}; cache = {}; antes = depois = 0
    def q(f):
        if f not in cache:
            i = ler(p, f); cache[f] = (i, fundo(p, f), baixa(i, 4))
            for k in [k for k in cache if k < f - 2 * RAIO - 1]: del cache[k]
        return cache[f]
    os.makedirs(f'renders/firme_{L}/{p}', exist_ok=True)
    i0 = INICIO.get(p, 0)
    for f in range(a, b):
        if f < i0: cv2.imwrite(f'renders/firme_{L}/{p}/{f:04d}.png', ler(p, f).astype(np.uint8)); continue
        for g in range(max(i0, f - RAIO), min(N, f + RAIO + 1)): q(g)
        I, Z, B = q(f); h, w = Z.shape; M, lens = cams[f]; fx = lens / 36 * w; u, v = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5)
        P = np.stack([(u - w / 2) / fx * Z, -(v - h / 2) / fx * Z, -Z, np.ones_like(Z)], -1) @ M.T; soma = I.copy(); peso = np.ones((h, w), np.float32)
        for g in range(max(i0, f - RAIO), min(N, f + RAIO + 1)):
            if g == f: continue
            J, ZJ, BJ = q(g); c = P @ np.linalg.inv(cams[g][0]).T; d = np.maximum(-c[..., 2], 1e-3); x = (c[..., 0] / d * fx + w / 2 - .5).astype(np.float32); y = (-c[..., 1] / d * fx + h / 2 - .5).astype(np.float32)
            ok = (x > 0) & (y > 0) & (x < w - 1) & (y < h - 1) & (np.abs(cv2.remap(ZJ, x, y, cv2.INTER_NEAREST) - d) < .012 * d + .01)
            dif = np.abs(cv2.remap(BJ, x, y, cv2.INTER_LINEAR) - B).max(-1); k = ok * np.exp(-(dif / LIM) ** 2) * np.exp(-.5 * ((g - f) / (RAIO * .7)) ** 2)
            soma += cv2.remap(J, x, y, cv2.INTER_CUBIC) * k[..., None]; peso += k
        D = baixa(soma / peso[..., None] - I, 1.0)   # corrige a mancha sem amaciar o detalhe
        cv2.imwrite(f'renders/firme_{L}/{p}/{f:04d}.png', np.clip(I + D + .5, 0, 255).astype(np.uint8))
    return b - a
if __name__ == '__main__':
    for p in sys.argv[3:]:
        N = len(glob.glob(f'renders/filme_{L}/{p}/*.png')); n = 4; e = [round(N * k / n) for k in range(n + 1)]
        with Pool(n) as o: print(p, sum(o.map(trecho, [(p, e[k], e[k + 1], N) for k in range(n)])), 'quadros', flush=True)
