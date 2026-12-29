"""Matematika Kelas 9 bab 2, Bangun Ruang. Awalan r9s_ untuk pembuka dan cerita, r9_ untuk benda di alat dan diagram (1 satuan Blender = 10 satuan SVG)."""
from kit import *
from math import sqrt
from kit_sma import kaca_jernih, cairan
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import cincin, kapsul
from adegan_sampul8 import _padang, _meja, _angka
from adegan_gelombang8 import _cerah, _meja_tua, _terang
from adegan_campuran8 import _acak, _butiran, _gundukan, _uap
from adegan_kesebangunan import lempeng, lingkar
from adegan_usaha8 import _berdiri, _boneka
from adegan_peluang9 import _salin, _anak, _umbul, _dapur9

def _dinding9(w, y=7, z=9, garis=None):
    kubus((70, .3, 30), (0, y, z), mat('dinding ' + w, w, .95, benjol=.08, frek=6), 0)
    if garis: kubus((70, .2, .5), (0, y - .2, .25), mat('plint ' + garis, garis, .8), .03)

# ---------- 1. bola sepak dari 32 potongan ----------
def _panel_bola():
    """Titik ke-32 panel bola: 12 segi lima dan 20 segi enam (ikosahedron terpancung berjari-jari 1). Mengembalikan [(titik, pusat)]."""
    f = (1 + sqrt(5)) / 2; I = [Vector(p) for a in (-1, 1) for b in (-f, f) for p in ((0, a, b), (a, b, 0), (b, 0, a))]; dekat = lambda a, b: abs((a - b).length - 2) < .01; H = []
    def urut(P):
        c = sum(P, Vector()) / len(P); n = c.normalized(); u = (P[0] - c).normalized(); v = n.cross(u); return sorted(P, key=lambda p: math.atan2((p - c).dot(v), (p - c).dot(u)))
    for a in I: H.append(urut([(2 * a + b) / 3 for b in I if dekat(a, b)]))
    for i, a in enumerate(I):
        for j in range(i + 1, 12):
            for k in range(j + 1, 12):
                b, c = I[j], I[k]
                if dekat(a, b) and dekat(b, c) and dekat(a, c): H.append(urut([(2 * p + q) / 3 for p, q in ((a, b), (b, a), (b, c), (c, b), (a, c), (c, a))]))
    r = H[0][0].length; return [([p / r for p in P], sum(P, Vector()) / len(P) / r) for P in H]
def _kulit_bola(R, saring=None, tebal=0, gembung=.018, celah=.055):
    """Bola yang dijahit dari panel; saring(pusat) memilih panel yang sudah terpasang."""
    h, p = mat('kulit hitam', '#1f242f', .38, lapis=.35, benjol=.25, frek=40, jarak=.006), mat('kulit putih', '#f8f6ef', .38, lapis=.35, benjol=.25, frek=40, jarak=.006); g = []
    for P, c in _panel_bola():
        if saring and not saring(c): continue
        n = len(P)
        def fn(i, j, P=P, c=c, n=n): s = min(i, .99999) * n; k = int(s); B = P[k].lerp(P[(k + 1) % n], s - k); q = c.lerp(B, j); return tuple(q.normalized() * R * (1 + gembung - celah * j ** 9))
        g.append(lembar(fn, n * 8, 12, h if n == 5 else p, tebal=tebal))
    return g
def _panel_datar(n, sisi, pos, rot=0, miring=(0, 0)):
    """Potongan kulit yang belum dijahit: segi lima hitam atau segi enam putih, dengan lubang jarum di tepinya."""
    r = sisi / 2 / sin(pi / n); h, p = mat('kulit hitam', '#1f242f', .38, lapis=.35, benjol=.25, frek=40, jarak=.006), mat('kulit putih', '#f8f6ef', .38, lapis=.35, benjol=.25, frek=40, jarak=.006); P = [(r * cos(2 * pi * i / n + pi / 2), r * sin(2 * pi * i / n + pi / 2)) for i in range(n)]
    with Kumpul() as g:
        lempeng(P, .09, h if n == 5 else p, tumpul=.035); l = mat('lubang jarum', '#e8e2d0' if n == 5 else '#3a4152', .8)
        for i in range(n):
            a, b = P[i], P[(i + 1) % n]; [silinder(.011, .012, ((a[0] + (b[0] - a[0]) * t) * .90, (a[1] + (b[1] - a[1]) * t) * .90, .042), l, .002, seg=8) for t in [(k + .5) / 6 for k in range(6)]]
    return induk(g.isi, pos, (miring[0], miring[1], rot))
def r9s_bola_jahit():
    """Meja perajin bola: bola 32 panel yang sudah jadi, bola yang baru setengah dijahit, dan potongan kulit segi lima hitam dan segi enam putih yang belum dipasang. Ukuran potongannya sama dengan panel di bolanya."""
    R = 1.62; u = R / 2.478
    with Kumpul() as g: _kulit_bola(R)
    induk(g.isi, (-3.55, .55, R), (.30, .16, .5))
    with Kumpul() as g: _kulit_bola(R, lambda c: c.z < .12, .05)
    induk(g.isi, (3.75, 1.0, R - .06), (.0, .0, .35))
    # benang dan jarum di tepi bola yang belum selesai
    bn = mat('benang jahit', '#e8452f', .6); pipa([(2.55, -.12, 1.85), (2.2, -.7, 2.35), (1.6, -1.15, 2.1), (1.25, -1.5, 1.2), (1.45, -1.95, .35), (2.1, -2.3, .10), (3.0, -2.25, .09)], .022, bn); antara((3.0, -2.25, .10), (4.15, -1.95, .10), .03, mat('jarum', '#dfe4ec', .12, logam=1), .004)
    silinder(.33, .62, (5.95, -1.0, 0), kayu('kumparan', '#d9a566', '#a9743f', 1, 'Z'), .05); silinder(.27, .44, (5.95, -1.0, .09), bn, .04)
    # potongan yang masih lepas, sebesar panel di bolanya
    for n, x, y, a in ((6, -1.15, -1.55, .15), (5, .25, -2.15, .5), (6, -2.35, -2.45, .7), (5, -.95, -3.0, .1), (6, .55, -.55, .35), (6, -4.05, -2.15, .25), (5, 1.75, -3.05, .9), (6, 3.3, -3.15, .5), (5, -5.45, -2.35, .3)): _panel_datar(n, u, (x, y, .05), a)
    [_panel_datar(6, u, (-6.55 + .05 * i, -.55 + .04 * i, .05 + .095 * i), .2 + .35 * i) for i in range(6)]; [_panel_datar(5, u, (6.6 + .04 * i, .9 - .03 * i, .05 + .095 * i), .3 * i) for i in range(5)]
    _meja('#d3a06c', '#a8733f'); _dinding9('#5f9c97', 6.4)
    # rak berisi bola jadi di belakang
    kr = kayu('rak bola', '#b9783f', '#80502a', 1, 'X', .5, .2); kubus((21, 1.7, .18), (0, 5.4, 3.0), kr, .04); [kubus((.2, 1.4, .7), (x, 5.6, 2.6), kr, .03) for x in (-6.8, 0, 6.8)]
    with Kumpul() as g: _kulit_bola(.86)
    [_salin(g.isi, (x, 5.3, 3.96), (.3 * i, .5 * i, .8 * i)) for i, x in enumerate((-8.2, -6.1, -.95, 1.15, 6.3, 8.4))]; induk(g.isi, (0, 80, -20))
    kamera((.15, -12.6, 5.9), (.1, -.1, 1.62), 34); return dict(terang=.08)

# ---------- 2. empat kardus ----------
JARING = {'A': [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)], 'B': [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], 'C': [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (2, 2)], 'D': [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)]}
def _kardus_datar(K, pos, rot=0, u=1.0, huruf=None):
    """Kardus datar dari persegi-persegi K (kolom, baris) bersisi u, dengan garis lipatan di antaranya."""
    m, l, t = mat('kardus9', '#c99a62', .9, benjol=.25, frek=30, jarak=.008, ragam=.22, gelap='#b98850', frek2=2.2), mat('lipatan kardus', '#8d6235', .95), mat('huruf kardus', '#3a2a1c', .85); xs, ys = [c[0] for c in K], [c[1] for c in K]; ox, oy = (min(xs) + max(xs) + 1) / 2, (min(ys) + max(ys) + 1) / 2
    with Kumpul() as g:
        for x, y in K:
            kubus((u * .985, u * .985, .05), ((x + .5 - ox) * u, (y + .5 - oy) * u, .03), m, .012)
            if (x + 1, y) in K: kubus((.035, u * .96, .052), ((x + 1 - ox) * u, (y + .5 - oy) * u, .028), l, .005)
            if (x, y + 1) in K: kubus((u * .96, .035, .052), ((x + .5 - ox) * u, (y + 1 - oy) * u, .028), l, .005)
        if huruf: h, (hx, hy) = huruf; teks(h, .74 * u, ((hx + .5 - ox) * u, (hy + .5 - oy) * u, .058), t, (0, 0, 0), .002)
    return induk(g.isi, pos, (0, 0, rot))
def r9s_kardus():
    """Empat kardus datar A sampai D, masing-masing dari enam persegi yang sama besar, di meja. Di belakangnya ada kubus kardus yang sudah jadi, gunting, dan selotip."""
    U = 1.22; _kardus_datar(JARING['A'], (-4.45, 1.55, 0), .05, U, ('A', (1, 1))); _kardus_datar(JARING['B'], (3.75, 1.65, 0), -.06, U, ('B', (1, 1))); _kardus_datar(JARING['C'], (-3.55, -2.75, 0), -.04, U, ('C', (1, 1))); _kardus_datar(JARING['D'], (3.35, -2.7, 0), .04, U, ('D', (2, 0)))
    m = mat('kardus9', '#c99a62', .9, benjol=.25, frek=30, jarak=.008, ragam=.22, gelap='#b98850', frek2=2.2); kubus((U,) * 3, (-.35, 3.0, U / 2), m, .02, (0, 0, .5)); s = mat('selotip', '#efe0b4', .25, lapis=.6, alfa=.8); kubus((U * 1.01, .22, .012), (-.35, 3.0, U + .004), s, .002, (0, 0, .5))
    bubut([(.42, 0), (.62, 0), (.62, .30), (.42, .30), (.42, 0)], mat('gulungan selotip', '#e3c27a', .3, lapis=.6), (7.6, -.75, 0)); bubut([(.36, .01), (.42, .01), (.42, .29), (.36, .29), (.36, .01)], mat('inti selotip', '#b98a54', .8), (7.6, -.75, 0))
    from adegan_kesebangunan import _gunting
    with Kumpul() as g: [_gunting(i, '#e8452f', .16 * (1 if i == 0 else -1)) for i in (0, 1)]
    induk(g.isi, (-.15, -.35, .03), (0, 0, .35), .155)
    _meja('#7fb3aa', '#5f958c'); kubus((70, .3, 30), (0, 14, 9), mat('dinding kardus', '#86b4c9', .95), 0); kamera((0, -7.9, 13.4), (0, -.15, 0), 36); return dict(terang=.1)

# ---------- 3. kolam renang miring ----------
def _balok_miring(x0, x1, y0, y1, za, zb0, zb1, m, nama='air kolam9'):
    """Prisma trapesium: permukaannya mendatar di za, dasarnya miring dari zb0 (di x0) ke zb1 (di x1)."""
    v = [(x0, y0, zb0), (x1, y0, zb1), (x1, y0, za), (x0, y0, za), (x0, y1, zb0), (x1, y1, zb1), (x1, y1, za), (x0, y1, za)]
    return jala(nama, v, [(0, 1, 2, 3), (5, 4, 7, 6), (4, 0, 3, 7), (1, 5, 6, 2), (3, 2, 6, 7), (4, 5, 1, 0)], m, halus=False)
def _kolam9(L, W, a, b, muka=0, ubin=.8):
    """Kolam L x W yang dinding depannya dibuka: dalamnya a di kiri dan b di kanan, permukaan airnya di z = muka. Dinding depan di y = 0."""
    p, q, n = mat('ubin kolam', '#8fd6e8', .25, lapis=.5), mat('ubin kolam2', '#6cc3dc', .25, lapis=.5), mat('nat kolam', '#e9fbff', .7); x0, x1 = -L / 2, L / 2; dalam = lambda x: a + (b - a) * (x - x0) / L; k = round(L / ubin); u = L / k; w = round(W / ubin); v = W / w
    for i in range(k):   # lantai miring
        for j in range(w): c = x0 + (i + .5) * u; kubus((u - .045, v - .045, .05), (c, (j + .5) * v, muka - dalam(c) - .02), (p, q)[(i + j) % 2], .008, (0, math.atan2(b - a, L), 0))
    lembar(lambda i, j: (x0 + L * i, W * j, muka - dalam(x0 + L * i) - .035), 2, 2, n)
    for i in range(k):   # dinding belakang
        c = x0 + (i + .5) * u; d = dalam(c); h = math.ceil((d + .35) / ubin)
        for j in range(h): z = muka + .35 - (j + .5) * ubin; kubus((u - .045, .05, ubin - .045), (c, W + .02, z), (p, q)[(i + j) % 2], .008)
    kubus((L, .04, b + .5), (0, W + .06, muka + .35 - (b + .5) / 2), n, 0)
    for s, d in ((-1, a), (1, b)):
        for j in range(w):
            for i in range(math.ceil((d + .35) / ubin)): kubus((.05, v - .045, ubin - .045), (s * (L / 2 + .02), (j + .5) * v, muka + .35 - (i + .5) * ubin), (p, q)[(i + j) % 2], .008)
        kubus((.04, W, d + .5), (s * (L / 2 + .06), W / 2, muka + .35 - (d + .5) / 2), n, 0)
def r9s_kolam():
    """Kolam renang yang dinding depannya dibuka seperti akuarium: dangkal di kiri, makin dalam ke kanan. Dua anak berdiri di sisi yang dangkal, seorang lagi mengapung dengan pelampung di sisi yang dalam. Panjang 12 m, dalam 1 m dan 2 m; 1 m = 2,1 satuan."""
    M = 2.1; L, W, a, b = 12 * M, 3.4 * M, 1 * M, 2 * M; _kolam9(L, W, a, b)
    air = mat('air kolam jernih', '#35b4e6', .04, lapis=.6, alfa=.30); muka = mat('muka air kolam', '#5cc8f0', .03, lapis=1, alfa=.42, benjol=.35, frek=1.6, jarak=.05); o = _balok_miring(-L / 2, L / 2, .02, W, -.03, -a, -b, air); tanpa_bayang(o); o = lembar(lambda i, j: (-L / 2 + L * i, W * j, -.02 + .035 * noise.noise(Vector((i * 16, j * 7, 0)))), 160, 50, muka); tanpa_bayang(o)
    kubus((L, .05, .07), (0, 0, -.02), mat('garis air', '#e8fbff', .3, pijar=.3), .01)
    # lantai tepi kolam dan badan kolam yang terpotong
    lt = mat('lantai kolam', '#efe3cb', .85, benjol=.15, frek=14, ragam=.2, gelap='#dccdb0', frek2=1.4); kubus((L + 60, 30, .35), (0, W + 15.1, .20), lt, .04); [kubus((30, W + .6, .35), (s * (L / 2 + 15.1), W / 2, .20), lt, .04) for s in (-1, 1)]
    tn = mat('badan kolam', '#b9ae9c', .95, benjol=.3, frek=8, ragam=.3, gelap='#a3977f', frek2=1.2); P = [(-60, .02), (-L / 2, .02), (-L / 2, -a - .06), (L / 2, -b - .06), (L / 2, .02), (60, .02), (60, -14), (-60, -14)]
    from adegan_gelombang8 import _pelat
    _pelat(P, .30, .30, tn, .02); _pelat([(-L / 2 - .02, -a - .05), (L / 2 + .02, -b - .05), (L / 2 + .02, -b - .33), (-L / 2 - .02, -a - .33)], .02, .14, mat('beton kolam', '#f3efe6', .8), .02); [kubus((.28, .2, d + .45), (s * (L / 2 + .14), .04, .18 - (d + .45) / 2), mat('beton kolam', '#f3efe6', .8), .02) for s, d in ((-1, a + .1), (1, b + .1))]
    # anak-anak: 1,45 m = 3 satuan
    _berdiri(-10.4, 1.7, -a - .07, -.4, 1.06, baju='#f3c02e', celana='#e8452f', kulit='#c98d62', gaya='kuncir', lengan=.4, pandang=(-6, -8, 1), tangan=((-9.75, .75, .35), (-9.7, 2.6, .3))); _berdiri(-7.7, 2.7, -a - .30, pi + .5, 1.10, baju='#2f8fe0', celana='#33456e', kulit='#a86f48', rambut='#17130f', lengan=.4, pandang=(-10.4, 1.4, .8), tangan=((-8.6, 3.2, .25), (-8.35, 1.75, .35)))
    X, Y = 7.4, 2.7; bubut([(.62, 0), (.80, .06), (.92, .24), (.80, .42), (.62, .48), (.50, .24), (.62, 0)], mat('pelampung', '#ff7a2e', .4, lapis=.5), (X, Y, -.20)); [bubut([(.62, 0), (.805, .06), (.925, .24), (.805, .42), (.62, .485), (.50, .24), (.62, 0)], mat('pelampung putih', '#fffaf0', .4, lapis=.5), (X, Y, -.20), a0=k * pi / 2, a1=k * pi / 2 + .42, seg=8) for k in range(4)]
    _boneka((X, Y, -.55), ((X - .3, Y - .2, -1.95), (X + .35, Y + .25, -1.80)), ((X - .75, Y - .45, .30), (X + .7, Y - .45, .32)), hadap=-pi / 2 - .5, s=1.04, baju='#37a06b', celana='#2f4468', kulit='#c98d62', lengan=.4, pandang=(X - 5, Y - 9, 1.2), lutut=((.6, -.6, .2), (.6, -.6, .2)))
    # tangga besi, kursi santai, payung, pohon
    bs = mat('besi tangga', '#dfe6ee', .15, logam=1); [pipa([(x, W - .35, -2.4), (x, W - .30, .2), (x, W + .1, 1.25), (x, W + .7, 1.2), (x, W + .85, .35)], .07, bs, sisi=8) for x in (3.2, 4.3)]; [antara((3.2, W - .33, z), (4.3, W - .33, z), .055, bs) for z in (-.6, -1.2, -1.8)]
    for x in (-6.8, 9.8): silinder(.09, 4.4, (x, W + 3.0, .35), mat('tiang payung', '#fdfbf3', .5), .02); [bubut([(0, 1.0), (1.1, .72), (2.5, .02), (2.46, -.04), (1.0, .62), (0, .90)], mat('payung kolam%d' % (i % 2), ('#e8452f', '#fff7e6')[i % 2], .7), (x, W + 3.0, 4.35), a0=2 * pi * i / 10, a1=2 * pi * (i + 1) / 10, seg=8) for i in range(10)]
    _pagar = mat('pagar kolam', '#fdfbf3', .7); [kubus((.22, .1, 1.7), (-26 + .8 * i, W + 8, 1.2), _pagar, .03) for i in range(66)]; [kubus((54, .08, .14), (0, W + 8.05, z), _pagar, .02) for z in (.8, 1.6)]; [pohon(x, W + 13, .3, s) for x, s in ((-17, 2.6), (-9.5, 2.9), (-1.5, 2.5), (6.5, 3.0), (15, 2.7))]
    _cerah((.35, .72, -.62), 3.0); lampu((-4, -16, 6), 1500, 9, '#ffffff', (0, 0, -1.5)); kamera((-.2, -27.5, 7.0), (-.1, 1.2, .25), 38); return dict(terang=.12)

# ---------- 4. takaran limas ----------
def _limas_terbuka(s, t, m, tebal=.07):
    """Wadah limas persegi terbalik: puncaknya di bawah (0, 0, 0), mulutnya persegi bersisi s di ketinggian t."""
    a = s / 2; b = a - tebal; f = tebal * 2.2; v = [(0, 0, 0), (-a, -a, t), (a, -a, t), (a, a, t), (-a, a, t), (0, 0, f), (-b, -b, t), (b, -b, t), (b, b, t), (-b, b, t)]
    return jala('limas terbuka', v, [(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 6, 7), (5, 7, 8), (5, 8, 9), (5, 9, 6), (1, 2, 7, 6), (2, 3, 8, 7), (3, 4, 9, 8), (4, 1, 6, 9)], m, halus=False)
def _isi_limas(s, t, q, m, gunung=0):
    """Isi wadah limas sampai q kali tingginya."""
    a = s / 2 * q * .93; return jala('isi limas', [(0, 0, .16), (-a, -a, t * q), (a, -a, t * q), (a, a, t * q), (-a, a, t * q), (0, 0, t * q + gunung)], [(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5)], m, halus=False)
def _bingkai_kotak(X, y, S, r, tebal=.035):
    """Rusuk kotak bersisi S yang alasnya berpusat di (X, y, 0)."""
    a = S / 2 - .02; [antara((X + p[0] * a, y + p[1] * a, p[2] * S), (X + q[0] * a, y + q[1] * a, q[2] * S), tebal, r) for p, q in [((x, y_, 0), (x, y_, 1)) for x in (-1, 1) for y_ in (-1, 1)] + [((-1, y_, z), (1, y_, z)) for y_ in (-1, 1) for z in (.015, .99)] + [((x, -1, z), (x, 1, z)) for x in (-1, 1) for z in (.015, .99)]]
def r9s_takar_limas():
    """Anak memegang wadah limas penuh pasir biru, di sebelahnya kotak bening kosong yang alas dan tingginya sama. Di meja ada ember pasir dan sekop kecil."""
    S = 2.5; k = mat('akrilik bening', '#e4f6ff', .05, lapis=.6, alfa=.13); psr = mat('pasir biru', '#2f7fe0', .95, benjol=.9, frek=46, jarak=.02, ragam=.35, gelap='#2463b8', frek2=9); r = mat('rusuk akrilik', '#e6f6fd', .15, lapis=1)
    X = 3.05; Y = -.35; [tanpa_bayang(kubus(u, p, k, .01)) for u, p in (((S, .05, S), (X, Y - S / 2 + .03, S / 2)), ((S, .05, S), (X, Y + S / 2 - .03, S / 2)), ((.05, S, S), (X - S / 2 + .03, Y, S / 2)), ((.05, S, S), (X + S / 2 - .03, Y, S / 2)), ((S, S, .05), (X, Y, .03)))]; _bingkai_kotak(X, Y, S, r)
    P = (-.55, -.25, .32)
    with Kumpul() as g:
        tanpa_bayang(_limas_terbuka(S, S, k)); _isi_limas(S, S, .965, psr, .10); a = S / 2; [antara((0, 0, .02), (x * a, y * a, S), .035, r) for x in (-1, 1) for y in (-1, 1)]; [antara((-a, y * a, S), (a, y * a, S), .035, r) for y in (-1, 1)]; [antara((x * a, -a, S), (x * a, a, S), .035, r) for x in (-1, 1)]
    induk(g.isi, P, (0, .05, .10))
    _berdiri(-.75, 2.35, -1.95, -pi / 2 + .10, 2.45, baju='#f3c02e', celana='#33456e', kulit='#c98d62', gaya='kuncir', lengan=.5, pandang=(4.4, -5.5, 2.3), tangan=((-1.90, .15, 2.35), (.80, .25, 2.30)))
    E = (-4.55, .2); em = mat('ember merah', '#e8452f', .35, lapis=.5); bubut([(0, 0), (.95, 0), (1.25, 1.75), (1.36, 1.78), (1.36, 1.88), (1.20, 1.88), (.90, .08), (0, .08)], em, (*E, 0)); _gundukan(*E, 1.5, 1.16, .55, psr, .05, 4, 60); from adegan_campuran8 import _sekop
    _sekop((-2.5, -2.35, .5), (-4.0, -2.55, .16), 1.0); _gundukan(-4.35, -2.55, 0, .75, .30, psr, .08, 5, 50); _butiran([(-3.2 + _r.gauss(0, .9), -2.4 + _r.gauss(0, .45), .02, .02) for _r in [_acak(4)] for _ in range(120)], psr)
    kubus((1.7, 1.25, .16), (5.6, -1.9, .08), mat('buku ungu', '#7a4fc4', .6), .04, (0, 0, .15)); kubus((1.6, 1.15, .05), (5.6, -1.92, .185), mat('kertas buku9', '#fffdf6', .9), .02, (0, 0, .15)); antara((4.95, -2.35, .27), (6.35, -1.75, .27), .06, mat('pensil9', '#f3b62e', .4), seg=6)
    kubus((44, 9.2, .4), (0, -3.1, -.2), kayu('meja takar', '#e0b684', '#b98850', .5, 'X', .4, .25), .06); kubus((60, 30, .3), (0, 8, -4.6), mat('lantai kelas', '#d9c7a8', .8), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -7, 10), 1200, 3.5, '#fff0d8', (0, 0, 1)); lampu((8, -5, 7), 300, 5, '#dbe8ff', (0, 1, 1))
    _dinding9('#e9a57c', 7.6); kubus((6.0, .12, 3.4), (5.0, 7.4, 4.0), kayu('bingkai papan', '#b9783f', '#80502a', 1, 'X'), .06); kubus((5.6, .1, 3.0), (5.0, 7.32, 4.0), mat('papan hijau', '#2f6f5a', .85), .02)
    kr = mat('kapur', '#f4f7f0', .9); G = lambda p, q: antara((5.0 + p[0], 7.24, 4.0 + p[1]), (5.0 + q[0], 7.24, 4.0 + q[1]), .03, kr); [G(p, q) for p, q in (((-1.9, -1), (-.5, -1)), ((-.5, -1), (-.5, .4)), ((-.5, .4), (-1.9, .4)), ((-1.9, .4), (-1.9, -1)), ((-1.5, .9), (-.1, .9)), ((-.1, .9), (-.1, -.5)), ((-1.9, .4), (-1.5, .9)), ((-.5, .4), (-.1, .9)), ((-.5, -1), (-.1, -.5)), ((.7, -1), (1.9, -1)), ((1.9, -1), (1.4, .9)), ((.7, -1), (1.4, .9)), ((1.9, -1), (2.2, -.5)), ((2.2, -.5), (1.4, .9)))]
    kamera((.25, -12.8, 4.7), (.2, .2, 2.05), 36); return dict(terang=.1)

# ---------- 5. martabak ----------
def _batang(P, u, m, nama='meses'):
    """Banyak batang kecil rebah dalam satu jala. P: [(x, y, z, sudut)]; u = panjang, lebar, tebal."""
    v, f = [], []; l, w, h = (q / 2 for q in u)
    for x, y, z, a in P:
        c, s, i = cos(a), sin(a), len(v); v += [(x + c * p - s * q, y + s * p + c * q, z + k) for k in (-h, h) for p, q in ((-l, -w), (l, -w), (l, w), (-l, w))]
        f += [(i, i + 3, i + 2, i + 1), (i + 4, i + 5, i + 6, i + 7), (i, i + 1, i + 5, i + 4), (i + 1, i + 2, i + 6, i + 5), (i + 2, i + 3, i + 7, i + 6), (i + 3, i, i + 4, i + 7)]
    return jala(nama, v, f, m, halus=False)
def _martabak(r, pos=(0, 0, 0), benih=1, rot=(0, 0, 0)):
    """Martabak manis bundar berjari-jari r yang belum dilipat: tepinya renyah, atasnya bertabur meses, keju, dan kacang."""
    a = _acak(benih); t = .30; C = lambda n, q: [(d * cos(s), d * sin(s)) for d, s in ((q * sqrt(a.random()), a.uniform(0, 2 * pi)) for _ in range(int(n * r * r)))]; q = r - .20
    with Kumpul() as g:
        bubut([(0, 0), (r - .05, 0), (r, .06), (r, t + .02), (r - .04, t + .08), (r - .10, t + .06), (r - .14, t - .01), (0, t - .01)], mat('kulit martabak', '#d58a3c', .75, benjol=.5, frek=12, jarak=.02, ragam=.5, gelap='#a35a20', frek2=3), seg=120); silinder(r - .13, .02, (0, 0, t - .015), mat('adonan martabak', '#f4cd74', .6, benjol=1, frek=20, jarak=.03, ragam=.35, gelap='#dda248', frek2=5), .003, seg=96)
        _batang([(x, y, t + .02 + a.uniform(0, .05), a.uniform(0, pi)) for x, y in C(330, q)], (.14, .036, .036), mat('meses9', '#4a2413', .35, lapis=.4)); _butiran([(x, y, t + .06, a.uniform(.035, .065)) for x, y in C(38, q)], mat('kacang cincang', '#e0a45c', .6)); _batang([(x, y, t + .08 + a.uniform(0, .05), a.uniform(0, pi)) for x, y in C(85, q)], (.20, .030, .030), mat('keju parut', '#ffe27a', .5, sss=.1), 'keju')
    return induk(g.isi, pos, rot)
def _label_harga(isi, x, y, z=0, u=.42, rot=0, w='#fffdf4', warna_='#c4322a'):
    """Kartu harga berdiri di penyangga kecil."""
    with Kumpul() as g: L = u * (.62 * len(isi) + .55); kubus((L, .05, u * 1.75), (0, 0, u * .98), mat('kartu harga', w, .7), .03, (-.16, 0, 0)); teks(isi, u, (0, -.045, u * .98), mat('angka harga' + warna_, warna_, .7), (pi / 2 - .16, 0, 0), .006); kubus((L * .7, .30, .08), (0, .05, .04), mat('kaki kartu', '#8a5a34', .6), .02)
    return induk(g.isi, (x, y, z), (0, 0, rot))
def _malam9(x0=-13, x1=13, y=9, benih=5):
    """Latar pasar malam: langit gelap, untaian lampu, dan bola cahaya kabur di kejauhan."""
    langit([(-1, '#1b2038'), (0, '#3a4474'), (1, '#141a35')], .55, ([(-1, '#1b2038'), (0, '#39427a'), (.2, '#222a55'), (1, '#10142c')], 1)); a = _acak(benih); W = ('#ffb54a', '#ff7a5a', '#ffe08a', '#7ad0ff', '#ff9ad0')
    for i in range(46): c = W[i % 5]; bola(a.uniform(.18, .50), (a.uniform(-24, 24), a.uniform(20, 30), a.uniform(-7, 2.4)), pijar('cahaya malam' + c, campur(c, '#1b2038', .35), 1.3), seg=20)
    P = [(x0 + (x1 - x0) * i / 60, y, 3.75 - .95 * abs(sin(pi * i / 60 * 4))) for i in range(61)]; pipa(P, .03, mat('kabel lampu', '#20222c', .7), sisi=4)
    for i in range(2, 60, 4): x, _, z = P[i]; bola(.15, (x, y, z - .19), pijar('bohlam9', '#ffd48a', 9), seg=16); silinder(.07, .12, (x, y, z - .10), mat('kabel lampu', '#20222c', .7), .01, seg=12)
def r9s_martabak():
    """Lapak martabak manis di malam hari: satu martabak besar (garis tengah 30 cm) dan dua martabak kecil (garis tengah 20 cm) yang harganya sama. 10 cm = 1,25 satuan."""
    k = .125; kubus((44, 7.6, .4), (0, -.9, -.2), kayu('meja martabak', '#b9793f', '#7c4a24', .5, 'X', .35, .35), .08); kt = mat('kertas nasi', '#fbf6e9', .8, benjol=.1, frek=9)
    lembar(lambda i, j: (-3.45 + 4.6 * (i - .5), -.25 + 4.5 * (j - .5), .02 + .03 * noise.noise(Vector((i * 5, j * 5, 1)))), 40, 40, kt, tebal=.01); lembar(lambda i, j: (3.0 + 6.2 * (i - .5), -.25 + 3.5 * (j - .5), .02 + .03 * noise.noise(Vector((i * 6, j * 4, 5)))), 40, 40, kt, tebal=.01)
    _martabak(15 * k, (-3.45, -.25, .06), 1); _martabak(10 * k, (1.60, -.25, .06), 2); _martabak(10 * k, (4.40, -.25, .06), 3); _label_harga('Rp40.000', -3.45, -3.25, 0, .46); _label_harga('Rp40.000', 3.0, -3.25, 0, .46)
    _berdiri(-.15, 3.9, -2.30, -pi / 2 + .04, 2.3, baju='#e8452f', celana='#33456e', kulit='#b98055', lengan=.5, pandang=(-2.8, -6.5, 1.9), tangan=((-1.45, 2.25, .16), (1.25, 2.30, .16)))
    # stoples meses, balok keju, dan mangkuk kacang di belakang
    kc = kaca_jernih('stoples9', '#a9cfdc', 1, .03, 2.0)
    for x, w in ((-7.0, '#4a2413'), (-5.7, '#e0a45c')): tanpa_bayang(bubut([(0, 0), (.55, 0), (.58, .06), (.58, 1.2), (.48, 1.34), (.44, 1.34), (.54, 1.18), (.54, .08), (0, .06)], kc, (x, 2.15, 0))); silinder(.52, .95, (x, 2.15, .07), mat('isi stoples' + w, w, .7, benjol=1, frek=26, jarak=.03), .05); silinder(.50, .16, (x, 2.15, 1.34), mat('tutup stoples9', '#e8452f', .4, lapis=.4), .04)
    kubus((1.7, .85, .8), (6.4, 2.25, .4), mat('keju balok', '#ffcf4a', .45, sss=.15), .06, (0, 0, .2)); silinder(.42, 1.25, (7.9, 2.0, 0), mat('kaleng susu', '#e9eef6', .3, logam=.6), .03); silinder(.43, .6, (7.9, 2.0, .32), mat('label susu', '#2f6fd0', .5), .02)
    _malam9(); kubus((60, .3, 1.2), (0, 6.6, -.9), mat('pagar malam', '#2c3357', .8), .05); lampu((-3.5, -4.5, 9), 900, 2.6, '#ffdca6', (-1, 0, 0)); lampu((5, -3.5, 8), 620, 2.4, '#ffd59a', (2, 0, 0)); lampu((0, 8, 7), 500, 4, '#8fb0ff', (0, 3, 3)); kamera((0, -12.6, 6.5), (0, .15, 1.12), 33); return dict(terang=.2)

# ---------- 6. kertas digulung ----------
def _gulungan(r, t, pos, w, rot=0):
    """Kertas yang digulung menjadi tabung terbuka, tepinya bertumpuk sedikit dan direkat selotip."""
    m = mat('kertas gulung' + w, w, .75, benjol=.06, frek=10); s = mat('selotip', '#efe0b4', .25, lapis=.6, alfa=.8)
    with Kumpul() as g:
        lembar(lambda i, j: ((r + .022 * i) * cos(2 * pi * 1.03 * i), (r + .022 * i) * sin(2 * pi * 1.03 * i), t * j), 160, 4, m, tebal=.012)
        for z in (.14, .5, .86): lembar(lambda i, j, z=z: ((r + .034) * cos(.19 + .55 * (i - .5) * .5 / r), (r + .034) * sin(.19 + .55 * (i - .5) * .5 / r), t * z + .16 * (j - .5)), 10, 2, s)
    return induk(g.isi, pos, (0, 0, rot))
def r9s_gulung_kertas():
    """Dua lembar kertas yang sama besar digulung menjadi tabung: yang biru tinggi dan ramping, yang jingga pendek dan gemuk. Selembar lagi masih datar, dan semangkuk beras siap dituang. 21 cm = 2,8 satuan."""
    k = 1 / 7.5; _dapur9(); _gulungan(21 / 2 / pi * k, 29.7 * k, (-3.9, -.2, .06), '#4a9be8', -1.9); _gulungan(29.7 / 2 / pi * k, 21 * k, (-1.35, -.2, .06), '#ff9a3d', -1.8); pr = mat('baki', '#fdf9ef', .3, lapis=.6); [silinder(q, .06, (x, -.2, 0), pr, .025) for x, q in ((-3.9, .95), (-1.35, 1.05))]
    lembar(lambda i, j: (3.35 + 29.7 * k * (i - .5), -2.10 + 21 * k * (j - .5), .02 + .16 * max(0, i - .82) ** 1.4), 40, 6, mat('kertas datar9', '#fff3a8', .8), rot=(0, 0, 0), tebal=.008); pg = mat('penggaris9', '#e8452f', .35, lapis=.4); kubus((30 * k + .16, .36, .05), (3.35, -3.80, .03), pg, .012); [kubus((.018, .20 if i % 5 == 0 else .11, .006), (3.35 + (i - 15) * k, -3.68 - (.0 if i % 5 == 0 else -.045), .058), mat('garis penggaris', '#fffaf0', .7), .001) for i in range(31)]
    # mangkuk beras dan gelas takar
    B = (3.35, 1.15); bubut([(0, 0), (.62, 0), (.66, .10), (1.18, .62), (1.38, 1.12), (1.34, 1.16), (1.10, .70), (.55, .20), (0, .18)], mat('mangkuk beras', '#2f8f86', .25, lapis=.7), (*B, 0)); _gundukan(*B, 1.0, 1.24, .48, _beras9(), .03, 5, 60, 1.6); a = _acak(4); _butiran([(B[0] + d * cos(q), B[1] + d * sin(q), 1.02 + .46 * (1 - (d / 1.24) ** 1.6) + .02, .055) for d, q in ((1.2 * sqrt(a.random()), a.uniform(0, 6.28)) for _ in range(900))] + [(B[0] - 1.9 + a.gauss(0, .5), B[1] - 1.3 + a.gauss(0, .3), .03, .05) for _ in range(46)], _beras9(), skala=(1, .36, .36))
    _berdiri(.85, 3.35, -1.95, -pi / 2 - .16, 2.4, baju='#2f8fe0', celana='#33456e', kulit='#a86f48', rambut='#17130f', lengan=.45, pandang=(-2.9, -2.4, 2.2), tangan=((-.35, 1.75, .12), (1.65, 1.5, 1.42)))
    kamera((.1, -13.4, 5.9), (.1, 0, 1.50), 33); return dict(terang=.08)
def _beras9(): return mat('beras', '#f6efdc', .38, sss=.12, ragam=.25, gelap='#e6d6b0', frek=.8)

# ---------- 7. contong kacang ----------
def _kertas_juring(R, sudut, pos, putar, w, benih=1, baris=.21):
    """Kertas bekas berbentuk juring berjari-jari R; tulisannya hanya garis-garis pendek yang tidak terbaca."""
    a = rad(sudut); n = max(12, int(sudut / 4)); P = [(0, 0)] + [(R * cos(a * i / n), R * sin(a * i / n)) for i in range(n + 1)]; r = _acak(benih); D = lambda x, y: hypot_(x, y) < R - .12 and .10 / max(.2, hypot_(x, y)) < math.atan2(y, x) % (2 * pi) < a - .10 / max(.2, hypot_(x, y))
    with Kumpul() as g:
        lempeng(P, .024, mat('kertas juring' + w, w, .85), (0, 0, .012), tumpul=.004); T = []; y = -R + .25
        while y < R:
            x = -R
            while x < R:
                l = r.uniform(.14, .46)
                if all(D(x + l * q, y) for q in (0, .5, 1)): T.append((x + l / 2, y, l))
                x += l + .07
            y += baris
        for x, y, l in T: kubus((l, .045, .004), (x, y, .026), mat('huruf kabur', '#8d8371', .9), .001)
    return induk(g.isi, pos, (0, 0, putar))
hypot_ = math.hypot
def _kacang_tanah(n, letak, s=1, benih=2):
    """n kacang tanah berkulit; letak(i) memberi titiknya."""
    a = _acak(benih); m = mat('kulit kacang', '#d3a263', .85, benjol=.8, frek=16, jarak=.02, ragam=.35, gelap='#b17f43', frek2=3); o = bubut([(0, -.30), (.09, -.28), (.145, -.19), (.13, -.08), (.105, 0), (.125, .09), (.14, .19), (.09, .28), (0, .30)], m, seg=14, sudut=60); L = [o]
    for i in range(n): c = o if i == 0 else o.copy(); (kol.objects.link(c) if i else None); c.location = letak(i); c.rotation_euler = (a.uniform(1.1, 2.0), a.uniform(-.5, .5), a.uniform(0, 6.28)); c.scale = (s * a.uniform(.85, 1.15),) * 3; L.append(c)
    return L
def _contong(R, sudut, pos, w, rot=(0, 0, 0)):
    """Kerucut kertas dengan puncak di pos, dari juring berjari-jari R bersudut `sudut`."""
    r = R * sudut / 360; t = sqrt(R * R - r * r); m = mat('contong' + w, w, .8, benjol=.05, frek=12)
    with Kumpul() as g: lembar(lambda i, j: ((r + .03 * i) * (.01 + .99 * j) * cos(2 * pi * 1.05 * i), (r + .03 * i) * (.01 + .99 * j) * sin(2 * pi * 1.05 * i), t * (.01 + .99 * j)), 96, 12, m, tebal=.014)
    return induk(g.isi, pos, rot), r, t
def r9s_contong():
    """Gerobak kacang rebus. Di meja ada dua kertas bekas berjari-jari sama yang belum digulung: setengah lingkaran dan tiga perempat lingkaran. Satu contong kecil yang sudah terisi berdiri di gelas. 10 cm = 1,05 satuan."""
    R = 2.1; kubus((44, 7.8, .4), (0, -1.0, -.2), kayu('meja gerobak9', '#4f9fb0', '#3a7f90', .5, 'X', .4, .3), .08); _kertas_juring(R, 180, (-3.75, -2.75, 0), .03, '#fbeec9', 1); _kertas_juring(R, 270, (1.05, -1.55, 0), .80, '#ffd9c2', 2)
    # tampah berisi kacang rebus yang mengepul
    T = (-5.0, 1.75); kp = kayu('tampah', '#d9b06a', '#a9803f', 2.2, 'X', .8, 0); silinder(1.95, .10, (*T, 0), kp, .03); bubut([(1.80, .06), (1.98, .06), (2.06, .42), (1.94, .42), (1.80, .06)], kp, (*T, 0)); _gundukan(*T, .10, 1.72, .92, mat('dasar kacang', '#b9864a', .9, benjol=1, frek=9), .04, 4, 50, 1.4); a = _acak(6)
    def L(i): d = 1.70 * sqrt(a.random()); q = a.uniform(0, 6.28); return T[0] + d * cos(q), T[1] + d * sin(q), .16 + .92 * max(0, 1 - (d / 1.72) ** 1.4)
    _kacang_tanah(330, L, .95); _uap(T[0], T[1] + .1, 1.2, 2.6, 2.6, .5, 3)
    # contong kecil di gelas
    G = (5.55, .55); tanpa_bayang(bubut([(0, 0), (.50, 0), (.56, 1.0), (.52, 1.0), (.46, .06), (0, .06)], kaca_jernih('gelas contong', '#a9cfdc', 1, .03, 2.0), (*G, 0))); _, r, t = _contong(1.75, 150, (*G, .10), '#fbeec9'); b = _acak(8); _kacang_tanah(26, lambda i: (G[0] + r * .72 * sqrt(b.random()) * cos(i * 2.4), G[1] + r * .72 * sqrt(b.random()) * sin(i * 2.4), .10 + t * .97 + b.uniform(0, .20)), .80, 9)
    _berdiri(.35, 3.6, -2.65, -pi / 2 - .02, 2.35, baju='#37a06b', celana='#33456e', kulit='#c08a5c', lengan=.5, gaya='sanggul', pandang=(.4, -9, 1.9), tangan=((-.95, 2.15, .16), (1.75, 2.15, .16)))
    # tiang dan atap gerobak, taman di belakang
    tk = kayu('tiang gerobak', '#c98d52', '#8a5a30', .8, 'Z', .5, .2); [kubus((.26, .26, 9), (x, 2.6, 3.4), tk, .04) for x in (-7.7, 7.7)]; _umbul(-7.7, 7.7, 2.55, 6.1, 16, .5, ('#e8452f', '#fff7e6')); _padang('#8dbb66', '#6fa04f', -4.0); [pohon(x, y, -3.6, s) for x, y, s in ((-13, 17, 2.7), (-5.5, 20, 3.0), (3.2, 19, 2.8), (11.5, 17, 2.7), (19, 21, 3.1), (-20, 20, 3.0))]; kubus((90, 3.0, .1), (0, 11.5, -3.86), mat('jalan taman', '#dccba6', .95), 0)
    _cerah((.45, .62, -.70), 2.9); lampu((-5, -8, 8), 700, 4, '#fff0d8', (0, 0, 1)); kamera((.05, -12.9, 6.6), (.05, .1, 1.10), 33); return dict(terang=.1)

# ---------- 8. kulit jeruk ----------
def _mosaik(R, isi=1.0, u=.30, benih=3, z=0, m=None, tebal=.07):
    """Lingkaran berjari-jari R yang ditutupi sobekan kulit jeruk. isi = bagian yang sudah tertutup, dihitung dari bawah."""
    a = _acak(benih); n = int(R / u) + 2; G = {(i, j): ((i + a.uniform(-.24, .24)) * u, (j + a.uniform(-.24, .24)) * u) for i in range(-n, n + 1) for j in range(-n, n + 1)}; v, f = [], []; K = []
    def jepit(p): d = hypot_(*p); return p if d <= R else (p[0] * R / d, p[1] * R / d)
    for i in range(-n, n):
        for j in range(-n, n):
            P = [G[q] for q in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]
            if sum(hypot_(*p) < R for p in P) < 2 or (j + .5) * u > R * (2 * isi - 1): continue
            K.append([jepit(p) for p in P])
    for P in K:
        cx, cy = sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4; h = tebal * a.uniform(.8, 1.2); q = len(v)
        for k, zz in ((.94, 0), (.94, h * .62), (.76, h)): v += [(cx + (x - cx) * k, cy + (y - cy) * k, z + zz) for x, y in P]
        f += [(q + 3, q + 2, q + 1, q), (q + 8, q + 9, q + 10, q + 11)] + [(q + 4 * l + k, q + 4 * l + (k + 1) % 4, q + 4 * l + 4 + (k + 1) % 4, q + 4 * l + 4 + k) for l in (0, 1) for k in range(4)]
    return jala('mosaik jeruk', v, f, m or mat('kulit jeruk7', '#f28a1a', .40, lapis=.4, benjol=.35, frek=30, jarak=.012, sss=.15), sudut=30)
def r9s_jeruk():
    """Sebuah jeruk setengah terkupas. Di kertas ada enam lingkaran yang dijiplak dari jeruk itu, jadi jari-jarinya sama; lingkaran pertama sedang ditutupi sobekan kulitnya."""
    from adegan_zat7 import _jeruk_utuh, _jeruk_kupas, _kulit_jeruk
    R = 1.22; X, Y = -1.75, -.95; kt = mat('kertas gambar9', '#fffdf6', .85); lembar(lambda i, j: (X + 8.9 * (i - .5), Y + 5.9 * (j - .5), .015 + .10 * max(0, i - .9) ** 1.2), 40, 8, kt, tebal=.012); sp = mat('spidol', '#2f62d9', .6)
    for i, (x, y) in enumerate((X + (c - 1) * 2.85, Y + s * 1.42) for s in (1, -1) for c in range(3)):
        bubut([(R + .035, 0), (R + .035, .012), (R - .035, .012), (R - .035, 0), (R + .035, 0)], sp, (x, y, .024), seg=96)
        if i == 0: induk([_mosaik(R - .05, .66, .33)], (x, y, .03))
    # jeruk yang sedang dikupas, jeruk utuh, sobekan kulit di sekitarnya
    J = (5.1, .9, R * .92); _jeruk_kupas(J, R * .97, (.12, .16, .2)); [_kulit_jeruk(J, R * 1.0, a0, a1, (pi - .25, .10, .3), i) for i, (a0, a1) in enumerate(((0, 1.5), (1.62, 3.1), (3.25, 4.7), (4.85, 6.15)))]; _jeruk_utuh((3.45, 3.6, R * .94), R, (.2, .1, 0)); _jeruk_utuh((6.6, 3.9, R * .94), R, (.1, -.3, 1))
    a = _acak(5); k, d = mat('kulit jeruk7', '#f28a1a', .40, lapis=.4, benjol=.35, frek=30, jarak=.012, sss=.15), mat('dalam kulit jeruk7', '#fdf0d6', .9, benjol=.3, frek=18)
    for i, (x, y) in enumerate(((3.6, -1.6), (4.4, -2.5), (5.3, -1.5), (6.2, -2.4), (6.9, -1.2), (5.2, -3.3), (3.9, -3.4))): w = a.uniform(.26, .42); h = a.uniform(.22, .34); q = a.uniform(0, 6); [lembar(lambda i, j, e=e: ((2 * i - 1) * w * (1 - .25 * (2 * j - 1) ** 2), (2 * j - 1) * h * (1 - .3 * (2 * i - 1) ** 2), .16 - .13 * ((2 * i - 1) ** 2 + (2 * j - 1) ** 2) - e), 12, 12, m, (x, y, .10), (0, 0, q)) for e, m in ((0, k), (.03, d))]
    antara((-1.4, -4.55, .16), (1.5, -4.25, .16), .13, sp, .13, tumpul=.03); antara((1.5, -4.25, .16), (2.3, -4.17, .16), .15, mat('tutup spidol', '#1f3f94', .4, lapis=.4), tumpul=.03)
    _meja('#cfa27a', '#a87a50'); kubus((70, .3, 30), (0, 13, 9), mat('dinding jeruk', '#8fbfa6', .95), 0); kamera((.35, -9.9, 9.2), (.35, -.30, .2), 31.5); return dict(terang=.1)

# ---------- 9. briket berlubang ----------
def _bara9(x, y, z, s, benih, z0, z1, m=None):
    a = _acak(benih)
    if m is None: m = lapisan('bara briket', [(0, '#ff5a12'), (.35, '#e0420c'), (.62, '#5a2a22'), (1, '#8d8580')], z0, z1, .12, 2.2, .95, .8); p = m.node_tree.nodes.get('Principled BSDF'); w = p.inputs['Base Color'].links[0].from_socket; m.node_tree.links.new(w, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.6
    kubus((.62 * s * a.uniform(.8, 1.2), .55 * s * a.uniform(.8, 1.2), .46 * s * a.uniform(.8, 1.1)), (x, y, z), m, .1 * s, (a.uniform(-.5, .5), a.uniform(-.5, .5), a.uniform(0, 3))); return m
def _briket(u, r, pos, rot=0):
    """Briket kubus berusuk u; r > 0 berlubang bundar dari atas sampai bawah."""
    m = mat('briket9', '#46474f', .78, benjol=.55, frek=16, jarak=.02, ragam=.4, gelap='#33343b', frek2=4); h = u / 2; P = [(-h, -h), (h, -h), (h, h), (-h, h)]
    with Kumpul() as g:
        lempeng(P, u, m, (0, 0, h), lubang=(lingkar(0, 0, r, n=64),) if r else (), tumpul=.05)
        if r: bubut([(r + .005, .02), (r + .005, u - .02)], mat('dalam briket', '#2b2c32', .9, benjol=.5, frek=16), seg=64, tutup=False)
    return induk(g.isi, pos, (0, 0, rot))
def r9s_briket():
    """Dua briket arang berbentuk kubus berusuk 5 cm di teras: satu padat, satu berlubang bundar dari atas sampai bawah. Di belakangnya anglo tanah liat dengan bara menyala. 1 cm = 0,5 satuan."""
    u = 2.5; _briket(u, 0, (-2.75, -1.75, 0), .42); _briket(u, .5, (1.35, -1.85, 0), .36); A = (4.35, 3.1); tl = mat('tanah liat anglo', '#c8683c', .85, benjol=.35, frek=9, ragam=.3, gelap='#a34f2b', frek2=2); s = 1.55
    bubut([(r * s, z * s) for r, z in ((0, 0), (1.15, 0), (1.25, .12), (1.12, .30), (1.18, .75), (1.62, 1.45), (1.78, 1.60), (1.70, 1.72), (1.50, 1.62), (1.05, 1.12), (0, 1.05))], tl, (*A, 0), seg=96); [kubus((.62, .5, .5), (A[0] + 1.55 * s * cos(q), A[1] + 1.55 * s * sin(q), 1.78 * s), tl, .12, (0, 0, q)) for q in (.5, 2.6, 4.7)]
    kubus((1.35, .5, .85), (A[0] - .35, A[1] - 1.72 * s * .70, .62), mat('mulut anglo', '#2a1712', .95), .25, (0, 0, -.10)); a = _acak(3); m = None
    for i in range(54): d = 2.05 * sqrt(a.random()); q = a.uniform(0, 6.28); m = _bara9(A[0] + d * cos(q), A[1] + d * sin(q), 2.05 + .42 * (1 - d / 2.3) + a.uniform(-.1, .12), 1.05, i, 1.85, 2.75, m)
    [titik((A[0] + x, A[1] + y, 3.15), 90, '#ff6a24', .4) for x, y in ((-.8, -.4), (.8, 0), (0, .8))]; a = _acak(9); [bola(.045, (A[0] + a.uniform(-1.4, 1.4), A[1] + a.uniform(-.6, .6), 3.0 + a.uniform(0, 1.9)), pijar('percik9', '#ffb04a', 12), seg=8) for _ in range(16)]
    # penjepit besi, tumpukan briket kecil, dan kantong
    b = mat('besi jepit', '#8d95a3', .3, logam=1); [antara((-6.9, -1.95 + q, .10), (-4.9, -3.05 + q * .3, .10), .07, b) for q in (0, .55)]; bola(.12, (-6.9, -1.67, .10), b, (1, 2.8, 1)); [_briket(1.0, .2, p, q) for p, q in (((-6.6, 2.3, 0), .2), ((-5.4, 2.5, 0), -.3), ((-6.0, 3.6, 0), .5), ((-4.7, 3.7, 0), .1), ((-5.9, 2.7, 1.0), .7), ((-5.2, 3.5, 1.0), -.2))]
    lt = kayu('lantai teras', '#c79a6a', '#96683f', .5, 'X', .5, .2); [kubus((44, 1.18, .3), (0, -9 + 1.24 * i, -.15), lt, .03) for i in range(15)]; kubus((60, .3, 1.4), (0, 9.6, .3), mat('tembok teras', '#efe3cf', .9), .05); _padang('#7fae5c', '#5f9446', -1.2); [pohon(x, 19, -1, s) for x, s in ((-12, 2.5), (-3.5, 2.8), (6.5, 2.6), (15, 2.8))]
    langit([(-1, '#8a9a78'), (0, '#ffe9cc'), (.2, '#cfe0f2'), (1, '#7fa6d6')], .55); matahari((.55, .6, -.62), 2.5, '#ffe0b0', 3); lampu((-7, -8, 7), 800, 3.5, '#fff0d8', (-1, -1, 1)); kamera((-.05, -12.8, 6.6), (-.05, .1, 1.22), 34.5); return dict(terang=.12)

# ---------- 10. dua semangka ----------
def r9s_semangka():
    """Lapak buah: semangka besar yang garis tengahnya tepat dua kali semangka kecil. Harga yang kecil Rp12.000, harga yang besar masih tanda tanya. Seorang anak memperhatikan."""
    from adegan_rasional7 import _semangka_utuh
    Rb = 2.0; J = mat('jerami9', '#e6c66a', .9)
    def cincin_jerami(x, y, r): a = _acak(int(r * 10)); [antara((x + (r + a.uniform(-.2, .2)) * cos(q), y + (r + a.uniform(-.2, .2)) * sin(q), a.uniform(.04, .30)), (x + (r + a.uniform(-.2, .2)) * cos(q + .55), y + (r + a.uniform(-.2, .2)) * sin(q + .55), a.uniform(.04, .30)), .03, J, seg=5) for q in (2 * pi * i / 90 for i in range(90))]
    cincin_jerami(-2.6, .1, 1.35); cincin_jerami(2.75, .1, .72)
    with Kumpul() as g: _semangka_utuh(Rb)
    induk(g.isi, (-2.6, .1, Rb + .05), (.35, -.10, .16))
    with Kumpul() as g: _semangka_utuh(Rb)
    induk(g.isi, (2.75, .1, Rb / 2 + .05), (1.35, -.08, .10), .5)
    _label_harga('?', -2.6, -3.05, 0, .72); _label_harga('Rp12.000', 2.75, -3.05, 0, .46); _berdiri(5.75, 2.75, -1.95, -pi + .55, 2.1, baju='#f3c02e', celana='#e8452f', kulit='#c98d62', gaya='kuncir', lengan=.5, pandang=(-2.4, -1.4, 2.6), tangan=((4.55, 1.55, .12), (4.75, 2.75, .12)))
    kubus((44, 7.8, .4), (0, -.9, -.2), kayu('meja buah9', '#d9a566', '#a9743f', .5, 'X', .4, .25), .08)
    # peti buah di belakang
    pk = kayu('peti buah9', '#c98d52', '#8a5a30', .8, 'X', .6, .1); a = _acak(4)
    for x, w, r in ((-8.2, '#f28a1a', .42), (-.2, '#d9342b', .44), (9.6, '#7fb03a', .42)):
        [kubus((4.4, .14, .42), (x, 5.0 + q, .5 + .52 * i), pk, .03) for q in (-1.2, 1.2) for i in range(3)]; [kubus((.14, 2.4, .42), (x + q, 5.0, .5 + .52 * i), pk, .03) for q in (-2.2, 2.2) for i in range(3)]; m = mat('buah peti' + w, w, .35, lapis=.5, ragam=.25, gelap=campur(w, '#7a2a10', .3), frek2=2); [bola(r, (x - 1.8 + .74 * i + a.uniform(-.08, .08), 4.2 + .72 * j, 1.75 + .30 * sin(pi * i / 5) + a.uniform(0, .1)), m, seg=28) for i in range(6) for j in range(3)]
    kubus((60, 6, .3), (0, 6.2, .10), kayu('rak buah9', '#b9793f', '#80502a', .5, 'X', .5, .2), .05); _dinding9('#7fb8c4', 9.2); [kubus((1.25, .1, 1.9), (-13 + 1.3 * i, 8.6, 6.9), mat('tirai9 %d' % (i % 2), ('#e8452f', '#fff7e6')[i % 2], .8), .05) for i in range(21)]
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-8, -8, 11), 1500, 4, '#fff0d8', (0, 0, 1)); lampu((9, -6, 8), 420, 5, '#dbe8ff', (0, 0, 1)); kamera((.35, -13.2, 5.6), (.35, .1, 1.75), 36); return dict(terang=.1)

# ---------- cerita: bola di dalam tabung ----------
def _tabung_bola(pos, R, m_bola, rangka, kaca_=None, kotak=False):
    """Bola yang pas di dalam tabung: garis tengah dan tingginya sama dengan garis tengah bolanya. Tabungnya berupa dua cincin dan enam batang, atau kaca."""
    x, y, z = pos; bola(R * .985, (x, y, z + R), m_bola, seg=80)
    for h in (0, 2 * R): bubut([(R * .97, -.05), (R * 1.07, -.05), (R * 1.07, .05), (R * .97, .05), (R * .97, -.05)], rangka, (x, y, z + h), seg=80)
    silinder(R * 1.0, .04, (x, y, z - .04), rangka, .01, seg=80); [antara((x + R * 1.03 * cos(q), y + R * 1.03 * sin(q), z), (x + R * 1.03 * cos(q), y + R * 1.03 * sin(q), z + 2 * R), .035, rangka) for q in (pi / 6 + i * pi / 3 for i in range(6))]
    if kaca_: tanpa_bayang(bubut([(R * 1.02, 0), (R * 1.02, 2 * R)], kaca_, (x, y, z), seg=80, tutup=False))
def _papirus(pos, u, rot=0, gambar=True):
    """Lembar papirus bergambar bola di dalam tabung dan garis-garis tulisan yang tidak terbaca."""
    k = mat('papirus', '#e6cd96', .9, benjol=.4, frek=14, ragam=.25, gelap='#cdb078'); t = mat('tinta', '#3b2616', .9); w, h = u; r = _acak(3)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * w, (j - .5) * h, .015 + .22 * (abs(i - .5) * 2) ** 12), 60, 8, k, tebal=.01)
        if gambar:
            c, q = -w * .20, h * .30; pipa([(c + q * cos(a), q * sin(a), .035) for a in [2 * pi * i / 40 for i in range(40)]], .014, t, siklik=True, sisi=4); [antara((c + x0, y0, .035), (c + x1, y1, .035), .014, t, seg=6) for x0, y0, x1, y1 in ((-q, -q, q, -q), (q, -q, q, q), (q, q, -q, q), (-q, q, -q, -q))]
            for i in range(7):
                x = w * .08
                while x < w * .40: l = r.uniform(.05, .13) * w * .4; antara((x, h * (.30 - .10 * i), .035), (x + l, h * (.30 - .10 * i) + r.uniform(-.01, .01), .035), .012, t, seg=5); x += l + .04 * w * .4
    return induk(g.isi, pos, (0, 0, rot))
def r9s_cerita_archimedes():
    """Teras di tepi pelabuhan Sirakusa. Seorang ahli matematika tua berjanggut menunjuk peraga: bola perunggu yang pas di dalam tabung. Di meja ada papirus bergambar bentuk yang sama."""
    from adegan_cerna8 import _boneka as _tokoh_tua, _lokal, _putar_ke, _pilar
    from adegan_tekanan8 import _siang8, _awan
    M = 2.25; G, tG = (-.95, .75, 2.33), .16; T = V9(1.05, -1.0, M + .06); R = .80; tuju = T + V9(-.82, -.10, 1.30); kr = '#d8d2c6'
    _tokoh_tua(G, tG, 1.06, baju='#f6efdf', jubah=True, serong='#c98a2c', kulit='#d3a077', rambut=kr, gaya='ikal', janggut=kr, besar=.94, sepatu='#8a5a38', tangan=(((-.62, -.72, 1.02), (.25, -.85, .10), (0, .2, 1), .1), (tuple(_lokal(tuju, G, tG, 1.06)), _putar_ke((.85, -.25, -.25), tG), _putar_ke((-.2, .1, -.9), tG), (0, .85, .9, .95))), kutub=((-.8, .5, -.8), (.7, .2, -1)), kepala=(.30, .16, -.05), raut='terbuka')
    _tabung_bola(tuple(T), R, mat('perunggu9', '#c8923f', .28, logam=1, benjol=.05, frek=20), mat('rangka perunggu', '#8a5a2a', .4, logam=.8), kaca_jernih('kaca peraga9', '#cfe3ea', .5, .04, 2.4)); _papirus((-2.55, -1.35, M), (2.5, 1.45), .10)
    bt = mat('batu meja', '#e2d5bd', .5, lapis=.3, ragam=.3, gelap='#cbbb9c', frek2=2); kubus((8.4, 2.2, .24), (0, -1.15, M - .12), bt, .06); kubus((7.9, 1.9, .10), (0, -1.15, M - .28), bt, .03); [kubus((.8, 1.5, 1.95), (x, -1.15, .97), bt, .08) for x in (-3.0, 3.0)]
    pr = mat('kayu peraga', '#a8683a', .55); silinder(.52, .72, (2.75, -1.45, M), pr, .03); bubut([(0, .95), (.42, 0), (0, 0)], pr, (3.55, -1.15, M), seg=64); b = mat('perunggu9b', '#c98f3d', .3, logam=1); [antara((2.05, -1.95, M + .05), (2.05 + .85 * cos(q), -1.95 + .85 * sin(q), M + .05), .035, b, .012) for q in (.15, .55)]; bola(.06, (2.05, -1.95, M + .05), b)
    [_pilar(x, 3.4) for x in (-6.0, -3.2, 3.4, 6.2)]; kubus((60, .5, .9), (0, 4.4, .45), mat('dinding rendah', '#e6d6b8', .8, ragam=.2, gelap='#d3c09c', frek2=1.5), .04); kubus((60, .9, 1.4), (0, 3.4, 9.0), mat('balok marmer', '#efe4cf', .6), .05); kubus((40, 14, .2), (0, 0, -.1), mat('lantai marmer', '#d8c5a4', .3, lapis=.4, ragam=.2, gelap='#c4ae88', frek2=1), 0)
    kubus((300, 160, .2), (0, 90, -2.2), mat('laut cerita9', '#2f86c4', .12, lapis=1, benjol=.6, frek=1.2, jarak=.12), 0); [bola(r, (x, y, -r * .35 - 1.4), mat('pulau' + str(x), c, .95, ragam=.25, gelap='#7a8f63', frek2=.6), (1.9, .7, .55), 40) for x, y, r, c in ((-24, 96, 13, '#94a878'), (30, 118, 15, '#8ba274'))]; [_awan(x, 120, z, q, i) for i, (x, z, q) in enumerate(((-34, 30, 3.4), (9, 34, 3.6), (42, 28, 3.2)))]
    _perahu_dagang((2.2, 34, -1.9), .9, '#fff3dc'); _perahu_dagang((-7.5, 46, -1.9), .8, '#e9b46a')
    _siang8((.45, .62, -.68), 2.9, '#b9b08c', '#ffeccb', .8); lampu((-5, -9, 8), 900, 4, '#ffeccb', (0, 0, 3)); lampu((7, -8, 6), 320, 4, '#e6efff', (1, 0, 3)); kamera((.05, -12.4, 4.75), (.05, 0, 3.40), 44); return dict(terang=.05)
V9 = lambda x, y, z: Vector((x, y, z))
def _layar_kapal(L, t, w, z0, dalam=.45): lembar(lambda i, j: (L * (i - .5) * (1 - .06 * j), -dalam * sin(pi * i) * (.45 + .55 * sin(pi * min(1, j * 1.05))), z0 + t * (1 - j)), 24, 16, mat('layar ' + w, w, .85, benjol=.15, frek=5), tebal=.02)
def _perahu_dagang(pos, s, w):
    """Perahu dagang kuno dengan satu layar persegi, dilihat dari samping."""
    kl = kayu('lambung kuno', '#9a6238', '#6a4022', .6, 'X', .55, .2)
    with Kumpul() as g:
        lembar(lambda i, j: ((2 * i - 1) * 3.2, (2 * j - 1) * .8 * (1 - abs(2 * i - 1) ** 2.6), .55 + 1.05 * abs(2 * i - 1) ** 3 - 1.0 * (1 - (2 * j - 1) ** 2) * (1 - abs(2 * i - 1) ** 3)), 50, 14, kl, tebal=.08); antara((0, 0, 0), (0, 0, 4.9), .08, kayu('tiang kuno', '#b98252', '#7c4f2c', 1, 'Z')); antara((-1.75, 0, 4.4), (1.75, 0, 4.4), .06, kl)
        with Kumpul() as h: _layar_kapal(3.2, 2.9, w, 1.45)
        induk(h.isi, (0, -.06, 0))
    return induk(g.isi, pos, (0, 0, 0), s)
def _kapal_romawi(pos, s=1, rot=0, w='#c4392c'):
    """Kapal dayung Romawi menghadap kanan, panjang 11 satuan; garis airnya di z = 0."""
    kl = kayu('lambung romawi', '#a5683a', '#6f4323', .6, 'X', .5, .25); gl = mat('lis romawi', '#8e2f26', .6); em = mat('emas romawi', '#e0a93a', .35, logam=.8)
    def f(i, j): t = 2 * i - 1; q = 2 * j - 1; e = 1 - abs(t) ** 4; return (5.4 * t, 1.15 * q * e, 1.30 + 1.0 * max(0, t) ** 5 + 2.0 * max(0, -t) ** 6 - (1.75 + .5 * abs(t) ** 4) * (1 - abs(q) ** 2.6) * (.25 + .75 * e))
    with Kumpul() as g:
        lembar(f, 90, 24, kl, tebal=.10); [pipa([tuple(Vector(f(i / 60, j)) + Vector((0, (-1 if j == 0 else 1) * .05, .02))) for i in range(61)], .10, gl, sisi=6) for j in (0, 1)]; lembar(lambda i, j: (-4.7 + 9.4 * i, (2 * j - 1) * .98 * (1 - abs(2 * i - 1) ** 4), 1.02), 30, 4, mat('geladak kuno', '#c99a62', .75))
        antara((3.3, 0, .06), (5.95, 0, .34), .34, em, .05); pipa([(-5.3, 0, 3.1), (-5.9, 0, 4.1), (-5.5, 0, 4.9), (-4.7, 0, 5.0)], .14, kl, ujung=lambda t: 1.2 - .7 * t); [bola(.17, (4.35, q * .72, .98), mat('mata kapal', '#fbf7ec', .5), (1.3, .5, .8), 20) for q in (-1, 1)]; [bola(.08, (4.38, q * .80, .98), mat('manik kapal', '#1f242f', .4), (1, .6, 1), 14) for q in (-1, 1)]
        dy = kayu('dayung', '#d9b27a', '#a67c48', 1, 'X', .6, 0); [(antara((x, q * .95, .72), (x - .55, q * 2.75, -.12), .045, dy, seg=8), kubus((.10, .62, .20), (x - .63, q * 3.0, -.20), dy, .03, (q * .43, 0, .0))) for x in [-3.7 + .62 * k for k in range(13)] for q in (-1, 1)]
        antara((.3, 0, 1.0), (.3, 0, 6.6), .13, kl); antara((-2.2, -.05, 6.0), (2.8, -.05, 6.0), .09, kl); [antara((.3, 0, 6.5), (x, 0, 1.6), .025, mat('tali kapal', '#d9c79a', .9), seg=5) for x in (-4.6, 4.6)]
        with Kumpul() as h: _layar_kapal(4.6, 3.7, w, 2.2, .7); [_layar_kapal(4.62, .16, '#f3cf6a', 2.2 + z, .72) for z in (.5, 3.1)]
        induk(h.isi, (.3, -.16, 0))
    return induk(g.isi, pos, (0, 0, rot), s)
def r9s_cerita_sirakusa():
    """Tahun 212 SM: kapal-kapal dayung Romawi berlayar mendekati tembok kota Sirakusa. Di atas tembok ada derek kayu bertali, dan di baliknya atap-atap kota."""
    from adegan_tekanan8 import _siang8, _awan
    bt, b2 = mat('batu tembok9', '#dcc193', .9, benjol=.4, frek=5, ragam=.35, gelap='#bf9f6c', frek2=1.6), mat('batu tembok9b', '#cfb07f', .9, benjol=.4, frek=5, ragam=.35, gelap='#b08f5e', frek2=1.6); a = _acak(4)
    def tembok(x0, x1, y, t, u=(1.5, .72)):
        n = round((x1 - x0) / u[0]); w = (x1 - x0) / n; kubus((x1 - x0, 1.0, t + 2), ((x0 + x1) / 2, y + .55, t / 2 - 1), b2, .02)
        for j in range(int(t / u[1])):
            for i in range(n + (j % 2)): x = x0 + w * (i + .5 - .5 * (j % 2)); L = max(x - w / 2, x0); Rr = min(x + w / 2, x1); (kubus((Rr - L - .05, .2, u[1] - .05), ((L + Rr) / 2, y, u[1] * (j + .5)), a.choice((bt, b2)), .05) if Rr - L > .2 else None)
        z = u[1] * int(t / u[1]); [kubus((.72, .8, .75), (x0 + .55 + 1.35 * i, y + .35, z + .37), bt, .05) for i in range(int((x1 - x0) / 1.35))]; return z
    z = tembok(-1.0, 16, 13, 6.2); [tembok(x - 1.6, x + 1.6, 11.9, 8.4) for x in (-1.0, 9.2)]; kubus((3.4, 3.4, .35), (-1.0, 13.0, 8.0), b2, .04)
    # derek di atas tembok
    ky = kayu('kayu derek', '#a86c3c', '#6f4424', .8, 'Z', .6, .1); D = (3.9, 13.0, z); [antara((D[0] + x, D[1] + y, D[2]), (D[0], D[1], D[2] + 3.2), .16, ky) for x, y in ((-.9, 0), (.9, 0), (0, .9))]; antara((D[0] + 2.6, D[1] + .3, D[2] + 2.0), (D[0] - 3.2, D[1] - 3.6, D[2] + 5.6), .17, ky, .11); tl = mat('tali derek', '#d9c08a', .9); H = (D[0] - 3.2, D[1] - 3.6, D[2] + 5.55); antara(H, (H[0], H[1], H[2] - 3.4), .045, tl); besi = mat('kait besi', '#59616e', .4, logam=.9)
    pipa([(H[0], H[1], H[2] - 3.4), (H[0], H[1], H[2] - 3.8), (H[0] + .40, H[1], H[2] - 4.2), (H[0] + .10, H[1], H[2] - 4.6), (H[0] - .35, H[1], H[2] - 4.3)], .09, besi, ujung=lambda t: 1 - .6 * t); bola(.18, (H[0], H[1], H[2] - 3.45), besi)
    # kota di balik tembok
    for i, (x, y, l, t, d, at) in enumerate(((2, 21, 5, 8.2, '#f3e3c6', '#c8643c'), (8.5, 23, 6, 9.4, '#efd9b6', '#b9562f'), (14.5, 21, 5, 8.0, '#f7ead2', '#cf6f45'), (20, 24, 6, 9.0, '#ecd3aa', '#b9562f'))): rumah(x, y, 0, l, 4, t, d, at)
    [cemara(x, 19.5, 5.4, 4.2, '#3f6b45') for x in (5.4, 11.8)]; kubus((60, 30, 5.6), (24, 31, 2.8), mat('bukit kota', '#a9a868', .95, ragam=.3, gelap='#8f8f52', frek2=.8), .6); from adegan_ekologi7 import _batu
    [_batu(-3.2 + 1.3 * i + a.uniform(-.3, .3), 11.0 - a.uniform(0, 1.4), .05, a.uniform(.5, 1.0), '#a8977a') for i in range(15)]
    # laut dan kapal
    lembar(lambda i, j: (-90 + 180 * i, -14 + 150 * j ** 1.6, .10 * noise.noise(Vector((i * 120, j * 40, 2)))), 220, 120, mat('laut sirakusa', '#2b7fae', .10, lapis=1, benjol=.7, frek=1.6, jarak=.10)); _kapal_romawi((-5.3, 3.8, 0), .90, .12); _kapal_romawi((-14.5, 17, 0), .92, .10, '#d9a23a'); _kapal_romawi((-24, 36, 0), .95, .10); _kapal_romawi((-8.0, 46, 0), .95, .10, '#e9dcc0')
    _siang8((.55, .55, -.55), 3.0, '#b9b08c', '#ffe2b0', .8); [_awan(x, 130, zz, q, i) for i, (x, zz, q) in enumerate(((-60, 26, 4.2), (-22, 36, 4.0), (30, 40, 4.4)))]; kamera((-1.2, -15.5, 5.6), (-1.2, 6, 4.35), 34); return dict(terang=.06)
def _semak_duri(x, y, r, b=1, w='#6f8f45'):
    """Semak berduri: gumpalan daun jarang di sela ranting."""
    a = _acak(b); k = mat('ranting duri', '#7a5a3a', .9); d = mat('daun duri' + w, w, .8, ragam=.4, gelap='#4f6b30', frek2=3)
    for i in range(int(16 * r)):
        q = a.uniform(0, 6.28); e = a.uniform(.5, 1.0) * r; P = [(x, y, 0), (x + .45 * e * cos(q), y + .45 * e * sin(q), .75 * e), (x + e * cos(q), y + e * sin(q), a.uniform(.45, 1.05) * e)]; pipa(P, .028, k, sisi=4)
    _butiran([(x + r * .95 * d_ * cos(q), y + r * .95 * d_ * sin(q), z_, a.uniform(.07, .15)) for d_, q, z_ in ((sqrt(a.random()), a.uniform(0, 6.28), a.uniform(.08, 1.0) * r) for _ in range(int(150 * r * r)))], d, skala=(1.3, .8, .35))
def r9s_cerita_cicero():
    """Tahun 75 SM: seorang pejabat Romawi menunjuk tugu batu kecil di tengah semak berduri; di puncaknya ada bola di dalam tabung. Dua orang menebas semaknya dengan sabit."""
    from adegan_cerna8 import _boneka as _tokoh_tua, _lokal, _putar_ke
    from adegan_tekanan8 import _siang8, _awan
    bt = mat('batu tugu', '#dccdb0', .85, benjol=.45, frek=7, ragam=.4, gelap='#b3a07c', frek2=2.2); X, Y = 1.15, 1.1; kubus((2.3, 2.0, .45), (X, Y, .22), bt, .08); kubus((1.55, 1.3, 2.6), (X, Y, 1.75), bt, .07); kubus((2.0, 1.7, .32), (X, Y, 3.16), bt, .07); r = _acak(6); th = mat('pahatan', '#8a7650', .95)
    for i in range(8):   # tulisan yang separuhnya aus
        x = X - .60
        while x < X + (.60 if i < 3 else .60 - .13 * (i - 2)): l = r.uniform(.05, .13); kubus((l, .02, .055), (x + l / 2, Y - .655, 2.70 - .24 * i), th, .008); x += l + .05
    _tabung_bola((X, Y, 3.36), .62, bt, mat('batu tabung', '#cdbb97', .85, benjol=.4, frek=7, ragam=.3, gelap='#a8946c'), None); lm = mat('lumut tugu', '#7f9a4a', .95, benjol=.6, frek=12); [bola(q, (X + p[0], Y + p[1], p[2]), lm, (1.5, .5, .5), 16, goyang=.2) for q, p in ((.16, (-.7, -.75, 3.34)), (.12, (.5, -.70, .52)), (.2, (.85, -.8, .46)))]
    # Cicero
    G, tG = (-2.7, .55, 2.21), .42; tuju = V9(-1.35, -.10, 3.95); kr = '#5a4a3e'
    _tokoh_tua(G, tG, 1.06, baju='#fbf7ec', jubah=True, serong='#f0e6d2', kulit='#d9a77f', rambut=kr, gaya='ikal', besar=.94, sepatu='#8e2f26', tangan=(((-.62, -.30, .62), (.1, -.75, -.4), (1, 0, 0), .3), (tuple(_lokal(tuju, G, tG, 1.06)), _putar_ke((.95, .05, .22), tG), _putar_ke((0, 0, -1), tG), (0, .85, .9, .95))), kutub=((-.8, .5, -.8), (.8, .3, -.8)), kepala=(.42, -.05, 0), raut='terbuka')
    lembar(lambda i, j: (G[0] + .02 + .60 * i + .05 * sin(i * 25), G[1] - .56 + .16 * i + .06 * sin(i * 25 + .8), 3.30 - 1.5 * j - .10 * sin(i * pi)), 60, 12, mat('toga', '#f0e6d2', .9, benjol=.12, frek=6), tebal=.03); lembar(lambda i, j: (G[0] + .02 + .60 * i + .05 * sin(i * 25), G[1] - .575 + .16 * i + .06 * sin(i * 25 + .8), 3.30 - 1.5 * (.86 + .12 * j) - .10 * sin(i * pi)), 60, 3, mat('lis ungu', '#7a3b8f', .85), tebal=.04)
    # penebas semak
    _boneka((4.15, -.55, .98), ((3.85, -.95, 0), (4.75, -.35, 0)), ((3.10, -.95, .75), (3.65, -1.25, .95)), leher=(.95, 1.35), hadap=pi + .15, s=1.02, pandang=(2.4, -.9, .4), baju='#b9793f', celana='#6a4a30', kulit='#c98d62', lengan=.4, lutut=((1, 0, .2), (1, 0, .2))); _boneka((-6.3, 1.2, 1.10), ((-5.9, .8, 0), (-6.8, 1.6, 0)), ((-5.25, .65, .95), (-5.65, .45, 1.05)), leher=(.85, 1.42), hadap=-.25, s=1.02, pandang=(-4.5, .3, .5), baju='#7a8f63', celana='#5a4a3a', kulit='#a86f48', rambut='#17130f', lengan=.4, lutut=((1, 0, .2), (1, 0, .2)))
    bs = mat('sabit', '#c9d0da', .25, logam=1); ky = kayu('gagang sabit', '#a8683a', '#6f4424', 1, 'Z')
    for x, y, zz, k in ((3.06, -1.02, .74, -1), (-5.20, .60, .94, 1)): antara((x - k * .20, y - .02, zz + .20), (x + k * .14, y - .02, zz - .14), .07, ky); pipa([(x + k * .14, y - .02, zz - .14), (x + k * .62, y - .10, zz - .38), (x + k * 1.12, y - .16, zz - .10), (x + k * 1.05, y - .20, zz + .42)], .10, bs, ujung=lambda t: 1 - .85 * t, sisi=4)
    a = _acak(7); [_semak_duri(x, y, q, i) for i, (x, y, q) in enumerate(((3.0, 1.9, 1.5), (2.30, -.25, .62), (4.9, 2.6, 1.7), (6.8, .6, 1.3), (-.55, 2.8, 1.5), (-3.9, 3.6, 1.6), (-7.0, 3.2, 1.6), (-4.35, .95, .62), (7.8, 3.6, 1.8), (1.2, 4.2, 1.7), (-1.9, 4.6, 1.5)))]
    # tanah, tugu-tugu lain, tembok dan gerbang kota di kejauhan
    kubus((160, 160, .2), (0, 60, -.1), mat('tanah kering9', '#c9b27a', .95, benjol=.3, frek=5, ragam=.4, gelap='#a8935a', frek2=.9), 0); [(kubus((.9, .8, t), (x, y, t / 2), bt, .06), kubus((1.2, 1.1, .2), (x, y, t + .1), bt, .04)) for x, y, t in ((-8.8, 9, 2.1), (5.8, 8.5, 1.8), (9.2, 11, 2.4), (-4.6, 12, 1.7))]
    tk = mat('tembok kota9', '#d8bd8d', .9, ragam=.3, gelap='#bd9f6c', frek2=1.2); kubus((70, 1.6, 4.4), (0, 34, 2.2), tk, .1); [kubus((1.0, 1.7, .9), (-33 + 2.1 * i, 34, 4.8), tk, .06) for i in range(33)]; [kubus((3.2, 3, 6.6), (x, 33.6, 3.3), tk, .1) for x in (-7.6, -1.2)]; kubus((3.2, .5, 3.4), (-4.4, 33.0, 1.7), mat('gerbang9', '#6a4326', .8), .1); [cemara(x, 27 + (i % 2) * 3, 0, tt, '#3f6b45') for i, (x, tt) in enumerate(((-15, 6.2), (-11.5, 5.2), (4.6, 5.6), (8.4, 6.4), (15, 5.6)))]; [_awan(x, 110, zz, q, i) for i, (x, zz, q) in enumerate(((-36, 27, 3.6), (4, 33, 3.6), (40, 27, 3.4)))]
    _siang8((.50, .60, -.66), 3.0, '#b9b08c', '#ffeccb', .8); lampu((-6, -9, 8), 800, 4, '#ffeccb', (0, 0, 2)); kamera((-.35, -13.2, 4.4), (-.35, 0, 2.55), 41); return dict(terang=.05)
