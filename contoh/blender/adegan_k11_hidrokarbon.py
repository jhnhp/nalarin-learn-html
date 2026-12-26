"""Kimia Kelas 11 bab 4, Hidrokarbon. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom sama di semua bab Kimia."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_fisika import cemara, pohon
from adegan_kuadrat import _meja_studio
from adegan_f11_kalor import _nyala

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, w='#2b2f38', rot=(pi / 2, 0, 0), tebal=.003, **o): return _teks(isi, ukuran, pos, mat('tulis' + w, w, .6), rot, tebal, huruf=HURUF, **o)

# ---------- model molekul bola dan batang ----------
ATOM = {'H': ('#f2f4f8', .30), 'C': ('#33373f', .44), 'O': ('#d9302c', .42), 'N': ('#3a62d8', .42), 'Cl': ('#2f9e44', .5), 'Br': ('#a5512c', .54)}
def bangun(pola):
    """Menyusun koordinat dari rangka seperti 'CC(C)C=C'. Hasil: ([(unsur, titik)], [(i, j, ikatan)]), lengkap dengan atom H."""
    a, b, tumpuk, p, o = [], [], [], -1, 1; i = 0
    while i < len(pola):
        c = pola[i]
        if c == '(': tumpuk.append(p)
        elif c == ')': p = tumpuk.pop()
        elif c == '=': o = 2
        elif c == '#': o = 3
        else:
            l = pola[i:i + 2] if pola[i:i + 2] in ('Cl', 'Br') else c; i += len(l) - 1; a.append(l)
            if p >= 0: b.append((p, len(a) - 1, o))
            p = len(a) - 1; o = 1
        i += 1
    val = {'C': 4, 'O': 2, 'Cl': 1, 'Br': 1}
    for k in range(len(a)):
        for _ in range(val[a[k]] - sum(x[2] for x in b if k in x[:2])): a.append('H'); b.append((k, len(a) - 1, 1))
    T = {k: [(x[1] if x[0] == k else x[0], x[2]) for x in b if k in x[:2]] for k in range(len(a))}; P = {0: Vector((0, 0, 0))}
    def cabang(k, dari, u, r):
        """u: arah ke atom asal; r: arah acuan tegak lurus u, menuju tetangga atom asal."""
        N = [t for t in T[k] if t[0] != dari]; N.sort(key=lambda t: (a[t[0]] == 'H', t[0])); m = max(t[1] for t in T[k]); n = len(N); s = u.cross(r)
        if m == 3: A = [-u] * n
        elif m == 2: A = [u * cos(rad(120)) + r * sin(rad(120)) * q for q in (-1, 1)][:n]
        else: A = [u * (-1 / 3) + (r * cos(rad(f)) + s * sin(rad(f))) * (8 ** .5 / 3) for f in (180, 60, -60)][:n]
        for (j, _), w in zip(N, A):
            d = 1.0 if a[j] == 'H' else 1.42; P[j] = P[k] + w * d; q = u - w * u.dot(w); cabang(j, k, -w, q.normalized() if q.length > .01 else r)
    u = Vector((-1, 0, 0)); awal = T[0][0][0]; q = Vector((0, 0, 1)); n = [t for t in T[0] if t[0] != awal]; P[awal] = Vector((1.42 if a[awal] != 'H' else 1, 0, 0)); cabang(awal, 0, u, q)
    m = max(t[1] for t in T[0]); w = Vector((1, 0, 0)); s = w.cross(q); arah = [-w] if m == 3 else [w * cos(rad(120)) + q * sin(rad(120)) * f for f in (1, -1)] if m == 2 else [w * (-1 / 3) + (q * cos(rad(f)) + s * sin(rad(f))) * (8 ** .5 / 3) for f in (0, 120, -120)]
    for (j, _), v in zip(n, arah): P[j] = v * (1.0 if a[j] == 'H' else 1.42); z = w - v * w.dot(v); cabang(j, 0, -v, z.normalized())
    c = sum((P[k] for k in P), Vector()) / len(P); return [(a[k], P[k] - c) for k in range(len(a))], b
def model(pola, pos=(0, 0, 0), rot=(0, 0, 0), s=1, tegak=None):
    """Model bola dan batang dari kayu bercat. pola: rangka untuk bangun(), atau hasilnya."""
    A, B = bangun(pola) if isinstance(pola, str) else pola; batang = mat('batang model', '#b9bec8', .35, lapis=.4)
    with Kumpul() as g:
        for l, p in A: bola(ATOM[l][1], p, mat('atom ' + l, ATOM[l][0], .24, lapis=.8), seg=40)
        for i, j, o in B:
            p, q = Vector(A[i][1]), Vector(A[j][1]); d = (q - p).normalized(); n = Vector((0, 0, 1)) if abs(d.z) < .8 else Vector((0, 1, 0)); n = (n - d * n.dot(d)).normalized()
            for k in range(o): e = n * (k - (o - 1) / 2) * .26; antara(p + e, q + e, .085 if o == 1 else .07, batang, seg=16)
    return induk(g.isi, pos, rot, s)

# ---------- pelajaran 1 sampai 3 ----------
def _jeruk(x, y, r=.62, daun=True, z=None):
    k = mat('kulit jeruk', '#f0861c', .42, lapis=.35, benjol=.35, frek=26, jarak=.012, sss=.15); z = r * .96 if z is None else z; bola(r, (x, y, z), k, (1, 1, .95)); bola(r * .07, (x, y, z + r * .93), mat('tangkai', '#5b7a2e', .8), (1, 1, .6))
    if daun: lembar(lambda u, v: (x + .1 + .75 * u, y + (v - .5) * .5 * sin(pi * min(1, u * 1.02)) ** .8, z + r * .95 + .16 * sin(pi * u) - .05 * u), 14, 6, mat('daun jeruk', '#3f7f35', .5, lapis=.3), tebal=.012)
def k11h_meja():
    """Pensil, lilin, botol plastik, kaus terlipat, gula, dan jeruk di satu meja."""
    random.seed(4); _meja_studio('#d9b48a', '#b98a5a'); layar('#dfe6ea', dalam=9, z=-.4)
    for i, (x, y, r) in enumerate(((-1.3, -2.2, .12), (-1.05, -2.55, -.05))):   # pensil
        with Kumpul() as g: w = ('#e8b02a', '#2f62d9')[i]; bubut([(0, 0), (.115, 0), (.115, 3.0), (0, 3.0)], mat('cat pensil' + w, w, .35, lapis=.5), seg=6, sudut=20); bubut([(.115, 3.0), (.035, 3.36), (0, 3.36)], mat('kayu pensil', '#e2b98a', .7), seg=24); bubut([(.036, 3.355), (0, 3.47)], mat('grafit', '#2a2c33', .4), seg=16); silinder(.118, .2, (0, 0, -.2), mat('penghapus', '#e58c8c', .8), .02)
        induk(g.isi, (x, y, .12), (0, pi / 2, r))
    for x, h in ((-4.9, 2.2), (-4.1, 1.5)): silinder(.33, h, (x, .3, 0), mat('lilin', '#f7f0dc', .45, sss=.5), .06); pipa([(x, .3, h), (x + .02, .3, h + .12), (x + .05, .3, h + .22)], .022, mat('sumbu', '#2a2522', .9)); _nyala(x + .04, .3, h + .14, .62, 40)
    b = [(0, .02), (.62, .02), (.72, .14), (.72, .9), (.66, 1.05), (.72, 1.2), (.72, 2.3), (.5, 2.95), (.27, 3.2), (.27, 3.5), (.24, 3.5), (.24, 3.18)]; bubut(b, kaca_jernih('plastik bening', '#8fc4dc', .55), (-2.5, 1.1, 0), sudut=60); bubut([(0, .06), (.66, .06), (.68, .9), (.62, 1.05), (.68, 1.2), (.68, 2.0), (0, 2.0)], cairan('air botol', '#a9daf0', .45), (-2.5, 1.1, 0)); silinder(.32, .34, (-2.5, 1.1, 3.42), mat('tutup biru', '#2f62d9', .4, lapis=.4), .05)
    for i, w in enumerate(('#d9493a', '#f3efe6', '#3c6fb8')): kubus((2.9 - .06 * i, 2.0 - .05 * i, .3), (1.4 + .04 * i, 1.1, .16 + .31 * i), mat('kain' + w, w, .95, benjol=.5, frek=5, jarak=.05), .14, seg=6)
    kubus((.5, .22, .03), (1.45, .02, .95), mat('label kain', '#e9edf5', .8), .01); wadah(.95, .85, .07, mat('mangkuk', '#7fb1c4', .3, lapis=.6), (4.6, .6, 0), bulat=.4)
    for i in range(34): a, q = random.uniform(0, 6.28), .68 * random.random() ** .5; kubus((.27, .27, .27), (4.6 + q * cos(a), .6 + q * sin(a), .55 + random.uniform(0, .42) * (1.15 - q)), mat('gula batu', '#ffffff', .6, sss=.3), .03, (random.uniform(-.5, .5), random.uniform(-.5, .5), random.uniform(0, 3)))
    _jeruk(3.0, -1.7); _jeruk(4.2, -2.1, .56, False); kamera((-.2, -13.4, 5.6), (0, -.1, 1.0), 36); return dict(terang=.05)
def k11h_papan():
    """Struktur garis limonena digambar dengan kapur, dan jeruk yang kulitnya dikupas di depannya."""
    random.seed(7); kubus((30, .3, 16), (0, 4.2, 5), mat('dinding', '#e8dfcf', .95), 0); kubus((11.6, .3, 5.9), (0, 3.9, 4.6), kayu('bingkai', '#a8733f', '#6f4523', .7), .08); kubus((11.0, .2, 5.3), (0, 3.75, 4.6), mat('papan tulis', '#2f5a48', .92, ragam=.35, gelap='#274c3d', frek=3), .01); kubus((9.6, .5, .14), (0, 3.5, 1.62), kayu('rak kapur', '#a8733f', '#6f4523', .7), .03)
    k = mat('kapur', '#f7f7f2', 1, benjol=.8, frek=30, jarak=.03); y, c, r = 3.62, (-.5, 4.6), 1.35; P = [(c[0] + r * cos(rad(180 - 60 * i)), c[1] + r * sin(rad(180 - 60 * i))) for i in range(6)]; m = (P[0][0] - 1.35, c[1]); e = (P[3][0] + 1.35, c[1]); e1, e2 = (e[0] + .68, c[1] + 1.17), (e[0] + .68, c[1] - 1.17)
    G = [(P[i], P[(i + 1) % 6]) for i in range(6)] + [(P[0], m), (P[3], e), (e, e1), (e, e2)]; dua = lambda p, q, d: tuple((x + d * (q[1] - p[1]) / 1.35, z - d * (q[0] - p[0]) / 1.35) for x, z in (p, q))
    a1, a2 = dua(P[0], P[1], .2); a1, a2 = [((u[0] * .86 + v[0] * .14), (u[1] * .86 + v[1] * .14)) for u, v in ((a1, a2), (a2, a1))]; b1, b2 = dua(e, e1, .2); [antara((p[0], y, p[1]), (q[0], y, q[1]), .05, k, seg=10) for p, q in G + [(a1, a2), (b1, b2)]]
    for x in (-3.2, -2.6, 2.9): antara((x, 3.45, 1.76), (x + .5, 3.4, 1.76), .07, mat('batang kapur', '#ffffff', .9))
    kubus((26, 7, .4), (0, -.6, -.2), kayu('meja', '#c99a68', '#9b6d41', .6), .05); _jeruk(-3.3, -.7, .78); _jeruk(-1.7, -1.3, .7, False)
    bola(.72, (2.4, -1.0, .7), mat('isi jeruk', '#f7b24a', .4, sss=.6, lapis=.3, benjol=.5, frek=9, jarak=.03), (1, 1, .96)); kulit = mat('kulit kupas', '#ef8a22', .45, lapis=.3, benjol=.3, frek=26, jarak=.012)
    lembar(lambda u, v: ((2.4 + (.82 + .25 * u) * cos(2.4 + 5.4 * u)), -1.0 + (.82 + .25 * u) * sin(2.4 + 5.4 * u), .06 + .95 * (1 - u) ** 1.6 + .34 * (v - .5) * (1 - .5 * u)), 70, 6, kulit, tebal=.07)
    langit([(-1, '#c9b8a5'), (0, '#fff4e4'), (1, '#eef3ff')], .7); lampu((-6, -6, 9), 900, 4, '#fff0d8', (0, 2, 3)); lampu((7, -4, 6), 260, 5, '#dbe8ff', (0, 2, 2)); kamera((-.1, -11.8, 5.1), (0, 1.2, 2.85), 34); return dict(terang=.1)
def _rumah(x, y, w, s=1, putar=0):
    with Kumpul() as g: kubus((1.5, 1.2, .8), (0, 0, .4), mat('tembok', '#f4ead8', .9), .03); jala('atap', [(-.95, -.8, .75), (.95, -.8, .75), (.95, .8, .75), (-.95, .8, .75), (-.95, 0, 1.45), (.95, 0, 1.45)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (3, 2, 1, 0)], mat('genting' + w, w, .8, benjol=.6, frek=10), halus=False); kubus((.3, .06, .5), (.2, -.61, .27), mat('pintu', '#7a4f2e', .7), .01)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def k11h_jalan():
    """Jalan perumahan dari atas: ujung buntu, jalan terus, pertigaan, dan perempatan."""
    random.seed(12); kubus((60, 40, .2), (0, 0, -.12), mat('rumput', '#86b65a', .95, ragam=.5, gelap='#6b9a45', frek=2), 0); a = mat('aspal', '#565c68', .95, ragam=.3, gelap='#4a505b', frek=9); p = mat('marka', '#f3f4f6', .8); tr = mat('trotoar', '#c9ccd2', .9)
    R = [((-7.6, -.6), (30, -.6)), ((-2.6, -.6), (-2.6, 30)), ((3.6, -30), (3.6, 30))]
    for q, m, h in ((1.62, tr, .03), (1.3, a, .06)):
        for i, ((x0, y0), (x1, y1)) in enumerate(R): kubus((abs(x1 - x0) + q if x0 != x1 else q, abs(y1 - y0) if y0 != y1 else q, h - .004 * i), ((x0 + x1) / 2, (y0 + y1) / 2, h / 2 - .002 * i), m, 0)
        silinder(q * .95, h - .012, (-7.6, -.6, 0), m, 0)
    for (x0, y0), (x1, y1) in R:
        L = math.hypot(x1 - x0, y1 - y0); n = int(L / 1.0)
        for i in range(n):
            t = (i + .5) / n; x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            if min(math.hypot(x + 2.6, y + .6), math.hypot(x - 3.6, y + .6)) > 1.1: kubus((.5, .07, .01) if x0 != x1 else (.07, .5, .01), (x, y, .065), p, 0)
    W = ['#c25d3c', '#3f7fa8', '#b8433a', '#8a5a3c', '#4d8a5b']; T = [(-7.4, 2.0, 0), (-5.2, 1.6, 0), (-6.6, -3.0, 0), (-3.9, -2.9, 0), (-.9, -3.0, 0), (1.3, -2.9, 0), (-.4, 1.6, 0), (1.6, 1.7, 0), (6.2, 1.7, 0), (8.6, 1.8, 0), (6.1, -3.0, 0), (8.7, -2.9, 0), (-5.0, 4.4, 0), (.6, 4.5, 0), (6.6, 4.6, 0)]
    for i, (x, y, r) in enumerate(T): _rumah(x, y, W[i % 5], 1, r)
    for x, y in ((-8.9, .6), (-9.2, -2.2), (-5.3, -1.9), (-2.4, -2.2), (.2, -1.9), (2.0, 3.4), (5.1, .4), (7.4, .4), (5.0, -4.4), (-1.0, 3.4), (9.6, -1.9), (-7.0, 3.9), (4.9, 3.2), (-3.9, 1.0), (2.2, -4.5)): bola(.42, (x, y, .5), mat('tajuk', '#4f8a3c', .9, benjol=.8, frek=5, jarak=.1), goyang=.35, frek=3, seg=20); antara((x, y, 0), (x, y, .4), .07, mat('batang pohon', '#7a5434', .9))
    langit([(-1, '#8fae78'), (0, '#eaf3fb'), (1, '#cfe3f7')], .75); matahari((.45, .5, -1), 3.4, '#fff1dc', 2); kamera((-.2, -10.5, 13.5), (-.2, -.2, 0), 38); return dict(terang=0)

# ---------- pelajaran 4 sampai 8 ----------
def _lilin(x, y, r, h, t=.6, daya=60, w='#f7f0dc'):
    silinder(r, h, (x, y, 0), mat('lilin' + w, w, .45, sss=.5), .06); pipa([(x, y, h), (x + .02, y, h + .12), (x + .05, y, h + .24)], .025, mat('sumbu', '#2a2522', .9)); _nyala(x + .04, y, h + .15, t, daya)
def _korek(x, y, r=0):
    with Kumpul() as g:
        kubus((1.9, 1.15, .5), (0, 0, .25), mat('kotak korek', '#c9402f', .7), .02); kubus((1.5, .8, .01), (0, 0, .505), mat('label korek', '#f2c14b', .7), 0); [antara((-.9 + .12 * i, -1.0 - .16 * i, .06), (.75 + .1 * i, -1.05 - .1 * i, .06), .045, mat('batang korek', '#e6c797', .8)) for i in range(2)]; [bola(.085, (.78 + .1 * i, -1.05 - .1 * i, .07), mat('kepala korek', '#b3261e', .7), (1.4, 1, 1)) for i in range(2)]
    return induk(g.isi, (x, y, 0), (0, 0, r))
def k11h_embun():
    """Gelas ditelungkupkan di atas lilin yang menyala; dinding dalamnya penuh titik air."""
    a = random.Random(5); random.seed(5); _meja_studio('#c79a6b', '#8f6239'); layar('#5d6f86', dalam=9, z=-.4); _lilin(0, 0, .5, 2.0, .95, 110)
    R, T = 1.75, 5.6; k = kaca_jernih('gelas telungkup', '#bcd9e6', .8); bubut([(R, 0), (R - .02, .05), (1.5, T - .25), (1.42, T), (0, T), (0, T - .28), (1.34, T - .28), (1.42, T - .45), (R - .1, .05), (R - .06, 0)], k, sudut=50)
    bubut([(1.60, 2.3), (1.40, T - .45), (1.32, T - .32), (0, T - .32)], mat('kabut gelas', '#eaf3f7', .8, alfa=.16), sudut=50, tutup=False)
    m = mat('titik air', '#f4fbff', .02, lapis=1, alfa=.75, tembus=.3)
    for i in range(420):
        z = 2.0 + 3.0 * a.random() ** .7; r = 1.66 - .062 * z + .02; q = a.uniform(pi * .95, 2.05 * pi); s = a.uniform(.02, .062) * (.55 + .16 * z); bola(s, (r * cos(q), r * sin(q), z), m, (1, .55, 1.15), seg=12)
    for q, z, l in ((3.9, 3.1, .7), (4.6, 2.7, .55), (5.3, 3.3, .8), (4.25, 3.9, .5)):
        r = 1.68 - .062 * z; pipa([(r * cos(q), r * sin(q), z + l), ((r + .01) * cos(q), (r + .01) * sin(q), z + l / 2), ((r + .02) * cos(q), (r + .02) * sin(q), z)], .028, m); bola(.07, ((r + .02) * cos(q), (r + .02) * sin(q), z), m, (1, .6, 1.3), seg=16)
    _korek(4.3, -.9, .35); _lilin(-4.2, .7, .42, 1.5, .001, 0); lampu((-7, 2, 7), 700, 2.5, '#dfeeff', (0, 0, 3)); lampu((6, 3, 6), 420, 2, '#ffe9cf', (0, 0, 3)); kamera((.2, -13.2, 5.0), (.15, 0, 2.55), 37); return dict(terang=.05)
def _elpiji(x, y, s=1, putar=0):
    """Tabung elpiji 3 kg berwarna hijau."""
    h = mat('cat elpiji', '#5fb441', .38, lapis=.5, benjol=.12, frek=9)
    with Kumpul() as g:
        bubut([(0, .28), (.8, .28), (1.22, .5), (1.42, .95), (1.42, 1.95), (1.22, 2.4), (.75, 2.68), (.3, 2.76), (0, 2.76)], h, sudut=60); bubut([(1.0, 0), (1.08, 0), (1.1, .42), (1.02, .42)], h); bubut([(1.425, 1.4), (1.455, 1.43), (1.455, 1.49), (1.425, 1.52)], h)
        for q in (rad(20), rad(200)): bubut([(.86, 2.5), (.92, 2.5), (.95, 3.5), (.90, 3.56), (.86, 3.5)], h, a0=q, a1=q + rad(140))
        silinder(.17, .42, (0, 0, 2.74), mat('kuningan katup', '#c9a04c', .3, logam=1), .03); silinder(.1, .34, (0, -.1, 3.0), mat('kuningan katup', '#c9a04c', .3, logam=1), .02, (pi / 2, 0, 0)); silinder(.24, .16, (0, 0, 3.14), mat('segel katup', '#d8dbe2', .5), .05)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def _lipatan(x, y, W, s=1):
    for i, w in enumerate(W): kubus(((2.9 - .06 * i) * s, (2.0 - .05 * i) * s, .3 * s), (x + .04 * i, y, (.16 + .31 * i) * s), mat('kain' + w, w, .95, benjol=.5, frek=5, jarak=.05), .14 * s, seg=6)
def k11h_tiga():
    """Lilin menyala, tabung elpiji, dan butiran kapur barus di dekat lipatan kain."""
    random.seed(8); _meja_studio('#d9b48a', '#b07f50'); layar('#e6ddd0', dalam=9, z=-.4); _lilin(-4.9, -.3, .42, 2.5, .8, 70); _lilin(-3.9, -.9, .36, 1.5, .7, 50); _elpiji(-.35, .5, 1.12, .5); _lipatan(4.3, .9, ('#3c6fb8', '#e9e2d2', '#c95a78', '#6aa58f'))
    m = mat('kapur barus', '#fbfcff', .35, lapis=.6, sss=.25)
    for x, y, z in ((3.0, -1.0, 0), (3.62, -1.25, 0), (3.3, -1.62, 0), (4.3, -1.05, 0), (4.72, -1.6, 0), (3.35, -1.27, .42), (5.5, -.95, 0)): bola(.29, (x, y, .29 + z), m)
    kamera((0, -13.6, 5.1), (.05, 0, 1.55), 37); return dict(terang=.05)
def _botol(x, y, w, isi=.9, s=1, z=0):
    """Botol kaca bekas sirop berisi bensin eceran."""
    with Kumpul() as g:
        bubut([(0, .02), (.46, .02), (.5, .1), (.5, 1.75), (.42, 2.1), (.2, 2.5), (.17, 2.95), (.21, 2.97), (.21, 3.08), (.15, 3.08), (.15, 2.5), (.38, 2.05), (.45, 1.72), (.45, .1), (0, .07)], kaca_jernih('kaca botol', '#b7d3cf', .6), sudut=60)
        P = [(.44, .1), (.44, 1.72), (.37, 2.04), (.15, 2.46)]; h = .1 + 2.36 * isi; Q = [(0, .1)] + [p for p in P if p[1] < h]; r = next((a[0] + (b[0] - a[0]) * (h - a[1]) / (b[1] - a[1]) for a, b in zip(P, P[1:]) if a[1] <= h <= b[1]), .15); bubut(Q + [(r, h), (0, h)], cairan('bensin' + w, w, .82), sudut=60); silinder(.17, .3, (0, 0, 2.95), mat('sumbat', '#d9c39a', .9), .05)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def k11h_warung():
    """Warung pinggir jalan: tabung elpiji, botol bensin eceran di rak, dan sekotak lilin."""
    random.seed(3); k = kayu('kayu warung', '#b98350', '#7f5230', .7); d = kayu('dinding papan', '#a8c3b4', '#86a595', .8, 'X', .7, .05)
    for i in range(11): kubus((30, .2, .82), (0, 3.2, .4 + .86 * i), d, .03)
    kubus((40, 20, .4), (0, -4, -.2), mat('tanah warung', '#b99d7b', .95, ragam=.5, gelap='#a08361', benjol=.3, frek=6), 0)
    for z in (1.0, 4.35): kubus((6.7, 1.7, .16), (2.7, 1.7, z), k, .03)
    [kubus((.2, .2, 5.4), (x, y, 2.7), k, .03) for x in (-.55, 5.95) for y in (.95, 2.45)]; kubus((6.7, .12, .16), (2.7, .9, 4.6), k, .02)
    for i, (w, q) in enumerate((('#7fc36a', .9), ('#7fc36a', .86), ('#7fc36a', .92), ('#4a86d8', .88), ('#4a86d8', .93), ('#e9a23b', .9))): _botol(.15 + 1.02 * i, 1.6, w, q, .98, 1.08)
    for i in range(4): _botol(.4 + 1.02 * i, 1.7, ('#7fc36a', '#7fc36a', '#4a86d8', '#e9a23b')[i], .9, .72, 4.43)
    _elpiji(-5.0, 1.2, 1.18, .4); _elpiji(-2.4, 1.5, 1.18, 1.1); c = mat('kardus', '#d2a873', .9); kubus((2.9, 1.9, .12), (3.1, -1.6, .06), c, .02); [kubus(u, p, c, .02) for u, p in (((2.9, .08, .75), (3.1, -2.5, .37)), ((2.9, .08, .75), (3.1, -.7, .37)), ((.08, 1.9, .75), (1.69, -1.6, .37)), ((.08, 1.9, .75), (4.51, -1.6, .37)))]
    l = mat('lilin warung', '#fbf4e2', .45, sss=.5)
    for i in range(3):
        for j in range(7): antara((1.85, -2.25 + .22 * j, .3 + .2 * i), (4.2, -2.25 + .22 * j, .3 + .2 * i), .1, l, seg=20); pipa([(4.2, -2.25 + .22 * j, .3 + .2 * i), (4.36, -2.25 + .22 * j, .33 + .2 * i)], .018, mat('sumbu putih', '#efe6d2', .9))
    antara((.35, -2.5, .11), (1.35, -2.9, .11), .1, l); kubus((3.2, .06, .9), (-3.7, 3.08, 5.0), mat('papan warung', '#f5d76b', .8), .05); langit([(-1, '#c9b79a'), (0, '#fff3df'), (1, '#dfeaf6')], .8); matahari((.45, .85, -1), 2.9, '#fff0d8', 4); lampu((-7, -7, 7), 420, 5, '#e6f0ff', (0, 1, 2)); kamera((0, -13.4, 4.6), (.2, .6, 2.55), 33); return dict(terang=.05)
def k11h_abadi():
    """Api menyala dari tanah di dalam lingkaran batu, saat senja."""
    a = random.Random(4); random.seed(4); kubus((60, 60, .4), (0, 0, -.2), mat('tanah senja', '#7c6a55', .95, ragam=.6, gelap='#5b4b3b', benjol=.6, frek=3, jarak=.08), 0); b = mat('batu lingkar', '#8d8a84', .9, ragam=.6, gelap='#5f5c57', benjol=.8, frek=5, jarak=.06)
    for lapis, r, n, z, s in ((0, 2.75, 17, .26, .52),): [bola(s * a.uniform(.9, 1.12), (r * cos(q), r * sin(q), z), b, (1.05, .85, .8), rot=(a.uniform(-.3, .3), a.uniform(-.3, .3), q), goyang=.12, frek=1.6, seg=28) for q in [2 * pi * (i + .5 * lapis) / n for i in range(n)]]
    silinder(2.2, .25, (0, 0, 0), mat('arang tanah', '#2c2622', .95, benjol=.8, frek=6, jarak=.08), .02)
    L, D_ = nyala_bahan('api abadi luar', '#ff8a1f', 2.6, .8, 1.1, True, '#ff4a10'), nyala_bahan('api abadi dalam', '#ffd873', 3.4, .92, 1.2)
    for i in range(15):
        q, r = a.uniform(0, 2 * pi), 1.45 * a.random() ** .6; x, y, t = r * cos(q), r * sin(q), a.uniform(1.5, 3.4) * (1.2 - .3 * r); e = a.uniform(-.25, .25)
        for m, s in ((L, 1), (D_, .58)):
            P = [(.3 * t * s * sin(pi * u ** .62) * (1 - u) ** .75, t * s * u) for u in [j / 20 for j in range(21)]]; P[0] = (0, 0); P[-1] = (0, t * s); bubut(P, m, (x, y, .2), seg=20, sudut=0, rot=(e * .6, e, 0)).visible_shadow = False
    titik((0, 0, 2.0), 900, '#ff9a45', .6); titik((0, -1.2, 1.4), 260, '#ffab52', .3); m = mat('rumput senja', '#4f6238', .9); [rumput(x0, x1, y0, y1, 700, m, (.2, .55), 0, .05) for x0, x1, y0, y1 in ((-11, -3.6, -2.5, 7), (3.6, 11, -2.5, 7))]
    [cemara(x, y, s, benih=i) if 'benih' in cemara.__code__.co_varnames else cemara(x, y, s) for i, (x, y, s) in enumerate(())]; langit([(-1, '#3c3b4c'), (-.02, '#f0a467'), (.12, '#c77f86'), (.5, '#5d6799'), (1, '#2d3762')], .55); kamera((0, -11.8, 4.1), (0, 0, 1.55), 38); return dict(terang=.1)
def k11h_gang():
    """Satu jalan lurus dengan tiga gang ke utara; motor merah datang dari ujung kiri, motor biru dari ujung kanan."""
    random.seed(6); a = random.Random(6); kubus((60, 40, .2), (0, 0, -.12), mat('rumput', '#8fbd66', .95, ragam=.5, gelap='#6f9d4b', frek=2), 0); s, p, tr = mat('aspal', '#5a606c', .95, ragam=.3, gelap='#4c525d', frek=9), mat('marka', '#f3f4f6', .8), mat('trotoar', '#cdd0d6', .9)
    X = (-4.6, -1.6, 5.2)
    for q, m, h in ((2.0, tr, .03), (1.6, s, .06)): kubus((40, q, h), (0, -1.9, h / 2), m, 0); [kubus((q * .62, 30, h - .006), (x, 12.3, h / 2 - .003), m, 0) for x in X]
    [kubus((.55, .08, .01), (-13 + 1.1 * i, -1.9, .065), p, 0) for i in range(24)]
    for i, (x, y) in enumerate(((-6.6, .55), (-3.1, .55), (.6, .55), (3.2, .55), (7.3, .55), (9.8, .55), (-9.2, .55), (-6.7, 3.0), (-3.1, 3.0), (.6, 3.0), (3.2, 3.0), (7.4, 3.0), (-6.8, 5.5), (-3.1, 5.6), (.6, 5.6), (3.2, 5.6), (7.5, 5.6), (-7.6, -4.7), (-4.9, -4.8), (-2.2, -4.7), (.6, -4.8), (3.3, -4.7), (6.2, -4.8), (8.9, -4.7))): _rumah(x, y, ('#c25d3c', '#8a5a3c', '#b8433a', '#a8684a')[i % 4], 1.05, 0 if y > 0 else pi)
    for x, y in ((-5.9, 1.9), (.2, 1.9), (2.0, 4.3), (6.6, 1.9), (-8.6, 1.4), (8.9, 2.0), (-6.2, -3.4), (-1.0, -3.5), (4.6, -3.5), (-3.1, 4.4), (7.6, 4.4)): bola(.45, (x, y, .55), mat('tajuk', '#4f8a3c', .9, benjol=.8, frek=5, jarak=.1), goyang=.35, frek=3, seg=20); antara((x, y, 0), (x, y, .4), .07, mat('batang pohon', '#7a5434', .9))
    for x, w, r in ((-7.4, '#e0382e', 0), (7.4, '#2f62d9', pi)):
        with Kumpul() as g:
            c, h = mat('cat motor' + w, w, .3, lapis=.8), mat('ban motor', '#22252c', .7); [silinder(.42, .16, (d, .08, .42), h, .05, (pi / 2, 0, 0)) for d in (-.72, .72)]; kubus((1.05, .3, .34), (-.05, 0, .72), c, .12); antara((.55, 0, .85), (.72, 0, .42), .06, c); kubus((.36, .34, .4), (.52, 0, 1.0), c, .12); kubus((.75, .3, .12), (-.4, 0, .95), mat('jok', '#2b2e36', .6), .05); antara((.5, -.4, 1.22), (.5, .4, 1.22), .04, h); bubut([(0, 0), (.24, .06), (.27, .35), (.18, .62), (0, .68)], mat('jaket' + w, campur(w, '#ffffff', .25), .8), (-.25, 0, .98)); bola(.24, (-.2, 0, 1.82), mat('helm' + w, w, .2, lapis=1)); kubus((.1, .3, .16), (.0, 0, 1.82), mat('kaca helm', '#1f2430', .1, lapis=1), .04); [antara((-.2, d, 1.45), (.45, d * 1.3, 1.24), .07, mat('jaket' + w, campur(w, '#ffffff', .25), .8)) for d in (-.22, .22)]
        induk(g.isi, (x, -2.3 if r == 0 else -1.5, .06), (0, 0, r), 1.3)
    langit([(-1, '#8fae78'), (0, '#eaf3fb'), (1, '#cfe3f7')], .75); matahari((.45, .5, -1), 3.4, '#fff1dc', 2); kamera((0, -10.6, 13.0), (0, .1, 0), 33); return dict(terang=0)
def k11h_model():
    """Model molekul 3-etil-2-metilpentana di meja, dengan tiga kartu nama bertanda tanya."""
    random.seed(9); _meja_studio('#e0c19a', '#c49a6b'); layar('#dfe8ee', dalam=9, z=-.4); model('CC(C)C(CC)CC', (-1.6, .8, 2.6), (.35, -.12, .25), .8); s = mat('dudukan model', '#8b93a3', .4, logam=.5); antara((-1.6, .8, 0), (-1.6, .8, 2.3), .07, s); silinder(.8, .12, (-1.6, .8, 0), s, .03)
    for i, (x, y, r) in enumerate(((3.0, .7, -.12), (4.3, -.7, .1), (2.6, -1.7, -.04))):
        with Kumpul() as g: kubus((2.5, .05, 1.25), (0, 0, .62), mat('kartu nama', '#fdfcf7', .85), .02, (-.22, 0, 0)); kubus((2.5, .05, 1.25), (0, .42, .62), mat('kartu nama', '#fdfcf7', .85), .02, (.35, 0, 0)); tulis('?', 1.0, (0, -.05, .62), ('#2447f9', '#d98200', '#2f9e44')[i], (pi / 2 - .22, 0, 0))
        induk(g.isi, (x, y, 0), (0, 0, r))
    for l, x, y in (('C', -5.6, -1.4), ('C', -4.7, -2.1), ('H', -5.0, -.8), ('H', -3.9, -2.3), ('H', -6.2, -2.2), ('H', -3.7, -1.3)): bola(ATOM[l][1], (x, y, ATOM[l][1]), mat('atom ' + l, ATOM[l][0], .24, lapis=.8))
    [antara((x, y, .09), (x + 1.1 * cos(q), y + 1.1 * sin(q), .09), .085, mat('batang model', '#b9bec8', .35, lapis=.4), seg=16) for x, y, q in ((-2.9, -2.4, .3), (-2.6, -1.8, .7), (.4, -2.2, -.3))]; kamera((.1, -13.0, 5.4), (0, .1, 1.75), 36); return dict(terang=.05)
