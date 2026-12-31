"""Filme do passeio. Uso: FILME=1 blender -b renders/casa.blend -P scripts/film.py -- plano largura amostras passo
Grava cada quadro em renders/filme_<largura>/<plano>/NNNN.png e pula os que já existem: dá para parar e continuar."""
import bpy, sys, os, math
from mathutils import Vector
os.environ['FILME'] = '1'; B = sys.argv[sys.argv.index('--') + 1:]; nome, LARG, AM, PASSO = B[0], int(B[1]), int(B[2]), int(B[3]); FPS = 24; ASP = 4 / 3
sys.argv = ['x', '--', 'topo' if nome == '1_planta' else 'sala', 'x.png', str(LARG), str(AM)]; exec(open('scripts/shot.py').read())
# plano: lista de (segundo, posição, alvo, ev), lente
P_ = {
 '1_planta':   (34, [(0, (4.2, 3.95, 14.2), (4.2, 3.95, 0), .5), (2.9, (4.2, 3.95, 13.7), (4.2, 3.95, 0), .5), (5.0, (4.2, -1.9, 11.2), (4.2, 3.75, .2), .5)]),
 '2_entrada':  (20, [(0, (-1.95, 3.2, 1.50), (2.0, 3.2, 1.36), 1.7), (1.6, (-1.40, 3.2, 1.48), (2.2, 3.2, 1.34), 1.8), (3.2, (.35, 3.22, 1.46), (3.0, 4.1, 1.28), 2.5), (4.6, (1.30, 3.36, 1.43), (2.7, 6.2, 1.18), 2.75), (7.4, (2.35, 3.95, 1.36), (.95, 6.1, 1.0), 2.75)]),
 '3_cozinha':  (21, [(0, (3.35, 5.7, 1.42), (1.5, .8, 1.25), 3.1), (4.0, (3.02, 4.25, 1.38), (1.35, .6, 1.22), 3.3)]),
 '4_filtro':   (36, [(0, (2.55, 2.9, 1.38), (.95, .45, 1.22), 3.6), (2.8, (2.15, 2.72, 1.33), (.68, .45, 1.24), 3.6)]),
 '5_quarto':   (19, [(0, (2.9, 3.42, 1.48), (7, 3.42, 1.25), 2.4), (1.7, (4.35, 3.42, 1.47), (6.6, 3.75, 1.2), 2.4), (3.0, (4.74, 3.85, 1.46), (5.6, 5.6, 1.15), 2.6), (4.2, (4.76, 4.42, 1.45), (7.4, 5.55, .95), 2.8), (5.6, (4.95, 4.62, 1.43), (8.1, 5.62, .88), 2.8)]),
 '6_escritorio': (20, [(0, (4.50, 2.36, 1.48), (7.2, .75, .95), 4.6), (3.0, (4.95, 2.14, 1.42), (7.6, 1.05, .95), 4.6)]),
 '7_banheiro': (18, [(0, (5.55, 3.40, 1.45), (8.1, 3.24, 1.15), 2.2), (3.0, (6.02, 3.38, 1.42), (8.1, 3.18, 1.08), 2.2)]),
 '8_fim':      (22, [(0, (1.55, 4.55, 1.42), (2.75, 7.6, 1.18), 2.4), (3.4, (2.72, 6.05, 1.48), (2.55, 8.9, 1.22), 1.7)]),
}
lens, K = P_[nome]; N_ = round(K[-1][0] * FPS)
def ease(t): return t * t * (3 - 2 * t)
def interp(t):
    """Começo e fim suaves e, no meio, uma curva que passa por todos os pontos."""
    T = K[-1][0]; u = t / T; e = .16; u = (u * u / (2 * e) if u < e else (u - e / 2 if u < 1 - e else 1 - e - (1 - u) ** 2 / (2 * e))) / (1 - e); t = max(0, min(T, u * T))
    i = max(j for j in range(len(K) - 1) if K[j][0] <= t); a, b = K[i], K[i + 1]; s = (t - a[0]) / (b[0] - a[0]); H_ = b[0] - a[0]
    def tang(j, k):
        if j in (0, len(K) - 1): j2 = 1 if j == 0 else len(K) - 2; return (Vector(K[j2][k]) - Vector(K[j][k])) / (K[j2][0] - K[j][0])
        return (Vector(K[j + 1][k]) - Vector(K[j - 1][k])) / (K[j + 1][0] - K[j - 1][0])
    if nome == '1_planta':   # câmera na vertical até a casa terminar de crescer: só a altura muda antes disso
        t0 = tang; tang = lambda j, k: Vector((0, 0, t0(j, k).z)) if k == 1 else Vector((0, 0, 0))
    h = lambda k: (2 * s**3 - 3 * s**2 + 1) * Vector(a[k]) + (s**3 - 2 * s**2 + s) * H_ * tang(i, k) + (-2 * s**3 + 3 * s**2) * Vector(b[k]) + (s**3 - s**2) * H_ * tang(i + 1, k)
    return h(1), h(2), a[3] + (b[3] - a[3]) * ease(s)
S.render.fps = FPS; S.frame_start = 0; S.frame_end = N_ - 1; c.lens = lens; c.sensor_fit = 'HORIZONTAL'; R.resolution_x, R.resolution_y = LARG, 2 * round(LARG / ASP / 2); prev = None
for f in range(-1, N_ + 1):
    p, a, ev_ = interp(max(0, min(K[-1][0], f / FPS))); d = a - p; q = d.to_track_quat('-Z', 'Y')
    if nome == '1_planta': from mathutils import Euler; q = Euler((math.atan2(d.y, -d.z), 0, 0)).to_quaternion()
    o.rotation_mode = 'QUATERNION'
    if prev and prev.dot(q) < 0: q.negate()
    prev = q.copy(); o.location = p; o.rotation_quaternion = q; c.dof.focus_distance = max(1.2, min(d.length, 4.5)) if nome != '1_planta' else d.length; S.view_settings.exposure = ev_
    o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f); c.dof.keyframe_insert('focus_distance', frame=f); S.keyframe_insert('view_settings.exposure', frame=f)
if nome == '1_planta':
    # a planta desenhada fica no chão; o plano de corte da câmera sobe e a casa cresce a partir dela
    # dentro da casa o desenho some; em volta o papel fica, com as cotas, como base de maquete
    for q_ in S.objects:
        if q_.name.startswith('hall') or any(k.name in ('fora', 'hall') for k in q_.users_collection): q_.hide_render = True
    im_ = bpy.data.images.load(ROOT + '/out/planta.png'); m = bpy.data.materials.new('papel_planta'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N = t.nodes.new; O = N('ShaderNodeOutputMaterial'); E = N('ShaderNodeBsdfDiffuse'); I = N('ShaderNodeTexImage'); I.image = im_; I.extension = 'EXTEND'; T = N('ShaderNodeBsdfTransparent'); X = N('ShaderNodeMixShader'); L_ = N('ShaderNodeLightPath'); Q = N('ShaderNodeMath'); Q.operation = 'MULTIPLY'
    G_ = N('ShaderNodeNewGeometry'); V_ = N('ShaderNodeSeparateXYZ'); t.links.new(G_.outputs['Position'], V_.inputs[0])
    def op(k, a, b):
        n = N('ShaderNodeMath'); n.operation = k
        for i_, v in enumerate((a, b)):
            if isinstance(v, (int, float)): n.inputs[i_].default_value = v
            else: t.links.new(v, n.inputs[i_])
        return n.outputs[0]
    def dentro(x0, y0, x1, y1): x, y = V_.outputs[0], V_.outputs[1]; return op('MULTIPLY', op('MULTIPLY', op('GREATER_THAN', x, x0), op('LESS_THAN', x, x1)), op('MULTIPLY', op('GREATER_THAN', y, y0), op('LESS_THAN', y, y1)))
    ins = op('MAXIMUM', dentro(0, 0, 8.4, 6.9), dentro(-.02, 6.89, 4.12, 8.13)); t.links.new(L_.outputs['Is Camera Ray'], Q.inputs[0]); fac = op('MAXIMUM', op('SUBTRACT', 1.0, ins), Q.outputs[0])
    t.links.new(I.outputs[0], E.inputs[0]); EM = N('ShaderNodeEmission'); EM.inputs[1].default_value = 1.5; t.links.new(I.outputs[0], EM.inputs[0]); SH = N('ShaderNodeMixShader'); RV = N('ShaderNodeValue'); SF = op('MULTIPLY', RV.outputs[0], op('SUBTRACT', 1.0, ins)); t.links.new(SF, SH.inputs[0]); t.links.new(EM.outputs[0], SH.inputs[1]); t.links.new(E.outputs[0], SH.inputs[2])
    for f, v in ((0, 0), (22, 0), (62, 1)): RV.outputs[0].default_value = v; RV.outputs[0].keyframe_insert('default_value', frame=f)   # a sombra da casa só aparece quando ela cresce
    t.links.new(fac, X.inputs[0]); t.links.new(T.outputs[0], X.inputs[1]); t.links.new(SH.outputs[0], X.inputs[2]); t.links.new(X.outputs[0], O.inputs[0])
    for f, v in ((0, 1), (30, 1), (54, 0)): Q.inputs[1].default_value = v; Q.inputs[1].keyframe_insert('default_value', frame=f)
    me = bpy.data.meshes.new('planta'); g = 30; W_, H_ = 11.0, 10.3; me.from_pydata([(x, y, .022) for x, y in ((-g, -g), (g, -g), (g, g), (-g, g))], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for li, l in enumerate(me.loops): co = me.vertices[l.vertex_index].co; uv.data[li].uv = ((co.x + 1.3) / W_, (co.y + 1.1) / H_)
    me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new('planta', me))
    for f in range(0, N_ + 1):
        z = o.animation_data and interp(min(K[-1][0], f / FPS))[0].z; fc = min(f, 56) if 'PAREDE_PRETA' in os.environ else f; u = ease(max(0, min(1, (fc - 20) / 46))); c.clip_start = max(.05, z - (.0225 + u * 3.0)) if u < 1 else .05; c.keyframe_insert('clip_start', frame=f)
if nome == '2_entrada':
    # a porta de entrada abre para dentro antes de a câmera chegar
    F_ = [q_ for q_ in S.objects if q_.get('vao') == 'entrada']; fo = next(q_ for q_ in F_ if q_.name.startswith('porta')); bb = [fo.matrix_world @ Vector(v) for v in fo.bound_box]
    e = bpy.data.objects.new('dobradica', None); S.collection.objects.link(e); e.location = (max(v.x for v in bb), min(v.y for v in bb), 0); bpy.context.view_layer.update(); print('PORTA', len(F_), 'peças')
    for q_ in F_: mw = q_.matrix_world.copy(); q_.parent = e; q_.matrix_parent_inverse = e.matrix_world.inverted(); q_.matrix_world = mw
    for f, g_ in ((8, 0), (46, -92)): e.rotation_euler.z = math.radians(g_); e.keyframe_insert('rotation_euler', frame=f)
if 'FUNDO' in os.environ:
    # só a distância de cada pixel e a posição da câmera, para alinhar os quadros vizinhos em estabiliza.py
    import json
    out_ = f'{ROOT}/renders/fundo_{LARG}/{nome}'; os.makedirs(out_, exist_ok=True); cams = []
    for q_ in S.objects:
        if any(m_.material and m_.material.name == 'vidro' for m_ in q_.material_slots): q_.hide_render = True
    S.view_layers[0].use_pass_z = True; Y.samples = 1; Y.use_denoising = False; Y.use_adaptive_sampling = False; Y.pixel_filter_type = 'BOX'; Y.filter_width = .01; Y.max_bounces = 0; Y.transparent_max_bounces = 16; c.dof.use_dof = False; R.use_motion_blur = False; R.use_persistent_data = True; R.use_compositing = False
    R.image_settings.media_type = 'MULTI_LAYER_IMAGE'; R.image_settings.file_format = 'OPEN_EXR_MULTILAYER'; R.image_settings.color_depth = '32'; R.image_settings.exr_codec = 'ZIP'
    import time; k0 = time.time()
    for f in range(0, N_, PASSO):
        S.frame_set(f); cams.append([f, [list(r) for r in o.matrix_world], c.lens]); R.filepath = f'{out_}/{f:04d}.exr'; os.path.exists(R.filepath) or bpy.ops.render.render(write_still=True)
    json.dump(cams, open(f'{out_}/cameras.json', 'w')); print(f'PLANO fundo {nome} {(time.time()-k0)/len(cams):.2f}s por quadro'); sys.exit(0)
R.use_motion_blur = 'SEMBLUR' not in os.environ; R.motion_blur_shutter = .5; R.use_persistent_data = True; Y.adaptive_threshold = .03
out_ = f'{ROOT}/renders/' + ('parede_preta' if 'PAREDE_PRETA' in os.environ else f'filme_{LARG}/{nome}'); os.makedirs(out_, exist_ok=True); import time; k0 = time.time(); n = 0
BLUR = R.use_motion_blur
for f in (range(57, 67) if 'PAREDE_PRETA' in os.environ else range(0, N_, PASSO)):
    R.use_motion_blur = BLUR and not (nome == '1_planta' and f < 22)   # com desfoque, o corte raspa no papel e mancha
    fp = f'{out_}/{f:04d}.png'
    if os.path.exists(fp) and os.path.getsize(fp) > 1000: continue
    kq = time.time(); S.frame_set(f); R.filepath = fp; bpy.ops.render.render(write_still=True); n += 1; print(f'QUADRO {nome} {f} {time.time()-kq:.1f}s', flush=True)
print(f'PLANO {nome}: {n} quadros de {N_}, {(time.time()-k0)/max(1,n):.1f}s por quadro')
