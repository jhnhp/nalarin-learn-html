"""Fisika Kelas 11 bab 4, Fluida. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from math import exp
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, cairan, lebur, kepulan
from fauna import hewan
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import orang, kapsul, DIAM, _selesai, _di, profil
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang, _meja_studio, _teratai
from adegan_trigonometri import _anak, _semak, _belakang
from adegan_hayati import _gunung, _laut, _pisang
from adegan_hijau import _cahaya_gambar
from adegan_energi import _awan, _kelapa
from adegan_iklim import _karang, _otak, _bakau
from adegan_sistem_linear import _mobil
from adegan_m11_lingkaran import _pekerja

BIRU, MERAH, KUNING, HIJAU = '#2f62d9', '#d9493a', '#f0b429', '#37a06b'
def _tokoh(sendi, pos, rot=(0, 0, 0), s=.4, **w):
    with Kumpul() as g: orang(sendi, **w)
    return induk(g.isi, pos, rot, s)
def _pipa_garis(P, r, a, b, n=60):
    """Sedotan bergaris: pipa lurus dari potongan dua warna berselang-seling."""
    p, q = Vector(P[0]), Vector(P[-1])
    for i in range(n): antara(tuple(p.lerp(q, i / n)), tuple(p.lerp(q, (i + 1) / n)), r, (a, b)[i % 2], seg=20, tumpul=0)

def _gradasi(nama, daftar, z0, z1, kuat=1):
    """Bahan menyala yang warnanya berubah menurut tinggi: [(0..1, warna)] dari z0 sampai z1."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); g = n.new('ShaderNodeNewGeometry'); p = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = z0; q.inputs[2].default_value = z1
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = daftar[0][0], warna(daftar[0][1]); e[1].position, e[1].color = daftar[-1][0], warna(daftar[-1][1])
    for t, w in daftar[1:-1]: e.new(t).color = warna(w)
    v = n.new('ShaderNodeEmission'); v.inputs[1].default_value = kuat; o = n.new('ShaderNodeOutputMaterial'); l.new(g.outputs['Position'], p.inputs[0]); l.new(p.outputs['Z'], q.inputs[0]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], v.inputs[0]); l.new(v.outputs[0], o.inputs[0]); return m

# ---------- pelajaran 1: tekanan ----------
def f11f_tongkah():
    """Pencari kerang meluncur di lumpur pantai yang surut, satu lutut bertumpu di papan tongkah dan satu kaki mendorong."""
    m = mat('lumpur', '#7d6a55', .5, lapis=.28, ragam=.4, frek=1.1, benjol=.8, jarak=.09, gelap='#5f5040'); kubus((120, 60, .4), (0, 14, -.2), m, 0); a = random.Random(4)
    for _ in range(26): x, y = a.uniform(-16, 16), a.uniform(-4, 22); bola(1, (x, y, .0), mat('genangan', '#a9c4d6', .04, lapis=1), (a.uniform(.7, 2.6), a.uniform(.25, .7), .012), 32, goyang=.25)
    # jejak papan yang panjang di belakang, dan lubang bekas kaki pendorong
    lembar(lambda u, v: (-22 + 19.6 * u, .06 + .95 * (v - .5) + .5 * (1 - u) ** 2, .02 + .05 * abs(2 * v - 1) ** 4), 60, 8, mat('jejak tongkah', '#8b7860', .18, lapis=.8)); [bola(.26, (-4.6 - 1.9 * i, -.85 + .06 * (i % 2) + .5 * ((4.6 + 1.9 * i) / 19.6) ** 2, .0), mat('bekas kaki', '#4c3f33', .3, lapis=.6), (1.5, .8, .12), 24) for i in range(8)]
    # papan tongkah: hidungnya melengkung naik
    k = kayu('tongkah', '#c08a52', '#87592f', .8, 'X'); lembar(lambda u, v: (-2.7 + 6.6 * u, (v - .5) * 1.25 * min(1, (1.03 - u) * 7) ** .5, .13 + .75 * max(0, u - .72) ** 1.6 * 6 * .28), 60, 8, k, tebal=.1)
    P = dict(leher=(1.35, 1.62), siku=((1.75, .55), (1.95, .7)), tangan=((2.45, -.25), (2.6, -.1)), lutut=((.95, -.92), (-1.0, -.95)), kaki=((-.45, -1.12), (-2.25, -1.45)), tunduk=.18)
    _tokoh(P, (-.5, 0, .98), (0, 0, 0), .62, baju='#2f8fa0', celana='#3b4a63', dy=.36); T = (-.5 + .62 * 1.48, 0, .98 + .62 * 2.75)   # topi caping
    bubut([(1.0, 0), (.98, .04), (.5, .34), (.06, .62), (0, .62)], mat('caping', '#e6c98d', .85, benjol=.6, frek=16, jarak=.03), T, rot=(0, .16, 0))
    # ember berisi kerang
    e = mat('ember', '#d9493a', .4, lapis=.4); bubut([(0, 0), (.46, 0), (.62, .72), (.68, .74), (.64, .78), (.58, .72), (.44, .06), (0, .06)], e, (1.75, 0, .18)); c = mat('kerang', '#cbb59a', .5, ragam=.6, frek=9, gelap='#7d6a55'); [bola(a.uniform(.1, .15), (1.75 + .42 * a.uniform(-1, 1), .42 * a.uniform(-1, 1), .86 + a.uniform(0, .12)), c, (1.2, .9, .7), 16, (a.uniform(0, 3), a.uniform(0, 3), 0)) for _ in range(46)]
    kubus((160, 60, .1), (0, 66, .03), mat('laut jauh', '#7fb2c9', .15, lapis=.8, benjol=.4, frek=1.2), 0)
    for i in range(13): _bakau(-21 + 3.5 * i + a.uniform(-.6, .6), 25 + a.uniform(-1.5, 2.5), 0, a.uniform(1.3, 1.9), i)
    [_gunung(x, 150, r, t, '#8aa7ad', 0, i) for i, (x, r, t) in enumerate(((-48, 34, 12), (16, 44, 16), (66, 30, 10)))]; [_awan(x, 120, z, s, '#ffffff', i) for i, (x, z, s) in enumerate(((-46, 34, 4), (6, 42, 5), (50, 36, 4)))]
    langit([(-1, '#8c7a66'), (0, '#ffe8c8'), (.22, '#c5def0'), (1, '#6ba6dc')], .75); matahari((-.55, .5, -.6), 3.1, '#ffe6bd', 2); kamera((.9, -9.9, 2.75), (.75, 0, 1.35), 40); return dict(terang=.05)
def f11f_balon():
    """Balon merah mengilap, 200 x 200 tembus pandang; bulat dengan jari-jari 90."""
    m = mat('balon', '#e0453a', .16, lapis=1, sss=.25); bola(9, (0, 0, 0), m, seg=96); _cahaya_gambar(2.6); kamera_datar(20, 0); return dict(tembus=True)

# ---------- pelajaran 2: tekanan di dalam air ----------
def _air_dalam():
    langit([(-1, '#0d3f60'), (0, '#2a8fb8'), (.45, '#6fcfe6'), (1, '#e2fbff')], .8); kubus((200, .2, 60), (0, 40, 14), _gradasi('air jauh', [(0, '#8fb9a8'), (.17, '#4f9fae'), (.4, '#1f86ae'), (.72, '#4fb4d2'), (1, '#bdeef8')], -3.4, 13.4, .85), 0)
def cincin_mata(p, arah, m, r=.23):
    """Bingkai kacamata selam dari kayu, tegak lurus `arah`."""
    q = Vector(arah).to_track_quat('Z', 'Y'); pipa([tuple(Vector(p) + q @ Vector((r * cos(t), r * sin(t), 0))) for t in [2 * pi * i / 28 for i in range(28)]], .075, m, True); silinder(r - .02, .03, p, mat('kaca selam', '#bfe3ee', .05, lapis=1), 0, tuple(q.to_euler()))
def _perenang(pos, rot, s, celana='#2f62d9', kulit='#b97b50'):
    """Penyelam bebas mendatar menghadap +x: lengan lurus ke depan, kaki mengayun, berkacamata selam kayu."""
    k, c, r, w = mat('kulit penyelam', kulit, .5, sss=.15), mat('celana renang', celana, .75), mat('rambut', '#1f1714', .7, benjol=.5, frek=9, jarak=.05), kayu('kacamata kayu', '#7a4a2a', '#4d2e1a', 3, 'Z')
    with Kumpul() as g:
        kapsul((-.1, 0, 0), (1.55, 0, .16), .42, k, .5); kapsul((-.35, 0, -.02), (.12, 0, 0), .44, c); antara((1.7, 0, .2), (2.35, 0, .42), .18, k); H = Vector((2.72, 0, .52)); d = Vector((.94, 0, -.34)); bola(.58, tuple(H), k, (1.05, .95, 1)); bola(.62, tuple(H + Vector((-.16, 0, .12))), r, (1, 1, .98), goyang=.05)
        n = d.cross(Vector((0, 1, 0))).normalized(); [cincin_mata(tuple(H + d * .53 + Vector((0, y, 0)) + n * -.02), tuple(d + Vector((0, y * .6, 0))), w) for y in (-.27, .27)]; bola(.09, tuple(H + d * .6 - n * .2 * (-1 if n.z > 0 else 1) * -1), k)
        for y, z in ((-1, .02), (1, .1)): kapsul((1.45, .42 * y, .16), (2.35, .52 * y, .0 + z), .19, k, .16); kapsul((2.35, .52 * y, .0 + z), (3.55, .34 * y, -.18 + z), .15, k, .12); bola(.17, (3.62, .33 * y, -.2 + z), k, (1.5, .8, .5))
        for y, z, q in ((-1, .18, .5), (1, -.2, -.28)): kapsul((-.3, .22 * y, 0), (-1.35, .26 * y, z), .3, c, .23); kapsul((-1.35, .26 * y, z), (-2.45, .26 * y, z + q), .2, k, .14); bola(.17, (-2.72, .26 * y, z + q * 1.2), k, (1.9, .85, .45), rot=(0, q * .4, 0))
    return induk(g.isi, pos, rot, s)
def f11f_penyelam():
    """Penyelam bebas berkacamata kayu meluncur turun ke terumbu karang, permukaan laut terang di atasnya."""
    kubus((160, 60, .4), (0, 20, -3.4), mat('pasir laut', '#b9c0a0', .95, ragam=.35, frek=1.4, benjol=.4, gelap='#93a08a'), .1); W = ('#e2703a', '#c2489a', '#e0a52e', '#7a55c2', '#3f9f7a'); a = random.Random(5); b = mat('batu karang', '#6d7268', .95, benjol=.8, frek=3, jarak=.15, ragam=.5)
    [bola(r, (x, y, -3.3), b, (1.4, 1.1, .75), 32, goyang=.3) for x, y, r in ((-8.6, 3.2, 2.5), (-4.8, 4.6, 1.8), (5.6, 3.4, 2.4), (9.4, 2.6, 2.6), (1.0, 7.5, 2.4))]
    for i, (x, y, z, s) in enumerate(((-8.8, 1.8, -2.0, .85), (-6.9, 1.2, -2.6, .8), (-4.4, 3.2, -2.2, .8), (4.2, 1.8, -2.7, .7), (6.2, 2.2, -1.9, .95), (8.8, .9, -1.9, .95), (10.6, 1.4, -1.6, .8), (.6, 5.4, -2.0, .9))): _karang(x, y, z, s, W[i % 5], i + 1)
    _otak(-5.6, -.6, -3.0, .7, '#a7b04a'); _otak(7.2, -.9, -3.0, .75, '#c98a4a'); _perenang((-1.0, -.6, 1.15), (rad(6), rad(15), rad(-40)), 1.05)
    for n, x, y, z, s, q in (('ikan_kecil', -6.4, 1.4, .9, .5, 0), ('ikan_kecil', -7.6, 2.2, 1.6, .44, 0), ('ikan_kecil', -5.2, 2.6, 1.9, .42, 0), ('ikan_kecil', -8.4, 1.6, .3, .4, 0), ('badut', 5.4, -.4, -1.0, .46, pi), ('badut', 6.9, .2, -.4, .38, pi), ('ikan_kecil', 8.6, 3.4, 1.7, .5, pi), ('ikan_kecil', 7.2, 4, 2.4, .42, pi)): hewan(n, (x, y, z), s, q)
    g_ = kaca_jernih('gelembung', '#bfe8f5', .9); [bola(r, (x, y, z), g_, seg=24) for x, y, z, r in ((1.2, -.4, 1.5, .1), (1.05, -.3, 2.0, .13), (1.3, -.2, 2.5, .16), (1.0, -.4, 3.1, .2), (1.25, -.1, 3.8, .25))]
    s = nyala_bahan('berkas laut', '#d9f8ff', .9, .16, 2.0); [antara((x, y, 9.5), (x + 2.6, y + .5, -3.6), .35, s, .95, 24) for x, y in ((-8.5, 6), (-4.4, 8), (2.6, 7), (6.6, 9))]
    _air_dalam(); matahari((.3, .25, -.92), 3.0, '#e4fbff', 3); lampu((-4, -10, 6), 560, 5, '#eafcff', (0, 0, 0)); kamera((0, -13.6, .35), (0, 0, .35), 38); return dict(terang=.08)

def f11f_laut_potong():
    """Laut dari samping untuk alat menyelam, 360 x 330: muka laut di y = 40, 1 m = 6 satuan, dasar berkarang di y = 300. Perahunya di kanan atas."""
    z = lambda y: (165 - y) / 10; a = random.Random(3); kubus((60, .2, 40), (0, 12, z(40) - 20), _gradasi('air alat', [(0, '#0b3a5c'), (.3, '#125a86'), (.6, '#1f86b8'), (.85, '#35a6d8'), (1, '#4fc0ee')], z(330), z(40), .9), 0)
    kubus((60, .2, 8), (0, 13, z(40) + 3.9), _gradasi('langit alat', [(0, '#b4e2ff'), (1, '#3f9fee')], z(40), z(0), 1.5), 0); lembar(lambda u, v: (-20 + 40 * u, -2 + 14 * v, z(40) + .12 * sin(u * 70 + v * 5)), 200, 10, mat('muka laut alat', '#cdf2fb', .12, lapis=1, alfa=.55))
    b = mat('batu dasar', '#4f5c5c', .95, benjol=.8, frek=1.2, jarak=.2, ragam=.5); [bola(r, (x, 1.5, z(332)), b, (1.7, 1, .9), 32, goyang=.25) for x, r in ((-16, 2.6), (-10.5, 1.9), (-5, 1.5), (1, 1.4), (7, 1.7), (12.5, 2.4), (17, 2.9))]
    for i, (x, y, s, w) in enumerate(((-15.6, 306, 1.0, '#c2489a'), (-11, 314, .8, '#e0a52e'), (12.2, 308, .95, '#7a55c2'), (16.4, 303, 1.05, '#e2703a'), (6.6, 317, .7, '#3f9f7a'))): _karang(x, 0, z(y), s, w, i + 3)
    [hewan('ikan_kecil', (x, .5, z(y)), s, q) for x, y, s, q in ((-14.5, 128, .62, 0), (-12.6, 142, .5, 0), (13.6, 214, .6, pi), (-13, 236, .55, 0), (11.8, 230, .46, pi))]
    with Kumpul() as g:
        n = 28; f = lambda u: (1 - abs(2 * u - 1) ** 2.8) ** .6 if 0 < u < 1 else 0
        lembar(lambda u, v: ((u - .5) * 9, sin((v - .5) * pi) * (1.1 * f(u) + .02), -.95 * cos((v - .5) * pi) * (.35 + .65 * f(u)) + .55 * abs(2 * u - 1) ** 3), n, 10, mat('lambung perahu', '#2f7fa8', .4, lapis=.4), tebal=.1); k = kayu('kayu perahu', '#c98d55', '#8f5f36', 1, 'X'); [antara((-4.4 + .1, t * 1.05, .1), (4.3, t * 1.05, .1), .09, mat('tepi perahu', '#f6ead2', .5)) for t in (-1, 1)]; antara((-1, 0, -.2), (-1, 0, 4.4), .1, k); jala('layar perahu', [(-.8, 0, 4.2), (-.8, 0, .9), (3.1, 0, 1.0)], [(0, 1, 2)], mat('layar', '#f7efe0', .8, sss=.2), halus=False)
    induk(g.isi, (12.3, .6, z(40) + .25), (0, 0, 0), .78); langit([(-1, '#2f7fa8'), (0, '#cfeaf7'), (1, '#ffffff')], .9); matahari((.35, .5, -.85), 2.6, '#eafaff', 4); kamera_datar(36, 0); return dict(terang=.05)
def f11f_perenang_kecil():
    """Penyelam kecil untuk alat, 90 x 40, menghadap ke kanan."""
    _perenang((-.45, 0, .05), (rad(6), rad(4), rad(-30)), 1.28); _cahaya_gambar(2.4); kamera_datar(9, 4); return dict(tembus=True, terang=.15)

# ---------- pelajaran 4: sedotan ----------
def _ruas_garis(P, r, a, b, u=.35):
    """Sedotan bergaris mengikuti patahan titik P."""
    n = 0
    for p, q in zip(P, P[1:]):
        p, q = Vector(p), Vector(q); k = max(1, round((q - p).length / u)); bola(r, tuple(q), (a, b)[(n + k - 1) % 2], seg=20)
        for i in range(k): antara(tuple(p.lerp(q, i / k)), tuple(p.lerp(q, (i + 1) / k)), r, (a, b)[n % 2], seg=20, tumpul=0); n += 1
def _balkon(x, y, z, l=4.8, d=1.9):
    """Balkon berpagar besi menonjol ke arah -y dari dinding di y; lantainya di z."""
    kubus((l, d, .22), (x, y - d / 2, z - .11), mat('lantai balkon', '#d9cfbf', .85), .03); p = mat('pagar balkon', '#33506b', .4, logam=.3); a, b = x - l / 2 + .08, x + l / 2 - .08; c = y - d + .08
    for u, v in (((a, y), (a, c)), ((a, c), (b, c)), ((b, c), (b, y))):
        L = math.dist(u, v); n = max(2, round(L / .3)); T = lambda t, h: (u[0] + (v[0] - u[0]) * t, u[1] + (v[1] - u[1]) * t, z + h)
        antara(T(0, 1.35), T(1, 1.35), .065, p, seg=16); antara(T(0, .14), T(1, .14), .035, p, seg=12); [antara(T(i / n, 0), T(i / n, 1.35), .028, p, seg=10) for i in range(n + 1)]
def _bukaan(x, y, z, l, t, pintu=False):
    """Jendela atau pintu kaca di dinding yang menghadap -y."""
    kubus((l + .24, .16, t + .24), (x, y - .02, z + t / 2), mat('kusen gedung', '#ffffff', .6), .03); kubus((l, .16, t), (x, y - .06, z + t / 2), mat('kaca gedung', '#6fa3bd', .1, lapis=1), .01); kubus((.07, .18, t), (x, y - .07, z + t / 2), mat('kusen gedung', '#ffffff', .6), .01)
def _pot(x, y, z, s=1, bunga='#e2703a', benih=1):
    a = random.Random(benih); bubut([(0, 0), (.26, 0), (.34, .5), (.38, .52), (.36, .58), (.3, .5), (0, .46)], mat('pot tanah', '#c0633a', .85), (x, y, z), seg=32).scale = (s,) * 3
    for i in range(22): q, r = a.uniform(0, 2 * pi), a.uniform(.02, .34); bola(a.uniform(.1, .17) * s, (x + r * cos(q) * s, y + r * sin(q) * s, z + (.62 + a.uniform(0, .45)) * s), mat('daun pot', '#5d9a4c', .8) if i % 4 else mat('bunga ' + bunga, bunga, .6), seg=14)
def f11f_sedotan_balkon():
    """Anak di balkon lantai empat menyedot teh lewat sedotan 12 m dari gelas di meja halaman. 1 m = 1,5 satuan."""
    d = mat('dinding gedung', '#f2dcb8', .9, benjol=.1, frek=14); kubus((44, .6, 24), (0, .3, 12), d, 0); g = mat('garis gedung', '#dd7f57', .8); [kubus((44, .1, .42), (0, -.03, 5.4 * i - .22), g, .02) for i in range(1, 5)]
    for i in range(4):
        for x in (-16, -8, 0, 8, 16):
            z = 5.4 * i
            if i: _balkon(x, 0, z)
            _bukaan(x - .7, 0, z + .05, 1.7, 3.1); _bukaan(x + 1.55, 0, z + 1.35, 1.2, 1.6)
    for i, (x, l) in enumerate(((-9.6, 1), (-6.7, 3), (6.2, 2), (9.7, 3), (1.9, 2), (-1.9, 1), (9.8, 1), (-9.8, 2))): _pot(x, -1.35, 5.4 * l, 1.05, ('#e2703a', '#d2477f', '#f0b429')[i % 3], i + 1)
    # jemuran di balkon tetangga
    for i, w in enumerate(('#3f8fc4', '#f0b429', '#ffffff', '#d9493a')): kubus((.62, .05, .8), (6.75 + .78 * i, -1.86, 10.8 + 1.0), mat('kain ' + w, w, .9), .02)
    M = (0, -1.66, 18.08); P = dict(leher=(.5, 1.92), siku=((.75, 1.15), (.75, 1.15)), tangan=((1.55, 1.15), (1.55, 1.15)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)), tunduk=.14); _anak(0, -1.12, 16.2, .4, -pi / 2, P, baju='#d9493a', celana='#33507a')
    _ruas_garis([M, (0, -2.28, 18.2), (0, -2.42, 18.0), (0, -2.42, 1.5)], .085, mat('sedotan merah', '#e0453a', .4, lapis=.4), mat('sedotan putih', '#ffffff', .4, lapis=.4))
    # halaman: rumput, lantai batu, meja, gelas teh, dan temannya
    _padang('#86b85f', '#6b9f49'); kubus((9, 7.5, .1), (0, -4.2, .02), mat('teras', '#d8c7ab', .9, ragam=.25, frek=2), .03); [kubus((9, .05, .02), (0, -7.9 + 1.25 * i, .08), mat('nat', '#b9a88c', .95), 0) for i in range(7)]; [kubus((.05, 7.5, .02), (-4.5 + 1.5 * i, -4.2, .08), mat('nat', '#b9a88c', .95), 0) for i in range(7)]
    silinder(1.25, .12, (0, -2.42, 1.0), kayu('meja bundar', '#d09a5c', '#a06a35', 1), .03); silinder(.12, 1.0, (0, -2.42, .05), mat('kaki meja', '#4a4f5b', .4)); silinder(.6, .08, (0, -2.42, .06), mat('kaki meja', '#4a4f5b', .4))
    wadah(.42, 1.0, .045, kaca_jernih(), (0, -2.42, 1.12)); silinder(.37, .74, (0, -2.42, 1.17), mat('teh', '#c4702a', .08, lapis=1, alfa=.86), .02); [kubus((.2, .2, .2), (x, -2.42 + y, 1.86), mat('es batu', '#eef8ff', .1, lapis=1, alfa=.7), .03, (.3, .4, q)) for x, y, q in ((-.16, .1, .3), (.14, .12, 1.1), (.02, -.18, .7))]
    Q = dict(leher=(-.05, 2.0), siku=((.55, 2.0), (.45, 2.1)), tangan=((.75, 2.95), (.55, 3.05)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((.1, -2.1), (-.1, -2.1)), tunduk=-.18); _anak(2.9, -2.6, .07, .56, pi * .95, Q, baju='#2f8fa0', celana='#3b4a63', kuncir=True, rambut='#33211a')
    for i, (x, y) in enumerate(((-6.4, -3.2), (-7.4, -6.0), (6.6, -3.0), (7.6, -5.8), (-9.4, -4.2), (9.8, -4.4))): _semak(x, y, 1.0 + .15 * (i % 3))
    pohon(-11.5, -7.5, 0, 2.0); pohon(11.8, -8.5, 0, 2.2)
    _siang((.55, .75, -.8), 3.4); kamera((2.0, -10.2, 22.8), (.6, -2.0, 14.0), 20); return dict(terang=.1)
def f11f_gedung():
    """Gedung empat lantai dari samping untuk alat sedotan, 360 x 300: 1 m = 21 satuan, tanah di y = 285, mulut anak di (150, 33) setinggi 12 m."""
    z = lambda y: (150 - y) / 10; T = z(285); kubus((120, 60, 6), (0, 24, T - 3), mat('halaman alat', '#8dbb66', .95, ragam=.3, gelap='#6fa04f', frek=.6), 0); d = mat('dinding gedung', '#f2dcb8', .9, benjol=.1, frek=9)
    kubus((14.6, 9, 31), (-13.2, 5, T + 15.5), d, .05); g = mat('garis gedung', '#dd7f57', .8)
    for i in range(1, 4): kubus((14.8, 9.2, .5), (-13.2, 5, T + 7.56 * i - .25), g, .04)
    for i in range(4):
        z0 = T + 7.56 * i
        for x in (-16.4, -10.8): kubus((3.0, .3, 3.4), (x, .4, z0 + 4.1), mat('kusen gedung', '#ffffff', .6), .05); kubus((2.6, .3, 3.0), (x, .3, z0 + 4.1), mat('kaca gedung', '#6fa3bd', .1, lapis=1), .02); kubus((.12, .34, 3.0), (x, .28, z0 + 4.1), mat('kusen gedung', '#ffffff', .6), .01)
        if i:
            kubus((3.6, 4, .4), (-4.2, 3, z0 - .2), mat('lantai balkon', '#d9cfbf', .85), .05); p = mat('pagar balkon', '#33506b', .4, logam=.3); antara((-5.9, 1.05, z0 + 1.75), (-2.5, 1.05, z0 + 1.75), .13, p); antara((-5.9, 1.05, z0 + .3), (-2.5, 1.05, z0 + .3), .08, p); [antara((-5.8 + .54 * k, 1.05, z0), (-5.8 + .54 * k, 1.05, z0 + 1.75), .07, p, seg=12) for k in range(7)]
            if i < 3: _pot(-3.5, 2.2, z0, 1.9, ('#e2703a', '#d2477f')[i % 2], i)
    P = dict(leher=(.35, 1.95), siku=((.55, 1.2), (.55, 1.2)), tangan=((1.25, 1.05), (1.25, 1.05)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)), tunduk=.12); _anak(-4.15, 2.4, T + 22.68, .55, 0, P, baju='#d9493a', celana='#33507a')
    pohon(12.8, 9, T, 3.0); pohon(16.6, 6, T, 2.3); pohon(7.6, 12, T, 2.6)
    for x, r in ((4.6, 1.3), (10.2, 1.5), (15.0, 1.4)): bola(r, (x, 5, T + r * .5), mat('perdu', '#5f9f52', .85, benjol=.8, frek=5, jarak=.1, ragam=.6), (1.2, 1, .8), 32, goyang=.12)
    [_awan(x, 26, zz, s, '#ffffff', i) for i, (x, zz, s) in enumerate(((7, 10.5, 1.5), (15, 6.0, 1.2), (1.5, 3.5, .9)))]
    langit([(-1, '#a9c0a0'), (0, '#d9efff'), (1, '#7fc0f5')], .9); kubus((90, .2, 60), (0, 40, 10), _gradasi('langit gedung', [(0, '#aedfff'), (1, '#3f9fee')], T, z(0), 1.5), 0); matahari((.4, .75, -.7), 2.8, '#fff3e0', 5); kamera_datar(36, 0); return dict(terang=.05)

# ---------- pelajaran 5: pipa U ----------
def _tiang_bata(x, y, z, t, l=1.0):
    """Tiang bata yang belum diplester, 3 bata per lapis, tingginya t."""
    m = mat('bata merah', '#b8593a', .9, ragam=.5, frek2=3, benjol=.3, frek=14); a = random.Random(int(x * 10)); n = round(t / .24); kubus((l * .92, l * .92, t - .04), (x, y, z + t / 2), mat('adukan', '#b9b1a4', .95), 0)
    for i in range(n):
        for k in range(3): u = (l * .31, l, .19); p = (x + (k - 1) * l * .333, y, z + .12 + .24 * i); kubus(u if i % 2 else (l, l * .31, .19), p if i % 2 else (x, y + (k - 1) * l * .333, p[2]), m, .02, (0, 0, a.uniform(-.015, .015)))
def f11f_selang_tukang():
    """Dua tukang memindahkan garis tinggi dari satu tiang ke tiang lain dengan selang bening berisi air; tanahnya tidak rata."""
    m = mat('tanah proyek', '#b99467', .95, ragam=.5, frek=1.1, benjol=.6, jarak=.08, gelap='#94714a'); T = lambda x: .75 * max(0, min(1, (x + 1.5) / 5)) ** 1.4
    lembar(lambda u, v: (-40 + 80 * u, -9 + 50 * v, T(-40 + 80 * u) + .06 * noise.noise(Vector((u * 60, v * 40, 1)))), 240, 90, m); H = 3.15
    for x in (-5.6, 5.6): _tiang_bata(x, 0, T(x) - .1, 4.6 - T(x) + (.3 if x > 0 else 0))
    # selang bening: turun dari tiang kiri, melintas di tanah, naik di tiang kanan; airnya sampai H di kedua ujung
    P = [(-4.78, -.7, H + .95), (-4.8, -.72, H), (-4.82, -.74, 1.6), (-4.7, -.9, .55), (-3.9, -1.5, .16), (-1.8, -1.9, .15 + T(-1.8)), (.4, -1.5, .15 + T(.4)), (2.6, -1.8, .15 + T(2.6)), (4.0, -1.4, .2 + T(4.0)), (4.72, -.9, .6 + T(4.7)), (4.82, -.74, 2.0), (4.8, -.72, H), (4.78, -.7, H + .95)]
    pipa(P, .13, kaca_jernih('selang bening', '#a9c6d4', .9, .06, 2.0)); [antara((x, -.71, H - .02), (x * .996, -.7, H + .95), .125, cairan('selang kosong', '#f2fbff', .55)) for x in (-4.8, 4.8)]; pipa([(-4.8, -.72, H)] + P[2:-2] + [(4.8, -.72, H)], .1, mat('air selang', '#1f7fd6', .1, lapis=1, pijar=.25))
    r = mat('garis merah', '#e0342a', .5, pijar=.3); [kubus((1.04, 1.04, .05), (x, 0, H), r, 0) for x in (-5.6, 5.6)]
    # tukang kiri dan kanan menghadap tiangnya, satu tangan memegang ujung selang, satu memegang pensil
    A = dict(leher=(.1, 2.0), siku=((.95, 1.55), (.85, 1.35)), tangan=((1.75, 2.05), (1.7, 1.35)), lutut=((.15, -1.05), (-.1, -1.05)), kaki=((.25, -2.1), (-.3, -2.1)), tunduk=.08)
    _pekerja(-3.45, -.75, 0, .68, pi, A, '#f0b429', baju='#e2703a', celana='#33507a'); _pekerja(3.45, -.75, T(3.45), .62, 0, A, '#f0b429', baju='#2f8fa0', celana='#4a4338')
    # tumpukan bata, pasir, ember, dan dinding setengah jadi
    b = mat('bata merah', '#b8593a', .9, ragam=.5, frek2=3); a = random.Random(2); [kubus((.62, .3, .22), (-9.4 + .66 * (i % 4), 1.2 + .33 * (i // 4 % 3), .11 + .235 * (i // 12)), b, .02, (0, 0, a.uniform(-.06, .06))) for i in range(44)]
    lembar(lambda u, v: (9.3 + 2.9 * u * cos(2 * pi * v), 2.2 + 2.2 * u * sin(2 * pi * v), .75 + 1.35 * (1 - u) ** 1.2 + .05 * noise.noise(Vector((u * 9, v * 20, 0)))), 30, 60, mat('pasir', '#e3c790', .95, benjol=.5, frek=30, jarak=.03)); e = mat('ember cor', '#2b2e37', .5); wadah(.5, .7, .05, e, (7.0, -.6, .75)); silinder(.42, .1, (7.0, -.6, 1.2), mat('semen basah', '#8f8f8c', .6), .01)
    for i in range(9):
        for j in range(18): kubus((.64, .3, .22), (-6 + .68 * j + .34 * (i % 2), 6.4, .12 + .24 * i + .3), b, .02)
    _semak(-12, 9, 1.6); _semak(12.5, 9, 1.5); _belakang(15, 4); _siang((.45, .7, -.8), 3.2); kamera((0, -12.6, 3.5), (0, 0, 2.25), 33); return dict(terang=.05)

def _svg(x, y, H=300, L=360): return (x - L / 2) / 10, (H / 2 - y) / 10   # letak di SVG menjadi x dan z di Blender
def _tabung_u(xa, xb, atas_a, atas_b, y0, r=1.7):
    """Pipa kaca berbentuk U: kaki di xa dan xb, tengah lengkungnya di y0 (satuan SVG)."""
    R = (xb - xa) / 20; c, z = _svg((xa + xb) / 2, y0); P = [(c - R, 0, _svg(0, atas_a)[1]), (c - R, 0, z)] + [(c - R * cos(q), 0, z - R * sin(q)) for q in [pi * i / 24 for i in range(1, 24)]] + [(c + R, 0, z), (c + R, 0, _svg(0, atas_b)[1])]
    return pipa(P, r, kaca_jernih('kaca pipa u', '#8fb4c6', .85, .04, 1.7), jenis='POLY', sisi=16, isi=False)
def f11f_pipa_u():
    """Pipa U kosong di penyangga kayu, 360 x 300 tembus: kaki di x = 125 dan 235, tengah lengkung y = 205, jari-jari kaca 17. Cairannya digambar kode di bawahnya."""
    _tabung_u(125, 235, 24, 24, 205); k = kayu('kayu penyangga', '#c98d55', '#8f5f36', .5, 'X'); kubus((21, 4, 1.3), (0, .5, _svg(0, 287)[1]), k, .15); t = kayu('kayu tegak', '#c98d55', '#8f5f36', .5, 'Z'); kubus((1.5, .8, 26), (0, 2.6, _svg(0, 157)[1]), t, .12)
    for y in (70, 160): kubus((12.4, .7, 1.0), (0, 2.2, _svg(0, y)[1]), k, .1); [kubus((.9, 3.0, 1.0), (x + s * 2.15, .9, _svg(0, y)[1]), k, .1) for x in (-5.5, 5.5) for s in (-1, 1)]
    _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True, terang=.05)
def f11f_manometer():
    """Manometer raksa kosong tersambung ke tabung gas, 360 x 300 tembus: kaki di x = 175 dan 275, tengah lengkung y = 218; kaki kanan terbuka."""
    _tabung_u(175, 275, 42, 30, 218); x, z = _svg(62, 0)[0], _svg(0, 285)[1]; m = mat('tabung gas', '#2f8f6f', .3, lapis=.7); k = kayu('kayu penyangga', '#c98d55', '#8f5f36', .5, 'X'); kubus((21, 4, 1.3), (4.5, .5, _svg(0, 291)[1]), k, .15); t = kayu('kayu tegak', '#c98d55', '#8f5f36', .5, 'Z'); kubus((1.5, .8, 26), (4.5, 2.6, _svg(0, 160)[1]), t, .12)
    for y in (80, 182): kubus((11.4, .7, 1.0), (4.5, 2.2, _svg(0, y)[1]), k, .1); [kubus((.9, 3.0, 1.0), (4.5 + xx + s * 2.15, .9, _svg(0, y)[1]), k, .1) for xx in (-5, 5) for s in (-1, 1)]
    bubut([(0, 0), (3.6, 0), (4.0, .4), (4.0, 13), (3.4, 14.6), (1.6, 15.6), (1.1, 15.8), (1.1, 16.6), (0, 16.6)], m, (x, 0, z), seg=64); silinder(4.06, 1.5, (x, 0, z + 5.6), mat('pita tabung', '#f4efe2', .5), .05); h = mat('krom', '#c9ced8', .2, logam=1); silinder(1.0, 1.4, (x, 0, z + 16.4), h, .1); silinder(1.9, .5, (x, 0, z + 18.6), mat('keran gas', '#d6322b', .4, lapis=.5), .1); silinder(.35, 1.2, (x, 0, z + 17.6), h)
    # selang dari tabung gas ke ujung kaki kiri
    xa, za = _svg(175, 42); pipa([(x + .9, 0, z + 17.1), (x + 2.6, 0, z + 17.1), (x + 4.4, 0, z + 18.2), (x + 5.4, 0, za + 2.2), (xa - 2.2, 0, za + 3.0), (xa - .2, 0, za + 2.8), (xa, 0, za + 1.2), (xa, 0, za - .4)], .62, mat('selang gas', '#d9893a', .5, lapis=.3)); silinder(1.75, 1.3, (xa, 0, za - .7), mat('sumbat karet', '#4a4038', .8), .15)
    _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 6: hukum Pascal ----------
def cincin_datar_(x, y, z, r, m): return pipa([(x + r * cos(2 * pi * i / 20), y, z + r * sin(2 * pi * i / 20)) for i in range(20)], .03, m, siklik=True)
def _dongkrak(x, y, t):
    """Dongkrak buaya di depan mobil: badannya menjulur ke +x, gagangnya terangkat ke arah montir. Mengembalikan ujung gagang."""
    m = mat('dongkrak merah', '#d6322b', .3, lapis=.7); h = mat('baja hitam', '#2b2e37', .45, logam=.4); k = mat('krom', '#c9ced8', .2, logam=1)
    [kubus((1.75, .07, .2), (x + .72, y + s * .24, .24), m, .04) for s in (-1, 1)]; [silinder(.12, .12, (x + a, y + b + .06, .12), h, .02, (pi / 2, 0, 0)) for a in (-.08, 1.5) for b in (-.33, .33)]; kubus((.62, .42, .32), (x + 1.25, y, .34), m, .06)
    antara((x + 1.0, y, .34), (x, y, t - .1), .085, m); antara((x + 1.15, y, .26), (x + .4, y, .26 + (t - .44) * .5), .07, k); silinder(.17, .09, (x, y, t - .1), h, .02); e = (x + 2.75, y, 1.02); antara((x + 1.42, y, .42), e, .038, k); antara(tuple(Vector((x + 1.42, y, .42)).lerp(Vector(e), .75)), e, .055, h); return e
def f11f_dongkrak():
    """Montir mengangkat bagian depan mobil dengan satu tangan memakai dongkrak hidrolik di bengkel."""
    from adegan_gerak import mobil, ban
    kubus((60, 40, .2), (0, 8, -.1), mat('lantai bengkel', '#aab0b8', .35, lapis=.35, ragam=.2, frek=1.4, gelap='#8f969f'), 0); [kubus((60, .035, .01), (0, -6 + 2 * i, .004), mat('nat lantai', '#858c95', .8), 0) for i in range(8)]; [kubus((.035, 14, .01), (-15 + 2 * i, 1, .004), mat('nat lantai', '#858c95', .8), 0) for i in range(16)]
    kubus((60, .3, 9), (0, 4.2, 4.5), mat('dinding bengkel', '#dfe5ea', .9), 0); kubus((60, .1, 1.1), (0, 4.02, .55), mat('lis dinding', '#2f6f9f', .6), 0); kubus((60, .1, .1), (0, 4.0, 1.14), mat('lis kuning', '#f0b429', .5), 0)
    with Kumpul() as g: mobil(0, 0, '#2f7fd0', 1.24)
    # berputar pada roda belakang (x = -1,41) sampai bantalan dongkrak menyentuh kolong depan
    a = -.125; X = 1.2; R = Vector((-1.41, 0, 0)); T = Vector((cos(a) * R.x, 0, -sin(a) * R.x)); induk(g.isi, (X + R.x - T.x, 0, -T.z), (0, a, 0), 1); jx = X + 1.78
    e = _dongkrak(jx, -.55, .8)
    S = dict(leher=(.62, 1.75), siku=((1.05, .85), (.95, .95)), tangan=((1.75, .62), (1.7, .72)), lutut=((.5, -.95), (-.35, -1.05)), kaki=((.35, -2.05), (-.75, -2.02)), tunduk=.2)
    s = .43; _tokoh(S, (e[0] + 1.75 * s + .02, e[1], e[2] - .68 * s), (0, 0, pi), s, baju='#e2703a', celana='#33507a', rambut='#231a16')
    # rak alat, tumpukan ban, kaleng oli
    m = mat('lemari alat', '#d6322b', .35, lapis=.6); kubus((2.3, 1.0, 1.9), (-5.2, 3.3, 1.05), m, .06); [kubus((2.1, .06, .36), (-5.2, 2.78, .42 + .46 * i), mat('laci', '#b92620', .4, lapis=.5), .03) for i in range(4)]; [antara((-5.8, 2.7, .52 + .46 * i), (-4.6, 2.7, .52 + .46 * i), .03, mat('krom', '#c9ced8', .2, logam=1)) for i in range(4)]
    b = mat('ban', '#23252c', .75); [bubut([(.34 + .0, -.13), (.62, -.15), (.68, -.08), (.68, .08), (.62, .15), (.34, .13), (.34, -.13)], b, (7.2 + .04 * (i % 2), 3.0, .16 + .31 * i)) for i in range(5)]
    [ (silinder(.22, .55, (-7.4 + .55 * i, 3.4, 0), mat('kaleng oli ' + w, w, .3, lapis=.5), .03)) for i, w in enumerate(('#f0b429', '#2f7fd0', '#37a06b'))]
    papan = kayu('papan alat', '#d9b27c', '#b98a52', .7); kubus((4.4, .08, 1.9), (-.6, 4.0, 3.6), papan, .02); k = mat('krom', '#c9ced8', .2, logam=1)
    for i in range(7): x = -2.4 + .6 * i; kubus((.09, .05, .9 - .06 * i), (x, 3.92, 3.6), k, .02); bola(.13, (x, 3.92, 4.02 - .03 * i), k, (1, .4, 1)); cincin_datar_(x, 3.9, 3.12 + .03 * i, .11, k)
    kubus((3.2, .08, 1.7), (4.4, 4.02, 3.7), mat('kaca bengkel', '#a9d4ea', .1, lapis=1, pijar=.35), .01); [kubus((3.4, .12, .1), (4.4, 3.98, z), mat('kusen gedung', '#ffffff', .6), .01) for z in (2.85, 4.55)]; [kubus((.1, .12, 1.7), (x, 3.98, 3.7), mat('kusen gedung', '#ffffff', .6), .01) for x in (2.8, 4.4, 6.0)]
    langit([(-1, '#8f98a4'), (0, '#eef2f6'), (1, '#ffffff')], .6); lampu((-3, -6, 7), 620, 4, '#fff3e0', (1, 0, .6)); lampu((6, -4, 6), 260, 4, '#e6f0ff', (1, 0, .6)); kamera((2.35, -11.6, 2.6), (2.2, 0, 1.5), 38); return dict(terang=.05)
def f11f_mobil_samping():
    """Mobil biru dari samping, 140 x 66 tembus; rodanya menyentuh y = 65."""
    from adegan_gerak import mobil
    mobil(0, -3.2, '#2f7fd0', 3.45); _cahaya_gambar(2.4); kamera_datar(14, 0); return dict(tembus=True, terang=.1)
def f11f_motor_samping():
    """Motor bebek merah dari samping menghadap kanan, 96 x 54 tembus; rodanya menyentuh y = 53."""
    from adegan_sistem_linear import _motor
    _motor((0, 0, -2.6), '#d6432e', -pi / 2, 3.5); k = mat('krom', '#c9ced8', .2, logam=1); h = mat('mesin motor', '#4a505c', .4, logam=.6)
    antara((3.08, -.42, -1.13), (2.0, -.42, 1.5), .17, k); antara((2.0, -.42, 1.5), (1.5, -.5, 2.05), .16, mat('jok', '#26292f', .6)); silinder(.5, .2, (3.08, -.3, -1.13), k, .04, (pi / 2, 0, 0)); kubus((1.7, .7, 1.1), (.1, -.1, -1.0), h, .2); [kubus((1.5, .74, .1), (.1, -.12, -1.35 + .22 * i), k, .02) for i in range(4)]
    antara((.4, -.5, -1.65), (-1.6, -.52, -1.6), .15, k); antara((-1.6, -.52, -1.6), (-4.1, -.52, -1.0), .26, k); antara((-3.08, -.42, -1.13), (-.6, -.42, -1.1), .13, h)
    _cahaya_gambar(2.4); kamera_datar(9.6, 0); return dict(tembus=True, terang=.1)

# ---------- pelajaran 7: gaya apung ----------
def _tanah_belah(L, x0, x1, dasar, nama='tanah belah'):
    """Tanah berlapis yang dibelah di y = 0 dari -L sampai L, berlubang di antara x0 dan x1 sampai kedalaman `dasar`; rumput di atasnya."""
    t = lapisan(nama, [(0, '#6d6a72'), (.2, '#8b7d74'), (.42, '#c0935d'), (.66, '#b06f3d'), (.9, '#6b4429'), (1, '#4b3021')], dasar - 2.2, 0, .3, .55)
    def muka(a, b, c, d): n = 60; jala('muka tanah', [(a + (b - a) * i / n, 0, z) for z in (c, d) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], t)
    muka(-L, x0, dasar - 3, 0); muka(x1, L, dasar - 3, 0); muka(x0, x1, dasar - 3, dasar); r = mat('rumput belah', '#7fae4d', .95, benjol=.9, frek=9, jarak=.1, ragam=.6, frek2=.7); e = mat('tepi rumput', '#6d9c42', .95, benjol=1, frek=7, jarak=.1); b = mat('kerikil', '#9b9187', .9, ragam=.8); a = random.Random(7)
    for p, q in ((-L, x0), (x1, L)): kubus((q - p, 14, .4), ((p + q) / 2, 7.001, -.2001), r, .01); kubus((q - p, .14, .3), ((p + q) / 2, 0, -.1), e, .06)
    kubus((x1 - x0 + .1, 14 - (x1 - x0), .4), ((x0 + x1) / 2, 7 + (x1 - x0) / 2, -.2002), r, .01)
    for _ in range(150):
        x, z = a.uniform(-L + .3, L - .3), a.uniform(dasar - 2, -.7)
        if not x0 - .5 < x < x1 + .5: bola(a.uniform(.05, .2), (x, .02, z), b, (1.3, .5, .8), 16, goyang=.3)
def _ember(pos, s=.3, w='#5f8fc9', isi=True):
    """Ember seng bergagang; pos = tengah dasarnya. Tingginya 3,5 s, pucuk gagangnya 5,8 s di atas dasar."""
    m, g, b = mat('seng ember' + w, w, .3, logam=.35, lapis=.5), mat('gelang ember', '#d7dce6', .3, logam=.9), mat('baja hitam', '#2b2e37', .45, logam=.4)
    with Kumpul() as k:
        bubut([(0, 0), (1.45, 0), (1.55, .1), (2.05, 3.3), (2.18, 3.36), (2.18, 3.5), (1.98, 3.5), (1.5, .3), (0, .3)], m); [pipa([((1.55 + .5 * h / 3.3 + .02) * cos(2 * pi * i / 40), (1.55 + .5 * h / 3.3 + .02) * sin(2 * pi * i / 40), h) for i in range(40)], .07, g, siklik=True) for h in (.5, 2.7)]
        pipa([(2.05 * cos(pi * i / 24), 0, 3.35 + 2.35 * sin(pi * i / 24)) for i in range(25)], .1, b); [bola(.17, (t * 2.1, 0, 3.35), b) for t in (-1, 1)]
        if isi: silinder(1.93, .1, (0, 0, 2.9), mat('air ember', '#6fb7ea', .06, lapis=1), .02)
    return induk(k.isi, pos, (0, 0, .5), s)
def f11f_sumur_timba():
    """Sumur timba dibelah: ember penuh masih di dalam air, seorang anak menarik talinya lewat katrol."""
    J, MA, DS, Y = 1.5, -1.9, -4.35, .75; _tanah_belah(16, -J - .32, J + .32, DS); a = random.Random(2)
    # dinding bata melingkar, hanya separuh belakangnya
    bata = [mat(f'bata sumur {w}', w, .9, benjol=.5, frek=6, ragam=.3) for w in ('#b06a4a', '#a55f41', '#bd7857', '#9c5a40')]; bubut([(J + .02, DS), (J + .32, DS), (J + .32, .62), (J + .02, .62), (J + .02, DS)], mat('semen sumur', '#cfc0ac', .95), a0=0, a1=pi, seg=48)
    for i in range(16):
        z = DS + .3 * i
        for j in range(8): t = pi * (j + (.75 if i % 2 else .25)) / 8; kubus((.52, .16, .25), ((J + .02) * cos(t), (J + .02) * sin(t), z + .15), a.choice(bata), .03, (0, 0, t + pi / 2))
    [kubus((.36, .34, .28), (s * (J + .17), .0, DS + .3 * i + .15), bata[i % 4], .04) for i in range(16) for s in (-1, 1)]; bubut([(J - .06, .62), (J + .42, .62), (J + .42, .78), (J - .06, .78), (J - .06, .62)], mat('bibir sumur', '#d8cdbd', .85, benjol=.3, frek=8), a0=0, a1=pi, seg=48)
    kubus((2 * J + .6, 1.9, .3), (0, .94, DS - .15), mat('lumpur sumur', '#8a7560', .85, ragam=.4), .02)
    # air bening; embernya tetap terlihat
    bubut([(0, DS), (J, DS), (J, MA), (0, MA)], cairan('air sumur', '#3fa6e6', .22), a0=0, a1=pi, seg=64); jala('muka air', [(-J, .01, DS), (J, .01, DS), (J, .01, MA), (-J, .01, MA)], [(0, 1, 2, 3)], cairan('air depan', '#49b4ee', .2)); jala('garis air', [(-J, -.01, MA - .05), (J, -.01, MA - .05), (J, -.01, MA + .02), (-J, -.01, MA + .02)], [(0, 1, 2, 3)], mat('garis air', '#d5f3ff', .2, pijar=.5))
    zb = DS + .12; _ember((0, Y, zb), .33, '#ef6a35'); [bola(r, (x, .3, z), mat('gelembung', '#e9fbff', .05, lapis=1, alfa=.7), seg=20) for x, z, r in ((-.55, MA - .5, .05), (-.4, MA - .25, .07), (.5, MA - .65, .05), (.62, MA - .35, .06))]
    # tiang, katrol, atap
    k = kayu('tiang sumur', '#a8743f', '#6d4524', .8, 'Z'); kx = kayu('palang sumur', '#a8743f', '#6d4524', .8, 'X'); [kubus((.2, .2, 3.1), (s * 2.05, Y, 1.55), k, .03) for s in (-1, 1)]; kubus((4.7, .22, .22), (0, Y, 3.0), kx, .03); [antara((s * 2.05, Y, 2.35), (s * 1.45, Y, 2.92), .06, k) for s in (-1, 1)]
    g = mat('genting sumur', '#c25d3c', .7, ragam=.5, frek2=3)
    for s in (-1, 1): [kubus((5.2, .42, .08), (0, Y + s * (1.25 - .3 * i), 3.12 + .2 * i), g, .03, (-s * .55, 0, 0)) for i in range(5)]
    b = mat('besi katrol', '#59606e', .4, logam=.7); silinder(.3, .14, (0, Y + .07, 2.55), b, .03, (pi / 2, 0, 0)); [antara((0, Y + s * .12, 2.55), (0, Y + s * .12, 2.95), .035, b) for s in (-1, 1)]; silinder(.06, .4, (0, Y + .2, 2.55), b, .01, (pi / 2, 0, 0))
    S = dict(leher=(-.32, 1.95), siku=((.62, 1.72), (.52, 1.42)), tangan=((1.42, 2.12), (1.28, 1.72)), lutut=((.5, -.92), (-.42, -1.0)), kaki=((.62, -2.08), (-.85, -2.02)), tunduk=-.05)
    s, x = .46, -4.35; _tokoh(S, (x, Y, 2.36 * s), (0, 0, 0), s, baju='#e2703a', celana='#33507a', rambut='#231a16'); h1, h2 = [(x + s * t[0], Y, 2.36 * s + s * t[1]) for t in S['tangan']]
    t = mat('tali timba', '#e8d3a4', .9); antara((.3, Y, 2.55), (.3, Y, zb + 5.75 * .33), .04, t); pipa([(.3 * cos(q), Y, 2.55 + .3 * sin(q)) for q in [pi * i / 14 for i in range(15)]], .04, t); antara((-.3, Y, 2.55), h1, .04, t); pipa([h1, h2, (h2[0] - .15, Y, 1.0), (h2[0] - .5, Y - .1, .1), (h2[0] + .3, Y - .3, .06), (h2[0] + .8, Y, .06), (h2[0] + .2, Y + .2, .06)], .04, t)
    rumah(7.6, 5.2, 0, 5.4, 3.6, 2.7); [pohon(px, py, 0, ps, w) for px, py, ps, w in ((-7.6, 4.2, 1.3, '#5f9a4a'), (-10.6, 5.6, 1.5, '#79a847'), (3.6, 7.2, 1.35, '#79a847'), (11.8, 5.6, 1.5, '#5f9a4a'), (-2.4, 8.8, 1.3, '#5f9a4a'))]; _semak(-6.2, 2.8, .5); _semak(4.4, 3.4, .55)
    [_gunung(gx, 90, r, tt, w, 0, i) for i, (gx, r, tt, w) in enumerate(((-26, 26, 9, '#8fb3a6'), (18, 30, 11, '#9dbfb4')))]; [_awan(cx, 70, cz, cs, '#ffffff', i) for i, (cx, cz, cs) in enumerate(((-23, 10.5, 2.2), (9, 11, 2.4)))]
    langit([(-1, '#a9c39a'), (0, '#eaf5ff'), (.25, '#a8d3f7'), (1, '#4f97e0')], .7, ([(-1, '#8cc9f5'), (0, '#b4e2ff'), (.12, '#7cc3f6'), (1, '#3f9fee')], 1.4)); matahari((.4, .85, -.75), 3.2, '#fff0d4', 2); lampu((0, -7, -1.4), 260, 4, '#eaf6ff', (0, 0, -2.6)); kamera((0, -26, .55), (0, 0, -.36), 61); return dict(terang=.05)
def _tali(P, r=.09): return pipa(P, r, mat('tali rami', '#d9b98a', .9))
def f11f_neraca_pegas():
    """Neraca pegas untuk alat, 44 x 112 tembus: gelang atas di y = 4, jalur jarum x = 22 dari y = 26 (0) sampai y = 86, kait bawah di y = 108."""
    z = lambda y: (56 - y) / 10; b, m, p = mat('besi', '#8f97a6', .28, logam=1), mat('rangka neraca', '#2f62d9', .35, lapis=.7), mat('muka neraca', '#f4f6fb', .4, lapis=.5)
    pipa([(.55 * cos(2 * pi * i / 24), 0, z(8) + .55 * sin(2 * pi * i / 24)) for i in range(24)], .13, b, siklik=True); antara((0, 0, z(14)), (0, 0, z(18)), .2, b); kubus((3.2, 1.0, 7.8), (0, .3, z(56)), m, .5, seg=6); kubus((2.6, .4, 7.0), (0, -.25, z(56)), p, .3, seg=5); kubus((.5, .2, 6.4), (0, -.42, z(56)), mat('alur neraca', '#c3cad9', .6), .1)
    antara((0, 0, z(94)), (0, 0, z(100)), .14, b); pipa([(0, 0, z(99)), (.5, 0, z(102)), (.42, 0, z(107)), (-.2, 0, z(108.5)), (-.5, 0, z(105))], .13, b); _cahaya_gambar(2.4); kamera_datar(11.2, 0); return dict(tembus=True, terang=.1)
def f11f_batu():
    """Batu kali diikat tali, 64 x 56 tembus; simpul talinya di (32, 3)."""
    m = mat('batu kali', '#8f8a80', .85, benjol=.7, frek=2.2, jarak=.12, ragam=.5, gelap='#6f6a62'); random.seed(4); bola(2.5, (0, 0, -.25), m, (1.12, .95, .88), 64, goyang=.12, frek=1.3)
    [_tali([(sx * sin(pi * i / 24), -3.0 * sin(pi * i / 24) ** .7, .02 + 2.28 * cos(pi * i / 24)) for i in range(25)], .11) for sx in (1.15, -1.15)]; bola(.24, (0, 0, 2.3), mat('tali rami', '#d9b98a', .9))
    _cahaya_gambar(2.4); kamera_datar(6.4, 0); return dict(tembus=True, terang=.1)
def f11f_besi():
    """Silinder besi berkait, 48 x 56 tembus; kaitnya di (24, 3), badannya 38 x 42."""
    m = mat('besi tuang', '#5c6370', .38, logam=.75, benjol=.12, frek=30); z = lambda y: (28 - y) / 10; bubut([(0, z(54)), (1.75, z(54)), (1.9, z(52.5)), (1.9, z(14)), (1.75, z(12)), (0, z(12))], m); k = mat('krom', '#c9ced8', .2, logam=1); pipa([(0, 0, z(13)), (0, 0, z(9)), (.32, 0, z(6.5)), (0, 0, z(4)), (-.32, 0, z(6.5)), (-.02, 0, z(9))], .1, k); [pipa([(1.92 * cos(2 * pi * i / 40), 1.92 * sin(2 * pi * i / 40), z(y)) for i in range(40)], .05, k, siklik=True) for y in (20, 47)]
    _cahaya_gambar(2.4); kamera_datar(5.6, 0); return dict(tembus=True, terang=.1)
def f11f_bejana_pancur():
    """Bejana berpancuran dan gelas penampung kosong di atas meja, 360 x 160 tembus: isi bejana x = 100-200 dari y = 25 sampai 135, gelas x = 240-292, mejanya di y = 136."""
    z = lambda y: (80 - y) / 10; g = kaca_jernih('kaca bejana', '#8fb4c6', .85, .04, 1.7); wadah(5.2, 12.6, .16, g, (-3, 0, z(136)), bibir=.12); wadah(2.75, 7.6, .13, g, (8.6, 0, z(136)), bibir=.1)
    k = mat('pancuran', '#b98a4a', .3, logam=.8); pipa([(2.0, 0, z(20.5)), (3.1, 0, z(21)), (4.6, 0, z(28)), (6.9, 0, z(38))], .5, k, jenis='POLY', sisi=8, isi=False); silinder(.75, .3, (2.0, 0, z(20.5)), k, .04, (0, pi / 2, 0))
    m = kayu('meja', '#c98d55', '#8f5f36', .5, 'X'); kubus((34, 8, 1.4), (0, 1, z(136) - .7), m, .15); _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 8: terapung, melayang, tenggelam ----------
def _kapal_pesiar():
    """Kapal pesiar menghadap kanan sepanjang 17 satuan, garis airnya di z = 0."""
    from adegan_gerak import profil
    lambung, merah, putih, kaca_ = mat('lambung pesiar', '#22468a', .35, lapis=.6), mat('bawah lambung', '#b23a30', .5), mat('dek pesiar', '#f7f8fa', .45, lapis=.3), mat('jendela pesiar', '#24405c', .12, lapis=1)
    profil([(-8.2, -1.15), (6.3, -1.15), (7.5, -.6), (7.35, .05), (-8.45, .05)], 2.9, merah, 0, .12); profil([(-8.45, .0), (7.35, .0), (7.9, .6), (9.0, 1.75), (-8.7, 1.75)], 3.1, lambung, 0, .06); profil([(-8.7, 1.75), (9.0, 1.75), (9.05, 1.9), (-8.75, 1.9)], 3.2, putih, 0, .02); profil([(-8.47, .22), (7.52, .22), (7.6, .32), (-8.49, .32)], 3.14, mat('garis putih', '#f3f4f7', .5), 0, .01)
    for i in range(34): cakram_(-7.7 + .43 * i, -1.57, 1.05, .085, kaca_)
    for k in range(6):
        a, b, z = -7.6 + .16 * k, 6.2 - .55 * k - (.7 if k > 3 else 0), 1.9 + .5 * k; kubus((b - a, 2.8, .5), ((a + b) / 2, 0, z + .25), putih, .04); kubus((b - a - .5, .06, .26), ((a + b) / 2, -1.4, z + .27), kaca_, .01); n = int((b - a - .5) / .42)
        [kubus((.05, .1, .3), (a + .25 + .42 * i, -1.42, z + .27), putih, .005) for i in range(n + 1)]
    o = mat('sekoci', '#f08a24', .4, lapis=.5); [kapsul((-5.9 + 1.25 * i, -1.62, 2.2), (-5.25 + 1.25 * i, -1.62, 2.2), .17, o) for i in range(9)]
    kubus((2.6, 2.4, .5), (3.0, 0, 5.05), putih, .1); kubus((2.4, .06, .28), (3.0, -1.21, 5.08), kaca_, .01); profil([(-3.6, 4.9), (-1.9, 4.9), (-2.3, 6.4), (-3.9, 6.4)], 1.3, lambung, 0, .1); profil([(-3.78, 5.75), (-2.12, 5.75), (-2.22, 6.1), (-3.84, 6.1)], 1.34, o, 0, .02); antara((3.4, 0, 5.3), (3.4, 0, 6.5), .05, putih); antara((8.5, 0, 1.9), (8.5, 0, 2.8), .04, putih)
def cakram_(x, y, z, r, m): return silinder(r, .06, (x, y + .03, z), m, .01, (pi / 2, 0, 0), 24)
def _baut(pos, rot, s=1):
    """Baut baja berkepala segi enam sepanjang 3,6 satuan sepanjang sumbu z, dengan murnya."""
    m = mat('baja baut', '#a9b1bd', .28, logam=.95, benjol=.06, frek=30); H = lambda r: [(r * cos(pi / 3 * i), r * sin(pi / 3 * i)) for i in range(6)]
    with Kumpul() as g:
        lempeng(H(.95), .62, m, (0, 0, 3.3), tumpul=.06); silinder(.46, 3.1, (0, 0, 0), m, .08); P = [(.47 * cos(q), .47 * sin(q), .06 + 2.2 * i / 220) for i in range(221) for q in [2 * pi * i / 18]]; pipa(P, .055, m, jenis='POLY', sisi=2)
        lempeng(H(.95), .55, m, (0, 0, 1.05), tumpul=.06, lubang=([(.44 * cos(-2 * pi * i / 32), .44 * sin(-2 * pi * i / 32)) for i in range(32)],))
    return induk(g.isi, pos, rot, s)
def f11f_kapal_baut():
    """Laut dibelah: kapal pesiar baja terapung di permukaan, sebuah baut baja tergeletak di dasar."""
    DS = -3.95; b = mat('batu karang', '#6d7268', .95, benjol=.8, frek=3, jarak=.15, ragam=.5); W = ('#e2703a', '#c2489a', '#e0a52e', '#7a55c2', '#3f9f7a'); a = random.Random(6)
    kubus((80, 16, .6), (0, 5.5, DS - .3), mat('pasir laut', '#d3c79e', .95, ragam=.35, frek=1.4, benjol=.5, gelap='#b0a37c'), .1); [bola(r, (x, y, DS - .1), b, (1.5, 1.1, .8), 32, goyang=.3) for x, y, r in ((-8.4, 1.6, 1.0), (-6.4, 3.4, .7), (6.6, 2.6, .9), (8.6, .9, 1.1))]
    [_karang(x, y, DS + z, s, W[i % 5], i + 2) for i, (x, y, z, s) in enumerate(((-7.6, .2, .1, .62), (-5.6, 1.8, 0, .5), (5.4, 1.4, .1, .55), (7.4, -.2, .2, .62), (3.6, 3.0, 0, .45)))]; _otak(-6.4, -1.0, DS + .1, .42, '#a7b04a'); _otak(6.3, -.9, DS + .12, .45, '#c98a4a')
    _baut((-2.2, -1.9, DS + .42), (0, rad(82), rad(14)), .78); [hewan('ikan_kecil', p, s, q) for p, s, q in (((-4.6, .5, -2.4), .34, 0), ((-5.7, .9, -2.0), .3, 0), ((5.0, .6, -2.7), .34, pi), ((6.2, 1.1, -2.3), .28, pi), ((3.9, 1.4, -3.1), .27, pi))]
    with Kumpul() as g: _kapal_pesiar()
    induk(g.isi, (0, 2.2, 0), (0, 0, 0), .56)
    # air: latar bergradasi di belakang, lapisan bening di depan, garis permukaan yang bergelombang
    kubus((90, .2, 14), (0, 13, -7), _gradasi('air kapal', [(0, '#a9c2a4'), (.12, '#6fb3b4'), (.4, '#2f93bd'), (.8, '#45aed2'), (1, '#9fdff0')], -4.2, 0, .95), 0); f = lambda x: .07 * sin(x * 1.7) + .04 * sin(x * 3.1 + 1); n = 160; X = [-12 + 24 * i / n for i in range(n + 1)]
    jala('air muka', [(x, -1.0, f(x)) for x in X] + [(x, -1.0, -6) for x in X], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], mat('air bening', '#2f9fd0', 1, alfa=.2)); jala('buih permukaan', [(x, -1.02, f(x) + .025) for x in X] + [(x, -1.02, f(x) - .035) for x in X], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], mat('buih garis', '#e9fbff', .3, pijar=.6))
    lembar(lambda u, v: (-40 + 80 * u, -1.0 + 60 * v, .05 * sin(u * 160) * (1 - v) + .04 * noise.noise(Vector((u * 60, v * 40, 0)))), 300, 60, mat('muka laut kapal', '#3f9fc9', .15, lapis=.8))
    [_awan(cx, 60, cz, cs, '#ffffff', i) for i, (cx, cz, cs) in enumerate(((-17, 9.2, 2.0), (15, 7.6, 1.7)))]; langit([(-1, '#2f86ae'), (0, '#eaf5ff'), (.25, '#a8d3f7'), (1, '#4f97e0')], .75, ([(-1, '#8cc9f5'), (0, '#c4e8ff'), (.12, '#7cc3f6'), (1, '#3f9fee')], 1.4))
    matahari((.4, .8, -.8), 3.2, '#fff0d4', 2); lampu((-2, -8, -1.0), 330, 5, '#d9f4ff', (0, 0, -3.6)); kamera((0, -26, .1), (0, 0, -.22), 60); return dict(terang=.05)
def f11f_akuarium():
    """Akuarium kosong di atas meja, 360 x 300 tembus: ruang dalamnya x = 40-320, y = 60-270."""
    z = lambda y: (150 - y) / 10; g = kaca_jernih('kaca akuarium', '#8fb4c6', .5, .05, 1.2); r = mat('rangka akuarium', '#3b4557', .4, lapis=.4); k = kayu('meja', '#c98d55', '#8f5f36', .5, 'X')
    kubus((28.3, .1, 21.3), (0, -4, z(165.5)), g, 0); [kubus((.5, .5, 21.8), (s * 14.25, -4.1, z(163.5)), r, .08) for s in (-1, 1)]; kubus((29.2, .7, .6), (0, -4.1, z(273)), r, .1); [kubus((.5, .5, .5), (s * 14.25, -4.1, z(56)), r, .1) for s in (-1, 1)]; kubus((34.4, 9, 1.4), (0, 0, z(283)), k, .15)
    _cahaya_gambar(2.4); kamera_datar(36, 0); return dict(tembus=True, terang=.05)
def f11f_kotak_bekal():
    """Kotak bening bertutup merah untuk diisi pasir, 80 x 80 tembus: badannya 70 x 70 di tengah, ruang pasirnya y = 17-73, x = 8-72."""
    z = lambda y: (40 - y) / 10; g = kaca_jernih('kotak bening', '#7fa9bf', .8, .05, 1.3); t = mat('tutup kotak', '#d9493a', .4, lapis=.5)
    kubus((7.0, 5.0, 5.9), (0, 0, z(45.5)), g, .45, seg=6); kubus((7.1, 5.1, 1.0), (0, 0, z(10)), t, .3, seg=5); [kubus((.8, .3, 1.3), (s * 2.2, -2.65, z(14)), t, .1) for s in (-1, 1)]; [kubus((.18, .1, 5.2), (s * 3.3, -2.5, z(45)), mat('sudut kotak', '#d7e6ee', .3, alfa=.6), .05) for s in (-1, 1)]; kubus((6.6, .1, .22), (0, -2.5, z(74)), mat('sudut kotak', '#d7e6ee', .3, alfa=.6), .05)
    _cahaya_gambar(2.4); kamera_datar(8, 0); return dict(tembus=True, terang=.1)
def f11f_es_batu():
    """Es batu kubus, 80 x 80 tembus: badannya 72 x 72 di tengah."""
    a = random.Random(2); kubus((7.2, 5, 7.2), (0, 0, 0), mat('es besar', '#c4ecfb', .08, lapis=1, alfa=.5, benjol=.2, frek=1.1, jarak=.3, pijar=.35), .7, seg=6); bola(2.3, (.2, 0, -.2), mat('kabut es', '#ffffff', .9, alfa=.62, pijar=.5), (1.1, .5, 1), 32, goyang=.35, frek=1.6); [pipa([(x, -2.55, y) for x, y in P], .07, mat('tepi es', '#ffffff', .3, pijar=.9, alfa=.95)) for P in (((-3.1, -2.6), (-3.1, 2.4), (-2.5, 3.1), (2.3, 3.1)), ((3.1, 1.9), (3.1, -2.4)))]; [bola(a.uniform(.06, .2), (a.uniform(-2.4, 2.4), -2.6, a.uniform(-2.4, 2.4)), mat('gelembung es', '#ffffff', .2, alfa=.7), seg=16) for _ in range(26)]
    [jala('retak es', [(x, -2.62, y), (x + dx, -2.62, y + dy), (x + dx * .5 + .1, -2.62, y + dy * .5 - .12)], [(0, 1, 2)], mat('retak', '#ffffff', .3, alfa=.55), halus=False) for x, y, dx, dy in ((-2.2, 1.4, 1.6, .9), (.6, -1.8, 1.7, 1.1), (1.0, 1.9, 1.2, -1.0))]
    _cahaya_gambar(4.6); kamera_datar(8, 0); return dict(tembus=True, terang=.15)

# ---------- pelajaran 9: tegangan permukaan ----------
def f11f_anggang():
    """Anggang-anggang berdiri di permukaan kolam; ujung keempat kaki panjangnya menekan air menjadi lekukan."""
    kaki = [((.25, .16, .98), (1.0, 1.55, 1.32), (1.75, 2.75, -.12), (2.35, 3.55, -.2)), ((-.2, .16, .98), (-1.35, 1.35, 1.3), (-2.7, 2.35, -.12), (-3.6, 2.95, -.2))]; kaki += [tuple((x, -y, z) for x, y, z in k) for k in kaki]
    def lekuk(x, y):
        z = 0
        for k in kaki:
            a, b = Vector(k[2]).xy, Vector(k[3]).xy; d = b - a; p = Vector((x, y)) - a; t = max(0, min(1, p.dot(d) / d.dot(d))); r = (p - d * t).length; z += .035 * exp(-((r - .82) / .3) ** 2) - .27 * exp(-(r / .36) ** 2)
        return z
    lembar(lambda u, v: (lambda x, y: (x, y, lekuk(x, y)))(-17 + 34 * u, -10 + 20 * v), 640, 400, mat('muka kolam', '#1c6470', .015, lapis=1, benjol=.05, frek=1.4, jarak=.05)); kubus((300, 200, .1), (0, 110, -.05), mat('kolam jauh', '#1c6470', .03, lapis=1, benjol=.1, frek=1.2, jarak=.06), 0)
    c, h, p = mat('badan anggang', '#4a3427', .38, lapis=.5, ragam=.4, frek=8, gelap='#2a1d17'), mat('kaki anggang', '#2b2019', .35, lapis=.6), mat('perut perak', '#d8cbb2', .35, lapis=.6)
    bola(1, (-.25, 0, 1.0), c, (1.35, .24, .2), 48); bola(1, (-.25, 0, .93), p, (1.25, .19, .18), 40); bola(1, (.55, 0, 1.03), c, (.62, .3, .24), 40); bola(.23, (1.24, 0, 1.06), c, (1.1, 1, .9), 32); [bola(.12, (1.34, s * .19, 1.1), mat('mata anggang', '#7a1f1a', .12, lapis=1), seg=24) for s in (-1, 1)]
    [pipa([(-1.5 + .1 * i, 0, 1.13 + .02 * (i % 2)) for i in range(2)], .02, h)]; [pipa([(1.4, s * .1, 1.12), (1.75, s * .34, 1.42), (2.25, s * .6, 1.5)], .025, h) for s in (-1, 1)]
    for a, b, d, e in kaki: antara(a, b, .075, h, .055); bola(.066, b, h, seg=16); antara(b, d, .05, h, .036); bola(.04, d, h, seg=12); antara(d, e, .036, h, .022)
    for s in (-1, 1): antara((1.0, s * .15, .95), (1.55, s * .55, .72), .06, h, .045); bola(.05, (1.55, s * .55, .72), h, seg=12); antara((1.55, s * .55, .72), (2.05, s * .4, .02), .04, h, .025)
    for x, y, r, q, b in ((-7.4, 9, 2.1, .4, True), (-3.0, 13, 1.9, 2.2, False), (7.6, 10, 2.3, 1.2, False), (12, 15, 2.6, 3, True), (3.2, 17, 2.0, 4, True), (-14, 17, 2.8, 5, False), (-9.5, 24, 3, 1, True), (20, 26, 3.2, 2, False)): _teratai(x, y, .03, r, q, b)
    rumput(-60, 60, 44, 60, 2600, mat('rumput kolam', '#5c9a4c', .7, ragam=.5, frek=.4, gelap='#3b7a3f'), (5, 13), 0, .16)
    langit([(-1, '#2a5a50'), (0, '#eaf6d8'), (.1, '#cdeaf0'), (.45, '#8ccbec'), (1, '#4d9ee0')], .95); matahari((-.45, .55, -.6), 4, '#fff0cf', 1.2); kamera((3.3, -11.6, 4.5), (-.55, -.25, .2), 41, 3.2, (0, -1.2, .8)); return dict(terang=.05)
def f11f_statif():
    """Statif laboratorium dengan lengan pendek untuk menggantung bingkai kawat, 200 x 276 tembus: tiang x = 14, ujung lengan (100, 30), meja y = 262."""
    X, Z = lambda x: (x - 100) / 10, lambda y: (138 - y) / 10; b = mat('baja statif', '#aab4c2', .22, logam=1); g = mat('alas statif', '#33405a', .4, lapis=.5); k = kayu('meja', '#c98d55', '#8f5f36', .5, 'X')
    kubus((20, 9, 1.4), (0, 0, Z(269)), k, .15); kubus((5.6, 5, .9), (X(30), .4, Z(257.5)), g, .22); silinder(.32, 24.2, (X(14), .4, Z(253)), b, .08); bola(.36, (X(14), .4, Z(11)), b, seg=24)
    kubus((1.5, 1.3, 1.5), (X(14), .3, Z(26)), g, .22); antara((X(8), -.2, Z(26)), (X(100), -.2, Z(26)), .22, b, tumpul=.05); silinder(.34, .7, (X(8) - .3, -.2, Z(26)), g, .08, (0, pi / 2, 0)); kubus((1.1, 1, 1.2), (X(100), -.25, Z(27)), g, .2); silinder(.2, .8, (X(100), -.9, Z(27)), b, .05, (pi / 2, 0, 0))
    _cahaya_gambar(2.6); kamera_datar(27.6, 0); return dict(tembus=True, terang=.05)
def f11f_pemberat():
    """Pemberat kuningan berkait, 40 x 60 tembus: puncak kaitnya (20, 4), badannya y = 24-56."""
    Z = lambda y: (30 - y) / 10; k = mat('kuningan', '#d9a441', .2, logam=1); bubut([(0, 0), (1.35, 0), (1.45, .1), (1.45, 2.4), (1.3, 2.6), (.5, 2.75), (.32, 3.0), (.32, 3.3), (0, 3.36)], k, (0, 0, Z(56))); pipa([(0, 0, Z(24)), (0, 0, Z(18)), (-.42, 0, Z(13)), (-.3, 0, Z(6.5)), (.1, 0, Z(5)), (.42, 0, Z(9))], .1, k); [bubut([(1.46, 0), (1.49, .04), (1.46, .08)], mat('ulir', '#8a6120', .4, logam=1), (0, 0, Z(56) + h), tutup=False) for h in (.35, 1.95)]
    _cahaya_gambar(2.8); kamera_datar(6, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 10: kapilaritas ----------
def _gedek(x0, x1, z0, z1, y, u=.62):
    """Dinding anyaman bambu: bilah datar dan tegak bergantian, tiap bilah menggembung sedikit di tengahnya."""
    for arah, w, g in ((0, '#d8b071', '#a97f42'), (1, '#c79a58', '#94692f')):
        v, f = [], []
        for i in range(int((x1 - x0) / u) + 1):
            for j in range(int((z1 - z0) / u) + 1):
                if (i + j) % 2 != arah: continue
                b = len(v)
                for a in range(7):
                    s = a / 6 * 1.36 - .18; d = .1 * cos(pi * (s - .5) * .92)
                    v += [(x0 + (i + s) * u, y - d, z0 + (j + .05) * u), (x0 + (i + s) * u, y - d, z0 + (j + .95) * u)] if not arah else [(x0 + (i + .05) * u, y - d, z0 + (j + s) * u), (x0 + (i + .95) * u, y - d, z0 + (j + s) * u)]
                f += [(b + 2 * a, b + 2 * a + 1, b + 2 * a + 3, b + 2 * a + 2) for a in range(6)]
        jala('gedek', v, f, mat('bilah ' + str(arah), w, .62, ragam=.5, frek=5, gelap=g, benjol=.15, lapis=.15), sudut=0)
def _luwes(P, n=7):
    """Profil bubut yang melengkung mulus lewat semua titiknya (Catmull-Rom)."""
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = (Vector(P[max(0, min(len(P) - 1, i + k))]) for k in (-1, 0, 1, 2)); o += [tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)) for t in [j / n for j in range(n)]]
    return [(max(0, r), z) for r, z in o + [P[-1]]]
def f11f_teplok():
    """Lampu teplok menyala di meja pada malam hari; sumbunya tampak menjuntai ke dalam minyak tanah."""
    _gedek(-13, 13, -.4, 11, 3.2); kubus((40, 12, .5), (0, 0, -.25), kayu('meja teplok', '#8f5a32', '#5a3419', .6, 'X'), .04); k, b = kaca_jernih('kaca teplok', '#a9dccd', .75, .03, 2.0), mat('kuningan teplok', '#c99a3c', .26, logam=1)
    bubut([(0, .03), (.82, .03)] + _luwes([(.86, .0), (.9, .06), (.62, .2), (.74, .36), (1.16, .78), (1.3, 1.2), (1.12, 1.62), (.66, 1.9), (.45, 2.02), (.44, 2.14)]), k, tutup=False); bubut([(0, .32)] + _luwes([(.6, .34), (1.08, .8), (1.2, 1.18)]) + [(0, 1.18)], mat('minyak tanah', '#ffcf5e', .05, lapis=.6, alfa=.3, pijar=.3)); silinder(1.2, .02, (0, 0, 1.18), mat('muka minyak', '#ffe9b0', .05, lapis=1, alfa=.5, pijar=.35), 0)
    lembar(lambda u, v: (.17 * (2 * v - 1) + .2 * max(0, u - .55) ** 1.4 * 2.2, -.02, 2.3 - 1.95 * min(1, u * 1.12) + .25 * max(0, u - .88)), 40, 4, mat('sumbu', '#fff4dc', .9, benjol=.5, frek=30, jarak=.02, pijar=.3), tebal=.06)
    bubut([(.44, 2.06), (.56, 2.06), (.6, 2.12), (.56, 2.2), (.5, 2.24), (.64, 2.34), (.66, 2.52), (.6, 2.56), (.3, 2.56), (.2, 2.74), (.13, 2.78), (0, 2.78)], b); [silinder(.035, .03, (.655 * cos(q), .655 * sin(q), 2.44), mat('lubang', '#2a1d0c', .8), 0, (pi / 2, 0, q + pi / 2), 12) for q in [2 * pi * i / 22 for i in range(22)]]; antara((.4, -.1, 2.24), (1.0, -.3, 2.24), .04, b); silinder(.17, .06, (.98, -.3, 2.24), b, .02, (pi / 2, 0, -1.25))
    a = nyala_bahan('api teplok', '#ff9a2e', 7, .95, 1.1, w2='#ffdf8a'); o = bola(.2, (0, 0, 3.2), a, (.85, .5, 2.3), 48); o.visible_shadow = False; o = bola(.1, (0, 0, 3.02), pijar('inti api', '#fff2c4', 9), (.8, .5, 2.0), 32); o.visible_shadow = False
    s = bubut(_luwes([(.5, 2.5), (.56, 2.7), (.7, 3.1), (.66, 3.5), (.46, 4.0), (.4, 4.4), (.4, 5.3)]), kaca_jernih('semprong', '#b9d8e6', .95, .02, 1.7), tutup=False); s.visible_shadow = False; pipa([(.4 * cos(2 * pi * i / 32), .4 * sin(2 * pi * i / 32), 5.3) for i in range(32)], .02, mat('bibir semprong', '#e6f4fa', .1, lapis=1, pijar=.35), True)
    silinder(1.2, .05, (0, .86, 3.45), mat('seng', '#c9ced6', .22, logam=1), .02, (pi / 2, 0, 0)); [pipa([(1.2 * r * cos(2 * pi * i / 40), .8, 3.45 + 1.2 * r * sin(2 * pi * i / 40)) for i in range(40)], .03, mat('seng', '#c9ced6', .22, logam=1), True) for r in (.98, .7)]; kubus((.3, .06, 1.9), (0, .82, 2.1), mat('seng', '#c9ced6', .22, logam=1), .02); kubus((.3, .5, .05), (0, .6, 2.08), mat('seng', '#c9ced6', .22, logam=1), .01)
    # cangkir blirik, buku tulis, dan pensil
    c = mat('blirik', '#eef2e6', .3, lapis=.7, ragam=.95, frek=7, gelap='#3f8f6c'); wadah(.72, 1.25, .06, c, (3.3, .2, 0), bibir=.03); pipa([(3.98, .1, 1.0), (4.5, .05, 1.0), (4.6, .05, .62), (4.4, .05, .3), (3.98, .1, .3)], .075, c); silinder(.65, .02, (3.3, .2, 1.05), mat('teh', '#7a3a12', .08, lapis=1), 0)
    with Kumpul() as g: kubus((2.6, 1.9, .14), (0, 0, .07), mat('halaman', '#f6f0df', .9), .02); kubus((2.66, 1.96, .03), (0, 0, .15), mat('sampul tulis', '#2f6f8f', .6), .01); kubus((1.2, .5, .005), (0, .35, .168), mat('label tulis', '#fbf7ea', .9), 0)
    induk(g.isi, (-3.7, .3, 0), (0, 0, .25)); antara((-4.7, -1.0, .1), (-2.7, -1.25, .1), .07, mat('pensil', '#e2b23a', .4), seg=6); antara((-2.7, -1.25, .1), (-2.48, -1.28, .1), .07, mat('kayu pensil', '#e6c79a', .7), .012, seg=6)
    langit([(-1, '#241a12'), (0, '#2b2c40'), (1, '#33456e')], .5); titik((0, -.15, 3.25), 460, '#ffb052', .16); lampu((-5, -8, 6), 260, 5, '#9db4ea', (0, 0, 1.5)); lampu((3.4, -4.5, 1.6), 90, 2, '#ffdca8', (0, 0, 1.0)); lampu((-1.6, 1.9, 1.0), 40, .8, '#ffe2a0', (0, 0, .9)); kamera((.9, -10.4, 3.3), (.1, 0, 2.45), 33); return dict(terang=.6)
def f11f_cawan():
    """Cawan kaca kosong dan penggaris tegak di atas meja, 200 x 300 tembus: ruang cawan x = 24-136, y = 190-276, penggaris x = 150-174 dari y = 24."""
    X, Z = lambda x: (x - 100) / 10, lambda y: (150 - y) / 10; k = kayu('meja', '#c98d55', '#8f5f36', .5, 'X'); g = kaca_jernih('kaca cawan', '#8fb4c6', .4, .03, 1.7)
    kubus((19.2, 9, 1.4), (0, 0, Z(287)), k, .15); wadah(6.0, 9.0, .38, g, (X(80), 0, Z(280)), dasar=.4, bibir=.12); kubus((2.4, .3, 25.6), (X(162), .3, Z(152)), mat('penggaris', '#f2cf73', .45, lapis=.4), .08); kubus((.5, .1, 25.4), (X(152.5), .12, Z(152)), mat('tepi penggaris', '#fbe6ab', .4, lapis=.4), .03)
    _cahaya_gambar(2.4); kamera_datar(30, 0); return dict(tembus=True, terang=.05)
def f11f_lup():
    """Bingkai kaca pembesar bergagang kayu, 150 x 200 tembus: pusat lensa (70, 70), jari-jari dalam 60."""
    X, Z = lambda x: (x - 75) / 10, lambda y: (100 - y) / 10; c = (X(70), 0, Z(70)); b = mat('bingkai lup', '#3a4358', .3, lapis=.7); a = rad(-58); u = Vector((cos(a), 0, sin(a)))
    pipa([(c[0] + 6.25 * cos(2 * pi * i / 48), 0, c[2] + 6.25 * sin(2 * pi * i / 48)) for i in range(48)], .36, b, True); p = lambda r: tuple(Vector(c) + u * r); antara(p(6.4), p(8.0), .42, mat('cincin lup', '#d9a441', .25, logam=1), tumpul=.05); antara(p(7.9), p(13.6), .62, kayu('gagang lup', '#8f4f2a', '#5a2f18', .9, 'Z', .3, .5), .78, tumpul=.25)
    _cahaya_gambar(2.8); kamera_datar(20, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 11: viskositas ----------
def _batu_aspal(r, pos, benih, m):
    """Pecahan aspal bersudut tajam."""
    a = random.Random(benih); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r); [setattr(v, 'co', Vector((v.co.x * a.uniform(.7, 1.35), v.co.y * a.uniform(.7, 1.3), v.co.z * a.uniform(.45, .9)))) for v in bm.verts]; return dari_bm('aspal', bm, m, pos, (a.uniform(0, 6), a.uniform(0, 6), a.uniform(0, 6)), False, 0)
def f11f_aspal():
    """Percobaan tetes aspal di bawah sungkup kaca: corong berisi aspal, setetes yang sedang menggantung, dan palu dengan pecahan aspal di sampingnya."""
    m = mat('aspal', '#14110f', .13, lapis=1); g = kaca_jernih('kaca corong', '#a9cbd8', .9, .02, 1.8); b = mat('kuningan', '#d9a441', .2, logam=1); k = kayu('meja aspal', '#a8713f', '#70452a', .6, 'X')
    kubus((40, 14, .5), (0, 1, -.25), k, .04); kubus((60, .3, 30), (0, 7.5, 12), mat('dinding lab', '#aebfcb', .9), 0); [kubus((60, .5, .3), (0, 7.2, z), mat('lis lab', '#dfe6ea', .7), .04) for z in (1.6, 1.0)]
    bubut([(0, 0), (2.35, 0), (2.4, .06), (2.4, .22), (2.25, .3), (2.05, .34), (0, .34)], kayu('alas sungkup', '#5d3521', '#35190d', .8, 'X', .3, .5))
    # penyangga: cincin kuningan di atas tiga kaki
    pipa([(.86 * cos(2 * pi * i / 40), .86 * sin(2 * pi * i / 40), 3.55) for i in range(40)], .07, b, True); [(antara((1.05 * cos(q), 1.05 * sin(q), .34), (.86 * cos(q), .86 * sin(q), 3.55), .06, b), silinder(.16, .08, (1.05 * cos(q), 1.05 * sin(q), .34), b, .02)) for q in (.55, 2.6, 4.71 + .55)]
    # corong kaca, aspal di dalamnya, dan tetes yang menggantung
    bubut(_luwes([(.13, 2.35), (.14, 2.9), (.2, 3.02), (.9, 3.72), (1.06, 3.95), (1.08, 4.3)]), g, tutup=False); bubut([(0, 2.36)] + [(.1, 2.36), (.105, 2.9), (.16, 3.02), (.85, 3.72), (1.0, 3.93), (1.0, 4.0), (0, 4.02)], m)
    bubut(_luwes([(.1, 2.4), (.12, 2.28), (.085, 2.1), (.08, 1.98), (.15, 1.8), (.33, 1.58), (.4, 1.4), (.3, 1.2), (0, 1.13)], 8), m)
    wadah(.78, 1.0, .05, g, (0, 0, .36), bibir=.03); [bola(r, (x, y, z), m, (1, 1, .55), 40) for r, x, y, z in ((.42, -.22, .1, .58), (.36, .3, -.1, .55), (.34, .02, -.25, .72))]
    s = bubut(_luwes([(2.0, .34), (2.0, 1.5), (2.0, 4.0), (1.96, 4.7), (1.6, 5.35), (.9, 5.72), (.12, 5.82)], 8), kaca_jernih('sungkup', '#c4dbe6', .95, .02, 2.2), tutup=False); s.visible_shadow = False; bola(.17, (0, 0, 5.98), kaca_jernih('sungkup', '#c4dbe6', .95, .02, 2.2), seg=32)
    # palu dan pecahan aspal
    h, t = mat('baja palu', '#aab4c0', .25, logam=1), kayu('gagang', '#d9a566', '#a8743c', 1.2, 'X', .4, .35); antara((3.4, -1.1, .28), (6.5, -.1, .28), .15, t, .12); u = Vector((3.1, 1.0, 0)).normalized(); n_ = Vector((-u.y, u.x, 0)); c = Vector((3.42, -1.1, .32)); antara(tuple(c - n_ * .75), tuple(c + n_ * .55), .26, h, tumpul=.05); antara(tuple(c + n_ * .5), tuple(c + n_ * .95), .24, h, .08)
    a = random.Random(5); _batu_aspal(.62, (3.7, 1.7, .36), 3, m); _batu_aspal(.42, (4.9, 1.3, .24), 8, m); [_batu_aspal(a.uniform(.08, .24), (4.2 + a.uniform(-1.4, 1.5), 1.2 + a.uniform(-.8, .8), .09), i, m) for i in range(20)]
    # jam dinding di belakang
    J_ = (-4.6, 7.2, 4.6); silinder(1.35, .2, J_, mat('bingkai jam', '#33405a', .35, lapis=.6), .05, (pi / 2, 0, 0)); silinder(1.18, .02, (J_[0], 6.98, J_[2]), mat('muka jam', '#f7f4ea', .6), 0, (pi / 2, 0, 0)); [kubus((.06, .02, .2 if i % 3 else .3), (J_[0] + 1.0 * sin(q), 6.95, J_[2] + 1.0 * cos(q)), mat('angka jam', '#2b3244', .7), 0, (0, q, 0)) for i in range(12) for q in [2 * pi * i / 12]]; antara((J_[0], 6.93, J_[2]), (J_[0] + .5, 6.93, J_[2] + .35), .045, mat('angka jam', '#2b3244', .7)); antara((J_[0], 6.92, J_[2]), (J_[0] - .18, 6.92, J_[2] + .9), .03, mat('angka jam', '#2b3244', .7))
    [kubus((w, .9, h_), (x, 1.9, h_ / 2), mat('buku ' + c_, c_, .6), .04, (0, 0, .04)) for x, w, h_, c_ in ((-6.6, .5, 2.3, '#8a3b32'), (-6.05, .42, 2.0, '#2f6f8f'), (-5.55, .55, 2.45, '#c9a14a'), (-4.95, .38, 2.1, '#4d7a55'))]
    langit([(-1, '#c9c2b8'), (0, '#eef2f5'), (1, '#cfe0ee')], .55); lampu((-5, -6, 8), 620, 4, '#fff1da', (0, 0, 2)); lampu((6, -5, 5), 260, 3, '#cfe2ff', (1.5, 0, 1.5)); kamera((.9, -12.2, 4.1), (.45, 0, 2.75), 33); return dict(terang=.05)
def f11f_pelat_baja():
    """Pelat baja berkait untuk ditarik di atas cairan, 130 x 30 tembus: badannya x = 2-110, y = 9-23, lubang kaitnya di (122, 16)."""
    X, Z = lambda x: (x - 65) / 10, lambda y: (15 - y) / 10; b = mat('baja pelat', '#9aa7b8', .24, logam=1); kubus((10.8, 4, 1.4), (X(56), 0, Z(16)), b, .16); [silinder(.22, .1, (X(x), -2.02, Z(16)), mat('baut pelat', '#5c6a80', .35, logam=1), .04, (pi / 2, 0, 0)) for x in (12, 100)]; kubus((.9, .7, .5), (X(112), 0, Z(16)), b, .08); pipa([(X(120.5) + .55 * cos(2 * pi * i / 24), -.1, Z(16) + .55 * sin(2 * pi * i / 24)) for i in range(24)], .15, b, True)
    _cahaya_gambar(2.6); kamera_datar(13, 0); return dict(tembus=True, terang=.05)
def f11f_alas_geser():
    """Balok alas yang diam di bawah lapisan cairan, 210 x 40 tembus: muka atasnya y = 6, dengan dua penjepit di ujungnya."""
    X, Z = lambda x: (x - 105) / 10, lambda y: (20 - y) / 10; kubus((19.6, 7, 1.6), (0, 0, Z(14)), mat('batu alas', '#5e6b80', .55, ragam=.5, frek=3, gelap='#455166', benjol=.2), .14); kubus((20.6, 8, 1.3), (0, 0, Z(28.4)), kayu('meja', '#c98d55', '#8f5f36', .5, 'X'), .14)
    _cahaya_gambar(2.4); kamera_datar(21, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 12: hukum Stokes ----------
def _kumulus(x, y, z, s, benih=1, puncak=((-2.6, .75), (-1.5, 1.25), (-.35, 1.9), (.75, 1.5), (1.75, 1.05), (2.75, .6))):
    """Awan kumulus: gumpalan besar yang ditumbuhi gumpalan lebih kecil, alasnya datar. `puncak` = (letak, tinggi) tiap gumpalan besar."""
    a = random.Random(benih); isi = [(Vector((u, a.uniform(-.25, .25), h * .52)), h * .56) for u, h in puncak] + [(Vector((u, a.uniform(-.2, .2), .28)), .55) for u in (-2.9, -2, -1, 0, 1, 2, 3)]
    for tahap, (n, k) in enumerate(((34, .36), (22, .42))):
        baru = []
        for p, r in isi if not tahap else isi[13:]:
            for _ in range(round(n * r * (r + .3)) + 3):
                q, t = a.uniform(0, 2 * pi), a.uniform(-.15, 1); c = (1 - t * t) ** .5; d = Vector((c * cos(q), c * sin(q) * .8, t)); baru.append((p + d * r * .86, r * k * a.uniform(.75, 1.15)))
        isi += baru
    pola = {}
    for n in (2, 3):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=n, radius=1); b.verts.ensure_lookup_table(); pola[n] = [tuple(v.co) for v in b.verts], [tuple(v.index for v in f.verts) for f in b.faces]; b.free()
    titik_, sisi_ = [], []   # semua gumpalan disusun sekaligus, jauh lebih cepat daripada menambah bola satu per satu
    for p, r in isi:
        if p.z > -.1: V, F = pola[2 if r < .2 else 3]; k = len(titik_); titik_ += [(p.x + r * x_, p.y + r * y_, p.z + r * z_) for x_, y_, z_ in V]; sisi_ += [tuple(i + k for i in f) for f in F]
    titik_ = [(x_, y_, z_ if z_ > 0 else z_ * .16) for x_, y_, z_ in titik_]; me = bpy.data.meshes.new('kumulus'); me.from_pydata(titik_, [], sisi_); bm = bmesh.new(); bm.from_mesh(me)
    o = dari_bm('kumulus', bm, mat('kumulus', '#ffffff', 1, sss=.35), (x, y, z), (0, 0, 0), True, 0); o.scale = (s, s, s); k = o.modifiers.new('lebur', 'REMESH'); k.mode = 'VOXEL'; k.voxel_size = .034; k.use_smooth_shade = True; h = o.modifiers.new('halus', 'SMOOTH'); h.factor = .5; h.iterations = 2; o.visible_shadow = False; return o
def _terasering(n, y0=-7, naik=.62, lebar=3.6, z0=0, benih=3):
    """Sawah bertingkat: tiap teras punya tepi melengkung, dinding berumput, genangan air, dan rumpun padi."""
    a = random.Random(benih); L = lebar; tepi = lambda k, x: y0 + k * L + 2.5 * sin(x * .17 + k * .45) + 1.1 * sin(x * .37 + k * .6) + .016 * x * x; xs = [-34 + 68 * i / 150 for i in range(151)]
    air, dinding, pematang = mat('air teras', '#86aebd', .05, lapis=1), mat('dinding teras', '#7a9a4a', .95, ragam=.6, frek=2.2, benjol=.8, gelap='#5c6b35'), mat('pematang teras', '#93a85a', .95, ragam=.6, frek=3, benjol=.6, gelap='#7a7043')
    for k in range(n):
        z = z0 + naik * k; jala('petak teras', [(x, tepi(k, x), z) for x in xs] + [(x, tepi(k + 1, x) + .5, z) for x in xs], [(i, i + 1, 152 + i, 151 + i) for i in range(150)], air, sudut=0)
        jala('dinding teras', [(x, tepi(k, x) - .02, z + .06) for x in xs] + [(x, tepi(k, x) - .16, z - naik - .05) for x in xs], [(i, i + 1, 152 + i, 151 + i) for i in range(150)], dinding, sudut=0); pipa([(x, tepi(k, x), z + .03) for x in xs[::2]], .13, pematang)
        for x0 in range(-30, 32, 8): q = x0 + a.uniform(-2, 2) + k % 2 * 4; pipa([(q + .3 * d, tepi(k, q) + d * (tepi(k + 1, q) - tepi(k, q)), z + .02) for d in (0, .5, 1)], .1, pematang)
        w, g = (('#79b83f', '#4f8f2f'), ('#9ccf4c', '#6fa535'), ('#5fa83a', '#3f7f2a'))[k % 3]; m = mat(f'padi {k % 3}', w, .8, ragam=.5, frek=2, gelap=g, sss=.1); bm = bmesh.new(); r = (.36, .4, .46, .54)[min(3, k // 2)]; j = 0
        while j * r < L - .7:
            x = -26
            while x < 26:
                x += r * a.uniform(.92, 1.08); y = tepi(k, x) + .42 + j * r + a.uniform(-.05, .05)
                if y > tepi(k + 1, x) - .25 or noise.noise(Vector((x * .09, k * 5, 0))) < -.34: continue
                for _ in range(7 if k < 5 else 4):
                    q = a.uniform(0, 2 * pi); t = a.uniform(.3, .5); d = Vector((cos(q), sin(q), 0)); e_ = Vector((-sin(q), cos(q), 0)) * .028 * (1 + k * .12); p = Vector((x, y, z)); bm.faces.new([bm.verts.new(c) for c in (p - e_, p + e_, p + d * t * .22 + e_ * .8 + Vector((0, 0, t * .7)), p + d * t * .48 + Vector((0, 0, t)))])
            j += 1
        dari_bm('padi teras', bm, m, (0, 0, 0), (0, 0, 0), False)
    return tepi
def f11f_awan():
    """Awan kumulus besar di atas sawah bertingkat, dengan gunung, pohon kelapa, dan seorang anak yang menengadah."""
    tepi = _terasering(9); z = lambda k: .62 * k
    kubus((200, 60, 1), (0, 58, 4.2), mat('dataran jauh', '#8fb86a', .95, ragam=.5, frek=.4, gelap='#5f8f4a'), 0).visible_diffuse = False; [_gunung(x, 92, r, t, w, 4.2, i) for i, (x, r, t, w) in enumerate(((-34, 24, 12, '#7fa39a'), (30, 30, 15, '#86a8a8'), (62, 24, 9, '#8fb0b4')))]
    a = random.Random(8); [bola(a.uniform(.9, 1.7), (x + a.uniform(-1, 1), 29 + a.uniform(-1, 3), 5.2), mat('rimbun jauh', '#4f8f43', .9, ragam=.6, frek=2, benjol=.8, gelap='#356a30'), (1.2, 1, .9), 20, goyang=.25) for x in range(-34, 35, 2)]
    _kelapa(-9.6, 9.2, z(4), 6.6, 1, 1.1); _kelapa(-11.6, 12.5, z(5), 6.0, 2, -.8); _kelapa(11.8, 16, z(6), 6.4, 4, -1.0)
    with Kumpul() as g:   # dangau
        k = kayu('tiang dangau', '#9a6a3c', '#6d4522', 1); [antara((x, y, 0), (x, y, 2.0), .07, k) for x in (-1, 1) for y in (-.7, .7)]; kubus((2.3, 1.7, .1), (0, 0, .7), k, .02); [lembar(lambda u, v, s_=s_: ((u - .5) * 3.0, s_ * 1.35 * v, 2.75 - .95 * v), 16, 6, mat('ijuk', '#a98a4e', .95, benjol=.8, frek=14, jarak=.05, ragam=.5, gelap='#7a6233'), tebal=.12) for s_ in (-1, 1)]
    induk(g.isi, (6.3, 8.6, z(4) + .05), (0, 0, .35), 1.1)
    _anak(-3.4, tepi(4, -3.4) + .02, z(4) + .1, .5, 2.4, dict(leher=(0, 1.62), siku=((-.42, 1.1), (.5, 1.2)), tangan=((-.45, .62), (1.02, 1.78)), lutut=((-.12, -.92), (.14, -.92)), kaki=((-.14, -1.75), (.18, -1.75)), tunduk=-.45), baju='#e0503f', celana='#35507e')
    _kumulus(2, 62, 19.3, 7.5, 4)
    langit([(-1, '#b9c4c4'), (0, '#e4f2fb'), (.12, '#a9d6f5'), (.45, '#5aabea'), (1, '#2f7fd2')], .85, ([(-1, '#8cc9f5'), (0, '#a9ddff'), (.1, '#6dbcf5'), (.34, '#2f93ea'), (1, '#1f74d0')], 1.35)); matahari((.66, .4, -.6), 3.8, '#fff0d2', 1.5); kamera((0, -17.5, 7.6), (.2, 30, 10.8), 30); return dict(terang=.05)
def f11f_gelas_ukur():
    """Gelas ukur kosong, 100 x 300 tembus: ruang dalamnya x = 28-72, dasarnya y = 274, bibirnya y = 14."""
    Z = lambda y: (150 - y) / 10; g = kaca_jernih('kaca ukur', '#8fb4c6', .45, .03, 1.7); wadah(2.55, 26.3, .32, g, (0, 0, Z(277)), dasar=.35, bibir=.16); bubut([(0, 0), (3.9, 0), (4.0, .1), (4.0, .55), (3.75, .8), (2.9, 1.05), (2.56, 1.5), (2.5, 1.72), (0, 1.72)], kaca_jernih('kaki ukur', '#7fa8bd', .6, .04, 1.4), (0, 0, Z(292)))
    kubus((10, 8, .5), (0, 0, Z(294.6)), kayu('meja', '#c98d55', '#8f5f36', .5, 'X'), .12); _cahaya_gambar(2.5); kamera_datar(30, 0); return dict(tembus=True, terang=.05)
def f11f_bola_baja():
    """Bola baja mengilap, 100 x 100 tembus: jari-jari 46."""
    bola(4.6, (0, 0, 0), mat('baja bola', '#d5dce6', .13, logam=1), seg=96); langit([(-1, '#39435a'), (-.12, '#5d6980'), (.02, '#aab4c4'), (.3, '#f4f8ff'), (1, '#ffffff')], .95); lampu((-6, -8, 9), 420, 2.4, '#ffffff', (0, 0, 0)); kamera_datar(10, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 13: kontinuitas ----------
def _tangan_selang(c, d, kulit='#c98d62', baju='#e0503f'):
    """Tangan menggenggam selang: c = ujung selang, d = arahnya. Jempolnya menutup separuh atas lubang selang."""
    c, d, y = Vector(c), Vector(d).normalized(), Vector((0, 1, 0)); n = d.cross(y).normalized(); P = lambda s, q, r: c + d * s + (y * cos(rad(q)) - n * sin(rad(q))) * r; k = mat('kulit tangan', kulit, .5, sss=.18, lapis=.12); L = []
    for s, r in ((-.72, .235), (-1.2, .245), (-1.68, .235), (-2.12, .2)):
        T = [P(s - .0006 * q, q, .64) for q in range(-5, 216, 20)]; L += [(a, b, r * (1 - .012 * i), r * (1 - .012 * (i + 1))) for i, (a, b) in enumerate(zip(T, T[1:]))]
    lebur([(P(-.75, -20, .8), P(-2.1, -20, .8), .4, .42), (P(-.95, -58, .72), P(-2.0, -52, .72), .33, .36), (P(-.8, 15, .74), P(-2.1, 15, .74), .3, .3), (P(-2.0, -25, .75), c + d * -3.2 + y * .95 + n * .1, .46, .44), (c + d * -3.2 + y * .95 + n * .1, c + d * -5.2 + y * 1.5 - n * .5, .44, .52)] + L, k, .045, 8)
    lebur([(P(-1.9, -66, .82), P(-1.0, -84, .82), .3, .275), (P(-1.0, -84, .82), P(-.22, -90, .7), .275, .25), (P(-.22, -90, .7), P(.2, -90, .42), .25, .235), (P(.2, -90, .42), P(.24, -90, .1), .235, .21)], k, .04, 6)
    o = bola(.15, tuple(c + d * .4 + n * .36), mat('kuku', '#f3cdb2', .3, lapis=.6), (1.2, .95, .3), 32); o.rotation_euler = (0, 1.05 - math.atan2(d.z, d.x), 0); antara(tuple(c + d * -4.3 + y * 1.25 - n * .27), tuple(c + d * -9 + y * 2.6 - n * 1.6), .72, mat('lengan ' + baju, baju, .8, benjol=.2, frek=16), .95, tumpul=.1)
def f11f_selang():
    """Jempol menekan ujung selang taman, dan airnya menyemprot jauh ke tanaman."""
    c, d = Vector((-1.75, 0, .75)), Vector((cos(rad(16)), 0, sin(rad(16)))); g = mat('selang', '#3f9f4c', .32, lapis=.5); T = [tuple(c + d * s) for s in (0, -.8, -1.6, -2.4, -3.2)] + [(-6.2, .1, -.9), (-8.0, .4, -2.3), (-10, .9, -4.2)]
    pipa(T, .42, g, isi=False, sisi=10); n = d.cross(Vector((0, 1, 0))).normalized(); pipa([tuple(c + (Vector((0, 1, 0)) * cos(q) + n * sin(q)) * .36) for q in [2 * pi * i / 32 for i in range(32)]], .065, mat('bibir selang', '#2f7f3c', .4, lapis=.4), True); silinder(.33, .02, tuple(c - d * .12), mat('dalam selang', '#123018', .6), 0, (0, pi / 2 - rad(16), 0)); [pipa([tuple(Vector(p) + (Vector((0, -1, 0)) * cos(q) + n * sin(q)) * .415) for p in T], .03, mat('garis selang', '#e9d44a', .4, lapis=.4)) for q in (.5, -.35)]
    _tangan_selang(c, d)
    a = random.Random(6); jalan = lambda x: Vector((x, .28 * x + .012 * x * x, .5 * x - .082 * x * x)); p0 = c + d * .02 - n * .23; air = mat('air semprot', '#e4f5ff', .03, lapis=1, alfa=.42, pijar=.16); lebar = lambda u: .42 + 1.25 * u ** 1.2
    for lapis_ in range(3): lembar(lambda u, v, l=lapis_: tuple(p0 + jalan(8.6 * u) + Vector((0, 1, 0)) * (v - .5) * lebar(u) + Vector((0, 0, 1)) * (.05 * (l - 1) * (1 + 3 * u) + .09 * u * noise.noise(Vector((u * 9, v * 7, l * 3))) - .2 * u * (2 * v - 1) ** 2)), 160, 24, air)
    pipa([tuple(p0 + jalan(8.6 * u)) for u in [i / 24 for i in range(25)]], .15, air, ujung=lambda u: .85 + 1.6 * u, isi=False); pipa([tuple(p0 + jalan(8.6 * u) + Vector((0, 0, .02))) for u in [i / 24 for i in range(25)]], .07, mat('inti air', '#ffffff', .03, lapis=1, alfa=.6, pijar=.3), ujung=lambda u: .9 + 2.2 * u, isi=False)
    t = mat('tetes', '#eef9ff', .03, lapis=1, alfa=.6, pijar=.14)
    for _ in range(620): u = a.uniform(.06, 1.04); q = jalan(8.6 * u); w = lebar(u) * .62 + .1; bola(a.uniform(.012, .034 + .034 * u), tuple(p0 + q + Vector((a.uniform(-.1, .1), a.gauss(0, .5) * w, a.gauss(0, .32) * (.12 + .75 * u)))), t, (a.uniform(1, 1.6), 1, 1), 12)
    m = mat('rumput taman', '#7fbb52', .95, ragam=.5, gelap='#5d9a3f', frek=.8); kubus((160, 160, .2), (0, 60, -5.1), m, 0); random.seed(5); rumput(-22, 24, 5, 26, 9000, mat('helai taman', '#74b548', .8, ragam=.4, gelap='#4f8c34'), (.4, .9), -5, .06)
    for i, (x, y, s, w) in enumerate(((6.2, 5.6, 2.6, '#f0b429'), (9.2, 8.2, 3.0, '#e2577a'), (3.4, 9.5, 2.8, '#e2703a'), (13, 10.5, 3.2, '#f0b429'), (-3.5, 13, 2.8, '#c06bd6'), (-9, 12, 3, '#f0b429'))): _pot(x, y, -5, s, w, i)
    _pisang((14.5, 17, -5), 2.3, benih=2); _pisang((-12, 20, -5), 2.2, benih=5); k = kayu('pagar', '#d9b98a', '#a98456', .6, 'Z'); [kubus((1.5, .3, 6.2), (x, 25, -2.2), k, .08) for x in [-30 + 1.9 * i for i in range(33)]]; [kubus((64, .3, .5), (0, 25.3, z), k, .05) for z in (-3.4, -.6)]
    [bola(a.uniform(2.2, 3.6), (x, 34 + a.uniform(0, 4), -2.4), mat('rimbun taman', '#5f9f4c', .9, ragam=.6, gelap='#3f7a34', benjol=.8, frek=2), (1.2, 1, 1.1), 24, goyang=.25) for x in range(-34, 38, 4)]
    langit([(-1, '#a9c090'), (0, '#e8f4fb'), (.2, '#a9d6f5'), (1, '#4f9fe2')], .8, ([(-1, '#8cc9f5'), (0, '#c4e8ff'), (.16, '#8fcdf8'), (1, '#3f9fee')], 1.35)); matahari((.45, .62, -.75), 3.3, '#fff0d4', 1.5); kamera((.35, -9.8, 1.9), (.4, 0, .5), 37, 3.2, (-1.4, 0, .8)); return dict(terang=.05)

# ---------- pelajaran 14: Bernoulli ----------
def _denah_kapal(L, B, n=28):
    """Denah lambung menghadap +x: haluannya runcing, buritannya membulat."""
    f = lambda t: B * ((1 - ((.16 - t) / .16) ** 2) ** .5 * .82 if t < .16 else .82 + .18 * min(1, (t - .16) / .2) if t < .55 else 1 - ((t - .55) / .45) ** 2.1); T = [i / n for i in range(n + 1)]; return [(-L / 2 + L * t, -max(.02, f(t))) for t in T] + [(-L / 2 + L * t, max(.02, f(t))) for t in T[::-1]]
def _cerobong(x, z, r, t, w, ujung='#1c1f26', miring=-.1): antara((x, 0, z), (x + miring * t, 0, z + t), r, mat('cerobong ' + w, w, .5, lapis=.3), tumpul=.02); antara((x + miring * t * .74, 0, z + t * .74), (x + miring * t * 1.01, 0, z + t * 1.01), r * 1.05, mat('ujung cerobong', ujung, .6), tumpul=.02)
def _kapal_uap():
    """Kapal penumpang bercerobong empat sepanjang 18 satuan, menghadap +x, garis airnya di z = 0."""
    h, p, k, j, g = mat('lambung hitam', '#1e2430', .35, lapis=.6), mat('dek putih', '#f7f5ee', .5, lapis=.3), kayu('geladak uap', '#d2a56c', '#a87a45', 1.2, 'X'), mat('jendela uap', '#2a3c52', .2, lapis=.8), mat('garis emas', '#e0b24a', .4)
    lempeng(_denah_kapal(18, 1.45), 1.5, h, (0, 0, .25), tumpul=.04); lempeng(_denah_kapal(18.05, 1.47), .08, g, (0, 0, .92), tumpul=.01); lempeng(_denah_kapal(17.9, 1.42), .3, p, (0, 0, 1.12), tumpul=.02); lempeng(_denah_kapal(17.7, 1.36), .05, k, (0, 0, 1.26), tumpul=0)
    for i, (L, B, z, t) in enumerate(((12.6, 1.2, 1.3, .5), (11.4, 1.08, 1.8, .46), (10.0, .92, 2.26, .4))):
        kubus((L, 2 * B, t), (-.3 - .1 * i, 0, z + t / 2), p, .06); n = int(L / .36); [kubus((.2, .04, t * .46), (-.3 - .1 * i - L / 2 + .3 + (L - .6) * a / (n - 1), s * (B + .005), z + t * .52), j, .01) for a in range(n) for s in (-1, 1)]
    [cakram_(-7.6 + .36 * i, -1.36 + .02 * max(0, i - 24) ** 1.4 * .4, .55, .05, j) for i in range(34)]; [_cerobong(x, 2.6, .42, 2.0, '#e3b04b') for x in (-4.1, -1.7, .7, 3.1)]; [antara((x, 0, 1.2), (x - .25, 0, 6.2), .06, k, .03) for x in (7.0, -7.2)]
    [kapsul((x, s * 1.22, 2.42), (x + .75, s * 1.22, 2.42), .15, p) for x in [-4.9 + 1.15 * i for i in range(9)] for s in (-1, 1)]; kubus((1.1, 1.9, .5), (4.6, 0, 2.5), p, .05); kubus((.05, 1.7, .2), (5.16, 0, 2.55), j, .01)
def _kapal_perang():
    """Kapal perang abu-abu bercerobong dua sepanjang 9 satuan, menghadap +x."""
    a, b, k, j = mat('abu kapal', '#8d99a8', .5, lapis=.3), mat('abu gelap', '#5f6b7c', .5, lapis=.3), kayu('geladak perang', '#bfa27a', '#94784f', 1.4, 'X'), mat('jendela uap', '#2a3c52', .2, lapis=.8)
    lempeng(_denah_kapal(9, .92), 1.1, b, (0, 0, .14), tumpul=.03); lempeng(_denah_kapal(8.8, .86), .05, k, (0, 0, .7), tumpul=0); kubus((4.0, 1.1, .45), (-.2, 0, .95), a, .06); kubus((1.0, .9, .6), (1.5, 0, 1.4), a, .06); kubus((.05, .8, .18), (2.01, 0, 1.5), j, .01); [_cerobong(x, 1.1, .27, 1.35, '#a9b4c2') for x in (-1.1, .35)]
    for x, q in ((2.9, 0), (-3.0, pi)):
        silinder(.42, .34, (x, 0, .74), a, .08); [antara((x + .3 * cos(q), y, .95), (x + 1.3 * cos(q), y, 1.02), .07, b) for y in (-.14, .14)]
    antara((1.5, 0, 1.6), (1.45, 0, 3.9), .05, b, .025); antara((1.47, -.4, 3.2), (1.47, .4, 3.2), .025, b); antara((-2.0, 0, .8), (-2.05, 0, 3.0), .04, b, .02)
def _buih_kapal(pos, putar, L, B, benih):
    """Ombak haluan dan jejak buih di belakang kapal."""
    a = random.Random(benih); m = mat('buih kapal', '#ffffff', .8, alfa=.75)
    with Kumpul() as g:
        [bola(a.uniform(.03, .06 + .09 * (1 - u)), (L / 2 - .15 - L * 1.02 * u, s_ * (B * min(1, .12 + (1 - (1 - min(1, u / .45)) ** 2.0)) + .02 + a.uniform(0, .1 + .5 * u ** 1.5)), .02), m, (2.4, 1, .3), 10) for u in [a.random() ** 1.2 for _ in range(round(46 * L))] for s_ in (-1, 1)]
        [bola(a.uniform(.05, .17), (-L / 2 - 9 * u ** 1.3 * L / 14, a.gauss(0, .33) * B * (1 + 1.3 * u), .02), m, (2.2, 1, .25), 10) for u in [a.random() for _ in range(260)]]
    return induk(g.isi, pos, (0, 0, putar))
def f11f_dua_kapal():
    """Kapal penumpang besar dan kapal perang berlayar sejajar dan berdekatan; haluan kapal perang mulai berbelok ke arah kapal besar."""
    kubus((1200, 900, .3), (0, 400, -.15), mat('laut', '#2f86b8', .08, lapis=1, benjol=.7, frek=1.3, jarak=.14), 0)
    with Kumpul() as g: _kapal_uap()
    induk(g.isi, (0, 2.3, 0)); _buih_kapal((0, 2.3, 0), 0, 18, 1.45, 2)
    with Kumpul() as g: _kapal_perang()
    induk(g.isi, (-2.6, -1.9, 0), (0, 0, .16)); _buih_kapal((-2.6, -1.9, 0), .16, 9, .92, 5)
    [_gunung(x, 120, r, t, w, -.5, i) for i, (x, r, t, w) in enumerate(((-60, 46, 9, '#6f9f6a'), (0, 52, 7, '#7ba872'), (64, 50, 10, '#6b9a68')))]; [_awan(x, 110, z, s, '#ffffff', i) for i, (x, z, s) in enumerate(((-42, 27, 5), (10, 33, 6), (56, 25, 4.5)))]
    langit([(-1, '#6fa8c4'), (0, '#e6f3fb'), (.2, '#a9d6f5'), (1, '#4f9fe2')], .8, ([(-1, '#8cc9f5'), (0, '#c4e8ff'), (.16, '#8fcdf8'), (1, '#3f9fee')], 1.35)); matahari((.5, .55, -.7), 3.4, '#fff0d4', 1.5); kamera((10.5, -20.5, 6.6), (-.7, 1.6, 2.1), 38); return dict(terang=.05)

# ---------- pelajaran 15: tangki bocor ----------
def _tandon(x, y, z, s=1):
    """Tandon air plastik jingga bergaris, tingginya 5 satuan, jari-jarinya 1,75."""
    m, k = mat('tandon', '#ef7f1f', .38, lapis=.35, benjol=.05, frek=20), mat('tutup tandon', '#23262e', .5, lapis=.3)
    P = [(0, 0), (1.62, 0), (1.72, .08)] + [(1.72 + (.07 if i % 2 else 0), .22 + .19 * i) for i in range(19)] + [(1.72, 3.86), (1.6, 4.12), (1.2, 4.42), (.72, 4.58), (0, 4.6)]
    with Kumpul() as g: bubut(P, m, seg=96); bubut([(0, 4.5), (.74, 4.5), (.78, 4.56), (.78, 4.78), (.7, 4.86), (0, 4.9)], k); [kubus((.16, .1, .24), (.78 * cos(q), .78 * sin(q), 4.67), k, .03, (0, 0, q)) for q in [2 * pi * i / 10 for i in range(10)]]
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def f11f_tandon():
    """Tandon jingga di halaman bocor di dindingnya. Airnya memancar mendatar lalu jatuh ke ember, dan seorang anak memperhatikannya."""
    a = random.Random(3); m = mat('rumput tandon', '#86bd59', .95, ragam=.5, gelap='#649c42', frek=.8); kubus((160, 160, .2), (0, 60, -.1), m, 0); random.seed(8); rumput(-18, 18, 1.5, 17, 7000, mat('helai tandon', '#79b54c', .8, ragam=.4, gelap='#4f8c34'), (.18, .42), 0, .035); rumput(-14, 14, -4.5, 1.5, 3200, mat('helai tandon', '#79b54c', .8), (.1, .22), 0, .03)
    X, Z = -3.7, 1.15; kubus((4.4, 4.2, .16), (X, .2, Z - .08), mat('pelat beton', '#c9c4b8', .9, benjol=.3, frek=8), .04); [_tiang_bata(X + u, .2 + v, 0, Z - .1, 1.0) for u in (-1.5, 0, 1.5) for v in (-1.35, 1.35)]; _tandon(X, .2, Z)
    h1, h2, x0 = 2.45, 2.9, X + 1.74; J_ = lambda z: (x0 + 2 * (h1 * (h2 - z)) ** .5, 0, z); T = [J_(h2 - (h2 - .95) * (i / 30) ** 2) for i in range(31)]; w = mat('pancaran', '#dff2ff', .03, lapis=1, alfa=.55, pijar=.2); pipa(T, .1, w, ujung=lambda u: .75 + .55 * u); pipa(T, .045, mat('inti pancaran', '#ffffff', .05, lapis=1, alfa=.7, pijar=.35)); silinder(.2, .05, (x0 - .02, 0, h2), mat('lubang tandon', '#5a2a08', .8), .01, (0, pi / 2, 0))
    [bola(a.uniform(.018, .05), tuple(Vector(T[i]) + Vector((a.gauss(0, .1), a.gauss(0, .1), a.gauss(0, .1)))), w, seg=10) for i in [a.randrange(8, 31) for _ in range(90)]]; E = J_(.95)[0]; _ember((E + .1, 0, 0), .34, '#4f8fd0'); silinder(.58, .03, (E + .1, 0, .92), mat('air ember', '#bfe3f7', .04, lapis=1), 0); [bola(a.uniform(.02, .06), (E + a.gauss(0, .28), a.gauss(0, .25), 1.05 + abs(a.gauss(0, .24))), w, seg=10) for _ in range(60)]
    _anak(E + 2.35, .35, 0, .62, 0, dict(leher=(0, 1.95), siku=((.62, 1.25), (-.5, 1.0)), tangan=((1.35, 1.75), (-.28, .35)), lutut=((.08, -1.02), (-.12, -1.02)), kaki=((.12, -2.1), (-.16, -2.1))), arah=-1, baju='#f0b429', celana='#35507e')
    k = kayu('pagar halaman', '#e3c79a', '#b5925f', .6, 'Z'); [kubus((1.0, .16, 3.0), (x, 17.5, 1.5), k, .06) for x in [-26 + 1.22 * i for i in range(44)]]; [kubus((56, .16, .26), (0, 17.7, z), k, .03) for z in (.8, 2.3)]; [bola(a.uniform(1.6, 2.6), (x, 23 + a.uniform(0, 3), 2.3), mat('rimbun halaman', '#5f9f4c', .9, ragam=.6, gelap='#3f7a34', benjol=.8, frek=2), (1.2, 1, 1.1), 24, goyang=.25) for x in range(-28, 30, 3)]
    [_pot(x, y, 0, s, w_, i) for i, (x, y, s, w_) in enumerate(((7.6, 7.5, 1.7, '#e2577a'), (9.6, 9.0, 1.9, '#f0b429'), (-9.2, 6.5, 1.8, '#c06bd6'), (1.2, 11, 1.7, '#e2703a')))]; _pisang((-11.5, 12, 0), 1.5, benih=4); _pisang((13.2, 13.5, 0), 1.5, benih=1); _awan(-2, 60, 13.6, 2.9, '#ffffff', 2); _awan(17, 64, 15.2, 3.3, '#ffffff', 5)
    langit([(-1, '#a9c090'), (0, '#e8f4fb'), (.2, '#a9d6f5'), (1, '#4f9fe2')], .8, ([(-1, '#8cc9f5'), (0, '#b4e2ff'), (.14, '#7cc3f6'), (1, '#3f9fee')], 1.4)); matahari((.5, .6, -.75), 3.3, '#fff0d4', 1.5); kamera((.2, -14.2, 3.5), (.1, 0, 2.85), 36); return dict(terang=.05)
def f11f_tangki():
    """Tangki kaca kosong di atas balok, 110 x 250 tembus: ruang dalamnya x = 12-98, dasarnya y = 230, bibirnya y = 10."""
    Z = lambda y: (125 - y) / 10; wadah(4.6, 22.5, .3, kaca_jernih('kaca tangki', '#8fb4c6', .45, .03, 1.7), (0, 0, Z(233)), dasar=.3, bibir=.12); kubus((11, 9.6, 1.6), (0, 0, Z(241.5)), kayu('meja', '#c98d55', '#8f5f36', .5, 'X'), .14); _cahaya_gambar(2.5); kamera_datar(25, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 16: venturimeter dan tabung Pitot ----------
def _di_antara(T, x):
    """Nilai di x dari daftar titik (x, a, b, …) yang diurutkan, dihaluskan di antara dua titik."""
    if x <= T[0][0]: return T[0][1:]
    for p, q in zip(T, T[1:]):
        if x <= q[0]: t = (x - p[0]) / (q[0] - p[0]); t = t * t * (3 - 2 * t) * .55 + t * .45; return tuple(a + (b - a) * t for a, b in zip(p[1:], q[1:]))
    return T[-1][1:]
_BADAN = [(-8.3, 2.86, .06, .1), (-7.6, 2.78, .2, .3), (-5.6, 2.5, .5, .62), (-3.2, 2.14, .86, .92), (-1.4, 2.0, .96, 1.02), (4.3, 2.0, .96, 1.02), (5.3, 1.96, .94, .98), (6.3, 1.74, .84, .74), (7.2, 1.58, .62, .52), (7.8, 1.5, .36, .31), (8.1, 1.47, .16, .14), (8.2, 1.46, .02, .02)]
def _kulit_badan(x, q, tambah=0):
    """Titik di kulit badan pesawat; q sudut dari atas, searah jarum jam dilihat dari depan."""
    z, w, h = _di_antara(_BADAN, x); a, b, n = sin(q), cos(q), 2 / 2.7; return x, (w + tambah) * (abs(a) ** n) * (1 if a >= 0 else -1), z + (h + tambah) * (abs(b) ** n) * (1 if b >= 0 else -1)
def _bilah_sayap(bentang, akar, ujung, tebal, m, pos, geser_ujung=0, tegak=False):
    """Sayap berpenampang airfoil; tepi depannya menghadap x positif, membentang sepanjang y (atau z kalau tegak)."""
    yt = lambda x: 5 * tebal * (.2969 * x ** .5 - .126 * x - .3516 * x * x + .2843 * x ** 3 - .1036 * x ** 4)
    def fn(u, v):
        s = -1 + 2 * u if not tegak else u; k = min(1, (1 - abs(s)) / .035) ** .5 if abs(s) > .965 else 1; c = akar + (ujung - akar) * abs(s); q = 2 * pi * v; x = (1 + cos(q)) / 2; t = yt(x) * (1 if q < pi else -1) * c * k; X = c * (.3 - .3 * k * 0 - x) + geser_ujung * abs(s)
        return (X, t, s * bentang) if tegak else (X, s * bentang / 2, t)
    return lembar(fn, 60, 40, m, pos)
def _pesawat_perintis(putar_baling=.4, terbang=False, w1='#1f5fb8', w2='#e0452f'):
    """Pesawat kecil bermesin dua dan bersayap di atas badan, hidungnya ke x positif. Panjangnya 16,5 dan rentang sayapnya 19,5 satuan; bannya di z = 0."""
    b, a, c, k, g, h = mat('badan perintis', '#f5f7fb', .28, lapis=.75), mat('pita perintis ' + w1, w1, .3, lapis=.7), mat('pita perintis ' + w2, w2, .3, lapis=.7), mat('kaca perintis', '#22384f', .07, lapis=1), mat('ban perintis', '#23262e', .75), mat('logam perintis', '#c3cad6', .3, logam=.85)
    lembar(lambda u, v: _kulit_badan(-8.3 + 16.5 * u, 2 * pi * v), 150, 64, b)
    for s in (-1, 1):
        lembar(lambda u, v, s=s: _kulit_badan(-8.0 + 15.8 * u, s * (1.77 + (.3 * v - .15) * min(1, (1 - u) * 9)), .008), 120, 6, a); lembar(lambda u, v, s=s: _kulit_badan(-8.0 + 15.3 * u, s * (2.03 + (.1 * v - .05) * min(1, (1 - u) * 9)), .008), 120, 3, c)
        for i in range(6): x = -2.6 + 1.12 * i; lembar(lambda u, v, x=x, s=s: _kulit_badan(x + .62 * (u - .5) * (1 - .25 * (2 * v - 1) ** 6), s * (1.0 + .36 * v), .012), 10, 8, k)
        lembar(lambda u, v, s=s: _kulit_badan(4.72 + (.66 + .3 * v) * u - .1 * v, s * (.98 + .42 * v), .014), 12, 8, k)
        lembar(lambda u, v, s=s: _kulit_badan(5.42 + .84 * u, s * (.05 + (.9 + .1 * u) * v), .014), 14, 14, k)
    # sayap, mesin, dan baling-baling
    _bilah_sayap(19.5, 2.25, 1.45, .16, b, (1.75, 0, 3.12)); kubus((2.3, 1.5, .5), (1.2, 0, 2.98), b, .2)
    for s in (-1, 1):
        kubus((2.0, .03, .2), (1.4, s * 9.3, 3.12), c, .01); bubut([(0, 0), (.12, 0), (.3, .8), (.42, 1.8), (.44, 2.9), (.36, 3.4), (.2, 3.56), (0, 3.56)], b, (.1, s * 2.75, 2.92), rot=(0, pi / 2, 0)); bubut([(.33, 0), (.375, 0), (.37, .16), (.3, .2)], a, (3.42, s * 2.75, 2.92), rot=(0, pi / 2, 0)); bubut([(0, 0), (.2, 0), (.17, .22), (.08, .4), (0, .44)], h, (3.68, s * 2.75, 2.92), rot=(0, pi / 2, 0)); kubus((.7, .16, .16), (3.0, s * 2.75, 2.5), mat('knalpot', '#4b515e', .5, logam=.6), .05)
        if terbang: silinder(1.22, .02, (3.78, s * 2.75, 2.92), mat('baling berputar', '#8f99ab', .3, alfa=.22), .004, (0, pi / 2, 0))
        else:
            for i in range(4): q = putar_baling + i * pi / 2; antara((3.78, s * 2.75 + .15 * cos(q), 2.92 + .15 * sin(q)), (3.78, s * 2.75 + 1.06 * cos(q), 2.92 + 1.06 * sin(q)), .075, g, .05); antara((3.78, s * 2.75 + 1.06 * cos(q), 2.92 + 1.06 * sin(q)), (3.78, s * 2.75 + 1.2 * cos(q), 2.92 + 1.2 * sin(q)), .055, mat('ujung baling', '#f0b429', .5), .045)
        kubus((2.0, .62, .55), (.35, s * 1.1, 1.18), b, .24); antara((.35, s * 1.3, 1.1), (.35, s * 1.62, .46), .1, h); silinder(.44, .3, (.35, s * 1.86, .44), g, .09, (pi / 2, 0, 0)); silinder(.2, .32, (.35, s * 1.87, .44), h, .03, (pi / 2, 0, 0))
        _bilah_sayap(3.3, 1.5, .95, .12, b, (-7.05, 0, 3.0), -.3) if s > 0 else None
    antara((6.15, 0, 1.2), (6.3, 0, .4), .08, h); silinder(.34, .24, (6.3, .12, .34), g, .08, (pi / 2, 0, 0)); silinder(.15, .27, (6.3, .135, .34), h, .03, (pi / 2, 0, 0))
    _bilah_sayap(6.6, 1.5, .95, .12, b, (-7.05, 0, 3.0), -.3); profil([(-4.2, 2.86), (-6.2, 3.5), (-7.25, 5.75), (-8.35, 5.75), (-8.2, 2.9)], .2, b, 0, .07); profil([(-6.95, 5.1), (-7.25, 5.78), (-8.37, 5.78), (-8.34, 5.1)], .225, a, 0, .03); profil([(-6.72, 4.6), (-6.92, 5.0), (-8.33, 5.0), (-8.31, 4.6)], .225, c, 0, .03)
def _pitot(pos, s=1, pita=True):
    """Tabung Pitot untuk hidung pesawat yang menghadap x negatif: tangkai keluar dari kulit pesawat ke arah y negatif, lalu tabung ke depan. Sarung dan pitanya merah."""
    with Kumpul() as g:
        h, m = mat('logam pitot', '#cdd3de', .22, logam=1), mat('pita merah', '#e01f26', .65, sss=.05); antara((.12, .3, .02), (.02, -.26, 0), .075, h, .055); antara((.2, -.26, 0), (-.72, -.26, 0), .05, h); bola(.05, (.2, -.26, 0), h)
        if pita: antara((-.26, -.26, 0), (-.8, -.26, 0), .085, m); bola(.085, (-.8, -.26, 0), m); lembar(lambda u, v: (-.5 + .07 * sin(3.6 * v) * v + (u - .5) * .25, -.3 - .07 * sin(5 * v) * v, -.05 - 1.3 * v), 6, 40, m, tebal=.012); [teks('REMOVE BEFORE FLIGHT', .1, (-.47, -.375, -.72), mat('huruf pita', '#ffffff', .6, pijar=.25), (pi / 2, pi / 2, 0), .001)]
    return induk(g.isi, pos, (0, 0, 0), s)
def f11f_pitot():
    """Petugas darat hendak melepas pita merah dari tabung Pitot di hidung pesawat kecil bermesin dua, di apron lapangan terbang."""
    kubus((160, 60, .2), (0, 12, -.1), mat('apron', '#b7bcc4', .92, benjol=.18, frek=16, ragam=.14, gelap='#a7adb6'), 0); [kubus((160, .05, .01), (0, y, .004), mat('sambungan apron', '#8f959f', .9), 0) for y in range(-12, 42, 5)]; [kubus((.05, 60, .01), (x, 12, .004), mat('sambungan apron', '#8f959f', .9), 0) for x in range(-40, 41, 5)]; kubus((160, .16, .01), (0, 5.4, .006), mat('marka kuning', '#f0b429', .7), 0)
    with Kumpul() as g: _pesawat_perintis(.75)
    induk(g.isi, (6.1, 1.0, 0), (0, 0, pi)); _pitot((-.35, .2, 1.95))
    _anak(-1.78, -.5, 0, .33, 0, dict(leher=(.12, 1.95), siku=((.95, 1.5), (-.42, 1.0)), tangan=((1.95, 1.75), (-.25, .3)), lutut=((.1, -1.02), (-.12, -1.02)), kaki=((.12, -2.1), (-.2, -2.1))), baju='#f08c1e', celana='#2f3f5c')
    kubus((400, 160, .2), (0, 116, -.12), mat('rumput lapangan terbang', '#8fc163', .95, ragam=.4, gelap='#74a94e', frek=.6), 0); [_gunung(x, 190, r, t, w, -.5, i) for i, (x, r, t, w) in enumerate(((-88, 60, 20, '#7fae8a'), (-20, 70, 15, '#8ab795'), (52, 64, 22, '#79a985'), (120, 60, 17, '#86b391')))]
    with Kumpul() as g: silinder(5.2, 9, (0, 4.5, 0), mat('hanggar', '#e6eaf1', .6), .06, (pi / 2, 0, 0), 64, 0, pi); silinder(5.4, 8.4, (0, 4.4, 0), mat('atap hanggar', '#4c78c8', .5), .05, (pi / 2, 0, 0), 64, 0, pi); kubus((7.0, .14, 3.5), (0, -4.55, 1.75), mat('pintu hanggar', '#8896ae', .5), .03); [kubus((.08, .16, 3.5), (x, -4.58, 1.75), mat('rusuk pintu', '#6b7994', .5), 0) for x in (-1.75, 0, 1.75)]
    induk(g.isi, (-1.9, 50, 0), (0, 0, .1)); [_kelapa(x, y, 0, t, i, c) for i, (x, y, t, c) in enumerate(((-11.6, 50, 6.6, .3), (-9.0, 55, 7.6, -.25), (6.6, 52, 6.8, .2), (9.4, 56, 7.6, -.2)))]; [_kumulus(x, 160, z, q, i) for i, x, z, q in ((2, -11, 31, 3.0), (5, 36, 38, 3.4))]
    langit([(-1, '#a9b8c0'), (0, '#e8f4fb'), (.2, '#a9d6f5'), (1, '#4f9fe2')], .8, ([(-1, '#8cc9f5'), (0, '#c4e8ff'), (.14, '#86c8f7'), (1, '#3f9fee')], 1.4)); matahari((.45, .65, -.75), 3.4, '#fff0d4', 1.5); kamera((-2.7, -8.7, 1.85), (.05, 0, 1.92), 36); return dict(terang=.05)
def f11f_alat_pitot():
    """Tabung Pitot terbelah yang tersambung ke pipa U, 360 x 300 tembus. Sumbu tabungnya y = 56, lubang depannya di x = 64, lubang sampingnya di x = 108. Saluran dalam (jari-jari 5) lewat selang biru ke kaki x = 220; ruang luar (jari-jari 8-16, x = 82-250) lewat selang jingga ke kaki x = 140. Tengah lengkung pipa U y = 226, jari-jari kacanya 11."""
    x0, z0 = _svg(0, 56); m, d = mat('logam pitot', '#cfd5e0', .24, logam=.9), mat('logam dalam', '#b9a27a', .3, logam=.85)
    def belah(P, w, a=0, b=pi): return bubut([(r / 10, x / 10) for r, x in P], w, (x0, 0, z0), a, b, 64, (0, pi / 2, 0), tutup=True)
    for P in ([(5, 64), (8, 64.4), (13.6, 67), (18, 72), (20, 78), (20, 82), (5, 82), (5, 64)], [(16, 82), (20, 82), (20, 104), (16, 104), (16, 82)], [(16, 112), (20, 112), (20, 250), (16, 250), (16, 112)], [(5, 250), (20, 250), (20, 256), (17, 260), (5, 260), (5, 250)]): belah(P, m)
    belah([(16, 104), (20, 104), (20, 112), (16, 112), (16, 104)], m, .5, pi - .5); belah([(5, 82), (8, 82), (8, 250), (5, 250), (5, 82)], d)
    b, o, k = mat('selang biru', '#2f62d9', .45, lapis=.4), mat('selang jingga', '#e8871e', .45, lapis=.4), mat('sumbat karet', '#4a4038', .8); S = lambda x, y: (_svg(x, 0)[0], 0, _svg(0, y)[1])
    antara(S(256, 56), S(272, 56), .62, m); pipa([S(*p) for p in ((264, 56), (276, 56), (291, 60), (298, 72), (292, 86), (272, 92), (244, 92), (226, 95), (220, 104), (220, 120))], .52, b); antara(S(140, 74), S(140, 84), .62, m); antara(S(140, 78), S(140, 120), .52, o)
    _tabung_u(140, 220, 114, 114, 226, 1.1); [silinder(1.2, 1.0, S(x, 121), k, .12) for x in (140, 220)]
    q = kayu('kayu penyangga', '#c98d55', '#8f5f36', .5, 'X'); kubus((17, 4, 1.4), (0, .6, _svg(0, 288)[1]), q, .15); t = kayu('kayu tegak', '#c98d55', '#8f5f36', .5, 'Z'); kubus((1.5, .8, 21.6), (0, 3.4, _svg(0, 178)[1]), t, .12); belah([(20, 173), (23, 173), (23, 187), (20, 187), (20, 173)], k); kubus((1.2, 1.4, 1.0), (0, 2.7, z0), k, .1)
    for y in (142, 216): kubus((9.4, .7, .9), (0, 2.8, _svg(0, y)[1]), q, .1); [kubus((.7, 3.0, .9), (x + s * 1.5, 1.3, _svg(0, y)[1]), q, .1) for x in (-4, 4) for s in (-1, 1)]
    _cahaya_gambar(2.5); kamera_datar(36, 0); return dict(tembus=True, terang=.05)

# ---------- pelajaran 17: gaya angkat sayap ----------
def _honai(x, y, z=0, s=1, putar=0):
    """Rumah honai: dinding papan melingkar dan atap jerami berbentuk kubah."""
    with Kumpul() as g:
        k = kayu('papan honai', '#a9764a', '#6d4526', .8, 'Z'); silinder(2.0, 1.7, (0, 0, .85), k, .04); [antara((2.02 * cos(q), 2.02 * sin(q), 0), (2.02 * cos(q), 2.02 * sin(q), 1.7), .09, k) for q in [2 * pi * i / 30 for i in range(30)]]
        bubut([(0, 1.5), (2.75, 1.42), (2.82, 1.6), (2.6, 2.2), (2.05, 2.95), (1.25, 3.55), (.5, 3.85), (0, 3.9)], mat('jerami honai', '#b8935a', .95, benjol=1, frek=22, jarak=.12, ragam=.6, gelap='#8a6636'), seg=72); kubus((.85, .3, 1.15), (0, -1.95, .62), mat('pintu honai', '#2b1d14', .9), .05); [antara((e, -2.08, 0), (e, -2.08, 1.28), .07, k) for e in (-.48, .48)]; antara((-.55, -2.08, 1.24), (.55, -2.08, 1.24), .07, k)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def _pegunungan(y0, y1, tinggi, w, gelap, benih, lebar=330, skala=.0125):
    """Deretan pegunungan berpunggung tajam dari y0 sampai y1."""
    def fn(u, v): x, y = (u - .5) * 2 * lebar, y0 + (y1 - y0) * v; return x, y, tinggi * min(1, v * 2.2) ** 1.3 * (.18 + .5 * noise.ridged_multi_fractal(Vector((x * skala + benih, y * skala * 1.2, benih)), 1.0, 2.1, 6, 1.0, 2.0)) - 1
    return lembar(fn, 260, 70, mat('pegunungan ' + w, w, .95, ragam=.6, gelap=gelap, frek=.25, benjol=.6, jarak=.5), sudut=0)
def f11f_perintis():
    """Pesawat kecil bermesin dua lepas landas dari landasan rumput di lembah pegunungan Papua; dua anak melambai di tepi landasan."""
    a = random.Random(5); kubus((700, 520, .3), (0, 200, -.15), mat('rumput lembah', '#8cbf5c', .95, ragam=.55, gelap='#6aa045', frek=.35), 0); Y = -.38
    with Kumpul() as g:
        kubus((150, 8.5, .05), (0, 0, .02), mat('landasan tanah', '#cfae7c', .95, ragam=.35, gelap='#b8925e', frek=.8, benjol=.3), .02); [bubut([(0, 0), (.32, 0), (.32, .05), (.2, .05), (.07, .62), (0, .62)], mat('kerucut', '#ffffff' if i % 2 else '#f0672e', .5), (-48 + 6 * i, s * 4.9, 0), seg=24) for i in range(17) for s in (-1, 1)]
    induk(g.isi, (0, 0, 0), (0, 0, Y))
    random.seed(4); rumput(-22, 22, -13, 4, 5200, mat('helai lembah', '#7fb650', .8, ragam=.4, gelap='#5a9a3a'), (.16, .42), 0, .035)
    with Kumpul() as g: _pesawat_perintis(terbang=True)
    p = induk(g.isi, (.6, 0, 4.9), (0, 0, 0)); p.rotation_mode = 'ZYX'; p.rotation_euler = (-.1, -.16, Y)
    _anak(-7.7, -7.2, 0, .37, 0, dict(leher=(.03, 1.95), siku=((-.4, 1.1), (.75, 2.3)), tangan=((-.35, .35), (1.05, 3.35)), lutut=((.08, -1.02), (-.1, -1.02)), kaki=((.12, -2.1), (-.16, -2.1))), baju='#e2577a', celana='#35507e', kulit='#7a4a2c', rambut='#17110d', kuncir=False); _anak(-9.2, -6.4, 0, .31, 0, dict(leher=(.03, 1.95), siku=((-.75, 2.3), (.72, 2.3)), tangan=((-1.0, 3.3), (1.0, 3.3)), lutut=((.08, -1.02), (-.1, -1.02)), kaki=((.12, -2.1), (-.16, -2.1))), baju='#f0b429', celana='#7a3b2e', kulit='#7a4a2c', rambut='#17110d')
    _honai(-15.5, 21, 0, 1.25, .3); _honai(-9.4, 25, 0, 1.15, -.1); _honai(16.5, 24, 0, 1.2, .2)
    for i in range(46): x = -62 + 2.8 * i + a.uniform(-1, 1); pohon(x, 40 + a.uniform(0, 9) + abs(x) * .05, 0, a.uniform(2.3, 3.6), a.choice(('#4f8f45', '#5f9a4a', '#427f3f')))
    _pegunungan(105, 200, 34, '#5f9560', '#3f7547', 4); _pegunungan(190, 330, 68, '#7ba993', '#5d8f80', 9, 460); [_kumulus(x, 125, z, q, i) for i, x, z, q in ((3, -58, 26, 4.6), (6, 4, 33, 4.0), (8, 62, 25, 5.0))]
    langit([(-1, '#9fb58a'), (0, '#e8f4fb'), (.2, '#a9d6f5'), (1, '#4f9fe2')], .8, ([(-1, '#8cc9f5'), (0, '#c4e8ff'), (.2, '#86c8f7'), (1, '#3f9fee')], 1.4)); matahari((.4, .6, -.8), 3.5, '#fff0d4', 1.5); kamera((3.2, -25.5, 3.0), (-.2, 0, 5.0), 33); return dict(terang=.05)
