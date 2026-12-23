"""Matematika Kelas 10 bab 2, Barisan dan Deret. Semuanya ilustrasi untuk pembuka pelajaran dan cerita."""
from kit import *
from math import sqrt
from adegan_kuadrat import _meja_studio, _siang, _padang
from adegan_fisika import pohon
from adegan_m10_pangkat import W, _bahan, _angka, _studio, _meja_tua

# ---------- 1. pola batu, lalu cerita Fibonacci ----------
def m10b_pola():
    """Tiga susunan batu berbentuk tanda tambah: 1, 5, dan 9 batu, lalu tempat kosong."""
    random.seed(3); B = [mat(f'kerikil{i}', w, .7, benjol=.2, frek=8, lapis=.2) for i, w in enumerate(('#f0ece2', '#e2dccd', '#f7f3ea'))]
    for k, x0 in enumerate((-6.0, -2.4, 2.6)):
        for i in range(-k, k + 1):
            for dx, dy in ({(i, 0), (0, i)}): bola(.36, (x0 + dx * .82, dy * .82, .14), random.choice(B), (1.05, .95, .55), 32, (0, 0, random.uniform(0, 3)), .1)
    kubus((60, 50, .3), (0, 8, -.15), mat('pasir taman', '#d2b283', .95, benjol=.25, frek=30), 0); [lembar(lambda u, v, r=r: ((r + .05 * v) * cos(2 * pi * u) + 6.9, (r + .05 * v) * sin(2 * pi * u), .012), 90, 1, mat('alur', '#a9875a', .95)) for r in (.35, .9, 1.45, 2.0, 2.55)]; _angka('?', 1.5, (6.9, 0, .06), '#c8372d', tebal=.03)
    h = mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'); rumput(-14, 14, 3.6, 6.5, 8000, h, (.15, .4), lebar=.025); _siang((.5, .45, -.8)); kamera((.6, -11.4, 11.4), (.6, .1, 0), 36); return dict(terang=.1)
def _kelinci(x, y, s=1, putar=0, w='#f3ede2'):
    with Kumpul() as g:
        m = mat('bulu' + w, w, .9, benjol=.25, frek=26, sss=.05); t = mat('merah muda', '#eba9a4', .8); bola(.62, (-.15, 0, .58), m, (1.25, .92, .95)); bola(.42, (.68, 0, 1.12), m, (1.08, .9, .95)); bola(.3, (.38, 0, .8), m, (1.2, .95, 1)); bola(.2, (-.95, 0, .62), mat('ekor', '#ffffff', .95), goyang=.2)
        for q in (-1, 1): bola(1, (.5, q * .17, 1.78), m, (.1, .13, .5), 28, (q * -.12, -.22, 0)); bola(1, (.565, q * .175, 1.78), t, (.05, .085, .4), 28, (q * -.12, -.22, 0)); bola(.062, (1.0, q * .24, 1.2), mat('mata kelinci', '#1d1a1c', .1, lapis=1)); bola(.17, (.55, q * .24, .16), m, (1.6, .8, .75)); bola(.3, (-.3, q * .42, .32), m, (1.3, .6, 1)); bola(.16, (-.12, q * .48, .1), m, (2, .8, .6))
        bola(.05, (1.13, 0, 1.1), t)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def m10b_kelinci():
    """Dua kelinci dewasa dan sepasang anaknya di halaman berpagar batu."""
    random.seed(4); _kelinci(-2.9, .3, 1.25, -.35); _kelinci(-.6, 1.0, 1.25, -2.5, '#b98d64'); _kelinci(1.5, -.5, .72, -.7); _kelinci(2.9, .1, .72, -2.3, '#cda47c'); b = [mat(f'bata tua{i}', w, .9, benjol=.4, frek=7) for i, w in enumerate(('#b7ab97', '#a59a87', '#c4b9a5'))]
    for j in range(5): [kubus((1.5, .8, .56), (-13 + 1.56 * i + .78 * (j % 2), 4.4, .28 + .58 * j), random.choice(b), .1, (0, 0, random.uniform(-.02, .02))) for i in range(18)]
    _padang('#86b562', '#679a49'); rumput(-9, 9, -4.5, 3.9, 16000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .24), lebar=.02); [pohon(x, 12, 0, 1.6) for x in (-10, -1, 9)]; _siang((.5, .5, -.75)); kamera((.2, -9.2, 3.4), (.1, 0, 1.15), 42); return dict(terang=.1)
def m10b_matahari():
    """Bunga matahari dari depan. Bijinya disusun dengan sudut emas, jadi spiralnya mengikuti bilangan Fibonacci."""
    random.seed(1); a = pi * (3 - sqrt(5)); k = mat('kelopak kuning', '#f6b71b', .6, sss=.12, ragam=.25, gelap='#e58a12'); R = 2.5
    for lap, (n, L, z) in enumerate(((34, 1.75, -.05), (34, 1.55, .08))):
        for i in range(n): t = 2 * pi * (i + .5 * lap) / n + random.uniform(-.03, .03); lembar(lambda u, v: (R * .93 + L * u, (v - .5) * .72 * sin(pi * min(1, .12 + .88 * u)) ** .8, z + .28 * sin(pi * u) - .22 * u + .25 * (v - .5) ** 2), 14, 6, k, (0, 0, 0), (0, 0, t), .02)
    bubut([(0, -.15), (R, -.15), (R + .08, .02), (R * .8, .2), (0, .3)], mat('dasar bunga', '#4a2f17', .9)); N = 620; B = [mat(f'biji{i}', w, .55, lapis=.25) for i, w in enumerate(('#3a2415', '#5a3a1e', '#8a6428', '#b98a2e'))]
    for i in range(N): r = R * sqrt((i + .5) / N); t = i * a; bola(1, (r * cos(t), r * sin(t), .3 - .16 * (r / R) ** 2 * 1.4 + .03), B[3 if r < .55 else 0 if r < 1.7 else 1 if r < 2.2 else 2], (.085, .055, .075), 12, (0, 0, t))
    langit([(-1, '#b9d3a0'), (0, '#e9f0c8'), (1, '#9fc9ee')], .8); matahari((.4, .5, -1), 3, '#fff0d0', 3); kubus((60, 40, .1), (0, 0, -2.2), mat('daun belakang', '#6f9f4e', .95, ragam=.5, gelap='#4f7f38', frek=.7), 0); kamera((0, -2.2, 11.2), (0, .02, 0), 46, 4, (0, 0, .2)); return dict(terang=.12)
def m10b_kitab():
    """Kitab tua terbuka berisi angka Hindu-Arab, di sebelah keping perak dan timbangan saudagar."""
    random.seed(6); p = mat('perkamen', '#ead9ae', .9, ragam=.14, gelap='#d6bd86'); t = mat('tinta tua', '#3b2a1d', .8); z = lambda x: .24 + .3 * sin(pi * min(1, abs(x) / 3.0 * 1.05)) * (1 - .45 * abs(x) / 3.0); kubus((6.6, 4.6, .08), (0, 0, .04), mat('kulit kitab', '#6b2f26', .6), .03)
    for s in (-1, 1):
        lembar(lambda u, v, s=s: (s * (.05 + 3.0 * u), (v - .5) * 4.3, z(.05 + 3.0 * u)), 30, 2, p, tebal=.02); kubus((3.05, 4.35, .2), (s * 1.55, 0, .12), mat('tumpukan', '#d9c492', .95), .03)
    for i, b in enumerate(('1 2 3', '4 5 6', '7 8 9', '0')): o = _angka(b, .74, (-1.6, 1.35 - .9 * i, z(1.6) + .1), '#7a2418' if i == 0 else '#3b2a1d', huruf='C:/Windows/Fonts/georgiab.ttf')
    for i in range(12):
        x = .5
        while x < (2.7 if i < 11 else 1.6): w = random.uniform(.14, .42); kubus((w, .06, .006), (x + w / 2, 1.75 - .31 * i, z(x + w / 2) + .015), t, 0); x += w + .1
    g = mat('perak', '#c9ccd2', .3, logam=1); [silinder(.34, .07, (-4.9 + .5 * (i % 3) + random.uniform(-.1, .1), -1.1 + .52 * (i // 3), .075 * (i % 2)), g, .02) for i in range(9)]; k = mat('kuningan', '#cf9a3c', .3, logam=1); silinder(.7, .14, (4.7, .9, 0), k, .04); antara((4.7, .9, .1), (4.7, .9, 2.6), .08, k); antara((3.5, .9, 2.55), (5.9, .9, 2.55), .05, k)
    for x in (3.5, 5.9): bubut([(0, 0), (.5, .05), (.62, .18), (.6, .2), (.48, .08), (0, .04)], k, (x, .9, .9)); [antara((x, .9, 2.55), (x + .58 * cos(a), .9 + .58 * sin(a), 1.08), .012, k) for a in (.5, 2.6, 4.7)]
    _meja_tua((.1, -10.6, 7.4), (.1, .2, .45)); return dict(terang=.14)

# ---------- 2. anak tangga ----------
def m10b_tangga():
    """Tangga dengan tujuh anak tangga yang naiknya sama, dan tongkat ukur di sampingnya."""
    b = mat('semen', '#ddd6c9', .85, benjol=.12, frek=16); u = mat('tepi', '#c96a4a', .7)
    for i in range(7): kubus((1.45, 3.2, .62 * (i + 1)), (-4.6 + 1.45 * i, .6, .31 * (i + 1)), b, .02); kubus((.16, 3.24, .08), (-4.6 + 1.45 * i - .68, .6, .62 * (i + 1) + .0), u, .02)
    for i in range(3): z = .62 * (i + 1); x = -4.6 + 1.45 * i; m = mat('panah ukur', '#2f62d9', .4, lapis=.4); antara((x + .35, -1.12, z - .55), (x + .35, -1.12, z - .07), .045, m)
    P = [(-5.0, .62), (4.2, 4.5)]; r = mat('pagar', '#4b5668', .35, logam=.6); [antara((-4.6 + 1.45 * i, 2.1, .62 * (i + 1)), (-4.6 + 1.45 * i, 2.1, .62 * (i + 1) + 1.35), .05, r) for i in range(7)]; antara((-4.9, 2.1, .62 + 1.23), (4.4, 2.1, 4.34 + 1.4), .08, r)
    kubus((60, 40, .3), (0, 8, -.15), mat('trotoar', '#b9b4a8', .9, benjol=.2, frek=8), 0); kubus((60, .4, 14), (0, 5.2, 7), mat('tembok', '#e9c58f', .9), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#cfe2fb')], .6); matahari((.55, .6, -.8), 3, '#ffeccc', 2); kamera((-3.2, -12.2, 4.4), (0, .4, 2.2), 38); return dict(terang=.1)

# ---------- 3. tumpukan buku ----------
def m10b_buku():
    """Tiga tumpukan buku: 4 buku, tempat kosong bertanda tanya, dan 10 buku."""
    random.seed(15); C = ['#2f62d9', '#d9534a', '#37a06b', '#f0a02e', '#8a5bd1', '#2f9db3']; kertas = mat('kertas buku', '#f6f0df', .9)
    for x, n in ((-4.1, 4), (4.1, 10)):
        for i in range(n):
            with Kumpul() as g: c = C[(i * 5 + n) % 6]; [kubus((2.5, 1.8, .05), (0, 0, z), mat('sampul' + c, c, .5, lapis=.3), .015) for z in (.025, .355)]; kubus((2.4, 1.7, .29), (.03, .03, .19), kertas, .01); kubus((2.5, .05, .37), (0, -.88, .19), mat('sampul' + c, c, .5, lapis=.3), .015)
            induk(g.isi, (x + random.uniform(-.06, .06), random.uniform(-.05, .05), .382 * i), (0, 0, random.uniform(-.06, .06)))
    kubus((2.7, 2.0, .06), (0, 0, .03), mat('alas kosong', '#ffffff', .8), .03); teks('?', 1.9, (0, -.1, 1.15), mat('tanya', '#c8372d', .5, lapis=.3), tebal=.08); _studio('#e4e0ee', 6); kamera((0, -13.6, 4.6), (0, 0, 1.75), 38); return dict(terang=.1)

# ---------- 4. tumpukan kayu ----------
def m10b_kayu():
    """Tumpukan kayu gelondong: 8 batang di bawah, berkurang satu setiap baris sampai 3 di atas."""
    random.seed(10); r = .58; kulit = mat('kulit kayu', '#7a5236', .95, benjol=.8, frek=7, ragam=.4); K = [mat(f'potongan{i}', w, .8, ragam=.2, gelap='#b98a55', frek=5) for i, w in enumerate(('#e3bd87', '#dcb27a', '#e9c896'))]; l = mat('lingkar tahun', '#a97842', .9)
    for j in range(6):
        n = 8 - j
        for i in range(n):
            x, z, y = (i - (n - 1) / 2) * 2 * r, r + j * r * sqrt(3), random.uniform(-.12, .12); antara((x, y - 1.6, z), (x, y + 5, z), r * .97, kulit, tumpul=.05); silinder(r * .86, .04, (x, y - 1.6, z), random.choice(K), .01, (pi / 2, 0, 0)); [pipa([(x + q * cos(a), y - 1.65, z + q * sin(a)) for a in [2 * pi * s / 16 for s in range(16)]], .014, l, True, sisi=1) for q in (.14, .27, .4)]
    for s in (-1, 1): antara((s * 5.1, -.9, -.2), (s * 5.1, -.9, 2.4), .13, kayu('patok', '#8c5a34', '#5f3b20'))
    _padang('#86b562', '#679a49', -.1); rumput(-14, 14, -6, 8, 12000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.1, .3), lebar=.025); [pohon(x, y, 0, s) for x, y, s in ((-9, 13, 1.8), (-2, 16, 2), (7, 14, 1.9), (13, 11, 1.7))]; _siang((.45, .55, -.7)); kamera((-1.2, -14.6, 5.0), (0, 0, 3.0), 38); return dict(terang=.1)

# ---------- 5. kertas dilipat ----------
def m10b_lipat():
    """Kertas yang dilipat berkali-kali: garis lipatannya tampak, dan satu lipatan tebal di sebelahnya."""
    p = mat('kertas biru', '#8fb4f2', .85); q = mat('kertas tepi', '#dbe7fb', .85); D = .16
    def zig(t, n): f = (t * n) % 2; return D * (f if f < 1 else 2 - f)
    lembar(lambda u, v: (-5.4 + 6.0 * u, -2.0 + 4.2 * v, .03 + zig(u, 8) + .6 * zig(v, 4)), 160, 80, p, tebal=.015)
    for i in range(16): kubus((1.7, 2.1, .045), (3.6 + .012 * (i % 3), .2, .03 + .052 * i), p if i % 2 else q, .01, (0, 0, .12))
    for k in (0, 1): lembar(lambda u, v: (.83 * cos(pi * (u - .5)) * .22, (v - .5) * 2.1, .43 + .43 * sin(pi * (u - .5))), 14, 2, p, (3.6 + .82, .3, 0), (0, 0, .12), .02)
    _meja_studio('#d9b98c', '#b48a58'); kamera((-.1, -9.6, 8.2), (-.1, .1, 0), 37); return dict(terang=.1)

# ---------- 6. papan catur ----------
def m10b_catur():
    """Papan catur dengan butir beras yang berlipat dua di setiap petak baris depan."""
    random.seed(21); a, b = kayu('petak terang', '#f0d9ab', '#d9b77c', 1), kayu('petak gelap', '#8c5530', '#653a1e', 1); s = 1.5; m = mat('beras', '#fbf7ea', .5, sss=.15, lapis=.2); kubus((8 * s + .8, 8 * s + .8, .4), (0, 0, -.22), kayu('bingkai papan', '#5d3820', '#3d2413', 1), .1)
    X = lambda i: (i - 3.5) * s
    for i in range(8): [kubus((s, s, .1), (X(i), X(j), 0), a if (i + j) % 2 else b, .01) for j in range(8)]
    for i in range(8):
        n = 2 ** i
        for k in range(n): r = .56 * sqrt(random.random()) * min(1, .25 + i * .11); t = random.uniform(0, 2 * pi); h = max(0, (n / 128) ** .5 * .45 * (1 - (r / .6) ** 1.5)) * random.random(); bola(1, (X(i) + r * cos(t), X(0) + r * sin(t), .1 + h), m, (.1, .04, .04), 10, (random.uniform(-.4, .4), random.uniform(-.3, .3), random.uniform(0, pi)))
    def pion(x, y, w, tinggi=1): bubut([(0, 0), (.46, 0), (.46, .12), (.36, .22), (.2, .42), (.15, .9 * tinggi), (.27, 1.0 * tinggi), (.14, 1.04 * tinggi), (.27, 1.28 * tinggi), (.2, 1.5 * tinggi), (0, 1.6 * tinggi)], mat('bidak' + w, w, .3, lapis=.6), (x, y, .05))
    for x, y, w, t in ((X(1), X(4), '#efe2c4', 1), (X(4), X(5), '#3a2a22', 1.25), (X(6), X(3), '#efe2c4', 1.4), (X(2), X(6), '#3a2a22', 1)): pion(x, y, w, t)
    _meja_studio('#b98a5c', '#8a5f38'); kamera((0, -14.2, 7.0), (0, -2.9, .1), 37); return dict(terang=.1)

# ---------- 7. persegi yang selalu disisakan setengah ----------
def m10b_potong():
    """Persegi yang dipotong menjadi setengah, seperempat, seperdelapan, dan seterusnya, sedikit direnggangkan."""
    S = 5.0; x, y, w, h = -2.5, -2.5, S, S; C = [W[0], W[2], W[1], W[3], W[4], W[5]]; N = ['1/2', '1/4', '1/8', '1/16', '1/32', '']
    kubus((S + .5, S + .5, .08), (0, 0, .04), mat('alas putih', '#ffffff', .8), .03)
    for i in range(9):
        if i % 2 == 0: w /= 2; p = (x + w / 2, y + h / 2); x += w
        else: h /= 2; p = (p[0], 0); p = (x + w / 2, y + h / 2); y += h
        c = C[i % 6]; kubus((w - .07, h - .07, .16), (*p, .16), mat('kertas potong' + c, c, .6, lapis=.2), .02)
        if i < 5: _angka(N[i], [1.0, .8, .58, .42, .27][i], (*p, .246))
    for t, q in ((.5, (4.9, -1.2)), (-.4, (5.3, .7))): m = mat('gunting', '#c3c9d4', .2, logam=1)
    g1 = mat('gagang', '#d9534a', .4, lapis=.5)
    for s in (-1, 1): jala('bilah', [(4.6, .15 * s, .1), (4.6 + .22 * s, 2.5, .1), (4.6 + .02 * s, .2, .1), (4.6, .15 * s, .16), (4.6 + .22 * s, 2.5, .16), (4.6 + .02 * s + .16, .2, .16)], [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], m, halus=False); pipa([(4.6 - .1 * s, .3, .13), (4.6 - .45 * s, -.7, .13)], .09, g1); pipa([(4.6 - .55 * s + .38 * cos(a), -1.15 + .5 * sin(a), .13) for a in [2 * pi * i / 14 for i in range(14)]], .1, g1, True)
    _meja_studio('#d8b48a', '#b98d5c'); kamera((1.0, -8.0, 9.2), (1.0, -.05, 0), 38); return dict(terang=.1)

# ---------- 8. bola yang memantul ----------
def m10b_bola():
    """Bola tenis yang memantul; kedudukannya direkam berkali-kali. Setiap pantulan 0,7 kali tinggi sebelumnya."""
    b = mat('bola tenis', '#d3e24a', .85, benjol=.3, frek=30); r = .3; g = 9.0; H = 4.6; x, vx = -6.2, 2.0; P = []; t = 0; T = sqrt(2 * H / g)
    for i in range(6): P.append((x + vx * T * i / 6, H - .5 * g * (T * i / 6) ** 2))
    x += vx * T
    for k in range(1, 5):
        h = H * .7 ** k; T = sqrt(2 * h / g); n = max(3, round(5 * T / .9)); P += [(x + vx * T * i / n, h - .5 * g * (T * (i / n - 1)) ** 2) for i in range(2 * n)]; x += vx * 2 * T
    for i, (u, v) in enumerate(P): bola(r, (u, 0, v + r), b)
    pipa([(u, 0, v + r) for u, v in P], .025, mat('jejak', '#ffffff', .6), jenis='POLY'); kubus((60, 30, .3), (0, 6, -.15), mat('lapangan', '#3d6fae', .85, benjol=.1, frek=20), 0); [kubus((60, .12, .012), (0, y, .006), mat('garis lapangan', '#ffffff', .8), 0) for y in (-1.6, 3.2)]; kubus((60, .3, 12), (0, 7, 6), mat('dinding hijau', '#5f9a72', .9), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#cfe2fb')], .65); matahari((.4, .5, -.8), 3, '#ffeccc', 2); kamera((.1, -15, 3.6), (-.2, 0, 2.35), 38); return dict(terang=.1)

# ---------- 9. koin yang bertambah ----------
def m10b_dua_tabungan():
    """Dua baris tumpukan koin: baris depan bertambah sama banyak, baris belakang bertambah makin banyak."""
    random.seed(4); e, p = mat('koin emas', '#d9a633', .28, logam=1), mat('koin perak', '#b9c2cf', .28, logam=1)
    for y, m, N, w, t in ((-1.3, p, [4, 6, 8, 10, 12, 14], W[0], 'tetap'), (1.5, e, [4, 6, 9, 13, 19, 27], W[2], 'berlipat')):
        kubus((11.4, 1.9, .12), (0, y, .06), _bahan(0 if w == W[0] else 2, .5), .05)
        for k, n in enumerate(N): [silinder(.62, .15, (-4.7 + 1.88 * k + random.uniform(-.03, .03), y + random.uniform(-.03, .03), .12 + .155 * i), m, .03) for i in range(n)]
    _studio('#e2e6ef', 7); kamera((-3.4, -13.6, 6.4), (0, .2, 1.45), 39); return dict(terang=.1)
def m10b_koin():
    """Lima tumpukan koin yang makin tinggi, tunas kecil di atasnya, dan celengan."""
    random.seed(2); e = mat('koin emas', '#d9a633', .28, logam=1); h = mat('daun tunas', '#58a63e', .5, sss=.1, lapis=.2)
    for k, n in enumerate((4, 6, 9, 13, 19)):
        x = -5.4 + 1.75 * k; [silinder(.66, .15, (x + random.uniform(-.03, .03), random.uniform(-.03, .03), .155 * i), e, .03) for i in range(n)]; z = .155 * n; s = .35 + .16 * k; pipa([(x, 0, z), (x + .05, 0, z + .5 * s), (x, 0, z + s)], .035, h); [lembar(lambda u, v, q=q: (q * s * .75 * u, (v - .5) * .5 * s * sin(pi * min(1, .1 + .9 * u)), .22 * s * sin(2.2 * u)), 12, 6, h, (x, 0, z + s * (.8 + .15 * q)), (0, 0, .3 * q), .015) for q in (-1, 1)]
    p = mat('celengan', '#f08aa0', .3, lapis=.7); bola(1.25, (5.0, .3, 1.55), p, (1.25, 1, .98)); bola(.42, (3.5, .15, 1.5), p, (.6, 1, .85)); [bola(.075, (3.24, .15 + .16 * q, 1.52), mat('lubang hidung', '#a8455c', .6)) for q in (-1, 1)]; [bola(.09, (3.86, .3 + .5 * q, 2.05), mat('mata celengan', '#1d1a1c', .1, lapis=1)) for q in (-1,)]; [antara((5.0 + .7 * a, .3 + .5 * c, 0), (5.0 + .7 * a, .3 + .5 * c, .9), .24, p, .3) for a in (-1, 1) for c in (-1, 1)]; [jala('telinga', [(4.15, .3 + q * .3, 2.45), (4.3, .3 + q * .85, 2.3), (3.95, .3 + q * .75, 2.95)], [(0, 1, 2)], p, halus=False) for q in (-1, 1)]; kubus((.75, .12, .03), (5.0, .3, 2.775), mat('celah', '#7d2f42', .7), .01)
    _studio('#dfe9e2', 6); kamera((0, -14.0, 4.4), (.3, 0, 1.9), 37); return dict(terang=.1)
