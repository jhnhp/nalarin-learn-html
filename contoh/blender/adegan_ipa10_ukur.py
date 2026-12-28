"""IPA Kelas 10 bab 1, Sistem Pengukuran. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
import os
from kit import *
from kit import teks as _teks
from adegan_fisika import pohon, cemara
from adegan_gerak import _selesai, cakram, profil
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def tulis(isi, ukuran, pos, m, rot=(pi / 2, 0, 0), **o): return _teks(isi, ukuran, pos, m, rot, huruf=HURUF, **o)
def baja(nama='baja', w='#c6ccd6', kasar=.24): return mat(nama, w, kasar, logam=1)
def _lab(): _meja_studio('#e9e4da', '#d3cabb')

# ---------- pelajaran 1: kenapa harus mengukur ----------
def i10_tongkat():
    """Satu papan diukur dengan tiga tongkat yang panjangnya berbeda."""
    kubus((9.2, 1.3, .22), (0, 2.3, .11), kayu('papan', '#d9a566', '#a9743f', 1, 'X', .45, .3), .05)
    for n, (L, w, y) in enumerate(((1.84, '#d9493a', .75), (2.3, '#2f62d9', -.35), (3.07, '#37a06b', -1.45))):
        for i in range(round(9.2 / L)):
            kubus((L - .07, .5, .2), (-4.6 + L * (i + .5), y, .1), mat('tongkat' + w, campur(w, '#ffffff', .12 if i % 2 else .3), .5, lapis=.3), .06)
    random.seed(2)
    for x, y, r in ((6.1, 1.6, .5), (6.6, -.8, -.4)): pipa([(x + .55 * cos(a) * (1 - a / 60), y + .55 * sin(a) * (1 - a / 60), .08 + .012 * a) for a in [i * .4 for i in range(60)]], .07, mat('tali', '#cdb083', .9, benjol=.5, frek=40))
    _meja_studio(); kamera((-.6, -10.8, 7.6), (.35, .35, 0), 38); return dict(terang=.1)
def _teropong(x, y, z, s=1):
    """Alat ukur sudut kuningan di atas kaki tiga."""
    k = mat('kuningan', '#d9a441', .25, logam=1); w = kayu('kaki', '#8a5a34', '#5d3a20', 1, 'Z')
    with Kumpul() as g:
        for i in range(3): a = 2 * pi * i / 3 + .5; antara((.95 * cos(a), .95 * sin(a), 0), (.12 * cos(a), .12 * sin(a), 2.0), .055, w)
        silinder(.32, .1, (0, 0, 2.0), k); silinder(.5, .05, (0, 0, 2.18), k); silinder(.07, .5, (0, 0, 2.1), k)
        antara((-.62, 0, 2.62), (.55, 0, 2.72), .11, k, .13); antara((.55, 0, 2.72), (.68, 0, 2.73), .16, k); antara((-.75, 0, 2.61), (-.62, 0, 2.62), .07, k); pipa([(.36 * cos(a), .0, 2.6 + .36 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]], .025, k, siklik=True)
    return induk(g.isi, (x, y, z), (0, 0, .25), s)
def i10_survei():
    """Alat ukur sudut di bukit, menghadap menara gereja di kejauhan."""
    _padang('#9cc07a', '#7ba55a', -.1); bola(9, (-5, 2, -8.1), mat('bukit', '#8db968', .95, ragam=.3, gelap='#6f9e4d', frek=2), (1.5, 1.1, 1)); _teropong(-2.4, -1.6, .55, 1.0)
    b, a = mat('batu', '#e2d3b6', .85, benjol=.25, frek=5), mat('atap', '#6f7f94', .6)
    kubus((1.5, 1.5, 4.4), (5.2, 15, 2.2), b, .04); jala('puncak', [(4.35, 14.15, 4.4), (6.05, 14.15, 4.4), (6.05, 15.85, 4.4), (4.35, 15.85, 4.4), (5.2, 15, 8)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], a, halus=False)
    kubus((4.2, 2.2, 2.0), (8.0, 15, 1.0), b, .04); jala('atap', [(5.9, 13.8, 2), (10.2, 13.8, 2), (10.2, 16.2, 2), (5.9, 16.2, 2), (5.9, 15, 3.5), (10.2, 15, 3.5)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], a, halus=False)
    for z in (1.4, 2.7): kubus((.35, .06, .7), (5.2, 14.24, z), mat('jendela', '#4a5568', .4), .02)
    [pohon(x, y, 0, s) for x, y, s in ((1.0, 17, 1.0), (12.5, 18, 1.2), (-3, 22, 1.3), (15, 13, 1.1))]; [cemara(x, 34, 0, 6) for x in (-18, -8, 1, 9, 20)]
    _siang(); kamera((-3.6, -8.2, 3.6), (.9, 5, 2.95), 34); return dict(terang=.1)
def i10_platina():
    """Batang logam mulia di kotak berlapis beludru."""
    k = kayu('kotak', '#7a4526', '#4a2714', 1, 'X', .35, .5); b = mat('beludru', '#2a3f86', .95, benjol=.3, frek=60); kubus((8, 2.3, .5), (0, 0, .25), k, .06); kubus((7.5, 1.8, .1), (0, 0, .5), b, .03)
    t = kubus((8, 2.3, .4), (0, 1.75, 1.35), k, .06, (rad(-72), 0, 0)); kubus((7.5, 1.85, .06), (0, 1.54, 1.29), b, .02, (rad(-72), 0, 0))
    kubus((6.7, .62, .16), (0, -.05, .63), baja('platina', '#e6e6ea', .12), .02); [silinder(.08, .06, (x, -1.17, .3), mat('kunci', '#d9a441', .25, logam=1), .01, (pi / 2, 0, 0)) for x in (-2.4, 2.4)]
    antara((2.9, -2.2, .1), (5.2, -1.5, .1), .06, kayu('pena', '#5d3a20', '#3d2413')); kubus((2.2, 1.6, .02), (4.6, -2.0, .02), mat('kertas', '#f6ecd2', .9), .005, (0, 0, .25))
    _meja_studio('#c99a68', '#94633a'); kamera((-3.0, -7.6, 5.0), (.2, .1, .55), 42); return dict(terang=.05)
def i10_laser():
    """Berkas laser yang dipantulkan cermin di meja optik."""
    m = mat('meja optik', '#30343d', .45, logam=.6); kubus((16, 9, .3), (0, 1, -.15), m, .04)
    for i in range(-15, 16):
        for j in range(-6, 11): silinder(.045, .01, (i * .5, j * .5, 0), mat('lubang', '#0c0e12', .8), 0, seg=12)
    kubus((2.2, .9, .8), (-5.2, -1.0, .85), mat('laser', '#e8ebf0', .35, lapis=.4), .08); kubus((2.0, .5, .45), (-5.2, -1.0, .22), mat('dudukan', '#1c1f26', .5), .03); cakram(-4.05, -1.0, .85, .01, .01, m)
    r = pijar('berkas', '#ff2a2a', 6)
    def cermin(x, y, a): kubus((.12, .9, .9), (x, y, .85), baja('cermin', '#eef2f8', .03), .02, (0, 0, a)); silinder(.09, .5, (x, y, 0), baja()); silinder(.28, .08, (x, y, 0), mat('dudukan', '#1c1f26', .5))
    cermin(3.56, -1.0, rad(45)); cermin(3.5, 3.06, rad(-45)); cermin(-3.56, 3.0, rad(45))
    P = [(-4.1, -1, .85), (3.5, -1, .85), (3.5, 3, .85), (-3.5, 3, .85)]; [antara(p, q, .022, r) for p, q in zip(P, P[1:])]; [titik(p, 8, '#ff5040', .05) for p in P[1:]]
    langit([(-1, '#20242e'), (0, '#3a4152'), (1, '#8fa3c8')], .45); lampu((-6, -5, 8), 500, 4, '#dfe8ff', (0, 1, 0)); lampu((6, 4, 7), 260, 3, '#ffe2c4', (0, 1, 0)); kamera((-1.8, -9.2, 6.0), (-.3, .8, .3), 38); return dict(terang=.1)

# ---------- pelajaran 2 dan 3 ----------
def i10_orbiter():
    """Wahana pengorbit di atas planet merah."""
    m = mat('mars', '#c96a3c', .95, ragam=.8, gelap='#7d3a20', frek=.35, benjol=.6, jarak=.35, frek2=.16); bola(16, (3, 22, -13), m, seg=160); bola(16.35, (3, 22, -13), mat('udara', '#f0a878', 1, alfa=.07), seg=96)
    e = mat('emas', '#e8ae3e', .5, logam=.55, benjol=.5, frek=9, jarak=.04); p = mat('panel surya', '#2c4aa8', .45, lapis=.5); g = baja()
    with Kumpul() as w:
        kubus((1.3, 1.2, 1.7), (0, 0, 0), e, .06); antara((0, 0, -.85), (0, 0, -1.25), .22, g, .42)
        for i in range(3):
            kubus((1.55, .05, 1.35), (1.6 + 1.62 * i, 0, .1), p, .02); [kubus((.02, .07, 1.35), (1.6 + 1.62 * i + d, 0, .1), g, 0) for d in (-.39, 0, .39)]; [kubus((1.55, .07, .02), (1.6 + 1.62 * i, 0, .1 + d), g, 0) for d in (-.3, .3)]
        kubus((.3, .08, .08), (.75, 0, .1), g, .01); bubut([(0, .0), (.35, .05), (.62, .2), (.8, .42), (.78, .44), (.6, .24), (.34, .09), (0, .04)], mat('antena', '#f2f3f6', .4), (-1.1, -.1, .8), rot=(.7, -.5, 0)); antara((-.5, 0, .6), (-1.05, -.05, .8), .05, g); [bola(.11, (x, -.62, z), g) for x, z in ((-.35, .4), (.3, -.35))]
    induk(w.isi, (-2.2, 0, 1.1), (.25, -.32, .35), .92); w_ = bpy.data.worlds.new('gelap'); sc.world = w_; w_.use_nodes = True; w_.node_tree.nodes['Background'].inputs[0].default_value = warna('#05060d'); w_.node_tree.nodes['Background'].inputs[1].default_value = .6
    bintang(420, 260, .5, 3); matahari((.75, .65, -.45), 4.2, '#fff3e0', 1); lampu((-7, -8, 4), 700, 5, '#dfe6ff', (-2, 0, 1)); kamera((0, -11.5, 1.6), (.4, 0, .55), 40); return dict(terang=.15)
def i10_balok_mlt():
    """Balok kayu bertanda M, L, dan T, disusun seperti pecahan."""
    def balok(h, x, y, z, w, r=0, u=1.15):
        kubus((u, u, u), (x, y, z + u / 2), kayu('balok' + w, campur(w, '#ffffff', .15), campur(w, '#000000', .18), 1.3, 'X', .5, .3), .09, (0, 0, r)); o = tulis(h, u * .72, (0, 0, 0), mat('putih', '#fffdf5', .6), (pi / 2, 0, r), tebal=.012); o.location = Vector((x, y, z + u / 2)) + Vector((sin(r), -cos(r), 0)) * (u / 2 + .008)
    B, J, H = '#2f62d9', '#e07a2f', '#37a06b'
    balok('M', -1.5, 0, 1.52, B, .05); balok('L', .05, 0, 1.52, H, -.06); kubus((4.6, 1.3, .2), (-.2, 0, 1.42), kayu('papan', '#8a5a34', '#5d3a20', 1), .04); balok('T', -1.2, 0, .1, J, -.04); balok('T', .75, 0, .1, J, .07)
    balok('L', 3.6, .9, 0, H, .4); balok('M', 4.4, -.9, 0, B, -.35); balok('T', -4.5, .6, 0, J, .5); balok('L', -3.9, -1.3, 0, H, -.25)
    _meja_studio(); kamera((.9, -10, 3.7), (0, 0, 1.15), 42); return dict(terang=.1)

# ---------- pelajaran 4: jangka sorong dan mikrometer ----------
def _sorong_tetap(m):
    """Rahang tetap dan batang utama. x = 0 di titik nol skala; 1 mm = 0,3 satuan."""
    profil([(-2.0, -1.9), (-.55, -5.2), (0, -5.0), (0, 0), (30.5, 0), (30.5, 1.7), (0, 1.7), (0, 3.7), (-.3, 3.6), (-2.0, 1.9)], .34, m, 0, .05)
def _sorong_geser(m, m2):
    profil([(0, -5.0), (.55, -5.2), (2.0, -1.9), (2.0, -.95), (7.6, -.95), (7.6, 0), (7.6, .02), (0, .02)], .5, m, -.12, .05); profil([(0, 1.72), (7.6, 1.72), (7.6, 2.15), (2.0, 2.15), (.3, 3.6), (0, 3.7)], .5, m, -.12, .05)
    kubus((.5, .3, 2.4), (7.35, .16, .6), m, .03); cakram(4.6, -.2, 2.45, .42, .5, m2, .06); cakram(5.9, -.2, -1.25, .5, .42, m2, .06)
def i10_sorong_tetap(): _sorong_tetap(baja('baja', '#cfd4dd', .3)); return _selesai(36, 0, (15.2, 0, -.8))
def i10_sorong_geser(): _sorong_geser(baja('baja geser', '#b9c0cd', .34), mat('hitam', '#2b2f38', .5, lapis=.3)); return _selesai(9, 0, (3.9, 0, -.8))
def _baut(p, r, m, r2=None):
    """Baut berdiri, kepalanya segi enam di atas."""
    with Kumpul() as g:
        silinder(r, p, (0, 0, 0), m, .03); [bubut([(r * .98, z), (r * 1.08, z + .05), (r * .98, z + .1)], m, seg=48) for z in [i * .13 + .05 for i in range(int(p * .7 / .13))]]
        R = r2 or r * 1.85; bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=R, radius2=R, depth=r * 1.3); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.05, segments=2, affect='EDGES'); dari_bm('kepala', bm, m, (0, 0, p + r * .65), (0, 0, 0), True, 30)
    return g.isi
def i10_benda_ukur():
    """Tiga benda untuk rahang jangka sorong: baut, kelereng, dan pipa. Masing-masing selebar 1 satuan di sel 3 satuan."""
    induk(_baut(1.7, .5, baja('baja baut', '#9aa3b2', .35), .82), (-3, 0, -1.05)); bola(.5, (0, 0, 0), mat('kelereng', '#2f7fd0', .05, lapis=1, ragam=.7, gelap='#0f3c86', frek=6)); bubut([(.38, -1.1), (.5, -1.1), (.5, 1.1), (.38, 1.1), (.38, -1.1)], mat('pipa', '#e8792f', .4, lapis=.5), (3, 0, 0)); return _selesai(9, 0)
def _mikro_rangka(m, k):
    """Rangka C, landasan, dan selubung dalam. x = 0 di muka landasan; 1 mm = 0,4 satuan."""
    P = [(0, 1.1), (-2.2, 1.1), (-3.0, .6), (-3.2, -1.6), (-2.0, -4.0), (.6, -5.6), (4.6, -6.0), (8.4, -5.4), (10.6, -3.6), (11.2, -1.2), (14.2, -1.05), (14.2, 1.05), (10.0, 1.1), (10.0, -1.2), (9.0, -2.9), (7.0, -3.9), (4.4, -4.2), (1.8, -3.8), (0, -2.6), (-.9, -1.1), (0, -1.1)]
    halus = lambda q: [r for a, b in zip(q, q[1:]) for r in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]; P = P[:1] + halus(halus(P[1:10])) + P[10:13] + halus(halus(P[13:20])) + P[20:]
    profil(P, 1.0, m, 0, .12); antara((-1.0, 0, 0), (0, 0, 0), .8, k); antara((14.0, 0, 0), (22, 0, 0), 1.05, k)
def i10_mikro_rangka(): _mikro_rangka(mat('rangka', '#3b6ea8', .4, lapis=.6), baja('baja', '#d3d8e0', .25)); return _selesai(36, 0, (14.5, 0, -1.6))
def i10_mikro_putar():
    """Poros, selubung luar, dan gerigi. x = 0 di ujung poros."""
    k, g = baja('baja', '#d3d8e0', .25), baja('selubung', '#b4bccb', .3); antara((0, 0, 0), (14.5, 0, 0), .72, k); antara((14.0, 0, 0), (15.0, 0, 0), 1.12, g, 1.5); antara((15.0, 0, 0), (21.4, 0, 0), 1.5, g)
    for i in range(36): a = 2 * pi * i / 36; antara((17.6, 1.5 * cos(a), 1.5 * sin(a)), (21.2, 1.5 * cos(a), 1.5 * sin(a)), .075, g, seg=8)
    antara((21.4, 0, 0), (23.4, 0, 0), .8, k); return _selesai(24, 0, (11.8, 0, 0))
def _koin(r, t, pos, w='#d8b04a', rot=(0, 0, 0)):
    m = mat('koin' + w, w, .3, logam=1); return [silinder(r, t, pos, m, .02, rot)]
def i10_bengkel():
    """Jangka sorong menjepit baut di meja kerja, mikrometer di belakangnya."""
    with Kumpul() as a:
        _sorong_tetap(baja('baja', '#cfd4dd', .3));
        with Kumpul() as b: _sorong_geser(baja('baja geser', '#b9c0cd', .34), mat('hitam', '#2b2f38', .5, lapis=.3))
        induk(b.isi, (4.4, 0, 0)); t = mat('garis', '#20242c', .7); [kubus((.035, .01, .8 if i % 10 == 0 else .55 if i % 5 == 0 else .38), (i * .3, -.18, .02 + (.4 if i % 10 == 0 else .28 if i % 5 == 0 else .19)), t, 0) for i in range(100) if i > 40]; [tulis(str(i), .62, (i * 3, -.182, 1.18), t) for i in range(5, 10)]
    induk(_baut(5.4, 2.2, baja('baut', '#d9b45c', .3), 3.7), (2.2, 0, -1.4), (pi, 0, 0))
    induk([o for o in kol.objects if o.parent is None], (-4.6, .5, .8), (-pi / 2, 0, .12), .34)
    with Kumpul() as c: _mikro_rangka(mat('rangka', '#3b6ea8', .4, lapis=.6), baja('baja', '#d3d8e0', .25)); antara((3, 0, 0), (14.5, 0, 0), .72, baja()), antara((17.0, 0, 0), (18, 0, 0), 1.12, baja('selubung', '#b4bccb', .3), 1.5), antara((18, 0, 0), (24.4, 0, 0), 1.5, baja('selubung', '#b4bccb', .3)), antara((24.4, 0, 0), (26.4, 0, 0), .8, baja())
    induk(c.isi, (-1.2, 4.6, .3), (-pi / 2, 0, -.2), .22)
    for x, y, r, s in ((4.9, -2.3, .6, .28), (6.0, -1.0, 2.1, .24)): induk(_baut(4.6, .8, baja('baut abu', '#8d96a6', .35)), (x, y, .32), (pi / 2, 0, r), s * 1.3)
    _meja_studio('#b98a5c', '#8a5f38'); kamera((.4, -11.4, 8.4), (.4, .3, .1), 37); return dict(terang=.1)

# ---------- pelajaran 5: volume, massa, suhu ----------
def _air(w='#9fd8f0'): return mat('cairan' + w, w, 0, tembus=1, ior=1.33)
def _garis_ukur(r, z0, z1, n, m, besar=5):
    for i in range(n + 1):
        z = z0 + (z1 - z0) * i / n; q = .9 if i % besar == 0 else .5; pipa([((r + .008) * cos(a), (r + .008) * sin(a), z) for a in [-pi / 2 - q / 2 + q * j / 8 for j in range(9)]], .009, m, sisi=2)
def _silinder_ukur(x, y, isi=2.2, h=4.0, r=.42, w='#7cc6ea'):
    k = kaca(); g = mat('garis putih', '#2f6fa8', .7); silinder(r * 1.75, .14, (x, y, 0), k, .04); wadah(r, h, .05, k, (x, y, .13), bibir=.05)
    q = r - .055; bubut([(0, .19), (q, .19), (q, isi + .09), (q * .8, isi + .035), (q * .4, isi + .006), (0, isi)], _air(w), (x, y, .02))
    with Kumpul() as a: _garis_ukur(r, .5, h - .4, 30, g)
    induk(a.isi, (x, y, .13))
def _labu(x, y, w='#f2a35c', s=1):
    k = kaca(); P = [(0, 0), (.62, 0), (.95, .25), (1.05, .7), (.85, 1.2), (.4, 1.62), (.2, 1.95), (.18, 3.5), (.26, 3.56)]; D = [(max(0, r - .045), z + (.05 if i < 3 else 0)) for i, (r, z) in enumerate(P)]
    with Kumpul() as g:
        bubut(P + D[::-1], k, sudut=60); A = [(r - .006, z) for r, z in D[:7]] + [(.128, 2.6)]; bubut([(0, .05)] + A[1:] + [(0, 2.57)], _air(w), sudut=60); pipa([(.186 * cos(a), .186 * sin(a), 2.62) for a in [2 * pi * i / 24 for i in range(24)]], .012, mat('tanda', '#c8372d', .6), siklik=True); silinder(.17, .3, (0, 0, 3.5), mat('sumbat', '#3f7fc4', .4, lapis=.4), .04)
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def _termometer(p, q, m='#d9302c'):
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); antara(p + d * .3, q, .1, kaca()); bola(.15, p + d * .2, pijar('cairan termometer', m, .9)); antara(p + d * .2, p + (q - p) * .55, .04, pijar('cairan termometer', m, .9))
def i10_alat_lab():
    """Silinder ukur, labu ukur, neraca digital, dan termometer di meja laboratorium."""
    _silinder_ukur(-3.7, .4); _labu(-1.3, .5, s=1.08)
    kubus((2.9, 2.3, .55), (1.9, .2, .28), mat('neraca', '#eef0f4', .4, lapis=.4), .12); silinder(.95, .1, (1.9, .45, .58), baja('piring neraca', '#cfd4dd', .22), .02); kubus((1.35, .04, .36), (1.9, -.96, .3), mat('layar', '#b7d3b0', .3), .02); tulis('48,3 g', .3, (1.9, -.985, .3), mat('angka', '#1d2a1d', .7))
    bola(.42, (1.75, .45, 1.04), mat('jeruk', '#f08a24', .55, benjol=.35, frek=30, lapis=.2)); silinder(.05, .05, (1.75, .45, 1.44), mat('tangkai', '#4f7a34', .8))
    wadah(.85, 1.75, .05, kaca(), (4.75, .5, 0), bibir=.08); bubut([(0, .06), (.79, .06), (.79, 1.16), (0, 1.12)], _air('#bfe6f5'), (4.75, .5, 0)); _termometer((4.5, .4, .15), (5.35, .7, 3.4))
    _lab(); kamera((.4, -11.8, 3.7), (.5, 0, 1.85), 40); return dict(terang=.15)

# ---------- pelajaran 6 sampai 9 ----------
def i10_timbang_dapur():
    """Timbangan digital dapur dengan mangkuk tepung."""
    kubus((3.8, 3.2, .4), (0, 0, .2), mat('timbangan', '#f2f3f6', .3, lapis=.6), .16); kubus((1.9, .5, .03), (0, -1.15, .405), mat('layar', '#1a2430', .2, lapis=.8), .01); tulis('250,4 g', .4, (0, -1.16, .43), pijar('angka nyala', '#8ff0c0', 1.6), (0, 0, 0))
    wadah(1.35, 1.0, .07, mat('mangkuk', '#3f8fc4', .3, lapis=.7), (0, .35, .42), bulat=.5); bola(1.22, (0, .35, 1.28), mat('tepung', '#fbf4e6', .95, benjol=.6, frek=14, jarak=.05), (1, 1, .42), goyang=.12, frek=3)
    kubus((1.5, .95, 2.3), (-3.6, 1.6, 1.15), mat('kantong', '#e9d9b8', .85, benjol=.35, frek=4), .18); tulis('TEPUNG', .32, (-3.6, 1.115, 1.35), mat('cap', '#a33b2b', .8))
    for x, y, r in ((3.3, .8, 0), (4.1, .2, .8), (3.5, -.4, .3)): bola(.42, (x, y, .4), mat('telur', '#e8b88e', .5, sss=.1), (1, 1, 1.25), rot=(1.2, 0, r))
    antara((2.7, -1.7, .1), (4.9, -1.2, .16), .07, kayu('sendok', '#c48a50', '#94602f')); bola(.42, (2.45, -1.75, .14), kayu('sendok', '#c48a50', '#94602f'), (1.2, .8, .3)); _meja_studio('#e6d3b8', '#cdb08a'); kamera((1.2, -8.8, 6.0), (0, .2, .7), 40); return dict(terang=.1)
def i10_bandul():
    """Bandul yang diayun di statif, dengan stopwatch di depannya."""
    b = mat('besi', '#3a404c', .4, logam=.6); kubus((3.2, 1.9, .22), (-.6, .6, .11), b, .05); antara((-1.8, .6, .2), (-1.8, .6, 6.1), .08, baja()); antara((-1.95, .6, 5.85), (.7, .6, 5.85), .06, baja()); p = Vector((.5, .6, 5.85))
    for a, t in ((-.42, .1), (-.22, .22), (0, .4), (.2, .22)): q = p + Vector((sin(a), 0, -cos(a))) * 4.1; bola(.36, q, mat(f'bayang{a}', '#d9493a', .3, alfa=t))
    q = p + Vector((sin(.42), 0, -cos(.42))) * 4.1; antara(p, q, .014, mat('benang', '#f4f0e6', .9)); bola(.38, q, mat('bandul', '#d9493a', .18, lapis=1))
    with Kumpul() as g:
        silinder(1.05, .3, (0, 0, 0), mat('badan', '#2f3540', .35, lapis=.6), .08); silinder(.86, .02, (0, 0, .3), mat('muka', '#fbfbf7', .5), .005); silinder(.16, .3, (0, 1.1, .15), baja(), .03, (-pi / 2, 0, 0)); t = mat('jarum', '#d9302c', .5); k = mat('tanda', '#20242c', .7)
        for i in range(12): a = 2 * pi * i / 12; kubus((.035, .13, .01), (.73 * sin(a), .73 * cos(a), .325), k, 0, (0, 0, -a))
        antara((0, 0, .335), (.42, .42, .335), .022, t)
    induk(g.isi, (3.5, -1.0, .1), (rad(24), 0, -.18), 1.0); _lab(); kamera((.9, -12.4, 4.8), (.9, 0, 2.75), 34); return dict(terang=.1)
def i10_timbang_pasar():
    """Timbangan dua lengan di lapak buah."""
    k = mat('kuningan', '#cf9a3c', .3, logam=1); h = mat('besi hijau', '#2f7a5c', .45, lapis=.4)
    kubus((3.0, 1.3, .4), (0, 0, .2), h, .1); antara((0, 0, .4), (0, 0, 2.5), .2, h, .12); a = rad(5); q = lambda t: Vector((t * 2.3 * cos(a), 0, 2.55 - t * 2.3 * sin(a))); antara(q(-1), q(1), .09, h); cakram(0, 0, 2.55, .2, .3, k)
    for t in (-1, 1): p = q(t); [antara(p, p + Vector((.8 * cos(u), .8 * sin(u), -1.35)), .018, k) for u in (.5, 2.6, 4.7)]; bubut([(0, 0), (.7, .04), (.98, .26), (.95, .28), (.68, .09), (0, .05)], k, p + Vector((0, 0, -1.6)))
    p = q(1) + Vector((0, 0, -1.5)); j = mat('jeruk', '#f08a24', .55, benjol=.35, frek=30, lapis=.2); [bola(.33, p + Vector(v), j) for v in ((-.35, -.15, .28), (.35, -.2, .28), (0, .35, .28), (0, 0, .72))]; p = q(-1) + Vector((0, 0, -1.55)); silinder(.36, .75, p + Vector((0, 0, .05)), baja('anak timbangan', '#8d8578', .45), .08); silinder(.14, .2, p + Vector((0, 0, .8)), baja('anak timbangan', '#8d8578', .45), .05)
    random.seed(6)
    for x0, w, n in ((-5.2, '#d23c32', 'apel'), (4.9, '#f08a24', 'jeruk lapak')):
        kubus((3.0, 2.4, .5), (x0, 1.6, .25), kayu('peti', '#c99a62', '#9a6d3c'), .04)
        for i in range(20): bola(.36, (x0 - 1.1 + .72 * (i % 4) + random.uniform(-.05, .05), .75 + .5 * (i // 4 % 4) + random.uniform(-.05, .05), .6 + .42 * (i // 16)), mat(n, w, .35, lapis=.5, ragam=.2))
    _meja_studio('#c8965e', '#9a6b3c'); layar('#dfeadf', dalam=9); kamera((.3, -10.4, 3.8), (0, .2, 1.6), 38); return dict(terang=.1)
def i10_pegas_beban():
    """Lima pegas yang sama dengan beban makin berat."""
    b = kayu('palang', '#a8703f', '#6b4123'); kubus((9.6, .5, .4), (0, 0, 6.0), b, .06); [antara((x, 0, 0), (x, 0, 5.9), .14, b) for x in (-4.6, 4.6)]; kubus((10.2, 2, .24), (0, 0, .12), b, .06); P = ('#2f62d9', '#37a06b', '#f0a02e', '#d9493a', '#7a4fc4')
    for i in range(5):
        x = -3.2 + 1.6 * i; L = 1.3 + .52 * i; pipa([(x + .26 * cos(t), .26 * sin(t), 5.75 - L * t / (18 * pi)) for t in [pi * j / 6 for j in range(108)]], .035, baja()); z = 5.75 - L; antara((x, 0, 5.85), (x, 0, 5.7), .03, baja()); antara((x, 0, z + .05), (x, 0, z - .2), .03, baja())
        for n in range(i): silinder(.42, .26, (x, 0, z - .48 - .29 * n), mat('beban' + P[n], P[n], .35, lapis=.5), .05)
    _lab(); kamera((-1.4, -13, 4.4), (0, 0, 3.05), 37); return dict(terang=.1)
