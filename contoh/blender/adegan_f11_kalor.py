"""Fisika Kelas 11 bab 6, Kalor. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_gerak import cakram, cincin, kapsul, profil
from adegan_fisika import cemara, pohon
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

# ---------- pelajaran 8: muai panjang ----------
def _gigi(x0, x1, pangkal, ujung, y0, y1, n, isi=.41, geser=0):
    """Tepi sisir: gigi n buah dari pangkal ke ujung, dalam bidang (u sepanjang celah, v menyeberangi celah)."""
    q = (x1 - x0) / n; P = [(x0, y0)]
    for i in range(n): a = x0 + q * (i + geser) + q * .045; P += [(a, pangkal), (a, ujung), (a + q * isi, ujung), (a + q * isi, pangkal)]
    return P + [(x1, y0)]
def f11k_jembatan():
    """Sambungan bergerigi di jembatan: dua sisir baja yang dipisahkan celah."""
    asp = mat('aspal jembatan', '#5a5e68', .95, benjol=.55, frek=34, ragam=.25, gelap='#4a4e58', frek2=3); bj = mat('baja sisir', '#b9c0cc', .34, logam=.9, benjol=.05, frek=24); bt = mat('beton jembatan', '#cfcabf', .9, benjol=.3, frek=9, ragam=.25, gelap='#b3ada0', frek2=1.2)
    kubus((13.2, 12, .5), (0, -7.55, -.25), asp, .02); kubus((13.2, 70, .5), (0, 36.7, -.25), asp, .02); kubus((13.4, 3.6, .1), (0, .1, -1.6), mat('gelap celah', '#0d0f14', 1), 0)
    lempeng(_gigi(-6.6, 6.6, -.82, .52, -1.55, 0, 15), .34, bj, (0, 0, -.16), tumpul=.03); lempeng([(x, y) for x, y in _gigi(-6.6, 6.6, .98, -.36, 1.7, 0, 15, .41, .5)], .34, bj, (0, 0, -.16), tumpul=.03); h = mat('baut sisir', '#6d7583', .4, logam=.8); [silinder(.13, .07, (-6.2 + .88 * i, y, 0), h, .02, seg=6) for i in range(15) for y in (-1.2, 1.38)]
    p = mat('marka', '#f3f1e8', .8, benjol=.3, frek=20); [kubus((.26, 2.6, .02), (0, y, .012), p, 0) for y in [-7.2 + 5.2 * i for i in range(11)] if abs(y) > 3.0]; [kubus((.22, 60, .02), (sx * 5.75, 32.0, .012), p, 0) for sx in (-1, 1)]; [kubus((.22, 11, .02), (sx * 5.75, -7.2, .012), p, 0) for sx in (-1, 1)]
    for sx in (-1, 1):
        for y0, y1 in ((-13, -.75), (.95, 60)):
            kubus((.9, y1 - y0, .75), (sx * 7.0, (y0 + y1) / 2, .2), bt, .06); [antara((sx * 7.0, y, .5), (sx * 7.0, y, 1.75), .09, mat('tiang pagar', '#e9ebee', .4, logam=.3)) for y in [y0 + .4 + 2.6 * i for i in range(int((y1 - y0) / 2.6) + 1)] if y < 48]; [antara((sx * 7.0, y0, z), (sx * 7.0, y1, z), .075, mat('pagar jembatan', '#e2574a', .4, lapis=.4)) for z in (1.15, 1.75)]
    from adegan_sistem_linear import _mobil; _mobil((2.9, 14.5, 0), '#2f8f8a', pi, 1.75); _mobil((-2.9, 25, 0), '#e8b13a', 0, 1.75)
    kubus((160, 200, .2), (0, 80, -7), mat('sungai jembatan', '#4f9fb8', .1, lapis=1, benjol=.5, frek=1.2, jarak=.12), 0); g = mat('bukit jembatan', '#6f9f63', .95, benjol=.6, frek=1.4, jarak=.3, ragam=.5, gelap='#4f7f50', frek2=.5); [bola(1, (x, y, -8), g, (r, r * .7, t), 56, goyang=.1, frek=3) for x, y, r, t in ((-40, 80, 26, 17), (-14, 98, 28, 21), (20, 92, 24, 16), (48, 76, 24, 19))]; [pohon(x, y, -7, 3.2) for x, y in ((-22, 40), (-27, 48), (24, 44), (29, 52), (21, 58))]; [kubus((14, 30, 1.2), (sx * 24, 52, -6.8), mat('tepi sungai', '#8db36a', .95, ragam=.4), .3) for sx in (-1, 1)]
    _siang((.5, .45, -.8), 3.3); kamera((-2.0, -7.4, 4.3), (.75, 4.6, .15), 31); return dict(terang=.02)

# ---------- pelajaran 9: muai luas dan volume ----------
def f11k_stoples():
    """Air panas dari teko dituang ke tutup logam stoples selai yang macet."""
    m = mat('tutup stoples', '#d5a53a', .26, logam=1); g = kaca_jernih('kaca stoples', '#a9ccd6', .6); x = .9; sel = mat('selai', '#a3122a', .22, lapis=.9, sss=.2, ragam=.35, gelap='#6e0a1c', frek2=2.2)
    bubut([(0, 0), (1.5, 0), (1.68, .16), (1.7, .4), (1.7, 2.5), (1.52, 2.86), (1.32, 3.0), (1.32, 3.35), (1.24, 3.35), (1.24, 2.95), (1.44, 2.78), (1.6, 2.44), (1.6, .42), (1.5, .14), (0, .1)], g, (x, 0, .16)); bubut([(0, 0), (1.46, 0), (1.57, .2), (1.57, 2.3), (1.42, 2.62), (1.2, 2.74), (0, 2.72)], sel, (x, 0, .28), seg=96)
    bubut([(0, 0), (1.42, 0), (1.46, .05), (1.46, .56), (1.4, .64), (1.15, .66), (1.1, .62), (0, .62)], m, (x, 0, 3.2)); [kubus((.05, .07, .44), (x + 1.47 * cos(q), 1.47 * sin(q), 3.5), m, .02, (0, 0, q)) for q in [2 * pi * i / 54 for i in range(54)]]
    lembar(lambda u, v: (x + 1.715 * cos(-pi / 2 + (u - .5) * 1.5), 1.715 * sin(-pi / 2 + (u - .5) * 1.5), .85 + 1.3 * v), 28, 2, mat('label selai', '#fff4df', .75)); [bola(.24, (x + 1.735 * cos(-pi / 2 + a), 1.735 * sin(-pi / 2 + a), 1.42 + dz), mat('stroberi', '#d9263c', .4, lapis=.5), (1, .25, 1.2), 24) for a, dz in ((-.28, .05), (.02, -.08), (.3, .06))]; [bola(.11, (x + 1.74 * cos(-pi / 2 + a), 1.74 * sin(-pi / 2 + a), 1.72 + dz), mat('daun stroberi', '#3f8f4a', .6), (1.4, .25, .55), 16) for a, dz in ((-.28, .05), (.02, -.08), (.3, .06))]
    # baskom, teko, dan air yang jatuh
    bubut([(0, .1), (2.5, .1), (2.9, 1.0), (3.05, 1.04), (3.05, .96), (2.62, 0), (0, 0)], _baja('#cfd5de', .18), (x, 0, 0), seg=128); silinder(2.62, .04, (x, 0, .5), cairan('air baskom', '#bfe3ee', .5, .02), .01, seg=96)
    from adegan_energi import _teko
    with Kumpul() as k: _teko((0, 0, 0), 1, False)
    q = .78; tx, tz = 2.42 * cos(q) + 2.3 * sin(q), -2.42 * sin(q) + 2.3 * cos(q); ux, uz = x - .55, 5.35; induk(k.isi, (ux - tx, -.1, uz - tz), (0, q, 0)); a = cairan('air tuang', '#d8f0f8', .5, .02); pipa([(ux - .12, -.1, uz + .06), (ux + .2, -.1, uz - .2), (ux + .42, -.1, uz - .75), (ux + .5, -.1, 3.95)], .15, a, ujung=lambda t: 1.1 - .35 * t); silinder(1.32, .05, (x, 0, 3.86), a, .02); random.seed(4)
    for i in range(15): t = 2 * pi * i / 15 + .1; r = random.uniform(.05, .1); pipa([(x + 1.2 * cos(t), 1.2 * sin(t), 3.88), (x + 1.5 * cos(t), 1.5 * sin(t), 3.8), (x + 1.53 * cos(t), 1.53 * sin(t), 3.45), (x + 1.5 * cos(t), 1.5 * sin(t), 3.45 - random.uniform(.3, .9))], r, a, ujung=lambda v: 1.2 - .7 * v)
    [bola(random.uniform(.03, .08), (x + .05 + random.gauss(0, .75), -.2 + random.gauss(0, .5), 4.05 + random.uniform(0, .55)), a, seg=12) for _ in range(30)]; [kepulan(x + dx, dy, 4.0, 3.3, .42, '#ffffff', 11, (.22, 0), .24, b) for dx, dy, b in ((.5, .2, 2), (1.2, 0, 7))]
    # roti dan sendok
    r = mat('roti tawar', '#f0d7a6', .9, benjol=.4, frek=22); kr = mat('kulit roti', '#b9742f', .8)
    for i, (px, py, pz, rr) in enumerate(((6.2, .4, .22, .2), (6.5, .6, .56, -.12))): P = lingkar(0, .62, 1.0, 0, pi, 18, .55) + [(-.92, -.95), (.92, -.95)]; lempeng([(u * 1.05, v * 1.05) for u, v in P], .3, kr, (px, py, pz), (0, 0, rr), tumpul=.05); lempeng(P, .33, r, (px, py, pz), (0, 0, rr), tumpul=.02)
    bubut([(0, .04), (1.7, .04), (2.0, .16), (2.05, .14), (1.75, 0), (0, 0)], mat('piring roti', '#eef2f5', .2, lapis=.8), (6.35, .5, 0), seg=96); antara((4.55, -2.0, .1), (6.7, -2.35, .12), .07, _baja()); bola(.34, (4.3, -1.95, .1), _baja(), (1.35, .9, .35), rot=(0, 0, -.16))
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja stoples', '#c98f55', '#99632f', .5, 'X', .42, .3), .05); _dinding_ubin(5.2, '#d7dfe6'); _dalam(); lampu((-6, -8, 11), 1500, 3, '#fff0d8', (0, 0, 2.4)); lampu((9, -5, 7), 330, 5, '#dbe8ff', (2, 0, 2)); lampu((1, 4.4, 8), 420, 3, '#ffffff', (1, 0, 3)); kamera((1.3, -19.0, 5.6), (1.25, 0, 3.35), 42); return dict(terang=.08)

# ---------- pelajaran 10: anomali air ----------
def f11k_botol_es():
    """Botol kaca berisi air yang membeku di lemari es: botolnya pecah dan esnya mendorong tutupnya."""
    e = mat('es botol', '#f4fbfe', .3, lapis=.6, benjol=.6, frek=4, jarak=.05, ragam=.55, gelap='#b4d9ea', frek2=2.2, sss=.2); kp = mat('kaca pecah', '#8fc3d1', .05, lapis=1, alfa=.5); g = kaca_jernih('kaca botol es', '#8fb8c4', .75); x = -.6; P = [(1.12, .1), (1.2, .3), (1.2, 2.55), (1.05, 3.05), (.52, 3.75), (.42, 4.15), (.42, 4.75)]; tutup = [(r - .08, z) for r, z in P[::-1]]
    bubut([(0, .1), (1.0, .1)] + [(r - .1, z) for r, z in P[1:]] + [(.33, 5.2), (.24, 5.32), (0, 5.34)], e, (x, 0, 0)); bagian = [(0, 0), (1.05, 0)] + P + tutup + [(0, .1)]; a0 = -pi / 2 - .62; bubut(bagian, g, (x, 0, 0), a0 + 1.0, a0 + 2 * pi, 84, tutup=False)
    [(lambda o, r_: setattr(o, 'rotation_euler', r_))(lembar(lambda u, v, l=l, t=t: ((u - .5) * l * (1 - .45 * v), -.22 * cos((u - .5) * 2.4) * l + .1, (v - .5) * t * (1 - .5 * abs(u - .4))), 14, 6, kp, (px, py, pz), tebal=.07), r_) for l, t, px, py, pz, r_ in ((1.15, 1.7, x - 1.75, -.95, .3, (1.25, .1, .5)), (.85, 1.1, x + 1.7, -1.2, .22, (1.3, -.1, -.6)), (.6, .7, x - .55, -1.75, .14, (1.45, 0, 1.2)))]
    r = mat('retak', '#f7fcff', .3, lapis=1); c = random.Random(3)
    def retak(q0, z0, dq, dz, n, tebal=.02):
        T = [(q0 + dq * i / n + (c.uniform(-.07, .07) if i else 0), z0 + dz * i / n + (c.uniform(-.09, .09) if i else 0)) for i in range(n + 1)]; pipa([(x + 1.225 * cos(q), 1.225 * sin(q), z) for q, z in T], tebal, r, jenis='POLY'); return T
    for q0, z0, dq, dz, n in ((a0 + .98, 2.5, .75, -1.5, 7), (a0 + 1.0, 1.3, 1.0, .55, 7), (a0 + 1.3, 1.9, .5, .5, 5), (a0 + 1.02, .6, .8, -.3, 6), (a0 - .04, 2.0, -.45, .4, 4), (a0, 1.0, -.5, -.35, 4)): retak(q0, z0, dq, dz, n)
    k = mat('tutup botol', '#2f62d9', .4, lapis=.4)
    with Kumpul() as t: bubut([(0, 0), (.5, 0), (.52, .05), (.52, .5), (.46, .56), (0, .56)], k); [kubus((.04, .06, .42), (.53 * cos(q), .53 * sin(q), .27), k, .015, (0, 0, q)) for q in [2 * pi * i / 28 for i in range(28)]]
    induk(t.isi, (x + .1, -.02, 5.28), (.05, .3, 0)); [kubus((c.uniform(.12, .34), .06, c.uniform(.12, .3)), (x - .9 + c.uniform(-.6, 1.2), -1.7 + c.uniform(-.4, .4), .06), g, .01, (1.5, 0, c.uniform(0, 3))) for _ in range(9)]; [bola(c.uniform(.05, .13), (x + c.uniform(-1.6, 1.7), -1.55 + c.uniform(-.5, .4), .06), e, goyang=.3, seg=14) for _ in range(18)]
    # rak, cetakan es, dan kantong sayur beku
    w = mat('dinding pembeku', '#7fa3bd', .55, benjol=.5, frek=5, jarak=.05, ragam=.3, gelap='#6a90ac', frek2=1.5); kubus((22, .4, 12), (0, 3.6, 4), w, 0); kubus((22, 9, .4), (0, -.6, -.2), mat('rak pembeku', '#b4cddb', .25, lapis=.6, benjol=.3, frek=7), .05); [kubus((.4, 9, 12), (sx * 8.6, -.6, 4), w, 0) for sx in (-1, 1)]; kubus((22, 9, .4), (0, -.6, 8.2), w, 0); [bola(c.uniform(.25, .8), (c.uniform(-8, 8), 3.35, z), mat('bunga es', '#f6fbfe', .8, benjol=.8, frek=9), (1.4, .3, .8), 24, goyang=.25) for z in (.2, 7.7) for _ in range(16)]
    cb = mat('cetakan es', '#3f86d9', .4, lapis=.4)
    with Kumpul() as t:
        kubus((3.7, 1.9, .14), (0, 0, .08), cb, .04); [kubus(u, p, cb, .03) for u, p in [((3.7, .12, .62), (0, y, .32)) for y in (-.92, 0, .92)] + [((.12, 1.9, .62), (dx, 0, .32)) for dx in (-1.8, -.9, 0, .9, 1.8)]]; [kubus((.76, .78, .5), (-1.35 + .9 * i, y, .36), mat('es cetakan', '#dff2fa', .08, lapis=1, alfa=.8), .1) for i in range(4) for y in (-.46, .46)]
    induk(t.isi, (4.3, -.5, 0), (0, 0, .16)); ks = mat('kantong beku', '#3f9a57', .35, lapis=.7, benjol=.6, frek=2.4, jarak=.16)
    with Kumpul() as t: lembar(lambda u, v: ((u - .5) * 3.3, -.62 * (max(0, sin(pi * u)) * max(0, sin(pi * v))) ** .45, 3.0 * v), 40, 40, ks); lembar(lambda u, v: ((u - .5) * 3.3, .62 * (max(0, sin(pi * u)) * max(0, sin(pi * v))) ** .45, 3.0 * v), 40, 40, ks); kubus((3.3, .05, .28), (0, 0, 3.08), ks, .02); lembar(lambda u, v: ((u - .5) * 2.3, -.64, .95 + 1.05 * v), 2, 2, mat('label kantong', '#fdfdf6', .6)); tulis('SAYUR', .56, (0, -.66, 1.47), '#2f7a43'); [bola(.17, (px, -.62, pz), mat('polong', '#a8dc6a', .4, lapis=.5), (1, .5, 1), 20) for px, pz in ((-.75, .62), (-.35, .5), (.1, .64), (.5, .5), (.85, .66))]
    induk(t.isi, (-5.2, .9, .05), (-.16, 0, .12))
    langit([(-1, '#a9c4d8'), (0, '#e6f1f8'), (1, '#ffffff')], .5); lampu((0, -1.5, 7.7), 520, 3.5, '#eaf6ff', (0, -.5, 0)); lampu((-6, -9, 7), 620, 3, '#fff6ea', (0, 0, 2.5)); lampu((7, -8, 5), 240, 4, '#d5e8ff', (0, 0, 2)); kamera((.35, -14.4, 4.0), (.15, 0, 2.85), 42); return dict(terang=.02)

# ---------- pelajaran 11: konduksi ----------
def _sendok(pos, condong, m, lebar, tebal, L, manik='#d9302c', leleh=False, putar=0):
    """Sendok yang gagangnya menjulur dari pos; mentega dan manik di dekat ujung gagang."""
    with Kumpul() as g:
        bola(1, (0, 0, .62), m, (.56, .17, .84)); kubus((lebar, tebal, L - 1.3), (0, 0, .5 * L + .45), m, tebal * .45); bola(1, (0, 0, L - .15), m, (lebar * .64, tebal * .5, .42)); z = .82 * L; t = mat('mentega', '#f6d15e', .3, sss=.35, lapis=.4)
        if leleh: bola(1, (0, -tebal * .5, z - .42), t, (.3, .07, .72), goyang=.2, frek=3); bola(1, (.04, -tebal * .5 - .04, z - 1.18), t, (.16, .1, .24))
        else: kubus((.66, .3, .5), (0, -tebal * .5 - .13, z), t, .07); bola(.27, (0, -tebal * .5 - .42, z), mat('manik' + manik, manik, .18, lapis=1))
    return induk(g.isi, pos, (condong[0], condong[1], putar))
def f11k_sendok():
    """Sendok logam, kayu, dan plastik berdiri di air panas; mentega di sendok logam sudah meleleh dan maniknya jatuh."""
    wadah(2.05, 3.0, .08, kaca_jernih('gelas sendok', '#a9cbd6', .7), (0, 0, 0), bulat=.2); silinder(1.93, 2.25, (0, 0, .1), cairan('air sendok', '#bfe0ee', .34, .03), .08, seg=96)
    _sendok((.95, -.5, .12), (0, -.78), _baja('#cfd5de', .14), .46, .13, 6.0, leleh=True); _sendok((-.95, .1, .12), (0, .78), mat('plastik sendok', '#2f7fd0', .28, lapis=.7), .5, .2, 5.9, '#f0a02e'); _sendok((-.45, -.95, .15), (-.62, .05), kayu('kayu sendok', '#c58a50', '#8d5a2e', 1.6, 'Z', .5, .1), .56, .28, 6.0, '#37a06b')
    [kepulan(x, y, 2.6, 2.6, .26, '#ffffff', 9, (.1, 0), .17, b) for x, y, b in ((-.7, .5, 3), (.75, .3, 8))]
    t = mat('mentega', '#f6d15e', .3, sss=.35, lapis=.4); bola(1, (-3.05, -.95, .02), t, (.62, .42, .07), goyang=.25, frek=2); bola(1, (-3.55, -1.35, .02), t, (.2, .15, .05)); bola(.27, (-3.35, -1.9, .27), mat('manik#d9302c', '#d9302c', .18, lapis=1))
    # piring mentega di kanan
    bubut([(0, .06), (.9, .06), (.95, 0), (1.1, 0), (1.15, .08), (1.95, .3), (1.98, .38), (1.1, .2), (0, .18)], mat('piring mentega', '#f3efe4', .2, lapis=.9), (5.6, .5, 0)); kubus((1.7, 1.0, .75), (5.5, .5, .55), t, .08, (0, 0, .2)); kubus((.16, 1.0, .75), (6.75, .35, .55), t, .05, (0, .5, .2))
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja sendok', '#d6ab76', '#ad7c48', .5, 'X', .42, .3), .05); layar('#dfe8e6', 40, 9, 20, 3, -.2, mat('dinding sendok', '#bfd8d2', .95)); _dalam()
    lampu((-7, -7, 10), 1250, 3, '#fff0d8', (0, 0, 1.5)); lampu((8, -5, 6), 320, 5, '#dbe8ff', (0, 0, 1.5)); lampu((2, 6.5, 8), 560, 4, '#ffffff', (0, 0, 2)); kamera((.4, -15.4, 5.6), (.55, 0, 2.35), 42); return dict(terang=.05)

# ---------- pelajaran 12: dinding berlapis ----------
def f11k_kotak_es():
    """Kotak es nelayan yang dibelah: papan kayu, busa putih, lalu lapisan plastik; di dalamnya es dan ikan."""
    from fauna import _ikan
    k = kayu('papan kotak es', '#a86f3f', '#6f4524', .8, 'X', .6, .1); b = mat('busa kotak es', '#fbfaf4', .95, benjol=.45, frek=34, jarak=.03); p = mat('plastik kotak es', '#8fc9e8', .3, lapis=.6)
    for x0, z0, t, m, d, y1 in ((4.5, 0, .38, k, 4.3, 2.4), (4.12, .38, .82, b, 4.1, 2.12), (3.3, 1.2, .12, p, 3.6, 1.42)): _bejana(-x0, x0, z0, 4.4, t, m, d); kubus((2 * x0 - .1, .3 if m is not b else .7, 4.36 - z0), (0, y1 - (.15 if m is not b else .35), .5 * (4.36 + z0)), m, .03)
    a = random.Random(5)
    for i in range(9):
        for j in range(3):
            for n in range(4): _es(-2.85 + .71 * i + a.uniform(-.08, .08), -1.3 + .8 * j, 1.66 + .58 * n + a.uniform(-.05, .05), .6, 9 * i + 3 * j + n, .8)
    for i, (x, y, z, r, w, q) in enumerate(((-1.55, -.9, 3.85, .1, ('#5f86b0', '#eef2f6', '#46698f'), .15), (1.45, -.6, 3.95, -.08, ('#d9694a', '#fbe3d2', '#b8482f'), -.2), (.1, .5, 4.2, .04, ('#6f8f9e', '#eef2f0', '#52707e'), .4))):
        with Kumpul() as g: _ikan(w[0], w[1], 2.7, .62, 0, w[2])
        induk(g.isi, (x, y, z), (0, r, pi if i % 2 else q))
    # tutupnya bersandar di kanan, jadi busanya terlihat
    with Kumpul() as g: kubus((8.6, .36, 4.2), (0, .2, 0), k, .05); kubus((7.2, .6, 3.0), (0, -.28, 0), b, .06)
    induk(g.isi, (7.9, 1.6, 2.2), (-.22, 0, .5)); [pipa([(s * 4.55, -.6, 3.0), (s * 5.1, -.6, 2.7), (s * 5.1, .6, 2.7), (s * 4.55, .6, 3.0)], .09, mat('tali kotak es', '#d9c08a', .9, benjol=.5, frek=30)) for s in (-1, 1)]
    from adegan_energi import _kelapa; from adegan_hayati import _laut, _perahu
    _laut('#48a5cf', 12, -.35); kubus((90, 34, .8), (0, -2, -.4), mat('pasir kotak es', '#ecd6a4', .95, ragam=.25, gelap='#d9bd84', frek=1, benjol=.25, frek2=.6), .4); _perahu((-9.5, 19.5, -.1), 1.5, .25); _kelapa(-13.5, 10, 0, 10.5, 2, 2.4); _kelapa(17, 12, 0, 9.5, 5, -2.2)
    _siang((.5, .75, -.62), 3.0, .85); lampu((-5, -10, 8), 500, 5, '#fff4e2', (0, 0, 2.2)); kamera((-1.0, -16.6, 6.6), (.9, 0, 2.45), 38); return dict(terang=0)

# ---------- pelajaran 13: konveksi ----------
def _nyala(x, y, z, t, daya=120):
    """Nyala lilin yang tenang, tinggi t."""
    for m, s in ((nyala_bahan('nyala lilin', '#ffb12e', 2.2, .9, 1.1, True, '#ff7a1a'), 1), (nyala_bahan('nyala lilin inti', '#fff0b8', 3.0, .95, 1.2), .6)):
        P = [(.2 * t * s * sin(pi * u ** .6) ** .9 * (1 - .25 * u), t * s * u) for u in [j / 18 for j in range(19)]]; P[0] = (0, 0); P[-1] = (0, t * s); bubut(P, m, (x, y, z), seg=32, sudut=0).visible_shadow = False
    titik((x, y, z + t * .5), daya, '#ffab52', .12)
def f11k_spiral():
    """Spiral kertas tergantung di atas lilin yang menyala, siap berputar."""
    m = mat('kertas spiral', '#e2553c', .7, sss=.12); n = 3.3
    def pita(u, v): q = 2 * pi * n * u + 1.2; r = .1 + 1.95 * u; l = .29 * min(1, (1 - u) * 9 + .12, u * 14 + .3); w = (v - .5) * 2 * l; r += w * .8; return (r * cos(q), r * sin(q), 6.35 - 2.55 * u ** 1.1 - w * .75)
    lembar(pita, 300, 6, m, tebal=.025); q2 = mat('garis spiral', '#ffe3b0', .7)
    lembar(lambda u, v: (lambda p, r: (p[0] * 1.004, p[1] * 1.004, p[2] + .02))(pita(.03 + .94 * u, .4 + .2 * v), 0), 300, 2, q2, tebal=.02)
    antara((0, 0, 6.4), (0, 0, 7.2), .016, mat('benang spiral', '#f3f0e8', .9), seg=8); k = kayu('tiang spiral', '#b98350', '#8a5a30', .8, 'Z', .5, .2); antara((4.0, .9, 0), (4.0, .9, 7.45), .14, k); antara((4.35, .98, 7.25), (-.35, -.08, 7.25), .12, k); silinder(1.1, .26, (4.0, .9, 0), k, .08)
    bubut([(0, 0), (1.05, 0), (1.12, .1), (1.05, .2), (.62, .22), (.58, .5), (0, .5)], mat('wadah lilin', '#c9983f', .28, logam=1), (0, 0, 0)); silinder(.42, 1.75, (0, 0, .32), mat('lilin', '#f7ecd2', .5, sss=.6), .1); antara((0, 0, 2.05), (0, 0, 2.27), .025, mat('sumbu', '#222222', .9)); _nyala(0, 0, 2.18, .95, 150)
    # korek api dan guntingan kertas di meja
    kubus((1.7, 1.05, .42), (-4.6, -.6, .21), mat('kotak korek', '#2f62d9', .6), .04, (0, 0, .35)); kubus((1.72, .6, .3), (-4.6, -.6, .22), mat('kotak korek dalam', '#f3e8cf', .8), .03, (0, 0, .35)); [antara((-3.4 + .3 * i, -1.6 + .12 * i, .05), (-2.5 + .25 * i, -1.2 - .1 * i, .05), .035, mat('batang korek', '#e6cf9a', .8), seg=8) for i in range(3)]; [bola(.075, (-2.5 + .25 * i, -1.2 - .1 * i, .06), mat('kepala korek', '#c0392b', .7), seg=14) for i in range(3)]
    with Kumpul() as g: lembar(lambda u, v: ((.55 + .22 * (v - .5)) * cos(5 * u) * (1 + u), (.55 + .22 * (v - .5)) * sin(5 * u) * (1 + u), .05 + .06 * sin(6 * u)), 80, 3, mat('kertas sisa', '#f0a02e', .8), tebal=.02)
    induk(g.isi, (6.2, -.9, 0), (0, 0, .4)); kubus((40, 30, .4), (0, 4, -.2), kayu('meja spiral', '#b98a5a', '#845a33', .5, 'X', .42, .3), .05); layar('#dfe8e6', 40, 9, 22, 3, -.2, mat('dinding spiral', '#4f7f86', .95))
    langit([(-1, '#6b5a4c'), (0, '#8d8a90'), (1, '#8aa0c4')], .4); lampu((-6, -11, 8), 900, 3.5, '#ffe9c8', (0, 0, 4)); lampu((8, -6, 7), 300, 5, '#cfe0ff', (0, 0, 3.5)); lampu((-3, 7, 9), 260, 4, '#ffffff', (0, 0, 4)); kamera((-.3, -16.6, 5.8), (.45, 0, 3.66), 42); return dict(terang=.1)

# ---------- pelajaran 14: radiasi ----------
def f11k_unggun():
    """Dua anak menghangatkan tangan di depan api unggun pada malam hari; tendanya di belakang."""
    from adegan_gerak import orang
    a = random.Random(7); k = kayu('kayu bakar', '#7a5233', '#46301f', 1, 'X', .9, 0)
    for i in range(7): q = 2 * pi * i / 7 + .3; antara((1.25 * cos(q), 1.0 * sin(q), .12), (-.18 * cos(q), -.18 * sin(q), 1.35), .17, k, .13)
    for i in range(15): q = 2 * pi * i / 15; bola(a.uniform(.27, .38), (1.95 * cos(q), 1.6 * sin(q), .12), mat('batu unggun' + str(i % 3), ('#8a8580', '#77726c', '#9a948c')[i % 3], .95, benjol=.5, frek=4), (1.2, 1, .8), 28, goyang=.22)
    [bola(a.uniform(.09, .2), (a.uniform(-1, 1), a.uniform(-.8, .8), .1), pijar('bara unggun' + str(i % 3), ('#ff4a0a', '#ff7a18', '#c92c08')[i % 3], 1.1), seg=12, goyang=.3) for i in range(46)]; _api(0, 0, .3, 3.3, 11, 20)
    for i in range(34): z = a.uniform(2.6, 6.2); bola(a.uniform(.015, .04), (a.gauss(0, .25 + .13 * z), a.gauss(0, .5), z), pijar('percik unggun', '#ffb04a', 7), seg=8)
    titik((0, -.5, 1.9), 950, '#ff9a42', .5); titik((0, .6, 2.4), 420, '#ff8a30', .6)
    for s, baju, celana, rambut, ku in ((1, '#2f8f86', '#34435f', '#2a1d18', False), (-1, '#b8336a', '#3a4a6b', '#1f1714', True)):
        with Kumpul() as g: orang(dict(leher=(.24, 1.95), siku=((.8, 1.15), (.86, 1.0)), tangan=((1.72, 1.35), (1.8, 1.12)), lutut=((1.1, .1), (1.16, .02)), kaki=((1.25, -.98), (1.42, -1.0))), baju, celana, s, rambut, kuncir=ku)
        induk(g.isi, (-s * 4.35, .1, 1.12)); antara((-s * 4.5, -1.35, .42), (-s * 4.5, 1.5, .42), .42, kayu('batang duduk', '#8a5f3c', '#573a24', 1, 'Y', .9, 0))
    with Kumpul() as g:
        t = mat('kain tenda', '#c9673a', .85, sss=.2, benjol=.1, frek=20); jala('tenda kemah', [(-2.6, 0, 0), (0, 0, 3.5), (2.6, 0, 0), (-2.6, 4.6, 0), (0, 4.6, 3.5), (2.6, 4.6, 0)], [(0, 3, 4, 1), (1, 4, 5, 2), (3, 5, 4)], t, halus=False); jala('muka tenda', [(-2.6, 0, 0), (0, 0, 3.5), (-.95, 0, 0), (2.6, 0, 0), (.95, 0, 0)], [(0, 2, 1), (4, 3, 1)], mat('kain tenda muka', '#d97b48', .85, sss=.2), halus=False); jala('dalam tenda', [(-1.1, .35, 0), (0, .35, 3.0), (1.1, .35, 0)], [(0, 2, 1)], pijar('cahaya tenda', '#ffc97a', .8), halus=False); antara((0, -.06, 0), (0, -.06, 3.75), .05, mat('tiang tenda', '#cfd5de', .4, logam=.7))
    induk(g.isi, (-7.6, 5.2, 0), (0, 0, .42), 1.15)
    for i in range(30): x = -21 + 1.5 * i + a.uniform(-.5, .5); cemara(x, a.uniform(12, 18), 0, a.uniform(6, 10), '#2c4a3a')
    _padang('#46603d', '#2f4530'); bintang(650, 300, .5, 2.2); langit([(-1, '#0d1424'), (0, '#24365c'), (.35, '#131f3f'), (1, '#0a1128')], .55); matahari((.5, .6, -.7), .32, '#a9c0ff', 3); kamera((0, -14.6, 3.5), (0, 0, 2.55), 40); return dict(terang=.25)

# ---------- pelajaran 15: pergeseran Wien ----------
BARA = ((0, '#3f444f'), (.3, '#43353a'), (.42, '#6b1d14'), (.55, '#b52a12'), (.68, '#ee5218'), (.8, '#ff8f2a'), (.9, '#ffc562'), (1, '#fff3d2'))
def _warna_bara(q):
    for (a, w), (b, v) in zip(BARA, BARA[1:]):
        if q <= b: return campur(w, v, (q - a) / (b - a))
    return BARA[-1][1]
def f11k_tempa():
    """Batang besi membara dipukul palu di atas paron; ujungnya kuning keputihan, pangkalnya merah gelap."""
    a = random.Random(3); b = mat('besi paron', '#6b7382', .38, logam=.85, benjol=.15, frek=8, ragam=.3, gelap='#4d5462'); z0 = 1.6
    P = [(-2.6, 0), (2.6, 0), (2.3, .45), (1.05, .9), (.9, 1.5), (1.4, 2.0), (2.4, 2.15), (2.4, 2.95), (-2.7, 2.95), (-2.7, 2.3), (-1.4, 2.0), (-.9, 1.5), (-1.05, .9), (-2.3, .45)]
    lempeng(P, 1.8, b, (0, 0, z0), (pi / 2, 0, 0), tumpul=.08); antara((2.3, 0, z0 + 2.55), (4.7, 0, z0 + 2.72), .42, b, .07, tumpul=.05); silinder(2.9, z0, (0, 0, 0), kayu('tunggul paron', '#8f6540', '#5b3d26', .8, 'Z', .9, 0), .08); zb = z0 + 3.14; n = 70; x0, x1 = -6.2, 1.9
    kubus((.3 * (x1 - x0), .5, .36), (x0 + .15 * (x1 - x0), -.15, zb), mat('besi dingin', '#4a505c', .5, logam=.7), .04)
    for i in range(int(.3 * n), n):
        q = (i + .5) / n; m = pijar(f'bara{i}', _warna_bara(q), .35 + 3.4 * max(0, q - .36) ** 1.5); kubus(((x1 - x0) / n + .012, .5, .36), (x0 + (x1 - x0) * q, -.15, zb), m, 0)
    titik((.9, -1.3, zb + .9), 130, '#ff9a3c', .3); h = _baja('#8f97a5', .35); [pipa([(-9.5, -.15, zb + s * .75), (-7.2, -.15, zb + s * .55), (-6.35, -.15, zb + s * .1), (-5.6, -.15, zb - s * .24), (-4.7, -.15, zb - s * .22)], .11, h) for s in (-1, 1)]; silinder(.2, .5, (-6.2, .1, zb), h, .04, (pi / 2, 0, 0))
    with Kumpul() as g: kubus((1.0, 1.0, 1.8), (0, 0, .9), mat('kepala palu', '#7c8492', .32, logam=.9), .12); antara((0, -.2, 1.0), (6.5, -1.2, 1.5), .16, kayu('gagang palu', '#b98350', '#8a5a30', 1, 'X', .5, .2))
    induk(g.isi, (.95, -.15, zb + .26), (0, -.2, 0))
    for i in range(130):
        q, v = a.uniform(-.5, pi + .5), a.uniform(.7, 3.4); t = a.uniform(.4, 1); p = Vector((.95 + v * cos(q) * t, -.7 + a.uniform(-1.2, .3), zb + .15 + v * (.55 * abs(sin(q)) + .15) * t - .55 * t * t)); d = Vector((cos(q), 0, .5 * abs(sin(q)) - .5 * t)).normalized(); antara(tuple(p), tuple(p + d * a.uniform(.06, .26)), a.uniform(.01, .022), pijar('percik tempa' + str(i % 2), ('#ffb347', '#ffe0a0')[i % 2], 9), seg=6)
    # tungku bata di belakang
    X, Y = 6.4, 5.4; u = [mat('bata tungku' + str(i), w, .95, benjol=.3, frek=12) for i, w in enumerate(('#9a5a42', '#86492f', '#a8684c'))]
    [kubus((.94, .9, .42), (X - 2.8 + .98 * i + (.49 if j % 2 else 0), Y - 1.7, .22 + .46 * j), a.choice(u), .04) for i in range(6) for j in range(7)]; kubus((6.0, 3.2, 3.1), (X, Y, 1.6), mat('isi tungku', '#6d3c29', .95), .05)
    for i in range(80): bola(a.uniform(.18, .34), (X + a.uniform(-2.2, 2.2), Y + a.uniform(-1.2, 1.2), 3.3 + a.uniform(-.05, .15)), mat('arang', '#1f1d20', .9, benjol=.5, frek=5) if i % 2 else pijar('arang bara' + str(i % 3), ('#ff4a0a', '#ff7a18', '#c92c08')[i % 3], 1.2), seg=14, goyang=.3)
    _api(X, Y, 3.3, 2.5, 5, 16); titik((X, Y - 1.0, 4.6), 520, '#ff8a34', .5); kubus((6.4, .3, 3.0), (X, Y + 1.9, 7.6), mat('cerobong', '#4a4442', .9), .05)
    # perkakas di dinding
    [antara((x, 8.6, 8.4), (x, 8.6, 6.4 - .5 * (i % 2)), .11, kayu('gagang dinding', '#8f6540', '#5b3d26', 1, 'Z')) for i, x in enumerate((-7.5, -6.2, -4.9, -3.6))]; [kubus((.9, .5, .5), (x, 8.55, 6.2 - .5 * (i % 2)), h, .08) for i, x in enumerate((-7.5, -6.2, -4.9, -3.6))]; kubus((6.4, .3, .4), (-5.5, 8.9, 8.5), mat('papan perkakas', '#6d4a2f', .9), .05)
    kubus((60, 40, .2), (0, 4, -.1), mat('lantai bengkel', '#6b625a', .95, ragam=.5, gelap='#4f4842', frek=1.2, benjol=.3), 0); layar('#5b5048', 50, 9.4, 22, 1, -.1, mat('dinding bengkel', '#5f544c', .95, benjol=.2, frek=8))
    langit([(-1, '#3a332e'), (0, '#4f4a48'), (1, '#6a7180')], .35); lampu((-8, -10, 9), 620, 4, '#dfe8ff', (-1, 0, 3)); lampu((6, -10, 6), 160, 5, '#ffe2c0', (0, 0, 3)); kamera((-.3, -16.4, 6.8), (.5, 0, 4.05), 40); return dict(terang=.15)

# ---------- pelajaran 16: termos ----------
def f11k_termos():
    """Termos terbelah: badan luar, dua dinding kaca perak dengan ruang hampa di antaranya, sumbat, dan teh panas di dalamnya."""
    x, y = -1.6, 0; s = lambda P, m, u=1: bubut(P, m, (x, y, 0), 0, pi, 72)
    s([(0, 0), (1.95, 0), (2.05, .1), (2.05, 5.3), (1.18, 6.25), (1.18, 6.7), (1.05, 6.7), (1.05, 6.18), (1.9, 5.24), (1.9, .17), (0, .17)], mat('badan termos', '#2f6fb5', .28, lapis=.8)); kaca_ = mat('kaca perak termos', '#dfe6ee', .16, logam=.9)
    s([(0, .5), (1.58, .5), (1.68, .6), (1.68, 5.1), (.98, 5.95), (.98, 6.72), (.7, 6.72), (.7, 5.7), (1.18, 5.0), (1.18, .98), (0, .98), (0, .89), (1.28, .89), (1.28, 5.03), (.79, 5.76), (.79, 6.63), (.89, 6.63), (.89, 5.9), (1.58, 5.06), (1.58, .6), (0, .6)], kaca_)
    s([(0, 1.0), (1.16, 1.0), (1.16, 4.55), (0, 4.55)], mat('teh termos', '#93441a', .12, lapis=.9)); s([(0, 5.7), (.62, 5.7), (.66, 6.75), (1.14, 6.8), (1.14, 7.45), (1.05, 7.55), (0, 7.55)], mat('sumbat termos', '#2f3542', .5, lapis=.3)); [bubut([(.7, .22), (1.2, .22), (1.2, .48), (.7, .48)] + [(.7, .22)], mat('karet termos', '#3a3f4b', .7), (x, y, 0), 0, pi, 48)]
    _cangkir(4.1, -.7, 1.15, '#f3efe4', mat('teh termos', '#93441a', .12, lapis=.9), 1.0); [kepulan(4.1 + dx, -.6, 1.45, 2.3, .22, '#ffffff', 9, (.1, 0), .24, b) for dx, b in ((-.3, 3), (.3, 9))]; bubut([(0, 0), (1.2, 0), (1.95, .18), (1.98, .26), (1.15, .12), (0, .12)], mat('tatakan termos', '#f3efe4', .22, lapis=.9), (4.1, -.7, 0))
    kr = mat('biskuit termos', '#d9a860', .85, benjol=.4, frek=14); [silinder(.62, .2, (6.9 + .12 * i, .9 - .1 * i, .05 + .22 * i), kr, .06) for i in range(4)]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja termos', '#cfa26c', '#a27343', .5, 'X', .42, .3), .05); layar('#dfe8e6', 40, 9, 22, 3, -.2, mat('dinding termos', '#cfdcd2', .95)); _dalam()
    lampu((-7, -8, 10), 1250, 3, '#fff0d8', (0, 0, 2.5)); lampu((8, -6, 7), 360, 5, '#dbe8ff', (0, 0, 2.5)); lampu((1, -12, 4), 220, 6, '#ffffff', (-1.6, 0, 3)); lampu((2, 6.5, 8), 480, 4, '#ffffff', (0, 0, 3)); kamera((.6, -19.4, 5.4), (1.35, 0, 3.72), 42); return dict(terang=.05)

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
    antara((0, .2, 9.6), (0, .2, -1.2), .22, b); silinder(1.25, 3.0, (0, .2, 4.4), kx, .1); [silinder(1.55, .28, (0, .2, z), b, .08) for z in (4.2, 7.2)]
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

def f11k_sisir():
    """Sambungan jembatan dari atas, 2 kotak berukuran 220 x 130: ruas kiri, lalu ruas kanan. Pangkal giginya di tengah kotak, panjang giginya 110."""
    asp = mat('aspal alat', '#5b5f6a', .95, benjol=.6, frek=26, ragam=.2, gelap='#4c505b', frek2=2.5); b = mat('baja sisir alat', '#b7bfcc', .36, logam=.85, benjol=.04, frek=20); h = mat('baut alat', '#6d7583', .4, logam=.8); p = mat('marka alat', '#f0eee4', .85, benjol=.3, frek=16); n = 5; q = 13 / n
    for s, x0, g in ((1, -11, .02), (-1, 11, .5)):
        kubus((9.5, 12.96, .6), (x0 - s * 6.25, 0, -.3), asp, 0); kubus((7.0, .62, .02), (x0 - s * 6.6, 0, .01), p, 0); P = [(x0 - s * 1.55, -6.48), (x0, -6.48)]
        for i in range(n): a = -6.5 + q * (i + g) + .02; P += [(x0, a), (x0 + s * 10.9, a), (x0 + s * 10.9, a + q * .44), (x0, a + q * .44)]
        lempeng(P + [(x0, 6.48), (x0 - s * 1.55, 6.48)], .5, b, (0, 0, -.2), tumpul=.05); [silinder(.34, .12, (x0 - s * .85, -5.4 + 2.7 * i, .04), h, .04, seg=6) for i in range(5)]
    _cahaya_gambar(2.6); kamera_datar(44, 89.9); return dict(tembus=True)
def f11k_dudukan():
    """Penjepit bimetal, 70 x 170; mulut jepitannya di (66, 70)."""
    b, h, k = _baja('#a4acba', .28), mat('alas dudukan', '#3f4654', .5, logam=.3), mat('kenop dudukan', '#2f62d9', .4, lapis=.5); kubus((6.6, 3.4, 1.0), (0, .3, -7.8), h, .2); antara((-1.4, .6, -7.6), (-1.4, .6, 7.9), .3, b); bola(.42, (-1.4, .6, 7.9), h); kubus((2.0, 1.8, 3.0), (-1.2, 0, 1.5), h, .25); [kubus((3.6, 1.9, .8), (1.4, 0, 1.5 + s * .95), b, .12) for s in (-1, 1)]; antara((1.6, 0, 2.6), (1.6, 0, 4.0), .2, b); silinder(.62, .5, (1.6, 0, 3.7), k, .1); _cahaya_gambar(2.4); kamera_datar(17, 0); return dict(tembus=True)
def f11k_alarm():
    """Lampu alarm, 2 sikap berukuran 50 x 50: mati dan menyala."""
    d = mat('dasar alarm', '#2f3542', .45, lapis=.4)
    for i in (0, 1):
        x = -2.5 + 5 * i; silinder(1.7, .7, (x, 0, -2.1), d, .15); silinder(1.45, .35, (x, 0, -1.45), _baja('#aeb6c3'), .06); m = mat('kubah alarm' + str(i), '#8f1f1a' if not i else '#ff2414', .15, lapis=1, pijar=0 if not i else 1.1); bubut([(0, 0), (1.2, 0), (1.25, .1)] + [(1.22 * cos(q), 1.25 + 1.2 * sin(q)) for q in [pi / 2 * j / 14 for j in range(15)]], m, (x, 0, -1.1))
    _cahaya_gambar(2.4); kamera_datar(10, 8); return dict(tembus=True)
def f11k_lidah_api():
    """Nyala api kecil, 4 sikap berukuran 40 x 60; pangkalnya di (20, 56)."""
    [_api(-6 + 4 * i, 0, -2.6, 4.6, 3 + i, 7) for i in range(4)]; _cahaya_gambar(1); kamera_datar(16, 0); return dict(tembus=True)
def f11k_cincin():
    """Cincin kuningan bergagang, 2 lapis berukuran 180 x 90: bagian belakang, lalu bagian depan. Pusat lubangnya di (125, 45), jari-jarinya 23."""
    k = mat('kuningan cincin', '#d8a63f', .24, logam=1); K = [(2.3, -.45), (3.35, -.45), (3.45, -.35), (3.45, .35), (3.35, .45), (2.3, .45), (2.3, -.45)]
    bubut(K, k, (-9 + 3.5, 0, 0), -.02, pi + .02, 64); antara((-9 + .2, .1, 0), (-9 - 3.4, .1, 0), .28, _baja('#9aa2b0', .3)); antara((-9 - 3.0, .1, 0), (-9 - 8.4, .1, 0), .62, kayu('gagang cincin', '#a8663a', '#6d3c1f', 1, 'X', .4, .5), .56, tumpul=.2); silinder(.66, .4, (-9 - 3.2, .1, 0), k, .05, (0, pi / 2, 0))
    bubut(K, k, (9 + 3.5, 0, 0), -pi - .06, .06, 64); _cahaya_gambar(2.5); kamera_datar(36, 24); return dict(tembus=True)
def f11k_bola_rantai():
    """Bola kuningan bergantung, 60 x 120; pusat bolanya di (30, 90), jari-jarinya 23."""
    k = mat('kuningan bola', '#d8a63f', .2, logam=1); bola(2.3, (0, 0, -3), k, seg=80); cincin(0, 0, -.45, .3, .1, k); r = _baja('#9aa2b0', .3); [antara((0, 0, z - .16), (0, 0, z + .3), .09 if i % 2 else .14, r) for i, z in enumerate([-.1 + .46 * i for i in range(14)])]; _cahaya_gambar(2.5); kamera_datar(12, 24); return dict(tembus=True)
def f11k_tangki_bensin():
    """Tangki terbelah berleher, 170 x 120. Isinya x 12-148, y 34-112; lehernya x 108-132, bibirnya setinggi y 10."""
    m = mat('baja tangki bensin', '#c9402f', .35, lapis=.7); P = [(2.0, 5.0), (2.0, 3.0), (-7.7, 3.0), (-7.7, -5.6), (6.7, -5.6), (6.7, 3.0), (5.0, 3.0), (5.0, 5.0), (4.7, 5.0), (4.7, 2.6), (6.3, 2.6), (6.3, -5.2), (-7.3, -5.2), (-7.3, 2.6), (2.3, 2.6), (2.3, 5.0)]
    lempeng(P, 3.2, m, (0, 0, 0), (pi / 2, 0, 0), tumpul=.06); [kubus((1.6, 3.0, .35), (x, 0, -5.75), mat('kaki tangki', '#2f3542', .5), .1) for x in (-6, 5)]; _cahaya_gambar(2.4); kamera_datar(17, 0); return dict(tembus=True)
def f11k_gelas_ukur():
    """Gelas ukur terbelah, 50 x 120. Bagian dalamnya x 12-38, y 8-108."""
    m = mat('kaca gelas ukur', '#a9cddd', .1, lapis=1, alfa=.6); _bejana(-1.65, 1.65, -5.1, 5.3, .35, m, 2.4); kubus((4.4, 3.2, .5), (0, 0, -5.45), m, .15); _cahaya_gambar(2.4); kamera_datar(12, 0); return dict(tembus=True)
def f11k_labu():
    """Labu berpipa kecil, 120 x 230. Pusat labunya di (60, 170), jari-jari dalamnya 47; pipanya x 57-63 dari y 6 sampai 100."""
    m = mat('kaca labu', '#a9cddd', .1, lapis=1, alfa=.6); zc = -5.5; b = math.asin(1.5 / 5.2); d = math.asin(1.1 / 4.7); L = lingkar(0, zc, 5.2, pi / 2 + b, 2.5 * pi - b, 72) + [(1.5, zc + 5.2 * cos(b))]; D = lingkar(0, zc, 4.7, 2.5 * pi - d, pi / 2 + d, 72) + [(-1.1, zc + 4.7 * cos(d))]
    lempeng([(-1.5, 1.9)] + L + [(1.5, 1.9), (1.1, 1.9)] + D + [(-1.1, 1.9)], 2.6, m, (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); kt = mat('karet labu', '#8c4a34', .7); [kubus((1.35, 2.5, 2.1), (s * .98, 0, 1.75), kt, .16) for s in (-1, 1)]; [kubus((.22, .9, 10.4), (s * .42, 0, 5.8), m, .06) for s in (-1, 1)]; _cahaya_gambar(2.4); kamera_datar(23, 0); return dict(tembus=True)
def f11k_danau():
    """Danau terbelah di musim dingin, 360 x 210. Airnya di antara (52, 92), (98, 180), (262, 180), dan (308, 92); permukaannya di y 92."""
    t = mat('tanah danau', '#8a6446', .95, benjol=.5, frek=6, ragam=.5, gelap='#654530', frek2=1.6); s = mat('salju', '#f4f8fc', .8, benjol=.35, frek=5, sss=.2); b = mat('batu danau', '#9a9187', .9, benjol=.5, frek=5); z = 1.3
    lempeng([(-18.2, z), (-12.8, z), (-8.2, -7.5), (8.2, -7.5), (12.8, z), (18.2, z), (18.2, -10.7), (-18.2, -10.7)], 6, t, (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); a = random.Random(4); [bola(a.uniform(.3, .75), (x, -2.7, zz), b, (1.3, .5, .9), 24, goyang=.2) for x, zz in ((-15.5, -3), (-12.6, -8.6), (-4, -9.2), (3, -8.9), (11.5, -7.6), (15.8, -4.2), (14.6, -.6), (-16.5, -7), (8, -9.6))]
    for q in (-1, 1): bola(1, (q * 15.7, 0, z), s, (3.0, 2.6, .55), 64, goyang=.12, frek=2.6); bola(1, (q * 17.2, .5, z + .1), s, (2.2, 2.6, .9), 48, goyang=.12)
    c = lambda x, y, u: (cemara(x, y, z, u, '#2f5f4c'), [bubut([(0, z + .25 + f * u + .1), (u * .13 * sin(pi * f) ** .6 * (1 - f * .45) * .8, z + .2 + f * u), (0, z + .25 + f * u + .55)], s, (x, y, 0), seg=24) for f in (.45, .65, .85)]); c(-16.6, 1.2, 5.2); c(-14.7, 1.6, 3.9); c(16.9, 1.4, 4.4)
    w = kayu('pondok danau', '#a8663a', '#6d3c1f', .8, 'X', .6, .1); kubus((2.6, 2, 1.7), (14.3, 1.2, z + 1.0), w, .05); lempeng([(-1.7, 0), (1.7, 0), (0, 1.35)], 2.6, s, (14.3, 1.2, z + 1.8), (pi / 2, 0, 0), tumpul=.08); kubus((.6, .1, .6), (14.3, .15, z + 1.1), pijar('jendela pondok', '#ffd27a', 1.6), .03); [kepulan(15.0, 1.4, z + 3.0, 2.0, .18, '#cfd6e2', 7, (.3, 0), .5, 3)]
    _cahaya_gambar(2.3); kamera_datar(36, 0, (0, 0, .2)); return dict(tembus=True)
def f11k_ikan():
    """Dua ikan menghadap kanan, 2 kotak berukuran 50 x 30."""
    from fauna import _ikan
    for i, (w, p, f) in enumerate((('#e07a3c', '#fbe6cf', '#c65c22'), ('#5f8fd0', '#e8eef6', '#3f6fb0'))):
        with Kumpul() as g: _ikan(w, p, 2.9, .72, 0, f)
        induk(g.isi, (-2.3 + 5 * i, 0, 0), (0, 0, .12 if i else -.12))
    _cahaya_gambar(2.5); kamera_datar(10, 0); return dict(tembus=True)

def f11k_kotak_uap():
    """Tangki air mendidih, 80 x 210. Empat lubang batangnya di sisi kanan, setinggi y 33, 81, 129, dan 177."""
    b = mat('tangki uap', '#5f86a0', .35, logam=.5, lapis=.5); kubus((6.6, 4, 19.6), (-.5, .2, 0), b, .55); [kubus((6.9, 4.3, .5), (-.5, .2, z), _baja('#b7bfcc', .3), .1) for z in (-9.0, 9.0)]; [bola(.2, (x, -1.95, z), _baja('#dfe4ec', .25), seg=16) for x in (-3.1, -.5, 2.1) for z in (-9.0, 9.0)]
    kubus((3.4, .2, 12.6), (-.8, -1.85, 0), _baja('#b7bfcc', .3), .3); kubus((2.7, .2, 11.9), (-.8, -1.95, 0), mat('air tangki uap', '#bfe3f2', .06, lapis=1), .25); a = random.Random(3); [bola(a.uniform(.1, .3), (-.8 + a.uniform(-1.05, 1.05), -2.05, a.uniform(-5.4, 5.4)), mat('gelembung tangki', '#f4fbfe', .05, lapis=1, alfa=.8), seg=20) for _ in range(34)]
    for z in (7.2, 2.4, -2.4, -7.2): silinder(1.25, .8, (2.75, 0, z), mat('karet tangki', '#2f3542', .6), .12, (0, pi / 2, 0)); silinder(1.0, .5, (3.35, 0, z), _baja('#c9ced8', .25), .08, (0, pi / 2, 0))
    _cahaya_gambar(2.4); kamera_datar(21, 0); return dict(tembus=True)
def f11k_dinding():
    """Penampang empat dinding, 4 kotak berukuran 100 x 150: besi, kaca, kayu, gabus. Dipotong kode menurut tebalnya."""
    x = lambda i: -15 + 10 * i; kubus((10, 3, 15.4), (x(0), 0, 0), mat('besi dinding', '#8a92a0', .42, logam=.75, benjol=.12, frek=9, ragam=.35, gelap='#6b7280', frek2=1.2), 0); kubus((10, 3, 15.4), (x(1), 0, 0), mat('kaca dinding', '#a9dcd6', .08, lapis=1, ragam=.2, gelap='#8fcac6', frek2=.6), 0)
    [kubus((w, .1, 15.6), (x(1) + dx, -1.55, 0), mat('kilau kaca', '#f4fdfb', .1, lapis=1, alfa=.5), 0, (0, .2, 0)) for dx, w in ((-2.7, .8), (-1.5, .3), (2.6, .9))]
    for j in range(5): kubus((10, 3, 3.02), (x(2), 0, -6.1 + 3.06 * j), kayu('kayu dinding' + str(j % 3), ('#c98d52', '#bf8148', '#d19a60')[j % 3], ('#965f33', '#8a552c', '#a06c3c')[j % 3], .8, 'X', .55, .15), .07)
    kubus((10, .4, 15.4), (x(2), 1.2, 0), mat('celah papan', '#5d3a20', .9), 0); g = mat('gabus dinding', '#c79a63', .95, benjol=.7, frek=9, ragam=.75, gelap='#8a5f34', frek2=7); kubus((10, 3, 15.4), (x(3), 0, 0), g, 0); a = random.Random(6); [bola(a.uniform(.12, .34), (x(3) + a.uniform(-4.9, 4.9), -1.5, a.uniform(-7.4, 7.4)), mat('butir gabus' + str(i % 3), ('#7d5530', '#dcb581', '#a87843')[i % 3], .95), (1, .12, a.uniform(.6, 1)), 14, goyang=.3) for i in range(210)]
    _cahaya_gambar(2.4); lampu((0, -18, 10), 1500, 16, '#ffffff', (0, 0, 0)); kamera_datar(40, 0); return dict(tembus=True)
def f11k_bak():
    """Bak kaca terbelah, 260 x 170. Bagian dalamnya x 10-250, y 8-158."""
    m = mat('kaca bak', '#a9cddd', .1, lapis=1, alfa=.6); _bejana(-12.5, 12.5, -7.8, 7.7, .5, m); [kubus((.8, 3.1, .3), (s * 12.35, 0, 7.8), m, .12) for s in (-1, 1)]; _cahaya_gambar(2.4); kamera_datar(26, 0); return dict(tembus=True)
def f11k_spiritus():
    """Lampu spiritus, 60 x 60; ujung sumbunya di (30, 11)."""
    m = mat('kaca spiritus', '#a9cddd', .06, lapis=1, alfa=.5); bubut([(0, -2.8), (2.1, -2.8), (2.35, -2.6), (2.4, -1.6), (1.7, -.4), (.8, .3), (.75, .7), (0, .7)], m, (0, 0, 0)); bubut([(0, -2.6), (2.1, -2.6), (2.2, -1.6), (0, -1.6)], cairan('spiritus', '#5b6fd8', .85), (0, 0, 0)); silinder(.95, .75, (0, 0, .5), _baja('#c9ced8', .25), .1); silinder(.36, .6, (0, 0, 1.2), mat('sumbu spiritus', '#f3eee0', .95, benjol=.4, frek=30), .06); _cahaya_gambar(2.4); kamera_datar(6, 4); return dict(tembus=True)
def f11k_pantai():
    """Pantai dari samping, 360 x 170: darat di kiri, laut di kanan. Permukaan darat setinggi y 112, muka laut y 118."""
    from adegan_energi import _kelapa; from adegan_hayati import _perahu
    z = -2.7; t = mat('tanah pantai', '#8a6446', .95, benjol=.5, frek=6, ragam=.5, gelap='#654530', frek2=1.6); r = mat('rumput pantai', '#7fae55', .95, benjol=.5, frek=14, ragam=.4, gelap='#5f8f3f'); p = mat('pasir pantai', '#ecd6a4', .95, ragam=.25, gelap='#d9bd84', frek=1, benjol=.3, frek2=.6)
    profil([(-18.2, -9), (18.2, -9), (18.2, -7.6), (9, -7.2), (3.6, -4.8), (.6, z - .3), (-3.0, z - .02), (-18.2, z - .02)], 5, t, .4, .1); profil([(-7.4, z - .3), (-3.0, z - .25), (.6, z - .5), (3.6, -5.0), (3.6, -4.65), (.7, z - .08), (-3.0, z + .12), (-7.4, z + .12)], 5.1, p, .4, .08); kubus((11.2, 5.1, .35), (-12.8, .4, z), r, .12)
    air = [(18.2, -3.3), (1.55, -3.3), (3.7, -4.85), (9, -7.25), (18.2, -7.65)]; o = profil(air, 4.9, mat('laut pantai', '#3f93c9', .1, lapis=1, alfa=.86), .4, .02)
    _kelapa(-15.4, 1.0, z, 8.2, 2, 1.6); _kelapa(-6.6, 1.2, z, 6.6, 5, 1.5)
    with Kumpul() as g: kubus((4.4, 2.6, 2.6), (0, 0, 1.7), kayu('gubuk pantai', '#c08a55', '#8b5a32', .8, 'X', .7, .05), .05); [antara((x, y, 0), (x, y, .6), .12, mat('tiang gubuk', '#7a5638', .8)) for x in (-1.9, 1.9) for y in (-1.1, 1.1)]; lempeng([(-2.9, 0), (2.9, 0), (1.5, 1.9), (-1.5, 1.9)], 3.4, mat('atap gubuk', '#b98f4f', .95, benjol=.8, frek=18), (0, 0, 2.9), (pi / 2, 0, 0), tumpul=.12); kubus((.9, .1, 1.7), (-.9, -1.33, 1.3), mat('pintu gubuk', '#6b4529', .7), .03); kubus((1.0, .1, .8), (.95, -1.33, 1.8), mat('jendela gubuk', '#ffe2a0', .5, pijar=.25), .03)
    induk(g.isi, (-11.0, .2, z)); _perahu((11.4, .6, -3.35), 1.0, -.12); _cahaya_gambar(2.4); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)

def f11k_bola_pijar():
    """Bola logam pada 300, 900, 1.200, 1.600, 2.200, 3.200, 4.500, dan 6.000 K, 8 kotak berukuran 80 x 80; jari-jarinya 32."""
    for i, (w, v, k) in enumerate((('#4a505c', None, 0), ('#5a1409', '#8f2210', .7), ('#a52a08', '#e2480f', 1.0), ('#d9530a', '#ff8a1f', 1.2), ('#f98a1e', '#ffbf55', 1.7), ('#ffb75c', '#ffe0a6', 2.4), ('#ffdcae', '#fff4e2', 3.6), ('#dfe8ff', '#ffffff', 5))):
        x = -28 + 8 * i
        if not v: bola(3.2, (x, 0, 0), mat('bola dingin', w, .35, logam=.75, benjol=.06, frek=12), seg=80); continue
        bola(3.2, (x, 0, 0), pijar(f'bola pijar{i}', w, .8 * k), seg=80); bola(3.21, (x, 0, 0), nyala_bahan(f'bola pijar inti{i}', v, 1.0 * k, .95, .9), seg=80)
    _cahaya_gambar(2.2); kamera_datar(64, 0); return dict(tembus=True)
def f11k_termos_alat():
    """Termos terbelah untuk alat, 3 lapis berukuran 120 x 220: badan dengan dinding kaca bening, dinding kaca berlapis perak saja, lalu sumbatnya."""
    def kulit(luar, dalam_, m, x, d):   # penampang berbentuk botol: setengah kanannya ditulis dari bawah ke atas
        k = lambda P: [(-a, b) for a, b in P]; return lempeng(k(luar[::-1]) + luar + dalam_[::-1] + k(dalam_), d, m, (x, 0, 0), (pi / 2, 0, 0), tumpul=.05)
    def dinding(x, m):   # dua dinding kaca, tersambung di bibirnya
        kulit([(5.0, -9.8), (5.0, 5.3), (2.5, 7.65), (2.5, 10.0)], [(4.6, -9.4), (4.6, 5.15), (2.16, 7.45), (2.16, 10.0)], m, x, 3.0)
        kulit([(3.4, -8.2), (3.4, 4.6), (1.72, 6.25), (1.72, 10.0)], [(3.0, -7.8), (3.0, 4.45), (1.4, 6.05), (1.4, 10.0)], m, x, 3.0); [kubus((1.14, 3.0, .36), (x + s * 1.95, 0, 10.0), m, .08) for s in (-1, 1)]
    kulit([(5.6, -10.4), (5.6, 5.6), (3.0, 8.0), (3.0, 9.6)], [(5.2, -10.0), (5.2, 5.4), (2.65, 7.8), (2.65, 9.6)], mat('badan termos alat', '#2f6fb5', .35, lapis=.6), -12, 3.4)
    dinding(-12, mat('kaca bening termos', '#a9cddd', .1, lapis=1, alfa=.6)); dinding(0, mat('kaca perak alat', '#e6ebf2', .2, logam=.85))
    kubus((2.66, 2.8, 3.6), (12, 0, 8.6), mat('sumbat alat', '#c79a63', .9, benjol=.4, frek=9, ragam=.5, gelap='#9a6c3e', frek2=5), .2); kubus((3.9, 3.0, .9), (12, 0, 10.35), mat('kepala sumbat', '#2f3542', .5, lapis=.3), .15); _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True)
