"""Mapa do chão por onde dá para andar, em quadrados de 5 cm. blender -b renders/site/site.blend -P scripts/site_chao.py"""
import bpy, json, base64, os
import numpy as np
P, X0, Y0, X1, Y1, RAIO = .05, -2.75, -.2, 8.6, 8.4, .16; W, H = round((X1 - X0) / P), round((Y1 - Y0) / P); rng = np.random.default_rng(1); oc = np.zeros((H, W), bool)
for o in bpy.data.objects:
    if not o.get('tipo') or o['grupo'] == 'porta': continue
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); t = np.empty(n * 3, np.int32); me.loop_triangles.foreach_get('vertices', t); mi = np.empty(n, np.int32); me.loop_triangles.foreach_get('material_index', mi); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)[t].reshape(n, 3, 3)
    pano = [i for i, s in enumerate(o.material_slots) if s.material and s.material.name in ('voal', 'linho') and o['tipo'] != 'luz']; k = ~np.isin(mi, pano) & (v[:, :, 2].max(1) > .10) & (v[:, :, 2].min(1) < 1.75); v = v[k]
    a = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) / 2; q = np.maximum(1, np.ceil(a * 3000)).astype(int); i = np.repeat(np.arange(len(v)), q); r = np.sqrt(rng.random(len(i)))[:, None]; s = rng.random(len(i))[:, None]; p = v[i, 0] * (1 - r) + v[i, 1] * r * (1 - s) + v[i, 2] * r * s
    p = p[(p[:, 2] > .10) & (p[:, 2] < 1.75)]; x = ((p[:, 0] - X0) / P).astype(int); y = ((p[:, 1] - Y0) / P).astype(int); m = (x >= 0) & (x < W) & (y >= 0) & (y < H); oc[y[m], x[m]] = True
R = int(RAIO / P); g = np.zeros_like(oc)
for i in range(-R, R + 1):
    for j in range(-R, R + 1):
        if i * i + j * j <= R * R + .5: g |= np.roll(np.roll(oc, i, 0), j, 1)
livre = ~g; ini = (int((3.2 - Y0) / P), int((-1.95 - X0) / P)); vis = np.zeros_like(livre); f = [ini]; vis[ini] = True   # só vale o chão ligado à entrada
while f:
    y, x = f.pop()
    for a, b in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if 0 < a < H - 1 and 0 < b < W - 1 and livre[a, b] and not vis[a, b]: vis[a, b] = True; f.append((a, b))
os.makedirs('site/public/casa', exist_ok=True); json.dump({'x0': X0, 'y0': Y0, 'p': P, 'w': W, 'h': H, 'd': base64.b64encode(vis.astype(np.uint8).tobytes()).decode()}, open('site/public/casa/chao.json', 'w'))
for y in range(H - 1, -1, -3): print('CHAO', ''.join('.' if vis[y, x] else ('#' if oc[y, x] else ' ') for x in range(0, W, 2)))
