"""Gambar untuk Matematika 1 Kelas 7, Bilangan Bulat. Awalan bb7s_ untuk pembuka dan cerita, bb7_ untuk benda alat dan diagram.
Di seluruh bab: biru = positif, jingga = negatif, krem = nol."""
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import kapsul, profil, cakram
from adegan_sampul8 import _siang, _padang, _pepohonan, _meja, _angka
from adegan_gelombang8 import _cerah, _meja_tua, _terang, _pelat, halus
from adegan_campuran8 import _acak, _butiran, _gundukan, _gradasi, _kotak_sel
from adegan_tekanan8 import _boneka, _tegak, _caping, _topi_kain, _awan, _camar, _ikan8, _pot, _paving, _air_dalam, _nn
from adegan_kesebangunan import lempeng
from adegan_ekologi7 import _rumpun, _batu, _karang, _ikan

V = Vector
POS, NEG, NOL = '#2f62d9', '#ee8a24', '#fff3d6'
def _w(n): return POS if n > 0 else NEG if n < 0 else NOL
def _tulis(n): return str(n).replace('-', '−')

# ---------- pembuka 1 sampai 4 ----------
def _sampan(L=5.0, W=1.3):
    """Sampan kayu menghadap kanan; garis airnya di z = 0."""
    k = kayu('sampan', '#b9743c', '#7d4a24', .7, 'X', .5, .25); f = lambda u: max(0, 1 - abs(2 * u - 1) ** 2.8) ** .8
    def badan(u, v): a = (v - .5) * pi; return ((u - .5) * L, sin(a) * (W / 2 * f(u) + .02), .5 - .72 * cos(a) * (.25 + .75 * f(u)) + .42 * abs(2 * u - 1) ** 2.6)
    lembar(badan, 48, 16, k, tebal=.07); [pipa([badan(i / 30, s) for i in range(31)], .05, mat('tepi sampan', '#f3e3c2', .5)) for s in (0, 1)]
    for u in (.3, .62): kubus((.34, W * f(u) * .96, .07), ((u - .5) * L, 0, .34), kayu('bangku', '#d9a566', '#a9743f', 1, 'Y'), .02)
def bb7s_sungai():
    """Papan ukur di tepi sungai. Muka airnya tepat di angka 0, tetapi sampan nelayan tetap mengapung."""
    r = _acak(4); om = lambda x, y: .022 * _nn(x * .9, y * 1.8, 1) * min(1, max(.15, (y + 1.4) / 3)); tanpa_bayang(lembar(lambda i, j: ((x := (i - .5) * 44), (y := -8 + 17 * j), om(x, y)), 260, 150, mat('air sungai', '#3c8f9c', .07, lapis=1, benjol=.35, frek=2.2, jarak=.05, ragam=.4, gelap='#2f7a80', frek2=.35, alfa=.93))); kubus((60, 17, .2), (0, .5, -1.9), mat('dasar sungai', '#7d6a4c', .95), 0)
    # tepi seberang
    hj = mat('tepi sungai', '#86b55f', .95, ragam=.4, gelap='#5f9448', frek=1.2, benjol=.3, jarak=.05); lembar(lambda i, j: ((x := (i - .5) * 90), 8.2 + .7 * _nn(x * .25, 2) + 60 * j ** 2, -.25 + 1.0 * min(1, j * 9) ** .6 + 1.4 * j), 120, 60, hj); [_batu(-14 + .62 * i + r.uniform(-.2, .2), 8.2 + .7 * _nn((-14 + .62 * i) * .25, 2) - .1, .05, r.uniform(.16, .36), r.choice(('#a9a398', '#8f8a80'))) for i in range(46)]
    for x, y, w, a in ((-2.6, 14.5, '#f3e7d3', '#c25d3c'), (9.6, 15.5, '#dfe9ef', '#5e7f9e')): rumah(x, y, .9, 5.2, 4, 2.7, w, a)
    [pohon(x, y, .8, s) for x, y, s in ((-9.5, 13, 1.5), (3.2, 13.2, 1.25), (15, 15, 1.7), (-15, 16, 1.8), (6, 21, 2.0))]; [cemara(x, 25, 1, 8) for x in (-19, -6.5, 1.5, 13, 21)]
    # dermaga, anak yang menunjuk
    k = kayu('dermaga', '#c08a54', '#835733', .8, 'Y', .7, 0); [kubus((.36, 2.2, .1), (-8.6 + .385 * i, -.3, .42 + .01 * (i % 2)), k, .02) for i in range(15)]; tg = kayu('tiang dermaga', '#8a6040', '#5b3c26', 1, 'Z', .8, 0); [silinder(.12, 2.56, (x, y, -1.8), tg, .03) for x in (-3.55, -5.6, -7.7) for y in (-1.25, .65)]; [kubus((5.6, .1, .16), (-6.0, y, .28), tg, .02) for y in (-1.25, .65)]
    with Kumpul() as g: _tegak(-3.7, -.35, -.35, .84, ((1.62, .1, 1.05), (.12, .62, -.2)), baju='#d9493a', celana='#2f4468'); _tegak(-4.9, .1, -.2, .84, baju='#f3c02e', celana='#5a4a86', kuncir=True, kulit='#a86f48', rambut='#17130f')
    induk(g.isi, (0, 0, .48))
    # papan ukur: satu langkah 0,92 satuan, garis nolnya tepat di muka air
    h = .92; X, Y = -.75, -2.1; bp, ht = mat('papan ukur', '#fdfdf8', .45, lapis=.4), mat('angka ukur', '#17223c', .6); kubus((.18, .14, 5.4), (X, Y + .12, .55), tg, .02); kubus((.92, .08, 4.9), (X, Y, .55), bp, .03); kubus((.98, .14, .1), (X, Y, 3.03), mat('tutup papan', '#d9493a', .5), .02)
    for i in range(-8, 16): kubus((.62 if i % 5 == 0 else .2, .012, .05 if i % 5 == 0 else .042), (X + .44 - (.31 if i % 5 == 0 else .1), Y - .042, i * h / 5), mat('garis merah', '#d9493a', .6) if i == 0 else ht, 0)
    for n in (0, 1, 2): _angka(str(n), .62, (X - .12, Y - .05, n * h + .33), '#d9493a' if n == 0 else '#17223c')
    # sampan dan nelayan
    with Kumpul() as g:
        _sampan(); _boneka((-.55, 0, .52), (-.48, 0, 1.36), [(.20, -.42, 1.12), (-.02, -.36, 1.52)], [(.42, -.2, .06), (.42, .2, .06)], 0, s=.9, baju='#37a06b', celana='#4a3f38', kulit='#8a5a3a', topi=_caping); d = kayu('dayung', '#d9a566', '#a9743f', 1, 'Z'); antara((-.22, -.32, 1.86), (.74, -.78, .02), .035, d); kubus((.2, .05, .6), (.86, -.84, -.2), d, .02, (0, -.5, 0))
        bubut([(0, 0), (.3, 0), (.36, .34), (.32, .34), (.27, .05), (0, .05)], kayu('keranjang', '#d8ac68', '#a77a3c', 3, 'X', .8, 0), (1.15, 0, .16))
    induk(g.isi, (3.15, .75, -.02), (0, 0, .16))
    with Kumpul() as g: _rumpun(22, 5.0, '#6aa845', 2.4)
    for x, y, s in ((-6.4, -2.6, .2), (-7.3, -2.1, .24), (6.9, 6.6, .22), (-1.8, 7.4, .2)):
        for o in g.isi: c = o.copy(); c.parent = None; c.matrix_world = Matrix.Translation((x, y, .0)) @ Matrix.Rotation(x, 4, 'Z') @ Matrix.Scale(s, 4) @ o.matrix_basis; kol.objects.link(c)
    [setattr(o, 'hide_render', True) for o in g.isi]; _awan(-16, 60, 13, 1.6, 3); _awan(12, 60, 15, 1.9, 6); _cerah((.45, .6, -.66), 3.3); kamera((.35, -10.6, 2.75), (.05, 0, .95), 35); return dict(terang=.1)

def bb7s_ikan():
    """Penampang laut: tali bertanda tiap 1 meter diulur dari sampan. Ikan kuning di 3 meter, ikan biru di 9 meter di bawah permukaan. 1 meter = 0,5 satuan."""
    r = _acak(9); m, zk, D, yb = .5, -1.95, 17.0, 5.0; za = zk - zk * (D + yb) / (D - .7); kubus((60, .1, 9 + za), (0, yb, (za - 9) / 2), _air_dalam('air laut', [(0, '#0d4f86'), (.25, '#1470a8'), (.62, '#2a9fcc'), (.9, '#6fd3e2'), (1, '#b2eef0')], -7.4, za, (-3.5, 9), 1.0, .5), 0); kubus((60, .1, 12), (0, yb + .3, za + 5.8), _gradasi('#d7f0ff', '#4f9fe8', za, za + 4), 0)
    ds = lambda x, y: -6.15 + .22 * _nn(x * .3, y * .4, 2) + .04 * sin(x * 3 + 2 * _nn(x, y)) + .03 * y; lembar(lambda i, j: ((x := (i - .5) * 34), (y := -5 + 10 * j), ds(x, y)), 240, 70, mat('pasir', '#e8cf98', .95, ragam=.4, gelap='#c2a066', frek=2, benjol=.4, jarak=.03)); lembar(lambda i, j: ((x := (i - .5) * 40), yb - .1, za + .05 * sin(x * 1.6) + .03 * sin(x * 3.7) - .10 * (1 - j)), 260, 1, pijar('garis air', '#f1fdff', 1.6))
    with Kumpul() as g: [_karang(*q) for q in ((-6.6, 1.2, '#ef7a5c', .8), (-5.5, .4, '#f3b24a', .55, 1), (7.0, 1.0, '#c07ad6', .85), (5.6, 1.6, '#f0925a', .55, 1))]
    induk(g.isi, (0, 0, -6.12)); [_batu(x, y, ds(x, y) + .1, e, '#8f9a94') for x, y, e in ((-7.8, 1.8, .7), (-3.9, 2.0, .36), (7.9, 1.6, .7), (1.2, 2.4, .42))]; rl = [mat('lamun%d' % i, w, .6, sss=.1) for i, w in enumerate(('#4fae5b', '#79c257'))]
    for i in range(120): x = r.choice((-6.2, -2.8, 4.6, 6.4)) + r.gauss(0, .45); y = r.uniform(-.6, 1.8); h = r.uniform(.4, .95); z = ds(x, y); b = r.uniform(-.25, .25); lembar(lambda u, v: (x + (u - .5) * .07 * (1 - v ** 3) + b * v * v + .05 * sin(v * 5 + x), y, z - .04 + h * v), 1, 8, rl[i % 2])
    # sampan, anak yang mengulur tali, tali bertanda
    with Kumpul() as g: _sampan(5.2, 1.4); _boneka((-.75, 0, .5), (-.6, 0, 1.36), [(.28, -.35, 1.02), (.18, -.15, 1.18)], [(.2, -.24, .02), (.2, .24, .02)], 0, s=.95, baju='#d9493a', celana='#2f4468', tunduk=.25)
    induk(g.isi, (-.27, -.55, .02), (0, 0, 0), .8); t = mat('tali', '#fbf3dc', .9, benjol=.5, frek=30); antara((0, -1.17, .78), (0, -1.17, -10.6 * m), .035, t); antara((-.10, -.80, .90), (0, -1.17, .78), .035, t); bubut([(0, 0), (.16, .02), (.17, .26), (.05, .4), (0, .4)], mat('bandul', '#59606e', .35, logam=.8), (0, -1.17, -10.6 * m - .38))
    for i in range(1, 11): kubus((.42 if i in (3, 9) else .26, .1, .11), (0, -1.17, -i * m), mat('tanda tali %d' % (i % 2), ('#fffdf6', '#e8412f')[i % 2], .5, pijar=.12), .03)
    with Kumpul() as g: _ikan('#fbb51c', '#ffe08a', .6, ((1.05, '#fffdf6'), (-.55, '#fffdf6')))
    induk(g.isi, (-1.75, -1.1, -3 * m), (0, 0, -.12), .36)
    with Kumpul() as g: _ikan('#3f74ee', '#ffd84a', .55, ((.2, '#ffd84a'),))
    induk(g.isi, (1.8, -1.1, -9 * m), (0, 0, pi + .12), .36); gb = mat('gelembung', '#f2fdff', .05, lapis=1, alfa=.5, pijar=.3); [bola(r.uniform(.03, .07), (cx + r.uniform(-.12, .12), -.9, cz + .22 * i), gb, seg=14) for cx, cz in ((-.72, -1.15), (.75, -4.1)) for i in range(4)]
    ik = pijar('ikan jauh', '#1d7fb4', 1); [bola(s, (x, 4, z), ik, (1.9, .3, .62), 14) for x, z, s in [(r.gauss(-5.6, .9), r.gauss(-3.6, .3), r.uniform(.07, .1)) for _ in range(14)] + [(r.gauss(5.4, .9), r.gauss(-1.7, .25), r.uniform(.07, .1)) for _ in range(12)]]
    _camar(4.3, -1, 1.45, .7, pi - .35); _camar(5.9, 1, 1.9, .5, pi - .2, .8); _awan(-6.6, 4.6, 1.75, .45, 3, pj=.6); _awan(2.9, 4.8, 2.1, .36, 6, pj=.6); langit([(-1, '#0f4c80'), (0, '#7fd0ea'), (1, '#e8f7ff')], .8); matahari((.35, .7, -.75), 2.6, '#fff3da', 3); lampu((-4, -10, 3), 900, 7, '#e2f8ff', (0, 0, -2)); lampu((3, -9, -4), 420, 6, '#bfeaff', (1, 0, -4)); kamera((0, -D, zk), (0, 0, zk), 40); return dict(terang=.1)

def _petak(x, y, n, u=1.0, dalam=1.75, z=0):
    """Satu petak garis bilangan di lantai."""
    kubus((u * .95, dalam, .05), (x, y, z + .02), mat('petak%d' % n, campur(_w(n), '#ffffff', .12 if n else 0), .8, ragam=.25, gelap=campur(_w(n), '#6a5a48', .2), frek=5), .015); _angka(_tulis(n), .66, (x - (.06 if n < 0 else 0), y - .42, z + .052), '#24407c' if n == 0 else '#ffffff', (0, 0, 0))
def bb7s_lompat():
    """Garis bilangan dari petak bernomor di halaman sekolah. Seorang anak berdiri di 0, temannya memegang bendera kecil."""
    kubus((60, 13, .1), (0, 1.0, -.05), _paving('halaman', '#e6d6b4', '#d9c69f', '#bfa980', .55, .5, .25), 0); _padang(z=-.12); u = 1.06
    for n in range(-6, 6): _petak(n * u, 0, n, u)
    kubus((12 * u + .16, .09, .03), (-.5 * u, .96, .02), mat('garis tepi', '#fffdf5', .8), 0); kubus((12 * u + .16, .09, .03), (-.5 * u, -.96, .02), mat('garis tepi', '#fffdf5', .8), 0)
    _tegak(-.02, .42, -.1, .98, ((.85, -.55, 1.15), (-.75, .75, .75)), ((.42, -.27), (-.38, .27)), baju='#37a06b', celana='#33415c'); _tegak(-4.6, 2.3, -.9, .92, ((.5, -.75, 1.2), (.12, .62, -.2)), baju='#7a4fc4', celana='#33415c', kuncir=True, kulit='#a86f48', rambut='#17130f'); _tegak(3.9, 2.2, -2.3, .92, baju='#f3c02e', celana='#2f4468', kulit='#dba77c')
    # gedung sekolah di belakang
    d, l = mat('dinding sekolah', '#f4e6c8', .9), mat('lis sekolah', '#c25d3c', .7); kubus((22, 3, 4.2), (0, 9.5, 2.1), d, .04); kubus((22.6, 4.6, .3), (0, 9.2, 4.35), l, .06); kubus((22, .08, .7), (0, 7.97, .35), mat('kaki dinding', '#5fa3a0', .8), 0); [kubus((22.6, .3, .3), (0, 6.5, 4.05), l, .04)]; [silinder(.13, 4.0, (x, 6.6, 0), mat('tiang', '#fbf6ea', .7), .02) for x in (-9.6, -5.8, -2, 1.8, 5.6, 9.4)]; kubus((22.6, 2.2, .16), (0, 7.2, .08), mat('teras sekolah', '#c9b8a0', .9), .03)
    for x in (-7.7, -3.9, 3.7, 7.5): kubus((2.1, .1, 1.4), (x, 7.96, 2.3), mat('jendela', '#5d86a8', .15, lapis=1), .03); [kubus((.08, .14, 1.4), (x + a, 7.92, 2.3), mat('kusen', '#fbfaf5', .6), .01) for a in (-1.05, 0, 1.05)]; [kubus((2.2, .14, .08), (x, 7.92, 2.3 + a), mat('kusen', '#fbfaf5', .6), .01) for a in (-.7, .7)]
    kubus((1.5, .1, 2.6), (-.1, 7.96, 1.35), kayu('pintu', '#b9743c', '#7d4a24', 1, 'Z'), .03); [_pot(x, 5.6, .0, .42, w, i) for i, (x, w) in enumerate(((-7.6, '#c96a45'), (7.4, '#4f7fb8'), (-3.4, '#d9a83c')))]; [pohon(x, y, 0, s) for x, y, s in ((-11.5, 7, 1.7), (12.2, 7.5, 1.8), (-7, 16, 2.4), (8, 17, 2.5))]
    _cerah((.42, .62, -.66), 3.2); kamera((-.3, -8.6, 4.7), (-.5, .75, .72), 31); return dict(terang=.08)

def _kartu(n, w=.98, h=1.36):
    """Kartu bernomor berdiri tegak, muka menghadap kamera, kakinya di z = 0."""
    kubus((w, .05, h), (0, 0, h / 2), mat('tepi kartu', '#fffdf6', .55, lapis=.3), .05, seg=5); kubus((w - .16, .056, h - .16), (0, 0, h / 2), mat('muka kartu%d' % n, _w(n), .5, lapis=.3), .04, seg=5); _angka(_tulis(n), .78, (-.05 if n < 0 else 0, -.034, h / 2), '#ffffff' if n else '#24407c')
def bb7s_kartu():
    """Permainan kartu di meja: kartu 6 dan 3 di rak kayu, dan kartu −4 sedang diambil teman."""
    k = kayu('rak kartu', '#c98d52', '#8a5a30', .8, 'X', .45, .3); kubus((3.9, .62, .26), (-.2, -.75, .13), k, .06); kubus((3.9, .1, .2), (-.2, -1.02, .3), k, .03)
    for x, n in ((-1.42, 6), (-.22, 3)):
        with Kumpul() as g: _kartu(n)
        induk(g.isi, (x, -.78, .2), (-.12, 0, 0))
    with Kumpul() as g: _kartu(-4)
    induk(g.isi, (1.16, -.80, .62), (-.1, .17, 0))
    _boneka((-2.95, .55, -.62), (-2.85, .45, .86), [(-2.3, -.55, .14), (-3.45, -.75, .14)], [(-2.9, .4, -2.4), (-3.2, .4, -2.4)], -.75, -.62, .14, 1.5, '#2f8f8a', '#33415c'); _boneka((2.75, .55, -.62), (2.62, .42, .90), [(3.1, -.78, .14), (1.62, -.74, 1.72)], [(2.7, .4, -2.4), (3.0, .4, -2.4)], pi + .75, pi + .62, .10, 1.5, '#d9493a', '#33415c', kuncir=True, rambut='#17130f', kulit='#a86f48')
    kubus((9.4, 3.2, .16), (0, -1.0, -.08), kayu('meja main', '#d9a566', '#a9743f', .6, 'X', .42, .3), .05)
    for i, a in enumerate((.3, .12, -.06)): kubus((.98, 1.36, .03), (2.75 + .02 * i, -1.62, .02 + .035 * i), mat('punggung kartu', '#7a4fc4', .5, lapis=.3), .04, (0, 0, a))
    kubus((.5, .8, .01), (2.79, -1.62, .108), mat('hias punggung', '#b79aec', .5), 0, (0, 0, -.06)); [silinder(.22, .08, (-2.75 + .05 * (i % 2), -1.55 + .04 * (i % 3), .08 * i), mat('keping skor%d' % (i % 2), ('#f3c02e', '#e0a51c')[i % 2], .4, lapis=.4), .02) for i in range(5)]
    # kamar: dinding, jendela, rak buku
    kubus((30, .3, 14), (0, 4.6, 2), mat('dinding kamar', '#bfe0d6', .95), 0); kubus((2.6, .1, 2.0), (-3.9, 4.42, 2.5), mat('langit jendela', '#cfeaff', .3, pijar=1.1), 0); [kubus(u, p, mat('kusen', '#fbfaf5', .5), .03) for u, p in (((2.9, .2, .14), (-3.9, 4.4, 3.52)), ((2.9, .3, .14), (-3.9, 4.36, 1.48)), ((.14, .2, 2.1), (-5.25, 4.4, 2.5)), ((.14, .2, 2.1), (-2.55, 4.4, 2.5)), ((.08, .16, 2.0), (-3.9, 4.4, 2.5)))]
    rk = kayu('rak buku', '#b9783f', '#80502a', 1, 'X', .5, .2); [kubus((3.4, .7, .12), (3.7, 4.1, z), rk, .02) for z in (1.35, 2.75)]; r = _acak(2)
    for z in (1.41, 2.81):
        x = 2.15
        while x < 5.1: b, t = r.uniform(.16, .3), r.uniform(.72, 1.05); kubus((b - .02, .5, t), (x + b / 2, 4.05, z + t / 2), mat('buku' + str(r.randint(0, 5)), r.choice(('#d9493a', '#2f62d9', '#f0a02e', '#37a06b', '#7a4fc4', '#f4ead2')), .6), .02); x += b
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, -6, 7), 900, 3.5, '#fff0d8', (0, 0, .6)); lampu((7, -4, 5), 260, 5, '#dbe8ff', (0, 0, .6)); kamera((-.15, -8.2, 2.9), (0, 0, .98), 38); return dict(terang=.1)

# ---------- pembuka 5 sampai 8 ----------
def bb7s_tandon():
    """Tandon kaca di halaman belakang; airnya menetes keluar lewat keran ke ember. Garis merah menandai tinggi air saat ini."""
    kubus((60, 40, .2), (0, 12, -.1), _paving('halaman belakang', '#d9c7a2', '#ccb78f', '#ae9a74', .5, .5, .25), 0); kubus((40, .4, 5), (0, 5.4, 2.5), mat('tembok', '#f6ead2', .95, benjol=.15, frek=10, ragam=.2, gelap='#ead9b8'), .03); kubus((40, .62, .22), (0, 5.4, 5.05), mat('kepala tembok', '#c96a45', .8), .06)
    X = -.35; b = kayu('rangka tandon', '#a8703f', '#6b4123', 1, 'Z', .6, .1); H = 1.55; [kubus((.26, .26, H), (X + p, q, H / 2), b, .04) for p in (-1.35, 1.35) for q in (-1.0, 1.0)]; [kubus((2.96, .2, .24), (X, q, .5), b, .04) for q in (-1.0, 1.0)]; kubus((3.5, 2.9, .2), (X, 0, H + .1), b, .05)
    z0 = H + .2; R, T, A = 1.42, 3.3, 1.95; tanpa_bayang(wadah(R, T, .07, kaca('kaca tandon', '#f4fdff', 0, 1.45), (X, 0, z0), dasar=.12, bulat=.12)); silinder(R - .075, A, (X, 0, z0 + .12), kaca('air tandon', '#58bdf4', 0, 1.33), .02); bubut([(R + .02, T - .1), (R + .10, T - .1), (R + .10, T + .06), (R + .02, T + .06)], mat('bibir tandon', '#2f8fc4', .4, lapis=.5), (X, 0, z0)); silinder(R + .12, .1, (X, 0, z0 - .02), mat('alas tandon', '#2f8fc4', .4, lapis=.5), .03); silinder(R - .12, .02, (X, 0, z0 + .085), mat('dasar tandon', '#dff4ff', .5, pijar=.35), .004)
    bubut([(R + .01, .02), (R + .09, .02), (R + .09, .40), (R + .05, .46), (R + .01, .46)], mat('gelang tandon', '#2f8fc4', .4, lapis=.5), (X, 0, z0), sudut=20)
    # pita ukur di dinding tandon: garis merah = tinggi air sekarang
    za = z0 + .12 + A; w, g = mat('pita ukur', '#fffdf5', .6), mat('garis pita', '#17223c', .7); kubus((.5, .03, 2.5), (X - .35, -R - .03, za - .1), w, .01); [kubus((.3 if i % 2 == 0 else .16, .012, .035), (X - .35 + (.09 if i % 2 == 0 else .16), -R - .05, za + .17 * i), g, 0) for i in range(-7, 7) if i]; kubus((.78, .02, .07), (X - .35, -R - .055, za), mat('garis merah', '#e0382a', .5, pijar=.15), .01); profil([(X - .98, za + .15), (X - .74, za), (X - .98, za - .15)], .05, mat('garis merah', '#e0382a', .5, pijar=.15), -R - .05, .01)
    # keran dan ember
    kn = mat('keran', '#d9a83c', .22, logam=1); xk = X + R; antara((xk - .1, -.35, z0 + .62), (xk + .62, -.35, z0 + .62), .09, kn); antara((xk + .55, -.35, z0 + .66), (xk + .55, -.35, z0 + .28), .085, kn); silinder(.05, .3, (xk + .28, -.35, z0 + .66), kn); kubus((.44, .09, .07), (xk + .28, -.35, z0 + 1.0), mat('gagang keran', '#e0382a', .4, lapis=.5), .03)
    pipa([(xk + .55, -.35, z0 + .3), (xk + .55, -.35, .95), (xk + .55, -.35, .5)], .035, mat('pancuran', '#c9ecfb', .05, lapis=1, alfa=.8, pijar=.12)); em = mat('ember', '#2f62d9', .4, lapis=.5); wadah(.62, .82, .05, em, (xk + .55, -.35, 0), bibir=.04); silinder(.56, .42, (xk + .55, -.35, .06), mat('air ember', '#7fc6e6', .05, lapis=1), .01); pipa([(xk + .55 + .62 * cos(pi * i / 12), -.35 - .25 * sin(pi * i / 12), .8 + .10 * sin(pi * i / 12) - .3 * sin(pi * i / 12)) for i in range(13)], .025, mat('gagang ember', '#c9ced8', .3, logam=1))
    _tegak(-3.75, -.5, .12, 1.12, ((1.25, -.2, 1.55), (.12, .62, -.2)), baju='#37a06b', celana='#33415c'); _pot(4.6, 3.6, 0, .62, '#c96a45', 1); _pot(6.1, 3.2, 0, .48, '#4f7fb8', 2); _pot(-6.2, 3.7, 0, .6, '#d9a83c', 3)
    sb = kayu('gagang sapu', '#d9a566', '#a9743f', 1, 'Z'); antara((3.55, 5.0, .75), (3.15, 5.12, 3.6), .045, sb); bubut([(.05, .95), (.16, .85), (.46, 0), (0, 0)], mat('ijuk', '#6b4a30', .95, benjol=1, frek=30), (3.63, 4.95, .02), rot=(0, -.13, 0)); [pohon(x, y, 0, s) for x, y, s in ((-7.5, 10, 2.2), (1.2, 11, 2.3), (8.5, 10, 2.1))]; [cemara(x, 18, 0, 9) for x in (-12, -3, 5, 13)]
    _cerah((.4, .7, -.64), 3.0); lampu((-6, -9, 6), 500, 5, '#fff3dc', (0, 0, 2.5)); kamera((-.2, -11.4, 3.3), (0, 0, 2.55), 37); return dict(terang=.08)

def _onde(x, y, z, r, b):
    """Onde-onde: bola goreng bertabur wijen."""
    a = _acak(b); bola(r, (x, y, z), mat('onde', '#c9862f', .55, sss=.15, benjol=.25, frek=7, jarak=.02, ragam=.5, gelap='#9c5f1c', frek2=2), goyang=.03, seg=40); T = []
    for i in range(130): c = 1 - 2 * (i + .5) / 130; q = i * 2.39996 + a.uniform(-.2, .2); s = (1 - c * c) ** .5; T.append((x + r * 1.005 * s * cos(q), y + r * 1.005 * s * sin(q), z + r * 1.005 * c, r * .055))
    return _butiran(T, mat('wijen', '#f7e4b4', .6), 'wijen', 1, (1.5, .9, .6))
def _kotak_kue(x, y, z, u=1.7, t=.62, putar=0, w='#fdfbf5'):
    """Kotak kue kosong yang terbuka; tutupnya tegak di belakang."""
    m, d = mat('karton', w, .85), mat('karton dalam', '#e8dcc2', .9)
    with Kumpul() as g:
        kubus((u, u, .04), (0, 0, .02), d, .01); [kubus(q, p, m, .012) for q, p in (((u, .04, t), (0, -u / 2, t / 2)), ((u, .04, t), (0, u / 2, t / 2)), ((.04, u, t), (-u / 2, 0, t / 2)), ((.04, u, t), (u / 2, 0, t / 2)))]; o = kubus((u, .04, u), (0, u / 2 + .20, t + u / 2 - .06), m, .012, (-.24, 0, 0)); kubus((u * .5, .012, .2), (0, -u / 2 - .025, t * .5), mat('stiker', '#d9493a', .6), .004)
    return induk(g.isi, (x, y, z), (0, 0, putar))
def bb7s_kue():
    """Dua belas onde-onde di nampan berlapis daun pisang dan lima kotak kue yang masih kosong."""
    k = kayu('nampan', '#c98d52', '#8a5a30', .8, 'X', .45, .3); X0, Y0 = -2.9, -.55; kubus((4.5, 3.5, .12), (X0, Y0, .06), k, .05); [kubus(u, p, k, .05) for u, p in (((4.5, .14, .36), (X0, Y0 - 1.72, .18)), ((4.5, .14, .36), (X0, Y0 + 1.72, .18)), ((.14, 3.5, .36), (X0 - 2.2, Y0, .18)), ((.14, 3.5, .36), (X0 + 2.2, Y0, .18)))]
    d = mat('daun pisang', '#4d9a45', .4, lapis=.4, benjol=.35, frek=16, jarak=.015, ragam=.35, gelap='#357a34'); lembar(lambda i, j: (X0 + (i - .5) * 4.15, Y0 + (j - .5) * 3.15, .15 + .015 * sin(i * 60) + .03 * sin(j * pi)), 60, 30, d, tebal=.02)
    for i in range(12): _onde(X0 + (i % 4 - 1.5) * 1.0, Y0 + (i // 4 - 1) * .98, .62, .45, i)
    for x, y, a in ((1.35, -1.15, .12), (3.75, -1.0, -.1), (1.1, 1.35, .05), (3.4, 1.5, -.06), (5.8, .6, -.2)): _kotak_kue(x, y, 0, putar=a)
    _meja('#dba96c', '#b07a42'); kubus((60, .3, 26), (0, 7.5, 9), mat('dinding dapur', '#e9d2a8', .95), 0); [kubus((1.5, .1, 1.5), (-9.2 + 1.56 * i, 7.3, .8 + 1.56 * j), mat('keramik dapur%d' % ((i + j) % 2), ('#7fc0b4', '#d9efe9')[(i + j) % 2], .25, lapis=.7), .04) for i in range(13) for j in range(2)]; lampu((0, -12, 9), 420, 8, '#fff6e6', (0, 0, 0)); kamera((-.2, -11.6, 6.4), (.15, .25, .62), 37); return dict(terang=.08)

def _kursi(w, b):
    """Kursi lipat aula menghadap kamera, kakinya di z = 0, lebar 0,8."""
    kubus((.74, .70, .09), (0, 0, .82), w, .035); kubus((.74, .08, .62), (0, .40, 1.42), w, .035, (-.12, 0, 0)); [antara((x, -.30, 0), (x, .38, 1.66), .032, b) for x in (-.36, .36)]; [antara((x, .42, 0), (x, -.24, .80), .032, b) for x in (-.33, .33)]; antara((-.34, .30, .24), (.34, .30, .24), .022, b)
def _salin(isi, tempat):
    """Menggandakan sekelompok benda ke banyak tempat [(x, y, z, putar, skala)] tanpa menggandakan jalanya."""
    bpy.context.view_layer.update()
    for x, y, z, a, s in tempat:
        M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(a, 4, 'Z') @ Matrix.Scale(s, 4)
        for o in isi: c = o.copy(); c.parent = None; c.matrix_world = M @ o.matrix_world; kol.objects.link(c)
    for o in isi: o.location.z -= 500
def bb7s_kursi():
    """Aula sekolah: 6 baris kursi, tiap baris 20. Satu kolom paling kanan berwarna jingga, akan dipakai panitia."""
    b = mat('rangka kursi', '#c9ced8', .3, logam=1); p, q = 1.02, 1.62; T = [((i - 9.5) * p, (j - 2.5) * q) for j in range(6) for i in range(20)]
    with Kumpul() as g: _kursi(mat('kursi biru', '#2f62d9', .45, lapis=.4), b)
    _salin(g.isi, [(x, y, 0, 0, 1) for x, y in T if x < 9 * p])
    with Kumpul() as g: _kursi(mat('kursi jingga', '#f0962e', .45, lapis=.4), b)
    _salin(g.isi, [(x + .55, y, 0, 0, 1) for x, y in T if x > 9 * p])
    kubus((70, 50, .2), (0, 8, -.1), kayu('lantai aula', '#d9ab74', '#b78650', .35, 'X', .32, .35), 0); kubus((60, .4, 14), (0, 11.5, 7), mat('dinding aula', '#efe6d2', .95), 0); kubus((23, 3.2, 1.0), (0, 9.7, .5), kayu('panggung', '#a8703f', '#6b4123', .5, 'X', .45, .3), .05)
    tr = mat('tirai', '#b8322c', .85, benjol=.1, frek=20); [lembar(lambda i, j, s=s, a=a: (s + a * 3.3 * i, 10.9 + .16 * sin(i * 34), 1.0 + 7.2 * j), 90, 4, tr, tebal=.04) for s, a in ((-11.4, 1), (11.4, -1))]; kubus((23.4, .5, .9), (0, 10.7, 7.4), mat('pelmet', '#8f2420', .8), .06); kubus((8.4, .12, 3.1), (0, 11.2, 3.5), mat('papan acara', '#24407c', .7), .05); _angka('PENTAS SENI', 1.0, (0, 11.1, 3.6), '#ffe9a8')
    antara((5.6, 9.2, 1.0), (5.6, 9.2, 2.7), .04, b); bola(.13, (5.6, 9.15, 2.78), mat('mikrofon', '#23262e', .5)); kubus((1.3, .8, 1.35), (7.3, 9.4, 1.68), kayu('mimbar', '#c98d52', '#965f33', 1, 'Z'), .05)
    _tegak(12.1, -.6, pi - .5, 1.2, ((1.45, -.25, 1.2), (.12, .62, -.2)), baju='#37a06b', celana='#33415c'); _tegak(13.6, 1.6, pi - .3, 1.2, baju='#d9493a', celana='#5a4a86', kuncir=True, kulit='#a86f48', rambut='#17130f')
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#eef4ff')], .75); lampu((-9, -10, 13), 4200, 7, '#fff0d8', (0, 2, 0)); lampu((10, -8, 11), 1500, 7, '#e6efff', (0, 2, 0)); lampu((0, 6, 9), 900, 3, '#fff0d0', (0, 11, 2)); kamera((1.6, -22.4, 11.0), (1.35, .9, 1.55), 34.5); return dict(terang=.08)

def _pensil(p, arah, w, L=2.7, r=.105):
    """Pensil segi enam rebah; p = ujung belakang, ujung runcingnya ke arah `arah` (radian)."""
    d = V((cos(arah), sin(arah), 0)); P = V(p); q = d.to_track_quat('Z', 'Y').to_euler(); bubut([(0, 0), (r, 0), (r, L), (0, L)], mat('pensil' + w, w, .35, lapis=.5), P, seg=6, rot=q, sudut=20); bubut([(r * .98, 0), (r * .32, .34), (0, .34)], kayu('kayu pensil', '#e8c08c', '#cf9c62', 2, 'Z'), P + d * L, seg=24, rot=q); bubut([(r * .33, 0), (0, .13)], mat('grafit', '#2b2d33', .5), P + d * (L + .34), seg=16, rot=q); bubut([(0, 0), (r * 1.06, 0), (r * 1.06, .2), (0, .2)], mat('logam pensil', '#d8b04a', .3, logam=1), P - d * .2, seg=24, rot=q); bubut([(0, 0), (r * .8, .02), (r, .1), (r, .2), (0, .2)], mat('penghapus', '#f08a8a', .8), P - d * .4, seg=24, rot=q)
def _harga(isi, x, y, putar=0, w='#fffdf5', u=.46, l=1.9):
    """Papan harga kecil yang berdiri di meja."""
    with Kumpul() as g: kubus((l, .05, .86), (0, 0, .43), mat('papan harga' + w, w, .7), .03, (-.22, 0, 0)); kubus((l, .05, .8), (0, .26, .38), mat('papan harga' + w, w, .7), .03, (.28, 0, 0)); _angka(isi, u, (0, -.045, .43), '#c2331f', (pi / 2 - .22, 0, 0))
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def bb7s_buku():
    """Meja toko alat tulis: satu buku tulis berharga Rp5.000 dan tiga pensil berharga Rp2.000 sebatang."""
    with Kumpul() as g:
        kubus((2.5, 3.3, .07), (0, 0, .035), mat('sampul belakang', '#1f4fb8', .6), .02); kubus((2.4, 3.2, .2), (.03, 0, .17), mat('isi buku', '#fdfaf0', .9, benjol=.3, frek=60, jarak=.004), .01); kubus((2.5, 3.3, .06), (0, 0, .30), mat('sampul buku', '#2f62d9', .5, lapis=.4), .02); kubus((.36, 3.31, .3), (-1.12, 0, .175), mat('punggung buku', '#f0a02e', .6), .03); kubus((1.5, .95, .012), (.18, .55, .334), mat('label buku', '#fffdf5', .7), .004); [kubus((1.1, .035, .006), (.18, .72 - .2 * i, .343), mat('garis label', '#8a93a8', .8), 0) for i in range(3)]
    induk(g.isi, (-3.0, .55, 0), (0, 0, .14)); _harga('Rp5.000', -3.0, -2.3, .06)
    for i, (w, x, a) in enumerate((('#d9493a', 1.35, 1.36), ('#f3b52a', 2.45, 1.50), ('#37a06b', 3.55, 1.64))): _pensil((x, -.95, .107), a, w)
    _harga('Rp2.000', 2.5, -2.35, -.05)
    # stoples pensil, penggaris, penghapus, dan kotak uang di belakang
    wadah(.7, 1.5, .06, mat('wadah pensil', '#37a06b', .5, lapis=.4), (5.6, 2.3, 0)); r = _acak(6)
    for i in range(9): a = 2 * pi * i / 9; w = ('#d9493a', '#2f62d9', '#f3b52a', '#7a4fc4')[i % 4]; antara((5.6 + .3 * cos(a), 2.3 + .3 * sin(a), .1), (5.6 + .62 * cos(a), 2.3 + .55 * sin(a), 2.2 + r.uniform(-.2, .25)), .075, mat('pensil' + w, w, .4, lapis=.4))
    [kubus((1.9, 1.35, .2), (-6.0 + .05 * (i % 2), 2.4, .1 + .205 * i), mat('tumpukan%d' % i, w, .6), .03, (0, 0, .06 * (i % 3) - .05)) for i, w in enumerate(('#d9493a', '#37a06b', '#f0a02e', '#7a4fc4', '#2f62d9'))]; kubus((3.6, .5, .05), (.2, 3.0, .03), mat('penggaris', '#f3d36a', .4, lapis=.4), .01, (0, 0, .2)); [kubus((.02, .14 if i % 5 else .24, .006), (.2 + cos(.2) * (-1.7 + .17 * i) + .14 * sin(.2), 3.0 + sin(.2) * (-1.7 + .17 * i) - .14 * cos(.2), .06), mat('garis penggaris', '#4a3a20', .8), 0, (0, 0, .2)) for i in range(21)]
    _meja(); kubus((60, .3, 26), (0, 7.5, 9), mat('dinding toko', '#f2c98a', .95), 0); [kubus((22, 1.1, .16), (0, 6.8, z), kayu('rak toko', '#c98d52', '#965f33', .5, 'X'), .03) for z in (.95,)]; [kubus((.3, .9, .9), (q, 6.8, .45), kayu('kaki rak', '#a8703f', '#6b4123', 1, 'Z'), .03) for q in (-9, -3, 3, 9)]; x = -9
    while x < 9: b, t = r.uniform(.3, .62), r.uniform(1.1, 1.8); kubus((b - .03, .8, t), (x + b / 2, 6.7, 1.03 + t / 2), mat('buku rak' + str(r.randint(0, 9)), r.choice(('#d9493a', '#2f62d9', '#f0a02e', '#37a06b', '#7a4fc4', '#f4ead2', '#2f8f8a')), .6), .02); x += b
    kamera((-.2, -10.6, 6.2), (.05, .35, .55), 38); return dict(terang=.08)

# ---------- pembuka 9 sampai 11 ----------
def bb7s_pot():
    """Dua puluh empat pot tanaman di halaman: 4 baris berisi 6. Satu pot di baris depan pecah."""
    kubus((60, 14.6, .2), (0, -.7, -.1), _paving('halaman pot', '#e2d3b2', '#d5c39d', '#b8a57f', .42, .5, .25), 0); P = [((i - 2.5) * 1.72 - .55, (j - 1.4) * 1.62) for j in range(4) for i in range(6)]; W = ('#c96a45', '#d07a50', '#bf5f3c')
    for i, (x, y) in enumerate(P):
        if i != 4: _pot(x, y, 0, .5, W[i % 3], i % 5)
    # pot pecah: pecahan melengkung, tanah, dan tanamannya rebah
    x, y = P[4]; t = mat('pecahan', '#c96a45', .75); a = _acak(8); _gundukan(x, y, 0, .62, .26, mat('tanah pot', '#4d3524', .95, benjol=.9, frek=9, jarak=.05), .12, 5, 60)
    for i in range(9):
        q, r, l, h = 2 * pi * i / 9 + a.uniform(-.2, .2), a.uniform(.5, .95), a.uniform(.5, .9), a.uniform(.25, .5); o = bubut([(.46, 0), (.52, 0), (.56, h), (.50, h)], t, (0, 0, 0), a0=0, a1=l, seg=10); induk([o], (x + r * cos(q), y + r * sin(q), .06), (a.uniform(1.0, 1.7), a.uniform(-.3, .3), q + pi / 2 + a.uniform(-.5, .5)))
    with Kumpul() as g: _pot(0, 0, 0, .5, '#c96a45', 3)
    [setattr(o, 'hide_render', True) for o in g.isi if o.name.startswith('bubut')]; induk(g.isi, (x - .55, y - .1, .42), (0, rad(68), -.5), .8)
    _tegak(5.6, -.2, pi - .15, 1.12, ((1.15, -.35, .95), (.95, .35, 1.35)), baju='#f3c02e', celana='#2f4468', kuncir=True, kulit='#a86f48', rambut='#17130f'); k = kayu('gagang sapu', '#d9a566', '#a9743f', 1, 'Z'); antara((5.05, -.55, 2.5), (4.55, -.75, .55), .045, k); bubut([(.05, .7), (.13, .62), (.40, 0), (0, 0)], mat('ijuk', '#6b4a30', .95, benjol=1, frek=30), (4.42, -.8, .0), rot=(.05, .24, 0))
    # pagar bambu dan kebun
    b = kayu('bambu', '#d9b765', '#ab8a3c', 1, 'Z', .45, .3); [antara((-14 + .52 * i, 6.6, 0), (-14 + .52 * i, 6.6, 1.95 + .06 * sin(i * 2.1)), .085, b) for i in range(56)]; [antara((-15, 6.5, z), (16, 6.5, z), .07, b) for z in (.6, 1.55)]; _padang(z=-.13); [pohon(x, y, 0, s) for x, y, s in ((-9, 10, 2.0), (-1.5, 11.5, 2.2), (7.5, 10.5, 2.1), (13, 12, 2.3))]; [cemara(x, 19, 0, 9) for x in (-13, -5, 3, 11)]
    _cerah((.45, .62, -.66), 3.2); kamera((.45, -10.8, 6.3), (.62, .75, .72), 34); return dict(terang=.08)
def _ubin7(u, w, g, t=.09):
    """Ubin persegi bersisi u, rebah, pusatnya di titik nol."""
    kubus((u - .04, u - .04, t), (0, 0, t / 2), mat('ubin' + w, w, .22, lapis=.7, ragam=.45, gelap=g, frek2=.6), .03)
def bb7s_teras():
    """Teras rumah 300 cm x 180 cm yang belum berubin dan tiga contoh ubin persegi: sisi 30, 60, dan 90 cm. 1 satuan = 50 cm."""
    x0, y0 = -.9, -.2; kubus((6.0, 3.6, .3), (x0, y0, .15), mat('semen', '#b7b2a8', .95, benjol=.35, frek=9, ragam=.35, gelap='#9b968c', frek2=1), .02); _padang(); b = mat('tepi teras', '#d8cfbd', .9, benjol=.2, frek=8); [kubus(u, p, b, .02) for u, p in (((6.5, .22, .36), (x0, y0 - 1.93, .18)), ((.22, 3.68, .34), (x0 - 3.13, y0 + .03, .17)), ((.22, 3.68, .34), (x0 + 3.13, y0 + .03, .17)))]
    dn = mat('dinding rumah', '#f7ecd3', .95, benjol=.08, frek=14); kubus((22, .3, 6), (0, y0 + 2.0, 3), dn, .02); kubus((22, .34, .5), (0, y0 + 1.98, .3), mat('kaki rumah', '#6d9fb0', .8), .02)
    kubus((1.7, .14, 3.4), (x0 - .4, y0 + 1.82, 2.0), kayu('pintu rumah', '#b9743c', '#7d4a24', 1, 'Z'), .03); [kubus(u, p, mat('kusen rumah', '#fffaf0', .6), .02) for u, p in (((.16, .2, 3.6), (x0 - 1.32, y0 + 1.80, 2.0)), ((.16, .2, 3.6), (x0 + .52, y0 + 1.80, 2.0)), ((2.04, .24, .16), (x0 - .4, y0 + 1.80, 3.87)))]; bola(.08, (x0 + .22, y0 + 1.68, 1.9), mat('gagang pintu', '#d9a83c', .25, logam=1))
    kubus((1.9, .12, 1.5), (4.4, y0 + 1.8, 2.6), mat('jendela rumah', '#5d86a8', .12, lapis=1), .02); [kubus(u, p, mat('kusen rumah', '#fffaf0', .6), .02) for u, p in (((2.14, .22, .13), (4.4, y0 + 1.78, 3.40)), ((2.14, .26, .13), (4.4, y0 + 1.76, 1.80)), ((.13, .2, 1.47), (3.4, y0 + 1.78, 2.6)), ((.13, .2, 1.47), (5.4, y0 + 1.78, 2.6)), ((.09, .18, 1.47), (4.4, y0 + 1.78, 2.6)))]
    # tiga contoh ubin bersandar di papan, tanpa angka
    for x, u, w, g in ((2.95, .6, '#86a9f2', '#7599e6'), (4.05, 1.2, '#f2b65a', '#e6a340'), (5.75, 1.8, '#7cc8a4', '#68b792')):
        with Kumpul() as q: _ubin7(u, w, g)
        induk(q.isi, (x, y0 - 1.0 + u * .16, u * .47), (pi / 2 - .32, 0, 0))
    k = kayu('sandaran', '#c98d52', '#8a5a30', .8, 'X'); kubus((4.4, .16, .12), (4.65, y0 - 1.12, .06), k, .02)
    # tukang mengukur dengan pita ukur
    _boneka((x0 - 1.75, y0 - .35, .88), (x0 - 1.30, y0 - .40, 1.95), [(x0 - .55, y0 - .95, .62), (x0 - .75, y0 - .2, .95)], [(x0 - 2.0, y0 - .75, .3), (x0 - 1.15, y0 + .1, .3)], -.2, s=1.2, baju='#2f8f8a', celana='#4a4f63', kulit='#a5714a', tunduk=.35, lutut=[(1, -.2, .2), (1, .1, .6)], topi=lambda u: _topi_kain(u, '#d9493a')); m = mat('pita meteran', '#f6cf3a', .5); kubus((3.35, .12, .02), (x0 + 1.15, y0 - .98, .315), m, 0); [kubus((.02, .05 if i % 5 else .1, .006), (x0 - .5 + .168 * i, y0 - .98, .328), mat('garis meteran', '#2a2f3d', .8), 0) for i in range(20)]; kubus((.36, .22, .34), (x0 - .62, y0 - .98, .47), mat('badan meteran', '#e0382a', .35, lapis=.5), .07)
    _pot(7.6, .5, 0, .5, '#4f7fb8', 2); silinder(.42, .75, (-5.0, -.7, 0), mat('ember semen', '#3f4658', .6), .03); silinder(.36, .1, (-5.0, -.7, .66), mat('adukan', '#a8a398', .95, benjol=.7), .02); kubus((1.3, .75, .42), (-5.4, .7, .21), mat('sak semen', '#d9cdb4', .95, benjol=.3, frek=6), .14, (0, 0, .2)); rumput(-9, 9, -5, -2.4, 9000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.06, .16), 0, .015)
    _cerah((.35, .75, -.62), 3.2); kamera((1.35, -10.6, 4.9), (1.25, .1, 1.12), 34); return dict(terang=.08)
def _roda_kayu(x, y, z, r, m, b):
    cakram(x, y, z, r, .09, m, .02); cakram(x, y - .03, z, r * .78, .1, mat('dalam roda', '#3a2a1e', .9), .01); [antara((x + r * .85 * cos(a), y - .06, z + r * .85 * sin(a)), (x - r * .85 * cos(a), y - .06, z - r * .85 * sin(a)), .035, b) for a in [pi * i / 4 for i in range(4)]]; cakram(x, y - .06, z, r * .2, .12, b, .02)
def _gerobak_sayur():
    """Gerobak sayur menghadap kanan; roda menapak di z = 0, panjang 3."""
    k, k2 = kayu('gerobak hijau', '#4fa35f', '#357a45', .8, 'X', .5, .2), kayu('gerobak kayu', '#c98d52', '#8a5a30', .8, 'X', .5, .2); r = _acak(3); kubus((2.7, 1.3, .7), (0, 0, 1.05), k, .04); kubus((2.9, 1.5, .1), (0, 0, 1.42), k2, .03); [antara((x, y, 1.4), (x, y, 2.75), .045, k2) for x in (-1.3, 1.3) for y in (-.62, .62)]
    for i in range(8): kubus((.40, 1.75, .06), (-1.4 + .40 * i, 0, 2.82), mat('atap sayur%d' % (i % 2), ('#37a06b', '#fbf6ea')[i % 2], .8), .015, (.10, 0, 0))
    [_roda_kayu(x, -.76, .5, .5, mat('ban gerobak', '#2a2c34', .6), k2) for x in (-.75, .75)]; [antara((1.35, y, 1.2), (2.35, y, 1.28), .045, k2) for y in (-.5, .5)]; antara((2.35, -.5, 1.28), (2.35, .5, 1.28), .045, k2)
    for i in range(6): bola(.17, (-1.05 + .3 * (i % 3) + .1 * (i // 3), -.42 + .32 * (i // 3), 1.60), mat('tomat', '#e0382a', .3, lapis=.5), (1, 1, .85), 24)
    for i in range(4): bola(.24, (.05 + .02 * i, -.45 + .32 * i, 1.68), mat('kol', '#a9d37a', .7, benjol=.6, frek=8, ragam=.3), (1, 1, .9), 28, goyang=.12)
    for i in range(7): kapsul((.42 + .07 * i, -.55, 1.53), (.42 + .07 * i, .0, 1.56), .045, mat('wortel', '#f08a24', .5), .02)
    for i in range(16): a = r.uniform(-.5, .5); pipa([(1.05 + r.uniform(-.14, .14), r.uniform(-.5, .4), 1.46), (1.05 + a * .2, r.uniform(-.5, .4), 1.72), (1.05 + a * .5, r.uniform(-.5, .4), 1.95)], .04, mat('kangkung', '#3f9a45', .6), ujung=lambda t: .5 + 1.4 * t)
def _gerobak_es():
    """Gerobak es menghadap kiri; roda menapak di z = 0, panjang 2,6, dengan payung bergaris."""
    b, p, k = mat('gerobak biru', '#3f8fe0', .4, lapis=.5), mat('gerobak putih', '#fdfbf3', .5, lapis=.3), mat('besi gerobak', '#c9ced8', .3, logam=1); kubus((2.3, 1.2, .95), (0, 0, 1.0), b, .08); kubus((2.4, 1.3, .1), (0, 0, 1.52), p, .04); kubus((1.5, .04, .56), (0, -.62, 1.02), p, .03); _angka('ES', .5, (0, -.66, 1.02), '#d9493a'); [_roda_kayu(x, -.70, .42, .42, mat('ban gerobak', '#2a2c34', .6), k) for x in (-.7, .7)]
    [silinder(.24, .10, (x, .0, 1.56), k, .03) for x in (-.6, .0)]; [bola(.07, (x, 0, 1.70), k, seg=16) for x in (-.6, .0)]; antara((.85, .2, 1.5), (.85, .2, 3.35), .04, k); [bubut([(0, .55), (.55, .42), (1.25, .02), (1.22, -.03), (.5, .36), (0, .49)], mat('payung%d' % (i % 2), ('#d9493a', '#fdf6e3')[i % 2], .7), (.85, .2, 2.95), a0=2 * pi * i / 10, a1=2 * pi * (i + 1) / 10, seg=8) for i in range(10)]; antara((1.15, -.45, 1.25), (1.85, -.45, 1.42), .04, k); antara((1.15, .45, 1.25), (1.85, .45, 1.42), .04, k); antara((1.85, -.45, 1.42), (1.85, .45, 1.42), .045, mat('gagang gerobak', '#2a2c34', .6))
    for i, w in enumerate(('#f58ab4', '#fff1c4', '#9b6a45')): bubut([(0, 0), (.13, .36), (0, .36)], mat('contong', '#d99a52', .7, benjol=.5, frek=14), (-.95 + .27 * i, -.42, 1.62), seg=24); bola(.15, (-.95 + .27 * i, -.42, 2.06), mat('es krim' + w, w, .5, sss=.2), goyang=.08, seg=24)
def bb7s_gerobak():
    """Hari ini gerobak sayur dan gerobak es lewat bersamaan di depan rumah."""
    _padang(); kubus((90, 4.4, .06), (0, -.4, .03), mat('jalan desa', '#cbb48c', .95, benjol=.5, frek=9, ragam=.4, gelap='#b59c72', frek2=1.2), .02); [kubus((90, .22, .16), (0, y, .06), mat('tepi jalan desa', '#bdb5a6', .9, benjol=.2), .03) for y in (-2.7, 1.9)]
    with Kumpul() as g: _gerobak_sayur()
    induk(g.isi, (-3.1, -.3, .06)); _tegak(.0, -.3, 0, 1.15, ((-.75, -.95, .72), (-.75, .95, .72)), ((.55, -.27), (-.5, .27)), baju='#f3c02e', celana='#4a4f63', kulit='#a5714a', topi=_caping)
    with Kumpul() as g: _gerobak_es()
    induk(g.isi, (3.3, -.5, .06)); _tegak(5.95, -.5, pi, 1.15, ((1.2, -.95, .75), (1.2, .95, .75)), ((.55, -.27), (-.5, .27)), baju='#d9493a', celana='#33415c', kulit='#c98d62', topi=lambda u: _topi_kain(u, '#fdfbf3'))
    # rumah, pagar, dan anak di gerbang
    rumah(-3.4, 9.2, 0, 7.2, 5, 3.3, '#f7ecd3', '#c25d3c'); rumah(7.6, 11.5, 0, 6.4, 4.6, 3.1, '#d9ebe6', '#5e7f9e'); pg = mat('pagar', '#fdfbf3', .7); [kubus((.16, .08, 1.0), (-11 + .42 * i, 3.1, .5), pg, .02) for i in range(54) if not 1.0 < -11 + .42 * i < 3.1]; [kubus((12.0, .06, .1), (-5.0, 3.16, z), pg, .01) for z in (.35, .75)]; [kubus((9, .06, .1), (7.6, 3.16, z), pg, .01) for z in (.35, .75)]
    _tegak(1.62, 3.0, -pi / 2, .98, ((.35, -.85, 2.6), (.12, .62, -.2)), baju='#7a4fc4', celana='#33415c', kuncir=True, kulit='#a86f48', rambut='#17130f'); kubus((1.9, 5, .05), (2.05, 5.2, .03), mat('jalan setapak', '#d9cbb0', .95, benjol=.3), .01); [_pot(x, 3.9, 0, .4, w, i) for i, (x, w) in enumerate(((-1.6, '#c96a45'), (3.9, '#4f7fb8'), (-4.2, '#d9a83c'), (5.6, '#c96a45')))]
    [pohon(x, y, 0, s) for x, y, s in ((-9.4, 7.5, 1.9), (2.6, 9.5, 1.7), (12.6, 8, 2.0), (-14, 13, 2.4))]; [cemara(x, 20, 0, 9) for x in (-17, -8, 2, 11, 19)]; _awan(-15, 60, 15, 1.8, 3); _awan(12, 60, 17, 2.1, 6); rumput(-9, 9, -5.4, -2.85, 9000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.06, .16), 0, .015)
    _cerah((.42, .65, -.65), 3.2); kamera((.5, -12.6, 4.2), (.75, 0, 1.55), 35); return dict(terang=.08)

# ---------- cerita: batang hitung, naskah India, buku Inggris (1200 x 800) ----------
def bb7s_cerita_batang():
    """Pedagang Tiongkok kuno menghitung dengan batang merah dan hitam di papan berpetak."""
    k = kayu('meja pedagang', '#8a5230', '#52301c', .7, 'X', .4, .35); kubus((14, 5.4, .3), (0, .1, -.15), k, .06); al = kayu('papan hitung', '#d9b070', '#b0854a', .8, 'X', .5, .2); kubus((5.6, 3.2, .14), (.2, -.85, .07), al, .04); g = mat('garis papan', '#6b4123', .9)
    for i in range(5): kubus((.035, 3.0, .012), (.2 - 2.6 + 1.3 * i, -.85, .146), g, 0)
    for j in range(3): kubus((5.2, .035, .012), (.2, -.85 - 1.5 + 1.5 * j, .146), g, 0)
    mr, ht = mat('batang merah', '#d3281e', .4, lapis=.4), mat('batang hitam', '#17171b', .4, lapis=.4); r = _acak(2)
    def deret(x, y, n, m): [antara((x + (i - (n - 1) / 2) * .2, y - .42, .2), (x + (i - (n - 1) / 2) * .2 + r.uniform(-.02, .02), y + .42, .2), .05, m) for i in range(n)]
    deret(.85, -.10, 3, mr); deret(2.15, -.10, 4, mr); deret(.85, -1.62, 2, ht); deret(2.15, -1.62, 3, ht)
    for i in range(12): antara((-4.6 + r.uniform(-.25, .25), -1.0 + .11 * i, .06 + .05 * (i % 3)), (-3.4 + r.uniform(-.25, .25), -1.15 + .12 * i, .06 + .05 * (i % 3)), .05, mr if i % 2 else ht)
    kn = mat('koin kuno', '#b98a3e', .35, logam=.9, benjol=.2, frek=12); [lempeng([(.34 * cos(2 * pi * i / 32), .34 * sin(2 * pi * i / 32)) for i in range(32)], .06, kn, (x, y, z), (a, 0, 0), ([(-.09, -.09), (.09, -.09), (.09, .09), (-.09, .09)],), .015) for x, y, z, a in [(4.3 + .02 * (i % 2), -1.3, .03 + .066 * i, 0) for i in range(6)] + [(3.75, -1.75, .03, 0), (4.75, -1.85, .03, 0), (4.95, -.75, .03, 0)]]
    bola(.62, (4.6, .55, .5), mat('kantong', '#9c6b3f', .95, benjol=.3, frek=10), (1, .9, .95), goyang=.12); bubut([(.13, 0), (.2, .12), (.34, .32), (.28, .32), (.1, .1)], mat('kantong', '#9c6b3f', .95), (4.6, .55, 1.0)); pipa([(4.6 + .19 * cos(a), .55 + .19 * sin(a), 1.09) for a in [2 * pi * i / 12 for i in range(12)]], .035, mat('tali kantong', '#d3281e', .8), siklik=True)
    # pedagang: jubah berkerah silang dan ikat rambut
    _boneka((-.35, 1.75, -.9), (-.3, 1.55, 1.0), [(-.42, -.02, .30), (1.12, .52, .42)], [(-.2, 1.5, -2.6), (-.5, 1.5, -2.6)], -pi / 2 + .15, -pi / 2 + .3, .28, 1.9, '#3f6f8f', '#33415c', rambut='#17130f', panjang=True, kerah='#f3e3c2', kulit='#d9a878'); bola(.23, (-.33, 1.56, 2.50), mat('rambut', '#17130f', .7)); pipa([(-.33 + .2 * cos(a), 1.54 + .2 * sin(a), 2.36) for a in [2 * pi * i / 12 for i in range(12)]], .05, mat('ikat rambut', '#d3281e', .6), siklik=True)
    # ruang: tirai bambu, gulungan bilah bambu, lampu minyak
    kubus((40, .3, 14), (0, 5.2, 3), mat('dinding tanah', '#c79f6d', .95, benjol=.3, frek=6, ragam=.4, gelap='#a87f50'), 0); bb = kayu('bilah bambu', '#e0c07a', '#b8954c', 1, 'Z', .6, 0); [kubus((.20, .06, 2.7), (-5.0 + .23 * i, 4.9, 2.9), bb, .02) for i in range(14)]; [kubus((3.3, .08, .05), (-3.5, 4.86, z), mat('tali bilah', '#8a3a24', .9), .01) for z in (2.0, 3.8)]
    r2 = kayu('rak tua', '#6b4123', '#472a18', 1, 'X'); [kubus((3.6, .8, .12), (3.9, 4.5, z), r2, .02) for z in (1.6, 3.0)]; [antara((2.5 + .42 * (i % 7), 4.0, 1.86 + 1.4 * (i // 7)), (2.5 + .42 * (i % 7), 4.8, 1.86 + 1.4 * (i // 7)), .19, bb) for i in range(14)]
    bubut([(0, 0), (.32, 0), (.12, .14), (.10, .62), (.36, .8), (.38, .86), (0, .78)], mat('kaki lampu', '#7a5a34', .4, logam=.7), (-2.7, .9, 0)); bola(.09, (-2.7, .9, .98), pijar('api lampu', '#ffcf6a', 14), (.8, .8, 1.7), 16); titik((-2.7, .7, 1.2), 90, '#ffb765', .1)
    langit([(-1, '#3a2c20'), (0, '#8a6b48'), (1, '#c9a878')], .35); lampu((-6, -6, 7), 900, 3, '#ffe2b0', (0, 0, .3)); lampu((6, -5, 6), 260, 4, '#ffd9a0', (0, 0, .3)); kamera((.2, -8.2, 4.6), (.25, .1, .85), 38); return dict(terang=.3)
def bb7s_cerita_india():
    """Cendekiawan India abad ke-7 menulis di lembar daun lontar, di serambi bertiang batu pada sore hari."""
    kubus((40, 14, .3), (0, 2, -.15), mat('lantai batu', '#d9b98a', .9, benjol=.3, frek=5, ragam=.4, gelap='#c09a66', frek2=1), .02); pm = mat('permadani', '#b0342c', .95, benjol=.3, frek=30, ragam=.2); kubus((6.4, 3.6, .05), (0, .2, .02), pm, .02); [kubus((6.1, .14, .012), (0, .2 + s * 1.55, .05), mat('hias permadani', '#f0b940', .9), 0) for s in (-1, 1)]; [kubus((.14, 2.96, .012), (s * 2.98, .2, .05), mat('hias permadani', '#f0b940', .9), 0) for s in (-1, 1)]
    # tiang serambi dan pemandangan
    bt = mat('batu pasir', '#e0a86c', .9, benjol=.4, frek=7, ragam=.35, gelap='#c2854a')
    for x in (-5.0, -.1, 4.8): kubus((1.25, 1.25, .5), (x, 4.4, .25), bt, .06); bubut([(0, 0), (.52, 0), (.55, .2), (.42, .35), (.40, 3.6), (.5, 3.75), (.62, 4.0), (.62, 4.2), (0, 4.2)], bt, (x, 4.4, .5), seg=48); kubus((1.4, 1.3, .34), (x, 4.4, 4.85), bt, .06)
    kubus((40, 1.3, .9), (0, 4.4, 5.45), bt, .05); _padang('#9db56a', '#7f9a50', -.3); bk = mat('candi jauh', '#c98a56', .95, benjol=.6, frek=2); [bubut([(0, 0), (s * 2.0, 0), (s * 1.9, s * 1.2), (s * 1.55, s * 1.25), (s * 1.5, s * 2.4), (s * 1.0, s * 2.5), (s * .75, s * 3.9), (s * .28, s * 4.6), (0, s * 5.1)], bk, (x, 34, -.2), seg=8) for x, s in ((-8.5, 1.35), (6.5, 1.0))]; [pohon(x, y, -.2, s, '#6f9a4a') for x, y, s in ((-14, 26, 2.3), (1.5, 30, 2.2), (12.5, 25, 2.5))]
    # cendekiawan duduk bersila di depan meja rendah
    _boneka((-.75, 1.25, .42), (-.62, 1.05, 1.75), [(-.10, -.22, 1.02), (-1.35, .0, .98)], [(.15, .35, .05), (-1.55, .35, .05)], -pi / 2 + .2, -pi / 2 + .3, .30, 1.45, '#f6efe0', '#f3ead6', rambut='#e9e4da', kulit='#9a6440', kerah='#e08a2a', lutut=[(1, -.4, .1), (-1, -.4, .1)], topi=lambda u: (bubut([(.0, .92 * u), (.35 * u, .88 * u), (.66 * u, .6 * u), (.74 * u, .32 * u), (.68 * u, .14 * u), (.4 * u, .12 * u)], mat('serban', '#f0a02e', .9, benjol=.4, frek=12), (-.06 * u, 0, 0), sudut=0), bola(.13 * u, (.62 * u, 0, .5 * u), mat('permata', '#c2331f', .1, lapis=1))))
    k = kayu('meja rendah', '#8a5230', '#5a3320', .8, 'X', .4, .3); kubus((3.9, 1.5, .16), (-.35, -.55, .74), k, .04); [kubus((.2, .2, .7), (-.35 + a, -.55 + b, .35), k, .03) for a in (-1.7, 1.7) for b in (-.55, .55)]
    lt = mat('daun lontar', '#ecd29a', .85, benjol=.35, frek=18, jarak=.01, ragam=.35, gelap='#cfae6c'); tl = mat('tulisan', '#5a3a20', .9)
    for i, (y, a) in enumerate(((-.95, .02), (-.55, -.02))): kubus((2.7, .34, .02), (-.35, y, .835), lt, .005, (0, 0, a)); [kubus((.16, .02, .004), (-.35 - 1.1 + .24 * j, y + .06 - .1 * q, .848), tl, 0) for j in range(10) for q in range(2) if (i, j // 7) != (0, 1)]
    for i in range(9): kubus((2.5, .36, .022), (2.9, -.55 + .01 * (i % 3), .06 + .03 * i), lt, .005, (0, 0, .25 + .02 * (i % 3)))
    [kubus((2.6, .42, .06), (2.9, -.55, z), kayu('penjepit', '#7a4526', '#52301c', 1, 'X'), .02, (0, 0, .27)) for z in (.03, .35)]; antara((-.12, -.30, 1.0), (.12, -.82, .85), .022, mat('pisau tulis', '#c9ced8', .3, logam=1), .006); antara((-.12, -.30, 1.0), (-.22, -.10, 1.32), .03, kayu('gagang pisau', '#6b4123', '#472a18', 1, 'Z'))
    bubut([(0, 0), (.42, 0), (.18, .10), (.12, .7), (.42, .86), (.46, .95), (0, .88)], mat('perunggu', '#b98a3e', .3, logam=1), (-3.35, -.35, .05)); bola(.09, (-3.05, -.45, 1.08), pijar('api lampu', '#ffcf6a', 12), (.8, .8, 1.7), 16)
    langit([(-1, '#c9a878'), (0, '#ffe2b5'), (.25, '#ffc98a'), (1, '#7fa9d9')], .75); matahari((.55, .35, -.55), 3.0, '#ffd9a0', 2); lampu((-5, -7, 6), 700, 4, '#ffe9c9', (0, 0, 1)); kamera((.5, -8.8, 3.6), (.2, .3, 1.75), 36); return dict(terang=.1)
def bb7s_cerita_inggris():
    """Ruang kerja di Inggris abad ke-18: seorang penulis mencoret bilangan negatif di kertasnya."""
    kubus((30, .3, 12), (0, 5, 3), mat('dinding hijau tua', '#3f5a4c', .95, benjol=.08, frek=20), 0); kubus((30, .2, 2.6), (0, 4.8, .4), kayu('lambri', '#7a4a2a', '#52301c', .6, 'Z', .45, .25), .02); kubus((30, .3, .16), (0, 4.75, 1.75), kayu('lis lambri', '#8a5632', '#5f3920', .8, 'X'), .03)
    k = kayu('meja tulis', '#9a5a30', '#63371d', .7, 'X', .35, .45); kubus((9.6, 4.2, .26), (0, -.1, -.13), k, .06); kubus((3.6, 2.3, .012), (-.1, -.85, .008), mat('alas kulit', '#2f5a44', .7), .004)
    kr = mat('kertas tua', '#f6ecd2', .9, benjol=.1, frek=16); kubus((2.1, 1.55, .02), (-.35, -.95, .03), kr, .006, (0, 0, .06)); tn = '#2b2a33'; _angka('−3', .62, (-.42, -.62, .045), tn, (0, 0, .06)); [kubus((1.3, .02, .004), (-.32, -1.20 - .15 * i, .043), mat('tulisan tinta', '#6a6472', .9), 0, (0, 0, .06)) for i in range(3)]; kubus((1.25, .055, .008), (-.38, -.62, .052), mat('coretan', '#c2331f', .7), 0, (0, 0, .42)); kubus((1.25, .055, .008), (-.38, -.62, .053), mat('coretan', '#c2331f', .7), 0, (0, 0, -.32))
    # penulis berjas dengan rambut palsu putih
    _boneka((.15, 1.55, -.9), (.1, 1.30, .98), [(.42, -.42, .36), (-1.15, -.35, .16)], [(.2, 1.4, -2.6), (-.1, 1.4, -2.6)], -pi / 2 - .12, -pi / 2 - .1, .30, 1.8, '#7a2f3a', '#3a3440', rambut='#efeae0', kuncir=True, panjang=True, kerah='#fffdf5', kulit='#e6b98f')
    pn = mat('bulu pena', '#fdfbf4', .8); antara((.42, -.42, .44), (.30, -.66, .07), .018, mat('tangkai pena', '#e6dcc4', .6), .006); lembar(lambda i, j: (.42 + .42 * j + (i - .5) * .24 * sin(pi * min(1, .15 + .85 * j)) ** .7, -.40 + .30 * j, .46 + 1.15 * j - .10 * abs(i - .5)), 6, 18, pn, tebal=.012)
    bubut([(0, 0), (.34, 0), (.36, .3), (.16, .42), (.16, .5), (0, .5)], mat('botol tinta', '#1b2436', .12, lapis=1), (1.35, -.55, .0)); lilin((-2.5, .25, .32), .0001, 0) if False else None
    bubut([(0, 0), (.42, 0), (.44, .05), (.14, .12), (.12, .3), (.2, .34), (0, .34)], mat('kaki lilin', '#c9973c', .25, logam=1), (-2.75, .15, 0)); silinder(.12, .95, (-2.75, .15, .32), mat('lilin', '#f7efda', .5, sss=.5), .02); bola(.08, (-2.75, .15, 1.42), pijar('api lilin', '#ffcf6a', 16), (.8, .8, 2.0), 16); titik((-2.75, 0, 1.6), 60, '#ffbf6e', .08)
    for i, (w, u, a) in enumerate((('#6b2f28', 1.9, .1), ('#2f4a5a', 1.7, -.06), ('#7a5a2a', 1.55, .14))): z = .03 + .32 * i; kubus((u, 1.3, .28), (3.15, -.1, z + .14), mat('buku tua%d' % i, w, .6), .03, (0, 0, a)); kubus((u * .94, 1.32, .2), (3.19, -.13, z + .14), mat('halaman tua', '#e9dcbc', .9), .01, (0, 0, a))
    # jendela berkisi dan rak buku
    kubus((2.5, .1, 3.1), (-3.6, 4.72, 3.7), mat('langit pagi', '#dcebf5', .4, pijar=1.5), 0); kz = mat('kusen putih', '#efe8d8', .6); [kubus((2.7, .2, .14), (-3.6, 4.66, z), kz, .02) for z in (2.12, 3.17, 4.2, 5.25)]; [kubus((.12, .16, 3.3), (x, 4.66, 3.7), kz, .02) for x in (-4.86, -4.03, -3.17, -2.34)]; r = _acak(5); rk = kayu('rak tua', '#7a4a2a', '#52301c', 1, 'X')
    for z in (2.1, 3.7):
        kubus((4.4, .7, .14), (3.1, 4.4, z), rk, .02); x = 1.0
        while x < 5.1: b, t = r.uniform(.2, .36), r.uniform(.95, 1.3); kubus((b - .02, .5, t), (x + b / 2, 4.35, z + .07 + t / 2), mat('buku lama%d' % r.randint(0, 9), r.choice(('#6b2f28', '#2f4a5a', '#7a5a2a', '#3f5a3a', '#8a6a4a', '#4a3a5a')), .65), .02); x += b
    langit([(-1, '#2a2420'), (0, '#7a6a58'), (1, '#b9ac98')], .35); lampu((-5.5, -5, 6.5), 800, 3, '#fff0d4', (0, 0, .4)); lampu((6, -6, 6), 300, 4, '#ffe2b8', (0, 0, .4)); kamera((-.1, -8.4, 4.3), (.05, .2, 1.05), 38); return dict(terang=.12)

# ---------- benda alat, 1 satuan = 10 satuan SVG ----------
def _mobil_kecil(x, z, w):
    """Mobil kecil dilihat dari samping, panjang 3,2."""
    c = mat('mobil' + w, w, .3, lapis=.8); kubus((3.2, 1.2, .62), (x, 0, z + .62), c, .18); kubus((1.8, 1.1, .55), (x - .1, 0, z + 1.12), mat('kaca mobil', '#2b3a52', .1, lapis=1), .16); [cakram(x + q, -.62, z + .33, .33, .12, mat('ban mobil', '#23262e', .7), .03) for q in (-.95, .95)]
def bb7_acuan():
    """Tiga latar alat acuan, masing-masing 20 x 26 satuan: sungai bertanggul batu (airnya digambar kode), gedung dengan lantai bawah tanah, dan termometer.
    Satu langkah = 2,4 satuan; nolnya di tengah tinggi gambar."""
    h, r = 2.4, _acak(5); tn = lapisan('tanah', [(0, '#6b4a30'), (.45, '#86603f'), (1, '#a67c50')], -13, 0, .5, .35); X = -20
    # sungai: dasar, tanggul kiri dan kanan
    tl = lapisan('tanah tanggul', [(0, '#6b4a30'), (.5, '#86603f'), (1, '#a67c50')], -13, 11, .5, .35); _pelat([(X - 10, 11.0), (X - 7.0, 11.0), (X - 5.6, -11.2), (X + 5.6, -11.2), (X + 7.0, 11.0), (X + 10, 11.0), (X + 10, -13), (X - 10, -13)], .6, 2, tl, .02)
    for s_ in (-1, 1):
        for i in range(15): t = (i + .5) / 15; x = X + s_ * (5.75 + 1.4 * t); kubus((1.15, 1.2, 1.40), (x + s_ * .1, -1.6, -11.0 + 22.0 * t), mat('batu tanggul%d' % (i % 3), ('#a9a499', '#969186', '#b8b3a7')[i % 3], .9, benjol=.5, frek=3, jarak=.05), .16, (0, -s_ * .063, r.uniform(-.05, .05)))
        kubus((3.4, 2.4, .34), (X + s_ * 8.6, -.5, 11.1), mat('rumput tanggul', '#79b352', .95, benjol=1, frek=6, jarak=.08), .12); [bola(r.uniform(.34, .6), (X + s_ * (7.7 + .75 * i), -.4, 11.45), mat('semak', '#5c9a45', .9, benjol=1, frek=5, jarak=.12), goyang=.25, seg=24) for i in range(4)]
    [bola(r.uniform(.3, .6), (X - 5 + 1.1 * i, -1.2, -11.2), mat('batu dasar', '#8c867a', .9, benjol=.5, frek=4), (1.3, 1, .6), 24, goyang=.25) for i in range(10)]
    # gedung: lantai dasar tepat di nol, 4 lantai di atas dan 4 di bawah tanah; lubang liftnya di kanan
    X = 0; _pelat([(X - 10, 0), (X + 10, 0), (X + 10, -13), (X - 10, -13)], 1.2, .6, tn, .02); kubus((3.0, 1.6, .3), (X - 8.5, 0, -.12), mat('rumput gedung', '#79b352', .95, benjol=1, frek=6, jarak=.08), .1); kubus((1.4, 1.6, .3), (X + 9.3, 0, -.12), mat('rumput gedung', '#79b352', .95, benjol=1, frek=6, jarak=.08), .1); bt, lt = mat('beton', '#c9c4b8', .85, benjol=.2, frek=6), mat('dinding gedung', '#f7ead0', .8)
    for n in range(-4, 5):
        z = n * h; w = ('#f7ead0', '#e6f0ee')[n % 2] if n >= 0 else ('#a9adb8', '#9a9eab')[n % 2]; kubus((11.4, .2, h), (X - 1.2, .6, z + h / 2), mat('ruang%d' % n, w, .85), 0); kubus((3.0, .2, h), (X + 6.1, .6, z + h / 2), mat('lubang lift', '#4a5468', .8), 0); kubus((14.8, 1.8, .3), (X + .35, 0, z - .15), bt, .03)
        if n > 0: [kubus((1.5, .1, 1.15), (X - 5.6 + 2.35 * i, .45, z + 1.25), mat('jendela gedung', '#7db4dc', .15, lapis=1), .06) for i in range(4)]
        elif n < 0: _mobil_kecil(X - 4.4 + (1.4 if n % 2 else 0), z, ('#d9493a', '#2f62d9', '#f0a02e', '#37a06b')[n]); kubus((.16, .3, 2.1), (X + 1.0, .2, z + 1.05), mat('tiang parkir', '#f3c02e', .7), .02)
    kubus((14.8, 1.8, .34), (X + .35, 0, 5 * h - .12), bt, .04); [kubus((.36, 1.7, 9 * h + .1), (x, 0, .5 * h), bt, .03) for x in (X - 7.0, X + 4.4, X + 7.7)]; kubus((2.4, .12, 1.9), (X - 3.2, .45, .95), mat('pintu kaca', '#8fc6e6', .1, lapis=1), .05); kubus((.1, .16, 1.9), (X - 3.2, .4, .95), lt, .01); [bubut([(0, 0), (.3, 0), (.4, .6), (0, .6)], mat('pot lobi', '#c96a45', .8), (X + q, -.2, 0)) for q in (-6.0, .6, 3.4)]; [bola(.45, (X + q, -.2, .95), mat('daun lobi', '#4f9f45', .7, benjol=.9, frek=5, jarak=.1), goyang=.2, seg=24) for q in (-6.0, .6, 3.4)]
    # termometer: papan, tabung kosong (cairannya digambar kode), tetes air di atas nol, es di bawah nol
    X = 20; kubus((7.4, .7, 24.6), (X, .5, 0), kayu('papan termometer', '#d9a566', '#a9743f', .5, 'Z', .45, .3), .6, seg=6); kubus((6.4, .2, 23.6), (X, .12, 0), mat('muka termometer', '#fffdf4', .6), .4, seg=6); kubus((1.5, .3, 20.6), (X, -.02, 1.0), mat('alur', '#d8dde6', .5), .7, seg=8); bola(1.35, (X, -.2, -10.1), mat('raksa merah', '#d92f25', .18, lapis=1), (1, .6, 1)); [kubus((q, .1, .13), (X - 1.05 - q / 2, -.02, i * h / 2), mat('garis suhu', '#24407c', .7), 0) for i in range(-8, 9) for q in ((1.25 if i % 2 == 0 else .7),)]
    es = mat('es batu', '#bfe3fb', .15, lapis=1, benjol=.2, frek=3); [kubus((1.9, 1.9, 1.9), (X + p, -.3, q), es, .3, (0, w, .4)) for p, q, w in ((5.2, -7.6, .1), (7.2, -7.7, -.15), (6.2, -5.7, .2))]
    tt = mat('tetes air', '#3f9fe6', .08, lapis=1); [bubut([(0, -1.0), (.55, -.86), (.92, -.42), (.98, .05), (.80, .62), (.42, 1.35), (.14, 1.95), (0, 2.25)], tt, (X + p, -.3, q), sudut=80).__setattr__('scale', (k,) * 3) for p, q, k in ((6.2, 5.6, 1.35), (4.9, 9.4, .7), (7.7, 9.0, .8))]
    _terang(2.5); kamera_datar(60, 0); return dict(tembus=True)
def bb7_gerak():
    """Sampan (garis airnya di tengah tinggi gambar) dan ruang lift (lantainya 0,3 satuan dari tepi bawah), dua kotak 9 x 5 satuan."""
    X = _kotak_sel(2, 9)
    with Kumpul() as g: _sampan(7.2, 1.8); _boneka((-.9, 0, .55), (-.8, 0, 1.7), [(.05, -.5, 1.1), (-.2, .4, 1.1)], [(.4, -.25, .1), (.4, .25, .1)], 0, s=1.15, baju='#37a06b', celana='#4a3f38', kulit='#8a5a3a', topi=_caping)
    induk(g.isi, (X[0] + .3, 0, -.25), (0, 0, 0), .86); b = mat('lift', '#e9edf3', .3, logam=.3, lapis=.5); L = X[1]; kubus((2.6, .1, 2.0), (L, .6, -1.2), mat('dalam lift', '#ffefc2', .6, pijar=.35), 0); [kubus(u, p, b, .04) for u, p in (((3.0, 1.4, .2), (L, 0, -2.3)), ((3.0, 1.4, .2), (L, 0, -.1)), ((.18, 1.36, 2.02), (L - 1.4, 0, -1.2)), ((.18, 1.36, 2.02), (L + 1.4, 0, -1.2)))]; antara((L, 0, 0), (L, 0, 2.6), .07, mat('kabel lift', '#59606e', .4, logam=.6))
    with Kumpul() as g: _tegak(0, 0, -pi / 2 + .6, .64, baju='#d9493a', celana='#33415c')
    induk(g.isi, (L, -.3, -2.2))
    _terang(2.5); kamera_datar(18, 0); return dict(tembus=True)
def bb7_jalan():
    """Latar alat jalan: rumah di tengah, jalan di depannya, 36 x 13 satuan, miring 6."""
    kubus((60, 40, .1), (0, -21.5, -.05), mat('jalan kampung', '#d6cdbb', .95, benjol=.3, frek=6, ragam=.3, gelap='#b3ab9b'), .01); kubus((60, .26, .2), (0, -1.45, .02), mat('kerb', '#efe9dc', .9), .03); kubus((160, 60, .2), (0, 28.4, -.1), mat('halaman rumput', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); rumah(0, 4.6, 0, 6.6, 4.4, 3.2, '#f7ead0', '#c25d3c'); kubus((1.5, 4.2, .06), (-.3, .6, .03), mat('jalan masuk', '#e0d2b2', .95), .01)
    [pohon(x, y, 0, s) for x, y, s in ((-7.2, 4.5, 1.15), (7.4, 5.0, 1.2), (-13.0, 6.5, 1.5), (13.4, 6.2, 1.45), (-18.5, 5, 1.25), (18.4, 5.4, 1.3))]; [cemara(x, 13, 0, 6.5) for x in (-15.5, -10, -4.6, 5.2, 10.4, 16)]; pg = mat('pagar rumah', '#fffdf5', .7); [kubus((.2, .1, 1.05), (x, -.6, .52), pg, .02) for x in [-17.8 + .62 * i for i in range(58)] if abs(x + .3) > 1.1]; [kubus((17.0, .07, .12), (s_ * 9.75 - .3, -.55, z), pg, .01) for s_ in (-1, 1) for z in (.35, .8)]
    langit([(-1, '#a9c0a0'), (0, '#eaf6ff'), (.2, '#b5dcfb'), (1, '#4a94de')], .75, ([(-1, '#cfe8ff'), (0, '#cfe8ff'), (1, '#8ec7fa')], 1.05)); matahari((.45, .6, -.68), 3.1, '#fff0d4', 2); kamera_datar(36, 12, (0, 0, 1.4)); return dict(terang=.05)
def bb7_anak():
    """Tiga sikap anak, masing-masing 6 x 7 satuan, telapak kakinya 0,4 satuan dari tepi bawah: hijau berjalan, ungu berjalan, hijau melompat."""
    X = _kotak_sel(3, 6); s = 2.15
    for x, b, k, kl, rb in ((X[0], '#37a06b', False, '#c98d62', '#2a1d18'), (X[1], '#7a4fc4', True, '#a86f48', '#17130f')):
        with Kumpul() as g: _tegak(0, 0, -.35, s, ((-.75, -.62, .25), (.95, .62, .35)), ((.80, -.25), (-.75, .25)), baju=b, celana='#33415c', kuncir=k, kulit=kl, rambut=rb)
        induk(g.isi, (x, 0, -3.1))
    x = X[2]; _boneka((x - .1, 0, -.1), (x + .15, 0, 1.75), [(x + 1.5, -.6, 2.6), (x - 1.3, .6, 1.1)], [(x + 1.35, -.3, -1.75), (x - 1.35, .3, -1.7)], -.3, s=s, baju='#37a06b', celana='#33415c', lutut=[(1, 0, .4), (1, 0, -.2)]); _terang(2.6); kamera_datar(18, 0); return dict(tembus=True)
def bb7_keping():
    """Keping +1 biru dan −1 jingga, dua kotak 4 x 4 satuan."""
    for x, w, n in ((-2, POS, 1), (2, NEG, 0)):
        m, t = mat('keping' + w, w, .32, lapis=.7), mat('tanda keping', '#fffdf5', .5); bubut([(0, -.25), (1.7, -.25), (1.8, -.15), (1.8, .15), (1.7, .25), (1.45, .25), (1.38, .16), (0, .16)], m, (x, 0, 0), rot=(pi / 2, 0, 0)); a, c = .75, .17; _pelat([(x + p, q) for p, q in ([(-a, -c), (-c, -c), (-c, -a), (c, -a), (c, -c), (a, -c), (a, c), (c, c), (c, a), (-c, a), (-c, c), (-a, c)] if n else [(-a, -c), (a, -c), (a, c), (-a, c)])], -.1, .22, t, .05)
    _terang(2.6); kamera_datar(8, 0); return dict(tembus=True)
def bb7_kartu():
    """Kartu biru dan kartu jingga kosong, dua kotak 6 x 8 satuan; angkanya ditulis kode."""
    for x, w in ((-3, POS), (3, NEG)): kubus((5.0, .24, 7.0), (x, 0, 0), mat('tepi kartu', '#fffdf6', .55, lapis=.3), .3, seg=6); kubus((4.2, .3, 6.2), (x, 0, 0), mat('muka' + w, w, .45, lapis=.4), .22, seg=6)
    _terang(2.6); kamera_datar(12, 0); return dict(tembus=True)
def bb7_tandon():
    """Tandon terbuka 20 x 26 satuan. Isinya digambar kode: x = -6 sampai 6, z = -11 sampai 11; garis nolnya di tengah. Pipa masuk di kiri atas, keran keluar di kanan bawah."""
    g, b = mat('dinding tandon', '#dff1fb', .12, lapis=1, alfa=.75), mat('bibir tandon', '#2f8fc4', .35, lapis=.6); [kubus((.5, 1.6, 22.4), (s_ * 6.25, 0, 0), g, .08) for s_ in (-1, 1)]; kubus((13.8, 2.0, .9), (0, 0, -11.55), b, .2); [kubus((.8, 2.0, .7), (s_ * 6.3, 0, 11.4), b, .2) for s_ in (-1, 1)]; kn = mat('pipa', '#d9a83c', .22, logam=1)
    pipa([(-10, 0, 12.2), (-7.2, 0, 12.2), (-4.9, 0, 12.2), (-4.6, 0, 11.9), (-4.6, 0, 11.0)], .42, kn, jenis='POLY'); bubut([(.42, 0), (.62, 0), (.62, .3), (.42, .3)], kn, (-4.6, 0, 10.8)); antara((6.3, 0, -9.6), (8.7, 0, -9.6), .42, kn); antara((8.5, 0, -9.4), (8.5, 0, -11.0), .40, kn); antara((7.5, 0, -9.3), (7.5, 0, -8.2), .14, kn); kubus((1.5, .4, .26), (7.5, 0, -8.1), mat('gagang keran', '#e0382a', .4, lapis=.6), .1); _terang(2.6); kamera_datar(26, 0); return dict(tembus=True)
def bb7_kue():
    """Onde-onde dan kotak kue terbuka dilihat dari atas: kotak 3 x 7 dan kotak 7 x 7 satuan."""
    _onde(-3.5, 0, 0, 1.2, 3); m, d = mat('karton', '#fdfbf5', .85), mat('karton dalam', '#e6d6b4', .9); kubus((6.2, 6.2, .1), (1.5, 0, -1.0), d, .02); [kubus(u, (1.5 + p, q, -.45), m, .06) for u, p, q in (((6.4, .3, 1.2), 0, 3.05), ((6.4, .3, 1.2), 0, -3.05), ((.3, 6.0, 1.2), 3.05, 0), ((.3, 6.0, 1.2), -3.05, 0))]
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, -.45, -.9), 2.4, '#fff3e0', 6); kamera_datar(10, 89.9); return dict(tembus=True)
def bb7_kursi():
    """Kursi biru, kursi jingga, dan kursi bayangan dilihat hampir dari atas, tiga kotak 4 x 4 satuan."""
    b = mat('rangka kursi', '#c9ced8', .3, logam=1)
    for x, w, a in ((-4, POS, 1), (0, NEG, 1), (4, '#c3c9d6', 1)):
        m = mat('kursi' + w, w, .45, lapis=.4); kubus((2.9, 2.5, .3), (x, -.35, 1.6), m, .22); kubus((2.9, .34, 1.9), (x, 1.25, 2.6), m, .16, (-.35, 0, 0)); [antara((x + p, q, 0), (x + p, q, 1.6), .1, b) for p in (-1.25, 1.25) for q in (-1.4, .8)]
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, -.35, -.9), 2.4, '#fff3e0', 6); kamera_datar(12, 68, (0, 0, 1.4)); return dict(tembus=True)
def bb7_pot():
    """Satu pot tanaman dilihat tepat dari atas, 4,4 x 4,4 satuan; bibir potnya jelas supaya tetap terbaca sekecil 10 piksel."""
    bubut([(0, -.6), (1.55, -.6), (1.62, .1), (1.98, .1), (2.05, .2), (2.05, .5), (1.98, .6), (1.62, .6), (1.56, .3), (0, .25)], mat('pot atas', '#d5703f', .6, lapis=.2), sudut=30); silinder(1.57, .1, (0, 0, .24), mat('tanah atas', '#4d3524', .95, benjol=.8, frek=9, jarak=.05), .02); r = _acak(4); d = [mat('daun atas%d' % i, w, .5, lapis=.25) for i, w in enumerate(('#4fae4a', '#6cc35a', '#3f9540'))]
    for i in range(9): a = 2 * pi * i / 9 + r.uniform(-.12, .12); l = r.uniform(1.25, 1.5) if i % 2 else r.uniform(1.0, 1.2); F, S = V((cos(a), sin(a), 0)), V((-sin(a), cos(a), 0)); lembar(lambda u, v: tuple(F * l * v + S * (u - .5) * .82 * sin(pi * min(1, .12 + .88 * v)) ** .8 + V((0, 0, .5 + .5 * v - .55 * v * v - .22 * abs(u - .5)))), 4, 10, d[i % 3])
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, -.45, -.9), 2.6, '#fff3e0', 6); kamera_datar(4.4, 89.9); return dict(tembus=True)
def bb7_bola():
    """Bola kayu bercat biru, jingga, dan hijau, tiga kotak 4 x 4 satuan; angkanya ditulis kode."""
    [bola(1.8, (x, 0, 0), mat('bola' + w, w, .3, lapis=.8, benjol=.04, frek=5)) for x, w in ((-4, POS), (0, NEG), (4, '#23946a'))]; _terang(2.6); kamera_datar(12, 0); return dict(tembus=True)
def bb7_ubin():
    """Ubin teraso dan semen, dua kotak 6 x 6 satuan sampai ke tepi gambar."""
    kubus((6, 6, .2), (-3, 0, -.25), mat('nat ubin', '#f4efe2', .95), 0); kubus((5.86, 5.86, .3), (-3, 0, -.1), mat('ubin teras', '#8fb4f0', .22, lapis=.7, ragam=.5, gelap='#7fa4e6', frek2=.6), .1, seg=5); kubus((6, 6, .3), (3, 0, -.2), mat('semen', '#bdb8ad', .95, benjol=.35, frek=5, ragam=.35, gelap='#a5a095', frek2=.8), 0); langit([(-1, '#b9bfd0'), (0, '#dfe6f6'), (1, '#ffffff')], .6); matahari((.6, -.5, -1), 2.0, '#fff3e0', 5); kamera_datar(12, 89.9); return dict(terang=.1)
def bb7_gerobak():
    """Gerobak sayur dan gerobak es untuk alat kalender, dua kotak 8 x 7 satuan; rodanya di z = -3."""
    with Kumpul() as g: _gerobak_sayur()
    induk(g.isi, (-4.6, 0, -3.1), (0, 0, 0), 2.0)
    with Kumpul() as g: _gerobak_es()
    induk(g.isi, (3.7, 0, -3.1), (0, 0, 0), 1.85); _terang(2.6); kamera_datar(16, 6); return dict(tembus=True)
def bb7_semeru():
    """Penampang gunung, laut, dan palung untuk diagram selisih ketinggian, 36 x 25 satuan. 1 km = 1,8 satuan ke atas dan ke bawah; permukaan laut di z = 4,4. Jarak mendatarnya tidak sebanding."""
    q = 1.8; z0 = 4.4; za, zb = z0 + 3.676 * q, z0 - 7.192 * q; dr = [(-18, z0 + 1.1), (-15.5, z0 + 2.4), (-13.2, z0 + 4.3), (-11.7, za - .5), (-11.0, za), (-10.4, za - .1), (-9.4, za - 1.3), (-7.4, z0 + 3.0), (-5.0, z0 + 1.0), (-3.2, z0), (-1.6, z0 - 1.7), (1.0, z0 - 3.6), (3.6, z0 - 6.2), (6.2, z0 - 9.6), (8.2, zb + .7), (9.3, zb), (10.4, zb + .5), (12.2, z0 - 10.6), (14.6, z0 - 9.4), (18.2, z0 - 9.0)]
    def garis(x):
        for (a, b), (c, d) in zip(dr, dr[1:]):
            if a <= x <= c: t = (x - a) / (c - a); return b + (d - b) * t
        return dr[-1][1]
    def tebing(x): d = min(abs(x + 11.0), abs(x - 9.3)); return garis(x) + .22 * _nn(x * 1.1, 3) * min(1, d / 1.2)
    n = 260; X = [-18.4 + 36.8 * i / n for i in range(n + 1)]; bm = lapisan('batuan', [(0, '#3d3550'), (.35, '#5a4a58'), (.6, '#86644e'), (.8, '#a07a54'), (1, '#8a8f7a')], -13, 11, .9, .22)
    lembar(lambda i, j: ((x := -18.4 + 36.8 * i), -.4, -13 + (tebing(max(-18, min(18, x))) + 13) * j), n, 60, bm); hj = mat('lereng hijau', '#5f9a4f', .95, ragam=.6, gelap='#3f7440', frek=1.4, benjol=.5, jarak=.08)
    lembar(lambda i, j: ((x := -18.4 + 15.4 * i), -.4 + 5 * j, tebing(max(-18, min(18, x))) + .3 * _nn(x * .8, j * 4, 2) * j * (1 - j) * 4 - .5 * j), 180, 24, lapisan('lereng gunung', [(0, '#5f9a4f'), (.45, '#6f8f58'), (.7, '#8b8378'), (1, '#a39a92')], z0, za, .5, .6)); kubus((25, .1, 12.0 + z0), (6.6, 3.2, (z0 - 12) / 2), _air_dalam('laut palung', [(0, '#071d3f'), (.3, '#0b3566'), (.65, '#1670a8'), (.92, '#45bcd8'), (1, '#8fe4e8')], zb, z0, (2, 20), 1.0, .35), 0); lembar(lambda i, j: ((x := -3.6 + 22 * i), 3.0, z0 + .05 * sin(x * 2) + .03 * sin(x * 4.4) - .16 * (1 - j)), 200, 1, pijar('garis laut', '#f1fdff', 1.8))
    kl = lapisan('kulit gunung', [(0, '#6fae57'), (.5, '#6f9a55'), (.74, '#938a7c'), (1, '#aaa39b')], z0, za, .4, .6); lembar(lambda i, j: ((x := -18.4 + 15.3 * i), -.5, tebing(max(-18, x)) - .55 * (1 - j) + .04), 200, 3, kl); lembar(lambda i, j: ((x := -3.1 + 21.4 * i), -.5, tebing(min(18, x)) - .42 * (1 - j) + .03), 220, 3, mat('pasir dasar', '#c9ad7c', .95, ragam=.4, gelap='#a58a60', frek=2))
    aw = pijar('awan pipih', '#ffffff', 2.4); [[bola(s_ * (1 - abs(t) * .28), (x + t * s_ * 1.5, 4, y + (1 - abs(t)) * s_ * .32), aw, (1.35, .1, .62), 24) for t in (-1, -.4, .3, 1)] for x, y, s_ in ((-3.8, 9.6, .62), (6.8, 8.4, .75), (14.4, 10.6, .6))]; as_ = mat('asap kawah', '#f4f1ee', 1, alfa=.75); [bola(.32 + .11 * i, (-10.7 + .34 * i, .4, za + .42 + .42 * i), as_, goyang=.2, seg=24) for i in range(5)]
    with Kumpul() as g: _sampan(3.0, .8)
    induk(g.isi, (4.6, 1.5, z0 + .02), (0, 0, .1), .8); [_ikan8(*a) for a in ((3.6, 1.8, z0 - 1.9, .8, '#ffc02e', 1, '#ffffff'), (12.6, 1.8, z0 - 3.0, .8, '#ff8a4c', -1), (8.0, 1.8, z0 - 4.6, .7, '#9fd0ff', 1))]; langit([(-1, '#9fc7e8'), (0, '#dff1ff'), (1, '#5fa9ea')], .8, ([(-1, '#dff1ff'), (0, '#cbe8ff'), (1, '#6db4f0')], 1.1)); matahari((.5, .6, -.75), 3.0, '#fff0d6', 3); kamera_datar(36, 0); return dict(terang=.05)
def bb7_balok():
    """Dua deret balok 36 x 11 satuan: tiga balok sepanjang 6 di atas dan dua balok sepanjang 9 di bawah. 1 langkah = 1,8 satuan, mulai di x = -16,2."""
    s_ = 1 / sin(rad(55)); a, b = kayu('balok enam', '#4b72ee', '#3557cf', .9, 'X', .42, .3), kayu('balok sembilan', '#2fae7f', '#1c8d62', .9, 'X', .42, .3)
    for i in range(3): kubus((10.8 - .16, 3.4, 2), (-16.2 + 5.4 + 10.8 * i, 2.75 * s_, 0), a, .22, seg=5)
    for i in range(2): kubus((16.2 - .16, 3.4, 2), (-16.2 + 8.1 + 16.2 * i, -2.75 * s_, 0), b, .22, seg=5)
    _terang(2.4); kamera_datar(36, 55); return dict(tembus=True)
