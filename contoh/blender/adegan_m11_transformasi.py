"""Matematika Kelas 11 bab 3, Transformasi Fungsi. Semuanya ilustrasi. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from math import sqrt, exp
from kit_sma import kaca_jernih, cairan
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, _di, cakram, kapsul, orang, DIAM
from adegan_kesebangunan import _muka_jam, lempeng
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_kelas9 import _perahu
from adegan_trigonometri import _anak, _helai, _belakang
from fauna import _unggas, _sayap, _mata, _kaki_burung

W = ('#2f62d9', '#d9534a', '#37a06b', '#f0a02e', '#8a5bd1', '#2f9db3')
def _cat(w, kasar=.35): return mat('cat ' + w + str(kasar), w, kasar, lapis=.6)

# ---------- pelajaran 1: enam kawat ----------
def m11f_kawat():
    """Enam kawat berwarna di atas kertas berkisi. Bentuknya grafik x, x², |x|, akar x, 2 pangkat x, dan 1/x."""
    random.seed(5); k, g, s = mat('kertas kisi', '#fffdf6', .9), mat('garis kisi', '#b9cdea', .9), mat('sumbu', '#3c4860', .8); U = .54; n = 60
    jalur = lambda f, a, b: [(a + (b - a) * i / n, f(a + (b - a) * i / n)) for i in range(n + 1)]
    F = [[jalur(lambda x: x, -2.3, 2.3)], [jalur(lambda x: x * x, -1.52, 1.52)], [[(-2.3, 2.3), (-.06, .07), (.06, .07), (2.3, 2.3)]], [jalur(lambda t: sqrt(max(t, 0)), 0, 2.4)], [jalur(lambda x: 2 ** x, -2.4, 1.2)], [jalur(lambda x: 1 / x, .43, 2.35), jalur(lambda x: 1 / x, -2.35, -.43)]]
    for i, P in enumerate(F):
        with Kumpul() as q:
            kubus((3.06, 3.06, .05), (0, 0, .03), k, .02)
            for j in range(-2, 3):
                if j: kubus((2.86, .016, .004), (0, j * U, .057), g, 0); kubus((.016, 2.86, .004), (j * U, 0, .057), g, 0)
            kubus((2.9, .034, .006), (0, 0, .058), s, 0); kubus((.034, 2.9, .006), (0, 0, .058), s, 0)
            for J in P:
                pipa([(x * U, y * U, .13) for x, y in J], .072, _cat(W[i], .25), jenis='POLY'); [bola(.105, (x * U, y * U, .13), _cat(W[i], .25)) for x, y in (J[0], J[-1])]
        induk(q.isi, (-3.55 + 3.42 * (i % 3), 1.75 - 3.42 * (i // 3), 0), (0, 0, random.uniform(-.045, .045)))
    # gulungan kawat di kanan
    with Kumpul() as q:
        r = kayu('gelendong', '#d9a566', '#a8743c', 1, 'X'); silinder(.8, .12, (0, 0, 0), r, .03); silinder(.8, .12, (0, 0, .84), r, .03); silinder(.16, 1.0, (0, 0, 0), r, .02); t = _cat('#2f62d9', .25); pipa([((.5 + .05 * sin(i * .7)) * cos(i * .42), (.5 + .05 * sin(i * .7)) * sin(i * .42), .17 + .62 * abs(((i / 88) % 2) - 1)) for i in range(520)], .05, t, sisi=3)
        pipa([(.5, .1, .35), (.75, -.5, .2), (.5, -1.2, .06), (.95, -1.9, .06), (.4, -2.5, .06)], .05, t)
    induk(q.isi, (5.55, 1.55, 0)); _meja_studio('#c99a68', '#9c6f42'); kamera((.55, -9.9, 10.1), (.55, -.16, 0), 38); return dict(terang=.1)

# ---------- pelajaran 2: untaian lampu ----------
def _untaian(f, x0, x1, n, y=0, r=.13, kuat=9, kabel=.022, cahaya=0):
    """Kabel mengikuti z = f(x), dengan n lampu yang jaraknya sama."""
    pipa([(x0 + (x1 - x0) * i / 40, y, f(x0 + (x1 - x0) * i / 40)) for i in range(41)], kabel, mat('kabel', '#2a2d38', .6), jenis='POLY'); h, l = mat('dudukan', '#30343f', .5), pijar('bohlam', '#ffbe55', kuat)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; z = f(x); antara((x, y, z + .02), (x, y, z - r * .95), r * .42, h, seg=16); bola(r, (x, y, z - r * 1.85), l, (1, 1, 1.12), 24)
        if cahaya: titik((x, y - r * 1.4, z - r * 1.9), cahaya, '#ffc877', .1)
def m11f_untaian():
    """Dua untaian lampu yang bentuknya sama di halaman saat senja; untaian yang kedua dipasang lebih tinggi."""
    f = lambda k: lambda x: k + .078 * x * x; t = kayu('tiang lampu', '#8d6035', '#5d3c20', 1, 'Z')
    for x in (-4.5, 4.5): antara((x, 0, 0), (x, 0, 5.75), .11, t); bola(.16, (x, 0, 5.8), _cat('#f0a02e')); bubut([(0, 0), (.42, 0), (.5, .5), (.42, .56), (0, .5)], mat('pot kayu', '#a8623c', .8), (x, 0, 0)); [bola(.2, (x + .27 * cos(a), .27 * sin(a), .66), mat('daun pot', '#4d8a48', .85, benjol=.6, frek=6), goyang=.2, seg=20) for a in range(6)]
    _untaian(f(1.95), -4.4, 4.4, 12, kuat=5, cahaya=34); _untaian(f(3.75), -4.4, 4.4, 12, kuat=5, cahaya=34)
    # meja makan dan bangku panjang
    m = kayu('meja taman', '#b98350', '#805327', 1); kubus((4.2, 1.5, .1), (0, 2.6, .92), m, .03); [kubus((.12, 1.2, .9), (x, 2.6, .45), m, .02) for x in (-1.7, 1.7)]; [kubus((3.9, .42, .08), (0, 2.6 + s * 1.25, .52), m, .03) for s in (-1, 1)]; [kubus((.1, .34, .5), (x, 2.6 + s * 1.25, .25), m, .02) for x in (-1.5, 1.5) for s in (-1, 1)]
    for x, w in ((-1.3, '#d9534a'), (.1, '#fbf7ea'), (1.35, '#2f9db3')): wadah(.1, .26, .015, _cat(w), (x, 2.4, .97))
    bubut([(0, 0), (.42, 0), (.55, .1), (.5, .11), (.38, .03), (0, .03)], mat('piring', '#f6f1e4', .4, lapis=.6), (-.55, 2.6, .97)); [bola(.13, (-.55 + dx, 2.6 + dy, 1.1), mat('jeruk', '#ef8a2b', .6, benjol=.2, frek=30)) for dx, dy in ((-.13, 0), (.13, .02), (0, .16), (0, -.12))]
    kubus((160, 160, .2), (0, 40, -.1), mat('halaman', '#5f8f4c', .95, ragam=.35, gelap='#456f38', frek=1), 0); rumput(-9, 9, -5, 5, 15000, mat('helai senja', '#6b9a50', .85, ragam=.5, gelap='#42692f'), (.06, .18), lebar=.016)
    rumah(-6.2, 11, 0, 7, 5, 3.4, '#e9cfa8', '#8a4a38'); [kubus((1.0, .1, .9), (-6.2 + dx, 8.38, 1.65), pijar('jendela malam', '#ffd58a', 2.2), .01) for dx in (-2, 1.7)]; random.seed(3)
    for x, y, s in ((3, 13, 1.9), (8.6, 12, 2.2), (13.5, 14, 2.1), (-13.5, 14, 2.1), (.2, 17, 2)): pohon(x, y, 0, s, '#3f7044')
    for i in range(12): cemara(-34 + 6 * i, 30 + (i % 3) * 2, 0, 7 + (i * 5 % 4), '#2f4f42')
    langit([(-1, '#3a3f55'), (0, '#f6a563'), (.12, '#d98a86'), (.35, '#6e6fa8'), (1, '#2c3a72')], .62); matahari((-.4, .9, -.35), .5, '#ffb98a', 6); kamera((0, -12.2, 2.2), (0, 0, 2.95), 37); return dict(terang=.3)
def m11f_untaian_alat():
    """Untaian lampu untuk alat, 200 x 120: ujungnya di (20, 20) dan (180, 20), titik terendahnya di (100, 100)."""
    H = 120; f = lambda x: -4 + 8 * (x / 8) ** 2; _untaian(f, -8, 8, 9, 0, .5, 1.9, .09); [cakram(x, 0, 4, .36, .5, mat('paku', '#7d8595', .3, logam=1), .08) for x in (-8, 8)]; return _selesai(20, 0)

# ---------- pelajaran 3: stasiun ----------
def m11f_stasiun():
    """Peron pagi hari: kereta berhenti, penumpang mengantre, dan jam gantung menunjukkan pukul tujuh."""
    b, r, c = mat('badan kereta', '#eef1f6', .3, lapis=.7), _cat('#d8402f'), mat('jendela kereta', '#2c4159', .12, lapis=1); X = -3.75
    for k in range(3):
        y0 = -9 + 13.2 * k; kubus((3.0, 13.0, 3.3), (X, y0 + 6.5, 1.62), b, .28, seg=5); kubus((3.04, 12.9, .42), (X, y0 + 6.5, .42), r, .1); kubus((3.03, 12.9, .16), (X, y0 + 6.5, 3.02), r, .06)
        for j in range(4):
            y = y0 + 1.7 + 3.2 * j; kubus((.06, 1.36, 2.35), (X + 1.52, y, 1.32), mat('pintu', '#cfd6e2', .3, lapis=.6), .03); [kubus((.08, .5, 1.05), (X + 1.53, y + s * .33, 1.72), c, .04) for s in (-1, 1)]
            if j < 3: kubus((.08, 1.4, 1.0), (X + 1.5, y + 1.6, 1.85), c, .05)
    kubus((9.4, 70, 1.3), (2.75, 20, -.65), mat('peron', '#cdc8bd', .9, benjol=.12, frek=14), .03); kubus((.42, 70, .02), (-1.2, 20, .01), mat('garis kuning', '#f2c230', .7), .005); kubus((.16, 70, .012), (-1.86, 20, .008), mat('tepi peron', '#f7f5ee', .7), .003)
    kubus((8, 70, .3), (X - 2, 20, -1.35), mat('kerikil', '#8b857b', .95, benjol=.7, frek=14, ragam=.4), .02); [kubus((.1, 70, .16), (X + dx, 20, -1.13), mat('rel', '#6d7078', .3, logam=1), .02) for dx in (-.75, .75)]
    # atap peron dan jam gantung
    a, t = mat('atap peron', '#37506e', .5, lapis=.3), _cat('#4d6a8a'); kubus((6.6, 60, .22), (2.6, 21, 4.75), a, .05); kubus((.3, 60, .5), (-.7, 21, 4.62), _cat('#f0a02e'), .06)
    for j in range(8): y = -3 + 6 * j; antara((3.9, y, 0), (3.9, y, 4.7), .13, t); antara((3.9, y, 3.6), (1.4, y, 4.62), .07, t); antara((3.9, y, 3.6), (5.7, y, 4.62), .07, t)
    with Kumpul() as q: _muka_jam(0, 0, .82, 0, (7, 0))
    induk(q.isi, (1.02, -3.3, 3.42)); antara((1.02, -3.2, 4.3), (1.02, -3.2, 4.7), .05, t)
    for j in range(3): kubus((.5, 2.2, .1), (4.9, 1 + 6 * j, .52), kayu('bangku peron', '#c8965c', '#8d6035', 1, 'Y'), .03); [kubus((.4, .1, .5), (4.9, 1 + 6 * j + s * .85, .25), t, .02) for s in (-1, 1)]
    S = lambda s: dict(leher=(0, 2.0), siku=((-.1, .9), (.1 + .3 * s, .95)), tangan=((.1, -.05), (.25 + .6 * s, -.05 + 1.2 * s)), lutut=((.1, -1.05), (-.1, -1.05)), kaki=((.12, -2.1), (-.12, -2.1)))
    O = [(.25, -4.3, 2.7, 0, '#f0a02e', '#33415c'), (-.35, -2.9, 3.0, 1, '#2f9db3', '#4a3a63'), (.15, -.9, 3.2, 0, '#d9534a', '#2b2f3d'), (-.55, 1.5, 3.1, 0, '#37a06b', '#33415c'), (.7, 1.9, 2.8, 1, '#2f62d9', '#6b5a48'), (-.2, 4.4, 3.2, 0, '#e8733f', '#33415c'), (1.0, 5.2, 3.0, 0, '#8a5bd1', '#2b2f3d'), (.1, 7.8, 3.1, 0, '#f0c04a', '#33415c'), (2.4, -.6, -1.2, 1, '#eaeef6', '#33415c'), (2.7, 4.2, -1.4, 0, '#c96a4a', '#4a3a63')]
    for i, (x, y, p, s, bj, cl) in enumerate(O): _anak(x, y, 0, .37, p, S(s), baju=bj, celana=cl, kulit=('#c98d62', '#b97b52', '#d39a6c')[i % 3], kuncir=i % 3 == 1, rambut=('#2a1d18', '#17130f', '#4a2f1e')[i % 3])
    for i in range(7): kubus((5, 5, 7 + (i * 7 % 5) * 2.2), (-19 + 7.5 * i, 78, 3), mat(f'gedung{i % 3}', ('#c3cedd', '#b1bfd2', '#d3dae5')[i % 3], .9), .1)
    langit([(-1, '#c9b8a5'), (0, '#ffe3bd'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .85); matahari((-.55, .75, -.62), 3.0, '#ffd9a0', 2); lampu((3, -9, 4), 260, 4, '#fff0dc', (0, 0, 1)); kamera((1.75, -11.4, 2.25), (-.42, 2.2, 1.95), 33); return dict(terang=.15)

# ---------- pelajaran 4: tiga gapura ----------
def _gapura(s=1, bunga=0, benih=1, seg=26):
    """Gapura batu berbentuk z = s(4 − x²/s²), berdiri di z = 0; tepi luarnya persis parabola itu."""
    random.seed(benih); d, t = .42 * s, .8 * s; f = lambda q: (2 * s * q, 0, s * (4 - 4 * q * q)); B = [mat(f'batu gapura{i}', w, .85, benjol=.35, frek=8, ragam=.25) for i, w in enumerate(('#e8c9a0', '#dcb688', '#efd6b2'))]; L = [Vector(f(-1 + 2 * i / 200)) for i in range(201)]; P = [0]
    for i in range(200): P.append(P[-1] + (L[i + 1] - L[i]).length)
    letak = lambda u: next(((L[i], (L[i + 1] - L[i]).normalized()) for i in range(200) if P[i + 1] >= u * P[-1] - 1e-9))
    for j in range(seg):
        (a, ta), (b, tb) = letak(j / seg), letak((j + 1) / seg); na, nb = Vector((ta.z, 0, -ta.x)), Vector((tb.z, 0, -tb.x)); c = .012 * s; Q = [a + ta * c, b - tb * c, b - tb * c + nb * d, a + ta * c + na * d]; v = [tuple(p + Vector((0, y, 0))) for y in (-t / 2, t / 2) for p in Q]
        o = jala('batu', v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], B[j % 3], halus=False); m = o.modifiers.new('tumpul', 'BEVEL'); m.width = .035 * s; m.segments = 3
    if bunga:
        D, E = mat('daun rambat', '#4f9147', .8, ragam=.5, gelap='#33682f'), [mat('bunga' + w, w, .6, sss=.1) for w in ('#e8547c', '#f7a5bd', '#fbe3ea')]
        for _ in range(bunga): q = random.uniform(-.98, .98); p = Vector(f(q)); r = random.uniform(.05, .1) * s; bola(r, (p.x + random.gauss(0, .07 * s), random.choice((-1, 1)) * (t / 2 + .02 * s) * random.uniform(.3, 1), p.z + random.gauss(0, .07 * s)), D if random.random() < .72 else random.choice(E), (1.2, .7, .8), 12, (random.uniform(0, 3),) * 3)
def m11f_tangga_gapura():
    """Tiga gapura kembar di bukit berundak: gapura yang sama, dipindahkan ke kanan dan ke atas."""
    g, r = mat('dinding undak', '#cbbca3', .9, benjol=.45, frek=6, ragam=.3), mat('rumput undak', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.6); X, Z = 3.7, 1.35
    for i in range(3):
        with Kumpul() as q: _gapura(.68, 230, 7)
        induk(q.isi, (X * (i - 1), 0, Z * i))
    for i in range(1, 3): kubus((40, 12, Z), (X * (i - 1.5) + 20.0, 4.6, Z * (i - .5)), g, .05); kubus((40.1, 12.1, .16), (X * (i - 1.5) + 20.0, 4.6, Z * i - .02), r, .05)
    # anak tangga di depan tiap undakan
    for i in range(2):
        for j in range(4): kubus((.36, 1.6, Z / 4 * (j + 1)), (X * (i - .5) - 1.44 + .36 * j, -.55, Z * i + Z / 8 * (j + 1)), mat('anak tangga batu', '#e2d8c5', .85, benjol=.25, frek=9), .03)
    kubus((160, 160, .2), (0, 40, -.1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); h = mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'); rumput(-9, 9, -6, -1.45, 11000, h, (.08, .22), lebar=.016)
    for i in range(3): rumput(X * (i - 1.5) + .3, X * (i - .5) - 1.7 if i < 2 else 8, .6, 5.5, 2600, h, (.08, .22), Z * i, .016)
    for x, y, z, s in ((-7.6, 6, 0, 1.6), (-3.9, 9, Z, 1.5), (7.6, 7.5, 2 * Z, 1.7), (1.6, 9.6, 2 * Z, 1.7), (-11, 12, 0, 2.1)): pohon(x, y, z, s)
    for i in range(10): cemara(-30 + 6.5 * i, 30, 0, 8 + (i * 3 % 4))
    _siang((.5, .6, -.72), 3.2); kamera((-.9, -13.2, 4.5), (.05, 0, 2.62), 38); return dict(terang=.1)
def m11f_gapura_alat():
    """Gapura untuk alat, 132 x 132: puncaknya di (66, 22), kakinya di (22, 110) dan (110, 110)."""
    with Kumpul() as q: _gapura(2.2, 0, 1, 23)
    induk(q.isi, (0, 0, -4.4)); return _selesai(13.2, 0)

# ---------- pelajaran 5: gunung dan danau ----------
def m11f_danau():
    """Gunung bersalju dan bayangannya di danau yang tenang."""
    def tinggi(x, y):
        a = 0
        for px, py, t, l in ((1.2, 21, 8.6, 7.6), (-8.5, 25, 5.4, 6.6), (10.2, 25, 5.8, 6.8), (-17, 27, 4.8, 7), (19, 28, 4.6, 7)): d = sqrt((x - px) ** 2 + ((y - py) * 1.15) ** 2) / l; a = max(a, t * max(0, 1 - d) ** 1.18)
        n = sum(noise.noise(Vector((x * .33 * 2 ** k, y * .33 * 2 ** k, 4.2))) / 2 ** k for k in range(5)); return a * (1 + .16 * n) + .7 * n * min(1, a / 2.2) - .12 + .12 * min(1, max(0, y - 9.2))
    lembar(lambda u, v: (-30 + 60 * u, 9 + 24 * v, tinggi(-30 + 60 * u, 9 + 24 * v)), 520, 260, lapisan('gunung', [(0, '#6f9f57'), (.16, '#557f49'), (.3, '#7d7f74'), (.5, '#8f8f92'), (.6, '#b9bec8'), (.68, '#f7f9fd'), (1, '#ffffff')], 0, 8.2, .55, .5, .9, .8), sudut=0)
    m, n, l, p = __import__('kit')._dasar('air danau'); p.inputs['Base Color'].default_value = warna('#7fa9c2'); p.inputs['Metallic'].default_value = 1; p.inputs['Roughness'].default_value = .015
    t = __import__('kit')._tekstur(n, l, .55, 3, (1, 5, 1), acak=False); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .035; b.inputs['Distance'].default_value = .05; l.new(t.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal']); kubus((140, 40, .02), (0, -9.5, -.01), m, 0)
    random.seed(9)
    for i in range(120): x = random.uniform(-24, 24); y = 10.2 + random.uniform(0, 3.2); cemara(x, y, tinggi(x, y) - .1, random.uniform(.9, 1.9) * (1 + .15 * abs(x) / 12), ('#3f6b45', '#355c43', '#4b7a4a')[i % 3])
    s = mat('batu tepi', '#a9a298', .9, benjol=.5, frek=5, ragam=.4); [bola(random.uniform(.08, .3), (random.uniform(-14, 14), 9.6 + random.uniform(-.25, .3), .02), s, (1.4, 1, .6), 16, goyang=.2) for _ in range(60)]
    # dermaga kecil dan perahu di depan
    k = kayu('papan dermaga', '#b98350', '#7a4f2a', 1, 'X'); [kubus((1.5, .34, .07), (-4.6, -4.3 + .39 * i, .42), k, .02, (0, 0, random.uniform(-.015, .015))) for i in range(13)]; [antara((-4.6 + sx * .66, -4.2 + 1.45 * j, -.5), (-4.6 + sx * .66, -4.2 + 1.45 * j, .62), .075, k) for sx in (-1, 1) for j in range(4)]; _perahu(-2.4, -.4, .32, 2.2, .85, '#d9493a', 2)
    for x, y, z, r in ((-13, 60, 17, 3.4), (-8.5, 62, 16.2, 2.6), (15, 62, 19, 3), (19.5, 62, 18.2, 2.4)): bola(r, (x, y, z), mat('awan', '#ffffff', 1, pijar=.4), (1.7, 1, .55), 32, goyang=.2)
    langit([(-1, '#a9c0a0'), (0, '#fbe6cf'), (.18, '#bfdcf3'), (1, '#4f93da')], .85); matahari((.72, .55, -.62), 3.4, '#ffe2b8', 1.5); kamera((0, -12.4, 1.75), (0, 6, 1.55), 30); return dict(terang=.1)

# ---------- pelajaran 6: perahu dan cermin tegak ----------
def m11f_cermin():
    """Perahu mainan di samping cermin tegak. Layar besarnya di kanan, di bayangannya di kiri."""
    with Kumpul() as g:
        _perahu(0, 0, 0, 3.0, 1.05, '#2f62d9', 0); m = kayu('tiang layar', '#d9a566', '#a8743c', 1, 'Z'); antara((-.12, 0, .1), (-.12, 0, 3.35), .05, m); antara((-.12, 0, .78), (1.42, 0, .72), .035, m)
        jala('layar', [(-.05, 0, 3.2), (-.05, 0, .82), (1.4, 0, .78)], [(0, 1, 2)], mat('layar merah', '#d9493a', .8, pijar=.08), halus=False); jala('layar2', [(-.22, 0, 2.5), (-.22, 0, .82), (-1.2, 0, .72)], [(0, 1, 2)], mat('layar kuning', '#f5b82e', .8, pijar=.08), halus=False); jala('bendera', [(-.12, 0, 3.35), (-.12, 0, 3.68), (.36, 0, 3.52)], [(0, 1, 2)], mat('bendera', '#37a06b', .7), halus=False); antara((-.12, 0, 3.3), (-.12, 0, 3.7), .03, m)
    induk(g.isi, (-2.15, .4, .1)); [kubus((.16, .9, .3), (-2.15 + s * .75, .4, .12), kayu('penyangga', '#d9a566', '#a8743c', 1), .03) for s in (-1, 1)]
    c = mat('cermin', '#f4f8fb', .0, logam=1); r = _cat('#37a06b'); kubus((.04, 12.4, 4.5), (.06, -.8, 2.45), c, 0); kubus((.12, 12.8, 4.9), (.16, -.8, 2.45), r, .05); [kubus((.22, 12.8, .2), (.08, -.8, z), r, .06) for z in (.1, 4.8)]; [kubus((.22, .2, 4.9), (.08, -.8 + s * 6.3, 2.45), r, .06) for s in (-1, 1)]
    random.seed(2); [bola(.17, p, _cat(w), seg=24) for p, w in (((-3.1, -1.7, .17), '#f0a02e'), ((-.95, -1.2, .17), '#8a5bd1'))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#e0bb8c', '#c0935f', .5, 'X', .4, .25), .05); layar('#dfe5f1', 40, 14, 20, 3, -.4); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .7); lampu((-8, -6, 9), 1100, 3.5, '#fff0d8', (-1, 0, 1)); lampu((-3, -9, 5), 260, 5, '#dbe8ff', (0, 0, 1)); kamera((-4.1, -10.2, 3.7), (-.02, .6, 1.72), 40); return dict(terang=.1)

# ---------- pelajaran 7: tiga vas ----------
def _profil_vas(h, s=1): R = [(0, .62), (.04, .66), (.16, .92), (.32, 1.08), (.46, 1.04), (.62, .78), (.76, .52), (.86, .46), (.94, .52), (1, .64)]; return [(s * r, h * q) for q, r in R]
def _halus(P, n=8):
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = [Vector((*P[max(0, min(len(P) - 1, i + k))], 0)) for k in (-1, 0, 1, 2)]
        for j in range(n): t = j / n; v = .5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); o.append((max(0, v.x), v.y))
    return o + [P[-1]]
def _vas(x, y, h, w, z=0):
    P = _halus(_profil_vas(h)); d = [(r - .07, max(q, .1)) for r, q in P[::-1]]; bubut([(0, 0)] + P + d + [(0, .1)], mat('glasir ' + w, w, .18, lapis=1), (x, y, z), sudut=60); g = mat('pita vas', '#fffaf0', .25, lapis=.8)
    for a, b in ((.30, .345), (.60, .625), (.655, .68)): J = [(r + .012, q) for r, q in P if a * h <= q <= b * h]; bubut(J, g, (x, y, z), tutup=False, sudut=60) if len(J) > 1 else None
def m11f_vas():
    """Tiga vas dari cetakan yang sama. Lebarnya tetap, tingginya setengah, satu, dan dua kali; hiasannya ikut tertarik."""
    for x, h, w in ((-3.3, 1.45, '#2f9db3'), (0, 2.9, '#2f62d9'), (3.35, 5.8, '#d9653a')): _vas(x, 0, h, w)
    kubus((14, 4.4, .5), (0, .3, -.25), kayu('papan rak', '#d2a26c', '#a5753f', .7), .08); random.seed(4)
    layar('#efe6d8', 40, 5.5, 20, 2, -3); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-7, -7, 9), 1500, 3, '#fff0d8', (0, 0, 2)); lampu((8, -5, 5), 260, 5, '#dbe8ff', (0, 0, 2)); kamera((0, -15.4, 4.2), (0, 0, 2.82), 41); return dict(terang=.1)

# ---------- pelajaran 8: dua pegas ----------
PELANGI = ('#d9493a', '#f0902e', '#f3c93c', '#37a06b', '#2f8fe0', '#7a5bd1')
def _pegas_datar(x0, x1, y, z, r, n, tebal, warna_=PELANGI, titik_=20):
    """Pegas mendatar dari x0 ke x1 dengan n lilitan, dibagi rata menjadi beberapa warna."""
    N = n * titik_; k = len(warna_); P = [(x0 + (x1 - x0) * i / N, y + r * sin(2 * pi * i / titik_), z + r * cos(2 * pi * i / titik_)) for i in range(N + 1)]
    for j, w in enumerate(warna_): pipa(P[N * j // k:N * (j + 1) // k + 1], tebal, _cat(w, .25), jenis='POLY', sisi=5)
def m11f_pegas():
    """Dua pegas yang sama terpasang di satu balok. Pegas depan ditekan sampai panjangnya tinggal setengah; pitanya ikut pindah."""
    kubus((.7, 4.7, 2.1), (-5.55, 0, 1.05), kayu('balok pegas', '#c8965c', '#8d6035', 1, 'Z'), .08)
    for y, L in ((1.25, 10.4), (-1.25, 5.2)):
        _pegas_datar(-5.2, -5.2 + L, y, .98, .8, 24, .062); x = -5.2 + .75 * L; m = mat('pita kain', '#c8243b', .7, sss=.05); pipa([(x, y + .86 * sin(a), .98 + .86 * cos(a)) for a in [2 * pi * i / 30 for i in range(30)]], .085, m, True, sisi=3)
        for s in (-1, 1): pipa([(x, y - .1, 1.88), (x + s * .34, y - .16, 2.3), (x + s * .52, y - .16, 2.12), (x + s * .3, y - .14, 1.9), (x, y - .1, 1.88)], .055, m, sisi=3); pipa([(x, y - .12, 1.9), (x + s * .2, y - .3, 1.62), (x + s * .36, y - .42, 1.36)], .05, m, sisi=3)
        bola(.12, (x, y - .12, 1.9), m); silinder(.93, .16, (-5.2 + L + .08, y, .98), kayu('tutup pegas', '#e0b27a', '#b98448', 1), .04, (0, pi / 2, 0))
    # penggaris di depan
    kubus((11.4, .8, .07), (.0, -2.95, .035), mat('penggaris', '#f4e3a8', .6, lapis=.3), .02); t = mat('garis ukur', '#4a4334', .8)
    for i in range(33): h = .36 if i % 4 == 0 else .2; kubus((.026, h, .01), (-5.2 + .325 * i, -2.57 - h / 2, .072), t, 0)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#c9a173', '#a47a4c', .5, 'X', .45, .2), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -6, 10), 1200, 3.5, '#fff0d8', (0, 0, 1)); lampu((8, -4, 6), 300, 5, '#dbe8ff', (0, 1, 0)); kamera((-.1, -11.8, 7.4), (-.12, -.35, .5), 37); return dict(terang=.1)
def m11f_pegas_alat():
    """Pegas untuk alat, 144 x 36; ujungnya tepat di tepi kiri dan kanan."""
    _pegas_datar(-7.2, 7.2, 0, 0, 1.3, 12, .17); return _selesai(14.4, 0)

# ---------- pelajaran 9: kado dan pita ----------
def _simpul(z, w, s=1):
    m = mat('pita ' + w, w, .4, lapis=.4)
    for t in (-1, 1):
        lembar(lambda u, v, t=t: (t * s * (.12 + 1.0 * sin(pi * u) ** .8 * (1 - .35 * u) + .1 * u), s * ((v - .5) * .42 * (.5 + .5 * sin(pi * u))), z + s * (.05 + .62 * sin(2 * pi * u * .5) * (1 - u) * 1.2 + .1 * u)), 30, 4, m, tebal=.02)
        lembar(lambda u, v, t=t: (t * s * (.1 + .95 * u), s * ((v - .5) * .34 - .55 * u * u), z + s * (.12 + .18 * sin(pi * u) - .06 * u)), 20, 3, m, tebal=.02)
    bola(.2 * s, (0, 0, z + .1 * s), m, (1, 1.1, .75))
def _kado(x, y, putar, u, tertutup):
    """Kotak kado. tertutup: pitanya dipasang lebih dulu, jadi hanya tampak sebagai gundukan di bawah kertas."""
    a, b, h = u; kertas = mat('kertas kado', '#3d74e0', .55, lapis=.25); totol = mat('totol kado', '#cfe0ff', .6)
    with Kumpul() as g:
        kubus((a, b, h), (0, 0, h / 2), kertas, .05)
        if tertutup:
            kubus((.46, b + .1, h + .1), (0, 0, h / 2), kertas, .05); kubus((a + .1, .46, h + .1), (0, 0, h / 2), kertas, .05); [bola(1, (dx, dy, h), kertas, (p, .4, t), 48, (0, 0, a)) for dx, dy, p, t, a in ((-.42, .02, .62, .30, .12), (.42, -.02, .62, .30, -.12), (0, 0, .34, .42, 0), (-.5, -.3, .5, .12, .5), (.5, -.3, .5, .12, -.5))]
        else:
            m = mat('pita #d9493a', '#d9493a', .4, lapis=.4); kubus((.42, b + .05, h + .05), (0, 0, h / 2), m, .02); kubus((a + .05, .42, h + .05), (0, 0, h / 2), m, .02); _simpul(h + .06, '#d9493a', .92)
        # totol kertas di keempat muka yang terlihat
        for i in range(7):
            for j in range(5):
                p, q = -a / 2 + a * (i + .5 + .5 * (j % 2) * .9) / 7.2, h * (j + .5) / 5
                if abs(p) < a / 2 - .12 and abs(p) > .3 and (abs(q - h / 2) > .3): cakram(p, -b / 2 - .002, q, .07, .006, totol, .001)
        for i in range(7):
            for j in range(7):
                p, q = -a / 2 + a * (i + .5) / 7, -b / 2 + b * (j + .5) / 7
                if abs(p) > .32 and abs(q) > .32 and (not tertutup or (p / .95) ** 2 + (q / .5) ** 2 > 1.7): silinder(.07, .006, (p, q, h), totol, .001)
    induk(g.isi, (x, y, 0), (0, 0, putar))
def m11f_kado():
    """Dua kado: dibungkus dulu lalu diberi pita, dan diberi pita dulu lalu dibungkus."""
    _kado(-2.6, .5, .22, (2.9, 2.6, 2.1), False); _kado(2.45, .5, -.2, (2.9, 2.6, 2.1), True)
    # gulungan pita, gunting, dan gulungan kertas
    m = mat('pita #d9493a', '#d9493a', .4, lapis=.4); bubut([(.3, 0), (.72, 0), (.72, .42), (.3, .42), (.3, 0)], m, (-.1, -2.0, 0)); bubut([(.3, .02), (.3, .4), (.24, .4), (.24, .02), (.3, .02)], mat('karton', '#c8a06a', .9), (-.1, -2.0, .01)); lembar(lambda u, v: (.55 + 2.4 * u, -2.35 - .45 * sin(3.2 * u) , .05 + .36 * v + .1 * sin(5 * u) * 0), 40, 2, m, tebal=.012)
    antara((-6.4, 2.9, .34), (-2.4, 3.6, .34), .34, mat('kertas kado', '#3d74e0', .55, lapis=.25)); antara((3.4, 3.7, .3), (7.0, 3.0, .3), .3, mat('kertas kado 2', '#f3c545', .55, lapis=.25))
    _meja_studio('#ead0a8', '#cfa878'); kamera((0, -10.6, 6.2), (0, -.05, .92), 40); return dict(terang=.1)

# ---------- pelajaran 10: voli pantai ----------
def _bola_voli(pos, r=.3, putar=(0, 0, 0), alfa=1):
    """Bola voli kuning, biru, dan putih; panelnya mengikuti tiga sumbu."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=72, v_segments=36, radius=r); M = [mat(f'voli {w}{alfa}', w, .5, lapis=.3, benjol=.06, frek=60, alfa=alfa) for w in ('#f7d154', '#2f62d9', '#f7f5ee', '#c9c3b4')]
    for f in bm.faces:
        c = f.calc_center_median().normalized(); a = sorted(range(3), key=lambda i: -abs(c[i])); q = c[a[1] if a[0] == 0 else (a[0] + 1) % 3]; t = c[(a[0] + 1) % 3] / abs(c[a[0]]); f.material_index = 3 if min(abs(abs(t) - .36), abs(1 - abs(c[a[1]]) / abs(c[a[0]]))) < .035 else (1 if abs(t) < .36 else 0 if t > 0 else 2)
    o = dari_bm('voli', bm, M[0], pos, putar, True, 0); [o.data.materials.append(m) for m in M[1:]]; return o
def _net(x, y0, y1, z0, z1, m, tepi, kotak=.24, tebal=.012):
    """Net tegak di bidang x tetap, dari y0 ke y1."""
    ny, nz = round((y1 - y0) / kotak), round((z1 - z0) / kotak); [antara((x, y0 + (y1 - y0) * i / ny, z0), (x, y0 + (y1 - y0) * i / ny, z1), tebal, m, seg=6, tumpul=0) for i in range(ny + 1)]; [antara((x, y0, z0 + (z1 - z0) * i / nz), (x, y1, z0 + (z1 - z0) * i / nz), tebal, m, seg=6, tumpul=0) for i in range(nz + 1)]
    for z in (z0, z1): kubus((.05, y1 - y0, .16), (x, (y0 + y1) / 2, z), tepi, .015)
def m11f_voli():
    """Voli pantai: bola melambung melewati net, letaknya direkam beberapa kali."""
    random.seed(12); p = mat('pasir pantai', '#eed9a9', .95, benjol=.55, frek=2.2, jarak=.12, ragam=.18, gelap='#dcc08a'); kubus((160, 30, .3), (0, 0, -.15), p, 0)
    lembar(lambda u, v: (-90 + 180 * u, 13.5 + 120 * v ** 2, -.02 + .10 * noise.noise(Vector((u * 60, v * 60, 0)))), 300, 90, mat('laut', '#2f9ab8', .12, lapis=1, benjol=.6, frek=1.4, jarak=.12, ragam=.25, gelap='#1f7f9f')); lembar(lambda u, v: (-60 + 120 * u, 13.0 + .5 * v + .5 * noise.noise(Vector((u * 26, 0, 1))), .02), 200, 2, mat('buih', '#ffffff', .8))
    t, g, e = _cat('#d9534a'), mat('tali net', '#2c3550', .7), mat('tepi net', '#f7f5ee', .7)
    for y in (-2.6, 5.2): antara((0, y, 0), (0, y, 2.95), .075, t); kubus((.24, .24, .5), (0, y, .25), mat('bantalan', '#2f62d9', .7), .06)
    _net(0, -2.55, 5.15, 1.75, 2.75, g, e); [kubus((.06, .1, .012), (0, 0, 0), e, 0)]; m = mat('garis lapangan', '#2f62d9', .8)
    for y in (-2.9, 5.5): kubus((13, .07, .015), (0, y, .012), m, .002)
    for x in (-6.5, 6.5): kubus((.07, 8.4, .015), (x, 1.3, .012), m, .002)
    f = lambda x: 4.75 - .118 * (x + .35) ** 2; X = [-4.4 + 1.12 * i for i in range(8)]; [_bola_voli((x, -.2, f(x)), .27, (i * .7, i * .5, .3), 1 if i == 5 else .5) for i, x in enumerate(X)]
    _anak(-5.15, -.2, 0, .43, 0, dict(leher=(.25, 1.9), siku=((.85, 1.75), (.85, 1.7)), tangan=((1.5, 2.35), (1.5, 2.3)), lutut=((.35, -.95), (.1, -1.0)), kaki=((.45, -2.0), (-.45, -1.95)), tunduk=-.02), baju='#f0a02e', celana='#33415c'); _anak(4.75, -.2, 0, .43, 0, dict(leher=(.35, 1.75), siku=((.95, 1.25), (.95, 1.2)), tangan=((1.6, 1.0), (1.6, .95)), lutut=((.45, -.85), (.25, -.9)), kaki=((.25, -1.95), (-.6, -1.9)), tunduk=.02), arah=-1, baju='#2f9db3', celana='#f4f1e8', kuncir=True, kulit='#b97b52')
    # payung, kelapa, dan bukit di kejauhan
    for x, y, w in ((-9.5, 9.6, '#d9534a'), (9.0, 10.4, '#f0a02e')):
        antara((x, y, 0), (x + .2, y, 2.5), .05, mat('tiang payung', '#f4f1e8', .5)); [bubut([(0, .75), (.6, .62), (1.15, .32), (1.5, 0)], _cat(w if i % 2 else '#fbf7ea', .6), (x + .2, y, 1.95), 2 * pi * i / 10, 2 * pi * (i + 1) / 10, 6, tutup=False) for i in range(10)]
    def kelapa(x, y, h, c=.8):
        P = [(x + c * (q / 10) ** 2, y, h * q / 10) for q in range(11)]; pipa(P, .16, mat('batang kelapa', '#9a7a58', .9, benjol=.5, frek=9), ujung=lambda q: 1.3 - .6 * q); d = mat('daun kelapa', '#4f9147', .7, ragam=.4)
        for i in range(11): a = 2 * pi * i / 11 + .2; L = random.uniform(1.9, 2.5); lembar(lambda u, v: (P[-1][0] + (L * u) * cos(a) - (v - .5) * .5 * sin(pi * u) ** .6 * sin(a), y + (L * u) * sin(a) + (v - .5) * .5 * sin(pi * u) ** .6 * cos(a), h + .55 * sin(pi * u * .8) - 1.25 * u * u - .12 * abs(v - .5) * 2), 12, 2, d)
        [bola(.17, (P[-1][0] + .22 * cos(i * 2.1), y + .22 * sin(i * 2.1), h - .12), mat('buah kelapa', '#7d9a3a', .6)) for i in range(3)]
    kelapa(-12.6, 11.2, 5.6, 1.2); kelapa(12.4, 11.6, 6.2, -1.3); kelapa(14.6, 12, 5.0, -.8)
    for x, y, r, h in ((-34, 95, 20, 7.5), (-10, 105, 26, 9.5), (40, 98, 24, 8)): bola(1, (x, y, -1), mat('pulau', '#7fae8f', .95, benjol=.6, frek=1.5, ragam=.4), (r, 8, h), 40, goyang=.15)
    for x, y, z, r in ((-16, 80, 24, 4), (-10, 82, 23, 3), (22, 80, 27, 4), (28, 82, 26, 3)): bola(r, (x, y, z), mat('awan', '#ffffff', 1, pijar=.4), (1.7, 1, .6), 32, goyang=.2)
    langit([(-1, '#d9c9a5'), (0, '#eaf5fb'), (.3, '#9fd0f4'), (1, '#4f9ae2')], .8); matahari((.45, .6, -.8), 3.2, '#fff0d2', 1.5); kamera((-3.4, -13.1, 2.7), (-.12, 0, 2.5), 36); return dict(terang=.1)
def m11f_lapangan():
    """Lapangan voli dari samping untuk alat, 360 x 204: pasirnya di y = 178, net di x = 182 setinggi 2,43 m (1 m = 26)."""
    H = 204; f = lambda P, w, k: jala('latar', [(x / 10 - 18, 6 - .1 * k, (H / 2 - y) / 10) for x, y in P], [tuple(range(len(P)))], pijar('latar' + w, w, 1), halus=False)
    for i in range(36): f([(0, 5 * i), (360, 5 * i), (360, 5 * i + 5.2), (0, 5 * i + 5.2)], campur('#8fc6f1', '#eef7fc', min(1, i / 28)), 0)
    f([(0, 200), (0, 158), (360, 158), (360, 200)], '#7cc3d8', 2); f([(0, 166), (360, 166), (360, 172), (0, 172)], '#a9dbe6', 3); f([(0, 200)] + [(8 * i, 158 - max(0, 13 * sin(pi * min(1, max(0, (8 * i - 210) / 130)))) - .8 * noise.noise(Vector((i * .7, 2, 1)))) for i in range(46)] + [(360, 200)], '#9ec9b6', 1)
    for x, y, r in ((60, 34, 13), (78, 29, 17), (97, 35, 12), (286, 52, 11), (302, 46, 14), (318, 53, 10)): f([(x + r * 1.3 * cos(a), y + r * .68 * sin(a)) for a in [-2 * pi * i / 32 for i in range(32)]], '#f9fcfe', 4)
    z = _di(0, 178, H)[1]; kubus((36.4, 8, 3), (0, 1, z - 1.5), mat('pasir', '#ecd6a4', .95, benjol=.4, frek=1.6, ragam=.2, gelap='#d9bd86'), .03); x = _di(182, 0, H)[0]; antara((x, -2.0, z), (x, -2.0, z + 2.6 * 2.43 + .25), .2, _cat('#d9534a')); kubus((.7, .7, 1.7), (x, -2.0, z + .85), mat('bantalan', '#2f62d9', .7), .2)
    kubus((.16, .5, 2.6), (x + .02, -2.25, z + 2.6 * 1.93), mat('net samping', '#3a4560', .7, alfa=.85), .03); [kubus((.3, .6, .3), (x + .02, -2.27, z + 2.6 * q), mat('tepi net', '#f7f5ee', .7), .05) for q in (1.43, 2.43)]
    langit([(-1, '#dfe6ee'), (1, '#ffffff')], .8); matahari((.4, .6, -.8), 2.2, '#fff3e0', 4); kamera_datar(36, 0); return dict(terang=.45)

# ---------- pelajaran 11: obat di meja ----------
def _tablet(x, y, z, w='#fbfaf5', rot=(0, 0, 0), r=.2): o = silinder(r, r * .55, (x, y, z), mat('tablet ' + w, w, .5, lapis=.3), r * .16, rot, 40); return o
def _kapsul_obat(x, y, z, putar, a='#d9493a', b='#fbf3df', L=.42, r=.13): d = Vector((cos(putar), sin(putar), 0)) * L / 2; p = Vector((x, y, z)); kapsul(tuple(p - d), tuple(p), r, _cat(a, .25)); kapsul(tuple(p), tuple(p + d), r * .97, _cat(b, .25))
def m11f_obat():
    """Meja samping tempat tidur: botol obat, segelas air, beberapa tablet, dan jam weker pukul delapan."""
    k = kaca_jernih('kaca botol', '#c9792a', .6, .04, 1.4); bubut([(0, 0), (1.0, 0), (1.06, .08), (1.06, 2.05), (.94, 2.3), (.72, 2.42), (.72, 2.62), (.66, 2.62), (.66, 2.4), (.88, 2.24), (1.0, 2.02), (1.0, .1), (0, .1)], k, (-3.3, .6, 0)); random.seed(8)
    for i in range(46): a, r = random.uniform(0, 2 * pi), .78 * sqrt(random.random()); _tablet(-3.3 + r * cos(a), .6 + r * sin(a), .14 + 1.1 * (i / 46) + random.uniform(-.02, .02), rot=(random.uniform(-.7, .7), random.uniform(-.7, .7), 0), r=.19)
    c = mat('tutup botol', '#f7f5ee', .45, lapis=.4); silinder(.84, .56, (-3.3, .6, 2.52), c, .06); [kubus((.05, .05, .44), (-3.3 + .85 * cos(a), .6 + .85 * sin(a), 2.8), c, .015, (0, 0, a)) for a in [2 * pi * i / 40 for i in range(40)]]
    lembar(lambda u, v: (-3.3 + 1.075 * cos(-pi * .98 + pi * .96 * u), .6 + 1.075 * sin(-pi * .98 + pi * .96 * u), .55 + 1.05 * v), 60, 2, mat('label', '#fffdf6', .8)); [lembar(lambda u, v, z=z, a=a, b=b: (-3.3 + 1.083 * cos(-pi * a + pi * (a - b) * u), .6 + 1.083 * sin(-pi * a + pi * (a - b) * u), z + .1 * v), 40, 1, mat('garis label' + w, w, .8)) for z, a, b, w in ((1.36, .9, .1, '#2f9db3'), (1.1, .86, .34, '#9aa6b8'), (.9, .86, .24, '#9aa6b8'), (.7, .86, .42, '#9aa6b8'))]
    g = kaca_jernih('kaca gelas', '#a9cbd8', .7, .02); wadah(.78, 2.5, .06, g, (-.35, 1.15, 0), .16); silinder(.71, 1.72, (-.35, 1.15, .17), cairan('air minum', '#bfe2f0', .34, .02), .02); [_tablet(x, y, .0, rot=(0, 0, 0), r=.24) for x, y in ((-1.25, -1.35), (-.55, -1.75), (.2, -1.3))]; _kapsul_obat(1.15, -1.8, .135, .5); _kapsul_obat(1.75, -1.2, .135, -.4)
    with Kumpul() as q:
        _muka_jam(0, 0, 1.35, 0, (8, 0)); b = mat('bingkai jam', '#2f62d9', .3, lapis=.8); silinder(1.42, .75, (0, .8, 0), b, .12, (pi / 2, 0, 0)); [antara((s * .8, .35, -1.0), (s * 1.15, .35, -1.72), .1, b) for s in (-1, 1)]; [bola(.42, (s * .78, .35, 1.32), mat('lonceng', '#e0b23c', .25, logam=1), (1, 1, .72), rot=(0, s * .5, 0)) for s in (-1, 1)]; antara((0, .35, 1.35), (0, .35, 1.75), .06, b); kubus((.3, .2, .16), (0, .35, 1.78), b, .05)
    induk(q.isi, (3.15, .7, 1.8), (0, 0, -.16)); lembar(lambda u, v: (-14 + 28 * u, 5.4 + .4 * sin(u * 44) + .12 * sin(u * 101), -1 + 12 * v), 360, 3, mat('tirai kamar', '#a9c3d9', .9, sss=.05)); kubus((40, 9, .4), (0, 1.5, -.2), kayu('meja kamar', '#c79a66', '#97693b', .6, 'X', .4, .25), .06)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 9), 1200, 3, '#fff0d8', (0, 0, 1)); lampu((7, -6, 5), 260, 5, '#dbe8ff', (0, 0, 1)); kamera((-.05, -11.2, 4.9), (-.05, .1, 1.3), 42); return dict(terang=.1)

# ---------- cerita di pelajaran 8 ----------
def _cangkang(pos, rot, s=1, putaran=3.2, b=.19, n=300):
    """Cangkang berpilin logaritmik: jari-jarinya selalu dikali bilangan yang sama setiap putaran."""
    f = lambda t: exp(b * t); T = putaran * 2 * pi; m0 = [mat(f'cangkang{i}', w, .35, lapis=.5) for i, w in enumerate(('#f6ead6', '#c9804a'))]
    def titik_(u, v): t = T * u; r = f(t) / f(T); a = 2 * pi * v; R = r * (1 + .0); c = .42 * r; return ((R + c * cos(a)) * cos(t), (R + c * cos(a)) * sin(t), c * 1.05 * sin(a))
    o = lembar(titik_, n, 28, m0[0], sudut=0); o.data.materials.append(m0[1])
    for i, p in enumerate(o.data.polygons): x = i % n; p.material_index = 1 if (x * putaran * 9 / n) % 1 < .34 and (i // n) not in range(18, 25) else 0
    q = induk([o], pos, rot, s); return q
def m11f_museum():
    """Meja peneliti hewan lebih dari seratus tahun lalu: cangkang, bintang laut, stoples spesimen, dan buku."""
    random.seed(3); _cangkang((-1.6, -.4, 1.02), (1.25, 0, .35), 1.15); _cangkang((1.3, -1.7, .30), (.32, 0, 1.0), .74, 2.8); b = mat('bintang laut', '#d9763a', .85, benjol=.6, frek=16)
    P = []; [P.append(((1.05 if i % 2 == 0 else .36) * cos(pi * i / 5 + .4), (1.05 if i % 2 == 0 else .36) * sin(pi * i / 5 + .4))) for i in range(10)]; lempeng(P, .24, b, (-3.5, -1.9, .14), tumpul=.11)
    g = kaca_jernih('kaca stoples', '#a9c4b8', .7, .03)
    for x, y, h, w in ((-4.6, 2.0, 2.7, '#d9c98a'), (3.1, 1.9, 3.1, '#cfd9a0')):
        wadah(.85, h, .06, g, (x, y, 0), .14); silinder(.77, h * .78, (x, y, .15), cairan('pengawet' + w, w, .3, .03), .02); silinder(.95, .26, (x, y, h - .02), kayu('sumbat', '#b98350', '#8a5a30', 1, 'Z'), .06)
        with Kumpul() as q: o = lempeng([(-.55, 0), (-.95, .3), (-.82, 0), (-.95, -.3)], .1, mat('ikan awet', '#b9a878', .7), rot=(pi / 2, 0, 0), tumpul=.02); bola(.5, (0, 0, 0), mat('ikan awet', '#b9a878', .7, ragam=.3), (1.15, .5, .62))
        induk(q.isi, (x, y, h * .45), (0, -1.25, .2), .82)
    for i, (w, u) in enumerate((('#7b3b2e', (2.9, 2.0, .42)), ('#2f5d50', (2.7, 1.9, .5)), ('#8a6a35', (2.5, 1.8, .36)))): z = [0, .42, .92][i]; kubus((u[0], u[1], u[2]), (5.7, .6, z + u[2] / 2), mat('buku tua' + w, w, .7), .04, (0, 0, (.1, -.12, .16)[i])); kubus((u[0] - .1, u[1] + .012, u[2] - .12), (5.7 + .04, .6, z + u[2] / 2), mat('lembar tua', '#e6d6ae', .9), .01, (0, 0, (.1, -.12, .16)[i]))
    # kaca pembesar dan rak belakang
    l = mat('kuningan', '#c99a3e', .3, logam=1); pipa([(4.0 + .78 * cos(a), -2.1 + .78 * sin(a), .12) for a in [2 * pi * i / 30 for i in range(30)]], .08, l, True); silinder(.74, .05, (4.0, -2.1, .1), kaca_jernih('lensa', '#cfe3ea', .7, .0), .02); antara((4.6, -2.65, .12), (5.7, -3.65, .12), .12, kayu('gagang', '#5d3820', '#3d2413', 1), .15)
    r = kayu('rak museum', '#7a4d2b', '#4d2f1a', .8); [kubus((22, 1.6, .22), (0, 5.2, z), r, .03) for z in (.2, 3.5, 6.8)]; [kubus((.22, 1.6, 9), (x, 5.2, 4), r, .03) for x in (-7.4, -2.4, 2.6, 7.6)]; kubus((24, .2, 11), (0, 6.1, 4), mat('dinding museum', '#6d5a48', .95), 0)
    for i in range(26):
        x = -9.5 + .74 * i + random.uniform(-.08, .08); h = random.uniform(1.6, 2.6); w = random.choice(('#7b3b2e', '#2f5d50', '#33466b', '#8a6a35', '#5b3a5e')); kubus((.5, 1.1, h), (x, 5.0, .31 + h / 2), mat('punggung' + w, w, .7), .04) if min(abs(x - q) for q in (-7.4, -2.4, 2.6, 7.6)) > .4 else None
    for x in (-5.6, -4.1, -.6, .9, 4.4, 6.1): h = random.uniform(1.5, 2.3); wadah(.5, h, .05, g, (x, 5.0, 3.61), .1); silinder(.44, h * .7, (x, 5.0, 3.7), cairan('pengawet#d9c98a', '#d9c98a', .4, .03), .02); silinder(.56, .16, (x, 5.0, 3.6 + h), r, .04)
    kubus((26, 9, .4), (0, 0, -.2), kayu('meja museum', '#8f5f36', '#5d3a1e', .6, 'X', .4, .3), .05); langit([(-1, '#6b5540'), (0, '#cdb18a'), (1, '#e8dcc6')], .42); lampu((-7, -6, 9), 1500, 3, '#ffe3b5', (0, 0, 1)); lampu((8, -6, 6), 340, 4, '#e6ecff', (1, 0, 1)); kamera((.3, -11.4, 5.4), (.3, .2, 1.2), 42, 7, (0, -.5, .8)); return dict(terang=.18)
def m11f_ikan_kisi():
    """Kertas berisi dua ikan di atas kisi: kisi kotak biasa, dan kisi yang ditarik melebar ke belakang bersama ikannya."""
    kertas, t, g = mat('kertas tua', '#f3e8cd', .9, ragam=.06, gelap='#e2d2ab'), mat('tinta ikan', '#2b3a63', .8), mat('garis kisi tua', '#b08f5a', .9); z = .075
    A = lambda x, y: (x, y)
    def B(x, y): u = (x + 1.6) / 3.2; k = 1 + .95 * max(0, -x / 1.6 * .5 + .5) ** 1.5; return (1.55 - 2.75 * (1 - u) + .24 * y * y * (1 - u), y * k * .86)
    badan = [(1.6 * cos(a) * .82 + .22, .78 * sin(a) * (1 + .12 * cos(a))) for a in [2 * pi * i / 80 for i in range(80)]]; ekor = [(-1.02, .2), (-1.5, .58), (-1.42, 0), (-1.5, -.58), (-1.02, -.2)]; atas = [(-.15, .76), (-.62, 1.12), (-.72, .62)]; bawah = [(x, -y) for x, y in atas]; insang = [(.92 + .16 * cos(a) * 1.0 - .12, .42 * sin(a)) for a in [pi * .62 + pi * .76 * i / 14 for i in range(15)]]
    for cx, F, cy in ((-2.75, A, .1), (2.55, B, .1)):
        S = 1.22; Q = lambda x, y, F=F, cx=cx: (cx + S * F(x, y)[0], cy + S * F(x, y)[1], z); halus = lambda P, n=8: [((P[i][0] + (P[i + 1][0] - P[i][0]) * j / n), (P[i][1] + (P[i + 1][1] - P[i][1]) * j / n)) for i in range(len(P) - 1) for j in range(n)] + [P[-1]]
        for i in range(9): x = -1.6 + .4 * i; pipa([Q(x, -1.2 + 2.4 * j / 24) for j in range(25)], .011, g, jenis='POLY', sisi=2)
        for i in range(7): y = -1.2 + .4 * i; pipa([Q(-1.6 + 3.2 * j / 32, y) for j in range(33)], .011, g, jenis='POLY', sisi=2)
        for P, s in ((badan + badan[:1], False), (halus(ekor), False), (halus(atas), False), (halus(bawah), False), (insang, False)): pipa([Q(*p) for p in P], .03, t, jenis='POLY', sisi=3)
        silinder(.075, .02, (Q(1.12, .2)[0], Q(1.12, .2)[1], z - .01), t, .004)
    with Kumpul() as q: kubus((11.8, 6.0, .06), (0, .1, .035), kertas, .01)
    m = _cat('#d9493a', .6); p = Vector((6.0, -2.9, .28)); d = Vector((-2.5, .5, .0)); antara(tuple(p), tuple(p + d * .82), .12, m, seg=6); antara(tuple(p + d * .82), tuple(p + d), .12, kayu('serut', '#e2b885', '#c9955d', 1), .03, 6, 0)
    # jangka dan penggaris kayu
    kubus((5.4, .52, .08), (-3.2, -3.35, .11), kayu('penggaris kayu', '#d9a566', '#b07b42', 1), .02, (0, 0, .05)); [kubus((.018, .2 if i % 5 else .32, .01), (-5.75 + .2 * i, -3.26 + (i - 13) * .01 - (.0 if i % 5 else .05), .155), t, 0, (0, 0, .05)) for i in range(27)]
    _meja_studio('#a8754a', '#7a5030'); kamera((0, -8.6, 10.4), (0, -.32, 0), 38); return dict(terang=.12)
def _pipit(x, y, z, putar, w, perut, paruh, s=1):
    """Burung pipit; paruh = (panjang, tebal)."""
    with Kumpul() as g:
        _unggas(w, perut, ((-.55, 0, 1.15), (.35, 0, 1.4), .52, .5), ((.45, 0, 1.85), (.62, 0, 2.08), .4, .38), .03); L, T = paruh; m = mat('paruh pipit', '#4a4650', .4, lapis=.4); bubut([(T, 0), (T * .94, L * .2), (T * .72, L * .5), (T * .38, L * .8), (.012, L)], m, (.92, 0, 2.06), rot=(0, pi / 2 + .12, 0)); antara((.95, -T * .72, 2.05), (.92 + L * .82, -T * .2, 2.06 - L * .1), .012, mat('celah paruh', '#26232b', .6), .006)
        for i in range(3): bola(1, (-1.35, (i - 1) * .1, .95), mat('ekor pipit' + w, campur(w, '#000000', .3), .7), (.62, .07, .14), 20, (0, -.32, (i - 1) * .1))
        for t in (-1, 1): _sayap((-.25, t * .46, 1.28), (.72, .1, .34), campur(w, '#000000', .22), (0, .28, 0)); _mata((.84, t * .27, 2.2), .062); _kaki_burung(.0, t * .16, .72, '#5b4a42', .045, .2)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def m11f_paruh():
    """Dua burung pipit di dahan: paruh yang pendek tebal dan paruh yang panjang ramping."""
    k = mat('dahan', '#7d5a3e', .95, benjol=.8, frek=6, ragam=.4); pipa([(-7, .1, -.35), (-3.4, 0, .0), (0, .05, -.12), (3.2, 0, .02), (7.4, .1, .3)], .24, k); pipa([(1.0, .05, -.1), (2.6, .5, .9), (3.6, .8, 2.2)], .1, k, ujung=lambda q: 1.2 - .6 * q); pipa([(-4.6, 0, -.1), (-5.6, .6, 1.2), (-5.9, .9, 2.6)], .09, k, ujung=lambda q: 1.2 - .6 * q); d = mat('daun dahan', '#5f9f4a', .7, ragam=.4, sss=.08); random.seed(6)
    for x, y, z in [(3.6, .8, 2.2), (3.2, .7, 1.6), (2.7, .5, 1.0), (-5.9, .9, 2.6), (-5.7, .7, 1.7), (-5.2, .4, .8), (5.8, .1, .25), (6.6, .1, .3), (3.9, .9, 2.5), (-6.1, .9, 2.9)]:
        for _ in range(3): a = random.uniform(0, 6.28); bola(1, (x + .3 * cos(a), y + random.uniform(-.1, .2), z + .25 * sin(a)), d, (.34, .05, .16), 20, (random.uniform(-.4, .4), a, random.uniform(-.5, .5)))
    _pipit(-2.5, 0, .10, -.12, '#6e5a48', '#d9c7a6', (.62, .3), 1.12); _pipit(1.75, 0, .08, pi + .12 + pi, '#4f4a52', '#c9c2b8', (1.12, .16), 1.12)
    langit([(-1, '#a9c79a'), (0, '#dbeec9'), (.4, '#bfe0f0'), (1, '#8fc3ea')], .85); matahari((.55, .6, -.65), 3.0, '#fff0d2', 2.5); lampu((0, -9, 4), 200, 5, '#ffffff', (0, 0, 1)); m = mat('belakang', '#8fbf72', .95, ragam=.6, gelap='#5f9355', frek=.6); [bola(random.uniform(2, 3.6), (-14 + 3.4 * i, 15 + random.uniform(-1, 2), random.uniform(-3, 1)), m, seg=24, goyang=.2) for i in range(9)]
    kamera((-.1, -11.6, 1.9), (-.1, 0, 1.3), 42, 2.2, (-.1, -.3, 1.6)); return dict(terang=.1)
