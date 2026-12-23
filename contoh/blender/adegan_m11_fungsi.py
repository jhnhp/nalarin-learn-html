"""Matematika Kelas 11 bab 2, Komposisi Fungsi dan Fungsi Invers. Semuanya ilustrasi: pembuka pelajaran, cerita, dan mesin untuk alat."""
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import mobil, cakram, kapsul, profil, ban
from adegan_kuadrat import _siang, _meja_studio, _pensil
from adegan_m10_pangkat import _angka, _studio
from adegan_kesebangunan import lempeng, lingkar

BIRU, JINGGA, HIJAU, UNGU, MERAH = '#2f62d9', '#f0a02e', '#37a06b', '#6a4fd0', '#d9493a'
def _cat(w, kasar=.35): return mat('cat ' + w + str(kasar), w, kasar, lapis=.55)
def _logam(w='#c9ced8', kasar=.28): return mat('logam ' + w, w, kasar, logam=1)
def _ban(x0, x1, y=0, z=1.0, d=1.7):
    """Ban berjalan dari x0 ke x1; permukaannya di z."""
    k, r = mat('karet', '#343946', .8, benjol=.15, frek=30), _logam(); kubus((x1 - x0, d, .16), ((x0 + x1) / 2, y, z - .08), k, .06)
    for q in (-1, 1): kubus((x1 - x0 + .1, .1, .3), ((x0 + x1) / 2, y + q * (d / 2 + .06), z - .1), _cat('#dfe4ee'), .03)
    n = int((x1 - x0) / .55)
    for i in range(n + 1): silinder(.09, .04, (x0 + (x1 - x0) * i / n, y - d / 2 - .11, z - .1), r, .01, (pi / 2, 0, 0), 20)
    for x in (x0 + .5, x1 - .5): [kubus((.16, .16, z - .15), (x, y + q * (d / 2 - .1), (z - .15) / 2), r, .02) for q in (-1, 1)]
def _kaki(x, l=2.5, y=0, z=1.0, d=2.5): return [kubus((.22, .22, z - .2), (x + p * (l / 2 - .18), y + q * (d / 2 - .15), (z - .2) / 2), _logam('#8d95a6', .4), .03) for p in (-1, 1) for q in (-1, 1)]
def _mesin(x, w, y=0, z=1.0, l=2.5, t=2.5, d=2.5):
    """Mesin di atas ban, berkaki empat, dengan lubang masuk dan keluar di sisi kiri dan kanannya."""
    _kaki(x, l, y, z, d); c, g = _cat(w), mat('gelap', '#161b2b', .7); kubus((l, d, t - 1.35), (x, y, z + 1.35 + (t - 1.35) / 2), c, .16, seg=5)
    for q in (-1, 1): kubus((l, .3, 1.7), (x, y + q * (d / 2 - .15), z + .6), c, .06)
    kubus((l - .3, d - .6, 1.3), (x, y, z + .68), g, 0)
    p = _cat(campur(w, '#ffffff', .75)); kubus((l * .62, .08, .72), (x, y - d / 2 - .02, z + t - .62), p, .05)
    for i, k in enumerate(('#ff6b5e', '#ffd04d', '#58d68d')): bola(.09, (x - .45 + .45 * i, y - d / 2 - .08, z + t - .62), mat('lampu ' + k, k, .2, pijar=.6), seg=20)
    silinder(.28, .5, (x + .5, y + .3, z + t - .05), _logam(), .05); kubus((l + .16, d + .12, .14), (x, y, z + 1.38), _logam(), .04)
def _kado(pos, s=1.05, w='#f4d6a0', pita='#d9493a', putar=0, t=None):
    t = t or s
    with Kumpul() as g:
        kubus((s, s, t), (0, 0, t / 2), mat('kardus ' + w, w, .75), .04); m = mat('pita ' + pita, pita, .4, lapis=.4); kubus((s * 1.012, s * .17, t * 1.012), (0, 0, t / 2), m, .01); kubus((s * .17, s * 1.012, t * 1.012), (0, 0, t / 2), m, .01)
        for q in (-1, 1): bola(.24 * s, (q * .2 * s, 0, t + .12 * s), m, (1, .42, .62), 28, (0, -.35 * q, 0))
        bola(.09 * s, (0, 0, t + .08 * s), m, seg=20)
    return induk(g.isi, pos, (0, 0, putar))
def _ruang(w='#dfe6f2', dalam=6): layar(w, dalam=dalam); langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .6); lampu((-7, -7, 11), 1500, 4, '#fff0d8', (0, 0, 1)); lampu((9, -5, 7), 380, 5, '#dbe8ff', (0, 0, 1))

# ---------- 1. kalkulator yang menolak ----------
def m11f_kalkulator():
    """Kalkulator meja menampilkan Error setelah diminta menghitung akar bilangan negatif; catatannya di samping."""
    with Kumpul() as g:
        kubus((3.4, 5.0, .4), (0, 0, .2), _cat('#39435a', .45), .2, seg=5); kubus((2.9, 1.15, .05), (0, 1.62, .41), mat('layar', '#c6d8c3', .25, lapis=.8), .03); _angka('Error', .72, (.05, 1.6, .445), '#26332b')
        T = ('C', '(', ')', ':', '7', '8', '9', 'x', '4', '5', '6', '-', '1', '2', '3', '+', '0', ',', '=', '=')
        for j in range(5):
            for i in range(4):
                if (i, j) == (3, 4): continue
                x, y, l, w = -1.08 + .72 * i, .62 - .66 * j, .58, '#e07a2a' if i == 3 or j == 4 and i == 2 else '#9fb0c9' if j == 0 else '#f1efe8'
                if j == 4 and i == 2: x, l = .72, 1.3
                kubus((l, .5, .2), (x, y, .45), mat('tuts ' + w, w, .5), .07); _angka(T[4 * j + i], .32, (x, y, .556), '#ffffff' if w == '#e07a2a' else '#26304a')
    induk(g.isi, (1.9, .2, 0), (0, 0, -.13))
    with Kumpul() as h:
        kubus((3.5, 4.4, .05), (0, 0, .03), mat('kertas', '#fffdf5', .9), .01); [kubus((3.1, .015, .003), (0, 1.5 - .5 * i, .057), mat('garis', '#bcd0ea', .9), 0) for i in range(8)]
        _angka('1 : 0', .72, (-.1, 1.05, .062), '#24407c'); t = mat('tinta', '#24407c', .8)
        pipa([(-.95, -.55, .065), (-.8, -.45, .065), (-.62, -.95, .065), (-.38, .02, .065), (.85, .02, .065)], .03, t, jenis='POLY'); _angka('-4', .72, (.25, -.5, .062), '#24407c')
    induk(h.isi, (-2.6, .1, 0), (0, 0, .11)); _pensil((-4.9, -2.3, .12), (-3.0, -1.75, .12)); _meja_studio(); kamera((-.2, -8.6, 8.2), (-.15, .1, 0), 42, 7, (0, 0, .2)); return dict(terang=.1)

# ---------- 2. usaha sablon ----------
def _kaus(x, y, z, w, s=1, putar=0, gambar=None, rebah=True):
    P = [(-.62, -1), (.62, -1), (.6, .35), (1.02, .02), (1.3, .42), (.72, .98), (.3, 1.05), (.14, .92), (-.14, .92), (-.3, 1.05), (-.72, .98), (-1.3, .42), (-1.02, .02), (-.6, .35)]
    with Kumpul() as g:
        lempeng(P, .09, mat('kain ' + w, w, .9, benjol=.2, frek=60, jarak=.004), tumpul=.03)
        if gambar == 'bintang': lempeng([((.36 if i % 2 == 0 else .16) * cos(pi / 2 + pi * i / 5), .1 + (.36 if i % 2 == 0 else .16) * sin(pi / 2 + pi * i / 5)) for i in range(10)], .02, mat('sablon', '#ffcf3f', .6), (0, 0, .05), tumpul=.004)
        if gambar == 'bulat': [lempeng(lingkar(0, .1, r), .02, mat('sablon' + c, c, .6), (0, 0, .045 + .008 * i), tumpul=.004) for i, (r, c) in enumerate(((.36, '#ffffff'), (.25, MERAH), (.13, '#ffffff')))]
    return induk(g.isi, (x, y, z), (0, 0, putar) if rebah else (pi / 2, 0, 0), s)
def m11f_sablon():
    """Meja sablon: kaus yang baru dicetak, bingkai sablon, botol tinta, dan kaus yang dijemur di belakang."""
    for x, w, k in ((-5.6, '#f4f4f0', 'bulat'), (-2.0, BIRU, 'bintang'), (1.6, '#f4f4f0', 'bulat'), (5.2, HIJAU, 'bintang')):
        _kaus(x, 3.4, 3.4, w, 1.25, gambar=k, rebah=False); [kubus((.1, .16, .4), (x + q * .62, 3.4, 4.72), kayu('jepit', '#d9b07a', '#b98b52', arah='Z'), .02) for q in (-1, 1)]
    antara((-14, 3.4, 4.8), (14, 3.4, 4.8), .035, mat('tali', '#e8e2d4', .8)); _kaus(-2.9, -.2, .06, BIRU, 1.35, .06, 'bintang'); r = kayu('bingkai', '#d9ab6d', '#b5834a')
    with Kumpul() as g:
        for q in (-1, 1): kubus((3.4, .26, .22), (0, q * 1.5, .3), r, .03); kubus((.26, 2.8, .22), (q * 1.57, 0, .3), r, .03)
        kubus((2.95, 2.8, .02), (0, 0, .24), mat('kasa', '#f3e7b8', .8), 0); kubus((1.9, .16, .5), (.1, .7, .55), _cat(MERAH), .04, (.35, 0, 0)); kubus((1.9, .06, .24), (.1, .58, .3), mat('karet', '#2c303a', .6), .01, (.35, 0, 0)); kubus((1.8, .5, .02), (.1, .25, .262), mat('tinta kuning', '#ffcf3f', .3, lapis=.6), .008)
    induk(g.isi, (1.7, -.1, 0), (0, 0, -.08))
    for x, y, w in ((4.7, .9, '#ffcf3f'), (5.6, .5, MERAH), (5.0, -.3, BIRU)): silinder(.36, .8, (x, y, 0), _cat(w), .06); silinder(.38, .16, (x, y, .8), mat('tutup', '#f4f4f0', .5), .03)
    for i in range(6): kubus((2.1, 1.5, .15), (-6.1 + random.uniform(-.05, .05), .2, .08 + .15 * i), mat('lipat ' + str(i % 3), ('#f4f4f0', BIRU, HIJAU)[i % 3], .9), .06)
    _meja_studio('#cfa273', '#a97b4b'); kubus((60, .4, 30), (0, 7, 6), mat('dinding', '#f1e3cd', .95), 0); kamera((-.3, -10.2, 6.2), (-.2, .7, 1.35), 38); return dict(terang=.05)

# ---------- 3. dua mesin berurutan ----------
def m11f_dua_mesin():
    """Kubus putih masuk mesin cat biru, lalu mesin bungkus; keluarnya kado."""
    _ban(-7.6, 7.6); _mesin(-2.6, BIRU); _mesin(2.6, JINGGA); p, b = mat('putih', '#f7f7f2', .5), _cat('#4f86f2')
    [kubus((.95, .95, .95), (x, 0, 1.48), p, .08, (0, 0, r)) for x, r in ((-6.6, .1), (-5.0, -.08))]; kubus((.95, .95, .95), (0, 0, 1.48), b, .08, (0, 0, .06)); [_kado((x, 0, 1), 1.1, putar=r) for x, r in ((4.95, .05), (6.6, -.1))]
    _ruang('#e4e9f4'); kamera((-1.2, -13.6, 5.6), (0, 0, 1.75), 42); return dict(terang=.1)

# ---------- 4. bola dan lubang ----------
def m11f_lubang():
    """Papan sortir berlubang: bola kecil lolos, bola besar tertahan."""
    m = kayu('papan', '#dcb27a', '#bd8a50')
    with Kumpul() as g:
        lempeng([(-5.2, -1.9), (5.2, -1.9), (5.2, 1.9), (-5.2, 1.9)], .3, m, (0, 0, 0), lubang=[lingkar(x, y, .62) for x in (-3.6, -1.2, 1.2, 3.6) for y in (-.85, .85)], tumpul=.05); [kubus((10.7, .22, .62), (0, q * 2.0, .12), kayu('tepi', '#c08a4e', '#99693a'), .05) for q in (-1, 1)]; [kubus((.22, 4.2, .62), (q * 5.25, 0, .12), kayu('tepi', '#c08a4e', '#99693a'), .05) for q in (-1, 1)]
    induk(g.isi, (0, 0, 2.5)); [antara((x, y, 0), (x, y, 2.4), .14, kayu('kaki', '#c08a4e', '#99693a', arah='Z')) for x in (-5, 5) for y in (-1.8, 1.8)]
    o = [mat(f'jeruk{i}', w, .5, benjol=.25, frek=26, jarak=.01) for i, w in enumerate(('#f59324', '#f2a83a', '#ee7f1c'))]; d = mat('pucuk', '#4f8a3c', .7)
    def jeruk(x, y, z, r): bola(r, (x, y, z), random.choice(o), (1, 1, .94)); bola(r * .12, (x, y, z + r * .93), d, (1, 1, .5), 12)
    for x, y, r in ((-4.25, .1, .84), (-2.35, .25, .9), (-.1, .1, .86), (2.3, .3, .92), (4.25, 0, .84)): jeruk(x, y, 2.65 + .94 * r, r)   # menyentuh papan di antara lubang
    jeruk(1.2, -.85, 2.6, .5); jeruk(-1.2, -.85, 1.75, .5); jeruk(3.6, -.85, 1.45, .5)   # sedang lolos
    kubus((10, 3.8, .1), (0, 0, .05), mat('kain', '#4d7fc4', .9), .03)
    random.seed(5)
    P = []
    while len(P) < 14:
        x, y = random.uniform(-4.3, 4.3), random.uniform(-1.35, 1.35)
        if all(math.hypot(x - a, y - b) > .97 for a, b in P): P.append((x, y)); jeruk(x, y, .1 + .94 * .47, .47)
    _meja_studio('#e8d3b4', '#cfb087'); kubus((60, .4, 30), (0, 8, 6), mat('dinding', '#cfe0ea', .95), 0); kamera((-2.4, -11.6, 7.0), (0, 0, 1.75), 40); return dict(terang=.05)

# ---------- 5. tiga tahap di pabrik roti ----------
def _roti(x, y, z, w='#c98338', s=1):
    m = mat('roti ' + w, w, .7, benjol=.15, frek=14, ragam=.25, gelap=campur(w, '#5a2c0a', .4)); bola(1, (x, y, z + .42 * s), m, (.78 * s, .5 * s, .42 * s), 40)
    if w != '#f3e2bf': [bola(1, (x + q * .3 * s, y, z + .74 * s), mat('belah', '#eac58a', .85), (.05 * s, .3 * s, .1 * s), 16, (0, 0, .5)) for q in (-1, 0, 1)]
def m11f_roti():
    """Adonan, oven, roti matang, mesin bungkus, dan roti terbungkus di satu ban berjalan."""
    _ban(-10.2, 10.2); _mesin(-4.4, HIJAU, l=2.1); _mesin(0, MERAH, l=2.3, t=2.8); _mesin(4.4, BIRU, l=2.1)
    for i in range(3): bola(.33, (-7.0 + .55 * i, .2 * (i % 2), 1.25), mat('tepung', '#fbf3df', .95), (1.1, 1, .7), 24, goyang=.15)
    _roti(-2.85, 0, 1, '#f3e2bf', .82); _roti(-1.65, 0, 1, '#f3e2bf', .78); _roti(1.65, 0, 1, s=.82); _roti(2.85, 0, 1, s=.82)
    x = 6.35; b = _cat('#fbf6ea', .5); kubus((1.75, 1.0, .95), (x, 0, 1.5), b, .2, seg=5); lempeng([(q * .68 + .21 * cos(a), w * .305 + .21 * sin(a)) for q, w, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for a in [a0 + pi / 2 * i / 8 for i in range(9)]], .46, _cat(MERAH), (x, 0, 1.5), tumpul=.008); _angka('ROTI', .4, (x, -.522, 1.5), '#ffffff', (pi / 2, 0, 0), tebal=.006); kubus((.5, .08, .3), (x, 0, 2.05), b, .03)
    _ruang('#f3e9da'); kamera((-.8, -17.6, 6.4), (.1, 0, 2.05), 42); return dict(terang=.1)

# ---------- 6. mesin yang tertutup kain ----------
def m11f_tertutup():
    """Satu mesin tertutup kain bertanda tanya, satu mesin terlihat; masukan dan keluarannya diketahui."""
    _ban(-8.6, 8.6); _mesin(2.5, JINGGA)
    def kain(u, v):
        a = 2 * pi * u; k = max(abs(cos(a)), abs(sin(a))) ** .82; r = min(1, v * 2.1); q = max(0, (v - .47) / .53); x, y = cos(a) / k * 1.45 * r, sin(a) / k * 1.45 * r; g = 1 + q * (.12 + .07 * sin(a * 14)); return (x * g, y * g, 3.62 - .06 * r - q * 2.75)
    lembar(kain, 220, 60, mat('kain ungu', '#6d53c9', .85, benjol=.1, frek=40, sss=.04), (-2.5, 0, 0), tebal=.03); _angka('?', 1.7, (-2.5, -1.78, 2.2), '#ffd75e', (pi / 2 - .06, 0, 0), tebal=.05)
    def nomor(x, t, w, r=.62):
        e, q = .27, math.atan2(-.6 - x, 15.1); bola(r, (x, -.05, 1 + r), _cat(w)); _angka(t, .72, (x + r * cos(e) * sin(q), -.05 - r * cos(e) * cos(q), 1 + r + r * sin(e)), '#ffffff', (pi / 2 - e, 0, q), tebal=.03)   # angkanya menghadap kamera
    nomor(-5.05, '2', BIRU); nomor(.15, '?', UNGU); nomor(4.95, '11', HIJAU); _kaki(-2.5)
    _ruang('#e9e6f5'); kamera((-.6, -15.2, 5.7), (0, 0, 2.05), 42); return dict(terang=.1)

# ---------- 7. penitipan helm ----------
def _helm(x, y, z, w):
    bubut([(1.0, 0)] + [(1.02 * cos(q), .5 + 1.0 * sin(q)) for q in [pi / 2 * i / 20 for i in range(-3, 20)]] + [(0, 1.5)], _cat(w, .2), (x, y, z)); bola(1, (x, y - .25, z + .6), mat('kaca helm', '#1d2430', .06, lapis=1), (.9, .86, .36), 40); kubus((2.0, .12, .12), (x, y - .95, z + .1), mat('karet', '#23262f', .7), .04)
def m11f_helm():
    """Rak penitipan helm. Setiap helm punya nomor, tetapi dua helm mendapat nomor yang sama, dan satu petak kosong."""
    k = kayu('rak', '#d3a468', '#a97a43'); W = (MERAH, BIRU, '#f4f4f0', '#ffcf3f', HIJAU, None); N = '125245'
    kubus((9.4, 2.4, .2), (0, 0, .1), k, .03); kubus((9.4, 2.4, .2), (0, 0, 3.0), k, .03); kubus((9.4, 2.4, .2), (0, 0, 5.9), k, .03); kubus((9.4, .1, 6), (0, 1.2, 3), mat('belakang', '#b98d55', .8), 0)
    for x in (-4.6, -1.55, 1.55, 4.6): kubus((.2, 2.34, 5.7), (x, 0, 3.0), k, .03)
    for i, w in enumerate(W):
        x, z = -3.07 + 3.07 * (i % 3), 3.1 if i < 3 else .2
        if w:
            _helm(x, .15, z + .12, w)
        kubus((.95, .06, .72), (x + .75 if w else x, -1.24, z + .42), mat('kartu', '#fffdf5', .7), .03); _angka(('1', '2', '3', '4', '2', '6')[i] if w else '5', .6, (x + .75 if w else x, -1.28, z + .4), MERAH if w and i in (1, 4) else '#26304a', (pi / 2, 0, 0), tebal=.006)
    kubus((60, 30, .2), (0, 0, -.1), mat('lantai', '#c9ccd4', .7), 0); kubus((60, .3, 30), (0, 2.4, 8), mat('dinding', '#dbe7dc', .95), 0); langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .65); lampu((-6, -9, 10), 1700, 4, '#fff0d8', (0, 0, 3)); lampu((8, -7, 6), 420, 5, '#dbe8ff', (0, 0, 3)); kamera((-1.6, -13.2, 4.4), (0, 0, 2.95), 40); return dict(terang=.08)

# ---------- 8. taksi ----------
def _gedung(x, y, l, t, w):
    kubus((l, 3, t), (x, y, t / 2), mat('gedung ' + w, w, .85), .05); c = mat('jendela', '#8fc1d8', .1, lapis=.7)
    for i in range(int(l / .8)):
        for j in range(int(t / 1.1) - 1): kubus((.42, .06, .6), (x - l / 2 + .6 + .8 * i, y - 1.52, 1.4 + 1.1 * j), c, .02)
def m11f_taksi():
    """Taksi kuning di jalan kota, dengan papan jarak di tepi jalan."""
    mobil(-.4, 0, '#f7bf1f', 1.35); kubus((.75, .4, .26), (-1.0, 0, 2.48), mat('lampu taksi', '#fffbe8', .3, pijar=.6), .06); _angka('TAKSI', .2, (-1.0, -.215, 2.48), '#26304a', (pi / 2, 0, 0))
    kubus((80, 5, .1), (0, -.2, -.05), mat('aspal', '#555b68', .95, benjol=.2, frek=20), 0); [kubus((1.6, .14, .02), (-13 + 3 * i, -1.75, .01), mat('marka', '#f4f4f0', .8), 0) for i in range(10)]; kubus((80, 2, .2), (0, 3.2, .02), mat('trotoar', '#cfc9bd', .9, benjol=.2, frek=10), .03); kubus((80, 8, .1), (0, -6.5, -.04), mat('rumput', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), 0)
    for x, l, t, w in ((-9.5, 4.4, 7.4, '#e9c9a4'), (-4.6, 4.6, 5.4, '#c9d8e6'), (.3, 4.2, 8.2, '#f0dcc0'), (5.2, 4.8, 6, '#d9a58c'), (10.2, 4.2, 9, '#cfd9c8')): _gedung(x, 7, l, t, w)
    for x in (-6.4, 2.6, 7.6): pohon(x, 3.3, .1, .95)
    silinder(.07, 2.6, (4.4, 2.6, 0), _logam(), .01); kubus((1.7, .1, 1.0), (4.4, 2.5, 2.8), _cat('#2c8a57'), .08); _angka('8 km', .5, (4.4, 2.44, 2.8), '#ffffff', (pi / 2, 0, 0))
    _siang((.45, .55, -.7)); kamera((-1.6, -10.6, 2.9), (.4, 0, 1.75), 38); return dict(terang=.1)

# ---------- 9. gunung dan pantulannya ----------
def m11f_danau():
    """Gunung bersalju dan pohon cemara yang terpantul di danau tenang."""
    def gunung(x0, y0, L, T, b):
        def f(u, v):
            x, y = (u - .5) * 2, (v - .5) * 2; r = min(1, (x * x + y * y) ** .5); n = noise.fractal(Vector((x * 2.2 + b, y * 2.2, b)), 1, 2, 5); return (x0 + x * L, y0 + y * L * .8, T * max(0, (1 - r) ** 1.15 + .13 * n * (1 - r) * 2.2) - .3)
        lembar(f, 170, 170, lapisan('lereng' + str(b), [(0, '#55784f'), (.3, '#6f8a62'), (.45, '#7b7f8c'), (.62, '#8f94a4'), (.7, '#f4f7fd'), (1, '#ffffff')], 0, T * .95, T * .06, .35))
    gunung(-1, 34, 15, 11, 3.1); gunung(-17, 40, 14, 7.5, 7.7); gunung(16, 41, 15, 8.5, 5.3)
    random.seed(9)
    for i in range(46): x = -22 + 44 * i / 45 + random.uniform(-.4, .4); cemara(x, 17.5 + random.uniform(0, 2.4), .1, random.uniform(1.5, 3.1))
    kubus((120, 40, .5), (0, 38, -.1), mat('tepi', '#6f9a58', .95, ragam=.5, gelap='#4f7a42', frek=1), .1); kubus((200, 120, .1), (0, -20, -.05), mat('danau', '#1c3c5c', .012, lapis=1, benjol=.012, frek=1.2), 0)
    langit([(-1, '#7da3c8'), (0, '#ffe0c4'), (.18, '#f9cfc4'), (.45, '#a9c8ee'), (1, '#5d93d8')], .95); matahari((.75, .45, -.45), 3.0, '#ffd9b0', 2); kamera((0, -14, 1.7), (0, 20, 1.15), 34); return dict(terang=.1)

# ---------- 10. kaus kaki lalu sepatu ----------
def _sepatu(x, y, putar, w=MERAH):
    with Kumpul() as g:
        s = mat('sol', '#f7f7f2', .6); c = mat('kanvas ' + w, w, .8, benjol=.15, frek=60, jarak=.004); t = mat('tali', '#ffffff', .8)
        from adegan_kesebangunan import lempeng
        P = [(1.5 * cos(a) * (1 if cos(a) > 0 else .95), (.55 + .1 * cos(a)) * sin(a)) for a in [2 * pi * i / 60 for i in range(60)]]; lempeng(P, .3, s, (0, 0, .15), tumpul=.06); lempeng([(a * 1.012, b * 1.03) for a, b in P], .06, mat('garis sol', BIRU, .5), (0, 0, .18), tumpul=.02)
        def badan(u, v):
            a = 2 * pi * u; x_, y_ = 1.42 * cos(a), (.52 + .1 * cos(a)) * sin(a); m = (x_ + 1.42) / 2.84; h = 1.32 if m < .38 else 1.32 - .9 * ((m - .38) / .62) ** .8; q = v; k = 1 - .30 * q ** 2.2; geser = -.55 * max(0, m - .42) * q ** 3; return (x_ * (1 - .16 * q ** 2 * (m > .5)) + geser - .02 * q, y_ * k, .28 + h * q)
        lembar(badan, 100, 24, c, tebal=.07); bola(1, (.98, 0, .3), mat('ujung', '#f7f7f2', .55), (.5, .52, .32), 32)
        for i in range(5): xx = .52 - .22 * i; zz = .92 + .125 * i; pipa([(xx, -.34, zz - .13), (xx + .02, -.1, zz + .06), (xx + .02, .1, zz + .06), (xx, .34, zz - .13)], .036, t)
        lembar(lambda u, v: (.62 - 1.12 * u, (v - .5) * .56, .80 + .82 * u - .1 * (2 * v - 1) ** 2), 16, 10, c, tebal=.05)
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def _kauskaki(x, y, putar, w='#f6f3ea', g_=BIRU):
    with Kumpul() as g:
        m = mat('rajut ' + w, w, .95, benjol=.35, frek=50, jarak=.006); d = mat('garis ' + g_, g_, .95, benjol=.35, frek=50, jarak=.006)
        T = [(1.55, 0, .16), (1.0, 0, .2), (.35, 0, .2), (-.15, .12, .2), (-.35, .6, .2), (-.38, 1.3, .2), (-.38, 1.9, .2)]; o = pipa(T, .42, m, sisi=10, ujung=lambda q: .86 if q < .1 else 1); o.scale = (1, 1, .42)
        for y_ in (1.35, 1.62): o = pipa([(-.38, y_, .2), (-.38, y_ + .13, .2)], .435, d, jenis='POLY', sisi=10); o.scale = (1, 1, .43)
        o = bola(.43, (1.5, 0, .085), d, (.75, .98, .42)); o = bola(.45, (-.2, .02, .09), d, (.9, .9, .44))
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def m11f_sepatu():
    """Sepasang sepatu dan sepasang kaus kaki di lantai kayu."""
    _sepatu(1.05, .8, -.35); _sepatu(1.45, -1.2, -.2); _kauskaki(-3.6, -1.5, .12); _kauskaki(-3.0, .7, .3)
    for j in range(12): kubus((40, 1.35, .2), (random.uniform(-3, 3), -6 + 1.4 * j, -.1), kayu(f'lantai{j % 3}', ('#d9ab72', '#cf9e64', '#e0b67f')[j % 3], ('#b98850', '#ab7a45', '#c4955c')[j % 3], .5, 'X', .45, .3), .02)
    kubus((9, 5.4, .06), (-.6, -.2, .0), mat('karpet', '#8fb8a8', .98, benjol=.6, frek=40, jarak=.02), .03); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 10), 1200, 3, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 0, 0)); kamera((-.6, -8.6, 6.0), (-.5, -.1, .3), 42, 7, (0, -.5, .4)); return dict(terang=.1)
def _enigma(x, y, putar=0, s=1):
    """Mesin sandi berputar: kotak kayu, papan tombol, papan lampu, dan tiga cakram. Bentuknya disederhanakan."""
    with Kumpul() as g:
        k = kayu('kotak', '#8a5a33', '#5c381d'); h = mat('panel', '#23262e', .5, lapis=.3); kubus((4.6, 5, .9), (0, 0, .45), k, .06); kubus((4.3, 4.7, .06), (0, 0, .92), h, .02); kubus((4.6, .22, 4), (0, 2.55, 2.7), k, .05, (-.2, 0, 0))
        for j, b in enumerate(('QWERTZUIO', 'ASDFGHJK', 'PYXCVBNML')):
            for i, a in enumerate(b):
                xx = (i - (len(b) - 1) / 2) * .45; silinder(.17, .2, (xx, -.85 - .5 * j, .95), _logam('#d9dce2'), .03, seg=32); silinder(.145, .02, (xx, -.85 - .5 * j, 1.15), mat('tombol', '#15171d', .4, lapis=.6), .005, seg=32); _angka(a, .19, (xx, -.85 - .5 * j, 1.174), '#f6f3ea')
                n = a == 'G'; silinder(.165, .03, (xx, .85 - .45 * j, .95), mat('lampu nyala', '#ffd45c', .4, pijar=2.2) if n else mat('lampu padam', '#4b4a42', .3, lapis=.6), .005, seg=32); _angka(a, .18, (xx, .85 - .45 * j, .984), '#3a2a08' if n else '#d8d3c0')
        for i in range(3): xx = -.7 + .7 * i; silinder(.55, .22, (xx - .11, 1.75, .95), _logam('#b9bec9'), .03, (0, pi / 2, 0)); silinder(.6, .08, (xx + .14, 1.75, .95), _logam('#7d828e'), .02, (0, pi / 2, 0)); kubus((.18, .24, .05), (xx, 1.42, 1.38), mat('jendela huruf', '#f6f3ea', .6), .01, (.6, 0, 0))
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def m11f_enigma():
    """Mesin sandi di meja kerja, di samping kertas berisi huruf acak."""
    _enigma(0, .2, .12); random.seed(12)
    with Kumpul() as g:
        kubus((3, 4, .03), (0, 0, .02), mat('kertas tua', '#f0e3c2', .9), .01)
        for i in range(8): _angka(' '.join(''.join(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ') for _ in range(4)) for _ in range(3)), .27, (0, 1.5 - .42 * i, .04), '#3a2f22')
    induk(g.isi, (-4.4, -.6, 0), (0, 0, .2)); _pensil((3.4, -2.2, .12), (5.3, -1.2, .12), MERAH); silinder(.5, .95, (4.7, 1.6, 0), _cat('#e9e4d8'), .06)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#a5713f', '#754a26', .5, 'X', .45, .3), .05); kubus((60, .4, 30), (0, 9, 6), mat('dinding tua', '#6c7d74', .95), 0); langit([(-1, '#4a4038'), (0, '#c9b28e'), (1, '#8f9ab0')], .4); lampu((-5, -4, 8), 900, 1.6, '#ffdca3', (0, 0, .5)); lampu((8, -5, 6), 260, 4, '#cfdcff', (0, 0, .5)); kamera((-1.0, -9.2, 7.2), (-.4, .1, .9), 42); return dict(terang=.1)
def m11f_cakram():
    """Tiga cakram berhuruf yang tersusun pada satu poros."""
    A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'; W = ('#c9ced8', '#e0c48a', '#b9c7d8')
    for j, x in enumerate((-2.5, 0, 2.5)):
        silinder(1.95, .55, (x - .28, 0, 2.2), mat(f'cincin{j}', '#f4eeda', .6), .03, (0, pi / 2, 0), 104); silinder(2.15, .28, (x + .3, 0, 2.2), _logam(W[j], .3), .04, (0, pi / 2, 0), 104); silinder(1.6, .3, (x - .6, 0, 2.2), mat('bakelit', '#23262e', .4, lapis=.5), .04, (0, pi / 2, 0), 104)
        for i in range(26): a = 2 * pi * (i + .5) / 26; antara((x - .72, 1.25 * cos(a), 2.2 + 1.25 * sin(a)), (x - .58, 1.25 * cos(a), 2.2 + 1.25 * sin(a)), .07, _logam('#d9a83c'), seg=16)
        for i, h in enumerate(A): a = pi - 2 * pi * (i + 5 * j) / 26 - .25; _angka(h, .34, (x, 1.965 * cos(a), 2.2 + 1.965 * sin(a)), '#26304a', (a + pi / 2 - pi if False else a - pi / 2, 0, 0), tebal=.004)
    antara((-4.6, 0, 2.2), (4.6, 0, 2.2), .22, _logam('#8d929e')); [kubus((.3, .9, 2.4), (q * 4.2, 0, 1.1), kayu('penyangga', '#8a5a33', '#5c381d', arah='Z'), .06) for q in (-1, 1)]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#a5713f', '#754a26', .5, 'X', .45, .3), .05); kubus((60, .4, 30), (0, 9, 6), mat('dinding tua', '#54655f', .95), 0); langit([(-1, '#4a4038'), (0, '#d9c29e'), (1, '#9faac0')], .5); lampu((-5, -6, 8), 1200, 2, '#ffdca3', (0, 0, 2)); lampu((8, -5, 6), 380, 4, '#cfdcff', (0, 0, 2)); kamera((-2.6, -11.4, 4.6), (0, 0, 2.05), 46); return dict(terang=.1)

# ---------- 11. mobil listrik yang sedang diisi ----------
def _pengisi(x, y, z=0, s=1, layar_='20%'):
    """Tiang pengisi daya dengan layar dan lambang petir."""
    from adegan_kesebangunan import lempeng
    with Kumpul() as g:
        kubus((1.3, .9, 3.3), (0, 0, 1.75), _cat('#f4f6fa'), .14, seg=5); kubus((1.5, 1.1, .16), (0, 0, .08), mat('beton', '#b9bcc4', .9), .03); kubus((1.32, .92, .5), (0, 0, 3.0), _cat(HIJAU), .12)
        kubus((.98, .06, .7), (0, -.45, 2.32), mat('layar', '#141b38', .25, lapis=.8), .05); _angka(layar_, .42, (0, -.49, 2.32), '#7df0a8', (pi / 2, 0, 0))
        P = [(.10, .42), (-.24, -.06), (-.03, -.06), (-.12, -.42), (.24, .1), (.03, .1)]; lempeng([(1.15 * a, 1.15 * b) for a, b in P], .05, mat('petir', '#ffcf3f', .4), (0, -.46, 1.35), (pi / 2, 0, 0), tumpul=.01)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def m11f_isi_daya():
    """Mobil listrik sedang diisi di stasiun pengisian; layarnya menunjukkan 20%."""
    mobil(-1.5, 0, '#3f7fe0', 1.45); _pengisi(3.3, .5, 0, 1.02); k = mat('kabel', '#22262f', .55)
    pipa([(2.72, .1, 1.9), (2.5, -.35, 1.75), (2.2, -.7, .55), (1.75, -.9, .35), (1.3, -1.05, .75), (1.02, -1.18, 1.2)], .07, k); antara((1.02, -1.18, 1.2), (.86, -1.1, 1.24), .14, k)
    kubus((80, 7.4, .1), (0, -.6, -.05), mat('aspal', '#6a707d', .95, benjol=.2, frek=20), 0); [kubus((.12, 4.6, .02), (x, .2, .01), mat('marka', '#f4f4f0', .8), 0) for x in (-6.2, 2.35, 6.9)]
    kubus((80, 1.2, .22), (0, 3.5, .05), mat('trotoar', '#cfc9bd', .9, benjol=.2, frek=10), .03); kubus((80, 30, .1), (0, 18, .02), mat('rumput', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), 0); kubus((80, 8, .1), (0, -8.2, -.03), mat('rumput', '#86b562', .95), 0)
    d = mat('pagar daun', '#4f8a49', .9, benjol=1, frek=6, jarak=.15, ragam=.6, frek2=1.6)
    for i in range(18): bola(.95, (-12.5 + 1.45 * i, 4.9 + random.uniform(-.1, .1), .75), d, (1, .8, 1), 40, goyang=.15, frek=2.4)
    for x, y, u in ((-8.2, 8, 1.6), (-3.4, 9, 1.9), (6.2, 8.4, 1.7), (10.6, 9.5, 2)): pohon(x, y, 0, u)
    for x, l, t, w in ((-12, 5, 8, '#e9c9a4'), (1.2, 5, 6.6, '#d6dfe9'), (14.5, 5.4, 9, '#f0dcc0')): _gedung(x, 17, l, t, w)
    _siang((.45, .55, -.7)); kamera((-.6, -11.4, 3.5), (.35, .2, 1.65), 38); return dict(terang=.1)

# ---------- 11b. bus wisata ----------
def _bus(x, y=0, s=1, w='#f6f5ef', garis=JINGGA):
    """Bus kecil menghadap kiri; pintunya di sisi yang terlihat."""
    c, k, g_ = _cat(w, .25), mat('kaca bus', '#1f2c3f', .06, lapis=1), _cat(garis, .3)
    with Kumpul() as g:
        profil([(4.7, .5), (4.72, 3.0), (4.45, 3.32), (-4.1, 3.36), (-4.55, 2.9), (-4.78, 1.5), (-4.75, .5)], 2.3, c, 0, .14)
        kubus((9.42, 2.33, .3), (-.02, 0, .82), g_, .05); kubus((9.42, 2.33, .1), (-.02, 0, 1.12), _cat(BIRU, .3), .03)
        for i in range(6): kubus((1.12, .05, 1.0), (4.0 - 1.22 * i, -1.15, 2.35), k, .02)
        kubus((1.0, .05, 2.2), (-3.72, -1.155, 1.72), mat('bingkai pintu', '#c9ced8', .4), .02); [kubus((.44, .06, 1.95), (-3.72 + q * .23, -1.165, 1.74), k, .02) for q in (-1, 1)]
        kubus((.07, 1.95, 1.25), (-4.69, 0, 2.18), k, .02, (0, -.17, 0)); [kubus((.08, .42, .26), (-4.76, q * .75, .95), mat('lampu', '#fff3c8', .1, pijar=.7), .03) for q in (-1, 1)]
        antara((-4.4, -1.15, 2.9), (-4.95, -1.5, 2.75), .035, k); kubus((.1, .3, .5), (-4.97, -1.5, 2.5), mat('spion', '#23262f', .5), .04)
        for a in (-2.55, 2.7): cakram(a, -1.02, .58, .68, .2, mat('sepatbor', '#2b2e37', .7), .02); ban(a, -1.1, .55, .55, .26); ban(a, 1.0, .55, .55, .26)
        kubus((3.4, 1.7, .3), (1.2, 0, 3.45), _cat('#dfe4ee'), .08)
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def m11f_bus():
    """Rombongan siswa dengan ransel antre di pintu bus wisata."""
    from adegan_gerak import orang, DIAM
    _bus(.9, 1.0, 1.15)
    for i, (x, y, b, c, a, q) in enumerate(((-4.1, -1.2, MERAH, '#33415c', 1, False), (-2.6, -1.5, '#ffcf3f', '#2f3a52', -1, True), (-1.2, -1.3, HIJAU, '#33415c', -1, False), (.25, -1.6, '#8a5fd6', '#3a3f4c', -1, True), (1.6, -1.35, BIRU, '#2f3a52', -1, False))):
        with Kumpul() as g:
            orang(DIAM, b, c, a, rambut=('#2a1d18', '#1d1512', '#3a271d')[i % 3], kuncir=q); r = _cat((JINGGA, BIRU, MERAH, '#2c8a57', '#e8a33c')[i], .6); kubus((.55, .95, 1.35), (-.62 * a, 0, 1.25), r, .2, seg=5); kubus((.2, .7, .6), (-.95 * a, 0, .98), r, .09)
        induk(g.isi, (x, y, 1.0), (0, 0, 0), .42)
    kubus((80, 6.4, .1), (0, 2.4, -.05), mat('aspal', '#555b68', .95, benjol=.2, frek=20), 0); kubus((80, 2.4, .16), (0, -1.55, .0), mat('trotoar', '#cfc9bd', .9, benjol=.2, frek=10), .03); kubus((80, 12, .1), (0, -8.7, -.03), mat('rumput', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), 0); kubus((160, 80, .1), (0, 45.6, -.03), mat('rumput', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), 0)
    for x, y, u in ((-11, 8, 1.7), (-7.4, 9.5, 2.0), (8.6, 8.4, 1.8), (12, 10, 2.1), (-15, 11, 2.2)): pohon(x, y, 0, u)
    for x, y, r, h in ((-14, 46, 22, 9), (12, 52, 26, 11), (36, 48, 20, 8)): bola(1, (x, y, -1), mat('bukit', '#7fb08a', .95, ragam=.3, frek=1), (r, 9, h), 48, goyang=.06)
    _siang((.45, .55, -.7)); kamera((-2.0, -12.6, 3.9), (-.35, .2, 1.85), 38); return dict(terang=.1)

# ---------- mesin untuk alat: 116 x 96 satuan per mesin ----------
def m11f_lembar_mesin():
    """Lembar 348 x 96: mesin biru, jingga, dan ungu, masing-masing 116 x 96. Layarnya (18-98, 22-58), lubangnya di y = 74."""
    for i, w in enumerate((BIRU, JINGGA, UNGU)):
        x = -11.6 + 11.6 * i; c, k = _cat(w), _logam('#d3d8e2', .3); kubus((9.6, 3, 8.2), (x, 1.5, .2), c, .8, seg=6); kubus((8.4, .4, 4.0), (x, -.1, .8), k, .4); kubus((8.0, .4, 3.6), (x, -.25, .8), mat('layar', '#141b38', .3, lapis=.5), .3)
        for q in (-1, 1): silinder(1.05, 1.0, (x + q * 5.15 - .5, 1.5, -2.6), k, .12, (0, pi / 2, 0)); silinder(.5, .5, (x + q * 3.2, 1.5, -4.4), mat('kaki', '#2b3040', .6), .1)
        for j, l in enumerate(('#ff6b5e', '#ffd04d', '#58d68d')): bola(.3, (x - 1.2 + 1.2 * j, 0, 3.5), mat('lampu ' + l, l, .2, pijar=.7), seg=24)
    _siang(); kamera_datar(34.8, 5); return dict(tembus=True)

# ---------- benda kecil untuk alat: 1 satuan Blender = 10 satuan SVG ----------
def _datar(lebar, miring=6, pusat=(0, 0, 0)): _siang(); kamera_datar(lebar, miring, pusat); return dict(tembus=True)
def m11f_lembar_helm():
    """Lembar 256 x 52: helm merah, biru, kuning, dan hijau, masing-masing 64 x 52."""
    for i, w in enumerate((MERAH, BIRU, '#ffcf3f', HIJAU)):
        with Kumpul() as g: _helm(0, 0, 0, w)
        induk(g.isi, (-9.6 + 6.4 * i, 0, -2.1), (0, 0, 0), 2.7)
    return _datar(25.6)
def m11f_lembar_mobil():
    """Lembar 180 x 64: mobil listrik (0-122) dan tiang pengisi daya (136-172). Rodanya menyentuh y = 60."""
    mobil(-2.9, 0, '#3f7fe0', 3.05); _pengisi(6.4, 0, 0, 1.62, '')
    return _datar(18, 4, (0, 0, 2.8))
def m11f_satu_kaus():
    """Satu kaus bersablon bintang, 40 x 34."""
    _kaus(0, 0, 0, BIRU, 1.45, gambar='bintang', rebah=False); return _datar(4, 0)
def m11f_denah_bus():
    """Denah bus dari atas, 360 x 96, menghadap kiri. Empat puluh kursi: x = 66 + 28 i, y = 19, 37, 61, 79."""
    c, k, m = _cat('#e9ecf2', .4), mat('lantai bus', '#aab2c0', .8), mat('kursi', '#55647f', .8, benjol=.1, frek=30)
    kubus((35.4, 9.2, .4), (0, 0, 0), k, .1)
    for q in (-1, 1): kubus((34.6, .45, 2.2), (.3, q * 4.45, 1.0), c, .2)
    kubus((.45, 8.6, 2.2), (17.45, 0, 1.0), c, .2); kubus((.45, 7.6, 2.2), (-17.4, 0, 1.0), mat('kaca depan', '#1f2c3f', .1, lapis=1), .2)
    def kursi(x, y): kubus((1.9, 1.5, .7), (x, y, .6), m, .2); kubus((.5, 1.5, 1.7), (x + .95, y, 1.1), mat('sandaran', '#414e67', .8), .2)
    for i in range(10): [kursi((66 + 28 * i) / 10 - 18, y) for y in (2.9, 1.1, -1.3, -3.1)]
    kursi(-14.6, 2.3); pipa([(-16.0 + .75 * cos(2 * pi * i / 24), 2.3 + .75 * sin(2 * pi * i / 24), 1.6) for i in range(24)], .11, mat('kemudi', '#20242e', .5), siklik=True)
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .8); matahari((.4, .35, -.85), 2.4, '#fff0da', 6); kamera_datar(36, 89.9); return dict(tembus=True)
def m11f_pengeras():
    """Lembar 88 x 52: pengeras suara biru dan jingga, masing-masing 44 x 52, menghadap kanan."""
    for x, w in ((-2.2, BIRU), (2.2, JINGGA)):
        with Kumpul() as g:
            kubus((3.0, 2.2, 4.6), (0, 0, 0), _cat(w), .22, seg=5); h, a = mat('corong', '#22262f', .6), _logam()
            for z, r in ((-.75, 1.12), (1.35, .58)): silinder(r, .16, (0, -1.05, z), a, .05, (pi / 2, 0, 0)); silinder(r * .86, .14, (0, -1.12, z), h, .04, (pi / 2, 0, 0)); bola(r * .42, (0, -1.16, z), mat('tengah', '#4a5060', .4, lapis=.5), (1, .5, 1), 32)
        induk(g.isi, (x, 0, 0), (0, 0, .75))
    return _datar(8.8, 8)
