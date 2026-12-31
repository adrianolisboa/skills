# Executado dentro do build.py depois do moveis.py: quartos, banheiro e corredor.
c = 'quarto1'; bx, by = 7.22, 5.45   # cama com a cabeceira na parede leste
def cortina_em(x0, x1, y, z0, z1, n, amp, fase, col_):
    global c; g_, c = c, 'moveis'; k = set(coll('moveis').objects); cortina(x0, x1, y, z0, z1, n, amp, fase); c = g_
    for o in set(coll('moveis').objects) - k: coll('moveis').objects.unlink(o); coll(col_).objects.link(o)
def corpo(name, prof, at, mat, col_, n=48, rot=0, sub=1):
    """Loft de elipses: (z, cx, rx, ry, quadratura). Serve para louça e pufe."""
    bm = bmesh.new(); rings = []
    for z, cx, rx, ry, q in prof:
        r = []
        for i in range(n):
            t = 2 * math.pi * i / n; cs, sn = math.cos(t), math.sin(t); r.append(bm.verts.new((cx + rx * math.copysign(abs(cs) ** (2 / q), cs), ry * math.copysign(abs(sn) ** (2 / q), sn), z)))
        rings.append(r)
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = mesh(name, bm, mat, col_); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(50)); o.matrix_world = Matrix.Translation(at) @ Matrix.Rotation(math.radians(rot), 4, 'Z'); return o
# base, colchão, edredom, travesseiros
box('base_cama', (bx - .99, by - .79, .10), (bx + .99, by + .79, .30), 'linho', c, .02); box('colchao', (bx - .99, by - .79, .30), (bx + .99, by + .79, .555), 'lencol', c, .05, seg=5); [cyl('pe', (bx + a, by + b, 0), (bx + a, by + b, .11), .02, .024, 'madeira', c) for a in (-.88, .88) for b in (-.68, .68)]
soft('edredom', (bx, by, 0), (0, 0, 0), 'lencol2', col=c)
def trav(x, y, z, incl, rz, mat, sx_=1.42, sy_=1.02, n='almofada_a'):
    o = soft(n, (0, 0, 0), (0, 0, 0), mat, col=c); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Rotation(math.radians(-incl), 4, 'Y') @ Matrix.Diagonal((sy_, sx_, 1, 1))
trav(bx + .76, by - .39, .70, 52, 3, 'lencol'); trav(bx + .76, by + .39, .70, 50, -2, 'lencol'); trav(bx + .56, by - .37, .69, 44, -4, 'lencol2'); trav(bx + .57, by + .40, .69, 46, 5, 'lencol2'); trav(bx + .36, by + .04, .665, 48, 6, 'terracota', 1.05, .82, 'almofada_b')
# painel ripado da cabeceira e criados
box('painel', (8.225, 4.16, .0), (8.25, 6.74, 1.18), 'madeira', c, .002, grain=2); y = 4.17
while y < 6.72: box('ripa', (8.203, y, .02), (8.227, y + .024, 1.18), 'madeira', c, .002, grain=2); y += .040
box('tampo_painel', (8.195, 4.155, 1.18), (8.25, 6.745, 1.20), 'madeira', c, .002, grain=1)
for y0, y1 in ((4.17, 4.60), (6.30, 6.73)):
    box('criado', (7.83, y0, .28), (8.20, y1, .47), 'madeira', c, .003, grain=1); box('criado_g', (7.812, y0 + .004, .284), (7.831, y1 - .004, .466), 'madeira', c, .002, grain=1); cyl('puxador', (7.80, (y0 + y1) / 2 - .05, .44), (7.80, (y0 + y1) / 2 + .05, .44), .005, .005, 'latao', c)
    ym = (y0 + y1) / 2; cyl('fio', (8.02, ym, 1.32), (8.02, ym, H), .0025, .0025, 'preto', c); cyl('canopla', (8.02, ym, H - .02), (8.02, ym, H), .045, .045, 'latao', c); lathe('pendente', [(.012, .19), (.03, .175), (.075, .10), (.095, 0), (.092, 0), (.072, .098), (.028, .17), (.012, .185)], (8.02, ym, 1.14), 'barro', c); lathe('bulbo', [(0, 0), (.022, .008), (.03, .03), (.022, .055), (.012, .075), (0, .08)], (8.02, ym, 1.18), 'globo', c, 24)
    l = bpy.data.lights.new('lampada', 'POINT'); l.energy = 5; l.color = (1, .68, .40); l.shadow_soft_size = .03; o = bpy.data.objects.new('lampada', l); o.location = (8.02, ym, 1.165); coll(c).objects.link(o)
pilha(8.0, 4.36, .471, [(.15, .21, .02, 'capa3', 80), (.13, .20, .016, 'capa4', 98)], c); g_c = c; c = 'quarto1'; copo(7.95, 6.40, .471); model('potted_plant_04', (8.06, 6.60, .471), 0, .8, c); xicara(7.93, 4.27, .471, 200)
# guarda roupa de três portas
gx0, gx1, gy0, gy1 = 4.05, 4.63, 5.08, 6.75; box('gr', (gx0, gy0, 0), (gx1 - .02, gy1, 2.40), 'branco', c, .002); L_ = (gy1 - gy0) / 3
for k in range(3): a = gy0 + k * L_; box('gr_porta', (gx1 - .019, a + .002, .075), (gx1, a + L_ - .002, 2.398), 'verde' if k == 5 else 'madeira', c, .002, grain=2); yk = a + (.04 if k in (1, 2) else L_ - .04); cyl('puxador', (gx1 + .026, yk, 1.0), (gx1 + .026, yk, 1.32), .005, .005, 'latao', c); [cyl('puxador', (gx1, yk, z), (gx1 + .026, yk, z), .004, .004, 'latao', c) for z in (1.03, 1.29)]
model('wicker_basket_01', (4.30, 6.20, 2.40), 88, 1, c); box('caixa_gr', (4.12, 5.25, 2.40), (4.50, 5.70, 2.58), 'papel', c, .004)
# tapete lateral, planta, cortina, quadro
o = bpy.data.objects.new('tapete', bpy.data.objects['tapete'].data); o.location = (5.80, 5.45, .001); o.scale = (.62, .72, 1); coll(c).objects.link(o)
cyl('varao', (5.05, 6.665, 2.40), (7.30, 6.665, 2.40), .010, .010, 'preto', c); [cyl('suporte', (x, 6.665, 2.40), (x, 6.75, 2.40), .006, .006, 'preto', c) for x in (5.12, 7.24)]; cortina_em(5.08, 5.50, 6.665, .02, 2.395, 7, .03, .7, c); cortina_em(6.84, 7.27, 6.665, .02, 2.395, 7, .03, 2.2, c)
vaso(5.02, 6.42, 0, .13, .25, 'ceramica', c); model('calathea_orbifolia_01', (5.02, 6.42, .21), 60, 1.05, c, only=['calathea_orbifolia_01_a'])
def quadro_y(x0, x1, y, z0, z1, s, img, col_):
    """Quadro na parede horizontal. s = lado para onde ele olha."""
    imagem_ = 'arte_' + img; MAT.get(imagem_) or imagem(imagem_, f'assets/{img}.jpg'); box('quadro_m', (x0, y, z0), (x1, y + s * .025, z1), 'madeira', col_, .002, grain=2); box('passe', (x0 + .02, y, z0 + .02), (x1 - .02, y + s * .0265, z1 - .02), 'papel', col_, 0)
    yy = y + s * .0272; a, b = x0 + .07, x1 - .07; me = bpy.data.meshes.new('foto'); me.from_pydata([(a, yy, z0 + .08), (b, yy, z0 + .08), (b, yy, z1 - .08), (a, yy, z1 - .08)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(name='foto')
    for li, l in enumerate(me.loops): co = me.vertices[l.vertex_index].co; t = (co.x - a) / (b - a); u.data[li].uv = (t if s < 0 else 1 - t, 0 if co.z < (z0 + z1) / 2 else 1)
    o = bpy.data.objects.new('foto', me); me.materials.append(MAT[imagem_]); coll(col_).objects.link(o)
quadro_y(6.55, 7.05, 4.15, 1.30, 1.98, 1, 'arte2', c); quadro_y(7.15, 7.65, 4.15, 1.30, 1.98, 1, 'arte3', c)
# ---------- quarto 2: escritório
c = 'quarto2'; dx0, dx1 = 5.35, 6.95
box('mesa', (dx0, .17, .72), (dx1, .80, .75), 'madeira', c, .004, grain=0)
for x in (dx0 + .06, dx1 - .06): [box('mesa_pe', (x - .015, y - .015, 0), (x + .015, y + .015, .72), 'preto', c, .002) for y in (.23, .74)]; box('mesa_pe', (x - .015, .23, .02), (x + .015, .74, .045), 'preto', c, .002)
box('mesa_tr', (dx0 + .06, .22, .66), (dx1 - .06, .24, .72), 'preto', c, .002)
mx = 5.98; box('monitor', (mx - .31, .34, .86), (mx + .31, .365, 1.22), 'preto', c, .004); box('monitor_t', (mx - .303, .3645, .869), (mx + .303, .3665, 1.213), 'vidro_preto', c, 0); box('monitor_b', (mx - .11, .27, .75), (mx + .11, .46, .758), 'preto', c, .003); box('monitor_h', (mx - .025, .30, .755), (mx + .025, .325, .95), 'preto', c, .003)
box('teclado', (mx - .20, .54, .75), (mx + .20, .66, .762), 'branco', c, .004)
for r_ in range(4):
    for k in range(13): box('tecla', (mx - .19 + k * .0293, .55 + r_ * .0255, .762), (mx - .19 + k * .0293 + .024, .55 + r_ * .0255 + .021, .7655), 'papel', c, .001, seg=1)
corpo('mouse', [(0, 0, .055, .031, 2.6), (.012, 0, .057, .033, 2.4), (.026, .004, .046, .027, 2.2), (.034, .006, .024, .015, 2)], (mx - .30, .60, .75), 'branco', c, rot=88)
xicara(5.55, .55, .75, 150, 'barro'); pilha(6.72, .40, .75, [(.17, .24, .03, 'capa1', 4), (.16, .23, .022, 'capa5', 10), (.14, .20, .018, 'capa3', -6)], c); model('potted_plant_04', (5.52, .30, .75), 40, .9, c)
box('caderno', (6.40, .52, .75), (6.56, .73, .758), 'papel', c, .001); cyl('caneta', (6.60, .55, .754), (6.64, .69, .754), .004, .004, 'preto', c)
model('mid_century_lounge_chair', (5.95, 1.28, 0), 163, .80, c)
model('wooden_display_shelves_01', (8.05, 1.45, 0), -90, 1, c); bpy.context.view_layer.update()
E_o = [o for o in coll(c).objects if o.name.startswith('wooden_display')]; ez = max((o.matrix_world @ Vector(v)).z for o in E_o for v in o.bound_box); ex = min((o.matrix_world @ Vector(v)).x for o in E_o for v in o.bound_box); ey = [f_((o.matrix_world @ Vector(v)).y for o in E_o for v in o.bound_box) for f_ in (min, max)]; print('ESTANTE topo %.2f frente x %.2f y %.2f a %.2f' % (ez, ex, *ey))
dg = bpy.context.evaluated_depsgraph_get()
def nicho(col_, zc):
    y_ = ey[0] + (col_ + .5) * (ey[1] - ey[0]) / 3; ok_, p_, *_ = S.ray_cast(dg, (8.0, y_, zc), (0, 0, -1)); return y_, p_.z
def livros_n(col_, zc, itens, ini=-.14):
    global fila; y_, z_ = nicho(col_, zc); k_ = set(coll('moveis').objects); fila(7.90, y_ + ini, z_ + .001, itens, -1)
    for o in set(coll('moveis').objects) - k_: coll('moveis').objects.unlink(o); coll(c).objects.link(o)
print('NICHOS', [round(nicho(1, z)[1], 2) for z in (.70, 1.05, 1.45)])
A_, B_, C_, D_, E5 = 'capa1', 'capa2', 'capa3', 'capa4', 'capa5'
livros_n(0, 1.45, [(.16, .23, .030, C_, 0), (.17, .25, .024, E5, 0), (.15, .21, .034, A_, 0), (.16, .24, .020, B_, 0), (.17, .22, .028, D_, 0), (.16, .25, .022, C_, 0), (.15, .22, .03, E5, 9)])
livros_n(2, 1.05, [(.17, .26, .036, A_, 0), (.16, .22, .022, E5, 0), (.16, .23, .026, C_, 0), (.15, .20, .018, D_, 0), (.17, .24, .032, B_, 0)], -.15)
livros_n(1, .70, [(.17, .25, .03, B_, 0), (.16, .24, .034, C_, 0), (.17, .23, .02, D_, 0), (.15, .24, .026, A_, 0), (.16, .22, .03, E5, 0), (.16, .25, .024, C_, 0), (.15, .21, .02, B_, 0)])
y_, z_ = nicho(1, 1.45); model('ceramic_vase_04', (8.02, y_, z_), 30, .72, c); y_, z_ = nicho(2, 1.45); model('wicker_basket_01', (8.03, y_, z_), 90, .72, c); y_, z_ = nicho(0, 1.05); pilha(8.02, y_, z_, [(.17, .24, .03, D_, 88), (.16, .22, .024, C_, 95), (.15, .21, .02, E5, 84)], c); model('potted_plant_04', (8.02, y_, z_ + .076), 0, .75, c)
y_, z_ = nicho(1, 1.05); model('wooden_bowl_02', (8.02, y_, z_), 0, 1.7, c); y_, z_ = nicho(0, .70); model('brass_pot_01', (8.03, y_, z_), 0, .75, c); y_, z_ = nicho(2, .70); vaso(8.03, y_, z_, .08, .15, 'ceramica', c)
model('ceramic_vase_01', (8.08, 1.10, ez), 0, .8, c); vaso(8.06, 1.80, ez, .10, .17, 'barro', c); model('anthurium_botany_01', (8.06, 1.80, ez + .14), 90, .45, c, only=['anthurium_botany_01_b'])
quadro_y(6.55, 7.25, 2.65, 1.15, 2.05, -1, 'arte2', c)
o = bpy.data.objects.new('tapete', bpy.data.objects['tapete'].data); o.location = (6.15, 1.40, .001); o.rotation_euler.z = math.pi / 2; o.scale = (.78, .78, 1); coll(c).objects.link(o)
vaso(4.61, .71, 0, .16, .30, 'barro', c); model('pachira_aquatica_01', (4.65, .73, .25), 40, 1.15, c, only=['pachira_aquatica_01_leaves_c', 'pachira_aquatica_01_bark_c'])
cyl('varao', (5.05, .235, 2.40), (7.30, .235, 2.40), .010, .010, 'preto', c); cortina_em(5.07, 5.36, .235, .02, 2.395, 5, .03, .1, c); cortina_em(6.97, 7.28, .235, .02, 2.395, 5, .03, 1.2, c)
# ---------- banheiro: pia e vaso na parede sul, box no fundo com a janela
c = 'banheiro'; X0, X1, Y0, Y1 = 5.85, 8.25, 2.75, 4.05; t = .008
def az(a, b): box('azulejo', a, b, 'azulejo_ban', c, 0, shift=False)
az((7.35, Y0, 0), (X1, Y0 + t, H)); az((7.35, Y1 - t, 0), (X1, Y1, H)); az((X1 - t, Y0, 0), (X1, 3.10, H)); az((X1 - t, 3.70, 0), (X1, Y1, H)); az((X1 - t, 3.10, 0), (X1, 3.70, 1.58)); az((X1 - t, 3.10, 2.15), (X1, 3.70, H)); az((X0, Y0, 0), (7.35, Y0 + t, 1.10)); az((X0, Y1 - t, 0), (7.35, Y1, 1.10))
for y, s in ((Y0, 1), (Y1, -1)): box('filete', (X0, y, 1.10), (7.35, y + s * .012, 1.115), 'latao', c, .001)
box('box_v', (7.348, Y0 + .01, .02), (7.356, 3.42, 1.95), 'vidro', c, 0); box('box_p', (7.335, Y0, 0), (7.37, 3.43, .02), 'preto', c, .001); box('box_p', (7.345, Y0 + .005, .02), (7.36, Y0 + .02, 1.95), 'preto', c, .001); box('box_p', (7.345, Y0 + .005, 1.95), (7.36, Y1 - .005, 1.97), 'preto', c, .001); box('soleira_b', (7.33, Y0, 0), (7.375, Y1, .015), 'granilite', c, .002)
box('ralo', (7.75, 3.35, .0), (7.87, 3.47, .002), 'inox', c, .0005)
cyl('ducha', (7.85, Y0 + .008, 1.10), (7.85, Y0 + .03, 1.10), .035, .035, 'preto', c); tube('ducha', [(7.85, Y0 + .03, 1.12), (7.85, Y0 + .045, 1.6), (7.85, Y0 + .06, 2.10), (7.85, Y0 + .20, 2.17), (7.85, Y0 + .36, 2.13)], .010, 'preto', c); cyl('ducha', (7.85, Y0 + .36, 2.10), (7.85, Y0 + .36, 2.12), .11, .10, 'preto', c)
box('nicho', (8.05, Y0 + .008, 1.12), (8.235, Y0 + .10, 1.135), 'granilite', c, .001)
for x, mt, hh in ((8.09, 'barro', .17), (8.16, 'verde', .15)): lathe('frasco', [(0, 0), (.026, 0), (.028, .005), (.028, hh * .8), (.012, hh * .88), (.012, hh), (0, hh)], (x, Y0 + .055, 1.135), mt, c, 32)
# gabinete suspenso, cuba, torneira, espelho
gx, gX = 6.16, 6.72; box('gab', (gx, Y0 + .008, .50), (gX, Y0 + .36, .80), 'madeira', c, .003, grain=0); box('gab_t', (gx - .005, Y0 + .008, .80), (gX + .005, Y0 + .375, .825), 'granilite', c, .002); box('gab_f', (gx + .002, Y0 + .36, .502), (gX - .002, Y0 + .378, .775), 'madeira', c, .002, grain=0)
corpo('cuba', [(0, 0, .13, .09, 2.6), (.03, 0, .175, .118, 2.7), (.11, 0, .19, .130, 2.8), (.113, 0, .186, .126, 2.8), (.10, 0, .178, .119, 2.8), (.035, 0, .15, .095, 2.6), (.02, 0, .10, .06, 2.2)], ((gx + gX) / 2, Y0 + .215, .825), 'louca', c)
xm = (gx + gX) / 2; cyl('tor_b', (xm, Y0 + .05, .825), (xm, Y0 + .05, 1.02), .013, .013, 'preto', c); tube('tor_b', [(xm, Y0 + .05, 1.0), (xm, Y0 + .09, 1.035), (xm, Y0 + .17, 1.02)], .009, 'preto', c); cyl('tor_b', (xm + .013, Y0 + .05, .98), (xm + .06, Y0 + .05, .99), .005, .004, 'preto', c)
pbr('espelho', (.86, .87, .87), .01, metal=1); esp = corpo('espelho', [(0, 0, .30, .30, 2), (.018, 0, .30, .30, 2)], (0, 0, 0), 'espelho', c, 80); esp.matrix_world = Matrix.Translation((xm, Y0 + .005, 1.58)) @ Matrix.Rotation(-math.pi / 2, 4, 'X'); aro = corpo('aro', [(0, 0, .308, .308, 2), (.014, 0, .308, .308, 2)], (0, 0, 0), 'latao', c, 80); aro.matrix_world = Matrix.Translation((xm, Y0 + .004, 1.58)) @ Matrix.Rotation(-math.pi / 2, 4, 'X')
lathe('sabonete', [(0, 0), (.028, 0), (.03, .006), (.03, .10), (.012, .115), (.012, .135), (.02, .137), (.02, .145), (0, .147)], (gX - .05, Y0 + .08, .825), 'barro', c, 32); model('potted_plant_04', (gx + .055, Y0 + .10, .825), 80, .62, c)
# vaso sanitário (caixa acoplada), virado para o norte
vx = 7.03; corpo('vaso_s', [(0, .30, .20, .105, 3), (.05, .30, .195, .10, 3), (.18, .31, .20, .115, 2.6), (.32, .335, .255, .165, 2.4), (.385, .34, .268, .178, 2.4), (.395, .34, .262, .172, 2.4)], (vx, Y0, 0), 'louca', c, rot=90); corpo('tampa_s', [(.397, .335, .262, .180, 2.4), (.402, .335, .268, .184, 2.4), (.418, .335, .266, .182, 2.4), (.428, .335, .240, .160, 2.4)], (vx, Y0, 0), 'branco', c, rot=90)
box('caixa_s', (vx - .185, Y0 + .012, .37), (vx + .185, Y0 + .185, .76), 'louca', c, .03, seg=5); box('caixa_t', (vx - .192, Y0 + .008, .76), (vx + .192, Y0 + .192, .79), 'louca', c, .012, seg=4); cyl('botao_s', (vx, Y0 + .10, .79), (vx, Y0 + .10, .797), .022, .022, 'inox', c)
# toalha dobrada no varão, papel, cesto, banquinho
cyl('toalheiro', (6.70, Y1 - .06, 1.32), (7.25, Y1 - .06, 1.32), .008, .008, 'preto', c); [cyl('toalheiro', (x, Y1 - .06, 1.32), (x, Y1, 1.32), .007, .007, 'preto', c) for x in (6.73, 7.22)]
def toalha(x0, x1, mat, z, comp):
    bm = bmesh.new(); g = []; n_, m_ = 26, 44; pf = []
    for k in range(m_ + 1): u = k / m_; pf.append((Y1 - .06 - .014, z - comp * (1 - u / .47)) if u < .47 else ((Y1 - .06 + .014, z - comp * .82 * ((u - .53) / .47)) if u > .53 else (Y1 - .06 - .014 * math.cos((u - .47) / .06 * math.pi), z + .014 * math.sin((u - .47) / .06 * math.pi))))
    for k, (yy, zz) in enumerate(pf): g.append([bm.verts.new((x0 + (x1 - x0) * i / n_ + .002 * math.sin(zz * 20), yy + (.004 * math.sin(i / n_ * 9 + 1) * min(1, abs(zz - z) * 5) * (-1 if yy < Y1 - .06 else .3)), zz)) for i in range(n_ + 1)])
    for k in range(m_):
        for i in range(n_): bm.faces.new((g[k][i], g[k][i + 1], g[k + 1][i + 1], g[k + 1][i]))
    o = mesh('toalha', bm, mat, c, smooth=True); s_ = o.modifiers.new('e', 'SOLIDIFY'); s_.thickness = .007; s_.offset = 0
toalha(6.78, 7.16, 'terracota', 1.32, .52)
cyl('papel_h', (7.30, Y0 + .008, .70), (7.30, Y0 + .10, .70), .006, .006, 'preto', c); lathe('papel_h', [(.02, 0), (.052, 0), (.052, .10), (.02, .10), (.02, 0)], (0, 0, 0), 'papel', c, 40).matrix_world = Matrix.Translation((7.285, Y0 + .012, .70)) @ Matrix.Rotation(-math.pi / 2, 4, 'X')
box('tapete_b', (6.55, 3.42, .0), (7.20, 3.86, .012), 'manta', c, .004)
l = bpy.data.lights.new('lampada', 'AREA'); l.shape = 'DISK'; l.size = .16; l.energy = 9; l.color = (1, .80, .58); o = bpy.data.objects.new('lampada', l); o.location = (6.6, 3.4, H - .015); coll(c).objects.link(o); lathe('plafon', [(0, 0), (.09, 0), (.095, .008), (.095, .012), (0, .012)], (6.6, 3.4, H - .013), 'globo', c)
# ---------- corredor
c = 'corredor'; quadro_y(4.02 + 1.18, 5.68, 4.05, 1.25, 1.90, -1, 'arte3', c); l = bpy.data.lights.new('lampada', 'AREA'); l.shape = 'DISK'; l.size = .14; l.energy = 7; l.color = (1, .76, .52); o = bpy.data.objects.new('lampada', l); o.location = (4.9, 3.4, H - .015); coll(c).objects.link(o); lathe('plafon', [(0, 0), (.08, 0), (.085, .008), (.085, .012), (0, .012)], (4.9, 3.4, H - .013), 'globo', c)
