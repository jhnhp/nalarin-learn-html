"""Matematika Kelas 10 bab 3, Perbandingan Trigonometri. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, _di, cakram, kapsul, orang, ban, profil, DIAM
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _padang, _meja_studio, _pensil
from adegan_kelas9 import _perahu

def _anak(x, y, z, s=.4, putar=0, sendi=None, **w):
    """Tokoh mainan; z = permukaan tempat berdirinya. s = 0,4 kira-kira setinggi 2,2 satuan."""
    with Kumpul() as g: orang(sendi or DIAM, **w)
    return induk(g.isi, (x, y, z + 2.38 * s), (0, 0, putar), s)
def _semak(x, y, r=.8): bola(r, (x, y, r * .6), mat('perdu', '#5f9f52', .85, benjol=.8, frek=5, jarak=.1, ragam=.6), (1.15, 1, .8), 32, goyang=.12)
def _helai(x0, x1, y0, y1, n, nama='helai', h=(.08, .2)): rumput(x0, x1, y0, y1, n, mat(nama, '#79ab54', .8, ragam=.5, gelap='#548a38'), h, lebar=.016)
def _belakang(y=16, benih=3):
    a = random.Random(benih)
    for i in range(9): pohon(-24 + 6 * i + a.uniform(-1.5, 1.5), y + a.uniform(0, 5), 0, a.uniform(1.5, 2.2))
    for i in range(12): cemara(-36 + 6.5 * i + a.uniform(-1.5, 1.5), y + 14 + a.uniform(0, 4), 0, a.uniform(7, 10))

# ---------- pelajaran 1: perosotan ----------
def _perosotan(a, b, c, lebar=.95, y=0):
    """Segitiga siku-siku: a puncak tangga, b kaki tangga, c ujung papan luncur; masing-masing (x, z)."""
    t, p, g = mat('tiang', '#e0483a', .35, lapis=.6), mat('luncur', '#f5b82e', .28, lapis=.8), mat('bibir', '#2f62d9', .35, lapis=.6)
    r = .055 * (a[1] - b[1]) / 3; h = lebar / 2; T = a[1] - b[1]
    for s in (-1, 1):
        antara((a[0], y + s * h, b[1]), (a[0], y + s * h, a[1] + .30 * T), r * 1.25, t); pipa([(a[0], y + s * h, a[1] + .30 * T), (a[0] + .10 * T, y + s * h, a[1] + .33 * T), (a[0] + .26 * T, y + s * h, a[1] + .17 * T), (a[0] + .33 * T, y + s * h, a[1] - .10 * T)], r, t)
        u = Vector((c[0] - a[0], 0, c[1] - a[1])).normalized(); n = Vector((-u.z, 0, u.x)) * (.10 * T); pipa([(a[0], y + s * h, a[1]), (c[0], y + s * h, c[1])], r * .9, g, jenis='POLY'); lembar(lambda i, j, s=s: (a[0] + (c[0] - a[0]) * i + n.x * j, y + s * h, a[1] + (c[1] - a[1]) * i + n.z * j), 2, 1, g, tebal=.03 * T / 3)
        m = ((a[0] + c[0]) / 2, (a[1] + c[1]) / 2); antara((m[0], y + s * h * .9, m[1]), (m[0], y + s * h * .9, b[1]), r, t)
    for i in range(1, 9): z = b[1] + T * i / 9; antara((a[0], y - h, z), (a[0], y + h, z), r * 1.1, mat('anak tangga', '#f4f1e8', .5))
    lembar(lambda i, j: (a[0] + (c[0] - a[0]) * i, y + (j - .5) * lebar, a[1] + (c[1] - a[1]) * i), 2, 2, p, tebal=.05 * T / 3)
def m10t_perosotan():
    """Perosotan di taman bermain, dua anak melihatnya dari ujung yang berbeda."""
    _padang(); lempeng(lingkar(.2, .1, 4.9, ry=3.1), .1, mat('pasir', '#ecd9a8', .95, benjol=.4, frek=14, ragam=.2), (0, 0, .0), tumpul=.03)
    _perosotan((-2.3, 3.1), (-2.3, 0), (2.7, .06)); _anak(-4.3, -.9, 0, .36, .35, baju='#37a06b'); _anak(4.3, -.9, 0, .36, pi - .4, baju='#d9493a', kuncir=True, rambut='#1d1613')
    bola(.32, (.9, -2.1, .34), mat('bola', '#2f8fe0', .3, lapis=.7)); wadah(.24, .42, .03, mat('ember', '#e8733f', .4, lapis=.5), (-.8, -2.0, .05)); [_semak(x, y, r) for x, y, r in ((-7.4, 3.4, .9), (-6.2, 4.6, .8), (7.2, 3.8, 1), (8.6, 4.7, .8))]
    _helai(-10, 10, -6, -3.1, 7000); _helai(-12, -5.2, -3, 5, 4000, 'helai2'); _helai(5.4, 12, -3, 5, 4000, 'helai3'); _belakang(13); _siang((.5, .75, -.75), 3.2); kamera((.3, -12.8, 3.0), (.1, 0, 1.75), 42); return dict(terang=.1)
def m10t_perosotan_samping():
    """Perosotan dari samping, 360 x 210: puncak tangga (96, 40), kaki tangga (96, 180), ujung papan (312, 180)."""
    H = 210; a, b, c = _di(96, 40, H), _di(96, 180, H), _di(312, 180, H); _perosotan(a, b, c, 3.4, .6); kubus((35.4, 7, .6), (0, .6, b[1] - .42), mat('pasir', '#ecd9a8', .95, benjol=.3, frek=4, ragam=.2), .2); return _selesai(36, 0)

# ---------- pelajaran 2: bayangan ----------
def _tiang(x, y, t, w):
    m = mat('tiang putih', '#f3f1ea', .45, lapis=.4); silinder(.32, .12, (x, y, 0), mat('alas tiang', '#8d95a5', .6), .03); antara((x, y, 0), (x, y, t), .1, m); bola(.24, (x, y, t), mat('kepala' + w, w, .3, lapis=.7))
    for i in range(int(t / .5)): silinder(.105, .2, (x, y, .3 + .5 * i), mat('gelang' + w, w, .4), .002)
def m10t_tiga_tiang():
    """Tiga tiang berbeda tinggi dengan bayangannya di lapangan, sore hari."""
    lempeng([(-60, -20), (60, -20), (60, 60), (-60, 60)], .2, mat('lapangan', '#d9c9a5', .95, benjol=.2, frek=12, ragam=.18), (0, 0, -.1), tumpul=.01)
    for x, y, t, w in ((-4.9, -1.5, 1.1, '#d9493a'), (-4.2, .9, 2.0, '#2f62d9'), (-3.4, 3.6, 3.1, '#37a06b')): _tiang(x, y, t, w)
    kubus((80, 14, .3), (0, 16, -.1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), .05); _belakang(13); [_semak(x, 9.8, .8 + .2 * (x % 2)) for x in (-9, -7.4, 4, 6.2, 9.5)]
    langit([(-1, '#c9b48e'), (0, '#ffe3bd'), (.3, '#b9d3ee'), (1, '#6f9fdd')], .6); matahari((.88, .02, -.52), 4, '#ffdca6', 1); kamera((-1.5, -10.6, 4.0), (-1.4, 1.2, 1.2), 39); return dict(terang=.1)
def m10t_pohon():
    """Pohon untuk alat, 120 x 140: pangkalnya (60, 136), puncaknya (60, 6). Boleh diperbesar sama rata."""
    z = 7 - 13.6; k = 13 / 3.2; antara((0, 0, z), (0, 0, z + 1.5 * k), .15 * k, mat('batang', '#7a5638', .8, benjol=.4, frek=3), .1 * k); d = mat('daun', '#5f9a4a', .85, benjol=.8, frek=1.4, jarak=.4, ragam=.7, frek2=.5)
    for dx, dy, dz, r in ((0, 0, 2.05, .95), (.6, .1, 1.75, .62), (-.6, -.1, 1.8, .66), (.05, -.2, 2.62, .56)): bola(r * k, (dx * k, dy * k, z + dz * k), d, goyang=.1, frek=2.4, seg=64)
    return _selesai(14, 0)

# ---------- pelajaran 3: papan ke bak truk ----------
def _roda_truk(x, y, r=.52, t=.34):
    cakram(x, y, r, r, t, mat('ban', '#22252d', .8, benjol=.3, frek=20), .06); cakram(x, y - .02, r, r * .55, t + .04, mat('pelek', '#c9ced8', .3, logam=1), .04)
def _truk(w='#2f8f8a'):
    """Truk bak menghadap kanan. Ujung belakang baknya di x = 0, lantai baknya setinggi 1."""
    c, h, k = mat('cat truk', w, .3, lapis=.9), mat('sasis', '#333844', .6), kayu('bak', '#c99860', '#94683a', 1, 'X', .5, .2)
    kubus((3.3, 1.9, .12), (1.65, 0, .94), k, .02); kubus((5.4, .8, .18), (2.8, 0, .72), h, .03)
    for y in (-.95, .95): [kubus((3.3, .07, .2), (1.65, y, 1.16 + .25 * i), k, .02) for i in range(3)]; [kubus((.1, .12, .85), (x, y, 1.35), h, .02) for x in (.06, 1.65, 3.24)]
    [kubus((.07, 1.9, .2), (3.27, 0, 1.16 + .25 * i), k, .02) for i in range(4)]
    profil([(3.5, .62), (3.5, 2.5), (3.65, 2.62), (4.65, 2.62), (4.85, 2.5), (5.3, 1.62), (5.95, 1.42), (6.05, 1.25), (6.05, .62)], 1.86, c, 0, .08); g = mat('kaca truk', '#26394f', .08, lapis=1); profil([(3.95, 1.62), (3.95, 2.38), (4.62, 2.38), (5.0, 1.62)], 1.9, g, 0, .04); antara((4.98, -.78, 1.72), (4.74, -.78, 2.38), .03, c)
    [kubus((.08, .32, .2), (6.05, y, 1.02), mat('lampu', '#fff4d0', .2, pijar=.6), .04) for y in (-.62, .62)]; kubus((.12, 1.8, .16), (6.08, 0, .68), h, .03)
    for x in (.95, 5.0): _roda_truk(x, -.92); _roda_truk(x, .62)
def _drum(x, y, z, w, rebah=False):
    m = mat('drum' + w, w, .4, lapis=.5); o = bubut([(0, 0), (.31, 0), (.34, .03), (.34, .3), (.36, .33), (.34, .36), (.34, .62), (.36, .65), (.34, .68), (.34, .97), (.31, 1), (0, 1)], m, (x, y, z), rot=(pi / 2, 0, 0) if rebah else (0, 0, 0)); return o
def m10t_truk():
    """Papan kayu bersandar di bak truk setinggi satu meter; drum menunggu didorong naik."""
    lempeng([(-60, -20), (60, -20), (60, 7), (-60, 7)], .2, mat('pelataran', '#c9c4ba', .9, benjol=.2, frek=14), (0, 0, -.1), tumpul=.01); kubus((120, 40, .2), (0, 27, -.12), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
    _truk(); L = 3.1; a = math.asin(1 / L); kubus((L, .8, .07), (-L * cos(a) / 2 + .02, 0, .5 + .02), kayu('papan', '#e0b47c', '#b3834c', 1, 'X', .5, .2), .02, (0, -a, 0)); _drum(-1.75, .5, .37 + .34 + .02, '#d9493a', True)
    [_drum(x, y, 0, w) for x, y, w in ((-4.4, .9, '#2f62d9'), (-5.2, .3, '#f0b429'), (-4.5, -.2, '#37a06b'))]; _drum(1.0, .35, 1, '#2f62d9'); _drum(1.85, -.3, 1, '#f0b429')
    _anak(-3.0, .35, 0, .33, 0, dict(leher=(.25, 1.95), siku=((.65, 1.35), (.7, 1.3)), tangan=((1.35, 1.35), (1.4, 1.3)), lutut=((.3, -1.0), (-.2, -1.05)), kaki=((.15, -2.1), (-.65, -2.05))), baju='#f0b429', celana='#33415c')
    m = mat('gudang', '#e9e2d3', .9, benjol=.15, frek=14); kubus((26, .5, 6), (1, 7.4, 3), m, .05); [kubus((3.2, .12, 3.6), (x, 7.1, 1.8), mat('pintu gudang', '#5d86a8', .6), .04) for x in (-6.5, 1, 8.5)]; [kubus((3.2, .06, .05), (x, 7.02, .5 + .45 * i), mat('ruas pintu', '#4a6f8e', .6), .01) for x in (-6.5, 1, 8.5) for i in range(7)]
    _siang((.35, .7, -.75), 3.1); kamera((-.6, -11.2, 2.9), (.55, 0, 1.2), 40); return dict(terang=.1)
def m10t_truk_samping():
    """Ujung belakang truk dari samping, 360 x 210: tepi belakang bak di (262, 120), tanah di y = 180. Satu meter = 60 satuan."""
    H = 210; x, z = _di(262, 180, H)
    with Kumpul() as g: _truk()
    induk(g.isi, (x, .5, z), (0, 0, 0), 6); kubus((36.6, 16, .7), (0, .5, z - .38), mat('pelataran', '#c9c4ba', .9, benjol=.2, frek=3), .1); return _selesai(36, 0)
def m10t_papan():
    """Papan kayu dari samping, 360 x 12, dipotong dan diputar oleh alat."""
    kubus((36, 1, .9), (0, 0, 0), kayu('papan', '#e0b47c', '#a87843', .5, 'X', .5, .2), .06); return _selesai(36, 0)

# ---------- pelajaran 4: kertas lipat ----------
def _kertas(P, w, pos, putar=0, tebal=.05): return lempeng(P, tebal, mat('kertas ' + w, w, .75, benjol=.06, frek=30), pos, (0, 0, putar), tumpul=.008)
def m10t_kertas():
    """Kertas persegi yang dipotong pada diagonalnya, dan kertas segitiga sama sisi yang dibelah dua."""
    s = 3.1; a, b = '#3f74e6', '#f0a02e'
    with Kumpul() as g: _kertas([(0, 0), (s, 0), (0, s)], a, (-.09, -.09, .03)); _kertas([(s, s), (0, s), (s, 0)], campur(a, '#ffffff', .32), (.09, .09, .03))
    induk(g.isi, (-4.9, -1.2, 0), (0, 0, .12)); t = 3.7; h = t * 3 ** .5 / 2
    with Kumpul() as g: _kertas([(-t / 2, 0), (0, 0), (0, h)], b, (-.09, 0, .03)); _kertas([(0, 0), (t / 2, 0), (0, h)], campur(b, '#ffffff', .35), (.09, 0, .03))
    induk(g.isi, (1.8, -1.2, 0), (0, 0, -.1)); L = mat('baja', '#c9ced8', .22, logam=1); k = mat('gagang', '#d9493a', .35, lapis=.6)
    for q in (-1, 1): lempeng([(-.13, 0), (.13, 0), (.02, 2.3), (-.02, 2.3)], .06, L, (5.75, 1.2, .12 + .03 * q), (0, 0, -.5 + .22 * q), tumpul=.01); pipa([(5.75 + .34 * cos(u) + (.62 * sin(-.5 + .22 * -q) * 1.0) * 1, 1.2 - .95 + .48 * sin(u), .12) for u in [2 * pi * i / 24 for i in range(24)]] if False else [(5.75 + .55 * q * .75 + .3 * cos(u) + .35, .35 + .42 * sin(u) - .18 * q, .12) for u in [2 * pi * i / 24 for i in range(24)]], .09, k, True); antara((5.75, 1.2, .12), (5.75 + .55 * q * .6 + .3, .72 - .1 * q, .12), .08, k)
    silinder(.11, .16, (5.75, 1.2, .05), mat('poros', '#8d94a3', .25, logam=1), .02); _pensil((-6.6, 2.9, .12), (-3.2, 3.7, .12), '#37a06b'); lempeng([(0, 0), (5.2, 0), (5.2, .7), (0, .7)], .06, mat('penggaris', '#f3d98a', .35, lapis=.6), (-1.9, 3.0, .04), (0, 0, .07)); [kubus((.02, .16 if i % 5 else .3, .005), (-1.9 + (.1 + .125 * i) * cos(.07) - .6 * sin(.07), 3.0 + (.1 + .125 * i) * sin(.07) + .6 * cos(.07), .075), mat('garis', '#4a4032', .8), 0, (0, 0, .07)) for i in range(41)]
    _meja_studio(); kamera((.3, -8.6, 9.8), (.35, .5, 0), 42); return dict(terang=.1)

# ---------- pelajaran 5: layang-layang dan tangga ----------
def _layang(m1='#d9493a', m2='#f5b82e', s=1):
    """Layang-layang di bidang xz, pusatnya di titik nol, tingginya kira-kira 2,4 satuan."""
    P = {'a': (0, 1.0), 'k': (.85, .28), 'b': (0, -1.4), 'i': (-.85, .28)}; q = lambda *n, w: jala('kain', [(P[c][0] * s if c != 'o' else 0, 0, P[c][1] * s if c != 'o' else .28 * s) for c in n], [tuple(range(len(n)))], mat('kain' + w, w, .7, pijar=.08), halus=False)
    P['o'] = (0, .28); q('a', 'k', 'o', w=m1); q('a', 'o', 'i', w=m2); q('i', 'o', 'b', w=m1); q('o', 'k', 'b', w=m2); b = mat('bambu', '#8a5a32', .6); antara((0, -.03, 1.0 * s), (0, -.03, -1.4 * s), .025 * s, b); antara((-.85 * s, -.03, .28 * s), (.85 * s, -.03, .28 * s), .025 * s, b)
def m10t_layang():
    """Anak memegang benang layang-layang di padang rumput."""
    _padang(); _helai(-9, 9, -7, 4, 12000, h=(.1, .24)); _anak(-3.9, 0, 0, .4, -.15, dict(leher=(-.05, 2.0), siku=((.55, 1.5), (.5, 1.2)), tangan=((1.05, 2.1), (.85, 1.75)), lutut=((.2, -1.05), (-.15, -1.05)), kaki=((.2, -2.1), (-.35, -2.1)), tunduk=-.1), baju='#2f62d9', celana='#e8dcc4')
    p, q = Vector((-3.45, -.1, 1.8)), Vector((3.6, .6, 5.6))
    with Kumpul() as g: _layang(s=.72)
    induk(g.isi, tuple(q), (.35, .5, .15)); pipa([tuple(p.lerp(q, i / 20) - Vector((0, 0, .5 * sin(pi * i / 20)))) for i in range(21)], .014, mat('benang', '#ffffff', .6, pijar=.3)); e = [q + Vector((.12 * i + .1 * sin(i * .9), 0, -.95 - .16 * i)) for i in range(9)]; pipa([tuple(v) for v in e], .015, mat('ekor', '#d9493a', .7)); [bola(.075, tuple(v), mat('pita', w, .7), (1.5, .3, .8), 16) for v, w in zip(e[1:], ('#f5b82e', '#2f8fe0', '#37a06b') * 3)]
    for x, y, z, r in ((-6, 40, 15, 3), (-2.5, 42, 14.2, 2.4), (-9, 42, 14, 2.2), (15, 46, 19, 2.6), (18.5, 47, 18.4, 2.1), (12, 47, 18.2, 1.9)): bola(r, (x, y, z), mat('awan', '#ffffff', 1, pijar=.35), (1.4, 1, .72), 32, goyang=.15)
    _belakang(20, 5); _siang((.5, .65, -.7), 3.2); kamera((-.2, -12.2, 2.3), (0, 0, 3.15), 38); return dict(terang=.1)
def m10t_layang_kecil():
    """Layang-layang untuk alat, 48 x 60 (skala kamera mengikuti sisi terpanjang); pusatnya di (24, 30)."""
    _layang(s=2.3); return _selesai(6, 0, (0, 0, -.45))
def m10t_lapangan():
    """Latar lapangan untuk alat, 360 x 240: langit, bukit, dan rumput dengan permukaan tanah di y = 204."""
    H = 240; f = lambda P, w, k: jala('latar', [(x / 10 - 18, 3 - .1 * k, (H / 2 - y) / 10) for x, y in P], [tuple(range(len(P)))], pijar('latar' + w, w, 1), halus=False)
    for i in range(48): f([(0, 5 * i), (360, 5 * i), (360, 5 * i + 5.2), (0, 5 * i + 5.2)], campur('#7db8ee', '#eaf4fb', min(1, i / 36)), 0)
    for k, (y, t, w, u) in enumerate(((186, 22, '#b5d3c4', 1.7), (194, 16, '#98c39a', 2.6))): f([(0, 210)] + [(4 * i, y - t * (.5 + .5 * noise.noise(Vector((i * .028 * u, k * 7.3, 1))))) for i in range(91)] + [(360, 210)], w, k + 1)
    for x, y, r in ((62, 40, 15), (82, 34, 19), (104, 41, 14), (262, 66, 12), (279, 60, 15), (296, 67, 11)): f([(x + r * 1.25 * cos(a), y + r * .72 * sin(a)) for a in [-2 * pi * i / 32 for i in range(32)]], '#f7fbfe', 3)
    kubus((36.4, 3, 6), (0, 1, (H / 2 - 204) / 10 - 3), mat('tanah', '#86b85c', .95, ragam=.45, gelap='#699c43', frek=1.6), .05); langit([(-1, '#dfe6ee'), (1, '#ffffff')], .8); matahari((.4, .6, -.8), 2.2, '#fff3e0', 4); kamera_datar(36, 0); return dict(terang=.0, kontras='AgX - Base Contrast')
def m10t_dinding():
    """Rumah dari samping, 360 x 250: muka dindingnya di x = 250, tanahnya di y = 228. Satu meter = 36 satuan."""
    H = 250; x, z = _di(250, 228, H); m = mat('dinding', '#f1dfc4', .85, benjol=.12, frek=5); L = 12; kubus((L, 8, 20), (x + L / 2, 3, z + 10), m, .06); kubus((L + 1.2, 9, .8), (x + L / 2 - .1, 3, z + 20.2), mat('talang', '#b4553a', .6), .15); kubus((L + .3, 8.4, 1.6), (x + L / 2 - .1, 3, z + .8), mat('kaki dinding', '#a9836a', .85, benjol=.3, frek=4), .08)
    for q in (5.6, 14.2): kubus((.5, 5, 5), (x - .02, 3, z + q), mat('kusen', '#ffffff', .6), .08); kubus((4.4, .5, 4.8), (x + 5.4, -1.1, z + q), mat('kusen', '#ffffff', .6), .08); kubus((3.7, .5, 4.1), (x + 5.4, -1.25, z + q), mat('jendela', '#8fc1d8', .1, lapis=.8), .04); kubus((.25, .5, 4.1), (x + 5.4, -1.4, z + q), mat('kusen', '#ffffff', .6), .02)
    kubus((36.6, 10, 2.4), (0, 2, z - 1.2), mat('tanah', '#9cc27a', .95, ragam=.4, gelap='#7ba557', frek=1.4), .08); return _selesai(36, 0)
def m10t_tangga():
    """Tangga 5 meter untuk alat, 200 x 24, rebah: ujungnya di (10, 12) dan (190, 12)."""
    k = kayu('tangga', '#d99a4e', '#a3692e', .7, 'X', .45, .3); [kubus((18.0, .42, .42), (0, y, z), k, .08) for y, z in ((-.8, -.62), (.8, .62))]
    for i in range(14): x = -8.1 + 1.246 * i; antara((x, -.8, -.62), (x, .8, .62), .2, mat('anak tangga', '#efc07e', .5, lapis=.3))
    return _selesai(20, 0)

# ---------- pelajaran 6: tebing dan perahu ----------
def m10t_tebing():
    """Pos pantau di puncak tebing dengan perahu di laut."""
    b = lapisan('batu tebing', [(0, '#8c7a66'), (.25, '#b59c7c'), (.45, '#94826b'), (.65, '#c4ab88'), (1, '#a8957a')], -1, 6, .5, .5); tepi = lambda y: -2.6 + .55 * noise.noise(Vector((y * .35, 1, 3))) + .25 * noise.noise(Vector((y * 1.3, 4, 3)))
    lembar(lambda u, v: (tepi(-16 + 56 * u) + .5 * (1 - v) + .45 * noise.noise(Vector((u * 26, v * 5, 2))) * (1 - v), -16 + 56 * u, -1.2 + 6.2 * v), 260, 60, b)
    lembar(lambda u, v: (tepi(-16 + 56 * u) - 30 * v, -16 + 56 * u, 5.0 + .25 * noise.noise(Vector((u * 14, v * 9, 7))) * min(1, v * 8)), 120, 90, mat('rumput tebing', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.6)); rumput(-12, -3.1, -4, 6, 7000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .22), 4.98, .016)
    lembar(lambda u, v: (-6 + 110 * u, -24 + 200 * v, .05 * noise.noise(Vector(((-6 + 110 * u) * .8, (-24 + 200 * v) * 1.1, 0)))), 420, 420, mat('laut', '#2f8db5', .12, lapis=.6, ragam=.2, gelap='#2577a0', frek=.4))
    p, a = kayu('pos', '#d9a566', '#a5743f', 1, 'Z'), mat('atap pos', '#c8432b', .6); [antara((-4.4 + dx, .3 + dy, 5), (-4.4 + dx, .3 + dy, 6.75), .06, p) for dx in (-.6, .6) for dy in (-.6, .6)]; bubut([(0, 1.0), (1.35, .0), (1.3, -.06), (0, .9)], a, (-4.4, .3, 6.7), seg=4, a0=pi / 4, a1=2 * pi + pi / 4, sudut=20); [antara((-5, .3 + dy, 5.75), (-3.8, .3 + dy, 5.75), .04, p) for dy in (-.6, .6)]; antara((-3.8, -.3, 5.75), (-3.8, .9, 5.75), .04, p)
    _anak(-3.35, -.35, 5.0, .27, 0, dict(leher=(.05, 2.0), siku=((.55, 1.75), (.5, 1.7)), tangan=((.75, 2.55), (.72, 2.5)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#e8562c')
    _perahu(4.6, .4, .3, 2.3, .8, '#d9493a', 2); antara((4.6, .4, .1), (4.6, .4, 2.3), .035, p); jala('layar perahu', [(4.66, .4, 2.25), (4.66, .4, .62), (5.75, .73, .7)], [(0, 1, 2)], mat('layar putih', '#fffdf5', .8, pijar=.1), halus=False)
    _perahu(14, 16, -.4, 2.6, .9, '#2f62d9', 2); [lembar(lambda u, v, k=k: (-20 + 170 * u, 120 + 14 * k + v * 5, -1 + v * (5 + 6 * k) * max(.05, .45 + .6 * noise.noise(Vector((u * 5 + k * 5, k, 0))))), 160, 3, mat(f'pulau {k}', w, .95)) for k, w in enumerate(('#7fa89a', '#a9c3c6'))]
    _siang((-.45, .65, -.7), 3.3); kamera((-.3, -16.2, 8.2), (.2, 0, 3.7), 38); return dict(terang=.1)
def m10t_tebing_samping():
    """Tebing dari samping, 360 x 240: puncaknya di (52, 72), permukaan laut di y = 192. Satu meter = 2 satuan."""
    H = 240; f = lambda P, w, k: jala('latar', [(x / 10 - 18, 6 - .1 * k, (H / 2 - y) / 10) for x, y in P], [tuple(range(len(P)))], pijar('latar' + w, w, 1), halus=False)
    for i in range(40): f([(0, 5 * i), (360, 5 * i), (360, 5 * i + 5.2), (0, 5 * i + 5.2)], campur('#7db8ee', '#f2f7fa', min(1, i / 36)), 0)
    f([(150, 196)] + [(150 + 4 * i, 188 - 12 * max(0, .35 + noise.noise(Vector((i * .09, 3, 1))))) for i in range(54)] + [(366, 196)], '#a3c3cc', 1); [f([(x + r * 1.25 * cos(a), y + r * .72 * sin(a)) for a in [-2 * pi * i / 32 for i in range(32)]], '#f9fcfe', 3) for x, y, r in ((226, 36, 14), (246, 30, 18), (268, 37, 13))]
    b = mat('batu', '#b59c7c', .9, benjol=.8, frek=1.1, jarak=.5, ragam=.6, gelap='#7f6b54'); z = lambda y: (H / 2 - y) / 10; X = lambda x: x / 10 - 18
    P = [(-14, 245), (-14, 74), (52, 74), (54, 92), (50, 112), (56, 134), (52, 156), (58, 176), (56, 200), (62, 245)]; profil([(X(x), z(y)) for x, y in P[::-1]], 6, b, .5, .12); profil([(X(x), z(y)) for x, y in ((-14, 80), (53, 80), (53, 72), (-14, 72))], 6.3, mat('rumput', '#86b85c', .95, ragam=.4), .5, .1)
    kubus((40, 9, 6), (6, 0, z(192) - 3), mat('laut', '#2f8db5', .15, lapis=.7, benjol=.3, frek=1.2, ragam=.25, gelap='#25769d'), .1); _anak(X(46), -1.2, z(72), .34, 0, dict(leher=(.05, 2.0), siku=((.5, 1.7), (.5, 1.6)), tangan=((.75, 2.5), (.72, 2.45)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#e8562c')
    langit([(-1, '#dfe6ee'), (1, '#ffffff')], .8); matahari((.4, .6, -.8), 2.4, '#fff3e0', 4); kamera_datar(36, 0); return dict(terang=0, kontras='AgX - Base Contrast')
def m10t_perahu():
    """Perahu layar untuk alat, 44 x 40; garis airnya di (22, 32)."""
    with Kumpul() as g: _perahu(0, 0, 0, 3.8, 1.3, '#d9493a', 0)
    for o in g.isi:
        if o.parent is None: o.location.z = -1.3
    m = kayu('tiang', '#c8965c', '#8d6035', 1, 'Z'); antara((-.1, 0, -1.2), (-.1, 0, 1.8), .06, m); jala('layar', [(.02, 0, 1.75), (.02, 0, -.45), (1.45, 0, -.4)], [(0, 1, 2)], mat('layar putih', '#fffdf5', .8, pijar=.15), halus=False); jala('layar2', [(-.2, 0, 1.4), (-.2, 0, -.45), (-1.2, 0, -.42)], [(0, 1, 2)], mat('layar jingga', '#f5b82e', .8, pijar=.1), halus=False); return _selesai(4.4, 4)

# ---------- pelajaran 7: sungai ----------
def m10t_sungai():
    """Sungai lebar dengan satu pohon besar di seberang, tepat berhadapan dengan sebuah patok."""
    air = lambda x, y: -.35 + .03 * noise.noise(Vector((x * 1.1, y * 1.6, 0))); lembar(lambda u, v: (-30 + 60 * u, -1.6 + 8.4 * v, air(-30 + 60 * u, -1.6 + 8.4 * v)), 500, 120, mat('sungai', '#3d9cc4', .1, lapis=.5, ragam=.2, gelap='#2d83aa', frek=.8))
    g = mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1); s = mat('pasir', '#e3cf9c', .95, benjol=.3, frek=10)
    for y0, y1, t in ((-1.2, -30, 1), (6.4, 80, -1)):
        e = lambda x, y0=y0: y0 + .22 * noise.noise(Vector((x * .5, y0, 0))); T = [(-60 + i, e(-60 + i)) for i in range(121)]; Q = T + [(60, y1), (-60, y1)]; lempeng(Q if t < 0 else Q[::-1], .5, g, (0, 0, -.26), tumpul=.03); lempeng([(x, y + .4 * t) for x, y in T] + [(x, y - .2 * t) for x, y in T[::-1]], .5, s, (0, 0, -.32), tumpul=.03)
    pohon(-2.6, 7.6, 0, 1.55, '#4f9a45'); m = mat('patok', '#d9493a', .5); antara((-2.6, -1.75, 0), (-2.6, -1.75, 1.0), .05, m); jala('bendera', [(-2.6, -1.75, 1.0), (-2.6, -1.75, .66), (-2.1, -1.75, .83)], [(0, 1, 2)], m, halus=False)
    _anak(2.3, -2.2, 0, .36, 2.2, dict(leher=(.05, 2.0), siku=((.55, 1.65), (.05, 1.0)), tangan=((1.25, 2.0), (.3, .4)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#f0b429')
    pipa([(-2.6, -1.95, .04), (0, -2.05, .03), (2.0, -2.3, .04)], .02, mat('tali', '#fdf6e3', .7)); random.seed(6)
    for x, y, r in ((-6.2, 8.5, .7), (3.5, 8.2, .8), (6.8, 9, .9), (-9.5, 9.4, 1)): _semak(x, y, r)
    for _ in range(26): x, y = random.uniform(-14, 14), random.choice((-1.5, 6.6)); bola(random.uniform(.1, .26), (x, y + random.uniform(-.1, .2), -.04), mat('batu sungai', '#b9b3a8', .85, ragam=.3), (1.3, 1, .7), 20, goyang=.15)
    _helai(-10, 10, -7, -1.9, 10000); _helai(-13, 13, 7, 11, 5000, 'helai2'); [pohon(x, 15 + (x % 4), 0, 1.9) for x in (-19, -12.5, 6, 12, 19)]; [cemara(x, 30, 0, 9) for x in range(-34, 36, 7)]
    _siang((.5, .5, -.75), 3.2); kamera((1.2, -10.8, 5.0), (-.1, 1.6, .75), 38); return dict(terang=.1)
def m10t_sungai_atas():
    """Sungai dari atas, 360 x 220; airnya antara y = 52 dan y = 152 (30 m), pohonnya di (52, 40)."""
    r = mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2); kubus((36, 22, .2), (0, 0, -.5), mat('air', '#4f9fd8', .12, lapis=1, benjol=.35, frek=3, jarak=.05, ragam=.25), 0)
    for t, y in ((1, 5.8), (-1, -4.2)): T = [(-18 + .5 * i, y + (.10 * sin(i * .9) + .06 * sin(i * 2.3)) * t) for i in range(73)]; lempeng((T + [(18, 12.5 * t), (-18, 12.5 * t)])[::-t], .5, r, (0, 0, -.2), tumpul=.02); lempeng((T + [(p, q + .4 * t) for p, q in T[::-1]])[::-t], .5, mat('pasir', '#e3cf9c', .95), (0, 0, -.185), tumpul=.02)
    d = mat('daun', '#4f9147', .85, benjol=.7, frek=4, jarak=.15, ragam=.6); [bola(q, (x, y, 1), d, (1, 1, .9), 32, goyang=.25) for x, y, q in ((-12.8, 7.0, 1.25), (-7.4, 9.6, .8), (-1.4, 9.9, 1), (5.6, 9.2, .8), (11.4, 10, 1.1), (16.2, 8.6, .95), (-16.8, 9.8, .8), (16.6, -9.8, .9), (-17, -9.8, .9))]
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.5, -.55, -1), 2.6, '#fff0da', 4); kamera_datar(36, 90); return {}
def _tugu(T, m2='#e2dccf'):
    """Tugu setinggi T di titik nol, alasnya di z = 0."""
    a, b = mat('tugu', '#f2ede2', .55, benjol=.15, frek=4), mat('alas tugu', m2, .7, benjol=.2, frek=4); k = T / 20; [kubus((u * k, u * k, .7 * k), (0, 0, (.35 + .7 * i) * k), b, .08 * k) for i, u in enumerate((8, 6.6, 5.2))]
    bubut([(0, 2.0 * k), (1.75 * k, 2.0 * k), (1.15 * k, 6 * k), (.95 * k, 15.5 * k), (1.7 * k, 16.1 * k), (1.8 * k, 16.6 * k), (0, 16.6 * k)], a, seg=8, sudut=20); bubut([(0, 16.6 * k), (.95 * k, 16.7 * k), (1.15 * k, 17.6 * k), (.7 * k, 18.8 * k), (0, 20 * k)], mat('emas', '#e8b63a', .25, logam=1), seg=40)
def m10t_tugu():
    """Tugu untuk alat, 90 x 210: alasnya di (45, 205), puncaknya di (45, 5)."""
    with Kumpul() as g: _tugu(20)
    induk(g.isi, (0, 0, -10), (0, 0, .4)); return _selesai(21, 0)
def m10t_gedung():
    """Gedung untuk alat, 110 x 170: alasnya di (55, 165), atapnya di y = 5."""
    m = mat('gedung', '#dfe5ec', .7); kubus((9, 6, 16), (0, 0, 0), m, .08); kubus((9.5, 6.4, .5), (0, 0, 7.75), mat('atap gedung', '#5d6f8c', .6), .08); kubus((9.5, 6.4, .8), (0, 0, -7.6), mat('kaki gedung', '#8d95a5', .7), .06); k = mat('kaca gedung', '#6fb0d8', .1, lapis=.9)
    for i in range(6):
        for j in range(4): kubus((1.35, .3, 1.35), (-3.15 + 2.1 * j, -3.0, 6.1 - 2.05 * i), k, .04)
    kubus((2.4, .4, 2.0), (0, -3.05, -6.5), mat('pintu gedung', '#3a4a63', .2, lapis=.8), .05); return _selesai(17, 0)

# ---------- pelajaran 8: klinometer ----------
def _klino(tali=0):
    """Klinometer kardus di bidang xz: sedotan di atas, busur setengah lingkaran di bawahnya. Pusat busur di titik nol."""
    kd = mat('kardus', '#d2a56d', .85, benjol=.1, frek=20); kubus((13, .25, 7.0), (0, .35, -2.6), kd, .1); b = mat('busur', '#f7f4ea', .4, lapis=.5)
    profil([(5.6 * cos(a), 5.6 * sin(a)) for a in [-pi * i / 60 for i in range(61)]], .14, b, .1, .02); g = mat('garis busur', '#38445c', .7)
    for i in range(0, 181, 5): a = -rad(i); p = 5.5; q = 4.7 if i % 30 == 0 else 5.0 if i % 10 == 0 else 5.2; kubus((p - q, .05, .07 if i % 30 else .12), ((p + q) / 2 * cos(a), .02, (p + q) / 2 * sin(a)), g, 0, (0, -a, 0))
    s = mat('sedotan', '#e8562c', .35, lapis=.6); bubut([(.24, 0), (.32, 0), (.32, 14), (.24, 14), (.24, 0)], s, (-7, .1, .55), rot=(0, pi / 2, 0)); [kubus((.7, .1, 1.1), (x, -.05, .5), mat('selotip', '#e9f2f7', .3, lapis=.6, alfa=.7), .02) for x in (-4.6, 4.6)]; silinder(.16, .3, (0, .1, 0), mat('paku payung', '#c9ced8', .25, logam=1), .04, (pi / 2, 0, 0))
def m10t_klinometer():
    """Klinometer buatan sendiri berdiri di meja, dengan benang dan pemberat."""
    with Kumpul() as g: _klino()
    q = .34; induk(g.isi, (-.6, 0, 3.35), (0, -q, -.12), .62); r = Matrix.Rotation(-.12, 3, 'Z'); P = Vector((-.6, 0, 3.35)) + r @ Vector((0, -.2, 0)); pipa([tuple(P), tuple(P - Vector((0, 0, 2.9)))], .02, mat('benang', '#f6f1e6', .6, pijar=.1), jenis='POLY'); cakram(P.x, P.y - .06, P.z - 3.05, .24, .1, mat('koin', '#d8b04a', .28, logam=1), .02)
    m = kayu('dudukan', '#b98552', '#7f5530', 1, 'X'); kubus((2.6, 1.5, .25), (-.6, .7, .125), m, .04); kubus((.35, .35, 3.4), (-.6, .62, 1.8), m, .04)
    bubut([(0, 0), (.62, 0), (.62, .5), (.2, .5), (.2, .06), (0, .06)], mat('selotip gulung', '#cfe3ee', .25, lapis=.8, alfa=.85), (4.3, -.7, 0)); _pensil((3.0, 1.6, .12), (6.0, 2.4, .12)); G = mat('gulungan', '#f0ece0', .7); silinder(.5, 1.1, (4.9, 1.0, 0), G, .06); pipa([(4.9 + .52 * cos(a), 1.0 + .52 * sin(a), .2 + .012 * i) for i, a in enumerate([i * .5 for i in range(60)])], .035, mat('benang2', '#d9493a', .7))
    with Kumpul() as g: kubus((3.0, 4.0, .12), (0, 0, .06), mat('kertas', '#fffdf5', .9), .02); [kubus((2.4, .02, .005), (0, 1.5 - .36 * i, .125), mat('garis kertas', '#bcd0ea', .9), 0) for i in range(9)]
    induk(g.isi, (-5.3, -.3, 0), (0, 0, .25)); _meja_studio('#d8c3a2', '#bfa277'); lampu((0, -9, 5), 260, 5, '#ffffff', (0, 0, 2.5)); kubus((60, .3, 30), (0, 9, 10), mat('dinding', '#dbe6ea', .95), 0); kamera((.7, -13.6, 5.2), (.2, 0, 2.55), 41); return dict(terang=.1)
def m10t_klinometer_alat():
    """Klinometer untuk alat, 150 x 150; pusat busurnya tepat di tengah, sedotannya di atas."""
    _klino(); return _selesai(15, 0)

# ---------- pelajaran 9: kincir ----------
def _roda(r, m, m2, n=12, y=(-.5, .5), tebal=.09):
    for yy in y:
        for q, t in ((1, 1), (.82, .7)): pipa([(r * q * cos(2 * pi * i / 64), yy, r * q * sin(2 * pi * i / 64)) for i in range(64)], tebal * t, m, True, 'POLY')
        for i in range(n): a = 2 * pi * i / n; antara((0, yy, 0), (r * cos(a), yy, r * sin(a)), tebal * .6, m2); b = a + pi / n; antara((r * .82 * cos(a), yy, r * .82 * sin(a)), (r * cos(b), yy, r * sin(b)), tebal * .4, m); antara((r * .82 * cos(a + 2 * pi / n), yy, r * .82 * sin(a + 2 * pi / n)), (r * cos(b), yy, r * sin(b)), tebal * .4, m)
    for i in range(n): a = 2 * pi * i / n; antara((r * cos(a), y[0], r * sin(a)), (r * cos(a), y[-1] + .01, r * sin(a)), tebal * .7, m2)
def _kabin(x, y, z, w, s=1):
    with Kumpul() as g:
        c = mat('kabin' + w, w, .35, lapis=.7); bubut([(0, -1.25), (.45, -1.25), (.66, -1.05), (.7, -.62), (.64, -.62), (.6, -1.0), (0, -1.1)], c, seg=32); bubut([(0, -.02), (.3, -.06), (.76, -.26), (.76, -.31), (0, -.2)], c, seg=32); [antara((.62 * cos(a), .62 * sin(a), -.65), (.62 * cos(a), .62 * sin(a), -.27), .03, mat('tiang kabin', '#ffffff', .4)) for a in (pi / 4, 3 * pi / 4, 5 * pi / 4, 7 * pi / 4)]
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def _penyangga(r, m, y=(-.8, .8), kaki=None):
    for yy in y: [antara((s * r * .62, yy * 1.5, -(kaki or r * 1.22)), (0, yy, 0), .02 * r + .05, m) for s in (-1, 1)]
WARNA_KABIN = ('#d9493a', '#f5b82e', '#2f62d9', '#37a06b')
def m10t_kincir():
    """Kincir ria di taman hiburan menjelang sore."""
    r = 4.2; z = 5.5; m, m2 = mat('rangka', '#ffffff', .4, lapis=.4), mat('jari', '#8fb4e8', .4, lapis=.4)
    with Kumpul() as g: _roda(r, m, m2); _penyangga(r, mat('kaki', '#e8562c', .4, lapis=.5), kaki=z); silinder(.42, 2.2, (0, 1.1, 0), mat('poros', '#f5b82e', .35, lapis=.6), .06, (pi / 2, 0, 0)); [_kabin(r * cos(2 * pi * i / 12), 0, r * sin(2 * pi * i / 12), WARNA_KABIN[i % 4], .82) for i in range(12)]
    induk(g.isi, (-1.6, 0, z), (0, 0, .32)); _padang(); lempeng(lingkar(0, -1, 9, ry=5.2), .1, mat('pelataran', '#e6d5b4', .9, benjol=.25, frek=14, ragam=.2), (0, 0, 0), tumpul=.02)
    for x, y, w in ((5.8, 2.6, '#d9493a'), (8.6, 3.6, '#2f62d9')):
        kubus((1.9, 1.5, 1.2), (x, y, .6), mat('kios', '#fdf6e6', .6), .05); kubus((2.1, .4, .12), (x, y - .85, 1.15), kayu('meja kios', '#c98d52', '#965f33'), .03)
        for i in range(12): a = 2 * pi * i / 12; bubut([(0, 1.1), (1.5, 0), (1.5, -.16), (0, .95)], mat('tenda' + (w if i % 2 else '0'), w if i % 2 else '#ffffff', .7), (x, y, 2.2), a, a + pi / 6, 4, tutup=False)
        [antara((x + dx, y - .8, 0), (x + dx, y - .8, 2.25), .05, m) for dx in (-1, 1)]
    _anak(3.6, -2.2, 0, .27, 2.6, baju='#37a06b'); _anak(4.6, -2.0, 0, .3, 2.4, baju='#e07a2a', kuncir=True); _anak(-6.4, -2.4, 0, .28, .4, baju='#8a4fc0'); [_semak(x, y, .8) for x, y in ((-9, 3), (-7.6, 4), (11.4, 4.5))]
    _belakang(16, 9); _siang((.55, .7, -.6), 3.1); kamera((1.6, -19.5, 3.6), (1.0, 0, 5.2), 36); return dict(terang=.1)
def m10t_roda():
    """Roda kincir untuk alat, 200 x 200, jari-jarinya tepat 90, pusatnya di tengah."""
    _roda(9, mat('rangka', '#8fa6c8', .4, lapis=.4), mat('jari', '#c3d0e6', .4, lapis=.4), 12, (0,), .2); silinder(1.0, 1, (0, .5, 0), mat('poros', '#f5b82e', .35, lapis=.6), .1, (pi / 2, 0, 0)); return _selesai(20, 0)
def m10t_kabin():
    """Dua kabin untuk alat, 72 x 36: jingga di kiri dan abu-abu di kanan. Titik gantungnya di (18, 4) dan (54, 4)."""
    _kabin(-1.8, 0, 1.4, '#e8702c', 2.2); _kabin(1.8, 0, 1.4, '#a9b7cf', 2.2); return _selesai(7.2, 0)

# ---------- pelajaran 10: Pythagoras dengan ubin ----------
def m10t_pythagoras():
    """Segitiga siku-siku dengan tiga kotak persegi berisi manik-manik; isi dua kotak kecil sama dengan isi kotak besar."""
    a, b = 1.8, 2.4; c = 3.0; tepi, dasar = kayu('bingkai', '#c98d52', '#965f33', 1, 'X', .45, .3), mat('alas kotak', '#fbf4e4', .8); random.seed(5)
    def kotak(p, q, w):
        """Kotak persegi di sisi luar garis p ke q (kirinya), diisi manik berwarna w."""
        p, q = Vector((*p, 0)), Vector((*q, 0)); u = (q - p).normalized(); s = (q - p).length; n = Vector((-u.y, u.x, 0)); r = math.atan2(u.y, u.x); T = lambda i, j, z=0: tuple(p + u * i + n * j + Vector((0, 0, z)))
        kubus((s, s, .08), T(s / 2, s / 2, .04), dasar, .01, (0, 0, r)); [kubus((s + .12, .12, .42), T(s / 2, j, .21), tepi, .03, (0, 0, r)) for j in (0, s)]; [kubus((.12, s + .12, .42), T(i, s / 2, .21), tepi, .03, (0, 0, r)) for i in (0, s)]; k = round(s / .3)
        for i in range(k):
            for j in range(k): bola(.135, T((i + .5) * .3, (j + .5) * .3, .215), mat('manik' + w[(i * 7 + j * 3) % len(w)], w[(i * 7 + j * 3) % len(w)], .25, lapis=.8), seg=24)
    A, B, C = (-1.5, -.7), (-1.5 + b, -.7), (-1.5 + b, -.7 + a)
    with Kumpul() as g:
        lempeng([(A[0] + .1, A[1] + .06), (B[0] - .06, B[1] + .06), (C[0] - .06, C[1] - .12)], .3, mat('segitiga', '#37a06b', .4, lapis=.5), (0, 0, .15)); kotak(B, A, ('#f0a02e', '#f6bd62')); kotak(C, B, ('#d9493a', '#e8796c')); kotak(A, C, ('#2f62d9', '#6f95ee'))
    induk(g.isi, (.1, .1, 0), (0, 0, .0)); [bola(.135, (x, y, .135), mat('manik' + w, w, .25, lapis=.8), seg=24) for x, y, w in ((-4.6, 1.2, '#2f62d9'), (-4.1, .7, '#f0a02e'), (4.3, -2.2, '#d9493a'), (4.7, -1.6, '#2f62d9'), (-4.4, -1.8, '#d9493a'))]; wadah(.62, .5, .05, mat('mangkuk', '#e9edf4', .3, lapis=.7), (4.7, 1.9, 0), bulat=.25); [bola(.135, (4.7 + random.uniform(-.38, .38), 1.9 + random.uniform(-.38, .38), .3 + random.uniform(0, .25)), mat('manik' + w, w, .25, lapis=.8), seg=20) for w in ('#2f62d9', '#f0a02e', '#d9493a') * 9]
    _meja_studio('#dcc3a0', '#c0a075'); kamera((.2, -7.9, 9.0), (0, -.05, 0), 40); return dict(terang=.1)

# ---------- pelajaran 6 dan 8: pengamat ----------
INTIP = dict(leher=(-.02, 2.0), siku=((.6, 1.75), (.55, 1.6)), tangan=((.8, 2.72), (.74, 2.6)), lutut=((.12, -1.05), (-.12, -1.05)), kaki=((.12, -2.1), (-.22, -2.1)), tunduk=-.02)
def m10t_anak():
    """Pengamat untuk alat, 40 x 60: telapak kakinya di y = 59, matanya di (26, 8)."""
    _anak(0, 0, -2.9, .983, 0, INTIP, baju='#e8562c'); return _selesai(6, 0)
def m10t_tinggi_mata():
    """Pengamat dan pohon, 360 x 210. Satu meter = 30 satuan: tanah di y = 190, mata di (76, 145), puncak pohon di (270, 40)."""
    H = 210; x, z = _di(70, 190, H); _anak(x, -1, z, .87, 0, INTIP, baju='#e8562c'); x = _di(270, 0, H)[0]; k = 15 / 3.18; antara((x, 0, z), (x, 0, z + 1.5 * k), .15 * k, mat('batang', '#7a5638', .8, benjol=.4, frek=3), .1 * k); d = mat('daun', '#5f9a4a', .85, benjol=.8, frek=1.4, jarak=.4, ragam=.7, frek2=.5)
    for dx, dy, dz, r in ((0, 0, 2.05, .85), (.5, .1, 1.75, .56), (-.5, -.1, 1.8, .6), (.05, -.2, 2.62, .56)): bola(r * k, (x + dx * k, dy * k, z + dz * k), d, goyang=.1, frek=2.4, seg=64)
    kubus((35.6, 7, .8), (0, .5, z - .42), mat('tanah', '#86b85c', .95, ragam=.45, gelap='#699c43', frek=1.6), .25); return _selesai(36, 0)
