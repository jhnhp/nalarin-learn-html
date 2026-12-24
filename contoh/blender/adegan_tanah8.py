"""Gambar untuk IPA 7 Kelas 8, Tanah bagi Kehidupan Berkelanjutan. Awalan t8s_ untuk pembuka dan cerita, t8_ untuk benda alat dan diagram.
Warna tetap: humus #2f2219, tanah atas #4a3324, tanah bawah #9a5a38, batu lapuk #b79a6e, batu #7d7a74, pasir #dcc08a, debu #b49a78, liat #a5634a."""
import kit, numpy as np
from kit import *
from bentuk_organik import lebur
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import orang, kapsul, profil
from adegan_sampul8 import BERDIRI
from adegan_gelombang8 import _cerah, _meja_tua, halus
from adegan_campuran8 import _acak, _bening, _besi, _keramik, _piring, _gelas, _uap, _cairan_miring, _kain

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
def _pot(x, y, r, h, w='#c4643a', z=0, isi=True):
    """Pot tanah liat berbibir tebal; mulutnya di z + h, jari-jari dalamnya 0,88 r."""
    m = mat('tanah liat ' + w, w, .82, benjol=.25, frek=9, jarak=.02, ragam=.35, gelap=campur(w, '#7a3a20', .4), frek2=2.2); bubut([(0, 0), (.60 * r, 0), (.63 * r, .04 * h), (.86 * r, .76 * h), (.88 * r, .77 * h), (.97 * r, .77 * h), (1.0 * r, .80 * h), (1.0 * r, .97 * h), (.97 * r, h), (.91 * r, h), (.88 * r, .97 * h), (.86 * r, .80 * h), (0, .80 * h)], m, (x, y, z), seg=96, sudut=50); return m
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
def _sekop_tancap(p, q, arah=0):
    """Sekop bergagang T, daunnya menancap di tanah pada q."""
    k = kayu('gagang sekop kebun', '#d09a5c', '#9a6a38', 1, 'Z'); p, q = Vector(p), Vector(q); d = (q - p).normalized(); antara(tuple(p), tuple(q), .05, k); antara(tuple(p - Vector((.2, 0, 0))), tuple(p + Vector((.2, 0, 0))), .055, mat('pegangan sekop', '#d8402e', .5))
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
    for i in range(6): x = -4.35 + 1.72 * i; y = -2.55 + .10 * a.uniform(-1, 1); z = tebal(x, y); _cabai(x, y, z, a.uniform(.92, 1.15), False, 20 + i, D, 1 if i in (2, 4) else 0); antara((x + .22, y + .12, z - .1), (x + .22 + a.uniform(-.05, .05), y + .14, z + 2.0), .036, aj, seg=12)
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
