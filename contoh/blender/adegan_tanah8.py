"""Gambar untuk IPA 7 Kelas 8, Tanah bagi Kehidupan Berkelanjutan. Awalan t8s_ untuk pembuka dan cerita, t8_ untuk benda alat dan diagram.
Warna tetap: humus #2f2219, tanah atas #4a3324, tanah bawah #9a5a38, batu lapuk #b79a6e, batu #7d7a74, pasir #dcc08a, debu #b49a78, liat #a5634a."""
import kit, numpy as np
from kit import *
from bentuk_organik import lebur
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import orang, kapsul, profil
from adegan_sampul8 import BERDIRI
from adegan_kesebangunan import lempeng
from adegan_gelombang8 import _cerah, _meja_tua, halus
from adegan_campuran8 import _acak, _kotak_sel, _gundukan, _kaca_tembus, _kc, _selubung, _terang, _bening, _besi, _keramik, _piring, _gelas, _uap, _cairan_miring, _kain, _gradasi, _lab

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
    for x, z, l, t, k, b, q in ((.15, 3.3, 1.5, 2.6, .9, 1, .25), (.95, 4.7, 2.5, 3.6, .85, 4, .6), (2.5, 6.2, 3.8, 5.2, .7, 7, .95), (5.0, 7.5, 5.2, 6.4, .5, 11, 1.15)): _awan(ax + x, ay + .2 + .02 * b, z, l * 1.35, t * 1.3, b, k, '#c9c4c4').rotation_euler = (0, q, 0)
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

# ====================================================================
# BENDA UNTUK ALAT DAN DIAGRAM (awalan t8_), latar tembus
# Letak: 1 satuan Blender = 10 satuan SVG. Untuk gambar selebar w dan setinggi h satuan dengan miring 0:
# x_svg = 10 (x + w/2), y_svg = 10 (h/2 - z); pada kemiringan m, z diganti z cos m + y sin m.
# ====================================================================
# ---------- pembantu: derau numpy, dinding tanah, sebaran, akar ----------
def _perlin(X, Y, b=0):
    """Derau gradien dua dimensi untuk larik numpy, kira-kira -1 sampai 1."""
    r = np.random.default_rng(b); p = np.concatenate([r.permutation(256)] * 2); g = r.uniform(0, 2 * pi, 256); gx, gy = np.cos(g), np.sin(g); xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); x, y = X - xi, Y - yi; xi, yi = xi & 255, yi & 255; u, v = x * x * x * (x * (x * 6 - 15) + 10), y * y * y * (y * (y * 6 - 15) + 10)
    def s(i, j): h = p[p[(xi + i) & 255] + ((yi + j) & 255)]; return gx[h] * (x - i) + gy[h] * (y - j)
    a, c = s(0, 0), s(0, 1); return 1.5 * ((a + (s(1, 0) - a) * u) * (1 - v) + (c + (s(1, 1) - c) * u) * v)
def _fbm(X, Y, f=1, n=5, b=0, gain=.5, fy=None):
    """Derau bertingkat: f = kerapatan mendatar, fy = kerapatan tegak (bawaannya sama)."""
    s, a = 0, 1; fy = fy or f
    for i in range(n): s = s + a * _perlin(np.asarray(X) * f * 2 ** i + 13.7 * i + b * 3.3, np.asarray(Y) * fy * 2 ** i - 7.1 * i, b + i); a *= gain
    return s
def _sel(X, Y, f=1, b=0, acak=.85, fy=None, miring=False):
    """Pola sel (Voronoi): jarak ke inti terdekat, jarak ke inti kedua, dan bilangan acak 0..1 milik selnya. Selisih kedua jarak yang kecil berarti celah antarsel. miring=True menambah bidang miring acak tiap sel (-1..1), untuk muka batu yang patah."""
    X, Y = X * f, Y * (fy or f); T = np.random.default_rng(b).random((5, 256, 256)); xi, yi = np.floor(X).astype(int), np.floor(Y).astype(int); F1 = np.full(X.shape, 9.); F2 = F1.copy(); I = np.zeros(X.shape); L = I.copy()
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            u, v = xi + i, yi + j; A = T[:, u & 255, v & 255]; dx, dy = X - (u + .5 + acak * (A[0] - .5)), Y - (v + .5 + acak * (A[1] - .5)); d = np.hypot(dx, dy); k = d < F1; F2 = np.where(k, F1, np.minimum(F2, d)); I = np.where(k, A[2], I); F1 = np.where(k, d, F1)
            if miring: L = np.where(k, dx * (2 * A[3] - 1) + dy * (2 * A[4] - 1), L)
    return (F1, F2, I, L) if miring else (F1, F2, I)
def _lembut(a, b, X): t = np.clip((X - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def _wnp(T, daftar):
    """Warna linear (…, 3) dari jenjang [(t, '#rrggbb')] untuk larik T."""
    C = np.array([warna(c)[:3] for _, c in daftar]); t = [p for p, _ in daftar]; return np.stack([np.interp(T, t, C[:, i]) for i in range(3)], -1)
def _aduk_np(A, B, t): t = np.clip(t, 0, 1)[..., None]; return A * (1 - t) + (np.array(warna(B)[:3]) if isinstance(B, str) else B) * t
def _palet(n, daftar, b=1):
    """n warna linear yang diacak di antara warna daftar."""
    r = np.random.default_rng(b); C = np.array([warna(c)[:3] for c in daftar]); t = r.random(n)[:, None]; return C[r.integers(len(C), size=n)] * (1 - t) + C[r.integers(len(C), size=n)] * t
def _jala_np(nama, V, F, W, m, licin=True):
    """Jala dari larik numpy: V (n, 3), F (k, 3 atau 4), W warna linear per titik (n, 3)."""
    V, F, W = np.asarray(V, 'f'), np.asarray(F, 'i'), np.asarray(W, 'f'); s = F.shape[1]; me = bpy.data.meshes.new(nama); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, s, dtype='i')); me.polygons.foreach_set('vertices', F.ravel()); me.update(calc_edges=True)
    a = me.color_attributes.new('w', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([W[:, :3], np.ones((len(W), 1), 'f')], 1).ravel()); return benda(nama, me, m, halus=licin, sudut=0)
def _dinding(x0, x1, atas, bawah, fn, m, u=.05, y=0, nama='dinding'):
    """Penampang tanah yang menghadap kamera. atas dan bawah: tinggi tepinya (angka atau fungsi x). fn(X, Z) -> (tonjolan ke arah kamera, warna linear (…, 3)). Mengembalikan muka(x, z) = letak y permukaannya, untuk menaruh akar, batu, dan remah."""
    nx = max(2, int((x1 - x0) / u)); x = np.linspace(x0, x1, nx + 1); a, c = [np.asarray(q(x) if callable(q) else np.full_like(x, q), float) for q in (atas, bawah)]; nz = max(2, int(np.max(a - c) / u)); X = np.broadcast_to(x, (nz + 1, nx + 1)); Z = a - (a - c) * np.linspace(0, 1, nz + 1)[:, None]; T, W = fn(X, Z)
    i = (np.arange(nz)[:, None] * (nx + 1) + np.arange(nx)).ravel(); _jala_np(nama, np.stack([X, y - T, Z], -1).reshape(-1, 3), np.stack([i, i + nx + 1, i + nx + 2, i + 1], -1), W.reshape(-1, 3), m)
    def muka(p, q): i = min(max(int(round((p - x0) / (x1 - x0) * nx)), 0), nx); j = min(max(int(round((a[i] - q) / max(a[i] - c[i], 1e-6) * nz)), 0), nz); return y - float(T[j, i])
    return muka
def _bentuk_remah(K=24, bulat=2, goyang=.5, frek=1.4, pipih=(1, 1, .8), b=7):
    """K bentuk dasar gumpalan membulat yang tidak rata, untuk _sebar."""
    a = _acak(b); T, F = _ico(bulat); H = []
    for _ in range(K): o = Vector([a.uniform(-90, 90) for _ in range(3)]); H.append((np.array([[p.x * s, p.y * s, p.z * s] for p in T for s in [1 + goyang * noise.noise(p * frek + o)]]) * np.array(pipih), np.array(F)))
    return H
def _bentuk_pecah(K=14, n=12, tumpul=.05, pipih=(1, .9, .75), b=3, seg=1):
    """K bentuk dasar pecahan batu bersudut (selubung cembung dari titik acak, rusuknya sedikit tumpul), untuk _sebar."""
    a = _acak(b); H = []
    for _ in range(K):
        bm = bmesh.new()
        for _ in range(n): d = Vector([a.gauss(0, 1) for _ in range(3)]).normalized() * a.uniform(.82, 1.08); bm.verts.new([p * q for p, q in zip(d, pipih)])
        g = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=[e for e in g['geom_interior'] if isinstance(e, bmesh.types.BMVert)], context='VERTS'); bmesh.ops.dissolve_limit(bm, angle_limit=rad(16), verts=bm.verts, edges=bm.edges)
        if tumpul: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=tumpul, segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
        bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.verts.index_update(); H.append((np.array([v.co[:] for v in bm.verts]), np.array([[v.index for v in f.verts] for f in bm.faces]))); bm.free()
    return H
def _sebar(bentuk, P, R, W, m, b=7, licin=True, tegak=False, nama='sebaran'):
    """Menaruh banyak salinan bentuk dasar [(V, F segitiga)] dalam satu jala. P letak (n, 3), R ukuran (n), W warna linear (n, 3). Arahnya acak; tegak=True hanya memutar di sumbu tegak."""
    r = np.random.default_rng(b); P, R, W = np.asarray(P, float).reshape(-1, 3), np.asarray(R, float), np.asarray(W, float); n = len(P); k = r.integers(len(bentuk), size=n); q = r.normal(size=(n, 4))
    if tegak: s = r.uniform(0, pi, n); q = np.stack([np.cos(s), 0 * s, 0 * s, np.sin(s)], -1)
    q /= np.linalg.norm(q, axis=1, keepdims=True); w, x, y, z = q.T; M = np.stack([1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y), 2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x), 2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)], -1).reshape(-1, 3, 3); VV, FF, CC, o = [], [], [], 0
    for i, (V, F) in enumerate(bentuk):
        p = np.flatnonzero(k == i)
        if len(p): VV.append((np.einsum('nij,vj->nvi', M[p], V) * R[p][:, None, None] + P[p][:, None]).reshape(-1, 3)); FF.append((F[None] + (o + np.arange(len(p)) * len(V))[:, None, None]).reshape(-1, 3)); CC.append(np.repeat(W[p], len(V), 0)); o += len(p) * len(V)
    return _jala_np(nama, np.concatenate(VV), np.concatenate(FF), np.concatenate(CC), m, licin)
def _pembuluh(daftar, m, sisi=6, nama='pembuluh'):
    """Banyak selang (akar, hifa, serat, tangkai) dalam satu jala. daftar: [(titik, jari-jari per titik, warna pangkal, warna ujung)]; warnanya linear."""
    V, F, W = [], [], []; S = [(cos(2 * pi * i / sisi), sin(2 * pi * i / sisi)) for i in range(sisi)]
    for P, R, c1, c2 in daftar:
        P = [Vector(p) for p in P]; n = len(P); i0 = len(V); u = None
        for i, p in enumerate(P):
            d = P[min(i + 1, n - 1)] - P[max(i - 1, 0)]; d = d.normalized() if d.length > 1e-7 else Vector((0, 0, 1)); u = d.orthogonal().normalized() if u is None else (u - d * u.dot(d)); u = u.normalized() if u.length > 1e-6 else d.orthogonal().normalized(); v = d.cross(u); V.extend([tuple(p + (u * s + v * o) * R[i]) for s, o in S]); W.extend([_aduk(c1, c2, i / (n - 1))[:3]] * sisi)
        F.extend([(i0 + sisi * j + i, i0 + sisi * j + (i + 1) % sisi, i0 + sisi * j + sisi + (i + 1) % sisi, i0 + sisi * j + sisi + i) for j in range(n - 1) for i in range(sisi)])
    return _jala_np(nama, V, F, W, m)
def _akar(D, p, d, L, r, a, muka=None, n=14, liar=.32, berat=.08, cabang=.45, w=('#e2cca4', '#b99a70'), tingkat=2, buka=.9, timbul=.35):
    """Akar yang berkelok, menipis, dan bercabang; ditambahkan ke D untuk _pembuluh. muka(x, z): permukaan dinding yang dirayapinya, sehingga separuh badannya terbenam."""
    p, d = Vector(p), Vector(d).normalized(); c1, c2 = warna(w[0]), warna(w[1]); P, R = [], []; f = a.uniform(0, 50)
    for i in range(n + 1):
        q = i / n; k = r * (1 - .86 * q ** 1.15); y = muka(p.x, p.z) - k * (timbul + 1.1 * _de(f + i * .45, f)) if muka else p.y; P.append((p.x, y, p.z)); R.append(k)
        if tingkat and 0 < i < n and a.random() < cabang: s = a.choice((-1, 1)); e = Vector((d.x * cos(buka) - s * d.z * sin(buka), d.y, d.z * cos(buka) + s * d.x * sin(buka))); _akar(D, p, e, L * (1 - .7 * q) * a.uniform(.25, .6), k * .55, a, muka, max(5, n * 2 // 3), liar, berat, cabang * .8, w, tingkat - 1, buka, timbul)
        d = (d + Vector((a.gauss(0, liar), 0 if muka else a.gauss(0, liar), a.gauss(0, liar) - berat))).normalized(); p = p + d * L / n
    D.append((P, R, c1, c2))
def _bongkah(pos, u, palet, b=1, n=16, tumpul=.10, kasar=.05, frek=2.2, m=None, rot=(0, 0, 0), halusnya=3, wfn=None, alas=None):
    """Bongkah batu besar bersudut: selubung cembung yang rusuknya tumpul, permukaannya kasar, warnanya belang. u = ukuran (x, y, z) setengah lebar. alas: bagian yang lebih rendah dari pos.z - alas diratakan, supaya batunya duduk di tanah."""
    a = _acak(b); bm = bmesh.new()
    for _ in range(n): d = Vector([a.gauss(0, 1) for _ in range(3)]).normalized() * a.uniform(.88, 1.05); bm.verts.new([p * q for p, q in zip(d, u)])
    g = bmesh.ops.convex_hull(bm, input=bm.verts[:]); bmesh.ops.delete(bm, geom=[e for e in g['geom_interior'] if isinstance(e, bmesh.types.BMVert)], context='VERTS'); bmesh.ops.dissolve_limit(bm, angle_limit=rad(14), verts=bm.verts, edges=bm.edges); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=tumpul * min(u), segments=2, profile=.6, affect='EDGES', clamp_overlap=True); bmesh.ops.triangulate(bm, faces=bm.faces[:])
    t = max(u) * .5 ** halusnya
    for _ in range(7):
        e = [k for k in bm.edges if k.calc_length() > t]
        if not e: break
        bmesh.ops.subdivide_edges(bm, edges=e, cuts=1, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    bm.normal_update(); M = Euler(rot).to_matrix(); C = [warna(c) for c in palet]; o = Vector((b * 3.7, b * 1.3, b * 5.1)); U = max(u)
    for v in bm.verts: v.co = v.co + v.normal * U * kasar * noise.fractal(v.co / U * frek + o, 1, 2, 5)
    bm.normal_update(); bm.verts.index_update(); V = [Vector(pos) + M @ v.co for v in bm.verts]; V = V if alas is None else [Vector((p.x, p.y, max(p.z, pos[2] - alas + .02 * p.x * 0))) for p in V]; W = [(wfn(Vector(pos) + M @ v.co, M @ v.normal, _aduk(_aduk(C[0], C[1 % len(C)], .5 + 1.1 * _awut(*(v.co / U * 1.6 + o), 4)), C[2 % len(C)], max(0, 1.5 * _awut(*(v.co / U * 4 + o), 4)))) if wfn else _aduk(_aduk(C[0], C[1 % len(C)], .5 + 1.1 * _awut(*(v.co / U * 1.6 + o), 4)), C[2 % len(C)], max(0, 1.5 * _awut(*(v.co / U * 4 + o), 4))))[:3] for v in bm.verts]; F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
    k = _jala_np('bongkah', V, F, W, m or _mw('batu bongkah', .85, benjol=.5, frek=7, jarak=.05, bintik=.22, frek2=9)); return k
def _potong_x(o, x0, x1):
    """Memotong satu jala tepat di x0 dan x1, supaya isinya tidak masuk ke kotak sebelah."""
    bm = bmesh.new(); bm.from_mesh(o.data)
    for x, n in ((x0, (-1, 0, 0)), (x1, (1, 0, 0))): bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(x, 0, 0), plane_no=n, clear_outer=True)
    bm.to_mesh(o.data); bm.free(); return o
def _daun_gugur(daerah, n, b=3, u=(.5, .9), w=('#a8662c', '#8a4e22', '#c98a3a', '#6b3f20', '#b5772f', '#d9a548'), tinggi=None, m=None, tegak=.18):
    """Daun kering yang rebah menutupi tanah. daerah (x0, x1, y0, y1); tinggi(x, y) = permukaan tempatnya jatuh."""
    a = _acak(b); D = []
    for _ in range(n):
        x, y = a.uniform(*daerah[:2]), a.uniform(*daerah[2:]); z = tinggi(x, y) if tinggi else 0
        if z is None: continue
        q, L, c = a.uniform(0, 6.3), a.uniform(*u), a.choice(w); D.append(((x - L / 2 * cos(q), y - L / 2 * sin(q), z), (cos(q), sin(q), a.uniform(-.05, tegak * 1.6)), (a.gauss(0, tegak), a.gauss(0, tegak), 1), L, L * a.uniform(.42, .62), a.uniform(-.5, .9), a.uniform(-.1, .5), c, campur(c, '#f0cf84', a.uniform(0, .3))))
    return _daunan(D, m or _mw('daun gugur', .7, .1, .04, benjol=.3, frek=10, jarak=.02), 7, lambda t: sin(pi * min(1, t * .94 + .05) ** .78) ** .85)
def _terang_tanah(kuat=3.1, arah=(.62, .60, -.72), langit_=.62): langit([(-1, '#c4b8a6'), (0, '#eceff5'), (1, '#ffffff')], langit_); matahari(arah, kuat, '#fff1dc', 3)
def _tabur(R, a, daerah, ada=None, sela=.05, coba=60, boleh=None):
    """Menaruh lingkaran berjari-jari R (urut dari yang besar) di daerah (x0, x1, z0, z1) tanpa bertumpuk. ada: daftar (x, z, r) yang sudah terpasang. Mengembalikan daftar (x, z, r)."""
    x0, x1, z0, z1 = daerah; L = np.zeros((len(R) + len(ada or ()), 3)); n = 0; H = []
    for k in ada or (): L[n] = k; n += 1
    for r in R:
        for _ in range(coba):
            x, z = a.uniform(x0, x1), a.uniform(z0, z1)
            if boleh and not boleh(x, z, r): continue
            if n == 0 or np.min(np.hypot(L[:n, 0] - x, L[:n, 1] - z) - L[:n, 2]) > r + sela * a.uniform(.4, 1.6): L[n] = (x, z, r); n += 1; H.append((x, z, r)); break
    return H
def _cacing_utuh(P, r=.12, w=('#c0705f', '#e9a795'), n=16, gelang=(.27, .35)):
    """Cacing tanah utuh sepanjang titik-titik P (kepala di titik pertama): beruas, kedua ujungnya meruncing, ada gelang yang lebih pucat dekat kepala."""
    H = _halus3(P, n); k = len(H); L = sum((q - p).length for p, q in zip(H, H[1:])); c1, c2, c3 = warna(w[0]), warna(w[1]), warna('#eec3b0'); V, F, W = [], [], []; u = None; s = 0
    for i, p in enumerate(H):
        d = (H[min(i + 1, k - 1)] - H[max(i - 1, 0)]).normalized(); u = d.orthogonal().normalized() if u is None else (u - d * u.dot(d)).normalized(); v = d.cross(u); q = i / (k - 1); s += (H[i] - H[i - 1]).length if i else 0; o = .5 + .5 * cos(2 * pi * s / (r * .62)); g = gelang[0] < q < gelang[1]; e = r * min(1, (q / .10 + .03) ** .55, ((1 - q) / .07 + .02) ** .6) * (1.10 if g else .90 + .10 * o)
        for j in range(12): V.append(tuple(p + (u * cos(2 * pi * j / 12) + v * sin(2 * pi * j / 12)) * e)); W.append((c3 if g else _aduk(c1, c2, .25 + .7 * o))[:3])
    F = [(12 * i + j, 12 * i + (j + 1) % 12, 12 * i + 12 + (j + 1) % 12, 12 * i + 12 + j) for i in range(k - 1) for j in range(12)]; return _jala_np('cacing', V, F, W, _mw('kulit cacing utuh', .28, .6, .15))
def _jarak_garis(X, Z, P):
    """Jarak setiap titik larik ke garis patah P [(x, z)]."""
    d = np.full(X.shape, 99.)
    for (a, b), (c, e) in zip(P, P[1:]): t = np.clip(((X - a) * (c - a) + (Z - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2), 0, 1); d = np.minimum(d, np.hypot(X - a - t * (c - a), Z - b - t * (e - b)))
    return d
def _serpih(X, Z, b=0):
    """Bintik terang-gelap halus yang membuat tanah tampak berbutir."""
    return .16 * _fbm(X, Z, 5, 3, b) + .10 * _perlin(X * 17, Z * 17, b + 5)
HUMUS, REMAH_A, TANAH_B, LAPUK, BATU = ('#2f2219', '#3b2a1e', '#241a13'), ('#4a3324', '#5b402c', '#3a281c', '#69492f'), ('#9a5a38', '#ab6a42', '#874b2e', '#b97c50'), ('#b79a6e', '#c9af84', '#a0865f', '#8f7d64'), ('#7d7a74', '#8f8b84', '#6a6762')

# ---------- profil, gumpal, batu dan tanah, pori ----------
def _cabai_subur(x, y, z, H=4.4, b=1, D=None, buah=10):
    """Tanaman cabai sehat setinggi H: batangnya bercabang dua berulang-ulang, tajuknya rimbun, dan buah merahnya menggantung. Daunnya ditambahkan ke D untuk _daunan."""
    a = _acak(b); bt = mat('batang cabai subur', '#7aa04e', .6); hj = ('#2f7a33', '#3f8f3c', '#54a046', '#2a6a30'); U = []
    def daun(p, k, u=1):
        for _ in range(k): q = a.uniform(0, 6.3); w = a.choice(hj); L = H * a.uniform(.17, .25) * u; D.append((tuple(p), (cos(q), sin(q), a.uniform(-.25, .55)), (0, 0, 1), L, L * a.uniform(.40, .52), a.uniform(.4, 1.3), .30, w, campur(w, '#9fd06a', .40)))
    def cabang(p, d, L, r, n):
        q = p + d * L; antara(tuple(p), tuple(q), r, bt, r * .78, seg=10); [daun(p + d * L * t, 2 if n < 3 else 1) for t in (.5, .85)]
        if n == 0: daun(q, 5, .9); return
        U.append(q); k = a.uniform(0, 6.3); m = 3 if n == 3 else 2
        for i in range(m): e = k + 2 * pi * i / m + a.uniform(-.3, .3); cabang(q, (d * .55 + Vector((cos(e), sin(e), 0)) * a.uniform(.55, .80) + Vector((0, 0, .30))).normalized(), L * a.uniform(.66, .80), r * .72, n - 1)
    cabang(Vector((x, y, z - .05)), Vector((a.uniform(-.05, .05), 0, 1)).normalized(), H * .27, .036 * H ** .5, 3)
    for i in range(buah): c = U[1 + i % (len(U) - 1)] + Vector((a.uniform(-.10, .10) * H, -.10 * H * a.uniform(.5, 1.4), a.uniform(-.02, .06) * H)); l = H * a.uniform(.15, .20); w = '#4f9a3a' if i % 5 == 4 else '#d8281c'; pipa([c, c + Vector((.01, 0, -l * .4)), c + Vector((a.uniform(-.2, .2) * l, 0, -l))], .034 * H ** .5, mat('cabai ' + w, w, .22, lapis=.8), ujung=lambda t: 1.1 - .92 * t ** 1.6); antara(tuple(c), tuple(c + Vector((0, 0, .10 * l + .05))), .018 * H ** .5, bt, seg=8)
def _lapis_tanah(X, Z, H, b=0):
    """Muka dinding dengan horizon O, A, B, C, R. H: enam tinggi batas (larik atau angka) dari permukaan sampai dasar. Mengembalikan (tonjolan, warna, s); s = 0..5, bilangan bulatnya tepat di batas lapisan."""
    s = sum(np.clip((H[k] - Z) / (H[k] - H[k + 1]), 0, 1) for k in range(5)); n = _fbm(X, Z, .9, 4, b); W = _wnp(s + .10 * n * (s > .3), [(0, '#3a2a1d'), (.5, '#291d15'), (1, '#33241a'), (1.35, '#422e20'), (1.8, '#51392a'), (2.02, '#75482f'), (2.22, '#94593c'), (2.6, '#a0623f'), (2.92, '#a87049'), (3.1, '#ad8055'), (3.5, '#b08a5c'), (3.9, '#a58a66'), (4.03, '#86827b'), (5, '#76736e')])
    A = 1 - _lembut(1.8, 2.15, s); C = _lembut(2.86, 3.10, s) * (1 - _lembut(3.94, 4.03, s)); R = _lembut(3.94, 4.03, s); B = np.clip(1 - A - C - R, 0, 1); u, v = X + .35 * _fbm(X, Z, .6, 3, b + 3), Z + .35 * _fbm(X, Z, .6, 3, b + 4)
    f1, f2, i = _sel(u, v, 2.7, b); TA = .15 * (1 - 1.5 * f1) + .10 * _fbm(X, Z, 1.6, 4, b + 1)                                                   # remah
    g1, g2, j, jm = _sel(u, v, .60, b + 1, fy=.80, miring=True); h1, h2, k, km = _sel(u, v, 1.7, b + 2, miring=True); pB = _lembut(-.45, .35, _fbm(X, Z, .42, 3, b + 11)); rB = (1 - _lembut(.0, .07, g2 - g1)) * pB; rb = (1 - _lembut(.0, .12, h2 - h1)) * _lembut(-.2, .5, _fbm(X, Z, .8, 3, b + 12)); TB = .06 * j + .16 * jm + .04 * k + .09 * km + .09 * _fbm(X, Z, 1.2, 5, b + 2) - .17 * rB - .07 * rb      # gumpal bersudut
    p1, p2, l, lm = _sel(X + .16 * _fbm(X, Z, .8, 3, b + 3), Z + .16 * _fbm(X, Z, .8, 3, b + 4), .56, b + 5, fy=.74, miring=True); q1, q2, m, mm = _sel(X, Z, 1.35, b + 6, miring=True); st = _lembut(-.02, .02, l - (.62 - .50 * np.clip(s - 3, 0, 1))); sm = _lembut(-.02, .02, m - .60); rC = 1 - _lembut(.03, .22, p2 - p1); rc = 1 - _lembut(.02, .18, q2 - q1)
    TC = st * (.30 + .34 * lm + .05 * _fbm(X, Z, 1.6, 5, b + 3)) * (1 - rC ** 2) + (1 - st) * (sm * (.14 + .16 * mm) * (1 - rc ** 2) + .12 * _fbm(X, Z, 1.8, 4, b + 13))                                                      # batu lapuk di antara tanah
    r1, r2, o, om = _sel(X + .22 * _fbm(X, Z, .7, 3, b + 7), Z + .22 * _fbm(X, Z, .7, 3, b + 8), .19, b + 8, fy=.31, miring=True); rR = 1 - _lembut(.0, .022, r2 - r1); TR = .26 * o + .42 * om + .13 * _fbm(X, Z, .55, 6, b + 9) - .26 * rR                                    # batu retak
    T = A * TA + B * TB + C * TC + R * TR; W = _aduk_np(W, '#5a2f1d', B * (.50 * rB + .28 * rb)); W = _aduk_np(W, '#c08a60', B * .26 * _lembut(.6, 1, j)); bt = _wnp(l, [(0, '#8f8474'), (.5, '#b79a6e'), (.75, '#cbb287'), (1, '#a3937c')]); W = _aduk_np(W, bt * (1 + .22 * _fbm(X, Z, 2.2, 4, b + 14))[..., None], C * st * (1 - .8 * rC)); W = _aduk_np(W, _wnp(m, [(.6, '#9c8a72'), (1, '#c9b083')]), C * (1 - st) * sm * (1 - .8 * rc)); W = _aduk_np(W, '#6b4a30', C * (.55 * st * rC ** 2)); W = _aduk_np(W, '#45433f', R * .8 * rR); W = _aduk_np(W, '#9c9890', R * .55 * _lembut(.5, 1, o)); W = _aduk_np(W, '#8a7a66', R * .30 * _lembut(.1, .8, _fbm(X, Z, .5, 4, b + 15)))
    return T, W * (1 + _serpih(X, Z, b) + .10 * n)[..., None].clip(.35, 1.7), s
def t8_profil():
    """Dinding tanah 0-150 cm. 19 x 29 satuan (SVG 190 x 290), terisi sampai tepi kiri, kanan, dan bawah; bagian atasnya tembus. Permukaan y = 50; 1 cm = 1,6 satuan SVG. Batas lapisan (bergelombang paling banyak 4 satuan): O sampai y = 58, A sampai 90, B sampai 170, C sampai 242, R sampai 290.
    Rumput y 41-50. Cabai di x = 52 (puncaknya y = 10) dan x = 143 (y = 18). Lubang cacing: x 83-93, y 50-89, cacingnya sampai y = 72; lubang kosong x 18-32, y 50-82. Akar paling dalam y = 125."""
    a = _acak(4); zs = 9.5; at = lambda x: zs + .07 * _fbm(x, x * 0, .8, 3, 2); H = lambda x: [at(x), 8.7 + .10 * _fbm(x, x * 0, .5, 3, 3), 5.5 + .26 * _fbm(x, x * 0, .20, 4, 5), -2.5 + .30 * _fbm(x, x * 0, .22, 4, 7), -9.7 + .20 * _fbm(x, x * 0, .20, 4, 9) + .42 * (_sel(x, x * 0, .42, 5)[2] - .5), -14.6]; G = [[(p.x, p.z) for p in _halus3([(x, 0, z) for x, z in P], 5)] for P in ([(-.95, 9.7), (-1.10, 8.8), (-.66, 7.9), (-1.05, 7.0), (-.55, 6.2), (-.30, 5.75)], [(-7.9, 9.7), (-7.75, 8.9), (-7.20, 8.1), (-7.60, 7.3), (-7.05, 6.5), (-6.5, 6.35)])]
    def fn(X, Z):
        T, W, s = _lapis_tanah(X, Z, H(X)); T = T + .18 * _fbm(X, Z, .28, 3, 21)
        for P in G: d = _jarak_garis(X + .05 * _fbm(X, Z, 2, 2, 6), Z, P); q = 1 - _lembut(.18, .27, d); T = T * (1 - q) - .50 * q ** 2 + .07 * _lembut(.22, .29, d) * (1 - _lembut(.29, .44, d)); W = _aduk_np(W, '#1a110c', .9 * q); W = _aduk_np(W, '#6b4a33', .6 * _lembut(.24, .30, d) * (1 - _lembut(.30, .42, d)))
        return T, W
    m = _mw('dinding profil', .95, benjol=.55, frek=9, jarak=.05, bintik=.25, frek2=7); muka = _dinding(-9.55, 9.55, at, -14.6, fn, m, .045)
    # remah gelap di O dan A, bongkah kecil di B, batu lapuk di C
    r = np.random.default_rng(3); rm = _mw('remah', .95, benjol=.4, frek=14, jarak=.03); n = 2600; x = r.uniform(-9.5, 9.5, n); z = zs - .15 - 3.9 * r.random(n) ** .9; R = .035 + .11 * r.random(n) ** 3; P = np.array([(p, muka(p, q) - .3 * k, q) for p, q, k in zip(x, z, R)]); _sebar(_bentuk_remah(16, 2, .6), P, R, _palet(n, REMAH_A, 2) * np.clip(.62 + .10 * (zs - z), .6, 1)[:, None], rm)
    n = 520; x = r.uniform(-9.5, 9.5, n); z = r.uniform(-2.4, 5.0, n); R = .04 + .16 * r.random(n) ** 4; P = np.array([(p, muka(p, q) - .25 * k, q) for p, q, k in zip(x, z, R)]); _sebar(_bentuk_pecah(12, 12, .08), P, R, _palet(n, TANAH_B, 4), rm, licin=False)
    n = 210; x = r.uniform(-9.5, 9.5, n); z = -2.6 - 7.0 * r.random(n) ** .8; R = .10 + .42 * r.random(n) ** 2.2 * (.5 + .5 * (-2.6 - z) / 7); P = np.array([(p, muka(p, q) - .15 * k, q) for p, q, k in zip(x, z, R)]); _sebar(_bentuk_pecah(14, 13, .10, (1, .7, .72)), P, R, _palet(n, LAPUK, 6), _mw('batu lapuk', .9, benjol=.6, frek=10, jarak=.04, bintik=.2, frek2=14), licin=False)
    # akar: tebal dan rapat di A, menipis di B, hampir hilang di C
    D = []; [(_akar(D, (x0 + a.uniform(-.1, .1), 0, zs - .05), (sd, 0, -1), L, k, a, muka, 18, .26, .10, .55, tingkat=2)) for x0 in (-4.3, 4.8) for sd, L, k in ((.05, 9.6, .105), (-.9, 6.2, .062), (.9, 6.4, .060), (-.4, 7.2, .055), (.45, 6.6, .055), (-1.8, 4.2, .045), (1.8, 4.4, .045))]
    for i in range(120): L = min(9.5, .8 + a.expovariate(1 / 2.0)); _akar(D, (a.uniform(-9.4, 9.4), 0, zs - .05), (a.uniform(-.5, .5), 0, -1), L, a.uniform(.016, .032), a, muka, 12, .24, .12, .12, tingkat=1)
    _pembuluh(D, _mw('akar', .8, benjol=.2, frek=20, jarak=.01)); _cacing_utuh([(-1.02, muka(-1.02, 8.75) - .12, 8.9), (-.98, muka(-.95, 8.4) - .15, 8.45), (-.74, muka(-.74, 7.9) - .15, 7.9), (-.90, muka(-.9, 7.3) - .15, 7.3), (-.96, muka(-.96, 6.95) - .10, 6.95)], .135)
    # serasah di lapisan O, rumput, dan cabai
    S = []
    for _ in range(330): x = a.uniform(-9.5, 9.5); z = zs - .02 - .70 * a.random(); q = a.uniform(-.5, .5) + (pi if a.random() < .5 else 0); c = a.choice(('#7a4c2a', '#5b3820', '#94622f', '#a87a3e', '#442b1a')); S.append(((x, muka(x, z) - .03, z), (cos(q), -.25, sin(q) * .6), (a.uniform(-.2, .2), -.9, 1), a.uniform(.35, .75), a.uniform(.16, .30), a.uniform(-.4, 1.0), a.uniform(0, .5), c, campur(c, '#d9b06a', .25)))
    _daunan(S, _mw('serasah', .75, benjol=.3, frek=10, jarak=.02), 5); [antara((x, muka(x, z) - .05, z), (x + L * cos(q), muka(x, z) - .10, z + L * sin(q)), k, mat('ranting', '#6d4c30', .85, benjol=.4, frek=12), k * .7, 8) for x, z, L, q, k in [(a.uniform(-9.4, 9), zs - .1 - .5 * a.random(), a.uniform(.5, 1.3), a.uniform(-.25, .25), a.uniform(.03, .055)) for _ in range(30)]]
    _rumput((-9.5, 9.5, -.10, 2.4), 3000, ('#6fa544', '#86bb52', '#5a9140', '#9fcb62'), (.45, 1.25), .050, lambda x, y: float(at(np.array(x))) - .08, 5, .7, _mw('rumput profil', .6, sss=.08), .42); D = []; [_cabai_subur(x, .45, zs - .05, h, b, D, k) for x, h, b, k in ((-4.3, 5.9, 4, 11), (4.8, 4.9, 9, 8))]; _daunan(D, _mw('daun cabai segar', .42, .3, .08), 7)
    _terang_tanah(3.2); kamera_datar(29, 0); return dict(tembus=True, terang=.12)
def _gunduk(x, y, z, r, h, u, v, puncak=1.7):
    """Titik di permukaan gundukan bundar: u = arah (radian), v = 0 di puncak sampai 1 di kaki."""
    return x + r * v * cos(u), y + r * .8 * v * sin(u), z + h * max(0, 1 - v ** puncak)
def _isi_gunduk(x, y, z, r, h, w, puncak=1.7): return lembar(lambda i, j: _gunduk(x, y, z, r, h, 2 * pi * i, j, puncak), 60, 16, mat('isi gunduk ' + w, w, .95, benjol=.6, frek=5, jarak=.06))
def _tumpuk(n, x, y, z, r, h, a, Rr, dalam=.35, puncak=1.7):
    """n butir berjari-jari Rr() yang menutupi gundukan; mengembalikan (P, R)."""
    P, R = [], []
    for _ in range(n): k = Rr(); u, v = a.uniform(0, 6.3), a.random() ** .55; q = _gunduk(x, y, z, r - k * .5, h - k * .6, u, v, puncak); P.append((q[0], q[1], max(z + k * .55, q[2] - k * dalam * a.random()))); R.append(k)
    return P, R
def t8_gumpal():
    """Contoh tanah dari tiap lapisan, 45 x 7 satuan; lima kotak @ 9 x 7 (90 x 70 SVG), alasnya di y = 61. Urutannya O (daun membusuk), A (remah hitam berakar), B (gumpal merah bersudut), C (pecahan batu lapuk), R (batu utuh)."""
    a = _acak(5); X = _kotak_sel(5, 9); z = -2.45; rm = _mw('remah contoh', .95, benjol=.6, frek=9, jarak=.05, bintik=.2, frek2=8)
    # O
    P, R = _tumpuk(900, X[0], 0, z, 3.7, 1.9, a, lambda: a.uniform(.08, .26)); _isi_gunduk(X[0], 0, z, 3.45, 1.7, '#2a1d14'); _sebar(_bentuk_remah(12, 2, .6), P, R, _palet(len(P), HUMUS, 1), rm); D = []
    for _ in range(115):
        u, v = a.uniform(0, 6.3), a.random() ** .6 * .98; p = _gunduk(X[0], 0, z, 3.6, 2.15, u, v); q = a.uniform(0, 6.3); c = a.choice(('#6e4526', '#8c5a2d', '#a97638', '#523320', '#7d4e2b', '#b98a45')); L = a.uniform(1.0, 1.9); D.append(((p[0] - .4 * L * cos(q), p[1] - .4 * L * sin(q), p[2] + .08), (cos(q), sin(q), a.uniform(-.1, .35)), (.55 * cos(u) * v, .55 * sin(u) * v, 1), L, L * a.uniform(.42, .58), a.uniform(-.3, 1.1), a.uniform(0, .5), c, campur(c, '#3a2416', a.uniform(0, .5))))
    _daunan(D, _mw('daun busuk', .75, .05, benjol=.5, frek=5, jarak=.04), 8); [antara(_gunduk(X[0], 0, z + .15, 3.4, 2.1, u, v), tuple(Vector(_gunduk(X[0], 0, z + .25, 3.4, 2.1, u, v)) + Vector((L * cos(q), L * sin(q), .25))), k, mat('ranting O', '#7a5637', .85, benjol=.5, frek=6), k * .6, 10) for u, v, q, L, k in [(a.uniform(3.5, 6), a.uniform(.2, .8), a.uniform(0, 6.3), a.uniform(1.2, 2.2), a.uniform(.05, .10)) for _ in range(9)]]
    # A
    P, R = _tumpuk(2300, X[1], 0, z, 3.8, 2.9, a, lambda: .09 + .36 * a.random() ** 3); _isi_gunduk(X[1], 0, z, 3.55, 2.6, '#2f2118'); _sebar(_bentuk_remah(16, 2, .7), P, R, _palet(len(P), REMAH_A, 2), rm); D = []
    for _ in range(26): u, v = a.uniform(3.3, 6.1), a.uniform(.05, .85); p = Vector(_gunduk(X[1], 0, z + .1, 3.7, 2.95, u, v)); _akar(D, p, (cos(u), sin(u) * .8, a.uniform(-.1, .5)), a.uniform(.9, 2.0), a.uniform(.035, .06), a, None, 9, .25, .16, .25, tingkat=1)
    _pembuluh(D, _mw('akar contoh', .8))
    # B
    for i, (dx, dy, dz, u, q) in enumerate(((-2.30, .1, .88, (1.60, 1.35, 1.18), .3), (.20, -.35, .96, (1.55, 1.3, 1.28), 1.1), (2.50, .15, .84, (1.50, 1.3, 1.12), 2.2), (-1.05, .45, 2.28, (1.45, 1.2, 1.08), .8), (1.42, .35, 2.24, (1.40, 1.2, 1.10), 1.9), (.18, .4, 3.62, (1.12, 1.0, .86), .4))): _bongkah((X[2] + dx, dy, z + dz), u, ('#9c5c3c', '#84492f', '#b0744c'), 11 + i, 18, .08, .060, 2.6, rm, (.1 * i, .15, q), 4, alas=.92 if dz < 1 else None)
    P, R = [], []
    for _ in range(150): u, v = a.uniform(0, 6.3), a.uniform(.55, 1.0); k = .07 + .26 * a.random() ** 2.5; P.append((X[2] + 3.9 * v * cos(u), 2.6 * v * sin(u) - .3, z + k * .5)); R.append(k)
    _sebar(_bentuk_pecah(10, 12, .08), P, R, _palet(150, TANAH_B, 3), rm, licin=False)
    # C
    bl = _mw('batu lapuk contoh', .92, benjol=.7, frek=6, jarak=.06, bintik=.25, frek2=9); P, R = _tumpuk(1300, X[3], 0, z, 3.9, 1.5, a, lambda: a.uniform(.06, .20)); _isi_gunduk(X[3], 0, z, 3.65, 1.2, '#8d6e4a'); _sebar(_bentuk_pecah(12, 11, .08), P, R, _palet(len(P), ('#a88a5e', '#8f7149', '#c0a576'), 4), rm, licin=False)
    for i, (dx, dy, dz, u, q) in enumerate(((-2.45, -.5, .80, (1.30, 1.05, .92), .4), (-.35, -1.0, .98, (1.50, 1.1, 1.05), 1.4), (2.05, -.6, .84, (1.40, 1.1, .95), 2.6), (-1.45, .4, 1.92, (1.30, 1.0, .92), .2), (.95, .2, 2.05, (1.38, 1.05, .95), 1.0), (3.35, -.9, .42, (.70, .6, .50), 2), (-.20, .3, 2.98, (1.0, .8, .70), 2.4))): _bongkah((X[3] + dx, dy, z + dz), u, ('#b99d70', '#9a8462', '#cdb58a'), 31 + i, 17, .07, .05, 2.6, bl, (.12 * i, .2, q), 4)
    # R
    _bongkah((X[4], 0, z + 2.0), (3.75, 2.7, 2.75), ('#87847d', '#6f6c68', '#a29e96'), 52, 20, .05, .022, 3.0, _mw('batu utuh', .8, .05, benjol=.6, frek=5, jarak=.06, bintik=.28, frek2=7), (.05, .06, .5), 5, alas=1.95)
    _terang_tanah(3.0, (.55, .75, -.85)); lampu((-14, -18, 14), 1500, 9, '#ffffff', (0, 0, 0)); kamera_datar(45, 12); return dict(tembus=True, terang=.18)
def t8_batu_tanah():
    """Tiga muka potongan yang terisi penuh, 96 x 19 satuan; tiga kotak @ 32 x 19 (320 x 190 SVG): lava keras kelabu tua dengan retakan dan lubang gelembung; abu gunung api kelabu muda berlapis dengan batu apung; tanah, gelap di 41 satuan teratas lalu cokelat merah. Kalau dipotong per kotak, ambil 1 satuan lebih ke dalam dari tepinya."""
    r = np.random.default_rng(6); u = .05
    # lava
    V = [(x, z, k) for x, z, k in zip(r.uniform(-48, -16, 620), r.uniform(-9.5, 9.5, 620), np.clip(.07 * np.exp(r.normal(0, .75, 620)), .05, .42))]
    def lava(X, Z):
        a, b, c, d = _sel(X + .3 * _fbm(X, Z, .5, 3, 2), Z + .3 * _fbm(X, Z, .5, 3, 3), .17, 4, fy=.22, miring=True); e, f, g, h = _sel(X, Z, .55, 5, miring=True); R1 = 1 - _lembut(0, .022, b - a); R2 = (1 - _lembut(0, .05, f - e)) * _lembut(.1, .6, _fbm(X, Z, .22, 3, 7)); T = .55 * d + .22 * c + .10 * h * _lembut(-.3, .5, _fbm(X, Z, .3, 2, 8)) + .16 * _fbm(X, Z, .5, 6, 6) - .34 * R1 - .10 * R2; W = _wnp(.5 + .55 * _fbm(X, Z, .35, 5, 9) + .25 * (c - .5), [(0, '#444345'), (.5, '#626063'), (1, '#838083')]); W = _aduk_np(W, '#242326', .9 * R1 + .4 * R2); W = _aduk_np(W, '#7a5a48', .42 * _lembut(.12, 0, b - a) * _lembut(-.1, .5, _fbm(X, Z, .4, 3, 10)))
        x0, dx, z1, dz = X[0, 0], X[0, 1] - X[0, 0], Z[0, 0], Z[0, 0] - Z[1, 0]
        for x, z, k in V:
            i0, i1 = max(int((x - 1.3 * k - x0) / dx), 0), int((x + 1.3 * k - x0) / dx) + 2; j0, j1 = max(int((z1 - z - 1.3 * k) / dz), 0), int((z1 - z + 1.3 * k) / dz) + 2; A, B = X[j0:j1, i0:i1], Z[j0:j1, i0:i1]
            if A.size: q = np.clip(1 - np.hypot((A - x) / k, (B - z) / (k * .8)) ** 2, 0, 1) ** .5; T[j0:j1, i0:i1] -= .85 * k * q; W[j0:j1, i0:i1] *= (1 - .55 * q)[..., None]
        return T, W * (1 + _serpih(X, Z, 3))[..., None]
    _dinding(-48, -16, 9.55, -9.55, lava, _mw('lava', .8, .08, benjol=.5, frek=7, jarak=.05, bintik=.22, frek2=9), u)
    # abu gunung api berlapis
    B = [9.8]
    while B[-1] > -10: B.append(B[-1] - r.uniform(.45, 2.6))
    K = np.array([warna(c)[:3] for c in ('#b5afa5', '#c9c3b8', '#9d978e', '#d6d1c6', '#aaa49a', '#8d8780', '#c0b9ad')]); pilih = r.integers(7, size=len(B)); kasar = r.random(len(B))
    def abu(X, Z):
        v = Z + .30 * _fbm(X, 0 * X, .10, 3, 2) + .05 * _fbm(X, Z, .7, 3, 3); i = np.clip(np.searchsorted(-np.array(B), -v) - 1, 0, len(B) - 2); q = (np.array(B)[i] - v) / (np.array(B)[i] - np.array(B)[i + 1]); W = K[pilih[i]] * (1.04 - .16 * q)[..., None]; g = kasar[i]; T = .12 * g + .10 * _fbm(X, Z, 1.4, 5, 4) * (.5 + g) + .05 * _lembut(.0, .12, q) + .12 * _fbm(X, Z, .22, 3, 5); W = _aduk_np(W, '#6f6a64', .55 * (1 - _lembut(0, .05, np.minimum(q, 1 - q))) * (g > .4)); return T, W * (1 + 1.3 * _serpih(X, Z, 5) * (.6 + g))[..., None]
    muka = _dinding(-16, 16, 9.55, -9.55, abu, _mw('abu berlapis', .97, benjol=.5, frek=12, jarak=.04, bintik=.18, frek2=12), u); n = 760; x = r.uniform(-15.9, 15.9, n); z = r.uniform(-9.5, 9.5, n); i = np.clip(np.searchsorted(-np.array(B), -z) - 1, 0, len(B) - 2); ok = r.random(n) < .15 + 1.1 * kasar[i] ** 2; x, z = x[ok], z[ok]; n = len(x); R = np.clip(.10 * np.exp(r.normal(.2, .62, n)), .06, .62); R = np.minimum(R, 15.9 - np.abs(x)); P = [(p, muka(p, q) - .25 * k, q) for p, q, k in zip(x, z, R)]; _sebar(_bentuk_remah(16, 3, .5, 1.6, (1, .8, .78)), P, R, _palet(n, ('#efe9db', '#ded6c4', '#f5f1e6', '#cfc6b3'), 4), _mw('batu apung', .95, benjol=.9, frek=9, jarak=.05, bintik=.25, frek2=16)); n = 260; x = r.uniform(-15.8, 15.8, n); z = r.uniform(-9.5, 9.5, n); R = r.uniform(.04, .15, n); _sebar(_bentuk_pecah(8, 11, .06), [(p, muka(p, q) - .2 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, ('#4a474a', '#6a6664', '#7d4f3f'), 5), _mw('kerikil lava', .85), licin=False)
    # tanah
    def tanah(X, Z): H = [9.6, 9.5, 5.4 + .5 * _fbm(X, 0 * X, .12, 4, 5), -13., -14., -15.]; T, W, s = _lapis_tanah(X, Z, H, 40); W = _aduk_np(W, '#b0754a', .5 * _lembut(-1, -9.5, Z)); return T + .16 * _fbm(X, Z, .2, 3, 6), W
    rm = _mw('remah', .95, benjol=.45, frek=12, jarak=.035, bintik=.2, frek2=9); muka = _dinding(16, 48, 9.55, -9.55, tanah, rm, u); n = 3600; x = r.uniform(16.1, 47.9, n); z = 9.5 - 4.6 * r.random(n) ** .9; R = .04 + .13 * r.random(n) ** 3; _sebar(_bentuk_remah(16, 2, .6), [(p, muka(p, q) - .3 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, REMAH_A, 2) * np.clip(.70 + .08 * (9.5 - z), .7, 1.05)[:, None], rm); n = 900; x = r.uniform(16.2, 47.8, n); z = r.uniform(-9.5, 4.8, n); R = .04 + .16 * r.random(n) ** 4; _sebar(_bentuk_pecah(12, 12, .08), [(p, muka(p, q) - .25 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, TANAH_B, 4), rm, licin=False)
    a = _acak(8); D = []; [_akar(D, (a.uniform(16.4, 47.6), 0, 9.5), (a.uniform(-.5, .5), 0, -1), min(8, .7 + a.expovariate(1 / 1.7)), a.uniform(.016, .036), a, muka, 11, .28, .10, .15, w=('#c9ae84', '#94754f'), tingkat=1) for _ in range(76)]; D = [d for d in D if all(16.02 < p[0] < 47.98 for p in d[0])]; _pembuluh(D, _mw('akar', .8))
    _terang_tanah(3.1); kamera_datar(96, 0); return dict(tembus=True, terang=.12)
def t8_pori():
    """Tiga kotak @ 12 x 12 satuan (120 x 120 SVG) yang terisi penuh sampai tepi, seluruhnya 36 x 12: pasir, lempung, liat. Ruang di antara butirnya tembus pandang, jadi air bisa digambar di belakang gambar ini."""
    a = _acak(9)
    # pasir: butir besar membulat dengan ruang lebar
    L = _tabur([a.uniform(1.25, 1.75) for _ in range(26)] + [a.uniform(.8, 1.1) for _ in range(26)] + [a.uniform(.45, .7) for _ in range(20)], a, (-19.2, -4.8, -7.2, 7.2), sela=.16, coba=300); ps = _mw('butir pasir', .40, .30, .14, benjol=.5, frek=2.2, jarak=.07, bintik=.16, frek2=3.4); PS = ('#eed9a6', '#dcc08a', '#cfae74', '#f3e7c4', '#d9b78c', '#c6b49a'); o = _sebar(_bentuk_remah(14, 4, .26, 1.25, (1, .95, .92), 5), [(x, a.uniform(-.3, .3), z) for x, z, r in L], [r * 1.08 for x, z, r in L], _palet(len(L), PS, 3), ps); _potong_x(o, -18, -6.0)
    # lempung: gumpalan remah dari butir pasir, debu, liat, dan humus; ruang besar di antara gumpalan, lubang kecil di dalamnya
    G = _tabur([a.uniform(2.3, 2.8) for _ in range(6)] + [a.uniform(1.4, 1.9) for _ in range(14)] + [a.uniform(.7, 1.1) for _ in range(20)], a, (-7.2, 7.2, -7.2, 7.2), sela=.30, coba=900); dalam = lambda x, z, r: any(math.hypot(x - u, z - v) + r < q * (1.0 + .22 * _de(math.atan2(z - v, x - u) * 1.6, q)) for u, v, q in G)
    S = _tabur([a.uniform(.55, .85) for _ in range(30)] + [a.uniform(.30, .48) for _ in range(70)], a, (-7, 7, -7, 7), sela=.05, coba=90, boleh=dalam); O = _tabur([a.uniform(.13, .24) for _ in range(130)], a, (-7, 7, -7, 7), S, .02, 30, lambda x, z, r: dalam(x, z, r + .16)); bebas = np.array(O); K = []
    while len(K) < 5200:
        x, z, r = a.uniform(-7, 7), a.uniform(-7, 7), .06 + .15 * a.random() ** 2
        if dalam(x, z, r) and np.min(np.hypot(bebas[:, 0] - x, bebas[:, 1] - z) - bebas[:, 2]) > r * .75: K.append((x, z, r))
    o = _sebar(_bentuk_remah(12, 3, .30, 1.25, (1, .95, .9), 6), [(x, a.uniform(-.35, -.1), z) for x, z, r in S], [r * 1.08 for x, z, r in S], _palet(len(S), PS, 4), ps); _potong_x(o, -6, 6); o = _sebar(_bentuk_remah(14, 2, .6, 1.3, (1.1, .95, .8), 8), [(x, a.uniform(-.1, .45), z) for x, z, r in K], [r * 1.1 for x, z, r in K], _palet(len(K), ('#8f5a40', '#7a4a33', '#a56c4c', '#5a3a28', '#b49a78', '#442d20'), 5), _mw('remah lempung', .85, benjol=.4, frek=9, jarak=.03)); _potong_x(o, -6, 6)
    # liat: lempeng tipis yang bertumpuk rapat, searah dalam tiap kelompok, dengan sangat banyak celah sempit
    N = _tabur([1.05] * 46, a, (4.8, 19.2, -7.2, 7.2), sela=.1, coba=400); C = np.array([(x, z) for x, z, r in N]); Q = [a.uniform(0, pi) for _ in N]; V, F, W = [], [], []; w = _palet(4000, ('#a5634a', '#b87257', '#93533b', '#c98a6c', '#8a4c36', '#b0694e'), 6); n = 0; ny = 9
    for i, (x, z, _) in enumerate(N):
        q = Q[i]; d, e = Vector((cos(q), sin(q))), Vector((-sin(q), cos(q)))
        for k in range(-9, 10):
            s0 = None; h = k * .285 + a.uniform(-.03, .03); T = [t * .08 - 2.4 for t in range(61)]; milik = [int(np.argmin(np.hypot(C[:, 0] - (x + d.x * t + e.x * h), C[:, 1] - (z + d.y * t + e.y * h)))) == i for t in T]
            if not any(milik): continue
            t0, t1 = T[milik.index(True)] + .05, T[len(T) - 1 - milik[::-1].index(True)] - .05
            while t1 - t0 > .22:
                L = min(t1 - t0, a.uniform(.8, 2.1)); L = t1 - t0 if t1 - t0 - L < .3 else L; b_, y0, tb, ml = a.uniform(-.07, .07), a.uniform(-.25, .25), a.uniform(.060, .085), a.uniform(-.16, .16); i0 = n
                for j in range(ny):
                    u = j / (ny - 1); c = t0 + L * u; f = b_ * (4 * (u - .5) ** 2 - .4) + .02 * sin(9 * c + k); g = tb * min(1, .45 + 5 * min(u, 1 - u))
                    for yy, zz in ((-.42, -.6), (-.36, -1), (.36, -1), (.42, 0), (.36, 1), (-.36, 1), (-.42, .6)): p = h + f + g * zz + ml * yy; V.append((x + d.x * c + e.x * p, y0 + yy, z + d.y * c + e.y * p)); W.append(w[(i * 41 + k * 7 + int(t0 * 9)) % 4000])
                F += [(i0 + 7 * j + o_, i0 + 7 * j + (o_ + 1) % 7, i0 + 7 * j + 7 + (o_ + 1) % 7, i0 + 7 * j + 7 + o_) for j in range(ny - 1) for o_ in range(7)]; n += 7 * ny; t0 += L + a.uniform(.06, .12)
    o = _jala_np('lempeng liat', V, F, W, _mw('lempeng liat', .55, .2, benjol=.3, frek=5, jarak=.03)); o.data.set_sharp_from_angle(angle=rad(50)); _potong_x(o, 6.0, 18)
    _terang(2.6); lampu((-10, -20, 14), 1400, 8, '#fff6e6', (0, 0, 0)); kamera_datar(36, 0); return dict(tembus=True, terang=.15)

# ---------- jagung, sawit, kayu ----------
def _daun_jagung(D, p, az, a0, L, w, lk, wr, b=1, ruas=32, kol=10, lipat=.34, ombak=.035, puntir=0):
    """Sehelai daun jagung, ditambahkan ke D = [[], [], []] (daftar larik V, F, W) untuk _pasang_daun. az: arah mendatarnya; a0: sudut pangkalnya dari garis tegak; lk: tambahan sudut sampai ujung (makin besar makin terkulai); wr(t, u) -> warna linear (…, 3), dengan t = 0 (pangkal) sampai 1 (ujung) dan u = -1..1 melintang daun."""
    t = np.linspace(0, 1, ruas + 1); a = a0 + lk * t ** 1.35; dx, dz = np.sin(a), np.cos(a); h = L / ruas; X = np.concatenate([[0], np.cumsum((dx[1:] + dx[:-1]) / 2)]) * h; Z = np.concatenate([[0], np.cumsum((dz[1:] + dz[:-1]) / 2)]) * h; u = np.linspace(-1, 1, kol + 1); T, U = np.meshgrid(t, u, indexing='ij'); g = w / 2 * np.minimum(1, .42 + 3.4 * T) * np.clip(1 - T ** 2.6, 0, 1) ** .75 + .002
    fz = lipat * np.abs(U) * g * (1 - .5 * T) + ombak * w * U * np.sin(T * 8.5 + b * 1.7) * T; pt = puntir * (.45 + .55 * T); s = U * g; sx, sn = s * np.cos(pt) - fz * np.sin(pt), s * np.sin(pt) + fz * np.cos(pt); nx, nz = -dz[:, None], dx[:, None]   # normal di bidang daun, menghadap ke atas
    ax, ay = cos(az), sin(az); r = X[:, None] + nx * sn; V = np.stack([p[0] + r * ax - sx * ay, p[1] + r * ay + sx * ax, p[2] + Z[:, None] + nz * sn], -1).reshape(-1, 3); i = (np.arange(ruas)[:, None] * (kol + 1) + np.arange(kol)).ravel(); i0 = sum(len(q) for q in D[0]); D[0].append(V); D[1].append(np.stack([i, i + 1, i + kol + 2, i + kol + 1], -1) + i0); D[2].append(np.asarray(wr(T, U)).reshape(-1, 3))
def _pasang_daun(D, m=None): return _jala_np('daun jagung', np.concatenate(D[0]), np.concatenate(D[1]), np.concatenate(D[2]), m or _mw('daun jagung', .45, .25, .08, benjol=.15, frek=20, jarak=.01))
def _hijau_daun(a='#3f8a38', b='#6fae4a', tulang='#b9d68a'):
    """Warna daun sehat: hijau dengan tulang tengah yang pucat dan urat sejajar yang halus."""
    A, B, C = [np.array(warna(c)[:3]) for c in (a, b, tulang)]; return lambda T, U: _aduk_np(A * (1 - T[..., None]) + B * T[..., None], C, np.maximum(.85 * (np.abs(U) < .11), .16 * (np.sin(U * 24) > .3)))
def _jagung(D, S, x, y, z, H, b=1, n=9, wr=None, w=None, az=.25, L=None, malai=True, tongkol=1, batang=('#6f9f45', '#94bd5e'), tebal=1, mulai=.10, sampai=.78, lk=(1.5, 2.2), a0=.55, acak=.30):
    """Tanaman jagung setinggi H. Daunnya berselang-seling di dua sisi. wr(i, n) -> fungsi warna daun ke-i dari bawah. D untuk _pasang_daun, S untuk _pembuluh."""
    a = _acak(b); wr = wr or (lambda i, n: _hijau_daun()); r = .020 * H ** .85 * tebal; c1, c2 = warna(batang[0]), warna(batang[1]); K = 28; g = a.uniform(-.02, .02); ht = H * (sampai + .02 if not malai else .84); q = lambda t: Vector((x + g * H * sin(3 * t), y, z + ht * t)); ru = .10; S.append(([tuple(q(i / K)) for i in range(K + 1)], [r * (1 - .62 * i / K) * (1.0 + .10 * (i % 3 == 0)) for i in range(K + 1)], c1, c2)); L = L or .56 * H; w = w or .088 * H
    for i in range(n):
        t = mulai + (sampai - mulai) * (i / max(1, n - 1)); k = 1 - abs(i / max(1, n - 1) - .48) * 1.15; p = q(min(1, t * H / ht)); _daun_jagung(D, tuple(p), az + pi * (i % 2) + a.uniform(-acak, acak), a0 * a.uniform(.8, 1.15) * (1 - .35 * i / n), L * (.58 + .52 * k) * a.uniform(.93, 1.07), w * (.72 + .36 * k), a.uniform(*lk) * (1 - .30 * i / n), wr(i, n), b * 7 + i, puntir=a.uniform(.55, 1.05) * (1 if i % 2 == 0 else -1)); c = q(max(0, min(1, (t - .07) * H / ht))); S.append(([tuple(c), tuple(c.lerp(p, .6)), tuple(p + Vector((0, 0, .02)))], [r * 1.12, r * 1.20, r * 1.02], c1, c2))
    if malai:
        T = q(1); y1, y2 = warna('#c99a3e'), warna('#ecc868')
        for i in range(9): k = a.uniform(0, 6.3); l = H * a.uniform(.12, .18) * (1.2 if i == 0 else 1); e = Vector((cos(k) * (.05 if i == 0 else .55), sin(k) * (.05 if i == 0 else .55), 1)).normalized(); P = [T + e * l * j / 8 + Vector((cos(k), sin(k), -.35)) * (l * .55 * (j / 8) ** 2 if i else 0) for j in range(9)]; S.append(([tuple(p) for p in P], [.0085 * H * (1.35 if j % 2 else .8) * (1 - .5 * j / 8) for j in range(9)], y1, y2))
        S.append(([tuple(q(.98)), tuple(T + Vector((0, 0, .03 * H)))], [r * .5, r * .35], c2, y1))
    for i in range(tongkol): t = .46 + .11 * i; p = q(t); s = -1 if i % 2 else 1; e = Vector((cos(az) * s * .42, -.18, 1)).normalized(); l = .175 * H; P = [p + e * l * j / 9 for j in range(10)]; S.append(([tuple(v) for v in P], [.029 * H * max(.18, sin(pi * (.14 + .80 * j / 9)) ** .7) for j in range(10)], warna('#7fb04c'), warna('#b7cf7c'))); [S.append(([tuple(P[-1] - e * .02 * H), tuple(P[-1] + e * .025 * H + Vector((cos(k), sin(k), .2)) * .018 * H), tuple(P[-1] + Vector((cos(k) * .035, sin(k) * .035, -.012)) * H)], [.0028 * H, .0024 * H, .0012 * H], warna('#a3552f'), warna('#7a3520'))) for k in [6.3 * j / 9 for j in range(9)]]
def _kayu_tua(p, q, r, b=1, w=('#543726', '#6d4b34', '#2c1c13'), isi=('#8a6040', '#5e3f29'), n=46, sisi=40, gerigi=.35):
    """Potongan kayu tua dari p ke q: kulitnya beralur, ujungnya patah dan memperlihatkan lingkaran tahun."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); L = (q - p).length; C = [warna(c) for c in w]; A, B = warna(isi[0]), warna(isi[1]); V, F, W = [], [], []; a = _acak(b); e1, e2 = u * a.uniform(-.06, .06), v * a.uniform(-.06, .06)
    def titik(t, k, m=1): s = 2 * pi * k / sisi; al = 1 + .05 * sin(9 * s + 4 * _de(t * L, b)) + .16 * _de(cos(s) * 1.3 + b, sin(s) * 1.3, t * L * .35) + .10 * _de(cos(s) * 5, sin(s) * 5, t * L * .5 + b) + .05 * _de(cos(s) * 11, sin(s) * 11, t * L * 1.6); g = L * t + (gerigi * r * _de(cos(s) * 2.2, sin(s) * 2.2, b * 3 + 9 * (t > .5)) if t in (0, 1) else 0); return p + d * g + (e1 + e2) * L * sin(pi * t) + (u * cos(s) + v * sin(s)) * r * al * m
    for i in range(n + 1):
        t = i / n
        for k in range(sisi): s = 2 * pi * k / sisi; V.append(tuple(titik(t, k))); W.append(_aduk(_aduk(C[0], C[1], .5 + 1.3 * _de(cos(s) * 4, sin(s) * 4, t * L * .5 + b)), C[2], max(0, 2.4 * _de(cos(s) * 9, sin(s) * 9, t * L * .4)))[:3])
    F = [(sisi * i + k, sisi * i + (k + 1) % sisi, sisi * i + sisi + (k + 1) % sisi, sisi * i + sisi + k) for i in range(n) for k in range(sisi)]
    for t, o in ((0, 1), (1, 0)):
        i0 = len(V); R = 9
        for j in range(R + 1):
            m = 1 - j / R
            for k in range(sisi): V.append(tuple(titik(t, k, max(m, .02)))); W.append(_aduk(A, B, .5 + .5 * sin(m * 26 + 3 * _de(k * .3, b)) if j else 1)[:3])
        F += [((i0 + sisi * j + k, i0 + sisi * j + (k + 1) % sisi, i0 + sisi * j + sisi + (k + 1) % sisi, i0 + sisi * j + sisi + k)[::-1 if o else 1]) for j in range(R) for k in range(sisi)]
    return _jala_np('kayu tua', V, F, W, _mw('kayu tua', .9, benjol=.5, frek=9, jarak=.03))
def _sawit(x, y, z, H=9.5, R=4.0, b=1, n=30, buah=4, gemuk=.085):
    """Pohon kelapa sawit setinggi H, tajuknya selebar 2 R: batang gemuk bersisik bekas pelepah, pelepah melengkung dengan anak daun terkulai, dan tandan buah jingga."""
    a = _acak(b); hb = H * .47; rb = gemuk * H; V = []; bt = _mw('batang sawit', .95, benjol=.8, frek=7, jarak=.05); bubut([(0, 0), (rb * 1.12, 0), (rb * 1.0, hb * .12), (rb * .92, hb * .6), (rb * 1.0, hb * .95), (rb * .7, hb * 1.12), (0, hb * 1.16)], mat('isi batang sawit', '#5a4531', .95), (x, y, z), seg=40); P, C = [], []
    for i in range(170): k = 2.39996 * i; h = hb * (.02 + 1.0 * i / 170); e = Vector((cos(k), sin(k), 0)); P.append((Vector((x, y, z + h)) + e * rb * .90, e)); C.append(_aduk(warna('#6d543b'), warna('#94775a'), a.random()))
    for (p, e), c in zip(P, C):   # pangkal pelepah
        s = Vector((-e.y, e.x, 0)); i0 = len(V); w, l = rb * .33, rb * .62; q = [p - s * w, p + s * w, p + s * w * .55 + e * l * .42 + Vector((0, 0, l)), p - s * w * .55 + e * l * .42 + Vector((0, 0, l)), p - s * w * .9 + Vector((0, 0, l * .9)), p + s * w * .9 + Vector((0, 0, l * .9))]; V.append((q, c))
    jalaV = [tuple(v) for q, _ in V for v in q]; jalaW = [tuple(_aduk(c, (0, 0, 0, 1), .55 if j < 2 else .1 if j < 4 else .5)[:3]) for q, c in V for j in range(6)]; jalaF = [f for i in range(len(V)) for f in ((6 * i, 6 * i + 1, 6 * i + 2), (6 * i, 6 * i + 2, 6 * i + 3), (6 * i + 3, 6 * i + 2, 6 * i + 5), (6 * i + 3, 6 * i + 5, 6 * i + 4), (6 * i, 6 * i + 3, 6 * i + 4), (6 * i + 1, 6 * i + 5, 6 * i + 2))]; _jala_np('sisik sawit', jalaV, jalaF, jalaW, bt, licin=False)
    K = Vector((x, y, z + hb * 1.04)); D, S = [], []
    for i in range(n):
        q = 2.39996 * i + a.uniform(-.1, .1); t0 = 1 - (i + .5) / n; e = Vector((cos(q), sin(q), 0)); naik = -.10 + 1.52 * t0 ** .75; L = R * (1.10 + .12 * t0) * a.uniform(.94, 1.04); T = []; d = (e * cos(naik) + Vector((0, 0, 1)) * sin(naik)); p = K + e * rb * .5; m = 22; lk = 1.05 + .42 * t0
        for j in range(m + 1): u = j / m; T.append(p.copy()); v = naik - lk * u ** 1.25; p = p + (e * cos(v) + Vector((0, 0, 1)) * sin(v)) * L / m
        S.append(([tuple(v) for v in T], [.040 * H * (1 - .85 * (j / m) ** .6) * .5 for j in range(m + 1)], warna('#8fae55'), warna('#a9c46a'))); s = Vector((-e.y, e.x, 0)); w0 = a.choice(('#3c7a31', '#4c8c39', '#5f9d44', '#2f6b2c'))
        for j in range(3, 60):
            u = j / 60; k = u * m; g = int(k); c = T[g].lerp(T[min(g + 1, m)], k - g); f = (T[min(g + 1, m)] - T[max(g - 1, 0)]).normalized(); l = R * .30 * sin(pi * (.10 + .84 * u)) ** .7
            for o in (-1, 1): h = (s * o * (.95 - .35 * u) + f * (.55 + .5 * u) + Vector((0, 0, a.uniform(-.10, .28)))).normalized(); D.append((tuple(c), tuple(h), (0, 0, 1), l * a.uniform(.88, 1.1), .030 * R, a.uniform(.7, 1.3), .5, w0, campur(w0, '#a8cc62', a.uniform(.15, .5))))
    _pembuluh(S, _mw('tangkai pelepah', .6, .1), 6); _daunan(D, _mw('anak daun sawit', .5, .25, .05), 4, lambda t: min(1, 3 * t + .45) * (1 - t ** 3) ** .7)
    for i in range(buah): q = (-2.05, -.95, -1.5, -2.7)[i % 4]; c = K + Vector((cos(q) * rb * .95, sin(q) * rb * .95, (-.035 - .03 * (i % 2)) * H)); r = .041 * H; P = [c + Vector((sin(f) * cos(g), sin(f) * sin(g), cos(f) * .95)) * r for f, g in [(math.acos(1 - 2 * (j + .5) / 60), 2.39996 * j) for j in range(60)]]; _sebar(_bentuk_remah(5, 2, .1, 1, (1, 1, 1.2)), P, [r * .30] * 60, _palet(60, ('#d9501e', '#b8301a', '#e8812c', '#7a1f16'), i), _mw('buah sawit', .3, .5)); bola(r * .9, c, mat('isi tandan', '#5a2415', .9), seg=16)

# ---------- gambut, gambut-benda, blok-tanah, kubus ----------
def t8_gambut():
    """Penampang kebun gambut, 36 x 17 satuan (SVG 360 x 170), terisi penuh kecuali paritnya. Gambut y 0-120 (1 m = 40 satuan), tanah mineral kelabu y 120-170 (batasnya bergelombang 3 satuan). Parit yang tembus pandang di x 285-345, dasarnya y = 60; gambar airnya di belakang gambar ini."""
    a = _acak(3); r = np.random.default_rng(4); x0, x1, zd = 10.5, 16.5, 2.5
    def fn(X, Z):
        u, v = X + .5 * _fbm(X, Z, .2, 3, 1), Z + .45 * _fbm(X, Z, .16, 3, 2); f = _fbm(u, v, .28, 6, 5, .6, 2.4); g = _fbm(X, Z, .9, 5, 6); t = (8.5 - Z) / 12; W = _wnp(t + .06 * g, [(0, '#5e4029'), (.12, '#4d3422'), (.35, '#3a281b'), (.75, '#2d1f16'), (1, '#291c14')]); W = _aduk_np(W, '#8a6442', .55 * _lembut(.25, .9, f)); W = _aduk_np(W, '#170f0a', .60 * _lembut(-.2, -.85, f)); T = .20 * f + .12 * g + .22 * _fbm(X, Z, .22, 3, 8)
        m = _lembut(-3.36, -3.66, Z - .26 * _fbm(X, 0 * X, .16, 4, 9) + .05 * g); M = _wnp(.5 + .60 * _fbm(X, Z, .30, 5, 11, .5, .55), [(0, '#6f6e6a'), (.5, '#85837d'), (1, '#9d9a92')]); M = _aduk_np(M, '#7c8890', .50 * _lembut(0, .7, _fbm(X, Z, .22, 3, 12))); M = _aduk_np(M, '#9a7552', .40 * _lembut(.40, .85, _fbm(X, Z, .6, 4, 13))); TM = .16 * _fbm(X, Z, .45, 6, 15) + .05 * _fbm(X, Z, 2.2, 4, 14); m3 = m[..., None]; return T * (1 - m) + TM * m, (W * (1 - m3) + M * m3) * (1 + _serpih(X, Z, 7))[..., None].clip(.4, 1.6)
    dg = _mw('dinding gambut', .95, benjol=.6, frek=8, jarak=.05, bintik=.25, frek2=7); M1, M2, M3 = _dinding(-18.05, x0, 8.6, -8.6, fn, dg), _dinding(x0, x1, lambda x: zd + .06 * _fbm(x, 0 * x, .8, 3, 3), -8.6, fn, dg), _dinding(x1, 18.05, 8.6, -8.6, fn, dg); muka = lambda x, z: (M1 if x < x0 else M2 if x < x1 else M3)(x, z); di_parit = lambda x, z, e=.0: x0 - e < x < x1 + e and z > zd - e
    # potongan kayu, tunggul, serat, dan akar
    for i, (x, z, q, L, k) in enumerate(((-13.2, 4.3, .10, 7.0, .52), (-5.2, -.9, -.13, 8.6, .72), (4.4, 5.6, .20, 6.0, .40), (-11.2, -2.4, .05, 5.4, .36), (6.6, -2.2, .11, 6.4, .55), (13.4, .4, -.08, 5.6, .46), (-3.6, 3.6, .32, 4.2, .28), (8.2, 2.9, -.35, 3.4, .24), (-16.2, 1.4, -.5, 3.6, .30))): y = muka(x, z) + .30 * k; d = Vector((cos(q), a.uniform(-.06, .06), sin(q))) * L / 2; c = Vector((x, y, z)); _kayu_tua(tuple(c - d), tuple(c + d), k, 20 + i, (('#543726', '#6d4b34', '#2c1c13'), ('#60402b', '#7c583c', '#35221a'), ('#4a3223', '#644630', '#281a12'))[i % 3])
    for i, (x, z, k) in enumerate(((-15.6, -1.0, .78), (.9, 2.1, .92), (17.3, 3.7, .50), (-8.2, 6.6, .50), (8.9, .6, .42), (-8.6, 1.7, .34), (3.6, -.6, .30))): _kayu_tua((x, muka(x, z) + 1.6, z), (x + .12, muka(x, z) - .30 * k, z + .05), k, 40 + i, n=12)
    D = []; w = [warna(c) for c in ('#6b4a30', '#84623f', '#523622', '#977348', '#3d2a1b')]
    for _ in range(2600):
        x, z = a.uniform(-18, 18), 8.6 - 12.4 * a.random()
        if di_parit(x, z, .15): continue
        q, L = a.gauss(0, .38), .35 + a.expovariate(1 / .7); k = a.uniform(.010, .030); b = a.uniform(0, 90); P = []
        for j in range(6): t = (j / 5 - .5) * L; X, Z = x + t * cos(q), z + t * sin(q) + .16 * _de(t * 1.3, b); P.append((X, muka(X, Z) - k * (.6 + 1.6 * _de(t * 2, b, 1)), Z))
        if any(di_parit(p[0], p[2], .03) for p in P): continue
        c = a.choice(w); D.append((P, [k * .6, k, k * 1.1, k, k * .9, k * .4], c, a.choice(w)))
    for x, z, sd in [(-1.6, 8.3, -.6), (-1.0, 8.3, .7), (-.4, 8.3, .1), (-12.6, 8.4, -.3), (-12.2, 8.4, .5), (6.6, 8.4, -.5), (7.0, 8.4, .3)]: _akar(D, (x, 0, z), (sd, 0, -1), a.uniform(4.5, 7.5), a.uniform(.10, .17), a, muka, 16, .22, .06, .5, w=('#9a7450', '#7a5638'), tingkat=2)
    for _ in range(90): _akar(D, (a.uniform(-17.8, 10.2), 0, 8.55), (a.uniform(-.5, .5), 0, -1), .6 + a.expovariate(1 / 1.6), a.uniform(.014, .035), a, muka, 10, .25, .1, .15, w=('#b08d62', '#85623f'), tingkat=1)
    n = 460; z = r.uniform(zd - .1, 8.5, n); sisi = r.random(n) < .5; k = r.uniform(.03, .11, n); x = np.where(sisi, x0 - k * .2, x1 + k * .2); k2 = r.uniform(.03, .10, 200); xb = r.uniform(x0, x1, 200); _sebar(_bentuk_remah(12, 2, .6), [(p, -.1, q) for p, q in zip(x, z)] + [(p, -.1, zd - q * .1) for p, q in zip(xb, k2)], np.concatenate([k, k2]), _palet(n + 200, ('#4d3422', '#3a281b', '#5e4029'), 8), _mw('remah tepi parit', .95))
    D = [d for d in D if not any(di_parit(p[0], p[2], .02) for p in d[0]) and all(abs(p[0]) < 18.6 for p in d[0])]; _pembuluh(D, _mw('serat gambut', .85, benjol=.2, frek=20, jarak=.01), 5)
    _terang_tanah(3.6, (.62, .58, -.70), .75); kamera_datar(36, 0); return dict(tembus=True, terang=.30)
def t8_gambut_benda():
    """Empat benda untuk kebun gambut, 36 x 17 satuan; empat kotak @ 9 x 17 (90 x 170 SVG), alasnya tepat di tepi bawah (y = 170). Kotak 1: sawit tegak (y 77-170, selebar kotaknya). Kotak 2: sawit doyong 20 derajat ke kanan, akarnya tercabut (y 87-170). Kotak 3: patok beton x 40-50, y 10-170, garis merahnya di y = 50, 90, 130 dan ujungnya merah. Kotak 4: pintu air papan x 17-73, y 100-170."""
    X = _kotak_sel(4, 9); z = -8.5; a = _acak(6); _sawit(X[0], 0, z, 12.9, 3.75, 3, gemuk=.070)
    with Kumpul() as g: _sawit(0, 0, 0, 9.3, 3.3, 5, 28, 3)
    B = Vector((X[1] - 1.75, 0, z + .95)); induk(g.isi, tuple(B), (0, rad(20), 0)); D = []; rm = _mw('remah gambut', .95, benjol=.5, frek=9, jarak=.04)
    for i in range(150):
        q = a.uniform(0, 2 * pi); ki = cos(q) < .15; R = a.uniform(.9, 2.45) * (1.12 if ki else .72); c = B + Vector((cos(q) * .55, sin(q) * .55, a.uniform(-.25, .20) - .24 * cos(q))); lepas = ki and a.random() < .35; e = Vector((B.x + R * cos(q), R * .8 * sin(q), z + (a.uniform(.15, .75) if lepas else -.04))); P = [c]
        for j in range(1, 7): t = j / 7; P.append(c.lerp(e, t) + Vector((.16 * _de(i, t * 3, 1), .16 * _de(i, t * 3, 2), .34 * sin(pi * t ** .8) * (1 - .4 * R / 2.4) + .14 * _de(i, t * 3, 3))))
        P = _halus3(P + [e], 4); k = a.uniform(.022, .060); D.append(([tuple(p) for p in P], [k * (1.1 - .6 * j / (len(P) - 1)) for j in range(len(P))], warna(a.choice(('#8a5f3e', '#a5774e', '#6f4a30', '#5a3d29'))), warna('#4a3121')))
        if a.random() < .6: g = P[len(P) // 2]; _akar(D, g, (cos(q) + a.uniform(-.8, .8), sin(q), a.uniform(-1.2, .2)), a.uniform(.3, .8), k * .5, a, None, 6, .4, .15, .2, w=('#7a5236', '#4a3121'), tingkat=1)
    D = [([(p[0], p[1], max(p[2], z - .02)) for p in d[0]], *d[1:]) for d in D]; _pembuluh(D, _mw('akar sawit', .85, benjol=.3, frek=14, jarak=.02)); n = 700; q = [a.uniform(0, 6.3) for _ in range(n)]; v = [a.random() ** .6 for _ in range(n)]; k = [a.uniform(.05, .22) for _ in range(n)]; _sebar(_bentuk_remah(12, 2, .6), [(B.x + (2.0 if i % 2 else .80) * u * cos(t), (1.3 if i % 2 else .75) * u * sin(t), z + (e * .4 + .26 * (1 - u) if i % 2 else .15 + 1.05 * a.random() * (1 - .5 * u))) for i, (t, u, e) in enumerate(zip(q, v, k))], k, _palet(n, ('#3a281c', '#2c1e15', '#4d3626'), 3), rm)
    # patok beton
    bt = mat('beton patok', '#c9c5bb', .85, benjol=.35, frek=7, jarak=.04, ragam=.35, gelap='#a39e92', frek2=2); mr = mat('cat merah patok', '#d3322a', .55, lapis=.2, benjol=.15, frek=12); kubus((1.0, .8, 16), (X[2], 0, z + 8), bt, .06); [kubus((1.03, .84, .38), (X[2], 0, z + h), mr, .05) for h in (4, 8, 12)]; kubus((1.03, .84, .55), (X[2], 0, z + 15.73), mr, .06)
    # pintu air dari papan
    kp = [kayu('papan pintu%d' % i, c, d, .7, 'X', .7, .05) for i, (c, d) in enumerate((('#a87a4c', '#6f4a2b'), ('#9a6c42', '#5f3f26'), ('#b58857', '#7b5533')))]; tg = kayu('tiang pintu', '#8a5f3a', '#543722', .8, 'Z', .7, .05); b = _besi('#7d838e', .4); x = X[3]
    [kubus((.62, .75, 6.25), (x + s * 2.49, 0, z + 3.12), tg, .06) for s in (-1, 1)]; [kubus((4.5, .30, .855), (x, .05 + .03 * (i % 2), z + .42 + .86 * i), kp[i % 3], .025) for i in range(6)]; kubus((4.4, .1, 5.0), (x, .22, z + 2.55), mat('sela papan', '#3a2718', .95), 0); [kubus((.36, .22, 5.1), (x + s * 1.15, -.18, z + 2.62), tg, .04) for s in (-1, 1)]; [silinder(.075, .08, (x + s * 1.15, -.30, z + .42 + .86 * i), b, .02, (pi / 2, 0, 0), 16) for s in (-1, 1) for i in range(6)]; kubus((5.6, .85, .52), (x, 0, z + 6.02), tg, .06)
    antara((x, -.05, z + 5.0), (x, -.05, z + 6.62), .085, b); pipa([(x + .52 * cos(2 * pi * i / 20), -.05 + .52 * sin(2 * pi * i / 20), z + 6.72) for i in range(20)], .075, mat('roda pintu', '#2f62b0', .45, lapis=.4), siklik=True); [antara((x, -.05, z + 6.70), (x + .52 * cos(q), -.05 + .52 * sin(q), z + 6.72), .05, mat('roda pintu', '#2f62b0', .45, lapis=.4)) for q in (.3, .3 + 2.1, .3 + 4.2)]
    [kubus((4.5, .02, .82), (x, -.11, z + .42 + .86 * i), mat('basah%d' % i, '#33452a', .5, lapis=.3, alfa=.42 - .16 * i), 0) for i in range(2)]
    _terang(2.7); lampu((-14, -18, 12), 1500, 9, '#fff6e6', (0, 0, 0)); _tutup((-9.05, -8.95, -9, 9)); kamera_datar(36, 0); return dict(tembus=True, terang=.12)
def _bata(pos, rot=0, w='#b9573a', s=1): return kubus((1.9 * s, .92 * s, .62 * s), pos, mat('bata ' + w, w, .92, benjol=.6, frek=9, jarak=.03, ragam=.4, frek2=4), .05, (0, 0, rot))
def _genteng(pos, rot=(0, 0, 0), w='#c8643c', s=1):
    """Genteng tanah liat bergelombang S."""
    return lembar(lambda i, j: ((i - .5) * 1.7 * s, (j - .5) * 2.3 * s, (.24 * sin(i * 2 * pi) * (1 - .15 * j) + .02) * s), 26, 10, mat('genteng ' + w, w, .85, benjol=.4, frek=10, jarak=.02, ragam=.35, frek2=3), pos, rot, .10 * s, 'genteng')
def _gentong(pos, s=1, w='#b9653f'):
    """Gentong tanah liat berleher."""
    return bubut([(0, 0), (.46, 0), (.60, .06), (.92, .52), (1.0, .95), (.92, 1.38), (.62, 1.72), (.50, 1.86), (.56, 2.02), (.66, 2.10), (.64, 2.18), (.54, 2.14), (.44, 1.98), (.42, 1.84), (0, 1.6)], mat('gentong ' + w, w, .8, benjol=.3, frek=9, jarak=.02, ragam=.4, gelap='#8a4327', frek2=2), pos, seg=72).scale.__setitem__(slice(0, 3), (s, s, s))
def _jamur(x, y, z, h=1.0, r=.45, w='#d9582c', miring=0, b=1):
    """Jamur bertudung; w = warna tudungnya."""
    t = mat('tangkai jamur', '#f5e9d2', .7, sss=.2); c = mat('tudung ' + w, w, .4, lapis=.4, sss=.1, ragam=.3, gelap=campur(w, '#5a2a14', .4), frek2=5)
    with Kumpul() as g: pipa([(0, 0, -.1), (.02, 0, h * .5), (0, 0, h)], .15 * r / .45, t, ujung=lambda q: 1.25 - .5 * q); bubut([(0, h * 1.0 - .02), (r * .55, h * .97), (r * .96, h * .93), (r, h * .97), (r * .92, h + r * .22), (r * .6, h + r * .50), (r * .25, h + r * .62), (0, h + r * .64)], c, seg=40); bubut([(0, h * .99), (r * .90, h * .93), (r * .5, h * .92), (0, h * .94)], t, seg=40)
    return induk(g.isi, (x, y, z), (.05, miring, b))
def t8_blok_tanah():
    """Balok lahan yang dipotong, 36 x 24 satuan (SVG 360 x 240), dilihat dari kemiringan 18 derajat. Permukaannya y 60 (belakang) sampai 95 (depan), muka potongannya y 95-230, dan baloknya x 10-350.
    Di atasnya: tiga jagung (x 38, 62, 88; puncaknya y = 12), genangan yang meresap (x 125-163, y 73-90), daun gugur berjamur (x 205-262), genting, bata, dan gentong (x 280-342). Di muka potongannya: lapisan gelap y 95-128, cacing dan lorongnya di sekitar (200, 150), bekas basah di bawah genangan sampai y = 165."""
    a = _acak(7); r = np.random.default_rng(7); c18, s18 = cos(rad(18)), sin(rad(18)); zt = 2.5 / c18; zb = -11.0 / c18; ZZ = lambda y: (12 - y / 10) / c18; at = lambda x: zt + .05 * _fbm(x, 0 * x, .6, 3, 2); L = [(p.x, p.z) for p in _halus3([(1.6, 0, zt + .1), (1.5, 0, 1.0), (2.1, 0, -.3), (1.7, 0, -1.7), (2.5, 0, -3.1), (4.0, 0, -3.9), (5.6, 0, -4.0)], 8)]; L2 = [(p.x, p.z) for p in _halus3([(2.0, 0, -.4), (.6, 0, -1.6), (-.4, 0, -3.4), (-.2, 0, -5.0)], 8)]
    def fn(X, Z):
        T, W, s = _lapis_tanah(X, Z, [at(X), zt - .25, zt - 3.2 + .3 * _fbm(X, 0 * X, .18, 4, 5), -9.3 + .5 * _fbm(X, 0 * X, .2, 4, 6), -16, -17], 60); T = T * .9 + .16 * _fbm(X, Z, .2, 3, 8)
        for P in (L, L2): d = _jarak_garis(X + .06 * _fbm(X, Z, 2, 2, 6), Z, P); q = 1 - _lembut(.27, .38, d); T = T * (1 - q) - .7 * q ** 2 + .09 * _lembut(.32, .40, d) * (1 - _lembut(.40, .60, d)); W = _aduk_np(W, '#1a110c', .85 * q); W = _aduk_np(W, '#6b4a33', .5 * _lembut(.34, .42, d) * (1 - _lembut(.42, .60, d)))
        e = np.hypot((X + 3.6) / (2.7 - .10 * (zt - Z)), 1) - 1; k = _lembut(1.0, .15, np.abs(X + 3.6 + .5 * _fbm(X, Z, .3, 3, 9)) / (2.4 - .16 * (zt - Z)).clip(.2)) * _lembut(-4.6, -1.0, Z); f = .45 + .55 * _lembut(-.35, .35, _fbm(X, Z, 1.0, 4, 10, .5, .22)); W = W * (1 - .38 * k)[..., None]; W = _aduk_np(W, '#3f86bd', .66 * k * f); return T, W
    rm = _mw('muka balok', .92, benjol=.55, frek=8, jarak=.05, bintik=.22, frek2=7); muka = _dinding(-17, 17, at, zb, fn, rm, .05); n = 3800; x = r.uniform(-16.9, 16.9, n); z = zt - .1 - 3.4 * r.random(n) ** .9; R = .04 + .13 * r.random(n) ** 3; P = [(p, muka(p, q) - .3 * k, q) for p, q, k in zip(x, z, R)]; W = _palet(n, REMAH_A, 2); W = np.where((np.abs(x + 3.6) < 2.0)[:, None], W * .62, W); _sebar(_bentuk_remah(16, 2, .6), P, R, W, rm)
    n = 900; x = r.uniform(-16.8, 16.8, n); z = r.uniform(zb + .1, -1.0, n); R = .04 + .17 * r.random(n) ** 4; _sebar(_bentuk_pecah(12, 12, .08), [(p, muka(p, q) - .25 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, TANAH_B, 4), rm, licin=False); n = 120; x = r.uniform(-16.6, 16.6, n); z = r.uniform(zb + .3, -4.6, n); R = .12 + .38 * r.random(n) ** 2.4; _sebar(_bentuk_pecah(14, 13, .10, (1, .7, .72)), [(p, muka(p, q) - .1 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, ('#b79a6e', '#8f8a80', '#a0865f', '#7d7a74'), 6), _mw('batu balok', .9, benjol=.5, frek=9, jarak=.04), licin=False)
    # permukaan tanah, rumput, akar
    basah = lambda x, y: math.hypot((x + 3.6) / 1.9, (y - 4.3) / 2.6) + .18 * _de(x, y, 1, 1.1); hj = lambda x, y, z: _aduk(_aduk(warna('#5d8f3a'), warna('#4d3a28'), .35 + .9 * _awut(x * .5, y * .5, 2, 3)), warna('#33241a'), max(0, 1.5 - basah(x, y)) if x < 0 else .6 * (1 - halus(.6, 1.2, math.hypot((x - 5.4) / 3.0, (y - 5) / 4.5)))) if x < 9.4 + .8 * _de(x, y, 1, .9) or y < .5 else _aduk(warna('#7a5638'), warna('#5a3f2a'), .5 + 1.1 * _awut(x * .7, y * .7, 4, 4)); hz = lambda x, y: zt + .05 * _awut(x * .6, y * .6, 1, 3) - .10 * (1 - halus(.8, 1.25, basah(x, y)))
    _medan(lambda i, j: ((x := -17 + 34 * i), (y := 11.33 * j if j else min(muka(x, zt - .03), 0) - .02), hz(x, y) if y > .02 else float(at(np.array(x))) + .015), hj, 260, 90, _mw('permukaan balok', .95, benjol=.6, frek=7, jarak=.05)); lembar(lambda i, j: (-3.6 + 1.95 * j * cos(2 * pi * i) * (1 + .16 * _de(cos(2 * pi * i), sin(2 * pi * i), 4, 1.3)), 4.3 + 2.55 * j * sin(2 * pi * i) * (1 + .16 * _de(cos(2 * pi * i), sin(2 * pi * i), 7, 1.3)), zt - .012), 80, 6, mat('genangan', '#5fa6d6', .04, lapis=1, benjol=.12, frek=1.4, jarak=.03, pijar=.10))
    boleh = lambda x, y: None if basah(x, y) < 1.12 or (x > 10.2 and y > .7 and _de(x, y, 3, .8) < .35) or math.hypot((x - 5.4) / 2.9, (y - 5) / 4.6) < .9 else hz(x, y); _rumput((-17, 17, -.05, 11.2), 8200, ('#6fa544', '#86bb52', '#5a9140', '#9fcb62'), (.30, .72), .045, boleh, 5, .7, _mw('rumput balok', .6, sss=.08), .42); D = []
    for x0 in (-14.2, -11.8, -9.2): [_akar(D, (x0 + a.uniform(-.1, .1), 0, zt - .05), (sd, 0, -1), l, k, a, muka, 16, .26, .10, .55, tingkat=2) for sd, l, k in ((.1, 6.8, .080), (-.8, 5.2, .055), (.8, 5.0, .055), (-1.6, 3.4, .04), (1.6, 3.4, .04))]
    for _ in range(110): _akar(D, (a.uniform(-16.8, 16.8), 0, zt - .05), (a.uniform(-.5, .5), 0, -1), min(5, .5 + a.expovariate(1 / 1.0)), a.uniform(.014, .030), a, muka, 9, .25, .1, .1, tingkat=1)
    _pembuluh([d for d in D if all(abs(p[0]) < 16.95 for p in d[0])], _mw('akar', .8)); _cacing_utuh([(2.35, muka(2.35, -2.9) - .28, -2.85), (1.95, muka(1.9, -2.2) - .30, -2.2), (1.78, muka(1.8, -1.4) - .30, -1.4), (2.08, muka(2.05, -.5) - .30, -.45), (1.85, muka(1.85, .3) - .28, .35), (1.55, muka(1.55, .95) - .22, .95)], .27)
    # benda di permukaan
    D, S = [[], [], []], []; [_jagung(D, S, x, y, zt - .05, H, b, 9, az=q) for x, y, H, b, q in ((-14.2, 3.6, 7.0, 2, .25), (-11.8, 5.2, 6.9, 5, -.2), (-9.2, 3.2, 6.7, 8, .15))]; _pasang_daun(D); _pembuluh(S, _mw('batang jagung', .5, .2, .05), 10)
    _daun_gugur((2.6, 8.2, 1.2, 9.6), 170, 3, (.9, 1.5), tinggi=lambda x, y: hz(x, y) + .06 + .14 * _de(x, y, 5, 1) + .05 if math.hypot((x - 5.4) / 2.8, (y - 5.2) / 4.4) < 1 else None); [_jamur(x, y, zt, h, k, w, m, x) for x, y, h, k, w, m in ((4.2, 2.6, 1.35, .72, '#d9582c', .08), (5.3, 1.9, .95, .52, '#e07a35', -.12), (3.3, 3.6, .80, .44, '#e07a35', .15), (6.6, 3.4, 1.05, .58, '#c94a26', .05))]
    [_bata((x, y, z), q, w) for x, y, z, q, w in ((11.6, 3.0, zt + .30, .12, '#b9573a'), (13.6, 2.6, zt + .30, -.10, '#c4664a'), (12.5, 2.8, zt + .92, .35, '#a84c33'))]; _gentong((15.35, 4.6, zt - .02), 1.22); [_genteng((11.05 + 1.46 * i, 7.3 + 1.42 * j, zt + .95 + 1.18 * j), (rad(40), 0, 0), ('#c8643c', '#b95732', '#d27247')[(i + 2 * j) % 3]) for j in range(2) for i in range(3)]; kubus((4.4, .5, 2.2), (12.5, 9.6, zt + 1.0), kayu('ganjal genteng', '#a87a4c', '#6f4a2b', .8, 'X'), .05)
    _terang_tanah(3.1, (.55, .72, -.80)); lampu((-14, -20, 14), 1400, 9, '#fff6e6', (0, 0, 0)); kamera_datar(36, 18); return dict(tembus=True, terang=.12)
def _kubus_batu(a_, n, bulat, b=1):
    """Kubus bersisi a_ yang tiap mukanya dibagi n x n, rusuknya membulat sebesar `bulat`. Mengembalikan (V asli di permukaan kubus, V membulat, F)."""
    t = np.linspace(-1, 1, n + 1); K = {}; V, F = [], []
    def id_(p):
        k = tuple(np.round(p, 5))
        if k not in K: K[k] = len(V); V.append(k)
        return K[k]
    for ax in range(3):
        for s in (-1, 1):
            for i in range(n):
                for j in range(n):
                    q = []
                    for u, v in ((t[i], t[j]), (t[i + 1], t[j]), (t[i + 1], t[j + 1]), (t[i], t[j + 1])): p = [0, 0, 0]; p[ax] = s; p[(ax + 1) % 3] = u; p[(ax + 2) % 3] = v; q.append(id_(p))
                    F.append(q if s > 0 else q[::-1])
    V = np.array(V) * a_ / 2; h = a_ / 2 - bulat; I = np.clip(V, -h, h); E = V - I; g = np.linalg.norm(E, axis=1, keepdims=True); return V, np.where(g > 1e-9, I + E / np.maximum(g, 1e-9) * bulat, V), np.array(F)
def t8_kubus():
    """Satu batu kubus yang terus dipecah lalu melapuk, 90 x 60 satuan; 5 kolom x 6 baris @ 18 x 10 (180 x 100 SVG), kemiringan 15 derajat, 1 cm = 8 satuan SVG. Batunya diputar 27 derajat supaya tiga sisinya kelihatan; sudut depan bawah yang terdekat di y = 92 di setiap kotak. Kolom 1: batu utuh 8 cm (x 47-133, y 8-92). Kolom 2: 8 keping 4 cm. Kolom 3: 64 keping 2 cm. Kolom 4: 512 keping 1 cm. Kolom 5: gundukan 4.096 keping 0,5 cm (x 5-175, puncaknya y = 11). Baris: umur 0, 2, 4, 6, 8, 10 ribu tahun untuk kolom 1-4, dan 0, 1, 2, 3, 4, 5 ribu tahun untuk kolom 5; setiap sisi keping terkikis 0,05 cm per seribu tahun, dan sisanya menjadi tanah cokelat di kakinya. Kulit lama batunya lebih gelap daripada muka yang baru pecah."""
    X = _kotak_sel(5, 18); c, s = cos(rad(15)), sin(rad(15)); z0 = (-4.2 + 3.2 * (cos(rad(27)) + sin(rad(27))) * s) / c; lama = np.array([warna(w)[:3] for w in ('#5f6165', '#74767a')]); baru = np.array([warna(w)[:3] for w in ('#a3a6aa', '#bcbfc2')]); karat = np.array(warna('#8d6b4b')[:3]); YB = [(25 - 10 * r) / s for r in range(6)]
    m = _mw('andesit', .85, .04, benjol=.5, frek=6, jarak=.04, bintik=.30, frek2=13); m2 = _mw('andesit halus', .85, .03, benjol=.35, frek=9, jarak=.03, bintik=.28, frek2=13); rm = _mw('tanah baru', .95, benjol=.6, frek=9, jarak=.05, bintik=.2, frek2=8); TANAH = ('#6c4730', '#80573a', '#583a27', '#916646')
    def derau3(P, f, b): return np.array([noise.fractal(Vector(p) * f + Vector((b, 2 * b, 3 * b)), 1, 2, 4) for p in P])
    yw = rad(-27); cy, sy = cos(yw), sin(yw)
    def rakit(X0, Y0, N, sela, sub, bulat, kasar, putar, mt, umur=0, tumpukan=False):
        a = _acak(5 + N); A0 = 6.4 / N; A = A0 - .08 * umur; k = A / A0; lapuk = min(1, umur / 7); tua = .55 * min(1, umur / 4); sisa = max(0, k) ** 3; Z0 = z0   # benihnya sama di semua baris, jadi kepingnya tidak berpindah saat waktunya digeser
        q = 1 - sisa; r_, h_, y_ = (8.35, 2.55 * q ** .8, 5.2) if tumpukan else (6.6 + 1.7 * q ** .6, 2.65 * q ** .75, 2.0 + 1.6 * q)   # gundukan tanah di kakinya: makin sedikit batunya, makin tinggi
        if umur: b_ = _acak(40 + N); P, R = _tumpuk(int(500 + 2600 * q ** .6), X0, Y0 + y_, z0, r_, max(h_, .3), b_, lambda: .06 + .26 * b_.random() ** 3, .35, 1.5); _sebar(_bentuk_remah(14, 2, .6), P, R, _palet(len(P), TANAH, 3 + N), rm)
        if umur and h_ > .5: _isi_gunduk(X0, Y0 + y_, z0, r_ * .95, h_ * .9, '#6c4730', 1.5)
        if A < .05: return
        runtuh = (N == 4 and umur >= 8) or (N == 8 and umur >= 6); L = round(N ** 1.5)   # keping yang sudah terlalu kecil untuk bertumpuk terserak di atas tanahnya
        V0, V1, F0 = _kubus_batu(A0, sub, min(bulat, .46 * A0)); _, V1, _ = _kubus_batu(A, sub, min(bulat * k + .10 * umur * (1 if N < 4 else .7), .47 * A)); VV, FF, WW = [], [], []; j = 0; nr = V1 / np.linalg.norm(V1, axis=1, keepdims=True); I = [(i, q, l) for l in range(N) for q in range(N) for i in range(N)]
        if tumpukan: a.shuffle(I)
        else: U = {(i, q): (a.gauss(0, 1), a.gauss(0, 1)) for i in range(N) for q in range(N)}   # satu tumpukan bergeser bersama, jadi keping atasnya tidak melayang
        tinggi = 2.5 + 3.25 * k
        for q in I:
            o = np.array([(e - (N - 1) / 2) * A0 for e in q]); P = V0 + o; luar = np.max(np.abs(P), 1) > 3.2 - 1e-6; d = derau3(P, .55, 4) if sub > 2 else np.array([a.uniform(-1, 1) for _ in V0]) * .6; t = (.5 + .45 * d)[:, None].clip(0, 1); W = np.where(luar[:, None], lama[0] * (1 - t) + lama[1] * t, baru[0] * (1 - t) + baru[1] * t) * a.uniform(.90, 1.08); W = W * (1 - tua * (.55 + .45 * t)) + karat * tua * (.55 + .45 * t); p = V1 + nr * (d * (kasar + .012 * umur * min(1, A)))[:, None]; g = putar * (1 + umur * .8); R = Euler([a.gauss(0, g) for _ in range(3)] if not tumpukan else [a.uniform(0, 6.3) for _ in range(3)]).to_matrix(); p = p @ np.array(R).T; p = p if tumpukan else np.stack([p[:, 0] * cy - p[:, 1] * sy, p[:, 0] * sy + p[:, 1] * cy, p[:, 2]], -1)
            if tumpukan: u, h = a.uniform(0, 6.3), a.random(); v = a.random() ** .5; r = 8.45 * v * (.92 + .08 * k); z = max(A * .55, (tinggi * (1 - v ** 1.25) ** 1.05) - A * .4 - 1.1 * k * h ** 2.2); c_ = (r * cos(u), 5.4 + r * (.8 + .2 * k) * sin(u), Z0 + z)
            elif runtuh:
                n_ = q[0] + N * q[1] + N * N * q[2]
                if n_ >= L * L * (1 if N == 4 else .5): continue
                t = N * (A0 + sela) / L; n_ = n_ * (1 if N == 4 else 2); u, v = (n_ % L - (L - 1) / 2 + a.gauss(0, .22)) * t, (n_ // L - (L - 1) / 2 + a.gauss(0, .22)) * t; c_ = (u * cy - v * sy, u * sy + v * cy + y_ * .7); v = ((c_[0] / r_) ** 2 + ((c_[1] - y_) / (.8 * r_)) ** 2) ** .5; c_ = (*c_, z0 + h_ * max(0, 1 - v ** 1.5) + A * .36)
            else: e = (.012 * umur * min(A0, 1.2) if N > 1 else 0); u, v = U[q[0], q[1]]; c_ = ((q[0] - (N - 1) / 2) * (A0 + sela) + a.gauss(0, .12 * sela) * k + e * u, (q[1] - (N - 1) / 2) * (A0 + sela) + a.gauss(0, .10 * sela) * k + e * v, Z0 + A * (q[2] + .5)); c_ = (c_[0] * cy - c_[1] * sy, c_[0] * sy + c_[1] * cy, c_[2])
            VV.append(p + np.array([X0 + c_[0], Y0 + c_[1], c_[2]])); FF.append(F0 + j); WW.append(W); j += len(V0)
        o = _jala_np('keping batu', np.concatenate(VV), np.concatenate(FF), np.concatenate(WW), mt); o.data.set_sharp_from_angle(angle=rad(38)); return o
    for b, Y0 in enumerate(YB):
        u = 2 * b; rakit(X[0], Y0, 1, 0, 60, .16, .06, 0, m, u); rakit(X[1], Y0, 2, 1.25, 34, .10, .05, .016, m, u); rakit(X[2], Y0, 4, .56, 12, .07, .035, .022, m, u); rakit(X[3], Y0, 8, .27, 5, .045, .02, .03, m2, u)
        if not b: bubut([(0, 5.0), (3, 3.6), (6, 1.4), (7.9, 0)], mat('isi keping', '#6f6c68', .95), (X[4], Y0 + 5.4, z0), seg=60)
        rakit(X[4], Y0, 16, 0, 2, .05, .02, 0, m2, b, True); lampu((-24, Y0 - 30, 18), 2600, 14, '#ffffff', (0, Y0, 0))
    _terang_tanah(3.0, (.50, .70, -.90)); o = kamera_datar(90, 15); o.location = Vector((0, -400 * c, 400 * s)); o.data.clip_end = 1200; return dict(tembus=True, terang=.12)

# ---------- tumbuhan, tiga cara pelapukan ----------
def _bentuk_daun(K=4, b=2, lebar=.5):
    """K helai daun kecil yang sedikit terlipat, panjangnya 1, untuk _sebar."""
    a = _acak(b); H = []
    for _ in range(K):
        l = lebar * a.uniform(.8, 1.2); f = a.uniform(.05, .22); k = a.uniform(-.15, .25); V = [(-.5, 0, 0), (-.2, l * .46, f), (.2, l * .40, f + k * .3), (.5, 0, k), (.2, -l * .40, f + k * .3), (-.2, -l * .46, f), (0, 0, 0), (.25, 0, k * .4)]; H.append((np.array(V), np.array([(0, 6, 1), (1, 6, 7), (1, 7, 2), (2, 7, 3), (0, 5, 6), (5, 7, 6), (5, 4, 7), (4, 3, 7)])))
    return H
def _rimbun(gumpal, n, u, palet, b=1, m=None, isi='#2c5a28', lebar=.5):
    """Tajuk dari ribuan daun. gumpal: [(x, y, z, r)]; n daun disebar di kulit gumpalan-gumpalan itu, yang di atas lebih terang."""
    a = np.random.default_rng(b); G = np.array(gumpal, float); w = G[:, 3] ** 2; k = a.choice(len(G), size=n, p=w / w.sum()); d = a.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); P = G[k, :3] + d * G[k, 3:4] * a.uniform(.80, 1.06, (n, 1)) * np.array([1, 1, .88]); z0, z1 = P[:, 2].min(), P[:, 2].max(); t = ((P[:, 2] - z0) / (z1 - z0) * .5 + (d[:, 2] * .5 + .5) * .5)[:, None]; W = _palet(n, palet, b) * (.55 + .75 * t)
    _sebar(_bentuk_daun(4, b, lebar), P, a.uniform(.8, 1.25, n) * u, W, m or _mw('daun rimbun', .5, .2, .08), b); _sebar(_bentuk_remah(6, 2, .35), G[:, :3], G[:, 3] * .80, np.repeat(np.array([warna(isi)[:3]]), len(G), 0), _mw('isi tajuk', .95), b)
def _pohon_rindang(x, y, z, H, R, b=1, palet=('#4f8f3c', '#6fae4a', '#3d7a34', '#8cc05a'), batang=('#6d5038', '#8d6c4d'), u=.42, n=5200):
    """Pohon berdaun rimbun setinggi H, tajuknya selebar 2 R."""
    a = _acak(b); T = z + H * .42; S = []; q0 = a.uniform(0, 6.3); c1, c2 = warna(batang[0]), warna(batang[1]); r = .034 * H; S.append((_halus3([(x, y, z - .1), (x + .03 * H * a.uniform(-1, 1), y, z + H * .2), (x, y, T), (x + .02 * H, y, z + H * .66)], 6), None, c1, c2)); S[0] = ([tuple(p) for p in S[0][0]], [r * (1.7 if i == 0 else 1.25 if i == 1 else 1.05 - .5 * i / 18) for i in range(len(S[0][0]))], c1, c2); G = [(x, y, z + H - R * .62, R * .62)]
    for i in range(6): q = q0 + 2 * pi * i / 6; e = Vector((x + R * .60 * cos(q), y + R * .50 * sin(q), z + H * a.uniform(.60, .74))); p = Vector((x, y, z + H * a.uniform(.34, .46))); P = _halus3([p, p.lerp(e, .5) + Vector((0, 0, -.02 * H)), e], 5); S.append(([tuple(v) for v in P], [r * .55 * (1 - .6 * j / 10) for j in range(len(P))], c1, c2)); G.append((e.x, e.y, e.z + R * .05, R * a.uniform(.40, .50)))
    for i in range(5): q = q0 + 1 + 2 * pi * i / 5; G.append((x + R * .36 * cos(q), y + R * .34 * sin(q), z + H * a.uniform(.76, .86), R * a.uniform(.34, .44)))
    G = [(gx, gy, min(gz, z + H - gr * .9), gr) for gx, gy, gz, gr in G]; _pembuluh(S, _mw('batang pohon', .9, benjol=.6, frek=7, jarak=.04), 10); _rimbun(G, n, u, palet, b)
def _semak(x, y, z, H, R, b=1, palet=('#4a8a3a', '#69a848', '#3b7534', '#86bb55'), u=.34, n=1500, bunga=None):
    """Perdu berbatang banyak setinggi H selebar 2 R; daunnya rimbun sampai dekat tanah."""
    a = _acak(b); S, G = [], []; c1, c2 = warna('#7a5c3e'), warna('#94774f'); g0 = a.uniform(0, 6.3)
    for i in range(15): h = 1 - 2 * (i + .5) / 15; q = g0 + 2.39996 * i; k = (1 - h * h) ** .5; e = (x + R * .60 * k * cos(q), y + R * .45 * k * sin(q), z + H * .5 + (H * .5 - R * .42) * h, R * a.uniform(.38, .46)); G.append(e); P = _halus3([(x + .16 * R * cos(q), y - .1, z - .05), Vector((x, y, z)).lerp(Vector(e[:3]), .5) + Vector((0, 0, -.03 * H)), e[:3]], 4); S.append(([tuple(v) for v in P], [.016 * H * (1.3 - .7 * j / 8) for j in range(len(P))], c1, c2))
    G.append((x, y, z + H * .5, R * .62)); _pembuluh(S, _mw('batang perdu', .85, benjol=.3, frek=12), 7); _rimbun(G, n, u, palet, b, lebar=.55)
    if bunga: P = []; [P.append(tuple(Vector(g[:3]) + Vector((a.gauss(0, 1), -abs(a.gauss(0, 1)) - .4, a.gauss(.3, 1))).normalized() * g[3] * 1.06)) for g in G for _ in range(5)]; _sebar(_bentuk_remah(5, 1, .4, 1, (1, 1, .7)), P, [a.uniform(.11, .18) for _ in P], _palet(len(P), bunga, b), _mw('bunga perdu', .6, sss=.1))
def _paku(x, y, z, R, b=1, n=11, D=None, S=None, w=('#4f9440', '#6fb04f', '#3d8036'), naik=(.55, 1.35)):
    """Tumbuhan paku: pelepah menyirip yang melengkung keluar dari satu pangkal, panjangnya R."""
    a = _acak(b)
    for i in range(n):
        q = 2.39996 * i + b; e = Vector((cos(q), sin(q) * .8, 0)).normalized(); v0 = a.uniform(*naik); L = R * a.uniform(.80, 1.08); lk = a.uniform(1.0, 1.7); m = 20; T = []; p = Vector((x, y, z)); wn = a.choice(w)
        for j in range(m + 1): u = j / m; T.append(p.copy()); v = v0 - lk * u ** 1.4; p = p + (e * cos(v) + Vector((0, 0, 1)) * sin(v)) * L / m
        S.append(([tuple(t) for t in T], [.011 * R * (1 - .8 * j / m) for j in range(m + 1)], warna('#7a6a3a'), warna('#8fb35a'))); s = Vector((-e.y, e.x, 0))
        for j in range(5, 46):
            u = j / 46; k = u * m; g = int(k); c = T[g].lerp(T[min(g + 1, m)], k - g); f = (T[min(g + 1, m)] - T[max(g - 1, 0)]).normalized(); l = R * .24 * min(1, (u - .06) * 5) * (1 - u) ** .72 + .02 * R
            for o in (-1, 1): h = (s * o + f * .38 + Vector((0, 0, -.12))).normalized(); D.append((tuple(c), tuple(h), (0, 0, 1), l, .040 * R, a.uniform(.1, .5), .3, wn, campur(wn, '#b5d873', .35)))
def _bantal_lumut(titik, b=1, palet=('#5f8f2f', '#7fae3c', '#4a7a2a', '#9cc24a'), rapat=900, tinggi=(.10, .24), alas='#3f5f22'):
    """Bantal lumut: kubah-kubah kecil yang tertutup rambut daun. titik: [(x, y, z, r, h)]."""
    a = _acak(b); V, F, W = [], [], []; L = [warna(c) for c in palet]
    for x, y, z, r, h in titik:
        bubut([(r * cos(t), h * sin(t) - .05) for t in [pi / 2 * i / 10 for i in range(11)]], mat('isi lumut', alas, .95), (x, y, z), seg=30)
        for _ in range(int(rapat * r * (r + h))): q, t = a.uniform(0, 6.3), math.acos(a.random()); n = Vector((sin(t) * cos(q), sin(t) * sin(q), cos(t))); p = Vector((x + r * n.x, y + r * n.y, z + h * n.z - .04)); d = (n + Vector((a.gauss(0, .35), a.gauss(0, .35), a.gauss(.25, .3)))).normalized(); s = d.orthogonal().normalized(); s = (s * cos(q) + d.cross(s) * sin(q)) * .030; l = a.uniform(*tinggi); i0 = len(V); k = _aduk(a.choice(L), a.choice(L), a.random()); V += [tuple(p - s), tuple(p + s), tuple(p + d * l)]; W += [_aduk(k, (0, 0, 0, 1), .5)[:3]] * 2 + [k[:3]]; F.append((i0, i0 + 1, i0 + 2))
    return _jala_np('lumut', V, F, W, _mw('lumut', .75, sss=.1))
def _batu_kerak(x, y, r, b=1, w=('#c3ceac', '#e2e8d0', '#9aa886'), batu=('#6f6d69', '#8b8883', '#5b5956')):
    """Batu kecil yang ditempeli lumut kerak: bercak bulat bertepi terang di seluruh mukanya."""
    a = _acak(b); K = [(Vector((a.gauss(0, 1), -abs(a.gauss(0, 1)) - .3, abs(a.gauss(.25, .7)))).normalized(), a.uniform(.22, .50)) for _ in range(9)]; C = [warna(c) for c in w]; o = Vector((b * 3.1, 0, 0))
    def f(p, nr, d):
        n = (p - Vector((x, y, r * .35))).normalized(); g = min(((n - k).length / t for k, t in K), default=9) + .55 * noise.fractal(n * 4 + o, 1, 2, 4)
        return _aduk(_aduk(d, C[1], (1.02 - g) * 9), _aduk(C[0], C[2], .5 + 1.4 * noise.noise(n * 9 + o)), (.86 - g) * 7)
    return _bongkah((x, y, r * .35), (r, r * .9, r * .72), batu, b, 18, .12, .05, 2.2, _mw('batu berkerak', .92, benjol=.5, frek=11, jarak=.03, bintik=.2, frek2=14), (0, 0, a.uniform(0, 3)), 4, f, r * .37)
def t8_tumbuh():
    """Empat tahap tumbuhan perintis, 64 x 20 satuan; 2 x 2 kotak @ 32 x 10 (320 x 100 SVG), alasnya tepat di tepi bawah kotaknya, miring 0. Kiri atas: lumut dan lumut kerak (paling tinggi 19). Kanan atas: rumput dan paku (paling tinggi 41). Kiri bawah: perdu (paling tinggi 74). Kanan bawah: tiga pohon (batangnya di x = 62, 170, 268, paling tinggi 99) dan semak. Garis y 100-101 dikosongkan supaya baris atas tidak masuk ke kotak bawah."""
    a = _acak(3)
    # lumut dan lumut kerak
    T = [(-32 + x, a.uniform(-.6, .6), 0, r, h) for x, r, h in ((1.8, .95, .62), (3.2, .60, .40), (5.9, 1.30, .85), (7.5, .80, .52), (10.8, .70, .50), (12.0, 1.10, .74), (15.6, .85, .55), (18.7, 1.45, .95), (20.4, .90, .58), (23.4, .70, .44), (25.8, 1.15, .78), (27.3, .70, .46), (30.0, 1.05, .66))]; _bantal_lumut(T, 4); S = []
    for x, y, z, r, h in T:
        for _ in range(int(7 * r)): q = a.uniform(-1, 1) * r * .7; p = Vector((x + q, y - .1, h * (1 - (q / r) ** 2) ** .5)); l = a.uniform(.35, .75); e = p + Vector((a.uniform(-.15, .15), 0, l)); S.append(([tuple(p), tuple(p.lerp(e, .6)), tuple(e)], [.018, .016, .014], warna('#9a5a2e'), warna('#b8763c'))); S.append(([tuple(e), tuple(e + Vector((.05, 0, .06))), tuple(e + Vector((.12, 0, .05)))], [.03, .055, .02], warna('#8a5a2a'), warna('#c08a4a')))
    _pembuluh(S, _mw('spora lumut', .6)); jg = ('#e09a3e', '#f6bd5c', '#bd762f'); [_batu_kerak(-32 + x, y, r, 40 + i, *([jg] if o else [])) for i, (x, y, r, o) in enumerate(((4.6, .2, .92, 0), (9.3, -.1, 1.12, 1), (14.0, .1, 1.05, 0), (16.9, -.2, .66, 1), (22.0, .1, 1.12, 0), (24.6, -.2, .72, 1), (28.7, .1, .96, 0)))]
    # rumput dan paku
    D, S = [], []; [_paku(x, y, 0, R, b, 12, D, S) for x, y, R, b in ((4.2, .4, 5.6, 1), (10.4, 1.0, 4.4, 2), (16.0, .2, 6.2, 3), (22.6, 1.0, 4.8, 4), (28.0, .3, 5.4, 5))]; muat = lambda P: next((i for i, q in enumerate(P) if not .15 < q[0] < 31.85), len(P)); D = [(p if p[2] > .03 else (p[0], p[1], .03), *k) for p, *k in D if .15 < p[0] + min(0, k[0][0]) * k[2] and p[0] + max(0, k[0][0]) * k[2] < 31.85 and p[2] > .1]; _pembuluh([([(q[0], q[1], max(q[2], .02)) for q in P[:n]], R[:n], *k) for P, R, *k in S for n in [muat(P)] if n > 2], _mw('tangkai paku', .6)); _daunan(D, _mw('daun paku', .5, .2, .08), 4, lambda t: (1 - t ** 1.6) * min(1, .5 + 3 * t)); _rumput((.3, 31.7, -1.0, 2.6), 2300, ('#7db24a', '#94c25a', '#5f9a3f', '#a9c766'), (.7, 2.7), .065, None, 5, .55, _mw('rumput perintis', .6, sss=.08), .45); V = []
    # perdu
    for i, (x, y, H, R, bg) in enumerate(((-28.6, .5, 6.2, 2.7, None), (-23.6, 0, 7.4, 3.0, ('#f2d14a', '#f7e27a')), (-18.0, .6, 5.4, 2.6, None), (-12.9, .1, 7.6, 3.1, None), (-7.6, .5, 6.0, 2.7, ('#e86a8a', '#f6a4b8')), (-3.2, 0, 6.8, 2.7, None))): _semak(x, y, -10, H, R, 10 + i, u=.42, n=5200, bunga=bg)
    _rumput((-31.7, -.3, -1.2, 2.2), 2000, ('#7db24a', '#94c25a', '#5f9a3f'), (.6, 1.7), .065, lambda x, y: -10, 7, .6, _mw('rumput perdu', .6, sss=.08), .45)
    # pohon dan semak
    [_pohon_rindang(x, y, -10, H, R, b, pl, u=.40, n=15000) for x, y, H, R, b, pl in ((6.2, .6, 9.5, 4.2, 21, ('#4f8f3c', '#6fae4a', '#3d7a34', '#8cc05a')), (17.0, 1.0, 9.7, 4.5, 22, ('#3f8038', '#5f9f44', '#2f6b30', '#7cb250')), (26.8, .5, 9.3, 4.1, 23, ('#5b9a3e', '#7fb84e', '#478638', '#9cc960')))]; [_semak(x, -.6, -10, H, R, 30 + i, u=.32, n=2600, bunga=bg) for i, (x, H, R, bg) in enumerate(((1.6, 2.5, 1.4, None), (11.5, 2.7, 1.35, ('#f2d14a', '#f7e27a')), (22.1, 2.4, 1.25, None), (30.7, 2.3, 1.2, None)))]; _rumput((.3, 31.7, -1.2, 2.2), 1900, ('#6fa544', '#86bb52', '#5a9140'), (.5, 1.4), .065, lambda x, y: -10, 8, .6, _mw('rumput hutan', .6, sss=.08), .45)
    _terang(2.7); lampu((-20, -26, 20), 3200, 12, '#fff6e6', (0, 0, 0)); _tutup((-33, 33, -.10, 0)); kamera_datar(64, 0); return dict(tembus=True, terang=.18)
def _alas_kerikil(rx, ry, z, b=1, w=('#a08c72', '#c4b295', '#8a7a66'), n=900, r=(.05, .26), tanah='#a58c6b'):
    """Sebidang tanah berkerikil berbentuk lonjong, tebal sedikit dan tepinya tidak rata; tempat batu berdiri."""
    a = _acak(b); K = lambda q: 1 + .10 * _de(cos(q) * 1.6, sin(q) * 1.6, b) + .05 * _de(cos(q) * 5, sin(q) * 5, b); C = [warna(c) for c in w]; h = lambda j: .30 * (1 - j ** 3) - .55 * max(0, (j - .94) / .06) ** 2
    _medan(lambda i, j: (rx * j * K(2 * pi * i) * cos(2 * pi * i), ry * j * K(2 * pi * i) * sin(2 * pi * i), z + h(j) + .10 * _awut(rx * j * cos(2 * pi * i) * .5, ry * j * sin(2 * pi * i) * .5, b, 4)), lambda x, y, k: _aduk(_aduk(warna(tanah), C[1], .5 + .9 * _awut(x * .5, y * .5, 3, 4)), (0, 0, 0, 1), .45 * max(0, min(1, (z + .1 - k) * 2.5))), 220, 60, _mw('tanah kerikil', .95, benjol=.6, frek=6, jarak=.05, bintik=.25, frek2=7)); P, R = [], []
    for _ in range(n): q, v = a.uniform(0, 6.3), a.random() ** .5 * .97; k = r[0] + (r[1] - r[0]) * a.random() ** 3; P.append((rx * v * K(q) * cos(q), ry * v * K(q) * sin(q), z + h(v) + k * .3)); R.append(k)
    _sebar(_bentuk_pecah(12, 12, .08), P, R, _palet(n, w, b), _mw('kerikil', .9, benjol=.4, frek=9, jarak=.03), licin=False)
def _lumuti(o, n=5000, b=1, ambang=.45, palet=('#5f8f2f', '#7fae3c', '#4a7a2a', '#9cc24a'), r=(.05, .13), pola=.35, geser=.0):
    """Menebar gumpalan lumut kecil di bagian benda o yang menghadap ke atas."""
    a = _acak(b); me = o.data; me.update(); K = [(f.center.copy(), f.normal.copy(), f.area) for f in me.polygons if f.normal.z > ambang and noise.noise(f.center * pola + Vector((b * 7.3, b, 0))) + geser > 0]
    if not K: return
    P = []
    for c, nr, _ in a.choices(K, [k[2] for k in K], k=n): t = Vector([a.gauss(0, .06) for _ in range(3)]); P.append(tuple(c + t - nr * t.dot(nr) + nr * .10))
    return _sebar(_bentuk_remah(10, 1, .7, 1.6, (1, 1, .8)), P, [a.uniform(*r) for _ in P], _palet(n, palet, b), _mw('lumut remah', .85, sss=.08))
def _sinar(*o):
    """Pencari permukaan benda-benda jala o (letaknya sudah menyatu di jalanya): f(titik, arah) -> letak yang pertama kena, atau None."""
    from mathutils.bvhtree import BVHTree
    V, F = [], []
    for k in o: i0 = len(V); V += [v.co.copy() for v in k.data.vertices]; F += [[i + i0 for i in f.vertices] for f in k.data.polygons]
    T = BVHTree.FromPolygons(V, F); return lambda p, d: T.ray_cast(Vector(p), Vector(d).normalized())[0]
def _selimut(o, t=.3, ambang=.5, palet=('#ffffff', '#e8f1f8'), m=None, b=1, pola=.5, geser=0, ratakan=8, lembut=.22):
    """Lapisan tebal t (salju, lumut) di bagian benda o yang menghadap ke atas; menipis di tepinya. Mengembalikan bendanya."""
    me = o.data; n = len(me.vertices); V = np.empty(n * 3, 'f'); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); N = np.array([v.normal[:] for v in me.vertices]); E = np.empty(len(me.edges) * 2, 'i'); me.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
    for _ in range(ratakan): Q = N.copy(); np.add.at(Q, E[:, 0], N[E[:, 1]]); np.add.at(Q, E[:, 1], N[E[:, 0]]); N = Q / np.maximum(np.linalg.norm(Q, axis=1, keepdims=True), 1e-9)
    G = np.array([noise.fractal(Vector(p) * pola + Vector((b * 7.3, b, 0)), 1, 2, 4) for p in V]); s = _lembut(ambang, ambang + lembut, N[:, 2] + .34 * G + geser); H = V + N * (t * s ** .6 * (1 + .5 * G) - .05)[:, None]; F = np.array([f.vertices[:] for f in me.polygons if len(f.vertices) == 3]); F = F[s[F].max(1) > 0]
    k = np.clip(.5 + G * 1.2, 0, 1); A, B = [np.array(warna(c)[:3]) for c in palet[:2]]; return _jala_np('selimut', H, F, A * (1 - k[:, None]) + B * k[:, None], m or _mw('salju', .8, 0, .3, benjol=.35, frek=7, jarak=.04))
def _belah_dua(o, garis, buka, zb, lantai=None):
    """Membelah batu o di retakan tegak yang berkelok: garis(z) = letak x-nya. Tiap belahan direbahkan sejauh buka = (kiri, kanan) derajat dengan poros di ujung bawah retakan (z = zb). Mengembalikan (kiri, kanan, tepi); tepi(z, s) = letak (x, z) tepi retakan di sisi s = -1 atau 1 sesudah dibuka."""
    H = []; xb = garis(zb); C = [rad(buka[0]), rad(buka[1])]
    def putar(x, z, s): q = C[0] if s < 0 else -C[1]; u, v = x - xb, z - zb; return xb + u * cos(q) - v * sin(q), zb + u * sin(q) + v * cos(q)
    for s in (-1, 1):
        bm = bmesh.new(); bm.from_mesh(o.data)
        for v in bm.verts: v.co.x -= garis(v.co.z)
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(-s, 0, 0), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
        for v in bm.verts: x, z = putar(v.co.x + garis(v.co.z), v.co.z, s); v.co.x, v.co.z = x, z if lantai is None else max(z, lantai)
        me = o.data.copy(); bm.to_mesh(me); bm.free(); H.append(benda('belahan', me, o.data.materials[0], halus=True, sudut=40))
    bpy.data.objects.remove(o); return H[0], H[1], lambda z, s: putar(garis(z), z, s)
def _isi_celah(f, garis, tepi, zb, zt, m, wfn, dalam=.25, cembung=.2, naik=.15, belakang=3.0):
    """Es yang mengisi retakan: mengikuti muka depan batunya dari bawah ke puncak, lalu ke belakang. f = _sinar batunya sebelum dibelah."""
    P = []; n = 70
    for i in range(n + 1): z = zb + (zt - zb) * i / n; h = f((garis(z), -50, z), (0, 1, 0)); P.append((h.y if h else P[-1][0], z, 0))
    y0 = P[-1][0]
    for i in range(1, 26): y = y0 + belakang * i / 25; h = f((garis(zt), y, 50), (0, 0, -1)); P.append((y, h.z if h else P[-1][1], 1))
    for _ in range(3): P = [P[0]] + [(sum(P[j][0] for j in (i - 1, i, i + 1)) / 3, sum(P[j][1] for j in (i - 1, i, i + 1)) / 3, P[i][2]) for i in range(1, len(P) - 1)] + [P[-1]]
    V, W, u = [], [], 18
    for i, (y, z, a) in enumerate(P):
        (x0, z0), (x1, z1) = tepi(z, -1), tepi(z, 1); k = min(1, i / 6)
        for j in range(u + 1): q = j / u; c = 1 - (2 * q - 1) ** 2; g = .5 * _awut(q * 1.2, y * .5, z * .5, 4); t = min(1, max(0, (i - n + 8) / 12)); x = x0 + (x1 - x0) * (-.04 + 1.08 * q); p = Vector((x, y + (dalam - cembung * c * (1 + g)) * (1 - t), z0 + (z1 - z0) * q + t * (naik + .5 * cembung * c * (1 + g)))); V.append(tuple(p)); W.append(wfn(p, q)[:3])
    return _jala_np('es', V, [(i * (u + 1) + j, i * (u + 1) + j + 1, (i + 1) * (u + 1) + j + 1, (i + 1) * (u + 1) + j) for i in range(len(P) - 1) for j in range(u)], W, m)
def _kulit_lepas(r, t, arah, sudut, palet, b=1, pipih=(1, 1, .92), kasar=.05, dalam='#cbbfae', benih=0):
    """Selembar kulit batu yang melengkung, pusat bolanya di (0, 0, 0): bagian bola berjari-jari r setebal t di sekitar arah, selebar sudut(q) radian (q = arah kelilingnya). Bentuknya sama untuk benih yang sama, jadi lapisan-lapisannya sejajar."""
    c = Vector(arah).normalized(); e1 = c.orthogonal().normalized(); e2 = c.cross(e1); C = [warna(w) for w in palet]; dl = warna(dalam); V, W, F = [], [], []; A, B = 200, 60; o = Vector((benih * 3.3, 0, benih))
    def titik(q, a, k): n = c * cos(a) + (e1 * cos(q) + e2 * sin(q)) * sin(a); d = k * (1 + kasar * noise.fractal(n * 2.2 + o, 1, 2, 5)); return n, (n.x * d * pipih[0], n.y * d * pipih[1], n.z * d * pipih[2])
    for sisi in (0, 1):
        for j in range(B + 1):
            for i in range(A):
                q = 2 * pi * i / A; a = sudut(q) * j / B * (1 - .008 * sisi); tp = max(0, (j - B + 2) / 2); n, p = titik(q, a, r - (t if sisi else .10 * t * tp)); V.append(p); k = _aduk(_aduk(C[0], C[1], .5 + 1.1 * noise.fractal(n * 2.6 + o, 1, 2, 4)), C[2], max(0, 1.6 * noise.fractal(n * 6 + o, 1, 2, 3))); W.append(_aduk(k, dl, 1 if sisi else .55 * tp)[:3])
    n1 = (B + 1) * A
    for sisi in (0, 1): F += [((x, y, z, w) if not sisi else (w, z, y, x)) for j in range(B) for i in range(A) for x, y, z, w in [(sisi * n1 + j * A + i, sisi * n1 + (j + 1) * A + i, sisi * n1 + (j + 1) * A + (i + 1) % A, sisi * n1 + j * A + (i + 1) % A)]]
    V += [V[B * A + i] for i in range(A)] + [V[n1 + B * A + i] for i in range(A)]; W += [_aduk(dl, C[2], .3 + .5 * _de(i * .3, b))[:3] for i in range(A)] * 2; g = 2 * n1; F += [(g + i, g + A + i, g + A + (i + 1) % A, g + (i + 1) % A) for i in range(A)]
    return _jala_np('kulit batu', V, F, W, _mw('kulit batu', .9, benjol=.5, frek=6, jarak=.05, bintik=.22, frek2=8))
def _tepi_pecah(a, b=1, k=.16): return lambda q: a * (1 + k * _de(cos(q) * 1.4, sin(q) * 1.4, b) * 1.6 + .055 * _de(cos(q) * 6, sin(q) * 6, b) + .03 * _de(cos(q) * 17, sin(q) * 17, b))
def t8_lapuk_fisika():
    """Pelapukan fisika, 34 x 19 satuan (SVG 340 x 190), miring 10. Kiri: batu bulat yang kulitnya mengelupas berlapis-lapis seperti bawang, x 34-152, y 60-169. Kanan: batu bersalju yang terbelah dua oleh es di celahnya, x 200-319, y 56-167."""
    _alas_kerikil(16.4, 4.8, -7.6, 2, ('#a39a8c', '#c0b6a6', '#8a8378'), 1300); a = _acak(4); ab = ('#978671', '#b09e88', '#7c6d5a'); c = Vector((-7.4, .6, -2.15)); bk = lambda o, b, k=.10: lambda q: pi - o * (1 + k * 1.6 * _de(cos(q) * 1.4, sin(q) * 1.4, b) + .07 * _de(cos(q) * 5, sin(q) * 5, b) + .025 * _de(cos(q) * 14, sin(q) * 14, b))   # bukaan tiap kulitnya menghadap kamera, makin luar makin ke kanan atas
    for r, t, ar, s, w in ((4.42, 3.4, (0, 1, 0), lambda q: pi - .01, ('#e4d3b8', '#f1e4cd', '#cdb99a')), (4.98, .46, (-.22, .92, -.20), bk(.66, 3), ('#c4b093', '#d6c5aa', '#a69277')), (5.54, .46, (-.44, .84, -.36), bk(1.10, 5), ('#a8957c', '#bba890', '#8b7a63')), (6.10, .46, (-.66, .62, -.44), bk(1.55, 9, .14), ('#8d7d69', '#a2917c', '#726450'))): _kulit_lepas(r, t, ar, s, w, int(r * 10), benih=1).location = c
    for i, (x, y, z, e, s, r) in enumerate(((-1.4, -2.0, -7.0, (.30, .62, .4), .20, 5.6), (-14.6, -1.6, -7.05, (-.1, -.42, 2.2), .17, 5.6), (-8.6, -3.5, -7.25, (.16, .06, 1.2), .15, 5.2), (-4.4, -3.4, -7.25, (.10, -.12, 2.9), .12, 5.2), (-11.6, -3.3, -7.2, (.2, .1, .3), .10, 5.2))): o = _kulit_lepas(r, .34, (0, 0, 1), _tepi_pecah(s, 20 + i, .5), ab, 30 + i, (1, 1, 1), .03, benih=i + 2); o.matrix_world = Matrix.Translation((x, y, z + .1)) @ Euler(e).to_matrix().to_4x4() @ Matrix.Translation((0, 0, -r))
    # batu yang dibelah es
    bt = ('#80838a', '#9b9ea5', '#63666d'); g = lambda z: 8.7 + 1.5 * _de(z * .30, 2.2) + .55 * _de(z * 1.1, 5.1); o = _bongkah((8.6, .6, -2.3), (6.3, 3.8, 5.9), bt, 63, 26, .05, .035, 2.4, _mw('batu puncak', .85, .05, benjol=.5, frek=5, jarak=.05, bintik=.22, frek2=8), (0, .05, .2), 5, alas=5.2); f = _sinar(o); zt = f((g(3), .2, 50), (0, 0, -1)).z; zt = f((g(zt), -.6, 50), (0, 0, -1)).z; kiri, kanan, tepi = _belah_dua(o, g, (6.0, 7.5), -6.6, -7.5)
    A, B = warna('#8fcaea'), warna('#eaf8ff'); _isi_celah(f, g, tepi, -6.5, zt - .05, _mw('es celah', .14, .7, .45, benjol=.5, frek=2.2, jarak=.10), lambda p, q: _aduk(_aduk(A, B, .45 + 1.5 * _awut(p.x * .9, p.y * .6, p.z * .45, 4)), B, .9 * abs(2 * q - 1) ** 4), .22, .22, .10, 3.6)
    for o, b in ((kiri, 3), (kanan, 5)): _selimut(o, .55, .56, b=b, pola=.30, geser=.12)
    _terang(2.7); lampu((-14, -18, 14), 1700, 9, '#fff3e2', (0, 0, -2)); kamera_datar(34, 10); return dict(tembus=True, terang=.15)
def t8_lapuk_kimia():
    """Pelapukan kimia, 34 x 19 satuan (SVG 340 x 190), miring 10. Kiri: batu kapur beralur tajam bekas dilarutkan air hujan, x 15-187, y 35-171; tetes hujan di atasnya dan air mengalir di tiga alurnya. Kanan: batu berbesi yang pecah; kulitnya berkarat merah dan intinya masih kelabu, x 217-308, y 75-167; pecahannya x 295-325."""
    _alas_kerikil(16.4, 4.8, -7.6, 5, ('#b5a58a', '#d3c7ae', '#9a8a70'), 1200, tanah='#ad8f68'); a = _acak(6); K = [warna(c) for c in ('#cfcabb', '#f0ece0', '#a29c8c', '#857d6c')]
    B = [_bongkah(p, u, ('#e8e4d8',), b, 20, .08, .03, 2.2, rot=(0, r, 0), halusnya=3) for p, u, b, r in (((-12.9, .6, -5.2), (3.0, 3.0, 5.4), 91, .05), ((-9.9, .3, -3.6), (3.3, 3.4, 8.6), 92, -.04), ((-6.3, .5, -3.0), (3.5, 3.4, 9.8), 98, .03), ((-3.0, .2, -4.6), (3.1, 3.2, 7.2), 94, .02), ((-.5, .7, -6.0), (2.5, 2.8, 4.0), 95, 0))]; o = lebur(B, mat('kapur', '#e8e4d8'), .10, 10, 'kapur'); lm = 1.24
    alur = lambda x, z: abs(sin(pi * (x + .55 * _de(z * .22, x * .15, 3) * 2 + .10 * _de(z * 1.3, x)) / lm)); bm = bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); W = []
    for v in bm.verts:
        p, n = v.co.copy(), v.normal.copy(); t = alur(p.x, p.z); f = max(0, min(1, (p.z + 7.2) / 2.4)); s = max(0, 1 - max(0, n.z) ** 2 * .7); la = sum(math.exp(-((p.z - h - .5 * _de(p.x * .4, h)) / .11) ** 2) for h in (-4.4, -.4)); d = .56 * t * f * s + .10 * la - .10 * _awut(p.x * .8, p.y * .8, p.z * .8, 4); v.co = p - n * d
        k = _aduk(K[0], K[1], .55 + 1.1 * _awut(p.x * .7, p.y * .7, p.z * .5, 4)); k = _aduk(k, K[3], .72 * t ** 2.2 * f * s); k = _aduk(k, K[3], .35 * min(1, la)); W.append(_aduk(k, warna('#a98a62'), .75 * max(0, 1 - (p.z + 7.6) / 1.5))[:3])
    for v in bm.verts: v.co.z = max(v.co.z, -7.6)
    V, F = [v.co[:] for v in bm.verts], [[v.index for v in f.verts] for f in bm.faces]; bm.free(); F = [q for f in F for q in ([f] if len(f) == 3 else [f[:3], [f[0], f[2], f[3]]])]; bpy.data.objects.remove(o); o = _jala_np('batu kapur', V, F, W, _mw('batu kapur', .9, benjol=.45, frek=7, jarak=.04, bintik=.15, frek2=9)); f = _sinar(o)
    air = mat('air hujan', '#6db9ea', .05, tembus=.35, ior=1.33, lapis=1, pijar=.15); L = []
    for x0, z0, z1 in ((-10.4, 2.7, -7.2), (-5.7, 5.4, -7.2), (-2.7, .9, -7.2)):
        P = []; x = max((x0 + .05 * q for q in range(-14, 15)), key=lambda v: alur(v, z0))
        for i in range(60):
            z = z0 + (z1 - z0) * i / 59; x = max((x + .03 * q for q in range(-4, 5)), key=lambda v: alur(v, z)); q = f((x, -50, z), (0, 1, 0))
            if q: P.append((x, q.y, z))
        r = lambda i, k: P[max(0, i - k):i + k + 1]; P = [(sum(p[0] for p in r(i, 3)) / len(r(i, 3)), min(p[1] for p in r(i, 3)), P[i][2]) for i in range(len(P))]; P = [(P[i][0], sum(p[1] for p in r(i, 3)) / len(r(i, 3)) - .02, P[i][2]) for i in range(len(P))]; L.append((P, [.05 + .10 * min(1, i / 14) + .03 * _de(i * .22, x0) for i in range(len(P))], warna('#6db9ea'), warna('#6db9ea')))
    _pembuluh(L, air, 12)
    for x, z in ((-13.6, 4.2), (-11.6, 7.0), (-8.7, 6.4), (-7.0, 8.3), (-4.4, 7.4), (-2.4, 5.0), (.2, 3.2), (-15.4, 1.6)): bubut([(0, 0), (.12, .03), (.20, .13), (.22, .26), (.16, .46), (.06, .72), (0, .88)], air, (x, -1.2, z), seg=24)
    # batu berbesi: kulit merah berkarat, inti kelabu
    kr = [warna(c) for c in ('#9d4527', '#bb6433', '#70311e', '#d8944c')]; it = [warna(c) for c in ('#54575d', '#7b7e85', '#8f9299')]; karat = lambda p, nr, d: _aduk(_aduk(kr[0], kr[1], .5 + 1.2 * _awut(p.x * .7, p.y * .7, p.z * .7, 4)), kr[2], max(0, 1.7 * _awut(p.x * 1.7, p.y * 1.7, p.z * 1.7, 4))); b = _bongkah((9.3, 1.2, -3.0), (4.9, 3.8, 5.2), ('#a8492a',), 131, 20, .07, .04, 2.4, _mw('batu karat', .92, benjol=.6, frek=6, jarak=.06, bintik=.3, frek2=8), (0, .1, 0), 5, karat, 4.6)
    def inti(p, d, R): d = d + .30 * _awut(p.x * .8, p.z * .8, 7, 4); q = _aduk(it[0], it[1], .5 + 1.5 * _awut(p.x * 1.3, p.z * 1.3, 5, 5)); return _aduk(_aduk(q, kr[3], (1.05 - d) / .28), karat(p, None, None), (.74 - d) / .18)
    _muka_pecah(b, .5, inti); _bongkah((14.0, -2.3, -6.7), (1.8, 1.5, 1.35), ('#a8492a',), 141, 16, .10, .05, 2.4, _mw('batu karat', .92, benjol=.6, frek=6, jarak=.06, bintik=.3, frek2=8), (0, 0, .5), 4, karat, .8); n = 170; _sebar(_bentuk_pecah(10, 12, .08), [(a.gauss(9.8, 2.6), -abs(a.gauss(2.9, .7)), -7.3) for _ in range(n)], [.05 + .30 * a.random() ** 2 for _ in range(n)], _palet(n, ('#a8492a', '#c96a35', '#7c3420', '#c98a5a'), 3), _mw('serpih karat', .9, benjol=.4, frek=9), licin=False)
    _terang(2.7); lampu((-14, -18, 14), 1500, 9, '#fff3e2', (0, 0, -2)); kamera_datar(34, 10); return dict(tembus=True, terang=.08)
def _muka_pecah(o, y, wfn, relief=.34, m=None, A=320, B=70, pusat=None):
    """Memecah benda jala o di bidang y yang menghadap kamera: bagian depannya dibuang, dan muka pecahannya dibuat kasar. wfn(titik, jarak ke tepi, jari-jari) -> warna."""
    f = _sinar(o); V = [v.co for v in o.data.vertices]; c = Vector(pusat) if pusat else Vector((sum(v.x for v in V) / len(V), y, sum(v.z for v in V) / len(V))); c.y = y; R = []
    for i in range(A): d = Vector((cos(2 * pi * i / A), 0, sin(2 * pi * i / A))); h = f(c + d * 60, -d); R.append((h - c).length if h else 1)
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, y, 0), plane_no=(0, -1, 0), clear_outer=True); bm.to_mesh(o.data); bm.free(); V, W = [], []
    for j in range(B + 1):
        for i in range(A): t = j / B; k = R[i] * t; x, z = c.x + k * cos(2 * pi * i / A), c.z + k * sin(2 * pi * i / A); tb = min(1, (1 - t) * 5); q = abs(noise.noise(Vector((x * .42, z * .42, 3.3)))) * 1.5 + .35 * _awut(x * .9, z * .9, 1.7, 5); V.append((x, y + relief * tb * (q - .35), z)); W.append(wfn(Vector((x, y, z)), R[i] * (1 - t), R[i])[:3])
    return _jala_np('muka pecah', V, [(j * A + i, (j + 1) * A + i, (j + 1) * A + (i + 1) % A, j * A + (i + 1) % A) for j in range(B) for i in range(A)], W, m or _mw('muka pecah', .85, .05, benjol=.6, frek=6, jarak=.06, bintik=.25, frek2=9))
def t8_lapuk_biologi():
    """Pelapukan biologi, 34 x 19 satuan (SVG 340 x 190), miring 10. Pohon kecil tumbuh di atas batu besar (x 44-299, y 79-171); akar tunggangnya masuk ke celah di x = 170 dan membelah batunya, akar lain merayapi mukanya. Tajuknya x 123-221, y 3-50. Permukaan batunya berlumut."""
    _alas_kerikil(16.4, 4.8, -7.6, 8, ('#8a7a62', '#b09c7e', '#6f6250'), 1000, tanah='#7d6546'); a = _acak(5); bt = ('#8d8d88', '#a8a79f', '#70706b'); g = lambda z: .3 + 1.5 * _de(z * .32, 4.2) + .4 * _de(z * 1.2, 1.1)
    o = _bongkah((.2, .9, -3.7), (13.0, 4.6, 5.3), bt, 74, 34, .05, .026, 2.8, _mw('batu berlumut', .88, .03, benjol=.5, frek=5, jarak=.05, bintik=.22, frek2=8), (0, .02, 0), 5, alas=3.85); f = _sinar(o); zt = f((g(0), -.4, 50), (0, 0, -1)).z; Y = [(f((g(z), -50, z), (0, 1, 0)) or Vector((0, -2, 0))).y for z in [-6.8 + (zt + 6.4) * i / 40 for i in range(41)]]; kiri, kanan, tepi = _belah_dua(o, g, (8.6, 9.0), -7.0, -7.55); f2 = _sinar(kiri, kanan)
    lm = _mw('lumut batu', .95, benjol=.9, frek=11, jarak=.07); hj = ('#55802c', '#6f9a36', '#3f6a26', '#86aa42', '#5f8c31'); [_lumuti(_selimut(o, .16, .46, ('#2f4a1c', '#46682a'), lm, b, .32, .04, lembut=.10), 42000, b, -1, hj, (.026, .078), .5, 2) for o, b in ((kiri, 2), (kanan, 6))]
    _isi_celah(f, g, tepi, -6.9, zt, _mw('isi celah', .95, benjol=.6, frek=6, jarak=.06), lambda p, q: _aduk(warna('#2b231b'), warna('#4a3a2a'), .5 + 1.2 * _awut(p.x * 2, p.z * 2, 1, 3)), 1.5, .1, -.9, 5.0)
    kb = _mw('kulit pohon', .92, benjol=.7, frek=6, jarak=.06, bintik=.25, frek2=7); c1, c2 = warna('#6f5138'), warna('#94755a'); S = []; mid = lambda z: [(p + q) / 2 for p, q in zip(tepi(z, -1), tepi(z, 1))]; lb = lambda z: tepi(z, 1)[0] - tepi(z, -1)[0]
    # akar tunggang mengisi celah, lalu batang
    T = []; R = []
    for i in range(41): z = -6.8 + (zt + 6.4) * i / 40; x, zz = mid(z); r = max(.09, lb(z) * .30); T.append((x + .25 * lb(z) * _de(z * .5, 9), Y[i] + r * .9 + .15, zz)); R.append(r)
    ys = sorted(range(len(T)), key=lambda i: -T[i][2]); T, R = [T[i] for i in ys], [R[i] for i in ys]; T = [(sum(p[0] for p in T[max(0, i - 3):i + 4]) / len(T[max(0, i - 3):i + 4]), sum(p[1] for p in T[max(0, i - 3):i + 4]) / len(T[max(0, i - 3):i + 4]), p[2]) for i, p in enumerate(T)]; x0, y0, z0 = T[0]; bt2 = _halus3([(x0 - .1, -.6, 6.3), (x0 + .25, -.7, 4.2), (x0 - .05, -.8, z0 + 1.6), (x0, y0 - .1, z0 + .3)], 8); n = len(bt2); S.append(([tuple(p) for p in bt2] + T, [.42 + (.95 - .42) * (i / n) ** .8 for i in range(n)] + [R[i] if i > 6 else R[i] + (.95 - R[i]) * (1 - i / 7) for i in range(len(R))], c2, c1))
    def rayap(L, r, m=9):
        P = []
        for x, z in _garis_halus(L, m):
            h = f2((x, -50, z), (0, 1, 0)); P.append((x, z, h))
        Q = []; 
        for i, (x, z, h) in enumerate(P):
            k = r * (1.1 - .85 * (i / (len(P) - 1)) ** 1.1); Q.append(((x, h.y - .35 * k, z) if h else (x, None, z), k))
        d = [p[1] for p, _ in Q if p[1] is not None]; y = d[0] if d else -1; K = [((p[0], p[1] if p[1] is not None else y - .2, p[2]), k) for p, k in Q]; K = [((p[0], sum(K[j][0][1] for j in range(max(0, i - 2), min(len(K), i + 3))) / (min(len(K), i + 3) - max(0, i - 2)), p[2]), k) for i, (p, k) in enumerate(K)]; S.append(([p for p, _ in K], [k for _, k in K], c1, c2)); return [p for p, _ in K]
    akar = [rayap([(x0 + a0, z0 + .5), *L], r) for a0, r, L in ((-.3, .62, [(-2.6, .2), (-5.0, -1.2), (-6.2, -4.0), (-7.4, -7.5)]), (.3, .58, [(3.0, .1), (5.4, -1.4), (6.4, -4.4), (8.2, -7.5)]), (-.3, .40, [(-4.6, .6), (-7.8, -.4), (-9.8, -2.4), (-10.6, -5.0)]), (.3, .36, [(5.0, .3), (8.0, -.8), (9.8, -2.8), (10.4, -4.6)]))]; mk = lambda x, z: (f2((x, -50, z), (0, 1, 0)) or Vector((0, -2, 0))).y; D = []
    for P in akar: [_akar(D, P[i], (a.choice((-1, 1)) * a.uniform(.5, 1.2), 0, -1), a.uniform(1.2, 2.4), .11, a, mk, 10, .25, .15, .4, w=('#7a5a3e', '#94755a'), tingkat=1) for i in range(8, len(P) - 6, 9)]
    _pembuluh(S, kb, 14); _pembuluh(D, kb, 7); G = [(x0 - 2.3, -.4, 6.6, 1.7), (x0 + 2.4, -.3, 6.8, 1.75), (x0 + .1, -.2, 7.5, 1.85), (x0 - .9, -1.0, 6.3, 1.5), (x0 + 1.1, -1.0, 6.2, 1.5), (x0 - 3.6, -.3, 5.9, 1.0), (x0 + 3.8, -.3, 6.0, 1.05)]; _pembuluh([([(x0 + .1, -.7, 4.4), (x0 + s * 1.2, -.6, 5.4), (x0 + s * 2.4, -.4, 6.4)], [.30, .22, .12], c1, c2) for s in (-1, 1)], kb, 10); _rimbun(G, 9500, .46, ('#4f8f3c', '#6fae4a', '#3d7a34', '#8cc05a'), 7, isi='#2f5f2a')
    _terang(2.7); lampu((-14, -18, 14), 1500, 9, '#fff3e2', (0, 0, -2)); kamera_datar(34, 10); return dict(tembus=True, terang=.15)
def _garis_halus(L, n=8): return [(p.x, p.z) for p in _halus3([(x, 0, z) for x, z in L], n)]

# ---------- tekstur: stoples, tabung resapan, ukuran butir, butir diperbesar ----------
def _kaca_tipis(w='#9fb4cc', pusat=0, tepi=.95, k=3.4, kilap=.9, nama='kaca tipis'):
    """Kaca tanpa pembiasan: tengahnya hampir tembus, tepinya menebal kebiruan, dan lampu memantul di permukaannya. Tembusnya ikut tersimpan di berkas, jadi benda bisa digambar di belakangnya, dan terlihat di latar terang maupun gelap."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); o = n.new('ShaderNodeOutputMaterial'); t = n.new('ShaderNodeBsdfTransparent'); d = n.new('ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value = warna(w); d.inputs['Roughness'].default_value = .35; g = n.new('ShaderNodeBsdfAnisotropic'); g.inputs['Roughness'].default_value = .06
    f = n.new('ShaderNodeLayerWeight'); f.inputs['Blend'].default_value = .5; p = n.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = k; l.new(f.outputs['Facing'], p.inputs[0]); r = n.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = pusat; r.inputs['To Max'].default_value = tepi; l.new(p.outputs[0], r.inputs['Value']); a = n.new('ShaderNodeMixShader'); l.new(r.outputs[0], a.inputs[0]); l.new(t.outputs[0], a.inputs[1]); l.new(d.outputs[0], a.inputs[2])
    e = n.new('ShaderNodeFresnel'); e.inputs['IOR'].default_value = 1.5; q = n.new('ShaderNodeMapRange'); q.inputs['From Min'].default_value = .04; q.inputs['From Max'].default_value = .6; q.inputs['To Min'].default_value = .016 * kilap; q.inputs['To Max'].default_value = .20 * kilap; l.new(e.outputs[0], q.inputs['Value']); b = n.new('ShaderNodeMixShader'); l.new(q.outputs[0], b.inputs[0]); l.new(a.outputs[0], b.inputs[1]); l.new(g.outputs[0], b.inputs[2]); l.new(b.outputs[0], o.inputs['Surface']); return m
def _tutup_ulir(r, z0, z1, m, n=44, pos=(0, 0, 0)):
    """Tutup logam berulir: sisinya bergerigi, pinggir bawahnya bergulung, atasnya sedikit cekung."""
    h = z1 - z0; P = [(r + .02, 0, 0), (r + .10, .05 * h, 0), (r + .10, .15 * h, 0), (r, .20 * h, 0), (r, .27 * h, 1), (r, .78 * h, 1), (r - .02, .86 * h, 0), (r - .10, .95 * h, 0), (r - .30, h, 0), (r - .62, h, 0), (r - .74, .955 * h, 0), (0, .955 * h, 0)]; A = n * 8; V, F = [], []
    for q, z, g in P: V += [((q - g * .075 * (.5 + .5 * cos(n * 2 * pi * i / A)) ** 2) * cos(2 * pi * i / A) + pos[0], (q - g * .075 * (.5 + .5 * cos(n * 2 * pi * i / A)) ** 2) * sin(2 * pi * i / A) + pos[1], z0 + z + pos[2]) for i in range(A)]
    F = [(j * A + i, j * A + (i + 1) % A, (j + 1) * A + (i + 1) % A, (j + 1) * A + i) for j in range(len(P) - 1) for i in range(A)]; return jala('tutup ulir', V, F, m, halus=True, sudut=32)
def t8_stoples_tanah():
    """Stoples kaca kosong bertutup logam, 16 x 27 satuan (SVG 160 x 270), miring 0. Rongga x 30-130 (selebar penuh dari y = 74 ke bawah), dasar dalam y = 250 dengan sudut membulat 5; permukaan air 20 cm nanti di y = 90 (1 cm = 8 satuan). Tutup x 33-127, y 14-44; leher di belakangnya. Kaca luar x 27-133, y 44-256."""
    L = [(0, -12.12), (4.6, -12.12), (5.05, -12.0), (5.28, -11.65), (5.32, -11.2), (5.32, 5.6), (5.27, 6.3), (5.08, 7.0), (4.78, 7.6), (4.52, 8.1), (4.42, 8.6), (4.42, 10.6)]; D = [(4.12, 10.6), (4.12, 8.6), (4.22, 8.0), (4.50, 7.4), (4.78, 6.85), (4.95, 6.2), (5.0, 5.6), (5.0, -11.0), (4.86, -11.36), (4.5, -11.5), (0, -11.5)]
    g = _kaca_tipis(); tanpa_bayang(bubut(L + D, g, seg=160)); tanpa_bayang(bubut([(4.42 + .16 * sin(pi * i / 6), 8.55 + .34 * i / 6) for i in range(7)], g, seg=128, tutup=False))
    _tutup_ulir(4.70, 9.10, 12.10, mat('tutup logam', '#aab2bf', .30, logam=1, benjol=.06, frek=26, jarak=.02)); _terang(2.6); lampu((-12, -16, 12), 2200, 7, '#ffffff', (0, 0, 0)); lampu((13, -16, 5), 900, 5, '#ffffff', (0, 0, 0)); kamera_datar(27, 0); return dict(tembus=True, terang=.05)
def t8_tabung():
    """Tabung resapan di atas gelas ukur, 9 x 28 satuan (SVG 90 x 280), miring 0. Tabung bening: rongga x 17-73, bibir y = 8; tanahnya nanti y 44-164; saringan putih y 164-170; corong y 170-186 dan ceratnya x 41-49 sampai y = 197. Gelas ukur: rongga x 28-62, bibir y = 182, dasar dalam y = 268, kaki y 270-278. Garis skala biru di y = 252, 236, 220, 204, 188 (tiap 100 mL), yang pendek di antaranya (50 mL), tanpa angka."""
    g = _kaca_tipis(); T = [(3.08, -3.0), (3.08, 13.02), (3.02, 13.17), (2.94, 13.2), (2.86, 13.17), (2.80, 13.02), (2.80, -3.0)]; tanpa_bayang(bubut(T + [T[0]], g, seg=128, tutup=False)); C = [(3.08, -3.0), (3.05, -3.16), (2.75, -3.42), (1.30, -4.10), (.62, -4.46), (.46, -4.8), (.42, -5.7), (.30, -5.7), (.34, -4.8), (.48, -4.52), (1.15, -4.22), (2.60, -3.56), (2.80, -3.34), (2.80, -3.0)]; tanpa_bayang(bubut(C + [C[0]], g, seg=128, tutup=False))
    a = _acak(3); s = mat('saringan', '#e2d5b6', .95, benjol=.5, frek=16, jarak=.03); silinder(2.79, .58, (0, 0, -2.99), s, .06); [pipa([(2.8 * cos(q) * k, -2.80 * sin(abs(q)) * k - .0, -2.98 + .56 * a.random()) for k in (1.0,) for q in (q0, q0 + .10, q0 + .2)], .016, mat('serat saringan', '#cfc6b2', .95), sisi=4) for q0 in [a.uniform(.1, 2.9) for _ in range(60)]]
    G = [(0, -13.02), (1.45, -13.02), (1.78, -12.9), (1.90, -12.6), (1.90, -4.45), (1.98, -4.28), (2.02, -4.20), (1.90, -4.20), (1.70, -4.45), (1.70, -12.5), (1.62, -12.74), (1.4, -12.8), (0, -12.8)]; tanpa_bayang(bubut(G, g, seg=128)); tanpa_bayang(bubut([(0, -13.80), (2.75, -13.80), (2.95, -13.70), (2.95, -13.45), (2.80, -13.30), (1.20, -13.14), (.9, -13.0), (0, -13.0)], _kaca_tipis('#8fa8c4', .34, .95, 1.6, nama='kaki gelas'), seg=6, sudut=20)); b = mat('garis skala', '#2f74b8', .5, pijar=.15)
    for i in range(1, 11): z = -12.8 + .8 * i; q = .50 if i % 2 == 0 else .28; pipa([(1.915 * sin(-1.18 + 2 * q * k / 12), -1.915 * cos(-1.18 + 2 * q * k / 12), z) for k in range(13)], .042 if i % 2 == 0 else .030, b, sisi=6)
    _terang(2.6); lampu((-12, -16, 12), 2200, 7, '#ffffff', (0, 0, 0)); lampu((13, -16, 5), 900, 5, '#ffffff', (0, 0, 0)); kamera_datar(28, 0); return dict(tembus=True, terang=.05)
def _melon(pos, r, b=1, nx=420, ny=230, jala_=1.25, w=('#7fa35a', '#a5bd74')):
    """Melon jala berkulit hijau pucat; garis jalanya menonjol dan tangkainya pendek."""
    x, y, z = pos; A, B, C = warna(w[0]), warna(w[1]), warna('#e6e2c0'); V, W, F = [], [], []
    for j in range(ny + 1):
        for i in range(nx):
            n = Vector((sin(pi * j / ny) * cos(2 * pi * i / nx), sin(pi * j / ny) * sin(2 * pi * i / nx), cos(pi * j / ny))); p = n + .055 * Vector((_de(*(n * 5)), _de(*(n * 5 + Vector((9, 9, 9)))), _de(*(n * 5 + Vector((4, 4, 4)))))); d = noise.voronoi(p * 7.4 + Vector((b, b, b)))[0]; g = max(0, 1 - (d[1] - d[0]) / .13); d2 = noise.voronoi(p * 17 + Vector((b, 0, b)))[0]; g = max(g, .55 * max(0, 1 - (d2[1] - d2[0]) / .16)); k = 1 + .014 * g - .035 * max(0, abs(n.z) - .86) * 6 + .008 * cos(10 * 2 * pi * i / nx) * (1 - abs(n.z)); V.append((x + r * k * n.x, y + r * k * n.y, z + r * k * n.z)); W.append(_aduk(_aduk(A, B, .5 + 1.1 * _awut(*(n * 1.6), 4)), C, g * jala_)[:3])
    F = [(j * nx + i, (j + 1) * nx + i, (j + 1) * nx + (i + 1) % nx, j * nx + (i + 1) % nx) for j in range(ny) for i in range(nx)]; _jala_np('melon', V, F, W, _mw('kulit melon', .62, .08, .05, benjol=.12, frek=30 / r, jarak=.01 * r)); m = mat('tangkai melon', '#8f9a5c', .8, benjol=.4, frek=20 / r, jarak=.01 * r); pipa([(x, y, z + .93 * r), (x + .02 * r, y, z + 1.04 * r), (x + .01 * r, y, z + 1.16 * r)], .045 * r, m, sisi=12); pipa([(x - .20 * r, y, z + 1.19 * r), (x, y, z + 1.16 * r), (x + .21 * r, y, z + 1.21 * r)], .036 * r, m, sisi=12)
def _atap_genteng(cx, l, y0, z0, y1, z1, limas=.30, b=3, w=('#b5502f', '#c9673d', '#9e4128', '#d17a4c'), lb=.44, baris=.46):
    """Bidang atap dari talang (y0, z0) ke bubungan (y1, z1), lebarnya l dan menyempit limas bagian ke atas; gentengnya bergelombang dan bertumpuk."""
    a = _acak(b); L = [warna(c) for c in w]; pj = math.hypot(y1 - y0, z1 - z0); nr = max(2, round(pj / baris)); nk = round(l / lb); K = {}; d = Vector((0, y1 - y0, z1 - z0)).normalized(); n = Vector((0, -d.z, d.y)); V, W, F = [], [], []
    for r in range(nr):
        for s in (0, 1, 2):
            t = (r + (0, .9999, 1.0)[s]) / nr; 
            for i in range(nk * 10 + 1): u = i / (nk * 10); k = min(int(u * nk), nk - 1); K.setdefault((r, k), _aduk(a.choice(L), a.choice(L), a.random())); x = cx + (u - .5) * l * (1 - limas * t); h = .075 * cos(2 * pi * (u * nk - .5)) + (.13, .02, -.05)[s]; p = Vector((x, y0, z0)) + d * pj * t + n * h; V.append(tuple(p)); W.append(_aduk(K[r, k], (0, 0, 0, 1), .22 * (.5 - .5 * cos(2 * pi * u * nk)))[:3])
    m = nk * 10 + 1; F = [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(nr * 3 - 1) for i in range(m - 1)]; return _jala_np('atap genteng', V, F, W, _mw('genteng', .8, benjol=.3, frek=14, jarak=.02, bintik=.2, frek2=16))
def _jendela(x, y, z, l, h, kk, kc, gd=None, bagi=2):
    """Jendela berkusen di dinding yang menghadap kamera; (x, z) = tengahnya."""
    kubus((l + .24, .16, h + .24), (x, y - .03, z), kk, .02); kubus((l, .10, h), (x, y - .09, z), kc, .01); [kubus((.07, .14, h), (x - l / 2 + l * i / bagi, y - .12, z), kk, .01) for i in range(1, bagi)]; kubus((l, .14, .07), (x, y - .12, z + h * .18), kk, .01); kubus((l + .44, .34, .10), (x, y - .14, z - h / 2 - .16), kk, .02)
    if gd: [lembar(lambda i, j, s=s: (x + s * (l / 2 - .04 - .30 * l * i * (1 - .25 * sin(pi * j))), y - .145 - .02 * sin(i * 22), z - h / 2 + .05 + (h - .1) * j), 24, 6, gd) for s in (-1, 1)]
def t8_ukuran_butir():
    """Perbandingan ukuran, 36 x 18 satuan (SVG 360 x 180, sama dengan ukuran-butir.svg), 2 kotak selebar 180, miring 6, alasnya y = 130; y 145-180 kosong untuk tulisan. Kiri: rumah dua lantai (x 25-155, y 10-130); melon bergaris tengah 3,6 di anak tangga kedua sebelah kanan, tengahnya di x = 104,5, y = 124. Kanan: melon bergaris tengah 100, tengahnya x = 270, y = 80; sebutir beras sepanjang 3,3 di papan di depannya, x = 306, y = 131."""
    a = _acak(5); z0 = -6 / cos(rad(6)); S = lambda s, y=0: (s - y * sin(rad(6))) / cos(rad(6)); cx = -9.0; dd, d2 = _mw_dinding('#f4e9d6'), _mw_dinding('#e9d3b0'); kk = mat('kusen', '#fbfaf6', .5); kc = mat('kaca jendela', '#8fc3de', .08, lapis=.7); gd = mat('gorden', '#f7f3e8', .9, sss=.2); bt = mat('batu pondasi', '#9a948a', .9, benjol=.5, frek=5, jarak=.05); z = z0 + .05; yd = 1.2
    # tanah berumput di bawah rumah
    kubus((13.2, 5.6, .34), (cx, yd + .4, z0 - .17), mat('tanah alas', '#7a5a3c', .95, benjol=.6, frek=4, jarak=.06), .08); _rumput((cx - 6.5, cx + 6.5, yd - 2.2, yd + 3.0), 2600, ('#6fa544', '#86bb52', '#5a9140'), (.12, .34), .05, lambda x, y: None if abs(x - cx - .1) < 1.9 and y < yd - .4 or abs(x - cx) < 5.4 and y > yd - .3 else z0, 5, .5, _mw('rumput halaman', .6), .5)
    # lantai satu, teras, tangga
    kubus((11.2, 4.6, .62), (cx, yd + 1.8, z + .31), bt, .04); kubus((10.4, 4.0, 3.75), (cx, yd + 2.2, z + .62 + 1.87), dd, .03); y1 = yd + .2; pt = kayu('pintu rumah', '#7d4a28', '#53301a', arah='Z'); zl = z + .62
    kubus((2.3, .16, 2.75), (cx + .1, y1 - .02, zl + 1.36), kk, .03); [(kubus((.98, .14, 2.55), (cx + .1 + s * .51, y1 - .08, zl + 1.28), pt, .02), [kubus((.62, .05, .82), (cx + .1 + s * .51, y1 - .16, zl + .72 + 1.12 * i), mat('panel pintu', '#8f5a34', .6), .03) for i in (0, 1)], bola(.055, (cx + .1 + s * .11, y1 - .20, zl + 1.25), mat('gagang', '#d9b35a', .25, logam=1))) for s in (-1, 1)]; [_jendela(cx + x, y1, zl + 1.62, 2.1, 1.55, kk, kc, gd) for x in (-3.35, 3.55)]
    [kubus((3.4 + .0 * i, .62 + .52 * (3 - i), .205), (cx + .1, yd - .30 - .26 * (3 - i) + .0, z + .1 + .205 * i), mat('anak tangga', '#b9b3a8', .85, benjol=.25, frek=9, jarak=.02), .02) for i in range(3)]
    # balkon, lantai dua
    kubus((11.0, 5.0, .30), (cx, yd + 1.7, z + 4.50), mat('pelat lantai', '#efe6d6', .8), .04); [silinder(.17, 3.75, (cx + x, yd - .55, zl), kk, .03) for x in (-5.0, -1.85, 2.05, 5.0)]; kubus((9.6, 3.6, 3.35), (cx, yd + 2.6, z + 4.65 + 1.67), d2, .03); y2 = yd + .8; z2 = z + 4.65; [_jendela(cx + x, y2, z2 + 1.70, 1.7, 1.45, kk, kc, gd) for x in (-3.2, 3.2)]; kubus((2.0, .14, 2.65), (cx, y2 - .02, z2 + 1.33), kk, .03); [kubus((.86, .10, 2.42), (cx + s * .46, y2 - .08, z2 + 1.24), kc, .02) for s in (-1, 1)]
    b = mat('pagar balkon', '#fbfaf6', .5); [kubus((10.7, .12, .12), (cx, yd - .66, z2 + h), b, .03) for h in (.12, 1.05)]; [silinder(.035, .9, (cx - 5.25 + .3 * i, yd - .66, z2 + .14), b, .01) for i in range(36)]
    # atap limas dan tritisan lantai satu
    zt = z2 + 3.35; zp = S(6.0, yd + 2.6) - .14; _atap_genteng(cx, 11.6, yd - .1, zt - .18, yd + 2.6, zp, .42, 3); pipa([(cx - 11.6 * .29, yd + 2.6, zp), (cx + 11.6 * .29, yd + 2.6, zp)], .15, mat('bubungan', '#a5482c', .8, benjol=.3, frek=10), sisi=12); [pipa([(cx + s * 5.8, yd - .15, zt - .12), (cx + s * 11.6 * .29, yd + 2.55, zp + .02)], .12, mat('bubungan', '#a5482c', .8, benjol=.3, frek=10), sisi=10) for s in (-1, 1)]; kubus((11.7, .12, .22), (cx, yd - .1, zt - .30), kk, .02)
    [(_pot_kecil(cx + x, yd - 1.0, z0, .30, b0)) for x, b0 in ((-4.3, 1), (4.6, 2))]; _melon((cx + 1.45, yd - 1.42, z + .41 + .18), .18, 2, 60, 34, .12, ('#4c8c2a', '#72b03c'))
    # melon besar dan sebutir beras di papan
    mx = 9.0; pp = kayu('papan alas', '#b07a48', '#7c5030', arah='X'); kubus((13.4, 7.0, .42), (mx, -.6, z0 - .21), pp, .08); _melon((mx, .6, S(-1.0, .6)), 5.0, 1); by = -3.2; bz = z0 + .045; m = mat('beras', '#fbf4e2', .4, sss=.35, lapis=.3); o = bubut([(.052 * max(0, 1 - ((i - 10) / 10) ** 2) ** .55, (i - 10) / 10 * .165) for i in range(21)], m, (mx + 3.6, by, bz), seg=20, rot=(0, rad(90), .25))
    _terang(2.7); lampu((-14, -20, 12), 1500, 9, '#fff3e2', (0, 0, -1)); kamera_datar(36, 6, (0, 0, -2 / cos(rad(6)))); return dict(tembus=True, terang=.1)
def _mw_dinding(w): return mat('dinding rumah' + w, w, .9, benjol=.18, frek=14, jarak=.02)
def _pot_kecil(x, y, z, r, b=1):
    """Tanaman hias kecil di pot tanah liat."""
    bubut([(0, 0), (r * .72, 0), (r, r * 1.5), (r * 1.08, r * 1.5), (r * 1.08, r * 1.8), (r * .9, r * 1.8), (0, r * 1.7)], mat('pot kecil', '#b8623c', .85, benjol=.3, frek=12), (x, y, z), seg=32); _rimbun([(x + r * .5 * cos(q), y + r * .4 * sin(q), z + r * (2.6 + .5 * (q % 2)), r * .75) for q in (0, 1.6, 3.1, 4.7)] + [(x, y, z + r * 3.4, r * .8)], 700, r * .55, ('#4f8f3c', '#6fae4a', '#3d7a34'), b)
def _air_kapiler(G, d, k, daerah, u, y, tebal, m):
    """Air yang menempel di antara butir. G: [(x, z, r)]; airnya menutupi tempat yang jarak halusnya ke butir kurang dari d (k = kelengkungan menisknya), di dalam daerah (x0, x1, z0, z1). Tepinya mulus; mengembalikan luasnya."""
    x = np.arange(daerah[0], daerah[1] + u / 2, u); z = np.arange(daerah[2], daerah[3] + u / 2, u); X, Z = np.meshgrid(x, z); S = np.zeros_like(X)
    for a, b, r in G: S += np.exp(-(np.hypot(X - a, Z - b) - r) / k)
    f = d + k * np.log(np.maximum(S, 1e-30)); tp = np.minimum.reduce([X - daerah[0], daerah[1] - X, Z - daerah[2], daerah[3] - Z]); f = np.minimum(f, tp); I = f > 0; gz, gx = np.gradient(f, u); g2 = np.maximum(gx ** 2 + gz ** 2, 1e-6); c = ~I; X2, Z2 = X - np.where(c, f * gx / g2, 0), Z - np.where(c, f * gz / g2, 0); Y = y - tebal * np.sqrt(np.clip(f, 0, d) / d); n, w = X.shape; q = (np.arange(n - 1)[:, None] * w + np.arange(w - 1)).ravel(); I = I.ravel(); ada = I[q] | I[q + 1] | I[q + w] | I[q + w + 1]; q = q[ada]; V = np.stack([X2, Y, Z2], -1).reshape(-1, 3); F = np.stack([q, q + 1, q + w + 1, q + w], -1); s = np.unique(F); T = np.full(len(V), -1); T[s] = np.arange(len(s)); _jala_np('air kapiler', V[s], T[F], np.tile(warna('#69b4ea')[:3], (len(s), 1)), m); return I.sum() * u * u
def _butir_bulat(x, z, r, w, b=1, m=None, lonjong=.16):
    """Sebutir pasir yang sudut-sudutnya sudah tumpul."""
    a = _acak(b); T, F = _ico(6); o = Vector((b * 5.3, b, 0)); M = Euler([a.uniform(0, 6.3) for _ in range(3)]).to_matrix(); C = [warna(c) for c in w]; V, W = [], []
    for p in T: k = 1 + lonjong * noise.noise(p * 1.1 + o) * 1.5 + .05 * noise.noise(p * 2.6 + o) + .012 * noise.fractal(p * 7 + o, 1, 2, 3); q = M @ (p * k); V.append((x + r * q.x, r * .85 * q.y, z + r * q.z)); W.append(_aduk(_aduk(C[0], C[1], .5 + 1.2 * noise.fractal(p * 1.5 + o, 1, 2, 4)), C[2], max(0, 1.6 * noise.fractal(p * 3.4 + o, 1, 2, 4)))[:3])
    return _jala_np('butir pasir', V, F, W, m)
def t8_butir_tanah():
    """Tanah diperbesar, 36 x 27 satuan (SVG 360 x 270, sama dengan isi-tanah.svg), miring 0. Butirnya di y 26-226, semuanya utuh, dan ruang udaranya tembus. Kosong: y 0-26 untuk nama, y 226-270 untuk batang persen. Titik untuk label: daun (21, 45), butir krem (170, 58), butir cokelat (131, 36), selaput air (208, 43), ruang udara (292, 62)."""
    a = _acak(21); J = _halus3([(-17.4, 0, 5.6), (-11.5, 0, 4.2), (-5.6, 0, .9), (.8, 0, 1.6), (6.4, 0, -1.4), (10.6, 0, -5.6), (15.4, 0, -8.6)], 14); jr = lambda x, z: min(math.hypot(p.x - x, p.z - z) for p in J[::3]); B = lambda s: lambda x, z, r: abs(x) + r < 17.75 and abs(z) + r < 9.75 and jr(x, z) > r + s
    R = [3.5, 3.25, 3.0, 2.85, 2.7, 2.6, 2.45, 2.3, 2.1, 1.9]; P = _tabur(R, a, (-17, 17, -9, 9), [], .26, 9000, B(.6)); os = _tabur([1.75, 1.6, 1.5, 1.35, 1.2], a, (-16, 16, -8.2, 8.2), P, .14, 9000, B(.5)); kc = _tabur(sorted([a.uniform(.34, 1.10) for _ in range(74)], reverse=True), a, (-17.4, 17.4, -9.5, 9.5), P + os, .04, 1500, B(.40))
    m = _mw('butir pasir besar', .40, .35, .12, benjol=.25, frek=3.6, jarak=.05, bintik=.10, frek2=4); pal = [('#e0c48c', '#f0dcb0', '#c39f63'), ('#d9b97f', '#ecd3a2', '#b98f58'), ('#e8d3a6', '#f5e8c8', '#cdb07a'), ('#cfa878', '#e4c598', '#a97e50')]
    for i, (x, z, r) in enumerate(P): _butir_bulat(x, z, r, pal[i % 4], 30 + i, m)
    _sebar(_bentuk_remah(16, 3, .42, 1.4, (1, .9, .95)), [(x, 0, z) for x, z, r in kc], [r * 1.02 for _, _, r in kc], _palet(len(kc), ('#8a5a38', '#a06c44', '#6f452b', '#7c4e30', '#94603a'), 4), _mw('butir halus', .8, .05, benjol=.45, frek=6, jarak=.05, bintik=.2, frek2=8))
    for i, (x, z, r) in enumerate(os): _serpih_organik(x, z, r, i + 2)
    S = [([tuple(p) for p in J], [.42 * (1 - .55 * i / len(J)) for i in range(len(J))], warna('#f3e4bf'), warna('#e2cd9f'))]
    for i in range(6, len(J) - 4):
        for s in (-1, 1): p = J[i]; d = (J[i + 1] - J[i - 1]).normalized(); q = Vector((-d.z, 0, d.x)) * s; e = (q + d * a.uniform(-.5, .7)).normalized(); l = a.uniform(.5, 1.25); S.append(([tuple(p), tuple(p + e * l * .5 + d * a.uniform(-.1, .1)), tuple(p + e * l + d * a.uniform(-.25, .25))], [.05, .04, .022], warna('#e6d3a4'), warna('#efe0b8')))
    _pembuluh(S, _mw('akar diperbesar', .6, .1, .2, benjol=.2, frek=5, jarak=.03), 12)
    G = [(x, z, r * .98) for x, z, r in P + kc + os]; _air_kapiler(G, .27, .14, (-17.95, 17.95, -9.95, 9.95), .04, .9, .5, mat('air tanah', '#4fa6e6', .06, lapis=1, alfa=.88, pijar=.06))
    _terang(2.7); lampu((-14, -18, 14), 1500, 9, '#fff3e2', (0, 0, 0)); kamera_datar(36, 0, (0, 0, -.9)); return dict(tembus=True, terang=.06)
def _serpih_organik(x, z, r, b=1):
    """Sisa daun yang membusuk: potongan daun cokelat gelap bertulang, tepinya sobek dan berlubang."""
    a = _acak(b); q0 = a.uniform(-.7, .7); e = Vector((cos(q0), 0, sin(q0))); f = Vector((-sin(q0), 0, cos(q0))); C = [warna(c) for c in ('#2f2219', '#4a3324', '#7a5636', '#1f1610')]; L, H = r * 1.12, r * .80; lb = [(a.uniform(-.6, .6), a.choice((-1, 1)) * a.uniform(.3, .55), a.uniform(.09, .17)) for _ in range(3)]; V, W, F, id_ = [], [], [], {}; nu, nv = 110, 70
    tepi = lambda u, s: H * max(0, 1 - abs(u) ** 2.4) ** .62 * (1 + .20 * _de(u * 3.2, s * 4, b * 3) + .10 * _de(u * 11, s * 4, b)) * (1 - .45 * max(0, _de(u * 2.1, s * 9, b * 5)))
    for i in range(nu + 1):
        for j in range(nv + 1):
            u = -1 + 2 * i / nu; v = -1 + 2 * j / nv; t = tepi(u, 1 if v > 0 else -1); p = L * u; q = v * t; tl = abs(v) * H; rk = min(abs(((u * 1.0 + abs(v) * .55 + 9) * 4.2) % 1 - .5) * 2, 1); d = max(0, 1 - tl / (.075 * r)) + .55 * max(0, 1 - (1 - rk) / .16) * (abs(v) > .06); h = -.32 * r * (1 - (q / H) ** 2) + .16 * r * _awut(p / r * 1.4, q / r * 1.4, b, 3) - .05 * r * d; id_[i, j] = len(V); V.append(tuple(Vector((x, -.18 + h, z)) + e * p + f * (q + .10 * r * sin(u * 2)))); W.append(_aduk(_aduk(C[0], C[1], .5 + 1.3 * _awut(p / r * 1.8, q / r * 1.8, b, 4)), C[2], d)[:3])
    bolong = lambda u, v: any(math.hypot(u - p, (v - q) * .7) < s for p, q, s in lb); F = [(id_[i, j], id_[i + 1, j], id_[i + 1, j + 1], id_[i, j + 1]) for i in range(nu) for j in range(nv) if not bolong(-1 + 2 * (i + .5) / nu, -1 + 2 * (j + .5) / nv)]; o = _jala_np('sisa daun', V, F, W, _mw('sisa daun', .85, .05, benjol=.3, frek=7, jarak=.03)); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .05 * r; return o

# ---------- tanaman: pH, unsur hara, pot kacang, bintil akar ----------
def _tanah_kaki(x, y, z, r, h, b=1, n=420, w=REMAH_A, isi='#3a281c'):
    """Gundukan kecil tanah remah di pangkal tanaman; alasnya rata di z."""
    a = _acak(b); _isi_gunduk(x, y, z, r * .93, h * .9, isi, 2.2); P, R = _tumpuk(n, x, y, z, r, h, a, lambda: r * (.035 + .10 * a.random() ** 2.4), .3, 2.2); _sebar(_bentuk_remah(12, 2, .6), P, R, _palet(n, w, b), _mw('remah kaki', .95, benjol=.45, frek=12, jarak=.035, bintik=.2, frek2=9), b)
def _campur_daun(dasar, warna_, f):
    """Warna daun jagung: fungsi dasar yang ditimpa warna_ sebanyak f(T, U) = 0..1."""
    return lambda T, U: _aduk_np(dasar(T, U), warna_, f(T, U))
def _daun_hara(kurang):
    """wr untuk _jagung menurut unsur yang kurang: '' (sehat), 'N', 'P', 'K', 'Fe', atau 'pucat'."""
    sehat = _hijau_daun('#3c8434', '#6bab48', '#bfdc93'); kuning = _hijau_daun('#cfba00', '#e8d41c', '#f3e88a')
    def wr(i, n):
        t = i / max(1, n - 1)
        if kurang == 'N': k = max(0, min(1, 1.55 - 2.6 * t)); h = _hijau_daun('#6f9f38', '#97bd52', '#cbdc96'); return lambda T, U: _aduk_np(h(T, U), kuning(T, U), np.clip(k + .25 * k * T, 0, 1)) if k < 1 else _aduk_np(kuning(T, U), '#b98a4a', .60 * _lembut(.88, 1, T))
        if kurang == 'P': h = _hijau_daun('#3f6b3a', '#577f4a', '#a9b98a'); k = max(.25, 1.15 - .9 * t); return lambda T, U: _aduk_np(h(T, U), _wnp(T, [(0, '#6d3c66'), (1, '#8d3f74')]), k * np.clip(.35 * T + 1.0 * np.abs(U) ** 1.6 + .30 * _lembut(.6, 1, T), 0, 1) * (np.abs(U) > .10))
        if kurang == 'K': k = max(0, min(1, 1.5 - 2.3 * t)); return lambda T, U: _aduk_np(_aduk_np(sehat(T, U), '#d9b52a', k * _lembut(.34, .56, np.abs(U) + .34 * (T - .3))), '#7a431c', k * _lembut(.54, .68, np.abs(U) + .36 * (T - .3)))
        if kurang == 'Fe': k = max(0, min(1, 2.6 * t - .70)); return lambda T, U: _aduk_np(sehat(T, U), _aduk_np(kuning(T, U), '#3f8a34', np.maximum.reduce([_lembut(.17, .10, np.abs(U)), .9 * _lembut(.11, .04, np.abs(np.abs(U) - .42)), .9 * _lembut(.10, .04, np.abs(np.abs(U) - .72))])), np.full(T.shape, k))
        if kurang == 'pucat': return _hijau_daun('#5a9a40', '#86b955', '#cbe0a0')
        return sehat
    return wr
def _pasang_jagung(D, S): _pasang_daun(D, _mw('daun jagung', .62, .06, .06, benjol=.15, frek=20, jarak=.01)); _pembuluh(S, _mw('batang jagung', .6, .08, .05), 10)
def t8_tanaman_ph():
    """Tujuh tanaman untuk alat kapur, 70 x 16 satuan: 7 kotak @ 10 x 16 (SVG 100 x 160), miring 5, alasnya (kaki gundukan tanah atau pot) di y = 156, sumbu tanamannya di tengah kotak (x = 50). Jagung: 1 kerdil keunguan (daun teratasnya y = 100), 2 hijau sedang (y = 52), 3 hijau tinggi subur bertongkol (malainya y = 7), 4 sedang dengan daun muda kuning bertulang hijau (y = 52). Hortensia dalam pot: 5 biru, 6 ungu, 7 merah muda (y 64-156)."""
    X = _kotak_sel(7, 10); m = 5; c = cos(rad(m)); z0 = (8 - 15.6) / c + .16; D, S = [[], [], []], []
    for x, H, n, kr, dt, tb, b in ((X[0], 5.0, 6, 'P', dict(malai=False, tongkol=0, batang=('#7a4a62', '#8d6a58')), .85, 3), (X[1], 9.5, 8, 'pucat', dict(malai=False, tongkol=0), .95, 5), (X[2], 14.5, 11, '', dict(malai=True, tongkol=2), 1.15, 8), (X[3], 9.5, 8, 'Fe', dict(malai=False, tongkol=0), .95, 11)): _tanah_kaki(x, 0, z0 - .1, 2.6, .72, b); dt = dict(dt); _jagung(D, S, x, 0, z0 + .45, H - .45, b, n, _daun_hara(kr), min(1.05, .115 * H), .18, min(6.1, .66 * H), tebal=tb, lk=(1.9, 2.5), a0=.32, acak=.62, **dt)
    _pasang_jagung(D, S); tm = _mw('tanah pot', .95, benjol=.5, frek=9, jarak=.05)
    for x, w, b in ((X[4], ('#2f4fc4', '#4a6fe0', '#6f92ee', '#a4bdf8'), 4), (X[5], ('#7a3fb8', '#9560cf', '#b48ae0', '#d6bdf0'), 6), (X[6], ('#d8306f', '#ea5a8d', '#f58aae', '#fcc0d3'), 9)): _pot(x, 0, 2.25, 2.95, '#c4643a', z0 - .1); _tanah_bulat(x, 0, z0 - .1 + 2.95 * .88, 1.95, .14, lambda dx, dy: warna('#4a3324'), tm, 50, .09); _hortensia(x, 0, z0 + 2.45, w, 2.42, b)
    _terang(2.7); lampu((-30, -26, 20), 5200, 14, '#fff6e6', (0, 0, 0)); kamera_datar(70, m); return dict(tembus=True, terang=.24, kontras='AgX - Punchy')
def t8_daun_hara():
    """Lima jagung muda berdaun enam, 36 x 17 satuan (SVG 360 x 170, sama dengan daun-hara.svg): 5 kotak @ 7,2, miring 5, kaki gundukan tanahnya di y = 120, sumbunya di x = 36, 108, 180, 252, 324; y 125-170 kosong untuk nama. 1 sehat; 2 kurang N (daun terbawah kuning merata); 3 kurang P (kerdil, daun bawah keunguan, puncaknya y = 57; yang lain y 15-20); 4 kurang K (tepi daun bawah cokelat kering); 5 kurang Fe (daun teratas kuning, tulang daunnya hijau)."""
    X = _kotak_sel(5, 7.2); m = 5; z0 = (8.5 - 12.0) / cos(rad(m)) + .14; D, S = [[], [], []], []
    for x, H, kr, b in ((X[0], 11.2, '', 4), (X[1], 10.4, 'N', 7), (X[2], 6.4, 'P', 12), (X[3], 10.6, 'K', 9), (X[4], 10.6, 'Fe', 15)):
        _tanah_kaki(x, 0, z0 - .1, 2.1, .62, b + 40, 340); ungu = kr == 'P'; a = _acak(b); wr = _daun_hara(kr); z1 = z0 + .3; r = .20 if not ungu else .15; c1, c2 = (warna('#7a4a62'), warna('#8d6a58')) if ungu else (warna('#7fa850'), warna('#a9c96f')); T = [Vector((x + .06 * H * .1 * sin(3 * t / 10), 0, z1 + .50 * H * t / 10)) for t in range(11)]; S.append(([tuple(p) for p in T], [r * (1.15 - .55 * i / 10) for i in range(11)], c1, c2))
        for i in range(6): t = i / 5; p = T[round(1 + 8.6 * t)]; sisi = 1 if i % 2 == 0 else -1; _daun_jagung(D, tuple(p), (0 if sisi > 0 else pi) + a.uniform(-.22, .22), [.72, .60, .48, .34, .20, .04][i] * a.uniform(.94, 1.06), min(H, 10.8) * [.33, .375, .40, .415, .45, .45][i], (.92 if not ungu else .62) * [.80, .92, 1.0, 1.0, .92, .74][i], [1.85, 1.85, 1.8, 1.6, 1.25, .60][i], wr(i, 6), b * 7 + i, puntir=a.uniform(.75, 1.05) * sisi)
    _pasang_jagung(D, S); _terang(2.7); lampu((-16, -26, 18), 3400, 12, '#fff6e6', (0, 0, 0)); kamera_datar(36, m); return dict(tembus=True, terang=.24, kontras='AgX - Punchy')
def _kacang(D, S, x, y, z, H, b=1, w=('#3f8a38', '#72b04c'), n=9, L=1.35, batang='#8fae5c', polong=0, tebal=1, lebar=.62):
    """Tanaman kacang setinggi H: batang tegak, tangkai daun berselang-seling, dan tiga anak daun di tiap tangkai. D untuk _daunan, S untuk _pembuluh."""
    a = _acak(b); c = warna(batang); g = a.uniform(-.5, .5); q = lambda t: Vector((x + .035 * H * sin(4 * t + g), y, z + H * .88 * t)); r = (.030 * H ** .75 + .02) * tebal; S.append(([tuple(q(i / 18)) for i in range(19)], [r * (1 - .62 * i / 18) for i in range(19)], c, warna('#a9c974')))
    for i in range(n):
        t = .14 + .86 * i / max(1, n - 1); p = q(t); s = 1 if i % 2 == 0 else -1; az = (0 if s > 0 else pi) + a.uniform(-.75, .75); k = .74 + .36 * sin(pi * min(1, .15 + t * .8)); k *= .72 if i == n - 1 else 1; e = Vector((cos(az), sin(az) * .8, a.uniform(.45, .85) + .8 * (i == n - 1))).normalized(); lp = L * .92 * k; m = p + e * lp * .55 + Vector((0, 0, .06 * lp)); u = p + e * lp; S.append(([tuple(p), tuple(m), tuple(u)], [r * .42, r * .36, r * .30], c, warna('#a9c974'))); d0 = Vector((e.x, e.y, a.uniform(-.25, .20))).normalized(); lt = Vector((-d0.y, d0.x, 0)).normalized()
        for j, (f, h) in enumerate(((0, 1.0), (1, .88), (-1, .88))): d = (d0 * (.35 if f else 1) + lt * f * .95 + Vector((0, 0, a.uniform(-.14, .14)))).normalized(); o = u - (d0 * .20 * L * k if f else Vector((0, 0, 0))); wa = campur(w[0], w[1], a.random()); D.append((tuple(o), tuple(d), (0, -.55, 1), L * k * h * a.uniform(.92, 1.08), L * k * h * lebar * 1.05, a.uniform(.35, .85), .18, wa, campur(wa, '#c9e08a', .22)))
    for i in range(polong): p = q(.22 + .5 * i / max(1, polong)); s = 1 if i % 3 else -1; e = Vector((s * .75, -.5, -.55)).normalized(); l = .11 * H; S.append(([tuple(p + e * l * j / 8 + Vector((0, 0, -.03 * l * j))) for j in range(9)], [.017 * H * max(.2, sin(pi * (.08 + .86 * j / 8)) ** .6 * (1 + .18 * (j % 2))) for j in range(9)], warna('#86ad4c'), warna('#a9c76a')))
def _bentuk_kacang(t): return sin(pi * min(1, t * .95 + .05) ** .78) ** .72
def _bintilkan(D, n, r, b=1, muka=None, w=('#e2b79c', '#d99b8a', '#eccbb0', '#cf8d80'), nama='bintil', boleh=None):
    """Menempelkan n bintil bulat berjari-jari r = (kecil, besar) di akar-akar D (hasil _akar), kebanyakan dekat pangkalnya. boleh(p, k): menyaring titik akar p yang berjari-jari k."""
    a = _acak(b); T = [(p, k, i / len(P)) for P, R, *_ in D for i, (p, k) in enumerate(zip(P, R)) if 0 < i < len(P) - 1 and (boleh is None or boleh(p, k))]; P, R = [], []; K = [(1.2 - q) ** 1.5 for *_, q in T]
    for (x, y, z), k, _ in a.choices(T, K, k=n * 6):
        s = a.uniform(*r); q = a.uniform(0, 6.3); p = (x + (k + s * .7) * cos(q), y - s * .55, z + (k + s * .7) * sin(q)); 
        if muka: p = (p[0], muka(p[0], p[2]) - s * .45, p[2])
        if all(math.dist(p, o) > (s + t) * .80 for o, t in zip(P, R)): P.append(p); R.append(s)
        if len(P) >= n: break
    _sebar(_bentuk_remah(8, 4, .20, 1.3, (1, 1, .90)), P, R, _palet(len(P), w, b), _mw(nama, .55, .15, .18, benjol=.25, frek=9, jarak=.03), b); return P, R
def t8_pot_kacang():
    """Tujuh pot bening untuk alat kacang, 56 x 24 satuan: 7 kotak @ 8 x 24 (SVG 80 x 240), miring 4. Pot selebar 70 di tengah kotak, bibirnya y = 158, dasarnya y = 235, permukaan pasir y = 165; akarnya terlihat di balik kacanya. 1 cm = 1,9 satuan. 1 kacang kuning kerdil tanpa bintil (puncaknya y = 142); 2 kacang hijau, 40 bintil (y = 93); 3 kacang hijau tanpa bintil (y = 93); 4 kacang hijau, 8 bintil (y = 91); 5 jagung kuning kerdil (y = 130); 6 jagung hijau tinggi (y = 22); 7 pot berisi pasir saja, belum ditanami."""
    X = _kotak_sel(7, 8); m = 4; c = cos(rad(m)); Z = lambda y: (12 - y / 10) / c; zb, zs, zr = Z(235) + .22, Z(165), Z(158); a = _acak(6); g = _kaca_tipis(tepi=.85, nama='pot bening'); D, S, DJ, SJ, A, N = [], [], [[], [], []], [], [], []; ps = _mw('pasir pot', .95, benjol=.5, frek=16, jarak=.03, bintik=.28, frek2=16); C = [warna(w) for w in ('#d9c08e', '#ecdcb2', '#bfa372')]; jr = lambda z: 3.16 + .30 * (z - zb) / (zr - zb)
    for i, x in enumerate(X):
        o = [(0, zb), (2.98, zb), (3.12, zb + .06), (3.17, zb + .16)] + [(3.17 + .33 * k / 6, zb + .16 + (zr - zb - .32) * k / 6) for k in range(1, 7)] + [(3.58, zr - .10), (3.58, zr - .02), (3.50, zr), (3.38, zr - .03)] + [(3.36 - .33 * k / 6, zr - .16 - (zr - zb - .5) * k / 6) for k in range(7)] + [(2.9, zb + .22), (0, zb + .22)]; tanpa_bayang(bubut(o, g, (x, 0, 0), seg=120)); w = lambda px, py, pz: _aduk(_aduk(C[0], C[1], .5 + 1.0 * _awut(px * 1.3, py * 1.3, pz * 1.3, 5)), C[2], max(0, 1.3 * _awut(px * 5, pz * 5, 2, 3)))
        rp = lambda z: jr(z) - .24; _medan(lambda u, v: (x + rp(zb + .24 + (zs - zb - .24) * v) * cos(2 * pi * u), rp(zb + .24 + (zs - zb - .24) * v) * sin(2 * pi * u), zb + .24 + (zs - zb - .24) * v), w, 150, 60, ps); _medan(lambda u, v: (x + rp(zs) * v * cos(2 * pi * u), rp(zs) * v * sin(2 * pi * u), zs + .10 * _awut(v * 3 * cos(2 * pi * u) + i * 9, v * 3 * sin(2 * pi * u), 1, 4) * (1 - v ** 6)), w, 90, 24, ps); muka = lambda px, pz, x=x: -(max(.05, rp(max(zb + .3, min(zs, pz))) ** 2 - (px - x) ** 2)) ** .5; B = []
        jg = i > 3; kecil = i in (0, 4)
        if i == 6: break
        for k in range(7 if jg else 6): _akar(B, (x + (k - (3 if jg else 2.5)) * .20, 0, zs - .05), ((k - (3 if jg else 2.5)) * .42, 0, -1), (3.4 if kecil else 5.8) * a.uniform(.8, 1.1), .10 if kecil else .15, a, muka, 16, .30, .10, .55 if not kecil else .35, w=('#f7eed8', '#eadcba'), tingkat=2, buka=.95, timbul=.85)
        B = [([q for q in P if abs(q[0] - x) < rp(max(zb, min(zs, q[2]))) - .22 and zb + .45 < q[2] < zs + .02], R, *k) for P, R, *k in B]; A += [(P, R[:len(P)], *k) for P, R, *k in B if len(P) > 2]
        if i in (1, 3): _bintilkan([b for b in A if abs(b[0][0][0] - x) < 3.4], 40 if i == 1 else 8, (.14, .27) if i == 1 else (.18, .24), 5 + i, muka, ('#e0a592', '#d98877', '#e8b8a2', '#cf7a6c'), boleh=lambda p, k, x=x: abs(p[0] - x) < 2.35 and k > .035)
    kun = ('#d8cc12', '#ece03a'); _kacang(D, S, X[0], 0, zs, 2.3, 3, kun, 5, .82, '#b9b45c'); _kacang(D, S, X[1], 0, zs, 7.2, 5, n=11, L=1.46, polong=5); _kacang(D, S, X[2], 0, zs, 7.2, 8, n=11, L=1.46, polong=5); _kacang(D, S, X[3], 0, zs, 7.4, 12, n=11, L=1.46, polong=5); _jagung(DJ, SJ, X[4], 0, zs, 3.5, 4, 6, lambda i, n: _hijau_daun('#d6c812', '#e9dc36', '#f4eda0'), .34, .15, 2.5, False, 0, ('#b3b25a', '#cfc875'), .85, sampai=.70); _jagung(DJ, SJ, X[5], 0, zs, 14.3, 9, 11, None, 1.0, .15, 5.0, True, 2, tebal=1.0, lk=(1.9, 2.5), a0=.30, acak=.55)
    _daunan(D, _mw('daun kacang', .5, .22, .08, benjol=.2, frek=12, jarak=.015), 10, _bentuk_kacang); _pembuluh(S, _mw('batang kacang', .6, .1), 9); _pasang_jagung(DJ, SJ); _pembuluh(A, _mw('akar pot', .7, .1, .1), 7); _terang(2.7); lampu((-22, -26, 16), 3800, 13, '#fff6e6', (0, 0, 0)); kamera_datar(56, m); return dict(tembus=True, terang=.24, kontras='AgX - Punchy')
def t8_akar_bintil():
    """Bintil akar, 36 x 22 satuan (SVG 360 x 220), miring 0. Kiri: sebongkah tanah yang dibelah x 12-192, permukaannya y = 60 dan dasarnya y 205-215; batang kacang di x = 100 dengan daun di y 5-55; akarnya berbintil krem kemerahan, dan bintil yang diperbesar ada di (133, 112). Kanan: satu bintil dibelah, pusatnya (275, 140), jari-jari 55; bagian dalamnya merah muda sampai jari-jari 40, dan akarnya lewat di sebelah kiri atasnya."""
    a = _acak(8); r = np.random.default_rng(3); zt = 5.0; at = lambda x: zt + .10 * _fbm(x, 0 * x, .5, 3, 2) - .5 * np.clip((np.abs(x + 7.8) - 8.0) / 1.0, 0, 1) ** 2; bw = lambda x: -9.9 + 4.2 * np.clip((np.abs(x + 7.8) - 4.8) / 4.2, 0, 1) ** 2.6 + .5 * _fbm(x, 0 * x, .45, 4, 6)
    def fn(X, Z): T, W, s = _lapis_tanah(X, Z, [at(X), at(X) - .22, -22, -30, -40, -50], 33); return T + .22 * _fbm(X, Z, .22, 3, 8), W * (1.0 + .30 * _lembut(3, -9, Z))[..., None]
    rm = _mw('tanah bintil', .95, benjol=.55, frek=8, jarak=.05, bintik=.22, frek2=7); muka = _dinding(-16.8, 1.2, at, bw, fn, rm, .05, 0, 'dinding bintil'); o = bpy.data.objects['dinding bintil']
    for v in o.data.vertices: k = max(0, (abs(v.co.x + 7.8) - 8.0) / 1.0); v.co.x -= math.copysign(k * (.40 + .75 * _de(v.co.z * .45, 2) + .22 * _de(v.co.z * 1.3, 5)), v.co.x + 7.8); v.co.y += .8 * k * k
    n = 2600; x = r.uniform(-16.2, .6, n); z = np.array([r.uniform(float(bw(np.array(p))) + .35, zt - .1) for p in x]); R = .04 + .16 * r.random(n) ** 3; _sebar(_bentuk_remah(16, 2, .6), [(p, muka(p, q) - .3 * k, q) for p, q, k in zip(x, z, R)], R, _palet(n, REMAH_A, 2), rm); _rumput((-16.2, .5, -.3, .6), 900, ('#6fa544', '#86bb52', '#5a9140'), (.25, .85), .05, lambda x, y: float(at(np.array(x))), 5, .6, _mw('rumput bintil', .6, sss=.08), .4)
    B = []; x0 = -8.0; _akar(B, (x0, 0, zt - .05), (.02, 0, -1), 11.6, .40, a, muka, 24, .10, .06, .25, w=('#e9d9b4', '#d8c294'), tingkat=1, buka=1.1, timbul=.95)
    for k, (dz, s, L) in enumerate(((.5, 1, 8.6), (.7, -1, 8.2), (1.6, 1, 8.8), (1.9, -1, 8.4), (3.0, 1, 7.2), (3.3, -1, 7.0), (4.8, 1, 5.4), (5.2, -1, 5.4))): _akar(B, (x0 + s * .15, 0, zt - dz), (s * 1.0, 0, -.42 - .10 * k), L, .22, a, muka, 20, .22, .05, .42, w=('#ecdfbf', '#d8c294'), tingkat=2, buka=.9, timbul=.95)
    B = [(P[:next((i for i, q in enumerate(P) if not -16.0 < q[0] < .4 or q[2] > zt + .02 or q[2] < float(bw(np.array(q[0]))) + .4), len(P))], R, *k) for P, R, *k in B]; B = [(P, R[:len(P)], *k) for P, R, *k in B if len(P) > 2]; _pembuluh(B, _mw('akar bintil', .7, .1, .12, benjol=.25, frek=8, jarak=.03), 10); BP, BR = _bintilkan(B, 46, (.22, .50), 4, muka); p0 = (-4.7, muka(-4.7, -.2) - .25, -.2); _sebar(_bentuk_remah(2, 4, .22, 1.6), [p0], [.62], _palet(1, ('#dfa58f',), 1), _mw('bintil', .55, .15, .18, benjol=.25, frek=9, jarak=.03))
    D, S = [], []; _kacang(D, S, x0, -.45, zt - .35, 5.6, 6, n=5, L=2.25, polong=0, tebal=2.0); _daunan(D, _mw('daun kacang', .5, .22, .08, benjol=.2, frek=12, jarak=.015), 12, _bentuk_kacang); _pembuluh(S, _mw('batang kacang', .6, .1), 12)
    # bintil yang diperbesar dan dibelah
    cx, cz, R0 = 9.5, -3.0, 5.5; k1, k2 = warna('#d9b48c'), warna('#c4946c'); T, F = _ico(6); f = lambda n: R0 * (1 + .035 * noise.fractal(n * 2.2, 1, 2, 4) + .012 * noise.fractal(n * 9, 1, 2, 3)); V = [(cx + f(n) * n.x, 2.0 + f(n) * n.y * .9, cz + f(n) * n.z) for n in T]; W = [_aduk(k1, k2, .5 + 1.2 * noise.fractal(n * 3, 1, 2, 4))[:3] for n in T]; o = _jala_np('kulit bintil', V, F, W, _mw('kulit bintil', .7, .08, .12, benjol=.5, frek=7, jarak=.05, bintik=.2, frek2=8)); C = [warna(w) for w in ('#d9605c', '#ee9790', '#f8c9bd', '#f4e0c4', '#d9b48c', '#b8434a')]
    def isi(p, d, Rj):
        u = d / Rj; q = _aduk(C[0], C[1], .5 + 1.3 * _awut(p.x * .8, p.z * .8, 2, 4)); v = noise.voronoi(Vector((p.x * 2.1, 0, p.z * 2.1)))[0]; q = _aduk(q, C[5], .8 * max(0, 1 - (v[1] - v[0]) / .16)); q = _aduk(q, C[2], .5 * max(0, 1 - v[0] / .22)); k = (d - 1.30 + .16 * _awut(p.x, p.z, 4, 3)); q = _aduk(C[3], q, halus(-.10, .10, k)); th = math.atan2(p.z - cz, p.x - cx); bk = max(0, 1 - math.hypot(((th * 7 / pi) % 1 - .5) * 2.4, (d - .92) * 4.2)); q = _aduk(q, warna('#b98a5a'), .9 * min(1, bk * 1.8)); return _aduk(C[4], q, halus(.16, .34, d))
    _muka_pecah(o, .4, isi, .16, _mw('isi bintil', .5, .22, .15, benjol=.35, frek=8, jarak=.04), 420, 150, (cx, .4, cz)); c1, c2 = warna('#ecdfbf'), warna('#d8c294'); P = _halus3([(2.0, 1.6, 11.6), (3.2, 1.6, 7.6), (4.3, 1.6, 3.6), (4.5, 1.6, .2), (3.7, 1.6, -3.4), (3.0, 1.6, -6.6), (3.3, 1.6, -9.6)], 9); Q = []; _pembuluh([([tuple(p) for p in P], [(.98 + .10 * _de(i * .25, 3)) * min(1, .10 + ((len(P) - 1 - i) / 20) ** .6) for i in range(len(P))], c1, c2)], _mw('akar diperbesar', .65, .1, .15, benjol=.4, frek=5, jarak=.05), 22); [Q.append(([tuple(P[i]), tuple(P[i] + Vector((s * l * .5, -.2, a.uniform(-.2, .2)))), tuple(P[i] + Vector((s * l, -.3, a.uniform(-.5, .5))))], [.07, .05, .025], c1, c1)) for i in range(4, len(P) - 3, 2) for s in (-1, 1) for l in [a.uniform(1.2, 2.0)] if not (s > 0 and -8.6 < P[i].z < 2.4)]; _pembuluh(Q, _mw('rambut akar', .7, 0, .1), 8)
    _terang(2.7); lampu((-14, -18, 14), 1500, 9, '#fff3e2', (0, 0, 0)); kamera_datar(36, 0); return dict(tembus=True, terang=.10)

# ---------- isi meja sarapan, lab tanah ----------
def t8_sarapan_benda():
    """Isi meja sarapan untuk alat sarapan, 44 x 26 satuan (SVG 440 x 260), miring 25. Baris 1 (y 0-80) dan baris 2 (y 80-160): 8 kotak @ 110 x 80. Baris 1: nasi, tempe goreng, telur mata sapi, tumis bayam. Baris 2: ikan tongkol, garam dalam wadah plastik, piring keramik, kotak kosong. Baris 3 (y 160-260): meja kayu x 50-390, permukaannya y 170-230, kakinya sampai y = 258."""
    m = 25; s, c = sin(rad(m)), cos(rad(m)); X = _kotak_sel(4, 11); Y = lambda v: (13 - v) / s; y1, y2 = Y(5.4), Y(13.4)
    with Kumpul() as g: _nasi(0, 0, 0, .90, .84, 2300, 5)
    induk(g.isi, (X[0], y1, 0), (0, 0, .4), 4.3)
    tp = _bahan_tempe()
    with Kumpul() as g: [kubus((1.12, .84, .23), (a, b, z), tp, .07, r, 4) for a, b, z, r in ((-.66, .30, .125, (0, 0, .16)), (.58, .36, .125, (0, 0, -.20)), (-.10, .06, .37, (.10, .04, .42)), (.26, -.52, .40, (.86, 0, -.10)))]
    induk(g.isi, (X[1] - .1, y1 - .6, 0), (0, 0, 0), 3.75)
    _telur((0, 0, 0), .96); g = [o for o in kit.kol.objects if o.parent is None and o.type == 'EMPTY'][-1]; g.location = (X[2], y1, 0); g.rotation_euler = (.06, 0, 2.2); g.scale = (3.85,) * 3
    with Kumpul() as g: _bayam(0, 0, 0, .92, 6)
    induk(g.isi, (X[3], y1, 0), (0, 0, 0), 4.0)
    _tongkol_goreng((X[0] + .45, y2, .40), .0, 3.05).rotation_euler = (rad(40), rad(-7), .06)
    # garam dalam wadah plastik bening, sama dengan yang ada di gambar pembuka
    with Kumpul() as g:
        tanpa_bayang(kubus((4.9, 4.0, 4.5), (0, 0, 2.30), mat('plastik bening', '#dcebfa', .1, lapis=.8, alfa=.26), .55, seg=6)); _medan(lambda i, j: (-2.15 + 4.3 * i, -1.72 + 3.44 * j, 3.05 + .28 * _awut(i * 3.1, j * 2.6, 3, 4)), lambda *p: warna('#ffffff'), 60, 40, _mw('butir garam', .8, sss=.3, benjol=.9, frek=26, jarak=.05)); kubus((4.36, 3.5, 2.75), (0, 0, 1.62), mat('garam', '#ffffff', .85, sss=.25, benjol=.9, frek=22, jarak=.05), .35, seg=5); t = mat('tutup wadah', '#d9431f', .35, lapis=.5); kubus((5.25, 4.35, 1.05), (0, 0, 4.90), t, .34, seg=6); kubus((3.9, 3.0, .30), (0, 0, 5.50), t, .14, seg=4); kubus((3.5, .05, 1.45), (0, -2.02, 2.05), mat('label', '#fffdf5', .6), .02); teks('GARAM', .92, (0, -2.06, 2.05), mat('tulisan label', '#1f5fae', .6), tebal=.01)
    induk(g.isi, (X[1], Y(14.2), 0), (0, 0, 0), .92); r = 4.85; bubut([(q * r, z * r) for q, z in ((0, .045), (.50, .045), (.56, .02), (.60, .045), (.70, .085), (.97, .150), (1.0, .165), (1.005, .180), (.985, .190), (.96, .182), (.72, .122), (.665, .092), (.625, .072), (.58, .066), (0, .066))], _keramik('#fbfaf6'), (X[2], y2, -.1), seg=140, sudut=60)
    # meja kayu rendah: empat bilah papan, palang di bawahnya, dan empat kaki
    yb, yd = Y(17.0), Y(23.0); d = (yb - yd) / 4; kubus((33.4, yb - yd - .5, .3), (0, (yb + yd) / 2, -.45), mat('sela papan', '#4a2a14', .9), 0); [kubus((34, d - .17, .72), (0, yd + d * (i + .5), -.36), kayu('papan meja %d' % i, *(('#d59a5c', '#a86c38'), ('#cc9052', '#9f6431'), ('#dba365', '#b07440'), ('#d0955a', '#a56a38'))[i], .32, 'X', .42, .3), .10) for i in range(4)]; k = kayu('kaki meja', '#c1854a', '#8f592c', .5, 'Z', .45, .25); [kubus((1.5, 1.5, 3.05), (e * 15.3, y, -2.05), k, .16) for e in (-1, 1) for y in (yd + 1.1, yb - 1.1)]; kubus((29.6, .5, 1.25), (0, yd + .95, -1.30), kayu('palang meja', '#b97d44', '#87542a', .4, 'X', .45, .25), .06)
    _terang(2.6); lampu((-30, -34, 26), 5200, 14, '#fff3e0', (0, 0, 0)); kamera_datar(44, m); return dict(tembus=True, terang=.05)
def _cincin(x, y, h, m, r=3.0, t=.20):
    """Cincin logam pengambil contoh tanah: sisi depannya berjendela lebar, jadi tanahnya kelihatan. Tingginya h, jari-jari luarnya r."""
    n = 40; a0, a1 = rad(-90 + 63), rad(270 - 63); bubut([(r - t, 0), (r, 0), (r, h), (r - t, h)], m, (x, y, 0), a0, a1, 90, sudut=30); [bubut([(r - t, z0), (r + .03, z0), (r + .03, z1), (r - t, z1)], m, (x, y, 0), seg=120, sudut=30) for z0, z1 in ((0, .52), (h - .52, h))]; bubut([(r + b * cos(q), h - .06 + b * sin(q)) for b in (.09,) for q in [2 * pi * i / 10 for i in range(11)]], m, (x, y, 0), seg=120, sudut=60)
def _inti_tanah(x, y, h, jenis, k, b=1):
    """Isi cincin: silinder tanah. jenis: 'kebun', 'jalan', 'sawah'; k = 0 segar, 1 sesudah oven, 2 sesudah tanur."""
    R = [2.76, 2.60, 2.56][k]; H = h - [.16, .30, .62][k]; r = np.random.default_rng(b); a = _acak(b); j = {'kebun': 0, 'jalan': 1, 'sawah': 2}[jenis]
    P = [[('#3a281c', '#4f3726', '#69492f'), ('#7f6148', '#9a7a5c', '#b4926e'), ('#8f3d20', '#b5542c', '#d0713f')], [('#7d6040', '#94754f', '#a98a61'), ('#bfa27c', '#d2b78f', '#e2caa4'), ('#b1552c', '#c96a38', '#dc8450')], [('#5f6b69', '#74817d', '#8b9691'), ('#a5aba3', '#b9beb5', '#cbcfc6'), ('#a84f2c', '#c06538', '#d67f4e')]][j][k]
    def fn(U, Z):
        n = _fbm(U, Z, .8, 4, b); W = _wnp(.5 + .55 * n, [(0, P[0]), (.5, P[1]), (1, P[2])])
        if j == 0:   # remah berongga
            f1, f2, i = _sel(U + .2 * _fbm(U, Z, 1.1, 3, b + 3), Z + .2 * _fbm(U, Z, 1.1, 3, b + 4), 1.75, b); g1, g2, q = _sel(U, Z, 4.2, b + 1); po = _lembut(.55, .85, i) * _lembut(.42, .20, f1); T = .24 * (1 - 1.4 * f1) + .08 * (1 - 1.4 * g1) - .55 * po; W = _aduk_np(W, '#160e09' if k < 2 else '#4a1a0d', .75 * po + .45 * (1 - _lembut(0, .14, f2 - f1))); W = W * (.86 + .30 * i)[..., None]
        elif j == 1:   # padat, berlapis mendatar, hampir tanpa rongga
            e = _fbm(U + .5 * _fbm(U, Z, .5, 3, b + 5), Z + .35 * _fbm(U, Z, .45, 3, b + 6), .30, 5, b + 2, .58, 1.15); f1, f2, i = _sel(U, Z, 3.4, b + 4); T = .06 * e + .05 * _fbm(U, Z, 2.2, 5, b + 3) + .05 * (1 - 1.5 * f1); W = W * (.93 + .13 * e + .14 * i)[..., None]; W = _aduk_np(W, '#5a4128' if k < 2 else '#7a3318', .30 * (1 - _lembut(0, .10, f2 - f1)) + .30 * _lembut(-.45, -.9, e))
        else:   # liat halus, ada bekas akar berwarna karat
            T = .05 * _fbm(U, Z, .6, 3, b + 2); q = np.abs(_fbm(U, Z, .42, 3, b + 6, .5, .16)); W = _aduk_np(W, '#a8602f' if k < 2 else '#8a3a1c', [.75, .55, .35][k] * _lembut(.075, .01, q))
        if k:   # retak halus sesudah kering
            c1, c2, i = _sel(U + .25 * _fbm(U, Z, .7, 3, b + 7), Z + .25 * _fbm(U, Z, .7, 3, b + 8), [.62, .55, .60][j] * (1.25 if k == 2 else 1), b + 9); w = [.045, .035, .055][j] * (1.5 if k == 2 else 1); q = 1 - _lembut(.0, w, c2 - c1); T = T - .22 * q + (.10 * (i - .5) if k == 2 else 0); W = _aduk_np(W, '#2a1c12' if k == 1 else '#4a1a0d', .85 * q)
        return T, W * (1 + .8 * _serpih(U, Z, b))[..., None].clip(.4, 1.6)
    nx, nz = 230, 210; A = np.linspace(rad(-104), rad(104), nx + 1); Z = np.linspace(0, H, nz + 1); AA, ZZ = np.meshgrid(A, Z); T, W = fn(AA * R, ZZ); T = np.where(T > 0, T * (1 - _lembut(rad(54), rad(70), np.abs(AA))), T); bulat = np.clip((ZZ - (H - .22)) / .22, 0, 1) ** 2 * .18; Q = R + T - bulat; V = np.stack([x + Q * np.sin(AA), y - Q * np.cos(AA), ZZ], -1).reshape(-1, 3); i = (np.arange(nz)[:, None] * (nx + 1) + np.arange(nx)).ravel(); mt = _mw('inti tanah', [.85, .9, .28][j] if k == 0 else .95, [.05, 0, .55][j] if k == 0 else 0, benjol=[.5, .35, .15][j], frek=9, jarak=.04, bintik=[.2, .22, .10][j], frek2=9); _jala_np('inti tanah', V, np.stack([i, i + 1, i + nx + 2, i + nx + 1], -1), W.reshape(-1, 3), mt)
    G = np.linspace(0, 1, 46); S = np.linspace(0, 2 * pi, 121); GG, SS = np.meshgrid(G, S); px, py = GG * (R - .12) * np.cos(SS), GG * (R - .12) * np.sin(SS); T2, W2 = fn(px + 31, py + 17); zz = H + (T2 - T2.mean()) * [1.1, .6, .4][j] * (1 - .6 * GG ** 6) - .10 * GG ** 8; i = (np.arange(120)[:, None] * 46 + np.arange(45)).ravel(); _jala_np('atas inti', np.stack([x + px, y + py, zz], -1).reshape(-1, 3), np.stack([i, i + 1, i + 47, i + 46], -1), W2.reshape(-1, 3), mt)
    dalam = lambda px: (max(.02, R * R - (px - x) ** 2)) ** .5; muka = lambda px, pz: y - dalam(px) - .02
    if j == 0:   # remah lepas di permukaannya
        n = 420 if k < 2 else 900; u = r.uniform(rad(-61), rad(61), n); z = r.uniform(.1, H + .02, n); q = .05 + .20 * r.random(n) ** (3 if k < 2 else 2); _sebar(_bentuk_remah(14, 2, .6), np.stack([x + (R + .02) * np.sin(u), y - (R + .02) * np.cos(u), z], -1), q, _palet(n, P, b), mt)
    if j == 0 and k < 2:
        muka = lambda px, pz: y - dalam(px) - .13; D = []; [_akar(D, (x + e * 2.0, 0, H - .05), (a.uniform(-.7, .7), 0, -1), a.uniform(2.6, 5.0), q, a, muka, 14, .30, .06, .5, w=('#ecdcb8', '#cdb184') if k == 0 else ('#cbb48c', '#a88c62'), tingkat=2, buka=.9, timbul=.8) for e, q in ((-.95, .085), (-.35, .11), (.25, .08), (.85, .10), (1.15, .06))]; D = [(p, q, *c) for p, q, *c in D if all(abs(o[0] - x) < 2.45 and .1 < o[2] < H + .05 for o in p)]; _pembuluh(D, _mw('akar cincin', .7, .1, .08), 7)
        [antara((x + q * R * .7, y + e, H + .05), (x + q * R * .7 + .3, y + e - .1, H + .55), .05, mat('pangkal rumput', '#7fa04a' if k == 0 else '#b9a068', .7), .02, 8) for q, e in ((-.6, -.8), (.1, -1.3), (.65, -.6))]
    if j == 1: n = 16; u = r.uniform(rad(-80), rad(80), n); _sebar(_bentuk_pecah(8, 12, .1, (1, .6, .8)), np.stack([x + (R - .02) * np.sin(u), y - (R - .02) * np.cos(u), r.uniform(.5, H - .4, n)], -1), r.uniform(.10, .30, n), _palet(n, ('#8f8a80', '#a9a49a', '#7d7a74') if k < 2 else ('#a99a90', '#c0ada0'), b), _mw('kerikil jalan', .85, benjol=.4, frek=9), licin=False)
    if j == 2 and k == 0: silinder(R - .02, .05, (x, y, H + .06), mat('air sawah', '#9cc3d6', .03, lapis=1, alfa=.42), .02)
def _batu_bata(X, Z, y, m, boleh=None, u=(1.86, .80), t=1.2, sela=.10, b=1):
    """Dinding bata menghadap kamera: X = (x0, x1), Z = (z0, z1), muka depannya di y. boleh(x, z): baris bata yang dipasang."""
    a = _acak(b); n = round((Z[1] - Z[0]) / u[1]); h = (Z[1] - Z[0]) / n
    for j in range(n):
        z = Z[0] + h * (j + .5); x = X[0] - (u[0] / 2 if j % 2 else 0)
        while x < X[1] - .05:
            p, q = max(x, X[0]), min(x + u[0], X[1]); x += u[0]
            if q - p < .25: continue
            for p, q in ([(p, q)] if not boleh else boleh(p, q, z, h)):
                if q - p > .2: kubus((q - p - sela, t, h - sela), ((p + q) / 2, y + t / 2 + a.uniform(-.05, .05), z), a.choice(m), .09, seg=2)
def t8_lab_tanah():
    """Lab tanah untuk alat bongkar, 63 x 27 satuan (SVG 630 x 270), miring 12. Kiri: 3 x 3 kotak @ 90 x 90, cincin logam berjendela berisi tanah: 60 x 66 satuan, x 15-75, y 14-80 di tiap kotak. Baris: kebun, jalan setapak, sawah. Kolom: segar, sesudah oven (pucat, retak halus), sesudah tanur (jingga bata, remah). Lalu dua kotak @ 180 x 180 di y 0-180: oven berpintu kaca terbuka (x 270-450; rongganya x 310-410, raknya y = 130) dan tanur bata pijar (x 450-630; rongganya x 495-585, dasarnya y = 130)."""
    m = 12; s, c = sin(rad(m)), cos(rad(m)); zc = 3.5 / c; Y = lambda v: (17 - v) / s; Z = lambda v: (17 - v) / c; h = 5.42; b_ = _besi('#c3c9d3', .28)
    for i, jn in enumerate(('kebun', 'jalan', 'sawah')):
        for k in range(3): x, y = -27 + 9 * k, Y(8 + 9 * i) + 3.0; _cincin(x, y, h, b_); _inti_tanah(x, y, h, jn, k, 3 + 7 * i + k)
    # oven: rangka putih, rongga baja, rak kawat, pintu kaca terbuka ke kanan
    xo = 4.5; pt = mat('badan oven', '#d3dce6', .35, lapis=.5); z1 = Z(3.6); r0, r1 = Z(15.6), Z(5.9); D = 8.5; lo = 6.85
    lempeng([(xo - lo + q * (1 - cos(t)) if e < 0 else xo + lo - q * (1 - cos(t)), (q * (1 - sin(t)) if f < 0 else z1 - q * (1 - sin(t)))) for e, f, T in ((-1, -1, (0, 1, 2, 3, 4)), (1, -1, (4, 3, 2, 1, 0)), (1, 1, (0, 1, 2, 3, 4)), (-1, 1, (4, 3, 2, 1, 0))) for q in (.55,) for t in [pi / 2 * i / 4 for i in T]], .6, pt, (0, .30, 0), (pi / 2, 0, 0), ([(xo - 5, r0), (xo + 5, r0), (xo + 5, r1), (xo - 5, r1)],), .10)
    [kubus(u, p, pt, q) for u, p, q in (((1.7, D - .5, z1 - .1), (xo - 5.95, D / 2 + .3, z1 / 2), .25), ((1.7, D - .5, z1 - .1), (xo + 5.95, D / 2 + .3, z1 / 2), .25), ((10.4, D - .5, r0 - .1), (xo, D / 2 + .3, r0 / 2 - .05), .02), ((13.5, D - .5, z1 - r1 - .1), (xo, D / 2 + .3, (z1 + r1) / 2 + .02), .25), ((12.8, .6, z1 - .5), (xo, D - .2, z1 / 2), .1))]
    bj = mat('rongga oven', '#c7ccd4', .38, logam=.7); [kubus(u, p, bj, 0) for u, p in (((10, .1, r1 - r0), (xo, 7.3, (r0 + r1) / 2)), ((.08, 7.2, r1 - r0), (xo - 4.98, 3.7, (r0 + r1) / 2)), ((.08, 7.2, r1 - r0), (xo + 4.98, 3.7, (r0 + r1) / 2)), ((10, 7.2, .08), (xo, 3.7, r0 + .04)), ((10, 7.2, .08), (xo, 3.7, r1 - .04)))]
    silinder(1.75, .12, (xo, 7.2, (r0 + r1) / 2 + .9), mat('kisi kipas', '#8d95a1', .4, logam=.8), .03, (pi / 2, 0, 0)); [cincin_ for cincin_ in (pipa([(xo + q * cos(2 * pi * i / 40), 7.1, (r0 + r1) / 2 + .9 + q * sin(2 * pi * i / 40)) for i in range(40)], .06, mat('garis kipas', '#5d6572', .5), siklik=True) for q in (.5, .95, 1.4))]
    zr = Z(13.0); kw = _besi('#e6eaf0', .2); [antara((xo - 4.95, y, zr - .10), (xo + 4.95, y, zr - .10), .11, kw) for y in (.35, 3.6, 6.9)]; [antara((xo - 4.8 + .6 * i, .35, zr), (xo - 4.8 + .6 * i, 6.9, zr), .055, kw) for i in range(17)]; titik((xo, 4.2, r1 - .8), 160, '#ffc98a', .5)
    kubus((12.4, .16, .95), (xo, -.03, (z1 + r1) / 2 - .02), mat('panel oven', '#2f3a52', .4, lapis=.4), .05); kubus((3.5, .10, .72), (xo - 3.6, -.12, (z1 + r1) / 2 - .02), mat('layar oven', '#0c1210', .2, lapis=.8), .04); teks('105 °C', .66, (xo - 3.6, -.19, (z1 + r1) / 2 - .02), pijar('angka oven', '#ff7a1e', 1.15)); [silinder(.33, .25, (xo + q, -.18, (z1 + r1) / 2 - .02), mat('tombol oven' + w, w, .4, lapis=.5), .06, (pi / 2, 0, 0)) for q, w in ((3.4, '#e9edf3'), (4.6, '#37a06b'))]
    with Kumpul() as g:
        L, T = 11.6, r1 - r0 + 1.0; [kubus(u, p, pt, .14) for u, p in (((L, .55, .80), (L / 2, 0, .40)), ((L, .55, .80), (L / 2, 0, T - .40)), ((.80, .55, T), (.40, 0, T / 2)), ((.80, .55, T), (L - .40, 0, T / 2)))]; tanpa_bayang(kubus((L - 1.4, .14, T - 1.4), (L / 2, 0, T / 2), mat('kaca pintu', '#bcd8ea', .05, lapis=1, alfa=.35), .02)); antara((L - .5, -.7, T * .32), (L - .5, -.7, T * .68), .17, b_)
    induk(g.isi, (xo + 6.55, -.2, r0 - .5), (0, 0, rad(-80)), 1)
    # tanur: bata, mulut melengkung, dan bagian dalam yang pijar
    xt = 22.5; zl, za = Z(13.0), Z(5.0); R = 4.5; zq = za - R; bt = [_mw_dinding('#b9573a'), _mw_dinding('#a84c33'), _mw_dinding('#c4664a'), _mw_dinding('#9c4630')]; zt = Z(2.9); lb = 7.2; T = 1.0
    def boleh(p, q, z, h):
        if z + h / 2 < zl + .02: return [(p, q)]
        w = R + T + .12 if z <= zq else ((R + T + .12) ** 2 - (z - zq) ** 2) ** .5 if z - zq < R + T + .12 else 0
        if not w: return [(p, q)]
        return [(e, f) for e, f in ((p, min(q, xt - w)), (max(p, xt + w), q)) if f > e]
    _batu_bata((xt - lb, xt + lb), (0, zt), 0, bt, boleh, b=3); sm = mat('semen tanur', '#a08a78', .95, benjol=.4, frek=8); ls = [(xt - R - .05, zl), (xt + R + .05, zl)] + [(xt + (R + .05) * cos(pi * i / 30), zq + (R + .05) * sin(pi * i / 30)) for i in range(31)]
    lempeng([(xt - lb + .12, .05), (xt + lb - .12, .05), (xt + lb - .12, zt - .05), (xt - lb + .12, zt - .05)], .9, sm, (0, .62, 0), (pi / 2, 0, 0), (ls,), .02); kubus((2 * lb - .2, 7.0, zl - .1), (xt, 4.4, zl / 2 - .1), sm, 0); [kubus((lb - R - .2, 7.0, zt - .15), (xt + e * (lb + R) / 2, 4.4, zt / 2), sm, 0) for e in (-1, 1)]; kubus((2 * lb - .1, 7.2, .5), (xt, 4.2, zt - .16), sm, .05); [kubus((q - p - .12, 1.50, .34), ((p + q) / 2, .86 + 1.62 * j, zt + .18), bt[(i * 3 + j) % 4], .09, seg=2) for j in range(5) for i in range(8) for p, q in [(max(xt - lb, xt - lb + 2.06 * i - (1.03 if j % 2 else 0)), min(xt + lb, xt - lb + 2.06 * (i + 1) - (1.03 if j % 2 else 0)))] if q - p > .3]
    [kubus((T, 1.35, .88), (xt + (R + T / 2 + .04) * cos(q), .55, zq + (R + T / 2 + .04) * sin(q)), bt[i % 4], .10, (0, -q, 0), 2) for i, q in enumerate([pi * (j + .5) / 17 for j in range(17)])]; n = round((zq - zl) / .86); [kubus((T, 1.35, (zq - zl) / n - .08), (xt + e * (R + T / 2 + .04), .55, zl + (zq - zl) / n * (j + .5)), bt[(j + e) % 4], .10, seg=2) for e in (-1, 1) for j in range(n)]
    def bara(w, kuat): m_ = mat('bata pijar' + w, campur(w, '#000000', .55), .95, benjol=.4, frek=4, jarak=.08); p = m_.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = warna(w); p.inputs['Emission Strength'].default_value = kuat; return m_
    pj = [bara('#ff6a00', .62), bara('#ff7a08', .80), bara('#f55a00', .55), bara('#ff8a12', .92)]; sb = bara('#ffa51e', 1.15); lembar(lambda i, j: (xt + (R + .02) * cos(pi * i), .9 + 6.4 * j, zq + (R + .02) * sin(pi * i)), 60, 12, pj[0]); [lembar(lambda i, j: (xt + e * (R + .02), .9 + 6.4 * i, zl + (zq - zl) * j), 8, 8, pj[0]) for e in (-1, 1)]; kubus((2 * R + .1, .2, za - zl + .2), (xt, 7.5, (za + zl) / 2), sb, 0); _batu_bata((xt - R - .1, xt + R + .1), (zl - .1, za + .1), 7.0, pj, None, (1.7, .86), .4, .11, 5); kubus((2 * R + .1, 7.3, .3), (xt, 3.7, zl - .22), sb, 0); [kubus((1.72, 1.36, .3), (xt - R + .90 + 1.80 * i, 1.0 + 1.46 * j, zl - .15), pj[(i + 3 * j) % 4], .07, seg=2) for i in range(5) for j in range(5)]; titik((xt, 2.2, zq + .5), 260, '#ff7a1a', 1.2)
    kubus((4.6, .25, 1.25), (xt, -.12, zl * .46), mat('kotak tanur', '#2b3040', .4, lapis=.5), .10); teks('550 °C', .92, (xt, -.27, zl * .46), pijar('angka tanur', '#ff7a1e', 1.15)); kubus((2 * lb + 1.0, 8.4, .5), (xt, 3.9, -.12), mat('alas tanur', '#8f8c86', .9, benjol=.4, frek=5), .10)
    _terang(2.6); lampu((-34, -60, 34), 9000, 22, '#fff6e6', (0, 0, 2)); kamera_datar(63, m, (0, 0, zc)); return dict(tembus=True, terang=.10)

# ---------- makhluk tanah di empat pembesaran ----------
def _badan(P, R, wfn, m, sisi=28, tekan=1, nama='badan'):
    """Badan hewan: selang sepanjang P dengan jari-jari R per titik; warnanya wfn(t, q) -> warna linear, q = 0 di sisi yang menghadap kamera sampai 1 di belakang. tekan: kepipihan ke arah kamera."""
    P = [Vector(p) for p in P]; n = len(P); V, F, W = [], [], []; y = Vector((0, -1, 0))
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); u = (y - d * y.dot(d)); u = u.normalized() if u.length > 1e-4 else d.orthogonal().normalized(); v = d.cross(u)
        for j in range(sisi): s = 2 * pi * j / sisi; V.append(tuple(p + (u * cos(s) * tekan + v * sin(s)) * R[i])); W.append(tuple(wfn(i / (n - 1), .5 - .5 * cos(s)))[:3])
    F = [(sisi * i + j, sisi * i + (j + 1) % sisi, sisi * i + sisi + (j + 1) % sisi, sisi * i + sisi + j) for i in range(n - 1) for j in range(sisi)]; return _jala_np(nama, V, F, W, m)
def _lonjong(p, u, w, m, rot=0, seg=28): return bola(1, tuple(p), m, u, seg, (0, rot, 0))
def _garis(D, titik_, r, w1, w2=None, n=5, ujung=.6):
    """Menambah satu kaki, sungut, atau benang ke D untuk _pembuluh."""
    P = _halus3(titik_, n) if len(titik_) > 2 else [Vector(p) for p in titik_]; k = len(P); D.append(([tuple(p) for p in P], [r * (1 - (1 - ujung) * i / (k - 1)) for i in range(k)], w1, w2 or w1))
def _benang(D, p, d, L, r, a, y=lambda x, z: 0, liar=.16, cabang=.12, tingkat=2, w=('#efe6c8', '#d9c993'), langkah=.35, boleh=None):
    """Benang jamur atau bakteri benang: tebalnya tetap, melengkung halus, dan bercabang; y(x, z) = letaknya di depan dinding."""
    x, z = p; q = math.atan2(d[1], d[0]); k = 0; P = []
    for i in range(max(3, int(L / langkah))):
        if boleh and not boleh(x, z): break
        P.append((x, y(x, z), z)); k = k * .7 + a.gauss(0, liar); q += k; x += cos(q) * langkah; z += sin(q) * langkah
        if tingkat and i > 1 and a.random() < cabang: s = a.choice((-1, 1)) * a.uniform(.7, 1.15); _benang(D, (x, z), (cos(q + s), sin(q + s)), L * a.uniform(.35, .7), r * .92, a, y, liar, cabang, tingkat - 1, w, langkah, boleh)
    if len(P) > 2: D.append((P, [r] * (len(P) - 1) + [r * .6], warna(w[0]), warna(w[1])))
def _helai(p, d, n, L, w, lentur=.6, gulung=.3, C=('#a8662c', '#c98a3a', '#5f3718'), b=1, bolong=0, nu=46, nv=22):
    """Selembar daun kering besar: bertulang menyirip, tepinya sedikit bergerigi dan menggulung; bolong = banyaknya lubang bekas gigitan."""
    a = _acak(b); p, d = Vector(p), Vector(d).normalized(); s = d.cross(Vector(n)).normalized(); n = s.cross(d).normalized(); C = [warna(c) for c in C]; lb = [(a.uniform(.2, .85), a.uniform(-.7, .7), a.uniform(.05, .11)) for _ in range(bolong)]; V, W, F = [], [], []
    for i in range(nu + 1):
        t = i / nu; q = lentur * t; c = p + (d * (sin(q) / lentur) - n * ((1 - cos(q)) / lentur)) * L if abs(lentur) > .01 else p + d * L * t; m2 = n * cos(q) + d * sin(q); g = w / 2 * (sin(pi * min(1, t * .95 + .04) ** .78) ** .85)
        for j in range(nv + 1):
            u = 2 * j / nv - 1; e = g * u * (1 + .05 * sin(t * 60 + b)); rk = abs(((t * 1.0 - abs(u) * .30 + 5) * 9) % 1 - .5) * 2; tl = max(0, 1 - abs(u) / .07); V.append(tuple(c + s * e * cos(gulung * abs(u)) + m2 * (abs(e) * sin(gulung * abs(u)) + .03 * L * _awut(t * 3, u * 2, b, 3) + .012 * L * tl))); W.append(_aduk(_aduk(_aduk(C[0], C[1], .5 + 1.2 * _awut(t * 4, u * 3, b, 4)), C[2], .75 * max(tl, .7 * max(0, 1 - (1 - rk) / .22))), C[2], .5 * max(0, abs(u) - .82) / .18)[:3])
    for i in range(nu):
        for j in range(nv):
            t, u = (i + .5) / nu, 2 * (j + .5) / nv - 1
            if not any(math.hypot(t - o, (u - e) * w / L * .5) < k for o, e, k in lb): F.append((i * (nv + 1) + j, i * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j + 1, (i + 1) * (nv + 1) + j))
    o = _jala_np('helai kering', V, F, W, _mw('helai kering', .7, .12, .05, benjol=.3, frek=8, jarak=.03)); k = o.modifiers.new('t', 'SOLIDIFY'); k.thickness = .012 * L; return o
def _ukir(X, Z, T, W, P, r, tepi='#7a563b'):
    """Lorong berjari-jari r sepanjang garis P [(x, z)] di muka dinding."""
    d = _jarak_garis(X + .10 * r * _fbm(X, Z, 1.6 / r, 2, 6), Z + .10 * r * _fbm(X, Z, 1.6 / r, 2, 7), P); q = 1 - _lembut(r * .74, r * 1.06, d); T = T * (1 - q) - 1.25 * r * q ** 2 + .16 * r * _lembut(r * .95, r * 1.12, d) * (1 - _lembut(r * 1.15, r * 1.7, d)); W = _aduk_np(W, '#160e09', .88 * q); return T, _aduk_np(W, tepi, .6 * _lembut(r * .92, r * 1.10, d) * (1 - _lembut(r * 1.15, r * 1.7, d)))
def _semut(p, arah, L, D, y=0, w='#a8401a'):
    """Semut dilihat dari atas, panjangnya L; kaki dan sungutnya masuk D."""
    e = Vector((cos(arah), 0, sin(arah))); s = Vector((-sin(arah), 0, cos(arah))); o = Vector((p[0], y, p[1])); m = mat('kulit semut' + w, w, .3, lapis=.7); c1, c2 = warna(campur(w, '#000000', .25)), warna(campur(w, '#000000', .1)); [bola(1, tuple(o + e * L * f), m, (L * a_, L * b_ * 1.0, L * b_), 24, (0, -arah, 0)) for f, a_, b_ in ((-.30, .205, .145), (-.055, .045, .045), (.10, .135, .085), (.345, .115, .115))]
    for k in (-1, 1):
        for f, g, h in ((.17, .24, .34), (.09, .02, .42), (.02, -.24, .42)): _garis(D, [tuple(o + e * L * f + s * k * L * .06), tuple(o + e * L * (f + g * .45) + s * k * L * .24 + Vector((0, -.12 * L, 0))), tuple(o + e * L * (f + g) + s * k * L * h + Vector((0, .02, 0)))], L * .026, c1, c2, 4, .7)
        _garis(D, [tuple(o + e * L * .43 + s * k * L * .04), tuple(o + e * L * .50 + s * k * L * .17), tuple(o + e * L * .68 + s * k * L * .14)], L * .020, c1, c2, 4, .8)
def _kaki_seribu(P, r, D, w=('#6b3322', '#96543a', '#d08a5a')):
    """Kaki seribu berkulit cincin sepanjang P; kaki pendeknya, dua pasang tiap ruas, masuk D."""
    H = _halus3(P, 26); n = len(H); L = sum((q - p).length for p, q in zip(H, H[1:])); C = [warna(c) for c in w]; k = 30; R = []; s = 0; ru = []
    for i in range(n): s += (H[i] - H[i - 1]).length if i else 0; f = (s / L * k) % 1; ru.append(f); R.append(r * (.86 + .16 * sin(pi * f) ** .5) * min(1, (s / L / .035 + .25) ** .5, ((1 - s / L) / .05 + .10) ** .5))
    _badan(H, R, lambda t, q: _aduk(_aduk(C[0], C[1], ru[min(n - 1, round(t * (n - 1)))]), C[2], .55 * (ru[min(n - 1, round(t * (n - 1)))] > .72)), _mw('kulit kaki seribu', .25, .7), 24)
    for j in range(2 * k):
        i = min(n - 2, int((j + .5) / (2 * k) * n)); d = (H[i + 1] - H[i]).normalized(); b = Vector((0, 0, -1)); b = (b - d * b.dot(d)).normalized(); f = Vector((0, -1, 0)); g = .18 * sin(j * 1.35)
        for e, h in ((f * .55, 1.0), (-f * .4, .85)): _garis(D, [tuple(H[i] + b * r * .65 + e * r), tuple(H[i] + b * r * 1.25 + e * r * 1.9 + d * g * r), tuple(H[i] + b * r * 1.85 * h + e * r * 1.7 + d * g * r * 2.2)], r * .11, C[2], warna('#e6b485'), 3, .6)
    d = (H[1] - H[0]).normalized() * -1; [_garis(D, [tuple(H[0]), tuple(H[0] + d * r * .9 + Vector((0, -.3 * r, k_ * r * .6))), tuple(H[0] + d * r * 1.9 + Vector((0, -.3 * r, k_ * r * .35)))], r * .12, C[1], C[2], 4, .8) for k_ in (.6, 1.1)]
def _ekor_pegas(p, arah, L, D, w=('#cfc6dc', '#9f94bd', '#efe9f5'), balik=1, y=-1.0):
    """Ekor pegas dilihat dari samping, panjang badannya L, menghadap `arah`; p = letak kakinya. balik = -1 kalau menghadap ke kiri."""
    e = Vector((cos(arah) * balik, 0, sin(arah))); n = Vector((-sin(arah) * balik, 0, cos(arah))); o = Vector((p[0], y, p[1])) + n * L * .27; C = [warna(c) for c in w]; B = [(0, .015), (.03, .055), (.10, .095), (.22, .135), (.36, .150), (.50, .140), (.62, .118), (.70, .098), (.735, .072), (.76, .092), (.82, .125), (.90, .125), (.97, .075), (1, .02)]; ts = [i / 90 for i in range(91)]; jr = [float(np.interp(t, [b[0] for b in B], [b[1] for b in B])) * (1 - .10 * (1 - min(1, abs((t * 8.2) % 1 - .5) * 2.0 / .8)) * (t < .72)) * L for t in ts]; H = [o + e * L * (t - .5) + n * L * (.055 * sin(pi * t) - .02 * t) for t in ts]
    _badan(H, jr, lambda t, q: _aduk(_aduk(C[0], C[1], .5 + .5 * sin(t * 8.2 * 2 * pi)), C[2], .35 * (1 - q)), _mw('kulit ekor pegas', .35, .5, .12), 30); i = 76; bola(.030 * L, tuple(H[i] + n * jr[i] * .35 + Vector((0, -jr[i] * .86, 0))), mat('mata ekor pegas', '#2a2036', .3, lapis=.6), seg=14)
    for t, g in ((.44, -.10), (.55, .02), (.66, .13)):
        i = round(t * 90)
        for k in (-1, 1): q = H[i] - n * jr[i] * .7 + Vector((0, k * jr[i] * .45, 0)); _garis(D, [tuple(q), tuple(q + e * L * (g * .7 + .03 * k) - n * L * .06 + Vector((0, k * .10 * L, 0))), tuple(q + e * L * (g + .05 * k) - n * L * .19 + Vector((0, k * .10 * L, 0)))], .021 * L, C[1], C[0], 4, .6)
    for k in (-1, 1): q = H[84] + n * jr[84] * .55 + Vector((0, k * jr[84] * .4, 0)); _garis(D, [tuple(q), tuple(q + e * L * .13 + n * L * (.11 + .03 * k)), tuple(q + e * L * .27 + n * L * (.10 + .06 * k)), tuple(q + e * L * .40 + n * L * (.03 + .08 * k))], .023 * L, C[1], C[0], 5, .55); q = H[14] - n * jr[14] * .6; _garis(D, [tuple(q), tuple(q + e * L * .05 - n * L * .11), tuple(q + e * L * (.17 + .03 * k) - n * L * .165 + Vector((0, k * .05 * L, 0)))], .020 * L, C[1], C[0], 4, .5)
    a = _acak(5)
    for _ in range(70): i = a.randint(6, 86); s = a.uniform(-1.2, 1.2); v = (n * cos(s) + Vector((0, -1, 0)) * abs(sin(s))).normalized(); q = H[i] + v * jr[i] * .96; D.append(([tuple(q), tuple(q + (v - e * .5) * L * .035)], [.0045 * L, .002 * L], C[2], C[2]))
def _tungau(p, arah, L, D, w='#8a3f1c', y=-1.0):
    """Tungau tanah dilihat dari atas: badannya bundar mengilap, delapan kaki beruas masuk D."""
    e = Vector((cos(arah), 0, sin(arah))); s = Vector((-sin(arah), 0, cos(arah))); o = Vector((p[0], y, p[1])); m = mat('kulit tungau' + w, w, .22, lapis=.9, benjol=.12, frek=6, ragam=.3, gelap=campur(w, '#000000', .35)); bola(1, tuple(o - e * L * .10), m, (L * .38, L * .24, L * .335), 48, (0, -arah, 0)); bola(1, tuple(o + e * L * .28), mat('kepala tungau' + w, campur(w, '#000000', .18), .3, lapis=.7), (L * .20, L * .13, L * .15), 32, (0, -arah, 0)); c1, c2 = warna(campur(w, '#ffb070', .18)), warna(campur(w, '#ffc890', .40))
    for k in (-1, 1):
        for f, g, h in ((.28, .26, .17), (.16, .12, .27), (-.02, -.12, .30), (-.16, -.26, .24)): _garis(D, [tuple(o + e * L * f + s * k * L * .12), tuple(o + e * L * (f + g * .5) + s * k * L * (.16 + h * .55) + Vector((0, -.10 * L, 0))), tuple(o + e * L * (f + g) + s * k * L * (.18 + h) + Vector((0, .04 * L, 0)))], .040 * L, c1, c2, 5, .6)
    a = _acak(3); [D.append(([tuple(q), tuple(q + (v * .6 + Vector((0, -1, 0)) * .5) * L * .09)], [.007 * L, .003 * L], c2, c2)) for _ in range(16) for t in [a.uniform(0, 6.3)] for v in [e * cos(t) + s * sin(t)] for q in [o - e * L * .10 + Vector((0, -L * .16, 0)) + v * L * .25]]
def _mikro_1(X0):
    q = lambda u, v: (X0 + u / 10 - 12, 12 - v / 10); a = _acak(41); r = np.random.default_rng(41); zt = 12 - 6.3; at = lambda x: zt + .24 * _fbm(x, 0 * x, .30, 3, 4); lic = lambda K, n=7: [(p.x, p.z) for p in _halus3([(x, 0, z) for x, z in [q(*k) for k in K]], n)]
    KC = [(208, 93), (188, 108), (164, 108), (143, 94), (120, 97), (107, 118), (112, 141), (100, 160), (78, 168), (62, 184)]; cac, lor = lic(KC), lic([(222, 55), (216, 78)] + KC + [(50, 200), (46, 222)]); smt = lic([(36, 58), (42, 80), (36, 98), (46, 114), (58, 122)]); rg = lic([(47, 113), (62, 119)])
    def fn(X, Z):
        u, v = X + .25 * _fbm(X, Z, .7, 3, 3), Z + .25 * _fbm(X, Z, .7, 3, 4); f1, f2, i = _sel(u, v, .80, 5); g1, g2, j = _sel(u, v, 2.1, 6); T = .36 * (1 - 1.45 * f1) + .15 * (1 - 1.5 * g1) + .10 * _fbm(X, Z, 1.6, 4, 7); W = _wnp((zt - Z) / 17 + .07 * _fbm(X, Z, .5, 4, 8), [(0, '#2f2219'), (.12, '#3d2a1e'), (.45, '#543927'), (1, '#6f4b32')]) * (.80 + .40 * i)[..., None]; W = _aduk_np(W, '#140d08', .78 * (1 - _lembut(0, .13, f2 - f1)) + .35 * (1 - _lembut(0, .12, g2 - g1)))
        for P, k in ((lor, .70), (smt, .46), (rg, 1.05)): T, W = _ukir(X, Z, T, W, P, k)
        return T, W * (1 + _serpih(X, Z, 8))[..., None]
    rm = _mw('tanah mikro 1', .95, benjol=.55, frek=8, jarak=.05, bintik=.22, frek2=7); muka = _dinding(X0 - 11.8, X0 + 11.8, at, -11.9, fn, rm, .05, 0, 'dinding mikro 1'); L2 = [(lor, .74), (smt, .5), (rg, 1.05)]; jauh = lambda x, z, k: all(min(math.hypot(x - p, z - s) for p, s in P) > t + k for P, t in L2); n = 2300; P, R = [], []
    while len(P) < n:
        x, z, k = r.uniform(X0 - 11.7, X0 + 11.7), r.uniform(-11.8, zt - .1), .05 + .26 * r.random() ** 3
        if jauh(x, z, k * .8): P.append((x, muka(x, z) - .3 * k, z)); R.append(k)
    _sebar(_bentuk_remah(16, 2, .6), P, R, _palet(n, ('#4a3324', '#5b402c', '#3a281c', '#6e4e35'), 2), rm); kubus((26, .1, 14), (X0, 7, zt + 5), _gradasi('#d8e8bf', '#a7d2ef', zt - 1, 11.5), 0)
    D = []; [_akar(D, (*[(x, 0, zt - .1)][0],), (sd, 0, -1), L, k, a, muka, 20, .24, .08, .5, w=('#ecdab2', '#bfa071'), tingkat=2, timbul=.7) for x, sd, L, k in ((q(166, 0)[0], .15, 13, .17), (q(150, 0)[0], -.5, 8.5, .12), (q(186, 0)[0], .7, 9, .12), (q(84, 0)[0], -.1, 10, .11), (q(70, 0)[0], .6, 6.5, .08))]; [_akar(D, (a.uniform(X0 - 11, X0 + 11), 0, zt - .1), (a.uniform(-.6, .6), 0, -1), 1.5 + a.expovariate(1 / 2.2), a.uniform(.030, .055), a, muka, 12, .26, .12, .2, w=('#e2cca0', '#a98a5e'), tingkat=1, timbul=.7) for _ in range(40)]
    D = [(P[:k], R[:k], *c) for P, R, *c in D for k in [next((i for i, p in enumerate(P) if not jauh(p[0], p[2], .02)), len(P))] if k > 2]; _pembuluh(D, _mw('akar mikro', .75, .05, .05, benjol=.3, frek=9), 8)
    _cacing_utuh([(x, muka(x, z) - .62, z) for x, z in cac[::5] + [cac[-1]]], .50, ('#b9614f', '#e39c88'), 5, (.24, .33))
    # di atas tanah: rumput, daun gugur, kaki seribu; semut di lorongnya
    _rumput((X0 - 11.6, X0 + 11.6, -.4, 2.5), 240, ('#6fa544', '#86bb52', '#5a9140', '#9fcb62'), (2.2, 6.5), .13, lambda x, y: float(at(np.array(x))) - .1, 5, .45, _mw('rumput mikro', .55, .1, .08), .4)
    for i, (u, L, w, dx, dz, ny, lk, C) in enumerate(((38, 5.6, 2.9, 1, .10, -1.1, .5, ('#a8662c', '#c98a3a', '#5f3718')), (92, 6.4, 3.0, -1, .02, -1.5, -.35, ('#8a4e22', '#b5772f', '#4a2a12')), (128, 6.0, 2.8, 1, .16, -1.3, .8, ('#c98a3a', '#e0ae5a', '#7a4a1e')), (226, 5.6, 2.8, -1, .20, -1.2, .9, ('#8a4e22', '#a8662c', '#4a2a12')), (176, 5.0, 2.5, 1, .05, -1.0, -.3, ('#b5772f', '#d9a548', '#6b3f20')))): x = q(u, 0)[0]; _helai((x, -.6 - .22 * i, float(at(np.array(x))) + .25), (dx, -.05, dz), (0, ny, 1), L, w, lk, .35, C, 3 + i)
    D = []; zk = lambda x: float(at(np.array(x))) + 1.32; _kaki_seribu([(x, -2.1, zk(x) + d) for x, d in ((q(119, 0)[0], .12), (q(105, 0)[0], .34), (q(90, 0)[0], .30), (q(76, 0)[0], -.02), (q(63, 0)[0], -.16))], .30, D); [_semut(q(u, v), h, 1.10, D, muka(*q(u, v)) - .34) for u, v, h in ((41, 84, 1.9), (47, 110, .5), (61, 121, 2.7))]; _pembuluh(D, _mw('kaki kecil', .4, .4), 7)
def _mikro_2(X0):
    q = lambda u, v: (X0 + u / 10 - 12, 12 - v / 10); a = _acak(52); r = np.random.default_rng(52)
    def fn(X, Z):
        u, v = X + .5 * _fbm(X, Z, .35, 3, 3), Z + .5 * _fbm(X, Z, .35, 3, 4); f1, f2, i = _sel(u, v, .36, 15); g1, g2, j = _sel(u, v, 1.1, 16); T = .8 * (1 - 1.45 * f1) + .30 * (1 - 1.5 * g1) + .12 * _fbm(X, Z, 1.4, 5, 7); W = _wnp(.5 + .5 * _fbm(X, Z, .4, 4, 8), [(0, '#2a1d14'), (.5, '#48311f'), (1, '#63452e')]) * (.75 + .45 * i)[..., None]; W = _aduk_np(W, '#0f0906', .85 * (1 - _lembut(0, .16, f2 - f1)) + .4 * (1 - _lembut(0, .13, g2 - g1))); return T, W * (1 + _serpih(X, Z, 9))[..., None]
    rm = _mw('tanah mikro 2', .9, .03, benjol=.6, frek=5, jarak=.06, bintik=.22, frek2=5); _dinding(X0 - 11.8, X0 + 11.8, 11.9, -11.9, fn, rm, .06, 1.6, 'dinding mikro 2'); jalur = _halus3([(*[(x, 0, z)][0],) for x, z in (q(196, -8), q(186, 40), q(200, 92), q(190, 140), q(204, 190), q(196, 250))], 10); jr = lambda x, z: min(math.hypot(p.x - x, p.z - z) for p in jalur[::2]); pesan = [(*q(74, 82), 2.3), (*q(150, 168), 2.2), (*q(140, 66), 2.9), (*q(66, 170), 1.7), (*q(108, 118), .6)]
    PS = _tabur([2.35, 2.2, 1.95, 1.8, 1.7, 1.55, 1.45, 1.3, 1.2, 1.1, 1.0, .95, .9, .85, .8, .75, .7, .7, .65, .6, .6], a, (X0 - 11.5, X0 + 11.5, -11.5, 11.5), [], .10, 6000, lambda x, z, k: abs(x - X0) + k < 12.3 and math.hypot(x - X0, z) < 12.4 and jr(x, z) > k + .7 and all(math.hypot(x - u, z - v) > k + s for u, v, s in pesan)); alas = [(*q(78, 112), 2.1), (*q(152, 196), 1.75), (*q(38, 206), 1.5)]; PS = [p for p in PS if all(math.hypot(p[0] - x, p[1] - z) > p[2] + k for x, z, k in alas)] + alas; m = _mw('butir pasir mikro', .30, .45, .15, benjol=.25, frek=3, jarak=.05, bintik=.10, frek2=4); pal = [('#e0c48c', '#f0dcb0', '#c39f63'), ('#dfc9a6', '#efe2c8', '#bda27a'), ('#e8d3a6', '#f5e8c8', '#cdb07a'), ('#c9b49a', '#e0d2be', '#a08a70')]; [_butir_bulat(x, z, k, pal[i % 4], 60 + i, m) for i, (x, z, k) in enumerate(PS)]
    K = _tabur(sorted([a.uniform(.22, .85) for _ in range(150)], reverse=True), a, (X0 - 11.6, X0 + 11.6, -11.6, 11.6), PS, .02, 700, lambda x, z, k: jr(x, z) > k + .55 and all(math.hypot(x - u, z - v) > k + s * .92 for u, v, s in pesan)); _sebar(_bentuk_remah(16, 3, .5, 1.5), [(x, .45, z) for x, z, k in K], [k * 1.08 for _, _, k in K], _palet(len(K), ('#5b402c', '#7a5338', '#3f2b1d', '#8f6242', '#2f2219'), 4), _mw('remah mikro 2', .85, .05, benjol=.5, frek=7, jarak=.05, bintik=.2, frek2=8))
    _helai((*q(112, 92)[:1], -.35, q(112, 92)[1]), (1, .06, .52), (.25, -1, .15), 7.2, 3.7, .35, .18, ('#8a4e22', '#b5772f', '#3f2210'), 9, 6, 90, 44)
    S = [([tuple(p) for p in jalur], [.55 * (1 + .06 * _de(i * .5, 3)) for i in range(len(jalur))], warna('#f0e0b8'), warna('#e2cd9f'))]
    for i in range(1, len(jalur) - 1):
        for s in (-1, 1): p = jalur[i]; d = (jalur[i + 1] - jalur[i - 1]).normalized(); u = Vector((-d.z, 0, d.x)) * s; e = (u + d * a.uniform(-.5, .5) + Vector((0, -.35, 0))).normalized(); l = a.uniform(.9, 2.3); S.append(([tuple(p), tuple(p + e * l * .5 + d * a.uniform(-.15, .15)), tuple(p + e * l + d * a.uniform(-.4, .4))], [.055, .045, .025], warna('#eddcb2'), warna('#f7edd2')))
    _pembuluh(S, _mw('akar mikro 2', .55, .15, .18, benjol=.25, frek=5, jarak=.03), 14); D = []; [_benang(D, q(u, v), (cos(h), sin(h)), 9, .030, a, lambda x, z: -.1, .12, .08, 1, ('#f3ecd4', '#e4d8b4')) for u, v, h in ((30, 130, .3), (90, 226, 1.2), (170, 20, -2.4), (225, 150, 2.6), (120, 140, .2))]; _pembuluh(D, _mw('benang mikro 2', .5, .2, .2), 5)
    D = []; _ekor_pegas(q(78, 91), .06, 2.9, D); _ekor_pegas(q(152, 178.5), -.05, 2.5, D, ('#7f8fc0', '#5a6aa0', '#b9c4e6'), -1); _tungau(q(150, 66), .9, 1.9, D, y=-1.25); _tungau(q(62, 170), 2.4, 1.7, D, '#a85424', y=-.75); _pembuluh(D, _mw('kaki kecil 2', .4, .4), 8)
def _batang_kecil(P, Q, L, r, W, m, b=1, ny=5, sisi=9):
    """Banyak bakteri batang: P letak (n, 3), Q sudutnya di bidang gambar, L panjang, r jari-jari."""
    T = np.concatenate([[(-.5, 0)], [(-.5 + (1 - cos(t)) * .5 * 0, 0) for t in ()] or np.empty((0, 2)), [(.5, 0)]]); g = np.random.default_rng(b); n = len(P); P, Q, L, r = np.asarray(P, float), np.asarray(Q, float), np.broadcast_to(L, n), np.broadcast_to(r, n); K = [(-1, a_) for a_ in np.linspace(0, pi / 2, ny)] + [(1, a_) for a_ in np.linspace(pi / 2, 0, ny)]; V = []; k = len(K); s = np.arange(sisi) * 2 * pi / sisi; e = np.stack([np.cos(Q), .10 * g.normal(size=n), np.sin(Q)], -1); e /= np.linalg.norm(e, axis=1)[:, None]; u = np.stack([-np.sin(Q), 0 * Q, np.cos(Q)], -1); v = np.cross(e, u)
    for sg, a_ in K: x = sg * (L / 2 - r + r * np.cos(a_)); q = r * max(np.sin(a_), .02); V.append(P[:, None] + e[:, None] * x[:, None, None] + (u[:, None] * np.cos(s)[None, :, None] + v[:, None] * np.sin(s)[None, :, None]) * q[:, None, None])
    V = np.stack(V, 1); f = np.array([(i * sisi + j, i * sisi + (j + 1) % sisi, (i + 1) * sisi + (j + 1) % sisi, (i + 1) * sisi + j) for i in range(k - 1) for j in range(sisi)]); F = (f[None] + (np.arange(n) * k * sisi)[:, None, None]).reshape(-1, 4); return _jala_np('bakteri', V.reshape(-1, 3), F, np.repeat(np.asarray(W), k * sisi, 0), m)
def _mikro_3(X0):
    q = lambda u, v: (X0 + u / 10 - 12, 12 - v / 10); a = _acak(63)
    def fn(X, Z):
        u, v = X + .9 * _fbm(X, Z, .18, 3, 3), Z + .9 * _fbm(X, Z, .18, 3, 4); f1, f2, i = _sel(u, v, .15, 25); g1, g2, j = _sel(u, v, .62, 26); T = 1.5 * (1 - 1.4 * f1) + .40 * (1 - 1.5 * g1) + .16 * _fbm(X, Z, .9, 5, 7); W = _wnp(.5 + .55 * _fbm(X, Z, .3, 5, 8), [(0, '#33231a'), (.5, '#5a3e2a'), (1, '#7d5a3c')]) * (.78 + .40 * j)[..., None]; W = _aduk_np(W, '#120b07', .85 * (1 - _lembut(0, .20, f2 - f1)) + .35 * (1 - _lembut(0, .14, g2 - g1))); return T, W * (1 + .8 * _serpih(X, Z, 9))[..., None]
    rm = _mw('tanah mikro 3', .85, .05, benjol=.6, frek=3.5, jarak=.07, bintik=.22, frek2=4); muka = _dinding(X0 - 11.8, X0 + 11.8, 11.9, -11.9, fn, rm, .06, 2.0, 'dinding mikro 3'); m = _mw('kuarsa mikro 3', .22, .6, .2, benjol=.2, frek=2, jarak=.06, bintik=.08, frek2=3); [_bongkah((*q(u, v)[:1], y, q(u, v)[1]), s, c, b, 17, .12, .02, 2, m, (.2 * b, .1, .3 * b), 4) for u, v, y, s, c, b in ((214, 60, 2.2, (3.6, 2.4, 3.3), ('#dcc79c', '#efe0bd', '#b89c6c'), 3), (178, 226, 1.8, (4.6, 2.6, 3.2), ('#cbb79a', '#e2d3b8', '#a08a68'), 8), (112, 12, 2.4, (3.8, 2.2, 2.2), ('#d6b98a', '#ecd8b0', '#ab8a58'), 5))]
    # akar bermikoriza: sel-selnya memanjang, diselubungi dan ditembus benang jamur keemasan
    J = _halus3([(x, 0, z) for x, z in (q(30, -14), q(43, 40), (q(38, 100)), q(50, 160), q(44, 254))], 24); n = len(J); xs = np.array([p.x for p in J]); zs = np.array([p.z for p in J]); xt = lambda z: float(np.interp(-z, -zs, xs)); R = 2.85; V, F, W = [], [], []; C = [warna(c) for c in ('#eedcb4', '#dcc08e', '#a98352')]; sisi = 150
    for i in range(0, n * 3 - 2):
        t = i / 3; k = min(int(t), n - 2); p = J[k].lerp(J[k + 1], t - k); s_ = (zs[0] - p.z)
        for j in range(sisi):
            h = pi * (j / (sisi - 1)) ; ar = h * R; kol = int(ar / .62); fz = ((s_ + .9 * ((kol * 7) % 5) / 5 * 2.1) / 2.1) % 1; fx = (ar / .62) % 1; tp = max(max(0, 1 - min(fx, 1 - fx) / .10), max(0, 1 - min(fz, 1 - fz) / .035)); rr = R * (1 - .030 * tp ** 2 + .012 * _de(kol, int((s_ + .9 * ((kol * 7) % 5) / 5 * 2.1) / 2.1), 4)); V.append((p.x - cos(h) * rr, -sin(h) * rr * .8 + .4, p.z)); W.append(_aduk(_aduk(C[0], C[1], .5 + .9 * _awut(kol * .9, s_ * .3, 2, 3)), C[2], .75 * tp)[:3])
    m_ = len(V) // sisi; F = [(i * sisi + j, i * sisi + j + 1, (i + 1) * sisi + j + 1, (i + 1) * sisi + j) for i in range(m_ - 1) for j in range(sisi - 1)]; _jala_np('akar bermikoriza', V, F, W, _mw('akar bermikoriza', .5, .2, .18, benjol=.15, frek=4, jarak=.03)); ya = lambda x, z: .4 - .8 * max(0, R * R - (x - xt(z)) ** 2) ** .5 - .10 if abs(x - xt(z)) < R else max(-.6, min(.4, .4 - 0 * x)) - .25
    D = []; w1 = ('#e3a93a', '#c9861f'); [_benang(D, (xt(z) + a.uniform(-1.8, 1.8), z), (cos(h), sin(h)), a.uniform(4, 8), .085, a, ya, .20, .16, 2, w1, .30, lambda x, z: x > X0 - 11.6 and abs(z) < 11.8 and x < X0 + 1.5) for z, h in [(10.5 - 1.55 * i, a.uniform(-.9, .9) + (pi if i % 3 == 2 else 0)) for i in range(14)]]; [_benang(D, (xt(z) + 2.6, z), (1, a.uniform(-.5, .5)), a.uniform(6, 10), .080, a, ya, .13, .15, 2, w1, .34, lambda x, z: x < X0 + 11 and abs(z) < 11.6) for z in (8.6, 5.6, -5.5, -8.4)]; _pembuluh(D, _mw('benang mikoriza', .4, .4, .15), 8); sp = mat('spora mikoriza', '#e8a42a', .15, lapis=1, sss=.2); [bola(k, (*q(u, v)[:1], -1.0, q(u, v)[1]), sp, seg=36) for u, v, k in ((92, 44, .80), (104, 178, .72), (86, 214, .92), (17, 66, .66))]
    # benang jamur pengurai di sepotong sisa daun
    _serpih_organik(*q(170, 174), 3.0, 4); bpy.data.objects['sisa daun'].location.y = -.55
    D = []; w2 = ('#fbf7ea', '#e6dcc0'); [_benang(D, (q(170, 174)[0] + 2.4 * e * cos(h), q(170, 174)[1] + 1.8 * e * sin(h)), (cos(h + a.uniform(-.7, .7)), sin(h + a.uniform(-.7, .7))), a.uniform(4.0, 8.0), .062, a, lambda x, z: -.95, .085, .10, 2, w2, .26, lambda x, z: math.hypot(x - X0, z) < 11.8 and x > X0 - 2.4 and z < 1.0) for h, e in [(a.uniform(0, 6.3), a.random() ** .5) for i in range(26)]]; _pembuluh(D, _mw('benang pengurai', .4, .35, .25), 8)
    # nematoda dan dua protozoa
    T = [q(*k) for k in ((88, 82), (103, 66), (122, 66), (137, 82), (154, 92), (171, 82), (187, 66), (206, 68), (218, 86), (214, 104))]; H = _halus3([(x, -1.5, z) for x, z in T], 14); n = len(H); C = [warna(c) for c in ('#f7dcc4', '#e8b897', '#b06a45')]; _badan(H, [.31 * min(1, (i / n / .10 + .22) ** .6, ((1 - i / n) / .22 + .02) ** .8) for i in range(n)], lambda t, s: _aduk(_aduk(C[0], C[1], s), C[2], .55 * max(0, 1 - s / .10) * (.10 < t < .93)), _mw('nematoda', .16, .9, .35), 24)
    for u, v, h, b in ((123, 116, .5, 1), (112, 208, 2.7, 2)):
        x, z = q(u, v); e, s = Vector((cos(h), 0, sin(h))), Vector((-sin(h), 0, cos(h))); o = Vector((x, -1.6, z)); mb = mat('selaput protozoa', '#bfe0ea', .08, lapis=1, alfa=.42); mb.surface_render_method = 'BLENDED'; bola(1, tuple(o), mb, (.98, .5, .58), 48, (0, -h, 0), goyang=.06); bola(.24, tuple(o - e * .15 + Vector((0, -.1, 0))), mat('inti protozoa', '#7a5ac0', .35, lapis=.5), (1.2, .9, .9), 24); g = _acak(b); [bola(k, tuple(o + e * g.uniform(-.65, .7) + s * g.uniform(-.3, .3) + Vector((0, -.12, 0))), mat('butir makanan' + w, w, .4, lapis=.4), seg=14) for k, w in ((.11, '#d9a441'), (.09, '#8fb84a'), (.10, '#d9a441'), (.08, '#c9763a'), (.09, '#8fb84a'))]; D = []; [_garis(D, [tuple(o + e * .97 * cos(t) + s * .57 * sin(t)), tuple(o + e * 1.12 * cos(t + .06) + s * .72 * sin(t + .06)), tuple(o + e * 1.22 * cos(t + .16) + s * .83 * sin(t + .16))], .022, warna('#e4f4f8'), None, 2, .5) for t in [6.283 * i / 44 for i in range(44)]]; _pembuluh(D, _mw('bulu getar', .3, .3), 5)
def _mikro_4(X0):
    q = lambda u, v: (X0 + u / 10 - 12, 12 - v / 10); a = _acak(74); r = np.random.default_rng(74)
    def fn(X, Z): f1, f2, i = _sel(X + .8 * _fbm(X, Z, .2, 3, 3), Z + .8 * _fbm(X, Z, .2, 3, 4), .22, 35); T = 1.3 * (1 - 1.4 * f1) + .25 * _fbm(X, Z, .8, 5, 7); W = _wnp(.5 + .55 * _fbm(X, Z, .35, 5, 8), [(0, '#5f3324'), (.5, '#8a4f39'), (1, '#b06f52')]); W = _aduk_np(W, '#2a130c', .8 * (1 - _lembut(0, .22, f2 - f1))); return T, W * (1 + .6 * _serpih(X, Z, 9))[..., None]
    muka = _dinding(X0 - 11.8, X0 + 11.8, 11.9, -11.9, fn, _mw('liat mikro 4', .7, .1, benjol=.5, frek=4, jarak=.06, bintik=.18, frek2=5), .06, 1.8, 'dinding mikro 4'); kw = _mw('kuarsa mikro 4', .20, .6, .2, benjol=.18, frek=1.6, jarak=.08, bintik=.08, frek2=2); [_bongkah((*q(u, v)[:1], y, q(u, v)[1]), s, c, b, 15, .10, .018, 1.6, kw, (.3 * b, .2, .2 * b), 4) for u, v, y, s, c, b in ((58, 62, 2.6, (6.0, 3.2, 5.2), ('#dcc79c', '#efe0bd', '#b89c6c'), 4), (212, 196, 2.8, (5.0, 3.0, 5.4), ('#cdb996', '#e6d8bd', '#a08a68'), 9))]
    # lempeng liat yang bertumpuk
    H = []
    for i in range(10): c = _acak(i); P = [(cos(pi / 3 * k + .2) * c.uniform(.8, 1.05), sin(pi / 3 * k + .2) * c.uniform(.8, 1.05)) for k in range(6)]; V = [(x * s, y * s, z) for z, s in ((-.09, .93), (-.05, 1), (.05, 1), (.09, .93)) for x, y in P]; F = [(6 * j + k, 6 * j + (k + 1) % 6, 6 * j + 6 + (k + 1) % 6, 6 * j + 6 + k) for j in range(3) for k in range(6)]; F = [t for f in F for t in ((f[0], f[1], f[2]), (f[0], f[2], f[3]))] + [(0, k + 1, k) for k in range(1, 5)] + [(18, 18 + k, 19 + k) for k in range(1, 5)]; H.append((np.array(V), np.array(F)))
    n = 1500; x = X0 + r.uniform(-11.6, 11.6, n); z = r.uniform(-11.6, 11.6, n); k = .30 + .75 * r.random(n) ** 1.6; pal = _palet(n, ('#a5634a', '#c07f62', '#8a4c36', '#d09a7c', '#b57153'), 6); jk = [min(math.hypot((p - q(58, 62)[0]) / 5.6, (s - q(58, 62)[1]) / 4.9), math.hypot((p - q(212, 196)[0]) / 4.7, (s - q(212, 196)[1]) / 5.0)) for p, s in zip(x, z)]; ok = np.array([j > .92 or r.random() < .10 for j in jk]); P = [(p, (muka(p, s) if j > .92 else -.55) - .35 * u, s) for p, s, u, j in zip(x, z, k, jk)]; _sebar(H, np.array(P)[ok], k[ok], pal[ok], _mw('lempeng liat 4', .55, .2, benjol=.2, frek=5), licin=False)
    # tiga koloni bakteri batang
    P, Q, L, W = [], [], [], []; w = [('#8fe0b0', '#6fcf9a', '#b9f0cc'), ('#8fe0b0', '#5fc08c', '#a8ecc0'), ('#7fd8a4', '#6fcf9a', '#c4f4d4')]
    for i, (u, v, R, n) in enumerate(((92, 150, 3.5, 330), (170, 78, 3.0, 250), (150, 204, 2.3, 150))):
        cx, cz = q(u, v); s0 = a.uniform(0, 3)
        for p, s, _ in _tabur([.115] * n, a, (cx - R, cx + R, cz - R, cz + R), [], .03, 40, lambda x, z, k: math.hypot(x - cx, z - cz) < R * (.80 + .34 * _de(math.atan2(z - cz, x - cx) * 1.1, i * 7))): P.append((p, -1.15 - .55 * (1 - (math.hypot(p - cx, s - cz) / R) ** 2) - a.uniform(0, .12), s)); Q.append(s0 + 1.1 * _awut(p * .5, s * .5, i, 2) + a.gauss(0, .35)); L.append(a.uniform(.40, .54)); W.append(_aduk(warna(a.choice(w[i])), warna(a.choice(w[i])), a.random())[:3])
        lembar(lambda e, f: (cx + R * .98 * f * (.80 + .34 * _de((2 * pi * e if e < .5 else 2 * pi * e - 2 * pi) * 1.1, i * 7)) * cos(2 * pi * e), -1.02 - .48 * (1 - f * f), cz + R * .98 * f * (.80 + .34 * _de((2 * pi * e if e < .5 else 2 * pi * e - 2 * pi) * 1.1, i * 7)) * sin(2 * pi * e)), 90, 14, mat('lendir', '#4f9a78', .15, lapis=.8, alfa=.75))
    _batang_kecil(P, Q, np.array(L), .090, W, _mw('bakteri', .3, .5, .15))
    # aktinomisetes: benang halus bercabang dengan untaian spora berpilin; di kanan atas sehelai benang jamur yang jauh lebih tebal
    D = []; c0 = q(64, 190); [_benang(D, (c0[0] + a.gauss(0, .7), c0[1] + a.gauss(0, .7)), (cos(h), sin(h)), a.uniform(2.6, 6.8), .066, a, lambda x, z: -1.55, .075, .14, 2, ('#fbf6e6', '#e9dfc2'), .24, lambda x, z: math.hypot(x - X0, z) < 11.9 and math.hypot(x - q(92, 150)[0], z - q(92, 150)[1]) > 3.4 and math.hypot(x - q(150, 204)[0], z - q(150, 204)[1]) > 2.7) for h in [a.uniform(0, 6.3) for i in range(14)]]; ujung = [d[0] for d in D]; _pembuluh(D, _mw('aktinomisetes', .45, .25, .2), 8); P, R = [], []
    for U in ujung[::2]:
        p, d = Vector(U[-1]), (Vector(U[-1]) - Vector(U[-2])).normalized(); s = Vector((-d.z, 0, d.x))
        for k in range(15): c = p + d * .11 * k + s * .19 * sin(k * 1.15) + Vector((0, -.14 * (1 - cos(k * 1.15)), 0)); P.append(tuple(c)); R.append(.098)
    _sebar(_bentuk_remah(4, 2, .06, 1, (1, 1, 1)), P, R, _palet(len(P), ('#f3e3a8', '#e6cd7c', '#fbf0c8'), 2), _mw('spora', .4, .3, .1)); T = _halus3([(x, -2.0, z) for x, z in (q(112, -14), q(140, 22), q(176, 36), q(212, 72), q(252, 92))], 26); C = [warna(c) for c in ('#f7f0dc', '#e2d2a4', '#b49a62')]; n = len(T); _badan(T, [.475 * (1 - .10 * max(0, 1 - abs((i / 26 * 1.6) % 1 - .5) / .04)) for i in range(n)], lambda t, s: _aduk(_aduk(C[0], C[1], s * 1.3), C[2], .8 * max(0, 1 - abs((t * (n - 1) / 26 * 1.6) % 1 - .5) / .035) + .22 * max(0, _de(t * 30, s * 4, 3))), _mw('hifa tebal', .22, .7, .3), 28)
def _tutup(k, lubang=()):
    """Layar tak terlihat di depan adegan yang menghapus isinya: kotak k = (x0, x1, z0, z1), boleh berlubang. Di balik layar gambarnya menjadi tembus."""
    x0, x1, z0, z1 = k; o = lempeng([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], .1, mat('lubang intip', '#000000'), (0, -20, 0), (pi / 2, 0, 0), lubang, 0); o.is_holdout = True; o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; return o
def t8_mikro():
    """Segenggam tanah di empat pembesaran, 96 x 24 satuan: 4 kotak @ 24 x 24 (SVG 240 x 240), miring 0; isinya dipotong lingkaran berjari-jari 115 berpusat di (120, 120), di luarnya tembus. Titik tengah tiap makhluk (x, y; jari-jari sentuhnya) di kotaknya:
    1x (1 cm = 19): cacing (143, 94) (120, 97) (108, 122) (90, 164) lebar 10, panjang 190; kaki seribu (91, 49; 30) sepanjang 57; semut (41, 84) (47, 110) (61, 121), masing-masing 11; permukaan tanah y = 63; akar rumput (84, 90) dan (166, 90).
    10x (1 mm = 19): ekor pegas (78, 82; 18) sepanjang 29 dan (150, 171; 16) sepanjang 25; tungau (150, 66; 12) selebar 19 dan (62, 170; 11); butir pasir (78, 112) bergaris tengah 42; akar berambut di x 186-204.
    100x (0,1 mm = 19): akar bermikoriza selebar 57 di x 10-78 dengan benang jingga, sentuh di (45, 120; 32); spora (92, 44) (104, 178) (86, 214); benang jamur pengurai di sisa daun (170, 174; 45); nematoda dari (88, 82) lewat (154, 92) ke (214, 104), tebalnya 6; protozoa (123, 116; 13) dan (112, 208; 13) sepanjang 20.
    1.000x (0,01 mm = 19): koloni bakteri (92, 150; 32) (170, 78; 28) (150, 204; 21), tiap batang 4-5; aktinomisetes (64, 190; 30); sehelai benang jamur setebal 9,5 di (176, 36); lempeng liat di sela-selanya."""
    X = _kotak_sel(4, 24); [f(x) for f, x in zip((_mikro_1, _mikro_2, _mikro_3, _mikro_4), X)]
    _tutup((-52, 52, -16, 16), [[(x + 11.5 * cos(2 * pi * i / 180), 11.5 * sin(2 * pi * i / 180)) for i in range(180)] for x in X])
    _terang(2.7); lampu((-40, -46, 30), 7000, 24, '#fff6e6', (0, 0, 0)); kamera_datar(96, 0); return dict(tembus=True, terang=.15)

# ---------- lereng, tetes hujan, teras ----------
def _kentang(D, S, B, x, y, z, H, R, b=1, n=11, w=('#26701f', '#3b8f2a', '#2f7f24', '#1f5f1c')):
    """Rumpun kentang setinggi H selebar 2 R: batang menyebar, daun majemuk menyirip, bunga putih di ujungnya. D untuk _daunan, S untuk _pembuluh, B untuk mahkota bunganya."""
    a = _acak(b); c1, c2 = warna('#6f8f45'), warna('#8fb05a')
    for i in range(n):
        q = 2.39996 * i + a.uniform(-.3, .3); k = (.18 + .82 * ((i + .5) / n) ** .6); u = Vector((x + R * .80 * k * cos(q), y + R * .55 * k * sin(q), z + H * (.96 - .46 * k * k) * a.uniform(.92, 1.04))); P = _halus3([(x + .10 * R * cos(q), y, z - .05), (x + R * .32 * k * cos(q), y + R * .22 * k * sin(q), z + H * .45), tuple(u)], 7); m = len(P); S.append(([tuple(p) for p in P], [.030 * H * (1.2 - .7 * j / m) for j in range(m)], c1, c2))
        for j in range(3, m, 2):
            for o in ((-1, 1) if j < m - 1 else (0,)):
                p = P[j]; d = (P[min(j + 1, m - 1)] - P[j - 1]).normalized(); s = d.cross(Vector((0, 0, 1))); s = s.normalized() if s.length > .1 else Vector((1, 0, 0)); e = (d * .55 + s * o * a.uniform(.8, 1.1) + Vector((0, -.18, a.uniform(.0, .45)))).normalized(); L = H * a.uniform(.30, .42); T = [p + e * L * t + Vector((0, 0, -.22 * L * t * t)) for t in (0, .25, .5, .75, 1)]; S.append(([tuple(t) for t in T], [.010 * H, .010 * H, .009 * H, .008 * H, .005 * H], c2, c2)); f = e.cross(Vector((0, 0, 1))).normalized(); wn = a.choice(w)
                for t, l in ((1, .60), (2, .50), (3, .56)):
                    for g in (-1, 1): D.append((tuple(T[t]), tuple((f * g + e * .45 + Vector((0, 0, a.uniform(-.25, .15)))).normalized()), (0, -.35, 1), L * l * a.uniform(.9, 1.1), L * l * .62, a.uniform(.3, .9), .22, wn, campur(wn, '#8fc94a', a.uniform(.10, .32))))
                D.append((tuple(T[4]), tuple((e + Vector((0, 0, -.2))).normalized()), (0, -.35, 1), L * .74, L * .50, a.uniform(.3, .9), .22, wn, campur(wn, '#8fc94a', a.uniform(.10, .32))))
        if i in (0, 2, 5, 7, 8):
            for h in range(3): c = u + Vector((.11 * (h - 1), -.10 - .03 * h, .17 + .05 * (h % 2))) * H; S.append(([tuple(u), tuple(u.lerp(c, .5)), tuple(c)], [.009 * H] * 3, c2, c2)); [B.append((tuple(c), (cos(t), -.30, sin(t)), (0, -1, .3), .098 * H, .088 * H, .4, .1, '#f4eefc', '#ffffff')) for t in [2 * pi * j / 5 + h for j in range(5)]]; bola(.026 * H, tuple(c + Vector((0, -.035 * H, 0))), mat('putik kentang', '#f2a50e', .5), (1, 1, 1.2), 12)
def _ulang(D, x0, l, tepi=2.0):
    """Mengulang entri yang dekat tepi kiri dan kanan kotak, supaya potongannya menyambung kalau gambarnya dijejerkan."""
    H = list(D)
    for d in D:
        p = d[0] if isinstance(d[0][0], (int, float)) else d[0][0]
        for s in (-1, 1):
            if (p[0] - x0 < tepi) if s > 0 else (x0 + l - p[0] < tepi): g = lambda v: (v[0] + s * l, v[1], v[2]); H.append(((g(d[0]) if isinstance(d[0][0], (int, float)) else [g(v) for v in d[0]]), *d[1:]))
    return H
def t8_lereng():
    """Tumbuhan dan penutup tanah untuk alat lereng, 60 x 12 satuan: 6 kotak @ 10 x 12 (SVG 100 x 120), miring 5, alasnya di y = 116. 1 rumpun kentang berbunga putih (x 11-89, y 73-118); 2 rumpun rumput (x 28-75, y 84-116); 3 pohon hutan (x 5-98, puncaknya y = 4, batangnya x = 50); 4 hamparan daun gugur (y 101-120) dan 5 hamparan jerami (y 105-119), keduanya penuh x 0-100 dan tepi kiri serta kanannya menyambung kalau dijejerkan; 6 gundukan bedengan (x 2-98, puncaknya y = 98)."""
    X = _kotak_sel(6, 10); m = 5; z0 = (6 - 11.6) / cos(rad(m)); a = _acak(9); r = np.random.default_rng(9)
    D, S, B = [], [], []; _kentang(D, S, B, X[0], 0, z0, 3.75, 4.0, 4); _daunan(D, _mw('daun kentang', .55, .15, .06, benjol=.35, frek=7, jarak=.03), 7, lambda t: sin(pi * min(1, t * .95 + .05) ** .80) ** .8); _pembuluh(S, _mw('batang kentang', .6, .1), 7); _daunan(B, _mw('mahkota kentang', .6, sss=.15), 4, lambda t: sin(pi * min(1, t * .9 + .08)) ** .7); _tanah_kaki(X[0], 0, z0 - .1, 1.5, .30, 3, 200)
    D = []
    for i in range(640): q, k = a.uniform(0, 6.3), a.random() ** .6; L = a.uniform(2.1, 3.7) * (1 - .10 * k); w = a.choice(('#4f9a26', '#67b035', '#3d8526', '#82c244', '#2f7322')); D.append(((X[1] + 1.0 * k * cos(q), .6 * k * sin(q), z0 - .05), (cos(q) * (.12 + 1.15 * k), sin(q) * (.1 + .8 * k), 1), (-cos(q), -sin(q), .3), L, a.uniform(.10, .17), -a.uniform(.7, 2.1), .5, campur(w, '#173a12', .40), campur(w, '#d5e57a', a.uniform(0, .25))))
    _daunan(D, _mw('helai rumpun', .55, .12, .08), 7, lambda t: (1 - t ** 2.4) * min(1, .7 + 2 * t))
    def jejer(o, y):
        """Memindahkan hamparan ke kedalaman y tanpa mengubah letaknya di gambar, lalu menaruh salinan yang tidak terlihat di kiri dan kanannya, supaya gelap terang di sambungannya sama."""
        o.location = (0, y, -y * math.tan(rad(m)))
        for s_ in (-10, 10): q = o.copy(); kol.objects.link(q); q.location.x = s_; q.visible_camera = False
    _pohon_rindang(X[2] - .05, 9.3, z0 - 9 * math.tan(rad(m)), 11.1, 4.35, 21, ('#3f8038', '#5f9f44', '#2f6b30', '#7cb250'), u=.42, n=15000)
    # daun gugur dan jerami yang menyambung di tepinya
    x0 = X[3] - 5; D = []
    for i in range(330): q, L = a.uniform(0, 6.3), a.uniform(.95, 1.7); c = a.choice(('#8f470c', '#6e3208', '#b3690e', '#50280d', '#9c550c', '#c98210')); D.append(((x0 + a.uniform(0, 10), a.uniform(-1.3, 1.9), z0 + .05 + .62 * a.random() ** 1.2), (cos(q), sin(q) * .7, a.uniform(-.35, .45)), (a.gauss(0, .45), a.gauss(-.35, .4), 1), L, L * a.uniform(.42, .62), a.uniform(-.6, 1.0), a.uniform(0, .5), c, campur(c, '#e8b04a', a.uniform(0, .25))))
    o = _daunan(_ulang(D, x0, 10), _mw('daun hamparan', .8, benjol=.3, frek=10, jarak=.02), 7, lambda t: sin(pi * min(1, t * .94 + .05) ** .78) ** .85); jejer(_potong_x(o, x0, x0 + 10), -6); o = _daunan(_ulang([((p[0], p[1] * .8, z0 + .02), (d[0], d[1], .02), (0, 0, 1), L * 1.1, w * 1.2, .1, .1, campur(c, '#2a1a10', .45), campur(c, '#2a1a10', .35)) for p, d, n_, L, w, *_, c, e in D[:200]], x0, 10), _mw('daun gugur bawah', .8), 5, lambda t: sin(pi * min(1, t * .94 + .05) ** .78) ** .85); jejer(_potong_x(o, x0, x0 + 10), -6)
    x0 = X[4] - 5; S = []
    for i in range(560): q = a.gauss(0, .5) + (pi if a.random() < .5 else 0); L = a.uniform(1.6, 4.2); p = Vector((x0 + a.uniform(0, 10), a.uniform(-1.3, 1.9), z0 + .06 + .62 * a.random() ** 1.1)); d = Vector((cos(q), sin(q) * .9, a.gauss(0, .10))).normalized(); n = d.cross(Vector((0, 0, 1))).normalized(); c = a.choice(('#d9b45a', '#e8c878', '#c79a40', '#f0d894', '#b98a38')); k = a.uniform(.035, .060); T = [p + d * L * (t - .5) + n * .12 * L * a.uniform(-.4, .4) * (4 * (t - .5) ** 2 - .4) + Vector((0, 0, .05 * L * a.uniform(-.2, .8) * (1 - 4 * (t - .5) ** 2))) for t in (0, .25, .5, .75, 1)]; S.append(([tuple(v) for v in T], [k, k * 1.05, k, k * 1.05, k * .9], warna(c), warna(campur(c, '#fff0c0', .25))))
    H = [([(v[0], v[1], v[2]) for v in P], *k) for P, *k in S]; H += [([(v[0] + s * 10, v[1], v[2]) for v in P], *k) for P, *k in S for s in (-1, 1) if (min(v[0] for v in P) < x0 if s > 0 else max(v[0] for v in P) > x0 + 10)]; o = _pembuluh(H, _mw('jerami', .5, .15, .05), 7); jejer(_potong_x(o, x0, x0 + 10), 0)
    # bedengan
    hb = lambda x: 1.42 * max(0, 1 - ((x - X[5]) / 4.62) ** 2) ** .72; n = 5200; x = X[5] + 4.62 * (1 - 2 * r.random(n)); y = r.uniform(-1.2, 2.2, n); k = .045 + .27 * r.random(n) ** 3.2; lembar(lambda i, j: (X[5] - 4.6 + 9.2 * i, -1.1 + 3.4 * j, z0 + max(0, hb(X[5] - 4.6 + 9.2 * i) - .10)), 80, 8, mat('isi bedengan', '#3a281c', .95, benjol=.5, frek=6)); lembar(lambda i, j: (X[5] - 4.6 + 9.2 * i, -1.1, z0 + j * max(0, hb(X[5] - 4.6 + 9.2 * i) - .10)), 80, 6, mat('isi bedengan', '#3a281c', .95, benjol=.5, frek=6)); m_ = n // 3; P = [(p, q, z0 + hb(p) - .35 * u + .03) for p, q, u in zip(x[m_:], y[m_:], k[m_:])] + [(p, -1.12 - .3 * u, z0 + .05 + (hb(p) - .05) * t) for p, u, t in zip(x[:m_], k[:m_], r.random(m_))]; k = np.concatenate([k[m_:], k[:m_]]); ok = np.array([p[2] - u * .7 > z0 - .06 or hb(p[0]) < .25 for p, u in zip(P, k)]); P = np.array(P); P[:, 2] = np.maximum(P[:, 2], z0 + k * .55); _sebar(_bentuk_remah(16, 2, .6), P[ok], k[ok], _palet(int(ok.sum()), ('#4a3324', '#5b402c', '#6e4e35', '#7d5a3c', '#3a281c'), 4), _mw('remah bedengan', .95, benjol=.45, frek=12, jarak=.035, bintik=.2, frek2=9))
    _terang(2.7); lampu((-26, -26, 18), 4600, 13, '#fff6e6', (0, 0, 0)); kamera_datar(60, m); return dict(tembus=True, terang=.12)
def _tetes_hujan(p, r, m, ekor=0, mk=None):
    """Tetes hujan besar: hampir bulat, bawahnya sedikit rata; ekor = panjang bekas geraknya."""
    x, y, z = p; bubut([(r * sin(t) * (1.0 if t > pi / 2 else 1.02), r * (-cos(t) * (.82 if t < pi / 2 else 1.02 + .12 * (-cos(t)) ** 4))) for t in [pi * i / 40 for i in range(41)]], m, (x, y, z), seg=48, sudut=80)
    if ekor: [bubut([(.01, 0), (w, .10 * e), (w * .75, .45 * e), (.008, e)], mk, (x + q * r, y + .1, z + r * (1.42 - .55 * abs(q))), seg=12) for q, w, e in ((-.62, .042, .62 * ekor), (0, .06, ekor), (.62, .042, .62 * ekor))]
def t8_tetes():
    """Setetes hujan di dua permukaan tanah, 36 x 19 satuan (SVG 360 x 190, sama dengan tetes.svg), miring 16. Dua bongkah: kiri x 8-174, kanan x 186-352; permukaannya y 74 (belakang) sampai 94 (depan), muka potongannya y 94-166; y 168-190 kosong untuk nama. Kiri gundul: kawah bekas tetes, satu tetes yang baru pecah di (92, 80) dengan butir tanah terpental, dan kerak liat pucat y 94-101 yang menutup pori. Kanan: daun gugur, jerami, dan rumput y 58-94, tanah remah berpori, lorong cacing dari (300, 94) sampai (264, 150). Tetes yang jatuh: kiri (38, 30) (92, 24) (142, 40), kanan (222, 34) (272, 22) (322, 36)."""
    m = 16; s, c = sin(rad(m)), cos(rad(m)); a = _acak(12); r = np.random.default_rng(12); zt = (9.5 - 9.4) / c; zb = (9.5 - 16.6) / c; dl = 6.9; q = lambda u, v, y=0: (u / 10 - 18, (9.5 - v / 10 - y * s) / c); xa, xb = (-17.2, -.6), (.6, 17.2); rm = _mw('tanah tetes', .92, benjol=.5, frek=8, jarak=.045, bintik=.2, frek2=7)
    # kiri: tanah padat, kerak tipis di atasnya
    K = [(-14.4, 3.6, .95), (-11.6, 1.6, .75), (-4.4, 4.2, .90), (-2.4, 1.7, .70), (-13.2, 5.8, .60), (-6.6, 1.0, .55), (-10.2, 5.0, .70), (-3.0, 6.0, .55), (-16.1, 1.3, .55)]; T0 = (-8.8, 2.6, 1.25)
    def hk(x, y): return zt + .03 * _awut(x * .5, y * .5, 3, 3) + sum(-.36 * k * max(0, 1 - (d / .72) ** 2) + .17 * k * math.exp(-((d - .92) / .16) ** 2) for u, v, k in K + [T0] for d in [math.hypot(x - u, y - v) / k] if d < 1.6)
    def kiri(X, Z):
        f1, f2, i = _sel(X + .3 * _fbm(X, Z, .6, 3, 2), Z + .3 * _fbm(X, Z, .6, 3, 3), .55, 4, fy=.9); d = zt - Z; T = .10 * _fbm(X, Z, .5, 5, 5) + .06 * (1 - 1.4 * f1); W = _wnp(d / 9 + .06 * _fbm(X, Z, .5, 4, 8), [(0, '#7d5c40'), (.25, '#6f4e35'), (.6, '#85532f'), (1, '#96603a')]) * (.92 + .16 * i)[..., None]; W = _aduk_np(W, '#4a2f1e', .45 * (1 - _lembut(0, .07, f2 - f1)) * _lembut(.8, 1.6, d)); k = 1 - _lembut(.50, .78, d + .10 * _fbm(X, Z, .8, 3, 9)); W = _aduk_np(W, '#c9a57c', .85 * k); T = T * (1 - .8 * k) + .06 * k; W = _aduk_np(W, '#8f6a48', .5 * k * _lembut(.2, .8, _fbm(X, Z * 3, 1.2, 3, 10))); return T, W * (1 + .7 * _serpih(X, Z, 11))[..., None]
    at1 = lambda x: np.array([hk(float(p), 0) for p in np.atleast_1d(x)]) if np.ndim(x) else hk(float(x), 0); muka1 = _dinding(*xa, at1, zb, kiri, rm, .05, 0, 'dinding gundul'); w1 = [warna(k) for k in ('#a9825c', '#c2a07a', '#8a6545', '#5f4430')]
    def wa(x, y, z): d = min(math.hypot(x - u, y - v) / k for u, v, k in K + [T0]); return _aduk(_aduk(_aduk(w1[0], w1[1], .5 + 1.1 * _awut(x * .5, y * .5, 5, 4)), w1[2], max(0, 1 - d / .62)), w1[3], .35 * max(0, 1.4 * _awut(x * 2.2, y * 2.2, 2, 3)))
    _medan(lambda i, j: ((x := xa[0] + 16.6 * i), (y := dl * j if j else min(muka1(x, zt - .03), 0) - .02), hk(x, y)), wa, 260, 100, _mw('permukaan gundul', .42, .35, benjol=.25, frek=6, jarak=.03)); [silinder(k * .46, .02, (u, v, hk(u, v) + .10 * k), mat('air keruh', '#9a7049', .05, lapis=1), .005) for u, v, k in K[:5]]
    # percikan mahkota dan butir yang terpental
    u, v, k = T0; ak = mat('air hujan', '#1f86e0', .05, lapis=1, alfa=.92, pijar=.10); at = mat('air percikan', '#4a9fe4', .06, lapis=1, alfa=.88, pijar=.06); z1 = hk(u, v) + .05; mah = lambda i, j: ((g := 2 * pi * i), (l := .62 + .62 * j ** .7), (h := 1.25 * j * (1 + .20 * sin(g * 11) * j)))
    lembar(lambda i, j: (u + mah(i, j)[1] * cos(2 * pi * i), v + mah(i, j)[1] * sin(2 * pi * i), z1 + mah(i, j)[2]), 154, 12, at, tebal=.07); [bola(.12 * a.uniform(.7, 1.3), (u + 1.36 * cos(g), v + 1.36 * sin(g), z1 + 1.62 + a.uniform(-.1, .4)), at, seg=16) for g in [2 * pi * (i + .32) / 11 for i in range(11)]]; P, R = [], []
    for i in range(74): g = a.uniform(0, 6.3); l = 1.2 + 3.4 * a.random() ** 1.3; h = 2.9 * max(.05, 1 - ((l - 1.9) / 2.9) ** 2) * a.uniform(.35, 1); P.append((u + l * cos(g), v + l * sin(g) * .7, z1 + h)); R.append(a.uniform(.06, .20))
    _sebar(_bentuk_remah(12, 2, .6), P, R, _palet(len(P), ('#6b4a30', '#8a6444', '#54391f', '#a57c56'), 3), rm)
    # kanan: tanah remah berpori, serasah, lorong cacing
    L = [(p.x, p.z) for p in _halus3([(x, 0, z) for x, z in (q(300, 90), q(303, 104), q(293, 116), q(297, 128), q(282, 139), q(264, 150))], 8)]
    def kanan(X, Z):
        d = zt - Z; e, f = X + .3 * _fbm(X, Z, .7, 3, 12), Z + .3 * _fbm(X, Z, .7, 3, 13); f1, f2, i = _sel(e, f, .85, 14); g1, g2, j = _sel(e, f, 2.2, 15); po = _lembut(.52, .72, i) * _lembut(.46, .26, f1) * _lembut(8.5, 5, d); T = .32 * (1 - 1.45 * f1) + .13 * (1 - 1.5 * g1) - .85 * po + .08 * _fbm(X, Z, 1.6, 4, 7); W = _wnp(d / 9 + .06 * _fbm(X, Z, .5, 4, 8), [(0, '#3a281c'), (.30, '#4a3324'), (.62, '#6b472f'), (1, '#8a5836')]) * (.80 + .36 * i)[..., None]; W = _aduk_np(W, '#140d08', .9 * po + .65 * (1 - _lembut(0, .13, f2 - f1)) + .3 * (1 - _lembut(0, .12, g2 - g1))); T, W = _ukir(X, Z, T, W, L, .50); return T, W * (1 + _serpih(X, Z, 16))[..., None]
    muka2 = _dinding(*xb, zt, zb, kanan, rm, .05, 0, 'dinding remah'); n = 2100; P, R = [], []
    while len(P) < n:
        x, k = r.uniform(xb[0] + .1, xb[1] - .1), .045 + .22 * r.random() ** 3.2; z = zt - .1 - 7.1 * r.random() ** 1.2
        if min(math.hypot(x - p, z - t) for p, t in L) > .56 + k: P.append((x, muka2(x, z) - .3 * k, z)); R.append(k)
    _sebar(_bentuk_remah(16, 2, .6), P, R, _palet(n, ('#4a3324', '#5b402c', '#3a281c', '#6e4e35'), 2), rm); _medan(lambda i, j: ((x := xb[0] + 16.6 * i), dl * j if j else _tepi(muka2, x, zt), zt + .10 * _awut(i * 9, j * 4, 2, 4) - (0 if j else .13)), lambda x, y, z: _aduk(warna('#3a281c'), warna('#5b402c'), .5 + _awut(x, y, 4, 4)), 160, 60, rm); D = []; [_akar(D, (x, 0, zt - .1), (sd, 0, -1), l, k, a, muka2, 16, .24, .08, .5, w=('#ecdab2', '#bfa071'), tingkat=2, timbul=.8) for x, sd, l, k in ((3.4, .1, 5.4, .085), (3.2, -.6, 3.4, .06), (3.6, .7, 3.8, .06), (7.9, -.1, 4.6, .07), (14.9, .1, 4.4, .07))]; D = [(P_[:k], R_[:k], *w) for P_, R_, *w in D for k in [next((i for i, p in enumerate(P_) if min(math.hypot(p[0] - u_, p[2] - v_) for u_, v_ in L) < .60 or not xb[0] + .1 < p[0] < xb[1] - .1), len(P_))] if k > 2]; _pembuluh(D, _mw('akar tetes', .75, .05, .05), 8); D = []
    for x, y, h, n_ in ((3.4, .25, 2.7, 34), (7.9, .35, 2.2, 26), (14.9, .30, 2.6, 34), (11.6, 4.4, 2.4, 26)):
        for _ in range(n_): g, k = a.uniform(0, 6.3), a.random() ** .6; w = a.choice(('#4f9a26', '#67b035', '#3d8526', '#82c244')); D.append(((x + .22 * k * cos(g), y + .15 * k * sin(g), zt - .05), (cos(g) * (.1 + .85 * k), sin(g) * (.1 + .6 * k), 1), (-cos(g), -sin(g), .3), h * a.uniform(.62, 1.08), a.uniform(.10, .16), -a.uniform(.5, 1.8), .5, campur(w, '#173a12', .35), campur(w, '#d5e57a', a.uniform(0, .25))))
    _daunan(D, _mw('rumput tetes', .55, .12, .08), 7, lambda t: (1 - t ** 2.4) * min(1, .7 + 2 * t))
    _cacing_utuh([(x, muka2(x, z) - .42, z) for x, z in [L[i] for i in (13, 18, 23, 28, 33, 38)]], .36, ('#b9614f', '#e39c88'), 6, (.24, .33)); D = []
    for i in range(330): g, l = a.uniform(0, 6.3), a.uniform(1.2, 2.3); w = a.choice(('#8f470c', '#6e3208', '#b3690e', '#50280d', '#9c550c', '#c98210')); x, y = a.uniform(xb[0] + .6, xb[1] - .6), a.uniform(-.25, dl - .3); D.append(((x - .5 * l * cos(g), y - .3 * l * sin(g), zt + .12 + .95 * a.random() ** 1.3), (cos(g), sin(g) * .7, a.uniform(-.25, .40)), (a.gauss(0, .40), a.gauss(-.40, .35), 1), l, l * a.uniform(.42, .60), a.uniform(-.5, 1.0), a.uniform(0, .5), w, campur(w, '#e8b04a', a.uniform(0, .25))))
    o = _daunan(D, _mw('serasah tetes', .78, .04, 0, benjol=.3, frek=9, jarak=.03), 8, lambda t: sin(pi * min(1, t * .94 + .05) ** .78) ** .85); _potong_x(o, *xb); S = []
    for i in range(120): g = a.gauss(0, .5); l = a.uniform(2.2, 4.4); p = Vector((a.uniform(xb[0] + 1, xb[1] - 1), a.uniform(-.2, dl - .4), zt + .35 + .9 * a.random())); d = Vector((cos(g), sin(g), a.gauss(0, .10))); w = a.choice(('#d0a03a', '#dcb452', '#b98426', '#e6c46a')); S.append(([tuple(p + d * l * t + Vector((0, 0, -.10 * l * (4 * t * t)))) for t in (-.5, -.25, 0, .25, .5)], [.055] * 5, warna(w), warna(campur(w, '#fff0c0', .3))))
    o = _pembuluh(S, _mw('jerami tetes', .5, .15, .05), 7); _potong_x(o, *xb); px, pz = q(232, 72, 1.6); [bola(k, (px + dx, 1.4 + dy, pz + dz), ak, (1, 1, .55), 20) for dx, dy, dz, k in ((0, 0, .1, .34), (.9, .4, .05, .20), (-.8, -.3, .02, .16), (4.6, 1.2, .15, .28), (9.0, .4, .1, .24), (5.6, -.4, .1, .15))]
    je = mat('jejak tetes', '#7fbde8', .3, alfa=.55); [_tetes_hujan((q(x, y)[0], 0, q(x, y)[1]), k, ak, 1.35, je) for x, y, k in ((38, 30, .66), (92, 24, .74), (142, 40, .60), (222, 34, .66), (272, 22, .60), (322, 36, .70))]
    _terang_tanah(3.0, (.55, .72, -.80)); lampu((-14, -20, 14), 1500, 9, '#fff6e6', (0, 0, 0)); kamera_datar(36, m); return dict(tembus=True, terang=.12)
def _tepi(muka, x, z): return min(0, *(muka(x, z - d) for d in (.02, .06, .10, .14, .18))) - .03      # tepi depan permukaan, sedikit di depan tonjolan dindingnya
def _padi_muda(D, x, y, z, H, a, n=16):
    """Serumpun padi muda: helai tegak yang ujungnya melengkung."""
    for _ in range(n): q, k = a.uniform(0, 6.3), a.random(); w = a.choice(('#5fb524', '#7cc834', '#4a9f20', '#94d444')); D.append(((x + .10 * k * cos(q), y + .10 * k * sin(q), z), (cos(q) * .34 * k, sin(q) * .30 * k, 1), (-cos(q), -sin(q), .3), H * a.uniform(.75, 1.1), .10, -a.uniform(.2, .9), .5, campur(w, '#2f5a22', .30), campur(w, '#e6f2a0', a.uniform(0, .25))))
def t8_teras():
    """Dua penampang lereng 20 derajat, 36 x 20 satuan (SVG 360 x 200, sama dengan teras.svg), miring 20. Kiri x 8-172: lereng polos, tepi depan permukaannya lurus dari (8, 62) sampai (172, 122), beralur erosi, lapisan gelapnya hampir habis di tengah, dan lumpur menumpuk di kakinya. Kanan x 188-352: lima teras bangku selebar 32,8; tepi depan bidang datarnya di y = 68, 80, 92, 104, 116 mulai x = 188, 220,8, 253,6, 286,4, 319,2; bibirnya berumput dan ada padi muda setinggi 14. Dasar keduanya y = 176; belakang permukaannya 21 satuan lebih tinggi."""
    m = 20; s, c = sin(rad(m)), cos(rad(m)); a = _acak(15); r = np.random.default_rng(15); Z = lambda v: (10 - v / 10) / c; dl = 6.2; zb = Z(176); xa, xb = (-17.2, -.8), (.8, 17.2); z0, z1 = Z(62), Z(122); rm = _mw('tanah teras', .93, benjol=.5, frek=8, jarak=.045, bintik=.2, frek2=7)
    # kiri: lereng polos beralur
    h0 = lambda x: z0 + (z1 - z0) * (np.asarray(x, float) - xa[0]) / 16.4; Al = [(1.1, .85, .5, .04), (2.7, 1.0, 1.4, .16), (4.3, .8, 2.2, .0), (5.5, .7, 3.1, .30), (1.9, .6, 4.4, .42), (3.6, .55, 5.2, .38)]
    def alur(x, y): t = (x - xa[0]) / 16.4; return [(k * halus(o, o + .30, t) * (1 - .75 * halus(.80, .95, t)) * (.38 + .50 * t), abs(y - v - .75 * _de(x * .30, f, 2) - .16 * sin(x * .9 + f)) / (.24 + .22 * t)) for v, k, f, o in Al]
    def hl(x, y): t = (x - xa[0]) / 16.4; return float(h0(x)) - max(k * math.exp(-(d * d)) for k, d in alur(x, y)) + .05 * _awut(x * .8, y * .8, 2, 4) + .25 * max(0, t - .86) / .14 * .6
    at1 = lambda x: np.array([hl(float(p), 0) for p in np.atleast_1d(x)]) if np.ndim(x) else hl(float(x), 0)
    def tanah_(H0, b, atas):
        def fn(X, Z_):
            tb = atas(X); u = 2.1; T, W, s_ = _lapis_tanah(X * u, Z_ * u, [u * (H0(X) + d) for d in (.25, .15, -tb, -tb - 9, -tb - 13, -tb - 16)], b); return T * .60 + .10 * _fbm(X, Z_, .25, 3, b + 3), W
        return fn
    muka1 = _dinding(*xa, at1, zb, tanah_(h0, 70, lambda X: .12 + .55 * _lembut(.45, 0, (X + 17.2) / 16.4) + .55 * _lembut(.84, 1, (X + 17.2) / 16.4)), rm, .05, 0, 'dinding lereng'); w1 = [warna(k) for k in ('#5b402c', '#8a5836', '#a8703f', '#6e452a', '#b98a5e')]
    def wl(x, y, z): t = (x - xa[0]) / 16.4; al = max(min(1, 4.5 * k) * math.exp(-(d / .8) ** 4) for k, d in alur(x, y)); k = _aduk(_aduk(w1[0], w1[1], halus(.05, .38, t + .16 * _awut(x * .4, y * .5, 3, 4))), w1[4], halus(.80, .96, t + .05 * _awut(x, y, 1, 3))); return _aduk(_aduk(k, w1[2], .30 * max(0, 1.5 * _awut(x * 1.5, y * 1.5, 6, 4))), warna('#4a2917'), .85 * al)
    _medan(lambda i, j: ((x := xa[0] + 16.4 * i), (y := dl * j if j else _tepi(muka1, x, hl(x, 0))), hl(x, max(y, 0)) - (0 if j else .13)), wl, 300, 150, rm); n = 420; x = r.uniform(xa[0] + .1, xa[1] - .1, n); y = r.uniform(.1, dl, n); k = .04 + .15 * r.random(n) ** 3; _sebar(_bentuk_remah(14, 2, .6), [(p, q, hl(p, q) + .2 * u) for p, q, u in zip(x, y, k)], k, _palet(n, ('#8a5836', '#6e452a', '#a8703f', '#5b402c'), 4), rm); [_bongkah((x, y, hl(x, y) + .05), (k, k * .8, k * .6), ('#8f8a80', '#a9a49a', '#7d7a74'), 5 + i, 14, .1, .04, 2, None, (0, 0, i), 2) for i, (x, y, k) in enumerate(((-9.4, 1.9, .30), (-6.2, 3.7, .36), (-3.4, .8, .30), (-12.2, 4.6, .24), (-1.9, 3.0, .34)))]
    D = []; [D.extend(_t) for _t in [[((x + .05 * a.gauss(0, 1), y + .05 * a.gauss(0, 1), hl(x, y)), (a.gauss(0, .5), a.gauss(0, .5), 1), (0, -1, .3), a.uniform(.35, .8), .07, a.uniform(-1, 1), .4, '#8a8a3a', '#c9b45a') for _ in range(9)] for x, y in ((-16.4, 1.6), (-15.3, 4.2), (-13.6, .9), (-10.6, 3.4), (-7.7, .6))]]; _daunan(D, _mw('rumput kering', .7), 5, lambda t: (1 - t ** 2.2))
    # kanan: lima bangku datar, tebingnya berumput
    lb = 3.28; yt = [68, 80, 92, 104, 116]; zz = [Z(v) for v in yt]; tb = .55
    def hr(x):
        x = np.asarray(x, float); i = np.clip(((x - xb[0]) / lb).astype(int), 0, 4); f = (x - xb[0]) / lb - i; H = np.array(zz)[i]; H1 = np.array(zz + [zz[-1]])[i + 1]; return np.where((f > 1 - tb / lb) & (i < 4), H + (H1 - H) * _lembut(1 - tb / lb, 1, f), H) + np.where((f > .74 - tb / lb) & (f < 1 - .6 * tb / lb), .16 * np.sin(np.clip((f - (.74 - tb / lb)) / (.26 + .4 * tb / lb), 0, 1) * pi), 0)
    muka2 = _dinding(*xb, hr, zb, tanah_(lambda X: hr(X), 90, lambda X: 1.05 + .10 * _fbm(X, 0 * X, .6, 3, 5)), rm, .05, 0, 'dinding teras'); _medan(lambda i, j: ((x := xb[0] + 16.4 * i), (y := dl * j if j else _tepi(muka2, x, float(hr(x)))), float(hr(x)) + .04 * _awut(x * .9, y * .9, 4, 4) - (0 if j else .13)), lambda x, y, z: _aduk(_aduk(warna('#3f2c1f'), warna('#5b402c'), .5 + 1.1 * _awut(x * .8, y * .8, 4, 4)), warna('#5f7f36'), .8 * float(_lembut(.68, .80, np.array(((x - xb[0]) / lb) % 1)))), 420, 60, rm); D = []
    [_padi_muda(D, xb[0] + lb * i + .42 + .56 * k + a.uniform(-.05, .05), .55 + 1.15 * j + a.uniform(-.06, .06), zz[i] - .03, 1.42 * a.uniform(.92, 1.08), a, 15) for i in range(5) for k in range(4) for j in range(5)]; _daunan(D, _mw('padi muda', .5, .15, .10), 6, lambda t: (1 - t ** 2.6) * min(1, .7 + 2 * t))
    def hj(x, y): f = ((x - xb[0]) / lb) % 1; return float(hr(x)) if f > .735 - tb / lb * .2 and x < xb[1] - .02 else None
    _rumput((*xb, -.05, dl), 9000, ('#3f8a24', '#52a02e', '#347a22', '#68b03a'), (.28, .62), .055, hj, 5, .7, _mw('rumput teras', .6, sss=.08), .42); D = []; [_akar(D, (xb[0] + lb * (i + .84) + a.uniform(-.3, .3), 0, float(hr(xb[0] + lb * (i + .84))) - .12), (a.uniform(-.5, .5), 0, -1), a.uniform(1.0, 2.1), a.uniform(.022, .036), a, muka2, 12, .26, .10, .4, w=('#d9bf8c', '#a5834f'), tingkat=1, timbul=.6) for i in range(5) for _ in range(5)]; [_akar(D, (xb[0] + lb * i + .42 + .56 * k, 0, zz[i] - .1), (a.uniform(-.4, .4), 0, -1), a.uniform(.7, 1.2), .020, a, muka2, 9, .26, .1, .3, w=('#d9bf8c', '#a5834f'), tingkat=1, timbul=.6) for i in range(5) for k in range(4)]; _pembuluh([d for d in D if all(xb[0] + .1 < p[0] < xb[1] - .1 for p in d[0])], _mw('akar teras', .75), 7)
    _terang_tanah(3.0, (.55, .72, -.80)); lampu((-14, -20, 14), 1500, 9, '#fff6e6', (0, 0, 0)); kamera_datar(36, m); return dict(tembus=True, terang=.12)

# ---------- latar seukuran diagram ----------
def t8_profil_lebar():
    """t8_profil di kanvas 36 x 29 satuan (SVG 360 x 290, sama dengan profil.svg): dindingnya di x 0-190, x 195-360 kosong untuk nama lapisan. Letak lainnya sama dengan t8_profil."""
    k = t8_profil(); _tutup((9.5, 40, -20, 20)); kamera_datar(36, 0, (8.5, 0, 0)); return k
def t8_pori_lebar():
    """t8_pori di kanvas 36 x 20 satuan (SVG 360 x 200, sama dengan pori.svg), dipotong menjadi tiga jendela 112 x 112 bersudut bulat: x 4-116 pasir, 124-236 lempung, 244-356 liat, y 34-146. Di luar jendela tembus; y 0-30 untuk judul, y 150-200 untuk keterangan."""
    k = t8_pori(); b = lambda x: [(x + sx * (5.6 - .9) + .9 * cos(a0 + pi / 2 * i / 12), sy * (5.6 - .9) + .9 * sin(a0 + pi / 2 * i / 12)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for i in range(13)]
    _tutup((-22, 22, -14, 14), [b(x) for x in (-12, 0, 12)]); kamera_datar(36, 0, (0, 0, -1)); return k
