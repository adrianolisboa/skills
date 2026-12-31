"""Grava a luz da casa nas superfícies e nos vértices. blender -b renders/site/site.blend -P scripts/site_luz.py -- <amostras> [grupo...]
Texturas em renders/site/luz/<grupo>.npy (luz linear, sem a cor do material); vértices em <grupo>_v.npy. Pula o que já existe."""
import bpy, sys, os, time, json
import numpy as np
ROOT = os.getcwd(); B = sys.argv[sys.argv.index('--') + 1:]; AM = int(B[0]); SO = B[1:]
os.environ['FILME'] = '1'; sys.argv = ['x', '--', 'sala', 'x.png', '64', '16']; exec(open('scripts/shot.py').read())
for q in [q for q in S.objects if q.type == 'LIGHT' and q.data.type == 'AREA' and q.data.cycles.is_portal]: pass
S.render.engine = 'CYCLES'; Y.samples = AM; Y.use_adaptive_sampling = False; Y.use_denoising = False; Y.max_bounces = 10; Y.diffuse_bounces = 8; Y.sample_clamp_indirect = 6; Y.caustics_reflective = Y.caustics_refractive = False
K = S.render.bake; K.use_pass_direct = K.use_pass_indirect = True; K.use_pass_color = False; K.use_clear = True; K.margin = 0; K.use_selected_to_active = False
TAM = {'casca_sala': 2048, 'casca_quarto1': 2048, 'casca_quarto2': 1536, 'casca_banheiro': 1024, 'casca_corredor': 1024, 'casca_varanda': 1024, 'casca_hall': 128, 'hall': 1536, 'cozinha': 1536, 'sala': 1536, 'quarto1': 1536, 'quarto2': 1536, 'banheiro': 1024, 'corredor': 256, 'porta': 512, 'varanda': 512}
os.makedirs('renders/site/luz', exist_ok=True); obs = [q for q in S.objects if q.get('tipo')]
for q in sorted(obs, key=lambda q: q.name):
    g, t = q['grupo'], q['tipo']; fp = f'renders/site/luz/{g}{"" if t == "luz" else "_" + t}.npy'
    if (SO and g not in SO) or os.path.exists(fp) or (t == 'claro' and not any(m and m.name == 'voal' for m in q.data.materials)): continue
    k0 = time.time(); bpy.ops.object.select_all(action='DESELECT'); q.select_set(True); bpy.context.view_layer.objects.active = q
    if t == 'luz':
        n = TAM[g]; im = bpy.data.images.new('luz_' + g, n, n, alpha=True, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; im.generated_color = (0, 0, 0, 0); q.data.uv_layers.active = q.data.uv_layers['Luz']
        for m in q.data.materials:
            nd = m.node_tree.nodes.get('LUZ') or m.node_tree.nodes.new('ShaderNodeTexImage'); nd.name = 'LUZ'; nd.image = im; m.node_tree.nodes.active = nd
        bpy.ops.object.bake(type='DIFFUSE', uv_layer='Luz', margin=0, target='IMAGE_TEXTURES', use_clear=True); a = np.empty(n * n * 4, np.float32); im.pixels.foreach_get(a); a = a.reshape(n, n, 4)
        q.data.uv_layers.active = q.data.uv_layers['UVMap']; bpy.data.images.remove(im)
    else:
        q.data.color_attributes.active_color = q.data.color_attributes['LuzV']; bpy.ops.object.bake(type='DIFFUSE', target='VERTEX_COLORS'); at = q.data.color_attributes['LuzV']; a = np.empty(len(at.data) * 4, np.float32); at.data.foreach_get('color', a); a = a.reshape(-1, 4)
    np.save(fp, a); v = a[..., :3][a[..., 3] > .5] if t == 'luz' else a[:, :3]; print(f'LUZ {g} {t} {time.time() - k0:.0f}s cobertura {(a[..., 3] > .5).mean():.2f} mediana {np.median(v):.4f} p99 {np.percentile(v, 99):.3f} max {v.max():.2f}', flush=True)
print('LUZ PRONTA')
