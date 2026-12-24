"""Fisika Kelas 11 bab 6, Kalor. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_gerak import cakram, cincin, kapsul, profil
from adegan_hijau import _api, _cahaya_gambar, cincin_datar
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _dalam, _meja_studio, _padang, _siang

BIRU, JINGGA, HIJAU, MERAH = '#2f62d9', '#f0a02e', '#37a06b', '#d9493a'
HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, w='#2b2f38', rot=(pi / 2, 0, 0), tebal=.003, **o): return _teks(isi, ukuran, pos, mat('tulis' + w, w, .6), rot, tebal, huruf=HURUF, **o)

# ---------- benda yang dipakai berulang ----------
def _baja(w='#c6ccd6', kasar=.22): return mat('baja' + w, w, kasar, logam=1)
def _es(x, y, z, s, benih=0, alfa=.72):
    a = random.Random(benih); return kubus((s, s * a.uniform(.85, 1.1), s * a.uniform(.8, 1)), (x, y, z), mat('es batu' + str(alfa), '#d3edf8', .06, lapis=1, alfa=alfa, benjol=.1, frek=4), s * .16, tuple(a.uniform(-.5, .5) for _ in range(2)) + (a.uniform(0, 1.5),))
def _mangkuk(x, y, r, w, air='#bfe3f2', isi=.78, alfa=.6):
    """Mangkuk keramik setinggi .72 r berisi air."""
    h = .72 * r; P = [(0, .05 * r), (.42 * r, .05 * r), (.44 * r, 0), (.52 * r, 0), (.55 * r, .08 * r)] + [(r * (.55 + .45 * sin(pi / 2 * i / 10)), h * (1 - cos(pi / 2 * i / 10)) * .92 + .08 * r) for i in range(1, 11)]
    D = [(r * .97, h * 1.02), (r * .93, h)] + [(r * (.5 + .42 * sin(pi / 2 * (10 - i) / 10)), h * (1 - cos(pi / 2 * (10 - i) / 10)) * .9 + .14 * r) for i in range(1, 11)] + [(0, .14 * r)]
    bubut(P + D, mat('keramik' + w, w, .22, lapis=.8), (x, y, 0), seg=112); z = h * isi + .06 * r; silinder(r * .885, .03, (x, y, z), cairan('air mangkuk' + air, air, alfa, .02), .01, seg=96); return z + .03
def _dinding_ubin(y, a='#a9cbbf', nx=10, nz=7, u=1.52, z0=.75):
    m = mat('ubin dapur' + a, a, .35, lapis=.5); [kubus((u, .2, u), (i * (u + .08), y, z0 + j * (u + .08)), m, .06) for i in range(-nx, nx + 1) for j in range(nz)]

# ---------- pelajaran 1: suhu ----------
def f11k_mangkuk():
    """Tiga mangkuk air: berisi es, air biasa, dan air hangat yang beruap."""
    z = _mangkuk(-4.2, 0, 1.75, '#5f8fc4', '#9fd4ee', .8); [_es(-4.2 + x, y, z + dz, s, i) for i, (x, y, dz, s) in enumerate(((-.7, .1, .02, .62), (.1, .55, .05, .58), (.55, -.35, .03, .66), (-.25, -.65, .04, .56), (.95, .4, .0, .5), (-.95, .75, 0, .5), (.1, -.05, .1, .5)))]
    _mangkuk(0, 0, 1.75, '#efe6d3', '#c4e2ea', .8); _mangkuk(4.2, 0, 1.75, '#d9694a', '#cfe4ea', .8); [kepulan(4.2 + x, y, 1.5, 2.5, .3, '#ffffff', 9, (.12, 0), .2, b) for x, y, b in ((-.6, 0, 3), (.45, .2, 8))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja mangkuk', '#d9ae78', '#b7864f', .5, 'X', .42, .3), .05); layar('#dfe8e6', 40, 9, 20, 3, -.2, mat('dinding mangkuk', '#d7e4e0', .95)); h = mat('kain lap', '#f3f0e8', .95, benjol=.4, frek=40); kubus((2.6, 1.7, .12), (7.6, 1.7, .06), h, .05, (0, 0, .3)); kubus((2.5, 1.6, .12), (7.65, 1.75, .18), h, .05, (0, 0, .22)); [kubus((.16, 1.62, .13), (7.65 + dx, 1.75, .18), mat('garis lap', '#5f8fc4', .95), .04, (0, 0, .22)) for dx in (-.8, .8)]
    _dalam(); lampu((-6, -6, 9), 1100, 3, '#fff0d8', (0, 0, .6)); lampu((8, -4, 6), 300, 5, '#dbe8ff', (0, 0, .6)); lampu((3, 6, 7), 420, 4, '#ffffff', (3, 0, 2)); kamera((0, -15.0, 7.2), (.1, .1, 1.05), 43); return dict(terang=.1)

# ---------- pelajaran 2: skala suhu ----------
def f11k_oven():
    """Oven berisi kue, di sebelahnya kartu resep bertuliskan 350 derajat Fahrenheit."""
    b, h, k = mat('badan oven', '#e9ecef', .3, lapis=.6), mat('hitam oven', '#23262e', .25, lapis=.8), _baja('#c9ced8'); x0 = -2.2
    kubus((6.6, 3.6, .3), (x0, .3, .15), h, .05); kubus((6.6, 3.6, .3), (x0, .3, 6.15), b, .08); [kubus((.35, 3.6, 5.9), (x0 + s * 3.12, .3, 3.15), b, .05) for s in (-1, 1)]; kubus((6.4, .2, 5.9), (x0, 2.0, 3.15), h, .02); kubus((6.0, 3.2, .1), (x0, .3, .5), h, .02); kubus((6.0, 3.2, .1), (x0, .3, 4.75), h, .02)
    kubus((6.0, .3, 1.1), (x0, -1.4, 5.45), b, .06)
    for i, x in enumerate((-2.1, 0, 2.1)):
        cakram(x0 + x, -1.62, 5.45, .36, .25, k, .05); kubus((.07, .06, .3), (x0 + x + (.12, 0, -.1)[i], -1.78, 5.45 + .12), mat('tanda kenop', MERAH, .4), .01, (0, (.7, 0, -.6)[i], 0)); [antara((x0 + x + .46 * sin(a), -1.56, 5.45 + .46 * cos(a)), (x0 + x + .54 * sin(a), -1.56, 5.45 + .54 * cos(a)), .016, h, seg=8) for a in [rad(-135 + 30 * j) for j in range(10)]]
    [kubus(u, (x0 + x, -1.45, z), h, .05) for u, x, z in (((5.95, .28, .55), 0, .75), ((5.95, .28, .5), 0, 4.45), ((.5, .28, 3.7), -2.72, 2.6), ((.5, .28, 3.7), 2.72, 2.6))]; kubus((4.95, .05, 3.25), (x0, -1.45, 2.6), mat('kaca oven', '#ffe2bb', .03, lapis=1, alfa=.09), 0); antara((x0 - 2.3, -1.85, 4.5), (x0 + 2.3, -1.85, 4.5), .1, k); [antara((x0 + s * 2.1, -1.5, 4.5), (x0 + s * 2.1, -1.85, 4.5), .08, k) for s in (-1, 1)]
    [antara((x0 - 2.7, y, 1.7), (x0 + 2.7, y, 1.7), .035, k, seg=10) for y in [-.9 + .3 * i for i in range(9)]]; bubut([(0, 0), (1.45, 0), (1.62, .95), (1.7, .98), (1.55, 1.0), (1.4, .1), (0, .1)], mat('loyang', '#5b626f', .35, logam=.8), (x0, .1, 1.74)); bubut([(0, .1), (1.45, .1), (1.56, .95), (1.5, 1.25), (1.1, 1.5), (.5, 1.62), (0, 1.64)], mat('kue bolu', '#d38a3c', .8, benjol=.5, frek=9, ragam=.5, gelap='#a65a1f', frek2=2.5), (x0, .1, 1.74)); titik((x0, .3, 4.3), 150, '#ffb765', .25); titik((x0, -.7, .95), 60, '#ff8a3a', .2); [antara((x0 - 2.6, y, 4.62), (x0 + 2.6, y, 4.62), .05, pijar('elemen', '#ff6a2a', 5), seg=10) for y in (-.4, .4, 1.2)]
    p = mat('kartu resep', '#fffaf0', .85)
    with Kumpul() as g:
        kubus((3.7, .07, 4.7), (0, 0, 2.35), p, .03); tulis('BOLU VANILA', .34, (0, -.045, 4.25), '#7a4526'); tulis('350 °F', .98, (0, -.045, 3.35), '#d2452f'); [kubus((w, .02, .07), (-1.4 + w / 2, -.045, 2.45 - .34 * i), mat('garis resep', '#b9ab95', .9), 0) for i, w in enumerate((2.8, 2.5, 2.7, 1.9, 2.6, 2.2))]
    induk(g.isi, (4.15, .15, .06), (-.16, 0, .1)); kubus((1.6, 1.6, .3), (4.2, 1.2, .15), kayu('dudukan kartu', '#b98350', '#8a5a30', 1), .05); bubut([(0, 0), (.7, 0), (.72, .06), (1.15, .55), (1.28, 1.05), (1.33, 1.08), (1.2, 1.1), (1.05, .58), (.6, .12), (0, .1)], mat('mangkuk adonan', '#8fbcd0', .25, lapis=.8), (7.4, -.2, 0)); silinder(1.17, .04, (7.4, -.2, .88), mat('adonan', '#f6dc9a', .4, lapis=.5), .01); pipa([(7.6, -.3, .9), (8.2, .2, 1.9), (8.7, .6, 2.7)], .1, kayu('spatula', '#c98d52', '#965f33', 1)); [bola(.34, p_, mat('telur', '#f0c9a0', .5, sss=.2), (1, 1, 1.25), rot=(.3, 1.2, r_)) for p_, r_ in (((2.1, -1.8, .33), .2), ((2.85, -2.1, .33), 1.4))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja oven', '#d3a269', '#ad7a45', .5, 'X', .42, .3), .05); _dinding_ubin(4.6, '#c9dcd2'); _dalam(); lampu((-6, -8, 10), 1300, 3.5, '#fff0d8', (0, 0, 2.4)); lampu((9, -5, 7), 360, 5, '#dbe8ff', (2, 0, 2)); kamera((1.2, -17.2, 5.6), (1.05, 0, 2.95), 42); return dict(terang=.08)

# ---------- pelajaran 3: kalor jenis ----------
def f11k_gurun():
    """Dua kotak pameran: gurun yang sama pada siang dan malam hari, masing-masing dengan termometer."""
    k = kayu('bingkai pameran', '#8a5f3e', '#5f3d26', .5, 'X', .45, .3); W, T, Dl = 7.5, 5.6, 4.6
    for s, langit_, pasir, gelap in ((-1, '#7fc0ee', '#e8bd76', '#cf9a50'), (1, '#152042', '#8790b0', '#5d668a')):
        x0 = s * 4.0; [kubus(u, (x0 + x, y, z), k, .06) for u, x, y, z in (((W + .3, Dl, .3), 0, 0, -.15), ((W + .3, Dl, .3), 0, 0, T + .15), ((.3, Dl, T), -W / 2, 0, T / 2), ((.3, Dl, T), W / 2, 0, T / 2))]
        kubus((W, .1, T), (x0, Dl / 2 - .1, T / 2), pijar('langit pameran' + langit_, langit_, .9 if s < 0 else .55), 0); m = mat('pasir pameran' + pasir, pasir, .9, benjol=.25, frek=30, jarak=.01, ragam=.3, gelap=gelap, frek2=2)
        lembar(lambda u, v, x0=x0, s=s: (x0 + (u - .5) * (W - .3), -Dl / 2 + .1 + v * (Dl - .3), .55 + .55 * sin(2.2 * u * pi + .5) * sin(pi * v * .9) + 1.15 * v * exp_(-((u - .3) / .22) ** 2) + .75 * v * exp_(-((u - .85) / .17) ** 2) + .035 * sin(60 * u + 20 * v)), 160, 60, m)
        kubus((W - .3, .05, .6), (x0, -Dl / 2 + .1, .3), m, 0)
        if s < 0: o = cakram(x0 + 1.9, Dl / 2 - .25, 4.55, .55, .05, pijar('matahari pameran', '#fff2b8', 6), .01); titik((x0 + 1.4, -.6, 4.7), 260, '#ffdf9e', .3)
        else:
            a = random.Random(5); [bola(a.uniform(.02, .045), (x0 + a.uniform(-3.4, 3.4), Dl / 2 - .2, a.uniform(2.6, 5.4)), pijar('bintang pameran', '#eef3ff', 5), seg=10) for _ in range(60)]; cakram(x0 + 1.9, Dl / 2 - .22, 4.5, .5, .05, pijar('bulan pameran', '#f3f0dc', 2.2), .01); cakram(x0 + 2.12, Dl / 2 - .29, 4.62, .44, .05, pijar('langit pameran' + langit_, langit_, .55), .01); titik((x0 + 1.4, -.6, 4.7), 70, '#a9c2ff', .4)
        # kaktus dan termometer
        c = mat('kaktus' + str(s), '#4f8f57' if s < 0 else '#3b6276', .7, benjol=.3, frek=14); xk = x0 - 2.35; kapsul((xk, -.2, .4), (xk, -.2, 2.4), .3, c); [(pipa([(xk, -.2, z), (xk + q * .75, -.2, z), (xk + q * .78, -.2, z + .25), (xk + q * .78, -.2, z + .9)], .19, c), bola(.19, (xk + q * .78, -.2, z + .9), c)) for q, z in ((1, 1.1), (-1, 1.5))]
        xt = x0 + .35; pl = mat('papan termometer', '#fbfaf4', .5, lapis=.4); kubus((1.0, .14, 3.5), (xt, -1.35, 2.15), pl, .14); mr = pijar('cairan suhu', '#e0301e', 1.1); isi = 2.35 if s < 0 else .62; bola(.24, (xt, -1.5, .85), mr); antara((xt, -1.47, .85), (xt, -1.47, .95 + isi), .085, mr); antara((xt, -1.47, .95 + isi), (xt, -1.47, 3.6), .085, mat('pipa kosong', '#cfd6e0', .3)); [kubus((.22 if i % 2 else .32, .02, .035), (xt + .33, -1.43, 1.15 + .28 * i), mat('garis termometer', '#2b2f38', .7), 0) for i in range(9)]
        [kubus((.12, .12, 1.2), (xt, -1.28, .1), k, .02)]
    kubus((40, 30, .4), (0, 4, -.5), mat('meja pameran', '#4a5268', .5, lapis=.3), .02); layar('#39415a', 40, 8, 20, 3, -.5, mat('dinding pameran', '#5b6684', .95)); langit([(-1, '#39415a'), (0, '#aab4cc'), (1, '#e6ecfa')], .42); lampu((-8, -9, 9), 700, 4, '#fff0d8', (-4, 0, 2)); lampu((8, -9, 7), 190, 5, '#bcd0ff', (4, 0, 2)); kamera((0, -21.6, 4.4), (0, 0, 2.66), 42); return dict(terang=.08)
def exp_(v): return math.exp(v)

# ---------- pelajaran 4: percobaan Joule ----------
def f11k_bor():
    """Bor listrik menembus balok kayu; asap tipis keluar dari lubangnya."""
    w = kayu('balok dibor', '#cf9b5e', '#a06f38', .8, 'X', .55, .1); kubus((4.6, 3.0, 4.1), (-3.6, .2, 2.05), w, .08); b, h, k = mat('badan bor', '#2f8f8a', .4, lapis=.5), mat('karet bor', '#262a33', .6), _baja('#aab1bd', .25); z = 3.13
    antara((-1.5, -.6, z), (.6, -.6, z), .13, k); [pipa([(-1.35 + 1.9 * t, -.6 + .15 * cos(q + 26 * t), z + .15 * sin(q + 26 * t)) for t in [i / 60 for i in range(61)]], .045, k, jenis='POLY') for q in (0, pi)]
    r90 = (0, pi / 2, 0); bubut([(0, 0), (.3, 0), (.5, .3), (.52, 1.0), (.62, 1.08), (.62, 1.35), (0, 1.35)], h, (.45, -.6, z), rot=r90); bubut([(0, 0), (.72, 0), (.88, .2), (.92, 2.3), (.8, 2.75), (.4, 2.95), (0, 2.95)], b, (1.75, -.6, z), rot=r90); [kubus((.1, .5, .07), (3.3 + .26 * i, -1.42, z + .1), h, .02) for i in range(4)]
    with Kumpul() as g: kubus((1.05, 1.1, 2.4), (0, 0, -1.0), b, .3); kubus((.5, .9, 1.7), (.42, 0, -1.05), h, .16); kubus((.3, .5, .6), (-.6, 0, -.45), h, .1)
    induk(g.isi, (3.35, -.6, z - .45), (0, -.12, 0)); kubus((2.1, 1.5, .75), (3.25, -.6, z - 2.75), h, .14)
    [o for o in kepulan(-1.35, -.75, z + .1, 3.1, .17, '#f4f4f2', 11, (.16, 0), .34, 5)]; random.seed(3); s = mat('serpihan', '#e4bd84', .85); [pipa([(x + .1 * cos(t), y + .1 * sin(t), .03 + .02 * t) for t in [i * .7 for i in range(random.randint(5, 9))]], .02, s, jenis='POLY') for x, y in [(-.9 + random.gauss(0, .55), -1.0 + random.gauss(0, .6)) for _ in range(42)]]; [kubus((.09, .06, .03), (-.9 + random.gauss(0, .8), -1.0 + random.gauss(0, .7), .03), s, .01, (0, 0, random.uniform(0, 3))) for _ in range(90)]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja bengkel', '#8a6a4a', '#664a30', .5, 'X', .55, .2), .05); layar('#cdd6df', 40, 9, 20, 3, -.2, mat('dinding bengkel', '#bccad6', .95)); _dalam(); lampu((-5, -7, 9), 1100, 2.6, '#fff0d8', (0, 0, 1.2)); lampu((8, -5, 6), 320, 5, '#dbe8ff', (1, 0, 1.4)); lampu((-4, 5, 7), 500, 3, '#ffffff', (-1.4, -.6, 4)); kamera((-.4, -16.0, 5.0), (.2, -.3, 2.75), 43); return dict(terang=.1)
def f11k_kalorik():
    """Buku kimia tua: di daftar zat sederhananya ada kalorik."""
    p = mat('halaman tua', '#f1e4c6', .92, ragam=.25, gelap='#e2cf9f', frek=2); z = lambda x: .22 + .34 * sin(pi * min(1, abs(x) / 3.5 * 1.05)) * (1 - .45 * abs(x) / 3.5)
    for s in (-1, 1): lembar(lambda u, v, s=s: (s * (.05 + 3.5 * u), (v - .5) * 4.8, z(.05 + 3.5 * u) - .02), 28, 4, p, tebal=.02); kubus((3.55, 4.85, .2), (s * 1.8, 0, .1), mat('tumpukan tua', '#d9c69a', .95), .03)
    kubus((7.4, 5.1, .06), (0, 0, .02), mat('kulit buku tua', '#5d2a22', .6), .03); t = mat('tinta tua', '#3a332a', .8); g = Kumpul(); g.__enter__(); [kubus((2.7 - (.9 if i % 5 == 4 else 0), .05, .012), (-1.85 - (.45 if i % 5 == 4 else 0), 1.85 - .27 * i, z(1.85) + .012), t, 0) for i in range(14)]
    isi = ('Lumière', 'Calorique', 'Oxygène', 'Azote', 'Hydrogène'); m = (0, 0, 0); tulis('SUBSTANCES SIMPLES', .235, (1.86, 1.9, z(1.86) + .05), '#3a332a', m); kubus((2.6, .03, .012), (1.86, 1.68, z(1.86) + .014), t, 0)
    for i, a in enumerate(isi):
        y = 1.2 - .62 * i
        if i == 1: kubus((2.5, .56, .012), (1.86, y, z(1.86) + .02), mat('sorot', '#f0a02e', .9, alfa=.55), .004)
        tulis(a, .42, (1.86, y, z(1.86) + .06), '#a5301f' if i == 1 else '#3a332a', m)
    g.__exit__(); tanpa_bayang(*g.isi)
    antara((-5.4, 1.5, 0), (-5.4, 1.5, 1.7), .34, mat('lilin tua', '#f4ecd6', .5, sss=.4)); bola(.13, (-5.4, 1.5, 2.0), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); titik((-5.3, 1.0, 2.3), 210, '#ffb65a', .1); wadah(.5, .8, .08, mat('botol tinta', '#24304f', .1, lapis=1, alfa=.85), (4.9, 1.7, 0)); pipa([(4.9, 1.7, .55), (5.2, 1.9, 1.8), (5.8, 2.2, 3.1)], .035, mat('tangkai bulu', '#f2ead8', .6)); lembar(lambda u, v: (5.12 + .75 * u + .35 * (v - .5) * sin(pi * u) ** .6, 1.86 + .36 * u, 1.4 + 1.9 * u - .5 * (v - .5) * sin(pi * u) ** .6), 18, 6, mat('bulu', '#f8f4ea', .8), tebal=.01)
    kubus((40, 24, .4), (0, 3, -.2), kayu('meja tua', '#7a4a2a', '#4a2a17', .45, 'X', .35, .5), .05); langit([(-1, '#6b5a48'), (0, '#f0dcc0'), (1, '#c9d3e2')], .42); lampu((-6, -4, 9), 900, 2.4, '#ffdfae', (0, 0, 0)); lampu((8, -3, 6), 240, 5, '#cfdcf5', (0, 1, 0)); kamera((.7, -8.2, 7.6), (.55, .05, .25), 42); return dict(terang=.1)
def f11k_meriam():
    """Meriam perunggu berputar di dalam kotak air, digerus batang besi sampai airnya beruap."""
    k = mat('perunggu', '#c08a3a', .28, logam=1, benjol=.04, frek=30); h = mat('besi bor', '#4a5160', .4, logam=.8); w = kayu('kotak air', '#9a6b3f', '#6d4526', .6, 'X', .6, .1); r90 = (0, pi / 2, 0); zc = 2.35
    bubut([(0, 0), (.95, 0), (1.0, .1), (1.0, 1.0), (1.12, 1.05), (1.12, 1.3), (1.0, 1.35), (.96, 3.3), (1.1, 3.35), (1.1, 3.6), (.98, 3.65), (1.02, 5.7), (1.18, 5.8), (1.18, 6.1), (1.0, 6.2), (.55, 6.45), (0, 6.5)], k, (-3.1, 0, zc), rot=r90, seg=72); bola(.34, (3.72, 0, zc), k); antara((3.6, 0, zc), (5.4, 0, zc), .2, h)
    kubus((.45, 4.4, 2.6), (-3.55, 0, 1.55), w, .05); kubus((.45, 4.4, 2.6), (1.15, 0, 1.55), w, .05); kubus((4.3, .3, 2.4), (-1.2, 1.9, 1.45), w, .05); kubus((4.3, .3, 2.4), (-1.2, -1.9, 1.45), w, .05); kubus((4.3, 3.9, .25), (-1.2, 0, .36), w, .04); kubus((4.26, 3.52, .06), (-1.2, 0, 2.3), cairan('air kotak', '#8fc6d8', .72, .03), .01); [kubus((.2, .1, 2.2), (x, -2.08, 1.45), h, .02) for x in (-2.7, .3)]
    antara((-7.6, 0, zc), (-3.0, 0, zc), .24, h); kubus((.7, 1.2, 2.0), (-6.1, 0, 1.0), w, .06); kubus((.9, 1.4, .5), (-6.1, 0, zc + .05), h, .08); [kubus((.7, 1.4, 1.35), (x, 0, .68), w, .06) for x in (2.6,)]
    # roda gigi yang diputar kuda
    x, y, R = 5.75, 0, 1.75; cakram(x, .2, zc, .32, .7, h, .05); o = lempeng([(p * cos(a), p * sin(a)) for i in range(28) for p, a in ((R, 2 * pi * (i - .24) / 28), (R + .22, 2 * pi * (i - .15) / 28), (R + .22, 2 * pi * (i + .15) / 28), (R, 2 * pi * (i + .24) / 28))], .4, w, (x, 0, zc), (pi / 2, pi / 2.6, 0), [lingkar(0, 0, 1.25, n=48)], .03); [antara((x, 0, zc), (x + 1.35 * cos(a) * cos(rad(69)), 1.35 * cos(a) * sin(rad(69)), zc + 1.35 * sin(a)), .09, w) for a in [pi * i / 3 + .2 for i in range(6)]]
    [kepulan(xx, .1, 2.5, 3.2, .32, '#ffffff', 10, (.1, 0), .24, b) for xx, b in ((-2.6, 2), (-1.1, 6), (.2, 9))]
    kubus((40, 30, .4), (0, 4, -.2), mat('lantai batu', '#8d857a', .9, benjol=.4, frek=2.5, ragam=.4, gelap='#6d665d'), .02); d = mat('dinding batu', '#9b8f80', .95, benjol=.5, frek=1.6, ragam=.45, gelap='#756a5d', frek2=.8); kubus((40, .4, 14), (0, 5.4, 6.8), d, 0); kubus((3.0, .5, 3.4), (-6.6, 5.1, 5.6), pijar('jendela bengkel', '#dfe9f4', 2.2), .02); [kubus(u, (-6.6 + x, 4.8, 5.6 + z), w, .02) for u, x, z in (((.12, .1, 3.4), 0, 0), ((3.0, .1, .12), 0, 0), ((3.3, .2, .2), 0, 1.75), ((3.3, .2, .2), 0, -1.75), ((.2, .2, 3.6), 1.6, 0), ((.2, .2, 3.6), -1.6, 0))]
    langit([(-1, '#4a3a2c'), (0, '#9a8a74'), (1, '#e8d9bd')], .42); lampu((-7, -5, 9), 1500, 2.6, '#ffe6bc', (-1, 0, 1.6)); lampu((8, -6, 6), 330, 4, '#dbe8ff', (1, 0, 1.6)); lampu((-1, 4.5, 6), 260, 3, '#ffffff', (-1, 0, 3)); kamera((-.6, -13.6, 9.2), (-.35, .2, 2.25), 43); return dict(terang=.18)
def _joule(tembaga, kayu_, tali, zb=(1.9, 1.9)):
    """Alat Joule: bejana berisi kincir di tengah, dua beban di kiri dan kanan yang memutar porosnya lewat tali."""
    b = _baja('#8f96a3', .4); bubut([(0, 0), (1.35, 0), (1.42, .08), (1.42, 2.5), (1.5, 2.56), (1.5, 2.72), (.3, 2.95), (.3, 3.05), (0, 3.05)], tembaga, (0, 0, 1.1)); kubus((3.9, 2.6, .3), (0, 0, .95), kayu_, .05); [kubus((.3, .3, .9), (x, y, .45), kayu_, .04) for x in (-1.6, 1.6) for y in (-1, 1)]
    antara((0, 0, 4.0), (0, 0, 6.6), .11, b); silinder(.46, 1.3, (0, 0, 4.75), kayu('gulungan', '#b98350', '#8a5a30', 1), .05); [silinder(.56, .1, (0, 0, z), b, .03) for z in (4.7, 6.05)]; [cincin_datar(0, 0, 4.95 + .16 * i, .49, tali, .045) for i in range(6)]; antara((-.7, 0, 6.7), (.7, 0, 6.7), .08, b); [silinder(.1, .35, (s * .7, 0, 6.7), kayu_, .03) for s in (-1, 1)]
    for s, z in zip((-1, 1), zb):
        x = s * 4.6; kubus((.36, .36, 6.0), (x + s * .75, .35, 3.0), kayu_, .04); kubus((1.5, .3, .3), (x + s * .1, .35, 5.95), kayu_, .04); cakram(x, 0, 5.4, .56, .2, b, .03); cakram(x, -.02, 5.4, .4, .22, mat('jari roda', '#d8c39a', .5), .02); cakram(x, -.06, 5.4, .1, .24, b, .02); antara((s * .48, -.05, 5.4 + .5), (x, -.05, 5.96), .035, tali); antara((x + s * .55, -.05, 5.4), (x + s * .55, -.05, z + 1.05), .035, tali)
        t = mat('timah', '#6d7480', .42, logam=.8); silinder(.52, .8, (x + s * .55, -.05, z), t, .06); cincin(x + s * .55, -.05, z + .95, .14, .035, b); kubus((.34, .06, 4.6), (x + s * 1.5, .2, 2.6), mat('mistar kuning', '#ecd48a', .6), .02); [kubus((.2 if i % 5 else .3, .02, .025), (x + s * 1.5, .16, .5 + .22 * i), mat('garis mistar', '#3a332a', .8), 0) for i in range(20)]
def f11k_joule():
    """Ruang bawah tanah: dua beban timah turun perlahan dan memutar kincir di dalam bejana tembaga."""
    _joule(mat('tembaga joule', '#c9763c', .25, logam=1), kayu('kayu joule', '#9a6b3f', '#6d4526', .7, 'Z', .5, .2), mat('tali joule', '#e9dcc0', .9), (2.6, 2.6)); antara((.75, -.4, 3.75), (1.05, -.7, 6.4), .06, mat('termometer kuno', '#f4f6f8', .2, lapis=.8)); antara((.76, -.46, 3.85), (.9, -.62, 5.1), .025, mat('raksa merah', '#d8362b', .3))
    d = mat('batu bawah tanah', '#a08c76', .95, benjol=.6, frek=2, ragam=.5, gelap='#74624f', frek2=.9); a = random.Random(2)
    for j in range(9):
        for i in range(-7, 8): kubus((2.3, .5, 1.02), (i * 2.4 + (1.2 if j % 2 else 0), 4.2 + a.uniform(-.06, .06), .55 + j * 1.08), d, .1)
    kubus((40, .3, 12), (0, 4.5, 6), mat('adukan', '#5d5145', .95), 0); kubus((40, 30, .4), (0, 4, -.2), mat('lantai bawah tanah', '#8a7a68', .9, benjol=.4, frek=2.5, ragam=.4, gelap='#695c4d'), .02); kubus((1.3, 1.6, .14), (-2.6, 3.4, 3.1), mat('rak', '#6d4526', .6), .03); antara((-2.6, 3.1, 3.15), (-2.6, 3.1, 4.0), .17, mat('lilin tua', '#f4ecd6', .5, sss=.4)); bola(.1, (-2.6, 3.1, 4.22), pijar('api lilin', '#ffc45a', 14), (1, 1, 2)); titik((-2.6, 2.6, 4.5), 170, '#ffb65a', .1)
    langit([(-1, '#3a2f26'), (0, '#8a7a64'), (1, '#d9cbb0')], .4); lampu((-6, -8, 10), 1700, 2.6, '#ffe2b0', (0, 0, 3)); lampu((9, -7, 7), 360, 4, '#cfdcf5', (1, 0, 3)); kamera((0, -17.6, 6.2), (0, 0, 3.55), 42); return dict(terang=.16)

# ---------- pelajaran 5: asas Black ----------
def _cangkir(x, y, r, w, isi, tinggi=1.15, z=0, pegang=0):
    """Cangkir keramik setinggi `tinggi` x r berisi minuman, dengan pegangan ke arah sudut `pegang`."""
    h = tinggi * r; m = mat('cangkir' + w, w, .2, lapis=.9); bubut([(0, .06 * r), (.5 * r, .06 * r), (.52 * r, 0), (.6 * r, 0), (.64 * r, .1 * r), (.86 * r, .4 * h), (.97 * r, h * .97), (.95 * r, h), (.9 * r, h * .97), (.8 * r, .42 * h), (.55 * r, .16 * r), (0, .14 * r)], m, (x, y, z), seg=112); silinder(r * .875, .03, (x, y, z + h * .8), isi, .01, seg=96)
    c, d = cos(pegang), sin(pegang); pipa([(x + q * r * c, y + q * r * d, z + v * h) for q, v in ((.92, .82), (1.3, .86), (1.48, .6), (1.3, .3), (.82, .26))], .085 * r, m); return z + h * .8
def f11k_kopi():
    """Secangkir kopi panas dan kendi kecil berisi susu dingin."""
    z = _cangkir(-1.7, 0, 1.75, '#f3efe6', mat('kopi', '#1c0c05', .35, lapis=.25), pegang=pi * 1.12); bubut([(0, .05), (1.3, .05), (2.5, .28), (2.62, .3), (2.55, .22), (1.4, -.02), (0, -.02)], mat('tatakan', '#f3efe6', .2, lapis=.9), (-1.7, 0, .02), seg=112); [bola(q, (-1.7 + r * cos(a), r * sin(a), z + .02), mat('busa kopi', '#8a5a34', .5), (1, 1, .4), seg=12) for r, a, q in [(1.42, i * .33, .05 + .03 * (i % 3)) for i in range(19)]]; [kepulan(-1.7 + x, y, z + .1, 2.9, .34, '#ffffff', 10, (.12, 0), .24, b) for x, y, b in ((-.45, 0, 3), (.5, .2, 7))]
    # kendi susu dari baja
    k = _baja('#c9ced8', .16); bubut([(0, 0), (1.12, 0), (1.2, .08), (1.16, .9), (.86, 1.7), (.84, 2.0), (1.0, 2.42), (.94, 2.42), (.79, 2.02), (.8, 1.7), (1.08, .9), (1.1, .12), (0, .1)], k, (3.1, -.35, 0), seg=112); silinder(.9, .03, (3.1, -.35, 2.22), mat('susu', '#fffdf6', .25, lapis=.6, sss=.2), .01); lembar(lambda u, v: (3.1 + (1.0 + .34 * u) * cos(pi + (v - .5) * .9 * (1 - .75 * u)), -.35 + (1.0 + .34 * u) * sin(pi + (v - .5) * .9 * (1 - .75 * u)), 2.4 + .16 * u), 10, 12, k, tebal=.04); pipa([(3.98, -.35, 2.1), (4.75, -.35, 2.2), (4.9, -.35, 1.6), (4.7, -.35, .7), (4.22, -.35, .5)], .12, k)
    a = random.Random(6); [bola(a.uniform(.025, .06), (3.1 + (1.0 + .19 * (1 - z_ / 1.7)) * cos(q), -.35 + (1.0 + .19 * (1 - z_ / 1.7)) * sin(q), z_), mat('embun', '#eaf6fb', .05, lapis=1, alfa=.7), (1, .5, 1.1), seg=10) for q, z_ in [(a.uniform(pi * 1.05, pi * 1.95), a.uniform(.2, 1.5)) for _ in range(46)]]
    antara((-4.3, -1.7, .1), (-1.9, -2.3, .12), .07, k); bola(.34, (-4.55, -1.63, .1), k, (1.35, .9, .35), rot=(0, 0, -.24)); [bubut([(0, 0), (.62, 0), (.68, .1), (.6, .24), (0, .3)], mat('kukis', '#c98a48', .85, benjol=.5, frek=10), p_, rot=r_) for p_, r_ in (((6.0, 1.3, 0), (0, 0, 0)), ((6.5, 2.4, 0), (0, 0, 1)), ((6.15, 1.75, .3), (.12, -.1, .4)))]; [bola(.09, (6.0 + dx, 1.3 + dy, .29), mat('cip', '#3a2014', .5)) for dx, dy in ((-.3, .1), (.1, -.25), (.25, .2))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kopi', '#a8703f', '#6b4123', .5, 'X', .42, .3), .05); layar('#e7ddd0', 40, 9, 20, 3, -.2, mat('dinding kopi', '#dccfbd', .95)); _dalam(); lampu((-6, -6, 9), 1050, 2.8, '#ffe9c8', (0, 0, .8)); lampu((8, -4, 6), 280, 5, '#dbe8ff', (1, 0, .8)); lampu((0, 6, 7), 480, 3, '#ffffff', (-1, 0, 2.2)); kamera((.6, -14.4, 7.6), (.75, 0, 1.35), 43); return dict(terang=.1)

# ---------- pelajaran 6: perubahan wujud ----------
def _termo_digital(x, y, z, angka, w='#2b303b', layar_='#cfe6c8', skala=1, rot=0):
    """Termometer digital kecil yang berdiri di meja."""
    with Kumpul() as g: kubus((2.5, .6, 1.7), (0, 0, .85), mat('badan termo' + w, w, .45, lapis=.4), .16); kubus((2.05, .06, .95), (0, -.3, 1.05), mat('layar termo' + layar_, layar_, .3, lapis=.6), .06); tulis(angka, .62, (0, -.345, 1.05), '#1d2a1f'); [kubus((.34, .08, .18), (dx, -.31, .32), mat('tombol termo', '#5b6374', .5), .04) for dx in (-.6, 0, .6)]
    return induk(g.isi, (x, y, z), (0, 0, rot), skala)
def f11k_didih():
    """Panci kaca berisi air mendidih di atas api besar; termometernya menunjuk 100 derajat Celsius."""
    kubus((30, 12, .6), (0, 1, -.3), mat('kaca kompor', '#1d2027', .12, lapis=1), .1); _dinding_ubin(6.4, '#c9dcd2', 11, 6); h, k = mat('besi kompor', '#2b2e36', .55, logam=.4), mat('kuningan kompor', '#c9a04c', .3, logam=1); x = -1.4
    silinder(2.5, .12, (x, 0, 0), mat('alas kompor', '#8d949f', .25, logam=1), .05); silinder(1.25, .42, (x, 0, .1), k, .06); silinder(1.08, .14, (x, 0, .5), h, .05)
    for i in range(4): q = pi / 4 + i * pi / 2; kubus((2.6, .17, .17), (x + 1.75 * cos(q), 1.75 * sin(q), 1.0), h, .04, (0, 0, q)); kubus((.17, .17, 1.0), (x + 2.95 * cos(q), 2.95 * sin(q), .5), h, .04, (0, 0, q))
    luar, dalam = nyala_bahan('api biru', '#2f7dff', 5, .85, 1.1, False), nyala_bahan('api biru dalam', '#9fd8ff', 7, .8, 1.2)
    for i in range(34):
        q = 2 * pi * i / 34; t = 1.75 + .3 * sin(i * 2.4); P = [(0, 0), (.1, .05), (.14, .22 * t), (.115, .5 * t), (.055, .78 * t), (0, t)]
        for m, u in ((luar, 1), (dalam, .55)): o = bubut([(r * u, z * u) for r, z in P], m, (x + 1.24 * cos(q), 1.24 * sin(q), .42), seg=16, rot=(0, 1.12, q)); o.visible_shadow = False
    titik((x, 0, .9), 110, '#5f9bff', .6); R, zp = 2.25, 1.1; wadah(R, 2.9, .07, kaca_jernih('kaca panci', '#9cc3d4', .55), (x, 0, zp), bulat=.35); silinder(R - .1, 2.05, (x, 0, zp + .09), cairan('air didih', '#a9d9ee', .4), .3); cincin_datar(x, 0, zp + 2.9, R, _baja(), .07); [pipa([(x + s * R, -.55, zp + 2.5), (x + s * (R + .62), -.5, zp + 2.5), (x + s * (R + .62), .5, zp + 2.5), (x + s * R, .55, zp + 2.5)], .13, h) for s in (-1, 1)]
    a = random.Random(9); g = mat('gelembung', '#f4fbff', .04, lapis=1, alfa=.55); [bola(a.uniform(.05, .2) * (.6 + .5 * z_), (x + q * cos(t), q * sin(t) - .2, zp + .2 + 1.75 * z_), g, (1, 1, .85), seg=20) for q, t, z_ in [(a.uniform(0, 1.95), a.uniform(0, 2 * pi), a.random()) for _ in range(120)]]; [bola(a.uniform(.12, .34), (x + q * cos(t), q * sin(t), zp + 2.12), g, (1, 1, .55), seg=20) for q, t in [(a.uniform(0, 1.9), a.uniform(0, 2 * pi)) for _ in range(46)]]
    [kepulan(x + dx, dy, zp + 2.5, 3.6, .5, '#ffffff', 11, (.15, 0), .26, b) for dx, dy, b in ((-1.1, 0, 1), (0, .3, 4), (1.1, 0, 9))]; _termo_digital(4.6, -.6, 0, '100 °C', skala=1.35, rot=-.12); pipa([(4.6, -.35, 2.2), (4.2, -.1, 4.9), (2.0, 0, 5.4), (.35, 0, 4.7), (.0, 0, 3.4), (-.05, 0, 2.0)], .05, mat('kabel termo', '#d9493a', .5))
    langit([(-1, '#1c2030'), (0, '#8b97b5'), (1, '#dfe8f7')], .4); lampu((-7, -8, 9), 900, 4, '#fff0d8', (0, 0, 2)); lampu((8, -6, 6), 300, 5, '#cfe0ff', (0, 0, 2)); lampu((0, 5.5, 7), 420, 4, '#ffffff', (-1, 0, 5)); kamera((.8, -15.6, 5.2), (.75, 0, 2.95), 42); return dict(terang=.12)

# ---------- pelajaran 7: campuran es dan air ----------
def f11k_esteh():
    """Segelas es teh berembun di teras, di samping teko teh dan mangkuk es."""
    z = 0; R, H = 1.15, 3.3; wadah(R, H, .06, kaca_jernih('gelas es teh', '#b5d3dd', .6), (-1.6, -.4, z), bulat=.12); silinder(R - .09, H * .84, (-1.6, -.4, z + .12), cairan('teh', '#b5561a', .72, .04), .08); a = random.Random(12)
    [_es(-1.6 + x, -.4 + y, z + .12 + H * .84 - dz, u, 30 + i, .62) for i, (x, y, dz, u) in enumerate(((-.4, -.3, .02, .62), (.35, -.35, .06, .58), (.05, .35, .0, .6), (-.35, .3, .5, .55), (.45, .2, .55, .56), (-.1, -.5, .62, .56), (.3, -.1, 1.1, .5), (-.45, -.05, 1.15, .52)))]
    [bola(a.uniform(.014, .042), (-1.6 + (R + .005) * cos(q), -.4 + (R + .005) * sin(q), zz), mat('embun halus', '#dfeef5', .03, lapis=1, alfa=.42), (1, .5, 1.2), seg=10) for q, zz in [(a.uniform(pi * 1.02, pi * 1.98), a.uniform(.15, 2.8)) for _ in range(260)]]; antara((-1.75, -.3, .4), (-.35, .1, 4.7), .085, mat('sedotan teh', '#d9493a', .5)); cakram(-2.72, -.55, 3.3, .62, .12, mat('kulit lemon', '#f0c22e', .5), .03); cakram(-2.72, -.63, 3.3, .53, .02, mat('daging lemon', '#fbe88e', .5), .01); [antara((-2.72, -.66, 3.3), (-2.72 + .48 * cos(q), -.66, 3.3 + .48 * sin(q)), .012, mat('sekat lemon', '#fffbe0', .6), seg=8) for q in [pi * i / 4 for i in range(8)]]
    # teko teh di kiri, mangkuk es di kanan
    kr = mat('teko teh', '#3f7f86', .22, lapis=.9); bubut([(0, .05), (.95, .05), (1.0, 0), (1.12, .02), (1.62, .75), (1.72, 1.35), (1.42, 2.1), (.82, 2.42), (.8, 2.5), (0, 2.5)], kr, (-6.0, .9, 0), seg=112); bubut([(0, 0), (.86, 0), (.84, .12), (.4, .34), (.16, .42), (0, .42)], kr, (-6.0, .9, 2.48)); bola(.2, (-6.0, .9, 3.05), kr); pipa([(-4.5, .7, .95), (-3.95, .6, 1.3), (-3.75, .55, 2.0), (-3.35, .5, 2.35)], .23, kr); pipa([(-7.4, 1.0, 1.9), (-8.4, 1.05, 2.2), (-8.6, 1.05, 1.2), (-7.55, 1.0, .75)], .14, kr); [kepulan(-3.25, .5, 2.45, 1.7, .16, '#ffffff', 8, (.3, 0), .22, 4)]
    zm = _mangkuk(3.6, .4, 1.9, '#e9e2d2', '#cfe8f2', .5, .5); [_es(3.6 + x, .4 + y, zm + dz, u, 60 + i) for i, (x, y, dz, u) in enumerate(((-.8, -.2, .1, .75), (.1, -.7, .12, .7), (.75, .1, .1, .74), (-.2, .5, .12, .72), (.05, -.05, .55, .72), (-.65, .4, .5, .6), (.6, -.5, .5, .62)))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja teras', '#c39a6b', '#8f673e', .5, 'X', .55, .15), .05); layar('#dcebe0', 40, 9, 20, 3, -.2, mat('dinding teras', '#cfe3d6', .95)); _dalam()
    lampu((-7, -7, 10), 1200, 3, '#fff2d8', (0, 0, 1.5)); lampu((8, -5, 6), 300, 5, '#e2efff', (0, 0, 1.5)); lampu((2, 6, 7), 700, 3, '#ffffff', (-1, 0, 2)); kamera((-.9, -14.6, 5.4), (-1.0, 0, 1.85), 42, 1.6, (-1.6, -.4, 2)); return dict(terang=.05)

# ---------- gambar untuk alat ----------
def f11k_termometer():
    """Papan termometer kosong, 82 x 250; cairan, garis, dan angkanya digambar kode. Pusat bola cairannya 22 dari kiri, 226 dari atas."""
    kubus((7.8, .7, 24.4), (0, .3, 0), mat('papan suhu', '#fbfaf4', .55, lapis=.35), .9); kubus((7.0, .1, 23.6), (0, -.06, 0), mat('papan suhu dalam', '#ffffff', .6), .7); g = mat('kaca suhu', '#cfe0ea', .08, lapis=1); antara((-1.9, -.35, -10.1), (-1.9, -.35, 10.6), .62, g, tumpul=.3); bola(1.15, (-1.9, -.35, -10.1), g); [kubus((2.0, .5, .5), (-1.9, -.3, z), mat('klem suhu', '#b9a06a', .3, logam=1), .12) for z in (-7.6, 9.0)]; bola(.22, (0, -.1, 11.4), mat('paku papan', '#8d95a5', .3, logam=1)); _cahaya_gambar(2.6); kamera_datar(25, 0); return dict(tembus=True)
def f11k_pemanas():
    """Pelat pemanas laboratorium, 130 x 46."""
    b = mat('badan pemanas', '#e7ebf1', .4, lapis=.5); kubus((12.4, 5, 2.9), (0, 0, -.6), b, .3); kubus((11.6, 4.8, .5), (0, 0, 1.1), mat('pelat pemanas', '#3a3f4b', .4, logam=.5), .12); [kubus((.9, .8, .6), (x, -1, -2.1), mat('kaki pemanas', '#2b2f38', .7), .12) for x in (-4.8, 4.8)]; cakram(-3.6, -2.6, -.6, .85, .5, _baja('#c9ced8'), .08); kubus((.14, .2, .6), (-3.6, -2.95, -.35), mat('tanda pemanas', MERAH, .5), .03); kubus((4.0, .1, 1.2), (2.4, -2.52, -.6), mat('layar pemanas', '#1f2a2a', .3, lapis=.6), .1); tulis('500 W', .85, (2.4, -2.6, -.6), '#ffb765'); _cahaya_gambar(2.3); kamera_datar(13, 6, (0, 0, -.55)); return dict(tembus=True)
def f11k_bahan():
    """Tujuh bahan dengan ukuran sama, 7 kotak berukuran 60 x 60: air, kayu, aluminium, kaca, besi, tembaga, perak."""
    x = lambda i: -18 + 6 * i; g = kaca_jernih(); wadah(2.2, 4.9, .14, g, (x(0), 0, -2.5), bulat=.3); silinder(2.03, 3.7, (x(0), 0, -2.32), cairan('air bahan', '#6fbfe6', .62), .08)
    B = (kayu('kayu bahan', '#c98d52', '#965f33', 1.2, 'X', .5, .2), mat('aluminium bahan', '#d9dde4', .38, logam=.95, benjol=.03, frek=40), mat('kaca bahan', '#a9d8d0', .06, lapis=1, alfa=.55), mat('besi bahan', '#767d89', .5, logam=.85, benjol=.12, frek=16), mat('tembaga bahan', '#cf7a45', .26, logam=1), mat('perak bahan', '#eef1f5', .12, logam=1))
    for i, m in enumerate(B): kubus((3.9, 3.6, 3.9), (x(i + 1), 0, -.55), m, .22, (0, 0, .32)).visible_glossy = False   # tidak saling memantul
    _cahaya_gambar(2.5); lampu((0, -20, 12), 2600, 14, '#ffffff', (0, 0, 0)); kamera_datar(42, 14, (0, 0, -.1)); return dict(tembus=True)
def f11k_alat_joule():
    """Alat Joule dari depan, 360 x 230: gulungan, dua katrol, dan bejana kaca. Beban, tali, air, dan kincirnya terpisah."""
    k = kayu('kayu alat', '#b98350', '#8a5a30', .5, 'Z', .5, .2); kx = kayu('kayu alat x', '#b98350', '#8a5a30', .5, 'X', .5, .2); b = _baja('#9aa2b0', .3); kubus((34, 3, .9), (0, 0, -10.9), kx, .2); [kubus((1.1, .9, 18.6), (s * 16.2, .6, -1.2), k, .12) for s in (-1, 1)]; kubus((34, 1.1, 1.1), (0, .6, 8.6), kx, .12)
    for s in (-1, 1): kubus((.5, .9, 1.6), (s * 11.5, .5, 7.6), b, .1); cakram(s * 11.5, -.3, 6.4, 1.35, .5, b, .1); cakram(s * 11.5, -.45, 6.4, 1.0, .5, mat('muka katrol', '#e6d3a4', .5), .06); cakram(s * 11.5, -.6, 6.4, .24, .5, b, .04)
    antara((0, .2, 9.6), (0, .2, 1.2), .22, b); silinder(1.25, 3.0, (0, .2, 4.4), kx, .1); [silinder(1.55, .28, (0, .2, z), b, .08) for z in (4.2, 7.2)]
    lempeng([(-6.1, -10.3), (6.1, -10.3), (6.1, .9), (5.6, .9), (5.6, -9.8), (-5.6, -9.8), (-5.6, .9), (-6.1, .9)], 3, mat('bejana kaca joule', '#a9cddd', .1, lapis=1, alfa=.6), (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); [kubus((5.1, 2.9, .5), (s * 3.3, 0, 1.0), kx, .1) for s in (-1, 1)]; _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True)
def f11k_kincir():
    """Kincir pengaduk, 8 sikap berukuran 100 x 90, diputar 45 derajat dalam satu lembar."""
    b, w = _baja('#9aa2b0', .3), mat('daun kincir', '#e0a24a', .3, logam=1)
    for i in range(8):
        x = -35 + 10 * i; antara((x, 0, -4.2), (x, 0, 4.5), .2, b)
        for z in (-2.6, .9):
            for j in range(4): a = rad(45 * i / 8 + 90 * j + 8); kubus((3.7, .16, 2.3), (x + 2.15 * cos(a), 2.15 * sin(a), z), w, .06, (0, 0, a))
            silinder(.42, 2.4, (x, 0, z - 1.2), b, .06)
    _cahaya_gambar(2.5); kamera_datar(80, 6); return dict(tembus=True)
def f11k_beban():
    """Beban timah berkait, 40 x 46; kaitnya di (20, 3)."""
    t = mat('timah alat', '#717986', .4, logam=.75); silinder(1.75, 3.1, (0, 0, -2.1), t, .2); silinder(1.2, .4, (0, 0, 1.0), t, .08); cincin(0, 0, 1.85, .42, .13, _baja('#9aa2b0', .3)); _cahaya_gambar(2.4); kamera_datar(4.6, 5); return dict(tembus=True)

def _bejana(x0, x1, z0, z1, t, m, dalam=3, bibir=0):
    """Bejana terbelah berbentuk U dari depan; dindingnya setebal t."""
    return lempeng([(x0 - bibir, z1), (x0, z1 - bibir), (x0, z0), (x1, z0), (x1, z1 - bibir), (x1 + bibir, z1), (x1 - t, z1), (x1 - t, z0 + t), (x0 + t, z0 + t), (x0 + t, z1)], dalam, m, (0, 0, 0), (pi / 2, 0, 0), tumpul=.05)
def f11k_statif():
    """Statif untuk bejana, 150 x 210."""
    b, h = _baja('#a4acba', .28), mat('alas statif', '#3f4654', .5, logam=.3); kubus((14.4, 3.4, .8), (0, .4, -9.9), h, .2); [antara((s * 6.7, 1.2, -9.6), (s * 6.7, 1.2, 9.4), .22, b) for s in (-1, 1)]; antara((-7.1, 1.2, 9.4), (7.1, 1.2, 9.4), .24, b); [bola(.4, (s * 6.7, 1.2, 9.4), h) for s in (-1, 1)]; _cahaya_gambar(2.4); kamera_datar(21, 0); return dict(tembus=True)
def f11k_tangki():
    """Tangki kaca berkeran, 150 x 96. Bagian dalamnya x 25-125, y 8-68; mulut kerannya di (75, 93)."""
    b, k = _baja('#a4acba', .28), mat('keran', '#c99a45', .28, logam=1); _bejana(-5.5, 5.5, -2.5, 4.2, .45, mat('kaca tangki', '#a9cddd', .1, lapis=1, alfa=.6)); kubus((14.2, 3.2, .4), (0, .3, -2.75), b, .1); [kubus((1.1, 1.3, 1.0), (s * 6.7, .7, -2.75), mat('klem tangki', '#3f4654', .5, logam=.3), .15) for s in (-1, 1)]; silinder(.55, .5, (0, -.4, -3.45), k, .06); antara((0, -.4, -3.4), (0, -.4, -4.45), .32, k); antara((-1.0, -.9, -3.75), (1.0, -.9, -3.75), .16, k); bola(.36, (0, -.6, -3.75), k); _cahaya_gambar(2.4); kamera_datar(15, 0); return dict(tembus=True)
def f11k_wadah():
    """Kalorimeter terbelah berdinding busa, 130 x 90. Bagian dalamnya x 16-114, y 4-76."""
    _bejana(-6.1, 6.1, -4.2, 4.1, 1.2, mat('busa kalorimeter', '#fff4da', .95, benjol=.5, frek=26)); _bejana(-5.05, 5.05, -3.2, 4.1, .16, _baja('#c9ced8', .2), 3.1); _cahaya_gambar(2.4); kamera_datar(13, 0); return dict(tembus=True)
def f11k_logam_hitam():
    """Balok logam dicat hitam dengan pengait, 44 x 50; pengaitnya di (22, 5)."""
    kubus((3.4, 3.2, 3.4), (0, 0, -.6), mat('logam cat', '#2f3440', .38, lapis=.5), .25, (0, 0, .28)); cincin(0, 0, 1.75, .42, .12, _baja('#9aa2b0', .3)); _cahaya_gambar(2.8); kamera_datar(5, 8); return dict(tembus=True)
def f11k_gelas_kimia():
    """Gelas kimia terbelah, 110 x 120. Bagian dalamnya x 14-96, y 8-112."""
    m = mat('kaca gelas kimia', '#a9cddd', .1, lapis=1, alfa=.6); _bejana(-4.55, 4.55, -5.6, 5.5, .45, m); [kubus((.75, 3.1, .3), (s * 4.45, 0, 5.5), m, .12) for s in (-1, 1)]; _cahaya_gambar(2.4); kamera_datar(12, 0); return dict(tembus=True)
def f11k_es_kotak():
    """Es batu, 4 sikap berukuran 40 x 40."""
    e = mat('es alat', '#b4e2fa', .06, lapis=1, alfa=.82, benjol=.12, frek=5); a = random.Random(8); [kubus((2.6, 2.6, 2.6), (-6 + 4 * i, 0, 0), e, .42, (a.uniform(-.4, .4), a.uniform(-.3, .3), a.uniform(.1, .7))) for i in range(4)]; _cahaya_gambar(2.7); kamera_datar(16, 10); return dict(tembus=True)
