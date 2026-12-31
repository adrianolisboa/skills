"""Confere as somas da planta e as folgas. Sai com erro se algo não fecha."""
import json, sys
P = json.load(open('plan.json')); E = P['externo']; C = P['comodos']; err = []
W = {w['id']: w for w in P['paredes']}
R = [(k, v) for k, v in C.items() if k != 'VARANDA'] + [('parede ' + w['id'], w) for w in P['paredes']]
area = lambda r: (r['x1'] - r['x0']) * (r['y1'] - r['y0'])
def inter(a, b):
    w = min(a['x1'], b['x1']) - max(a['x0'], b['x0']); h = min(a['y1'], b['y1']) - max(a['y0'], b['y0'])
    return w * h if w > 1e-6 and h > 1e-6 else 0
# corredor avança 10 cm sobre a linha da parede da sala (passagem aberta): entra na soma uma vez só
total = sum(area(r) for _, r in R)
for i, (n, a) in enumerate(R):
    for m, b in R[i + 1:]:
        if inter(a, b): err.append(f'{n} sobrepõe {m}: {inter(a,b):.3f} m2')
if abs(total - area(E)) > 1e-6: err.append(f'soma {total:.3f} != externo {area(E):.3f}')
for v in P['vaos']:
    w = W[v['parede']]; h = w['x1'] - w['x0'] > w['y1'] - w['y0']
    a, b = (w['x0'], w['x1']) if h else (w['y0'], w['y1'])
    if not (a <= v['ini'] < v['fim'] <= b): err.append(f"vão {v['id']} fora da parede")
util = 0
for k, r in C.items():
    if k != 'VARANDA': util += area(r)
    print(f"{k:15} {r['x1']-r['x0']:.2f} x {r['y1']-r['y0']:.2f} = {area(r):.2f} m2")
print(f'área útil {util:.2f} m2 | externo {area(E):.2f} m2 | soma {total:.2f}')
print('\n'.join(err) or 'planta fecha: sem sobreposição e sem buraco'); sys.exit(bool(err))
