# Uji kemampuan: sel hewan yang dibelah, dibuat seluruhnya dengan skrip.
# blender -b --factory-startup -P sel.py -- <keluaran.png> <lebar> <tinggi> <sampel> [model.glb]
import bpy, bmesh, sys, math, random, time
from mathutils import Vector, noise, Matrix

arg = sys.argv[sys.argv.index('--') + 1:]
PNG, W, H, SAMPEL = arg[0], int(arg[1]), int(arg[2]), int(arg[3])
GLB = arg[4] if len(arg) > 4 else None
WEB = len(arg) > 5 and arg[5] == 'web'
random.seed(7)
t0 = time.time()

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
kol = sc.collection

# ---------- bahan ----------
def warna(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)

def bahan(nama, w, kasar=.38, sss=.35, skala=.12, lapis=.25, tembus=0, benjol=.0, frek=18, alfa=1, pijar=0):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    n = m.node_tree.nodes; p = n['Principled BSDF']
    p.inputs['Base Color'].default_value = warna(w)
    p.inputs['Roughness'].default_value = kasar
    p.inputs['Subsurface Weight'].default_value = sss
    p.inputs['Subsurface Radius'].default_value = (1, .45, .3)
    p.inputs['Subsurface Scale'].default_value = skala
    p.inputs['Coat Weight'].default_value = lapis
    p.inputs['Coat Roughness'].default_value = .18
    p.inputs['Transmission Weight'].default_value = tembus
    p.inputs['Alpha'].default_value = alfa
    if pijar:
        p.inputs['Emission Color'].default_value = warna(w); p.inputs['Emission Strength'].default_value = pijar
    if benjol:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = frek; t.inputs['Detail'].default_value = 5
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = benjol; b.inputs['Distance'].default_value = .03
        m.node_tree.links.new(t.outputs['Fac'], b.inputs['Height']); m.node_tree.links.new(b.outputs['Normal'], p.inputs['Normal'])
    return m

B = dict(
    membran=bahan('membran', '#f0a48a', .42, .5, .25, .3, benjol=.55, frek=9),
    tepi=bahan('tepi', '#ffd9c2', .3, .6, .12, .4),
    sitoplasma=bahan('sitoplasma', '#f7cdb4', .3, .7, .4, .55, benjol=.35, frek=5),
    inti=bahan('inti', '#7a5bd0', .36, .4, .15, .35, benjol=.35, frek=14),
    isi=bahan('isi inti', '#cfc0fb', .4, .6, .2, .3, benjol=.7, frek=9),
    nukleolus=bahan('nukleolus', '#4b2fa3', .45, .3, .08, .2, benjol=1, frek=22),
    rek=bahan('retikulum endoplasma', '#4f86e8', .34, .4, .08, .4),
    ribosom=bahan('ribosom', '#1c3f94', .4, .2, .02, .2),
    golgi=bahan('badan golgi', '#f2b134', .32, .45, .08, .45),
    mito=bahan('mitokondria', '#d9483b', .34, .45, .08, .45, benjol=.25, frek=20),
    krista=bahan('krista', '#ffb08f', .34, .55, .06, .4),
    matriks=bahan('matriks', '#a82f2a', .45, .4, .06, .2),
    liso=bahan('lisosom', '#3fae6a', .25, .5, .1, .6),
    sentriol=bahan('sentriol', '#12a5a0', .35, .3, .03, .4),
    benang=bahan('mikrotubulus', '#ffe9d8', .4, .5, .03, .3),
)

# ---------- pembuat bentuk ----------
def benda(nama, v, f, m, halus=True):
    me = bpy.data.meshes.new(nama); me.from_pydata([tuple(x) for x in v], [], f); me.update()
    o = bpy.data.objects.new(nama, me); kol.objects.link(o); me.materials.append(m)
    if halus: me.shade_smooth()
    return o

def bola(nama, pos, r, m, seg=32, skala=(1, 1, 1), goyang=0):
    if WEB: seg = max(12, seg // 2)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1)
    for v in bm.verts:
        k = 1 + goyang * noise.noise(v.co * 2.2 + Vector(pos) * 3)
        v.co = Vector((v.co.x * r * skala[0], v.co.y * r * skala[1], v.co.z * r * skala[2])) * k + Vector(pos)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth()
    o = bpy.data.objects.new(nama, me); kol.objects.link(o); return o

CETAK = {}
def butir(nama, titik, r, m):
    """Banyak bola kecil dalam satu benda, disalin dari satu cetakan."""
    d = 1 if WEB else 2
    if d not in CETAK:
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=d, radius=1); bm.verts.ensure_lookup_table()
        CETAK[d] = ([x.co.copy() for x in bm.verts], [tuple(v.index for v in q.verts) for q in bm.faces]); bm.free()
    cv, cf = CETAK[d]; v, f = [], []
    for p in titik:
        k = r * random.uniform(.8, 1.2); n = len(v)
        v += [p + c * k for c in cv]; f += [tuple(n + i for i in q) for q in cf]
    return benda(nama, v, f, m)

def pipa(nama, jalur, r, m, tutup=False, sisi=4):
    c = bpy.data.curves.new(nama, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 1 if WEB else sisi; c.use_fill_caps = True
    for j in (jalur if isinstance(jalur[0], (list,)) else [jalur]):
        s = c.splines.new('POLY'); s.points.add(len(j) - 1)
        for q, p in zip(s.points, j): q.co = (*p, 1)
        s.use_cyclic_u = tutup; s.use_smooth = True
    o = bpy.data.objects.new(nama, c); kol.objects.link(o); c.materials.append(m); return o

def pita(nama, jalur, z0, z1, tebal, m, naik=None):
    """Lembaran berdiri yang mengikuti jalur datar, tepinya membulat."""
    n = 4 if WEB else 9; v, f = [], []
    if WEB: jalur = jalur[::3] + [jalur[-1]]
    for i, p in enumerate(jalur):
        q = i / (len(jalur) - 1); puncak = z1 if naik is None else z0 + (z1 - z0) * naik(q)
        for k in range(n):
            v.append((p[0], p[1], z0 + (puncak - z0) * k / (n - 1)))
    for i in range(len(jalur) - 1):
        for k in range(n - 1):
            a = i * n + k; f.append((a, a + n, a + n + 1, a + 1))
    o = benda(nama, v, f, m)
    s = o.modifiers.new('tebal', 'SOLIDIFY'); s.thickness = tebal; s.offset = 0; s.use_rim = True
    b = o.modifiers.new('bulat', 'BEVEL'); b.width = tebal * .46; b.segments = 1 if WEB else 4; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(50)
    return o

# ---------- badan sel: mangkuk setengah bola ----------
R = 2.0
def jari(d, dasar=R):
    return dasar * (1 + .07 * noise.noise(d * 1.15 + Vector((3.1, .4, 7))) + .012 * noise.noise(d * 6))

NA, NP = (96, 22) if WEB else (220, 60)
v, f = [], []
for j in range(NP + 1):
    ph = math.pi / 2 + (math.pi / 2) * j / NP
    for i in range(NA):
        th = 2 * math.pi * i / NA
        d = Vector((math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th), math.cos(ph)))
        p = d * jari(d); p.z *= .82; v.append(p)
for j in range(NP):
    for i in range(NA):
        a, b = j * NA + i, j * NA + (i + 1) % NA
        f.append((a, a + NA, b + NA, b))
benda('membran', v, f, B['membran'])

def tepi(geser, z):
    j = []
    for i in range(NA):
        th = 2 * math.pi * i / NA; d = Vector((math.cos(th), math.sin(th), 0)); p = d * (jari(d) + geser); p.z = z; j.append(p)
    return j
pipa('membran lapis luar', tepi(-.035, .0), .05, B['tepi'], True, 6)
pipa('membran lapis dalam', tepi(-.125, .0), .05, B['tepi'], True, 6)

v, f = [], []
NR = 22 if WEB else 70
for j in range(NR + 1):
    for i in range(NA):
        th = 2 * math.pi * i / NA; d = Vector((math.cos(th), math.sin(th), 0)); r = (jari(d) - .15) * (j / NR)
        p = d * r; p.z = -.07 + .035 * noise.noise(Vector((p.x * 2.4, p.y * 2.4, 1.7))) + .05 * (j / NR) ** 14; v.append(p)
for j in range(NR):
    for i in range(NA):
        a, b = j * NA + i, j * NA + (i + 1) % NA; f.append((a, a + NA, b + NA, b))
benda('sitoplasma', v, f, B['sitoplasma'])

# ---------- inti sel, dibelah ----------
C = Vector((-.34, .28, .12)); RI = .66
def belah(o, sudut, geser=0):
    k = bpy.data.meshes.new('pisau'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2); bm.to_mesh(k); bm.free()
    p = bpy.data.objects.new('pisau', k); kol.objects.link(p)
    p.matrix_world = Matrix.Translation(C) @ Matrix.Rotation(sudut, 4, 'Z') @ Matrix.Translation(Vector((1 + geser, 1 + geser, 1 + geser)))
    m = o.modifiers.new('belah', 'BOOLEAN'); m.object = p; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='belah')
    bpy.data.objects.remove(p)
SUDUT = math.radians(-112)
kulit = bola('selubung inti', C, RI, B['inti'], 96, goyang=.03)
belah(kulit, SUDUT)
s = kulit.modifiers.new('t', 'SOLIDIFY'); s.thickness = .045; s.offset = -1
isi = bola('nukleoplasma', C, RI - .05, B['isi'], 96, goyang=.03); belah(isi, SUDUT, .014)
bola('nukleolus', C + Vector((.03, -.05, .02)), .2, B['nukleolus'], 48, goyang=.12)
# pori inti
pori = []
for i in range(260):
    z = 1 - 2 * (i + .5) / 260; r = math.sqrt(1 - z * z); th = i * 2.399963
    d = Vector((r * math.cos(th), r * math.sin(th), z))
    l = Matrix.Rotation(-SUDUT, 3, 'Z') @ d
    if z < -.25 or (l.x > -.05 and l.y > -.05 and z > -.05): continue
    pori.append(C + d * (RI * (1 + .03 * noise.noise(d * 2.2 + C * 3)) + .004))
butir('pori inti', pori, .021, B['isi'])
# benang kromatin
for k in range(16):
    p = C + Vector((random.uniform(-.28, .28), random.uniform(-.28, .28), random.uniform(-.25, .25))); j = []
    a = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized()
    for i in range(40):
        a = (a + .55 * noise.noise_vector(p * 5 + Vector((k, i * .1, 0)))).normalized(); p = p + a * .022
        if (p - C).length > RI - .12: a = (C - p).normalized()
        j.append(p.copy())
    pipa(f'kromatin {k}', j, .013, B['inti'])

# ---------- retikulum endoplasma ----------
def lipat(cx, cy, r0, jarak, n, a0, a1, amp=.03, titik=70):
    j = []
    for k in range(n):
        r = r0 + jarak * k; rs = range(titik + 1)
        for i in (rs if k % 2 == 0 else reversed(rs)):
            q = i / titik; a = a0 + (a1 - a0) * q
            rr = r + amp * math.sin(q * 9 + k * 1.3) * (.5 + .5 * k / n)
            j.append((cx + rr * math.cos(a), cy + rr * math.sin(a), 0))
        if k < n - 1:
            ujung = a1 if k % 2 == 0 else a0; arah = 1 if k % 2 == 0 else -1
            for i in range(1, 9):
                t = math.pi * i / 9; rr = r + jarak / 2 - jarak / 2 * math.cos(t); a = ujung + arah * .055 * math.sin(t)
                j.append((cx + rr * math.cos(a), cy + rr * math.sin(a), 0))
    return j
jl = lipat(C.x, C.y, .80, .105, 5, math.radians(62), math.radians(205))
pita('retikulum kasar', jl, -.12, .30, .042, B['rek'], naik=lambda q: .82 + .18 * math.sin(q * 41) * math.sin(q * 7))
rb = []
for i in range(0, len(jl) - 1, 1):
    a, b = Vector(jl[i]), Vector(jl[i + 1]); t = (b - a).normalized(); n = Vector((-t.y, t.x, 0))
    for s in (-1, 1):
        for _ in range(2):
            rb.append(a.lerp(b, random.random()) + n * s * .030 + Vector((0, 0, random.uniform(-.02, .22))))
butir('ribosom menempel', rb, .0135, B['ribosom'])
# retikulum halus: jaring pipa
jr = []
for k in range(13):
    a = math.radians(206 + k * 4.0); r = random.uniform(.84, 1.02); p = Vector((C.x + r * math.cos(a), C.y + r * math.sin(a), .0)); arah = a + random.uniform(-.6, .6); j = []
    for i in range(26):
        arah += .55 * noise.noise(p * 3 + Vector((0, k, 0))); p = p + Vector((math.cos(arah), math.sin(arah), 0)) * .024
        j.append(p + Vector((0, 0, .035 + .04 * math.sin(i * .5 + k))))
    jr.append(j)
pipa('retikulum halus', jr, .032, B['rek'], sisi=6)

# ---------- badan Golgi ----------
G = Vector((.92, .55, 0))
for k in range(5):
    r = .20 + .088 * k; lebar = math.radians(74 - 7 * abs(k - 2)); tengah = math.radians(28); j = []
    for i in range(41):
        a = tengah - lebar + 2 * lebar * i / 40; j.append((G.x + r * math.cos(a), G.y + r * math.sin(a), 0))
    pita(f'golgi {k}', j, -.10, .24, .055, B['golgi'], naik=lambda q: .72 + .28 * math.sin(math.pi * q))
    for e in (j[0], j[-1]): bola(f'ujung golgi {k}', (e[0], e[1], .05), .047, B['golgi'], 20)
butir('vesikel', [G + Vector((r * math.cos(a), r * math.sin(a), random.uniform(.0, .06))) for r, a in
      [(random.uniform(.68, .86), math.radians(random.uniform(-45, 100))) for _ in range(15)]], .042, B['golgi'])

# ---------- mitokondria ----------
def mitokondria(x, y, putar, pj=.30, r=.155, buka=True):
    M = Matrix.Translation(Vector((x, y, .03))) @ Matrix.Rotation(putar, 4, 'Z')
    def kapsul(rr, sudut0, sudut1, ns=72, nl=26):
        if WEB: ns, nl = 28, 12
        v, f = [], []
        for i in range(ns + 1):
            u = -1 + 2 * i / ns; xx = (pj + rr) * math.sin(u * math.pi / 2)
            t = max(0, abs(xx) - pj); rad = math.sqrt(max(0, rr * rr - t * t)); bengkok = .10 * (xx / (pj + rr)) ** 2
            for k in range(nl + 1):
                a = sudut0 + (sudut1 - sudut0) * k / nl
                v.append(M @ Vector((xx, rad * math.cos(a) + bengkok, rad * math.sin(a))))
        for i in range(ns):
            for k in range(nl):
                a = i * (nl + 1) + k; f.append((a, a + nl + 1, a + nl + 2, a + 1))
        return v, f
    if not buka:
        benda('mitokondria', *kapsul(r, 0, 2 * math.pi, nl=40), B['mito']); return
    benda('mitokondria', *kapsul(r, math.pi, 2 * math.pi), B['mito'])
    def garis(rr, z):
        j = []
        for i in range(120):
            t = 2 * math.pi * i / 120; c, s = math.cos(t), math.sin(t)
            xx = pj * (1 if c > 0 else -1) * min(1, abs(c) * 3) + rr * c; yy = rr * s
            j.append(M @ Vector((xx, yy + .10 * (xx / (pj + rr)) ** 2, z)))
        return j
    pipa('tepi mitokondria', garis(r - .004, 0), .016, B['mito'], True, 5)
    luar = garis(r - .03, -.03); pusat = M @ Vector((0, .02, -.03))
    v = [pusat] + luar; f = [(0, i + 1, (i + 1) % len(luar) + 1) for i in range(len(luar))]
    benda('matriks', v, f, B['matriks'], False)
    j = []; n = 11
    for i in range(n * 14 + 1):
        q = i / (n * 14); xx = -pj - r * .55 + (2 * pj + r * 1.1) * q
        t = max(0, abs(xx) - pj); rad = math.sqrt(max(.0004, (r - .035) ** 2 - t * t)) * .92
        yy = rad * math.tanh(2.6 * math.sin(q * n * math.pi)) / math.tanh(2.6)
        j.append(tuple(M @ Vector((xx, yy + .10 * (xx / (pj + r)) ** 2, 0))))
    pita('krista', j, -.06, .045, .020, B['krista'])
for a in [(.62, -.72, .35), (-.72, -1.22, 2.75), (1.42, -.28, 1.35), (-.35, 1.52, .15)]: mitokondria(*a)
for a in [(-1.62, .10, 1.75), (.35, 1.22, 2.7), (.22, -1.46, .1)]: mitokondria(*a, buka=False, pj=.24, r=.125)

# ---------- lisosom, vesikel, sentriol, ribosom bebas, mikrotubulus ----------
for x, y, r in [(.18, -.62, .13), (1.28, -.86, .15), (-1.42, -.72, .12), (.72, 1.32, .13), (-1.28, .98, .12), (.98, -1.22, .1)]:
    bola('lisosom', (x, y, .05), r, B['liso'], 40, goyang=.06)
S = Vector((.42, -.12, .10))
def sentriol(p, arah):
    q = arah.to_track_quat('Z', 'Y').to_matrix().to_4x4(); js = []
    for i in range(9):
        for k in range(3):
            a = 2 * math.pi * i / 9 + k * .17; r = .062 + .010 * k
            c = Vector((r * math.cos(a), r * math.sin(a), 0))
            js.append([p + q @ (c + Vector((0, 0, -.10))), p + q @ (c + Vector((0, 0, .10)))])
    pipa('sentriol', js, .0105, B['sentriol'], sisi=3)
sentriol(S, Vector((.9, .35, .3))); sentriol(S + Vector((.17, .13, .03)), Vector((-.35, .9, .35)))
jm = []
for k in range(22):
    a = 2 * math.pi * k / 22 + random.uniform(-.1, .1); d = Vector((math.cos(a), math.sin(a), 0)); ujung = d * (jari(d) - .2)
    j = []
    for i in range(30):
        q = i / 29; p = S.lerp(ujung, q); p.z = .02 + .10 * (1 - q) + .02 * math.sin(q * 11 + k); p += Vector((-d.y, d.x, 0)) * .10 * math.sin(q * math.pi) * math.sin(k * 1.7); j.append(p)
    jm.append(j)
pipa('mikrotubulus', jm, .0065, B['benang'], sisi=2)
tb = []
while len(tb) < (220 if WEB else 520):
    a = random.uniform(0, 2 * math.pi); r = 1.78 * math.sqrt(random.random()); p = Vector((r * math.cos(a), r * math.sin(a), -.045))
    if (p - C).length > .78: tb.append(p)
butir('ribosom bebas', tb, .0125, B['ribosom'])

# ---------- cahaya, kamera, latar ----------
def lampu(pos, daya, ukuran, w, sasar=(0, 0, 0)):
    l = bpy.data.lights.new('lampu', 'AREA'); l.energy = daya; l.size = ukuran; l.color = warna(w)[:3]
    o = bpy.data.objects.new('lampu', l); o.location = pos; o.rotation_euler = (Vector(sasar) - Vector(pos)).to_track_quat('-Z', 'Y').to_euler(); kol.objects.link(o)
lampu((-3.6, -2.2, 5.2), 420, 2.2, '#fff1e0'); lampu((4.6, -2.6, 2.6), 150, 3.2, '#bcd0ff'); lampu((1.5, 5.4, 3.0), 380, 2.4, '#ffd9f0'); lampu((0, -4.5, -2.4), 60, 3.5, '#8fa2ff')
w = bpy.data.worlds.new('dunia'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs[0].default_value = warna('#1a2454'); w.node_tree.nodes['Background'].inputs[1].default_value = .55
k = bpy.data.cameras.new('kamera'); k.lens = 50; ko = bpy.data.objects.new('kamera', k); kol.objects.link(ko); sc.camera = ko
ko.location = (.35, -6.7, 5.6); sasar = Vector((0, -.05, -.42)); ko.rotation_euler = (sasar - ko.location).to_track_quat('-Z', 'Y').to_euler()
k.dof.use_dof = True; k.dof.focus_distance = (Vector((0, -.4, 0)) - ko.location).length; k.dof.aperture_fstop = 1.6

dg = bpy.context.evaluated_depsgraph_get(); tseg = 0
for o in kol.objects:
    if o.type in ('MESH', 'CURVE'):
        e = o.evaluated_get(dg); me = e.to_mesh(); tseg += sum(len(q.vertices) - 2 for q in me.polygons); e.to_mesh_clear()
print(f'#BENTUK {time.time() - t0:.1f} detik, {tseg} segitiga, {len(kol.objects)} benda')

if GLB:
    t1 = time.time()
    bpy.ops.export_scene.gltf(filepath=GLB, export_format='GLB', export_apply=True, export_cameras=False, export_lights=False,
                              export_draco_mesh_compression_enable=True, export_draco_mesh_compression_level=6)
    import os; print(f'#GLB {time.time() - t1:.1f} detik, {os.path.getsize(GLB) / 1024:.0f} KB')

if PNG != '-':
    r = sc.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = W, H; r.filepath = PNG; r.image_settings.file_format = 'PNG'
    c = sc.cycles; c.samples = SAMPEL; c.use_denoising = True; c.use_adaptive_sampling = True
    pr = bpy.context.preferences.addons['cycles'].preferences
    for jenis in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = jenis; pr.get_devices(); ada = [d for d in pr.devices if d.type == jenis]
            if ada:
                for d in pr.devices: d.use = d.type == jenis
                c.device = 'GPU'; print('#ALAT', jenis, [d.name for d in ada]); break
        except Exception as e: print('#ALAT gagal', jenis, e)
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .25
    t2 = time.time(); bpy.ops.render.render(write_still=True); print(f'#RENDER {time.time() - t2:.1f} detik')
