"""Matematika Kelas 10 bab 6, Representasi dan Interpretasi Data. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import _selesai, cakram, kapsul, orang
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio, _bahan_air

PELANGI = ('#2f62d9', '#37a06b', '#f0a02e', '#d9493a', '#7a4fc4')
SUMBU = 'C:/Windows/Fonts/segoeuib.ttf'

def m10d_kotak():
    """Kartu angka dipilah ke lima kotak menurut kelasnya."""
    random.seed(5); K = ((1, 10), (11, 20), (21, 30), (31, 40), (41, 50)); isi = {0: (4, 7, 9), 1: (12, 15, 17, 18, 20), 2: (21, 23, 24, 25, 27, 28), 3: (32, 35, 38), 4: (43,)}
    def kartu(n, pos, rot, w): kubus((.92, .72, .05), pos, mat('kartu', '#fffdf5', .7), .03, rot); return teks(str(n), .46, (0, 0, 0), mat('angka' + w, w, .7), tebal=.001)
    for i, (a, b) in enumerate(K):
        x = (i - 2) * 2.35; w = PELANGI[i]; m = mat('kotak' + w, w, .5, lapis=.3); [kubus(u, p, m, .03) for u, p in (((2, .08, 1.15), (x, -.72, .58)), ((2, .08, 1.15), (x, .72, .58)), ((.08, 1.36, 1.15), (x - .96, 0, .58)), ((.08, 1.36, 1.15), (x + .96, 0, .58)), ((2, 1.5, .08), (x, 0, .04)))]
        teks(f'{a}–{b}', .5, (x, -.77, .56), mat('putih', '#fffdf7', .6), tebal=.004)
        for k, n in enumerate(isi[i]):
            p = (x - .55 + 1.1 * (k % 3) / 2 + random.uniform(-.06, .06), -.38 + .36 * (k // 2) % .8, 1.12 + .06 * k); r = (rad(68) + random.uniform(-.12, .12), random.uniform(-.2, .2), random.uniform(-.3, .3)); kubus((.86, .66, .05), p, mat('kartu', '#fffdf5', .7), .03, r); o = teks(str(n), .42, p, mat('angka' + w, w, .7), r); o.location = Vector(p) + Euler(r).to_matrix() @ Vector((0, 0, .032))
    for n, x, y, r in ((22, -4.4, -2.7, .3), (6, -2.6, -3.1, -.4), (46, -.5, -2.5, .2), (19, 1.5, -3.0, -.2), (26, 3.3, -2.5, .5), (34, 5.0, -3.0, -.3)): kubus((.92, .7, .05), (x, y, .03), mat('kartu', '#fffdf5', .7), .03, (0, 0, r)); teks(str(n), .44, (x, y, .06), mat('tinta', '#24407c', .7), (0, 0, r))
    _meja_studio(); kamera((-.8, -11.8, 6.8), (0, -.55, .3), 36); return dict(terang=.1)
def _tumpuk(x, y, z, n, w, u=.62, benih=1):
    random.seed(benih); return [kubus((u * .97, u * .97, u * .97), (x + random.uniform(-.012, .012), y, z + u * (i + .5)), kayu(f'balok {w}{i}', w, campur(w, '#000000', .22), 1.4, random.choice('XZ'), .45, .3), .05) for i in range(n)]
def m10d_balok():
    """Balok kayu bertumpuk membentuk histogram."""
    for i, n in enumerate((3, 7, 8, 5, 2)): _tumpuk((i - 2) * .62 * 1.0 - .9, 0, 0, n, PELANGI[i], benih=i); _tumpuk((i - 2) * .62 - .9, .62, 0, n, PELANGI[i], benih=i + 9)
    random.seed(3)
    for x, y, i, r in ((2.6, -.7, 0, .4), (3.5, .5, 2, -.3), (3.1, -1.7, 3, .9), (-4.3, -1.0, 1, .5), (4.6, -.6, 4, .2)): kubus((.6, .6, .6), (x, y, .3), kayu(f'lepas {i}', PELANGI[i], campur(PELANGI[i], '#000000', .22), 1.4, 'X', .45, .3), .05, (0, 0, r))
    _meja_studio('#e0bd90', '#c39a68'); kamera((1.7, -11.2, 5.0), (.1, 0, 2.35), 35); return dict(terang=.1)
def m10d_tangga():
    """Tangga yang setiap anak tangganya makin tinggi, dengan anak di puncaknya."""
    F = (6, 20, 37, 46, 50); z = 0
    for i, f in enumerate(F): h = f / 11; w = PELANGI[i]; kubus((1.9, 2.4, h), ((i - 2) * 1.9, 0, h / 2), mat('undak' + w, campur(w, '#ffffff', .18), .6, lapis=.2), .06); kubus((1.9, 2.44, .12), ((i - 2) * 1.9, 0, h - .04), mat('tepi' + w, campur(w, '#ffffff', .5), .6), .03); teks(str(f), .62 if h > 1 else .42, ((i - 2) * 1.9, -1.21, h - .62 if h > 1 else h * .42), mat('putih', '#fffdf7', .6), tebal=.004)
    with Kumpul() as k: orang({'leher': (.05, 1.75), 'siku': [(.55, 2.2), (-.6, 2.2)], 'tangan': [(.75, 3.2), (-.8, 3.2)], 'lutut': [(.06, -1.15), (-.06, -1.15)], 'kaki': [(.0, -2.3), (-.06, -2.3)], 'tunduk': .0}, '#f0a02e', '#33415c')
    induk(k.isi, (3.8, 0, 50 / 11 + 1.26), (0, 0, -.7), .5); _padang('#a9cf86', '#8bb867'); [pohon(x, y, 0, s) for x, y, s in ((-11, 10, 1.9), (10.5, 9, 1.8), (-4, 15, 2.0), (17, 15, 2.2))]; [cemara(x, 30, 0, 8) for x in (-22, -12, 3, 13, 24)]
    _siang(); kamera((-3.4, -15.9, 6.6), (.2, 0, 3.55), 35); return dict(terang=.1)
def _peti(x, z, w, u=.8, y=0): return kubus((u, u, u), (x, y, z + u / 2), kayu('peti ' + w, w, campur(w, '#000000', .25), 1.2, 'X', .5, .3), .07)
def m10d_jungkat():
    """Papan jungkat-jungkit di taman bermain, seimbang dengan peti yang tidak sama banyak."""
    p = mat('papan', '#e9b44c', .5, lapis=.3); kubus((10.4, 1.1, .2), (0, 0, 1.75), p, .06); prof = [(-1.1, 0), (1.1, 0), (.18, 1.62), (-.18, 1.62)]; jala('tumpuan', [(x, y, z) for y in (-.6, .6) for x, z in prof], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], mat('tumpuan', '#2f6f8f', .5, lapis=.4), halus=False)
    for x, z, w in ((-2.3, 0, '#d9493a'), (-2.3, .82, '#37a06b'), (-1.4, 0, '#2f62d9'), (-3.2, 0, '#7a4fc4'), (4.6, 0, '#f0762e'), (4.6, .82, '#2f8fe0')): _peti(x, 1.85 + z, w)
    for x in (-5.0, 5.0): silinder(.07, .5, (x, 0, 1.85), mat('gagang', '#c9ced8', .3, logam=1))
    _padang(); silinder(7.4, .05, (0, 0, -.01), mat('pasir', '#e8d3a2', .95, benjol=.4, frek=20, ragam=.2), .01); [pohon(x, y, 0, s) for x, y, s in ((-10, 9, 1.8), (9.5, 10, 1.9), (-2, 14, 2), (16, 16, 2.2))]; [cemara(x, 30, 0, 8) for x in (-24, -12, 4, 14, 26)]
    m = mat('ayunan', '#d9493a', .4, lapis=.5); [antara((-7.6 + 1.5 * t, 7, 0), (-7.6 + 1.5 * t * .2, 7, 4), .09, m) for t in (-1, 1)]; _siang(); kamera((-2.4, -13, 4.6), (0, 0, 1.75), 42); return dict(terang=.1)
def m10d_timbang():
    """Histogram dari balok di atas papan, seimbang di atas satu rol."""
    kubus((6.6, 1.6, .16), (0, 0, 1.12), kayu('papan', '#d9a566', '#a9743f', 1, 'X', .45, .3), .05); silinder(.52, 1.9, (-.18, .95, .52), mat('rol', '#2f6f8f', .35, lapis=.6), .05, (pi / 2, 0, 0))
    for i, n in enumerate((2, 5, 6, 3, 1)): _tumpuk((i - 2) * 1.02, 0, 1.2, n, PELANGI[i], .62, i); 
    _meja_studio('#e0bd90', '#c39a68'); kamera((1.5, -11.2, 4.4), (0, 0, 2.6), 37); return dict(terang=.1)
def m10d_kue():
    """Kue berundak yang dibelah tepat di tengah luasnya."""
    b, k = mat('bolu', '#ecc27f', .85, benjol=.35, frek=26), mat('krim', '#fff3e4', .5, lapis=.2, sss=.2); H = (.9, 2.1, 2.55, 1.35, .6)
    for i, h in enumerate(H):
        x = (i - 2) * 1.15 + (-.16 if i < 2 else .16 if i > 2 else 0)
        if i == 2: [(kubus((l, 1.9, h), (x + dx, 0, h / 2 + .15), b, .03), kubus((l + .02, 1.94, .2), (x + dx, 0, h + .2), k, .08), kubus((l, 1.92, .12), (x + dx, 0, h * .5 + .15), mat('selai', '#c8372d', .4, lapis=.5), .02)) for l, dx in ((.38, -.54), (.77, .355))]
        else: kubus((1.15, 1.9, h), (x, 0, h / 2 + .15), b, .03); kubus((1.17, 1.94, .2), (x, 0, h + .2), k, .08); kubus((1.15, 1.92, .12), (x, 0, h * .5 + .15), mat('selai', '#c8372d', .4, lapis=.5), .02)
        for d in (-.25, .3): i != 2 and bola(.13, (x + d, -.35 + .5 * (i % 2), h + .4), mat('ceri', '#c4202c', .2, lapis=1), (1, 1, .95), 20)
    silinder(3.9, .14, (0, 0, 0), mat('piring', '#f7f7fb', .25, lapis=.8), .05); x = -.255; kubus((.03, 2.9, 1.0), (x, -.5, 3.2), mat('pisau', '#dfe4ec', .15, logam=1), .01); kubus((.16, 1.3, .3), (x, -2.55, 3.45), mat('gagang pisau', '#3a2a22', .5, lapis=.3), .07)
    _meja_studio('#dfe7ea', '#c7d3d8'); kamera((2.6, -9.8, 5.6), (0, 0, 1.45), 42); return dict(terang=.1)
BAJU = ('#d9493a', '#2f62d9', '#37a06b', '#f0a02e', '#7a4fc4', '#2f8f8a', '#e0669a', '#5d6678')
TEGAK = {'leher': (.03, 1.75), 'siku': [(.12, .95), (-.1, .95)], 'tangan': [(.22, .15), (-.02, .12)], 'lutut': [(.06, -1.15), (-.03, -1.15)], 'kaki': [(.02, -2.3), (-.07, -2.3)], 'tunduk': .02}
def m10d_antre():
    """Delapan orang mengantre di loket."""
    for i in range(8):
        with Kumpul() as k: orang(TEGAK, BAJU[i], ('#33415c', '#5b4636')[i % 2], 1, ('#2a1d18', '#17130f', '#4a3022')[i % 3], ('#c98d62', '#a86f48', '#dba77c')[i % 3], kuncir=i % 3 == 1)
        induk(k.isi, (-6.3 + 1.35 * i, 0, 1.33 * (.92 + .05 * (i * 3 % 4))), (0, 0, random.uniform(-.1, .1)), .5 * (.92 + .05 * (i * 3 % 4)))
    b, a = mat('loket', '#2f6f8f', .6, lapis=.2), mat('atap loket', '#e0572f', .6); kubus((2.6, 2.4, 1.5), (5.7, .2, .75), b, .06); kubus((2.9, .7, .12), (5.4, -1.1, 1.52), kayu('meja loket', '#c98d52', '#965f33', 1, 'X', .4, .3), .04); [kubus((.14, .14, 2.4), (5.7 + dx, .2 + dy, 2.6), b, .03) for dx in (-1.2, 1.2) for dy in (-1.1, 1.1)]; kubus((3.2, 3, .24), (5.7, .1, 3.75), a, .06); teks('LOKET', .5, (5.7, -1.42, 3.3), mat('tulisan', '#fffdf7', .6), tebal=.03); kubus((2.4, .08, .62), (5.7, -1.38, 3.3), b, .04)
    kubus((60, 30, .2), (0, 6, -.1), mat('lantai', '#d9d2c4', .8, benjol=.1, frek=8), 0); t = mat('tiang antre', '#c79a4b', .25, logam=1); T = [(-7.4 + 2.7 * i, -1.2) for i in range(5)]
    for x, y in T: silinder(.05, 1.0, (x, y, 0), t); bola(.09, (x, y, 1.04), t); silinder(.24, .05, (x, y, 0), t)
    for (x0, y), (x1, _) in zip(T, T[1:]): pipa([(x0, y, .95), ((x0 + x1) / 2, y, .72), (x1, y, .95)], .04, mat('tali', '#a93434', .7))
    kubus((60, .3, 9), (0, 5, 4.5), mat('dinding', '#eef1ee', .95), 0); _dalam(); lampu((-5, -8, 9), 1500, 4, '#fff0d8', (0, 0, 1)); lampu((7, -6, 6), 350, 5, '#dbe8ff', (3, 0, 1)); kamera((-1.6, -14.8, 4.2), (.15, 0, 1.75), 37); return dict(terang=.12)
def _matahari(x, y, t, r=.42, putar=0):
    h, k, b = mat('tangkai', '#4f9a45', .7), mat('kelopak', '#f6b91f', .55, sss=.1), mat('biji', '#4a2c18', .9, benjol=.8, frek=30); pipa([(x, y, 0), (x + .05, y, t * .5), (x, y, t)], .045 + t * .006, h)
    for q in (.3, .52, .72):
        for s in (1, -1): bola(.3, (x + s * .28, y - .03, t * q + .08), h, (1, .35, .12), 20, rot=(0, -s * .5, s * .3)) if t > 1.2 else None
    with Kumpul() as g:
        silinder(r * .55, .1, (0, 0, 0), b, .04)
        for j, n in ((0, 16), (1, 16)): [bola(r * .34, (r * .8 * cos(a), r * .8 * sin(a), -.02 * j), k, (1.25, .42, .14), 14, rot=(0, .12, a)) for a in [2 * pi * (i + .5 * j) / n for i in range(n)]]
    return induk(g.isi, (x, y - .06, t), (rad(72), 0, putar))
def m10d_matahari():
    """Sebaris bunga matahari yang sama tinggi, kecuali satu yang menjulang."""
    random.seed(7); T = (1.55, 1.7, 1.45, 1.8, 1.6, 1.5, 4.1, 1.65, 1.75, 1.5)
    for i, t in enumerate(T): _matahari(-5.4 + 1.2 * i, random.uniform(-.1, .1), t, .5 if t > 3 else .42, random.uniform(-.25, .25))
    kubus((14, 1.1, .5), (0, 0, -.1), mat('tanah kebun', '#7a5230', .95, benjol=.8, frek=10, ragam=.5), .15); _padang(z=-.2); rumput(-9, 9, -6, -.8, 7000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .2), lebar=.018)
    p = kayu('pagar putih', '#f4efe6', '#d9d0c0', 1, 'Z', .6, .1); [kubus((.5, .1, 1.5), (-9 + .75 * i, 3, .65), p, .04) for i in range(25)]; [kubus((19, .08, .14), (0, 3.08, z), p, .02) for z in (.35, 1.0)]
    [pohon(x, y, 0, s) for x, y, s in ((-11, 12, 1.9), (10, 13, 2), (18, 18, 2.2), (-19, 18, 2.2))]; _siang((.45, .75, -.6), 3.3); kamera((-1.2, -13.4, 2.6), (0, 0, 2.05), 42); return dict(terang=.1)
def _sasaran(x, y, z, r=1.75):
    W = ('#f4f4ee', '#2b303b', '#3d8fdc', '#d9493a', '#f3c53a')
    for i, w in enumerate(W): silinder(r * (1 - i / 5), .12 + .012 * i, (x, y, z), mat('lingkar' + w, w, .7), .01, (pi / 2, 0, 0), 96)
    k = kayu('kaki', '#a8703f', '#6b4123', 1, 'Z'); [antara((x + s * 1.1, y + .3, 0), (x + s * .3, y + .1, z + r * .8), .08, k) for s in (1, -1)]; antara((x, y + 1.6, 0), (x, y + .1, z + r * .7), .08, k)
def _anak_panah(x, y, z, w):
    q = Vector((random.uniform(-.09, .09), -1, random.uniform(-.02, .16))).normalized() * 1.5; antara((x, y, z), tuple(Vector((x, y, z)) + q), .028, mat('batang panah', '#e8d3a8', .6)); e = Vector((x, y, z)) + q
    for a in (0, 2.1, 4.2): kubus((.012, .36, .13), tuple(e - q.normalized() * .2 + Vector((.07 * cos(a), 0, .07 * sin(a)))), mat('bulu' + w, w, .7), 0, (0, -a, 0))
def m10d_panah():
    """Dua sasaran panah: anak panahnya rapat di kiri dan menyebar di kanan."""
    random.seed(2); z = 2.15; _sasaran(-2.5, 0, z); _sasaran(2.5, 0, z)
    for a, b in ((.2, .45), (-.3, .3), (.45, .1), (.05, .7), (-.1, .1)): _anak_panah(-2.5 + a, -.17, z + b, '#e0572f')
    for a, b in ((.1, 1.2), (-1.2, -.3), (.15, .1), (1.25, .35), (-.25, -1.1)): _anak_panah(2.5 + a, -.17, z + b, '#2f62d9')
    _padang(); rumput(-10, 10, -7, 3, 9000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .2), lebar=.018); [pohon(x, y, 0, s) for x, y, s in ((-9, 9, 1.8), (9.5, 10, 2), (0, 15, 2.1), (-17, 16, 2.2), (18, 17, 2.2))]; _siang((.4, .8, -.55), 3.3); kamera((-1.0, -11.8, 3.2), (0, 0, 2.0), 40); return dict(terang=.1)
def _gelas_teh(x, y, z, s=1):
    wadah(.24 * s, .62 * s, .02, kaca('gelas', '#ffffff'), (x, y, z), seg=40); silinder(.21 * s, .5 * s, (x, y, z + .035), mat('teh', '#c9731d', .15, lapis=.6, pijar=.18), .02, seg=40); [kubus((.13 * s,) * 3, (x + .07 * s * cos(a), y + .07 * s * sin(a), z + .52 * s), mat('es', '#eaf6fb', .08, lapis=1, alfa=.75), .02, (a, a * 2, a)) for a in (.3, 2.4, 4.4)]; antara((x - .05, y, z + .1), (x + .17 * s, y, z + .95 * s), .022, mat('sedotan', '#d9493a', .5))
def m10d_esteh():
    """Warung es teh pada siang yang panas, dengan termometer di tiangnya."""
    k = kayu('meja warung', '#c98d52', '#965f33', 1, 'X', .5, .2); kubus((6.2, 1.7, .16), (0, 0, 1.7), k, .05); kubus((6, 1.5, 1.6), (0, .05, .82), mat('papan depan', '#2f8f8a', .6, lapis=.2), .05); teks('ES TEH', .8, (0, -.72, .85), mat('tulisan', '#fffdf7', .6), tebal=.02)
    for x in (-2.95, 2.95): antara((x, .7, 0), (x, .7, 4.3), .08, k)
    for i in range(8): kubus((.8, 2.6, .07), (-2.8 + .8 * i, -.1, 4.25), mat('kain' + str(i % 2), ('#d9493a', '#fbf6ea')[i % 2], .8), .02, (.32, 0, 0))
    for i in range(6): _gelas_teh(-2.2 + .62 * i, -.2 + .25 * (i % 2), 1.78)
    bubut([(0, 0), (.55, 0), (.6, .2), (.6, 1.0), (.5, 1.1), (0, 1.1)], mat('termos', '#f3f0e8', .3, lapis=.6), (2.1, .15, 1.78)); silinder(.62, .12, (2.1, .15, 2.5), mat('pita termos', '#2f62d9', .4), .02)
    kubus((.42, .07, 1.7), (3.05, .56, 2.95), mat('papan termometer', '#fffdf7', .6), .08); silinder(.045, 1.05, (3.05, .5, 2.5), mat('air raksa', '#d9281e', .3, pijar=.3), .01); bola(.12, (3.05, .5, 2.42), mat('air raksa', '#d9281e', .3, pijar=.3), seg=20); [kubus((.1, .02, .012), (3.2, .515, 2.6 + .12 * i), mat('garis', '#2a2f3d', .8), 0) for i in range(9)]
    _padang('#c9b98a', '#a99868'); [pohon(x, y, 0, s) for x, y, s in ((-9, 9, 1.9), (10, 10, 2), (-17, 16, 2.2), (4, 18, 2.2))]; bola(1.1, (-9, 30, 13.5), mat('matahari', '#fff1b0', 1, pijar=5), seg=32); _siang((.5, .7, -.7), 3.8, .8); kamera((-1.4, -11.2, 3.7), (0, 0, 2.3), 42); return dict(terang=.12)
def m10d_koin():
    """Delapan tumpukan koin yang mirip dan satu tumpukan yang menjulang."""
    random.seed(4); e = mat('koin', '#e3b13d', .22, logam=1); g = mat('koin tepi', '#c8932a', .3, logam=1)
    for i, n in enumerate((4, 4, 5, 5, 5, 6, 6, 7, 30)):
        x = -5.0 + 1.22 * i
        for j in range(n): silinder(.48, .105, (x + random.gauss(0, .014), random.gauss(0, .014), .112 * j), e if j % 2 else g, .02, seg=48)
    _meja_studio('#c9b18f', '#a98a62'); kamera((-2.0, -12.2, 4.6), (0, 0, 1.45), 38); return dict(terang=.1)

# ---------- benda untuk alat ----------
def m10d_papan():
    """Papan jungkat-jungkit dari samping, 330 x 14."""
    kubus((32.6, 2, 1), (0, 0, 0), kayu('papan', '#e0ad5c', '#b57d38', .4, 'X', .45, .3), .3); return _selesai(33, 0)
def m10d_tumpuan():
    """Tumpuan segitiga, 48 x 40; puncaknya di tengah atas."""
    jala('tumpuan', [(x, y, z) for y in (-1, 1) for x, z in ((-2.2, -1.9), (2.2, -1.9), (.25, 1.95), (-.25, 1.95))], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], mat('tumpuan', '#2f6f8f', .45, lapis=.4), halus=False); return _selesai(4.8, 0)
def m10d_peti():
    """Lima peti berwarna, 150 x 30; masing-masing 26 x 26 di tengah kotak 30."""
    for i, w in enumerate(PELANGI): kubus((2.6, 2, 2.6), (-6 + 3 * i, 0, 0), kayu('peti ' + w, w, campur(w, '#000000', .25), .45, 'X', .5, .3), .22)
    return _selesai(15, 0)
def m10d_orang():
    """Enam orang yang mengantre, 216 x 64; masing-masing 36 satuan."""
    for i in range(6):
        with Kumpul() as k: orang(TEGAK, BAJU[i], ('#33415c', '#5b4636')[i % 2], 1, ('#2a1d18', '#17130f', '#4a3022')[i % 3], ('#c98d62', '#a86f48', '#dba77c')[i % 3], kuncir=i % 3 == 1)
        induk(k.isi, (-9 + 3.6 * i, 0, -.45), (0, 0, 0), 1.0)
    return _selesai(21.6, 0)
