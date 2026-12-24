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
