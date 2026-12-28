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
    X, Z = _xz(220, 270); g = mat('kaca pipa7', '#d3e4ee', .08, lapis=1); p, d = mat('papan pipa7', '#e9c98f', .5, lapis=.2, ragam=.1, gelap='#d9b274'), mat('muka pipa7', '#fffdf6', .6); kl = baja('klem pipa7', '#b9a06a', .3)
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
    x, h = C[2]; silinder(6.2, .7, (x, 0, h + z - .35), mat('rumput tempat7', '#8dbf5f', .95, ragam=.3, gelap='#6fa04a'), .2, seg=96); rumah(x - 1.2, .4, h + z + .3, 4.6, 2.8, 2.3, '#f3e7d3', '#c25d3c'); _kelapa7(x + 3.3, -.4, h + z + .3, 4.2); bola(1.05, (x - 4.6, 2.5, h + 3.6), pijar('matahari tempat7', '#ffcf4a', 1.7), seg=40)
    # panci mendidih
    x, h = C[3]; kubus((9.4, 4.6, .8), (x, 0, h + z + .2), mat('kompor tempat7', '#2f343f', .4, lapis=.6), .3); b = baja('panci tempat7', '#d3d8e0', .22); bubut([(0, 0), (2.9, 0), (3.1, .2), (3.1, 3.0), (3.3, 3.1), (3.3, 3.3), (2.9, 3.3), (2.85, .4), (0, .3)], b, (x, 0, h + z + 1.35), seg=96); [pipa([(x + s * 3.1, 0, h + z + 3.9), (x + s * 4.2, 0, h + z + 4.0), (x + s * 4.2, 0, h + z + 3.2), (x + s * 3.1, 0, h + z + 3.2)], .2, mat('pegangan tempat7', '#d9493a', .5)) for s in (-1, 1)]
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]; [bubut(lidah(.95, .24), nyala_bahan('api tempat7', '#1f63ff', 1.6, 1, .8, w2='#5fb0ff'), (x - 2.2 + .55 * i, -.6, h + z + .55), seg=28, sudut=0) for i in range(9)]
    silinder(2.85, .1, (x, 0, h + z + 4.25), cairan('air mendidih7', '#8fd0ef', .85), .02); [bola(a.uniform(.18, .36), (x + a.uniform(-2.3, 2.3), a.uniform(-1.8, .8), h + z + 4.4), mat('gelembung tempat7', '#eaf7fd', .05, lapis=1, alfa=.7), seg=20) for _ in range(16)]; [kepulan(x + d, -.2, h + z + 4.7, 2.7, .42, '#dfe7f2', 7, (.2, 0), .42, k) for d, k in ((-1.3, 3), (.9, 6))]
    return _selesai(28, 8)
def sk7_klinis():
    """Dua termometer kaca rebah, 340 x 140. Atas (pusat y = 35): termometer biasa. Bawah (y = 105): termometer demam. Kantong raksanya x 12 sampai 40, salurannya sampai x = 318; muka putih skalanya x 74 sampai 316, 11 di atas dan di bawah sumbu."""
    X, Z = _xz(340, 140); g = _kc7('kaca klinis7', '#8fb9ca')
    for i, y in enumerate((35, 105)):
        z = Z(y); kubus((24.4, .3, 2.3), (X(195), .9, z), mat('muka klinis7', '#fffdf4', .5), .4); tanpa_bayang(antara((X(46), 0, z), (X(322), 0, z), 1.55, g, tumpul=.3), antara((X(46), 0, z), (X(36), 0, z), 1.2, g, .95), kapsul_ujung(X(17), X(40), z, g)); antara((X(320), 0, z), (X(333), 0, z), 1.45, mat('tutup klinis7%d' % i, ('#ee8a24', '#2f62d9')[i], .4, lapis=.5), .9, tumpul=.3)
    return _selesai(34, 0)
def kapsul_ujung(x0, x1, z, m):
    o = bubut([(0, 0), (.45, .06), (.85, .35), (.98, .85), (.98, x1 - x0)], m, (x0, 0, z), rot=(0, pi / 2, 0), seg=64, tutup=False); return o

# ---------- 2. empat skala dan urutan suhu ----------
def sk7_empat():
    """Bak kaca dan empat termometer kosong, 360 x 250. Sumbu pipanya di x = 34, 120, 206, dan 292; rongganya dari y 22 sampai 200, pusat bola cairannya di y = 212 (jari-jari dalam 9). Papan angkanya 78 x 160 mulai y = 12. Isi bak x 10 sampai 350, y 186 sampai 240."""
    X, Z = _xz(360, 250); g, p, d = mat('kaca empat7', '#d3e4ee', .08, lapis=1), kayu('papan empat7', '#e2b578', '#b07c46', .8, 'Z', .5, .2), mat('muka empat7', '#fffdf6', .6)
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
    with Kumpul() as g: _tokoh_tua((0, 0, 0), .15, 1, baju='#f2b632', celana='#2f62d9', kulit='#c98d62', gaya='pendek', raut='senyum', tangan=(((-1.05, -.35, 2.15), (-.2, -.1, 1), (0, -1, 0), .05), ((.62, -.35, .10), (-.05, -.4, -1), (-1, 0, 0), .3)))
    induk(g.isi, (x, 0, h - .35), (0, 0, 0), 1.55); kubus((12, 12, 6), (x, 0, h + z - 3.02), mat('tutup bawah7', '#ffffff', 1), 0).is_holdout = True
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
        if i == 2: ps = mat('pasir bahan7', '#dfc08a', .95, benjol=1, frek=30, jarak=.06, ragam=.35, gelap='#c39c5c', frek2=6); kubus((9.3, 3.2, 5.5), (x, .1, Z(80.5)), ps, .06); lembar(lambda u, v: (x - 4.65 + 9.3 * u, -1.5 + 3.2 * v, Z(52) + .22 * noise.noise(V((u * 6, v * 2, 4)))), 60, 14, ps)
        if i == 3: kubus((9.0, 3.4, 6.0), (x, 0, Z(81)), mat('besi bahan7', '#737a87', .5, logam=.85, benjol=.15, frek=10, ragam=.25, gelap='#5b616d'), .25)
        if i == 4: kubus((9.0, 3.4, 6.0), (x, 0, Z(81)), mat('aluminium bahan7', '#dfe3ea', .34, logam=.95, benjol=.04, frek=40), .25)
    lampu((0, -20, 14), 3800, 16, '#ffffff', (0, 0, 0)); return _selesai(65, 0)
def sk7_bata():
    """Sebutir bata kalor yang membara, 56 x 34."""
    kubus((4.7, 2.2, 2.5), (0, 0, 0), mat('bata kalor7', '#ff8a24', .45, pijar=.55, ragam=.5, gelap='#ffb63d', frek2=1.2, benjol=.25, frek=8), .35, (0, 0, .18), 6); return _selesai(5.6, 6)
def sk7_ketel():
    """Ketel listrik kaca, 190 x 200. Isinya x 38 sampai 132, y 48 sampai 160. Lampu di alasnya digambar kode di (85, 186)."""
    X, Z = _xz(190, 200); k = _kc7('kaca ketel7'); x = X(85); h, b = mat('hitam ketel7', '#2b313d', .4, lapis=.5), baja('baja ketel7', '#c8ced8', .24); bubut([(4.7, Z(160)), (4.7, Z(46)), (4.95, Z(46)), (4.95, Z(161)), (4.7, Z(160))], k, (x, 0, 0), seg=128, sudut=50); bubut([(0, Z(161)), (4.7, Z(161)), (5.05, Z(160)), (5.15, Z(172)), (0, Z(172))], b, (x, 0, 0), seg=128); bubut([(0, Z(174)), (5.9, Z(174)), (6.1, Z(177)), (6.3, Z(194)), (0, Z(194))], h, (x, 0, 0), seg=128)
    bubut([(4.6, Z(48)), (5.1, Z(48)), (5.1, Z(38)), (4.4, Z(32)), (0, Z(29))], h, (x, 0, 0), seg=128); bola(.7, (x, 0, Z(24)), h, (1.2, 1, .8)); pipa([(x + 4.9, 0, Z(44)), (x + 7.4, 0, Z(44)), (x + 8.7, 0, Z(66)), (x + 8.5, 0, Z(120)), (x + 7.0, 0, Z(156)), (x + 4.9, 0, Z(160))], .62, h, ujung=lambda t: 1.2 - .5 * abs(2 * t - 1) ** 2 + .1); profil([(x - 4.7, Z(46)), (x - 7.0, Z(50)), (x - 4.8, Z(74))], 1.8, k, 0, .15); [kubus((.9 if i % 2 else 1.5, .05, .12), (x + 3.4, -3.55, Z(150 - 16 * i)), mat('garis ketel7', '#33507a', .6), 0) for i in range(7)]
    return _selesai(20, 0)
