"""Kimia Kelas 11 bab 1, Struktur Atom dan Sistem Periodik Unsur. Nama adegan berawalan k11a_.
Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom dan partikel hanya ilustrasi."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan
from adegan_gerak import _selesai, orang
from adegan_fisika import pohon
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_ipa10_ukur import tulis, baja, _lab
from adegan_ipa10_virus import _studio
from adegan_ipa10_atom import _inti, _cincin, _p, _n, _e, _pada

def _gelap(a='#0d111c', b='#1b2336', c='#33426a', kuat=.45): langit([(-1, a), (0, b), (1, c)], kuat)
def _meja_gelap(w='#6b4a30', g='#432c1b', u=(16, 11)): kubus((*u, .2), (0, 0, -.1), kayu('meja gelap', w, g, .6), .03)
def _huruf(isi, ukuran, pos, w='#24304f', rot=(pi / 2, 0, 0), **o): return tulis(isi, ukuran, pos, mat('huruf' + w, w, .6), rot, **o)

# ---------- pelajaran 1: elektron ----------
def _tutup_berpendar(x, r, cekung, bayang, kuat=1.0):
    """Ujung tabung yang berpendar hijau, dengan bayangan salib. Muka tabung menghadap +x."""
    hijau, gelap = pijar('pendar', '#2fe07c', kuat), mat('bayangan', '#0b1f16', .9); N, K = 130, 260; v, f, g = [(x + cekung, 0, 0)], [], []
    for i in range(1, N + 1):
        q = r * i / N; v += [(x + cekung * (1 - (q / r) ** 2), q * cos(2 * pi * j / K), q * sin(2 * pi * j / K)) for j in range(K)]
    salib = lambda y, z: max(abs(y), abs(z)) < bayang and min(abs(y), abs(z)) < bayang * (.16 + .26 * max(abs(y), abs(z)) / bayang)
    for j in range(K): (g if salib(*v[1 + j][1:]) else f).append((0, 1 + j, 1 + (j + 1) % K))
    for i in range(N - 1):
        for j in range(K):
            a, b = 1 + i * K + j, 1 + i * K + (j + 1) % K; c = [sum(v[k][q] for k in (a, b, b + K, a + K)) / 4 for q in (1, 2)]; (g if salib(*c) else f).append((a, b, b + K, a + K))
    jala('pendar', v, f, hijau, sudut=0); jala('bayang', v, g, gelap, sudut=0)
def k11a_crookes():
    """Tabung Crookes dengan salib logam. Bayangan salibnya jatuh di ujung kaca yang berpendar."""
    k = kaca_jernih('kaca tabung', '#a9d6c0', .5); h, w = 2.05, kayu('dudukan', '#a8703f', '#6b4123', 1, 'X', .4, .3); l = mat('salib', '#cfd5df', .28, logam=1); b = mat('kuningan', '#d9a441', .25, logam=1)
    P = [(0, -3.15), (.34, -3.1), (.42, -2.9), (.42, -2.3), (.62, -1.6), (1.05, -.6), (1.4, .6), (1.5, 1.6), (1.44, 2.2), (1.2, 2.55), (.7, 2.75), (0, 2.8)]
    o = bubut(P, k, (0, 0, h), seg=96, rot=(0, pi / 2, 0)); o.visible_shadow = False
    _tutup = _tutup_berpendar(2.12, 1.30, .36, .98); [setattr(x, 'location', (0, 0, h)) for x in kol.objects if x.name.startswith(('pendar', 'bayang'))]
    antara((-2.75, 0, h), (-2.68, 0, h), .3, l); antara((-3.9, 0, h), (-2.7, 0, h), .05, b); bola(.12, (-3.9, 0, h), b)
    for s in (0, 1):   # salib Malta: empat lengan yang melebar
        for t in (1, -1):
            v = [(0, -.05, .0), (0, .05, 0), (0, .24, .56 * t), (0, -.24, .56 * t)]; q = jala('lengan', [(x + d, y, z) for d in (-.03, .03) for x, y, z in v], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], l, (.25, 0, h + .05), (s * pi / 2, 0, 0), halus=False)
    antara((.25, 0, h - 1.22), (.25, 0, h - .4), .035, l); antara((.25, 0, h - 1.9), (.25, 0, h - 1.2), .06, b); bola(.1, (.25, 0, h - 1.95), b)
    s = nyala_bahan('berkas', '#7dffb4', .5, .10, 1.2); antara((-2.6, 0, h), (1.7, 0, h), .25, s, 1.15).visible_shadow = False
    kubus((6.2, 1.9, .22), (-.3, 0, .11), w, .06)
    for x, r in ((-2.5, .46), (1.15, 1.5)): antara((x, 0, .2), (x, 0, h - r + .06), .1, w); o = pipa([(x, (r + .06) * cos(a), h + (r + .06) * sin(a)) for a in [pi + .45 + (pi - .9) * i / 16 for i in range(17)]], .07, b); 
    m = mat('kabel', '#a3242a', .5); pipa([(-3.9, 0, h), (-4.4, .1, h - .1), (-4.7, .5, 1.0), (-4.6, 1.4, .1), (-3.4, 2.6, .06), (-1.8, 3.2, .06)], .05, m); n = mat('kabel hitam', '#20242e', .5); pipa([(.25, 0, h - 1.98), (.5, .3, .28), (1.4, 1.4, .06), (.6, 2.6, .06), (-1.0, 3.3, .06)], .05, n)
    x, y = -1.6, 3.6; kubus((2.2, 1.0, .5), (x, y, .25), w, .05); antara((x - .85, y, .9), (x + .85, y, .9), .46, mat('kumparan', '#7a2f22', .5, lapis=.4)); [antara((x + t * .92, y, .9), (x + t * 1.0, y, .9), .56, mat('ebonit', '#1d2029', .35, lapis=.5)) for t in (-1, 1)]
    _meja_gelap(); _gelap('#0b0f18', '#1f2940', '#3d5080', .6); titik((4.2, -1.2, h + .2), 150, '#6dffa4', .3).visible_glossy = False; lampu((-6, -5, 7), 330, 3, '#ffd9a8', (-1, 0, 1.4)); lampu((5, 5, 6), 170, 3, '#9fc0ff', (0, 0, 1.5)); kamera((7.6, -6.9, 4.2), (-.2, .1, 1.75), 43); return dict(terang=.3)
def k11a_tabung():
    """Tabung Thomson dari samping, 36 × 16 satuan. Celah anode di x = -9 dan -7,6, pelat dari -4 sampai 3, layar di x = 14,6."""
    k = mat('kaca tabung', '#cfe4f2', .05, alfa=.2, lapis=1); t = mat('tepi kaca', '#8fb2cc', .2, lapis=.8); P = [(-15.4, 0), (-15, 1.7), (-13.6, 2.3), (4.4, 2.75), (8.8, 4.4), (13.2, 6.3), (14.8, 6.0), (15.4, 0)]
    for s in (1, -1): pipa([(x, 0, s * z) for x, z in P], .16, t, jenis='NURBS', sisi=4)
    m = baja('logam', '#aab3c2', .3); g = mat('tembaga', '#c9743a', .32, logam=1); antara((-13.4, 0, 0), (-13.05, 0, 0), 1.45, m); antara((-16.6, 0, 0), (-13.3, 0, 0), .17, m)
    for x in (-9.2, -7.7):
        for s in (1, -1): kubus((.42, 1.5, 1.45), (x, 0, s * 1.02), m, .06)
    for s in (1, -1): kubus((7.0, 1.7, .24), (-.5, 0, s * 2.02), m, .06)
    antara((-9.2, 0, 1.7), (-9.2, 0, 4.4), .1, m); antara((-.5, 0, 2.1), (-.5, 0, 4.4), .1, m); antara((-.5, 0, -2.1), (-.5, 0, -4.4), .1, m)
    for i in range(7): o = _cincin(4.0 + .0 * i, (-.5, 3.2 + .28 * i, 0), g, .17, (pi / 2, 0, 0))
    kubus((.3, 2.4, 11.0), (14.6, 0, 0), mat('layar pendar', '#bfe8c8', .6, pijar=.12), .1); return _selesai(36, 0)
def k11a_tv():
    """Televisi tabung tua di atas lemari kecil, layarnya menampilkan pola warna."""
    k = kayu('kabinet', '#9a5f36', '#5d3620', .8, 'X', .35, .5); h = mat('plastik hitam', '#1c1f27', .4, lapis=.4); a = baja('krom', '#d5dae3', .15)
    kubus((5.4, 2.6, 3.7), (0, .3, 3.75), k, .16); kubus((4.1, .16, 3.2), (-.5, -1.02, 3.78), h, .22)
    W = ('#e9eaee', '#e8d13a', '#38c6d6', '#4cbf4a', '#c84fc0', '#d63a35', '#3452c8'); n = len(W); u, t = 3.5, 2.62
    for i, w in enumerate(W):
        x0 = -.5 - u / 2 + u * i / n; v = lambda p, q, x0=x0: (x0 + u / n * p, -1.12 - .22 * (1 - ((x0 + u / n * p + .5) / (u / 2)) ** 2 * .7) * (1 - ((q - .5) * 2) ** 2 * .7), 3.78 - t / 2 + t * q); lembar(v, 6, 24, pijar('warna' + w, w, 1.15 if w != '#3452c8' else 1.5))
    kubus((.86, .12, 3.1), (2.12, -1.03, 3.78), mat('panel', '#c9ccd4', .35, logam=.6), .04); [(antara((2.12, -1.08, z), (2.12, -1.34, z), .26, h), antara((2.12, -1.33, z), (2.12, -1.36, z), .2, a)) for z in (4.85, 4.05)]; [kubus((.6, .05, .06), (2.12, -1.1, 3.35 - .15 * i), h, .01) for i in range(6)]
    bola(.3, (0, .4, 5.7), h, (1.5, 1, .6)); [antara((s * .12, .4, 5.8), (s * 1.5, .4, 7.05), .035, a, .02) for s in (1, -1)]; [bola(.06, (s * 1.5, .4, 7.05), a) for s in (1, -1)]
    kubus((8.0, 3.2, .18), (0, .3, 1.8), k, .05); kubus((7.7, 3.0, 1.7), (0, .3, .85), kayu('lemari', '#b57a48', '#7b4b2b', .8, 'X', .45, .3), .06); [kubus((3.6, .06, 1.4), (s * 1.92, -1.24, .85), k, .04) for s in (1, -1)]; [bola(.09, (s * .35, -1.32, .85), a) for s in (1, -1)]
    lembar(lambda p, q: (-3.0 + 6.0 * p, -1.38 + 3.0 * q, 1.905), 4, 4, mat('taplak', '#f3ead8', .95), tebal=.02); silinder(.5, .75, (3.35, .3, 1.9), mat('pot', '#cf6e45', .6), .05); random.seed(4); [pipa([(3.35, .3, 2.6), (3.35 + .5 * cos(q), .3 + .5 * sin(q), 3.3), (3.35 + 1.0 * cos(q), .3 + 1.0 * sin(q), 3.2 + random.uniform(-.2, .5))], .05, mat('daun', '#4f9a4a', .6), ujung=lambda z: 1 - .8 * z) for q in [2 * pi * i / 11 for i in range(11)]]
    kubus((40, .3, 20), (0, 3.4, 8), mat('dinding', '#e7d9bf', .95), 0); kubus((40, 14, .2), (0, -3, -.1), kayu('lantai', '#b98a5c', '#8a5f38', .5), 0); langit([(-1, '#b8a58c'), (0, '#f5e8d2'), (1, '#e6efff')], .6); lampu((-7, -7, 9), 900, 4, '#fff0d8', (0, 0, 3)); lampu((6, -6, 6), 300, 4, '#dfe9ff', (0, 0, 3)); kamera((-2.6, -14.2, 5.4), (.15, 0, 3.95), 42); return dict(terang=.05)
