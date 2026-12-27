"""Kimia Kelas 11 bab 1, Struktur Atom dan Sistem Periodik Unsur. Nama adegan berawalan k11a_.
Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom dan partikel hanya ilustrasi."""
from math import acos, atan2, exp, hypot
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan
from adegan_gerak import _selesai, orang, cakram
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

# ---------- pelajaran 2: inti atom ----------
def _roset(x, y, r, m, z=.03, n=8, putar=0):
    """Bunga pipih dari lembaran emas."""
    v, f = [(x, y, z)], []; K = n * 12
    for j in range(K): a = 2 * pi * j / K; q = r * (.62 + .38 * abs(cos(n * a / 2)) ** .7); v.append((x + q * cos(a + putar), y + q * sin(a + putar), z))
    jala('roset', v, [(0, 1 + j, 1 + (j + 1) % K) for j in range(K)], m, halus=False)
def k11a_prada():
    """Kain bermotif emas dan buku berisi lembaran emas yang sangat tipis."""
    e = mat('emas', '#f4c14c', .24, logam=1, benjol=.22, frek=9, jarak=.02); g = lambda x, y: .10 * sin(x * 1.1 + .6 * y) + .07 * sin(2.3 * y + x * .5) + .05 * noise.noise(Vector((x * .8, y * .8, 0)))
    k = mat('kain', '#a3164f', .62, benjol=.35, frek=60, jarak=.006); lembar(lambda u, v: (-7.2 + 9.6 * u, -3.6 + 8.0 * v, .30 + g(-7.2 + 9.6 * u, -3.6 + 8.0 * v)), 150, 130, k, tebal=.03)
    def tempel(sebelum):   # motif mengikuti lekuk kain
        for o in [x for x in kol.objects if x not in sebelum]:
            for p in o.data.vertices: p.co.z = .345 + g(p.co.x, p.co.y)
    a = set(kol.objects); random.seed(2)
    for i in range(6):
        for j in range(5):
            x, y = -6.3 + 1.6 * i + (.8 if j % 2 else 0), -2.7 + 1.45 * j
            if x < 1.9: _roset(x, y, .46, e, putar=.2 * i); [_roset(x + .62 * cos(q), y + .62 * sin(q), .13, e, n=4, putar=q) for q in [pi / 4 + pi / 2 * t for t in range(4)]]
    for x in (1.95, 2.25): lembar(lambda u, v, x=x: (x + .1 * u, -3.55 + 7.9 * v, 0), 2, 160, e)
    for j in range(22): y = -3.3 + .36 * j; jala('tumpal', [(1.86, y - .16, 0), (1.86, y + .16, 0), (1.45, y, 0)], [(0, 1, 2)], e, halus=False)
    tempel(a)
    b = mat('kertas buku', '#f2e6cf', .9); kubus((3.0, 3.0, .16), (4.6, -.9, .1), mat('sampul', '#7a2b22', .7), .03, (0, 0, -.22)); kubus((2.9, 2.9, .05), (4.6, -.9, .2), b, .01, (0, 0, -.22))
    for x, y, r, z, u in ((4.6, -.9, -.22, .24, 2.3), (3.55, 2.2, .5, .06, 1.9)):
        lembar(lambda p, q, u=u, r=r: ((p - .5) * u, (q - .5) * u, .05 * noise.noise(Vector((p * 7, q * 7, r * 9))) + .055 + .16 * max(0, p + q - 1.55) ** 1.5), 60, 60, mat('lembar emas', '#ffcb52', .16, logam=1, benjol=.35, frek=6, jarak=.03), (x, y, z), (0, 0, r))
    p = kayu('gagang', '#6b4123', '#3d2413'); antara((4.1, -3.6, .22), (6.6, -2.5, .3), .1, p, .07); antara((3.55, -3.85, .2), (4.1, -3.6, .22), .1, baja()); pipa([(3.55, -3.85, .2), (3.2, -4.0, .16), (2.95, -4.15, .1)], .13, mat('bulu', '#5a3a26', .9, benjol=.8, frek=40), ujung=lambda t: 1 - .75 * t)
    _meja_studio('#8a5a36', '#583418'); kamera((1.6, -9.4, 6.9), (.55, -.35, 0), 42); return dict(terang=.1)
def k11a_bintang_neutron():
    """Bintang neutron biru putih dengan garis medan dan dua berkas cahaya."""
    langit([(-1, '#03050d'), (0, '#070b1c'), (1, '#0a1026')], .5); bintang(900, 300, .5, 3.2); k = (0, -13, 1.6); m = bpy.data.materials.new('bintang neutron'); m.use_nodes = True; bola(1.55, (0, 0, 0), pijar('bintang neutron', '#cfe4ff', 5.5), seg=64, goyang=.0)
    halo((0, .4, 0), 4.6, '#7fb0ff', 2.6, k); halo((0, .5, 0), 7.5, '#4a6cff', .8, k); R = Euler((.25, .42, 0)).to_matrix(); b = nyala_bahan('berkas', '#9cc4ff', 2.2, .55, 1.3)
    for s in (1, -1): antara(R @ Vector((0, 0, 1.2 * s)), R @ Vector((0, 0, 9.5 * s)), .22, b, 1.15).visible_shadow = False
    g = pijar('garis medan', '#5f86ff', .9)
    for i in range(8):
        a = 2 * pi * i / 8
        for L in (3.1, 4.6): pipa([R @ Vector((L * cos(t) ** 3 * cos(a), L * cos(t) ** 3 * sin(a), L * cos(t) ** 2 * sin(t))) for t in [rad(-62 + 124 * j / 28) for j in range(29)]], .018, g, sisi=2)
    lampu((-8, -8, 6), 200, 4); kamera(k, (0, 0, 0), 40); return dict(terang=.1)

# ---------- pelajaran 3: proton, neutron, notasi ----------
def _trefoil(x, y, r, z=.0, rot=(0, 0, 0), dasar='#f6c927'):
    """Tanda bahaya radiasi, menghadap +z sebelum diputar."""
    with Kumpul() as g:
        h = mat('hitam tanda', '#17181c', .6); t = 2 * r * 1.28; v = [(0, t * .72, 0), (-t * .72 * sin(pi / 3) * 1.15, -t * .47, 0), (t * .72 * sin(pi / 3) * 1.15, -t * .47, 0)]; kubus((2.5 * r, 2.5 * r, .02), (0, 0, 0), mat('kuning tanda', dasar, .5), .18 * r); silinder(r * .2, .012, (0, 0, .01), h, .002)
        for i in range(3): a0 = pi / 2 - pi / 6 + 2 * pi * i / 3; bubut([(r * .32, .012), (r, .012), (r, .024), (r * .32, .024), (r * .32, .012)], h, a0=a0, a1=a0 + pi / 3, seg=16)
    return induk(g.isi, (x, y, z), rot)
def k11a_iodin():
    """Botol kapsul I-131 di depan wadah timbalnya, di atas baki rumah sakit."""
    t = mat('timbal', '#7f8897', .42, logam=.85, benjol=.08); d = mat('dalam', '#3b424f', .6, logam=.6); wadah(1.35, 2.5, .42, t, (-2.0, .6, .12), .4); silinder(1.0, 2.05, (3.2, 1.3, .12), t, .1); silinder(.45, .25, (3.2, 1.3, 2.17), t, .06); silinder(1.35, .55, (-3.9, -1.5, .12), t, .1); silinder(.5, .3, (-3.9, -1.5, .67), t, .08)
    k = kaca_jernih('kaca botol', '#a8c8d8'); bubut([(0, 0), (.78, 0), (.86, .08), (.86, 1.5), (.66, 1.82), (.54, 1.9), (.54, 2.1)], k, (.55, -1.75, .13)); silinder(.62, .46, (.55, -1.75, 2.16), mat('tutup', '#e8ebf0', .4, lapis=.4), .05)
    random.seed(4); w = [mat('kapsul putih', '#f4f6f9', .3, lapis=.5), mat('kapsul biru', '#3f8fe0', .3, lapis=.5)]
    for x, y, z, a, q in ((-.3, -.2, .22, .3, .1), (.28, -.3, .22, 1.9, .0), (.05, .32, .22, .8, .1), (-.2, -.25, .56, 1.2, .3), (.3, .05, .55, 2.6, -.2), (.0, -.35, .86, .2, .25), (.1, .2, .88, 2.0, .3)):
        R = Euler((0, q, a)).to_matrix(); c = Vector((.55 + x, -1.75 + y, .13 + z)); d = R @ Vector((.27, 0, 0)); antara(c - d, c, .155, w[0]); bola(.155, c - d, w[0], seg=20); antara(c, c + d, .155, w[1]); bola(.155, c + d, w[1], seg=20)
    kubus((3.0, .06, 1.5), (3.5, -1.8, .9), mat('kartu', '#fffdf6', .7), .03, (-.16, 0, -.12)); _huruf('I-131', .82, (4.02, -1.96, .96), '#16203a', (pi / 2 - .16, 0, -.12)); _trefoil(2.56, -1.76, .3, .96, (pi / 2 - .16, 0, -.12))
    _trefoil(-2.0, -.765, .5, 1.35, (pi / 2, 0, 0)); kubus((11.6, 6.4, .1), (0, .2, .06), baja('baki', '#cdd4de', .28), .3); kubus((11.9, 6.7, .16), (0, .2, .02), baja('bibir baki', '#b4bcc9', .3), .34); kubus((60, 40, .3), (0, 6, -.16), mat('meja rs', '#e6edf2', .5, lapis=.3), 0)
    kubus((60, .3, 24), (0, 11, 9), mat('dinding rs', '#cfe3e6', .9), 0); langit([(-1, '#cdd6da'), (0, '#f2f6f8'), (1, '#ffffff')], .75); lampu((-6, -7, 9), 850, 4, '#fff6ea', (0, 0, 1)); lampu((7, -3, 6), 320, 4, '#dcecff', (0, 0, 1)); kamera((1.0, -11.6, 5.7), (.0, -.1, 1.45), 41); return dict(terang=.05)
def _bangku(x0, x1, y=0): kubus((x1 - x0, 1.6, .22), ((x0 + x1) / 2, y, .11), kayu('rel kayu', '#8a5a36', '#553219', 1, 'X', .45, .3), .05)
def k11a_parafin():
    """Sumber berilium, sebatang lilin parafin, dan detektor berjajar; proton terpental keluar dari parafin."""
    b = mat('kuningan', '#d9a441', .25, logam=1); h = mat('besi hitam', '#23262e', .4, lapis=.4); _bangku(-5.4, 5.4); antara((-4.9, 0, 1.5), (-3.5, 0, 1.5), .75, b); antara((-3.5, 0, 1.5), (-3.36, 0, 1.5), .62, mat('berilium', '#c2c8d2', .35, logam=.8)); antara((-4.2, 0, .2), (-4.2, 0, .8), .12, h)
    p = mat('parafin', '#f4ead2', .35, sss=.5, lapis=.3); kubus((1.0, 1.7, 2.1), (-.4, 0, 1.45), p, .1); kubus((1.6, 1.5, .25), (-.4, 0, .32), h, .05); antara((3.4, 0, 1.5), (5.0, 0, 1.5), .85, b); antara((3.32, 0, 1.5), (3.42, 0, 1.5), .7, mat('jendela', '#23314a', .2, lapis=1)); antara((4.2, 0, .2), (4.2, 0, .7), .14, h); pipa([(5.0, 0, 1.5), (5.8, .1, 1.5), (6.4, .8, .8), (6.6, 2, .1), (7.6, 3.2, .06)], .05, mat('kabel', '#a3242a', .5))
    s = nyala_bahan('sinar', '#d8def0', .8, .16, 1.0); antara((-3.3, 0, 1.5), (-.9, 0, 1.5), .36, s, .7).visible_shadow = False; random.seed(3); m = _p()
    for x, y, z in ((.55, .05, 1.6), (1.15, -.18, 1.35), (1.75, .15, 1.75), (2.35, -.1, 1.5), (2.95, .1, 1.62)): bola(.13, (x, y, z), m, seg=24); antara((x - .5, y * .8, z - .02), (x - .1, y, z), .02, pijar('ekor', '#ff8a6a', 1.4), .06).visible_shadow = False
    kubus((2.2, 1.6, .05), (-3.0, -2.6, .03), mat('kertas', '#efe6d0', .9), .01, (0, 0, .2)); antara((-1.6, -3.0, .09), (-.4, -2.4, .09), .05, mat('pensil', '#c8372d', .5)); _meja_gelap(); _gelap('#10131c', '#232b40', '#47577f', .6); lampu((-6, -6, 8), 620, 3, '#ffe0b4', (0, 0, 1)); lampu((6, -2, 6), 260, 3, '#c4d6ff', (0, 0, 1)); kamera((-1.2, -10.4, 4.6), (.15, 0, 1.15), 40); return dict(terang=.2)
def k11a_meja_chadwick():
    """Meja laboratorium pada malam hari: tabung kuningan kecil, buku catatan, dan lampu meja."""
    b = mat('kuningan', '#d9a441', .25, logam=1); h = mat('besi hitam', '#23262e', .4, lapis=.4); hj = mat('kap', '#1f6b4a', .3, lapis=.7); _bangku(-1.2, 4.6, .8)
    antara((-.6, .8, 1.35), (3.0, .8, 1.35), .62, b); [antara((x, .8, 1.35), (x + .16, .8, 1.35), .78, b) for x in (-.7, 1.1, 2.9)]; antara((1.0, .8, 1.9), (1.0, .8, 3.0), .14, b); antara((.75, .8, 3.0), (1.25, .8, 3.0), .2, h); antara((0, .8, .2), (0, .8, .8), .14, h); antara((2.4, .8, .2), (2.4, .8, .8), .14, h); pipa([(3.1, .8, 1.35), (3.8, .8, 1.35), (4.3, 1.3, .8), (4.9, 2.4, .1), (6.2, 3.0, .06)], .06, mat('selang', '#7a2f22', .6))
    silinder(.8, .18, (-3.6, 1.4, 0), h, .05); antara((-3.6, 1.4, .1), (-3.6, 1.4, 3.2), .07, b); bubut([(.12, 1.0), (.3, .95), (1.25, .1), (1.2, .08), (.25, .85), (.1, .9)], hj, (-3.0, 1.0, 2.75), rot=(.25, .35, 0)); bola(.26, (-2.9, .92, 3.0), pijar('bohlam', '#ffdca0', 12)); titik((-2.75, .75, 2.55), 620, '#ffcf8f', .25)
    for s in (-1, 1): kubus((2.0, 2.7, .12), (-2.2 + s * 1.02, -1.6, .12), mat('kertas buku', '#f6ecd6', .9), .02, (0, s * .04, .06))
    t = mat('tinta', '#2a3a66', .8)
    for s in (-1, 1):
        for i in range(9): y = -.65 - .24 * i; w = 1.5 - .5 * ((i * 7 + s) % 3 == 0); kubus((w, .025, .004), (-2.2 + s * 1.02 - (1.5 - w) / 2, y + .06 * s, .2), t, 0, (0, 0, .06)) if not (s > 0 and i in (3, 4, 5)) else None
    _cincin(.26, (-1.35, -1.55, .205), t, .012); bola(.05, (-1.35, -1.55, .2), t, (1, 1, .3)); pipa([(-1.1, -1.5, .205), (-.75, -1.4, .205), (-.5, -1.42, .205)], .012, t, sisi=2); antara((-.6, -2.9, .1), (.6, -2.2, .1), .06, kayu('pena', '#5d3a20', '#3d2413')); silinder(.42, .8, (1.9, -1.9, 0), mat('cangkir', '#f3f1ea', .4, lapis=.5), .05); silinder(.36, .02, (1.9, -1.9, .77), mat('teh', '#7a3f1c', .2, lapis=.8), .005); _cincin(.24, (2.42, -1.9, .42), mat('cangkir', '#f3f1ea', .4), .06, (pi / 2, 0, 0))
    kubus((60, .3, 24), (0, 7, 9), mat('dinding malam', '#39435c', .95), 0); [kubus(u, p, mat('kusen', '#cdbfa5', .7), .03) for u, p in (((4.6, .2, .24), (4.6, 6.8, 2.7)), ((4.6, .2, .24), (4.6, 6.8, 7.1)), ((.24, .2, 4.6), (2.4, 6.8, 4.9)), ((.24, .2, 4.6), (6.8, 6.8, 4.9)), ((.14, .16, 4.4), (4.6, 6.8, 4.9)), ((4.4, .16, .14), (4.6, 6.8, 4.9)))]; kubus((4.4, .06, 4.4), (4.6, 6.84, 4.9), pijar('malam', '#1c2b55', .7), 0)
    _meja_gelap('#7a5234', '#4a2f1c', (18, 13)); _gelap('#0b0f18', '#1b2336', '#33426a', .5); lampu((5, -6, 7), 330, 4, '#9fb8ff', (0, 0, 1)); kamera((.2, -10.6, 5.6), (.0, .15, 1.35), 41); return dict(terang=.25)
def k11a_biliar():
    """Bola putih menumbuk bola merah yang sama beratnya di meja biliar."""
    h = mat('laken', '#1f7a4c', .95, benjol=.3, frek=90, jarak=.004); k = kayu('tepi biliar', '#7a4526', '#4a2714', 1); kubus((40, 24, .3), (0, 2, -.15), h, 0); kubus((40, 1.6, .9), (0, 7.4, .3), k, .15); kubus((40, .5, .7), (0, 6.4, .2), mat('karet', '#176040', .9), .12)
    r = .62; bola(r, (-.5, 0, r), mat('putih', '#fbfaf4', .12, lapis=1), seg=64); bola(r, (2.6, .25, r), mat('merah', '#d2342c', .12, lapis=1), seg=64); a = nyala_bahan('jejak putih', '#ffffff', .9, .20, 1.0); q = nyala_bahan('jejak merah', '#ff7a60', .9, .26, 1.0); antara((-5.4, -.45, r), (-.6, -.02, r), .1, a, .56).visible_shadow = False; antara((.85, .1, r), (2.4, .23, r), .14, q, .56).visible_shadow = False
    t = kayu('stik', '#d9b27a', '#a8703f'); antara((-9.6, -1.2, .95), (-6.2, -.62, .68), .13, t, .09); antara((-6.2, -.62, .68), (-6.0, -.585, .665), .09, mat('ujung stik', '#4a7fe0', .8)); bola(r, (5.2, 3.6, r), mat('kuning', '#f0b32e', .12, lapis=1), seg=64); bola(r, (-3.4, 4.3, r), mat('biru', '#2f62d9', .12, lapis=1), seg=64)
    langit([(-1, '#20262f'), (0, '#59616f'), (1, '#8d97a8')], .5); lampu((0, 0, 9), 1100, 5, '#fff2dc', (0, 0, 0)); lampu((-7, -7, 6), 260, 3, '#ffffff', (0, 0, 0)); kamera((-1.2, -8.8, 4.6), (.1, .65, .35), 40); return dict(terang=.05)

# ---------- pelajaran 4: isotop ----------
def k11a_perahu():
    """Lambung perahu kayu kuno yang sebagian papannya patah, di atas pasir penggalian."""
    random.seed(8); K = [kayu(f'papan {i}', a, b, 1.1, 'X', .85, .02) for i, (a, b) in enumerate((('#6f4a30', '#3f2718'), ('#7d5638', '#4a2f1d'), ('#5f3f2a', '#352115')))]; L = 6.2
    lebar = lambda x: 2.05 * (1 - (abs(x) / L) ** 2.6) ** .75 + .02; dasar = lambda x: .1 + 1.35 * (abs(x) / L) ** 3.2
    def badan(x, a): w = lebar(x); return Vector((x, w * sin(a) * (1.0), dasar(x) + 1.55 * (1 - cos(a)) * (.55 + .45 * w / 2.07)))
    for s in (1, -1):
        for i in range(8):
            a0, a1 = rad(6 + 10.6 * i), rad(6 + 10.6 * (i + 1) - .7); patah = (.62, .93, .8, .98, .7, 1, .9, 1)[7 - i] if s < 0 else (1, .95, .88, .97, .6, .9, .5, .75)[7 - i]; x0, x1 = -L * (.985 if i < 5 else patah), L * (patah if i > 2 else .985)
            o = lembar(lambda u, v, a0=a0, a1=a1, x0=x0, x1=x1, s=s: (lambda p: (p.x, p.y * s, p.z))(badan(x0 + (x1 - x0) * u, a0 + (a1 - a0) * v)), 60, 3, K[(i * 3 + (s > 0)) % 3], tebal=.09)
    for i in range(11): x = -4.8 + .96 * i; q = rad(80 if i % 3 else 62); pipa([(lambda p, t=t: (p.x, p.y * (.93 if t >= 0 else -.93), p.z + .07))(badan(x, abs(t))) for t in [-q + 2 * q * j / 20 for j in range(21)]], .085, K[i % 3], sisi=3)
    t = mat('ijuk', '#1d1712', .95, benjol=.9, frek=60, jarak=.02)
    for i in range(6): x = -4.3 + 1.7 * i; [_cincin(.16, (x, s * lebar(x) * .8, dasar(x) + .62), t, .035, (pi / 2, 0, .4 * i)) for s in (1, -1)]
    pipa([(-1.4 + .9 * cos(a) * (1 - .03 * a), -3.35 + .5 * sin(a) * (1 - .03 * a), .1 + .012 * a) for a in [.25 * j for j in range(76)]], .075, t); pipa([(-.55, -3.35, .16), (.6, -3.0, .1), (1.5, -3.4, .1), (2.6, -3.1, .1)], .075, t)
    pasir = mat('pasir', '#cdb183', .95, benjol=.5, frek=16, jarak=.04, ragam=.3, frek2=1.5); lembar(lambda u, v: (-22 + 44 * u, -14 + 34 * v, .16 * noise.noise(Vector((-22 + 44 * u, -14 + 34 * v, 0)) * .35) - .12 + .5 * max(0, abs(-14 + 34 * v) - 6.5) * .12), 160, 120, pasir)
    b = mat('papan nomor', '#fffdf6', .7); [kubus((.42, .04, .32), (x, y, .3), b, .01, (-.3, 0, r)) for x, y, r in ((3.9, -2.9, .2), (-4.6, -2.7, -.2))]; antara((3.9, -2.9, 0), (3.9, -2.9, .2), .02, baja())
    for x, y, s in ((-13, 15, 2.0), (-6, 18, 2.2), (4, 17, 2.1), (13, 16, 2.3)): pohon(x, y, 0, s)
    _siang((.5, .55, -.8), 3.0); kamera((-3.4, -11.2, 6.0), (.0, -.1, .75), 41); return dict(terang=.05)
def k11a_pemindai():
    """Pemindai rumah sakit berbentuk cincin besar dengan ranjang pasien."""
    p = mat('badan pemindai', '#f1f4f8', .3, lapis=.6); s = mat('sisi', '#d3dbe6', .4, lapis=.4); b = mat('biru', '#3f8fe0', .35, lapis=.5)
    N = 72; v, f = [], []
    for x in (-1.0, 1.0):
        for i in range(N): a = 2 * pi * i / N; v.append((x, 1.35 * cos(a), 3.0 + 1.35 * sin(a)))
        for i in range(N): a = 2 * pi * i / N; k = 1 / max(abs(cos(a)) ** 4 + abs(sin(a)) ** 4, 1e-9) ** .25; v.append((x, 3.0 * k * cos(a), 3.0 + 2.95 * k * sin(a)))
    for i in range(N):
        j = (i + 1) % N; f += [(i, j, N + j, N + i), (2 * N + j, 2 * N + i, 3 * N + i, 3 * N + j), (j, i, 2 * N + i, 2 * N + j), (N + i, N + j, 3 * N + j, 3 * N + i)]
    o = jala('gelang', v, f, p, sudut=35); q = o.modifiers.new('t', 'BEVEL'); q.width = .16; q.segments = 4; q.limit_method = 'ANGLE'
    for i in range(2): _cincin(1.62 + .1 * i, (-1.03, 0, 3.0), pijar('cincin cahaya', '#53b3ff', 1.6), .025, (0, pi / 2, 0))
    kubus((.06, .7, .5), (-1.05, -2.1, 4.6), mat('layar kecil', '#152238', .2, lapis=1), .04); kubus((7.6, 1.5, .22), (-3.4, 0, 2.3), mat('ranjang', '#e6ebf2', .4, lapis=.4), .1); kubus((7.0, 1.3, .26), (-3.4, 0, 2.5), mat('kasur', '#5b87b8', .8), .12); kubus((1.1, 1.0, .3), (-.7, 0, 2.72), mat('bantal', '#ffffff', .9), .14); kubus((2.6, 1.1, 2.1), (-4.9, 0, 1.15), s, .18)
    kubus((60, 40, .2), (0, 4, -.1), mat('lantai rs', '#cfdbe4', .25, lapis=.5), 0); kubus((60, .3, 24), (0, 6.5, 9), mat('dinding rs', '#e3ecef', .9), 0); kubus((60, .2, 1.0), (0, 6.3, 3.2), mat('pita', '#a9cfe6', .8), 0); [kubus((3.0, 1.2, .1), (x, 1, 9.6), pijar('lampu', '#ffffff', 5), .02) for x in (-5, 1)]
    langit([(-1, '#cfd9e2'), (0, '#f2f6fa'), (1, '#ffffff')], .7); lampu((-7, -8, 9), 900, 4, '#ffffff', (-1, 0, 2)); lampu((7, -5, 7), 300, 4, '#dcecff', (0, 0, 2)); kamera((-9.6, -9.2, 5.6), (-1.6, .3, 2.55), 40); return dict(terang=.0)

# ---------- pelajaran 5: spektrum ----------
def _kelapa_gelap(x, y, t, condong=.0, s=1):
    """Pohon kelapa sebagai bayangan hitam."""
    h = mat('siluet', '#0b0e18', .95); pipa([(x, y, 0), (x + condong * .3, y, t * .5), (x + condong, y, t)], .16 * s, h, ujung=lambda q: 1 - .4 * q); random.seed(int(x * 10) + 3)
    for i in range(11):
        a = 2 * pi * i / 11 + random.uniform(-.15, .15); L = random.uniform(1.9, 2.5) * s; u = Vector((cos(a), sin(a) * .7, 0)); p = Vector((x + condong, y, t))
        v, f = [], []; N = 14
        for j in range(N + 1):
            q = j / N; c = p + u * L * q + Vector((0, 0, .75 * s * sin(q * 2.2) - 1.25 * s * q ** 2.2)); w = Vector((-u.y, u.x, 0)) * .34 * s * sin(pi * min(1, q * .92 + .08)) ** .6; v += [c - w - Vector((0, 0, .22 * s * (1 - q))), c, c + w - Vector((0, 0, .22 * s * (1 - q)))]
        for j in range(N): f += [(3 * j, 3 * j + 1, 3 * j + 4, 3 * j + 3), (3 * j + 1, 3 * j + 2, 3 * j + 5, 3 * j + 4)]
        jala('daun kelapa', v, f, h)
def k11a_gerhana():
    """Gerhana Matahari total di atas padang tropis, dengan teleskop kuningan di depan."""
    langit([(-1, '#0a0c14'), (0, '#d9793f'), (.06, '#a85f55'), (.18, '#3a3a66'), (.45, '#141d42'), (1, '#090f28')], .75); bintang(260, 300, .45, 2.4); k = (0, -15, 2.2); M = (6.5, 60, 27)
    halo((M[0], 61, M[2]), 25, '#8fa9e8', .75, k); halo((M[0], 60.8, M[2]), 13, '#eef3ff', 3.6, k); random.seed(11); s = nyala_bahan('korona', '#f2f6ff', .8, .055, 1.0)
    for i in range(64): a = 2 * pi * i / 64 + random.uniform(-.07, .07); L = random.uniform(7.5, 14) * (1.25 if abs(sin(a)) < .5 else .8); p = Vector((M[0], 60.6, M[2])); u = Vector((cos(a), 0, sin(a))); antara(p + u * 4.4, p + u * L, 1.7, s, .10, seg=16).visible_shadow = False
    c = bola(5.0, (M[0], 59.5, M[2]), mat('bulan gelap', '#05070f', 1), seg=96); _cincin(5.03, (M[0], 59.4, M[2]), pijar('tepi', '#ffffff', 9), .13, (pi / 2, 0, 0)); [bola(.34 + .1 * i, (M[0] + 5.0 * cos(a), 59.2, M[2] + 5.0 * sin(a)), pijar('lidah', '#ff5d6e', 8), seg=16) for i, a in enumerate((.5, 2.3, 4.1))]
    lembar(lambda u, v: (-60 + 120 * u, -12 + 90 * v, .5 * noise.noise(Vector((u * 14, v * 9, 0))) - .35 + 1.8 * max(0, v - .55) * noise.noise(Vector((u * 5, 3, 0)))), 120, 60, mat('padang malam', '#141a22', .95, benjol=.4, frek=3, jarak=.1, ragam=.4)); [_kelapa_gelap(x, y, t, c, s) for x, y, t, c, s in ((-13, 14, 7.6, 1.1, 1.3), (-10.4, 17, 6.2, -.7, 1.2), (15.5, 20, 6.6, .8, 1.25), (-19, 24, 8, .6, 1.4))]
    b = mat('kuningan', '#d9a441', .22, logam=1); h = kayu('kaki teleskop', '#6b4123', '#3d2413'); P, u = Vector((-3.6, 0, 3.0)), Vector((.36, .74, .57)).normalized(); antara(P - u * 1.9, P + u * 2.3, .30, b); antara(P + u * 2.2, P + u * 2.6, .37, b); antara(P - u * 2.5, P - u * 1.9, .19, b); antara(P - u * 2.05, P - u * 1.85, .34, b); kubus((.7, .5, .5), tuple(P - u * 2.75), mat('kotak prisma', '#23262e', .4, lapis=.5), .06, (.6, 0, -.45)); antara((-3.6, 0, 2.2), (-3.6, 0, 2.95), .13, b)
    for a in (.4, 2.5, 4.6): antara((-3.6, 0, 2.3), (-3.6 + 1.25 * cos(a), 1.25 * sin(a), -.1), .085, h, .06)
    lampu((-9, -8, 5), 420, 3, '#ffcf9a', (-3.6, 0, 2.6)); lampu((6, -4, 9), 240, 4, '#c4d4ff', (-3.6, 0, 2.6)); kamera(k, (1.0, 10, 6.1), 30); return dict(terang=.1)
def _letusan(x, y, z, r, w, n=70, kuat=9, benih=1):
    """Satu letusan kembang api: garis cahaya yang memancar lalu melengkung turun."""
    random.seed(benih); m, t = pijar('letus' + w, w, kuat), pijar('ujung' + w, '#ffffff', kuat * 1.2); v, f = [], []
    for i in range(n):
        q = acos(1 - 2 * (i + .5) / n); a = i * 2.39996; u = Vector((sin(q) * cos(a), sin(q) * sin(a), cos(q))); L = r * random.uniform(.86, 1.06); K = 9; S = Vector((-u.y, u.x, 0)); S = S.normalized() if S.length > .01 else Vector((1, 0, 0)); T = u.cross(S)
        for j in range(K + 1):
            g = .24 + .76 * j / K; c = Vector((x, y, z)) + u * L * g - Vector((0, 0, .32 * r * g * g)); e = .013 * r * (.35 + .65 * j / K); b0 = len(v); v += [c + S * e, c + T * e, c - S * e, c - T * e]
            if j: f += [(b0 - 4 + d, b0 - 4 + (d + 1) % 4, b0 + (d + 1) % 4, b0 + d) for d in range(4)]
        if i % 3 == 0: bola(.03 * r, tuple(c), t, seg=8)
    jala('letusan', v, f, m).visible_shadow = False
def k11a_kembang_api():
    """Empat letusan kembang api, merah, hijau, biru, dan kuning, di atas kota tepi laut."""
    langit([(-1, '#03050c'), (0, '#1a2350'), (.25, '#0b1232'), (1, '#050818')], .6); bintang(200, 300, .4, 1.6); [_letusan(*p) for p in ((-6.6, 14, 12.2, 4.3, '#ff2f3a', 84, 7, 1), (5.9, 16, 13.0, 4.7, '#2fe06a', 84, 5, 2), (-.6, 18, 8.2, 3.2, '#3f7cff', 70, 9, 3), (11.6, 15, 7.4, 2.5, '#ffb21f', 60, 6, 4))]
    kubus((200, 120, .1), (0, 40, -.05), mat('laut malam', '#0b1530', .16, lapis=1, benjol=.5, frek=2.2, jarak=.12), 0); random.seed(6); x = -26
    g, j = mat('gedung malam', '#141a30', .9), pijar('jendela', '#ffd58a', 2.2)
    while x < 27:
        l, t = random.uniform(1.2, 2.6), random.uniform(1.2, 4.6) * (1.2 if abs(x) > 7 else .75); kubus((l, 2, t), (x + l / 2, 30, t / 2), g, .02)
        for a in range(int(l / .36)):
            for b in range(int(t / .42)):
                if random.random() < .42: kubus((.15, .04, .2), (x + .25 + a * .36, 28.97, .3 + b * .42), j, 0)
        x += l + random.uniform(.0, .5)
    for a, y, z, w in ((-6.6, 14, 12, '#ff5a5a'), (5.9, 16, 13, '#6dff9a'), (-.6, 18, 8, '#7aa2ff')): titik((a, y - 3, z), 900, w, 1.5)
    kamera((0, -13, 2.2), (.6, 14, 7.4), 27); return dict(terang=.1)

# ---------- pelajaran 6: gelombang elektron ----------
def _medali(x, y, tahun, w='#e0b04a', putar=0, pita='#2f4f9a'):
    with Kumpul() as g:
        e = mat('emas medali', w, .2, logam=1); silinder(1.7, .22, (0, 0, 0), e, .08, seg=96); _cincin(1.62, (0, 0, .23), e, .075); _cincin(1.3, (0, 0, .225), e, .03); _huruf(tahun, 1.12, (0, .02, .24), '#4a2c05', (0, 0, 0), tebal=.03); [bola(.055, (1.46 * cos(a), 1.46 * sin(a), .235), e, seg=12) for a in [2 * pi * i / 40 for i in range(40)]]
        _cincin(.26, (0, 1.9, .11), e, .06); q = mat('pita' + pita, pita, .6, benjol=.2, frek=30); lembar(lambda u, v: (-.45 + .9 * u + .5 * v * v, 1.95 + 2.2 * v, .12 + .28 * sin(3.1 * v) * (1 - .4 * v) + .05 * sin(8 * u)), 12, 40, q, tebal=.03)
    return induk(g.isi, (x, y, .02), (0, 0, putar))
def k11a_medali():
    """Dua medali emas berangka tahun 1906 dan 1937 di atas kain beludru."""
    b = mat('beludru', '#2a1744', .95, benjol=.25, frek=70, jarak=.004); lembar(lambda u, v: (-9 + 18 * u, -6 + 14 * v, .10 * noise.noise(Vector((u * 5, v * 4, 0))) - .10 + .25 * max(0, noise.noise(Vector((u * 2.4, v * 2.4, 5)))) * (abs(v - .45) > .3)), 120, 100, b)
    _medali(-2.35, -.55, '1906', putar=.10); _medali(2.35, -.35, '1937', putar=-.12, pita='#a3242a'); _gelap('#17101f', '#3a2a4f', '#6d5a88', .55); lampu((-5, 5, 8), 1500, 7, '#ffeccb', (0, 0, 0)); lampu((7, 3, 6), 700, 5, '#dfe5ff', (0, 0, 0)); lampu((0, -9, 5), 260, 4, '#ffffff', (0, 0, 0)); kamera((0, -4.9, 9.6), (0, .30, 0), 40); return dict(terang=.1)
def k11a_virus_em():
    """Beberapa virus berduri terlihat kelabu, seperti di layar mikroskop elektron."""
    random.seed(7); m, d = mat('virus kelabu', '#aeb1b6', .75, benjol=.6, frek=14, jarak=.03), mat('duri kelabu', '#d6d8dc', .7); kubus((40, 30, .2), (0, 0, -1.4), mat('dasar kelabu', '#4b4e54', .95, benjol=1, frek=5, jarak=.12, ragam=.6, gelap='#303338', frek2=2), 0)
    for x, y, r in ((-3.3, .7, 1.45), (.9, -.75, 1.25), (3.9, 1.25, 1.05), (-.9, 2.75, .8), (5.6, -1.9, .9), (-5.9, -2.0, 1.0)):
        bola(r, (x, y, 0), m, goyang=.05, seg=40); n = 54
        for i in range(n):
            q = acos(1 - 2 * (i + .5) / n); a = i * 2.39996 + x; u = Vector((sin(q) * cos(a), sin(q) * sin(a), cos(q)))
            if u.z > -.35: c = Vector((x, y, 0)); antara(c + u * r * .96, c + u * r * 1.22, .035 * r, d, seg=8); bola(.095 * r, tuple(c + u * r * 1.27), d, seg=12)
    langit([(-1, '#3a3c40'), (0, '#8b8e94'), (1, '#d9dbe0')], .5); lampu((-6, -4, 6), 520, 2.4, '#ffffff', (0, 0, 0)); lampu((6, 6, 4), 160, 3, '#ffffff', (0, 0, 0)); kamera((0, -3.4, 12.0), (0, .25, 0), 42); return dict(terang=.0)

# ---------- pelajaran 7: orbital ----------
def k11a_kipas():
    """Kipas angin meja yang menyala. Bilahnya terlihat sebagai piringan samar."""
    k, h = baja('kawat', '#d9dee7', .22), mat('badan kipas', '#2f8f8a', .3, lapis=.7); c = Vector((0, 0, 4.15)); b = mat('bilah samar', '#1f9a93', .5, alfa=.13)
    for r, y in ((2.62, 0), (2.62, -.5), (2.3, -.78), (1.75, -.94), (1.15, -1.02), (.62, -1.05)): _cincin(r, (0, y, c.z), k, .035 if r < 2.6 else .06, (pi / 2, 0, 0))
    for i in range(26): a = 2 * pi * i / 26; pipa([(r * cos(a), y, c.z + r * sin(a)) for r, y in ((.55, -1.05), (1.4, -1.0), (2.2, -.82), (2.6, -.45), (2.62, 0))], .018, k, sisi=2)
    bubut([(0, -.12), (.5, -.1), (.52, 0), (0, .02)], h, (0, -1.06, c.z), rot=(pi / 2, 0, 0)); bubut([(0, 0), (.7, .05), (.85, .4), (.7, 1.3), (.3, 1.6), (0, 1.62)], h, (0, .35, c.z), rot=(-pi / 2, 0, 0))
    for j in range(42):   # tiga bilah, dipotret di banyak sudut sekaligus
        a = 2 * pi / 3 * j / 14; q = [lembar(lambda u, v, a=a: ((.45 + 1.95 * u) * cos(a + (v - .5) * (1.15 - .35 * u)), -.42 + .3 * (v - .5), c.z + (.45 + 1.95 * u) * sin(a + (v - .5) * (1.15 - .35 * u))), 10, 8, b)]; q[0].visible_shadow = False
    antara((0, .55, 3.2), (0, .55, .5), .17, h, .22); bubut([(0, 0), (1.7, 0), (1.72, .16), (1.2, .34), (.35, .55), (0, .56)], h, (0, .4, .0)); [silinder(.17, .1, (x, -.95, .27), mat('tombol', w, .4, lapis=.5), .03, (.35, 0, 0)) for x, w in ((-.45, '#f4f6f9'), (0, '#f4f6f9'), (.45, '#e8b23a'))]
    kubus((40, 14, .3), (0, 1, -.15), kayu('meja', '#d9a566', '#a9743f', .7, 'X', .4, .3), .05); kubus((40, .3, 20), (0, 5.2, 8), mat('dinding', '#f0e2c8', .95), 0); t = mat('tirai', '#f7f3ea', .9, sss=.3); lembar(lambda u, v: (3.4 + 4.6 * u - 1.2 * v * (1 - v) * 1.4, 4.7 + .22 * sin(26 * u) - 1.0 * (1 - v) ** 2 * (1 - u), 1.0 + 8.6 * v), 90, 40, t)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -6, 9), 950, 3.5, '#fff0d8', (0, 1, 2)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 2)); kamera((-3.2, -13.6, 5.0), (.5, 0, 3.62), 37); return dict(terang=.05)
def k11a_pagar_kuantum():
    """Permukaan tembaga dengan 48 atom besi melingkar. Di dalamnya terlihat riak gelombang elektron."""
    n = bpy.data.materials.new('riak'); n.use_nodes = True; N, l = n.node_tree.nodes, n.node_tree.links; p = N['Principled BSDF']; g, s, r = N.new('ShaderNodeNewGeometry'), N.new('ShaderNodeSeparateXYZ'), N.new('ShaderNodeValToRGB'); m = N.new('ShaderNodeMapRange'); m.inputs['From Min'].default_value, m.inputs['From Max'].default_value = -.35, 1.3
    e = r.color_ramp.elements; e[0].position, e[0].color = 0, warna('#1b2a6b'); e[1].position, e[1].color = 1, warna('#ffe08a'); [setattr(r.color_ramp.elements.new(q), 'color', warna(w)) for q, w in ((.22, '#2f62d9'), (.42, '#c24a86'), (.68, '#f08a3c'))]
    l.new(g.outputs['Position'], s.inputs[0]); l.new(s.outputs['Z'], m.inputs['Value']); l.new(m.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .32; p.inputs['Coat Weight'].default_value = .4
    R, K = 5.0, 48; A = [(R * cos(2 * pi * i / K), R * sin(2 * pi * i / K)) for i in range(K)]; J = lambda x: sum((-1) ** k * (x / 2) ** (2 * k) / (math.factorial(k) ** 2) for k in range(26)) if x < 13 else 0
    def z(x, y):
        d = hypot(x, y); a = atan2(y, x); i = round(a / (2 * pi / K)) % K; q = sum(exp(-((x - A[(i + t) % K][0]) ** 2 + (y - A[(i + t) % K][1]) ** 2) / .045) for t in (-1, 0, 1)); return 1.25 * q + (.62 * J(d * 2.33) ** 2 * (1 if d < .8 else 1.7) if d < R - .15 else 0) + (.05 * sin(3.4 * d) / (d - R + 1.2) if d > R + .3 else 0)
    lembar(lambda u, v: (-9 + 18 * u, -8 + 16 * v, z(-9 + 18 * u, -8 + 16 * v)), 520, 460, n); _gelap('#0a0d1a', '#1c2444', '#46568c', .7); lampu((-8, -4, 7), 900, 3, '#fff2dc', (0, 0, 0)); lampu((8, 5, 6), 420, 3, '#9fc0ff', (0, 0, 0)); kamera((0, -10.4, 8.4), (0, -.35, .1), 44); return dict(terang=.1)

# ---------- pelajaran 8: bilangan kuantum ----------
def k11a_asrama():
    """Asrama empat lantai pada senja hari. Beberapa jendelanya menyala, dan setiap lantai diberi nomor."""
    d, l = mat('dinding asrama', '#efdcc0', .85, benjol=.15, frek=20), mat('lis', '#c9643f', .7); random.seed(9); W, T = 11.4, 1.95; kubus((W, 4, 4 * T + .3), (0, 2, 2 * T + .15), d, .04); g, j, k = mat('kaca malam', '#25304f', .15, lapis=1), pijar('jendela', '#ffd486', 2.6), mat('kusen', '#ffffff', .6)
    for a in range(5): kubus((W + .5, .55, .16), (0, -.12, a * T + .12), l, .03)
    for a in range(4):
        for i in range(6):
            x = -4.1 + 1.72 * i
            if a == 0 and i == 5: continue
            kubus((1.16, .12, 1.12), (x, -.02, a * T + 1.18), k, .02); kubus((1.0, .14, .96), (x, -.03, a * T + 1.18), j if (a * 6 + i) % 5 in (0, 2) or (a, i) == (2, 3) else g, .01); kubus((.05, .18, .98), (x, -.04, a * T + 1.18), k, 0); kubus((1.3, .3, .07), (x, -.14, a * T + .58), k, .01)
        silinder(.36, .06, (-5.25, -.02, a * T + 1.2), mat('papan nomor', '#2f62d9', .5), .01, (pi / 2, 0, 0)); _huruf(str(a + 1), .46, (-5.25, -.10, a * T + 1.2), '#ffffff')
    kubus((1.3, .16, 1.62), (4.5, -.04, .93), kayu('pintu', '#7a4a2a', '#4a2b18', 1, 'Z'), .03); kubus((1.9, 1.0, .1), (4.5, -.5, 1.88), l, .03); bola(.12, (4.5, -.45, 1.75), pijar('lampu pintu', '#ffe0a0', 9)); titik((4.5, -.8, 1.6), 60, '#ffcf8a', .15)
    for s in (-1, 1): kubus((W + 1.1, 2.75, .14), (0, 2 + s * 1.12, 4 * T + .95), mat('genting', '#a34a30', .8, ragam=.5, frek2=3), .03, (s * -.5, 0, 0))
    _padang('#3f5a3a', '#2c4230'); kubus((2.0, 14, .06), (4.5, -7, .02), mat('jalan', '#8d8478', .95), .02); [pohon(x, y, 0, s, '#3f6a3e') for x, y, s in ((-7.6, -1.6, 1.4), (8.2, .2, 1.7), (-10.5, 4, 2.2), (12, 6, 2.4))]; [bola(.42, (x, -.75, .3), mat('semak', '#3c6b3c', .9, benjol=.8, frek=4, jarak=.15), (1.2, .8, .9), goyang=.2, seg=24) for x in (-4.6, -3.2, -1.8, -.4, 1.0, 2.4)]
    langit([(-1, '#2c2f45'), (0, '#f3a56a'), (.12, '#d98a86'), (.35, '#6a6fae'), (1, '#27346e')], .75); matahari((.6, .5, -.35), .7, '#ffb27a', 8); lampu((-9, -11, 9), 700, 5, '#cfd8ff', (0, 0, 3)); kamera((-4.6, -16.6, 3.8), (.15, 0, 4.0), 33); return dict(terang=.15)

# ---------- 9. kunci kamar ----------
def _anak_kunci(x, z, w, s=1):
    """Anak kunci kuningan yang tergantung di kait, dengan gantungan bulat berwarna."""
    k = mat('kuningan', '#d9b35a', .25, logam=1)
    with Kumpul() as g:
        pipa([(.13 * cos(a), 0, -.16 + .13 * sin(a)) for a in [2 * pi * i / 20 for i in range(20)]], .028, k, True); cakram(0, -.03, -.42, .15, .05, k, .015); kubus((.07, .05, .5), (0, 0, -.76), k, .015); [kubus((.13, .045, .07), (.07, 0, -.86 - q * .11), k, .01) for q in range(2)]
        cakram(.24, -.05, -.44, .17, .05, mat('gantungan' + w, w, .35, lapis=.6), .02)
    return induk(g.isi, (x, -.24, z), (0, .06 * ((int(x * 7) + int(z * 5)) % 3 - 1), 0), s)
def k11a_kunci():
    """Papan kunci asrama: tiap baris satu subkulit, makin ke atas makin mahal. Kunci di empat baris bawah sudah diambil."""
    kubus((13.4, .3, 7.4), (0, .2, 3.9), kayu('papan', '#9a6538', '#5f3a1f', .55, 'X', .45, .3), .08); [kubus((13.9, .5, .3), (0, .1, z), kayu('bingkai', '#6f4526', '#40260f', .8, 'X'), .06) for z in (.25, 7.55)]; [kubus((.3, .5, 7.6), (x, .1, 3.9), kayu('bingkai', '#6f4526', '#40260f', .8, 'Z'), .06) for x in (-6.85, 6.85)]
    B = [('1s', 1, '#f08a3c'), ('2s', 1, '#f08a3c'), ('2p', 3, '#2f9e74'), ('3s', 1, '#f08a3c'), ('3p', 3, '#2f9e74'), ('4s', 1, '#f08a3c'), ('3d', 5, '#3f7fe0')]; kait = mat('kait', '#c9cfda', .25, logam=1); z0 = 1.18
    for i, (nama, n, w) in enumerate(B):
        kolom = -4.7 if nama[1] == 's' else (-2.1 if nama[1] == 'p' else 1.75); z = z0 + .93 * i
        kubus((1.05, .08, .62), (kolom - 1.0, 0, z - .24), mat('label', '#fbf4e2', .7), .03); _huruf(nama, .56, (kolom - 1.0, -.055, z - .25), '#24304f')
        for j in range(n): x = kolom + .92 * j; pipa([(x, .06, z), (x, -.22, z - .02), (x, -.3, z - .06), (x, -.3, z + .06)], .035, kait); (_anak_kunci(x, z, w, 1.3) if i > 4 or (i == 4 and j > 0) else None)
    kubus((40, .3, 20), (0, .5, 6), mat('dinding', '#e8dcc4', .9, benjol=.12, frek=14), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .45); lampu((-7, -7, 11), 1000, 2.6, '#fff0d8', (0, 0, 3.5)); lampu((8, -5, 5), 260, 5, '#dbe8ff', (0, 0, 3.5)); kamera((-1.6, -17.0, 4.4), (.0, 0, 3.9), 43); return dict(terang=.1)

# ---------- 10. bangku bus, oksigen cair ----------
def _duduk(x, y, baju, rambut, s=1, putar=0):
    """Penumpang duduk dilihat dari belakang atas: badan, lengan, dan kepala saja."""
    with Kumpul() as g:
        b, k, r = mat('baju' + baju, baju, .8, benjol=.15, frek=18), mat('kulit', '#c98d62', .55, sss=.15), mat('rambut' + rambut, rambut, .75, benjol=.5, frek=9, jarak=.04); antara((0, 0, .75), (0, .02, 1.45), .33, b, .27, tumpul=0); bola(.29, (0, .02, 1.5), b, (1.25, .85, .7)); [antara((q * .33, .02, 1.45), (q * .4, .3, .98), .115, b, .1, tumpul=0) for q in (-1, 1)]; [antara((q * .4, .3, .98), (q * .2, .62, .95), .085, k, .075, tumpul=0) for q in (-1, 1)]
        antara((0, .02, 1.6), (0, .03, 1.85), .11, k, tumpul=0); bola(.27, (0, .05, 2.06), k, (.92, .98, 1.08)); bola(.292, (0, -.02, 2.12), r, (.98, .98, 1.02), goyang=.05)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def k11a_bus():
    """Bagian dalam bus tanpa atap, dilihat dari belakang atas. Setiap bangku untuk dua orang baru diisi satu penumpang."""
    lantai, biru, busa, rangka, d = mat('lantai bus', '#5b6580', .7), mat('jok', '#2f62d9', .75, benjol=.2, frek=26), mat('sandaran kepala', '#f0a03a', .7), mat('rangka', '#c3c8d2', .3, logam=.8), mat('dinding bus', '#f1eee4', .45, lapis=.3)
    kubus((6.7, 15, .2), (0, 1.6, -.1), lantai, .02); kubus((1.0, 15, .03), (0, 1.6, .02), mat('karpet', '#39415a', .95), .0); kaca_ = kaca_jernih('kaca bus', '#a9d3ea', .5)
    for s in (-1, 1):
        kubus((.22, 15, 1.15), (s * 3.35, 1.6, .55), d, .05); kubus((.2, 15, .18), (s * 3.35, 1.6, 2.5), d, .05); [kubus((.2, .2, 1.5), (s * 3.35, y, 1.8), d, .03) for y in (-5.8, -2.2, 1.4, 5.0, 8.7)]
    P = ['#e0523f', '#f0b429', '#37a06b', '#8a5fd6', '#f2f2ee', '#3fa7c9', '#d96a9a', '#6a7a94']; R = ['#2a1d18', '#1d1512', '#3a271d', '#4a3426']; i = 0
    for y in (-3.2, -.6, 2.0, 4.6):
        for s in (-1, 1):
            x = s * 1.95; kubus((2.1, .95, .3), (x, y, .62), biru, .12); kubus((2.1, .26, 1.05), (x, y - .56, 1.1), biru, .1, (.1, 0, 0)); [kubus((.62, .22, .26), (x + q * .52, y - .63, 1.7), busa, .09, (.1, 0, 0)) for q in (-1, 1)]; [kubus((.1, .7, .5), (x + q * .8, y, .25), rangka, .02) for q in (-1, 1)]
            _duduk(x + s * .52, y - .05, P[i % 8], R[i % 4], 1.06, 0); i += 1
    [antara((q * .82, y - .55, 2.02), (q * .82, y - .55, 2.9), .035, mat('tiang kuning', '#f2c230', .4, lapis=.5), tumpul=0) for q in (-1, 1) for y in (-3.2, 2.0)]
    kubus((6.7, .25, 1.2), (0, 9.0, .6), d, .05); kubus((1.7, .9, 1.5), (-1.7, 8.0, .75), mat('dasbor', '#2b3142', .6), .15); langit([(-1, '#9fb4c9'), (0, '#eef4fb'), (1, '#ffffff')], .75); matahari((.45, .4, -.9), 2.2, '#fff1dc', 6); lampu((-5, -7, 10), 500, 5, '#fff2de', (0, 1, 1)); kubus((60, 60, .1), (0, 0, -1.2), mat('aspal', '#8b93a3', .95), 0)
    kamera((0, -8.6, 13.4), (0, .55, .6), 37); return dict(terang=.05)
def k11a_oksigen_cair():
    """Cairan biru pucat tertahan di sela dua kutub magnet, dengan kabut dingin yang turun."""
    besi, tembaga = mat('besi kutub', '#8c95a5', .3, logam=1), mat('kumparan', '#c8703a', .35, logam=.8)
    for s in (-1, 1):
        silinder(1.55, 2.3, (s * 3.5, 0, 2.6), tembaga, .1, (0, s * pi / 2, 0)); [pipa([(s * (1.5 + .23 * i + 2.0), 1.56 * cos(a), 2.6 + 1.56 * sin(a)) for a in [2 * pi * j / 40 for j in range(40)]], .11, tembaga, True) for i in range(10)]
        bubut([(0, -1), (1.15, -1), (1.15, .5), (.62, 1.35), (0, 1.35)], besi, (s * 1.95, 0, 2.6), rot=(0, -s * pi / 2, 0), sudut=30)
    kubus((9.6, 1.6, .8), (0, .3, .4), mat('kaki magnet', '#39435a', .45, lapis=.3), .1); [kubus((1.0, 1.5, 2.2), (s * 4.3, .3, 1.6), mat('kaki magnet', '#39435a', .45, lapis=.3), .1) for s in (-1, 1)]
    cair = mat('oksigen cair', '#8fc6f2', .04, lapis=1, alfa=.86); bola(.62, (0, 0, 2.58), cair, (1.12, .85, .98), goyang=.07, frek=1.4); bola(.3, (.05, 0, 1.86), cair, (.8, .8, 1.2), goyang=.1); bola(.13, (.02, -.05, 1.36), cair, (.8, .8, 1.2))
    _tabung = kaca_jernih('kaca dewar', '#cfe4f2', .8); antara((-1.55, -.2, 5.7), (-.25, -.1, 4.0), .46, _tabung, .36, tumpul=0); antara((-1.5, -.2, 5.63), (-.45, -.12, 4.26), .34, cair, .24, tumpul=0); antara((-.2, -.1, 3.95), (-.04, -.05, 3.05), .07, cair, .05, tumpul=0)
    [kepulan(x, y, z, .9, r, '#dfe9f5', 6, (a, 0), .16, b) for x, y, z, r, a, b in ((-.5, -.3, .95, .5, -.5, 1), (.5, -.2, 1.0, .45, .5, 2))]
    kubus((40, 14, .4), (0, 0, -.2), mat('meja lab', '#59657e', .4, lapis=.3), .04); kubus((40, .3, 20), (0, 6, 8), mat('dinding lab', '#7f8fae', .9), 0); langit([(-1, '#33405c'), (0, '#c3d0e6'), (1, '#eef3ff')], .45); lampu((-6, -7, 9), 800, 3, '#fff3e0', (0, 0, 2.5)); lampu((7, -5, 5), 300, 4, '#cfe0ff', (0, 0, 2.5)); kamera((0, -11.4, 4.3), (0, 0, 2.75), 44); return dict(terang=.1)

# ---------- 11. kursi bioskop ----------
def k11a_bioskop():
    """Kursi bioskop dilihat dari arah layar. Bola biru sudah duduk berurutan; bola jingga di kursi terakhir yang terisi."""
    jok, gelap = mat('jok bioskop', '#b32a36', .7, benjol=.15, frek=24), mat('lantai bioskop', '#231b2c', .8)
    urut = 0
    for r in range(4):
        n = (5, 6, 7, 8)[r]; z = r * .72; y = r * 1.75; kubus((26, 1.8, .3 + z), (0, y, (.3 + z) / 2 - .3), mat('undak', '#3a2d47', .75), .03); kubus((26, .06, .07), (0, y - .92, z - .02), pijar('lampu undak', '#ffb15a', 1.4), 0)
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.55; kubus((1.2, 1.0, .34), (x, y, z + .55), jok, .13); kubus((1.24, .32, 1.35), (x, y + .5, z + 1.15), jok, .13, (-.12, 0, 0)); [kubus((.17, .95, .16), (x + q * .7, y - .02, z + .92), mat('sandaran tangan', '#2b2233', .5), .05) for q in (-1, 1)]; kubus((.9, .7, .5), (x, y, z + .2), gelap, .02)
            if urut < 14: w = '#f39a2b' if urut == 13 else '#2f62d9'; bola(.52, (x, y - .05, z + 1.2), mat('penonton' + w, w, .25, lapis=.8, pijar=.12)); [bola(.075, (x + q * .16, y - .52, z + 1.32), mat('mata', '#ffffff', .3), (1, .5, 1.25), 20) for q in (-1, 1)]; [bola(.04, (x + q * .16, y - .565, z + 1.31), mat('biji mata', '#141824', .2), seg=16) for q in (-1, 1)]
            urut += 1
    kubus((30, .3, 14), (0, 8.2, 5), mat('dinding bioskop', '#3b2947', .85), 0); [kubus((.5, .2, 5.5), (x, 7.9, 4.5), mat('panel', '#5a3b66', .8), .05) for x in range(-14, 15, 2)]; [titik((x, 7.4, 6.4), 60, '#ffb673', .15) for x in (-9, 0, 9)]
    langit([(-1, '#15111f'), (0, '#2f2742'), (1, '#4b4a78')], .5); lampu((0, -10, 6), 900, 6, '#dfe9ff', (0, 2, 1.6)); lampu((-8, -4, 9), 320, 3, '#ffd9b0', (0, 2, 1)); kamera((-2.6, -11.2, 4.6), (.1, 1.4, 1.75), 38); return dict(terang=.25)

# ---------- 12. krom dan tembaga ----------
def k11a_keran():
    """Keran berlapis krom di dinding ubin, disambung ke pipa tembaga yang terlihat di bawahnya."""
    krom, tembaga = mat('krom', '#dfe5ee', .06, logam=1), mat('tembaga', '#c9743e', .22, logam=1, ragam=.25, gelap='#9a5228'); random.seed(4)
    for i in range(-9, 10):
        for j in range(8): kubus((1.44, .2, 1.44), (i * 1.5, 1.2, .75 + j * 1.5 - 1.5), mat('ubin %d' % ((i * 3 + j) % 3), ('#e9f1f2', '#dfeaec', '#f3f7f7')[(i * 3 + j) % 3], .15, lapis=.8), .05)
    kubus((40, .2, 20), (0, 1.32, 4), mat('nat', '#c5cfd1', .9), 0)
    silinder(.62, .16, (.3, 1.0, 4.9), krom, .05, (pi / 2, 0, 0)); pipa([(.3, 1.0, 4.9), (.3, .1, 4.9), (.3, -.9, 4.9), (.3, -1.6, 4.85), (.3, -1.95, 4.5), (.3, -2.0, 3.95)], .3, krom); silinder(.36, .28, (.3, -2.0, 3.72), krom, .05); silinder(.42, .75, (.3, -.35, 5.0), krom, .06); silinder(.14, .5, (.3, -.35, 5.7), krom, .03)
    [antara((.3, -.35, 6.15), (.3 + .95 * cos(a), -.35 + .95 * sin(a), 6.2), .13, krom, .17, tumpul=0) for a in (.3, .3 + pi / 2, .3 + pi, .3 + 3 * pi / 2)]; [bola(.2, (.3 + .95 * cos(a), -.35 + .95 * sin(a), 6.2), krom, seg=32) for a in (.3, .3 + pi / 2, .3 + pi, .3 + 3 * pi / 2)]; bola(.26, (.3, -.35, 6.22), krom, (1, 1, .7))
    pipa([(-9, .75, 2.4), (-3.4, .75, 2.4), (-2.55, .75, 2.4), (-2.2, .75, 2.75), (-2.2, .75, 3.6), (-2.2, .75, 4.55), (-1.85, .75, 4.9), (-1.0, .75, 4.9), (.0, .75, 4.9)], .23, tembaga); [silinder(.33, .5, p, tembaga, .05, r) for p, r in (((-3.6, .75, 2.4), (0, pi / 2, 0)), ((-2.2, .75, 3.4), (0, 0, 0)), ((-1.35, .75, 4.9), (0, pi / 2, 0)))]; [pipa([(x, 1.1, z + .32), (x, .42, z + .3), (x, .42, z - .3), (x, 1.1, z - .32)], .05, krom) for x, z in ((-5.2, 2.4), (-7.6, 2.4))]
    tetes = mat('air', '#cfe8f7', .02, lapis=1, alfa=.75); bola(.13, (.3, -2.0, 3.28), tetes, (.9, .9, 1.25)); bola(.11, (.3, -2.0, 2.3), tetes, (.9, .9, 1.2))
    langit([(-1, '#b9c6cf'), (0, '#ffffff'), (.5, '#e4eefb'), (1, '#9fb6d6')], .7); lampu((-6, -8, 9), 900, 3, '#fff2de', (0, 0, 4)); lampu((7, -6, 6), 380, 4, '#dbe8ff', (0, 0, 4)); kubus((3, .1, 6), (-7, -9, 6), pijar('kotak lampu', '#ffffff', 2.5), 0); kamera((3.6, -9.6, 5.7), (-1.05, .0, 4.2), 44); return dict(terang=.05)
def _permata(x, y, r, w, w2, putar=.2, kotak=False):
    """Batu permata berpotongan: meja datar di atas, mahkota, dan paviliun yang meruncing ke bawah."""
    n = 4 if kotak else 8; bm = bmesh.new(); L = []; R = [(0.0, -.62)] if not kotak else [(.12, -.5)]
    for k, (q, z, geser) in enumerate(((.55, .34, 0), (.82, .20, .5), (1.0, 0, 0), (1.0, -.06, 0), (.62, -.36, .5), (.10, -.66, 0))):
        m_ = n * 2 if not kotak else 8; ring = []
        for i in range(m_):
            a = 2 * pi * (i + (geser if not kotak else 0)) / m_ + putar
            if kotak: a = 2 * pi * (i // 2) / 4 + (.30 if i % 2 else -.30) + pi / 4; px, py = q * cos(a) * 1.0, q * sin(a) * .78; ring.append(bm.verts.new((r * px, r * py, r * z)))
            else: ring.append(bm.verts.new((r * q * cos(a), r * q * sin(a), r * z)))
        L.append(ring)
    for a, b in zip(L, L[1:]):
        for i in range(len(a)): j = (i + 1) % len(a); bm.faces.new((a[i], a[j], b[j], b[i]))
    bm.faces.new(L[0]); bm.faces.new(L[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return dari_bm('permata', bm, mat('permata' + w, w, .02, lapis=1, tembus=.55, ior=1.75, ragam=.35, gelap=w2, frek=1.6), (0, 0, 0), (0, 0, 0), False)
def k11a_permata():
    """Rubi merah bundar dan zamrud hijau persegi di atas kain beledu hitam."""
    beledu = mat('beledu', '#171a26', .95, benjol=.35, frek=30, jarak=.03); lembar(lambda u, v: (-11 + 22 * u, -6 + 16 * v, .13 * sin(u * 17 + v * 5) + .10 * sin(v * 15 - u * 7) + max(0, v - .6) ** 2 * 26), 120, 100, beledu)
    a = _permata(0, 0, 1.75, '#c4122e', '#5f0416', .2); a.location = (-2.35, .2, 1.32); a.rotation_euler = (.42, .16, .3); b = _permata(0, 0, 1.85, '#0f9a5a', '#04402a', 0, True); b.location = (2.35, .1, 1.18); b.rotation_euler = (.44, -.12, -.35)
    for x, w in ((-2.35, '#ff3650'), (2.35, '#3dffa2')): titik((x, 1.4, .8), 40, w, .3)
    [bola(.07, (x, y, .16), mat('serpih', '#ffffff', .02, lapis=1, tembus=.9), seg=12) for x, y in ((-.4, -1.6), (.5, -2.3), (4.7, -1.2), (-4.7, -1.4), (.1, 1.5))]
    langit([(-1, '#10131f'), (0, '#3a4668'), (.45, '#cfdcf5'), (1, '#ffffff')], .7); lampu((-5, -5, 8), 700, 1.6, '#fff4e2', (0, 0, 1)); lampu((5, -3, 7), 500, 1.4, '#e6efff', (0, 0, 1)); lampu((0, 6, 6), 400, 2, '#ffffff', (0, 0, 1)); kamera((0, -9.4, 6.5), (.15, .1, 1.0), 40); return dict(terang=.15)
