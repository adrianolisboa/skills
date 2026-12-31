# Executado dentro do build.py: corredor do prédio, do lado de fora da porta de entrada.
c = 'hall'; HX, HY0, HY1, HH = -2.6, 1.75, 5.05, 2.55
pbr('barra', (.40, .46, .36), .55, rvar=.05); pbr('capacho', (.19, .13, .08), .95, bump=.9, bscale=420, rvar=.05)
box('hall_piso', (HX, HY0, -.10), (0, HY1, 0), 'granilite', c, 0); box('hall_teto', (HX, HY0, HH), (0, HY1, HH + .1), 'teto', c, 0)
def parede_h(a, b, eixo, s):
    """Parede com barrado até 1,10 m, filete e rodapé. eixo = lado fino; s = para onde ela olha."""
    box('hall_p', a, b, 'parede', c, 0)
    def capa(z0, z1, e, mat):
        p, q = list(a), list(b); p[2], q[2] = z0, z1
        if s > 0: p[eixo] = b[eixo] - .001; q[eixo] = b[eixo] + e
        else: p[eixo] = a[eixo] - e; q[eixo] = a[eixo] + .001
        box('hall_b', p, q, mat, c, .001)
    if a[2] < .5: capa(.08, 1.10, .003, 'barra'); capa(1.10, 1.125, .010, 'madeira'); capa(0, .08, .012, 'granilite')
parede_h((HX - .1, HY0 - .1, 0), (HX, HY1 + .1, HH), 0, 1); parede_h((HX, HY0 - .1, 0), (0, HY0, HH), 1, 1); parede_h((HX, HY1, 0), (0, HY1 + .1, HH), 1, -1)
for a, b, z in ((HY0, 2.698, 0), (3.702, HY1, 0), (2.698, 3.702, 2.152)): parede_h((-.006, a, z), (-.001, b, HH), 0, -1)
# número, campainha, olho mágico, capacho, planta e luz
t_ = bpy.data.curves.new('numero', 'FONT'); t_.body = '52'; t_.size = .19; t_.extrude = .005; t_.bevel_depth = .0008; t_.align_x = 'CENTER'; t_.align_y = 'CENTER'
fp_ = os.path.expanduser('~/Library/Fonts/Montserrat-SemiBold.ttf')
if os.path.exists(fp_): t_.font = bpy.data.fonts.load(fp_)
o = bpy.data.objects.new('numero', t_); o.matrix_world = Matrix(((0, 0, -1, -.013), (-1, 0, 0, 2.38), (0, 1, 0, 1.62), (0, 0, 0, 1))); t_.materials.append(MAT['latao']); coll(c).objects.link(o)
box('campainha', (-.016, 2.35, 1.28), (-.005, 2.41, 1.37), 'branco', c, .003); cyl('campainha', (-.016, 2.38, 1.325), (-.020, 2.38, 1.325), .011, .011, 'latao', c)
ol = cyl('olho', (.095, 3.2, 1.52), (.110, 3.2, 1.52), .012, .012, 'latao', c); ol['vao'] = 'entrada'
box('capacho', (-.72, 2.83, 0), (-.14, 3.57, .016), 'capacho', c, .005)
vaso(-.34, 4.32, 0, .16, .32, 'barro', c); model('pachira_aquatica_01', (-.34, 4.32, .27), 110, 1.0, c, only=['pachira_aquatica_01_leaves_c', 'pachira_aquatica_01_bark_c'])
quadro_y(-1.55, -.95, HY1, 1.35, 2.10, -1, 'arte2', c)
for x in (-1.9, -.75):
    l = bpy.data.lights.new('lampada', 'AREA'); l.shape = 'DISK'; l.size = .16; l.energy = 9; l.color = (1, .80, .58); o = bpy.data.objects.new('lampada', l); o.location = (x, 3.2, HH - .016); coll(c).objects.link(o); lathe('plafon', [(0, 0), (.09, 0), (.095, .008), (.095, .012), (0, .012)], (x, 3.2, HH - .013), 'globo', c)
