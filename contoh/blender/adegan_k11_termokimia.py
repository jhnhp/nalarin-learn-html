"""Kimia Kelas 11 bab 5, Termokimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_f11_kalor import tulis, _baja, _bejana, _dinding_ubin, _termo_digital
from adegan_gerak import cakram, cincin, kapsul, profil, orang, DIAM
from adegan_hijau import _cahaya_gambar, cincin_datar
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _dalam, _siang

def _kaca_alat(): return mat('kaca alat', '#a9cddd', .1, lapis=1, alfa=.6)
def _gambar_alat(sisi, miring=0, pusat=(0, 0, 0), kuat=2.4): _cahaya_gambar(kuat); kamera_datar(sisi, miring, pusat); return dict(tembus=True)   # sisi: sisi terpanjang gambarnya
def _penampang(P, tebal, m, x=0): return lempeng(P, tebal, m, (x, 0, 0), (pi / 2, 0, 0), tumpul=.05)   # P berisi titik (x, z)
def _cermin(P): return [(-a, b) for a, b in P]
def _kulit(luar, dalam, tebal, m, x=0):
    """Penampang wadah berongga. Setengah kanan dinding luar dan dalamnya ditulis dari bawah ke atas."""
    return _penampang(_cermin(luar[::-1]) + luar + dalam[::-1] + _cermin(dalam), tebal, m, x)
def _meja(nama='meja termokimia', a='#cfa26c', b='#a27343', z=-.2): return kubus((40, 30, .4), (0, 4, z), kayu(nama, a, b, .5, 'X', .42, .3), .05)

# ---------- pelajaran 1: sistem dan lingkungan ----------
def _helai(isi, m, benih=1):
    """Banyak daun pita dalam satu jala. isi: (pangkal, arah, panjang, lebar, naik, lengkung)."""
    a = random.Random(benih); v, f = [], []; n = 9
    for (x, y, z), q, L, w, naik, turun in isi:
        c, s = cos(q), sin(q); putar = a.uniform(-.5, .5); k = len(v)
        for i in range(n + 1):
            t = i / n; r = L * (t - .18 * t * t) * cos(naik); h = L * (t * sin(naik) - turun * t * t); g = w * (sin(pi * min(1, .12 + .88 * t)) ** .7) * (1 - .15 * t)
            p = Vector((x + r * c, y + r * s, z + h)); d = Vector((-s, c, putar)).normalized() * g
            v += [tuple(p - d), tuple(p - Vector((0, 0, .16 * g))), tuple(p + d)]
        for i in range(n): b = k + 3 * i; f += [(b, b + 1, b + 4, b + 3), (b + 1, b + 2, b + 5, b + 4)]
    return jala('helai', v, f, m, sudut=0)
def k11t_kebun():
    """Kebun di dalam botol kaca besar bersumbat gabus, di meja dekat jendela yang terang; alat siramnya kering di sampingnya."""
    x, R = -1.2, 2.75; a = random.Random(4)
    P = [(0, .06), (2.2, .06), (2.48, .16), (2.56, .42), (2.6, 1.2)] + [(R * cos(q), 2.75 + 2.45 * sin(q)) for q in [rad(-18 + 5.8 * i) for i in range(16)]] + [(.98, 5.2), (.72, 5.42), (.68, 6.1), (.8, 6.16), (.8, 6.36), (.62, 6.36)]
    bubut(P, kaca_jernih('kaca kebun', '#a6cfc9', .55, .02, 2.3), (x, 0, 0), seg=128); bubut([(0, 5.75), (.6, 5.75), (.72, 6.86), (.66, 6.95), (0, 6.95)], mat('gabus kebun', '#c89c66', .9, benjol=.5, frek=10, ragam=.6, gelap='#94683a', frek2=5), (x, 0, 0))
    tanah = [(0, .12), (2.05, .12), (2.42, .3), (2.5, 1.0), (2.46, 1.28)]; bubut(tanah + [(1.6, 1.42), (0, 1.55)], mat('tanah kebun', '#4a3324', .95, benjol=.8, frek=14, ragam=.5, gelap='#2c1d14', frek2=4), (x, 0, 0)); [bola(a.uniform(.07, .13), (x + 2.4 * cos(q), 2.4 * sin(q), .28 + .13 * (i % 3)), mat('kerikil kebun' + str(i % 3), ('#b9ab92', '#8f8676', '#d5c9b1')[i % 3], .8), seg=12, goyang=.3) for i, q in enumerate([pi + pi * j / 150 for j in range(150)])]
    kebun = {w: [] for w in ('#5fa04a', '#7dbb58', '#3f7f3f')}; ruang = lambda z: R * math.sqrt(max(.02, 1 - ((z - 2.75) / 2.45) ** 2)) - .3; bg = mat('bunga kebun', '#7a5bd0', .5, sss=.2)
    for i in range(34):
        q, r = i * 2.4, 1.8 * math.sqrt((i + .5) / 34); z1 = a.uniform(3.1, 5.0) - .32 * r; P = [(x + r * u * cos(q + .5 * t), r * u * sin(q + .5 * t), 1.3 + (z1 - 1.3) * t) for t, u in ((0, 1), (.5, 1.08), (1, 1.2 if z1 < 4 else .75))]
        pipa(P, .042, mat('batang kebun', '#6f9148', .6))
        for k in range(10):
            t = .12 + .88 * k / 9; j = Vector(P[0]).lerp(Vector(P[1]), 2 * t) if t < .5 else Vector(P[1]).lerp(Vector(P[2]), 2 * t - 1); arah = q + (k % 2) * pi + a.gauss(0, .7); L = min(a.uniform(.85, 1.5), max(.4, ruang(j.z + .2) - Vector((j.x - x, j.y)).dot(Vector((cos(arah), sin(arah)))) - .1))
            a.choice(list(kebun.values())).append((tuple(j), arah, L, a.uniform(.075, .125), a.uniform(.35, 1.1), a.uniform(.25, .55)))
        if i % 3 == 1: u, v, z = P[2]; [bola(.12, (u + .11 * cos(t), v + .11 * sin(t), z + .06), bg, (1, 1, .45), seg=16) for t in (0, 2.1, 4.2)]; bola(.055, (u, v, z + .12), mat('putik kebun', '#f6d04a', .5), seg=12)
    for b, (w, isi) in enumerate(kebun.items()): _helai(isi, mat('daun kebun' + w, w, .5, sss=.15, lapis=.25), b)
    [bola(a.uniform(.015, .045), (x + (R - .03) * cos(q) * cos(t), (R - .03) * cos(q) * sin(t), 2.75 + 2.42 * sin(q)), mat('embun kebun', '#e8f5f2', .03, lapis=1, alfa=.5), seg=10) for q, t in [(a.uniform(.25, 1.0), a.uniform(pi * 1.05, pi * 1.95)) for _ in range(150)]]
    # alat siram kosong
    s = mat('alat siram', '#d9775a', .35, lapis=.6); g = Kumpul(); g.__enter__(); bubut([(0, 0), (1.12, 0), (1.18, .06), (1.05, 1.75), (.98, 1.8), (.9, 1.78), (0, 1.7)], s, (0, 0, 0)); pipa([(-.95, 0, .35), (-1.9, 0, 1.1), (-2.45, 0, 1.95)], .15, s); bubut([(0, 0), (.14, 0), (.4, .42), (.4, .5), (0, .54)], s, (-2.4, 0, 1.88), rot=(0, -.62, 0)); pipa([(.6, 0, 1.75), (.75, 0, 2.65), (1.5, 0, 2.45), (1.65, 0, 1.35), (1.05, 0, .7)], .1, s); g.__exit__(); induk(g.isi, (4.65, .7, 0), (0, 0, -.18))
    # jendela besar di belakang
    kubus((40, .3, 20), (0, 7.2, 8), mat('dinding kebun', '#dfe7dc', .95), 0); k = mat('kusen kebun', '#fbfaf5', .5, lapis=.2); xj = 3.6; kubus((7.6, .12, 6.4), (xj, 7.0, 5.3), pijar('luar jendela', '#cfeaf5', 1.35), 0); [kubus(u, (xj + dx, 6.85, z), k, .04) for u, dx, z in (((7.8, .3, .3), 0, 2.1), ((7.8, .3, .3), 0, 8.5), ((.3, .28, 6.1), -3.75, 5.3), ((.3, .28, 6.1), 3.75, 5.3), ((.18, .24, 6.2), 0, 5.3), ((7.4, .24, .16), 0, 5.6), ((8.8, .7, .2), 0, 1.9))]
    _meja('meja kebun', '#c99b66', '#956a3c'); langit([(-1, '#c4b59d'), (0, '#f3efe2'), (1, '#e8f1fa')], .5); matahari((-.75, -.55, -.62), 2.6, '#ffe7bf', 3); lampu((8, 4, 9), 700, 4, '#fff4dd', (x, 0, 3)); lampu((-7, -8, 7), 420, 5, '#e3efff', (x, 0, 3)); kamera((.8, -17.4, 5.0), (.85, 0, 3.28), 42); return dict(terang=.05)
def k11t_labu():
    """Labu Erlenmeyer terbelah, 110 x 140. Dalamnya: dasar y 130 dan x 14-96, menyempit sampai y 62 dan x 44-66, lehernya sampai y 8."""
    _kulit([(4.1, -6.4), (4.45, -6.25), (4.52, -5.9), (1.5, .85), (1.5, 5.8), (1.85, 6.2)], [(3.95, -6.0), (4.1, -5.9), (1.1, .8), (1.1, 6.2)], 3.0, _kaca_alat()); return _gambar_alat(14)
def k11t_labu_termos():
    """Termos terbelah, 110 x 140. Ruang isinya x 31-79 dari y 36 sampai 126, lehernya x 43-67 sampai y 8."""
    _kulit([(4.7, -6.75), (5.0, -6.45), (5.0, 2.0), (2.75, 4.9), (2.75, 6.0)], [(4.55, -6.35), (4.65, -6.25), (4.65, 1.9), (2.4, 4.8), (2.4, 6.0)], 3.3, mat('badan termos alat k', '#2f6fb5', .35, lapis=.6)); m = mat('kaca perak k', '#e6ebf2', .2, logam=.85)
    _kulit([(3.75, -6.1), (4.05, -5.85), (4.05, 1.75), (2.05, 4.45), (2.05, 6.25)], [(3.7, -5.8), (3.78, -5.7), (3.78, 1.65), (1.8, 4.35), (1.8, 6.25)], 3.0, m); _kulit([(2.45, -5.95), (2.68, -5.75), (2.68, 2.1), (1.45, 4.2), (1.45, 6.25)], [(2.35, -5.65), (2.4, -5.6), (2.4, 2.0), (1.2, 4.1), (1.2, 6.25)], 3.0, m)
    [kubus((.95, 3.0, .28), (s * 1.62, 0, 6.2), m, .08) for s in (-1, 1)]; return _gambar_alat(14)
def k11t_sumbat():
    """Sumbat karet, 40 x 40; bagian bawahnya selebar 22 dan masuk ke leher wadah mulai y 16."""
    bubut([(0, -1.9), (.95, -1.9), (1.08, -1.75), (1.22, .3), (1.6, .35), (1.72, .5), (1.72, 1.55), (1.55, 1.75), (0, 1.75)], mat('karet sumbat', '#4a4f5c', .65, lapis=.15), seg=64); return _gambar_alat(4, 8)

# ---------- pelajaran 2: reaksi eksotermik dan endotermik ----------
def _orang_proyek(x, y, z, s=.17, arah=0, rompi='#f08a24', helm='#f5c531', sikap=None):
    """Pekerja mainan berhelm setinggi kira-kira 5,6 s; telapak kakinya di z."""
    with Kumpul() as g:
        q = sikap or DIAM; orang(q, baju=rompi, celana='#34435e'); a, b = q['leher']; m = mat('helm' + helm, helm, .3, lapis=.7); bola(.7, (a, 0, b + .98), m, (1, 1, .72)); bola(.78, (a + .12, 0, b + .9), m, (1.12, 1, .1))
    return induk(g.isi, (x, y, z + 2.38 * s), (0, 0, arah), s)
def _pipa_kelok(x, y, z, u, v, n=6, r=.055, dingin='#2f7fd0', panas='#e8702a'):
    """Pipa pendingin berkelok di atas balok beton: airnya masuk dingin (biru) dan keluar hangat (jingga)."""
    P = []
    for i in range(n):
        q = x - u / 2 + u * i / (n - 1); s = 1 if i % 2 else -1; P += [(q, y + s * v / 2, z), (q, y - s * v / 2, z)] if i % 2 == 0 else [(q, y + v / 2 * s * 1, z), (q, y - v / 2, z)]
    P = [(x - u / 2 + u * i / (n - 1), y + (v / 2 if (i + k) % 2 else -v / 2), z) for i in range(n) for k in (0, 1)]
    for i in range(len(P) - 1): m = mat(f'pipa dingin {i}', campur(dingin, panas, i / (len(P) - 2)), .3, lapis=.6); antara(P[i], P[i + 1], r, m); bola(r * 1.12, P[i + 1], m, seg=20)
    return P
def k11t_beton():
    """Bendungan yang sedang dicor di ngarai: tiang-tiang balok beton berbeda tinggi, dan pipa air dingin berkelok di atasnya."""
    a = random.Random(11); L = .62; W = 2.5; b = [mat(f'beton balok {i}', w, .92, benjol=.35, frek=7, ragam=.35, gelap=g, frek2=1.1) for i, (w, g) in enumerate((('#cfcbc0', '#aaa597'), ('#c4c0b5', '#9f9a8d'), ('#d8d4ca', '#b5b0a3')))]; p = kayu('papan cetakan', '#d6a463', '#a4713a', 1, 'X'); baja = _baja('#8f98a6', .35)
    tinggi = {0: (4, 6, 3, 5, 4), 1: (7, 8, 6, 8, 7), 2: (10, 9, 10, 9, 10)}; puncak = {}
    for j, H in tinggi.items():
        for i, n in enumerate(H):
            x, y = (i - 2) * (W + .05), j * (W + .05); puncak[i, j] = n * L
            for k in range(n): kubus((W, W, L - .015), (x, y, L * (k + .5)), a.choice(b), .035)
            if j == 0 or tinggi[j - 1][i] < n:   # ujung pipa yang tertanam di setiap lapis
                for k in range(tinggi[j - 1][i] if j else 0, n - 1): [antara((x + d, y - W / 2 - .13, L * (k + 1)), (x + d, y - W / 2 + .1, L * (k + 1)), .06, mat('ujung pipa' + w, w, .3, lapis=.6)) for d, w in ((-.85, '#2f7fd0'), (.85, '#e8702a'))]
            if (i, j) in ((0, 0), (2, 0), (4, 0), (1, 1), (3, 1), (2, 1), (0, 1)): _pipa_kelok(x, y, n * L + .06, 1.95, 1.75, 6)
    x, y, z = W + .05, 0, puncak[3, 0]   # balok yang sedang dicor: papan cetakan dan beton basah
    [kubus((W + .12, .09, .75), (x, y + s * (W / 2 + .05), z + .3), p, .02) for s in (-1, 1)]; [kubus((.09, W + .1, .75), (x + s * (W / 2 + .05), y, z + .3), p, .02) for s in (-1, 1)]; lembar(lambda u, v: (x - W / 2 + W * u, y - W / 2 + W * v, z + .42 + .16 * noise.noise(Vector((u * 5, v * 5, 1))) + .34 * math.exp(-((u - .5) ** 2 + (v - .5) ** 2) * 14)), 50, 50, mat('beton basah', '#9b978c', .45, benjol=.6, frek=9, lapis=.3))
    m = _baja('#d8a22e', .4); bubut([(.3, 0), (.34, 0), (.85, .9), (.88, 2.0), (.8, 2.0), (.78, .95), (.28, .05)], m, (x, y, z + 2.5)); pipa([(x, y, z + 2.55), (x + .02, y, z + 1.6), (x, y, z + .75)], .2, mat('beton basah', '#9b978c', .45)); [antara((x + .84 * cos(q), y + .84 * sin(q), z + 4.45), (x, y, z + 6.4), .035, baja) for q in (.5, 2.1, 3.7, 5.3)]; cakram(x, y, z + 6.6, .3, .3, mat('kait derek', '#2f3440', .5), .05); antara((x, y, z + 6.7), (x, y, 30), .045, baja)
    for (i, j), d, w, q in (((2, 0), (.7, -.7), '#f08a24', 2.6), ((3, 1), (-.5, -.8), '#2f7fc4', .4), ((0, 0), (-.6, .5), '#f08a24', .3), ((1, 1), (.75, -.6), '#d9493a', 3.0), ((1, 2), (.2, -.7), '#f08a24', -1.2)): _orang_proyek((i - 2) * (W + .05) + d[0], j * (W + .05) + d[1], puncak[i, j] + .02, .2, q, w)
    # ngarai
    t = lapisan('tebing ngarai', [(0, '#7c4a32'), (.22, '#a9694a'), (.4, '#8f5539'), (.6, '#c08561'), (.8, '#a26a4b'), (1, '#c99a78')], -1, 13, .5, .35, .95, .8)
    for s in (-1, 1):
        tepi = lambda y: 7.0 + 1.1 * noise.noise(Vector((y * .22, 3, s * 5))) + .5 * noise.noise(Vector((y * .9, 7, s)))
        lembar(lambda u, v: (s * (tepi(-12 + 60 * u) + 3.0 * v * v - .9 * noise.noise(Vector((u * 30, v * 7, 2 * s))) + .5 * noise.noise(Vector((u * 80, v * 22, 5)))), -12 + 60 * u, -.4 + 15 * v), 320, 110, t); lembar(lambda u, v: (s * (tepi(-12 + 60 * u) + 3.0 + 40 * v), -12 + 60 * u, 14.6 + 1.0 * noise.noise(Vector((u * 12, v * 6, 2)))), 80, 40, t)
    lembar(lambda u, v: (-16 + 32 * u, -16 + 24 * v, .18 * noise.noise(Vector((u * 9, v * 8, 3))) - .1), 140, 110, mat('dasar ngarai', '#b58a66', .95, benjol=.8, frek=6, ragam=.5, gelap='#86603f')); [bola(a.uniform(.12, .42), (a.uniform(-6.5, 6.5), a.uniform(-5.5, -1.9), .05), mat('batu ngarai', '#a9745a', .95, benjol=.6, frek=4), (1.2, 1, .7), 24, goyang=.2) for _ in range(26)]
    langit([(-1, '#b99a78'), (-.05, '#e8e6da'), (.1, '#a9d2f2'), (1, '#4f97dd')], .8); matahari((.22, .8, -.74), 3.6, '#ffe6bd', 2); kamera((-1.5, -17.5, 9.6), (.35, 0, 3.55), 37); return dict(terang=.05)
def k11t_termo():
    """Termometer digital dari depan, 90 x 56: layarnya kosong (x 9-81, y 9-37), kabelnya keluar dari (45, 53)."""
    b = mat('badan termo alat', '#2f6fb5', .4, lapis=.6); kubus((8.8, 1.2, 5.0), (0, 0, .3), b, .5); kubus((7.5, .2, 3.1), (0, -.62, .55), mat('bingkai termo', '#1d2430', .4), .12); kubus((7.1, .2, 2.7), (0, -.7, .55), mat('layar termo alat', '#d3e6c9', .35, lapis=.6), .1); [kubus((.9, .2, .42), (x, -.62, -1.6), mat('tombol termo alat', '#f2f4f8', .5), .1) for x in (-2, 0, 2)]; silinder(.32, 1.0, (0, 0, -2.7), mat('leher termo', '#1d2430', .5), .08); return _gambar_alat(9)
