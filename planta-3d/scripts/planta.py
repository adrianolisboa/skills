"""Confere e desenha uma planta a partir do plan.json.
Uso: planta.py confere [plan.json]  |  planta.py desenha saida.png [plan.json]   (desenhar pede o Pillow)

Formato, em metros, com x para a direita e y para cima:
  externo     um retângulo {x0,y0,x1,y1}, ou uma lista deles se a casa não for retangular
  comodos     {"NOME": retângulo ou lista de retângulos}; "aberto": true para varanda e quintal
  paredes     [{"id", x0, y0, x1, y1}], sem uma passar por cima da outra
  vaos        [{"id", "tipo": porta|correr|janela|passagem, "parede", "ini", "fim", "z0", "z1"}]
              ini e fim são posições ao longo da parede, no eixo em que ela corre; z0 e z1, alturas
              porta leva também "abre": norte|sul|leste|oeste (para que lado do desenho a folha vai),
              "dobradica": ini|fim e "aberta": graus em que fica nas imagens
  pe_direito  altura do teto
  norte       graus, no sentido do relógio, do alto do desenho até o norte (0 = norte para cima)
  idioma      "en" põe ponto no lugar da vírgula no desenho; pode faltar
  latitude    da cidade, negativa no sul; "cidade" é só para lembrar
"""
import json, sys, math, unicodedata

def partes(v): return v if isinstance(v, list) else v.get('partes', [v])
def area(r): return (r['x1'] - r['x0']) * (r['y1'] - r['y0'])
def cruza(a, b):
    w = min(a['x1'], b['x1']) - max(a['x0'], b['x0']); h = min(a['y1'], b['y1']) - max(a['y0'], b['y0'])
    return w * h if w > 1e-6 and h > 1e-6 else 0
def aberto(v): return any(r.get('aberto') for r in partes(v)) or (isinstance(v, dict) and bool(v.get('aberto')))
def deitada(w): return w['x1'] - w['x0'] > w['y1'] - w['y0']

def confere(P):
    erros, externo = [], partes(P['externo']); W = {w['id']: w for w in P['paredes']}
    if len(W) != len(P['paredes']): erros.append('há paredes com o mesmo id')
    fora = [(f'parede {w["id"]}', w) for w in P['paredes']]
    pecas = [(n, r) for n, v in P['comodos'].items() if not aberto(v) for r in partes(v)] + fora
    for n, r in pecas:
        if area(r) <= 0 or r['x1'] <= r['x0']: erros.append(f'{n}: medida virada ou zerada')
        if abs(sum(cruza(r, e) for e in externo) - area(r)) > 1e-6: erros.append(f'{n}: passa do contorno de fora')
    for i, (n, a) in enumerate(pecas):
        for m, b in pecas[i + 1:]:
            if cruza(a, b): erros.append(f'{n} por cima de {m}: {cruza(a, b):.3f} m2')
    soma, total = sum(area(r) for _, r in pecas), sum(map(area, externo))
    if abs(soma - total) > 1e-3: erros.append(f'cômodos e paredes somam {soma:.3f} m2, o contorno tem {total:.3f}: diferença de {total - soma:+.3f} m2')
    for v in P['vaos']:
        w = W.get(v['parede'])
        if not w: erros.append(f'vão {v["id"]}: a parede {v["parede"]} não existe'); continue
        a, b = (w['x0'], w['x1']) if deitada(w) else (w['y0'], w['y1'])
        if not a - 1e-6 <= v['ini'] < v['fim'] <= b + 1e-6: erros.append(f'vão {v["id"]}: fora da parede {w["id"]} ({a} a {b})')
        q = dict(w, x0=v['ini'], x1=v['fim']) if deitada(w) else dict(w, y0=v['ini'], y1=v['fim'])
        for u in P['paredes']:   # vão em cima do encontro com outra parede
            if u is not w and cruza({'x0': q['x0'] + .001, 'x1': q['x1'] - .001, 'y0': q['y0'] - .005, 'y1': q['y1'] + .005} if deitada(w) else {'x0': q['x0'] - .005, 'x1': q['x1'] + .005, 'y0': q['y0'] + .001, 'y1': q['y1'] - .001}, u): erros.append(f'vão {v["id"]}: a parede {u["id"]} chega no meio dele')
        if v['tipo'] == 'porta' and (v.get('abre') not in (('norte', 'sul') if deitada(w) else ('leste', 'oeste')) or v.get('dobradica') not in ('ini', 'fim')): erros.append(f'vão {v["id"]}: falta "abre" ({"norte ou sul" if deitada(w) else "leste ou oeste"}) ou "dobradica" (ini ou fim)')
        if not 0 <= v['z0'] < v['z1'] <= P['pe_direito']: erros.append(f'vão {v["id"]}: altura fora do pé direito')
        for u in P['vaos']:
            if u is not v and u['parede'] == v['parede'] and u['id'] < v['id'] and min(u['fim'], v['fim']) - max(u['ini'], v['ini']) > 1e-6: erros.append(f'vãos {u["id"]} e {v["id"]} se cruzam')
    util = 0
    for n, v in P['comodos'].items():
        m = sum(map(area, partes(v))); util += 0 if aberto(v) else m
        print(f'{n:18} ' + ' + '.join(f"{r['x1']-r['x0']:.2f} x {r['y1']-r['y0']:.2f}" for r in partes(v)) + f' = {m:.2f} m2' + (' (aberto)' if aberto(v) else ''))
    print(f'área útil {util:.2f} m2, contorno {total:.2f} m2')
    print('\n'.join('ERRO ' + e for e in erros) or 'a planta fecha: nada sobreposto, nada faltando')
    return not erros

def desenha(P, saida, s=110, margem=1.0):
    try: from PIL import Image, ImageDraw, ImageFont
    except ImportError: sys.exit('Para desenhar, falta o Pillow: python3 -m venv .venv && .venv/bin/pip install pillow, e rode de novo com .venv/bin/python')
    n = 2; s *= n; tudo = partes(P['externo']) + [r for v in P['comodos'].values() for r in partes(v)]
    x0, x1 = min(r['x0'] for r in tudo), max(r['x1'] for r in tudo); y0, y1 = min(r['y0'] for r in tudo), max(r['y1'] for r in tudo)
    X, Y = (lambda x: (x - x0 + margem) * s), (lambda y: (y1 - y + margem) * s); L, A = int((x1 - x0 + 2 * margem) * s), int((y1 - y0 + 2 * margem) * s)
    im = Image.new('RGB', (L, A), '#fbfaf6'); d = ImageDraw.Draw(im); preto, vidro, cobre = '#2b2a27', '#bfe0ee', '#a5522f'
    caixa = lambda r, **k: d.rectangle((X(r['x0']), Y(r['y1']), X(r['x1']), Y(r['y0'])), **k)
    def fonte(tam):   # a fonte do Pillow não tem acento: procura uma do sistema
        for f in ('Arial.ttf', 'arial.ttf', 'DejaVuSans.ttf', '/System/Library/Fonts/Supplemental/Arial.ttf', 'LiberationSans-Regular.ttf'):
            try: return ImageFont.truetype(f, tam * n), True
            except OSError: pass
        return ImageFont.load_default(tam * n), False
    def texto(x, y, t, tam=13, cor=preto, anc='mm'):
        f, acento = fonte(tam); d.text((x, y), t if acento else unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode(), font=f, fill=cor, anchor=anc)
    m2 = lambda v: f'{v:.2f}'.replace('.', '.' if P.get('idioma') == 'en' else ',')
    for v in P['comodos'].values():
        for r in partes(v): caixa(r, fill='#fff', **({'outline': '#8a877d', 'width': n} if aberto(v) else {}))
    W = {w['id']: w for w in P['paredes']}
    for w in W.values(): caixa(w, fill=preto)
    for v in P['vaos']:
        w = W[v['parede']]; h = deitada(w); r = dict(w, x0=v['ini'], x1=v['fim']) if h else dict(w, y0=v['ini'], y1=v['fim'])
        caixa(r, fill=vidro if v['tipo'] in ('janela', 'correr') else '#fbfaf6', **({'outline': preto, 'width': n} if v['tipo'] in ('janela', 'correr') else {}))
        cx, cy = X((r['x0'] + r['x1']) / 2), Y((r['y0'] + r['y1']) / 2)
        if v['tipo'] == 'porta' and v.get('abre') and v.get('dobradica'):   # folha e arco, para o lado em que abre
            t = v['fim'] - v['ini']; k = v['ini'] if v['dobradica'] == 'ini' else v['fim']; ab = v['abre']
            hx, hy = (k, w['y1'] if ab == 'norte' else w['y0']) if h else (w['x1'] if ab == 'leste' else w['x0'], k)
            fora = {'norte': 270, 'sul': 90, 'leste': 0, 'oeste': 180}[ab]; ao_longo = ((0 if v['dobradica'] == 'ini' else 180) if h else (270 if v['dobradica'] == 'ini' else 90))
            g0, g1 = (fora, ao_longo) if (ao_longo - fora) % 360 == 90 else (ao_longo, fora); R = t * s
            d.arc((X(hx) - R, Y(hy) - R, X(hx) + R, Y(hy) + R), g0, g1, fill=cobre, width=n); d.line((X(hx), Y(hy), X(hx) + R * math.cos(math.radians(fora)), Y(hy) + R * math.sin(math.radians(fora))), fill=cobre, width=2 * n)
        texto(cx + (0 if h else 14 * n), cy - (15 * n if h else 0), v['id'], 10, cobre, 'mm' if h else 'lm')
    for nome, v in P['comodos'].items():
        r = max(partes(v), key=area); x, y = X((r['x0'] + r['x1']) / 2), Y((r['y0'] + r['y1']) / 2)
        texto(x, y - 9 * n, nome, 14); texto(x, y + 9 * n, f"{m2(r['x1'] - r['x0'])} x {m2(r['y1'] - r['y0'])} m", 12)
    E = partes(P['externo']); e0, e1, f0, f1 = min(r['x0'] for r in E), max(r['x1'] for r in E), min(r['y0'] for r in E), max(r['y1'] for r in E)
    texto(X((e0 + e1) / 2), A - 28 * n, m2(e1 - e0) + ' m'); texto(8 * n, Y((f0 + f1) / 2), m2(f1 - f0) + ' m', anc='lm')
    g = math.radians(P.get('norte', 0)); ox, oy = L - 40 * n, 42 * n; gira = lambda a, b: (ox + (a * math.cos(g) - b * math.sin(g)) * n, oy + (a * math.sin(g) + b * math.cos(g)) * n)
    d.polygon([gira(*q) for q in ((0, -22), (8, 12), (0, 5), (-8, 12))], fill=preto); texto(*gira(0, 26), 'N', 12)
    im.resize((L // n, A // n), Image.LANCZOS).save(saida); print('desenho em', saida)

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] not in ('confere', 'desenha') or (a[0] == 'desenha' and len(a) < 2): sys.exit(__doc__)
    n = 1 if a[0] == 'confere' else 2; P = json.load(open(a[n] if len(a) > n else 'plan.json', encoding='utf-8'))
    if a[0] == 'confere': sys.exit(not confere(P))
    desenha(P, a[1])
