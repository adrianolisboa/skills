"""Exporta cada grupo em glb. A UV sai já na escala da textura; a luz do vértice vai na cor. blender -b renders/site/site.blend -P scripts/site_exporta.py"""
import bpy, os, json
import numpy as np
from mathutils.kdtree import KDTree
M = json.load(open('renders/site/materiais.json')); T = json.load(open('renders/site/tex/tamanho.json')); os.makedirs('renders/site/glb', exist_ok=True); K = .15
cod = lambda L: np.sqrt(np.clip(L, 0, None) / (np.clip(L, 0, None) + K))      # mesma conta do site ao contrário
for m in bpy.data.materials:
    if m.name in M:   # o site monta os materiais pelo nome; aqui só o nome interessa
        t = m.node_tree; t.nodes.clear(); t.links.new(t.nodes.new('ShaderNodeBsdfPrincipled').outputs[0], t.nodes.new('ShaderNodeOutputMaterial').inputs[0]); m.use_backface_culling = False
def alisa(me, L, k=28):
    """A luz de cada vértice vira a média dos vizinhos virados para o mesmo lado; onde há sombra de verdade, pesa menos."""
    n = len(me.vertices); co = np.empty(n * 3, np.float32); no = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', co); me.vertices.foreach_get('normal', no); co, no = co.reshape(-1, 3), no.reshape(-1, 3)
    t = KDTree(n); [t.insert(c, i) for i, c in enumerate(co)]; t.balance(); k = min(k, n); r = [t.find_n(c, k) for c in co]; I = np.array([[q[1] for q in z] for z in r]); D = np.array([[q[2] for q in z] for z in r]); s = np.clip(D[:, -1:], .004, .09) / 1.6
    w = np.exp(-.5 * (D / s) ** 2) * np.clip((no[I] * no[:, None]).sum(2), 0, 1) ** 6 + 1e-9
    for p in range(3):   # a cada volta a comparação de luz fica mais fina, já sobre o valor limpo
        y = np.log(L @ np.array([.21, .72, .07]) + .01); q = w * np.exp(-.5 * ((y[I] - y[:, None]) / (.9, .5, .35)[p]) ** 2); L = (L[I] * q[..., None]).sum(1) / q.sum(1)[:, None]
    return L
for o in [o for o in bpy.data.objects if o.get('tipo')]:
    me = o.data; g, t = o['grupo'], o['tipo']; nl = len(me.loops); uv = np.empty(nl * 2, np.float32); me.uv_layers['UVMap'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2)
    nm = [s.material.name if s.material else '' for s in o.material_slots]; pi = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', pi); lt = np.empty(len(me.polygons), np.int32); me.polygons.foreach_get('loop_total', lt); mi = np.repeat(pi, lt)
    for i, n in enumerate(nm):
        e = M[n].get('escala') if n in M else None; s = (1 / T[n][0], 1 / T[n][1]) if n in T else (e or (1, 1)); uv[mi == i] *= np.array(s, np.float32)
    me.uv_layers['UVMap'].data.foreach_set('uv', uv.ravel()); c = np.empty(nl * 4, np.float32); me.color_attributes['Cor'].data.foreach_get('color', c); f = c.reshape(-1, 4)[:, 0]
    fp = f'renders/site/luz/{g}_{t}.npy'; col = np.ones((nl, 4), np.float32); col[:, 3] = f / 2
    if t != 'luz' and os.path.exists(fp): vi = np.empty(nl, np.int32); me.loops.foreach_get('vertex_index', vi); col[:, :3] = cod(alisa(me, np.minimum(np.load(fp)[:, :3], 12)))[vi]
    for a in ('Cor', 'LuzV'):
        if a in me.color_attributes: me.color_attributes.remove(me.color_attributes[a])
    a = me.color_attributes.new('_LUZ', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', col.ravel())
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; p = os.path.abspath(f'renders/site/glb/{g}__{t}.glb')
    bpy.ops.export_scene.gltf(filepath=p, use_selection=True, export_image_format='NONE', export_vertex_color='NONE', export_attributes=True, export_yup=True, export_apply=False, export_extras=True, export_animations=False); print('GLB', g, t, os.path.getsize(p) // 1024, 'KB', flush=True)
