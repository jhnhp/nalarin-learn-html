"""Matematika Kelas 10 bab 5, Persamaan dan Fungsi Kuadrat. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import _selesai, _di, cakram, kapsul, orang
from adegan_kesebangunan import _meja, lempeng, lingkar

def _siang(posisi=(.55, .5, -.75), kuat=3.2, langit_=.7): langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], langit_); matahari(posisi, kuat, '#ffe9c4', 2)
def _dalam(): langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55)
def _padang(w='#8dbb66', g='#6fa04f', z=-.1): kubus((160, 160, .2), (0, 40, z), mat('padang', w, .95, ragam=.35, gelap=g, frek=1), 0)

# ---------- pelajaran 1: kolam ----------
def _koi(x, y, z, putar, s=1, belang='#e8622c'):
    """Ikan koi dilihat dari atas, panjangnya kira-kira 1 satuan."""
    with Kumpul() as g:
        w, b = mat('koi putih', '#fbf5ea', .35, lapis=.6), mat('koi' + belang, belang, .35, lapis=.6); bola(.24, (0, 0, 0), w, (1.75, .6, .5)); bola(.17, (.17, .02, .05), b, (1.1, .72, .55)); bola(.15, (-.2, -.02, .05), b, (.95, .6, .5))
        jala('ekor', [(-.36, 0, .02), (-.66, .16, .02), (-.56, 0, .02), (-.66, -.16, .02)], [(0, 1, 2), (0, 2, 3)], w, halus=False); [jala('sirip', [(.14, .1 * t, 0), (.02, .3 * t, 0), (-.06, .11 * t, 0)], [(0, 1, 2)], w, halus=False) for t in (1, -1)]
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def _teratai(x, y, z, r, putar=0, bunga=False):
    with Kumpul() as g:
        silinder(r, .03, (0, 0, 0), mat('daun teratai', '#5fa05a', .55, lapis=.3, ragam=.3, frek=4), .01, a0=.18, a1=2 * pi - .18)
        if bunga:
            for k, (n, q, t) in enumerate(((8, .34, .5), (6, .24, .95))):
                for i in range(n): a = 2 * pi * i / n + k * .3; bola(r * .34, (r * q * cos(a), r * q * sin(a), .06 + r * .16 * t), mat('kelopak', '#f59ab5' if k else '#f7bccd', .5, sss=.2), (.42, .2, 1), 20, rot=(0, .95 - .5 * t * k, a))
            bola(r * .12, (0, 0, .06 + r * .16), mat('putik', '#f3c545', .6))
    return induk(g.isi, (x, y, z), (0, 0, putar))
def _air_kolam(x0, x1, y0, y1, dalam=.75):
    kubus((x1 - x0, y1 - y0, .1), ((x0 + x1) / 2, (y0 + y1) / 2, -dalam), mat('dasar kolam', '#4fb0c6', .9, ragam=.45, gelap='#2f8ba6', frek=2.4), 0)
    lembar(lambda u, v: (x0 + (x1 - x0) * u, y0 + (y1 - y0) * v, .012 * noise.noise(Vector((u * (x1 - x0) * 1.6, v * (y1 - y0) * 1.6, 0)))), 160, 160, mat('permukaan', '#8fd3e6', .03, lapis=1, alfa=.24))
IKAN = ((-1.9, -.7, .5, '#e8622c'), (.4, .9, 2.4, '#f0a02e'), (2.3, -.5, -.5, '#e8622c'), (-.4, -1.2, 3.4, '#d9493a'), (1.5, .35, 1.2, '#f0a02e'))
def m10k_kolam():
    """Kolam persegi panjang di taman, dengan ikan koi dan teratai."""
    L, W = 7, 4; tepi = [mat(f'batu {i}', w, .85, benjol=.4, frek=9, ragam=.3) for i, w in enumerate(('#d9d2c4', '#c9c0b0', '#e2dccf'))]; _air_kolam(-L / 2, L / 2, -W / 2, W / 2)
    for t in (1, -1):
        for i in range(12): kubus((.68, .62, .3), (-L / 2 - .3 + .69 * i, t * (W / 2 + .3), -.02), random.choice(tepi), .06, (0, 0, random.uniform(-.03, .03)))
        for i in range(6): kubus((.62, .68, .3), (t * (L / 2 + .3), -W / 2 + .3 + .68 * i, -.02), random.choice(tepi), .06, (0, 0, random.uniform(-.03, .03)))
        kubus((L, .1, .9), (0, t * W / 2, -.42), tepi[1], 0); kubus((.1, W, .9), (t * L / 2, 0, -.42), tepi[1], 0)
    for x, y, a, w in IKAN: _koi(x, y, -.2, a, 1.15, w)
    for x, y, r, a, b in ((-2.6, 1.0, .5, .4, True), (-1.75, 1.35, .36, 2, False), (2.4, 1.2, .46, 4, False), (2.95, .75, .3, 1, False), (-2.9, -1.3, .34, 5, False)): _teratai(x, y, .02, r, a, b)
    P = [(-80, -30), (80, -30), (80, 120), (-80, 120)]; q = lambda a, b: [(-a, -b), (-a, b), (a, b), (a, -b)]; lempeng(P, .2, mat('padang', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), (0, 0, -.1), lubang=(q(L / 2 + .3, W / 2 + .3),), tumpul=.01)
    h = mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38')
    for x0, x1, y0, y1, n in ((-9, 9, -7.5, -2.7, 9000), (-12, -4.3, -2.7, 4, 5000), (4.3, 12, -2.7, 4, 5000), (-14, 14, 2.7, 9, 6000)): rumput(x0, x1, y0, y1, n, h, (.10, .26), lebar=.018)
    for x, y, s in ((-7.6, 7.6, 1.25), (7.2, 8.4, 1.4), (-1.5, 12, 1.5), (13, 13, 1.7), (-14, 14, 1.8)): pohon(x, y, 0, s)
    for x, y, t in ((-22, 28, 8), (-10, 30, 7), (3, 27, 7), (16, 30, 8), (27, 29, 9)): cemara(x, y, 0, t)
    _siang(); kamera((-3.4, -9.6, 6.4), (.2, .5, .1), 40); return dict(terang=.1)
def m10k_air():
    """Permukaan kolam dari atas, 10 x 7 meter; alatnya memotong bagian yang diperlukan dari pojok kiri atas."""
    _air_kolam(-5.2, 5.2, -3.7, 3.7)
    for x, y, a, w in ((-4.0, 2.2, .5, '#e8622c'), (-2.0, .9, 2.6, '#f0a02e'), (.6, 2.3, -.4, '#d9493a'), (2.9, .6, 1.2, '#e8622c'), (-3.6, -1.6, 3.5, '#f0a02e'), (.2, -1.0, .8, '#e8622c'), (3.6, -2.3, 2.2, '#f0a02e')): _koi(x, y, -.2, a, 1.1, w)
    for x, y, r, a, b in ((-3.1, 2.75, .45, 1, True), (-.9, 1.9, .34, 3, False), (1.9, 2.6, .42, 5, False), (4.3, 1.9, .4, 2, True), (-4.4, -.3, .32, 4, False), (-1.6, -2.4, .5, 1, True), (2.0, -1.6, .36, 3, False), (4.4, -.9, .3, 5, False)): _teratai(x, y, .02, r, a, b)
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .8); matahari((.45, -.5, -1), 3, '#fff0da', 4); kamera_datar(10, 90); return dict(terang=.1)

# ---------- pelajaran 2 dan 3: ubin aljabar ----------
WARNA_UBIN = {'kuadrat': '#2f62d9', 'x': '#f0a02e', 'satu': '#37a06b'}
def _ubin(jenis, u, pos, rot=0, tinggi=.34):
    return kubus((*u, tinggi), (pos[0], pos[1], pos[2] + tinggi / 2), mat('ubin ' + jenis, WARNA_UBIN[jenis], .32, lapis=.7), .07, (0, 0, rot), 5)
def m10k_ubin():
    """Lembar ubin untuk alat, 128 x 100: x² (64 x 64) di (4, 4), x tegak (16 x 64) di (76, 4), satuan (16 x 16) di (100, 4), x datar (64 x 16) di (4, 76)."""
    for j, x, y, w, h in (('kuadrat', 4, 4, 64, 64), ('x', 76, 4, 16, 64), ('satu', 100, 4, 16, 16), ('x', 4, 76, 64, 16)): _ubin(j, (w / 10 - .08, h / 10 - .08), ((x + w / 2) / 10 - 6.4, 5 - (y + h / 2) / 10, 0))
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .45); matahari((.35, -.4, -1), 3.1, '#fff3e0', 9); kamera_datar(12.8, 90); return dict(tembus=True)
def _susunan(p, q, X=3.2, U=.8, geser=.05, kosong=()):
    """Persegi panjang (x + p)(x + q) dari ubin, pojok kiri bawahnya di (0, 0)."""
    _ubin('kuadrat', (X, X), (X / 2, X / 2, 0)); s = U + geser
    for i in range(p): _ubin('x', (U, X), (X + geser + U / 2 + s * i, X / 2, 0))
    for j in range(q): _ubin('x', (X, U), (X / 2, X + geser + U / 2 + s * j, 0))
    for i in range(p):
        for j in range(q):
            if (i, j) not in kosong: _ubin('satu', (U, U), (X + geser + U / 2 + s * i, X + geser + U / 2 + s * j, 0))
def _meja_studio(a='#e3bd8c', b='#c79a64'):
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', a, b, .5, 'X', .4, .25), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 10), 1100, 3.5, '#fff0d8', (0, 1, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0))
def m10k_ubin_meja():
    """Ubin aljabar di meja: satu susunan jadi, dan sisanya masih berserakan."""
    with Kumpul() as g: _susunan(3, 2)
    induk(g.isi, (-3.6, -1.4, 0), (0, 0, .10)); random.seed(4)
    for x, y, r in ((3.7, -.6, .5), (4.6, 1.2, -.3), (5.6, 3.2, .9)): _ubin('x', (.8, 3.2), (x, y, 0), r)
    for x, y in ((2.9, 3.6), (6.4, -.6), (2.3, 4.7), (5.9, -1.9), (3.6, 5.2)): _ubin('satu', (.8, .8), (x, y, 0), random.uniform(-.8, .8))
    _ubin('kuadrat', (3.2, 3.2), (-6.6, 4.8, 0), .35); _meja_studio(); kamera((.6, -10.5, 9.4), (.5, 1.5, 0), 42, 5.6, (0, .5, 0)); return dict(terang=.1)
def m10k_pojok():
    """Persegi yang kurang satu pojok, dan ubin satuan yang siap mengisinya."""
    with Kumpul() as g: _susunan(3, 3, kosong=[(i, j) for i in range(3) for j in range(3)])
    induk(g.isi, (-3.2, -1.7, 0), (0, 0, .06)); random.seed(8)
    for i in range(3):
        for j in range(3): _ubin('satu', (.8, .8), (3.55 + .95 * i + random.uniform(-.1, .1), -1.2 + .95 * j + random.uniform(-.1, .1), 0), random.uniform(-.25, .25))
    lempeng([(0, 0), (2.5, 0), (2.5, 2.5), (0, 2.5)], .03, mat('alas pojok', '#f6ecd9', .9), (.22, 1.70, .02), (0, 0, .06), tumpul=.01)
    _meja_studio('#d8b48a', '#b98d5c'); kamera((1.2, -10.2, 9.4), (1.1, .7, 0), 40, 5.6, (0, .5, 0)); return dict(terang=.1)

# ---------- pelajaran 4: buku catatan dan kalkulator ----------
def _pensil(p, q, w='#f0b429', r=.11):
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); antara(p + d * .32, q - d * .62, r, mat('pensil' + w, w, .4, lapis=.6), seg=6); antara(q - d * .62, q - d * .14, r, kayu('serut', '#e2b885', '#c9955d', 1, 'X'), r * .3, seg=6, tumpul=0); antara(q - d * .16, q, r * .32, mat('grafit', '#30343f', .5), .005, tumpul=0); antara(p + d * .12, p + d * .34, r * 1.05, mat('cincin', '#c9ced8', .25, logam=1)); antara(p, p + d * .14, r, mat('penghapus', '#e88f95', .7), tumpul=.03)
def _kalkulator(pos, putar):
    with Kumpul() as g:
        kubus((2.3, 3.7, .34), (0, 0, .17), mat('badan kalkulator', '#39435a', .45, lapis=.4), .14, seg=5); kubus((1.9, .82, .04), (0, 1.2, .35), mat('layar kalkulator', '#c6d8c3', .25, lapis=.8), .03); teks('2,618', .5, (.82, 1.2, .375), mat('angka', '#26332b', .8), (0, 0, 0), .001, 'RIGHT')
        for j in range(5):
            for i in range(4): w = '#e07a2a' if i == 3 else '#f1efe8' if j else '#9fb0c9'; kubus((.4, .36, .14), (-.72 + .48 * i, .42 - .5 * j, .37), mat('tuts' + w, w, .5), .05)
    return induk(g.isi, pos, (0, 0, putar))
def m10k_catatan():
    """Buku catatan berisi satu persamaan, kalkulator, dan pensil."""
    kertas, garis, tinta = mat('kertas', '#fffdf5', .9), mat('garis', '#bcd0ea', .9), mat('tinta', '#24407c', .8)
    with Kumpul() as g:
        for t in (-1, 1):
            lembar(lambda u, v, t=t: (t * 3.6 * u, (v - .5) * 5, .10 + .16 * sin(pi * min(1, u * 1.15)) * (1 - u * .55)), 40, 2, kertas); [lembar(lambda u, v, t=t, k=k: (t * (.35 + 2.95 * u), -2.0 + .42 * k + .012 * v, .112 + .16 * sin(pi * min(1, (.35 + 2.95 * u) / 3.6 * 1.15)) * (1 - (.35 + 2.95 * u) / 3.6 * .55)), 40, 1, garis) for k in range(10)]
        kubus((7.5, 5.2, .1), (0, 0, .05), mat('sampul buku', '#2f62d9', .5), .04); teks('x² + 3x − 5 = 0', .56, (-1.86, .95, .285), tinta, (0, 0, 0), .001, huruf='C:/Windows/Fonts/segoepr.ttf'); teks('x = ?', .64, (-2.1, -.35, .285), mat('merah', '#c8432b', .8), (0, 0, 0), .001, huruf='C:/Windows/Fonts/segoepr.ttf')
    induk(g.isi, (-1.1, .2, 0), (0, 0, .08)); _kalkulator((4.3, .5, 0), -.16); _pensil((1.2, -2.7, .42), (-1.1, -1.3, .32)); wadah(.62, 1.5, .06, mat('gelas', '#e8733f', .35, lapis=.6), (-6.3, 2.9, 0)); [_pensil((-6.3 + .1 * k, 2.9 - .1 * k, .2), (-6.3 + .32 * k, 3.0 + .1 * k, 2.6 + .1 * k), w) for k, w in ((-1, '#2f62d9'), (0, '#37a06b'), (1, '#f0b429'))]
    _meja_studio(); kamera((.5, -9.6, 7.9), (.75, .2, .2), 40, 6, (-1, .2, 0)); return dict(terang=.12)

# ---------- pelajaran 5: air mancur ----------
def _semburan(fn, n, m, r=.05, titik=50, tetes=26, y=0, benih=1):
    """Semburan air mengikuti fn(q) -> (x, y, z): pancaran yang menipis, lalu makin jauh makin pecah menjadi butiran."""
    random.seed(benih); P = [fn(i / titik) for i in range(titik + 1)]; pipa(P, r, m, jenis='POLY', ujung=lambda q: max(.12, 1 - .85 * q))
    for _ in range(tetes): q = random.random() ** .8; p = Vector(fn(q)); s = r * random.uniform(.25, .75) * (.55 + .8 * q); bola(s, tuple(p + Vector([random.gauss(0, r * (.35 + 1.7 * q)) for _ in range(3)])), m, (1, 1, random.uniform(1, 1.6)), 10)
def _bahan_air(w='#eaf8fe'): return mat('air mancur', w, .12, lapis=1, pijar=.22)
def _baskom(r, h, pos=(0, 0, 0), w='#d9d2c4'): return bubut([(0, 0), (r, 0), (r + .12, h * .5), (r + .16, h), (r, h + .04), (r - .22, h), (r - .26, h * .55), (0, h * .5)], mat('batu kolam' + w, w, .8, benjol=.3, frek=8, ragam=.25), pos, sudut=50)
def m10k_mancur():
    """Air mancur di taman: semburan dari tepi kolam menuju ke tengah."""
    _baskom(4.2, .62); silinder(3.98, .02, (0, 0, .5), mat('air kolam', '#3c97b4', .06, lapis=1, benjol=.5, frek=5, jarak=.05), 0); a = _bahan_air(); bubut([(0, .3), (.5, .3), (.34, .7), (.24, 1.5), (.3, 1.8), (.95, 2.05), (1.0, 2.15), (.8, 2.16), (0, 2.0)], mat('tiang', '#e2dccf', .75, benjol=.25, frek=8), sudut=50)
    for k in range(10):
        t = 2 * pi * k / 10 + .2; _semburan(lambda q, t=t: ((3.6 - 2.9 * q) * cos(t), (3.6 - 2.9 * q) * sin(t), .55 + 6.4 * q - 5.0 * q * q), 40, a, .045, tetes=150, benih=k)
    [_semburan(lambda q, t=t: ((.05 + 1.5 * q) * cos(t), (.05 + 1.5 * q) * sin(t), 2.1 + 3.2 * q - 4.7 * q * q), 30, a, .035, tetes=80, benih=20 + k) for k, t in enumerate([2 * pi * i / 8 for i in range(8)])]
    _padang(z=-.12); silinder(6.6, .06, (0, 0, -.02), mat('jalan taman', '#e6d5b4', .9, benjol=.25, frek=14, ragam=.2), .01);
    for x, y, s in ((-9, 8, 1.6), (9.6, 9, 1.8), (-15, 14, 2), (16, 16, 2.1), (2, 17, 1.9)): pohon(x, y, 0, s)
    for x, y, t in ((-24, 32, 9), (-12, 34, 8), (6, 33, 8), (19, 31, 9), (30, 34, 10)): cemara(x, y, 0, t)
    _siang((.6, .35, -.6), 3.4); kamera((-1.2, -13.4, 4.0), (0, 0, 1.75), 42); return dict(terang=.12)
def m10k_semburan():
    """Satu semburan dari samping, 360 x 206. Lubangnya di (44, 176); x satu meter = 34 satuan, puncaknya di (180, 67,2)."""
    H = 206; T = lambda x, y: (_di(44 + 34 * x, 176 - 34 * y, H)[0], 0, _di(0, 176 - 34 * y, H)[1]); a = _bahan_air('#6fc3ec'); _semburan(lambda q: T(8 * q, 1.6 * 8 * q - .2 * (8 * q) ** 2), 60, a, .17, 80, 420)
    z = _di(0, 176, H)[1]; b = mat('batu kolam', '#d3cbbb', .8, benjol=.3, frek=4, ragam=.25)
    for x in (44, 316): c = _di(x, 0, H)[0]; bubut([(0, 0), (2.2, 0), (2.7, .5), (2.8, 1.2), (2.4, 1.25), (2.2, .7), (0, .6)], b, (c, 0, z - 1.1), sudut=50); silinder(2.3, .05, (c, 0, z - .28), mat('air kolam', '#3c97b4', .08, lapis=1), 0)
    antara((_di(44, 0, H)[0], 0, z - .5), T(0, .0), .26, mat('pipa', '#7f8797', .3, logam=1)); kubus((35.6, 6, .5), (0, .6, z - 1.32), mat('rumput', '#7fb458', .9, ragam=.4), .12); return _selesai(36, 6)

# ---------- pelajaran 6: topi sulap ----------
def _kartu(isi, pos, rot, w='#2f62d9', u=(1.5, 2.1)):
    with Kumpul() as g: kubus((u[0], .05, u[1]), (0, 0, 0), mat('kartu', '#fffdf7', .5, lapis=.3), .02); kubus((u[0] - .2, .052, u[1] - .2), (0, 0, 0), mat('tepi' + w, campur(w, '#ffffff', .75), .6), .02); kubus((u[0] - .26, .054, u[1] - .26), (0, 0, 0), mat('kartu', '#fffdf7', .5), .02); teks(isi, 1.05, (0, -.03, -.02), mat('angka' + w, w, .6), tebal=.004)
    return induk(g.isi, pos, rot)
def m10k_topi():
    """Dua kartu angka muncul dari topi pesulap."""
    h, p = mat('topi', '#20232e', .55, benjol=.1, frek=40), mat('pita', '#c8372d', .5); bubut([(0, 0), (1.45, 0), (1.55, 2.3), (1.6, 2.36), (2.5, 2.42), (2.62, 2.52), (2.5, 2.6), (1.6, 2.52), (1.42, 2.46), (1.34, .12), (0, .1)], h, (0, 0, 0)); bubut([(1.49, 1.55), (1.56, 1.55), (1.58, 2.16), (1.51, 2.16)], p, (0, 0, 0))
    _kartu('−3', (-.62, 0, 3.15), (0, -.22, .05), '#d9493a'); _kartu('5', (.75, .15, 3.3), (0, .2, -.06), '#2f62d9'); antara((2.1, -2.6, .13), (4.6, -1.5, .13), .11, h); antara((4.35, -1.61, .13), (4.7, -1.456, .13), .115, mat('ujung tongkat', '#f4f1ea', .4)); antara((2.0, -2.644, .13), (2.35, -2.49, .13), .115, mat('ujung tongkat', '#f4f1ea', .4))
    random.seed(3); e = [mat('kertas' + w, w, .6, pijar=.1) for w in ('#f3c545', '#37a06b', '#2f8fe0', '#e8733f')]
    for _ in range(46): a, r = random.uniform(0, 2 * pi), random.uniform(1, 5.4); kubus((.13, .13, .012), (r * cos(a), r * .5 * sin(a) + .4, random.choice((.02, random.uniform(2.8, 6.2)))), random.choice(e), 0, [random.uniform(0, 3) for _ in range(3)])
    m = mat('tirai', '#5b2f86', .85, sss=.05); lembar(lambda u, v: ((u - .5) * 34, 5.4 + .55 * sin(u * 95) + .2 * sin(u * 41), -1 + v * 15), 420, 4, m); kubus((40, 24, .3), (0, 0, -.15), mat('alas meja', '#a93434', .8, benjol=.15, frek=30), .05)
    langit([(-1, '#6b4a5a'), (0, '#c9a9d9'), (1, '#e6e0ff')], .35); lampu((-5, -7, 9), 1500, 2.5, '#fff0d8', (0, 0, 2.4)); lampu((6, -5, 5), 260, 4, '#cfd8ff', (0, 0, 2)); kamera((.9, -13.5, 4.8), (.75, 0, 2.5), 48); return dict(terang=.1)

# ---------- pelajaran 7: bingkai foto ----------
def _pemandangan(x0, x1, z0, z1, y):
    """Foto gunung dan danau: lapisan datar yang sedikit bertumpuk di bidang tegak."""
    W, H = x1 - x0, z1 - z0; bid = lambda P, w, k: jala('foto', [(x0 + p * W, y - .004 * k, z0 + q * H) for p, q in P], [tuple(range(len(P)))], mat('foto' + w, w, 1, pijar=.35), halus=False)
    for i in range(10): bid([(0, .38 + .062 * i), (1, .38 + .062 * i), (1, .442 + .062 * i), (0, .442 + .062 * i)], campur('#fde2b8', '#6fb1ea', i / 9), 1)
    bid([(.72 + .055 * cos(a), .82 + .082 * sin(a)) for a in [2 * pi * i / 40 for i in range(40)]], '#fff3c4', 2)
    puncak = lambda D, w, k: bid([(0, .3)] + D + [(1, .3)], w, k); puncak([(0, .52), (.12, .66), (.2, .58), (.34, .82), (.46, .62), (.55, .7), (.7, .52), (.84, .64), (1, .5)], '#8aa5c4', 3); bid([(.29, .735), (.34, .82), (.39, .737), (.365, .752), (.345, .728), (.32, .755)], '#ffffff', 4); puncak([(0, .44), (.18, .5), (.36, .42), (.6, .5), (.8, .42), (1, .5)], '#5f8f6a', 5)
    bid([(0, 0), (1, 0), (1, .37), (0, .37)], '#5aa3c9', 6); [bid([(a, b), (a + l, b), (a + l, b + .012), (a, b + .012)], '#a9d8ea', 7) for a, b, l in ((.1, .28, .2), (.45, .31, .16), (.7, .24, .2), (.25, .17, .22), (.6, .13, .26), (.08, .09, .18))]
    puncak_ = [(.0, 0), (.0, .16), (.1, .12), (.22, .13), (.3, .06), (.34, 0)]; bid(puncak_, '#3f7a4a', 8)
def m10k_foto():
    """Foto saja, 18 x 12, untuk dibingkai di alat."""
    _pemandangan(-9, 9, -6, 6, 0); langit([(-1, '#ffffff'), (1, '#ffffff')], 1); kamera_datar(18, 0); return dict(terang=.55)
def m10k_kayu():
    """Papan kayu dari atas, dipakai sebagai bahan bingkai di alat."""
    kubus((26, 20, .4), (0, 0, -.2), kayu('bingkai', '#b9773f', '#7d4a26', .55, 'X', .4, .4), 0); langit([(-1, '#c9b8a5'), (1, '#ffffff')], .8); matahari((.4, -.4, -1), 2, '#fff0da', 5); kamera_datar(24, 90); return dict(terang=.25)
def m10k_bingkai():
    """Foto berbingkai kayu di dinding ruang tamu."""
    k = kayu('bingkai', '#b9773f', '#7d4a26', 1, 'X', .4, .4); kt = kayu('bingkai tegak', '#b9773f', '#7d4a26', 1, 'Z', .4, .4); z = 4.1; _pemandangan(-2.25, 2.25, z - 1.5, z + 1.5, 1.86); b = .62
    for t in (1, -1): kubus((4.5 + 2 * b, .22, b), (0, 1.85, z + t * (1.5 + b / 2)), k, .06); kubus((b, .22, 3), (t * (2.25 + b / 2), 1.85, z), kt, .06)
    kubus((40, .2, 20), (0, 2.1, 6), mat('dinding', '#dfe7ea', .95, benjol=.1, frek=30), 0); kubus((9.4, 1.7, .22), (0, 1.0, 1.35), kayu('bufet', '#c98d52', '#965f33', .8, 'X', .4, .3), .05); kubus((9, 1.6, 2.4), (0, 1.0, .05), mat('laci', '#f4efe6', .6), .05)
    for t in (-1.5, -.5, .5, 1.5): kubus((2.1, .06, 1.7), (t * 2.22, .18, .25), mat('pintu', '#ebe3d5', .6), .04); bola(.07, (t * 2.22, .12, .8), mat('gagang', '#c79a4b', .25, logam=1))
    bubut([(0, 0), (.42, 0), (.55, .3), (.42, .85), (.26, 1.05), (.3, 1.15), (.2, 1.12), (0, .2)], mat('vas', '#2f8f8a', .3, lapis=.8), (-3.5, .9, 1.46)); d = mat('daun vas', '#4f9a55', .6, ragam=.3)
    for i in range(11): a = 2.4 * i; q = i / 10; p = Vector((-3.5, .9, 2.55)); u = p + Vector((.75 * cos(a) * (.5 + q * .5), .45 * sin(a), 1.1 + .5 * (1 - q))); pipa([tuple(p), tuple(p.lerp(u, .5) + Vector((0, 0, .15))), tuple(u)], .02, d); bola(.23, tuple(u), d, (.45, .12, 1.25), 20, rot=(0, .8 * cos(a), a))
    for i, (w, l, t) in enumerate((('#d9694a', 1.7, .24), ('#2f6f8f', 1.55, .2), ('#e3b24a', 1.6, .26))): y = 1.47 + (0, .24, .44)[i]; kubus((l, 1.1, t - .02), (3.3 + .06 * i, .95, y + t / 2), mat('buku' + w, w, .5), .03)
    silinder(.32, .5, (3.3, .9, 2.17), mat('lilin', '#f7efe0', .6, sss=.3), .04); _dalam(); lampu((-6, -6, 9), 1300, 2.5, '#ffe9c9', (0, 1.5, 3.5)); lampu((6, -7, 5), 260, 4, '#dbe8ff', (0, 1.5, 3)); kamera((-1.1, -11.5, 3.9), (0, 1.8, 3.35), 40); return dict(terang=.1)

# ---------- pelajaran 8: bola basket ----------
def _bola_basket(r, pos, putar=(0, 0, 0)):
    with Kumpul() as g:
        bola(r, (0, 0, 0), mat('kulit basket', '#d9702c', .6, benjol=.35, frek=60, jarak=.01)); s = mat('alur', '#2b2320', .7); L = lambda f: pipa([f(2 * pi * i / 64) for i in range(64)], r * .028, s, True, 'POLY')
        L(lambda a: (r * cos(a), r * sin(a), 0)); L(lambda a: (0, r * cos(a), r * sin(a))); [L(lambda a, t=t: (t * r * (.42 + .26 * cos(2 * a)), r * cos(a) * .93, r * sin(a) * .93)) for t in (1, -1)]
    for o in g.isi[2:]:
        if o.type == 'CURVE':
            for q in o.data.splines[0].points: v = Vector(q.co[:3]).normalized() * r * 1.002; q.co = (*v, 1)
    return induk(g.isi, pos, putar)
def _ring(x, y, z, arah=-1):
    """Ring basket dengan papan pantul; pusat ringnya di (x, y, z)."""
    m = mat('ring', '#e2552c', .35, lapis=.6); pipa([(x + .46 * cos(a), y + .46 * sin(a), z) for a in [2 * pi * i / 40 for i in range(40)]], .035, m, True); kubus((.42, .12, .06), (x - arah * .66, y, z), m, .01); px = x - arah * .9; kubus((.08, 3.4, 2.1), (px, y, z + .72), mat('papan', '#f4f6fa', .2, lapis=.8), .02)
    g = mat('garis papan', '#d9493a', .5); [kubus((.1, a, b), (px + arah * .004, y + c, z + d), g, 0) for a, b, c, d in ((1.1, .07, 0, .98), (1.1, .07, 0, .12), (.07, .9, -.52, .55), (.07, .9, .52, .55), (3.4, .07, 0, 1.74), (3.4, .07, 0, -.3), (.07, 2.1, -1.67, .72), (.07, 2.1, 1.67, .72))]
    n = mat('jaring', '#f4f4ee', .8)
    for k in range(12):
        for t in (1, -1): pipa([(x + (.46 - .2 * q) * cos(2 * pi * (k + t * q * 1.5) / 12), y + (.46 - .2 * q) * sin(2 * pi * (k + t * q * 1.5) / 12), z - .85 * q) for q in [i / 6 for i in range(7)]], .012, n, jenis='POLY', sisi=2)
    t = mat('tiang', '#3d4658', .4, logam=.5); antara((px - arah * 1.5, y, 0), (px - arah * 1.5, y, z + .9), .13, t); antara((px - arah * 1.5, y, z + .7), (px - arah * .06, y, z + .85), .08, t); antara((px - arah * 1.5, y, z - .3), (px - arah * .06, y, z + .45), .06, t)
def m10k_basket():
    """Satu lemparan bola basket: tujuh kedudukan bola sepanjang parabola menuju ring."""
    kubus((60, 40, .2), (0, 6, -.1), mat('lapangan', '#c8643c', .85, benjol=.12, frek=30, ragam=.12), 0); g = mat('garis lapangan', '#f6f1e6', .8); kubus((60, .09, .02), (0, -2.6, .0), g, 0); kubus((.09, 20, .02), (-2.2, 6, .0), g, 0); pipa([(3.4 + 4.6 * cos(a), 1 + 4.6 * sin(a), .005) for a in [pi / 2 + pi * i / 40 for i in range(41)]], .045, g, jenis='POLY')
    _ring(4.6, .4, 3.05); f = lambda x: 3.05 + (x - 4.6) * (x + 4.4) * -.13
    for x in (-4.0, -2.75, -1.4, 0, 1.4, 2.75, 3.95): _bola_basket(.36, (x, .4, f(x)), (.5, x * .5, .3))
    with Kumpul() as k: orang({'leher': (.05, 1.75), 'siku': [(.62, 2.15), (.5, 2.0)], 'tangan': [(.5, 3.2), (.62, 3.1)], 'lutut': [(.12, -1.15), (-.1, -1.15)], 'kaki': [(-.05, -2.3), (-.12, -2.3)], 'tunduk': .02}, '#2f62d9', '#24407c')
    induk(k.isi, (-4.75, .4, 1.42), (0, 0, 0), .56)
    p = mat('pagar', '#dfe5ec', .7); kubus((60, .3, 1.1), (0, 17, .55), p, .02); [pohon(x, 21 + (x % 5), 0, 1.7) for x in (-21, -13, -5, 4, 12, 20)]; _siang((.35, .75, -.7), 3.2); kamera((.2, -13.6, 3.3), (.35, 1, 2.85), 37); return dict(terang=.1)

# ---------- pelajaran 9: gapura lengkung ----------
def m10k_gapura():
    """Gapura taman berbentuk parabola, kiri dan kanannya sama."""
    f = lambda x: 5.2 - .58 * x * x; X = [-3 + 6 * i / 60 for i in range(61)]; m = mat('gapura', '#f6f1e8', .45, lapis=.4)
    for y in (-.45, .45): pipa([(x, y, max(f(x), 0)) for x in X], .17, m, jenis='POLY')
    for i in range(3, 58, 6): x = X[i]; antara((x, -.45, f(x)), (x, .45, f(x)), .06, m)
    random.seed(2); d, b = mat('rambat', '#4f9a4a', .7, ragam=.5), [mat('bunga' + w, w, .6) for w in ('#f28ab0', '#f7c0d2', '#ffffff')]
    for _ in range(1900):
        x = random.uniform(-3, 3); z = f(x); y = random.choice((-.45, .45)) + random.gauss(0, .13)
        if z < .1 or random.random() > .45 + .55 * abs(x) / 3: continue
        p = (x + random.gauss(0, .13), y, z + random.gauss(0, .13)); bola(.09, p, d, (1.4, .8, .35), 10, rot=[random.uniform(0, 3) for _ in range(3)]); random.random() < .16 and bola(.085, (p[0], p[1] - .12, p[2]), random.choice(b), (1, .7, 1), 10)
    _padang(); lempeng([(-1.6, -14), (1.6, -14), (1.1, 26), (-1.1, 26)], .06, mat('jalan', '#e6d5b4', .9, benjol=.3, frek=16, ragam=.25), (0, 0, .0), tumpul=.01); rumput(-9, -1.7, -7, 6, 7000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.1, .24), lebar=.018); rumput(1.7, 9, -7, 6, 7000, mat('helai2', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.1, .24), lebar=.018)
    for t in (1, -1):
        for y, r in ((-.2, .8), (3.4, .9), (7, 1)): bola(r, (t * 4.6, y, r * .7), mat('perdu', '#5f9f52', .85, benjol=.8, frek=5, jarak=.1, ragam=.6), (1, 1, .85), 32, goyang=.12)
        antara((t * 3.7, -2.2, 0), (t * 3.7, -2.2, 2.3), .06, mat('tiang lampu', '#3a4150', .4, logam=.6)); bola(.24, (t * 3.7, -2.2, 2.5), mat('lampu taman', '#fff2cf', .3, pijar=1.6)); pohon(t * 9, 11, 0, 1.8); pohon(t * 15, 17, 0, 2)
    [cemara(x, 34, 0, 9) for x in (-26, -16, -7, 5, 15, 25)]; _siang((.5, .6, -.7), 3.2); kamera((0, -13.6, 2.5), (0, 0, 2.6), 42); return dict(terang=.1)

# ---------- pelajaran 10: jembatan dan antena ----------
def m10k_jembatan():
    """Jembatan lengkung baja di atas sungai."""
    f = lambda x: 5.4 - .0665 * x * x; b, j = mat('baja', '#c8432b', .4, lapis=.5), mat('aspal', '#4a505c', .9); L = 9
    for y in (-1.7, 1.7):
        pipa([(-L + 2 * L * i / 60, y, f(-L + 2 * L * i / 60) + .3) for i in range(61)], .2, b, jenis='POLY'); kubus((2 * L + 6, .24, .5), (0, y, .3), b, .04)
        for i in range(-7, 8): x = i * 1.15; f(x) > .6 and antara((x, y, .4), (x, y, f(x) + .3), .05, b)
    for i in range(-5, 6, 2): x = i * 1.15; antara((x, -1.7, f(x) + .3), (x, 1.7, f(x) + .3), .08, b)
    kubus((60, 3.1, .25), (0, 0, .35), j, .02); [kubus((1.1, .08, .02), (x, 0, .485), mat('marka', '#f2efe4', .8), 0) for x in range(-28, 29, 2)]
    for x, w, y in ((-3.4, '#2f62d9', -.8), (3.2, '#f0b429', .8)): kubus((1.5, .75, .34), (x, y, .75), mat('mobil' + w, w, .3, lapis=1), .1); kubus((.8, .68, .3), (x, y, 1.02), mat('kaca mobil', '#26334a', .1, lapis=1), .1); [silinder(.17, .12, (x + dx, y + dy + .06, .62), mat('ban', '#22252d', .8), .03, (pi / 2, 0, 0)) for dx in (-.46, .46) for dy in (-.36, .36)]
    for t in (1, -1): kubus((5, 4.6, 5), (t * 11.4, 0, -2.4), mat('pangkal', '#c9c0b0', .85, benjol=.4, frek=4, ragam=.3), .15); lembar(lambda u, v, t=t: (t * (9.6 + 60 * u), -30 + 130 * v, -.2 - 4.6 * max(0, 1 - u * 14) ** 1.5 + 1.2 * u * noise.noise(Vector((u * 9, v * 14, 0)))), 80, 80, mat('tepi sungai', '#86b562', .95, ragam=.4, gelap='#679a49', frek=.8))
    air = lambda x, y: -3.6 + .03 * noise.noise(Vector((x * .9, y * 1.4, 0))); lembar(lambda u, v: (-14 + 28 * u, -40 + 160 * v, air(-14 + 28 * u, -40 + 160 * v)), 200, 200, mat('sungai', '#3d8fb0', .08, lapis=.4))
    for x, y, s in ((-15, 7, 1.7), (-20, 13, 2), (15.5, 8, 1.8), (21, 15, 2.2), (-14.5, 20, 2), (16, 26, 2.2)): pohon(x, y, -.1, s)
    for k, (y, t, w) in enumerate(((90, 11, '#6f9f86'), (110, 19, '#8fb0b4'))): lembar(lambda u, v: ((u - .5) * 260, y + v * 6, -2 + v * (t * (.55 + .5 * noise.noise(Vector((u * 6 + k * 9, k, 0)))))), 200, 4, mat(f'bukit {k}', w, .95))
    _siang((.45, .7, -.6), 3.2); kamera((-3.2, -23, 5.2), (0, 0, 1.6), 38); return dict(terang=.1)
GRID = lambda x, y, H: (_di(180 + 28 * x, 0, H)[0], _di(0, 176 - 28 * y, H)[1])   # petak alat pencocok: 28 satuan SVG, titik asal di (180, 176)
def m10k_lengkung():
    """Jembatan lengkung dari samping untuk alat, 360 x 210; lengkungnya y = -0,25x² + 4."""
    H = 210; P = lambda x, y: (GRID(x, y, H)[0], 0, GRID(x, y, H)[1]); b = mat('baja', '#c8432b', .4, lapis=.5); f = lambda x: 4 - .25 * x * x; pipa([P(-4 + 8 * i / 60, f(-4 + 8 * i / 60)) for i in range(61)], .32, b, jenis='POLY')
    for i in range(-6, 7): x = i * .58; f(x) > .3 and antara(P(x, 0), P(x, f(x)), .09, b)
    z = P(0, 0)[2]; kubus((35.6, 2.4, .5), (0, .3, z - .3), mat('aspal', '#565d6b', .9), .05); kubus((35.6, .3, .75), (0, -.95, z - .25), b, .05); s = mat('pangkal', '#c9c0b0', .85, benjol=.35, frek=2, ragam=.3)
    for t in (1, -1): kubus((6.2, 3, 2.6), (t * 14.6, .3, z - 1.75), s, .15); kubus((1.2, 2, 2.4), (t * 11.2, .3, z - 1.7), s, .1)
    kubus((22, 3, .5), (0, .4, z - 2.75), mat('sungai', '#3d8fb0', .1, lapis=.6, benjol=.4, frek=1.4), .05); return _selesai(36, 5)
def m10k_gantung():
    """Jembatan gantung dari samping, 360 x 210; kabelnya y = 0,2(x - 1)² + 1 di antara menara x = -3,5 dan x = 5,5."""
    H = 210; P = lambda x, y: (GRID(x, y, H)[0], 0, GRID(x, y, H)[1]); f = lambda x: .2 * (x - 1) ** 2 + 1; m, k = mat('menara', '#2f6f8f', .45, lapis=.4), mat('kabel', '#3a4150', .4, logam=.5); z = P(0, 0)[2]
    pipa([P(-3.5 + 9 * i / 60, f(-3.5 + 9 * i / 60)) for i in range(61)], .17, k, jenis='POLY')
    for i in range(1, 18): x = -3.5 + .5 * i; antara(P(x, 0), P(x, f(x)), .05, k)
    for x in (-3.5, 5.5): p = P(x, 0); kubus((.85, 1.6, 17.2), (p[0], .3, z + 6.1), m, .1); kubus((1.3, 2, .5), (p[0], .3, z + 14.6), m, .1)
    antara(P(-3.5, f(-3.5)), P(-6.35, .2), .15, k); antara(P(5.5, f(5.5)), P(6.4, 3.2), .15, k); kubus((35.6, 2.4, .6), (0, .3, z - .3), mat('geladak', '#8b93a3', .7), .06); kubus((35.6, 3, .5), (0, .4, z - 2.75), mat('sungai', '#3d8fb0', .1, lapis=.6, benjol=.4, frek=1.4), .05); return _selesai(36, 5)
def m10k_antena():
    """Piring antena terbelah dari samping, 360 x 210; potongannya y = 0,5(x + 1)² dari x = -4 sampai x = 2."""
    H = 210; o = GRID(-1, 0, H); U = 2.8; pr = [(U * r, U * .5 * r * r) for r in [3 * i / 40 for i in range(41)]]; t = .22; bubut(pr + [(r + .12, z - t) for r, z in pr[::-1]], mat('piring', '#e9edf3', .35, lapis=.5), (o[0], 0, o[1]), 0, pi, sudut=60)
    k = mat('rangka', '#5d6678', .4, logam=.6); F = (o[0], .3, o[1] + U * .5 + 3.6); [antara((o[0] + s * U * 2.4, .4, o[1] + U * .5 * 2.4 ** 2), F, .1, k) for s in (1, -1)]; bola(.62, F, mat('penerima', '#e07a2a', .4, lapis=.6), (1, 1, 1.25)); kubus((1.2, 1.2, 1.4), (o[0], .8, o[1] - .9), k, .15); kubus((5.4, 2.2, .55), (o[0], .8, o[1] - 1.7), mat('kaki', '#8b93a3', .7), .1); return _selesai(36, 4)

# ---------- pelajaran 11: kandang di tepi sungai ----------
def _domba(x, y, putar, s=1, bulu='#f7f2e8'):
    with Kumpul() as g:
        w, h = mat('bulu' + bulu, bulu, .95, benjol=.9, frek=9, jarak=.06), mat('muka domba', '#4a3b34', .7); bola(.62, (0, 0, .95), w, (1.3, .92, .9), 40, goyang=.12, frek=4); bola(.27, (.88, 0, 1.2), h, (1.15, .8, .95)); bola(.25, (.74, 0, 1.42), w, (1, 1, .7), goyang=.1)
        for t in (1, -1): bola(.12, (.78, .25 * t, 1.27), h, (.6, 1.3, .5), 16); [antara((dx, .28 * t, 0), (dx, .28 * t, .55), .08, h) for dx in (.42, -.42)]
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def _pagar(p, q, m, tinggi=1.1, jarak=1.2):
    p, q = Vector((*p, 0)), Vector((*q, 0)); d = q - p; n = max(1, round(d.length / jarak)); a = math.atan2(d.y, d.x)
    for i in range(n + 1): c = p + d * i / n; kubus((.16, .16, tinggi), (c.x, c.y, tinggi / 2), m, .03, (0, 0, a))
    for z in (.42, .85): c = (p + q) / 2; kubus((d.length, .07, .13), (c.x, c.y, z), m, .02, (0, 0, a))
def m10k_kandang():
    """Kandang domba di tepi sungai: hanya tiga sisi yang dipagari."""
    k = kayu('pagar', '#b98350', '#83522b', 1.4, 'X', .6, .1); _pagar((-4, 2), (-4, -1.8), k); _pagar((-4, -1.8), (4, -1.8), k); _pagar((4, -1.8), (4, 2), k)
    for x, y, a in ((-2.4, .2, .3), (-.3, -.7, 2.7), (1.4, .7, -.4), (2.9, -.6, 1.9), (-1.0, 1.2, 1.2)): _domba(x, y, a, .8, '#f7f2e8' if x < 2 else '#d9cbb8')
    lembar(lambda u, v: (-60 + 120 * u, -40 + 42.4 * v, -.35 * max(0, (v - .965) / .035) ** 1.4 + .05 * noise.noise(Vector((u * 40, v * 14, 0)))), 160, 160, mat('padang', '#86b562', .95, ragam=.4, gelap='#679a49', frek=.9)); lembar(lambda u, v: (-60 + 120 * u, 1.9 + 12 * v, -.2 + .03 * noise.noise(Vector((u * 110, v * 16, 0)))), 300, 60, mat('sungai', '#3d8fb0', .07, lapis=.5))
    kubus((120, 60, .3), (0, 43.5, -.1), mat('seberang', '#7fae5d', .95, ragam=.4, frek=.8), .1); rumput(-10, 10, -7.5, 1.7, 14000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .2), lebar=.018)
    for x, y, s in ((-11, 17, 1.7), (-4, 19, 1.9), (6, 17, 1.7), (13, 20, 2.1), (-19, 22, 2.2), (22, 24, 2.3)): pohon(x, y, 0, s)
    [cemara(x, 48, 0, 11) for x in (-34, -22, -9, 5, 18, 31)]; _siang((.5, .5, -.75), 3.2); kamera((-2.4, -13.4, 6.6), (.1, .4, .5), 40); return dict(terang=.1)
def m10k_tepi():
    """Rumput dan sungai dari atas untuk alat, 360 x 214; tepi airnya di y = 44."""
    r = mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2); kubus((36, 21.4, .2), (0, 0, -.5), mat('air', '#4f9fd8', .12, lapis=1, benjol=.35, frek=3, jarak=.05, ragam=.25), 0); y = 10.7 - 4.4
    T = [(-18 + .5 * i, y + .09 * sin(i * .9) + .07 * sin(i * 2.3)) for i in range(73)]; lempeng((T + [(18, -11), (-18, -11)])[::-1], .5, r, (0, 0, -.2), tumpul=.02); lempeng((T + [(p, q - .4) for p, q in T[::-1]])[::-1], .5, mat('pasir', '#e3cf9c', .95), (0, 0, -.185), tumpul=.02); random.seed(6)
    for _ in range(26): x, z = random.uniform(-17.5, 17.5), random.uniform(-10.2, 5.2); [bola(random.uniform(.1, .2), (x + random.gauss(0, .4), z + random.gauss(0, .4), .1), mat('semak', '#5f9f52', .85), seg=12) for _ in range(4)]
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.5, -.55, -1), 2.6, '#fff0da', 4); kamera_datar(36, 90); return {}
def m10k_pagar():
    """Sepotong pagar kayu dari atas, 200 x 12."""
    k = kayu('pagar', '#c08a56', '#8a5a30', 1.2, 'X', .6, .1); kubus((20.6, .26, .5), (0, 0, .9), k, .04); [kubus((.62, .62, 1.3), (-9.6 + 1.92 * i, 0, .65), k, .08) for i in range(11)]; langit([(-1, '#b9bfd0'), (1, '#ffffff')], .8); matahari((.35, -.4, -1), 2.4, '#fff3e0', 6); kamera_datar(20, 90); return dict(tembus=True)
def m10k_domba():
    """Satu domba dari atas, 40 x 30."""
    _domba(0, 0, 0, 1.45); langit([(-1, '#b9bfd0'), (1, '#ffffff')], .8); matahari((.35, -.4, -1), 2.6, '#fff3e0', 6); kamera_datar(4, 90, (.25, 0, 0)); return dict(tembus=True)
