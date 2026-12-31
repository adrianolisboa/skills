"""Monta o apartamento a partir do plan.json. Uso: blender -b -P scripts/build.py -- [vazio]"""
import bpy, sys, json, math, os
sys.path.insert(0, 'scripts'); import lib
from lib import *
VAZIO = 'vazio' in sys.argv; P = json.load(open('plan.json')); H = P['pe_direito']; PW = {w['id']: w for w in P['paredes']}; C = P['comodos']
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.unit_settings.system = 'METRIC'
# ---------- materiais
pbr('parede', (.74, .715, .67), .62, bump=.18, bscale=160, spec=.35); pbr('teto', (.78, .775, .76), .75, bump=.1, bscale=140, spec=.25)
pbr('branco', (.76, .75, .73), .38, spec=.45); pbr('preto', (.032, .032, .034), .42, spec=.5); pbr('aluminio', (.035, .034, .033), .38, metal=.6, spec=.5)
pbr('inox', (.60, .60, .59), .32, metal=1, rvar=.02); pbr('latao', (.62, .43, .20), .28, metal=1, rvar=.08); pbr('escuro', (.04, .038, .036), .8)
pbr('vidro_preto', (.031, .031, .033), .06, spec=.6, rvar=.03); pbr('verde', (.155, .205, .150), .42, spec=.45, bump=.05, bscale=60, rvar=.06); pbr('barro', (.47, .205, .105), .82, bump=.35, bscale=90, rvar=.08)
pbr('concreto', (.46, .45, .43), .85, bump=.5, bscale=40); pbr('predio', (.62, .56, .47), .85, bump=.3, bscale=12); pbr('predio2', (.42, .27, .20), .85, bump=.3, bscale=12); pbr('terra', (.10, .075, .05), .95, bump=.8, bscale=120)
pbr('ceramica', (.70, .66, .59), .35, bump=.12, bscale=50, rvar=.1); pbr('papel', (.72, .69, .62), .8); pbr('grama', (.07, .10, .035), .95, bump=.8, bscale=30)
pbr('capa1', (.42, .13, .07), .5); pbr('capa2', (.60, .52, .38), .55); pbr('capa3', (.08, .13, .12), .5); pbr('capa4', (.55, .36, .10), .5); pbr('capa5', (.68, .65, .60), .55); pbr('globo', (.80, .79, .76), .35, emit=((1, .72, .42), 1.6))
g_ = pbr('copo', (.97, .98, .98), .0); g_.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1; g_.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.45
glass(); sheer(); granilite()
tex('taco', 'herringbone_parquet', sat=.92, val=1.02, rmin=.12, rmax=.72, nor=.7, size=3.0)
tex('madeira', 'ash_veneer', sat=1.12, val=.90, tint=(.93, .74, .55), tfac=.55, rmin=.2, rmax=.8, objvar=.07); tex('madeira_porta', 'ash_veneer', sat=1.1, val=.86, tint=(.93, .74, .55), tfac=.55, rmin=.2, rmax=.8)
tex('linho', 'rough_linen', sat=0, val=1.55, tint=(.78, .665, .50), tfac=1, sheen=.12, nor=2.2, size=.62); tex('terracota', 'rough_linen', sat=0, val=1.6, tint=(.56, .19, .085), tfac=1, sheen=.08, nor=2, size=.5); tex('verde_pano', 'cotton_jersey', sat=0, val=1.25, tint=(.25, .31, .185), tfac=1, sheen=.08)
tex('lencol', 'cotton_jersey', sat=0, val=2.2, tint=(.78, .75, .69), tfac=1, sheen=.1, nor=.6); tex('lencol2', 'rough_linen', sat=0, val=1.5, tint=(.52, .56, .44), tfac=1, sheen=.1, nor=1.4, size=.5); pbr('louca', (.78, .78, .765), .10, spec=.55, rvar=.03); tiles('azulejo_ban', (.47, .54, .45), (.62, .60, .55), .075, .225, .0025, .14)
tex('manta', 'wool_boucle', sat=.5, val=2.1, tint=(.86, .66, .42), tfac=.8, sheen=.25); tex('tapete', 'hessian_230', sat=.45, val=1.45, tint=(1, .93, .82), tfac=.6, nor=1.6, size=.5)
tiles('azulejo', (.72, .71, .66), (.52, .50, .46), .10, .10); tiles('piso_ban', (.40, .42, .40), (.5, .49, .46), .20, .20, rough=.3); tiles('piso_var', (.50, .42, .34), (.38, .35, .31), .30, .30, .004, .5)
if VAZIO:
    g = pbr('cinza', (.55, .55, .55), .7)
    for k in list(MAT):
        if k not in ('vidro',): MAT[k] = g
# ---------- casca
c = 'casca'
for w in P['paredes']:
    h = w['x1'] - w['x0'] > w['y1'] - w['y0']; a0, a1 = (w['x0'], w['x1']) if h else (w['y0'], w['y1'])
    def seg(a, b, z0, z1):
        if b - a > 1e-4 and z1 - z0 > 1e-4: box('parede_' + w['id'], (a, w['y0'], z0) if h else (w['x0'], a, z0), (b, w['y1'], z1) if h else (w['x1'], b, z1), 'parede', c, bev=0, shift=False)
    cur = a0
    for v in sorted((v for v in P['vaos'] if v['parede'] == w['id']), key=lambda v: v['ini']):
        seg(cur, v['ini'], 0, H + .1); seg(v['ini'], v['fim'], v['z1'], H + .1); seg(v['ini'], v['fim'], 0, v['z0']); cur = v['fim']
    seg(cur, a1, 0, H + .1)
E_ = P['externo']; box('laje', (E_['x0'], E_['y0'], -.18), (E_['x1'], E_['y1'], -.012), 'concreto', c, 0); box('laje_topo', (E_['x0'], E_['y0'], H + .1), (E_['x1'], E_['y1'], H + .28), 'concreto', c, 0)
for k, r in C.items():
    if k == 'VARANDA': continue
    box('piso_' + k, (r['x0'] - (.0), r['y0'], -.012), (r['x1'], r['y1'], 0), 'piso_ban' if k == 'BANHEIRO' else 'taco', c, 0, shift=False)
    e = .012; x0 = r['x0'] + (e if k != 'CORREDOR' else 0); box('teto_' + k, (x0, r['y0'] + e, H), (r['x1'] - (e if 'SALA' not in k else 0), r['y1'] - e, H + .012), 'teto', c, 0)
box('verga_corredor', (3.95, 2.75, 2.35), (4.05, 4.05, H + .1), 'parede', c, 0, shift=False)
# varanda
V = C['VARANDA']; box('laje_var', (0, 6.9, -.18), (4.1, 8.12, -.03), 'concreto', c, .004); box('piso_var', (0, 6.9, -.03), (4.1, 8.1, -.015), 'piso_var', c, 0, shift=False); box('laje_var_topo', (0, 6.9, H + .1), (4.1, 8.12, H + .26), 'teto', c, .004)
for x in (0, 4.02): box('lat_var', (x, 6.9, -.18), (x + .08, 7.05, H + .1), 'parede', c, 0)
for a, b in (((.03, 8.05), (4.07, 8.05)), ((.03, 6.95), (.03, 8.05)), ((4.07, 6.95), (4.07, 8.05))):
    cyl('guarda', (*a, 1.08), (*b, 1.08), .022, .022, 'aluminio', c); L = math.dist(a, b); n = max(2, round(L / 1.0))
    for i in range(n + 1): t = i / n; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; box('montante', (x - .015, y - .015, -.02), (x + .015, y + .015, 1.08), 'aluminio', c, .002)
    if a[1] == b[1]: box('vidro_guarda', (a[0], a[1] - .004, .08), (b[0], b[1] + .004, .98), 'vidro', c, 0)
    else: box('vidro_guarda', (a[0] - .004, a[1], .08), (a[0] + .004, b[1], .98), 'vidro', c, 0)
# portas e janelas
def moldura(h, w, a, b, z0, z1, mat, prof, larg, fundo=False):
    m = (w['y0'] + w['y1']) / 2 if h else (w['x0'] + w['x1']) / 2; d = prof / 2
    f = lambda p, q, r, s: box('quadro', (p, m - d, r) if h else (m - d, p, r), (q, m + d, s) if h else (m + d, q, s), mat, c, .002)
    f(a, a + larg, z0, z1); f(b - larg, b, z0, z1); f(a, b, z1 - larg, z1)
    if fundo: f(a, b, z0, z0 + larg)
def folha(h, m, a, b, z0, z1, l=.05, p=.035):
    f = lambda q, r, s, t, mt='aluminio', k=p, bv=.002: box('folha', (q, m - k / 2, s) if h else (m - k / 2, q, s), (r, m + k / 2, t) if h else (m + k / 2, r, t), mt, c, bv)
    f(a, a + l, z0, z1); f(b - l, b, z0, z1); f(a, b, z0, z0 + l); f(a, b, z1 - l, z1); f(a + l * .8, b - l * .8, z0 + l * .8, z1 - l * .8, 'vidro', .006, 0)
for v in P['vaos']:
    w = PW[v['parede']]; h = w['x1'] - w['x0'] > w['y1'] - w['y0']; a, b, z0, z1 = v['ini'], v['fim'], v['z0'], v['z1']; m = (w['y0'] + w['y1']) / 2 if h else (w['x0'] + w['x1']) / 2; T = (w['y1'] - w['y0']) if h else (w['x1'] - w['x0'])
    if v['tipo'] == 'porta':
        moldura(h, w, a, b, 0, z1, 'branco', T + .004, .03)
        for s in (-1, 1):
            n = m + s * (T / 2 + .006); f = lambda p, q, r, u: box('alizar', (p, n - .006, r) if h else (n - .006, p, r), (q, n + .006, u) if h else (n + .006, q, u), 'branco', c, .003)
            f(a - .05, a + .015, 0, z1 + .05); f(b - .015, b + .05, 0, z1 + .05); f(a - .05, b + .05, z1 - .015, z1 + .05)
        sg = 1 if v['abre'] in ('norte', 'leste', 'dentro') else -1; ini = v['dobradica'] == 'ini'; ml = m + sg * (T / 2 - .018); F_ = []
        F_.append(box('porta', (a + .033, ml - .018, .008) if h else (ml - .018, a + .033, .008), (b - .033, ml + .018, z1 - .033) if h else (ml + .018, b - .033, z1 - .033), 'madeira_porta' if v['id'] == 'entrada' else 'branco', c, .002, grain=2))
        k = (b - .09) if ini else (a + .09); dr = -1 if ini else 1
        for s in (-1, 1):
            q = lambda t, u: (k + t, ml + s * u, 1.02) if h else (ml + s * u, k + t, 1.02)
            F_ += [cyl('macaneta', q(0, .018), q(0, .026), .026, .026, 'inox', c), cyl('macaneta', q(0, .02), q(0, .06), .009, .009, 'inox', c), cyl('macaneta', q(-.009 * dr, .056), q(.12 * dr, .056), .009, .009, 'inox', c)]
        for o in F_: o['vao'] = v['id']
        if v.get('aberta'):   # gira na dobradiça, no lado para onde a porta abre
            e = a + .033 if ini else b - .033; pv = Vector((e, ml + sg * .018, 0) if h else (ml + sg * .018, e, 0)); sinal = sg * (1 if ini else -1) * (1 if h else -1); bpy.context.view_layer.update()
            G_ = Matrix.Translation(pv) @ Matrix.Rotation(math.radians(sinal * v['aberta']), 4, 'Z') @ Matrix.Translation(-pv)
            for o in F_: o.matrix_world = G_ @ o.matrix_world
    elif v['tipo'] == 'correr':
        moldura(h, w, a, b, 0, z1, 'aluminio', .11, .045); box('trilho', (a, m - .055, -.01), (b, m + .055, .012), 'aluminio', c, .002); mid = (a + b) / 2
        folha(1, m + .024, a + .04, mid + .03, .014, z1 - .045); folha(1, m - .024, a + .16, mid + .15, .014, z1 - .045)   # a folha da direita correu e ficou aberta
        box('soleira', (a, w['y0'] - .01, -.012), (b, w['y1'] + .02, .003), 'granilite', c, .002)
    else:
        moldura(h, w, a, b, z0, z1, 'aluminio', .08, .04, True); mid = (a + b) / 2
        if b - a > 1: folha(h, m + .016, a + .035, mid + .025, z0 + .035, z1 - .035, .04, .028); folha(h, m - .016, mid - .025, b - .035, z0 + .035, z1 - .035, .04, .028)
        else: folha(h, m, a + .035, b - .035, z0 + .035, z1 - .035, .035, .028)
        box('peitoril', (a - .02, w['y0'] - .02, z0 - .02) if h else (w['x0'] - .02, a - .02, z0 - .02), (b + .02, w['y1'] + .02, z0) if h else (w['x1'] + .02, b + .02, z0), 'granilite', c, .003)
if VAZIO: box('hall', (-.40, 2.6, -.1), (-.02, 3.8, 2.3), 'escuro', c, 0)
# rodapé: contorna os cômodos e para nas portas
def rodape(k):
    r = C[k]
    for lado in 'NSLO':
        h = lado in 'NS'; a, b = (r['x0'], r['x1']) if h else (r['y0'], r['y1']); fix = {'N': r['y1'], 'S': r['y0'], 'L': r['x1'], 'O': r['x0']}[lado]; cut = []
        for v in P['vaos']:
            w = PW[v['parede']]; wh = w['x1'] - w['x0'] > w['y1'] - w['y0']
            if v['z0'] == 0 and wh == h and min(abs((w['y0'] if h else w['x0']) - fix), abs((w['y1'] if h else w['x1']) - fix)) < .02: cut.append((v['ini'] - (.05 if v['tipo'] == 'porta' else 0), v['fim'] + (.05 if v['tipo'] == 'porta' else 0)))
        if k == 'SALA E COZINHA' and lado == 'L': cut.append((2.75, 4.05))
        if k == 'CORREDOR' and lado == 'O': continue
        cur = a; s = -1 if lado in 'NL' else 1
        for p, q in sorted(cut) + [(b, b)]:
            if p - cur > .02: box('rodape', (cur, fix, 0) if h else (fix, cur, 0), (p, fix + s * .013, .07) if h else (fix + s * .013, p, .07), 'branco', c, .002)
            cur = max(cur, q)
for k in ('SALA E COZINHA', 'QUARTO 1', 'QUARTO 2', 'CORREDOR'): rodape(k)
# ---------- lá fora
f = 'fora'; Z = -9.0; box('chao', (-60, -60, Z - .2), (70, 70, Z), 'grama', f, 0)
def predio(x, y, w, d, n, mat, faixa):
    """Prédio vizinho: janelas fundas com cortina, ar condicionado, varal, caixa d'água."""
    for k in range(n):
        z = Z + 3 * k; vs = [x + .9 + i * 2.5 for i in range(int((w - .6) // 2.5))]; cur = x
        box('predio', (x, y + .28, z), (x + w, y + d, z + 3), mat, f, 0); box('predio', (x, y, z), (x + w, y + .28, z + .95), mat, f, 0); box('predio', (x, y, z + 2.2), (x + w, y + .28, z + 3), mat, f, 0); box('faixa', (x - .03, y - .03, z - .09), (x + w + .03, y + d, z + .09), faixa, f, .01)
        for i, u in enumerate(vs):
            box('predio', (cur, y, z + .95), (u, y + .28, z + 2.2), mat, f, 0); cur = u + 1.4
            box('pj', (u, y + .20, z + .95), (u + 1.4, y + .24, z + 2.2), 'vidro_preto', f, 0); q = R.random()
            if q > .35: box('pc', (u + .04, y + .185, z + 1.0), (u + (.55 if q > .7 else 1.32), y + .195, z + 2.16), R.choice(['papel', 'capa2', 'ceramica']), f, 0)
            for a_, b_ in ((u, u + .05), (u + .675, u + .725), (u + 1.35, u + 1.4)): box('px', (a_, y + .14, z + .95), (b_, y + .20, z + 2.2), 'branco', f, .004)
            for a_ in (.95, 2.15): box('px', (u, y + .14, z + a_), (u + 1.4, y + .20, z + a_ + .05), 'branco', f, .004)
            box('pp', (u - .08, y - .07, z + .89), (u + 1.48, y + .1, z + .95), 'concreto', f, .006)
            if R.random() > .55: g_ = R.uniform(.1, .5); box('ar', (u + g_, y - .34, z + .22), (u + g_ + .80, y - .03, z + .78), 'branco', f, .015); cyl('ar_h', (u + g_ + .29, y - .345, z + .50), (u + g_ + .29, y - .338, z + .50), .20, .20, 'preto', f)
            elif R.random() > .6: [box('roupa', (u + .1 + t * .34, y - .20, z + .45 + .1 * R.random()), (u + .38 + t * .34, y - .19, z + .86), R.choice(['papel', 'capa1', 'verde', 'capa4', 'capa3']), f, 0) for t in range(4)]
        box('predio', (cur, y, z + .95), (x + w, y + .28, z + 2.2), mat, f, 0)
    t_ = Z + 3 * n; box('platibanda', (x - .06, y - .06, t_), (x + w + .06, y + .14, t_ + .85), mat, f, .01); box('platibanda', (x - .10, y - .10, t_ + .85), (x + w + .10, y + .18, t_ + .93), 'concreto', f, .01); box('casa_maq', (x + w * .55, y + 2.5, t_), (x + w * .85, y + 5.5, t_ + 2.4), faixa, f, .01)
    lathe('caixa_agua', [(0, 0), (.62, 0), (.78, .95), (.82, .95), (.82, 1.0), (.80, 1.03), (.3, 1.18), (0, 1.2)], (x + w * .70, y + 3.8, t_ + 2.4), 'caixa', f); cyl('antena', (x + w * .30, y + 1.4, t_), (x + w * .30, y + 1.4, t_ + 2.6), .02, .015, 'preto', f); [cyl('antena', (x + w * .30 - .5 + .06 * t, y + 1.4, t_ + 1.9 + .13 * t), (x + w * .30 + .5 - .06 * t, y + 1.4, t_ + 1.9 + .13 * t), .008, .008, 'inox', f) for t in range(6)]
pbr('caixa', (.05, .17, .42), .45); pbr('fachada', (.60, .47, .33), .88, bump=.4, bscale=30, rvar=.08); pbr('fachada2', (.66, .62, .54), .88, bump=.4, bscale=30, rvar=.08)
if VAZIO: MAT.update({k: g for k in ('caixa', 'fachada', 'fachada2')})
predio(-14.5, 31, 15, 9, 4, 'fachada', 'fachada2'); predio(7.5, 40, 14, 9, 4, 'fachada2', 'predio2'); k0 = set(coll(f).objects); predio(-6, -34, 22, 9, 4, 'fachada', 'fachada2'); bpy.context.view_layer.update(); G0 = Matrix.Translation((5, -29.5, 0)) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation((-5, 29.5, 0))
for o in set(coll(f).objects) - k0: o.matrix_world = G0 @ o.matrix_world   # vira a frente para o norte
if not VAZIO:
    for n, x, y, z, s, r in (('tree_small_02', -2.2, 12.6, Z, 2.25, 40), ('tree_small_02', 5.4, 14.5, Z, 2.0, 170), ('tree_small_02', 1.8, 21, Z, 2.0, 250), ('tree_small_02', 11, 22, Z, 2.1, 300), ('island_tree_02', 1.6, 13.4, Z, 2.35, 100), ('island_tree_02', -7, 17, Z, 2.6, 10), ('island_tree_02', 1.4, -8, Z, 2.8, 60)):
        model(n, (x, y, z), r, s, f, only=[n + '_LOD1'])
if VAZIO:
    bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/renders/vazio.blend', compress=False); print('OK vazio', len(S.objects)); sys.exit()
exec(open('scripts/moveis.py').read())
exec(open('scripts/quartos.py').read())
exec(open('scripts/hall.py').read())
for q in ('_tmp',):
    if q in bpy.data.collections: bpy.data.collections.remove(bpy.data.collections[q])
# aplica os modificadores de uma vez: cada quadro do filme abre mais rápido
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); novo = {}
for o in S.objects:
    if o.type in ('MESH', 'CURVE') and (o.modifiers or o.type == 'CURVE') and not o.name.startswith('parede'): novo[o] = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
for o, me in list(novo.items()):
    if o.type == 'MESH': o.modifiers.clear(); o.data = me
    else: n = bpy.data.objects.new(o.name, me); n.matrix_world = o.matrix_world; [k.objects.link(n) for k in o.users_collection]; bpy.data.objects.remove(o)
print('sem modificadores:', len(novo))
bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/renders/casa.blend', compress=False); print('OK casa', len(S.objects))
