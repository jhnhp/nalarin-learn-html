from kit import *
from adegan_fisika import cemara, lilin, kertas, buku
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
