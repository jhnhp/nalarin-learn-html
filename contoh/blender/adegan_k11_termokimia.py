"""Kimia Kelas 11 bab 5, Termokimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
from adegan_f11_kalor import tulis, _baja, _bejana, _dinding_ubin, _termo_digital
from adegan_gerak import cakram, cincin, kapsul, profil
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
