"""IPA Kelas 10 bab 3, Struktur Atom. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna partikel hanya ilustrasi."""
from kit import *
from adegan_gerak import _selesai
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_ipa10_ukur import tulis, baja, _lab
from adegan_ipa10_virus import _studio

def _p(w='#d9493a'): return mat('proton' + w, w, .3, lapis=.6)
def _n(): return mat('neutron', '#aeb6c4', .35, lapis=.5)
def _e(): return mat('elektron', '#2f62d9', .25, lapis=.7, pijar=.25)
def _inti(p, n, r=.16, pos=(0, 0, 0)):
    """Butir proton dan neutron yang menggumpal."""
    N = p + n; R = 0 if N == 1 else r * (1.0 if N < 5 else .95 * N ** (1 / 3)); out = []
    for i in range(N):
        z = 1 - 2 * (i + .5) / N; q = max(0, 1 - z * z) ** .5; a = i * 2.39996; k = R * (1 if N < 14 or i % 3 else .55); out.append(bola(r, Vector(pos) + Vector((q * cos(a), q * sin(a), z)) * k, _p() if (i * p) % N < p else _n(), seg=28))
    return out
def _cincin(r, pos, m, tebal=.012, rot=(0, 0, 0)): o = pipa([(r * cos(a), r * sin(a), 0) for a in [2 * pi * i / 48 for i in range(48)]], tebal, m, siklik=True); o.location = pos; o.rotation_euler = rot; return o
def _pada(r, sudut, pos, rot): return Vector(pos) + Euler(rot).to_matrix() @ Vector((r * cos(sudut), r * sin(sudut), 0))
def _dudukan(x, y, t, m): silinder(.62, .14, (x, y, 0), m, .04); silinder(.05, t, (x, y, .12), baja())

# ---------- pelajaran 1 dan 2 ----------
def i10_model_atom():
    """Empat model atom: bola pejal, roti kismis, inti dengan elektron, dan kulit."""
    k = kayu('dudukan', '#a8703f', '#6b4123', 1, 'X', .4, .3); Z = 2.35; g = mat('garis edar', '#7a86a0', .5)
    for x in (-5.1, -1.7, 1.7, 5.1): _dudukan(x, 0, 1.15, k)
    bola(1.15, (-5.1, 0, Z), mat('pejal', '#5f6b80', .35, lapis=.5)); r = mat('roti', '#e8b27a', .8, benjol=.35, frek=22, sss=.2); o = bola(1.15, (-1.7, 0, Z), r, seg=64); random.seed(3)
    for i in range(26): z = 1 - 2 * (i + .5) / 26; q = (1 - z * z) ** .5; a = i * 2.39996; bola(.13, Vector((-1.7, 0, Z)) + Vector((q * cos(a), q * sin(a), z)) * 1.12, _e(), seg=20)
    _inti(4, 4, .11, (1.7, 0, Z))
    for i, rot in enumerate(((.35, .2, 0), (1.1, .5, .4), (1.4, -.6, 1.2), (.7, -.5, 2.0))): _cincin(1.2, (1.7, 0, Z), g, .013, rot); bola(.1, _pada(1.2, 3.9 + i * 1.3, (1.7, 0, Z), rot), _e(), seg=20)
    _inti(5, 5, .1, (5.1, 0, Z)); rot = (1.12, 0, .15)
    for r_, n in ((.62, 2), (1.25, 8)):
        _cincin(r_, (5.1, 0, Z), g, .014, rot); [bola(.09, _pada(r_, 2 * pi * i / n + .3, (5.1, 0, Z), rot), _e(), seg=20) for i in range(n)]
    _studio('#e4e9f3', '#c3cde0'); kamera((0, -13.5, 3.6), (0, 0, 1.85), 36); return dict(terang=.1)
def i10_tabung():
    """Tabung sinar katode dari samping, 36 × 14 satuan. Celah anode di x = -8, layar di x = 14."""
    k = mat('kaca tabung', '#cfe4f2', .05, alfa=.22, lapis=1); t = mat('tepi kaca', '#8fb2cc', .2, lapis=.8); P = [(-15, 0), (-14.6, 1.6), (-13.4, 2.2), (4.5, 2.6), (9, 4.2), (13.4, 5.6), (14.6, 5.2), (15, 0)]
    for s in (1, -1): pipa([(x, 0, s * z) for x, z in P], .16, t, jenis='NURBS', sisi=4)
    m, h = baja('logam', '#aab3c2', .3), mat('kabel', '#23262e', .5); cakram_ = lambda x, r, w=m: antara((x - .15, 0, 0), (x + .15, 0, 0), r, w)
    cakram_(-12.6, 1.35); antara((-15.6, 0, 0), (-12.6, 0, 0), .16, m)
    for s in (1, -1): kubus((.5, 1.4, 1.25), (-8, 0, s * 1.05), m, .06); kubus((.5, 1.4, 1.25), (-6.4, 0, s * 1.05), m, .06); kubus((6.0, 1.6, .22), (-.6, 0, s * 2.05), m, .06)
    antara((-8, 0, 1.6), (-8, 0, 3.4), .1, m); kubus((.3, 2.2, 9.6), (14.0, 0, 0), mat('layar pendar', '#bfe8c8', .6, pijar=.12), .1); return _selesai(36, 0)
def i10_penembak():
    """Sumber alfa di balok timbal, lempeng emas, dan layar melingkar di ruang gelap."""
    b = mat('timbal', '#6a7180', .5, logam=.7); kubus((1.6, 1.4, 1.4), (-3.9, 0, 1.0), b, .08); antara((-3.12, 0, 1.0), (-3.05, 0, 1.0), .18, mat('lubang', '#14161c', .8)); e = mat('emas', '#f2c14a', .22, logam=1, benjol=.25, frek=5); kubus((.03, 1.5, 1.7), (.4, 0, 1.15), e, .004)
    m = baja('bingkai', '#c3cad6', .3); [antara(p, q, .05, m) for p, q in (((.4, -.8, .2), (.4, -.8, 2.1)), ((.4, .8, .2), (.4, .8, 2.1)), ((.4, -.8, 2.1), (.4, .8, 2.1)))]; s = mat('layar seng', '#9fc7a4', .7, pijar=.05); A = [rad(a) for a in range(-152, 153, 4)]
    v = [(.4 + 3.3 * cos(a), 3.3 * sin(a), z) for a in A for z in (.25, 1.95)]; o = jala('layar', v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(A) - 1)], s); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .08
    r = pijar('alfa', '#ffb04a', 5); antara((-3.0, 0, 1.0), (.4, 0, 1.0), .028, r); [antara((.4, 0, 1.0), (.4 + 3.2 * cos(a), 3.2 * sin(a), 1.0), w, r) for a, w in ((0, .024), (.12, .012), (-.1, .012), (.75, .009), (2.45, .009))]
    for a in (0, .12, -.1, .75, 2.45): bola(.08, (.4 + 3.2 * cos(a), 3.2 * sin(a), 1.0), pijar('kilat', '#d8ffb0', 14), seg=16)
    kubus((14, 10, .2), (0, 0, -.1), kayu('meja gelap', '#6b4a30', '#432c1b', .6), .03); silinder(1.0, .25, (-3.9, 0, 0), m); langit([(-1, '#141824'), (0, '#262e44'), (1, '#4a5a82')], .5); lampu((-5, -6, 8), 420, 3, '#cfdcff', (0, 0, 1)); lampu((5, 3, 7), 260, 3, '#ffdcb0', (0, 0, 1)); kamera((-3.6, -8.6, 6.2), (-.2, .1, .75), 38); return dict(terang=.2)
def i10_mikroskop():
    """Mikroskop kuningan menghadap layar kecil yang berkilat, di ruang gelap."""
    k = mat('kuningan', '#d9a441', .25, logam=1); h = mat('besi hitam', '#23262e', .4, lapis=.4); kubus((2.6, 1.8, .25), (.6, 0, .12), h, .08); antara((1.2, 0, .2), (1.2, 0, 2.6), .14, h); antara((-1.2, 0, 2.05), (2.4, 0, 2.75), .3, k); antara((2.4, 0, 2.75), (2.9, 0, 2.85), .24, h); antara((-1.75, 0, 1.94), (-1.2, 0, 2.05), .17, k); bola(.22, (1.2, -.25, 2.6), k)
    kubus((.1, 1.7, 1.7), (-2.6, 0, 1.8), mat('layar', '#7fae86', .7, pijar=.08), .02, (0, .19, 0)); kubus((.4, 1.9, .3), (-2.6, 0, .75), h, .05); antara((-2.6, 0, 0), (-2.6, 0, .8), .08, h); random.seed(5)
    for _ in range(11): bola(random.uniform(.025, .05), (-2.53, random.uniform(-.7, .7), 1.8 + random.uniform(-.7, .7)), pijar('kilat', '#e4ffc0', 22), seg=12)
    kubus((14, 10, .2), (0, 0, -.1), kayu('meja gelap', '#6b4a30', '#432c1b', .6), .03); kubus((1.9, 1.4, .05), (3.7, -1.2, .03), mat('kertas', '#efe6d0', .9), .01, (0, 0, .3)); antara((3.1, -1.6, .1), (4.4, -1.0, .1), .05, mat('pensil', '#c8372d', .5)); langit([(-1, '#10131c'), (0, '#1e2538'), (1, '#3a4870')], .45); lampu((-6, -5, 7), 300, 3, '#bcd0ff', (0, 0, 1.5)); lampu((6, -3, 5), 200, 2.5, '#ffd9a4', (0, 0, 1.5)); kamera((-1.6, -8.2, 3.9), (.35, 0, 1.55), 40); return dict(terang=.2)
def i10_kertas_inti():
    """Catatan dengan sketsa lintasan partikel di sekitar satu titik, dan model inti di sampingnya."""
    kubus((5.6, 4.0, .05), (-1.0, -.1, .03), mat('kertas', '#f4ead2', .9), .01, (0, 0, .08)); t = mat('tinta', '#24304f', .7)
    with Kumpul() as g:
        bola(.1, (0, 0, .02), mat('tinta merah', '#b8332a', .6), (1, 1, .3))
        for b in (-1.5, -1.0, -.55, -.22, .22, .55, 1.0, 1.5):
            s = 1 if b > 0 else -1; k = .5 / abs(b) ** 1.2; P = [(-2.3, b, 0), (-1.0, b + s * .02, 0), (-.3 - .22 * k * .3, b + s * .08 * k, 0)] + ([(.9, b + s * .5 * k, 0), (2.1, b + s * 1.15 * k, 0)] if abs(b) > .3 else [(-.5, b + s * .5, 0), (-1.6, b + s * 1.25, 0)]); pipa(P, .016, t, sisi=2)
    induk(g.isi, (-1.0, -.1, .07), (0, 0, .08), 1.05); _inti(14, 18, .2, (3.4, .5, .72)); silinder(.7, .12, (3.4, .5, 0), kayu('alas', '#8a5a34', '#5d3a20'), .03); antara((1.9, -1.9, .1), (4.1, -1.2, .1), .07, kayu('pena', '#5d3a20', '#3d2413')); antara((1.6, -2.0, .08), (1.9, -1.9, .1), .02, baja(), .06)
    _meja_studio('#b98a5c', '#8a5f38'); kamera((-.4, -7.8, 6.6), (.4, -.05, .15), 40); return dict(terang=.05)
def i10_stadion():
    """Stadion kosong dengan satu kelereng menyala di tengah lapangan (kelerengnya diperbesar)."""
    r = mat('tribun', '#cfd6e2', .8); w = [mat('kursi' + c, c, .7) for c in ('#2f62d9', '#4a7fe0', '#d9493a')]; e = lambda a, k: (9.5 * k * cos(a), 6.2 * k * sin(a))
    for i in range(9):
        k0, k1, z = 1.0 + .075 * i, 1.075 + .075 * i, .35 + .34 * i; n = 96; v = [(*e(2 * pi * j / n, k), h) for j in range(n) for k, h in ((k0, 0), (k0, z), (k1, z), (k1, 0))]; jala('undak', v, [tuple(4 * (x % n) + y for x, y in ((j, a), (j + 1, a), (j + 1, a + 1), (j, a + 1))) for j in range(n) for a in range(3)], w[(i // 3) % 3] if i % 3 else r, halus=False)
    v = [(0, 0, .02)] + [(*e(2 * pi * j / 96, 1.0), .02) for j in range(96)]; jala('lintasan', v, [(0, j + 1, (j + 1) % 96 + 1) for j in range(96)], mat('lintasan', '#c8643f', .85), halus=False)
    for i in range(10): kubus((1.2, 6.8, .03), (-5.4 + 1.2 * i, 0, .04), mat('rumput' + str(i % 2), ('#5fa04a', '#4f8f3d')[i % 2], .9), 0)
    p = mat('garis putih', '#ffffff', .8); [kubus(u, q, p, 0) for u, q in (((12, .07, .02), (0, 3.4, .07)), ((12, .07, .02), (0, -3.4, .07)), ((.07, 6.8, .02), (0, 0, .07)), ((.07, 6.8, .02), (6, 0, .07)), ((.07, 6.8, .02), (-6, 0, .07)))]; _cincin(1.2, (0, 0, .08), p, .035)
    bola(.26, (0, 0, .3), pijar('kelereng', '#ff5a3c', 5), seg=32); titik((0, 0, 1.0), 260, '#ff8a60', .3); _padang('#8dbb66', '#6fa04f', -.12); _siang(kuat=2.4); kamera((0, -21, 14.5), (0, -.3, .2), 37); return dict(terang=.1)

# ---------- pelajaran 3 sampai 6 ----------
def i10_neraca_inti():
    """Neraca: satu inti helium seimbang dengan empat inti hidrogen."""
    k = mat('kuningan', '#cf9a3c', .3, logam=1); kubus((2.8, 1.3, .35), (0, 0, .18), kayu('alas', '#7a4526', '#4a2714', 1), .08); antara((0, 0, .3), (0, 0, 4.1), .13, k); antara((-3.0, 0, 4.0), (3.0, 0, 4.0), .08, k); bola(.2, (0, 0, 4.1), k)
    for s in (-1, 1): p = Vector((s * 3.0, 0, 4.0)); [antara(p, p + Vector((1.0 * cos(a), 1.0 * sin(a), -2.1)), .016, k) for a in (.5, 2.6, 4.7)]; bubut([(0, 0), (.9, .05), (1.2, .28), (1.17, .31), (.88, .1), (0, .06)], k, p + Vector((0, 0, -2.38)))
    _inti(2, 2, .36, (-3.0, 0, 2.28)); [bola(.36, (3.0 + x, y, z), _p(), seg=40) for x, y, z in ((-.42, -.18, 2.06), (.42, -.2, 2.06), (0, .46, 2.06), (0, .02, 2.6))]; _lab(); kamera((1.0, -11.6, 4.2), (0, 0, 2.2), 38); return dict(terang=.1)
def i10_isotop():
    """Tiga atom hidrogen: tanpa neutron, satu neutron, dan dua neutron."""
    k = kayu('dudukan', '#a8703f', '#6b4123', 1, 'X', .4, .3); g = mat('garis edar', '#7a86a0', .5)
    for i, n in enumerate((0, 1, 2)):
        x = (i - 1) * 4.0; _dudukan(x, 0, 1.3, k); c = (x, 0, 2.55); r = .33; [bola(r, Vector(c) + Vector(d), m, seg=40) for d, m in (((0, 0, 0) if n == 0 else (-.27, -.05, .05), _p()), ((.27, .05, .0), _n()), ((0, -.08, -.42), _n()))[:n + 1]]; rot = (1.2, .12, .2); _cincin(1.45, c, g, .016, rot); bola(.12, _pada(1.45, 4.3 + i * .5, c, rot), _e(), seg=24)
    _studio('#e4e9f3', '#c3cde0'); kamera((0, -12.4, 3.4), (0, 0, 2.05), 38); return dict(terang=.1)
def i10_kembang_api():
    """Kembang api merah, hijau, dan kuning di atas kota pada malam hari."""
    random.seed(6); m = mat('gedung', '#1a2036', .8)
    for i in range(26): x = -15 + 1.2 * i + random.uniform(-.2, .2); h = random.uniform(1.2, 4.2); kubus((1.0, 1.4, h), (x, 13 + random.uniform(-1, 1), h / 2), m, .02); [kubus((.12, .02, .16), (x - .3 + .2 * a, 12.2 - 1.05, .4 + .36 * b), pijar('jendela', '#ffd98a', 1.6), 0) for a in range(4) for b in range(int(h / .4)) if random.random() < .35]
    for x, z, r, w, n in ((-5.2, 7.6, 2.9, '#ff3b30', 130), (1.3, 8.7, 3.0, '#ffd23c', 150), (6.9, 6.9, 2.6, '#35e07a', 120), (3.7, 5.4, 1.4, '#4aa8ff', 60)):
        p = pijar('percik' + w, w, 1.9); q = pijar('ujung' + w, campur(w, '#ffffff', .3), 3.2)
        for i in range(n): c = 1 - 2 * (i + .5) / n; s = (1 - c * c) ** .5; a = i * 2.39996; u = Vector((s * cos(a), s * sin(a), c)); k = r * random.uniform(.82, 1.05); o = Vector((x, 12, z)); pipa([o + u * k * t + Vector((0, 0, -.32 * t * t * r * .4)) for t in (.45, .7, .88, 1)], .026, p, sisi=1, ujung=lambda t: .3 + t); bola(.055, o + u * k + Vector((0, 0, -.128 * r)), q, seg=8)
        titik((x, 9, z), 500, w, .5)
    kubus((60, 40, .1), (0, 4, -.05), mat('sungai', '#0d1730', .12, lapis=1, benjol=.25, frek=1.2, jarak=.04), 0); langit([(-1, '#05070f'), (0, '#1a2247'), (.4, '#0a0f26'), (1, '#04060f')], .7); kamera((0, -9, 2.4), (.4, 12, 5.5), 33); return dict(terang=.25)
WARNA_NYALA = ('#ff2f2f', '#ffc21a', '#b77bff', '#ff6a2a', '#35d08a')   # litium, natrium, kalium, kalsium, tembaga
def i10_nyala():
    """Lima nyala berwarna di atas pembakar, berjajar; tiap sel 10 × 20 satuan."""
    for i, w in enumerate(WARNA_NYALA):
        x = (i - 2) * 10; b = baja('pembakar', '#b8c0cd', .3); antara((x, 0, -9.4), (x, 0, -2.6), 1.0, b); antara((x, 0, -2.6), (x, 0, -1.9), 1.25, b); antara((x, 0, -9.9), (x, 0, -9.0), 3.0, mat('alas pembakar', '#3a4150', .5, lapis=.3), 1.6)
        for r, z, k, c, a in ((1.95, 9.0, 1.0, w, .72), (1.45, 6.6, 1.35, campur(w, '#ffffff', .18), .7), (.8, 3.6, 1.1, '#6fb8ff', .8)):
            m = bpy.data.materials.new('nyala'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(c); e.inputs[1].default_value = k; t = n.new('ShaderNodeBsdfTransparent'); f = n.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .35; q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = -a; q.inputs[2].default_value = a; l.new(f.outputs['Facing'], q.inputs[0]); s = n.new('ShaderNodeMixShader'); l.new(q.outputs[0], s.inputs[0]); l.new(t.outputs[0], s.inputs[1]); l.new(e.outputs[0], s.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(s.outputs[0], o.inputs[0])
            bubut([(0, -1.9)] + [(r * (sin(pi * u ** .62) ** .8) * (1 - .15 * u) + .02, -1.9 + z * u) for u in [j / 24 for j in range(1, 24)]] + [(0, -1.9 + z)], m, (x, 0, 0), seg=48).visible_shadow = False
        pipa([(x + 4.6, 0, -.6), (x + 1.8, 0, .2), (x + .7, 0, .5), (x, 0, .1), (x - .3, 0, .6), (x + .2, 0, .95), (x + .7, 0, .5)], .11, baja('kawat', '#d5dae3', .2))
    return _selesai(50, 0)
def i10_teater():
    """Panggung bundar dengan deret kursi melingkar; kursi dalam terisi lebih dulu."""
    k = kayu('lantai', '#c08a55', '#8f5f35', .7); silinder(7.6, .3, (0, 0, -.3), k, .05); bola(.62, (0, 0, .62), pijar('inti', '#ff6a4a', 2.2)); titik((0, 0, 1.8), 200, '#ff9a70', .4); d = mat('undak', '#dfe4ee', .7)
    for r, n, z, isi in ((1.9, 2, 0, 2), (3.7, 8, .38, 8), (5.7, 8, .76, 1)):
        bubut([(r - .75, 0), (r + .85, 0), (r + .85, z + .12), (r - .75, z + .12), (r - .75, 0)], d); _cincin(r, (0, 0, z + .14), mat('garis', '#7a86a0', .5), .03)
        for i in range(n): a = -pi / 2 + 2 * pi * (i + (.5 if n == 8 else 0)) / n + (.25 if r > 5 else 0); p = Vector((r * cos(a), r * sin(a), z + .12)); silinder(.34, .16, p, mat('bantal', '#7a86a0' if i >= isi else '#a8c0f0', .7), .05); i < isi and bola(.3, p + Vector((0, 0, .44)), _e(), seg=32)
    _studio('#e4e9f3', '#c3cde0'); kamera((0, -13.5, 9.0), (0, -.3, .3), 38); return dict(terang=.05)

# ---------- pelajaran 7 sampai 11 ----------
def i10_kipas():
    """Dua kipas: satu diam, satu berputar sehingga bilahnya menjadi piringan samar."""
    b, c = mat('badan kipas', '#eef1f6', .35, lapis=.5), mat('bilah', '#4a7fe0', .3, lapis=.5)
    for x, putar in ((-2.7, False), (2.7, True)):
        silinder(1.05, .2, (x, 0, 0), b, .06); antara((x, .2, .1), (x, .2, 2.7), .12, b); antara((x, .55, 2.9), (x, -.05, 2.9), .42, b); bola(.3, (x, -.18, 2.9), b, (1, .7, 1))
        if putar:
            for r, a in ((1.7, .20), (1.35, .16), (.95, .14)): antara((x, -.12, 2.9), (x, -.09, 2.9), r, mat(f'samar{r}', '#4a7fe0', .4, alfa=a)).visible_shadow = False
        else:
            for i in range(3): a = 2 * pi * i / 3 + .4; o = lembar(lambda u, v: (.25 + 1.45 * u, (v - .5) * (.35 + 1.0 * u) * (1 - .55 * u ** 6), .12 * (v - .5)), 16, 10, c, tebal=.03); o.rotation_euler = (pi / 2, -a, 0); o.location = (x, -.1, 2.9)
        for r in (1.85, 1.2, .6): o = _cincin(r, (x, -.4, 2.9), baja(), .022, (pi / 2, 0, 0))
        [antara((x + .3 * cos(a), -.42, 2.9 + .3 * sin(a)), (x + 1.85 * cos(a), -.38, 2.9 + 1.85 * sin(a)), .012, baja()) for a in [2 * pi * i / 28 for i in range(28)]]
    _lab(); kamera((.4, -12, 3.6), (0, 0, 2.4), 40); return dict(terang=.1)
def _kartu(x, y, simbol, massa, w, r=0, kosong=False):
    u = (1.35, 1.7, .05); kubus(u, (x, y, .03), mat('kartu kosong', '#f1e4c4', .9) if kosong else mat('kartu', '#fffaf0', .7), .05, (0, 0, r)); f = lambda dx, dy: (x + dx * cos(r) - dy * sin(r), y + dx * sin(r) + dy * cos(r), .062)
    if kosong: tulis('?', 1.0, f(0, 0), mat('tanya', '#c8372d', .6), (0, 0, r)); return
    kubus((1.35, .22, .012), f(0, .74), mat('pita' + w, w, .6), .005, (0, 0, r)); tulis(simbol, .72, f(0, .12), mat('tinta', '#24304f', .7), (0, 0, r)); tulis(massa, .3, f(0, -.55), mat('tinta', '#24304f', .7), (0, 0, r))
def i10_kartu_unsur():
    """Kartu unsur disusun di meja, satu tempat kosong ditandai."""
    K = (('Al', '27', '#7a4fc4'), ('Si', '28', '#37a06b'), ('P', '31', '#f0a02e')), (('Ga', '70', '#7a4fc4'), None, ('As', '75', '#f0a02e')), (('In', '115', '#7a4fc4'), ('Sn', '119', '#37a06b'), ('Sb', '122', '#f0a02e')); random.seed(4)
    for j, baris in enumerate(K):
        for i, k in enumerate(baris): x, y, r = (i - 1) * 1.62 - .7, 1.95 - j * 1.95, random.uniform(-.035, .035); _kartu(x, y, *(k or ('', '', '')), r, k is None)
    for x, y, s, m, w, r in ((3.6, 1.5, 'Cl', '35,5', '#d9493a', -.35), (4.5, -.2, 'Br', '80', '#d9493a', .2), (3.4, -1.6, 'I', '127', '#d9493a', -.12), (-4.6, 1.2, 'Mg', '24', '#2f62d9', .3), (-4.9, -1.0, 'Zn', '65', '#2f62d9', -.2)): _kartu(x, y, s, m, w, r)
    antara((5.2, 1.9, .1), (6.6, 3.0, .1), .07, kayu('pena', '#5d3a20', '#3d2413')); _meja_studio('#b98a5c', '#8a5f38'); kamera((.3, -9.4, 8.6), (-.1, -.15, 0), 42); return dict(terang=.05)
TABEL = {1: 'H' + ' ' * 16 + 'E', 2: 'LB' + ' ' * 10 + 'BCNOFN', 3: 'NM' + ' ' * 10 + 'ASPSCA'}
def i10_tabel():
    """Tabel periodik dari balok warna, dilihat menyerong."""
    W = {'l': '#4a7fe0', 't': '#7fa6ee', 's': '#37a06b', 'n': '#f0a02e', 'g': '#a77be0', 'f': '#5fc0c8'}; semi = {(2, 13), (3, 14), (4, 14), (4, 15), (5, 15), (5, 16), (6, 16)}
    def balok(x, y, w, t=.42): kubus((.52, .52, t), (x * .58 - 5.5, y, t / 2), mat('balok' + w, W[w], .45, lapis=.35), .05)
    for p in range(1, 8):
        for g in range(1, 19):
            if p == 1 and 1 < g < 18 or p in (2, 3) and 2 < g < 13: continue
            j = 'g' if g == 18 else 's' if (p, g) in semi else 'n' if (p == 1 or g > 13 and (p, g) not in semi and (g - p > 12 - (g > 16) * 1 or g == 17)) else 't' if 2 < g < 13 else 'l'
            balok(g, 2.6 - p * .58, j, .42 if j != 's' else .7)
    for q in (0, 1): [balok(g, -2.0 - q * .58, 'f') for g in range(3, 18)]
    _studio('#e4e9f3', '#c3cde0'); kamera((-2.2, -10.4, 7.6), (0, -.25, 0), 40); return dict(terang=.1)
def i10_bola_atom():
    """Lima bola logam alkali yang makin besar, berjajar di papan."""
    R = (128, 166, 203, 220, 244); W = ('#d9493a', '#f0a02e', '#8a5ad0', '#c8372d', '#4a7fe0'); x = -5.6; kubus((14, 2.8, .7), (0, 0, .35), kayu('papan', '#a8703f', '#6b4123'), .06)
    for r, w, s in zip(R, W, ('Li', 'Na', 'K', 'Rb', 'Cs')): q = r / 180; x += q; bola(q, (x, 0, .7 + q), mat('atom' + s, w, .28, lapis=.7), seg=64); tulis(s, .46, (x, -1.415, .36), mat('huruf', '#fffdf5', .6), tebal=.004); x += q + .22
    _studio('#e4e9f3', '#c3cde0'); kamera((-1.5, -13.6, 4.4), (.1, 0, 1.55), 37); return dict(terang=.1)
def i10_tarik():
    """Dua atom menarik satu tali; elektron di tengah bergeser ke atom yang lebih kuat."""
    bola(1.25, (-4.0, 0, 1.5), mat('hidrogen', '#dfe4ee', .3, lapis=.6), seg=64); bola(1.55, (3.9, 0, 1.75), mat('fluorin', '#5fc06a', .3, lapis=.6), seg=64); tali = mat('tali', '#d9b27a', .85, benjol=.6, frek=30); pipa([(-3.0, 0, 1.6), (-1, 0, 1.62), (1, 0, 1.66), (2.6, 0, 1.75)], .1, tali, sisi=6)
    [bola(.27, (1.1 + .62 * i, 0, 1.68), _e(), seg=36) for i in (0, 1)]; kubus((.06, 3.0, .02), (0, 0, .012), mat('garis tengah', '#d9493a', .7), 0); tulis('H', 1.0, (-4.15, -1.24, 1.55), mat('huruf gelap', '#24304f', .6), tebal=.01); tulis('F', 1.15, (3.68, -1.66, 1.8), mat('huruf terang', '#ffffff', .6), tebal=.01)
    _studio('#e4e9f3', '#c3cde0'); kamera((0, -13, 3.8), (0, 0, 1.45), 40); return dict(terang=.1)
