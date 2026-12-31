"""Luz, câmera e render. Uso: blender -b renders/casa.blend -P scripts/shot.py -- camera saida.png largura amostras [ev]"""
import bpy, sys, math, os, json
import numpy as np
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; cam, out, W, N = A[0], A[1], int(A[2]), int(A[3]); S = bpy.context.scene; ROOT = os.getcwd()
AZ, EL = 35.6, 38.1      # sol de 21 de junho, 10h (hora do sol), latitude 19,5 sul: azimute a leste do norte e altura
CAM = {  # posição, alvo, lente, proporção, ev, abertura, foco
 'sala':    ((3.05, 2.55, 1.32), (1.62, 6.9, 1.32), 21, 16 / 9, 2.85, 5.6, 3.2),
 'cozinha': ((3.45, 5.6, 1.35), (1.35, 0.6, 1.35), 22, 16 / 9, 3.6, 5.6, 3.6),
 'canto':   ((2.75, 4.05, 1.15), (.35, 5.75, 1.15), 35, 16 / 9, 2.7, 4, 2.4),
 'filtro':  ((2.35, 2.95, 1.32), (.75, .5, 1.32), 38, 16 / 9, 3.6, 4, 2.6),
 'pe':      ((2.75, 2.25, 1.35), (1.75, 6.9, 1.35), 20, 9 / 16, 2.85, 5.6, 3.4),
 'quarto1': ((4.72, 4.62, 1.40), (8.1, 5.75, .95), 20, 16 / 9, 2.8, 5.6, 2.8),
 'quarto2': ((4.62, 2.42, 1.42), (7.05, .75, .98), 20, 16 / 9, 4.7, 5.6, 2.4),
 'banheiro': ((5.95, 3.36, 1.42), (8.1, 3.20, 1.08), 18, 16 / 9, 2.2, 8, 1.8),
 'corredor': ((3.0, 3.35, 1.45), (6.5, 3.40, 1.30), 26, 16 / 9, 2.3, 5.6, 2.4),
 'topo':    ((4.2, 3.95, 14), (4.2, 3.95, 0), 40, 1.15, .9, 11, 12)}[cam]
im = bpy.data.images.load(f'{ROOT}/assets/hdri/kloofendal_38d_partly_cloudy.hdr', check_existing=True); w, h = im.size
px = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(px); L = px.reshape(h, w, 4)[:, :, :3].sum(2); j, i = np.unravel_index(L.argmax(), L.shape); u, v = (i + .5) / w, (j + .5) / h; el = (v - .5) * 180; ts = -(u - .5) * 2 * math.pi
rot = ts - math.radians(90 - AZ); print(f'SOL no ceu: altura {el:.1f} graus (alvo {EL}), pico {L.max():.0f}')
wd = bpy.data.worlds.new('ceu'); S.world = wd; wd.use_nodes = True; t = wd.node_tree; t.nodes.clear(); E = t.nodes.new('ShaderNodeTexEnvironment'); E.image = im; M = t.nodes.new('ShaderNodeMapping'); M.inputs['Rotation'].default_value = (0, 0, rot); G = t.nodes.new('ShaderNodeTexCoord'); B = t.nodes.new('ShaderNodeBackground'); O = t.nodes.new('ShaderNodeOutputWorld')
t.links.new(G.outputs['Generated'], M.inputs[0]); t.links.new(M.outputs[0], E.inputs[0]); t.links.new(E.outputs[0], B.inputs[0]); t.links.new(B.outputs[0], O.inputs[0]); wd.cycles.sampling_method = 'MANUAL'; wd.cycles.sample_map_resolution = 2048
def portal(loc, rot, sx, sy):
    l = bpy.data.lights.new('portal', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = sx, sy; l.cycles.is_portal = True; o = bpy.data.objects.new('portal', l); o.location = loc; o.rotation_euler = rot; S.collection.objects.link(o)
if cam != 'topo':
    portal((2.05, 6.92, 1.15), (-math.pi / 2, 0, 0), 2.8, 2.3); portal((2.05, -.03, 1.62), (math.pi / 2, 0, 0), 1.4, 1.05); portal((6.15, 6.93, 1.55), (-math.pi / 2, 0, 0), 1.6, 1.2); portal((6.15, -.03, 1.55), (math.pi / 2, 0, 0), 1.6, 1.2); portal((8.43, 3.4, 1.87), (0, math.pi / 2, 0), .55, .6)
pos, tgt, lens, asp, ev, fst, foc = CAM; ev += float(A[4]) if len(A) > 4 else 0
c = bpy.data.cameras.new(cam); o = bpy.data.objects.new(cam, c); S.collection.objects.link(o); S.camera = o; o.location = pos; o.rotation_euler = (Vector(tgt) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); c.lens = lens; c.sensor_width = 36; c.sensor_fit = 'HORIZONTAL' if asp >= 1 else 'VERTICAL'; c.clip_start = .05; c.dof.use_dof = True; c.dof.aperture_fstop = fst; c.dof.focus_distance = foc
if cam == 'topo':
    o.rotation_euler = (0, 0, 0)
    for q in S.objects:
        if q.name.startswith(('teto', 'laje_topo', 'laje_var_topo', 'verga')): q.hide_render = True
R = S.render; R.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', d.type == 'METAL') for d in p.devices]
Y = S.cycles; Y.device = 'GPU'; Y.samples = N; Y.use_adaptive_sampling = True; Y.adaptive_threshold = .02; Y.use_denoising = True; Y.denoiser = 'OPENIMAGEDENOISE'; Y.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; Y.max_bounces = 12; Y.diffuse_bounces = 6; Y.glossy_bounces = 5; Y.transparent_max_bounces = 24; Y.transmission_bounces = 8; Y.sample_clamp_indirect = 8; Y.caustics_reflective = Y.caustics_refractive = False; Y.blur_glossy = .5
S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = ev
R.resolution_x, R.resolution_y = (W, round(W / asp)); R.resolution_percentage = 100; R.image_settings.file_format = 'PNG'; R.filepath = os.path.abspath(out); R.use_persistent_data = False
import time; k = time.time()
if 'FILME' not in os.environ: bpy.ops.render.render(write_still=True); print(f'RENDER {cam} {time.time()-k:.0f}s')
