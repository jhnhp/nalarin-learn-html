"""Fisika Kelas 11 bab 3, Dinamika Gerak Partikel, pelajaran 10-13: gerak melingkar, tikungan, gravitasi, orbit. Semuanya ilustrasi.
Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG."""
import kit
from kit import *
from kit_sma import pasang, lebur
from adegan_fisika import pohon, buku
from adegan_gerak import _selesai, _di, cakram, cincin, kapsul, profil, ban, orang, sepeda, mobil, DIAM
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang
from adegan_trigonometri import _anak, _semak
from adegan_m11_lingkaran import _bumi, _satelit

def _baja(): return mat('baja', '#7f8896', .28, logam=1)

# ---------- pelajaran 10: lontar martil dan ember yang diputar tegak ----------
MARTIL = dict(leher=(-.62, 1.88), tunduk=-.12, siku=((.55, 1.35), (.55, 1.35)), tangan=((1.32, .98), (1.32, .98)), lutut=((.62, -.88), (.18, -1.0)), kaki=((.52, -1.95), (-.28, -1.98)))
def _pagar_jaring(r, a0, a1, n, tinggi):
    """Jaring pengaman melengkung di sekeliling titik asal, dengan tiang."""
    p, j = mat('tiang jaring', '#5d6679', .4, logam=.6), mat('jaring', '#e8ecf3', .9, alfa=.75); T = [(r * cos(a0 + (a1 - a0) * i / n), r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
    for x, y in T: antara((x, y, 0), (x, y, tinggi + .1), .07, p)
    for (x0, y0), (x1, y1) in zip(T, T[1:]):
        [antara((x0, y0, .25 + .42 * k), (x1, y1, .25 + .42 * k), .013, j, tumpul=0) for k in range(int(tinggi / .42))]; [antara((x0 + (x1 - x0) * k / 7, y0 + (y1 - y0) * k / 7, 0), (x0 + (x1 - x0) * k / 7, y0 + (y1 - y0) * k / 7, tinggi), .013, j, tumpul=0) for k in range(1, 7)]
def f11din_lontar():
    """Atlet lontar martil berputar di dalam jaring pengaman; bolanya bergerak mengelilinginya."""
    _padang('#86bd62', '#699c49'); lempeng([(2.75 * cos(2 * pi * i / 64), 2.75 * sin(2 * pi * i / 64)) for i in range(64)], .1, mat('lantai lontar', '#cfc9be', .85, benjol=.2, frek=12), (0, 0, .02), tumpul=.02)
    pipa([(2.75 * cos(2 * pi * i / 64), 2.75 * sin(2 * pi * i / 64), .09) for i in range(64)], .07, mat('tepi lingkaran', '#f4f5f8', .4), siklik=True); _pagar_jaring(6.6, rad(38), rad(192), 9, 7.4)
    for a in (rad(-25), rad(10)): kubus((44, .18, .03), (24.8 * cos(a), 24.8 * sin(a), .02), mat('garis sektor', '#f4f5f8', .7), 0, (0, 0, a))
    with Kumpul() as g: orang(dict(MARTIL), baju='#d9343f', celana='#26324d', rambut='#1c1512', kulit='#b97b52', kuncir=True, dy=.26)
    induk(g.isi, (-.35, 0, 2.62), (0, 0, -.18), 1.12)
    h, b = (1.12, -.24, 3.72), (4.15, -.78, 3.05); antara(h, b, .03, _baja()); cincin(h[0] - .05, h[1], h[2], .17, .04, _baja()); bola(.36, b, mat('bola martil', '#39404f', .25, logam=.85, lapis=.5))
    r = math.hypot(b[0] + .35, b[1]); q0 = math.atan2(b[1], b[0] + .35); j = mat('jejak martil', '#ffffff', .5, pijar=.9, alfa=.55)
    pipa([(-.35 + r * cos(q0 - .16 - 1.5 * i / 30), r * sin(q0 - .16 - 1.5 * i / 30), b[2] - .5 * i / 30) for i in range(31)], .055, j, ujung=lambda q: 1 - .9 * q)
    [pohon(x, y, 0, s) for x, y, s in ((-15, 19, 2.6), (-9, 22, 2.3), (-3, 20, 2.7), (4, 23, 2.4), (10, 20, 2.7), (16, 22, 2.4), (21, 19, 2.6))]; _siang((-.45, .6, -.7), 3.2); kamera((1.4, -15.2, 4.2), (.9, 0, 3.25), 36); return dict(terang=.05)
def f11din_lapangan():
    """Lapangan lontar martil dari atas untuk alat lontar, 360 x 250: pusat lingkarannya di (112, 125), sektornya ke kanan."""
    x0, y0 = 112 / 10 - 18, 0; r = random.Random(4)
    for i in range(10): kubus((3.62, 26, .2), (-16.2 + 3.6 * i, 0, -.1), mat(f'rumput atas {i % 2}', ('#7db45a', '#73a952')[i % 2], .95, ragam=.25, gelap='#67994a', frek=2.4), 0)
    p = mat('garis lapangan', '#ffffff', .8)
    for s in (-1, 1): a = rad(17.5) * s; L = 27; kubus((L, .22, .04), (x0 + L / 2 * cos(a), y0 + L / 2 * sin(a), .02), p, 0, (0, 0, a))
    lempeng([(6.1 * cos(2 * pi * i / 90), 6.1 * sin(2 * pi * i / 90)) for i in range(90)], .06, mat('lantai lontar', '#d6cfc3', .85, benjol=.2, frek=5), (x0, y0, .05), tumpul=0); pipa([(x0 + 6.1 * cos(2 * pi * i / 90), y0 + 6.1 * sin(2 * pi * i / 90), .1) for i in range(90)], .1, p, siklik=True)
    j, t = mat('jaring atas', '#3f4a63', .6), mat('tiang atas', '#2b3448', .5); T = [(x0 + 9.2 * cos(rad(a)), y0 + 9.2 * sin(rad(a))) for a in range(52, 309, 32)]; [antara((a[0], a[1], .4), (b[0], b[1], .4), .09, j) for a, b in zip(T, T[1:])]; [cakram_atas(x, y, .28, t) for x, y in T]
    langit([(-1, '#d9e0ea'), (1, '#ffffff')], .7); matahari((.45, .5, -.75), 2.4, '#fff3e0', 4); kamera_datar(36, 90); return dict(terang=0)
def cakram_atas(x, y, r, m): return silinder(r, .8, (x, y, .2), m, .06)
def f11din_pelontar_atas():
    """Atlet dilihat dari atas untuk alat lontar, 5 x 5 satuan; pusat badannya di tengah, tangannya ke kanan sampai 1,9."""
    b, k, r, c = mat('baju atas', '#d9343f', .75), mat('kulit atas', '#b97b52', .55, sss=.15), mat('rambut atas', '#1c1512', .7, benjol=.5, frek=9), mat('celana atas', '#26324d', .8); bola(.95, (-.35, 0, 0), b, (.62, 1.05, .5)); bola(.52, (-.15, 0, .7), k); bola(.55, (-.24, 0, .78), r, (1, 1, .9)); bola(.24, (-.95, 0, .7), r, (1.3, .8, .7))
    for s in (-1, 1): kapsul((-.2, s * .82, .1), (.95, s * .5, 0), .2, b, .17); kapsul((.95, s * .5, 0), (1.85, s * .06, 0), .15, k, .13); bola(.3, (.35, s * .45, -.9), c, (1.5, .75, .6))
    return _selesai(5, 90)
def _ember_utuh(p, putar=0, s=1):
    """Ember berisi air setinggi 6 satuan yang diputar pada bidang gambar; ujung gagangnya di p."""
    with Kumpul() as g:
        m, h = mat('seng', '#5f8fc9', .3, logam=.35, lapis=.5), mat('gelang ember', '#d7dce6', .3, logam=.9); bubut([(0, 0), (1.45, 0), (1.55, .1), (2.05, 3.3), (2.18, 3.36), (2.18, 3.5), (1.98, 3.5), (1.5, .3), (0, .3)], m, (0, 0, -5.9)); [pipa([((1.55 + .5 * q / 3.3 + .02) * cos(2 * pi * i / 40), (1.55 + .5 * q / 3.3 + .02) * sin(2 * pi * i / 40), q - 5.9) for i in range(40)], .06, h, siklik=True) for q in (.5, 2.7)]
        silinder(1.93, .1, (0, 0, -3.0), mat('air ember', '#6fb7ea', .06, lapis=1), .02); pipa([(2.05 * cos(pi * i / 24), 0, -2.55 + 2.35 * sin(pi * i / 24)) for i in range(25)], .09, _baja())
    return induk(g.isi, p, (0, putar, 0), s)
def f11din_ember_tegak():
    """Untuk ember-tegak.svg, 360 x 288: ember di puncak (terbalik) dan di dasar lingkaran, pusatnya di (120, 144), panjang talinya 60; orang memutarnya di belakang."""
    H = 288; cx, cz = _di(120, 144, H); t = mat('tali ember', '#c9a063', .85)
    for a in (0, pi): x, z = cx, cz + (-6.0 if a == 0 else 6.0); antara((cx, 0, cz), (x, 0, z), .1, t); _ember_utuh((x, 0, z), a, .92)
    bola(.34, (cx, 0, cz), mat('kulit', '#c98d62', .55, sss=.15)); return _selesai(36, 0)

# ---------- pelajaran 11: tikungan ----------
MENGAYUH = dict(leher=(1.18, 1.48), tunduk=.24, siku=((1.5, .5),) * 2, tangan=((2.12, -.02),) * 2, lutut=((1.0, -.7), (.8, -.3)), kaki=((.6, -1.9), (.78, -1.25)))
def _pesepeda(p, miring, putar, baju, helm):
    """Pembalap sepeda yang menghadap ke kanan, rebah sebesar `miring` radian ke arah kamera."""
    with Kumpul() as g:
        sepeda(0, 0)
        with Kumpul() as o: orang(dict(MENGAYUH), baju=baju, celana='#20283c', helm=helm)
        induk(o.isi, (-.5, 0, 2.08), skala=.66)
    return induk(g.isi, p, (miring, 0, putar), 1)
def f11din_velodrom():
    """Velodrom berlantai kayu dengan tikungan yang sangat miring; tiga pembalap melaju di atasnya."""
    R, L, a = 17, 9.5, rad(42); T = lambda q, r: ((R + r * cos(a)) * cos(q), (R + r * cos(a)) * sin(q) - R, r * sin(a)); q0, q1 = rad(28), rad(152)
    k = kayu('lintasan kayu', '#dcb382', '#b98a55', 1.6, 'X', .28, .5); lembar(lambda u, v: T(q0 + (q1 - q0) * u, L * v), 160, 12, k); d = mat('garis papan', '#a87b49', .6)
    for r, w, t in ((.18, '#3aa0d8', .34), (1.05, '#1c2230', .07), (2.1, '#c8332f', .07), (5.2, '#2458b8', .07)): lembar(lambda u, v, r=r, t=t: tuple(c + e for c, e in zip(T(q0 + (q1 - q0) * u, r - t + 2 * t * v), (0, -.012, .014))), 160, 1, mat('garis ' + w, w, .4))
    [lembar(lambda u, v, r=r: tuple(c + e for c, e in zip(T(q0 + (q1 - q0) * u, r - .012 + .024 * v), (0, -.008, .009))), 120, 1, d) for r in [.6 * i for i in range(1, 16)]]
    lembar(lambda u, v: ((R - .3) * cos(q0 + (q1 - q0) * u) * (1 - .6 * v), (R - .3) * sin(q0 + (q1 - q0) * u) * (1 - .6 * v) - R, -.02), 120, 4, mat('dalam velodrom', '#3a78b8', .5, lapis=.2)); x = L; p = mat('pagar velodrom', '#f2f4f8', .35, lapis=.4)
    lembar(lambda u, v: tuple(c + e for c, e in zip(T(q0 + (q1 - q0) * u, L), (0, 0, 1.15 * v))), 120, 2, p, tebal=.1); r = random.Random(7)
    for baris in range(4):   # penonton
        for i in range(44):
            q = q0 + (q1 - q0) * (i + .5 * (baris % 2)) / 43; s = R + L * cos(a) + 1.0 + 1.15 * baris; px, py, pz = s * cos(q), s * sin(q) - R, L * sin(a) + .5 + .95 * baris
            if r.random() < .84: w = r.choice(('#d9534a', '#2f6fd0', '#f0b429', '#37a06b', '#8a5bd1', '#e8ecf3', '#e07b39')); kapsul((px, py, pz), (px, py, pz + .5), .3, mat('penonton ' + w, w, .8)); bola(.27, (px, py, pz + 1.05), mat('kulit penonton', r.choice(('#c98d62', '#b97b52', '#8f5a38')), .6), seg=16)
    lembar(lambda u, v: ((R + L * cos(a) + .4 + 5 * v) * cos(q0 + (q1 - q0) * u), (R + L * cos(a) + .4 + 5 * v) * sin(q0 + (q1 - q0) * u) - R, L * sin(a) - .1 + 4.2 * v), 80, 2, mat('tribun', '#7d8798', .8)); lembar(lambda u, v: ((R + 15) * cos(q0 + (q1 - q0) * u), (R + 15) * sin(q0 + (q1 - q0) * u) - R, 8 + 12 * v), 80, 2, mat('dinding velodrom', '#c5cfde', .9))
    for q, r_, b, h in ((rad(91), 2.7, '#d9343f', '#f4f5f8'), (rad(77), 1.6, '#f0b429', '#2b303b'), (rad(104.5), 4.4, '#2f62d9', '#f0b429')): _pesepeda(tuple(T(q, r_)), a, q - pi / 2, b, h)
    langit([(-1, '#b8c2d2'), (0, '#eef2f8'), (1, '#f8fafd')], .75); lampu((-10, -12, 16), 2600, 6, '#fff3e0', (0, 0, 2)); lampu((12, -10, 15), 1700, 6, '#e6eeff', (2, 0, 2)); kamera((-.6, -13.2, 4.7), (-.1, 0, 3.35), 36); return dict(terang=.05)
def f11din_tikungan_atas():
    """Jalan menikung dari atas untuk alat tikungan, 360 x 176: pusat tikungannya di (180, 214), jari-jari tengah jalan 150, lebar jalan 40."""
    H = 176; cx, cy = _di(180, 214, H); kubus((40, 24, .2), (0, 0, -.1), mat('rumput tikungan', '#86ba62', .95, ragam=.3, gelap='#6c9f4c', frek=1.4), 0)
    pita = lambda r0, r1, m, z: lembar(lambda u, v: (cx + (r0 + (r1 - r0) * v) * cos(pi * u), cy + (r0 + (r1 - r0) * v) * sin(pi * u), z), 160, 1, m)
    pita(12.7, 17.3, mat('bahu jalan', '#c9bfa8', .95, benjol=.4, frek=9), .01); pita(13.0, 17.0, mat('aspal', '#5f6673', .9, benjol=.25, frek=16), .03); [pita(r - .09, r + .09, mat('garis jalan', '#f4f5f8', .7), .05) for r in (13.25, 16.75)]
    [lembar(lambda u, v, i=i: (cx + (14.93 + .14 * v) * cos(rad(8 + 9 * i + 4.5 * u)), cy + (14.93 + .14 * v) * sin(rad(8 + 9 * i + 4.5 * u)), .05), 6, 1, mat('garis jalan', '#f4f5f8', .7)) for i in range(19)]
    r = random.Random(9); [bola(s, (x, y, s * .5), mat('semak atas', '#4f8f45', .85, benjol=.8, frek=4, ragam=.6), (1, 1, .8), 24, goyang=.14) for x, y, s in [(-16.4, 7.2, 1.1), (-13.6, 8.2, .8), (15.8, 7.4, 1.2), (12.9, 8.4, .8), (-5.2, -7.6, .9), (4.6, -7.9, 1.0), (.4, -6.6, .7)]]
    langit([(-1, '#d9e0ea'), (1, '#ffffff')], .7); matahari((.45, .5, -.75), 2.4, '#fff3e0', 4); kamera_datar(36, 90); return dict(terang=0)
def _mobil_lengkap(w='#d9343f'):
    """Mobil dari adegan_gerak dengan lampu di kedua sisi, bemper, dan pelat; menghadap ke kanan."""
    mobil(0, 0, w); b, d = mat('lampu belakang', '#e23b30', .2, pijar=.3), mat('plastik', '#2b2e37', .6); kubus((.06, .30, .16), (-1.88, .6, .92), b, .02); kubus((.06, .30, .13), (1.86, .6, .82), mat('lampu', '#fff3c8', .1, pijar=.7), .02); kubus((.08, 1.5, .16), (-1.88, 0, .5), d, .04); kubus((.05, .5, .17), (-1.92, 0, .72), mat('pelat', '#f4f5f8', .5), .01); kubus((.05, 1.2, .42), (-1.33, 0, 1.36), mat('kaca belakang', '#1f2c3f', .06, lapis=1), .04, (0, -.66, 0))
def f11din_mobil_atas():
    """Mobil dari atas menghadap ke kanan, 4,4 x 2,4 satuan."""
    _mobil_lengkap(); return _selesai(4.4, 90)
def f11din_mobil_belakang():
    """Mobil dari belakang, 2,4 x 2,4 satuan; rodanya menyentuh z = 0."""
    _pantat_mobil(); return _selesai(2.4, 0, (0, 0, 1.0))
def _pantat_mobil(w='#d9343f'):
    """Mobil dilihat dari belakang, lebarnya 1,8 satuan, rodanya menyentuh z = 0. Bentuknya setangkup, tidak seperti mobil() yang dibuat untuk dilihat dari samping."""
    c, k, d = mat('cat', w, .25, lapis=1), mat('kaca mobil', '#1f2c3f', .06, lapis=1), mat('plastik', '#2b2e37', .6); [kubus((.3, 1.3, .62), (q * .68, 0, .31), mat('ban', '#23252c', .75), .1) for q in (-1, 1)]
    kubus((1.76, 1.6, .62), (0, 0, .76), c, .14, seg=5); profil([(-.76, 1.0), (-.58, 1.66), (.58, 1.66), (.76, 1.0)], 1.3, c, 0, .08); profil([(-.62, 1.06), (-.49, 1.55), (.49, 1.55), (.62, 1.06)], .1, k, -.64, .04); kubus((1.8, .2, .2), (0, -.76, .5), d, .06)
    [kubus((.3, .08, .2), (q * .68, -.8, .9), mat('lampu belakang', '#e23b30', .2, pijar=.6), .04) for q in (-1, 1)]; kubus((.46, .06, .17), (0, -.82, .72), mat('pelat', '#f4f5f8', .5), .02)
def _jalan_potong(x, z, a, L=14.4, s=3.1):
    """Potongan jalan yang miring a radian (turun ke kanan) dengan mobil di tengahnya; titik tengah permukaannya di (x, z)."""
    with Kumpul() as g:
        kubus((L, 4, .5), (0, 0, -.25), mat('aspal potong', '#5f6673', .9, benjol=.25, frek=12), .03); kubus((L, 3.9, .7), (0, .02, -.85), mat('tanah jalan', '#b08a5e', .95, benjol=.4, frek=7, ragam=.3), .03); [kubus((.22, 4.02, .03), (q * (L / 2 - .8), 0, .01), mat('garis potong', '#f4f5f8', .7), 0) for q in (-1, 1)]
        with Kumpul() as m: _pantat_mobil()
        induk(m.isi, (0, 0, 0), (0, 0, 0), s)
    return induk(g.isi, (x, 0, z), (0, a, 0))
def f11din_gaya_tikungan():
    """Untuk gaya-tikungan.svg, 360 x 214: mobil di tikungan datar (permukaannya di (90, 142)) dan di tikungan miring 20 derajat (di (270, 142)); pusat tikungannya di kanan."""
    for x, a in ((90, 0), (270, rad(20))): _jalan_potong(*_di(x, 142, 214), a)
    return _selesai(36, 0)

# ---------- pelajaran 12: gravitasi ----------
def f11din_apel():
    """Senja di kebun: apel jatuh dari pohon, seorang anak melihatnya, dan Bulan tampak di langit."""
    _padang('#5f8f52', '#456f3d'); r = random.Random(5); k = kayu('batang apel', '#7a5638', '#4d3420', .7, 'Z', .7, .1)
    kapsul((-4.6, .4, -.2), (-4.3, .4, 2.6), .52, k, .4); kapsul((-4.3, .4, 2.5), (-5.9, .5, 4.6), .34, k, .2); kapsul((-4.3, .4, 2.4), (-2.6, .3, 4.5), .32, k, .18); kapsul((-4.3, .4, 2.6), (-4.2, .6, 5.2), .3, k, .16); d = mat('daun apel', '#4c8a45', .8, benjol=1, frek=5, jarak=.12, ragam=.6, gelap='#35682f')
    [bola(q, (x, y, z), d, (1.1, 1, .85), 40, goyang=.13) for x, y, z, q in ((-6.6, .6, 5.4, 1.5), (-4.3, .9, 6.5, 1.8), (-2.3, .5, 5.5, 1.5), (-5.4, -.4, 5.6, 1.2), (-3.3, -.5, 5.9, 1.2), (-1.3, .4, 4.9, .9), (-7.6, .6, 4.8, .9))]
    m, t = mat('apel', '#d4303a', .25, lapis=.8, sss=.1), mat('tangkai apel', '#5a3d22', .7)
    def apel(x, y, z, q=.24): bola(q, (x, y, z), m, (1, 1, .94)); antara((x, y, z + q * .8), (x + .03, y, z + q * 1.35), .025, t)
    [apel(x, y, z) for x, y, z in ((-6.9, -1.0, 4.9), (-5.7, -1.5, 5.3), (-4.4, -1.1, 5.6), (-3.2, -1.65, 5.5), (-6.2, -.9, 6.1), (-2.2, -.95, 5.0), (-7.7, -.3, 4.4))]; apel(-1.55, -.9, 2.55, .27); [antara((-1.55 + e, -.9, 2.95 + .1 * abs(e)), (-1.55 + e, -.9, 3.6 + .3 * (e == 0)), .018, mat('jejak apel', '#ffffff', .6, pijar=.6, alfa=.7)) for e in (-.16, 0, .16)]; apel(-3.3, -1.7, .22); apel(-5.4, -2.2, .22)
    _anak(1.5, -.4, 0, .92, 2.75, dict(DIAM, tunduk=-.12, siku=((-.3, 1.0), (.55, 1.15)), tangan=((-.2, .3), (1.05, 1.75))), baju='#f0b429', celana='#2f4a7a', kuncir=True, rambut='#17130f')
    bola(3.1, (30, 95, 34.5), pijar('bulan senja', '#fff6d8', 1.9), seg=64); [bola(q, (30 + x, 92.2, 34.5 + z), pijar('noda bulan', '#e6dcb8', 1.5), (1, .1, 1), 24) for x, z, q in ((-1.0, .7, .7), (.8, 1.1, .5), (.2, -.9, .8), (-1.4, -1.1, .4), (1.6, -.3, .4))]
    from adegan_hayati import _gunung
    _gunung(-30, 90, 34, 15, '#4a6a80'); _gunung(22, 100, 40, 12, '#54728a'); [pohon(x, y, 0, q, '#3f6f42') for x, y, q in ((-15, 16, 2.2), (9, 15, 2.1), (13.5, 17, 2.4), (18, 15, 2.1), (-19, 19, 2.4))]; rumput(-12, 12, -5, 4, 9000, mat('rumput senja', '#6fa05c', .8, ragam=.5, gelap='#4a7a40'), (.1, .26), lebar=.02)
    langit([(-1, '#2d3a52'), (0, '#f0b48a'), (.12, '#d79aa6'), (.45, '#6f7fb4'), (1, '#33467f')], .95); matahari((.75, .35, -.42), 2.3, '#ffcf9e', 3); lampu((4, -9, 7), 260, 4, '#dfe6ff', (0, 0, 3)); kamera((.4, -15.6, 3.2), (.2, 0, 4.0), 34); return dict(terang=.15)
def _astronaut(p, s=1, putar=0):
    """Astronaut bertransel dan berhelm; telapak kakinya di titik p."""
    with Kumpul() as g:
        orang(dict(DIAM, siku=((-.35, .95), (.35, .95)), tangan=((-.3, .1), (.55, .2))), baju='#eef1f6', celana='#dfe4ec', helm='#f4f6fa'); kubus((.62, 1.1, 1.5), (-.62, 0, 1.15), mat('ransel antariksa', '#c9d1de', .5, lapis=.3), .14); kubus((.1, .5, .34), (.5, 0, 1.2), mat('panel baju', '#2f62d9', .4), .04)
    return induk([induk(g.isi, (0, 0, 2.38))], p, (0, putar, 0), s)
def f11din_astronaut():
    """Astronaut untuk alat planet, 4 x 6 satuan; kakinya di z = 0."""
    _astronaut((0, 0, 0)); return _selesai(6.4, 4, (0, 0, 3.0))
def f11din_planet():
    """Planet berbatu untuk alat planet, 10,4 x 10,4 satuan, jari-jarinya 5."""
    bola(5, (0, 0, 0), mat('batu planet', '#c58a5c', .95, ragam=.9, gelap='#8a5236', frek=.55, benjol=.7, jarak=.09, frek2=.35), seg=160, goyang=.006); return _selesai(10.4, 0)
def f11din_jarak():
    """Untuk kuadrat-jarak.svg, 360 x 150: Bumi berpusat di (58, 86) dengan jari-jari 40, dan astronaut pada jarak 1, 2, dan 3 kali jari-jarinya ditambah ruang kakinya."""
    H = 150; a, z = _di(58, 86, H); _bumi(a, z, 4.0)
    for x in (140, 224, 308): u, v = _di(x, 86, H); _astronaut((u, 0, v - 1.75), .62)
    return _selesai(36, 0)

# ---------- pelajaran 13: orbit ----------
def _udara(x, z, r):
    """Lapisan udara tipis yang berpendar biru di tepi Bumi, dan laut yang tidak memantulkan langit hitam."""
    for m in bpy.data.materials:
        if m.name.startswith('laut'): a = m.node_tree.nodes['Principled BSDF'].inputs; a['Roughness'].default_value, a['Coat Weight'].default_value, a['Specular IOR Level'].default_value = .8, 0, .1
    m = bpy.data.materials.new('udara'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); w, t, e, c, k = [n.new('ShaderNode' + q) for q in ('LayerWeight', 'BsdfTransparent', 'Emission', 'MixShader', 'OutputMaterial')]
    j = kit._jenjang(n, [(.45, '#000000'), (.76, '#b8b8b8'), (1, '#000000')]); w.inputs['Blend'].default_value = .5; e.inputs['Color'].default_value, e.inputs['Strength'].default_value = (.2, .5, 1, 1), 1.2
    for a, b in ((w.outputs['Facing'], j.inputs[0]), (j.outputs[0], c.inputs[0]), (t.outputs[0], c.inputs[1]), (e.outputs[0], c.inputs[2]), (c.outputs[0], k.inputs[0])): l.new(a, b)
    bola(r * 1.03, (x, 0, z), m, seg=160).visible_shadow = False
def f11din_satelit():
    """Satelit komunikasi di atas lengkung Bumi (ilustrasi, ukurannya tidak sebanding). Antenanya menghadap Bumi, panelnya menghadap Matahari."""
    from mathutils import Matrix, Vector
    _bumi(-5.6, -5.0, 8.4); _udara(-5.6, -5.0, 8.4); b, p, e = mat('badan satelit', '#e9edf3', .3, logam=.3, lapis=.5), mat('sel surya', '#2450b4', .18, lapis=1), mat('selimut emas', '#d9a63a', .28, logam=1, benjol=.5, frek=9)
    y = Vector((.9, .22, -.38)).normalized(); atas, cahaya = (((v := Vector(q)) - y * v.dot(y)).normalized() for q in ((.35, -.45, .82), (.35, -.85, .4)))
    def pasang(isi, z):   # tanpa bayangan: satelit sungguhan terlalu kecil dan terlalu jauh untuk membayangi Bumi
        x = y.cross(z); [setattr(o, 'visible_shadow', False) for o in isi]; induk(isi, (3.0, -4.5, 3.75), tuple(Matrix((x, y, z)).transposed().to_euler()), .66)
    with Kumpul() as g:
        kubus((1.5, 1.4, 2.1), (0, 0, 0), e, .08); kubus((1.56, 1.46, .4), (0, 0, .65), b, .05)
        for q in (-1, 1): bubut([(0, 0), (.4, .06), (.85, .32), (.88, .36), (.4, .14), (0, .07)], b, (q * .1 - .2, q * .35, -1.1), rot=(q * .5 + pi, 0, 0)); antara((q * .1 - .2, q * .35, -1.1), (q * .1 - .2, q * .75, -1.9), .03, b)
    pasang(g.isi, atas)
    with Kumpul() as g:
        for q in (-1, 1): antara((0, q * .6, 0), (0, q * 1.3, 0), .08, b); [kubus((1.5, 1.5, .07), (0, q * (2.1 + 1.6 * i), 0), p, .02) for i in range(3)]; [kubus((1.52, .035, .085), (0, q * (1.34 + .5 * i + .1 * (i // 3)), 0), b, 0) for i in range(10)]; [kubus((.03, 4.7, .085), (x, q * 3.7, 0), b, 0) for x in (-.38, 0, .38)]
    pasang(g.isi, cahaya)
    bintang(700, 260, .34, 3); langit([(-1, '#04060f'), (1, '#0a1226')], .4); matahari((-.42, .2, -.88), 4.6, '#fff6e8', .6); lampu((8, -14, 8), 700, 5, '#cfe0ff', (3, -2, 3)); kamera((0, -19, 2.6), (.3, 0, 2.5), 36); return dict(terang=.1)
def _teras_malam():
    """Lantai batu dan pagar sebuah menara pengamatan pada malam hari."""
    r = random.Random(8); [kubus((1.94, 1.94, .3), (-11 + 2 * i, -5 + 2 * j, -.15), mat(f'batu teras {(i * 7 + j * 3) % 3}', ('#7d7f8c', '#72747f', '#878a96')[(i * 7 + j * 3) % 3], .9, benjol=.3, frek=7), .04) for i in range(12) for j in range(6)]; m = mat('pagar batu', '#8d8f9b', .9, benjol=.3, frek=6); kubus((26, .5, .35), (0, 6.4, 2.0), m, .06); kubus((26, .6, .3), (0, 6.4, .1), m, .06); [bubut([(.16, 0), (.24, .1), (.14, .5), (.26, 1.0), (.14, 1.5), (.22, 1.7), (0, 1.7)], m, (-12.4 + 1.1 * i, 6.4, .2), seg=24) for i in range(24)]
    bintang(900, 300, .36, 3); langit([(-1, '#0a1024'), (0, '#27345f'), (.25, '#141d40'), (1, '#070b1c')], .85); lampu((-6, -8, 8), 420, 3, '#ffd9a0', (0, 0, 2)); lampu((8, -9, 9), 330, 5, '#a9c0ff', (0, 0, 3))
def f11din_tycho():
    """Panel cerita: bola armilar dan busur kuadran dari kuningan di teras pengamatan."""
    _teras_malam(); k = mat('kuningan', '#d8a94a', .25, logam=1); w = kayu('kaki alat', '#7a4d2c', '#4d2e18', 1, 'Z', .5, .2); c = (-2.3, .6, 3.6); R = 2.15
    for rot in ((pi / 2, 0, 0), (pi / 2, 0, pi / 2), (0, .41, 0), (.41, .2, 0)):
        with Kumpul() as g: bubut([(R - .09, -.13), (R + .09, -.13), (R + .09, .13), (R - .09, .13), (R - .09, -.13)], k, seg=120)
        induk(g.isi, c, rot)
    antara((c[0] - .95, c[1], c[2] - 2.05), (c[0] + .95, c[1], c[2] + 2.05), .05, k); bola(.3, c, k); [antara((c[0], c[1], 1.45), (c[0] + 1.3 * cos(a), c[1] + 1.3 * sin(a), 0), .14, w) for a in (rad(-90), rad(30), rad(150))]; bubut([(0, 0), (.5, 0), (.3, .25), (.2, .6), (0, .6)], k, (c[0], c[1], 1.2))
    x, z, r = 2.0, .9, 4.3; B = [(x + r * cos(a), z + r * sin(a)) for a in [pi / 2 * i / 40 for i in range(41)]]; b = [(x + (r - .5) * cos(a), z + (r - .5) * sin(a)) for a in [pi / 2 * i / 40 for i in range(41)]]; profil(B + b[::-1], .16, k, .6, .01); [antara((x, .6, z), (x + r * cos(a), .6, z + r * sin(a)), .1, w) for a in (0, pi / 2)]; antara((x, .6, z), (x + r * cos(pi / 4), .6, z + r * sin(pi / 4)), .07, w); [kubus((.03, .05, .22 if i % 5 else .4), (x + (r - .2) * cos(rad(3 * i)), .5, z + (r - .2) * sin(rad(3 * i))), mat('goresan', '#3a2a14', .8), 0, (0, pi / 2 - rad(3 * i), 0)) for i in range(1, 30)]
    antara((x - .2, .42, z - .1), (x + 1.02 * r * cos(rad(58)), .42, z + 1.02 * r * sin(rad(58))), .06, mat('pembidik', '#e9d9a8', .3, logam=1)); kubus((5.2, .8, .5), (x + 2.2, .6, .6), w, .06); [kubus((.4, 1.8, .4), (x + q, .6, .2), w, .05) for q in (.2, 4.2)]
    kamera((.4, -13.4, 3.5), (.3, 0, 3.15), 38); return dict(terang=.6)
def _meja_tua(): kubus((26, 11, .4), (0, 1, -.2), kayu('meja tua', '#8a5a36', '#583418', .7, 'X', .45, .35), .05); kubus((30, .3, 14), (0, 7, 6), mat('dinding kayu tua', '#5a4030', .9, benjol=.2, frek=4), 0); langit([(-1, '#3a2c20'), (0, '#6b523c'), (1, '#8d7a66')], .45); lampu((-5, -6, 8), 620, 2.5, '#ffd4a0', (0, 0, 0)); lampu((7, -5, 7), 260, 4, '#c9d8ff', (1, 0, 0))
def _lilin(x, y, t=1.5): bubut([(0, 0), (.75, 0), (.78, .12), (.3, .16), (.24, .4), (0, .4)], mat('tempat lilin', '#c99a3e', .3, logam=1), (x, y, 0)); silinder(.18, t, (x, y, .4), mat('lilin', '#f7ecd2', .5, sss=.3), .04); bola(.13, (x, y, t + .72), pijar('api lilin', '#ffcf70', 14), (.75, .75, 1.7), 20); titik((x, y - .1, t + .9), 60, '#ffb45e', .15)
def f11din_orbit_mars():
    """Panel cerita: kertas perhitungan dengan orbit Mars yang lonjong, jangka, pena bulu, dan lilin."""
    _meja_tua(); r = random.Random(3); kr, t = mat('kertas tua', '#efe0bd', .9, benjol=.1, frek=9), mat('tinta', '#3b2a1c', .8); lembar(lambda u, v: (-4.2 + 8.4 * u, -2.9 + 5.8 * v, .03 + .05 * (2 * u - 1) ** 4 + .05 * (2 * v - 1) ** 6), 40, 30, kr, (0, .2, 0), (0, 0, -.06)); lembar(lambda u, v: (-2.4 + 4.8 * u, -1.7 + 3.4 * v, .02), 20, 14, kr, (4.4, 2.4, 0), (0, 0, .35))
    P = lambda a, A=2.7, B=2.2, x=-.4: (x + A * cos(a), .2 + B * sin(a), .09); f = (2.7 ** 2 - 2.2 ** 2) ** .5; pipa([P(2 * pi * i / 90) for i in range(90)], .035, t, siklik=True); pipa([(-.4 + 2.45 * cos(2 * pi * i / 90), .2 + 2.45 * sin(2 * pi * i / 90), .08) for i in range(0, 90, 1)], .012, mat('tinta merah', '#b5402e', .8), siklik=True)
    S = (-.4 + f, .2, .09); bola(.24, (S[0], S[1], .16), mat('matahari kertas', '#e0a12c', .6), (1, 1, .4)); [antara(S, P(a), .016, t) for a in (.35, .8, 2.7, 3.02)]; [bola(.13, P(a), mat('mars kertas', '#c0532f', .6), (1, 1, .6)) for a in (.35, .8, 2.7, 3.02)]; [kubus((r.uniform(.5, 1.5), .035, .01), (-3.2 + r.uniform(-.1, .1), 2.4 - .2 * i, .1), t, 0, (0, 0, -.06)) for i in range(6)]; [kubus((r.uniform(.6, 1.4), .035, .01), (3.1, -1.4 - .2 * i, .1), t, 0, (0, 0, -.06)) for i in range(5)]
    b = mat('jangka', '#c9a23e', .25, logam=1); antara((2.0, -.9, .12), (3.1, -.3, 2.6), .07, b, .03); antara((4.2, .5, .12), (3.1, -.3, 2.6), .07, b, .03); bola(.17, (3.1, -.3, 2.65), b); antara((3.1, -.3, 2.7), (3.1, -.3, 3.2), .06, b)
    bubut([(0, 0), (.55, 0), (.6, .5), (.3, .75), (.32, .85), (.2, .85), (.2, .6), (0, .6)], mat('botol tinta', '#22304a', .15, lapis=1), (-5.2, 1.6, 0)); lembar(lambda u, v: (-5.2 + 2.2 * u, 1.6 + .3 * u + .32 * (2 * v - 1) * sin(pi * min(1, .15 + u)) ** .6, .7 + 2.6 * u ** .9), 24, 6, mat('bulu pena', '#f3efe4', .8), tebal=.02); _lilin(-6.4, 3.2, 1.7); buku((6.4, -1.4, .35), (1.7, 2.3, .7), '#7a3b2c', .2)
    kamera((.2, -9.6, 8.6), (.1, .25, .2), 44); return dict(terang=.25)
def f11din_tamu_newton():
    """Panel cerita: dua orang berbincang di ruang kerja; yang satu menunjuk gambar orbit, yang lain memegang kertas."""
    _meja_tua(); [o.__setattr__('hide_render', True) for o in kol.objects if o.name.startswith('kubus') and o.location.y == 1]; kubus((30, 14, .3), (0, 1, -.15), kayu('lantai tua', '#7a5232', '#4e2f18', .8, 'X', .5, .2), 0); k = kayu('meja kerja tua', '#9a6a40', '#66401f', .7, 'X', .45, .3); kubus((6.0, 2.6, .3), (0, .2, 2.7), k, .08); [kubus((.35, .35, 2.6), (x, y, 1.3), k, .05) for x in (-2.7, 2.7) for y in (-.8, 1.2)]
    for x, h, w, c, q in ((-4.5, 1, '#7a2f3a', '#e4dccb', 0), (4.5, -1, '#2f4a63', '#cfc7b6', 1)):
        with Kumpul() as g:
            orang(dict(leher=(.12, 1.98), tunduk=.12, siku=((.75, 1.15), (.8, 1.45)), tangan=((1.5, .75), (1.75, 1.65)) if q else ((1.5, .75), (1.6, 1.05)), lutut=((0, -1.05), (0, -1.05)), kaki=((.02, -2.1), (0, -2.1))), baju=w, celana='#3a3230', rambut=c, kulit='#e0b08a', arah=h, dy=.36)
            b = mat('rambut palsu ' + c, c, .8, benjol=.8, frek=7, jarak=.08); [bola(.3, (h * (-.35 + .06 * j), s * .42, 2.55 - .36 * j), b, (1, .8, 1), 20, goyang=.12) for s in (-1, 1) for j in range(3)]; [bola(.33, (h * -.52, 0, 2.6 - .38 * j), b, (1, 1.2, 1), 20, goyang=.12) for j in range(3)]
        induk(g.isi, (x, -.1, 2.6), skala=1.1)
    kubus((4.6, .14, 3.4), (0, 6.75, 6.4), kayu('bingkai tua', '#6b4526', '#422813', 1, 'X'), .06); kubus((4.1, .1, 2.9), (0, 6.66, 6.4), mat('kertas dinding', '#efe2c2', .9), 0); t = mat('tinta', '#3b2a1c', .8); pipa([(1.5 * cos(2 * pi * i / 60), 6.58, 6.4 + 1.0 * sin(2 * pi * i / 60)) for i in range(60)], .035, t, siklik=True); bola(.2, (1.1, 6.56, 6.4), mat('matahari kertas', '#e0a12c', .6), (1, .3, 1)); bola(.12, (-1.45, 6.56, 6.65), mat('mars kertas', '#c0532f', .6), (1, .3, 1))
    lembar(lambda u, v: (-1.6 + 1.7 * u, -.7 + 1.2 * v, 2.88), 8, 6, mat('kertas tua', '#efe0bd', .9)); buku((1.7, .3, 3.05), (1.6, 1.1, .4), '#5d3a22', -.2); buku((1.75, .35, 3.42), (1.4, 1.0, .32), '#2f4a3a', .1)
    with Kumpul() as g: _lilin(0, 0, 1.0)
    induk([o for o in g.isi if o.type != 'LIGHT'], (.35, .7, 2.86), skala=.75); titik((.35, .3, 4.6), 90, '#ffb45e', .2); [kubus((.32, .5, r_), (-10.6 + .36 * i, 6.3, 5.4 + r_ / 2), mat('punggung buku ' + str(i % 4), ('#7a3b2c', '#2f4a63', '#5a6b3a', '#8a6a2e')[i % 4], .7), .03) for i, r_ in enumerate((1.6, 1.8, 1.5, 1.7, 1.9, 1.6, 1.75, 1.5))]; kubus((4.6, .9, .16), (-9.2, 6.4, 5.32), k, .03)
    kamera((.2, -14.6, 5.2), (0, 0, 4.0), 40); return dict(terang=.25)
def f11din_principia():
    """Panel cerita: buku tebal bersampul kulit yang terbuka, dengan gambar orbit di halamannya."""
    _meja_tua(); c, h, t = mat('kulit buku', '#6a2f22', .55, lapis=.2, benjol=.2, frek=14), mat('halaman', '#f1e5c8', .9), mat('tinta', '#3b2a1c', .8); kubus((8.6, 5.6, .22), (0, .1, .11), c, .08)
    M = lambda s: lambda u, v: (s * (.02 + 4.05 * u), -2.45 + 5.1 * v, .3 + .62 * (sin(pi * min(1, u * 1.05 + .06)) ** .55) * (1 - .55 * u))
    for s in (-1, 1): lembar(M(s), 40, 6, h); [lembar(lambda u, v, s=s, q=q: (s * (.03 + (4.05 - .02 * q) * u), -2.45 + 5.1 * v, .3 + .62 * (sin(pi * min(1, u * 1.05 + .06)) ** .55) * (1 - .55 * u) - .045 * q), 40, 2, mat(f'tepi halaman {q % 2}', ('#e6d7b4', '#d9c79f')[q % 2], .95)) for q in range(1, 9)]
    z = lambda x: .3 + .62 * (sin(pi * min(1, abs(x) / 4.05 * 1.05 + .06)) ** .55) * (1 - .55 * abs(x) / 4.05) + .02; r = random.Random(2)
    for b in range(15): L = r.uniform(2.6, 3.1) if b % 6 else 1.8; pipa([(-3.6 + L * i / 14, 2.1 - .29 * b, z(-3.6 + L * i / 14)) for i in range(15)], .022, t)
    E = lambda a: (2.05 + 1.25 * cos(a), .9 + .85 * sin(a)); pipa([(*E(2 * pi * i / 60), z(E(2 * pi * i / 60)[0]) + .01) for i in range(60)], .03, t, siklik=True); S = (2.95, .9); [pipa([(S[0] + (E(a)[0] - S[0]) * i / 8, S[1] + (E(a)[1] - S[1]) * i / 8, z(S[0] + (E(a)[0] - S[0]) * i / 8) + .01) for i in range(9)], .016, t) for a in (2.6, 3.0, 3.4)]; bola(.13, (*S, z(S[0]) + .04), mat('matahari kertas', '#e0a12c', .6), (1, 1, .5))
    for b in range(8): L = r.uniform(2.5, 2.9); pipa([(.75 + L * i / 14, -.35 - .27 * b, z(.75 + L * i / 14)) for i in range(15)], .022, t)
    kapsul((.0, -2.5, .95), (.05, -3.4, .1), .05, mat('pita buku', '#b5303a', .7)); _lilin(-6.2, 2.6, 1.8); bola(.42, (6.0, 1.9, .4), mat('apel meja', '#c9303a', .25, lapis=.8), (1, 1, .92)); antara((6.0, 1.9, .75), (6.05, 1.9, 1.05), .035, mat('tangkai', '#5a3d22', .7)); bubut([(0, 0), (.5, 0), (.55, .45), (.28, .68), (.3, .78), (.18, .78), (.18, .5), (0, .5)], mat('botol tinta', '#22304a', .15, lapis=1), (5.6, -1.2, 0))
    kamera((.2, -9.8, 7.4), (.1, .2, .5), 44); return dict(terang=.25)
def f11din_bumi_kecil():
    """Bumi untuk alat meriam, 10,4 x 10,4 satuan, jari-jarinya 5."""
    _bumi(0, 0, 5); return _selesai(10.4, 0)
def f11din_satelit_kecil():
    """Satelit untuk alat meriam, 7,6 x 3,6 satuan: panelnya memanjang ke kiri dan kanan menghadap kamera, antenanya ke bawah."""
    from mathutils import Matrix
    with Kumpul() as g: _satelit()
    induk(g.isi, (0, 0, 0), tuple(Matrix(((0, 0, 1), (-1, 0, 0), (0, -1, 0))).transposed().to_euler())); return _selesai(7.6, 0)
def f11din_kepler():
    """Untuk kepler.svg, 360 x 226: Matahari di fokus kanan elips yang berpusat di (180, 113) dengan setengah sumbu 130 dan 100, dan planet di titik terdekat dan terjauh."""
    H = 226; A, B, cx, cy = 130, 100, 180, 113; f = (A * A - B * B) ** .5; a, z = _di(cx + f, cy, H); bola(1.5, (a, 0, z), mat('matahari kepler', '#ffb21f', .6, pijar=.35, ragam=.6, gelap='#f0701a', frek=1.6)); m = mat('planet kepler', '#4f8fd6', .4, lapis=.5, ragam=.6, gelap='#3f8f5a', frek=1.4)
    for x in (cx - A, cx + A): a, z = _di(x, cy, H); bola(.85, (a, 0, z), m)
    return _selesai(36, 0)
