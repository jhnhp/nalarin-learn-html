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
