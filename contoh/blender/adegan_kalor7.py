"""Gambar pembuka dan cerita IPA 3 Kelas 7 (Suhu, Kalor, dan Pemuaian). Awalan sk7s_. Benda untuk alatnya ada di adegan_kalor7_alat.py."""
from math import hypot, atan2, sqrt, exp
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import kapsul, profil, cakram
from adegan_sampul8 import _padang, _angka
from adegan_gelombang8 import _terang, _cerah
from adegan_campuran8 import _acak, _uap, _butiran, _gundukan, _keramik, _lengkung
from adegan_tekanan8 import _awan, _siang8, _paving
from adegan_kesebangunan import lempeng
from adegan_f11_termodinamika import _halus as _mulus7
from adegan_aljabar7 import _ruang, _bak_air, _ban_renang, _payung, _kursi_malas
from adegan_ipa10_ukur import baja
from adegan_cerna8 import _boneka as _tokoh_tua, _lokal, _putar_ke, _dunia, _jendela, _pilar, _pena, _kertas_coret, _ruang_tua
from adegan_ilmiah7 import _papan_meja, _tembok
from adegan_zat7 import _es7, _papan_nama, _ubin
from adegan_f11_kinematika import _kereta_panjang
from adegan_tekanan8 import _warga, _rumah_tua, _ganda, _simpan
from fauna import hewan
from kit_sma import kaca_jernih, cairan, nyala_bahan, kepulan

V = Vector
MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA = '#d9493a', '#f2b632', '#2f62d9', '#2f9d5c', '#ee8a24', '#7a4fc4', '#17223c'

# ---------- benda bersama ----------
def _kerangka(atas, muka):
    """Putaran untuk induk() supaya sumbu z benda searah `atas` dan sisi depannya (-y) menghadap `muka`."""
    u = V(atas).normalized(); f = V(muka); f = (f - u * f.dot(u)).normalized(); y = -f; x = y.cross(u); return Matrix((x, y, u)).transposed().to_euler()
def _rebahkan(fn, pos, atas, muka, s=1):
    with Kumpul() as g: fn()
    return induk(g.isi, pos, _kerangka(atas, muka), s)
def _telanjang_kaki(isi, kulit):
    """Mengganti sol putih sepatu tokoh dengan warna kulit, jadi kakinya tampak tanpa alas."""
    k = mat('telapak ' + kulit, kulit, .6, sss=.1)
    for o in isi:
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('sol'): o.data.materials[0] = k
def _termo_badan(pos, putar=0, s=1, layar_=None):
    """Termometer demam digital yang rebah, ujung logamnya ke x positif; panjangnya 2,5."""
    with Kumpul() as g:
        b = mat('badan termometer demam', '#f7f8fb', .3, lapis=.6); kubus((1.55, .46, .22), (-.45, 0, .12), b, .10, seg=6); antara((.30, 0, .12), (.98, 0, .12), .11, b, .075); antara((.96, 0, .12), (1.28, 0, .12), .068, baja('ujung termometer demam', '#c9ced8', .2), .055); bola(.056, (1.28, 0, .12), baja('ujung termometer demam', '#c9ced8', .2), seg=20)
        kubus((.72, .28, .03), (-.33, 0, .232), mat('bingkai layar demam', '#2c3a52', .35, lapis=.5), .012); kubus((.62, .21, .03), (-.33, 0, .240), mat('layar demam', '#b9d2ac', .3, pijar=.2), .01); silinder(.10, .04, (-.98, 0, .22), mat('tombol demam', '#2f7fd6', .4, lapis=.5), .015)
        if layar_: _angka(layar_, .20, (-.33, 0, .258), '#17241a', (0, 0, 0))
    return induk(g.isi, pos, (0, 0, putar), s)

# ---------- 1. dahi yang diraba ----------
def sk7s_dahi():
    """Seorang ibu meraba dahi anaknya yang berbaring di tempat tidur. Di meja depan ada termometer demam digital yang belum dinyalakan."""
    k = kayu('ranjang demam', '#c08a55', '#8a5a30', .7, 'X', .5, .3); kt = kayu('ranjang demam tegak', '#c08a55', '#8a5a30', .7, 'Z', .5, .3)
    kubus((.30, 3.3, 3.0), (-4.05, 1.0, 1.0), kt, .14); kubus((.24, 3.3, 1.5), (4.1, 1.0, .4), kt, .10); kubus((8.0, 3.1, .5), (0, 1.0, .05), k, .06); kubus((7.8, 3.0, .7), (0, 1.0, .62), mat('kasur demam', '#f7f3ea', .9, benjol=.12, frek=4), .22)
    bn = mat('bantal demam', '#fffdf6', .9, benjol=.2, frek=3); kubus((1.7, 2.3, .62), (-2.72, .95, 1.62), bn, .30, (0, .52, 0), 6)
    # anak bersandar di bantal
    P, atas, muka, s = V((-.95, .62, 1.28)), V((-.80, .02, .58)), V((.40, -.72, .60)), .80
    def anak(): _tokoh_tua((0, 0, 0), 0, 1, baju='#f2c14b', kulit='#d2946a', rambut='#2a1d18', gaya='pendek', raut='meringis', mata='pejam', lengan='panjang', kepala=(-.10, -.10, .10), tangan=(((-.42, -.52, .10), (.55, -.35, -.75), (0, 1, 0), .25), ((.42, -.52, .10), (-.55, -.35, -.75), (0, 1, 0), .25)), celana='#6f93b8', kaki=((-.21, -.15, -2.0), (.21, -.15, -2.0)))
    _rebahkan(anak, tuple(P), atas, muka, s); R = _kerangka(atas, muka).to_matrix(); kep = P + R @ (V((0, -.05, 2.47)) * s); dahi = kep + R @ (V((.04, -.50, .34)) * s)
    Rk = R @ Euler((-.10, .10, -.10)).to_matrix(); [bola(.085, tuple(kep + Rk @ (V((q * .335, -.445, -.13)) * s)), mat('pipi merah', '#e58a6c', .8), (1.15, .30, .85), 24, tuple((Rk @ Euler((0, 0, q * .62)).to_matrix()).to_euler())) for q in (-1, 1)]
    # selimut
    sl = mat('selimut demam', '#5f9fc4', .92, benjol=.35, frek=28, jarak=.012, ragam=.15, gelap='#4c86aa'); tinggi = lambda x, v: 1.02 + (.62 * exp(-((v - .06) * 1.5) ** 2)) * (.62 + .38 * exp(-((x + .55) * .9) ** 2)) + .03 * sin(3.1 * x + 4 * v)
    lembar(lambda i, j: (-1.00 + 4.75 * i, 1.0 + 1.72 * (2 * j - 1), tinggi(-1.0 + 4.75 * i, 2 * j - 1) - 5.2 * max(0, abs(2 * j - 1) - .82) ** 1.15), 80, 70, sl, tebal=.05); lembar(lambda i, j: (-1.24 + .52 * i, 1.0 + 1.73 * (2 * j - 1), tinggi(-1.0, 2 * j - 1) + .05 * sin(pi * i) + .02 - 5.2 * max(0, abs(2 * j - 1) - .82) ** 1.15), 12, 60, mat('lipatan selimut demam', '#fbf7ec', .9), tebal=.06)
    # ibu duduk di sisi seberang, punggung tangannya di dahi anak
    B, tB, sB = (-.55, 2.35, 1.42), -.30, 1.0; T = V(_lokal(tuple(dahi + V((.03, -.02, .10))), B, tB, sB)); jari = _putar_ke((-.93, -.32, -.10), tB); hadap = _putar_ke((-.05, .25, .97), tB)
    _tokoh_tua(B, tB, sB, leher=(-.18, -.42, 1.68), baju='#3f8f86', lengan='panjang', celana='#37506f', kulit='#cf9468', gaya='jilbab', kerudung='#f3e3c8', raut='tenang', kepala=(-.20, .34, .08), tangan=((tuple(T), jari, hadap, .10), ((.62, -.55, .10), (.1, -1, -.1), (0, 0, -1), .2)), kaki=((-.21, -.9, -1.1), (.21, -.9, -1.1)))
    # meja depan: termometer, gelas air, jeruk
    mj = kayu('meja demam', '#d9a566', '#a8743f', .7, 'X', .45, .3); kubus((3.9, 1.7, .16), (2.75, -2.25, .98), mj, .06); [antara((2.75 + a, -2.25 + b, -.9), (2.75 + a, -2.25 + b, .95), .10, mj) for a in (-1.7, 1.7) for b in (-.6, .6)]
    _termo_badan((2.15, -2.45, 1.06), .22, .86); g = kaca_jernih('gelas demam', '#9fc6d4', .9, .04, 2.0); wadah(.36, .98, .035, g, (3.75, -2.15, 1.06), bibir=.03); silinder(.325, .66, (3.75, -2.15, 1.10), cairan('air demam', '#7cc4ea', .55), .02)
    # kamar
    kubus((40, 30, .3), (0, 0, -1.05), kayu('lantai demam', '#c99a64', '#94683c', .4, 'X', .5, .2), 0); kubus((40, .3, 22), (0, 4.6, 8), mat('dinding demam', '#bcd6c0', .95), 0); _jendela(2.6, 4.45, 4.35, 2.7, 2.6, tirai='#f0b45c')
    kubus((1.7, .08, 1.3), (-3.75, 4.40, 4.25), mat('bingkai gambar demam', '#f7f2e6', .6), .03); kubus((1.45, .06, 1.05), (-3.75, 4.36, 4.25), mat('isi gambar demam', '#8ec7ea', .8), .01); bola(.24, (-3.40, 4.33, 4.45), mat('matahari gambar', '#f5b52e', .7), (1, .1, 1), 24); lempeng([(-.72, 0), (.72, 0), (.72, .30), (.25, .46), (-.2, .28), (-.72, .42)], .04, mat('bukit gambar', '#5fa65a', .8), (-3.75, 4.33, 3.73), (pi / 2, 0, 0))
    langit([(-1, '#b7a990'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-5, -6, 8), 900, 3.2, '#ffe9c8', (-1, 1, 1.6)); lampu((6, -7, 6), 420, 4, '#e6eeff', (0, 1, 1.5)); kamera((.25, -10.6, 4.55), (.25, .6, 1.95), 39); return dict(terang=.08)

# ---------- 2. termometer Celsius yang terbalik ----------
def _papan_termometer(x, y, z, isi, skala, t=4.6, l=1.7, w='#e6c48c'):
    """Papan termometer kayu berdiri; skala = daftar (tinggi 0..1, tulisan). isi: tinggi raksa 0..1."""
    k = kayu('papan termometer', w, campur(w, '#6b4123', .45), .8, 'Z', .55, .15); g = kayu('bingkai termometer', '#8a5a34', '#543218', 1, 'Z', .45, .3); z0, z1 = .95, t - .45; H = lambda q: z0 + (z1 - z0) * q
    with Kumpul() as q:
        kubus((l, .16, t), (0, 0, t / 2 + .2), k, .05); [kubus((.12, .24, t + .1), (s * (l / 2 + .02), 0, t / 2 + .2), g, .03) for s in (-1, 1)]; [kubus((l + .3, .26, .14), (0, 0, b), g, .04) for b in (.18, t + .24)]; kubus((l + 1.0, 1.1, .2), (0, 0, .08), g, .06)
        r = raksa(); kc = kaca_jernih('kaca termometer', '#a9c9d6', .8, .04, 2.2); xt = -.12; tanpa_bayang(antara((xt, -.14, .62), (xt, -.14, z1 + .25), .085, kc)); bola(.19, (xt, -.15, .62), r, seg=36); antara((xt, -.15, .62), (xt, -.15, H(isi)), .045, r)
        ti = mat('tinta skala', '#3a2414', .8)
        for h, s in skala: kubus((.34, .02, .035), (xt + .33, -.09, H(h)), ti, 0); _angka(s, .30, (xt + .74 if len(s) < 3 else xt + .72, -.092, H(h)), '#3a2414')
        n = 20
        for i in range(n + 1): kubus((.16 if i % 2 else .24, .02, .018), (xt - .24, -.09, H(i / n)), ti, 0)
    return induk(q.isi, (x, y, z))
def sk7s_celsius():
    """Anders Celsius menunjuk termometer buatannya. Angka 100 ada di bawah dan angka 0 ada di atas. Di meja ada semangkuk salju dan ceret air mendidih."""
    _papan_termometer(0, .25, 0, .20, [(0, '100'), (.2, '80'), (.4, '60'), (.6, '40'), (.8, '20'), (1, '0')])
    # Celsius
    B, tB, sB = (3.05, 1.75, .12), -.42, 1.10; T = V(_lokal((1.30, .30, 4.05), B, tB, sB))
    _tokoh_tua(B, tB, sB, baju='#7a3f36', lengan='panjang', celana='#3a2c2a', kulit='#e6b893', rambut='#d9d3c6', gaya='gondrong', kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', raut='tenang', kepala=(-.35, .05, .05), tangan=((tuple(T), _putar_ke((-.95, -.25, .20), tB), _putar_ke((0, -.2, -1), tB), (.0, .85, .95, .95)), ((.40, -.52, .30), (-.6, -.7, .1), (0, 0, 1), .3)), kutub=((-.6, .5, -.8), (.8, .4, -.4)), jas='#5a2f2a')
    # mangkuk salju dan ceret
    _keramik_ = _keramik('#e9eef0'); bubut([(0, 0), (.62, 0), (1.0, .42), (1.12, .86), (1.02, .86), (.90, .46), (.55, .12), (0, .12)], _keramik_, (-2.55, -1.35, 0)); _gundukan(-2.55, -1.35, .45, 1.0, .85, mat('salju celsius', '#ffffff', .9, sss=.3, benjol=.8, frek=14, jarak=.05, pijar=.08), .10, 5)
    c = baja('ceret celsius', '#c98a52', .28)
    with Kumpul() as q: bubut([(0, 0), (.78, 0), (.92, .10), (.95, .55), (.72, 1.05), (.40, 1.25), (.40, 1.36), (0, 1.36)], c); bola(.10, (0, 0, 1.44), c); pipa([(.80, -.10, .45), (1.20, -.15, .80), (1.43, -.17, 1.22)], .13, c, ujung=lambda t: 1.1 - .45 * t); pipa([(-.65, 0, 1.05), (-.50, 0, 1.85), (.50, 0, 1.85), (.65, 0, 1.05)], .06, kayu('gagang ceret', '#6b4123', '#3f2614', 1))
    induk(q.isi, (-3.95, .0, 0)); _uap(-2.35, -.30, 1.20, 1.5, 2.4, .75, 3)
    _kertas_coret((2.05, -1.35, .01), (1.5, 1.05), -.14, 5); _kertas_coret((1.0, -1.65, .005), (1.35, .95), .18, 8); _pena((2.85, -1.55, .06), -.5)
    kubus((40, 6.9, .4), (0, -2.45, -.2), kayu('meja celsius', '#a37248', '#6c472d', .5, 'X', .45, .25), .05); kubus((60, 12, .2), (0, 6, -2.4), kayu('lantai celsius', '#7a5634', '#4d331d', .5, 'X', .5, .2), 0); _ruang_tua('#8a9fae', '#7a4c2a', 4.4, -3.5); langit([(-1, '#5a4c3a'), (0, '#d6c29e'), (1, '#f4ead4')], .62); lampu((-6, -5, 7), 900, 2.6, '#fff0d2', (0, 0, 2)); lampu((5, -7, 6), 420, 4, '#ffe9cc', (.6, 0, 2)); kamera((-.05, -11.6, 3.7), (-.05, 0, 2.42), 40); return dict(terang=.2)

# ---------- 3. tepi kolam siang hari ----------
def sk7s_kolam():
    """Siang di kolam renang. Seorang anak berjingkat kepanasan di lantai tepi kolam, temannya berendam dengan nyaman di air."""
    pv = _paving('lantai kolam7', '#e9d3ad', '#dcc296', '#b59c72', .52); kubus((60, 6.0, .4), (0, -4.52, -.20), pv, 0); kubus((28, 14.94, .4), (-16.3, 5.95, -.2), pv, 0); kubus((80, 9, .4), (0, 17.92, -.2), pv, 0)
    bb = mat('bibir kolam7', '#fbf6ea', .45, lapis=.3); kubus((40, .62, .26), (17.8, -1.2, -.02), bb, .10); kubus((.62, 15.0, .26), (-2.1, 6.1, -.035), bb, .10); kubus((40, .62, .26), (17.8, 13.4, -.02), bb, .10)
    u = mat('ubin dalam kolam7', '#3a9fe0', .3, lapis=.5); u2 = mat('ubin dalam kolam7 b', '#58b4ec', .3, lapis=.5); kubus((40, 15, .1), (17.8, 6.2, -3.2), u, 0); [kubus((.96, .12, .46), (-1.3 + i, 13.05, -.42 - .5 * j), (u, u2)[(i + j) % 2], .02) for i in range(34) for j in range(4)]; [kubus((.12, .96, .46), (-1.78, -.4 + i, -.42 - .5 * j), (u, u2)[(i + j) % 2], .02) for i in range(14) for j in range(4)]
    _bak_air(-1.8, 24, -.9, 13.0, -.34, mat('air kolam7', '#36a7e6', .05, lapis=1, alfa=.72, benjol=.18, frek=1.6, jarak=.12), b=3, amp=.09)
    kl = '#c98d62'
    # anak yang kepanasan: satu kaki terangkat, tangan terbuka
    B, tB, sB = (-3.75, -2.75, 2.06), .20, .90
    with Kumpul() as g: _tokoh_tua(B, tB, sB, leher=(.06, .10, 1.74), baju='#f2b632', celana='#d9493a', pendek=True, kulit=kl, sepatu=kl, kaus=kl, raut='terbuka', kepala=(.12, .18, -.08), tangan=(((-1.25, -.35, 1.72), (-.55, -.10, 1), (.3, -.9, 0), .05), ((1.25, -.35, 1.80), (.55, -.10, 1), (-.3, -.9, 0), .05)), kaki=((-.20, .05, -2.02), (.34, -.55, -1.32)), kutub=((-.8, .35, -.7), (.8, .35, -.7)))
    _telanjang_kaki(g.isi, kl)
    # temannya di air
    B2, tB2 = (3.0, 1.35, -.55), -.12
    _tokoh_tua(B2, tB2, 1.0, baju='#2f8f8a', celana='#24304f', pendek=True, kulit='#d9a071', rambut='#1f1713', gaya='kuncir', raut='senyum', kepala=(-.20, .02, .08), tangan=(((-1.05, -.55, .72), (-.85, -.45, .05), (0, 0, -1), .05), ((1.02, -.40, 1.62), (.40, -.10, 1), (-.2, -1, 0), .05)), kutub=((-.6, .5, .3), (.8, .4, -.6)))
    for r in (1.0, 1.5): pipa([(3.0 + r * cos(2 * pi * i / 40), 1.35 + r * .75 * sin(2 * pi * i / 40), -.24) for i in range(40)], .035, mat('riak kolam7', '#d8f1ff', .1, lapis=1, alfa=.7), siklik=True)
    _ban_renang(7.0, 4.4, -.16, .95, '#e2574c', '#fffaf0', (.05, .04, .3)); _ban_renang(1.0, 8.4, -.18, .8, '#f3c02e', '#fffaf0', (-.05, .05, .8))
    # sandal ditinggal di bawah payung, pohon, pagar semak
    _payung(-7.6, 1.6, 0, 2.3, '#2f8f8a', 4.2); _kursi_malas(-8.6, 1.0, '#e2725b', .12); _payung(8.5, 17.0, 0, 2.6, '#e2574c', 4.0); _kursi_malas(7.2, 16.6, '#2f8f8a', .1); _kursi_malas(10.0, 16.6, '#2f8f8a', -.1); _payung(-.6, 17.4, 0, 2.6, '#f0b63c', 4.0); _kursi_malas(-1.9, 17.0, '#4f7fd0', .1); _kursi_malas(.9, 17.0, '#4f7fd0', -.1)
    a = _acak(4)
    for i in range(24): bola(1.35 + .25 * a.random(), (-28 + 2.6 * i, 23.5 + a.random(), .9), mat('semak7%d' % (i % 2), ('#5f9a4a', '#74ad55')[i % 2], .9, benjol=1, frek=4, jarak=.2, ragam=.5, gelap='#3f7436'), (1.5, .9, 1), 32, goyang=.18)
    for x, y, s in ((-17, 30, 2.6), (-7, 33, 2.9), (4, 31, 2.5), (14, 33, 3.0), (24, 31, 2.7)): pohon(x, y, 0, s)
    kubus((160, 60, .2), (0, 52, -.4), mat('rumput kolam7', '#86b85e', .95), 0); _awan(-20, 90, 24, 3.2, 2); _awan(16, 95, 28, 3.6, 5)
    langit([(-1, '#c9b896'), (0, '#eef7ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .8, ([(-1, '#a9c0a0'), (0, '#d8eefc'), (.12, '#93cbfa'), (.5, '#4f9be8'), (1, '#2f7fd6')], 1.1)); matahari((.42, .40, -.85), 3.9, '#ffefcf', 1.2); kamera((-.2, -13.2, 4.0), (-.2, 0, 2.05), 35); return dict(terang=.02)

# ---------- 4. dua kotak pendingin ----------
def _botol_minuman(x, y, z, w, rot=(0, 0, 0), tutup='#f4f4f0', s=1):
    """Botol minuman kecil berwarna, tinggi 2,5."""
    P = [(0, 0), (.36, 0), (.42, .06), (.42, 1.35), (.36, 1.55), (.18, 1.95), (.16, 2.2), (0, 2.2)]
    with Kumpul() as g: bubut(P, mat('botol minuman' + w, w, .12, lapis=1, alfa=.92), seg=56, sudut=50); silinder(.20, .28, (0, 0, 2.16), mat('tutup minuman' + tutup, tutup, .4, lapis=.4), .05); bubut([(.425, .42), (.435, .42), (.435, 1.10), (.425, 1.10), (.425, .42)], mat('label minuman', '#fffaf0', .5), seg=56); bubut([(.437, .58), (.442, .58), (.442, .94), (.437, .94), (.437, .58)], mat('pita minuman' + w, campur(w, '#17223c', .25), .5), seg=56)
    return induk(g.isi, (x, y, z), rot, s)
def _kotak_dingin(x, y, z, w, angka, putar=0, tutup=True):
    """Kotak pendingin terbuka 4,6 x 3,0 x 2,5. Rongganya x = -2,0 sampai 2,0 dan z = 0,3 sampai 2,5. Layar suhu di sisi depan."""
    L, D, H = 4.6, 3.0, 2.5
    with Kumpul() as g:
        m, p = mat('kotak' + w, w, .4, lapis=.5), mat('dalam kotak', '#fbfcfd', .4, lapis=.5); t = .3
        for u, q in (((L, t, H), (0, -D / 2 + t / 2, H / 2)), ((L, t, H), (0, D / 2 - t / 2, H / 2)), ((t, D, H), (-L / 2 + t / 2, 0, H / 2)), ((t, D, H), (L / 2 - t / 2, 0, H / 2))): kubus(u, q, m, .10, seg=5)
        kubus((L - .1, D - .1, .3), (0, 0, .15), m, .05); [kubus(u, q, p, .05, seg=4) for u, q in (((L + .08, t + .08, .16), (0, -D / 2 + t / 2, H + .02)), ((L + .08, t + .08, .16), (0, D / 2 - t / 2, H + .02)), ((t + .10, D + .10, .16), (-L / 2 + t / 2, 0, H + .028)), ((t + .10, D + .10, .16), (L / 2 - t / 2, 0, H + .028)))]
        [kubus(u, q, p, 0) for u, q in (((L - .6, .03, H - .3), (0, -D / 2 + .32, H / 2 + .1)), ((L - .6, .03, H - .3), (0, D / 2 - .32, H / 2 + .1)), ((.03, D - .6, H - .3), (-L / 2 + .32, 0, H / 2 + .1)), ((.03, D - .6, H - .3), (L / 2 - .32, 0, H / 2 + .1)))]
        # gagang dan layar suhu
        pipa([(-L / 2 - .02, -.55, 1.75), (-L / 2 - .42, -.5, 1.8), (-L / 2 - .42, .5, 1.8), (-L / 2 - .02, .55, 1.75)], .09, p); pipa([(L / 2 + .02, -.55, 1.75), (L / 2 + .42, -.5, 1.8), (L / 2 + .42, .5, 1.8), (L / 2 + .02, .55, 1.75)], .09, p)
        kubus((1.95, .14, .92), (0, -D / 2 - .05, 1.22), mat('badan layar kotak', '#f4f6f9', .35, lapis=.6), .10, seg=5); kubus((1.62, .05, .62), (0, -D / 2 - .12, 1.22), mat('bingkai layar kotak', '#2a303c', .4, lapis=.5), .04); kubus((1.50, .05, .52), (0, -D / 2 - .135, 1.22), mat('layar kotak', '#bfe0b4', .3, pijar=.35), .02); _angka(angka, .42, (0, -D / 2 - .172, 1.22), '#17241a')
        if tutup: kubus((L + .1, .42, D + .1), (0, D / 2 + .30, H + 1.42), m, .14, (-.16, 0, 0), 5); kubus((L - .5, .10, D - .5), (0, D / 2 + .08, H + 1.38), p, .06, (-.16, 0, 0))
    return induk(g.isi, (x, y, z), (0, 0, putar))
def sk7s_kotak():
    """Dua kotak pendingin terbuka berisi botol minuman. Kotak merah diisi es, kotak biru diisi air. Layar suhu keduanya menunjuk 0 derajat Celsius."""
    a = _acak(7)
    _kotak_dingin(-2.95, 0, 0, '#d9493a', '0 °C', .05); _kotak_dingin(2.95, 0, 0, '#2f6fc9', '0 °C', -.05)
    T = []
    for i in range(9000):
        x, y = a.uniform(-1.72, 1.72), a.uniform(-.95, .95); z = a.uniform(1.85, 2.78) - .16 * hypot(x, y)
        if all((x - p) ** 2 + (y - q) ** 2 + (z - r) ** 2 > .50 ** 2 for p, q, r in T): T.append((x, y, z))
        if len(T) == 52: break
    [_es7(-2.95 + x, y, z, .48, i + 3) for i, (x, y, z) in enumerate(T)]; kubus((3.9, 2.3, 1.5), (-2.95, 0, 1.05), mat('isi es kotak', '#d9eef8', .3, lapis=.6, pijar=.08), .05)
    _bak_air(1.02, 4.88, -1.14, 1.14, 2.20, mat('air kotak dingin', '#7ccaf3', .04, lapis=1, alfa=.80, benjol=.10, frek=3, jarak=.04), b=3, amp=.03); kubus((3.9, 2.3, .1), (2.95, 0, .4), mat('dasar kotak dingin', '#d5ecf8', .5), 0)
    W = (JINGGA, HIJAU, '#c93a5e')
    for i, w in enumerate(W): _botol_minuman(-4.15 + 1.2 * i, .22 - .2 * (i % 2), 1.10, w, (.14, .10 * (i - 1), 0), s=.98); _botol_minuman(1.75 + 1.2 * i, .22 - .2 * (i % 2), 1.10, w, (.14, .10 * (i - 1), 0), s=.98)
    _papan_nama('es', -2.95, -2.35, 0, u=.44, l=1.5); _papan_nama('air', 2.95, -2.35, 0, u=.44, l=1.5)
    # meja kayu di taman
    kubus((24, 6.6, .4), (0, .2, -.2), kayu('meja kotak', '#d9a263', '#a8723c', .5, 'X', .5, .25), .08); kubus((200, 160, .2), (0, 86, -4.2), mat('rumput kotak', '#8dbf5f', .95, ragam=.35, gelap='#6fa04a', frek=1), 0)
    for x, y, s in ((-15, 19, 2.6), (-5.5, 23, 2.9), (5, 21, 2.6), (15.5, 19, 2.8), (-25, 27, 3), (26, 27, 3)): pohon(x, y, -4.1, s)
    _awan(-18, 70, 17, 2.6, 2); _awan(12, 74, 20, 3.0, 5); _cerah((.45, .55, -.72), 3.1); lampu((-5, -9, 8), 420, 5, '#fff0d8', (0, 0, 1)); kamera((0, -14.2, 8.2), (0, .2, 1.72), 36.5); return dict(terang=.02)

# ---------- 5. ember, gayung, dan ceret ----------
def _gayung(x, y, z, w='#f07ba6', rot=(0, 0, 0), s=1, isi=None):
    """Gayung plastik: mangkuk bundar berjari-jari 0,72 dan setinggi 0,85, gagangnya ke x positif."""
    with Kumpul() as g:
        m = mat('gayung' + w, w, .35, lapis=.5, sss=.1); bubut([(0, 0), (.55, 0), (.62, .05), (.72, .85), (.77, .87), (.77, .92), (.69, .92), (.58, .10), (0, .08)], m, seg=80, sudut=50)
        lembar(lambda i, j: (.70 + 1.75 * i, (j - .5) * (.40 - .10 * sin(pi * i)), .86 + .10 * i - .09 * (2 * abs(j - .5)) ** 2 * (1 - .3 * i)), 24, 12, m, tebal=.07); silinder(.21, .07, (2.42, 0, .93), m, .02)
        if isi: silinder(.655, .05, (0, 0, .68), isi, .01)
    return induk(g.isi, (x, y, z), rot, s)
def _ceret7(x, y, z=0, putar=0, s=1, uap=True):
    """Ceret aluminium dengan gagang hitam di atas; coraknya ke x positif."""
    with Kumpul() as g:
        a, h = baja('aluminium ceret', '#d5dae2', .24), mat('gagang ceret7', '#2b2f38', .5, lapis=.3); bubut([(0, 0), (1.05, 0), (1.18, .10), (1.20, .34), (1.05, 1.02), (.78, 1.42), (.56, 1.55), (.56, 1.62), (0, 1.62)], a, seg=96); bubut([(0, 0), (.58, 0), (.58, .06), (.40, .16), (0, .20)], a, (0, 0, 1.60), seg=72); bola(.13, (0, 0, 1.92), h, (1, 1, .85), 28)
        pipa([(1.0, 0, .55), (1.45, 0, .85), (1.72, 0, 1.42), (1.98, 0, 1.60)], .19, a, ujung=lambda t: 1.25 - .60 * t); pipa([(-.72, 0, 1.40), (-.80, 0, 2.25), (0, 0, 2.62), (.80, 0, 2.25), (.72, 0, 1.40)], .055, a); kapsul((-.42, 0, 2.55), (.42, 0, 2.55), .13, h)
    induk(g.isi, (x, y, z), (0, 0, putar), s)
    if uap: _uap(x + 2.35 * s * cos(putar), y + 2.35 * s * sin(putar) - .1, z + 1.55 * s, 2.0 * s, 3.0 * s, .85, 4)
def sk7s_mandi():
    """Kamar mandi: ember biru di bawah keran berisi air, gayung merah muda di kursi kecil, dan ceret berisi air mendidih yang beruap."""
    # ember
    X, Y = .55, .25; m = mat('ember mandi', '#2f6fd9', .32, lapis=.6, sss=.05); bubut([(0, 0), (1.45, 0), (1.55, .08), (2.02, 2.75), (2.16, 2.78), (2.16, 2.92), (1.96, 2.92), (1.50, .16), (0, .12)], m, (X, Y, 0), seg=120, sudut=50); [bubut([(r + .005, z), (r + .05, z), (r + .05, z + .08), (r + .015, z + .08), (r + .005, z)], m, (X, Y, 0), seg=96) for r, z in ((1.905, 2.10), (1.94, 2.30))]
    lembar(lambda i, j: (X + 1.90 * j * cos(2 * pi * i), Y + 1.90 * j * sin(2 * pi * i), 2.42 + .035 * sin(9 * j - 1) * (1 - .6 * j)), 90, 30, mat('air ember mandi', '#58b4ea', .04, lapis=1, alfa=.80, benjol=.10, frek=3, jarak=.03))
    b = baja('gagang ember', '#c8ced8', .25); pipa([(X - 2.12, Y, 2.72), (X - 2.35, Y - .9, 2.2), (X - 1.6, Y - 2.05, 1.65), (X, Y - 2.42, 1.45), (X + 1.6, Y - 2.05, 1.65), (X + 2.35, Y - .9, 2.2), (X + 2.12, Y, 2.72)], .055, b); kapsul((X - .45, Y - 2.42, 1.44), (X + .45, Y - 2.42, 1.44), .13, mat('genggam ember', '#f4f4f0', .4, lapis=.4))
    # keran dan kucurannya
    kr = baja('keran mandi', '#d3d8e0', .16); antara((X, 3.4, 4.55), (X, 1.35, 4.55), .17, kr); bubut([(0, 0), (.34, 0), (.34, .10), (.18, .16), (0, .16)], kr, (X, 3.38, 4.55), rot=(pi / 2, 0, 0), seg=48); pipa([(X, 1.45, 4.55), (X, .75, 4.55), (X, .40, 4.40), (X, .32, 4.05)], .17, kr); silinder(.13, .42, (X, 1.55, 4.66), kr, .04); kapsul((X - .42, 1.55, 5.12), (X + .42, 1.55, 5.12), .10, mat('gagang keran', '#d9493a', .35, lapis=.6))
    lembar(lambda i, j: (X + (.105 + .02 * sin(8 * j)) * cos(2 * pi * i), .32 + (.105 + .02 * sin(8 * j)) * sin(2 * pi * i), 4.05 - 1.62 * j), 24, 30, mat('kucuran mandi', '#bfe6fa', .04, lapis=1, alfa=.75))
    # kursi kecil dan gayung di kiri, ceret di kanan
    kj = kayu('kursi mandi', '#d9a566', '#a8743f', .8, 'X', .45, .3); kubus((3.3, 2.1, .20), (-4.05, .15, 1.15), kj, .06); [antara((-4.05 + a, .15 + c, 0), (-4.05 + a * .86, .15 + c * .86, 1.10), .12, kj) for a in (-1.4, 1.4) for c in (-.8, .8)]; _gayung(-4.75, -.05, 1.26, rot=(0, 0, .12), s=1.08)
    kubus((2.9, 2.6, .18), (5.05, -.10, .09), kayu('talenan mandi', '#c98f50', '#96622f', .8, 'X', .5, .25), .05); _ceret7(5.05, -.10, .19, pi - .22, 1.02)
    # handuk, dinding ubin, lantai
    hd = mat('handuk mandi', '#f2b632', .95, benjol=.7, frek=26, jarak=.02); antara((-6.9, 3.15, 5.85), (-2.6, 3.15, 5.85), .07, kr); lembar(lambda i, j: (-6.3 + 2.6 * i, 3.02 - .02 * j + .05 * sin(9 * i + 2 * j), 5.95 - 2.9 * j), 40, 24, hd, tebal=.09); [kubus((2.62, .02, .11), (-5.0, 2.94, z), mat('garis handuk mandi', '#fffaf0', .9), .005) for z in (3.42, 3.66)]
    _ubin(3.4, '#6fb3bd', '#3f8d9c', .55, 26, 8); lt = [mat('ubin lantai mandi%d' % i, w, .3, lapis=.5) for i, w in enumerate(('#e9e4d8', '#c9d8da'))]; kubus((40, 14, .2), (0, -3.4, -.16), mat('nat lantai mandi', '#b9c4c4', .9), 0); [kubus((1.52, 1.52, .1), (-15.6 + 1.6 * i, -7.4 + 1.6 * j, -.05), lt[(i + j) % 2], .03) for i in range(21) for j in range(7)]
    langit([(-1, '#b8c4c8'), (0, '#fff4e4'), (1, '#e9f2ff')], .6); lampu((-6, -8, 9), 1100, 4, '#fff1da', (0, 0, 1.5)); lampu((8, -7, 6), 420, 5, '#e2ecff', (0, 0, 1.5)); kamera((.35, -13.4, 8.6), (.35, .2, 2.15), 37.5); return dict(terang=.05)

# ---------- 6. rel yang melengkung karena panas ----------
def _rel_melengkung(P, y0, y1, l=1.44):
    """Rel lurus yang di sebagian tempat terdorong ke samping. P(y) = pergeseran ke x. Bantalannya beton."""
    n = 320; Y = [y0 + (y1 - y0) * i / n for i in range(n + 1)]; b, k = baja('baja rel7', '#aeb6c4', .22), mat('bantalan beton', '#d8d3c8', .9, benjol=.3, frek=9)
    lembar(lambda u, v: (P(y0 + (y1 - y0) * u) * .55 + (v - .5) * 6.4, y0 + (y1 - y0) * u, .10 - .55 * max(0, abs(2 * v - 1) - .62)), n, 14, mat('kerikil rel7', '#a8a196', .95, benjol=1, frek=13, jarak=.10, ragam=.45, gelap='#86807a', frek2=7))
    for s in (-1, 1): pipa([(P(y) + s * l / 2, y, .46) for y in Y], .085, b, jenis='POLY'); pipa([(P(y) + s * l / 2, y, .36) for y in Y], .055, mat('badan rel7', '#8b5a3e', .7), jenis='POLY')
    m = int((y1 - y0) / .92)
    for i in range(m + 1): y = y0 + .92 * i; d = (P(y + .05) - P(y - .05)) / .1; kubus((2.75, .34, .20), (P(y), y, .20), k, .04, (0, 0, -math.atan(d)))
def sk7s_rel():
    """Rel kereta melengkung ke samping pada siang yang sangat panas. Petugas berompi jingga mengangkat bendera merah, dan keretanya berhenti di kejauhan."""
    g = lambda y, c, w: exp(-((y - c) / w) ** 2); P = lambda y: 1.05 * g(y, 3.2, 2.6) - 1.30 * g(y, 9.2, 3.0) + .62 * g(y, 15.6, 2.8)
    _rel_melengkung(P, -13, 95); _kereta_panjang((0, 44, .5), -pi / 2, '#d9493a', 3)
    kubus((240, 300, .2), (0, 130, -.32), mat('ladang rel', '#b9b25a', .95, ragam=.45, gelap='#93a04a', frek=.7), 0)
    B, tB, sB = (-3.55, .9, 1.66), .42, .78
    with Kumpul() as q: _tokoh_tua(B, tB, sB, baju='#f28a1e', lengan='panjang', celana='#33415c', kulit='#b97a50', gaya='pendek', raut='tenang', kepala=(.30, .05, 0), rompi='#f28a1e', tangan=(((-.62, -.15, .10), (.05, -.15, -1), (1, 0, 0), .3), ((1.18, -.62, 2.20), (.35, -.25, 1), (-1, 0, 0), .95)), kutub=((-.7, .75, -.45), (.9, .3, -.6)))
    u = lambda p: V(_dunia(p, B, tB, sB)); h = u((0, -.05, 2.47)); bubut([(0, .43), (.24, .41), (.46, .28), (.57, .06), (.59, -.02), (.72, -.07), (.72, -.12), (.57, -.10), (.55, .03)], mat('helm rel', '#fbfbf6', .3, lapis=.7), tuple(h + V((0, -.03, .20))), seg=56); [bubut([(.375, z), (.392, z), (.392, z + .07), (.375, z + .07), (.375, z)], mat('pita rompi', '#f3f6c0', .4, pijar=.5), tuple(u((0, 0, 0))), seg=48) for z in (.42, .82)]
    T = u((1.18, -.62, 2.20)); d = V(_dunia((.35, -.10, 1), (0, 0, 0), tB, 1)).normalized(); a, e = T - d * .28, T + d * 1.55; antara(tuple(a), tuple(e), .035, kayu('gagang bendera rel', '#c98f50', '#8f5c31', 1, 'Z')); lembar(lambda i, j: tuple(e - d * .05 - d * .92 * j + V((1.35 * i, .10 * sin(5 * i + 1) , -.18 * i * i + .05 * sin(7 * i)))), 26, 14, mat('bendera merah rel', '#e23a2c', .8, sss=.2), tebal=.02)
    # tiang sinyal, tiang listrik, sawah, pohon
    [(antara((6.4, y, -.2), (6.4, y, 6.8), .10, mat('tiang listrik rel', '#8a93a0', .5)), antara((6.4, y, 6.3), (3.2, y, 6.6), .06, mat('tiang listrik rel', '#8a93a0', .5))) for y in (6, 22, 40, 60)]
    a_ = _acak(5); hj = mat('rumput kering', '#c3b35a', .9); hj2 = mat('rumput hijau rel', '#7f9c43', .9); rumput(-16, -4.3, -6, 26, 1500, hj, (.25, .60), -.22, .05); rumput(4.3, 16, -6, 26, 1500, hj2, (.25, .60), -.22, .05)
    for x, y, s in ((-14, 30, 1.9), (-22, 44, 2.6), (13, 34, 2.0), (22, 50, 2.7), (-33, 66, 3.0), (34, 70, 3.2), (-12, 72, 2.4), (12, 78, 2.6)): pohon(x, y, -.3, s)
    langit([(-1, '#b9a56a'), (0, '#fff3d2'), (.16, '#ffe0a0'), (.5, '#8fc4ee'), (1, '#4a94de')], .85, ([(-1, '#d8c98a'), (0, '#fff0c4'), (.05, '#e6e8d2'), (.13, '#a4d2f4'), (.35, '#63abec'), (1, '#3f8fe0')], 1.1)); matahari((.50, .42, -.78), 4.2, '#ffe9b8', 1.0); kamera((-.55, -10.6, 3.5), (.15, 4, 1.55), 33); return dict(terang=0)

# ---------- 7. tiga penumpang pertama ----------
def _emas(): return mat('emas balon', '#f0b83a', .35, logam=.35, lapis=.4)
def _matahari_wajah(o, r, m):
    """Hiasan matahari bersinar di kulit balon; o(u, v) memetakan titik datar ke kulitnya."""
    lempeng_ = [(r * (1 if i % 2 == 0 else .62) * cos(2 * pi * i / 32), r * (1 if i % 2 == 0 else .62) * sin(2 * pi * i / 32)) for i in range(32)]; return [jala('sinar balon', [tuple(o(0, 0))] + [tuple(o(a, b)) for a, b in lempeng_], [(0, i + 1, (i + 1) % 32 + 1) for i in range(32)], m, halus=False), jala('wajah balon', [tuple(o(0, 0, .02))] + [tuple(o(.42 * r * cos(2 * pi * i / 40), .42 * r * sin(2 * pi * i / 40), .02)) for i in range(40)], [(0, i + 1, (i + 1) % 40 + 1) for i in range(40)], mat('wajah balon', '#ffd873', .4, lapis=.4), halus=False)]
def _balon_montgolfier(bawah=2.3, rendah=False):
    """Balon Montgolfier biru berhias emas. Mulutnya di z = 0, berjari-jari `bawah`; badannya setinggi 17 dan berjari-jari 7. Mengembalikan kelompoknya."""
    P = _mulus7([(bawah, 0), (2.9, 1.1), (4.6, 3.6), (6.4, 6.9), (7.0, 10.1), (6.2, 13.4), (4.0, 15.9), (1.6, 16.9), (0, 17.0)], 10); R = lambda z: next((a[0] + (b[0] - a[0]) * (z - a[1]) / max(1e-6, b[1] - a[1]) for a, b in zip(P, P[1:]) if a[1] <= z <= b[1]), 0)
    with Kumpul() as g:
        bubut(P, mat('kain balon biru', '#2f6fc0', .8, benjol=.12, frek=3, jarak=.05), seg=160, sudut=0, tutup=False); e = _emas(); m2 = mat('kain merah balon', '#c93a3a', .8)
        kulit = lambda a, z: (lambda u, v, t=0: V(((R(z + v) + .05 + t) * cos(a + u / R(z)), (R(z + v) + .05 + t) * sin(a + u / R(z)), z + v)))
        for i in range(8): a = -pi / 2 + 2 * pi * i / 8; _matahari_wajah(kulit(a, 9.6), 1.45, e); _matahari_wajah(kulit(a + (0 if rendah else pi / 8), 2.35 if rendah else 5.6), .82, e)
        for z, w in ((.25, .5), (7.05, .16), (12.2, .22)): bubut([(R(z) + .02, z), (R(z) + .09, z), (R(z + w) + .09, z + w), (R(z + w) + .02, z + w), (R(z) + .02, z)], e, seg=128)
        # untaian kain merah bertepi emas
        for i in range(16):
            a0 = 2 * pi * i / 16; f = lambda u, v, t=.06: (lambda A, Z: ((R(Z) + t) * cos(A), (R(Z) + t) * sin(A), Z))(a0 + 2 * pi / 16 * u, (6.1 if rendah else 3.9) - 1.05 * sin(pi * u) * v); lembar(lambda u, v: f(u, v), 14, 8, m2); pipa([f(u / 12, 1, .09) for u in range(13)], .06, e)
    return g.isi
def _domba7(x, y, z, putar=0, s=1, bulu='#f7f2e8'):
    """Domba berdiri menghadap x positif; kepalanya menoleh sedikit ke kamera."""
    with Kumpul() as g:
        w, h = mat('bulu domba7', bulu, .95, benjol=.9, frek=8, jarak=.07), mat('muka domba7', '#5b483e', .7, sss=.1); bola(.62, (0, 0, .95), w, (1.28, .92, .92), 48, goyang=.13, frek=4); bola(.40, (.62, 0, 1.28), w, (1, .9, 1.05), 40, goyang=.12, frek=5)
        bola(.27, (.93, 0, 1.52), h, (1.25, .82, .95), 32, (0, .32, 0)); bola(.27, (.78, 0, 1.74), w, (1, 1.05, .72), 32, goyang=.14, frek=6); bola(.10, (1.22, 0, 1.42), mat('hidung domba7', '#3a2c26', .5), (.7, 1.1, .7), 20)
        for t in (1, -1): bola(.13, (.80, .32 * t, 1.56), h, (.55, 1.35, .45), 20, (.35 * t, 0, 0)); bola(.075, (1.08, .165 * t, 1.60), mat('putih mata7', '#ffffff', .2, lapis=.8), seg=20); bola(.045, (1.135, .185 * t, 1.605), mat('mata7', '#15110f', .1, lapis=1), seg=16); [antara((dx, .28 * t, 0), (dx, .28 * t, .6), .08, h) for dx in (.42, -.42)]
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def _keranjang(l=4.6, d=2.9, h=1.75, w='#c98f4e'):
    """Keranjang anyaman terbuka; alasnya di z = 0."""
    k, k2 = mat('anyaman' + w, w, .8, benjol=.2, frek=20), mat('anyaman tua' + w, campur(w, '#5a3416', .35), .85, benjol=.2, frek=20); n = 44; per = 2 * (l + d)
    def tepi(t, q=0):
        t = (t % 1) * per; a, b = l / 2 + q, d / 2 + q
        if t < l: return (-a + t * a * 2 / l, -b)
        if t < l + d: return (a, -b + (t - l) * b * 2 / d)
        if t < 2 * l + d: return (a - (t - l - d) * a * 2 / l, b)
        return (-a, b - (t - 2 * l - d) * b * 2 / d)
    for i in range(n): x, y = tepi((i + .5) / n); antara((x, y, 0), (x, y, h), .055, k2)
    for j in range(13):
        z = .08 + (h - .16) * j / 12; pipa([(*tepi(i / (2 * n), .07 * (-1) ** (i // 1 + j) if i % 2 else 0), z) for i in range(2 * n)], .070, (k, k2)[j % 4 == 0], siklik=True)
    for z in (0.0, h): pipa([(*tepi(i / 60, .02), z) for i in range(60)], .13, k2, siklik=True)
    kubus((l, d, .1), (0, 0, .02), k2, 0)
def sk7s_versailles():
    """Domba, bebek, dan ayam jago di keranjang yang digantung di bawah balon biru berhias emas. Istana dan tamannya terlihat kecil di bawah."""
    induk(_balon_montgolfier(rendah=True), (0, 0, 4.7), (0, 0, 0), .98); _keranjang(4.6, 2.9, 1.15); t = mat('tali balon', '#e3cfa0', .85, benjol=.4, frek=24)
    for i in range(10): a = 2 * pi * (i + .5) / 10; x, y = 2.3 * cos(a), 1.45 * sin(a); k = 1 / max(abs(cos(a)), abs(sin(a))); antara((min(2.3, max(-2.3, x * k)), min(1.45, max(-1.45, y * k)), 1.15), (2.25 * cos(a), 2.25 * sin(a), 4.8), .038, t)
    _domba7(-1.15, .25, .10, -1.12, 1.62); hewan('bebek', (.38, -.30, .28), .84, -1.15); hewan('ayam', (1.62, .10, .22), .90, -1.05)
    # bumi jauh di bawah: taman, kanal, istana, kota, dan hutan
    Z = -62; hz = mat('padang jauh', '#9cc07c', .95, ragam=.4, gelap='#7fa862', frek=.02); kubus((6000, 6000, .2), (0, 2400, Z), hz, 0); jl, ai, tm = mat('jalan taman', '#efe0b8', .9), mat('kanal jauh', '#7fc0e6', .15, lapis=1), mat('petak taman', '#5d9a4c', .95)
    X0, Y0 = -66, 330; kubus((26, 300, .3), (X0, Y0 + 260, Z + .3), ai, 0); kubus((150, 22, .3), (X0, Y0 + 240, Z + .32), ai, 0); kubus((190, 150, .2), (X0, Y0 + 42, Z + .2), jl, 0); [kubus((26, 34, .5), (X0 - 66 + 33 * i + (6 if i > 1 else -6), Y0 + 14 + 44 * j, Z + .5), tm, 0) for i in range(5) for j in range(3) if i != 2 or j == 2]
    ds, at = mat('dinding istana', '#f2dfb4', .9), mat('atap istana', '#6b7f9a', .7); kubus((120, 16, 13), (X0, Y0 - 32, Z + 6.5), ds, 0); kubus((124, 18, 3), (X0, Y0 - 32, Z + 14), at, .6); [(kubus((18, 60, 11), (X0 + q * 52, Y0 - 66, Z + 5.5), ds, 0), kubus((20, 62, 3), (X0 + q * 52, Y0 - 66, Z + 12), at, .6)) for q in (-1, 1)]; kubus((30, 20, 17), (X0, Y0 - 34, Z + 8.5), ds, 0); kubus((32, 22, 4), (X0, Y0 - 34, Z + 18), at, .8); [kubus((2.4, .5, 5), (X0 - 56 + 5.1 * i, Y0 - 40.2, Z + 6.4), mat('jendela istana', '#7d8ea6', .3), 0) for i in range(23)]
    a = _acak(6); _butiran([(x, y, Z + 3, a.uniform(6, 11)) for x, y in [(a.uniform(-420, 460), a.uniform(300, 1300)) for _ in range(1500)] if abs(x - X0) > 100 or y > Y0 + 420], mat('hutan jauh', '#4f8a4a', .95, ragam=.4, gelap='#3b6f3a', frek=.05), 'hutan', 2)
    _awan(-34, 130, 22, 4.5, 2); _awan(42, 150, 12, 5.0, 5); _awan(16, 210, 34, 6.0, 8)
    langit([(-1, '#a9c79a'), (0, '#eaf6ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .9, ([(-1, '#bcd9d2'), (0, '#d5ecfa'), (.10, '#a6d5fa'), (.45, '#62a9ee'), (1, '#3b8be0')], 1.1)); matahari((.45, .55, -.62), 3.4, '#ffe9c4', 1.5); lampu((-6, -14, 4), 1500, 8, '#fff1da', (0, 0, 3)); kamera((-.4, -14.2, 4.6), (0, 0, 3.05), 36); return dict(terang=.02)

# ---------- 8. es di palka kapal ----------
def _balok_es(x, y, z, u=(2.1, 1.5, 1.15), b=1, rot=0):
    """Balok es danau yang dipotong rapi: bening kebiruan, bagian tengahnya keruh."""
    m = mat('es danau', '#a9dcf2', .10, lapis=1, alfa=.80, pijar=.06, benjol=.10, frek=2, jarak=.03, ragam=.35, gelap='#7cc3e6', frek2=1.1); o = [kubus(u, (0, 0, u[2] / 2), m, .07, seg=4), kubus((u[0] * .72, u[1] * .7, u[2] * .5), (0, 0, u[2] / 2), mat('keruh danau', '#f2fbff', .9, alfa=.55, pijar=.12), .2, seg=4)]; tanpa_bayang(*o); return induk(o, (x, y, z), (0, 0, rot))
def sk7s_palka():
    """Palka kapal layar pada abad ke-19: balok-balok es disusun rapat dan ditutup serbuk gergaji. Seorang pelaut mengangkat sebalok es dengan penjepit besi."""
    kd = kayu('papan lambung', '#9a6b42', '#5f3f25', .45, 'X', .55, .2); kr = kayu('rusuk kapal', '#7a4f2e', '#472c18', .8, 'Z', .5, .25); lt = kayu('lantai palka', '#8a5f3a', '#543621', .45, 'X', .6, .2)
    kubus((60, 16, .4), (0, 2, -.2), lt, 0); [kubus((60, .30, 1.02), (0, 6.6 + .02 * j * j, .5 + 1.06 * j), kd, .05, (-.03 * j, 0, 0)) for j in range(9)]
    for x in range(-12, 13, 4): pipa([(x + 2, 6.2, -.2), (x + 2, 6.25, 3), (x + 2, 6.0, 6), (x + 2, 5.0, 7.6)], .30, kr); kubus((.5, 14, .5), (x + 2, 1.0, 7.35), kr, .06)
    sg = mat('serbuk gergaji palka', '#dcae6c', .95, benjol=1, frek=34, jarak=.05, ragam=.4, gelap='#bd8a48', frek2=6)
    # susunan es: tiga lapis di belakang, dua lapis di tengah; serbuk di sela-selanya
    for j, (y, n, x0, L) in enumerate(((4.3, 6, -6.9, 3), (2.5, 6, -7.2, 2), (.7, 3, -7.4, 1))):
        for k in range(L):
            kubus((n * 2.3 + .2, 1.75, .20), (x0 + n * 1.15 - 1.15, y, .10 + 1.36 * k), sg, .06)
            for i in range(n): _balok_es(x0 + 2.3 * i + .10 * (k % 2), y, .20 + 1.36 * k, b=i + k, rot=.02 * ((i * 7 + k) % 3 - 1))
        z = .20 + 1.36 * L - .2; kubus((n * 2.3 + .2, 1.75, .30), (x0 + n * 1.15 - 1.15, y, z + .15), sg, .10); lembar(lambda u, v, y=y, n=n, x0=x0, z=z: (x0 - 1.15 + n * 2.3 * u, y - .86 + 1.72 * v, z + .33 + .16 * noise.noise(V((u * 9, v * 3, y)))), 70, 16, sg)
        q = _acak(11 + j); _butiran([(x0 - 1.15 + n * 2.3 * q.random(), y - .88 + q.uniform(-.05, .10), .10 + 1.36 * q.randrange(L + 1) + q.gauss(.02, .10), q.uniform(.03, .075)) for _ in range(900)], sg, 'serbuk tepi', 0, (1.7, .7, .5))
    _gundukan(3.2, .4, 0, 2.1, .85, sg, .10, 5); _gundukan(-1.6, -1.2, 0, 1.4, .38, sg, .10, 5); a = _acak(3); _butiran([(a.uniform(-8, 7), a.uniform(-3.4, 1.2), .02, a.uniform(.03, .07)) for _ in range(900)], sg, 'serbuk', 0, (1.8, .7, .4))
    # pelaut dan balok yang diangkat
    B, tB, sB = (3.75, -.35, 2.18), -.50, 1.02; K = V((1.35, -1.0, 1.55)); _balok_es(K.x, K.y, K.z, (1.75, 1.25, 1.05), 9, -.12); bs = baja('penjepit es', '#59606c', .4); top = K + V((0, 0, 1.75))
    for q in (-1, 1): pipa([tuple(top + V((-q * .28, 0, .42))), tuple(top + V((-q * .10, 0, .15))), tuple(top), tuple(K + V((q * .95, -.05, 1.30))), tuple(K + V((q * .98, -.05, .72))), tuple(K + V((q * .84, -.05, .60)))], .055, bs)
    kt = [top + V((-.28, 0, .42)), top + V((.28, 0, .42))]; L = [V(_lokal(tuple(p), B, tB, sB)) for p in kt]
    _tokoh_tua(B, tB, sB, leher=(-.10, -.38, 1.66), baju='#f1ece0', lengan='panjang', celana='#33507a', rompi='#33507a', kulit='#e0ab84', rambut='#7a4a28', gaya='pendek', raut='tenang', kepala=(-.25, .22, .05), sepatu='#3a2a20', tangan=((tuple(L[0]), _putar_ke((-.2, -.9, -.3), tB), _putar_ke((0, .2, -1), tB), .95), (tuple(L[1]), _putar_ke((-.2, -.9, -.3), tB), _putar_ke((0, .2, -1), tB), .95)), kutub=((-.7, .2, -.8), (.7, .2, -.8)), kaki=((-.34, -.20, -2.05), (.36, .15, -2.05)))
    # lentera
    kn = baja('kuningan lentera', '#c98a2e', .3); antara((-3.1, -.6, 7.4), (-3.1, -.6, 5.75), .03, bs); bubut([(0, 0), (.42, 0), (.42, .12), (.36, .16)], kn, (-3.1, -.6, 4.55)); bubut([(.40, 0), (.40, .10), (.14, .42), (0, .44)], kn, (-3.1, -.6, 5.42)); tanpa_bayang(silinder(.34, .78, (-3.1, -.6, 4.68), kaca_jernih('kaca lentera', '#ffe9c0', .6, .04, 2.0), .02)); [antara((-3.1 + .37 * cos(q), -.6 + .37 * sin(q), 4.66), (-3.1 + .37 * cos(q), -.6 + .37 * sin(q), 5.45), .025, kn) for q in (.4, 1.97, 3.54, 5.11)]; bola(.13, (-3.1, -.6, 5.0), pijar('nyala lentera', '#ffc766', 14), (1, 1, 1.7), 24); titik((-3.1, -.75, 5.0), 420, '#ffc070', .25)
    langit([(-1, '#3a2c1e'), (0, '#8a745a'), (1, '#cfe0ee')], .42); lampu((3.5, -3.5, 11), 1500, 3.2, '#e6f1ff', (1.0, 1, 1.5)); lampu((-7, -8, 6), 520, 4, '#ffdca8', (0, 1, 1.5)); kamera((-.35, -13.4, 4.7), (-.35, .6, 2.65), 37); return dict(terang=.22)

# ---------- 9. perahu berangkat dini hari ----------
def _jukung(x, y, z, w, putar=0, s=1, lampu_=True):
    """Perahu nelayan bercadik dengan satu layar segitiga yang mengembung ke haluan (x positif)."""
    with Kumpul() as g:
        l = mat('lambung jukung' + w, w, .5, lapis=.3); k = kayu('kayu jukung', '#b98a58', '#7a5230', 1, 'X', .5, .2); lembar(lambda u, v: (lambda X: (X, (v - .5) * 2 * .55 * max(0, 1 - (abs(X) / 3.1) ** 2.4), .05 + .62 * abs(2 * v - 1) ** 2.1 + .75 * (abs(X) / 3.1) ** 3.2))((u - .5) * 6.0), 50, 16, l, tebal=.10); kubus((2.6, .85, .06), (0, 0, .50), k, .02)
        for q in (-1, 1): pipa([(-1.9, q * 1.75, .14), (0, q * 1.80, .08), (1.9, q * 1.75, .22)], .075, mat('cadik jukung', '#e8d6a0', .7)); [pipa([(X, 0, .80), (X, q * 1.0, .85), (X, q * 1.76, .18)], .05, k) for X in (-1.1, 1.1)]
        A, C, D = V((1.55, 0, .75)), V((-2.35, 0, 3.55)), V((.35, 0, 5.35)); antara((.55, 0, .5), (.28, 0, 4.9), .065, k); antara(tuple(A), tuple(D), .05, k); antara(tuple(A), tuple(C), .05, k)
        W = [mat('layar jukung%d%s' % (i, w), c, .85, sss=.25) for i, c in enumerate((w, '#fff6e2'))]
        for i in range(6): lembar(lambda u, v, i=i: (lambda t: tuple(A + (D - A) * t * (1 - v) + (C - A) * t * v + V((0, -1.05 * sin(pi * v) * sin(pi * min(1, t * .9)) , 0))))((i + u) / 6 + .0005), 6, 20, W[i % 2], tebal=.02)
        if lampu_: antara((-1.75, 0, .6), (-1.75, 0, 1.75), .03, k); bola(.15, (-1.75, 0, 1.85), pijar('lentera jukung', '#ffcf78', 16), seg=20); titik((-1.75, -.1, 1.9), 60, '#ffbf66', .2)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def sk7s_perahu():
    """Pantai menjelang pagi: perahu-perahu nelayan bercadik meninggalkan pantai, layarnya terisi angin dari daratan. Lentera menyala di setiap perahu."""
    laut = mat('laut dini', '#2a5f8f', .12, lapis=1, benjol=.6, frek=1.1, jarak=.18); kubus((600, 400, .3), (0, 203, -.15), laut, 0)
    ps = mat('pasir dini', '#c9a878', .95, benjol=.5, frek=3, jarak=.08, ragam=.35, gelap='#a98a5e', frek2=.8); lembar(lambda u, v: (-40 + 80 * u, -14 + 19 * v, 1.15 * (1 - v) ** 1.2 - .18 + .10 * noise.noise(V((u * 14, v * 4, 1)))), 120, 40, ps)
    bs = mat('pasir basah', '#8d7250', .25, lapis=.8); bu = mat('buih dini', '#dcecf6', .8, alfa=.85)
    for k, y in enumerate((3.4, 4.6, 6.3)): lembar(lambda u, v, y=y, k=k: (-40 + 80 * u, y + .55 * sin(u * 23 + k) + (.40 - .08 * k) * v, .05 + .03 * k), 160, 3, bu)
    _jukung(-5.3, 9.5, .0, '#d9493a', pi / 2 - .30, 1.0); _jukung(2.2, 15, .0, '#2f8f8a', pi / 2 - .12, 1.0); _jukung(9.4, 24, .0, '#f2b632', pi / 2 + .10, 1.0); _jukung(-9.5, 36, .0, '#7a4fc4', pi / 2 - .1, 1.0); _jukung(1.6, 52, .0, '#ee8a24', pi / 2, 1.0)
    # perahu yang sedang didorong ke air
    _jukung(4.35, 1.2, .55, '#2f6fc9', pi / 2 - .10, .95)
    with Kumpul() as g:
        for x, y, tB, w in ((2.55, -1.55, pi - .12, '#f2ede0'), (6.25, -1.70, pi + .10, '#d9493a')): _tokoh_tua((x, y, 2.22), tB, .74, leher=(0, -.55, 1.62), baju=w, celana='#33415c', kulit='#a86c44', gaya='pendek', pendek=True, sepatu='#a86c44', kaus='#a86c44', tangan=(((-.30, -1.45, 1.10), (0, -1, .3), (0, -.4, -1), .2), ((.30, -1.45, 1.10), (0, -1, .3), (0, -.4, -1), .2)), kaki=((-.22, -.45, -2.05), (.22, .75, -2.0)), kutub=((-.7, .2, -.8), (.7, .2, -.8)))
    _telanjang_kaki(g.isi, '#a86c44')
    from adegan_energi import _kelapa
    _kelapa(-9.6, -1.5, .3, 7.6, 3, 1.9); _kelapa(-12.6, 1.5, .1, 6.6, 5, 1.2)
    a = _acak(8); _butiran([(a.uniform(-150, 150), 260, a.uniform(24, 120), a.uniform(.12, .34)) for _ in range(420)], pijar('bintang dini', '#fff6dc', 5), 'bintang', 1); bola(4.6, (-34, 250, 29), pijar('bulan dini', '#fff3cf', 1.8), seg=48)
    langit([(-1, '#22304c'), (0, '#ffb878'), (.05, '#e79a86'), (.14, '#7d7fb0'), (.4, '#33477f'), (1, '#152247')], .62, ([(-1, '#22304c'), (0, '#ffc48a'), (.04, '#f0a48a'), (.12, '#8a86b8'), (.30, '#3f5590'), (1, '#16244c')], .95)); matahari((-.35, .75, -.55), 1.1, '#bcd0ff', 3); lampu((-7, -12, 9), 1500, 6, '#ffd9ac', (1, 2, 1)); kamera((-.6, -14.6, 5.4), (-.2, 6, 2.55), 33); return dict(terang=.28)

# ---------- cerita: balon udara, 1783 ----------
def _tungku_api(x, y, z=0, s=1, asap=True, b=2):
    """Anglo besi berisi jerami yang terbakar."""
    with Kumpul() as g:
        bs = baja('anglo', '#4a4f59', .5); bubut([(0, .55), (.55, .58), (.86, .95), (.92, .95), (.62, .50), (.10, .45), (0, .45)], bs, seg=48); [antara((.45 * cos(q), .45 * sin(q), .55), (.72 * cos(q), .72 * sin(q), 0), .05, bs) for q in (.5, 2.6, 4.7)]; a = _acak(b); j = mat('jerami bakar', '#d9b04a', .9)
        [antara((r * cos(q), r * sin(q), .80 + .10 * a.random()), (r * cos(q) + a.uniform(-.55, .55), r * sin(q) + a.uniform(-.55, .55), 1.02 + a.uniform(-.05, .28)), .022, j) for r, q in ((a.uniform(0, .6), a.uniform(0, 6.3)) for _ in range(80))]
        for q, r, h, w in ((0, 0, 1.75, '#ffb02e'), (1.2, .30, 1.25, '#ff8a1e'), (3.4, .32, 1.35, '#ff9a26'), (5.2, .30, 1.1, '#ff7a18')): lembar(lambda u, v: (r * cos(q) + (.36 * (1 - v) ** .8 * (.35 + 1.3 * v ** .5) * cos(2 * pi * u)) + .10 * sin(5 * v + q), r * sin(q) + (.36 * (1 - v) ** .8 * (.35 + 1.3 * v ** .5) * sin(2 * pi * u)), .85 + h * v), 20, 16, nyala_bahan('api jerami' + w, w, 5, .9, 1.3))
    o = induk(g.isi, (x, y, z), (0, 0, 0), s); titik((x, y - .2, z + 1.5 * s), 260 * s, '#ff9c40', .3); return o
def _pria18(x, y, z, putar, s, jas, celana, tangan, rambut='#8b7355', **w):
    """Pria akhir abad ke-18: jas panjang, kerah putih, dan rambut sebahu."""
    return _tokoh_tua((x, y, z), putar, s, baju=jas, lengan='panjang', celana=celana, kulit=w.pop('kulit', '#e6b893'), rambut=rambut, gaya='gondrong', kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', sepatu='#2b211c', kaus='#f3eee2', tangan=tangan, raut=w.pop('raut', 'senyum'), **w)
def sk7s_kantong():
    """Annonay, 1782: dua kakak beradik pembuat kertas mengamati kantong kertas besar yang naik di atas api jerami."""
    _tungku_api(0, -.2, 0, 1.0)
    # kantong kertas bersudut, mulutnya di bawah
    kp = mat('kertas kantong', '#f1e4c4', .9, benjol=.35, frek=5, jarak=.05, sss=.25); K = _mulus7([(.72, 0), (1.05, .75), (1.62, 1.75), (1.80, 2.55), (1.45, 3.25), (.55, 3.62), (0, 3.66)], 8)
    with Kumpul() as g:
        bubut(K, kp, seg=64, sudut=0, tutup=False); r_ = lambda z: next((a[0] + (b[0] - a[0]) * (z - a[1]) / max(1e-6, b[1] - a[1]) for a, b in zip(K, K[1:]) if a[1] <= z <= b[1]), 0); [pipa([((r_(z) + .012) * cos(q), (r_(z) + .012) * sin(q), z) for z in [3.6 * i / 24 for i in range(25)]], .022, mat('sambungan kantong', '#c9a868', .9)) for q in [2 * pi * i / 10 + .2 for i in range(10)]]; bubut([(.70, 0), (.77, 0), (.79, .09), (.72, .09), (.70, 0)], mat('bibir kantong', '#b98a4a', .9), seg=64)
    induk(g.isi, (.15, .0, 3.75), (.05, .08, 0)); kepulan(0, -.1, 1.9, 1.9, .30, '#b9b4ac', 7, (.08, 0), .42, 3)
    # kakak di kiri melepas kantongnya, adik di kanan memegang jerami
    _pria18(-2.75, .35, 2.28, .75, 1.02, '#3f5f8f', '#d9c9a4', (((-.30, -1.05, 2.05), (.2, -.6, 1), (.6, 0, .2), .05), ((.60, -1.0, 2.35), (0, -.5, 1), (-.6, 0, .2), .05)), kepala=(.10, -.42, 0), raut='terbuka')
    _pria18(2.95, .15, 2.28, -.75, 1.0, '#8a4a34', '#cdbb94', (((-.55, -1.0, .55), (.2, -1, -.1), (0, 0, 1), .8), ((.62, -.30, .20), (-.6, -.6, -.2), (-1, 0, 0), .3)), '#6b4a30', kepala=(-.10, -.38, 0)); a = _acak(4); jr = mat('jerami genggam', '#e0bb58', .9); [antara((1.95 + a.uniform(-.1, .1), -.55 + a.uniform(-.08, .08), 2.85), (1.35 + a.uniform(-.35, .25), -.75 + a.uniform(-.2, .2), 3.0 + a.uniform(-.35, .45)), .018, jr) for _ in range(46)]
    # ruangan: tumpukan kertas, bangku, jendela
    kb = kayu('bangku kertas', '#a8754a', '#6f4a2c', .7, 'X', .5, .25); kubus((2.9, 1.3, .16), (-4.6, 3.1, 1.75), kb, .05); [antara((-4.6 + x, 3.1 + y, 0), (-4.6 + x, 3.1 + y, 1.7), .09, kb) for x in (-1.2, 1.2) for y in (-.45, .45)]; [kubus((1.25, .95, .24), (-5.05 + 1.35 * i, 3.1, 1.96 + .26 * j), mat('kertas tumpuk%d' % j, ('#f7efd9', '#efe3c4', '#fbf5e6')[j], .9), .02, (0, 0, .05 * (-1) ** j)) for i in range(2) for j in range(3 - i)]
    bubut([(0, 0), (.6, 0), (.72, .3), (.72, 1.2), (.6, 1.5), (.52, 1.5), (.6, 1.15), (.6, .3), (0, .1)], kayu('tong jerami', '#b98046', '#7a4c25', .9, 'Z'), (4.9, 2.6, 0)); [antara((4.9 + .4 * cos(q), 2.6 + .4 * sin(q), 1.0), (4.9 + .75 * cos(q + .3), 2.6 + .75 * sin(q + .3), 2.1 + .3 * sin(5 * q)), .025, jr) for q in [6.283 * i / 40 for i in range(40)]]
    kubus((40, 24, .4), (0, 6, -.2), kayu('lantai annonay', '#9a7046', '#64442a', .45, 'X', .5, .2), .02); _ruang_tua('#c9b98f', '#8a5730', 4.4, 3.6); langit([(-1, '#6b5a44'), (0, '#e2cfaa'), (1, '#f6ecd8')], .55); lampu((-6, -5, 8), 850, 3, '#ffe9c4', (0, 0, 3)); lampu((6, -7, 7), 420, 4, '#e9efff', (0, 0, 3)); kamera((0, -13.8, 4.0), (0, 0, 3.72), 37); return dict(terang=.12)
def _lepas_induk(daftar):
    """Menyimpan letak dunia setiap benda lalu melepas induknya, supaya bisa disalin oleh _ganda."""
    bpy.context.view_layer.update(); M = [(o, o.matrix_world.copy()) for o in daftar if o.type != 'EMPTY']
    for o, m in M: o.parent = None; o.matrix_world = m
    return [o for o, _ in M]
def _balon_linen(R=5.3):
    """Balon kain linen berlapis kertas; juring-juringnya dikancingkan. Pusatnya di titik nol."""
    m = mat('linen balon', '#e9d7ab', .95, benjol=.25, frek=5, jarak=.06, ragam=.3, gelap='#d6bd86', frek2=1.2); P = [(R * sin(pi * q) * (1 + .06 * (1 - cos(pi * q)) / 2), R * cos(pi * q) * 1.04) for q in [i / 60 for i in range(1, 56)]]
    with Kumpul() as g:
        bubut([(0, R * 1.04)] + P, m, seg=144, sudut=0, tutup=False); s, k = mat('jahitan linen', '#a9824a', .9), mat('kancing linen', '#7a5128', .6); n = 14
        for i in range(n): q = 2 * pi * (i + .5) / n; pipa([((r + .02) * cos(q), (r + .02) * sin(q), z) for r, z in P[::3]], .045, s); _butiran([((r + .05) * cos(q + d / max(r, .5)), (r + .05) * sin(q + d / max(r, .5)), z) for r, z in P[4:50:2] for d in (.13,)] * 1 and [((r + .05) * cos(q + .13 / max(r, .5)), (r + .05) * sin(q + .13 / max(r, .5)), z, .06) for r, z in P[4:50:2]], k, 'kancing', 1)
        r, z = P[-1]; bubut([(r - .05, z - .1), (r + .12, z - .1), (r + .12, z + .15), (r - .05, z + .15), (r - .05, z - .1)], kayu('gelang linen', '#a8703f', '#6b4123', 1, 'X'), seg=72)
        t = mat('tali linen', '#c9a868', .9); [bubut([((R * 1.03) * cos(a) + .05 * cos(b), R * sin(a) * 1.04 + .05 * sin(b)) for b in [6.283 * j / 8 for j in range(9)]], t, seg=120) for a in (0, .55)]
    return g.isi
def sk7s_annonay():
    """Alun-alun Annonay, Juni 1783: balon kain linen yang besar baru saja lepas dari panggung kayu dan naik di atas kerumunan orang."""
    induk(_balon_linen(5.0), (.6, 15, 12.9), (.05, -.05, 0)); a = _acak(8)
    # panggung kayu dan api jerami
    kp = kayu('panggung balon', '#c08a55', '#87582f', .6, 'X', .55, .15); kubus((7.0, 5.0, .25), (.6, 15, 1.25), kp, .03); [antara((.6 + x, 15 + y, 0), (.6 + x, 15 + y, 1.2), .12, kp) for x in (-3.2, 0, 3.2) for y in (-2.2, 2.2)]; [antara((.6 + x, 15 + y, 1.3), (.6 + x, 15 + y, 5.6), .13, kp) for x in (-3.0, 3.0) for y in (-1.9, 1.9)]; [antara((.6 - 3.0, 15 + y, 5.5), (.6 + 3.0, 15 + y, 5.5), .10, kp) for y in (-1.9, 1.9)]
    _tungku_api(.6, 15, 1.35, 1.25); kepulan(.6, 14.8, 3.4, 3.9, .75, '#a7a29a', 8, (.15, 0), .5, 3)
    # penonton menghadap ke kamera dan ke balon
    T = [_lepas_induk(_warga(i)) for i in range(8)]
    akhir = -1
    for y, x0, x1 in ((4.6, -9.5, 9.8), (6.3, -11, 11.5), (8.0, -13, 13.5), (9.8, -14.5, 15)):
        x = x0 + a.uniform(0, .5)
        while x < x1:
            i = a.choice([k for k in range(8) if k != akhir]); akhir = i
            if not (abs(x - .6) < 1.6 and y > 7): _ganda(T[i], (x, y + a.uniform(-.25, .25), 0), pi + a.uniform(-.55, .55) if y < 8 else a.uniform(-.7, .7), a.uniform(1.02, 1.18))
            x += a.uniform(.85, 1.25)
    [_simpan(q) for q in T]
    # rumah di sekeliling alun-alun
    W, A = ('#f2dfb8', '#e9cda0', '#f0e6d4', '#dfb58e', '#e8d8c4'), ('#c4573a', '#b5482f', '#d06a45', '#a9503c'); X = -30
    while X < 30: l = a.uniform(4.6, 6.6); _rumah_tua(X + l / 2, 30 + a.uniform(-1, 1), l, 6, a.uniform(6.0, 8.8), a.uniform(2.4, 3.6), a.choice(W), a.choice(A), a.random() < .45); X += l * .97
    for s in (-1, 1):
        for j, y in enumerate((12, 18.5, 25)): _rumah_tua(s * (17.5 + .3 * j), y, 7.5, 6.2, 7.4 + .6 * ((j * 3) % 2), 2.8, W[(j + (s > 0)) % 5], A[(j + 2 * (s > 0)) % 4], True)
    kubus((9, 7, 12), (12.5, 33, 6), mat('menara annonay', '#dcc79a', .95), 0); bubut([(4.6, 12), (.05, 19), (0, 19)], mat('atap menara annonay', '#5f7890', .8), (12.5, 33, 0), seg=4, sudut=20, rot=(0, 0, pi / 4))
    kubus((160, 160, .2), (0, 40, -.1), _paving('batu alun-alun', '#cdbb98', '#bda983', '#94815f', .55), 0); [bola(r, (x, 95, -6), mat('bukit annonay', '#7fa56a', .95, ragam=.3, gelap='#658c55', frek=.2), (2.2, .6, .9), 40) for x, r in ((-52, 26), (-8, 24), (40, 28))]
    _awan(-24, 80, 26, 3.4, 2); _awan(26, 84, 22, 3.6, 5); _cerah((.45, .55, -.70), 3.3); lampu((-6, -8, 8), 900, 6, '#fff0d8', (0, 6, 2)); kamera((0, -12.5, 3.0), (.2, 12, 6.7), 30); return dict(terang=.03)
def _kota_paris(Z, benih=3):
    """Atap-atap kota tua di tepi sungai, dilihat dari ketinggian. Rumahnya berderet mengikuti petak jalan."""
    a = _acak(benih); W, A = ('#f1e6cc', '#e6d3ae', '#d9c39d'), ('#6b7f97', '#7f91a6', '#5c7086', '#b5694c'); sungai = lambda y: 26 * sin(y / 95) - 30; Vv, F, I = [], [], []
    def rumah7(x, y, l, d, t, g, putar, w, at):
        c, q = cos(putar), sin(putar); n = len(Vv); P = [(-l / 2, -d / 2, 0), (l / 2, -d / 2, 0), (l / 2, d / 2, 0), (-l / 2, d / 2, 0), (-l / 2, -d / 2, t), (l / 2, -d / 2, t), (l / 2, d / 2, t), (-l / 2, d / 2, t), (-l / 2, 0, t + g), (l / 2, 0, t + g)]; Vv.extend([(x + u * c - v * q, y + u * q + v * c, Z + z) for u, v, z in P])
        for f, i in (((0, 1, 5, 4), w), ((1, 2, 6, 5), w), ((2, 3, 7, 6), w), ((3, 0, 4, 7), w), ((5, 6, 9), w), ((7, 4, 8), w), ((4, 5, 9, 8), at), ((6, 7, 8, 9), at)): F.append(tuple(n + k for k in f)); I.append(i)
    for j in range(20):
        for i in range(-13 - j, 14 + j):
            X, Y = i * 27 + 6 * sin(j * 1.7), 72 + 25 * j; r = .10 * sin(i * 1.3 + j)
            if abs(X) > 80 + .95 * Y: continue
            # satu petak: rumah berderet di keempat sisinya, halaman di tengah
            for k in range(2):
                x = -10.5
                while x < 9.5:
                    l = a.uniform(4.6, 7.0); u, v = x + l / 2, (-7.2, 7.2)[k]; px, py = X + u * cos(r) - v * sin(r), Y + u * sin(r) + v * cos(r)
                    if abs(px - sungai(py)) > 27: rumah7(px, py, l + .05, 6.4, a.uniform(8.5, 11.5), a.uniform(2.4, 3.4), r, a.randrange(3), 3 + (a.randrange(3) if a.random() < .8 else 3))
                    x += l
            for k in (-1, 1):
                u, v = k * 8.6, 0; px, py = X + u * cos(r) - v * sin(r), Y + u * sin(r) + v * cos(r)
                if abs(px - sungai(py)) > 27: rumah7(px, py, 8.6, 5.6, a.uniform(8.5, 10.5), 2.6, r + pi / 2, a.randrange(3), 3 + a.randrange(3))
    o = jala('kota paris', Vv, F, mat('tembok paris0', W[0], .95), halus=False); [o.data.materials.append(m) for m in [mat('tembok paris%d' % i, w, .95) for i, w in enumerate(W)][1:] + [mat('atap paris%d' % i, w, .8, ragam=.25, frek2=.4) for i, w in enumerate(A)]]
    for f, i in zip(o.data.polygons, I): f.material_index = i
    n = 60; lembar(lambda u, v: (sungai(30 + 420 * u) + (v - .5) * 36, 30 + 420 * u, Z + .6), n, 6, mat('sungai paris', '#5fa3c9', .12, lapis=1, benjol=.3, frek=.3, jarak=.2)); [lembar(lambda u, v, q=q: (sungai(30 + 420 * u) + q * (18 + 3 * v), 30 + 420 * u, Z + 2.4), n, 2, mat('tepi sungai', '#d9c9a4', .95)) for q in (-1, 1)]
    for y in (120, 205): x = sungai(y); kubus((44, 6, 1.6), (x, y, Z + 6.2), mat('jembatan paris', '#d9c39a', .95), .2); [kubus((3.2, 6.4, 6), (x - 15 + 10 * i, y, Z + 3), mat('jembatan paris', '#d9c39a', .95), .2) for i in range(4)]
    kubus((900, 900, .2), (0, 400, Z), mat('tanah paris', '#a9b58a', .95, ragam=.3, gelap='#8fa070', frek=.02), 0)
def sk7s_paris():
    """Paris, 21 November 1783: balon biru berhias emas melayang di atas kota. Dua orang berdiri di balkon yang melingkari mulut balonnya."""
    induk(_balon_montgolfier(2.3), (0, 0, 2.5), (0, 0, 0), .92); k = _emas()
    # balkon anyaman melingkar
    an, an2 = mat('balkon anyaman', '#c98f4e', .85, benjol=.2, frek=18), mat('balkon tua', '#8f5f30', .85); R0, R1 = 2.35, 4.35; bubut([(R0, -.05), (R1, -.05), (R1, .08), (R0, .08), (R0, -.05)], an2, seg=96); [pipa([(R1 * cos(2 * pi * i / 72), R1 * sin(2 * pi * i / 72), z) for i in range(72)], .07, (an, an2)[j % 3 == 0], siklik=True) for j, z in enumerate([.12 + .135 * j for j in range(8)])]; [antara((R1 * cos(q), R1 * sin(q), 0), (R1 * cos(q), R1 * sin(q), 1.12), .06, an2) for q in [2 * pi * i / 36 for i in range(36)]]; bubut([(R1 - .09, 1.08), (R1 + .11, 1.08), (R1 + .11, 1.26), (R1 - .09, 1.26), (R1 - .09, 1.08)], k, seg=96)
    kain = mat('kain balkon', '#2f6fc0', .85); [lembar(lambda u, v, i=i: ((lambda q, z: ((R1 + .10) * cos(q), (R1 + .10) * sin(q), z))(2 * pi * (i + u) / 14, 1.08 - (.18 + .52 * sin(pi * u)) * v)), 12, 6, kain) for i in range(14)]; t = mat('tali balon', '#e3cfa0', .85, benjol=.4, frek=24); [antara((R1 * cos(q), R1 * sin(q), 1.2), (3.35 * cos(q), 3.35 * sin(q), 4.5), .035, t) for q in [2 * pi * (i + .5) / 14 for i in range(14)]]
    # api di anglo tengah dan dua penumpang
    with Kumpul() as g: _tungku_api(0, 0, 0, .95)
    induk(g.isi, (0, 0, -.35)); kepulan(0, -.1, 1.3, 1.6, .35, '#b0aaa0', 6, (.05, 0), .4, 3)
    _pria18(-3.15, -1.45, 1.50, .45, .66, '#b23a34', '#e6d9b8', (((-1.0, -.30, 2.6), (-.3, -.1, 1), (0, -1, 0), .05), ((.55, -.62, .45), (0, -1, 0), (0, 0, -1), .5)), '#c9c0b0', kepala=(.10, .05, .05)); _pria18(3.10, -1.50, 1.50, -.45, .66, '#3d7a55', '#e6d9b8', (((-.55, -.62, .45), (0, -1, 0), (0, 0, -1), .5), ((1.0, -.30, 2.6), (.3, -.1, 1), (0, -1, 0), .05)), '#7a5a3c', kepala=(-.10, .05, -.05))
    _kota_paris(-58); _awan(-22, 60, 20, 3.4, 2); _awan(24, 72, 8, 3.8, 5); _awan(-34, 110, -6, 4.0, 8); _awan(38, 130, 26, 5, 3)
    langit([(-1, '#c9c2a8'), (0, '#fff0d8'), (.14, '#cfe2f2'), (1, '#5a9ade')], .85, ([(-1, '#dccfae'), (0, '#ffeccb'), (.10, '#d3e6f4'), (.45, '#7fb8ee'), (1, '#4a90dc')], 1.05)); matahari((.55, .50, -.55), 3.3, '#ffe2b4', 1.5); lampu((-8, -18, 8), 2600, 9, '#fff1da', (0, 0, 6)); kamera((-.5, -30, 11.0), (0, 0, 8.75), 34.5); return dict(terang=.02)
