"""Fisika Kelas 11 bab 3, Dinamika Gerak Partikel, pelajaran 1-9. Semuanya ilustrasi. Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, lebur, pasang
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import _selesai, _di, cakram, cincin, kapsul, profil, ban, orang, papan_lantai, peti, pegas, mobil, DIAM
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang
from adegan_trigonometri import _anak, _semak, _helai, _belakang

W = ('#2f62d9', '#d9534a', '#37a06b', '#f0a02e', '#8a5bd1', '#2f9db3')
def _cat(w, kasar=.35): return mat('cat ' + w + str(kasar), w, kasar, lapis=.6)
def _baja(): return mat('baja', '#7f8896', .28, logam=1)

# ---------- pelajaran 1: palu dan sumur ----------
def _palu(x, y, z, naik=0, s=1, putar=0):
    """Palu tegak, ujung gagangnya di z. naik: seberapa tinggi kepalanya dari tempat yang kencang. Tinggi seluruhnya 5,6 satuan."""
    with Kumpul() as g:
        k = kayu('gagang palu', '#d9a566', '#a8743c', 1.3, 'Z', .4, .35); bubut([(0, 0), (.30, 0), (.34, .12), (.33, 1.5), (.24, 2.6), (.22, 3.6), (.25, 4.35), (.29, 5.0), (0, 5.0)], k); q = 4.32 + naik; b = _baja()
        kubus((.95, .74, .95), (0, 0, q + .30), b, .1); antara((.45, 0, q + .30), (1.05, 0, q + .30), .30, b); antara((1.0, 0, q + .30), (1.45, 0, q + .30), .43, b, .43, 40, .06)
        profil([(-.42, q + .74), (-1.1, q + .74), (-1.75, q + .50), (-2.15, q + .02), (-1.98, q - .02), (-1.55, q + .26), (-1.0, q + .34), (-.42, q + .02)], .52, b, 0, .06)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def f11din_palu():
    """Tukang kayu di belakang meja kerja memegang palu tegak; kepala palunya masih longgar di ujung gagang."""
    random.seed(4); L = [kayu(f'papan bengkel {i}', a, b, .7, 'X', .5, .15) for i, (a, b) in enumerate((('#c89a66', '#9a6f42'), ('#bd8d58', '#8f6538'), ('#d2a673', '#a47a4c')))]
    kubus((40, .3, 16), (0, 6.6, 8), mat('dinding bengkel', '#dfe3dc', .9, benjol=.12, frek=6), 0); kubus((40, .34, 4.6), (0, 6.5, 2.3), kayu('lambris', '#8fae9b', '#6f917f', .8, 'Z', .6, .1), .03); kubus((40, 12, .2), (0, 1, -.1), L[0], 0)
    # meja kerja di depan, tokohnya di belakang meja
    m = kayu('meja kerja', '#c48e58', '#8a5b2f', .6, 'X', .5, .2); [kubus((17, .98, .42), (0, -1.5 + j, 2.9), m, .05) for j in range(4)]; kubus((16.4, .3, 1.0), (0, -1.6, 2.2), kayu('muka meja', '#a9733f', '#784c25', .7, 'X', .5, .2), .05); [kubus((.7, .7, 2.8), (x, -1.2, 1.3), m, .06) for x in (-7.4, 7.4)]
    _palu(.55, 1.05, 3.12, .46, .66, pi)
    with Kumpul() as g: orang(dict(leher=(.16, 2.0), tunduk=.18, siku=((1.0, 1.22), (1.0, .92)), tangan=((1.92, 1.22), (1.92, .72)), lutut=((0, -1.0), (0, -1.0)), kaki=((0, -2.1), (0, -2.1))), baju='#d9772e', celana='#3a4a68', rambut='#2a1d18', dy=.17)
    induk(g.isi, (-1.62, 2.45, 3.45), (0, 0, -.57), 1.32)
    # benda di meja: papan, ketam, kaleng paku, serutan
    [kubus((3.6 - i * .5, 1.0, .2), (5.6 + .15 * i, .2, 3.22 + .21 * i), L[i % 3], .02, (0, 0, .06 * i - .05)) for i in range(4)]; b, k = _baja(), _cat('#c8463c')
    kubus((2.2, .7, .5), (3.0, -.5, 3.42), kayu('ketam', '#8f5a30', '#603a1c', 1, 'X', .5), .12, (0, 0, .25)); profil([(-.35, 0), (.05, 0), (.45, .75), (.2, .95), (-.1, .85)], .3, kayu('ketam', '#8f5a30', '#603a1c', 1, 'X', .5), 0, .06); o = kol.objects[-1]; o.location = (2.55, -.6, 3.62); kubus((.1, .4, .8), (3.25, -.45, 3.85), b, .02, (0, -.5, .25))
    bubut([(0, 0), (.62, 0), (.66, 1.15), (.58, 1.17), (.54, .1), (0, .1)], mat('kaleng paku', '#4f86c6', .4, lapis=.4), (-4.9, -.3, 3.12)); [antara((-4.9 + random.uniform(-.3, .3), -.3 + random.uniform(-.3, .3), 3.4), (-4.9 + random.uniform(-.5, .5), -.3 + random.uniform(-.4, .4), 4.6), .05, b) for _ in range(12)]
    for i in range(16): x, y = random.uniform(-6.6, 6.6), random.uniform(-1.7, .9); pipa([(x + .16 * (1 + .03 * q) * cos(q * .7), y + .1 * q * .16, 3.25 + .13 * sin(q * .7)) for q in range(14)], .02, mat('serutan', '#ecd0a0', .8), sisi=2) if abs(x) > 1.2 and not (1.6 < x < 7.6 and y > -1) and abs(x + 4.9) > .9 else None
    # papan alat di dinding
    kubus((8.2, .14, 4.0), (5.4, 6.35, 7.7), kayu('papan alat', '#a9754a', '#7c5230', .8, 'X', .6), .04); lempeng([(-1.7, .4), (1.6, .6), (1.8, .1), (1.4, -.32), (-1.7, -.14)], .07, b, (4.2, 6.2, 8.4), (pi / 2, 0, 0)); kubus((1.1, .2, .8), (2.3, 6.2, 8.5), k, .14); [kubus((.18, .1, 1.7), (7.0 + i * .72, 6.22, 7.4), b, .03) for i in range(3)]; [kubus((.3, .2, 1.0), (7.0 + i * .72, 6.2, 8.5), _cat(w), .09) for i, w in enumerate(('#2f62d9', '#f0a02e', '#37a06b'))]
    kubus((4.6, .2, 3.4), (-6.0, 6.4, 8.0), mat('bingkai jendela', '#f6f3ec', .5), .06); kubus((4.0, .1, 2.8), (-6.0, 6.3, 8.0), pijar('langit jendela', '#cfe4f7', .9), 0); kubus((.14, .16, 2.8), (-6.0, 6.24, 8.0), mat('bingkai jendela', '#f6f3ec', .5), .03); kubus((4.0, .16, .14), (-6.0, 6.24, 8.0), mat('bingkai jendela', '#f6f3ec', .5), .03)
    langit([(-1, '#b9a68e'), (0, '#f3e9da'), (1, '#e6eefb')], .62); lampu((-6, -7, 11), 1000, 4, '#fff0da', (0, 0, 5)); lampu((8, -5, 9), 420, 4, '#d9e6ff', (3, 2, 4)); kamera((.5, -14.5, 7.4), (.45, 0, 5.45), 41); return dict(terang=.05)

def f11din_palu_langkah():
    """Tiga palu untuk palu-langkah.svg, 360 x 190: turun, gagang berhenti, kepala mengencang. Lantainya di y = 150."""
    H = 190
    for x, y, n in ((64, 132, .42), (184, 150, .42), (304, 150, 0)): a, z = _di(x, y, H); _palu(a, 0, z, n, 1.55)
    z = _di(0, 150, H)[1]; papan_lantai(-17.2, 17.2, z, .5, 3.4); return _selesai(36, 6)
def f11din_ember():
    """Ember berisi air untuk alat timba, 5,2 x 6,6 satuan; dasarnya di z = 0, tali di (0, 6)."""
    m, g = mat('seng', '#5f8fc9', .3, logam=.35, lapis=.5), mat('gelang ember', '#d7dce6', .3, logam=.9); bubut([(0, 0), (1.45, 0), (1.55, .1), (2.05, 3.3), (2.18, 3.36), (2.18, 3.5), (1.98, 3.5), (1.5, .3), (0, .3)], m); [pipa([((1.55 + .5 * h / 3.3 + .02) * cos(2 * pi * i / 40), (1.55 + .5 * h / 3.3 + .02) * sin(2 * pi * i / 40), h) for i in range(40)], .06, g, siklik=True) for h in (.5, 2.7)]
    silinder(1.93, .1, (0, 0, 2.9), mat('air ember', '#6fb7ea', .06, lapis=1), .02); b = _baja(); pipa([(2.05 * cos(pi * i / 24), 0, 3.35 + 2.35 * sin(pi * i / 24)) for i in range(25)], .09, b); cincin(0, 0, 5.85, .2, .07, b); [bola(.17, (s * 2.1, 0, 3.35), b) for s in (-1, 1)]; return _selesai(6.6, 12, (0, 0, 3.05))
def f11din_dinding_sumur():
    """Satu ubin dinding sumur, 3 x 6,4 satuan, bisa disambung ke atas dan ke bawah."""
    random.seed(8); b = [mat(f'bata sumur {w}', w, .9, benjol=.5, frek=6, ragam=.3) for w in ('#b06a4a', '#a55f41', '#bd7857', '#9c5a40')]; kubus((3.2, .6, 9), (0, .5, 0), mat('semen sumur', '#c9bda9', .95), 0)
    for j in range(-1, 5):
        for i in range(-1, 3): kubus((1.92, .5, 1.44), (-2.0 + 2.05 * i + (1.02 if j % 2 else 0), .2, -2.4 + 1.6 * j), random.Random(j % 4 * 10 + i).choice(b), .1)
    return _selesai(6.4, 0)

# ---------- pelajaran 2: diagram gaya ----------
def _kucing(p, s=1, putar=0, w='#e39a4e', belang='#c0742c'):
    """Kucing duduk menghadap kanan, tingginya 1,9 satuan pada skala 1."""
    from fauna import _mata
    with Kumpul() as g:
        m = mat('bulu kucing ' + w, w, .85, benjol=.3, frek=26, ragam=.35, gelap=belang, frek2=2.2); lebur([((-.42, 0, .46), (.12, 0, .88), .44, .33), ((.12, 0, .88), (.34, 0, 1.24), .30, .2), ((.36, 0, 1.38), (.44, 0, 1.36), .30, .27), ((.58, 0, 1.28), (.66, 0, 1.27), .14, .11)] + pasang([((.26, .15, .72), (.36, .16, .1), .14, .11), ((.36, .16, .09), (.5, .16, .08), .11, .09), ((-.4, .28, .38), (-.02, .33, .13), .27, .14), ((-.02, .33, .1), (.16, .33, .09), .12, .1)]), m, .035)
        for q in (-1, 1): antara((.34, q * .17, 1.56), (.30, q * .22, 1.90), .13, m, .015); _mata((.665, q * .115, 1.42), .042, '#2f7d4a')
        pipa([(-.78, 0, .3), (-1.15, -.1, .16), (-1.35, -.35, .14), (-1.2, -.62, .16), (-.85, -.72, .17)], .095, m, ujung=lambda q: 1 - .35 * q); bola(.045, (.775, 0, 1.31), mat('hidung kucing', '#c65a5a', .4)); k = mat('kumis', '#fff6e6', .5); [antara((.7, q * .07, 1.25), (.78, q * .42, 1.25 + a), .008, k) for q in (-1, 1) for a in (-.05, .06)]
    return induk(g.isi, p, (0, 0, putar), s)
def _ruang(dinding='#e9e4da', lantai=('#c89a66', '#9a6f42'), y=5, tinggi=12):
    """Kamar: lantai papan, dinding belakang di y, dan plin. Lampunya ikut dipasang."""
    k = [kayu(f'papan kamar {i}', campur(lantai[0], w, .1), lantai[1], .7, 'X', .4, .3) for i, w in enumerate(('#ffffff', '#000000', lantai[0]))]; a = random.Random(5)
    for j in range(int((y + 9) / 1.1)):
        x = -17 - a.uniform(0, 3)
        while x < 17: w = a.uniform(4, 7); kubus((w - .03, 1.08, .2), (x + w / 2, y - .55 - 1.1 * j, -.1), a.choice(k), .025); x += w
    kubus((44, .3, tinggi), (0, y + .15, tinggi / 2), mat('dinding kamar ' + dinding, dinding, .9, benjol=.08, frek=8), 0); kubus((44, .16, .5), (0, y - .04, .25), mat('plin', '#f7f4ee', .5), .04)
    langit([(-1, '#c2b29c'), (0, '#f6efe4'), (1, '#e9f0fb')], .6); lampu((-7, -7, 10), 1100, 4, '#fff0da', (0, 0, 2)); lampu((8, -6, 8), 420, 4, '#dce8ff', (2, 1, 2))
def _lampu_gantung(x, y, z, s=1, w='#f0a02e', atas=30):
    """Lampu gantung; puncak kapnya di z, kabelnya naik ke z = atas."""
    m = mat('kap lampu ' + w, w, .4, lapis=.5); bubut([(.12, 0), (.2, -.05), (1.0, -.95), (1.04, -1.05), (.98, -1.05), (.16, -.14), (.12, -.1)], m, (x, y, z), rot=(0, 0, 0)).scale = (s,) * 3; bola(.3 * s, (x, y, z - .78 * s), pijar('bohlam', '#fff0c0', 1.6), (1, 1, 1.15)); antara((x, y, z - .05), (x, y, atas), .035 * s, mat('kabel', '#2b2f38', .6)); silinder(.14 * s, .22 * s, (x, y, z - .08 * s), mat('dudukan', '#39404c', .4), .03)
LEMPAR = dict(leher=(-.05, 2.0), tunduk=-.02, siku=((.75, 1.95), (.75, 1.95)), tangan=((1.15, 2.85), (1.15, 2.85)), lutut=((.12, -1.05), (-.12, -1.05)), kaki=((.1, -2.1), (-.3, -2.1)))
def f11din_ruang():
    """Tiga benda di satu kamar: bola yang baru dilempar, lampu gantung, dan buku di meja; kucing menonton."""
    _ruang('#e4ebe6'); _anak(-3.6, .4, 0, .82, -.35, dict(LEMPAR), baju='#d9534a', celana='#33415c', rambut='#2a1d18', kuncir=True); bola_kaki(.46, (-2.35, .1, 5.35), .4); _lampu_gantung(1.2, .6, 6.35, 1.25)
    m = kayu('meja kamar', '#c48e58', '#8a5b2f', .7, 'X', .4, .4); kubus((4.6, 2.2, .22), (5.0, 1.2, 2.35), m, .06); [kubus((.24, .24, 2.3), (x, y, 1.15), m, .03) for x in (2.95, 7.05) for y in (.35, 2.05)]
    [buku((4.6 + .06 * i, 1.0, 2.46 + .32 * i), (1.75 - .1 * i, 1.25, .30), w, .12 - .14 * i) for i, w in enumerate(('#2f62d9', '#c8463c', '#37a06b'))]; _kucing((.2, 1.6, 0), 1.0, -.35); lempeng([(3.0 * cos(2 * pi * i / 64), 1.7 * sin(2 * pi * i / 64)) for i in range(64)], .06, mat('karpet kamar', '#7fa7c9', .95, benjol=.6, frek=30), (-1.6, .6, .03), tumpul=.02)
    kubus((3.4, .16, 2.5), (5.4, 4.9, 6.2), mat('bingkai gambar', '#8a5b2f', .5), .05); kubus((3.0, .1, 2.1), (5.4, 4.82, 6.2), mat('kertas gambar', '#f6efdc', .9), 0); bola(.5, (4.6, 4.8, 6.6), mat('matahari gambar', '#f0b030', .8), (1, .06, 1)); lempeng([(-1.5, -.9), (1.5, -.9), (1.5, -.3), (.6, .35), (-.1, -.25), (-.7, .2), (-1.5, -.45)], .03, mat('bukit gambar', '#6fa65a', .9), (5.4, 4.74, 6.05), (pi / 2, 0, 0), tumpul=.005)
    kamera((.9, -13.8, 4.7), (.9, 0, 3.55), 36); return dict(terang=.05)
def f11din_d_bola():
    """Bola di udara untuk alat diagram, 360 x 220; pusat bola di (216, 84)."""
    H = 220; z = _di(0, 200, H)[1]; papan_lantai(-17.2, 17.2, z, .5, 3.2); a, b = _di(216, 84, H); bola_kaki(1.55, (a, 0, b), .5); _anak(-7.2, 0, z, 1.62, -.15, dict(LEMPAR), baju='#d9534a', celana='#33415c', kuncir=True); return _selesai(36, 6)
def f11din_d_lampu():
    """Lampu gantung untuk alat diagram, 360 x 220; ujung kabelnya di (180, 92)."""
    H = 220; _lampu_gantung(0, 0, _di(0, 92, H)[1], 3.3, atas=_di(0, 14, H)[1]); kubus((14, 3, .9), (0, 0, _di(0, 10, H)[1]), mat('langit-langit', '#cfd6e2', .8), .1); return _selesai(36, 4)
def _buku_rebah(x, y, z, l=8.6, d=5, t=2.6, w='#2f62d9'):
    """Buku tebal rebah, punggungnya di kiri; alasnya di z."""
    c = mat('sampul ' + w, w, .4, lapis=.4); kubus((l - .35, d - .3, t - .5), (x + .12, y, z + t / 2), mat('halaman buku', '#f4ecd8', .9, benjol=.5, frek=30), .04); [kubus((l, d, .26), (x, y, z + q), c, .08) for q in (.13, t - .13)]; kubus((.3, d, t), (x - l / 2 + .12, y, z + t / 2), c, .1)
def f11din_d_buku():
    """Buku di atas meja untuk alat diagram, 360 x 220; pusat bukunya di (180, 122), permukaan mejanya di y = 135."""
    H = 220; z = _di(0, 135, H)[1]; m = kayu('meja diagram', '#c48e58', '#8a5b2f', .5, 'X', .4, .4); kubus((23, 6, .9), (0, 0, z - .45), m, .12); [kubus((1.1, 1.1, 7), (x, y, z - 4.2), m, .08) for x in (-10, 10) for y in (-2, 2)]; _buku_rebah(0, 0, z); return _selesai(36, 5)
def f11din_d_peti():
    """Peti ditarik tali miring untuk alat diagram, 360 x 220; pusat petinya di (120, 153), talinya dari (155, 158) naik 30 derajat."""
    H = 220; z = _di(0, 188, H)[1]; papan_lantai(-17.2, 17.2, z, .6, 5); x = _di(120, 0, H)[0]; peti(x, z, 7); a, b = _di(155, 158, H); L = 10.3; p = (a + L * cos(rad(30)), -.9, b + L * sin(rad(30))); antara((a, -.9, b), p, .16, mat('tali tarik', '#d8bd8a', .9, benjol=.8, frek=9, jarak=.05)); cincin(a - .1, -.9, b, .42, .12, _baja())
    _anak(p[0] + 3.35, 0, z, 1.95, 0, dict(leher=(-.75, 1.88), tunduk=-.05, siku=((.35, 1.25), (.35, 1.25)), tangan=((1.55, 1.52), (1.75, 1.6)), lutut=((.75, -.8), (-.15, -1.0)), kaki=((1.35, -1.95), (-.2, -2.05))), arah=-1, baju='#37a06b', celana='#33415c'); return _selesai(36, 8)
def f11din_papan_nama():
    """Papan nama kedai kopi untuk papan-nama.svg, 360 x 170: digantung dua tali di x = 60 dan 120, tengah papannya di (90, 104)."""
    H = 170; Z = lambda y: _di(0, y, H)[1]; X = lambda x: _di(x, 0, H)[0]; kubus((13.6, 1.0, .9), (X(90), 0, Z(18)), kayu('palang papan', '#8a5b2f', '#5d3a1c', .8, 'X', .5, .3), .1); t = mat('tali papan', '#d8bd8a', .9, benjol=.8, frek=9, jarak=.05)
    for x in (60, 120): antara((X(x), 0, Z(20)), (X(x), 0, Z(80)), .13, t); cincin(X(x), 0, Z(82), .26, .08, _baja())
    kubus((9.6, .6, 4.6), (X(90), 0, Z(106)), kayu('papan nama', '#d9a566', '#a8743c', .7, 'X', .5, .3), .22); kubus((8.8, .1, 3.8), (X(90), -.32, Z(106)), mat('cat papan', '#2f6f62', .6), .12); c = mat('gambar cangkir', '#fbf3e2', .6)
    profil([(-1.15, .75), (1.15, .75), (.8, -.9), (-.8, -.9)], .12, c, -.42, .05); kol.objects[-1].location = (X(88), 0, Z(108)); cincin(X(88) + 1.15, -.42, Z(107), .5, .1, c); kubus((3.0, .12, .16), (X(88), -.42, Z(120)), c, .04); [pipa([(X(88) + d + .16 * sin(q * 1.1), -.42, Z(98) + .2 * q) for q in range(7)], .06, c) for d in (-.45, .15, .7)]; return _selesai(36, 4)

# ---------- pelajaran 3: kapal peti kemas dan koper ----------
def _laut_kapal(w='#2b7ba6', g='#1f6289'): lembar(lambda u, v: (-90 + 180 * u, -26 + 210 * v, .16 * noise.noise(Vector(((-90 + 180 * u) * .35, (-26 + 210 * v) * .6, 0))) + .07 * noise.noise(Vector(((-90 + 180 * u) * 1.3, (-26 + 210 * v) * 1.9, 4)))), 420, 420, mat('laut kapal', w, .14, lapis=.6, ragam=.25, gelap=g, frek=.3))
def _kapal_kontainer():
    """Kapal peti kemas menghadap kanan sepanjang 24 satuan, garis airnya di z = 0."""
    r = random.Random(7); K = [mat('kontainer ' + w, w, .55, benjol=.25, frek=9) for w in ('#d2453a', '#2f62d9', '#37a06b', '#f0a02e', '#e8ecf2', '#2f9db3', '#8a5bd1', '#c9672e')]; P = [(-11.6, -1.7), (7.6, -1.8), (10.0, -1.2), (12.0, 0), (10.0, 1.2), (7.6, 1.8), (-11.6, 1.7)]
    lempeng(P, 1.0, mat('lambung merah', '#a8352c', .5), (0, 0, .1), tumpul=.05); lempeng([(x * 1.012 + .1, y * 1.02) for x, y in P], 1.7, mat('lambung biru', '#234a86', .4, lapis=.4), (0, 0, 1.35), tumpul=.06); lempeng([(x * 1.02 + .15, y * 1.03) for x, y in P], .16, mat('garis putih', '#f3f4f7', .5), (0, 0, 2.2), tumpul=.02)
    for i in range(14):
        x = -9.4 + 1.24 * i + (1.75 if i > 2 else 0)
        if x > 9.4: continue
        t = 4 if 2 < i < 11 else 3 if i < 13 else 2
        for k in range(t):
            for y in (-1.2, -.4, .4, 1.2):
                if abs(y) > 1 and x > 8.2: continue
                kubus((1.16, .74, .62), (x, y, 2.62 + .65 * k), r.choice(K), .02)
    a = mat('anjungan', '#f5f6f8', .5); kubus((1.1, 3.0, 3.9), (-5.6, 0, 4.1), a, .06); kubus((1.3, 3.6, .7), (-5.55, 0, 6.2), a, .06); kubus((1.34, 3.4, .32), (-5.5, 0, 6.3), mat('kaca anjungan', '#22344a', .1, lapis=1), .02); [kubus((.03, .3, .22), (-5.03, y, z), mat('kaca anjungan', '#22344a', .1, lapis=1), 0) for y in (-1, 0, 1) for z in (3.2, 3.9, 4.6, 5.3)]; silinder(.5, 1.7, (-7.0, 0, 5.2), mat('cerobong', '#d2453a', .5), .05); antara((-5.6, 0, 6.5), (-5.6, 0, 8.1), .06, a)
def f11din_kapal():
    """Kapal peti kemas raksasa melaju di laut; di dekatnya sebuah perahu nelayan kecil sebagai pembanding."""
    _laut_kapal()
    with Kumpul() as g: _kapal_kontainer(); [bola(r, (x, y, -.02), mat('buih', '#f4fafc', .8, benjol=.8, frek=4), (2.4, .7, .22), goyang=.3) for x, y, r in ((12.0, -.5, .5), (11.0, -1.3, .45), (9.6, -1.8, .4), (7.6, -2.05, .35), (-11.9, -1.2, .5), (-12.8, -.4, .6), (-13.9, .3, .6))]
    induk(g.isi, (.6, 2.4, 0), (0, 0, -.32), .92)
    with Kumpul() as g: lempeng([(-1.5, -.42), (.9, -.48), (1.7, 0), (.9, .48), (-1.5, .42)], .42, mat('perahu nelayan', '#f0a02e', .5), (0, 0, .2), tumpul=.08); lempeng([(-1.35, -.3), (.85, -.34), (1.4, 0), (.85, .34), (-1.35, .3)], .06, kayu('dek perahu', '#d9b07c', '#a8743c', 1, 'X'), (0, 0, .42), tumpul=.01); _anak(-.5, 0, .42, .21, 0, baju='#d9534a')
    induk(g.isi, (-6.4, -6.6, .02), (0, 0, .35), .8); a = random.Random(3)
    [bola(a.uniform(3, 6), (-60 + 15 * i + a.uniform(-4, 4), 120, a.uniform(17, 26)), pijar('awan laut', '#ffffff', .85), (2.6, 1, .42), 24, goyang=.25) for i in range(9)]; _siang((-.45, .6, -.62), 3.4); kamera((0, -22, 7.4), (.2, 0, 3.0), 34); return dict(terang=.1)
def _koper(p, s=1):
    with Kumpul() as g:
        c, d, k = mat('koper', '#2f9db3', .4, lapis=.5), mat('koper tua', '#1f7285', .45, lapis=.4), mat('hitam koper', '#2b2f38', .5); kubus((4.0, 2.2, 5.2), (0, 0, 3.3), c, .5, seg=6); [kubus((4.06, 2.26, .22), (0, 0, z), d, .1) for z in (1.7, 2.75, 3.8, 4.85)]
        [antara((1.25, y, 5.6), (1.95, y, 8.0), .11, _baja()) for y in (-.6, .6)]; antara((2.0, -.95, 8.1), (2.0, .95, 8.1), .24, k); [cakram(x, y, .42, .42, .4, k, .06) for x in (-1.4, 1.4) for y in (-.95, .6)]; [kubus((.5, .5, .5), (x, y, .85), k, .08) for x in (-1.4, 1.4) for y in (-.75, .75)]
    return induk(g.isi, p, skala=s)
def f11din_koper():
    """Koper beroda untuk alat, 6 x 9 satuan; alas rodanya di z = 0, pegangannya di (2; 8,1)."""
    _koper((0, 0, 0)); return _selesai(9, 6, (0, 0, 4.3))
def f11din_lantai_bandara():
    """Lantai mengilap untuk alat, 360 x 34; permukaannya di y = 17."""
    a, b = mat('ubin bandara', '#dfe5ee', .15, lapis=.8), mat('ubin gelap', '#c3cddb', .15, lapis=.8); [kubus((2.36, 2.36, .5), (-16.8 + 2.4 * i, -1.0 + 2.4 * j, -.25), (a, b)[(i + j) % 2], .03) for i in range(15) for j in range(2)]; return _selesai(36, 8)
def f11din_komponen():
    """Koper di lantai untuk komponen.svg, 360 x 232; lantainya di y = 188, pegangannya di (138, 78)."""
    H = 232; x, z = _di(110, 188, H); _koper((x, 0, z), 1.35); a, b = mat('ubin bandara', '#dfe5ee', .15, lapis=.8), mat('ubin gelap', '#c3cddb', .15, lapis=.8); [kubus((2.36, 2.36, .5), (-16.8 + 2.4 * i, -1.0 + 2.4 * j, z - .25), (a, b)[(i + j) % 2], .03) for i in range(9) for j in range(2)]; return _selesai(36, 6)

# ---------- pelajaran 4: sapi, gerobak, dan kucing ----------
def _roda_kayu(x, y, z, r=1.5):
    k, b = kayu('roda kayu', '#a8713f', '#734822', 1, 'X', .5, .3), mat('besi roda', '#4c525e', .5, logam=.6); pipa([(x + (r - .12) * cos(2 * pi * i / 48), y, z + (r - .12) * sin(2 * pi * i / 48)) for i in range(48)], .15, k, siklik=True); pipa([(x + r * cos(2 * pi * i / 48), y, z + r * sin(2 * pi * i / 48)) for i in range(48)], .07, b, siklik=True)
    [antara((x, y, z), (x + (r - .15) * cos(a), y, z + (r - .15) * sin(a)), .09, k) for a in [2 * pi * i / 10 for i in range(10)]]; cakram(x, y - .17, z, .3, .36, k, .05); cakram(x, y - .2, z, .12, .42, b, .02)
def _gerobak_kayu(p, s=1, muatan=True):
    """Gerobak dua roda; porosnya di x = 0, ujung batang tariknya di x = 5,6."""
    with Kumpul() as g:
        k, t = kayu('gerobak desa', '#b98149', '#7f5129', .8, 'X', .5, .2), kayu('gerobak tegak', '#a5703c', '#6d4521', .8, 'Z', .5, .2); [_roda_kayu(0, y, 1.55) for y in (-1.35, 1.35)]; antara((0, -1.6, 1.55), (0, 1.6, 1.55), .12, mat('poros gerobak', '#4c525e', .4, logam=.8)); kubus((5.4, 2.2, .18), (0, 0, 2.0), k, .04)
        for y in (-1.1, 1.1): [kubus((5.4, .1, .26), (0, y, 2.35 + .38 * i), k, .03) for i in range(3)]; [kubus((.16, .14, 1.35), (x, y, 2.6), t, .03) for x in (-2.6, -.9, .9, 2.6)]
        [kubus((.1, 2.2, .26), (-2.66, 0, 2.35 + .38 * i), k, .03) for i in range(3)]; [antara((2.2, y, 1.95), (5.6, y * .92, 2.35), .1, k) for y in (-.8, .8)]
        if muatan: r = random.Random(4); [bola(.55, (-2.0 + .8 * i, -.55 + .55 * (j % 3), 2.65 + (.5 if j > 2 else 0)), mat('kelapa hijau', '#7fae4e', .6, ragam=.4, gelap='#5d8a36'), (1, 1, 1.12), 28, goyang=.05) for i in range(6) for j in range(3 if i in (0, 5) else 5)]
    return induk(g.isi, p, skala=s)
def _sapi(p, s=1, langkah=True):
    from fauna import hewan
    o, isi = hewan('sapi', p, s); return o
def _pasangan(x, y, z, s=1):
    """Pelana dan kuk di punggung sapi; tali tariknya tersambung ke batang gerobak."""
    k = kayu('kuk', '#a5703c', '#6d4521', 1, 'Y', .5, .3); antara((x + 1.25 * s, y - 1.0 * s, z + 3.25 * s), (x + 1.25 * s, y + 1.0 * s, z + 3.25 * s), .13 * s, k); pipa([(x + 1.25 * s, y + .78 * s * cos(q), z + 2.5 * s + .95 * s * sin(q)) for q in [pi + pi * i / 16 for i in range(17)]], .06 * s, mat('tali kuk', '#d8bd8a', .9)); [antara((x + 1.25 * s, y + q * .9 * s, z + 3.2 * s), (x - 2.6 * s, y + q * .85 * s, z + 2.35 * s), .09 * s, k) for q in (-1, 1)]
def f11din_sapi():
    """Sapi menarik gerobak penuh kelapa di jalan desa; petaninya duduk di depan gerobak."""
    _padang('#9cc56a', '#7aa84e'); lembar(lambda u, v: (-40 + 80 * u, -3.2 + 5.0 * v + .25 * sin(9 * u), .015 + .03 * noise.noise(Vector((40 * u, 5 * v, 0)))), 160, 12, mat('jalan tanah', '#c9a674', .95, benjol=.5, frek=5, ragam=.4, gelap='#a98656')); rumput(-14, 14, -5.6, -3.2, 5200, mat('helai jalan', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.15, .42), 0, .03); rumput(-16, 16, 1.9, 3.4, 4200, mat('helai jalan', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.15, .4), 0, .03)
    s = .92; _gerobak_kayu((-3.9, -.5, 0), s); _sapi((3.05, -.5, 0), s); _pasangan(3.05, -.5, 0, s)
    with Kumpul() as g: orang(dict(leher=(.12, 1.95), siku=((.6, 1.0), (.65, 1.0)), tangan=((1.35, .75), (1.4, .8)), lutut=((1.05, -.1), (1.05, -.05)), kaki=((1.25, -1.15), (1.3, -1.1))), baju='#d9772e', celana='#3a4a68', rambut='#2a1d18')
    induk(g.isi, (-1.55, -.75, 3.42), skala=.74); [pipa([(-.5, -.75 + q * .3, 3.98), (1.2, -.6 + q * .5, 3.55), (4.4, -.5 + q * .75, 3.35)], .035, mat('tali kekang', '#5a4030', .8)) for q in (-1, 1)]
    [lembar(lambda u, v, k=k: (-34 + 68 * u, 5 + 4.2 * k + 3.8 * v, .02 + .06 * k), 40, 6, mat(f'petak sawah {k % 2}', ('#a9cf6b', '#93bf58')[k % 2], .95, benjol=.6, frek=6, ragam=.3)) for k in range(4)]; [kubus((68, .3, .2), (0, 4.8 + 4.2 * k, .08 + .06 * k), mat('pematang', '#8c7a4f', .95), .05) for k in range(5)]
    for x, y, t in ((-9.5, 7, 6.4), (-7.6, 9.5, 7.2), (9.4, 8, 6.8), (11.6, 11, 7.6)): _kelapa(x, y, t)
    from adegan_hayati import _gunung
    _gunung(-14, 62, 26, 17, '#7fa3a0'); _gunung(20, 74, 34, 22, '#93b3b5'); _siang((-.5, .55, -.7), 3.4); kamera((.6, -15.5, 4.2), (.5, 0, 2.5), 38); return dict(terang=.1)
def _kelapa(x, y, t=6.5):
    b, d = mat('batang kelapa', '#9b8262', .9, benjol=.6, frek=5), mat('daun kelapa', '#5f9a3e', .7, ragam=.4); pipa([(x + .5 * (i / 6) ** 2, y, t * i / 6) for i in range(7)], .17, b, ujung=lambda q: 1.15 - .45 * q); p = (x + .5, y, t)
    for i in range(11):
        a = 2 * pi * i / 11 + .2; lembar(lambda u, v, a=a: (p[0] + 2.7 * u * cos(a) - (v - .5) * .75 * (1 - u) ** .5 * sin(a), p[1] + 2.7 * u * sin(a) + (v - .5) * .75 * (1 - u) ** .5 * cos(a), p[2] + .75 * u - 2.1 * u * u - .35 * abs(v - .5)), 14, 4, d, tebal=.02)
    [bola(.24, (p[0] + .3 * cos(q), p[1] + .3 * sin(q), t - .22), mat('kelapa hijau', '#7fae4e', .6), seg=20) for q in (0, 1.6, 3.2, 4.8)]
def f11din_sapi_kecil():
    """Sapi dengan kuk untuk alat, 9,6 x 7 satuan dan pusatnya di x = 0,3; tanahnya di z = 0, ujung kiri batang tariknya di (-3,4; 3,05)."""
    _sapi((0, 0, 0), 1.3); _pasangan(0, 0, 0, 1.3); return _selesai(9.6, 5, (.3, 0, 3.1))
def f11din_gerobak_kecil():
    """Gerobak kelapa untuk alat, 9,6 x 7 satuan dan pusatnya di x = 1,5; porosnya di x = 0, ujung batang tariknya di (5,6; 2,35)."""
    _gerobak_kayu((0, 0, 0), 1.0); return _selesai(9.6, 5, (1.5, 0, 3.1))
def f11din_jalan_tanah():
    """Jalan tanah untuk alat, 360 x 34; permukaannya di y = 17."""
    kubus((35.4, 3.4, .55), (0, 0, -.28), mat('tanah jalan', '#b9925c', .95, benjol=.7, frek=4, ragam=.5, gelap='#8f6c3e'), .12); rumput(-17.6, 17.6, 1.1, 1.65, 3600, mat('helai jalan', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.12, .34), 0, .04); r = random.Random(2); [bola(r.uniform(.07, .16), (r.uniform(-17, 17), r.uniform(-1.4, .8), .02), mat('kerikil', '#9b9184', .9), (1.3, 1, .7), 16, goyang=.2) for _ in range(46)]; return _selesai(36, 8)
def f11din_pasangan_gaya():
    """Kucing di atas Bumi dan kucing di lantai untuk pasangan-gaya.svg, 360 x 260."""
    from adegan_gerak import bumi
    H = 260; x, z = _di(70, 96, H); _kucing((x, 0, z), 3.0); a, b = _di(70, 196, H); bumi(a, b, 4.6); x, z = _di(246, 126, H); _kucing((x, 0, z), 3.0); papan_lantai(x - 5.4, x + 5.8, z, .7, 4); return _selesai(36, 5)

# ---------- pelajaran 5: gaya gesek ----------
def _lemari(p, s=1, w=('#c48e58', '#8a5b2f'), putar=0):
    """Lemari dua pintu selebar 5,6 dan setinggi 9 satuan; alasnya di z = 0."""
    with Kumpul() as g:
        k, t, b = kayu('lemari', w[0], w[1], .5, 'Z', .4, .4), kayu('lemari tua', campur(w[0], '#000000', .25), campur(w[1], '#000000', .25), .5, 'X', .4, .4), mat('gagang lemari', '#d8b45a', .25, logam=1); kubus((5.4, 3.0, 8.2), (0, 0, 4.5), k, .06); kubus((6.0, 3.4, .5), (0, 0, 8.75), t, .1); kubus((5.7, 3.2, .7), (0, 0, .4), t, .06); [kubus((2.5, .16, 6.9), (x, -1.52, 4.55), k, .05) for x in (-1.32, 1.32)]; [kubus((1.8, .1, u), (x, -1.62, z), t, .04) for x in (-1.32, 1.32) for u, z in ((3.4, 6.05), (2.4, 2.6))]; [antara((x, -1.75, 4.1), (x, -1.75, 5.0), .08, b) for x in (-.3, .3)]
    return induk(g.isi, p, (0, 0, putar), s)
MENDORONG = dict(leher=(1.0, 1.62), tunduk=.2, siku=((1.5, 1.35), (1.45, 1.05)), tangan=((2.42, 1.75), (2.42, 1.2)), lutut=((.35, -.95), (-.75, -.8)), kaki=((-.15, -1.95), (-1.65, -1.75)))
def f11din_lemari():
    """Dua orang memindahkan lemari: satu mendorong sekuat tenaga, satu lagi menarik karpet di bawahnya."""
    _ruang('#dfe6ea', ('#b98a5c', '#8c6038'), 5.4); _lemari((1.6, .6, .14), .82); lembar(lambda u, v: (-1.4 + 7.4 * u, -2.0 + 4.4 * v, .07 + (.09 * sin(26 * u) * max(0, (u - .72) / .28))), 120, 20, mat('karpet lemari', '#b5384a', .95, benjol=.8, frek=26), tebal=.06); [kubus((.16, 4.3, .02), (x, .2, .115), mat('garis karpet', '#f0d9a8', .95), 0) for x in (-1.0, -.6, 3.6)]
    with Kumpul() as g: orang(dict(MENDORONG), baju='#2f6fd0', celana='#33415c', rambut='#17130f', kulit='#b97b52')
    induk(g.isi, (-3.05, -.3, 2.12), skala=1.02)
    _anak(8.3, -.6, 0, .92, 0, dict(leher=(-.75, 1.88), tunduk=-.05, siku=((.35, 1.0), (.35, 1.0)), tangan=((1.5, .45), (1.5, .45)), lutut=((.75, -.8), (-.15, -1.0)), kaki=((1.35, -1.95), (-.2, -2.05))), arah=-1, baju='#e08a1e', celana='#4a3a63', kuncir=True)
    kubus((3.0, .14, 3.8), (-6.4, 5.2, 6.0), mat('bingkai jendela', '#f6f3ec', .5), .05); kubus((2.6, .1, 3.4), (-6.4, 5.12, 6.0), pijar('langit kamar', '#cfe4f7', .9), 0); kubus((.12, .16, 3.4), (-6.4, 5.06, 6.0), mat('bingkai jendela', '#f6f3ec', .5), .02); kubus((2.6, .16, .12), (-6.4, 5.06, 6.0), mat('bingkai jendela', '#f6f3ec', .5), .02)
    bubut([(0, 0), (.75, 0), (.95, 1.5), (.85, 1.52), (.68, .1), (0, .1)], mat('pot kamar', '#d9784a', .7), (-6.6, 3.6, 0)); [bola(1, (-6.6 + .8 * cos(a), 3.6 + .5 * sin(a), 2.5 + .5 * (i % 3)), mat('daun kamar', '#4f9a52', .6, ragam=.4), (.3, .12, .95), 20, (.5 * sin(a), .7 * cos(a), 0)) for i, a in enumerate([2 * pi * i / 9 for i in range(9)])]
    kamera((1.9, -15.2, 5.0), (1.9, 0, 3.85), 32); return dict(terang=.05)
def f11din_dorong_lemari():
    """Orang mendorong lemari untuk alat, 18 x 11 satuan; alasnya di z = 0, sisi kiri lemarinya di x = 1."""
    _lemari((3.9, 0, 0), 1.02)
    with Kumpul() as g: orang(dict(MENDORONG), baju='#2f6fd0', celana='#33415c', rambut='#17130f', kulit='#b97b52')
    induk(g.isi, (-2.55, -.2, 2.95), skala=1.44); return _selesai(18, 5, (0, 0, 4.9))
def _jalur(m, tepi=None): kubus((40, 3.2, .5), (0, .02, -.28), m, .04); [tepi() for _ in (1,) if tepi]; return _selesai(36, 8)
def f11din_ubin():
    """Lantai ubin 360 x 34 yang bisa disambung ke kiri dan ke kanan; permukaannya di y = 17."""
    a, b = mat('ubin krem', '#e2d3bb', .35, lapis=.5), mat('ubin cokelat', '#c4a884', .35, lapis=.5); return _jalur(mat('nat', '#f4efe6', .9), lambda: [kubus((2.2, 1.6, .5), (-19.125 + 2.25 * i, -.9 + 1.7 * j, -.2), (a, b)[(i + j) % 2], .04) for i in range(18) for j in range(2)])
def f11din_ubin_basah():
    """Lantai ubin yang tergenang air, 360 x 34, bisa disambung."""
    a, b = mat('ubin krem', '#e2d3bb', .35, lapis=.5), mat('ubin cokelat', '#c4a884', .35, lapis=.5); [kubus((2.2, 1.6, .5), (-19.125 + 2.25 * i, -.9 + 1.7 * j, -.2), (a, b)[(i + j) % 2], .04) for i in range(18) for j in range(2)]; return _jalur(mat('nat', '#f4efe6', .9), lambda: kubus((40, 3.5, .16), (0, 0, .1), mat('genangan', '#5fb0e6', .03, lapis=1, alfa=.5), .04))
def f11din_karpet():
    """Karpet 360 x 34 yang bisa disambung; permukaannya di y = 17."""
    return _jalur(mat('alas karpet', '#8d2435', .95), lambda: (rumput(-20, 20, -1.5, 1.5, 30000, mat('bulu karpet', '#c04a5a', .95, ragam=.5, gelap='#8d2435', frek=1.2), (.10, .2), -.02, .035), [kubus((.9, .3, .02), (-19.35 + 2.25 * i, -1.0, .13), mat('pola karpet', '#f0d9a8', .95), 0) for i in range(18)]))

# ---------- pelajaran 6: bidang miring ----------
def _truk_kecil(p, putar=(0, 0, 0), s=1, w='#d9534a'):
    from adegan_trigonometri import _truk, _drum
    with Kumpul() as g: _truk(w); [_drum(x, y, 1, c) for x, y, c in ((.6, .35, '#2f62d9'), (.7, -.4, '#f0b429'), (1.5, .3, '#37a06b'), (1.6, -.42, '#2f62d9'), (2.5, .1, '#f0b429'))]
    return induk(g.isi, p, putar, s)
def f11din_lajur():
    """Truk dengan rem blong masuk ke lajur penyelamat yang menanjak dan berisi kerikil tebal."""
    a = rad(9); _padang('#93bd68', '#6f9c49'); naik = lambda x: max(0, (x + 5) * math.tan(a)); r = random.Random(3)
    # jalan utama menurun ke kanan depan, lajur kerikil menanjak ke kanan
    lembar(lambda u, v: (-34 + 70 * u, -7.4 + 5.4 * v, .02), 60, 4, mat('aspal tol', '#5d6370', .9, benjol=.3, frek=14, ragam=.2)); [kubus((2.2, .16, .03), (-32 + 4.4 * i, -4.7, .04), mat('garis tol', '#f3f4f7', .7), 0) for i in range(16)]; [kubus((70, .14, .03), (1, y, .04), mat('garis tol', '#f3f4f7', .7), 0) for y in (-7.1, -2.2)]
    lembar(lambda u, v: (-14 + 46 * u, -1.6 + 5.2 * v, naik(-14 + 46 * u) + .05 + .09 * noise.noise(Vector((46 * u * 1.7, 5.2 * v * 1.7, 0)))), 260, 40, mat('kerikil', '#b9ad97', .95, benjol=1, frek=9, jarak=.12, ragam=.6, gelap='#8d8371'))
    lembar(lambda u, v: (-14 + 46 * u, -1.6 - .02 * v, naik(-14 + 46 * u) * (1 - v) - .1), 100, 3, mat('dinding tanah', '#9a7a55', .95, ragam=.5)); [bola(r.uniform(.07, .19), (x, y, naik(x) + .1), mat(f'batu {i % 3}', ('#a89c88', '#c7bca6', '#8f8674')[i % 3], .95), (1.2, 1, .75), 12, goyang=.25) for i, (x, y) in enumerate([(r.uniform(-10, 15), r.uniform(-1.4, 3.4)) for _ in range(420)])]
    for x in range(-12, 24, 2): z = naik(x); kubus((.2, .2, 1.1), (x, 3.9, z + .55), mat('tiang pagar tol', '#dfe3ea', .4, logam=.5), .03)
    lembar(lambda u, v: (-14 + 46 * u, 3.8, naik(-14 + 46 * u) + .75 + .34 * v), 60, 2, mat('pagar tol', '#cfd5de', .3, logam=.7), tebal=.06)
    _truk_kecil((-3.6, 1.0, naik(-3.6) + .02), (0, -a, 0), .98); [bola(r.uniform(.1, .24), (-3.4 - r.uniform(0, 2.2), 1 + r.uniform(-1.3, 1.3), naik(-4) + r.uniform(.1, .8)), mat('debu', '#d8ccb6', .95, alfa=.75), seg=14, goyang=.3) for _ in range(26)]
    antara((-7.4, -1.9, 0), (-7.4, -1.9, 3.6), .09, mat('tiang rambu', '#8d95a3', .4, logam=.7)); kubus((3.4, .12, 1.7), (-7.4, -2.0, 4.1), mat('rambu hijau', '#1f7a4d', .5), .12); lempeng([(-1.2, -.42), (1.2, .28), (1.2, -.42)], .05, mat('rambu putih', '#ffffff', .6), (-7.4, -2.09, 4.05), (pi / 2, 0, 0), tumpul=.01); lempeng([(-.55, -.07), (.1, .12), (.06, .27), (.5, .2), (.24, -.16), (.2, -.02), (-.5, -.22)], .05, mat('rambu putih', '#ffffff', .6), (-7.5, -2.09, 4.5), (pi / 2, 0, 0), tumpul=.01)
    from adegan_hayati import _gunung
    _gunung(-24, 60, 30, 17, '#7fa3a0'); _gunung(18, 74, 36, 23, '#93b3b5'); [pohon(x, y, 0, s) for x, y, s in ((-13, 9, 2.0), (-9, 12, 2.4), (17, 13, 2.6), (12, 15, 2.2), (-17, 14, 2.4), (6, 17, 2.4), (0, 14, 2.0))]; _siang((.5, .55, -.7), 3.3); kamera((.2, -15.5, 5.4), (.4, 0, 2.2), 37); return dict(terang=.1)
def f11din_peti_kecil():
    """Peti untuk alat papan, 5 x 5 satuan; alasnya di z = 0 dan sisinya 4,6."""
    peti(0, 0, 4.6); return _selesai(5, 0, (0, 0, 2.4))
def _papan(m): kubus((29.6, 3.0, 1.1), (0, 0, 0), m, .1); return _selesai(30, 0)
def f11din_papan_kayu():
    """Papan 300 x 14 untuk alat papan."""
    return _papan(kayu('papan alat miring', '#d2a066', '#9c6a38', .5, 'X', .4, .4))
def f11din_papan_karet(): return _papan(mat('karet', '#3f4552', .85, benjol=.6, frek=22))
def f11din_papan_es(): return _papan(mat('es papan', '#bfe3f5', .08, lapis=1, ragam=.4, gelap='#8fc4e6', frek=.8))
def f11din_bidang():
    """Peti di bidang miring 30 derajat untuk bidang-miring.svg, 360 x 236; kaki bidangnya di (36, 206), pusat petinya di (166, 110)."""
    H = 236; a = rad(30); x0, z0 = _di(36, 206, H); L = 27.5; profil([(x0, z0), (x0 + L * cos(a), z0), (x0 + L * cos(a), z0 + L * sin(a))], 5, kayu('ganjal', '#d2a066', '#9c6a38', .4, 'X', .4, .4), 0, .12); kubus((35, 6, .8), (0, 0, z0 - .42), kayu('meja bidang', '#b98350', '#805327', .5, 'X', .5, .3), .1)
    with Kumpul() as g: peti(0, 0, 5.2)
    x, z = _di(166, 110, H); q = 2.6; induk(g.isi, (x + q * sin(a), 0, z - q * cos(a)), (0, -a, 0)); return _selesai(36, 4)

# ---------- pelajaran 7: lift ----------
def _timbangan(p, s=1, w='#f4f5f8'):
    """Timbangan badan; bagian atasnya di z = 0,5 s."""
    with Kumpul() as g:
        kubus((3.0, 2.6, .36), (0, 0, .28), mat('timbangan badan ' + w, w, .3, lapis=.6), .12); kubus((2.6, 2.2, .06), (0, 0, .48), mat('alas timbangan', '#3f4759', .8, benjol=.5, frek=30), .03); kubus((1.5, .1, .24), (0, -1.31, .3), mat('layar timbangan', '#9fd8c2', .15, pijar=.35), .03); [kubus((.3, .3, .12), (x, y, .06), mat('kaki timbangan', '#2b303b', .8), .03) for x in (-1.2, 1.2) for y in (-1, 1)]
    return induk(g.isi, p, (0, 0, 0), s)
def f11din_lift():
    """Lift barang yang terbuka: seorang anak berdiri di timbangan badan, orang lain menunggu di lantai."""
    b, k = mat('dinding lift', '#c9d0dc', .32, logam=.75), mat('bingkai lift', '#8a93a5', .3, logam=.85); kubus((44, 14, .3), (0, 0, -.15), mat('lantai lobi', '#ddd3c2', .3, lapis=.5), 0)
    [kubus((13.8, .3, 14), (s * 11.4, 2.2, 7), mat('dinding lobi', '#e7ddcc', .9, benjol=.08, frek=7), 0) for s in (-1, 1)]; kubus((9.1, .3, 5.0), (0, 2.2, 11.5), mat('dinding lobi', '#e7ddcc', .9, benjol=.08, frek=7), 0)
    # kabin: tiga dinding, lantai, langit-langit berlampu, pegangan
    kubus((9.0, 6.4, .2), (0, 5.4, .02), mat('lantai lift', '#6f7788', .5, benjol=.3, frek=20), 0); kubus((9.0, .2, 9.2), (0, 8.4, 4.6), b, 0); [kubus((.2, 6.4, 9.2), (s * 4.5, 5.4, 4.6), b, 0) for s in (-1, 1)]; [kubus((.06, .1, 8.6), (x, 8.26, 4.5), k, .02) for x in (-2.9, -1.0, 1.0, 2.9)]
    kubus((9.0, 6.4, .2), (0, 5.4, 9.1), mat('langit lift', '#f4f5f8', .6), 0); kubus((5.2, 3.0, .08), (0, 5.2, 8.96), pijar('lampu lift', '#fff6e2', 5), .05); antara((-4.0, 8.05, 3.6), (4.0, 8.05, 3.6), .11, k); [antara((s * 4.2, 3.0, 3.6), (s * 4.2, 8.0, 3.6), .11, k) for s in (-1, 1)]
    # kusen, dua daun pintu yang terbuka, layar penunjuk arah
    [kubus((.5, .9, 9.2), (s * 4.75, 2.1, 4.6), k, .06) for s in (-1, 1)]; kubus((10.0, .9, .5), (0, 2.1, 9.25), k, .06); [kubus((1.0, .16, 8.9), (s * 4.0, 2.6, 4.5), mat('daun pintu lift', '#aeb7c6', .28, logam=.8), .03) for s in (-1, 1)]
    kubus((3.0, .3, 1.1), (0, 1.9, 10.3), mat('papan arah', '#20242e', .3, lapis=.6), .1); lempeng([(-.32, -.22), (.32, -.22), (0, .32)], .06, pijar('panah lift', '#ff9d3a', 4), (.75, 1.7, 10.3), (pi / 2, 0, 0), tumpul=.01); [kubus((.16, .06, .6), (x, 1.72, 10.3), pijar('panah lift', '#ff9d3a', 4), .02) for x in (-.9, )]; [kubus((.34, .06, .12), (-1.0, 1.72, 10.3 + q), pijar('panah lift', '#ff9d3a', 4), .02) for q in (-.26,)]
    kubus((.7, .2, 1.6), (6.4, 2.0, 4.6), k, .08); [cakram(6.4, 1.86, z, .2, .12, pijar('tombol lift', w, v), .03) for z, w, v in ((5.0, '#ffb14a', 3), (4.3, '#eef1f6', .7))]
    _timbangan((-.9, 4.7, .12), 1.15); _anak(-.9, 4.7, .7, 1.06, -.45, dict(DIAM, tunduk=.2, leher=(.1, 1.98), siku=((.3, .95), (.3, .95)), tangan=((.72, .35), (.72, .35))), baju='#d9534a', celana='#33415c', rambut='#2a1d18')
    kubus((1.7, .8, 1.3), (2.6, 6.0, .78), mat('kardus lift', '#c99a63', .85), .05); kubus((.3, .82, 1.32), (2.6, 6.0, .78), mat('lakban', '#e6cf9c', .5), .02)
    _anak(6.7, -.6, 0, 1.12, 2.5, dict(DIAM, siku=((-.35, 1.0), (.3, 1.0)), tangan=((-.2, .2), (.75, .6))), baju='#37a06b', celana='#5a4632', rambut='#17130f', kuncir=True, kulit='#b97b52')
    bubut([(0, 0), (.9, 0), (1.15, 1.9), (1.03, 1.93), (.8, .12), (0, .12)], mat('pot lobi', '#5f7fae', .45, lapis=.4), (-7.6, .4, 0)); [bola(1, (-7.6 + .9 * cos(a), .4 + .6 * sin(a), 3.1 + .6 * (i % 3)), mat('daun lobi', '#4f9a52', .6, ragam=.4), (.34, .13, 1.1), 20, (.5 * sin(a), .7 * cos(a), 0)) for i, a in enumerate([2 * pi * i / 10 for i in range(10)])]
    langit([(-1, '#c2b29c'), (0, '#f6efe4'), (1, '#e9f0fb')], .6); lampu((-7, -9, 11), 1300, 4, '#fff0da', (0, 2, 3)); lampu((8, -7, 9), 600, 4, '#dce8ff', (2, 2, 3)); titik((0, 4.6, 7.6), 260, '#fff2dc', .5); kamera((.6, -14.5, 5.3), (.3, 2, 4.55), 33); return dict(terang=.1)
def _kabin(p, s=1):
    """Kabin lift dari depan, 12 x 15 satuan: orang berdiri di timbangan. Lantai kabinnya di z = 0,3."""
    with Kumpul() as g:
        b, k = mat('dinding kabin', '#d5dbe6', .45, logam=.35), mat('rangka kabin', '#5d6679', .35, logam=.6); kubus((11.2, .2, 13.4), (0, 2.1, 7.0), b, 0); [kubus((.06, .1, 13.0), (x, 1.95, 7.0), mat('lipit kabin', '#b4bccb', .4, logam=.4), .02) for x in (-3.4, 0, 3.4)]; antara((-5.2, 1.7, 5.6), (5.2, 1.7, 5.6), .13, k)
        kubus((11.8, 4.6, .4), (0, 0, .1), k, .06); kubus((11.8, 4.6, .5), (0, 0, 13.9), k, .06); [kubus((.4, 4.4, 13.5), (q * 5.66, 0, 7.0), k, .06) for q in (-1, 1)]; kubus((5.4, 2.4, .12), (0, -.2, 13.6), pijar('lampu kabin', '#fff3d6', 2.4), .04); _timbangan((0, -.3, .3), 1.35); _anak(0, -.3, .98, 1.78, -.75, dict(DIAM), baju='#d9534a', celana='#33415c', rambut='#2a1d18')
    return induk(g.isi, p, (0, 0, 0), s)
def f11din_kabin():
    """Kabin untuk alat lift, 12 x 15 satuan."""
    _kabin((0, 0, 0)); return _selesai(15, 4, (0, 0, 7.05))
def f11din_tiga_lift():
    """Tiga kabin untuk tiga-lift.svg, 360 x 214; dasar kabinnya di y = 140, tengahnya di x = 66, 180, dan 294."""
    for x in (66, 180, 294): a, z = _di(x, 140, 214); _kabin((a, 0, z), .84)
    return _selesai(36, 2)

# ---------- pelajaran 8: benda terhubung ----------
def _lekuk(r, t, m, p=(0, 0, 0)):
    """Roda beralur untuk tali, sumbunya ke arah y."""
    return bubut([(0, -t / 2), (r, -t / 2), (r, -t * .3), (r * .86, 0), (r, t * .3), (r, t / 2), (0, t / 2)], m, p, rot=(pi / 2, 0, 0))
def f11din_katrol():
    """Katrol untuk alat katrol, 6 x 6 satuan, pusatnya di tengah; alur talinya berjari-jari 2,4."""
    _lekuk(2.7, 1.2, mat('roda katrol', '#e0a23a', .35, lapis=.6)); m = _baja(); cakram(0, -.62, 0, .55, .2, m, .05); [cakram(1.5 * cos(a), -.55, 1.5 * sin(a), .42, .16, mat('lubang katrol', '#a8711f', .5), .05) for a in [2 * pi * i / 5 + .3 for i in range(5)]]; return _selesai(6, 0)
def _beban(p, s=1):
    """Beban besi berkait setinggi 6,3 satuan; dasarnya di z = 0."""
    with Kumpul() as g: bubut([(0, 0), (1.9, 0), (2.1, .2), (2.1, 3.9), (1.9, 4.2), (.75, 4.5), (.55, 4.8), (.55, 5.1), (0, 5.1)], mat('beban besi', '#66708a', .3, logam=.75, lapis=.3)); cincin(0, 0, 5.62, .5, .14, _baja())
    return induk(g.isi, p, (0, 0, 0), s)
def f11din_beban():
    """Beban untuk alat katrol, 5 x 6,6 satuan; kaitnya di (0, 6,3), dasarnya di z = 0."""
    _beban((0, 0, 0)); return _selesai(6.6, 0, (0, 0, 3.15))
def _kereta(p, s=1):
    """Kereta kecil beroda selebar 7,4 satuan; rodanya menyentuh z = 0, gandengannya di (3,7, 1,5)."""
    with Kumpul() as g: kubus((6.6, 2.6, .8), (0, 0, 1.3), kayu('kereta meja', '#c48e58', '#8a5b2f', .7, 'X', .4, .4), .12); [cakram(x, -1.35, .62, .62, .34, mat('roda kereta', '#2b303b', .6), .06) for x in (-2.1, 2.1)]; [cakram(x, -1.56, .62, .24, .2, _baja(), .03) for x in (-2.1, 2.1)]; kubus((3.6, 2.0, 1.9), (-.2, 0, 2.65), mat('balok besi', '#66708a', .3, logam=.75), .14); cincin(3.55, 0, 1.5, .28, .1, _baja())
    return induk(g.isi, p, (0, 0, 0), s)
def f11din_kereta_meja():
    """Kereta untuk alat katrol, 8 x 4,4 satuan."""
    _kereta((0, 0, 0)); return _selesai(8, 0, (0, 0, 1.9))
def f11din_dua_langkah():
    """Untuk dua-langkah.svg, 360 x 216: kereta di meja yang ditarik beban lewat katrol, lalu keretanya saja. Permukaan mejanya di y = 112."""
    H = 216; z = _di(0, 112, H)[1]; k = kayu('meja katrol', '#d2a066', '#9c6a38', .5, 'X', .4, .4)
    for a, b in ((8, 132), (212, 348)):
        x0, x1 = _di(a, 0, H)[0], _di(b, 0, H)[0]; kubus((x1 - x0, 3.6, .8), ((x0 + x1) / 2, 0, z - .4), k, .08); [kubus((.9, 2.6, 6.4), (x, .2, z - 4.0), k, .06) for x in (x0 + 1.1, x1 - 1.1)]
    for x in (58, 262): _kereta((_di(x, 0, H)[0], 0, z), 1)
    X, R = _di(146, 0, H)[0], 1.4; _lekuk(R * 1.14, .9, mat('roda katrol', '#e0a23a', .35, lapis=.6), (X, 0, z + 1.5 - R)); cakram(X, -.5, z + 1.5 - R, .36, .2, _baja(), .05); [antara((X, y, z + 1.5 - R), (X - 1.6, y, z - .4), .16, _baja()) for y in (-.62, .62)]
    t = mat('tali katrol', '#c9a063', .8); antara((_di(94, 0, H)[0], 0, z + 1.5), (X, 0, z + 1.5), .1, t); pipa([(X + R * cos(q), 0, z + 1.5 - R + R * sin(q)) for q in [pi * i / 24 for i in range(13)]], .1, t); zb = _di(0, 184, H)[1]; antara((X + R, 0, z + 1.5 - R), (X + R, 0, zb + 4.6), .1, t); _beban((X + R, 0, zb), .8); antara((_di(298, 0, H)[0], 0, z + 1.5), (_di(316, 0, H)[0], 0, z + 1.5), .1, t); return _selesai(36, 3)
def f11din_lift_pemberat():
    """Gedung dibelah: kabin lift berisi penumpang di kiri, pemberat di kanan, keduanya digantung pada tali di satu roda besar."""
    kubus((46, .4, 26), (0, 4.4, 9), mat('dinding ruang luncur', '#cfc8bb', .95, benjol=.2, frek=6), 0); [kubus((46, .1, .08), (0, 4.18, z), mat('sambungan beton', '#b3ab9d', .95), 0) for z in (3.1, 6.6, 10.1, 13.6)]; lantai = mat('beton lantai', '#a9a59c', .9, benjol=.3, frek=9)
    for z in (0, 8.6): [kubus((12, 8, .7), (s * 15.6, .3, z - .35), lantai, .05) for s in (-1, 1)]
    kubus((46, 8, .7), (0, .3, -1.6), lantai, .05); [kubus((.45, .5, 26), (x, 3.7, 8), mat('rel lift', '#6d7585', .4, logam=.7), .04) for x in (-7.4, .5, 2.3, 5.9)]; kubus((16.6, 2.6, .8), (-.6, 1.6, 10.75), mat('balok baja', '#d9772e', .5, lapis=.3), .08)
    Z, R, xl, xr = 12.3, 1.35, -3.4, 4.1; b = _baja(); A, B = xl + R, xr - R
    for X in (A, B): _lekuk(R * 1.14, 1.0, mat('roda lift', '#3f7fd0', .35, lapis=.5), (X, .6, Z)); cakram(X, .06, Z, .4, .3, b, .05); [cakram(X + .88 * cos(a), .13, Z + .88 * sin(a), .25, .2, mat('lubang roda lift', '#2c5fa3', .5), .05) for a in [2 * pi * i / 5 + .3 for i in range(5)]]; [kubus((.4, .3, 1.5), (X, y, 11.8), b, .05) for y in (-.2, 1.5)]
    t = mat('tali baja', '#474d59', .4, logam=.6)
    for dy in (-.18, .18): antara((xl, .6 + dy, 9.4), (xl, .6 + dy, Z), .08, t); antara((xr, .6 + dy, 4.6), (xr, .6 + dy, Z), .08, t); antara((A, .6 + dy, Z + R), (B, .6 + dy, Z + R), .08, t); pipa([(A + R * cos(q), .6 + dy, Z + R * sin(q)) for q in [pi / 2 + pi * i / 20 for i in range(11)]], .08, t); pipa([(B + R * cos(q), .6 + dy, Z + R * sin(q)) for q in [pi * i / 20 for i in range(11)]], .08, t)
    k, d = mat('rangka lift', '#5d6679', .35, logam=.6), mat('dinding kabin lift', '#e3e8f1', .5, logam=.1)
    with Kumpul() as g:
        kubus((7.0, 4.4, .4), (0, 0, 0), k, .06); kubus((7.0, 4.4, .4), (0, 0, 7.0), k, .06); kubus((6.6, .2, 6.7), (0, 2.0, 3.5), d, 0); [kubus((.24, 4.2, 6.7), (s * 3.36, 0, 3.5), k, .05) for s in (-1, 1)]; kubus((3.4, 2.2, .1), (0, 0, 6.75), pijar('lampu kabin lift', '#fff3d6', 5), .04); kubus((1.3, .8, .7), (0, .3, 7.5), k, .06); cincin(0, .3, 8.05, .32, .1, k)
        _anak(-1.9, -.2, .2, .92, -.3, dict(DIAM), baju='#2f6fd0', celana='#33415c', rambut='#17130f', kulit='#b97b52'); _anak(.3, .3, .2, .96, -2.6, dict(DIAM), baju='#f0a02e', celana='#4a3a63', kuncir=True); _anak(2.2, -.3, .2, .7, -2.9, dict(DIAM), baju='#37a06b', celana='#5a4632', rambut='#2a1d18')
    induk(g.isi, (-3.4, .3, 1.35))
    with Kumpul() as g:   # pemberat: tumpukan balok beton di rangka baja
        [kubus((.3, 1.2, 5.2), (s * 1.3, 0, 2.7), k, .04) for s in (-1, 1)]; [kubus((2.96, 1.3, .3), (0, 0, z), k, .04) for z in (.1, 5.3)]; [kubus((2.2, 1.0, .56), (0, 0, .58 + .62 * i), mat('balok pemberat', '#9aa2b0', .7, benjol=.4, frek=10), .05) for i in range(6)]; cincin(0, 0, 5.7, .3, .1, k)
    induk(g.isi, (xr, .6, -1.0))
    _anak(11.6, -1.0, 0, 1.0, 2.7, dict(DIAM, siku=((-.35, 1.0), (.3, 1.0)), tangan=((-.2, .2), (.75, .6))), baju='#8a5bd1', celana='#33415c', kuncir=True); bubut([(0, 0), (.8, 0), (1.0, 1.6), (.9, 1.63), (.7, .1), (0, .1)], mat('pot lantai', '#d9784a', .7), (-11.8, .6, 0)); [bola(1, (-11.8 + .8 * cos(a), .6 + .5 * sin(a), 2.6 + .5 * (i % 3)), mat('daun lantai', '#4f9a52', .6, ragam=.4), (.3, .12, 1.0), 20, (.5 * sin(a), .7 * cos(a), 0)) for i, a in enumerate([2 * pi * i / 9 for i in range(9)])]
    langit([(-1, '#b9b4aa'), (0, '#f2eee6'), (1, '#eaf1fb')], .62); lampu((-9, -11, 13), 2000, 5, '#fff0da', (0, 1, 5)); lampu((11, -9, 11), 1000, 5, '#dce8ff', (3, 1, 5)); kamera((.4, -30, 7.2), (.1, 0, 6.45), 39); return dict(terang=.1)

# ---------- pelajaran 9: kecepatan terminal ----------
def f11din_hujan():
    """Anak berpayung di jalan kampung saat hujan; tetesnya memercik di payung dan di jalan."""
    from adegan_f11_kinematika import _payung
    r = random.Random(12); _padang('#86b065', '#668f49'); lembar(lambda u, v: (-30 + 60 * u, -5 + 7.5 * v, .03), 40, 6, mat('jalan basah', '#6d7480', .12, lapis=1, benjol=.12, frek=6, ragam=.25)); [lempeng([((a + .25 * sin(5 * t)) * cos(t), b * (1 + .2 * sin(3 * t)) * sin(t)) for t in [2 * pi * i / 40 for i in range(40)]], .02, mat('genangan jalan', '#a9c8de', .03, lapis=1), (x, y, .045), tumpul=0) for x, y, a, b in ((-4.6, -2.0, 2.1, .7), (5.4, -3.2, 2.4, .7), (8.6, .4, 1.7, .5))]
    q = dict(DIAM, tunduk=.05, siku=((-.1, .9), (.6, 1.1)), tangan=((.1, -.05), (1.16, 1.6)))
    with Kumpul() as g: orang(q, baju='#f0b429', celana='#2f5f9e', kuncir=True); _payung(1.16, 1.6, -.16, r=2.35)
    induk(g.isi, (-1.6, -.6, 2.5), (0, 0, -.35), 1.05); _kucing((1.5, -1.0, .04), 1.0, 2.6)
    t = mat('tetes hujan jalan', '#d9ecf8', .05, lapis=1, pijar=.3, alfa=.8)
    for _ in range(420):
        x, y, z = r.uniform(-14, 14), r.uniform(-4, 9), r.uniform(.6, 12.5)
        if not (-4.4 < x < 1.6 and -3.2 < y < 2 and z < 6.6): antara((x, y, z), (x + .03, y, z + r.uniform(.3, .62)), .026, t)
    for _ in range(60): x, y = r.uniform(-10, 11), r.uniform(-4.4, 2.2); pipa([(x + .24 * cos(2 * pi * i / 16), y + .24 * sin(2 * pi * i / 16), .06) for i in range(16)], .014, t, siklik=True); [antara((x, y, .05), (x + .1 * cos(a), y + .1 * sin(a), .24), .012, t) for a in (0, 2.1, 4.2)]
    rumah(-9.4, 9.5, 0, 6.4, 4.4, 3.2); rumah(9.8, 11, 0, 6.8, 4.6, 3.4); [pohon(x, y, 0, s, w) for x, y, s, w in ((-3.4, 11, 2.0, '#5a8f4a'), (3.4, 12.5, 2.3, '#5f9450'), (-15.6, 10, 2.2, '#5a8f4a'), (16.4, 9, 2.1, '#5f9450'))]
    langit([(-1, '#8a93a1'), (0, '#c3ccd8'), (1, '#93a1b5')], .95); matahari((.3, .5, -.8), 1.3, '#f2f4fa', 12); kamera((.5, -16.4, 4.3), (.1, 0, 3.7), 37); return dict(terang=.12)
TELUNGKUP = dict(leher=(0, 2.0), tunduk=.12, siku=((.55, 2.35), (.55, 2.35)), tangan=((1.0, 3.1), (1.0, 3.1)), lutut=((-.25, -1.0), (-.25, -1.0)), kaki=((.55, -1.75), (.55, -1.75)))
def _penerjun(kaki, tangan, s=1):
    """Penerjun yang menelungkup menghadap ke kanan, dilihat dari samping depan. kaki dan tangan: seberapa lebar dibuka."""
    b, c, k, h = mat('baju terjun', '#d9534a', .6, benjol=.2, frek=14), mat('celana terjun', '#2f3f63', .7, benjol=.2, frek=14), mat('kulit terjun', '#c98d62', .55, sss=.15), mat('helm terjun', '#f0b429', .25, lapis=.8)
    with Kumpul() as g:
        kapsul((-1.0, 0, 0), (1.0, 0, .12), .46, b, .50); kapsul((-1.25, 0, .02), (-1.0, 0, 0), .42, c); bola(.60, (2.0, 0, .30), k); bola(.68, (1.94, 0, .40), h, (1.02, 1, .96)); kubus((.24, .84, .34), (2.50, 0, .32), mat('kaca mata terjun', '#1d2430', .08, lapis=1), .1); kubus((1.7, .9, .5), (0, 0, .62), mat('ransel terjun', '#2f9db3', .5, lapis=.3), .16)
        for q in (-1, 1):
            kapsul((.85, q * .4, .1), (1.15, q * tangan, .22), .20, b, .18); kapsul((1.15, q * tangan, .22), (2.0 if tangan > .9 else .2, q * tangan * 1.1, .55 if tangan > .9 else 0), .16, b, .13); bola(.17, (2.0 if tangan > .9 else .2, q * tangan * 1.1, .55 if tangan > .9 else 0), k)
            kapsul((-1.2, q * .22, 0), (-2.2, q * kaki, -.02), .27, c, .23); kapsul((-2.2, q * kaki, -.02), (-2.9, q * kaki * 1.15, .75) if kaki > .5 else (-3.4, q * kaki, 0), .22, c, .18); bola(.24, (-2.95, q * kaki * 1.15, .95) if kaki > .5 else (-3.6, q * kaki, .02), mat('sepatu terjun', '#f2f2ee', .5), (1.3, .8, .8))
    return g.isi
def f11din_penerjun():
    """Penerjun menelungkup dengan tangan dan kaki terbuka, 8 x 4 satuan, untuk alat terjun."""
    induk(_penerjun(1.05, 1.5), (.35, 0, -.2), (0, 0, 0), 1.0); return _selesai(8, 30)
def f11din_penerjun_rapat():
    """Penerjun yang merapatkan badan dan menukik, 4,4 x 8 satuan."""
    induk(_penerjun(.22, .5), (-.3, 0, -.6), (0, rad(78), 0), 1.0); return _selesai(8, 4)
def f11din_parasut():
    """Penerjun di bawah parasut yang terbuka, 15 x 17 satuan."""
    n = 9; [lembar(lambda u, v, i=i: ((-7.2 + 14.4 * (i + u) / n), -1.9 + 3.8 * v, 6.0 + 2.6 * (1 - ((-7.2 + 14.4 * (i + u) / n) / 7.4) ** 2) + .22 * sin(pi * u) + .5 * sin(pi * v)), 10, 12, mat(f'kain parasut {i % 2}', ('#2f62d9', '#f0b429')[i % 2], .6, lapis=.2), tebal=.08) for i in range(n)]
    t = mat('tali parasut', '#f2f4f8', .6); [antara((-6.9 + 13.8 * i / 6, y, 6.0 + 2.6 * (1 - ((-6.9 + 13.8 * i / 6) / 7.4) ** 2)), (-.45 if i < 3 else .45, -.1, -3.0), .035, t) for i in range(7) for y in (-1.6, 1.6)]
    with Kumpul() as g: orang(dict(leher=(0, 2.0), siku=((.35, 2.4), (-.35, 2.4)), tangan=((.4, 3.3), (-.4, 3.3)), lutut=((.35, -1.0), (.15, -1.05)), kaki=((.1, -2.05), (-.2, -2.1))), baju='#d9534a', celana='#2f3f63', helm='#f0b429')
    induk(g.isi, (0, 0, -5.7), (0, 0, -.7), .95); return _selesai(18, 6, (0, 0, .75))
def f11din_tiga_saat():
    """Tiga penerjun untuk tiga-saat.svg, 360 x 212; pusatnya di (62, 100), (180, 100), dan (298, 100)."""
    for x in (62, 180, 298): a, z = _di(x, 100, 212); induk(_penerjun(1.05, 1.5), (a + .35, 0, z - .2), (0, 0, 0), 1.0)
    return _selesai(36, 24)
