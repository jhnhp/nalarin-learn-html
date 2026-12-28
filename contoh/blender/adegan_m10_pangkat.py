"""Matematika Kelas 10 bab 1, Eksponen dan Logaritma. Semuanya ilustrasi untuk pembuka pelajaran."""
from kit import *
from math import log10, exp
from kit_sma import kaca_jernih
from adegan_kuadrat import _meja_studio, _pensil, _kalkulator

TULIS = 'C:/Windows/Fonts/segoepr.ttf'
W = ['#2f62d9', '#37a06b', '#f0a02e', '#d9534a', '#8a5bd1', '#2f9db3']
def _bahan(i, kasar=.35): w = W[i % len(W)]; return mat('cat' + w + str(kasar), w, kasar, lapis=.6)
def _angka(isi, u, pos, w='#ffffff', rot=(0, 0, 0), huruf='C:/Windows/Fonts/segoeuib.ttf', tebal=.002): return teks(isi, u, pos, mat('angka' + w, w, .6), rot, tebal, huruf=huruf)
def _studio(w='#dfe5f1', dalam=7, kuat=1): layar(w, dalam=dalam); langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .6); lampu((-7, -6, 10), 1100 * kuat, 3.5, '#fff0d8', (0, 0, 1)); lampu((8, -4, 6), 260 * kuat, 5, '#dbe8ff', (0, 0, 1))

# ---------- 1. video yang dibagikan ----------
def _ponsel(x, y, putar=0, s=1, w='#2f62d9'):
    """Ponsel tergeletak, layarnya menampilkan video dengan tombol putar."""
    with Kumpul() as g:
        kubus((1.0, 1.9, .14), (0, 0, .07), mat('badan ponsel', '#20242e', .3, lapis=.6), .12, seg=5); kubus((.88, 1.76, .012), (0, 0, .144), mat('layar' + w, w, .25, lapis=.7, pijar=.25), .004)
        jala('putar', [(-.16, -.2, .156), (.22, 0, .156), (-.16, .2, .156)], [(0, 1, 2)], mat('putih', '#ffffff', .5, pijar=.5), halus=False); kubus((.66, .05, .008), (0, -.68, .153), mat('putih', '#ffffff', .5, pijar=.5), 0)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def m10e_video():
    """Satu ponsel, tiga ponsel, lalu sembilan ponsel; tali menunjukkan siapa mengirim kepada siapa."""
    random.seed(2); t = mat('tali', '#f4f6fb', .8); B = [(-5.4, [0], 1.35, W[0]), (-1.6, [3.0, 0, -3.0], 1.0, W[2]), (3.4, [4.0 - i for i in range(9)], .62, W[1])]
    for x, Y, s, w in B: [_ponsel(x, y, pi / 2 + random.uniform(-.05, .05), s, w) for y in Y]
    for y in B[1][1]: pipa([(-4.0, 0, .05), (-3.4, y * .3, .05), (-3.1, y * .8, .05), (-2.65, y, .05)], .045, t)
    for i, y in enumerate(B[2][1]): q = B[1][1][i // 3]; pipa([(-.55, q, .05), (.6, q + (y - q) * .3, .05), (1.5, y, .05), (2.7, y, .05)], .035, t)
    kubus((60, 50, .4), (0, 6, -.2), mat('meja biru', '#4463a8', .7), 0); langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .55); lampu((-7, -6, 11), 1400, 4, '#fff0d8'); lampu((8, -4, 7), 300, 5, '#dbe8ff'); kamera((-1.0, -10.8, 11.6), (-.8, .05, 0), 40); return dict(terang=.1)

# ---------- 2. tangga pangkat ----------
def m10e_tangga():
    """Tiang yang tingginya selalu setengah tiang sebelumnya: 8, 4, 2, 1, lalu dua tiang tanpa tulisan."""
    for i, (h, t) in enumerate(((8, '2³'), (4, '2²'), (2, '2¹'), (1, '?'), (.5, '?'), (.25, '?'))):
        x = -5.2 + 2.05 * i; kubus((1.6, 1.6, h * .62), (x, 0, h * .31), _bahan(0 if i < 3 else 2), .06); teks(t, .62, (x, -1.0, .36), mat('kartu tulis', '#26324a', .8), (rad(68), 0, 0), .004); kubus((1.1, .05, .8), (x, -.95, .36), mat('kartu', '#ffffff', .8), .03, (rad(-22), 0, 0))
    _studio('#e4e9f3', 6); kamera((1.4, -14.6, 5.0), (0, 0, 2.2), 36); return dict(terang=.1)

# ---------- 3. batu pijakan ----------
def m10e_batu():
    """Tiga batu pijakan di kolam: 1, tanda tanya, dan 4."""
    random.seed(6); m = [mat(f'batu{i}', w, .85, benjol=.3, frek=9) for i, w in enumerate(('#b9b2a4', '#cbc3b3', '#a9a497'))]
    for i, (x, t) in enumerate(((-4.2, '1'), (0, '?'), (4.2, '4'))): bubut([(0, -.3), (1.35, -.3), (1.5, .05), (1.42, .24), (1.2, .32), (0, .34)], m[i], (x, .1 * (-1) ** i, 0), sudut=70); _angka(t, 1.7, (x, .1 * (-1) ** i, .35), '#c8372d' if t == '?' else '#26324a', tebal=.012)
    lembar(lambda u, v: ((u - .5) * 60, (v - .3) * 40, .03 * noise.noise(Vector((u * 60, v * 40, 0)))), 220, 160, mat('air kolam', '#3f9bb5', .05, lapis=1, benjol=.25, frek=3, jarak=.04))
    h = mat('daun', '#5fa05a', .55, lapis=.3, ragam=.3, frek=4)
    for x, y, r, a in ((-6.4, 2.6, .8, 1), (-1.9, 3.2, .6, 3), (2.2, 2.6, .75, 5), (6.6, 2.0, .6, 2), (-2.2, -2.3, .55, 4), (6.0, -1.9, .5, 1)): silinder(r, .04, (x, y, .05), h, .01, rot=(0, 0, a), a0=.18, a1=2 * pi - .18)
    langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .7); matahari((.5, .45, -.8), 3.2, '#ffe9c4', 2); kamera((0, -10.4, 8.6), (0, .15, 0), 38); return dict(terang=.1)

# ---------- 4. persegi yang tersusun dari persegi ----------
def m10e_ubin():
    """Ubin luas 3 dan ubin luas 12 yang tersusun dari empat ubin luas 3."""
    s = 2.0; k = kayu('bingkai', '#8a5a34', '#5d3a20')
    def ubin(x, y, w): kubus((s - .06, s - .06, .3), (x, y, .15), _bahan(w), .06)
    ubin(-3.8, -1.0, 2); _angka('3', .95, (-3.8, -1.0, .306))
    for i in (0, 1):
        for j in (0, 1): ubin(.9 + s * i, -1.0 + s * j, 0); _angka('3', .95, (.9 + s * i, -1.0 + s * j, .306))
    for x, y, L in ((-3.8, -2.3, s), (1.9, -2.3, 2 * s)): kubus((L, .1, .1), (x, y, .05), k, .02); [kubus((.08, .36, .1), (x + t * L / 2, y, .05), k, .02) for t in (-1, 1)]
    _pensil((-6.0, .9, .12), (-3.6, 2.4, .12)); _meja_studio(); kamera((-.6, -8.6, 8.4), (-.6, .0, 0), 40); return dict(terang=.1)

# ---------- 5. dua cara membagi ----------
def m10e_kertas():
    """Dua lembar catatan: 1 dibagi akar 2, dan akar 2 dibagi 2."""
    for x, r, atas, bawah, w in ((-2.6, .07, '1', '√2', '#c8432b'), (2.3, -.05, '√2', '2', '#1f7a4d')):
        with Kumpul() as g:
            kubus((4.0, 4.4, .05), (0, 0, .03), mat('kertas', '#fffdf5', .9), .02); [kubus((3.6, .02, .004), (0, -1.9 + .42 * i, .057), mat('garis', '#c4d6ee', .9), 0) for i in range(10)]
            _angka(atas, 1.25, (0, .85, .062), '#24407c', huruf=TULIS); kubus((1.9, .06, .008), (0, .0, .062), mat('tinta', '#24407c', .8), 0); _angka(bawah, 1.25, (0, -.95, .062), w, huruf=TULIS)
        induk(g.isi, (x, .2, 0), (0, 0, r))
    _pensil((5.4, -2.0, .13), (5.9, 1.5, .13)); kubus((1.0, .6, .36), (-5.5, 1.6, .18), mat('penghapus putih', '#f3f3f1', .7), .1, (0, 0, .5)); _meja_studio('#c99a68', '#a3733f'); kamera((0, -8.4, 8.2), (0, .1, 0), 40); return dict(terang=.12)

# ---------- 6. menara keping ----------
def m10e_menara():
    """Tumpukan keping 1, 2, 4, 8, 16, dan 32."""
    random.seed(9)
    for i in range(6):
        for j in range(2 ** i): silinder(.72, .155, (-4.9 + 1.95 * i + random.uniform(-.03, .03), random.uniform(-.03, .03), .16 * j), mat(f'keping{i}{j % 2}', W[i], .35 if j % 2 else .42, lapis=.6), .03)
    _studio('#e8e4da', 6); kamera((-2.6, -13.4, 4.4), (.2, 0, 2.1), 38); return dict(terang=.1)

# ---------- 7. cawan bakteri, dan motor ----------
def m10e_cawan():
    """Empat cawan petri; bintik koloninya dua kali lipat dari cawan ke cawan."""
    random.seed(12); k = mat('kaca cawan', '#e9f3f8', .05, alfa=.3, lapis=1); a = mat('agar', '#e9c98a', .3, lapis=.5, sss=.1); b = mat('koloni', '#c8432b', .4, lapis=.6)
    for i, n in enumerate((6, 12, 24, 48)):
        x = -5.1 + 3.4 * i; silinder(1.42, .16, (x, 0, .06), a, .04); tanpa_bayang(wadah(1.52, .42, .05, k, (x, 0, 0))); P = []
        while len(P) < n:
            r, t = 1.24 * random.random() ** .5, random.uniform(0, 2 * pi); p = Vector((x + r * cos(t), r * sin(t), .23))
            if all((p - q).length > .24 for q in P): P.append(p); bola(random.uniform(.075, .1), p, b, (1, 1, .5), 20)
    _studio('#d3dfe6', 7); kamera((0, -10.6, 11.4), (0, .1, 0), 41); return dict(terang=.1)

# ---------- 8. dua bungkus yang isinya sama ----------
def m10e_kotak():
    """Kubus kecil: satu balok bertuliskan 8 dan tiga balok bertuliskan 2 di neraca yang seimbang."""
    k = mat('kuningan', '#cf9a3c', .28, logam=1); kubus((8.6, 2.6, .4), (0, 0, .2), kayu('alas neraca', '#7a4526', '#4a2714', 1), .08); antara((0, 0, .4), (0, 0, 1.9), .2, k); kubus((8.0, .3, .22), (0, 0, 1.95), k, .06); bola(.26, (0, 0, 2.12), k)
    for s in (-1, 1): antara((s * 3.6, 0, 1.95), (s * 3.6, 0, 2.3), .1, k); bubut([(0, 0), (1.75, .02), (1.95, .16), (1.9, .2), (1.72, .08), (0, .06)], k, (s * 3.6, 0, 2.3))
    kubus((1.5, 1.5, 1.5), (-3.6, 0, 3.12), _bahan(0), .1); teks('8', 1.0, (-3.6, -.76, 3.12), mat('putih', '#ffffff', .6), tebal=.004)
    for x, z in ((2.95, 2.86), (4.2, 2.86), (3.58, 3.88)): kubus((1.0, 1.0, 1.0), (x, 0, z), _bahan(2), .08); teks('2', .72, (x, -.51, z), mat('putih', '#ffffff', .6), tebal=.004)
    _studio('#e6e0f0', 7); kamera((-.8, -13.2, 5.2), (0, 0, 2.35), 41); return dict(terang=.1)

# ---------- 9. turnamen ----------
def m10e_turnamen():
    """Papan pertandingan sistem gugur: enam belas peserta menyusut sampai satu piala."""
    kubus((13.0, 5.6, .3), (0, 2.6, 2.9), mat('papan', '#24407c', .6), .1, (rad(80), 0, 0)); L = lambda x, v: (x, 2.35 - .985 * 0 + .174 * (v), 2.9 + .985 * v); g = mat('garis putih', '#f4f6fb', .6); K = [W[2], W[1], W[3], W[4]]
    X = [-5.7, -3.4, -1.2, 1.0]; Y = [[2.35 - 4.7 * (i + .5) / n for i in range(n)] for n in (16, 8, 4, 2)]
    for a in range(4):
        for i, y in enumerate(Y[a]):
            p = L(X[a], y); kubus((.95, .05, .2 + .05 * a), p, mat('nama' + K[a], K[a], .5), .02, (rad(-10), 0, 0)); u = Y[a + 1][i // 2] if a < 3 else 0; x1 = X[a + 1] - .48 if a < 3 else 2.6; xm = X[a] + .48 + (x1 - X[a] - .48) * .5; [antara(L(*p1), L(*p2), .022, g) for p1, p2 in (((X[a] + .48, y), (xm, y)), ((xm, y), (xm, u)))]
            if i % 2 == 0: antara(L(xm, u), L(x1, u), .022, g)
    e = mat('emas', '#e2ab2f', .2, logam=1); bubut([(0, 0), (.62, 0), (.62, .16), (.2, .3), (.13, .75), (.2, .95), (.72, 1.3), (.95, 1.95), (1.0, 2.5), (.93, 2.5), (.86, 1.95), (.64, 1.4), (0, 1.15)], e, (4.3, 1.1, .5), sudut=50); [pipa([(4.3 + s * .92, 1.1, 2.75), (4.3 + s * 1.55, 1.1, 2.75), (4.3 + s * 1.5, 1.1, 2.0), (4.3 + s * .72, 1.1, 1.75)], .07, e) for s in (-1, 1)]; silinder(.95, .5, (4.3, 1.1, 0), kayu('alas piala', '#5d3a20', '#3a2312'), .05)
    _studio('#dfe5f1', 8); kamera((.4, -12.2, 3.6), (0, 1.5, 2.65), 40); return dict(terang=.1)

# ---------- 10. mistar hitung ----------
def _skala(x0, y, z, L, arah, tinta, gerbang=10):
    """Skala logaritma 1-10 sepanjang L; arah 1: garisnya ke atas, -1: ke bawah."""
    v = 1.0
    while v < 10.001:
        k = round(v * 10); besar = k % 10 == 0; x = x0 + L * log10(v); h = .3 if besar else .2 if k % 5 == 0 else .12
        if v < 5 or k % 5 == 0 or besar: kubus((.022, h, .004), (x, y + arah * h / 2, z), tinta, 0)
        if besar: _angka(str(k // 10 if k < 100 else 1), .36, (x, y + arah * .5, z), '#26324a')
        v += .1
def m10e_mistar():
    """Mistar hitung kayu: lidahnya digeser sehingga angka 1-nya tepat di atas angka 2."""
    g = mat('gading', '#f4ecd6', .5, lapis=.4); t = mat('tinta skala', '#26324a', .8); k = kayu('mahoni', '#8c4f2c', '#5a2f18'); L = 10.4; x0 = -5.6
    with Kumpul() as r:
        kubus((12.4, 3.0, .3), (0, 0, .15), k, .06); [kubus((12.3, .85, .06), (0, y, .32), g, .02) for y in (1.03, -1.03)]; _skala(x0, -.62, .353, L, -1, t); [kubus((.08, 3.0, .34), (x, 0, .17), mat('kuningan', '#cf9a3c', .3, logam=1), .02) for x in (-6.2, 6.2)]
        d = L * log10(2); kubus((12.0, 1.1, .1), (d, 0, .33), g, .03); _skala(x0 + d, -.54, .383, L, 1, t)
        x = x0 + L * log10(6); o = kubus((1.3, 3.3, .07), (x, 0, .46), mat('kursor', '#dcebf5', .04, alfa=.22, lapis=1), .03); tanpa_bayang(o); kubus((.025, 3.2, .004), (x, 0, .5), mat('rambut', '#d9302c', .6), 0); [kubus((1.4, .18, .3), (x, s * 1.6, .33), mat('kuningan', '#cf9a3c', .3, logam=1), .04) for s in (-1, 1)]
    induk(r.isi, (-1.0, .1, 0), (0, 0, .03)); _meja_studio('#dcc39a', '#b9945f'); kamera((.2, -9.0, 9.8), (.4, .05, 0), 42); return dict(terang=.1)
def m10e_napier():
    """Meja tulis abad ke-17: buku tabel angka terbuka, pena bulu, tinta, dan lilin."""
    random.seed(5); p = mat('halaman', '#f2e6c8', .9, ragam=.12, gelap='#e2d0a4'); t = mat('tinta tua', '#3b3027', .8); z = lambda x: .22 + .3 * sin(pi * min(1, abs(x) / 3.1 * 1.05)) * (1 - .45 * abs(x) / 3.1)
    kubus((6.7, 4.7, .06), (0, 0, .02), mat('kulit buku', '#5a2d22', .6), .03)
    for s in (-1, 1):
        lembar(lambda u, v, s=s: (s * (.05 + 3.1 * u), (v - .5) * 4.4, z(.05 + 3.1 * u)), 30, 2, p, tebal=.02); kubus((3.15, 4.45, .2), (s * 1.6, 0, .1), mat('tumpukan', '#dccba0', .95), .03)
        for c in range(4):
            for b in range(15): x = s * (.55 + .68 * c); kubus((.42, .055, .006), (x, 1.7 - .235 * b, z(x) + .014), t, 0, (0, 0, 0))
        [kubus((.018, 3.8, .006), (s * (.89 + .68 * c), .05, z(s * (.89 + .68 * c)) + .014), t, 0) for c in range(3)]
    wadah(.45, .7, .08, mat('botol tinta', '#24304f', .1, lapis=1, alfa=.85), (4.5, 1.2, 0)); pipa([(4.5, 1.2, .5), (4.8, 1.4, 1.7), (5.4, 1.7, 3.0)], .035, mat('tangkai bulu', '#f2ead8', .6)); lembar(lambda u, v: (4.72 + .75 * u + .35 * (v - .5) * sin(pi * u) ** .6, 1.36 + .36 * u, 1.3 + 1.9 * u - .5 * (v - .5) * sin(pi * u) ** .6), 18, 6, mat('bulu', '#f8f4ea', .8), tebal=.01)
    silinder(.75, .12, (-4.9, 1.4, 0), mat('tatakan', '#cf9a3c', .3, logam=1), .04); antara((-4.9, 1.4, .1), (-4.9, 1.4, 1.6), .32, mat('lilin', '#f4ecd6', .5, sss=.4)); bola(.13, (-4.9, 1.4, 1.88), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); titik((-4.9, .9, 2.2), 160, '#ffb45a', .2)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#7a4d2c', '#4b2c17', .5, 'X', .5, .2), .05); langit([(-1, '#5a4a38'), (0, '#c9ad86'), (1, '#dfe4ee')], .35); lampu((5, -6, 9), 620, 3, '#ffe6c0', (0, 0, 0)); kamera((.2, -9.0, 6.4), (.1, .15, .25), 40); return dict(terang=.15)

def _meja_tua(kam, sasar, lensa=40):
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#7a4d2c', '#4b2c17', .5, 'X', .5, .2), .05); langit([(-1, '#5a4a38'), (0, '#c9ad86'), (1, '#dfe4ee')], .5); lampu((5, -6, 9), 700, 3, '#ffe6c0', (0, 0, 0)); lampu((-7, -3, 6), 260, 3, '#ffcf8f', (0, 0, 0)); kamera(kam, sasar, lensa)
def m10e_surat():
    """Surat terbuka dengan segel lilin merah, pena bulu, dan jam pasir."""
    random.seed(8); p = mat('perkamen', '#ecdcb4', .9, ragam=.15, gelap='#d9c08a'); t = mat('tinta tua', '#3b3027', .8); z = lambda x, y: .05 + .09 * abs(sin(1.25 * y + .6)) + .02 * x * x / 6
    lembar(lambda u, v: ((u - .5) * 5.2, (v - .5) * 5.0, z((u - .5) * 5.2, (v - .5) * 5.0)), 30, 60, p, (-1.2, .1, 0), (0, 0, .1), .02)
    with Kumpul() as g:
        for i in range(11):
            x = -2.1
            while x < (1.9 if i < 10 else -.4): w = random.uniform(.16, .5); y = 1.9 - .33 * i; pipa([(x + w * q / 5, y + .035 * (-1) ** q, z(x, y) + .025) for q in range(6)], .016, t, sisi=2); x += w + .13
    induk(g.isi, (-1.2, .1, 0), (0, 0, .1)); bubut([(0, 0), (.42, 0), (.5, .06), (.44, .13), (.3, .1), (0, .1)], mat('lilin segel', '#b3261e', .3, lapis=.6), (.75, -1.65, .1)); _angka('B', .42, (.75, -1.65, .215), '#7d1611')
    k = kaca('kaca jam'); e = kayu('kayu jam', '#8c4f2c', '#5a2f18'); x, y = 4.2, 1.0; [silinder(.85, .16, (x, y, q), e, .05) for q in (0, 2.9)]; [antara((x + .72 * cos(a), y + .72 * sin(a), .1), (x + .72 * cos(a), y + .72 * sin(a), 2.95), .06, e) for a in (.5, 2.6, 4.7)]; tanpa_bayang(bubut([(0, .18), (.5, .2), (.58, .7), (.3, 1.3), (.07, 1.53), (.3, 1.76), (.58, 2.36), (.5, 2.86), (0, 2.88)], k, (x, y, 0))); s = mat('pasir', '#d9a94e', .9); bubut([(0, .22), (.47, .22), (.5, .5), (0, .95)], s, (x, y, 0)); bubut([(0, 1.62), (.1, 1.64), (.42, 2.05), (0, 1.98)], s, (x, y, 0))
    pipa([(2.0, -1.9, .1), (2.9, -1.2, .35), (4.4, -.4, .6)], .035, mat('tangkai bulu', '#f2ead8', .6)); lembar(lambda u, v: (2.7 + 1.9 * u - .5 * (v - .5) * sin(pi * u) ** .6 * .6, -1.35 + 1.05 * u + .75 * (v - .5) * sin(pi * u) ** .6, .33 + .3 * u), 18, 6, mat('bulu', '#f8f4ea', .8), tebal=.01)
    _meja_tua((.2, -9.4, 6.8), (.4, .1, .5)); return dict(terang=.12)
def m10e_dua_mistar():
    """Dua mistar gading berskala logaritma yang disandingkan."""
    g = mat('gading tua', '#e9d9ae', .5, lapis=.4, ragam=.1, gelap='#d8c48f'); t = mat('tinta skala', '#33291f', .8); L = 9.4
    with Kumpul() as r:
        for x0, y, arah in ((-4.7, -.62, -1), (-4.7 + L * log10(2), .62, 1)): kubus((10.6, 1.2, .16), (x0 + L / 2, y, .08), g, .03); _skala(x0, .03 * arah + (0 if arah > 0 else 0), .162, L, arah, t); [silinder(.09, .02, (x0 + q, y + .25 * arah, .16), mat('paku', '#a87424', .3, logam=1), .005) for q in (-.35, L + .35)]
    induk(r.isi, (-1.2, .3, 0), (0, 0, .06)); silinder(.9, .12, (4.6, 3.1, 0), mat('tatakan', '#cf9a3c', .3, logam=1), .04); antara((4.6, 3.1, .1), (4.6, 3.1, 1.3), .3, mat('lilin', '#f4ecd6', .5, sss=.4)); bola(.12, (4.6, 3.1, 1.56), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); _meja_tua((.1, -8.2, 8.0), (.1, .45, 0), 40); return dict(terang=.12)

# ---------- 11. satu tombol ----------
def m10e_kalkulator():
    """Kalkulator besar dengan satu tombol log yang menonjol, di sebelah catatan."""
    with Kumpul() as g:
        kubus((3.9, 5.6, .5), (0, 0, .25), mat('badan', '#39435a', .45, lapis=.4), .22, seg=5); kubus((3.3, 1.25, .05), (0, 1.75, .51), mat('layar kalkulator', '#c6d8c3', .25, lapis=.8), .04); teks('log', .72, (-1.45, 1.75, .54), mat('lcd', '#26332b', .8), (0, 0, 0), .001, 'LEFT')
        for j in range(5):
            for i in range(4):
                log_ = (i, j) == (0, 0); w = '#e07a2a' if log_ else '#9fb0c9' if j == 0 or i == 3 else '#f1efe8'; h = .34 if log_ else .24; x, y = -1.2 + .8 * i, .55 - .72 * j; kubus((.66, .54, h), (x, y, .5 + h / 2 - .02), mat('tuts' + w, w, .5), .07)
                t = 'log' if log_ else [['', '(', ')', '÷'], ['7', '8', '9', '×'], ['4', '5', '6', '−'], ['1', '2', '3', '+'], ['0', ',', '%', '=']][j][i]; _angka(t, .3 if log_ else .32, (x, y, .49 + h), '#ffffff' if log_ else '#26324a')
    induk(g.isi, (-2.9, .1, 0), (0, 0, .12))
    with Kumpul() as g:
        kubus((4.6, 4.6, .05), (0, 0, .03), mat('kertas', '#fffdf5', .9), .02); [kubus((4.2, .02, .004), (0, -2.0 + .45 * i, .057), mat('garis', '#c4d6ee', .9), 0) for i in range(10)]; _angka('⁵log 60 = ?', .74, (0, .75, .062), '#24407c', huruf='C:/Windows/Fonts/segoeui.ttf')
    induk(g.isi, (2.9, .3, 0), (0, 0, -.07)); _pensil((1.6, -1.7, .14), (4.4, -.9, .14)); _meja_studio('#d9b98c', '#b48a58'); kamera((-.1, -9.0, 8.4), (-.1, .05, .1), 40); return dict(terang=.12)

# ---------- 12. dari asam ke basa ----------
def m10e_ph():
    """Lima gelas dari asam ke basa, dengan kertas pH di depannya."""
    P = [('#f6e27a', '#e0452c', '3'), ('#5a3520', '#ef8f2e', '5'), ('#a9d8ee', '#8fbf3f', '7'), ('#9fd3c2', '#2f9a86', '9'), ('#c3c9ee', '#3b55b5', '11')]; k = kaca_jernih()
    for i, (w, q, t) in enumerate(P):
        x = -5.2 + 2.6 * i; tanpa_bayang(wadah(.92, 2.0, .05, k, (x, 0, 0)), bubut([(0, .06), (.86, .06), (.86, 1.45), (0, 1.42)], mat('isi' + w, w, .08, lapis=.8), (x, 0, 0))); kubus((.6, 1.35, .03), (x, -1.9, .02), mat('kertas ph' + q, q, .8), .01); _angka(t, .62, (x, -1.8, .04))
    _studio('#dbe5ea', 7); kamera((0, -14.0, 7.4), (0, -.4, .6), 37); return dict(terang=.1)
def m10e_seismograf():
    """Seismograf: tabung kertas berputar dan jarum yang mencatat getaran."""
    random.seed(7); k = kayu('alas', '#6f452a', '#43271a'); b = mat('baja', '#c3c9d4', .25, logam=1); kubus((11, 4.2, .4), (0, 0, .2), k, .08); [kubus((.35, 1.6, 2.6), (x, .4, 1.6), b, .06) for x in (-4.6, 3.2)]; silinder(1.45, 7.0, (-4.2, .4, 1.95), mat('kertas gulung', '#fbf8ee', .85), .01, (0, pi / 2, 0)); antara((-4.9, .4, 1.95), (3.5, .4, 1.95), .12, b)
    R = 1.462; t = mat('tinta biru', '#24407c', .7); q = lambda x, s: (x, .4 - R * cos(s), 1.95 + R * sin(s))
    for j, s0 in enumerate((.98, .72, .2, -.06)): pipa([q(-4.0 + 6.6 * i / 120, s0 + .008 * sin(i * 1.7 + j)) for i in range(121)], .012, t, jenis='POLY', sisi=2)
    pipa([q(-4.0 + 6.6 * i / 520, .46 + .19 * exp(-max(0, (i - 190) / 85)) * (i > 190) * sin(i * 1.05) * random.uniform(.6, 1) + .006 * sin(i * .9)) for i in range(521)], .014, mat('tinta merah', '#c8372d', .7), jenis='POLY', sisi=2)
    antara((4.6, -.9, .4), (4.6, -.9, 3.2), .12, b); antara((4.6, -.9, 2.75), (2.75, -.98, 2.62), .05, b, .02); bola(.36, (4.95, -.9, 2.78), mat('beban', '#8a5bd1', .3, lapis=.7)); _studio('#e3e0d6', 7); kamera((1.6, -13.2, 5.0), (.35, 0, 1.6), 39); return dict(terang=.1)
