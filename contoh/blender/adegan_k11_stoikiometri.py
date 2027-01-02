"""Kimia Kelas 11 bab 3, Stoikiometri. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom sama dengan bab Kimia lain."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_gerak import _selesai
from adegan_kuadrat import _dalam, _meja_studio

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, w='#2b2f38', rot=(pi / 2, 0, 0), tebal=.003, **o): return _teks(isi, ukuran, pos, mat('tulis' + w, w, .6), rot, tebal, huruf=HURUF, **o)

# ---------- benda yang dipakai berulang ----------
ATOM = {'H': ('#f2f4f8', .42), 'O': ('#d9302c', .62), 'C': ('#33373f', .66), 'N': ('#3a62d8', .64), 'Cl': ('#3fa34d', .78), 'S': ('#e8c22a', .8), 'Na': ('#8a55c8', .84)}
def _atom(a, p, s=1): w, r = ATOM[a]; return bola(r * s, p, mat('atom' + a, w, .22, lapis=.8), seg=48)
def _baja(w='#c6ccd6', kasar=.22): return mat('baja' + w, w, kasar, logam=1)
def _kartu(x, y, isi, u=.5, z=0, w='#fffaf0', putar=0, warna_='#7a3a1e', miring=-.18):
    """Kartu kecil yang berdiri miring di meja, bertulisan."""
    baris = isi.split('\n'); lebar = max(len(b) for b in baris) * u * .68 + .5; t = len(baris) * u * 1.3 + .42
    with Kumpul() as g:
        kubus((lebar, .06, t), (0, 0, t / 2), mat('kartu' + w, w, .85), .03); [tulis(b, u, (0, -.04, t - .21 - u * 1.3 * (i + .5)), warna_) for i, b in enumerate(baris)]
    return induk(g.isi, (x, y, z + .02), (miring, 0, putar))
def _mangkuk(x, y, r, w, z=0):
    """Mangkuk keramik setinggi .75 r; isinya ditaruh kira-kira setinggi .5 r."""
    h = .75 * r; luar = [(0, .06 * r), (.4 * r, .06 * r), (.42 * r, 0), (.52 * r, 0), (.56 * r, .09 * r)] + [(r * (.56 + .44 * sin(pi / 2 * i / 10)), .09 * r + (h - .09 * r) * (1 - cos(pi / 2 * i / 10))) for i in range(1, 11)]
    dalam = [(r * .97, h * 1.02), (r * .92, h * .98)] + [(r * (.5 + .42 * sin(pi / 2 * (10 - i) / 10)), h * .97 * (1 - cos(pi / 2 * (10 - i) / 10)) * .9 + .16 * r) for i in range(1, 11)] + [(0, .16 * r)]
    return bubut(luar + dalam, mat('keramik' + w, w, .22, lapis=.8), (x, y, z), seg=112)

# ---------- pelajaran 1: resep kue pancong ----------
def _kue(x, y, z, r=1.12, t=.56, rot=(0, 0, 0), s=1):
    """Kue pancong berbentuk setengah lingkaran, sisi datarnya di atas. Pusatnya di tengah sisi datar itu."""
    c, k = mat('kue lengkung', '#e2ab5c', .8, benjol=.5, frek=9, ragam=.6, gelap='#b06f2c', frek2=2.2), mat('kue datar', '#f6ead0', .9, benjol=.8, frek=26, ragam=.35, gelap='#dcb878', frek2=5)
    with Kumpul() as g:
        silinder(r, t, (0, t / 2, 0), c, .1, (pi / 2, 0, 0), 56, pi, 2 * pi); kubus((2 * r - .05, t - .06, .09), (0, 0, .0), k, .04)
    return induk(g.isi, (x, y, z), rot, s)
def _kelapa(x, y, z, r, n=260, benih=3, tinggi=.55, panjang=.26):
    a = random.Random(benih); m = mat('kelapa parut', '#fdfcf6', .7, sss=.15)
    for _ in range(n):
        q, d = a.uniform(0, 2 * pi), r * a.random() ** .5; h = tinggi * r * (1 - (d / r) ** 2) * a.uniform(.75, 1.05); u = Vector((a.gauss(0, 1), a.gauss(0, 1), a.gauss(0, .45))).normalized() * panjang * a.uniform(.6, 1.1); p = Vector((x + d * cos(q), y + d * sin(q), z + h)); kubus((panjang * a.uniform(.8, 1.3), .05, .028), p, m, .01, tuple(a.uniform(-.5, .5) for _ in range(2)) + (a.uniform(0, 3.1),), 1)
    bola(1, (x, y, z), m, (r * .98, r * .98, tinggi * r * .86), 48, goyang=.1, frek=5)
def _teko(x, y, isi='#fbfaf3', h=2.5, r=1.0, penuh=.72):
    """Teko ukur kaca berisi cairan."""
    k = kaca_jernih('kaca teko', '#9cc3d4', .5); wadah(r, h, .07, k, (x, y, 0), bulat=.2, bibir=.08); bubut([(0, .1), (r - .25, .1), (r - .1, .25), (r - .1, h * penuh), (0, h * penuh)], mat('isi teko' + isi, isi, .35, lapis=.4, sss=.1), (x, y, 0)); pipa([(x + r - .03, y, h * .84), (x + r + .62, y, h * .82), (x + r + .66, y, h * .3), (x + r - .03, y, h * .24)], .1, k)
    [kubus((.3 if i % 2 else .46, .02, .035), (x - .28 + (.08 if i % 2 else 0), y - r - .005, h * (.18 + .13 * i)), mat('garis teko', '#d9493a', .6), 0) for i in range(6)]
def k11s_pancong():
    """Cetakan besi berisi kue pancong, dikelilingi tepung beras, santan, dan kelapa parut dengan takarannya."""
    b = mat('besi cor', '#2b2d33', .5, logam=.55, benjol=.35, frek=24, jarak=.01); x0, y0, n, u = -3.55, -.1, 7, .8
    kubus((5.9, 6.1, .5), (x0, y0, .32), b, .14); kubus((6.0, 6.2, .16), (x0, y0, .6), b, .07); [kubus((.24, 6.0, .2), (x0 + dx, y0, .7), b, .07) for dx in (-2.8, 0, 2.8)]; [kubus((5.8, .15, .2), (x0, y0 - n * u / 2 + u * j, .7), b, .06) for j in range(n + 1)]; [pipa([(x0 + s * 2.95, y0 - .7, .55), (x0 + s * 3.6, y0 - .6, .62), (x0 + s * 3.6, y0 + .6, .62), (x0 + s * 2.95, y0 + .7, .55)], .13, b) for s in (-1, 1)]
    for i in (0, 1):
        for j in range(n):
            if (i, j) not in ((1, 0), (1, 1)): _kue(x0 - 1.4 + 2.8 * i, y0 - n * u / 2 + u * (j + .5), .76, 1.2, .56)
    p = mat('piring', '#f6f2e8', .25, lapis=.7); bubut([(0, .04), (1.3, .04), (2.0, .2), (2.3, .36), (2.25, .41), (1.9, .27), (1.25, .12), (0, .12)], p, (2.4, -2.35, 0)); lembar(lambda q, v: (2.4 + 1.75 * cos(2 * pi * q) * v, -2.35 + 1.75 * sin(2 * pi * q) * v, .17 + .05 * v * sin(9 * pi * q)), 60, 6, mat('daun pisang', '#3f8f43', .45, lapis=.5, benjol=.2, frek=30))
    [_kue(2.4 + dx, -2.35 + dy, .62 + .1 * i, 1.12, .5, (rad(-62), 0, q)) for i, (dx, dy, q) in enumerate(((-.55, .75, .15), (.35, .25, -.1), (-.35, -.3, .12), (.45, -.8, -.12)))]; a = random.Random(4); g = mat('gula tabur', '#ffffff', .3, lapis=.6); [kubus((.05,) * 3, (2.4 + a.gauss(0, .7), -2.3 + a.gauss(0, .7), 1.0 + a.uniform(-.3, .25)), g, .008, seg=1) for _ in range(80)]
    _mangkuk(1.5, 2.0, 1.3, '#4f86c0'); bola(1, (1.5, 2.0, .62), mat('tepung', '#fbfbf8', .95, benjol=.5, frek=18), (1.16, 1.16, .55), 64, goyang=.12, frek=3); _kartu(1.5, .38, '300 g', .46)
    _teko(5.0, 2.1); _kartu(5.0, .6, '800 mL', .46); _mangkuk(5.6, -1.5, 1.3, '#d9694a'); _kelapa(5.6, -1.5, .62, 1.12); _kartu(5.6, -3.05, '400 g', .46)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja pancong', '#c98f58', '#94602f', .5, 'X', .45, .3), .05); layar('#e9d3b0', 40, 10, 20, 3, -.2, mat('dinding pancong', '#e8cfa8', .95)); _dalam(); lampu((-7, -6, 10), 1250, 3.4, '#ffeccb', (0, 0, .5)); lampu((8, -5, 7), 330, 5, '#dbe8ff', (1, 0, .5)); lampu((1, 7, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((.3, -13.9, 9.9), (.45, -.35, .3), 38); return dict(terang=.08)
def k11s_bahan_pancong():
    """Empat sel 6 x 6: semangkuk tepung, teko santan, semangkuk kelapa parut, dan sepotong kue."""
    _mangkuk(-9, 0, 2.5, '#4f86c0', -2.2); bola(1, (-9, 0, -.9), mat('tepung', '#fbfbf8', .95, benjol=.5, frek=18), (2.2, 2.2, 1.3), 64, goyang=.12, frek=3)
    with Kumpul() as g: _teko(0, 0, h=2.5, r=.95)
    induk(g.isi, (-3.3, 0, -2.4), (0, 0, 0), 1.95); _mangkuk(3, 0, 2.5, '#d9694a', -2.2); _kelapa(3, 0, -.9, 2.15, 240, 3, .6, .5); _kue(9, 0, .9, 2.6, 1.2, (rad(-26), 0, .2)); return _selesai(24, 14)

# ---------- pelajaran 2: api biru dan api jingga ----------
def _tungku(x, biru):
    h, k = mat('besi kompor', '#2b2e36', .55, logam=.4), mat('kuningan kompor', '#c9a04c', .3, logam=1); silinder(2.4, .12, (x, 0, 0), mat('alas kompor', '#8d949f', .25, logam=1), .05); silinder(1.15, .42, (x, 0, .1), k, .06); silinder(1.0, .14, (x, 0, .5), h, .05)
    for i in range(4): q = pi / 4 + i * pi / 2; kubus((1.5, .17, .17), (x + 2.05 * cos(q), 2.05 * sin(q), 1.5), h, .04, (0, 0, q)); kubus((.17, .17, 1.5), (x + 2.75 * cos(q), 2.75 * sin(q), .75), h, .04, (0, 0, q))
    a = random.Random(5)
    if biru:
        luar, dalam = nyala_bahan('api biru', '#2f7dff', 5, .85, 1.1, False), nyala_bahan('api biru dalam', '#9fd8ff', 7, .8, 1.2)
        for i in range(30):
            q = 2 * pi * i / 30; t = 1.15 + .14 * sin(i * 2.4); P = [(0, 0), (.1, .05), (.14, .22 * t), (.115, .5 * t), (.055, .78 * t), (0, t)]
            for m, u in ((luar, 1), (dalam, .55)): o = bubut([(r * u, z * u) for r, z in P], m, (x + 1.12 * cos(q), 1.12 * sin(q), .42), seg=16, rot=(0, .72, q)); o.visible_shadow = False
        titik((x, 0, 1.0), 120, '#5f9bff', .5)
    else:
        luar, dalam = nyala_bahan('api jingga', '#ff8a1a', 3.2, .8, 1.2, True, '#ff4a10'), nyala_bahan('api kuning', '#ffd95a', 4.2, .75, 1.4, True, '#ffa62a')
        for i in range(17):
            q, d, t = 2 * pi * i / 17 + a.uniform(-.15, .15), a.uniform(.7, 1.15), a.uniform(1.25, 2.1); r = a.uniform(.2, .3); P = [(r * sin(pi * (j / 14) ** .6) ** .9 * (1 - .3 * j / 14), t * j / 14) for j in range(15)]; P[0], P[-1] = (0, 0), (0, t)
            for m, u in ((luar, 1), (dalam, .6)): o = bubut([(rr * u, z * u) for rr, z in P], m, (x + d * cos(q), d * sin(q), .45), seg=18, rot=(0, a.uniform(.2, .75), q), sudut=0); o.visible_shadow = False
        titik((x, 0, 1.2), 190, '#ff9a3a', .6)
    zp = 1.62; p = _baja('#d6dbe3', .18) if biru else mat('panci jelaga', '#c3c8d0', .3, logam=1); bubut([(0, .02), (1.75, .02), (2.0, .16), (2.05, .4), (2.05, 2.3), (2.13, 2.36), (2.0, 2.4), (1.95, 2.3), (1.95, .4), (0, .12)], p, (x, 0, zp)); [pipa([(x + s * 2.03, -.45, zp + 1.9), (x + s * 2.55, -.4, zp + 1.92), (x + s * 2.55, .4, zp + 1.92), (x + s * 2.03, .45, zp + 1.9)], .11, h) for s in (-1, 1)]
    if not biru:
        j = mat('jelaga', '#15151a', .95, benjol=.6, frek=14); bubut([(0, 0), (1.76, 0), (2.03, .15), (2.075, .4)] + [(2.075, .4 + .1 * i) for i in range(1, 5)] + [(2.06, .8), (0, .1)], j, (x, 0, zp - .015)); lembar(lambda u, v: (x + 2.085 * cos(2 * pi * u), 2.085 * sin(2 * pi * u), zp + .7 + v * (.42 + .22 * sin(6 * pi * u + .6) + .15 * sin(22 * pi * u) + .09 * sin(58 * pi * u))), 320, 6, j); [kepulan(x + dx, dy, zp + 2.6, 2.6, .26, '#3a3a40', 9, (.2, 0), .3, b) for dx, dy, b in ((-1.9, 0, 1), (1.7, .4, 4))]
def k11s_dua_api():
    """Dua kompor yang sama: api biru di kiri dan pancinya bersih, api jingga di kanan dan pancinya berjelaga."""
    kubus((30, 12, .6), (0, 1, -.3), mat('kaca kompor', '#23262e', .12, lapis=1), .1); u = mat('ubin api', '#d8cfc2', .35, lapis=.5); [kubus((1.52, .2, 1.52), (i * 1.6, 6.4, .75 + j * 1.6), u, .06) for i in range(-11, 12) for j in range(7)]
    _tungku(-3.7, True); _tungku(3.7, False); langit([(-1, '#1c2030'), (0, '#8b97b5'), (1, '#dfe8f7')], .4); lampu((-7, -8, 9), 850, 4, '#fff0d8', (0, 0, 2)); lampu((8, -6, 6), 280, 5, '#cfe0ff', (0, 0, 2)); lampu((0, 5.5, 8), 420, 4, '#ffffff', (0, 0, 4)); kamera((0, -15.8, 4.6), (0, 0, 2.15), 42); return dict(terang=.1)

# ---------- pelajaran 3: pasang, lusin, rim, mol ----------
def _telur(x, y, z, benih=0): a = random.Random(benih); return bola(.36, (x, y, z), mat('telur' + str(benih % 3), ('#e8bd92', '#dba97a', '#f0cda8')[benih % 3], .5, sss=.2), (1, 1, 1.28), rot=(a.uniform(-.1, .1), a.uniform(-.1, .1), 0))
def _sandal(x, y, s, putar, w='#2f7f9c'):
    k, t = mat('sol sandal', '#f4efe4', .8), mat('atas sandal' + w, w, .75, benjol=.2, frek=40); P = [(.62 * sin(q) * (1 + .22 * cos(q)) * (1 if s * sin(q) > 0 else .9), 1.55 * cos(q)) for q in [2 * pi * i / 40 for i in range(40)]]
    with Kumpul() as g:
        for (z0, z1, m, u) in ((0, .2, k, 1), (.2, .32, t, .98)): n = len(P); jala('sol', [(px * u, py * u, z0) for px, py in P] + [(px * u, py * u, z1) for px, py in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, sudut=50)
        r = mat('tali sandal', '#23303f', .5, lapis=.3); [pipa([(0, .95, .3), (q * .25, .75, .62), (q * .56, .1, .55), (q * .62, -.3, .28)], .09, r) for q in (-1, 1)]; bola(.1, (0, .95, .36), r)
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def k11s_lusin():
    """Sepasang sandal, selusin telur, serim kertas, dan gelas kecil berisi satu mol air."""
    _sandal(-6.0, .2, -1, .12); _sandal(-4.55, .1, 1, -.1); _kartu(-5.3, -2.75, '1 pasang\n= 2', .5)
    c = mat('karton telur', '#a9b0b8', .95, benjol=.6, frek=30); kubus((4.4, 1.75, .3), (-1.15, .2, .3), c, .12)
    for i in range(6):
        for j in range(2): xt, yt = -1.15 - 1.8 + .72 * i, .2 - .39 + .78 * j; bubut([(.2, .05), (.3, .05), (.44, .52), (.4, .52), (.28, .12), (.2, .12)], c, (xt, yt, 0), seg=28); _telur(xt, yt, .62, i * 2 + j)
    _kartu(-1.55, -2.6, '1 lusin\n= 12', .5); p = mat('kertas rim', '#fbfbf7', .9); [kubus((2.9, 2.1, .115), (2.95 + random.Random(i).uniform(-.03, .03), .2 + random.Random(i + 9).uniform(-.03, .03), .06 + .12 * i), p, .006, seg=1) for i in range(9)]; b = mat('bungkus rim', '#2f62d9', .4, lapis=.5); kubus((1.5, 2.16, 1.12), (2.95, .2, .55), b, .03); tulis('500', .52, (2.95, .2, 1.125), '#ffffff', (0, 0, 0)); _kartu(2.1, -2.6, '1 rim\n= 500', .5)
    k = kaca_jernih('kaca gelas mol', '#9cc3d4', .55); o = wadah(.78, 1.7, .05, k, (5.85, .2, 0), bibir=.06, bulat=.12); tanpa_bayang(o, bubut([(0, .06), (.66, .06), (.72, .14), (.72, .62), (0, .62)], cairan('air mol', '#7cc6ea', .55, .02), (5.85, .2, 0))); _kartu(5.5, -2.6, '1 mol\n= ?', .5)
    _meja_studio('#e2b985', '#c0935c'); layar('#d6e3e2', 40, 9, 20, 4, -.2, mat('dinding lusin', '#cfdedd', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((.1, -14.6, 8.2), (.1, -.75, .35), 36); return dict(terang=.08)

# ---------- cerita bilangan Avogadro ----------
def _molekul(jenis, pos, rot=(0, 0, 0), s=1):
    """Model bola yang saling menempel; pusatnya di atom tengah. Bidangnya (x, z)."""
    B = {'H2': [('H', -.3, 0), ('H', .3, 0)], 'O2': [('O', -.46, 0), ('O', .46, 0)], 'N2': [('N', -.46, 0), ('N', .46, 0)], 'H2O': [('O', 0, 0), ('H', -.6, -.44), ('H', .6, -.44)], 'CO2': [('C', 0, 0), ('O', -.86, 0), ('O', .86, 0)], 'C2H2': [('C', -.5, 0), ('C', .5, 0), ('H', -1.25, 0), ('H', 1.25, 0)], 'Cl2': [('Cl', -.6, 0), ('Cl', .6, 0)]}[jenis]
    with Kumpul() as g: [_atom(a, (x, 0, z)) for a, x, z in B]
    return induk(g.isi, pos, rot, s)
def _titik_bola(n, r, jarak, benih):
    """n titik acak di dalam bola berjari-jari r yang saling berjauhan paling sedikit sejauh jarak."""
    a = random.Random(benih); P = []
    for _ in range(20000):
        v = Vector((a.uniform(-1, 1), a.uniform(-1, 1), a.uniform(-1, 1)))
        if v.length < 1 and all((v * r - p).length > jarak for p in P): P.append(v * r)
        if len(P) == n: break
    return P
def _pena_bulu(x, y, z, putar=0):
    with Kumpul() as g:
        pipa([(0, 0, 0), (.3, .1, .9), (.9, .3, 2.6)], .03, mat('tangkai bulu', '#f2ead8', .6)); lembar(lambda u, v: (.2 + .85 * u + .35 * (v - .5) * sin(pi * u) ** .6, .08 + .26 * u, .7 + 2.1 * u - .5 * (v - .5) * sin(pi * u) ** .6), 18, 6, mat('bulu', '#f8f4ea', .8), tebal=.01)
    return induk(g.isi, (x, y, z), (0, 0, putar))
def k11s_1811():
    """Dua bola kaca yang sama besar, berisi gas berbeda dengan jumlah molekul yang sama."""
    k = kaca_jernih('kaca bola gas', '#a9c8d6', .7); d = kayu('dudukan bola', '#7a4a28', '#4e2c15', 1); ku = _baja('#c9a04c', .3)
    for x, j, s, b in ((-2.55, 'H2', .56, 3), (2.55, 'O2', .5, 8)):
        o = bola(1.95, (x, 0, 2.75), k, seg=96); tanpa_bayang(o); bubut([(0, 0), (1.2, 0), (1.25, .12), (1.0, .3), (.5, .42), (.4, .6), (.75, .86), (.7, .92), (0, .7)], d, (x, 0, 0)); antara((x, 0, 4.6), (x, 0, 5.1), .22, ku); bola(.27, (x, 0, 5.15), ku); a = random.Random(b)
        [_molekul(j, Vector((x, 0, 2.75)) + p, (a.uniform(0, 3), a.uniform(0, 3), a.uniform(0, 3)), s) for p in _titik_bola(8, 1.5, 1.12, b)]
    p = mat('kertas tua', '#f1e4c4', .95); kubus((2.6, 1.8, .03), (0, -2.5, .02), p, .005, (0, 0, .08)); [kubus((2.0 - (.8 if i == 5 else 0), .03, .006), (-.05 - (.4 if i == 5 else 0) + .02 * i, -2.0 - .19 * i, .04), mat('tinta tua', '#3a2a1c', .9), 0, (0, 0, .08)) for i in range(6)]; _pena_bulu(1.75, -2.6, .1, .3); antara((-4.9, -1.1, 0), (-4.9, -1.1, 1.5), .3, mat('lilin', '#f4ecd6', .5, sss=.4)); bola(.12, (-4.9, -1.1, 1.76), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); titik((-4.9, -1.5, 2.1), 90, '#ffb65a', .1)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#8f5f38', '#5f3b20', .5, 'X', .45, .3), .05); layar('#5b4a3c', 40, 7, 20, 3, -.2, mat('dinding tua', '#7a6450', .95)); langit([(-1, '#3a2c20'), (0, '#c9ad86'), (1, '#efe4cf')], .5); lampu((-6, -6, 9), 950, 3, '#ffe6bf', (0, 0, 2)); lampu((7, -5, 6), 300, 4, '#cddcff', (0, 0, 2)); lampu((0, 5.5, 7), 300, 4, '#ffffff', (0, 0, 3)); kamera((.3, -13.6, 5.2), (0, 0, 2.2), 38); return dict(terang=.12)
def k11s_1865():
    """Papan tulis berisi gambar kapur: gas yang renggang, cairan yang rapat, dan ukuran satu molekul."""
    k = kayu('bingkai papan', '#8a5a34', '#5d3a1e', 1); kubus((9.4, .2, 5.6), (0, .6, 4.1), mat('papan tulis', '#27443c', .9, ragam=.25, gelap='#203a33', frek=2), .02); [kubus(u, p, k, .05) for u, p in (((10.0, .34, .34), (0, .55, 6.95)), ((10.0, .34, .34), (0, .55, 1.25)), ((.33, .33, 5.6), (-4.83, .55, 4.1)), ((.33, .33, 5.6), (4.83, .55, 4.1)), ((9.0, .55, .12), (0, .3, 1.05)))]
    c = mat('kapur tulis', '#f1efe6', .95); w = mat('kapur kuning', '#f2d36a', .95); y = .485; bulat = lambda x, z, r, m=c: pipa([(x + r * cos(q), y, z + r * sin(q)) for q in [2 * pi * i / 20 for i in range(20)]], .022, m, siklik=True, sisi=1)
    a = random.Random(3); garis = lambda P, m=c: pipa([(px, y, pz) for px, pz in P], .024, m, jenis='POLY', sisi=1)
    garis([(-4.2, 2.6), (-4.2, 6.2), (-1.2, 6.2), (-1.2, 2.6), (-4.2, 2.6)]); T = []
    while len(T) < 11:
        q = (a.uniform(-3.95, -1.45), a.uniform(2.85, 5.95))
        if all(math.hypot(q[0] - r[0], q[1] - r[1]) > .62 for r in T): T.append(q)
    [bulat(px, pz, .15) for px, pz in T]; garis([(-.55, 2.6), (-.55, 4.1), (1.25, 4.1), (1.25, 2.6), (-.55, 2.6)]); [bulat(-.33 + .3 * i + .15 * (j % 2), 2.78 + .27 * j, .14) for j in range(4) for i in range(5)]; bulat(3.0, 5.0, .95, w); garis([(2.05, 3.7), (3.95, 3.7)], w); [garis([(px, 3.55), (px, 3.85)], w) for px in (2.05, 3.95)]; tulis('≈ 1 nm', .52, (3.0, y, 3.15), '#f2d36a')
    kubus((11, 2.6, .24), (0, -1.6, 1.0), kayu('meja guru', '#a9703f', '#7a4a26', .7, 'X', .45, .3), .05); [kubus((1.7 - .1 * i, 1.25, .24), (-3.6 + .05 * i, -1.7, 1.24 + .25 * i), mat('buku guru' + str(i), v, .7), .03, (0, 0, .1 - .12 * i)) for i, v in enumerate(('#7a2f2a', '#2f4f6e', '#3f6b46'))]; [antara((3.0 + .45 * i, -2.2 + .2 * i, 1.18), (3.45 + .45 * i, -2.1 + .2 * i, 1.18), .06, c) for i in range(3)]; kubus((1.0, .5, .3), (4.4, -1.4, 1.27), mat('penghapus', '#8a6a4a', .95), .04)
    kubus((40, 30, .3), (0, 3, -.15), kayu('lantai kelas', '#7a5a3c', '#54391f', .4, 'X', .6, .1), .02); kubus((40, .3, 16), (0, 1.4, 8), mat('dinding kelas', '#cdbf9f', .95), 0); langit([(-1, '#4a3c2c'), (0, '#d6c7a6'), (1, '#efe9da')], .5); lampu((-7, -7, 10), 1100, 4, '#fff0d2', (0, 0, 3)); lampu((7, -6, 7), 380, 5, '#dbe6ff', (0, 0, 3)); kamera((0, -14.0, 4.4), (0, 0, 3.55), 39); return dict(terang=.1)
def k11s_1908():
    """Mikroskop kuningan, dan pandangan bundarnya: butiran kuning yang makin jarang ke atas."""
    ku, h = _baja('#cf9a3c', .26), mat('besi mikroskop', '#23252c', .4, lapis=.5); x = -3.1
    with Kumpul() as g:
        kubus((2.6, 2.4, .3), (0, 0, .15), h, .12); kubus((.7, .5, 1.6), (.55, 0, 1.0), h, .12); kubus((2.0, 1.7, .16), (-.35, 0, 1.75), h, .05); silinder(.38, .1, (-.45, 0, 1.83), ku, .02); kubus((1.3, .42, .05), (-.45, 0, 1.88), mat('kaca preparat', '#dff0f4', .05, alfa=.5, lapis=1), .01)
        with Kumpul() as t: antara((0, 0, 2.3), (0, 0, 2.65), .12, ku); antara((0, 0, 2.6), (0, 0, 3.1), .26, ku); antara((0, 0, 3.1), (0, 0, 5.6), .36, ku); antara((0, 0, 5.6), (0, 0, 6.2), .3, h); antara((0, 0, 6.15), (0, 0, 6.35), .4, ku); antara((0, -.36, 4.3), (0, .36, 4.3), .46, h, tumpul=.05)
        induk(t.isi, (-.45, 0, 0)); kubus((.36, .4, 2.6), (.42, 0, 2.9), h, .1); kubus((.9, .36, .4), (0, 0, 4.0), h, .1); [antara((.42, s * .2, 2.4), (.42, s * .75, 2.4), .3, ku, tumpul=.05) for s in (-1, 1)]; silinder(.5, .08, (-.45, 0, .55), _baja('#e8edf4', .05), .02, (rad(-25), 0, 0))
    induk(g.isi, (x, 0, 0), (0, 0, -.35), 1.02); xc, zc, R = 2.6, 3.35, 2.65; silinder(R + .16, .16, (xc, 1.0, zc), h, .05, (pi / 2, 0, 0), 96); silinder(R, .06, (xc, .86, zc), pijar('pandangan', '#e9f1ea', .8), .01, (pi / 2, 0, 0), 96); a = random.Random(6); m = mat('butiran gamboge', '#d99a12', .35, lapis=.6); P = []
    while len(P) < 105:
        px, u = a.uniform(-1, 1) * R, -log_(1 - a.random() * .97) / 3.5; pz = -R + 2 * R * u * 1.55
        if math.hypot(px, pz) < R - .18 and all(math.hypot(px - i, pz - j) > .25 for i, j in P): P.append((px, pz))
    [bola(.105, (xc + px, .76, zc + pz), m, seg=20) for px, pz in P]; kubus((2.2, 1.5, .05), (.3, -2.0, .03), mat('buku catat', '#f3ead2', .95), .01, (0, 0, .2)); [kubus((1.6, .025, .006), (.3 + .03 * i, -1.55 - .16 * i, .06), mat('tinta catat', '#39465a', .9), 0, (0, 0, .2)) for i in range(6)]
    _meja_studio('#a9764a', '#7c5230'); layar('#46525c', 40, 8, 20, 4, -.2, mat('dinding lab lama', '#5d6b74', .95)); lampu((0, 5.5, 8), 380, 4, '#ffffff', (0, 0, 3)); kamera((0, -14.2, 5.0), (.1, 0, 2.75), 38); return dict(terang=.08)
def log_(v): return math.log(max(v, 1e-9))
def k11s_2019():
    """Bola silikon yang mengilap seperti cermin di atas dudukan, di laboratorium pengukuran."""
    bola(2.1, (0, 0, 3.0), mat('silikon', '#b9bfca', .045, logam=1), seg=128); d = mat('dudukan silikon', '#e8ecf2', .35, lapis=.5); [bubut([(0, 0), (.24, 0), (.3, .1), (.16, .3), (.13, 1.05), (.2, 1.2), (0, 1.25)], d, (1.05 * cos(q), 1.05 * sin(q), .3)) for q in (rad(90), rad(210), rad(330))]; silinder(1.9, .3, (0, 0, 0), d, .08); silinder(2.3, .12, (0, 0, -.1), _baja('#8d97a8', .3), .04)
    p = pijar('panel lab', '#dff0ff', 2.4); [kubus((2.6, .1, 5.0), (x, 5.2, 4.2), p, .05) for x in (-6.2, -2.1, 2.1, 6.2)]; [kubus((.12, .16, 5.6), (x, 5.1, 4.2), mat('rangka panel', '#6d7a90', .4, logam=.6), .02) for x in (-8.3, -4.15, 0, 4.15, 8.3)]; [kubus((3.0, .06, 4.0), (s * 7.2, -3.5, 4.0), p, .05, (0, 0, s * 1.1)) for s in (-1, 1)]
    kubus((40, 30, .4), (0, 4, -.3), mat('meja lab putih', '#cfd8e6', .25, lapis=.6), .05); kubus((40, .2, 16), (0, 6, 8), mat('dinding lab baru', '#3d5678', .8), 0); langit([(-1, '#1f2c44'), (0, '#6f8cb5'), (1, '#dfeaf8')], .55); lampu((-6, -7, 9), 700, 3, '#ffffff', (0, 0, 2.5)); lampu((7, -5, 6), 260, 4, '#cfe0ff', (0, 0, 2.5)); kamera((.2, -12.4, 4.9), (0, 0, 2.55), 40); return dict(terang=.05)

# ---------- kubus beras dan benda pembandingnya ----------
def _banyak(induk_v, induk_f, daftar, m, nama='banyak'):
    """Satu jala dari banyak salinan bentuk yang sama; daftar berisi (letak, putaran 3x3)."""
    import numpy as np
    v = np.array(induk_v); V, F = [], []
    for i, (p, r) in enumerate(daftar): V.append(v @ np.array(r).T + np.array(p)); F += [[k + i * len(v) for k in f] for f in induk_f]
    return jala(nama, np.concatenate(V).tolist(), F, m, sudut=180)
def _elipsoid(a, b, c, n=10, k=6):
    v = [(0, 0, c)] + [(a * sin(pi * j / k) * cos(2 * pi * i / n), b * sin(pi * j / k) * sin(2 * pi * i / n), c * cos(pi * j / k)) for j in range(1, k) for i in range(n)] + [(0, 0, -c)]
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(k - 2) for i in range(n)] + [(len(v) - 1, 1 + (k - 2) * n + (i + 1) % n, 1 + (k - 2) * n + i) for i in range(n)]
    return v, f
def _beras(w='#f6efdc'): return mat('beras', w, .38, sss=.12, ragam=.25, gelap='#e6d6b0', frek=.8)
def k11s_kubus_beras():
    """Kubus yang permukaannya butiran beras; rusuknya 7,7 satuan, berdiri menyudut."""
    from mathutils import Euler, Matrix
    a, R, P = 3.85, random.Random(7), []; sisi_ = [Matrix.Identity(3), Matrix(((0, 0, 1), (0, 1, 0), (-1, 0, 0))), Matrix(((1, 0, 0), (0, 0, 1), (0, -1, 0)))]
    kubus((2 * a - .25,) * 3, (0, 0, 0), mat('isi kubus', '#d9c79a', .9), .1, (0, 0, pi / 4)); z45 = Matrix.Rotation(pi / 4, 3, 'Z')
    for t, basis in enumerate((Matrix.Identity(3), Matrix(((0, 0, -1), (0, 1, 0), (1, 0, 0))), Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0))))):
        for _ in range(1050):
            u, v = R.uniform(-a, a), R.uniform(-a, a); q = Matrix.Rotation(R.uniform(0, pi), 3, 'Z') @ Matrix.Rotation(R.uniform(-.35, .35), 3, 'Y'); d = basis @ Vector((u, v, a - .1 + R.uniform(-.1, .06))); P.append((tuple(z45 @ d), [list(r) for r in (z45 @ basis @ q)]))
    _banyak(*_elipsoid(.36, .115, .1), P, _beras(), 'butiran'); return _selesai(12, 20)
def _galon(x, z0, t):
    """Galon air setinggi t, alasnya di z0."""
    k = kaca_jernih('kaca galon', '#5aa7dd', .8); r = t * .275; P = [(0, .0), (r * .9, 0), (r, t * .03)] + [(r * (1 - (.035 if i % 2 else 0)), t * (.06 + .1 * i)) for i in range(8)] + [(r * .98, t * .82), (r * .6, t * .9), (r * .25, t * .94), (r * .24, t * .985)]
    o = bubut(P, k, (x, 0, z0), seg=96); tanpa_bayang(o, bubut([(0, t * .015), (r * .88, t * .015), (r * .95, t * .05), (r * .95, t * .8), (0, t * .8)], cairan('air galon', '#8fd0f2', .5, .02), (x, 0, z0))); silinder(r * .3, t * .05, (x, 0, z0 + t * .955), mat('tutup galon', '#2f62d9', .4, lapis=.5), .05)
def _limas(x, z0, a, z1, b, m, y=0):
    """Badan bersegi empat yang lebarnya berubah dari 2a di z0 menjadi 2b di z1."""
    return jala('limas', [(x + s * w, y + t * w, z) for w, z in ((a, z0), (b, z1)) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m, sudut=20)
def _monas(x, z0, t):
    p = mat('marmer monas', '#e9e6de', .4, lapis=.3); u = t / 13; _limas(x, z0, 3.6 * u, z0 + .3 * u, 3.4 * u, p); _limas(x, z0 + .3 * u, .95 * u, z0 + 1.35 * u, 1.3 * u, p); _limas(x, z0 + 1.35 * u, 1.3 * u, z0 + 1.95 * u, 2.3 * u, p); _limas(x, z0 + 1.95 * u, 2.3 * u, z0 + 2.15 * u, 2.3 * u, p); _limas(x, z0 + 2.15 * u, .8 * u, z0 + 11.2 * u, .36 * u, p); _limas(x, z0 + 11.2 * u, .5 * u, z0 + 11.55 * u, .58 * u, p); _limas(x, z0 + 11.55 * u, .3 * u, z0 + 11.8 * u, .3 * u, p); bola(.5 * u, (x, 0, z0 + 12.25 * u), mat('emas monas', '#f0b429', .25, logam=1), (1, 1, 1.5), goyang=.18, frek=3)
def _iss(x, z):
    """Stasiun luar angkasa yang disederhanakan: rangka panjang, delapan panel surya, dan modul tabung."""
    r, m, s = _baja('#aeb6c4', .35), mat('modul', '#eef0f4', .4, lapis=.3), mat('panel surya', '#c98a2e', .3, logam=.5, lapis=.5); g = mat('garis panel', '#7a4d12', .6)
    with Kumpul() as k:
        kubus((10.4, .34, .34), (0, 0, 0), r, .03)
        for i in (-4.9, -3.5, 3.5, 4.9):
            for t in (-1, 1): kubus((1.05, .05, 3.6), (i, 0, t * 2.2), s, .01); [kubus((1.05, .07, .04), (i, 0, t * (.7 + .5 * j)), g, 0) for j in range(7)]; kubus((.05, .07, 3.6), (i, 0, t * 2.2), g, 0)
        [antara((-1.0, y, z_), (1.4, y, z_), .42, m, tumpul=.1) for y, z_ in ((-.7, -.1),)]; antara((0, -.7, -1.9), (0, -.7, 1.6), .4, m, tumpul=.1); [kubus((.8, .05, 1.7), (a, .1, -1.3), mat('radiator', '#f7f8fb', .5), .01) for a in (-1.9, 1.9)]
    return induk(k.isi, (x, 0, z), (.35, .28, .18), .84)
def k11s_skala():
    """Sembilan sel 12 x 14,4: sebutir beras, uang logam, telur, galon, orang, pohon kelapa, Monas, gunung, dan stasiun luar angkasa."""
    from adegan_gerak import orang, DIAM
    from adegan_energi import _kelapa as nyiur
    from adegan_hayati import _gunung
    X = [12 * (i - 4) for i in range(9)]; z0 = -6.5; b = bola(1, (X[0], 0, -5.0), _beras(), (4.6, 1.45, 1.3), 64, (0, .12, .1), .05, 1.5)
    n = _baja('#cfd5de', .3); silinder(5.8, .9, (X[1], .45, -.7), n, .16, (pi / 2, 0, 0), 128); bubut([(4.9, 0), (5.1, .14), (5.6, .14), (5.7, 0)], n, (X[1], -.42, -.7), rot=(pi / 2, 0, 0), seg=128, tutup=False); tulis('1000', 2.5, (X[1], -.5, -.7), '#4d5566', tebal=.06)
    bola(1, (X[2], 0, -.4), mat('telur besar', '#e8bd92', .5, sss=.2), (4.75, 4.75, 6.1), 96); _galon(X[3], z0, 13)
    with Kumpul() as g: orang(DIAM, '#d9534a', '#33415c')
    induk(g.isi, (X[4], 0, -1.15), (0, 0, -pi / 2 + .5), 2.12)
    with Kumpul() as g: nyiur(0, 0, 0, 6.5, 1, .5)
    induk(g.isi, (X[5] - .4, 0, z0), (0, 0, 0), 1.72); _monas(X[6], z0, 13)
    with Kumpul() as g: _gunung(0, 0, 5.2, 6.4, '#6f8f5a', 0, 2)
    induk(g.isi, (X[7], 0, z0)); _iss(X[8], 0); return _selesai(108, 6)

# ---------- pelajaran 4: menghitung dengan menimbang ----------
def _neraca_digital(x, y, angka, s=1):
    """Neraca dapur; piringnya setinggi .7 s."""
    with Kumpul() as g: kubus((3.6, 2.9, .56), (0, 0, .3), mat('badan neraca', '#eef1f5', .35, lapis=.5), .16); silinder(1.42, .1, (0, .22, .6), _baja('#cdd3dd', .22), .03); kubus((1.7, .05, .36), (0, -1.45, .32), mat('layar neraca', '#b9d6b4', .3), .02); tulis(angka, .32, (0, -1.482, .32), '#1b2a1b')
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def _koin(p, rot, r=.36, t=.055, tanda=False):
    m = _baja('#c9ced8', .28); o = [bubut([(0, 0), (r * .96, 0), (r, t * .25), (r, t * .75), (r * .96, t), (r * .86, t), (r * .84, t * .72), (0, t * .72)], m, (0, 0, 0), seg=40)]
    if tanda: o.append(tulis('1000', r * .52, (0, 0, t * .74), '#6f7786', (0, 0, 0), .004))
    return induk(o, p, rot)
def _celengan(x, y, putar=0):
    """Celengan ayam dari tanah liat."""
    w, m, k, h = mat('tanah liat', '#d9824a', .55, lapis=.3, ragam=.3, gelap='#b9632f'), mat('jengger', '#d2372c', .5, lapis=.3), mat('cat kuning', '#f0c04a', .5, lapis=.3), mat('hitam ayam', '#20222a', .4, lapis=.4)
    with Kumpul() as g:
        bola(1, (0, 0, 1.05), w, (1.25, .95, .95), 64); bola(1, (.95, 0, 1.75), w, (.5, .46, .72), 48); bola(.46, (1.15, 0, 2.35), w); [bola(.17, (1.0 + .17 * i, 0, 2.78 + (.08 if i == 1 else 0)), m, (1, .6, 1.2)) for i in range(3)]; bola(.15, (1.52, 0, 2.05), m, (.8, .6, 1.3)); antara((1.5, 0, 2.38), (1.92, 0, 2.3), .15, k, .01); [bola(.07, (1.38, s * .36, 2.5), h) for s in (-1, 1)]
        [bola(1, (-1.15 - .12 * i, 0, 1.55 + .32 * i), (w, k, m)[i], (.5, .16, .42 - .04 * i), 32, (0, .7, 0)) for i in range(3)]; [bola(1, (-.1, s * .86, 1.15), k, (.7, .16, .46), 32, (0, .2, 0)) for s in (-1, 1)]; kubus((.62, .1, .06), (-.15, 0, 1.99), h, .02); silinder(.85, .14, (0, 0, .02), w, .05)
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def k11s_koin():
    """Semangkuk uang logam seribuan di neraca yang menunjukkan 540 g, dan celengan ayam di sampingnya."""
    _neraca_digital(-1.7, .1, '540 g', 1.3); a = random.Random(5); z = .92; k = kaca_jernih('kaca mangkuk koin', '#9cc3d4', .5); tanpa_bayang(bubut([(0, .02), (.8, .02), (1.45, .5), (1.7, 1.15), (1.76, 1.15), (1.5, .46), (.82, -.04), (0, -.04)], k, (-1.7, .38, z + .02), seg=112))
    for i in range(120): q, d, h = a.uniform(0, 6.28), a.random() ** .5, i / 120; r = (.62 + .72 * min(1, h * 1.6)) * d; _koin((-1.7 + r * cos(q), .38 + r * sin(q), z + .1 + .82 * h + .2 * (1 - d) * h), (a.uniform(-.55, .55), a.uniform(-.55, .55), a.uniform(0, 6)), tanda=i > 85)
    _celengan(3.6, .7, -.55); [[_koin((1.75 + .85 * j + a.uniform(-.02, .02), -2.0 + a.uniform(-.02, .02), .057 * i), (0, 0, a.uniform(0, 6)), tanda=i == n - 1) for i in range(n)] for j, n in enumerate((10, 7, 3))]; [_koin((p, q, .0), (0, 0, u), tanda=True) for p, q, u in ((4.75, -2.2, .4), (-4.6, -1.9, .7), (5.6, -1.4, 2))]
    _meja_studio('#c98f58', '#94602f'); layar('#dfe7e4', 40, 9, 20, 4, -.2, mat('dinding koin', '#cfe0dd', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((.35, -11.6, 6.3), (.5, -.1, .95), 38); return dict(terang=.08)
def k11s_satu_mol():
    """Satu mol air, besi, garam, dan gula, masing-masing dengan massanya."""
    k = kaca_jernih('kaca gelas satu mol', '#9cc3d4', .55); o = wadah(.62, 1.25, .05, k, (-5.3, 1.0, 0), bibir=.05, bulat=.1); tanpa_bayang(o, bubut([(0, .05), (.52, .05), (.57, .12), (.57, .36), (0, .36)], cairan('air satu mol', '#7cc6ea', .55, .02), (-5.3, 1.0, 0)))
    a = random.Random(9); b = _baja('#aeb6c4', .3); piring = lambda x, r, w: bubut([(0, .02), (r * .6, .02), (r * .95, .16), (r, .2), (r * .97, .24), (r * .58, .1), (0, .1)], mat('piring kecil' + w, w, .25, lapis=.7), (x, 1.0, 0))
    piring(-1.95, 1.15, '#f4f1ea')
    for i in range(16):
        q = a.uniform(0, 3.14); c = Vector((-1.95 + a.gauss(0, .3), 1.0 + a.gauss(0, .26), .2 + .035 * i)); u = Vector((cos(q), sin(q), a.uniform(-.1, .1))) * .52; antara(c - u, c + u, .045, b, seg=10); antara(c - u * 1.04, c - u, .12, b, seg=12); antara(c + u, c + u * 1.2, .045, b, .004, seg=10)
    g = lambda nm, w: mat(nm, w, .75, benjol=.8, frek=34, jarak=.02, sss=.1); piring(1.5, 1.25, '#e9efe9'); bola(1, (1.5, 1.0, .12), g('garam', '#f6f8fb'), (.85, .85, .52), 80, goyang=.06, frek=4)
    _mangkuk(5.0, 1.0, 1.55, '#d9694a'); bola(1, (5.0, 1.0, .82), g('gula', '#fffdf5'), (1.4, 1.4, .82), 96, goyang=.06, frek=4)
    for x, t in ((-5.0, 'Air\n18 g'), (-1.75, 'Besi\n56 g'), (1.5, 'Garam\n58,5 g'), (4.75, 'Gula\n342 g')): _kartu(x, -1.75, t, .46)
    _meja_studio('#e2b985', '#c0935c'); layar('#dfe3ee', 40, 9, 20, 4, -.2, mat('dinding satu mol', '#d3d9e8', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((0, -12.0, 8.4), (0, -.1, .35), 36); return dict(terang=.08)
def k11s_neraca_tiang():
    """Tiang neraca lengan 120 x 170; engselnya di tengah atas, 12 satuan dari tepi."""
    k, h = _baja('#cf9a3c', .26), kayu('alas neraca lengan', '#7a4526', '#4a2714', 1); kubus((10.6, 4.4, 1.0), (0, 0, -7.9), h, .25); kubus((9.4, 3.6, .3), (0, 0, -7.3), h, .1); bubut([(0, 0), (1.3, 0), (1.35, .2), (.8, .5), (.45, 1.1), (.38, 1.6), (.34, 12.6), (.5, 12.9), (.62, 13.3), (.5, 13.7), (.34, 13.95), (.3, 14.4), (0, 14.4)], k, (0, 0, -7.2)); bola(.52, (0, -.2, 7.3), k); kubus((2.6, .12, 1.3), (0, -.5, -4.9), mat('skala neraca', '#f6f0dd', .7), .1); [kubus((.06, .03, .34 if i % 2 else .5), (-1.0 + .25 * i, -.58, -4.75 - .02 * abs(i - 4)), mat('garis skala', '#5b4632', .7), 0) for i in range(9)]; return _selesai(17, 6)
def k11s_neraca_palang():
    """Palang neraca 240 x 24; engselnya di tengah, kaitnya 110 satuan ke kiri dan kanan."""
    k = _baja('#cf9a3c', .26); jala('palang', [(x, y, z) for y in (-.16, .16) for x, z in ((-11.2, -.16), (-11.2, .16), (0, .62), (11.2, .16), (11.2, -.16), (0, -.42))], [(0, 1, 2, 3, 4, 5)[::-1], (6, 7, 8, 9, 10, 11)] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)], k, sudut=20); [bola(.4, (s * 11.0, 0, 0), k) for s in (-1, 1)]; bola(.62, (0, -.2, .05), k); bola(.24, (0, -.8, .05), mat('baut neraca', '#7a5418', .4, logam=1)); return _selesai(24, 6)
def k11s_neraca_piring():
    """Piring neraca 84 x 100 dengan tiga rantai; kaitnya di tengah atas, piringnya 90 satuan di bawah kait."""
    k = _baja('#cf9a3c', .26); bubut([(0, -.32), (2.0, -.3), (3.4, -.06), (3.75, .22), (3.62, .24), (3.3, .04), (1.9, -.16), (0, -.18)], k, (0, 0, -4.0), seg=128); [antara((3.6 * cos(q), 3.6 * sin(q), -3.8), (0, 0, 4.7), .055, k) for q in (rad(-150), rad(-30), rad(90))]; bola(.22, (0, 0, 4.75), k); return _selesai(10, 12)
def k11s_anak_timbangan():
    """Satu anak timbangan kuningan, 40 x 48."""
    bubut([(0, 0), (1.62, 0), (1.72, .14), (1.72, 2.5), (1.6, 2.68), (.7, 2.78), (.42, 3.0), (.42, 3.3), (.78, 3.6), (.86, 3.95), (.66, 4.28), (0, 4.4)], _baja('#d9a441', .22), (0, 0, -2.2), seg=96); return _selesai(4.8, 8)
def k11s_zat():
    """Tiga sel 76 x 60: gelas berisi air, gundukan garam, dan mangkuk gula."""
    k = kaca_jernih('kaca gelas zat', '#8fbfd2', .8); o = wadah(1.7, 4.4, .12, k, (-7.6, 0, -2.6), bibir=.12, bulat=.3); tanpa_bayang(o, bubut([(0, .12), (1.45, .12), (1.56, .3), (1.56, 1.9), (0, 1.9)], cairan('air zat', '#6fbfe8', .65, .02), (-7.6, 0, -2.6)))
    g = lambda nm, w: mat(nm, w, .75, benjol=.8, frek=12, jarak=.05, sss=.1); bola(1, (0, 0, -2.5), g('garam zat', '#f3f6fa'), (2.9, 2.6, 2.6), 96, goyang=.06, frek=4); _mangkuk(7.6, 0, 2.9, '#d9694a', -2.7); bola(1, (7.6, 0, -.8), g('gula zat', '#fffcef'), (2.5, 2.5, 1.5), 96, goyang=.05, frek=4); return _selesai(22.8, 14)

# ---------- pelajaran 5: satu mol gas ----------
def k11s_balon_galon():
    """Balon berisi satu mol helium di samping galon 19 liter; keduanya berskala sama, 1 satuan = 10 cm."""
    b = mat('balon', '#e2483d', .22, lapis=.8, alfa=.93); x, z = -1.75, 3.6; bola(1.75, (x, 0, z), b, (1, 1, 1.08), 96); antara((x, 0, z - 2.0), (x, 0, z - 1.83), .16, b, .05, seg=20); pipa([(x, 0, z - 1.98), (x + .12, .1, z - 2.6), (x - .1, 0, .75), (x + .02, 0, .5)], .018, mat('tali balon', '#f4f4f4', .8)); silinder(.42, .34, (x, 0, 0), _baja('#c9a04c', .3), .06); bola(.12, (x, 0, .42), _baja('#c9a04c', .3))
    _galon(2.1, 0, 4.9); _kartu(x - .1, -1.75, '1 mol helium\n4 g', .36); _kartu(2.2, -1.95, 'Galon\n19 L', .36)
    _meja_studio('#d9b48a', '#b58a5c'); layar('#cfe3ef', 40, 9, 20, 4, -.2, mat('dinding balon', '#c3dcea', .95)); lampu((1, 6, 9), 520, 4, '#ffffff', (0, 0, 2)); kamera((.2, -14.4, 5.6), (.2, 0, 2.35), 36); return dict(terang=.1)
def k11s_piston():
    """Piston logam 176 x 40 dilihat agak dari atas; sisi bawahnya rata di tepi bawah gambar."""
    m, k = _baja('#b9c1ce', .25), mat('karet piston', '#262a33', .7); silinder(8.3, 1.5, (0, 0, -1.7), m, .16, seg=128); silinder(8.45, .4, (0, 0, -1.3), k, .1, seg=128); silinder(1.0, 5, (0, 0, -.3), _baja('#dfe4ec', .15), .1); return _selesai(17.6, 7)

# ---------- pelajaran 6: sesendok air ----------
def k11s_sendok():
    """Sendok berisi air dan lingkaran pembesar yang memperlihatkan molekulnya."""
    b = _baja('#cfd5de', .13); L, W = 1.75, 1.2; f = lambda u, v: (lambda r, q: (-3.2 + L * r * cos(q), .2 + W * r * sin(q), .62 - .62 * (1 - r ** 2.2) + (.0)))(max(.001, v), 2 * pi * u)
    lembar(f, 96, 24, b, tebal=.05); pipa([(-3.2 - L * .96, .2, .6), (-5.4, .25, .78), (-7.0, .5, 1.05), (-9.0, .9, 1.0)], .12, b, ujung=lambda q: 1 + .9 * q); lembar(lambda u, v: (-3.2 + L * .86 * v * cos(2 * pi * u), .2 + W * .86 * v * sin(2 * pi * u), .5 + .05 * (1 - v ** 2)), 96, 16, cairan('air sendok', '#9fdcf6', .5, .02))
    k = mat('tangkai pembesar', '#2c3140', .4, lapis=.5); xc, zc, R = 2.7, 2.5, 2.2; pipa([(xc + (R + .1) * cos(q), 0, zc + (R + .1) * sin(q)) for q in [2 * pi * i / 64 for i in range(64)]], .16, _baja('#c9a04c', .25), siklik=True, sisi=10); silinder(R, .05, (xc, .5, zc), pijar('isi pembesar', '#bfe6f7', .75), .01, (pi / 2, 0, 0), 96); a = random.Random(12); P = []
    for _ in range(4000):
        q = (a.uniform(-R, R), a.uniform(-R, R))
        if len(P) < 14 and math.hypot(*q) < R - .45 and all(math.hypot(q[0] - r[0], q[1] - r[1]) > .8 for r in P): P.append(q)
    [_molekul('H2O', (xc + u, .1, zc + v), (0, a.uniform(0, 6.28), 0), .52) for u, v in P]; pipa([(-1.75, -.1, .75), (-.9, -.1, 1.25), (.25, 0, 1.65)], .035, mat('garis bantu', '#5b86a8', .8)); bola(.09, (-1.8, -.1, .72), mat('garis bantu', '#5b86a8', .8))
    _meja_studio('#c98f58', '#94602f'); layar('#dfeaf0', 40, 9, 20, 4, -.2, mat('dinding sendok', '#d2e3ec', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((-.6, -11.6, 4.6), (-.6, 0, 2.0), 34); return dict(terang=.1)

# ---------- pelajaran 7: las asetilena ----------
def k11s_las():
    """Ujung las asetilena menyalakan api putih kebiruan di pelat baja; di belakangnya dua tabung gas."""
    b, k = _baja('#8d949f', .42), _baja('#c9973f', .3); kubus((7.4, 3.6, .3), (-1.6, 0, .95), b, .04, (0, 0, .06)); kubus((3.6, 3.6, .3), (4.1, .2, .95), b, .04, (0, 0, .06)); [kubus((.5, 3.2, .8), (x, .2, .4), mat('ganjal las', '#5d6470', .7), .05) for x in (-3.6, 4.2)]
    p, u = Vector((2.25, 0, 1.12)), Vector((-.62, -.12, .78)).normalized(); q = p + u * 1.15; antara(q, q + u * .8, .12, k, .2); antara(q + u * .8, q + u * 1.2, .24, k); pipa([q + u * 1.2, q + u * 2.3, q + u * 3.3 + Vector((-.5, 0, .1)), q + u * 3.8 + Vector((-1.9, 0, .2)), q + u * 3.8 + Vector((-4.2, 0, .1))], .15, k)
    for r, t, w, kuat in ((.3, 1.3, '#3f8cff', 3), (.17, .8, '#bfe6ff', 9), (.09, .45, '#ffffff', 16)): v = Vector((0, 0, 1)); o = bubut([(0, 0), (r * .55, t * .06), (r, t * .3), (r * .7, t * .65), (0, t)], nyala_bahan('api las' + w, w, kuat, .85, 1.1, False), tuple(q), seg=24); o.rotation_euler = v.rotation_difference(-u).to_euler(); o.visible_shadow = False
    bola(.2, tuple(p + Vector((0, 0, -.05))), pijar('logam cair', '#ffb347', 14), (1.4, 1, .4)); titik((p.x, p.y - .4, p.z + .5), 420, '#bcd9ff', .1); a = random.Random(3); m = pijar('percik', '#ffc15a', 14)
    for _ in range(80):
        d = Vector((a.gauss(0, 1), a.gauss(0, .8), abs(a.gauss(0, .9)))).normalized(); r0, l = a.uniform(.3, 2.6), a.uniform(.08, .3); c = p + d * r0 - Vector((0, 0, .14 * r0 * r0)); e = c + (d - Vector((0, 0, .28 * r0))) * l
        if min(c.z, e.z) > .05: antara(tuple(c), tuple(e), .014, m, .004, seg=6)
    for x, w, n in ((-5.0, '#8c2430', 'C₂H₂'), (-2.7, '#2b58a8', 'O₂')): bubut([(0, 0), (.95, 0), (1.0, .1), (1.0, 5.0), (.8, 5.6), (.4, 5.95), (.3, 6.3), (0, 6.3)], mat('tabung las' + w, w, .35, lapis=.5), (x, 4.6, 0)); antara((x, 4.6, 6.3), (x, 4.6, 6.8), .2, k); tulis(n, .62, (x, 3.58, 3.9), '#ffffff', tebal=.02)
    kubus((40, 30, .4), (0, 4, -.2), mat('lantai bengkel', '#5b616c', .85, benjol=.3, frek=6), 0); kubus((40, .3, 18), (0, 8, 9), mat('dinding bengkel', '#47505e', .95), 0); langit([(-1, '#12151c'), (0, '#4a5670'), (1, '#8aa0c4')], .4); lampu((-6, -6, 8), 380, 4, '#ffdfb8', (0, 0, 1)); lampu((4, 5, 8), 260, 4, '#9fc0ff', (0, 3, 3)); kamera((.3, -11.4, 4.6), (-.1, 0, 2.0), 36); return dict(terang=.12)


# ---------- pelajaran 8: karung pupuk ----------
def _salin(isi, pos, putar=0, s=1):
    """Salinan benda-benda tanpa menggandakan jalanya; benda yang punya induk dilewati."""
    o = []
    for b in isi:
        if b.parent is None: c = b.copy(); kol.objects.link(c); o.append(c)
    return induk(o, pos, (0, 0, putar), s)
def _padi(n, t, daun, benih, bulir=None, rebah=0, r=.42):
    """Serumpun padi: daun melengkung dari pangkal, dan malai kuning kalau bulir diisi. rebah: 0 tegak sampai 1 rata dengan tanah."""
    a = random.Random(benih); m = mat('daun padi ' + daun, daun, .55, sss=.15, ragam=.35, gelap=campur(daun, '#2c4a1c', .35), frek2=1.2)
    for i in range(n):
        q, d = a.uniform(0, 2 * pi), r * a.random() ** .5; h, L, b = t * a.uniform(.72, 1), t * a.uniform(.25, .6), a.uniform(.07, .11); q0 = q * (1 - .75 * rebah)
        def f(u, v, q=q0, d=d, h=h, L=L, b=b, qa=q):
            j = d + L * v ** 2 + rebah * h * 1.1 * v; z = h * (1.25 * v - .45 * v * v) * (1 - .78 * rebah * v ** .6); w = (u - .5) * 2 * b * (1 - v) ** .55; return (d * cos(qa) + (j - d) * cos(q) - w * sin(q), d * sin(qa) + (j - d) * sin(q) + w * cos(q), max(.03, z))
        lembar(f, 2, 14, m, tebal=.012)
    if bulir:
        k = mat('bulir ' + bulir, bulir, .6, sss=.1, ragam=.3, gelap='#b98a2c'); D = []
        from mathutils import Euler
        for i in range(max(5, n // 3)):
            q, d = a.uniform(0, 2 * pi), r * .6 * a.random(); h, L = t * a.uniform(.9, 1.08), t * a.uniform(.22, .4)
            q0 = q * (1 - .75 * rebah); P = [(d * cos(q) + (L * v ** 2 + rebah * h * v) * cos(q0), d * sin(q) + (L * v ** 2 + rebah * h * v) * sin(q0), max(.12, h * (1.5 * v - .68 * v ** 2.4) * (1 - .82 * rebah * v ** .6))) for v in [j / 16 for j in range(17)]]; pipa(P, .025, m)
            for p in P[9:]:
                for _ in range(4): D.append(((p[0] + a.gauss(0, .05), p[1] + a.gauss(0, .05), p[2] - a.uniform(0, .1)), [list(x) for x in Euler((a.uniform(-.5, .5), a.uniform(-.5, .5), a.uniform(0, 6))).to_matrix()]))
        _banyak(*_elipsoid(.05, .05, .13, 8, 5), D, k, 'bulir padi')
def _karung(x, y, z, nama, w, putar=0, s=1, isi='50 kg'):
    """Karung plastik anyaman 50 kg yang berdiri, berjahit di atas, bertulisan nama pupuknya."""
    a, b, h = 1.15, .62, 3.1; m = mat('karung', '#f4f3ee', .55, lapis=.25, benjol=.5, frek=70, jarak=.006); sg = lambda v, p: math.copysign(abs(v) ** p, v)
    def f(u, v):
        q = 2 * pi * u; tipis = min(1, ((1 - v) * 5.5) ** .5 + .03) * min(1, .72 + 1.4 * v); lebar = 1 + .05 * sin(pi * v) + .06 * max(0, v - .85) / .15 * .8 - .1 * max(0, .08 - v) / .08
        k = .018 * sin(9 * q + 5 * v) * sin(13 * v + 3 * q); return ((a * lebar + k) * sg(cos(q), .42), (b * tipis + k) * sg(sin(q), .55), h * v + .05 * sin(3 * q) * (v > .5) * (v - .5))
    with Kumpul() as g:
        lembar(f, 128, 60, m, sudut=0); kubus((2 * a * 1.06, .06, .1), (0, 0, h - .02), mat('jahitan ' + w, w, .7), .02)
        for z0, t in ((.42, .3), (2.35, .16)): lembar(lambda u, v, z0=z0, t=t: (lambda p: (p[0] * 1.004, p[1] * 1.012, p[2]))(f(.5 + .5 * u, (z0 + t * v) / h)), 64, 3, mat('cat karung ' + w, w, .5), sudut=0)
        tulis(nama, .62 if len(nama) <= 4 else .5, (0, -b * 1.03, 1.72), w, tebal=.004); tulis(isi, .34, (0, -b * 1.03, 1.12), '#3a3f4a', tebal=.004)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def _siang_sawah(arah=(.45, .6, -.62), daya=3.1): langit([(-1, '#a7bd98'), (0, '#d6ebf7'), (.25, '#9fd0f2'), (1, '#4d97df')], .85); matahari(arah, daya)
def k11s_pupuk():
    """Tiga karung pupuk di pematang; di belakangnya sawah hijau."""
    kubus((80, 60, .2), (0, 28, -.55), mat('air sawah pupuk', '#8aa7a4', .08, lapis=1, benjol=.15, frek=3), 0); kubus((40, 5.0, .9), (0, .2, -.45), mat('pematang pupuk', '#8a6b45', .95, benjol=.8, frek=5, ragam=.5, gelap='#6b4f31'), .25); a = random.Random(3)
    R = []
    for k in range(3):
        with Kumpul() as g: _padi(16, 2.5, ('#6fb23e', '#7cbc45', '#64a838')[k], 10 + k)
        R.append(g.isi); induk(g.isi, (60 + 5 * k, -40, 0))
    for o in [b for g in R for b in g if b.parent]: o.hide_render = True
    for i in range(-13, 14):
        for j in range(11):
            c = R[a.randrange(3)]; o = []
            for b in c: d = b.copy(); d.parent = None; d.hide_render = False; kol.objects.link(d); o.append(d)
            induk(o, (i * 1.25 + a.uniform(-.12, .12) + (j % 2) * .6, 4.6 + j * 1.5 + a.uniform(-.12, .12), -.45), (0, 0, a.uniform(0, 6)), a.uniform(.85, 1.1))
    m = mat('rumput pematang', '#6f9f3c', .8, ragam=.5, gelap='#4c7a29'); random.seed(5); rumput(-13, 13, -2.2, 2.6, 5200, m, (.12, .4), -.02, .03)
    _karung(-3.7, -.2, 0, 'UREA', '#c8372d', .12); _karung(0, .1, 0, 'ZA', '#2f6fb8', -.04); _karung(3.7, -.15, 0, 'KNO₃', '#2f8f5a', -.14)
    for x, y, r in ((-11, 26, 2.4), (-6.5, 28, 2.9), (6, 27, 2.6), (12, 26, 2.2), (0, 30, 2.2)): bola(r, (x, y, 1.3), mat('pohon jauh', '#5b8f4b', .9, ragam=.5, gelap='#3f6e37', benjol=.8, frek=3), (1.4, 1, .9), 32, goyang=.25, frek=3)
    _siang_sawah(); lampu((-4, -9, 6), 260, 6, '#fff3df', (0, 0, 1.4)); kamera((0, -11.6, 3.3), (0, 0, 1.75), 38); return dict(terang=.0)
def k11s_padi():
    """Tiga sel 7 x 8: padi kekurangan nitrogen, cukup, dan kelebihan sampai rebah."""
    for i, (n, t, w, b, r) in enumerate(((13, 4.6, '#c9bd55', None, 0), (24, 7.6, '#6fb23e', '#e0b13f', 0), (30, 7.8, '#3f8a34', '#e0b13f', .95))):
        with Kumpul() as g: _padi(n, t, w, 21 + i, b, r, .75); bola(1, (0, 0, 0), mat('tanah padi', '#7a5b3c', .95, benjol=.8, frek=5), (2.6, 2.2, .55), 48, goyang=.1, frek=3)
        induk(g.isi, (-7 + 7 * i - (1.75 if r else 0), 0, -3.3), (0, 0, 0), .6 if r else .7)
    return _selesai(21, 12)

# ---------- pelajaran 9: membakar logam di dalam krus ----------
def _krus(x, y, z, s=1, w='#f7f4ec'):
    """Cawan krus porselen setinggi 1.5 s."""
    return bubut([(0, 0), (.52, 0), (.62, .05), (.86, .75), (1.0, 1.42), (1.03, 1.5), (.97, 1.5), (.9, 1.42), (.77, .78), (.55, .12), (0, .1)], mat('porselen krus', w, .28, lapis=.7), (x, y, z), seg=112) if s == 1 else induk([_krus(0, 0, 0, 1, w)], (x, y, z), (0, 0, 0), s)
def _pembakar(x, y, z=0, api=True):
    """Pembakar bunsen setinggi 2.2 dengan api biru."""
    k, h = _baja('#c9973f', .28), mat('alas bunsen', '#3a404c', .5, logam=.4); bubut([(0, 0), (.85, 0), (.9, .08), (.82, .2), (.3, .38), (.2, .46), (0, .46)], h, (x, y, z)); silinder(.17, 1.75, (x, y, z + .42), k, .03); silinder(.24, .36, (x, y, z + .62), _baja('#aab2c0', .25), .03); pipa([(x + .2, y, z + .55), (x + .9, y + .1, z + .5), (x + 1.6, y + .5, z + .12), (x + 3.4, y + 1.6, z + .1)], .1, mat('selang gas', '#c65a2e', .6))
    if api:
        for r, t, w, kuat in ((.27, 1.7, '#3f8cff', 2.4), (.15, .95, '#8fd3ff', 5)): o = bubut([(0, 0), (r * .7, t * .05), (r, t * .3), (r * .72, t * .65), (0, t)], nyala_bahan('api bunsen' + w, w, kuat, .8, 1.1, False), (x, y, z + 2.15), seg=28); o.visible_shadow = False
        titik((x, y, z + 2.9), 40, '#7fb6ff', .3)
def k11s_krus():
    """Magnesium menyala putih di dalam krus di atas pembakar; di meja ada pita magnesium dan abu putihnya."""
    b = mat('kaki tiga', '#4a515e', .45, logam=.7); pipa([(1.35 * cos(q), 1.35 * sin(q), 3.3) for q in [2 * pi * i / 48 for i in range(48)]], .09, b, siklik=True); [antara((1.35 * cos(q), 1.35 * sin(q), 3.3), (1.75 * cos(q), 1.75 * sin(q), 0), .08, b) for q in (rad(-100), rad(20), rad(140))]
    t = mat('segitiga porselen', '#e9e1d2', .7); S = [(1.32 * cos(q), 1.32 * sin(q), 3.38) for q in (rad(-40), rad(80), rad(200))]; [antara(tuple(Vector(S[i]).lerp(Vector(S[(i + 1) % 3]), .08)), tuple(Vector(S[i]).lerp(Vector(S[(i + 1) % 3]), .92)), .13, t) for i in range(3)]
    _krus(0, 0, 3.05, 1); _pembakar(0, 0); a = random.Random(2); p = pijar('magnesium menyala', '#ffffff', 40); [bola(.2, (a.gauss(0, .28), a.gauss(0, .22), 4.2 + a.uniform(-.1, .2)), p, (1.2, 1, .8), 20) for _ in range(9)]; titik((0, -.1, 5.0), 900, '#eef4ff', .18)
    m = _baja('#c2c9d6', .3); lembar(lambda u, v: (-4.15 + (.28 + .5 * u) * cos(2 * pi * 2.6 * u), -.95 + (.28 + .5 * u) * sin(2 * pi * 2.6 * u), .04 + .22 * v), 200, 2, m, tebal=.012); pipa([(-3.4, -1.2, .15), (-2.8, -1.55, .1), (-2.3, -1.6, .08)], .03, m)
    bubut([(0, .02), (.7, .02), (1.15, .2), (1.2, .2), (1.1, .1), (.72, -.02), (0, -.02)], mat('piring abu', '#3f6f9f', .3, lapis=.7), (4.0, -.95, .05)); bola(1, (4.0, -.95, .1), mat('abu magnesium', '#fbfbfb', .95, benjol=.8, frek=20), (.72, .72, .36), 64, goyang=.18, frek=5)
    _kartu(-4.0, -3.0, 'Mg 1,2 g', .32); _kartu(3.9, -3.0, 'abu 2,0 g', .32)
    kubus((40, 30, .4), (0, 4, -.2), mat('meja lab krus', '#6d7787', .35, lapis=.5, ragam=.2), .05); kubus((40, .3, 18), (0, 7, 8), mat('dinding lab krus', '#38465a', .95), 0); langit([(-1, '#12161f'), (0, '#43526a'), (1, '#8294b4')], .45); lampu((-7, -7, 8), 520, 4, '#ffe9cc', (0, 0, 1)); lampu((7, -5, 7), 220, 4, '#bfd2ff', (0, 0, 1)); k = (0, -13.6, 6.6); kamera(k, (0, -.2, 2.35), 36); halo((0, -.4, 4.75), 2.6, '#dfeaff', 1.7, k); halo((0, -.5, 4.7), 1.15, '#ffffff', 9, k); return dict(terang=.1)
def k11s_krus_alat():
    """Krus kosong 100 x 90 dilihat dari depan agak ke atas."""
    _krus(0, 0, -3.6, 4.3); return _selesai(10, 24)

# ---------- pelajaran 10: cuka dan yoghurt ----------
def k11s_cuka_yoghurt():
    """Botol cuka dan semangkuk yoghurt; di depan keduanya hasil laboratorium yang sama persis."""
    x = -3.3; k = kaca_jernih('kaca botol cuka', '#9cc8b8', .6); P = [(0, .0), (.86, 0), (.95, .1), (.95, 2.5), (.8, 3.05), (.36, 3.6), (.3, 3.75), (.3, 4.45)]; o = bubut(P + [(.24, 4.45), (.24, 3.72), (.3, 3.56), (.73, 3.0), (.87, 2.46), (.87, .14), (0, .08)], k, (x, .8, 0)); tanpa_bayang(o, bubut([(0, .1), (.84, .1), (.86, 2.4), (.76, 2.86), (0, 2.86)], cairan('isi cuka', '#f1e9c8', .45, .02), (x, .8, 0))); silinder(.36, .42, (x, .8, 4.3), mat('tutup cuka', '#c8372d', .4, lapis=.4), .05)
    lembar(lambda u, v: (x + .962 * cos(pi * (1.1 + .8 * u)), .8 + .962 * sin(pi * (1.1 + .8 * u)), .7 + 1.35 * v), 40, 2, mat('label cuka', '#fff8e4', .7)); tulis('CUKA', .48, (x, -.19, 1.55), '#c8372d'); tulis('asam asetat', .19, (x, -.18, 1.08), '#4a4f5c')
    _mangkuk(3.0, .9, 1.75, '#4f86c0'); y = mat('yoghurt', '#fdfaf4', .35, lapis=.5, sss=.25); lembar(lambda u, v: (3.0 + 1.6 * v * cos(2 * pi * u), .9 + 1.6 * v * sin(2 * pi * u), 1.02 + .14 * (1 - v) + .05 * sin(5 * v * 3.1 + 2 * pi * u) * (1 - v) * v * 4), 96, 24, y)
    s, h, d = mat('stroberi', '#d5293a', .3, lapis=.6, benjol=.4, frek=22), mat('biji stroberi', '#f3d27a', .5), mat('daun stroberi', '#4c9a3f', .6); a = random.Random(4)
    for px, py, q in ((2.35, .55, .4), (3.2, .35, -.7), (3.05, 1.25, 1.8)):
        with Kumpul() as g:
            bubut([(0, 0), (.2, .06), (.42, .34), (.44, .56), (.3, .74), (0, .78)], s, (0, 0, 0), seg=40); [lembar(lambda u, v, w=w: (.42 * v * cos(w) - .12 * (u - .5) * sin(w) * (1 - v), .42 * v * sin(w) + .12 * (u - .5) * cos(w) * (1 - v), .8 + .1 * v - .22 * v * v), 2, 6, d, tebal=.02) for w in [2 * pi * i / 6 for i in range(6)]]
            for i in range(26): w, t = 2.4 * i, .12 + .56 * i / 26; r = .43 * sin(pi * min(1, (t + .16) / 1.25)) ** .7; bola(.022, (r * cos(w), r * sin(w), t), h, (1, 1, 1.5), 8)
        induk(g.isi, (px, py, 1.3), (rad(105), 0, q), .95)
    b = _baja('#cfd5de', .15); pipa([(3.9, 1.5, 1.05), (4.6, 1.9, 1.75), (5.4, 2.3, 2.35)], .07, b)
    for px in (-3.1, 3.0): _kartu(px, -2.75, 'C  40,0%\nH   6,7%\nO  53,3%', .33)
    _meja_studio('#d9b48a', '#b58a5c'); layar('#e4ebdf', 40, 9, 20, 4, -.2, mat('dinding cuka', '#d6e4d2', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((0, -12.6, 7.4), (0, -.35, 1.35), 37); return dict(terang=.1)

# ---------- pelajaran 11: air kristal ----------
def _kristal(n, r, tinggi, w, benih, pos=(0, 0, 0), u=.3, alfa=1, nama='kristal'):
    """Gundukan kristal bersudut dengan ukuran beragam, dilebur menjadi satu jala."""
    from mathutils import Euler, Matrix
    a = random.Random(benih); V = [(-.5, -.5, -.6), (.5, -.5, -.45), (.62, .5, -.5), (-.4, .5, -.62), (-.42, -.42, .5), (.42, -.5, .62), (.5, .42, .5), (-.5, .45, .42), (.05, 0, .95)]; F = [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)]; D = []
    for _ in range(n):
        q, d = a.uniform(0, 2 * pi), r * a.random() ** .5; k = u * a.uniform(.55, 1.25); h = tinggi * (1 - (d / r) ** 2) * a.random() ** .6; m = Euler((a.uniform(-.9, .9), a.uniform(-.9, .9), a.uniform(0, 6))).to_matrix() @ Matrix.Diagonal((k, k * a.uniform(.6, 1), k * a.uniform(.8, 1.6)))
        D.append(((pos[0] + d * cos(q), pos[1] + d * sin(q), pos[2] + k * .35 + h), [list(x) for x in m]))
    o = _banyak(V, F, D, mat(nama + w, w, .12, lapis=1, sss=.25, alfa=alfa, ragam=.3, gelap=campur(w, '#0c1c4a', .3), frek2=1.5), nama); [setattr(p, 'use_smooth', False) for p in o.data.polygons]; return o
def _cawan(x, y, z=0, s=1):
    """Cawan penguap porselen berjari-jari 1.6 s."""
    o = bubut([(0, .04), (.55, .04), (.6, 0), (.75, 0), (1.05, .16), (1.42, .5), (1.6, .86), (1.62, .92), (1.55, .92), (1.35, .56), (1.0, .26), (.6, .14), (0, .12)], mat('porselen cawan', '#f7f4ec', .25, lapis=.8), (0, 0, 0), seg=112); return induk([o], (x, y, z), (0, 0, 0), s)
def k11s_terusi():
    """Cawan berisi kristal terusi biru, dan cawan berisi serbuk putih yang membiru kembali di tempat yang ditetesi air."""
    _cawan(-3.1, .3, 0, 1.35); _kristal(420, 1.42, .6, '#1f63d6', 4, (-3.1, .3, .52), .25, nama='terusi'); a = random.Random(6); [_kristal(1, .01, 0, '#1f63d6', 20 + i, (x, y, 0), .34, nama='terusi') for i, (x, y) in enumerate(((-5.6, -1.2), (-5.1, -1.7), (-.6, -1.35)))]
    _cawan(3.1, .3, 0, 1.35); bola(1, (3.1, .3, .72), mat('serbuk terusi', '#f3f6fb', .95, benjol=.8, frek=26, jarak=.03), (1.52, 1.52, .5), 96, goyang=.05, frek=4); lembar(lambda u, v: (lambda r, q: (2.95 + r * cos(q), -.12 + r * sin(q), .72 + .5 * max(0, 1 - ((2.95 + r * cos(q) - 3.1) ** 2 + (-.12 + r * sin(q) - .3) ** 2) / 1.52 ** 2) ** .5 + .04))(.62 * v * (1 + .16 * sin(6 * pi * u + 1) + .08 * sin(14 * pi * u)), 2 * pi * u), 96, 12, mat('noda terusi', '#3f7fe6', .6, benjol=.7, frek=24, jarak=.03))
    k = kaca_jernih('kaca pipet', '#9cc3d4', .6); p, q = Vector((2.95, -.12, 1.85)), Vector((4.2, -.1, 4.7)); d = (q - p).normalized(); tanpa_bayang(antara(tuple(p), tuple(p + d * .7), .04, k, .1), antara(tuple(p + d * .7), tuple(q), .13, k)); tanpa_bayang(antara(tuple(p + d * .1), tuple(p + d * 1.5), .035, cairan('air pipet', '#7cc6ea', .7), .1)); bola(.32, tuple(q + d * .42), mat('karet pipet', '#c8372d', .5, lapis=.3), (1, 1, 1.5), 32, (0, .41, 0)); bola(.085, (2.95, -.12, 1.62), cairan('air pipet', '#7cc6ea', .7), (1, 1, 1.3), 20)
    _kartu(-3.1, -2.6, '4,99 g', .42); _kartu(3.1, -2.6, '3,19 g', .42)
    _meja_studio('#c9a27a', '#9a744e'); layar('#e9e4da', 40, 9, 20, 4, -.2, mat('dinding terusi', '#e2dccd', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((0, -11.6, 6.9), (0, -.25, 1.05), 37); return dict(terang=.1)
def k11s_cawan():
    """Empat sel 12 x 8: cawan kosong, lalu isinya saja: kristal biru, kristal bening, dan serbuk putih."""
    _cawan(-18, 0, -3.1, 3.5); _kristal(260, 3.1, 1.7, '#1f63d6', 4, (-6, .2, -.95), .8, nama='terusi'); _kristal(260, 3.1, 1.7, '#dfe9f2', 5, (6, .2, -.95), .8, nama='bening'); bola(1, (18, 0, -.75), mat('serbuk cawan', '#f3f6fb', .95, benjol=.8, frek=8, jarak=.08), (3.9, 3.9, 1.5), 96, goyang=.05, frek=3); return _selesai(48, 26)


# ---------- pelajaran 12: meriam karbit ----------
def _meriam(p, q, r, w1, w2, w3):
    """Batang kayu besar berlubang yang dicat belang; p pangkalnya, q mulutnya."""
    p, q = Vector(p), Vector(q); u = q - p; L = u.length; u.normalize(); e = u.cross(Vector((0, 0, 1))).normalized(); f = e.cross(u)
    o = bubut([(0, 0), (r * .94, 0), (r, .1), (r, L - .12), (r * .95, L), (r * .64, L), (r * .62, L - .1), (r * .62, L - 1.6), (0, L - 1.6)], mat('cat meriam ' + w1, w1, .5, lapis=.35, benjol=.3, frek=4, ragam=.25), tuple(p), seg=96); o.rotation_euler = Vector((0, 0, 1)).rotation_difference(u).to_euler()
    m2, m3 = mat('cat meriam ' + w2, w2, .5, lapis=.35), mat('cat meriam ' + w3, w3, .5, lapis=.35)
    for s, t, m in ((.05, .05, m2), (.22, .035, m3), (.5, .035, m3), (.78, .035, m3), (.93, .055, m2)): antara(tuple(p + u * L * s), tuple(p + u * L * (s + t)), r * 1.012, m, seg=96)
    for s, m in ((.14, m3), (.37, m2), (.645, m2), (.865, m3)): pipa([tuple(p + u * (L * s + .16 * sin(8 * a)) + (e * cos(a) + f * sin(a)) * r * 1.0) for a in [2 * pi * i / 96 for i in range(96)]], .06, m, siklik=True, jenis='POLY', sisi=2)
    return u
def k11s_meriam():
    """Tiga meriam karbit dari batang kayu besar di tepi sungai pada malam hari; yang depan sedang menyala."""
    kam = (-1.0, -14.2, 6.2); k = kayu('kaki meriam', '#7a5432', '#4d331c', 1)
    for i, (y, w) in enumerate(((-2.1, ('#d8352b', '#f4c22b', '#f5f1e6')), (1.3, ('#2467c4', '#f5f1e6', '#f4c22b')), (4.9, ('#1f8a56', '#f4c22b', '#f5f1e6')))):
        p, q = Vector((-7.6 + 1.5 * i, y, .8)), Vector((-1.0 + 1.5 * i, y + .5, 2.75)); u = _meriam(p, q, .74, *w); c = p.lerp(q, .72); [antara((c.x, c.y + s * 1.15, 0), (c.x, c.y - s * .55, c.z + .1), .13, k) for s in (-1, 1)]; antara((c.x, c.y - 1.0, c.z - .82), (c.x, c.y + 1.0, c.z - .82), .12, k); kubus((.5, 1.9, .3), (p.x + 1.0, p.y, .12), k, .05)
        api, arah = q, u
    for r, t, w, kuat in ((1.0, 3.6, '#ff8a1e', 2.4), (.68, 2.5, '#ffc24d', 5), (.38, 1.5, '#fff3c8', 12)): o = bubut([(r * (.45 + .55 * sin(pi * min(1, 1.6 * v) / 2)) * (1 - v ** 2.2) ** .8, t * v) for v in [j / 28 for j in range(29)]], nyala_bahan('api meriam' + w, w, kuat, .8, 1.3, False), tuple(api - arah * .15), seg=48); o.rotation_euler = Vector((0, 0, 1)).rotation_difference(arah).to_euler(); o.visible_shadow = False
    titik(tuple(api + arah * 1.4 + Vector((0, -.5, .2))), 1500, '#ffb45a', .5); halo(tuple(api + arah * 1.2), 4.2, '#ff9a3c', .9, kam); a = random.Random(5); m = pijar('percik meriam', '#ffcf6b', 16)
    for _ in range(46):
        d = (arah + Vector((a.gauss(0, .22), a.gauss(0, .3), a.gauss(0, .22)))).normalized(); s = a.uniform(2.2, 6.4); bola(a.uniform(.018, .045), tuple(api + d * s), m, seg=8)
    kubus((60, 14, .3), (0, 2.6, -.16), kayu('dermaga', '#7d5a3a', '#533a22', .35, 'X', .7, .1), .02); [kubus((60, .04, .03), (0, -4.0 + .8 * j, .0), mat('celah dermaga', '#24180e', .9), 0) for j in range(17)]; [antara((x, 9.4, -1), (x, 9.4, 1.0), .12, k) for x in range(-24, 28, 4)]; antara((-28, 9.4, .9), (28, 9.4, .9), .07, k)
    kubus((160, 60, .2), (0, 39.8, -.9), mat('sungai malam', '#0c1a30', .07, lapis=1, benjol=.35, frek=2.4, jarak=.05), 0); g, l, l2 = mat('seberang gelap', '#0a1020', .9), pijar('lampu seberang', '#ffd98a', 9), pijar('lampu seberang dua', '#9fd4ff', 7)
    for i in range(46):
        x = -38 + 1.7 * i + a.uniform(-.5, .5); t = a.uniform(1.0, 3.4); kubus((a.uniform(1.2, 2.4), 1, t), (x, 52, t / 2 - .8), g, 0); [bola(.14, (x + a.uniform(-.8, .8), 51, a.uniform(-.3, t - 1.1)), l if a.random() < .8 else l2, seg=8) for _ in range(2)]
    langit([(-1, '#04070f'), (0, '#22365f'), (.2, '#101d3c'), (1, '#050a1a')], .5); bintang(260, 300, .3, 2.4); lampu((-8, -9, 9), 420, 5, '#9db8ff', (-2, 0, 1)); lampu((6, -8, 5), 90, 4, '#ffd9a8', (0, 0, 1)); kamera(kam, (.1, .6, 1.95), 34); return dict(terang=.1)

# ---------- pelajaran 13: penyerap karbon dioksida di kapsul ----------
def _penyerap(x, y, z, rot=(0, 0, 0), s=1):
    """Kotak berisi litium hidroksida; mukanya berkisi, dan ada labelnya."""
    b, h, k = mat('badan penyerap', '#e4e8ee', .45, lapis=.35), mat('isi kisi', '#1c222c', .9), _baja('#b7c0cd', .3)
    with Kumpul() as g:
        kubus((2.1, 1.7, 2.1), (0, 0, 0), b, .12); kubus((1.72, .06, 1.16), (0, -.85, .3), h, .02); [kubus((.035, .05, 1.16), (-.78 + .195 * i, -.89, .3), k, 0) for i in range(9)]; [kubus((1.72, .05, .035), (0, -.89, -.22 + .173 * i), k, 0) for i in range(7)]
        kubus((1.72, .05, .5), (0, -.86, -.66), mat('label penyerap', '#2f8f5a', .5), .02); tulis('LiOH', .4, (0, -.9, -.67), '#ffffff'); [kubus((.1, .1, .1), (sx * .95, -.86, sz * .95), k, .02) for sx in (-1, 1) for sz in (-1, 1)]; pipa([(-.5, 0, 1.05), (-.5, 0, 1.35), (.5, 0, 1.35), (.5, 0, 1.05)], .07, k)
    return induk(g.isi, (x, y, z), rot, s)
def k11s_kabin():
    """Bagian dalam kapsul: jendela bundar menghadap Bumi, rak penyerap karbon dioksida, dan satu kotak yang melayang."""
    cx, cz, R, W = -3.5, 4.35, 1.75, 16; p = mat('dinding kapsul', '#c9d0da', .55, lapis=.2)
    def f(u, v):
        q = 2 * pi * u; c, s = cos(q), sin(q); d = min(W / max(abs(c), 1e-6), W / max(abs(s), 1e-6)); r = R + (d - R) * v; return (cx + r * c, 3, cz + r * s)
    lembar(f, 256, 2, p); k, g = _baja('#8f99a9', .3), mat('alur panel', '#7f8999', .8); pipa([(cx + (R + .08) * cos(q), 2.9, cz + (R + .08) * sin(q)) for q in [2 * pi * i / 72 for i in range(72)]], .24, k, siklik=True, sisi=10); [bola(.075, (cx + (R + .08) * cos(q), 2.64, cz + (R + .08) * sin(q)), _baja('#e2e7ee', .2), seg=16) for q in [2 * pi * i / 12 for i in range(12)]]
    bola(26, (cx - 6, 44, cz - 24.5), mat('bumi jendela', '#2a6cc4', .7, pijar=.85, ragam=.75, gelap='#dcecff', frek2=.12), seg=96); kubus((200, .2, 200), (0, 90, 0), pijar('gelap angkasa', '#020308', .02), 0); a = random.Random(9); [bola(.09, (cx - 6 + a.uniform(-9, 9), 40, cz + a.uniform(-2, 12)), pijar('bintang jendela', '#ffffff', 5), seg=8) for _ in range(26)]; [kubus((.05, .05, 16), (x, 2.96, 5), g, 0) for x in (-6.4, .1, 6.2)]; kubus((40, .05, .05), (0, 2.96, 1.55), g, 0); kubus((40, .05, .05), (0, 2.96, 7.1), g, 0)
    h = mat('rak kapsul', '#5b6675', .5, logam=.3); kubus((5.9, 1.2, .22), (3.1, 2.4, 1.75), h, .04); kubus((5.9, 1.2, .22), (3.1, 2.4, 4.25), h, .04); [kubus((.2, 1.2, 2.7), (x, 2.4, 3.0), h, .04) for x in (.2, 3.1, 6.0)]; kubus((5.7, .1, 2.4), (3.1, 2.9, 3.0), mat('lubang rak', '#222933', .9), 0); _penyerap(1.65, 2.3, 2.98); _penyerap(-.75, -.6, 1.5, (.16, -.24, .34), .95)
    a = random.Random(4); [kubus((.32, .1, .2), (1.0 + .55 * i, 2.9, 5.55 + .5 * j), pijar('tombol' + w, w, 2.2) if a.random() < .5 else mat('tombol mati', '#8b95a5', .5), .03) for j in range(3) for i in range(9) for w in [a.choice(('#ffcf5a', '#66e08f', '#7ac8ff'))]]
    b = mat('pegangan', '#2f6fd8', .4, lapis=.4); [pipa([(x, 2.95, z), (x, 2.5, z), (x + 1.6, 2.5, z), (x + 1.6, 2.95, z)], .09, b) for x, z in ((-6.6, 1.0), (-1.2, 6.55))]; pipa([(6.9, 2.9, 7.5), (6.7, 2.4, 5.2), (7.3, 2.3, 3.0), (6.9, 2.9, .2)], .12, mat('kabel kapsul', '#e0873a', .6)); antara((3.3, -1.4, 1.0), (4.2, -1.5, 1.35), .06, mat('pena', '#e6b52f', .4)); antara((4.2, -1.5, 1.35), (4.33, -1.51, 1.4), .05, mat('ujung pena', '#2a2f38', .5), .01)
    with Kumpul() as n: kubus((1.3, .06, 1.7), (0, 0, 0), mat('kertas melayang', '#fbf8ee', .9), .01); [kubus((.9 - (.3 if i == 5 else 0), .02, .05), (0 - (.15 if i == 5 else 0), -.04, .55 - .2 * i), mat('tinta melayang', '#5a6472', .9), 0) for i in range(6)]
    induk(n.isi, (-4.6, -.9, 1.35), (-.25, .3, .2)); langit([(-1, '#2a303b'), (0, '#a7b4c8'), (1, '#e9eff8')], .5); lampu((-5, -7, 8), 620, 4, '#ffffff', (0, 1, 3)); lampu((6, -6, 7), 420, 4, '#dbe8ff', (1, 1, 3)); lampu((0, -4, .2), 120, 4, '#ffe8c8', (0, 1, 3)); kamera((.2, -11.8, 3.4), (.05, 0, 3.2), 34); return dict(terang=.08)
def k11s_helm():
    """Helm antariksawan 60 x 60 dari depan."""
    p, e, k = mat('helm putih', '#f6f7f9', .3, lapis=.7), mat('kaca helm', '#1d2f55', .06, logam=.3, lapis=1), _baja('#b9c2cf', .25); bola(2.45, (0, 0, .25), p, seg=96); bola(2.0, (0, -.92, .3), e, (1, .92, .86), 96); pipa([(1.98 * cos(q), -1.12 - .35 * (1 - abs(cos(q)) ** 3) + .02, .3 + 1.7 * sin(q)) for q in [2 * pi * i / 64 for i in range(64)]], .13, mat('bingkai helm', '#e9ecf1', .35, lapis=.5), siklik=True, sisi=8); [silinder(.62, .3, (s * 2.52 - .15 * (s > 0) - (-.15) * (s < 0) - .15, 0, .2), k, .08, (0, pi / 2, 0)) for s in (-1, 1)]; bubut([(1.55, -2.55), (2.0, -2.55), (2.08, -2.3), (1.95, -1.75), (1.6, -1.6)], k, seg=96); return _selesai(6, 6)

# ---------- pelajaran 14: bahan yang ada di dapur ----------
def k11s_dapur():
    """Semangkuk tepung 500 g, seteko santan 1.000 mL, dan semangkuk kelapa parut 600 g; resepnya tertempel di dinding."""
    _mangkuk(-4.3, .5, 1.75, '#4f86c0'); bola(1, (-4.3, .5, .85), mat('tepung', '#fbfbf8', .95, benjol=.5, frek=18), (1.56, 1.56, .85), 64, goyang=.12, frek=3); _teko(-.1, .7, h=3.0, r=1.15, penuh=.84); _mangkuk(4.2, .5, 1.75, '#d9694a'); _kelapa(4.2, .5, .85, 1.5, 340, 5, .55, .3)
    for x, t in ((-4.3, '500 g'), (0, '1.000 mL'), (4.2, '600 g')): _kartu(x, -2.35, t, .5)
    with Kumpul() as g:
        kubus((4.3, .05, 2.75), (0, 0, 0), mat('kertas resep', '#fffaf0', .9), .02); tulis('Resep 100 kue', .4, (0, -.05, .92), '#b3402a'); [tulis(t, .34, (0, -.05, .32 - .52 * i), '#3a3f4a') for i, t in enumerate(('300 g tepung', '800 mL santan', '400 g kelapa'))]; bola(.13, (0, -.08, 1.25), mat('paku payung', '#2f6fd8', .3, lapis=.6), seg=20)
    induk(g.isi, (3.1, 4.9, 3.55), (0, 0, 0), .84); u = mat('ubin dapur', '#dfeef0', .25, lapis=.6); [kubus((1.52, .12, 1.52), (-16 + 1.6 * i, 5.2, .7 + 1.6 * j), u, .04) for i in range(21) for j in range(8)]; kubus((40, .1, 16), (0, 5.32, 7), mat('nat ubin', '#b7c9cc', .9), 0)
    _meja_studio('#c98f58', '#94602f'); lampu((1, 3.6, 8), 260, 4, '#ffffff', (0, 1, 1)); kamera((0, -13.0, 6.1), (0, .3, 1.9), 37); return dict(terang=.1)

# ---------- pelajaran 15: soda kue, cuka, dan balon ----------
def _labu(x, y, isi, R, sisa=0, w='#e2483d'):
    """Labu erlenmeyer berisi cairan; balon berjari-jari R terpasang di lehernya. sisa: jari-jari gundukan serbuk di dasar labu."""
    k = kaca_jernih('kaca labu', '#9cc3d4', .75); L = [(0, 0), (1.42, 0), (1.52, .1), (1.45, .42), (.46, 2.45), (.43, 3.05), (.5, 3.12)]; o = bubut(L + [(.42, 3.12), (.35, 3.05), (.38, 2.42), (1.36, .42), (1.4, .16), (0, .1)], k, (x, y, 0), seg=112)
    c = bubut([(0, .12), (1.38, .12), (1.36, .4), (1.0, 1.15), (0, 1.15)], cairan('isi labu' + isi, isi, .5, .03), (x, y, 0)); tanpa_bayang(o, c)
    if sisa: bola(1, (x, y, .14), mat('soda kue', '#ffffff', .95, benjol=.6, frek=16, pijar=.12), (sisa, sisa, sisa * .42), 64, goyang=.1, frek=4)
    zc = 3.3 + R * 1.06; a0 = math.asin(.42 / R); P = [(.5, 2.72), (.52, 3.1), (.46, 3.24)] + [(R * sin(a0 + (pi - a0) * i / 40), zc - 1.1 * R * cos(a0 + (pi - a0) * i / 40)) for i in range(1, 41)]; bubut(P, mat('balon labu' + w, w, .2, lapis=.8, sss=.1), (x, y, 0), seg=96); pipa([(x + .51 * cos(q), y + .51 * sin(q), 2.74) for q in [2 * pi * i / 32 for i in range(32)]], .06, mat('balon labu' + w, w, .2, lapis=.8, sss=.1), siklik=True)
def k11s_balon_soda():
    """Tiga labu berisi cuka yang sama banyak dengan soda kue satu, dua, dan tiga sendok; balon kedua dan ketiga sama besar."""
    for x, R, sisa, n in ((-4.5, .98, 0, 1), (0, 1.235, 0, 2), (4.5, 1.235, .95, 3)):
        _labu(x, .5, '#f0dfa0' if n < 2 else '#cfe6ee', R, sisa); _kartu(x, -2.75, f'{n} sendok', .42)
    _meja_studio('#c9a27a', '#9a744e'); layar('#cfe3ef', 40, 9, 20, 4, -.2, mat('dinding soda', '#bcd6e6', .95)); lampu((1, 6, 9), 460, 4, '#ffffff', (0, 0, 2)); kamera((0, -14.6, 6.0), (0, 0, 2.45), 36); return dict(terang=.1)
def k11s_balon():
    """Balon merah 100 x 120; lehernya di tepi bawah."""
    R = 4.55; a0 = math.asin(.62 / R); zc = .55; bubut([(.95, -5.95), (.98, -5.6), (.72, -5.3), (.62, -4.75)] + [(R * sin(a0 + (pi - a0) * i / 48), zc - 1.1 * R * cos(a0 + (pi - a0) * i / 48)) for i in range(1, 49)], mat('balon labu#e2483d', '#e2483d', .2, lapis=.8, sss=.1), seg=128); return _selesai(12, 4)


# ---------- pelajaran 16: berondong jagung ----------
def _berondong(letak, benih=1, u=1, nama='berondong'):
    """Berondong jagung di titik-titik letak, dilebur menjadi satu jala; bentuknya tiga macam."""
    from mathutils import Euler, Matrix
    a = random.Random(benih); ev, ef = _elipsoid(1, 1, 1, 12, 7); m = mat('berondong', '#fff6dc', .7, sss=.3, ragam=.35, gelap='#f0cf86', frek2=2.4)
    for j in range(3):
        V, F = [], []
        for i in range(8):
            r = a.uniform(.15, .24); q, t = a.uniform(0, 2 * pi), a.uniform(-1, 1); d = .2 if i else 0; c = (d * cos(q) * (1 - t * t) ** .5, d * sin(q) * (1 - t * t) ** .5, d * t * .8); n = len(V); V += [(c[0] + r * x * a.uniform(.93, 1.07), c[1] + r * y * a.uniform(.93, 1.07), c[2] + r * z) for x, y, z in ev]; F += [[k + n for k in f] for f in ef]
        D = [(p, [list(x) for x in (Euler((a.uniform(0, 6), a.uniform(0, 6), a.uniform(0, 6))).to_matrix() * (u * a.uniform(.85, 1.15)))]) for i, p in enumerate(letak) if i % 3 == j]
        if D: o = _banyak(V, F, D, m, nama); [setattr(p, 'use_smooth', True) for p in o.data.polygons]
def _biji(letak, benih=2, u=1):
    from mathutils import Euler
    a = random.Random(benih); _banyak(*_elipsoid(.13, .095, .17, 14, 9), [(p, [list(x) for x in (Euler((a.uniform(1.2, 1.9), a.uniform(-.3, .3), a.uniform(0, 6))).to_matrix() * (u * a.uniform(.88, 1.12)))]) for p in letak], mat('biji jagung', '#d98f1c', .22, lapis=.9, sss=.15, ragam=.3, gelap='#a65f0e', frek2=1.6), 'biji jagung')
def k11s_berondong():
    """Semangkuk berondong jagung; di depannya sejumput biji yang tidak mekar."""
    a = random.Random(5); x, y, r = -1.5, .9, 2.75; _mangkuk(x, y, r, '#c8372d'); P = []
    for _ in range(360):
        q, d = a.uniform(0, 2 * pi), 2.18 * a.random() ** .5; P.append((x + d * cos(q), y + d * sin(q), 1.98 + 1.1 * (1 - (d / 2.3) ** 2) * a.uniform(.7, 1.04)))
    bola(1, (x, y, 1.5), mat('isi berondong', '#f3dfae', .9), (2.4, 2.4, 1.05), 48); _berondong(P, 3, 1.15); _berondong([(x + dx, y + dy, .22) for dx, dy in ((-3.6, -1.5), (-3.0, -2.3), (-1.7, -2.9), (3.3, .4), (-4.2, -.5), (.2, -3.1))], 8, 1.1)
    B = []
    for _ in range(4000):
        q, d = a.uniform(0, 2 * pi), 1.35 * a.random() ** .5; p = (3.75 + d * cos(q), -.35 + .8 * d * sin(q), .11)
        if len(B) < 26 and all(math.hypot(p[0] - k[0], p[1] - k[1]) > .27 for k in B): B.append(p)
    _biji(B, 4, 1.15); _kartu(3.75, -2.75, 'tidak mekar', .34); _meja_studio('#c98f58', '#94602f'); layar('#e8d9b8', 40, 9, 20, 4, -.2, mat('dinding berondong', '#dcc79a', .95)); lampu((1, 6, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((0, -12.0, 6.6), (.15, -.1, 1.15), 36); return dict(terang=.1)

# ---------- pelajaran 17: emas dan batu kapur ----------
def _cincin(x, y, z, R, r, w, rot=(pi / 2, 0, 0)):
    """Cincin polos setengah bulat."""
    P = [(R - .02 + r * cos(q) * .55, r * sin(q) * 1.25) for q in [2 * pi * i / 28 for i in range(29)]]; return bubut(P, mat('emas ' + w, w, .13, logam=1), (x, y, z), seg=128, rot=rot, tutup=False)
def k11s_emas():
    """Dua cincin pada bantalan: emas 24 karat yang kuning pekat, dan emas 18 karat yang lebih pucat."""
    k = mat('beludru', '#22335c', .95, sss=.1)
    for x, w, t in ((-3.0, '#f5b21d', '24 karat'), (3.0, '#e6c07c', '18 karat')):
        lembar(lambda u, v, x=x: (x + 4.8 * (u - .5), 1.0 + 2.9 * (v - .5), .32 + .85 * sin(pi * u) ** .4 * sin(pi * v) ** .5 - .5 * max(0, 1 - abs(v - .5) * 9) * sin(pi * u) ** .5), 60, 60, k); _cincin(x, 1.0, 2.12, 1.5, .3, w, (pi / 2, 0, .35 if x < 0 else -.35)); _kartu(x, -2.3, t, .5)
    _meja_studio('#7a4f34', '#4f301d'); layar('#6f6a72', 40, 9, 20, 4, -.2, mat('dinding emas', '#8b8792', .95)); p = pijar('panel emas', '#fff3dc', 3); [kubus((3.4, .06, 2.4), (sx * 6.5, -7, 7), p, .05, (.8, 0, sx * .5)) for sx in (-1, 1)]; lampu((1, 5, 8), 420, 4, '#ffffff', (0, 0, 1)); kamera((0, -12.6, 5.4), (0, 0, 1.6), 37); return dict(terang=.12)
def k11s_sampel():
    """Tiga sel 8 x 6: bongkah marmer, batu kapur, dan tiga batang kapur tulis."""
    for x, w, g, b, f in ((-8, '#f4f4f2', '#a9b0ba', 11, .9), (0, '#d9c79c', '#a98e5c', 5, 1.4)):
        a = random.Random(b); o = bola(1, (x, 0, -.15), mat('batu' + w, w, .55 if x else .9, ragam=.75 if x == -8 else .5, gelap=g, frek2=f, benjol=.35 if x else 1, frek=5, lapis=.3 if x else 0), (3.5, 2.5, 2.55), 13, (.3, .2, a.uniform(0, 3)), goyang=.42, frek=1.25); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
    c = mat('batang kapur', '#fbfbf8', .9, benjol=.25, frek=30); [antara((8 - 3.3 + dx, dy, z), (8 + 2.9 + dx, dy + .5, z + .3), .8, c, .66, tumpul=.1) for dx, dy, z in ((.1, .8, -1.4), (.3, -1.1, -1.35), (.25, -.2, .05))]; return _selesai(24, 18)

# ---------- pelajaran 18: sirup ----------
def k11s_sirup():
    """Segelas kecil sirup yang pekat dan seteko besar sirup yang encer; di tengahnya botol sirup dan sendok."""
    k = kaca_jernih('kaca sirup', '#9cc3d4', .7)
    for x, r, h, isi, w, a in ((-3.5, .95, 2.2, 1.45, '#9c1028', .93), (3.1, 1.75, 3.9, 3.1, '#f08c98', .6)): o = wadah(r, h, .07, k, (x, .6, 0), bulat=.15, bibir=.07); tanpa_bayang(o, bubut([(0, .09), (r - .16, .09), (r - .08, .2), (r - .08, isi), (0, isi)], cairan('sirup' + w, w, a, .04), (x, .6, 0)))
    pipa([(3.1 + 1.72, .6, 3.2), (3.1 + 2.55, .6, 3.1), (3.1 + 2.6, .6, 1.2), (3.1 + 1.72, .6, .95)], .13, k); b = bubut([(0, 0), (.72, 0), (.78, .1), (.78, 2.2), (.6, 2.65), (.26, 3.1), (.24, 3.75), (0, 3.75)], cairan('isi botol sirup', '#8f0c22', .97, .06), (-.65, 2.0, 0)); silinder(.3, .4, (-.65, 2.0, 3.7), mat('tutup sirup', '#f2c230', .4, lapis=.4), .06); lembar(lambda u, v: (-.65 + .79 * cos(pi * (1.1 + .8 * u)), 2.0 + .79 * sin(pi * (1.1 + .8 * u)), .55 + 1.15 * v), 40, 2, mat('label sirup', '#fff6df', .7)); tulis('SIRUP', .36, (-.65, 1.19, 1.13), '#a8152c')
    s = _baja('#d5dae2', .14); lembar(lambda u, v: (lambda q: (-.55 + .55 * v * cos(q), -1.35 + .38 * v * sin(q), .3 - .22 * (1 - v ** 2)))(2 * pi * u), 64, 16, s, tebal=.03); lembar(lambda u, v: (lambda q: (-.55 + .47 * v * cos(q), -1.35 + .32 * v * sin(q), .275))(2 * pi * u), 64, 4, mat('sirup sendok', '#9c1028', .08, lapis=1)); pipa([(-.08, -1.3, .3), (.5, -1.2, .38), (1.6, -1.0, .12)], .05, s)
    _kartu(-3.5, -2.3, '200 mL', .46); _kartu(3.1, -2.3, '1.000 mL', .46); _meja_studio('#d9b48a', '#b58a5c'); layar('#dfe9e4', 40, 9, 20, 4, -.2, mat('dinding sirup', '#cfe0d9', .95)); lampu((1, 6, 8), 480, 4, '#ffffff', (0, 0, 1)); kamera((0, -12.6, 5.6), (0, 0, 1.7), 36); return dict(terang=.1)

# ---------- pelajaran 19: tabung elpiji ----------
def _tabung_elpiji(x, y, z=0, s=1, putar=0):
    """Tabung elpiji 3 kg yang hijau, setinggi 3 s."""
    h, k = mat('hijau elpiji', '#3fa04c', .35, lapis=.5), _baja('#c9973f', .3)
    with Kumpul() as g:
        silinder(.82, .32, (0, 0, 0), h, .04); bubut([(0, .2), (.55, .2), (.95, .42), (1.08, .8), (1.08, 1.45), (.95, 1.85), (.5, 2.1), (.2, 2.16), (0, 2.16)], h, seg=96); pipa([(1.085 * cos(q), 1.085 * sin(q), 1.12) for q in [2 * pi * i / 64 for i in range(64)]], .035, h, siklik=True); silinder(.17, .42, (0, 0, 2.1), k, .04); silinder(.24, .16, (0, 0, 2.42), k, .04)
        pipa([(.72 * cos(q), .72 * sin(q), 2.92) for q in [2 * pi * i / 64 for i in range(64)]], .085, h, siklik=True, sisi=8); [antara((.72 * cos(q), .72 * sin(q), 2.92), (.62 * cos(q), .62 * sin(q), 1.95), .09, h) for q in (.5, .5 + pi / 2, .5 + pi, .5 + 1.5 * pi)]; tulis('3 kg', .52, (0, -1.1, 1.02), '#ffffff', tebal=.03)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def k11s_elpiji():
    """Kubus gas karbon dioksida bersisi 1,7 meter di samping satu tabung elpiji 3 kg dan seorang anak; semuanya berskala sama."""
    from adegan_gerak import orang, DIAM
    a, x, y = 4.0, -.6, 1.2; kubus((a, a, a), (x, y, a / 2 + .01), mat('gas dioksida', '#58a8e8', .15, alfa=.2, lapis=.6), .02); e = mat('rusuk gas', '#1f6fc0', .5); S = [(x + sx * a / 2, y + sy * a / 2, sz * a + .02) for sx, sy, sz in ((-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1))]; [antara(S[i], S[j], .035, e) for i, j in ((0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7))]
    b = random.Random(7); m1, m2 = mat('atom O kecil', '#d9302c', .3, lapis=.6), mat('atom C kecil', '#33373f', .3, lapis=.6)
    T = []
    for _ in range(3000):
        p = Vector((x + b.uniform(-1.8, 1.8), y + b.uniform(-1.8, 1.8), b.uniform(.2, 3.85)))
        if len(T) < 40 and all((p - q).length > .78 and math.hypot(p.x - q.x, (p.z - q.z) + .3 * (p.y - q.y)) > .34 for q in T): T.append(p)
    for p in T:
        d = Vector((b.gauss(0, 1), b.gauss(0, 1), b.gauss(0, 1))).normalized() * .13; bola(.085, tuple(p), m2, seg=16); [bola(.08, tuple(p + d * t), m1, seg=16) for t in (-1, 1)]
    _tabung_elpiji(-4.1, -1.2, 0, .37 * .95, .15)
    with Kumpul() as g: orang(dict(leher=(0, 2.0), siku=((-.25, .95), (.55, 1.15)), tangan=((-.2, .1), (1.25, 1.25)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), '#e0873a', '#33415c', -1)
    induk(g.isi, (3.6, -.4, 1.78), (0, 0, .35), .72); f = mat('lantai elpiji', '#e4d6bf', .55, lapis=.25); [kubus((1.96, 1.96, .2), (-15 + 2 * i, -7 + 2 * j, -.1), f, .02) for i in range(16) for j in range(13)]; kubus((60, 40, .1), (0, 8, -.12), mat('nat lantai', '#b7a88f', .9), 0); layar('#d5e4ea', 60, 14, 24, 5, -.4, mat('dinding elpiji', '#cfe1e8', .95)); lampu((-6, -7, 10), 1000, 4, '#fff0d8', (0, 0, 1.5)); lampu((7, -5, 7), 380, 5, '#dbe8ff', (0, 0, 1.5)); lampu((0, 7, 9), 420, 5, '#ffffff', (0, 0, 2)); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); kamera((.2, -13.2, 4.6), (-.1, 0, 1.95), 37); return dict(terang=.08)
def k11s_tabung():
    """Tabung elpiji 60 x 72 untuk alat."""
    _tabung_elpiji(0, 0, -3.35, 2.2); return _selesai(7.2, 8)
