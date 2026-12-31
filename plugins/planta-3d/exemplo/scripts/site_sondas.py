"""Reflexo de cada cômodo e a vista de fora, em 360 graus. blender -b renders/site/site.blend -P scripts/site_sondas.py -- [nome...]"""
import bpy, sys, os, time, math
SO = sys.argv[sys.argv.index('--') + 1:]; os.environ['FILME'] = '1'; sys.argv = ['x', '--', 'sala', 'x.png', '64', '128']; exec(open('scripts/shot.py').read())
PONTO = {'sala': (2.3, 4.4, 1.35), 'cozinha': (2.6, 2.1, 1.35), 'quarto1': (5.6, 4.9, 1.4), 'quarto2': (5.6, 1.9, 1.4), 'banheiro': (6.9, 3.4, 1.45), 'corredor': (4.9, 3.4, 1.4), 'hall': (-1.2, 3.2, 1.4), 'varanda': (2.0, 7.4, 1.4), 'fora': (4.0, 4.5, 1.6)}
c.type = 'PANO'; c.panorama_type = 'EQUIRECTANGULAR'; c.dof.use_dof = False; o.rotation_mode = 'XYZ'; o.rotation_euler = (math.pi / 2, 0, 0); c.clip_start = .02
R.image_settings.file_format = 'OPEN_EXR'; R.image_settings.color_depth = '16'; R.image_settings.color_mode = 'RGB'; os.makedirs('renders/site/sondas', exist_ok=True); casa = [q for q in S.objects if q.get('tipo') or q.name == 'oculto']
for n, p in PONTO.items():
    if SO and n not in SO: continue
    fora = n == 'fora'; o.location = p; R.resolution_x, R.resolution_y = (8192, 4096) if fora else (1024, 512); Y.samples = 96 if fora else 192
    for q in casa: q.visible_camera = not fora
    k = time.time(); R.filepath = f'{ROOT}/renders/site/sondas/{n}.exr'; bpy.ops.render.render(write_still=True); print(f'SONDA {n} {time.time() - k:.0f}s', flush=True)
# a conversão de luz para cor do Blender (AgX, contraste médio alto) vira uma tabela, e o site usa a mesma
import numpy as np
n = 48; g = 2 ** (np.linspace(-12, 7, n)); r, gr, b = np.meshgrid(g, g, g, indexing='ij'); a = np.stack([r, gr, b, np.ones_like(r)], -1).transpose(2, 1, 0, 3).reshape(n * n, n, 4)
im = bpy.data.images.new('lut', n, n * n, float_buffer=True); im.colorspace_settings.name = 'Linear Rec.709'; im.pixels.foreach_set(a.astype(np.float32).ravel()); S.view_settings.exposure = 0
s = R.image_settings; s.file_format = 'PNG'; s.color_depth = '16'; s.color_mode = 'RGB'; im.save_render(ROOT + '/renders/site/sondas/lut.png', scene=S); print('LUT PRONTA')
