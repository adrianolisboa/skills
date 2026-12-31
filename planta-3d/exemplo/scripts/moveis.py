# Executado dentro do build.py: cozinha, sala, varanda e os objetos de uso.
c = 'cozinha'
with bpy.data.libraries.load(ROOT + '/assets/soft.blend') as (s, d): d.objects = list(s.objects)
SOFT = {o.name.split('.')[0]: o for o in d.objects}
def soft(n, at, rot, mat, scale=(1, 1, 1), col='moveis'):
    o = SOFT[n].copy(); o.data = SOFT[n].data.copy(); o.data.materials.clear(); o.data.materials.append(MAT[mat]); o.location = at; o.rotation_mode = 'XYZ'; o.rotation_euler = [math.radians(a) for a in rot]; o.scale = scale; coll(col).objects.link(o); return o
def imagem(name, path):
    m, t, o = lib._nodes(name); b = t.nodes.new('ShaderNodeBsdfPrincipled'); i = t.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(ROOT + '/' + path); u = t.nodes.new('ShaderNodeUVMap'); u.uv_map = 'foto'; t.links.new(u.outputs[0], i.inputs[0]); t.links.new(i.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .75; t.links.new(b.outputs[0], o.inputs[0])
# ---- bancada da pia (sul)
def porta_arm(x0, x1, z0, z1, y, mat, puxador='h', s=1):
    box('porta_arm', (x0 + .0015, y, z0 + .0015), (x1 - .0015, y + s * .019, z1 - .0015), mat, c, .0015, grain=2)
    if puxador == 'h': cyl('puxador', ((x0 + x1) / 2 - .07, y + s * .045, z1 - .05), ((x0 + x1) / 2 + .07, y + s * .045, z1 - .05), .005, .005, 'latao', c); [cyl('puxador', ((x0 + x1) / 2 + q, y + s * .018, z1 - .05), ((x0 + x1) / 2 + q, y + s * .045, z1 - .05), .004, .004, 'latao', c) for q in (-.05, .05)]
yb = .15; box('corpo', (.15, yb, .10), (3.24, .71, .855), 'verde', c, 0); box('rodape_coz', (.15, yb, 0), (3.24, .66, .10), 'escuro', c, 0)
xs = [.15, .77, 1.39, 2.01, 2.63, 3.24]
for i, (a, b) in enumerate(zip(xs, xs[1:])):
    if i == 4: [porta_arm(a, b, z, z2, .712, 'verde') for z, z2 in ((.105, .35), (.35, .60), (.60, .85))]
    elif i == 1: box('forno', (a + .002, .712, .24), (b - .002, .735, .85), 'vidro_preto', c, .003); cyl('puxador', (a + .06, .772, .77), (b - .06, .772, .77), .008, .008, 'inox', c); [cyl('puxador', (q, .73, .77), (q, .772, .77), .006, .006, 'inox', c) for q in (a + .08, b - .08)]; porta_arm(a, b, .105, .238, .712, 'verde', '')
    else: porta_arm(a, b, .105, .85, .712, 'verde')
def tampo(x0, x1, y0, y1, z0, z1, furo=None):
    if not furo: box('tampo', (x0, y0, z0), (x1, y1, z1), 'granilite', c, .003); return
    a, b, p, q = furo; [box('tampo', (r[0], r[1], z0), (r[2], r[3], z1), 'granilite', c, .0008) for r in ((x0, y0, a, y1), (b, y0, x1, y1), (a, y0, b, p), (a, q, b, y1))]
tampo(.15, 3.255, yb, .745, .86, .90, (1.72, 2.30, .27, .62)); box('frontao', (.15, yb, .90), (3.255, yb + .015, .985), 'granilite', c, .002)
for a, b in (((1.71, .26, .70), (2.31, .63, .705)), ((1.71, .26, .70), (1.722, .63, .862)), ((2.298, .26, .70), (2.31, .63, .862)), ((1.71, .26, .70), (2.31, .272, .862)), ((1.71, .618, .70), (2.31, .63, .862))): box('cuba', a, b, 'inox', c, .001)
cyl('torneira', (2.01, .215, .90), (2.01, .215, .93), .024, .022, 'preto', c); tube('torneira', [(2.01, .215, .92), (2.01, .215, 1.18), (2.01, .30, 1.27), (2.01, .39, 1.20), (2.01, .395, 1.15)], .011, 'preto', c); cyl('torneira', (2.035, .215, .97), (2.10, .215, .99), .006, .005, 'preto', c)
box('cooktop', (.80, .22, .90), (1.36, .68, .907), 'vidro_preto', c, .003)
for x, y, r in ((.95, .34, .038), (1.21, .34, .046), (.95, .55, .046), (1.21, .55, .038)):
    cyl('boca', (x, y, .907), (x, y, .918), r, r * .9, 'preto', c); cyl('boca', (x, y, .918), (x, y, .926), r * .7, r * .66, 'preto', c)
    for k in range(4): q = k * math.pi / 2 + .785; box_ = tube('grade', [(x + .025 * math.cos(q), y + .025 * math.sin(q), .945), (x + .095 * math.cos(q), y + .095 * math.sin(q), .945), (x + .10 * math.cos(q), y + .10 * math.sin(q), .91)], .004, 'preto', c)
[cyl('botao', (1.32, .30 + .08 * k, .907), (1.32, .30 + .08 * k, .925), .014, .012, 'inox', c) for k in range(4)]
# azulejo na parede da pia, em volta da janela
for a, b in (((.15, .985), (1.33, 2.6)), ((2.77, .985), (3.95, 2.6)), ((1.33, .985), (2.77, 1.08)), ((1.33, 2.15), (2.77, 2.6))): box('azulejo', (a[0], yb, a[1]), (b[0], yb + .008, b[1]), 'azulejo', c, 0, shift=False)
# prateleiras de madeira
for z in (1.50, 1.86): box('prateleira', (.17, .158, z), (1.24, .40, z + .032), 'madeira', c, .002, grain=0)
for z in (1.50, 1.86): box('prateleira', (2.86, .158, z), (3.28, .40, z + .032), 'madeira', c, .002, grain=0)
# geladeira
g0, g1 = 3.31, 3.92; box('gel', (g0, .20, .03), (g1, .80, 1.80), 'escuro', c, .004); box('gel', (g0, .80, .04), (g1, .86, .62), 'inox', c, .008); box('gel', (g0, .80, .628), (g1, .86, 1.80), 'inox', c, .008)
for a, b in ((.25, .58), (.70, 1.25)): cyl('puxador', (g0 + .06, .90, a), (g0 + .06, .90, b), .009, .009, 'inox', c); [cyl('puxador', (g0 + .06, .86, q), (g0 + .06, .90, q), .007, .007, 'inox', c) for q in (a + .03, b - .03)]
box('painel_gel', (3.27, .15, 0), (3.295, .82, 2.25), 'madeira', c, .002, grain=2); box('arm_gel', (3.295, .15, 1.90), (3.95, .75, 2.25), 'madeira', c, .002, grain=2); box('arm_porta', (3.297, .75, 1.902), (3.948, .769, 2.248), 'madeira', c, .0015, grain=2)
LAMP = []
# ---- ilha com banquetas
box('ilha', (.15, 2.04, .08), (2.18, 2.48, .86), 'madeira', c, 0, grain=2); box('ilha_rod', (.15, 2.07, 0), (2.15, 2.45, .08), 'escuro', c, 0)
x = .16
while x < 2.17: box('ripa', (x, 2.48, .08), (x + .022, 2.50, .86), 'madeira', c, .002, grain=2); x += .034
for k in range(3): porta_arm(.15 + k * .676, .15 + (k + 1) * .676, .085, .855, 2.04, 'verde', 'h', -1)
box('ilha_lado', (2.18, 2.04, .0), (2.20, 2.50, .86), 'madeira', c, .002, grain=2); box('tampo', (.15, 1.99, .86), (2.24, 2.78, .90), 'granilite', c, .003)
def banqueta(x, y, r):
    M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(r), 4, 'Z'); L = []
    L.append(lathe('assento_banq', [(0, .625), (.13, .625), (.162, .634), (.170, .648), (.166, .660), (.15, .662), (.08, .655), (0, .652)], (0, 0, 0), 'madeira', c))
    for k in range(4):
        q = k * math.pi / 2 + .785; a = (.205 * math.cos(q), .205 * math.sin(q), 0); b = (.115 * math.cos(q), .115 * math.sin(q), .632); L.append(cyl('perna', a, b, .013, .017, 'madeira', c))
        q2 = q + math.pi / 2; h_ = .22 if k % 2 else .25; f_ = 1 - h_ / .632; rr = .115 + .09 * f_; L.append(cyl('trava', (rr * math.cos(q), rr * math.sin(q), h_), (rr * math.cos(q2), rr * math.sin(q2), h_), .008, .008, 'preto', c))
    bpy.context.view_layer.update()
    for o in L: o.matrix_world = M @ o.matrix_world
banqueta(1.30, 2.98, 8); banqueta(1.88, 2.88, -21)
for x in (.95, 1.75): model('modern_ceiling_lamp_01', (x, 2.30, H - .953), 30 * x, 1, c); LAMP.append((x, 2.30, H - .953 - .03))
for x, y, z in LAMP:   # a lâmpada fica onde existe luminária: quente e bem mais fraca que o dia
    l = bpy.data.lights.new('lampada', 'SPOT'); l.energy = 13; l.color = (1, .70, .42); l.shadow_soft_size = .09; l.spot_size = 2.4; l.spot_blend = .7; o = bpy.data.objects.new('lampada', l); o.location = (x, y, z); coll(c).objects.link(o)
# ---- filtro de barro
fx, fy = .40, .40
lathe('filtro', [(0, 0), (.108, 0), (.118, .012), (.128, .10), (.128, .20), (.120, .215), (.113, .222), (.119, .232), (.129, .25), (.129, .37), (.121, .395), (.125, .402), (.125, .412), (0, .412)], (fx, fy, .90), 'barro', c)
lathe('filtro_tampa', [(.127, .412), (.130, .418), (.126, .428), (.085, .444), (.03, .452), (.018, .456), (.02, .47), (.024, .482), (.016, .492), (0, .494)], (fx, fy, .90), 'barro', c)
cyl('torneirinha', (fx, fy + .124, .955), (fx, fy + .165, .955), .009, .008, 'branco', c); cyl('torneirinha', (fx, fy + .160, .962), (fx, fy + .160, .925), .009, .007, 'branco', c); cyl('torneirinha', (fx - .018, fy + .160, .968), (fx + .018, fy + .160, .968), .005, .005, 'branco', c)
def copo(x, y, z, r=.032, h_=.10, mat='copo'): return lathe('copo', [(0, .004), (r * .85, .004), (r, h_), (r * .94, h_), (r * .80, .010), (0, .010)], (x, y, z), mat, c, 40)
def xicara(x, y, z, r, mat='ceramica'):
    lathe('xicara', [(0, 0), (.022, 0), (.026, .006), (.038, .03), (.041, .062), (.038, .062), (.034, .03), (.02, .01), (0, .01)], (x, y, z), mat, c, 40); q = math.radians(r); u = Vector((math.cos(q), math.sin(q), 0)); p = Vector((x, y, z)); tube('asa', [p + u * .038 + Vector((0, 0, .05)), p + u * .062 + Vector((0, 0, .042)), p + u * .056 + Vector((0, 0, .02)), p + u * .034 + Vector((0, 0, .018))], .0045, mat, c)
def prato(x, y, z, r=.12, mat='ceramica'): lathe('prato', [(0, 0), (r * .55, 0), (r * .62, .004), (r, .018), (r * .985, .021), (r * .60, .008), (0, .006)], (x, y, z), mat, c, 56)
copo(.58, .47, .90); copo(.63, .39, .90)
model('wooden_cutting_board', (2.62, .185, .925), 0, .9, c, tilt=78); model('wine_bottles_01', (3.06, .30, .90), 40, 1, c, only=['wine_bottles_01_bordeaux']); model('ceramic_vase_02', (3.13, .52, .90), 20, .55, c); model('brass_pot_01', (1.21, .55, .948), 25, .62, c)
for k in range(5): prato(.36, .285, 1.532 + k * .011, .115)
for k in range(3): lathe('tigela', [(0, 0), (.035, 0), (.04, .006), (.07, .045), (.076, .062), (.072, .062), (.036, .012), (0, .010)], (.62, .29, 1.532 + k * .022), 'ceramica', c, 48)
for x, r in ((.80, 60), (.91, 100), (1.04, 35)): xicara(x, .27, 1.532, r)
model('potted_plant_04', (1.10, .28, 1.892), 50, 1.0, c); model('ceramic_vase_04', (.34, .28, 1.892), 200, .62, c); model('wicker_basket_01', (.70, .28, 1.892), 4, .62, c); model('ceramic_vase_01', (3.0, .28, 1.892), 20, .5, c); xicara(2.98, .28, 1.532, 80); xicara(3.10, .30, 1.532, 20, 'barro'); model('potted_plant_04', (3.05, .28, 1.892), 10, .001, c)
# ilha: fruta, café, livro aberto
model('wooden_bowl_02', (.72, 2.42, .90), 0, 2.4, c); model('bananas', (.70, 2.43, .985), 30, 1, c, only=['bananas_bunch'], tilt=0)
for x, y, z, r in ((.80, 2.36, .955, 0), (.64, 2.33, .955, 70), (.83, 2.47, .955, 120)): model('food_lime_01', (x, y, z), r, 1.0, c, tilt=60)
prato(1.52, 2.55, .90, .075); xicara(1.52, 2.55, .906, 200)
def livro(M, w, h_, e, capa, col_='moveis'):
    """Livro liso, sem marca: capa, lombada e miolo. Lombada em x=0, deitado em z."""
    L = [box('livro', (0, 0, 0), (w, h_, .002), capa, col_, .0006), box('livro', (0, 0, e - .002), (w, h_, e), capa, col_, .0006), box('livro', (-.001, 0, 0), (.0025, h_, e), capa, col_, .0008), box('miolo', (.002, .003, .002), (w - .004, h_ - .003, e - .002), 'papel', col_, 0)]
    for o in L: o.matrix_world = M
def pilha(x, y, z, itens, col_='moveis'):
    for w, h_, e, capa, r in itens: livro(Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(r), 4, 'Z') @ Matrix.Translation((-w / 2, -h_ / 2, 0)), w, h_, e, capa, col_); z += e + .0005
    return z
def fila(x, y, z, itens, s=1):
    for w, h_, e, capa, inc in itens: livro(Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(inc), 4, 'X') @ Matrix(((-s, 0, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))), w, h_, e, capa); y += e + .001 + (.03 if inc else 0)
# ---- sala: sofá na parede oeste, virado para o rack
c = 'moveis'; sx, sy = .19, 5.42; L = 2.16
box('sofa_base', (sx, sy - L / 2 + .02, .12), (sx + .90, sy + L / 2 - .02, .27), 'linho', c, .03, seg=4); box('sofa_costas', (sx, sy - L / 2 + .06, .20), (sx + .17, sy + L / 2 - .06, .74), 'linho', c, .055, seg=5)
for s in (-1, 1): y = sy + s * (L / 2 - .075); box('sofa_braco', (sx, y - .085, .12), (sx + .92, y + .085, .60), 'linho', c, .07, seg=6)
for y in (sy - .95, sy + .95):
    for x in (sx + .08, sx + .82): cyl('pe_sofa', (x, y, 0), (x, y, .125), .014, .019, 'madeira', c)
soft('assento_a', (sx + .52, sy - .466, .255), (0, 0, 90), 'linho', (.98, .92, 1)); soft('assento_b', (sx + .52, sy + .468, .255), (0, 0, 90.6), 'linho', (.98, .92, 1))
soft('encosto_a', (sx + .20, sy - .46, .665), (0, 76, 0), 'linho', (1, 1, 1)).rotation_euler = (math.radians(90), 0, math.radians(90)); soft('encosto_b', (sx + .20, sy + .47, .665), (0, 0, 0), 'linho')
for o in coll(c).objects:
    if o.name.startswith('encosto'):
        a_ = 'encosto_a' in o.name; o.rotation_euler = (0, 0, 0); o.matrix_world = Matrix.Translation((sx + .20, sy + (-.46 if a_ else .47), .665)) @ Matrix.Rotation(math.radians(-13 if a_ else -11), 4, 'Y') @ Matrix.Rotation(math.radians(90 + (1.5 if a_ else -1)), 4, 'Z') @ Matrix.Rotation(math.radians(90), 4, 'X') @ Matrix.Translation((0, 0, -.0)) @ Matrix.Rotation(math.pi, 4, 'Y')
def almofada(n, y, x, z, rz, tilt, mat, roll=0):
    o = soft(n, (0, 0, 0), (0, 0, 0), mat); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Rotation(math.radians(90 - tilt), 4, 'Y') @ Matrix.Rotation(math.radians(roll), 4, 'Z')
almofada('almofada_a', sy - .74, sx + .50, .655, 10, 24, 'terracota', 4); almofada('almofada_b', sy - .42, sx + .60, .625, -14, 30, 'verde_pano', -9); almofada('almofada_b', sy + .60, sx + .47, .625, -9, 24, 'terracota', 7)
o = soft('manta', (0, 0, 0), (0, 0, 0), 'manta'); o.matrix_world = Matrix.Translation((sx + .56, sy + L / 2 - .075, .008)) @ Matrix.Rotation(math.pi, 4, 'Z')
# tapete, mesa e poltrona
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=150, y_segments=190, size=.5)
from mathutils import noise
for v in bm.verts: x, y = v.co.x * 1.75, v.co.y * 2.35; e = min(.875 - abs(x), 1.175 - abs(y)); v.co = Vector((x + .006 * noise.noise(Vector((y * 4, 1, 0))), y + .006 * noise.noise(Vector((x * 4, 5, 0))), min(.013, .002 + e * .5) + .0018 * noise.noise(Vector((x * 60, y * 60, 0))) + .003 * max(0, noise.noise(Vector((x * 1.6, y * 1.6, 3))))))
o = mesh('tapete', bm, 'tapete', c, smooth=True); o.location = (1.98, 5.36, .001)
for i in range(150):
    for s in (-1, 1): x = 1.98 - .87 + i * 1.74 / 149; cyl('franja', (x, 5.36 + s * 1.17, .006), (x + R.uniform(-.012, .012), 5.36 + s * (1.17 + R.uniform(.045, .065)), .003), .0028, .0016, 'papel', c, 6)
model('coffee_table_round_01', (1.92, 5.30, .012), 20, .66); mz = .012 + .49 * .66
topo = pilha(1.76, 5.40, mz + .002, [(.21, .28, .024, 'capa5', 14), (.17, .24, .03, 'capa1', 25)])
c_ = c; c = 'moveis'; xicara(2.04, 5.14, mz + .001, 30); model('ceramic_vase_04', (2.05, 5.46, mz + .001), 40, .55)
model('modern_arm_chair_01', (2.92, 6.02, .0), -58, .86)
# rack ripado, TV e coisas
model('modern_wooden_cabinet', (3.67, 5.36, 0), -90, .92, only=['modern_wooden_cabinet_body', 'modern_wooden_cabinet_door_r', 'modern_wooden_cabinet_door_l']); rz = .68 * .92
box('tv', (3.915, 4.78, .98), (3.95, 5.90, 1.62), 'preto', c, .004); box('tv_tela', (3.9135, 4.788, .99), (3.916, 5.892, 1.612), 'vidro_preto', c, 0)
model('ceramic_vase_01', (3.70, 6.28, rz), 0, .85); model('ceramic_vase_02', (3.68, 6.06, rz), 10, .5); model('standing_picture_frame_01', (3.70, 4.62, rz), -78, 1.0); model('wooden_bowl_02', (3.62, 4.40, rz), 0, 1.4)
fila(3.80, 4.74, rz, [(.17, .24, .028, 'capa3', 0), (.16, .22, .022, 'capa5', 0), (.18, .26, .035, 'capa1', 0), (.15, .21, .018, 'capa4', 0), (.17, .235, .026, 'capa2', 0), (.16, .23, .02, 'capa3', 0)]); model('potted_plant_04', (3.70, 5.62, rz), 0, 1.1)
# quadro sobre o sofá
box('quadro_m', (.15, 5.02, 1.06), (.182, 5.82, 2.14), 'madeira', c, .003, grain=2); imagem('arte', 'assets/arte.jpg')
def painel(n, x, y0, y1, z0, z1, mat):
    me = bpy.data.meshes.new(n); me.from_pydata([(x, y1, z0), (x, y0, z0), (x, y0, z1), (x, y1, z1)], [], [(0, 1, 2, 3)]); me.flip_normals(); u = me.uv_layers.new(name='foto')
    for li, l in enumerate(me.loops): co = me.vertices[l.vertex_index].co; u.data[li].uv = ((co.y - y0) / (y1 - y0), (co.z - z0) / (z1 - z0))
    o = bpy.data.objects.new(n, me); me.materials.append(MAT[mat]); coll(c).objects.link(o)
box('passe', (.18, 5.045, 1.085), (.1835, 5.795, 2.115), 'papel', c, 0); painel('arte', .1842, 5.10, 5.74, 1.14, 2.06, 'arte')
# planta grande no canto, vaso de barro
def vaso(x, y, z, r, h_, mat='barro', col_=c):
    lathe('vaso', [(0, 0), (r * .68, 0), (r * .72, .01), (r * .95, h_ * .82), (r * 1.04, h_ * .84), (r * 1.06, h_), (r * .96, h_), (r * .92, h_ * .86), (0, h_ * .86)], (x, y, z), mat, col_); lathe('terra', [(0, h_ * .885), (r * .5, h_ * .89), (r * .93, h_ * .87)], (x, y, z), 'terra', col_)
vaso(.42, 6.46 - .02, 0, .17, .32); pq = ['pachira_aquatica_01_leaves_d', 'pachira_aquatica_01_bark_d']; model('pachira_aquatica_01', (.50, 6.36, .27), 160, .92, only=pq)
model('potted_plant_02', (3.52, 6.44, 0), 60, .0001)
# cortina de voal, aberta para os lados
def cortina(x0, x1, y, z0, z1, n, amp, fase):
    bm = bmesh.new(); nx, nz = n * 14, 40; g = []
    for j in range(nz + 1):
        t = j / nz; row = []
        for i in range(nx + 1):
            u = i / nx; q = u * n * 2 * math.pi + fase + .5 * math.sin(u * 9 + fase); a = amp * (.75 + .25 * (1 - t)) * (1 + .3 * math.sin(u * 17 + 2 * fase)); xx = x0 + (x1 - x0) * (u + .012 * math.sin(t * 5 + u * 20) * (1 - t)) + .010 * math.cos(q); row.append(bm.verts.new((xx, y + a * math.sin(q + .25 * math.sin(t * 4 + u * 6)), z0 + t * (z1 - z0) + .004 * math.sin(q * .5) * (1 - t))))
        g.append(row)
    for j in range(nz):
        for i in range(nx): bm.faces.new((g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]))
    mesh('cortina', bm, 'voal', c, smooth=True)
cyl('varao', (.30, 6.655, 2.47), (3.85, 6.655, 2.47), .010, .010, 'preto', c); [cyl('suporte', (x, 6.655, 2.47), (x, 6.75, 2.47), .006, .006, 'preto', c) for x in (.36, 2.05, 3.79)]
cortina(.30, .82, 6.655, .012, 2.465, 8, .034, .3); cortina(3.28, 3.84, 6.655, .012, 2.465, 8, .034, 1.9)
# tomadas e interruptores
def espelho(p, face, dup=0):
    x, y, z = p; w_, h_ = .036, .058; a = (x - .004, y - w_, z - h_) if face == 'x' else (x - w_, y - .004, z - h_); b = (x + .004, y + w_, z + h_) if face == 'x' else (x + w_, y + .004, z + h_); box('espelho', a, b, 'branco', c, .002)
    q = .006; box('tecla', (x - q, y - .017, z - .026) if face == 'x' else (x - .017, y - q, z - .026), (x + q, y + .017, z + .026) if face == 'x' else (x + .017, y + q, z + .026), 'branco', c, .0015)
for p in ((.152, 3.80, 1.10), (3.948, 4.18, .30), (.152, 4.20, .30), (.152, 2.40, 1.10)): espelho(p, 'x')
for p in ((1.50, .162, 1.03), (.70, .162, 1.20), (2.90, .162, 1.20)): espelho(p, 'y')
# ---- varanda
c = 'varanda'; model('outdoor_table_chair_set_01', (2.75, 7.52, -.015), 95, .84, c); vaso(.42, 7.72, -.015, .16, .28, 'barro', c); model('calathea_orbifolia_01', (.42, 7.72, .235), 30, 1.25, c, only=['calathea_orbifolia_01_a']); vaso(.80, 7.84, -.015, .12, .22, 'ceramica', c); model('fern_02', (.80, 7.84, .165), 80, .62, c, only=['fern_02_b']); vaso(.36, 7.28, -.015, .13, .24, 'concreto', c); model('anthurium_botany_01', (.36, 7.28, .19), 10, .7, c, only=['anthurium_botany_01_b'])

pilha(1.80, 2.50, .901, [(.19, .26, .022, 'capa4', -28), (.15, .22, .016, 'capa2', -18)], 'cozinha')
