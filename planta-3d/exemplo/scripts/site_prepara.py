"""Prepara a casa para o navegador: junta por cômodo, tira o que não se vê, simplifica tecidos e abre a UV da luz.
blender -b renders/casa.blend -P scripts/site_prepara.py    grava renders/site/site.blend"""
import bpy, bmesh, math, os, sys, json, random, collections
import numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
ROOT = os.getcwd(); S = bpy.context.scene; P = json.load(open('plan.json')); H = P['pe_direito']; rnd = random.Random(7)
SALAS = {'sala': (.0, .0, 4.0, 6.90), 'quarto1': (4.0, 4.10, 8.4, 6.9), 'quarto2': (4.0, .0, 8.4, 2.70), 'banheiro': (5.80, 2.70, 8.4, 4.10), 'corredor': (4.0, 2.70, 5.80, 4.10), 'varanda': (-.2, 6.90, 4.3, 8.4), 'hall': (-2.75, 1.6, 0, 5.2)}
GRUPO = {'moveis': 'sala', 'cozinha': 'cozinha', 'quarto1': 'quarto1', 'quarto2': 'quarto2', 'banheiro': 'banheiro', 'corredor': 'corredor', 'varanda': 'varanda', 'hall': 'hall'}
CLARO = {'vidro', 'copo', 'standing_picture_frame_01_glass', 'voal'}   # passa luz: não recebe luz gravada, menos o voal
SIMPL = {'edredom': .10, 'manta': .14, 'tapete': 1, 'potted_plant_02': .35, 'wicker_basket_01': .35, 'food_lime_01': .04, 'bananas': .08, 'almofada_a': .30, 'almofada_b': .30, 'assento_a': .5, 'assento_b': .5, 'encosto_a': .5, 'encosto_b': .5, 'modern_ceiling_lamp_01': .5, 'wooden_bowl_02': .15, 'modern_wooden_cabinet': .5, 'brass_pot_01': .4, 'potted_plant_04': .6, 'ceramic_vase_01': .4, 'ceramic_vase_02': .4, 'ceramic_vase_04': .4, 'cuba': .6}
dg = bpy.context.evaluated_depsgraph_get()
def nome(o): return o.name.split('.')[0]
def area(me): return sum(p.area for p in me.polygons)
pecas = []   # (grupo, malha no espaço do mundo, tipo)
fila = [o for o in S.objects if o.type in ('MESH', 'FONT') and not o.hide_render and not any(k.name == 'fora' for k in o.users_collection)]
for o in fila:
    cn = o.users_collection[0].name; n = nome(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world)
    if o.matrix_world.determinant() < 0: me.flip_normals()
    a = area(me); tris = sum(len(p.vertices) - 2 for p in me.polygons); mats = {m.name for m in me.materials if m}
    if n in SIMPL and SIMPL[n] < 1:
        t = bpy.data.objects.new('t', me); S.collection.objects.link(t); d = t.modifiers.new('d', 'DECIMATE'); d.ratio = SIMPL[n]; bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
    porta = o.get('vao') == 'entrada'
    tipo = 'claro' if mats & CLARO else ('luz' if cn == 'casca' or porta or (a > .15 and tris / a < 4000) or n == 'tapete' else 'vert')
    c = me.color_attributes.get('Cor') or me.color_attributes.new('Cor', 'FLOAT_COLOR', 'CORNER'); f = 1.0
    if 'madeira' in mats: f = random.Random(o.name).uniform(.93, 1.07)
    c.data.foreach_set('color', np.tile(np.array([f, f, f, 1], np.float32), len(me.loops)))
    for k in [k for k in me.uv_layers if not k.active_render]: me.uv_layers.remove(k)
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    me.uv_layers[0].name = 'UVMap'
    for k in [k for k in me.color_attributes if k.name != 'Cor']: me.color_attributes.remove(k)
    pecas.append(('porta' if porta else (None if cn == 'casca' else GRUPO[cn]), me, tipo, n))
def junta(nome_, mes):
    obs = []
    for m in mes: x = bpy.data.objects.new('j', m); S.collection.objects.link(x); obs.append(x)
    if not obs: return None
    bpy.ops.object.select_all(action='DESELECT')
    for x in obs: x.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1: bpy.ops.object.join()
    r = bpy.context.view_layer.objects.active; r.name = r.data.name = nome_; return r
# ---------- casca: corta nas divisas e dá cada face ao seu cômodo
casca = junta('casca_web', [m for g, m, t, n in pecas if g is None and t != 'claro']); bm = bmesh.new(); bm.from_mesh(casca.data)
for eixo, vals in ((0, (4.0, 5.80)), (1, (2.70, 4.10, 6.90))):
    for v in vals: bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=Vector((v, 0, 0) if eixo == 0 else (0, v, 0)), plane_no=Vector((1, 0, 0) if eixo == 0 else (0, 1, 0)), dist=1e-5)
bm.to_mesh(casca.data); bm.free()
# ---------- o que se vê: raios de cada face até os pontos por onde se anda
vs, fs = [], []
for x in [casca.data] + [m for g, m, t, n in pecas if g is not None and t != 'claro']:
    k = len(vs); a = np.empty(len(x.vertices) * 3, np.float32); x.vertices.foreach_get('co', a); vs += a.reshape(-1, 3).tolist(); fs += [[i + k for i in p.vertices] for p in x.polygons]
arv = BVHTree.FromPolygons(vs, fs); print('faces para o teste', len(fs), flush=True); del vs, fs
OLHOS = []
for s, (x0, y0, x1, y1) in SALAS.items():
    x = x0 + .45
    while x < x1 - .3:
        y = y0 + .45
        while y < y1 - .3: OLHOS += [Vector((x, y, 1.55)), Vector((x, y, .7))]; y += .75
        x += .75
OLHOS += [Vector((4.75, y, 1.5)) for y in (2.7, 4.1)] + [Vector((5.8, 3.4, 1.5)), Vector((0, 3.2, 1.5)), Vector((2.0, 6.9, 1.5)), Vector((2.9, 6.9, 1.5))]
def visivel(me, p):
    n = p.normal; co = [me.vertices[i].co for i in p.vertices]; pts = [p.center]
    if p.area > .02: pts += [p.center.lerp(v, .85) for v in co[:8]] + [a.lerp(b, .5).lerp(p.center, .1) for a, b in zip(co, co[1:] + co[:1])][:8]
    if p.area > .6: pts += [co[0] + (co[1] - co[0]) * rnd.random() * .98 + (co[-1] - co[0]) * rnd.random() * .98 for _ in range(24)]
    for q in pts:
        q = q + n * .004
        for e in sorted(OLHOS, key=lambda e: (e - q).length_squared)[:40]:
            d = e - q; L = d.length
            if d.dot(n) <= 0 or L > 9: continue
            if arv.ray_cast(q, d / L, L)[0] is None: return True
    return False
def comodo(q):
    def dist(b): return max(b[0] - q.x, 0, q.x - b[2]) + max(b[1] - q.y, 0, q.y - b[3])
    return min(SALAS, key=lambda s: dist(SALAS[s]))
def separa(me, manter):
    """Divide a malha em duas: as faces do índice 'manter' e o resto."""
    def parte(sel):
        b = bmesh.new(); b.from_mesh(me); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[f for f in b.faces if (f.index in manter) != sel], context='FACES'); m = me.copy(); b.to_mesh(m); b.free(); return m
    return parte(True), parte(False)
por = collections.defaultdict(set); ocultas = []
for p in casca.data.polygons:
    if visivel(casca.data, p): por[comodo(p.center + p.normal * .03)].add(p.index)
print('casca: visíveis', sum(map(len, por.values())), 'de', len(casca.data.polygons), {k: len(v) for k, v in por.items()}, flush=True)
grupos = collections.defaultdict(lambda: collections.defaultdict(list)); todas = set().union(*por.values())
for s, ix in por.items(): grupos['casca_' + s]['luz'].append(separa(casca.data, ix)[0])
ocultas.append(separa(casca.data, todas)[1]); bpy.data.objects.remove(casca)
for g, me, t, n in pecas:
    if g is None:
        if t == 'claro': grupos['varanda']['claro'].append(me)
        continue
    if t == 'luz' and g != 'porta':
        if len(me.polygons) <= 2 and not any(visivel(me, p) for p in me.polygons): me.flip_normals()   # folha solta (quadro) com a frente virada para a parede
        ix = {p.index for p in me.polygons if visivel(me, p)}
        if len(ix) < len(me.polygons): a, b = separa(me, ix); ocultas.append(b); me = a
        if n == 'tapete':   # o pano recebe luz em textura e a franja em vértice
            a, b = separa(me, {p.index for p in me.polygons if p.area > 4e-5}); grupos[g]['vert'].append(b); me = a
    if t == 'vert':
        b = bmesh.new(); b.from_mesh(me)
        for _ in range(4):
            e = [e for e in b.edges if e.calc_length() > .16]
            if not e: break
            bmesh.ops.subdivide_edges(b, edges=e, cuts=1, use_grid_fill=False)
        bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); b.to_mesh(me); b.free()
    if g == 'hall':   # a planta do hall atravessava a parede e aparecia na sala
        b = bmesh.new(); b.from_mesh(me); bmesh.ops.delete(b, geom=[f for f in b.faces if any(v.co.x > -.01 for v in f.verts)], context='FACES'); b.to_mesh(me); b.free()
    if len(me.polygons): grupos[g][t].append(me)
# o que era da casa sai; fica só a versão junta, mais o lado de fora
for o in fila: bpy.data.objects.remove(o)
for o in [o for o in S.objects if o.type == 'EMPTY']: bpy.data.objects.remove(o)
junta('oculto', ocultas); res = {}
for g, d in sorted(grupos.items()):
    for t, mes in d.items():
        o = junta(f'{g}|{t}', mes); me = o.data; o['grupo'] = g; o['tipo'] = t
        for k in [m for m in me.materials if m and m.use_nodes]:   # o relevo fino só serve ao brilho; na luz gravada vira chuvisco
            for n in k.node_tree.nodes:
                if n.type == 'BSDF_PRINCIPLED' and n.inputs['Normal'].is_linked: k.node_tree.links.remove(n.inputs['Normal'].links[0])
        res[o.name] = (sum(len(p.vertices) - 2 for p in me.polygons), round(area(me), 1))
        if t == 'luz':
            me.uv_layers.new(name='Luz'); me.uv_layers.active = me.uv_layers['Luz']; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0, area_weight=0, correct_aspect=True, scale_to_bounds=False)
            bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=.0022 if not g in ('porta', 'corredor') else .006); bpy.ops.object.mode_set(mode='OBJECT')
            uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers['Luz'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); u = 0
            for p in me.polygons: q = uv[p.loop_start:p.loop_start + p.loop_total]; x, y = q.T; u += abs((x * np.roll(y, -1) - y * np.roll(x, -1)).sum()) / 2
            res[o.name] += (f'uso {u:.2f}', f'{math.sqrt(u) * 2048 / math.sqrt(area(me)):.0f} px/m em 2048')
            me.uv_layers.active = me.uv_layers['UVMap']; me.uv_layers['UVMap'].active_render = True
        elif t == 'vert' or t == 'claro':
            me.color_attributes.new('LuzV', 'FLOAT_COLOR', 'POINT')
for k, v in res.items(): print('GRUPO', k, v)
print('TOTAL', sum(v[0] for v in res.values())); bpy.data.orphans_purge(do_recursive=True); bpy.ops.wm.save_as_mainfile(filepath=ROOT + '/renders/site/site.blend', compress=True)
