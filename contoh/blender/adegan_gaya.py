from kit import *
from adegan_fisika import cemara, lilin, kertas, buku, pohon
from adegan_ipa import kolom

def roda(x, y, r, m, t=.11):
    # roda kayu berjari-jari, sumbunya sejajar sumbu y
    bubut([(r - .13, -t / 2), (r, -t / 2), (r, t / 2), (r - .13, t / 2), (r - .13, -t / 2)], m, (x, y, r), rot=(rad(90), 0, 0)); silinder(.13, t * 2.2, (x, y + t * 1.1, r), m, .02, (rad(90), 0, 0))
    for i in range(8):
        a = 2 * pi * i / 8 + .2; antara((x + .1 * cos(a), y, r + .1 * sin(a)), (x + (r - .1) * cos(a), y, r + (r - .1) * sin(a)), .035, m)

def gaya_1():
    """Gerobak yang berhenti di jalan batu dekat bangunan bertiang."""
    b = mat('batu jalan', '#d3bf9c', .9, benjol=.6, frek=5, jarak=.05, ragam=.45, gelap='#a8926c'); kubus((60, 40, .2), (0, 6, -.14), mat('tanah', '#c0a473', .95, benjol=1, frek=3, jarak=.12, ragam=.5), 0)
    for j in range(7):
        x = -13 + (j % 2) * .5
        while x < 14: w = random.uniform(.9, 1.5); kubus((w - .05, .86, .16), (x + w / 2, -3.2 + j * .9, -.05 + random.uniform(-.012, .012)), b, .05); x += w
    k = kayu('gerobak', '#a9713f', '#6a4122', 1.2, 'X', .6); k2 = kayu('roda', '#7f5230', '#4d2e18', 1.4, 'X', .6)
    for y in (-.95, .95): roda(0, y, .72, k2)
    antara((0, -1.0, .72), (0, 1.0, .72), .06, k2)
    for i in range(6): kubus((2.7, .26, .07), (0, -.68 + i * .272, .86), k, .012)
    for y in (-.8, .8):
        for z in (1.08, 1.32): kubus((2.7, .05, .16), (0, y, z), k, .012)
        for x in (-1.25, 0, 1.25): kubus((.08, .08, .72), (x, y * 1.03, 1.1), k2, .01)
    for z in (1.08, 1.32): kubus((.05, 1.55, .16), (-1.33, 0, z), k, .012)
    for y in (-.5, .5): antara((1.2, y, .84), (3.5, y * .8, .10), .055, k2)
    antara((3.35, -.55, .15), (3.35, .55, .15), .045, k2)
    g = mat('karung', '#d9c49a', .95, benjol=.7, frek=22, jarak=.02, ragam=.3)
    for x, y, z, r in [(-.8, -.3, 1.22, .45), (-.1, .3, 1.24, .47), (.65, -.25, 1.2, .44), (-.35, -.1, 1.72, .42), (.35, .1, 1.7, .4)]: bola(r, (x, y, z), g, (1.1, .85, .85), 40, goyang=.12, frek=2)
    m = mat('marmer', '#f1e6d3', .6, benjol=.25, frek=6, jarak=.02, ragam=.14, gelap='#d9c8ab')
    for i in range(3): kubus((22 - i * .7, 7 - i * .7, .3), (-3, 8.5, .15 + i * .3), m, .03)
    for i in range(9): kolom(-12 + i * 2.35, 6.1, .9, 5.0, .46, m)
    kubus((21, 5.6, .8), (-3, 8.5, 6.65), m, .03); kubus((21.6, 6.2, .22), (-3, 8.5, 7.15), m, .03); kubus((20, .3, 5.2), (-3, 9.6, 3.4), mat('dinding', '#c98f66', .85), .02)
    for x, y, t in [(9.6, 8, 6.4), (11.6, 11, 7.6), (14.5, 9, 6.0)]: cemara(x, y, -.1, t, '#4b6b4c')
    langit([(-1, '#c9b088'), (0, '#f6e6c8'), (.12, '#cfe0ea'), (.5, '#8fbbe0'), (1, '#5f97d0')], .8, ([(-1, '#f6e6c8'), (0, '#f8ead0'), (.1, '#cfe2ee'), (.4, '#8dbce4'), (1, '#5f97d0')], 1)); matahari((.55, .62, -.55), 4.2, '#ffe2b4', 1); kamera((2.9, -10.2, 2.3), (.25, 0, 1.55), 42); return dict(terang=0)

def gaya_2():
    """Dua papan miring yang berhadapan: bola turun di kiri dan naik di kanan."""
    m = kayu('meja', '#9a6236', '#5f381b', 1.0, 'X', .45, .25)
    for i in range(9): kubus((12, .38, .1), (0, -1.6 + i * .4, -.05), m, .012)
    kubus((14, .1, 6), (0, 2.6, 2.5), mat('dinding', '#cdb892', .95, benjol=.4, frek=3, jarak=.03, ragam=.25), 0)
    p = kayu('papan', '#d9a566', '#a97439', 1.6, 'X', .42, .3); L = 2.05; t = rad(17); u = rad(8)
    def papan(x0, arah, sudut, pj):
        c, s = cos(sudut), sin(sudut); tx, tz = x0 + arah * pj / 2 * c, .09 + pj / 2 * s; r = (0, -arah * sudut, 0)
        kubus((pj, .34, .07), (tx, 0, tz), p, .012, r)
        for y in (-.14, .14): kubus((pj, .05, .06), (tx - arah * .06 * s, y, tz + .06 * c), p, .01, r)
        for y in (-.12, .12): kubus((.07, .07, pj * s), (x0 + arah * (pj - .12) * c, y, pj * s / 2), p, .01)
    papan(-.32, -1, t, L); papan(.32, 1, u, L * 1.02); kubus((.70, .34, .07), (0, 0, .085), p, .012)
    for y in (-.14, .14): kubus((.70, .05, .06), (0, y, .145), p, .01)
    k = mat('kuningan', '#d8a23a', .16, logam=1); d = 1.45; bola(.085, (-.32 - d * cos(t) + .12 * sin(t), 0, .09 + d * sin(t) + .125 * cos(t)), k)
    h = mat('bayangan bola', '#d8a23a', .3, logam=1, tembus=.75)
    for q in (.95, .5): bola(.085, (-.32 - q * cos(t) + .12 * sin(t), 0, .09 + q * sin(t) + .125 * cos(t)), h)
    for q in (.4, 1.0, 1.6): bola(.085, (.32 + q * cos(u) - .12 * sin(u), 0, .09 + q * sin(u) + .125 * cos(u)), h)
    buku((-1.75, 1.15, 0), (.62, .46, .11), '#7b3b2e', .15); buku((-1.72, 1.17, .11), (.56, .42, .09), '#2e5b73', -.1); lilin((-1.0, 1.05, 0), .30, 2.2); lilin((1.75, 1.0, 0), .38, 2.2); kertas((.75, -.85, .001), (.62, .46), .12); kertas((-.95, -.80, .001), (.62, .46), -.2)
    kc = pijar('jendela', '#dcecff', 2.2); kubus((1.5, .06, 1.7), (.4, 2.52, 2.05), kc, .01); kj = kayu('kusen', '#7f5230', '#4d2e18', 1, 'X', .6)
    for x in (-.38, .4, 1.18): kubus((.08, .14, 1.8), (x, 2.48, 2.05), kj, .01)
    for z in (1.17, 2.05, 2.93): kubus((1.66, .14, .08), (.4, 2.48, z), kj, .01)
    langit([(-1, '#4a3626'), (0, '#8a7458'), (1, '#dfe8f0')], .5); lampu((-2.8, -2.6, 3.2), 190, 1.2, '#ffe0b4', (0, 0, .2)); lampu((2.8, -2.2, 2.6), 90, 1.8, '#cfe0ff', (0, 0, .2)); lampu((.4, 2.2, 2.4), 60, 1.2, '#e2efff', (0, 0, 0)); kamera((.15, -5.1, 1.75), (.02, 0, .50), 43, 6, (0, 0, .3)); return dict(terang=.25)

def gaya_3():
    """Buku terbuka, pena bulu, dan lilin di meja tulis."""
    m = kayu('meja', '#7d4a28', '#472513', 1.0, 'X', .35, .4)
    for i in range(8): kubus((6, .38, .1), (0, -1.4 + i * .4, -.05), m, .012)
    kubus((8, .1, 5), (0, 2.1, 2), mat('dinding', '#3f4f52', .95, benjol=.3, frek=4, jarak=.02, ragam=.25), 0)
    ks = mat('kertas', '#f1e6cb', .85, ragam=.12, gelap='#dccba2'); kl = mat('kulit', '#6d3524', .5, benjol=.5, frek=40, jarak=.004); W, H = .78, 1.06
    kubus((2 * W + .10, H + .08, .03), (0, 0, .02), kl, .012)
    def muka(x): return .035 + .115 * (1 - math.exp(-x * 9)) * (1 - .30 * x / W)
    for s in (-1, 1):
        lembar(lambda a, b, s=s: (s * a * W, (b - .5) * H, muka(a * W)), 60, 2, ks, tebal=0)
        for y in (-H / 2, H / 2): jala('tepi', [(s * W * i / 40, y, z) for i in range(41) for z in (.035, muka(W * i / 40))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(40)], ks, sudut=0)
        jala('tepi', [(s * W, -H / 2, .035), (s * W, H / 2, .035), (s * W, H / 2, muka(W)), (s * W, -H / 2, muka(W))], [(0, 1, 2, 3)], ks, sudut=0)
    t = mat('tinta', '#3a2b1e', .9)
    def garis(x0, x1, y, h=.012):
        n = 14; v = []
        for i in range(n + 1): x = x0 + (x1 - x0) * i / n; v += [(x, y, muka(abs(x)) + .0015), (x, y + h, muka(abs(x)) + .0015)]
        jala('baris', v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], t, sudut=0)
    for s in (-1, 1):
        a, b = (.12, .68) if s > 0 else (-.68, -.12); y = .42; garis((a + b) / 2 - .14, (a + b) / 2 + .14, y, .024); y -= .06
        while y > -.44:
            if s > 0 and -.12 < y < .16: y -= .036; continue
            x = a
            while x < b - .03: w = random.uniform(.03, .10); garis(x, min(b, x + w), y, .010); x += w + .014
            y -= .036
    # gambar lintasan melengkung di halaman kanan
    pt = [(.18 + .42 * q, .13 - .23 * q * q) for q in [i / 20 for i in range(21)]]; pipa([(x, y, muka(x) + .003) for x, y in pt], .0032, t)
    for x, y in pt[::5]: pipa([(.18, y, muka(.18) + .003), (x, y, muka(x) + .003)], .0018, t)
    pipa([(.18, .13, muka(.18) + .003), (.18, -.10, muka(.18) + .003)], .0024, t)
    # pena bulu dan botol tinta
    kc = mat('botol', '#25313d', .12, lapis=.8); bubut([(0, 0), (.11, 0), (.125, .02), (.125, .13), (.06, .17), (.055, .21), (.07, .22), (.045, .22), (.04, .17), (0, .16)], kc, (1.22, .28, 0)); q0, q1 = Vector((1.21, .28, .14)), Vector((1.62, .52, 1.02)); antara(tuple(q0), tuple(q1), .011, mat('batang bulu', '#efe6d2', .5), .004)
    bl = mat('bulu', '#f4f0e6', .8); ar = (q1 - q0).normalized(); sm = ar.cross(Vector((0, 1, 0))).normalized()
    for sisi, lebar in ((1, .12), (-1, .07)):
        v = []
        for i in range(25): f = i / 24; p = q0 + ar * ((.28 + .74 * f) * (q1 - q0).length); w = lebar * sin(pi * min(1, f * .86 + .10)) ** .7; v += [p, p + sm * sisi * w + ar * .06]
        jala('bulu', v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(24)], bl, sudut=0)
    lilin((-1.22, .55, 0), .42, 3.2); buku((-1.35, -.35, 0), (.46, .62, .13), '#2f4f45', .25); buku((1.5, 1.05, 0), (.60, .44, .14), '#7b3b2e', -.1); buku((1.48, 1.06, .14), (.54, .40, .10), '#54452c', .08)
    langit([(-1, '#20180f'), (0, '#4a3c2c'), (1, '#8a93a0')], .5); lampu((-2.6, -1.2, 2.6), 120, .9, '#ffd9a4', (0, 0, 0)); lampu((2.8, -1.8, 2.8), 70, 1.6, '#bcd2f5', (0, 0, 0)); lampu((0, 1.7, 2.6), 40, 1.2, '#ffe9cc', (0, 0, 0)); kamera((.10, -2.95, 2.25), (.08, .14, .16), 41, 8, (0, 0, .1)); return dict(terang=.3)

# ---------- benda di alat dan diagram pelajaran 8: latarnya tembus, 1 satuan Blender = 10 satuan gambar ----------
def _lampu_benda():
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .55); matahari((.5, .8, -.75), 2.3, '#fff3e0', 9)

def gaya_putaran():
    """24 sikap bola saat menggelinding ke kanan, 15 derajat tiap langkah; 24 kotak selebar 4 satuan, tinggi 3,8. Bayangannya digambar kode."""
    for i in range(24): bola_kaki(1.4, (-46 + 4 * i, 0, 1.4), 2 * pi * i / 24, 200)
    _lampu_benda(); kamera_datar(96, 20, (0, 0, 1.4)); return dict(tembus=True, terang=.1)

def _lintasan(sisi, atas, terang=0):
    kubus((35.4, 3.0, .85), (0, .1, -.435), sisi, .10); kubus((35.42, 3.02, .12), (0, .1, -.06), atas, .05); _lampu_benda(); kamera_datar(36, 20); return dict(tembus=True, terang=terang)
def gaya_rumput():
    rumput(-17.5, 17.5, -1.35, 1.5, 15000, mat('helai', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.22, .55), -.02, .045)
    return _lintasan(mat('tanah', '#7a5236', .95, benjol=1, frek=6, jarak=.08, ragam=.6), mat('dasar rumput', '#4f8436', .95))
def gaya_lantai():
    k = [kayu(f'papan {i}', a, b, .8, 'X', .3, .3) for i, (a, b) in enumerate((('#d9a363', '#b07a42'), ('#cf9654', '#a46d38'), ('#dfae72', '#b9854b')))]; x = -17.7
    for j in range(5):
        x = -17.7
        while x < 17.6: w = min(random.uniform(4, 7), 17.7 - x); w = 17.7 - x if 17.7 - x - w < 1.5 else w; kubus((w - .04, .58, .12), (x + w / 2, -1.12 + j * .605, .0), random.choice(k), .025); x += w
    return _lintasan(kayu('sisi', '#a56f3c', '#7c4e27', 1, 'X', .5), kayu('alas', '#8f5d31', '#6c4322', 1, 'X', .5))
def gaya_es():
    s = mat('salju', '#f3f8fd', .9, benjol=.6, frek=5, jarak=.05)
    for x in [-17.2 + i * .62 for i in range(56)]: bola(random.uniform(.16, .34), (x, 1.5, .0), s, (1.4, .7, .7), 24, goyang=.2)
    return _lintasan(mat('es sisi', '#7fc0ea', .12, lapis=.8, ragam=.5, gelap='#4f9bd2', frek=1.2), mat('es', '#d9f1ff', .05, lapis=1, ragam=.45, gelap='#a8dcfb', frek=.8), .45)
def gaya_licin():
    b = mat('garis', '#8fa2ff', .3, pijar=.8)
    for y in (-1.25, 1.42): kubus((35.2, .07, .03), (0, y, .005), b, .01)
    return _lintasan(mat('sisi licin', '#3b4470', .3, lapis=.6), mat('licin', '#5d6aa8', .04, logam=.7, lapis=1))

def gaya_nol():
    """Buku di meja dan peti di lantai, 36 x 20,6 satuan; panah dan tulisannya di resultan-nol.svg."""
    m = kayu('meja', '#b9793f', '#83502a', .7, 'X', .42, .25); a = rad(12); zt = -2.6; x0 = -9.6
    for j in range(5): kubus((13.2, .98, .5), (x0, -2 + j, zt - .25), m, .06)
    kubus((12.2, 4.2, .8), (x0, 0, zt - .85), m, .05); mk = kayu('kaki', '#a56a36', '#744522', .7, 'Z', .45, .2)
    for x in (-5.7, 5.7):
        for y in (-1.9, 1.9): kubus((.7, .7, 4.4), (x0 + x, y, zt - 2.7), mk, .06)
    with Kumpul() as g:
        s = mat('sampul', '#2f6f8f', .45, lapis=.3, benjol=.15, frek=20); kubus((5.3, 3.5, 1.0), (.08, 0, .6), mat('kertas', '#f4ead2', .9, benjol=.5, frek=30, jarak=.03), .03)
        for z in (.06, 1.14): kubus((5.7, 3.8, .12), (0, 0, z), s, .05)
        kubus((.14, 3.8, 1.2), (-2.82, 0, .6), s, .05); kubus((3.0, 1.0, .02), (.1, .3, 1.205), mat('label', '#f0d9a0', .6), .005)
    induk(g.isi, (x0, 0, zt), (0, 0, rad(7)))
    # lantai dan peti
    x1, zl = 8.7, -4.3; k = [kayu(f'lantai {i}', p, q, .8, 'X', .45, .2) for i, (p, q) in enumerate((('#cfa06a', '#a87843'), ('#c5945c', '#9b6c3a'), ('#d8ad79', '#b28450')))]
    for j in range(6):
        x = -8.1
        while x < 8.0: w = min(random.uniform(3, 6), 8.1 - x); w = 8.1 - x if 8.1 - x - w < 1 else w; kubus((w - .05, .98, .45), (x1 + x + w / 2, -2.5 + j, zl - .225), random.choice(k), .04); x += w
    z = zl; L = 4.8; p = kayu('peti', '#d8a262', '#a9733c', .8, 'X', .5, .1); pt = kayu('peti tegak', '#c98f50', '#96622f', .8, 'Z', .5, .1); c = z + L / 2; xc = 8.4; pk = mat('paku', '#5a5f6b', .35, logam=1)
    for i in range(5):
        for y in (-1, 1): kubus((L - .1, .22, L / 5 - .05), (xc, y * (L / 2 - .15), z + L / 5 * (i + .5)), p, .03)
        for s in (-1, 1): kubus((.22, L - .5, L / 5 - .05), (xc + s * (L / 2 - .15), 0, z + L / 5 * (i + .5)), p, .03)
        kubus((L - .1, L / 5 - .05, .22), (xc, -L / 2 + L / 5 * (i + .5), z + L - .1), p, .03)
    for s in (-1, 1):
        kubus((.62, .2, L), (xc + s * (L / 2 - .31), -L / 2 - .05, c), pt, .04); kubus((L - 1.2, .2, .62), (xc, -L / 2 - .05, c + s * (L / 2 - .31)), p, .04)
        for t in (-1, 1): silinder(.09, .06, (xc + s * (L / 2 - .31), -L / 2 - .12, c + t * (L / 2 - .3)), pk, .02, (pi / 2, 0, 0))
    _lampu_benda(); kamera_datar(36, 12); return dict(tembus=True, terang=0)

def gaya_bola():
    """Bola di lapangan pada sore hari."""
    kubus((160, 120, .2), (0, 50, -.1), mat('lapangan', '#4d8033', .95, ragam=.5, frek=.4), 0); h = mat('helai', '#78b04a', .7, ragam=.6, gelap='#447f2d', frek=.5)
    rumput(-2.6, 2.6, -3.0, 1.5, 42000, h, (.05, .13), 0, .007); rumput(-8, 8, 1.5, 9, 60000, h, (.07, .16), 0, .012); rumput(-22, 22, 9, 30, 50000, h, (.1, .22), 0, .035)
    bola_kaki(.22, (.42, -.55, .215), .9, 420); g = mat('gawang', '#f6f6f2', .4)
    for x in (-3.4, 1.6): antara((x, 13, 0), (x, 13, 2.3), .06, g)
    antara((-3.45, 13, 2.3), (1.65, 13, 2.3), .06, g)
    for i in range(11): kubus((.012, .012, 2.3), (-3.4 + i * .5, 13.6, 1.15), g, 0)
    for i in range(6): kubus((5, .012, .012), (-.9, 13.6, i * .45), g, 0)
    for x, y, s in [(-13, 30, 2.4), (-7, 34, 2.9), (2, 36, 2.6), (9, 31, 2.3), (15, 33, 2.8), (-20, 35, 2.9), (21, 34, 2.6)]: pohon(x, y, 0, s, random.choice(('#5f9a4a', '#79a847', '#4f8a45')))
    langit([(-1, '#7f8f5a'), (0, '#ffe7c2'), (.2, '#bfdcf2'), (1, '#6ba6e2')], .8, ([(-1, '#ffe7c2'), (0, '#ffe9c8'), (.12, '#d3e5f2'), (.5, '#7fb4e8'), (1, '#5b98d8')], 1)); matahari((.75, .35, -.42), 4.4, '#ffdca6', 1.2); kamera((-.35, -2.75, .42), (.02, .4, .30), 42, 3.5, (.42, -.55, .2)); return dict(terang=0)
