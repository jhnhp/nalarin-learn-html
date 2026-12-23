"""Matematika Kelas 10 bab 7, Peluang. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih
from adegan_fisika import pohon, cemara
from adegan_gerak import _selesai, cincin, mobil
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio

TITIK = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1)]}
def dadu(pos, atas=1, putar=0, u=1, w='#d9372d', t='#fffdf7', goyang=(0, 0), semua=True):
    """Dadu berusuk u dengan mata `atas` di sisi atasnya; sisi berhadapan berjumlah 7."""
    with Kumpul() as g:
        kubus((1, 1, 1), (0, 0, 0), mat('dadu' + w, w, .25, lapis=.8), .12, seg=6); m = mat('mata' + t, t, .4)
        for n, R in ((1, Matrix.Identity(3)), (6, Matrix.Rotation(pi, 3, 'X')), (2, Matrix.Rotation(pi / 2, 3, 'X')), (5, Matrix.Rotation(-pi / 2, 3, 'X')), (3, Matrix.Rotation(pi / 2, 3, 'Y')), (4, Matrix.Rotation(-pi / 2, 3, 'Y'))):
            for x, y in TITIK[n] if semua or n == atas else (): o = silinder(.095, .02, (0, 0, 0), m, .004, seg=24); o.location = R @ Vector((x * .25, y * .25, .487)); o.rotation_euler = R.to_euler()
    A = {1: (0, 0, 0), 6: (pi, 0, 0), 2: (-pi / 2, 0, 0), 5: (pi / 2, 0, 0), 3: (0, -pi / 2, 0), 4: (0, pi / 2, 0)}[atas]; e = induk(g.isi); e.rotation_euler = (Matrix.Rotation(putar, 3, 'Z') @ Matrix.Rotation(goyang[0], 3, 'X') @ Matrix.Rotation(goyang[1], 3, 'Y') @ Euler(A).to_matrix()).to_euler(); e.location = pos; e.scale = (u,) * 3; return e
def _petak(n=8, u=1.35, y0=-3.5):
    """Papan permainan berpetak."""
    kubus((n * u + .7, n * u + .7, .24), (0, y0 + n * u / 2, -.12), kayu('bingkai papan', '#8a5a30', '#5d3a1c', .8, 'X', .4, .3), .08); W = ('#f3e3c3', '#e9b44c', '#7fb8a4', '#f3e3c3', '#e58b6b')
    for i in range(n):
        for j in range(n): w = W[(i * 2 + j * 3) % 5]; kubus((u - .06, u - .06, .06), ((i - n / 2 + .5) * u, y0 + (j + .5) * u, .02), mat('petak' + w, w, .7), .03)
def m10p_dadu():
    """Dadu merah dan putih di atas papan permainan, dengan dua bidak."""
    _petak(); dadu((-1.15, -.9, .58), 5, .45); dadu((1.2, -.4, .58), 2, -.35, w='#f7f4ec', t='#22252d')
    for x, y, w in ((-3.6, 1.6, '#2f62d9'), (3.3, 2.6, '#f0a02e'), (.4, 3.8, '#37a06b')): bubut([(0, 0), (.42, 0), (.44, .1), (.34, .2), (.18, .62), (.16, .8), (.26, .86), (.16, .9), (0, .9)], mat('bidak' + w, w, .3, lapis=.7), (x, y, .05)); bola(.24, (x, y, 1.12), mat('bidak' + w, w, .3, lapis=.7), seg=32)
    _meja_studio('#c9a26d', '#a27c4b'); kamera((-.7, -8.2, 5.4), (0, .15, .35), 44, 5.6, (0, -.6, .6)); return dict(terang=.1)
def _koin(pos, rot, sisi='angka', r=.8, t=.12):
    with Kumpul() as g:
        e, d = mat('perak', '#cfd4dc', .22, logam=1), mat('ukiran', '#8d95a5', .35, logam=1); silinder(r, t, (0, 0, -t / 2), e, .03, seg=96); bubut([(r * .86, 0), (r * .97, 0), (r * .97, .025), (r * .86, .025)], e, (0, 0, t / 2 - .01), seg=96)
        if sisi == 'angka': teks('500', r * .66, (0, -r * .02, t / 2 + .003), d, (0, 0, 0), .008)
        else:
            for i in range(6): a = pi / 3 * i; bola(r * .24, (r * .33 * cos(a), r * .33 * sin(a), t / 2), d, (1, .5, .08), 20, rot=(0, 0, a))
            bola(r * .14, (0, 0, t / 2), d, (1, 1, .2), 20)
    return induk(g.isi, pos, rot)
def m10p_koin():
    """Koin yang sedang berputar di udara dan beberapa koin di meja."""
    _koin((0, 0, 3.1), (1.05, .25, .35), 'gambar', 1.05); _koin((-1.55, .5, 1.95), (.5, -.9, .2), 'angka', .9); random.seed(6)
    for x, y, s in ((-3.6, -.8, 'angka'), (-2.0, -1.7, 'gambar'), (-.2, -.9, 'angka'), (1.7, -1.7, 'angka'), (3.3, -.5, 'gambar'), (2.2, 1.3, 'angka'), (-2.9, 1.6, 'gambar'), (4.6, 1.5, 'angka')): _koin((x, y, .06), (0, 0, random.uniform(-.6, .6)), s)
    _meja_studio('#7f9a92', '#5f7b74'); kamera((-.6, -10.4, 5.0), (0, 0, 1.75), 39, 5.6, (0, 0, 2.2)); return dict(terang=.12)
def m10p_roda():
    """Roda putar dengan delapan bagian, satu di antaranya zonk."""
    W = ('#d9372d', '#f0b429', '#2f8fe0', '#37a06b', '#f7f1e4', '#7a4fc4', '#f0762e', '#2f8f8a'); T = ('ZONK', '10', '25', '50', '15', '40', '20', '30'); z, r = 3.1, 2.35
    with Kumpul() as g:
        for i, (w, t) in enumerate(zip(W, T)):
            a = 2 * pi * i / 8; lempeng([(0, 0)] + [(r * cos(a - pi / 8 + pi / 4 * k / 10), r * sin(a - pi / 8 + pi / 4 * k / 10)) for k in range(11)], .16, mat('juring' + w, w, .4, lapis=.5), (0, 0, 0), tumpul=.01); teks(t, .42 if t != 'ZONK' else .4, (r * .66 * cos(a), r * .66 * sin(a), .09), mat('tulisan' + ('g' if w == '#f7f1e4' or w == '#f0b429' else 't'), '#2a2f3d' if w in ('#f7f1e4', '#f0b429') else '#fffdf7', .6), (0, 0, a), .004)
            b = a + pi / 8; bola(.09, (r * .97 * cos(b), r * .97 * sin(b), .12), mat('paku', '#e9d9a8', .2, logam=1), seg=20)
        bubut([(r, -.1), (r + .22, -.1), (r + .26, 0), (r + .22, .14), (r, .14)], mat('pelek', '#c79a4b', .25, logam=1)); bubut([(0, .08), (.34, .08), (.3, .22), (0, .28)], mat('poros', '#c79a4b', .22, logam=1))
    induk(g.isi, (0, 0, z), (pi / 2, .42, 0)); jala('penunjuk', [(-.22, -.32, z + r + .62), (.22, -.32, z + r + .62), (0, -.32, z + r - .06), (-.22, -.16, z + r + .62), (.22, -.16, z + r + .62), (0, -.16, z + r - .06)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], mat('penunjuk', '#2a2f3d', .4), halus=False)
    k = kayu('tiang roda', '#b97b45', '#83522b', 1, 'Z', .5, .2); [antara((s * 1.5, .5, 0), (s * .15, .3, z + .1), .13, k) for s in (1, -1)]; kubus((4.2, 1.2, .2), (0, .5, .1), k, .05)
    kubus((60, 40, .2), (0, 8, -.1), mat('lantai', '#e7d6b8', .8, benjol=.1, frek=10), 0); m = mat('tirai', '#2f6f8f', .85); lembar(lambda u, v: ((u - .5) * 40, 4.6 + .45 * sin(u * 110) + .18 * sin(u * 47), -1 + v * 14), 420, 4, m)
    for i in range(16): bola(.11, (-7.5 + i, 3.9, 5.7 + .55 * cos(i * .8)), mat('lampu hias', '#ffe9a8', .3, pijar=5), seg=16)
    langit([(-1, '#8a7a6a'), (0, '#ffe9d0'), (1, '#fff6e8')], .4); lampu((-5, -8, 8), 1500, 3, '#fff0d8', (0, 0, 2.8)); lampu((6, -7, 5), 300, 4, '#dbe8ff', (0, 0, 2.5)); kamera((-1.4, -12.2, 3.6), (0, 0, 2.95), 42); return dict(terang=.1)
def m10p_simpai():
    """Dua simpai yang bertumpuk di lantai: bola di kiri, benda merah di kanan, bola merah di tengah."""
    b, m = mat('simpai biru', '#2f62d9', .3, lapis=.8), mat('simpai merah', '#d9372d', .3, lapis=.8); [pipa([(x + 2.75 * cos(a), 2.75 * sin(a), .1) for a in [2 * pi * i / 80 for i in range(80)]], .1, w, True) for x, w in ((-1.55, b), (1.55, m))]
    M, B, H = '#d9372d', '#2f8fe0', '#37a06b'; warna_ = lambda w: mat('mainan' + w, w, .3, lapis=.6)
    for x, y, w in ((-3.2, .3, B), (-2.5, -1.2, H), (-2.4, 1.4, B), (-.1, .9, M), (.25, -.35, M), (-.25, -1.3, M)): bola(.42, (x, y, .42), warna_(w), seg=40)
    for x, y, r in ((2.6, .9, .3), (3.3, -.4, .8), (2.1, -1.2, 1.2), (1.95, .15, .1)): kubus((.72, .72, .72), (x, y, .36), warna_(M), .09, (0, 0, r))
    for x, y, r in ((-5.2, -1.9, .4), (5.3, -1.6, .2)): kubus((.7, .7, .7), (x, y, .35), warna_(H if x < 0 else '#f0b429'), .09, (0, 0, r))
    kubus((60, 40, .3), (0, 6, -.15), kayu('lantai kamar', '#d8b48a', '#b98d5c', .35, 'X', .45, .3), .02); _dalam(); lampu((-6, -6, 9), 1300, 3, '#fff0d8', (0, 0, 0)); lampu((7, -4, 6), 300, 5, '#dbe8ff', (0, 0, 0)); kamera((-.7, -10.2, 7.8), (0, -.05, .1), 38); return dict(terang=.1)
LAMBANG = (('♠', '#22252d'), ('♥', '#d9372d'), ('♦', '#d9372d'), ('♣', '#22252d')); SIMBOL = 'C:/Windows/Fonts/seguisym.ttf'
def _kartu_remi(pos, rot, n, j, u=(1.5, 2.1)):
    s, w = LAMBANG[j]
    with Kumpul() as g:
        lempeng([(sx * (u[0] / 2 - .12) + .12 * cos(a), sy * (u[1] / 2 - .12) + .12 * sin(a)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for a in [a0 + pi / 2 * i / 6 for i in range(7)]], .022, mat('kartu remi', '#fffdf8', .4, lapis=.4), tumpul=.004); m = mat('cat' + w, w, .5)
        teks(n, .46, (-u[0] * .34, u[1] * .35, .013), m, (0, 0, 0), .001); teks(s, .42, (-u[0] * .34, u[1] * .16, .013), m, (0, 0, 0), .001, huruf=SIMBOL); teks(s, .95, (.06, -.04, .013), m, (0, 0, 0), .001, huruf=SIMBOL); teks(n, .46, (u[0] * .34, -u[1] * .35, .013), m, (0, 0, pi), .001)
    return induk(g.isi, pos, rot)
def m10p_kartu():
    """Tujuh kartu remi yang dikembangkan, dan setumpuk kartu di sebelahnya."""
    for i, (n, j) in enumerate((('7', 3), ('K', 1), ('2', 0), ('Q', 2), ('9', 1), ('K', 0), ('A', 2))): a = .66 - .22 * i; _kartu_remi((-1.0 - 4.1 * sin(a), -4.4 + 4.1 * cos(a), .05 + .03 * i), (0, 0, a), n, j)
    p = mat('punggung', '#2f62d9', .4, lapis=.5); [kubus((1.5, 2.1, .022), (4.3 + random.gauss(0, .012), .5 + random.gauss(0, .012), .02 + .024 * i), mat('tepi kartu', '#fffdf8', .5), .003, (0, 0, -.16 + random.gauss(0, .006))) for i in range(26)]; kubus((1.5, 2.1, .024), (4.3, .5, .65), mat('tepi kartu', '#fffdf8', .5), .003, (0, 0, -.16)); kubus((1.32, 1.92, .012), (4.3, .5, .665), p, .003, (0, 0, -.16)); [kubus((.2, .2, .004), (4.3 + (x * cos(.16) + y * sin(.16)), .5 + (-x * sin(.16) + y * cos(.16)), .674), mat('corak', '#8fb0f2', .5), 0, (0, 0, pi / 4 - .16)) for x in (-.45, 0, .45) for y in (-.7, -.35, 0, .35, .7)]
    kubus((40, 30, .4), (0, 4, -.2), mat('kain', '#2c7a5b', .95, benjol=.25, frek=120, jarak=.004), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -5, 9), 1100, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.3, -9.0, 7.4), (.5, -.3, 0), 40); return dict(terang=.1)
def _lampu_jalan(x, y, nyala, s=1):
    k = mat('tiang lampu', '#3a4150', .4, logam=.5); antara((x, y, 0), (x, y, 4.1 * s), .09, k); kubus((.62, .5, 1.75), (x, y, 4.6 * s), mat('kotak lampu', '#22252d', .5), .1)
    for i, (n, w) in enumerate((('merah', '#ff1408'), ('kuning', '#ffb000'), ('hijau', '#00d048'))): bola(.21, (x, y - .24, 5.12 * s - .52 * i), mat('lampu ' + n + str(n == nyala), w if n == nyala else campur(w, '#22252d', .72), .3, pijar=1.7 if n == nyala else 0), (1, .45, 1), 24); kubus((.5, .3, .05), (x, y - .33, 5.36 * s - .52 * i), mat('kotak lampu', '#22252d', .5), .01)
def m10p_lampu():
    """Satu jalan dengan dua lampu lalu lintas; yang dekat hijau, yang jauh merah."""
    kubus((60, 200, .2), (0, 60, -.12), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); kubus((6.4, 200, .1), (0, 60, -.02), mat('aspal', '#535a68', .95, benjol=.1, frek=30), 0); [kubus((.16, 2, .02), (0, y, .04), mat('marka', '#f4f1e6', .8), 0) for y in range(-12, 120, 4)]
    for y in (-1.0, 12.4): kubus((60, 5.2, .1), (0, y + 4.2, -.01), mat('aspal', '#535a68', .95), 0); [kubus((.5, 1.5, .02), (x, y, .045), mat('marka', '#f4f1e6', .8), 0) for x in [-2.7 + .9 * i for i in range(7)]]
    _lampu_jalan(4.0, -.4, 'hijau'); _lampu_jalan(4.0, 13.0, 'merah', 1.12)
    with Kumpul() as g: kubus((1.7, 3.4, .7), (0, 0, .62), mat('mobil', '#2f62d9', .25, lapis=1), .2); kubus((1.5, 1.9, .62), (0, .1, 1.2), mat('kaca mobil', '#26334a', .08, lapis=1), .2); kubus((1.38, 1.5, .1), (0, .1, 1.5), mat('mobil', '#2f62d9', .25, lapis=1), .05); [silinder(.33, .26, (sx * .86 + (.13 if sx > 0 else .13) * (1 if sx > 0 else 1), sy, .33), mat('ban', '#22252d', .8), .05, (0, -pi / 2, 0)) for sx in (-1, 1) for sy in (-1.05, 1.05)]; [kubus((.34, .06, .16), (sx * .55, -1.7, .72), mat('lampu belakang', '#ff4a3a', .3, pijar=1.5), .02) for sx in (-1, 1)]
    induk(g.isi, (1.6, -5.2, 0)); [pohon(x, y, 0, s) for x, y, s in ((-7, 10, 1.8), (-9, 1, 1.7), (9.8, 10.2, 1.8), (-8, 25, 2), (10, 27, 2.1), (-10, 42, 2.4), (11, 44, 2.4))]
    for x, y, l, t, w in ((-15, 34, 7, 8, '#e8d2b0'), (16, 36, 7, 11, '#c9d5e0'), (-18, 52, 8, 13, '#d9b9a0')):
        kubus((l, 6, t), (x, y, t / 2), mat('gedung' + w, w, .8), .1); [kubus((.9, .1, 1.1), (x - l / 2 + 1.2 + 1.55 * i, y - 3.02, 1.6 + 2 * j), mat('jendela', '#7fa6c9', .2, lapis=.8), .02) for i in range(int(l / 1.55)) for j in range(int(t / 2) - 0) if 1.6 + 2 * j < t - .8]
    _siang((.5, .5, -.75), 3.2); kamera((-1.7, -17.6, 4.6), (.9, 6, 2.0), 40); return dict(terang=.1)
def _bola_stoples(n, r=.42, R=1.35):
    """Letak n bola yang menumpuk di stoples: lapisan 5, 4, 1, …"""
    P = []; z = r + .1
    for k, (m, q) in enumerate(((5, R - r - .06), (4, .72), (5, R - r - .06), (4, .72))):
        P += [(q * cos(2 * pi * i / m + .5 * k), q * sin(2 * pi * i / m + .5 * k), z) for i in range(m)]; z += r * 1.55
    return P[:n]
def m10p_stoples():
    """Stoples kaca berisi enam bola merah dan empat bola kuning."""
    M, K = mat('bola merah', '#d9372d', .25, lapis=.9), mat('bola kuning', '#f3b927', .25, lapis=.9); U = 'MKMMKMKMMK'; [bola(.42, p, M if c == 'M' else K, seg=48) for p, c in zip(_bola_stoples(10), U)]
    bubut([(0, 0), (1.5, 0), (1.6, .1), (1.62, 2.5), (1.45, 2.95), (1.3, 3.05), (1.34, 3.25), (1.26, 3.25), (1.22, 3.02), (1.38, 2.9), (1.54, 2.46), (1.52, .16), (1.4, .1), (0, .1)], kaca_jernih(), seg=128); kasa = mat('tutup stoples', '#c9a06a', .7, benjol=.3, frek=40); silinder(1.42, .42, (3.35, .35, .0), kasa, .08, seg=96); bola(.2, (3.35, .35, .56), kasa, (1, 1, .9), 32)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#d9b184', '#b98d5c', .5, 'X', .4, .25), .05); layar('#dfe7ea', 40, 9, 20, 3, -.2, mat('dinding', '#dbe6ea', .95)); langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .75); lampu((-6, -6, 8), 1100, 3, '#fff0d8', (0, 0, 1)); lampu((7, -4, 5), 350, 5, '#dbe8ff', (0, 0, 1)); kamera((.6, -9.3, 3.5), (.95, 0, 1.42), 44); return dict(terang=.12)
def m10p_empat():
    """Empat dadu yang baru dituang dari gelas kulit."""
    k = mat('kulit', '#8a4b2a', .65, benjol=.4, frek=40, ragam=.25); j = mat('jahitan', '#e8c99a', .7)
    with Kumpul() as g: wadah(1.1, 2.3, .12, k, bibir=.06); [pipa([(1.115 * cos(a), 1.115 * sin(a), z) for a in [2 * pi * i / 60 for i in range(60)]], .022, j, True) for z in (.2, 2.08)]
    induk(g.isi, (-3.1, 1.2, 1.12), (0, 1.42, -.45)); random.seed(4)
    for (x, y), n, a, w, t in (((.1, -.9), 3, .5, '#f7f4ec', '#22252d'), ((1.7, .4), 5, -.3, '#f7f4ec', '#22252d'), ((3.1, -.9), 2, 1.0, '#f7f4ec', '#22252d'), ((1.5, -2.2), 6, .15, '#d9372d', '#fffdf7')): dadu((x, y, .5), n, a, 1, w, t)
    kubus((40, 30, .4), (0, 4, -.2), mat('kain', '#24557a', .95, benjol=.25, frek=120, jarak=.004), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -5, 9), 1200, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.6, -9.4, 5.8), (.3, -.35, .45), 44); return dict(terang=.12)
def m10p_sarapan():
    """Sepiring sarapan dengan segelas susu dan jam weker."""
    bubut([(0, 0), (1.3, 0), (1.95, .22), (2.0, .3), (1.9, .28), (1.3, .1), (0, .1)], mat('piring', '#f7f8fb', .2, lapis=.8), (-.4, -.4, 0)); r = mat('roti', '#c98a45', .8, benjol=.4, frek=30), mat('isi roti', '#f0cd93', .85, benjol=.4, frek=40)
    for x, y, a, z in ((-1.05, .15, .35, .22), (-.75, .35, -.1, .42)): kubus((1.25, 1.15, .2), (x, y, z), r[0], .09, (0, 0, a)); kubus((1.08, .98, .04), (x, y, z + .1), r[1], .02, (0, 0, a))
    lembar(lambda u, v: ((.62 + .07 * sin(2 * pi * u * 5) + .05 * sin(2 * pi * u * 3)) * v * cos(2 * pi * u), (.62 + .07 * sin(2 * pi * u * 5)) * v * sin(2 * pi * u), .07 * (1 - v ** 4)), 80, 12, mat('putih telur', '#fffef8', .35, lapis=.5, sss=.2), (.35, -.85, .14)); bola(.27, (.35, -.85, .2), mat('kuning telur', '#f6a51f', .2, lapis=1, sss=.2), (1, 1, .55), 32)
    for i in range(3): bola(.17, (.75 + .32 * i, .25 - .1 * i, .28), mat('tomat', '#d9372d', .2, lapis=1), seg=28)
    wadah(.55, 1.5, .04, kaca_jernih(), (2.7, .9, 0)); silinder(.49, 1.1, (2.7, .9, .06), mat('susu', '#fffdf6', .4, sss=.3), .03); m = mat('weker', '#d9483b', .3, lapis=.8); x, z = -3.6, 1.2
    silinder(1.0, .55, (x, 1.6, z), m, .12, (pi / 2, 0, .12)); silinder(.84, .03, (x - .06, 1.04, z), mat('muka weker', '#fffdf5', .6), .005, (pi / 2, 0, .12)); [kubus((.05, .02, .14 if i % 3 else .2), (x - .06 + .68 * sin(pi / 6 * i), 1.0 + .0 * i, z + .68 * cos(pi / 6 * i)), mat('angka weker', '#2a2f3d', .6), 0, (0, pi / 6 * i, 0)) for i in range(12)]; [kubus((w, .02, l), (x - .06 + l / 2 * sin(a), .985, z + l / 2 * cos(a)), mat('jarum weker', '#2a2f3d', .5), 0, (0, a, 0)) for a, l, w in ((2 * pi * 6.5 / 12, .42, .08), (pi, .62, .05))]
    for s in (1, -1): bola(.36, (x + s * .58, 1.4, z + .98), mat('bel', '#e3b13d', .2, logam=1), (1, 1, .7), 28, rot=(0, s * .5, 0)); antara((x + s * .5, 1.4, .4), (x + s * .75, 1.3, 0), .08, mat('kaki weker', '#3a4150', .4, logam=.6))
    kubus((.75, .16, .03), (2.0, -1.5, .03), mat('garpu', '#cfd4dc', .2, logam=1), .02, (0, 0, 1.45)); _meja_studio('#dcb88a', '#bd9160'); kamera((-.2, -9.0, 5.4), (-.25, .2, .75), 44); return dict(terang=.12)
def m10p_tes():
    """Tiga alat tes cepat dan rak tabung di meja laboratorium."""
    p, g = mat('kaset', '#fbfcff', .35, lapis=.5), mat('jendela tes', '#e9edf5', .5)
    for x, y, a, n in ((-2.4, -1.0, .12, 2), (.1, -.7, -.06, 1), (2.6, -1.1, .1, 1)):
        with Kumpul() as k: kubus((1.15, 3.0, .24), (0, 0, .12), p, .1, seg=5); kubus((.42, 1.15, .03), (0, .35, .245), g, .02); bola(.24, (0, -.85, .24), g, (1, 1.25, .2), 28); [kubus((.36, .055, .01), (0, .35 + (.24 if i == 0 else -.12), .264), mat('garis tes', '#c22f4e', .5), 0) for i in range(n)]; teks('C', .17, (.36, .59, .245), mat('huruf', '#5d6678', .6), (0, 0, 0), .001); teks('T', .17, (.36, .23, .245), mat('huruf', '#5d6678', .6), (0, 0, 0), .001)
        induk(k.isi, (x, y, 0), (0, 0, a))
    r = mat('rak', '#2f8f8a', .5, lapis=.3); [kubus((5.2, 1.0, .12), (0, 2.6, z), r, .03) for z in (.12, 1.15)]; [kubus((.12, 1.0, 1.2), (x, 2.6, .62), r, .03) for x in (-2.55, 2.55)]
    for i in range(6): x = -2 + .8 * i; w = ('#d9574a', '#e9b44c', '#d9574a', '#7fb8e0', '#d9574a', '#e9b44c')[i]; wadah(.25, 2.0, .03, kaca_jernih(), (x, 2.6, .2), bulat=.2, seg=40); silinder(.205, .85, (x, 2.6, .27), mat('cairan' + w, w, .2, lapis=.6), .12, seg=40); silinder(.29, .3, (x, 2.6, 2.1), mat('tutup' + str(i % 2), ('#2f62d9', '#f0762e')[i % 2], .5), .05, seg=40)
    kubus((40, 30, .4), (0, 4, -.2), mat('meja lab', '#dfe6ee', .35, lapis=.4), .05); langit([(-1, '#c6d0de'), (0, '#f4f8ff'), (1, '#ffffff')], .6); lampu((-6, -5, 9), 1000, 3, '#ffffff', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((-.4, -9.8, 6.8), (.05, .75, .45), 38); return dict(terang=.1)

# ---------- benda untuk alat ----------
def m10p_mata():
    """Enam mata dadu merah dan enam putih dari atas, 192 x 64; masing-masing 32."""
    for j, (w, t) in enumerate((('#d9372d', '#fffdf7'), ('#f7f4ec', '#22252d'))): [dadu((-8 + 3.2 * i, 1.6 - 3.2 * j, 0), i + 1, 0, 2.7, w, t, semua=False) for i in range(6)]
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .5); matahari((.35, -.4, -1), 2.8, '#fff3e0', 9); kamera_datar(19.2, 90); return dict(tembus=True)
def m10p_dua_koin():
    """Koin sisi angka dan sisi gambar dari atas, 80 x 40."""
    _koin((-2, 0, 0), (0, 0, 0), 'angka', 1.8, .3); _koin((2, 0, 0), (0, 0, 0), 'gambar', 1.8, .3); langit([(-1, '#8d94a8'), (0, '#c9d0de'), (1, '#ffffff')], .8); matahari((.5, -.5, -1), 2.2, '#fff3e0', 9); kamera_datar(8, 90); return dict(tembus=True)
def m10p_stoples_kosong():
    """Stoples kosong dari depan, 130 x 150."""
    bubut([(0, 0), (5.4, 0), (5.8, .4), (5.85, 10.4), (5.2, 12.2), (4.7, 12.7), (4.85, 13.6), (4.5, 13.6), (4.3, 12.6), (4.9, 11.9), (5.55, 10.2), (5.5, .6), (5.1, .35), (0, .35)], kaca_jernih('stoples', '#6fa3bd', .5, .06, 1.6), (0, 0, -6.9), seg=128); langit([(-1, '#b9bfd0'), (0, '#ffffff'), (1, '#ffffff')], .9); matahari((.4, .7, -.5), 2, '#fff3e0', 9); kamera_datar(15, 0); return dict(tembus=True)
def m10p_dua_bola():
    """Bola merah dan kuning, 48 x 24."""
    for x, w in ((-1.2, '#d9372d'), (1.2, '#f3b927')): o = bola(1.12, (x, 0, 0), mat('bola' + w, w, .25, lapis=.9), seg=64); o.visible_glossy = o.visible_diffuse = o.visible_shadow = False
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, .7, -.6), 2.6, '#fff3e0', 9); kamera_datar(4.8, 0); return dict(tembus=True)
