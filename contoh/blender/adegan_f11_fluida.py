"""Fisika Kelas 11 bab 4, Fluida. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, cairan, lebur, kepulan
from fauna import hewan
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import orang, kapsul, DIAM, _selesai, _di
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_trigonometri import _anak, _semak, _belakang
from adegan_hayati import _gunung, _laut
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
