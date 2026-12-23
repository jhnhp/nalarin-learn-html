"""Gambar pembuka pelajaran Kelas 8, 1440 x 760. Satu pemandangan untuk setiap pelajaran selain rangkuman."""
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import orang

WARNA = ('#2f62d9', '#37a06b', '#f0a02e', '#d9493a', '#7a4fc4')
BERDIRI = {'leher': (.03, 1.75), 'siku': [(.12, .95), (-.1, .95)], 'tangan': [(.22, .15), (-.02, .12)], 'lutut': [(.06, -1.15), (-.03, -1.15)], 'kaki': [(.02, -2.3), (-.07, -2.3)], 'tunduk': .02}

def _siang(arah=(.55, .5, -.75), kuat=3.2, langit_=.7): langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], langit_); matahari(arah, kuat, '#ffe9c4', 2)
def _padang(w='#8dbb66', g='#6fa04f', z=-.1): kubus((160, 160, .2), (0, 40, z), mat('padang', w, .95, ragam=.35, gelap=g, frek=1), 0)
def _pepohonan():
    for x, y, s in ((-11, 11, 1.9), (10.5, 10, 1.8), (-3, 15, 2), (17, 16, 2.2), (-19, 17, 2.2)): pohon(x, y, 0, s)
    for x in (-24, -12, 4, 14, 26): cemara(x, 30, 0, 8)
def _meja(a='#e3bd8c', b='#c79a64'):
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', a, b, .5, 'X', .4, .25), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 10), 1100, 3.5, '#fff0d8', (0, 1, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0))
def _tokoh(x, y, baju, celana='#33415c', pose=BERDIRI, putar=0, s=1, **w):
    with Kumpul() as k: orang(pose, baju, celana, **w)
    return induk(k.isi, (x, y, 1.33 * s), (0, 0, putar), .5 * s)

def _rumah_kecil(x, y, s, dinding, atap, putar=0):
    with Kumpul() as k: rumah(0, 0, 0, 6, 4.4, 3, dinding, atap)
    return induk(k.isi, (x, y, 0), (0, 0, putar), s)

# ---------- Matematika 6 Statistika ----------
def k8s_gelas():
    """Lima gelas sirup dengan tinggi isi 2, 6, 3, 5, dan 4 bagian."""
    for i, n in enumerate((2, 6, 3, 5, 4)):
        x = (i - 2) * 2.05; wadah(.78, 3.0, .05, kaca('gelas', '#ffffff'), (x, 0, 0), seg=64); silinder(.71, .42 * n, (x, 0, .06), mat('sirup', '#f2566a', .2, lapis=.5, pijar=.45), .03)
        for k in range(1, 7): kubus((.26 if k % 2 else .4, .02, .025), (x, -.79, .06 + .42 * k), mat('garis', '#fffdf7', .6), 0)
    _meja(); kamera((-1.6, -13.2, 4.4), (0, 0, 1.35), 40); return dict(terang=.1)

def k8s_kelereng():
    """Kantong kain dan empat belas kelereng: biru 5, jingga 3, hijau 4, merah 2."""
    random.seed(6); L = [w for w, n in (('#3f69e8', 5), ('#f0962e', 3), ('#22a58f', 4), ('#d8483a', 2)) for _ in range(n)]; random.shuffle(L)
    P = [(-1.3, -.9), (-.2, -1.6), (.5, -.4), (1.5, -1.3), (2.4, -.2), (3.3, -1.5), (.9, .8), (2.1, 1.2), (3.4, .6), (4.3, -.5), (-.5, .2), (4.6, 1.3), (1.9, -2.4), (.4, -2.6)]
    for w, (x, y) in zip(L, P): bola(.42, (x, y, .42), mat('kelereng' + w, w, .06, lapis=1, ragam=.6, gelap=campur(w, '#ffffff', .4), frek2=.5), seg=64)
    k = mat('kain', '#8a5fbf', .95, benjol=.35, frek=30); bubut([(0, 0), (1.2, 0), (1.6, .5), (1.65, 1.2), (1.2, 1.95), (.55, 2.35), (.5, 2.5), (.8, 2.95), (.72, 2.98), (.42, 2.5)], k, (-3.7, .7, 0)); pipa([(-3.7 + .56 * cos(2 * pi * i / 20), .7 + .56 * sin(2 * pi * i / 20), 2.42) for i in range(20)], .07, mat('tali', '#f3d27a', .7), siklik=True)
    _meja('#d9b184', '#b9875a'); kamera((-1.2, -11.2, 6.4), (.3, -.2, .75), 40); return dict(terang=.1)

def k8s_rumah():
    """Enam rumah kecil dan satu rumah besar bertingkat."""
    _padang()
    for i, x in enumerate((-9.6, -6.6, -3.6, -.6, 2.4)): _rumah_kecil(x, 0, .42, ('#f3e7d3', '#dfeaf2', '#f6e0c8')[i % 3], ('#c25d3c', '#8a4a35', '#b5683f')[i % 3])
    _rumah_kecil(11.4, 0, .42, '#dfeaf2', '#8a4a35'); d, k, g = mat('dinding vila', '#fbf6ea', .7), mat('jendela vila', '#5fa3d0', .1, lapis=1), mat('atap vila', '#36506f', .5, lapis=.3)
    for t, w in enumerate((5.2, 4.8, 4.2)):
        kubus((w, 3.4, 1.9), (6.9, .8, .95 + 2 * t), d, .04); kubus((w + .4, 3.8, .16), (6.9, .8, 1.97 + 2 * t), g, .03)
        for j in range(4): kubus((.62, .08, 1.05), (6.9 + (j - 1.5) * w / 4.3, -.92, 1.0 + 2 * t), k, .02)
    kubus((60, 2.2, .06), (0, -3.6, .02), mat('jalan', '#5a6070', .9, benjol=.2, frek=20), 0); [kubus((1.2, .12, .02), (-14 + 2.6 * i, -3.6, .06), mat('marka', '#f4f1e6', .8), 0) for i in range(13)]
    _pepohonan(); _siang(); kamera((-3.2, -21, 6.6), (1.0, 0, 2.2), 32); return dict(terang=.1)

def _bibit(x, y, z, t):
    h, d = mat('batang', '#5fa04a', .7), mat('daun', '#6fbf57', .55, sss=.1); antara((x, y, z), (x, y, z + t), .05, h)
    n = max(1, round(t / .42))
    for i in range(1, n + 1):
        q = z + t * i / n; [bola(.2, (x + s * .22, y, q), d, (1.25, .55, .16), 20, rot=(0, -s * .5, i * 1.1 * s)) for s in (1, -1)]
def k8s_bibit():
    """Dua bak bibit: kiri hampir sama tinggi, kanan tidak seragam. Rata-rata tingginya sama, 1,5."""
    for x0, H, w in ((-3.1, (1.4, 1.5, 1.6, 1.5, 1.5), '#d97a45'), (3.1, (.5, 2.3, 1.2, 2.8, .7), '#4b83c9')):
        b = mat('bak' + w, w, .55, lapis=.3); kubus((5.2, 1.6, 1), (x0, 0, .5), b, .1); kubus((5.4, 1.8, .16), (x0, 0, 1.0), b, .05); kubus((4.9, 1.35, .1), (x0, 0, 1.07), mat('tanah', '#5b3b24', .95, benjol=.9, frek=14), .03)
        for i, t in enumerate(H): _bibit(x0 + (i - 2) * .95, 0, 1.1, t)
    kubus((16, 4.4, .3), (0, 0, -.15), kayu('papan kebun', '#c98d52', '#965f33', .8, 'X', .5, .15), .05); _padang(z=-.4); _pepohonan(); _siang(); kamera((-1.4, -14.2, 4.6), (0, 0, 1.8), 40); return dict(terang=.1)

def k8s_cokelat():
    """Sebatang cokelat utuh di talenan, dengan pisau di depannya."""
    c = mat('cokelat', '#5a3018', .32, lapis=.5, sss=.05); kubus((8.0, 2.3, .34), (0, .5, .42), c, .06)
    for i in range(12):
        for j in range(3): kubus((.58, .66, .2), (-3.63 + .66 * i, -.26 + .76 * j, .64), c, .08)
    kubus((10.4, 5.2, .24), (0, 0, .12), kayu('talenan', '#d9a566', '#a9743f', .7, 'X', .5, .2), .12); k = mat('kertas emas', '#e2b23c', .25, logam=1); kubus((8.1, 1.0, .03), (.3, 2.45, .26), k, .01, (0, 0, .05))
    profil_ = [(-2.4, -.32), (1.9, -.32), (2.7, .1), (2.4, .22), (-2.4, .22)]; jala('pisau', [(x, y, z) for z in (.3, .36) for x, y in profil_], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], mat('baja', '#dfe4ec', .15, logam=1), (.6, -1.75, 0), halus=False); kubus((1.9, .46, .24), (-2.7, -1.8, .38), mat('gagang', '#2d2420', .45, lapis=.3), .1)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-1.6, -9.6, 7.0), (0, .2, .2), 40); return dict(terang=.1)

def k8s_model():
    """Model kayu diagram kotak garis: 2, 6, 9, 14, 20 pada penggaris 0-20."""
    X = lambda v: (v - 10) * .52; kubus((11.6, 1.5, .2), (0, 0, .1), kayu('alas', '#d9a566', '#a9743f', .8, 'X', .45, .3), .06); g = mat('tinta', '#2a2f3d', .8)
    for v in range(21): kubus((.035, .5 if v % 5 == 0 else .28, .01), (X(v), -.5, .205), g, 0)
    for v in range(0, 21, 5): teks(str(v), .38, (X(v), -.98, .16), g, (rad(78), 0, 0), tebal=.004)
    besi = mat('batang', '#c9ced8', .25, logam=1); antara((X(2), .15, 1.5), (X(20), .15, 1.5), .06, besi)
    for v in (2, 20): kubus((.2, .5, 1.5), (X(v), .15, .95), kayu('tiang', '#2f6f8f', '#224f68', .8, 'Z', .5, .3), .04)
    kubus((X(9) - X(6) - .06, .9, 1.1), ((X(6) + X(9)) / 2 - .03, .15, 1.5), _balok('#3f69e8'), .07); kubus((X(14) - X(9) - .06, .9, 1.1), ((X(9) + X(14)) / 2 + .03, .15, 1.5), _balok('#5f86f2'), .07); kubus((.14, 1.0, 1.3), (X(9), .15, 1.5), mat('median', '#f0a02e', .4, lapis=.4), .03)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-2.4, -10.8, 4.6), (0, 0, 1.0), 33); return dict(terang=.1)
def _balok(w): return kayu('balok ' + w, w, campur(w, '#000000', .2), .9, 'X', .45, .3)

def _bola_basket(x, y, z, r):
    bola(r, (x, y, z), mat('kulit bola', '#e07a2c', .65, benjol=.5, frek=14, jarak=.02), seg=64); h = mat('alur', '#2a211c', .8)
    for f in (lambda t: (cos(t), sin(t), 0), lambda t: (0, cos(t), sin(t)), lambda t: (cos(t), .3, sin(t))): P = [Vector(f(2 * pi * i / 48)).normalized() * r * 1.003 for i in range(48)]; pipa([(x + p.x, y + p.y, z + p.z) for p in P], r * .035, h, siklik=True)
def k8s_basket():
    """Dua pemain basket menunggu dipilih di dekat ring."""
    kubus((60, 40, .2), (0, 8, -.1), mat('lapangan', '#c96f4a', .85, benjol=.15, frek=10), 0); g = mat('garis', '#fbf6ea', .8); kubus((60, .12, .02), (0, 3.2, .01), g, 0); pipa([(3.4 + 3 * cos(pi + pi * i / 24), 3.2 + 3 * sin(pi + pi * i / 24), .02) for i in range(25)], .055, g)
    t = mat('tiang', '#3b4660', .5, lapis=.2); antara((3.4, 4.6, 0), (3.4, 4.6, 4.6), .12, t); antara((3.4, 4.6, 4.4), (3.4, 3.7, 4.6), .09, t); kubus((2.6, .1, 1.7), (3.4, 3.6, 4.9), mat('papan pantul', '#f7f9fc', .3, lapis=.4), .03); r = mat('bingkai', '#d9493a', .5)
    for a, b in (((-1, -.72), (1, -.72)), ((-1, .72), (1, .72)), ((-1, -.72), (-1, .72)), ((1, -.72), (1, .72))): antara((3.4 + 1.25 * a[0], 3.53, 4.9 + a[1] * 1.12), (3.4 + 1.25 * b[0], 3.53, 4.9 + b[1] * 1.12), .05, r)
    q = lambda R, z: [(3.4 + R * cos(2 * pi * i / 24), 2.95 + R * sin(2 * pi * i / 24), z) for i in range(24)]; pipa(q(.52, 4.35), .045, r, siklik=True); n = mat('jaring', '#ffffff', .8)
    for s in (1, -1):
        for i in range(12): a = 2 * pi * i / 12; pipa([(3.4 + (.52 - .2 * u) * cos(a + s * .9 * u), 2.95 + (.52 - .2 * u) * sin(a + s * .9 * u), 4.35 - .8 * u) for u in (0, .25, .5, .75, 1)], .014, n)
    pegang = dict(BERDIRI, siku=[(.45, .9), (-.1, .95)], tangan=[(1.0, .75), (-.02, .12)]); _tokoh(-3.4, 0, '#2f62d9', '#24407c', pegang, -.5, 1.25); _tokoh(-.6, .1, '#f0a02e', '#7a4a1a', dict(pegang), -.5, 1.25, rambut='#17130f', kulit='#a86f48')
    _bola_basket(-2.72, -.5, 2.24, .3); _bola_basket(.08, -.4, 2.24, .3); [_bola_basket(x, y, .3, .3) for x, y in ((-5.2, .9), (1.8, -.6), (5.6, .7))]
    for x, y, s in ((-9, 13, 1.9), (9.5, 14, 2), (-1, 18, 2.2), (18, 18, 2.2), (-18, 18, 2.2)): pohon(x, y, 0, s)
    for i in range(24): antara((-23 + 2 * i, 10, 0), (-23 + 2 * i, 10, 2.2), .05, t)
    antara((-24, 10, 2.1), (24, 10, 2.1), .05, t); antara((-24, 10, .9), (24, 10, .9), .04, t); _siang(); kamera((-1.8, -12.6, 3.3), (.3, 0, 2.55), 38); return dict(terang=.1)
