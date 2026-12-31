"""Simula os tecidos (assentos, encostos, almofadas, manta) e guarda em assets/soft.blend."""
import bpy, bmesh, sys, math
sys.path.insert(0, 'scripts'); import lib
from mathutils import Vector, noise
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.frame_end = 60
def pad(name, w, d, h, press, cut, seg=.03, frames=34, bend=.6):
    """Caixa de pano cheia de ar: infla, estica e enruga na costura."""
    nx, ny, nz = [max(2, round(k / cut)) for k in (w, d, h)]; bm = bmesh.new(); V = {}
    def vt(i, j, k):
        if (i, j, k) not in V: V[i, j, k] = bm.verts.new(((i / nx - .5) * w, (j / ny - .5) * d, k / nz * h))
        return V[i, j, k]
    for i in range(nx):
        for j in range(ny): bm.faces.new((vt(i, j, 0), vt(i, j + 1, 0), vt(i + 1, j + 1, 0), vt(i + 1, j, 0))); bm.faces.new((vt(i, j, nz), vt(i + 1, j, nz), vt(i + 1, j + 1, nz), vt(i, j + 1, nz)))
    for k in range(nz):
        for i in range(nx): bm.faces.new((vt(i, 0, k), vt(i + 1, 0, k), vt(i + 1, 0, k + 1), vt(i, 0, k + 1))); bm.faces.new((vt(i, ny, k), vt(i, ny, k + 1), vt(i + 1, ny, k + 1), vt(i + 1, ny, k)))
        for j in range(ny): bm.faces.new((vt(0, j, k), vt(0, j, k + 1), vt(0, j + 1, k + 1), vt(0, j + 1, k))); bm.faces.new((vt(nx, j, k), vt(nx, j + 1, k), vt(nx, j + 1, k + 1), vt(nx, j, k + 1)))
    return sim(name, bm, press, frames, bend)
def pillow(name, w, press, cut):
    n = round(w / cut); bm = bmesh.new(); g = {}
    for s in (0, 1):
        for i in range(n + 1):
            for j in range(n + 1):
                e = i in (0, n) or j in (0, n); k = (i, j, 0 if e else s)
                if k not in g:
                    u, v = i / n * 2 - 1, j / n * 2 - 1; pin = 1 - .05 * (1 - abs(u * v)) * (abs(u) ** 6 + abs(v) ** 6) / 2; g[k] = bm.verts.new((u * w / 2 * pin, v * w / 2 * pin, 0 if e else (.012 if s else -.012)))
        for i in range(n):
            for j in range(n):
                f = [g.get((a, b, s)) or g[(a, b, 0)] for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
                try: bm.faces.new(f if s else f[::-1])
                except ValueError: pass
    return sim(name, bm, press, 34, .3)
def nome_caixa(n): return n.startswith(('assento', 'encosto'))
def uvs(me):
    lib.box_uv(me, shift=False)
def sim(name, bm, press, frames, bend):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); uvs(me); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); c = o.modifiers.new('c', 'CLOTH'); q = c.settings
    q.quality = 6; q.mass = .25; q.tension_stiffness = q.compression_stiffness = 60; q.shear_stiffness = 25; q.use_internal_springs = nome_caixa(name); q.internal_tension_stiffness = 25; q.internal_compression_stiffness = 25; q.internal_spring_max_length = .3; q.bending_stiffness = bend; q.use_pressure = True; q.uniform_pressure_force = press; q.shrink_min = -.03; q.effector_weights.gravity = 0; q.air_damping = 4
    c.collision_settings.use_collision = False; run([o], frames); return o
def run(obs, frames):
    for f in range(1, frames + 1): S.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    for o in obs:
        n = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = n; n.shade_smooth(); s = o.modifiers.new('s', 'SUBSURF'); s.levels = 1; s.render_levels = 1
    S.frame_set(1)
def dent(o, spots):
    """Marca de uso: alguém sentou aqui."""
    for v in o.data.vertices:
        for x, y, r, k in spots:
            d = math.hypot(v.co.x - x, v.co.y - y) / r
            if d < 1 and v.co.z > .05: v.co.z -= k * (1 - d * d) ** 2
        v.co += Vector((0, 0, .004 * noise.noise(v.co * 9)))
a = pad('assento_a', .94, .80, .17, 5.0, .035); dent(a, [(.05, -.05, .30, .028)]); b = pad('assento_b', .94, .80, .17, 5.5, .035); dent(b, [(-.1, .02, .26, .012)])
pad('encosto_a', .90, .52, .15, 11, .032, bend=.3); pad('encosto_b', .90, .52, .15, 10, .032, bend=.3)
pillow('almofada_a', .48, 3.2, .016); pillow('almofada_b', .42, 2.8, .016)
for n_ in ('assento_a', 'assento_b', 'encosto_a', 'encosto_b'):   # rugas finas do pano
    for v in bpy.data.objects[n_].data.vertices: k = Vector((v.co.x * 5, v.co.y * 11, v.co.z * 5 + len(n_) + ord(n_[-1]))); v.co += v.normal * .006 * noise.noise(k) * min(1, 3 * abs(noise.noise(v.co * 3)))
# manta: cai sobre o braço do sofá
def col(a, b):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector([a[i] + (v.co[i] + .5) * (b[i] - a[i]) for i in range(3)])
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.03, segments=3, affect='EDGES'); me = bpy.data.meshes.new('col'); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new('col', me); S.collection.objects.link(o); o.modifiers.new('k', 'COLLISION'); o.collision.thickness_outer = .006; o.collision.cloth_friction = 30; return o
K = [col((-.46, -.09, 0), (.46, .09, .60)), col((-.46, .09, 0), (.46, 1.0, .45)), col((-2, -2, -.1), (2, 2, 0))]
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=64, y_segments=100, size=.5)
for v in bm.verts: x, y = v.co.x * .78, v.co.y * 1.35; v.co = Vector((x * math.cos(.16) - y * math.sin(.16) + .05, x * math.sin(.16) + y * math.cos(.16) + .12, .66 + .035 * math.sin(x * 26 + y * 3) + .02 * noise.noise(Vector((x * 5, y * 5, 1)))))
me = bpy.data.meshes.new('manta'); bm.to_mesh(me); bm.free(); uvs(me); m = bpy.data.objects.new('manta', me); S.collection.objects.link(m); c = m.modifiers.new('c', 'CLOTH'); q = c.settings
q.quality = 8; q.mass = .35; q.tension_stiffness = q.compression_stiffness = 12; q.bending_stiffness = .25; q.air_damping = 1.5; c.collision_settings.distance_min = .006; c.collision_settings.use_self_collision = True; c.collision_settings.self_distance_min = .006
c.point_cache.frame_end = 60; run([m], 60); so = m.modifiers.new('e', 'SOLIDIFY'); so.thickness = .007
for k in K: bpy.data.objects.remove(k)
# edredom: cai sobre a cama (cama com a cabeceira em +x, centro na origem, topo em 0,56)
B = [col((-1.0, -.80, .10), (1.0, .80, .56)), col((-3, -3, -.1), (3, 3, 0))]
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=100, y_segments=130, size=.5)
for v in bm.verts:
    x, y = v.co.x * 1.62 - .33, v.co.y * 2.36; q = Vector((x * 2.2, y * 2.2, 3)); v.co = Vector((x, y, .63 + .045 * noise.noise(q) + .03 * noise.noise(q * 2.7) + (.05 if x > .40 else 0)))
me = bpy.data.meshes.new('edredom'); bm.to_mesh(me); bm.free(); uvs(me); m2 = bpy.data.objects.new('edredom', me); S.collection.objects.link(m2); c = m2.modifiers.new('c', 'CLOTH'); q = c.settings
q.quality = 7; q.mass = .30; q.tension_stiffness = q.compression_stiffness = 10; q.bending_stiffness = 1.2; q.air_damping = 1.5; q.shrink_min = -.05; c.collision_settings.distance_min = .012; c.point_cache.frame_end = 50; run([m2], 50); so = m2.modifiers.new('e', 'SOLIDIFY'); so.thickness = .028; so.offset = 0
for k in B: bpy.data.objects.remove(k)
for o in S.objects: d = o.dimensions; print('SOFT', o.name, [round(x, 2) for x in d], len(o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=bpy.path.abspath(lib.ROOT + '/assets/soft.blend'), compress=True)
