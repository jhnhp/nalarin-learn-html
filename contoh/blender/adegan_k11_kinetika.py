"""Kimia Kelas 11 bab 6, Kinetika Kimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG.
Warna atom sama di semua bab Kimia 11: H putih, C abu gelap, O merah, N biru."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, asap_bahan, kepulan, cairan, lebur, loreng
from adegan_gerak import cakram, cincin, kapsul, profil
from adegan_hijau import _api, cincin_datar
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _dalam
from adegan_f11_kalor import _es
from adegan_f11_kinematika import _padang, _truk, CAT
from adegan_fisika import pohon, cemara
from adegan_sistem_linear import _mobil
from adegan_f11_termodinamika import _panci, _tutup, _dapur, _uap
from adegan_m11_fungsi import _roti

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, w='#2b2f38', rot=(pi / 2, 0, 0), tebal=.003, **o): return _teks(isi, ukuran, pos, mat('tulis' + w, w, .6), rot, tebal, huruf=HURUF, **o)

# ---------- benda yang dipakai berulang ----------
ATOM = {'H': (.62, '#f1f1ec'), 'C': (.92, '#4a5160'), 'O': (.88, '#dc3b2b'), 'N': (.9, '#3c6be0')}
def _atom(a, p, s=1, seg=40): r, w = ATOM[a]; return bola(r * s, p, mat('atom ' + a, w, .28, lapis=.9), seg=seg)
def _oksigen(p, s, a): d = Vector((a.gauss(0, 1), a.gauss(0, 1), a.gauss(0, 1))).normalized() * .66 * s; return [_atom('O', Vector(p) + d, s, 28), _atom('O', Vector(p) - d, s, 28)]
def _baja(w='#c6ccd6', kasar=.22): return mat('baja' + w, w, kasar, logam=1)
def _meja(a='#b07a48', b='#7d5230', arah='X', kasar=.42): return kubus((44, 30, .4), (0, 5, -.2), kayu('meja' + a, a, b, .5, arah, kasar, .3), .05)

# ---------- pelajaran 1: teori tumbukan ----------
def k11l_buku():
    """Buku terbuka di meja yang disinari matahari pagi. Molekul oksigen (diperbesar) beterbangan di atas halamannya."""
    p = mat('halaman', '#f6f0e0', .9, ragam=.12, gelap='#eae0c8', frek=2); z = lambda x: .3 + .42 * sin(pi * min(1, abs(x) / 3.9 * 1.05)) * (1 - .45 * abs(x) / 3.9); t = mat('tinta', '#4b4f5a', .8)
    for s in (-1, 1):
        lembar(lambda u, v, s=s: (s * (.05 + 3.9 * u), (v - .5) * 5.4, z(.05 + 3.9 * u) - .02), 30, 4, p, tebal=.02); [kubus((3.92 - .02 * i, 5.42, .04), (s * 1.98, 0, .06 + .045 * i), mat('tepi halaman' + str(i % 2), ('#e9dfc6', '#d8cbab')[i % 2], .95), .01) for i in range(5)]
    kubus((8.2, 5.7, .07), (0, 0, .03), mat('sampul buku', '#2c6a77', .5, lapis=.3), .03)
    with Kumpul() as g:
        for s in (-1, 1):
            for i in range(15):
                if s > 0 and 3 < i < 10: continue
                L = 2.9 if i % 5 != 4 else 1.7; x0 = s * 2.0 - (2.9 - L) / 2; [kubus((L / 6 - .03, .055, .012), (x0 - L / 2 + L / 12 + L / 6 * k, 2.1 - .29 * i, z(x0 - L / 2 + L / 12 + L / 6 * k) + .012), t, 0) for k in range(6)]
        [kubus((.46, 1.35, .012), (.85 + .46 * k, .28, z(.85 + .46 * k) + .013), mat('kotak gambar', '#cfe0e6', .8), 0, (0, -.16 + .06 * k, 0)) for k in range(6)]; [bola(.3 - .06 * i, (1.35 + .52 * i, .28 + .1 * (-1) ** i, z(1.35 + .52 * i) + .03), mat('hiasan' + str(i), w, .6), (1, 1, .12), 24) for i, w in enumerate(('#e08a3a', '#3f7fc4', '#4aa06a'))]
    tanpa_bayang(*g.isi); pipa([(.02, 2.7, z(0) + .02), (.03, .5, z(0) + .06), (.06, -2.7, z(0) + .03), (.2, -3.3, .16), (.5, -3.7, .05)], .055, mat('pita buku', '#c8372d', .6))
    a = random.Random(7)
    for x, y, zz, s in [(-3.3, -.7, 1.15, .2), (-2.5, 1.5, 1.7, .2), (-1.7, -1.3, 1.6, .22), (-1.1, .7, 1.25, .2), (-.3, -.5, 2.2, .22), (.35, 1.9, 1.5, .2), (.9, -1.5, 1.35, .22), (1.7, 1.2, 2.1, .21), (2.3, -.6, 1.3, .21), (3.1, 1.0, 1.4, .2), (3.6, -1.3, 1.9, .22), (-4.4, 1.3, 2.4, .2), (4.5, 1.9, 2.6, .2), (-2.9, .2, 2.9, .2), (2.6, 2.3, 3.2, .19), (-.9, 2.4, 3.1, .19), (1.1, .2, 3.3, .21), (-5.4, -.5, 1.5, .22), (5.2, -.2, 1.4, .21), (-3.9, -2.2, .8, .22), (4.7, -2.3, .75, .22), (0, 1.0, .95, .2)]: _oksigen((x, y, zz), s, a)
    bubut([(0, 0), (.8, 0), (.95, .1), (1.0, 1.7), (.94, 1.7), (.88, .16), (0, .12)], mat('cangkir baca', '#f2ece0', .25, lapis=.8), (6.6, 1.9, 0)); pipa([(7.5, 1.9, 1.35), (8.05, 1.9, 1.3), (8.1, 1.9, .7), (7.5, 1.9, .4)], .1, mat('cangkir baca', '#f2ece0', .25, lapis=.8)); silinder(.9, .03, (6.6, 1.9, 1.3), mat('teh', '#8a4a1c', .2, lapis=.6), .01)
    antara((-7.0, -1.6, .13), (-4.95, -2.6, .13), .12, mat('pensil baca', '#f0b429', .4, lapis=.5), seg=6); antara((-4.95, -2.6, .13), (-4.6, -2.77, .13), .12, mat('ujung pensil', '#e2b885', .7), .02)
    _meja('#c0854e', '#8c5a32'); layar('#e6dccb', 40, 9, 20, 3, -.2, mat('dinding baca', '#dcd2bf', .95)); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .45); matahari((.75, .5, -.62), 3.0, '#ffe6bd', 2.5); lampu((7, -6, 7), 260, 5, '#dbe8ff', (0, 0, 1))
    kamera((.3, -12.4, 7.4), (.35, .15, .95), 40); return dict(terang=.05)

# ---------- pelajaran 2: energi aktivasi ----------
def _korek(p, q, w='#c8372d', hangus=False):
    """Batang korek persegi dari p ke q; kepalanya di q."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); L = (q - p).length; m = kayu('batang korek', '#e8c48a', '#cfa062', 1.5, 'Z', .7, 0); o = kubus((.17, .17, L), (0, 0, L / 2), m, .015); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); o.location = p + d * L / 2
    b = bola(.17, q - d * .05, mat('kepala korek' + w, w, .75, benjol=.4, frek=30), (.95, .95, 1.5), 28); b.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return d
def k11l_korek():
    """Korek api yang menyala, bersandar di kotaknya; di depannya masih ada korek yang belum dinyalakan."""
    k = mat('kotak korek', '#d9a13a', .6); s = mat('sisi gesek', '#5a2f24', .9, benjol=.6, frek=60); d = mat('kardus dalam', '#efe6d2', .85)
    with Kumpul() as g:
        [kubus(u, q, k, .03) for u, q in (((4.4, 2.8, .07), (0, 0, 0)), ((4.4, 2.8, .07), (0, 0, 1.15)))]; [kubus((4.4, .07, 1.2), (0, y, .575), s, .02) for y in (-1.38, 1.38)]
        kubus((3.6, 2.0, .02), (0, 0, 1.2), mat('label', '#f6efe0', .7), .01); [bola(.5 - .13 * i, (0, 0, 1.215), mat('api label' + str(i), w, .6), (.8, 1.3, .03), 24) for i, w in enumerate(('#d9493a', '#f0a02e', '#ffe08a'))]
        kubus((4.2, 2.55, .06), (1.9, 0, .1), d, .01); [kubus((4.2, .06, .85), (1.9, y, .5), d, .01) for y in (-1.27, 1.27)]; kubus((.06, 2.55, .85), (4.0, 0, .5), d, .01); a = random.Random(3)
        for i in range(26): y = -1.08 + .24 * (i % 10); zz = .26 + .19 * (i // 10); _korek((.6, y, zz), (3.62 + a.uniform(-.12, .1), y + a.uniform(-.05, .05), zz + a.uniform(-.02, .02)))
    induk(g.isi, (-1.7, .4, .04), (0, 0, -.22))
    x, y = 4.1, -.7; o = kayu('penjepit korek', '#a8703f', '#6b4123', 1); kubus((1.25, 1.25, .62), (x, y, .31), o, .08); p, q = (x, y, .5), (x - .12, y, 3.05); _korek(p, q, '#3a2620'); v = Vector(q)
    luar, dalam, biru = nyala_bahan('api korek', '#ff9a1f', 5, .8, 1.2, True, '#ffd24a'), nyala_bahan('api korek dalam', '#ffe9a8', 9, .85, 1.3), nyala_bahan('api korek biru', '#4f7dff', 3, .6, 1.2)
    for m, r, h, z0 in ((luar, .5, 2.35, -.4), (dalam, .29, 1.5, -.28), (biru, .4, .6, -.45)): bubut([(r * sin(pi * u ** .55) ** .85, h * u) for u in [i / 24 for i in range(25)]], m, v + Vector((0, 0, z0)), seg=40, rot=(0, -.04, 0), sudut=0).visible_shadow = False
    titik(v + Vector((-.1, -.4, .8)), 420, '#ffae52', .3)
    [_korek((x, y, .1), (x + 2.6 * cos(r), y + 2.6 * sin(r), .1)) for x, y, r in ((-4.9, -2.3, .12), (-1.4, -2.7, -.18), (6.4, .9, .7))]
    _meja('#5a4334', '#35261d'); layar('#2a3144', 40, 9, 20, 3, -.2, mat('dinding korek', '#323a50', .95)); langit([(-1, '#1c2130'), (0, '#59637e'), (1, '#9fb0d0')], .35); lampu((-7, -7, 7), 620, 3.5, '#d9e2ff', (-1, 0, .6)); lampu((5, 6, 7), 300, 3, '#ffd9a8', (0, 0, 1)); kamera((.3, -13.6, 5.8), (.75, -.2, 2.2), 38); return dict(terang=.2)

# ---------- pelajaran 3: laju reaksi ----------
def _garis_banyak(nama, P, m, r=.02):
    """Banyak garis patah dalam satu benda, supaya cepat. P = [[(x, y, z, tebal), …], …]; tebal mengalikan r."""
    c = bpy.data.curves.new(nama, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 1
    for t in P:
        s = c.splines.new('POLY'); s.points.add(len(t) - 1)
        for q, (x, y, z, w) in zip(s.points, t): q.co, q.radius = (x, y, z, 1), w
    o = bpy.data.objects.new(nama, c); bpy.context.collection.objects.link(o); c.materials.append(m); return o
def _kembang_api(pos, R, w1, w2, n, benih, jatuh=.22):
    """Satu ledakan kembang api: garis cahaya ke segala arah, melengkung turun, dengan ujung yang terang."""
    a = random.Random(benih); c = Vector(pos); G, U = [], []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; q = 2.39996 * i; h = (1 - z * z) ** .5; d = Vector((h * cos(q), h * sin(q) * .35, z)) + Vector((a.gauss(0, .06), 0, a.gauss(0, .06))); L = R * a.uniform(.82, 1.05)
        T = [(c + d * L * u - Vector((0, 0, jatuh * R * u ** 2.2)), .25 + 1.0 * u) for u in (.3, .42, .54, .66, .78, .9, 1)]; G.append([(*p, t) for p, t in T]); p = T[-1][0]; U.append([(p.x, p.y, p.z, 1), (p.x + .02, p.y, p.z - .1, 1)])
    _garis_banyak('garis api', G, pijar('garis api' + w1, w1, 2.6), .02 * R / 3); _garis_banyak('ujung api', U, pijar('ujung api' + w2, w2, 9), .055 * R / 3)
def k11l_pagar():
    """Pagar besi tua yang berkarat pada malam hari. Di langit di belakangnya kembang api meledak."""
    karat = mat('karat', '#8d4a26', .95, benjol=.9, frek=9, jarak=.05, ragam=.95, gelap='#3f1d0f'); tua = mat('karat tua', '#6b3620', .95, benjol=1, frek=14, jarak=.05, ragam=.8, gelap='#2c140b'); cat = mat('cat pagar', '#2c5a58', .6, benjol=.5, frek=7, jarak=.03, ragam=.95, gelap='#8a4319')
    for i in range(-8, 9):
        x = i * 1.22 + .2; m = (cat, karat, tua, karat, cat)[(i * 7) % 5]; kubus((.2, .2, 5.6), (x, 0, 2.6), m, .03); bubut([(0, 1.0), (.16, .42), (.21, .24), (.09, .08), (.17, 0), (0, 0)], m, (x, 0, 5.38), seg=20)
        kubus((.3, .3, .16), (x, 0, 1.05), tua, .03); kubus((.3, .3, .16), (x, 0, 4.65), tua, .03)
    [kubus((24, .13, .3), (0, 0, z), m, .03) for z, m in ((1.05, karat), (4.65, tua))]
    a = random.Random(5); [bola(a.uniform(.03, .075), (a.uniform(-9, 9), -.13, z + a.uniform(-.1, .1)), tua, (1, .5, 1), 10) for z in (1.05, 4.65) for _ in range(60)]
    kubus((40, 3, .8), (0, 1, -.35), mat('tembok bawah', '#6d6a72', .95, benjol=.7, frek=5, ragam=.4, gelap='#45434c'), .06)
    _kembang_api((7.4, 26, 13.6), 6.6, '#ff9a2e', '#ffe9a0', 190, 1); _kembang_api((-9.4, 28, 15.2), 5.4, '#ff3355', '#ffc2cc', 150, 2); _kembang_api((-1.6, 30, 17.6), 3.4, '#2fc4b0', '#c8fff2', 110, 3)
    P = [[(7.4 + .25 * sin(u * 5), 26, -4 + 14 * u, .3 + .5 * u) for u in [i / 14 for i in range(15)]]]; _garis_banyak('jejak', P, pijar('jejak api', '#ff9a4a', 2.2), .07)
    langit([(-1, '#0b1026'), (0, '#26305c'), (.35, '#141b3c'), (1, '#090d20')], .8); lampu((-6, -8, 6.5), 1150, 2.2, '#ffe3c0', (-1, 0, 2.8)); lampu((9, 10, 9), 520, 5, '#ffb36b', (2, 0, 3)); lampu((-9, 9, 10), 420, 5, '#ff7d92', (-3, 0, 3)); titik((6.6, 22, 13), 5000, '#ffc070', 1)
    kamera((-1.0, -12.5, 3.2), (.4, 0, 4.75), 32); return dict(terang=.2)

# ---------- pelajaran 4: laju dan koefisien reaksi ----------
def _roda_sepeda(p, r=1.0, rot=(0, 0, 0), n=20):
    """Roda sepeda di bidang XZ setempat, pusatnya di p."""
    b, s, k = mat('ban sepeda', '#23252c', .75, benjol=.3, frek=40), mat('pelek', '#cdd3dd', .22, logam=1), mat('jari-jari', '#dde2ea', .3, logam=1)
    with Kumpul() as g:
        cincin(0, 0, 0, r, .085, b); cincin(0, 0, 0, r - .115, .045, s); cakram(0, 0, 0, .13, .22, s, .04); cakram(0, 0, 0, .05, .34, mat('as', '#3a3f4a', .4, logam=1), .01)
        for i in range(n): t = 2 * pi * i / n; u = t + (.55 if i % 2 else -.55); y = .07 * (-1) ** (i // 2); antara((.11 * cos(u), y, .11 * sin(u)), ((r - .13) * cos(t), 0, (r - .13) * sin(t)), .009, k, seg=6, tumpul=0)
    return induk(g.isi, p, rot)
def _rangka_sepeda(p, w, rot=(0, 0, 0), skala=1, lengkap=False):
    """Rangka sepeda dengan garpu. Poros belakang di (-1.4, 0, 1), poros depan di (1.5, 0, 1)."""
    f, s, h = mat('cat rangka' + w, w, .28, lapis=.8), mat('logam rangka', '#cdd3dd', .22, logam=1), mat('hitam sepeda', '#23262d', .55)
    with Kumpul() as g:
        A, B, P, D, H, G = (-1.4, 0, 1), (1.5, 0, 1), (-.2, 0, .86), (-.62, 0, 2.55), (1.0, 0, 2.5), (1.09, 0, 2.18)
        for p1, p2, r in ((P, D, .075), (D, (1.03, 0, 2.42), .07), (P, G, .085), (H, G, .1)): antara(p1, p2, r, f)
        for y in (-.14, .14): antara((A[0], y, A[2]), (P[0] - .1, y * .6, P[2]), .04, f); antara((A[0], y, A[2]), (-.57, y * .5, 2.38), .035, f); pipa([(1.1, y * .7, 2.14), (1.2, y, 1.85), (1.36, y, 1.3), (B[0], y, B[2])], .045, f)
        silinder(.14, .26, (P[0], .13, P[2]), s, .02, (pi / 2, 0, 0)); [bola(.07, (A[0], y, A[2]), s, seg=16) for y in (-.14, .14)]
        if lengkap:
            antara(D, (-.72, 0, 2.95), .045, s); o = bola(.42, (-.74, 0, 3.0), h, (1, .38, .2), 32); antara(H, (.96, 0, 2.86), .05, s); pipa([(.86, -.62, 2.86), (.98, -.4, 2.92), (.98, 0, 2.92), (.98, .4, 2.92), (.86, .62, 2.86)], .04, s); [antara((.86, y, 2.86), (.7, y * 1.05, 2.84), .06, h) for y in (-.62, .62)]
            cincin(P[0], -.2, P[2], .3, .035, s); cakram(P[0], -.2, P[2], .24, .03, mat('gir depan', '#8d95a5', .35, logam=1)); cincin(A[0], -.2, A[2], .14, .04, s)
            pipa([(P[0], -.2, P[2] + .3), (A[0], -.2, A[2] + .15)], .018, h); pipa([(P[0], -.2, P[2] - .3), (A[0], -.2, A[2] - .15)], .018, h)
            for q, y in ((-.5, -.3), (pi - .5, .3)): c = (P[0] + .55 * cos(q), y, P[2] + .55 * sin(q)); antara((P[0], y, P[2]), c, .035, s); kubus((.3, .16, .07), (c[0], y * 1.5, c[2]), h, .02)
    return induk(g.isi, p, rot, skala)
def k11l_bengkel():
    """Bengkel sepeda: tiga rangka tergantung di dinding, enam roda berjajar di rak, dan satu sepeda yang sudah jadi."""
    d = mat('dinding bengkel', '#e9e3d4', .95, benjol=.25, frek=3); kubus((44, .3, 16), (0, 4.2, 7), d, 0); kubus((44, 20, .3), (0, -4, -.15), mat('lantai bengkel', '#9aa0a3', .7, benjol=.25, frek=3, ragam=.25, gelap='#7c8386'), .02); kubus((44, .12, .5), (0, 4.0, .25), mat('lis', '#5b7c83', .6), .02)
    s = mat('gantungan', '#5a6270', .35, logam=1); kubus((11.6, .22, .3), (-4.1, 3.9, 6.55), kayu('papan gantung', '#c08a55', '#8a5a34', 1), .04)
    for i, w in enumerate(('#d9483b', '#2f6fd0', '#f0b429')): x = -8.0 + 3.85 * i; _rangka_sepeda((x, 3.1, 3.1), w, (0, 0, 0), 1.12); [pipa([(x + a, 3.9, 6.35), (x + a, 3.0, 6.3), (x + a, 2.95, 5.9), (x + a, 3.1, 5.78)], .05, s) for a in (-.35, .75)]
    m = kayu('rak roda', '#b98352', '#7d5230', 1); [kubus((9.6, .18, .22), (-4.4, y, z), m, .03) for y, z in ((.9, .25), (2.1, .25), (.9, .85), (2.1, .85))]; [kubus((.2, 1.4, 1.1), (x, 1.5, .55), m, .03) for x in (-9.2, .4)]
    for i in range(6): _roda_sepeda((-8.3 + 1.56 * i, 1.5, 1.22), 1.12, (0, 0, .95))
    with Kumpul() as g: _rangka_sepeda((0, 0, 0), '#2a9d6f', lengkap=True); _roda_sepeda((-1.4, 0, 1)); _roda_sepeda((1.5, 0, 1))
    induk(g.isi, (4.7, .2, .1), (0, 0, -.16), 1.28); antara((3.0, .5, .08), (3.0, .45, 1.32), .05, s); antara((2.6, .5, .05), (3.4, .5, .05), .05, s)
    kubus((3.4, 1.0, .16), (6.3, 3.6, 5.7), kayu('papan alat', '#c08a55', '#8a5a34', 1), .03); [silinder(.3, .62, (5.4 + .8 * i, 3.6, 5.79), mat('kaleng' + str(i), w, .35, lapis=.5), .03) for i, w in enumerate(('#d9483b', '#f0b429', '#3a7fc4'))]
    langit([(-1, '#b9b2a4'), (0, '#ffffff'), (1, '#e6eef8')], .55); matahari((.5, .75, -.75), 2.6, '#ffedd0', 3); lampu((-8, -8, 9), 420, 5, '#e8f0ff', (-3, 2, 3))
    kamera((-.3, -15.8, 5.0), (-.45, 1.4, 3.2), 33.5); return dict(terang=.05)

# ---------- pelajaran 5: pengaruh konsentrasi ----------
def _lidah_api(p, s=1.0, nama='lidah', miring=0):
    """Satu lidah api kecil yang pangkalnya di p."""
    luar, dalam, biru = nyala_bahan(nama + ' luar', '#ff9a1f', 5, .8, 1.2, True, '#ffd24a'), nyala_bahan(nama + ' dalam', '#ffe9a8', 9, .85, 1.3), nyala_bahan(nama + ' biru', '#4f7dff', 3, .6, 1.2); p = Vector(p)
    for m, r, h, z0 in ((luar, .5, 2.35, -.4), (dalam, .29, 1.5, -.28), (biru, .4, .6, -.45)): bubut([(s * r * sin(pi * u ** .55) ** .85, s * h * u) for u in [i / 24 for i in range(25)]], m, p + Vector((0, 0, s * z0)), seg=40, rot=(0, miring, 0), sudut=0).visible_shadow = False
def k11l_bara():
    """Dua stoples kaca. Di stoples udara lidi hanya membara, di stoples oksigen lidi menyala terang."""
    g = kaca_jernih('kaca stoples', '#8fb7cf', .9, .04, 2.0); tepi = mat('tepi stoples', '#cfe0ea', .1, lapis=1, alfa=.55); a = random.Random(4)
    for x, isi, api in ((-3.3, 'udara', 0), (3.3, 'oksigen', 1)):
        wadah(1.75, 4.3, .09, g, (x, 0, .04), bulat=.4); [pipa([(x + r * cos(2 * pi * i / 24), r * sin(2 * pi * i / 24), z) for i in range(24)], t, tepi, siklik=True) for r, t, z in ((1.72, .07, 4.32), (1.5, .05, .1))]
        k = kubus((1.95, .05, .74), (x - .1, -1.82, 1.0), mat('label stoples', '#f7f1e2', .8), .01, (0, 0, .0)); tulis(isi, .5, (x - .1, -1.86, 1.0), '#2b3a55')
        for i in range(5 if not api else 24): _oksigen((x + a.uniform(-1.1, 1.1), a.uniform(-.7, .9), a.uniform(1.7 if i % 2 else .5, 3.9)), .115, a) if abs(i) else None
        p, q = Vector((x + 1.75, .1, 6.3)), Vector((x - .05, -.1, 2.35)); lidi = kayu('lidi', '#d9b074', '#b98a4d', 2, 'Z', .7, 0); antara(p, q, .085, lidi); d = (q - p).normalized(); antara(q - d * .55, q + d * .02, .087, mat('arang lidi', '#1d1613', .95), .07)
        b = bola(.12, q, pijar('bara' + str(api), '#ff5a1e', 9 if not api else 14), (1, 1, 1.4)); b.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); titik(q + Vector((0, -.35, .1)), 30 if not api else 460, '#ff7a35' if not api else '#ffb455', .15)
        if api: _lidah_api(q + Vector((.02, 0, .2)), .82, 'api oksigen')
    _meja('#6d4a30', '#432c1c'); layar('#2b3b4a', 40, 9, 20, 3, -.2, mat('dinding stoples', '#2f4250', .95)); langit([(-1, '#1c2430'), (0, '#5c6c7e'), (1, '#a8bdd6')], .5); lampu((-7, -7, 8), 520, 3.5, '#dbe6ff', (-1, 0, 2)); lampu((6, 7, 8), 420, 3, '#cfe4ff', (0, 0, 2)); kamera((0, -14.6, 4.4), (0, 0, 2.95), 37); return dict(terang=.25)

# ---------- pelajaran 6: luas permukaan sentuh ----------
def _serutan(p, r, putaran, lebar, rot, m):
    """Satu ikal serutan kayu: pita tipis yang menggulung."""
    f = lambda u, v: ((r * (.45 + .55 * u)) * cos(2 * pi * putaran * u), (v - .5) * lebar + .25 * lebar * u, (r * (.45 + .55 * u)) * sin(2 * pi * putaran * u))
    return lembar(f, max(12, int(26 * putaran)), 2, m, p, rot, .022, 'serutan')
def k11l_serutan():
    """Balok kayu besar yang hanya hangus di dekat korek, dan setumpuk serutan dari kayu yang sama yang terbakar."""
    a = random.Random(12); kulit = mat('kulit kayu', '#6b4a32', .95, benjol=1, frek=5, jarak=.09, ragam=.7, gelap='#3d291b'); muka = kayu('muka kayu', '#d9ab72', '#b98350', 2.2, 'X', .75, 0); cincin_k = mat('lingkar tahun', '#a8733f', .85)
    with Kumpul() as g:
        silinder(1.45, 5.0, (0, 0, 0), kulit, .05, (0, pi / 2, 0)); silinder(1.36, .06, (4.98, 0, 0), muka, .02, (0, pi / 2, 0)); [pipa([(5.05, r * cos(2 * pi * i / 28) * (1 + .03 * sin(3 * i)), r * sin(2 * pi * i / 28)) for i in range(28)], .014, cincin_k, siklik=True) for r in (.2, .42, .64, .85, 1.04, 1.2)]
    induk(g.isi, (-6.9, .9, 1.45), (0, 0, -.2)); bola(.95, (-2.85, -.95, 1.0), mat('hangus', '#14100e', .98, benjol=.6, frek=14), (1.15, .42, .95), 36)
    d = Vector((-2.5, -1.75, .62)); _korek((-.65, -2.5, .2), d); bola(.22, (-1.3, -2.25, .1), mat('kerikil', '#8a8782', .95, benjol=.4, frek=6), (1.3, 1, .75), 20, goyang=.2); _lidah_api(d + Vector((0, 0, .1)), .52, 'api korek kecil'); titik(d + Vector((0, -.4, .6)), 90, '#ffae52', .2)
    s = [kayu('serutan' + str(i), w, v, 3, 'X', .8, 0) for i, (w, v) in enumerate((('#efc98f', '#d8a566'), ('#e6b878', '#c98f50'), ('#f4d6a4', '#dfb277')))]
    for i in range(75): q, t = a.uniform(0, 2 * pi), a.random() ** .6; h = 1.25 * (1 - t) ** .8; _serutan((4.3 + 2.15 * t * cos(q), -.1 + 1.45 * t * sin(q), .2 + h * a.uniform(.2, 1)), a.uniform(.17, .34), a.uniform(1.2, 2.6), a.uniform(.22, .42), (a.uniform(-1.2, 1.2), a.uniform(-1.2, 1.2), a.uniform(0, 6.3)), s[i % 3])
    _api(4.2, .05, .65, 3.1, 21, 17); _api(3.3, -.3, .4, 1.7, 5, 6); _api(5.2, -.2, .45, 1.9, 8, 6); titik((4.2, -.6, 1.9), 760, '#ff9a42', .5); [bola(a.uniform(.015, .035), (4.3 + a.gauss(0, .25 + .13 * z), a.gauss(0, .4), z), pijar('percik serutan', '#ffb04a', 7), seg=8) for z in [a.uniform(2.8, 5.6) for _ in range(22)]]
    kubus((44, 26, .5), (0, 3, -.25), mat('batu alas', '#7d7a78', .9, benjol=.5, frek=2.5, ragam=.5, gelap='#5a5857'), .06); layar('#2c3f52', 44, 11, 20, 4, -.6, mat('senja', '#31465a', .95)); langit([(-1, '#1f2a36'), (0, '#6f7f93'), (1, '#b7c9de')], .5); lampu((-8, -8, 8), 620, 4, '#e4ecff', (-3, 0, 1)); lampu((8, 8, 8), 300, 3, '#cfe0ff', (2, 0, 1)); kamera((0, -14.5, 4.6), (-.15, 0, 1.95), 37); return dict(terang=.2)

# ---------- pelajaran 7: pengaruh suhu ----------
def _stik(p, q, terang, nama):
    """Stik cahaya yang menyala: tabung plastik berisi cairan pendar, dengan kait di ujungnya. terang 0 sampai 1."""
    w = campur('#4f8f2a', '#c8ff4a', terang); d = (Vector(q) - Vector(p)).normalized(); kapsul(p, q, .27, mat('pendar ' + nama, w, .35, lapis=.6, pijar=.5 + 9 * terang ** 2)); s = Vector(q) + d * .22
    antara(s, s + d * .3, .2, mat('tutup stik', '#e9ecea', .4)); pipa([s + d * .3 + Vector((.17 * cos(t), 0, .17 + .17 * sin(t))) for t in [pi * (1.5 + i / 6) for i in range(11)]], .045, mat('tutup stik', '#e9ecea', .4))
def k11l_stik():
    """Tiga gelas di ruang gelap: air es, air biasa, dan air panas. Stik cahaya di air panas menyala paling terang."""
    g = kaca_jernih('kaca gelas ukur', '#9cc6d8', 1, .04, 2.0); tepi = mat('tepi gelas ukur', '#d5e6ee', .1, lapis=1, alfa=.6); a = random.Random(3)
    for x, isi, terang in ((-4.75, 'air es', .12), (0, 'air biasa', .5), (4.75, 'air panas', 1)):
        wadah(1.62, 3.7, .08, g, (x, 0, .04), bulat=.25); [pipa([(x + r * cos(2 * pi * i / 28), r * sin(2 * pi * i / 28), z) for i in range(28)], t, tepi, siklik=True) for r, t, z in ((1.6, .07, 3.72), (1.45, .05, .1))]
        silinder(1.5, 2.75, (x, 0, .14), cairan('air gelas ' + isi, '#5d93ad', .2, .03), .04); _stik((x - .75, .1, .62), (x + .62, .1, 4.15), terang, isi); titik((x, -.5, 1.9), 25 + 900 * terang ** 2, '#b8ff52', .5)
        kubus((2.3, .06, .72), (x, -2.15, .4), mat('label gelas', '#f3efe2', .85, pijar=.42), .02, (-.16, 0, 0)); tulis(isi, .46, (x, -2.2, .41), '#16223a', (pi / 2 - .16, 0, 0))
    for i in range(13): q, r = a.uniform(0, 6.3), 1.12 * a.random() ** .5; _es(-4.75 + r * cos(q), r * sin(q), a.uniform(2.35, 3.0), a.uniform(.5, .68), i, .55)
    kepulan(4.75, .1, 3.6, 2.6, .34, '#cfe0d2', 9, (.1, 0), .2, 5); _meja('#3c2f2a', '#241b18'); layar('#1c2735', 40, 9, 20, 3, -.2, mat('dinding gelap', '#1f2b3a', .95)); langit([(-1, '#0d131c'), (0, '#223044'), (1, '#40587a')], .4)
    lampu((-7, -8, 9), 520, 4, '#cfdcff', (-1, 0, 1.5)); lampu((5, 7, 8), 260, 3, '#bcd2ff', (0, 0, 2)); kamera((0, -15, 5.0), (0, 0, 2.55), 36); return dict(terang=.2)

# ---------- pelajaran 8: menghitung pengaruh suhu ----------
def _tungku(x, y, r=2.0):
    """Satu tungku kompor gas: kepala pembakar, api biru melingkar, dan kaki penyangga."""
    hitam = mat('besi tungku', '#1d2026', .55, logam=.4); silinder(1.1, .34, (x, y, .5), _baja('#8f97a3', .35), .06); silinder(.8, .2, (x, y, .84), hitam, .05); api = nyala_bahan('api gas', '#3f86ff', 4, .95, 1.1, True, '#9fd0ff')
    for i in range(26): q = 2 * pi * i / 26; bubut([(0, 0), (.09, .06), (.08, .2), (.03, .42), (0, .52)], api, (x + 1.02 * cos(q), y + 1.02 * sin(q), .82), seg=14, rot=(-.5 * sin(q), .5 * cos(q), 0)).visible_shadow = False
    for i in range(4): q = pi / 4 + i * pi / 2; pipa([(x + r * cos(q), y + r * sin(q), .5), (x + r * cos(q), y + r * sin(q), 1.32), (x + .75 * cos(q), y + .75 * sin(q), 1.32)], .1, hitam)
def k11l_presto():
    """Dua panci di kompor gas: panci biasa yang tutupnya terbuka sedikit dan panci presto yang tertutup rapat."""
    _dapur('#cdd9dc', '#e6eef0'); kubus((15.6, 5.8, .5), (0, .3, .25), mat('badan kompor', '#30343c', .3, lapis=.5), .16); [silinder(.42, .32, (x, -2.62, .3), _baja('#c9ced6', .3), .06, (pi / 2, 0, 0)) for x in (-6.8, -.9, .9, 6.8)]; [_tungku(x, .4) for x in (-3.9, 3.9)]
    _panci(-3.9, .4, 1.38, 2.35, 2.5, logam=True); _tutup(-3.55, .4, 4.05, 2.35, miring=.16, logam=True); [_uap(-6.0 - .15 * i, .4, 4.2, 3.1, .34, 9, .2, i + 2, (-.12, 0)) for i in range(2)]
    b, h = _baja('#cfd5df', .22), mat('gagang presto', '#1b1d23', .45, lapis=.3); bubut([(0, 0), (2.0, 0), (2.3, .16), (2.35, .45), (2.35, 2.45), (2.52, 2.5), (2.52, 2.86), (2.35, 2.92), (2.2, 3.05), (1.5, 3.32), (.8, 3.45), (0, 3.48)], b, (3.9, .4, 1.38), sudut=35); pipa([(3.9 + 2.44 * cos(2 * pi * i / 60), .4 + 2.44 * sin(2 * pi * i / 60), 4.06) for i in range(60)], .075, h, siklik=True)
    for z, t in ((3.62, .26), (4.12, .24)): kubus((2.5, .62, t * 1.6), (7.4, .1, z), h, .14)
    kubus((.75, .7, .42), (1.25, .2, 3.85), h, .14); silinder(.24, .42, (3.9, .4, 4.8), b, .04); silinder(.34, .36, (3.9, .4, 5.16), h, .08); bola(.13, (4.95, .1, 4.72), mat('katup merah', '#d63a2f', .35, lapis=.6), seg=20); _uap(3.9, .4, 5.6, 2.3, .13, 9, .5, 4, (.06, 0))
    for x, c, w in ((-3.9, '100 °C', '2 jam'), (3.9, '120 °C', '30 menit')): kubus((3.3, .1, 1.62), (x, -3.75, .84), mat('papan suhu', '#fbf7ea', .8, pijar=.08), .05, (-.2, 0, 0)); tulis(c, .66, (x, -3.79, 1.16), '#20304c', (pi / 2 - .2, 0, 0)); tulis(w, .5, (x, -3.93, .5), '#a4480f', (pi / 2 - .2, 0, 0))
    kamera((0, -17.5, 6.6), (0, 0, 3.05), 36); return dict(terang=.02)

# ---------- pelajaran 9: katalis ----------
def _tabung_ukur(x, y, r=.92, t=4.4):
    """Gelas ukur berkaki lebar dengan garis skala."""
    g = kaca_jernih('kaca tabung ukur', '#9cc6d8', 1, .04, 2.0); wadah(r, t, .07, g, (x, y, .18), bulat=.2, bibir=.06); silinder(r + .5, .2, (x, y, .02), g, .06); tepi = mat('tepi tabung ukur', '#d5e6ee', .1, lapis=1, alfa=.65); garis = mat('skala tabung', '#f4f8fa', .6)
    [pipa([(x + q * cos(2 * pi * i / 28), y + q * sin(2 * pi * i / 28), z) for i in range(28)], w, tepi, siklik=True) for q, w, z in ((r + .03, .055, t + .18), (r - .08, .04, .3), (r + .48, .05, .16))]
    for i in range(9): L = .5 if i % 2 == 0 else .3; pipa([(x + (r + .012) * sin(u), y - (r + .012) * cos(u), .9 + .36 * i) for u in [L * j / 6 for j in range(7)]], .017, garis)
def k11l_busa():
    """Dua gelas ukur berisi hidrogen peroksida dan sabun. Yang diberi sedikit kalium iodida menyemburkan busa tebal."""
    a = random.Random(8); gb = mat('gelembung ukur', '#ffffff', .1, lapis=1, alfa=.75)
    for x in (-4.4, 2.2): _tabung_ukur(x, 0)
    silinder(.84, 1.5, (-4.4, 0, .28), cairan('peroksida tenang', '#bfe0ee', .42, .03), .05); [bola(a.uniform(.03, .06), (-4.4 + a.uniform(-.7, .7), -.35 + a.uniform(-.3, .2), a.uniform(.5, 1.75)), gb, seg=14) for _ in range(16)]; [bola(a.uniform(.06, .12), (-4.4 + .72 * cos(q), .72 * sin(q), 1.8), gb, seg=14) for q in [a.uniform(0, 6.3) for _ in range(26)]]
    J = [(2.2, 0, .9, .8), (2.2, 0, 4.4, .82), (2.2, 0, 5.2, 1.12), (2.3, 0, 6.0, 1.02), (2.5, -.05, 6.55, .72)]; K = [(2.6, 0, 5.4, .95), (3.75, -.2, 4.9, .92), (4.15, -.45, 3.7, .9), (4.1, -.7, 2.3, .95), (4.25, -.95, 1.0, 1.15), (5.4, -1.0, .6, .95), (6.3, -.7, .42, .62)]; M = [(1.9, 0, 5.2, .9), (.85, -.15, 4.75, .8), (.55, -.35, 3.8, .68), (.6, -.5, 3.0, .5)]
    L = [(p[:3], q[:3], p[3], q[3]) for R in (J, K, M) for p, q in zip(R, R[1:])] + [((4.2, -1.1, .9), (3.5, -1.9, .5), 1.0, .7)]
    b = loreng('busa raksasa', '#fff8ec', '#ffa63d', .42, .3, .75, 'X', 5.5); n = b.node_tree; u = n.nodes.new('ShaderNodeTexVoronoi'); u.inputs['Scale'].default_value = 7; t = n.nodes.new('ShaderNodeBump'); t.inputs['Strength'].default_value = .55; t.inputs['Distance'].default_value = .09; t.invert = True; n.links.new(n.nodes['Texture Coordinate'].outputs['Object'], u.inputs['Vector']); n.links.new(u.outputs['Distance'], t.inputs['Height']); n.links.new(t.outputs[0], n.nodes['Principled BSDF'].inputs['Normal']); lebur(L, b, .055, 3, 'busa raksasa')
    for _ in range(420): p, q, r1, r2 = a.choice(L[1:]); t = a.random(); c = Vector(p).lerp(Vector(q), t); d = Vector((a.gauss(0, 1), -abs(a.gauss(0, 1)), a.gauss(0, 1))).normalized(); c += d * (r1 + (r2 - r1) * t) * .985; bola(a.uniform(.03, .085), (c.x, c.y, max(.05, c.z)), mat('buih', '#fffaf1', .3, lapis=.7, sss=.2), seg=12)
    putih = mat('kristal KI', '#ffffff', .15, lapis=.8, sss=.1); bubut([(0, .05), (.7, .05), (1.05, .3), (1.12, .3), (.78, 0), (0, 0)], mat('cawan', '#f1f4f5', .2, lapis=.8), (-1.1, -1.5, .02)); [kubus((s_, s_, s_), (-1.1 + d * cos(q), -1.5 + d * sin(q), .12 + a.uniform(0, .3) * (1 - d)), putih, .01, (a.uniform(0, 1.5), a.uniform(0, 1.5), a.uniform(0, 1.5))) for s_, d, q in [(a.uniform(.1, .17), .62 * a.random() ** .5, a.uniform(0, 6.3)) for _ in range(70)]]
    for x, y, t, w in ((-4.4, -2.0, 'tanpa KI', 2.4), (-1.1, -3.0, 'KI', 1.15), (1.55, -2.75, 'diberi KI', 2.5)): kubus((w, .06, .66), (x, y, .36), mat('label ukur', '#fbf7ea', .85, pijar=.12), .02, (-.16, 0, 0)); tulis(t, .4, (x, y - .05, .37), '#22314c', (pi / 2 - .16, 0, 0))
    _meja('#b98a5c', '#80573a'); layar('#2f6d78', 40, 9, 20, 3, -.2, mat('dinding busa', '#35747f', .95)); langit([(-1, '#6d5a48'), (0, '#cfe0e4'), (1, '#ffffff')], .55); lampu((-7, -8, 10), 1150, 3.5, '#fff0d8', (1, 0, 2.5)); lampu((9, -4, 7), 420, 4, '#d5e6ff', (3, 0, 3)); kamera((.55, -16.2, 5.2), (.55, 0, 3.25), 36); return dict(terang=.05)

# ---------- pelajaran 10: enzim dan katalis industri ----------
def _daun_pepaya(p, R=2.6, rot=(0, 0, 0), w='#6cae52'):
    """Daun pepaya: tujuh cuping bergerigi yang menjari, tulang daun pucat, dan tangkai panjang."""
    P, T = [], []
    for k, L in zip((-138, -92, -46, 0, 46, 92, 138), (.6, .82, .95, 1, .95, .82, .6)):
        for d, r in ((-23, .3), (-21, .52 * L), (-15, .5 * L), (-15.5, .76 * L), (-8, .73 * L), (0, L), (8, .73 * L), (15.5, .76 * L), (15, .5 * L), (21, .52 * L)): q = rad(90 + k + d); P.append((R * r * cos(q), R * r * sin(q)))
        T.append((R * L * .96 * cos(rad(90 + k)), R * L * .96 * sin(rad(90 + k))))
    m, t = mat('daun pepaya' + w, w, .5, lapis=.3, benjol=.4, frek=3, jarak=.05, ragam=.5, gelap='#4c8c3d', frek2=1.2), mat('tulang daun pepaya', '#c9dba0', .55)
    with Kumpul() as g:
        lempeng(P, .05, m, tumpul=.015); [pipa([(0, 0, .045), (x * .5, y * .5, .05), (x, y, .035)], .032, t, ujung=lambda q: 1.2 - q) for x, y in T]; pipa([(0, 0, .04), (.1, -1.2, .1), (.35, -2.8, .12)], .085, t)
    return induk(g.isi, p, rot)
def k11l_pepaya():
    """Daging mentah di atas daun pepaya, dengan pepaya muda utuh dan pepaya matang yang dibelah di belakangnya."""
    a = random.Random(6); random.seed(6); _dapur('#d9d2c4', '#efe9dc'); kubus((8.4, 5.4, .34), (-1.2, -1.2, .17), kayu('talenan', '#d8a868', '#ab7840', .8, 'X', .55, .1), .14)
    for p, R, q, w in (((-3.0, -1.1, .38), 3.0, 1.25, '#6cae52'), ((.9, -1.2, .4), 3.0, -1.2, '#76b85b'), ((-1.1, -.9, .44), 2.9, 3.0, '#62a34a')): _daun_pepaya(p, R, (0, 0, q), w)
    d = loreng('daging mentah', '#a8323a', '#eebfb2', .8, .13, .36, 'Y', 16); d.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .5; l = mat('lemak daging', '#f6e6d8', .45, lapis=.4, benjol=.3, frek=6)
    for x, y, z, r, k, q in ((-1.25, -.75, .95, 1.7, (1.25, .82, .36), .15), (-.75, -1.0, 1.75, 1.45, (1.2, .8, .34), -.25)): bola(r, (x, y, z), d, k, 64, (0, .06, q), .16, 1.1); bola(r, (x - .03, y + .1, z - .04), l, (k[0] * 1.03, k[1] * 1.04, k[2] * .8), 64, (0, .06, q), .16, 1.1)
    h = mat('kulit pepaya muda', '#5c9a3c', .4, lapis=.5, benjol=.2, frek=3, ragam=.5, gelap='#3f7a2c', frek2=.8); m = mat('kulit pepaya matang', '#e9a13a', .4, lapis=.5, ragam=.6, gelap='#a8a23c', frek2=.7); f = mat('daging pepaya', '#f2763a', .4, sss=.25, lapis=.5, benjol=.15, frek=9); b = mat('biji pepaya', '#22201d', .25, lapis=.8)
    profil_p = [(0, -2.0), (.45, -1.92), (.85, -1.55), (1.12, -.9), (1.2, -.1), (1.08, .7), (.8, 1.4), (.45, 1.85), (0, 2.0)]; bubut(profil_p, h, (5.4, 1.9, 1.2), rot=(0, pi / 2 - .1, .35)); silinder(.16, .3, (7.4, 2.6, 1.05), mat('gagang pepaya', '#7d6a3f', .8), .03, (0, pi / 2, .35))
    with Kumpul() as g:
        bubut(profil_p, m, (0, 0, 0), a0=0, a1=pi, tutup=False); lempeng([(r * .985, z) for r, z in profil_p] + [(-r * .985, z) for r, z in reversed(profil_p[1:-1])], .06, f, (0, -.0, 0), (pi / 2, 0, 0), tumpul=.02); rongga = bubut([(0, -1.25), (.3, -1.1), (.52, -.5), (.55, .1), (.42, .7), (0, 1.15)], mat('rongga pepaya', '#c9481f', .5, sss=.2), (0, -.02, 0)); rongga.scale = (1, .22, 1)
        for _ in range(95): z = a.uniform(-1.1, 1.0); r = .5 * (1 - (z / 1.25) ** 2) ** .5; bola(a.uniform(.075, .1), (a.uniform(-r, r) * .9, a.uniform(-.2, -.1), z), b, seg=12)
    induk(g.isi, (5.0, -1.2, 1.15), (-.95, .0, 0))
    kamera((0, -12.6, 7.6), (.95, -.15, .95), 39); return dict(terang=.03)

# ---------- pelajaran 11: persamaan laju ----------
def _erlen_kaca(x, y, s=1):
    """Labu Erlenmeyer kosong, tingginya 3,8 s."""
    g = kaca_jernih('kaca erlen', '#93bccd', .9, .04, 2.0); tepi = mat('tepi erlen', '#d8e8ef', .1, lapis=1, alfa=.6)
    bubut([(r * s, z * s) for r, z in ((0, .03), (1.5, .03), (1.64, .14), (1.62, .34), (.62, 2.62), (.52, 2.95), (.52, 3.7), (.62, 3.8), (.5, 3.8), (.46, 3.7), (.46, 2.95), (.56, 2.6), (1.55, .34), (1.5, .12), (0, .1))], g, (x, y, 0), sudut=50)
    [pipa([(x + r * s * cos(2 * pi * i / 28), y + r * s * sin(2 * pi * i / 28), z * s) for i in range(28)], w, tepi, siklik=True) for r, z, w in ((.57, 3.8, .05), (1.58, .1, .05))]
def k11l_gas():
    """Dua labu gas NO. Yang bersumbat tetap bening, yang dibuka berubah cokelat karena bertemu oksigen di udara."""
    a = random.Random(5); random.seed(5); _erlen_kaca(-3.5, 0, 1.12); _erlen_kaca(3.3, 0, 1.12); karet = mat('sumbat', '#7b3f34', .7); bubut([(0, 0), (.44, 0), (.58, .62), (0, .62)], karet, (-3.5, 0, 3.98)); bubut([(0, 0), (.44, 0), (.58, .62), (0, .62)], karet, (6.1, -1.7, .5), rot=(pi / 2, 0, .7))
    c = asap_bahan('gas cokelat', '#a24a14', .62, 1.2); c2 = asap_bahan('gas cokelat pekat', '#8a3a0e', .8, 1.1)
    isi = cairan('isi gas cokelat', '#a8521c', .5, .9); o = bubut([(r * 1.12, z * 1.12) for r, z in ((0, .16), (1.42, .16), (1.5, .36), (.52, 2.6), (.43, 2.95), (.43, 3.66), (0, 3.66))], isi, (3.3, 0, 0), sudut=50); o.visible_shadow = False
    for i in range(34):
        z = a.uniform(.45, 2.7); R = 1.12 * (1.5 - (z - .3) * .43); q, d = a.uniform(0, 6.3), a.random() ** .5; r = a.uniform(.34, .62) * (1 - z * .12); d *= max(0, R - r * .9); o = bola(r, (3.3 + d * cos(q), d * sin(q), z), c2 if i % 3 == 0 else c, goyang=.3, frek=1.7, seg=28); o.visible_shadow = False
    [setattr(o, 'visible_shadow', False) for o in kepulan(3.3, 0, 2.7, 1.5, .3, '#a24a14', 7, (.05, 0), .6, 3) + kepulan(3.35, -.1, 4.1, 2.3, .42, '#a85a22', 10, (.5, 0), .42, 6)]
    for x, t, w in ((-3.5, 'NO', 1.5), (3.3, 'NO + udara', 3.3)): kubus((w, .06, .72), (x, -2.35, .4), mat('label gas', '#fbf7ea', .85, pijar=.1), .02, (-.16, 0, 0)); tulis(t, .46, (x, -2.4, .41), '#22314c', (pi / 2 - .16, 0, 0))
    _meja('#c9a27a', '#94683f'); layar('#d8e3e4', 40, 9, 20, 3, -.2, mat('dinding gas', '#d3e0e2', .95)); langit([(-1, '#c9b8a5'), (0, '#f4f1ec'), (1, '#ffffff')], .7); lampu((-7, -8, 10), 1100, 3.5, '#fff0d8', (0, 0, 2)); lampu((8, -5, 7), 380, 4, '#d5e6ff', (0, 0, 2)); kamera((.2, -15.4, 4.9), (.2, 0, 2.75), 36); return dict(terang=.03)
def _lab_tua(dinding='#5d5140', meja=('#7c4d2c', '#4f2f1b'), kuat=.35):
    """Ruang kerja abad ke-19: meja kayu tua, dinding redup, cahaya jendela dari kiri."""
    kubus((30, 9, .5), (0, 1.5, -.25), kayu('meja tua', *meja, 1.2, 'X', .45, .3), .08); layar(dinding, 34, 6.5, 20, 3, -.5, mat('dinding tua', dinding, .95, benjol=.15, frek=16, jarak=.01)); langit([(-1, '#3b3128'), (0, '#8d8578'), (1, '#c6d2de')], kuat); lampu((-8, -5, 7), 900, 3.2, '#ffe4bd', (0, 0, 1)); lampu((7, 3, 7), 260, 3, '#bcd3f0', (0, 0, 1))
def _kuningan(): return mat('kuningan', '#c9973a', .26, logam=1)
def _erlen_isi(x, y, s, w, h=.9): _erlen_kaca(x, y, s); R = lambda z: 1.6 - (z - .3) * .44; bubut([(0, .14 * s), (1.48 * s, .14 * s), (1.55 * s, .36 * s), (R(h) * .965 * s, h * s), (0, h * s)], cairan('isi ' + w, w, .86, .04), (x, y, 0), sudut=40)
def k11l_polarimeter():
    """Heidelberg 1850: polarimeter kuningan dengan tabung larutan gula, lampu minyak, dan mangkuk gula batu."""
    k = _kuningan(); d = mat('besi hitam', '#24272d', .5, logam=.5); _lab_tua()
    silinder(1.0, .22, (-.6, .2, 0), d, .06); silinder(.13, 2.3, (-.6, .2, .2), k, .02); antara((-3.0, .2, 2.62), (1.9, .2, 2.62), .3, kaca_jernih('tabung larutan', '#d9c07a', .9, .04, 1.6)); antara((-2.95, .2, 2.62), (1.85, .2, 2.62), .24, cairan('larutan gula', '#f0d98a', .55, .04)); [antara((x, .2, 2.62), (x + .36, .2, 2.62), .42, k) for x in (-3.3, -.8, 1.55)]
    antara((-4.3, .2, 2.62), (-3.3, .2, 2.62), .3, k); antara((-4.6, .2, 2.62), (-4.3, .2, 2.62), .4, d); silinder(.78, .16, (-3.62, .2, 2.62), k, .03, (0, pi / 2, 0)); [antara((-3.44, .2 + .6 * sin(q), 2.62 + .6 * cos(q)), (-3.44, .2 + .74 * sin(q), 2.62 + .74 * cos(q)), .014, d) for q in [2 * pi * i / 24 for i in range(24)]]; antara((1.9, .2, 2.62), (2.3, .2, 2.62), .3, k)
    bubut([(0, 0), (.72, 0), (.68, .14), (.18, .34), (.15, 1.0), (.62, 1.2), (.66, 1.72), (.26, 1.88), (0, 1.88)], k, (4.2, .3, 0)); bubut([(.4, 1.88), (.56, 2.4), (.34, 3.1), (.26, 3.7)], kaca_jernih('kaca semprong', '#ffe2b0', .5, .03, 2.2), (4.2, .3, 0)); _api(4.2, .3, 1.95, .75, .18, 3); titik((4.0, -.1, 2.7), 210, '#ffb45c', .2); titik((2.2, .2, 2.62), 60, '#ffc46a', .12)
    a = random.Random(3); bubut([(0, .05), (.6, .05), (1.0, .45), (1.06, .45), (.68, 0), (0, 0)], mat('mangkuk gula', '#e9edf0', .2, lapis=.8), (1.5, -1.6, 0)); [kubus((.26, .26, .26), (1.5 + r * cos(q), -1.6 + r * sin(q), z), mat('gula batu', '#fdfcf6', .6, sss=.3), .03, (a.uniform(-.4, .4), a.uniform(-.4, .4), a.uniform(0, 3))) for r, q, z in [(a.uniform(0, .6), a.uniform(0, 6.3), a.uniform(.25, .68)) for _ in range(26)]]; _erlen_isi(-2.0, -1.5, .44, '#f0d98a', 1.1)
    kamera((.1, -9.6, 4.3), (.05, 0, 1.85), 33); return dict(terang=.12)
def k11l_ostwald():
    """Riga 1884: rak buku tua berdebu, satu jilid tipis ditarik keluar dan terkena cahaya lampu."""
    a = random.Random(11); k = kayu('rak tua', '#6d452a', '#45291a', 1.1, 'X', .5, .25); W = ['#5a2f28', '#2f4437', '#3a3f5c', '#6b4a2a', '#4b2b3c', '#51503a', '#2d3a45', '#7a5a34']; e = mat('emas punggung', '#c9a04a', .35, logam=1); kt = mat('kertas tua', '#e3d3aa', .9)
    for z in (0, 3.05): kubus((13, 2.4, .26), (0, .6, z - .13), k, .03)
    kubus((13, .2, 8), (0, 1.75, 2.6), k, .02)
    for j, z in enumerate((0, 3.05)):
        x = -6.1
        while x < 6.0:
            t = a.uniform(.34, .7); h = a.uniform(2.05, 2.65); 
            if j == 0 and -.2 < x < .5: x += .75; continue
            w = a.choice(W); kubus((t - .03, 1.55, h), (x + t / 2, .55, z + h / 2), mat('jilid ' + w, w, .6, benjol=.2, frek=14, jarak=.01, ragam=.3, gelap=campur(w, '#000000', .4)), .04); [kubus((t - .02, .02, .05), (x + t / 2, -.235, z + h * q), e, .005) for q in (.2, .78, .86)]; x += t
    with Kumpul() as g: kubus((.42, 1.9, 2.5), (0, 0, 1.25), mat('jilid wilhelmy', '#a83a2a', .5, benjol=.15, frek=12, jarak=.01), .05); kubus((.32, 1.82, 2.4), (0, .06, 1.25), kt, .01); [kubus((.44, .02, .06), (0, -.96, z), e, .005) for z in (.45, 1.95, 2.15)]
    induk(g.isi, (.18, -.75, .02), (.12, 0, 0)); deb = mat('debu cahaya', '#ffe3ad', 1, pijar=1.6); [bola(a.uniform(.008, .02), (a.uniform(-1.6, 2.2), a.uniform(-2.4, -.8), a.uniform(.3, 4.2)), deb, seg=6) for _ in range(90)]
    lk = _kuningan(); bubut([(0, 0), (.62, 0), (.6, .1), (.16, .26), (.13, .8), (.5, .96), (.54, 1.4), (.22, 1.52), (0, 1.52)], lk, (3.0, -1.75, -.26)); bubut([(.32, 1.5), (.45, 1.95), (.28, 2.5), (.2, 2.95)], kaca_jernih('kaca semprong', '#ffe2b0', .5, .03, 2.2), (3.0, -1.75, -.26)); _api(3.0, -1.75, 1.3, .6, .15, 2); kubus((13, 3, .3), (0, -2.0, -.41), kayu('meja rak', '#7c4d2c', '#4f2f1b', 1.2, 'X', .45, .3), .05); titik((2.6, -2.3, 2.1), 330, '#ffb45c', .25)
    langit([(-1, '#2a231d'), (0, '#5d564c'), (1, '#8c99a8')], .3); lampu((-4, -7, 7), 420, 2.5, '#ffe4bd', (.2, -.8, 1.4)); kamera((.6, -9.4, 2.9), (.35, 0, 2.05), 33); return dict(terang=.18)
def k11l_arrhenius():
    """Swedia 1889: labu yang dipanaskan di atas lampu spiritus, termometer, dan jalur bukit kayu dengan bola yang belum sampai puncak."""
    _lab_tua('#6a7a86', ('#8a5a34', '#5b3820'), .4); k = _kuningan(); d = mat('besi hitam', '#24272d', .5, logam=.5); kr = kayu('jalur bukit', '#c9935a', '#99653a', 1.3, 'X', .45, .3); f = lambda x: .35 + 1.75 * (0 if x < -1.5 or x > 1.9 else (1 - cos(2 * pi * (x + 1.5) / 3.4)) / 2) + (.0 if x < .2 else -.22 * min(1, (x - .2) / 1.7))
    P = [(-3.0 + 6.2 * i / 60) for i in range(61)]; profil([(x + 2.0, f(x)) for x in P] + [(3.2 + 2.0, 0), (-3.0 + 2.0, 0)], .9, kr, -.6, .03); b = -.75; bola(.27, (b + 2.0, -.6, f(b) + .29), mat('bola merah', '#cf3a2c', .2, lapis=.9)); [antara((b + 2.0 - .5 - .22 * i, -.6, f(b - .5 - .22 * i) + .3), (b + 2.0 - .36 - .22 * i, -.6, f(b - .36 - .22 * i) + .3), .025, mat('jejak bola', '#f2efe6', .6)) for i in range(4)]
    _erlen_isi(-3.6, .2, .62, '#4f9fc4', 1.2); [o.__setattr__('location', o.location + Vector((0, 0, 2.05))) for o in list(kol.objects)[-4:]]; kubus((2.3, 1.9, .06), (-3.6, .2, 2.02), d, .02); [antara((-3.6 + sx * .95, .2 + sy * .75, 0), (-3.6 + sx * .95, .2 + sy * .75, 2.0), .05, d) for sx in (-1, 1) for sy in (-1, 1)]
    bubut([(0, 0), (.6, 0), (.66, .12), (.6, .62), (.24, .82), (.2, .98), (0, .98)], cairan('spiritus', '#7fa8d8', .7, .05), (-3.6, .2, 0)); _api(-3.6, .2, 1.0, .75, .16, 5); titik((-3.6, -.4, 1.5), 170, '#ffae55', .2); antara((-3.45, .15, 2.4), (-3.1, .1, 5.1), .07, kaca_jernih('batang termometer', '#dfeaf0', .8)); antara((-3.45, .15, 2.4), (-3.2, .12, 4.3), .035, mat('raksa merah', '#d8392b', .4, pijar=.4))
    kamera((.3, -10.0, 3.9), (.3, 0, 1.95), 33); return dict(terang=.12)
def k11l_lewis():
    """1917: dua model molekul dari bola kayu digantung dengan benang dan diayunkan sampai bertumbukan."""
    _lab_tua('#4c5a4d', ('#83552f', '#55341c'), .35); u, h = mat('atom ungu', '#6d4bb8', .3, lapis=.8), mat('atom putih', '#f1f1ec', .3, lapis=.8); k = _kuningan(); b = mat('benang', '#e8dfc8', .8); antara((-4.4, .4, 0), (-4.4, .4, 5.6), .1, k); antara((4.4, .4, 0), (4.4, .4, 5.6), .1, k); antara((-4.4, .4, 5.55), (4.4, .4, 5.55), .09, k); [silinder(.8, .16, (x, .4, 0), k, .04) for x in (-4.4, 4.4)]
    for s_, x in ((-1, -.78), (1, .78)):
        c = Vector((x, .4, 2.35)); bola(.72, c + Vector((0, 0, .1)), u, seg=48); bola(.42, c + Vector((s_ * .12, 0, 1.0)), h, seg=40); q = Vector((s_ * 1.9, .4, 5.5)); antara(c + Vector((s_ * .12, 0, 1.38)), q, .022, b)
    p = pijar('kilat tumbuk', '#ffd76a', 6); a = random.Random(2)
    for i in range(16): q = 2 * pi * i / 16; r = .5 if i % 2 else .85; antara((.16 * cos(q), .0, 2.45 + .16 * sin(q)), (r * cos(q), -.1, 2.45 + r * sin(q)), .028, p, .004)
    titik((0, -.7, 2.5), 150, '#ffcc66', .15); [kubus((2.6, 1.8, .04), (x, -1.7, z), mat('kertas lewis', '#efe6cf', .9), .005, (0, 0, q)) for x, z, q in ((-1.9, .03, .2), (-1.5, .08, -.1))]; [pipa([(-2.5 + .06 * i + .02 * sin(i * 2.1), -1.25 - .22 * j, .115) for i in range(30)], .012, mat('tinta lewis', '#2c3350', .8)) for j in range(5)]; antara((1.2, -1.9, .09), (3.0, -1.4, .09), .06, mat('pensil', '#d9a02e', .5))
    kamera((.1, -9.8, 3.6), (0, 0, 2.45), 33); return dict(terang=.14)

# ---------- pelajaran 12: grafik orde ----------
def k11l_tol():
    """Gerbang tol dengan tiga gardu. Antreannya panjang, tetapi mobil yang lolos tetap satu per satu di tiap gardu."""
    _padang('#97c072', '#79aa58'); kubus((22, 190, .1), (0, 60, 0), mat('aspal tol', '#666c78', .9, benjol=.2, frek=20, ragam=.15, gelap='#575d69', frek2=.8), 0); p, b = mat('marka tol', '#f7f4ea', .7), mat('beton', '#dcd8cf', .85, benjol=.1, frek=10); LAJUR = (-6.6, 0, 6.6); [kubus((.16, 190, .02), (x, 60, .06), p, 0) for x in (-10.6, 10.6)]
    [kubus((.16, 2.2, .02), (x, y, .06), p, 0) for x in (-3.3, 3.3) for y in list(range(-24, 10, 5)) + list(range(38, 130, 6))]; k, a, m, g = mat('dinding gardu', '#f2ede0', .5, lapis=.3), mat('kaca gardu', '#27425c', .06, lapis=1), mat('palang merah', '#d9342f', .4), mat('tiang tol', '#c3c9d4', .35, logam=.7)
    for x in (-10.4, -3.3, 3.3, 10.4): kubus((1.5, 15, .5), (x, 23, .25), b, .18); [kubus((.36, .1, .5), (x + .37 * i, 15.46, .28), m if i % 2 else p, .01) for i in range(-1, 2)]; antara((x, 20.2, 0), (x, 20.2, 6.4), .16, g); antara((x, 27.6, 0), (x, 27.6, 6.4), .16, g)
    for i, x in enumerate((-3.3, 3.3, 10.4)):
        kubus((1.3, 3.0, 2.9), (x, 23.6, 1.95), k, .1); kubus((1.34, 2.5, 1.0), (x, 23.6, 2.55), a, .03); kubus((1.1, .06, .9), (x, 22.09, 2.55), a, .02); xl = LAJUR[i]; buka = i == 1
        antara((x - .95, 21.0, .5), (x - .95, 21.0, 1.35), .11, m); q = (0, .12) if not buka else (.0, 3.9); n = 7; [antara((x - .95 - (4.3 * j / n if not buka else .25 * j / n), 21.0, 1.3 + (0 if not buka else 4.2 * j / n)), (x - .95 - (4.3 * (j + 1) / n if not buka else .25 * (j + 1) / n), 21.0, 1.3 + (0 if not buka else 4.2 * (j + 1) / n)), .07, m if j % 2 else p) for j in range(n)]
        kubus((1.7, .16, .8), (xl, 19.35, 5.62), mat('papan lampu', '#1d2430', .5), .06); kubus((.9, .06, .42), (xl, 19.25, 5.62), pijar('lampu hijau tol', '#4be38a', 1.6), .1)
    kubus((24.5, 9.4, .8), (0, 23.9, 6.9), mat('atap tol', '#2a6fb5', .4, lapis=.5), .12); kubus((24.7, 9.6, .16), (0, 23.9, 6.44), p, .03); kubus((9.4, .3, 1.7), (0, 19.0, 8.0), mat('papan tol', '#1f7a4d', .5, lapis=.3), .1); tulis('GERBANG TOL', 1.0, (0, 18.82, 7.98), '#ffffff')
    r = random.Random(12)
    for j, x in enumerate(LAJUR):
        y = 17.4 - .5 * j
        while y > -26:
            if r.random() < .12 and y < 8: _truk((x, y - .9, .05), r.choice(('#f0b429', '#37a06b')), 0, 1.0); y -= 7.2
            else: _mobil((x + r.uniform(-.2, .2), y, .05), r.choice(CAT), 0, 1.2); y -= 4.9 + r.uniform(0, .5)
    [_mobil((x, y, .05), w, 0, 1.2) for x, y, w in ((0, 34, '#f4f1ea'), (-6.4, 47, '#2f62d9'), (6.5, 56, '#d9372e'), (.2, 74, '#e8b13a'))]
    [pohon(s_ * (15.5 + (y * 7) % 5), y, 0, 1.9 + .1 * (y % 5)) for y in range(4, 110, 8) for s_ in (-1, 1)]; [cemara(x, 118 + x % 7, 0, 13) for x in range(-90, 92, 7)]
    langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .7); matahari((.6, .55, -.8), 3.1, '#ffe9c4', 2); kamera((.3, -17.5, 13.4), (0, 14.5, 2.2), 36); return dict(terang=.08)

# ---------- pelajaran 13: menentukan orde dari data ----------
def _tabung_reaksi(x, y, z, w, h=2.7, alfa=.82):
    """Tabung reaksi setinggi 4,2 yang terisi cairan sampai h."""
    R = .46; Q = [pi / 2 * i / 10 for i in range(11)]; g = kaca_jernih('kaca tabung reaksi', '#9fc6d4', .9, .04, 2.0)
    bubut([(R * sin(q), R - R * cos(q)) for q in Q] + [(R, 4.1), (R + .1, 4.17), (R + .08, 4.26), (R - .04, 4.2), (R - .05, R)], g, (x, y, z), sudut=50); r = R - .07
    bubut([(r * sin(q), R - r * cos(q)) for q in Q] + [(r, h), (0, h)], cairan('isi tabung ' + w, w, alfa, .04), (x, y, z), sudut=40); pipa([(x + (R + .06) * cos(2 * pi * i / 24), y + (R + .06) * sin(2 * pi * i / 24), z + 4.22) for i in range(24)], .045, mat('tepi tabung', '#dcebf1', .1, lapis=1, alfa=.7), siklik=True)
def _stopwatch(pos, rot, s=1, q=2.2):
    """Jam sukat bundar, mukanya menghadap sumbu z; q arah jarumnya."""
    d, k = mat('jarum jam', '#1d2430', .4), _baja('#cfd5de', .2)
    with Kumpul() as g:
        silinder(1.12, .4, (0, 0, 0), k, .1); silinder(.96, .03, (0, 0, .395), mat('muka jam', '#fbfaf4', .5), .01); silinder(.2, .34, (0, 1.12, .2), k, .04, (-pi / 2, 0, 0)); silinder(.13, .26, (.72, .98, .2), k, .03, (-pi / 2, 0, -.62))
        for i in range(12): a = 2 * pi * i / 12; L = .2 if i % 3 == 0 else .1; antara(((.86 - L) * sin(a), (.86 - L) * cos(a), .44), (.86 * sin(a), .86 * cos(a), .44), .022 if i % 3 else .034, d)
        antara((-.16 * sin(q), -.16 * cos(q), .47), (.7 * sin(q), .7 * cos(q), .47), .03, mat('jarum merah', '#d8392b', .4)); silinder(.07, .06, (0, 0, .44), d, .01)
    return induk(g.isi, pos, rot, s)
def k11l_iodin():
    """Empat tabung iodin dan aseton. Warna cokelatnya makin pudar, dan waktunya dicatat dengan jam sukat."""
    k = kayu('rak tabung', '#d9a86a', '#b07c42', 1.2, 'X', .5, .2); kubus((6.9, 1.9, .3), (-1.3, 0, .15), k, .06); [kubus((.3, 1.7, 3.3), (-1.3 + s_ * 3.3, 0, 1.8), k, .05) for s_ in (-1, 1)]; [kubus((6.6, .2, .3), (-1.3, y, z), k, .05) for y in (-.72, .72) for z in (1.25, 3.05)]
    for i, w in enumerate(('#7d2d0a', '#b8621a', '#e0a83c', '#f2e2b4')): _tabung_reaksi(-3.85 + 1.7 * i, 0, .3, w, 2.75, (.94, .88, .74, .5)[i])
    _stopwatch((4.25, -.35, 1.12), (pi / 2 - .28, 0, -.16), 1.05); kubus((1.5, .5, .16), (4.25, -.2, .08), k, .04)
    with Kumpul() as g:
        a = random.Random(6); kubus((3.5, 2.5, .1), (0, 0, .05), mat('buku lab', '#2f62d9', .5, lapis=.3), .04); kubus((3.36, 2.36, .06), (0, 0, .12), mat('kertas lab', '#fbf8ee', .9), .01); t, b = mat('tinta lab', '#2f3a5c', .8), mat('garis tabel', '#8c97b5', .8)
        [kubus((3.0, .022, .01), (0, .9 - .36 * i, .155), b, 0) for i in range(6)]; [kubus((.022, 1.8, .01), (x, 0, .155), b, 0) for x in (-1.5, -1.0, .15, 1.5)]
        for i in range(5):
            for x, L in ((-1.36, .2), (-.86, .8), (.32, .95)): pipa([(x + L * j / 14, .7 - .36 * i + .035 * sin(j * 1.9 + a.uniform(0, 6)), .16) for j in range(15)], .016, t)
    induk(g.isi, (1.4, -2.35, 0), (.1, 0, .14)); antara((3.0, -2.9, .12), (4.5, -2.1, .12), .075, mat('pensil lab', '#e0a02e', .5)); antara((4.5, -2.1, .12), (4.72, -1.98, .12), .075, mat('penghapus', '#e07a7a', .7))
    bubut([(0, 0), (.62, 0), (.7, .1), (.7, 1.5), (.3, 1.95), (.28, 2.2), (0, 2.2)], cairan('botol aseton', '#cfe6ee', .5, .04), (-5.9, .5, 0), sudut=40); silinder(.34, .5, (-5.9, .5, 2.15), mat('tutup botol', '#2b303a', .5), .05); bubut([(.712, .4), (.712, 1.25)], mat('etiket', '#fbf7ea', .85), (-5.9, .5, 0), tutup=False); tulis('aseton', .3, (-5.78, -.225, .84), '#22314c')
    _meja('#8fa3a8', '#76898f'); layar('#dfe8ea', 40, 9, 20, 3, -.2, mat('dinding lab', '#d9e4e7', .95)); langit([(-1, '#b9c3c5'), (0, '#eef2f3'), (1, '#ffffff')], .7); lampu((-7, -8, 10), 1050, 3.5, '#fff0d8', (0, 0, 2)); lampu((8, -5, 7), 380, 4, '#d5e6ff', (0, 0, 2)); kamera((-.4, -14.2, 5.6), (-.4, -.2, 1.75), 36); return dict(terang=.03)

# ---------- pelajaran 14: tetapan laju ----------
def k11l_peroksida():
    """Botol cokelat hidrogen peroksida di rak kotak obat, dengan kalender meja, stoples kapas, dan plester."""
    c = mat('kaca cokelat', '#8f4a16', .06, lapis=1, alfa=.6); x = -1.5
    bubut([(0, .02), (1.18, .02), (1.3, .14), (1.3, 3.0), (1.16, 3.42), (.62, 3.86), (.5, 4.05), (.5, 4.42), (.44, 4.42), (.44, 4.05), (.56, 3.8), (1.08, 3.36), (1.22, 2.98), (1.22, .16), (0, .12)], c, (x, 0, 0), sudut=50); bubut([(0, .14), (1.2, .14), (1.2, 2.7), (0, 2.7)], cairan('isi peroksida', '#a65a20', .55, .03), (x, 0, 0), sudut=40)
    t = mat('tutup putih', '#f4f2ec', .4, lapis=.4); silinder(.64, .72, (x, 0, 4.18), t, .07); [antara((x + .645 * cos(q), .645 * sin(q), 4.26), (x + .645 * cos(q), .645 * sin(q), 4.82), .022, mat('alur tutup', '#d9d6cc', .5)) for q in [2 * pi * i / 40 for i in range(40)]]
    bubut([(1.318, .55), (1.318, 2.45)], mat('etiket peroksida', '#fbf8ee', .85), (x, 0, 0), a0=pi * 1.08, a1=pi * 1.92, seg=48, tutup=False); bubut([(1.322, 2.12), (1.322, 2.45)], mat('pita etiket', '#1f7a8c', .7), (x, 0, 0), a0=pi * 1.08, a1=pi * 1.92, seg=48, tutup=False); tulis('H₂O₂', .62, (x, -1.36, 1.62), '#22314c'); tulis('3%', .44, (x, -1.36, .98), '#22314c')
    kr, m, p = mat('kertas kalender', '#fdfbf5', .85), mat('kepala kalender', '#cf3a2c', .5, lapis=.3), mat('dudukan kalender', '#2f3a52', .5)
    with Kumpul() as g:
        kubus((3.5, .08, 2.7), (0, 0, 1.4), kr, .02); kubus((3.5, .1, .62), (0, -.005, 2.45), m, .02); kubus((3.7, .1, .14), (0, .02, .02), p, .02); tulis('SATU TAHUN', .34, (0, -.07, 2.44), '#ffffff')
        for i in range(12): X, Z = -1.28 + .855 * (i % 4), 1.72 - .58 * (i // 4); kubus((.7, .04, .46), (X, -.05, Z), mat('kotak bulan', '#e8edf4', .8), .04); antara((X - .2, -.085, Z - .13), (X + .2, -.085, Z + .13), .032, m); antara((X - .2, -.085, Z + .13), (X + .2, -.085, Z - .13), .032, m)
        [pipa([(X, .06 + .11 * cos(q), 2.78 + .11 * sin(q)) for q in [2 * pi * i / 16 for i in range(16)]], .022, mat('spiral', '#8b93a3', .3, logam=1), siklik=True) for X in [-1.5 + .3 * i for i in range(11)]]
    induk(g.isi, (2.7, .25, .02), (-.2, 0, -.16), 1.12)
    a = random.Random(5); g_ = kaca_jernih('kaca stoples kapas', '#a9ccd8', .85, .04, 2.0); bubut([(0, .02), (1.05, .02), (1.12, .1), (1.12, 2.0), (1.0, 2.2), (.95, 2.2), (1.05, 1.98), (1.05, .12), (0, .1)], g_, (-5.1, .4, 0), sudut=50); [bola(a.uniform(.3, .38), (-5.1 + d * cos(q), .4 + d * sin(q), .42 + .42 * l), mat('kapas', '#ffffff', .95, sss=.4, benjol=.4, frek=9), goyang=.12, frek=3, seg=28) for l in range(4) for q, d in [(a.uniform(0, 6.3), .62), (a.uniform(0, 6.3), .6), (2.1 + a.uniform(0, 2), .55), (4.2 + a.uniform(0, 2), .6)]]; silinder(1.1, .16, (-5.1, .4, 2.2), mat('tutup stoples', '#c9ced8', .25, logam=1), .05); bola(.17, (-5.1, .4, 2.48), mat('kenop', '#c9ced8', .25, logam=1))
    with Kumpul() as h: kubus((1.7, .62, .06), (0, 0, .03), mat('plester', '#e3b083', .75), .28, seg=6); kubus((.6, .5, .05), (0, 0, .07), mat('bantalan', '#f6e6d2', .9), .04)
    induk(h.isi, (.75, -1.7, 0), (0, 0, .35)); kubus((26, 6, .4), (0, 0, -.2), mat('rak putih', '#f3f5f6', .35, lapis=.5), .08)
    for i in range(-7, 8):
        for j in range(5): kubus((1.92, .1, 1.92), (2 * i, 3.1, .9 + 2 * j), mat('ubin ' + str((i * 3 + j) % 3), ('#cfe3e1', '#c6dddb', '#d7e8e6')[(i * 3 + j) % 3], .25, lapis=.6), .04)
    kubus((34, .1, 14), (0, 3.2, 5), mat('nat ubin', '#f4f7f6', .9), 0); langit([(-1, '#c3cccc'), (0, '#eef4f4'), (1, '#ffffff')], .6); lampu((-7, -8, 10), 950, 3.2, '#fff0d8', (0, 0, 2)); lampu((8, -5, 6), 360, 4, '#d5e6ff', (0, 0, 2)); kamera((-.5, -14.6, 4.3), (-.5, 0, 2.15), 36); return dict(terang=.03)

# ---------- pelajaran 15: mekanisme reaksi ----------
def _mikser(x, y):
    """Mikser adonan: badan merah, mangkuk baja berisi adonan."""
    m, k = mat('mikser', '#cf4a36', .3, lapis=.7), _baja('#cfd5df', .22); kubus((3.1, 2.0, .4), (x, y, .2), m, .18); kubus((.9, 1.15, 3.1), (x - 1.0, y + .1, 1.7), m, .32, seg=6); kubus((3.15, 1.35, 1.15), (x + .08, y, 3.5), m, .5, seg=8)
    bubut([(0, 0), (.6, 0), (.98, .35), (1.16, 1.35), (1.25, 1.4), (1.1, 1.38), (.9, .4), (.55, .08), (0, .08)], k, (x + .5, y, .42), sudut=40); bola(1, (x + .5, y, 1.52), mat('adonan mikser', '#f3e2bf', .7, benjol=.12, frek=6), (1.0, 1.0, .42), 40); silinder(.1, 1.5, (x + .5, y, 1.7), k, .03); silinder(.42, .2, (x + .5, y, 2.84), k, .05); silinder(.2, .12, (x + .9, y - .68, 3.5), k, .03, (pi / 2, 0, 0))
def _oven(x, y, l=5.0, t=4.5):
    """Oven berpintu kaca dengan dua rak roti yang sedang dipanggang."""
    b, h, k = mat('badan oven roti', '#e6eaee', .3, lapis=.6), mat('hitam oven roti', '#23262e', .25, lapis=.8), _baja('#c9ced8'); d = y - 1.5
    kubus((l, .2, t), (x, y + 1.4, t / 2), h, .02); [kubus((.26, 3.0, t), (x + s_ * (l / 2 - .13), y, t / 2), b, .06) for s_ in (-1, 1)]; kubus((l, 3.0, .95), (x, y, t - .48), b, .08); kubus((l - .1, 3.0, .36), (x, y, .18), h, .05); kubus((l, .3, .95), (x, d, t - .48), b, .06)
    for i, q in zip((-1.7, 0, 1.7), (.7, 0, -.6)): cakram(x + i, d - .2, t - .48, .29, .2, k, .04); kubus((.06, .05, .24), (x + i, d - .32, t - .4), mat('tanda kenop oven', '#d2452f', .4), .01, (0, q, 0))
    z0, z1 = .42, t - 1.05; zm = (z0 + z1) / 2; [kubus(u, (x + dx, d + .02, z), h, .05) for u, dx, z in (((l - .5, .24, .34), 0, z0 + .1), ((l - .5, .24, .34), 0, z1 - .1), ((.36, .24, z1 - z0), -(l / 2 - .42), zm), ((.36, .24, z1 - z0), l / 2 - .42, zm))]; kubus((l - 1.1, .05, z1 - z0 - .4), (x, d, zm), mat('kaca oven roti', '#ffe2bb', .03, lapis=1, alfa=.08), 0)
    antara((x - l * .36, d - .36, z1 - .05), (x + l * .36, d - .36, z1 - .05), .09, k); [antara((x + s_ * l * .33, d, z1 - .05), (x + s_ * l * .33, d - .36, z1 - .05), .07, k) for s_ in (-1, 1)]
    for z in (.78, 1.98):
        [antara((x - l / 2 + .3, y + w, z), (x + l / 2 - .3, y + w, z), .03, k, seg=10) for w in [-1.0 + .3 * i for i in range(8)]]; [_roti(x + .98 * i, y - .35, z + .04, '#d79a4c', .56) for i in (-1.5, -.5, .5, 1.5)]
    titik((x, y - .2, 1.72), 70, '#ffb765', .2); titik((x, y - .3, 2.95), 90, '#ffb765', .2); [antara((x - l / 2 + .35, y + w, z1 + .0), (x + l / 2 - .35, y + w, z1 + .0), .045, pijar('elemen oven roti', '#ff6a2a', 5), seg=10) for w in (-.5, .2, .9)]
def _bungkus(x, y, rot=0, isi=True):
    """Kantong kertas berdiri dengan roti yang menyembul."""
    with Kumpul() as g:
        k = mat('kantong roti', '#d9b384', .85, benjol=.25, frek=7); kubus((1.25, .78, 1.55), (0, 0, .78), k, .06); [kubus((.1 + .02 * (i % 3), .05, .16), (-.55 + .157 * i, -.37, 1.58), k, .01, (0, .5 if i % 2 else -.5, 0)) for i in range(8)]; kubus((.72, .02, .46), (0, -.4, .8), mat('label roti', '#2f62d9', .6), .03); tulis('roti', .3, (0, -.42, .8), '#ffffff')
        if isi: _roti(0, .02, 1.28, '#c98338', .62)
    return induk(g.isi, (x, y, 0), (0, 0, rot))
def _loyang(x, y, z, m):
    """Loyang berisi sepuluh adonan yang belum dipanggang."""
    l, a = mat('loyang antre', '#4b515e', .35, logam=.7), mat('adonan roti', '#f4e5c6', .75, benjol=.06, frek=7, sss=.05); kubus((5.3, 2.7, .1), (x, y, z + .05), l, .04); [kubus(u, (x + p, y + q, z + .16), l, .03) for u, p, q in (((5.3, .09, .22), 0, 1.35), ((5.3, .09, .22), 0, -1.35), ((.09, 2.7, .22), 2.62, 0), ((.09, 2.7, .22), -2.62, 0))]
    [bola(1, (x - 2.02 + 1.01 * i, y - .62 + 1.24 * j, z + .34), a, (.44, .47, .27), 32, goyang=.03, frek=3) for i in range(5) for j in range(2)]; [antara((x + p, y + q, 0), (x + p, y + q, z + .05), .06, m) for p in (-2.5, 2.5) for q in (-1.2, 1.2) if z > 0]
def k11l_antre():
    """Dapur roti: mikser, adonan yang antre, satu oven, lalu meja bungkus yang hampir kosong. Kartunya menunjukkan kecepatan tiap tahap."""
    _dapur('#e3d3bd', '#f6ecdb'); _mikser(-7.15, .9); k = _baja('#c9ced8'); _loyang(-2.75, -.7, 0, k); _loyang(-2.75, 2.3, 1.5, k); _oven(2.65, .9); _bungkus(7.2, .6, .1); kr = mat('kertas roti', '#d9b384', .85); [kubus((1.35, 1.9, .05), (8.75 + .03 * (i % 3), .9, .03 + .055 * i), kr, .01, (0, 0, .05 * (i % 3 - 1))) for i in range(9)]; _roti(5.95, -.5, 0, '#c98338', .62)
    for x, b in ((-5.55, '30/jam'), (2.0, '20/jam'), (5.65, '40/jam')): kubus((2.9, .1, 1.3), (x, -3.75, .68), mat('papan roti', '#fbf7ea', .8, pijar=.08), .05, (-.2, 0, 0)); tulis(b, .98, (x, -3.84, .68), '#a4480f', (pi / 2 - .2, 0, 0))
    kamera((.1, -19.4, 6.9), (.1, 0, 2.05), 36.5); return dict(terang=.03)
