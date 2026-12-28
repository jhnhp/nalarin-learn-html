"""Matematika Kelas 11 bab 1, Analisis Data Bivariat. Semuanya ilustrasi untuk pembuka dan cerita pelajaran."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, cairan
from adegan_fisika import pohon, cemara
from adegan_gerak import orang
from adegan_data import TEGAK, BAJU
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio, _pensil
from fauna import _unggas, _paruh, _sayap, _mata, _kaki_burung

BIRU, JINGGA, HIJAU, MERAH, UNGU = '#2f62d9', '#f0a02e', '#37a06b', '#d9493a', '#7a4fc4'
BASKET = ((1, 2), (2, 5), (3, 4), (4, 7), (5, 7))   # lima pemain basket di pelajaran 9 sampai 11
HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, w='#fffdf7', rot=(pi / 2, 0, 0), tebal=.003, **o): return _teks(isi, ukuran, pos, mat('tulis' + w, w, .6), rot, tebal, huruf=HURUF, **o)
def _selubung(R, m, sudut=60):
    """Kulit dari cincin-cincin yang banyak titiknya sama."""
    n = len(R[0]); return jala('selubung', [p for r in R for p in r], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(R) - 1) for j in range(n)], m, sudut=sudut)

# ---------- pelajaran 1: dua kaus bernomor ----------
def _kaus(x, z, w, nomor, lis='#fffdf7'):
    """Kaus olahraga di gantungan, tingginya 3 satuan; (x, z) letak kerahnya."""
    kain, tepi = mat('kain' + w, w, .82, benjol=.2, frek=70, jarak=.01), mat('lis' + lis, lis, .75); kotak = lambda t, p=2.7: (abs(cos(t)) ** p + abs(sin(t)) ** p) ** (-1 / p); N = 120
    def badan(h, a, d):
        g = .055 * min(1, -h / 2.2); return [(x + a * kotak(t) * cos(t) + g * .5 * sin(5 * t + x), d * kotak(t) * sin(t) + g * sin(8 * t + 1.3 + x), z + h) for t in [2 * pi * i / N for i in range(N)]]
    P = ((-3.0, 1.14, .34), (-2.9, 1.13, .34), (-2.4, 1.10, .33), (-1.6, 1.07, .34), (-1.0, 1.08, .34), (-.55, 1.12, .31), (-.33, 1.04, .27), (-.17, .82, .22), (-.05, .54, .19), (0, .41, .17)); _selubung([badan(*p) for p in P], kain)
    _selubung([badan(h, a + .012, d + .012) for h, a, d in ((-3.02, 1.14, .34), (-2.84, 1.13, .34))], tepi); pipa([(x + .41 * cos(t), .17 * sin(t), z + .01 - .07 * (sin(t) < 0) * -sin(t)) for t in [2 * pi * i / 40 for i in range(40)]], .055, tepi, siklik=True)
    for s in (-1, 1):
        A, B = Vector((x + s * .74, 0, z - .42)), Vector((x + s * 1.66, 0, z - 1.18)); d = (B - A).normalized(); tegak = Vector((-d.z, 0, d.x))
        tabung = lambda q, a, b, k=0: [tuple(A.lerp(B, q) + tegak * (a * cos(t)) + Vector((0, b * sin(t) + k * sin(4 * t), 0))) for t in [2 * pi * i / 48 for i in range(48)]]
        _selubung([tabung(q, a, b, k) for q, a, b, k in ((0, .34, .2, 0), (.35, .42, .25, .01), (.7, .43, .25, .02), (1, .43, .24, .025))], kain); _selubung([tabung(q, a + .012, b + .012, k) for q, a, b, k in ((.9, .43, .245, .022), (1.01, .43, .24, .025))], tepi)
    tulis(nomor, 1.45, (x, -.375, z - 1.5), lis, tebal=.012); k = kayu('gantungan', '#c98d52', '#965f33', 1, 'X'); pipa([(x - .8, 0, z - .34), (x - .4, 0, z - .1), (x, 0, z + .1), (x + .4, 0, z - .1), (x + .8, 0, z - .34)], .06, k)
    pipa([(x, 0, z + .1), (x, 0, z + .42), (x + .17, 0, z + .56), (x + .05, 0, z + .78), (x - .15, 0, z + .66)], .028, mat('kait', '#c3c8d2', .2, logam=1))
def m11b_kaus():
    """Dua kaus olahraga bernomor 7 dan 10 tergantung di dinding ruang ganti."""
    _kaus(-1.95, 4.7, BIRU, '7'); _kaus(1.95, 4.7, MERAH, '10')
    p = [mat(f'papan dinding {i}', w, .6, lapis=.1, benjol=.12, frek=6) for i, w in enumerate(('#dfe9ee', '#d6e2e8', '#e6eef2'))]; [kubus((.98, .12, 9), (-11.5 + i, .62, 4.2), p[i % 3], .035) for i in range(24)]
    r = kayu('rel', '#b9804a', '#885530', .8, 'X', .45, .3); kubus((24, .16, .5), (0, .5, 5.44), r, .05); [silinder(.075, .62, (x, .42, 5.38), mat('pasak', '#c3c8d2', .22, logam=1), .02, (pi / 2 - .15, 0, 0)) for x in (-5.6, -1.95, 1.95, 5.6)]
    b = kayu('bangku', '#d9a566', '#a9743f', .8, 'X', .45, .3); [kubus((13, .5, .14), (0, y, 1.0), b, .04) for y in (-.95, -.38, .19)]; [kubus((.16, 1.5, 1.0), (x, -.35, .46), mat('kaki bangku', '#3b4350', .4, logam=.6), .03) for x in (-4.6, 0, 4.6)]
    bola_kaki(.55, (4.75, -.45, 1.62), .5); h = mat('botol', '#37a06b', .35, lapis=.5); bubut([(0, 0), (.3, 0), (.33, .05), (.33, .95), (.2, 1.12), (.2, 1.2), (0, 1.2)], h, (-4.9, -.4, 1.08)); silinder(.22, .24, (-4.9, -.4, 2.26), mat('tutup botol', '#22262f', .5), .05)
    kubus((1.3, .9, .14), (-3.75, -.42, 1.15), mat('handuk', '#fbf6ea', .95, benjol=.6, frek=60), .06, (0, 0, .15)); kubus((1.22, .86, .14), (-3.72, -.4, 1.29), mat('handuk 2', JINGGA, .95, benjol=.6, frek=60), .06, (0, 0, .08))
    kubus((60, 30, .2), (0, -6, -.1), mat('lantai', '#b9c3c9', .6, lapis=.15), 0); langit([(-1, '#b9c2cc'), (0, '#fff1de'), (1, '#e6f0ff')], .5); lampu((-6, -8, 9), 1500, 3.5, '#fff0d8', (0, 0, 3)); lampu((7, -7, 5), 320, 5, '#dbe8ff', (0, 0, 3)); kamera((-1.6, -13.2, 3.7), (0, 0, 3.12), 42); return dict(terang=.12)

# ---------- pelajaran 2: jejak kaki di pasir ----------
def _telapak(u, v):
    """Dalamnya cekungan telapak sepanjang 1 satuan; u menyamping (positif ke sisi luar kaki), v ke arah jari."""
    d = tepi = 0
    for a, b, ra, rb, k in ((0, -.36, .15, .165, 1), (.05, -.06, .098, .32, .72), (0, .2, .205, .165, 1), (-.128, .455, .068, .085, .9), (-.012, .49, .046, .058, .75), (.066, .468, .042, .052, .7), (.13, .43, .038, .048, .66), (.182, .378, .034, .044, .6)):
        q = math.sqrt(((u - a) / ra) ** 2 + ((v - b) / rb) ** 2); t = min(1, max(0, (1.12 - q) / .42)); d = max(d, k * t * t * (3 - 2 * t)); tepi = max(tepi, math.exp(-((q - 1.22) * 5) ** 2))
    return -.115 * d + .022 * tepi * (1 - d)
def m11b_jejak():
    """Sederet jejak kaki di pasir pantai, penggaris di samping yang paling dekat."""
    random.seed(4); a = -.42; J = []; arah, samping = Vector((-sin(a), cos(a))), Vector((cos(a), sin(a)))
    for i in range(8): p = Vector((-2.35, -2.5)) + arah * 1.42 * i + samping * (.3 if i % 2 else -.3); J.append((p.x, p.y, a + (.09 if i % 2 else -.09) * -1, 1 if i % 2 else -1))
    riak = lambda x, y: .035 * noise.noise(Vector((x * .55, y * .55, 1))) + .012 * noise.noise(Vector((x * 2.6, y * 2.6, 5))) + .004 * noise.noise(Vector((x * 11, y * 11, 9))) - .05 * max(0, y - 6.2) ** 1.25
    def tinggi(x, y):
        h = riak(x, y)
        for px, py, q, s in J:
            dx, dy = x - px, y - py
            if dx * dx + dy * dy < .5: h += _telapak(s * (dx * cos(q) + dy * sin(q)), -dx * sin(q) + dy * cos(q))
        return h
    m = mat('pasir', '#e9cf9c', .95, benjol=.7, frek=95, jarak=.006, ragam=.35, gelap='#d3b47c', frek2=3.2); X0, X1, Y0, Y1 = -4.2, 4.6, -4.2, 8.4
    lembar(lambda u, v: (X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * v, tinggi(X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * v)), 440, 620, m)
    for x0, x1, y0, y1 in ((-16, X0, Y0, 16), (X1, 16, Y0, 16), (X0, X1, Y1, 16), (-16, 16, -12, Y0)): lembar(lambda u, v: (x0 + (x1 - x0) * u, y0 + (y1 - y0) * v, riak(x0 + (x1 - x0) * u, y0 + (y1 - y0) * v)), 120, 120, m)
    buih = lambda x: 7.3 + .45 * sin(x * .5) + .25 * sin(x * 1.3 + 1); lembar(lambda u, v: (-16 + 32 * u, buih(-16 + 32 * u) + 20 * v, -.02 + .05 * noise.noise(Vector((u * 14, v * 22, 2))) * min(1, v * 12)), 200, 120, mat('air laut', '#4fb3c4', .08, lapis=1, alfa=.82, benjol=.3, frek=3, jarak=.05))
    b = mat('buih', '#ffffff', .6, sss=.2); [bola(random.uniform(.03, .085), (x, buih(x) + random.gauss(.12, .1), .0), b, (1.5, 1.1, .4), 10) for x in [random.uniform(-9, 9) for _ in range(900)]]
    px, py, q, s = J[1]; k = kayu('penggaris', '#f0c04a', '#d99f2c', .8, 'Y', .4, .4); c = Vector((px, py)) + samping * .62
    with Kumpul() as g:
        kubus((.26, 1.3, .035), (0, 0, 0), k, .012); t = mat('garis ukur', '#2a2f3d', .7); [kubus((.1 if i % 5 else .16, .007, .004), (-.13 + (.05 if i % 5 else .08), -.62 + 1.24 * i / 30, .019), t, 0) for i in range(31)]; [tulis(str(n), .1, (.05, -.62 + 1.24 * n / 30, .02), '#2a2f3d', (0, 0, 0)) for n in range(5, 30, 5)]
    induk(g.isi, (c.x, c.y, .06), (0, 0, a)); B = lempeng([((.42 if i % 2 == 0 else .17) * cos(pi * i / 5), (.42 if i % 2 == 0 else .17) * sin(pi * i / 5)) for i in range(10)], .16, mat('bintang laut', '#e2703c', .8, benjol=.8, frek=40), (3.0, .3, .06), (0, 0, .3), tumpul=.07)
    for x, y, r, w in ((-3.6, 1.9, .16, '#f6e3d2'), (3.7, 3.4, .14, '#f1c9b4'), (1.5, -1.7, .12, '#fbf0e2'), (-1.5, 4.9, .13, '#f1c9b4')): bola(r, (x, y, .03), mat('kerang' + w, w, .4, lapis=.5, benjol=.5, frek=22), (1.3, 1, .55), 24, (0, 0, x))
    langit([(-1, '#e8d2a8'), (0, '#fde9c8'), (.4, '#a9d2f5'), (1, '#6fb0ea')], .5); matahari((.86, .28, -.42), 4.2, '#ffe2b0', 1.2); kamera((-2.1, -8.6, 6.2), (.1, .75, 0), 45); return dict(terang=.08)

# ---------- pelajaran 3: meja kantin ----------
def _gelas(x, y, r, h, w, isi=.78, es=0, sedotan=None, alfa=.85):
    wadah(r, h, .035, kaca_jernih(), (x, y, 0), seg=64); silinder(r - .05, h * isi, (x, y, .06), cairan('isi' + w, w, alfa), .02, seg=64); random.seed(int(100 * x) + 7)
    for i in range(es): a = 2 * pi * i / es + 1; kubus((.24, .24, .24), (x + .4 * r * cos(a), y + .4 * r * sin(a), h * isi + .02 + random.uniform(-.05, .08)), mat('es batu', '#f2fafd', .08, lapis=1, alfa=.7), .04, [random.uniform(0, 1.5) for _ in range(3)])
    if sedotan: antara((x - .15, y + .05, .2), (x + r * .85, y - .05, h + .75), .045, mat('sedotan' + sedotan, sedotan, .5))
def _botol(x, y, w, h=2.7, r=.52):
    b, t = mat('botol' + w, w, .32, lapis=.6), mat('tutup hitam', '#262a33', .5); bubut([(0, 0), (r - .06, 0), (r, .06), (r, h * .74), (r * .62, h * .9), (r * .62, h * .94), (0, h * .94)], b, (x, y, 0)); silinder(r * .7, h * .13, (x, y, h * .93), t, .05); silinder(r + .008, .1, (x, y, h * .2), mat('pita botol', '#f4f6fb', .5), .01)
    pipa([(x + .2 * cos(a), y - .02, h * 1.06 + .2 * sin(a)) for a in [pi * i / 12 for i in range(13)]], .045, t)
def m11b_kantin():
    """Botol minum di meja kantin, bersama gelas air, teh, dan jus."""
    _botol(-4.1, .5, BIRU, 3.1); _botol(-2.7, -.15, HIJAU, 2.7); _gelas(-.75, -.2, .56, 1.75, '#d8eef6', .8, 0, None, .35); _gelas(1.25, .3, .58, 1.85, '#b5611c', .8, 4, '#fffdf7', .82); _gelas(3.3, -.15, .56, 1.8, '#f39a1f', .82, 0, HIJAU, .97)
    j, d = mat('kulit jeruk', '#f08a1c', .45, benjol=.35, frek=60, lapis=.3), mat('daun', '#3f8f4a', .5); bola(.5, (4.75, .55, .48), j); bola(1, (4.8, .5, 1.0), d, (.26, .12, .03), 16, (0, .3, .6)); silinder(.42, .1, (3.82, -.2, 1.76), j, .02, (pi / 2, 0, .3)); silinder(.36, .108, (3.82, -.204, 1.76), mat('isi jeruk', '#ffc04a', .4, lapis=.5), .01, (pi / 2, 0, .3))
    m = kayu('meja kantin', '#dcb07a', '#b98850', .6, 'X', .42, .3); [kubus((22, 1.15, .3), (0, -2.6 + 1.18 * i, -.15), m, .04) for i in range(5)]; u = [mat(f'ubin {i}', w, .25, lapis=.6) for i, w in enumerate(('#dff0ec', '#d2e8e3', '#eaf6f3'))]; random.seed(2); [kubus((1.14, .1, 1.14), (-11 + 1.18 * i, 6.2, -1 + 1.18 * k), random.choice(u), .03) for i in range(20) for k in range(8)]
    kubus((4.6, .12, 1.6), (.9, 6.05, 3.7), mat('papan menu', '#2f4a43', .8), .05); [kubus((w, .02, .09), (x, 5.97, z), mat('kapur', '#f4f6f2', .9), 0) for x, z, w in ((-.3, 4.1, 1.3), (-.3, 3.7, 1.0), (-.3, 3.3, 1.5), (2.0, 4.1, .7), (2.0, 3.7, .7), (2.0, 3.3, .7))]
    _dalam(); lampu((-6, -6, 9), 1300, 3, '#fff0d8', (0, 0, .8)); lampu((7, -5, 6), 300, 5, '#dbe8ff', (0, 0, 1)); lampu((0, 5, 7), 500, 4, '#ffffff', (0, 0, 1)); kamera((-1.2, -11.4, 3.8), (.2, 0, 1.55), 38, 5.6, (0, -.2, 1)); return dict(terang=.1)

# ---------- pelajaran 4: es krim dua rasa ----------
def _es_krim(x, y, w, w2, atas):
    """Tiga sendok es krim di mangkuk berkaki."""
    g = mat('mangkuk', '#f7fafc', .12, lapis=1); bubut([(0, 0), (.85, 0), (.9, .05), (.5, .14), (.16, .3), (.14, .55), (.4, .72), (1.05, 1.05), (1.38, 1.62), (1.44, 1.66), (1.38, 1.7), (1.28, 1.62), (.95, 1.12), (0, .92)], g, (x, y, 0), sudut=60); m = mat('es krim' + w, w, .62, benjol=.9, frek=9, jarak=.05, sss=.15, ragam=.25, gelap=w2)
    for dx, dy, z, r, f in ((-.5, -.12, 1.72, .72, 1), (.52, -.1, 1.72, .72, 2), (.02, .1, 2.5, .74, 3)): bola(r, (x + dx, y + dy, z), m, (1, 1, .95), 64, (f, f * .7, f), .07, 3.4); bola(r * .94, (x + dx, y + dy, z - .3), m, (1.04, 1.02, .3), 48, (0, 0, f), .12, 5)
    if atas == 'ceri': bola(.24, (x + .02, y + .02, 3.38), mat('ceri', '#c4202c', .15, lapis=1), (1, 1, .95), 28); pipa([(x + .02, y + .02, 3.58), (x + .1, y, 3.85), (x + .32, y, 4.05)], .022, mat('tangkai', '#5e7a35', .6))
    else: random.seed(3); [kubus((.17, .07, .05), (x + .02 + .6 * sin(p) * cos(q), y + .1 + .6 * sin(p) * sin(q), 2.5 + .72 * cos(p)), mat('meses', '#f3d9a4', .5), .02, (random.uniform(0, 3), random.uniform(-.5, .5), random.uniform(0, 3))) for p, q in [(random.uniform(0, .95), random.uniform(0, 6.28)) for _ in range(26)]]
    k = kayu('wafer', '#dfa55a', '#b87c34', 2.4, 'Z', .7, 0); antara((x + .62, y + .45, 1.7), (x + 1.15, y + .75, 3.75), .16, k, seg=20)
def m11b_eskrim():
    """Dua mangkuk es krim di meja kedai: cokelat di kiri, vanila di kanan."""
    _es_krim(-2.35, 0, '#6b3f28', '#4a2817', 'meses'); _es_krim(2.35, 0, '#fbeac0', '#efd49a', 'ceri'); s = mat('sendok', '#d7dce4', .15, logam=1)
    for x in (-.15, 4.3): bola(1, (x, -1.75, .1), s, (.3, .42, .07), 32, (.1, 0, -.35)); antara((x + .14, -1.4, .1), (x + .85, .55, .12), .055, s)
    kubus((40, 14, .3), (0, 1.5, -.15), mat('meja kedai', '#bfe3dc', .35, lapis=.5), .05); layar('#f7cfc7', dalam=8, z=-.3); [silinder(.7, .3, (x, 7.6, 4.2), pijar('lampu hias', '#fff0c4', 1.6), .1, (pi / 2, 0, 0)) for x in (-9, -4.5, 0, 4.5, 9)]
    langit([(-1, '#e9c9c4'), (0, '#fff1de'), (1, '#f1f4ff')], .6); lampu((-7, -6, 9), 1200, 3, '#fff0d8', (0, 0, 1.6)); lampu((8, -5, 6), 330, 5, '#dbe8ff', (0, 0, 1.6)); kamera((-.9, -12.2, 4.6), (.1, 0, 1.78), 42); return dict(terang=.1)

# ---------- pelajaran 5: enam lilin ----------
def m11b_lilin():
    """Enam lilin yang semula sama panjang, dipadamkan setelah 10, 20, 30, 40, 60, dan 80 menit. 4 cm = 1 satuan."""
    random.seed(6); m, k, s = mat('lilin putih', '#f8ecd0', .42, sss=.5, lapis=.25), mat('kuningan', '#c9983f', .28, logam=1), mat('sumbu', '#23201f', .9)
    for i, cm in enumerate((18, 17, 16, 14, 11, 8)):
        x, h, r = -4.75 + 1.9 * i, cm / 4, .43; bubut([(0, 0), (.8, 0), (.88, .05), (.9, .16), (.84, .17), (.78, .08), (0, .08)], k, (x, 0, 0)); bubut([(0, .08), (r, .08), (r, h - .04), (r - .03, h + .02), (r - .1, h + .01), (r * .45, h - .1), (0, h - .12)], m, (x, 0, 0), sudut=70)
        pipa([(x, 0, h - .13), (x + .01, 0, h + .1), (x + .07, 0, h + .24)], .03, s); bola(1, (x, 0, .1), m, (.62, .62, .07), 32, goyang=.2, frek=3)
        for _ in range(2 + i // 2): a, L = random.uniform(-2.7, -.4), random.uniform(.25, .6) * min(h, 2.6); X, Y = x + (r + .005) * cos(a), (r + .005) * sin(a); antara((X, Y, h - .06), (X, Y, h - L), .055, m, .06, 16); bola(.078, (X, Y, h - L), m, (1, 1, 1.35), 16)
    kubus((12.4, 2.8, .16), (0, .1, -.08), kayu('nampan', '#8a5a34', '#5d3a20', .7, 'X', .4, .4), .06)
    with Kumpul() as g: kubus((1.7, 1.1, .4), (0, 0, .2), mat('kotak korek', '#2f62d9', .6), .03); kubus((1.72, .9, .32), (.24, 0, .2), mat('laci korek', '#efe6d2', .8), .02); [(antara((.9 + .06 * j, -.75 + .13 * j, .05), (-.25 + .1 * j, -.95 + .1 * j, .05), .028, mat('batang korek', '#ead3a4', .8)), bola(.055, (.92 + .06 * j, -.75 + .13 * j, .05), mat('kepala korek', '#c8372d', .6), seg=14)) for j in range(2)]
    induk(g.isi, (3.3, -2.75, 0), (0, 0, .25)); kubus((40, 20, .3), (0, 4, -.31), kayu('meja', '#cfa877', '#a47a4b', .5, 'X', .45, .25), .05); layar('#8fa6b8', dalam=7, z=-.3)
    langit([(-1, '#8f8578'), (0, '#f6e4cb'), (1, '#dfe8f7')], .5); lampu((-7, -6, 9), 1150, 2.6, '#ffe9c8', (0, 0, 1.8)); lampu((8, -5, 6), 260, 5, '#cfe0ff', (0, 0, 1.8)); kamera((-1.7, -13.9, 4.9), (.1, 0, 1.78), 38); return dict(terang=.1)

# ---------- pelajaran 6: sarang bangau di cerobong ----------
def _bangau_putih():
    """Bangau putih Eropa: bulu terbangnya hitam, paruh dan kakinya jingga kemerahan. Tingginya kira-kira 4,7 satuan."""
    m = _unggas('#f7f7f3', None, ((-.8, 0, 2.6), (.4, 0, 2.8), .52, .46), ((.75, 0, 4.35), (.95, 0, 4.4), .2, .18), .03); pipa([(.5, 0, 2.9), (1.15, 0, 3.2), (.55, 0, 3.7), (.75, 0, 4.3)], .15, m, ujung=lambda q: 1.25 - .4 * q); _paruh((1.08, 0, 4.4), (2.1, 0, 4.12), .1, '#de4f27')
    for s in (-1, 1): _sayap((-.35, s * .45, 2.78), (.95, .1, .38), '#f1f2ee', (0, .12, 0)); _sayap((-1.02, s * .4, 2.55), (.72, .1, .22), '#1f232b', (0, .16, 0)); _mata((.98, s * .16, 4.47), .045); _kaki_burung(-.1, s * .18, 2.2, '#de5a32', .055, .34)
def m11b_sarang():
    """Bangau putih berdiri di sarangnya di atas cerobong rumah."""
    random.seed(8); g = lambda u, v: (-11 + 22 * u, .9 - 7.5 * v, .55 - 4.6 * v + .13 * abs(sin(pi * (-11 + 22 * u) / .62)) ** .7 + .17 * (v * 12 % 1)); lembar(g, 720, 300, mat('genting', '#c9603c', .75, benjol=.3, frek=14, ragam=.45, gelap='#9c4328', frek2=1.6), sudut=35); pipa([(-11, .95, .72), (11, .95, .72)], .24, mat('bubungan', '#b5532f', .75, ragam=.3), jenis='POLY')
    b = [mat(f'bata {i}', w, .85, benjol=.4, frek=12) for i, w in enumerate(('#b86a4a', '#a85a3d', '#c67a58', '#b36046'))]; X, Y, L, D = 1.1, -.35, 2.0, 1.5; kubus((L - .06, D - .06, 4.2), (X, Y, .3), mat('adukan', '#d8cdbd', .95), .01)
    def baris(a, b, geser):   # potongan bata yang menutup a sampai b
        T = [a] + [t for t in [a + geser + .4 * i for i in range(9)] if a + .08 < t < b - .08] + [b]; return [((p + q) / 2, q - p - .025) for p, q in zip(T, T[1:])]
    for k in range(12):
        z = -.65 + .235 * k; ganjil = k % 2
        for sisi in (-1, 1): [kubus((l, .12, .21), (x, Y + sisi * (D / 2 - .02), z), random.choice(b), .02) for x, l in baris(X - L / 2, X + L / 2, .2 if ganjil else .4)]; [kubus((.12, l, .21), (X + sisi * (L / 2 - .02), y, z), random.choice(b), .02) for y, l in baris(Y - D / 2, Y + D / 2, .4 if ganjil else .2)]
    kubus((L + .4, D + .4, .2), (X, Y, 2.28), mat('kepala cerobong', '#cfc4b2', .85, benjol=.3, frek=9), .05); r = [mat(f'ranting {i}', w, .9) for i, w in enumerate(('#8a6a48', '#6f5238', '#a58560', '#5c4430'))]
    for i in range(330):
        a, q, z = random.uniform(0, 2 * pi), random.uniform(.55, 1.28), random.uniform(0, .62); q = q if z > .15 else q * .9; p = Vector((X + q * cos(a) * 1.05, Y + q * sin(a) * .95, 2.42 + z)); d = Vector((-sin(a) + random.gauss(0, .35), cos(a) + random.gauss(0, .35), random.gauss(0, .16))).normalized() * random.uniform(.35, .72); antara(p - d, p + d, random.uniform(.018, .038), random.choice(r), seg=6, tumpul=0)
    bola(1, (X, Y, 2.72), r[0], (1.0, .9, .3), 24)
    with Kumpul() as k: _bangau_putih()
    induk(k.isi, (X - .1, Y, 2.92), (0, 0, pi - .35), .82)
    with Kumpul() as k:   # bangau lain terbang di kejauhan
        m = mat('unggas #f7f7f3', '#f7f7f3', .7); bola(1, (0, 0, 0), m, (.8, .22, .2), 24); antara((.6, 0, .03), (1.5, 0, .08), .07, m, .05); _paruh((1.5, 0, .08), (1.95, 0, .05), .05, '#de4f27'); antara((-.7, 0, 0), (-1.7, 0, -.04), .035, mat('kaki #de5a32', '#de5a32', .5))
        for s in (-1, 1): lempeng([(.35, 0), (.3, s * 1.2), (.1, s * 2.0), (-.45, s * 1.15), (-.4, 0)][::s], .04, m, (0, 0, .1), (s * .28, 0, 0), tumpul=.015); lempeng([(-.02, s * 1.0), (.1, s * 2.0), (-.12, s * 2.25), (-.62, s * 1.2), (-.45, s * .5)][::s], .045, mat('bulu terbang', '#1f232b', .7), (0, 0, .1), (s * .28, 0, 0), tumpul=.015)
    induk(k.isi, (17, 22, 11.4), (.25, -.1, .35), 1.15); [pohon(x, y, z, s) for x, y, z, s in ((-9, 12, -4.2, 2.3), (9.5, 14, -4.6, 2.6), (15, 18, -4, 2.8), (-16, 18, -4, 2.6), (-3.5, 20, -4.8, 2.4))]; _padang(z=-4.6); m = mat('awan', '#ffffff', 1, pijar=.35)
    for x, y, z, s in ((8.5, 40, 13, 1.5), (-15, 46, 16, 1.9)): [bola(s * r, (x + s * dx, y, z + s * dz), m, (1.25, .8, .8), 28, goyang=.12) for dx, dz, r in ((-1.6, 0, 1), (0, .45, 1.5), (1.7, .1, 1.15), (3, -.1, .75))]
    langit([(-1, '#a9c0a0'), (0, '#e4f1fb'), (.22, '#a5d2f7'), (1, '#4f98e0')], .8); matahari((.62, .62, -.6), 3.3, '#ffe9c4', 2); kamera((-4.6, -14.6, 3.3), (.35, 0, 3.75), 38); return dict(terang=.1)

# ---------- pelajaran 7: kecambah dan lampu ----------
def m11b_kecambah():
    """Lima pot pada jarak 1 sampai 5 desimeter dari lampu; tinggi kecambahnya 2, 4, 3, 6, dan 5 cm."""
    random.seed(5); t = mat('gerabah', '#c4693f', .8, benjol=.2, frek=14, ragam=.25); tanah = mat('tanah pot', '#4a3222', .95, benjol=1, frek=22, jarak=.05)
    for i, cm in enumerate((2, 4, 3, 6, 5)):
        x, h = -2.9 + 1.95 * i, cm * .36; bubut([(0, 0), (.5, 0), (.63, .86), (.72, .87), (.73, 1.1), (.62, 1.1), (.58, .95), (0, .93)], t, (x, 0, 0), sudut=50); bola(1, (x, 0, .94), tanah, (.6, .6, .07), 32, goyang=.15, frek=4); q = i / 4; b, d = mat(f'batang {i}', campur('#8dbf5a', '#e4eeb4', q), .55, sss=.25), mat(f'keping {i}', campur('#4f9a45', '#c8dc6c', q), .5, sss=.2)
        for k in range(7):
            a = 2 * pi * k / 6; r = .33 if k else 0; X, Y, H = x + r * cos(a), r * sin(a), h * random.uniform(.93, 1.03); c = .10 + .11 * H; U = (X - c * H * .75, Y, .95 + H)
            pipa([(X, Y, .92), (X + .02, Y, .95 + H * .4), (X - c * H * .3, Y, .95 + H * .8), U], .034, b); [bola(1, (U[0] + s * .10, U[1] + s * .03, U[2] + .035), d, (.15, .095, .028), 16, (0, -s * .35 - .2, s * .3)) for s in (-1, 1)]
    m, k = mat('lampu meja', '#e8563a', .3, lapis=.8), mat('batang lampu', '#c9ced8', .2, logam=1); silinder(.82, .16, (-6.1, .1, 0), m, .06); antara((-6.1, .1, .1), (-6.55, .1, 2.0), .07, k); antara((-6.55, .1, 2.0), (-5.75, .1, 3.35), .07, k); bola(.13, (-6.55, .1, 2.0), m, seg=20); bola(.13, (-5.75, .1, 3.35), m, seg=20)
    p, a = Vector((-5.62, .1, 3.3)), Vector((.72, 0, -.7)).normalized(); o = bubut([(0, -.1), (.24, -.1), (.34, .05), (.72, .72), (.75, .74), (.69, .72), (.3, .1), (0, .02)], m, tuple(p), sudut=50); o.rotation_euler = a.to_track_quat('Z', 'Y').to_euler(); bola(.24, tuple(p + a * .42), pijar('bohlam', '#fff0c2', 14), seg=24)
    l = lampu(tuple(p + a * .78), 330, .5, '#ffe3a8', tuple(p + a * 6 + Vector((3.2, 0, .9)))); l.data.spread = rad(125); r = kayu('mistar kayu', '#f0d08c', '#d6a95a', .7, 'X', .5, .3); kubus((10.6, .5, .07), (.35, -1.55, .035), r, .02)
    [kubus((.03, .22, .01), (-4.85 + 1.95 * j, -1.66, .075), mat('tinta', '#2a2f3d', .7), 0) for j in range(6)]; [tulis(str(j), .27, (-4.85 + 1.95 * j + .16, -1.5, .076), '#2a2f3d', (0, 0, 0)) for j in range(1, 6)]
    kubus((40, 16, .3), (0, 2, -.15), kayu('meja', '#b98a5a', '#8d6238', .5, 'X', .45, .25), .05); layar('#43566f', dalam=6.5, z=-.3); langit([(-1, '#6b7788'), (0, '#a5b4cc'), (1, '#c9d6ec')], .55); lampu((6, -8, 9), 760, 5, '#e6edff', (0, 0, 1)); kamera((-.9, -13.6, 4.8), (-.55, 0, 1.62), 36); return dict(terang=.18)

# ---------- pelajaran 8: pita ukur dua satuan ----------
def m11b_pita():
    """Pita ukur di meja kayu: tepi depannya sentimeter, tepi belakangnya inci (1 inci = 2,54 cm)."""
    C, x0 = .72, -6.9; P = [(x, .03) for x in [-7.4 + .4 * i for i in range(28)]]; R = [(1.22 - .04 * a) for a in [i * .16 for i in range(100)]]; P += [(3.55 + r * sin(a), .03 + 1.22 - r * cos(a)) for r, a in zip(R, [i * .16 for i in range(100)])]
    m = mat('pita', '#f7d23c', .55, lapis=.25); lembar(lambda u, v: (P[round(u * (len(P) - 1))][0], -.75 + 1.5 * v, P[round(u * (len(P) - 1))][1]), len(P) - 1, 1, m, tebal=.035); V, F = [], []
    def garis(x, y0, y1, w):
        i = len(V); V.extend([(x - w, y0, .052), (x + w, y0, .052), (x + w, y1, .052), (x - w, y1, .052)]); F.append((i, i + 1, i + 2, i + 3))
    for k in range(0, 146): x = x0 + C * k / 10; x < 3.4 and garis(x, -.74, -.74 + (.4 if k % 10 == 0 else .28 if k % 5 == 0 else .17), .016 if k % 10 == 0 else .009)
    t = mat('tinta pita', '#23262f', .7); jala('sentimeter', V, F, t, halus=False); V, F = [], []
    for k in range(0, 46): x = x0 + C * 2.54 * k / 8; x < 3.4 and garis(x, .74, .74 - (.44 if k % 8 == 0 else .3 if k % 4 == 0 else .17), .018 if k % 8 == 0 else .010)
    jala('inci', V, F, mat('tinta merah', '#c5301f', .7), halus=False); [tulis(str(n), .34, (x0 + C * n - .06, -.2, .053), '#23262f', (0, 0, 0), rata='RIGHT') for n in range(1, 15)]; [tulis(str(n), .42, (x0 + C * 2.54 * n - .07, .17, .053), '#c5301f', (0, 0, 0), rata='RIGHT') for n in range(1, 6)]
    kubus((.42, 1.54, .07), (-7.5, 0, .04), mat('ujung logam', '#cfd5de', .2, logam=1), .02); _pensil((-4.6, -2.5, .12), (-1.6, -2.95, .12), '#2f62d9'); k = kayu('meja', '#c58f58', '#94643a', .42, 'X', .42, .35); [kubus((30, 2.35, .4), (0, -5.0 + 2.4 * i, -.2), k, .05) for i in range(7)]; _dalam(); lampu((-7, -5, 9), 1150, 3, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((-3.4, -9.6, 7.6), (-1.35, -.1, .2), 35); return dict(terang=.1)

# ---------- pelajaran 9: papan gabus, lalu cerita Galton ----------
def m11b_papan():
    """Papan gabus dengan lima pin (data pemain basket) dan seutas benang lurus yang belum tentu paling pas."""
    X, Z = lambda x: -3.9 + 1.3 * x, lambda y: .62 + .66 * y; k = kayu('bingkai', '#b9804a', '#885530', .8, 'X', .45, .35); kv = kayu('bingkai tegak', '#b9804a', '#885530', .8, 'Z', .45, .35); kubus((10.6, .2, 6.9), (0, .15, 3.2), mat('gabus', '#d3a066', .95, benjol=.6, frek=34, ragam=.7, gelap='#a87540', frek2=16), .02)
    [kubus((11.1, .42, .34), (0, .08, z), k, .05) for z in (-.2, 6.6)]; [kubus((.34, .42, 6.46), (x, .08, 3.2), kv, .05) for x in (-5.38, 5.38)]; kubus((8.7, .02, 5.9), (0, .035, 3.2), mat('kertas milimeter', '#fffdf5', .9), 0); g, t = mat('garis kisi', '#bfd3ee', .9), mat('sumbu', '#24407c', .8)
    [kubus((.02, .01, 5.28), (X(x), .02, Z(4)), g, 0) for x in range(1, 7)]; [kubus((7.8, .01, .02), (0, .02, Z(y)), g, 0) for y in range(1, 9)]; kubus((7.8, .012, .05), (0, .018, Z(0)), t, 0); kubus((.05, .012, 5.28), (X(0), .018, Z(4)), t, 0)
    def pin(x, z, w, r=.2): d = Vector((.22, -.8, .42)).normalized(); p = Vector((x, .02, z)); antara(p, p + d * .55, .028, mat('jarum', '#dfe4ec', .15, logam=1), seg=12); bola(r, p + d * .62, mat('pin' + w, w, .2, lapis=1), seg=36)
    [pin(X(x), Z(y), BIRU) for x, y in BASKET]; A, B = (X(.25), Z(3.0)), (X(5.8), Z(7.2)); n = mat('benang', '#d9342b', .7); [(antara((x, .02, z), (x, -.22, z), .03, mat('jarum', '#dfe4ec', .15, logam=1), seg=12), bola(1, (x, -.2, z), mat('kuningan', '#d79a2b', .25, logam=1), (.2, .08, .2), 40)) for x, z in (A, B)]; antara((A[0], -.07, A[1]), (B[0], -.07, B[1]), .03, n)
    for q in (A, B): [pipa([(q[0] + .02 + .06 * cos(a), -.06 - .035 * j, q[1] + .03 + .06 * sin(a)) for a in [2 * pi * i / 16 for i in range(16)]], .026, n, siklik=True) for j in range(3)]
    pipa([(A[0], -.08, A[1]), (A[0] - .1, -.1, A[1] - .5), (A[0] - .22, -.06, A[1] - 1.0), (A[0] - .1, -.04, A[1] - 1.45)], .026, n); layar('#d9e3ee', dalam=1.6, lengkung=1, z=-1.6); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -8, 9), 1200, 2.4, '#fff0d8', (0, 0, 3)); lampu((8, -7, 4), 260, 5, '#dbe8ff', (0, 0, 3)); kamera((-2.0, -14.6, 4.2), (0, 0, 3.2), 34); return dict(terang=.08)
def _meja_tua(): kubus((40, 24, .4), (0, 3, -.2), kayu('meja tua', '#7a4a2a', '#4a2a17', .45, 'X', .35, .5), .05); langit([(-1, '#6b5a48'), (0, '#f0dcc0'), (1, '#c9d3e2')], .42); lampu((-6, -4, 9), 1050, 2.4, '#ffdfae', (0, 0, 0)); lampu((8, -3, 6), 220, 5, '#cfdcf5', (0, 1, 0))
def m11b_ercis():
    """Tujuh kelompok biji ercis, dari yang paling kecil sampai yang paling besar."""
    random.seed(9); w = [mat(f'ercis {i}', c, .5, lapis=.25, benjol=.35, frek=10, jarak=.02, sss=.1) for i, c in enumerate(('#c9b264', '#b9a856', '#d6c27a', '#a9a552'))]; piring = mat('cawan', '#f3efe6', .3, lapis=.7)
    for i in range(7):
        x, y = -4.05 + 1.35 * i, .55 * cos(i * pi) * .55 + .1; r = .072 + .0195 * i; bubut([(0, 0), (.42, 0), (.56, .12), (.61, .2), (.57, .21), (.5, .13), (.38, .06), (0, .06)], piring, (x, y, 0)); n = [26, 21, 17, 14, 12, 10, 9][i]; isi = []
        for _ in range(4000):
            if len(isi) == n: break
            a, q = random.uniform(0, 2 * pi), .46 * random.random() ** .5; p = Vector((q * cos(a), q * sin(a), .07 + r + .10 * (q / .46) ** 3))
            if all((p - o).length > 1.86 * r for o in isi): isi.append(p)
            elif len(isi) > n * .55:
                p.z += 1.5 * r; p.x *= .5; p.y *= .5
                if all((p - o).length > 1.8 * r for o in isi): isi.append(p)
        [bola(r, (x + p.x, y + p.y, p.z), random.choice(w), (1, 1, .95), 20, [random.uniform(0, 3) for _ in range(3)], .05) for p in isi]; kubus((.62, .34, .02), (x, y - 1.0, .012), mat('kartu kecil', '#f1e4c6', .9), .005, (0, 0, random.uniform(-.12, .12)))
    h, d = mat('polong', '#6f9a45', .55, lapis=.2, benjol=.2, frek=16), mat('polong dalam', '#a9c878', .6)
    with Kumpul() as g: bola(1, (0, 0, .16), h, (1.35, .3, .16), 40); bola(1, (0, -.03, .2), d, (1.18, .2, .15), 32); [bola(.155, (-.78 + .31 * j, -.05, .33), mat('ercis hijau', '#8fbf4e', .4, lapis=.4), seg=24) for j in range(6)]; pipa([(1.3, 0, .16), (1.55, .05, .22), (1.75, .16, .2)], .045, h)
    induk(g.isi, (-1.9, 2.35, 0), (0, 0, .22)); kubus((2.9, 2.0, .03), (2.6, 2.6, .015), mat('kertas tua', '#f1e4c4', .95, ragam=.3, gelap='#e0cc9e', frek=2), .005, (0, 0, -.12)); [kubus((2.3, .02, .004), (2.6 - .024 * j, 3.2 - .27 * j, .034), mat('garis tua', '#b79f74', .9), 0, (0, 0, -.12)) for j in range(5)]
    antara((3.0, 1.9, .1), (5.0, 3.5, .5), .045, mat('gagang pena', '#2b1a12', .3, lapis=.7), .06); antara((2.8, 1.74, .06), (3.0, 1.9, .1), .012, mat('mata pena', '#c9983f', .2, logam=1), .05); _meja_tua(); kamera((-.5, -9.0, 7.6), (0, .95, 0), 43); return dict(terang=.18)
def m11b_tiang():
    """Tiang kayu pengukur tinggi badan dengan lengan geser."""
    k, kx = kayu('tiang', '#b07a45', '#7d5028', .8, 'Z', .4, .5), kayu('alas tiang', '#8a5a34', '#5d3a20', .8, 'X', .4, .5); q = mat('kuningan', '#d1a045', .25, logam=1); t = mat('tanda', '#2b1c12', .8); kubus((2.4, 1.7, .22), (0, -.2, .11), kx, .06); kubus((.62, .3, 6.6), (0, .35, 3.4), k, .04); kubus((.8, .46, .2), (0, .35, 6.75), kx, .06); bola(.18, (0, .35, 7.0), q, seg=28)
    for i in range(56): j = i % 10 == 0; kubus((.42 if j else .3 if i % 5 == 0 else .18, .012, .035 if j else .02), (-.3 + (.21 if j else .15 if i % 5 == 0 else .09), .195, .9 + .1 * i), t, 0)
    kubus((.86, .5, .3), (0, .32, 5.3), q, .05); kubus((.5, 1.7, .12), (0, -.75, 5.2), kx, .04); silinder(.09, .3, (.5, .32, 5.3), q, .02, (0, pi / 2, 0)); b = mat('sepatu kulit', '#3a2116', .35, lapis=.6)
    for s in (-1, 1): bola(1, (2.5 + s * .34, -.85, .2), b, (.24, .52, .2), 32); antara((2.5 + s * .34, -.5, .2), (2.5 + s * .34, -.44, .95), .23, b, .27); pipa([(2.5 + s * .34 + .27 * cos(a), -.44 + .27 * sin(a), .95) for a in [2 * pi * i / 20 for i in range(20)]], .035, b, siklik=True)
    h = mat('topi tinggi', '#1d1f27', .5, benjol=.15, frek=50); bubut([(0, 0), (1.0, 0), (1.08, .05), (1.0, .1), (.62, .12), (.6, .2), (.66, 1.15), (.62, 1.22), (0, 1.22)], h, (-2.65, -.4, 1.22), sudut=60); bubut([(.612, .14), (.625, .14), (.64, .36), (.625, .36)], mat('pita topi', '#7a2a2a', .5), (-2.65, -.4, 1.22)); kubus((1.9, 1.3, .16), (-2.65, -.3, 1.12), kx, .05); [antara((-2.65 + x, -.3 + y, 0), (-2.65 + x * .92, -.3 + y * .92, 1.1), .07, kx) for x in (-.75, .75) for y in (-.45, .45)]
    p = mat('panel', '#4f6b5a', .55, lapis=.2); kubus((30, .2, 2.6), (0, .95, 1.3), p, .02); [kubus((1.7, .08, 1.7), (-8.4 + 2.1 * i, .82, 1.35), mat('panel dalam', '#5d7c69', .55, lapis=.2), .05) for i in range(9)]; kubus((30, .34, .16), (0, .86, 2.66), p, .04); kubus((30, .2, 9), (0, 1.0, 6), mat('dinding tua', '#e9dcc0', .95), 0); kubus((40, 20, .2), (0, -7, -.1), kayu('lantai', '#a47546', '#74502c', .5, 'X', .4, .4), 0)
    langit([(-1, '#8b7a63'), (0, '#f6e4cb'), (1, '#dbe4f2')], .5); lampu((-6, -8, 9), 1350, 2.6, '#ffe2b4', (0, 0, 3)); lampu((7, -7, 4), 260, 5, '#d5e2fb', (0, 0, 3)); kamera((-1.5, -14.6, 4.2), (-.1, 0, 3.55), 46); return dict(terang=.1)
def m11b_jangka():
    """Jangka pengukur kuningan di atas buku catatan berisi kolom angka (angkanya rekaan)."""
    random.seed(12); kertas, tinta = mat('kertas', '#f8eed6', .9, ragam=.3, gelap='#ecdcb6', frek=2), '#3a2a1c'
    with Kumpul() as g:
        kubus((8.6, 5.9, .16), (0, 0, .08), mat('sampul kulit', '#6b3a22', .5, lapis=.3), .06)
        for s in (-1, 1): lembar(lambda u, v, s=s: (s * 4.1 * u, (v - .5) * 5.6, .18 + .17 * sin(pi * min(1, u * 1.15)) * (1 - u * .55)), 40, 2, kertas); tanpa_bayang(*[tulis(f'{random.uniform(60, 74):.1f}'.replace('.', ','), .33, (s * (1.0 + 1.0 * j), 2.0 - .5 * i, .385 - .035 * abs(1 - j)), tinta, (0, 0, 0)) for i in range(9) for j in range(3)])
        [kubus((.018, 4.7, .004), (s * (1.5 + j), .05, .372), mat('garis kolom', '#b0693f', .9), 0) for s in (-1, 1) for j in range(2)]
    induk(g.isi, (0, .1, 0), (0, 0, .07)); q = mat('kuningan', '#d6a546', .24, logam=1)
    def lengan(s):
        P = [Vector(p) for p in ((0, 2.2), (.75, 1.9), (1.5, .95), (1.62, -.3), (1.2, -1.45), (.42, -2.25))]; K = lambda i: P[max(0, min(5, i))]; T = []
        for i in range(5):
            for j in range(14): t = j / 14; a, b, c, d = K(i - 1), K(i), K(i + 1), K(i + 2); T.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        T.append(P[5]); n = len(T); L, R = [], []
        for i, p in enumerate(T): d = (T[min(n - 1, i + 1)] - T[max(0, i - 1)]).normalized(); w = .25 - .19 * (i / (n - 1)) ** 1.3; L.append((s * (p.x - d.y * w), p.y + d.x * w)); R.append((s * (p.x + d.y * w), p.y - d.x * w))
        return lempeng((L + R[::-1])[::s], .12, q, (0, 0, .13 * (s > 0)), tumpul=.035)
    with Kumpul() as g: lengan(1); lengan(-1); silinder(.36, .34, (0, 2.2, -.08), q, .05); silinder(.15, .1, (0, 2.2, .24), mat('baut', '#8f6a24', .3, logam=1), .02); kubus((.24, .05, .02), (0, 2.2, .345), mat('alur', '#4a3410', .6), 0)
    induk(g.isi, (.35, -.15, .52), (0, .02, -.5)); wadah(.6, .75, .12, mat('botol tinta', '#20344f', .12, lapis=1), (5.4, 2.4, 0), bulat=.15); silinder(.46, .03, (5.4, 2.4, .6), mat('tinta hitam', '#0f1420', .05, lapis=1), 0); _meja_tua(); kamera((-.8, -8.8, 8.0), (.15, .05, 0), 42); return dict(terang=.12)

# ---------- pelajaran 10: papan dengan tongkat residual ----------
def m11b_tongkat():
    """Diagram pencar dari kayu: bola data, batang garis best-fit 1,4 + 1,2x, dan tongkat dari bola ke batangnya."""
    X, Z = lambda x: -4.5 + 1.5 * x, lambda y: .6 + .68 * y; f = lambda x: 1.4 + 1.2 * x; kubus((11.0, .3, 7.1), (0, .4, 3.5), kayu('papan data', '#ecd2a4', '#d4b27c', .55, 'X', .5, .2), .08); s = kayu('sumbu kayu', '#6b4527', '#46290f', .8, 'X', .45, .3); kubus((9.9, .2, .2), (.15, .2, Z(0)), s, .05); kubus((.2, .2, 6.2), (X(0), .19, Z(0) + 3.2), kayu('sumbu tegak', '#6b4527', '#46290f', .8, 'Z', .45, .3), .05)
    [kubus((.06, .12, .26), (X(x), .2, Z(0) - .2), s, .01) for x in range(1, 7)]; [kubus((.26, .12, .06), (X(0) - .2, .2, Z(y)), s, .01) for y in range(2, 9, 2)]; y0 = -.25; antara((X(.1), y0, Z(f(.1))), (X(6), y0, Z(f(6))), .1, mat('batang hijau', '#2f9d6a', .35, lapis=.7)); [antara((X(x), y0 + .1, Z(f(x))), (X(x), .3, Z(f(x))), .05, s) for x in (.3, 5.8)]
    for x, y in BASKET: antara((X(x), y0, Z(f(x))), (X(x), y0, Z(y)), .062, mat('tongkat jingga', '#f0912a', .4, lapis=.6)); bola(.235, (X(x), y0, Z(y)), mat('bola biru', BIRU, .18, lapis=1), seg=40)
    kubus((12.4, 2.4, .26), (0, -.1, -.13), kayu('alas papan', '#a8703f', '#6b4123', .6, 'X', .45, .3), .07); kubus((40, 20, .3), (0, 3, -.42), mat('meja', '#cfdbe6', .6, lapis=.15), .05); layar('#dbe5ef', dalam=7, z=-.5); langit([(-1, '#c9cfdd'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -8, 9), 1250, 2.2, '#fff0d8', (0, 0, 2.8)); lampu((8, -7, 4), 260, 5, '#dbe8ff', (0, 0, 2.8)); kamera((-3.9, -14.4, 4.6), (0, 0, 3.42), 34); return dict(terang=.08)

# ---------- pelajaran 11: seratus kelereng ----------
def m11b_kelereng():
    """Baki berisi 10 x 10 kelereng: empat baris terdepan biru, sisanya abu-abu."""
    random.seed(3); k = kayu('baki', '#b9804a', '#885530', .7, 'X', .45, .35); kubus((10.1, 10.1, .3), (0, 0, -.12), kayu('dasar baki', '#dcb07a', '#bd8c55', .6, 'X', .5, .25), .04); [kubus(u, p, k, .08) for u, p in (((10.9, .42, .95), (0, -5.2, .18)), ((10.9, .42, .95), (0, 5.2, .18)), ((.42, 9.97, .95), (-5.2, 0, .18)), ((.42, 9.97, .95), (5.2, 0, .18)))]
    b = [mat(f'kelereng biru {i}', w, .06, lapis=1, ragam=.7, gelap=g, frek=3) for i, (w, g) in enumerate((('#2f62d9', '#173a94'), ('#3f77ea', '#1c449f'), ('#2757c7', '#5d8ff5')))]; a = [mat(f'kelereng abu {i}', w, .06, lapis=1, ragam=.6, gelap=g, frek=3) for i, (w, g) in enumerate((('#a3abb9', '#6f7889'), ('#8f98a8', '#b9c0cc'), ('#b1b8c5', '#7b8495')))]
    for r in range(10): [bola(.43, (-4.41 + .98 * c + random.uniform(-.02, .02), -4.41 + .98 * r + random.uniform(-.02, .02), .45), random.choice(b if r < 4 else a), seg=40, rot=[random.uniform(0, 6) for _ in range(3)]) for c in range(10)]
    _meja_studio('#e7dccb', '#d3c4ad'); kamera((-2.2, -12.0, 11.4), (.1, -.62, 0), 34); return dict(terang=.08)

# ---------- pelajaran 12: papan pengukur tinggi ----------
def m11b_ukur():
    """Papan pengukur tinggi badan bergambar jerapah, bangku kecil, dan sepasang sepatu anak."""
    random.seed(7); y = .3; kubus((2.7, .16, 6.7), (-1.9, .42, 3.55), mat('papan ukur', '#bfe6d6', .6, lapis=.2), .1); Z = lambda cm: cm * .0385; t = mat('garis ukur', '#23405a', .7)
    for cm in range(8, 174, 2): kubus((.5 if cm % 10 == 0 else .24, .02, .035 if cm % 10 == 0 else .016), (-3.24 + (.27 if cm % 10 == 0 else .14), .33, Z(cm)), t, 0)
    [tulis(str(cm), .34, (-2.36, .33, Z(cm)), '#23405a') for cm in range(20, 180, 20)]; k, c, p = mat('jerapah', '#f7c653', .6, lapis=.2), mat('belang jerapah', '#b8702c', .6, lapis=.1), mat('moncong', '#fbe3a4', .6); datar = lambda P, m, dy, q=.08: lempeng(P, q, m, (0, y - dy, 0), (pi / 2, 0, 0), tumpul=.03)
    datar([(-1.75, .3), (-.75, .3), (-.86, 1.6), (-.98, 4.9), (-1.52, 4.9), (-1.62, 1.6)], k, .0); datar(lingkar(-1.12, 5.25, .5, ry=.42), k, .03); datar(lingkar(-.66, 5.1, .33, ry=.27), p, .08); [datar(lingkar(-1.55, 5.52, .22, ry=.11), k, .0), datar([(-1.36, 5.6), (-1.28, 5.6), (-1.26, 6.0), (-1.38, 6.0)], c, .0), datar([(-1.06, 5.62), (-.98, 5.62), (-.96, 6.02), (-1.08, 6.02)], c, .0)]; [datar(lingkar(x, z, .1), c, .02) for x, z in ((-1.32, 6.05), (-1.02, 6.07))]
    datar(lingkar(-1.05, 5.36, .075), mat('mata jerapah', '#23262f', .2, lapis=1), .11, .04); datar(lingkar(-.52, 5.16, .035), c, .13, .03); pipa([(-.78, y - .14, 5.0), (-.64, y - .14, 4.94), (-.5, y - .14, 4.97)], .018, c)
    for x, z, r in ((-1.38, 4.6, .15), (-1.12, 4.25, .13), (-1.4, 3.85, .17), (-1.1, 3.45, .15), (-1.42, 3.0, .18), (-1.06, 2.6, .17), (-1.42, 2.15, .19), (-1.0, 1.75, .18), (-1.45, 1.3, .2), (-1.02, .95, .19)): datar([(x + r * q * cos(a), z + r * q * sin(a)) for a, q in [(2 * pi * i / 7 + x, random.uniform(.85, 1.15)) for i in range(7)]], c, .02)
    kv = kayu('bangku anak', '#e8b878', '#c98f4c', .9, 'X', .45, .3); X = 1.75; kubus((2.0, 1.25, .18), (X, -.5, 1.25), kv, .07); [antara((X + dx, -.5 + dy, 0), (X + dx * .85, -.5 + dy * .85, 1.2), .1, kv) for dx in (-.8, .8) for dy in (-.45, .45)]; s, j, w = mat('sepatu merah', MERAH, .5, lapis=.3), mat('sol', '#fbf8ef', .6), mat('tali sepatu', '#fffdf7', .7)
    for i, (x, q) in enumerate(((-.25, .12), (.34, -.1))):
        with Kumpul() as g: bola(1, (0, -.18, .16), s, (.25, .42, .2), 36); bola(1, (0, .2, .26), s, (.24, .28, .27), 36); kubus((.5, 1.06, .1), (0, -.06, .05), j, .05, seg=4); [kubus((.26, .035, .03), (0, -.18 + .1 * n, .355 + .035 * n), w, .01) for n in range(3)]
        induk(g.isi, (x + .1, -1.35, 0), (0, 0, q), .8)
    bola(.5, (4.35, -.4, .5), mat('bola mainan', '#2f8fe0', .35, lapis=.7), seg=48); pipa([(4.35 + .505 * cos(a) * cos(.4), -.4 + .505 * cos(a) * sin(.4), .5 + .505 * sin(a)) for a in [2 * pi * i / 40 for i in range(40)]], .045, mat('pita bola', '#fffdf7', .5), siklik=True); kubus((1.9, .1, 1.5), (3.2, .42, 4.2), kayu('bingkai kecil', '#e8b878', '#c98f4c', .9, 'X', .45, .3), .05); kubus((1.6, .1, 1.2), (3.2, .37, 4.2), mat('langit gambar', '#a9d6f2', .7), .01); bola(1, (3.2, .33, 3.8), mat('bukit gambar', '#7fb867', .8), (.75, .02, .35), 32); bola(.17, (3.6, .33, 4.5), mat('surya gambar', '#f7c23c', .7), (1, .1, 1), 24)
    kubus((40, .2, 12), (0, .6, 5.5), mat('dinding kamar', '#f6e6d8', .95), 0); kubus((40, .12, .42), (0, .47, .21), mat('lis dinding', '#fffaf2', .6), .03); kubus((40, 20, .2), (0, -9.3, -.1), kayu('lantai kamar', '#d8ac78', '#b98850', .5, 'X', .42, .3), 0); _dalam(); lampu((-6, -8, 9), 1350, 2.8, '#fff0d8', (0, 0, 3)); lampu((7, -7, 5), 280, 5, '#dbe8ff', (0, 0, 3)); kamera((-.9, -14.6, 4.1), (.5, 0, 2.95), 37); return dict(terang=.08)

# ---------- pelajaran 13: delapan warung dan satu swalayan ----------
def _atap_garis(x, y, z, l, d, w, n):
    for i in range(n): kubus((l / n, d, .05), (x - l / 2 + l / n * (i + .5), y, z), mat('kain' + (w if i % 2 else '#fbf6ea'), w if i % 2 else '#fbf6ea', .8), .012, (.34, 0, 0))
def _warung(x, y, l, t, w):
    b = mat('dinding warung' + w, campur(w, '#ffffff', .55), .7); kubus((l, 1.1, t), (x, y, t / 2), b, .03); kubus((l * .8, .06, t * .42), (x, y - .55, t * .6), mat('dalam warung', '#3b3733', .8), .02); kubus((l * .94, .3, .08), (x, y - .68, t * .36), kayu('meja warung', '#c98d52', '#965f33', 1, 'X', .5, .2), .02); _atap_garis(x, y - .88, t + .02, l * 1.12, .85, w, 6); kubus((l * 1.05, 1.2, .08), (x, y, t + .1), mat('atap warung' + w, w, .6), .02)
    for i, q in enumerate((BIRU, JINGGA, HIJAU, MERAH)): silinder(.055, .16, (x - l * .3 + l * .2 * i, y - .68, t * .36 + .04), mat('barang' + q, q, .4, lapis=.4), .02, seg=16)
def _pejalan(x, y, w, arah=1, s=.2, i=0):
    with Kumpul() as k: orang(TEGAK, w, ('#33415c', '#5b4636')[i % 2], arah, ('#2a1d18', '#17130f', '#4a3022')[i % 3], ('#c98d62', '#a86f48', '#dba77c')[i % 3], kuncir=i % 3 == 1)
    induk(k.isi, (x, y, 2.62 * s), (0, 0, random.uniform(-.5, .5)), s)
def m11b_swalayan():
    """Delapan warung kecil berjajar di tepi jalan, satu swalayan besar di ujungnya."""
    random.seed(10); U = (.98, .78, 1.08, .84, .92, 1.1, .8, 1.0); x = -8.6
    for i, l in enumerate(U): x += l * .6; _warung(x, .3 + .1 * (i % 2), l, 1.0 + .16 * (i * 3 % 4) / 2, (MERAH, HIJAU, JINGGA, BIRU, UNGU, '#2f8f8a', '#e0669a', '#c9702c')[i]); x += l * .6 + .06
    X = 5.1; kubus((6.6, 4.4, 3.4), (X, 2.0, 1.7), mat('dinding swalayan', '#f4f1ea', .7), .05); kubus((6.8, 4.6, .3), (X, 2.0, 3.5), mat('lis swalayan', '#2f62d9', .5, lapis=.3), .05); kubus((4.9, .16, .95), (X, -.28, 2.82), mat('papan nama', '#2f62d9', .5, lapis=.4), .06); tulis('SWALAYAN', .62, (X, -.37, 2.82), tebal=.03)
    [kubus((1.36, .08, 1.75), (X - 2.3 + 1.5 * i + (.1 if i > 1 else 0), -.22, 1.12), mat('kaca toko', '#bfe3ee', .08, lapis=1, pijar=.35), .02) for i in range(4)]; [kubus((.07, .12, 1.95), (X - 3.05 + 1.5 * i + (.1 if i > 1 else 0), -.24, 1.12), mat('kusen', '#5d6678', .4, logam=.5), .01) for i in range(5)]
    for i in range(4): [silinder(.08, .3, (X - 2.75 + 1.5 * i + .22 * k, -.34, .28 + .0), mat('barang' + q, q, .4, lapis=.4), .02, seg=16) for k, q in enumerate((MERAH, JINGGA, HIJAU, BIRU))]; _atap_garis(X, -.75, 2.2, 6.4, .95, BIRU, 12)
    [_pejalan(a, b, BAJU[i % 8], c, .2, i) for i, (a, b, c) in enumerate(((2.6, -1.35, 1), (3.5, -1.0, 1), (4.3, -1.6, -1), (5.3, -1.15, 1), (6.2, -1.55, -1), (7.1, -1.05, -1), (7.8, -1.6, -1), (-6.9, -1.15, 1), (-3.4, -1.2, -1), (-.6, -1.15, 1)))]
    kubus((60, 1.9, .12), (0, -1.0, .0), mat('trotoar', '#d9d2c4', .9, benjol=.2, frek=8), .02); kubus((60, 3.6, .1), (0, -3.7, -.05), mat('aspal', '#5b606b', .9, benjol=.3, frek=26), 0); [kubus((1.1, .12, .01), (-14 + 2.2 * i, -3.7, .006), mat('marka', '#f4f1ea', .8), 0) for i in range(14)]; _padang(z=-.12)
    [pohon(a, b, 0, s) for a, b, s in ((-9.5, 5.5, 1.5), (-5.2, 6.8, 1.7), (-1.2, 6, 1.5), (12, 6, 1.9), (-14, 9, 1.9), (3, 12, 2.0))]; [cemara(a, 26, 0, 7) for a in (-22, -13, -4, 8, 17)]; _siang((.5, .72, -.7), 3.3); kamera((-3.4, -15.6, 5.8), (-.35, 0, 1.45), 33); return dict(terang=.1)
