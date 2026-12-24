"""Gambar untuk IPA 7 Kelas 8, Tanah bagi Kehidupan Berkelanjutan. Awalan t8s_ untuk pembuka dan cerita, t8_ untuk benda alat dan diagram.
Warna tetap: humus #2f2219, tanah atas #4a3324, tanah bawah #9a5a38, batu lapuk #b79a6e, batu #7d7a74, pasir #dcc08a, debu #b49a78, liat #a5634a."""
import kit, numpy as np
from kit import *
from bentuk_organik import lebur
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import orang, kapsul, profil
from adegan_sampul8 import BERDIRI
from adegan_gelombang8 import _cerah, _meja_tua, halus
from adegan_campuran8 import _acak, _bening, _besi, _keramik, _piring, _gelas, _uap, _cairan_miring, _kain, _gradasi

# ---------- pembantu: warna per titik, gumpalan, daun, rumput ----------
def _jenjang_w(daftar):
    """Fungsi t -> warna linear dari daftar [(t, '#rrggbb')]."""
    T = [t for t, _ in daftar]; C = [warna(w) for _, w in daftar]
    def f(t):
        if t <= T[0]: return C[0]
        for i in range(1, len(T)):
            if t <= T[i]: q = (t - T[i - 1]) / (T[i] - T[i - 1]); return tuple(a + (b - a) * q for a, b in zip(C[i - 1], C[i]))
        return C[-1]
    return f
def _aduk(a, b, t): t = max(0, min(1, t)); return tuple(p + (q - p) * t for p, q in zip(a, b))
def _de(x, y=0, z=0, f=1): return noise.noise(Vector((x * f, y * f, z * f)))
def _awut(x, y=0, z=0, n=5): return noise.fractal(Vector((x, y, z)), 1, 2, n)
def _mw(nama, kasar=.75, lapis=0, sss=0, benjol=0, frek=12, jarak=.02, bintik=0, frek2=30, tembus=0, ior=1.45):
    """Bahan yang warnanya dibaca dari atribut 'w' di setiap titik jala. bintik: belang halus tambahan."""
    m = mat(nama, '#ffffff', kasar, 0, lapis, sss, tembus, ior, benjol=benjol, frek=frek, jarak=jarak); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; a = n.new('ShaderNodeAttribute'); a.attribute_name = 'w'; k = a.outputs['Color']
    if bintik:
        t = kit._tekstur(n, l, frek2, 6); r = kit._jenjang(n, [(.3, campur('#ffffff', '#000000', bintik)), (.62, '#ffffff')]); l.new(t.outputs['Fac'], r.inputs[0]); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = 1; l.new(k, c.inputs[6]); l.new(r.outputs[0], c.inputs[7]); k = c.outputs[2]
    l.new(k, p.inputs['Base Color']); return m
def _jw(nama, V, F, W, m, licin=True):
    """Jala dengan warna linear per titik (W sepanjang V); bahannya dari _mw."""
    o = jala(nama, V, F, m, halus=licin, sudut=0); a = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.asarray(W, 'f').ravel()); return o
def _medan(fn, wr, nx, ny, m, nama='medan'):
    """Permukaan bebas fn(i, j) -> (x, y, z), warnanya wr(x, y, z) di setiap titik."""
    V = [fn(i / nx, j / ny) for j in range(ny + 1) for i in range(nx + 1)]; F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    return _jw(nama, V, F, [wr(*p) for p in V], m)
def _ico(n):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=n, radius=1); bm.verts.index_update(); V = [v.co.copy() for v in bm.verts]; F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); return V, F
def _gumpal(titik, palet, m, bulat=2, goyang=.55, frek=1.4, pipih=(1, 1, .8), b=7, licin=True, nama='gumpal'):
    """Banyak gumpalan tak beraturan (bongkah tanah, batu, tajuk pohon) dalam satu jala. titik: [(x, y, z, r)]; warnanya diacak di antara warna palet."""
    a = _acak(b); T, TF = _ico(bulat); L = [warna(c) for c in palet]; V, F, W = [], [], []
    for x, y, z, r in titik:
        M = Euler([a.uniform(0, 6.3) for _ in range(3)]).to_matrix(); o = Vector([a.uniform(-90, 90) for _ in range(3)]); c = _aduk(a.choice(L), a.choice(L), a.random()); s = [r * k * a.uniform(.8, 1.2) for k in pipih]; i0 = len(V)
        for p in T: q = M @ (p * (1 + goyang * noise.noise(p * frek + o))); V.append((x + q.x * s[0], y + q.y * s[1], z + q.z * s[2])); W.append(c)
        F += [[i + i0 for i in f] for f in TF]
    return _jw(nama, V, F, W, m, licin)
def _daunan(daftar, m, ruas=6, bentuk=lambda t: sin(pi * min(1, t * .94 + .06) ** .75) ** .9, nama='daunan'):
    """Banyak helai daun dalam satu jala. daftar: [(pangkal, arah, atas, panjang, lebar, lentur, lipat, warna pangkal, warna ujung)]. lentur: sudut lengkung total (radian) ke bawah; lipat: tepi terangkat."""
    V, F, W = [], [], []
    for p, d, n, L, w, lk, lp, c1, c2 in daftar:
        p, d = Vector(p), Vector(d).normalized(); s = d.cross(Vector(n)); s = (s if s.length > 1e-4 else d.cross(Vector((.3, 1, .2)))).normalized(); n = s.cross(d).normalized(); i0 = len(V); c1, c2 = warna(c1), warna(c2)
        for j in range(ruas + 1):
            t = j / ruas; a = lk * t; c = p + (d * (sin(a) / lk) - n * ((1 - cos(a)) / lk)) * L if abs(lk) > .01 else p + d * L * t; n2 = n * cos(a) + d * sin(a); g = w / 2 * bentuk(t); k = _aduk(c1, c2, t)
            for u in (-1, 0, 1): V.append(c + s * u * g + n2 * lp * abs(u) * g); W.append(k if u else _aduk(k, (1, 1, .8, 1), .12))
        F += [(i0 + 3 * j + u, i0 + 3 * j + u + 1, i0 + 3 * j + u + 4, i0 + 3 * j + u + 3) for j in range(ruas) for u in (0, 1)]
    return _jw(nama, V, F, W, m)
def _rumput(daerah, n, palet, tinggi=(.2, .4), lebar=.03, h=None, b=5, rebah=.6, m=None, gelap=.45, rapat=1):
    """Helai rumput melengkung, warnanya beragam. daerah: (x0, x1, y0, y1); h(x, y): tinggi tanahnya (None = tidak ditumbuhi). rapat > 1: makin padat ke dekat y0."""
    a = _acak(b); L = [warna(c) for c in palet]; D = [_aduk(c, (0, 0, 0, 1), gelap) for c in L]; V, F, W = [], [], []; x0, x1, y0, y1 = daerah
    for _ in range(n):
        x, y = a.uniform(x0, x1), y0 + (y1 - y0) * a.random() ** rapat; z = h(x, y) if h else 0
        if z is None: continue
        t = a.uniform(*tinggi); q, r = a.uniform(0, 6.3), a.uniform(0, 6.3); l = t * rebah * a.random(); c, s = cos(q) * lebar * a.uniform(.7, 1.2), sin(q) * lebar; i0 = len(V); k = a.randrange(len(L)); e = _aduk(L[k], L[(k + 1) % len(L)], a.random())
        for u, w in ((0, 1), (.42, .85), (.78, .5)): o = l * u ** 1.9; X, Y, Z = x + o * cos(r), y + o * sin(r), z + t * u * (1 - .25 * rebah * u); V += [(X - c * w, Y - s * w, Z), (X + c * w, Y + s * w, Z)]; W += [_aduk(D[k], e, u * 1.2)] * 2
        V.append((x + l * cos(r), y + l * sin(r), z + t * (1 - .25 * rebah))); W.append(e); F += [(i0, i0 + 1, i0 + 3, i0 + 2), (i0 + 2, i0 + 3, i0 + 5, i0 + 4), (i0 + 4, i0 + 5, i0 + 6)]
    return _jw('rumput', V, F, W, m or _mw('rumput', .65, sss=.05))
def _awan(x, y, z, l, t, b=1, kuat=1, w='#ffffff'):
    """Gumpalan awan lembut: selembar bidang menghadap kamera yang pekatnya diatur derau, alasnya lebih datar dan lebih gelap."""
    m = bpy.data.materials.new('awan'); m.use_nodes = True; n = m.node_tree.nodes; k = m.node_tree.links; n.clear(); c = n.new('ShaderNodeTexCoord')
    def peta(s, o): p = n.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = s; p.inputs['Location'].default_value = o; k.new(c.outputs['Object'], p.inputs[0]); return p.outputs[0]
    def hitung(op, *a):
        q = n.new('ShaderNodeMath'); q.operation = op
        for i, v in enumerate(a):
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: k.new(v, q.inputs[i])
        return q.outputs[0]
    d = n.new('ShaderNodeTexNoise'); d.inputs['Scale'].default_value = 1; d.inputs['Detail'].default_value = 7; d.inputs['Roughness'].default_value = .58; k.new(peta((3.4 / l, 1, 2.3 / t), (b * 3.1, b, b * 1.7)), d.inputs['Vector'])
    g = n.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; k.new(peta((2 / l, 1, 2 / t), (0, 0, .18)), g.inputs[0])
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = .36; r.inputs[2].default_value = .72; k.new(hitung('MULTIPLY_ADD', g.outputs['Fac'], .75, hitung('MULTIPLY', d.outputs['Fac'], .62)), r.inputs[0]); s = n.new('ShaderNodeSeparateXYZ'); k.new(peta((1, 1, 2 / t), (0, 0, 0)), s.inputs[0])
    e = n.new('ShaderNodeEmission'); j = kit._jenjang(n, [(.2, campur(w, '#8fb0d0', .45)), (.62, w)]); k.new(hitung('MULTIPLY_ADD', s.outputs['Z'], .5, hitung('MULTIPLY_ADD', d.outputs['Fac'], .5, .25)), j.inputs[0]); k.new(j.outputs[0], e.inputs[0]); e.inputs[1].default_value = 1.05
    x_ = n.new('ShaderNodeMixShader'); k.new(hitung('MULTIPLY', r.outputs[0], kuat), x_.inputs[0]); k.new(n.new('ShaderNodeBsdfTransparent').outputs[0], x_.inputs[1]); k.new(e.outputs[0], x_.inputs[2]); k.new(x_.outputs[0], n.new('ShaderNodeOutputMaterial').inputs[0])
    f = jala('awan', [(-l / 2, 0, -t / 2), (l / 2, 0, -t / 2), (l / 2, 0, t / 2), (-l / 2, 0, t / 2)], [(0, 1, 2, 3)], m, (x, y, z), halus=False); f.visible_shadow = False; f.visible_diffuse = False; return f
def _halus3(P, n=8):
    """Titik-titik kurva halus (Catmull-Rom) lewat titik tiga dimensi P."""
    P = [Vector(p) for p in P]; Q = [P[0], *P, P[-1]]; H = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]): H += [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for t in [i / n for i in range(n)]]
    return H + [P[-1]]
def _orang(x, y, pose=BERDIRI, baju='#2f6fd0', celana='#33415c', putar=0, s=1, z=0, **w):
    """Tokoh boneka yang telapaknya menapak di ketinggian z untuk sikap apa pun. Titik sendi (a, y, c) jatuh di dunia lewat _di(...)."""
    p = min(k[1] for k in pose['kaki']) - .294
    with Kumpul() as k: orang(pose, baju, celana, **w)
    return induk(k.isi, (x, y, z - .5 * s * p), (0, 0, putar), .5 * s)
def _di(x, y, pose, putar=0, s=1, z=0):
    """Fungsi (a, b, c) sendi -> titik dunia untuk tokoh yang dibuat _orang dengan ukuran yang sama. Tangan ada di b = -0,52 (dekat kamera) dan 0,52."""
    p = min(k[1] for k in pose['kaki']) - .294; c, d = cos(putar), sin(putar); return lambda a, b, e: Vector((x + .5 * s * (a * c - b * d), y + .5 * s * (a * d + b * c), z + .5 * s * (e - p)))

# ---------- 1. sarapan ----------
def _nasi(x, y, z, r, h, n=3400, b=3):
    """Gundukan nasi hangat: badan putih yang seluruh permukaannya tertutup butir nasi."""
    a = _acak(b); m = mat('nasi', '#fffdf6', .5, sss=.25, lapis=.12, pijar=.13); H = lambda q, s: h * max(0, 1 - q ** 2.3) ** .8 * (1 + .10 * _de(cos(s) * 1.4, sin(s) * 1.4, q * 2 + b)); R = lambda s: r * (1 + .09 * _de(cos(s) * 1.3, sin(s) * 1.3, b * 3.1))
    lembar(lambda i, j: (R(2 * pi * i) * j * cos(2 * pi * i), R(2 * pi * i) * j * sin(2 * pi * i), H(j, 2 * pi * i) - .03), 64, 24, m, (x, y, z)); T, TF = _ico(1); V, F = [], []
    for _ in range(n):
        s = a.uniform(0, 2 * pi); q = a.random() ** .52 * 1.02; e = .02; p = Vector((R(s) * q * cos(s), R(s) * q * sin(s), H(q, s))); u = Vector((cos(s) * R(s) * e, sin(s) * R(s) * e, H(min(q + e, 1), s) - H(q, s))).normalized(); v = Vector((-sin(s), cos(s), 0)); w = u.cross(v); k = a.uniform(0, 6.3); d = (u * cos(k) + v * sin(k) + w * a.uniform(-.45, .45)).normalized(); f = d.cross(w).normalized(); g = d.cross(f); L, B = .078 * a.uniform(.85, 1.15), .027; i0 = len(V)
        for t in T: V.append(tuple(Vector((x, y, z)) + p + d * t.x * L + f * t.y * B + g * t.z * B))
        F += [[i + i0 for i in q_] for q_ in TF]
    return jala('butir nasi', V, F, m, sudut=0)
def _telur(pos, r=.95, rot=(0, 0, 0), b=1):
    """Telur mata sapi: putihnya berombak dan garing kecokelatan di tepi, kuningnya membulat mengilap."""
    P = _jenjang_w([(0, '#fffdf4'), (.80, '#fffaf0'), (.90, '#f3d9a0'), (.96, '#c98a3c'), (1, '#8a5220')]); R = lambda s: r * (1 + .16 * _de(cos(s) * 1.2, sin(s) * 1.2, b) + .05 * _de(cos(s) * 4, sin(s) * 4, b))
    def f(i, j): s = 2 * pi * i; q = j; k = R(s) * q; return (k * cos(s), k * sin(s), .13 * (1 - q ** 3) + .035 + .05 * q ** 6 * _de(cos(s) * 5, sin(s) * 5, b) * 1.6 + .012 * _de(k * cos(s), k * sin(s), 3, 5))
    def w(x, y, z): s = math.atan2(y, x); return P(math.hypot(x, y) / R(s) + .05 * _de(x, y, 1, 7))
    with Kumpul() as g: _medan(f, w, 120, 26, _mw('putih telur', .3, .45, .15)); bola(.35, (.06, -.03, .13), mat('kuning telur', '#ffa61a', .16, lapis=.9, sss=.2), (1, 1, .72), 48)
    return induk(g.isi, pos, rot)
def _bahan_tempe():
    """Permukaan tempe goreng: biji kedelai keemasan di antara sela yang cokelat."""
    m, n, l, p = kit._dasar('tempe'); v = kit._tekstur(n, l, 5.6, jenis='ShaderNodeTexVoronoi', regang=(1, 1.15, 1)); r = kit._jenjang(n, [(0, '#d99c46'), (.34, '#c9822f'), (.50, '#ab6823'), (.66, '#874d1a')]); l.new(v.outputs['Distance'], r.inputs[0]); t = kit._tekstur(n, l, 1.7, 5); r2 = kit._jenjang(n, [(.34, '#c79a68'), (.56, '#ffffff')]); l.new(t.outputs['Fac'], r2.inputs[0]); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .8; l.new(r.outputs[0], c.inputs[6]); l.new(r2.outputs[0], c.inputs[7]); l.new(c.outputs[2], p.inputs['Base Color'])
    b = n.new('ShaderNodeBump'); b.invert = True; b.inputs['Strength'].default_value = .7; b.inputs['Distance'].default_value = .035; l.new(v.outputs['Distance'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal']); p.inputs['Roughness'].default_value = .68; p.inputs['Specular IOR Level'].default_value = .25; p.inputs['Coat Weight'].default_value = .05; return m
def _bayam(x, y, z, r, b=4):
    """Tumis bayam: daun hijau tua yang layu mengilap, batang hijau muda, irisan cabai dan bawang putih."""
    a = _acak(b); D = []; bt = mat('batang bayam', '#a9c46a', .4, lapis=.4, sss=.2); _gundul = lembar(lambda i, j: (r * j * cos(2 * pi * i), r * .8 * j * sin(2 * pi * i), .30 * (1 - j * j)), 40, 10, mat('dasar bayam', '#244f22', .6), (x, y, z))
    for i in range(150):
        s, q = a.uniform(0, 6.3), a.random() ** .55 * .92; p = (x + r * q * cos(s), y + r * .8 * q * sin(s), z + .40 * (1 - q * q) + a.uniform(-.02, .08)); k = a.uniform(0, 6.3); w = a.choice(('#2b6a2c', '#377c32', '#245826', '#458b3b')); D.append((p, (cos(k), sin(k), a.uniform(-.15, .45)), (a.uniform(-.8, .8), a.uniform(-.8, .8), 1), a.uniform(.34, .55), a.uniform(.34, .50), a.uniform(.2, 2.6), a.uniform(-.7, .9), w, campur(w, '#7fb552', a.uniform(0, .3))))
    _daunan(D, _mw('daun bayam', .3, .6, .08, benjol=.5, frek=9, jarak=.03), 7, lambda t: (sin(pi * min(1, t * .97 + .03)) ** .55) * (1 - .35 * t))
    for i in range(16): s, q, k = a.uniform(0, 6.3), a.random() ** .7 * .85, a.uniform(0, 6.3); c = Vector((x + r * q * cos(s), y + r * .8 * q * sin(s), z + .36 * (1 - q * q) + .08)); L = a.uniform(.3, .55); pipa([c - Vector((cos(k), sin(k), .1)) * L, c + Vector((0, 0, a.uniform(.02, .09))), c + Vector((cos(k + .4), sin(k + .4), -.12)) * L], .038, bt)
    cb = mat('irisan cabai', '#e0301e', .25, lapis=.7); bw = mat('irisan bawang', '#fbf0cf', .4, sss=.3)
    for i in range(9): s, q = a.uniform(0, 6.3), a.random() ** .6 * .8; c = Vector((x + r * q * cos(s), y + r * .8 * q * sin(s), z + .40 * (1 - q * q) + .12)); M = Euler((a.uniform(-.6, .6), a.uniform(-.6, .6), 0)).to_matrix(); pipa([c + M @ Vector((.085 * cos(2 * pi * j / 10), .07 * sin(2 * pi * j / 10), 0)) for j in range(10)], .028, cb, siklik=True) if i < 6 else bola(.09, c, bw, (1, .75, .3), 16, (a.uniform(-.5, .5), a.uniform(-.5, .5), 0))
def _tongkol_goreng(pos, rot=0, s=1):
    """Ikan tongkol goreng utuh, rebah menyamping, kepalanya di x positif. Punggungnya tetap gelap bergaris, sisinya keemasan, dan ada tiga kerat."""
    Q = [(0, .02), (.04, .13), (.10, .22), (.20, .325), (.33, .385), (.46, .375), (.60, .30), (.74, .19), (.86, .095), (.94, .052), (1, .05)]
    def H(t):
        for (a, u), (b, v) in zip(Q, Q[1:]):
            if t <= b: k = (t - a) / (b - a); return u + (v - u) * k * k * (3 - 2 * k) if a < .3 < b else u + (v - u) * k
        return .05
    X = lambda t: 1.45 - 2.7 * t; K = [(.30, .02), (.43, .02), (.56, .02)]; W = _jenjang_w([(-1, '#e9c78a'), (-.45, '#dca651'), (.05, '#c4812f'), (.35, '#8f5a2b'), (.52, '#4c3930'), (1, '#33292a')]); dg = warna('#f6dfb2'); hg = warna('#5f3514')
    def kerat(x, c):   # seberapa dalam titik ini berada di salah satu kerat miring
        return max([max(0, 1 - abs((x - X(t)) - .35 * c) / .055) for t, _ in K]) if abs(c) < .30 else 0
    def f(i, j): t = i; q = 2 * pi * j; h = H(t); c = sin(q) * h; d = cos(q) * h * .62; g = kerat(X(t), c) if d > 0 else 0; return (X(t), c, .27 + d - .06 * g * (d > .05) + .008 * _de(X(t), c, d, 9))
    def w(x, y, z):
        h = H(max(0, min(1, (1.45 - x) / 2.7))); c = y / max(h, .03); k = W(c + .13 * _de(x, y, 0, 6)); g = kerat(x, y) if z > .3 else 0; r = .5 + .5 * sin(26 * x + 9 * y + 3 * _de(x, y, 2, 3)); k = _aduk(k, warna('#1f1a1c'), .55 * max(0, min(1, (c - .38) * 5)) * (r > .58)); k = _aduk(k, hg, .45 * max(0, _de(x, y, 5, 4)) * 2)
        if (1.45 - x) / 2.7 < .20: k = _aduk(k, warna('#7a5230'), .45)
        return _aduk(k, dg, min(1, g * 1.5)) if g > .35 else _aduk(k, hg, g * 1.6)
    ct = _mw('kulit ikan', .3, .5, .05, benjol=.3, frek=26, jarak=.015); sr = mat('sirip goreng', '#7a4a20', .45, lapis=.3, benjol=.4, frek=20, ragam=.5, gelap='#4a2a14')
    with Kumpul() as g:
        _medan(f, w, 220, 72, ct); lempeng_ = lambda P, z, t=.035: (lambda o: o)(jala('sirip', [(a, b, z + e) for e in (0, t) for a, b in P], [tuple(range(len(P)))[::-1], tuple(range(len(P), 2 * len(P)))] + [(i, (i + 1) % len(P), (i + 1) % len(P) + len(P), i + len(P)) for i in range(len(P))], sr, halus=False))
        lempeng_([(-1.20, .045), (-1.36, .22), (-1.62, .47), (-1.74, .52), (-1.60, .25), (-1.52, .02), (-1.60, -.21), (-1.74, -.47), (-1.62, -.43), (-1.36, -.19), (-1.20, -.045)], .25)
        lempeng_([(.62, .36), (.50, .60), (.40, .55), (.12, .37)], .26); lempeng_([(-.10, .34), (-.24, .52), (-.30, .50), (-.36, .27)], .26); lempeng_([(-.18, -.32), (-.32, -.50), (-.38, -.47), (-.44, -.24)], .26); [lempeng_([(-.46 - .12 * i, s_ * (.205 - .036 * i)), (-.53 - .12 * i, s_ * (.222 - .036 * i)), (-.52 - .12 * i, s_ * (.17 - .036 * i))], .26) for i in range(5) for s_ in (-1, 1)]
        lembar(lambda i, j: (.72 - .52 * j, -.02 + .11 * (i - .5) * 2 * sin(pi * (.12 + .88 * j)) - .10 * j, .515 - .05 * j), 6, 10, sr, tebal=.02); bola(.062, (1.20, .07, .385), mat('mata ikan', '#f4efe0', .3, lapis=.6), (1, 1, .5), 20); bola(.03, (1.20, .07, .413), mat('biji mata ikan', '#1a1512', .2), (1, 1, .5), 14)
        pipa([(.90, .28, .36), (.80, .16, .47), (.78, -.02, .50), (.84, -.20, .42), (.92, -.27, .33)], .012, mat('garis insang', '#4a2a14', .6))
    return induk(g.isi, pos, (0, 0, rot), s)
def _garpu(pos, rot=0, u=1):
    b = _besi('#d3d8e0', .2)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * (.20 + .26 * halus(0, .6, j)), .25 + .55 * j, .06 + .07 * ((i - .5) * 2) ** 2 - .05 * j), 10, 10, b, tebal=.03); [pipa([(x, .74, .06), (x, 1.05, .05), (x, 1.38, .13)], .033, b, ujung=lambda t: 1 - .35 * t) for x in (-.19, -.063, .063, .19)]; pipa([(0, .3, .06), (0, 0, .10), (0, -.9, .13), (0, -1.75, .06)], .055, b, ujung=lambda t: .8 + 1.0 * t ** 3)
    return induk(g.isi, pos, (0, 0, rot), u)
def _sendok_makan(pos, rot=0, u=1):
    b = _besi('#d3d8e0', .2)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * .62 * max(0, 1 - (2 * j - 1) ** 2) ** .5, .30 + .98 * j, .04 + .13 * (((i - .5) * 2) ** 2 * max(0, 1 - (2 * j - 1) ** 2) + (2 * j - 1) ** 2)), 18, 26, b, tebal=.03); pipa([(0, .36, .13), (0, 0, .14), (0, -.9, .14), (0, -1.75, .06)], .055, b, ujung=lambda t: .8 + 1.0 * t ** 3)
    return induk(g.isi, pos, (0, 0, rot), u)
def t8s_sarapan():
    """Sarapan di meja kayu dekat jendela pagi: nasi, telur mata sapi, tempe goreng, dan tumis bayam di piring besar, ikan tongkol goreng di piring kecil, wadah garam, dan segelas air."""
    # piring besar
    X, Y = -2.05, -.55; _kain('#2f8f8a', '#f7f0dd', (7.0, 5.0), (X, Y + .05, .015), .0); _piring(X, Y, .03, 2.45, '#fbfaf6', .13); z = .21; _nasi(X - .56, Y + .80, z, 1.28, 1.18, 3900); _telur((X + .26, Y - .24, z + .33), .96, (.40, .20, .5)); _bayam(X - 1.02, Y - .90, z, .86)
    tp = _bahan_tempe(); [kubus((1.10, .82, .23), (X + 1.40 + a, Y + .12 + b, z + c), tp, .07, (d, e, f), 4) for a, b, c, d, e, f in ((-.10, .95, .20, .05, -.22, .35), (.12, .38, .30, .12, -.24, .12), (.10, -.28, .36, .18, -.20, -.12), (-.18, -.92, .30, .14, -.10, -.42))]
    _garpu((X - 2.95, Y + .15, .04), .0, 1.12); _sendok_makan((X + 2.92, Y + .15, .04), .0, 1.12)
    # piring kecil berisi tongkol
    _piring(3.95, -.55, .02, 1.75, '#f3c86a', .13); _tongkol_goreng((4.05, -.52, .12), .20, 1.14)
    # segelas air dan wadah garam
    _gelas((1.75, 2.45, .02), .62, 1.95, 1.5, _bening('air minum', '#eaf7ff')); gx, gy = 4.15, 2.45; tanpa_bayang(kubus((1.36, 1.12, 1.35), (gx, gy, .70), mat('plastik bening', '#e9f4ff', .1, lapis=.8, alfa=.20), .16, seg=5)); kubus((1.24, 1.0, .86), (gx, gy, .49), mat('garam', '#ffffff', .85, sss=.2, benjol=.9, frek=30, jarak=.03), .12); kubus((1.46, 1.22, .30), (gx, gy, 1.50), mat('tutup wadah', '#e2552f', .35, lapis=.6), .10, seg=5); kubus((.98, .02, .44), (gx, gy - .565, .66), mat('label', '#fffdf5', .6), .008); teks('GARAM', .25, (gx, gy - .580, .66), mat('tulisan label', '#1f5fae', .6), tebal=.004)
    # meja, dinding, jendela
    kubus((40, 13.8, .4), (0, -2.05, -.2), kayu('meja makan', '#d59a5c', '#a86c38', .55, 'X', .38, .35), .05); d = mat('dinding krem', '#f0c987', .95, benjol=.15, frek=20); k = mat('kusen putih', '#fffaf0', .5, lapis=.2); y, x0, x1, z0, z1 = 5.0, -6.6, 3.4, .62, 6.2
    for u, p in (((40, .3, 4), (0, y, z0 - 2)), ((40, .3, 6), (0, y, z1 + 3)), ((14, .3, z1 - z0), (x0 - 7, y, (z0 + z1) / 2)), ((14, .3, z1 - z0), (x1 + 7, y, (z0 + z1) / 2))): kubus(u, p, d, 0)
    for u, p in (((x1 - x0 + .5, .6, .16), ((x0 + x1) / 2, y - .15, z0)), ((.24, .42, 5.6), (x0, y - .05, 3.4)), ((.24, .42, 5.6), (x1, y - .05, 3.4))) + tuple(((.14, .2, 5.6), (x0 + (x1 - x0) * i / 3, y, 3.4)) for i in (1, 2)) + (((x1 - x0, .2, .12), ((x0 + x1) / 2, y, 3.3)),): kubus(u, p, k, .03)
    tr = mat('tirai', '#fff4dc', .9, sss=.35, pijar=.12); [lembar(lambda i, j: (a + (b - a) * i, y - .42 + .11 * sin(i * n * 2 * pi + .5 * sin(j * 3)), 6.0 * j + .10), 90, 6, tr) for a, b, n in ((x0 - .3, x0 + 1.25, 5), (x1 - .75, x1 + .45, 4))]
    langit([(-1, '#f3f6ea'), (0, '#fff3dc'), (.4, '#cfe5f7'), (1, '#8fc0ec')], .8, ([(-1, '#ffe9c4'), (-.385, '#fff0d2'), (-.335, '#d9eefe'), (-.25, '#9fd2fb'), (1, '#8cc6f7')], 1.15)); matahari((.36, -.80, -.62), 3.9, '#ffdca6', 1.2); lampu((-5, -8, 8), 700, 5, '#fff3e0', (-1, 0, 0)); lampu((8, -5, 6), 240, 5, '#dcebff', (1, 0, 0))
    kamera((.55, -9.9, 6.5), (.62, .62, .32), 34.5); return dict(terang=.02)

# ---------- 2. Krakatau ----------
def _pulau(cx, cy, fn, wr, u, nx, ny, m):
    """Pulau dari fungsi ketinggian fn(dx, dy) di atas kotak u = (x0, x1, y0, y1) dari pusatnya."""
    return _medan(lambda i, j: (cx + u[0] + (u[1] - u[0]) * i, cy + u[2] + (u[3] - u[2]) * j, fn(u[0] + (u[1] - u[0]) * i, u[2] + (u[3] - u[2]) * j)), lambda x, y, z: wr(x - cx, y - cy, z), nx, ny, m)
def _perahu():
    """Perahu nelayan kayu menghadap kanan, panjang 10 satuan, garis airnya di z = 0."""
    a, b, c = mat('lambung', '#f4f1e6', .45, lapis=.4), mat('lis lambung', '#d8402e', .45, lapis=.4), mat('bawah lambung', '#2468ad', .45, lapis=.4)
    L = lambda t: 1.15 * max(0, 1 - abs(2 * t - .92) ** 2.6 / (1.08 ** 2.6)) ** .7; S = lambda t: .95 + 1.25 * max(0, t - .62) ** 2 * 6 + .5 * max(0, .2 - t) ** 2 * 10; X = lambda t: -5 + 10 * t
    def f(k0, k1, e=0): return lambda i, j: (X(j) + .25 * max(0, j - .8) * (k0 + (k1 - k0) * abs(2 * i - 1)), (L(j) + e) * (1 if i > .5 else -1) * (abs(2 * i - 1) ** .55 if k0 == 0 else 1) * (k0 * .0 + .55 + .45 * (k0 + (k1 - k0) * abs(2 * i - 1))) if k0 == 0 else 0, -.7 + (S(j) + .7) * (k0 + (k1 - k0) * abs(2 * i - 1)))
    lembar(f(0, 1), 40, 70, a, tebal=.10); [pipa([(X(t) + .25 * max(0, t - .8), s * (L(t) + .03), S(t)) for t in [q / 24 for q in range(25)]], .13, b) for s in (-1, 1)]; [pipa([(X(t), s * (L(t) * .92 + .06), S(t) - .55) for t in [q / 24 for q in range(1, 24)]], .10, c) for s in (-1, 1)]
    lembar(lambda i, j: (X(.06 + .86 * j), (2 * i - 1) * L(.06 + .86 * j) * .93, .62), 6, 40, kayu('geladak', '#c98d52', '#965f33', .5, 'X'))
    kubus((2.6, 1.55, 1.5), (-1.7, 0, 1.35), mat('rumah kemudi', '#fffaf0', .5, lapis=.3), .08); kubus((3.1, 1.95, .16), (-1.6, 0, 2.18), mat('atap kemudi', '#2468ad', .5, lapis=.3), .05); [kubus((.62, .05, .55), (-1.7 + x, -.79, 1.62), mat('kaca kemudi', '#223447', .1, lapis=1), .03) for x in (-.75, 0, .75)]; antara((.9, 0, .6), (.9, 0, 4.4), .07, kayu('tiang', '#c98d52', '#965f33', 1, 'Z')); jala('bendera perahu', [(.95, 0, 4.4), (2.0, 0, 4.4), (2.0, 0, 4.05), (.95, 0, 4.05)], [(0, 1, 2, 3)], mat('merah', '#d8261c', .7), halus=False); jala('bendera perahu', [(.95, 0, 4.05), (2.0, 0, 4.05), (2.0, 0, 3.7), (.95, 0, 3.7)], [(0, 1, 2, 3)], mat('putih', '#ffffff', .7), halus=False)
def t8s_krakatau():
    """Selat Sunda dari laut: Pulau Rakata yang hijau dengan tebing kelabu berlapis di kiri belakang, kerucut hitam Anak Krakatau berasap tipis di kanan depan, dan perahu nelayan. 1 satuan = 100 m."""
    px, py, H0 = -6.6, 45, 8.6; N = Vector((.86, -.51)).normalized()
    def kerucut(dx, dy): s = math.atan2(dy, dx); r = math.hypot(dx, dy); R = 17.5 * (1 + .10 * _de(cos(s) * 1.3, sin(s) * 1.3, 4)); q = min(1, r / R); return (H0 + .3) * (1 - q) ** 1.22 - .3
    def rakata(dx, dy):
        s = math.atan2(dy, dx); r = math.hypot(dx, dy); q = min(1, r / 17.5); g = 1 - abs(_de(cos(s) * 4.2 + 9, sin(s) * 4.2, r * .05)) * 2.6; z = kerucut(dx, dy) - 1.5 * max(0, g) ** 2 * 4 * q * (1 - q) + .28 * _awut(dx * .45, dy * .45, 3, 4) * min(1, r / 3)
        p = dx * N.x + dy * N.y; e = dx * N.y - dy * N.x; t = H0 + .1 - 2.7 * (p - .55 * _awut(e * .22, 1, 2, 4) - .25 * _de(e, z, 0, 1.1)) if p > -2 else 99; return max(-.6, min(z, t))
    batu = [warna(c) for c in ('#8d867e', '#b3a898', '#756f69', '#a3927e', '#8a7f77', '#c2b7a5')]
    def cat(dx, dy, z):
        p = dx * N.x + dy * N.y; k = kerucut(dx, dy) - z; d = min(1, max(0, (k - .15) * 3)) if p > -.35 else 0; hj = _aduk(warna('#3f7a34'), warna('#6fa544'), .5 + .9 * _de(dx, dy, 1, .45)); u = (k + .25 * _de(dx, dy, z, .8)) * 2.6; i = int(math.floor(u)) % 6; bt = _aduk(_aduk(batu[i], batu[(i + 1) % 6], max(0, (u % 1 - .8) * 5)), warna('#5f5a55'), .55 * max(0, _de(dx * 2.2, dy * 2.2, z * .25, 1.3)))
        if z < 1.6: bt = _aduk(bt, hj, max(0, min(1, .9 - z * .6 + .9 * _de(dx, dy, z, 1.2))))
        w = _aduk(hj, bt, d); w = _aduk(w, warna('#d9c79c'), .8 * (z < .13) * (1 - d)); return _aduk(w, warna('#a9cbe6'), .10)
    _pulau(px, py, rakata, cat, (-19, 13, -19, 12), 330, 300, _mw('lereng Rakata', .95, benjol=.5, frek=3, jarak=.12))
    a = _acak(5); T = []
    while len(T) < 24000:
        x, y = a.uniform(-18, 13), a.uniform(-18, 8); z = rakata(x, y); p = x * N.x + y * N.y
        if z < .16 or (p > -.2 and kerucut(x, y) - z > .22 and not (z < 1.5 + .9 * _de(x, y, 2, .7) and a.random() < .75 * (1.25 - z / 1.7))): continue
        T.append((px + x, py + y, z + .03, a.uniform(.07, .165)))
    _gumpal(T, ('#2f6b30', '#4a8a38', '#6aa147', '#3c7a3c', '#28592f', '#86b050'), _mw('hutan', .9), 1, .35, pipih=(1, 1, .85))
    # Anak Krakatau
    ax, ay = 5.7, 28.5
    def anak(dx, dy): s = math.atan2(dy, dx); r = math.hypot(dx, dy * 1.05); R = 6.4 * (1 + .12 * _de(cos(s) * 1.6, sin(s) * 1.6, 7)); q = r / R; z = 3.0 * max(0, 1 - q) ** 1.12 if q > .13 else 3.0 * .87 ** 1.12 - 1.3 * (1 - (q / .13) ** 2); return z + .10 * _awut(dx * 1.3, dy * 1.3, 5, 4) * min(1, q * 3) - .16 * max(0, 1 - abs(_de(cos(s) * 7, sin(s) * 7, 1)) * 5) * q * (1 - q) * 4 * min(1, max(0, (1.06 - q) * 8)) + (.10 if q < 1 else .10 - 1.6 * min(1, (q - 1) * 7))
    def abu(dx, dy, z): k = _aduk(warna('#3d3837'), warna('#5d5553'), .5 + .8 * _awut(dx * .8, dy * .8, z, 3)); k = _aduk(k, warna('#8a5a48'), max(0, min(.6, (z - 2.0) * .8 + .4 * _de(dx, dy, z, 1.5)))); return _aduk(k, warna('#3a3433'), max(0, .5 - z) * 1.2)
    _pulau(ax, ay, anak, abu, (-8.5, 8.5, -8, 7), 240, 210, _mw('abu Anak Krakatau', .95, benjol=.7, frek=5, jarak=.10)); _gumpal([(ax + 6.2 * q * cos(s), ay - abs(5.6 * q * sin(s)), .08, r) for s, q, r in [(a.uniform(0, 6.3), a.uniform(.86, 1.06), a.uniform(.05, .17)) for _ in range(420)]], ('#2f2b2b', '#4a4443', '#5c5452'), _mw('bongkah lava', .9), 1)
    for x, z, l, t, k, b, q in ((.15, 3.3, 1.5, 2.6, .9, 1, .25), (.95, 4.7, 2.5, 3.6, .85, 4, .6), (2.5, 6.2, 3.8, 5.2, .7, 7, .95), (5.0, 7.5, 5.2, 6.4, .5, 11, 1.15)): _awan(ax + x, ay + .2, z, l * 1.35, t * 1.3, b, k, '#c9c4c4').rotation_euler = (0, q, 0)
    # laut: biru tua di tengah, toska di dekat pantai, putih di garis ombaknya
    lt, tk = warna('#0f5a94'), warna('#23a3b4')
    def air(x, y, z):
        d1 = math.hypot(x - ax, (y - ay) * 1.05) / 6.4 - 1 - .12 * _de(math.cos(math.atan2(y - ay, x - ax)) * 1.6, math.sin(math.atan2(y - ay, x - ax)) * 1.6, 7); w = _aduk(lt, warna('#1a74b0'), .5 + .8 * _de(x, y, 0, .22)); w = _aduk(w, tk, .75 * max(0, 1 - d1 / .30)) if d1 > -.1 else w
        if -20 < x - px < 14 and -20 < y - py < 0: h = min(1, max(0, (math.hypot(x - px, y - py) / 17.5 - 1) / .12)); w = _aduk(w, tk, .5 * (1 - h) * (math.hypot(x - px, y - py) > 12))
        return _aduk(w, warna('#7fb9dc'), max(0, min(.55, (y - 40) / 260)))
    _medan(lambda i, j: ((i - .5) * (4 + 500 * j ** 2.4), .55 + 420 * j ** 3.2, .010 * _awut((i - .5) * (4 + 500 * j ** 2.4) * 2.2, (.55 + 420 * j ** 3.2) * 3.4, 1, 4) * max(.0, 1 - j * 1.6)), air, 420, 420, _mw('laut selat', .13, .5, benjol=.55, frek=9, jarak=.022, ior=1.33))
    with Kumpul() as g: _perahu()
    induk(g.isi, (-.62, 2.95, .004), (0, 0, .16), .0265); _gumpal([(-.62 - .135 - .30 * q * a.random(), 2.95 - .02 - .05 * q + a.uniform(-.018, .018) * (1 + 2 * q), .006, a.uniform(.002, .0065)) for q in [a.random() for _ in range(260)]], ('#ffffff', '#e4f4f8'), _mw('buih', .8), 1, pipih=(1.4, 1, .35))
    for x, y, z, l, t, b, k in ((-46, 190, 50, 92, 30, 2, .95), (38, 200, 57, 110, 30, 5, .95), (92, 190, 26, 60, 15, 9, .8), (-96, 200, 22, 60, 14, 12, .7), (4, 210, 22, 70, 12, 15, .65)): _awan(x, y, z, l, t, b, k)
    langit([(-1, '#6f93a8'), (0, '#eaf6ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .85, ([(-1, '#cfe8ff'), (0, '#d6ecfb'), (.06, '#a9d7f8'), (.16, '#6cb1f0'), (.32, '#3f8fe2'), (1, '#2f7fd6')], 1.05)); matahari((-.42, .62, -.62), 4.0, '#ffe9c8', 1.2); kamera((0, 0, .42), (0, 10, 1.02), 40); return dict(terang=.05)

# ---------- 3. pot ----------
def _tanah_bulat(x, y, z, r, tinggi, wr, m, n=90, kasar=.05, b=1):
    """Permukaan tanah bundar (isi pot): sedikit cembung dan bergumpal. wr(dx, dy) = warna linearnya."""
    f = lambda i, j: (r * j * cos(2 * pi * i), r * j * sin(2 * pi * i), tinggi * (1 - j ** 2.4) + kasar * _awut(r * j * cos(2 * pi * i) * 2.6 / r, r * j * sin(2 * pi * i) * 2.6 / r, b, 4) * (1 - .6 * j ** 4))
    o = _medan(lambda i, j: tuple(a + b_ for a, b_ in zip(f(i, j), (x, y, z))), lambda a, b_, c: wr(a - x, b_ - y), n, n // 2, m); return o
def _lidah_mertua(x, y, z, n=11, t=1.6, b=1):
    a = _acak(b); D = []
    for i in range(n): k = a.uniform(0, 6.3); q = a.uniform(0, .16); D.append(((x + q * cos(k), y + q * sin(k), z), (cos(k) * .16, sin(k) * .16, 1), (cos(k), sin(k), 0), t * a.uniform(.6, 1), .19, a.uniform(-.2, .25), .25, '#3f7a4a', '#7fb06a'))
    _daunan(D, _mw('lidah mertua', .4, .4), 8, lambda t: min(1, 5 * (1 - t) ** .8) * (.75 + .25 * sin(pi * t)))
def _pot(x, y, r, h, w='#c4643a', z=0, polos=False):
    """Pot tanah liat berbibir tebal; mulutnya di z + h, jari-jari dalamnya 0,88 r."""
    m = _keramik(w) if polos else mat('tanah liat ' + w, w, .82, benjol=.25, frek=9, jarak=.02, ragam=.35, gelap=campur(w, '#7a3a20', .4), frek2=2.2); bubut([(0, 0), (.60 * r, 0), (.63 * r, .04 * h), (.86 * r, .76 * h), (.88 * r, .77 * h), (.97 * r, .77 * h), (1.0 * r, .80 * h), (1.0 * r, .97 * h), (.97 * r, h), (.91 * r, h), (.88 * r, .97 * h), (.86 * r, .80 * h), (0, .80 * h)], m, (x, y, z), seg=96, sudut=50); return m
def t8s_pot():
    """Teras rumah: anak menuang segelas besar air ke pot tanah liat yang penuh tanah kering. Airnya hilang di permukaan tanah, hanya meninggalkan bercak basah."""
    px, py, R, T = 1.02, 0, 1.42, 1.78; _pot(px, py, R, T, '#c9653a'); bubut([(0, 0), (1.12, 0), (1.22, .10), (1.18, .14), (1.08, .06), (0, .06)], mat('tatakan', '#b4552f', .8), (px, py, .0)); kr, bs = _jenjang_w([(0, '#8a6847'), (.5, '#a98560'), (1, '#c4a27a')]), warna('#4a3020')
    bx, by = -.30, -.12; basah = lambda dx, dy: 1 - halus(.24, .46, math.hypot((dx - bx) * .95, (dy - by) * 1.1) + .16 * _awut(dx * 2.2, dy * 2.2, 4, 3))
    ms = _mw('tanah kering', .95, benjol=.9, frek=11, jarak=.05, bintik=.45, frek2=9); _tanah_bulat(px, py, T - .10, R * .885, .10, lambda dx, dy: _aduk(kr(.5 + .7 * _awut(dx * 1.6, dy * 1.6, 2, 4)), bs, .92 * basah(dx, dy)), ms, 150, .06)
    a = _acak(8); P = [[], []]
    for _ in range(3000): s, q = a.uniform(0, 6.3), a.random() ** .5 * .945; dx, dy = R * .87 * q * cos(s), R * .87 * q * sin(s); P[basah(dx, dy) > .5].append((px + dx, py + dy, T - .10 + .10 * (1 - q ** 2.4) + .01, a.uniform(.008, .022) * (1 + 1.6 * (a.random() < .08))))
    _gumpal(P[0], ('#9c7853', '#b9966e', '#a9855d', '#8d6b49'), ms, 2, 1.0); _gumpal(P[1], ('#4d3221', '#3d2618', '#5b3d29'), ms, 2, 1.0)
    # anak dan gelas besarnya
    s = 1.24; X = -1.52; p = dict(BERDIRI, leher=(.32, 1.72), siku=[(.95, 1.20), (.95, 1.20)], tangan=[(1.86, 1.50), (1.86, 1.50)], lutut=[(.28, -1.12), (-.22, -1.12)], kaki=[(.22, -2.3), (-.42, -2.26)], tunduk=.18); _orang(X, py, p, '#f2b233', '#2f5d8c', 0, s, kulit='#b97d54', kuncir=True, rambut='#1f1612'); H = _di(X, py, p, 0, s)
    c = H(1.92, 0, 1.50); q = rad(104); r, h = .30, .98; M = Euler((0, q, 0)).to_matrix(); A = c - M @ Vector((0, 0, h * .42)); tanpa_bayang(wadah(r, h, .022, kaca('kaca gelas besar', '#fbfdff', 0, 1.48), tuple(A), dasar=.05, bulat=.06, rot=(0, q, 0)))
    L = A + M @ Vector((r - .03, 0, h)); air = mat('air dituang', '#c3e8fb', .04, tembus=.80, ior=1.33, lapis=.6); tanpa_bayang(_cairan_miring(r - .03, h - .02, q, A + M @ Vector((0, 0, .055)), air, L.z + .10))
    ax, az = px + bx, T + .0; n = 16; J = []
    for i in range(n + 1): t = i / n; J.append((L.x - .04 + (ax - L.x + .04) * t, py + (by - 0) * t * .9, L.z + .03 + (az - L.z - .03) * t ** 2))
    tanpa_bayang(pipa(J, .075, air, ujung=lambda t: 1.0 - .38 * t)); tanpa_bayang(bola(.085, J[0], air, (1.1, 1.3, .7), 20))
    # teras: lantai tegel, dinding, jendela, tanaman pot di latar
    tg = [mat('tegel%d' % i, w, .35, lapis=.35) for i, w in enumerate(('#ead9b8', '#e2cda6', '#efe1c4'))]; a = _acak(4); [kubus((1.36, 1.36, .1), (-9.8 + 1.4 * i, -5.6 + 1.4 * j, -.05), tg[a.randrange(3)], .02) for i in range(15) for j in range(7)]; kubus((60, 30, .1), (0, 0, -.075), mat('nat', '#b79d78', .9), 0)
    yb = 3.35; kubus((13.2, .3, 9), (-2.6, yb + .15, 4.5), mat('dinding teras', '#3f938c', .92, benjol=.2, frek=14, ragam=.18, gelap='#377f79', frek2=.8), .02); kubus((13.2, .1, .42), (-2.6, yb - .04, .21), mat('plin', '#f3e6c8', .6), .02)
    jx, jz = -3.7, 2.75; ks = mat('kusen teras', '#fff6e4', .5, lapis=.2); dn = mat('jalusi', '#f6e7c9', .55); [kubus(u, q_, ks, .03) for u, q_ in (((2.5, .16, .14), (jx, yb - .08, jz + 1.15)), ((2.7, .30, .12), (jx, yb - .12, jz - 1.15)), ((.14, .16, 2.3), (jx - 1.2, yb - .08, jz)), ((.14, .16, 2.3), (jx + 1.2, yb - .08, jz)), ((.12, .16, 2.3), (jx, yb - .08, jz)))]; kubus((2.4, .04, 2.3), (jx, yb - .01, jz), mat('gelap jendela', '#24544f', .8), 0); [kubus((1.06, .05, .13), (jx + e * .6, yb - .09, jz - 1.0 + .165 * i), dn, .015, (.6, 0, 0)) for i in range(13) for e in (-1, 1)]
    for x, y, r_, h_, w, t, b in ((3.55, 2.45, .55, .82, '#f0e2c6', 1.8, 2), (-6.1, 2.4, .55, .85, '#c9653a', 1.7, 9)): _pot(x, y, r_, h_, w); _tanah_bulat(x, y, h_ * .9, r_ * .87, .03, lambda dx, dy: warna('#5a3f2a'), ms, 30, .02); _lidah_mertua(x, y, h_ * .9, 12, t, b)
    # sisi kanan terbuka ke kebun
    kubus((.42, .42, 9), (4.35, yb - .05, 4.5), mat('tiang teras', '#fbf1dc', .7), .04); kubus((60, 40, .2), (30, 24, -.35), mat('halaman', '#7fb356', .95, ragam=.4, gelap='#649a45', frek=1), 0); [pohon(x, y, -.3, s_, w) for x, y, s_, w in ((7.6, 9.5, 1.7, '#5f9a4a'), (11.5, 13, 2.2, '#4f8a42'), (15.5, 11, 1.9, '#6aa651'))]; [bola(r_, (x, 7.2, .2), mat('semak', '#5a9a46', .9, benjol=.8, frek=4, jarak=.12, ragam=.5), (1.3, 1, .9), 32, goyang=.2) for x, r_ in ((5.6, .8), (7.4, .95), (9.4, .85), (11.4, 1.0))]
    langit([(-1, '#cdbb9a'), (0, '#fff0d8'), (.3, '#c4e2f7'), (1, '#7db8ec')], .85, ([(-1, '#cfe8ff'), (0, '#dff1fd'), (.2, '#9bd0f7'), (1, '#4a94de')], 1.05)); matahari((.55, .62, -.62), 3.0, '#ffe6bd', 2.5); lampu((-5, -7, 8), 420, 5, '#fff3e0', (0, 0, 1)); kamera((.35, -8.8, 5.15), (.14, 0, 1.60), 42); return dict(terang=.02)

# ---------- 4. galian ----------
def _cabai(x, y, z, H=1.0, sehat=False, b=1, D=None, buah=0):
    """Tanaman cabai setinggi H. Tidak sehat: kurus, daunnya sedikit, kuning pucat, dan terkulai. Daunnya ditambahkan ke daftar D untuk _daunan."""
    a = _acak(b); hj = ('#2f7a33', '#3f8f3c', '#54a046') if sehat else ('#c2c94c', '#d3cf62', '#a9b646'); bt = mat('batang cabai', '#5f8a3f' if sehat else '#a9a55c', .7); L0 = H * (.13 if sehat else .15); n0 = 3 if sehat else 2
    def daun(p, d, k):
        for _ in range(k): q = a.uniform(0, 6.3); w = a.choice(hj); D.append((p, (cos(q), sin(q), a.uniform(-.1, .7)), (0, 0, 1), L0 * a.uniform(1.3, 2.1) * (1.25 if sehat else 1), L0 * a.uniform(.50, .75), a.uniform(.4, 1.0) if sehat else a.uniform(1.0, 2.0), .35, w, campur(w, '#ece27e' if not sehat else '#9fd06a', .35)))
    def cabang(p, d, L, r, n):
        q = p + d * L; antara(tuple(p), tuple(q), r, bt, r * .75, seg=10); daun(p + d * L * .6, d, 2 if sehat else 1)
        if n == 0: daun(q, d, 5 if sehat else 3); return
        k = a.uniform(0, 6.3)
        for i in range(2 if n < n0 or not sehat else 3): e = k + 2 * pi * i / (2 if n < n0 or not sehat else 3); cabang(q, Vector((cos(e) * .62, sin(e) * .62, .85)).normalized(), L * .74, r * .72, n - 1)
    cabang(Vector((x, y, z - .05)), Vector((a.uniform(-.06, .06), a.uniform(-.06, .06), 1)).normalized(), H * .36, .030 * H ** .5, n0)
    for i in range(buah): k = a.uniform(0, 6.3); c = Vector((x + .22 * H * cos(k), y + .22 * H * sin(k) - .08, z + H * a.uniform(.45, .7))); pipa([c, c + Vector((.01, 0, -.10 * H)), c + Vector((.05 * H, 0, -.26 * H))], .045 * H ** .5, mat('cabai', '#d8281c' if sehat else '#9fae4a', .25, lapis=.7), ujung=lambda t: 1.05 - .85 * t ** 1.5)
def _cangkul(p, q, arah=0):
    """Cangkul: gagang dari p (ujung pegangan) ke q (kepala); daunnya menancap ke bawah di q."""
    antara(p, q, .055, kayu('gagang cangkul', '#d09a5c', '#9a6a38', 1, 'Z')); b = _besi('#7d838e', .42)
    with Kumpul() as g: kubus((.72, .05, .82), (0, 0, -.36), b, .02); kubus((.20, .20, .16), (0, 0, .05), b, .04)
    return induk(g.isi, q, (.30, 0, arah))
def _sekop_tancap(p, q, w='#d8402e'):
    """Sekop bergagang T, daunnya menancap di tanah pada q."""
    k = kayu('gagang sekop kebun', '#d09a5c', '#9a6a38', 1, 'Z'); p, q = Vector(p), Vector(q); d = (q - p).normalized(); antara(tuple(p), tuple(q), .05, k); antara(tuple(p - Vector((.2, 0, 0))), tuple(p + Vector((.2, 0, 0))), .055, mat('pegangan sekop', w, .5))
    with Kumpul() as g: lembar(lambda i, j: ((i - .5) * .62 * (1 - .75 * max(0, j - .55) ** 2 * 4), .07 * ((i - .5) * 2) ** 2, .80 * j), 14, 14, _besi('#7d838e', .4), tebal=.03)
    return induk(g.isi, tuple(q - d * .10), d.to_track_quat('Z', 'Y').to_euler(), 1)
MERAH = ('#a8522f', '#bd6238', '#c97346', '#964626', '#b45a34')
def t8s_galian():
    """Kebun belakang rumah: kolam yang baru digali dindingnya gelap di atas dan merah di bawah. Tanah merah galiannya dihamparkan di depan, dan cabai di atasnya kerdil dan pucat."""
    kx0, kx1, ky0, ky1, kd = .5, 7.3, 2.0, 7.4, 3.0; rp, r2 = warna('#7aa84a'), warna('#5f9140'); mr = [warna(c) for c in MERAH]
    # tanah berumput di sekeliling galian
    mt = _mw('tanah berumput', .95, benjol=.5, frek=6, jarak=.05); hj = lambda x, y, z: _aduk(rp, r2, .5 + .8 * _awut(x * .35, y * .35, 1, 3)); ht = lambda x, y: .06 * _de(x, y, 0, .5)
    for x0, x1, y0, y1 in ((-30, 34, -14, ky0), (-30, 34, ky1, 46), (-30, kx0, ky0, ky1), (kx1, 34, ky0, ky1)): nx, ny = max(6, int((x1 - x0) * 2.2)), max(6, int((y1 - y0) * 2.2)); _medan(lambda i, j: (x0 + (x1 - x0) * i, y0 + (y1 - y0) * j, ht(x0 + (x1 - x0) * i, y0 + (y1 - y0) * j)), hj, nx, ny, mt)
    # dinding galian: humus gelap di atas, berangsur merah ke bawah
    lp = _jenjang_w([(0, '#4f3828'), (.42, '#5c412d'), (.66, '#7d4c30'), (1.0, '#ad5630'), (1.6, '#bf6236'), (2.3, '#c56a3a'), (3.2, '#b9683c')]); md = _mw('dinding galian', .95, benjol=.9, frek=5, jarak=.09, bintik=.35, frek2=5)
    def cat(x, y, z): d = -z + .16 * _awut(x * .7, y * .7, 2, 3); return _aduk(lp(d), warna('#d58a55'), .55 * max(0, _awut(x * 1.6, y * 1.6, z * 1.6, 3) - .1) * (d > .8))
    kasar = lambda a_, b_, c_: .10 * _awut(a_ * .9, b_ * .9, c_ * .9, 4)
    _medan(lambda i, j: ((x := kx0 - .2 + (kx1 - kx0 + .4) * i), ky1 + kasar(x, 9, -kd * j) * min(1, j * 5), -kd * j + ht(x, ky1) * (1 - j)), cat, 150, 80, md); [_medan(lambda i, j: (X + kasar(X, (y := ky0 - .2 + (ky1 - ky0 + .4) * i), -kd * j) * min(1, j * 5), y, -kd * j + ht(X, y) * (1 - j)), cat, 110, 80, md) for X in (kx0, kx1)]; _medan(lambda i, j: ((x := kx0 - .2 + (kx1 - kx0 + .4) * i), (y := ky0 - .2 + (ky1 - ky0 + .4) * j), -kd + .12 + .12 * _awut(x, y, 3, 3)), cat, 60, 50, md)
    a = _acak(6); _gumpal([(x, ky1 - .02, z, a.uniform(.04, .13)) for x, z in [(a.uniform(kx0, kx1), -a.uniform(1.0, 2.9)) for _ in range(70)]], ('#d9a06a', '#c98a5a', '#9c8a78'), md, 2, pipih=(1.2, .6, .8)); ak = mat('akar halus', '#c9ad80', .8); [pipa([(x, ky1 - .03, -.03), (x + a.uniform(-.1, .1), ky1 - .10, -t * .5), (x + a.uniform(-.25, .25), ky1 - .06, -t)], .014, ak, sisi=2, ujung=lambda q: 1.1 - q) for x, t in [(a.uniform(kx0 + .1, kx1 - .1), a.uniform(.35, .95)) for _ in range(46)]]
    # hamparan tanah merah menggumpal di depan
    def tebal(x, y): e = min(x + 7.6, 7.6 - x, y + 7.0, .95 - y) + .55 * _awut(x * .55, y * .55, 7, 3); return .30 * halus(0, .7, e) + .10 * _awut(x * 1.3, y * 1.3, 4, 4) * halus(0, 1, e) + .10 * sin(y * 3.6 + .4 * _de(x, 0, 0, .4)) * halus(.3, 1.2, e) - .10
    mm = _mw('tanah merah', .95, benjol=.9, frek=8, jarak=.06, bintik=.3, frek2=7); _medan(lambda i, j: ((x := -8.4 + 16.6 * i), (y := -7.4 + 10 * j), tebal(x, y)), lambda x, y, z: _aduk(mr[0], mr[2], .5 + .9 * _awut(x * .8, y * .8, 5, 4)), 330, 200, mm)
    G = [(x, y, tebal(x, y) + r * .25, r) for x, y, r in [(a.uniform(-7.5, 7.5), a.uniform(-6.6, 1.0), a.uniform(.018, .060) * (1 + 1.4 * (a.random() < .10))) for _ in range(6500)] if tebal(x, y) > .08]; _gumpal(G, MERAH, mm, 2, .8)
    # sebaris cabai kerdil dengan ajir bambu
    D, DM = [], _mw('daun cabai', .5, .25, .08); aj = kayu('ajir', '#dcc07a', '#b99a55', 1, 'Z')
    for i in range(6): x = -3.68 + 1.55 * i; y = -3.15 + .10 * a.uniform(-1, 1); z = tebal(x, y); _cabai(x, y, z, a.uniform(1.0, 1.22), False, 20 + i, D, 1 if i in (2, 4) else 0); antara((x + .22, y + .12, z - .1), (x + .22 + a.uniform(-.05, .05), y + .14, z + 2.0), .036, aj, seg=12)
    _daunan(D, DM)
    # cangkul, sekop, dan sisa gundukan di tepi galian
    _gumpal([(-1.35 + 1.15 * q * cos(s), 3.2 + .95 * q * sin(s), .05 + .85 * (1 - q) ** .9 + a.uniform(-.05, .05), a.uniform(.09, .24)) for q, s in [(a.random() ** .55, a.uniform(0, 6.3)) for _ in range(520)]], MERAH, mm, 2, .7); bubut([(0, .82), (.35, .66), (.8, .25), (1.2, 0)], mat('isi gundukan', '#a8522f', .95), (-1.35, 3.2, 0)); _sekop_tancap((-1.75, 2.6, 2.45), (-1.42, 2.95, .66)); _cangkul((-.55, 1.35, 2.15), (.02, 1.72, .33), .5)
    # tangga bambu di dalam galian
    bb = kayu('bambu tangga', '#d9bd72', '#b3924c', 1, 'Z'); A, B = Vector((5.6, 6.1, -kd + .1)), Vector((5.8, 7.25, .85)); [antara(tuple(A + Vector((e, 0, 0))), tuple(B + Vector((e, 0, 0))), .06, bb) for e in (-.32, .32)]; [antara(tuple(A.lerp(B, t) - Vector((.36, 0, 0))), tuple(A.lerp(B, t) + Vector((.36, 0, 0))), .045, bb) for t in (.14, .30, .46, .62, .78, .92)]
    # rumah, pagar, pohon, rumput
    with Kumpul() as g: rumah(0, 0, 0, 6.4, 4.4, 3.1, '#fbeac8', '#c9583a')
    induk(g.isi, (-7.6, 12.5, 0), (0, 0, .22)); [pohon(x, y, 0, s, w) for x, y, s, w in ((-.6, 16.5, 1.9, '#5f9a4a'), (4.2, 17.5, 2.1, '#4f8a42'), (9.6, 16, 2.0, '#6aa651'), (-15, 18, 2.4, '#5f9a4a'), (15, 18, 2.4, '#4f8a42'))]; pg = kayu('pagar', '#e6d3a8', '#c4a870', 1, 'Z'); [kubus((.34, .06, 1.35), (-3.4 + .5 * i, 13.2, .68), pg, .02) for i in range(48)]; [kubus((24.5, .08, .12), (8.4, 13.25, z), pg, .02) for z in (.4, 1.0)]
    boleh = lambda x, y: None if (kx0 - .1 < x < kx1 + .1 and ky0 - .1 < y < ky1 + .1) or tebal(x, y) > -.02 or math.hypot(x + 1.35, y - 3.2) < 1.1 else ht(x, y)
    mr_ = _mw('rumput', .65, sss=.05); _rumput((-9, 10, -4.5, 2.0), 9000, ('#7db24a', '#94c25a', '#5f9a3f', '#a9c766'), (.14, .34), .022, boleh, 5, m=mr_); _rumput((-14, 15, 1.4, 13.5), 19000, ('#7db24a', '#94c25a', '#5f9a3f', '#a9c766'), (.16, .36), .028, boleh, 6, m=mr_)
    _cerah((.45, .60, -.72), 3.4); lampu((-7, -10, 9), 500, 6, '#fff0d8', (0, 0, 0)); p = dict(BERDIRI, leher=(.16, 1.74), siku=[(-.38, 1.02), (.62, 1.05)], tangan=[(.10, .28), (.62, 1.98)], lutut=[(.10, -1.15), (-.06, -1.15)], kaki=[(.12, -2.3), (-.16, -2.3)], tunduk=.24); _orang(-4.35, -.25, p, '#3a76c4', '#5b4632', -.62, 1.12, tebal(-4.35, -.25) - .03, kulit='#a86f48')
    kamera((-.25, -9.7, 4.75), (.12, 1.2, .72), 30); return dict(terang=.05)

# ---------- 5. lapangan ----------
def _gawang(pos, rot, l=5.4, t=2.5, d=1.5):
    """Gawang putih berjaring; mulutnya menghadap ke -y sebelum diputar."""
    p, j = mat('tiang gawang', '#ffffff', .35, lapis=.4), mat('jaring', '#f4f6f8', .8)
    with Kumpul() as g:
        for s in (-1, 1): antara((s * l / 2, 0, -.1), (s * l / 2, 0, t), .085, p); antara((s * l / 2, d, -.1), (s * l / 2, d * .45, t), .05, p); antara((s * l / 2, 0, t), (s * l / 2, d * .45, t), .05, p)
        antara((-l / 2 - .06, 0, t), (l / 2 + .06, 0, t), .085, p); antara((-l / 2, d * .45, t), (l / 2, d * .45, t), .045, p); antara((-l / 2, d, .04), (l / 2, d, .04), .045, p); b = lambda q: d * (1 - .55 * q)
        [antara((x, d, .03), (x, d * .45, t), .011, j, seg=6) for x in [-l / 2 + l * i / 22 for i in range(1, 22)]]; [antara((-l / 2, b(q), t * q), (l / 2, b(q), t * q), .011, j, seg=6) for q in [i / 10 for i in range(1, 10)]]; [antara((s * l / 2, 0, t * q), (s * l / 2, b(q), t * q), .011, j, seg=6) for s in (-1, 1) for q in [i / 10 for i in range(1, 10)]]
    return induk(g.isi, pos, (0, 0, rot))
def _sekolah(x, y, n=5, dinding='#fbeecb', bawah='#4f9a8f', atap='#cf5b3a'):
    """Gedung sekolah satu lantai: n kelas berderet, serambi bertiang di depan, dan atap genting. Lebar tiap kelas 5 satuan."""
    L = 5 * n; w, w2, k, kc, pt = mat('tembok sekolah', dinding, .9, benjol=.12, frek=14), mat('tembok bawah', bawah, .8), mat('kusen sekolah', '#fffaf0', .5), mat('kaca sekolah', '#7fb4cf', .1, lapis=.8), kayu('pintu sekolah', '#9a6238', '#6d4224', arah='Z'); g = mat('genting', atap, .75, ragam=.45, frek2=3)
    kubus((L, 4, 3.4), (x, y + 2, 1.9), w, .03); kubus((L + .04, 4.04, 1.1), (x, y + 2, .75), w2, .02); kubus((L + 1.2, 6.4, .25), (x, y + 1.1, .12), mat('lantai serambi', '#e6dcc6', .7), .04)
    for i in range(n):
        c = x - L / 2 + 5 * i; kubus((1.25, .1, 2.45), (c + .95, y - .03, 1.45), pt, .02); kubus((1.45, .08, 2.6), (c + .95, y - .005, 1.5), k, .02)
        for dx in (2.55, 4.05): kubus((1.3, .1, 1.25), (c + dx, y - .02, 2.2), k, .02); kubus((1.1, .1, 1.05), (c + dx, y - .05, 2.2), kc, .01); kubus((.06, .1, 1.05), (c + dx, y - .08, 2.2), k, .01)
    [kubus((.24, .24, 3.3), (x - L / 2 + .3 + (L - .6) * i / (2 * n), y - 1.9, 1.8), k, .03) for i in range(2 * n + 1)]; m = 12
    for s in (-1, 1): [kubus((L + 1.6, .52, .12), (x, y + 1.1 + s * 3.7 * (1 - q), 3.5 + 2.1 * q), g, .04, rot=(-s * .52, 0, 0)) for q in [(i + .5) / m for i in range(m)]]
    kubus((L + 1.6, .4, .22), (x, y + 1.1, 5.68), g, .08); [jala('ujung atap', [(x + s * (L / 2 + .5), y - 2.2, 3.55), (x + s * (L / 2 + .5), y + 4.4, 3.55), (x + s * (L / 2 + .5), y + 1.1, 5.55)], [(0, 1, 2)], w, halus=False) for s in (-1, 1)]
def _bendera(x, y, t=6.5):
    antara((x, y, 0), (x, y, t), .055, mat('tiang bendera', '#eceff4', .35, logam=.5)); bola(.1, (x, y, t + .05), mat('kepala tiang', '#e0b23a', .3, logam=.8))
    for w, a in (('#d8261c', 0), ('#ffffff', -.62)): lembar(lambda i, j: (x + .06 + 1.85 * i, y + .16 * sin(i * 7) * i, t - .12 + a - .62 * j - .10 * i * i), 24, 6, mat('bendera ' + w, w, .75))
def _bongkah_semak(titik, w=('#4f8f3f', '#6aa64c', '#5b9a45', '#3f7d38')): return _gumpal(titik, w, _mw('semak', .9, benjol=.7, frek=6, jarak=.08), 3, .5, 2.2, (1.1, 1, .85))
def t8s_lapangan():
    """Lapangan sekolah setelah hujan: lapangan tanah masih tergenang dan memantulkan langit serta gawang, sedangkan bak pasir lompat jauh di kanan depan sudah kering."""
    a = _acak(3); cek = lambda x, y: 1 - halus(.66, 1.12, math.hypot((x + 4.3) / 5.4, (y - 1.2) / 3.3) + .30 * _awut(x * .33, y * .42, 3, 3)); tg = lambda x, y: .018 + .035 * _awut(x * .5, y * .5, 1, 4) + .012 * _awut(x * 3, y * 3, 2, 3) - .15 * cek(x, y) - .10 * (1 - halus(.4, 1.0, math.hypot((x + 9.5) / 2.4, (y + 3.4) / .8) + .3 * _awut(x * .5, y * .5, 8, 3))) - .25 * (1.8 < x < 5.1 and -3.2 < y < 2.55)
    T = [warna(c) for c in ('#96693f', '#a97a4c', '#5e4029')]; warna_tanah = lambda x, y, z: _aduk(_aduk(T[0], T[1], .5 + .9 * _awut(x * .6, y * .6, 5, 4)), T[2], max(0, min(1, (.012 - z) * 16)) * (z > -.24))
    _medan(lambda i, j: ((x := -24 + 27 * i), (y := -11 + 31 * j), tg(x, y)), warna_tanah, 330, 380, _mw('tanah lapangan', .85, benjol=.6, frek=9, jarak=.035, bintik=.25, frek2=9)); _medan(lambda i, j: ((x := 3 + 27 * i), (y := -11 + 31 * j), tg(x, y)), warna_tanah, 150, 170, _mw('tanah lapangan', .85, benjol=.6, frek=9, jarak=.035, bintik=.25, frek2=9))
    kubus((60, 40, .02), (-12, 2, -.062), mat('genangan', '#a9bccb', .025, logam=.82, benjol=.05, frek=1.6, jarak=.02), 0)
    kubus((200, 120, .2), (0, 78, -.12), mat('rumput jauh', '#83b659', .95, ragam=.4, gelap='#6a9f48', frek=1), 0)
    # bak pasir, lintasan, papan tolakan
    x0, x1, y0, y1 = 1.75, 5.15, -3.25, 2.6; bt = mat('tepi bak', '#f3ead6', .8, benjol=.2, frek=12); [kubus(u, p, bt, .05) for u, p in (((x1 - x0 + .52, .26, .30), ((x0 + x1) / 2, y0 - .13, .05)), ((x1 - x0 + .52, .26, .30), ((x0 + x1) / 2, y1 + .13, .05)), ((.26, y1 - y0, .30), (x0 - .13, (y0 + y1) / 2, .05)), ((.26, y1 - y0, .30), (x1 + .13, (y0 + y1) / 2, .05)))]
    jj = [(3.10, -1.05, .10), (3.62, -.95, -.05)] + [(a.uniform(x0 + .35, x1 - .35), a.uniform(y0 + .3, y1 - .3), a.uniform(-1.4, 1.4)) for _ in range(26)]
    def jejak(x, y):   # bekas telapak kaki dan bekas duduk pelompat
        q = 0
        for u, v, r in jj:
            dx, dy = x - u, y - v
            if abs(dx) < .5 and abs(dy) < .5: c, d = dx * cos(r) + dy * sin(r), dy * cos(r) - dx * sin(r); q = max(q, math.exp(-((c / .12) ** 2 + (d / .24) ** 2) ** 2))
        return max(q, 1.15 * math.exp(-(((x - 3.36) / .50) ** 2 + ((y + .02) / .55) ** 2) ** 1.8))
    ps = lambda x, y: .10 + .085 * _awut(x * .9, y * .9, 4, 4) + .02 * _awut(x * 5, y * 5, 6, 2) - .075 * jejak(x, y) + .055 * math.exp(-((math.hypot((x - 3.36) / .74, (y + .02) / .80) - 1) / .20) ** 2)
    P = [warna(c) for c in ('#ffe0a0', '#f6d28c', '#d9ab63')]; _medan(lambda i, j: ((x := x0 + (x1 - x0) * i), (y := y0 + (y1 - y0) * j), ps(x, y)), lambda x, y, z: _aduk(_aduk(P[0], P[1], .5 + .9 * _awut(x * 1.1, y * 1.1, 6, 3)), P[2], .55 * jejak(x, y)), 300, 420, _mw('pasir', .95, benjol=.6, frek=45, jarak=.014, bintik=.18, frek2=55))
    lt = mat('lintasan', '#c25a41', .85, benjol=.3, frek=40, jarak=.01, ragam=.2); xl = 3.45; kubus((1.9, 17.5, .10), (xl, 11.5, .02), lt, .02); g = mat('garis lintasan', '#fffaf0', .7); [kubus((.09, 17.5, .104), (xl + s * .84, 11.5, .023), g, 0) for s in (-1, 1)]; kubus((1.6, .34, .104), (xl, 3.65, .026), g, .01)
    # gawang, bola, dan murid
    _gawang((-5.6, 5.3, 0), .10, 6.2, 2.7); s = 1.18; X, Y = .55, -.15; p = dict(BERDIRI, leher=(.05, 1.75), siku=[(.42, .85), (.42, .85)], tangan=[(1.06, .72), (1.06, .72)], tunduk=.16); _orang(X, Y, p, '#e8482f', '#2a3f66', pi * .93, s, 0, kulit='#a86f48'); H = _di(X, Y, p, pi * .93, s); bola_kaki(.30, tuple(H(1.12, 0, .76)), .6)
    # sekolah, tiang bendera, pohon
    _sekolah(-3.5, 24, 6); _bendera(.9, 16.5, 7.6); [pohon(x, y, 0, q, w) for x, y, q, w in ((-22.5, 19, 2.6, '#5f9a4a'), (15.8, 19.5, 2.7, '#5a9545'), (22, 27, 3.0, '#4f8a42'), (-12, 34, 3.2, '#4f8a42'), (7, 35, 3.0, '#5f9a4a'), (-2, 37, 3.3, '#6aa651'))]; _bongkah_semak([(x, 18.6 + .4 * a.random(), .35, a.uniform(.5, .8)) for x in [7.6 + 1.05 * i for i in range(14)]])
    hr = ('#7db24a', '#94c25a', '#5f9a3f'); [_rumput((x - q, x + q, y - q * .7, y + q * .7), int(260 * q * q), hr, (.10, .30), .020, lambda u, v, x=x, y=y, q=q: tg(u, v) if math.hypot(u - x, (v - y) * 1.4) < q * (.7 + .5 * _de(u, v, 1, 2)) and tg(u, v) > -.04 else None, i) for i, (x, y, q) in enumerate(((1.0, 3.4, .8), (-9.8, -.8, 1.0), (.2, -3.4, .8), (-5.6, -4.2, .9), (7.3, 1.6, 1.2), (7.0, -1.9, .9), (1.6, 7.5, 1.0), (-12.5, 6.5, 1.4), (8.4, 7.0, 1.5), (-16, 12, 2.0), (12, 11, 1.8)))]
    _awan(-52, 170, 26, 78, 17, 3, .95, '#f6f8fb'); _awan(38, 175, 29, 84, 15, 8, .9); _awan(-104, 170, 20, 60, 12, 6, .85); _awan(92, 170, 22, 56, 11, 5, .8); _awan(-20, 120, 60, 120, 34, 21, .8)
    _cerah((.50, .58, -.70), 3.5, '#b7a98c'); kamera((-.55, -10.4, 4.1), (-.45, 1.5, 2.02), 27); return dict(terang=.08)

# ---------- 6. hortensia ----------
def _hortensia(x, y, z, bunga, s=1, b=1):
    """Hortensia rimbun di atas pot: daun lebar di sekelilingnya dan tujuh bunga bulat yang tersusun dari ratusan kelopak empat helai. bunga: warna dari tua ke muda."""
    a = _acak(b); C = [warna(c) for c in bunga]; V, F, W, D = [], [], [], []; bt = mat('batang hortensia', '#7fa050', .7); K = [(0, .05, 2.08, .64)] + [(1.02 * cos(q) * k, .80 * sin(q) * k - .06, h, r) for q, h, k, r in [(2 * pi * i / 6 + .32 + a.uniform(-.12, .12), 1.36 + a.uniform(-.12, .14) + .20 * (i % 2), 1 + a.uniform(-.06, .06), a.uniform(.54, .61)) for i in range(6)]]
    for cx, cy, cz, r in K:
        o = Vector((x + cx * s, y + cy * s, z + cz * s)); pipa([(x + cx * .15 * s, y + cy * .15 * s, z), (x + cx * .6 * s, y + cy * .6 * s, z + cz * .55 * s), tuple(o)], .045 * s, bt); n = int(330 * r); r *= s; w0 = a.uniform(-.12, .12); bola(r * .86, tuple(o), mat('dasar bunga', campur(bunga[0], '#20301a', .35), .9), (1, 1, .88), 24)
        for i in range(n):   # sebaran merata di permukaan bola
            u = 1 - 2 * (i + .5) / n; q = pi * (1 + 5 ** .5) * i; d = Vector(((1 - u * u) ** .5 * cos(q), (1 - u * u) ** .5 * sin(q), u)); c = o + Vector((d.x, d.y, d.z * .88)) * r * a.uniform(.93, 1.05); nr = (d + Vector([a.uniform(-.28, .28) for _ in range(3)])).normalized(); t = nr.cross(Vector((a.uniform(-1, 1), a.uniform(-1, 1), a.uniform(-1, 1)))).normalized(); v = nr.cross(t); L = .155 * s * a.uniform(.85, 1.15); e = min(.999, max(0, a.random() + w0 + .18 * d.z)); k = int(e * (len(C) - 1)); w = _aduk(C[k], C[k + 1], e * (len(C) - 1) - k)
            for h in range(4):
                g = h * pi / 2; p, q_ = t * cos(g) + v * sin(g), v * cos(g) - t * sin(g); i0 = len(V)
                for j, (m1, m2, m3) in enumerate(((.02, .10, .0), (.42, .40, .06), (.80, .40, .05), (1.02, .14, -.02))):
                    for e_ in (-1, 0, 1): V.append(tuple(c + (p * m1 + q_ * m2 * e_ + nr * (m3 + .05 * abs(e_) * (j in (1, 2)))) * L)); W.append(_aduk(w, (1, 1, .9, 1), .30 * (j == 0) + .10 * (e_ == 0)))
                F += [(i0 + 3 * j + k_, i0 + 3 * j + k_ + 1, i0 + 3 * j + k_ + 4, i0 + 3 * j + k_ + 3) for j in range(3) for k_ in (0, 1)]
    _jw('kelopak', V, F, W, _mw('kelopak', .6, sss=.12))
    for i in range(64):
        q = 2.39996 * i; h = .30 + 1.62 * (i / 64) ** .9; r = (.60 + .52 * sin(pi * min(1, h / 2.0))) * a.uniform(.85, 1.1); w = a.choice(('#3f8038', '#4f9443', '#35702f', '#5fa04c')); D.append(((x + r * .55 * cos(q) * s, y + r * .50 * sin(q) * s, z + h * s), (cos(q), sin(q), a.uniform(.05, .55)), (0, 0, 1), a.uniform(.80, 1.12) * s, a.uniform(.56, .74) * s, a.uniform(.3, 1.0), .28, w, campur(w, '#a5cf6c', .35)))
    _daunan(D, _mw('daun hortensia', .42, .35, .06, benjol=.35, frek=14, jarak=.02), 9, lambda t: sin(pi * min(1, t * .96 + .04) ** .72) ** .8 * (1 + .05 * sin(t * 60)))
def _penyiram(pos, rot=0, w='#f0b429', s=1):
    """Penyiram tanaman dari seng bercat; corongnya ke kanan sebelum diputar."""
    m = mat('seng cat ' + w, w, .3, lapis=.7); g_ = _besi('#c9ced8', .3)
    with Kumpul() as g:
        bubut([(0, 0), (.56, 0), (.60, .04), (.60, .10), (.57, .12), (.55, .95), (.57, .98), (.57, 1.02), (.52, 1.04), (.50, .98), (.50, .20), (0, .18)], m, (0, 0, 0), seg=72); bubut([(0, .90), (.50, .90)], mat('air penyiram', '#7fb9d6', .05, lapis=1), (0, 0, 0)); jala('tutup penyiram', [(.53 * cos(q), .53 * sin(q), 1.01) for q in [pi / 2 + pi * i / 20 - pi for i in range(21)]], [tuple(range(21))], m, halus=False)
        pipa([(.50, 0, .22), (.85, 0, .50), (1.18, 0, .98), (1.40, 0, 1.30)], .105, m, ujung=lambda t: 1.25 - .55 * t); bubut([(.05, 0), (.08, .02), (.23, .26), (.235, .30), (.20, .33), (0, .34)], g_, (1.38, 0, 1.27), rot=(0, rad(36), 0), seg=40)
        pipa([(-.46, 0, 1.0), (-.52, 0, 1.40), (-.10, 0, 1.72), (.36, 0, 1.45), (.44, 0, 1.0)], .05, m); pipa([(-.55, 0, .88), (-.98, 0, .92), (-1.02, 0, .48), (-.57, 0, .26)], .05, m); antara((.52, 0, .98), (1.10, 0, .90), .03, m)
    return induk(g.isi, pos, (0, 0, rot), s)
def t8s_hortensia():
    """Dua pot hortensia yang sama besar di bangku teras: yang kiri berbunga biru, yang kanan merah muda, dan penyiram di antaranya."""
    tm = _mw('tanah pot', .95, benjol=.8, frek=12, jarak=.04)
    for x, w, b in ((-2.72, ('#2f4fc4', '#4a6fe0', '#6f92ee', '#a4bdf8'), 4), (2.72, ('#d8306f', '#ea5a8d', '#f58aae', '#fcc0d3'), 9)): _pot(x, 0, 1.0, 1.28, '#fffaf0', polos=True); _tanah_bulat(x, 0, 1.28 * .88, .87, .06, lambda dx, dy: warna('#4a3324'), tm, 50, .04); _hortensia(x, 0, 1.12, w, 1.0, b)
    _penyiram((-.14, -.35, 0), -.28, '#2f9a94', .98)
    # bangku dan teras
    kb = kayu('bangku', '#b9783f', '#7f4d26', .55, 'X', .45, .25); [kubus((12.6, .62, .16), (0, -1.05 + .70 * i, -.08), kb, .04) for i in range(4)]; [kubus((.30, 2.5, .30), (x, 0, -.32), kb, .04) for x in (-5.2, 5.2)]; [kubus((.30, .30, 2.6), (x, y, -1.6), kb, .04) for x in (-5.2, 5.2) for y in (-.95, .95)]
    pp = [mat('papan dinding%d' % i, w, .85, benjol=.15, frek=20) for i, w in enumerate(('#f3cf86', '#efc877', '#f5d592'))]; r = _acak(2); [kubus((40, .16, .70), (0, 3.1, -2.6 + .72 * i), pp[r.randrange(3)], .035, (.05, 0, 0)) for i in range(16)]; kubus((60, 30, .2), (0, -4, -3.0), mat('lantai teras', '#c98a62', .7), 0)
    langit([(-1, '#d9c3a0'), (0, '#fff1d8'), (.4, '#d5e9f8'), (1, '#a5d0f3')], .85); matahari((.42, .72, -.62), 2.7, '#ffe7bf', 7); lampu((-6, -8, 7), 460, 6, '#fff3e0', (0, 0, 1)); lampu((7, -6, 5), 160, 5, '#dcebff', (1, 0, 1))
    kamera((0, -10.4, 3.7), (0, 0, 1.62), 40); return dict(terang=.02)

# ---------- 7. batu yang tenggelam ----------
def _batu_pijak(x, y, z, r, t, w, b=1, lumut=0):
    """Batu pijakan pipih: garis tepinya tak beraturan, atasnya hampir rata, tepinya tumpul. z = ketinggian permukaan atasnya, t = tebalnya."""
    R = lambda s: r * (1 + .16 * _de(cos(s) * 1.1, sin(s) * 1.1, b * 2.7) + .05 * _de(cos(s) * 3.2, sin(s) * 3.2, b)); c = [warna(k) for k in w]; hj = warna('#7d9a4e'); P = [(0, 0), (.30, 0), (.60, 0), (.80, 0), (.90, -.015), (.955, -.055), (.985, -.12), (1, -.22), (1.0, -.55), (.98, -.85), (.93, -1.0)]
    def f(i, j): s = 2 * pi * i; k = j * (len(P) - 1); n = min(int(k), len(P) - 2); q, h = [u + (v - u) * (k - n) for u, v in zip(P[n], P[n + 1])]; X, Y = R(s) * q * cos(s), R(s) * q * sin(s); return (x + X * (1 + .02 * _de(X, Y, h * 6, 3)), y + Y, z + h * t + .030 * _awut(X * 1.4, Y * 1.4, b, 4) * (h > -.3) + .02 * _de(X * 3, Y * 3, h * 9 + b))
    def k(u, v, e): d = math.hypot(u - x, v - y) / r; m = _aduk(_aduk(c[0], c[1], .5 + .9 * _awut(u * 1.3, v * 1.3, b, 4)), c[2], max(0, _awut(u * 3.1, v * 3.1, e * 3 + b, 3)) * 1.3); return _aduk(m, hj, lumut * max(0, min(1, (d - .52) * 2.2 + .9 * _awut(u * 1.7, v * 1.7, 9, 3))))
    return _medan(f, k, 110, 60, _mw('batu pijak', .85, benjol=.45, frek=10, jarak=.03, bintik=.22, frek2=22))
def _kamboja(x, y, z, s=1, b=1):
    """Bunga kamboja yang gugur: lima mahkota putih dengan pangkal kuning."""
    a = _acak(b); q0 = a.uniform(0, 6.3); n = Vector((a.uniform(-.25, .25), a.uniform(-.45, .05), 1)).normalized(); u = n.cross(Vector((0, 1, 0))).normalized(); v = n.cross(u); V, F, W = [], [], []
    for h in range(5):
        g = q0 + 2 * pi * h / 5; d, e = u * cos(g) + v * sin(g), v * cos(g) - u * sin(g); i0 = len(V)
        for j in range(6):
            t = j / 5; l = .17 * sin(pi * min(1, .08 + t * .90)) ** .8
            for k in (-1, 0, 1): V.append(tuple(Vector((x, y, z)) + (d * (.03 + .36 * t) + e * (l * k + .05 * t) + n * (.09 * t ** .6 + .035 * (k == 1) - .03 * t * t)) * s)); W.append(_aduk(warna('#f7b51e'), warna('#fffdf4'), t * 2.1 - .15))
        F += [(i0 + 3 * j + k, i0 + 3 * j + k + 1, i0 + 3 * j + k + 4, i0 + 3 * j + k + 3) for j in range(5) for k in (0, 1)]
    return _jw('kamboja', V, F, W, _mw('kamboja', .5, .1, .15))
def t8s_batu_tenggelam():
    """Jalan setapak dari enam batu pipih di halaman rumput. Batu di kiri depan hampir rata dengan tanah dan tepinya tertutup rumput; makin ke kanan makin menonjol, dan yang terakhir baru diletakkan. 1 satuan = 12 cm."""
    N = 6; r = 1.08; T = .47; L = [(-4.72 + 2.02 * i, -1.55 + .66 * i + .22 * (-1) ** i, r * (1 + .06 * sin(i * 2.4))) for i in range(N)]; M = [.02, .09, .18, .28, .38, .48]; tn = lambda x, y: .05 * _awut(x * .30, y * .30, 1, 3)
    W = [('#a59f92', '#918b7e', '#77715f'), ('#aca598', '#989184', '#7d776b'), ('#b5aea1', '#a39c8f', '#878176'), ('#c0b9ac', '#aea79a', '#918b80'), ('#cbc4b8', '#bab3a7', '#9c968b'), ('#d8d2c7', '#c8c2b7', '#aaa499')]
    for i, ((x, y, q), m) in enumerate(zip(L, M)): _batu_pijak(x, y, tn(x, y) + m, q, T, W[i], i + 1, max(0, .95 - .24 * i))
    dl = lambda x, y, k=0: min((math.hypot(x - u, (y - v)) / (q * (1 + .16 * _de(cos(s_ := math.atan2(y - v, x - u)) * 1.1, sin(s_) * 1.1, (i + 1) * 2.7))), i) for i, (u, v, q) in enumerate(L))
    _medan(lambda i, j: ((x := -26 + 54 * i), (y := -9 + 48 * j ** 1.5), tn(x, y) - .02), lambda x, y, z: _aduk(warna('#4c7a32'), warna('#5f8f3c'), .5 + .9 * _awut(x * .5, y * .5, 2, 3)), 200, 200, _mw('tanah halaman', .95, benjol=.6, frek=9, jarak=.05))
    def boleh(x, y):
        d, i = dl(x, y); return None if d < (.985 if i < 2 else 1.03) else tn(x, y)
    hr = ('#7dba48', '#96cb5c', '#66a63f', '#aed66c', '#89c152'); m = _mw('rumput', .6, sss=.10); _rumput((-7.5, 8, -6.8, 1.4), 52000, hr, (.09, .19), .016, boleh, 5, .7, m, .42, 1.15); _rumput((-13, 15, 1.2, 9), 46000, hr, (.11, .23), .022, boleh, 6, .7, m, .42, 1.1); _rumput((-24, 27, 8.5, 26), 26000, hr, (.18, .36), .05, None, 7, .6, m, .5, 1.1)
    # helai panjang yang menutupi tepi batu-batu lama
    a = _acak(9); D = []
    for i in range(5):
        u, v, q = L[i]
        for _ in range((420, 300, 170, 90, 40)[i]):
            s = a.uniform(0, 2 * pi); k = q * (1 + .16 * _de(cos(s) * 1.1, sin(s) * 1.1, (i + 1) * 2.7)) * a.uniform(.97, 1.07); x, y = u + k * cos(s), v + k * sin(s); w = a.choice(hr); D.append(((x, y, tn(x, y)), (-cos(s) * a.uniform(.2, .9), -sin(s) * a.uniform(.2, .9), 1), (cos(s), sin(s), .2), a.uniform(.16, .34) * (1 - .08 * i), .034, a.uniform(-1.5, -.4), .2, campur(w, '#1f3a14', .4), w))
    _daunan(D, m, 5, lambda t: (1 - t) ** .6)
    for i, (x, y) in enumerate(((-2.6, 1.6), (4.9, -1.6), (6.6, 4.3))): _kamboja(x, y, tn(x, y) + .13, .95, i + 1)
    # latar: undakan dan teras rumah di ujung jalan, semak, pagar, pohon
    ks = mat('undakan', '#e8dcc4', .8, benjol=.2, frek=8); [kubus((9 - .1 * i, 2.2, .9), (13.5, 11.5 + 1.8 * i, .45 + .85 * i), ks, .08) for i in range(3)]; kubus((22, 1, 16), (20, 18, 8), mat('dinding rumah', '#f6dfae', .9), .05); kubus((4.6, .3, 11), (14.0, 17.4, 7.6), kayu('pintu rumah', '#a5673a', '#74452a', .3, 'Z'), .08); kubus((5.4, .24, 11.6), (14.0, 17.45, 7.8), mat('kusen rumah', '#fffaf0', .6), .06)
    B = [(x + a.uniform(-.5, .5), 18.6 + a.uniform(-.9, 1.4), a.uniform(.3, 2.7), a.uniform(.55, .95)) for x in [-25 + .115 * i for i in range(285)]]; _bongkah_semak(B); K = [Vector((x, y, z)) + Vector((a.uniform(-.5, .5), -1, a.uniform(-.1, .8))).normalized() * q * 1.02 for x, y, z, q in B if y < 18.6 and a.random() < .55]; _gumpal([(*k, a.uniform(.15, .25)) for k in K], ('#f2577f', '#f98fae', '#ffd1dc', '#e23c5f'), _mw('bunga semak', .7), 2, .5); [pohon(x, y, 0, s, w) for x, y, s, w in ((-17, 30, 5.0, '#5f9a4a'), (-4, 34, 5.8, '#4f8a42'), (8, 38, 5.4, '#6aa651'), (-29, 34, 6, '#4f8a42'))]
    _cerah((.84, -.02, -.56), 4.6); lampu((-6, -11, 8), 420, 7, '#fff0d8', (0, 0, 0)); kamera((-.42, -11.5, 3.75), (-.02, .2, 1.62), 32.5, .45, (0, -.3, .3)); return dict(terang=.22)

# ---------- 8. waduk ----------
def _kapal_keruk(pos, rot=0, s=1):
    """Kapal keruk kecil menghadap kanan: ponton biru, kabin putih, lengan penyedot yang turun ke air di haluan, dan tiang tambat di buritan. Panjangnya 6 satuan, garis airnya di z = 0."""
    b, k, h, p = mat('ponton', '#1f5fae', .45, lapis=.4), mat('kabin keruk', '#fffaf0', .5, lapis=.3), mat('jingga keruk', '#ee8a1d', .45, lapis=.4), mat('dek keruk', '#8f97a5', .7)
    with Kumpul() as g:
        for y in (-.78, .78): kubus((6, .72, .75), (0, y, .12), b, .14)
        kubus((5.6, 2.2, .14), (-.1, 0, .55), p, .03); kubus((1.9, 1.35, 1.25), (-.9, 0, 1.25), k, .08); kubus((2.2, 1.65, .16), (-.9, 0, 1.95), h, .04); [kubus((.5, .06, .5), (-.9 + x, -.69, 1.42), mat('kaca keruk', '#223447', .1, lapis=1), .02) for x in (-.6, 0, .6)]; kubus((.06, 1.0, .5), (.07, 0, 1.42), mat('kaca keruk', '#223447', .1, lapis=1), .02); kubus((1.0, .9, .6), (.95, 0, .92), h, .08)
        for y in (-.42, .42): antara((1.55, y, .6), (2.35, 0, 2.6), .07, h); antara((2.9, y * .6, .65), (2.35, 0, 2.6), .06, h)
        antara((1.7, 0, .75), (4.6, 0, -.75), .17, h, .13); kubus((.5, .5, .4), (4.55, 0, -.62), mat('mata keruk', '#5a5f6b', .5), .08); antara((2.35, 0, 2.55), (4.0, 0, -.35), .025, mat('kabel', '#2b2e37', .6)); antara((-.5, 0, 2.0), (2.35, 0, 2.6), .025, mat('kabel', '#2b2e37', .6))
        for y in (-.62, .62): antara((-2.75, y, -.6), (-2.75, y, 3.1), .09, k)
    return induk(g.isi, pos, (0, 0, rot), s)
def t8s_waduk():
    """Waduk dilihat dari bukit: air sungai yang cokelat masuk dari kiri dan bercampur dengan air biru, endapan lumpur membentuk delta, kapal keruk kecil bekerja di dekatnya. Bukit di belakang sebagian gundul, sebagian hijau; bendungan urugan batu di kanan jauh."""
    S = [(-64, 40), (-50, 33), (-42, 25), (-31, 21), (-25, 14.5), (-17, 11), (-12, 6.8), (-8, 4.8)]; C, n_ = Vector((21.5, 12, 0)), Vector((-.90, -.436, 0))   # alur sungai; tengah bendungan dan arah mukanya
    def ke_sungai(x, y):
        m = 99
        for (a, b), (c, d) in zip(S, S[1:]): t = max(0, min(1, ((x - a) * (c - a) + (y - b) * (d - b)) / ((c - a) ** 2 + (d - b) ** 2))); m = min(m, math.hypot(x - a - t * (c - a), y - b - t * (d - b)))
        return m
    kipas = lambda x, y: math.hypot((x + 7.6) / 8.6, (y - 3.0) / 5.6) + .16 * _awut(x * .22, y * .22, 6, 3)   # 0 di mulut sungai, 1 di tepi delta
    def danau(x, y): return min((x + 14 + 2.6 * _awut(y * .10, 3, 1, 3)) / 7, (24.5 + 1.9 * _awut(x * .09, 1, 5, 3) - .10 * abs(x - 8) - y) / 6, (y + 14.5 + 1.6 * _awut(x * .12, 7, 1, 3) - .5 * max(0, -x - 2)) / 5, ((x - C.x) * n_.x + (y - C.y) * n_.y + 1.5) / 3, (27.5 + 1.2 * _awut(y * .2, 4, 2, 3) - x) / 4)   # > 0 di dalam danau
    def tinggi(x, y):
        d = danau(x, y); q = ke_sungai(x, y); lembah = halus(1.9, 12, q); b = halus(0, 1.6, -d)
        belakang = halus(23, 46, y + .10 * abs(x - 6)) * (7.4 + 4.4 * _awut(x * .050, y * .05, 3, 4) + 2.4 * abs(_de(x, y, 4, .09))) + 4.0 * halus(-15, -34, x) * halus(6, 26, q); kiri = 5.0 * halus(-17, -40, x) * halus(4, -8, y); kanan = 5.6 * halus(23.5, 33, x) * halus(5.5, -4, y)
        z = (.35 + .8 * _awut(x * .16, y * .16, 2, 3)) * b + (belakang + kiri + kanan) * lembah * b; z = z if d < 0 else -min(1.6, d * 2.2); z -= 1.6 * (1 - halus(1.25, 2.6, q + .5 * _awut(x * .3, y * .3, 8, 2))) * (x < -8) * halus(-7.5, -11, x)
        if gundul(x, y) > .35 and z > .8: z -= .55 * max(0, 1 - abs(_de(x * .55 + .3 * y, y * .10, 5)) * 5.5) * halus(.8, 3, z)
        k = kipas(x, y)
        if k < 1.12 and x > -15 and d > -.6: al = abs(_de(math.atan2(y - 3.6, x + 15) * 5.5, math.hypot(x + 15, y - 3.6) * .10, 2)); z = max(z, (.24 - .30 * k ** 2) * halus(.03, .10, al) - .10 + .05 * _awut(x * .8, y * .8, 4, 3))
        return z
    gundul = lambda x, y: halus(9, -3, x + 5.0 * _awut(x * .06, y * .06, 9, 3) + .1 * (y - 30)) * halus(17, 25, y + .5 * max(0, -x - 12)) if y > 9 else 0
    hj, h2, gd, g2, lm, l2 = [warna(c) for c in ('#74a94a', '#528d3c', '#b3734a', '#cf9d6b', '#9c6638', '#c4945e')]
    def cat(x, y, z):
        w = _aduk(hj, h2, .5 + .9 * _awut(x * .18, y * .18, 3, 4)); q = gundul(x, y); w = _aduk(w, _aduk(_aduk(gd, g2, .45 + 1.0 * _awut(x * .35, y * .35, 6, 4)), warna('#a9a45a'), .55 * max(0, _awut(x * .16, y * .16, 13, 3) - .05)), max(0, min(1, q * 1.9 - .35 + .7 * _awut(x * .3, y * .3, 7, 3)))); k = kipas(x, y)
        if k < 1.2 and x > -15.5 and danau(x, y) > -.6: return _aduk(lm, l2, .3 + z * 2.4)
        if z < .42: w = _aduk(_aduk(lm, l2, .7), w, max(0, min(1, z / .42)))
        return w
    _medan(lambda i, j: ((x := (-66 + 128 * i)), (y := -21 + 96 * j ** 1.25), tinggi(x, y)), cat, 470, 410, _mw('daratan waduk', .95, benjol=.55, frek=2.2, jarak=.22, bintik=.2, frek2=1.6))
    # air: cokelat di sungai dan delta, berpusar menjadi biru
    A = _jenjang_w([(0, '#b0743c'), (.32, '#ab7f4d'), (.52, '#93906c'), (.70, '#5d989a'), (.86, '#3a8bb0'), (1, '#2a78a8')])
    def air(x, y, z): u, v = x + 3.2 * _awut(x * .13, y * .13, 1, 4), y + 3.2 * _awut(x * .13, y * .13, 5, 4); t = (math.hypot((u + 10.5) / 18.5, (v - 2.2) / 12)) - .16; return _aduk(A(.02 + .1 * _awut(x * .4, y * .4, 3, 3)), A(t + .10 * _awut(u * .35, v * .35, 9, 4)), halus(-19, -8.5, x))
    _medan(lambda i, j: (-66 + 98 * i, -21 + 64 * j, -.05), air, 420, 300, _mw('air waduk', .10, .5, benjol=.35, frek=2.6, jarak=.05, ior=1.33))
    # bendungan urugan batu, jalan di puncaknya, dan rumah pintu air
    with Kumpul() as g:
        profil([(-4.4, -1.6), (-.6, 1.9), (.6, 1.9), (4.4, -1.6)], 27, mat('urugan batu', '#b3aca0', .95, benjol=1, frek=2.6, jarak=.16, ragam=.5, gelap='#8a847a', frek2=2.2), 0, 0); kubus((1.1, 27, .10), (0, 0, 1.93), mat('jalan bendungan', '#6c6f78', .85), .02); [kubus((.12, 27, .28), (s * .55, 0, 2.08), mat('pagar bendungan', '#f7f3e8', .7), .02) for s in (-1, 1)]; bt = mat('beton', '#efeadd', .8)
        for y in (-3.4, -1.5, .4, 2.3): kubus((3.2, .45, 3.9), (-.95, y - .95, 1.05), bt, .05); kubus((.25, 1.45, 1.7), (-1.9, y, .65), mat('pintu air', '#2468ad', .5, lapis=.3), .03)
        kubus((3.2, .45, 3.9), (-.95, 3.25, 1.05), bt, .05); kubus((2.1, 8.3, 1.25), (-.95, -.55, 3.6), mat('rumah pintu', '#fbf6ea', .7), .05); kubus((2.5, 8.8, .26), (-.95, -.55, 4.33), mat('atap pintu air', '#cf5b3a', .7), .05); [kubus((.06, .95, .55), (-2.02, -.55 + 1.5 * i, 3.65), mat('kaca pintu air', '#2f4a63', .1, lapis=1), .02) for i in (-2, -1, 0, 1, 2)]
    induk(g.isi, tuple(C), (0, 0, math.atan2(-n_.y, -n_.x)))
    # hutan di bukit yang hijau, tunggul di yang gundul, rumah
    a = _acak(4); T, U = [], []
    while len(T) < 5600:
        x, y = a.uniform(-60, 60), -19 + 86 * a.random() ** 1.1; z = tinggi(x, y); q = gundul(x, y); m = (x - C.x) * n_.x + (y - C.y) * n_.y
        if z < .38 or ke_sungai(x, y) < 3 or (kipas(x, y) < 1.25 and x > -15.5) or (-5.5 < m < 5 and math.hypot(x - C.x, y - C.y) < 13.8): continue
        if q > .22:
            if a.random() < .05 and z > .9: U.append((x, y, z + .14, .15))
            if a.random() > .015: continue
        if _awut(x * .09, y * .09, 11, 3) < (-.12 if y > 22 else .06) and a.random() < .93: continue
        T.append((x, y, z + .30, a.uniform(.38, .72)))
    _gumpal(T, ('#3f7d33', '#5c9a3d', '#7cb04c', '#4c8a45', '#2f6a35', '#8dba52'), _mw('pepohonan', .9, benjol=.5, frek=3, jarak=.1), 2, .5, 1.7, (1, 1, 1.0)); _gumpal(U, ('#8a6a48', '#a5835c'), _mw('tunggul', .9), 1, .2, pipih=(1, 1, 1.3))
    for x, y, q in ((7.5, 26.8, .3), (10.4, 27.8, -.2), (4.9, 27.6, .1), (13.3, 27.0, .4)):
        with Kumpul() as g: rumah(0, 0, 0, 5.4, 4.2, 2.7, '#fdf2d8', '#cf5b3a')
        induk(g.isi, (x, y, tinggi(x, y) - .05), (0, 0, q), .36)
    # kapal keruk dan pipa buangan yang terapung
    k, q0 = (3.4, -1.4, .02), rad(163); _kapal_keruk(k, q0, .56); B = Vector(k) + Vector((-3.0 * .56 * cos(q0), -3.0 * .56 * sin(q0), .10)); P = [tuple(B), (7.0, -2.8, .06), (9.2, -5.2, .06), (12.4, -6.4, .06), (16.5, -6.0, .06), (21.5, -4.4, .06), (26.5, -3.4, .3)]; pipa(P, .085, mat('pipa keruk', '#3a4150', .5)); H = _halus3(P, 7); pl = mat('pelampung pipa', '#f28c1e', .5, lapis=.3); [kubus((.42, .34, .26), tuple(p), pl, .08, (0, 0, .4 * i)) for i, p in enumerate(H[4:-4:3])]
    for x, y, z, l, t, b, k in ((-60, 210, 30, 100, 20, 2, .95), (36, 215, 34, 110, 22, 5, .95), (104, 205, 26, 70, 15, 9, .8), (-118, 210, 24, 70, 14, 12, .8)): _awan(x, y, z, l, t, b, k)
    _cerah((.46, .55, -.70), 3.6); kamera((-1.2, -31, 15.2), (.6, 8, 2.9), 32.5); return dict(terang=.05)

# ---------- cerita: Darwin dan cacing tanah ----------
def _darwin(x, y, pose, putar=0, s=1.15, z=0, tua=False, topi='tinggi', jas='#3c4a63', celana='#4a3f3a', ekor=True):
    """Tokoh abad ke-19: jas panjang, sepatu bot, dan topi. tua: janggut putih panjang dan rambut putih di pinggir kepala. Titik sendinya sama dengan _orang."""
    p = min(k[1] for k in pose['kaki']) - .294; lx, lz = pose['leher']; kx, kz = lx + pose.get('tunduk', .06), lz + .78; jk, bt = mat('jas', jas, .8, benjol=.2, frek=24), mat('bot', '#3a271b', .5, lapis=.2); kl = '#d9a583'
    with Kumpul() as k:
        orang(pose, jas, celana, kulit=kl, rambut=kl if tua and not topi else '#e8e4da' if tua else '#5a3a22')
        for i, q in enumerate((-.32, .32)):   # lengan jas sampai pergelangan, bot
            f, g, h = pose['kaki'][i], Vector((pose['siku'][i][0], q * 1.62, pose['siku'][i][1])), Vector((pose['tangan'][i][0], q * 1.62, pose['tangan'][i][1])); bola(.285, (f[0] + .15, q * .8, f[1] - .10), bt, (1.55, .88, .74)); kapsul((f[0], q * .8, f[1] + .02), (f[0] + .3 * (pose['lutut'][i][0] - f[0]), q * .8, f[1] + .42), .225, bt, .25); kapsul(tuple(g), tuple(g.lerp(h, .74)), .185, jk, .165)
        if ekor: bubut([(.42, .62), (.52, .28), (.62, -.10), (.71, -.55), (.80, -1.10), (.85, -1.46), (.80, -1.48), (.60, -.3), (.38, .56)], jk, (.04, 0, 0), seg=64).scale = (1.04, .94, 1)
        cincin_ = pipa([(lx + .27 * cos(2 * pi * i / 20), .27 * sin(2 * pi * i / 20), lz + .16 + .05 * cos(2 * pi * i / 20)) for i in range(20)], .075, mat('kerah', '#fbf7ec', .8), siklik=True); [bola(.045, (.47 + lx * .5 * (1 - j) - .02 * j, 0, .95 - .42 * j), mat('kancing', '#d9b25a', .3, logam=.8), seg=14) for j in range(3)]
        if tua:
            jg = mat('janggut', '#f6f3ec', .85, sss=.2, benjol=.8, frek=9, jarak=.06); lebur([bola(.33, (kx + .27, 0, kz - .36), None, (1, 1.32, 1)), bola(.31, (kx + .40, 0, kz - .66), None, (.95, 1.15, 1.05)), bola(.23, (kx + .44, 0, kz - .98), None, (.9, 1.05, 1.1)), bola(.12, (kx + .46, 0, kz - 1.26), None, (.8, .9, 1.2)), *[bola(.21, (kx + .20, e * .44, kz - .30), None, (1.15, .62, 1.25)) for e in (-1, 1)], *[bola(.15, (kx + .06, e * .53, kz - .02), None, (.95, .42, 1.5)) for e in (-1, 1)], *[bola(.12, (kx + .54, e * .13, kz - .19), None, (.8, 1.35, .62)) for e in (-1, 1)]], jg, .035, 5)
            [bola(.075, (kx + .55, e * .24, kz + .14), jg, (.8, 1.5, .55), 16) for e in (-1, 1)]
            if not topi: lebur([bola(.17, (kx + .60 * cos(q) - .06, .60 * sin(q), kz + .02 - .06 * cos(q)), None, (1, 1, 1.35), 18) for q in [rad(95 + 170 * i / 12) for i in range(13)]], jg, .04, 4)
        if topi == 'tinggi': tp = mat('topi tinggi', '#2c2622', .55, lapis=.25); bubut([(0, 1.06), (.52, 1.06), (.56, 1.01), (.51, .55), (.56, .10), (.80, .10), (.90, .14), (.91, .09), (.80, .02), (0, .02)], tp, (kx - .10, 0, kz + .38), seg=72, rot=(0, .06, 0)); bubut([(.560, .11), (.546, .31), (.560, .31), (.576, .11)], mat('pita topi', '#8a5a3a', .6), (kx - .10, 0, kz + .38), seg=72, rot=(0, .06, 0))
        elif topi: tp = mat('topi lebar', '#26262e', .85, benjol=.3, frek=18); bubut([(0, .66), (.34, .64), (.53, .53), (.60, .28), (.635, .10), (.86, .08), (1.06, .02), (1.07, -.03), (.86, .01), (.6, 0), (0, 0)], tp, (kx - .11, 0, kz + .32), seg=72, rot=(0, .05, 0))
    return induk(k.isi, (x, y, z - .5 * s * p), (0, 0, putar), .5 * s)
def _gerobak_dorong(pos, rot=0, s=1):
    """Gerobak dorong kayu zaman dulu menghadap kanan: roda berjari-jari di depan, bak miring, dua gagang di belakang. Bibir baknya di z = 1,25."""
    k, k2 = kayu('bak gerobak', '#b98048', '#7a4c28', .8, 'X', .6, .1), kayu('rangka gerobak', '#94602f', '#5d3a1e', .9, 'X', .6, .1); bs = mat('besi gerobak', '#4a4e58', .5, logam=.8)
    with Kumpul() as g:
        A = [(-.95, .45, .62), (.95, .36, .62), (.95, -.36, .62), (-.95, -.45, .62)]; B = [(-1.22, .74, 1.25), (1.25, .62, 1.25), (1.25, -.62, 1.25), (-1.22, -.74, 1.25)]
        for i in range(4): j = (i + 1) % 4; o = jala('papan bak', [A[i], A[j], B[j], B[i]], [(0, 1, 2, 3)], k, halus=False); t = o.modifiers.new('t', 'SOLIDIFY'); t.thickness = .07; t.offset = 0; antara(B[i], B[j], .045, k2)
        kubus((1.95, .86, .07), (0, 0, .62), k, .01)
        for e in (-1, 1): antara((-2.45, e * .50, 1.02), (1.80, e * .17, .56), .062, k2); bola(.075, (-2.45, e * .50, 1.02), k2, seg=16); antara((-.80, e * .46, .80), (-.95, e * .46, .02), .06, k2); antara((-.95, e * .46, .03), (-.2, e * .36, .60), .035, k2)
        r = .54; x = 1.72; pipa([(x + r * cos(2 * pi * i / 32), 0, r + .01 + r * sin(2 * pi * i / 32)) for i in range(32)], .058, k2, siklik=True); pipa([(x + (r + .052) * cos(2 * pi * i / 32), 0, r + .01 + (r + .052) * sin(2 * pi * i / 32)) for i in range(32)], .020, bs, siklik=True); [antara((x, 0, r), (x + r * cos(2 * pi * i / 8), 0, r + r * sin(2 * pi * i / 8)), .035, k2) for i in range(8)]; antara((x, -.20, r), (x, .20, r), .085, k2)
    return induk(g.isi, pos, (0, 0, rot), s)
def _pohon_gundul(x, y, z=0, t=6, b=1, w=('#6b5240', '#8a7058')):
    """Pohon meranggas setinggi kira-kira t: batang dan ranting yang makin halus, semuanya dalam satu jala."""
    a = _acak(b); V, F, W = [], [], []; c1, c2 = warna(w[0]), warna(w[1]); S = [(cos(2 * pi * i / 7), sin(2 * pi * i / 7)) for i in range(7)]
    def ruas(p, d, L, r, n):
        u = d.cross(Vector((.3, 1, .2))).normalized(); v = d.cross(u); P = []; k = 3
        for j in range(k + 1): e = j / k; c = p + d * L * e + (u * _de(b * 3.1 + n, e * 2, L) + v * _de(b, L, e * 2)) * L * .16 * sin(pi * e * .5); P.append((c, r * (1 - .34 * e)))
        i0 = len(V)
        for c, q in P: V.extend(tuple(c + (u * s + v * o) * q) for s, o in S); W.extend(_aduk(c1, c2, .35 + .5 * (1 - n / 5) + .4 * s) for s, o in S)
        F.extend((i0 + 7 * j + i, i0 + 7 * j + (i + 1) % 7, i0 + 7 * j + 7 + (i + 1) % 7, i0 + 7 * j + 7 + i) for j in range(k) for i in range(7)); q, h = P[-1][0], a.uniform(0, 6.3)
        if n == 0: return
        m = 3 if n > 3 else a.choice((2, 3))
        for i in range(m): g = h + 2 * pi * i / m + a.uniform(-.4, .4); o = (d * a.uniform(.75, 1.05) + (u * cos(g) + v * sin(g)) * a.uniform(.55, .85) + Vector((0, 0, .28))).normalized(); ruas(q - d * r * .3, o, L * a.uniform(.66, .84), r * a.uniform(.56, .68), n - 1)
    ruas(Vector((x, y, z - .15)), Vector((a.uniform(-.06, .06), 0, 1)).normalized(), t * .30, t * .040, 5); return _jw('pohon meranggas', V, F, W, _mw('kulit pohon', .95, benjol=.5, frek=9, jarak=.04))
KAPUR = ('#ffffff', '#f7f4ea', '#ece7da')
def _rumah_bata(x, y, z=0, s=1, rot=0):
    """Rumah besar tiga lantai di pedesaan Inggris: tembok bata berlapis kapur, jendela berkisi, atap batu tulis, dan cerobong bata. Lebarnya 18 satuan."""
    d, k, kc, a, b = mat('tembok kapur', '#f1e6d2', .92, benjol=.35, frek=7, jarak=.05, ragam=.35, gelap='#dcb99c', frek2=.55), mat('kusen rumah besar', '#fffdf6', .6), mat('kaca rumah besar', '#5f7f98', .1, lapis=.8), mat('batu tulis', '#6b7480', .75, ragam=.4, frek2=2), mat('bata cerobong', '#b5634a', .9, benjol=.4, frek=10)
    with Kumpul() as g:
        kubus((18, 11, 11.4), (0, 5.5, 5.7), d, .06); kubus((18.5, 11.5, .35), (0, 5.5, 11.5), k, .06); jala('atap batu tulis', [(-9.6, -.6, 11.65), (9.6, -.6, 11.65), (9.6, 11.6, 11.65), (-9.6, 11.6, 11.65), (-4.6, 5.5, 15.2), (4.6, 5.5, 15.2)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], a, halus=False)
        for j, (zz, h) in enumerate(((2.5, 2.5), (6.1, 2.4), (9.5, 1.7))):
            for i in range(5):
                if j == 0 and i == 2: kubus((2.0, .2, 3.4), (0, -.05, 1.75), k, .03); kubus((1.5, .24, 2.8), (0, -.08, 1.45), kayu('pintu besar', '#3f6b52', '#2f5340', .6, 'Z'), .03); continue
                X = -7 + 3.5 * i; kubus((1.7, .16, h + .3), (X, -.04, zz), k, .02); kubus((1.4, .2, h), (X, -.06, zz), kc, .01); kubus((.09, .24, h), (X, -.07, zz), k, .01); [kubus((1.4, .24, .08), (X, -.07, zz + h * q), k, .01) for q in (-.17, .17)]
        for X in (-6.3, 6.3): kubus((1.7, 2.2, 4.4), (X, 5.5, 14.4), b, .05); kubus((2.0, 2.5, .3), (X, 5.5, 16.6), b, .04); [silinder(.24, .8, (X + e, 5.5, 16.7), mat('pot cerobong', '#c98a5f', .8), .04, seg=20) for e in (-.45, .45)]
    return induk(g.isi, (x, y, z), (0, 0, rot), s)
def t8s_cerita_kapur():
    """Desember 1842 di Downe, Inggris: Charles Darwin menebar pecahan kapur putih dari gerobak dorong kayu ke padang rumput. Rumahnya di kejauhan."""
    a = _acak(5); tn = lambda x, y: .07 * _awut(x * .16, y * .16, 1, 3) + .015 * halus(8, 60, y) * y; rp, r2 = warna('#8a9a55'), warna('#a5aa68'); _medan(lambda i, j: ((x := (-60 + 120 * i)), (y := -8 + 100 * j ** 2), tn(x, y)), lambda x, y, z: _aduk(_aduk(rp, r2, .5 + .9 * _awut(x * .3, y * .3, 2, 4)), warna('#dfe5d2'), .55 * max(0, min(1, .15 + 1.2 * _awut(x * .14, y * .14, 7, 3) + y / 90))), 220, 220, _mw('padang musim dingin', .95, benjol=.6, frek=8, jarak=.06))
    hr = ('#97a657', '#b3b96c', '#7f9148', '#cfd2a0', '#c2b573'); m = _mw('rumput musim dingin', .7, sss=.05); _rumput((-6.5, 7, -5.5, 2.5), 30000, hr, (.07, .19), .015, tn, 5, .8, m, .4, 1.2); _rumput((-12, 13, 2.2, 14), 26000, hr, (.09, .22), .028, tn, 6, .8, m, .4, 1.2)
    # gerobak berisi kapur
    gx, gy = -2.35, .15; _gerobak_dorong((gx, gy, tn(gx, gy)), .10, 1.12); kp = _mw('kapur', .9, sss=.15, benjol=.5, frek=14, jarak=.02); T = []
    for _ in range(520): u, v = a.uniform(-1, 1), a.uniform(-1, 1); T.append((gx + 1.12 * (1.02 * u), gy + 1.12 * .47 * v + .10 * 1.12 * 1.02 * u, tn(gx, gy) + 1.12 * (1.13 + .52 * max(0, 1 - u * u) ** .7 * max(0, 1 - v * v) ** .6) + a.uniform(-.05, .02), a.uniform(.06, .135)))
    kubus((2.10 * 1.12, .98 * 1.12, .30), (gx, gy, tn(gx, gy) + 1.12 * 1.02), mat('isi kapur', '#efeadd', .95), .05, (0, 0, .10)); _gumpal(T, KAPUR, kp, 2, .9)
    # Darwin dan sekopnya
    s = 1.22; X, Y, z0 = .55, .55, tn(.55, .55); p = dict(BERDIRI, leher=(.34, 1.70), siku=[(.95, .92), (.20, .72)], tangan=[(1.50, .30), (.62, .42)], lutut=[(.42, -1.08), (-.30, -1.12)], kaki=[(.40, -2.3), (-.62, -2.24)], tunduk=.20); q = -.10; _darwin(X, Y, p, q, s, z0); H = _di(X, Y, p, q, s, z0); A, B = H(.62, .52, .42), H(1.50, -.52, .30); d = (B - A).normalized(); U = A - d * .32; E = B + d * 1.02; E.z = max(E.z, z0 + .55); k = kayu('gagang sekop kapur', '#d09a5c', '#9a6a38', 1, 'Z'); antara(tuple(U), tuple(E), .042, k); sd = d.cross(Vector((0, 0, 1))).normalized(); antara(tuple(U - sd * .16), tuple(U + sd * .16), .045, k)
    b = _besi('#8f96a3', .4); n = sd.cross(d).normalized(); n = n if n.z > 0 else -n; W = .56; lembar(lambda i, j: tuple(E + d * (.72 * j - .06) + sd * ((i - .5) * W * (1 - .25 * max(0, j - .6))) + n * (.09 * abs(2 * i - 1) ** 2.5 * (1 - .6 * j) - .02)), 14, 12, b, tebal=.022); G = E + d * .30
    _gumpal([tuple(G + d * a.uniform(-.22, .26) + sd * a.uniform(-.17, .17) + n * a.uniform(.03, .17)) + (a.uniform(.035, .085),) for _ in range(46)], KAPUR, kp, 2, .9, b=3)
    ujung = E + d * .66; _gumpal([(ujung.x + d.x * t * .55 + a.uniform(-.09, .09) * (1 + t), ujung.y + d.y * t * .55 + a.uniform(-.09, .09) * (1 + t), max(tn(ujung.x, ujung.y) + .05, ujung.z + .02 - (ujung.z - z0) * t ** 2), a.uniform(.028, .062)) for t in [a.random() for _ in range(34)]], KAPUR, kp, 2, .9, b=4)
    # yang sudah tersebar di rumput
    S = []
    while len(S) < 900:
        x, y = a.uniform(.2, 6.4), a.uniform(-4.2, 5.2); e = math.hypot((x - 3.35) / 3.0, (y - .1) / 3.6) + .35 * _awut(x * .5, y * .5, 3, 3)
        if e < 1 and a.random() < 1.15 - e * .8: S.append((x, y, tn(x, y) + a.uniform(.03, .09), a.uniform(.030, .080) * (1 + .8 * (a.random() < .08))))
    _gumpal(S, KAPUR, kp, 2, .9, b=6)
    # latar: rumah, pohon tanpa daun, pagar tanaman
    _rumah_bata(13.5, 56, tn(13.5, 56) - .2, .68, -.18); [_pohon_gundul(x, y, tn(x, y), q, bb) for x, y, q, bb in ((-8.6, 17, 7.4, 4), (10.8, 21, 7.6, 9), (-17, 33, 10, 5), (-5.0, 40, 10.5, 7), (3.6, 47, 10, 12), (27, 45, 11, 3), (-27, 46, 11, 8))]; _gumpal([(x, 30 + 4 * sin(x * .11) + a.uniform(-.5, .5), tn(x, 30) + a.uniform(.1, 1.0), a.uniform(.5, .95)) for x in [-44 + .30 * i for i in range(300)]], ('#7d7a4a', '#8f8452', '#6f7a48', '#9a8a5c'), _mw('pagar tanaman', .95, benjol=.7, frek=5, jarak=.1), 2, .5, 2)
    _awan(-46, 190, 48, 110, 22, 3, .8, '#fff6ea'); _awan(44, 190, 58, 120, 22, 8, .75, '#fff6ea'); _awan(2, 195, 34, 90, 13, 14, .6, '#fff6ea')
    langit([(-1, '#b7b58f'), (0, '#fff0d6'), (.3, '#cfe2f0'), (1, '#8db9e0')], .85, ([(-1, '#e6ecf0'), (0, '#fdeed4'), (.07, '#dbeaf4'), (.20, '#9ccbf0'), (1, '#5d9fdd')], 1.05)); matahari((.62, .50, -.50), 3.6, '#ffe0b0', 2); lampu((-6, -8, 7), 260, 6, '#fff0d8', (0, 0, 1)); kamera((-.36, -9.5, 3.0), (-.24, 1, 1.42), 35); return dict(terang=.08)
def t8s_cerita_parit():
    """Tahun 1871, padang yang sama: Darwin yang sudah tua berdiri di dalam parit dan menunjuk garis putih pecahan kapur di dinding parit, 18 cm di bawah rumput. 1 satuan = 58 cm."""
    a = _acak(6); D = 1.72; yw = 1.0; dk = .31   # dalam parit, letak dinding, dalam garis kapur
    tn = lambda x, y: .035 * _awut(x * .5, y * .3, 1, 3) + .004 * max(0, y - 6); garis = lambda x: tn(x, yw) - dk - .022 * _awut(x * 1.1, 2, 5, 3)
    L = _jenjang_w([(0, '#4d3a26'), (.05, '#5a3f2a'), (dk - .03, '#6d4a31'), (dk + .05, '#6b4a33'), (.46, '#84563a'), (.60, '#a5623c'), (1.1, '#b56c42'), (1.8, '#a9633d')]); md = _mw('dinding parit', .95, benjol=.9, frek=7, jarak=.06, bintik=.32, frek2=8)
    cat = lambda x, y, z: _aduk(L(tn(x, yw) - z + .05 * _awut(x * 1.2, z * 1.2, 3, 3)), warna('#c98d5e'), .45 * max(0, _awut(x * 2.2, z * 2.2, 8, 3) - .1) * (z < -.55)); _medan(lambda i, j: ((x := -6.5 + 13 * i), yw + .10 * _awut(x * 1.1, j * 2, 4, 4) * min(1, j * 8) + .03 * j, tn(x, yw) - (D + .1) * j), cat, 330, 90, md)
    _medan(lambda i, j: ((x := -8 + 16 * i), (y := -7 + 8.2 * j), -D + .05 * _awut(x * .8, y * .8, 6, 4)), lambda x, y, z: _aduk(warna('#a5623c'), warna('#bd7a4c'), .5 + .9 * _awut(x * .7, y * .7, 2, 4)), 150, 90, md)
    # kapur, batu api, akar rumput
    kp = _mw('kapur', .9, sss=.15, benjol=.4, frek=14, jarak=.02); _gumpal([(x, yw - .035 + a.uniform(-.02, .02), garis(x) + a.gauss(0, .024), a.uniform(.020, .054)) for x in [-6.3 + 12.6 * a.random() for _ in range(380)]], KAPUR, kp, 2, .9, pipih=(1.25, .8, .8)); bt = _mw('batu api', .55, .2, benjol=.4, frek=9, jarak=.03)
    _gumpal([(x, yw - .02, z, r) for x, z, r in [(a.uniform(-6.3, 6.3), -a.uniform(.50, 1.65), a.uniform(.022, .060) * (1 + 1.0 * (a.random() < .16))) for _ in range(300)]], ('#8d847c', '#6d6766', '#b8aa94', '#a18a74'), bt, 2, .8, pipih=(1.3, .7, .9)); _gumpal([(a.uniform(-7, 7), a.uniform(-5, .8), -D + .05, a.uniform(.03, .10)) for _ in range(220)], ('#8d8a88', '#b5794f', '#c9c1b2', '#a5623c'), bt, 2, .8)
    ak = mat('akar rumput', '#cdb58a', .8); [pipa([(x, yw - .02, tn(x, yw) - .02), (x + a.uniform(-.05, .05), yw - .06, tn(x, yw) - t * .5), (x + a.uniform(-.10, .10), yw - .03, tn(x, yw) - t)], .007, ak, sisi=2, ujung=lambda q: 1.1 - q) for x, t in [(a.uniform(-6.2, 6.2), a.uniform(.08, .24)) for _ in range(150)]]
    # padang di atasnya
    rp, r2 = warna('#7f9a48'), warna('#9aa95a'); _medan(lambda i, j: ((x := (-60 + 120 * i)), (y := yw + 90 * j ** 2.2), tn(x, y)), lambda x, y, z: _aduk(rp, r2, .5 + .9 * _awut(x * .3, y * .3, 2, 4)), 260, 180, _mw('padang', .95, benjol=.6, frek=8, jarak=.05)); hr = ('#86a84a', '#a3bb5e', '#6f943e', '#bcc27a'); m = _mw('rumput padang', .65, sss=.05); _rumput((-6.5, 6.5, yw - .03, yw + .5), 9000, hr, (.12, .26), .013, tn, 5, .9, m, .4); _rumput((-9, 9, yw + .4, 9), 26000, hr, (.12, .28), .020, tn, 6, .8, m, .4, 1.4)
    # Darwin tua dengan tongkat penunjuk
    s = 1.16; X, Y = -1.75, -.02; p = dict(BERDIRI, leher=(.10, 1.72), siku=[(.60, 1.02), (-.16, .92)], tangan=[(1.30, 1.22), (.30, .28)], lutut=[(.06, -1.15), (-.05, -1.15)], kaki=[(.04, -2.3), (-.12, -2.3)], tunduk=.20); q = .16; _darwin(X, Y, p, q, s, -D + .02, True, 'lebar', '#39435c', '#3c3a44'); H = _di(X, Y, p, q, s, -D + .02); T = H(1.30, -.52, 1.22); x2 = 1.05; U = Vector((x2, yw - .11, garis(x2))); d = (U - T).normalized(); antara(tuple(T - d * .30), tuple(U), .030, kayu('tongkat', '#8a5a34', '#5a371d', 1, 'Z'), .020); bola(.055, tuple(T - d * .30), mat('kepala tongkat', '#d9b25a', .3, logam=.8))
    # sekop dan gundukan galian di tepi parit
    gx, gy = 3.6, 2.5; mm = _mw('tanah galian', .95, benjol=.9, frek=8, jarak=.06, bintik=.3, frek2=7); _gumpal([(gx + 1.35 * q * cos(t), gy + .8 * q * sin(t), .04 + .72 * (1 - q) ** .9 + a.uniform(-.05, .05), a.uniform(.06, .19)) for q, t in [(a.random() ** .55, a.uniform(0, 6.3)) for _ in range(560)]], ('#7a5236', '#8f5f3d', '#a5683f', '#694630'), mm, 2, .8); bubut([(0, .66), (.45, .52), (.95, .2), (1.4, 0)], mat('isi galian', '#7a5236', .95), (gx, gy, 0)); _sekop_tancap((gx - .45, gy - .1, 2.05), (gx - .15, gy + .05, .52), '#9a6a38')
    [_pohon_gundul(x, y, tn(x, y), q, bb) for x, y, q, bb in ((-7.4, 15, 7.0, 4), (8.4, 20, 7.6, 9), (-15, 30, 10, 5), (4.6, 36, 9.5, 7), (19, 36, 10, 3))]; _rumah_bata(-3.0, 62, tn(0, 62) - .3, .82, .15); _gumpal([(x, 27 + 3 * sin(x * .11) + a.uniform(-.5, .5), tn(x, 27) + a.uniform(.1, 1.0), a.uniform(.5, .95)) for x in [-40 + .30 * i for i in range(270)]], ('#7d8a4a', '#8f8d52', '#6f8a48', '#a5925c'), _mw('pagar tanaman', .95, benjol=.7, frek=5, jarak=.1), 2, .5, 2)
    _awan(-40, 190, 40, 110, 20, 5, .85); _awan(52, 190, 46, 110, 20, 11, .85); _awan(6, 195, 28, 90, 11, 14, .6)
    _cerah((.40, .72, -.58), 3.3, '#b9ab8c'); lampu((-3, -9, 3.5), 420, 6, '#fff0d8', (0, 1, -.6)); kamera((.05, -7.3, 1.05), (.05, 1, .10), 40); return dict(terang=.12)
def _cacing(pos, arah, t=.34, r=.045, b=1, w=('#d08270', '#efb09c')):
    """Kepala cacing tanah yang menyembul dari tanah: melengkung, beruas, ujungnya meruncing."""
    a = _acak(b); d = Vector((cos(arah), sin(arah), 0)); P = [Vector(pos) + Vector((0, 0, -.12)), Vector(pos) + Vector((0, 0, t * .35)), Vector(pos) + d * t * .22 + Vector((0, 0, t * .80)), Vector(pos) + d * t * .62 + Vector((0, 0, t * 1.02)), Vector(pos) + d * t * .98 + Vector((0, 0, t * .90))]; H = _halus3(P, 12); n = len(H); V, F, W = [], [], []; c1, c2 = warna(w[0]), warna(w[1])
    for i, p in enumerate(H):
        g = (H[min(i + 1, n - 1)] - H[max(i - 1, 0)]).normalized(); u = g.cross(Vector((.2, .1, 1) if abs(g.z) < .9 else (0, 1, 0))).normalized(); v = g.cross(u); q = i / (n - 1); k = r * (1 - .10 * abs(sin(i * pi / 2.0))) * (1 if q < .72 else max(.12, 1 - ((q - .72) / .28) ** 2.2 * .88)); c = _aduk(c1, c2, .5 + .5 * sin(i * pi / 1.0)) if not .40 < q < .52 else warna('#eab29c')
        for j in range(12): V.append(tuple(p + (u * cos(2 * pi * j / 12) + v * sin(2 * pi * j / 12)) * k)); W.append(c)
    F = [(12 * i + j, 12 * i + (j + 1) % 12, 12 * i + 12 + (j + 1) % 12, 12 * i + 12 + j) for i in range(n - 1) for j in range(12)] + [tuple(range(12 * n - 12, 12 * n))]; return _jw('cacing', V, F, W, _mw('kulit cacing', .28, .6, .2))
def _nyala(x, y, z, daya=26, s=1):
    """Nyala lilin beserta cahayanya."""
    f = bubut([(0, 0), (.045 * s, .05 * s), (.055 * s, .12 * s), (.03 * s, .24 * s), (0, .34 * s)], pijar('nyala', '#ffc46a', 9), (x, y, z), seg=20); f.visible_shadow = False; titik((x, y, z + .16 * s), daya, '#ffb866', .07)
def _piano():
    """Piano tegak abad ke-19 di sumbunya sendiri: pemain duduk di titik nol menghadap +x, tutsnya di x = 0,8–1,35 dan z = 1,2, atasnya di z = 2,68, panjangnya 3,7 searah y."""
    k, k2, ks, kn = kayu('kayu piano', '#a55a2c', '#6a3418', .7, 'Z', .3, .7), kayu('kayu piano datar', '#a55a2c', '#6a3418', .7, 'Y', .3, .7), mat('sutra piano', '#d9a441', .7, benjol=.5, frek=3, jarak=.02), mat('kuningan piano', '#e0b04a', .22, logam=1)
    kubus((1.10, 3.6, 2.50), (1.98, 0, 1.33), k, .04); kubus((1.34, 3.84, .10), (1.93, 0, 2.63), k2, .04); kubus((1.20, 3.76, .16), (1.95, 0, .10), k2, .04); kubus((.80, 3.6, .17), (1.12, 0, 1.06), k2, .04); [kubus((.78, .17, .36), (1.13, e * 1.72, 1.26), k, .06) for e in (-1, 1)]
    [bubut([(0, 0), (.12, 0), (.13, .10), (.07, .18), (.10, .42), (.13, .62), (.08, .78), (.13, .92), (.13, .98), (0, .98)], k, (.86, e * 1.62, 0), seg=28) for e in (-1, 1)]
    P, H = mat('tuts putih', '#fffdf4', .22, lapis=.7), mat('tuts hitam', '#1d1a1c', .2, lapis=.8); n = 27; w = 3.24 / n
    for i in range(n): y = 1.62 - w * (i + .5); kubus((.52, w - .012, .07), (1.06, y, 1.185), P, .012); (kubus((.30, w * .52, .08), (1.18, y - w / 2, 1.25), H, .014) if i % 7 in (0, 1, 3, 4, 5) and i < n - 1 else None)
    kubus((.06, 3.3, .24), (1.42, 0, 1.36), k2, .02)
    for y in (-1.12, 0, 1.12): kubus((.05, .92, .80), (1.42, y, 2.02), ks, .01); [kubus((.09, u, v), (1.415, y + a, 2.02 + b), k, .02) for u, v, a, b in ((1.06, .08, 0, .43), (1.06, .08, 0, -.43), (.08, .94, .50, 0), (.08, .94, -.50, 0))]
    [cakram_ for cakram_ in [antara((1.33, e * .13, .20), (1.10, e * .13, .13), .045, kn) for e in (-1, 1)]]
    for y in (-1.50, 1.50): pipa([(1.42, y, 1.74), (1.24, y, 1.68), (1.12, y, 1.76), (1.12, y, 1.84)], .022, kn); bubut([(0, 0), (.09, .01), (.10, .04), (.05, .05), (.05, .09), (0, .09)], kn, (1.12, y, 1.84), seg=24); silinder(.042, .30, (1.12, y, 1.92), mat('lilin', '#fff4d8', .5, sss=.5, pijar=.15), .01, seg=20); _nyala(1.12, y, 2.23)
    with Kumpul() as g:   # lembar musik
        kubus((.02, .98, .70), (0, 0, 0), mat('kertas musik', '#fdf4dc', .9), .004); t = mat('tinta musik', '#3a2c22', .9); [kubus((.024, .40, .007), (-.004, c, .25 - .13 * i - .028 * j), t, 0) for c in (-.24, .24) for i in range(4) for j in range(3)]; r = _acak(3); [bola(.022, (-.014, c + r.uniform(-.19, .19), .222 - .13 * i + r.uniform(-.03, .03)), t, (.4, 1.2, 1), 10) for c in (-.24, .24) for i in range(4) for _ in range(5)]
    induk(g.isi, (1.30, 0, 1.86), (0, .16, 0))
def t8s_cerita_piano():
    """Tahun 1881: di ruang tamu pada malam hari, Darwin menekan tuts piano. Dua pot tanah berisi cacing ada di atas piano, dan buku bersampul hijau di bangku."""
    q = rad(38); tm = _mw('tanah pot', .95, benjol=.8, frek=14, jarak=.03, bintik=.3, frek2=14)
    with Kumpul() as g:
        _piano(); z = 2.68
        for i, (y, w) in enumerate(((-1.22, '#cf6b40'), (-.20, '#c4643a'))): _pot(1.95, y, .40, .56, w, z); _tanah_bulat(1.95, y, z + .56 * .90, .345, .035, lambda dx, dy: warna('#4a3324'), tm, 50, .03, i)
        for x, y, h, t, r, b in ((1.84, -1.24, 3.55, .38, .046, 2), (2.02, -.13, 5.2, .33, .044, 5), (1.80, -.34, 2.9, .22, .042, 8)): _cacing((x, y, z + .53), h, t, r, b)
        p = dict(BERDIRI, leher=(.10, 1.74), siku=[(.42, .78), (.42, .78)], tangan=[(1.72, .78), (1.72, .78)], lutut=[(1.02, -.12), (1.02, -.12)], kaki=[(1.06, -1.22), (.96, -1.22)], tunduk=.16); _darwin(0, 0, p, 0, 1.15, 0, True, None, '#5a3550', '#3d3a44', False)
        bubut([(0, 0), (.36, 0), (.38, .04), (.10, .10), (.09, .40), (.34, .47), (.36, .50), (.36, .56), (0, .56)], kayu('bangku piano', '#8a4f28', '#5a3018', 1, 'X', .35, .5), (0, 0, 0), seg=48); bubut([(0, 0), (.36, 0), (.40, .05), (.36, .12), (0, .14)], mat('bantalan', '#b23a34', .85, benjol=.3, frek=20), (0, 0, .55), seg=48)
    induk(g.isi, (-.15, 0, 0), (0, 0, q))
    # bangku kecil berisi buku hijau dan lilin
    bx, by = -2.15, -.45; kb = kayu('bangku kecil', '#b9783f', '#7f4d26', .8, 'X', .4, .3); kubus((1.75, .95, .10), (bx, by, .86), kb, .03, (0, 0, .12)); [antara((bx + e * .68, by + f * .32 + e * .08, .84), (bx + e * .76, by + f * .38 + e * .09, 0), .055, kb, .045) for e in (-1, 1) for f in (-1, 1)]
    with Kumpul() as g:
        hj, em = mat('sampul hijau', '#1f7a4c', .55, lapis=.25, benjol=.15, frek=50), mat('garis emas', '#f0c04e', .3, logam=.9); kubus((.80, .56, .13), (.012, 0, .10), mat('tepi kertas', '#f6ecd2', .9, benjol=.4, frek=60), .01); [kubus((.86, .62, .028), (0, 0, z), hj, .01) for z in (.022, .178)]; bubut([(0, -.31), (.092, -.31), (.092, .31), (0, .31)], hj, (-.415, 0, .10), seg=32, rot=(pi / 2, 0, 0)); [kubus((.70, .012, .004), (.03, e * .235, .193), em, 0) for e in (-1, 1)]; [kubus((.012, .47, .004), (.03 + e * .35, 0, .193), em, 0) for e in (-1, 1)]; pipa([(-.10 + .02 * i, .045 * sin(i * 1.1), .194) for i in range(14)], .010, em)
    induk(g.isi, (bx + .12, by - .10, .91), (0, 0, .28), 1.05); kn = mat('kuningan', '#e0b04a', .22, logam=1); bubut([(0, 0), (.17, 0), (.18, .03), (.05, .06), (.035, .12), (.05, .17), (.07, .20), (0, .20)], kn, (bx - .60, by + .12, .91), seg=32); silinder(.05, .34, (bx - .60, by + .12, 1.10), mat('lilin', '#fff4d8', .5, sss=.5, pijar=.15), .01, seg=20); _nyala(bx - .60, by + .12, 1.45, 22)
    # ruangan: lantai, permadani, dinding berpola, jendela malam, lukisan
    yb = 3.9; kubus((40, 24, .2), (0, 0, -.1), kayu('lantai ruang tamu', '#a8693a', '#7a4524', .45, 'X', .4, .3), 0); pm = mat('permadani', '#a83a3a', .95, benjol=.6, frek=40, jarak=.01); silinder(2.55, .03, (.55, .25, 0), pm, .01, seg=96).scale = (1.15, .82, 1); silinder(2.30, .035, (.55, .25, 0), mat('permadani tepi', '#e3b768', .95), .01, seg=96).scale = (1.15, .82, 1); silinder(2.18, .04, (.55, .25, 0), pm, .01, seg=96).scale = (1.15, .82, 1)
    kubus((40, .3, 14), (0, yb + .15, 7), mat('kertas dinding', '#3f8078', .9), 0); em = mat('pola dinding', '#5b9c90', .9); [bola(.085, (-7.6 + .62 * i + .31 * (j % 2), yb - .005, 1.25 + .50 * j), em, (.75, .12, 1.25), 12) for i in range(26) for j in range(11)]; kubus((40, .10, 1.0), (0, yb - .04, .5), kayu('panel dinding', '#8a4f28', '#5a3018', .5, 'X', .4, .3), .02); kubus((40, .16, .08), (0, yb - .06, 1.02), kayu('panel dinding', '#8a4f28', '#5a3018', .5, 'X', .4, .3), .02)
    jx, jz = -2.55, 2.95; kubus((1.9, .06, 2.7), (jx, yb - .02, jz), _gradasi('#3f6fb4', '#1d3468', 1.7, 4.3), 0); ks = mat('kusen malam', '#f3e6cb', .6); [kubus(u, o, ks, .02) for u, o in (((2.1, .14, .12), (jx, yb - .07, jz + 1.38)), ((2.2, .24, .12), (jx, yb - .10, jz - 1.38)), ((.12, .14, 2.8), (jx - 1.0, yb - .07, jz)), ((.12, .14, 2.8), (jx + 1.0, yb - .07, jz)), ((.07, .10, 2.7), (jx, yb - .06, jz)), ((1.9, .10, .07), (jx, yb - .06, jz + .35)))]
    bola(.21, (jx + .48, yb - .06, jz + .82), pijar('bulan', '#fff4d0', 1.6), (1, .1, 1), 28); r = _acak(4); [bola(.014, (jx + r.uniform(-.85, .85), yb - .055, jz + r.uniform(-.2, 1.2)), pijar('bintang malam', '#ffffff', 1.6), (1, .2, 1), 8) for _ in range(16)]; tr = mat('tirai malam', '#c2453f', .85, sss=.05); [lembar(lambda i, j: (jx + e * (1.28 - .62 * i * (1 - .25 * sin(pi * min(1, j * 1.3)))) , yb - .36 + .07 * sin(i * 5 * 2 * pi), .55 + 4.05 * j), 60, 10, tr) for e in (-1, 1)]; antara((jx - 1.6, yb - .36, 4.62), (jx + 1.6, yb - .36, 4.62), .045, kn)
    kubus((1.25, .08, 1.55), (.55, yb - .05, 3.55), mat('bingkai emas', '#d9a441', .35, logam=.8), .03); kubus((1.0, .09, 1.3), (.55, yb - .06, 3.55), mat('lukisan', '#8fb0a0', .8), 0); lembar(lambda i, j: (.55 - .5 + i, yb - .112, 2.90 + j * (.42 + .22 * sin(i * 5 + .6))), 20, 4, mat('bukit lukisan', '#5f7f4a', .9))
    langit([(-1, '#6b4a38'), (0, '#c9966a'), (1, '#8fa0c8')], .55); lampu((-4.5, -6.5, 5.5), 420, 4, '#ffd6a0', (.4, .4, 1.2)); lampu((5, -5, 5), 150, 5, '#a9bfff', (1, 1, 1.5)); kamera((.02, -7.7, 4.45), (.20, .9, 1.56), 38); return dict(terang=.35)
