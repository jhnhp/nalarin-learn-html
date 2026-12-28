"""Gambar untuk IPA 1 Kelas 7, Hakikat Ilmu Sains dan Metode Ilmiah. Awalan il7s_ untuk pembuka dan cerita, il7_ untuk benda alat."""
from math import hypot, atan2, sqrt, exp
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import kapsul, profil, cakram, mobil
from adegan_sampul8 import _padang, _angka
from adegan_gelombang8 import _terang
from adegan_campuran8 import _acak, _kaca_tembus, _kotak_sel
from adegan_tekanan8 import _boneka, _awan, _siang8
from adegan_kesebangunan import lempeng
from adegan_aljabar7 import _ruang, _halus
from adegan_ipa10_ukur import _sorong_tetap, _sorong_geser, _mikro_rangka, _silinder_ukur, _garis_ukur, baja
from adegan_k11_kinetika import _stopwatch
from adegan_m11_fungsi import _sepatu
from kit_sma import kaca_jernih, cairan, nyala_bahan

V = Vector
MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA = '#d9493a', '#f2b632', '#2f62d9', '#2f9d5c', '#ee8a24', '#7a4fc4', '#17223c'
def _papan_meja(a='#e0b47c', b='#b98a50', nama='meja sains'): return kubus((46, 30, .4), (0, 6, -.2), kayu(nama, a, b, .5, 'X', .42, .25), .05)
def _tembok(w, y=5): kubus((70, .3, 26), (0, y, 12), mat('tembok sains', w, .95), 0)

# ---------- benda yang dipakai pembuka dan alat ----------
def _tabung_misteri(belah=False, pita=True):
    """Tabung kayu bertutup, sumbunya X. Badannya dari x = -9 sampai 9, jari-jari 3,4; lubang talinya di kedua tutup, z = 1,5 dan -1,5."""
    k = kayu('badan tabung', '#e9c793', '#cda063', .5, 'Z', .5, .25); t = kayu('tutup tabung', '#7b4a2b', '#4f2d18', .6, 'Z', .42, .4); p = mat('pita tabung', '#25408f', .5, lapis=.4); R = (0, pi / 2, 0); a1 = pi if belah else 2 * pi
    bubut([(3.1, -8.6), (3.4, -8.6), (3.4, 8.6), (3.1, 8.6), (3.1, -8.6)], k, rot=R, a0=0, a1=a1, tutup=False)
    if pita: [bubut([(3.38, q - .55), (3.5, q - .5), (3.5, q + .5), (3.38, q + .55)], p, rot=R, a0=0, a1=a1, tutup=False) for q in (-5.6, 5.6)]
    for s in (-1, 1):
        silinder(3.75, 1.0, (s * 9.1 - .5, 0, 0), t, .16, R, a0=0, a1=a1); [antara((s * 9.5, 0, z), (s * 10.05, 0, z), .44, baja('cincin lubang', '#d9a441', .25), tumpul=.05) for z in (1.5, -1.5)]; [cakram_x(s * 10.06, 0, z, .27) for z in (1.5, -1.5)]
def cakram_x(x, y, z, r): return silinder(r, .06, (x - .03, y, z), mat('lubang tali', '#1d120b', .9), .005, (0, pi / 2, 0))
def _manik(p, r, w): return bola(r, p, mat('manik' + w, w, .18, lapis=1), (1, 1, .94))
def _spiritus(x, y, s=1, api=True):
    """Pembakar spiritus; ujung sumbunya setinggi 1,55 s."""
    with Kumpul() as g:
        bubut([(0, 0), (.78, 0), (.86, .08), (.86, .5), (.6, .86), (.3, 1.0), (.28, 1.1), (0, 1.1)], kaca_jernih('kaca spiritus7', '#9cc6d8', 1, .04, 2.0), sudut=50); bubut([(0, .08), (.78, .08), (.78, .46), (0, .46)], cairan('spiritus7', '#6a79dd', .85)); silinder(.36, .3, (0, 0, 1.02), baja('kerah', '#c9ced8', .25), .04); silinder(.12, .28, (0, 0, 1.3), mat('sumbu', '#f3eee0', .95), .02)
        if api: bubut([(0, 0), (.13, .06), (.2, .3), (.15, .62), (.05, .95), (0, 1.05)], nyala_bahan('api luar', '#ff9d3a', 4, .9, 1.4), (0, 0, 1.5)); bubut([(0, 0), (.08, .05), (.11, .22), (.05, .42), (0, .48)], pijar('api dalam', '#8fc4ff', 5), (0, 0, 1.52)); titik((0, -.1, 2.1), 60, '#ffb066', .12)
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def _reaksi(p, q, r=.2, isi=.4, w='#4f9fe0'):
    """Tabung reaksi kaca dari dasar p ke mulut q, terisi cairan sebagian."""
    p, q = V(p), V(q); L = (q - p).length; Q = [pi / 2 * i / 8 for i in range(9)]
    with Kumpul() as g: bubut([(r * sin(a), r - r * cos(a)) for a in Q] + [(r, L - .04), (r * 1.22, L), (r * 1.05, L - .06), (r * .84, L - .12), (r * .84, r)], kaca_jernih('kaca reaksi7', '#9fc6d4', .9, .04, 2.0), sudut=50); bubut([(r * .82 * sin(a), r - r * .82 * cos(a)) for a in Q] + [(r * .82, L * isi), (0, L * isi)], cairan('isi reaksi' + w, w, .85, .04), sudut=40)
    return induk(g.isi, tuple(p), (q - p).to_track_quat('Z', 'Y').to_euler())
def _kacamata(u):
    """Kacamata pelindung bening di kepala tokoh, menghadap x positif; u = setengah skala tokoh."""
    b = mat('bingkai kacamata', '#2b6fc9', .4, lapis=.5); pipa([(.655 * u * cos(a), .655 * u * sin(a), .06 * u) for a in [2 * pi * i / 32 for i in range(32)]], .05 * u, mat('tali kacamata', '#20304c', .7), siklik=True)
    for y in (-.25, .25): silinder(.22 * u, .10 * u, (.56 * u, y * u, .04 * u), b, .02 * u, (0, pi / 2, 0)); silinder(.17 * u, .115 * u, (.56 * u, y * u, .04 * u), mat('lensa kacamata', '#cfeaf6', .05, lapis=1, alfa=.55), .01 * u, (0, pi / 2, 0))
    antara((.62 * u, -.08 * u, .04 * u), (.62 * u, .08 * u, .04 * u), .04 * u, b)
def _kanopi(R, w1, w2, n=12):
    """Kain parasut berjuring; puncaknya di z = 0,62 R, tepinya di z = 0."""
    for k in range(n):
        m = mat('kain parasut' + (w1, w2)[k % 2], (w1, w2)[k % 2], .75, sss=.25, benjol=.12, frek=20)
        def f(i, j, k=k): a = 2 * pi * (k + i) / n; q = pi / 2 * (.03 + .97 * j); g = sin(pi * i); r = R * sin(q) * (1 + .05 * g * j); return r * cos(a), r * sin(a), .62 * R * cos(q) + .07 * R * g * j ** 5
        lembar(f, 10, 18, m, tebal=.012 * R)
def _parasut(R, w1, w2, pos=(0, 0, 0), rot=(0, 0, 0), beban=1, n=12):
    """Parasut mainan berjari-jari R; simpul talinya 1,75 R di bawah tepi kain, lalu orang-orangan kayu dan cincin beban."""
    with Kumpul() as g:
        _kanopi(R, w1, w2, n); t = mat('tali parasut', '#f7f1e2', .8); [antara((R * cos(a), R * sin(a), 0), (0, 0, -1.75 * R), .012 * R + .004, t) for a in [2 * pi * k / n for k in range(n)]]
        z = -1.75 * R; bola(.17, (0, 0, z - .12), mat('kepala kayu', '#e8c196', .5, lapis=.3)); bubut([(0, 0), (.2, 0), (.22, .05), (.13, .5), (0, .55)], mat('badan kayu' + w1, w1, .4, lapis=.5), (0, 0, z - .78)); c = baja('cincin beban', '#aab2c0', .28)
        for i in range(beban): bubut([(.14, 0), (.30, 0), (.32, .03), (.32, .09), (.30, .12), (.14, .12), (.12, .09), (.12, .03), (.14, 0)], c, (0, 0, z - .95 - .15 * i))
    return induk(g.isi, pos, rot)
def _biji_kopi(p, rot, s=1, b=0):
    """Biji kopi sangrai: panjang 1, lebar 0,74, tebal 0,46; belahannya menghadap z."""
    m = mat('kopi%d' % (b % 3), ('#6b3f22', '#7a4a28', '#5c351c')[b % 3], .38, lapis=.35, benjol=.12, frek=30)
    def f(i, j):
        a, q = 2 * pi * i, pi * (j - .5); x, y, z = .5 * cos(q) * cos(a), .37 * cos(q) * sin(a), .27 * sin(q)
        if z > 0: z = z * .72 - .13 * exp(-((y + .035 * sin(7 * x)) / .045) ** 2) * (z / .27) ** .4
        return x, y, z
    with Kumpul() as g: lembar(f, 64, 48, m)
    return induk(g.isi, tuple(p), rot, s)
def _batu_kali(p, r, b=0, w='#8f8b84'):
    m = mat('batu kali', w, .9, benjol=.5, frek=7, jarak=.04, ragam=.45, gelap='#6a665f', frek2=2.4); return bola(r, p, m, (1.15, .95, .82), 64, (.2 * b, .3, .5 * b), goyang=.16, frek=1.3)

# ---------- neraca tiga lengan (tampak depan): 1 satuan = 10 satuan SVG ----------
NERACA_Z = (4.6, 2.2, -.2)                    # tinggi lengan ratusan, puluhan, satuan
def _neraca_badan():
    """Alas, tiang piring, dan tiang jarum. Engselnya di (-6,4; 2,2)."""
    b, k = mat('badan neraca', '#2f6f8f', .4, lapis=.5), baja('baja neraca', '#d3d8e0', .25); kubus((33, 7, 1.3), (.3, 0, -6.6), b, .35); [silinder(.8, .5, (x, y, -7.6), mat('kaki karet', '#23262e', .8), .1) for x in (-14, 14.5) for y in (-2.4, 2.4)]
    kubus((8.6, 5, 5.6), (-10.6, .3, -3.2), b, .5); kubus((1.8, 3.4, 8.6), (-6.4, .6, -2.0), b, .3); antara((-6.4, -1.4, 2.2), (-6.4, 2.2, 2.2), .55, k); kubus((1.7, 2.6, 10.4), (15.9, 1.2, -1.2), b, .3); kubus((1.3, .1, 5.2), (15.9, -.14, 1.5), mat('kertas neraca', '#fbf8ee', .7), .02); [kubus((.8 if i == 4 else .45, .06, .1), (15.6, -.2, 2.2 + .45 * (i - 4)), mat('garis neraca', '#1f2430', .7), 0) for i in range(9)]
def _neraca_lengan():
    """Tiga lengan bertakik, pelat ujungnya, dan jarum. Berputar di (-6,4; 2,2)."""
    k = baja('lengan neraca', '#dfe3ea', .28); g = mat('takik', '#4a5160', .6)
    for z in NERACA_Z: kubus((20.0, .5, .95), (3.9, -1.0, z), k, .08)
    kubus((1.3, 1.0, 6.4), (-6.4, -.9, 2.2), k, .2); kubus((1.1, 1.0, 6.0), (13.6, -.9, 2.2), k, .2); profil([(14.0, 2.45), (15.5, 2.2), (14.0, 1.95)], .3, mat('jarum neraca', '#d9302c', .5), -.9, .03)
    for z, n in zip(NERACA_Z, (6, 11, 11)): [kubus((.14, .1, .34 if n == 11 else .4), (-4.2 + 16.2 * i / (n - 1), -1.27, z + .36), g, 0) for i in range(n)]
def _neraca_piring(): k = baja('piring neraca7', '#d3d8e0', .2); antara((0, 0, -1.6), (0, 0, 0), .5, k); bubut([(0, 0), (4.4, .0), (4.9, .35), (4.8, .5), (4.3, .18), (0, .18)], k)
def _anting(w=JINGGA): kubus((1.25, 1.2, 2.0), (0, -1.0, 0), mat('anting' + w, w, .35, lapis=.6), .22); profil([(-.32, 1.0), (.32, 1.0), (0, .45)], .1, mat('tanda anting', '#ffffff', .5), -1.64, .01)

# ---------- pembuka ----------
def il7s_tabung():
    """Tabung kayu tertutup di meja; empat tali bermanik merah, kuning, biru, dan hijau keluar dari kedua ujungnya."""
    with Kumpul() as g: _tabung_misteri()
    induk(g.isi, (0, .35, 1.32), (0, 0, 0), .27); _angka('?', 1.25, (0, -.60, 1.32), '#25408f'); k = kayu('penyangga', '#a06a3c', '#6f4524', 1, 'Z', .5, .3); profil([(-.42, 0), (.42, 0), (.30, .55), (-.30, .55)], 1.7, k, .35, .05)
    for x in (-1.45, 1.45): kubus((.5, 1.9, .5), (x, .35, .25), k, .06)
    t = mat('tali7', '#efe2c4', .85, benjol=.4, frek=60); Z = 1.32 + 1.5 * .27, 1.32 - 1.5 * .27
    for w, P in ((MERAH, [(-2.6, .35, Z[0]), (-3.1, .15, Z[0] - .1), (-3.55, -.4, .85), (-3.85, -1.0, .3), (-4.2, -1.35, .27)]), (KUNING, [(-2.6, .35, Z[1]), (-3.0, .5, .75), (-3.6, .95, .28), (-4.5, 1.05, .27)]), (BIRU, [(2.6, .35, Z[0]), (3.1, .2, Z[0] - .1), (3.6, -.3, .85), (3.95, -.95, .3), (4.35, -1.25, .27)]), (HIJAU, [(2.6, .35, Z[1]), (3.0, .5, .75), (3.6, .95, .28), (4.6, 1.1, .27)])): pipa(P, .055, t); _manik(P[-1], .30, w)
    # buku catatan dengan sketsa tabung, pensil, dan kaca pembesar
    with Kumpul() as g:
        kubus((3.3, 2.1, .1), (0, 0, .05), mat('sampul catatan', '#2f8f8a', .5, lapis=.3), .03); kubus((3.14, 1.98, .05), (0, 0, .12), mat('kertas catatan', '#fbf8ee', .9), .01); s = mat('sketsa', '#3a5fb8', .7)
        for x in (-.82, .82): pipa([(x - .55, .28, .16), (x + .55, .28, .16), (x + .55, -.28, .16), (x - .55, -.28, .16)], .022, s, jenis='POLY', siklik=True); _angka('?', .42, (x, 0, .16), '#3a5fb8', (0, 0, 0)); [pipa([(x + a * .55, z, .16), (x + a * .74, z - .1, .16)], .018, s) for a in (-1, 1) for z in (.16, -.12)]
        [pipa([(-1.25 + 2.5 * j / 20, -.62 - .16 * i + .02 * sin(j * 1.7 + i), .16) for j in range(21)], .012, s) for i in range(2)]
    induk(g.isi, (-.5, -2.15, 0), (0, 0, .07)); antara((1.75, -2.55, .1), (3.35, -1.95, .1), .085, mat('pensil', '#f0a52e', .45, lapis=.4)); antara((1.75, -2.55, .1), (1.52, -2.64, .1), .08, kayu('ujung pensil', '#ecc993', '#cfa263'), .015)
    _papan_meja(); _tembok('#dfe8e4', 6); _ruang(1150); kamera((.2, -10.4, 5.9), (0, -.25, .7), 40); return dict(terang=.08)
def il7s_lab():
    """Dua siswa berkacamata pelindung memanaskan air di tabung reaksi. Mulut tabungnya menghadap ke sisi yang kosong."""
    ku = '#f6f7f4'; k = dict(s=1.62, celana='#33415c', panjang=True, tunduk=.14); _spiritus(.75, .1, 1.0)
    p, q = (.62, .05, 2.52), (2.15, -.05, 3.75); _reaksi(p, q, .21, .42); d = (V(q) - V(p)).normalized(); j = V(p) + d * 1.32; b = kayu('penjepit', '#c98f50', '#96622f'); T = V((-1.0, .25, 1.98)); antara(tuple(j), tuple(T), .07, b); antara(tuple(j + V((0, .1, 0))), tuple(T + V((.55, .12, .28))), .05, b); pipa([tuple(j + V((.28 * cos(a) * d.z, .28 * sin(a), -.28 * cos(a) * d.x))) for a in [2 * pi * i / 20 for i in range(20)]], .05, b, siklik=True)
    _boneka((-2.35, 1.35, -.35), (-2.2, 1.15, 1.42), [tuple(T), (-1.75, .15, 1.05)], [(-2.2, 1.2, -2.5), (-2.6, 1.2, -2.5)], -.34, -.22, baju=ku, topi=_kacamata, **k); _boneka((-4.75, 1.55, -.35), (-4.6, 1.35, 1.36), [(-3.75, .05, .28), (-4.7, .05, .28)], [(-4.6, 1.4, -2.5), (-5.0, 1.4, -2.5)], -.5, -.16, baju=ku, kuncir=True, rambut='#17130f', kulit='#a86f48', topi=_kacamata, **{**k, 's': 1.55})
    # rak tabung, gelas kimia, buku catatan, korek
    r = kayu('rak tabung7', '#d9a86a', '#b07c42', 1.2, 'X', .5, .2); [kubus((2.7, .75, .14), (4.55, .9, z), r, .04) for z in (.1, .75, 1.25)]; [kubus((.14, .75, 1.35), (4.55 + s * 1.3, .9, .7), r, .04) for s in (-1, 1)]; [_reaksi((3.7 + .57 * i, .9, .2), (3.7 + .57 * i, .9, 2.0), .19, .5, w) for i, w in enumerate(('#e2574b', '#f0b429', '#4fae72', '#7a5fd0'))]
    wadah(.62, 1.25, .045, kaca_jernih('gelas kimia7', '#9fc6d4', .9, .04, 2.0), (-1.35, -.95, 0), bibir=.05); silinder(.56, .62, (-1.35, -.95, .06), cairan('air gelas7', '#8fcbe8', .6), .02)
    with Kumpul() as g: kubus((1.9, 1.35, .08), (0, 0, .05), mat('buku lab7', '#2f62d9', .5, lapis=.3), .03); kubus((1.8, 1.27, .05), (0, 0, .1), mat('kertas lab7', '#fbf8ee', .9), .01); [kubus((1.4, .03, .01), (0, .42 - .2 * i, .13), mat('tulisan lab7', '#7b88ab', .8), 0) for i in range(5)]
    induk(g.isi, (-4.2, -.55, 0), (0, 0, .12)); kubus((.75, .5, .26), (2.35, -1.05, .13), mat('korek', '#e0a02e', .6), .02, (0, 0, .4)); kubus((40, 5.2, .3), (0, .35, -.15), mat('meja lab7', '#eef1f2', .35, lapis=.5), .06); kubus((40, .2, 4), (0, -2.1, -2.3), mat('muka meja', '#3f7f95', .6), .02)
    # dinding: rak botol dan jendela
    _tembok('#cfe3e6', 5.2); rk = kayu('rak dinding', '#c98f50', '#96622f', .8); kubus((7.4, .9, .16), (3.9, 4.6, 3.95), rk, .03); a = _acak(4)
    for i in range(8): h = a.uniform(.8, 1.4); bubut([(0, 0), (.32, 0), (.34, .05), (.34, h * .65), (.13, h * .82), (.13, h), (0, h)], mat('botol rak%d' % i, ('#7a3b1c', '#3f7f95', '#e8edf0', '#5a7f4a')[i % 4], .12, lapis=1, alfa=.92), (.75 + .9 * i, 4.6, 4.03)); silinder(.15, .16, (.75 + .9 * i, 4.6, 4.03 + h), mat('sumbat rak', '#2b303a', .5), .03)
    _ruang(1300, '#fff6e8'); lampu((0, -3, 9), 420, 6, '#ffffff', (0, 0, 1)); kamera((-.15, -12.6, 4.2), (-.15, .3, 1.95), 38); return dict(terang=.06)
def il7s_sepatu():
    """Karpet yang sama diukur dengan dua pasang ukuran sepatu: lima sepatu besar di belakang, delapan sepatu kecil di depan."""
    L = 8.4; w = ('#b8433c', '#f3e3c2', '#25408f', '#e0a02e'); [kubus((L / 28 + .004, 2.3, .09), (-L / 2 + L / 28 * (i + .5), 0, .045), mat('karpet' + c, c, .95, benjol=.6, frek=60, jarak=.01), .004) for i in range(28) for c in (w[(0, 0, 1, 2, 2, 1, 3)[i % 7]],)]
    a = _acak(5); t = mat('rumbai', '#f3e3c2', .95); [pipa([(s * L / 2, -1.12 + .085 * i, .05), (s * (L / 2 + .17), -1.12 + .085 * i + a.uniform(-.03, .03), .035), (s * (L / 2 + .32), -1.12 + .085 * i + a.uniform(-.07, .07), .02)], .018, t) for s in (-1, 1) for i in range(27)]
    for n, y, c in ((5, 1.95, '#7a4a2b'), (8, -1.75, MERAH)):
        u = L / n
        for i in range(n):
            with Kumpul() as g: _sepatu(0, 0, 0, c)
            induk(g.isi, (-L / 2 + u * (i + .5), y, 0), (0, 0, 0), u / 3.06)
    kubus((46, 30, .4), (0, 6, -.2), kayu('lantai karpet', '#c9945c', '#9a6a3a', .45, 'X', .4, .35), 0); _tembok('#e7dcc8', 5.5); kubus((70, .2, .5), (0, 5.3, .25), mat('lis', '#fbf8f0', .6), .03); _ruang(1250); kamera((0, -21.5, 17.5), (0, .15, .1), 85); return dict(terang=.08)
def _kotak_susu(p, s=1, rot=0):
    """Kotak susu satu liter: 0,7 x 0,7 x 1,9 pada s = 1."""
    m, b = mat('kotak susu', '#fbfbf7', .5, lapis=.3), mat('pita susu', BIRU, .5, lapis=.3)
    with Kumpul() as g: kubus((.7, .7, 1.45), (0, 0, .725), m, .02); kubus((.71, .71, .5), (0, 0, .32), b, .02); jala('atap susu', [(-.35, -.35, 1.45), (.35, -.35, 1.45), (.35, .35, 1.45), (-.35, .35, 1.45), (-.35, 0, 1.78), (.35, 0, 1.78)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], m, halus=False); kubus((.7, .05, .16), (0, 0, 1.84), m, .01); _angka('1 L', .36, (0, -.36, .95), '#2f62d9'); _angka('SUSU', .19, (0, -.362, .34), '#ffffff')
    return induk(g.isi, tuple(p), (0, 0, rot), s)
def il7s_kubik():
    """Rangka kubus bersisi satu meter. Di sebelahnya seorang anak memegang satu kotak susu satu liter."""
    u = 3.1; k = baja('rangka kubus', '#e9edf3', .3); C = [(x, y, z) for x in (0, u) for y in (0, u) for z in (0, u)]; X = .55
    [antara((X + a[0], a[1] - .6, a[2] + .1), (X + b[0], b[1] - .6, b[2] + .1), .055, k) for a in C for b in C if a < b and sum(abs(p - q) > 1e-6 for p, q in zip(a, b)) == 1]; [bola(.10, (X + a[0], a[1] - .6, a[2] + .1), mat('sudut kubus', JINGGA, .35, lapis=.6)) for a in C]; kubus((u, u, .06), (X + u / 2, u / 2 - .6, .08), mat('alas kubus', '#bfe0ee', .15, lapis=1, alfa=.5), .01)
    P = (-1.35, -.75, 1.45); _boneka((-2.25, .1, 2.05), (-2.2, .02, 3.55), [P, (-1.75, -.95, 1.75)], [(-2.0, -.05, 0), (-2.55, .25, 0)], -.35, -.12, .22, 1.62, KUNING, '#33415c', rambut='#17130f', kulit='#a5714a', kuncir=True, pendek=True)
    _kotak_susu((-1.42, -.98, 1.28), .36 * 1.0, .25); _kotak_susu((X - .55, -1.6, 0), .36, -.3)
    pt = mat('meteran7', '#f6cf3a', .5); kubus((u, .16, .02), (X + u / 2, -1.15, .02), pt, 0); [kubus((.02, .16 if i % 5 == 0 else .08, .006), (X + u * i / 20, -1.15, .034), mat('garis meteran7', '#2a2f3d', .8), 0) for i in range(21)]
    kubus((46, 30, .4), (0, 6, -.2), kayu('lantai kubus', '#d9b07a', '#b0834c', .45, 'X', .45, .3), 0); _tembok('#7fb3a8', 5.5); kubus((70, .2, .5), (0, 5.3, .25), mat('lis', '#fbf8f0', .6), .03)
    kubus((5.2, .12, 3.0), (-6.2, 5.28, 3.6), mat('papan tulis7', '#24453c', .8), .02); [kubus((5.5, .16, .16), (-6.2, 5.25, z), kayu('bingkai papan', '#c98f50', '#96622f'), .03) for z in (2.05, 5.15)]; [kubus((.16, .16, 3.2), (-6.2 + s * 2.68, 5.25, 3.6), kayu('bingkai papan', '#c98f50', '#96622f'), .03) for s in (-1, 1)]; _angka('1 m³ = ?', .85, (-6.2, 5.18, 3.65), '#f4f7ef')
    _ruang(1500); kamera((.1, -12.6, 4.6), (.1, 0, 1.75), 38); return dict(terang=.08)
def il7s_batu():
    """Batu tergantung di atas gelas ukur berisi air. Di belakangnya neraca tiga lengan, di depannya jam sukat."""
    _silinder_ukur(-2.6, -.2, 1.75, 4.2, .62); b = V((-2.6, -.2, 5.0)); _batu_kali(tuple(b), .40, 1); s_ = mat('benang', '#f4f0e6', .9); pipa([(-2.6 + .43 * cos(a), -.2 + .40 * sin(a), 5.0 + .10 * cos(a)) for a in [2 * pi * i / 24 for i in range(24)]], .016, s_, siklik=True); antara((-2.6, -.2, 5.35), (-2.6, -.2, 6.1), .016, s_)
    k = baja('batang statif7', '#b7bdc8', .3); kubus((2.6, 1.7, .24), (-4.35, .9, .12), mat('alas statif7', '#3f4a5e', .45, lapis=.4), .06); antara((-4.35, .9, .2), (-4.35, .9, 6.45), .08, k); antara((-4.6, .98, 6.1), (-2.35, -.28, 6.1), .06, k); kubus((.34, .34, .34), (-4.35, .9, 6.1), mat('mur statif7', '#24304f', .5), .06)
    with Kumpul() as g:
        _neraca_badan(); _neraca_lengan()
        with Kumpul() as h: _neraca_piring()
        induk(h.isi, (-10.6, .3, 1.6))
        for z, x in zip(NERACA_Z, (-4.2, -.96, 2.28)):
            with Kumpul() as h: _anting()
            induk(h.isi, (x, 0, z))
    induk(g.isi, (2.55, 1.5, 1.42), (0, 0, -.06), .185)
    _batu_kali((-.9, -1.6, .25), .32, 3, '#a08d78'); _batu_kali((-.15, -1.95, .18), .22, 5, '#7d8086'); _stopwatch((2.3, -1.7, .55), (.75, 0, .2), .62); _papan_meja('#d9b07a', '#b0834c'); _tembok('#e9dfcd', 6.5); _ruang(1350); kamera((-.3, -13.6, 4.5), (-.3, 0, 3.05), 33); return dict(terang=.08)
def il7s_kopi():
    """Jangka sorong menjepit sebutir biji kopi. Di sekelilingnya biji kopi berserakan dari karung goni."""
    r = _acak(7)
    with Kumpul() as g:
        _sorong_tetap(baja('baja', '#cfd4dd', .3))
        with Kumpul() as h: _sorong_geser(baja('baja geser', '#b9c0cd', .34), mat('hitam', '#2b2f38', .5, lapis=.3))
        induk(h.isi, (2.9, 0, 0)); t = mat('garis', '#20242c', .7); [kubus((.035, .01, .5 if i in (0, 5, 10) else .34), (2.9 + .285 * i, -.40, -.02 - (.25 if i in (0, 5, 10) else .17)), t, 0) for i in range(11)]; [_angka(str(i), .4, (2.9 + .285 * i, -.41, -.82), '#20242c') for i in (0, 5, 10)]; [kubus((.035, .01, .8 if i % 10 == 0 else .55 if i % 5 == 0 else .38), (i * .3, -.18, .02 + (.4 if i % 10 == 0 else .28 if i % 5 == 0 else .19)), t, 0) for i in range(36, 100)]; [_angka(str(i), .62, (i * 3, -.182, 1.18), '#20242c') for i in range(4, 10)]
    induk(g.isi, (-3.7, -.15, .30), (-pi / 2, 0, .16), .36); c, s = cos(.16), sin(.16); X = lambda x, y: (-3.7 + .36 * (x * c - y * s), -.15 + .36 * (x * s + y * c), .26); _biji_kopi(X(1.45, -2.6), (0, .0, .16), 2.9 * .36, 1)
    # hamparan kopi dan karung
    ada = []
    for i in range(900):
        x, y = r.uniform(-8, 8), r.uniform(-3.6, 4.8)
        if y < -.25 * x + 1.9 + .5 * sin(x * 1.3) and not (y < -2.0 and r.random() < .12): continue
        if any(hypot(x - a, y - b) < .42 for a, b in ada) or abs(y + .15 - .16 * (x + 3.7)) < 1.0: continue
        ada.append((x, y)); atas = r.random() < .5; _biji_kopi((x, y, .17 if atas else .15), (0 if atas else pi, r.uniform(-.25, .25), r.uniform(0, 6.3)), .62 * r.uniform(.92, 1.08), i)
        if len(ada) > 170: break
    [_biji_kopi((x, y, .16), (0, 0, a), .62, i) for i, (x, y, a) in enumerate(((-6.1, -2.1, .6), (-5.2, -2.7, 2.1), (4.6, -2.4, 1.1), (5.6, -1.9, .3)))]
    gk = mat('goni', '#c9a36a', .95, benjol=.9, frek=70, jarak=.02, ragam=.3, gelap='#a07c48'); T = [(.1, 0, 0), (1.8, .05, 0), (2.3, .7, .02), (2.35, 1.6, .05), (2.1, 2.3, .08), (1.95, 2.7, .12), (2.15, 2.95, .16), (2.05, 2.75, .16), (1.8, 2.45, .1)]
    def f(i, j): R, z, a = _halus(T, j); q = 2 * pi * i; k = R + a * sin(9 * q) + .06 * sin(4 * q + z); return k * cos(q), k * sin(q), z
    with Kumpul() as g: lembar(f, 140, 60, gk, tebal=.05); [_biji_kopi((1.55 * sqrt(r.random()) * cos(q), 1.55 * sqrt(r.random()) * sin(q), 2.42 + r.uniform(0, .25)), (r.uniform(-.5, .5), r.uniform(-.5, .5), q), .62, i) for i, q in enumerate([r.uniform(0, 6.3) for _ in range(70)])]; silinder(1.85, .1, (0, 0, 2.28), mat('isi karung', '#4a2a16', .8), .02)
    induk(g.isi, (4.6, 3.4, 0), (0, 0, 0), .92); _papan_meja('#a8764a', '#7a5030'); _tembok('#d9cdbb', 8); _ruang(1250, '#ffe9c8'); kamera((.1, -9.6, 7.4), (.1, .45, .3), 39); return dict(terang=.1)
def il7s_parasut():
    """Dua anak di panggung kayu baru saja melepas dua parasut mainan: yang merah kecil, yang biru lebar dan bebannya lebih banyak."""
    k = kayu('panggung', '#c98f50', '#96622f', .8, 'X', .6, .2); t = kayu('tiang panggung', '#a8703f', '#7a4a28', .8, 'Z', .6, .2); x0, z0 = -5.0, 2.9
    [kubus((3.9, .56, .16), (x0, -1.2 + .6 * i, z0), k, .03) for i in range(5)]; [antara((x0 + a, b, 0), (x0 + a, b, z0 + 1.35), .13, t) for a in (-1.8, 1.8) for b in (-1.4, 1.4)]; [antara((x0 - 1.8, y, z0 + h), (x0 + 1.8, y, z0 + h), .08, t) for y in (1.4,) for h in (.75, 1.3)]; [antara((x0 - 1.8, -1.4, z0 + h), (x0 - 1.8, 1.4, z0 + h), .08, t) for h in (.75, 1.3)]; [antara((x0 - 1.8, -1.45, a), (x0 + 1.8, -1.45, b), .07, t) for a, b in ((.3, 2.6), (2.6, .3))]
    z = z0 + .08; _boneka((x0 + .75, -.45, z + 1.20), (x0 + .87, -.45, z + 2.08), [(x0 + 1.98, -.85, z + 2.25), (x0 + 1.80, .1, z + 2.20)], [(x0 + .95, -.62, z), (x0 + .55, -.28, z)], -.12, 0, -.12, 1.0, KUNING, '#33415c', kulit='#a5714a', pendek=True); _boneka((x0 - .65, .35, z + 1.20), (x0 - .53, .35, z + 2.08), [(x0 + .38, -.15, z + 2.5), (x0 + .22, .8, z + 2.45)], [(x0 - .5, .15, z), (x0 - .85, .55, z)], -.1, 0, -.15, 1.0, '#4fae72', '#5a3f7a', kuncir=True, rambut='#17130f')
    _parasut(.62, MERAH, '#fbf3e2', (-1.0, -.4, 4.55), (.05, .10, 0), 1); _parasut(1.24, BIRU, '#fbf3e2', (2.75, .2, 5.05), (-.04, -.08, .2), 4)
    _padang(); r = _acak(3); [pohon(x, y, 0, s) for x, y, s in ((-13, 13, 2.0), (-7.5, 17, 1.9), (-1.5, 15, 1.7), (4.5, 17, 2.1), (10.5, 13.5, 1.9), (16, 18, 2.2))]; [cemara(x, 30, 0, 8) for x in (-26, -15, -4, 8, 19, 29)]; [_awan(x, y, zz, s, b) for x, y, zz, s, b in ((-9, 60, 17, 2.4, 1), (8, 66, 21, 3, 4), (24, 58, 14, 2.2, 7))]
    _siang8((.5, .6, -.62), 3.3); kamera((0, -16.6, 3.8), (0, 0, 3.75), 36); return dict(terang=.05)
def il7s_grafik():
    """Kertas berpetak di meja dengan sumbu dan tiga titik data, pensil, penggaris, jam sukat, dan parasut mainan."""
    with Kumpul() as g:
        kubus((6.4, 4.7, .04), (0, 0, .02), mat('kertas grafik', '#fdfcf6', .85), .01); h, H = mat('petak', '#a9cfe6', .8), mat('petak tebal', '#6fa9cf', .8)
        for i in range(31): kubus((.012 if i % 5 else .026, 4.2, .002), (-3.0 + .2 * i, 0, .042), h if i % 5 else H, 0)
        for i in range(22): kubus((6.0, .012 if i % 5 else .026, .002), (0, -2.1 + .2 * i, .042), h if i % 5 else H, 0)
        s = mat('sumbu', TINTA, .7); kubus((5.4, .045, .006), (.2, -1.5, .046), s, 0); kubus((.045, 3.5, .006), (-2.4, .2, .046), s, 0); [profil_datar([(2.9, -1.5), (2.68, -1.4), (2.68, -1.6)], s), profil_datar([(-2.4, 1.98), (-2.5, 1.76), (-2.3, 1.76)], s)]
        m = mat('titik grafik', MERAH, .4, lapis=.6); [silinder(.095, .02, (x, y, .045), m, .008) for x, y in ((-1.4, -.52), (-.4, .0), (.6, .55))]; pipa([(-.6 + 1.5 * i / 20, 2.13 + .03 * sin(i * 1.5), .046) for i in range(21)], .02, mat('judul', '#3a4a78', .8))
    induk(g.isi, (-.6, -.25, 0), (0, 0, .06))
    with Kumpul() as g: antara((0, 0, .13), (2.6, 0, .13), .12, mat('pensil7', '#f0a52e', .45, lapis=.4)); antara((-.32, 0, .13), (0, 0, .13), .015, kayu('raut', '#ecc993', '#cfa263'), .12); antara((-.36, 0, .13), (-.27, 0, .13), .008, mat('grafit', '#2b2f38', .4), .035); antara((2.6, 0, .13), (2.75, 0, .13), .125, baja('cincin pensil', '#c9ced8', .3)); antara((2.75, 0, .13), (3.0, 0, .13), .12, mat('penghapus7', '#e88a8a', .8))
    induk(g.isi, (.95, .75, .03), (0, 0, .55)); p = mat('penggaris7', '#f3c64a', .3, lapis=.6, alfa=.9); kubus((6.6, .72, .07), (-.4, -3.05, .06), p, .02, (0, 0, .06)); [kubus((.02, .3 if i % 5 == 0 else .16, .004), (-3.55 + .21 * i, -2.98 + (-.02 if i % 5 == 0 else .05) + .0126 * i, .1), mat('garis7', '#3a3220', .8), 0, (0, 0, .06)) for i in range(31)]
    _stopwatch((4.55, 1.55, .12), (.22, 0, -.25), .85)
    # parasut rebah
    with Kumpul() as g: _parasut(1.35, BIRU, '#fbf3e2', (0, 0, 0), (0, 0, 0), 2)
    induk(g.isi, (4.35, -1.5, .62), (pi / 2 - .25, 0, .95), .78); _papan_meja('#cfa06a', '#a3733f'); _tembok('#d8e2ea', 8); _ruang(1250); kamera((.6, -8.8, 9.0), (.6, -.25, 0), 41); return dict(terang=.08)
def profil_datar(P, m, z=.05): return lempeng(P, .006, m, (0, 0, z), tumpul=0)
def _kertas_remas(p, r, b, w='#fbfaf4'): return bola(r, p, mat('kertas remas', w, .9, benjol=.9, frek=5, jarak=.08), (1, .92, .88), 48, (b, b * 2, b * .7), goyang=.34, frek=2.6)
def _gelang(p, R=.8, rot=(0, 0, 0)):
    with Kumpul() as g:
        bubut([(R - .06, -.2), (R + .05, -.2), (R + .08, -.12), (R + .08, .12), (R + .05, .2), (R - .06, .2), (R - .06, -.2)], mat('karet gelang', '#e0453a', .5, lapis=.4)); [bola(.13, (R * cos(a) * 1.1, R * sin(a) * 1.1, 0), baja('magnet', '#dfe3ea', .15), (1, 1, 1), 24) for a in [2 * pi * i / 14 for i in range(14)]]
    return induk(g.isi, tuple(p), rot)
def il7s_gelang():
    """Gelang yang diiklankan menambah lompatan 2 cm. Di sebelahnya keranjang sampah berisi lembar data yang diremas."""
    kubus((3.4, 2.6, 1.5), (-3.0, .8, .75), mat('meja pajang', '#f4f1ea', .5, lapis=.3), .08); kubus((1.75, 1.5, .5), (-3.72, .25, 1.72), mat('bantal pajang', '#2f3f78', .85, sss=.05), .24); _gelang((-3.72, .22, 2.42), .62, (.98, 0, 0))
    with Kumpul() as g: kubus((1.75, .85, 2.3), (0, 0, 1.15), mat('dus gelang', '#e0453a', .45, lapis=.4), .03); kubus((1.76, .02, .62), (0, -.43, 1.72), mat('pita dus', '#fff4e0', .6), .005); _angka('GELANG', .33, (0, -.45, 1.83), '#c2331f'); _angka('LOMPAT', .33, (0, -.45, 1.58), '#c2331f'); _angka('+2 cm', .56, (0, -.45, .85), '#ffe9a8')
    induk(g.isi, (-2.15, 1.05, 1.5), (0, 0, -.16))
    k = baja('kawat keranjang', '#5a6680', .35); X, Y = 2.7, .3; Rz = lambda t: 1.05 + .32 * t; T = 2.6
    [antara((X + Rz(0) * cos(a), Y + Rz(0) * sin(a), .05), (X + Rz(1) * cos(a), Y + Rz(1) * sin(a), T), .022, k) for a in [2 * pi * i / 40 for i in range(40)]]; [pipa([(X + Rz(t) * cos(a), Y + Rz(t) * sin(a), .05 + (T - .05) * t) for a in [2 * pi * i / 48 for i in range(48)]], q, k, siklik=True) for t, q in ((0, .05), (.25, .022), (.5, .022), (.75, .022), (1, .06))]; silinder(1.05, .05, (X, Y, 0), k, .01)
    r = _acak(9); [_kertas_remas((X + d * cos(q), Y + d * sin(q), z), .46, i) for i, (d, q, z) in enumerate([(.45, 0, .5), (.5, 2.1, .5), (.45, 4.2, .52), (.55, 1.0, 1.15), (.5, 3.1, 1.2), (.55, 5.2, 1.18), (.5, .2, 1.85), (.6, 2.4, 1.9), (.55, 4.4, 1.88), (.15, 1, 2.45)])]
    _kertas_remas((4.95, -1.1, .42), .46, 3); _kertas_remas((.75, -1.6, .38), .42, 6)
    with Kumpul() as g:
        lembar(lambda i, j: (-1.1 + 2.2 * i, -.8 + 1.6 * j, .06 + .05 * sin(7 * i + 3 * j) + .03 * sin(11 * j)), 30, 24, mat('lembar data', '#fbfaf4', .9), tebal=.01); s = mat('tulis data', '#4a5f9a', .8); [pipa([(-.8 + 1.6 * a / 14, .5 - .22 * i, .06 + .05 * sin(7 * (.136 + .727 * a / 14) + 3 * (.81 - .137 * i)) + .03 * sin(11 * (.81 - .137 * i)) + .022) for a in range(15)], .018, s) for i in range(5)]
    induk(g.isi, (-.55, -2.1, 0), (0, 0, .3)); kubus((46, 30, .4), (0, 6, -.2), kayu('lantai gelang', '#d9b07a', '#b0834c', .45, 'X', .45, .3), 0); _tembok('#8fb7c9', 4.6); kubus((70, .2, .5), (0, 4.4, .25), mat('lis', '#fbf8f0', .6), .03); _ruang(1300); kamera((.2, -11.6, 4.7), (.2, 0, 1.45), 40); return dict(terang=.08)

# ---------- cerita: Wina 1840-an ----------
def _rok_panjang(x, y, z0, z1, w, r0=.62, r1=.34):
    m = mat('rok' + w, w, .85, benjol=.2, frek=20)
    def f(i, j): a = 2 * pi * i; r = r0 + (r1 - r0) * j ** .8; r *= 1 + .06 * sin(11 * a) * (1 - j); return x + r * cos(a), y + r * sin(a), z0 + (z1 - z0) * j
    return lembar(f, 110, 16, m)
def il7s_klinik():
    """Dua klinik bersalin di satu rumah sakit: dokter dan mahasiswa di pintu kiri, bidan di pintu kanan."""
    d = mat('dinding klinik', '#ecdcb8', .92, benjol=.12, frek=9); kubus((40, 1, 14), (0, 4.5, 7), d, 0); kubus((40, .3, .9), (0, 3.92, .45), mat('kaki dinding', '#a89878', .9, benjol=.3, frek=7), .02); lis = mat('lis klinik', '#f7efdc', .85); kubus((40, .5, .35), (0, 3.85, 6.1), lis, .05)
    for x, t in ((-3.4, 'KLINIK 1'), (3.4, 'KLINIK 2')):
        P = lambda r, h: [(x - r, 0), (x + r, 0), (x + r, h)] + [(x + r * cos(a), h + r * sin(a)) for a in [pi * i / 20 for i in range(1, 20)]] + [(x - r, h)]
        profil(P(1.35, 2.9), .5, lis, 3.85, .04); profil(P(1.08, 2.9), .3, kayu('pintu klinik', '#6d4a30', '#452b1a', .8, 'Z', .55, .2), 3.66, .02); [kubus((.8, .08, 1.15), (x + s * .5, 3.48, z), kayu('panel pintu', '#7d583a', '#553722', .8, 'Z', .5, .2), .05) for s in (-1, 1) for z in (.95, 2.4)]; bola(.08, (x + .12, 3.42, 1.65), baja('gagang pintu', '#d9a441', .25)); kubus((2.9, .16, .72), (x, 3.62, 5.0), mat('papan klinik', '#3a4a3c', .6), .04); _angka(t, .46, (x, 3.52, 5.0), '#f7ecc8'); kubus((3.2, .9, .22), (x, 3.2, .11), mat('undakan', '#b9ad92', .9, benjol=.25, frek=8), .04)
    for x in (-7.6, 0, 7.6): kubus((1.5, .3, 2.3), (x, 3.95, 3.1), lis, .05); kubus((1.2, .34, 2.0), (x, 3.92, 3.1), mat('kaca klinik', '#8fa9b8', .15, lapis=1), .02); [kubus(u, (x, 3.72, 3.1), lis, .01) for u in ((.07, .06, 2.0), (1.2, .05, .07))]
    hitam = dict(baju='#2b2f3a', celana='#23262f', panjang=True, sepatu='#17181d', kerah='#f6f3ea')
    for n, (x, y, h, w) in enumerate(((-4.95, .8, .10, dict(rambut='#5a3a22', kulit='#e6b98f')), (-3.35, .35, -.45, dict(rambut='#2a1d18', kulit='#e0b088')), (-1.75, .95, pi + .30, dict(rambut='#8a5a30', kulit='#eac4a0')))):
        c, d_ = cos(h), sin(h); T = lambda a, b, z: (x + a * c - b * d_, y + a * d_ + b * c, z); top = lambda u: bubut([(1.0 * u, .42 * u), (.62 * u, .46 * u), (.58 * u, 1.45 * u), (.60 * u, 1.62 * u), (0, 1.62 * u)], mat('topi tinggi', '#1d2027', .5, lapis=.3), (0, 0, 0), sudut=40)
        _boneka(T(0, 0, 1.66), T(.06, 0, 2.86), [T(.62, -.30, 1.95), T(.52, .34, 1.85)] if n != 1 else [T(.55, -.32, 2.05), T(.62, .20, 2.30)], [T(.05, -.17, 0), T(-.05, .17, 0)], h, None, .05, 1.32, topi=top if n == 0 else None, **{**hitam, **w})
    for x, y, h, w in ((2.85, .55, -.35, '#7d93b8'), (4.55, .75, pi + .35, '#a87f8f')):
        c, d_ = cos(h), sin(h); T = lambda a, b, z: (x + a * c - b * d_, y + a * d_ + b * c, z); _boneka(T(0, 0, 1.58), T(.05, 0, 2.72), [T(.55, -.26, 1.80), T(.55, .26, 1.80)], [T(.05, -.15, 0), T(.05, .15, 0)], h, None, .06, 1.26, w, w, rambut='#6b4a2c', kulit='#eac4a0', panjang=True, topi=lambda u: bola(.72 * u, (-.10 * u, 0, .20 * u), mat('topi bidan', '#fbfaf4', .8, benjol=.2, frek=12), (1, 1, .82))); _rok_panjang(x, y, .05, 1.82, w, .74, .34)
        lembar(lambda i, j, x=x, y=y, h=h: (lambda r, a: (x + r * cos(a), y + r * sin(a), .30 + 1.50 * j))(.80 + (.37 - .80) * (.14 + .86 * j) ** .8, h + (1.0 - .25 * j) * (2 * i - 1)), 24, 16, mat('celemek', '#fbfaf4', .85), tebal=.02)
    r = _acak(6); kubus((60, 30, .4), (0, -6, -.26), mat('nat jalan', '#7d7468', .95), 0); [kubus((.96, .62, .12), (-13 + 1.02 * i + (.5 if j % 2 else 0), 3.0 - .68 * j, -.03 + r.uniform(-.012, .012)), mat('batu jalan%d' % r.randrange(4), ('#b3a896', '#a89d8b', '#bdb2a0', '#a3998a')[r.randrange(4)], .92, benjol=.3, frek=5), .07) for j in range(17) for i in range(27)]; langit([(-1, '#b9ad98'), (0, '#fff1dc'), (1, '#a9c8ee')], .62); matahari((.55, .62, -.62), 3.0, '#ffe9c4', 2); kamera((0, -13.4, 3.5), (0, 1, 2.8), 34); return dict(terang=.06)
def il7s_kapur():
    """Seorang dokter mencuci tangan di baskom berisi larutan kapur klorin."""
    k = kayu('meja cuci', '#8a5a34', '#57351d', .7, 'X', .5, .3); kubus((5.6, 2.3, .2), (0, .3, -.1), k, .05); [antara((x, y, -4), (x, y, -.15), .13, k) for x in (-2.55, 2.55) for y in (-.6, 1.2)]; kubus((5.2, .1, .9), (0, -.72, -.65), k, .03)
    p = mat('porselen', '#fbfaf5', .15, lapis=1); bubut([(0, .06), (.7, .06), (1.2, .5), (1.5, .95), (1.62, 1.0), (1.6, 1.07), (1.45, 1.03), (1.1, .55), (.62, .16), (0, .14)], p, (-.35, 0, 0)); pipa([(-.35 + 1.6 * cos(a), 1.6 * sin(a), 1.03) for a in [2 * pi * i / 40 for i in range(40)]], .035, mat('garis porselen', '#3f6fb0', .3, lapis=1), siklik=True); silinder(1.36, .02, (-.35, 0, .82), mat('air kapur', '#e8f1ee', .1, lapis=1, sss=.1), 0)
    K = _boneka((-.4, 2.05, .2), (-.38, 1.7, 2.05), [(-.72, .12, .98), (.02, .12, .98)], [(-.6, 2, -3.6), (-.2, 2, -3.6)], -pi / 2, -pi / 2, .42, 2.0, '#4a3b30', '#2c2a2e', rambut='#6b4a2c', kulit='#eac4a0', kerah='#fbf6ea', topi=lambda u: [kapsul((.60 * u, d * .03 * u, -.17 * u), (.55 * u, d * .23 * u, -.21 * u), .055 * u, mat('kumis', '#5a3c22', .8), .02 * u) for d in (-1, 1)])
    # kendi, stoples kapur klorin, handuk
    bubut([(0, 0), (.5, 0), (.52, .06), (.78, .7), (.72, 1.15), (.38, 1.6), (.36, 1.85), (.52, 2.15), (.48, 2.16), (.3, 1.88), (0, 1.8)], p, (2.05, .65, 0)); pipa([(2.55, .65, 1.75), (3.05, .65, 1.75), (3.1, .65, 1.15), (2.75, .65, .75)], .07, p); pipa([(2.05 + .775 * cos(a), .65 + .775 * sin(a), .72) for a in [2 * pi * i / 40 for i in range(40)]], .025, mat('garis porselen', '#3f6fb0', .3, lapis=1), siklik=True)
    bubut([(0, 0), (.6, 0), (.64, .05), (.64, 1.15), (.5, 1.3), (0, 1.3)], kaca_jernih('stoples kapur', '#9cc6d8', 1, .04, 2.0), (-2.05, -.2, 0)); bubut([(0, .06), (.57, .06), (.57, .85), (0, .95)], mat('bubuk kapur', '#fbfbf6', .95, benjol=.4, frek=16), (-2.05, -.2, 0)); silinder(.42, .22, (-2.05, -.2, 1.28), kayu('sumbat stoples', '#c9a06a', '#a57c48', 2), .05); kubus((.95, .02, .56), (-2.05, -.86, .56), mat('etiket kapur', '#f6ead0', .9), .005); _angka('KAPUR', .19, (-2.05, -.88, .66), '#3a2c1c'); _angka('KLORIN', .19, (-2.05, -.88, .46), '#3a2c1c')
    lembar(lambda i, j: (.9 + 1.0 * i, -.86 - .03 * sin(9 * i) * j if j > .35 else -.86 + 1.1 * (1 - j / .35), .02 + .03 * sin(9 * i) if j <= .35 else .02 - 1.7 * (j - .35)), 30, 40, mat('handuk', '#f3ede0', .95, benjol=.5, frek=50), tebal=.03)
    kubus((30, .3, 20), (0, 4.4, 4), mat('dinding wina', '#9db39c', .95), 0); kubus((30, .2, 5.4), (0, 4.2, -1.4), kayu('panel wina', '#7a5030', '#52331d', .5, 'Z', .5, .25), .02); kubus((3.0, .16, 3.6), (3.9, 4.15, 4.6), mat('kusen wina', '#f4ead6', .7), .05); kubus((2.6, .18, 3.2), (3.9, 4.12, 4.6), pijar('langit wina', '#fff0cf', 1.6), .01); [kubus(u, (3.9, 4.0, 4.6), mat('kusen wina', '#f4ead6', .7), .01) for u in ((.1, .08, 3.2), (2.6, .06, .1))]
    langit([(-1, '#6b5a48'), (0, '#f0dcc0'), (1, '#c9d3e2')], .5); lampu((5.5, -3, 7), 900, 2.6, '#ffe6bd', (0, .5, 1)); lampu((-7, -6, 6), 420, 4, '#dbe6fb', (0, .5, 1)); kamera((0, -9.8, 3.6), (0, .6, 1.45), 38); return dict(terang=.12)
def il7s_pulang():
    """Seorang ibu yang sehat menggendong bayinya di tempat tidur dekat jendela."""
    k = kayu('ranjang wina', '#8a5a34', '#57351d', .7, 'X', .5, .3); kubus((.3, 3.0, 3.2), (-3.6, 1.2, 1.1), k, .1); kubus((.26, 3.0, 1.7), (3.7, 1.2, .5), k, .1); kubus((7.2, 2.9, .4), (0, 1.2, .15), k, .06); kubus((7.0, 2.8, .65), (0, 1.2, .62), mat('kasur wina', '#f6f1e4', .9, benjol=.15, frek=3), .25); kubus((1.1, 2.3, 1.5), (-2.95, 1.2, 1.55), mat('bantal wina', '#fdfbf4', .9, benjol=.2, frek=3), .42, (0, -.28, 0))
    s = mat('selimut wina', '#6f8fb8', .92, benjol=.35, frek=30, jarak=.01); lembar(lambda i, j: (-1.35 + 4.9 * i, 1.2 + 1.62 * (2 * j - 1), max(.3, (1.06 + .62 * exp(-((2 * j - 1) * 1.25) ** 2) * (.45 + .55 * exp(-((i - .22) * 2.6) ** 2)) + .03 * sin(13 * i + 5 * j))) - 1.0 * max(0, abs(2 * j - 1) - .84) * 3.2), 70, 60, s, tebal=.05); lembar(lambda i, j: (-1.55 + .55 * i, 1.2 + 1.60 * (2 * j - 1), 1.16 + .56 * exp(-((2 * j - 1) * 1.25) ** 2) - 1.0 * max(0, abs(2 * j - 1) - .84) * 3.2), 10, 50, mat('lipatan selimut', '#fdfbf4', .9), tebal=.06)
    B = V((-1.20, .28, 2.02)); _boneka((-2.05, 1.15, 1.25), (-2.22, 1.08, 2.68), [tuple(B + V((-.12, -.26, -.16))), tuple(B + V((.62, .10, -.18)))], [(.05, .9, 1.1), (.05, 1.4, 1.1)], -.62, -.80, .34, 1.62, '#fbf6ea', '#fbf6ea', rambut='#7a4a28', kulit='#eac4a0', panjang=True, kuncir=True)
    kb = mat('kain bayi', '#f6cf7c', .9, benjol=.25, frek=8); kapsul(tuple(B + V((-.20, -.02, .12))), tuple(B + V((.72, .12, .02))), .33, kb, .22); K = B + V((-.50, -.16, .34)); bola(.25, tuple(K), mat('kulit bayi', '#f0c8a6', .5, sss=.2)); bola(.30, tuple(K + V((-.05, .09, .03))), kb, (1, .92, 1.02)); [bola(.030, tuple(K + V((d, -.243, .03))), mat('mata', '#1c1512', .2)) for d in (-.07, .08)]; bola(.03, tuple(K + V((.005, -.262, -.03))), mat('hidung bayi', '#e6b08c', .5)); [bola(.05, tuple(K + V((d, -.215, -.055))), mat('pipi bayi', '#f0a08c', .7), (1, .4, .8)) for d in (-.13, .14)]
    kubus((1.5, 1.4, .14), (4.95, 1.4, 1.35), k, .04); [antara((4.95 + a, 1.4 + b, -.2), (4.95 + a, 1.4 + b, 1.3), .08, k) for a in (-.6, .6) for b in (-.5, .5)]; p = mat('porselen', '#fbfaf5', .15, lapis=1); bubut([(0, 0), (.28, 0), (.42, .4), (.24, .8), (.3, .95), (.26, .95), (.2, .8), (0, .75)], p, (4.75, 1.4, 1.42)); hj = mat('daun vas', '#4f8f45', .7); r = _acak(2)
    for i in range(11): a, b = r.uniform(0, 6.3), r.uniform(.25, .7); q = V((4.75 + b * cos(a), 1.4 + b * sin(a), 2.95 + r.uniform(-.25, .35))); pipa([(4.75, 1.4, 2.2), tuple((V((4.75, 1.4, 2.6)) + q) / 2), tuple(q)], .025, hj); bola(.17, tuple(q), mat('bunga%d' % (i % 3), ('#f2c23a', '#ffffff', '#e8788a')[i % 3], .7, sss=.2), (1, 1, .7), 24)
    kubus((30, 30, .3), (0, 0, -.35), kayu('lantai wina', '#a8764a', '#7a5030', .5, 'X', .5, .25), 0); kubus((30, .3, 20), (0, 3.6, 8), mat('dinding kamar', '#e6d8b8', .95), 0); kubus((3.6, .16, 3.9), (1.2, 3.4, 4.6), mat('kusen wina', '#f4ead6', .7), .05); kubus((3.2, .18, 3.5), (1.2, 3.37, 4.6), pijar('langit wina', '#dff0ff', 2.2), .01); [kubus(u, (1.2, 3.25, 4.6), mat('kusen wina', '#f4ead6', .7), .01) for u in ((.1, .08, 3.5), (3.2, .06, .1))]
    [lembar(lambda i, j, s_=s_: (1.2 + s_ * (1.25 + 1.0 * i), 3.15 + .09 * sin(14 * i), 6.9 - 4.9 * j), 40, 10, mat('tirai wina', '#d98a5c', .9, sss=.2), tebal=.03) for s_ in (-1, 1)]
    langit([(-1, '#a89070'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((4, -4, 7), 950, 3, '#ffe9c4', (-1, 1, 1.5)); lampu((-7, -6, 6), 420, 4, '#e3ecff', (0, 1, 1.5)); kamera((.1, -10.4, 4.2), (.1, 1, 2.05), 39); return dict(terang=.1)
