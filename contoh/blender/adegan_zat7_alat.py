"""Benda untuk alat dan latar diagram IPA 2 Kelas 7 (awalan zt7_ dan zt7d_). 1 satuan = 10 satuan SVG dan latarnya tembus. Letak yang disebut di keterangan memakai satuan SVG dari pojok kiri atas gambarnya."""
from math import hypot, atan2, sqrt, exp, asin
from kit import *
from adegan_gerak import _selesai, kapsul, profil, cakram
from adegan_campuran8 import _acak, _kotak_sel, _keramik, _butiran, _piring, _lengkung, _uap
from adegan_kesebangunan import lempeng
from adegan_aljabar7 import _halus
from adegan_ipa10_ukur import baja
from adegan_sampul8 import _angka
from adegan_ilmiah7 import _kotak_susu
from adegan_rasional7 import _mc
from adegan_zat7 import _botol_air, _nipis, _jeruk_kupas, _labu_bulat, _telang, MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA
from bentuk_organik import lebur, _pakai_pengubah
from kit_sma import kaca_jernih, cairan, nyala_bahan, asap_bahan

V = Vector
def _xz(W, H): return (lambda x: x / 10 - W / 20), (lambda y: H / 20 - y / 10)     # letak SVG -> x dan z, untuk gambar W x H satuan SVG dan miring 0
def _kc7(nama='kaca alat7', w='#86b8cb'): return kaca_jernih(nama, w, 1, .05, 2.0)

# ---------- 1. suntik dan wadah ----------
def zt7_spuit_tabung():
    """Tabung suntikan tegak 80 x 170, tersumbat di bawah. Rongganya selebar x 20 sampai 60; 60 mL di y = 52 dan 0 mL di y = 130 (1,3 satuan SVG = 1 mL)."""
    X, Z = _xz(80, 170); k = _kc7(); r = 2.0; bubut([(r, Z(130)), (r, Z(12)), (r + .32, Z(12)), (r + .32, Z(131)), (r - .1, Z(136)), (.75, Z(139)), (.75, Z(150)), (.35, Z(150)), (.35, Z(136)), (r, Z(130))], k, seg=96, sudut=50)
    kubus((7.0, 2.6, .42), (0, 0, Z(10)), mat('sayap spuit7', '#e3edf5', .3, lapis=.6), .16); bubut([(0, Z(165)), (1.15, Z(165)), (1.3, Z(163)), (1.3, Z(149)), (.95, Z(145)), (0, Z(145))], mat('sumbat alat7', '#2f7fe0', .45, lapis=.4), seg=64); [antara((1.28 * cos(a), -1.28 * abs(sin(a)), Z(162)), (1.28 * cos(a), -1.28 * abs(sin(a)), Z(150)), .06, mat('alur sumbat7', '#1f62bd', .5)) for a in (.5, 1.0, pi / 2, 2.14, 2.64)]
    return _selesai(17, 0)
def zt7_spuit_torak():
    """Penghisap suntikan 80 x 110. Muka karetnya di y = 104, pelat jempolnya di y 4 sampai 11."""
    X, Z = _xz(80, 110); g = mat('karet penghisap7', '#2b303a', .55, lapis=.3); r = 1.96; bubut([(0, Z(104)), (r - .25, Z(104)), (r, Z(101)), (r, Z(98)), (r - .22, Z(96.5)), (r - .22, Z(95)), (r, Z(93.5)), (r, Z(90)), (r - .2, Z(88)), (0, Z(88))], g, seg=80)
    q = mat('plastik penghisap7', '#dbe5f2', .38, lapis=.4, sss=.1); silinder(1.6, .3, (0, 0, Z(88)), q, .06); L = (88 - 10) / 10; kubus((2.6, .32, L), (0, 0, Z(49)), q, .07); kubus((.32, 2.6, L), (0, 0, Z(49)), q, .07); silinder(2.5, .7, (0, 0, Z(11)), q, .2); return _selesai(11, 0)
P_GELAS = [(0, 3.2), (10.2, 3.2)]
P_VAS = [(0, 2.3), (.8, 3.0), (2.2, 3.85), (3.6, 4.1), (5.2, 3.75), (6.8, 3.15), (8.0, 3.0), (9.2, 3.2), (10.2, 3.6)]
P_MANGKUK = [(5 * (1 - cos(a)), 5 * sin(a)) for a in [pi / 2 * i / 24 for i in range(25)]]
def _wadah7(P, kaki=0):
    """Wadah kaca dari profil dalam P = [(tinggi, jari-jari)]; dasar dalamnya di z = -6,2 + 0,3 = y 119 pada gambar 110 x 130."""
    z0 = -5.4; D = [(r, z0 + z) for z, r in P]; t = .26; L = [(r + t, z0 + z - (t if i == 0 else 0)) for i, (z, r) in enumerate(P)]
    if P[0][1] < .01: L = [(.0, z0 - t)] + [((5 + t) * sin(a), z0 + 5 - (5 + t) * cos(a)) for a in [pi / 2 * i / 24 for i in range(1, 25)]]; D = D[1:]; D = [(0, z0)] + D; bubut([(0, z0 - .75), (2.3, z0 - .75), (2.4, z0 - .62), (1.6, z0 - .42), (1.5, z0 - .02), (0, z0 - .02)], _kc7(), seg=96)
    else: L = [(0, z0 - t)] + L; D = [(0, z0)] + D
    bubut(L + D[::-1], _kc7(), seg=128, sudut=50); return _selesai(13, 0)
def zt7_wadah_gelas():
    """Gelas lurus 110 x 130: dasar dalam y = 119, jari-jari dalam 32."""
    return _wadah7(P_GELAS)
def zt7_wadah_vas():
    """Vas kaca 110 x 130: dasar dalam y = 119, jari-jarinya menurut P_VAS (x 10)."""
    return _wadah7([(q, r) for q, r in _rapat(P_VAS)])
def zt7_wadah_mangkuk():
    """Mangkuk kaca setengah bola 110 x 130: dasar dalam y = 119, jari-jari 50 di y = 69."""
    return _wadah7(P_MANGKUK)
def _rapat(P, n=8): return [(P[i][0] + (P[i + 1][0] - P[i][0]) * j / n, _catmull(P, i, j / n)) for i in range(len(P) - 1) for j in range(n)] + [P[-1]]
def _catmull(P, i, t):
    a, b, c, d = (P[max(0, min(len(P) - 1, i + k))][1] for k in (-1, 0, 1, 2)); return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)
def zt7_batu():
    """Batu kali 80 mL, 60 x 60; tengahnya di (30, 30), tingginya 46."""
    bola(2.55, (0, 0, 0), mat('batu wadah7', '#97918a', .9, benjol=.45, frek=1.8, jarak=.16, ragam=.45, gelap='#6c665f', frek2=.6), (1.06, .98, .92), 72, (.2, .3, .5), goyang=.12, frek=.34); return _selesai(6, 8)

# ---------- 2. botol, bola partikel ----------
def zt7_timbangan():
    """Timbangan dapur digital 230 x 74, tampak depan. Piringnya di y = 13; layar kosong x 80 sampai 150, y 36 sampai 60."""
    X, Z = _xz(230, 74); b = mat('badan timbangan7', '#f4f5f7', .35, lapis=.6); kubus((21.4, 10, 4.1), (0, 0, Z(46.5)), b, .7, seg=6); silinder(9.2, .7, (0, 0, Z(22)), baja('piring timbangan7', '#d6dbe3', .22), .25, seg=128); silinder(3.2, .5, (0, 0, Z(26)), baja('leher timbangan7', '#aeb6c2', .3), .1); [silinder(.8, .5, (X(x), -3.4, Z(72)), mat('kaki timbangan7', '#3a3f4a', .8), .1) for x in (30, 200)]
    kubus((7.8, .3, 3.0), (0, -4.95, Z(48)), mat('bingkai layar7', '#2a303c', .4, lapis=.5), .3); kubus((7.0, .3, 2.4), (0, -5.05, Z(48)), mat('layar7', '#c4e4b9', .3, pijar=.45), .15); [silinder(.62, .3, (X(x), -4.9, Z(48)), mat('tombol7' + w, w, .4, lapis=.4), .1, (pi / 2, 0, 0)) for x, w in ((46, '#2f9d5c'), (184, '#8a92a3'))]
    return _selesai(23, 6, (0, 0, 0))
def zt7_botol():
    """Botol air tertutup 80 x 200. Badannya x 8 sampai 72, alasnya di y = 194."""
    X, Z = _xz(80, 200); induk(_botol_air(.80), (0, 0, Z(194)), (0, 0, 0), 4.05); return _selesai(20, 0)
WARNA_BOLA = ('#2f7fe0', '#e2483d', '#f4f6fa', '#4a4f5c', '#35a35f', '#f2b632', '#ee8a24', '#8a5fd0')
def zt7_bola():
    """Delapan bola partikel, sel 40 x 40, garis tengahnya 34: biru, merah, putih, abu tua, hijau, kuning, jingga, ungu."""
    [bola(1.7, (x, 0, 0), mat('partikel' + w, w, .28, lapis=.8), seg=64) for x, w in zip(_kotak_sel(8, 4), WARNA_BOLA)]; return _selesai(32, 0)

# ---------- 3. pemanas dan sembilan zat ----------
def zt7_kompor():
    """Panci kaca di tungku, 170 x 160. Bagian dalam pancinya x 33 sampai 137, y 34 sampai 104. Nyala apinya diletakkan di y 118 sampai 134."""
    X, Z = _xz(170, 160); k = _kc7('kaca panci alat7'); R = 5.2; t = .28; bubut([(0, Z(104) - t), (R - .5, Z(104) - t), (R + t - .1, Z(101)), (R + t, Z(97)), (R + t, Z(34)), (R, Z(34)), (R, Z(97)), (R - .15, Z(102)), (R - .55, Z(104)), (0, Z(104))], k, seg=128, sudut=50); b = baja('bibir panci7', '#c8ced8', .22); bubut([(R - .05, Z(36)), (R + t + .16, Z(36)), (R + t + .16, Z(30)), (R - .05, Z(30)), (R - .05, Z(36))], b, seg=128)
    p = mat('pegangan panci alat7', '#2b313d', .5, lapis=.3); [pipa([(s * (R + .3), 0, Z(48)), (s * (R + 1.9), 0, Z(46)), (s * (R + 1.9), 0, Z(58)), (s * (R + .3), 0, Z(58))], .34, p) for s in (-1, 1)]
    h = mat('besi tungku7', '#2f343f', .5, logam=.4); kubus((14.6, .8, .6), (0, 0, Z(111)), h, .15); [kubus((.7, .9, 4.0), (s * 6.9, 0, Z(130)), h, .15) for s in (-1, 1)]; [kubus((.5, .7, .9), (x, 0, Z(107.5)), h, .1) for x in (-4.2, 4.2)]; bubut([(0, Z(152)), (3.2, Z(152)), (3.4, Z(150)), (3.4, Z(140)), (2.7, Z(135)), (0, Z(135))], mat('kepala kompor7', '#8d95a4', .35, logam=1), seg=96); kubus((16.4, 7, .9), (0, 0, Z(154)), mat('alas tungku7', '#d9493a', .3, lapis=.7), .3); return _selesai(17, 0)
def zt7_api():
    """Nyala kompor, dua sel 100 x 26: kiri api kecil, kanan api besar. Pangkalnya di y = 24."""
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]; a = _acak(4); luar, dalam = nyala_bahan('api luar7', '#1f63ff', 1.3, 1, .8, w2='#5fb0ff'), nyala_bahan('api dalam7', '#a9e2ff', 1.8, 1, .8)
    for x0, n, h in ((-5, 7, .95), (5, 9, 2.0)):
        for i in range(n): x = x0 - 3.1 + 6.2 * i / (n - 1); t = h * a.uniform(.88, 1.1); bubut(lidah(t, .34 if h > 1 else .24), luar, (x, 0, -1.1), seg=32, sudut=0); bubut(lidah(t * .45, .18), dalam, (x, -.5, -1.05), seg=24, sudut=0)
    return _selesai(20, 0, (0, 0, 0), .2)
def zt7_es():
    """Sebutir es batu, 40 x 40."""
    kubus((2.7, 2.7, 2.7), (0, 0, 0), mat('es alat7', '#d3eefb', .06, lapis=1, alfa=.72, pijar=.10), .45, (.25, .35, .3), 6); kubus((1.5, 1.5, 1.5), (0, 0, 0), mat('keruh es7', '#ffffff', .9, alfa=.6, pijar=.2), .4, (.25, .35, .3), 5); return _selesai(4, 0)
ZAT7 = (('air', '#bfe6f8', '#4fa8e0'), ('galium', '#c9ced9', '#b9c0cd'), ('raksa', '#c3c8d2', '#cdd3dc'), ('timah', '#d8dade', '#ccd0d6'), ('aluminium', '#e3e6ea', '#d8dce2'), ('emas', '#ffc83d', '#ffbf2a'), ('besi', '#7d828d', '#ff9a3a'), ('oksigen', '#a9cdf5', '#8fbdf0'), ('nitrogen', '#dfe6f2', '#c6d3ea'))
def zt7_wujud():
    """Sembilan zat dalam tiga wujud. Sel 80 x 50: kolom padat, cair, gas; baris air, galium, raksa, timah, aluminium, emas, besi, oksigen, nitrogen. Alas benda padat dan genangannya di y = 44 di selnya."""
    a = _acak(7)
    for i, (n, w, c) in enumerate(ZAT7):
        z = 20 - 5 * i; logam = i not in (0, 7, 8); m = mat('padat7' + n, w, .28 if logam else .12, logam=1 if logam else 0, lapis=.3 if logam else .8, benjol=.08, frek=6); mc = mat('cair7' + n, c, .06, logam=1 if logam and i != 6 else 0, lapis=.9, pijar=.9 if i == 6 else .25 if i in (4, 5) else 0)
        kubus((3.6, 2.4, 2.1), (-8, 0, z - .85), m, .30, (0, 0, .32), 5)
        bubut([(0, 0)] + [(2.9 * sin(q), .62 * max(0, cos(q)) ** .6) for q in [pi / 2 * k / 20 for k in range(20, -1, -1)]], mc, (0, 0, z - 1.9), seg=96, sudut=60).scale = (1, .8, 1); [bola(.42, (x, -.4, z - 1.72), mc, (1, 1, .62), 28) for x in (-3.35, 3.3)]
        g = asap_bahan('gas7' + n, campur(c, '#8fa3c8', .25) if logam and i != 5 else c, .55, 1.1)
        for k in range(9): t = 2 * k / 8 - 1; o = bola((.75 + .75 * (1 - t * t)) * a.uniform(.85, 1.1), (8 + 2.3 * t, a.uniform(-.3, .3), z + a.uniform(-.35, .45)), g, seg=28, goyang=.2); o.visible_shadow = False
    return _selesai(45, 6)

# ---------- 4. mengukur massa jenis dan memotong cokelat ----------
def zt7_gelas_ukur():
    """Gelas ukur 80 x 220. Rongganya x 18 sampai 62; 0 mL di y = 196, 4 satuan SVG = 1 mL, 40 mL di y = 36."""
    X, Z = _xz(80, 220); r = 2.2; t = .25; bubut([(0, Z(199)), (r + t, Z(199)), (r + t, Z(20)), (r + .62, Z(14)), (r + .40, Z(13)), (r, Z(20)), (r, Z(196)), (0, Z(196))], _kc7(), seg=128, sudut=50); bubut([(0, Z(216)), (3.7, Z(216)), (3.85, Z(214)), (3.7, Z(210)), (2.9, Z(204)), (2.5, Z(198.5)), (0, Z(198.5))], mat('kaki gelas ukur7', '#3f7fb0', .3, lapis=.7), seg=96, sudut=40); return _selesai(22, 0)
def zt7_keping():
    """Lima benda logam, sel 70 x 50, tengahnya di tengah sel: keping emas kecil, keping kuning lebih besar, balok perak muda, cincin perak, mur besi."""
    X = _kotak_sel(5, 7); e = mat('emas alat7', '#ffc83d', .20, logam=1, benjol=.02, frek=30)
    for x, u in ((X[0], (3.4, 2.1, 1.35)), (X[1], (4.0, 2.5, 1.65))):
        with Kumpul() as g: kubus(u, (0, 0, 0), e, .22, seg=6); kubus((u[0] - .8, .05, u[2] - .55), (0, -u[1] / 2, 0), mat('bidang emas alat7', '#f0b02c', .36, logam=1), .08)
        induk(g.isi, (x, 0, 0), (.12, 0, .35))
    kubus((3.9, 2.8, 2.6), (X[2], 0, 0), mat('aluminium alat7', '#dfe3e8', .30, logam=1, benjol=.05, frek=40), .18, (.12, 0, .4), 5)
    b = baja('perak alat7', '#eceff4', .12)
    with Kumpul() as g: bubut([(1.55, -.55), (2.0, -.62), (2.15, 0), (2.0, .62), (1.55, .55), (1.48, 0), (1.55, -.55)], b, seg=96, sudut=60)
    induk(g.isi, (X[3], 0, 0), (pi / 2 - .5, .15, 0)); m = baja('besi alat7', '#6f7580', .38); P = [(2.1 * cos(pi / 3 * i + .1), 2.1 * sin(pi / 3 * i + .1)) for i in range(6)]; L = [(1.05 * cos(2 * pi * i / 40), 1.05 * sin(2 * pi * i / 40)) for i in range(40)]; lempeng(P, 1.7, m, (X[4], 0, 0), (pi / 2 - .55, 0, .25), (L,), tumpul=.12); return _selesai(35, 8)
def zt7_cokelat():
    """Cokelat batang 4 x 2 petak, 220 x 116; petaknya 50 x 50, mulai di (10, 8)."""
    m = _mc(); kubus((20.4, 10.4, .8), (0, 0, 0), m, .25)
    for i in range(4):
        for j in (0, 1): kubus((4.55, 4.55, 1.3), (-7.5 + 5 * i, -2.5 + 5 * j, .55), m, .42, seg=5); kubus((3.0, 3.0, .12), (-7.5 + 5 * i, -2.5 + 5 * j, 1.20), mat('petak cokelat7', '#4a2413', .34, lapis=.5), .05)
    return _selesai(22, 90)

# ---------- 5. kolam dan lapisan cairan ----------
def zt7_akuarium():
    """Akuarium kaca 360 x 210. Bagian dalamnya x 18 sampai 342, y 24 sampai 192."""
    X, Z = _xz(360, 210); k = _kc7('kaca akuarium7'); t = .5
    for u, p in (((t, 9, 17.2), (X(15.5), 0, Z(106))), ((t, 9, 17.2), (X(344.5), 0, Z(106))), ((33.4, 9, t), (0, 0, Z(194.5)))): kubus(u, p, k, .12)
    r = mat('rangka akuarium7', '#26386f', .4, lapis=.5); kubus((34.2, 9.6, 1.0), (0, 0, Z(202)), r, .2); kubus((34.0, .5, .55), (0, -4.6, Z(20)), r, .12); [kubus((.55, 9.6, .55), (X(x), 0, Z(20)), r, .12) for x in (13, 347)]; return _selesai(36, 0)
def zt7_benda_kolam():
    """Enam benda untuk kolam, sel 70 x 70: gabus, kayu jati, es, kentang, aluminium, besi. Selain kentang, muka depannya persegi panjang 50 x 46 di x 10 sampai 60, y 12 sampai 58."""
    X = _kotak_sel(6, 7); u = (5, 3.2, 4.6); kubus(u, (X[0], 0, 0), mat('gabus7', '#dcb078', .95, benjol=.9, frek=14, ragam=.5, gelap='#a8783f', frek2=6), .3, seg=5); kubus(u, (X[1], 0, 0), kayu('jati7', '#a8703a', '#6d4320', 1.6, 'X', .5, .2), .22, seg=5)
    kubus(u, (X[2], 0, 0), mat('es kolam7', '#d3eefb', .06, lapis=1, alfa=.78, pijar=.10), .5, seg=6); kubus((3.0, 1.6, 2.6), (X[2], 0, 0), mat('keruh es7', '#ffffff', .9, alfa=.6, pijar=.2), .5, seg=5); bola(2.5, (X[3], 0, 0), mat('kentang7', '#cfa35c', .75, benjol=.4, frek=9, jarak=.03, ragam=.4, gelap='#a87a3a', frek2=3), (1.15, .85, .84), 72, (0, .15, 0), goyang=.07, frek=.5); [bola(.16, (X[3] + a, -1.95 + b, c), mat('mata kentang7', '#8a6230', .9), (1.4, .6, .8), 16) for a, b, c in ((-1.3, .25, .6), (.6, -.05, -.7), (1.5, .4, .7), (-.2, 0, 1.0))]
    kubus(u, (X[4], 0, 0), mat('aluminium alat7', '#dfe3e8', .30, logam=1, benjol=.05, frek=40), .2, seg=5); kubus(u, (X[5], 0, 0), mat('besi kolam7', '#6d7480', .42, logam=.9, benjol=.15, frek=18), .2, seg=5); return _selesai(42, 0)
def zt7_tabung_lapis():
    """Gelas tinggi 120 x 290. Rongganya x 18 sampai 102, y 20 sampai 272."""
    X, Z = _xz(120, 290); r = 4.2; t = .32; bubut([(0, Z(276)), (r + t, Z(276)), (r + t, Z(22)), (r + .5, Z(14)), (r + .2, Z(13)), (r, Z(20)), (r, Z(272)), (0, Z(272))], _kc7(), seg=128, sudut=50); bubut([(0, Z(286)), (5.4, Z(286)), (5.55, Z(284)), (5.3, Z(280)), (4.6, Z(276)), (0, Z(276))], _kc7(), seg=128, sudut=40); return _selesai(29, 0)
def zt7_botol_cairan():
    """Lima botol, sel 60 x 100, alasnya di y = 94: madu, sirup merah, air, minyak goreng, alkohol (berlabel api)."""
    X = _kotak_sel(5, 6); z = -4.4; k = _kc7('kaca botol alat7')
    bubut([(0, 0), (2.1, 0), (2.35, .25), (2.35, 4.4), (1.9, 5.1), (1.9, 5.6), (0, 5.6)], cairan('madu7', '#d98a12', .95, .05), (X[0], 0, z), seg=80, sudut=50); bubut([(0, 0), (2.1, 0), (2.2, .1), (2.2, 1.3), (0, 1.4)], mat('tutup madu7', '#f2d24a', .5, lapis=.3), (X[0], 0, z + 5.5), seg=80); kubus((2.6, .1, 2.0), (X[0], -2.33, z + 2.3), mat('label alat7', '#fdf6e2', .6), .04); bola(.55, (X[0], -2.4, z + 2.3), mat('sarang7', '#e8a01e', .5), (1, .2, 1), 6)
    S = [(0, 0), (1.45, 0), (1.6, .2), (1.6, 4.6), (1.1, 5.7), (.62, 6.4), (.62, 7.6), (0, 7.6)]; bubut(S, cairan('sirup7', '#c8202f', .93, .05), (X[1], 0, z), seg=80, sudut=50); silinder(.75, .9, (X[1], 0, z + 7.5), mat('tutup sirup7', '#f4f4ef', .4, lapis=.4), .12); bubut([(1.62, 1.3), (1.66, 1.3), (1.66, 3.6), (1.62, 3.6), (1.62, 1.3)], mat('label alat7', '#fdf6e2', .6), (X[1], 0, z), seg=80)
    induk(_botol_air(.86), (X[2], 0, z), (0, 0, 0), 1.86); bubut(S, cairan('minyak alat7', '#f2c02a', .82, .05), (X[3], 0, z), seg=80, sudut=50); silinder(.75, .9, (X[3], 0, z + 7.5), mat('tutup minyak alat7', '#2f9d5c', .4, lapis=.4), .12)
    bubut([(0, 0), (1.55, 0), (1.7, .2), (1.7, 5.2), (1.2, 6.1), (.7, 6.4), (.7, 7.2), (0, 7.2)], cairan('alkohol7', '#8f7ae0', .55, .05), (X[4], 0, z), seg=80, sudut=50); silinder(.85, .95, (X[4], 0, z + 7.1), mat('tutup alkohol7', '#2b303a', .45, lapis=.4), .12); kubus((1.5, .08, 1.5), (X[4], -1.68, z + 3.0), mat('tanda api7', '#f08a24', .5), .03, (0, pi / 4, 0)); bubut([(0, 0), (.30, .12), (.42, .42), (.24, .85), (0, 1.15)], mat('lidah tanda7', '#17223c', .6), (X[4], -1.75, z + 2.45), seg=24).scale = (1, .12, 1); return _selesai(30, 4)
def zt7_benda_lapis():
    """Empat benda kecil, sel 40 x 40: baut besi, dadu kentang, butir plastik biru, gabus."""
    X = _kotak_sel(4, 4); b = baja('baut7', '#8a919d', .3)
    with Kumpul() as g: lempeng([(1.15 * cos(pi / 3 * i), 1.15 * sin(pi / 3 * i)) for i in range(6)], .8, b, (0, 0, 0), tumpul=.1); silinder(.55, 2.2, (0, 0, .3), b, .08); [bubut([(.52, 0), (.66, .07), (.52, .14)], b, (0, 0, .7 + .27 * i), seg=40) for i in range(6)]
    induk(g.isi, (X[0] - .55, 0, -.7), (.35, .85, 0)); kubus((2.2, 2.2, 2.2), (X[1], 0, 0), mat('dadu kentang7', '#f3df9f', .55, benjol=.12, frek=18, sss=.2), .2, (.25, .3, .5), 5); bola(1.25, (X[2], 0, 0), mat('plastik7', '#2f62d9', .25, lapis=.8), seg=48); silinder(1.1, 2.1, (X[3], 0, -1.05), mat('gabus7', '#dcb078', .95, benjol=.9, frek=14, ragam=.5, gelap='#a8783f', frek2=6), .15, (.2, .25, 0)); return _selesai(16, 6)

# ---------- 6. enam peristiwa, gelas kimia, dan bahan percobaan ----------
def _sel_xz(n, m, w, h): return [((i - (n - 1) / 2) * w, ((m - 1) / 2 - j) * h) for j in range(m) for i in range(n)]     # pusat sel dari kiri atas, baris demi baris
def zt7_peristiwa():
    """Enam peristiwa, sel 160 x 110, 3 x 2. Atas: uap mengembun di tutup panci, gula larut di teh, cokelat meleleh. Bawah: api kompor, pagar berkarat, kembang api."""
    S = _sel_xz(3, 2, 16, 11); a = _acak(5); k = _kc7()
    # 1. tutup panci kaca berembun di atas panci
    x, z = S[0]
    with Kumpul() as g:
        r = 4.3; bubut([(0, 0), (r - .2, 0), (r, .25), (r, 3.0), (r + .25, 3.15), (r - .05, 3.15), (r - .25, 2.95), (0, 2.4)], mat('panci embun7', '#d9493a', .22, lapis=.9), (0, 0, -5.0), seg=96, sudut=50); [pipa([(s * r, 0, -2.6), (s * (r + 1.2), 0, -2.5), (s * (r + 1.2), 0, -3.2), (s * r, 0, -3.2)], .25, mat('pegangan panci alat7', '#2b313d', .5, lapis=.3)) for s in (-1, 1)]
        with Kumpul() as h:
            R = [(4.35 * sin(q), 1.75 * cos(q)) for q in [pi / 2 * i / 20 for i in range(21)]]; bubut([(p + .02, q) for p, q in R] + [(max(0, p - .14), q - .13 if q > .13 else 0) for p, q in R[::-1]], k, seg=96, sudut=50); bubut([(4.25, -.15), (4.6, -.15), (4.6, .15), (4.25, .15), (4.25, -.15)], baja('bibir panci7', '#c8ced8', .22), seg=96); bola(.5, (0, 0, 2.15), mat('pegangan panci alat7', '#2b313d', .5, lapis=.3)); silinder(.2, .4, (0, 0, 1.7), baja('bibir panci7', '#c8ced8', .22), .04)
            t = mat('tetes7', '#7cc7ee', .04, lapis=1, alfa=.9, pijar=.15)
            for i in range(70): q, w = a.uniform(-pi, 0), a.uniform(.25, 1.0); p = pi / 2 * w; bola(a.uniform(.10, .22), (4.35 * sin(p) * cos(q), 4.35 * sin(p) * sin(q), 1.75 * cos(p) + .02), t, (1, 1, .8), 12)
        induk(h.isi, (-.2, 0, 1.0), (0, -.42, 0)); [_uap(d, .5, -2.0, 1.7, 3.6, .8, i + 2) for i, d in enumerate((-1.6, .6, 2.4))]
    induk(g.isi, (x, 0, z - .1), (0, 0, 0), .88)
    # 2. gula di teh
    x, z = S[1]
    with Kumpul() as g:
        bubut([(0, 0), (2.4, 0), (2.7, .4), (3.1, 6.2), (2.9, 6.2), (2.5, .55), (0, .35)], k, (0, 0, -5), seg=96, sudut=50); bubut([(0, .37), (2.48, .55), (2.82, 4.7), (0, 4.7)], cairan('teh7', '#c06a1e', .72, .04), (0, 0, -5), seg=96, sudut=50); pipa([(2.75, 0, -.3), (4.3, 0, -.5), (4.4, 0, -2.6), (2.6, 0, -3.2)], .28, k)
        g_ = mat('gula7', '#fdfdf8', .7, benjol=.6, frek=30, sss=.2); [kubus((.95, .95, .95), (p, -.2, q), g_, .12, (a.uniform(-.5, .5), a.uniform(-.5, .5), a.uniform(-.5, .5)), 4) for p, q in ((-.9, 3.6), (.5, 2.6), (-.2, -.9))]; _butiran([(-.2 + a.gauss(0, .8), -.3 + a.gauss(0, .4), -2.6 + a.gauss(0, 1.0), a.uniform(.06, .12)) for _ in range(50)], g_)
        b = baja('sendok teh7', '#d3d8e0', .2); pipa([(1.2, .3, -3.6), (2.3, .3, .8), (3.3, .3, 4.6)], .16, b); bola(.55, (1.1, .3, -4.0), b, (1, .4, 1.4), 24)
    induk(g.isi, (x, 0, z), (0, 0, 0), .86)
    # 3. cokelat meleleh di mangkuk kecil
    x, z = S[2]; m = _mc(); lg = mat('cokelat leleh7', '#4c2411', .08, lapis=1)
    with Kumpul() as g:
        bubut([(0, 0), (2.2, 0), (2.4, .25), (3.6, 1.0), (4.6, 2.5), (4.75, 2.6), (4.5, 2.62), (3.4, 1.35), (0, .9)], _keramik('#f0ead9'), (0, 0, -4.4), seg=96, sudut=50); bubut([(0, 1.0), (3.9, 1.95), (3.6, 2.15), (0, 2.25)], lg, (0, 0, -4.4), seg=96, sudut=70)
        for p, r_ in ((-1.6, -.5), (1.5, .35), (.1, -.05)): kubus((2.3, 1.6, 1.2), (p, -.3, -1.7 if p != .1 else -.6), m, .38, (.1, r_, .3), 5)
        [bubut([(0, -.3), (.32, 0), (.22, .5), (.06, 1.1), (0, 1.2)], lg, (p, -1.2, q), seg=24) for p, q in ((-2.5, -2.6), (2.4, -2.5))]
    induk(g.isi, (x, 0, z + .5))
    # 4. api kompor
    x, z = S[3]
    with Kumpul() as g:
        bubut([(0, 0), (4.4, 0), (4.5, .2), (4.5, .5), (3.4, .8), (3.4, 1.7), (3.1, 2.0), (0, 2.0)], mat('kepala kompor7', '#8d95a4', .35, logam=1), (0, 0, -4.8), seg=96, sudut=40); a2 = _acak(3); lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]
        for i in range(18): q = pi * i / 17 + pi; t = a2.uniform(2.6, 3.4); X, Y = 3.3 * cos(q), 3.3 * sin(q); bubut(lidah(t, .5), nyala_bahan('api luar7', '#1f63ff', 1.3, 1, .8, w2='#5fb0ff'), (X, Y, -3.2), seg=28, sudut=0).rotation_euler = (0, .22 * cos(q), 0); bubut(lidah(1.3, .26), nyala_bahan('api dalam7', '#a9e2ff', 1.8, 1, .8), (X, Y - .3, -3.15), seg=20, sudut=0)
        h = mat('besi tungku7', '#2f343f', .5, logam=.4); [kubus((.55, .55, 4.6), (s * 5.4, 0, -2.9), h, .12) for s in (-1, 1)]; [kubus((3.0, .55, .55), (s * 4.0, 0, -.45), h, .12) for s in (-1, 1)]
    induk(g.isi, (x, 0, z + .8), (0, 0, 0), .95)
    # 5. pagar besi yang berkarat
    x, z = S[4]; c = mat('cat pagar7', '#2f8f8a', .45, lapis=.3, ragam=.95, gelap='#9a4a1c', frek=3, frek2=1.1); kr = mat('karat7', '#a3501e', .95, benjol=1, frek=9, ragam=.7, gelap='#6e3010')
    with Kumpul() as g:
        [antara((p, 0, -4.7), (p, 0, 3.4), .34, c) for p in (-5.2, -2.6, 0, 2.6, 5.2)]; [bubut([(0, 0), (.62, .3), (.45, .9), (0, 1.8)], c, (p, 0, 3.3), seg=32) for p in (-5.2, -2.6, 0, 2.6, 5.2)]; [kubus((12.4, .5, .62), (0, -.1, q), c, .1) for q in (-3.2, 1.9)]
        for p, q, r in ((-5.2, -3.2, .72), (0, 1.9, .70), (2.6, -3.2, .78), (2.6, -.6, .46), (-2.6, -1.4, .48), (5.2, 1.9, .66), (-2.6, 1.9, .5)): bola(r, (p, -.08, q), kr, (1.05, .72, 1.1), 28, goyang=.25, frek=3)
    induk(g.isi, (x, 0, z + .3), (0, 0, 0), .98)
    # 6. kembang api tangan
    x, z = S[5]; pj, p2 = pijar('percik7', '#ffc45c', 5), pijar('percik inti7', '#fff3d2', 14); kubus((13.6, .3, 10.4), (x, 3.0, z), mat('malam7', '#16224a', .9), 1.2, seg=8)
    with Kumpul() as g:
        antara((3.6, 0, -4.9), (.4, 0, .1), .10, baja('kawat kembang7', '#8a919d', .4)); antara((1.75, 0, -2.0), (.4, 0, .1), .24, mat('bubuk kembang7', '#5c616d', .9, benjol=.6, frek=20)); bola(.55, (.3, 0, .3), p2, seg=24)
        for i in range(60): q = 2 * pi * i / 60 + a.uniform(-.05, .05); l = a.uniform(1.6, 4.6); w = a.uniform(-.8, .8); d = V((cos(q), 0, sin(q))); e = V((.3, 0, .3)) + d * l; antara(tuple(V((.3, w * .2, .3)) + d * .5), tuple(e), .055, pj, .012, seg=8); [antara(tuple(e), tuple(e + V((cos(q + s), 0, sin(q + s))) * .55), .03, pj, .008, seg=6) for s in (-.6, 0, .6)] if i % 2 else None
    induk(g.isi, (x - .3, 0, z + .3), (0, 0, 0), .88); return _selesai(48, 4)
def zt7_gelas_kimia():
    """Gelas kimia 140 x 150. Bagian dalamnya x 17 sampai 123, dasar y = 138, mulut y = 16."""
    X, Z = _xz(140, 150); r = 5.3; t = .28; bubut([(0, Z(141)), (r - .5, Z(141)), (r + t - .1, Z(138.5)), (r + t, Z(134)), (r + t, Z(20)), (r + .62, Z(13)), (r + .38, Z(12)), (r, Z(19)), (r, Z(133)), (r - .25, Z(136.5)), (r - .7, Z(138)), (0, Z(138))], _kc7(), seg=128, sudut=50); w = mat('skala gelas7', '#ffffff', .6, pijar=.3); [kubus((1.5 if i % 2 else 1.0, .04, .13), (X(38 + (3 if i % 2 else 0)), -r + .55, Z(118 - 15 * i)), w, 0) for i in range(6)]; return _selesai(15, 0)
def _pisang_belah(cokelat):
    """Dua potong pisang yang dibelah; penampangnya segar atau sudah kecokelatan."""
    d = mat('daging pisang' + str(cokelat), '#f7e9b8' if not cokelat else '#b98a4e', .6, sss=.2, ragam=.2 if not cokelat else .7, gelap='#eedb9a' if not cokelat else '#7d5327', frek=6, frek2=3); k = mat('kulit pisang7', '#f2c52e', .45, lapis=.3, ragam=.2, gelap='#d9a522'); b = mat('biji pisang7', '#8a6a3a' if not cokelat else '#4f3318', .8)
    for i in range(2):
        with Kumpul() as g: silinder(1.45, 1.1, (0, 0, 0), k, .18, seg=48); silinder(1.24, .06, (0, 0, 1.08), d, .02, seg=48); [bola(.12, (.42 * cos(q), .42 * sin(q), 1.15), b, (1.3, .8, .4), 12, (0, 0, q)) for q in (.5, 2.6, 4.7)]
        induk(g.isi, (-1.75 + 3.4 * i, -.2 * i, -1.2 + .1 * i), (.95, 0, .2 - .4 * i))
def zt7_bahan():
    """Enam bahan, sel 80 x 60: cangkang telur, jeruk nipis belah, bongkahan kapur tohor, pisang baru dibelah, pisang yang sudah kecokelatan, botol sirup merah."""
    X = _kotak_sel(6, 8); a = _acak(6); c, d = mat('cangkang7', '#d9a679', .7, benjol=.15, frek=30), mat('dalam cangkang7', '#fbf6ea', .8)
    for p, y, q, r, b in ((-1.7, 0, -.6, (2.5, .3, .4), 1), (1.4, .4, -.5, (2.8, -.4, 1.6), 2), (.1, -1.2, -1.3, (.5, .4, 2.4), 3)):
        w = [_acak(b).uniform(-.12, .12) for _ in range(9)]
        def f(i, j, k=1.0, w=w): t = 2 * pi * i; u = (1.25 + w[int(i * 8)] * 1.0 + .10 * sin(9 * t)) * j; return 1.9 * k * sin(u) * cos(t), 1.9 * k * sin(u) * sin(t), 2.2 * k * cos(u)
        with Kumpul() as g: lembar(f, 60, 20, c); lembar(lambda i, j: f(i, j, .95), 60, 20, d)
        induk(g.isi, (X[0] + p, y, q), r, .92)
    _nipis((X[1] - 1.3, 0, -.4), 1.9, (1.15, 0, -.2), True); _nipis((X[1] + 1.9, .8, -.5), 1.8, (0, .1, .5)); kt = mat('kapur tohor7', '#f3f2ec', .95, benjol=.7, frek=7, ragam=.15, gelap='#dcdad0')
    [bola(r, (X[2] + p, y, q), kt, (1.2, 1, .85), 32, (r, p, q), goyang=.3, frek=1.6) for p, y, q, r in ((-1.8, 0, -1.2, 1.35), (.7, -.4, -1.3, 1.25), (2.5, .3, -1.6, .95), (-.4, .5, .3, 1.15), (1.6, .2, .1, .8))]
    for i in (0, 1):
        with Kumpul() as g: _pisang_belah(bool(i))
        induk(g.isi, (X[3 + i], 0, 0), (0, 0, 0), 1.05)
    S = [(0, 0), (1.25, 0), (1.4, .2), (1.4, 3.1), (.95, 3.9), (.52, 4.4), (.52, 5.1), (0, 5.1)]; bubut(S, cairan('sirup7', '#c8202f', .93, .05), (X[5], 0, -2.8), seg=80, sudut=50); silinder(.64, .7, (X[5], 0, 2.2), mat('tutup sirup7', '#f4f4ef', .4, lapis=.4), .1); bubut([(1.42, .9), (1.46, .9), (1.46, 2.5), (1.42, 2.5), (1.42, .9)], mat('label alat7', '#fdf6e2', .6), (X[5], 0, -2.8), seg=80); return _selesai(48, 6)

# ---------- 7. voltameter Hofmann ----------
def zt7_hofmann():
    """Voltameter Hofmann 240 x 280. Tabung kiri berpusat di x = 75 dan kanan x = 165, jari-jari dalamnya 13, gas berkumpul dari y = 44 ke bawah; elektrodenya y 196 sampai 212. Tabung tengah x = 120 berujung corong di y 16 sampai 54. Baterainya di alas, y 236 sampai 266."""
    X, Z = _xz(240, 280); k = _kc7(); r, t = 1.3, .24
    for x in (75, 165):
        bubut([(r, Z(214)), (r, Z(46)), (r * .5, Z(40)), (.28, Z(37)), (.28, Z(20)), (.28 + .2, Z(20)), (.48, Z(38)), (r * .5 + .2, Z(41.5)), (r + t, Z(47)), (r + t, Z(214)), (r, Z(214))], k, (X(x), 0, 0), seg=96, sudut=50); antara((X(x) - 1.0, 0, Z(30)), (X(x) + 1.0, 0, Z(30)), .34, mat('keran7', '#d9493a', .4, lapis=.4)); kubus((.9, .3, .5), (X(x) + 1.4, 0, Z(30)), mat('keran7', '#d9493a', .4, lapis=.4), .1); bubut([(0, Z(224)), (r + .5, Z(224)), (r + .5, Z(213)), (r + .1, Z(210)), (0, Z(210))], mat('sumbat elektrode7', '#2b303a', .55, lapis=.2), (X(x), 0, 0), seg=64); kubus((1.15, .12, 1.5), (X(x), 0, Z(203)), baja('platina7', '#dfe3ea', .2), .03)
    antara((X(86), 0, Z(190)), (X(154), 0, Z(190)), .62, k); bubut([(.42, Z(188)), (.42, Z(66)), (2.2, Z(48)), (2.5, Z(30)), (2.5, Z(16)), (2.74, Z(16)), (2.74, Z(31)), (2.42, Z(50)), (.66, Z(68)), (.66, Z(188)), (.42, Z(188))], k, (0, 0, 0), seg=96, sudut=50)
    w = kayu('alas voltameter7', '#c98f55', '#94602f', .8, 'X', .5, .3); kubus((22, 8, 1.0), (0, 0, Z(272)), w, .25); [kubus((.8, .8, 20.4), (X(x), 1.9, Z(165)), baja('tiang7', '#aeb6c4', .3), .2) for x in (34, 206)]; kubus((18.0, .6, .8), (0, 1.9, Z(118)), baja('tiang7', '#aeb6c4', .3), .15)
    b = mat('baterai7', '#2b303a', .4, lapis=.4); antara((X(92), -1.2, Z(252)), (X(140), -1.2, Z(252)), 1.35, b, tumpul=.15); antara((X(140), -1.2, Z(252)), (X(149), -1.2, Z(252)), 1.36, mat('kuningan baterai7', '#e0a63c', .3, logam=.8), tumpul=.12); antara((X(148), -1.2, Z(252)), (X(152), -1.2, Z(252)), .45, baja('kutub7', '#d3d8e0', .2))
    for x, c, q in ((75, '#2b303a', 92), (165, '#d9302c', 152)): pipa([(X(x), 0, Z(222)), (X(x), -.6, Z(236)), (X(x + (6 if x < 120 else -4)), -1.2, Z(250)), (X(q), -1.2, Z(252))], .22, mat('kabel7' + c, c, .5, lapis=.3))
    return _selesai(28, 0)

# ---------- 8. rak tabung dan pipet ----------
def zt7_rak():
    """Rak lima tabung reaksi 360 x 170. Pusat tabungnya x = 40, 110, 180, 250, 320; jari-jari dalam 14; mulut y = 12, dasar dalam y = 146."""
    X, Z = _xz(360, 170); k = _kc7('kaca tabung alat7'); w = kayu('rak tabung alat7', '#d9a86a', '#b07c42', .7, 'X', .5, .25); r, t = 1.4, .22; Q = [pi / 2 * i / 12 for i in range(13)]
    for x in (40, 110, 180, 250, 320): bubut([((r + t) * sin(q), Z(132) - (r + t) * cos(q)) for q in Q] + [(r + t, Z(18)), (r + .5, Z(12)), (r + .28, Z(11)), (r, Z(17))] + [(r * sin(q), Z(132) - r * cos(q)) for q in Q[::-1]], k, (X(x), 0, 0), seg=96, sudut=50)
    kubus((35.2, 6.4, 1.3), (0, 0, Z(160)), w, .2); [kubus((1.2, 5.6, 13.0), (X(x), 0, Z(94)), w, .2) for x in (9, 351)]; kubus((34.0, .7, 1.5), (0, -2.4, Z(104)), w, .15); kubus((34.0, .7, 1.5), (0, 2.6, Z(60)), w, .15); return _selesai(36, 0)
def zt7_pipet():
    """Pipet tetes 40 x 130; ujungnya di y = 126."""
    X, Z = _xz(40, 130); k = _kc7(); bubut([(.12, Z(126)), (.34, Z(126)), (.55, Z(96)), (1.0, Z(90)), (1.0, Z(38)), (.76, Z(38)), (.76, Z(89)), (.34, Z(95)), (.12, Z(126))], k, seg=64, sudut=50); m = mat('karet pipet7', '#d9493a', .5, lapis=.3); bubut([(0, Z(4))] + [(p, Z(q)) for p, q in ((.55, 4.6), (1.1, 8), (1.35, 15), (1.2, 24), (1.05, 30), (1.25, 33), (1.25, 41), (0, 41))], m, seg=64, sudut=50); return _selesai(13, 0)

# ---------- 9. bejana kromatografi ----------
def zt7_bejana():
    """Bejana kaca bertutup 180 x 260. Bagian dalamnya x 16 sampai 164, y 30 sampai 246. Batang penjepit kertasnya di y = 24."""
    X, Z = _xz(180, 260); r = 7.4; t = .32; bubut([(0, Z(250)), (r - .4, Z(250)), (r + t, Z(246)), (r + t, Z(26)), (r, Z(26)), (r, Z(244)), (r - .3, Z(246)), (0, Z(246))], _kc7(), seg=128, sudut=50); bubut([(0, Z(14)), (r + t + .3, Z(14)), (r + t + .4, Z(16)), (r + t + .4, Z(20)), (r + t + .2, Z(22)), (0, Z(22))], mat('tutup bejana7', '#3f7fb0', .35, lapis=.6), seg=128); antara((-6.4, 0, Z(27)), (6.4, 0, Z(27)), .30, baja('batang bejana7', '#c5cbd6', .25)); silinder(1.2, .7, (0, 0, Z(14)), mat('tutup bejana7', '#3f7fb0', .35, lapis=.6), .2); return _selesai(26, 0)

# ---------- latar diagram (awalan zt7d_) ----------
def zt7d_partikel():
    """Tiga kotak kaca 100 x 100 berisi bola partikel, 360 x 190; pusatnya x = 62, 180, 298 dan alas dalamnya y = 122. Kiri padat, tengah cair, kanan gas."""
    X, Z = _xz(360, 190); k = _kc7('kaca kotak7'); m = mat('partikel7d', '#2f7fe0', .28, lapis=.8); a = _acak(8); R = .78
    for x in (62, 180, 298): [kubus(u, (X(x) + p, q, Z(72) + s), k, .06) for u, p, q, s in (((.18, 6.4, 10.2), -5.1, 0, 0), ((.18, 6.4, 10.2), 5.1, 0, 0), ((10.4, 6.4, .2), 0, 0, -5.1), ((10.2, .18, 10.2), 0, 3.2, 0))]; b = mat('rangka kotak7', '#26386f', .4, lapis=.5); [antara((X(x) + s * 5.1, -3.2, Z(72) - 5.1), (X(x) + s * 5.1, -3.2, Z(72) + 5.1), .10, b) for s in (-1, 1)]; [antara((X(x) - 5.1, -3.2, Z(72) + s * 5.1), (X(x) + 5.1, -3.2, Z(72) + s * 5.1), .10, b) for s in (-1, 1)]
    z0 = Z(72) - 5.0 + R
    for i in range(5):
        for j in range(4):
            for l in range(2): bola(R, (X(62) + (i - 2) * 1.6, -1.2 + 1.6 * l, z0 + 1.6 * j), m, seg=32)
    T = []
    for n in range(60000):
        p = (a.uniform(-4.2, 4.2), a.uniform(-1.9, .6), a.uniform(0, 5.0))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 + (p[2] - q[2]) ** 2 > (1.93 * R) ** 2 for q in T): T.append(p)
        if len(T) == 40: break
    [bola(R, (X(180) + p, q, z0 + s), m, seg=32) for p, q, s in T]
    for p, q, s, u in ((-3.4, -1.0, 1.0, .6), (2.9, .5, 2.2, 2.4), (-1.0, .8, 4.2, 1.2), (3.4, -1.2, 6.6, 3.6), (-3.2, .4, 7.0, 5.4), (.6, -1.4, 7.6, .2), (.4, .2, 1.4, 4.0)): bola(R, (X(298) + p, q, z0 + s), m, seg=32); [antara((X(298) + p - (R + .35 + .0) * cos(u + d), q, z0 + s - (R + .35) * sin(u + d)), (X(298) + p - (R + 1.5) * cos(u + d * .7), q, z0 + s - (R + 1.5) * sin(u + d * .7)), .07, mat('jejak7', '#9fb7dd', .8, alfa=.8), .02) for d in (-.35, .35)]
    return _selesai(36, 1.5)
def zt7d_segitiga():
    """Es (pusat 58; 196), segelas air (302; 190), dan uap (180; 46) untuk segitiga perubahan wujud, 360 x 250."""
    X, Z = _xz(360, 250); es = mat('es alat7', '#d3eefb', .06, lapis=1, alfa=.78, pijar=.10); kr = mat('keruh es7', '#ffffff', .9, alfa=.6, pijar=.2)
    for p, q, y, r in ((-2.1, -1.7, 0, .15), (1.7, -1.75, .6, -.2), (-.2, 1.7, .2, .4)): kubus((3.3, 3.3, 3.3), (X(58) + p, y, Z(196) + q), es, .5, (0, 0, r), 6); kubus((1.8, 1.8, 1.8), (X(58) + p, y, Z(196) + q), kr, .4, (0, 0, r), 5)
    k = _kc7(); bubut([(0, 0), (2.8, 0), (3.0, .3), (3.4, 7.4), (3.16, 7.4), (2.75, .5), (0, .4)], k, (X(302), 0, Z(230)), seg=96, sudut=50); bubut([(0, .42), (2.72, .52), (3.04, 5.6), (0, 5.6)], cairan('air alat7', '#5fb7e6', .72, .03), (X(302), 0, Z(230)), seg=96, sudut=50)
    a = _acak(2); m = asap_bahan('uap7d', '#b9cfee', .80, 1.1)
    for i in range(16): t = a.uniform(-1, 1); o = bola(a.uniform(1.1, 1.9) * (1.15 - .4 * abs(t)), (X(180) + 3.7 * t, a.uniform(-.6, .6), Z(50) + a.uniform(-1.0, 1.5) * (1 - .5 * abs(t))), m, seg=32, goyang=.15); o.visible_shadow = False
    return _selesai(36, 4)
def zt7d_kapal():
    """Potongan kapal baja berongga yang terapung dan balok baja pejal yang tenggelam, 360 x 200, tidak tembus. Permukaan air di y = 92; lambung kapal x 30 sampai 214, dasarnya y = 128; balok bajanya x 262 sampai 312, y 150 sampai 178; dasar laut y = 178."""
    X, Z = _xz(360, 200); kubus((40, .2, 12), (0, 8, Z(92) + 6), mat('langit7d', '#cfe6f7', 1, pijar=.55), 0); kubus((40, .2, 12), (0, 7, Z(92) - 6), mat('laut7d', '#3f93c9', 1, pijar=.30), 0); kubus((40, 3.4, .12), (0, 5.0, Z(92)), mat('muka laut7d', '#7cc4ea', .1, lapis=1, alfa=.75), 0); kubus((40, 14, 3), (0, 0, Z(178) - 1.5), mat('pasir laut7d', '#d9bd86', .95, benjol=.5, frek=5), .05)
    b = mat('baja kapal7d', '#6d7480', .42, logam=.85, benjol=.1, frek=14); c = mat('cat kapal7d', '#c23b30', .4, lapis=.4); L = [(28, 58), (43, 129), (201, 129), (216, 58), (207, 58), (193.5, 120), (50.5, 120), (37, 58)]; profil([(X(x), Z(y)) for x, y in L], 6, b, 0, .06); profil([(X(x), Z(y)) for x, y in ((37, 58), (50.5, 120), (193.5, 120), (207, 58))], .2, mat('udara kapal7d', '#eef4fb', 1, pijar=.35), 3.12, 0); profil([(X(x), Z(y)) for x, y in ((35.0, 92), (42.8, 129.4), (201.2, 129.4), (209.0, 92), (206.6, 92), (199.4, 127.0), (44.6, 127.0), (37.4, 92))], 6.2, c, 0, .03)
    kubus((13.6, 5.6, .35), (X(122), 0, Z(104)), b, .05); W = ('#2f62d9', '#ee8a24', '#2f9d5c', '#d9493a', '#f2b632')
    [kubus((2.9, 4.4, 1.75), (X(70 + 31 * i), 0, Z(94 - 18.5 * j) + .02), mat('peti7d' + W[(i * 2 + j) % 5], W[(i * 2 + j) % 5], .5, lapis=.3), .08) for i in range(4) for j in range(2 if i < 3 else 1)]; kubus((2.6, 4.2, 5.2), (X(188), 0, Z(66)), mat('anjungan7d', '#f7f7f3', .45, lapis=.4), .15); [kubus((.62, .1, .6), (X(180 + 8 * i), -2.15, Z(50)), mat('jendela7d', '#33507a', .2, lapis=1), .04) for i in range(3)]; silinder(.55, 1.6, (X(190), 0, Z(40)), c, .08)
    kubus((5.0, 4, 2.8), (X(287), 0, Z(164)), b, .12); [bola(r, (X(x), -4.5, Z(y)), mat('gelembung7d', '#e6f6ff', .05, lapis=1, alfa=.7), seg=16) for x, y, r in ((284, 142, .22), (292, 130, .30), (286, 116, .24), (294, 104, .34))]
    langit([(-1, '#b9c3cf'), (0, '#ffffff'), (1, '#dfeaf8')], .55); lampu((-10, -30, 18), 9000, 9, '#ffffff', (0, 0, 0)); lampu((18, -22, 6), 2600, 8, '#ffe6c4', (0, 0, 0)); kamera_datar(36, 0); return dict(terang=.05)
def zt7d_ph():
    """Tujuh benda berjajar, 360 x 176, alasnya y = 80: cairan lambung (tabung kecil), jeruk nipis, susu, air, soda kue, sabun, pemutih. Pusatnya x = 30, 80, 130, 180, 230, 280, 330."""
    X, Z = _xz(360, 176); z = Z(80); k = _kc7()
    with Kumpul() as g: bola(1.9, (0, 0, 2.6), mat('lambung7', '#e58a7f', .4, lapis=.5, sss=.3), (.92, .7, 1.15), 48); pipa([(-.5, 0, 4.2), (-.9, 0, 5.6), (-.9, 0, 6.6)], .5, mat('lambung7', '#e58a7f', .4, lapis=.5, sss=.3)); pipa([(1.1, 0, 1.6), (2.0, 0, 1.4), (2.3, 0, .4)], .5, mat('lambung7', '#e58a7f', .4, lapis=.5, sss=.3))
    induk(g.isi, (X(30), 0, z)); _nipis((X(80) - .5, -.3, z + 1.9), 1.9, (1.2, 0, -.15), True); _nipis((X(80) + 1.3, 1.6, z + 1.7), 1.7)
    _kotak_susu((X(130), 0, z), 3.35, .35); bubut([(0, 0), (1.5, 0), (1.65, .2), (1.95, 5.6), (1.78, 5.6), (1.5, .35), (0, .28)], k, (X(180), 0, z), seg=80, sudut=50); bubut([(0, .3), (1.47, .37), (1.70, 4.4), (0, 4.4)], cairan('air alat7', '#5fb7e6', .72, .03), (X(180), 0, z), seg=80, sudut=50)
    with Kumpul() as g: kubus((3.1, 1.9, 4.6), (0, 0, 2.3), mat('kotak soda7', '#f08a24', .55, lapis=.2), .08); kubus((2.5, .05, 1.7), (0, -.96, 2.7), mat('label alat7', '#fdf6e2', .6), .03); _angka('soda', .85, (0, -1.0, 2.72), '#7a3b10')
    induk(g.isi, (X(230), 0, z), (0, 0, .15))
    with Kumpul() as g: kubus((3.9, 2.5, 1.5), (0, 0, .85), mat('sabun7', '#8fd0b0', .35, lapis=.5, sss=.3), .5, seg=8); [bola(r, (p, q, s), mat('busa7', '#fbfdff', .1, lapis=1, alfa=.75), seg=20) for p, q, s, r in ((-1.2, -.9, 1.9, .55), (-.4, -1.0, 2.2, .7), (.5, -.9, 1.95, .5), (1.2, -.6, 2.0, .62), (.1, -.6, 2.9, .5), (-.9, -.4, 2.7, .42))]
    induk(g.isi, (X(280), 0, z), (0, 0, .12)); bubut([(0, 0), (1.6, 0), (1.75, .2), (1.75, 4.2), (1.2, 5.1), (.6, 5.5), (.6, 6.2), (0, 6.2)], mat('pemutih7', '#f5f7fb', .4, lapis=.4), (X(330), 0, z), seg=80, sudut=50); silinder(.78, .95, (X(330), 0, z + 6.0), mat('tutup pemutih7', '#2f62d9', .4, lapis=.4), .12); bubut([(1.77, 1.0), (1.80, 1.0), (1.80, 3.2), (1.77, 3.2), (1.77, 1.0)], mat('label pemutih7', '#2f7fe0', .5), (X(330), 0, z), seg=80); return _selesai(36, 6)
def zt7d_gelas():
    """Tiga gelas: teh jernih, santan, dan kopi tubruk yang ampasnya mengendap, 360 x 206. Pusatnya x = 62, 180, 298; alasnya y = 138; tingginya sampai y = 20."""
    X, Z = _xz(360, 206); k = _kc7()
    for x, m, a in ((62, cairan('teh7', '#c8701e', .62, .03), 0), (180, mat('santan7', '#fff4d8', .45, lapis=.4, pijar=.22), 0), (298, cairan('kopi7', '#3a1f12', .90, .05), 1)):
        p = X(x); bubut([(0, 0), (3.2, 0), (3.45, .3), (4.0, 11.8), (3.76, 11.8), (3.2, .5), (0, .4)], k, (p, 0, Z(138)), seg=128, sudut=50); h = 9.6; r = lambda q: 3.16 + .56 * (q - .5) / 11.3; bubut([(0, .42), (r(.5), .5), (r(h), h), (0, h)], m, (p, 0, Z(138)), seg=128, sudut=50)
        if a: bubut([(0, .43), (r(.5) + .02, .5), (r(2.4) + .02, 2.2), (r(2.4) * .7, 2.45), (0, 2.6)], mat('ampas kopi7', '#1c0f08', .95, benjol=1, frek=16, jarak=.03), (p, 0, Z(138)), seg=128, sudut=50)
        silinder(5.0, .3, (p, 0, Z(142)), _keramik('#f0ead9'), .12, seg=96)
    return _selesai(36, 5)
def zt7d_kubus():
    """Enam kubus sama besar 40 x 40: gabus, es, aluminium, besi, tembaga, emas; 360 x 110, pusatnya y = 34 dan x = 32, 91, 150, 209, 268, 327."""
    X, Z = _xz(360, 110)
    for x, m in zip((32, 91, 150, 209, 268, 327), (mat('gabus7', '#dcb078', .95, benjol=.9, frek=14, ragam=.5, gelap='#a8783f', frek2=6), mat('es kubus7', '#d3eefb', .06, lapis=1, alfa=.80, pijar=.10), mat('aluminium alat7', '#dfe3e8', .30, logam=1, benjol=.05, frek=40), mat('besi kolam7', '#6d7480', .42, logam=.9, benjol=.15, frek=18), baja('tembaga7', '#d5804a', .24), mat('emas alat7', '#ffc83d', .20, logam=1, benjol=.02, frek=30))): kubus((3.5, 3.5, 3.5), (X(x), 0, 0), m, .22, (0, 0, .5), 5)
    return _selesai(36, 18, (0, 0, -2.2))
def zt7d_garam():
    """Natrium di cawan, labu gas klorin, dan mangkuk garam dapur, 360 x 184. Pusatnya x = 60, 180, 300; alasnya y = 114."""
    X, Z = _xz(360, 184); z = Z(114); a = _acak(5); kn, sg = mat('kulit natrium7', '#a9adb3', .7, logam=.35, benjol=.7, frek=7, ragam=.4, gelap='#7f838b'), mat('natrium segar7', '#eef1f5', .22, logam=1); C = lambda p, w: bubut([(0, 0), (2.4, 0), (2.6, .2), (4.0, 1.5), (4.3, 2.5), (4.05, 2.5), (3.7, 1.6), (2.4, .55), (0, .45)], _keramik(w), (p, 0, z), seg=96, sudut=45)
    C(X(60), '#f7f4ec')
    for p, q, s, u in ((-1.3, -.4, 2.5, 2.2), (1.4, -.2, 2.5, 2.1), (.1, .7, 4.1, 2.0)): r = [a.uniform(-.3, .3) for _ in range(3)]; kubus((u * 1.2, u, u * .95), (X(60) + p, q, z + s), kn, u * .16, r, 5); kubus((u * .95, .05, u * .70), (X(60) + p, q - u * .52, z + s), sg, .02, (r[0], r[1], 0))
    with Kumpul() as g: _labu_bulat((0, 0, 0), 1.42, .75, _kc7(), cairan('klorin alat7', '#c6dc3c', .48, .3))
    induk(g.isi, (X(180), 0, z + .5), (0, 0, 0), 2.45); C(X(300), '#3f7fb0'); gr = mat('garam7', '#fdfdfb', .7, benjol=.8, frek=40, jarak=.02, sss=.2); bubut([(0, 3.7), (.6, 3.55), (2.2, 2.5), (3.7, 1.75), (0, 1.0)], gr, (X(300), 0, z), seg=96, sudut=80); _butiran([(X(300) + r * cos(q), r * sin(q), z + 3.75 - .56 * r, a.uniform(.07, .14)) for _ in range(180) for q, r in ((a.uniform(0, 6.28), 3.4 * a.random() ** .5),)], gr, kotak=True); return _selesai(36, 6)
