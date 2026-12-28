"""Kimia Kelas 11 bab 4, Hidrokarbon. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom sama di semua bab Kimia."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import asap_bahan, kaca_jernih, nyala_bahan, kepulan, cairan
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
    for x, w, r in ((-6.5, "#e0382e", 0), (6.5, "#2f62d9", pi)):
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

# ---------- pelajaran 9 sampai 16 ----------
def _buah_pisang(m, ujung, L=2.5, r=.3, R=2.1):
    """Satu buah pisang di bidang XZ, pangkalnya di titik asal, melengkung ke +X."""
    def f(u, v):
        t = u * L / R; c = Vector((R * sin(t), 0, -R * (1 - cos(t)))); n = Vector((sin(t), 0, cos(t))) ; q = 2 * pi * v; k = r * (.42 + .58 * min(1, u / .16) ** .8 if u < .16 else 1) * (1 if u < .8 else max(.16, cos((u - .8) / .2 * 1.42)))
        k *= 1 + .05 * cos(5 * q); return tuple(c + n * (k * cos(q)) + Vector((0, 1, 0)) * (k * sin(q)))
    lembar(f, 40, 30, m); t = L / R; bola(r * .2, (R * sin(t), 0, -R * (1 - cos(t))), ujung, (1.3, 1, 1), seg=12)
def _sisir(x, y, z, w, n=6, s=1, putar=0):
    """Satu sisir pisang yang berdiri: pangkalnya menyatu di atas, buahnya mengembang ke arah kamera."""
    m = mat('pisang' + w, w, .42, lapis=.35, ragam=.25, gelap=campur(w, '#6b7a22', .35), frek2=1.6); g_ = mat('ujung pisang', '#4d3a22', .9); k = mat('bonggol' + w, campur(w, '#7a6a34', .45), .8)
    with Kumpul() as g:
        for i in range(n):
            with Kumpul() as h: _buah_pisang(m, g_, 2.5)
            induk(h.isi, (0, 0, 1.95), (0, .3 + .1 * (i % 2), -pi * i / (n - 1)))
        bola(.36, (0, -.02, 1.98), k, (1.2, .8, .9), goyang=.1); antara((0, .05, 2.0), (.05, .15, 2.55), .17, k, .13)
    return induk([o for o in g.isi if o.parent is None], (x, y, z), (0, 0, putar), s)
def k11h_pisang():
    """Dua sisir pisang di peti kayu beralas jerami: yang kiri masih hijau, yang kanan sudah kuning."""
    a = random.Random(3); random.seed(3); _meja_studio('#b98a5c', '#80573a'); layar('#dfe7dc', dalam=9, z=-.4); k = kayu('papan peti', '#d3a873', '#a47a49', .8)
    for y in (-2.35, 2.35): [kubus((11.6, .16, .62), (0, y, .4 + .74 * i), k, .03) for i in range(1 if y < 0 else 2)]
    for x in (-5.8, 5.8): [kubus((.16, 4.8, .62), (x, 0, .4 + .74 * i), k, .03) for i in range(2)]
    kubus((11.6, 4.8, .1), (0, 0, .08), k, 0); j = [mat('jerami' + w, w, .8) for w in ('#e6cf8a', '#d4b768', '#f0dfa6')]
    for i in range(520):
        x, y, q = a.uniform(-5.5, 5.5), a.uniform(-2.1, 2.1), a.uniform(0, pi); l = a.uniform(.5, 1.2); antara((x - l * cos(q), max(-2.2, min(2.2, y - l * sin(q))), a.uniform(.15, .75)), (x + l * cos(q), max(-2.2, min(2.2, y + l * sin(q))), a.uniform(.15, .8)), .022, j[i % 3], seg=6)
    _sisir(-2.75, .75, .45, '#6fa33a', 7, 1.0, .05); _sisir(2.75, .75, .45, '#f3c62f', 7, 1.0, -.05)
    kamera((0, -11.6, 6.6), (0, .1, 1.25), 38); return dict(terang=.05)
def _lalat(pos, rot, s=1):
    b, p, k = mat('badan lalat', '#3b4048', .45, lapis=.4), mat('perut lalat', '#39466a', .3, lapis=.8, logam=.3), mat('kaki lalat', '#22252b', .7)
    with Kumpul() as g:
        bola(.3, (0, 0, .28), b, (1.15, 1, .95)); bola(.34, (-.55, 0, .26), p, (1.25, .95, .85)); bola(.2, (.45, 0, .28), b, (.8, 1.05, 1)); [bola(.13, (.52, d, .33), mat('mata lalat', '#8c2f24', .25, lapis=.8), (.8, .9, 1.1)) for d in (-.13, .13)]
        for d in (-1, 1): lembar(lambda u, v: (.05 - 1.25 * u, d * (.12 + .5 * u + (v - .5) * .5 * sin(pi * min(1, .12 + u * .9)) ** .7), .5 - .06 * u), 14, 6, mat('sayap lalat', '#dfe9f2', .15, lapis=.6, alfa=.45), tebal=.01)
        for x, e in ((.22, .5), (0, .05), (-.2, -.45)): [pipa([(x, d * .2, .22), (x + e * .5, d * .5, .3), (x + e, d * .78, .02)], .022, k) for d in (-1, 1)]
    return induk(g.isi, pos, rot, s)
def k11h_lalat():
    """Kertas perekat kuning tergantung di gudang; beberapa lalat menempel."""
    a = random.Random(8); random.seed(8); kubus((40, .3, 20), (0, 5, 5), mat('dinding gudang', '#7f8f7c', .95, ragam=.4, gelap='#66755f', frek=2), 0); [kubus((.22, .12, 20), (-14 + 2.4 * i, 4.8, 5), kayu('tiang gudang', '#8b6a48', '#5f4630', .8, 'Z'), .02) for i in range(13)]
    for x, r, w in ((-2.9, .05, '#f4d13d'), (3.0, -.06, '#f4d13d')):
        with Kumpul() as g:
            kubus((3.7, .07, 5.0), (0, 0, -3.0), mat('perekat kuning', w, .18, lapis=1), .03); kubus((3.8, .16, .24), (0, 0, -.45), mat('jepit kayu', '#a8733f', .7), .03); antara((0, 0, -.4), (0, 0, 4), .035, mat('tali', '#d9cbb0', .9)); T = [(-1.0, -1.7, .6), (.7, -2.3, 2.3), (-.35, -3.2, 4.0), (1.05, -3.9, 1.2), (-1.15, -4.4, 5.2), (.2, -4.75, 3.0)]
            for u, z, q in (T if x < 0 else T[1:5:2]):
                with Kumpul() as h: _lalat((0, 0, 0), (0, 0, q), .62)
                induk([o for o in h.isi if o.parent is None], (u, -.05, z), (pi / 2, 0, 0))
        induk([o for o in g.isi if o.parent is None], (x, 0, 5.6), (0, r, .08 * (1 if x < 0 else -1)))
    langit([(-1, '#8d8f86'), (0, '#f4efdf'), (1, '#dfe9f2')], .75); lampu((-6, -7, 8), 900, 3, '#fff2da', (0, 0, 2.5)); lampu((8, -6, 5), 240, 4, '#dbe8ff', (0, 0, 2.5)); kamera((0, -13, 3.4), (0, 0, 2.75), 38); return dict(terang=.05)
def k11h_faraday():
    """Bejana tembaga berisi gas lampu, botol berisi cairan berminyak, dan lilin di meja laboratorium tahun 1825."""
    random.seed(2); kubus((40, 20, .4), (0, 3, -.2), kayu('meja tua', '#8a5f3e', '#57391f', .5, 'X', .45, .3), .05); kubus((40, .3, 20), (0, 6, 5), mat('dinding tua', '#5c5348', .95, ragam=.5, gelap='#443d34', frek=1.5), 0)
    t = mat('tembaga', '#c77b4a', .28, logam=1); k = mat('kuningan', '#cfa552', .3, logam=1); bubut([(0, 0), (1.25, 0), (1.3, .1), (1.3, 3.6), (1.05, 4.15), (.4, 4.4), (0, 4.42)], t, (-3.6, 1.0, 0), sudut=50); [bubut([(1.3, z), (1.36, z + .03), (1.36, z + .16), (1.3, z + .19)], k, (-3.6, 1.0, 0)) for z in (.5, 3.2)]; silinder(.16, .7, (-3.6, 1.0, 4.35), k, .03); kubus((.8, .14, .14), (-3.6, 1.0, 5.0), k, .04)
    pipa([(-3.6, .85, 4.75), (-2.6, .5, 4.9), (-1.4, .1, 4.2), (-.9, 0, 3.4), (-.9, 0, 2.95)], .07, k); b = [(0, .02), (.95, .02), (1.1, .2), (1.05, .7), (.55, 1.9), (.3, 2.3), (.3, 2.9), (.36, 2.95), (.26, 2.95), (.25, 2.3), (.5, 1.85), (.99, .7), (1.03, .24), (.9, .09), (0, .09)]
    bubut(b, kaca_jernih('kaca labu', '#c9dfe2', .7), (-.9, 0, 0), sudut=60); bubut([(0, .1), (.88, .1), (1.01, .25), (.97, .72), (.8, 1.1), (0, 1.1)], cairan('minyak bening', '#f2dc9a', .72), (-.9, 0, 0), sudut=60); _lilin(3.6, .6, .3, 1.9, .75, 170); bubut([(0, 0), (.85, 0), (.9, .12), (.35, .2), (.36, .32), (0, .32)], k, (3.6, .6, 0))
    kubus((2.6, 1.8, .12), (1.7, -1.3, .06), mat('buku catatan', '#7a3f2a', .8), .04); kubus((2.4, 1.65, .1), (1.7, -1.3, .15), mat('halaman', '#f1e6cc', .9), .02); [kubus((1.6 - .3 * (i % 3), .02, .005), (1.55, -.75 - .17 * i, .205), mat('tinta', '#4b3b2c', .9), 0) for i in range(7)]
    lampu((-5, -7, 7), 340, 3, '#ffe0b8', (0, 0, 2)); lampu((6, -5, 5), 90, 4, '#c9d8f5', (0, 0, 2)); langit([(-1, '#3b332b'), (0, '#6c5d4c'), (1, '#4b4a55')], .45); kamera((0, -12.2, 4.6), (-.1, .2, 2.15), 38); return dict(terang=.15)
def k11h_kekule():
    """Kursi tua di depan perapian; percikan apinya membentuk ular yang menggigit ekornya sendiri."""
    a = random.Random(5); random.seed(5); kubus((40, 24, .4), (0, 0, -.2), kayu('lantai tua', '#6f4a30', '#452c1b', .4, 'X', .5, .2), 0); kubus((40, .4, 24), (0, 5.5, 8), mat('dinding perapian', '#53423a', .95, ragam=.4, gelap='#3d302a', frek=1.5), 0)
    b = mat('bata', '#8f5140', .9, ragam=.4, gelap='#6b3a2d', frek=4); [kubus((1.35, 1.0, .5), ((-3.9 if s < 0 else 3.9) + (.1 if i % 2 else -.1), 4.9, .28 + .56 * i), b, .05) for s in (-1, 1) for i in range(10)]; kubus((9.8, 1.4, .5), (0, 4.8, 5.85), kayu('rak perapian', '#8a5f3e', '#57391f', .6), .06); kubus((6.6, .3, 5.4), (0, 5.3, 2.7), mat('jelaga', '#1b1614', 1), 0)
    [antara((-1.7, 4.5 + .25 * i, .35 + .28 * (i % 2)), (1.7, 4.4 - .1 * i, .4 + .28 * (i % 2)), .26, mat('kayu bakar', '#4b2f1e', .95, benjol=.8, frek=6)) for i in range(3)]; L, D_ = nyala_bahan('api perapian', '#ff8a1f', 2.4, .8, 1.1, True, '#ff4a10'), nyala_bahan('api perapian dalam', '#ffd873', 3.2, .92, 1.2)
    for i in range(12):
        x, y, t = a.uniform(-1.5, 1.5), a.uniform(4.0, 4.7), a.uniform(1.0, 2.0)
        for m, s in ((L, 1), (D_, .58)): P = [(.32 * t * s * sin(pi * u ** .62) * (1 - u) ** .75, t * s * u) for u in [j / 18 for j in range(19)]]; P[0] = (0, 0); P[-1] = (0, t * s); bubut(P, m, (x, y, .5), seg=18, sudut=0).visible_shadow = False
    titik((0, 3.4, 1.6), 900, '#ff9a45', .5); c, R = Vector((0, 2.2, 4.4)), 1.55; e = pijar('ular bara', '#ff9d3b', 5.5); T = [c + Vector((R * cos(q), 0, R * sin(q))) for q in [rad(62) + i / 70 * rad(332) for i in range(71)]]
    for i in range(70): r = .17 * min(1, (i + 3) / 26) * (1 if i < 64 else 1.0); antara(T[i], T[i + 1], r, e, seg=14); bola(r, T[i + 1], e, seg=12)
    bola(.3, T[-1], e, (1.35, .8, .85), rot=(0, rad(-28), 0)); bola(.05, T[-1] + Vector((.06, -.25, .12)), mat('mata ular', '#2a0f05', .5)); [bola(a.uniform(.015, .045), c + Vector((a.uniform(-2.6, 2.6), a.uniform(-.4, .4), a.uniform(-2.8, 2.6))), e, seg=8) for _ in range(90)]; titik((0, 1.6, 4.4), 260, '#ffab52', .4)
    k = mat('kulit kursi', '#5d2f22', .5, lapis=.4, benjol=.3, frek=5)
    with Kumpul() as g: kubus((2.3, 2.1, .8), (0, 0, .95), k, .22, seg=6); kubus((2.3, .6, 2.9), (0, -1.0, 2.1), k, .28, (.12, 0, 0), seg=6); [kubus((.5, 2.1, 1.3), (d, 0, 1.35), k, .2, seg=6) for d in (-1.25, 1.25)]; [silinder(.12, .55, (x, y, 0), mat('kaki kursi', '#3b2417', .5), .02) for x in (-1.1, 1.1) for y in (-.9, .9)]
    induk(g.isi, (3.5, .4, 0), (0, 0, -.55), 1.05); langit([(-1, '#1f1713'), (0, '#4a372a'), (1, '#2b2a33')], .4); lampu((-7, -6, 7), 120, 4, '#b9c8f0', (0, 2, 2)); kamera((-.3, -11.2, 3.9), (.2, 2.2, 3.05), 33); return dict(terang=.2)
def k11h_lonsdale():
    """Tabung sinar X, kristal kecil di penjepit, dan pelat foto berbintik simetri enam."""
    random.seed(2); _meja_studio('#7b6a58', '#54463a'); layar('#4b5a5c', dalam=9, z=-.4); k, h = mat('kuningan alat', '#cfa552', .3, logam=1), mat('besi alat', '#3b414b', .45, logam=.6)
    bola(.95, (-4.3, .4, 2.6), kaca_jernih('kaca tabung', '#c9e6ea', .8)); antara((-7.4, .4, 2.6), (-5.1, .4, 2.6), .3, kaca_jernih('kaca tabung', '#c9e6ea', .8)); antara((-5.6, .4, 2.6), (-4.5, .4, 2.6), .13, h); antara((-4.2, .4, 2.6), (-3.7, .4, 2.6), .13, k); bola(.24, (-4.32, .4, 2.6), pijar('sasaran', '#8fe3ff', 3)); kubus((2.2, 1.5, .25), (-4.6, .4, .12), h, .05); [antara((x, .4, .2), (x, .4, 1.75 if x < -4 else 1.9), .09, h) for x in (-5.6, -3.9)]
    antara((-3.3, .4, 2.6), (.1, .4, 2.6), .035, pijar('sinar', '#9fe8ff', 2.2)); silinder(.6, .2, (.2, .4, 0), k, .04); antara((.2, .4, .2), (.2, .4, 2.35), .07, k); jala('kristal', [(0, 0, -.3), (.19, .1, 0), (0, .22, 0), (-.19, .1, 0), (-.19, -.12, 0), (0, -.22, 0), (.19, -.12, 0), (0, 0, .3)], [(0, i + 1, (i + 1) % 6 + 1) for i in range(6)][::-1] + [(7, (i + 1) % 6 + 1, i + 1) for i in range(6)], mat('kristal', '#dff6ff', .05, lapis=1, pijar=.35), (.2, .4, 2.62), halus=False)
    with Kumpul() as g:
        kubus((.16, 3.9, 3.9), (0, 0, 0), kayu('bingkai pelat', '#8a5f3e', '#57391f', .8, 'Z'), .04); kubus((.06, 3.5, 3.5), (-.08, 0, 0), mat('pelat foto', '#1c2126', .3, lapis=.6), .01); s = pijar('bintik', '#e9f6ff', 1.6); silinder(.17, .03, (-.12, 0, 0), s, 0, (0, -pi / 2, 0))
        for ring, r, u in ((0, .62, .1), (1, 1.08, .075), (2, 1.42, .055)): [silinder(u * (1 if i % 2 == 0 or ring != 1 else .7), .03, (-.12, r * cos(q), r * sin(q)), s, 0, (0, -pi / 2, 0)) for i, q in enumerate([pi / 6 * (ring % 2) + 2 * pi * i / (6 if ring != 2 else 12) for i in range(6 if ring != 2 else 12)])]
    induk(g.isi, (4.0, .9, 2.6), (0, 0, .95)); kubus((1.6, 1.4, .2), (4.0, .9, .1), h, .04); antara((4.0, .9, .2), (4.0, .9, .8), .1, h); kamera((-.2, -12.6, 4.2), (-.3, .3, 2.2), 37); return dict(terang=.1)
def k11h_cincin():
    """Gelas styrofoam, sebilah tablet, polong vanili, dan kapur barus di satu meja."""
    a = random.Random(6); random.seed(6); _meja_studio('#e3c39c', '#c79a6b'); layar('#e6e9ee', dalam=9, z=-.4); f = mat('styrofoam', '#fbfbf8', .9, benjol=.5, frek=22, jarak=.02); bubut([(0, 0), (.85, 0), (1.22, 2.7), (1.3, 2.76), (1.3, 2.86), (1.12, 2.86), (.8, .16), (0, .16)], f, (-4.4, .4, 0), sudut=50); bubut([(0, 2.4), (1.08, 2.4), (1.1, 2.44), (0, 2.44)], mat('kopi', '#5b3a24', .15, lapis=.8), (-4.4, .4, 0))
    with Kumpul() as g:
        kubus((3.0, 1.7, .05), (0, 0, .05), mat('aluminium foil', '#d3d8e0', .28, logam=.9), .02); [(silinder(.26, .16, (-1.1 + .73 * i, -.42 + .84 * j, .07), kaca_jernih('mika', '#e4eef5', .6), .05), silinder(.2, .11, (-1.1 + .73 * i, -.42 + .84 * j, .08), mat('tablet', '#ffffff', .6), .03)) for i in range(4) for j in range(2)]
    induk(g.isi, (-1.0, -1.1, .02), (0, 0, .22)); [silinder(.24, .13, (x, y, 0), mat('tablet', '#ffffff', .6), .04) for x, y in ((.95, -2.1), (1.4, -1.75))]
    v = mat('vanili', '#3a2118', .45, lapis=.4, benjol=.7, frek=9, jarak=.04)
    for i in range(6): y, q = .9 - .22 * i, a.uniform(-.12, .12); pipa([(.3, y + .5, .12 + .06 * (i % 3)), (1.6, y + .55 + q, .22 + .08 * (i % 2)), (3.0, y + .5, .14 + .05 * (i % 3)), (3.9, y + .72 + q, .2)], .09, v)
    for x, y, z in ((5.0, .5, 0), (5.62, .3, 0), (5.3, -.1, 0), (4.6, -.6, 0), (5.3, .25, .44), (5.9, -.5, 0)): bola(.3, (x, y, .3 + z), mat('kapur barus', '#fbfcff', .35, lapis=.6, sss=.25))
    kamera((0, -12.8, 5.6), (.15, -.2, 1.05), 37); return dict(terang=.05)
def k11h_dua_gas():
    """Dua tabung kaca tertutup di bak es: yang bertutup biru berisi cairan, yang bertutup jingga tampak kosong."""
    a = random.Random(9); random.seed(9); _meja_studio('#c9a27a', '#94683f'); layar('#cfdde6', dalam=9, z=-.4); wadah(3.9, 1.9, .12, kaca_jernih('bak es', '#a9cfe2', .8), (0, .4, 0), bulat=.3); e = mat('es batu', '#dff3fb', .08, lapis=1, alfa=.62, benjol=.2, frek=3)
    for i in range(120):
        q, r, z = a.uniform(0, 2 * pi), 3.45 * a.random() ** .5, a.uniform(.35, 1.75); x, y = r * cos(q), .4 + r * sin(q)
        if min(math.hypot(x + 1.5, y - .1), math.hypot(x - 1.5, y - .1)) < .85: continue
        kubus((.55, .55, .5), (x, y, z), e, .09, (a.uniform(-.6, .6), a.uniform(-.6, .6), a.uniform(0, 3)))
    for x, w, isi_ in ((-1.5, '#2f62d9', 1), (1.5, '#ef8a22', 0)):
        bubut([(0, .25), (.3, .3), (.5, .5), (.56, .8), (.56, 4.5), (.5, 4.5), (.5, .82), (.45, .55), (.27, .37), (0, .32)], kaca_jernih('kaca tabung gas', '#b9d8e6', .75), (x, .1, 0), sudut=60); silinder(.62, .55, (x, .1, 4.35), mat('tutup' + w, w, .45, lapis=.4), .08)
        if isi_: bubut([(0, .33), (.26, .38), (.44, .56), (.49, .82), (.49, 2.45), (0, 2.45)], cairan('butana cair', '#8fd0f2', .8), (x, .1, 0), sudut=60)
    antara((4.6, -.6, .3), (2.9, .6, 3.9), .07, mat('termometer', '#f4f7fa', .2, lapis=1, alfa=.5)); antara((4.6, -.6, .3), (3.6, .1, 2.4), .03, mat('raksa merah', '#d9302c', .3)); kamera((0, -12.6, 5.2), (.15, 0, 2.2), 38); return dict(terang=.05)
def k11h_semprot():
    """Botol pompa berisi cairan antiseptik dan kaleng semprot yang mengeluarkan kabut."""
    a = random.Random(4); random.seed(4); _meja_studio('#dcc09b', '#b98d60'); layar('#dce8ea', dalam=9, z=-.4); bubut([(0, 0), (.95, 0), (1.05, .1), (1.05, 2.9), (.8, 3.25), (.36, 3.4), (.36, 3.6), (0, 3.6)], kaca_jernih('botol pompa', '#bfe0ea', .55), (-3.0, .2, 0), sudut=50); bubut([(0, .08), (.95, .08), (.97, .14), (.97, 2.45), (0, 2.45)], cairan('cairan antiseptik', '#a7dff0', .6), (-3.0, .2, 0), sudut=50)
    p = mat('pompa', '#2f62d9', .4, lapis=.5); silinder(.42, .4, (-3.0, .2, 3.5), p, .05); silinder(.12, .5, (-3.0, .2, 3.85), p, .02); kubus((1.3, .46, .28), (-2.75, .2, 4.42), p, .12); antara((-3.0, .2, .3), (-3.0, .2, 3.5), .05, mat('selang pompa', '#eef3f6', .5)); kubus((1.35, .03, 1.2), (-3.0, -.86, 1.45), mat('label antiseptik', '#ffffff', .7), .02); [kubus(u, (-3.0, -.89, 1.45), mat('palang', '#2f9e44', .6), .01) for u in ((.62, .03, .2), (.2, .036, .62))]
    c = mat('kaleng', '#e0592a', .3, logam=.5, lapis=.6); s = mat('timah', '#c9ced8', .3, logam=1); bubut([(0, 0), (.95, 0), (1.0, .06), (1.0, 3.7), (.95, 3.8)], c, (2.4, .2, 0)); bubut([(1.02, 3.68), (1.03, 3.78), (.75, 4.1), (.4, 4.22), (0, 4.22)], s, (2.4, .2, 0), sudut=60); bubut([(.98, .0), (1.03, .03), (1.03, .14), (.98, .17)], s, (2.4, .2, 0)); silinder(.2, .42, (2.4, .2, 4.18), mat('tombol semprot', '#f7f7f4', .5), .05); kubus((1.5, .03, 1.5), (2.4, -.79, 1.9), mat('label kaleng', '#f6d25a', .7), .02)
    kabut = mat('kabut semprot', '#ffffff', .9, alfa=.12); [bola(.05 + .5 * u, (2.6 + 4.2 * u, .2 + a.uniform(-.5, .5) * u, 4.42 + a.uniform(-.75, .75) * u), kabut, seg=16) for u in [a.random() ** .8 for _ in range(70)]]; [bola(a.uniform(.012, .03), (2.6 + 4.2 * u, .1 + a.uniform(-.7, .7) * u, 4.42 + a.uniform(-1.0, 1.0) * u), mat('butir semprot', '#ffffff', .2, pijar=.4), seg=8) for u in [a.random() for _ in range(220)]]
    kamera((.3, -13.0, 4.8), (.4, 0, 2.35), 37); return dict(terang=.05)
def k11h_getah():
    """Karet gelang warna-warni yang teregang di balok, dan bola golf lama dari getah perca di samping bongkahnya."""
    a = random.Random(7); random.seed(7); _meja_studio('#d9b48a', '#ab7c4d'); layar('#dfe6ea', dalam=9, z=-.4); W = ('#d9493a', '#2f9e44', '#e8b02a', '#2f62d9', '#d9493a', '#ef8a22')
    kubus((3.4, 1.7, 1.9), (-3.4, .5, .95), kayu('balok kayu', '#e2c08f', '#c2965f', .7), .08)
    for i, w in enumerate(W): x = -4.65 + .5 * i; pipa([(x + dx, .5 + dy * .92, .95 + dz * 1.0) for dx, dy, dz in ((0, -1, -1), (.03, -1, 0), (0, -1, 1), (-.02, 0, 1), (0, 1, 1), (.02, 1, 0), (0, 1, -1), (0, 0, -1))], .065, mat('karet' + w, w, .5, sss=.2), True, 'POLY')
    for i in range(9): x, y, r, q = -4.9 + .62 * i + a.uniform(-.2, .2), -1.7 + a.uniform(-.45, .4), a.uniform(.42, .6), a.uniform(0, 3); w = W[i % 6]; pipa([(x + r * cos(t) * (1 + .12 * sin(2 * t + q)), y + r * .8 * sin(t), .06 + .02 * (i % 3)) for t in [2 * pi * j / 14 for j in range(14)]], .05, mat('karet' + w, w, .5, sss=.2), True)
    m = mat('getah perca', '#8a5a3f', .55, lapis=.25, ragam=.4, gelap='#6b432e', frek=4, benjol=.25); c = mat('cat bola golf', '#efe9da', .45, lapis=.4, ragam=.25, gelap='#cfc4ab', frek=3); bola(1.0, (2.7, .1, 1.0), c, seg=72); R = 1.0
    for i in range(210):
        z = 1 - 2 * (i + .5) / 210; q = i * 2.39996; r = math.sqrt(1 - z * z); p = Vector((r * cos(q), r * sin(q), z)); bola(.075, Vector((2.7, .1, 1.0)) + p * R * .975, c, seg=10)
    [bola(s, (x, y, z), m, (1.3, 1, .75), rot=(0, 0, q), goyang=.3, frek=1.4) for x, y, z, s, q in ((4.9, .7, .5, .75, .3), (5.2, -.7, .32, .45, 1.2), (4.2, -1.1, .22, .32, 2))]; kamera((0, -13.0, 5.4), (0, -.1, 1.0), 38); return dict(terang=.05)
def k11h_titan():
    """Danau metana di Titan: langit jingga berkabut, pantai es, dan sebuah wahana pendarat."""
    a = random.Random(12); random.seed(12); lembar(lambda u, v: ((x := -60 + 120 * u), (y := -14 + 110 * v), max(-.6, 1.6 * noise.noise(Vector((x * .09, y * .06, 2))) + 1.0 * noise.noise(Vector((x * .22, y * .16, 7))) * .5 + (.055 * max(0, y - 46)) ** 1.6 * 1.2 + .8 * max(0, abs(x) / 24 - .55) - .35)), 260, 220, mat('tanah titan', '#8a5a2e', .95, ragam=.5, gelap='#6a4222', benjol=.6, frek=1.2, jarak=.1))
    kubus((160, 160, .2), (0, 40, -.12), mat('danau metana', '#3b2413', .04, lapis=1, benjol=.05, frek=.8, jarak=.03), 0); e = mat('kerikil es', '#c79b6b', .75, ragam=.4, gelap='#a37a4e', benjol=.4, frek=4)
    for i in range(150):
        x, y = a.uniform(-9, 9), a.uniform(-8.5, -3.2) + .35 * abs(a.uniform(-3, 3)); r = a.uniform(.08, .42) * (1.1 if abs(x) > 3 else .7); bola(r, (x, y, .02 + r * .25), e, (1.2, 1, .65), rot=(0, 0, a.uniform(0, 3)), goyang=.15, frek=1.5, seg=16)
    with Kumpul() as g:   # wahana pendarat berbentuk cakram, untuk memberi ukuran
        b, h = mat('badan wahana', '#d9c9a6', .45, lapis=.4), mat('besi wahana', '#4a4038', .5, logam=.5); bubut([(0, .55), (1.1, .5), (1.35, .72), (1.3, .92), (.95, 1.12), (.55, 1.22), (0, 1.24)], b, sudut=40); silinder(.34, .3, (0, 0, 1.2), h, .04); antara((.5, .2, 1.1), (.62, .25, 2.0), .03, h); bola(.08, (.62, .25, 2.02), mat('lampu wahana', '#fff1c4', .4, pijar=2)); [antara((.7 * cos(q), .7 * sin(q), .6), (1.35 * cos(q), 1.35 * sin(q), .02), .05, h) for q in (.6, 2.2, 3.8, 5.3)]
    induk(g.isi, (-4.3, -3.4, .12), (.06, -.05, .3), 1.0)
    langit([(-1, '#5a3517'), (-.02, '#e3a254'), (.1, '#d9924a'), (.45, '#b4702f'), (1, '#8a5221')], .85); matahari((-.5, .5, -.6), 1.6, '#ffd9a0', 12); kamera((0, -15, 3.2), (0, 10, 2.6), 34); return dict(terang=.1)
def k11h_dua_api():
    """Dua tungku gas: api biru dengan panci bersih, api kuning dengan panci berjelaga."""
    a = random.Random(2); random.seed(2); kubus((40, 12, .4), (0, 1, -.2), mat('meja keramik', '#c9ced6', .25, lapis=.6), .05); layar('#5f6b78', dalam=8, z=-.6); h, k = mat('besi tungku', '#262a31', .5, logam=.4), mat('kuningan tungku', '#c9a04c', .3, logam=1)
    for x, kuning in ((-3.6, 0), (3.6, 1)):
        silinder(2.0, .14, (x, 0, 0), mat('alas tungku', '#8d949f', .25, logam=1), .05); silinder(.95, .42, (x, 0, .1), k, .06); silinder(.82, .14, (x, 0, .5), h, .05)
        for i in range(4): q = pi / 4 + i * pi / 2; kubus((2.0, .16, .16), (x + 1.35 * cos(q), 1.35 * sin(q), 1.72), h, .04, (0, 0, q)); kubus((.16, .16, 1.75), (x + 2.3 * cos(q), 2.3 * sin(q), .87), h, .04, (0, 0, q))
        p = mat('panci ' + str(kuning), '#c9ced8', .25, logam=1); bubut([(0, 1.82), (1.75, 1.82), (1.9, 1.95), (1.9, 3.9), (1.98, 3.95), (1.98, 4.02), (1.82, 4.02), (1.82, 2.0), (0, 1.9)], p, (x, 0, 0), sudut=50); [pipa([(x + d * 1.88, 0, 3.4), (x + d * 2.45, 0, 3.5), (x + d * 2.45, 0, 3.15), (x + d * 1.88, 0, 3.05)], .09, h) for d in (-1, 1)]
        if kuning:
            j = mat('jelaga panci', '#121110', 1, alfa=.93); bubut([(0, 1.80), (1.77, 1.80), (1.925, 1.95), (1.925, 2.5), (1.915, 2.52)], j, (x, 0, 0), sudut=50); [bola(a.uniform(.1, .26), (x + 1.88 * cos(q), 1.88 * sin(q), 2.45 + a.uniform(0, .3)), j, (1.3, .15, 1.5), rot=(0, 0, q + pi / 2), seg=16) for q in [a.uniform(pi, 2 * pi) for _ in range(70)]]
            L, D_ = nyala_bahan('api kuning', '#ffa51f', 2.6, .85, 1.1, True, '#ff6a10'), nyala_bahan('api kuning dalam', '#ffe08a', 3.4, .92, 1.2)
            for i in range(20):
                q = 2 * pi * i / 20; t = a.uniform(1.0, 1.55); d = .62 + .3 * (i % 2)
                for m, s in ((L, 1), (D_, .55)): P = [(.34 * t * s * sin(pi * u ** .62) * (1 - u) ** .75, t * s * u) for u in [w / 16 for w in range(17)]]; P[0] = (0, 0); P[-1] = (0, t * s); bubut(P, m, (x + d * cos(q), d * sin(q), .55), seg=16, sudut=0, rot=(a.uniform(-.2, .2), a.uniform(-.2, .2), 0)).visible_shadow = False
            titik((x, -.8, 1.2), 160, '#ffab52', .4)
        else:
            L, D_ = nyala_bahan('api biru', '#2f7dff', 4.5, .8, 1.1, False), nyala_bahan('api biru dalam', '#9fd8ff', 6, .75, 1.2)
            for i in range(26): q = 2 * pi * i / 26; bola(.18, (x + 1.05 * cos(q), 1.05 * sin(q), .85), L, (.7, .7, 2.5), 14, (.3 * sin(q), -.3 * cos(q), 0)); bola(.09, (x + 1.05 * cos(q), 1.05 * sin(q), .68), D_, (.7, .7, 2.0), 12)
            lampu((x, -1.5, 1.0), 70, 1.5, '#5b9bff', (x, 0, .8))
    langit([(-1, '#6b6f78'), (0, '#e9edf3'), (1, '#dfe8f5')], .4); lampu((-6, -8, 9), 700, 3.5, '#fff0dc', (0, 0, 2)); lampu((7, -6, 6), 220, 4, '#dbe8ff', (0, 0, 2)); kamera((0, -13.2, 4.6), (0, 0, 2.0), 36); return dict(terang=.08)

# ---------- pelajaran 17 sampai 23 ----------
def _labu(x, y, z, r, w, alfa, nyala=0):
    """Labu bulat bersumbat berisi gas, duduk di cincin gabus."""
    a = pi - math.asin(.3 / r); k = kaca_jernih('kaca labu', '#a3cbdd', .8); P = [(r * sin(a * i / 44), r - r * cos(a * i / 44)) for i in range(45)]; t = P[-1][1]
    bubut(P + [(.3, t + .95), (.38, t + 1.0), (.38, t + 1.08), (.24, t + 1.08), (.24, t)], k, (x, y, z), sudut=60); bola(r * .955, (x, y, z + r), mat('gas' + w, w, .9, alfa=alfa, pijar=nyala), seg=64)
    bubut([(.2, t + .55), (.23, t + .55), (.33, t + 1.45), (.29, t + 1.5), (0, t + 1.5), (0, t + .55)], mat('gabus', '#c99d68', .9, benjol=.5, frek=14), (x, y, z)); bubut([(.95 + .2 * cos(q), .2 + .2 * sin(q)) for q in [2 * pi * i / 20 for i in range(21)]], mat('cincin gabus', '#b98753', .9, benjol=.5, frek=12), (x, y, 0))
def k11h_tabung():
    """Dua labu berisi metana dan klorin: di kotak gelap gasnya tetap kuning kehijauan, di bawah lampu menjadi bening."""
    random.seed(6); _meja_studio('#c9a27a', '#94683f'); layar('#cfdbe2', dalam=9, z=-.4); h = mat('kotak gelap', '#1d2027', .85); X, L, T, P = -3.1, 4.3, 5.0, 3.6
    for u, p in (((L, .14, T), (X, 2.2, T / 2)), ((.14, P, T), (X - L / 2, .4, T / 2)), ((.14, P, T), (X + L / 2, .4, T / 2)), ((L + .14, P, .14), (X, .4, T)), ((L, P, .14), (X, .4, .07))): kubus(u, p, h, .02)
    _labu(X, .3, .28, 1.45, '#d6de62', .42, .16); _labu(2.7, .1, .16, 1.45, '#eef6f8', .12)
    s = mat('lampu meja', '#d9493a', .35, lapis=.6); b = mat('batang lampu', '#c9ced8', .25, logam=1); silinder(1.0, .18, (6.1, 1.2, 0), s, .06); antara((6.1, 1.2, .15), (6.5, 1.3, 3.3), .07, b); antara((6.5, 1.3, 3.3), (4.7, .8, 5.6), .07, b); bola(.13, (6.5, 1.3, 3.3), s)
    with Kumpul() as g: bubut([(.18, 0), (.3, -.1), (.85, -1.05), (.8, -1.05), (.25, -.12), (.15, -.04)], s, sudut=60); bola(.3, (0, 0, -.62), lampu_bahan('bohlam', '#fff1c9', 14)); silinder(.2, .35, (0, 0, -.05), s, .04)
    d = Vector((2.7, .1, 1.7)) - Vector((4.55, .75, 5.7)); induk(g.isi, (4.55, .75, 5.75), tuple(d.to_track_quat('-Z', 'Y').to_euler())); titik((4.0, .45, 4.75), 420, '#ffe3a8', .25); lampu((-3.1, -4.2, 3.0), 60, 1.2, '#eef4ff', (-3.1, .3, 1.8))
    kamera((.15, -13.6, 5.0), (.25, .1, 2.35), 35); return dict(terang=0)
def k11h_margarin():
    """Botol minyak goreng, sebatang margarin di piring, dan roti yang sudah dioles."""
    random.seed(5); _meja_studio('#d8b58c', '#a97c50'); layar('#e4dccb', dalam=9, z=-.4); mg = mat('margarin', '#f6d558', .42, lapis=.25, sss=.35)
    with Kumpul() as g:
        bubut([(0, .02), (.62, .02), (.74, .14), (.74, 1.0), (.66, 1.2), (.74, 1.4), (.74, 2.6), (.5, 3.3), (.27, 3.6), (.27, 3.9), (.24, 3.9), (.24, 3.55)], kaca_jernih('botol minyak', '#e9d9a0', .55), sudut=60); bubut([(0, .07), (.68, .07), (.69, 1.0), (.62, 1.2), (.69, 1.4), (.69, 2.58), (.6, 2.86), (0, 2.86)], cairan('minyak goreng', '#f3b71e', .8), sudut=60)
        silinder(.32, .4, (0, 0, 3.8), mat('tutup minyak', '#d9372e', .4, lapis=.4), .05); kubus((.98, .02, .95), (0, -.745, 1.95), mat('label minyak', '#fdfbf3', .7), .02); bola(.24, (0, -.76, 1.98), mat('biji label', '#5f9a3a', .6), (1, .1, 1.25))
    induk(g.isi, (-4.2, .7, 0), (0, 0, 0), 1.18); q = mat('piring', '#f4f6f8', .2, lapis=.8); bubut([(0, .05), (1.5, .05), (2.35, .3), (2.4, .36), (2.3, .36), (1.45, .14), (0, .14)], q, (.1, .55, 0), sudut=50)
    kubus((2.3, 1.25, 1.05), (.35, .6, .68), mg, .07, (0, 0, .06)); [kubus((.2, 1.22, 1.0), (-1.05 - .3 * i, .52, .62 - .1 * i), mg, .05, (0, -.32 - .3 * i, .06)) for i in range(2)]
    with Kumpul() as g: kubus((2.4, .42, .05), (1.2, 0, 0), mat('mata pisau', '#d5dae2', .18, logam=1), .02); antara((0, 0, 0), (-1.7, 0, 0), .14, kayu('gagang pisau', '#8a5a36', '#583619', .8), .11)
    induk(g.isi, (.1, -1.9, .09), (0, 0, .22)); kl, rt = mat('kulit roti', '#b06a2c', .85, benjol=.4, frek=9), mat('isi roti', '#f5e3bd', .95, benjol=.7, frek=16, jarak=.03)
    with Kumpul() as g: kubus((2.5, 2.3, .42), (0, 0, .21), kl, .2, seg=6); kubus((2.24, 2.04, .4), (0, 0, .25), rt, .16, seg=6); lembar(lambda u, v: ((u - .5) * 1.85 + .08 * sin(9 * v), (v - .5) * 1.6 + .07 * sin(11 * u), .47 + .035 * sin(7 * u + 3) * sin(9 * v)), 40, 40, mg, tebal=.05)
    induk(g.isi, (4.4, -.5, 0), (0, 0, -.25)); kamera((0, -13.8, 6.2), (.1, 0, 1.85), 36); return dict(terang=.05)
def k11h_layar():
    """Botol semprot berisi cairan pembersih, kain halus, dan kacamata."""
    random.seed(4); _meja_studio('#cfb08a', '#9d754c'); layar('#dbe5ec', dalam=9, z=-.4)
    with Kumpul() as g:
        bubut([(0, .02), (.92, .02), (1.0, .12), (1.0, 2.3), (.86, 2.75), (.36, 3.05), (.33, 3.35), (0, 3.35)], kaca_jernih('botol semprot', '#a8d3e6', .55), sudut=50); bubut([(0, .08), (.9, .08), (.94, .16), (.94, 1.95), (0, 1.95)], cairan('cairan pembersih', '#8fd3ee', .55), sudut=50); p, b = mat('kepala semprot', '#f5f6f8', .35, lapis=.5), mat('pelatuk', '#2f62d9', .4, lapis=.4)
        silinder(.4, .42, (0, 0, 3.2), b, .05); kubus((1.55, .5, .55), (-.22, 0, 3.95), p, .16); kubus((.3, .42, .5), (.1, 0, 3.6), p, .08); silinder(.15, .3, (-.95, 0, 3.98), b, .03, (0, -pi / 2, 0)); pipa([(-.55, 0, 3.7), (-.75, 0, 3.4), (-.72, 0, 3.0)], .1, b); antara((0, 0, .3), (0, 0, 3.3), .05, mat('selang semprot', '#eef3f6', .5)); kubus((1.3, .02, 1.1), (0, -1.0, 1.2), mat('label pembersih', '#ffffff', .7), .02); bola(.3, (0, -1.02, 1.25), mat('tetes label', '#2f8fd0', .5), (1, .1, 1))
    induk(g.isi, (-3.5, .6, 0), (0, 0, -.12), 1.12); k = mat('kain mikrofiber', '#7c8fd6', .95, benjol=.6, frek=22, jarak=.02)
    lembar(lambda u, v: (-1.1 + 6.6 * u, -2.3 + 4.3 * v + .15 * sin(6 * u), .06 + .05 * (1 + sin(7 * u + 3 * v)) + .12 * math.exp(-((u - .9) ** 2 + (v - .15) ** 2) * 30)), 90, 60, k, rot=(0, 0, .08), tebal=.05); f = mat('bingkai kacamata', '#2a2d36', .25, lapis=.8); lk = kaca_jernih('lensa', '#9fc6dc', .9)
    with Kumpul() as g:
        for s in (-1, 1):
            O = [(s * 1.12 + .88 * cos(t) * (1 + .05 * cos(2 * t)), 0, .82 + .72 * sin(t) * (1 - .04 * cos(2 * t))) for t in [2 * pi * i / 28 for i in range(28)]]; pipa(O, .075, f, True); jala('lensa', [(s * 1.12, .0, .82)] + O, [(0, i + 1, (i + 1) % 28 + 1) for i in range(28)], lk); pipa([(s * 2.0, 0, 1.1), (s * 2.08, .25, 1.12), (s * 2.02, 2.0, 1.02), (s * 1.92, 2.7, .3)], .07, f)
        pipa([(-.27, 0, 1.0), (0, -.04, 1.16), (.27, 0, 1.0)], .07, f)
    induk(g.isi, (2.3, -.75, .22), (0, 0, .22), 1.12); kamera((0, -13.2, 5.4), (.1, 0, 1.85), 36); return dict(terang=.05)
def k11h_tebu():
    """Batang tebu, butiran plastik putih, dan barang plastik yang dibuat dari butiran itu."""
    a = random.Random(6); random.seed(6); _meja_studio('#d9b991', '#ab8257'); layar('#e1e8dd', dalam=9, z=-.4); W = [mat(f'batang tebu {i}', w, .45, lapis=.3, ragam=.3, gelap=g) for i, (w, g) in enumerate((('#a9b54e', '#7d8c35'), ('#93a644', '#66782c'), ('#8a6a63', '#5f403c')))]; bk, ptg = mat('buku tebu', '#e4dcb0', .8), mat('potongan tebu', '#f1eccb', .8, benjol=.5, frek=20)
    for i, (y, z, dx, r) in enumerate(((-1.5, .3, 0, .02), (-.85, .3, .3, -.02), (-.2, .3, -.1, .01), (.45, .3, .2, -.03), (-1.18, .86, .1, -.01), (-.52, .86, -.2, .03), (.12, .86, .25, 0), (-.85, 1.42, 0, .02))):
        with Kumpul() as g:
            x = -2.75
            for j in range(5):
                l = a.uniform(1.0, 1.25); antara((x, 0, 0), (x + l, 0, 0), .29, W[(i + (i > 4)) % 3], .29); silinder(.315, .09, (x + l - .045, 0, 0), bk, .03, (0, pi / 2, 0)); x += l
            silinder(.27, .03, (x + .0, 0, 0), ptg, .005, (0, pi / 2, 0)); silinder(.27, .03, (-2.78, 0, 0), ptg, .005, (0, pi / 2, 0))
        induk(g.isi, (-3.6 + dx, y, z), (0, 0, r + .1))
    m = mat('butiran plastik', '#ffffff', .3, lapis=.5, sss=.3)
    for i in range(230): q, r = a.uniform(0, 2 * pi), 1.35 * a.random() ** .6; bola(a.uniform(.1, .13), (1.35 + r * cos(q), -1.5 + .75 * r * sin(q), .1 + .62 * max(0, 1 - r / 1.35) * a.random()), m, (1, 1, .85), seg=14)
    bubut([(0, 0), (.72, 0), (.8, .1), (.8, 2.1), (.62, 2.5), (.34, 2.62), (.34, 2.85), (0, 2.85)], mat('botol putih', '#f7f8f6', .35, lapis=.4, sss=.2), (2.7, 1.1, 0), sudut=50); silinder(.42, .5, (2.7, 1.1, 2.8), mat('tutup hijau', '#4f9a45', .4, lapis=.4), .06); kubus((.92, .02, .9), (2.7, .3, 1.25), mat('label hijau', '#a9d18e', .7), .02)
    for x, y, z, w in ((4.4, .2, 0, '#d9493a'), (5.55, .5, 0, '#2f62d9'), (4.95, .3, .62, '#f2c14b'), (4.2, -1.4, 0, '#2f9e44')):
        c = mat('balok mainan' + w, w, .3, lapis=.5); kubus((1.1, .74, .6), (x, y, .3 + z), c, .04); [silinder(.13, .12, (x + dx, y + dy, .6 + z), c, .03) for dx in (-.27, .27) for dy in (-.18, .18)]
    kamera((0, -13.2, 6.4), (.2, 0, 1.0), 37); return dict(terang=.05)
def _kolom(x, y, r, h, m, n=4, lampu_=True):
    """Kolom distilasi dengan lantai kerja dan lampu."""
    bubut([(0, 0), (r, 0), (r, h)] + [(r * cos(q), h + .8 * r * sin(q)) for q in [pi / 2 * i / 10 for i in range(1, 11)]], m, (x, y, 0), sudut=50); b, l = mat('besi kilang', '#6d7686', .5, logam=.7), lampu_bahan('lampu kilang', '#ffd98a', 16)
    for i in range(n):
        z = h * (i + 1) / (n + .35); bubut([(r, z), (r + .3, z), (r + .3, z + .05), (r, z + .05)], b, (x, y, 0)); bubut([(r + .28, z + .28), (r + .31, z + .28), (r + .31, z + .31), (r + .28, z + .31)], b, (x, y, 0))
        if lampu_: [bola(.055, (x + (r + .3) * cos(q), y + (r + .3) * sin(q), z + .2), l, seg=10) for q in (-2.4, -1.57, -.7)]
    [antara((x + r + .04, y - .1 + d, .2), (x + r + .04, y - .1 + d, h), .015, b, seg=6) for d in (-.09, .09)]
def k11h_kilang():
    """Kilang minyak saat senja, tercermin di air."""
    a = random.Random(9); random.seed(9); kubus((90, 60, .4), (0, 34, .1), mat('tanah kilang', '#3a3f4c', .95), 0); kubus((90, 40, .3), (0, -14, -.2), mat('air senja', '#26344f', .06, lapis=1, benjol=.25, frek=2.2, jarak=.03), 0); p = mat('kolom perak', '#c2cad6', .34, logam=.75); g_ = mat('kolom gelap', '#8c96a7', .4, logam=.7)
    with Kumpul() as g:
        for x, y, r, h, m, n in ((-4.6, 6, .62, 7.6, p, 6), (-2.7, 7, .42, 5.6, g_, 4), (-6.3, 7, .4, 4.6, p, 3), (-.9, 6.2, .5, 6.4, p, 5), (1.0, 7.2, .36, 4.4, g_, 3)): _kolom(x, y, r, h, m, n)
        b, l = mat('besi kilang', '#6d7686', .5, logam=.7), lampu_bahan('lampu kilang', '#ffd98a', 16)
        for z in (1.2, 1.55, 1.9): antara((-8.4, 4.9, z), (8.4, 4.9, z), .085, p if z != 1.55 else mat('pipa hijau', '#4f8f7a', .4, logam=.4))
        for x in [-8 + 2.0 * i for i in range(9)]: [antara((x, y, 0), (x, y, 2.05), .05, b) for y in (4.75, 5.1)]; bola(.06, (x, 4.7, 2.15), l, seg=10)
        for x in (3.6, 6.2): bola(1.12, (x, 7.2, 1.75), mat('tangki bola', '#e6eaf0', .4, lapis=.3)); [antara((x + .95 * cos(q), 7.2 + .95 * sin(q), 0), (x + 1.05 * cos(q), 7.2 + 1.05 * sin(q), 1.7), .06, b) for q in [2 * pi * i / 8 for i in range(8)]]
        for i in range(26): kubus((a.uniform(.5, 1.3), .8, a.uniform(.5, 1.6)), (a.uniform(-8.5, 8.5), a.uniform(6.6, 8.6), .5), g_ if i % 2 else b, .03)
        for i in range(60): bola(.045, (a.uniform(-8.6, 8.6), a.uniform(4.6, 6.4), a.uniform(.35, 2.6)), l, seg=8)
        antara((8.0, 8.4, 0), (8.0, 8.4, 7.2), .11, b); L = nyala_bahan('suar kilang', '#ff9a35', 5, .85, 1.1, True, '#ff5a15'); P = [(.36 * sin(pi * u ** .62) * (1 - u) ** .7, 1.7 * u) for u in [j / 20 for j in range(21)]]; P[0], P[-1] = (0, 0), (0, 1.7); bubut(P, L, (8.0, 8.4, 7.2), rot=(0, .5, 0), sudut=0).visible_shadow = False
    [titik((x, 4.2, 2.6), 240, '#ffc77a', .4) for x in (-6, -2, 2, 6)]; titik((8.4, 8.0, 8.3), 500, '#ff9a45', .5); langit([(-1, '#2b3350'), (0, '#f2a25f'), (.1, '#d98585'), (.32, '#7f7fb5'), (1, '#2c3a6b')], .75); kamera((.4, -12.4, 3.6), (.3, 6, 3.2), 33); return dict(terang=.1)
def k11h_pompa():
    """Pompa bensin dengan tiga selang bernomor 90, 92, dan 98; motor di kiri, mobil di kanan."""
    random.seed(3); kubus((60, 40, .4), (0, 8, -.2), mat('beton spbu', '#c5c8cc', .9, ragam=.25, gelap='#aeb2b8', frek=3), 0); kubus((9.6, 3.4, .3), (0, .3, .1), mat('pulau pompa', '#e8eaee', .8), .08); [kubus((1.1, 3.42, .1), (-4.2 + 1.68 * i, .3, .21), mat('garis kuning', '#f2c230', .7), .01) for i in range(6) if i % 2 == 0]
    c, hj = mat('badan pompa', '#f6f7f9', .3, lapis=.6), mat('badan pompa bawah', '#33507f', .35, lapis=.6); kubus((4.6, 1.5, 3.1), (0, .5, 1.8), hj, .12); kubus((4.6, 1.5, 2.3), (0, .5, 4.4), c, .12); kubus((4.9, 1.7, .5), (0, .5, 5.75), hj, .1); kubus((3.0, .06, 1.0), (0, -.27, 4.85), mat('layar pompa', '#0f1626', .12, lapis=1), .04)
    for i, s in enumerate(('28,5', '342.000')): tulis(s, .36, (.05, -.31, 5.07 - .45 * i), '#7ef0b0')
    for i, (n, w) in enumerate((('90', '#2f9e44'), ('92', '#2f62d9'), ('98', '#d9302c'))):
        x = -1.45 + 1.45 * i; m = mat('warna' + n, w, .4, lapis=.5); kubus((1.1, .08, .78), (x, -.28, 3.78), m, .06); tulis(n, .56, (x, -.33, 3.78), '#ffffff'); kubus((.74, .3, 1.25), (x, -.3, 2.55), mat('sarung', '#20252f', .6), .06)
        with Kumpul() as g: kubus((.34, .42, .8), (0, 0, 0), m, .1); antara((0, -.02, .32), (0, .1, .95), .09, mat('moncong', '#c9ced8', .25, logam=1)); pipa([(-.02, -.18, -.28), (-.02, -.42, -.1), (-.02, -.34, .3)], .05, mat('pelatuk pompa', '#2a2f3a', .5))
        induk(g.isi, (x, -.62, 2.5), (.12, 0, 0)); pipa([(x, -.62, 2.1), (x, -.95, 1.2), (x + .12, -1.1, .62), (x + .45, -.9, .5), (x + .62, -.5, 1.2), (x + .58, -.3, 1.9)], .085, mat('selang karet', '#1d2027', .6))
    from adegan_sistem_linear import _mobil, _motor
    _motor((-5.9, -1.4, 0), '#d9372e', -.95, 2.1); _mobil((7.4, 1.9, 0), '#e9ecf1', .5, 1.9); [silinder(.35, 12, (x, 4.6, 0), mat('tiang kanopi', '#e3e6eb', .4), .02) for x in (-6.6, 6.6)]; kubus((40, .4, 9), (0, 15, 4.5), mat('toko', '#e9dfca', .9), 0); [kubus((3.0, .1, 3.6), (-12 + 4.8 * i, 14.7, 3.4), mat('kaca toko', '#8fb3c9', .1, lapis=1), .02) for i in range(6)]
    langit([(-1, '#b9b4a8'), (0, '#eef4fb'), (.3, '#b5d6f2'), (1, '#7fb4e6')], .85); matahari((.5, .75, -1), 2.6, '#fff0d8', 3); lampu((0, -9, 7), 500, 6, '#eef4ff', (0, 0, 3)); kamera((0, -14.6, 4.6), (.1, 0, 2.95), 34, f=5.6); return dict(terang=.05)
def _naik_motor(p, w, putar, s, baju, helm):
    """Motor dengan pengendara berhelm, menghadap sumbu y positif."""
    from adegan_sistem_linear import _motor
    with Kumpul() as g:
        _motor((0, 0, 0), w); b, c, k = mat('jaket' + baju, baju, .85), mat('celana', '#39424f', .9), mat('kulit', '#b9835a', .6, sss=.2); bola(.3, (0, -.46, 1.5), b, (1, .8, 1.35)); bola(.25, (0, -.36, 2.14), mat('helm' + helm, helm, .25, lapis=.8)); bola(.16, (0, -.38, 1.92), k)
        for d in (-1, 1): antara((d * .27, -.42, 1.72), (d * .36, .02, 1.38), .085, b); antara((d * .36, .02, 1.38), (d * .38, .5, 1.27), .07, b); antara((d * .16, -.5, 1.14), (d * .26, .22, 1.0), .12, c); antara((d * .26, .22, 1.0), (d * .24, .1, .42), .09, c); kubus((.14, .34, .1), (d * .24, .18, .36), mat('sepatu', '#22252c', .7), .03)
    return induk([o for o in g.isi if o.parent is None], p, (0, 0, putar), s)
def k11h_macet():
    """Jalan kota yang macet: deretan mobil dan motor dari belakang, gedung memudar di kejauhan."""
    from adegan_sistem_linear import _mobil
    a = random.Random(12); random.seed(12); kubus((16.4, 160, .2), (0, 60, -.1), mat('aspal macet', '#5b5f68', .95, ragam=.25, gelap='#4d515a', frek=4), 0); [kubus((9, 160, .5), (s * 12.7, 60, -.02), mat('trotoar macet', '#b9bcc2', .9), .05) for s in (-1, 1)]; p = mat('marka', '#f3f4f6', .8); [kubus((.16, 1.6, .02), (x, 1 + 3.6 * j, .02), p, 0) for x in (-2.7, 2.7) for j in range(26)]
    W = ['#d9372e', '#e9ecf1', '#33415c', '#f2c14b', '#2f8f8a', '#8b93a3', '#1f2937', '#c2562f']
    for j in range(13):
        for i, x in enumerate((-5.4, 0, 5.4)):
            y = 4.6 + 6.2 * j + (0, 1.7, .8)[i]
            if (i + j) % 4 == 1: [_naik_motor((x + dx, y + dy, 0), W[(i + 2 * j + k) % 8], a.uniform(-.05, .05), 1.35, ('#3c6fb8', '#5a8f5a', '#b5523f', '#6a5a86')[(i + j + k) % 4], ('#f3f4f6', '#d9372e', '#22252c', '#f2c14b')[(j + 2 * k) % 4]) for k, (dx, dy) in enumerate(((-1.3, 0), (.1, 1.6), (1.4, -.4)))]
            else: _mobil((x + a.uniform(-.2, .2), y, 0), W[(3 * i + j) % 8], a.uniform(-.02, .02), 1.5)
    for s in (-1, 1):
        for j in range(12):
            y = 6 + 10.5 * j; t = a.uniform(9, 24); u = min(1, y / 110); kubus((6.5, 8.6, t), (s * 14.6, y + 4, t / 2), mat(f'gedung {s}{j}', campur(('#a88f7c', '#8f9bb0', '#b5a58e', '#7e8ba3')[j % 4], '#d5d3cc', u), .9), .05)
            [kubus((.06, 7.6, .7), (s * 11.32, y + 4, z), mat(f'jendela {s}{j}', campur('#55657f', '#d0d1cd', u), .3), 0) for z in [2.4 + 2.2 * k for k in range(int((t - 3) / 2.2))]]
        for j in range(8): pohon(s * 9.4, 5 + 9 * j, 0, .8, campur('#5f9a4a', '#c3c9bb', min(1, j / 9)))
    k = asap_bahan('asap knalpot', '#e4e1da', .16, 2.2)
    for _ in range(46): bola(a.uniform(.7, 1.5), (a.uniform(-6.5, 6.5), a.uniform(9, 62), a.uniform(.5, 2.0)), k, (1.4, 1, .7), seg=24, goyang=.3).visible_shadow = False
    langit([(-1, '#9a978f'), (0, '#e2ddd0'), (.25, '#cfd3d4'), (1, '#a9bccb')], .95); matahari((-.5, .6, -1), 2.0, '#ffe9c9', 6); kamera((.6, -5.4, 6.4), (0, 15, 1.4), 34); return dict(terang=.05)
