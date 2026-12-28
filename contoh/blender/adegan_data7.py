"""Matematika Kelas 7 bab 6, Data dan Diagram. Gambar alat berlatar tembus; 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_gerak import _selesai, mobil, sepeda, ban
from adegan_kesebangunan import _meja, _sorot, _pizza, lempeng, lingkar

WARNA = ('#2f62d9', '#e08a1e', '#2f9e6b', '#d9483b', '#7c4fd0')
def _ruang(terang=.1):
    kubus((60, 16, .3), (0, 3, -.15), kayu('meja', '#c08a55', '#8b5c34', .8, 'X', .4, .3), .05); kubus((60, .2, 30), (0, 11, 12), mat('dinding', '#f1dfc6', .95, benjol=.1, frek=20), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .65); lampu((-9, -11, 14), 2600, 4, '#ffe9c9', (0, 2, 2)); lampu((10, -10, 8), 700, 6, '#dbe8ff', (0, 2, 2)); return dict(terang=terang)
def _buku(x, y, z, w, l=3.4, t=.5, putar=0):
    with Kumpul() as g:
        kubus((l - .12, 2.3, t - .12), (0, 0, t / 2), mat('isi', '#f6ecd6', .9), .02); m = mat('sampul' + w, w, .5); [kubus((l, 2.42, .06), (0, 0, q), m, .02) for q in (.03, t - .03)]; kubus((l, .07, t), (0, -1.2, t / 2), m, .02)
    induk(g.isi, (x, y, z), (0, 0, putar))
def data_meja():
    """Tumpukan buku yang bisa dihitung dan mangkuk apel di timbangan yang diukur beratnya."""
    for i in range(5): _buku(-4.6 + .12 * sin(i * 2), 1, .56 * i, WARNA[i], putar=.05 * sin(i * 3))
    b = mat('timbangan', '#e8ecf2', .3, lapis=.6); kubus((4.6, 3, .8), (4, 1, .4), b, .2); kubus((2, .05, .5), (4, -.52, .42), mat('layar', '#22384a', .2, lapis=1), .03); silinder(1.5, .2, (4, 1, .85), mat('piringan', '#b9c0cc', .3, logam=.7), .05); wadah(1.5, 1.0, .08, mat('mangkuk', '#3f8f7c', .4, lapis=.5), (4, 1, 1.05), bibir=.05)
    for a, r, z in ((0, .75, 1.75), (2.1, .75, 1.75), (4.2, .75, 1.75), (1, .15, 2.55)): o = (4 + r * cos(a), 1 + r * sin(a), z); bola(.66, o, mat('apel', '#d43c2f', .3, lapis=.6, ragam=.3, gelap='#b5842e'), (1, 1, .9)); antara((o[0], o[1], z + .45), (o[0] + .08, o[1], z + .85), .05, mat('tangkai', '#5d3a22', .8))
    r = _ruang(); kamera((0, -15, 5.2), (0, 1, 1.9), 37); return r
def data_buku():
    """Empat tumpukan buku yang tingginya seperti diagram batang: 4, 7, 5, dan 2 buku."""
    for k, n in enumerate((4, 7, 5, 2)):
        for i in range(n): _buku(-7.2 + 4.8 * k + .06 * sin(i * 2 + k), 1, .52 * i, WARNA[k], putar=.03 * sin(i * 3 + k))
    r = _ruang(); kamera((0, -18, 4.4), (0, 1, 1.9), 33); return r

def _kecambah(h, x=0, y=0, pot=True):
    """Kecambah setinggi h di pot; permukaan tanahnya di z = 1,3."""
    if pot: bubut([(0, 0), (.62, 0), (.85, 1.15), (.95, 1.18), (.95, 1.45), (.82, 1.45), (.8, 1.25), (0, 1.25)], mat('pot', '#c96a45', .8), (x, y, 0)); silinder(.8, .1, (x, y, 1.22), mat('tanah', '#5a3d2a', 1, benjol=1, frek=9), .03)
    if h <= 0: return
    b, d = mat('batang', '#8cc06a', .5, sss=.1), mat('daun', '#4f9f4a', .45, lapis=.2, ragam=.25); T = [(x + .12 * sin(q * 2.4) * min(h, 3) / 3, y, 1.25 + h * q) for q in [i / 8 for i in range(9)]]; pipa(T, .07 + .008 * h, b); n = 1 + int(h // 1.6)
    for i in range(n):
        q = 1 - i / n * .75; p = T[round(q * 8)]; s = (.25 + .1 * min(h, 5)) * (1 - .1 * i)
        for a in (1, -1): bola(s, (p[0] + a * s * .85, p[1], p[2] + s * .18), d, (1, .5, .14), 24, rot=(0, -a * .45, 0))
TINGGI = (0, 0, 1, 3, 7, 12, 15, 17, 18)
def data_kecambah():
    """Sembilan sikap kecambah, hari 0 sampai 8; tiap kotak 90 x 110, tanahnya di y = 90, 1 cm = 4 satuan."""
    for i, h in enumerate(TINGGI): _kecambah(h * .4, -36 + 9 * i, 0)
    return _selesai(81, 5, (0, 0, 4.75))
def data_pot():
    """Lima pot berderet, makin ke kanan makin tinggi."""
    for i, h in enumerate((.5, 1.3, 2.6, 4.1, 4.7)): _kecambah(h, -6 + 3 * i, 1)
    r = _ruang(); kamera((0, -16, 4.6), (0, 1, 3.0), 35); return r

def _kumpul(buat):
    with Kumpul() as g: buat()
    return g
def _bus():
    k = mat('kaca bus', '#22344a', .1, lapis=1); kubus((7.6, 2, 2.7), (0, 0, 1.85), mat('bus', '#2f62d9', .3, lapis=.8), .28); kubus((7.62, 2.02, .22), (0, 0, 1.25), mat('garis', '#f4f4f0', .4), .03)
    for s in (-1, 1): [kubus((1.0, .06, .95), (-2.95 + 1.15 * i, s * 1.01, 2.25), k, .06) for i in range(5)]; kubus((.8, .06, 1.75), (3.1, s * 1.01, 1.75), k, .06); [ban(x, s * .85, .55, .55, .34) for x in (-2.2, 1.9)]
def _truk():
    k = mat('kaca bus', '#22344a', .1, lapis=1); kubus((4.7, 2.1, 2.7), (-1.15, 0, 2.05), mat('bak', '#f0b429', .45, lapis=.4), .08); kubus((2.0, 1.9, 2.1), (2.4, 0, 1.6), mat('kabin', '#2f9e6b', .3, lapis=.8), .22); kubus((7.2, 1.2, .25), (-.1, 0, .62), mat('rangka', '#3a3e48', .6), .04)
    for s in (-1, 1): kubus((.9, .06, .8), (2.7, s * .96, 2.05), k, .06); [ban(x, s * .85, .52, .52, .34) for x in (-2.5, -1.2, 2.4)]
def data_kendaraan():
    """Empat kendaraan, satu baris: mobil, bus, truk, sepeda; tiap kotak 90 x 50, rodanya menyentuh y = 45."""
    mobil(-13.5, 0, '#d9483b', 1.25); [induk(g.isi, (x, 0, 0)) for g, x in ((_kumpul(_bus), -4.5), (_kumpul(_truk), 4.5))]
    with Kumpul() as g: sepeda(0, 0)
    bpy.context.view_layer.update(); q = [o.matrix_world @ Vector(c) for o in g.isi if o.type != 'EMPTY' for c in o.bound_box]; a, b = [f(p.x for p in q) for f in (min, max)]; z = min(p.z for p in q); s = 4.6 / (b - a); induk([o for o in g.isi], (13.5 - s * (a + b) / 2, 0, -s * z), skala=s); return _selesai(36, 3, (0, 0, 2))
def data_pizza():
    """Pizza dengan satu potongan yang digeser keluar."""
    _meja(44, 32, '#b98456', '#8f5f36'); silinder(7.4, .25, (0, 0, .1), mat('talenan', '#e9d3ad', .6), .08)
    with Kumpul() as g: _pizza(0, 0, 6.4)
    e = induk(g.isi, (0, 0, .35)); m = mat('sela', '#7d5232', .9)
    for a in (rad(90), rad(18)): kubus((6.7, .16, .5), (3.35 * cos(a), 3.35 * sin(a), .72), m, 0, (0, 0, a))
    kubus((6.6, .1, .5), (3.3 * cos(rad(234)), 3.3 * sin(rad(234)), .72), m, 0, (0, 0, rad(234))); kamera((0, -15, 20), (0, .1, 0), 40); return _sorot(.05)
def data_kelereng():
    """Kelereng bersusun di atas papan berangka: 2, 4, 3, dan 1 kelereng."""
    kubus((14, 2.4, .5), (0, 1, .25), kayu('papan', '#dcb27d', '#b98a55', .8, 'X', .4, .3), .08)
    for k, n in enumerate((2, 5, 3, 1)):
        for i in range(n): bola(.62, (-4.5 + 3 * k, 1, 1.12 + 1.22 * i), mat('kelereng' + str((i + k) % 5), WARNA[(i + k) % 5], .06, lapis=1), seg=48)
        x = -4.5 + 3 * k; [antara((x + s * .74, 1.1, .5), (x + s * .74, 1.1, 6.9), .06, mat('kawat', '#c9ced8', .2, logam=1)) for s in (1, -1)]
    r = _ruang(); kamera((0, -16, 4.6), (0, 1, 3.3), 38); return r
def data_botol():
    """Dua botol jus; botol kanan dua kali lebih tinggi dan dua kali lebih lebar."""
    for x, s in ((-3.6, 1), (2.8, 2)):
        with Kumpul() as g:
            bubut([(0, 0), (.62, 0), (.7, .08), (.7, 1.45), (.62, 1.7), (.3, 2.05), (.28, 2.35), (0, 2.35)], mat('jus', '#f08a1c', .18, lapis=1), (0, 0, 0)); silinder(.34, .32, (0, 0, 2.3), mat('tutup', '#2f9e6b', .4), .05); bubut([(.715, .45), (.715, 1.2)], mat('label', '#fdf6e6', .7), (0, 0, 0), tutup=False)
            bola(.26, (0, -.56, .82), mat('jeruk', '#ee7d12', .5), (1, .75, 1), 32)
        induk(g.isi, (x, 1, 0), skala=s)
    r = _ruang(); kamera((0, -15, 4), (0, 1, 2.45), 46); return r
