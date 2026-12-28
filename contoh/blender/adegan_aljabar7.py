"""Gambar untuk Matematika 4 Kelas 7, Bentuk Aljabar. Awalan al7s_ untuk pembuka dan cerita, al7_ untuk benda alat.
Di seluruh bab: biru = suku x, jingga = angka (konstanta), hijau = suku x kuadrat."""
from math import exp, hypot, atan2
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import kapsul, profil, cakram
from adegan_sampul8 import _padang, _angka
from adegan_gelombang8 import _cerah, _terang
from adegan_campuran8 import _acak, _butiran, _kotak_sel, _selubung
from adegan_tekanan8 import _boneka, _tegak, _awan, _pot, _paving, _nn
from adegan_kesebangunan import lempeng, lingkar
from adegan_tatasurya7 import _kelapa
from kit_sma import lebur

V = Vector
BIRU, JINGGA, HIJAU, TINTA = '#2f62d9', '#ee8a24', '#23946a', '#17223c'
def _tulis(isi, u, x, y, z=0, w=TINTA, a=0): return _angka(isi, u, (x, y, z), w, (0, 0, a))   # tulisan rebah di meja
def _halus(T, j):
    """Kurva mulus lewat titik-titik T (Catmull-Rom); j = 0..1."""
    n = len(T) - 1; k = min(n - 1, int(j * n)); t = j * n - k; P = [T[max(0, min(n, k + d))] for d in (-1, 0, 1, 2)]
    return [.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3) for a, b, c, d in zip(*P)]
def _ruang(terang=1100, w='#fff0d8'):
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-7, -6, 9), terang, 3.5, w, (0, 0, .8)); lampu((8, -4, 6), 320, 5, '#dbe8ff', (0, 0, 1)); lampu((0, -12, 8), 240, 8, '#fff6e6', (0, 0, 1))

# ---------- pembuka 1 sampai 5 ----------
def _stik(p, q, m, z=0, lebar=.32, tebal=.07, e=.14):
    """Stik es krim rebah dari p ke q di bidang xy; kedua ujungnya bulat."""
    L = hypot(q[0] - p[0], q[1] - p[1]) / 2 + e; r = lebar / 2
    P = [(L - r + r * cos(t), r * sin(t)) for t in [-pi / 2 + pi * i / 12 for i in range(13)]] + [(-L + r + r * cos(t), r * sin(t)) for t in [pi / 2 + pi * i / 12 for i in range(13)]]
    return lempeng(P, tebal, m, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, z), (0, 0, atan2(q[1] - p[1], q[0] - p[0])), tumpul=.02)
def _kayu_stik(i=0): return kayu('stik es krim%d' % (i % 3), ('#ecc993', '#e3bb80', '#f2d5a6')[i % 3], ('#cfa263', '#c49552', '#dab47a')[i % 3], 1.6, 'X', .62, .08)
def al7s_jembatan():
    """Meja prakarya. Rangka jembatan dari stik es krim: sembilan segitiga berderet, 19 stik."""
    L, h = 2.02, 2.02 * 3 ** .5 / 2; A = [((i - 2.5) * L, -.25 - h / 2) for i in range(6)]; B = [((i - 2) * L, -.25 + h / 2) for i in range(5)]
    [_stik(A[i], A[i + 1], _kayu_stik(i), .11) for i in range(5)]; [_stik(B[i], B[i + 1], _kayu_stik(i + 1), .11) for i in range(4)]; [_stik(A[i], B[i], _kayu_stik(i + 2), .19) for i in range(5)]; [_stik(B[i], A[i + 1], _kayu_stik(i), .27) for i in range(5)]
    ku = mat('paku belah', '#e0a93a', .25, logam=1); [(silinder(.115, .04, (x, y, .305), ku, .015), bola(.075, (x, y, .345), ku, (1, 1, .5), 20)) for x, y in A + B]
    # alas potong bergaris
    kubus((13.0, 6.1, .06), (0, -.15, .03), mat('alas potong', '#2f8f74', .7, benjol=.1, frek=30), .02); g = mat('garis alas', '#8fd0ba', .8); [kubus((.018 if i % 5 else .04, 5.7, .004), (-6.25 + .5 * i, -.15, .062), g, 0) for i in range(26)]; [kubus((12.6, .018 if i % 5 else .04, .004), (0, -3.0 + .5 * i + .1, .062), g, 0) for i in range(12)]
    # botol lem, gelas berisi stik, gunting, sketsa
    p, o = mat('botol lem', '#fbfbf6', .35, lapis=.5, sss=.1), mat('tutup lem', JINGGA, .4, lapis=.5); bubut([(0, 0), (.62, 0), (.68, .06), (.68, 1.7), (.52, 2.05), (.26, 2.2), (.24, 2.32), (0, 2.32)], p, (-5.3, 3.7, 0)); bubut([(.30, 2.26), (.30, 2.48), (.12, 3.05), (.05, 3.12), (0, 3.12)], o, (-5.3, 3.7, 0)); bubut([(.692, .45), (.692, 1.45)], mat('label lem', BIRU, .5), (-5.3, 3.7, 0), -pi / 2 - 1.2, -pi / 2 + 1.2, 32, tutup=False); _angka('LEM', .46, (-5.3, 2.98, .95), '#ffffff')
    gl = mat('gelas stik', '#d9493a', .4, lapis=.5); bubut([(0, 0), (.86, 0), (.92, .06), (1.02, 1.75), (.94, 1.78), (.84, .12), (0, .12)], gl, (4.9, 3.75, 0)); a = _acak(6)
    for i in range(17):
        q, d = a.uniform(0, 6.283), .66 * a.random() ** .5; x, y = 4.9 + d * cos(q), 3.75 + d * sin(q); t = V((d * cos(q) * .55 + a.uniform(-.1, .1), d * sin(q) * .55 + a.uniform(-.1, .1), 2.75)); o_ = lempeng([(.13 * cos(k), 1.38 * (1 if sin(k) > 0 else -1) + .13 * sin(k)) for k in [2 * pi * j / 24 for j in range(24)]], .06, kayu('stik tegak%d' % (i % 3), ('#ecc993', '#e3bb80', '#f2d5a6')[i % 3], ('#cfa263', '#c49552', '#dab47a')[i % 3], 1.6, 'Y', .62, .08), (x + t.x / 2, y + t.y / 2, .14 + 1.4), tumpul=.02); o_.rotation_mode = 'QUATERNION'; o_.rotation_quaternion = t.to_track_quat('Y', 'X')
    kubus((3.7, 2.35, .03), (-1.0, 4.15, .02), mat('kertas sketsa', '#fbf8ee', .85), .01, (0, 0, .05)); s = mat('garis sketsa', '#3f6fc2', .7)
    with Kumpul() as k: pipa([(-1.45, -.5, 0), (1.45, -.5, 0)], .022, s, jenis='POLY'); [antara((-1.45 + .725 * i, -.5, 0), (-1.45 + .725 * i + d, .13, 0), .018, s) for i in range(4) for d in (.3625,)]; [antara((-1.45 + .725 * i + .3625, .13, 0), (-1.45 + .725 * (i + 1), -.5, 0), .018, s) for i in range(4)]; antara((-1.09, .13, 0), (1.09, .13, 0), .02, s); [pipa([(x - .18, -.86, 0), (x - .16, -.52, 0), (x + .16, -.52, 0), (x + .18, -.86, 0)], .018, s, jenis='POLY') for x in (-1.45, 1.45)]; pipa([(-1.5 + 3.0 * i / 30, -.95 + .035 * sin(i * 1.4), 0) for i in range(31)], .016, s)
    induk(k.isi, (-1.0, 4.25, .05), (0, 0, .05))
    with Kumpul() as k: b_ = mat('baja gunting', '#c9ced8', .22, logam=1); [lempeng([(-.10 * s_, 0), (.16 * s_, .25), (.05 * s_, 1.75), (-.02 * s_, 1.8)][::s_], .05, b_, (0, 0, .06 + .05 * (s_ > 0)), (0, 0, -s_ * .16), tumpul=.008) for s_ in (-1, 1)]; [pipa([(s_ * (.36 + .27 * cos(t)), -.62 + .42 * sin(t), .08) for t in [2 * pi * i / 24 for i in range(24)]], .085, mat('gagang gunting', BIRU, .4, lapis=.5), siklik=True) for s_ in (-1, 1)]; [antara((s_ * .05, .05, .08), (s_ * .20, -.30, .08), .085, mat('gagang gunting', BIRU, .4, lapis=.5)) for s_ in (-1, 1)]; silinder(.08, .06, (0, .08, .10), b_, .02)
    induk(k.isi, (2.25, 3.95, 0), (0, 0, -.75), 1.05)
    kubus((44, 28, .4), (0, 5, -.2), kayu('meja prakarya', '#e0b47c', '#b98a50', .5, 'X', .42, .25), .05)
    langit([(-1, '#b8a88f'), (0, '#fff1de'), (1, '#e6f0ff')], .58); lampu((-7, 4, 9), 1250, 3.0, '#ffefd4', (0, 0, 0)); lampu((7, -5, 8), 340, 5, '#dbe8ff', (0, 0, 0)); kamera((0, -8.7, 10.1), (0, 1.12, 0), 35); return dict(terang=.06)

def _kantong(x, y, s=1, w=BIRU, putar=0, b=0, tali='#f0c65a'):
    """Kantong serut kain yang terisi, tingginya 3 s."""
    T = [(.02, .0, 0), (.80, .02, 0), (1.17, .42, 0), (1.22, .95, .010), (1.05, 1.48, .035), (.62, 1.92, .055), (.40, 2.14, .050), (.50, 2.36, .075), (.80, 2.72, .15), (.92, 2.86, .20)]
    def f(i, j):
        r, z, a = _halus(T, j); t = 2 * pi * i; k = r * (1 + .06 * noise.noise(V((cos(t) * 1.3 + b, sin(t) * 1.3, z)))) + a * cos(13 * t + b) + .4 * a * cos(7 * t + 2 * b); return k * cos(t), k * sin(t), z + .25 * a * sin(5 * t + b)
    with Kumpul() as g:
        o = lembar(f, 156, 70, mat('kain kantong' + w, w, .85, benjol=.25, frek=60, jarak=.006, ragam=.18, gelap=campur(w, '#000000', .3), frek2=3), tebal=.03); m = mat('tali serut' + tali, tali, .7, benjol=.3, frek=40)
        for z in (2.08, 2.19): pipa([(.485 * cos(q), .485 * sin(q), z) for q in [2 * pi * i / 28 for i in range(28)]], .05, m, siklik=True)
        for s_ in (-1, 1): pipa([(s_ * .06, -.48, 2.13), (s_ * .22, -.78, 1.95), (s_ * .34, -1.06, 1.42), (s_ * (.40 + .03 * b), -1.20, .92)], .042, m); bola(.10, (s_ * (.40 + .03 * b), -1.22, .84), mat('manik serut', '#f7f1df', .35, lapis=.5), seg=24); pipa([(0, -.50, 2.13), (s_ * .22, -.66, 2.34), (s_ * .42, -.68, 2.18), (s_ * .24, -.64, 2.05), (0, -.52, 2.12)], .038, m)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def _kelereng(x, y, z, r, w=JINGGA, p='#fff0d0', b=0):
    bola(r, (x, y, z), mat('kelereng' + w, w, .06, lapis=1, pijar=.08, sss=.1), seg=56)
    with Kumpul() as g: [pipa([(r * 1.003 * cos(a * 1.3 + k * 2.1) * cos(q), r * 1.003 * sin(a * 1.3 + k * 2.1) * cos(q), r * 1.003 * sin(q)) for a, q in [(i / 14 * 2.4, -1.05 + 2.1 * i / 14) for i in range(15)]], r * .10, mat('pilin' + w, p, .1, lapis=1, pijar=.2), ujung=lambda t: sin(pi * t) ** .6 + .05) for k in range(3)]
    return induk(g.isi, (x, y, z), (b * 1.7, b * .9, b * 2.3))
def _tikar(l, d, x, y, z=0, a='#e9cf97', b='#c9583c', n=26):
    """Tikar pandan: anyaman kotak-kotak dengan pita warna di tepinya."""
    u = l / n; k = round(d / u); M = [mat('anyam%d' % i, w, .8, benjol=.5, frek=50, jarak=.006) for i, w in enumerate((a, campur(a, '#8a6a2f', .28), b, campur(b, '#ffffff', .22)))]
    for q in range(4):
        P, F = [], []
        for i in range(n):
            for j in range(k):
                tepi = i in (1, 2, n - 3, n - 2) or j in (1, 2, k - 3, k - 2)
                if (i + j) % 2 + 2 * tepi != q: continue
                c = len(P); X, Y = x - l / 2 + u * i, y - d / 2 + u * j; h = .035 if (i + j) % 2 else .02; P += [(X, Y, z), (X + u, Y, z), (X + u, Y + u, z), (X, Y + u, z), (X + u * .1, Y + u * .1, z + h), (X + u * .9, Y + u * .1, z + h), (X + u * .9, Y + u * .9, z + h), (X + u * .1, Y + u * .9, z + h)]; F += [tuple(c + v for v in f_) for f_ in ((4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
        P and jala('tikar', P, F, M[q], sudut=20)
def al7s_kantong():
    """Tiga kantong kelereng yang sama besar dan empat kelereng lepas di atas tikar teras."""
    for i, x in enumerate((-4.55, -1.85, .85)): _kantong(x, .35 + .12 * (i % 2), 1.02, BIRU, .3 * (i - 1), i + 1)
    for i, (x, y) in enumerate(((3.35, -.55), (4.75, .15), (4.35, -1.45), (5.85, -.85))): _kelereng(x, y, .40, .40, b=i + 1)
    _tikar(14.4, 6.6, 0, -.15, .0)
    # lantai tegel, pilar, tanaman, halaman
    kubus((40, 11.6, .3), (0, .9, -.17), mat('lantai teras kantong', '#c9674a', .5, lapis=.25, benjol=.12, frek=14, ragam=.2, gelap='#a94f35', frek2=2), .04); [kubus((.05, 11.6, .01), (-17 + 1.7 * i, .9, -.017), mat('nat teras', '#8c3f2a', .9), 0) for i in range(21)]; [kubus((40, .05, .01), (0, -4.0 + 1.7 * i, -.017), mat('nat teras', '#8c3f2a', .9), 0) for i in range(7)]
    kubus((.9, .9, 9), (-7.4, 4.6, 4.4), mat('pilar teras', '#fbf4e4', .6), .06); kubus((1.25, 1.25, .5), (-7.4, 4.6, .25), mat('kaki pilar', '#8fb8a8', .6), .05); _pot(6.9, 4.2, 0, .95, '#2f8f8a', 3); _pot(-5.2, 4.9, 0, .7, '#e8b04a', 6)
    kubus((160, 120, .2), (0, 67, -1.0), mat('halaman kantong', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
    for i in range(9): bola(1.75 + .3 * sin(i * 2.1), (-15 + 3.7 * i, 13 + .8 * cos(i * 1.7), .3), mat('semak%d' % (i % 2), ('#5f9a4a', '#74ad55')[i % 2], .9, benjol=1, frek=4, jarak=.2, ragam=.5, gelap='#3f7436'), (1.3, 1, 1), 40, goyang=.25)
    [pohon(x, y, -1.0, s_) for x, y, s_ in ((-13, 24, 2.4), (-3, 28, 2.6), (8.5, 25, 2.3), (17, 27, 2.6))]
    _cerah((.55, .50, -.70), 3.2); lampu((-6, -8, 7), 460, 5, '#fff0d8', (0, 0, 1)); kamera((.35, -12.6, 5.6), (.35, .05, 1.05), 32); return dict(terang=.08)

def _donat(x, y, z, s=1, gula='#e8649a', b=1, tabur=('#ffffff', '#ffd23c', '#4fb3e6')):
    """Donat berlapis gula setinggi .62 s dan berjari-jari 1 s."""
    a = _acak(b); R, r = .62, .37; F = [a.uniform(0, 6.28) for _ in range(3)]
    def f(i, j, k=1.0, atas=False):
        u, v = 2 * pi * i, 2 * pi * j
        if atas: lo = -.10 + .20 * sin(4 * u + F[0]) + .12 * sin(7 * u + F[1]); hi = pi + .25 + .16 * sin(5 * u + F[2]); v = lo + (hi - lo) * j
        q = r * k; return (R + q * cos(v)) * cos(u), (R + q * cos(v)) * sin(u), .82 * q * sin(v)
    with Kumpul() as g:
        lembar(lambda i, j: f(i, j), 64, 32, mat('roti donat', '#d9934a', .7, ragam=.35, gelap='#b56f2e', frek=4, benjol=.15, frek2=2)); lembar(lambda i, j: f(i, j, 1.06, True), 72, 24, mat('gula donat' + gula, gula, .25, lapis=.9, sss=.1), tebal=.03); T = [[] for _ in tabur]
        for k in range(46): u, v = a.uniform(0, 6.283), a.gauss(pi / 2, .52); q = r * 1.13; T[k % len(tabur)].append(((R + q * cos(v)) * cos(u), (R + q * cos(v)) * sin(u), .82 * q * sin(v), .028))
        [_butiran(t, mat('tabur' + w, w, .4, lapis=.3), 'tabur', 1, (2.6, .9, .9)) for t, w in zip(T, tabur)]
    return induk(g.isi, (x, y, z + .30 * s), (0, 0, b * 1.1), s)
def _kotak_donat(x, y, z=0, s=1, w=BIRU, putar=0):
    """Kardus donat tertutup 2,1 x 2,1 x .95 s dengan pita dan cap donat."""
    with Kumpul() as g:
        k = mat('kardus' + w, w, .6, benjol=.05, frek=30); kubus((2.06, 2.06, .80), (0, 0, .40), k, .04); kubus((2.16, 2.16, .30), (0, 0, .82), mat('tutup kardus' + w, campur(w, '#ffffff', .12), .6), .05); q = mat('pita kardus', '#fff6df', .5); kubus((.16, 2.20, .32), (.0, 0, .83), q, .03); kubus((2.20, .16, .32), (0, 0, .83), q, .03); [pipa([(0, 0, 1.0), (s_ * .30, .06, 1.24), (s_ * .52, 0, 1.10), (s_ * .30, -.06, 1.0), (0, 0, 1.0)], .06, q) for s_ in (-1, 1)]
        lempeng(lingkar(0, 0, .36), .03, mat('cap donat', '#fff6df', .5), (.55, -1.045, .38), (pi / 2, 0, 0), [lingkar(0, 0, .13)[::-1]], tumpul=.008)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def al7s_donat():
    """Meja bazar. Nampan kiri: 2 kotak dan 3 donat. Nampan kanan: 3 kotak dan 4 donat."""
    np = lambda x, l: [kubus((l, 4.5, .14), (x, -.35, .07), kayu('nampan donat', '#d9a566', '#a9743f', .7, 'X', .45, .3), .05), *[kubus(u, p, kayu('bibir nampan', '#b97f45', '#8a5a2e', .7, 'X', .45, .3), .05) for u, p in (((l + .16, .16, .34), (x, 1.92, .17)), ((l + .16, .16, .34), (x, -2.62, .17)), ((.16, 4.6, .34), (x - l / 2, -.35, .17)), ((.16, 4.6, .34), (x + l / 2, -.35, .17)))]]
    np(-4.35, 5.0); np(2.75, 7.6)
    [_kotak_donat(x, .72, .14, .98, BIRU, .04 * (-1) ** i) for i, x in enumerate((-5.5, -3.2, .35, 2.75, 5.15))]
    G = ('#e8649a', '#7a4326', '#f39a3c')
    [_donat(x, -1.55, .14, .72, G[i % 3], i + 1) for i, x in enumerate((-5.95, -4.35, -2.75, 0.05, 1.85, 3.65, 5.45))]
    # taplak, tiang bazar, bendera
    kubus((40, 9.4, .3), (0, 0.4, -.16), mat('taplak bazar', '#fff4dc', .85, benjol=.1, frek=40), .06); [kubus((40, .50, .01), (0, -3.6 + .02 * i, -.008 + .001 * i), mat('garis taplak', '#e2574c', .85), 0) for i in (0,)]; kubus((40, .14, .01), (0, -3.05, -.007), mat('garis taplak', '#e2574c', .85), 0)
    ti = kayu('tiang bazar', '#c98d52', '#8f5c31', 1, 'Z', .5, .2); [antara((x, 5.6, -3), (x, 5.6, 9), .16, ti) for x in (-7.6, 7.9)]
    W = (BIRU, '#ffd23c', '#e2574c', '#37a06b', JINGGA)
    for k, (z0, y) in enumerate(((4.05, 5.4), (4.35, 9.5))):
        P = [(-9 + 18 * i / 40, y, z0 - 1.0 * (1 - ((i - 20) / 20) ** 2)) for i in range(41)]; pipa(P, .035, mat('tali bendera', '#f7f1df', .8))
        for i in range(1, 40, 2): x, _, z = P[i]; jala('bendera', [(x - .36, y, z), (x + .36, y, z), (x + .04 * sin(i), y - .12, z - .82)], [(0, 1, 2)], mat('bendera%d' % (i // 2 % 5), W[(i // 2 + k) % 5], .8, sss=.2), halus=False)
    # lapak lain di kejauhan
    for x, y, w in ((-9.5, 15, '#e2574c'), (-1.5, 17, '#2f8f8a'), (7.5, 15, '#f0b63c')):
        kubus((5.6, 2.4, 2.0), (x, y, -1.4), mat('meja lapak' + w, campur(w, '#ffffff', .55), .8), .05); [antara((x + s_ * 2.6, y, -2.4), (x + s_ * 2.6, y, 3.0), .10, ti) for s_ in (-1, 1)]
        for i in range(8): kubus((.76, 3.4, .10), (x - 2.66 + .76 * i, y - .2, 3.1), mat('atap lapak%s%d' % (w, i % 2), ('#fffaf0', w)[i % 2], .8), .02, (.42, 0, 0))
        [kubus((.7, .7, .6), (x - 1.8 + 1.2 * i, y - .6, -.1), mat('dagangan%d' % i, q, .7), .1) for i, q in enumerate(('#e8b04a', '#7fb36a', '#e2725b', '#6f9fd8'))]
    kubus((160, 120, .2), (0, 60, -2.5), mat('lapangan bazar', '#a5c878', .95, ragam=.3, gelap='#86ad5c', frek=1), 0); [pohon(x, y, -2.4, s_) for x, y, s_ in ((-16, 26, 2.6), (-6, 30, 2.8), (4, 29, 2.5), (14, 27, 2.8))]; _awan(-10, 70, 15, 2.6, 2); _awan(14, 74, 18, 2.8, 5)
    _cerah((.50, .52, -.72), 3.1); lampu((-5, -9, 7), 420, 5, '#fff0d8', (0, 0, .6)); kamera((-.2, -12.7, 5.7), (-.2, -.15, .98), 29.2); return dict(terang=.07)

def _bak_air(x0, x1, y0, y1, z, m, nama='air', b=1, amp=.05):
    """Permukaan air berombak kecil."""
    n, k = int((x1 - x0) * 9), int((y1 - y0) * 9)
    return lembar(lambda i, j: (x0 + (x1 - x0) * i, y0 + (y1 - y0) * j, z + amp * noise.noise(V(((x0 + (x1 - x0) * i) * .9 + b, (y0 + (y1 - y0) * j) * 1.5, b)))), n, k, m, nama=nama)
def _ban_renang(x, y, z, r, a, b, rot=(0, 0, 0)):
    M = (mat('ban' + a, a, .3, lapis=.7), mat('ban' + b, b, .3, lapis=.7))
    with Kumpul() as g: [lembar(lambda i, j, k=k: ((r + .32 * r * cos(2 * pi * j)) * cos(2 * pi * (k + i) / 8), (r + .32 * r * cos(2 * pi * j)) * sin(2 * pi * (k + i) / 8), .30 * r * sin(2 * pi * j)), 10, 20, M[k % 2]) for k in range(8)]
    return induk(g.isi, (x, y, z), rot)
def _payung(x, y, z, r, w, t=3.4):
    antara((x, y, z), (x, y, z + t), .06, mat('tiang payung', '#fbf8ee', .4)); M = (mat('payung' + w, w, .7), mat('payung putih', '#fffaf0', .7))
    for k in range(10): lembar(lambda i, j, k=k: (x + r * j * cos(2 * pi * (k + i) / 10) * (1 - .06 * sin(pi * i) * j), y + r * j * sin(2 * pi * (k + i) / 10) * (1 - .06 * sin(pi * i) * j), z + t + .1 - .30 * r * j ** 1.7), 6, 8, M[k % 2], tebal=.03)
    bola(.09, (x, y, z + t + .16), mat('tiang payung', '#fbf8ee', .4), seg=20)
def _kursi_malas(x, y, w, rot=0):
    with Kumpul() as g: k = kayu('kursi malas', '#d9a566', '#a9743f', 1, 'Y'); [antara((s_ * .55, -1.5, .42), (s_ * .55, 1.0, .42), .05, k) for s_ in (-1, 1)]; [antara((s_ * .55, y_, 0), (s_ * .55, y_, .42), .05, k) for s_ in (-1, 1) for y_ in (-1.35, .8)]; kubus((1.05, 1.75, .12), (0, -.62, .50), mat('bantal' + w, w, .85), .05); kubus((1.05, 1.15, .12), (0, .72, .86), mat('bantal' + w, w, .85), .05, (.75, 0, 0)); kubus((.8, .32, .14), (0, 1.05, 1.20), mat('bantal putih', '#fffaf0', .85), .06, (.75, 0, 0))
    return induk(g.isi, (x, y, 0), (0, 0, rot))
def al7s_kolam():
    """Kolam renang selebar 5 m. Kiri: bagian dewasa yang panjangnya x. Kanan: bagian anak sepanjang 4 m, lantainya petak 1 m x 1 m."""
    X0, X1, X2, Y0, Y1 = -6.35, 1.35, 5.35, -2.5, 2.5; za = -.16
    # lantai dewasa: ubin biru dan garis lintasan; lantai anak: 20 petak jingga dan krem
    P = {k: mat('ubin kolam%d' % k, w, .35, lapis=.4) for k, w in enumerate(('#2f7fd6', '#3a8be0', '#ee7a12', '#ffe6b8'))}
    [kubus((.74, .74, .08), (X0 + .385 + .77 * i, Y0 + .357 + .714 * j, -1.30), P[(i * 7 + j * 3) % 2], .015) for i in range(10) for j in range(7)]; [kubus((6.6, .16, .02), (-2.5, y, -1.25), mat('garis lintasan', '#12306e', .4), 0) for y in (-1.25, 0, 1.25)]
    [kubus((.97, .97, .08), (X1 + .5 + i, Y0 + .5 + j, -.52), P[2 + (i + j) % 2], .02) for i in range(4) for j in range(5)]
    dd = mat('dinding kolam', '#8fd0ee', .5); [kubus(u, p, dd, 0) for u, p in (((X2 - X0, .1, 1.3), ((X0 + X2) / 2, Y1 + .05, -.75)), ((X2 - X0, .1, 1.3), ((X0 + X2) / 2, Y0 - .05, -.75)), ((.1, 5, 1.3), (X0 - .05, 0, -.75)), ((.1, 5, 1.3), (X2 + .05, 0, -.75)))]
    _bak_air(X0, X1 - .12, Y0, Y1, za, mat('air dewasa', '#3f9fe6', .05, lapis=1, alfa=.42, benjol=.12, frek=2.2, jarak=.1), b=2); _bak_air(X1 + .12, X2, Y0, Y1, za, mat('air anak', '#bfeafc', .05, lapis=1, alfa=.13, benjol=.10, frek=2.6, jarak=.08), b=5)
    kubus((.24, 5.0, .95), (X1, 0, -.42), mat('sekat kolam', '#fdfbf4', .4, lapis=.4), .05)
    # bibir kolam dan pelataran
    bb = mat('bibir kolam', '#fbf6ea', .5, lapis=.2); [kubus(u, p, bb, .06) for u, p in (((X2 - X0 + 1.0, .5, .16), ((X0 + X2) / 2, Y1 + .25, 0)), ((X2 - X0 + 1.0, .5, .16), ((X0 + X2) / 2, Y0 - .25, 0)), ((.5, 5.0, .16), (X0 - .25, 0, 0)), ((.5, 5.0, .16), (X2 + .25, 0, 0)))]
    pv = _paving('paving kolam', '#e2cfae', '#d6bf99', '#b39c74', .62); [kubus(u, p, pv, 0) for u, p in (((40, 12, .2), (0, Y1 + 6.4, -.08)), ((40, 12, .2), (0, Y0 - 6.4, -.08)), ((14, 5.8, .2), (X0 - 7.4, 0, -.08)), ((14, 5.8, .2), (X2 + 7.4, 0, -.08)))]
    # tangga, ban, bola, payung, kursi malas, pohon
    bs = mat('pipa tangga', '#d3d8e0', .18, logam=1)
    for y in (.75, 1.55): pipa([(X0 + .42, y, -1.0), (X0 + .42, y, .55), (X0 + .10, y, .95), (X0 - .45, y, .85), (X0 - .62, y, .1)], .055, bs)
    [antara((X0 + .42, .75, z), (X0 + .42, 1.55, z), .045, bs) for z in (-.8, -.4, 0)]
    _ban_renang(-2.35, 1.05, .02, .62, '#e2574c', '#fffaf0', (.05, .04, .3)); _ban_renang(2.35, 1.55, .0, .42, '#f3c02e', '#fffaf0', (-.05, .05, .8)); bola(.36, (4.35, -1.45, .06), mat('bola pantai', '#fffaf0', .3, lapis=.7), seg=40)
    for k, w in enumerate(('#e2574c', '#37a06b', '#2f62d9')): lembar(lambda i, j, k=k: (4.35 + .368 * sin(pi * j) * cos(2 * pi * (k + .5 * i) / 3), -1.45 + .368 * sin(pi * j) * sin(2 * pi * (k + .5 * i) / 3), .06 + .368 * cos(pi * j)), 12, 20, mat('juring bola' + w, w, .3, lapis=.7))
    _payung(-4.9, 5.0, 0, 1.75, '#e2574c'); _kursi_malas(-6.4, 4.75, '#2f8f8a', .12); _kursi_malas(-3.3, 4.75, '#2f8f8a', -.10); _payung(3.4, 5.1, 0, 1.75, '#f0b63c'); _kursi_malas(1.9, 4.8, '#e2725b', .10); _kursi_malas(4.9, 4.8, '#e2725b', -.12)
    for i in range(13): bola(.75 + .12 * sin(i * 2), (-13.5 + 2.25 * i, 8.2, .5), mat('semak%d' % (i % 2), ('#5f9a4a', '#74ad55')[i % 2], .9, benjol=1, frek=5, jarak=.15, ragam=.5, gelap='#3f7436'), (1.7, .9, .95), 36, goyang=.18)
    _kelapa(-9.2, 9.6, 0, 5.4, .6, 1.0); _kelapa(9.0, 9.8, 0, 5.2, -.6, 1.0); _padang(z=-1.7); kubus((160, 60, .2), (0, 38.6, -.16), mat('rumput kolam', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
    _cerah((.42, .50, -.80), 3.2); kamera((-.45, -11.6, 9.6), (-.45, .62, -.2), 33); return dict(terang=.05)

def _sawi(T, w, nama, b=1, u=.42, tegak=.55, n=9, keriting=0):
    """Banyak rumpun sayur daun dalam satu jala. T: [(x, y, z)]."""
    a = _acak(b); P, F = [], []
    for x, y, z in T:
        for k in range(n):
            q = 2 * pi * k / n + a.uniform(-.25, .25); dl = (k % 3) / 3; L = u * a.uniform(.85, 1.15) * (1 - .30 * dl); e = tegak + .55 * dl; c, s = cos(q), sin(q); d = len(P); N = 6
            for i in range(N + 1):
                t = i / N; r = L * (t * cos(e) + .18 * t * t); h = L * (t * sin(e) + .22 * sin(pi * t) - .30 * t * t * (1 - dl)); l = .42 * L * (sin(pi * min(1, .10 + .90 * t ** .8)) ** .7 if t > .28 else .16)
                for s_ in (-1, 0, 1): g = keriting * u * sin(9 * t + 3 * s_ + k) * abs(s_); P.append((x + r * c - s_ * l * s, y + r * s + s_ * l * c, z + .02 + h + .05 * L * abs(s_) + g))
            F += [(d + 3 * i + j, d + 3 * i + j + 1, d + 3 * i + j + 4, d + 3 * i + j + 3) for i in range(N) for j in (0, 1)]
    return jala(nama, P, F, mat(nama, w, .55, lapis=.15, ragam=.35, gelap=campur(w, '#0f2a0f', .4), frek=5, sss=.05))
def _tomat(T, b=1, t=1.0):
    """Tanaman tomat berajir: tiang bambu, daun rimbun, dan buah merah."""
    a = _acak(b); aj = mat('ajir', '#d9b878', .8); D, B = [], []
    for x, y, z in T:
        antara((x, y, z), (x, y, z + t * 1.12), .025, aj, seg=8)
        for k in range(26): q, h = a.uniform(0, 6.283), a.uniform(.18, .98) * t; r = (.14 + .15 * sin(pi * h / t)) * a.uniform(.5, 1); D.append((x + r * cos(q), y + r * sin(q), z + h, a.uniform(.055, .095)))
        for k in range(6): q, h = a.uniform(pi * 1.05, pi * 1.95), a.uniform(.25, .85) * t; B.append((x + .27 * cos(q), y + .27 * sin(q), z + h, .062))
    _butiran(D, mat('daun tomat', '#3f8f3c', .7, ragam=.4, gelap='#24602a', frek=6), 'daun tomat', 1, (1.35, 1.0, .55)); _butiran(B, mat('buah tomat', '#e2362c', .25, lapis=.8, pijar=.05), 'tomat', 2)
def _bunga(T, b=1):
    """Marigold: rumpun hijau berbunga jingga."""
    a = _acak(b); D, B = [], []
    for x, y, z in T:
        for k in range(16): q, r = a.uniform(0, 6.283), .30 * a.random() ** .5; D.append((x + r * cos(q), y + r * sin(q), z + a.uniform(.06, .26), a.uniform(.06, .10)))
        for k in range(6): q = 2 * pi * k / 6 + a.uniform(-.2, .2); r = .23 if k else 0; B.append((x + r * cos(q), y + r * sin(q), z + a.uniform(.34, .42), .10))
    _butiran(D, mat('daun marigold', '#4f9a42', .7, ragam=.4, gelap='#2d6b2c', frek=6), 'daun', 1, (1.3, 1, .6)); _butiran(B, mat('marigold', '#f7931e', .7, benjol=.9, frek=24, jarak=.03, pijar=.06), 'marigold', 2, (1, 1, .72))
def _bedeng(x0, x1, y0, y1, w='#8a5a38', bingkai=True, z=.16):
    """Bedeng tanah berbingkai papan."""
    kubus((x1 - x0, y1 - y0, z), ((x0 + x1) / 2, (y0 + y1) / 2, z / 2), mat('tanah bedeng', w, .95, benjol=.9, frek=9, jarak=.05, ragam=.4, gelap='#5f3b22', frek2=3), .05)
    if bingkai: k = kayu('papan bedeng', '#d9a566', '#a9743f', .8, 'X', .6, .1); [kubus((x1 - x0 + .1, .07, z + .10), ((x0 + x1) / 2, y, z / 2 + .02), k, .02) for y in (y0, y1)]; q = kayu('papan bedeng y', '#d9a566', '#a9743f', .8, 'Y', .6, .1); [kubus((.07, y1 - y0 + .1, z + .10), (x, (y0 + y1) / 2, z / 2 + .02), q, .02) for x in (x0, x1)]
def al7s_kebun():
    """Kebun persegi (sawi) yang diperlebar 4 m ke kanan (tomat) dan 2 m ke depan (selada merah); di pojoknya 4 x 2 petak marigold."""
    q = 1.0; X0, X1, X2 = -5.25, .75, 4.85; Y2, Y1, Y0 = 4.05, -1.95, -4.05; u = .10
    for a, b, c, d in ((X0, X1 - u, Y1 + u, Y2), (X1 + u, X2 + u, Y1 + u, Y2), (X0, X1 - u, Y0 - u, Y1 - u), (X1 + u, X2 + u, Y0 - u, Y1 - u)): _bedeng(a, b, c, d)
    sx = lambda a, b, n: [a + (b - a) * (i + .5) / n for i in range(n)]
    _sawi([(x, y, .16) for x in sx(X0, X1 - u, 6) for y in sx(Y1 + u, Y2, 6)], '#6fbf3f', 'sawi', 2, .50, .60); _tomat([(x, y, .16) for x in sx(X1 + u, X2 + u, 4) for y in sx(Y1 + u, Y2, 6)], 3, .92); _sawi([(x, y, .16) for x in sx(X0, X1 - u, 6) for y in sx(Y0 - u, Y1 - u, 2)], '#a8324f', 'selada merah', 5, .46, .55, 10, .05); _bunga([(x, y, .16) for x in sx(X1 + u, X2 + u, 4) for y in sx(Y0 - u, Y1 - u, 2)], 4)
    # jalan tanah, pagar bambu, rumah, gembor
    kubus((30, 24, .2), (0, 2.5, -.12), mat('tanah kebun', '#a3c46a', .95, ragam=.4, gelap='#7fa34a', frek=1.4, benjol=.4, frek2=.8), 0); _padang(z=-.22); rumput(-13, -6.2, -7, 9, 7000, mat('rumput kebun', '#8cc052', .9, ragam=.4, gelap='#4f8a30', frek=2), (.12, .30), -.02, .03); rumput(5.9, 13, -7, 9, 7000, mat('rumput kebun', '#8cc052', .9, ragam=.4, gelap='#4f8a30', frek=2), (.12, .30), -.02, .03)
    bm = kayu('bambu pagar', '#d6bb72', '#a98b45', 1, 'Z', .5, .25); br = kayu('bambu pagar x', '#d6bb72', '#a98b45', 1, 'X', .5, .25); [antara((-12 + .62 * i, 5.6, -.05), (-12 + .62 * i, 5.6, 1.15 + .06 * sin(i * 2.3)), .055, bm, seg=10) for i in range(40)]; [antara((-12.2, 5.55, z), (12.6, 5.55, z), .05, br, seg=10) for z in (.38, .88)]
    with Kumpul() as g: gm = mat('gembor', '#2f8f8a', .35, lapis=.6); bubut([(0, 0), (.42, 0), (.45, .04), (.40, .72), (.30, .78), (0, .78)], gm); antara((.36, 0, .22), (1.0, 0, .82), .06, gm); silinder(.15, .08, (1.02, 0, .82), gm, .02, (0, .8, 0)); pipa([(-.38, 0, .18), (-.72, 0, .42), (-.55, 0, .92), (-.05, 0, 1.02), (.28, 0, .74)], .045, gm)
    induk(g.isi, (6.35, -2.9, -.02), (0, 0, 2.6), 1.15)
    rumah(-6.5, 14, 0, 8, 5, 3.6, '#f6e3b8', '#c25d3c'); [pohon(x, y, 0, s_) for x, y, s_ in ((2.5, 13, 1.7), (10.5, 12, 2.0), (-14.5, 13, 2.0))]; _awan(9, 60, 15, 2.6, 3)
    _cerah((.45, .50, -.74), 3.2); kamera((-.15, -12.0, 9.9), (-.15, .22, 0), 33.5); return dict(terang=.05)

# ---------- pembuka 6 sampai 9 ----------
def _kawung(l, n, z=0, dasar='#5a3320', isi='#f3e2bd', titik_='#c98a3f'):
    """Kain batik kawung persegi bersisi l dengan n x n bunga; rebah di bidang xy, berpusat di titik asal."""
    kubus((l, l, .03), (0, 0, z), mat('batik dasar' + dasar, dasar, .85, benjol=.2, frek=60, jarak=.004), .005); u = l / n; P, F, Q, G = [], [], [], []
    for i in range(n):
        for j in range(n):
            cx, cy = -l / 2 + u * (i + .5), -l / 2 + u * (j + .5)
            for k in range(4):
                a = pi / 4 + k * pi / 2; ox, oy = cx + .345 * u * cos(a), cy + .345 * u * sin(a); d = len(P); P += [(ox + .275 * u * cos(t) * cos(a) - .165 * u * sin(t) * sin(a), oy + .275 * u * cos(t) * sin(a) + .165 * u * sin(t) * cos(a), z + .019) for t in [2 * pi * m / 20 for m in range(20)]]; F.append(tuple(range(d, d + 20)))
                d = len(Q); Q += [(ox + .15 * u * cos(t) * cos(a) - .045 * u * sin(t) * sin(a), oy + .15 * u * cos(t) * sin(a) + .045 * u * sin(t) * cos(a), z + .022) for t in [2 * pi * m / 12 for m in range(12)]]; G.append(tuple(range(d, d + 12)))
            d = len(Q); Q += [(cx + .055 * u * cos(t), cy + .055 * u * sin(t), z + .022) for t in [2 * pi * m / 12 for m in range(12)]]; G.append(tuple(range(d, d + 12)))
    jala('kawung', P, F, mat('batik isi' + isi, isi, .85), halus=False); jala('isen', Q, G, mat('batik titik' + titik_, titik_, .85), halus=False)
def al7s_bingkai():
    """Meja tukang bingkai. Batik persegi sudah terpasang di bingkai kayu; penggaris menunjukkan lebar bingkainya 3 cm. 1 cm = .30 satuan."""
    q = .30; l, b = 4.7, 3 * q
    with Kumpul() as g:
        _kawung(l, 6, .10); k = kayu('bingkai jati', '#b9763a', '#7d4a22', .9, 'X', .32, .5); ky = kayu('bingkai jati y', '#b9763a', '#7d4a22', .9, 'Y', .32, .5); m = l / 2
        for s_ in (-1, 1):
            for tegak in (0, 1): P = [(-m, 0), (m, 0), (m + b, b), (-m - b, b)]; P = [(x, s_ * (m + y)) for x, y in P][::s_]; P = [(y, x) for x, y in P][::-1] if tegak else P; lempeng(P, .30, ky if tegak else k, (0, 0, .17), tumpul=.05)
        em = mat('lis emas', '#e3b04a', .25, logam=1); [kubus(u, (x, y, .30), em, .015) for u, x, y in (((l + .10, .07, .07), 0, m + .03), ((l + .10, .07, .07), 0, -m - .03), ((.07, l + .10, .07), m + .03, 0), ((.07, l + .10, .07), -m - .03, 0))]
        # penggaris melintang di sisi kanan, titik nolnya di tepi batik
        x0 = m; kubus((6.6 * q, .74, .05), (x0 + 3.0 * q, -.55, .39), mat('penggaris bingkai', '#ffe27a', .2, lapis=.8, pijar=.12), .02); ht = mat('garis hitam', TINTA, .6)
        for i in range(0, 61): h = .30 if i % 10 == 0 else .20 if i % 5 == 0 else .12; kubus((.016 if i % 10 else .03, h, .008), (x0 + i * q / 10, -.55 + .37 - h / 2, .42), ht, 0)
        for i in range(7): _tulis(str(i), .25, x0 + i * q, -.77, .42, '#d9322a')
    induk(g.isi, (-1.35, .15, 0), (0, 0, .0))
    # potongan bingkai, gergaji, lem kayu, pensil, paku
    kd = kayu('kayu mentah', '#d9a566', '#a9743f', .9, 'Y', .5, .25); [kubus((.62, 5.4 - .5 * i, .26), (4.15 + .80 * i, .9 - .25 * i, .14), kd, .04, (0, 0, -.05 * i)) for i in range(3)]
    with Kumpul() as g: bl = mat('bilah gergaji', '#cfd5de', .2, logam=1); kubus((4.0, .03, .62), (0, 0, .5), bl, .005); jala('gigi gergaji', [(-2.0 + .1 * i, 0, .19 - (.07 if i % 2 else 0)) for i in range(41)] + [(-2.0 + .1 * i, 0, .24) for i in range(41)], [(i, i + 1, 42 + i, 41 + i) for i in range(40)], bl, halus=False); kubus((3.9, .12, .14), (.05, 0, .83), mat('punggung gergaji', '#c9a04a', .3, logam=1), .03); pipa([(2.0, 0, .30), (2.35, 0, .05), (2.75, 0, .15), (2.80, 0, .62), (2.45, 0, .92), (2.0, 0, .86)], .16, kayu('gagang gergaji', '#9a5a2c', '#6b3a1a', 1, 'X'), siklik=True)
    induk(g.isi, (-1.6, 3.95, .06), (-pi / 2 + .02, 0, .06))
    bt = mat('botol lem kayu', '#f3c02e', .35, lapis=.6); bubut([(0, 0), (.50, 0), (.55, .05), (.55, 1.35), (.40, 1.65), (.20, 1.75), (0, 1.75)], bt, (3.35, 3.95, 0)); bubut([(.22, 1.72), (.22, 1.95), (.06, 2.35), (0, 2.35)], mat('tutup lem kayu', '#d9493a', .4), (3.35, 3.95, 0)); bubut([(.56, .40), (.56, 1.20)], mat('label lem kayu', '#fffaf0', .6), (3.35, 3.95, 0), -pi / 2 - 1.1, -pi / 2 + 1.1, 32, tutup=False)
    antara((-5.6, -2.0, .10), (-5.0, .6, .10), .10, mat('pensil bingkai', '#e2574c', .4, lapis=.4), seg=6); antara((-5.0, .6, .10), (-4.92, .95, .10), .10, mat('kayu pensil', '#e8c896', .7), .015, 6); a = _acak(4)
    for i in range(9): x, y, t = 3.0 + a.uniform(0, 1.0), -2.75 + a.uniform(-.35, .35), a.uniform(0, 6.28); antara((x, y, .04), (x + .34 * cos(t), y + .34 * sin(t), .04), .022, mat('paku kecil', '#aeb6c4', .25, logam=1), seg=10); silinder(.055, .02, (x, y, .03), mat('paku kecil', '#aeb6c4', .25, logam=1), .004, (0, pi / 2, t))
    sr = mat('serutan', '#ecc993', .7, sss=.1); [pipa([(x + .16 * cos(t) * (1 - .05 * t), y + .16 * sin(t) * (1 - .05 * t), .06 + .03 * t) for t in [.5 * j for j in range(18)]], .035, sr) for x, y in ((5.6, -2.5), (4.9, -3.0), (-5.0, 3.2))]
    kubus((44, 28, .4), (0, 5, -.2), kayu('meja tukang', '#a8754a', '#74492a', .5, 'X', .5, .2), .05); langit([(-1, '#b8a88f'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-7, 4, 9), 1250, 3.0, '#ffefd4', (0, 0, 0)); lampu((7, -5, 8), 340, 5, '#dbe8ff', (0, 0, 0)); kamera((.35, -8.0, 9.4), (.35, .32, 0), 34.5); return dict(terang=.06)

def _balok_x(x, y, z=0, rot=0, l=3.3, w=1.0): kubus((l, w, w), (x, y, z + w / 2), kayu('balok biru', '#4b72ee', '#3557cf', .8, 'X', .38, .4), .09, (0, 0, rot), 5)
def _kubus_1(x, y, z=0, rot=0, w=1.0): kubus((w, w, w), (x, y, z + w / 2), kayu('kubus jingga', '#f6a14a', '#de8024', 1.2, 'X', .38, .4), .09, (0, 0, rot), 5)
def al7s_balok():
    """Karpet kamar anak. Empat balok panjang biru dan delapan kubus jingga berserakan di depan nampan kayu yang kosong."""
    for x, y, r in ((-5.0, .75, .30), (-3.55, -1.25, -.22), (-4.45, -3.05, .08), (-1.1, .55, -.55)): _balok_x(x, y, .06, r)
    for x, y, r in ((.05, -1.55, .3), (1.55, -.75, -.4), (1.25, -2.65, .1), (2.95, -1.75, .7), (-1.25, -2.75, .5), (3.15, .05, .2), (4.55, -2.85, -.3), (4.85, -.95, .45)): _kubus_1(x, y, .06, r)
    # karpet bulat bergaris, nampan kosong, boneka beruang, kereta mainan
    for i, (r, w) in enumerate(((8.2, '#f3e2bd'), (7.0, '#7fc1b4'), (5.7, '#f3e2bd'), (4.3, '#f0b8a0'), (2.8, '#f3e2bd'))): silinder(r, .04, (-.3, -.6, .0 + .008 * i), mat('karpet%d' % i, w, .95, benjol=.8, frek=70, jarak=.012), .015, seg=128)
    with Kumpul() as g: kb = kayu('nampan mainan', '#e6bb82', '#c4925a', .8, 'X', .45, .3); kubus((5.4, 3.0, .12), (0, 0, .06), kb, .04); [kubus(u, p, kb, .05) for u, p in (((5.6, .16, .5), (0, 1.5, .25)), ((5.6, .16, .5), (0, -1.5, .25)), ((.16, 3.1, .5), (2.75, 0, .25)), ((.16, 3.1, .5), (-2.75, 0, .25)))]
    induk(g.isi, (3.6, 3.15, .06), (0, 0, -.08))
    br, pt = mat('beruang', '#b9783f', .95, benjol=.9, frek=30, jarak=.03), mat('moncong', '#e8c79a', .95, benjol=.7, frek=30, jarak=.02); O = V((-3.4, 4.3, 0))
    for p, r, s_ in (((0, 0, 1.0), 1.0, (1, .9, 1.05)), ((0, -.05, 2.45), .80, (1.05, 1, .95)), ((-.62, 0, 3.05), .30, (1, .6, 1)), ((.62, 0, 3.05), .30, (1, .6, 1)), ((-.80, -.75, .35), .42, (1, 1.35, 1)), ((.80, -.75, .35), .42, (1, 1.35, 1)), ((-.98, -.25, 1.35), .32, (1, 1, 1.6)), ((.98, -.25, 1.35), .32, (1, 1, 1.6))): bola(r, O + V(p), br, s_, 40, goyang=.04)
    bola(.36, O + V((0, -.72, 2.28)), pt, (1.1, .8, .85), 32); bola(.10, O + V((0, -1.02, 2.40)), mat('hidung beruang', '#2a1a14', .3), (1.3, .8, .9), 20); [bola(.075, O + V((s_ * .30, -.75, 2.66)), mat('mata beruang', '#1c1512', .15, lapis=1), seg=20) for s_ in (-1, 1)]; bola(.62, O + V((0, -.42, 1.0)), pt, (1, .85, 1.1), 32); pipa([(O.x - .5, O.y - .55, 1.78), (O.x, O.y - .80, 1.70), (O.x + .5, O.y - .55, 1.78)], .11, mat('dasi beruang', '#e2574c', .8))
    kubus((60, 40, .3), (0, 6, -.17), kayu('lantai kamar', '#d9a978', '#b07f4c', .5, 'X', .4, .3), 0); [kubus((60, .04, .01), (0, -8 + 1.5 * i, -.018), mat('celah lantai', '#8a5f36', .9), 0) for i in range(14)]; kubus((60, .3, 14), (0, 8.4, 7), mat('dinding kamar', '#a9d3dc', .95), 0); kubus((60, .12, .7), (0, 8.2, .33), mat('lis kamar', '#fffaf0', .5), .04)
    rk = kayu('rak kamar', '#fdf6e6', '#ece0c6', 1, 'X'); kubus((5.2, 1.5, 2.6), (1.2, 7.4, 1.3), rk, .06); [kubus((1.5, .2, 1.9), (1.2 + 1.65 * i, 6.72, 1.3), mat('kotak rak%d' % i, w, .8), .08) for i, w in enumerate(('#f0b63c', '#e2725b', '#37a06b'), -1)]
    _ruang(1150); kamera((-.35, -11.6, 7.6), (-.35, .35, .55), 32); return dict(terang=.07)

def al7s_mesin():
    """Mesin angka mainan di meja kerja. Papannya bertuliskan x kuadrat + 2x. Bola bernomor -5 siap masuk ke corong; bola keluarannya masih bertanda tanya."""
    b, t, ks = mat('badan mesin', '#2f8f8a', .35, lapis=.7), mat('tepi mesin', '#1f6a66', .4, lapis=.5), mat('kuningan mesin', '#e0a93a', .22, logam=1)
    kubus((6.4, 2.5, 3.6), (0, .6, 1.95), b, .32, seg=6); kubus((6.7, 2.7, .34), (0, .6, .17), t, .10); kubus((6.7, 2.7, .30), (0, .6, 3.72), t, .10)
    # papan aturan, lampu, tuas, roda gigi
    kubus((3.9, .12, 1.35), (-.35, -.70, 2.55), ks, .10); kubus((3.6, .10, 1.08), (-.35, -.76, 2.55), mat('papan aturan', '#12283a', .2, lapis=1), .06); _angka('x² + 2x', .92, (-.35, -.83, 2.52), '#ffe27a')
    for i, w in enumerate(('#e2574c', '#ffd23c', '#5fd08a')): bola(.17, (-1.75 + .55 * i, -.72, 1.35), mat('lampu mesin' + w, w, .2, lapis=1, pijar=.6), seg=28); bubut([(.17, 0), (.24, 0), (.24, .08), (.17, .08)], ks, (-1.75 + .55 * i, -.65, 1.35), rot=(pi / 2, 0, 0))
    for x, z, r, n, w in ((1.55, 1.30, .62, 14, '#ee8a24'), (2.52, 1.62, .44, 10, '#2f62d9')):
        P = []
        for i in range(n):
            a = 2 * pi * i / n; h = 2 * pi / n
            for f, u in ((-.28, .84), (-.16, 1.0), (.16, 1.0), (.28, .84)): P.append((r * u * cos(a + f * h), r * u * sin(a + f * h)))
        lempeng(P, .22, mat('gir mesin' + w, w, .35, lapis=.6), (x, -.78, z), (pi / 2, 0, 0), [lingkar(0, 0, r * .22)[::-1]], tumpul=.03); silinder(r * .26, .34, (x, -.62, z), ks, .03, (pi / 2, 0, 0))
    # corong masuk di kiri atas dan bolanya
    cr = mat('corong', '#ee8a24', .35, lapis=.7); bubut([(.52, 0), (.56, .02), (.60, .55), (1.28, 1.32), (1.36, 1.34), (1.36, 1.44), (1.22, 1.44), (.50, .60), (.46, .02)], cr, (-1.9, .6, 3.86)); bola(.70, (-1.9, .6, 5.85), mat('bola masuk', '#fbfbf6', .25, lapis=.8)); _angka('−5', .74, (-1.92, -.115, 5.86), BIRU)
    [pipa([(-1.9 + s_ * 1.02, .4, 5.1 + .16 * k), (-1.9 + s_ * (1.14 + .05 * k), .4, 5.42 + .16 * k)], .035, mat('garis gerak', '#fffaf0', .5, pijar=.5)) for s_ in (-1, 1) for k in (0, 2)]
    # saluran keluar di kanan dan mangkuknya
    pl = mat('pipa keluar', '#d9493a', .35, lapis=.7); pipa([(3.0, .5, 1.35), (3.9, .5, 1.35), (4.55, .5, 1.05), (4.75, .5, .85)], .60, pl); bubut([(.60, -.10), (.74, -.10), (.74, .16), (.60, .16)], ks, (4.72, .5, .90), rot=(0, 2.45, 0)); kubus((2.6, 2.2, .12), (5.95, -.35, .06), kayu('nampan mesin', '#d9a566', '#a9743f', .9, 'X'), .04); [kubus(u, p, kayu('nampan mesin', '#d9a566', '#a9743f', .9, 'X'), .04) for u, p in (((2.7, .12, .4), (5.95, .75, .2)), ((2.7, .12, .4), (5.95, -1.45, .2)), ((.12, 2.2, .4), (7.25, -.35, .2)))]
    bola(.70, (6.05, -.45, .82), mat('bola masuk', '#fbfbf6', .25, lapis=.8)); _angka('?', .84, (6.05, -1.165, .85), JINGGA)
    # tuas dan cerobong
    antara((-3.2, .3, 1.9), (-4.05, .3, 2.75), .09, ks); bola(.27, (-4.15, .3, 2.88), mat('kepala tuas', '#e2574c', .3, lapis=.8), seg=32); silinder(.36, .22, (-3.2, .3, 1.9), ks, .04, (0, -pi / 2, 0)); bubut([(.26, 0), (.30, 0), (.30, 1.1), (.42, 1.14), (.42, 1.3), (.24, 1.3)], ks, (1.9, .9, 3.85)); [bola(r, (x, .9, z), mat('asap mesin', '#ffffff', 1, sss=.3, pijar=.3), (1.1, .9, .9), 28, goyang=.12) for x, z, r in ((1.95, 5.55, .26), (2.25, 6.05, .36), (2.05, 6.65, .46))]
    # bola bernomor lain, obeng, kertas rancangan
    for x, y, n in ((-5.15, -.35, '3'), (-4.55, -1.6, '0'), (-5.75, -1.75, '−2')): bola(.52, (x, y, .52), mat('bola masuk', '#fbfbf6', .25, lapis=.8)); _angka(n, .56, (x - .02, y - .53, .54), BIRU)
    kubus((3.0, 2.0, .02), (-1.1, -2.35, .02), mat('kertas mesin', '#dbeafc', .8), .005, (0, 0, .08)); s = mat('garis mesin', '#3f6fc2', .7); [antara((-1.1 + a, -2.35 + c, .045), (-1.1 + d, -2.35 + e, .045), .016, s) for a, c, d, e in ((-.8, -.5, .8, -.5), (.8, -.5, .8, .45), (.8, .45, -.8, .45), (-.8, .45, -.8, -.5), (-.35, .45, -.55, .75), (.05, .45, .25, .75), (.8, -.2, 1.2, -.2))]
    antara((2.3, -2.6, .16), (3.3, -2.25, .16), .15, mat('gagang obeng', '#ffd23c', .4, lapis=.6), .10); antara((3.3, -2.25, .16), (4.35, -1.88, .13), .05, mat('batang obeng', '#cfd5de', .2, logam=1))
    kubus((44, 12.5, .4), (0, 1.6, -.2), kayu('meja mesin', '#c98d52', '#8f5c31', .5, 'X', .42, .3), .05); kubus((60, .3, 20), (0, 7.4, 8), mat('dinding mesin', '#f6d98f', .95), 0); pp = mat('papan lubang', '#e9c06c', .9)
    kubus((12.5, .16, 5.2), (.6, 7.15, 5.6), pp, .06); [silinder(.07, .02, (-5.2 + .8 * i, 7.06, 3.5 + .8 * j), mat('lubang papan', '#a97a34', .9), 0, (pi / 2, 0, 0), 16) for i in range(15) for j in range(6)]
    for x, z, l in ((4.2, 6.6, 1.8), (5.2, 6.6, 1.5)): antara((x, 6.95, z), (x, 6.95, z - l), .09, mat('batang obeng', '#cfd5de', .2, logam=1)); antara((x, 6.95, z), (x, 6.95, z + .7), .17, mat('gagang papan', '#e2574c', .5, lapis=.4), .13)
    _ruang(1150); kamera((.35, -13.2, 5.2), (.35, .2, 2.55), 30); return dict(terang=.07)

def al7s_sulap():
    """Meja sulap di panggung. Topi tinggi, tongkat, kartu bernomor yang tersebar, dan amplop tertutup berisi ramalan."""
    hp, pt = mat('topi sulap', '#22242e', .55, lapis=.25, benjol=.1, frek=60), mat('pita topi', '#d9322a', .45, lapis=.4)
    with Kumpul() as g: bubut([(1.02, .10), (1.75, .02), (1.86, .10), (1.80, .18), (1.10, .20), (1.06, .30), (1.02, 1.7), (1.18, 2.55), (1.10, 2.60), (.94, 1.7), (.98, .24)], hp); bubut([(1.075, .22), (1.055, .80)], pt, tutup=False); silinder(.98, .04, (0, 0, .22), mat('dalam topi', '#7a1620', .9), 0)
    induk(g.isi, (-4.25, 1.15, 0), (0, 0, 0), 1.12)
    # tongkat
    antara((-5.95, -2.05, .13), (-2.95, -1.40, .13), .12, mat('tongkat sulap', '#1c1e27', .3, lapis=.8)); [antara(p, r, .135, mat('ujung tongkat', '#fbfbf6', .3, lapis=.7)) for p, r in (((-6.44, -2.156, .13), (-5.90, -2.039, .13)), ((-3.00, -1.411, .13), (-2.46, -1.294, .13)))]
    # kartu 1 sampai 20 yang dikipas; hanya beberapa yang terlihat angkanya
    for i, n in enumerate((3, 8, 11, 14, 17, 20)):
        a = .72 - .288 * i; x, y = .75 - 3.2 * sin(a), -3.95 + 3.2 * cos(a)
        with Kumpul() as g: kubus((1.18, 1.72, .025), (0, 0, 0), mat('kartu sulap', '#fffdf6', .45, lapis=.4), .01); _tulis(str(n), .66, 0, .12, .016, BIRU if i % 2 else '#d9322a'); [kubus(u, p, mat('garis kartu', '#e0a93a', .5), 0) for u, p in (((1.0, .025, .004), (0, .74, .014)), ((1.0, .025, .004), (0, -.74, .014)), ((.025, 1.5, .004), (.49, 0, .014)), ((.025, 1.5, .004), (-.49, 0, .014)))]
        induk(g.isi, (x, y, .03 + .03 * i), (0, 0, a))
    # amplop ramalan berdiri di penyangga
    with Kumpul() as g: kubus((2.7, .10, 1.75), (0, 0, .95), mat('amplop ramalan', '#f6e0ae', .7), .03); jala('tutup amplop', [(-1.34, -.058, 1.80), (1.34, -.058, 1.80), (0, -.066, .85)], [(0, 1, 2)], mat('lipatan ramalan', '#e6c885', .8), halus=False); silinder(.30, .08, (0, -.07, .90), mat('segel lilin', '#c02a2a', .35, lapis=.5), .03, (pi / 2, 0, 0)); _angka('?', .40, (0, -.155, .91), '#ffe9c4'); [kubus((.16, .9, .5), (s_ * .9, .1, .1), kayu('penyangga amplop', '#8a5230', '#5a3320', 1, 'Y'), .04) for s_ in (-1, 1)]
    induk(g.isi, (3.75, .55, .0), (-.16, 0, -.14), 1.12)
    bubut([(0, 0), (.75, 0), (.78, .08), (.40, .30), (.62, .48), (.58, .52), (0, .40)], mat('dudukan kristal', '#e0a93a', .25, logam=1), (.55, 1.85, 0)); bola(.88, (.55, 1.85, 1.28), mat('bola kristal', '#a9c8ff', .04, lapis=1, pijar=.25, sss=.4)); bola(.22, (.24, 1.12, 1.62), mat('kilau kristal', '#ffffff', .1, pijar=1.2), (1.3, .5, 1), 20)
    # taplak beludru berbintang, tirai, lampu panggung
    kubus((15.6, 7.6, .3), (0, .1, -.16), mat('taplak sulap', '#3b2a78', .9, benjol=.3, frek=50, jarak=.008), .10); em = mat('bintang emas', '#f0c65a', .3, logam=.6, pijar=.15); kubus((15.7, .06, .16), (0, -3.72, -.10), em, .02)
    B = lambda r: [(r * (1 if i % 2 == 0 else .42) * cos(pi / 2 + pi * i / 5), r * (1 if i % 2 == 0 else .42) * sin(pi / 2 + pi * i / 5)) for i in range(10)]
    [lempeng(B(r), .02, em, (x, y, -.0), (0, 0, t), tumpul=.004) for x, y, r, t in ((-6.7, .4, .26, .2), (-1.7, .6, .20, .5), (2.4, -.9, .22, .1), (6.4, -1.5, .30, .4), (5.9, 1.9, .20, .7), (-2.0, 2.9, .24, .3), (-5.9, -2.9, .20, .6), (4.4, -2.7, .20, .2))]
    tr = mat('tirai sulap', '#a81f2c', .85, benjol=.1, frek=20); [lembar(lambda i, j, s_=s_: (s_ * (2.2 + 9.5 * i), 6.2 + .34 * sin(i * 62), -3 + 14 * j), 260, 4, tr, tebal=.05) for s_ in (-1, 1)]; kubus((60, .3, 26), (0, 9, 8), mat('latar panggung', '#2a1a4a', .95), 0)
    a = _acak(9)
    for i in range(34): bola(a.uniform(.03, .075), (a.uniform(-3.6, 3.6), 8.7, a.uniform(1.0, 7.0)), pijar('bintang latar', '#ffe9a8', 3), seg=10)
    langit([(-1, '#2a2140'), (0, '#8d7fb8'), (1, '#c9c3ea')], .45); lampu((-5, -6, 10), 1300, 2.2, '#fff0d8', (-1, 0, .5)); lampu((6, -5, 9), 700, 3, '#ffe2f0', (2, 0, .5)); lampu((0, 4, 10), 300, 4, '#b9c8ff', (0, 0, 1)); kamera((-.15, -11.6, 7.2), (-.15, .05, .85), 31.5); return dict(terang=.09)

# ---------- cerita: dari kata ke huruf ----------
def _tulisan(x0, x1, y, z, m, b=1, r=.016, putus=.18):
    """Baris tulisan tangan yang tidak bisa dibaca: coretan pendek dari kanan ke kiri."""
    a = _acak(b); x = x1
    while x > x0 + .1:
        l = min(x - x0, a.uniform(.18, .55)); n = max(5, int(l * 26)); t = z if callable(z) else (lambda q: z); pipa([(x - l * i / n, y + .045 * sin(i * 1.7 + b) * a.uniform(.3, 1.2) + (.05 if a.random() < .12 else 0), t(x - l * i / n)) for i in range(n + 1)], r, m); c = x - l * a.random(); a.random() < .6 and bola(r * 1.7, (c, y + a.choice((-.09, .10)), t(c)), m, (1, 1, .5), 8); x -= l + putus * a.uniform(.5, 1)
def _buku_terbuka(x, y, z, l, d, w='#f4e6c2', kulit='#7b3b2e', rot=0, isi=None):
    """Buku terbuka: dua halaman yang melengkung ke jilidnya. isi(sisi) menggambar di halaman, z = 0 di muka kertas."""
    with Kumpul() as g:
        kubus((l + .2, d + .2, .06), (0, 0, .03), mat('kulit buku' + kulit, kulit, .6, benjol=.2, frek=20), .03); k = mat('kertas buku' + w, w, .85, benjol=.15, frek=26, ragam=.15, gelap=campur(w, '#8a6a2f', .3), frek2=1.5)
        for s_ in (-1, 1):
            for t in range(4): lembar(lambda i, j, s_=s_, t=t: (s_ * i * (l / 2 - .02 * t), (j - .5) * (d - .03 * t), .07 + .05 * t + .20 * sin(pi * min(1, i * 1.15)) ** .8 * (1 - .55 * i)), 30, 2, k, tebal=.02)
        if isi: [isi(s_) for s_ in (-1, 1)]
    return induk(g.isi, (x, y, z), (0, 0, rot))
def al7s_cerita_bagdad():
    """Bagdad sekitar tahun 820. Seorang cendekiawan menulis buku hitungan; semuanya dengan kata, tanpa lambang."""
    jb, tn = '#2f6f8f', mat('tinta naskah', '#3b2616', .8)
    # meja rendah dan naskah
    km = kayu('meja naskah', '#8a5230', '#5a3320', .8, 'X', .4, .35); kubus((5.4, 2.5, .22), (.55, -.75, 1.05), km, .06); [kubus((.30, .30, 1.0), (.55 + a, -.75 + b, .5), km, .05) for a in (-2.4, 2.4) for b in (-.95, .95)]
    def muka(x): i = min(1, abs(x) / 1.79); return .235 + .20 * sin(pi * min(1, i * 1.15)) ** .8 * (1 - .55 * i)
    def isi(s_): [_tulisan(s_ * .92 - .70, s_ * .92 + .70, .72 - .235 * i, muka, tn, 11 * i + s_ + 3, .013) for i in range(7)]
    _buku_terbuka(.35, -.85, 1.16, 3.7, 2.1, rot=.0, isi=isi)
    # cendekiawan bersorban
    kl = '#b8794f'; _boneka((.95, 1.35, .85), (.80, 1.05, 2.42), [(-.05, -.62, 1.72), (1.75, .10, 1.45)], [(.1, .4, .15), (1.8, .5, .15)], -pi / 2 - .10, -pi / 2 - .12, .52, 1.72, jb, jb, rambut='#2a1d18', kulit=kl, panjang=True, sepatu=kl, topi=lambda u: (bola(.44 * u, (.30 * u, 0, -.50 * u), mat('janggut naskah', '#3a2a20', .85, benjol=.6, frek=9), (.62, .85, .85)), [pipa([((.60 - .05 * k) * u * cos(t), (.62 - .05 * k) * u * sin(t), (.36 + .15 * k + .05 * sin(t + k)) * u) for t in [2 * pi * i / 24 for i in range(24)]], .15 * u, mat('sorban', '#fbf6e6', .85, benjol=.3, frek=20), siklik=True) for k in range(4)], bola(.42 * u, (0, 0, .72 * u), mat('sorban', '#fbf6e6', .85, benjol=.3, frek=20), (1, 1, .7))))
    bubut([(0, 2.62), (.40, 2.58), (.62, 2.25), (1.0, 1.35), (1.55, .30), (1.62, .10), (1.5, .04)], mat('jubah naskah', jb, .85, benjol=.3, frek=8, ragam=.2, gelap='#1f4c63'), (.95, 1.55, 0), seg=60).scale = (1.05, .82, .93); antara((-.05, -.62, 1.74), (-.45, -.98, 2.35), .035, mat('qalam', '#c9a45c', .7), .015); antara((-.05, -.62, 1.74), (.03, -.70, 1.46), .03, mat('qalam', '#c9a45c', .7), .008)
    # tempat tinta, pelita, gulungan
    ku = mat('kuningan naskah', '#d9a441', .25, logam=1); bubut([(0, 0), (.24, 0), (.30, .06), (.30, .30), (.16, .38), (.16, .46), (.21, .48), (.11, .48), (.11, .38), (0, .36)], ku, (2.72, -.35, 1.16)); bubut([(0, 0), (.34, 0), (.12, .10), (.09, .60), (.34, .72), (.38, .82), (0, .76)], ku, (-1.75, -.10, 1.16)); bola(.10, (-1.75, -.20, 2.12), pijar('api pelita', '#ffcf6a', 14), (.8, .8, 1.7), 16); titik((-1.75, -.3, 2.3), 70, '#ffb765', .12)
    for i, (x, y, w) in enumerate(((-4.0, -1.25, '#ecd9a4'), (-3.75, -1.75, '#e0c98c'), (-3.9, -1.48, '#f1e2b6'))): z = .22 + (.36 if i == 2 else 0); antara((x - .95, y, z), (x + .95, y + .22, z), .20, mat('gulungan naskah%d' % i, w, .9, benjol=.3, frek=20)); pipa([(x + .20 * cos(t), y + .11 + .21 * cos(t) * 0 + .215 * sin(t), z + .215 * cos(t)) for t in [2 * pi * j / 16 for j in range(16)]], .025, mat('pita gulungan', '#c0392b', .7), siklik=True)
    # karpet, dinding, jendela lengkung dengan kota, rak buku
    kubus((11.5, 6.6, .06), (.2, -.1, .0), mat('karpet naskah', '#a8322f', .95, benjol=.7, frek=60, jarak=.012), .02); [kubus(u, p, mat('lis karpet', '#e8c06a', .95, benjol=.7, frek=60, jarak=.012), .01) for u, p in (((11.1, .22, .08), (.2, -3.0, .0)), ((11.1, .22, .08), (.2, 2.8, .0)))]; [lempeng([(0, .34), (.24, 0), (0, -.34), (-.24, 0)], .02, mat('motif karpet%d' % (i % 2), ('#2f6f8f', '#e8c06a')[i % 2], .95), (-5.0 + .8 * i, -2.55, .04), tumpul=.004) for i in range(14)]
    kubus((60, 40, .2), (0, 6, -.13), mat('lantai naskah', '#d9b98a', .7, ragam=.2, gelap='#c09c68', frek=2), 0); dd = mat('dinding naskah', '#ecd3a4', .95, benjol=.2, frek=5, ragam=.15, gelap='#d9b97f'); Y = 4.6
    def lengkung(x, l, t0, t1, n=24): return [(x - l, t0), (x + l, t0), (x + l, t1)] + [(x + l * (1 - 2 * k / n) if k < n else x - l, t1 + l * 1.12 * sin(pi * k / n) ** .8) for k in range(1, n)] + [(x - l, t1)]
    J = lengkung(-3.0, 1.35, 1.9, 4.3); lempeng([(-16, -.1), (16, -.1), (16, 12), (-16, 12)], .5, dd, (0, Y, 0), (pi / 2, 0, 0), [J[::-1]], tumpul=.02); lempeng(lengkung(-3.0, 1.62, 1.65, 4.3), .16, mat('kusen naskah', '#2f8f8a', .5, lapis=.4), (0, Y - .28, 0), (pi / 2, 0, 0), [J[::-1]], tumpul=.03)
    kt = mat('rumah bagdad', '#e6c48a', .95)
    for x, y, l, t in ((-9.5, 22, 4, 3.6), (-6.0, 24, 3.4, 4.6), (-2.5, 26, 4.2, 3.8), (-12.5, 26, 4, 5.0)): kubus((l, 3, t), (x, y, t / 2 - .4), kt, .05); [kubus((.4, .1, .7), (x + a, y - 1.53, t * .5), mat('jendela bagdad', '#8a6236', .9), .02) for a in (-.9, .1, 1.1)]
    bubut([(1.9, 0), (2.0, .3), (1.95, 1.0), (1.4, 2.0), (.5, 2.75), (.08, 3.1), (0, 3.4)], mat('kubah bagdad', '#2f9a94', .35, lapis=.6), (-7.0, 30, 5.0)); kubus((4.6, 4, 5.4), (-7.0, 30, 2.4), kt, .05); bubut([(.55, 0), (.50, 7.6), (.85, 7.7), (.85, 8.2), (.4, 8.3), (.4, 9.3), (0, 10.2)], kt, (-3.6, 29, 0)); _kelapa(-9.2, 17, 0, 4.6, .4, 1.0); _kelapa(-4.0, 18, 0, 4.0, -.4, .9)
    rk = kayu('rak naskah', '#9a5f35', '#6b3d20', 1, 'X'); [kubus((4.4, .9, .14), (4.3, 4.0, z), rk, .03) for z in (1.9, 3.35, 4.8)]; [kubus((.14, .9, 5.0), (4.3 + s_ * 2.2, 4.0, 2.5), rk, .03) for s_ in (-1, 1)]; a = _acak(5)
    for z in (1.97, 3.42):
        x = 2.35
        while x < 6.1: l, t = a.uniform(.20, .38), a.uniform(.80, 1.12); kubus((l, .68, t), (x + l / 2, 3.9, z + t / 2), mat('buku naskah%d' % a.randrange(6), a.choice(('#7b3b2e', '#2f6f5f', '#9a6a2c', '#4a4f7a', '#8f2f2f', '#5a4632')), .7), .03, (0, 0, 0)); x += l + .02
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (.2, '#bfe2f7'), (1, '#6fb0ea')], .55, ([(-1, '#d8c9a8'), (0, '#fdeecb'), (.15, '#a9d8f6'), (1, '#4a94de')], 1.0)); lampu((-6, -7, 8), 1050, 3.2, '#ffe9c4', (.5, 0, 1.4)); lampu((7, -6, 7), 300, 5, '#dbe8ff', (0, 0, 1.4)); lampu((-3, 9, 7), 500, 3, '#fff3d8', (0, 0, 1)); kamera((.05, -10.6, 4.7), (.05, .55, 2.25), 34); return dict(terang=.08)

def al7s_cerita_tours():
    """Tours, Prancis, 1591. Meja kerja dengan pena bulu; di kertasnya huruf A dan E untuk yang dicari, B dan D untuk yang diketahui."""
    kubus((40, 24, .4), (0, 5, -.2), kayu('meja tours', '#7a4a2a', '#4a2a17', .5, 'X', .4, .4), .05); kt = mat('kertas tours', '#f3e6c4', .85, benjol=.2, frek=20, ragam=.2, gelap='#dfcc9c', frek2=1.2); lembar(lambda i, j: ((i - .5) * 5.4, (j - .5) * 4.3, .04 + .16 * max(0, abs(i - .5) * 2 - .72) ** 1.5 * (1 if i > .5 else .4)), 40, 10, kt, (-.55, -.35, 0), (0, 0, .06), tebal=.02)
    t = '#3a2415'; T = lambda s, u, x, y: _tulis(s, u, -.55 + x * cos(.06) - y * sin(.06), -.35 + x * sin(.06) + y * cos(.06), .075, t, .06)
    T('A   E', 1.25, 0, 1.00); T('B   D', 1.25, 0, -.98); m = mat('tinta tours', t, .8); [pipa([(-.55 + x * cos(.06) - y * sin(.06), -.35 + x * sin(.06) + y * cos(.06), .07) for x, y in [(-2.1 + 4.2 * i / 24, y0 + .025 * sin(i * 1.3)) for i in range(25)]], .018, m) for y0 in (.12, .02)]
    [_tulisan(-1.85, .95, -.02 + y, .072, m, 7 + k, .012) for k, y in enumerate((-1.95, 1.62))]
    # pena bulu di tempat tinta
    bubut([(0, 0), (.48, 0), (.54, .06), (.56, .50), (.30, .72), (.28, .80), (.34, .84), (.20, .84), (.20, .70), (0, .68)], mat('tempat tinta', '#2a4a6a', .15, lapis=1), (3.35, .85, 0)); P0, P1 = V((3.35, .85, .55)), V((4.65, 1.75, 4.3)); d = (P1 - P0); n = d.cross(V((0, 1, 0))).normalized(); antara(P0, P0 + d * .98, .035, mat('tulang bulu', '#f7f1df', .5), .012)
    lembar(lambda i, j: tuple(P0 + d * (.26 + .74 * j) + n * ((i - .5) * 2) * (.42 * sin(pi * min(1, .06 + j * .94)) ** .55) * (.62 if i < .5 else 1) + V((0, -.05 * (i - .5) ** 2 + .06 * sin(j * 5), .10 * abs(i - .5)))), 14, 60, mat('helai bulu', '#fbf8ef', .8, benjol=.8, frek=34, jarak=.03, ragam=.15, gelap='#c9c4b4', frek2=8), tebal=.01)
    # lilin, segel, buku, surat
    bubut([(0, 0), (.95, 0), (1.0, .08), (.60, .14), (.30, .22), (.30, .50), (.42, .55), (.42, .62), (0, .60)], mat('dudukan lilin', '#d9a441', .25, logam=1), (-4.25, 1.75, 0)); bubut([(.27, 0), (.27, 1.55), (.20, 1.62), (0, 1.58)], mat('lilin tours', '#f7ecd2', .5, sss=.5), (-4.25, 1.75, .58)); bola(.13, (-4.25, 1.72, 2.42), pijar('api lilin', '#ffcf6a', 16), (.8, .8, 1.9), 16); titik((-4.25, 1.4, 2.6), 90, '#ffb765', .12)
    for i, (w, l) in enumerate((('#7b3b2e', 3.0), ('#2f5f4f', 2.8), ('#8a6a2c', 2.5))): kubus((l, 2.0, .46), (3.2 + .06 * i, 3.55, .24 + .48 * i), mat('buku tours' + w, w, .6, benjol=.2, frek=18), .06, (0, 0, .10 - .11 * i)); kubus((l - .14, 1.96, .34), (3.2 + .06 * i, 3.50, .24 + .48 * i), mat('tepi buku', '#efe2c0', .9), .02, (0, 0, .10 - .11 * i))
    kubus((2.3, 1.5, .04), (-4.2, -1.85, .04), mat('surat tours', '#eedfb6', .85), .01, (0, 0, .35)); silinder(.30, .07, (-4.2, -1.85, .06), mat('segel tours', '#b3232a', .35, lapis=.5), .03); [pipa([(-4.2 + a * cos(.35) - b_ * sin(.35), -1.85 + a * sin(.35) + b_ * cos(.35), .065) for a, b_ in Q], .010, mat('lipatan surat', '#c9b57e', .8), jenis='POLY') for Q in (((-1.12, .72), (0, -.05), (1.12, .72)),)]
    kubus((60, .3, 26), (0, 7.4, 9), mat('dinding tours', '#7d5a3e', .95, benjol=.2, frek=5, ragam=.25, gelap='#5f412b'), 0); kc = mat('kaca timah', '#ffe9b0', .3, pijar=.9); kubus((4.0, .1, 4.4), (-1.0, 7.2, 4.4), kc, 0); tm = mat('timah jendela', '#3a3f4a', .5); [antara((-3.0 + a, 7.1, 2.2), (-3.0 + a + 4.4, 7.1, 6.6), .035, tm) for a in [-4.0 + .8 * i for i in range(10)]]; [antara((1.0 - a, 7.1, 2.2), (1.0 - a - 4.4, 7.1, 6.6), .035, tm) for a in [-4.0 + .8 * i for i in range(10)]]
    kb = kayu('kusen tours', '#5a3a22', '#38220f', 1, 'Z'); [kubus(u, p, kb, .05) for u, p in (((3.0, .5, 5.4), (-4.55, 7.0, 4.4)), ((3.0, .5, 5.4), (2.55, 7.0, 4.4)), ((10, .5, .5), (-1.0, 7.0, 2.0)), ((10, .5, .7), (-1.0, 7.0, 6.9)))]
    langit([(-1, '#a99a86'), (0, '#ffe9c8'), (1, '#dfeaf8')], .5); lampu((-5, -5, 9), 1050, 3.0, '#ffe9c4', (0, 0, 0)); lampu((7, -5, 7), 280, 5, '#dbe8ff', (0, 0, 0)); kamera((-.15, -9.2, 7.6), (-.15, .35, .55), 34); return dict(terang=.09)

def al7s_cerita_leiden():
    """Leiden, Belanda, 1637. Mesin cetak kayu, huruf timah, dan lembar yang baru dicetak dengan huruf x, y, z."""
    k, kz = kayu('mesin cetak', '#a06a3a', '#6b4122', .8, 'X', .45, .3), kayu('mesin cetak z', '#a06a3a', '#6b4122', .8, 'Z', .45, .3); bs = mat('besi cetak', '#8d95a3', .3, logam=1); X, Y = -2.5, 2.0
    [kubus((.52, .62, 5.6), (X + s_ * 1.75, Y, 2.8), kz, .06) for s_ in (-1, 1)]; [kubus((4.2, .8, h), (X, Y, z), k, .06) for z, h in ((5.35, .62), (3.95, .42), (1.05, .40))]; bubut([(.26, 0), (.26, 1.35)], bs, (X, Y, 2.75)); [pipa([(X + .285 * cos(t), Y + .285 * sin(t), 2.8 + .062 * t) for t in [.4 * i for i in range(52)]], .03, bs)]; kubus((1.6, 1.4, .30), (X, Y - .1, 2.62), k, .05); antara((X, Y - .2, 3.35), (X + 2.35, Y - 1.35, 3.30), .07, bs); antara((X + 1.75, Y - 1.05, 3.32), (X + 2.55, Y - 1.45, 3.30), .12, kayu('gagang cetak', '#d9a566', '#a9743f', 1, 'X'), .04)
    kubus((2.5, 4.2, .24), (X, Y - 1.35, 1.40), k, .04); kubus((1.95, 1.9, .16), (X, Y - 2.15, 1.60), mat('batu cetak', '#9aa1ad', .5), .03); kubus((1.55, 1.45, .12), (X, Y - 2.15, 1.72), mat('timah halaman', '#565d6b', .45, logam=.6), .02); a = _acak(3)
    [kubus((a.uniform(.10, .22), .07, .03), (X - .66 + .19 * i, Y - 2.72 + .125 * j, 1.79), mat('huruf timah', '#c9ced8', .3, logam=1), .008) for i in range(8) for j in range(10) if a.random() < .92]; [kubus((.26, .26, 1.3), (X + a_, Y + b_, .65), kz, .04) for a_ in (-1.0, 1.0) for b_ in (-3.2, -.2)]
    # meja depan: huruf timah besar x y z dan lembar hasil cetak
    mj = kayu('meja leiden', '#c98d52', '#8f5c31', .6, 'X', .42, .3); kubus((6.4, 3.2, .26), (2.75, -.95, 1.45), mj, .05); [kubus((.34, .34, 1.4), (2.75 + a_, -.95 + b_, .70), kayu('kaki leiden', '#b97f45', '#7d4a22', 1, 'Z'), .04) for a_ in (-2.9, 2.9) for b_ in (-1.3, 1.3)]
    with Kumpul() as g: kubus((2.7, 1.95, .03), (0, 0, .015), mat('kertas cetak', '#fbf4de', .85, benjol=.1, frek=20), .005); _tulis('x  y  z', .82, 0, .32, .034, '#1c1a18'); m = mat('tinta cetak', '#3a3630', .8); [kubus((2.2 if i < 3 else 1.3, .05, .004), (0 if i < 3 else -.45, -.26 - .17 * i, .033), m, 0) for i in range(4)]
    induk(g.isi, (1.55, -1.15, 1.59), (.0, 0, .08))
    for i, h in enumerate('xyz'): x, r = 3.75 + .78 * i, .10 - .10 * i; kubus((.62, .62, .95), (x, -1.15 + .12 * i, 2.06), mat('huruf kayu', '#aeb6c4', .28, logam=.9), .04, (0, 0, r)); _tulis(h, .66, x, -1.12 + .12 * i, 2.545, '#1c1a18', r); kubus((.50, .012, .50), (x + .315 * sin(r), -1.15 + .12 * i - .315 * cos(r), 2.08), mat('muka huruf', '#dfe4ec', .35, logam=.6), .01, (0, 0, r)); _angka(h, .60, (x + .325 * sin(r), -1.15 + .12 * i - .325 * cos(r), 2.10), '#1c1a18', (pi / 2, 0, r))
    # bola tinta kulit, jemuran lembar cetak
    for x, y in ((.25, .15), (1.05, .30)): bola(.36, (x, y, 1.92), mat('bola tinta', '#26221f', .5, lapis=.3), (1, 1, .8), 32); antara((x, y, 2.1), (x + .1, y + .05, 2.95), .08, kayu('gagang tinta', '#d9a566', '#a9743f', 1, 'Z'), .10)
    tl = mat('tali jemur', '#d9c9a0', .9); P = [(-7 + 14 * i / 30, 4.6, 5.75 - .22 * (1 - ((i - 15) / 15) ** 2)) for i in range(31)]; pipa(P, .03, tl)
    for i, x in enumerate((.35, 2.0, 3.65, 5.3)):
        lembar(lambda u, v, x=x, i=i: (x + (u - .5) * 1.25, 4.6 + .10 * sin(u * 5 + i) * v, 5.52 - 1.7 * v), 16, 10, mat('lembar jemur', '#fbf4de', .85, sss=.2), tebal=.01); [kubus((.95, .02, .045), (x, 4.52, 5.15 - .16 * j), mat('tinta jemur', '#6b6458', .8), 0) for j in range(7)]; [kubus((.07, .12, .24), (x + s_ * .45, 4.58, 5.56), kayu('jepit', '#d9a566', '#a9743f', 1, 'Z'), .02) for s_ in (-1, 1)]
    # ruang: lantai papan, dinding bata putih, jendela ke kanal
    kubus((40, 24, .3), (0, 4, -.15), kayu('lantai leiden', '#b98a5a', '#8a5f36', .5, 'X', .5, .2), 0); [kubus((40, .04, .01), (0, -5 + 1.1 * i, .003), mat('celah leiden', '#5e3a20', .9), 0) for i in range(12)]; kubus((60, .3, 14), (0, 6.6, 6), mat('dinding leiden', '#e6dcc6', .95, benjol=.2, frek=5, ragam=.12, gelap='#cfc1a2'), 0)
    kubus((3.0, .12, 2.7), (3.2, 6.42, 2.55), mat('langit leiden', '#bfe0f5', .4, pijar=.9), 0); kz2 = kayu('kusen leiden', '#6b4a2c', '#47301b', 1, 'Z'); [kubus(u, p, kz2, .03) for u, p in (((3.3, .24, .18), (3.2, 6.35, 1.15)), ((3.3, .24, .18), (3.2, 6.35, 3.95)), ((.18, .24, 2.9), (1.65, 6.35, 2.55)), ((.18, .24, 2.9), (4.75, 6.35, 2.55)), ((.10, .2, 2.7), (3.2, 6.34, 2.55)), ((3.0, .2, .10), (3.2, 6.34, 2.55)))]
    langit([(-1, '#b8a88f'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -7, 9), 1200, 3.2, '#fff0d8', (0, 0, 1.6)); lampu((7, -6, 7), 420, 5, '#dbe8ff', (1, 0, 1.6)); kamera((.45, -11.2, 5.0), (.45, .4, 2.45), 33); return dict(terang=.07)

# ---------- benda alat, 1 satuan = 10 satuan SVG ----------
def _atas(kuat=2.4): langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, .45, -.9), kuat, '#fff3e0', 6)
def al7_stik():
    """Dua stik es krim dari atas, kotak 6 x 1 satuan: biru dan jingga. Panjang stiknya 5,9 dan lebarnya .84."""
    for x, a, b in ((-3, '#4b72ee', '#3557cf'), (3, '#f39a3c', '#d97a1c')): _stik((x - 2.95 + .42, 0), (x + 2.95 - .42, 0), kayu('stik warna' + a, a, b, .9, 'X', .5, .2), 0, .84, .22, .42)
    _atas(2.5); kamera_datar(12, 89.9); return dict(tembus=True)
def al7_kantong():
    """Kantong serut biru dari depan, kotak 6 x 7 satuan; alasnya .3 satuan dari tepi bawah."""
    _kantong(0, 0, 2.06, BIRU, .1, 1); _terang(2.6); kamera_datar(7, 6, (0, 0, 3.08)); return dict(tembus=True)
def al7_kelereng():
    """Dua kelereng kaca 3 x 3 satuan: biru dan jingga."""
    for x, w, p in ((-1.5, '#2f7fe0', '#dff0ff'), (1.5, JINGGA, '#fff0d0')): _kelereng(x, 0, 0, 1.38, w, p, 1); bola(.22, (x - .50, -1.22, .62), mat('kilau kelereng', '#ffffff', .1, pijar=1.4), (1.3, .5, 1), 20)
    _terang(2.6); kamera_datar(6, 0); return dict(tembus=True)
def al7_keranjang():
    """Keranjang rotan kosong, 8 x 5 satuan, dilihat agak dari atas."""
    m, g = mat('rotan', '#d9a55c', .7, benjol=.3, frek=30, ragam=.25, gelap='#a9743a', frek2=4), mat('rotan gelap', '#b57f3e', .75, benjol=.3, frek=30)
    bubut([(0, .05), (2.45, .05), (3.05, 2.7), (2.95, 2.72), (2.35, .20), (0, .20)], mat('dalam keranjang', '#8a5a2a', .9), (0, 0, 0), seg=72).scale = (1.12, .78, 1); n = 34
    for k in range(9):
        z = .20 + .30 * k; r = 2.50 + .60 * z / 2.7; pipa([((r + .10 * (1 if (i + k) % 2 else -1)) * 1.12 * cos(2 * pi * i / n), (r + .10 * (1 if (i + k) % 2 else -1)) * .78 * sin(2 * pi * i / n), z) for i in range(n)], .16, (m, g)[k % 3 == 2], siklik=True)
    for i in range(n // 2): t = 2 * pi * (i * 2 + .5) / n; antara((2.56 * 1.12 * cos(t), 2.56 * .78 * sin(t), .05), (3.13 * 1.12 * cos(t), 3.13 * .78 * sin(t), 2.75), .10, g, seg=10)
    for k in range(2): pipa([(3.16 * 1.12 * cos(2 * pi * i / 80), 3.16 * .78 * sin(2 * pi * i / 80), 2.85 + .13 * sin(20 * 2 * pi * i / 80 + k * pi)) for i in range(80)], .17, m, siklik=True)
    _terang(2.6); kamera_datar(8, 24, (0, 0, 1.50)); return dict(tembus=True)
def al7_papan():
    """Tiga muka papan kayu bercat 12 x 12 satuan tanpa tepi: hijau, biru, jingga. Dipotong seperlunya oleh alat."""
    for x, a, b in zip(_kotak_sel(3, 12), ('#27a06b', '#3f69ee', '#f8942c'), ('#1b7f53', '#2c52cf', '#e07a14')): kubus((12, 14, 1), (x, 0, 0), kayu('papan' + a, a, b, .34, 'X', .45, .3), 0)
    _atas(1.7); kamera_datar(36, 89.9); return dict(tembus=True)
def al7_ubin():
    """Tiga ubin keramik 4 x 4 satuan dari atas: biru, jingga, hijau."""
    for x, w in zip(_kotak_sel(3, 4), ('#3f69ee', '#f8942c', '#27a06b')): kubus((3.86, 3.86, .8), (x, 0, 0), mat('keramik' + w, w, .22, lapis=.8, benjol=.05, frek=1.2), .28, seg=5)
    _atas(1.7); kamera_datar(12, 89.9); return dict(tembus=True)
def al7_air():
    """Muka kolam dari atas. Kiri 24 x 15 satuan: bagian dalam yang biru. Kanan 16 x 15 satuan: bagian anak, lantainya jingga."""
    def air(x0, x1, a, b, c, nama_, geser_):
        m = mat('muka air ' + nama_, a, .12, lapis=.8, ragam=.35, gelap=b, frek=.5); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; t = n.new('ShaderNodeTexCoord'); d = n.new('ShaderNodeTexNoise'); d.inputs['Scale'].default_value = .35; d.inputs['Detail'].default_value = 2
        u = n.new('ShaderNodeVectorMath'); u.operation = 'MULTIPLY_ADD'; u.inputs[1].default_value = (2.4, 2.4, 0); u.inputs[2].default_value = (geser_, geser_ * .7, 0); v = n.new('ShaderNodeVectorMath'); v.operation = 'ADD'; o = n.new('ShaderNodeTexVoronoi'); o.feature = 'DISTANCE_TO_EDGE'; o.voronoi_dimensions = '2D'; o.inputs['Scale'].default_value = .42; r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = 0; r.color_ramp.elements[0].color = (1, 1, 1, 1); r.color_ramp.elements[1].position = .16; r.color_ramp.elements[1].color = (0, 0, 0, 1); q = r.color_ramp.elements.new(.05); q.color = (.35, .35, .35, 1)
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; lama = p.inputs['Base Color'].links[0].from_socket; l.new(t.outputs['Object'], d.inputs['Vector']); l.new(d.outputs['Color'], u.inputs[0]); l.new(u.outputs[0], v.inputs[0]); l.new(t.outputs['Object'], v.inputs[1]); l.new(v.outputs[0], o.inputs['Vector']); l.new(o.outputs['Distance'], r.inputs[0]); k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = .45; l.new(r.outputs[0], k.inputs[0]); l.new(k.outputs[0], x.inputs['Factor']); l.new(lama, x.inputs[6]); x.inputs[7].default_value = warna(c); l.new(x.outputs[2], p.inputs['Base Color'])
        kubus((x1 - x0, 17, .2), ((x0 + x1) / 2, 0, 0), m, 0)
    air(-20, 4, '#2380e6', '#165fc4', '#c4e8ff', 'dalam', 0); air(4, 20, '#f7992f', '#e8801a', '#fff3da', 'anak', 9); _atas(1.8); kamera_datar(40, 89.9); return dict(tembus=True)
def al7_kebun():
    """Kebun dari atas, 24 x 24 satuan: sawi 13 x 13 di kiri atas, tomat 11 x 13 di kanan atas, selada merah 13 x 11 di kiri bawah, marigold 11 x 11 di kanan bawah. 1 m = 2,2 satuan."""
    kubus((26, 26, .2), (0, 0, -.1), mat('tanah kebun alat', '#9a6843', .95, benjol=.9, frek=5, jarak=.08, ragam=.45, gelap='#74492b', frek2=1.6), 0); sx = lambda a, b, n: [a + (b - a) * (i + .5) / n for i in range(n)]
    _sawi([(x, y, 0) for x in sx(-12, 1, 6) for y in sx(-1, 12, 6)], '#77c645', 'sawi atas', 2, 1.10, .30, 11); _sawi([(x, y, 0) for x in sx(-12, 1, 6) for y in sx(-12, -1, 5)], '#b8385a', 'selada atas', 5, 1.05, .30, 12, .05); a = _acak(6); D, B, E_, M_ = [], [], [], []
    for x in sx(1, 12, 5):
        for y in sx(-1, 12, 6):
            for k in range(30): t, r = a.uniform(0, 6.283), .86 * a.random() ** .5; D.append((x + r * cos(t), y + r * sin(t), .4 + .6 * (1 - r) + a.uniform(-.1, .1), a.uniform(.16, .27)))
            for k in range(5): t, r = 2 * pi * k / 5 + a.uniform(-.4, .4), a.uniform(.35, .75); B.append((x + r * cos(t), y + r * sin(t), 1.05, .21))
        for y in sx(-12, -1, 5):
            for k in range(22): t, r = a.uniform(0, 6.283), .90 * a.random() ** .5; E_.append((x + r * cos(t), y + r * sin(t), .3, a.uniform(.14, .24)))
            for k in range(7): t = 2 * pi * k / 6 + a.uniform(-.15, .15); r = .56 if k else 0; M_.append((x + r * cos(t), y + r * sin(t), .75, .29))
    _butiran(D, mat('daun tomat atas', '#4a9c44', .7, ragam=.4, gelap='#2c6f30', frek=3), 'daun', 1, (1.4, 1, .6)); _butiran(B, mat('buah tomat atas', '#ea3a2e', .22, lapis=.8, pijar=.08), 'tomat', 2); _butiran(E_, mat('daun marigold atas', '#5aa64a', .7, ragam=.4, gelap='#337636', frek=3), 'daun', 1, (1.4, 1, .6)); _butiran(M_, mat('marigold atas', '#f9992a', .7, benjol=1, frek=9, jarak=.08, pijar=.08), 'marigold', 2, (1, 1, .7))
    _atas(2.7); kamera_datar(24, 89.9); return dict(tembus=True)
def al7_mesin():
    """Mesin angka dari depan, 36 x 19 satuan. Papannya kosong: x -11 sampai 5 dan z 0 sampai 5,4. Corongnya di x = -9,5 dan mulut keluarannya di x = 13."""
    b, t, ks = mat('badan mesin', '#2f8f8a', .35, lapis=.7), mat('tepi mesin', '#1f6a66', .4, lapis=.5), mat('kuningan mesin', '#e0a93a', .22, logam=1)
    kubus((21, 7, 12.6), (-3, 0, -2.0), b, 1.0, seg=6); [kubus((22, 7.6, 1.2), (-3, 0, z), t, .35) for z in (-8.7, 4.2)]; kubus((17.4, .5, 5.2), (-3, -3.6, .2), ks, .35); kubus((16.4, .5, 4.2), (-3, -3.8, .2), mat('papan aturan', '#12283a', .25, lapis=.8), .25)
    for i, w in enumerate(('#e2574c', '#ffd23c', '#5fd08a')): bola(.72, (-10.2 + 2.3 * i, -3.5, -5.0), mat('lampu mesin' + w, w, .2, lapis=1, pijar=.6), seg=28); bubut([(.72, 0), (1.0, 0), (1.0, .4), (.72, .4)], ks, (-10.2 + 2.3 * i, -3.3, -5.0), rot=(pi / 2, 0, 0))
    for x, z, r, n, w in ((2.0, -5.1, 2.1, 14, '#ee8a24'), (5.2, -4.2, 1.45, 10, '#2f62d9')):
        P = []
        for i in range(n):
            a = 2 * pi * i / n; h = 2 * pi / n
            for f, u in ((-.28, .84), (-.16, 1.0), (.16, 1.0), (.28, .84)): P.append((r * u * cos(a + f * h), r * u * sin(a + f * h)))
        lempeng(P, .8, mat('gir mesin' + w, w, .35, lapis=.6), (x, -4.0, z), (pi / 2, 0, 0), [lingkar(0, 0, r * .22)[::-1]], tumpul=.1); silinder(r * .26, 1.2, (x, -3.5, z), ks, .1, (pi / 2, 0, 0))
    bubut([(1.75, 0), (1.9, .05), (2.0, 1.4), (3.5, 3.5), (3.7, 3.55), (3.7, 3.95), (3.2, 3.95), (1.7, 1.5), (1.6, .05)], mat('corong', '#ee8a24', .35, lapis=.7), (-9.5, 0, 4.8)); pl = mat('pipa keluar', '#d9493a', .35, lapis=.7); pipa([(6.0, 0, .2), (9.6, 0, .2), (13.0, 0, .1), (13.0, 0, -2.6), (13.0, 0, -3.2), (13.0, 0, -4.2)], 1.70, pl); bubut([(1.70, -.4), (2.15, -.4), (2.15, .5), (1.70, .5)], ks, (13.0, 0, -4.1))
    antara((8, 0, -9.2), (17.8, 0, -9.2), .28, kayu('nampan alat', '#d9a566', '#a9743f', .9, 'X')); [antara((x, 0, -9.2), (x, 0, -7.9), .28, kayu('nampan alat z', '#d9a566', '#a9743f', .9, 'Z')) for x in (8.2, 17.6)]
    _terang(2.5); kamera_datar(36, 0); return dict(tembus=True)
def al7_bola():
    """Bola putih polos 4 x 4 satuan untuk ditulisi angka."""
    bola(1.86, (0, 0, 0), mat('bola masuk', '#fbfbf6', .25, lapis=.8), seg=72); _terang(2.4); kamera_datar(4, 0); return dict(tembus=True)
def al7_kardus():
    """Kardus tertutup dilihat dari pojok, 18 x 13 satuan. Perbandingan panjang : lebar : tinggi = 7 : 4 : 2,6."""
    with Kumpul() as g:
        k = mat('kardus cokelat', '#c99a63', .85, benjol=.12, frek=20, ragam=.10, gelap='#bb8b55', frek2=3); kubus((14, 8, 5.2), (0, 0, 2.6), k, .12); kubus((14.06, 1.3, .06), (0, 0, 5.2), mat('lakban', '#e8cfa0', .3, lapis=.6, alfa=.85), 0); [kubus((.06, 1.3, 1.5), (s_ * 7.02, 0, 4.5), mat('lakban', '#e8cfa0', .3, lapis=.6, alfa=.85), 0) for s_ in (-1, 1)]; kubus((14.02, .10, .03), (0, 0, 5.215), mat('celah kardus', '#8a5f33', .9), 0)
    induk(g.isi, (0, 0, -2.6), (0, 0, .62)); _terang(2.7); kamera_datar(18, 30, (0, 0, 0)); return dict(tembus=True)
