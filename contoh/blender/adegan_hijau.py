"""IPA Kelas 10 bab 5, Kimia Hijau. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, asap_bahan, kepulan, cairan
from adegan_fisika import pohon, cemara
from adegan_gerak import cincin, profil, kapsul
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _dalam, _padang

# ---------- molekul: jari-jari dan warna atom, letaknya di bidang datar supaya semua atom bisa dihitung ----------
ATOM = {'H': (.62, '#f1f1ec'), 'C': (.92, '#565d6d'), 'O': (.88, '#dc3b2b'), 'N': (.9, '#3c6be0'), 'Ca': (1.2, '#4fae66')}
MOLEKUL = {
    'H2': [('H', -.52, 0), ('H', .52, 0)], 'O2': [('O', -.66, 0), ('O', .66, 0)], 'O3': [('O', 0, .45), ('O', -1.15, -.35), ('O', 1.15, -.35)], 'N2': [('N', -.62, 0), ('N', .62, 0)],
    'CO2': [('C', 0, 0), ('O', -1.28, 0), ('O', 1.28, 0)], 'CO': [('C', -.62, 0), ('O', .66, 0)], 'H2O': [('O', 0, .25), ('H', -.98, -.42), ('H', .98, -.42)], 'CH4': [('C', 0, 0), ('H', -.86, .86), ('H', .86, .86), ('H', -.86, -.86), ('H', .86, -.86)],
    'C3H8': [('C', -1.28, 0), ('C', 0, 0), ('C', 1.28, 0), ('H', -1.36, 1.15), ('H', -1.36, -1.15), ('H', 0, 1.17), ('H', 0, -1.17), ('H', 1.36, 1.15), ('H', 1.36, -1.15), ('H', -2.4, 0), ('H', 2.4, 0)],
    'CH3OH': [('C', -.8, 0), ('O', .55, 0), ('H', -.85, 1.15), ('H', -.85, -1.15), ('H', -1.92, 0), ('H', 1.32, -.72)], 'NH3': [('N', 0, .3), ('H', -1.1, -.12), ('H', 1.1, -.12), ('H', 0, -.86)], 'C': [('C', 0, 0)],
    'CaCO3': [('Ca', -1.85, .2), ('C', .55, 0), ('O', .5, 1.22), ('O', 1.66, -.62), ('O', -.5, -.72)], 'CaO': [('Ca', -.78, 0), ('O', .98, 0)], 'H2O2': [('O', -.66, 0), ('O', .66, 0), ('H', -1.3, .82), ('H', 1.3, -.82)],
    'C2H5OH': [('C', -1.42, 0), ('C', -.14, 0), ('O', 1.14, 0), ('H', -1.48, 1.15), ('H', -1.48, -1.15), ('H', -2.52, 0), ('H', -.14, 1.17), ('H', -.14, -1.17), ('H', 1.9, -.72)]}
URUT = ('H2', 'O2', 'O3', 'N2', 'CO2', 'CO', 'H2O', 'CH4', 'NH3', 'C3H8', 'CH3OH', 'C', 'CaCO3', 'CaO', 'H2O2', 'C2H5OH')
def _molekul(nama, pos=(0, 0, 0), s=1, rebah=False, putar=0, seg=56):
    with Kumpul() as g:
        for a, x, z in MOLEKUL[nama]: r, w = ATOM[a]; bola(r, (x, 0, z), mat('atom ' + a, w, .28, lapis=.9), seg=seg)
    if rebah: return induk(g.isi, (pos[0], pos[1], pos[2] + max(ATOM[a][0] for a, *_ in MOLEKUL[nama]) * s), (-pi / 2, 0, 0) if not putar else tuple(Euler((-pi / 2, 0, 0)).to_matrix().to_euler()), s)
    return induk(g.isi, pos, (0, 0, 0), s)
def _cahaya_gambar(kuat=2.6): langit([(-1, '#aab2c6'), (0, '#e8ecf6'), (1, '#ffffff')], .7); matahari((.45, .75, -.6), kuat, '#fff3e0', 9)
def s10h_lembar_molekul():
    """16 molekul, 8 x 2 kotak berukuran 64 x 48."""
    for i, n in enumerate(URUT):
        with Kumpul() as g: _molekul(n, (-22.4 + 6.4 * (i % 8), 0, 2.4 - 4.8 * (i // 8)), .98 if n == 'C3H8' else 1)
        for o in g.isi: o.visible_glossy = False
    _cahaya_gambar(); kamera_datar(51.2, 0); return dict(tembus=True)
def s10h_molekul():
    """Model molekul di meja kayu."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#d9b184', '#b98d5c', .5, 'X', .4, .25), .05)
    for n, x, y, q in (('H2O', -4.9, -1.3, .2), ('O2', -2.6, .95, .5), ('CO2', -1.2, -1.75, -.15), ('CH4', 1.0, .55, .3), ('O3', 3.1, -1.5, .1), ('C2H5OH', 4.9, 1.35, -.2), ('N2', -5.6, 1.7, -.4), ('NH3', 6.2, -1.2, .4)):
        with Kumpul() as g:
            for a, u, v in MOLEKUL[n]: r, w = ATOM[a]; bola(r, (u, v, 0), mat('atom ' + a, w, .28, lapis=.9), seg=64)
        r = max(ATOM[a][0] for a, *_ in MOLEKUL[n]); induk(g.isi, (x, y, r * .78), (0, 0, q), .78)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -5, 9), 1200, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 280, 5, '#dbe8ff', (0, 1, 0)); kamera((.1, -13.6, 9.4), (.25, -.15, .3), 37, 9, (0, -.8, .6)); return dict(terang=.1)

# ---------- pabrik ----------
def _pabrik(x, y, bersih=False):
    d = mat('dinding pabrik' + str(bersih), '#eef1ee' if bersih else '#b9a58f', .85, benjol=.15, frek=8); a = mat('atap pabrik' + str(bersih), '#5b8f7a' if bersih else '#7a6a5c', .7); j = mat('jendela pabrik', '#8fc1d8', .12, lapis=.7); p = mat('pintu pabrik', '#5a6172', .5)
    kubus((6.2, 4.2, 2.9), (x, y, 1.45), d, .06)
    for i in range(3): jala('atap gergaji', [(x - 3.1 + 2.07 * i, y - 2.1, 2.9), (x - 1.03 + 2.07 * i, y - 2.1, 2.9), (x - 3.1 + 2.07 * i, y - 2.1, 4.0), (x - 3.1 + 2.07 * i, y + 2.1, 2.9), (x - 1.03 + 2.07 * i, y + 2.1, 2.9), (x - 3.1 + 2.07 * i, y + 2.1, 4.0)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], a, halus=False)
    for i in range(4): kubus((.95, .1, .8), (x - 2.25 + 1.5 * i, y - 2.12, 1.9), j, .02)
    kubus((1.5, .12, 1.25), (x + 1.9, y - 2.12, .62), p, .02)
def s10h_pabrik():
    """Dua pabrik di tepi sungai: kiri mengolah limbahnya, kanan hampir tanpa limbah."""
    r = mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1); kubus((160, 80, .8), (0, 35.6, -.4), r, .12); kubus((160, 14, .8), (0, -18.0, -.4), r, .12); t = mat('tepi sungai', '#b08d5c', .95, ragam=.4, frek=2)
    kubus((160, .5, .7), (0, -4.42, -.5), t, .1); kubus((160, .5, .7), (0, -11.0, -.5), t, .1); kubus((160, 7.4, .3), (0, -7.7, -.62), mat('sungai', '#4a9fd0', .1, lapis=1, benjol=.6, frek=3, jarak=.05), 0)
    _pabrik(-6.6, 3.2); c = mat('cerobong', '#a56a50', .85, benjol=.3, frek=10); bubut([(0, 0), (.62, 0), (.42, 7.2), (.5, 7.2), (.5, 7.5), (.3, 7.5), (.3, 7.2)], c, (-9.9, 4.2, 0)); [cincin_datar(-9.9, 4.2, z, r, c2) for z, r, c2 in ((5.6, .5, mat('cincin', '#ece5da', .8)),)]
    kepulan(-9.9, 4.2, 7.7, 3.4, .62, '#8a8c92', 10, (.95, .3), .55, 3)
    b = mat('beton', '#c3c2bb', .9, benjol=.2, frek=12); l = mat('limbah', '#7c6236', .25, lapis=.8, benjol=.3, frek=5)
    for x in (-8.0, -4.6): bubut([(0, 0), (1.45, 0), (1.45, .85), (1.25, .85), (1.25, .5), (0, .5)], b, (x, -1.4, 0)); silinder(1.24, .06, (x, -1.4, .56), l, .01); kubus((2.7, .16, .08), (x, -1.4, .92), mat('jembatan', '#6d7484', .5, logam=.6), .02)
    k = mat('pipa pabrik', '#7a8294', .45, logam=.7); pipa([(-6.0, 1.1, .5), (-6.0, .4, .5), (-6.3, -.2, .55), (-7.0, -.6, .7)], .17, k); pipa([(-6.6, -1.4, .5), (-6.0, -1.4, .5)], .17, k); pipa([(-4.6, -2.8, .32), (-4.6, -3.8, .3), (-4.6, -4.95, .12)], .22, k)
    for i in range(26): q = i / 25; o = silinder(.35 + 1.0 * q ** .7 * random.uniform(.7, 1.2), .03, (-4.6 + 10 * q ** 1.25 + random.uniform(-.2, .2), -5.9 - 1.2 * q + random.uniform(-.35, .35), -.465 + .0015 * i), mat('keruh', campur('#8a6d3c', '#4f9fcb', .25 + .6 * q), .2, lapis=.6, alfa=.75 - .45 * q), 0, seg=28)
    dr = [mat('drum' + w, w, .5) for w in ('#3a5fa8', '#c9742c')]
    for i, (x, y, z) in enumerate(((-2.2, 1.0, 0), (-1.5, .8, 0), (-1.85, 1.6, 0), (-2.55, 1.75, 0), (-1.85, 1.05, .95), (-1.0, 1.5, 0))): silinder(.34, .92, (x, y, z), dr[i % 2], .04); [cincin_datar(x, y, z + q, .345, dr[i % 2], .025) for q in (.3, .62)]
    _pabrik(7.0, 3.2, True); s = mat('panel surya', '#27406e', .15, lapis=1)
    for i in range(3): kubus((1.5, 3.6, .07), (7.0 - 3.1 + 2.07 * i + 1.05, 3.2, 3.62), s, .02, (0, atan_(1.1, 2.07), 0))
    bubut([(0, 0), (.4, 0), (.32, 3.4), (.36, 3.4), (.36, 3.6), (.2, 3.6)], mat('cerobong putih', '#e7e7e2', .7), (10.7, 3.8, 0))
    [pohon(x, y, 0, q) for x, y, q in ((3.0, 4.6, 1.25), (11.9, 1.4, 1.2), (2.7, .2, .85), (10.6, -1.8, .95), (4.9, -1.9, .8), (13.6, 5, 1.6), (0, 8.5, 1.9), (-13.6, 6, 1.7), (-2, 10, 2))]; [cemara(x, y, 0, t) for x, y, t in ((4.5, 9, 6), (7.5, 10, 7), (-5, 12, 7), (13, 11, 8), (-12, 12, 7.5), (-16, 9, 6), (17, 8, 7))]
    kubus((3.6, 1.2, .05), (6.9, -.9, .02), mat('jalan setapak', '#cfc4ae', .9), .02)
    _siang((.45, .55, -.75), 3.1); kamera((.3, -27.5, 12.6), (.4, .4, 2.75), 37); return dict(terang=.08)
def atan_(a, b): return math.atan2(a, b)
def cincin_datar(x, y, z, r, m, tebal=.05): return pipa([(x + r * cos(2 * pi * i / 24), y + r * sin(2 * pi * i / 24), z) for i in range(24)], tebal, m, siklik=True)

# ---------- kompor gas ----------
def s10h_kompor():
    """Api biru kompor gas di bawah panci."""
    kubus((30, 12, .6), (0, 1, -.3), mat('kaca kompor', '#1d2027', .12, lapis=1), .1); dg = mat('ubin dapur', '#dfe6e2', .35, lapis=.5)
    for i in range(-9, 10):
        for j in range(6): kubus((1.42, .2, 1.42), (i * 1.5 + .4, 7.2, .8 + j * 1.5), dg, .05)
    h = mat('besi kompor', '#2b2e36', .55, logam=.4); k = mat('kuningan kompor', '#c9a04c', .3, logam=1)
    for x, api in ((-1.9, True), (6.4, False)):
        silinder(2.3, .12, (x, 0, 0), mat('alas kompor', '#8d949f', .25, logam=1), .05); silinder(1.15, .42, (x, 0, .1), k, .06); silinder(1.0, .14, (x, 0, .5), h, .05)
        for i in range(4): q = pi / 4 + i * pi / 2; kubus((2.6, .17, .17), (x + 1.75 * cos(q), 1.75 * sin(q), 1.0), h, .04, (0, 0, q)); kubus((.17, .17, 1.0), (x + 2.95 * cos(q), 2.95 * sin(q), .5), h, .04, (0, 0, q))
        if api:
            luar, dalam = nyala_bahan('api biru', '#2f7dff', 4.5, .8, 1.1, False), nyala_bahan('api biru dalam', '#9fd8ff', 6, .75, 1.2)
            for i in range(30):
                q = 2 * pi * i / 30; t = 1.0 + .12 * sin(i * 2.4); P = [(0, 0), (.09, .05), (.125, .22 * t), (.1, .5 * t), (.05, .78 * t), (0, t)]
                for m, s in ((luar, 1), (dalam, .55)): o = bubut([(r * s, z * s) for r, z in P], m, (x + 1.16 * cos(q), 1.16 * sin(q), .42), seg=16, rot=(0, .95, q)); o.visible_shadow = False
            titik((x, 0, .9), 60, '#5f9bff', .6)
    b = mat('baja panci', '#c4c9d1', .18, logam=1); bubut([(0, 0), (2.25, 0), (2.4, .15), (2.4, 2.7), (2.5, 2.78), (2.4, 2.86), (2.28, 2.78), (2.28, .2), (0, .14)], b, (-1.9, 0, 1.12), seg=128); bubut([(0, .5), (.5, .48), (1.6, .3), (2.44, 0), (2.44, .06), (1.6, .37), (.5, .56), (0, .58)], b, (-1.9, 0, 4.0), seg=128); bola(.26, (-1.9, 0, 4.78), h, (1, 1, .8))
    for s in (-1, 1): pipa([(-1.9 + s * 2.38, -.5, 3.2), (-1.9 + s * 3.1, -.45, 3.25), (-1.9 + s * 3.1, .45, 3.25), (-1.9 + s * 2.38, .5, 3.2)], .11, h)
    langit([(-1, '#8a7a6a'), (0, '#ffe9d0'), (1, '#fff6e8')], .3); lampu((-6, -7, 8), 700, 3, '#fff0d8', (0, 0, 1.4)); lampu((7, -5, 5), 200, 4, '#dbe8ff', (0, 0, 1.6)); kamera((1.0, -15.4, 3.5), (.5, 0, 2.15), 41); return dict(terang=.08)

# ---------- kue cetak ----------
def _bintang(x, y, r, n=5, q=0): return [(x + (r if i % 2 == 0 else r * .5) * cos(q + pi / 2 + pi * i / n), y + (r if i % 2 == 0 else r * .5) * sin(q + pi / 2 + pi * i / n)) for i in range(2 * n)]
def s10h_kue():
    """Adonan yang dicetak bintang, dan sisa adonannya."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja dapur', '#c99a68', '#a5764a', .5, 'X', .45, .3), .05); a = mat('adonan', '#e8c98e', .75, benjol=.25, frek=14, jarak=.02, sss=.15, ragam=.25, gelap='#d9b374', frek2=3)
    P = [(-2.9 + 4.35 * cos(q) * (1 + .04 * sin(5 * q)), -.05 + 2.75 * sin(q) * (1 + .05 * cos(4 * q))) for q in [2 * pi * i / 90 for i in range(90)]]; B = [(-5.4, .55, .2), (-3.75, 1.35, -.1), (-1.9, 1.25, .3), (-.35, .15, 0), (-4.55, -1.25, .5), (-2.75, -.55, .1), (-1.35, -1.5, -.2)]
    lempeng(P, .28, a, (0, 0, .15), lubang=[_bintang(x, y, .82, q=q) for x, y, q in B], tumpul=.05)
    t = mat('loyang', '#8f98a6', .3, logam=1); kubus((5.6, 5.6, .12), (4.75, 0, .08), t, .05); [kubus(u, p, t, .05) for u, p in (((5.7, .14, .34), (4.75, -2.8, .18)), ((5.7, .14, .34), (4.75, 2.8, .18)), ((.14, 5.7, .34), (1.95, 0, .18)), ((.14, 5.7, .34), (7.55, 0, .18)))]
    for i in range(7): x, y = 3.0 + 1.75 * (i % 3), 1.75 - 1.7 * (i // 3); lempeng(_bintang(0, 0, .8), .28, mat('kue', '#e3ba78', .7, benjol=.25, frek=14, jarak=.02), (x, y, .3), (0, 0, .15 * (i % 3 - 1)), tumpul=.06)
    k = kayu('gilingan', '#d8a566', '#b07c40', 1.2, 'X', .4, .3); antara((-6.6, 3.6, .55), (-.4, 4.2, .55), .55, k, tumpul=.08); [antara(p, q, .2, kayu('pegangan', '#a4663a', '#7a4726', 1, 'X'), tumpul=.05) for p, q in (((-7.9, 3.47, .55), (-6.6, 3.6, .55)), ((-.4, 4.2, .55), (.9, 4.33, .55)))]
    random.seed(3); tp = mat('tepung', '#fbf6ea', .95)
    for i in range(260): r = random.uniform(0, 1); q = random.uniform(0, 2 * pi); bola(random.uniform(.015, .05), (-2.9 + 5.0 * cos(q) * (.95 + .25 * r), -.2 + 3.3 * sin(q) * (.95 + .22 * r), .02), tp, (1, 1, .4), 8)
    _dalam(); lampu((-6, -5, 9), 1150, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.1, -10.2, 12.4), (.1, .45, 0), 38); return dict(terang=.1)

# ---------- selada dan hidrogen peroksida ----------
def _selada(pos, s=1, putar=0, w='#79b843', benih=0, tegak=.5):
    a = random.Random(benih); f = [a.uniform(0, 6) for _ in range(4)]
    def fn(u, v):
        x = (u - .5) * 2; l = (.25 + 1.0 * sin(pi * min(1, v * .62 + .1)) ** .8); t = abs(x) ** 3; return (x * l * 1.25, v * 3.0, tegak * v ** 1.6 * 1.2 + t * (.28 * sin(v * 17 + f[0]) + .2 * sin(v * 31 + f[1])) + .22 * x * x)
    m = mat('selada', w, .55, lapis=.25, benjol=.5, frek=5, jarak=.05, ragam=.4, gelap='#5b9a2f', frek2=1.5); o = lembar(fn, 40, 60, m, pos, (0, 0, putar), .03); o.scale = (s,) * 3; t = pipa([(0, -.1, .02), (0, 1, .1), (0, 2.6, tegak * 1.0)], .07, mat('tulang daun', '#d9e8b4', .6), ujung=lambda q: 1.3 - q); t.location = pos; t.rotation_euler = (0, 0, putar); t.scale = (s,) * 3
def _busa(x, y, z, r, tinggi, n, benih=1, tumpah=False):
    a = random.Random(benih); m = mat('busa', '#f6faf4', .35, lapis=.5, sss=.2)
    for i in range(n):
        q, d = a.uniform(0, 2 * pi), r * a.uniform(0, 1) ** .5; h = tinggi * (1 - .55 * (d / r) ** 2) * a.uniform(.25, 1); bola(a.uniform(.09, .24), (x + d * cos(q), y + d * sin(q), z + h), m, seg=20)
    if tumpah:
        for i in range(70): q = a.uniform(-2.2, -.9); h = a.uniform(0, 1); bola(a.uniform(.08, .2), (x + (r + .12) * cos(q), y + (r + .12) * sin(q), z - 1.4 * h * h), m, seg=18)
def s10h_selada():
    """Hidrogen peroksida: gelas kiri tenang, gelas kanan berbusa setelah diberi perasan selada."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#d9b184', '#b98d5c', .5, 'X', .4, .25), .05); layar('#cfe0d6', 40, 9, 20, 3, -.2, mat('dinding', '#cfe0d6', .95)); g = kaca_jernih()
    for x, t in ((-1.6, 2.0), (1.7, 2.35)): wadah(1.12, 3.1, .07, g, (x, 0, 0), bulat=.2); silinder(1.03, t, (x, 0, .1), cairan('peroksida' + str(x), '#dff0f4' if x < 0 else '#d3e6c4', .34), .05)
    a = random.Random(4); gb = mat('gelembung', '#ffffff', .1, lapis=1, alfa=.7)
    for i in range(9): bola(a.uniform(.03, .05), (-1.6 + a.uniform(-.8, .8), -.6 + a.uniform(-.2, .3), a.uniform(.3, 2)), gb, seg=16)
    for i in range(90): bola(a.uniform(.03, .08), (1.7 + a.uniform(-.85, .85), -.55 + a.uniform(-.3, .4), a.uniform(.3, 2.4)), gb, seg=16)
    _busa(1.7, 0, 2.3, 1.0, 1.75, 260, 2, True)
    kr = mat('mangkuk', '#f3ede2', .4, lapis=.6); bubut([(0, 0), (.8, 0), (1.55, .75), (1.7, 1.15), (1.6, 1.18), (1.45, .8), (.75, .1), (0, .1)], kr, (5.1, .4, 0)); [_selada((5.1 + dx, .3 + dy, .75), .55, q, benih=i, tegak=.9) for i, (dx, dy, q) in enumerate(((0, 0, .3), (.1, .1, 1.7), (-.1, .1, -1.3), (0, .2, 2.9), (.15, -.1, -.4)))]
    _selada((3.4, -2.4, .06), .62, -1.15, benih=7, tegak=.1)
    c = mat('botol cokelat', '#7a4a22', .1, lapis=1, alfa=.92); bubut([(0, 0), (.95, 0), (1.05, .1), (1.05, 2.5), (.9, 2.9), (.42, 3.2), (.4, 3.6), (0, 3.6)], c, (-5.0, .7, 0)); silinder(.52, .55, (-5.0, .7, 3.5), mat('tutup putih', '#f4f4f1', .4), .06); lb = mat('label', '#fbfaf5', .7); bubut([(1.06, .7), (1.075, .7), (1.075, 2.1), (1.06, 2.1), (1.06, .7)], lb, (-5.0, .7, 0), rad(-160), rad(-20)); teks('H₂O₂', .5, (-5.0, -.39, 1.5), mat('tulisan label', '#2456c4', .6), tebal=.004); teks('3%', .34, (-5.0, -.39, 1.0), mat('tulisan label', '#2456c4', .6), tebal=.004)
    langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .7); lampu((-6, -6, 8), 1050, 3, '#fff0d8', (0, 0, 1.4)); lampu((7, -4, 5), 330, 5, '#dbe8ff', (0, 0, 1.4)); kamera((.25, -16.0, 4.9), (.2, 0, 1.85), 42); return dict(terang=.1)

# ---------- kopi ----------
def _biji(n, daerah, w, benih=1, z=0, u=.34):
    """Biji kopi: lonjong, satu sisinya rata dan berbelah."""
    a = random.Random(benih); m = mat('biji ' + w, w, .5, lapis=.25, benjol=.08, frek=9, ragam=.25); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=28, radius=1)
    for v in bm.verts:
        x, y, q = v.co; q = q * .72 if q < 0 else q * .36 - .34 * math.exp(-(y / .11) ** 2) * max(0, 1 - x * x) ** .5; v.co = (x * u, y * u * .74, q * u)
    me = bpy.data.meshes.new('biji'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth()
    for i in range(n):
        x, y, h = daerah(a); o = bpy.data.objects.new('biji', me); kol.objects.link(o); o.location = (x, y, z + h); o.rotation_euler = (a.uniform(-.6, .6) + (pi if a.random() < .45 else 0), a.uniform(-.5, .5), a.uniform(0, 6.3))
def s10h_kopi():
    """Biji kopi hijau, biji yang sudah disangrai, dan secangkir kopi."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kopi', '#a97850', '#7d5233', .5, 'X', .45, .3), .05)
    P = [(0, .1), (1.3, .1), (2.0, .55), (2.1, .55), (1.4, 0), (0, 0)]; bubut(P, kayu('piring kayu', '#8a5a38', '#5d3a22', 1), (-4.5, 1.0, 0))
    def di(cx, cy, r, t): return lambda a: (lambda q, d: (cx + d * cos(q), cy + d * sin(q), t * (1 - (d / r) ** 2) + a.uniform(0, .12)))(a.uniform(0, 6.28), r * a.random() ** .5)
    _biji(150, di(-4.5, 1.0, 1.75, .85), '#97a267', 1, .3); _biji(34, lambda a: (-4.2 + a.uniform(-2.2, 2.3), -2.3 + a.uniform(-.8, .5), .14), '#97a267', 2)
    bubut(P, kayu('piring kayu', '#8a5a38', '#5d3a22', 1), (4.9, 1.0, 0)); _biji(130, di(4.9, 1.0, 1.75, .85), '#5a3420', 3, .3); _biji(26, lambda a: (4.6 + a.uniform(-2.0, 2.2), -1.6 + a.uniform(-.8, .5), .14), '#5a3420', 4)
    p = mat('cangkir', '#f7f4ee', .25, lapis=.9); bubut([(0, 0), (1.2, .02), (1.95, .28), (2.0, .36), (1.9, .38), (1.1, .16), (0, .14)], p, (.35, -.7, 0)); wadah(1.15, 1.35, .1, p, (.35, -.7, .16), bulat=.45); silinder(1.05, .05, (.35, -.7, 1.28), mat('kopi', '#3a2114', .12, lapis=.9), .01); pipa([(1.45, -.7, 1.25), (2.1, -.72, 1.2), (2.1, -.74, .6), (1.4, -.72, .55)], .12, p)
    kepulan(.35, -.5, 1.5, 1.7, .22, '#ffffff', 7, (.12, 0), .16, 5)
    _dalam(); lampu((-6, -5, 9), 1100, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.2, -13.4, 8.4), (.2, -.1, .7), 40); return dict(terang=.12)

# ---------- membakar sampah ----------
def _api(x, y, z, t, benih=1, n=9):
    a = random.Random(benih); m = nyala_bahan('api', '#ffb020', 1.5, .6, 1.5, True, '#ff3c08'); m2 = nyala_bahan('api inti', '#ffd84a', 1.9, .55, 1.6, True, '#ff8a1a')
    for i in range(n):
        q, d, h = a.uniform(0, 6.3), t * .34 * a.random() ** .6, t * a.uniform(.55, 1.0); r = h * a.uniform(.15, .22)
        for b, s in ((m, 1), (m2, .55)):
            P = [(r * s * sin(pi * u ** .62) ** .9 * (1 - .25 * u), h * s * u) for u in [j / 14 for j in range(15)]]; P[0] = (0, 0); P[-1] = (0, h * s); o = bubut(P, b, (x + d * cos(q), y + d * sin(q), z), seg=20, rot=(a.uniform(-.2, .2), a.uniform(-.2, .25), 0), sudut=0); o.visible_shadow = False
def s10h_bakar():
    """Tumpukan sampah yang dibakar di halaman, apinya kuning dan asapnya tebal."""
    _padang('#a3b56c', '#80934f'); kubus((14, 8, .12), (0, 0, -.03), mat('tanah halaman', '#b08b5f', .95, ragam=.5, frek=2, benjol=.4), .05); a = random.Random(9)
    W = ('#e8e4da', '#d9483b', '#3f78c9', '#f0b429', '#8fbf6a', '#cfd6dc', '#b98a5a', '#5d6470', '#f3f3ef', '#9c6b3f')
    for i in range(170):
        q, d = a.uniform(0, 6.3), 2.9 * a.random() ** .5; h = 1.35 * (1 - (d / 2.95) ** 2) * a.uniform(.25, 1); p = (d * cos(q) * 1.15, d * sin(q) * .8, .1 + h); w = a.choice(W); j = a.random(); r = (a.uniform(0, 3), a.uniform(0, 3), a.uniform(0, 3))
        if j < .4: kubus((a.uniform(.25, .75), a.uniform(.2, .55), a.uniform(.04, .3)), p, mat('sampah' + w, w, .7), .02, r)
        elif j < .62: bola(a.uniform(.16, .34), p, mat('kresek' + w, w, .4, lapis=.4), goyang=.7, frek=3, seg=28)
        elif j < .82: bubut([(0, 0), (.13, 0), (.14, .42), (.05, .56), (.05, .62), (0, .62)], mat('botol sampah' + w, campur(w, '#ffffff', .4), .15, lapis=.7), p, seg=20, rot=r)
        else: lembar(lambda u, v: ((u - .5) * .6, (v - .5) * .5, .08 * sin(u * 7) * cos(v * 6)), 10, 10, mat('daun kering', '#a5713a', .9), p, r, .01)
    _api(.1, .1, .85, 2.5, 3, 13); _api(-1.0, -.4, .7, 1.4, 5, 6); _api(1.2, -.3, .6, 1.3, 8, 6); titik((.1, -.4, 1.9), 260, '#ff9a3a', .5)
    kepulan(.3, .3, 3.0, 5.0, .95, '#5d5f66', 15, (.95, .15), .62, 6)
    p = kayu('pagar', '#b48a5c', '#8a633c', 1, 'Z')
    for i in range(-11, 12): kubus((.85, .1, 2.2), (i * .98, 5.4, 1.1), p, .03)
    for z in (.6, 1.7): kubus((24, .1, .2), (0, 5.5, z), p, .02)
    pohon(-8.5, 8, 0, 1.9); pohon(9.5, 8.5, 0, 2.1); pohon(3.5, 10, 0, 1.7)
    _siang((.5, .55, -.7), 2.6, .6); kamera((0, -11.6, 3.5), (.55, 0, 2.0), 38); return dict(terang=.05)

# ---------- kelapa sawit ----------
def _sawit(pos, s=1, n=210, benih=2, putar=(0, 0, 0)):
    a = random.Random(benih); W = [mat('sawit' + w, w, .3, lapis=.7) for w in ('#d8431f', '#e8641f', '#b92f1a')]; h = mat('ujung sawit', '#2b1a16', .4, lapis=.5); du = mat('duri sawit', '#8f7440', .85)
    with Kumpul() as g:
        bola(1.0, (0, 0, 1.35), mat('tandan', '#6d4a28', .95), (1, 1, 1.25))
        for i in range(n):
            t = 1 - 2 * (i + .5) / n; q = i * 2.39996; r = (1 - t * t) ** .5; d = Vector((r * cos(q), r * sin(q), t)); p = Vector((d.x * 1.12, d.y * 1.12, 1.35 + d.z * 1.4)); e = d.to_track_quat('Z', 'Y').to_euler()
            if t < -.86: continue
            bola(.2, p, W[a.randrange(3)], (.82, .82, 1.25), 18, e); bola(.13, p + d * .15, h, (.98, .98, .85), 14, e)
            if i % 2: f = (d + Vector((0, 0, .5))).normalized(); antara(tuple(p + d * .02 + Vector((0, 0, .16))), tuple(p + f * .42 + Vector((0, 0, .16))), .035, du, .004, 8)
        antara((0, 0, 2.7), (.15, .1, 3.6), .22, mat('tangkai sawit', '#9a8a4a', .9), .16)
    return induk(g.isi, pos, putar, s)
def s10h_sawit():
    """Tandan sawit, buahnya, dan tiga botol biodiesel."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#d9b184', '#b98d5c', .5, 'X', .4, .25), .05); layar('#d8e4d2', 40, 9, 20, 3, -.2, mat('dinding', '#d8e4d2', .95))
    _sawit((-3.9, .5, .15), 1.15); a = random.Random(5); W = [mat('buah' + w, w, .3, lapis=.7) for w in ('#d8431f', '#e8641f', '#b92f1a')]; h = mat('ujung sawit', '#2b1a16', .4, lapis=.5)
    for x, y in ((-1.5, -1.9), (-.9, -1.3), (-2.2, -2.4), (-5.5, -1.9), (-4.7, -2.5), (-.5, -2.3)): q = a.uniform(0, 6.3); bola(.34, (x, y, .27), W[a.randrange(3)], (1.3, .82, .82), 24, (0, 0, q)); bola(.17, (x + .34 * cos(q), y + .34 * sin(q), .28), h, seg=16)
    q = (.55, -2.0); g = mat('daging buah', '#f0a02c', .5, sss=.2); bola(.36, (*q, .3), W[0], (1.25, .85, .85), 32); silinder(.29, .03, (q[0] - .02, q[1] - .3, .3), g, .01, (pi / 2 - .25, 0, 0)); silinder(.13, .035, (q[0] - .02, q[1] - .33, .3), mat('inti', '#f5e9cf', .6), .01, (pi / 2 - .25, 0, 0))
    k = kaca_jernih()
    for x, y, t, w in ((1.7, .3, 2.6, '#c9760f'), (4.15, .9, 2.35, '#e09a1c'), (6.5, .2, 2.1, '#f0bb3a')):
        bubut([(0, 0), (.95, 0), (1.02, .08), (1.02, 2.7), (.9, 3.05), (.42, 3.35), (.42, 3.8), (.36, 3.8), (.36, 3.3), (.84, 3.0), (.95, 2.66), (.95, .12), (0, .1)], k, (x, y, 0)); silinder(.94, t, (x, y, .12), cairan('minyak' + w, w, .86, .08), .06); silinder(.38, .42, (x, y, 3.66), kayu('gabus', '#c79a63', '#a5794a', 3), .04)
    langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .7); lampu((-6, -6, 8), 1050, 3, '#fff0d8', (0, 0, 1.4)); lampu((7, -4, 5), 330, 5, '#dbe8ff', (0, 0, 1.4)); lampu((3, 6, 6), 350, 3, '#fff4d8', (3.5, 0, 1.5)); kamera((.7, -16.4, 5.0), (.65, 0, 1.85), 42); return dict(terang=.1)

# ---------- dua belas prinsip: satu ubin satu benda ----------
UBIN = ('#bfe3cd', '#bfdcf6', '#fbdcb2', '#f7c9c2', '#d5cdf3', '#fbeaa8')
def _daun(p, u, w, rot): return bola(u, p, mat('daun muda ' + w, w, .5, lapis=.3), (1.25, .5, .09), 28, rot)
def _ikon(k):
    hj, pt, ab = mat('hijau ikon', '#2f9e68', .4, lapis=.5), mat('putih ikon', '#f6f5f0', .4, lapis=.5), mat('abu ikon', '#7c8698', .5)
    if k == 1:
        bubut([(0, 0), (.95, 0), (1.2, 2.0), (1.1, 2.0), (.9, .12), (0, .12)], hj); silinder(1.32, .26, (0, 0, 2.0), hj, .08); pipa([(-.4, 0, 2.24), (-.36, 0, 2.55), (.36, 0, 2.55), (.4, 0, 2.24)], .09, hj); [kubus((.1, .06, 1.35), (1.06 * sin(q), -1.06 * cos(q), 1.05), mat('alur', '#237a50', .5), .02, (-.12 * cos(q), 0, q)) for q in (-.9, -.45, 0, .45, .9)]
    elif k == 2: _molekul('H2O', (0, 0, 1.25), 1.05)
    elif k == 3:
        bubut([(0, 0), (1.2, 0), (1.3, .14), (.44, 1.85), (.44, 2.55), (.56, 2.68), (.36, 2.68), (.36, 1.86), (1.18, .18), (0, .1)], kaca_jernih()); bubut([(0, .12), (1.12, .16), (.72, 1.02), (0, 1.02)], cairan('larutan hijau', '#3fbf7f', .85)); silinder(.4, .4, (0, 0, 2.5), kayu('sumbat', '#c79a63', '#a5794a', 3), .05)
    elif k == 4:
        silinder(.88, 1.75, (0, 0, 0), pt, .22); silinder(.36, .35, (0, 0, 1.75), hj, .05); silinder(.12, .5, (0, 0, 2.05), pt, .02); pipa([(0, 0, 2.55), (-.3, 0, 2.6), (-.85, 0, 2.5)], .13, hj); _daun((0, -.9, .95), .46, '#3aa55f', (pi / 2, -.7, 0)); antara((-.42, -.93, .6), (.4, -.93, 1.32), .03, mat('tulang', '#d9f0d2', .6))
    elif k == 5: bubut([(0, 0), (.55, .1), (.98, .5), (1.1, .95), (.95, 1.45), (.6, 1.95), (.25, 2.45), (0, 2.8)], mat('tetes', '#3aa0e6', .12, lapis=1, sss=.1), sudut=0)
    elif k == 6: profil([(-.15, 2.85), (.85, 2.85), (.3, 1.7), (1.0, 1.7), (-.55, 0), (-.05, 1.2), (-.8, 1.2)], .55, mat('kilat', '#f7b413', .3, lapis=.7), tumpul=.1)
    elif k == 7:
        bola(1.25, (0, 0, 0), mat('tanah ikon', '#7a5130', .95, benjol=.6, frek=6), (1, 1, .55), goyang=.06); m = mat('batang muda', '#5bb04c', .5); pipa([(0, 0, .5), (.06, 0, 1.2), (0, 0, 2.0)], .1, m); _daun((.74, -.05, 1.95), .64, '#54b848', (.75, -.5, 0)); _daun((-.72, -.05, 1.75), .6, '#3f9f3c', (.75, .45, 0)); _daun((.03, 0, 2.45), .38, '#7ccf5c', (.75, pi / 2 - .3, 0))
    elif k == 8:
        for x, w, al in ((-1.35, '#5b7fd6', 1), (0, '#9aa3b5', .45), (1.35, '#5b7fd6', 1)): kubus((.95, .95, .95), (x, 0, .5), mat('kotak' + w, w, .45, lapis=.4, alfa=al), .12)
        o = mat('panah ikon', '#f0762e', .4, lapis=.4); pipa([(-1.35, 0, 1.15), (-1.2, 0, 2.1), (0, 0, 2.55), (1.15, 0, 2.15), (1.3, 0, 1.72)], .15, o); antara((1.3, 0, 1.8), (1.38, 0, 1.12), .36, o, .02)
    elif k == 9:
        P = [(1.2 * cos(q), 1.2 * sin(q)) for q in [-pi / 2 + pi * i / 32 for i in range(33)]]; P[0] = (0, -1.2); P[-1] = (0, 1.2); o = bubut(P, mat('enzim', '#8a5bd8', .4, lapis=.6), (-.25, 0, 1.2), rad(-58), rad(238), seg=72); kubus((.72, .72, .72), (.98, -.52, 1.12), mat('zat', '#f7b413', .35, lapis=.6), .12, (.3, .2, .75))
    elif k == 10:
        wadah(.95, 1.25, .1, mat('gelas urai', '#d9b27c', .8, benjol=.2, frek=10), (-.45, 0, 0), bulat=.12); a = random.Random(8); w = mat('remah', '#d9b27c', .8)
        for i in range(17): q = i / 16; u = .34 * (1 - .62 * q); kubus((u, u, u), (-.65 + 1.9 * q + a.uniform(-.2, .2), a.uniform(-.45, .35), 1.4 + 1.1 * q + a.uniform(-.18, .2)), w, .03, tuple(a.uniform(0, 1.5) for _ in range(3)))
        _daun((1.0, -.5, .22), .5, '#54b848', (.1, -.2, .5)); _daun((1.3, .3, .2), .4, '#3f9f3c', (0, -.1, -.6))
    elif k == 11:
        silinder(1.32, .4, (0, .2, 1.5), ab, .1, (pi / 2, 0, 0)); silinder(1.14, .06, (0, -.2, 1.5), pt, .02, (pi / 2, 0, 0))
        for a0, a1, w in ((205, 262, '#35a86b'), (145, 200, '#f7b413'), (-22 + 0, 40, '#e0483a')): pass
        for q0, q1, w in ((130, 205, '#35a86b'), (65, 125, '#f7b413'), (-25, 60, '#e0483a')): pipa([(.84 * cos(rad(q)), -.3, 1.5 + .84 * sin(rad(q))) for q in [q0 + (q1 - q0) * i / 8 for i in range(9)]], .13, mat('busur' + w, w, .5))
        antara((0, -.36, 1.5), (-.62, -.36, 1.9), .09, mat('jarum', '#22262f', .4), .02); silinder(.17, .12, (0, -.28, 1.5), mat('jarum', '#22262f', .4), .03, (pi / 2, 0, 0)); kubus((1.3, .8, .25), (0, .1, .12), ab, .06)
    elif k == 12:
        k_ = mat('helm ikon', '#f7b413', .3, lapis=.8); P = [(1.3 * cos(q), 1.45 * sin(q)) for q in [pi / 2 * i / 16 for i in range(17)]]; P[-1] = (0, 1.45); bubut(P + [(0, 1.3), (1.12, 0)], k_, (0, .15, .45)); silinder(1.62, .16, (0, 0, .36), k_, .07).scale = (1, 1.12, 1); [pipa([(x, .15 - 1.36 * cos(q), .5 + 1.5 * sin(q)) for q in [rad(8 + 164 * i / 14) for i in range(15)]], .11, k_) for x in (-.42, 0, .42)]
def _ubin_ikon(k, x, y, s=1):
    with Kumpul() as g: kubus((4.6, 4.6, .5), (0, 0, -.25), mat('ubin' + UBIN[(k - 1) % 6], UBIN[(k - 1) % 6], .45, lapis=.4), .22); _ikon(k)
    induk(g.isi, (x, y, 0), (0, 0, 0), s); return g.isi
def s10h_dua_belas():
    """Dua belas ubin, satu benda untuk setiap prinsip."""
    kubus((90, 60, .4), (0, 6, -.72), mat('alas ubin', '#e9edf5', .7), .05)
    for k in range(1, 13): _ubin_ikon(k, -7.95 + 5.3 * ((k - 1) % 4), 5.5 - 5.5 * ((k - 1) // 4))
    langit([(-1, '#b9bfd0'), (0, '#fff6ea'), (1, '#ffffff')], .6); lampu((-14, -12, 20), 5200, 6, '#fff0d8', (0, 0, 0)); lampu((16, -8, 14), 1300, 9, '#dbe8ff', (0, 0, 0)); kamera((0, -26.0, 23.6), (0, -.1, .5), 45); return dict(terang=.1)
def s10h_ikon():
    """Lembar 12 ikon prinsip untuk alat, 6 x 2 kotak berukuran 60 x 60."""
    a = rad(33)
    for k in range(1, 13):
        with Kumpul() as g: _ubin_ikon(k, 0, 0, 1)
        i, j = (k - 1) % 6, (k - 1) // 6; e = g.isi[-1] if g.isi[-1].type == 'EMPTY' else next(o for o in g.isi if o.type == 'EMPTY' and o.parent is None); t = 3 - 6 * j - .35; e.location = (-15 + 6 * i, 0, 0); e.location.y += t * sin(a); e.location.z += t * cos(a) - .25
        for o in g.isi:
            if o.type != 'EMPTY': o.visible_glossy = False
    _cahaya_gambar(2.4); kamera_datar(36, 33); return dict(tembus=True)

# ---------- cerita ----------
def s10h_katup():
    """Pipa besar yang katupnya ditutup, di atas sungai yang jernih."""
    r = mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1); kubus((40, 30, 1.6), (0, 14.4, -.8), r, .3); kubus((60, 40, .2), (0, -10, -1.5), mat('air jernih', '#57b3dc', .06, lapis=1, benjol=.6, frek=1.6, jarak=.08), 0); a = random.Random(2)
    for i in range(46): x = a.uniform(-9, 9); u = a.uniform(.25, .8); bola(u, (x, -.9 + a.uniform(-.9, .35), -1.25), mat('batu' + str(i % 4), ('#9aa09c', '#8a8f94', '#a8a498', '#7f8a86')[i % 4], .85, benjol=.3, frek=4), (1.2, .9, .65), 24, (0, 0, a.uniform(0, 3)), .25)
    p = mat('pipa tua', '#b3bac5', .42, logam=.75, benjol=.06, frek=8); m = mat('roda katup', '#d3392c', .35, lapis=.7); antara((-12, .4, 1.5), (2.4, -.6, 1.5), .95, p, seg=64); 
    for x in (-5.4, -2.6, .1): y = .4 - (x + 12) / 14.4; o = silinder(1.22, .26, (x, y, 1.5), p, .05, (0, pi / 2, -.07)); [silinder(.09, .4, (x - .06, y + 1.08 * cos(q), 1.5 + 1.08 * sin(q)), mat('baut', '#5d6472', .4, logam=.8), .02, (0, pi / 2, -.07)) for q in [2 * pi * i / 8 + .2 for i in range(8)]]
    x, y = -1.25, -.35; bola(1.12, (x, y, 1.5), p, seg=48); silinder(.42, 1.0, (x, y, 2.4), p, .05); silinder(.13, 1.2, (x, y, 3.3), mat('batang katup', '#c9ced6', .25, logam=1), .02); cincin_datar(x, y, 4.35, 1.05, m, .13); bola(.24, (x, y, 4.35), m); [antara((x, y, 4.35), (x + 1.02 * cos(q), y + 1.02 * sin(q), 4.35), .08, m) for q in [2 * pi * i / 5 for i in range(5)]]
    o = silinder(1.12, .3, (2.3, -.6, 1.5), p, .05, (0, pi / 2, -.07)); silinder(.82, .03, (2.62, -.62, 1.5), mat('lubang pipa', '#1c2129', .9), 0, (0, pi / 2, -.07))
    rumput(-9, 9, -.2, 2.2, 1500, mat('rumput tepi', '#6da04a', .8, ragam=.5), (.25, .6), -.02, .035); [pohon(x, y, 0, q) for x, y, q in ((-6.5, 9, 2), (5.6, 8, 1.8), (.5, 12, 2.3), (10, 12, 2.4))]
    _siang((.5, .5, -.7), 3); kamera((3.2, -13.2, 4.6), (-.6, 0, 1.6), 42); return dict(terang=.06)
def s10h_labu():
    """Labu kimia yang ditumbuhi tunas, di meja kerja."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#c99a68', '#a5764a', .5, 'X', .4, .25), .05); layar('#dfe9e2', 40, 9, 20, 3, -.2, mat('dinding', '#dfe9e2', .95)); bubut([(0, 0), (1.75, 0), (1.9, .16), (1.86, .4), (.62, 2.7), (.62, 3.6), (.78, 3.75), (.55, 3.75), (.55, 2.72), (1.76, .42), (1.76, .24), (0, .12)], kaca_jernih()); bubut([(0, .14), (1.7, .26), (1.7, .42), (1.18, 1.38), (0, 1.38)], mat('tanah labu', '#6b472b', .95, benjol=.7, frek=8, jarak=.05))
    m = mat('batang muda', '#5bb04c', .5); pipa([(0, 0, 1.3), (.05, 0, 2.6), (-.04, 0, 3.8), (.05, 0, 4.9)], .09, m); 
    for p, u, w, r in (((.85, -.05, 4.5), .74, '#54b848', (1.0, -.45, 0)), ((-.82, -.05, 4.2), .68, '#3f9f3c', (1.0, .45, 0)), ((.42, -.1, 5.3), .52, '#7ccf5c', (1.0, -.95, 0)), ((-.36, .05, 5.2), .48, '#62bd50', (1.0, 1.0, 0))): _daun(p, u, w, r)
    k = mat('kertas', '#fbf8ee', .85); [kubus((2.9, 3.9, .03), (x, y, .02 + .03 * i), k, .005, (0, 0, q)) for i, (x, y, q) in enumerate(((-3.6, -.4, .25), (-3.3, -.2, .1)))]; [kubus((2.1 * (.6 + .4 * ((j * 7) % 5) / 5), .06, .01), (-3.35 + .1 * j * .1, 1.15 - .3 * j, .075), mat('tulisan', '#7f8aa0', .9), 0, (0, 0, .1)) for j in range(9)]
    for n, x, y, q in (('CO2', 3.5, -.9, .3), ('H2O', 3.0, 1.0, -.2)):
        with Kumpul() as g:
            for a, u, v in MOLEKUL[n]: r, w = ATOM[a]; bola(r, (u, v, 0), mat('atom ' + a, w, .28, lapis=.9), seg=56)
        induk(g.isi, (x, y, .62), (0, 0, q), .7)
    langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .65); lampu((-6, -6, 9), 1050, 3, '#fff0d8', (0, 0, 2)); lampu((7, -4, 5), 330, 5, '#dbe8ff', (0, 0, 2)); kamera((.2, -13.6, 5.2), (0, 0, 2.5), 45); return dict(terang=.1)
def s10h_buku():
    """Buku bersampul hijau bergambar daun dan molekul."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#a97850', '#7d5233', .5, 'X', .45, .3), .05); layar('#e6dccb', 40, 9, 20, 3, -.2, mat('dinding', '#e6dccb', .95)); h = mat('sampul', '#23805a', .45, lapis=.4, benjol=.08, frek=60); k = mat('halaman', '#f4ecd8', .9)
    with Kumpul() as g:
        kubus((4.0, .1, 5.4), (0, -.42, 2.7), h, .04); kubus((4.0, .1, 5.4), (0, .42, 2.7), h, .04); kubus((.12, .9, 5.4), (-1.97, 0, 2.7), h, .05); kubus((3.75, .74, 5.15), (.04, 0, 2.7), k, .02); e = mat('emas', '#e9c566', .3, logam=1); [kubus((3.3, .03, .05), (.05, -.49, z), e, .01) for z in (.55, 4.85)]
        _daun((.55, -.5, 3.45), .92, '#8fdc7a', (pi / 2, -.75, 0)); antara((-.25, -.55, 2.7), (1.3, -.55, 4.15), .035, mat('tulang', '#e4f7dc', .6))
        for a, x, z in (('C', -.55, 1.75), ('O', -1.15, 1.2), ('O', .12, 1.2), ('H', -.55, 2.4)): r, w = ATOM[a]; bola(r * .42, (x, -.5, z), mat('atom ' + a, w, .28, lapis=.9), (1, .5, 1), 32)
    induk(g.isi, (-.3, .2, 0), (0, 0, .28)); 
    for i, (w, u) in enumerate((('#8a4a34', (4.6, 3.3, .62)), ('#35588f', (4.2, 3.0, .5)))): z = (0, .62)[i]; kubus(u, (4.1, .6, z + u[2] / 2), mat('buku' + w, w, .5, lapis=.3), .05, (0, 0, (-.18, .1)[i])); kubus((u[0] - .14, .04, u[2] - .16), (4.1 + (.18 * -.18 if i == 0 else 0), .6 - u[1] / 2 - .0, z + u[2] / 2), k, .01, (0, 0, (-.18, .1)[i]))
    _molekul('CH4', (4.1, .5, 2.0), .78); antara((-4.6, -1.7, .1), (-2.2, -2.3, .1), .1, mat('pensil', '#f0b429', .5), tumpul=.02); antara((-2.2, -2.3, .1), (-1.85, -2.39, .1), .1, mat('ujung pensil', '#e8c79a', .8), .015)
    _dalam(); lampu((-6, -6, 9), 1100, 2.5, '#fff0d8', (0, 0, 2)); lampu((8, -3, 6), 300, 5, '#dbe8ff', (0, 1, 1)); kamera((.4, -13.8, 4.8), (.75, 0, 2.35), 45); return dict(terang=.12)

# ---------- benda di alat ----------
def s10h_alur():
    """Pabrik, bak pengolah limbah, dan sungai dilihat dari samping, 360 x 190. Titik limbahnya digambar kode."""
    t = mat('tanah potong', '#a07a50', .95, ragam=.5, frek=1.2, benjol=.3); h = mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=2); b = mat('beton', '#c9c8c1', .9, benjol=.15, frek=6); k = mat('pipa pabrik', '#7f889a', .4, logam=.7)
    kubus((26.6, 3.4, 3.9), (-4.6, .3, -7.45), t, .12); kubus((26.7, 3.5, .5), (-4.6, .3, -5.45), h, .15); kubus((9.4, 3.4, 1.4), (13.2, .3, -8.7), t, .12)
    d = mat('dinding pabrik', '#c3ab8e', .85, benjol=.12, frek=4); a = mat('atap pabrik', '#8a6f5b', .7); j = mat('jendela pabrik', '#8fc1d8', .12, lapis=.7)
    kubus((7.6, 2.6, 6.0), (-13.4, .3, -2.2), d, .1); [profil([(-17.2 + 2.53 * i, .8), (-14.67 + 2.53 * i, .8), (-17.2 + 2.53 * i, 2.7)], 2.6, a, .3, .05) for i in range(3)]; [kubus((1.5, .1, 1.3), (-15.7 + 2.3 * i, -1.02, -.9), j, .04) for i in range(3)]; kubus((2.0, .1, 2.2), (-15.2, -1.02, -4.1), mat('pintu pabrik', '#5a6172', .5), .04)
    bubut([(0, 0), (.75, 0), (.55, 6.4), (.66, 6.4), (.66, 6.8), (.4, 6.8)], mat('cerobong', '#a56a50', .85), (-15.9, .9, .6)); [cincin_datar(-15.9, .9, z, r, mat('cincin', '#ece5da', .8), .09) for z, r in ((5.4, .64),)]
    antara((-9.7, 0, .5), (-3.2, 0, .5), .55, k); bola(.55, (-3.2, 0, .5), k); antara((-3.2, 0, .5), (-3.2, 0, -.5), .55, k); [silinder(.72, .3, (x, 0, .5), k, .05, (0, pi / 2, 0)) for x in (-9.6, -6.4)]
    kubus((.5, 2.8, 5.4), (-4.55, .3, -2.75), b, .08); kubus((.5, 2.8, 5.4), (4.55, .3, -2.75), b, .08); kubus((9.6, 2.8, .5), (0, .3, -5.2), b, .08); kubus((8.8, .2, 5.0), (0, 1.5, -2.6), mat('dinding bak', '#e4e3dc', .9), 0)
    antara((4.6, 0, -4.1), (9.6, 0, -4.1), .5, k); [silinder(.66, .3, (x, 0, -4.1), k, .05, (0, pi / 2, 0)) for x in (5.0, 9.4)]
    kubus((8.6, 2.6, 1.9), (13.4, .3, -7.2), mat('air sungai', '#4fa6d8', .08, lapis=1, alfa=.62), .05)
    _cahaya_gambar(2.5); kamera_datar(36, 8); return dict(tembus=True)
def s10h_bejana():
    """Bejana baja bertekanan dengan jendela tembus dan biji kopi hijau di dasarnya, 110 x 150."""
    def kotak(l, t, r, z=0): return [p for cx, cy, a0 in ((l - r, t - r, 0), (-l + r, t - r, 90), (-l + r, -t + r, 180), (l - r, -t + r, 270)) for p in lingkar(cx, cy + z, r, rad(a0), rad(a0 + 90), 10)]
    m = mat('baja bejana', '#b9c1cc', .28, logam=.85); o = lempeng(kotak(4.5, 6.2, 1.7), 1.6, m, (0, 0, -.6), (pi / 2, 0, 0), lubang=[kotak(3.0, 4.7, 1.0)], tumpul=.14); lempeng(kotak(3.35, 5.05, 1.25), .5, mat('bingkai', '#5e6878', .4, logam=.7), (0, -1.0, -.6), (pi / 2, 0, 0), lubang=[kotak(3.0, 4.7, 1.0)], tumpul=.08)
    for x in (-3.95, 3.95):
        for z in (-4.4, -2.2, 0, 2.2, 4.4): silinder(.27, .3, (x, -.75, z - .6), mat('baut', '#7a8494', .3, logam=.9), .06, (pi / 2, 0, 0), 6)
    antara((0, 0, 5.4), (0, 0, 6.9), .55, m); silinder(.85, .35, (0, 0, 6.3), m, .08); [kubus((1.6, 1.2, .5), (x, 0, -7.05), mat('kaki bejana', '#5e6878', .5, logam=.5), .1) for x in (-2.8, 2.8)]
    me = None; random.seed(4)
    _biji(64, lambda a: (a.uniform(-2.65, 2.65), a.uniform(-.2, .5), -4.95 + a.random() * 1.15), '#b3bc83', 6, 0, .52)
    q = mat('kilap kaca', '#ffffff', .1, alfa=.16); lempeng([(-2.2, 3.4), (-1.3, 3.8), (-2.0, -1.4), (-2.6, -1.4)], .02, q, (0, -.9, -.6), (pi / 2, 0, 0), tumpul=.005)
    _cahaya_gambar(2.4); kamera_datar(15, 0, (0, 0, -.15)); return dict(tembus=True)
def s10h_bunsen():
    """Pembakar Bunsen, 90 x 100; mulut tabungnya di (45, 14)."""
    k = mat('kuningan bunsen', '#d3a548', .25, logam=1); b = mat('besi bunsen', '#4b5361', .5, logam=.4); bubut([(0, 0), (2.7, 0), (2.8, .15), (2.75, .5), (1.2, .95), (.7, 1.3), (0, 1.3)], b, (0, 0, -4.8)); silinder(.62, 1.5, (0, 0, -3.6), k, .05); silinder(.92, 1.1, (0, 0, -2.2), b, .08); silinder(.3, .05, (0, -.93, -1.65), mat('lubang udara', '#15181f', .9), .01, (pi / 2, 0, 0)); [kubus((.09, .08, 1.0), (.92 * sin(q), -.92 * cos(q), -1.65), mat('gerigi', '#6b7484', .4, logam=.5), .02, (0, 0, q)) for q in (-1.3, -1.0, -.7, .7, 1.0, 1.3)]
    bubut([(0, 0), (.55, 0), (.55, 4.5), (.66, 4.55), (.66, 4.75), (.42, 4.75), (.42, 4.4), (0, 4.4)], k, (0, 0, -1.15)); pipa([(-.5, 0, -3.1), (-1.6, 0, -3.1), (-2.8, 0, -3.3), (-3.6, 0, -4.2), (-4.6, 0, -4.4)], .3, mat('selang', '#d8603a', .5)); _cahaya_gambar(2.4); kamera_datar(10, 0); return dict(tembus=True)
def s10h_nyala():
    """Lima nyala dari kurang udara (kuning, berjelaga) sampai cukup udara (biru), 5 kotak berukuran 50 x 110."""
    a = random.Random(4)
    def lidah(x, t, r, m, s=0, miring=0):
        P = [(r * sin(pi * u ** .55) ** .85 * (1 - .3 * u), t * u) for u in [j / 22 for j in range(23)]]; P[0] = (0, 0); P[-1] = (0, t); o = bubut(P, m, (x + s, 0, -5.4), seg=40, rot=(0, miring, 0), sudut=0); o.visible_shadow = False
    def warna_(n, *w): return nyala_bahan(n, *w)
    k1 = warna_('nyala kuning', '#ffb81e', 1.5, 1, .8, True, '#ff5a08'); k2 = warna_('nyala inti kuning', '#fff0a8', 2.0, .95, 1.0); j = nyala_bahan('nyala jingga', '#4a80ff', 1.4, 1, .8, True, '#ffa818'); u1 = nyala_bahan('nyala biru muda', '#2f70ff', 1.5, .95, .8, True, '#6a90ff'); u2 = nyala_bahan('nyala biru', '#1650f0', 1.8, 1, .7, True, '#2f74ff'); inti = nyala_bahan('nyala inti biru', '#a8e4ff', 2.6, 1, .9)
    lidah(-10, 9.4, 1.5, k1, 0, .05); lidah(-10, 7.6, 1.15, k1, .45, .1); lidah(-10, 5.6, .8, k2, 0, .03); [setattr(o, 'visible_shadow', False) for o in kepulan(-9.6, 0, 2.6, 2.4, .42, '#33353b', 9, (.1, 0), .5, 7)]
    lidah(-5, 8.6, 1.35, k1, 0, -.03); lidah(-5, 5.4, .8, k2); lidah(0, 7.6, 1.15, j); lidah(0, 3.6, .6, inti); lidah(5, 7.0, 1.0, u1); lidah(5, 3.4, .5, inti); lidah(10, 6.6, .92, u2); lidah(10, 3.1, .5, inti)
    langit([(-1, '#000000'), (1, '#0c0e14')], .1); kamera_datar(25, 0); return dict(tembus=True)
def s10h_tangki():
    """Tangki kaca dengan tutup baja, 110 x 150; isinya digambar kode di belakangnya."""
    m = mat('baja tangki', '#b9c1cc', .28, logam=.85); wadah(4.4, 11.6, .18, kaca_jernih('kaca tangki', '#7fb0c8', .5, .05, 2.0), (0, 0, -6.0), bulat=.3); silinder(4.75, 1.0, (0, 0, -7.1), m, .15); silinder(4.75, .9, (0, 0, 5.4), m, .15); silinder(1.2, .7, (0, 0, 6.3), m, .1); [antara((x, -4.55, -6.4), (x, -4.55, 5.8), .12, m) for x in (-2.6, 2.6)]
    _cahaya_gambar(2.4); kamera_datar(15, 0); return dict(tembus=True)
def s10h_wujud():
    """Empat wujud: garam (s), air (l), gas di balon (g), dan larutan (aq), 4 kotak berukuran 84 x 84."""
    a = random.Random(3); g = kaca_jernih(); gr = mat('garam', '#fbfbf8', .35, lapis=.6, sss=.1); bubut([(0, 0), (1.6, 0), (2.9, .75), (2.95, .95), (2.7, .95), (1.5, .25), (0, .25)], mat('cawan', '#7fa3d6', .4, lapis=.6), (-12.6, 0, -3.2))
    for i in range(330): q, d = a.uniform(0, 6.3), 2.2 * a.random() ** .5; h = 1.9 * (1 - d / 2.4) * a.uniform(.45, 1); u = a.uniform(.2, .36); kubus((u, u, u), (-12.6 + d * cos(q), d * sin(q), -2.6 + h), gr, .03, tuple(a.uniform(0, 1.5) for _ in range(3)))
    for x, w, al in ((-4.2, '#bfe3f2', .45), (12.6, '#2f7fe0', .62)): wadah(2.1, 5.6, .14, g, (x, 0, -3.3), bulat=.3); silinder(1.94, 3.7, (x, 0, -3.1), cairan('cairan wujud' + w, w, al), .08)
    for i in range(16): u = a.uniform(.12, .26); kubus((u, u, u), (12.6 + a.uniform(-1.4, 1.4), a.uniform(-1.3, -.4), -2.85 + a.random() * .25), mat('kristal biru', '#1c5fc4', .2, lapis=.8), .03, tuple(a.uniform(0, 1.5) for _ in range(3)))
    bk = mat('balon', '#e8503f', .18, lapis=1, sss=.2); bubut([(0, -.05), (.18, .1), (.2, .3), (1.0, 1.05), (1.85, 2.2), (2.15, 3.4), (1.95, 4.6), (1.3, 5.5), (.6, 5.9), (0, 6.0)], bk, (4.2, 0, -2.3), seg=80, sudut=0); bubut([(.05, .1), (.34, -.22), (0, -.2)], bk, (4.2, 0, -2.35)); pipa([(4.2, 0, -2.5), (4.45, 0, -3.0), (4.0, 0, -3.5), (4.3, 0, -4.0)], .05, mat('tali balon', '#8d95a5', .7))
    for o in kol.objects:
        if o.type in ('MESH', 'CURVE'): o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(33.6, 8, (0, 0, -1.3)); return dict(tembus=True)

def _palem(x, y, z=0, s=1, benih=1):
    """Pohon kelapa sawit."""
    a = random.Random(benih); b = mat('batang sawit', '#7d6242', .95, benjol=.8, frek=5, jarak=.12); d = mat('pelepah', '#4f8f3a', .7, ragam=.3, gelap='#3a7230'); antara((x, y, z), (x, y, z + 4.6 * s), .52 * s, b, .4 * s)
    for i in range(24):
        q = i * 2.39996; n = 1.25 - 1.05 * i / 24; L = (3.0 + a.uniform(-.2, .3)) * s; T = []
        for j in range(9): u = j / 8; T.append((x + cos(q) * L * u * (1 - .1 * u), y + sin(q) * L * u * (1 - .1 * u), z + 4.6 * s + L * (n * u - .82 * u * u)))
        pipa(T, .05 * s, d, ujung=lambda w: 1.2 - w)
        for j in range(1, 9):
            p, r = Vector(T[j]), Vector((-sin(q), cos(q), 0))
            for t in (-1, 1): l = 1.15 * s * (1 - .5 * j / 8); jala('anak daun', [p - Vector((cos(q), sin(q), 0)) * .17 * s, p + Vector((cos(q), sin(q), 0)) * .17 * s, p + r * t * l + Vector((cos(q) * .35, sin(q) * .35, -.3)) * l], [(0, 1, 2)], d, halus=False)
    for q in (-2.2, -1.4, -.7): _sawit((x + .62 * s * cos(q), y + .62 * s * sin(q), z + 3.7 * s), .32 * s, 70, 4)
def s10h_siklus():
    """Latar diagram karbon: kebun sawit, truk, dan sumur minyak dengan lapisan minyak di bawah tanah, 360 x 210."""
    t = mat('tanah potong', '#a07a50', .95, ragam=.45, frek=.9, benjol=.3); kubus((36, 6, 4.6), (0, 1, -8.3), t, .15); kubus((36.1, 6.1, .5), (0, 1, -5.9), mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=2), .15); kubus((13.5, 1.6, .35), (-.2, -1.3, -5.62), mat('jalan', '#555c69', .95), .05)
    _palem(-14.2, .8, -5.7, 1.02, 1); _palem(-9.6, 2.6, -5.7, .84, 3)
    m = mat('minyak bumi', '#1d1b20', .15, lapis=1); profil([(8.0, -9.9), (9.6, -8.9), (12.4, -8.7), (15.4, -9.0), (16.8, -9.8), (14.4, -10.3), (10.4, -10.35)], .3, m, -2.05, .08)
    b = mat('baja pompa', '#d0453a', .45, lapis=.4); k = mat('besi pompa', '#4b5361', .5, logam=.4); kubus((6.4, 2.2, .35), (12.6, .6, -5.55), mat('beton', '#c9c8c1', .9), .06); [antara((12.6 + s_ * 1.2, .6 + v, -5.4), (12.6, .6 + v * .4, -1.4), .16, k) for s_ in (-1, 1) for v in (-.7, .7)]
    antara((9.7, .6, -.85), (15.5, .6, -1.95), .26, b); bubut([(0, -.5), (1.35, -.5), (1.35, .5), (0, .5)], b, (9.6, .6, -1.1), rad(100), rad(260), rot=(pi / 2, 0, 0), seg=30); antara((8.42, .6, -1.5), (8.42, .6, -5.4), .06, k); antara((8.42, -.6, -5.6), (8.42, -1.95, -9.4), .09, k); silinder(.95, .5, (15.3, .3, -3.3), k, .08, (pi / 2, 0, 0)); antara((15.4, .4, -1.95), (15.6, .4, -3.3), .13, k); kubus((1.7, 1.5, 1.3), (15.4, .7, -4.7), b, .1)
    with Kumpul() as g:
        w = mat('truk', '#2f62d9', .3, lapis=.8); kubus((2.2, 2.2, 2.3), (2.6, 0, 1.75), w, .22); kubus((1.1, 2.24, .95), (3.0, 0, 2.2), mat('kaca truk', '#26334a', .1, lapis=1), .12); kubus((5.4, 2.4, 3.0), (-1.5, 0, 2.1), mat('bak truk', '#eceff2', .5, lapis=.3), .12); kubus((7.8, 1.9, .35), (-.1, 0, .72), k, .05); [silinder(.62, .5, (x, -.85, .62), mat('ban', '#22252d', .85), .12, (pi / 2, 0, 0)) for x in (-3.2, -1.7, 2.5)]; [silinder(.3, .52, (x, -.85, .62), mat('velg', '#c9ced6', .3, logam=.9), .05, (pi / 2, 0, 0)) for x in (-3.2, -1.7, 2.5)]
    induk(g.isi, (.1, -1.2, -5.45), (0, 0, 0), .92); _cahaya_gambar(2.6); kamera_datar(36, 8); return dict(tembus=True)
def s10h_poster():
    """Dua belas ikon prinsip, 4 x 3 kotak berukuran 90 x 110; tulisannya ditambahkan kode di bawah tiap ikon."""
    a = rad(33)
    for k in range(1, 13):
        with Kumpul() as g: _ubin_ikon(k, 0, 0, 1.22)
        i, j = (k - 1) % 4, (k - 1) // 4; e = next(o for o in g.isi if o.type == 'EMPTY' and o.parent is None); t = 16.5 - 11 * j - 4.15; e.location = (-13.5 + 9 * i, t * sin(a), t * cos(a) - .3)
        for o in g.isi:
            if o.type != 'EMPTY': o.visible_glossy = False
    _cahaya_gambar(2.4); kamera_datar(36, 33); return dict(tembus=True)
