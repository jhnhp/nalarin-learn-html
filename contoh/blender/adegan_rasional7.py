"""Gambar untuk Matematika 2 Kelas 7, Bilangan Rasional. Awalan br7s_ untuk pembuka dan cerita, br7_ untuk benda alat.
Di seluruh bab: biru = pecahan pertama, jingga = pecahan kedua."""
from math import exp
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import kapsul, profil, cakram
from adegan_pembuka7 import ban
from adegan_sampul8 import _siang, _padang, _pepohonan, _meja, _angka
from adegan_gelombang8 import _cerah, _meja_tua, _terang, _pelat, halus
from adegan_campuran8 import _acak, _butiran, _gradasi, _kotak_sel, _kaca_tembus
from adegan_tekanan8 import _boneka, _tegak, _caping, _topi_kain, _awan, _pot, _paving, _nn
from adegan_kesebangunan import lempeng, lingkar
from adegan_tatasurya7 import _kelapa

V = Vector
BIRU, JINGGA, TINTA = '#2f62d9', '#ee8a24', '#17223c'
def _tulis(isi, u, x, y, z=0, w=TINTA, a=0): return _angka(isi, u, (x, y, z), w, (0, 0, a))   # tulisan rebah di meja
def _pecahan(a, b, u, pos, w=TINTA, tegak=True, m=None):
    """Pecahan bersusun a/b setinggi 2,5 u; tegak menghadap kamera atau rebah di meja."""
    x, y, z = pos; g = m or mat('garis pecahan' + w, w, .6)
    if tegak: _angka(str(a), u, (x, y, z + .62 * u), w); _angka(str(b), u, (x, y, z - .62 * u), w); kubus((.8 * u, .012, .09 * u), (x, y, z), g, 0)
    else: _tulis(str(a), u, x, y + .62 * u, z, w); _tulis(str(b), u, x, y - .62 * u, z, w); kubus((.8 * u, .09 * u, .008), (x, y, z), g, 0)

# ---------- pembuka 1 sampai 5 ----------
def br7s_lompat_jauh():
    """Bak pasir lompat jauh. Tumit pelompatnya mendarat di antara angka 3 dan 4 pada pita ukur. 1 meter = 1,9 satuan."""
    q = 1.9; X = lambda n: (n - 3.55) * q; r = _acak(5); jejak = [(X(3.47) + .16, -.16), (X(3.47) + .16, .34)]
    def pasir(x, y): return .05 * _nn(x * 1.3, y * 1.3, 2) + .02 * _nn(x * 5, y * 5, 7) + .012 * sin(x * 9 + 3 * _nn(x, y)) - sum(.13 * exp(-(((x - a) / .30) ** 2 + ((y - b) / .17) ** 2) ** 2) for a, b in jejak) + sum(.05 * exp(-(((x - a - .42) / .16) ** 2 + ((y - b) / .22) ** 2)) for a, b in jejak)
    lembar(lambda i, j: ((x := -7.6 + 17 * i), (y := -1.75 + 4.2 * j), pasir(x, y)), 420, 110, mat('pasir bak', '#ecd09a', .95, ragam=.35, gelap='#cfa869', frek=3, benjol=.35, frek2=.8, jarak=.02)); _padang(z=-.22)
    pt = mat('tepi bak', '#f4f1e8', .7); [kubus((17.4, .26, .3), (.9, y, .0), pt, .05) for y in (-1.9, 2.58)]; kubus((.26, 4.7, .3), (9.5, .34, .0), pt, .05); kubus((12, 4.7, .16), (-13.7, .34, -.06), mat('lintasan', '#b9523a', .9, ragam=.25, gelap='#a04330', frek=4, benjol=.2), .02); [kubus((12, .09, .02), (-13.7, y, .03), mat('garis lintasan', '#fdfbf4', .8), 0) for y in (-1.6, .34, 2.3)]
    # pita ukur di tepi depan bak, tali merah dari tumit
    kn = mat('pita kuning', '#ffd23c', .35, lapis=.4); y0 = -1.9; kubus((13.4, .62, .03), (X(3.9), y0 - .02, .185), kn, .01); ht = mat('garis hitam', TINTA, .6)
    for i in range(1, 70):
        if -7.4 < X(i / 10) < 8.6: kubus((.028 if i % 10 else .05, .16 if i % 5 else .26 if i % 10 else .40, .008), (X(i / 10), y0 + .28 - (.08 if i % 5 else .13 if i % 10 else .20), .205), ht, 0)
    for n in range(1, 8): _tulis(str(n), .44, X(n) + .2, y0 - .15, .206, '#d9322a')
    mr = mat('tali merah', '#e0382a', .5, pijar=.25); antara((X(3.47), .6, .12), (X(3.47), y0 - .30, .235), .024, mr); profil([(X(3.47) - .13, .34), (X(3.47) + .13, .34), (X(3.47), .215)], .05, mr, y0 - .30, .008)
    # pelompat yang baru mendarat, temannya yang mencatat
    a = X(3.47); _boneka((a + .22, .1, .86), (a + .86, .06, 1.66), [(a + 1.62, -.52, 1.52), (a + 1.70, .62, 1.62)], [(a + .17, -.16, .0), (a + .17, .34, .0)], 0, tunduk=.02, s=1.28, baju='#2f62d9', celana='#26386f', lutut=[(1, -.1, .5), (1, .1, .5)], maju=.22)
    _tegak(4.1, 3.3, -2.2, 1.12, ((.95, -.25, 1.25), (.9, .35, 1.1)), baju='#37a06b', celana='#33415c', kuncir=True, kulit='#a86f48', rambut='#17130f'); kubus((.5, .06, .62), (3.66, 2.74, 2.02), kayu('papan catat', '#c98d52', '#8a5a30', 1, 'X'), .02, (-.5, 0, .5))
    _tegak(-4.2, 3.4, -.7, 1.12, ((.4, -.75, 1.9), (.4, .75, 1.9)), baju='#f3c02e', celana='#2f4468', kulit='#dba77c')
    [pohon(x, y, -.2, s) for x, y, s in ((-9.5, 12, 1.9), (-3.0, 14, 2.1), (4.4, 12.5, 1.8), (10.5, 13, 2.2), (17, 15, 2.2), (-17, 15, 2.3))]; [cemara(x, 24, 0, 8) for x in (-20, -7, 0, 8, 15, 23)]; kubus((60, .12, .12), (0, 8.6, 1.0), mat('pagar lapangan', '#fbfaf5', .7), .02); [kubus((.14, .14, 1.2), (-20 + 2.2 * i, 8.6, .4), mat('pagar lapangan', '#fbfaf5', .7), .02) for i in range(20)]
    _awan(-9, 60, 14, 1.7, 3); _awan(13, 60, 16, 2.0, 6); _cerah((.42, .62, -.66), 3.3); kamera((.35, -9.2, 3.95), (.35, .1, 1.18), 33); return dict(terang=.08)

def _cokelat(w, d, h=.24, m=None):
    """Satu potong cokelat: balok bertepi landai dengan muka atas yang sedikit cekung."""
    a, b = w / 2, d / 2; k = min(.12, .2 * min(w, d))
    P = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, h * .45), (a, -b, h * .45), (a, b, h * .45), (-a, b, h * .45), (-a + k, -b + k, h), (a - k, -b + k, h), (a - k, b - k, h), (-a + k, b - k, h), (-a + 1.6 * k, -b + 1.6 * k, h * .93), (a - 1.6 * k, -b + 1.6 * k, h * .93), (a - 1.6 * k, b - 1.6 * k, h * .93), (-a + 1.6 * k, b - 1.6 * k, h * .93)]
    F = [(3, 2, 1, 0)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4 + i, 4 + (i + 1) % 4, 8 + (i + 1) % 4, 8 + i) for i in range(4)] + [(8 + i, 8 + (i + 1) % 4, 12 + (i + 1) % 4, 12 + i) for i in range(4)] + [(12, 13, 14, 15)]
    o = jala('cokelat', P, F, m, sudut=30); md = o.modifiers.new('tumpul', 'BEVEL'); md.width = .022; md.segments = 3; md.limit_method = 'ANGLE'; md.angle_limit = rad(20); return o
def _mc(): return mat('cokelat', '#5b2f1b', .30, lapis=.55, benjol=.05, frek=14, ragam=.15, gelap='#4a2414', frek2=2)
def _alu(x, y, w, d, b=1, m='#d9dde4'):
    """Lembar aluminium kusut pembungkus cokelat."""
    lembar(lambda i, j: (x + (i - .5) * w, y + (j - .5) * d, .045 + .05 * abs(_nn((i + b) * w * 1.7, j * d * 1.9, b)) + .10 * max(0, abs(i - .5) * 2 - .86) * 6 + .10 * max(0, abs(j - .5) * 2 - .82) * 5), 70, 44, mat('aluminium', m, .22, logam=1, benjol=.25, frek=7, jarak=.03), sudut=25)
def br7s_cokelat():
    """Dua batang cokelat yang sama besar. Yang kiri dipatahkan menjadi 3, dan 2 potongnya ada di piring biru. Yang kanan 12 potong kecil, 8 di piring jingga."""
    m = _mc()
    for x, w, wk in ((-2.55, BIRU, '#c9382c'), (2.55, JINGGA, '#1f7a5a')):
        bubut([(0, 0), (1.25, 0), (1.62, .12), (1.70, .16), (1.62, .19), (1.2, .08), (0, .07)], mat('piring' + w, w, .22, lapis=.9), (x, -1.02, .0)); bubut([(1.60, .19), (1.70, .165), (1.73, .18), (1.70, .20)], mat('bibir piring', '#fffdf6', .3, lapis=.6), (x, -1.02, 0)); _alu(x, 1.42, 3.7, 1.95, 2 + x); kubus((4.0, 2.45, .02), (x, 1.62, .022), mat('bungkus' + wk, wk, .5, lapis=.3), .005)
    def taruh(w, d, pos, a=0): o = _cokelat(w, d, .24, m); o.location = pos; o.rotation_euler = (0, 0, a)
    taruh(.97, 1.44, (-3.55, 1.38, .09)); taruh(.97, 1.44, (-3.12, -1.02, .10), .06); taruh(.97, 1.44, (-2.03, -1.0, .10), -.08)   # 1 di bungkus, 2 di piring
    r = _acak(8); [taruh(.72, .47, (2.55 - 1.13 + .75 * i, 1.13 + .5 * j, .09)) for i in range(2) for j in range(2)]
    for i, (x, y, z, a) in enumerate(((-1.06, -.18, .1, .1), (-.24, -.30, .1, -.12), (.60, -.20, .1, .2), (1.08, .20, .1, 1.3), (-.72, .36, .1, -.15), (.14, .30, .1, .08), (-.34, .02, .35, .5), (.52, .10, .35, -.35))): taruh(.72, .47, (2.55 + x, -1.02 + y, z), a)
    # remah, taplak, gelas susu
    _butiran([(r.gauss(x, .8), r.gauss(.12, .16), .02, r.uniform(.012, .03)) for x in (-2.7, 2.6) for _ in range(26)], m); kubus((13, 5.0, .02), (0, .35, .0), mat('taplak', '#f6ecd8', .95, benjol=.15, frek=40), 0); [kubus((13, .16, .012), (0, y, .012), mat('garis taplak', '#e2725b', .95), 0) for y in (-2.0, 2.72)]
    _meja('#c98d52', '#9a6534'); kamera((0, -6.9, 7.3), (0, .22, .05), 37); return dict(terang=.06)

def _bibit(m1, m2, b):
    """Bibit muda: batang pendek dan dua helai daun lembaga."""
    a = _acak(b); h = a.uniform(.30, .42)
    with Kumpul() as g:
        antara((0, 0, 0), (0, 0, h), .022, m2)
        for s_ in (0, pi): lembar(lambda i, j: ((c := .30 * j) * cos(s_) - (i - .5) * .20 * sin(pi * min(1, .10 + .90 * j)) ** .7 * sin(s_), c * sin(s_) + (i - .5) * .20 * sin(pi * min(1, .10 + .90 * j)) ** .7 * cos(s_), h + .16 * j - .22 * j * j + .05 * abs(i - .5)), 4, 8, m1, tebal=.012)
    return g.isi
def _nampan(n, tumbuh, u=.6, b=3):
    """Nampan semai n x n lubang. tumbuh(i, j) benar kalau lubang di lajur i, baris j (0 = paling depan) sudah tumbuh."""
    h = mat('nampan semai', '#2f3540', .5, lapis=.3); t = mat('tanah semai', '#4b3222', .95, benjol=.9, frek=22, jarak=.04, ragam=.5, gelap='#35221a'); L = n * u; kubus((L + .3, L + .3, .2), (0, 0, .1), h, .06); kubus((L, L, .1), (0, 0, .20), t, 0)
    [kubus((.09, L + .12, .16), ((i - n / 2) * u, 0, .27), h, .02) for i in range(n + 1)]; [kubus((L + .12, .09, .16), (0, (i - n / 2) * u, .27), h, .02) for i in range(n + 1)]
    m1, m2 = [mat('daun bibit%d' % i, w, .45, lapis=.3, sss=.15) for i, w in enumerate(('#58b947', '#7ccf54', '#49a63f'))], mat('batang bibit', '#b7dd8a', .6); C = [_bibit(m1[i % 3], m2, i) for i in range(6)]; a = _acak(b)
    for i in range(n):
        for j in range(n):
            if tumbuh(i, j):
                M = Matrix.Translation(((i - (n - 1) / 2) * u + a.uniform(-.04, .04), (j - (n - 1) / 2) * u + a.uniform(-.04, .04), .24)) @ Matrix.Rotation(a.uniform(0, pi), 4, 'Z') @ Matrix.Scale(a.uniform(.88, 1.12), 4)
                for o in a.choice(C): c = o.copy(); c.parent = None; c.matrix_world = M @ o.matrix_basis; kol.objects.link(c)
    [setattr(o, 'hide_render', True) for k in C for o in k]
def br7s_semai():
    """Nampan semai 10 x 10 lubang di rumah bibit. Tujuh baris belakang penuh dan lima lubang di baris berikutnya sudah tumbuh, jadi 75 dari 100."""
    with Kumpul() as g: _nampan(10, lambda i, j: j >= 3 or (j == 2 and i < 5), .56)
    induk(g.isi, (-.1, -.55, .0)); k = kayu('meja semai', '#c79a63', '#96693a', .6, 'X', .7, .05); [kubus((22, .92, .14), (0, -3.6 + .98 * i, -.07), k, .03) for i in range(8)]
    # gembor dan sekop kecil
    b = mat('gembor', '#2f9ac4', .35, lapis=.7); x, y = 5.0, .1; bubut([(0, 0), (.80, 0), (.86, .08), (.80, 1.35), (.62, 1.5), (.60, 1.42), (0, 1.40)], b, (x, y, 0)); pipa([(x - .7, y, .35), (x - 1.25, y - .02, .95), (x - 1.65, y - .05, 1.62)], .12, b, ujung=lambda t: .15 - .06 * t); bubut([(0, 0), (.30, .0), (.12, -.32), (0, -.32)], b, (x - 1.78, y - .05, 1.80), rot=(0, -.62, 0)); pipa([(x + .74, y, .3), (x + 1.35, y, .75), (x + 1.1, y, 1.5), (x + .3, y, 1.75), (x - .35, y, 1.48)], .075, b)
    _boneka((-4.6, .9, -.9), (-4.25, .65, .88), [(-3.05, -.75, .52), (-3.45, .45, .95)], [(-4.6, .7, -2.8), (-4.6, 1.2, -2.8)], -.35, -.55, .32, 1.75, '#d9493a', '#33415c', topi=_caping, kulit='#c98d62')
    # rumah bibit: rangka melengkung, plastik putih, rak bibit di belakang
    kubus((70, 40, .1), (0, 14, -2.7), mat('tanah rumah bibit', '#b89468', .95), 0); pl = mat('plastik rumah bibit', '#eef7f3', .9, pijar=.55); lembar(lambda i, j: (-11 * cos(pi * i), 3.2 + 26 * j, -2.7 + 9.2 * sin(pi * i) ** .8), 60, 2, pl); kubus((24, .1, 14), (0, 29, 2), mat('ujung rumah bibit', '#d9efdf', .9, pijar=.7), 0); rk = mat('rangka putih', '#ffffff', .4, logam=.2)
    for y in (4, 9, 15, 22): pipa([(-10.8 * cos(pi * i / 24), y, -2.7 + 9.0 * sin(pi * i / 24) ** .8) for i in range(25)], .10, rk, jenis='POLY')
    dn = [mat('hijau jauh%d' % i, w, .8, benjol=1, frek=6, jarak=.1) for i, w in enumerate(('#6fbf4f', '#4f9f45', '#8ccf5f'))]; r = _acak(7)
    for y in (6.4, 9.6, 13.2):
        for x in (-5.2, 0, 5.2): kubus((4.3, 1.6, .2), (x, y, -.4), mat('nampan jauh', '#2f3540', .6), .04); kubus((4.5, 1.7, .12), (x, y, -.56), k, .02); [bola(r.uniform(.22, .34), (x - 1.9 + .42 * i, y + r.uniform(-.55, .55), -.12), dn[(int(x) + i // 4) % 3], goyang=.25, seg=16) for i in range(10)]
    langit([(-1, '#c9d6bf'), (0, '#f3fbf4'), (1, '#ffffff')], .55); matahari((.35, .5, -.85), 2.4, '#fff4dc', 5); lampu((-5, -7, 8), 500, 6, '#fff6e4', (0, 0, 0)); kamera((.0, -8.0, 7.0), (.0, .02, .1), 34); return dict(terang=.06)

RUAS = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
def _digital(isi, u, x, y, z, m, jarak=.78):
    """Angka tujuh ruas rebah di layar, setinggi 2 u, mulai dari x."""
    t = .15 * u; L = {'a': (0, u, 1), 'g': (0, 0, 1), 'd': (0, -u, 1), 'f': (-.5 * u, .5 * u, 0), 'b': (.5 * u, .5 * u, 0), 'e': (-.5 * u, -.5 * u, 0), 'c': (.5 * u, -.5 * u, 0)}
    for c in isi:
        if c == '.': kubus((.30 * u, .30 * u, .006), (x - 1.0 * jarak * u, y - u + .05 * u, z), m, 0); continue
        for s_ in RUAS[c]: a, b, h = L[s_]; kubus((.78 * u, t, .006) if h else (t, .78 * u, .006), (x + a + .06 * b, y + b, z), m, 0)
        x += jarak * 2 * u
def br7s_kalkulator():
    """Kalkulator menampilkan 0.3333333 di samping kue yang dibagi tiga sama besar."""
    b, hd = mat('badan kalkulator', '#26324d', .4, lapis=.4), mat('muka kalkulator', '#33426a', .45, lapis=.3); W, D = 3.5, 4.5
    with Kumpul() as g:
        kubus((W, D, .42), (0, 0, .21), b, .16, seg=6); kubus((W - .3, D - .3, .06), (0, 0, .43), hd, .03); kubus((W - .6, 1.02, .05), (0, 1.27, .455), mat('bingkai layar', '#151b2b', .3, lapis=.6), .04); kubus((W - .86, .78, .03), (0, 1.27, .482), mat('layar', '#bcd0ae', .35, lapis=.3, pijar=.12), .02); _digital('0.3333333', .225, -1.10, 1.26, .500, mat('ruas', '#1d2a22', .6), .69)
        [kubus((.40, .3, .02), (.22 + .43 * i, 1.97, .462), mat('sel surya', '#3b2430', .15, lapis=1), .01) for i in range(4)]
        T = [['7', '8', '9', ':'], ['4', '5', '6', '×'], ['1', '2', '3', '−'], ['0', '.', '=', '+']]
        for j, br in enumerate(T):
            for i, s_ in enumerate(br): w = '#ee8a24' if i == 3 else '#d9493a' if s_ == '=' else '#f2f4f8'; X, Y = -1.17 + .78 * i, .36 - .69 * j; kubus((.64, .54, .2), (X, Y, .50), mat('tombol' + w, w, .4, lapis=.4), .07, seg=5); _tulis(s_, .36, X, Y + (.0 if s_ not in '.' else .06), .604, '#ffffff' if i == 3 or s_ == '=' else TINTA)
    induk(g.isi, (-2.05, -.42, 0), (0, 0, .13), .94)
    # kue bundar dibagi tiga
    k1, k2, kr, st = mat('kulit kue', '#d98f3f', .6, benjol=.3, frek=10, ragam=.4, gelap='#b56d28'), mat('isi kue', '#ffe2a0', .85, benjol=.6, frek=24, jarak=.03), mat('krim kue', '#fff4de', .5, sss=.2), mat('stroberi', '#e0302c', .25, lapis=.7); cx, cy = 2.75, .0; bubut([(0, 0), (2.05, 0), (2.3, .10), (2.36, .15), (2.26, .18), (2.0, .09), (0, .09)], mat('piring kue', '#eaf2f8', .2, lapis=.8), (cx, cy, 0))
    for i in range(3):
        a0 = pi / 2 + i * 2 * pi / 3; t = a0 + pi / 3; o = (cx + .13 * cos(t), cy + .13 * sin(t), .10); bubut([(0, 0), (1.72, 0), (1.78, .12), (1.76, .55), (0, .55)], k2, o, a0, a0 + 2 * pi / 3, 48); bubut([(1.66, -.004), (1.75, -.004), (1.805, .12), (1.785, .56), (1.70, .565)], k1, o, a0 + .004, a0 + 2 * pi / 3 - .004, 48); bubut([(0, .54), (1.80, .54), (1.82, .62), (1.74, .72), (0, .74)], kr, o, a0, a0 + 2 * pi / 3, 48)
        for q, e in ((.62, 1.35), (0, .95), (-.62, 1.35)): X, Y = o[0] + e * cos(t + q), o[1] + e * sin(t + q); bola(.19, (X, Y, .94), st, (1, 1, 1.1), 24); bola(.12, (X, Y, 1.12), mat('daun stroberi', '#4fae4a', .6), (1, 1, .3), 12)
    # buku catatan dan pensil
    kubus((2.5, 1.9, .06), (.05, 2.35, .03), mat('sampul catatan', '#d9493a', .6), .02, (0, 0, -.1)); kubus((2.36, 1.78, .05), (.05, 2.35, .075), mat('kertas catatan', '#fffdf4', .9), .01, (0, 0, -.1)); _tulis('1 : 3 = ?', .56, .05, 2.36, .105, '#24407c', -.1); antara((4.4, -2.35, .09), (5.9, -1.3, .09), .09, mat('pensil kuning', '#f3b52e', .4, lapis=.5)); bubut([(0, 0), (.09, .30), (0, .30)], mat('ujung pensil', '#e8c79a', .7), (4.40 - .245, -2.35 - .172, .09), rot=(0, pi / 2, .61)); bola(.03, (4.18, -2.50, .09), mat('grafit', '#2a2a30', .5))
    _meja('#dcb07a', '#b5834a'); kamera((.35, -7.2, 7.0), (.35, .16, .1), 35.5); return dict(terang=.06)

def _burger(x, y, z, tebal, u=1.0):
    """Burger dengan daging setebal `tebal` (satuan u): roti, selada, daging, keju, tomat, roti berwijen."""
    r = _acak(int(tebal * 100)); rt, dl, dg, kj, tm = mat('roti burger', '#d08a3c', .45, lapis=.35, ragam=.35, gelap='#a9631f', frek2=1.2), mat('roti dalam', '#f7dfab', .9, benjol=.4, frek=20), mat('daging', '#6a3822', .75, benjol=1, frek=8, jarak=.06, ragam=.6, gelap='#48220f', frek2=5), mat('keju', '#ffc02e', .35, lapis=.4, sss=.2), mat('tomat iris', '#e0382a', .25, lapis=.7, sss=.2)
    with Kumpul() as g:
        bubut([(0, 0), (1.02, 0), (1.15, .10), (1.16, .30), (1.08, .40), (0, .40)], rt); bubut([(0, .39), (1.09, .39), (1.10, .43), (0, .44)], dl); s_ = mat('selada burger', '#7cc24a', .5, lapis=.2, sss=.25, benjol=.5, frek=6); f = lambda i, j: (lambda a, q: (q * cos(a), q * sin(a), .50 + .10 * j * sin(a * 11 + 1.3) + .05 * j * sin(a * 23) - .10 * max(0, j - .8) * 5))(2 * pi * i, .5 + .82 * j); lembar(f, 160, 8, s_, tebal=.025)
        z1 = .56; bubut([(0, z1), (1.10, z1), (1.19, z1 + .08), (1.21, z1 + tebal / 2), (1.19, z1 + tebal - .08), (1.10, z1 + tebal), (0, z1 + tebal)], dg, sudut=60)
        z2 = z1 + tebal; kubus((1.86, 1.86, .05), (0, 0, z2 + .03), kj, .02, (0, 0, .5))
        for a in (-2.2, -1.2, -.2, .9, 2.0): bubut([(0, 0), (.44, 0), (.47, .05), (.44, .11), (0, .11)], tm, (.70 * cos(a), .70 * sin(a), z2 + .07))
        z3 = z2 + .2; bubut([(0, 0), (1.10, 0), (1.17, .08), (1.19, .24), (1.10, .50), (.86, .74), (.50, .90), (0, .97)], rt, (0, 0, z3), sudut=60); W = []
        for i in range(70): a, q = i * 2.39996, (i / 70) ** .5 * .98; h = .97 - .47 * (q / 1.0) ** 2.6; W.append((q * cos(a) + r.uniform(-.03, .03), q * sin(a) + r.uniform(-.03, .03), z3 + h + .005, .04))
        _butiran(W, mat('wijen burger', '#fbeac2', .6), 'wijen', 1, (1.6, 1, .6))
    return induk(g.isi, (x, y, z), (0, 0, .2), u)
def br7s_burger():
    """Dua burger yang harganya sama: daging 1/4 pon di kiri dan 1/3 pon di kanan. Tebal dagingnya sebanding dengan beratnya."""
    for x, t, a, b, w in ((-2.45, .42, 1, 4, BIRU), (2.45, .56, 1, 3, JINGGA)):
        bubut([(0, 0), (1.7, 0), (1.95, .08), (2.0, .13), (1.92, .15), (1.65, .07), (0, .06)], mat('piring saji', '#fdfaf2', .25, lapis=.7), (x, .35, 0)); kubus((2.3, 2.3, .012), (x, .35, .085), mat('kertas saji', '#f8d9c8', .8), 0, (0, 0, .5)); _burger(x, .35, .09, t, 1.12)
        with Kumpul() as g: kubus((1.75, .07, 1.5), (0, 0, .75), kayu('bingkai harga', '#8a5230', '#5a3320', 1, 'X', .5, .2), .05); kubus((1.55, .08, 1.3), (0, -.01, .75), mat('papan harga' + w, w, .7), .03); _pecahan(a, b, .46, (-.36, -.062, .75), '#fffdf5'); _angka('pon', .40, (.36, -.062, .72), '#fffdf5')
        induk(g.isi, (x - .92, -2.05, .0), (-.2, 0, .10), .84)
    # meja kasir bergaya 1980-an dan dinding restoran
    kubus((30, 6.4, .3), (0, .2, -.15), mat('meja kasir', '#f3e8d2', .25, lapis=.6, ragam=.15, gelap='#e6d3b0'), .06); kubus((30, .1, .34), (0, -3.04, -.16), mat('lis krom', '#d9dee6', .15, logam=1), .04)
    for i in range(24):
        for j in range(4): kubus((.86, .1, .86), (-10 + .88 * i, 4.6, .3 + .88 * j), mat('keramik%d' % ((i + j) % 2), ('#fdf7ea', '#d9382e')[(i + j) % 2], .25, lapis=.6), .02)
    kubus((40, .3, 8), (0, 4.8, 7.7), mat('dinding restoran', '#fbe3b0', .95), 0); kubus((40, .3, .16), (0, 4.55, 3.76), mat('lis dinding', '#d9dee6', .2, logam=1), .02)
    for x, y, s_ in ((-5.6, 1.9, 1.0), (5.7, 1.8, 1.0)): bubut([(0, 0), (.42, 0), (.60, 1.75), (.56, 1.8), (0, 1.8)], mat('gelas kertas', '#d9382e', .5, lapis=.3), (x, y, 0)); bubut([(.61, 1.76), (.65, 1.80), (.62, 1.9), (0, 1.94)], mat('tutup gelas', '#fdfaf2', .4, lapis=.4), (x, y, 0)); antara((x, y, 1.9), (x + .22, y - .1, 2.75), .05, mat('sedotan', '#fdfaf2', .5)); bubut([(.475, .62), (.545, 1.25)], mat('pita gelas', '#fdfaf2', .6), (x, y, 0), tutup=False)
    for x in (-3.6, 3.6): antara((x, 3.4, 9), (x, 3.4, 4.75), .03, mat('kabel lampu', '#33312f', .6)); bubut([(.12, .5), (.75, 0), (.78, .02), (.15, .58)], mat('kap lampu', '#1f7a6a', .35, lapis=.6), (x, 3.4, 4.3)); bola(.2, (x, 3.4, 4.35), pijar('bohlam', '#ffe2a8', 9))
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .5); lampu((-6, -7, 8), 900, 3.5, '#fff0d8', (0, 0, 1)); lampu((7, -5, 5), 260, 5, '#dbe8ff', (0, 0, 1)); kamera((-.12, -10.2, 3.7), (-.12, .1, 1.12), 35.5); return dict(terang=.08)

# ---------- pembuka 6 sampai 9 ----------
def _toples(x, y, isi, bagi, R=.98, H=3.0, w='#ff8a2a'):
    """Toples kaca bergaris skala: `bagi` bagian sama tinggi, terisi `isi` (0 sampai 1)."""
    tanpa_bayang(wadah(R, H + .45, .06, kaca('kaca toples', '#f6fcff', 0, 1.45), (x, y, 0), dasar=.12, bulat=.14)); bubut([(R + .0, H + .40), (R + .07, H + .42), (R + .07, H + .50), (R - .05, H + .50)], mat('bibir toples', '#e4f2f7', .1, lapis=1, alfa=.8), (x, y, 0))
    if isi: silinder(R - .065, H * isi, (x, y, .13), kaca('sirup' + w, w, 0, 1.34), .02); silinder(R - .10, .02, (x, y, .14), mat('dasar sirup' + w, w, .6, pijar=.25), .004)
    g = mat('skala toples', '#fffdf5', .5, pijar=.35)
    for i in range(1, bagi + 1): z = .13 + H * i / bagi; l = .5 if i < bagi else .72; bubut([(R + .004, z - .022), (R + .022, z - .022), (R + .022, z + .022), (R + .004, z + .022)], g, (x, y, 0), -pi / 2 - l, -pi / 2 + l, 24)
def br7s_sirup():
    """Tiga toples yang sama besar: yang kiri terisi 1/2, yang tengah 1/3, dan yang kanan masih kosong."""
    for x, isi, bagi in ((-3.3, 1 / 2, 2), (-.35, 1 / 3, 3), (3.1, 0, 1)): _toples(x, .35, isi, bagi)
    for x, w, a, b in ((-3.3, BIRU, 1, 2), (-.35, JINGGA, 1, 3), (3.1, '#23946a', 0, 0)):
        with Kumpul() as g:
            kubus((.98, .06, 1.16), (0, 0, .58), mat('kartu isi' + w, w, .55, lapis=.3), .05); (_pecahan(a, b, .38, (0, -.04, .58), '#fffdf5') if a else _angka('?', .82, (0, -.04, .58), '#fffdf5'))
        induk(g.isi, (x, -1.42, 0), (-.24, 0, 0))
    k = kayu('talenan', '#d9a566', '#a9743f', .8, 'X', .5, .2); kubus((2.3, 1.5, .12), (5.75, -.35, .06), k, .05); jr, jd = mat('kulit jeruk', '#f7941d', .45, benjol=.3, frek=30, jarak=.01, lapis=.3), mat('isi jeruk', '#ffb545', .35, lapis=.4, sss=.2); bola(.56, (5.35, .35, .62), jr)
    for x, y, a in ((5.35, -.75, .3), (6.2, -.55, -.2)):
        with Kumpul() as g: bubut([(0, 0), (.36, .02), (.53, .22), (.56, .44), (.53, .45), (0, .45)], jr); silinder(.49, .02, (0, 0, .445), jd, .004); [antara((0, 0, .468), (.46 * cos(pi * i / 4), .46 * sin(pi * i / 4), .468), .018, mat('serat jeruk', '#fff0cc', .6)) for i in range(8)]
        induk(g.isi, (x, y, .13), (-.5, 0, a))
    _meja('#d8a468', '#ad7a42'); kubus((60, .3, 26), (0, 5.6, 9), mat('dinding dapur sirup', '#dcebe0', .95), 0); [kubus((1.32, .1, 1.32), (-9.6 + 1.38 * i, 5.42, .68 + 1.38 * j), mat('keramik sirup%d' % ((i * 2 + j) % 3 == 0), ('#fdfaf0', '#86c5ba')[(i * 2 + j) % 3 == 0], .22, lapis=.7), .04) for i in range(15) for j in range(3)]
    kubus((16, 1.1, .14), (0, 5.0, 5.3), kayu('rak dapur', '#b9783f', '#80502a', 1, 'X', .5, .2), .03); [bubut([(0, 0), (.42, 0), (.46, .9), (.40, 1.0), (0, 1.0)], mat('stoples rak%d' % i, w, .4, lapis=.4), (-5.4 + 2.6 * i, 5.0, 5.37)) for i, w in enumerate(('#e2725b', '#f3c02e', '#5fa3a0', '#7a4fc4', '#e2725b'))]
    lampu((0, -12, 9), 420, 8, '#fff6e6', (0, 0, 1)); kamera((.45, -11.0, 4.5), (.55, .2, 1.72), 34.5); return dict(terang=.1)

def _semangka_utuh(R=1.35):
    """Semangka bulat bergaris; sumbunya sepanjang X."""
    r = _acak(3); g = [bola(R, (0, 0, 0), mat('kulit semangka', '#7cbf52', .3, lapis=.5, ragam=.25, gelap='#69ad45', frek2=2), (1.14, 1, 1), 96)]; m = mat('loreng', '#1f5e2c', .3, lapis=.5)
    for k in range(11):
        f = lambda i, j: (lambda th, p: (1.14 * R * 1.004 * cos(th), R * 1.004 * sin(th) * cos(p), R * 1.004 * sin(th) * sin(p)))(.10 + (pi - .20) * j, 2 * pi * k / 11 + (i - .5) * (.24 + .16 * _nn(j * 7 + k * 3, k, 1)) + .07 * _nn(j * 9, k * 5, 2)); g.append(lembar(f, 6, 70, m))
    g.append(antara((1.14 * R - .02, 0, 0), (1.14 * R + .22, 0, .12), .05, mat('tangkai semangka', '#8a7a3a', .8))); return g
def _seperempat(R=1.35):
    """Seperempat semangka yang bertumpu pada kulitnya; rusuk potongannya mendatar sepanjang X di z = 0."""
    with Kumpul() as g:
        a0, a1 = -pi / 4, pi / 4; L = lambda q, n=26: [(q * cos(t), 1.12 * q * sin(t)) for t in [-pi / 2 + pi * i / n for i in range(n + 1)]]
        bubut(L(R - .22), mat('daging semangka', '#ee3f42', .4, lapis=.35, sss=.2, benjol=.12, frek=18, ragam=.25, gelap='#dc2c34', frek2=2), (0, 0, 0), a0, a1, 24, sudut=30)
        for q1, q2, w in ((R - .22, R - .08, '#f3f7dc'), (R - .08, R, '#3f8f3f')): bubut(L(q2) + L(q1)[::-1] + [L(q2)[0]], mat('kulit iris' + w, w, .4, lapis=.35), (0, 0, 0), a0, a1, 24, sudut=30)
        bj = mat('biji semangka', '#1d1512', .25, lapis=.8)
        for s_ in (a0 - .012, a1 + .012):
            for q, n in ((.72, 9), (.46, 6)):
                for i in range(n): t = -1.18 + 2.36 * (i + .5) / n; b = bola(.052, (q * R * cos(t) * cos(s_), q * R * cos(t) * sin(s_), 1.12 * q * R * sin(t)), bj, (1.0, .45, 1.55), 12); b.rotation_euler = (0, 0, s_)
    return induk(g.isi, (0, 0, 0), (0, pi / 2, 0))
def br7s_semangka():
    """Dua semangka di meja kebun: satu masih utuh dan satu sudah dipotong menjadi empat bagian yang sama. Empat anak sudah menunggu."""
    with Kumpul() as g: _semangka_utuh()
    induk(g.isi, (-3.35, .30, 1.36), (.35, 0, .32)); kubus((4.7, 2.7, .12), (1.65, -.45, .06), kayu('talenan besar', '#d9a566', '#a9743f', .8, 'X', .5, .2), .06)
    for x, y, a in ((.35, .15, .12), (3.05, .20, -.16), (.30, -1.28, -.08), (2.95, -1.25, .10)):
        with Kumpul() as g: _seperempat(1.28)
        induk(g.isi, (x, y, 1.18), (0, 0, a), .84)
    p = mat('bilah pisau', '#dfe4ec', .15, logam=1); _pelat([(0, 0), (1.9, .03), (2.25, .30), (1.9, .38), (0, .38)], .02, .02, p, .004); o = kol.objects[-1]; o.location = (-2.5, -1.75, .06); o.rotation_euler = (pi / 2 - .02, 0, .12); antara((-3.35, -1.50, .09), (-2.5, -1.40, .09), .085, kayu('gagang pisau', '#6b4123', '#472a18', 1, 'X'))
    kt = mat('taplak kebun', '#fdf8ec', .9); kubus((15, 5.2, .16), (0, .0, -.08), kt, .04)
    for i in range(19): kubus((.40, 5.21, .012), (-7.2 + .8 * i, 0, .002), mat('kotak taplak', '#ef7d6a', .9, alfa=.55), 0)
    for j in range(7): kubus((15.01, .40, .012), (0, -2.4 + .8 * j, .004), mat('kotak taplak', '#ef7d6a', .9, alfa=.55), 0)
    kubus((15.02, .02, 1.3), (0, -2.6, -.7), mat('sisi taplak', '#fbe3da', .9), 0); D = 2.35
    for x, y, h, b, c, kn, kl, rb in ((-.95, 3.2, -1.5, '#f3c02e', '#2f4468', False, '#c98d62', '#2a1d18'), (1.05, 3.4, -1.6, '#37a06b', '#33415c', True, '#a86f48', '#17130f'), (3.05, 3.3, -1.7, '#d9493a', '#26386f', False, '#dba77c', '#2a1d18'), (5.1, 3.2, -1.85, '#7a4fc4', '#33415c', True, '#c98d62', '#17130f')):
        with Kumpul() as g: _tegak(0, 0, h, 1.72, ((.75, -.62, .9), (.75, .62, .9)), baju=b, celana=c, kuncir=kn, kulit=kl, rambut=rb)
        induk(g.isi, (x, y, -D + (.0 if kn else .15)))
    _padang(z=-D); [pohon(x, y, -D, s) for x, y, s in ((-12, 12, 2.6), (-4.2, 14, 2.6), (4.5, 13, 2.4), (12.5, 13, 2.8), (20, 17, 2.8), (-21, 17, 2.8))]; [cemara(x, 26, -D, 10) for x in (-17, -8, 1, 9, 17)]; [bola(1.1, (x, 8.5, -D + .5), mat('semak kebun', '#5c9a45', .9, benjol=1, frek=4, jarak=.12), (1.5, 1, .9), 24, goyang=.25) for x in (-9.5, -6.7, 7.0, 9.8)]
    _awan(-12, 60, 14, 1.8, 3); _awan(14, 60, 15, 1.9, 6); _cerah((.38, .62, -.70), 3.1); lampu((-5, -9, 7), 500, 6, '#fff3dc', (0, 0, 1)); kamera((.15, -10.6, 4.7), (.15, .2, 1.28), 35); return dict(terang=.08)

def _skuter(w='#d9493a'):
    """Skuter tanpa penumpang, menghadap kanan; rodanya di z = 0."""
    c, d = mat('cat skuter' + w, w, .25, lapis=1), mat('mesin skuter', '#4b505c', .4, logam=.7); ban(-1.45, 0, .62, .62, .26); ban(1.45, 0, .62, .62, .26); profil([(-2.05, 1.40), (-1.6, 1.68), (-.3, 1.42), (.30, .92), (.72, 1.95), (1.0, 2.0), (.95, 1.2), (.65, .60), (-.6, .60), (-1.0, 1.05)], .62, c, 0, .10); profil([(.98, 1.15), (1.5, 1.44), (2.05, 1.12), (1.5, 1.27)], .32, c, 0, .03)
    kubus((1.65, .56, .22), (-.95, 0, 1.70), mat('jok skuter', '#22242b', .7), .09); kubus((.9, .45, .5), (-.3, 0, .60), d, .1); antara((1.45, 0, .62), (.95, 0, 2.05), .07, d); antara((.85, -.5, 2.2), (.85, .5, 2.2), .06, d); bola(.18, (1.10, 0, 1.84), mat('lampu skuter', '#fff3c8', .1, pijar=.7)); antara((-1.95, -.34, .58), (-.3, -.34, .50), .1, mat('knalpot skuter', '#b9bec9', .25, logam=1)); [(antara((.85, s_ * .42, 2.2), (.72, s_ * .55, 2.62), .025, d), bola(.15, (.72, s_ * .56, 2.68), d, (.4, 1, .8))) for s_ in (-1, 1)]
def br7s_struk():
    """Struk pengisian bensin yang koma volumenya tidak tercetak: tertulis 325 L. Di belakangnya skuter di samping pompa bensin."""
    with Kumpul() as g:
        k = mat('kertas struk', '#fdfcf6', .8, sss=.1); lembar(lambda i, j: ((i - .5) * 2.9, .012 * (2 * i - 1) ** 2 + .34 * max(0, .10 - j) ** 1.2 * 6, (j - .5) * 4.0), 20, 40, k, tebal=.012)
        y = -.016; T = lambda s_, u, x, z, rt='CENTER', w=TINTA: teks(s_, u, (x, y, z), mat('cetak' + w, w, .8), (pi / 2, 0, 0), .002, rt); T('SPBU', .42, 0, 1.58); T('STRUK CONTOH', .19, 0, 1.24); [kubus((.10, .004, .022), (-1.2 + .172 * i, y, z), mat('cetak' + TINTA, TINTA, .8), 0) for i in range(15) for z in (1.02, -1.12)]
        for (a, b), z in zip((('BENSIN', ''), ('HARGA/L', '10.000'), ('VOLUME', '325 L'), ('TOTAL', '32.500')), (.72, .28, -.20, -.72)): T(a, .235, -1.22, z, 'LEFT'); T(b, .30 if a == 'VOLUME' else .25, 1.22, z, 'RIGHT')
        kubus((1.12, .004, .44), (.80, y + .006, -.20), mat('stabilo', '#ffe14d', .7), 0); T('TERIMA KASIH', .20, 0, -1.42)
        for s_ in (-1, 1): bola(.36, (s_ * 1.52, -.02, -1.35), mat('kulit', '#c98d62', .55, sss=.15), (.85, .8, 1.1)); kapsul((s_ * 1.16, -.16, -1.18), (s_ * 1.42, -.14, -1.42), .13, mat('kulit', '#c98d62', .55, sss=.15)); kapsul((s_ * 1.62, .12, -1.75), (s_ * 2.05, .7, -3.4), .36, mat('lengan pengendara', '#2f8f8a', .75, benjol=.15, frek=18))
    induk(g.isi, (-1.92, -3.6, 2.42), (-.10, 0, .10), .90)
    # pompa bensin
    x, y = 4.75, 1.5; ptk, mrh = mat('badan pompa', '#f7f5ee', .35, lapis=.6), mat('pita pompa', '#d9382e', .35, lapis=.6); kubus((9, 3.0, .3), (2.8, 1.7, .05), mat('trotoar pompa', '#e6e0d2', .9), .06); kubus((2.0, 1.2, 4.3), (x, y, 2.3), ptk, .16); kubus((2.04, 1.24, .62), (x, y, 4.25), mrh, .12); kubus((1.5, .06, .95), (x, y - .62, 3.3), mat('layar pompa', '#1b2436', .2, lapis=.8), .05); _digital_tegak('32500', .17, x - .50, y - .665, 3.3, pijar('ruas pompa', '#ffb347', 2.2)); kubus((1.5, .06, .9), (x, y - .62, 1.6), mrh, .06)
    sl = mat('selang', '#23262e', .6); pipa([(x + 1.0, y - .2, 3.7), (x + 1.7, y - .35, 3.2), (x + 1.75, y - .4, 1.3), (x + 1.35, y - .5, 1.1), (x + 1.2, y - .5, 2.1)], .075, sl); kubus((.24, .3, .66), (x + 1.12, y - .5, 2.35), mat('nosel', '#1f7a5a', .4, lapis=.5), .07); antara((x + 1.12, y - .55, 2.7), (x + 1.02, y - .75, 3.05), .05, mat('pipa nosel', '#c9ced8', .2, logam=1))
    with Kumpul() as g: _skuter()
    induk(g.isi, (1.55, -.1, .0), (0, 0, -.12), 1.22)
    kubus((80, 40, .2), (0, 12, -.1), mat('aspal spbu', '#9aa0aa', .95, benjol=.25, frek=14, ragam=.3, gelap='#868c97'), 0); kubus((30, 9, .8), (3, 5, 8.0), mat('kanopi', '#f7f5ee', .5), .08); kubus((30.1, 9.1, .34), (3, 5, 7.9), mrh, .05); [silinder(.32, 8, (x, 5.6, 0), ptk, .03) for x in (-6.5, 9.0)]; [kubus((1.6, 1.0, .06), (x, 3.4, 7.58), pijar('lampu kanopi', '#fffbe8', 3), .02) for x in (-5, 0, 5, 10)]
    kubus((9, 4, 3.6), (-7.5, 14, 1.8), mat('toko spbu', '#f4e6c8', .8), .06); kubus((9.2, 4.4, .5), (-7.5, 13.8, 3.75), mrh, .06); kubus((7.6, .1, 2.2), (-7.5, 11.95, 1.5), mat('kaca toko', '#7db4dc', .12, lapis=1), .04); [pohon(x, y, 0, s) for x, y, s in ((1.5, 18, 2.6), (8, 19, 2.8), (15, 17, 2.7), (-17, 19, 2.8))]
    _cerah((.45, .6, -.66), 3.1); lampu((-4, -10, 6), 620, 5, '#fff3dc', (-2, -3, 2)); kamera((.35, -11.4, 3.3), (.45, 0, 2.28), 36); return dict(terang=.08)
def _digital_tegak(isi, u, x, y, z, m, jarak=.72):
    """Angka tujuh ruas di layar tegak."""
    with Kumpul() as g: _digital(isi, u, 0, 0, 0, m, jarak)
    return induk(g.isi, (x, y, z), (pi / 2, 0, 0))

def _kaus(w, s=1, hias=None):
    """Kaus di gantungan, menghadap kamera; kait gantungannya di z = 0."""
    P = [(-.42, -.30), (-.20, -.22), (0, -.36), (.20, -.22), (.42, -.30), (1.18, -.66), (1.02, -1.20), (.72, -1.06), (.74, -2.55), (.40, -2.60), (0, -2.58), (-.40, -2.60), (-.74, -2.55), (-.72, -1.06), (-1.02, -1.20), (-1.18, -.66)]
    with Kumpul() as g:
        lempeng(P, .20, mat('kaus' + w, w, .85, benjol=.35, frek=5, jarak=.05), (0, 0, 0), (pi / 2, 0, 0), tumpul=.08); b = mat('gantungan', '#c9ced8', .2, logam=1); pipa([(0, 0, -.24), (0, 0, -.06), (.09, 0, .02), (.05, 0, .13), (-.05, 0, .11)], .022, b); [antara((0, 0, -.22), (s_ * .5, 0, -.40), .035, kayu('bahu gantungan', '#c98d52', '#8a5a30', 1, 'X')) for s_ in (-1, 1)]
        if hias: [kubus((1.46, .02, .16), (0, -.105, z), mat('garis kaus' + hias, hias, .85), .005) for z in (-1.35, -1.72)]
    return induk(g.isi, (0, 0, 0), (0, 0, 0), s)
def br7s_diskon():
    """Rak kaus di toko dengan papan DISKON 50% + 20%. Seorang anak menghitung harga yang harus dibayar."""
    b = mat('pipa rak', '#d3d8e0', .2, logam=1); X0, X1, z = -6.4, .6, 3.75; antara((X0, 1.0, z), (X1, 1.0, z), .06, b); [(antara((x, 1.0, .1), (x, 1.0, z), .06, b), antara((x, .2, .1), (x, 1.8, .1), .06, b)) for x in (X0, X1)]
    for i, (w, h) in enumerate((('#2f62d9', '#ffffff'), ('#f3c02e', None), ('#37a06b', '#fdf3c8'), ('#d9493a', None), ('#7a4fc4', '#ffffff'), ('#f7f2e6', '#d9493a'))):
        with Kumpul() as g: _kaus(w, 1.0, h)
        induk(g.isi, (-5.65 + 1.12 * i, 1.0 - .02 * i, z - .08), (0, 0, .42)); kubus((.34, .02, .5), (-5.65 + 1.12 * i + .62, .58, z - 1.12), mat('label harga', '#fffdf5', .7), .01, (0, 0, .42))
    # papan diskon
    mr = mat('papan diskon', '#d9291f', .4, lapis=.4); kubus((3.9, .16, 3.3), (3.25, -.55, 2.75), mat('bingkai diskon', '#fffdf5', .5), .10); kubus((3.62, .18, 3.02), (3.25, -.57, 2.75), mr, .06); _angka('DISKON', .74, (3.25, -.67, 3.70), '#fff3b8'); _angka('50%', .96, (2.42, -.67, 2.62), '#ffffff'); _angka('+', .62, (3.42, -.67, 2.62), '#fff3b8'); _angka('20%', .74, (4.30, -.67, 2.60), '#ffffff'); _angka('dari harga setelah diskon pertama', .175, (3.25, -.67, 1.72), '#fff3b8'); [antara((x, -.45, 0), (x, -.45, 1.2), .07, b) for x in (2.0, 4.5)]; kubus((3.4, 1.0, .1), (3.25, -.45, .05), b, .03)
    _tegak(-.15, -1.9, .42, 1.42, ((.95, -.30, 1.1), (.42, .55, 1.72)), baju='#2f8f8a', celana='#33415c', kuncir=True, kulit='#c98d62', rambut='#17130f'); kubus((.34, .05, .60), (.55, -1.80, 2.66), mat('ponsel', '#1b2436', .2, lapis=1), .05, (-.4, 0, 1.2))
    # toko: rak dinding berisi lipatan kaus, lampu sorot, lantai kayu
    kubus((60, .3, 12), (0, 5.2, 5), mat('dinding toko', '#f3e4c9', .95), 0); kubus((60, 30, .2), (0, 0, -.1), kayu('lantai toko', '#d2a26a', '#a87a48', .4, 'X', .35, .3), 0); rk = kayu('rak toko', '#b9783f', '#80502a', 1, 'X', .5, .2); r = _acak(6)
    for z in (1.4, 3.1, 4.8):
        kubus((11, 1.1, .12), (6.8, 4.6, z), rk, .03)
        for i in range(8): [kubus((1.02, .85, .17), (2.0 + 1.3 * i + r.uniform(-.03, .03), 4.55, z + .15 + .18 * j), mat('lipatan%d' % ((i * 3 + j) % 7), ('#2f62d9', '#f3c02e', '#37a06b', '#d9493a', '#7a4fc4', '#f7f2e6', '#2f8f8a')[(i * 3 + j) % 7], .9, benjol=.2, frek=12), .05) for j in range(r.randint(3, 5))]
    kubus((3.0, .12, 4.4), (-4.4, 5.0, 2.6), mat('cermin toko', '#dfeaf2', .08, logam=.8), .03); [kubus(u, p, rk, .03) for u, p in (((3.3, .2, .16), (-4.4, 4.96, 4.85)), ((3.3, .2, .16), (-4.4, 4.96, .35)), ((.16, .2, 4.6), (-5.98, 4.96, 2.6)), ((.16, .2, 4.6), (-2.82, 4.96, 2.6)))]
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-6, -8, 9), 1200, 4, '#fff0d8', (0, 1, 1.5)); lampu((8, -7, 6), 420, 5, '#dbe8ff', (1, 1, 1.5)); kamera((-.45, -12.4, 3.5), (-.45, .2, 2.30), 36.5); return dict(terang=.08)

# ---------- cerita: dari potongan roti ke koma ----------
def _roti_bundar(x, y, z, r, b=1):
    """Roti tanah liat zaman kuno: cakram tebal yang tepinya merekah."""
    m = mat('roti kuno', '#c98a45', .85, benjol=.6, frek=9, jarak=.04, ragam=.5, gelap='#94591f', frek2=3); o = bola(r, (x, y, z + .30 * r), m, (1, 1, .42), 48, goyang=.10, frek=2); o.rotation_euler = (0, 0, b); [kubus((1.1 * r, .05, .03), (x, y, z + .70 * r), mat('goresan roti', '#7a4518', .9), .01, (0, 0, b + a)) for a in (0, pi / 2)]; return o
def br7s_cerita_mesir():
    """Mesir kuno: juru tulis mencatat pembagian enam roti untuk sepuluh pekerja."""
    kubus((120, 90, .2), (0, 38, -.1), mat('pasir mesir', '#e6c98d', .95, ragam=.3, gelap='#cfab68', frek=.8, benjol=.3, frek2=.4), 0); dg = mat('bata lumpur', '#cf9d62', .95, benjol=.5, frek=7, ragam=.35, gelap='#b58148', frek2=1.5)
    kubus((10, 1.0, 4.4), (-7.4, 7.6, 2.2), dg, .10); kubus((10.5, 1.2, .4), (-7.4, 7.6, 4.5), dg, .08); kubus((1.5, .2, 2.6), (-5.4, 7.06, 1.3), mat('pintu gelap', '#5a3d25', .9), .05); [kubus((.8, .2, .7), (x, 7.06, 3.2), mat('pintu gelap', '#5a3d25', .9), .05) for x in (-9.0, -3.4)]; bt = mat('batu piramida', '#dcb77a', .95, benjol=.5, frek=3, ragam=.25, gelap='#c39a5e')
    for x, y, s_ in ((8.5, 60, 1.05), (-3.5, 74, .95)): bubut([(9.2 * s_, 0), (0, 8.4 * s_)], bt, (x, y, 0), seg=4, rot=(0, 0, .35))
    _kelapa(-1.6, 9.5, 0, 5.6, .5, 1.1); _kelapa(6.6, 11.5, 0, 6.4, -.7, 1.2); _kelapa(9.0, 10.0, 0, 5.0, .6, 1.0)
    # tikar dan enam roti
    tk = mat('tikar', '#d9b66f', .9, benjol=.8, frek=34, jarak=.02, ragam=.3, gelap='#b8924c'); kubus((4.7, 2.5, .05), (1.55, -1.25, .03), tk, .02); [kubus((.14, 2.5, .055), (1.55 + s_ * 2.2, -1.25, .032), mat('pinggir tikar', '#b0482c', .9), .01) for s_ in (-1, 1)]; [_roti_bundar(.25 + 1.3 * (i % 3), -1.80 + 1.12 * (i // 3), .06, .50, i) for i in range(6)]
    # juru tulis bersila dengan papirus di pangkuan
    kl = '#a9693f'; _boneka((-3.35, -.35, .42), (-3.22, -.52, 1.72), [(-4.05, -1.45, .95), (-2.62, -1.55, 1.02)], [(-2.45, -1.15, .06), (-4.2, -1.1, .06)], -pi / 2 + .25, -pi / 2 + .35, .28, 1.42, kl, '#f6efdc', rambut='#17130f', kulit=kl, lutut=[(1, -.35, .1), (-1, -.35, .1)], sepatu=kl, kerah='#2f8fa8')
    pp = mat('papirus', '#ecd9a4', .9, benjol=.4, frek=26, jarak=.01, ragam=.25, gelap='#d3b979'); kubus((1.75, 1.0, .03), (-3.3, -1.62, .80), pp, .005, (.32, 0, .0)); [antara((-3.3 + s_ * .90, -2.10, .68), (-3.3 + s_ * .90, -1.14, 1.0), .11, pp) for s_ in (-1, 1)]; tl = mat('tinta papirus', '#3a2418', .9)
    [kubus((.16 if (i + j) % 3 else .08, .035, .006), (-3.92 + .24 * i, -1.62 + (.30 - .2 * j) * .95, .822 + (.30 - .2 * j) * .31), tl if j else mat('tinta merah', '#b0342c', .9), 0, (.32, 0, 0)) for j in range(4) for i in range(6 if j else 3)]; antara((-2.60, -1.56, 1.04), (-2.86, -1.72, .84), .022, mat('buluh pena', '#8a6a34', .8))
    kubus((.7, .26, .08), (-4.85, -1.75, .06), kayu('palet', '#8a5230', '#5a3320', 1, 'X'), .02, (0, 0, .3)); [silinder(.07, .02, (-4.98 + .22 * i, -1.79 + .07 * i, .10), mat('tinta%d' % i, w, .6), .005) for i, w in enumerate(('#17130f', '#b0342c'))]
    # sepuluh pekerja berbaris dua
    r = _acak(4); KL = ('#8a5a3a', '#a9693f', '#9c6240', '#b57a4c')
    for i in range(10):
        x, y, k = -.35 + 1.28 * (i % 5) + (.55 if i > 4 else 0), 1.75 + 1.55 * (i // 5), KL[i % 4]; _tegak(x, y, -pi / 2 - .12 * (i % 5 - 1.5), 1.12, ((.10, -.60, -.15), (.10, .60, -.15)) if i % 3 else ((.55, -.45, .75), (.10, .60, -.15)), baju=k, celana='#f6efdc', kulit=k, rambut='#17130f', sepatu=k); u = .56; bubut([(.44 * u, 2.95 * u), (.52 * u, 2.6 * u), (.72 * u, 1.35 * u), (.66 * u, 1.32 * u)], mat('kain pinggang', '#f8f3e4', .9, benjol=.3, frek=12), (x, y, 0), seg=40)
    _cerah((.55, .55, -.62), 3.4, '#d8bd8a'); lampu((-5, -9, 6), 420, 5, '#ffe9c4', (-2, 0, 1)); kamera((-.2, -10.2, 3.75), (-.2, .35, 1.62), 36); return dict(terang=.08)

def _dinding_lengkung(y, X, lebar, z1, m, tebal=.6, atas=7.5, kiri=-14, kanan=14):
    """Dinding dengan lubang-lubang berlengkung di X."""
    L = [[(x + lebar / 2, .0)] + [(x + lebar / 2 * cos(pi * i / 24), z1 + lebar / 2 * 1.15 * sin(pi * i / 24)) for i in range(25)] + [(x - lebar / 2, .0)] for x in X]; return lempeng([(kiri, -.3), (kanan, -.3), (kanan, atas), (kiri, atas)], tebal, m, (0, y, 0), (pi / 2, 0, 0), L, .05)
def br7s_cerita_damaskus():
    """Damaskus abad ke-10: ahli hitung menulis di kertas dengan pena buluh. Di sampingnya papan pasir, alat hitung cara lama."""
    kubus((40, 12, .3), (0, 1.0, -.15), mat('lantai marmer', '#e9dcc4', .35, lapis=.4, ragam=.3, gelap='#d3bf9c', frek=1.2), .02); [kubus((.96, .96, .02), (-8.5 + 1.0 * i, 5.4 - 1.0 * j, .0), mat('ubin lantai%d' % ((i + j) % 2), ('#2f7f8f', '#f1e4ca')[(i + j) % 2], .3, lapis=.5), .01) for i in range(18) for j in range(3)]
    pm = mat('permadani damaskus', '#8f2f3a', .95, benjol=.3, frek=30, ragam=.2); kubus((7.6, 3.9, .06), (.2, -.35, .03), pm, .02); [kubus((7.2, .12, .012), (.2, -.35 + s_ * 1.72, .065), mat('hias emas', '#e6b04a', .9), 0) for s_ in (-1, 1)]; [kubus((.12, 3.55, .012), (.2 + s_ * 3.55, -.35, .065), mat('hias emas', '#e6b04a', .9), 0) for s_ in (-1, 1)]
    dd = mat('dinding damaskus', '#f0ddb8', .9, benjol=.12, frek=8, ragam=.2, gelap='#dcc394'); X = (-6.6, -2.2, 2.2, 6.6); _dinding_lengkung(5.6, X, 3.0, 3.1, dd, .7, 8.2)
    for x in X: pipa([(x + 1.58 * cos(pi * i / 24), 5.18, 3.1 + 1.58 * 1.15 * sin(pi * i / 24)) for i in range(25)], .11, mat('lis lengkung', '#2f7f8f', .5, lapis=.3), jenis='POLY')
    for x in (-8.8, -4.4, 0, 4.4, 8.8): bubut([(0, 0), (.42, 0), (.42, .3), (.28, .42), (.25, 2.6), (.40, 2.85), (.46, 3.05), (0, 3.05)], mat('tiang marmer', '#fbf4e4', .4, lapis=.4), (x, 5.0, 0), seg=40)
    # halaman dalam: air mancur, pohon jeruk, langit sore
    kubus((60, 40, .2), (0, 26, -.12), mat('halaman batu', '#e3cda0', .95, ragam=.25, gelap='#cfb27e'), 0); bubut([(0, 0), (2.3, 0), (2.4, .7), (2.15, .75), (2.0, .4), (0, .4)], mat('kolam mancur', '#f3ead6', .5, lapis=.3), (.2, 13, 0)); silinder(2.05, .02, (.2, 13, .55), mat('air mancur', '#4fb0c6', .08, lapis=1), 0); bubut([(0, 0), (.2, 0), (.15, 1.2), (.9, 1.5), (.95, 1.62), (0, 1.5)], mat('kolam mancur', '#f3ead6', .5, lapis=.3), (.2, 13, .5))
    for x, y in ((-7.0, 14), (7.2, 14.5), (-2.9, 18), (3.6, 18.5)): pohon(x, y, 0, 1.25, '#4f8f45'); a = _acak(int(x)); [bola(.16, (x + a.uniform(-1.1, 1.1), y - 1.25 - a.uniform(0, .3), 2.9 + a.uniform(-.5, .9)), mat('jeruk pohon', '#f7941d', .5), seg=14) for _ in range(9)]
    kubus((60, 1, 5.5), (0, 24, 2.7), dd, .05); [kubus((.7, 1.1, .8), (-14 + 1.4 * i, 24, 5.8), dd, .04) for i in range(21)]
    # ahli hitung bersorban di belakang meja rendah
    _boneka((-1.25, .95, .40), (-1.12, .72, 1.78), [(-1.95, -.52, .98), (-.52, -.62, 1.08)], [(-.25, .1, .05), (-2.15, .1, .05)], -pi / 2 + .18, -pi / 2 + .26, .32, 1.5, '#2f6f7f', '#f0e6d2', rambut='#2a1d18', kulit='#c08a5c', kerah='#f6efdf', panjang=True, lutut=[(1, -.4, .1), (-1, -.4, .1)], topi=lambda u: (bubut([(0, .98 * u), (.38 * u, .92 * u), (.72 * u, .62 * u), (.82 * u, .30 * u), (.74 * u, .10 * u), (.42 * u, .10 * u)], mat('sorban', '#f8f2e2', .9, benjol=.5, frek=9), (-.06 * u, 0, 0), sudut=0), bubut([(0, .98 * u), (.20 * u, .98 * u), (.16 * u, 1.14 * u), (0, 1.20 * u)], mat('kopiah', '#b0342c', .8), (-.06 * u, 0, 0)), bola(.34 * u, (.33 * u, 0, -.56 * u), mat('janggut', '#efeae0', .85, benjol=.6, frek=9), (.60, .82, 1.05))))
    k = kayu('meja damaskus', '#8a5230', '#5a3320', .8, 'X', .4, .3); kubus((3.7, 1.55, .16), (-.95, -.75, .76), k, .04); [kubus((.22, .22, .72), (-.95 + a, -.75 + b, .36), k, .03) for a in (-1.6, 1.6) for b in (-.56, .56)]
    kt, tn = mat('kertas damaskus', '#f7edd2', .9, benjol=.12, frek=16), mat('tinta damaskus', '#2b2330', .9); kubus((1.55, 1.12, .015), (-.72, -.92, .85), kt, .004, (0, 0, .05)); r = _acak(3)
    for j in range(5): [kubus((l, .026, .004), (-.10 - .30 * i - l / 2, -.56 - .16 * j, .860), tn, 0, (0, 0, .05)) for i, l in enumerate([r.uniform(.14, .26) for _ in range(4 if j < 3 else 2)])]
    [kubus((1.45, 1.05, .02), (-2.25 + .02 * i, -.92 + .01 * i, .85 + .022 * i), kt, .003, (0, 0, -.12 + .03 * (i % 3))) for i in range(5)]; antara((-.50, -.66, 1.12), (-.36, -.92, .87), .024, mat('pena buluh', '#8a6a34', .8)); bubut([(0, 0), (.17, 0), (.20, .16), (.09, .22), (.09, .26), (0, .22)], mat('tempat tinta', '#2f7f8f', .2, lapis=.8), (.58, -.52, .84))
    # papan pasir dengan goresan jari
    kubus((2.5, 1.75, .14), (2.45, -.95, .13), kayu('papan pasir', '#b9783f', '#7d4a24', .9, 'X', .5, .2), .04, (0, 0, -.14)); [kubus(u, (2.45 + p * cos(-.14) - q * sin(-.14), -.95 + p * sin(-.14) + q * cos(-.14), .27), kayu('bingkai pasir', '#8a5230', '#5a3320', 1, 'X'), .02, (0, 0, -.14)) for u, p, q in (((2.5, .1, .18), 0, .83), ((2.5, .1, .18), 0, -.83), ((.1, 1.75, .18), 1.2, 0), ((.1, 1.75, .18), -1.2, 0))]
    c, s_ = cos(-.14), sin(-.14); gr = [((-.85 + .30 * i, .42), (-.90 + .30 * i, -.12)) for i in range(5)] + [((.62 + .22 * i, .30), (.60 + .22 * i, -.10)) for i in range(2)] + [((-.9, -.42), (.75, -.38))]
    def psr(i, j):
        p, q = (i - .5) * 2.3, (j - .5) * 1.56; h = .27 + .012 * _nn(p * 6, q * 6, 3)
        for (a, b), (e, f) in gr: d = V((e - a, f - b)); t_ = max(0, min(1, ((p - a) * d.x + (q - b) * d.y) / d.length_squared)); h -= .075 * exp(-((p - a - d.x * t_) ** 2 + (q - b - d.y * t_) ** 2) / .0035)
        return 2.45 + p * c - q * s_, -.95 + p * s_ + q * c, h
    lembar(psr, 190, 130, lapisan('pasir halus', [(0, '#9a7440'), (.75, '#d9b577'), (1, '#efd8a8')], .195, .285, 0, 1)); bubut([(0, 0), (.42, 0), (.18, .10), (.12, .7), (.42, .86), (.46, .95), (0, .88)], mat('perunggu damaskus', '#b98a3e', .3, logam=1), (-3.9, -.25, .06)); bola(.09, (-3.6, -.35, 1.08), pijar('api damaskus', '#ffcf6a', 12), (.8, .8, 1.7), 16)
    langit([(-1, '#c9a878'), (0, '#ffeccb'), (.25, '#bfe0f5'), (1, '#5b9fe2')], .75); matahari((.50, .42, -.60), 3.0, '#ffe2b5', 2); lampu((-5, -8, 6), 760, 4, '#ffeed2', (0, 0, 1)); kamera((.25, -9.2, 4.1), (.15, .3, 1.52), 36); return dict(terang=.1)

def _kincir(x, y, z, s=1):
    """Kincir angin Belanda berbadan kayu dan beratap jerami."""
    with Kumpul() as g:
        bubut([(0, 0), (1.5, 0), (1.05, 3.6), (0, 3.6)], mat('badan kincir', '#8a5a3a', .85, ragam=.2, gelap='#6b4429'), seg=8); bubut([(1.2, 3.55), (1.15, 3.7), (.7, 4.5), (0, 4.8)], mat('atap kincir', '#5a4a3a', .95), seg=24); kubus((.5, .1, .9), (0, -1.38, .5), mat('pintu kincir', '#3f6a4c', .8), .02); b = mat('bilah kincir', '#6b4429', .8); ky = mat('kain kincir', '#f3ead2', .9)
        for i in range(4):
            a = .5 + i * pi / 2; d, n = V((cos(a), 0, sin(a))), V((-sin(a), 0, cos(a))); O = V((0, -1.45, 3.9)); antara(O, O + d * 3.0, .06, b); P = [O + d * .7 + n * .08, O + d * 2.95 + n * .08, O + d * 2.95 + n * .68, O + d * .7 + n * .68]; jala('kain kincir', [tuple(p) for p in P], [(0, 1, 2, 3)], ky); [antara(O + d * q + n * .05, O + d * q + n * .70, .025, b) for q in (.7, 1.25, 1.8, 2.35, 2.95)]
        bola(.2, (0, -1.5, 3.9), b)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def br7s_cerita_leiden():
    """Belanda tahun 1585: seorang ahli hitung dengan buku tipis tentang persepuluhan. Di luar jendela ada kanal dan kincir angin."""
    ddg = mat('dinding kamar belanda', '#d9c39a', .95, benjol=.12, frek=9); lb = kayu('lambri belanda', '#7a4a2a', '#52301c', .6, 'Z', .45, .25); kubus((30, .3, 5.0), (0, 4.9, -1.0), lb, .02)
    for u, p in (((9.4, .3, 8), (-6.8, 5, 5.6)), ((9.4, .3, 8), (8.6, 5, 5.6)), ((6.0, .3, 5), (.9, 5, 7.1))): kubus(u, p, ddg, 0)
    kz = kayu('kusen belanda', '#6b4123', '#472a18', 1, 'Z', .5, .2); [kubus((.22, .4, 3.3), (x, 4.75, 3.05), kz, .03) for x in (-2.05, .9, 3.85)]; [kubus((6.1, .4, .22), (.9, 4.75, z), kz, .03) for z in (1.55, 4.65)]; [antara((-2.0 + .74 * i, 4.72, 1.6), (-2.0 + .74 * i, 4.72, 4.6), .018, mat('timah kaca', '#4a4f58', .5, logam=.6)) for i in range(1, 8) if i != 4]; [antara((-2.0, 4.72, 1.55 + .62 * i), (3.85, 4.72, 1.55 + .62 * i), .018, mat('timah kaca', '#4a4f58', .5, logam=.6)) for i in range(1, 5)]
    # pemandangan: kanal, rumah berdinding bata, kincir
    kubus((90, 60, .2), (0, 45, -.6), mat('padang belanda', '#8fbb62', .95, ragam=.3, gelap='#74a04c'), 0); kubus((90, 7, .1), (0, 20, -.42), mat('kanal', '#5fa6c4', .06, lapis=1, benjol=.25, frek=1.5), 0); _kincir(3.9, 30, -.4, 1.12)
    for i, (x, w) in enumerate(((-6.6, '#b5523a'), (-3.4, '#c98a4c'), (-.4, '#9c4a3a'))): kubus((2.9, 3, 4.2), (x, 28, 1.6), mat('rumah belanda%d' % i, w, .9), .03); [kubus((2.9 - .72 * k, 3, .5), (x, 28, 3.9 + .5 * k), mat('rumah belanda%d' % i, w, .9), .02) for k in range(4)]; [kubus((.55, .1, .95), (x + a, 26.46, z), mat('jendela belanda', '#f3ead2', .5), .02) for a in (-.75, .75) for z in (1.0, 2.8)]
    # meja dan orangnya
    k = kayu('meja belanda', '#8a5230', '#573019', .7, 'X', .35, .4); kubus((11, 4.3, .28), (0, -.2, -.14), k, .06); kubus((6.6, 3.0, .02), (.1, -.75, .01), mat('taplak hijau', '#2f5f4c', .95, benjol=.2, frek=30), .005)
    _boneka((-2.15, 1.75, -.9), (-2.05, 1.45, 1.02), [(-2.75, -.45, .16), (-1.20, -.35, .62)], [(-2.4, 1.6, -2.6), (-2.1, 1.6, -2.6)], -pi / 2 + .30, -pi / 2 + .42, .26, 1.86, '#2b2f3c', '#2b2f3c', rambut='#8a5a34', kulit='#e6b98f', panjang=True, topi=lambda u: (bubut([(0, 1.12 * u), (.42 * u, 1.10 * u), (.48 * u, 1.0 * u), (.58 * u, .46 * u), (.86 * u, .40 * u), (.86 * u, .34 * u), (.50 * u, .34 * u)], mat('topi belanda', '#2b2f3c', .85), (-.16 * u, 0, .10 * u), sudut=30), bola(.30 * u, (.36 * u, 0, -.50 * u), mat('janggut cokelat', '#8a5a34', .8, benjol=.6, frek=9), (.6, .8, .95))))
    kr = mat('kerah lipit', '#fffdf6', .8); lembar(lambda i, j: (lambda a, q: (-2.03 + q * cos(a), 1.40 + q * sin(a) * .92, 1.10 + .055 * j * sin(a * 26) - .10 * j + .05 * sin(a)))(2 * pi * i, .22 + .62 * j), 260, 5, kr, tebal=.02)
    # buku tipis, pena, koin, timbangan kecil
    kubus((1.55, 2.05, .10), (.55, -1.0, .075), mat('kertas buku tipis', '#efe3c4', .9), .01, (0, 0, .12)); kubus((1.60, 2.10, .03), (.55, -1.0, .14), mat('sampul buku tipis', '#f6ecd2', .85, benjol=.1, frek=14), .008, (0, 0, .12)); _tulis('DE', .20, .50, -.36, .158, '#5a2a1c', .12); _tulis('THIENDE', .27, .53, -.66, .158, '#5a2a1c', .12); [kubus((w, .022, .003), (.57 + .015 * i, -.98 - .13 * i, .157), mat('cetakan buku', '#4a3a30', .9), 0, (0, 0, .12)) for i, w in enumerate((1.0, .8, 1.05))]; _tulis('1585', .20, .64, -1.62, .158, '#5a2a1c', .12)
    kn = [mat('koin%d' % i, w, .3, logam=1, benjol=.15, frek=16) for i, w in enumerate(('#d9b25a', '#c9ced8'))]; r = _acak(5)
    for x, y, n, q in ((2.35, -.55, 7, 0), (2.95, -.85, 5, 0), (2.45, -1.35, 4, 1), (3.15, -1.55, 3, 1), (3.55, -.45, 6, 0)): [silinder(.24, .06, (x + r.uniform(-.02, .02), y + r.uniform(-.02, .02), .025 + .065 * i), kn[q], .012, seg=40) for i in range(n)]
    antara((-1.22, -.36, .66), (-1.06, -.80, .06), .02, mat('tangkai pena belanda', '#e6dcc4', .6)); lembar(lambda i, j: (-1.24 + .34 * j + (i - .5) * .22 * sin(pi * min(1, .15 + .85 * j)) ** .7, -.33 + .26 * j, .68 + 1.0 * j - .10 * abs(i - .5)), 6, 18, mat('bulu pena belanda', '#fdfbf4', .8), tebal=.012); kubus((1.5, 1.05, .015), (-1.35, -1.05, .03), mat('kertas hitung', '#f3e8cc', .9), .004, (0, 0, -.08)); [kubus((.9 - .1 * (i % 2), .02, .003), (-1.42, -.75 - .15 * i, .040), mat('tinta belanda', '#3a3440', .9), 0, (0, 0, -.08)) for i in range(5)]
    bubut([(0, 0), (.24, 0), (.26, .22), (.12, .30), (.12, .36), (0, .32)], mat('botol tinta belanda', '#1b2436', .12, lapis=1), (-3.0, -.95, .02)); bubut([(0, 0), (.42, 0), (.44, .05), (.14, .12), (.12, .5), (.2, .54), (0, .54)], mat('kaki lilin belanda', '#c9973c', .25, logam=1), (4.3, .55, 0)); silinder(.11, .85, (4.3, .55, .52), mat('lilin belanda', '#f7efda', .5, sss=.5), .02)
    langit([(-1, '#a99a7a'), (0, '#e9f3f8'), (.2, '#a9d2f0'), (1, '#6aa6dc')], .85); matahari((.25, -.75, -.55), 2.2, '#fff0d4', 2); lampu((-5.5, -6, 6.5), 860, 3.2, '#fff0d4', (0, 0, .5)); lampu((6, -6, 6), 340, 4, '#ffe6c0', (0, 0, .5)); kamera((.1, -8.8, 4.0), (.1, .3, 1.55), 35); return dict(terang=.12)

# ---------- benda alat, 1 satuan = 10 satuan SVG ----------
def _atas(kuat=2.4): langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, -.45, -.9), kuat, '#fff3e0', 6)
def br7_pita():
    """Sepotong pita ukur kuning yang cekung, 36 x 9 satuan, penuh dari kiri ke kanan; garis dan angkanya digambar kode."""
    lembar(lambda i, j: ((i - .5) * 40, .45 * (2 * j - 1) ** 2, (j - .5) * 7.0), 2, 40, mat('pita ukur kuning', '#ffd84a', .5, lapis=.25, pijar=.5), tebal=.12); [kubus((40, .16, .16), (0, .40, s_ * 3.45), mat('tepi pita', '#e8b02a', .4, pijar=.1), .05) for s_ in (-1, 1)]; _terang(2.5); kamera_datar(36, 0); return dict(tembus=True)
def br7_pin():
    """Pin penunjuk merah 6 x 8 satuan; ujungnya di tengah tepi bawah."""
    m = mat('pin', '#e0382a', .25, lapis=.9); bubut([(0, -3.9), (.10, -3.75), (.75, -2.1), (1.65, -.45), (2.15, .75), (2.25, 1.45), (2.05, 2.35), (1.5, 3.15), (.75, 3.6), (0, 3.72)], m, sudut=60); cakram(0, -2.1, 1.45, .95, .5, mat('mata pin', '#fffdf6', .4, lapis=.5), .08); _terang(2.6); kamera_datar(8, 0); return dict(tembus=True)
def br7_batang():
    """Batang cokelat utuh tanpa garis potongan dilihat dari atas, 34 x 11 satuan; mukanya 32 x 9 satuan."""
    o = _cokelat(3.2, .9, .16, _mc()); o.scale = (10, 10, 10); _atas(2.6); kamera_datar(34, 89.9); return dict(tembus=True)
def br7_lubang():
    """Dua lubang nampan semai dilihat dari atas, masing-masing 4 x 4 satuan: kosong dan berisi bibit."""
    h, t = mat('nampan atas', '#38404e', .5, lapis=.3), mat('tanah atas', '#53392a', .95, benjol=.9, frek=9, jarak=.05, ragam=.5, gelap='#3a261c'); dn = [mat('daun atas%d' % i, w, .45, lapis=.3) for i, w in enumerate(('#5cc24c', '#86d65c'))]
    for x in (-2, 2): kubus((4, 4, .2), (x, 0, -.5), t, 0); [kubus(u, (x + p, q, w), h, .06) for u, p, q, w in (((.42, 4.02, .8), -1.8, 0, .02), ((.42, 4.02, .8), 1.8, 0, .02), ((4.02, .42, .8), 0, 1.8, 0), ((4.02, .42, .8), 0, -1.8, 0))]
    for i in range(4):
        a = pi / 4 + i * pi / 2 + .12; l = 1.72 if i % 2 else 1.5; F, S = V((cos(a), sin(a), 0)), V((-sin(a), cos(a), 0)); lembar(lambda u, v: tuple(V((2, 0, .3)) + F * l * v + S * (u - .5) * 1.35 * sin(pi * min(1, .10 + .9 * v)) ** .8 + V((0, 0, .5 * v - .5 * v * v - .35 * abs(u - .5) + .06 * (i % 2)))), 6, 12, dn[i % 2])
    bola(.24, (2, 0, .5), dn[1], (1, 1, .6)); _atas(2.4); kamera_datar(8, 89.9); return dict(terang=.08)
def br7_tabung():
    """Toples kaca lurus 14 x 26 satuan untuk alat tuang. Isinya digambar kode di belakang gambar: x = -5,5 sampai 5,5 dan alasnya di z = -11,4."""
    g = mat('kaca tabung', '#e8f6fc', .06, lapis=1, alfa=.06); wadah(6.0, 23.6, .45, g, (0, 0, -12.2), dasar=.7, bulat=.9); r = mat('rangka tabung', '#bfe0ee', .12, lapis=1, alfa=.85); bubut([(5.55, 11.1), (6.15, 11.0), (6.55, 11.3), (6.55, 11.75), (6.1, 11.95), (5.55, 11.8)], r); bubut([(0, -12.25), (5.6, -12.25), (6.05, -11.95), (6.05, -11.45), (0, -11.45)], r); [kubus((.36, .06, 19), (s_, -5.92, .4), mat('kilau tabung', '#ffffff', .3, pijar=.9, alfa=.5), .03) for s_ in (-3.9,)]; _terang(2.4); kamera_datar(26, 0); return dict(tembus=True)
def br7_gelas():
    """Gelas bergagang 10 x 9 satuan untuk alat takar. Isinya digambar kode: x = -3,9 sampai 2,3 dan alasnya di z = -3,5, setinggi 6,6."""
    X = -.8; g = mat('kaca gelas', '#e8f6fc', .06, lapis=1, alfa=.07); r = mat('rangka gelas', '#bfe0ee', .12, lapis=1, alfa=.85); wadah(3.5, 7.6, .4, g, (X, 0, -4.1), dasar=.6, bulat=.4); bubut([(3.1, 3.1), (3.55, 3.05), (3.75, 3.25), (3.72, 3.5), (3.1, 3.5)], r, (X, 0, 0)); bubut([(0, -4.15), (3.2, -4.15), (3.55, -3.95), (3.55, -3.55), (0, -3.55)], r, (X, 0, 0)); pipa([(X + 3.4, 0, 2.0), (X + 4.9, 0, 2.1), (X + 5.4, 0, .4), (X + 4.8, 0, -1.6), (X + 3.4, 0, -2.0)], .36, r); kubus((.3, .06, 5.4), (X - 2.2, -3.42, .1), mat('kilau gelas', '#ffffff', .3, pijar=.9, alfa=.5), .03); _terang(2.4); kamera_datar(10, 0); return dict(tembus=True)
def br7_loyang():
    """Kue cokelat di loyang persegi panjang dilihat dari atas, 26 x 20 satuan; kuenya 24 x 18 satuan."""
    b = mat('loyang', '#c3cad6', .25, logam=.9); kubus((25.8, 19.8, .4), (0, 0, -1.2), b, .5, seg=5); [kubus(u, p, b, .3) for u, p in (((25.9, .8, 1.6), (0, 9.5, -.6)), ((25.9, .8, 1.6), (0, -9.5, -.6)), ((.8, 18.4, 1.5), (12.5, 0, -.6)), ((.8, 18.4, 1.5), (-12.5, 0, -.6)))]
    lembar(lambda i, j: ((x := (i - .5) * 24.2), (y := (j - .5) * 18.2), .10 * _nn(x * .35, y * .35, 2) + .04 * _nn(x * 1.4, y * 1.4, 5)), 200, 150, mat('kue cokelat', '#9a5f39', .62, ragam=.35, gelap='#7d4727', frek=.5, benjol=.3, frek2=.4, jarak=.05)); r = _acak(6)
    for i in range(70): c = kubus((r.uniform(.35, .6), r.uniform(.3, .5), .3), (r.uniform(-11.6, 11.6), r.uniform(-8.6, 8.6), .30), mat('keping cokelat%d' % (i % 3), ('#4a2614', '#5b2f1b', '#f0dcb4')[i % 3], .4, lapis=.4), .08, (r.uniform(-.2, .2), r.uniform(-.2, .2), r.uniform(0, 3))); _atas(2.4); kamera_datar(26, 89.9); return dict(tembus=True)
def br7_kolam():
    """Bak kaca dengan dua keran, 36 x 22 satuan. Airnya digambar kode: x = -13 sampai 13, z = -9,6 sampai 4,4. Mulut keran kiri di x = -8, keran kanan di x = 8, di z = 6,6."""
    g = mat('dinding bak', '#dff1fb', .1, lapis=1, alfa=.7); b = mat('alas bak', '#7c8ba3', .4, lapis=.4); [kubus((.5, 1.8, 15.2), (s_ * 13.25, 0, -2.4), g, .1) for s_ in (-1, 1)]; kubus((28.0, 2.2, .9), (0, 0, -10.1), b, .2); [kubus((.9, 2.2, .6), (s_ * 13.25, 0, 5.2), b, .2) for s_ in (-1, 1)]; kn = mat('kuningan keran', '#e0a63c', .2, logam=1)
    for s_, w in ((-1, BIRU), (1, JINGGA)): pipa([(s_ * 18.4, 0, 8.6), (s_ * 12.0, 0, 8.6), (s_ * 8.5, 0, 8.6), (s_ * 8.0, 0, 8.2), (s_ * 8.0, 0, 7.0)], .62, kn, jenis='POLY'); bubut([(.6, 0), (.86, 0), (.86, .5), (.6, .5)], kn, (s_ * 8, 0, 6.6)); silinder(.34, 1.0, (s_ * 11.2, 0, 9.0), kn, .05); kubus((2.6, .62, .5), (s_ * 11.2, 0, 10.1), mat('gagang' + w, w, .35, lapis=.7), .2); bubut([(.0, 0), (.95, 0), (.95, .8), (0, .8)], kn, (s_ * 13.2, 0, 8.6), rot=(0, pi / 2, 0))
    _terang(2.5); kamera_datar(36, 0); return dict(tembus=True)
def br7_bilah():
    """Tiga bilah kayu 34 x 5 satuan bertumpuk: biru, jingga, dan kayu polos; panjang tiap bilah 32 satuan."""
    for y, a, b in ((5, '#4b72ee', '#3557cf'), (0, '#f39a3c', '#d97a1c'), (-5, '#ead2a6', '#cfae78')): kubus((32, 3.9, 1.4), (0, y, 0), kayu('bilah' + a, a, b, .7, 'X', .42, .3), .22, seg=5)
    _atas(2.2); kamera_datar(34, 89.9); return dict(tembus=True)
def br7_kaus():
    """Kaus di gantungan 8 x 9 satuan untuk alat potongan harga."""
    with Kumpul() as g: _kaus('#2f8f8a', 1, '#ffffff'); kubus((.50, .03, .72), (.98, -.16, -.62), mat('label kaus', '#fffdf5', .7), .02, (0, .12, 0))
    induk(g.isi, (0, 0, 4.0), (0, 0, 0), 2.85); _terang(2.6); kamera_datar(9, 0); return dict(tembus=True)
