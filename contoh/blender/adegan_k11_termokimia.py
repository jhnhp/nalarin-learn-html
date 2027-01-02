"""Kimia Kelas 11 bab 5, Termokimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_f11_kalor import tulis, _baja, _bejana, _dinding_ubin, _termo_digital
from adegan_gerak import cakram, cincin, kapsul, profil, orang, DIAM
from adegan_hijau import _cahaya_gambar, cincin_datar
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _dalam, _siang
from adegan_fisika import cemara, pohon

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

# ---------- pelajaran 6: kalorimeter sederhana ----------
def _busa(): return mat('styrofoam', '#f7f6f0', .8, sss=.12, benjol=.22, frek=42, jarak=.03)
def k11t_mi():
    """Mi panas di gelas styrofoam yang baru diseduh, dan segelas teh panas di gelas kaca."""
    a = random.Random(6); x = -2.5; R = 1.78; H = 3.7; r_ = lambda z: 1.22 + (R - 1.22) * z / H
    bubut([(0, 0), (1.18, 0), (1.22, .06), (R, H - .12), (R + .16, H - .06), (R + .17, H + .06), (R + .06, H + .12), (R - .12, H + .04), (r_(H - .4) - .2, H - .4), (0, H - .5)], _busa(), (x, 0, 0), seg=128)
    for z0, z1, w in ((.72, 2.55, '#e0503a'), (2.55, 2.78, '#f3c23c'), (.5, .72, '#f3c23c')): bubut([(r_(z0) + .012, z0), (r_(z1) + .012, z1)], mat('cetak gelas' + w, w, .6), (x, 0, 0), seg=128, tutup=False)
    tulis('MI', 1.0, (x, -r_(1.6) - .06, 1.64), '#fff8e8', (pi / 2 - .15, 0, 0), .02); silinder(R - .22, .03, (x, 0, H - .42), mat('kuah mi', '#d9892f', .12, lapis=1), .005, seg=96)
    m = mat('untai mi', '#f2cd72', .35, sss=.2, lapis=.5)
    for i in range(46):   # untaian mi keriting
        q, r = a.uniform(0, 2 * pi), 1.18 * math.sqrt(a.random()); u, v = x + r * cos(q), r * sin(q); w = a.uniform(0, 2 * pi); P = []
        for k in range(26):
            t = k * .13; p = Vector((u + (t - 1.7) * cos(w) + .11 * sin(k * 1.25) * -sin(w), v + (t - 1.7) * sin(w) + .11 * sin(k * 1.25) * cos(w), 0)); d = Vector((p.x - x, p.y)).length
            if d < 1.42: P.append((p.x, p.y, H - .3 + .62 * (1 - (d / 1.5) ** 2) * (.55 + .45 * i / 45) + a.uniform(-.03, .05) + .05 * cos(k * 1.25)))
        if len(P) > 4: pipa(P, .062, m, sisi=3)
    # telur, cabai, daun bawang
    bola(.52, (x + .55, -.62, H + .2), mat('putih telur', '#fffaf0', .3, sss=.3, lapis=.4), (1, 1.2, .62), rot=(.5, .1, .5)); bola(.3, (x + .53, -.86, H + .34), mat('kuning telur', '#f59a1f', .3, sss=.3, lapis=.5), (1, 1, .6), rot=(.5, 0, .5))
    for i in range(22): q, r = a.uniform(0, 2 * pi), 1.2 * math.sqrt(a.random()); cincin_datar(x + r * cos(q), r * sin(q), H - .2 + .62 * (1 - (r / 1.5) ** 2), a.uniform(.07, .12), mat('daun bawang' + str(i % 2), ('#4f9b3e', '#8cc46a')[i % 2], .5), .028)
    for i in range(9): q, r = i * 2.4, .45 + .09 * i; bola(.085, (x + r * cos(q), r * sin(q), H - .16 + .62 * (1 - (r / 1.5) ** 2)), mat('cabai mi', '#d9302c', .3, lapis=.6), (1.9, .8, .5), 16, (0, 0, q))
    [kepulan(x + d, .1, H + .3, 3.2, .42, '#ffffff', 10, (.16, 0), .22, b) for d, b in ((-.6, 3), (.55, 7))]
    # tutup kertas yang dibuka dan garpu
    with Kumpul() as g: silinder(R + .12, .025, (0, 0, 0), mat('tutup kertas', '#dfe3ea', .3, logam=.5), .005, seg=96); silinder(R + .1, .02, (0, 0, .026), mat('kertas tutup', '#e0503a', .55), .005, seg=96); silinder(R * .62, .02, (0, 0, .045), mat('kertas tutup b', '#fff3d8', .55), .005, seg=96)
    induk(g.isi, (x - 3.3, .9, .75), (.12, -1.12, .2)); p = mat('garpu plastik', '#fdfdfb', .3, lapis=.6, sss=.2)
    with Kumpul() as g: antara((0, 0, 0), (2.6, 0, 0), .085, p, .06); kubus((.62, .5, .07), (2.85, 0, 0), p, .03); [antara((3.1, d, 0), (3.85, d * .92, .05), .045, p, .02) for d in (-.19, -.065, .065, .19)]
    induk(g.isi, (x + .4, -2.75, .1), (0, 0, .1))
    # teh panas di gelas kaca
    y = 3.35; wadah(1.02, 2.9, .075, kaca_jernih('kaca teh', '#a8cbd6', .6), (y, .2, 0), dasar=.2, bulat=.14); silinder(.93, 2.05, (y, .2, .21), mat('teh panas', '#b5561c', .06, lapis=1, alfa=.82), .05, seg=72); [kepulan(y, .2, 2.7, 2.5, .3, '#ffffff', 9, (.14, 0), .2, 5)]
    antara((y + .95, .2, 2.2), (y + 1.1, .2, 2.2), .1, kaca_jernih('kaca teh', '#a8cbd6', .6)); pipa([(y + 1.0, .2, 2.35), (y + 1.65, .2, 2.4), (y + 1.75, .2, 1.45), (y + 1.55, .2, .75), (y + 1.0, .2, .8)], .12, kaca_jernih('kaca pegangan', '#8fb9c6', .7))
    _meja('meja mi', '#d2a570', '#a97a46'); _dinding_ubin(6.6, '#bcd8d2', 11, 7); langit([(-1, '#d9c7ad'), (0, '#fff6e8'), (1, '#eaf4ff')], .55); matahari((-.6, .55, -.6), 2.2, '#ffe6bd', 3); lampu((-7, -7, 9), 700, 4.5, '#fff1da', (0, 0, 2)); lampu((8, -4, 6), 300, 5, '#dfeaff', (0, 0, 2)); kamera((-.1, -15.6, 6.7), (-.1, 0, 2.45), 40); return dict(terang=.05)
def k11t_styro():
    """Gelas styrofoam terbelah, 110 x 120. Dalamnya: dasar y 112 selebar x 27-83, mulut y 3 selebar x 18-92."""
    _kulit([(3.05, -5.7), (3.3, -5.5), (4.25, 5.1), (4.7, 5.25), (4.7, 5.7)], [(2.7, -5.2), (2.8, -5.1), (3.7, 5.7)], 3.0, _busa()); return _gambar_alat(12, kuat=3)
def k11t_styro_ganda():
    """Dua gelas styrofoam bertumpuk dan bertutup, terbelah, 130 x 140. Dalamnya: dasar y 126 selebar x 37-93, mulut y 26 selebar x 28-102.
    Tutupnya di y 16-26, berlubang di x 45-51 (termometer) dan x 81-87 (pengaduk)."""
    b = _busa(); _kulit([(3.75, -6.8), (4.0, -6.6), (5.0, 3.6), (5.4, 3.7), (5.4, 4.1)], [(3.4, -6.35), (3.5, -6.25), (4.42, 4.1)], 3.4, b); c = mat('styrofoam dalam', '#fdfcf7', .8, sss=.12, benjol=.22, frek=42, jarak=.03)
    _kulit([(3.05, -6.05), (3.3, -5.9), (4.22, 4.15), (4.9, 4.2), (4.9, 4.45)], [(2.7, -5.6), (2.8, -5.5), (3.7, 4.45)], 3.0, c)
    for u, v in ((-5.6, -2.0), (-1.4, 1.6), (2.2, 5.6)): kubus((v - u, 3.4, .95), ((u + v) / 2, 0, 4.9), b, .1)
    return _gambar_alat(14, kuat=3)

# ---------- pelajaran 7: dari suhu ke entalpi per mol ----------
def _botol_reagen(x, y, tutup, nama, molar, putar=0, h=2.9, r=.82):
    """Botol plastik putih berisi larutan, dengan label dan tanda korosif."""
    with Kumpul() as botol:
        p = mat('botol reagen', '#eef1f4', .35, sss=.25, lapis=.3); bubut([(0, 0), (r * .94, 0), (r, .08), (r, h * .7), (r * .86, h * .8), (r * .42, h * .88), (r * .42, h), (0, h)], p); bubut([(0, h * .9), (r * .52, h * .9), (r * .54, h * .92), (r * .54, h * 1.1), (r * .5, h * 1.13), (0, h * 1.13)], mat('tutup reagen' + tutup, tutup, .45, benjol=.4, frek=40))
        q = 1.0; lembar(lambda u, v: ((r + .012) * sin(-q + 2 * q * u), -(r + .012) * cos(-q + 2 * q * u), h * .1 + h * .5 * v), 30, 2, mat('label reagen', '#ffffff', .6)); tulis(nama, .46, (0, -r - .04, h * .49), '#1f2430'); tulis(molar, .3, (0, -r - .04, h * .365), '#4a5262'); i = mat('isi tanda', '#1f2430', .6)
        with Kumpul() as g: kubus((.46, .02, .46), (0, 0, 0), mat('tepi tanda', '#d9302c', .5), .01); kubus((.36, .03, .36), (0, 0, 0), mat('dalam tanda', '#ffffff', .5), .01)
        induk(g.isi, (0, -r - .03, h * .21), (0, pi / 4, 0)); kubus((.24, .02, .05), (0, -r - .06, h * .18), i, .01); [antara((s_ * .09, -r - .06, h * .26), (s_ * .02, -r - .06, h * .2), .02, i) for s_ in (-1, 1)]
    return induk(botol.isi, (x, y, 0), (0, 0, putar))
def k11t_bilas():
    """Bak cuci laboratorium dengan keran yang mengalir deras, botol asam dan basa, kacamata pelindung, dan pewaktu 15 menit."""
    a = random.Random(7); t = mat('meja lab gelap', '#4a5568', .4, lapis=.35); w = mat('keramik bak', '#f6f8f9', .15, lapis=.9); X, Y, z = 2.35, 1.75, -1.75; x = -.2
    for u, p in (((14, 12, .4), (x - X - 7, 1.2, -.2)), ((14, 12, .4), (x + X + 7, 1.2, -.2)), ((2 * X, 6, .4), (x, Y + 3 + .1, -.2)), ((2 * X, 4, .4), (x, -Y - 2, -.2))): kubus(u, p, t, 0)
    for u, p in (((.22, 2 * Y + .4, 1.95), (x - X, 0, z + .95)), ((.22, 2 * Y + .4, 1.95), (x + X, 0, z + .95)), ((2 * X + .2, .22, 1.95), (x, Y, z + .95)), ((2 * X + .2, .22, 1.95), (x, -Y, z + .95)), ((2 * X, 2 * Y, .2), (x, 0, z))): kubus(u, p, w, .08)
    pipa([(x - X, -Y, .06), (x + X, -Y, .06), (x + X, Y, .06), (x - X, Y, .06)], .1, w, siklik=True, jenis='POLY'); air = mat('air keran', '#c7e8f7', .02, lapis=1, alfa=.55); lembar(lambda u, v: (x - X + .1 + (2 * X - .2) * u, -Y + .1 + (2 * Y - .2) * v, z + .42 + .055 * sin(16 * math.hypot(u - .5, (v - .5) * .75)) * math.exp(-3.2 * math.hypot(u - .5, v - .5)) + .02 * noise.noise(Vector((u * 9, v * 9, 1)))), 90, 70, mat('air bak', '#9fd6ec', .04, lapis=1, alfa=.7))
    k = _baja('#dfe4ec', .08); silinder(.42, .16, (x, 2.55, 0), k, .05); antara((x, 2.55, 0), (x, 2.55, 2.3), .2, k); pipa([(x, 2.55, 2.2), (x, 2.55, 3.8), (x, 1.9, 4.45), (x, .7, 4.35), (x, .05, 3.9), (x, 0, 3.2)], .19, k); silinder(.24, .3, (x, 0, 2.95), k, .05); antara((x + .15, 2.55, 1.2), (x + 1.0, 2.35, 1.5), .1, k); bola(.17, (x + 1.05, 2.34, 1.52), mat('gagang air', '#2f6fd8', .35, lapis=.6))
    lembar(lambda u, v: (x + (.19 + .035 * sin(9 * v) + .02 * sin(4 * pi * u + 13 * v)) * cos(2 * pi * u), (.19 + .035 * sin(9 * v)) * sin(2 * pi * u), 2.98 - (2.98 - z - .42) * v), 40, 60, air); [bola(a.uniform(.03, .085), (x + a.gauss(0, .5), a.gauss(0, .45), z + .5 + abs(a.gauss(0, .28))), mat('percik air', '#e6f6fd', .03, lapis=1, alfa=.7), seg=14) for _ in range(70)]
    _botol_reagen(-6.1, .7, '#d9493a', 'HCl', '6 M', .42); _botol_reagen(-4.1, 1.3, '#2f6fd8', 'NaOH', '6 M', .3); _termo_digital(4.35, 1.6, 0, '15:00', '#f3b52f', skala=1.05, rot=-.12)
    # kacamata pelindung
    with Kumpul() as g:
        b = mat('bingkai kacamata', '#2f6fd8', .35, lapis=.5); L = lambda s: [(s * (.12 + .5 * (1 + cos(q)) * .98), 0, .46 + .4 * sin(q)) for q in [2 * pi * i / 22 for i in range(22)]]
        [pipa(L(s), .075, b, siklik=True) for s in (-1, 1)]; [bubut([(0, 0), (.48, .02), (.48, .05), (0, .03)], mat('lensa', '#d5ecf5', .03, lapis=1, alfa=.35), (s * .61, .02, .46), rot=(pi / 2, 0, 0)).__setattr__('scale', (1.0, .82, 1)) for s in (-1, 1)]; pipa([(-.16, 0, .55), (0, -.03, .62), (.16, 0, .55)], .07, b); [pipa([(s * 1.1, 0, .5), (s * 1.3, .25, .5), (s * 1.28, 1.0, .46), (s * 1.18, 1.75, .3)], .06, b) for s in (-1, 1)]
    induk(g.isi, (4.75, -2.0, .02), (0, 0, -.25), 1.1)
    _dinding_ubin(5.4, '#c4dbe6', 11, 7); langit([(-1, '#c9d3dc'), (0, '#ffffff'), (1, '#f1f7ff')], .6); lampu((-7, -7, 10), 900, 5, '#fff3df', (0, 0, 0)); lampu((8, -5, 7), 380, 5, '#dbe8ff', (0, 0, 0)); lampu((0, -3, 9), 260, 3, '#ffffff', (x, 0, -1)); kamera((-.35, -13.4, 7.6), (-.35, .3, 1.25), 37.5); return dict(terang=.08)

# ---------- pelajaran 8: kalorimeter bom ----------
def _kerupuk(r=1.25, benih=1, w='#fbf3df', tebal=.075, n=30):
    """Kerupuk putih bulat dari untaian yang melingkar-lingkar; bidangnya mendatar di sekitar (0, 0, 0)."""
    a = random.Random(benih); m = mat('kerupuk' + w, w, .7, sss=.2, benjol=.3, frek=26); isi = []
    for i in range(n):
        q, d = i * 2.4, r * .72 * math.sqrt((i + .5) / n); u, v, c = d * cos(q), d * sin(q), r * a.uniform(.24, .4); z = a.uniform(-.1, .16)
        isi.append(pipa([(u + c * cos(t) * (1 + .18 * sin(3 * t + i)), v + c * sin(t) * (1 + .18 * cos(2 * t + i)), z + .07 * sin(2 * t + i)) for t in [2 * pi * k / 14 for k in range(14)]], tebal, m, siklik=True, sisi=3))
    isi.append(pipa([(r * cos(t) * (1 + .035 * sin(7 * t)), r * sin(t) * (1 + .035 * cos(6 * t)), .05 * sin(5 * t)) for t in [2 * pi * k / 40 for k in range(40)]], tebal * 1.15, m, siklik=True, sisi=3)); return isi
def k11t_kerupuk():
    """Kerupuk dijepit penjepit besi dan terbakar di atas cawan; di belakangnya ada kaleng kerupuk dan kemasan camilan dengan tabel gizi."""
    a = random.Random(9); x, z = -2.1, 3.15
    with Kumpul() as g: _kerupuk(1.25, 3)
    induk(g.isi, (x, -.2, z), (1.22, 0, .1)); s = _baja('#aab2bf', .3); [pipa([(x - 1.0, -.2 + d * .16, z + .05), (x - 2.0, -.2 + d * .3, z - .02), (x - 4.4, -.2 + d * .12, z - .55), (x - 6.6, -.2 + d * .42, z - 1.05)], .085, s) for d in (-1, 1)]; silinder(.16, .36, (x - 4.4, -.05, z - .72), s, .04, (pi / 2, 0, 0))
    hangus = mat('hangus', '#241a16', .9, benjol=.7, frek=16)
    with Kumpul() as g: _kerupuk(.62, 5, '#2b1d17', .08, 12)
    induk(g.isi, (x + .55, -.27, z + .62), (1.22, 0, .1))
    luar, tengah, dalam = nyala_bahan('kerupuk luar', '#ff7a08', 2.3, .3, 1.5), nyala_bahan('kerupuk tengah', '#ffa90e', 3.6, .42, 1.3), nyala_bahan('kerupuk dalam', '#ffe07a', 5.5, .7, 1.1)
    lidah = lambda t, r: [(r * 2.05 * (u ** .6) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]
    for dx, t, r, m in ((-.1, 1.9, .42, luar), (.42, 2.7, .55, luar), (.9, 2.1, .42, luar), (.1, 1.5, .3, tengah), (.48, 2.1, .4, tengah), (.85, 1.55, .3, tengah), (.45, 1.35, .26, dalam), (.75, 1.0, .18, dalam)): bubut(lidah(t, r), m, (x + dx, -.3 - .05 * (m is dalam), z + .45), seg=36, sudut=0, rot=(0, a.uniform(-.08, .1), 0)).visible_shadow = False
    titik((x + .5, -.9, z + 1.5), 260, '#ff9a42', .35); kepulan(x + .6, 0, z + 2.6, 2.4, .3, '#8b8580', 9, (.3, 0), .22, 4)
    bubut([(0, .1), (.9, .1), (1.7, .5), (1.78, .62), (1.66, .62), (.85, .22), (0, .22)], mat('cawan', '#f5f2ea', .2, lapis=.8), (x + .4, -.2, 0)); [bola(a.uniform(.03, .09), (x + .4 + a.gauss(0, .4), -.2 + a.gauss(0, .35), .27), hangus, (1, 1, .5), 12) for _ in range(40)]
    # kaleng kerupuk berjendela kaca
    X, Y = 3.35, 2.1; c = mat('cat kaleng', '#2f8f9f', .35, lapis=.5, logam=.2); H = 4.5; [kubus((.16, 3.2, H), (X + d * 1.62, Y, H / 2), c, .05) for d in (-1, 1)]; kubus((3.3, .16, H), (X, Y + 1.55, H / 2), c, .05); kubus((3.4, 3.3, .16), (X, Y, .08), c, .05); [kubus((3.3, .14, h), (X, Y - 1.55, q), c, 0) for h, q in ((.75, .38), (.75, H - .38))]; [kubus((.42, .14, H - 1.5), (X + d * 1.44, Y - 1.55, H / 2), c, 0) for d in (-1, 1)]
    kubus((3.4, 3.3, .16), (X, Y, H + .02), c, .05); silinder(1.2, .3, (X, Y, H + .1), mat('tutup kaleng', '#f3c23c', .35, lapis=.5), .08); bola(.2, (X, Y, H + .5), mat('tutup kaleng', '#f3c23c', .35, lapis=.5)); kubus((2.5, .04, 3.0), (X, Y - 1.5, H / 2), mat('kaca kaleng', '#dff0f4', .03, lapis=1, alfa=.18), 0)
    for i in range(14):
        with Kumpul() as g: _kerupuk(.86, 20 + i, ('#fbf3df', '#fff8e8', '#f6e8c6')[i % 3], .06, 15)
        induk(g.isi, (X - .62 + .62 * (i % 3) + a.uniform(-.06, .06), Y - .85 + .5 * (i % 2), .75 + .23 * i), (1.15 + a.uniform(-.35, .3), a.uniform(-.3, .3), a.uniform(-.5, .5)))
    titik((X, Y - 1.0, H - .5), 26, '#fff0d0', .4)
    # kemasan camilan dan tabel gizinya
    with Kumpul() as g:
        m = mat('kemasan camilan', '#e0503a', .3, lapis=.7); lembar(lambda u, v: (-1.15 + 2.3 * u, -.34 * (max(0, 1 - (2 * u - 1) ** 4) * max(0, 1 - (2 * v - 1) ** 4)) ** .5, 3.2 * v), 40, 50, m); lembar(lambda u, v: (-1.15 + 2.3 * u, .34 * (max(0, 1 - (2 * u - 1) ** 4) * max(0, 1 - (2 * v - 1) ** 4)) ** .5, 3.2 * v), 40, 50, m); [kubus((2.3, .05, .16), (0, 0, q), mat('segel kemasan', '#c63f2c', .3, lapis=.7, benjol=.5, frek=30), .01) for q in (.06, 3.14)]
        kubus((1.72, .03, 2.1), (0, -.36, 1.62), mat('tabel gizi', '#ffffff', .6), .02); tulis('INFORMASI NILAI GIZI', .125, (0, -.385, 2.52), '#1f2430'); kubus((1.56, .02, .035), (0, -.38, 2.4), mat('garis gizi', '#1f2430', .6), 0); tulis('Energi total', .13, (-.74, -.385, 2.2), '#1f2430', rata='LEFT'); tulis('150 kkal', .2, (.76, -.385, 2.18), '#d9302c', rata='RIGHT')
        for i, (n, v) in enumerate((('Lemak total', '8 g'), ('Protein', '2 g'), ('Karbohidrat', '18 g'), ('Garam', '120 mg'))): q = 1.86 - .29 * i; kubus((1.56, .02, .012), (0, -.38, q + .16), mat('garis gizi', '#1f2430', .6), 0); tulis(n, .13, (-.74, -.385, q), '#1f2430', rata='LEFT'); tulis(v, .13, (.76, -.385, q), '#1f2430', rata='RIGHT')
    induk(g.isi, (6.55, -.7, .02), (-.1, 0, -.12), 1.12)
    _meja('meja kerupuk', '#b98352', '#8a5a34'); layar('#5f6f86', 60, 11, 24, 4, -.3, mat('dinding kerupuk', '#6d7f97', .95)); langit([(-1, '#a98d70'), (0, '#e6e9f0'), (1, '#cfdcf0')], .4); lampu((-6, -8, 9), 720, 4, '#fff0dc', (0, 0, 2)); lampu((9, -6, 7), 460, 4.5, '#e3ecff', (3, 0, 2)); kamera((.75, -16.8, 5.4), (.75, 0, 2.85), 38); return dict(terang=.08)
def k11t_bom():
    """Kalorimeter bom terbelah, 170 x 170. Air mengisi bak x 27-143, y 38-151; bom bajanya x 55-115, y 66-139 dengan ruang gas x 62-108, y 74-132;
    cawan contohnya kosong, di (85, 122); lubang termometer di x 124-130 dan pengaduk di x 36."""
    b, s, d = mat('selubung bom', '#2f6fb5', .4, lapis=.5), _baja('#d3d9e2', .22), _baja('#98a2b2', .3)
    _kulit([(7.7, -8.1), (8.0, -7.8), (8.0, 5.4)], [(6.35, -7.0), (6.5, -6.85), (6.5, 5.4)], 3.4, b); _kulit([(6.0, -6.8), (6.2, -6.6), (6.2, 5.0)], [(5.75, -6.6), (5.85, -6.5), (5.85, 5.0)], 3.2, s)
    for u, v in ((-8.2, -5.3), (-4.5, 3.8), (4.6, 8.2)): kubus((v - u, 3.6, .8), ((u + v) / 2, 0, 5.78), b, .12)   # tutup luar
    _kulit([(2.8, -5.4), (3.0, -5.15), (3.0, 1.0)], [(2.15, -4.75), (2.3, -4.6), (2.3, 1.0)], 3.0, d); kubus((6.7, 3.2, .9), (0, 0, 1.4), d, .16); [kubus((.5, 3.3, .5), (q, 0, 2.0), s, .1) for q in (-2.6, 2.6)]; kubus((1.0, 1.2, .8), (0, 0, 2.2), s, .1)   # bom dan tutupnya
    k = mat('kawat pemicu', '#c9772f', .3, logam=1)
    for q in (-1, 1): antara((q * 1.15, -.9, 7.6), (q * 1.15, -.9, -2.9), .11, k); silinder(.24, .55, (q * 1.15, -.9, 7.0), mat('kutub' + str(q), ('#1d2430', '#d9302c')[q > 0], .4), .05)
    pipa([(-1.15, -.95, -2.8), (-.55, -.95, -3.0), (-.2, -.95, -3.25), (0, -.95, -3.05), (.2, -.95, -3.25), (.55, -.95, -3.0), (1.15, -.95, -2.8)], .05, k); bubut([(0, -4.35), (.7, -4.35), (.95, -3.7), (.85, -3.7), (.62, -4.2), (0, -4.2)], s, (0, -.6, 0))
    [antara((q * 1.6, 0, -5.4), (q * 1.9, 0, -6.55), .16, s) for q in (-1, 1)]; antara((-4.9, -.4, 7.8), (-4.9, -.4, -4.6), .12, s); [kubus((1.1, .5, .1), (-4.9 + q * .5, -.4, -4.6), s, .04, (0, q * .35, 0)) for q in (-1, 1)]   # kaki dan pengaduk
    return _gambar_alat(17)

# ---------- pelajaran 9: perubahan entalpi standar ----------
def k11t_laut():
    """Potongan pulau gunung api dan palung laut; garis merah di permukaan laut menjadi titik nol penggaris di sampingnya."""
    a = random.Random(12); X0, X1, Y0, Y1, D = -8.6, 8.6, -2.4, 6.5, -4.9
    def t(x, y):
        d = math.hypot(x + 2.2, (y - .9) * .95); s = Vector((x * .8, y * .8, 2)); g = 3.9 * math.exp(-(d / 1.55) ** 1.25) - .55 * math.exp(-(d / .34) ** 2)
        return -1.75 + 2.15 * math.exp(-(d / 3.5) ** 4) + g - 2.35 * math.exp(-((x - 5.2 - .25 * sin(y)) / 1.2) ** 2) + .16 * noise.noise(s) + .05 * noise.noise(s * 4)
    tanah = lapisan('tanah pulau', [(0, '#3f6b8a'), (.3, '#c9b487'), (.4, '#e6d3a0'), (.47, '#6fa552'), (.62, '#4f8a45'), (.74, '#8a7a68'), (1, '#6a5a50')], -3.2, 4.4, .25, .9, .9, .7); lembar(lambda u, v: (lambda x, y: (x, y, t(x, y)))(X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * v), 300, 150, tanah)
    batu = lapisan('batuan pulau', [(0, '#8a4a34'), (.25, '#b8703f'), (.45, '#94603f'), (.65, '#c08a58'), (.85, '#a07450'), (1, '#c9a070')], D, -.2, .5, .5, .9, .5); lembar(lambda u, v: (lambda x: (x, Y0, D + (t(x, Y0) - D) * v))(X0 + (X1 - X0) * u), 300, 24, batu); lembar(lambda u, v: (lambda y: (X1, y, D + (t(X1, y) - D) * v))(Y0 + (Y1 - Y0) * u), 80, 24, batu)
    depan = cairan('laut depan', '#2f86c8', .5); lembar(lambda u, v: (lambda x: (x, Y0 - .01, min(0, t(x, Y0)) * (1 - v)))(X0 + (X1 - X0) * u), 300, 10, depan); lembar(lambda u, v: (lambda y: (X1 + .01, y, min(0, t(X1, y)) * (1 - v)))(Y0 + (Y1 - Y0) * u), 80, 10, depan)
    lembar(lambda u, v: (X0 + (X1 - X0) * u, Y0 + (Y1 - Y0) * v, .02 * noise.noise(Vector((u * 40, v * 20, 1)))), 200, 100, mat('laut atas', '#4fb0dc', .08, lapis=1, alfa=.62, benjol=.2, frek=5))
    n = 0
    while n < 130:   # hutan kecil di lereng
        x, y = a.uniform(-5.4, 1.0), a.uniform(-2.2, 3.8); z = t(x, y)
        if .28 < z < 1.7: h = a.uniform(.28, .5); bubut([(0, 0), (.34 * h, 0), (.2 * h, .45 * h), (.25 * h, .45 * h), (0, 1.1 * h)], mat('pinus pulau' + str(n % 3), ('#3f7a42', '#4f8f4a', '#356b3c')[n % 3], .9), (x, y, z - .03), seg=10); n += 1
    for x, y, w in ((-4.55, -1.2, '#c8432b'), (-4.0, -1.65, '#2f6fd0'), (-.2, -1.35, '#e8a53a')): z = t(x, y); kubus((.34, .3, .24), (x, y, z + .1), mat('rumah pulau', '#fbf3e2', .8), .02); jala('atap pulau' + w, [(x - .22, y - .2, z + .2), (x + .22, y - .2, z + .2), (x + .22, y + .2, z + .2), (x - .22, y + .2, z + .2), (x - .2, y, z + .4), (x + .2, y, z + .4)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], mat('atap pulau' + w, w, .7), halus=False)
    with Kumpul() as g: jala('lambung', [(-.75, 0, .22), (-.45, -.2, .2), (.45, -.22, .2), (.62, 0, .22), (.45, .22, .2), (-.45, .2, .2), (-.4, 0, -.1), (.42, 0, -.1)], [(0, 1, 6), (1, 2, 7, 6), (2, 3, 7), (3, 4, 7), (4, 5, 6, 7), (5, 0, 6), (0, 5, 4, 3, 2, 1)], mat('lambung kapal', '#d9493a', .5), halus=False); kubus((.4, .26, .26), (.12, 0, .34), mat('kabin kapal', '#ffffff', .5), .03); antara((-.15, 0, .2), (-.15, 0, .95), .02, mat('tiang kapal', '#5b3a22', .6))
    induk(g.isi, (4.6, -.6, .04), (0, 0, .2), 1.15); [kepulan(-2.2 + dx, .9, t(-2.2, .9) + .25, 1.6, .24, '#f1f3f6', 9, (.5, 0), .5, b) for dx, b in ((0, 2), (.12, 6))]
    # penggaris dan garis permukaan laut
    y = Y0 - .28; kubus((1.15, .14, 9.3), (-7.35, y, -.35), mat('penggaris laut', '#fbf6e6', .6), .06); h, r = mat('garis hitam', '#1f2430', .6), pijar('garis nol', '#e5322b', 1.2); [kubus((.5 if k % 2 == 0 else .3, .03, .05), (-7.05 if k % 2 == 0 else -6.95, y - .09, k), h, 0) for k in range(-4, 5) if k]; kubus((X1 - X0 + .1, .05, .075), (0, y - .06, 0), r, .02); tulis('0', .85, (-7.45, y - .1, .52), '#e5322b'); tulis('+', .85, (-7.6, y - .1, 2.5), '#1f2430'); tulis('−', .85, (-7.6, y - .1, -2.5), '#1f2430')
    kubus((120, 60, .3), (0, 12, D - .15), mat('alas pulau', '#e9ddc8', .95), 0); layar('#dfeaf2', 60, 16, 26, 6, D - .02, mat('dinding pulau', '#cfe3f0', 1)); langit([(-1, '#cfc3ad'), (0, '#f7f3ea'), (1, '#bfdcf5')], .62); matahari((.5, .55, -.7), 2.7, '#ffedcf', 2.5); lampu((-8, -12, 9), 700, 6, '#fff3df', (0, 0, 0)); kamera((-.35, -20.5, 4.4), (-.35, 0, -.35), 37); return dict(terang=.03)

# ---------- pelajaran 10: hukum Hess ----------
def _tabung_gas(x, y, w, nama, h=4.1, r=.86):
    """Tabung gas baja kecil berkeran kuningan dengan tulisan nama gasnya."""
    k = mat('kuningan keran', '#c9a04c', .28, logam=1); bubut([(0, 0), (r - .06, 0), (r, .08), (r, h - .85), (r * .9, h - .5), (r * .6, h - .2), (r * .34, h - .08), (r * .32, h), (0, h)], mat('cat tabung gas' + w, w, .32, lapis=.6), (x, y, 0)); bubut([(r + .004, .55), (r + .02, .6), (r + .02, .82), (r + .004, .87)], mat('pita tabung gas', '#f4f4ee', .5), (x, y, 0), tutup=False)
    silinder(.2, .5, (x, y, h - .02), k, .04); antara((x, y, h + .3), (x + .5, y - .12, h + .3), .1, k); silinder(.34, .13, (x, y, h + .5), mat('roda keran', '#2f3440', .5), .04); tulis(nama, .8, (x, y - r - .05, h * .5), '#ffffff')
def k11t_gula():
    """Sebongkah arang, tabung hidrogen, tabung oksigen, dan sepiring gula: unsur-unsur penyusun gula dan gulanya."""
    a = random.Random(4); [_arang(x, y, z, s, b) for x, y, z, s, b in ((-6.3, -.5, .42, 2.0, 51), (-5.0, -.9, .34, 1.6, 52), (-5.75, .7, .4, 1.8, 53), (-5.6, -.1, 1.15, 1.6, 54), (-4.35, .2, .26, 1.1, 55), (-6.9, -1.6, .22, .9, 56))]; [bola(a.uniform(.03, .09), (-5.6 + a.gauss(0, 1.1), -1.5 + a.gauss(0, .5), .03), mat('serpih arang', '#222226', .9), seg=10) for _ in range(60)]
    _tabung_gas(-1.95, .6, '#d9493a', 'H₂'); _tabung_gas(.5, .6, '#2f7fc4', 'O₂')
    x = 5.0; bubut([(0, .06), (1.5, .06), (2.5, .34), (2.62, .42), (2.5, .42), (1.5, .16), (0, .16)], mat('piring gula', '#f7f4ec', .18, lapis=.9), (x, -.2, 0), seg=128); g = mat('gula kubus', '#ffffff', .55, sss=.35, benjol=.35, frek=34, jarak=.02)
    for i, (u, v, w, q) in enumerate(((-.95, .3, 0, .1), (-.15, .45, 0, -.12), (.62, .2, 0, .2), (-.6, -.5, 0, -.25), (.2, -.42, 0, .08), (1.05, -.6, 0, .4), (-.52, .02, 1, .3), (.24, .05, 1, -.2), (-.12, .0, 2, .5))): kubus((.72, .72, .66), (x + u, -.2 + v, .52 + .67 * w), g, .06, (0, 0, q))
    bola(1, (x + .5, -1.75, .16), mat('gula pasir', '#fffdf6', .7, sss=.3, benjol=.6, frek=60), (.8, .34, .2), 48, goyang=.06); [bola(a.uniform(.02, .035), (x + .5 + a.gauss(0, .75), -1.95 + a.gauss(0, .24), .4), mat('butir gula', '#ffffff', .3, lapis=.6), seg=8) for _ in range(260)]
    _meja('meja gula', '#a9764a', '#74492b'); layar('#e8d9c4', 60, 10, 22, 4, -.3, mat('dinding gula', '#dccbb4', .95)); langit([(-1, '#b9a283'), (0, '#fdf3e2'), (1, '#e6eefb')], .5); lampu((-7, -8, 9), 900, 4, '#fff1da', (0, 0, 1.4)); lampu((9, -5, 7), 420, 5, '#dfe9ff', (0, 0, 1)); kamera((-.1, -17.6, 5.9), (-.1, 0, 1.75), 39); return dict(terang=.05)

# ---------- pelajaran 11: diagram tingkat energi ----------
def k11t_gedung():
    """Gedung empat lantai yang dibelah: tangga berkelok di kiri dan lift di kanan, keduanya sampai ke lantai teratas."""
    T, N, L, B = 2.15, 4, 5.4, 1.7; s, d, p = mat('lantai gedung', '#d9dde4', .7), mat('dinding gedung', '#f3e6d0', .9), mat('kusen gedung', '#ffffff', .5); warna_ = ('#7fb3c8', '#e0a35c', '#8dbb7c', '#c98a9c')
    for k in range(N + 1): kubus((2 * L + .3, 2 * B + .2, .18), (0, 0, T * k - .09), s, .03)
    for k in range(N):
        z = T * k; m = mat(f'dinding lantai {k}', campur('#f7efe0', warna_[k], .42), .9); kubus((2 * L, .16, T - .18), (0, B, z + T / 2 - .09), m, 0); [kubus((.18, 2 * B, T - .18), (q * (L + .02), 0, z + T / 2 - .09), d, 0) for q in (-1, 1)]
        for x in (.2, 1.75): kubus((1.0, .06, .95), (x, B - .1, z + 1.12), pijar('langit jendela', '#cfeaf8', 1.1), 0); [kubus(u, (x + dx, B - .14, z + 1.12 + dz), p, .01) for u, dx, dz in (((1.12, .06, .07), 0, .5), ((1.12, .06, .07), 0, -.5), ((.07, .06, 1.0), -.53, 0), ((.07, .06, 1.0), .53, 0), ((.05, .05, 1.0), 0, 0))]
        if k < N - 1:   # tangga satu lantai, arahnya bergantian
            for i in range(11): q = (i + .5) / 11; x = (-4.7 + 4.1 * q) if k % 2 == 0 else (-.6 - 4.1 * q); kubus((.42, 1.15, .16), (x, -.55, z + T * (i + 1) / 11 - .1), kayu('anak tangga', '#c98f58', '#8a5a34', 1, 'Y'), .02)
            u, v = (-4.85, -.45) if k % 2 == 0 else (-.45, -4.85); antara((u, -1.1, z + .85), (v, -1.1, z + T + .8), .045, _baja('#5b6b86', .4)); [antara((u + (v - u) * q, -1.1, z + T * q), (u + (v - u) * q, -1.1, z + T * q + .83), .025, _baja('#5b6b86', .4)) for q in (.06, .28, .5, .72, .94)]
    # lift
    b = _baja('#9aa5b6', .35); [antara((q, -.75, 0), (q, -.75, T * N), .05, b) for q in (3.15, 4.85)]; z = T * 2; kubus((1.5, 1.5, .12), (4.0, 0, z + .06), b, .03); kubus((1.5, 1.5, .12), (4.0, 0, z + 1.78), b, .03); kubus((1.5, .08, 1.7), (4.0, .72, z + .9), mat('kabin lift', '#f0b53a', .4, lapis=.4), 0); [kubus((.08, 1.5, 1.7), (4.0 + q * .72, 0, z + .9), mat('kabin lift', '#f0b53a', .4, lapis=.4), 0) for q in (-1, 1)]; [antara((4.0 + q, 0, z + 1.8), (4.0 + q, 0, T * N - .2), .025, mat('kabel lift', '#2f3440', .5)) for q in (-.2, .2)]
    def org(x, y, z, sk, arah, sendi, **w):
        with Kumpul() as g: orang(sendi, arah=arah, **w)
        induk(g.isi, (x, y, z + 2.38 * sk), (0, 0, 0), sk)
    naik = dict(leher=(.28, 1.98), siku=((.55, 1.2), (-.25, 1.1)), tangan=((1.05, 1.55), (.1, .45)), lutut=((.85, -.55), (-.2, -1.05)), kaki=((.75, -1.55), (-.5, -2.05)))
    org(4.0, 0, z + .12, .235, 1, DIAM, baju='#d9493a', celana='#33415c'); org(-1.7, -.55, T + 2.15 * .24, .235, -1, naik, baju='#2f6fd0', celana='#4a4f5c', kuncir=True); org(1.0, -.5, 0, .235, 1, DIAM, baju='#2f8f5a', celana='#33415c')
    # isi lantai: meja, tanaman, dan bendera tujuan di lantai teratas
    for k, x in ((1, 1.2), (2, 1.0)): kubus((1.5, .8, .08), (x, .7, T * k + .78), kayu('meja kantor', '#c99a66', '#8a623d', 1, 'X'), .02); [antara((x + q, .7 + w, T * k), (x + q, .7 + w, T * k + .76), .035, b) for q in (-.65, .65) for w in (-.3, .3)]; kubus((.6, .05, .38), (x, .75, T * k + 1.08), mat('layar komputer', '#1d2736', .3), .02)
    for k, x in ((0, -4.6), (0, 2.5), (1, 2.6), (2, 2.55), (3, 2.55)): bubut([(0, 0), (.17, 0), (.23, .34), (0, .32)], mat('pot gedung', '#c86f43', .8), (x, 1.1, T * k)); [bola(.2, (x + .14 * cos(q), 1.1 + .14 * sin(q), T * k + .55 + .16 * (i % 2)), mat('daun gedung', '#4f9a4a', .8), goyang=.3, seg=20) for i, q in enumerate((0, 1.3, 2.6, 3.9, 5.2))]
    z = T * 3; antara((1.2, 0, z), (1.2, 0, z + 1.65), .04, b); lembar(lambda u, v: (1.24 + .95 * u, .06 * sin(5 * u + 1), z + 1.62 - .6 * v), 24, 10, mat('bendera tujuan', '#d9302c', .6)); bola(.07, (1.2, 0, z + 1.68), mat('kuningan keran', '#c9a04c', .28, logam=1))
    kubus((2 * L + .7, 2 * B + .6, .3), (0, 0, T * N + .06), mat('atap gedung', '#5b6b86', .7), .05); kubus((2.2, 1.8, .8), (4.0, .2, T * N + .55), mat('dinding gedung', '#f3e6d0', .9), .04)
    kubus((120, 80, .3), (0, 20, -.33), mat('rumput gedung', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); kubus((120, 3.4, .06), (0, -4.6, -.16), mat('trotoar gedung', '#c9c6bd', .9), .01); [pohon(x, y, -.2, sk) for x, y, sk in ((-8.6, 1.5, 1.35), (8.4, 1.2, 1.5), (-11.5, 4, 1.7), (11.8, 4.5, 1.8), (-7.4, 7, 1.6), (7.5, 8, 1.7))]
    _siang((-.45, .6, -.62), 2.9, .75); lampu((0, -9, 6), 420, 7, '#fff6e8', (0, 0, 4)); kamera((0, -20.5, 6.3), (0, 0, 4.35), 34); return dict(terang=.05)

# ---------- pelajaran 12: entalpi pembentukan ----------
def k11t_termit():
    """Pengelasan rel dengan termit pada malam hari: besi cair mengalir dari wadah ke celah di antara dua ujung rel."""
    a = random.Random(21); r = _baja('#9aa3b2', .3); k = kayu('bantalan termit', '#6f5238', '#48331f', .8, 'Y')
    lembar(lambda u, v: (-14 + 28 * u, -7 + 22 * v, -.25 + .12 * noise.noise(Vector((u * 60, v * 46, 2))) + .1 * noise.noise(Vector((u * 150, v * 110, 5)))), 420, 300, mat('kerikil rel', '#8d8984', .95, benjol=1, frek=9, jarak=.08, ragam=.6, gelap='#4c4a49', frek2=6)); [bola(a.uniform(.07, .17), (a.uniform(-9, 9), a.uniform(-3.6, 4.5), -.16), mat('batu rel' + str(i % 3), ('#a19c95', '#7b7772', '#5f5c59')[i % 3], .95), (1.2, 1, .8), 14, goyang=.25) for i in range(420)]
    [kubus((.62, 6.2, .3), (-9.6 + 1.6 * i, .5, -.06), k, .05) for i in range(13)]
    def rel(y, celah):
        for u, v in (((-14, -.16), (.16, 14)) if celah else ((-14, 14),)): L, x = v - u, (u + v) / 2; kubus((L, .5, .1), (x, y, .15), r, .02); kubus((L, .13, .5), (x, y, .42), r, .01); kubus((L, .27, .2), (x, y, .75), r, .06)
    rel(-1.1, 1); rel(2.3, 0)
    # cetakan di celah rel, wadah termit di atasnya
    p = mat('cetakan pasir', '#c9a878', .95, benjol=.5, frek=18); kubus((1.0, .5, 1.05), (0, -1.5, .5), p, .06); kubus((1.0, .5, 1.05), (0, -.7, .5), p, .06); kubus((.5, .5, .07), (0, -1.1, 1.02), pijar('logam cetakan', '#ffb13a', 9), .02)
    b = mat('wadah termit', '#6a5648', .8, benjol=.3, frek=12, logam=.3); z = 2.35; bubut([(.16, 0), (.42, 0), (1.05, .95), (1.1, 2.0), (1.18, 2.05), (1.18, 2.2), (.98, 2.2), (.92, 1.05), (.16, .12)], b, (0, -1.1, z)); [cincin_datar(0, -1.1, z + q, 1.14, _baja('#8a919e', .4), .05) for q in (1.2, 1.85)]; silinder(.95, .06, (0, -1.1, z + 1.75), pijar('termit cair', '#ffc24a', 11), .02)
    [antara((s * 1.12, -1.1, z + 1.5), (s * 1.45, -1.1 + d * .5, .3), .055, _baja('#8a919e', .4)) for s in (-1, 1) for d in (-1, 1)]; antara((0, -1.1, z + .15), (0, -1.1, 1.04), .085, pijar('besi cair', '#ffd27a', 16), .06)
    # api dan percikan dari mulut wadah
    luar, dalam = nyala_bahan('termit luar', '#ff8a1c', 3.0, .3, 1.5), nyala_bahan('termit dalam', '#ffe08a', 7, .6, 1.2); lidah = lambda t, q: [(q * 2.05 * (u ** .6) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]
    for dx, t, q, m in ((-.4, 1.5, .4, luar), (.05, 2.3, .55, luar), (.45, 1.7, .42, luar), (-.15, 1.3, .3, dalam), (.2, 1.6, .32, dalam)): bubut(lidah(t, q), m, (dx, -1.1, z + 1.8), seg=32, sudut=0, rot=(0, a.uniform(-.1, .1), 0)).visible_shadow = False
    m = pijar('percik termit', '#ffc766', 14)
    for i in range(170):   # lintasan parabola pendek
        q, v0, naik = a.uniform(0, 2 * pi), a.uniform(1.2, 3.4), a.uniform(3.0, 6.2); t0 = a.uniform(.05, 1.15); f = lambda s: (v0 * cos(q) * s, -1.1 + .5 * v0 * sin(q) * s, z + 1.95 + naik * s - 4.9 * s * s)
        if f(t0)[2] > .1: antara(f(t0), f(t0 + .055), .014, m, .006, seg=6)
    kepulan(.6, .9, z + 3.6, 3.4, .5, '#5b5a66', 9, (.6, 0), .16, 3); titik((0, -1.9, z + 2.6), 1500, '#ffa24a', .5); titik((0, -2.0, 1.3), 420, '#ffb35a', .3); titik((0, .4, z + 2.4), 500, '#ff9a42', .4)
    _orang_proyek(-4.3, .9, .05, .58, .1, sikap=dict(leher=(.12, 1.98), siku=((.55, 1.25), (.5, 1.2)), tangan=((1.25, 1.45), (1.2, 1.35)), lutut=((.25, -1.0), (-.15, -1.05)), kaki=((.2, -2.05), (-.35, -2.1)))); antara((-3.62, .72, 2.2), (-1.5, -.6, 3.1), .05, _baja('#8a919e', .4)); _orang_proyek(4.9, 1.6, .05, .56, pi - .15, '#e8d23a', '#f2f4f8')
    bintang(380, 300, .4, 1.8); [lembar(lambda u, v: (-60 + 120 * u, q + 6 * v, -1 + h * (.55 + .8 * noise.noise(Vector((u * 7, h, 1))) + .22 * noise.noise(Vector((u * 26, h, 4)))) * sin(pi * min(1, .5 + v / 2))), 160, 4, mat('bukit malam' + w, w, 1)) for q, h, w in ((46, 9, '#16213f'), (34, 5, '#101a30'))]; [bola(.09, (a.uniform(-22, 22), 32, a.uniform(.2, 1.6)), pijar('lampu desa', '#ffd08a', 5), seg=8) for _ in range(26)]; langit([(-1, '#0c1020'), (0, '#2f3a62'), (.3, '#141f42'), (1, '#090e22')], .7); matahari((.4, .6, -.7), .3, '#a9c0ff', 3); lampu((-7, -9, 8), 300, 5, '#8fa8e8', (0, 0, 1)); kamera((.2, -15.8, 4.3), (.2, 0, 2.55), 36); return dict(terang=.12)

# ---------- pelajaran 13: energi ikatan ----------
def k11t_magnet():
    """Dua orang menarik sepasang magnet batang raksasa yang saling menempel; keduanya baru saja terpisah sedikit."""
    U_, S_ = mat('kutub utara', '#d9302c', .3, lapis=.7), mat('kutub selatan', '#2f62d0', .3, lapis=.7); g = _baja('#c6ccd6', .25)
    for s in (-1, 1):
        x = s * 2.05; kubus((1.55, 1.25, 1.25), (x - .775, 0, .72), U_ if s < 0 else U_, .1) if s < 0 else kubus((1.55, 1.25, 1.25), (x + .775, 0, .72), S_, .1); kubus((1.55, 1.25, 1.25), (x + (.775 if s < 0 else -.775), 0, .72), S_ if s < 0 else U_, .1)
        tulis('U', .85, (x - .775 if s < 0 else x - .775, -.66, .72), '#ffffff', tebal=.02); tulis('S', .85, (x + .775, -.66, .72), '#ffffff', tebal=.02); cincin(s * 3.72, 0, .82, .3, .07, g) if 'cincin' in globals() else None
        # tali dan orangnya
        T = (s * 5.05, .02, 1.42); antara((s * 3.98, 0, .84), T, .06, mat('tali tarik', '#e2c690', .85, benjol=.6, frek=30)); antara(T, (s * 6.3, .05, 1.25), .06, mat('tali tarik', '#e2c690', .85, benjol=.6, frek=30))
        with Kumpul() as o: orang(dict(leher=(-.85, 1.8), siku=((-.05, 1.05), (.0, .98)), tangan=((.72, .95), (.45, .9)), lutut=((.7, -.72), (.3, -.95)), kaki=((1.35, -1.55), (.95, -1.95))), arah=-s, baju='#2f8f5a' if s < 0 else '#f0a63a', celana='#33415c' if s < 0 else '#4a4f5c', kuncir=s > 0)
        induk(o.isi, (s * 5.95, 0, 1.12), (0, 0, 0), .56); [bola(r, (s * (4.75 + d), -.35, .06), mat('debu', '#e9dcc4', 1, alfa=.6), (1.4, 1, .7), 16) for d, r in ((0, .16), (.25, .1), (-.2, .12))]
    # garis gaya magnet di celahnya
    m = pijar('garis magnet', '#ffb84a', 3.2)
    for z, h in ((.35, -.1), (.72, 0), (1.09, .1)): pipa([(-.42, -.68, z), (0, -.72, z + h), (.42, -.68, z)], .022, m)
    for h in (.65, 1.1): pipa([(-.75, 0, 1.36), (-.45, 0, 1.36 + h), (.45, 0, 1.36 + h), (.75, 0, 1.36)], .025, m)
    layar('#dbe6ee', 60, 9, 22, 5, 0, mat('dinding magnet', '#c4d8e6', .95)); langit([(-1, '#b9c6d2'), (0, '#ffffff'), (1, '#e6f0fb')], .55); lampu((-7, -8, 10), 950, 5, '#fff2dc', (0, 0, 1)); lampu((8, -6, 7), 420, 5, '#dfe9ff', (0, 0, 1)); kamera((0, -15.4, 4.5), (0, 0, 1.55), 39); return dict(terang=.05)

# ---------- pelajaran 14: bahan bakar ----------
def k11t_dapur():
    """Berbagai bahan bakar di dapur: kompor gas dengan panci dan tabung elpiji, tungku arang, kayu bakar, dan sebotol spiritus."""
    from adegan_f11_termodinamika import _dapur, _panci, _tungku_dapur, _uap
    a = random.Random(31); _dapur('#dfe7ea', '#eef3f4', ('#b98a5c', '#80573a')); x = -.9; kubus((7.2, 5.6, .62), (x, .6, .32), mat('badan kompor gas', '#d5dbe4', .25, logam=.8), .14); kubus((7.0, 5.4, .06), (x, .6, .65), mat('muka kompor', '#1d2027', .12, lapis=1), .03); [silinder(.3, .26, (x + d, -2.2, .34), mat('tombol kompor gas', '#2f3440', .4, lapis=.4), .06, (pi / 2, 0, 0)) for d in (-2.2, 2.2)]
    with Kumpul() as g: _tungku_dapur(0, 0); _panci(0, 0, 1.02, 2.5, 2.7, '#d9493a', '#dff1f8', 5)
    induk(g.isi, (x, .7, .68), (0, 0, 0), .92); [_uap(x + d, .7, 4.0, 3.0, .36, 9, .14, i + 2) for i, d in enumerate((-.8, .7))]
    # tabung elpiji 3 kg
    h = mat('cat melon', '#66b545', .4, lapis=.5, benjol=.1, frek=9); X, Y = -7.2, .4; bubut([(0, .3), (.9, .3), (1.35, .5), (1.62, 1.0), (1.68, 1.55), (1.6, 2.1), (1.3, 2.6), (.8, 2.85), (0, 2.92)], h, (X, Y, 0)); bubut([(1.0, 0), (1.12, 0), (1.12, .42), (1.0, .42)], h, (X, Y, 0)); [bubut([(.82, 2.75), (.92, 2.75), (.92, 3.62), (.82, 3.62)], h, (X, Y, 0), a0=q, a1=q + 1.25, seg=24) for q in (.5, 2.6, 4.7)]; pipa([(X + .87 * cos(2 * pi * i / 40), Y + .87 * sin(2 * pi * i / 40), 3.64) for i in range(40)], .07, h, True); k = mat('kuningan keran', '#c9a04c', .28, logam=1); silinder(.24, .55, (X, Y, 2.88), k, .04); silinder(.34, .26, (X, Y, 3.38), mat('regulator', '#2f3440', .4, lapis=.4), .06); tulis('3 kg', .62, (X, Y - 1.7, 1.55), '#ffffff', tebal=.02); pipa([(X + .2, Y, 3.5), (X + 1.3, Y - .1, 3.6), (X + 2.0, Y + .8, 1.8), (x - 3.4, 1.4, .4)], .09, mat('selang gas', '#e0862f', .5))
    # tungku arang tanah liat
    X, Y = 5.0, .9; bubut([(0, 0), (1.05, 0), (1.15, .1), (.92, .75), (1.5, 1.5), (1.62, 1.62), (1.5, 1.72), (1.28, 1.6), (.8, 1.0), (0, .95)], mat('tungku tanah liat', '#c46a3e', .85, benjol=.35, frek=12), (X, Y, 0)); [_arang(X + 1.0 * r * cos(q), Y + 1.0 * r * sin(q), 1.36 + .16 * a.random(), .72, i, 1) for i, (r, q) in enumerate([(math.sqrt(a.random()), a.uniform(0, 2 * pi)) for _ in range(30)])]; titik((X, Y - .3, 2.1), 110, '#ff6a24', .4)
    # kayu bakar dan spiritus
    kk = lambda i: kayu(f'kayu bakar {i % 3}', ('#a8794c', '#8f6238', '#b98a5a')[i % 3], ('#6b4526', '#573619', '#7a5230')[i % 3], 1.2, 'Y')
    for i, (dx, dz) in enumerate(((-.75, .24), (-.25, .24), (.25, .24), (.75, .24), (-.5, .68), (0, .68), (.5, .68), (-.25, 1.12), (.25, 1.12))): q = a.uniform(-.06, .06); antara((8.4 + dx, -1.9 + q, dz), (8.4 + dx + q, 1.5, dz), .235, kk(i)); silinder(.2, .02, (8.4 + dx, -1.91 + q, dz), mat('ujung kayu', '#e0bd8a', .8), 0, (pi / 2, 0, 0))
    X, Y = 3.35, -1.75; bubut([(0, 0), (.42, 0), (.46, .06), (.46, 1.25), (.36, 1.5), (.16, 1.68), (.16, 1.95), (0, 1.95)], mat('botol spiritus', '#5a7fe0', .08, lapis=1, alfa=.75), (X, Y, 0)); silinder(.2, .24, (X, Y, 1.92), mat('tutup spiritus', '#d9302c', .5), .04)
    kamera((.55, -18.4, 7.0), (.55, .4, 2.45), 34.5); return dict(terang=.04)
