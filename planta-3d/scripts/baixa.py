"""Baixa do Poly Haven (CC0) o que está em assets.json para a pasta assets/. Pula o que já existe.
Rode da pasta do projeto. Com --lista, só mostra o que falta e o peso.
assets.json: {"modelos": {"nome": "2k"}, "texturas": {"nome": "2k"}, "ceus": {"nome": "4k"}}; cada parte é opcional."""
import json, os, urllib.request, concurrent.futures as cf, sys
UA = {'User-Agent': 'planta-3d'}
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90).read()
A = {'modelos': {}, 'texturas': {}, 'ceus': {}, **json.load(open('assets.json'))}; jobs = []; miss = []
def files(n):
    try: return n, json.loads(get(f'https://api.polyhaven.com/files/{n}'))
    except Exception as e: return n, None
names = list(A['modelos']) + list(A['texturas']) + list(A['ceus'])
with cf.ThreadPoolExecutor(12) as ex: F = dict(ex.map(files, names))
def tem(n, op, r):   # resolução que não existe: usa a maior que não passe da pedida, ou a menor
    if r in op: return op[r]
    k = lambda x: int(x.rstrip('k')); t = sorted(op, key=k); u = [x for x in t if k(x) <= k(r)][-1:] or t[:1]; print(f'{n}: não tem {r}, usei {u[0]}'); return op[u[0]]
def add(u, p, size): jobs.append((u, p, size))
for n, r in A['modelos'].items():
    if not F[n]: miss.append(n); continue
    b = F[n]['blend']; f = tem(n, b, r)['blend']
    add(f['url'], f'assets/models/{n}/{n}.blend', f['size'])
    for p, i in f.get('include', {}).items(): add(i['url'], f'assets/models/{n}/{p}', i['size'])
for n, r in A['texturas'].items():
    if not F[n]: miss.append(n); continue
    for m, o in (('Diffuse', 'diff'), ('Rough', 'rough'), ('nor_gl', 'nor')):
        if m in F[n]: f = tem(n, F[n][m], r)['jpg']; add(f['url'], f'assets/tex/{n}_{o}.jpg', f['size'])
for n, r in A['ceus'].items():
    if not F[n]: miss.append(n); continue
    f = tem(n, F[n]['hdri'], r)['hdr']; add(f['url'], f'assets/hdri/{n}.hdr', f['size'])
todo = [j for j in jobs if not (os.path.exists(j[1]) and os.path.getsize(j[1]) == j[2])]
print(f'{len(jobs)} arquivos, {sum(j[2] for j in jobs)/1e6:.0f} MB; faltam {len(todo)}, {sum(j[2] for j in todo)/1e6:.0f} MB', 'sem achar:', miss)
if '--lista' in sys.argv:
    t = {}
    for u, p, s in jobs: k = p.split('/')[2]; t[k] = t.get(k, 0) + s
    print({k: round(v / 1e6) for k, v in sorted(t.items(), key=lambda x: -x[1])[:25]}); sys.exit()
def dl(j):
    root = os.path.abspath('assets'); p = os.path.abspath(j[1])
    if not p.startswith(root + os.sep): return 'caminho recusado ' + j[1]
    os.makedirs(os.path.dirname(p), exist_ok=True)
    for _ in range(3):
        try:
            b = get(j[0])
            if len(b) == j[2]: open(p, 'wb').write(b); return
        except Exception as e: err = e
    return 'falhou ' + j[1]
with cf.ThreadPoolExecutor(10) as ex: ruim = [r for r in ex.map(dl, todo) if r]
print('\n'.join(ruim + [f'não existe no Poly Haven: {n}' for n in miss]) or 'tudo baixado'); sys.exit(bool(ruim or miss))
