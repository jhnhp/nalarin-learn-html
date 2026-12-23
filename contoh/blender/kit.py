# Perangkat bersama untuk adegan ilustrasi: bahan, bentuk, cahaya, kamera, render.
import bpy, bmesh, sys, math, random, time
from mathutils import Vector, Matrix, Euler, noise
pi, rad, sin, cos = math.pi, math.radians, math.sin, math.cos
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; kol = sc.collection
random.seed(11)

def warna(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)
def campur(a, b, t):
    p, q = [[int(x.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)] for x in (a, b)]
    return '#' + ''.join('%02x' % round(u + (v - u) * t) for u, v in zip(p, q))

# ---------- bahan ----------
def _dasar(nama):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def _tekstur(n, l, skala, detail=5, regang=None, acak=True, distorsi=0, jenis='ShaderNodeTexNoise'):
    k = n.new('ShaderNodeTexCoord'); p = n.new('ShaderNodeMapping'); l.new(k.outputs['Object'], p.inputs['Vector'])
    if regang: p.inputs['Scale'].default_value = regang
    if acak:
        i = n.new('ShaderNodeObjectInfo'); c = n.new('ShaderNodeCombineXYZ'); g = n.new('ShaderNodeMath'); g.operation = 'MULTIPLY'; g.inputs[1].default_value = 37
        l.new(i.outputs['Random'], g.inputs[0]); [l.new(g.outputs[0], c.inputs[x]) for x in range(3)]; l.new(c.outputs[0], p.inputs['Location'])
    t = n.new(jenis); t.inputs['Scale'].default_value = skala; l.new(p.outputs[0], t.inputs['Vector'])
    if jenis == 'ShaderNodeTexNoise': t.inputs['Detail'].default_value = detail; t.inputs['Distortion'].default_value = distorsi
    return t
def _jenjang(n, daftar, tegas=False):
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) > 1: e.remove(e[0])
    e[0].position, e[0].color = daftar[0][0], warna(daftar[0][1])
    for p, w in daftar[1:]: x = e.new(p); x.color = warna(w)
    if tegas: r.color_ramp.interpolation = 'CONSTANT'
    return r
def mat(nama, w, kasar=.5, logam=0, lapis=0, sss=0, tembus=0, ior=1.45, pijar=0, benjol=0, frek=12, jarak=.02, ragam=0, gelap=None, alfa=1, frek2=None):
    m, n, l, p = _dasar(nama)
    p.inputs['Base Color'].default_value = warna(w); p.inputs['Roughness'].default_value = kasar; p.inputs['Metallic'].default_value = logam
    p.inputs['Coat Weight'].default_value = lapis; p.inputs['Coat Roughness'].default_value = .12
    p.inputs['Subsurface Weight'].default_value = sss; p.inputs['Subsurface Radius'].default_value = (1, .5, .35); p.inputs['Subsurface Scale'].default_value = .08
    p.inputs['Transmission Weight'].default_value = tembus; p.inputs['IOR'].default_value = ior; p.inputs['Alpha'].default_value = alfa
    if pijar: p.inputs['Emission Color'].default_value = warna(w); p.inputs['Emission Strength'].default_value = pijar
    if ragam:
        t = _tekstur(n, l, frek2 or frek * .35, 6); g = gelap or campur(w, '#000000', .45); r = _jenjang(n, [(.5 - .28 * ragam - .1, g), (.5 + .1, w)]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    if benjol:
        t = _tekstur(n, l, frek, 6); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = benjol; b.inputs['Distance'].default_value = jarak
        l.new(t.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal'])
    return m
def kayu(nama, a='#a8703f', b='#6b4123', skala=1, arah='X', kasar=.48, lapis=.15):
    m, n, l, p = _dasar(nama); g = {'X': (.35, 7, 7), 'Y': (7, .35, 7), 'Z': (7, 7, .35)}[arah]
    t = _tekstur(n, l, 1.6 * skala, 8, g, distorsi=.9); r = _jenjang(n, [(.3, b), (.52, campur(a, b, .35)), (.7, a)]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
    b_ = n.new('ShaderNodeBump'); b_.inputs['Strength'].default_value = .25; b_.inputs['Distance'].default_value = .01; l.new(t.outputs['Fac'], b_.inputs['Height']); l.new(b_.outputs['Normal'], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = kasar; p.inputs['Coat Weight'].default_value = lapis; p.inputs['Coat Roughness'].default_value = .3
    return m
def kaca(nama='kaca', w='#ffffff', kasar=0, ior=1.45): return mat(nama, w, kasar, tembus=1, ior=ior)
def raksa(): return mat('raksa', '#d7dade', .045, logam=1)
def lampu_bahan(nama, w, kuat): return mat(nama, w, 1, pijar=kuat)
def pijar(nama, w, kuat=1):
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); e.inputs[1].default_value = kuat; o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); return m
def lapisan(nama, daftar, z0, z1, goyang=.5, skala=.5, kasar=.85, benjol=.6):
    """Warna berlapis menurut ketinggian, tepinya bergelombang (tanah, lereng gunung)."""
    m, n, l, p = _dasar(nama); k = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Position'], s.inputs[0])
    t = _tekstur(n, l, skala, 6, acak=False); a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = goyang * 2; l.new(t.outputs['Fac'], a.inputs[0]); l.new(s.outputs['Z'], a.inputs[2])
    q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = z0 + goyang; q.inputs[2].default_value = z1 + goyang; l.new(a.outputs[0], q.inputs[0])
    r = _jenjang(n, daftar); l.new(q.outputs[0], r.inputs[0])
    t2 = _tekstur(n, l, skala * 9, 8, acak=False); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .55
    r2 = _jenjang(n, [(.3, '#8a8a8a'), (.65, '#ffffff')]); l.new(t2.outputs['Fac'], r2.inputs[0]); l.new(r.outputs[0], c.inputs[6]); l.new(r2.outputs[0], c.inputs[7]); l.new(c.outputs[2], p.inputs['Base Color'])
    b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = benjol; b.inputs['Distance'].default_value = .12; l.new(t2.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal'])
    p.inputs['Roughness'].default_value = kasar; return m
def bulan_bahan(nama, cahaya, kuat=1.5, gelap=.012, tepi=.14, r=1, pekat=.22):
    """Bulan yang menerangi dirinya sendiri dari arah tertentu, supaya beberapa Bulan bisa berbeda fase dalam satu gambar."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    t = _tekstur(n, l, 1.25 / r, 8, acak=False, distorsi=.3); r_ = _jenjang(n, [(.40, '#7f7c79'), (.50, '#a9a59e'), (.58, '#dcd8cf'), (.75, '#f3efe6')]); l.new(t.outputs['Fac'], r_.inputs[0])
    v = _tekstur(n, l, 5.5 / r, acak=False, jenis='ShaderNodeTexVoronoi'); rv = _jenjang(n, [(0, '#c9c9c9'), (.13, '#c2c2c2'), (.17, '#ffffff'), (.22, '#e6e6e6'), (.5, '#e2e2e2')]); l.new(v.outputs['Distance'], rv.inputs[0])
    c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .6; l.new(r_.outputs[0], c.inputs[6]); l.new(rv.outputs[0], c.inputs[7])
    g = n.new('ShaderNodeNewGeometry'); d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = Vector(cahaya).normalized(); l.new(g.outputs['Normal'], d.inputs[0])
    q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs[1].default_value = -.02; q.inputs[2].default_value = tepi; q.inputs[3].default_value = gelap; q.inputs[4].default_value = 1; l.new(d.outputs['Value'], q.inputs[0])
    k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = kuat; l.new(q.outputs[0], k.inputs[0])
    e = n.new('ShaderNodeEmission'); l.new(c.outputs[2], e.inputs[0]); l.new(k.outputs[0], e.inputs[1]); o = n.new('ShaderNodeOutputMaterial')
    # sisi gelapnya hampir tembus pandang: dari Bumi warnanya sama dengan langit di depannya
    z = n.new('ShaderNodeMapRange'); z.inputs[3].default_value = pekat; l.new(q.outputs[0], z.inputs[0]); bk = n.new('ShaderNodeMath'); bk.operation = 'SUBTRACT'; bk.inputs[0].default_value = 1; l.new(g.outputs['Backfacing'], bk.inputs[1]); kl = n.new('ShaderNodeMath'); kl.operation = 'MULTIPLY'; l.new(z.outputs[0], kl.inputs[0]); l.new(bk.outputs[0], kl.inputs[1]); tr = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader'); l.new(kl.outputs[0], x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); return m

def halo(pos, r, w, kuat, kam):
    """Cahaya lembut di sekitar Bulan atau Matahari: piringan yang memudar ke tepinya, menghadap kamera."""
    m = bpy.data.materials.new('halo'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    k = n.new('ShaderNodeTexCoord'); p = n.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (1 / r,) * 3; g = n.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; l.new(k.outputs['Object'], p.inputs[0]); l.new(p.outputs[0], g.inputs[0])
    q = n.new('ShaderNodeMath'); q.operation = 'POWER'; q.inputs[1].default_value = 2.4; l.new(g.outputs['Fac'], q.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); e.inputs[1].default_value = kuat; t = n.new('ShaderNodeBsdfTransparent'); x = n.new('ShaderNodeMixShader')
    l.new(q.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[0], o.inputs[0])
    v = [(0, 0, 0)] + [(r * cos(2 * pi * i / 64), r * sin(2 * pi * i / 64), 0) for i in range(64)]; b = jala('halo', v, [(0, i + 1, (i + 1) % 64 + 1) for i in range(64)], m, pos, halus=False); b.rotation_euler = (Vector(kam) - Vector(pos)).to_track_quat('Z', 'Y').to_euler(); b.visible_shadow = False; return b

# ---------- bentuk ----------
def benda(nama, me, m, pos=(0, 0, 0), rot=(0, 0, 0), halus=True, sudut=40):
    o = bpy.data.objects.new(nama, me); kol.objects.link(o); o.location = pos; o.rotation_euler = rot
    if m: me.materials.append(m)
    if halus:
        me.shade_smooth()
        if sudut and me.polygons: 
            try: me.set_sharp_from_angle(angle=rad(sudut))
            except Exception: pass
    return o
def dari_bm(nama, bm, m, pos, rot, halus=True, sudut=40):
    me = bpy.data.meshes.new(nama); bm.normal_update(); bm.to_mesh(me); bm.free(); return benda(nama, me, m, pos, rot, halus, sudut)
def jala(nama, v, f, m, pos=(0, 0, 0), rot=(0, 0, 0), halus=True, sudut=40):
    me = bpy.data.meshes.new(nama); me.from_pydata([tuple(x) for x in v], [], f); me.update(); return benda(nama, me, m, pos, rot, halus, sudut)
def kubus(u, pos=(0, 0, 0), m=None, tumpul=.02, rot=(0, 0, 0), seg=3, nama='kubus'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=u, verts=bm.verts)
    t = min(tumpul, min(u) * .49)
    if t > 0: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=t, segments=seg, profile=.5, affect='EDGES')
    return dari_bm(nama, bm, m, pos, rot, True, 50 if seg > 1 else 20)
def bubut(profil, m, pos=(0, 0, 0), a0=0, a1=2 * pi, seg=96, rot=(0, 0, 0), sudut=40, tutup=True, nama='bubut'):
    """Memutar profil (r, z) mengelilingi sumbu Z. a0..a1 kurang dari satu putaran menghasilkan benda terbelah."""
    penuh = abs(a1 - a0 - 2 * pi) < 1e-6; n = seg if penuh else seg + 1; v, f = [], []; k = len(profil)
    for i in range(n):
        a = a0 + (a1 - a0) * i / seg; v += [(r * cos(a), r * sin(a), z) for r, z in profil]
    for i in range(seg):
        for j in range(k - 1):
            a, b = i * k + j, ((i + 1) % n) * k + j; f.append((a, b, b + 1, a + 1))
    if not penuh and tutup:
        f.append(tuple(range(k))); f.append(tuple((n - 1) * k + j for j in reversed(range(k))))
    me = bpy.data.meshes.new(nama); me.from_pydata(v, [], f); bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return dari_bm(nama, bm, m, pos, rot, True, sudut)
def tab(r, h, t=.01, z=0):
    """Profil silinder padat bertepi bulat."""
    t = min(t, r * .5, h * .5); b = [(r - t + t * sin(a), z + t - t * cos(a)) for a in [pi / 2 * i / 5 for i in range(6)]]; c = [(r - t + t * cos(a), z + h - t + t * sin(a)) for a in [pi / 2 * i / 5 for i in range(6)]]
    return [(0, z)] + b + c + [(0, z + h)]
def silinder(r, h, pos=(0, 0, 0), m=None, tumpul=.01, rot=(0, 0, 0), seg=64, a0=0, a1=2 * pi): return bubut(tab(r, h, tumpul), m, pos, a0, a1, seg, rot, nama='silinder')
def wadah(r, h, tebal, m, pos=(0, 0, 0), dasar=None, bulat=.0, bibir=0, seg=96, rot=(0, 0, 0)):
    """Gelas: silinder berongga dengan dasar."""
    d = dasar or tebal; b = bulat or tebal * .8; lu = [(r - b + b * sin(pi / 2 * i / 6), b - b * cos(pi / 2 * i / 6)) for i in range(7)]; c = max(b - tebal, tebal * .3)
    da = [(r - tebal - c + c * sin(pi / 2 * i / 6), d + c - c * cos(pi / 2 * i / 6)) for i in range(7)]
    atas = [(r, h - tebal), (r + bibir, h - tebal * .3), (r + bibir - tebal * .5, h), (r - tebal, h - tebal * .5)]
    return bubut([(0, 0)] + lu + atas + da[::-1] + [(0, d)], m, pos, seg=seg, rot=rot, nama='wadah')
def bola(r, pos=(0, 0, 0), m=None, skala=(1, 1, 1), seg=48, rot=(0, 0, 0), goyang=0, frek=2, nama='bola'):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    for v in bm.verts:
        k = 1 + goyang * noise.noise(v.co / r * frek + Vector(pos) * 3.1 + Vector((5, 1, 9))); v.co = Vector((v.co.x * skala[0], v.co.y * skala[1], v.co.z * skala[2])) * k
    return dari_bm(nama, bm, m, pos, rot, True, 0)
def antara(p, q, r, m, r2=None, seg=32, tumpul=.004):
    p, q = Vector(p), Vector(q); d = q - p; h = d.length; r2 = r if r2 is None else r2; t = min(tumpul, r * .4, h * .3)
    o = bubut([(0, 0), (max(r - t, 0), 0), (r, t), (r2, h - t), (max(r2 - t, 0), h), (0, h)], m, p, seg=seg, nama='batang'); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o
def pipa(titik, r, m, siklik=False, jenis='NURBS', sisi=6, isi=True, nama='pipa', ujung=None):
    c = bpy.data.curves.new(nama, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = sisi; c.use_fill_caps = isi; c.resolution_u = 16
    s = c.splines.new(jenis); s.points.add(len(titik) - 1)
    for i, (q, p) in enumerate(zip(s.points, titik)): q.co = (*p, 1); q.radius = ujung(i / (len(titik) - 1)) if ujung else 1
    s.use_cyclic_u = siklik; s.use_smooth = True
    if jenis == 'NURBS': s.order_u = 4; s.use_endpoint_u = True
    o = bpy.data.objects.new(nama, c); kol.objects.link(o); c.materials.append(m); return o
def lembar(fn, nx, ny, m, pos=(0, 0, 0), rot=(0, 0, 0), tebal=0, nama='lembar', sudut=0):
    v = [fn(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; f = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    o = jala(nama, v, f, m, pos, rot, True, sudut)
    if tebal: s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = tebal; s.offset = 0
    return o
def teks(isi, ukuran, pos, m, rot=(pi / 2, 0, 0), tebal=.0, rata='CENTER', huruf='C:/Windows/Fonts/segoeuib.ttf', tegak='CENTER'):
    c = bpy.data.curves.new('teks', 'FONT'); c.body = isi; c.size = ukuran; c.extrude = tebal; c.align_x = rata; c.align_y = tegak
    try: c.font = bpy.data.fonts.load(huruf, check_existing=True)
    except Exception: pass
    o = bpy.data.objects.new('teks', c); kol.objects.link(o); o.location = pos; o.rotation_euler = rot; c.materials.append(m); return o
def induk(daftar, pos=(0, 0, 0), rot=(0, 0, 0), skala=1):
    e = bpy.data.objects.new('grup', None); kol.objects.link(e)
    for o in daftar:
        if o.parent is None: o.parent = e
    e.location = pos; e.rotation_euler = rot; e.scale = (skala,) * 3; return e
class Kumpul:
    """with Kumpul() as g: … semua benda yang dibuat di dalamnya masuk g.isi"""
    def __enter__(s): s.a = set(kol.objects); s.isi = []; return s
    def __exit__(s, *x): s.isi = [o for o in kol.objects if o not in s.a]
def tanpa_bayang(*o):
    for x in o: x.visible_shadow = False

# ---------- cahaya, latar, kamera ----------
def lampu(pos, daya, ukuran, w='#ffffff', sasar=(0, 0, 0)):
    l = bpy.data.lights.new('lampu', 'AREA'); l.energy = daya; l.size = ukuran; l.color = warna(w)[:3]; o = bpy.data.objects.new('lampu', l); o.location = pos
    o.rotation_euler = (Vector(sasar) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); kol.objects.link(o); return o
def titik(pos, daya, w='#ffb765', r=.03):
    l = bpy.data.lights.new('titik', 'POINT'); l.energy = daya; l.shadow_soft_size = r; l.color = warna(w)[:3]; o = bpy.data.objects.new('titik', l); o.location = pos; kol.objects.link(o); return o
def matahari(arah, daya, w='#fff1dc', sudut=1.5):
    l = bpy.data.lights.new('matahari', 'SUN'); l.energy = daya; l.angle = rad(sudut); l.color = warna(w)[:3]; o = bpy.data.objects.new('matahari', l); o.rotation_euler = Vector(arah).to_track_quat('-Z', 'Y').to_euler(); kol.objects.link(o); return o
def langit(daftar, kuat=1, latar=None):
    """Langit bergradasi menurut ketinggian pandang: [(−1..1, warna)]. latar: warna lain khusus untuk kamera."""
    w = bpy.data.worlds.new('dunia'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; l = w.node_tree.links; b = n['Background']; b.inputs[1].default_value = kuat
    k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -1; l.new(k.outputs['Generated'], s.inputs[0]); l.new(s.outputs['Z'], q.inputs[0])
    r = _jenjang(n, [((p + 1) / 2, c) for p, c in daftar]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs[0])
    if latar:
        b2 = n.new('ShaderNodeBackground'); r2 = _jenjang(n, [((p + 1) / 2, c) for p, c in latar[0]]); l.new(q.outputs[0], r2.inputs[0]); l.new(r2.outputs[0], b2.inputs[0]); b2.inputs[1].default_value = latar[1]
        lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMixShader'); l.new(lp.outputs['Is Camera Ray'], mx.inputs[0]); l.new(b.outputs[0], mx.inputs[1]); l.new(b2.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['World Output'].inputs[0])
def layar(w, lebar=40, dalam=6, tinggi=20, lengkung=3, z=0, m=None):
    """Latar studio: lantai yang melengkung menjadi dinding."""
    p = [(-14, z)] + [(dalam - lengkung + lengkung * sin(a), z + lengkung - lengkung * cos(a)) for a in [pi / 2 * i / 14 for i in range(15)]] + [(dalam, z + tinggi)]
    v = [(x, y, zz) for y, zz in p for x in (-lebar, lebar)]; f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(p) - 1)]
    return jala('layar', v, f, m or mat('layar', w, .9), sudut=0)
def bintang(n=500, jarak=300, r=.35, kuat=3):
    m = pijar('bintang', '#dfe6ff', kuat); bm = bmesh.new()
    for _ in range(n):
        d = Vector((random.gauss(0, 1), random.gauss(0, 1), abs(random.gauss(0, 1)))).normalized() * jarak; bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r * random.uniform(.3, 1) ** 2, matrix=Matrix.Translation(d))
    return dari_bm('bintang', bm, m, (0, 0, 0), (0, 0, 0))
def kamera(pos, sasar, lensa=50, f=None, fokus=None):
    k = bpy.data.cameras.new('kamera'); k.lens = lensa; k.clip_end = 2000; o = bpy.data.objects.new('kamera', k); kol.objects.link(o); sc.camera = o; o.location = pos; o.rotation_euler = (Vector(sasar) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler()
    if f: k.dof.use_dof = True; k.dof.aperture_fstop = f; k.dof.focus_distance = (Vector(fokus or sasar) - Vector(pos)).length
    return o
def kamera_datar(lebar, miring=20, pusat=(0, 0, 0)):
    """Kamera tanpa perspektif untuk gambar yang ditimpa panah dan angka: selebar gambar = `lebar` satuan, jadi ukurannya
    tetap di mana pun. Titik (x, y, z) jatuh setinggi z cos(miring) + y sin(miring)."""
    a = rad(miring); p = Vector(pusat); o = kamera(tuple(p + Vector((0, -60 * cos(a), 60 * sin(a)))), pusat); o.data.type = 'ORTHO'; o.data.ortho_scale = lebar; return o
def alas_bayangan(u=(200, 200), pos=(0, 0, 0)):
    """Lantai yang hanya menangkap bayangan; untuk gambar berlatar tembus."""
    o = kubus((*u, .001), pos, mat('alas', '#808080', 1), 0); o.is_shadow_catcher = True; return o
def rumput(x0, x1, y0, y1, n, m, tinggi=(.25, .5), z=0, lebar=.05):
    v, f = [], []
    for _ in range(n):
        x, y, q, h = random.uniform(x0, x1), random.uniform(y0, y1), random.uniform(0, 2 * pi), random.uniform(*tinggi); c, s = cos(q), sin(q); b = random.uniform(.1, .5) * h; r = random.uniform(0, 2 * pi); bx, by = b * cos(r), b * sin(r); i = len(v)
        v += [(x - c * lebar, y - s * lebar, z), (x + c * lebar, y + s * lebar, z), (x - c * lebar * .7 + bx * .35, y - s * lebar * .7 + by * .35, z + h * .6), (x + c * lebar * .7 + bx * .35, y + s * lebar * .7 + by * .35, z + h * .6), (x + bx, y + by, z + h)]
        f += [(i, i + 1, i + 3, i + 2), (i + 2, i + 3, i + 4)]
    return jala('rumput', v, f, m, sudut=0)
def bola_kaki(r, pos=(0, 0, 0), putar=0, seg=160):
    """Bola sepak: 12 segi lima hitam di antara segi enam putih. `putar` = sudut gelinding ke kanan (radian)."""
    g = (1 + 5 ** .5) / 2; P = [Vector(p).normalized() for a in (-1, 1) for b in (-g, g) for p in ((0, a, b), (a, b, 0), (b, 0, a))]; dekat = lambda p: sorted((-p.dot(q), i) for i, q in enumerate(P))
    muka = [(P[a] + P[b] + P[c]).normalized() for a in range(12) for b in range(a) for c in range(b) if min(P[a].dot(P[b]), P[b].dot(P[c]), P[a].dot(P[c])) > .4]
    tet = [[j for j in range(12) if j != i and P[i].dot(P[j]) > .4] for i in range(12)]; hitam, putih, jahit = mat('hitam', '#20232c', .35, lapis=.4), mat('putih', '#f4f4f0', .38, lapis=.35), mat('jahit', '#9aa0ab', .8)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1); awal = Matrix.Rotation(.5, 3, 'X') @ Matrix.Rotation(.3, 3, 'Z')
    for k in bm.faces:
        p = (awal.inverted() @ k.calc_center_median()).normalized(); i = dekat(p)[0][1]; d = max((p - P[i] * p.dot(P[i])).dot((P[j] - P[i] * P[j].dot(P[i])).normalized()) / p.dot(P[i]) for j in tet[i])
        h = sorted((-p.dot(q) for q in muka)); k.material_index = 0 if d < .335 else 2 if d < .352 or h[1] - h[0] < .016 else 1
    bmesh.ops.scale(bm, vec=(r, r, r), verts=bm.verts); o = dari_bm('bola kaki', bm, hitam, pos, (0, putar, 0), True, 0); o.data.materials.append(putih); o.data.materials.append(jahit); return o
def render(berkas, w, h, sampel, terang=0, kontras='AgX - Medium High Contrast', pantul=None, tembus=False):
    """tembus: latarnya tembus pandang (PNG RGBA), supaya bendanya menyatu dengan kartu di tema terang dan gelap."""
    r = sc.render; r.film_transparent = tembus; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = w, h; r.filepath = berkas; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA' if tembus else 'RGB'
    c = sc.cycles; c.samples = sampel; c.use_denoising = True; c.use_adaptive_sampling = True; c.transmission_bounces = 14; c.transparent_max_bounces = 14; c.max_bounces = 14; c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6
    pr = bpy.context.preferences.addons['cycles'].preferences
    for jenis in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = jenis; pr.get_devices(); ada = [d for d in pr.devices if d.type == jenis]
            if ada:
                for d in pr.devices: d.use = d.type == jenis
                c.device = 'GPU'; break
        except Exception: pass
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = kontras; sc.view_settings.exposure = terang
    t = time.time(); bpy.ops.render.render(write_still=True); print(f'#RENDER {berkas} {time.time() - t:.1f} dtk')
