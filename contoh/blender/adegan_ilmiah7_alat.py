"""Benda dan latar untuk alat di IPA 1 Kelas 7. Kecuali disebut lain, 1 satuan = 10 satuan SVG dan latarnya tembus."""
from math import hypot, sqrt, exp
from kit import *
from adegan_gerak import _selesai, kapsul, profil, cakram, cincin, mobil
from adegan_tekanan8 import _nn
from adegan_campuran8 import _acak, _kotak_sel
from adegan_tekanan8 import _boneka, _awan, _perahu_layar
from adegan_tatasurya7 import _bulan_fase, _laut7, _kelapa
from adegan_hayati import _gunung
from adegan_napas8 import _botol_plastik
from adegan_aljabar7 import _donat, _halus
from adegan_data import _gelas_teh
from adegan_fisika import pohon
from adegan_ipa10_ukur import _sorong_tetap, _sorong_geser, _mikro_rangka, _silinder_ukur, baja
from adegan_ipa10_reaksi import _neraca
from adegan_k11_kinetika import _stopwatch
from adegan_sampul8 import _angka
from adegan_ilmiah7 import _tabung_misteri, _manik, _spiritus, _reaksi, _kacamata, _parasut, _kanopi, _biji_kopi, _batu_kali, _kertas_remas, _neraca_badan, _neraca_lengan, _neraca_piring, _anting, _kotak_susu, MERAH, KUNING, BIRU, HIJAU, JINGGA
from kit_sma import kaca_jernih, cairan

V = Vector

# ---------- pelajaran 1 ----------
def il7_tabung():
    """Tabung kayu tertutup, lubang talinya di (+-10; +-1,5)."""
    _tabung_misteri(); return _selesai(21, 6)
def il7_tabung_belah():
    """Tabung yang sama, separuh depannya dibuka."""
    _tabung_misteri(True, False); return _selesai(21, 6)
def il7_manik():
    """Empat manik: merah, kuning, biru, hijau. Sel 3 satuan."""
    [_manik((x, 0, 0), 1.24, w) for x, w in zip(_kotak_sel(4, 3), (MERAH, KUNING, BIRU, HIJAU))]; return _selesai(12, 8)
def _penyu(x, y, z, rot, s=1):
    t = mat('tempurung', '#7d7a35', .45, lapis=.4, ragam=.7, gelap='#4c4a1f', frek=2.2, benjol=.25, frek2=1.6); k = mat('kulit penyu', '#9db26a', .7, ragam=.5, gelap='#6e8344', frek=9); c = mat('perut penyu', '#e8dca6', .7)
    with Kumpul() as g:
        lembar(lambda i, j: ((1.42 - .16 * cos(2 * pi * i)) * sin(pi / 2 * j) * cos(2 * pi * i), 1.12 * sin(pi / 2 * j) * sin(2 * pi * i), .22 + .66 * cos(pi / 2 * j) ** .8), 64, 20, t); bola(1, (0, 0, .24), c, (1.32, 1.08, .16)); g1 = mat('garis tempurung', '#c9c07a', .6)
        P = lambda a, q: ((1.42 - .16 * cos(a)) * sin(q) * cos(a) * 1.01, 1.12 * sin(q) * sin(a) * 1.01, .235 + .665 * max(0, cos(q)) ** .8); [pipa([P(a, q) for q in [.62 + .85 * i / 8 for i in range(9)]], .022, g1) for a in [2 * pi * i / 10 + .3 for i in range(10)]]; pipa([P(2 * pi * i / 48, .62) for i in range(48)], .022, g1, siklik=True)
        bola(.36, (1.78, 0, .44), k, (1.25, .92, .9)); antara((1.0, 0, .30), (1.7, 0, .42), .27, k); [bola(.055, (1.98, d, .54), mat('mata', '#1c1512', .2)) for d in (-.27, .27)]
        for d in (-1, 1): bola(1, (.95, d * 1.45, .16), k, (.98, .34, .09), rot=(d * -.12, 0, d * 2.05)); bola(1, (-1.35, d * .92, .14), k, (.55, .26, .08), rot=(0, 0, d * 2.5 + pi))
    return induk(g.isi, (x, y, z), rot, s)
def _jangkar(x, y, z, rot, s=1):
    m = mat('karat', '#b0592c', .95, benjol=.9, frek=9, jarak=.05, ragam=.8, gelap='#5f3626', frek2=2.6)
    with Kumpul() as g:
        antara((0, 0, 0), (0, 0, 3.5), .19, m, .15); antara((-1.05, 0, 2.9), (1.05, 0, 2.9), .12, m); [bola(.18, (d * 1.05, 0, 2.9), m) for d in (-1, 1)]; cincin(0, 0, 3.88, .34, .09, m); pipa([(-1.6, 0, 1.25), (-1.35, 0, .55), (-.65, 0, .02), (0, 0, -.12), (.65, 0, .02), (1.35, 0, .55), (1.6, 0, 1.25)], .19, m)
        [profil([(d * 1.66, 1.75), (d * 1.10, 1.05), (d * 1.98, .92)], .20, m, 0, .04) for d in (-1, 1)]
    return induk(g.isi, (x, y, z), rot, s)
def il7_pantai():
    """Pantai menjelang petang: gunung api, Bulan, perahu layar, penyu dan telurnya, jangkar berkarat, dan sampah plastik. 36 x 28 satuan."""
    S = lambda x, y: -.115 * (y - 2.6) + .10 * _nn(x * .4, y * .4) + .03 * _nn(x * 1.4, y * 1.4, 3); lembar(lambda i, j: (-24 + 48 * i, -10 + 17 * j, S(-24 + 48 * i, -10 + 17 * j)), 200, 90, mat('pasir pantai7', '#f3dcae', .95, benjol=.4, frek=24, jarak=.025, ragam=.3, gelap='#dcbd85', frek2=1.4)); _laut7('#3a95b8', 1.6, 300, 0, .06); lembar(lambda i, j: (-24 + 48 * i, 2.15 + .30 * sin(i * 19) + .16 * sin(i * 47 + 1) + .30 * j, .035), 200, 4, mat('buih', '#ffffff', .9), tebal=.03)
    _gunung(-30, 92, 36, 25, '#6f7f6a', -1, 5); [bola(1.6 + .75 * i, (-30 + 3.2 * i + (i % 3), 92, 26 + 1.9 * i), mat('asap gunung', '#e9e4e2', 1), (1.25, 1, .85), 32, goyang=.14, frek=1.6) for i in range(7)]; l = pijar('lava', '#ff6a2a', 3.2); [pipa([(-30 + a * q, 92 - 1.4 - 7.5 * q, 25.2 - 7.0 * q ** .8) for q in [.0 + .16 * i for i in range(8)]], .42, l) for a in (-1.4, 2.2)]
    _bulan_fase(3.3, (30, 88, 29), (-.55, -.75, -.15), 1.25, .3); _perahu_layar(4.6, 17, 1.15, MERAH, '#fff4df'); [_kelapa(x, y, S(x, y) - .1, t, d, s) for x, y, t, d, s in ((-13.5, 3.2, 7.4, 1.3, 1.15), (-15.2, 1.0, 6.0, .4, 1.05))]
    _penyu(-4.6, -2.5, S(-4.6, -2.5) - .02, (.06, 0, .55), 1.05); r = _acak(3); X, Y = -7.4, -3.3; lembar(lambda i, j: (X + 1.35 * j * cos(2 * pi * i), Y + .95 * j * sin(2 * pi * i), S(X, Y) + .02 + .26 * exp(-((j - .74) * 6) ** 2) - .10 * (1 - j) + (.0 if j < .98 else -.2)), 48, 14, mat('sarang', '#d9b67c', .95, benjol=.5, frek=20)); [bola(.20, (X + a, Y + b, S(X, Y) + c), mat('telur penyu', '#fffaf0', .5, sss=.2)) for a, b, c in ((-.42, .1, .10), (0, .22, .10), (.42, .1, .10), (-.2, -.2, .12), (.24, -.2, .12), (.0, .0, .34))]
    _jangkar(5.3, -2.3, S(5.3, -2.3) - .02, (-.22, .34, .30), 1.0); z = S(.6, .2); _botol_plastik((.9, .1, S(.9, .1) + .38), (0, pi / 2 - .06, .5), 2.7, '#9fd8ef', '#d9493a'); _botol_plastik((-1.2, .6, S(-.9, .8) + .33), (0, pi / 2, 2.4), 2.4, '#a9dcb8', '#2f6fd0'); lembar(lambda i, j: (1.6 + 1.7 * (i - .5) * (1 - .35 * j), 1.0 + .5 * (j - .5), S(1.6, 1.0) + .62 * j * (1 + .3 * sin(9 * i)) + .10 * sin(13 * i + 4 * j)), 40, 20, mat('kantong plastik', '#f4f7fb', .3, lapis=.4, alfa=.85), tebal=.015); lembar(lambda i, j: (1.6 + 1.7 * (i - .5) * (1 - .35 * j), 1.12 + .62 * (j - .5), S(1.6, 1.0) + .52 * j * (1 + .3 * cos(8 * i)) + .10 * cos(11 * i + 4 * j)), 40, 20, mat('kantong plastik', '#f4f7fb', .3, lapis=.4, alfa=.85), tebal=.015)
    [_awan(x, y, q, s, b) for x, y, q, s, b in ((9, 82, 30, 1.7, 1), (44, 90, 16, 1.5, 6))]; langit([(-1, '#e9c79a'), (0, '#ffdcb0'), (.12, '#f7d9c4'), (.45, '#8fb6e2'), (1, '#4f7fc4')], .72); matahari((.62, .45, -.45), 3.2, '#ffe2b8', 2); kamera((-.5, -15.6, 6.0), (-.5, 8, 2.95), 27); return dict(terang=.08)

# ---------- pelajaran 2 ----------
def _botol_kimia(x, y, w='#7a3b1c', s=1, sumbat=True, label=None, u=.34):
    with Kumpul() as g:
        bubut([(0, 0), (.62, 0), (.68, .06), (.68, 1.35), (.30, 1.75), (.27, 2.1), (.33, 2.14), (.33, 2.22), (0, 2.22)], mat('botol kimia' + w, w, .1, lapis=1, alfa=.93), sudut=50)
        if sumbat: silinder(.26, .34, (0, 0, 2.18), mat('sumbat kimia', '#2b303a', .5), .05)
        if label: bubut([(.69, .32), (.70, .34), (.70, 1.12), (.69, 1.14)], mat('label kimia', '#fbfaf2', .7), a0=-pi / 2 - 1.05, a1=-pi / 2 + 1.05); _angka(label, u, (0, -.735, .72), '#1d2540')
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def _meja_lab(aman):
    """Meja laboratorium dilihat dari depan atas. aman=False memuat enam bahaya."""
    kubus((44, 8.6, .4), (0, .9, -.2), mat('meja putih7', '#eef1f2', .35, lapis=.5), .08); kubus((44, .2, 5), (0, -3.32, -2.9), mat('muka meja', '#3f7f95', .6), .02); kubus((70, .3, 26), (0, 9.5, 8), mat('tembok lab', '#d5e6ea', .95), 0); [kubus((3.4, .2, 4.2), (x, 9.3, 8.2), mat('kaca lab', '#a9d3ea', .2, lapis=1), .02) for x in (-9.5, 9.5)]; [kubus(u, (x, 9.15, 8.2), mat('kusen lab', '#ffffff', .6), .02) for x in (-9.5, 9.5) for u in ((3.8, .14, .2), (.2, .16, 4.4))]
    k = dict(s=2.2, celana='#33415c', panjang=True, topi=_kacamata); p = V((.25, 2.35, 2.42)); q = p + 1.95 * (V((0, -.36, .93)) if aman else V((.84, .16, .52))); d = (q - p).normalized(); j = p + 1.35 * d; T = V((-1.45, 3.05, 2.0)); b = kayu('penjepit', '#c98f50', '#96622f'); _spiritus(.3, 2.35, .98); _reaksi(p, q, .21, .42); antara(tuple(j), tuple(T), .07, b); antara(tuple(j + V((0, .1, 0))), tuple(T + V((.5, .1, .06))), .05, b)
    _boneka((-3.45, 5.5, -.35), (-3.25, 5.2, 2.10), [tuple(T), (-2.7, 3.3, .25)], [(-3.3, 5.4, -3), (-3.6, 5.4, -3)], -.55, -.45, .16, baju='#f6f7f4', rambut='#2a1d18', kulit='#c98d62', **k); _boneka((4.95, 5.5, -.35), (4.75, 5.2, 2.10), [(3.9, 3.3, .25), (5.4, 3.3, .25)], [(4.8, 5.4, -3), (5.1, 5.4, -3)], pi + .55, pi + .42, .16, baju='#f6f7f4', kuncir=True, rambut='#17130f', kulit='#a86f48', **k)
    if aman: _botol_kimia(-7.4, 3.2, '#5a7fb8', 1.05, True, 'SPIRITUS', .235)
    else: _botol_kimia(-1.25, 1.35, '#5a7fb8', 1.05, False, 'SPIRITUS', .235); silinder(.27, .36, (-2.15, .75, .27), mat('sumbat kimia', '#2b303a', .5), .05, (pi / 2, 0, .6))
    if not aman:
        bubut([(0, .05), (1.0, .05), (1.45, .22), (1.5, .27), (1.4, .25), (1.0, .11), (0, .11)], mat('piring lab', '#fbf6ea', .3, lapis=.6), (-6.4, -.55, 0)); _donat(-6.4, -.55, .12, .92); _gelas_teh(-4.35, .35, 0, 2.3)
    r = _acak(12); kg = kaca_jernih('pecahan', '#5f9cb8', 1, .28, 1.3)
    def pecah(x, y, n, R, z=0):
        for i in range(n): a, e = r.uniform(0, 6.3), R * sqrt(r.random()); u = r.uniform(.16, .42); P = [(u * r.uniform(.6, 1.1) * cos(b_ + a), u * r.uniform(.6, 1.1) * sin(b_ + a)) for b_ in (0, 2.0, 4.1)]; profil(P, .05, kg, 0, .008); o = kol.objects[-1]; o.rotation_euler = (pi / 2 + r.uniform(-.35, .35), r.uniform(-.3, .3), a); o.location = (x + e * cos(a), y + .75 * e * sin(a), z + .07 + .05 * r.random())
    if aman: lembar(lambda i, j: (-1.95 + 1.9 * i, -2.55 + 1.30 * j, .05 + .38 * max(0, abs(2 * i - 1) - .86) * 5 + .36 * max(0, j - .85) * 6), 40, 30, mat('pengki', '#d9493a', .5, lapis=.3), tebal=.05); antara((-1.0, -1.25, .30), (-1.0, -.72, .50), .10, mat('pengki', '#d9493a', .5, lapis=.3)); pecah(-1.0, -1.90, 11, .55, .06); kubus((1.5, .30, .22), (.75, -1.95, .40), kayu('gagang sikat', '#c98f50', '#96622f'), .06, (0, 0, .3)); kubus((1.4, .26, .32), (.75, -1.95, .16), mat('bulu sikat', '#33415c', .95, benjol=.9, frek=60), .02, (0, 0, .3))
    else:
        pecah(-1.0, -1.45, 22, 1.25); bubut([(.62, 0), (.66, .05), (.66, .62), (.62, .62), (.60, .06)], kg, (-1.35, -1.25, .55), a0=.4, a1=4.3, rot=(1.45, 0, .5), tutup=False)
    _botol_kimia(2.55, -1.35, '#7a3b1c', 1.12, True, 'CUKA' if aman else None)
    # kompor listrik kecil, kabel, dan genangan
    kubus((2.5, 2.1, .55), (6.6, 1.35, .30), mat('kompor listrik', '#e8ebf0', .4, lapis=.4), .12); silinder(.82, .10, (6.6, 1.45, .58), mat('piringan kompor', '#3a3f4a', .5), .03); silinder(.16, .10, (7.4, .27, .30), mat('kenop', '#d9493a', .4), .03, (pi / 2, 0, 0)); kb = mat('kabel', '#23262e', .5)
    if aman: pipa([(5.5, .9, .12), (5.2, .4, .09), (5.0, -.2, .08)] + [(5.65 + (.62 - .02 * i) * cos(.55 * i + 2.9), -.95 + (.42 - .012 * i) * sin(.55 * i + 2.9), .08 + .012 * i) for i in range(26)], .075, kb)
    else:
        lembar(lambda i, j: (5.85 + 1.75 * j * cos(2 * pi * i) * (1 + .16 * sin(3 * 2 * pi * i + 1)), -1.15 + 1.0 * j * sin(2 * pi * i) * (1 + .16 * sin(2 * 2 * pi * i)), .012 + .035 * sqrt(max(0, 1 - j ** 6))), 90, 14, mat('genangan', '#8fd0ee', .02, lapis=1, alfa=.62)); pipa([(5.5, .9, .12), (5.0, .3, .09), (4.7, -.6, .08), (5.3, -1.15, .08), (6.0, -1.0, .08), (6.7, -1.2, .08), (7.2, -.9, .08)], .075, kb); kubus((.55, .40, .34), (7.4, -.82, .18), mat('steker', '#f4f5f7', .5), .08, (0, 0, .35)); [antara((7.65, -.82 + d, .2), (7.95, -.70 + d, .2), .045, baja('kaki steker', '#d9c27a', .3)) for d in (-.02, .16)]
    lampu((0, -7, 12), 1500, 6, '#ffffff', (0, 1, 0)); lampu((-9, -5, 8), 420, 4, '#fff0dc', (0, 1, 1)); lampu((9, -4, 8), 320, 4, '#e3ecff', (0, 1, 1)); langit([(-1, '#c9d6da'), (0, '#eef4f6'), (1, '#ffffff')], .45); kamera((0, -15.6, 10.4), (0, 1.7, 1.25), 38); return dict(terang=.06)
def il7_meja_bahaya():
    """Enam bahaya di meja laboratorium. 36 x 22 satuan, tidak tembus."""
    return _meja_lab(False)
def il7_meja_aman():
    """Meja yang sama setelah dibereskan. Kameranya sama dengan il7_meja_bahaya."""
    return _meja_lab(True)
def il7_rak():
    """Rak dua tingkat berisi delapan alat; sel 9 x 13 satuan. Atas: gelas ukur, gelas kimia, pipet tetes, termometer. Bawah: neraca, stopwatch, spatula, lup."""
    k = kayu('rak alat', '#d9a86a', '#b07c42', .5, 'X', .5, .25); kubus((36, .5, 26), (0, 4.6, 0), kayu('punggung rak', '#f0dcb8', '#dcc094', .4, 'X', .7, .05), 0); [kubus((35.0, 9, .8), (0, 0, z), k, .08) for z in (12.7, -.3, -12.75)]; [kubus((.8, 9.3, 26.4), (x, 0, 0), kayu('sisi rak', '#d9a86a', '#b07c42', .5, 'Z', .5, .25), .08) for x in (-17.7, 17.7)]; a, b = .1, -12.35; X = _kotak_sel(4, 8.9); kc = kaca_jernih('kaca rak', '#8fbccd', 1, .06, 1.8); st = kayu('dudukan rak', '#8a5a34', '#57351d', 1, 'X', .5, .3)
    with Kumpul() as g: _silinder_ukur(0, 0, 1.9, 4.0, .55)
    induk(g.isi, (X[0], -.5, a), (0, 0, 0), 2.25)
    wadah(2.6, 6.0, .14, kc, (X[1], -.5, a), bibir=.16); silinder(2.42, 3.0, (X[1], -.5, a + .2), cairan('air rak', '#7cc6ea', .7), .05); [kubus((1.0 if i % 2 else 1.5, .02, .09), (X[1] + .2, -3.08, a + 1.1 + .75 * i), mat('skala rak', '#ffffff', .6), 0) for i in range(6)]
    with Kumpul() as g: antara((0, 0, .5), (0, 0, 2.6), .10, kc, .26); antara((0, 0, 2.6), (0, 0, 7.0), .32, kc); bola(.75, (0, 0, 8.1), mat('karet pipet', '#d9493a', .5, lapis=.3), (1, 1, 1.35)); silinder(.40, .5, (0, 0, 6.75), mat('karet pipet', '#d9493a', .5, lapis=.3), .08); antara((0, 0, .6), (0, 0, 3.4), .07, cairan('isi pipet', '#7a5fd0', .9), .20)
    induk(g.isi, (X[2], -.4, a + .2), (0, 0, 0), 1.05); kubus((3.4, 2.6, .5), (X[2], -.4, a + .25), st, .1); kubus((3.4, .5, .5), (X[2], .6, a + 4.6), st, .1); [antara((X[2] + d, .6, a + .4), (X[2] + d, .6, a + 4.6), .2, st) for d in (-1.5, 1.5)]
    with Kumpul() as g: antara((0, 0, .8), (0, 0, 9.6), .42, kaca_jernih('kaca termo', '#dfe9f0', .9, .25, 1.4)); bola(.62, (0, 0, .7), mat('raksa merah', '#d9302c', .25, lapis=1)); antara((0, -.12, .7), (0, -.12, 6.0), .17, mat('raksa merah', '#d9302c', .25, lapis=1)); [kubus((.55 if i % 5 == 0 else .34, .03, .07), (.12, -.44, 1.9 + .42 * i), mat('skala termo', '#22304f', .6), 0) for i in range(17)]
    induk(g.isi, (X[3], -.4, a + .5), (0, .16, 0), 1.0); kubus((3.6, 2.6, .8), (X[3] + .3, -.4, a + .4), st, .15)
    with Kumpul() as g: _neraca(0, 0, '152 g', 1); bola(.62, (0, .2, 1.32), mat('jeruk rak', '#f08a24', .55, benjol=.35, frek=30, lapis=.2))
    induk(g.isi, (X[0], -.6, b), (0, 0, 0), 2.1); _stopwatch((X[1], -.9, b + 4.0), (pi / 2 - .12, 0, 0), 2.7)
    m = baja('spatula', '#cfd6e0', .22); bubut([(0, 0), (1.5, 0), (1.6, .1), (1.6, 5.0), (1.45, 5.0), (1.45, .15), (0, .15)], mat('gelas spatula', '#2f8f8a', .35, lapis=.6), (X[2], -.4, b)); antara((X[2] - .3, -.4, b + 1.5), (X[2] + .55, -.5, b + 7.6), .16, m); bola(1, (X[2] + .78, -.52, b + 9.1), m, (.62, .12, 1.6), rot=(0, .14, 0)); antara((X[2] + .5, -.2, b + 1.5), (X[2] - .85, -.1, b + 7.2), .14, m); kubus((.85, .10, 2.5), (X[2] - 1.12, -.1, b + 8.4), m, .05, (0, -.23, 0))
    r = baja('bingkai lup rak', '#c9a24a', .25); pipa([(X[3] + 2.35 * cos(t), -.6, b + 7.0 + 2.35 * sin(t)) for t in [2 * pi * i / 48 for i in range(48)]], .26, r, siklik=True); cakram(X[3], -.6, b + 7.0, 2.25, .25, kaca_jernih('lensa rak', '#a9d3e6', .95, .10, 2.2), .05); antara((X[3], -.6, b + 4.6), (X[3], -.6, b + .9), .42, kayu('gagang rak', '#7b4a2b', '#4f2d18', 1, 'Z')); silinder(1.5, .9, (X[3], -.6, b), st, .15)
    langit([(-1, '#cdb48c'), (0, '#fff3e0'), (1, '#e6effb')], .55); lampu((-10, -30, 18), 9000, 9, '#ffffff', (0, 0, 0)); lampu((18, -22, 6), 3200, 8, '#ffe6c4', (0, 0, 0)); kamera_datar(36, 5); return dict(terang=.06)

# ---------- pelajaran 3 ----------
def _tangga(n, tinggi):
    W = 33.6 / n
    for i in range(n): h = tinggi[i]; w = ('#f4cf86', '#eab766')[i % 2]; kubus((W - .10, 5, h), (-16.8 + W * (i + .5), 0, -8 + h / 2), kayu('anak tangga' + w, w, campur(w, '#a8703f', .35), .45, 'X', .5, .25), .12); kubus((W - .02, 5.3, .34), (-16.8 + W * (i + .5), 0, -8 + h + .06), kayu('pijakan', '#c98f50', '#96622f', .5, 'X', .45, .3), .1)
def il7_tangga7():
    """Tangga tujuh anak, menurun ke kanan. Puncak anak ke-i di z = 5,7 - 1,95 i, alasnya z = -8."""
    _tangga(7, [13.5 - 1.95 * i for i in range(7)]); return _selesai(34.4, 12, (0, 0, -1.0))
def il7_tangga3():
    """Tangga tiga anak untuk jam, menit, dan sekon. Puncaknya di z = 5,7; 0,7; -4,3."""
    _tangga(3, [13.5, 8.5, 3.5]); return _selesai(34.4, 12, (0, 0, -1.0))
def il7_pendaki():
    """Anak berransel yang berdiri menghadap kanan, telapaknya di z = 0, tingginya 6,4 satuan."""
    s = 2.18; _boneka((-.1, 0, 1.27 * s), (0, 0, 2.17 * s), [(.75 * s, -.42 * s, 1.55 * s), (.45 * s, .45 * s, 1.40 * s)], [(.18 * s, -.17 * s, 0), (-.20 * s, .17 * s, 0)], 0, -.45, .04, s, JINGGA, '#33415c', rambut='#17130f', kulit='#a5714a', pendek=True); kubus((.42 * s, .80 * s, .92 * s), (-.58 * s, 0, 1.78 * s), mat('ransel', '#2f8f8a', .7, benjol=.2, frek=14), .16 * s); kubus((.16 * s, .56 * s, .40 * s), (-.84 * s, 0, 1.60 * s), mat('saku ransel', '#e8b23c', .7), .07 * s); return _selesai(7.4, 6, (.2, 0, 3.35))
def il7_satuan():
    """Enam gambar besaran turunan, sel 8 satuan: lantai ubin, kardus, mobil melaju, neraca dengan dua kubus, bola di bidang miring, anak mendorong peti."""
    X = _kotak_sel(6, 8)
    with Kumpul() as g: [kubus((1.28, 1.28, .26), (-1.95 + 1.3 * i, -1.95 + 1.3 * j, 0), mat('ubin' + 'ab'[(i + j) % 2], ('#f3ead6', '#7fb3a8')[(i + j) % 2], .25, lapis=.6), .04) for i in range(4) for j in range(4)]
    induk(g.isi, (X[0], 0, -.2), (0, 0, .62), .98)
    c = mat('kardus7', '#c99a62', .85, benjol=.12, frek=30)
    with Kumpul() as g: kubus((3.9, 2.9, 2.7), (0, 0, 0), c, .06); kubus((3.93, .5, .03), (0, 0, 1.36), mat('lakban', '#e9d3a6', .35, lapis=.4), 0); kubus((.03, .5, .9), (-1.96, 0, .92), mat('lakban', '#e9d3a6', .35), 0)
    induk(g.isi, (X[1], 0, -.1), (0, 0, .62))
    with Kumpul() as g: mobil(0, 0, MERAH)
    induk(g.isi, (X[2] + .8, 0, -1.55), (0, 0, 0), 1.35); [kapsul((X[2] - 3.5 + d, -.5, z), (X[2] - 2.35 + d, -.5, z), .07, mat('garis laju', '#8fa3c8', .6)) for d, z in ((.1, .5), (-.25, -.25), (.15, -.95))]
    b = baja('neraca kubus', '#c9a24a', .25); a = .16; bubut([(0, 0), (1.3, 0), (1.3, .2), (.25, .5), (.14, .7), (0, .7)], b, (X[3], .6, -1.75)); antara((X[3], .6, -1.2), (X[3], .6, 1.75), .13, b); bola(.2, (X[3], .6, 1.8), b); antara((X[3] - 2.3 * cos(a), .6, 1.6 - 2.3 * sin(a)), (X[3] + 2.3 * cos(a), .6, 1.6 + 2.3 * sin(a)), .09, b)
    for d, m in ((-1, baja('kubus logam', '#aeb6c4', .3)), (1, mat('kubus gabus', '#e6c08a', .95, benjol=.9, frek=16, ragam=.5, gelap='#b98a50'))): x, z = X[3] + d * 2.3 * cos(a), 1.6 + d * 2.3 * sin(a) - 2.1; [antara((x, .6, z + 2.1), (x + e * .95, .6, z), .025, b) for e in (-1, 1)]; silinder(1.1, .12, (x, .6, z - .1), b, .04); kubus((1.05, 1.05, 1.05), (x, .6, z + .55), m, .05)
    profil([(X[4] - 3.4, -1.8), (X[4] + 3.4, -1.8), (X[4] - 3.4, 1.0)], 2.0, kayu('bidang miring', '#d9a86a', '#b07c42', .8), 0, .05); n = V((2.8, 0, 6.8)).normalized()
    for i, q in enumerate((.04, .10, .28, .60)): P = V((X[4] - 3.1, -.3, .88)) + q * 1.42 * V((4.9, 0, -2.02)) + .52 * n; bola(.52, tuple(P), mat('bola%d' % i, BIRU, .25, lapis=.8, alfa=(.25, .4, .6, 1)[i]))
    kubus((2.5, 2.2, 2.3), (X[5] + 1.7, 0, -.60), kayu('peti', '#c98f50', '#96622f', .8, 'X', .55, .2), .06); [kubus((2.56, .1, .26), (X[5] + 1.7, -1.1, z), kayu('papan peti', '#a8703f', '#7a4a28', .8), .03) for z in (-1.55, .35)]
    with Kumpul() as g: _boneka((-.35, 0, 1.05), (.45, 0, 1.85), [(1.32, -.32, 1.62), (1.32, .32, 1.62)], [(-.35, -.16, 0), (-1.25, .16, .05)], 0, 0, -.1, 1, HIJAU, '#33415c', kulit='#c98d62', pendek=False)
    induk(g.isi, (X[5] - 1.15, -.3, -1.75), (0, 0, 0), 1.22); return _selesai(48, 22, (0, 0, -.15))

# ---------- pelajaran 4: kubus 1 dm berusuk 1,5 satuan, diputar 30 derajat, kamera 25 derajat ----------
E, F = 1.5, rad(30)
def _dm(a, b, n, m, w='#7fc0ea'):
    A, B = V((cos(F), sin(F), 0)) * E, V((-sin(F), cos(F), 0)) * E; k = mat('kotak liter', w, .35, lapis=.5)
    [kubus((E * .955,) * 3, tuple(A * (i + .5) + B * (j + .5) + V((0, 0, E / 2))), k, .06, (0, 0, F)) for i in range(n) for j in range(m)]; _lp(); p = A * n / 2 + B * m / 2 + V((0, 0, E / 2)); return tuple(p)
def _lp(): langit([(-1, '#b9c3cf'), (0, '#ffffff'), (1, '#dfeaf8')], .62); matahari((.45, .55, -.75), 2.3, '#fff3e0', 6)
def il7_dm_satu(): p = _dm(0, 0, 1, 1); kamera_datar(2.6, 25, p); return dict(tembus=True)
def il7_dm_baris(): p = _dm(0, 0, 10, 1); kamera_datar(14.4, 25, p); return dict(tembus=True)
def il7_dm_lapis(): p = _dm(0, 0, 10, 10); kamera_datar(21, 25, p); return dict(tembus=True)
def il7_anak_susu():
    """Anak setinggi 1,35 m di skala kotak 1 dm, memegang kotak susu 1 liter. Telapaknya di z = 0."""
    with Kumpul() as g: P = (1.0, -.62, 1.35); _boneka((0, 0, 1.97), (.08, 0, 3.42), [(.98, -.40, 1.36), (.92, .42, 1.42)], [(.22, -.22, 0), (-.18, .22, 0)], -.25, -.12, .16, 1.55, KUNING, '#33415c', rambut='#17130f', kulit='#a5714a', kuncir=True, pendek=True); _kotak_susu((1.22, -.1, 1.02), .62, -.25)
    induk(g.isi, (0, 0, 0), (0, 0, 0), 4.55); _lp(); kamera_datar(21.6, 25, (2.0, 0, 11.0)); return dict(tembus=True, terang=.1)
def il7_jalan():
    """Latar jalan dari samping, 36 x 13 satuan. Permukaan jalan di z = 0."""
    kubus((60, 6, 8), (0, -5.0, -4.05), mat('tepi jalan', '#a9cf7c', .95, ragam=.35, gelap='#86b95a', frek=1.4, benjol=.4), 0); kubus((60, .5, .3), (0, -1.75, .06), mat('kerb', '#d3d6dc', .8), .05); kubus((60, 9, .3), (0, 2.6, -.15), mat('aspal', '#5b6270', .95, benjol=.3, frek=26), 0); kubus((60, .14, .02), (0, 1.9, .01), mat('marka tepi', '#f4f4ee', .7), 0); kubus((60, .5, .3), (0, 7.2, .1), mat('kerb', '#d3d6dc', .8), .05); kubus((60, 14, .3), (0, 14.4, -.05), mat('rumput jalan', '#86b95a', .95, ragam=.4, gelap='#6aa045', frek=2, benjol=.5), 0); r = _acak(4)
    [pohon(-15.5 + 6.2 * i + r.uniform(-1, 1), 13 + r.uniform(-1.5, 1.5), 0, r.uniform(.78, .98)) for i in range(6)]; kubus((90, .3, 40), (0, 24, 10), pijar('langit jalan', '#9fd3f7', 1.25), 0); [_awan(x, 22, z, .55, b) for x, z, b in ((-11, 6.4, 1), (3, 7.6, 4), (13.5, 5.9, 7))]
    langit([(-1, '#9fb08a'), (0, '#eaf4fb'), (1, '#a9cdf0')], .7); matahari((.45, .5, -.75), 2.8, '#fff1dc', 3); kamera_datar(36, 7, (0, 0, 3.4)); return dict(terang=.05)
def il7_mobil(): mobil(0, 0, MERAH, 1); return _selesai(4.4, 5, (0, 0, .95))

# ---------- pelajaran 5 ----------
def il7_gelas_ukur():
    """Gelas ukur kosong: dasar dalamnya z = 0, jari-jari dalam 3,8, tinggi 22. Tanpa skala."""
    k = kaca_jernih('gelas ukur7', '#7fb2c6', 1, .05, 2.2); bubut([(3.8, 0), (3.8, 21.6), (4.15, 22.0), (4.2, 21.9), (4.02, 21.4), (4.02, -.3), (0, -.3), (0, 0), (3.8, 0)], k, sudut=50); bubut([(0, -1.6), (5.9, -1.6), (6.1, -1.4), (6.1, -1.0), (5.7, -.8), (4.2, -.35), (0, -.3)], mat('kaki gelas', '#3f7fb0', .3, lapis=.7), sudut=40); return _selesai(25, 4, (0, 0, 10.3))
def il7_batu_tali():
    """Batu yang diikat benang; pusatnya di (0, 0), benangnya disambung oleh kode dari z = 3,6."""
    m = mat('batu alat', '#97918a', .9, benjol=.45, frek=1.6, jarak=.18, ragam=.45, gelap='#6c665f', frek2=.5); bola(3.3, (0, 0, 0), m, (1.10, .95, .92), 72, (.2, .3, .5), goyang=.12, frek=.28); s = mat('benang7', '#fbf6ea', .9); pipa([(3.55 * cos(a), -.4 + 3.3 * sin(a), .35 * cos(a)) for a in [2 * pi * i / 40 for i in range(40)]], .12, s, siklik=True); pipa([(3.55 * cos(a) * .10, 3.3 * cos(a), 3.35 * sin(a)) for a in [2 * pi * i / 40 for i in range(40)]], .12, s, siklik=True); bola(.32, (0, 0, 3.35), s); return _selesai(8.4, 8)
def il7_mata():
    """Mata yang melihat ke kanan; pupilnya di (1,6; 0)."""
    k = mat('kulit mata', '#d9a27a', .6, sss=.15)
    with Kumpul() as g: bola(1.7, (0, 0, 0), mat('putih mata', '#fdfdfb', .15, lapis=1)); [bola(1.7, (.04 * i, 0, 0), mat('iris%d' % i, w, .2, lapis=1), (1, 1, 1)) for i, w in ()]; bubut([(0, 1.62), (.42, 1.60), (.86, 1.47), (.86, 1.52), (.4, 1.70), (0, 1.73)], mat('iris mata', '#7a4a28', .25, lapis=1, ragam=.4), rot=(0, pi / 2, 0)); bubut([(0, 1.70), (.40, 1.66), (.40, 1.69), (0, 1.76)], mat('pupil', '#14100e', .1, lapis=1), rot=(0, pi / 2, 0))
    induk(g.isi, (0, 0, 0), (0, 0, -.62)); bubut([(1.74 * cos(a), 1.74 * sin(a)) for a in [pi / 2 * (.30 + .70 * i / 14) for i in range(15)]], k, rot=(0, -.10, 0)); bubut([(1.74 * cos(a), -1.74 * sin(a)) for a in [pi / 2 * (.50 + .50 * i / 14) for i in range(15)]], k, rot=(0, .08, 0)); [pipa([(1.62 * cos(a), 1.62 * sin(a), .72), (2.0 * cos(a), 2.0 * sin(a), 1.02), (2.25 * cos(a), 2.25 * sin(a), 1.45)], .045, mat('bulu mata', '#2a1d18', .8)) for a in [-1.75 + .28 * i for i in range(7)]]; return _selesai(5.2, 6)
def il7_neraca_badan():
    """Alas, penyangga piring, dan jarum penunjuk nol. Engsel di (-6,4; 2,2)."""
    _neraca_badan(); return _selesai(35, 8, (.3, 0, -1.4))
def il7_neraca_lengan(): _neraca_lengan(); return _selesai(24, 8, (4.2, -1, 2.2))
def il7_neraca_piring(): _neraca_piring(); return _selesai(11, 8, (0, 0, -.5))
def il7_anting(): _anting(); return _selesai(3.4, 8, (0, -1, 0))
def il7_benda_timbang():
    """Tiga benda, sel 9 satuan, alasnya z = 0: apel (garis tengah 5,4), batu (2,8), mangga (7,6)."""
    X = _kotak_sel(3, 9); T = [(.02, .30, 0), (.8, .02, 0), (1.7, .25, 0), (2.55, 1.6, 0), (2.68, 3.0, 0), (2.1, 4.35, 0), (1.1, 4.75, 0), (.35, 4.3, 0), (.02, 4.0, 0)]
    def f(i, j): r, z, _ = _halus(T, j); a = 2 * pi * i; return X[0] + r * (1 + .025 * cos(5 * a)) * cos(a), r * (1 + .025 * cos(5 * a)) * sin(a), z
    lembar(f, 72, 40, mat('apel7', '#cf3327', .3, lapis=.6, ragam=.7, gelap='#e8a03c', frek2=.35)); pipa([(X[0], 0, 4.0), (X[0] + .1, 0, 4.8), (X[0] + .4, 0, 5.5)], .11, kayu('tangkai apel', '#6b4a2c', '#4a3018')); lembar(lambda i, j: (X[0] + .3 + 1.7 * i, -.55 * sin(pi * i) * (2 * j - 1), 5.0 + .55 * sin(pi * i * .8) - .12 * (2 * j - 1) ** 2), 16, 8, mat('daun apel', '#5aa044', .6), tebal=.05)
    _batu_kali((X[1], 0, 1.15), 1.32, 2, '#97918a'); bola(3.05, (X[2], 0, 2.75), mat('mangga7', '#efb13a', .35, lapis=.5, ragam=.8, gelap='#7fa23c', frek2=.28), (1.24, .92, .92), 64, (0, .22, 0)); pipa([(X[2] + 3.2, 0, 2.3), (X[2] + 3.9, 0, 2.5)], .13, kayu('tangkai apel', '#6b4a2c', '#4a3018')); return _selesai(27, 8, (0, 0, 3.4))
def il7_lampu():
    """Lampu tanda mulai, sel 10 satuan: mati, merah menyala, hijau menyala."""
    for i, x in enumerate(_kotak_sel(3, 10)):
        kubus((6.4, 3.2, 11.6), (x, 0, 1.6), mat('kotak lampu', '#2b3140', .5, lapis=.4), .7); kubus((1.2, 1.2, 3), (x, 0, -5.4), baja('tiang lampu', '#8b94a5', .35), .1); kubus((5.4, 3.6, .8), (x, 0, -7.2), mat('alas lampu', '#3b4356', .5), .2)
        for z, w, on in ((4.3, '#ff3b30', i == 1), (-1.1, '#35d06a', i == 2)): bubut([(2.0, 0), (2.35, 0), (2.35, .9), (2.0, .9), (2.0, 0)], mat('bibir lampu', '#1c212c', .5), (x, -1.6, z), rot=(pi / 2, 0, 0)); bola(2.0, (x, -1.45, z), pijar('nyala' + w, w, 1.5) if on else mat('kaca mati' + w, campur(w, '#20242e', .72), .2, lapis=1), (1, .45, 1)); on and titik((x, -4.6, z), 260, w, .5)
    return _selesai(30, 4, (0, 0, .2))

# ---------- pelajaran 6: 1 mm = 0,3 satuan di jangka sorong dan 0,4 satuan di mikrometer ----------
def il7_sorong_tetap(): _sorong_tetap(baja('baja', '#cfd4dd', .3)); return _selesai(36, 0, (15.2, 0, -.8))
def il7_sorong_geser(): _sorong_geser(baja('baja geser', '#b9c0cd', .34), mat('hitam', '#2b2f38', .5, lapis=.3)); return _selesai(9, 0, (3.9, 0, -.8))
def il7_benda_sorong():
    """Tiga benda untuk rahang jangka sorong, sel 10 satuan: biji kopi (lebar 6,8 mm), kancing (17,4 mm), tutup botol (28,6 mm)."""
    X = _kotak_sel(3, 10); _biji_kopi((X[0], 0, 0), (pi / 2, pi / 2, 0), 2.04 / .74, 0); w = mat('kancing', '#2f8f8a', .3, lapis=.8); lempeng_kancing(X[1], 5.22 / 2, w); m = mat('tutup botol', '#d9493a', .35, lapis=.6)
    R = 8.58 / 2; bubut([(0, -.9), (R - .35, -.9), (R - .08, -.7), (R - .08, .9), (R - .4, .9), (R - .4, -.55), (0, -.55)], m, (X[2], 0, 0), rot=(-pi / 2, 0, 0)); [antara((X[2] + (R - .06) * cos(a), -.75, (R - .06) * sin(a)), (X[2] + (R - .06) * cos(a), .85, (R - .06) * sin(a)), .06, m, seg=6) for a in [2 * pi * i / 60 for i in range(60)]]; return _selesai(30, 0)
def lempeng_kancing(x, r, w):
    bubut([(0, 0), (r * .70, 0), (r * .78, -.12), (r * .94, -.10), (r, .05), (r * .94, .28), (0, .28)], w, (x, 0, 0), rot=(-pi / 2, 0, 0)); [cakram(x + a, -.03, b, .30, .1, mat('lubang kancing', '#0f3f3c', .8), .02) for a in (-.52, .52) for b in (-.52, .52)]
def il7_mikro_rangka(): _mikro_rangka(mat('rangka', '#3b6ea8', .4, lapis=.6), baja('baja', '#d3d8e0', .25)); return _selesai(36, 0, (14.5, 0, -1.6))
def _mikro_putar():
    k, g = baja('baja', '#d3d8e0', .25), baja('selubung', '#b4bccb', .3); antara((0, 0, 0), (14.5, 0, 0), .72, k); antara((14.0, 0, 0), (15.0, 0, 0), 1.12, g, 1.5); antara((15.0, 0, 0), (21.4, 0, 0), 1.5, g)
    for i in range(36): a = 2 * pi * i / 36; antara((17.6, 1.5 * cos(a), 1.5 * sin(a)), (21.2, 1.5 * cos(a), 1.5 * sin(a)), .075, g, seg=8)
    antara((21.4, 0, 0), (23.4, 0, 0), .8, k)
def il7_mikro_putar():
    """Poros, selubung putar, dan gerigi. x = 0 di ujung poros."""
    _mikro_putar(); return _selesai(24, 0, (11.8, 0, 0))
def il7_bagian_sorong():
    """Jangka sorong utuh menjepit kancing 17,4 mm, untuk diagram bernama 360 x 180 satuan SVG. x = 0 di angka 0 skala utama."""
    _sorong_tetap(baja('baja', '#cfd4dd', .3))
    with Kumpul() as h: _sorong_geser(baja('baja geser', '#b9c0cd', .34), mat('hitam', '#2b2f38', .5, lapis=.3))
    induk(h.isi, (5.22, 0, 0))
    with Kumpul() as h: lempeng_kancing(0, 2.61, mat('kancing', '#2f8f8a', .3, lapis=.8))
    induk(h.isi, (2.61, 0, -3.2)); return _selesai(36, 0, (15.2, 0, -.8))
def il7_bagian_mikrometer():
    """Mikrometer utuh menjepit manik 4,27 mm, untuk diagram bernama 360 x 170 satuan SVG. x = 0 di landasan."""
    _mikro_rangka(mat('rangka', '#3b6ea8', .4, lapis=.6), baja('baja', '#d3d8e0', .25))
    with Kumpul() as h: _mikro_putar()
    induk(h.isi, (4.27 * .4, 0, 0)); bola(.854, (.854, 0, 0), mat('manik7', '#7a4fc4', .15, lapis=1)); return _selesai(36, 0, (14.5, 0, -1.0))
def il7_benda_mikro():
    """Tiga benda untuk mikrometer, sel 6 satuan: kawat (1,62 mm), karton (0,38 mm), manik (4,27 mm)."""
    X = _kotak_sel(3, 6); c = mat('kawat7', '#c9713a', .3, logam=.9); antara((X[0], 0, -2.6), (X[0], 0, 2.6), .324, c); kubus((.152, 2.4, 5.0), (X[1], 0, 0), mat('karton7', '#c99a62', .9), .01); R = 4.27 * .2; bubut([(.22, -R * .86), (R * .55, -R * .84), (R * .93, -R * .45), (R, 0), (R * .93, R * .45), (R * .55, R * .84), (.22, R * .86), (.22, -R * .86)], mat('manik7', '#7a4fc4', .15, lapis=1), (X[2], 0, 0), sudut=60); return _selesai(18, 0)

# ---------- pelajaran 7 sampai 9 ----------
def il7_kain():
    """Kain dan tali parasut, sel 12 satuan: biru dan jingga. Jari-jari 5; tepi kain z = 0, simpul talinya z = -8,75."""
    for x, w in zip(_kotak_sel(2, 12), (BIRU, JINGGA)):
        with Kumpul() as g: _kanopi(5, w, '#fbf3e2'); t = mat('tali parasut', '#f7f1e2', .8); [antara((5 * cos(a), 5 * sin(a), 0), (0, 0, -8.75), .06, t) for a in [2 * pi * k / 12 for k in range(12)]]
        induk(g.isi, (x, 0, 0), (0, 0, .13))
    return _selesai(24, 8, (0, 0, -2.8))
def il7_orang_kayu():
    """Orang-orangan kayu, sel 4 satuan: biru dan jingga. Puncak kepalanya z = 0."""
    for x, w in zip(_kotak_sel(2, 4), (BIRU, JINGGA)): bola(.62, (x, 0, -.62), mat('kepala kayu', '#e8c196', .5, lapis=.3)); bubut([(0, 0), (.85, 0), (.92, .2), (.55, 1.9), (0, 2.1)], mat('badan kayu' + w, w, .4, lapis=.5), (x, 0, -3.1)); [bola(.075, (x + d, -.60, -.55), mat('mata', '#1c1512', .2)) for d in (-.2, .2)]
    return _selesai(8, 8, (0, 0, -1.6))
def il7_ring(): c = baja('cincin beban', '#aab2c0', .28); bubut([(.5, 0), (1.05, 0), (1.12, .08), (1.12, .42), (1.05, .5), (.5, .5), (.42, .42), (.42, .08), (.5, 0)], c, (0, 0, -.25)); return _selesai(2.6, 14)
def il7_latar_parasut():
    """Dinding sekolah dengan pintu setinggi 2 m untuk pembanding dan halaman rumput. 48 x 45,3 satuan; 6 satuan = 1 m; tanah di z = 0."""
    kubus((70, .5, 52), (0, 4, 26), mat('dinding sekolah', '#f7eedb', .95, benjol=.12, frek=7), 0); kubus((70, .7, 3.0), (0, 3.9, 1.5), mat('kaki dinding7', '#9cc0b8', .9), .05); kubus((6.0, .5, 12.4), (0, 3.75, 6.2), mat('kusen pintu', '#fdfdf8', .6), .08); kubus((5.0, .4, 11.7), (0, 3.6, 5.85), kayu('daun pintu', '#c98f50', '#a87239', .4, 'Z', .5, .2), .04); [kubus((3.6, .3, h), (0, 3.45, z), kayu('panel daun', '#b87f44', '#96622f', .4, 'Z', .5, .2), .12) for z, h in ((3.1, 4.4), (8.6, 4.6))]; bola(.28, (1.9, 3.2, 5.7), baja('gagang7', '#d9a441', .25))
    for x in (-4.1, 4.1): kubus((6.4, .5, 6.4), (x, 3.75, 20.5), mat('kusen pintu', '#fdfdf8', .6), .08); kubus((5.6, .4, 5.6), (x, 3.62, 20.5), mat('kaca sekolah', '#a9cfe0', .1, lapis=1), .02); [kubus(u, (x, 3.4, 20.5), mat('kusen pintu', '#fdfdf8', .6), .02) for u in ((.3, .2, 5.6), (5.6, .16, .3))]
    kubus((70, 40, .4), (0, -14, -.2), mat('halaman', '#86b95a', .95, benjol=.9, frek=6, ragam=.4, gelap='#6aa045', frek2=1.2), 0); rumput(-25, 25, -3, 3.3, 6800, mat('helai halaman', '#77ab4c', .9, ragam=.5), (.25, .6), 0, .07)
    langit([(-1, '#9fb08a'), (0, '#f4f8fb'), (1, '#cfe2f6')], .75); matahari((.42, .60, -.62), 2.4, '#fff1dc', 4); kamera_datar(48, 6, (0, 0, 19.4)); return dict(terang=.05)
def il7_percobaan():
    """Dua percobaan, sel 18 satuan: dua gelas teh (satu bertutup) dengan termometer, dan bola tenis di samping mistar."""
    X = _kotak_sel(2, 18)
    kc = kaca_jernih('gelas teh7', '#9fc6d4', .9, .05, 2.0); th = cairan('teh7', '#b5531a', .9, .05)
    for d, tutup in ((-3.9, True), (3.9, False)):
        x = X[0] + d; wadah(2.35, 5.2, .13, kc, (x, 0, -4.6), bibir=.14); silinder(2.18, 3.9, (x, 0, -4.42), th, .05)
        if tutup: bubut([(0, 1.05), (.42, 1.02), (.46, .72), (.3, .55), (1.8, .36), (2.75, .10), (2.75, -.04), (1.8, .14), (0, .34)], mat('tutup teh', '#2f8f8a', .35, lapis=.6), (x, 0, .72))
        antara((x + .5, -.3, -3.6), (x + 1.75, -.3, 6.2), .24, kaca_jernih('kaca termo', '#dfe9f0', .9, .25, 1.4)); antara((x + .5, -.46, -3.6), (x + .5 + 1.25 * (.86 if tutup else .62), -.46, -3.6 + 9.8 * (.86 if tutup else .62)), .12, mat('raksa merah', '#d9302c', .25, lapis=1)); bola(.36, (x + .47, -.3, -3.7), mat('raksa merah', '#d9302c', .25, lapis=1))
    kubus((1.5, .3, 11), (X[1] + 4.2, .4, .8), mat('mistar tegak', '#f3c64a', .4, lapis=.5), .05); [kubus((.8 if i % 5 == 0 else .45, .04, .07), (X[1] + 3.72 + (.18 if i % 5 == 0 else 0), .22, -4.5 + .52 * i), mat('garis mistar7', '#3a3220', .8), 0) for i in range(21)]
    b = mat('bola tenis', '#c9d93c', .95, benjol=.6, frek=26); bola(1.55, (X[1] - .8, 0, 2.6), b); [pipa([tuple(V((X[1] - .8, 0, 2.6)) + n * .80 + 1.33 * (u * cos(a) + n.cross(u) * sin(a))) for a in [2 * pi * i / 48 for i in range(48)]], .075, mat('jahitan', '#fbfbf2', .8), siklik=True) for n in (V((.80, -.52, .30)).normalized(), V((-.80, -.52, -.30)).normalized()) for u in (n.orthogonal().normalized(),)]; [bola(1.55, (X[1] - .8, .2, z), mat('bola bayang%d' % i, '#c9d93c', .95, alfa=q)) for i, (z, q) in enumerate(((.2, .28), (-2.2, .16)))]; kubus((12, 3, .4), (X[1], .3, -4.9), kayu('lantai percobaan', '#d9a86a', '#b07c42', .6), .08); kubus((16, 5, .4), (X[0], .3, -4.9), kayu('lantai percobaan', '#d9a86a', '#b07c42', .6), .08); return _selesai(36, 8, (0, 0, .6))
def il7_keranjang():
    """Keranjang kawat kosong setinggi 9 satuan, alasnya z = 0."""
    k = baja('kawat keranjang', '#5a6680', .35); R = lambda t: 3.6 + 1.1 * t; [antara((R(0) * cos(a), R(0) * sin(a), .1), (R(1) * cos(a), R(1) * sin(a), 9), .075, k) for a in [2 * pi * i / 36 for i in range(36)]]; [pipa([(R(t) * cos(a), R(t) * sin(a), .1 + 8.9 * t) for a in [2 * pi * i / 48 for i in range(48)]], q, k, siklik=True) for t, q in ((0, .17), (.25, .075), (.5, .075), (.75, .075), (1, .2))]; return _selesai(11, 12, (0, 0, 4.4))
def il7_kertas(): _kertas_remas((0, 0, 0), 1.5, 4); return _selesai(3.6, 10)
