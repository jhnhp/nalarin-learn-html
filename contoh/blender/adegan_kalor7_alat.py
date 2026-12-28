"""Benda untuk alat dan latar diagram IPA 3 Kelas 7 (awalan sk7_ dan sk7d_). 1 satuan = 10 satuan SVG dan latarnya tembus. Letak yang disebut di keterangan memakai satuan SVG dari pojok kiri atas gambarnya."""
from math import hypot, atan2, sqrt, exp, asin
from kit import *
from adegan_fisika import pohon, rumah
from adegan_gerak import _selesai, kapsul, profil, cakram, cincin
from adegan_campuran8 import _acak, _kotak_sel, _keramik, _butiran, _gundukan, _lengkung, _uap
from adegan_kesebangunan import lempeng
from adegan_ipa10_ukur import baja
from adegan_sampul8 import _angka
from adegan_ilmiah7 import _kotak_susu
from adegan_cerna8 import _boneka as _tokoh_tua
from adegan_kalor7 import _balon_montgolfier, _keranjang, _jukung, _kerangka, _ceret7, MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA
from kit_sma import kaca_jernih, cairan, nyala_bahan, asap_bahan, kepulan

V = Vector
def _xz(W, H): return (lambda x: x / 10 - W / 20), (lambda y: H / 20 - y / 10)     # letak SVG -> x dan z, untuk gambar W x H satuan SVG dan miring 0
def _kc7(nama='kaca alat7', w='#86b8cb'): return kaca_jernih(nama, w, 1, .05, 2.0)
def _kelapa7(x, y, z, t=3.4):
    """Pohon kelapa kecil untuk gambar mungil."""
    b, d = mat('batang kelapa7', '#a08560', .9, benjol=.4, frek=8), mat('daun kelapa7', '#4f9a3a', .7, sss=.15); P = [(x + .5 * (i / 6) ** 1.8, y, z + t * i / 6) for i in range(7)]; pipa(P, .11, b, ujung=lambda q: 1.3 - .5 * q); p = V(P[-1])
    for i in range(11): q = i * 2.4; L = 1.35; lembar(lambda u, v, q=q: tuple(p + V((cos(q) * L * u - sin(q) * (v - .5) * .42 * sin(pi * min(1, u + .12)), (sin(q) * L * u + cos(q) * (v - .5) * .42 * sin(pi * min(1, u + .12))) * .8, .45 * sin(2.2 * u) * (1 - .4 * (i % 3)) - .55 * u * u - .12 * abs(2 * v - 1)))), 10, 4, d, tebal=.015)

# ---------- 1. merakit termometer ----------
def sk7_pipa():
    """Dua papan termometer kosong, sel 110 x 270: kiri pipa sempit, kanan pipa lebar. Sumbu pipanya di x = 36, dari y 20 sampai 222; pusat bola cairannya di (36, 236), jari-jari dalam 15. Setengah lebar rongga pipanya 2 dan 6."""
    X, Z = _xz(220, 270); g = mat('kaca pipa7', '#d3e4ee', .08, lapis=1); p, d = mat('papan pipa7', '#e9c98f', .5, lapis=.2, ragam=.1, gelap='#d9b274'), mat('muka pipa7', '#fffdf6', .6, pijar=.32); kl = baja('klem pipa7', '#b9a06a', .3)
    for i, r in enumerate((.42, .88)):
        x0 = 110 * i; kubus((10.2, .8, 26.2), (X(x0 + 55), .5, 0), p, .8); kubus((9.2, .1, 25.2), (X(x0 + 55), .06, 0), d, .6); x = X(x0 + 36); antara((x, -.4, Z(222)), (x, -.4, Z(20)), r, g, tumpul=.3); bola(1.75, (x, -.4, Z(236)), g, seg=64); [kubus((r * 2 + 1.3, .5, .5), (x, -.35, Z(y)), kl, .12) for y in (40, 206)]; bola(.24, (X(x0 + 55), -.05, Z(11)), kl)
    return _selesai(27, 0)
def sk7_tempat():
    """Empat tempat dengan suhu berbeda, 2 x 2 sel berukuran 140 x 104: kutub dan semangkuk es di atas, rumah siang hari dan panci mendidih di bawah."""
    C = [(-7, 5.2), (7, 5.2), (-7, -5.2), (7, -5.2)]; z = -4.1
    sj = mat('salju tempat7', '#f5f9fd', .85, benjol=.3, frek=4, sss=.2); x, h = C[0]; bola(1, (x, 0, h + z - .2), sj, (6.2, 3.2, 1.5), 64, goyang=.12, frek=2.4); bola(1, (x + 3.3, 1.8, h + z + 1.2), sj, (2.6, 2, 2.6), 48, goyang=.12); kubus((3.3, 2.2, 2.1), (x - 1.1, .1, h + z + 2.1), mat('pondok kutub7', '#d9493a', .5, lapis=.3), .12); profil([(x - 3.1, h + z + 3.1), (x + .9, h + z + 3.1), (x - 1.1, h + z + 4.5)], 2.5, sj, .1, .1); kubus((.9, .1, 1.3), (x - 1.6, -1.05, h + z + 1.8), mat('pintu kutub7', '#f4e7cf', .6), .05); kubus((.8, .1, .7), (x - .2, -1.05, h + z + 2.3), pijar('jendela kutub7', '#ffd98a', 1.6), .04)
    antara((x + 2.0, -.6, h + z + .8), (x + 2.0, -.6, h + z + 5.6), .08, baja('tiang kutub7')); lembar(lambda u, v: (x + 2.0 + 1.9 * u, -.6 + .12 * sin(5 * u), h + z + 5.5 - 1.1 * v), 16, 6, mat('bendera kutub7', '#2f62d9', .8), tebal=.03); [bola(.10, (x + a, -2.2, h + b), mat('butir salju7', '#ffffff', .8, pijar=.3), seg=12) for a, b in ((-5.2, 2.2), (-3.9, 3.9), (4.7, 3.7), (3.9, -.6), (-5.0, -.4), (.4, 4.2), (5.4, 1.3))]
    # semangkuk es dan air
    x, h = C[1]; bubut([(0, 0), (1.9, 0), (2.0, .25), (3.4, 1.3), (4.1, 3.3), (3.85, 3.35), (3.1, 1.6), (1.6, .5), (0, .45)], mat('mangkuk es7', '#2f8f8a', .3, lapis=.7), (x, 0, h + z), seg=96); silinder(3.55, .1, (x, 0, h + z + 2.55), cairan('air es7', '#8fd0ef', .8), .02); a = _acak(3); e, ek = mat('es tempat7', '#d8f0fb', .06, lapis=1, alfa=.75, pijar=.10), mat('keruh tempat7', '#ffffff', .9, alfa=.55, pijar=.18)
    for i, (dx, dy, dz) in enumerate(((-1.9, -.6, 0), (-.2, -1.3, .1), (1.7, -.7, 0), (.9, .8, .3), (-1.0, .9, .25), (.1, -.2, 1.1))): q = [a.uniform(-.5, .5) for _ in range(3)]; kubus((1.5, 1.5, 1.5), (x + dx, dy, h + z + 3.0 + dz), e, .25, q, 5); kubus((.8, .8, .8), (x + dx, dy, h + z + 3.0 + dz), ek, .25, q, 4)
    # rumah siang hari
    x, h = C[2]; silinder(6.2, .7, (x, 0, h + z - .35), mat('rumput tempat7', '#8dbf5f', .95, ragam=.3, gelap='#6fa04a'), .2, seg=96); rumah(x - 1.2, .4, h + z + .3, 4.6, 2.8, 2.3, '#f3e7d3', '#c25d3c'); _kelapa7(x + 3.3, -.4, h + z + .3, 4.2); bola(1.0, (x - 4.8, 2.5, h + 2.5), pijar('matahari tempat7', '#ffa51f', 1.05), seg=40)
    # panci mendidih
    x, h = C[3]; kubus((9.4, 4.6, .8), (x, 0, h + z + .2), mat('kompor tempat7', '#2f343f', .4, lapis=.6), .3); b = baja('panci tempat7', '#d3d8e0', .22); bubut([(0, 0), (2.9, 0), (3.1, .2), (3.1, 3.0), (3.3, 3.1), (3.3, 3.3), (2.9, 3.3), (2.85, .4), (0, .3)], b, (x, 0, h + z + 1.35), seg=96); [pipa([(x + s * 3.1, 0, h + z + 3.9), (x + s * 4.2, 0, h + z + 4.0), (x + s * 4.2, 0, h + z + 3.2), (x + s * 3.1, 0, h + z + 3.2)], .2, mat('pegangan tempat7', '#d9493a', .5)) for s in (-1, 1)]
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]; [bubut(lidah(.95, .24), nyala_bahan('api tempat7', '#1f63ff', 1.6, 1, .8, w2='#5fb0ff'), (x - 2.2 + .55 * i, -.6, h + z + .55), seg=28, sudut=0) for i in range(9)]
    silinder(2.85, .1, (x, 0, h + z + 4.25), cairan('air mendidih7', '#8fd0ef', .85), .02); [bola(a.uniform(.18, .36), (x + a.uniform(-2.3, 2.3), a.uniform(-1.8, .8), h + z + 4.4), mat('gelembung tempat7', '#eaf7fd', .05, lapis=1, alfa=.7), seg=20) for _ in range(16)]; [kepulan(x + d, -.2, h + z + 4.7, 2.7, .42, '#dfe7f2', 7, (.2, 0), .42, k) for d, k in ((-1.3, 3), (.9, 6))]
    return _selesai(28, 8)
def sk7_klinis():
    """Dua termometer kaca rebah, 340 x 140. Atas (pusat y = 35): termometer biasa. Bawah (y = 105): termometer demam. Kantong raksanya x 12 sampai 40, salurannya sampai x = 318; muka putih skalanya x 74 sampai 316, 11 di atas dan di bawah sumbu."""
    X, Z = _xz(340, 140); g = _kc7('kaca klinis7', '#8fb9ca')
    for i, y in enumerate((35, 105)):
        z = Z(y); kubus((24.4, .3, 2.3), (X(195), .9, z), mat('muka klinis7', '#fffdf4', .5, pijar=.6), .4); tanpa_bayang(antara((X(46), 0, z), (X(322), 0, z), 1.55, g, tumpul=.3), antara((X(46), 0, z), (X(36), 0, z), 1.2, g, .95), kapsul_ujung(X(17), X(40), z, g)); antara((X(320), 0, z), (X(333), 0, z), 1.45, mat('tutup klinis7%d' % i, ('#ee8a24', '#2f62d9')[i], .4, lapis=.5), .9, tumpul=.3)
    return _selesai(34, 0)
def kapsul_ujung(x0, x1, z, m):
    o = bubut([(0, 0), (.45, .06), (.85, .35), (.98, .85), (.98, x1 - x0)], m, (x0, 0, z), rot=(0, pi / 2, 0), seg=64, tutup=False); return o

# ---------- 2. empat skala dan urutan suhu ----------
def sk7_empat():
    """Bak kaca dan empat termometer kosong, 360 x 250. Sumbu pipanya di x = 34, 120, 206, dan 292; rongganya dari y 22 sampai 200, pusat bola cairannya di y = 212 (jari-jari dalam 9). Papan angkanya 78 x 160 mulai y = 12. Isi bak x 10 sampai 350, y 186 sampai 240."""
    X, Z = _xz(360, 250); g, p, d = mat('kaca empat7', '#d3e4ee', .08, lapis=1), kayu('papan empat7', '#e2b578', '#b07c46', .8, 'Z', .5, .2), mat('muka empat7', '#fffdf6', .6, pijar=.32)
    for i in range(4): x0 = 48 + 86 * i + 2; kubus((8.0, .7, 16.2), (X(x0 + 2), .9, Z(93)), p, .5); kubus((7.2, .1, 15.4), (X(x0 + 2), .5, Z(93)), d, .35); x = X(34 + 86 * i); antara((x, .1, Z(203)), (x, .1, Z(16)), .46, g, tumpul=.3); bola(1.15, (x, .1, Z(212)), g, seg=56)
    k = _kc7('kaca bak7'); t = .3; lempeng([(X(6), Z(180)), (X(6), Z(244)), (X(354), Z(244)), (X(354), Z(180)), (X(350), Z(180)), (X(350), Z(240)), (X(10), Z(240)), (X(10), Z(180))][::-1], 3.4, k, (0, 0, 0), (pi / 2, 0, 0), tumpul=.04); [kubus((1.0, 3.6, .4), (X(x), 0, Z(180)), k, .1) for x in (7, 353)]
    return _selesai(36, 0)
def sk7_benda_suhu():
    """Enam benda, 3 x 2 sel berukuran 110 x 96: es krim, sayur di kulkas, segelas air keran; anak, secangkir teh, wajan berisi minyak panas. Alasnya di y = 88 di selnya."""
    C = [(-11 + 11 * i, 4.8 - 9.6 * j) for j in range(2) for i in range(3)]; z = -4.0
    x, h = C[0]; w = mat('contong7', '#e2a95a', .8, benjol=.8, frek=3.2, jarak=.12); bubut([(0, 0), (.12, .05), (1.55, 4.0), (1.62, 4.15), (1.45, 4.15), (0, 3.6)], w, (x, 0, h + z), seg=64); [bola(r, (x + a, b, h + c), mat('es krim7' + q, q, .55, sss=.35, benjol=.25, frek=6), (1, 1, .92), 48, goyang=.06, frek=3) for a, b, c, r, q in ((-.75, 0, .95, 1.35, '#f7a6b8'), (.85, .05, 1.0, 1.35, '#fbf1d5'), (.05, -.1, 2.55, 1.35, '#7a4a2e'))]; bola(.38, (x + .05, -.35, h + 3.95), mat('ceri7', '#d42a35', .15, lapis=1))
    x, h = C[1]; k = mat('kulkas kecil7', '#e9eef4', .35, lapis=.6); kubus((6.4, .5, 7.9), (x, 1.6, h - .1), k, .25); [kubus(u, p, k, .16) for u, p in (((6.6, 3.2, .5), (x, 0, h + z + .2)), ((6.6, 3.2, .5), (x, 0, h + 3.75)), ((.5, 3.2, 7.9), (x - 3.05, 0, h - .1)), ((.5, 3.2, 7.9), (x + 3.05, 0, h - .1)))]; kubus((5.7, 2.6, .18), (x, 0, h - .1), mat('rak kulkas7', '#bfe0ee', .1, lapis=1, alfa=.7), .05); kubus((5.6, .1, 7.2), (x, 1.32, h - .1), mat('dalam kulkas7', '#f7fbff', .5, pijar=.25), 0)
    [bola(.62, (x - 1.9 + 1.25 * i, -.3, h + .62), mat('tomat kulkas7', '#e23a2c', .25, lapis=.8, sss=.15), (1, 1, .88)) for i in range(3)]; antara((x + 1.3, -.3, h + .25), (x + 2.5, -.2, h + 2.4), .42, mat('wortel7', '#ee8a24', .55), .16); [bola(.75, (x - 1.7 + dx, dy, h - 2.7 + dz), mat('sawi kulkas7', '#6bb04a', .6, benjol=.8, frek=5, jarak=.12), goyang=.18) for dx, dy, dz in ((0, 0, 0), (.95, -.1, .1), (.45, -.2, .75))]
    with Kumpul() as g: _kotak_susu((0, 0, 0), 1.5)
    induk(g.isi, (x + 1.55, -.2, h + z + .5))
    x, h = C[2]; tanpa_bayang(wadah(1.9, 5.4, .16, _kc7(), (x - .6, 0, h + z), dasar=.3, bulat=.2)); silinder(1.72, 3.7, (x - .6, 0, h + z + .32), cairan('air keran7', '#6fbfe6', .62), .06); kr = baja('keran gelas7', '#d3d8e0', .18); pipa([(x + 3.9, .6, h + 3.0), (x + .6, .6, h + 3.0), (x - .5, .2, h + 2.9), (x - .6, 0, h + 2.0)], .42, kr); kapsul((x + 2.0, .6, h + 3.4), (x + 2.0, .6, h + 4.1), .16, kr); kapsul((x + 1.2, .6, h + 4.2), (x + 2.8, .6, h + 4.2), .24, mat('gagang keran7', '#d9493a', .4, lapis=.5)); antara((x - .6, 0, h + 2.0), (x - .6, 0, h + z + 4.0), .16, mat('kucuran7', '#a9dcf5', .05, lapis=1, alfa=.7))
    x, h = C[3]
    with Kumpul() as g: _tokoh_tua((0, 0, 0), .15, 1, baju='#f2b632', celana='#2f62d9', kulit='#c98d62', gaya='pendek', raut='senyum', tangan=(((-1.12, -.35, 2.05), (-.2, -.1, 1), (0, -1, 0), .05), ((.80, -.20, .30), (.1, -.2, -1), (-1, 0, 0), .3)))
    induk(g.isi, (x + .1, 0, h - 4.05), (0, 0, 0), 2.45); kubus((12, 12, 6), (x, 0, h + z - 3.02), mat('tutup bawah7', '#ffffff', 1), 0).is_holdout = True
    x, h = C[4]; bubut([(0, 0), (1.3, 0), (1.4, .2), (2.3, 1.2), (2.65, 3.4), (2.45, 3.4), (2.1, 1.35), (1.2, .4), (0, .35)], mat('cangkir teh7', '#2f8f8a', .25, lapis=.8), (x - .3, 0, h + z + .45), seg=96); pipa([(x + 2.1, 0, h + z + 3.3), (x + 3.7, 0, h + z + 3.3), (x + 3.6, 0, h + z + 1.7), (x + 1.8, 0, h + z + 1.5)], .30, mat('cangkir teh7', '#2f8f8a', .25, lapis=.8)); silinder(2.35, .1, (x - .3, 0, h + z + 3.3), mat('teh7', '#b5601e', .08, lapis=1), .02); bubut([(0, 0), (2.2, 0), (3.6, .45), (3.6, .6), (2.1, .2), (0, .2)], mat('tatakan teh7', '#fbf6ea', .25, lapis=.8), (x - .3, 0, h + z), seg=96); [kepulan(x + d, -.2, h + z + 4.0, 3.0, .34, '#dfe7f2', 8, (.12, 0), .42, k) for d, k in ((-1.1, 3), (.5, 6))]
    x, h = C[5]; b = mat('wajan7', '#3b414d', .35, logam=.6, lapis=.3); bubut([(3.6 * sin(q), 3.0 - 2.6 * cos(q)) for q in [1.35 * i / 24 for i in range(25)]] + [(3.35 * sin(q), 3.0 - 2.4 * cos(q)) for q in [1.35 * i / 24 for i in range(24, -1, -1)]], b, (x - .8, 0, h + z + .1), seg=96); [pipa([(x - .8 + s * 3.35, 0, h + z + 2.35), (x - .8 + s * 4.3, 0, h + z + 2.7), (x - .8 + s * 4.2, 0, h + z + 1.7), (x - .8 + s * 3.2, 0, h + z + 1.7)], .16, b) for s in (-1, 1)]; silinder(3.05, .1, (x - .8, 0, h + z + 2.05), mat('minyak panas7', '#f0b52e', .05, lapis=1, pijar=.1), .02)
    [kubus((1.6, 1.3, .5), (x - .8 + dx, dy, h + z + 2.25), mat('tempe wajan7', '#d99a4a', .8, benjol=.5, frek=9), .12, (0, 0, q)) for dx, dy, q in ((-1.4, -.6, .3), (.6, -.9, -.4), (.2, .8, .9))]; a = _acak(5); [bola(a.uniform(.08, .2), (x - .8 + a.uniform(-2.5, 2.5), a.uniform(-2, 1), h + z + 2.2), mat('buih minyak7', '#fff0b8', .1, lapis=1, alfa=.8), seg=16) for _ in range(40)]; [kepulan(x - .8 + d, -.2, h + z + 2.8, 3.0, .32, '#d7d9de', 7, (.2, 0), .32, k) for d, k in ((-.9, 4), (1.0, 8))]
    return _selesai(33, 8)

# ---------- 3. bata kalor dan ketel ----------
def sk7_bahan():
    """Lima bahan, sel 130 x 120: air dan minyak di bak kaca, pasir di bak kaca, balok besi, balok aluminium. Alasnya di y = 112; muka atas bahannya di y = 50."""
    X, Z = _xz(650, 120); k = _kc7()
    for i in range(5):
        x = X(65 + 130 * i); kubus((11.6, 4.6, .7), (x, 0, Z(115)), kayu('alas bahan7', '#d9a566', '#a8743f', .7, 'X', .5, .2), .15)
        if i < 3: lempeng([(x - 5.0, Z(38)), (x - 5.0, Z(111)), (x + 5.0, Z(111)), (x + 5.0, Z(38)), (x + 4.7, Z(38)), (x + 4.7, Z(108)), (x - 4.7, Z(108)), (x - 4.7, Z(38))][::-1], 3.6, k, (0, 0, 0), (pi / 2, 0, 0), tumpul=.04)
        if i == 0: kubus((9.3, 3.2, 5.75), (x, .1, Z(79)), cairan('air bahan7', '#58b0e6', .78, .03), .06)
        if i == 1: kubus((9.3, 3.2, 5.75), (x, .1, Z(79)), cairan('minyak bahan7', '#f2b82e', .85, .03), .06)
        if i == 2: ps = mat('pasir bahan7', '#dfc08a', .95, benjol=1, frek=30, jarak=.06, ragam=.35, gelap='#c39c5c', frek2=6); kubus((9.3, 3.2, 5.75), (x, .1, Z(79)), ps, .10)
        if i == 3: kubus((9.0, 3.4, 6.0), (x, 0, Z(81)), mat('besi bahan7', '#737a87', .5, logam=.85, benjol=.15, frek=10, ragam=.25, gelap='#5b616d'), .25)
        if i == 4: kubus((9.0, 3.4, 6.0), (x, 0, Z(81)), mat('aluminium bahan7', '#dfe3ea', .34, logam=.95, benjol=.04, frek=40), .25)
    lampu((0, -20, 14), 3800, 16, '#ffffff', (0, 0, 0)); return _selesai(65, 0)
def sk7_bata():
    """Sebutir bata kalor yang membara, 56 x 34."""
    kubus((4.7, 2.2, 2.5), (0, 0, 0), mat('bata kalor7', '#e2560c', .45, lapis=.3, pijar=.10, ragam=.6, gelap='#ff9a1f', frek2=1.0, benjol=.25, frek=8), .35, (0, 0, .18), 6); return _selesai(5.6, 6)
def sk7_ketel():
    """Ketel listrik kaca, 190 x 200. Isinya x 38 sampai 132, y 48 sampai 160. Lampu di alasnya digambar kode di (85, 186)."""
    X, Z = _xz(190, 200); k = _kc7('kaca ketel7'); x = X(85); h, b = mat('hitam ketel7', '#2b313d', .4, lapis=.5), baja('baja ketel7', '#c8ced8', .24); bubut([(4.7, Z(160)), (4.7, Z(46)), (4.95, Z(46)), (4.95, Z(161)), (4.7, Z(160))], k, (x, 0, 0), seg=128, sudut=50); bubut([(0, Z(161)), (4.7, Z(161)), (5.05, Z(160)), (5.15, Z(172)), (0, Z(172))], b, (x, 0, 0), seg=128); bubut([(0, Z(174)), (5.9, Z(174)), (6.1, Z(177)), (6.3, Z(194)), (0, Z(194))], h, (x, 0, 0), seg=128)
    bubut([(4.6, Z(48)), (5.1, Z(48)), (5.1, Z(38)), (4.4, Z(32)), (0, Z(29))], h, (x, 0, 0), seg=128); bola(.7, (x, 0, Z(24)), h, (1.2, 1, .8)); pipa([(x + 4.9, 0, Z(44)), (x + 7.4, 0, Z(44)), (x + 8.7, 0, Z(66)), (x + 8.5, 0, Z(120)), (x + 7.0, 0, Z(156)), (x + 4.9, 0, Z(160))], .62, h, ujung=lambda t: 1.2 - .5 * abs(2 * t - 1) ** 2 + .1); profil([(x - 4.7, Z(46)), (x - 7.0, Z(50)), (x - 4.8, Z(74))], 1.8, k, 0, .15); [kubus((.9 if i % 2 else 1.5, .05, .12), (x + 3.4, -3.55, Z(150 - 16 * i)), mat('garis ketel7', '#33507a', .6), 0) for i in range(7)]
    return _selesai(20, 0)

# ---------- 4. dua kotak pendingin ----------
def _bingkai(x0, x1, y0, y1, t, m, dalam, X, Z, y=0, tumpul=.05):
    """Bingkai persegi panjang setebal t (satuan SVG), dilihat dari depan."""
    return lempeng([(X(x0), Z(y1)), (X(x1), Z(y1)), (X(x1), Z(y0)), (X(x0), Z(y0))], dalam, m, (0, y, 0), (pi / 2, 0, 0), [[(X(x0 + t), Z(y1 - t)), (X(x0 + t), Z(y0 + t)), (X(x1 - t), Z(y0 + t)), (X(x1 - t), Z(y1 - t))]], tumpul=tumpul)
def sk7_kotak():
    """Dua kotak pendingin terbelah, sel 176 x 150: merah lalu biru. Rongganya x 24 sampai 152, y 32 sampai 128."""
    X, Z = _xz(352, 150); b = mat('busa kotak7', '#fbf7ea', .95, benjol=.5, frek=20)
    for i, w in enumerate(('#d9493a', '#2f6fc9')):
        o = 176 * i; m = mat('kulit kotak7' + w, w, .35, lapis=.6); _bingkai(o + 6, o + 170, 14, 146, 6, m, 5.0, X, Z); _bingkai(o + 12, o + 164, 20, 140, 12, b, 4.8, X, Z); kubus((13.2, .3, 10.0), (X(o + 88), 2.3, Z(80)), mat('dinding dalam kotak7', '#e8eff4', .6), 0); kubus((17.2, 5.4, 1.5), (X(o + 88), 0, Z(12)), m, .4, seg=5); kubus((4.6, .8, .7), (X(o + 88), -2.9, Z(12)), mat('gagang kotak7', '#f4f6f9', .4, lapis=.5), .25)
    return _selesai(35.2, 0)
def sk7_es():
    """Balok es 124 x 66; alasnya di y = 63."""
    X, Z = _xz(124, 66); kubus((11.6, 3.4, 5.9), (0, 0, Z(33)), mat('es balok7', '#aee0f6', .08, lapis=1, alfa=.88, pijar=.10, benjol=.08, frek=2, ragam=.35, gelap='#84cbeb', frek2=.35), .55, seg=6); kubus((8.4, 2.0, 3.3), (.2, -.4, Z(34)), mat('keruh balok7', '#ffffff', .9, alfa=.5, pijar=.25), 1.2, seg=6); return _selesai(12.4, 0)
def sk7_botol():
    """Tiga botol minuman kecil, sel 34 x 92: jingga, hijau, merah. Alasnya di y = 90."""
    from adegan_kalor7 import _botol_minuman
    [_botol_minuman(x, 0, -4.4, w, s=3.55) for x, w in zip(_kotak_sel(3, 3.4), (JINGGA, HIJAU, '#c93a5e'))]; return _selesai(10.2, 0)
def sk7_wujud():
    """Es, air, dan uap, sel 92 x 78. Alasnya di y = 72."""
    X, Z = _xz(276, 78); e = mat('es wujud7', '#bfe6f8', .06, lapis=1, alfa=.82, pijar=.10); x = X(46); kubus((4.9, 3.2, 4.6), (x, 0, Z(48)), e, .5, (0, 0, .25), 6); kubus((2.8, 1.8, 2.5), (x, 0, Z(48)), mat('keruh wujud7', '#ffffff', .9, alfa=.55, pijar=.25), .7, (0, 0, .25), 5)
    x = X(138); tanpa_bayang(wadah(2.5, 5.6, .18, _kc7(), (x, 0, Z(73)), dasar=.3, bulat=.3)); silinder(2.28, 3.9, (x, 0, Z(69.5)), cairan('air wujud7', '#58b0e6', .72), .08)
    x = X(230); a = _acak(5); [setattr(bola(r, (x + dx, dy, Z(y)), asap_bahan('uap wujud7', '#cfdcee', .62, 1.2), seg=32, goyang=.18), 'visible_shadow', False) for dx, dy, y, r in ((0, 0, 50, 1.9), (-1.9, .2, 45, 1.5), (1.9, .1, 44, 1.6), (-1.0, -.2, 29, 1.6), (1.1, .2, 27, 1.7), (0, 0, 14, 1.2), (-2.6, .1, 58, 1.0), (2.7, .1, 58, 1.0))]
    return _selesai(27.6, 4)

# ---------- 5. mencampur air ----------
def sk7_jungkit():
    """Papan jungkat-jungkit, 330 x 24. Sumbunya mendatar di y = 12."""
    kubus((32.4, 2.6, 1.3), (0, 0, 0), kayu('papan jungkit7', '#e2b06a', '#b57c40', .6, 'X', .45, .3), .35, seg=5); [kubus((.35, 2.7, 1.4), (x, 0, 0), baja('sabuk jungkit7', '#b7bfcc'), .1) for x in (-15.2, 15.2)]; return _selesai(33, 0)
def sk7_tumpu():
    """Titik tumpu, 70 x 62; puncaknya di (35, 5)."""
    X, Z = _xz(70, 62); profil([(X(4), Z(59)), (X(66), Z(59)), (X(39), Z(10)), (X(31), Z(10))], 2.6, mat('tumpu7', '#2f6fc9', .35, lapis=.6), 0, .3, 5); silinder(.62, 3.0, (0, 1.5, Z(10)), baja('poros tumpu7', '#d3d8e0', .2), .1, (pi / 2, 0, 0)); return _selesai(7, 0)
def sk7_takar():
    """Dua gayung kecil sebagai satuan massa, sel 44 x 38: berisi air panas (merah) dan air dingin (biru). Alasnya di y = 35."""
    X, Z = _xz(88, 38)
    for i, (w, a) in enumerate((('#e2574c', '#ff9d7a'), ('#2f7fe0', '#8fd0f5'))): x = X(22 + 44 * i); bubut([(0, 0), (1.35, 0), (1.5, .15), (1.85, 2.75), (1.98, 2.8), (1.98, 2.98), (1.7, 2.98), (1.4, .3), (0, .25)], mat('takar7' + w, w, .3, lapis=.6), (x, 0, Z(35)), seg=80); silinder(1.68, .08, (x, 0, Z(35) + 2.55), mat('isi takar7' + a, a, .05, lapis=1), .01)
    return _selesai(8.8, 14)
def sk7_gelas():
    """Gelas kimia 120 x 130. Isinya x 14 sampai 106, y 12 sampai 118."""
    X, Z = _xz(120, 130); r = 4.6; t = .26; bubut([(0, Z(121)), (r - .3, Z(121)), (r + t, Z(115)), (r + t, Z(14)), (r + .75, Z(8)), (r + .5, Z(7)), (r, Z(13)), (r, Z(115)), (r - .3, Z(118)), (0, Z(118))], _kc7(), seg=128, sudut=50); t_ = mat('garis gelas7', '#33507a', .6); [kubus((1.5 if i % 2 else .9, .03, .10), (-2.9, -3.75, Z(118 - 12.5 * i)), t_, 0) for i in range(1, 8)]; return _selesai(12, 0)
def _kaca_tepi7(): return mat('kaca tepi7', '#86b4cf', .08, lapis=1, alfa=.8, pijar=.10)
def sk7_bak():
    """Bak campuran 200 x 130. Isinya x 14 sampai 186, y 12 sampai 116."""
    X, Z = _xz(200, 130); lempeng([(X(8), Z(8)), (X(8), Z(122)), (X(192), Z(122)), (X(192), Z(8)), (X(186), Z(8)), (X(186), Z(116)), (X(14), Z(116)), (X(14), Z(8))][::-1], 4.2, _kaca_tepi7(), (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); [kubus((1.3, 4.4, .45), (X(x), 0, Z(8)), _kaca_tepi7(), .12) for x in (10, 190)]; [kubus((1.6, 4, .5), (X(x), 0, Z(125)), mat('kaki bak7', '#3f4654', .5), .15) for x in (26, 174)]; return _selesai(20, 0)

# ---------- 6. pemuaian zat padat ----------
BATANG = (('aluminium', '#dfe3ea', .3), ('tembaga', '#eb9a70', .18), ('baja', '#8d95a3', .32), ('beton', '#b9b4aa', .95), ('kaca', '#a9dcd6', .06), ('kaca tahan panas', '#cfe3f7', .06))
def sk7_batang():
    """Enam batang 260 x 32 bersusun: aluminium, tembaga, baja, beton, kaca, kaca tahan panas. Batangnya x 2 sampai 258, tebalnya y 6 sampai 26."""
    X, Z = _xz(260, 192)
    for i, (n, w, k) in enumerate(BATANG): kubus((25.6, 2.6, 2.0), (0, 0, Z(16 + 32 * i)), mat('batang7' + n, w, k, logam=1 if i < 3 else 0, lapis=1 if i > 3 else 0, alfa=.72 if i > 3 else 1, benjol=.7 if i == 3 else .04, frek=16 if i == 3 else 40, ragam=.35 if i == 3 else 0, gelap='#98938a' if i == 3 else None), .16)
    return _selesai(26, 0)
def sk7_lup():
    """Kaca pembesar 150 x 150. Pusat lensanya di (64, 64), jari-jari dalam bingkainya 54; tengahnya kosong."""
    X, Z = _xz(150, 150); k = baja('bingkai lup7', '#d9a441', .24); cx, cz = X(64), Z(64); bubut([(5.4, -.5), (6.05, -.42), (6.2, 0), (6.05, .42), (5.4, .5), (5.4, -.5)], k, (cx, 0, cz), rot=(pi / 2, 0, 0), seg=128); q = -pi / 4; p = lambda r: (cx + r * cos(q), 0, cz + r * sin(q)); antara(p(6.1), p(7.2), .42, k); antara(p(7.1), p(11.4), .72, kayu('gagang lup7', '#8a4f2c', '#54301a', 1, 'X', .35, .6), .58, tumpul=.25); return _selesai(15, 0)
def sk7_setrika():
    """Setrika dari samping, 320 x 180. Pelat panasnya y 146 sampai 160, x 16 sampai 306. Jendela potongannya x 84 sampai 236, y 82 sampai 136 (gelap dan kosong)."""
    X, Z = _xz(320, 180); m, h, b = mat('badan setrika7', '#2f8f8a', .28, lapis=.8), mat('gagang setrika7', '#2b313d', .4, lapis=.5), baja('pelat setrika7', '#c8ced8', .2); D = 7.0
    lempeng([(X(24), Z(146)), (X(300), Z(146)), (X(292), Z(124)), (X(274), Z(96)), (X(246), Z(72)), (X(204), Z(62)), (X(60), Z(64)), (X(34), Z(76)), (X(24), Z(104))], D, m, (0, 0, 0), (pi / 2, 0, 0), [[(X(84), Z(136)), (X(84), Z(82)), (X(236), Z(82)), (X(236), Z(136))]], tumpul=.25); kubus((15.6, .3, 5.8), (X(160), 1.6, Z(109)), mat('rongga setrika7', '#202733', .8), 0)
    lempeng([(X(16), Z(160)), (X(296), Z(160)), (X(306), Z(146)), (X(16), Z(146))], D + .5, b, (0, 0, 0), (pi / 2, 0, 0), tumpul=.12); _bingkai(81, 239, 79, 139, 3, b, D + .3, X, Z, tumpul=.05)
    pipa([(X(52), 0, Z(70)), (X(44), 0, Z(44)), (X(58), 0, Z(24)), (X(110), 0, Z(18)), (X(170), 0, Z(20)), (X(208), 0, Z(36)), (X(218), 0, Z(74))], .95, h, ujung=lambda t: 1.15 - .22 * sin(pi * t)); pipa([(X(48), 1.0, Z(30)), (X(26), 1.0, Z(16)), (X(10), 1.0, Z(24)), (X(2), 1.0, Z(50))], .28, h); return _selesai(32, 0)

# ---------- 7. balon udara dan botol beku ----------
def sk7_ladang():
    """Latar alat balon, 360 x 330: langit, perbukitan, dan lapangan. Tanahnya mulai y = 262; pasak talinya di (180, 292)."""
    X, Z = _xz(360, 330); a = _acak(4); kubus((60, .2, 40), (0, 30, 4), _langit7('#c9ebff', '#3d97ee', Z(262), Z(0)), 0); [bola(r, (X(x), 22, Z(270)), mat('bukit ladang7%d' % i, w, .95, ragam=.3, gelap=campur(w, '#2f5a34', .3), frek=.3), (1.6, .4, .62), 48, goyang=.05) for i, (x, r, w) in enumerate(((40, 9, '#8fbf7a'), (180, 11, '#9cc985'), (320, 10, '#86b872')))]
    lempeng([(-20, Z(334)), (20, Z(334)), (20, Z(262)), (-20, Z(262))], 14, mat('lapangan7', '#8dc35c', .95, ragam=.35, gelap='#74ab48', frek=.5), (0, 7, 0), (pi / 2, 0, 0), tumpul=.2); [pohon(X(x), 13 + a.random(), Z(265), s) for x, s in ((22, 1.25), (66, .95), (302, 1.1), (344, 1.3))]
    ky = kayu('pasak7', '#a8703f', '#6b4123', 1, 'Z'); antara((X(180), -2, Z(306)), (X(180), -2, Z(290)), .36, ky, .30, tumpul=.08); r = _acak(6); hj = mat('rumput ladang7', '#5f9a3a', .9); [antara((x, -1.2, z), (x + r.uniform(-.2, .2), -1.2, z + r.uniform(.5, 1.1)), .05, hj, .015) for x, z in ((r.uniform(-18, 18), Z(r.uniform(296, 330))) for _ in range(170))]
    from adegan_tekanan8 import _awan
    _awan(X(70), 18, Z(60), .95, 2, pj=.45); _awan(X(300), 18, Z(98), .85, 5, pj=.45); o = _selesai(36, 0); o['tembus'] = False; return o
def _langit7(bawah, atas, z0, z1):
    from adegan_campuran8 import _gradasi
    m = _gradasi(bawah, atas, z0, z1); [setattr(n.inputs[1], 'default_value', 1.45) for n in m.node_tree.nodes if n.type == 'EMISSION']; return m
def sk7_balon():
    """Balon udara biru berhias emas dengan keranjang dan tungku, 180 x 270. Dasar keranjangnya di y = 262; mulut balonnya di y = 196."""
    X, Z = _xz(180, 270); induk(_balon_montgolfier(2.3), (0, 0, Z(196)), (0, 0, 0), 1.12)
    with Kumpul() as g: _keranjang(3.6, 2.6, 1.5)
    induk(g.isi, (0, 0, Z(262)), (0, 0, 0), 1.35); t = mat('tali alat7', '#d9c38f', .85); [antara((sx * 2.4, sy * 1.7, Z(243)), (sx * 1.85, sy * 1.85, Z(194)), .07, t) for sx in (-1, 1) for sy in (-1, 1)]; bs = baja('tungku alat7', '#59606c', .4); bubut([(0, 0), (.9, 0), (1.25, .7), (1.1, .7), (.8, .15), (0, .12)], bs, (0, 0, Z(232)), seg=48); [antara((s * 1.2, 0, Z(226)), (s * 2.3, 0, Z(218)), .07, bs) for s in (-1, 1)]
    return _selesai(27, 0)
def sk7_stoples():
    """Stoples kaca 1 liter bertutup rapat, 120 x 250. Isinya x 20 sampai 100; dasarnya di y = 236 dan bawah tutupnya di y = 36, jadi 200 satuan = 1.000 mL."""
    X, Z = _xz(120, 250); r = 4.0; t = .32; bubut([(0, Z(240)), (r - .2, Z(240)), (r + t, Z(234)), (r + t, Z(38)), (r, Z(38)), (r, Z(234)), (r - .2, Z(236)), (0, Z(236))], _kc7(), seg=128, sudut=50); m = mat('tutup stoples7', '#d9493a', .3, lapis=.7); silinder(4.65, 2.3, (0, 0, Z(36)), m, .3, seg=96); [kubus((.12, .16, 1.7), (4.64 * cos(q), 4.64 * sin(q), Z(24)), mat('alur stoples7', '#a93226', .5), .04, (0, 0, q + pi / 2)) for q in [2 * pi * i / 40 for i in range(40)]]; bubut([(4.0, Z(39)), (4.55, Z(39)), (4.55, Z(36.5)), (4.0, Z(36.5)), (4.0, Z(39))], baja('gelang stoples7', '#c8ced8'), seg=96); return _selesai(25, 0)
def sk7_pembeku():
    """Latar alat pembekuan, 360 x 300: bagian dalam lemari pembeku. Raknya di y = 262."""
    X, Z = _xz(360, 300); d = mat('dinding pembeku7', '#dcebf5', .7, benjol=.5, frek=5, jarak=.05, ragam=.25, gelap='#c3dcec', pijar=.10); kubus((40, .4, 34), (0, 9, 0), d, 0); kubus((40, 12, 1.0), (0, 3, Z(267)), mat('rak pembeku7', '#bcd9e8', .2, lapis=.8), .1); kubus((40, 12, 4), (0, 3, Z(296)), mat('laci pembeku7', '#a9cbe0', .3, lapis=.6), .2); fr = mat('bunga es7', '#ffffff', .9, benjol=1, frek=12, jarak=.08, sss=.3); a = _acak(3)
    for i in range(26): x = -18 + 1.45 * i; bola(a.uniform(.7, 1.3), (x, 8.4, Z(6) + a.uniform(-.5, .3)), fr, (1.3, .8, 1), 28, goyang=.25)
    for i in range(12): bola(a.uniform(.5, .9), (a.choice((-1, 1)) * a.uniform(12, 17.5), 8.4, Z(258) + a.uniform(-.2, .3)), fr, (1.5, .8, .8), 24, goyang=.25)
    [kubus((3.4, 2.2, 2.0), (X(302) + dx, 6, Z(251) + dz), mat('kotak beku7' + w, w, .5, lapis=.4), .2, (0, 0, q)) for dx, dz, w, q in ((0, 0, '#f2b632', .1), (.3, 2.1, '#2f8f8a', -.1), (3.5, 0, '#c93a5e', .15))]; [antara((X(268 + 9 * i), 5.4, Z(260)), (X(268 + 9 * i), 5.4, Z(218)), .36, mat('es lilin7' + w, w, .25, lapis=.8, sss=.3), .3) for i, w in enumerate(('#ff7a4a', '#6fc24a', '#e84f86'))]; o = _selesai(36, 0); o['tembus'] = False; return o

# ---------- 8. membungkus dan merambatkan ----------
def _wol(P, m, n=60):
    """Selimut wol tebal berlipat menurut kurva dasar P(u) -> (x, z); u = 0..1."""
    return lembar(lambda u, v: (lambda p: (p[0], -2.0 + 4.0 * v, p[1]))(P(u)), n, 14, m, tebal=.45)
def sk7_bungkus():
    """Delapan sel 150 x 124, empat kolom dua baris. Baris atas balok es, baris bawah teko teh panas. Kolom: tanpa bungkus, selimut wol, serbuk gergaji di peti, kotak busa. Alasnya di y = 114."""
    C = [(-22.5 + 15 * i, 6.2 - 12.4 * j) for j in (0, 1) for i in range(4)]; wl = mat('wol7', '#c9583c', .95, benjol=.9, frek=22, jarak=.05, ragam=.3, gelap='#a94530'); wg = mat('garis wol7', '#fbead0', .95, benjol=.8, frek=22, jarak=.04); sg = mat('serbuk alat7', '#d9a866', .95, benjol=1, frek=30, jarak=.07, ragam=.4, gelap='#bd8a48', frek2=5); bs = mat('busa bungkus7', '#fbfaf4', .95, benjol=.5, frek=18); kp = kayu('peti alat7', '#c08a55', '#87582f', .7, 'X', .55, .15)
    def isi(j, x, z):
        if j == 0: kubus((5.6, 3.0, 4.2), (x, 0, z + 2.15), mat('es bungkus7', '#aee0f6', .08, lapis=1, alfa=.9, pijar=.10, ragam=.3, gelap='#84cbeb', frek2=.4), .4, seg=5); kubus((3.6, 1.7, 2.2), (x, -.4, z + 2.2), mat('keruh bungkus7', '#ffffff', .9, alfa=.5, pijar=.25), .8, seg=5)
        else:
            p = mat('teko7', '#2f8f8a', .25, lapis=.8); bubut([(0, 0), (1.5, 0), (2.2, .6), (2.45, 1.7), (2.0, 2.9), (1.1, 3.35), (1.1, 3.5), (0, 3.5)], p, (x, 0, z), seg=80); bubut([(0, 0), (1.15, 0), (.9, .35), (0, .5)], p, (x, 0, z + 3.45), seg=64); bola(.28, (x, 0, z + 4.15), p); pipa([(x + 2.1, 0, z + 1.2), (x + 3.0, 0, z + 1.9), (x + 3.5, 0, z + 3.0)], .42, p, ujung=lambda t: 1.2 - .6 * t); pipa([(x - 1.9, 0, z + 2.8), (x - 3.3, 0, z + 2.7), (x - 3.3, 0, z + 1.1), (x - 2.1, 0, z + .8)], .26, p)
    for k, (x, h) in enumerate(C):
        i, j = k % 4, k // 4; z = h - 5.2
        if i == 0: isi(j, x, z)
        if i == 1:
            isi(j, x, z); w0 = 3.55 if j == 0 else 3.75; t0 = 4.75 if j == 0 else 4.3; kubus((2 * w0 + .5, .5, t0), (x, 2.0, z + t0 / 2), wl, .25)
            for sg_, y in ((-1, -1.95), (1, -2.35)):
                P = [(sg_ * a, b) for a, b in ((w0 + .3, 0), (w0 + .3, t0 - .3), (w0 - .5, t0 + .35), (1.9, t0 + .1), (.2, 2.1), (-1.9, .9), (-2.3, 0))]; lempeng([(x + a, z + b) for a, b in (P if sg_ < 0 else P)], .55, wl, (0, y, 0), (pi / 2, 0, 0), tumpul=.2); Q = [V((x + sg_ * a, y - .32, z + b)) for a, b in ((1.75, t0 - .05), (.05, 2.05), (-1.8, .95))]; pipa([tuple(q) for q in Q], .13, wg); [antara(tuple(Q[n].lerp(Q[n + 1], u)), tuple(Q[n].lerp(Q[n + 1], u) + V((-sg_ * .28, -.05, .22))), .05, wg) for n in (0, 1) for u in (.1, .3, .5, .7, .9)]; pipa([(x + sg_ * (w0 - .45), y - .32, z + .1), (x + sg_ * (w0 - .45), y - .32, z + t0 - .35)], .13, wg)
            [kubus((.55, 4.2, t0 - .3), (x + sg_ * (w0 + .1), 0, z + (t0 - .3) / 2), wl, .2) for sg_ in (-1, 1)]
        if i == 2:
            [kubus((9.0, .4, 1.45), (x, 2.2, z + .8 + 1.55 * q), kp, .08) for q in range(3)]; [kubus((.45, 4.6, 1.45), (x + s * 4.4, 0, z + .8 + 1.55 * q), kp, .08) for q in range(3) for s in (-1, 1)]; kubus((9.2, 4.8, .35), (x, 0, z + .1), kp, .05); isi(j, x, z + .55); kubus((8.4, 1.6, 4.4), (x, 1.2, z + 2.4), sg, .2); _gundukan(x, -.6, z + .25, 4.35, 2.1, sg, .10, 6, 60, 2.2); a = _acak(8 + j); _butiran([(x + a.uniform(-4.0, 4.0), a.uniform(-2.2, .6), z + .4 + a.uniform(0, 1.5), a.uniform(.08, .16)) for _ in range(160)], sg, 'butir serbuk', 0, (1.7, .7, .5))
        if i == 3:
            _bingkai7(x - 4.6, x + 4.6, z, z + 5.6, .95, bs, 4.4); isi(j, x, z + .75) if j == 0 else None
            if j == 1:
                with Kumpul() as g: isi(1, 0, 0)
                induk(g.isi, (x, 0, z + .95), (0, 0, 0), .84)
            kubus((9.8, 4.8, .95), (x, 0, z + 6.0), bs, .2)
    return _selesai(60, 0)
def _bingkai7(x0, x1, z0, z1, t, m, dalam): return lempeng([(x0, z1), (x0, z0), (x1, z0), (x1, z1), (x1 - t, z1), (x1 - t, z0 + t), (x0 + t, z0 + t), (x0 + t, z1)], dalam, m, (0, 0, 0), (pi / 2, 0, 0), tumpul=.06)
def sk7_rambat():
    """Empat batang 270 x 40 bersusun: tembaga, besi, kaca, kayu. Batangnya x 4 sampai 266, y 10 sampai 30."""
    X, Z = _xz(270, 160); M = (mat('tembaga rambat7', '#f0a27a', .16, logam=.9, lapis=.3), mat('besi rambat7', '#737a87', .45, logam=.9, benjol=.1, frek=12), mat('kaca rambat7', '#a9dcd6', .05, lapis=1, alfa=.7), kayu('kayu rambat7', '#d9a566', '#8a5228', .45, 'X', .5, .5)); [antara((X(4), 0, Z(20 + 40 * i)), (X(266), 0, Z(20 + 40 * i)), 1.0, m, tumpul=.15) for i, m in enumerate(M)]; return _selesai(27, 0)
def sk7_pembakar():
    """Pembakar spiritus menyala, 70 x 96; ujung apinya di (35, 6), pangkal apinya di y = 40."""
    X, Z = _xz(70, 96); k = _kc7(); tanpa_bayang(bubut([(0, Z(93)), (2.6, Z(93)), (2.9, Z(90)), (2.7, Z(76)), (1.5, Z(62)), (1.0, Z(58)), (1.0, Z(54))], k, seg=80, sudut=50)); bubut([(0, Z(91)), (2.55, Z(91)), (2.55, Z(79)), (0, Z(79))], cairan('spiritus7', '#7a6fe0', .7), seg=80); silinder(1.25, .9, (0, 0, Z(57)), baja('leher pembakar7', '#c99a45', .3), .1); silinder(.42, 1.6, (0, 0, Z(50)), mat('sumbu7', '#f4ead0', .95), .05)
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 30 for i in range(31)]]; bubut(lidah(3.7, 1.15), nyala_bahan('api luar rambat7', '#ff8a1e', 1.8, 1, .9, w2='#ffc24a'), (0, 0, Z(43)), seg=48, sudut=0); bubut(lidah(2.0, .62), nyala_bahan('api dalam rambat7', '#ffe9a8', 2.4, 1, .8), (0, -.3, Z(42)), seg=40, sudut=0); return _selesai(9.6, 0)
def sk7_lilin():
    """Paku yang ditempel dengan lilin, 30 x 50. Lilinnya di (15, 8)."""
    X, Z = _xz(30, 50); bola(.62, (0, 0, Z(8)), mat('lilin tempel7', '#f3a83c', .5, sss=.3, lapis=.3), (1.2, 1, .9)); b = baja('paku7', '#aab2c0', .25); antara((0, 0, Z(12)), (0, 0, Z(40)), .17, b); antara((0, 0, Z(40)), (0, 0, Z(47)), .17, b, .02); silinder(.5, .16, (0, 0, Z(12.5)), b, .03); return _selesai(5, 0)

# ---------- 9. angin pantai dan kaleng ----------
def sk7_pantai():
    """Pantai dari samping, 360 x 150: darat di kiri (permukaannya y = 84), laut di kanan (permukaannya y = 92); batasnya di x = 176."""
    X, Z = _xz(360, 150); ps = mat('pasir pantai7', '#e6c98f', .95, benjol=.4, frek=6, ragam=.3, gelap='#cfae72', frek2=1.5); P = [(-18.6, Z(156)), (X(214), Z(156)), (X(206), Z(120)), (X(188), Z(98)), (X(160), Z(86)), (X(110), Z(83)), (-18.6, Z(82))]; lempeng(P, 7, ps, (0, 0, 0), (pi / 2, 0, 0), tumpul=.12); kubus((10.4, 7.1, .35), (X(50), 0, Z(82)), mat('rumput pantai7', '#7fb552', .95, ragam=.3, gelap='#659a3e'), .12)
    lt = mat('laut pantai7', '#3f9fd6', .06, lapis=1, alfa=.88, ragam=.25, gelap='#2f86c2', frek2=.5); lempeng([(X(176), Z(92)), (X(190), Z(100)), (X(206), Z(122)), (X(213), Z(156)), (18.8, Z(156)), (18.8, Z(92))][::-1], 6.8, lt, (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); bu = mat('buih pantai7', '#ffffff', .8); [bola(.30, (X(180 + 9 * i), -3.3, Z(92) + .05 * sin(i * 2)), bu, (2.2, .5, .5), 20) for i in range(20) if i % 3 != 1]
    rumah(X(38), .2, Z(82), 4.4, 3.0, 2.4, '#f3e7d3', '#c25d3c'); _kelapa7(X(92), -.6, Z(83), 5.4); _kelapa7(X(124), .8, Z(84), 4.4); return _selesai(36, 0)
def sk7_jukung():
    """Perahu nelayan bercadik dari samping, haluannya ke kanan, 100 x 100. Garis airnya di y = 88."""
    X, Z = _xz(100, 100); induk([_jukung(0, 0, 0, '#d9493a', 0, 1.42, False)], (0, 0, Z(90))); return _selesai(10, 0)
def sk7_kaleng():
    """Tiga kaleng berisi air, sel 100 x 136: hitam, putih, mengilap. Badannya x 18 sampai 82, y 20 sampai 128."""
    X, Z = _xz(300, 136)
    for i, m in enumerate((mat('kaleng hitam7', '#1d2026', .75), mat('kaleng putih7', '#f7f7f2', .6), mat('kaleng kilap7', '#e4e8ee', .10, logam=1))):
        x = X(50 + 100 * i); bubut([(0, Z(128)), (3.1, Z(128)), (3.25, Z(126.5)), (3.1, Z(124)), (3.1, Z(26)), (3.25, Z(23)), (3.25, Z(20)), (3.0, Z(20)), (2.95, Z(26)), (0, Z(26))], m, (x, 0, 0), seg=128); silinder(2.9, .1, (x, 0, Z(25)), cairan('air kaleng7', '#6fbfe6', .8), .02)
    lampu((0, -20, 12), 2200, 16, '#ffffff', (0, 0, 0)); return _selesai(30, 10)
def sk7_api():
    """Api tungku balon, 50 x 80; pangkalnya di (25, 76)."""
    X, Z = _xz(50, 80); lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 30 for i in range(31)]]; bubut(lidah(7.0, 1.9), nyala_bahan('api luar balon7', '#ff7a1a', 1.9, 1, .9, w2='#ffc24a'), (0, 0, Z(77)), seg=48, sudut=0); bubut(lidah(4.0, 1.05), nyala_bahan('api dalam balon7', '#ffe9a8', 2.6, 1, .8), (0, -.4, Z(76)), seg=40, sudut=0); return _selesai(8, 0)

# ---------- latar diagram ----------
def sk7d_sepuluh():
    """Sepuluh anak berjajar, 360 x 120; tiap anak selebar 36, kakinya di y = 114 dan puncak kepalanya sekitar y = 40."""
    X, Z = _xz(360, 120); K = ('#8d5524', '#c98d62', '#e0b08a', '#a9713f'); B = (MERAH, '#f2b632', '#2f8f8a', '#7a4fd0', '#ee8a24', '#2f62d9', '#4e9a3a', '#c93a5e', '#5d6b82', '#e2574c'); C = ('#2f3f5f', '#6b4a2f', '#2f62d9', '#3c4654')
    for i in range(10):
        with Kumpul() as g: _tokoh_tua((0, 0, 0), .10 * (-1) ** i, 1, baju=B[i], celana=C[i % 4], kulit=K[(i * 3) % 4], gaya=('pendek', 'jilbab', 'ikal', 'kuncir', 'pendek', 'bob', 'jilbab', 'pendek', 'kuncir', 'ikal')[i], raut='senyum', tangan=(((-1.0, -.25, .35), (-.1, -.2, -1), (1, 0, 0), .3), ((1.0, -.25, .35), (.1, -.2, -1), (-1, 0, 0), .3)))
        induk(g.isi, (X(18 + 36 * i), 0, Z(114) + 2.98), (0, 0, 0), 1.24)
    return _selesai(36, 4)
def sk7d_jenis():
    """Enam bahan bersusun di kiri, 360 x 246; barisnya setinggi 41 dan bendanya x 6 sampai 58: air, es, minyak, aluminium, pasir, besi."""
    X, Z = _xz(360, 246); z = lambda i: Z(41 * i + 38); x = X(32); a = _acak(6)
    tanpa_bayang(wadah(1.55, 3.1, .14, _kc7(), (x, 0, z(0)), dasar=.2, bulat=.2)); silinder(1.4, 2.2, (x, 0, z(0) + .2), cairan('air jenis7', '#3f9fe0', .75), .05)
    e = mat('es jenis7', '#bfe6f8', .06, lapis=1, alfa=.85, pijar=.12); [kubus((1.7, 1.7, 1.6), (x + dx, dy, z(1) + dz), e, .25, (0, 0, q), 5) for dx, dy, dz, q in ((-1.0, 0, .8, .2), (1.0, .1, .8, -.25), (.05, 0, 2.3, .5))]
    tanpa_bayang(bubut([(0, 0), (.95, 0), (1.05, .12), (1.05, 1.8), (.45, 2.5), (.42, 3.0), (.36, 3.0), (.36, 2.5), (.92, 1.75), (.92, .14), (0, .14)], _kc7(), (x, 0, z(2)), seg=64)); bubut([(0, .15), (.9, .15), (.9, 1.5), (0, 1.5)], cairan('minyak jenis7', '#e2a51e', .85), (x, 0, z(2)), seg=64); silinder(.48, .4, (x, 0, z(2) + 2.95), mat('tutup minyak7', '#4e9a3a', .5), .08)
    al, bs = baja('aluminium jenis7', '#dfe3ea', .28), mat('besi jenis7', '#5d646f', .5, logam=.85, benjol=.15, frek=10); [kubus((3.6, 1.6, 1.0), (x + dx, 0, z(3) + dz), al, .16) for dx, dz in ((0, .5), (.25, 1.55))]; _gundukan(x, 0, z(4), 2.4, 2.5, mat('pasir jenis7', '#e0b873', .95, benjol=.8, frek=26, jarak=.05, ragam=.3, gelap='#c99a55', frek2=4), .06, 3, 60, 1.1)
    [silinder(1.55 - .0 * i, .85, (x + .12 * (-1) ** i, 0, z(5) + .9 * i), bs, .1, seg=80) for i in range(3)]; return _selesai(36, 6)
def sk7d_black():
    """Dua bola kaca tergantung di balok kayu, 360 x 200: kiri berisi es (pusat 100, 112), kanan berisi air (pusat 260, 112); jari-jarinya 38. Termometernya tercelup di leher bola kanan sampai y = 40."""
    X, Z = _xz(360, 200); ky = kayu('balok black7', '#a8703f', '#6b4123', .6, 'X', .45, .3); kubus((33, 1.6, 1.3), (0, .6, Z(12)), ky, .2); [kubus((1.3, 1.5, 17.6), (s * 15.6, .6, Z(104)), ky, .2) for s in (-1, 1)]; kubus((36, 6, 1.0), (0, 0, Z(195)), kayu('lantai black7', '#8a5a35', '#54331c', .6, 'X', .5, .2), .1); [kubus((3.4, 3.2, .8), (s * 15.6, .4, Z(188)), ky, .15) for s in (-1, 1)]
    k = _kc7('kaca black7'); tl = mat('tali black7', '#cbb48a', .9)
    for i, x0 in enumerate((100, 260)):
        x, z = X(x0), Z(112); R = 3.8; P = [(R * sin(q), -R * cos(q)) for q in [pi * j / 40 for j in range(37)]]; P = [p for p in P if not (p[1] > 0 and p[0] < .95)] + [(.95, 3.75), (.95, 5.0), (1.25, 5.2), (1.05, 5.3), (.8, 5.1), (.8, 3.6)]; tanpa_bayang(bubut(P, k, (x, 0, z), seg=96, sudut=50)); pipa([(x - 1.0, 0, z + 5.0), (x, 0, Z(20)), (x + 1.0, 0, z + 5.0)], .10, tl); pipa([(x + 1.05 * cos(q), 1.05 * sin(q), z + 4.75) for q in [2 * pi * j / 16 for j in range(16)]], .14, tl, siklik=True)
        if i == 0:
            e, ek = mat('es black7', '#aee0f6', .08, lapis=1, alfa=.9, pijar=.08, benjol=.15, frek=3), mat('keruh black7', '#ffffff', .9, alfa=.5, pijar=.2); q = [-pi / 2 + (pi / 2 + .45) * j / 24 for j in range(25)]; bubut([(3.55 * cos(u), 3.55 * sin(u)) for u in q] + [(0, 3.55 * sin(.45))], e, (x, 0, z), seg=80); bola(2.3, (x + .2, -.5, z - .6), ek, (1, .8, .8), 40, goyang=.12)
        else:
            q = [-pi / 2 + (pi / 2 + .45) * j / 24 for j in range(25)]; bubut([(3.55 * cos(u), 3.55 * sin(u)) for u in q] + [(0, 3.55 * sin(.45))], cairan('air black7', '#58b0e6', .72), (x, 0, z), seg=80); antara((x + .15, -.2, z - 1.6), (x + .15, -.2, z + 7.6), .2, mat('batang black7', '#eef4f8', .1, lapis=1)); antara((x + .15, -.42, z - 1.6), (x + .15, -.42, z + 5.2), .07, mat('raksa black7', '#c8302a', .3)); bola(.38, (x + .15, -.25, z - 1.8), mat('raksa black7', '#c8302a', .3))
    return _selesai(36, 0)
def _gelas_belah(X, Z, xc, luar, atas, bawah, t, m, dalam=4.4): """Gelas terbelah dengan dinding setebal t."""; return lempeng([(X(xc - luar), Z(atas)), (X(xc - luar), Z(bawah)), (X(xc + luar), Z(bawah)), (X(xc + luar), Z(atas)), (X(xc + luar - t), Z(atas)), (X(xc + luar - t), Z(bawah - t)), (X(xc - luar + t), Z(bawah - t)), (X(xc - luar + t), Z(atas))], dalam, m, (0, 0, 0), (pi / 2, 0, 0), tumpul=.10)
def sk7d_gelas():
    """Gelas tebal dan gelas tipis terbelah berisi air panas, 360 x 200. Gelas kiri x 40 sampai 140 (dinding 20), kanan x 236 sampai 320 (dinding 5); bibirnya y = 44, alasnya y = 178, permukaan airnya y = 74."""
    X, Z = _xz(360, 200); k = mat('kaca belah7', '#a5cfe0', .08, lapis=1, alfa=.78, pijar=.08); _gelas_belah(X, Z, 90, 50, 44, 178, 20, k); _gelas_belah(X, Z, 278, 42, 44, 178, 5, k); a = cairan('air panas belah7', '#ffb27a', .85)
    for x0, x1, b in ((60, 120, 158), (241, 315, 173)): kubus(((x1 - x0) / 10 - .02, 3.8, (b - 74) / 10), (X((x0 + x1) / 2), 0, Z((b + 74) / 2)), a, .05); [kepulan(X((x0 + x1) / 2) + d, -.2, Z(68), 3.4, .42, '#dfe7f2', 8, (.18, 0), .4, 3 + n) for n, d in enumerate((-1.4, 1.2))]
    r = mat('retak belah7', '#f7fdff', .2, pijar=1.2); [pipa([(X(x), -2.35, Z(y)) for x, y in P], .09, r, ujung=lambda t: 1.3 - .7 * t, ) for P in (((58, 152), (50, 140), (56, 126), (46, 112), (52, 98)), ((56, 126), (62, 118)), ((50, 140), (41, 136)), ((122, 156), (131, 146), (124, 132), (134, 120)), ((131, 146), (139, 150)), ((74, 160), (84, 170), (96, 165), (108, 174)))]
    kubus((36, 6, .8), (0, 0, Z(182)), kayu('meja belah7', '#d8a066', '#a9713f', .6, 'X', .5, .2), .1); return _selesai(36, 0)
def sk7d_bimetal():
    """Dua bilah bimetal terjepit di balok kayu, 360 x 170. Kiri: lurus, y = 62, x 34 sampai 158. Kanan: melengkung ke bawah karena dipanaskan, mulai (214, 62). Kuningan di atas, baja di bawah. Lilinnya di (262, 128)."""
    X, Z = _xz(360, 170); kn, bj = baja('kuningan bi7', '#f6c64e', .16), baja('baja bi7', '#8c95a5', .3); ky = kayu('balok bi7', '#c08a55', '#87582f', .7, 'Z', .5, .2)
    for i, x0 in enumerate((8, 188)):
        kubus((2.8, 4.0, 9.6), (X(x0 + 14), .4, Z(100)), ky, .2); kubus((3.4, 4.6, .8), (X(x0 + 14), .4, Z(152)), ky, .15); kubus((2.4, 3.2, 1.3), (X(x0 + 15), 0, Z(47)), ky, .15); silinder(.42, .35, (X(x0 + 14), 0, Z(40)), baja('sekrup bi7'), .08); L = 13.6; n = 60; q = lambda s: 0 if i == 0 else .062 * s
        def jalur(d):
            x, z, P = X(x0 + 16), Z(62), []; ds = L / n
            for j in range(n + 1): u = q(j * ds); P.append((x + d * sin(u), 0, z + d * cos(u))); x += ds * cos(u); z -= ds * sin(u)
            return P
        for d, m in ((.26, kn), (-.26, bj)): J = jalur(d); lembar(lambda u, v, J=J: (lambda p: (p[0], -1.3 + 2.6 * v, p[2]))(J[min(n, int(round(u * n)))]), n, 6, m, tebal=.5)
    x, y = X(262), 0; silinder(1.0, 2.2, (x, y, Z(163)), mat('lilin bi7', '#f6efe0', .45, sss=.35), .1); antara((x, y, Z(141)), (x, y, Z(135)), .07, mat('sumbu bi7', '#2d2a28', .8)); lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 30 for i in range(31)]]; bubut(lidah(3.0, .85), nyala_bahan('api bi7', '#ff8a1e', 1.8, 1, .9, w2='#ffc24a'), (x, y, Z(138)), seg=48, sudut=0); bubut(lidah(1.7, .45), nyala_bahan('api dalam bi7', '#ffe9a8', 2.4, 1, .8), (x, y - .3, Z(137)), seg=40, sudut=0); return _selesai(36, 0)
def sk7d_serat():
    """Serat wol diperbesar, 360 x 170: serat keriting saling silang dengan rongga udara di antaranya."""
    X, Z = _xz(360, 170); a = _acak(12)
    for i in range(30):
        w = ('#d9694a', '#c9583c', '#e58a5f')[i % 3]; q = a.uniform(-.75, .75); x0, z0 = a.uniform(-17, 17), a.uniform(-7.5, 7.5); y = a.uniform(-2.5, 2.5); f, k, A = a.uniform(0, 6), a.uniform(.55, .95), a.uniform(.5, 1.0); L = 26
        P = [(x0 + cos(q) * s - sin(q) * A * sin(k * s + f), y + .5 * cos(k * s + f), z0 + sin(q) * s + cos(q) * A * sin(k * s + f)) for s in [-L + 2 * L * j / 110 for j in range(111)]]; pipa(P, a.uniform(.26, .42), mat('serat7' + w, w, .85, benjol=.6, frek=9, jarak=.05, sss=.15))
    return _selesai(36, 0)
def sk7d_panci():
    """Panci kaca berisi air di atas kompor gas, 360 x 240. Rongga air x 96 sampai 236, y 96 sampai 180; apinya y 190 sampai 214. Sendok logam bersandar dari (126, 172) ke (286, 28)."""
    X, Z = _xz(360, 240); kubus((30, 7, 2.0), (X(166), 0, Z(229)), mat('kompor panci7', '#2f343f', .4, lapis=.6), .35); kubus((30.2, 7.2, .3), (X(166), 0, Z(219)), baja('tepi kompor7', '#aeb6c4'), .1); [kubus((.5, 5.5, 1.9), (X(x), 0, Z(206)), mat('dudukan panci7', '#1f242d', .5), .12) for x in (92, 240)]; kubus((15.6, .5, .45), (X(166), 1.4, Z(195)), mat('dudukan panci7', '#1f242d', .5), .12)
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]; [bubut(lidah(1.9 + .35 * sin(i * 2.1), .42), nyala_bahan('api panci7', '#1f63ff', 1.6, 1, .85, w2='#5fb0ff'), (X(112 + 12 * i), -.6 + .2 * (i % 2), Z(216)), seg=32, sudut=0) for i in range(10)]
    k = _kc7('kaca panci7'); tanpa_bayang(bubut([(0, Z(189)), (7.2, Z(189)), (7.6, Z(185)), (7.6, Z(72)), (7.9, Z(69)), (7.6, Z(68)), (7.2, Z(72)), (7.2, Z(182)), (7.0, Z(184)), (0, Z(184))], k, (X(166), 0, 0), seg=128, sudut=50)); silinder(7.05, (182 - 96) / 10, (X(166), 0, Z(182)), cairan('air panci7', '#58b0e6', .55), .05, seg=96); [pipa([(X(166) + s * 7.6, 0, Z(86)), (X(166) + s * 9.3, 0, Z(84)), (X(166) + s * 9.3, 0, Z(102)), (X(166) + s * 7.6, 0, Z(104))], .35, mat('gagang panci7', '#d9493a', .45, lapis=.4)) for s in (-1, 1)]
    b = baja('sendok panci7', '#d3d8e0', .18); antara((X(134), -1.0, Z(164)), (X(286), -1.0, Z(28)), .34, b, .30, tumpul=.2); bola(1.35, (X(128), -1.0, Z(168)), b, (1, .8, .55)); return _selesai(36, 0)
def sk7d_termos():
    """Termos terbelah, 360 x 300, sumbunya di x = 180. Selubung biru r 54 sampai 62 (x 118 sampai 242), y 74 sampai 288; dinding kaca luar r 43 sampai 48; ruang hampa r 33 sampai 43; dinding kaca dalam r 28 sampai 33; teh r sampai 28, y 122 sampai 256. Sumbat gabusnya y 66 sampai 96, tutupnya y 8 sampai 66."""
    X, Z = _xz(360, 300); T = lambda P, m, **a: bubut([(r / 10, Z(y)) for r, y in P], m, a0=0, a1=pi, seg=96, sudut=35, **a)
    lu, dl = mat('selubung termos7', '#2f62d9', .3, lapis=.7), mat('dalam selubung termos7', '#9fb6e6', .6); T([(0, 288), (62, 288), (62, 96), (44, 72), (36, 72), (36, 80), (54, 100), (54, 280), (0, 280)], lu)
    kl, kd = baja('perak termos7', '#eef3f8', .10), baja('perak dalam termos7', '#dfe7ef', .10); T([(24, 72), (30, 72), (30, 84), (48, 106), (48, 260), (38, 272), (0, 272), (0, 267), (36, 267), (43, 258), (43, 108), (25, 87), (24, 84)], kl); T([(18, 72), (24, 72), (24, 90), (33, 110), (33, 250), (26, 261), (0, 261), (0, 256), (24, 256), (28, 249), (28, 112), (19, 93), (18, 90)], kd)
    T([(0, 255.5), (23.8, 255.5), (27.8, 248.5), (27.8, 122), (0, 122)], mat('teh termos7', '#b5601e', .12, lapis=1, pijar=.10)); T([(0, 96), (16.5, 96), (17.8, 66), (0, 66)], mat('gabus termos7', '#d9a866', .95, benjol=.8, frek=14, jarak=.05, ragam=.4, gelap='#b98748', frek2=4))
    T([(48, 66), (48, 18), (40, 8), (0, 8), (0, 15), (37, 15), (42, 21), (42, 66)], lu); T([(36, 66), (50, 66), (50, 72), (36, 72)], baja('gelang termos7', '#c8ced8')); T([(6, 279), (30, 279), (30, 273), (6, 273)], mat('bantalan termos7', '#f2b632', .8))
    [kepulan(X(180) + d, .6, Z(119), 1.7, .30, '#ffffff', 5, (.05, 0), .5, 4 + n) for n, d in enumerate((-1.2, 1.2))]; lampu((0, -16, 6), 1500, 12, '#ffffff', (0, 0, 0)); return _selesai(36, 0)
