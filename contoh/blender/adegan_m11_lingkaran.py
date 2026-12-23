"""Matematika Kelas 11 bab 4, Lingkaran. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG.
Yang dilihat dari atas memakai _atas(): titik SVG (x, y) ada di (x/10 - 18, H/20 - y/10)."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import _selesai, _di, cakram, orang, bumi, ban, DIAM
from adegan_kesebangunan import lempeng, lingkar, _pizza, _muka_jam
from adegan_kuadrat import _siang, _padang, _meja_studio, _pensil, _koi, _teratai
from adegan_trigonometri import _anak, _semak, _helai, _belakang
from adegan_kelas9 import _perahu
from adegan_sistem_linear import _mobil

def _atas(lebar=36, tembus=True):
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.45, -.5, -1), 2.5, '#fff0da', 4); kamera_datar(lebar, 90); return dict(tembus=tembus)
def _busur_benda(r0, r1, a0, a1, tebal, m, pos=(0, 0, 0), n=60):
    """Lempeng berbentuk potongan cincin."""
    return lempeng(lingkar(0, 0, r1, a0, a1, n) + [(r1 * cos(a1), r1 * sin(a1))] + [(r0 * cos(a1 + (a0 - a1) * i / n), r0 * sin(a1 + (a0 - a1) * i / n)) for i in range(n + 1)], tebal, m, pos, tumpul=.02)

# ---------- pelajaran 1: teater ----------
def _kursi(x, y, z, putar, w='#d9493a', s=1):
    """Kursi menghadap sumbu -y sebelum diputar."""
    with Kumpul() as g: m = mat('kursi' + w, w, .6, lapis=.2); kubus((.5, .46, .12), (0, 0, .34), m, .05); kubus((.5, .1, .5), (0, .24, .58), m, .05); kubus((.42, .36, .28), (0, 0, .14), mat('kaki kursi', '#39435a', .6), .02)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def m11l_teater():
    """Teater terbuka dilihat dari belakang penonton. Kedua ujung tepi panggung dan kursi baris depan terletak pada satu lingkaran berjari-jari 4,6."""
    _padang(); b = mat('batu teras', '#d8cfbf', .9, benjol=.2, frek=8, ragam=.2); silinder(4.12, .1, (0, 0, 0), mat('pelataran', '#e9dfca', .85, benjol=.15, frek=10), .03); _busur_benda(4.1, 5.12, rad(-20), rad(200), .32, b, (0, 0, .16))
    for k in range(1, 4): _busur_benda(4.1 + 1.05 * k, 8.4, rad(18), rad(162), .32, b, (0, 0, .16 + .30 * k))
    for k in range(4):
        a0, a1, n = (rad(-13), rad(193), 17) if k == 0 else (rad(24), rad(156), 13 + 3 * k)
        for i in range(n): a = a0 + (a1 - a0) * i / (n - 1); _kursi((4.62 + 1.05 * k) * cos(a), (4.62 + 1.05 * k) * sin(a), .32 + .30 * k, a - pi / 2, '#f0b429' if k == 0 else '#d9493a', 1.15)
    kubus((7.04, 2.3, .55), (0, -4.11, .27), kayu('panggung', '#c98d55', '#8f5f36', 1, 'X'), .05); t = mat('tiang panggung', '#39435a', .5); [antara((x, -5.0, .5), (x, -5.0, 3.5), .09, t) for x in (-3.4, 3.4)]; antara((-3.5, -5.0, 3.5), (3.5, -5.0, 3.5), .08, t)
    lembar(lambda u, v: (-3.35 + 6.7 * u, -5.0 + .12 * sin(u * 60), .6 + 2.85 * v), 160, 2, mat('tirai', '#2f62d9', .8), tebal=.03); _anak(0, -3.9, .55, .33, pi / 2, baju='#37a06b')
    [pohon(x, -13 - (x * 7) % 5, 0, 1.7 + .12 * (x % 4)) for x in range(-22, 23, 4)]; [cemara(x, -30 - x % 5, 0, 9) for x in range(-40, 42, 5)]; [_semak(x, y, r) for x, y, r in ((-7.6, -4.2, .9), (7.7, -4, 1), (-9.8, 1, 1), (9.9, .6, .9))]
    _siang((.5, -.7, -.8), 3.1); kamera((0, 15.2, 9.4), (0, .2, .1), 33); return dict(terang=.1)
def m11l_teater_atas():
    """Teater dari atas, 360 x 300: lantai bundar berjari-jari 142 dengan pusat (180, 150). Panggung dan kursinya digambar kode."""
    silinder(14.2, .3, (0, 0, -.4), mat('teras', '#e6dcc8', .85, benjol=.04, frek=2), .1); pipa([(14.0 * cos(2 * pi * i / 90), 14.0 * sin(2 * pi * i / 90), -.05) for i in range(90)], .16, mat('tepi teras', '#b9a98c', .8), True, 'POLY'); return _atas()
def m11l_kursi():
    """Satu kursi dari atas, 40 x 40, menghadap ke bawah."""
    m = mat('kursi', '#d9493a', .6, lapis=.3); kubus((2.6, 2.4, .5), (0, -.1, 0), m, .3); kubus((2.9, .8, 1.2), (0, 1.25, .4), mat('sandaran', '#b7352a', .6, lapis=.3), .3); [kubus((.45, 2.2, .8), (x, 0, .3), mat('sandaran', '#b7352a', .6), .18) for x in (-1.4, 1.4)]; return _atas(4)

# ---------- pelajaran 3: pizza dan cerita pi ----------
def m11l_pizza():
    """Pizza utuh di talenan bundar, ditemani pemotong roda, tomat, dan daun kemangi."""
    silinder(4.3, .22, (-.6, .2, 0), kayu('talenan', '#c98d55', '#8f5f36', .7, 'X'), .06)
    with Kumpul() as g: _pizza(0, 0, 8)
    induk(g.isi, (-.6, .2, .22), (0, 0, .3), .47); k = mat('celah', '#8c4a1e', .9)
    for i in range(4): a = pi * i / 4 + .2; kubus((7.4, .05, .02), (-.6, .2, .44), k, 0, (0, 0, a))
    L = mat('baja', '#c9ced8', .2, logam=1); cakram(5.2, -.9, .82, .8, .06, L); antara((5.2, -.9, .85), (7.1, .5, .95), .15, mat('gagang', '#2f62d9', .4, lapis=.6), .2)
    for x, y in ((4.9, 2.4), (6.0, 2.9)): bola(.52, (x, y, .46), mat('tomat utuh', '#d63b2a', .25, lapis=.9), (1, 1, .88)); bola(.13, (x, y, .92), mat('tangkai', '#4c9a48', .7), (1.5, 1.5, .4))
    for i, (x, y) in enumerate(((-6.0, -1.7), (-6.5, -1.2), (-5.7, -1.1), (-6.2, 2.7))): bola(.4, (x, y, .08), mat('kemangi', '#4c9a48', .6), (1.4, .8, .22), 24, (0, 0, i * 1.1))
    bubut([(0, 0), (.62, 0), (.66, .1), (.5, 1.2), (.4, 1.5), (0, 1.5)], mat('botol', '#e9e2d3', .4, lapis=.5), (-6.4, 1.2, 0)); _meja_studio('#c79a6b', '#9b6d41'); kamera((.1, -8.8, 8.6), (.1, .1, 0), 34); return dict(terang=.1)
def m11l_pizza_atas():
    """Pizza dari atas, 260 x 260; pusatnya di tengah dan jari-jarinya 120. Dipotong oleh alat."""
    _pizza(0, 0, 12); return _atas(26)
def _pasir_meja(): kubus((60, 40, .4), (0, 6, -.2), mat('pasir', '#e0c48f', .95, benjol=.35, frek=18, jarak=.03, ragam=.2, frek2=1.2), .02); langit([(-1, '#c9b48e'), (0, '#ffe9c9'), (1, '#a9c8ee')], .6); matahari((.75, .35, -.55), 3.4, '#ffe2b0', 1.5)
def _goresan(P, r=.05, tutup=True): pipa([(x, y, -.62 * r) for x, y in P], r, mat('goresan', '#a97f49', .95), tutup, 'POLY')
def m11l_pasir():
    """Lingkaran di pasir, dijepit segi enam di dalam dan di luarnya; sebatang tongkat dan jangka tali."""
    r = 2.9; _goresan([(r * cos(2 * pi * i / 120), r * sin(2 * pi * i / 120)) for i in range(120)], .06); _goresan([(r * cos(pi * i / 3), r * sin(pi * i / 3)) for i in range(6)], .045); R = r / cos(pi / 6); _goresan([(R * cos(pi * i / 3 + pi / 6), R * sin(pi * i / 3 + pi / 6)) for i in range(6)], .045)
    k = kayu('tongkat', '#a8703f', '#6b4123', 1, 'X'); antara((3.0, -2.1, .12), (7.2, .4, .12), .12, k, .09); antara((0, 0, 0), (0, 0, .75), .07, k); pipa([(0, 0, .4), (-1.1, .8, .12), (-2.05, 2.05, .1)], .03, mat('tali', '#f3e6c8', .8)); bola(.17, (-2.05, 2.05, .1), mat('simpul', '#d8c39a', .8)); random.seed(4)
    for _ in range(16): x, y = random.choice((-1, 1)) * random.uniform(4.2, 8), random.uniform(-2.6, 4.5); bola(random.uniform(.08, .24), (x, y, .04), mat('kerikil', '#b9a98c', .85, ragam=.3), (1.3, 1, .7), 20, goyang=.15)
    _pasir_meja(); kamera((.3, -8.2, 7.6), (.25, .1, 0), 40); return dict(terang=.1)
def m11l_batang_hitung():
    """Batang hitung bambu tersusun berkelompok di atas kain, di samping gulungan bilah bambu."""
    kubus((9.6, 5.2, .06), (-.4, 0, .03), mat('kain', '#8c2f2a', .9, benjol=.3, frek=40), .02); b = [kayu(f'bambu{i}', w, campur(w, '#6b4a1e', .35), 1, 'Z') for i, w in enumerate(('#e2c27e', '#d8b468', '#cba65a'))]
    def tegak(x, y, n): [antara((x + .2 * i, y - .5, .12), (x + .2 * i + .02, y + .5, .12), .055, b[i % 3], seg=6) for i in range(n)]
    def datar(x, y, n): [antara((x - .45, y + .2 * i, .12), (x + .5, y + .2 * i, .12), .055, b[i % 3], seg=6) for i in range(n)]
    tegak(-4.2, 1.1, 3); datar(-2.3, .85, 5); tegak(-.9, 1.1, 5); tegak(-4.2, -1.2, 1); datar(-2.3, -1.2, 1); tegak(-.9, -1.2, 3); [antara((1.4 + random.uniform(-.2, 1.6), -1.6 + .32 * i, .12 + .02 * (i % 2)), (2.7 + random.uniform(-.2, 1.2), -1.3 + .3 * i + random.uniform(-.4, .4), .14), .055, b[i % 3], seg=6) for i in range(9)]
    for i in range(12): kubus((.3, 3.6, .07), (4.95 + .33 * i, 1.0, .05), b[i % 3], .02); [antara((4.95 + .33 * i, 1.0 + d, .1), (5.28 + .33 * i, 1.0 + d, .1), .03, mat('tali bilah', '#5a3a22', .8)) for d in (-1.2, 1.2)]
    _meja_studio('#a9794b', '#7a5230'); kamera((-.1, -9.1, 8.0), (-.1, .2, 0), 40); return dict(terang=.1)
def m11l_buku_angka():
    """Buku tua berisi baris-baris angka, lilin, dan pena bulu."""
    random.seed(3); p = mat('kertas tua', '#efe2bf', .9, ragam=.15, gelap='#ddcb9c'); z = lambda x: .32 * (1 - (abs(x) / 3.1) ** 2.2) ** .5 * .8 + .1 if abs(x) < 3.1 else .1
    with Kumpul() as g:
        kubus((6.5, 4.5, .1), (0, 0, .05), mat('sampul', '#6b2f26', .6), .03)
        for s in (-1, 1): lembar(lambda u, v, s=s: (s * (.03 + 3.05 * u), -2.1 + 4.2 * v, z(.35 + 2.7 * u) - .22 * max(0, 1 - u * 6)), 30, 2, p, tebal=.02)
        t = mat('tinta', '#3b3027', .8)
        for s in (-1, 1):
            for j in range(10): [teks(random.choice('0123456789'), .27, (s * 1.62 - 1.05 + .235 * i, 1.7 - .37 * j, z(.35 + 2.7 * abs(s * 1.62 - 1.05 + .235 * i) / 3.08) + .035), t, (0, 0, 0), .002, huruf='') for i in range(10)]
    induk(g.isi, (-.6, 0, 0), (0, 0, .06)); m = mat('bulu', '#f4f1ea', .8); lembar(lambda u, v: (3.6 + 2.6 * u, -1.7 + 2.0 * u + (v - .5) * .75 * sin(pi * min(1, u * 1.05 + .02)) ** .7, .15 + .9 * u ** 1.5), 40, 6, m, tebal=.01); pipa([(3.1, -2.1, .1), (4.4, -1.1, .3), (6.2, .3, 1.05)], .035, m)
    bubut([(0, 0), (.55, 0), (.62, .1), (.6, .6), (.35, .8), (.4, .92), (.28, .92), (.25, .8), (0, .75)], mat('botol tinta', '#24324f', .1, lapis=1), (4.7, 1.9, 0)); bubut([(0, 0), (.62, 0), (.7, .1), (.2, .16), (.2, .3), (0, .3)], mat('kuningan', '#c9983f', .28, logam=1), (-5.4, 1.4, 0)); silinder(.24, 1.5, (-5.4, 1.4, .3), mat('lilin', '#f7ecd2', .5, sss=.6), .05); bola(.12, (-5.4, 1.4, 2.0), pijar('api', '#ffb04a', 12), (1, 1, 2)); titik((-5.4, 1.2, 2.3), 60, '#ffab52', .1)
    _meja_studio('#8c623c', '#5f3f25'); kamera((0, -8.6, 7.4), (-.1, .1, 0), 40); return dict(terang=.05)

# ---------- pelajaran 8: piring pecah dan kincir air ----------
def _pecahan(r, a0, a1, benih, dalam=.35):
    """Garis tepi pecahan piring: busur tepi asli lalu retakan bergerigi."""
    q = random.Random(benih); n = 70; B = [(r * cos(a0 + (a1 - a0) * i / n), r * sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]; k = 13
    return B + [((r * (dalam + .5 * abs(2 * i / k - 1) ** 2.2) + r * q.uniform(-.07, .07)) * cos(a1 + (a0 - a1) * i / k), (r * (dalam + .5 * abs(2 * i / k - 1) ** 2.2) + r * q.uniform(-.07, .07)) * sin(a1 + (a0 - a1) * i / k)) for i in range(1, k)]
def _piring(r, a0, a1, benih, s=1):
    P = _pecahan(r, a0, a1, benih); t = .035 * r * s; lempeng(P, t, mat('keramik', '#f2ecdf', .3, lapis=.7, ragam=.12, gelap='#ddd2bb', frek2=.6), (0, 0, t / 2), tumpul=t * .25); b = mat('hiasan', '#2f5fae', .35, lapis=.6)
    for q, l in ((.93, .012), (.80, .008)): pipa([(r * q * cos(a0 + .05 + (a1 - a0 - .1) * i / 60), r * q * sin(a0 + .05 + (a1 - a0 - .1) * i / 60), t) for i in range(61)], r * l, b, False, 'POLY')
    n = int((a1 - a0) / .19)
    for i in range(1, n): a = a0 + (a1 - a0) * i / n; bola(r * .032, (r * .865 * cos(a), r * .865 * sin(a), t), b, (1.6, .8, .2), 20, (0, 0, a + (.7 if i % 2 else -.7)))
def m11l_piring():
    """Pecahan piring keramik di lokasi penggalian, dengan kuas dan penggaris."""
    with Kumpul() as g: _piring(3.6, rad(195), rad(330), 5)
    induk(g.isi, (-.2, 2.2, .05), (.05, .02, .15))
    for x, y, r, a, b, z in ((-5.4, .6, 1.5, .4, 1.5, 9), (4.9, 1.9, 1.3, 2.4, 3.5, 12), (5.4, -1.0, 1.1, 4.4, 5.6, 15)):
        with Kumpul() as g: _piring(r * 1.6, a, b, z)
        induk(g.isi, (x - r * .9 * cos((a + b) / 2), y - r * .9 * sin((a + b) / 2), .04))
    antara((-6.8, -2.4, .3), (-3.9, -1.5, .22), .16, kayu('gagang', '#d99a4e', '#a3692e', 1, 'X')); antara((-3.9, -1.5, .22), (-3.5, -1.38, .2), .2, mat('cincin kuas', '#c9ced8', .25, logam=1)); [antara((-3.5, -1.38, .2), (-2.75 + random.uniform(-.1, .1), -1.15 + random.uniform(-.24, .24), .06 + random.uniform(0, .2)), .02, mat('bulu kuas', '#6b4a2e', .9), .008) for _ in range(140)]
    for i in range(10): kubus((.5, .42, .06), (1.6 + .5 * i * cos(.1), -2.55 + .5 * i * sin(.1), .05), mat('skala' + str(i % 2), ('#20242e', '#fbfaf5')[i % 2], .6), .01, (0, 0, .1))
    random.seed(9); [bola(random.uniform(.05, .2), (x, y, .03), mat('kerikil', '#a08660', .9, ragam=.3), (1.3, 1, .7), 16, goyang=.2) for x, y in [(random.uniform(-8, 8), random.uniform(-3, 6)) for _ in range(150)] if (abs(x + .2) > 4 or not -2.2 < y < 2.4) and not (x > 1 and y < -1.6) and (abs(x) < 3 or y > 3.4)]
    kubus((60, 40, .4), (0, 6, -.2), mat('tanah gali', '#b08d5f', .95, benjol=.6, frek=9, jarak=.06, ragam=.4, gelap='#8d6c44'), .02); langit([(-1, '#c9b48e'), (0, '#fff0d9'), (1, '#a9c8ee')], .6); matahari((.7, .3, -.65), 3.2, '#ffe8c4', 2); kamera((.1, -8.2, 7.9), (.05, .1, 0), 41); return dict(terang=.1)
def m11l_piring_atas():
    """Pecahan piring di tanah galian dari atas, 360 x 300: tepi aslinya bagian lingkaran berjari-jari 125 berpusat (180, 140), dari 200 sampai 340 derajat."""
    kubus((38, 32, .4), (0, 0, -.25), mat('tanah gali', '#c9a878', .95, benjol=.6, frek=3, jarak=.06, ragam=.35, gelap='#b08d5f', frek2=.6), 0)
    with Kumpul() as g: _piring(12.5, rad(200), rad(340), 5)
    induk(g.isi, (0, 1.0, 0)); return _atas(tembus=False)
def _roda_air(r, t=1.1):
    """Roda kincir air di bidang xz dengan pusat (0, 0) dan ujung sudu berjari-jari r."""
    k, d = kayu('kincir', '#a8703f', '#6b4123', 2.7 / r, 'X'), kayu('sudu', '#8f5f36', '#5a3a22', 2.7 / r, 'Y'); u = r / 2.7
    for y in (-t / 2 * u, t / 2 * u):
        for q in (.9, .72): pipa([(r * q * cos(2 * pi * i / 64), y, r * q * sin(2 * pi * i / 64)) for i in range(64)], .1 * u, k, True, 'POLY')
        for i in range(8): a = pi * i / 4 + .2; antara((0, y, 0), (r * .9 * cos(a), y, r * .9 * sin(a)), .08 * u, k)
    for i in range(16): a = 2 * pi * i / 16 + .1; kubus((.75 * u, 1.15 * u, .07 * u), ((r - .375 * u) * cos(a), 0, (r - .375 * u) * sin(a)), d, .02 * u, (0, -a, 0))
    cakram(0, -t / 2 * u - .1 * u, 0, .3 * u, (t + .2) * u, mat('poros', '#3a3e48', .5), .04 * u)
def m11l_kincir():
    """Kincir air dari kayu di tepi sungai kecil; sebagian rodanya terendam."""
    z = 2.1; k = kayu('rangka kincir', '#a8703f', '#6b4123', 1, 'X')
    with Kumpul() as g: _roda_air(2.8)
    induk(g.isi, (0, 0, z)); antara((0, -1.3, z), (0, 1.8, z), .12, mat('poros', '#3a3e48', .5)); [kubus((.35, .3, 2.6), (x, -1.15, 1.0), k, .03, (0, q, 0)) for x, q in ((-.55, .4), (.55, -.4))]
    rumah(1.9, 5.0, .1, 6.4, 4.4, 3.2); lembar(lambda u, v: (-20 + 40 * u, -5.5 + 7.2 * v, .05 * noise.noise(Vector((40 * u * 1.4, 7 * v * 2, 0)))), 420, 90, mat('sungai', '#3d9cc4', .1, lapis=.6, ragam=.25, gelap='#2b7fa6', frek=1))
    kubus((120, 60, .5), (0, 31.6, -.05), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), .1); [bola(random.uniform(.18, .42), (x + random.uniform(-.2, .2), 1.55 + random.uniform(-.15, .15), .12), mat('batu sungai', '#b9b3a8', .85, ragam=.3), (1.3, 1, .7), 20, goyang=.15) for x in [-10 + .55 * i for i in range(37)]]
    pohon(-6.4, 5.4, .2, 1.5); pohon(8.2, 6.2, .2, 1.6); _belakang(16); _siang((.5, .7, -.75), 3.2); kamera((-.3, -12.6, 3.7), (.1, .4, 2.3), 38); return dict(terang=.1)
def m11l_roda_air():
    """Roda kincir dari samping untuk alat, 220 x 220; ujung sudunya berjari-jari 100 dan pusatnya di tengah."""
    _roda_air(10); return _selesai(22, 0)
def m11l_sungai_samping():
    """Sungai dari samping, 360 x 260: permukaan airnya di y = 190. Kincirnya dipasang oleh alat."""
    z = _di(0, 190, 260)[1]; kubus((60, 14, 20), (0, 9, z - 10), mat('air samping', '#3f93b8', .25, lapis=.6, ragam=.3, gelap='#2f7ea3', frek=.35), 0); kubus((60, .2, 1.4), (0, 16.2, z + .5), mat('tebing sungai', '#a08660', .95, benjol=.6, frek=3, ragam=.4), 0)
    kubus((80, 60, .4), (0, 46, z + 1.1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); [pohon(x, 22 + (x * 3) % 5, z + 1.2, 2.6 + .3 * (x % 3)) for x in (-17, -11, 10, 16)]; [cemara(x, 40 + x % 4, z + 1.2, 11) for x in range(-24, 26, 5)]
    langit([(-1, '#8fb4c9'), (0, '#d8ecfa'), (.2, '#b5d9f5'), (1, '#6fb0ea')], 1); matahari((.45, .6, -.8), 2.6, '#fff0da', 3); kamera_datar(36, 3); return dict(terang=.1)
# ---------- pelajaran 9: taplak di meja bundar ----------
Q4 = [rad(q) for q in (205, 318, 28, 118)]
def _meja_bundar(r, z=0, a='#c98d55', b='#8f5f36'): silinder(r, .05 * r, (0, 0, z - .05 * r), kayu('meja bundar', a, b, 3 / r, 'X', .4, .4), .02 * r, seg=128)
def m11l_taplak():
    """Meja bundar dengan taplak segi empat yang keempat ujungnya tepat di tepi meja."""
    _meja_bundar(4.1, 2.6); silinder(.42, 2.4, (0, 0, 0), kayu('kaki', '#a8703f', '#6b4123', 1, 'Z')); silinder(1.7, .16, (0, 0, 0), kayu('alas kaki', '#a8703f', '#6b4123', 1, 'X'), .05); lempeng([(4.0 * cos(a), 4.0 * sin(a)) for a in Q4], .03, mat('taplak', '#2f7fc0', .85, benjol=.15, frek=60), (0, 0, 2.62), tumpul=.005)
    lempeng([(3.5 * cos(a), 3.5 * sin(a)) for a in Q4], .03, mat('taplak dalam', '#eaf2f8', .85, benjol=.15, frek=60), (0, 0, 2.64), tumpul=.005); bubut([(0, 0), (.5, 0), (.62, .4), (.42, .95), (.3, 1.1), (.36, 1.2), (.28, 1.2), (.24, 1.1), (0, .9)], mat('vas', '#f0b429', .3, lapis=.8), (.1, .3, 2.66))
    for i, (x, y, z, w) in enumerate(((0, .2, 1.1, '#d9493a'), (.45, .5, .8, '#e88fb0'), (-.4, .45, .85, '#f6ead2'), (.15, .75, .95, '#d9493a'))): antara((.1, .3, 3.7), (x + .1, y, 3.75 + z), .025, mat('tangkai', '#4c9a48', .7)); bola(.24, (x + .1, y, 3.75 + z), mat('bunga' + w, w, .7), goyang=.25, frek=4)
    for i, a in enumerate((rad(250), rad(-10), rad(170))): _kursi(5.6 * cos(a), 5.6 * sin(a), 0, a - pi / 2, '#8f5f36', 3.0)
    kubus((60, 40, .2), (0, 6, -.1), mat('lantai', '#d9cdbb', .7, benjol=.1, frek=6), 0); kubus((60, .3, 30), (0, 11, 10), mat('dinding', '#dfe9e6', .95), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 13), 1500, 4, '#fff0d8', (0, 0, 2)); kamera((.2, -10.6, 11.6), (.1, .1, 2.3), 40); return dict(terang=.1)
def m11l_meja_atas():
    """Meja bundar dari atas, 360 x 300: pusatnya (180, 150), jari-jarinya 120."""
    _meja_bundar(12, 0, '#dcae78', '#bf8a55'); return _atas()

# ---------- pelajaran 5: satelit ----------
def _bumi(x, z, r):
    """Bumi berjari-jari r dari bumi(), tetapi awannya selapis tipis dari derau, bukan gumpalan."""
    with Kumpul() as g: bumi(x, z, r / 1.02)
    for o in g.isi:
        if o.active_material.name.startswith('awan'): bpy.data.objects.remove(o)
    m = mat('awan tipis', '#ffffff', .95); n, l = m.node_tree.nodes, m.node_tree.links; t = kit._tekstur(n, l, 2.1 / r, 9, (1, 1, 2.1), False, .9); j = kit._jenjang(n, [(.5, '#000000'), (.68, '#ffffff')])
    l.new(t.outputs['Fac'], j.inputs[0]); l.new(j.outputs[0], n['Principled BSDF'].inputs['Alpha']); bola(r * 1.012, (x, 0, z), m, seg=128)
def _satelit(s=1):
    b, p, e = mat('badan satelit', '#e6ebf1', .3, logam=.3, lapis=.5), mat('sel surya', '#1d3f8f', .15, lapis=1), mat('emas', '#d9a63a', .3, logam=1); kubus((1.1, 1.1, 1.3), (0, 0, 0), e, .06); kubus((1.14, 1.14, .3), (0, 0, .3), b, .04)
    for q in (-1, 1): antara((0, .5 * q, 0), (0, .9 * q, 0), .06, b); kubus((.9, 2.7, .06), (0, 2.25 * q, 0), p, .01); [kubus((.92, .03, .07), (0, (1.1 + .55 * i) * q, 0), b, 0) for i in range(5)]
    bubut([(0, 0), (.3, .05), (.6, .25), (.62, .27), (.3, .1), (0, .05)], b, (-.65, 0, 0), rot=(0, -pi / 2, 0)); antara((-.65, 0, 0), (-1.15, 0, 0), .03, b)
def m11l_satelit():
    """Satelit di atas Bumi (ilustrasi, ukurannya tidak sebanding)."""
    _bumi(-3.5, 0, 3.15)
    with Kumpul() as g: _satelit()
    induk(g.isi, (3.95, -1.2, 1.2), (.5, .25, .5), .78); bintang(500, 200, .32, 3); langit([(-1, '#04060f'), (1, '#0a1024')], .35); matahari((-.55, .75, -.35), 4.5, '#fff6e8', .6); kamera((0, -14, .8), (.4, 0, .2), 38); return dict(terang=.1)
def m11l_bumi():
    """Bumi untuk alat, 160 x 160; jari-jarinya 70 dan pusatnya di tengah."""
    _bumi(0, 0, 7); return _selesai(16, 0)
def m11l_satelit_kecil():
    """Satelit untuk alat, 60 x 60, antenanya menghadap ke kiri."""
    with Kumpul() as g: _satelit(1)
    induk(g.isi, (.1, 0, 0), (1.15, 0, 0), .72); return _selesai(6, 0)

# ---------- pelajaran 6: bingkai jam ----------
def _tangensial(r, sudut):
    """Titik sudut segi empat yang keempat sisinya menyinggung lingkaran berjari-jari r di arah `sudut`."""
    T = []; n = len(sudut)
    for i in range(n): a, b = sudut[i], sudut[(i + 1) % n]; d = ((b - a) % (2 * pi)) / 2; T.append((r / cos(d) * cos(a + d), r / cos(d) * sin(a + d)))
    return T
def m11l_bingkai():
    """Jam bundar di dalam bingkai kayu segi empat; jamnya menyentuh keempat sisi bingkai."""
    S = [rad(q) for q in (12, 98, 200, 288)]; r = 2.3; D, L = _tangensial(r * 1.1, S), _tangensial(r * 1.1 + .42, S); o = lempeng(L, .55, kayu('bingkai', '#b97a45', '#7a4b28', 1, 'X', .4, .4), (0, 0, 3.4), (pi / 2, 0, 0), (D,), .05); lempeng(D, .06, mat('alas bingkai', '#efe4cf', .9), (0, .2, 3.4), (pi / 2, 0, 0), tumpul=.01); _muka_jam(0, 3.4, r, .1, (10, 9))
    kubus((60, .4, 30), (0, .6, 8), mat('dinding', '#5f8f88', .9, benjol=.05, frek=30), 0); kubus((7.5, 1.5, .22), (0, -.2, -.35), kayu('rak', '#d9a566', '#a5743f', 1, 'X'), .04); [buku((-2.6 + .36 * i, -.15, -.24), (.9, .3, 1.2), w, 0) for i, w in ()]
    for i, (w, h) in enumerate((('#d9493a', .55), ('#2f62d9', .5), ('#f0b429', .45))): kubus((1.7 - .1 * i, 1.0, .2), (-2.2 + .05 * i, -.25, -.13 + .21 * i), mat('buku' + w, w, .5, lapis=.3), .03, (0, 0, .06 * (-1) ** i))
    bubut([(0, 0), (.4, 0), (.5, .5), (.46, .5), (.38, .1), (0, .1)], mat('pot', '#e9e2d3', .6), (2.4, -.25, -.24)); random.seed(2); [lembar(lambda u, v, a=a, h=h: (2.4 + cos(a) * u * .8, -.25 + sin(a) * u * .5, .2 + h * u - .5 * u * u + (v - .5) * .02), 12, 1, mat('daun pot', '#4c9a48', .6), tebal=.05) for a, h in [(random.uniform(0, 6.28), random.uniform(.8, 1.7)) for _ in range(16)]]
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -8, 9), 1300, 3, '#fff0d8', (0, 0, 3)); kamera((.4, -12.5, 3.6), (.05, 0, 3.05), 29); return dict(terang=.1)
def m11l_jam():
    """Jam bundar untuk alat, 200 x 200; tepi luarnya berjari-jari 90 dan pusatnya di tengah."""
    _muka_jam(0, 0, 9 / 1.1, 0, (10, 9)); return _selesai(20, 0)

# ---------- pelajaran 7: ban berjalan ----------
def _rol(x, y, z, r, t, m): cakram(x, y, z, r, t, m, .06); cakram(x, y - .04, z, r * .82, t, mat('muka rol', '#dfe4ec', .35, logam=.6), .03); [cakram(x + r * .5 * cos(a), y - .06, z + r * .5 * sin(a), r * .17, t, mat('lubang rol', '#4a5468', .6), .01) for a in [2 * pi * i / 5 + .3 for i in range(5)]]; cakram(x, y - .1, z, r * .16, t, mat('poros rol', '#39435a', .4), .01)
def _sabuk(p, R, q, r, w, y, m, t=.1):
    """Sabuk lurus mengelilingi dua rol di (x, z) p dan q."""
    d = Vector((q[0] - p[0], q[1] - p[1])); L = d.length; a = math.atan2(d.y, d.x); f = math.acos((R - r) / L); T = [(p[0] + (R + t / 2) * cos(b), p[1] + (R + t / 2) * sin(b)) for b in [a + f + (2 * pi - 2 * f) * i / 48 for i in range(49)]] + [(q[0] + (r + t / 2) * cos(b), q[1] + (r + t / 2) * sin(b)) for b in [a - f + 2 * f * i / 48 for i in range(49)]]
    n = len(T); o = jala('sabuk', [(x, y + s * w / 2, z) for s in (-1, 1) for x, z in T], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m); k = o.modifiers.new('t', 'SOLIDIFY'); k.thickness = t; k.offset = 0; return a, f
def _pekerja(x, y, z, s, arah, sendi, helm='#f0b429', **k):
    """Tokoh memakai helm proyek; wajahnya tetap terlihat."""
    with Kumpul() as g:
        orang(sendi, **k); kx, kz = sendi['leher'][0] - .02, sendi['leher'][1] + .98; m = mat('helm proyek', helm, .3, lapis=.7)
        bubut([(.84, 0), (.84, .04), (.75, .07)] + [(.74 * cos(q), .07 + .68 * sin(q)) for q in [pi / 2 * i / 20 for i in range(1, 20)]] + [(0, .75)], m, (kx, 0, kz)); bola(.5, (kx + .55, 0, kz + .02), m, (.95, 1.1, .07))
        pipa([(kx + .75 * cos(q), 0, kz + .07 + .70 * sin(q)) for q in [pi * i / 24 for i in range(2, 23)]], .06, m)
    induk(g.isi, (x, y, z + 2.38 * s), (0, 0, arah), s)
def m11l_ban():
    """Ban berjalan di gudang dengan dua rol yang ukurannya berbeda, membawa kardus naik."""
    p, R, q, r = (-3.6, 1.75), 1.25, (3.7, 2.35), .65; b = mat('rol', '#8d95a5', .4, logam=.7)
    for (x, z), u in ((p, R), (q, r)): _rol(x, 0, z, u, 2.2, b); [kubus((.35, .16, z), (x, s * 1.3, z / 2), mat('rangka', '#f0b429', .45, lapis=.4), .03) for s in (-1, 1) if s > 0]; kubus((1.7, 2.9, .14), (x, 0, .07), mat('rangka', '#f0b429', .45, lapis=.4), .03)
    a, f = _sabuk(p, R, q, r, 2.1, 0, mat('sabuk', '#2b3040', .8, benjol=.2, frek=30)); A = Vector((p[0] + (R + .1) * cos(a + f), 0, p[1] + (R + .1) * sin(a + f))); B = Vector((q[0] + (r + .1) * cos(a + f), 0, q[1] + (r + .1) * sin(a + f))); d = B - A; k = math.atan2(d.z, d.x); m = mat('kardus', '#c99860', .85, benjol=.1, frek=20)
    for t, s in ((.14, 1.0), (.47, 1.3), (.82, .85)): c = A + d * t + Vector((-sin(k), 0, cos(k))) * (s / 2 + .01); kubus((s * 1.15, s * 1.1, s), tuple(c), m, .03, (0, -k, 0)); kubus((s * 1.16, s * .16, s * 1.01), tuple(c), mat('selotip', '#e9d6ae', .4, lapis=.4), .01, (0, -k, 0))
    _pekerja(6.0, .5, 0, .42, pi, dict(leher=(.05, 2.0), siku=((.6, 1.3), (.6, 1.2)), tangan=((1.3, 1.5), (1.35, 1.4)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#2f62d9')
    kubus((60, 40, .2), (0, 6, -.1), mat('lantai gudang', '#c5cad3', .55, benjol=.1, frek=8), 0); kubus((60, .3, 30), (0, 9, 10), mat('dinding gudang', '#e6ebf1', .9), 0)
    for x in (-8, -2.5, 3, 8.5):
        for z in (.1, 2.4, 4.7): kubus((4.8, 1.8, .1), (x, 7.6, z), mat('rak gudang', '#2f62d9', .5), .02); [kubus((1.2, 1.3, h), (x - 1.6 + 1.5 * i, 7.5, z + .05 + h / 2), m, .03) for i, h in enumerate((1.3, 1.0, 1.5))]
    langit([(-1, '#b9c4d6'), (0, '#f4f7ff'), (1, '#ffffff')], .7); lampu((-6, -8, 11), 1400, 5, '#fff4e2', (0, 0, 2)); kamera((.5, -13, 3.6), (.55, 0, 2.05), 34); return dict(terang=.1)
def m11l_rol():
    """Rol untuk alat, 100 x 100; jari-jarinya 45. Diperbesar atau diputar oleh alat."""
    _rol(0, 0, 0, 4.5, 1, mat('rol', '#8d95a5', .4, logam=.7)); return _selesai(10, 0)

# ---------- pelajaran 11: menara sinyal ----------
def _menara(x, y, z, t, w='#d9493a'):
    a, b = mat('menara merah', w, .5), mat('menara putih', '#f4f4f0', .5); n = 7; l = lambda q: .75 * (1 - .8 * q)
    P = [[(x + sx * l(i / n), y + sy * l(i / n), z + t * i / n) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n + 1)]
    for i in range(n):
        m = (a, b)[i % 2]
        for k in range(4): antara(P[i][k], P[i + 1][k], .05, m); antara(P[i][k], P[i + 1][(k + 1) % 4], .03, m); antara(P[i][k], P[i][(k + 1) % 4], .03, m)
    for q in range(3): u = 2 * pi * q / 3 + .4; kubus((.14, .3, .9), (x + .42 * cos(u), y + .42 * sin(u), z + t * .93), b, .04, (0, 0, u))
    antara((x, y, z + t), (x, y, z + t + .8), .03, b); bola(.09, (x, y, z + t + .85), pijar('lampu menara', '#ff4b3a', 4))
def m11l_menara():
    """Menara sinyal di bukit kecil, dikelilingi tiga kampung."""
    kubus((200, 200, .2), (0, 60, -.1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=.6), 0); bola(4.5, (0, 4, -2.6), mat('bukit', '#7fb05a', .95, ragam=.3, gelap='#649645', frek=1), (1.5, 1.2, .85)); _menara(0, 4, 1.15, 5.6)
    w = ['#c25d3c', '#8a4f7d', '#3f74a6', '#b5762e']; random.seed(12)
    for cx, cy in ((-9.5, 3), (8.8, 1.2), (10.5, 15)):
        for i in range(5): x, y = cx + random.uniform(-2.2, 2.2), cy + 2.0 * i - 3; s = random.uniform(.42, .52); g = Kumpul(); g.__enter__(); rumah(0, 0, 0, 5, 4, 2.6, atap=w[i % 4]); g.__exit__(); induk(g.isi, (x, y, 0), (0, 0, random.uniform(-.5, .5)), s)
        [pohon(cx + random.uniform(-3.4, 3.4), cy + random.uniform(-4, 6), 0, random.uniform(.6, .9)) for _ in range(5)]
    [cemara(x, 40 + (x % 5), 0, 6) for x in range(-40, 42, 4)]; _siang((.5, .6, -.75), 3.2); kamera((0, -15, 8.4), (0, 4.5, 2.9), 32); return dict(terang=.1)
def _rumah_atas(x, y, w, s=1, putar=0):
    with Kumpul() as g: [jala('atap', [(-1, 0, .9), (1, 0, .9), (1.05, q * .8, 0), (-1.05, q * .8, 0)], [(0, 1, 2, 3) if q < 0 else (3, 2, 1, 0)], mat('atap' + w, w, .7, ragam=.2), halus=False) for q in (-1, 1)]
    induk(g.isi, (x, y, .05), (0, 0, putar), s)
def m11l_peta_atas():
    """Padang dari atas untuk peta koordinat, 360 x 320. Kampung di sekitar (-3, 4), (5, 2), dan (1, -4) dengan 1 km = 20 satuan dan titik asal (180, 160)."""
    kubus((38, 34, .2), (0, 0, -.2), mat('padang peta', '#b9d79a', .95, ragam=.3, gelap='#a3c884', frek=1.2), 0); pipa([(-19, -9, -.08), (-10, -11.5, -.08), (-6, -4, -.08), (-12, 3, -.08), (-10, 11, -.08), (-14, 18, -.08)], .55, mat('sungai peta', '#7fbfe0', .3, lapis=.5))
    random.seed(5); [_rumah_atas(2 * a + dx, 2 * b + dy, w, .62, p) for a, b in ((-3, 4), (5, 2), (1, -4)) for dx, dy, w, p in ((-1.2, .9, '#c25d3c', .2), (1.2, 1.0, '#a8573c', -.3), (1.1, -1.0, '#c9714d', .1), (-1.2, -1.0, '#b5603f', -.15))]
    d = mat('daun peta', '#6ba656', .85, benjol=.6, frek=4, ragam=.4)
    for _ in range(46):
        x, y = random.uniform(-17.5, 17.5), random.uniform(-15.5, 15.5)
        if min(math.dist((x, y), q) for q in ((-6, 8), (10, 4), (2, -8))) > 3: bola(random.uniform(.35, .7), (x, y, .2), d, seg=24, goyang=.25)
    return _atas(tembus=False)

# ---------- pelajaran 12: mesin bor ----------
def m11l_bor():
    """Mata bor di atas pelat logam yang sudah punya beberapa lubang bundar."""
    m = mat('pelat', '#aeb8c6', .32, logam=.9, benjol=.05, frek=60); L = [lingkar(x, y, r, n=64) for x, y, r in ((-3.1, .5, 1.15), (3.3, .9, .7), (3.4, -1.0, .45), (-.9, -1.3, .4), (5.1, 0, .35))]; lempeng([(-6, -2.3), (6, -2.3), (6, 2.6), (-6, 2.6)], .34, m, (0, 0, .5), (0, 0, 0), L, .03); b = mat('baja bor', '#d5dae2', .18, logam=1)
    z0 = .68; antara((.5, .5, z0 - .03), (.5, .5, z0 + .3), .04, b, .38); [pipa([(.5 + .36 * cos(q + 5.5 * t), .5 + .36 * sin(q + 5.5 * t), z0 + .3 + 2.0 * t) for t in [i / 40 for i in range(41)]], .11, b, jenis='POLY') for q in (0, pi)]; antara((.5, .5, z0 + .2), (.5, .5, z0 + 2.4), .24, b); bubut([(0, 0), (.42, 0), (.62, .35), (.62, 1.0), (.8, 1.1), (.8, 1.9), (0, 1.9)], mat('kepala bor', '#39435a', .35, logam=.6), (.5, .5, z0 + 2.2)); kubus((2.6, 2.4, 3), (.5, .7, z0 + 5.4), mat('badan mesin', '#2f8f8a', .4, lapis=.6), .2)
    random.seed(1); [pipa([(x + .1 * cos(t) * (1 + t * .05), y + .1 * sin(t), .7 + .02 * t) for t in [i * .6 for i in range(12)]], .018, b, jenis='POLY') for x, y in [(.5 + random.uniform(-1.4, 1.4), .3 + random.uniform(-1, .8)) for _ in range(18)]]
    kubus((40, 30, .3), (0, 4, -.05), mat('meja mesin', '#59637a', .5, logam=.5), .02); [kubus((40, .3, .1), (0, y, .1), mat('alur', '#39435a', .6), 0) for y in (-4, 4.4)]; langit([(-1, '#9aa6bb'), (0, '#eef2f8'), (1, '#ffffff')], .7); lampu((-6, -6, 9), 900, 3, '#fff4e2', (0, 0, 1)); kamera((.4, -9.2, 6.2), (.2, .2, 1.0), 42); return dict(terang=.05)
def m11l_pelat_atas():
    """Pelat logam dari atas, 360 x 320, untuk bidang koordinat."""
    kubus((36.6, 32.6, .3), (0, 0, -.3), mat('pelat', '#c9d1dc', .5, logam=.2), 0); [silinder(.5, .2, (x, y, -.15), mat('baut', '#7c8798', .3, logam=.8), .08, seg=6) for x in (-16.4, 16.4) for y in (-14.4, 14.4)]; return _atas()

# ---------- pelajaran 2: karang di laut ----------
def _karang(r, n, benih, s=1):
    q = random.Random(benih); [bola(q.uniform(.12, .3) * s, (r * q.random() ** .5 * cos(a), r * q.random() ** .5 * sin(a), q.uniform(-.05, .1) * s), mat('karang', '#8d7a63', .9, benjol=.6, frek=5, ragam=.5), (1.3, 1, .8), 24, goyang=.35) for a in [q.uniform(0, 2 * pi) for _ in range(n)]]
def _laut(l=300, n=420): lembar(lambda u, v: (-l / 2 + l * u, -24 + l * v * .8, .07 * noise.noise(Vector(((-l / 2 + l * u) * .7, (-24 + l * v * .8) * 1.1, 0)))), n, n, mat('laut', '#2f8db5', .12, lapis=.6, ragam=.25, gelap='#2577a0', frek=.4))
def m11l_karang():
    """Kapal melintas di dekat gugusan karang yang ditandai pelampung melingkar."""
    _laut(120); lembar(lambda u, v: (-2.4 + 3.3 * v * cos(2 * pi * u), 4 + 3.3 * v * sin(2 * pi * u), .09), 64, 4, mat('laut dangkal', '#6cc5c1', .15, lapis=.5, alfa=.55))
    with Kumpul() as g: _karang(1.9, 34, 3, 1.6)
    induk(g.isi, (-2.4, 4, .12))
    for i in range(12): a = 2 * pi * i / 12; x, y = -2.4 + 4.2 * cos(a), 4 + 4.2 * sin(a); bubut([(0, -.1), (.3, -.05), (.34, .12), (.1, .5), (.05, .7), (0, .7)], mat('pelampung', '#e8562c', .4, lapis=.5), (x, y, .05), seg=32)
    _perahu(3.6, -.6, .32, 4.2, 1.35, '#2f62d9', 0); kubus((1.3, .9, .7), (3.3, -.7, .85), mat('kabin kapal', '#f7f4ea', .5), .08, (0, 0, .32)); kubus((1.32, .5, .3), (3.3, -.7, .95), mat('kaca kapal', '#26394f', .1, lapis=1), .04, (0, 0, .32)); antara((3.1, -.75, 1.2), (3.1, -.75, 2.2), .04, mat('tiang kapal', '#ffffff', .5))
    [lembar(lambda u, v, k=k: (-60 + 130 * u, 70 + 8 * k + v * 4, -1 + v * (3 + 4 * k) * max(.05, .45 + .6 * noise.noise(Vector((u * 5 + k * 5, k, 0))))), 160, 3, mat(f'pulau {k}', w, .95)) for k, w in enumerate(('#7fa89a', '#a9c3c6'))]; _siang((-.4, .65, -.7), 3.3); kamera((0, -11.5, 6.8), (.2, 2.2, .3), 38); return dict(terang=.1)
def m11l_laut_atas():
    """Laut dari atas, 360 x 320, dengan karang di tengah (180, 160)."""
    kubus((38, 34, .2), (0, 0, -.5), mat('laut peta', '#7cc3df', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.25, gelap='#62b0d2'), 0); [silinder(r, .02, (0, 0, -.4 + .03 * i), mat(f'dangkal {i}', w, .4, lapis=.4), .005) for i, (r, w) in enumerate(((5.2, '#9ad6e2'), (3.6, '#b4e2df')))]
    _karang(2.4, 30, 3, 2.4); return _atas(tembus=False)
def m11l_kapal_atas():
    """Kapal dari atas, 60 x 30, haluannya ke kanan."""
    lempeng([(-2.6, -.95), (.8, -1.05), (2.0, -.6), (2.8, 0), (2.0, .6), (.8, 1.05), (-2.6, .95)], .5, mat('lambung kapal', '#2f62d9', .4, lapis=.5), tumpul=.1); lempeng([(-2.4, -.72), (.8, -.8), (1.8, -.42), (2.3, 0), (1.8, .42), (.8, .8), (-2.4, .72)], .5, kayu('geladak', '#e0b47c', '#b3834c', 1, 'X'), (0, 0, .06), tumpul=.03); kubus((1.5, 1.1, .6), (-.7, 0, .5), mat('kabin', '#fbfaf5', .5), .1); kubus((.25, .9, .3), (.1, 0, .72), mat('kaca', '#26394f', .1, lapis=1), .04); return _atas(6)

# ---------- pelajaran 14: lontar martil ----------
def _rumput_bundar(x0, x1, y0, y1, n, r, pusat, h, pudar, lebar=.016):
    """Helai rumput yang tidak tumbuh di dalam lingkaran berjari-jari r, dan makin jarang di jarak pudar[0] sampai pudar[1] dari pusatnya."""
    o = rumput(x0, x1, y0, y1, n, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), h, lebar=lebar); V = o.data.vertices
    for i in range(0, len(V), 5):
        d = math.hypot(V[i].co.x - pusat[0], V[i].co.y - pusat[1])
        if d < r or random.random() > (pudar[1] - d) / (pudar[1] - pudar[0]):
            for j in range(5): V[i + j].co.z -= 3
    return o
def m11l_martil():
    """Atlet memutar martil di lingkaran lempar; talinya lurus menjauhi pusat."""
    _padang(); _rumput_bundar(-13, 13, -8, 15, 20000, 2.66, (-.6, 0), (.05, .12), (7, 14)); silinder(2.5, .08, (-.6, 0, 0), mat('lantai lempar', '#c5c9d1', .85, benjol=.15, frek=12), .02); pipa([(-.6 + 2.55 * cos(2 * pi * i / 90), 2.55 * sin(2 * pi * i / 90), .08) for i in range(90)], .06, mat('tepi putih', '#ffffff', .5), True, 'POLY')
    _anak(-.6, 0, .08, .5, -.12, dict(leher=(-.35, 1.95), siku=((.75, 1.85), (.7, 1.75)), tangan=((1.6, 1.7), (1.6, 1.6)), lutut=((.5, -.95), (.15, -1.05)), kaki=((.35, -2.05), (-.45, -2.1)), tunduk=-.1), baju='#d9493a', celana='#24324f')
    p, q = Vector((.25, -.05, 2.12)), Vector((3.9, -.55, 2.5)); antara(tuple(p), tuple(q), .022, mat('kawat', '#8d95a5', .3, logam=1)); bola(.27, tuple(q), mat('martil', '#39435a', .25, logam=.9)); n = mat('jala', '#eef2f6', .7)
    for i in range(9): a = rad(35 + 110 * i / 8); antara((-.6 + 7.5 * cos(a), 7.5 * sin(a), 0), (-.6 + 7.5 * cos(a), 7.5 * sin(a), 5.2), .07, mat('tiang jala', '#2f62d9', .5))
    for j in range(14): pipa([(-.6 + 7.5 * cos(rad(35 + 110 * i / 40)), 7.5 * sin(rad(35 + 110 * i / 40)), .3 + .37 * j) for i in range(41)], .012, n, jenis='POLY', sisi=1)
    for i in range(45): a = rad(35 + 110 * i / 44); antara((-.6 + 7.5 * cos(a), 7.5 * sin(a), 0), (-.6 + 7.5 * cos(a), 7.5 * sin(a), 5.1), .012, n, seg=6)
    _belakang(17); _siang((.45, .7, -.8), 3.2); kamera((.6, -10.8, 4.2), (.5, 0, 1.7), 36); return dict(terang=.1)
def m11l_lapangan_atas():
    """Lapangan rumput dari atas, 360 x 320, dengan lantai lempar di tengah (180, 160)."""
    for i in range(9): kubus((4.1, 34, .2), (-16.4 + 4.1 * i, 0, -.3), mat(f'rumput {i % 2}', ('#a5cf82', '#98c574')[i % 2], .95, benjol=.2, frek=8), 0)
    silinder(2.6, .1, (0, 0, -.2), mat('lantai lempar', '#d5d8de', .85), .02); return _atas(tembus=False)

# ---------- pelajaran 2: siku-siku di meja bundar ----------
def _penggaris_siku(a, b, l, t):
    """Penggaris siku tukang: sudut luarnya di (0, 0), lengannya sepanjang a ke kanan dan b ke atas, lebarnya l."""
    lempeng([(0, 0), (a, 0), (a, l), (l, l), (l, b), (0, b)], t, mat('baja siku', '#cfd6e0', .28, logam=.85, benjol=.04, frek=40), (0, 0, t / 2), tumpul=t * .2); g = mat('garis skala', '#20242e', .6); u = l / 3
    for i in range(1, int(a / u)): kubus((.045 * l, l * (.34 if i % 5 else .55), .01), (i * u, l * (.17 if i % 5 else .275), t + .004), g, 0)
    for i in range(1, int(b / u)): kubus((l * (.34 if i % 5 else .55), .045 * l, .01), (l * (.17 if i % 5 else .275), i * u, t + .004), g, 0)
def m11l_siku():
    """Penggaris siku tukang di atas daun meja bundar. Sudut luarnya tepat di tepi meja, dan kedua lengannya memotong tepi itu di dua titik yang ditandai."""
    r = 3.7; _meja_bundar(r, .36, '#dcae78', '#bf8a55'); a = rad(215); C = Vector((r * cos(a), r * sin(a))); q = rad(-20)
    with Kumpul() as g: _penggaris_siku(5.7, 7.5, .72, .07)
    induk(g.isi, (C.x, C.y, .365), (0, 0, q)); m = mat('tanda', '#d9493a', .5)
    for l, w in ((2 * r * cos(rad(55)), q), (2 * r * cos(rad(35)), q + pi / 2)): silinder(.13, .05, (C.x + l * cos(w), C.y + l * sin(w), .42), m, .02)
    _pensil((4.7, -2.3, .11), (6.2, .7, .11)); _meja_studio('#a9794b', '#7a5230'); kamera((.35, -8.8, 9.2), (.45, -.25, .2), 32); return dict(terang=.1)
def m11l_siku_atas():
    """Penggaris siku dari atas, 260 x 260: sudut luarnya di (10, 250), lengannya ke kanan dan ke atas."""
    with Kumpul() as g: _penggaris_siku(24.4, 24.4, 2.6, .3)
    induk(g.isi, (-12, -12, 0)); return _atas(26)

# ---------- pelajaran 4: mercusuar ----------
def _suar(x, y, z, t):
    """Mercusuar setinggi t dengan garis merah putih, balkon, dan rumah lampu."""
    l = lambda q: t * (.13 - .05 * q); p, k = mat('suar putih', '#f7f4ea', .6), mat('suar gelap', '#39435a', .45)
    for i in range(6): bubut([(0, z + t * .8 * i / 6), (l(i / 6), z + t * .8 * i / 6), (l((i + 1) / 6), z + t * .8 * (i + 1) / 6), (0, z + t * .8 * (i + 1) / 6)], (mat('suar merah', '#d9493a', .55), p)[i % 2], (x, y, 0), sudut=30)
    h = z + t * .8; silinder(t * .125, t * .02, (x, y, h), k, .01); pipa([(x + t * .118 * cos(2 * pi * i / 32), y + t * .118 * sin(2 * pi * i / 32), h + t * .07) for i in range(32)], t * .005, k, True, 'POLY'); [antara((x + t * .118 * cos(a), y + t * .118 * sin(a), h), (x + t * .118 * cos(a), y + t * .118 * sin(a), h + t * .07), t * .004, k, seg=8) for a in [2 * pi * i / 12 for i in range(12)]]
    silinder(t * .062, t * .1, (x, y, h + t * .02), pijar('lampu suar', '#ffe9a8', 2.2), .01); [antara((x + t * .064 * cos(a), y + t * .064 * sin(a), h + t * .02), (x + t * .064 * cos(a), y + t * .064 * sin(a), h + t * .12), t * .005, k, seg=8) for a in [2 * pi * i / 8 for i in range(8)]]; bubut([(0, h + t * .12), (t * .085, h + t * .12), (t * .02, h + t * .185), (0, h + t * .2)], mat('suar merah', '#d9493a', .55), (x, y, 0), sudut=30)
def m11l_mercusuar():
    """Mercusuar di ujung tanjung; garis cakrawala laut terlihat jelas dan sebuah kapal ada di dekatnya."""
    _laut(700, 460); g = mat('tebing laut', '#9c8f7a', .9, benjol=.8, frek=2, jarak=.1, ragam=.5, gelap='#7a6d59'); r = mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1)
    bola(5.2, (-5.6, 2.4, -.9), g, (1.35, .95, .52), 64, goyang=.22); bola(4.7, (-5.7, 2.6, -.05), r, (1.33, .95, .46), 64, goyang=.12); _suar(-4.7, 1.9, 1.9, 7.2); rumah(-8.6, 3.4, 1.7, 2.6, 2.2, 1.4)
    [bola(random.uniform(.2, .55), (x, y, .02), g, (1.3, 1, .8), 24, goyang=.3) for x, y in ((1.6, .6), (2.3, 1.7), (.9, -1.4), (-1, -2.6), (-3.6, -3.2), (2.8, 3.4), (-6.4, -3.1), (1.9, 5))]
    with Kumpul() as k:
        _perahu(0, 0, 0, 7, 2.2, '#8a3b2f', 0); antara((0, 0, .3), (0, 0, 6.2), .08, mat('tiang layar', '#6b4123', .6)); p = mat('layar', '#fbf7ec', .8)
        lembar(lambda u, v: (.15 + 2.6 * u * (1 - v), -.35 * sin(pi * u) * (1 - v), .9 + 5.0 * v), 16, 16, p, tebal=.03); lembar(lambda u, v: (-.15 - 2.3 * u * (1 - v), -.3 * sin(pi * u) * (1 - v), 1.0 + 4.2 * v), 16, 16, p, tebal=.03)
    induk(k.isi, (19, 62, .1), (0, 0, .15), 1.15); langit([(-1, '#8fb4c9'), (0, '#e9f4fb'), (.1, '#bfe0f7'), (1, '#5b9fe2')], .95); matahari((.5, .6, -.7), 3.4, '#ffe9c4', 2); kamera((0, -16.5, 6.0), (.2, 0, 4.75), 31); return dict(terang=.1)
def m11l_suar():
    """Mercusuar dari samping untuk alat, 60 x 120; alasnya di y = 115 dan puncaknya di y = 5."""
    _suar(0, 0, -5.5, 11); return _selesai(12, 0)
def m11l_roda():
    """Roda dari samping untuk alat, 100 x 100; jari-jarinya 45."""
    ban(0, 0, 0, 4.5, 1.2); return _selesai(10, 0)

# ---------- pelajaran 10: tiga tiang di kolam bundar ----------
TIANG = [rad(q) for q in (90, 210, 330)]
def _kolam(r, l, n=30):
    """Kolam bundar; r = jari-jari tengah tepian batunya dan l = lebar tepian itu."""
    b = [mat(f'batu kolam {i}', w, .85, benjol=.4, frek=9, ragam=.3) for i, w in enumerate(('#d9d2c4', '#c9c0b0', '#e2dccf'))]; q = random.Random(6)
    for i in range(n): _busur_benda(r - l / 2, r + l / 2, 2 * pi * i / n + .01, 2 * pi * (i + 1) / n - .01, .3 * l, q.choice(b), (0, 0, 0), 8)
    silinder(r - l * .4, .05, (0, 0, -l * .9), mat('dasar kolam', '#4fb0c6', .9, ragam=.45, gelap='#2f8ba6', frek=2.4), 0); bubut([(r - l * .45, -l * .9), (r - l * .45, 0)], b[1], tutup=False); silinder(r - l * .4, .02, (0, 0, -l * .25), mat('permukaan', '#8fd3e6', .04, lapis=1, alfa=.3, benjol=.15, frek=3), 0)
def m11l_kolam():
    """Kolam bundar di taman dengan tiga tiang lampu yang jaraknya sama; seorang anak berdiri di tepinya."""
    r = 3.7; _kolam(r, .66); P = [(-80, -30), (80, -30), (80, 120), (-80, 120)]; lempeng(P, .2, mat('padang', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2), (0, 0, -.1), lubang=(lingkar(0, 0, r + .3, n=96)[::-1],), tumpul=.01); t = mat('tiang lampu', '#39435a', .4, lapis=.4)
    for a in TIANG: x, y = r * cos(a), r * sin(a); silinder(.2, .16, (x, y, .08), t, .03); antara((x, y, .1), (x, y, 2.5), .06, t); bola(.27, (x, y, 2.72), pijar('bola lampu', '#fff0c2', 1.6)); silinder(.16, .07, (x, y, 2.45), t, .02)
    a = rad(287); _anak(r * cos(a), r * sin(a), .1, .4, pi / 2 + .2, baju='#d9493a'); [_koi(x, y, -.35, q, 1.1, w) for x, y, q, w in ((-1.2, .3, .6, '#e8622c'), (.9, 1.3, 2.6, '#f0a02e'), (1.6, -.6, 4, '#e8622c'))]; [_teratai(x, y, -.14, q, p, f) for x, y, q, p, f in ((-2, 1.4, .5, .4, True), (-1.2, 2.0, .34, 2, False), (2.3, .9, .4, 4, False))]
    _rumput_bundar(-14, 14, -8, 15, 60000, r + .42, (0, 0), (.10, .24), (6.5, 13), .018)
    pohon(-7.4, 7.6, 0, 1.4); pohon(7.4, 8.2, 0, 1.5); _belakang(15); _siang((.5, .5, -.8), 3.2); kamera((.2, -10.4, 7.6), (.1, .1, .75), 30); return dict(terang=.1)
def m11l_kolam_atas():
    """Kolam bundar dari atas, 360 x 300: pusatnya (180, 150). Tiga tiangnya di jarak 110 dari pusat, di arah 90, 210, dan 330 derajat."""
    r = 11; _kolam(r, 1.5, 36); lempeng([(-20, -17), (20, -17), (20, 17), (-20, 17)], .2, mat('padang atas', '#a5cf82', .95, benjol=.3, frek=6, ragam=.3, gelap='#93c070'), (0, 0, .05), lubang=(lingkar(0, 0, r + .7, n=96)[::-1],), tumpul=.01); t = mat('tiang lampu', '#39435a', .4, lapis=.4)
    for a in TIANG: silinder(.95, .3, (r * cos(a), r * sin(a), .5), t, .1); bola(.62, (r * cos(a), r * sin(a), 1), pijar('bola lampu', '#ffe9a8', 1.1))
    [_koi(x, y, -.8, q, 2.6, w) for x, y, q, w in ((-4.4, 1.2, .6, '#e8622c'), (3.4, 4.2, 2.6, '#f0a02e'), (3.8, -4.6, 4, '#e8622c'))]; [_teratai(x, y, -.3, q, p, f) for x, y, q, p, f in ((-4.8, 5.4, 1.3, .4, True), (-6.8, 3.6, .9, 2, False), (6.6, 1.0, 1.0, 4, False))]; return _atas(tembus=False)

# ---------- pelajaran 13: jalan di dekat menara ----------
def m11l_jalan():
    """Jalan lurus yang melintas di dekat menara; jangkauan sinyalnya ditandai lingkaran di tanah."""
    _padang(); r, y0 = 6.1, 6.6; bola(3, (0, y0, -2.3), mat('bukit', '#7fb05a', .95, ragam=.3, gelap='#649645', frek=1), (1.5, 1.2, .9)); _menara(0, y0, .35, 5.4); pipa([(r * cos(2 * pi * i / 120), y0 + r * sin(2 * pi * i / 120), .06) for i in range(120)], .09, pijar('jangkauan', '#3d7bff', 1.6), True, 'POLY'); silinder(r, .01, (0, y0, .03), mat('daerah sinyal', '#3d7bff', .9, alfa=.16), 0)
    kubus((140, 2.3, .06), (0, -1.4, .02), mat('aspal', '#59606e', .85, benjol=.2, frek=20), .01); [kubus((140, .07, .02), (0, -1.4 + q, .06), mat('garis tepi', '#f4f4f0', .6), 0) for q in (-1.0, 1.0)]; [kubus((1.1, .09, .02), (-30 + 2.2 * i, -1.4, .06), mat('garis tepi', '#f4f4f0', .6), 0) for i in range(28)]
    _mobil((-3.4, -1.95, .06), '#d9493a', -pi / 2, .62); [_semak(x, y, q) for x, y, q in ((-8.4, 1.2, .7), (7.9, 1.6, .8), (9.5, 4.4, .6), (-10, 4.6, .8))]; pohon(-8.8, 9.5, 0, 1.3); pohon(9.4, 10.6, 0, 1.4); _belakang(18); _siang((.5, .6, -.75), 3.2); kamera((0, -12.4, 7.6), (0, 2.6, 1.75), 27); return dict(terang=.1)
