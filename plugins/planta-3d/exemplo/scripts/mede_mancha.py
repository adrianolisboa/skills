"""Quanto cada pixel muda entre quadros vizinhos depois de alinhar pela câmera. Uso: mede_mancha.py L plano pasta..."""
import sys, json, numpy as np, cv2; sys.argv, A = [sys.argv[0], sys.argv[1], '1'], sys.argv; sys.path.insert(0, 'scripts')
import estabiliza as e
p = A[2]; cams = {f: (np.array(m), l) for f, m, l in json.load(open(f'renders/fundo_{e.L}/{p}/cameras.json'))}; N = len(cams)
for pasta in A[3:]:
    r = []; alt = []
    for f in range(N // 4, N - 2, max(1, N // 8)):
        Z, ZJ = e.fundo(p, f), e.fundo(p, f + 1); h, w = Z.shape; M, l = cams[f]; fx = l / 36 * w; u, v = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5)
        c = np.stack([(u - w / 2) / fx * Z, -(v - h / 2) / fx * Z, -Z, np.ones_like(Z)], -1) @ M.T @ np.linalg.inv(cams[f + 1][0]).T; d = np.maximum(-c[..., 2], 1e-3); x = (c[..., 0] / d * fx + w / 2 - .5).astype(np.float32); y = (-c[..., 1] / d * fx + h / 2 - .5).astype(np.float32)
        a, b = (cv2.imread(f'{pasta}/{p}/{k:04d}.png').astype(np.float32) for k in (f, f + 1)); ok = (x > 0) & (y > 0) & (x < w - 1) & (y < h - 1) & (np.abs(cv2.remap(ZJ, x, y, 0) - d) < .012 * d + .01)
        D = np.abs(e.baixa(cv2.remap(b, x, y, cv2.INTER_CUBIC) - a, 4)).max(-1); r.append((np.median(D[ok]), np.percentile(D[ok], 90))); alt.append(cv2.Laplacian(a, cv2.CV_32F).std())
    print(f'{p:14s} {pasta:22s} mancha mediana %.2f p90 %.2f' % tuple(np.mean(r, 0)), 'nitidez %.2f' % np.mean(alt))
