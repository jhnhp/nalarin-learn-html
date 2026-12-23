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
    for j in range(6): kubus((36, 4.96, .4), (0, -12.5 + 5 * j, -.2), kayu(f'meja {j}', *random.choice((('#e3bd8c', '#c79a64'), ('#dcb27d', '#bd8f59'), ('#e8c598', '#cda36d'))), .35, 'X', .5, .2), .04)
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
