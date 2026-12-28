"""Matematika Kelas 10 bab 4, Sistem Persamaan dan Pertidaksamaan Linear. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import _selesai, _di, cakram, kapsul, orang, ban, profil, DIAM
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _padang, _dalam, _meja_studio, _pensil
from adegan_trigonometri import _anak, _semak, _helai, _belakang

# ---------- pelajaran 1: pojok ruangan ----------
def m10s_pojok():
    """Pojok ruangan: lantai dan dua dinding bertemu di satu titik."""
    kubus((14, 14, .2), (-7, -7, -.1), kayu('lantai', '#dcae76', '#b98650', .5, 'X', .35, .35), 0); [kubus((14, .012, .012), (-7, -1.2 * i, .001), mat('celah', '#8a6238', .9), 0) for i in range(1, 12)]
    kubus((14.2, .2, 9), (-7, .1, 4.5), mat('dinding biru', '#a9c6e6', .95, benjol=.08, frek=30), 0); kubus((.2, 14, 9), (.1, -7, 4.5), mat('dinding krem', '#f2dfbd', .95, benjol=.08, frek=30), 0)
    bola(.2, (-.1, -.1, .1), mat('titik temu', '#e8432b', .3, pijar=.7)); m = mat('pot', '#e07a45', .5, lapis=.3); bubut([(0, 0), (.42, 0), (.55, .85), (.62, .88), (.62, 1.0), (.5, 1.0), (.48, .8), (0, .8)], m, (-3.1, -.9, 0)); d = mat('daun ruang', '#3f9a55', .5, ragam=.35, lapis=.3)
    for i in range(15):
        a, q = 2.4 * i, i / 14; p = Vector((-3.1, -.9, .85)); u = p + Vector(((.5 + .5 * q) * cos(a), (.35 + .35 * q) * sin(a), 1.2 + .9 * (1 - q))); pipa([tuple(p), tuple(p.lerp(u, .55) + Vector((0, 0, .25))), tuple(u)], .025, d); bola(.3, tuple(u), d, (.42, .12, 1.2), 20, rot=(.3, .75 * cos(a), a))
    k = kayu('rak', '#a8703f', '#7a4d2a', 1, 'Y'); kubus((.9, 3.0, .12), (-.5, -3.2, 2.6), k, .03); [kubus((.62, .2, t), (-.5, -2.2 - .23 * i, 2.66 + t / 2), mat('buku' + w, w, .5), .02) for i, (w, t) in enumerate((('#d9493a', 1.0), ('#2f62d9', .85), ('#37a06b', 1.05), ('#f0b429', .9), ('#8a4fc0', .8)))]; bola(.33, (-.5, -4.1, 2.99), mat('globe', '#2f8fe0', .3, lapis=.7, ragam=.5, gelap='#4fa05a', frek=5))
    kubus((3.4, 2.4, .05), (-4.6, -3.6, .03), mat('karpet', '#c8553d', .95, benjol=.3, frek=40), .02, (0, 0, .1)); kubus((3.0, 2.0, .06), (-4.6, -3.6, .03), mat('karpet dalam', '#f0d9b0', .95, benjol=.3, frek=40), .02, (0, 0, .1))
    kubus((1.7, .08, 1.25), (-3.1, -.03, 4.1), mat('bingkai putih', '#ffffff', .5), .03); kubus((1.45, .1, 1.0), (-3.1, -.04, 4.1), mat('lukisan', '#f3b54a', .7), .01); bola(.3, (-2.9, -.08, 4.15), mat('lukisan bulat', '#d9493a', .7), (1, .1, 1))
    _dalam(); lampu((-7, -8, 8), 900, 2.5, '#ffe9c9', (-1, -1, 1)); lampu((-9, -3, 4), 200, 4, '#dbe8ff', (0, -2, 2)); kamera((-7.6, -8.4, 5.6), (-1.5, -1.3, 1.45), 36); return dict(terang=.1)

# ---------- pelajaran 2: tiga timbangan ----------
def _semangka(p, r=.8):
    m, n, l, b = None, None, None, None; m = bpy.data.materials.new('semangka'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n['Principled BSDF']; k = n.new('ShaderNodeTexCoord'); g = n.new('ShaderNodeTexGradient'); g.gradient_type = 'RADIAL'; q = n.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 4; x = n.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; x.inputs[1].default_value = 9; y = n.new('ShaderNodeMath'); y.operation = 'FRACT'; r_ = n.new('ShaderNodeValToRGB')
    l.new(k.outputs['Object'], g.inputs[0]); l.new(k.outputs['Object'], q.inputs['Vector']); l.new(g.outputs['Fac'], x.inputs[0]); l.new(q.outputs['Fac'], x.inputs[2]); l.new(x.outputs[0], y.inputs[0]); l.new(y.outputs[0], r_.inputs[0]); e = r_.color_ramp.elements; e[0].position = .32; e[0].color = warna('#1f5c33'); e[1].position = .46; e[1].color = warna('#7dbb58'); l.new(r_.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .3; b.inputs['Coat Weight'].default_value = .5
    o = bola(r, p, m, (1, 1, .94)); o.rotation_euler = (.5, .2, .4); antara((p[0] + .1, p[1] - .35, p[2] + r * .86), (p[0] + .16, p[1] - .48, p[2] + r * 1.08), .05, mat('tangkai', '#7a8a3c', .7)); return o
def _labu(p, r=.68):
    m = mat('labu', '#e8842c', .4, lapis=.5); [bola(r * .62, (p[0] + r * .52 * cos(a), p[1] + r * .52 * sin(a), p[2]), m, (1, 1, 1.12), 32) for a in [2 * pi * i / 9 for i in range(9)]]; pipa([(p[0], p[1], p[2] + r * .5), (p[0] + .02, p[1], p[2] + r * .85), (p[0] + .14, p[1], p[2] + r * 1.12)], .08, mat('tangkai labu', '#6f7d35', .8))
def _kelapa(p, r=.5):
    m = mat('kelapa', '#7a5230', .9, benjol=1, frek=22, jarak=.05, ragam=.6, gelap='#4c321c'); o = bola(r, p, m, (1, 1, 1.08)); [bola(.06, (p[0] + .11 * cos(a), p[1] - r * .96, p[2] + .11 * sin(a) + .06), mat('mata kelapa', '#2f1e10', .9), (1, .5, 1), 16) for a in (pi / 2, pi * 7 / 6, pi * 11 / 6)]; return o
def _timbangan(x, y, angka, isi):
    b = mat('badan timbangan', '#f3f1ea', .4, lapis=.5); kubus((2.9, 2.2, .5), (x, y, .25), b, .12); silinder(.35, .3, (x, y, .5), mat('leher', '#8d95a5', .3, logam=.8), .02); silinder(1.25, .1, (x, y, .78), mat('piringan', '#c9ced8', .22, logam=1), .04); kubus((1.3, .06, .36), (x, y - 1.1, .26), mat('layar', '#1f2b33', .2, lapis=.8), .03); teks(angka, .3, (x, y - 1.14, .26), mat('angka layar', '#8ff0b0', .5, pijar=1.4), tebal=.002)
    for f, dx, z in isi: f((x + dx, y, .88 + z))
def m10s_timbang():
    """Tiga timbangan; setiap timbangan memuat dua dari tiga jenis buah."""
    _timbangan(-3.5, 0, '10 kg', ((_semangka, -.5, .75), (_labu, .82, .5))); _timbangan(0, 0, '8 kg', ((_semangka, -.35, .75), (_kelapa, .85, .53))); _timbangan(3.5, 0, '6 kg', ((_labu, -.45, .5), (_kelapa, .72, .53)))
    _meja_studio('#e0bd90', '#c1965f'); kubus((60, .3, 30), (0, 8, 10), mat('dinding', '#d9e8e2', .95), 0); [_semangka((x, 5, .75), .8) for x in (-5.4, 5.6)]; _labu((-3.7, 5.2, .55)); _kelapa((4.1, 4.9, .52)); _kelapa((3.2, 5.6, .52)); kamera((.4, -12.8, 4.9), (0, 0, 1.05), 40); return dict(terang=.1)

# ---------- pelajaran 3: menara balok ----------
BALOK = {'a': '#d9493a', 'b': '#2f62d9', 'c': '#f0a02e'}
def _balok(k, p, u=1, r=0): return kubus((.96 * u,) * 3, p, mat('balok ' + k, BALOK[k], .35, lapis=.6), .1 * u, (0, 0, r), 5)
def m10s_menara():
    """Tiga menara balok setinggi 5, 7, dan 10 balok."""
    random.seed(7)
    for k, x, n in (('a', -2.6, 5), ('b', 0, 7), ('c', 2.6, 10)): [_balok(k, (x + random.uniform(-.02, .02), 0, .24 + .5 * i), .5, random.uniform(-.06, .06)) for i in range(n)]
    for k, x, y, r in (('a', -4.9, -1.2, .5), ('b', -1.3, -1.7, -.3), ('c', 4.6, -.9, .9), ('b', 5.4, 1.2, .2), ('a', 1.3, -1.9, .7)): _balok(k, (x, y, .24), .5, r)
    _meja_studio('#e6cda6', '#c9a878'); kubus((60, .3, 30), (0, 9, 10), mat('dinding', '#cfe3e8', .95), 0); bola(.62, (-5.6, 2.6, .62), mat('bola karet', '#37a06b', .4, lapis=.5)); kamera((.5, -14.2, 5.2), (.1, 0, 2.35), 41); return dict(terang=.1)
def m10s_balok():
    """Tiga balok untuk alat, 60 x 20; masing-masing satu petak 20 x 20: merah, biru, kuning."""
    for i, k in enumerate('abc'): kubus((1.92,) * 3, (-2 + 2 * i, 0, 0), mat('balok ' + k, BALOK[k], .35, lapis=.6), .2, seg=5)
    return _selesai(6, 0)

# ---------- pelajaran 4: warung ----------
def _mangkuk(p, s=1):
    with Kumpul() as g:
        bubut([(0, 0), (.5, 0), (.5, .1), (.95, .55), (1.1, 1.0), (1.04, 1.0), (.88, .58), (.45, .2), (0, .18)], mat('mangkuk', '#f7f4ec', .25, lapis=.8)); bubut([(1.0, .72), (1.055, .86), (1.03, .86), (.975, .72)], mat('garis mangkuk', '#d9493a', .3)); silinder(.98, .04, (0, 0, .76), mat('kuah', '#c98a3e', .12, lapis=1, ragam=.3), .01)
        b = mat('bakso', '#a67c5e', .55, benjol=.35, frek=16, lapis=.3); [bola(r, (x, y, .84), b, seg=32) for x, y, r in ((-.42, -.3, .27), (.2, -.5, .25), (.45, .1, .3), (-.1, .15, .24))]; h = mat('daun bawang', '#5fae48', .6); random.seed(3); [cincin_kecil(random.uniform(-.7, .7), random.uniform(-.65, .6), .8, h) for _ in range(26)]
        mi = mat('mi', '#f1d27a', .45, lapis=.4)
        for i in range(12): a = .5 * i; pipa([(-.5 + .38 * cos(a + t * .7), .45 + .22 * sin(a + t * .9), .8 + .03 * sin(t * 2 + i)) for t in range(7)], .03, mi)
    return induk(g.isi, p, (0, 0, 0), s)
def cincin_kecil(x, y, z, m): return pipa([(x + .05 * cos(a), y + .05 * sin(a), z) for a in [2 * pi * i / 8 for i in range(8)]], .014, m, True)
def _teh(p, s=1):
    from kit_sma import kaca_jernih, cairan
    with Kumpul() as g:
        silinder(.44, 1.35, (0, 0, .08), cairan('teh', '#c8641e', .82), .04); wadah(.5, 1.7, .04, kaca_jernih()); [kubus((.3,) * 3, q, mat('es', '#eef8fc', .1, lapis=1, alfa=.75), .05, r) for q, r in (((-.12, -.15, 1.38), (.3, .2, .4)), ((.17, .1, 1.42), (.7, .1, .9)), ((-.08, .2, 1.2), (.2, .9, .3)))]; antara((.05, 0, .2), (.42, .05, 2.25), .05, mat('sedotan', '#2f8f8a', .4, lapis=.4))
    return induk(g.isi, p, (0, 0, 0), s)
def _kerupuk(p, r=.75, rot=(1.2, 0, .2)):
    f = lambda u, v: (r * u ** .8 * cos(2 * pi * v) * (1 + .06 * sin(14 * pi * v)), r * u ** .8 * sin(2 * pi * v) * (1 + .06 * sin(14 * pi * v)), .09 * noise.noise(Vector((3 * u * cos(2 * pi * v), 3 * u * sin(2 * pi * v), p[0]))) * 2)
    return lembar(f, 24, 90, mat('kerupuk', '#f3d9a4', .75, benjol=1, frek=8, jarak=.12, ragam=.3, gelap='#dcb471'), p, rot, .06)
def _struk(p, r):
    with Kumpul() as g:
        lembar(lambda u, v: ((u - .5) * 1.3, (v - .5) * 2.5, .03 + .10 * (abs(v - .5) * 2) ** 3), 2, 24, mat('kertas struk', '#fffef9', .85), tebal=.01); random.seed(int(p[0] * 10) % 7 + 1); [kubus((random.uniform(.35, .6), .05, .004), (-.28, .85 - .2 * i, .05), mat('tinta struk', '#5a6070', .9), 0) for i in range(6)]; [kubus((.22, .05, .004), (.4, .85 - .2 * i, .05), mat('tinta struk', '#5a6070', .9), 0) for i in range(4)]; kubus((1.0, .02, .004), (0, .02, .05), mat('tinta struk', '#5a6070', .9), 0); kubus((.45, .1, .004), (.28, -.55, .05), mat('tinta struk', '#5a6070', .9), 0)
    return induk(g.isi, p, (0, 0, r))
def m10s_warung():
    """Semangkuk bakso, segelas es teh, dan kerupuk di meja warung, dengan tiga lembar struk."""
    _mangkuk((-1.9, .6, 0), 1.25); _teh((.9, 1.3, 0), 1.15); [_kerupuk(q, .78, r) for q, r in (((3.2, 1.2, .55), (.25, .1, .2)), ((3.5, .9, .7), (.4, -.15, 1.0)), ((3.0, .8, .8), (.3, .25, 2)))]; bubut([(0, 0), (.9, 0), (1.25, .28), (1.2, .3), (.86, .06), (0, .06)], mat('piring', '#7fc0c9', .3, lapis=.7), (3.2, 1.0, 0))
    [_struk((x, -1.75, .0), r) for x, r in ((-1.1, .12), (.9, -.06), (2.9, .16))]; _meja_studio('#c98d5a', '#99623a'); kubus((60, .3, 30), (0, 8, 10), mat('dinding', '#f3e3c3', .95), 0); wadah(.5, 1.1, .05, mat('tempat sendok', '#d9493a', .4, lapis=.5), (-4.6, 2.2, 0)); [antara((-4.6, 2.2, .3), (-4.6 + dx, 2.3, 2.1), .04, mat('sendok', '#d3d8e0', .2, logam=1)) for dx in (-.3, 0, .28)]
    kamera((.6, -9.6, 6.7), (.5, -.15, .45), 40); return dict(terang=.12)
def m10s_jajan():
    """Bakso, es teh, dan kerupuk untuk alat, 120 x 40; masing-masing satu petak 40 x 40."""
    _mangkuk((-4, 0, -1.4), 1.6); _teh((0, 0, -1.75), 1.5); _kerupuk((4, 0, 0), 1.6, (1.15, 0, .3)); return _selesai(12, 24)

# ---------- pelajaran 5: donat dan susu ----------
def _donat(p, w='#f28ab0', s=1, rot=(0, 0, 0)):
    with Kumpul() as g:
        pipa([(.62 * cos(a), .62 * sin(a), .32) for a in [2 * pi * i / 32 for i in range(32)]], .34, mat('adonan', '#d9a05a', .6, benjol=.15, frek=20), True); f = lambda u, v: ((.62 + .36 * cos(pi * u) * (1 + .05 * sin(18 * pi * v))) * cos(2 * pi * v), (.62 + .36 * cos(pi * u) * (1 + .05 * sin(18 * pi * v))) * sin(2 * pi * v), .33 + .37 * sin(pi * u) - .0); lembar(f, 20, 120, mat('gula' + w, w, .25, lapis=.9)); random.seed(4)
        for _ in range(34): a, u = random.uniform(0, 2 * pi), random.uniform(.25, .75); r = .62 + .36 * cos(pi * u); q = Vector((r * cos(a), r * sin(a), .345 + .37 * sin(pi * u))); t = random.uniform(0, pi); d = Vector((cos(t), sin(t), 0)) * .055; antara(q - d, q + d, .018, mat('meses' + str(_ % 4), ('#ffffff', '#f5d03b', '#5cc0e8', '#7a4a2a')[_ % 4], .5), seg=8)
    return induk(g.isi, p, rot, s)
def _susu(p, s=1, putar=.35):
    with Kumpul() as g:
        kubus((1.1, .8, 1.7), (0, 0, .85), mat('kotak susu', '#fdfdfb', .4, lapis=.3), .05); kubus((1.12, .82, .55), (0, 0, .5), mat('pita susu', '#2f8fe0', .4, lapis=.3), .05); bola(.2, (.0, -.41, 1.2), mat('gambar susu', '#2f8fe0', .5), (1, .08, 1.25)); antara((.3, .1, 1.7), (.42, .1, 2.35), .05, mat('sedotan susu', '#f5b82e', .4)); antara((.42, .1, 2.33), (.72, .05, 2.5), .05, mat('sedotan susu', '#f5b82e', .4))
    return induk(g.isi, p, (0, 0, putar), s)
def m10s_donat():
    """Donat dan susu kotak di meja kantin, dengan beberapa lembar uang mainan."""
    kubus((5.2, 3.2, .1), (-1.6, .4, .05), kayu('talenan', '#d9a870', '#b3804a', 1), .05)
    for x, y, z, w in ((-3.2, -.2, .1, '#f28ab0'), (-1.6, -.3, .1, '#7a4a2a'), (0, -.1, .1, '#f7f1e4'), (-2.4, 1.1, .1, '#f5b82e'), (-.8, 1.2, .1, '#f28ab0')): _donat((x, y, z), w, .82)
    for x, y, r in ((2.5, .5, .3), (3.9, .9, -.2), (3.1, 2.0, .1), (4.7, 2.1, .5)): _susu((x, y, 0), .95, r)
    for i, (x, y, r, w) in enumerate(((1.7, -1.9, .3, '#5fae8a'), (2.8, -1.8, -.15, '#c98a5a'), (2.3, -1.5, .05, '#8a7fc0'))): kubus((1.7, .8, .02), (x, y, .02 + .03 * i), mat('uang' + w, w, .8), .005, (0, 0, r)); kubus((1.45, .56, .022), (x, y, .02 + .03 * i), mat('uang dalam' + w, campur(w, '#ffffff', .35), .8), .005, (0, 0, r)); silinder(.2, .024, (x, y, .01 + .03 * i), mat('uang' + w, w, .8), .002)
    _meja_studio('#dfe6ea', '#c3cfd6'); kubus((60, .3, 30), (0, 8, 10), mat('dinding', '#ffe3c9', .95), 0); kamera((.7, -9.4, 6.4), (.5, .3, .4), 40); return dict(terang=.1)
def m10s_dua_jajan():
    """Donat dan susu untuk alat, 80 x 40; masing-masing satu petak 40 x 40."""
    _donat((-2, 0, -.5), '#f28ab0', 1.75, (.7, 0, 0)); _susu((1.9, 0, -1.75), 1.45, .3); return _selesai(8, 12)

# ---------- pelajaran 6: feri ----------
def _mobil(p, w, putar=0, s=1):
    """Mobil kecil menghadap sumbu y positif, 1,7 x 3,6."""
    c, k, b = mat('cat' + w, w, .25, lapis=1), mat('kaca mobil', '#1f2c3f', .06, lapis=1), mat('ban', '#22252d', .8)
    with Kumpul() as g:
        kubus((1.6, 3.5, .62), (0, 0, .62), c, .22, seg=6); kubus((1.36, 1.9, .55), (0, -.18, 1.12), k, .22, seg=6); kubus((1.26, 1.3, .1), (0, -.2, 1.4), c, .05, seg=4); [cakram2(x, y, b) for x in (-.76, .76) for y in (-1.1, 1.1)]; [kubus((.34, .08, .16), (x, 1.74, .68), mat('lampu mobil', '#fff4d0', .2, pijar=.5), .03) for x in (-.5, .5)]; [kubus((.34, .08, .14), (x, -1.74, .7), mat('lampu rem', '#d9302c', .3, pijar=.3), .03) for x in (-.5, .5)]
    return induk(g.isi, p, (0, 0, putar), s)
def cakram2(x, y, m): return silinder(.38, .24, (x - .12, y, .38), m, .05, (0, pi / 2, 0))
def _motor(p, w, putar=0, s=1):
    """Motor bebek menghadap sumbu y positif, panjangnya 2,6."""
    c, h, b, l = mat('cat' + w, w, .25, lapis=1), mat('jok', '#26292f', .6), mat('ban', '#22252d', .8), mat('krom', '#c9ced8', .25, logam=1)
    with Kumpul() as g:
        [silinder(.42, .16, (-.08, y, .42), b, .05, (0, pi / 2, 0)) for y in (-.88, .88)]; [silinder(.2, .2, (-.1, y, .42), l, .02, (0, pi / 2, 0)) for y in (-.88, .88)]
        kapsul((0, -.75, .82), (0, .15, .62), .2, c, .15); kapsul((0, .15, .62), (0, .62, 1.0), .13, c, .2); kubus((.34, 1.15, .18), (0, -.45, 1.02), h, .08); antara((0, .88, .45), (0, .62, 1.2), .06, l); antara((-.42, .56, 1.24), (.42, .56, 1.24), .045, h); bola(.17, (0, .78, 1.08), mat('lampu motor', '#fff4d0', .2, pijar=.4)); kubus((.26, .62, .08), (0, .9, .88), c, .04)
    return induk(g.isi, p, (0, 0, putar), s)
def m10s_feri():
    """Feri kecil penuh mobil dan motor menyeberangi selat."""
    lembar(lambda u, v: (-60 + 120 * u, -30 + 200 * v, .10 * noise.noise(Vector(((-60 + 120 * u) * .5, (-30 + 200 * v) * .7, 0))) + .05 * noise.noise(Vector(((-60 + 120 * u) * 1.7, (-30 + 200 * v) * 2.1, 4)))), 420, 420, mat('laut', '#2f8db5', .12, lapis=.6, ragam=.2, gelap='#2577a0', frek=.4))
    P = [(-8.6, -3.4), (7.2, -3.4), (9.6, -1.8), (9.6, 1.8), (7.2, 3.4), (-8.6, 3.4)]
    with Kumpul() as g:
        lempeng(P, 1.7, mat('lambung', '#c8372d', .45, lapis=.4), (0, 0, .55), tumpul=.1); lempeng([(x * 1.01, y * 1.02) for x, y in P], .55, mat('lambung putih', '#f6f4ee', .4, lapis=.4), (0, 0, 1.55), tumpul=.06); lempeng([(x * .985, y * .95) for x, y in P], .1, mat('dek', '#7d8a94', .7), (0, 0, 1.83), tumpul=.01)
        r = mat('pagar feri', '#ffffff', .4); [antara((x, s * 3.25, 1.8), (x, s * 3.25, 2.75), .05, r) for x in [-8.2 + 1.18 * i for i in range(14)] for s in (-1, 1)]; [antara((-8.2, s * 3.25, z), (7.15, s * 3.25, z), .045, r) for s in (-1, 1) for z in (2.3, 2.75)]
        for i, (x, w) in enumerate(((-5.9, '#2f62d9'), (-3.5, '#f5b82e'), (-1.1, '#f2f2ee'))): _mobil((x, 0, 1.88), w, 0 if i % 2 else pi, 1.05)
        for i, (x, y, w) in enumerate(((1.2, 1.5, '#d9493a'), (1.2, -1.5, '#37a06b'), (2.6, 1.5, '#2f62d9'), (2.6, -1.5, '#f0a02e'), (4.0, 1.5, '#8a4fc0'), (4.0, -1.5, '#d9493a'))): _motor((x, y, 1.88), w, .15 * (-1) ** i, 1.0)
        for x in (6.0, 7.4): [antara((x, s * 1.9, 1.8), (x, s * 1.9, 4.2), .1, r) for s in (-1, 1)]
        kubus((3.2, 5.0, 1.7), (6.7, 0, 5.0), mat('anjungan', '#fbfaf5', .4, lapis=.4), .15); kubus((3.26, 4.4, .75), (6.7, 0, 5.2), mat('kaca anjungan', '#26394f', .08, lapis=1), .05); kubus((3.6, 5.5, .18), (6.7, 0, 5.95), mat('atap feri', '#2f62d9', .4, lapis=.5), .06); silinder(.45, 1.5, (6.4, 0, 6.0), mat('cerobong', '#f5b82e', .4, lapis=.5), .05); antara((7.6, 0, 6), (7.6, 0, 7.6), .05, r)
    induk(g.isi, (0, 0, 0), (0, 0, -.16)); a = mat('buih', '#ffffff', .8, pijar=.2); random.seed(5); [bola(random.uniform(.08, .24), (-9.6 - random.random() ** 1.5 * 9, 1.4 + random.gauss(0, 1.2), .03), a, (1.8, 1, .3), 12) for _ in range(150)]
    for k, w in enumerate(('#6f9f86', '#93b3b6')): lembar(lambda u, v, k=k: (-140 + 280 * u, 90 + 30 * k + v * 5, -1 + v * (8 + 8 * k) * max(.05, .5 + .6 * noise.noise(Vector((u * 6 + k * 5, k, 0))))), 200, 3, mat(f'pulau {k}', w, .95))
    _siang((.45, .7, -.7), 3.2); kamera((-5.5, -23.6, 11.4), (-.2, 0, 2.5), 40); return dict(terang=.1)
def m10s_dek():
    """Dek feri dari atas untuk alat, 160 x 240: petaknya 3 x 5, masing-masing 40 x 40, mulai di (20, 20)."""
    lempeng([(-7.6, -11.6), (7.6, -11.6), (7.6, 11.6), (-7.6, 11.6)], 1.2, mat('tepi dek', '#f6f4ee', .4, lapis=.4), (0, 0, -.7), tumpul=.2); kubus((12.6, 20.6, .3), (0, 0, -.12), mat('dek', '#6f7c88', .8, benjol=.15, frek=6), .05); g = mat('garis dek', '#f5d76a', .7)
    [kubus((.14, 20.0, .02), (x, 0, .05), g, 0) for x in (-6, -2, 2, 6)]; [kubus((12.14, .14, .02), (0, y, .05), g, 0) for y in (-10, -6, -2, 2, 6, 10)]; langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.4, -.5, -1), 2.6, '#fff0da', 4); kamera_datar(24, 90); return dict(tembus=True)
def m10s_kendaraan():
    """Mobil dan motor dari atas untuk alat, 160 x 40: mobil mendatar di petak 120 x 40, motor di petak 40 x 40 di kanannya."""
    _mobil((-2, 0, 0), '#2f62d9', -pi / 2, 2.05); _motor((6, 0, 0), '#e8562c', 0, 1.35); langit([(-1, '#b9c4d6'), (1, '#ffffff')], .7); matahari((.4, -.5, -1), 2.6, '#fff0da', 4); kamera_datar(16, 90); return dict(tembus=True)

# ---------- pelajaran 7: kebun ----------
def _bunga_atas(P, w, n, benih=1):
    """Bunga di dalam poligon P, dilihat dari atas."""
    a = random.Random(benih); xs, ys = [p[0] for p in P], [p[1] for p in P]; dalam = lambda x, y: all((P[(i + 1) % len(P)][0] - P[i][0]) * (y - P[i][1]) - (P[(i + 1) % len(P)][1] - P[i][1]) * (x - P[i][0]) > .32 * math.dist(P[i], P[(i + 1) % len(P)]) for i in range(len(P))); d = mat('daun kebun', '#4f9a4a', .8, ragam=.5); k = [mat('mahkota' + c, c, .6) for c in w]; t = mat('putik kebun', '#f5c93a', .6)
    for _ in range(n):
        x, y = a.uniform(min(xs), max(xs)), a.uniform(min(ys), max(ys))
        if not dalam(x, y): continue
        r = a.uniform(.2, .34)
        if a.random() < .45: q = a.uniform(0, 1); m = a.choice(k); [bola(r * .52, (x + r * .62 * cos(q + 2 * pi * i / 5), y + r * .62 * sin(q + 2 * pi * i / 5), .5), m, (1, 1, .4), 10) for i in range(5)]; bola(r * .34, (x, y, .58), t, (1, 1, .6), 10)
        else: bola(r * 1.15, (x, y, .28), d, (1.2, .7, .4), 10, rot=(0, 0, a.uniform(0, pi)), goyang=.2)
def _kebun(P, w, benih):
    """Kebun dari atas untuk alat, 360 x 290. Titik asalnya di (44, 256) dan satu satuan = 34."""
    T = lambda x, y: ((44 + 34 * x) / 10 - 18, 14.5 - (256 - 34 * y) / 10); Q = [T(*p) for p in P]; kubus((38, 31, .2), (0, 0, -.2), mat('rumput kebun', '#a3cb83', .95, ragam=.3, gelap='#8ab76a', frek=.8), 0); lempeng(Q, .3, mat('tanah kebun', '#8a5f3e', .95, benjol=.5, frek=5, ragam=.4), (0, 0, 0), tumpul=.05)
    s = kayu('papan tepi', '#d9a566', '#a5743f', 1); [antara((*p, .16), (*q, .16), .16, s, tumpul=.02) for p, q in zip(Q, Q[1:] + Q[:1])]; _bunga_atas(Q, w, 1500, benih); langit([(-1, '#b9c4d6'), (1, '#ffffff')], .75); matahari((.4, -.5, -1), 2.4, '#fff0da', 4); kamera_datar(36, 90); return {}
def m10s_kebun_satu(): return _kebun([(0, 0), (8, 0), (0, 6)], ('#d9493a', '#f28ab0'), 1)
def m10s_kebun_dua(): return _kebun([(0, 0), (4, 0), (0, 5)], ('#f5b82e', '#ffffff'), 2)
def m10s_kebun_tiga(): return _kebun([(0, 0), (6, 0), (6, 6), (0, 2)], ('#8a6fd8', '#f7c0d2'), 3)
def m10s_kebun():
    """Kebun bunga segitiga di pojok halaman, dibatasi dua pagar dan satu papan kayu."""
    _padang('#93c26c', '#76a552'); P = [(-3.4, 2.6), (-3.4, -2.6), (4.6, -2.6)]; Q = [(-3.4, 2.6), (-3.4, -3.0), (4.6, 2.6)]; Q = [(-3.6, -2.2), (4.4, 3.0), (-3.6, 3.0)]; lempeng(Q, .3, mat('tanah kebun', '#8a5f3e', .95, benjol=.5, frek=6, ragam=.4), (0, 0, .05), tumpul=.03); s = kayu('papan tepi', '#d9a566', '#a5743f', 1, 'X'); antara((-3.6, -2.2, .18), (4.4, 3.0, .18), .13, s)
    a = random.Random(3); d = mat('daun kebun', '#4f9a4a', .8, ragam=.5); k = [mat('mahkota' + c, c, .6) for c in ('#d9493a', '#f28ab0', '#f5b82e', '#ffffff')]; t = mat('putik kebun', '#f5c93a', .6)
    for _ in range(620):
        x, y = a.uniform(-3.4, 4.2), a.uniform(-2, 2.9)
        if y < -2.2 + (x + 3.6) * 5.2 / 8 + .3: continue
        h = a.uniform(.3, .6); bola(a.uniform(.1, .17), (x, y, .24), d, (1.3, .8, .7), 10, rot=(0, 0, a.uniform(0, 3)), goyang=.2)
        if a.random() < .5: m = k[int((x + 3.4) // 1.3) % 4]; antara((x, y, .15), (x, y, h), .012, d, seg=6, tumpul=0); [bola(.062, (x + .075 * cos(2 * pi * i / 5), y - .02, h + .075 * sin(2 * pi * i / 5)), m, (1, .5, 1), 10) for i in range(5)]; bola(.045, (x, y - .05, h), t, seg=10)
    w = mat('pagar putih', '#fbfaf5', .5)
    for i in range(27): x = -3.8 + .34 * i; kubus((.2, .06, 1.15), (x, 3.25, .57), w, .03); jala('ujung', [(x - .1, 3.22, 1.14), (x + .1, 3.22, 1.14), (x, 3.22, 1.32)], [(0, 1, 2)], w, halus=False)
    for i in range(20): y = -3.1 + .33 * i; kubus((.06, .2, 1.15), (-3.95, y, .57), w, .03)
    [kubus((9.3, .05, .12), (.6, 3.3, z), w, .02) for z in (.35, .85)]; [kubus((.05, 6.6, .12), (-3.99, .05, z), w, .02) for z in (.35, .85)]
    wadah(.42, .7, .04, mat('ember', '#2f8f8a', .4, lapis=.5), (3.4, -1.6, 0)); antara((3.0, -1.2, .05), (1.6, -2.4, .12), .045, kayu('gagang', '#b98552', '#7f5530')); lempeng([(-.2, 0), (.2, 0), (.16, .5), (0, .62), (-.16, .5)], .04, mat('sekop', '#8d95a5', .3, logam=1), (1.62, -2.38, .08), (0, 0, 2.3)); [_semak(x, 5.4, .8) for x in (-6.4, 6.6, 8.2)]; _belakang(13, 4)
    _siang((.4, .6, -.8), 3.2); kamera((1.2, -9.6, 6.6), (.2, .3, .35), 38); return dict(terang=.1)

# ---------- pelajaran 8: bengkel mainan ----------
def _mobil_kayu(p, s=1, putar=0, w='#d9493a'):
    with Kumpul() as g:
        k, r = kayu('kayu mainan', '#e2b578', '#bd8748', 1.2, 'X', .4, .3), mat('roda mainan' + w, w, .35, lapis=.6); profil([(-1.2, .3), (-1.2, .8), (-.6, .85), (-.35, 1.35), (.4, 1.35), (.7, .85), (1.2, .72), (1.2, .3)], .9, k, 0, .08); [silinder(.3, .18, (x, y + .09, .3), r, .04, (pi / 2, 0, 0)) for x in (-.7, .7) for y in (-.52, .52)]; [silinder(.09, .24, (x, y + .12, .3), k, .02, (pi / 2, 0, 0)) for x in (-.7, .7) for y in (-.52, .52)]; kubus((.42, .94, .28), (.02, 0, 1.08), mat('jendela mainan', '#5fa8d8', .3, lapis=.6), .05)
    return induk(g.isi, p, (0, 0, putar), s)
def _robot(p, s=1, putar=0, w='#2f62d9'):
    with Kumpul() as g:
        k, b, h = kayu('kayu robot', '#e2b578', '#bd8748', 1.2, 'Z', .4, .3), mat('cat robot' + w, w, .35, lapis=.6), mat('mata robot', '#22252d', .3); kubus((1.0, .7, 1.1), (0, 0, 1.15), k, .08); kubus((.62, .06, .5), (0, -.36, 1.2), b, .04); [silinder(.07, .04, (x, -.38, 1.2), mat('tombol robot', '#f5b82e', .3), .01, (pi / 2, 0, 0)) for x in (-.16, .16)]
        kubus((.8, .62, .66), (0, 0, 2.08), b, .1); [bola(.1, (x, -.31, 2.14), h, (1, .5, 1), 16) for x in (-.18, .18)]; kubus((.34, .04, .07), (0, -.32, 1.92), mat('mulut', '#f7f4ea', .5), .01); antara((0, 0, 2.4), (0, 0, 2.7), .04, h); bola(.1, (0, 0, 2.74), mat('antena', '#d9493a', .3, lapis=.6)); [kubus((.24, .3, .95), (x, 0, 1.2), b, .08, (0, .12 * (-1 if x > 0 else 1), 0)) for x in (-.68, .68)]; [kubus((.34, .42, .62), (x, 0, .31), k, .06) for x in (-.25, .25)]
    return induk(g.isi, p, (0, 0, putar), s)
def m10s_bengkel():
    """Bengkel mainan kayu: mobil dan robot di meja kerja, dengan papan dan cat."""
    _mobil_kayu((-3.6, -.4, 0), .95, .3); _mobil_kayu((-2.2, 1.5, 0), .95, .2, '#37a06b'); _robot((.4, .2, 0), .95, -.1); _robot((1.9, 1.3, 0), .95, .15, '#d9493a'); _robot((-.6, 2.0, 0), .95, 0, '#37a06b')
    for i in range(5): kubus((2.6, .7, .16), (4.4 + .1 * (i % 2), 1.5, .08 + .17 * i), kayu(f'papan {i}', '#e6bd84', '#c08d50', 1, 'X'), .02, (0, 0, .1 * (-1) ** i))
    for x, y, w in ((3.4, -1.3, '#2f62d9'), (4.4, -1.1, '#d9493a'), (5.3, -1.4, '#f5b82e')): wadah(.4, .6, .04, mat('kaleng', '#d3d8e0', .25, logam=1), (x, y, 0)); silinder(.36, .05, (x, y, .5), mat('cat' + w, w, .15, lapis=1), .01)
    antara((1.6, -1.7, .1), (2.6, -1.0, .1), .07, kayu('gagang kuas', '#d99a4e', '#a3692e')); antara((2.6, -1.0, .1), (2.85, -.83, .1), .09, mat('ferul', '#c9ced8', .25, logam=1)); antara((2.85, -.83, .1), (3.1, -.65, .1), .09, mat('bulu kuas', '#d9493a', .8), .03); random.seed(6); [kubus((.16, .07, .02), (random.uniform(-5.5, 5.5), random.uniform(-2.6, 2.6), .02), kayu('serpih', '#edc890', '#c9975a'), .003, (0, 0, random.uniform(0, 3))) for _ in range(45)]
    _meja_studio('#b98a5a', '#8d6238'); m = mat('papan alat', '#e4ddd0', .95); kubus((60, .3, 30), (0, 6, 10), m, 0); [kubus((.32, .1, 1.3), (x, 5.8, 3.4), kayu('gagang alat', '#d9493a', '#a83226'), .06) for x in (-4.5, -3.2)]; kubus((1.0, .3, .4), (-4.5, 5.75, 4.2), mat('kepala palu', '#8d95a5', .3, logam=1), .05); lempeng([(0, 0), (2.4, .35), (2.4, .75), (0, 1.1)], .05, mat('gergaji', '#d3d8e0', .25, logam=1), (-1.9, 5.8, 3.3), (pi / 2, 0, 0)); kubus((.7, .16, 1.0), (-2.1, 5.8, 3.85), kayu('gagang gergaji', '#c98d52', '#965f33'), .08)
    kamera((.6, -12.6, 5.6), (.4, .3, 1.1), 40); return dict(terang=.1)
def m10s_mainan():
    """Mobil kayu dan robot untuk alat, 80 x 40; masing-masing satu petak 40 x 40."""
    _mobil_kayu((-2, 0, -1.1), 1.45, .25); _robot((2, 0, -1.8), 1.3, -.15); return _selesai(8, 10)
