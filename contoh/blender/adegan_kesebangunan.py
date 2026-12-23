"""Matematika Kelas 7 bab 5. Alat dan diagramnya berlatar tembus; 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_gaya import _lampu_benda
from adegan_gerak import _selesai, _di, cakram, kapsul
from adegan_fisika import buku

def _muka_jam(x, z, r, y=0, jarum=None):
    """Jam dinding berjari-jari r. jarum = (jam, menit), atau kosong kalau jarumnya digambar terpisah."""
    b, p, t = mat('bingkai jam', '#2f62d9', .3, lapis=.8), mat('muka jam', '#fbfaf5', .7), mat('tanda', '#2a2f3d', .5); bubut([(r * .93, 0), (r * 1.06, 0), (r * 1.1, .08 * r), (r * 1.06, .16 * r), (r * .96, .15 * r), (r * .93, .08 * r), (r * .93, 0)], b, (x, y, z), rot=(pi / 2, 0, 0), sudut=60); cakram(x, y - .02 * r, z, r * .96, .04 * r, p, .002)
    for i in range(60 if jarum else 0):
        a = 2 * pi * i / 60; w = r * (.03 if i % 5 == 0 else .010); h = r * (.13 if i % 5 == 0 else .05); kubus((w, .012 * r, h), (x + (r * .87 - h / 2) * sin(a), y - .045 * r, z + (r * .87 - h / 2) * cos(a)), t, .002, (0, a, 0))
    if jarum:
        for a, l, w, m in ((2 * pi * (jarum[0] + jarum[1] / 60) / 12, .5, .07, mat('jarum pendek', '#2a2f3d', .4)), (2 * pi * jarum[1] / 60, .76, .045, mat('jarum panjang', '#d9542b', .4))): kubus((w * r, .02 * r, (l + .12) * r), (x + (l - .12) / 2 * r * sin(a), y - .08 * r, z + (l - .12) / 2 * r * cos(a)), m, .01 * r, (0, a, 0))
        cakram(x, y - .09 * r, z, .05 * r, .04 * r, t, .01)
def mtk7_jam(): _muka_jam(0, 0, 11); return _selesai(26, 0)
def _batang(y, p, l, w, ekor=0):
    """Batang mendatar dari porosnya di x = 0 ke kanan, dilihat dari atas."""
    kubus((l + ekor, w, .4), ((l - ekor) / 2, y, .3), mat(f'batang {w}', p, .4, lapis=.5), .16, seg=5); silinder(.42, .3, (0, y, .45), mat('poros', '#c9ced8', .25, logam=1), .08)
def mtk7_bilah():
    """Dua bilah busur dan dua jarum jam, satu baris 20 satuan; porosnya 20 satuan dari kiri."""
    for i, (p, l, w, e) in enumerate((('#2f62d9', 12.6, .8, .5), ('#e08a1e', 12.6, .8, .5), ('#2a2f3d', 6.2, .9, 1.3), ('#d9542b', 9.2, .6, 1.3))): _batang(3 - 2 * i, p, l, w, e)
    return _selesai(16, 90, (6, 0, 0))
def mtk7_busur():
    """Busur satu lingkaran di atas meja, 360 x 300; pusatnya di (180, 150)."""
    _meja(36, 30)
    m = mat('mika', '#a9cdf7', .25, lapis=1); bubut([(9.6, .02), (13.9, .02), (14, .1), (14, .24), (13.9, .32), (9.6, .32), (9.5, .24), (9.5, .1), (9.6, .02)], m, sudut=60); silinder(9.55, .04, (0, 0, .02), mat('kertas', '#fffdf7', .9), .005); return _selesai(36, 90)
def mtk7_laptop():
    """Lima laptop dilihat dari samping, 360 x 262; engselnya di titik yang dipakai busur sudutnya."""
    b, k, l = mat('aluminium', '#c3c8d3', .3, logam=.85), mat('tuts', '#30343f', .6), mat('layar', '#3e7bf0', .15, lapis=1, pijar=.35)
    for x, y, s in ((38, 98, 50), (158, 98, 90), (284, 98, 125), (92, 194, 180), (236, 194, 240)):
        px, pz = _di(x, y, 262); L = 6.0; kubus((L, 3.6, .34), (px + L / 2, 0, pz - .17), b, .1); [kubus((.42, .36, .06), (px + 1.0 + .56 * i, -1.1 + .5 * j, pz + .02), k, .03) for i in range(6) for j in range(5)]
        with Kumpul() as g: kubus((L, 3.6, .24), (L / 2, 0, .12), b, .09); kubus((L - .5, 3.2, .04), (L / 2 + .05, 0, -.01), l, .01)
        induk(g.isi, (px, 0, pz), (0, -rad(s), 0)); o = silinder(.2, 3.6, (px, 1.8, pz), mat('engsel', '#6b7180', .3, logam=1), .03, (pi / 2, 0, 0))
    return _selesai(36, 14)
def mtk7_pensil_senter():
    """Pensil (dua ujung) dan senter (satu pangkal), 360 x 200."""
    x, z = _di(60, 22, 200); K = lambda n, w: mat(n, w, .4, lapis=.6); u = x + 18
    antara((x + 1.5, 0, z), (u - 2.2, 0, z), .55, K('pensil', '#f0b429'), seg=6); antara((u - 2.2, 0, z), (u - .5, 0, z), .55, kayu('serut', '#e2b885', '#c9955d', 1, 'X'), .16, tumpul=0); antara((u - .55, 0, z), (u, 0, z), .17, K('grafit', '#30343f'), .02, tumpul=0); antara((x + .8, 0, z), (x + 1.6, 0, z), .57, mat('cincin', '#c9ced8', .25, logam=1)); antara((x, 0, z), (x + .85, 0, z), .54, K('penghapus', '#e88f95'), tumpul=.2)
    x, z = _di(60, 109, 200); b = mat('badan senter', '#333a4d', .35, lapis=.6); antara((x - 4.6, 0, z), (x - 1.6, 0, z), .75, b, tumpul=.15); antara((x - 1.7, 0, z), (x - .9, 0, z), .75, b, 1.15); antara((x - .95, 0, z), (x, 0, z), 1.18, mat('kepala', '#d9483b', .3, lapis=.7), tumpul=.12); cakram_x = antara((x - .02, 0, z), (x + .04, 0, z), .98, mat('kaca', '#fff2b8', .1, pijar=1.2)); kubus((.7, .3, .2), (x - 2.9, -.62, z + .35), mat('saklar', '#d9483b', .4), .06); return _selesai(36, 8)
def mtk7_pembuka():
    """Jam dinding pukul 3.30 di atas meja belajar."""
    kubus((14, .2, 9), (0, 1.6, 3.5), mat('dinding', '#f3dcc0', .95, benjol=.12, frek=30), 0); kubus((14, 3, .16), (0, .3, .0), kayu('meja', '#b97b45', '#83522b', .8, 'X', .4, .3), .04); _muka_jam(.35, 1.85, .95, 1.45, (3, 30))
    for i, (w, l, t) in enumerate((('#2f6f8f', 1.5, .2), ('#d9694a', 1.35, .16), ('#e3b24a', 1.42, .22))): z = .08 + (0, .2, .36)[i]; kubus((l - .06, .95, t - .05), (-1.75 + .05 * i, .5, z + t / 2), mat('isi', '#f6ecd6', .9), .01); [kubus((l, 1, .03), (-1.75 + .05 * i, .5, z + q), mat('sampul' + w, w, .5), .01) for q in (.015, t - .015)]; kubus((.03, 1, t), (-1.75 + .05 * i - l / 2, .5, z + t / 2), mat('punggung' + w, w, .5), .01)
    wadah(.24, .55, .03, mat('gelas', '#3f8f7c', .4, lapis=.5), (2.0, .6, .08))
    for a, c, w in ((-.10, .06, '#f0b429'), (.02, -.05, '#d9483b'), (.12, .04, '#2f62d9')): antara((2.0 + a * .4, .6 + c, .15), (2.0 + a * 1.7, .6 + c * 1.6, 1.05), .035, mat('pensil' + w, w, .4), seg=6); antara((2.0 + a * 1.7, .6 + c * 1.6, 1.05), (2.0 + a * 1.9, .6 + c * 1.8, 1.17), .035, mat('ujung', '#e2b885', .7), .004, seg=6)
    bubut([(0, 0), (.24, 0), (.33, .42), (.35, .44), (.35, .5), (.28, .5), (.27, .4), (0, .4)], mat('pot', '#c96a45', .8), (2.95, .7, .08)); d = mat('daun', '#4f9a55', .5, ragam=.3)
    for i in range(16):
        a = 2.4 * i; q = .25 + .5 * (i % 4) / 3; o = bola(.24, (2.95 + .26 * cos(a), .7 + .26 * sin(a), .75 + q * .8), d, (.55, .12, 1.3), 24, rot=(.7 * sin(a) * (1.1 - q), .7 * cos(a) * (1.3 - q), a))
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-4, -4, 5.5), 420, 1.6, '#ffe9c9', (0, 1, 1.5)); lampu((4, -4, 3), 90, 3, '#dbe8ff', (0, 1, 1.2)); kamera((0, -7.4, 1.9), (.35, 1, 1.45), 48); return dict(terang=.1)

# ---------- pelajaran 2 sampai 9 ----------
from adegan_gerak import orang, mobil
from adegan_fisika import pohon, cemara, rumah

def lempeng(P, tebal, m, pos=(0, 0, 0), rot=(0, 0, 0), lubang=(), tumpul=.04):
    """Lempeng datar dari titik-titik tepinya, boleh berlubang; terletak di bidang xy."""
    c = bpy.data.curves.new('lempeng', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = tebal / 2 - tumpul; c.bevel_depth = tumpul; c.bevel_resolution = 3; c.offset = -tumpul
    for k in (P, *lubang):
        s = c.splines.new('POLY'); s.points.add(len(k) - 1); s.use_cyclic_u = True
        for q, p in zip(s.points, k): q.co = (*p, 0, 1)
    o = bpy.data.objects.new('lempeng', c); kol.objects.link(o); c.materials.append(m); o.location = pos; o.rotation_euler = rot; return o
def lingkar(x, y, r, a0=0, a1=2 * pi, n=48, ry=None): return [(x + r * cos(a0 + (a1 - a0) * i / n), y + (ry or r) * sin(a0 + (a1 - a0) * i / n)) for i in range(n)]
def _meja(l, t, a='#e3bd8c', b='#c79a64', z=0):
    """Papan meja selebar l dan setinggi t, dilihat dari atas; permukaannya di z."""
    kubus((l, t, .2), (0, 0, z - .6), mat('celah', '#8a6238', .9), 0); n = round(t / 5) or 1
    for j in range(n): kubus((l, t / n - .05, .4), (0, -t / 2 + t / n * (j + .5), z - .2), kayu(f'meja {j}', *random.choice(((a, b), (campur(a, b, .25), campur(b, '#000000', .08)))), .35, 'X', .5, .2), .04)
def _sorot(terang=0, tembus=False): langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .75); matahari((.45, .6, -.9), 2.6, '#fff0da', 7); return dict(terang=terang, tembus=tembus)

def _gunting(i, warna_, putar=0, pos=(0, 0, 0), s=1):
    """Satu belahan gunting; garis tengahnya di sumbu x, porosnya di titik nol. i = 0 atau 1 (cerminnya)."""
    t = 1 if i else -1; z = .16 * i; b = mat('baja', '#c4cad6', .22, logam=1); g = mat('gagang' + warna_, warna_, .35, lapis=.6)
    with Kumpul() as k:
        lempeng([(-1.6, .42 * t), (8.6, .0), (-1.6, -.42 * t)][::t], .13, b, (0, 0, z), tumpul=.03); lempeng([(-3.6, .34), (-1.1, .46), (-1.1, -.46), (-3.6, -.34)][::-1], .3, g, (0, 0, z), tumpul=.1)
        lempeng(lingkar(-5.6, .55 * t, 2.3, ry=1.55), .42, g, (0, 0, z), lubang=(lingkar(-5.6, .55 * t, 1.55, ry=.9),), tumpul=.14)
    return induk(k.isi, pos, (0, 0, putar), s)
def _poros(pos=(0, 0, 0), s=1): silinder(.42 * s, .3 * s, (pos[0], pos[1], pos[2] + .12 * s), mat('poros', '#8d94a3', .25, logam=1), .06 * s)
def mtk7_gunting():
    """Dua belahan gunting, 200 x 120; porosnya di (100, 30) dan (100, 90)."""
    _gunting(0, '#2f62d9', pos=(0, 3, 0)); _gunting(1, '#e08a1e', pos=(0, -3, 0)); return _selesai(20, 90)
def mtk7_gunting_meja():
    """Gunting terbuka di atas meja dengan kertas warna."""
    _meja(44, 30); p = (.5, -.3, .3); _gunting(0, '#d9483b', rad(25), p, .9); _gunting(1, '#d9483b', rad(-25), p, .9); _poros((p[0], p[1], .45), .9)
    for i, (x, y, a, w, l) in enumerate(((-9, 4.6, .3, '#8fb8f0', 6), (-7.6, 5.2, -.15, '#f6c65b', 5.4), (9.4, -5, .4, '#8fcf9f', 5.5))): kubus((l, l * .75, .04), (x, y, .03 + .05 * i), mat('kertas' + w, w, .9), .005, (0, 0, a))
    for i in range(5): lempeng([(0, 0), (1.1, .1), (.5, .9)], .04, mat(f'potongan {i % 3}', ('#8fcf9f', '#f6c65b', '#8fb8f0')[i % 3], .9), (7 + 1.1 * i, 3.4 + sin(i * 2) * 1.2, .05), (0, 0, i * 1.3), tumpul=.005)
    kamera((0, -17, 21), (0, -.3, 0), 48); return _sorot(.05)
def mtk7_meja():
    """Alas kerja dari papan, 360 x 220."""
    _meja(36, 22); return _selesai(36, 90)

def mtk7_jalan():
    """Dua jalan sejajar yang dipotong jalan miring 60 derajat, 360 x 240; persimpangannya di (206, 75) dan (154, 165)."""
    kubus((40, 28, .2), (0, 0, -.1), mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2), 0); a, p = mat('aspal', '#5b6170', .9, benjol=.2, frek=30), mat('marka', '#f5f3ea', .7); d = (cos(rad(60)), sin(rad(60)))
    for y in (4.5, -4.5): kubus((40, 2.6, .06), (0, y, .03), a, 0)
    kubus((40, 2.6, .06), (0, 0, .032), a, 0, (0, 0, rad(60)))
    for y in (4.5, -4.5):
        for i in range(-13, 14):
            if abs(i * 1.4 - y / tan60) > 2.4: kubus((.7, .12, .02), (i * 1.4, y, .075), p, 0)
    for i in range(-14, 15):
        t = i * 1.0
        if all(abs(t * d[1] - y) > 1.9 for y in (4.5, -4.5)): kubus((.55, .12, .02), (t * d[0], t * d[1], .075), p, 0, (0, 0, rad(60)))
    for x, y, r, w in ((-13, 0, 0, '#c25d3c'), (-7, .6, 0, '#3f6fb0'), (9, 0, 0, '#c25d3c'), (14, -.5, 0, '#7a8a3f'), (-13, 9.6, 0, '#3f6fb0'), (12, 9.8, 0, '#c25d3c'), (-14, -9.8, 0, '#7a8a3f'), (6, -9.8, 0, '#3f6fb0')):
        kubus((3.4, 2.6, 1.2), (x, y, .6), mat('dinding', '#f3e7d3', .85), .05); m = mat('atap' + w, w, .7); [kubus((3.8, 1.62, .1), (x, y + .75 * s, 1.55), m, .02, (-s * rad(28), 0, 0)) for s in (1, -1)]
    for x, y in ((-10, 1), (-3.8, -1.4), (-4, 1.6), (4, .8), (6, -1.4), (11.6, 1.6), (16.6, 1.4), (-9, 9), (-4, 9.6), (0, 8.6), (7.6, 9.4), (16, 9.2), (-9.8, -9.4), (0, -9.4), (2, -10.6), (10.6, -9.6), (15, -9.2), (-16.6, -1.2)): bola(random.uniform(.7, 1), (x, y, .9), mat('daun', '#4f9147', .85, benjol=.7, frek=4, jarak=.15, ragam=.6), (1, 1, .9), 32, goyang=.25)
    for x, y, w, r in ((-9, 3.9, '#d9483b', 0), (11, 5.15, '#2f62d9', pi), (9, -5.1, '#f0b429', 0), (-12, -3.9, '#f4f4f0', pi)): _mobil_atas(x, y, w, r)
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.5, -.55, -1), 2.6, '#fff0da', 4); kamera_datar(36, 90); return dict(tembus=False)
tan60 = 3 ** .5
def _mobil_atas(x, y, w, r):
    with Kumpul() as g: kubus((2.2, 1.0, .5), (0, 0, .35), mat('cat' + w, w, .3, lapis=.8), .2); kubus((1.1, .84, .35), (-.1, 0, .72), mat('kaca mobil', '#2b3444', .15, lapis=1), .14); kubus((.72, .74, .06), (-.12, 0, .9), mat('cat' + w, w, .3, lapis=.8), .03)
    induk(g.isi, (x, y, .06), (0, 0, r))

def _sobek(P, r, m, pos, rot, benih):
    """Sudut kertas bertitik sudut di nol antara arah P[0] dan P[1] (radian), tepi luarnya sobek."""
    random.seed(benih); a, b = P; n = 26; T = [(0, 0)] + [((r + (random.uniform(-.16, .16) if 0 < i < n else 0)) * cos(a + (b - a) * i / n), (r + random.uniform(-.16, .16)) * sin(a + (b - a) * i / n)) for i in range(n + 1)]
    lempeng(T, .06, m, pos, (0, 0, rot), tumpul=.008)
def mtk7_sobekan():
    """Segitiga kertas utuh, dan tiga sudut sobekan yang berjajar di sepanjang penggaris. Sudutnya 65, 50, dan 65 derajat."""
    _meja(44, 32, '#c99a68', '#a3743f'); w = [mat(n, h, .9) for n, h in (('biru', '#5b8def'), ('jingga', '#f2a03d'), ('hijau', '#58b57c'))]; q = mat('putih', '#fbf8ef', .9)
    A, B, C = (-13.4, -3.6), (-4.6, -3.6), (-9, 5.84); lempeng([A, B, C], .06, q, (0, 0, .05), tumpul=.008); a = rad(65)
    for (x, y), s, e, m, k in ((A, 0, a, w[0], 1), (B, pi - a, pi, w[2], 3), (C, pi + a, 2 * pi - a, w[1], 2)): _sobek((s, e), 2.9, m, (x, y, .1), 0, k)
    o = (7, -2.6); _sobek((0, a), 4.2, w[0], (*o, .06), 0, 1); _sobek((a, a + rad(50)), 4.2, w[1], (*o, .08), 0, 2); _sobek((a + rad(50), pi), 4.2, w[2], (*o, .1), 0, 3)
    kubus((15, 1.7, .16), (7, -3.5, .1), mat('penggaris', '#f3d36b', .35, lapis=.6), .05); [kubus((.05, .7 if i % 5 == 0 else .4, .02), (.2 + .55 * i, -2.72 - (.35 if i % 5 == 0 else .2), .185), mat('garis', '#3a3324', .8), 0) for i in range(26)]
    kamera((-.9, -20, 28), (-.9, .4, 0), 40); return _sorot(.05)

KUNCI = [(-4 + 2 * cos(a), 2 * sin(a)) for a in [rad(13 + 334 * i / 40) for i in range(41)]] + [(2.2, -.45), (2.2, -1.5), (3.1, -1.5), (3.1, -.9), (3.7, -.9), (3.7, -1.9), (4.7, -1.9), (4.7, -.45), (5.6, -.45), (6, 0), (5.6, .45)]
def _kunci(m, pos=(0, 0, 0), rot=0, balik=False, s=1): o = lempeng(KUNCI, .4, m, pos, (pi if balik else 0, 0, rot), (lingkar(-4.7, 0, .7),), .08); o.scale = (s,) * 3; return o
def mtk7_kunci():
    """Satu kunci, 130 x 50; titik nolnya di (65, 25)."""
    _kunci(mat('kuningan', '#e0a63a', .28, logam=.85, lapis=.4)); return _selesai(13, 90)
def mtk7_kunci_meja():
    """Kunci asli dan kembarannya: yang kedua terbalik dan miring."""
    _meja(40, 28, '#a9754a', '#7c4f2c'); k = mat('kuningan', '#e6ad3f', .3, logam=.9); _kunci(k, (-5.6, .6, .3), rad(18), s=1); _kunci(mat('perak', '#d3d8e2', .28, logam=.95), (6.2, -.6, .3), rad(-38), True)
    bpy.ops.mesh.primitive_torus_add(major_radius=1.5, minor_radius=.1, location=(-11.2, -1.2, .35), rotation=(rad(8), 0, 0), major_segments=96); bpy.context.object.data.materials.append(mat('cincin', '#c9ced8', .2, logam=1)); bpy.context.object.data.shade_smooth()
    kamera((-.2, -19, 25), (-.2, -.4, 0), 40); return _sorot(.05)

def mtk7_foto():
    """Pemandangan untuk foto 5 x 4 yang ditarik siswa."""
    kubus((80, 80, .2), (0, 20, -.1), mat('rumput', '#86b862', .95, ragam=.4, gelap='#659a48', frek=1.2), 0)
    for x, y, r, h, w in ((-16, 44, 15, 13, '#7f9bb5'), (6, 50, 19, 17, '#8ea8c0'), (26, 44, 14, 11, '#7f9bb5')): bubut([(r, 0), (r * .72, h * .28), (r * .42, h * .62), (r * .16, h * .92), (0, h)], mat('gunung' + str(x), w, .95, benjol=.7, frek=1.2, jarak=.6, ragam=.4), (x, y, 0), seg=64, sudut=0)
    rumah(1.2, 9, 0, 5.2, 4, 2.8); pohon(-4.4, 7.4, 0, 1.5); cemara(6.6, 10, 0, 5.4); cemara(8.3, 11.6, 0, 4.4); bola(.75, (-2.2, 2.4, .75), mat('bola', '#d9483b', .4, lapis=.6))
    langit([(-1, '#a9c0a0'), (0, '#dbeefc'), (.35, '#8cc3f2'), (1, '#4d93dc')], .8); matahari((-.5, .7, -.6), 3.2, '#ffeccc', 2); kamera((0, -9, 2.7), (.7, 8, 2.5), 34); return dict(terang=.1)

def _siku(L, m, pos, rot, t=.2):
    """Penggaris segitiga 30-60-90 dengan kaki pendek L."""
    h = L * tan60; d = .17 * L; a, b = (d, d), (d, h - d * 3.73); c = (L - d * 1.73, d); return lempeng([(0, 0), (L, 0), (0, h)], t, m, pos, (0, 0, rot), ([a, b, c],), .04)
def mtk7_penggaris():
    """Dua penggaris segitiga yang bentuknya sama tetapi ukurannya berbeda."""
    _meja(44, 32, '#d8b184', '#b98a55'); kubus((17, 12, .06), (-6.6, 1.2, .03), mat('kertas', '#fbf8ef', .9), .01, (0, 0, .12)); _siku(7.4, mat('biru', '#4f86f2', .2, lapis=.8), (-11.8, -5, .2), .06); _siku(4.2, mat('jingga', '#f2a03d', .2, lapis=.8), (5.2, -4.4, .2), -.1)
    antara((12.2, -5.4, .4), (15, 4.6, .4), .32, mat('pensil', '#58b57c', .4, lapis=.5), seg=6); antara((15, 4.6, .4), (15.25, 5.5, .4), .32, mat('serut', '#e2b885', .7), .05, seg=6); kamera((.6, -20, 27), (.6, .7, 0), 38); return _sorot(.05)

def _pizza(x, y, r):
    random.seed(int(r * 10)); bubut([(0, .0), (r * .97, 0), (r, .12), (r * .985, .34), (r * .93, .42), (r * .87, .3), (0, .24)], mat('roti', '#d99a4e', .8, benjol=.5, frek=3, ragam=.6, gelap='#a9652a'), (x, y, 0)); silinder(r * .88, .1, (x, y, .24), mat('keju', '#f3c14f', .5, benjol=.7, frek=2.2, ragam=.5, gelap='#e08a2e', lapis=.3), .05); T = []
    while len(T) < round(1.3 * r * r / 1.6):
        a, q = random.uniform(0, 2 * pi), r * .78 * random.uniform(0, 1) ** .5; p = (q * cos(a), q * sin(a))
        if all(math.dist(p, k) > 1.02 for k in T) or random.random() < .002: T.append(p)
    for i, (u, v) in enumerate(T):
        if i % 3 < 2: silinder(.46, .1, (x + u, y + v, .32), mat('tomat', '#cf3f2c', .45, lapis=.4), .04)
        else: bola(.3, (x + u, y + v, .38), mat('kemangi', '#4c9a48', .6), (1.4, .8, .25), 24, rot=(0, 0, i))
def mtk7_pizza():
    """Dua pizza dari atas, 360 x 210; garis tengahnya 8 dan 16 satuan, pusatnya di (70, 105) dan (240, 105)."""
    _meja(36, 21, '#b98456', '#8f5f36')
    for x, r in ((-11, 4), (6, 8)): silinder(r + .7, .2, (x, 0, .1), mat('talenan', '#eef1f6', .35, lapis=.5), .08); _pizza_di(x, r)
    return _selesai(36, 90)
def _pizza_di(x, r):
    with Kumpul() as g: _pizza(0, 0, r)
    induk(g.isi, (x, 0, .2))

def mtk7_lapangan():
    """Pohon dan tongkat dengan bayangannya di lapangan."""
    kubus((120, 120, .2), (0, 30, -.1), mat('rumput', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); pohon(-4.6, 8, 0, 1.9); antara((.6, -3.4, 0), (.6, -3.4, 1.5), .06, mat('tongkat', '#d9483b', .5))
    for x, y, t in ((-15, 24, 6), (-11, 28, 7), (-5, 30, 6), (3, 29, 7), (9, 27, 6), (14, 25, 7), (19, 26, 6)): cemara(x, y, 0, t)
    langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .7); matahari((.8, .04, -.62), 3.6, '#ffe6bd', 1.2); kamera((.6, -14, 4.2), (.4, 4, 2.1), 32); return dict(terang=.1)
def _tanah(y, H): z = _di(0, y, H)[1]; kubus((35.4, 3, .9), (0, .1, z - .46), mat('tanah', '#a9784a', .95, ragam=.5), .1); kubus((35.42, 3.02, .16), (0, .1, z - .08), mat('rumput', '#7fb458', .9, ragam=.4), .06); return z
def mtk7_bayangan():
    """Tongkat dan pohon di tanah datar, 360 x 220; tanahnya di y = 185, tongkat di x = 24 setinggi 30, pohon di x = 130 setinggi 120."""
    z = _tanah(185, 220); x = _di(24, 0, 220)[0]; antara((x, 0, z), (x, 0, z + 3), .16, mat('tongkat', '#d9483b', .4, lapis=.4)); x = _di(130, 0, 220)[0]
    antara((x, 0, z), (x, 0, z + 5.4), .55, mat('batang', '#7a5638', .8, benjol=.5), .34); d = mat('daun', '#5f9a4a', .85, benjol=.7, frek=2, jarak=.2, ragam=.6, frek2=.9)
    for a, b, r in ((0, 7.4, 2.7), (-1.9, 6.2, 2.1), (1.9, 6.2, 2.1), (0, 9.7, 2.3), (-1.2, 8.7, 2.0), (1.3, 8.6, 2.0)): bola(r, (x + a, random.uniform(-.5, .5), z + b), d, seg=40, goyang=.12)
    return _selesai(36, 8)
def mtk7_cermin():
    """Tiang bendera dan cermin di tanah, 360 x 230; tanahnya di y = 200, tiang di x = 320 setinggi 168, cermin di x = 96."""
    z = _tanah(200, 230); x = _di(320, 0, 230)[0]; antara((x, 0, z), (x, 0, z + 16.6), .2, mat('tiang', '#d5dae4', .3, logam=.7), .15); bola(.26, (x, 0, z + 16.6), mat('emas', '#e6b03a', .3, logam=1)); silinder(.8, .5, (x, 0, z), mat('umpak', '#b9bcc6', .8), .1)
    for i, w in enumerate(('#d9293b', '#f7f7f4')): lembar(lambda u, v, i=i: (x - .2 - 4.2 * u, .35 * sin(u * 7) * u, z + 16.2 - 1.35 * (i + v)), 40, 6, mat('kain' + w, w, .8), tebal=.03)
    x = _di(96, 0, 230)[0]; kubus((1.7, 1.6, .14), (x, 0, z + .07), mat('bingkai', '#3b465c', .4), .05); kubus((1.45, 1.35, .02), (x, 0, z + .15), mat('cermin', '#dfeaf5', .03, logam=1), .005); return _selesai(36, 8)
def mtk7_pengamat():
    """Orang yang menghadap ke kanan, 40 x 60; kakinya di (20, 55)."""
    with Kumpul() as g: orang(dict(leher=(.05, 1.9), siku=((-.25, .95), (.3, .95)), tangan=((-.05, .1), (.5, .15)), lutut=((-.05, -1.15), (.2, -1.15)), kaki=((-.2, -2.25), (.25, -2.25))), '#2f62d9', '#3b465c', 1)
    e = induk(g.isi); bpy.context.view_layer.update(); q = [o.matrix_world @ Vector(c) for o in g.isi if o.type == 'MESH' for c in o.bound_box]; a, b = min(p.z for p in q), max(p.z for p in q); s = 4.5 / (b - a); e.scale = (s,) * 3; e.location = (-s * (min(p.x for p in q) + max(p.x for p in q)) / 2, 0, -2.5 - a * s); return _selesai(6, 6)
def mtk7_sungai():
    """Sungai dari atas, 360 x 240; airnya antara y = 62 dan y = 158, pohon P di (80, 55)."""
    r = mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2); kubus((36, 24, .2), (0, 0, -.5), mat('air', '#4f9fd8', .12, lapis=1, benjol=.35, frek=3, jarak=.05, ragam=.25), 0)
    for t, y in ((1, 5.8), (-1, -3.8)):
        T = [(-18 + .5 * i, y + (.16 * sin(i * .9) + .12 * sin(i * 2.3)) * t) for i in range(73)]; lempeng((T + [(18, 12.5 * t), (-18, 12.5 * t)])[::-t], .5, r, (0, 0, -.2), tumpul=.02); lempeng((T + [(p, q + .45 * t) for p, q in T[::-1]])[::-t], .5, mat('pasir', '#e3cf9c', .95), (0, 0, -.185), tumpul=.02)
    for x, y, q in ((-10, 6.9, 1.15), (-15.4, 9.6, .9), (-3.4, 10, 1), (2.6, 8.4, .8), (8.4, 10.2, 1.1), (14.6, 8, .95), (-15.8, -9, 1), (-9.6, -10.6, .8), (16, -10, 1)): bola(q, (x, y, 1), mat('daun', '#4f9147', .85, benjol=.7, frek=4, jarak=.15, ragam=.6), (1, 1, .9), 32, goyang=.25)
    langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.5, -.55, -1), 2.6, '#fff0da', 4); kamera_datar(36, 90); return dict(tembus=False)
