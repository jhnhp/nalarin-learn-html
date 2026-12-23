from kit import *

def pohon(x, y, z=0, s=1, w='#5f9a4a'):
    antara((x, y, z), (x, y, z + 1.3 * s), .13 * s, mat('batang', '#7a5638', .8), .09 * s); d = mat('daun', w, .85, benjol=.8, frek=3, jarak=.2, ragam=.7, frek2=1.2)
    for dx, dy, dz, r in [(0, 0, 2.0, .95), (.55, .1, 1.7, .62), (-.55, -.1, 1.75, .66), (.1, -.3, 2.6, .6)]: bola(r * s, (x + dx * s, y + dy * s, z + dz * s), d, goyang=.16, frek=2.4, seg=40)
def cemara(x, y, z=0, t=5, w='#3f6b45'):
    d = mat('cemara', w, .9, benjol=1, frek=5, jarak=.2, ragam=.7, frek2=2); bubut([(0, z)] + [(t * .13 * sin(pi * q) ** .6 * (1 - q * .45), z + .25 + q * t) for q in [i / 24 for i in range(1, 24)]] + [(0, z + .25 + t)], d, (x, y, 0), seg=32); antara((x, y, z), (x, y, z + .4), .09, mat('batang', '#7a5638', .8))
def rumah(x, y, z=0, l=6, d=4.4, t=3, dinding='#f3e7d3', atap='#c25d3c'):
    kubus((l, d, t), (x, y, z + t / 2), mat('dinding', dinding, .85, benjol=.15, frek=20), .05)
    a = mat('atap', atap, .7, ragam=.5, frek2=3)
    for s in (-1, 1):
        n = 11
        for i in range(n):
            q = (i + .5) / n; kubus((l + .8, d * .62 / n * 1.35, .10), (x, y + s * (d / 2 + .45) * (1 - q), z + t - .12 + q * 1.75), a, .035, rot=(-s * .62 if s > 0 else .62, 0, 0))
    for s in (-1, 1): jala('segitiga', [(x + s * l / 2, y - d / 2, z + t), (x + s * l / 2, y + d / 2, z + t), (x + s * l / 2, y, z + t + 1.55)], [(0, 1, 2)], mat('dinding', dinding, .85), halus=False)
    p = kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'); kubus((1.0, .08, 2.05), (x - .3, y - d / 2 - .02, z + 1.03), p, .02); k = mat('kusen', '#ffffff', .6); c = mat('jendela', '#8fc1d8', .08, lapis=.6)
    for dx in (-2, 1.7): kubus((1.25, .1, 1.15), (x + dx, y - d / 2 - .01, z + 1.65), k, .02); kubus((1.05, .1, .95), (x + dx, y - d / 2 - .04, z + 1.65), c, .01); kubus((.06, .12, .95), (x + dx, y - d / 2 - .05, z + 1.65), k, .01)

def fisika_sumur():
    L = 19; dl = 5; J = 1.15; DS = -15.2; MA = -13.0
    tanah = lapisan('tanah', [(0, '#6d6a72'), (.20, '#7d7880'), (.30, '#a08a72'), (.45, '#c79a63'), (.62, '#b9773f'), (.80, '#9a5a34'), (.93, '#5f3d28'), (1, '#4b3021')], -17, 0, .7, .22)
    def muka(x0, x1, z0, z1):
        n = 60; return jala('muka', [(x0 + (x1 - x0) * i / n, 0, z) for z in (z0, z1) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], tanah)
    muka(-L, -J, -17, 0); muka(J, L, -17, 0); muka(-J, J, -17, DS)
    rp = mat('rumput', '#7fae4d', .95, benjol=.9, frek=9, jarak=.1, ragam=.6, frek2=.7)
    for s in (-1, 1): kubus((L - J, dl, .5), (s * (L + J) / 2, dl / 2 + .001, -.2501), rp, .01)
    kubus((2 * J + .1, dl - J - .1, .5), (0, (dl + J + .1) / 2, -.2502), rp, .01)
    kubus((L - J, .16, .42), (-(L + J) / 2, 0, -.16), mat('tepi rumput', '#6d9c42', .95, benjol=1, frek=7, jarak=.1), .08); kubus((L - J, .16, .42), ((L + J) / 2, 0, -.16), mat('tepi rumput', '#6d9c42', .95, benjol=1, frek=7, jarak=.1), .08)
    b = mat('kerikil', '#9b9187', .9, ragam=.8)
    for _ in range(170):
        x, z = random.uniform(-L + .4, L - .4), random.uniform(-16.6, -1.2)
        if abs(x) > J + .5: bola(random.uniform(.07, .30) * (1.5 if z < -10 else .8), (x, .02, z), b, (1.3, .5, .8), 16, goyang=.3)
    # dinding sumur dari gelang batu
    g = mat('gelang', '#c9bda9', .85, benjol=.5, frek=6, jarak=.04, ragam=.5)
    for i in range(16):
        z = -.95 * i; bubut([(J, z - .93), (J + .16, z - .93), (J + .16, z), (J, z), (J, z - .93)], g, a0=0, a1=pi, seg=48, sudut=30)
    bubut([(J, .0), (J + .2, .0), (J + .2, .75), (J, .75), (J, 0)], g, a0=-.02, a1=pi + .02, seg=48, sudut=30)
    air = mat('air', '#3f9fe0', .06, tembus=.55, ior=1.33, pijar=.10)
    jala('dasar', [(-J, 0, DS), (J, 0, DS)] + [(J * cos(a), J * sin(a), DS) for a in [pi * i / 20 for i in range(1, 20)]], [tuple(range(21))], g)
    bubut([(0, DS), (J - .01, DS), (J - .01, MA), (0, MA)], air, a0=0, a1=pi, seg=48)
    # pipa bening supaya airnya kelihatan
    px, py, r = 0, .36, .30
    tanpa_bayang(bubut([(r, -14.6), (r + .05, -14.6), (r + .05, .9), (r, .9), (r, -14.6)], kaca('pipa', '#eaf6ff'), (px, py, 0), seg=48))
    silinder(r - .005, -2.7 + 14.6, (px, py, -14.6), mat('air pipa', '#2f97ea', .1, pijar=.55), .01)
    m = mat('pompa', '#2468d8', .28, lapis=.6); a = mat('logam', '#c9ced6', .3, logam=1)
    pipa([(px, py, .85), (px, py, 1.25), (px + .25, py, 1.55), (px + .8, py + .05, 1.55), (1.15, .45, 1.15), (1.45, .55, 1.0), (1.8, .55, 1.0)], .33, a)
    kubus((3.2, 1.6, .16), (3.0, .9, .1), mat('beton', '#cfcac2', .9), .03)
    with Kumpul() as p:
        silinder(.62, 1.7, (2.3, .55, 1.0), m, .16, (0, pi / 2, 0))
        for i in range(9): silinder(.67, .06, (2.55 + i * .15, .55, 1.0), m, .02, (0, pi / 2, 0))
        silinder(.52, .5, (1.75, .55, 1.0), a, .1, (0, pi / 2, 0)); kubus((1.5, .9, .34), (3.0, .55, .33), m, .06); kubus((.7, .5, .3), (3.1, .5, 1.72), m, .06)
    pipa([(1.95, .55, 1.4), (1.95, .55, 2.1), (2.2, .8, 2.5), (3.4, 2.2, 2.5), (5.2, 2.6, 2.5), (6.4, 2.8, 2.5)], .17, a)
    rumah(9.6, 2.9, 0, 7, 3.6, 3); pohon(-6.6, 2.6, 0, 1.45); pohon(-11.2, 3.2, 0, 1.15, '#79a847'); pohon(-15.5, 2.4, 0, 1.6); pohon(16.4, 3.0, 0, 1.3, '#79a847')
    # penanda 10 m
    k = pijar('putih', '#ffffff', 1.25); x = 2.35; y = -.35
    for z in (MA, -2.7): kubus((1.9, .06, .12), (x - .1, y, z), k, .02)
    kubus((.12, .06, -2.7 - MA), (x + .3, y, (MA - 2.7) / 2), k, .02)
    for z, s in ((MA + .1, 1), (-2.8, -1)): jala('panah', [(x + .3 - .28, y - .04, z + s * .5), (x + .3 + .28, y - .04, z + s * .5), (x + .3, y - .04, z)], [(0, 1, 2)], k, halus=False)
    teks('10 m', 2.1, (x + 3.7, y, (MA - 2.7) / 2), k, tebal=.03)
    langit([(-1, '#cfe3f2'), (0, '#e8f3fb'), (.5, '#a9d0f0'), (1, '#7fb6e8')], 1.05, ([(-1, '#8cc9f5'), (0, '#a9dafb'), (.12, '#6fbcf4'), (1, '#4a9fe6')], 1.35)); matahari((.35, .9, -1.1), 3.6)
    lampu((0, -9, -7), 260, 5, '#fff4e6', (0, 0, -8)); kamera((0, -50, -3.9), (0, 0, -4.55), 50)

def batu_bata(rj, n, z, m, t=.42, tinggi=.34, geser=0):
    for i in range(n):
        a = 2 * pi * (i + geser) / n; kubus((2 * pi * rj / n * .95, t, tinggi * .95), (rj * cos(a), rj * sin(a), z + tinggi / 2), m, .06, (random.uniform(-.03, .03), random.uniform(-.03, .03), a + pi / 2))
def paving(n, u, m, z=0, x0=0, y0=0):
    for i in range(-n, n):
        for j in range(-n, n):
            kubus((u * random.uniform(.82, .95), u * random.uniform(.82, .95), .16), (x0 + (i + (.5 if j % 2 else 0)) * u, y0 + j * u, z - .08 + random.uniform(-.018, .018)), m, .06, (random.uniform(-.03, .03), random.uniform(-.03, .03), random.uniform(-.05, .05)), 2)

def fisika_1():
    kubus((40, 40, .2), (0, 10, -.22), mat('tanah', '#b39a72', .95, ragam=.5), 0)
    paving(12, .62, mat('paving', '#c9b08c', .9, benjol=.4, frek=8, ragam=.6), 0, 0, 1)
    b = mat('batu', '#d8cbb2', .88, benjol=.6, frek=5, jarak=.05, ragam=.6)
    for k in range(3): batu_bata(1.02, 11, k * .33, b, geser=.5 * (k % 2))
    batu_bata(1.06, 9, .99, mat('batu atas', '#e6dcc6', .85, benjol=.4, frek=5, ragam=.4), .56, .2)
    k = kayu('tiang', '#9a6a3e', '#5f3c22', arah='Z'); kd = kayu('papan', '#a87545', '#6b4426', arah='X'); besi = mat('besi', '#4a4a4f', .42, logam=1, benjol=.3, frek=20, ragam=.5)
    kubus((2.5, .5, .12), (0, 0, 1.26), kd, .03); kubus((.42, .42, 2.0), (0, 0, 2.2), k, .05); kubus((.52, .52, .1), (0, 0, 3.22), k, .03)
    for z in (1.55, 2.3, 2.95): kubus((.47, .47, .08), (0, 0, z), besi, .015)
    antara((-.12, -.1, 3.05), (-1.75, -.12, 3.62), .055, besi); bola(.1, (-1.75, -.12, 3.62), kd); antara((0, 0, 3.2), (0, 0, 3.5), .05, besi); kubus((.1, .36, .22), (-.1, 0, 3.12), besi, .02)
    pipa([(.18, 0, 2.05), (.62, 0, 2.08), (.95, 0, 2.02), (1.1, 0, 1.82), (1.12, 0, 1.68)], .085, besi)
    # ember
    e = kayu('ember', '#b17f4c', '#75492a', arah='Z')
    with Kumpul() as g:
        for i in range(16): a = 2 * pi * i / 16; kubus((.155, .05, .62), (.37 * cos(a), .37 * sin(a), .31), e, .012, (.09 * cos(a + pi / 2), 0, a + pi / 2))
        for z, r in ((.12, .375), (.48, .405)): bubut([(r, z), (r + .025, z), (r + .025, z + .06), (r, z + .06), (r, z)], besi)
        silinder(.35, .02, (0, 0, .44), mat('air ember', '#6fb7dc', .03, lapis=1), .002); pipa([(.4 * cos(a), 0, .6 + .42 * sin(a)) for a in [pi * i / 12 for i in range(13)]], .014, besi)
    induk(g.isi, (1.12, -.02, 1.32), skala=.62)
    with Kumpul() as g2:
        for i in range(16): a = 2 * pi * i / 16; kubus((.155, .05, .62), (.37 * cos(a), .37 * sin(a), .31), e, .012, (.09 * cos(a + pi / 2), 0, a + pi / 2))
        for z, r in ((.12, .375), (.48, .405)): bubut([(r, z), (r + .025, z), (r + .025, z + .06), (r, z + .06), (r, z)], besi)
    induk(g2.isi, (-1.75, -.75, 0), (0, 0, .4), 1.05)
    d = mat('tembok', '#eccf9e', .92, benjol=.5, frek=4, jarak=.04, ragam=.35); kubus((14, .4, 2.0), (0, 4.6, 1.0), d, .06); kubus((14.2, .6, .16), (0, 4.6, 2.06), mat('atas tembok', '#d39366', .8, ragam=.5), .05)
    for x, y, t in [(-4.4, 6.0, 5.2), (-3.0, 7.4, 6.2), (3.7, 6.2, 5.6), (5.4, 7.2, 4.6), (-6.6, 7.2, 5.6)]: cemara(x, y, 0, t)
    h = mat('bukit', '#b8c07a', .95, ragam=.5, frek2=.3)
    for x, y, r in [(-9, 22, 9), (6, 26, 12), (17, 24, 9)]: bola(r, (x, y, -r * .62), h, (1.5, 1, 1), 64, goyang=.08)
    langit([(-1, '#d8c3a0'), (0, '#fff0d2'), (.35, '#bfe0ee'), (1, '#6fb2dc')], .95, ([(-1, '#ffe3b0'), (0, '#ffe6b8'), (.12, '#a9def8'), (1, '#58b0ea')], 1.25)); matahari((.75, .85, -.8), 4.2, '#ffe2b4', 2); kamera((-1.1, -9.6, 3.5), (-.12, 0, 1.92), 50, 5.6, (0, 0, 1.8)); return dict(terang=.15)

def fisika_2():
    paving(10, .7, mat('paving', '#c7b190', .9, benjol=.4, frek=8, ragam=.6), 0, 0, 0)
    d = mat('dinding', '#e7a667', .92, benjol=.5, frek=3, jarak=.05, ragam=.35, gelap='#c98247'); kubus((12, 1, 11.5), (0, 3.5, 5.75), d, .03); s = mat('list', '#f6ead2', .8, benjol=.2, frek=9)
    for z in (3.65, 7.25, 10.9): kubus((12.2, 1.2, .2), (0, 3.45, z), s, .05)
    kubus((60, 40, .2), (0, 10, -.22), mat('tanah', '#b39a72', .95, ragam=.5), 0); paving(9, .7, mat('paving', '#c7b190', .9, benjol=.4, frek=8, ragam=.6), 0, -12.4, 0); paving(9, .7, mat('paving', '#c7b190', .9, benjol=.4, frek=8, ragam=.6), 0, 12.4, 0)
    for x, l, t, c, cg, y in ((-10.2, 7.6, 9.4, '#f0d9a8', '#cfae72', 4.2), (10.4, 8.0, 10.2, '#e6b9a0', '#c48c70', 4.4), (-18.4, 8, 11, '#e3a37c', '#c07a54', 4.8), (18.8, 8, 8.8, '#efe0b9', '#cdb585', 4.6)):
        kubus((l, 1.4, t), (x, y, t / 2), mat('dinding lain', c, .92, benjol=.5, frek=3, jarak=.05, ragam=.35, gelap=cg), .03); kubus((l + .5, 2.0, .22), (x, y, t + .1), mat('genting', '#b5613f', .8, ragam=.5), .06)
        for z in (1.75, 5.0, 8.0):
            if z + 1 > t: continue
            for dx in (-l * .24, l * .24): kubus((1.25, .2, 1.8), (x + dx, y - .68, z), s, .03); kubus((.95, .12, 1.5), (x + dx, y - .78, z), mat('gelap', '#33424f', .15, lapis=.6), .01); kubus((.05, .16, 1.5), (x + dx, y - .80, z), s, .01)
    kh = kayu('daun jendela', '#4f8a7c', '#35655b', arah='Z'); gl = mat('gelap', '#33424f', .15, lapis=.6)
    for z in (5.5, 9.1, 1.75):
        for x in (-3.1, 3.4):
            kubus((1.35, .2, 1.95), (x, 2.98, z), s, .03); kubus((1.05, .12, 1.65), (x, 2.86, z), gl, .01); kubus((.05, .16, 1.65), (x, 2.84, z), s, .01); kubus((1.05, .16, .05), (x, 2.84, z + .2), s, .01)
            for q in (-1, 1):
                kubus((.62, .07, 1.85), (x + q * 1.02, 2.9, z), kh, .015)
                for i in range(9): kubus((.48, .05, .1), (x + q * 1.02, 2.85, z - .75 + i * .19), kh, .01, (.5, 0, 0))
    t = mat('timah', '#8f97a3', .38, logam=1, benjol=.35, frek=7, jarak=.02, ragam=.4)
    antara((0, 2.35, .35), (0, 2.35, 9.7), .17, t); pas = mat('besi', '#3f4046', .5, logam=1)
    for z in (2.4, 4.6, 6.6, 8.6): kubus((.62, .16, .12), (0, 2.6, z), pas, .02); bubut([(.17, z - .06), (.215, z - .06), (.215, z + .06), (.17, z + .06), (.17, z - .06)], pas, (0, 2.35, 0))
    # balon kaca di puncak: airnya turun sedikit
    kc = kaca('kaca', '#f4fbff'); o = bubut([(.17, 9.6), (.19, 9.85), (.42, 10.15), (.52, 10.5), (.42, 10.85), (.2, 11.05), (0, 11.08), (0, 11.04), (.18, 11.01), (.39, 10.82), (.485, 10.5), (.39, 10.18), (.16, 9.88), (.14, 9.6)], kc, (0, 2.35, 0)); tanpa_bayang(o)
    bubut([(0, 9.6), (.145, 9.6), (.165, 9.88), (.395, 10.18), (.425, 10.27), (0, 10.27)], mat('air', '#58b2ea', .05, pijar=.25), (0, 2.35, 0))
    # bak air
    e = kayu('bak', '#a8764a', '#694528', arah='Z')
    for i in range(22): a = 2 * pi * i / 22; kubus((.29, .09, 1.15), (.98 * cos(a), 2.2 + .98 * sin(a), .575), e, .02, (0, 0, a + pi / 2))
    for z in (.25, .9): bubut([(1.02, z), (1.06, z), (1.06, z + .09), (1.02, z + .09), (1.02, z)], pas, (0, 2.2, 0))
    silinder(.95, .02, (0, 2.2, .95), mat('air bak', '#5fb0de', .04, lapis=1), .004); kubus((.55, .28, .18), (.2, 2.28, .72), t, .03)
    for x, c in ((-1.95, '#d9553c'), (2.1, '#e9b23a')):
        silinder(.3, .5, (x, 2.3, 0), mat('pot', '#c9653e', .8, ragam=.4), .06); ds = mat('daun', '#5d9a4c', .8)
        for i in range(26): a, r = random.uniform(0, 2 * pi), random.uniform(.05, .34); bola(random.uniform(.09, .15), (x + r * cos(a), 2.3 + r * sin(a), .62 + random.uniform(0, .38)), ds if i % 3 else mat('bunga', c, .6), seg=14)
    langit([(-1, '#d5bd97'), (0, '#ffeccb'), (.4, '#a8d6ec'), (1, '#5da5d6')], 1.0, ([(-1, '#bfe6fb'), (0, '#bfe6fb'), (.5, '#57b0ee'), (1, '#4a9fe6')], 1.25)); matahari((.8, 1.0, -.95), 4.0, '#ffe3b8', 1.5); kamera((-4.0, -16.4, 4.2), (.05, 2.6, 5.75), 35)

def tabung_raksa(h=.76, L=1.0, r=.028, skala=1, pos=(0, 0, 0), mangkuk=.17):
    """Tabung kaca tertutup di atas, berdiri di mangkuk raksa."""
    with Kumpul() as g:
        kc = kaca('kaca', '#f7fbff'); R_ = raksa(); s = r * .22; z0 = .03
        o = bubut([(r, z0)] + [(r, L)] + [(r * cos(a), L + r * sin(a)) for a in [pi / 2 * i / 8 for i in range(1, 9)]] + [((r - s) * cos(a), L + (r - s) * sin(a)) for a in [pi / 2 * i / 8 for i in range(8, 0, -1)]] + [(r - s, L), (r - s, z0), (r, z0)], kc); tanpa_bayang(o)
        q = r - s + .0008; bubut([(0, z0), (q, z0), (q, h + .055 - .006), (q * .75, h + .055), (0, h + .055 + .004)], R_)
        m = mangkuk; t = .012; wd = bubut([(0, 0), (m * .5, 0), (m * .56, .006), (m * .9, .05), (m, .105), (m - .004, .112), (m - t, .105), (m * .9 - t, .055), (m * .54, .016), (0, .014)], kc); tanpa_bayang(wd)
        bubut([(0, .0145), (m * .54, .0165), (m * .9 - t + .0008, .0552), (m * .905 - t * .7, .0585), (0, .0585)], R_)
    return induk(g.isi, pos, skala=skala)

def buku(pos, u=(.24, .17, .035), w='#7b3b2e', rot=0):
    with Kumpul() as g:
        s = mat('sampul', w, .55, lapis=.2, benjol=.2, frek=40); kubus((u[0] - .012, u[1] - .012, u[2] - .008), (.004, 0, u[2] / 2), mat('kertas', '#efe4c8', .9, benjol=.4, frek=60), .002)
        for z in (.002, u[2] - .002): kubus((u[0], u[1], .004), (0, 0, z), s, .0015)
        kubus((.006, u[1], u[2]), (-u[0] / 2, 0, u[2] / 2), s, .0025)
    return induk(g.isi, pos, (0, 0, rot))
def lilin(pos, t=.13, nyala=1.5):
    x, y, z = pos; kn = mat('kuningan', '#c9983f', .28, logam=1); bubut([(0, 0), (.055, 0), (.06, .006), (.058, .012), (.02, .014), (.013, .03), (.022, .045), (.022, .06), (0, .06)], kn, pos); silinder(.015, t, (x, y, z + .05), mat('lilin', '#f7ecd2', .5, sss=.6), .004)
    antara((x, y, z + t + .045), (x, y, z + t + .06), .0015, mat('sumbu', '#222222', .9)); bubut([(0, 0), (.006, .008), (.0075, .018), (.004, .034), (0, .05)], pijar('api', '#ffb04a', 14), (x, y, z + t + .055)); titik((x, y, z + t + .09), nyala, '#ffab52', .02)
def kertas(pos, u=(.21, .28), rot=0, w='#f3ead2', baris=9, gambar=None):
    x, y, z = pos
    with Kumpul() as g:
        lembar(lambda a, b: ((a - .5) * u[0], (b - .5) * u[1], .001 + .006 * (abs(a - .5) * 2) ** 4 * b), 12, 12, mat('kertas', w, .92)); t = mat('tinta', '#4a3a2c', .9)
        for i in range(baris):
            l = random.uniform(.6, .92) * u[0] * .82; kubus((l, .0022, .0006), (-(u[0] * .82 - l) / 2, u[1] * .38 - i * u[1] * .085, .0022), t, 0)
        if gambar: gambar(t)
    return induk(g.isi, pos, (0, 0, rot))

def fisika_3():
    m = kayu('meja', '#a56c3c', '#653c1f', 2.2, 'X', .38, .3)
    for i in range(5): kubus((2.6, .215, .06), (0, -.32 + i * .22, -.03), m, .006)
    layar('#1f5160', 6, 1.15, 5, .3, -1); tabung_raksa(.76, 1.0, .03, pos=(.02, .06, 0), mangkuk=.17)
    # mistar kayu berpenyangga
    k = kayu('mistar', '#e0b878', '#c4955a', 1.5, 'Z', .5); t = mat('tinta', '#3d2a1c', .8); kubus((.05, .012, 1.0), (.135, .10, .5585), k, .002); kubus((.16, .09, .03), (.135, .12, .015), m, .006); kubus((.03, .03, 1.05), (.135, .122, .52), m, .004)
    for i in range(101):
        l = .026 if i % 10 == 0 else .017 if i % 5 == 0 else .010; kubus((l, .0012, .0013), (.111 + l / 2, .0935, .0585 + i * .01), t, 0)
        if i % 10 == 0 and i: teks(str(i), .019, (.1475, .0932, .0585 + i * .01), t)
    buku((-.52, .20, 0), (.27, .19, .045), '#7b3b2e', .2); buku((-.50, .21, .045), (.24, .17, .035), '#2e5b73', -.12); lilin((-.42, .19, .08), .11, 1.6); lilin((.60, .30, 0), .17, 1.6)
    kertas((-.30, -.17, .001), rot=.25); kertas((.47, -.12, .001), rot=-.2, gambar=lambda t: [kubus((.004, .001, .0008), (.02, -.05, .003), t, 0)])
    b = kaca('botol', '#eef7f2'); o = bubut([(0, 0), (.05, 0), (.056, .008), (.056, .11), (.045, .135), (.02, .15), (.018, .185), (.023, .19), (.02, .194), (.0135, .185), (.0155, .148), (.041, .131), (.052, .108), (.052, .012), (0, .008)], b, (.36, .22, 0)); tanpa_bayang(o); bubut([(0, .0085), (.0522, .0125), (.0522, .07), (0, .07)], raksa(), (.36, .22, 0)); silinder(.0145, .03, (.36, .22, .178), mat('gabus', '#c49a68', .9), .003)
    langit([(-1, '#3a2a20'), (0, '#6b5a4a'), (.4, '#8fb0c0'), (1, '#c9dde6')], .55); lampu((-2.2, -1.3, 2.1), 110, .9, '#ffdcae', (0, 0, .45)); lampu((1.9, -1.2, 1.5), 34, 1.2, '#a9cdf5', (0, 0, .5)); lampu((.3, .7, 2.4), 60, .8, '#ffe9cc', (0, 1.0, .4)); lampu((0, -2.6, .7), 14, 1.6, '#ffffff', (0, 0, .5))
    kamera((-.36, -2.55, .92), (.03, .05, .50), 50, 4, (.02, .02, .5)); return dict(terang=.35)

def fisika_4():
    def tinggi(x, y):
        r = math.hypot(x, y * 1.15); a = max(0, 1 - r / 5.2); d = 4.9 * a ** 1.55; k = noise.fractal(Vector((x * .55, y * .55, 3)), 1, 2.1, 5); g = 1 - abs(noise.noise(Vector((x * .9 + 4, y * .9, 1)))) * 2
        return max(-.05, d + (.55 * k + .55 * g * a) * min(1, a * 2.6) + .10 * noise.noise(Vector((x * .5, y * .5, 9))))
    n = 260; lembar(lambda a, b: ((a - .5) * 26, (b - .5) * 20, tinggi((a - .5) * 26, (b - .5) * 20)), n, n, lapisan('lereng', [(0, '#86ab4e'), (.22, '#79a04a'), (.45, '#7f9350'), (.62, '#97886a'), (.85, '#a89a86'), (1, '#c3b7a6')], -.2, 5.0, .7, .8, .95, 1))
    d = [mat('daun', c, .9, benjol=.8, frek=5, ragam=.5) for c in ('#4f7f42', '#5f9148', '#3f6e3e')]
    for _ in range(330):
        x, y = random.uniform(-9, 9), random.uniform(-6.5, 3); z = tinggi(x, y)
        if z > 1.9 or (abs(x + 3.55) < 1.0 and y < -2.2) or (abs(x) < 1.1 and y < -3): continue
        s = random.uniform(.12, .24); bubut([(0, 0), (s * .55, .02), (s * .42, s * .9), (s * .2, s * 1.7), (0, s * 2.2)], random.choice(d), (x, y, z - .02), seg=10)
    zp = tinggi(0, -.05); tabung_raksa(.68, 1.0, .066, 2.1, (0, -.14, zp - .10), .2); tabung_raksa(.76, 1.0, .066, 2.1, (-3.55, -3.6, tinggi(-3.55, -3.6) - .02), .2)
    j = [(-3.3 + 3.3 * q + 1.1 * sin(q * 11) * (1 - q), -3.3 + 3.0 * q) for q in [i / 60 for i in range(58)]]; pipa([(x, y, tinggi(x, y) + .015) for x, y in j], .045, mat('jalur', '#e9d9b0', .95), jenis='POLY')
    kubus((.7, .55, .5), (-5.6, -3.0, .2), mat('dinding', '#f4e8d2', .9), .02); 
    for x, y in ((-6.5, -2.6), (-4.9, -2.2), (-6.2, -3.7)): kubus((.6, .5, .5), (x, y, .22), mat('dinding', '#f4e8d2', .9), .02)
    a = mat('atap', '#c8623f', .8)
    for x, y in ((-5.6, -3.0), (-6.5, -2.6), (-4.9, -2.2), (-6.2, -3.7)): bubut([(0, 0), (.52, 0), (0, .42)], a, (x, y, .46), seg=4, rot=(0, 0, pi / 4), sudut=10)
    aw = mat('awan', '#ffffff', 1, sss=.3, pijar=.18)
    for x, y, z, s in ((4.2, 1.5, 4.5, .8), (-5.2, 3.5, 5.2, .9), (6.8, 4, 3.4, .7)):
        for dx, dz, r in ((0, 0, .6), (.6, -.08, .45), (-.6, -.05, .48), (.25, .25, .4), (-1.05, -.15, .3), (1.05, -.18, .28)): bola(r * s, (x + dx * s, y, z + dz * s), aw, (1.2, 1, .75), 32)
    langit([(-1, '#9fc18a'), (0, '#eaf4fa'), (.4, '#a5d0ee'), (1, '#5b9fdb')], 1.05, ([(-1, '#8accf7'), (-.1, '#8accf7'), (.12, '#4aa6ee'), (1, '#3a8fe0')], 1.15)); matahari((.9, .75, -.85), 4.2, '#fff0d6', 1.5); kamera((-1.6, -18.8, 6.0), (-.55, 0, 3.35), 50)
