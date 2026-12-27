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

# ---------- pelajaran 3: energi dalam, kalor, dan kerja ----------
def _nyala_ledak(x, y, z, arah, s=1, benih=1):
    """Semburan api dari mulut meriam ke arah `arah` (radian dari sumbu x di bidang xz): lidah api, inti terang, lalu asap."""
    a = random.Random(benih); di = lambda t, u=0, w=0: (x + t * cos(arah) - u * sin(arah), y + w, z + t * sin(arah) + u * cos(arah))
    luar, tengah, dalam = nyala_bahan('ledak luar', '#ff7a08', 2.6, .2, 1.6), nyala_bahan('ledak tengah', '#ffa90e', 4.0, .34, 1.4), nyala_bahan('ledak dalam', '#ffdc4a', 6.0, .6, 1.2)
    for m, n, jauh, r0, r1_, lebar in ((luar, 26, 3.1, .3, .62, .46), (tengah, 26, 2.6, .26, .5, .34), (dalam, 24, 2.0, .2, .36, .2)):
        for i in range(n):
            t = jauh * (i + .5) / n; r = (r0 + (r1_ - r0) * sin(pi * min(1, t / jauh * .8 + .15))) * a.uniform(.7, 1.15) * s; q = a.uniform(0, 2 * pi); u = lebar * t / jauh * 1.5 * math.sqrt(a.random()) * s
            o = bola(r, di(t * s, u * cos(q), u * sin(q)), m, (1.5, .85, .8), 28, (0, -arah + a.gauss(0, .2), 0), goyang=.22, frek=2.6); o.visible_shadow = False
    for i in range(38): t = a.uniform(1.4, 4.4); u, w = a.gauss(0, .2 * t), a.gauss(0, .16 * t); bola(a.uniform(.018, .045), di(t * s, u, w), pijar('percik ledak', '#ffc062', 9), seg=8)
    [kepulan(*di(t * s, .25 * s), 1.9 * s, .55 * s, '#a89a92', 9, (.6 * s, 0), .3, k) for k, t in ((3, 2.3), (8, 3.1), (5, 3.9))]
def _meriam_karbit(x, y, z, miring=.2, L=7.2, r=.5, w=('#e8b53a', '#2f8f5a', '#c8432b')):
    """Meriam kayu gelondongan berlilit rotan; pangkalnya di (x, y, z) dan mulutnya di kanan atas. Mengembalikan letak mulutnya."""
    k = kayu('gelondong', '#a06a3c', '#5f3c20', .8, 'Z', .6, .2); c, s = cos(miring), sin(miring); rot = (0, pi / 2 - miring, 0); di = lambda t: (x + t * c, y, z + t * s)
    bubut([(0, 0), (r * 1.06, 0), (r * 1.12, .1), (r * 1.04, L * .5), (r, L - .06), (r * .96, L), (r * .72, L), (r * .7, L - 1.2), (0, L - 1.2)], k, (x, y, z), rot=rot, seg=72)
    for i in range(11):
        t = .35 + i * (L - .7) / 10; m = mat('cat meriam' + w[i % 3], w[i % 3], .45, lapis=.4); bubut([(r * 1.0, 0), (r * 1.17, .0), (r * 1.17, .3 if i % 2 else .42), (r * 1.0, .3 if i % 2 else .42)], m, di(t), rot=rot, seg=72)
        if i % 2: [bubut([(r * 1.14, 0), (r * 1.24, .05), (r * 1.14, .1)], mat('rotan', '#d8b57a', .7), di(t + d), rot=rot, seg=48) for d in (-.14, .34)]
    for t in (1.5, L - 2.1):
        u, _, v = di(t); [antara((u + .9 * d, y - .1 * d, 0), (u - .55 * d, y + .1 * d, v + .42), .12, kayu('tiang meriam', '#8a5a34', '#55351d', 1, 'Z', .7, 0)) for d in (-1, 1)]; antara((u, y - 1.0, v - r * 1.12), (u, y + 1.0, v - r * 1.12), .12, kayu('tiang meriam', '#8a5a34', '#55351d', 1, 'Z', .7, 0))
    return di(L)
def k11t_meriam():
    """Tiga meriam karbit di tepi sungai pada malam hari; yang terdepan menyemburkan api, dan rumah-rumah menyala di seberang."""
    a = random.Random(3); _meriam_karbit(-5.4, 4.6, 1.15, .2, w=('#d9493a', '#e8b53a', '#2f62b8')); _meriam_karbit(-5.2, 2.1, 1.1, .2, w=('#2f62b8', '#f1ead8', '#d9493a')); mx, my, mz = _meriam_karbit(-5.0, -.4, 1.05, .2); _nyala_ledak(mx, my, mz, .2, 1.0, 2); titik((mx + 1.3, my - 1.2, mz + .5), 900, '#ff9a42', .6); titik((mx + .5, my + 1.6, mz + 1.4), 400, '#ff8a30', .6)
    p = kayu('dermaga karbit', '#9a6b42', '#5e3d23', 1, 'X', .8, .05); [kubus((13, .72, .2), (-3.4, -2.4 + .76 * i, -.1), p, .03) for i in range(12)]; [antara((x, -2.7, -1.6), (x, -2.7, .05), .16, kayu('tiang meriam', '#8a5a34', '#55351d', 1, 'Z', .7, 0)) for x in (-9, -6.2, -3.4, -.6, 2.6)]
    _orang_malam = lambda x, y, s, arah, sendi, **w: induk((lambda g: (g.__enter__(), orang(sendi, **w), g.__exit__(), g.isi)[3])(Kumpul()), (x, y, 2.38 * s), (0, 0, arah), s)
    _orang_malam(-5.75, -1.55, .37, .35, dict(leher=(.1, 2.0), siku=((.75, 1.35), (-.1, .95)), tangan=((1.55, 1.75), (.1, .05)), lutut=((.15, -1.05), (-.1, -1.05)), kaki=((.1, -2.1), (-.15, -2.1))), baju='#2f8f86', celana='#33415c'); b = (-5.05, -1.42, 1.62); antara((-5.25, -1.5, 1.38), b, .05, p); bola(.13, b, nyala_bahan('obor', '#ffb347', 9, .9), (1, 1, 1.5), seg=20)
    _orang_malam(-2.15, -2.15, .35, .35, dict(leher=(0, 2.0), siku=((.42, 1.5), (.42, 1.5)), tangan=((.5, 2.55), (.45, 2.55)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#c8432b', celana='#4a4f5c', kuncir=True)
    lembar(lambda u, v: (-60 + 120 * u, -14 + 74 * v, -1.05 + .045 * noise.noise(Vector((u * 160, v * 60, 1)))), 380, 260, mat('sungai malam', '#13294a', .1, lapis=1, benjol=.25, frek=3, jarak=.05))
    for i in range(17):   # rumah di seberang sungai
        x, w, h = -34 + 4.3 * i + a.uniform(-.6, .6), a.uniform(2.7, 3.7), a.uniform(1.7, 2.8); m = mat('dinding seberang' + str(i % 4), ('#4d5a78', '#5a4a5c', '#3f5a5c', '#5e5548')[i % 4], .9); y = 36 + a.uniform(-1, 2); kubus((w, 3, h), (x, y, -.4 + h / 2), m, .02); jala('atap seberang', [(x - w * .62, y - 1.8, h - .45), (x + w * .62, y - 1.8, h - .45), (x + w * .62, y + 1.8, h - .45), (x - w * .62, y + 1.8, h - .45), (x - w * .4, y, h + .8), (x + w * .4, y, h + .8)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], mat('atap seberang', '#6b3a34', .9), halus=False)
        [kubus((.5, .05, .62), (x + d * w * .27, y - 1.55, .55), pijar('jendela seberang', '#ffc46a', 3.2), 0) for d in (-1, 0, 1) if a.random() > .2]
    kubus((160, 8, .8), (0, 38, -.75), mat('tepi seberang', '#33403f', .95), 0); [cemara(-40 + 5.1 * i + a.uniform(-1, 1), 43 + a.uniform(0, 3), 0, a.uniform(4, 7), '#22382f') for i in range(17)] if 'cemara' in globals() else None
    P = [(-9 + 1.5 * i, 5.9, 4.6 - .5 * sin(pi * ((i % 4) / 4)) ) for i in range(14)]; pipa(P, .02, mat('kabel lampu', '#1c1f28', .6)); [bola(.11, (x, y, z - .1), pijar('lampu hias' + str(i % 3), ('#ffd36b', '#ff9a5a', '#8fd3ff')[i % 3], 5), seg=16) for i, (x, y, z) in enumerate(P)]; [antara((x, 5.9, -.1), (x, 5.9, 4.7), .07, p) for x in (-9, -3, 3, 9)]
    bintang(420, 300, .42, 2.0); langit([(-1, '#0c1228'), (0, '#33406e'), (.3, '#17224a'), (1, '#0a1029')], .75); matahari((.4, .6, -.7), .35, '#a9c0ff', 3); lampu((-6, -9, 8), 420, 5, '#8fa8e8', (-2, 0, 1)); kamera((-1.6, -15.2, 3.3), (-.2, 0, 2.15), 37); return dict(terang=.2)

# ---------- pelajaran 4: entalpi ----------
def _arang(x, y, z, s=1, benih=1, panas=0):
    a = random.Random(benih); m = mat(f'arang {panas}', *(('#2a2a2e', .9) if not panas else ('#3a2420', .95)), benjol=.9, frek=5, jarak=.06, ragam=.5, gelap='#141416')
    if panas: m = lapisan('arang bara', [(0, '#ff5a12'), (.35, '#d93a0a'), (.6, '#5a2a22'), (1, '#8d8580')], 1.15, 1.75, .12, 2.2, .95, .8); p = m.node_tree.nodes.get('Principled BSDF'); w = p.inputs['Base Color'].links[0].from_socket; m.node_tree.links.new(w, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.3
    return kubus((.62 * s * a.uniform(.8, 1.2), .5 * s * a.uniform(.8, 1.2), .42 * s * a.uniform(.8, 1.1)), (x, y, z), m, .1 * s, (a.uniform(-.5, .5), a.uniform(-.5, .5), a.uniform(0, 3)))
def k11t_sate():
    """Sate dipanggang di atas arang yang membara; di depannya ada sepotong arang yang dingin."""
    a = random.Random(5); b = mat('besi panggangan', '#3b3f49', .5, logam=.7); kubus((8.6, 3.4, .12), (0, .6, .55), b, .04); [kubus((8.6, .12, 1.3), (0, .6 + s * 1.7, 1.15), b, .05) for s in (-1, 1)]; [kubus((.12, 3.4, 1.3), (s * 4.3, .6, 1.15), b, .05) for s in (-1, 1)]; [antara((x, y, 0), (x * .97, y, .6), .1, b) for x in (-3.9, 3.9) for y in (-.8, 2.0)]
    [_arang(-3.75 + 7.5 * a.random(), -.55 + 2.3 * a.random(), 1.05 + .32 * a.random(), 1.15, i, 1) for i in range(120)]; [titik((x, .5, 1.75), 120, '#ff6a24', .5) for x in (-3, -1, 1, 3)]
    for i in range(9):   # tusuk sate
        x = -3.5 + .87 * i; g = kayu('tusuk', '#e2c48c', '#b8925a', 1, 'Y', .8, 0); antara((x, -2.6, 1.94), (x + .06, 2.7, 1.98), .045, g)
        for j in range(4): q = -.75 + .78 * j; bola(.36, (x + .01 * j, q, 2.0), mat('daging sate' + str((i + j) % 3), ('#a4542a', '#8f4522', '#b9672f')[(i + j) % 3], .38, lapis=.7, benjol=.8, frek=4, ragam=.8, gelap='#4a1f10', frek2=3), (1.0, 1.08, .72), 32, goyang=.16, frek=2.4)
    [kepulan(x, .8, 2.2, 4.2, .4, '#e8e2da', 11, (.35, 0), .2, k) for x, k in ((-2.6, 1), (.2, 5), (2.8, 9))]
    # kipas bambu, arang dingin, dan piring sambal
    with Kumpul() as g:
        k = kayu('anyaman', '#e0bd7c', '#b98d4c', 2.4, 'X', .8, 0); [kubus((.34, .035, .34), (-1.05 + .35 * i, .02 * ((i + j) % 2), .3 + .35 * j), mat('anyam' + str((i + j) % 2), ('#e6c587', '#c99a55')[(i + j) % 2], .8), .03) for i in range(7) for j in range(6) ]; antara((0, 0, -1.5), (0, 0, 2.4), .08, kayu('gagang kipas', '#a8733f', '#75491f', 1, 'Z')); [antara((-1.25, 0, z), (1.25, 0, z), .05, kayu('gagang kipas', '#a8733f', '#75491f', 1, 'Z')) for z in (.12, 2.25)]
    induk(g.isi, (6.0, -1.7, 1.2), (-1.05, .1, -.45), .9)
    _arang(-1.7, -3.55, .3, 1.75, 41); _arang(-.45, -3.9, .22, 1.2, 43); _arang(-2.85, -3.85, .2, 1.1, 47); [bola(a.uniform(.03, .08), (-1.6 + a.gauss(0, .95), -3.8 + a.gauss(0, .3), .03), mat('serpih arang', '#222226', .9), seg=10) for _ in range(40)]
    bubut([(0, .04), (.8, .04), (1.35, .3), (1.42, .36), (1.34, .36), (.8, .12), (0, .1)], mat('piring sate', '#f4efe4', .2, lapis=.9), (3.0, -3.5, 0)); bola(.95, (3.0, -3.5, .16), mat('sambal kacang', '#a5602c', .4, lapis=.5, benjol=.6, frek=9), (1, 1, .16)); [bola(.075, (3.0 + .7 * cos(q) * r, -3.5 + .7 * sin(q) * r, .3), mat('cabai', '#d9302c', .35, lapis=.5), (1.5, .8, .5), seg=14, rot=(0, 0, q * 3)) for q, r in ((.3, .6), (1.7, .9), (3.0, .5), (4.2, .85), (5.4, .7))]
    kubus((44, 30, .4), (0, 5, -.2), kayu('meja sate', '#8d6040', '#5a3a24', .5, 'X', .55, .15), .05); layar('#4a3b36', 60, 12, 24, 4, -.3, mat('dinding sate', '#54423c', .95)); langit([(-1, '#6b4f3e'), (0, '#d9b894'), (1, '#8fa3c4')], .35); lampu((-7, -7, 8), 780, 3.5, '#ffe2b8', (0, 0, 1.4)); lampu((8, -5, 6), 320, 5, '#cfdcff', (0, 0, 1)); lampu((0, 7, 8), 420, 4, '#ffc58a', (0, 0, 2)); kamera((.75, -15.2, 7.1), (.75, -.2, 1.45), 38); return dict(terang=.1)

# ---------- pelajaran 5: persamaan termokimia ----------
def k11t_pupuk():
    """Pabrik amonia di tepi laut: menara reaktor, tangki bola putih, pipa, dan karung pupuk di depan."""
    a = random.Random(8); b, p, k = _baja('#cdd4de', .35), mat('cat pabrik', '#f2f4f6', .45, lapis=.3), mat('rangka pabrik', '#5b6b86', .5, logam=.5); kubus((90, 60, .4), (0, 14, -.2), mat('lantai pabrik', '#c3c6bf', .92, benjol=.15, frek=5), 0)
    def menara(x, y, r, t, w=None):
        silinder(r, t, (x, y, .5), w or p, .3); bola(r, (x, y, .5 + t), w or p, (1, 1, .55)); silinder(r * 1.25, .5, (x, y, 0), k, .05); [cincin_datar(x, y, .5 + t * q, r * 1.16, k, .05) for q in (.28, .52, .76, .95)]; [antara((x + r * 1.16 * cos(q), y + r * 1.16 * sin(q), .5 + t * .28), (x + r * 1.16 * cos(q), y + r * 1.16 * sin(q), .9 + t * .28), .03, k) for q in [2 * pi * i / 12 for i in range(12)]]; [antara((x + r + .12, y - .2 + .4 * d, .5), (x + r + .12, y - .2 + .4 * d, .5 + t * .95), .035, k) for d in (0, 1)]
    menara(-3.4, 3.2, 1.0, 6.5); menara(-.4, 4.3, .75, 8.1, b); menara(1.9, 3.4, .9, 5.4); menara(-6.2, 4.4, .65, 4.8, b)
    for x in (5.9, 9.8): bola(1.75, (x, 4.2, 2.7), p, seg=72); [antara((x + 1.55 * cos(q), 4.2 + 1.55 * sin(q), 0), (x + 1.62 * cos(q), 4.2 + 1.62 * sin(q), 2.5), .11, k) for q in [2 * pi * i / 8 + .2 for i in range(8)]]; cincin_datar(x, 4.2, 2.7, 1.78, k, .05)
    for z, y, w in ((2.2, 1.7, '#e0a22e'), (2.65, 1.7, '#3f8fd0'), (3.1, 1.7, '#cfd6e0')): pipa([(-9.5, y, z), (-9.4, y, z), (11.9, y, z), (12, y, z)], .13, _baja(w, .4), jenis='POLY')
    [(antara((x, 1.7, 0), (x, 1.7, 3.3), .09, k), antara((x, 1.3, 1.95), (x, 2.1, 1.95), .07, k)) for x in (-8, -5, -2, 1, 4, 7, 10)]
    s = mat('cerobong pabrik', '#e9e4da', .8); bubut([(0, 0), (.62, 0), (.42, 8.6), (.36, 8.6), (0, 8.5)], s, (-9.2, 6.5, 0)); [bubut([(.44, z), (.46 + .0233 * (8.6 - z), z), (.46 + .0233 * (7.8 - z), z + .8), (.42, z + .8)], mat('garis cerobong', '#d9493a', .7), (-9.2, 6.5, 0)) for z in (6.1, 7.7)]; kepulan(-9.2, 6.5, 8.7, 5, .5, '#f4f6fa', 12, (1.5, 0), .5, 4)
    # karung pupuk dan butir urea di depan
    m, g = mat('karung pupuk', '#eef0ea', .8, benjol=.35, frek=30), mat('tulisan karung', '#2f8f5a', .7)
    for x, y, z, q in ((-5.6, -2.3, .33, .05), (-3.75, -2.35, .33, -.06), (-4.7, -2.3, .95, .03), (-6.9, -1.7, .33, .1)): kubus((1.75, 1.05, .6), (x, y, z), m, .26, (0, 0, q)); kubus((.95, .02, .3), (x - .53 * sin(q) * 0, y - .54, z), g, .03, (0, 0, q))
    bola(1, (-1.5, -2.6, 0), mat('gundukan urea', '#fbfbf6', .8), (1.25, .85, .52), 64, goyang=.05); [bola(a.uniform(.05, .075), (-1.5 + 1.3 * r * cos(q), -2.6 + .9 * r * sin(q), .53 * math.sqrt(max(0, 1 - r * r)) + .02), mat('butir urea', '#ffffff', .45, lapis=.4), seg=12) for r, q in [(math.sqrt(a.random()) * 1.12, a.uniform(0, 2 * pi)) for _ in range(700)]]
    with Kumpul() as t: [pipa([(0, 0, .1), (.1 * cos(q), .1 * sin(q), .6), (.55 * cos(q), .55 * sin(q), 1.0 + .2 * (i % 2)), (1.0 * cos(q), 1.0 * sin(q), .75 + .3 * (i % 2))], .05, mat('padi muda', '#6fb04e', .5, sss=.2), ujung=lambda v: 1.4 - 1.2 * v) for i, q in enumerate([2 * pi * i / 13 for i in range(13)])]; bubut([(0, 0), (.5, 0), (.66, .62), (.6, .62), (0, .5)], mat('pot padi', '#c86f43', .8), (0, 0, -.45))
    induk(t.isi, (1.3, -2.5, .45), (0, 0, 0), 1.05)
    lembar(lambda u, v: (-90 + 180 * u, 30 + 120 * v, -.3 + .1 * noise.noise(Vector((u * 80, v * 60, 1)))), 160, 120, mat('laut pabrik', '#3f93b8', .2, lapis=.5)); langit([(-1, '#c9c4b6'), (-.03, '#eef4f8'), (.12, '#b5dbf6'), (1, '#4f97dd')], .75); matahari((.5, .6, -.72), 3.2, '#ffeccb', 2); kamera((.3, -18.6, 5.8), (.8, 0, 3.6), 35); return dict(terang=.05)
