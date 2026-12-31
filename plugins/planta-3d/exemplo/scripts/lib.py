"""Peças comuns: materiais, caixas com UV em metros, torno, importação de móveis."""
import bpy, bmesh, math, os, random, json
from mathutils import Vector, Matrix
ROOT = os.getcwd(); DIM = json.load(open('texturas.json')); R = random.Random(52)
MAT = {}

def _nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    o = t.nodes.new('ShaderNodeOutputMaterial'); MAT[name] = m
    return m, t, o

def _link(t, a, b): t.links.new(a, b)

def pbr(name, color=(.8, .8, .8), rough=.5, metal=0, bump=0, bscale=200, spec=.5, sheen=0, coat=0, emit=None, rvar=0):
    m, t, o = _nodes(name); b = t.nodes.new('ShaderNodeBsdfPrincipled'); _link(t, b.outputs[0], o.inputs[0])
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Sheen Weight'].default_value = sheen; b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = (*emit[0], 1); b.inputs['Emission Strength'].default_value = emit[1]
    g = t.nodes.new('ShaderNodeNewGeometry')
    if bump:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 4; _link(t, g.outputs['Position'], n.inputs['Vector'])
        p = t.nodes.new('ShaderNodeBump'); p.inputs['Strength'].default_value = bump; p.inputs['Distance'].default_value = .002
        _link(t, n.outputs[0], p.inputs['Height']); _link(t, p.outputs[0], b.inputs['Normal'])
    if rvar:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 3.5; n.inputs['Detail'].default_value = 6; _link(t, g.outputs['Position'], n.inputs['Vector'])
        r = t.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .3; r.inputs['From Max'].default_value = .7
        r.inputs['To Min'].default_value = max(0, rough - rvar); r.inputs['To Max'].default_value = min(1, rough + rvar); _link(t, n.outputs[0], r.inputs[0]); _link(t, r.outputs[0], b.inputs['Roughness'])
    return m

def tex(name, src, sat=1, val=1, hue=.5, tint=None, tfac=0, rmin=0, rmax=1, nor=1, size=None, objvar=0, sheen=0, trans=0, spec=.5):
    """Textura escaneada no tamanho real. A UV está em metros."""
    m, t, o = _nodes(name); N = t.nodes.new
    b = N('ShaderNodeBsdfPrincipled'); b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Sheen Weight'].default_value = sheen
    uv = N('ShaderNodeUVMap'); mp = N('ShaderNodeMapping'); s = 1 / (size or DIM[src]); mp.inputs['Scale'].default_value = (s, s, s); _link(t, uv.outputs[0], mp.inputs[0])
    def img(k, col):
        n = N('ShaderNodeTexImage'); n.image = bpy.data.images.load(f'{ROOT}/assets/tex/{src}_{k}.jpg', check_existing=True)
        n.image.colorspace_settings.name = 'sRGB' if col else 'Non-Color'; _link(t, mp.outputs[0], n.inputs[0]); return n
    c = img('diff', 1); h = N('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value = hue; h.inputs['Saturation'].default_value = sat; h.inputs['Value'].default_value = val; _link(t, c.outputs[0], h.inputs['Color']); out = h.outputs[0]
    if objvar:
        oi = N('ShaderNodeObjectInfo'); r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = val * (1 - objvar); r.inputs['To Max'].default_value = val * (1 + objvar); _link(t, oi.outputs['Random'], r.inputs[0]); _link(t, r.outputs[0], h.inputs['Value'])
    if tint:
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = tfac; x.inputs[7].default_value = (*tint, 1); _link(t, out, x.inputs[6]); out = x.outputs[2]
    _link(t, out, b.inputs['Base Color'])
    r = img('rough', 0); q = N('ShaderNodeMapRange'); q.inputs['To Min'].default_value = rmin; q.inputs['To Max'].default_value = rmax; _link(t, r.outputs[0], q.inputs[0]); _link(t, q.outputs[0], b.inputs['Roughness'])
    n = img('nor', 0); nm = N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = nor; _link(t, n.outputs[0], nm.inputs['Color']); _link(t, nm.outputs[0], b.inputs['Normal'])
    if trans:
        tr = N('ShaderNodeBsdfTranslucent'); _link(t, out, tr.inputs[0]); mx = N('ShaderNodeMixShader'); mx.inputs[0].default_value = trans; _link(t, b.outputs[0], mx.inputs[1]); _link(t, tr.outputs[0], mx.inputs[2]); _link(t, mx.outputs[0], o.inputs[0])
    else: _link(t, b.outputs[0], o.inputs[0])
    return m

def glass(name='vidro', tint=(.96, .985, .975)):
    m, t, o = _nodes(name); N = t.nodes.new; a = N('ShaderNodeBsdfTransparent'); a.inputs[0].default_value = (*tint, 1); g = N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .0
    f = N('ShaderNodeFresnel'); f.inputs[0].default_value = 1.45; lp = N('ShaderNodeLightPath'); k = N('ShaderNodeMath'); k.operation = 'MULTIPLY'; iv = N('ShaderNodeMath'); iv.operation = 'SUBTRACT'; iv.inputs[0].default_value = 1
    geo = N('ShaderNodeNewGeometry'); mxx = N('ShaderNodeMath'); mxx.operation = 'MAXIMUM'; _link(t, lp.outputs['Is Shadow Ray'], mxx.inputs[0]); _link(t, geo.outputs['Backfacing'], mxx.inputs[1]); _link(t, mxx.outputs[0], iv.inputs[1]); _link(t, f.outputs[0], k.inputs[0]); _link(t, iv.outputs[0], k.inputs[1])
    x = N('ShaderNodeMixShader'); _link(t, k.outputs[0], x.inputs[0]); _link(t, a.outputs[0], x.inputs[1]); _link(t, g.outputs[0], x.inputs[2]); _link(t, x.outputs[0], o.inputs[0]); return m

def sheer(name='voal', color=(.93, .91, .87)):
    m, t, o = _nodes(name); N = t.nodes.new; d = N('ShaderNodeBsdfDiffuse'); tr = N('ShaderNodeBsdfTranslucent'); a = N('ShaderNodeBsdfTransparent')
    d.inputs[0].default_value = tr.inputs[0].default_value = (*color, 1); x = N('ShaderNodeMixShader'); x.inputs[0].default_value = .55; y = N('ShaderNodeMixShader'); y.inputs[0].default_value = .30
    _link(t, d.outputs[0], x.inputs[1]); _link(t, tr.outputs[0], x.inputs[2]); _link(t, x.outputs[0], y.inputs[1]); _link(t, a.outputs[0], y.inputs[2]); _link(t, y.outputs[0], o.inputs[0]); return m

def tiles(name, color, grout, w, h, gap=.003, rough=.18):
    """Azulejo por conta: cada peça com um tom um pouco diferente. UV em metros."""
    m, t, o = _nodes(name); N = t.nodes.new; b = N('ShaderNodeBsdfPrincipled'); _link(t, b.outputs[0], o.inputs[0]); uv = N('ShaderNodeUVMap')
    k = N('ShaderNodeTexBrick'); k.offset = 0; k.inputs['Scale'].default_value = 1; k.inputs['Brick Width'].default_value = w; k.inputs['Row Height'].default_value = h; k.inputs['Mortar Size'].default_value = gap; k.inputs['Mortar Smooth'].default_value = .3
    k.inputs['Color1'].default_value = (*color, 1); k.inputs['Color2'].default_value = (*[c * .88 for c in color], 1); k.inputs['Mortar'].default_value = (*grout, 1); _link(t, uv.outputs[0], k.inputs[0]); _link(t, k.outputs[0], b.inputs['Base Color'])
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 9; _link(t, uv.outputs[0], n.inputs[0]); s = N('ShaderNodeMath'); s.operation = 'MULTIPLY_ADD'; s.inputs[1].default_value = -1.0; _link(t, k.outputs[1], s.inputs[0]); q = N('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = .5; _link(t, n.outputs[0], q.inputs[0]); _link(t, q.outputs[0], s.inputs[2])
    p = N('ShaderNodeBump'); p.inputs['Strength'].default_value = .5; p.inputs['Distance'].default_value = .0015; _link(t, s.outputs[0], p.inputs['Height']); _link(t, p.outputs[0], b.inputs['Normal'])
    r = N('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough; r.inputs['To Max'].default_value = .8; _link(t, k.outputs[1], r.inputs[0]); _link(t, r.outputs[0], b.inputs['Roughness']); return m

def coll(name):
    c = bpy.data.collections.get(name)
    if not c: c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c)
    return c

def box_uv(me, grain=None, shift=True):
    """UV por face, em metros. O veio (eixo U da textura) segue o eixo 'grain'."""
    uv = me.uv_layers.get('UVMap') or me.uv_layers.new(name='UVMap'); off = (R.random() * 3, R.random() * 3) if shift else (0, 0)
    for p in me.polygons:
        n = p.normal; a = max(range(3), key=lambda i: abs(n[i])); ax = [i for i in range(3) if i != a]
        if grain is not None and grain in ax: ax = [grain] + [i for i in ax if i != grain]
        for li in p.loop_indices: c = me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv = (c[ax[0]] + off[0], c[ax[1]] + off[1])

def mesh(name, bm, mat, col, smooth=False, grain=None, shift=True, uv=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if uv: box_uv(me, grain, shift)
    if smooth: me.shade_smooth()
    o = bpy.data.objects.new(name, me); me.materials.append(MAT[mat]); coll(col).objects.link(o); return o

def box(name, a, b, mat, col, bev=.002, grain=None, shift=True, seg=2):
    lo = [min(a[i], b[i]) for i in range(3)]; hi = [max(a[i], b[i]) for i in range(3)]; bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector([lo[i] + (v.co[i] + .5) * (hi[i] - lo[i]) for i in range(3)])
    bev = min(bev, min(hi[i] - lo[i] for i in range(3)) * .45)
    if bev > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bev, segments=seg, profile=.6, affect='EDGES')
    o = mesh(name, bm, mat, col, grain=grain, shift=shift)
    if bev > 0: o.data.shade_smooth(); o.modifiers.new('wn', 'WEIGHTED_NORMAL').keep_sharp = False
    return o

def lathe(name, prof, at, mat, col, seg=64, smooth=True):
    bm = bmesh.new(); rings = [[bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)] for r, z in prof]
    for a, b in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    o = mesh(name, bm, mat, col, smooth=False); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(40)); o.location = at; return o

def tube(name, pts, r, mat, col, res=12):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.resolution_u = res; cu.use_fill_caps = True
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts) - 1)
    for p, q in zip(s.bezier_points, pts): p.co = q; p.handle_left_type = p.handle_right_type = 'AUTO'
    o = bpy.data.objects.new(name, cu); cu.materials.append(MAT[mat]); coll(col).objects.link(o); return o

def cyl(name, a, b, r0, r1, mat, col, seg=24):
    a, b = Vector(a), Vector(b); d = b - a; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r0, radius2=r1, depth=d.length)
    o = mesh(name, bm, mat, col); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(40)); o.matrix_world = Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); return o

_cache = {}
def model(name, at, rot=0, scale=1, col='moveis', only=None, center=True, tilt=0):
    """Traz um móvel do Poly Haven, centrado no chão da própria caixa. 'only' filtra as peças."""
    key = (name, tuple(only) if only else None)
    if key not in _cache:
        with bpy.data.libraries.load(f'{ROOT}/assets/models/{name}/{name}.blend') as (s, d): d.objects = [n for n in s.objects if not only or n in only]
        obs = [o for o in d.objects if o.type == 'MESH' and len(o.data.polygons)]; tmp = coll('_tmp')
        for o in d.objects: tmp.objects.link(o)
        bpy.context.view_layer.update(); rec = [(o.data, o.matrix_world.copy(), [m for m in o.modifiers if m.type not in ('NODES', 'SUBSURF', 'ARMATURE')]) for o in obs]
        P = [m @ Vector(c) for o, (_, m, _) in zip(obs, rec) for c in o.bound_box]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]
        base = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2])) if center else Vector((0, 0, 0)); _cache[key] = [(d, Matrix.Translation(-base) @ m) for d, m, _ in rec]
        for o in list(d.objects): tmp.objects.unlink(o)
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(rot), 4, 'Z') @ Matrix.Rotation(math.radians(tilt), 4, 'X') @ Matrix.Scale(scale, 4); out = []
    for d, m in _cache[key]: o = bpy.data.objects.new(name, d); o.matrix_world = M @ m; coll(col).objects.link(o); out.append(o)
    return out

def granilite(name='granilite', base=(.74, .72, .68)):
    """Granilite: lascas de pedra em três tamanhos sobre cimento claro, polido."""
    m, t, o = _nodes(name); N = t.nodes.new; b = N('ShaderNodeBsdfPrincipled'); _link(t, b.outputs[0], o.inputs[0]); g = N('ShaderNodeNewGeometry'); cur = None
    cores = [((.10, .095, .09), (.42, .24, .15), (.55, .50, .44)), ((.33, .17, .10), (.16, .15, .14), (.88, .86, .82)), ((.45, .42, .38), (.12, .11, .10), (.60, .36, .22))]
    for sc, th, cs in zip((62, 105, 210), (.30, .30, .33), cores):
        v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = sc; v.inputs['Randomness'].default_value = 1; _link(t, g.outputs['Position'], v.inputs['Vector'])
        s = N('ShaderNodeSeparateColor'); _link(t, v.outputs['Color'], s.inputs[0]); rd = N('ShaderNodeMath'); rd.operation = 'MULTIPLY'; rd.inputs[1].default_value = th; _link(t, s.outputs[1], rd.inputs[0])
        lt = N('ShaderNodeMath'); lt.operation = 'LESS_THAN'; _link(t, v.outputs['Distance'], lt.inputs[0]); _link(t, rd.outputs[0], lt.inputs[1])
        r = N('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].color = (*cs[0], 1); e[1].position = .34; e[1].color = (*cs[1], 1); q = e.new(.67); q.color = (*cs[2], 1); _link(t, s.outputs[0], r.inputs[0])
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; _link(t, lt.outputs[0], x.inputs[0]); _link(t, r.outputs[0], x.inputs[7])
        if cur: _link(t, cur, x.inputs[6])
        else: x.inputs[6].default_value = (*base, 1)
        cur = x.outputs[2]
    _link(t, cur, b.inputs['Base Color']); b.inputs['Roughness'].default_value = .22; return m
