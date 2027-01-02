"""IPA 7 Kelas 7, Bumi dan Tata Surya: pemandangan pembuka, gambar cerita, dan benda untuk alatnya.
Peta permukaan Bumi dari NASA Blue Marble (domain publik); awannya, planet lain, dan semua benda di sini buatan program."""
import os
from kit import *
from adegan_fisika import pohon, cemara, rumah, lilin, buku
from adegan_gerak import KIRI, KANAN
from adegan_pembuka7 import TEGAK, TUNJUK, _tokoh, _grup, _helai

PETA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../materi/Kelas7/IPA/07 Bumi dan Tata Surya/sim/')

# ---------- planet ----------
def _arah_peta(n, l, balik=True):
    """Arah dari pusat bola; y dibalik supaya bujur timur ada di kanan bila dilihat dari luar."""
    k = n.new('ShaderNodeTexCoord'); v = n.new('ShaderNodeVectorMath'); v.operation = 'MULTIPLY'; v.inputs[1].default_value = (1, -1, 1); l.new(k.outputs['Object'], v.inputs[0]); return v.outputs[0]
def _peta(n, l, berkas, warna_=True):
    g = n.new('ShaderNodeTexEnvironment'); g.image = bpy.data.images.load(PETA + berkas, check_existing=True); g.interpolation = 'Cubic'
    if not warna_: g.image.colorspace_settings.name = 'Non-Color'
    l.new(_arah_peta(n, l), g.inputs[0]); return g
def _bahan_bumi():
    m, n, l, p = kit_dasar('bumi'); g = _peta(n, l, 'bumi.webp'); l.new(g.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .55; p.inputs['Specular IOR Level'].default_value = .35; return m
def _bahan_awan():
    m, n, l, p = kit_dasar('awan'); g = _peta(n, l, 'awan.webp'); p.inputs['Base Color'].default_value = (1, 1, 1, 1); p.inputs['Roughness'].default_value = .95; a = n.new('ShaderNodeSeparateColor'); l.new(g.outputs[0], a.inputs[0]); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = .85; l.new(a.outputs[0], q.inputs[0]); l.new(q.outputs[0], p.inputs['Alpha']); return m
def _satuan(n, l):
    """Letak di permukaan bola dibagi jari-jarinya, jadi coraknya sama untuk bola sebesar apa pun."""
    k = n.new('ShaderNodeTexCoord'); v = n.new('ShaderNodeVectorMath'); v.operation = 'NORMALIZE'; l.new(k.outputs['Object'], v.inputs[0]); return v.outputs[0]
def kit_dasar(nama):
    m = bpy.data.materials.new(nama); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def _udara(r, pos, kuat=1.2, w='#6fb4ff'):
    """Tepi kebiruan atmosfer, hanya di sisi yang disinari."""
    m, n, l, p = kit_dasar('udara'); f = n.new('ShaderNodeLayerWeight'); f.inputs[0].default_value = .28; q = n.new('ShaderNodeMath'); q.operation = 'POWER'; q.inputs[1].default_value = 2.2; l.new(f.outputs['Facing'], q.inputs[0]); s = n.new('ShaderNodeMath'); s.operation = 'MULTIPLY'; s.inputs[1].default_value = .55 * kuat; l.new(q.outputs[0], s.inputs[0]); l.new(s.outputs[0], p.inputs['Alpha']); p.inputs['Base Color'].default_value = warna(w); p.inputs['Roughness'].default_value = 1
    return bola(r * 1.018, pos, m, seg=96)
def _hadap(o, bujur, lintang=0, miring=0, dari=(0, -1, 0)):
    """Memutar bola peta supaya titik (bujur, lintang) menghadap arah `dari`; miring = putaran di bidang pandang."""
    a = Vector((cos(rad(lintang)) * cos(rad(bujur)), cos(rad(lintang)) * sin(rad(bujur)), sin(rad(lintang)))); u = Vector((0, 0, 1)); d = Vector(dari).normalized(); ka = u.cross(a).normalized(); at = a.cross(ka); kd = Vector((0, 0, 1)).cross(d).normalized(); ad = d.cross(kd)
    A = Matrix((a, ka, at)).transposed(); D = Matrix((d, kd, ad)).transposed(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Matrix.Rotation(rad(miring), 3, d) @ D @ A.transposed()).to_quaternion(); return o
def _bumi(r=1, pos=(0, 0, 0), bujur=115, lintang=5, miring=0, awan=True, udara=True, dari=(0, -1, 0)):
    a = [_hadap(bola(r, pos, _bahan_bumi(), seg=128), bujur, lintang, miring, dari)]
    if awan: a.append(_hadap(bola(r * 1.008, pos, _bahan_awan(), seg=128), bujur + 20, lintang, miring, dari))
    if udara: a.append(_udara(r, pos))
    return a
def _pita(nama, daftar, goyang=.05, skala=2.4, regang=(1, 1, 5), kasar=.75, halus=.35, bercak=None):
    """Awan berpita: warna menurut lintang, tepinya digoyang derau yang ditarik mendatar. bercak: (arah, rx, rz, warna)."""
    m, n, l, p = kit_dasar(nama); k = _satuan(n, l); s = n.new('ShaderNodeSeparateXYZ'); l.new(k, s.inputs[0])
    def derau(sk, rg, det, dist):
        mp = n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = rg; l.new(k, mp.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = sk; t.inputs['Detail'].default_value = det; t.inputs['Distortion'].default_value = dist; l.new(mp.outputs[0], t.inputs[0]); return t.outputs['Fac']
    def hitung(op, a, b):
        x = n.new('ShaderNodeMath'); x.operation = op
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: l.new(v, x.inputs[i])
        return x.outputs[0]
    a = hitung('MULTIPLY', hitung('SUBTRACT', derau(skala, regang, 8, 1.4), .5), goyang * 2); b = hitung('MULTIPLY', hitung('SUBTRACT', derau(skala * 4, (regang[0], regang[1], regang[2] * 1.6), 8, .8), .5), goyang * halus * 2)
    z = hitung('ADD', hitung('ADD', s.outputs['Z'], a), b); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -1; q.inputs[2].default_value = 1; l.new(z, q.inputs[0]); r = kit_jenjang(n, [((p_ + 1) / 2, w) for p_, w in daftar]); l.new(q.outputs[0], r.inputs[0]); keluar = r.outputs[0]
    if bercak:
        (bx, by, bz), rx, rz, w = bercak; kn = Vector((0, 0, 1)).cross(Vector((bx, by, bz))).normalized(); d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = kn; l.new(k, d.inputs[0])
        e = hitung('ADD', hitung('POWER', hitung('DIVIDE', d.outputs['Value'], rx), 2), hitung('POWER', hitung('DIVIDE', hitung('SUBTRACT', z, bz), rz), 2)); mr = n.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = .55; mr.inputs[2].default_value = 1.25; mr.inputs[3].default_value = 1; mr.inputs[4].default_value = 0; l.new(e, mr.inputs[0])
        dp = n.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'; dp.inputs[1].default_value = (bx, by, 0); l.new(k, dp.inputs[0]); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(hitung('MULTIPLY', mr.outputs[0], hitung('GREATER_THAN', dp.outputs['Value'], 0)), mx.inputs[0]); l.new(keluar, mx.inputs[6]); mx.inputs[7].default_value = warna(w); keluar = mx.outputs[2]
    l.new(keluar, p.inputs['Base Color']); p.inputs['Roughness'].default_value = kasar; p.inputs['Specular IOR Level'].default_value = .15; return m
from kit import _jenjang as kit_jenjang, _tekstur as kit_tekstur
def _berkawah(nama, a, b, c, r=1, kawah=5.5, topi=None):
    """Permukaan batu: warna dasar berbercak, kawah kecil, dan kutub es bila ada (topi = (batas, warna))."""
    m, n, l, p = kit_dasar(nama); t = kit_tekstur(n, l, 1.5 / r, 9, acak=False, distorsi=.6); r1 = kit_jenjang(n, [(.36, c), (.5, b), (.62, a)]); l.new(t.outputs['Fac'], r1.inputs[0]); keluar = r1.outputs[0]
    if topi:
        k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Object'], s.inputs[0]); t2 = kit_tekstur(n, l, 4 / r, 6, acak=False); x = n.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; x.inputs[1].default_value = .12 * r; l.new(t2.outputs['Fac'], x.inputs[0]); l.new(s.outputs['Z'], x.inputs[2]); mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = topi[0] * r + .055 * r; mr.inputs[2].default_value = topi[0] * r + .075 * r; l.new(x.outputs[0], mr.inputs[0]); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(mr.outputs[0], mx.inputs[0]); l.new(keluar, mx.inputs[6]); mx.inputs[7].default_value = warna(topi[1]); keluar = mx.outputs[2]
    l.new(keluar, p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95; b_ = None
    if kawah:
        for i, (sk, ku) in enumerate(((kawah, .55), (kawah * 2.6, .3))):
            v = kit_tekstur(n, l, sk / r, acak=False, jenis='ShaderNodeTexVoronoi'); rv = kit_jenjang(n, [(0, '#5a5a5a'), (.16, '#666666'), (.24, '#ffffff'), (.34, '#c4c4c4'), (.6, '#bcbcbc')]); l.new(v.outputs['Distance'], rv.inputs[0]); bn = n.new('ShaderNodeBump'); bn.inputs['Strength'].default_value = ku; bn.inputs['Distance'].default_value = .05 * r; l.new(rv.outputs[0], bn.inputs['Height'])
            if b_: l.new(b_.outputs[0], bn.inputs['Normal'])
            b_ = bn
        l.new(b_.outputs[0], p.inputs['Normal'])
    return m
JUPITER = [(-1, '#8f7f74'), (-.8, '#a89584'), (-.66, '#d9c8b0'), (-.55, '#b58d6b'), (-.47, '#e6d6bd'), (-.38, '#e9dcc6'), (-.33, '#b9835c'), (-.17, '#a86a45'), (-.12, '#efe3cf'), (.03, '#f3ead9'), (.09, '#c08a5f'), (.23, '#a5633d'), (.28, '#ecdcc2'), (.40, '#dcc4a3'), (.47, '#c09a75'), (.55, '#e2d0b4'), (.68, '#b7a188'), (1, '#8c7f78')]
SATURNUS = [(-1, '#a98f66'), (-.7, '#cdb184'), (-.45, '#e3cb9c'), (-.3, '#d2b27f'), (-.12, '#efdcb3'), (.05, '#f4e5c2'), (.2, '#dfc592'), (.4, '#e9d3a5'), (.62, '#c9ad7c'), (.85, '#b59a6c'), (1, '#9c8763')]
def _cincin(r, dalam, luar, daftar, m_alfa=.95, seg=160):
    """Cincin tipis; warna dan kerapatannya menurut jari-jari. daftar: [(0..1, warna, alfa)]."""
    v, f = [], []; k = 24
    for i in range(seg):
        a = 2 * pi * i / seg; v += [((dalam + (luar - dalam) * j / k) * r * cos(a), (dalam + (luar - dalam) * j / k) * r * sin(a), 0) for j in range(k + 1)]
    for i in range(seg):
        for j in range(k): a, b = i * (k + 1) + j, ((i + 1) % seg) * (k + 1) + j; f.append((a, b, b + 1, a + 1))
    m, n, l, p = kit_dasar('cincin'); tc = n.new('ShaderNodeTexCoord'); le = n.new('ShaderNodeVectorMath'); le.operation = 'LENGTH'; l.new(tc.outputs['Object'], le.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = dalam * r; q.inputs[2].default_value = luar * r; l.new(le.outputs['Value'], q.inputs[0]); c = kit_jenjang(n, [(a, w) for a, w, _ in daftar]); l.new(q.outputs[0], c.inputs[0]); l.new(c.outputs[0], p.inputs['Base Color'])
    al = kit_jenjang(n, [(a, '#%02x%02x%02x' % ((round(255 * o),) * 3)) for a, _, o in daftar]); l.new(q.outputs[0], al.inputs[0]); l.new(al.outputs[0], p.inputs['Alpha']); p.inputs['Roughness'].default_value = .9; return jala('cincin', v, f, m, halus=False)
CINCIN_SATURNUS = [(0, '#7d705c', .15), (.12, '#a8967a', .45), (.18, '#d9c7a2', .95), (.52, '#eadcbc', .98), (.62, '#cbb78f', .95), (.645, '#3a342b', .08), (.685, '#3a342b', .08), (.70, '#cdbb98', .9), (.93, '#bba985', .85), (.945, '#6e6450', .2), (.955, '#b3a27f', .7), (1, '#8d8068', .0)]
def _planet(i, r=1):
    """0 Matahari, 1 Merkurius, … 8 Neptunus, berpusat di (0, 0, 0)."""
    if i == 0:
        m = bpy.data.materials.new('surya'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); t = kit_tekstur(n, l, 7 / r, 8, acak=False, distorsi=.7); c = kit_jenjang(n, [(.3, '#ff6a00'), (.5, '#ff9d0a'), (.68, '#ffd23c')]); l.new(t.outputs['Fac'], c.inputs[0]); lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l.new(lw.outputs['Facing'], mx.inputs[0]); l.new(c.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = warna('#ff5a00'); e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = 1.05; l.new(mx.outputs[2], e.inputs[0]); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); return bola(r, m=m, seg=96)
    if i == 1: return bola(r, m=_berkawah('merkurius', '#b9ada0', '#8f857b', '#6d655f', r, 6.5), seg=96)
    if i == 2: return bola(r, m=_pita('venus', [(-1, '#c99f5e'), (-.5, '#e6c78b'), (-.15, '#f3dfae'), (.15, '#e3bd7a'), (.5, '#f0d9a4'), (1, '#c79a58')], .30, 1.6, (1, 1, 2.6)), seg=96)
    if i == 3: _bumi(r, bujur=118, lintang=8); return
    if i == 4: return bola(r, m=_berkawah('mars', '#dc8a55', '#b9572f', '#6b3a2a', r, 9, (.86, '#f6efe8')), seg=96)
    if i == 5: return bola(r, m=_pita('jupiter', JUPITER, .045, 2.6, (1, 1, 4.5), bercak=((.45, -.85, -.36), .24, .10, '#c4603c')), seg=128)
    if i == 6:
        with Kumpul() as g: bola(r, m=_pita('saturnus', SATURNUS, .018, 2.2, (1, 1, 6)), seg=128); _cincin(r, 1.24, 2.27, CINCIN_SATURNUS)
        return induk(g.isi, rot=(rad(20), rad(-14), 0))
    if i == 7:
        o = bola(r, m=_pita('uranus', [(-1, '#9fd8dc'), (0, '#a9e0e2'), (.6, '#c4eceb'), (1, '#dff6f3')], .02, 1.6), seg=96); o.rotation_euler = (rad(12), rad(-82), 0); return o   # sumbunya hampir rebah
    return bola(r, m=_pita('neptunus', [(-1, '#3a5fc0'), (-.45, '#4a78dc'), (-.36, '#3c63c8'), (-.1, '#5a8ae6'), (.25, '#4673d8'), (.34, '#6f9bef'), (.40, '#4a78dc'), (1, '#3e66c8')], .10, 1.8, (1, 1, 6)), seg=96)
def _angkasa(kuat=.05): langit([(-1, '#0b1124'), (1, '#18213f')], kuat)
def _cahaya_planet(): langit([(-1, '#5a6c9c'), (1, '#8ea2cf')], .32); matahari((.78, .62, -.32), 4.0, '#fff6e8', .6)
def ts7_planet():
    """Sembilan benda dalam kotak 6 x 6: Matahari, lalu delapan planet menurut urutannya. Ukurannya disamakan supaya terbaca."""
    for i in range(9): _grup(lambda: _planet(i, 1.18 if i == 6 else 2.35), (-24 + 6 * i, 14 * i, 0))
    _cahaya_planet(); kamera_datar(54, 0); return dict(tembus=True, terang=.1)
def ts7_deret():
    """Delapan planet dengan garis tengah yang sebanding; jaraknya tidak. 1 satuan = 1 garis tengah Bumi."""
    D = [.3825, .9489, 1, .5325, 11.209, 9.449, 4.007, 3.883]; X = [1.0, 2.35, 4.0, 5.45, 12.6, 28.9, 41.6, 47.0]
    for i, (d, x) in enumerate(zip(D, X)): _grup(lambda: _planet(i + 1, d / 2), (x - 25, 34 * i, 0))   # mundur bertahap supaya bayangannya tidak jatuh ke planet sebelahnya
    _cahaya_planet(); kamera_datar(50, 0); return dict(tembus=True, terang=.1)

# ---------- pembuka ----------
SUSUN = dict(miring=27, orbit=(2.75, 4.0, 5.4, 6.8, 10.3, 12.5, 14.6, 16.5), sudut=(-38, 158, -72, 28, 205, -22, 146, 40), jari=(.30, .40, .44, .36, 1.12, .80, .60, .58))   # jari-jari orbit, sudut, dan besar planet di ts7_susunan
def ts7_susunan():
    """Matahari di pusat, delapan orbit, sabuk asteroid, dan planetnya. Besar dan jaraknya tidak sesuai skala. 36 x 18 satuan."""
    o = pijar('orbit', '#6d8fd6', .75); _planet(0, 1.55)
    for r in SUSUN['orbit']: g = pipa([(r * cos(a), r * sin(a), 0) for a in [2 * pi * i / 160 for i in range(160)]], .035, o, True); g.visible_shadow = False
    for i, (r, a, b) in enumerate(zip(SUSUN['orbit'], SUSUN['sudut'], SUSUN['jari'])): _grup(lambda: _planet(i + 1, b), (r * cos(rad(a)), r * sin(rad(a)), 0))
    random.seed(7); m = [mat(f'asteroid{i}', w, .9, benjol=.5, frek=12, jarak=.01) for i, w in enumerate(('#9a8f82', '#7f766b', '#b3a693'))]
    for i in range(420): a = random.uniform(0, 2 * pi); r = 8.5 + random.gauss(0, .30); bola(random.uniform(.035, .10), (r * cos(a), r * sin(a), random.gauss(0, .07)), m[i % 3], (1.2, .9, .8), 10, (a, a, 0), .3)
    _cahaya_planet(); kamera_datar(36, SUSUN['miring']); return dict(tembus=True, terang=.05)
def ts7_orbit_musim():
    """Empat letak Bumi di orbitnya. Porosnya selalu condong ke kanan; sisi siang dan malamnya hasil cahaya Matahari di tengah. 36 x 20 satuan."""
    o = pijar('orbit', '#6d8fd6', .75); p = pijar('poros', '#ff5a2e', 1.0); g = pipa([(13 * cos(a), 13 * sin(a), 0) for a in [2 * pi * i / 160 for i in range(160)]], .05, o, True); g.visible_shadow = False
    for q in _planet(0, 1.5),: q.visible_shadow = False
    for a, b in ((180, 82), (270, 128), (0, 178), (90, 140)):   # sudut di orbit dan bujur yang menghadap kita
        c = (13 * cos(rad(a)), 13 * sin(rad(a)), 0); _bumi(2.25, c, b, 4, -23.4, awan=False); d = Vector((sin(rad(23.4)), 0, cos(rad(23.4)))); [antara(tuple(Vector(c) + d * s * 2.2), tuple(Vector(c) + d * s * 3.15), .075, p) for s in (-1, 1)]; bola(.17, tuple(Vector(c) + d * 3.2), p, seg=20)
    titik((0, 0, 0), 21000, '#fff3dc', 1.4); langit([(-1, '#7285b8'), (1, '#a8badf')], .42); kamera_datar(36, 30); return dict(tembus=True, terang=.05)
def _pohon_musim(x, y, daun=None, salju=None, s=1, benih=4):
    """Pohon bercabang yang sama di setiap musim; daunnya gumpalan di ujung ranting, atau salju di atas rantingnya."""
    random.seed(benih); k = mat('kulit pohon', '#6f4c33', .9, benjol=.6, frek=8, jarak=.03, ragam=.4); ujung = []
    def cabang(p, d, r, n):
        q = p + d; antara(tuple(p), tuple(q), r, k, r * .68); bola(r * .69, tuple(q), k, seg=14)
        if salju and n < 3 and abs(d.normalized().z) < .93: antara(tuple(p + Vector((0, 0, r * .8))), tuple(q + Vector((0, 0, r * .7))), r * .75, salju, r * .55)
        if n == 0: ujung.append(q); return
        for i in range(3 if n > 1 else 2): a = 2 * pi * (i + random.random() * .5) / 3; t = Vector((cos(a) * .82, sin(a) * .62, .55 + .35 * random.random())); cabang(q, (d.normalized() * .55 + t).normalized() * d.length * .70, r * .62, n - 1)
    cabang(Vector((x, y, -.2)), Vector((.05, 0, 1.55)) * s, .20 * s, 3)
    if daun: [bola(random.uniform(.42, .58) * s, tuple(u + Vector((0, 0, .08))), daun[i % len(daun)], (1, 1, .86), 22, goyang=.22, frek=2.6) for i, u in enumerate(ujung)]
    if salju: [bola(.13 * s, tuple(u), salju, (1.2, 1, .7), 12) for u in ujung]
def ts7_pohon_musim():
    """Lima kotak 10 x 6,2: musim dingin, semi, panas, gugur, dan daerah tropis. Rumah dan pohonnya sama, langitnya tembus."""
    w = mat('salju', '#f4f8ff', .75, sss=.3, benjol=.3, frek=4, jarak=.04); D = [(w, '#dfe9f6'), ('#8fbf5a', '#9cc58c'), ('#5d9f3c', '#6fa06c'), ('#c2a052', '#b98f5c'), ('#68ab42', '#5f9f78')]
    H = [None, [mat(f'mekar{i}', c, .85, benjol=.7, frek=7, jarak=.06, ragam=.4) for i, c in enumerate(('#f6b3cf', '#f9cfe0', '#ef9cc0'))], [mat(f'hijau{i}', c, .85, benjol=.7, frek=7, jarak=.06, ragam=.5) for i, c in enumerate(('#4f9440', '#5fa64a', '#438237'))], [mat(f'gugur{i}', c, .85, benjol=.7, frek=7, jarak=.06, ragam=.5) for i, c in enumerate(('#e07b2a', '#d3541f', '#ecab35'))]]
    for i, (t, bukit) in enumerate(D):
        x = -20 + 10 * i; m = t if i == 0 else mat(f'padang{i}', t, .95, benjol=.8, frek=9, jarak=.05, ragam=.45); lembar(lambda a, b: (x - 5 + 10 * a, -14 + 25 * b, .14 * noise.noise(Vector((a * 5 + i, b * 5, 2))) + .05 * noise.noise(Vector((a * 16, b * 12, i)))), 90, 60, m)
        lembar(lambda a, b: (x - 5 + 10 * a, 11.2, -.4 + b * (1.15 + .5 * sin(a * 5.2 + 1.7 * i) * sin(a * 2 + 1) + .22 * noise.noise(Vector((a * 7, i, 0))))), 60, 1, mat(f'bukit{i}', bukit, 1))
        with Kumpul() as g:
            if i < 4:
                rumah(0, 0, 0, dinding='#b5814f', atap='#6b4634'); [kubus((1.05, .02, .95), (dx, -2.31, 1.65), pijar('jendela', '#ffc05a', 1.6), 0) for dx in (-2, 1.7) if i == 0]
                if i == 0: [lembar(lambda a, b: (-3.5 + 7 * a, s * 2.75 * (1 - b), 3.02 + 1.74 * b + .26 * (sin(pi * min(1, max(0, a))) ** .16) * (.75 + .25 * b)), 40, 12, w, tebal=.0) for s in (-1, 1)]
            else: rumah(0, 0, 0, dinding='#f0dfc0', atap='#c25d3c')
        induk(g.isi, (x - 2.55, 1.6, .02), (0, 0, .22), .47)
        if i < 4: _pohon_musim(x + 2.75, .4, H[i], w if i == 0 else None, .78)
        else: random.seed(12); _kelapa(x + 2.2, 1.6, 0, 3.1, .55, .60); _kelapa(x + 3.9, 3.0, 0, 2.4, -.35, .52)
        random.seed(30 + i)
        if i in (1, 3): B = [mat(f'bunga{i}{j}', c, .8) for j, c in enumerate((('#ffffff', '#ffd23c', '#f08ab0'), ('#e07b2a', '#c94f1e', '#ecab35'))[i == 3])]; [bola(random.uniform(.05, .085), (x + random.uniform(-4.7, 4.7), random.uniform(-9, 3), .08), B[j % 3], (1, 1, .5), 8) for j in range(130)]
        if i in (1, 2, 4): rumput(x - 4.9, x + 4.9, -12, 5, 3400, mat(f'helai{i}', ('#7fb54c', '#4f9236', '#5ba03c')[(1, 2, 4).index(i)], .9, ragam=.5), (.10, .26), .0, .035)
    langit([(-1, '#b8c4ae'), (0, '#fdf0dc'), (.4, '#b9d8f4'), (1, '#7fb4ea')], .75); matahari((.35, .55, -.75), 3.1, '#fff0d6', 3); kamera_datar(50, 7, (0, 0, 2.05)); return dict(tembus=True, terang=.1)
def _bulan_fase(r, pos, cahaya, kuat=1.35, redup=.05):
    """Bulan berpeta NASA yang sisi terangnya ditentukan sendiri, jadi beberapa Bulan bisa berbeda fase dalam satu gambar. cahaya: arah dari Bulan ke Matahari."""
    m = bpy.data.materials.new('fase'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); g = _peta(n, l, 'bulan.webp'); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .03 * r; l.new(g.outputs[0], b.inputs['Height']); d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; d.inputs[1].default_value = Vector(cahaya).normalized(); l.new(b.outputs[0], d.inputs[0])
    q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs[1].default_value = -.03; q.inputs[2].default_value = .16; q.inputs[3].default_value = redup; q.inputs[4].default_value = kuat; l.new(d.outputs['Value'], q.inputs[0]); e = n.new('ShaderNodeEmission'); l.new(g.outputs[0], e.inputs[0]); l.new(q.outputs[0], e.inputs[1]); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); return _hadap(bola(r, pos, m, seg=96), 0)
def ts7_fase():
    """Bumi dilihat dari atas kutub utaranya, delapan letak Bulan, dan delapan Bulan seperti yang tampak dari Bumi. Matahari di kanan. 36 x 37,2 satuan."""
    x0 = -2.4; _bumi(2.2, (x0, 9, 0), 120, 89.9, awan=False); o = pijar('jalur', '#6d8fd6', .75); pipa([(x0 + 7 * cos(a), 0, 7 * sin(a)) for a in [2 * pi * i / 120 for i in range(120)]], .06, o, True)
    for i in range(8): a = 2 * pi * i / 8; _bulan_fase(1.15, (x0 + 7 * cos(a), -.5, 7 * sin(a)), (1, 0, 0), 1.35, .07); _bulan_fase(1.95, (x0 + 12.4 * cos(a), -.5, 12.4 * sin(a)), (sin(a), cos(a), 0), 1.35, .07)
    matahari((-1, .001, 0), 4.2, '#fff6e8', .6); langit([(-1, '#7285b8'), (1, '#a8badf')], .25); kamera_datar(36, 0); return dict(tembus=True, terang=.05)
def ts7_bayangan():
    """Gerhana Matahari (atas) dan gerhana Bulan (bawah) dilihat dari samping, Matahari di kanan. Besar dan jaraknya tidak sesuai skala.
    Cahayanya datang agak dari depan supaya noda bayangan di Indonesia tampak. 36 x 27 satuan."""
    A, B, t, c = 6.8, -6.7, .0507, Vector((1, -.5, 0)).normalized()   # t: tangen setengah lebar Matahari; c: arah ke Matahari
    kipas = lambda nama, w, P, y: tanpa_bayang(jala(nama, [(a, y, b) for a, b in P], [tuple(range(len(P)))], pijar(nama, w, 1), halus=False))
    with Kumpul() as g: [_grup(lambda: _planet(0, 5.2), (17.6, 0, z)) for z in (A, B)]
    tanpa_bayang(*g.isi)
    for x, z, r, x1 in ((3, A, .9, -11), (3, B, 2.6, -19)):
        d = (x - x1) * t; kipas('luar', '#33448c', [(x, z + r), (x1, z + r + d), (x1, z - r - d), (x, z - r)], 4); kipas('inti', '#03050c', [(x, z + r), (x1, z + r - d), (x1, z - r + d), (x, z - r)], 3.9)
    _bumi(2.6, (-11, 0, A), 57, 2); _bulan_fase(.9, (3, 14 * c.y / c.x, A), c, 1.35, .07); _bumi(2.6, (3, 0, B), 165, 2)
    m = _bulan_fase(.9, (-11, 0, B), (.7, -.7, 0), 1.5, .35).data.materials[0].node_tree; e = next(n for n in m.nodes if n.type == 'EMISSION'); w = m.nodes.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.blend_type = 'MULTIPLY'; w.inputs[0].default_value = 1; m.links.new(e.inputs[0].links[0].from_socket, w.inputs[6]); w.inputs[7].default_value = warna('#e8683a'); m.links.new(w.outputs[2], e.inputs[0])
    random.seed(12); b = pijar('bintang', '#dfe8ff', 1.2); [tanpa_bayang(bola(.025 + .05 * random.random() ** 4, (random.uniform(-18, 18), 9, random.uniform(-14, 14)), b, seg=8)) for _ in range(150)]
    matahari(-c, 12, '#fff6e8', 5.8); langit([(-1, '#7285b8'), (1, '#a8badf')], .10, ([(-1, '#121d47'), (1, '#1a2758')], 1)); kamera_datar(36, 0); return dict(terang=.05)
def ts7_purnama():
    """Sisi Bulan yang selalu menghadap Bumi, disinari penuh; utaranya di atas. Garis tengahnya 0,96 lebar gambar."""
    _bulan_fase(2.4, (0, 0, 0), (0, -1, 0), 1.3); kamera_datar(5, 0); return dict(tembus=True, terang=.05)
LEO = ((6.9, 3.0, 1.4), (9.7, -4.8, 2.0), (22.7, -5.5, 2.6), (22.8, -.4, 3.3), (31.2, .4, 2.1), (8.9, -8.4, 3.4), (3.2, -11.0, 3.9), (1.4, -8.8, 3.0), (6.6, -1.8, 3.5), (-3.0, 23.7, 2.0), (-29.1, 9.8, .4), (-27.7, -13.0, 1.2), (-30.3, -16.9, 1.6), (-13.1, 3.1, 3.9), (-13.5, -3.2, 4.7), (-13.1, -6.5, 4.0), (-8.6, 6.0, 4.3), (11.9, 5.7, 3.9), (22.6, 4.5, 4.0), (26.6, 8.9, 4.1))   # bintang terang di sekitar Leo: (derajat ke timur, derajat ke selatan, magnitudo), dari koordinat J2000
MARS = ((-15.29, -4.79, 1.1), (-11.42, -3.9, 1.0), (-7.71, -2.97, 1.0), (-4.17, -2.02, .9), (-.81, -1.07, .8), (2.36, -.14, .7), (5.3, .76, .6), (8.01, 1.59, .5), (10.46, 2.33, .4), (12.61, 2.97, .3), (14.42, 3.47, .2), (15.84, 3.81, 0), (16.83, 3.97, -.1), (17.32, 3.9, -.3), (17.25, 3.61, -.5), (16.58, 3.09, -.7), (15.32, 2.35, -.8), (13.49, 1.44, -1), (11.2, .44, -1.1), (8.65, -.55, -1.1), (6.05, -1.44, -1.1), (3.64, -2.14, -1), (1.63, -2.61, -.8), (.17, -2.84, -.7), (-.7, -2.84, -.5), (-.97, -2.62, -.3), (-.67, -2.23, -.1), (.14, -1.67, 0), (1.4, -.97, .1), (3.03, -.14, .3), (4.99, .8, .4), (7.22, 1.85, .5), (9.67, 3.0, .6), (12.32, 4.24, .7), (15.13, 5.56, .8), (18.09, 6.96, .9), (21.17, 8.44, 1), (24.36, 9.98, 1))   # letak Mars tiap 7 hari, 10 Oktober 2026 sampai 26 Juni 2027 (dihitung dengan pustaka ephem)
def _langit_malam(x0, z0, k, y=70, redup=420):
    """Bintang di bidang jauh, dilihat menghadap utara dari Jawa: timur di kanan, utara di bawah."""
    b = pijar('bintang leo', '#eaf0ff', 5); bm = bmesh.new(); T = lambda x, z, r: bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r, matrix=Matrix.Translation((x, y, z)))
    [T(x0 + k * a, z0 + k * c, .20 * 1.34 ** (1.6 - m)) for a, c, m in LEO]; random.seed(21)
    for _ in range(redup): T(x0 + random.uniform(-52, 52), z0 + random.uniform(-26, 30), .035 + .07 * random.random() ** 4)
    dari_bm('bintang', bm, b, (0, 0, 0), (0, 0, 0))
def ts7_mars():
    """Mars pada 38 malam digabung dalam satu langit. Lintasannya hasil hitungan, jadi putarannya sama dengan yang terlihat awal 2027."""
    k, x0, z0 = 1.42, -7.5, 25.5; _langit_malam(x0, z0, k); mm = [pijar(f'mars{i}', w, u) for i, (w, u) in enumerate((('#ff3a10', 1.5), ('#ff4a14', 2.3)))]
    for a, c, m in MARS: r = .27 + .15 * (1.1 - m); bola(r, (x0 + k * a, 69, z0 + k * c), mm[m < 0], seg=24)
    g = mat('bukit jauh', '#1b2748', 1, pijar=.05); g2 = mat('bukit dekat', '#131b33', 1, pijar=.02)
    lembar(lambda a, b: ((a - .5) * 170, 60, -4 + b * (6.2 + 5.5 * math.exp(-((a - .77) * 7) ** 2) + 2.4 * math.exp(-((a - .22) * 9) ** 2) + .9 * noise.noise(Vector((a * 16, 0, 3))))), 260, 1, g); lembar(lambda a, b: ((a - .5) * 140, 40, -4 + b * (4.6 + 1.4 * noise.noise(Vector((a * 9, 2, 0))) + .5 * noise.noise(Vector((a * 60, 5, 0))))), 500, 1, g2)
    lembar(lambda i, j: (-26 + 52 * i, -6 + 44 * j, .35 * noise.noise(Vector((i * 5, j * 5, 0))) - .15 + 1.1 * max(0, i - .55) * (1 - j)), 60, 50, mat('padang malam', '#24404a', .95, benjol=1, frek=6, jarak=.12, ragam=.6)); rumput(-15, 15, -5, 14, 26000, mat('helai malam', '#2f5a52', .9, ragam=.5, gelap='#1a3438'), (.10, .32), .05, .02)
    with Kumpul() as r: rumah(0, 0, 0, 5.6, 4, 2.6, '#b59a80', '#7d4a3c'); [kubus((1.05, .02, .95), (d, -2.1, 1.65), pijar('jendela', '#ffb648', 2.6), 0) for d in (-2, 1.7)]; [kubus(u, (d, -2.12, 1.65), mat('palang', '#4a3426', .7), 0) for d in (-2, 1.7) for u in ((.07, .03, .95), (1.05, .03, .07))]
    induk(r.isi, (8.6, 10, .2), (0, 0, -.35)); titik((7.2, 6.5, 1.6), 120, '#ffb765', .2); pohon(13.6, 12, 0, 2.2, '#2c5a44'); pohon(-14.5, 13, 0, 2.6, '#264f40')
    _tokoh(TUNJUK, -4.6, 1.2, 0, .05, .34, **KIRI); _tokoh({**TEGAK, 'tunduk': -.25}, -6.4, 1.6, 0, .05, .27, **KANAN)
    L = [(-1, '#16244d'), (0, '#3a4f8f'), (.10, '#25376f'), (.3, '#121d47'), (1, '#070c24')]; langit(L, .55, (L, 1.0)); matahari((.45, .75, -.5), 1.0, '#a9c0ff', 3); lampu((-7, -7, 5), 240, 3, '#9db9ff', (-4, 2, 1)); kamera((0, -11, 1.7), (0, 20, 8.1), 27); return dict(terang=.35)
def _semangka(r, pos):
    m, n, l, p = kit_dasar('semangka'); k = _satuan(n, l); s = n.new('ShaderNodeSeparateXYZ'); l.new(k, s.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'ARCTAN2'; l.new(s.outputs['X'], a.inputs[0]); l.new(s.outputs['Y'], a.inputs[1]); t = kit_tekstur(n, l, 6 / r, 6, acak=False, distorsi=1); x = n.new('ShaderNodeMath'); x.operation = 'MULTIPLY_ADD'; x.inputs[1].default_value = .55; l.new(t.outputs['Fac'], x.inputs[0]); l.new(a.outputs[0], x.inputs[2]); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = 11; l.new(x.outputs[0], q.inputs[0]); c = n.new('ShaderNodeMath'); c.operation = 'SINE'; l.new(q.outputs[0], c.inputs[0]); mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -1; l.new(c.outputs[0], mr.inputs[0])
    g = kit_jenjang(n, [(.30, '#3f7a35'), (.5, '#5f9f48'), (.62, '#a9cf7c')]); l.new(mr.outputs[0], g.inputs[0]); l.new(g.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .35; p.inputs['Coat Weight'].default_value = .5; bola(r, pos, m, (1, 1, .97), 96, rot=(.35, .3, .4)); pipa([(pos[0] - .05 * r, pos[1], pos[2] + r * .95), (pos[0] - .1 * r, pos[1], pos[2] + r * 1.15), (pos[0] + .12 * r, pos[1], pos[2] + r * 1.25)], .045 * r, mat('tangkai', '#7a8a4a', .8))
def _bola_voli(r, pos, rot=(.4, .5, .2)):
    """Enam sisi kubus yang digembungkan; tiap sisi tiga jalur, arahnya berselang-seling."""
    j = .013; q = sorted({round(x, 5) for x in [-1 + 2 * i / 30 for i in range(31)] + [g + d for g in (-1 / 3, 1 / 3) for d in (-j, j)] + [-1 + j, 1 - j]} - {round(g, 5) for g in (-1 / 3, 1 / 3)}); n = len(q); v, f, w = [], [], []
    for s in range(3):
        for t in (-1, 1):
            k = len(v)
            for y in q:
                for x in q: c = [0, 0, 0]; c[s] = t; c[(s + 1) % 3] = math.tan(x * pi / 4); c[(s + 2) % 3] = math.tan(y * pi / 4) * t; v.append(tuple(Vector(c).normalized() * r))
            for b_ in range(n - 1):
                for a_ in range(n - 1): i = k + b_ * n + a_; f.append((i, i + 1, i + n + 1, i + n)); x, y = (q[a_] + q[a_ + 1]) / 2, (q[b_] + q[b_ + 1]) / 2; w.append(3 if min(abs(abs(x) - 1 / 3), 1 - abs(x), 1 - abs(y)) < j else 0 if abs(x) < 1 / 3 else 1 if (x > 0) == (t > 0) else 2)
    o = jala('voli', v, f, mat('voli putih', '#f4f2ea', .5, lapis=.2), pos, rot, True, 0); [o.data.materials.append(m) for m in (mat('voli biru', '#2f62d9', .5, lapis=.2), mat('voli kuning', '#f2c02e', .5, lapis=.2), mat('jahitan voli', '#8f97a6', .8))]
    for m, i in zip(o.data.polygons, w): m.material_index = i
    return o
def _bola_tenis(r, pos, rot=(.5, .3, .8)):
    m = mat('tenis', '#c9dd3a', .95, benjol=.7, frek=90, jarak=.004); bola(r, pos, m, seg=96); g = pipa([(r * (.75 * cos(t) + .25 * cos(3 * t)), r * (.75 * sin(t) - .25 * sin(3 * t)), r * .8660254 * sin(2 * t)) for t in [2 * pi * i / 72 for i in range(72)]], r * .045, mat('garis tenis', '#f7f7ee', .9), True); g.location = pos; g.rotation_euler = rot
def ts7_kelereng():
    """Kelereng berpeta Bumi di lantai teras; di belakangnya bola pingpong 4 cm, bola tenis 6,7 cm, semangka 17 cm, dan bola voli 21 cm. 1 satuan = 10 cm."""
    for i in range(-14, 15):
        for j in range(-3, 9): kubus((1.97, 1.97, .1), (2 * i + (j % 2), 2 * j - 2, -.05), mat(f'ubin{(i * 7 + j * 3) % 3}', ('#d9b48f', '#d2aa84', '#dfbc99')[(i * 7 + j * 3) % 3], .42, lapis=.25, ragam=.12), .03)
    o = _hadap(bola(.078, (-.95, -4.55, .078), _bahan_bumi(), seg=96), 112, 4); o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1; o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .25
    k = mat('kapur', '#fbfaf5', .95, ragam=.5, gelap='#d9c3a8', frek=30); bubut([(.20, .001), (.225, .001), (.225, .004), (.20, .004), (.20, .001)], k, (-.95, -4.55, 0)); antara((-.52, -4.72, .05), (.12, -4.5, .05), .05, mat('batang kapur', '#fbfaf5', .95))
    bola(.20, (-1.80, -2.55, .20), mat('pingpong', '#f08a24', .45), seg=64); _bola_tenis(.335, (-.52, -1.5, .335)); _semangka(.85, (1.50, .5, .82)); _bola_voli(1.05, (4.05, 1.5, 1.05)); kubus((40, .3, 1.1), (0, 13.2, .5), mat('tembok', '#efe4d2', .95, benjol=.2, frek=8), .04); kubus((40, .5, .12), (0, 13.2, 1.1), mat('tembok atas', '#d8c4a6', .9), .03); kubus((160, 80, .1), (0, 54, -.1), mat('halaman', '#86b562', .95, ragam=.4), 0); _hutan7(((-13, 26, 3.4), (9, 30, 3.8), (20, 27, 3.2), (-24, 32, 4))); _siang7(); kamera((-.55, -6.55, .46), (.36, 1.5, .50), 30, 11, (-.95, -4.4, .1)); return dict(terang=.1)
def _hutan7(P): [pohon(x, y, 0, s) for x, y, s in P]
def _siang7(arah=(.5, .6, -.75), kuat=3.2, sinar=.7): langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], sinar); matahari(arah, kuat, '#ffe9c4', 2)
def _pisang(x, y, z=0, s=1, n=9):
    """Pohon pisang: batang semu dan daun lebar yang melengkung."""
    antara((x, y, z), (x + .05 * s, y, z + 1.7 * s), .15 * s, mat('batang pisang', '#9db06a', .7, ragam=.6, gelap='#6b6a3a'), .10 * s); d = mat('daun pisang', '#6fae3e', .5, ragam=.4, gelap='#4b8a2c')
    for i in range(n):
        a = 2 * pi * i / n + random.uniform(-.25, .25); L = s * random.uniform(1.4, 1.9); w = .24 * s; t = random.uniform(.9, 1.5); v = []
        for q in [k / 10 for k in range(11)]: r = L * q; h = z + 1.65 * s + L * (.75 * t * q - .95 * t * q * q); b = w * (sin(pi * min(1, q * .92 + .08)) ** .6); c = Vector((x + .05 * s + r * cos(a), y + r * sin(a), h)); v += [c + Vector((-sin(a) * b, cos(a) * b, -b * .25)), c + Vector((0, 0, .03)), c + Vector((sin(a) * b, -cos(a) * b, -b * .25))]
        jala('daun', v, [(3 * q + k, 3 * q + k + 1, 3 * q + k + 4, 3 * q + k + 3) for q in range(10) for k in range(2)], d)
def ts7_atap():
    """Di bawah atap seng teras: seng berlubang, dan batu hitam terbenam di tanah tepat di bawahnya. Kejadiannya di Kolang, 2020; rumahnya rekaan."""
    hx, hy = -.35, .75; za = lambda x: 2.72 + .085 * (x + 4); seng = mat('seng', '#b9bec4', .38, logam=.85, ragam=.55, gelap='#7f7468', frek=6); NX, NY = 150, 640; x0, x1, y0, y1 = -4.6, 4.2, -3.4, 5.2; v, f = [], []
    for j in range(NY + 1):
        for i in range(NX + 1):
            x, y = x0 + (x1 - x0) * i / NX, y0 + (y1 - y0) * j / NY; d = Vector((x - hx, y - hy, 0)); a = math.atan2(d.y, d.x); R = .24 + .07 * noise.noise(Vector((cos(a) * 2, sin(a) * 2, 3))) + .035 * noise.noise(Vector((cos(a) * 7, sin(a) * 7, 8))); q = max(0, 1 - (d.length - R) / .22); v.append((x, y, za(x) + .028 * sin(y * 2 * pi / .15) - .30 * q ** 2 * (d.length > R - .05)))
    for j in range(NY):
        for i in range(NX):
            x, y = x0 + (x1 - x0) * (i + .5) / NX, y0 + (y1 - y0) * (j + .5) / NY; d = Vector((x - hx, y - hy, 0)); a = math.atan2(d.y, d.x); R = .24 + .07 * noise.noise(Vector((cos(a) * 2, sin(a) * 2, 3))) + .035 * noise.noise(Vector((cos(a) * 7, sin(a) * 7, 8)))
            if d.length > R: k = j * (NX + 1) + i; f.append((k, k + 1, k + NX + 2, k + NX + 1))
    jala('seng', v, f, seng, sudut=0); k = kayu('balok', '#8f6a45', '#5d4129', 1, 'Y', .8, 0); [kubus((.09, y1 - y0 - .3, .13), (x, (y0 + y1) / 2, za(x) - .11), k, .01) for x in (-4.3, -2.2, 1.15, 3.1)]; [antara((x, y, 0), (x, y, za(x) - .1), .07, kayu('tiang', '#8a6541', '#553a24', 1, 'Z', .8, 0)) for x, y in ((-4.3, 4.6), (-4.3, .2), (3.1, 4.6))]
    tn = mat('tanah', '#c69d70', .95, benjol=.9, frek=5, jarak=.04, ragam=.5, gelap='#7d5c3e'); C = (hx + .04, hy + .1)
    def muka(i, j):
        x, y = -7 + 14 * i, -4 + 13 * j; r = math.hypot(x - C[0], y - C[1]); q = r / .30; z = -.13 * max(0, 1 - q * q) + .075 * math.exp(-((q - 1.12) * 3.2) ** 2) * (1 + .7 * noise.noise(Vector((x * 9, y * 9, 1)))); return (x, y, z + .02 * noise.noise(Vector((x * 2, y * 2, 4))))
    lembar(muka, 420, 390, tn); bola(.135, (C[0], C[1], -.015), mat('batu hitam', '#1c1a1b', .45, benjol=1, frek=16, jarak=.02, ragam=.5, gelap='#0b0a0b', lapis=.25), (1.12, .95, .85), 64, goyang=.28, frek=2.2)
    random.seed(9); g = mat('gumpal', '#96714d', .95, benjol=.6, frek=20, jarak=.01); [bola(random.uniform(.012, .04), (C[0] + r * cos(a), C[1] + r * sin(a), .012), g, (1, 1, .7), 14, goyang=.3) for r, a in [(random.uniform(.38, 1.0), random.uniform(0, 2 * pi)) for _ in range(46)]]
    for x, y, w, r in ((-.95, .35, .16, .4), (.42, .28, .12, 1.7), (.25, 1.35, .10, 2.6)): lembar(lambda i, j: ((i - .5) * w * 1.6, (j - .5) * w, .02 + .018 * sin(j * 14) + .05 * i * i), 14, 14, seng, (x, y, .01), (0, .1, r))
    c = bubut([(.20, 0), (.30, 3.02)], None, (hx + .02, hy + .05, .01), tutup=False); m = bpy.data.materials.new('sinar'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna('#fff3d6'); e.inputs[1].default_value = .9; t = n.new('ShaderNodeBsdfTransparent'); lw = n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; iv = n.new('ShaderNodeMapRange'); iv.inputs[1].default_value = .1; iv.inputs[2].default_value = .95; iv.inputs[3].default_value = .030; iv.inputs[4].default_value = 0; l.new(lw.outputs['Facing'], iv.inputs[0]); x = n.new('ShaderNodeMixShader'); l.new(iv.outputs[0], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[0], o.inputs[0]); c.data.materials.append(m); c.visible_shadow = False
    w = [kayu(f'papan{i}', *q, 1, 'Y', .8, 0) for i, q in enumerate((('#a27a4f', '#6d4c30'), ('#94704a', '#604229')))]; [kubus((.06, 8.4, .23), (3.35, 1.4, .13 + .24 * i), w[i % 2], .012) for i in range(14)]; kubus((.05, .95, 2.0), (3.31, 1.5, 1.0), kayu('daun pintu', '#5f8f86', '#456b64', 1, 'Z', .7, 0), .02)
    b = kayu('bangku', '#b98a57', '#80593a', 1, 'Y', .6, .1); kubus((.42, 1.7, .06), (2.7, 3.3, .46), b, .01); [kubus((.36, .06, .44), (2.7, 3.3 + d, .22), b, .01) for d in (-.7, .7)]; wadah(.17, .30, .012, mat('ember', '#2f7fd0', .45, lapis=.3), (1.9, 2.4, 0), bibir=.02)
    random.seed(3); [_pisang(x, y, 0, q) for x, y, q in ((-3.0, 8.4, 1.5), (-5.8, 7.4, 1.4), (.9, 10.5, 1.7), (-1.0, 13, 1.7))]; [pohon(x, y, 0, q) for x, y, q in ((4.5, 17, 2.8), (-9, 16, 3), (-3, 20, 3.2))]; kubus((90, 60, .1), (0, 36, -.12), mat('rumput jauh', '#86b562', .95, ragam=.4), 0); [antara((x, 6.6, 0), (x, 6.6, .95 + .06 * sin(x * 9)), .035, kayu('pagar', '#c9ad76', '#957a48', 1, 'Z', .8, 0)) for x in [-7 + .16 * i for i in range(66)]]
    langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .85); matahari((.02, .02, -1), 5.2, '#fff0d4', .6); lampu((-2.6, -4, 2.2), 260, 2.5, '#ffeed8', (0, 1, .4)); lampu((-.3, .7, .5), 26, 1.2, '#ffe9c8', (-.3, .8, 2.9)); kamera((-.72, -2.35, 1.18), (-.30, .75, 1.30), 17); return dict(terang=.45)

# ---------- pembuka: panggilan video ----------
SAPA = {**TEGAK, 'siku': ((.1, 1.05), (.95, 1.75)), 'tangan': ((.3, .3), (1.15, 2.75)), 'tunduk': .02}
def _laut7(warna_='#2f8fb5', y0=0, y1=300, z=0, ombak=.05, lebar=400):
    m = mat('laut', warna_, .12, lapis=.6, ior=1.33); return lembar(lambda a, b: ((a - .5) * (lebar * (.12 + .88 * b)), y0 + (y1 - y0) * b ** 2.6, z + ombak * (noise.noise(Vector(((a - .5) * lebar * (.12 + .88 * b) * .9, (y0 + (y1 - y0) * b ** 2.6) * 2.4, 1))) + .5 * noise.noise(Vector(((a - .5) * lebar * (.12 + .88 * b) * 2.6, (y0 + (y1 - y0) * b ** 2.6) * 5, 4)))) * max(.15, 1 - b)), 260, 300, m)
def _kelapa(x, y, z=0, t=6, doyong=.9, s=1, m=None, n=15):
    """Pohon kelapa: batang melengkung beruas dan pelepah menyirip."""
    b = m or mat('batang kelapa', '#9b8566', .9, benjol=.8, frek=16, jarak=.03, ragam=.5); P = [(x + doyong * q ** 1.6, y, z + t * q) for q in [i / 10 for i in range(11)]]; pipa(P, .13 * s, b, isi=True); K = Vector(P[-1]); d = m or mat('daun kelapa', '#5f9a3c', .55, ragam=.5, gelap='#3f7a2b')
    for i in range(n):
        a = 2 * pi * i / n + random.uniform(-.2, .2); L = s * random.uniform(1.9, 2.5); t_ = random.uniform(.1, 1.0); R = lambda q: K + Vector((L * q * cos(a), L * q * sin(a), L * (.8 * t_ * q - .95 * q * q))); v, f = [], []; k = Vector((-sin(a), cos(a), 0))
        for j in range(26):
            q = (j + 1) / 27; p = R(q); g = (R(q + .02) - p).normalized(); w = .55 * s * sin(pi * (q * .93 + .05)) ** .7
            for u in (-1, 1): i0 = len(v); e = k * u * w + g * w * .55 + Vector((0, 0, -w * .35)); v += [p - g * .035 * s, p + g * .035 * s, p + e * .6 + g * .02 * s, p + e]; f += [(i0, i0 + 1, i0 + 2, i0 + 3)]
        jala('pelepah', v, f, d, halus=False); pipa([R(j / 8) for j in range(9)], .018 * s, d)
    if not m: [bola(.13 * s, K + Vector((.2 * cos(a), .2 * sin(a), -.12)) * s, mat('kelapa', '#8fa04a', .5), seg=20) for a in (0, 1.4, 2.9, 4.4)]
def ts7_layar():
    """Isi layar laptop: sepupu di Banda Aceh pada sore yang masih terang. Hasilnya dipakai oleh ts7_panggilan."""
    _laut7('#2d93b8', 3, 300); lembar(lambda a, b: ((a - .5) * 40, -6 + 11 * b, .10 - .30 * max(0, b - .55) + .03 * noise.noise(Vector((a * 30, b * 9, 2)))), 120, 60, mat('pasir', '#ecd3a2', .95, benjol=.4, frek=14, jarak=.02)); [_kelapa(x, y, 0, t, d) for x, y, t, d in ((-3.1, 1.6, 4.6, .9), (3.6, 3.0, 5.4, -1.1), (-5.6, 3.4, 5.6, .6))]
    h = mat('bukit jauh', '#6f9f8e', 1); lembar(lambda a, b: (-90 + a * 75, 120, b * (3 + 10 * sin(pi * a) ** 1.2 + 2 * noise.noise(Vector((a * 9, 0, 3))))), 80, 1, h)
    _tokoh(SAPA, -.12, -2.2, -pi / 2 + .5, .1, .33, baju='#e0572f', celana='#33415c', kulit='#b97d54'); langit([(-1, '#d9cfa8'), (0, '#fbf0d8'), (.14, '#9fd6f8'), (.5, '#3f97e6'), (1, '#2b7fd6')], .95); matahari((.62, .45, -.62), 4.2, '#ffe2ae', 2); kamera((0, -5.05, 1.72), (.02, 1, 1.66), 34); return dict(terang=.15)
def ts7_layar_sini():
    """Sudut kecil di layar yang sama: anak di Jayapura, mukanya hanya diterangi layar."""
    kubus((30, .2, 20), (0, 2.2, 4), mat('dinding', '#53647c', .95), 0); _tokoh({**TEGAK, 'tunduk': .1}, 0, 0, -pi / 2 - .3, .1, .33, baju='#2f6fd0', kulit='#7a4a30', rambut='#17110e', kuncir=True); langit([(-1, '#0a1228'), (1, '#1a2850')], .5); lampu((.1, -2.6, 1.5), 36, .8, '#cfe6ff', (0, 0, 1.6)); lampu((2.5, -.5, 3), 14, 1, '#ffb76a', (0, 0, 1.5)); kamera((0, -3.6, 1.85), (.02, 1, 1.52), 50); return dict(terang=.2)
def _gambar_layar(berkas, kuat=1.6):
    m = bpy.data.materials.new('layar'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); k = n.new('ShaderNodeTexCoord'); g = n.new('ShaderNodeTexImage'); g.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../aset/gambar', berkas), check_existing=True); g.extension = 'EXTEND'; l.new(k.outputs['Generated'], g.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = kuat; l.new(g.outputs[0], e.inputs[0]); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); return m
def _lampu_meja(pos, w='#d9483b'):
    x, y, z = pos; m = mat('lampu meja', w, .35, lapis=.6); k = mat('tangkai', '#c9ced8', .25, logam=1); silinder(.42, .09, (x, y, z), m, .03); P = ((x, y, z + .08), (x + .28, y, z + 1.0), (x - .22, y - .1, z + 1.75)); [antara(P[i], P[i + 1], .035, k) for i in (0, 1)]; [bola(.075, q, m, seg=24) for q in P[1:]]
    K = induk([bubut([(.09, .14), (.12, .12), (.40, -.30), (.385, -.30), (.105, .10), (.08, .12)], m), bola(.12, (0, 0, -.12), pijar('bohlam', '#ffdf9e', 16), seg=24)], (x - .30, y - .12, z + 1.70), (.25, .45, 0)); titik((x - .42, y - .22, z + 1.42), 26, '#ffc67a', .10); return K
def _laptop(pos, rot=0, layar_=None, sudut_=None, buka=1.92):
    with Kumpul() as g:
        a = mat('badan laptop', '#aeb4bf', .32, logam=.75); h = mat('tombol', '#23262f', .55); kubus((3.3, 2.25, .10), (0, 0, .05), a, .04); kubus((2.86, 1.02, .02), (0, .32, .098), mat('sumur', '#8b919d', .5, logam=.4), .008); [kubus((.182, .172, .03), (-1.31 + .2015 * i + (.05 * (j % 2)), .73 - .2 * j, .112), h, .012) for j in range(4) for i in range(13 + (j % 2 == 0))]; kubus((1.1, .172, .03), (-.1, -.07, .112), h, .012); kubus((.98, .60, .012), (0, -.72, .1), mat('bantalan', '#9aa0ac', .4, logam=.6), .006)
        with Kumpul() as t: kubus((3.3, 2.1, .07), (0, 1.05, -.035), a, .035); kubus((3.18, 1.98, .012), (0, 1.06, .002), mat('bingkai layar', '#0e1016', .3, lapis=.5), .006); lembar(lambda i, j: ((i - .5) * 3.0, .15 + j * 1.8, .012), 1, 1, layar_ or pijar('layar', '#9fd0ff', 1)); sudut_ and (lembar(lambda i, j: (.78 + i * .66, .21 + j * .43, .014), 1, 1, mat('tepi kecil', '#ffffff', .6, pijar=.6)), lembar(lambda i, j: (.79 + i * .64, .22 + j * .41, .016), 1, 1, sudut_))
        induk(t.isi, (0, 1.12, .10), (buka, 0, 0))
    return induk(g.isi, pos, (0, 0, rot))
def _jam_dinding(pos, r, jam, menit, w='#e08a1e'):
    x, y, z = pos; cakram_ = lambda r_, t, m, dy=0: silinder(r_, t, (x, y + dy, z), m, .01, (pi / 2, 0, 0)); cakram_(r, .12, mat('tepi jam', w, .4, lapis=.5)); cakram_(r * .88, .02, mat('muka jam', '#fdfaf1', .6), -.12); h = mat('jarum', '#22262f', .5); T = lambda s, d: (x + s * sin(d), y - .15, z + s * cos(d))
    for i in range(12): d = 2 * pi * i / 12; antara(T(r * (.70 if i % 3 else .64), d), T(r * .78, d), r * .018 * (1 if i % 3 else 1.7), h, tumpul=.001)
    for d, s, b in ((2 * pi * (jam % 12 + menit / 60) / 12, .44, .035), (2 * pi * menit / 60, .64, .024)): antara(T(-r * .1, d), T(r * s, d), r * b, h, tumpul=.001)
    bola(r * .06, (x, y - .16, z), mat('poros', w, .4), seg=20)
def ts7_panggilan():
    """Kamar di Jayapura pukul 18.30 WIT: di luar sudah gelap, tetapi di layar laptop Banda Aceh masih terang."""
    k = kayu('meja', '#a9713f', '#6b4123', .8, 'X', .4, .3); kubus((12, 3.6, .16), (0, .1, -.08), k, .03); d = mat('dinding', '#8fa3b5', .95, benjol=.08, frek=14); y = 3.2; x0, x1, z0, z1 = -4.9, -.55, 1.0, 4.35
    for u, p in (((x0 + 12, .2, 12), ((x0 - 12) / 2, y, 3)), ((12 - x1, .2, 12), ((12 + x1) / 2, y, 3)), ((x1 - x0, .2, z0 + 3), ((x0 + x1) / 2, y, (z0 - 3) / 2)), ((x1 - x0, .2, 6), ((x0 + x1) / 2, y, z1 + 3))): kubus(u, p, d, 0)
    q = mat('kusen', '#efe7d8', .6); [kubus((.14, .36, z1 - z0 + .28), (x, y - .06, (z0 + z1) / 2), q, .02) for x in (x0, x1)]; [kubus((x1 - x0 + .14, .36, .14), ((x0 + x1) / 2, y - .06, z), q, .02) for z in (z0, z1)]; kubus((.07, .1, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), q, .01); kubus((x1 - x0, .1, .07), ((x0 + x1) / 2, y, z0 + 1.9), q, .01)
    # teluk dan perbukitan berlampu di luar jendela
    g = mat('bukit malam', '#0d1830', 1); random.seed(6)
    for yy, a, b, w in ((120, 5, 9, 2), (90, 1.5, 6, 5)):
        T = lambda x: a + b * (.5 + .5 * sin(x * .045 + w)) + 1.6 * noise.noise(Vector((x * .08, w, 0))); lembar(lambda i, j: (-150 + 260 * i, yy, -6 + (T(-150 + 260 * i) + 6) * j), 200, 1, g)
        for _ in range(95): x = random.uniform(-110, 40); bola(random.uniform(.10, .20), (x, yy - .5, -3.4 + (T(x) + 2) * random.random() ** 1.7), pijar('lampu kota', random.choice(('#ffd28a', '#fff0c8', '#ffb35c')), 9), seg=8)
    lembar(lambda i, j: (-150 + 260 * i, 12 + 80 * j, -4), 1, 1, mat('teluk', '#0b1a38', .18, lapis=.8)); L = [(-1, '#0a1228'), (0, '#3a4a80'), (.10, '#24356a'), (.4, '#101d48'), (1, '#070c22')]; langit(L, .55, (L, 1.0)); bintang(500, 300, .42, 4)
    _laptop((.35, .15, 0), -.08, _gambar_layar('ts7-layar.webp', 1.05), _gambar_layar('ts7-layar-sini.webp', 1.2)); _jam_dinding((2.75, 3.06, 3.08), .5, 18, 30); _lampu_meja((3.05, 1.35, 0))
    m = mat('cangkir', '#e0572f', .35, lapis=.6); wadah(.26, .5, .03, m, (-1.75, -.35, 0), bibir=.02); pipa([(-2.0, -.35, .40), (-2.2, -.35, .38), (-2.24, -.35, .25), (-2.18, -.35, .13), (-2.0, -.35, .10)], .035, m); silinder(.225, .02, (-1.75, -.35, .42), mat('teh', '#8a4a1e', .1, lapis=.6), .004)
    buku((-3.05, .55, 0), (1.35, .95, .20), '#2f7d73', .18); buku((-3.0, .57, .20), (1.2, .85, .16), '#c7502e', -.12)
    lampu((2.4, -3.4, 5.6), 90, 2.2, '#ffc98a', (0, .8, .6)); lampu((-5, -4, 5), 60, 4, '#9db6ff', (0, .5, .6)); kamera((-.35, -5.75, 2.35), (.0, 1.4, 1.45), 31); return dict(terang=.45)

# ---------- pembuka: salju di bulan Juli ----------
def _cemara_salju(x, y, z=0, t=5, salju=True):
    """Cemara bertingkat; dahan bawahnya lebar dan bertumpuk salju."""
    d = mat('cemara salju', '#2f5a44', .9, benjol=1, frek=6, jarak=.15, ragam=.6); w = mat('salju dahan', '#f4f8ff', .7, sss=.25, benjol=.3, frek=5, jarak=.05); antara((x, y, z), (x, y, z + t * .3), t * .035, mat('batang', '#6a4a33', .9)); n = 6
    for i in range(n):
        q = i / (n - 1); r = t * .27 * (1 - q * .80); h = t * (.30 - .13 * q); z0 = z + t * .12 + q * t * .66; a0 = random.random() * 6; P = [Vector((x + r * (1 + .13 * sin(7 * a + a0) + .05 * sin(13 * a)) * cos(a), y + r * (1 + .13 * sin(7 * a + a0) + .05 * sin(13 * a)) * sin(a), z0 - .06 * t * (.5 + .5 * sin(7 * a + a0)))) for a in [2 * pi * k / 42 for k in range(42)]]; U = Vector((x, y, z0 + h)); v = P + [U.lerp(p, .5) + Vector((0, 0, -.02 * t)) for p in P] + [U]; f = [(k, (k + 1) % 42, 42 + (k + 1) % 42, 42 + k) for k in range(42)] + [(42 + k, 42 + (k + 1) % 42, 84) for k in range(42)]; jala('dahan', v, f, d, sudut=0)
        if salju: S = [U.lerp(p, .93) + Vector((0, 0, .045 * t)) for p in P]; M = [U.lerp(p, .5) + Vector((0, 0, .055 * t)) for p in P]; jala('salju', S + M + [U + Vector((0, 0, .03 * t))], f, w, sudut=0)
def ts7_salju():
    """Pondok kayu bersalju di belahan Bumi selatan; papan namanya bertuliskan JULI."""
    w = mat('salju', '#f3f7ff', .75, sss=.3, benjol=.35, frek=3, jarak=.05); muka = lambda x, y: .22 * noise.noise(Vector((x * .22, y * .22, 1))) + .06 * noise.noise(Vector((x * .9, y * .9, 5))) + .018 * max(0, y - 6) ** 1.35; lembar(lambda a, b: (-30 + 60 * a, -8 + 60 * b, muka(-30 + 60 * a, -8 + 60 * b)), 260, 260, w)
    # pondok batang kayu
    X, Y, l, d, t = 2.6, 4.6, 4.6, 3.6, 2.5; lembar(lambda i, j: (X - 3.1 + 6.2 * i, Y - 2.6 + 1.2 * j, -.1 + .30 * sin(pi * min(1, j * 1.02)) ** .5 * sin(pi * i) ** .25 + .05 * noise.noise(Vector((i * 9, j * 3, 1)))), 80, 20, w); b = [kayu(f'gelondong{i}', *q, 1, 'X', .7, 0) for i, q in enumerate((('#b27a48', '#6f4728'), ('#a56f40', '#633f23')))]
    for i in range(10):
        z = .16 + i * .25
        for y in (Y - d / 2, Y + d / 2): antara((X - l / 2 - .28, y, z), (X + l / 2 + .28, y, z), .135, b[i % 2], tumpul=.02)
        for x in (X - l / 2, X + l / 2): antara((x, Y - d / 2 - .28, z + .12), (x, Y + d / 2 + .28, z + .12), .135, kayu('gelondong y', '#a56f40', '#633f23', 1, 'Y', .7, 0), tumpul=.02)
    for s in (-1, 1): jala('puncak', [(X + s * l / 2, Y - d / 2 - .1, t + .1), (X + s * l / 2, Y + d / 2 + .1, t + .1), (X + s * l / 2, Y, t + 1.75)], [(0, 1, 2)], kayu('papan puncak', '#a56f40', '#633f23', 1, 'Y', .7, 0), halus=False)
    A = lambda u, v, h: (X - l / 2 - .6 + u * (l + 1.2), Y - (d / 2 + .75) * v, t + 1.82 - 1.98 * abs(v) ** 1.0 + h)
    for sg in (-1, 1): lembar(lambda u, v: A(u, sg * v, 0), 2, 2, kayu('atap', '#7b5235', '#4c301d', 1, 'X', .8, 0), tebal=.10); lembar(lambda u, v: A(u, sg * v * 1.02, .06 + .34 * (sin(pi * min(1, max(0, u * 1.0))) ** .18) * (1 - .15 * v) * (1 if v < .97 else .25) + .05 * noise.noise(Vector((u * 9, v * 5, sg)))), 90, 40, w, tebal=.10)
    k = kayu('kusen', '#e8d3ac', '#b89a6a', 1, 'Z', .6, 0); y = Y - d / 2 - .16
    for x in (X - 1.35, X + 1.35): kubus((.95, .10, .95), (x, y, 1.45), k, .02); kubus((.80, .10, .80), (x, y - .03, 1.45), pijar('jendela hangat', '#ffb54d', 3.4), 0); [kubus(u, (x, y - .09, 1.45), k, .005) for u in ((.05, .03, .8), (.8, .03, .05))]; kubus((1.1, .26, .12), (x, y - .10, .97), w, .05)
    kubus((.98, .1, 1.95), (X, y, 1.0), kayu('pintu', '#7f4f2e', '#4f2f1a', 1, 'Z', .5, .2), .02); bola(.05, (X + .36, y - .08, 1.0), mat('kuningan', '#e2b355', .25, logam=1), seg=16)
    kubus((.75, .75, 2.2), (X + 1.25, Y + .55, 4.0), mat('bata', '#9d5b45', .9, benjol=.6, frek=8, jarak=.03, ragam=.5), .03); kubus((.95, .95, .2), (X + 1.25, Y + .55, 5.2), w, .09)
    # papan nama bulan
    q = kayu('papan', '#c98f55', '#865a31', 1, 'X', .6, .1); q2 = kayu('tiang', '#8a5f3b', '#59391f', 1, 'Z', .7, 0); px, py = -2.75, .55; [antara((px + dx, py, -.1), (px + dx, py, 1.75), .075, q2) for dx in (-.85, .85)]; kubus((2.3, .10, .95), (px, py - .06, 1.22), q, .04); kubus((2.42, .30, .15), (px, py - .05, 1.76), w, .07); teks('JULI', .66, (px, py - .125, 1.20), mat('cat', '#fffaf0', .6), tebal=.012)
    # orang-orangan salju
    sx, sy = -.55, 1.55; [bola(r, (sx, sy, z), w, seg=48, goyang=.04) for r, z in ((.52, .45), (.38, 1.12), (.27, 1.62))]; h = mat('arang', '#1d1f26', .7); [bola(.032, (sx + a, sy - .25, 1.68), h, seg=12) for a in (-.09, .09)]; antara((sx, sy - .25, 1.61), (sx + .02, sy - .58, 1.58), .045, mat('wortel', '#f08a24', .6), .006); [bola(.035, (sx, sy - .38 + .0 * i, 1.02 + .16 * i), h, seg=12) for i in range(2)]; pipa([(sx + .30 * cos(a), sy + .30 * sin(a), 1.40) for a in [2 * pi * i / 20 for i in range(20)]], .065, mat('syal', '#d9372e', .9, benjol=.5, frek=30, jarak=.01), True); kubus((.13, .06, .42), (sx + .14, sy - .32, 1.18), mat('syal', '#d9372e', .9), .02, (0, .15, 0)); [antara((sx + g * .33, sy, 1.18), (sx + g * .82, sy - .05, 1.42), .022, q2, .012) for g in (-1, 1)]; silinder(.30, .03, (sx, sy, 1.83), h, .01); silinder(.19, .26, (sx, sy, 1.85), h, .02)
    random.seed(5)
    for x, yy, tt in ((-7.4, 8.5, 6.2), (-4.6, 11.5, 7.2), (-10.5, 12, 7.5), (-1.7, 13.5, 6.6), (7.4, 8.0, 6.6), (9.8, 11.5, 7.6), (6.6, 14, 6.8), (12.5, 9, 6.2), (-13.5, 9.5, 6.4), (2.5, 16, 6.5)): _cemara_salju(x, yy, muka(x, yy) - .1, tt)
    g = mat('gunung', '#8fa6c8', 1); s_ = lapisan('gunung bersalju', [(0, '#6f88ad'), (.40, '#8ca2c4'), (.52, '#dfe8f6'), (1, '#fafcff')], 6, 24, 2.5, .12, 1, .3)
    for yy, a_, bb, w0 in ((95, 13, 16, 1.0), (75, 6, 11, 4.0)): lembar(lambda i, j: (-110 + 220 * i, yy + 14 * (1 - j), j * (a_ + bb * abs(noise.fractal(Vector((i * 5.5, w0, 0)), 1, 2.1, 6)) * 1.6)), 320, 24, s_)
    m = pijar('kepingan', '#ffffff', 1.5); bm = bmesh.new(); random.seed(8)
    for _ in range(520): yy = random.uniform(-5.5, 9); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=random.uniform(.012, .030), matrix=Matrix.Translation((random.uniform(-9, 9), yy, random.uniform(0, 7))))
    dari_bm('salju turun', bm, m, (0, 0, 0), (0, 0, 0)); L = [(-1, '#c9d6e8'), (0, '#f3e6e0'), (.12, '#dbe4f2'), (.5, '#9fb7da'), (1, '#7f9cc9')]; langit(L, .85, (L, 1.0)); matahari((.55, .55, -.45), 1.7, '#ffe3c0', 5); titik((X, y - 1.0, 1.3), 24, '#ffb760', .25); kamera((-.9, -7.6, 2.05), (.35, 4, 1.95), 30); return dict(terang=-.1)

# ---------- pembuka: gerhana Matahari total ----------
def _korona(pos, r, kam, kuat=1.0, putar=.4):
    """Bulan hitam dikelilingi korona: berkasnya memanjang di dua sisi dan pendek di kutub, seperti pada foto gerhana."""
    import numpy as np
    n = 1024; y, x = np.mgrid[0:n, 0:n]; x = (x + .5) / n * 2 - 1; y = (y + .5) / n * 2 - 1; R = np.hypot(x, y) * 6.0; a = np.arctan2(y, x); g = np.random.default_rng(4)
    def cincin(f): c = g.normal(size=f); return np.interp((a + pi) / (2 * pi) * f, np.arange(f + 1), np.append(c, c[0]))
    sinar = .55 * cincin(26) + .38 * cincin(61) + .25 * cincin(140) + .12 * cincin(320); lebar = 1 + .75 * np.abs(np.cos(a)) ** 1.6 + .22 * sinar; d = np.clip((R - 1) / lebar, 0, None); I = 1.25 * np.exp(-d * 5.5) + .55 * np.exp(-d * 1.75) * (1 + .38 * sinar) + .02 * np.exp(-d * .6); I *= np.clip((5.9 - R) / 2.2, 0, 1); I = np.clip(I, 0, None); alfa = np.clip(I, 0, 1); alfa[R < 1] = 1
    W = np.zeros((n, n, 4), np.float32); W[..., 0] = .93 + .07 * np.clip(I, 0, 1); W[..., 1] = .95 + .05 * np.clip(I, 0, 1); W[..., 2] = 1; W[..., 3] = alfa; hitam = R < 1.0; W[hitam, :3] = .004; tepi = (R > .995) & (R < 1.022) & (np.interp((a + pi) / (2 * pi) * 90, np.arange(91), g.random(91)) > .72); W[tepi, :3] = (1, .32, .38); W[..., :3] *= W[..., 3:]   # pikselnya sudah dikalikan alfanya
    im = bpy.data.images.new('korona', n, n, alpha=True, float_buffer=True); im.pixels.foreach_set(W.ravel()); m = bpy.data.materials.new('korona'); m.use_nodes = True; N = m.node_tree.nodes; l = m.node_tree.links; N.clear(); k = N.new('ShaderNodeTexCoord'); t = N.new('ShaderNodeTexImage'); t.image = im; l.new(k.outputs['UV'], t.inputs[0]); e = N.new('ShaderNodeEmission'); e.inputs[1].default_value = kuat; l.new(t.outputs['Color'], e.inputs[0]); tr = N.new('ShaderNodeBsdfTransparent'); q = N.new('ShaderNodeMixShader'); l.new(t.outputs['Alpha'], q.inputs[0]); l.new(tr.outputs[0], q.inputs[1]); l.new(e.outputs[0], q.inputs[2]); o = N.new('ShaderNodeOutputMaterial'); l.new(q.outputs[0], o.inputs[0])
    h = r * 6.0; b = jala('korona', [(-h, -h, 0), (h, -h, 0), (h, h, 0), (-h, h, 0)], [(0, 1, 2, 3)], m, pos, halus=False); uv = b.data.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; b.rotation_mode = 'QUATERNION'; b.rotation_quaternion = (Vector(kam) - Vector(pos)).to_track_quat('Z', 'Y') @ Matrix.Rotation(putar, 3, 'Z').to_quaternion(); b.visible_shadow = False; return b
def ts7_gerhana():
    """Gerhana Matahari total di tepi teluk: langit gelap di pagi hari, tetapi cakrawalanya tetap jingga. Matahari digambar lebih besar daripada aslinya."""
    kam = Vector((0, -13.5, 1.75)); _laut7('#0c1c38', 1.2, 260, 0, .07); ps = mat('pasir gelap', '#c7a77c', .95, benjol=.5, frek=12, jarak=.03, ragam=.3); lembar(lambda a, b: ((a - .5) * 60, -16 + 19.5 * b, .34 - .42 * b ** 1.5 + .05 * noise.noise(Vector((a * 40, b * 14, 2)))), 200, 80, ps)
    for yy, a, b, w, c in ((230, 9, 15, 2.0, '#24305c'), (185, 3, 11, 5.0, '#131b3a')): g = mat('gunung ' + c, c, 1); lembar(lambda i, j: (-260 + 520 * i, yy, -2 + (2 + a + b * (.5 + .5 * sin(i * 11 + w)) * (.6 + .4 * sin(i * 5 + w * 2)) + 4 * noise.fractal(Vector((i * 16, w, 0)), 1, 2.1, 5)) * j), 260, 1, g)
    random.seed(2); h = mat('siluet', '#0c1020', 1); [_kelapa(x, y, .1, t, d, s, h, 17) for x, y, t, d, s in ((-9.6, .2, 7.0, 1.5, 1.5), (-11.6, 1.2, 5.4, .8, 1.35), (10.4, .6, 6.4, -1.5, 1.45))]
    TENGOK = {**TEGAK, 'tunduk': -.16}; TT = {**TUNJUK, 'tangan': ((1.35, 2.85), (0, .16)), 'siku': ((.75, 1.9), (-.1, 1.05)), 'tunduk': -.14}
    for pose, x, y, r, s, w in ((TT, -2.7, -3.4, pi / 2 - .5, .36, dict(baju='#e08a1e', kuncir=True)), (TENGOK, -1.55, -3.0, pi / 2 - .35, .40, dict(baju='#2f6fd0')), (TENGOK, -.75, -3.5, pi / 2 - .3, .29, dict(baju='#2f9e6b')), (TENGOK, 4.6, -2.6, pi / 2 + .35, .39, dict(baju='#d9483b', kuncir=True))): _tokoh(pose, x, y, r, .22, s, **w)
    k = kayu('kaki tiga', '#8a6541', '#553a24', 1, 'Z', .7, 0); P = Vector((3.55, -2.9, 1.55)); [antara(tuple(P), (P.x + .5 * cos(a), P.y + .5 * sin(a), .12), .035, k) for a in (.5, 2.6, 4.7)]; g = Vector((-.55, 5, 2.6)).normalized(); antara(tuple(P - g * .55), tuple(P + g * .75), .12, mat('tabung', '#e9edf5', .3, lapis=.5), .15)
    pb = Vector((6, 170, 58)); _korona(tuple(pb), 7.4, kam, 1.9); L = [(-1, '#1a1c38'), (0, '#ffb066'), (.045, '#f08a55'), (.11, '#8d5a80'), (.22, '#2f3a78'), (.5, '#141d4c'), (1, '#0a1030')]; langit(L, .55, (L, .85)); [bola(r, (x, 172, z), pijar('bintang terang', '#e9efff', 9), seg=12) for x, z, r in ((-46, 47, .55), (58, 71, .38), (-78, 66, .30), (92, 48, .30), (-22, 82, .28), (34, 86, .25), (-104, 84, .28))]
    matahari((-.05, -.9, -.36), .55, '#cfdcff', 6); lampu((-9, -11, 7), 420, 6, '#8fa8ff', (0, -2, 1)); [setattr(q, 'visible_glossy', False) for q in (lampu((8, 6, 2.0), 500, 5, '#ff9f5c', (0, -3, 1)), lampu((-12, 5, 2.0), 420, 5, '#ff9f5c', (-1, -3, 1)))]; kamera(tuple(kam), (1.0, 20, 9.0), 25); return dict(terang=.4)

# ---------- pembuka: tutup lubang bor Kola ----------
def _karat(nama='karat', a='#8a4a26', b='#4a2a1c', c='#b9763f', frek=5):
    m, n, l, p = kit_dasar(nama); t = kit_tekstur(n, l, frek, 9, acak=False, distorsi=.4); r = kit_jenjang(n, [(.32, b), (.46, a), (.58, c), (.72, '#6d5a4e')]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .82; p.inputs['Metallic'].default_value = .35; bm = n.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = .5; bm.inputs['Distance'].default_value = .012; l.new(t.outputs['Fac'], bm.inputs['Height']); l.new(bm.outputs['Normal'], p.inputs['Normal']); return m
def ts7_kola():
    """Tutup besi berkarat di atas lubang bor terdalam buatan manusia, di lahan yang sudah ditinggalkan. 1 satuan = 10 cm; tutupnya selebar 23 cm."""
    b = mat('beton', '#a9a59c', .95, benjol=.8, frek=7, jarak=.03, ragam=.5, gelap='#7d7a74'); random.seed(14); P = [((3.0 + .55 * noise.noise(Vector((cos(a) * 1.3, sin(a) * 1.3, 2))) + .22 * noise.noise(Vector((cos(a) * 5, sin(a) * 5, 7)))) * cos(a), (2.6 + .5 * noise.noise(Vector((cos(a) * 1.3, sin(a) * 1.3, 4))) + .22 * noise.noise(Vector((cos(a) * 5, sin(a) * 5, 9)))) * sin(a)) for a in [2 * pi * i / 90 for i in range(90)]]; jala('alas beton', [(x, y, 0) for x, y in P] + [(x * 1.05, y * 1.05, -.5) for x, y in P], [tuple(range(90))] + [(i, 90 + i, 90 + (i + 1) % 90, (i + 1) % 90) for i in range(90)], b, sudut=30)
    k = _karat(); bubut([(0, .0), (.98, .0), (.98, .34), (.95, .37), (1.15, .37), (1.17, .39), (1.17, .52), (1.15, .54), (.62, .54), (.60, .56), (.60, .66), (.57, .69), (0, .69)], k, seg=128, sudut=35); m2 = _karat('karat baut', '#6d3b22', '#38211a', '#94582f', 11)
    for i in range(12):
        a = 2 * pi * i / 12 + .1; x, y = .88 * cos(a), .88 * sin(a); silinder(.105, .035, (x, y, .54), m2, .008, seg=28); silinder(.082, .10, (x, y, .57), m2, .010, (0, 0, a), seg=6); silinder(.042, .19, (x, y, .57), m2, .008, seg=16)
    pipa([(.12 * cos(a) + 0, .0, .69 + .15 * max(0, sin(a))) for a in [pi * i / 12 for i in range(13)]], .026, m2); [antara((.30 * cos(a), .30 * sin(a), .685), (.50 * cos(a + .1), .50 * sin(a + .1), .69), .012, m2) for a in (.4, 2.2, 3.9, 5.3)]
    # kerikil, lumut, dan rumput kering
    def muka(x, y): r = math.hypot(x / 1.1, y / .95); return -.30 + .10 * noise.noise(Vector((x * .5, y * .5, 1))) + .05 * noise.noise(Vector((x * 2.2, y * 2.2, 5))) + .14 * math.exp(-((r - 3.0) * 1.4) ** 2)
    lembar(lambda i, j: (-22 + 44 * i, -7 + 62 * j ** 1.6, muka(-22 + 44 * i, -7 + 62 * j ** 1.6)), 260, 260, mat('tanah', '#8d8577', 1, benjol=.9, frek=9, jarak=.05, ragam=.6, gelap='#5f5a50', frek2=1.2)); W = [mat(f'kerikil{i}', c, .9, benjol=.5, frek=9, jarak=.02, ragam=.4) for i, c in enumerate(('#99948a', '#7f7b74', '#b0a595', '#8b7464'))]
    for i in range(620):
        y = -5.6 + 26 * random.random() ** 1.7; x = random.uniform(-1, 1) * (5 + (y + 5.6) * .75)
        if math.hypot(x / 3.2, y / 2.8) > 1.02 or random.random() < .10: r = random.uniform(.03, .17) * (1 + .03 * max(0, y)); bola(r, (x, y, (muka(x, y) if math.hypot(x / 3.2, y / 2.8) > 1 else 0) + r * .35), W[i % 4], (1.2, .95, .7), 14, (0, 0, random.random() * 6), .3, 2.2)
    l = mat('lumut', '#7f9440', 1, benjol=1, frek=30, jarak=.03, ragam=.5, gelap='#566b2a'); [bola(q, (x, y, z), l, (1.3, 1, .22), 24, goyang=.25) for x, y, z, q in ((-2.5, -1.35, -.02, .42), (-2.0, -1.75, -.06, .30), (2.55, -1.2, -.03, .36), (-2.75, .9, -.02, .4), (1.2, 2.35, -.02, .34), (2.9, .4, -.04, .3))]; g = mat('rumput kering', '#c2aa6a', .9, ragam=.5, gelap='#8f7a42')
    for x, y in ((-3.5, -.7), (3.6, -.3), (-3.1, 2.4), (3.2, 2.6), (-4.6, 1.4), (5.2, 1.6), (-5.4, -1.6), (4.4, -2.3)): rumput(x - .4, x + .4, y - .35, y + .35, 90, g, (.35, .95), -.28, .012)
    # helm kerja sebagai pembanding ukuran
    h = mat('helm kerja', '#f2b01e', .35, lapis=.5, benjol=.1, frek=9, ragam=.25, gelap='#a87410'); induk([lembar(lambda i, j: (1.30 * sin(j * pi / 2) * cos(i * 2 * pi), 1.08 * sin(j * pi / 2) * sin(i * 2 * pi), 1.02 * cos(j * pi / 2) + .05 * math.exp(-(sin(i * 2 * pi) * 6) ** 2) * sin(j * pi / 2) ** .2), 96, 40, h, tebal=.05), lembar(lambda i, j: ((1.28 + .20 * j + .28 * j * max(0, cos(i * 2 * pi)) ** 2) * cos(i * 2 * pi), (1.06 + .18 * j) * sin(i * 2 * pi), -.02 - .07 * j), 96, 6, h, tebal=.05)], (-2.55, 1.35, .12), (.10, -.06, 2.5))
    # reruntuhan di belakang
    d = mat('tembok tua', '#b3ada3', .95, benjol=.6, frek=3, jarak=.06, ragam=.6, gelap='#847c72'); q = _karat('karat rangka', '#7d4527', '#43271b', '#a8683a', 2)
    for x, y, u, t in ((-13, 30, 11, 6.5), (-3.5, 33, 8, 4.0), (9.5, 31, 10, 7.6), (18, 34, 7, 3.6)):
        v = [(x - u / 2 + u * i / 40, y, -.6) for i in range(41)] + [(x - u / 2 + u * i / 40, y, t * (.74 + .26 * noise.noise(Vector((i * .22, x, 0)))) - (t * .28 if (i // 6) % 3 == 1 else 0)) for i in range(41)]; o = jala('tembok', v, [(i, i + 1, i + 42, i + 41) for i in range(40)], d, sudut=0); z = o.modifiers.new('t', 'SOLIDIFY'); z.thickness = .7; [kubus((1.2, .9, 1.5), (x - u / 2 + 1.7 + 2.5 * i, y - .1, 2.0), mat('lubang jendela', '#2e3036', 1), .02) for i in range(int(u // 2.6))]
    for a, c in (((3.6, 29, -.5), (3.9, 29, 14)), ((6.4, 29, -.5), (6.0, 29, 14)), ((3.6, 32, -.5), (3.9, 32, 14)), ((6.4, 32, -.5), (6.0, 32, 14))): antara(a, c, .13, q)
    for i in range(7):
        z = .2 + 2.1 * i; x0, x1 = 3.6 + .3 * z / 14, 6.4 - .4 * z / 14
        for y in (29, 32): antara((x0, y, z), (x1, y, z + 2.0), .07, q); antara((x1, y, z), (x0, y, z + 2.0), .07, q); antara((x0, y, z), (x1, y, z), .07, q)
    b2 = mat('bukit jauh', '#8b95a0', 1); lembar(lambda i, j: (-150 + 300 * i, 150, -2 + j * (6 + 9 * (.5 + .5 * sin(i * 9 + 1)) + 3 * noise.noise(Vector((i * 14, 0, 0))))), 160, 1, b2)
    L = [(-1, '#9a958c'), (0, '#eadfcb'), (.12, '#c9d3da'), (.5, '#8fa9bf'), (1, '#7391ad')]; langit(L, .8, (L, 1.0)); matahari((.62, .35, -.42), 3.6, '#ffdcae', 3); kamera((.75, -6.3, 1.72), (-.10, .6, 1.02), 34, 7, (0, -.8, .5)); return dict(terang=.05)

# ---------- pembuka: seismograf ----------
def ts7_seismograf():
    """Seismograf berdrum di pos pengamatan; garis di kertasnya rekaan, gunungnya juga."""
    k = kayu('meja', '#b9834f', '#7a5130', .8, 'X', .4, .3); kubus((14, 4.4, .2), (0, .3, -.1), k, .03); d = mat('dinding', '#dfe3dc', .95, benjol=.08, frek=14); y = 3.6; x0, x1, z0, z1 = -5.2, 5.6, .75, 5.2
    for u, p in (((8, .2, 14), (x0 - 4, y, 3)), ((8, .2, 14), (x1 + 4, y, 3)), ((x1 - x0, .2, z0 + 3), ((x0 + x1) / 2, y, (z0 - 3) / 2)), ((x1 - x0, .2, 6), ((x0 + x1) / 2, y, z1 + 3))): kubus(u, p, d, 0)
    q = mat('kusen', '#7f9a92', .55); [kubus((.16, .4, z1 - z0 + .3), (x, y - .06, (z0 + z1) / 2), q, .02) for x in (x0, x1)]; [kubus((x1 - x0 + .16, .4, .16), ((x0 + x1) / 2, y - .06, z), q, .02) for z in (z0, z1)]; kubus((.09, .12, z1 - z0), (1.9, y, (z0 + z1) / 2), q, .01)
    # gunung api
    m = lapisan('lereng', [(0, '#4f7f3f'), (.30, '#5f8f48'), (.48, '#7c8d55'), (.62, '#8a7d6c'), (.80, '#77706c'), (1, '#8d8683')], 0, 27, 3.5, .12, 1, .5); gx, gy = -26, 170
    def lereng(i, j): a = 2 * pi * i; r = 3.2 + 80 * j ** 1.12; z = 28.5 * math.exp(-(r - 3.2) / 25) - 3 - 4 * j; z -= 2.2 * math.exp(-((r - 2.5) / 2.2) ** 2) * (1 + .6 * cos(a + 2)); al = abs(noise.noise(Vector((cos(a) * 5.5, sin(a) * 5.5, r * .02)))) * 6.5 * min(1, max(0, (r - 6) / 14)) * math.exp(-r / 60); return (gx + r * cos(a), gy + r * sin(a), z - al)
    lembar(lereng, 420, 130, m); random.seed(4); lembar(lambda i, j: (-160 + 320 * i, 10 + 200 * j, -4 + 1.6 * noise.noise(Vector((i * 12, j * 9, 2)))), 120, 90, mat('ladang', '#7aa653', 1, ragam=.6, gelap='#557f3a', frek2=.05)); [pohon(random.uniform(-46, 38), random.uniform(38, 74), -5, random.uniform(1.7, 2.6), '#4d7f3c') for _ in range(26)]
    a_ = mat('asap', '#f1f1f4', 1, sss=.4)
    for i in range(16): t = i / 15; bola(1.6 + 3.4 * t, (gx + 1 + 30 * t ** 1.25 + random.uniform(-1, 1), gy, 26 + 7 * t ** .8 + random.uniform(-.9, .9)), a_, (1.25, 1, .8), 40, goyang=.35, frek=1.6)
    # alatnya: drum kertas, penyangga, dan jarum
    h = mat('besi abu', '#3d4654', .4, logam=.5, lapis=.3); kn = mat('kuningan', '#d8a850', .25, logam=1); kubus((5.4, 2.3, .34), (-.1, .1, .19), kayu('alas', '#7a4a2a', '#452a18', 1, 'X', .35, .5), .05); R, zc = .92, 1.62; X0, X1 = -1.75, 1.75
    silinder(R, X1 - X0, (X0, 0, zc), mat('kertas', '#fbf7ea', .8), .01, (0, pi / 2, 0), seg=160); [silinder(R + .035, .07, (x, 0, zc), h, .015, (0, pi / 2, 0), seg=128) for x in (X0 - .07, X1)]; antara((X0 - .55, 0, zc), (X1 + .55, 0, zc), .07, kn); [(kubus((.16, .55, zc - .2), (x, 0, (zc + .36) / 2), h, .03), bola(.17, (x, 0, zc), h, seg=28)) for x in (X0 - .38, X1 + .38)]; silinder(.36, .42, (X1 + .5, 0, zc), h, .03, (0, pi / 2, 0), seg=48)
    tn = mat('tinta', '#1f3f9a', .7); random.seed(21); N = 1500
    for i in range(14):
        z = X0 + .22 + i * .172; P = []; a0 = -1.9
        for j in range(N + 1):
            q = j / N; a = a0 + 3.7 * q; amp = .010 + .012 * noise.noise(Vector((q * 40, i, 1)))
            if i == 11: t = q - .30; amp += 0 if t < 0 else (.055 * math.exp(-t * 26) + (0 if t < .13 else .26 * math.exp(-(t - .13) * 9.5) * min(1, (t - .13) * 60)))
            if i == 12: amp += .035 * math.exp(-q * 5)
            if i == 5: t = q - .62; amp += 0 if t < 0 else .055 * math.exp(-t * 20)
            if i == 13 and a < .02: continue   # garis terakhir baru sampai di jarum
            P.append((z + amp * (noise.noise(Vector((q * 420, i * 3.1, 7))) * 1.7), -(R + .006) * cos(a), zc + (R + .006) * sin(a)))
        pipa(P, .0058, tn, jenis='POLY', sisi=2)
    # jarum dan lengannya
    zi = X0 + .22 + 13 * .172; rel = -1.52; [antara((x, rel, .36), (x, rel, 1.72), .05, h) for x in (-1.95, 1.95)]; antara((-2.05, rel, 1.62), (2.05, rel, 1.62), .045, kn); kubus((.34, .34, .30), (zi, rel, 1.62), h, .04); antara((zi, rel + .12, 1.66), (zi, -R - .02, zc + .06), .022, kn, .006); bola(.05, (zi, rel - .18, 1.62), mat('mur', '#c9402f', .4, lapis=.5), seg=20)
    kubus((1.5, 1.2, .62), (-4.0, .55, .33), h, .06); [silinder(.09, .06, (-4.45 + .3 * i, -.05, .42), kn, .01, (pi / 2, 0, 0), seg=24) for i in range(3)]; bola(.055, (-3.55, -.06, .47), pijar('lampu', '#5dff8a', 6), seg=16); pipa([(-3.3, .5, .3), (-2.9, .45, .12), (-2.6, .4, .2)], .035, mat('kabel', '#20242c', .5)); buku((3.95, .45, 0), (1.5, 1.05, .16), '#2f6fa8', .12); antara((3.4, -.35, .22), (4.4, -.05, .22), .03, mat('pensil', '#e8a022', .5), .03)
    L = [(-1, '#9db389'), (0, '#fdeed6'), (.18, '#b5dcf5'), (.5, '#6fb0e6'), (1, '#4f96da')]; langit(L, .75, (L, 1.0)); matahari((.55, .30, -.55), 3.4, '#ffe3b8', 2); lampu((-3.5, -5, 5), 260, 3, '#fff0da', (0, 0, 1)); kamera((-.35, -7.4, 2.75), (.0, .6, 2.02), 35); return dict(terang=.05)

# ---------- gambar cerita: dari Bumi di pusat ke Matahari di pusat ----------
def _lingkar7(P, r, m, tebal=.006, z=.012, n=96): return pipa([(P[0] + r * cos(a), P[1] + r * sin(a), z) for a in [2 * pi * i / n for i in range(n)]], tebal, m, True)
def _armilari(pos, r, w='#c99643', putar=.4):
    """Bola armilari: gelang-gelang langit dengan Bumi di pusatnya."""
    k = mat('perunggu', w, .28, logam=1, benjol=.1, frek=20, jarak=.004); x, y, z = pos
    def gelang(R, b, t, rot): o = bubut([(R - t, -b), (R, -b), (R, b), (R - t, b), (R - t, -b)], k, (0, 0, 0), seg=128, rot=rot); return o
    with Kumpul() as g: [gelang(r * R, r * b, r * .035, q) for R, b, q in ((1, .035, (pi / 2, 0, 0)), (.97, .05, (0, 0, 0)), (.90, .03, (rad(23), 0, .3)), (.86, .085, (rad(-24), rad(10), 0)), (.80, .03, (0, pi / 2, .6)))]; antara((0, 0, -r * 1.12), (0, 0, r * 1.12), r * .018, k); bola(r * .20, (0, 0, 0), mat('Bumi kecil', '#4d7d8f', .45, lapis=.4, ragam=.8, gelap='#8a7b4c', frek=6 / r)); [bola(r * .045, (0, 0, r * 1.14 * s), k, seg=20) for s in (-1, 1)]
    induk(g.isi, (x, y, z + r * 1.62), (rad(24), 0, putar)); gelang2 = bubut([(r * 1.16, -.03 * r), (r * 1.26, -.03 * r), (r * 1.26, .03 * r), (r * 1.16, .03 * r), (r * 1.16, -.03 * r)], k, (x, y, z + r * 1.62), seg=128); [antara((x + r * 1.2 * cos(a), y + r * 1.2 * sin(a), z + r * 1.62), (x + r * .32 * cos(a), y + r * .32 * sin(a), z + r * .34), r * .035, k) for a in (.3, 1.87, 3.44, 5.01)]; bubut([(0, 0), (r * .62, 0), (r * .64, r * .05), (r * .50, r * .10), (r * .20, r * .16), (r * .15, r * .30), (r * .34, r * .36), (r * .34, r * .42), (0, r * .42)], k, (x, y, z)); return gelang2
def ts7_ptolemaeus():
    """Meja di Aleksandria pada abad ke-2: Bumi di pusat, dan planet diberi lingkaran kecil tambahan."""
    b = mat('batu kapur', '#e6d3ae', .85, benjol=.35, frek=5, jarak=.03, ragam=.10, gelap='#d3bd94'); kubus((9, 3.6, .3), (0, .1, -.15), kayu('meja', '#a8703f', '#6b4123', .8, 'X', .5, .2), .04); y = 3.0
    # tembok berlengkung
    def tembok(x0, x1, z0, z1): kubus((x1 - x0, .8, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), b, 0)
    R, cx, zl = 1.9, .75, 2.5; tembok(-9, cx - R, -3, 9); tembok(cx + R, 9, -3, 9); tembok(cx - R, cx + R, -3, .85); n = 40; v = []
    for yy in (y - .4, y + .4): v += [(cx + R * cos(pi * i / n), yy, zl + R * sin(pi * i / n)) for i in range(n + 1)] + [(cx + R * cos(pi * i / n), yy, 9) for i in range(n + 1)]
    m_ = n + 1; jala('lengkung', v, [(i, i + 1, m_ + i + 1, m_ + i) for i in range(n)] + [(2 * m_ + i, 3 * m_ + i, 3 * m_ + i + 1, 2 * m_ + i + 1) for i in range(n)] + [(i, 2 * m_ + i, 2 * m_ + i + 1, i + 1) for i in range(n)], b, sudut=30); kubus((2 * R + .3, 1.1, .14), (cx, y - .1, .85), b, .03); pipa([(cx + (R + .02) * cos(pi * i / 30), y - .42, zl + (R + .02) * sin(pi * i / 30)) for i in range(31)], .07, b)
    # laut, pelabuhan, dan mercusuar
    _laut7('#2b86b0', 12, 420, -9, .12, 500); q = mat('batu mercusuar', '#eadcc0', .9); mx, my = 13, 150; [kubus((u, u, t), (mx, my, z + t / 2), q, .1) for u, t, z in ((26, 5, -9.5), (9, 15, -5))]; silinder(3.6, 9, (mx, my, 10), q, .1, seg=8); silinder(2.4, 6, (mx, my, 19), q, .1); bubut([(2.9, 0), (0, 2.8)], q, (mx, my, 25)); bola(1.0, (mx, my, 24.4), pijar('api', '#ffb04a', 6)); lembar(lambda i, j: (-60 + 150 * i, 158 + 6 * j, -9 + 2.5 * sin(pi * i) ** .3 * j), 60, 2, q); random.seed(7); [kubus((u, 6, t), (x, 166, -8 + t / 2), mat('kota' + str(i % 3), ('#e8d6b4', '#dcc59c', '#f1e4c8')[i % 3], .9), .1) for i, (x, u, t) in enumerate([(-46 + 6.2 * i, random.uniform(4, 7), random.uniform(5, 11)) for i in range(9)] + [(36 + 6.5 * i, random.uniform(4, 7), random.uniform(4, 9)) for i in range(7)])]
    # papirus: Bumi di pusat, lingkaran besar, dan lingkaran kecil pada salah satunya
    pp = mat('papirus', '#ecd6a2', .92, benjol=.5, frek=26, jarak=.004, ragam=.35, gelap='#cfae72', frek2=7); t = mat('tinta', '#3a2a1d', .9); mr = mat('tinta merah', '#a8371f', .9)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * 3.6, (j - .5) * 2.35, .006 + .20 * max(0, abs(i - .5) * 2 - .88) ** 1.2 * 3), 80, 8, pp, tebal=.008); [pipa([(s * 1.84, -1.2, .07), (s * 1.84, 1.2, .07)], .075, pp) for s in (-1, 1)]; C = (-.10, .02); silinder(.085, .012, (*C, .008), mat('tinta biru', '#2d6a86', .9), .003, seg=32)
        for r in (.24, .38, .52, .67, .83, .99): _lingkar7(C, r, t, .0055)
        a = 2.45; E = (C[0] + .83 * cos(a), C[1] + .83 * sin(a)); _lingkar7(E, .155, mr, .0065, .016, 48); [silinder(.030, .012, (C[0] + r * cos(q_), C[1] + r * sin(q_), .010), w_, .003, seg=20) for r, q_, w_ in ((.24, .7, t), (.38, 3.9, t), (.52, 5.4, t), (.67, 1.2, mat('tinta emas', '#d99a26', .6)), (.99, 5.9, t))]; silinder(.036, .012, (E[0] + .155 * cos(.9), E[1] + .155 * sin(.9), .012), mr, .003, seg=20); random.seed(3)
        for i in range(9): l = random.uniform(.30, .44); pipa([(1.12 + l * k / 12, .82 - .17 * i + .010 * sin(k * 2.7 + i), .012) for k in range(13)], .0062, t)
    induk(g.isi, (-.35, -.30, 0), (0, 0, .07)); _armilari((-2.35, .95, 0), .78)
    antara((1.50, -1.10, .05), (2.35, -.62, .22), .028, mat('pena buluh', '#c9a35c', .6), .012); bubut([(0, 0), (.19, 0), (.22, .05), (.20, .20), (.12, .24), (.13, .27), (.09, .27), (.08, .22), (0, .2)], mat('gerabah', '#b8653a', .8, benjol=.3, frek=10), (1.95, .02, 0)); [(pipa([(2.0 + .02 * i, .75 + .27 * i, .13 + .20 * (i == 1)), (3.5 + .02 * i, .95 + .27 * i, .13 + .20 * (i == 1))], .12, pp)) for i in (0, 1)]
    lampu_ = mat('gerabah lampu', '#a9552f', .7); bubut([(0, 0), (.20, 0), (.26, .06), (.24, .15), (.10, .19), (.06, .17), (0, .17)], lampu_, (3.15, -.35, 0)); antara((3.02, -.42, .11), (2.80, -.55, .15), .075, lampu_, .055); bubut([(0, 0), (.028, .035), (.032, .07), (.018, .14), (0, .2)], pijar('api', '#ffb04a', 14), (2.79, -.555, .19)); titik((2.79, -.56, .34), 5, '#ffab52', .04)
    L = [(-1, '#9fc3cf'), (0, '#fff0d2'), (.12, '#bfe2f3'), (.5, '#6db4e6'), (1, '#4a97d8')]; langit(L, .8, (L, 1.0)); matahari((-.42, -.70, -.62), 3.6, '#ffe0a8', 1.5); lampu((-3.5, -4.5, 5), 330, 3, '#ffeed2', (0, 0, .4)); kamera((-.15, -5.75, 2.75), (-.02, .9, 1.38), 29); return dict(terang=.1)
def _naskah(x0, x1, y0, y1, n, m, z=.012, tebal=.006, awal=0):
    """Baris-baris tulisan tiruan: garis putus pendek, bukan huruf sungguhan."""
    for i in range(n):
        y = y1 - (y1 - y0) * i / max(1, n - 1); x = x0 + (awal if i == 0 else 0); ujung = x1 - (random.uniform(.1, .5) * (x1 - x0) if i == n - 1 else 0)
        while x < ujung: l = min(random.uniform(.05, .17), ujung - x); kubus((l, tebal * 2.4, .0015), (x + l / 2, y, z), m, 0); x += l + .028
def ts7_copernicus():
    """Percetakan di Nürnberg, 1543: buku yang menaruh Matahari di tengah. Tulisannya tiruan."""
    kubus((10, 4.2, .3), (0, .2, -.15), kayu('meja', '#8f5c36', '#54321b', .8, 'X', .45, .3), .04); d = mat('dinding', '#c2b096', .95, benjol=.4, frek=4, jarak=.03, ragam=.08, gelap='#ab987d'); kubus((26, .3, 14), (0, 6.2, 3), d, 0); [kubus((.34, .3, 14), (x, 6.0, 3), kayu('tiang tembok', '#6d472b', '#3e2716', 1, 'Z', .6, 0), .03) for x in (-6.2, -1.2, 5.6)]; kubus((26, .3, .34), (0, 6.0, 5.2), kayu('balok tembok', '#6d472b', '#3e2716', 1, 'X', .6, 0), .03)
    # mesin cetak kayu di belakang
    k = kayu('mesin cetak', '#7a4f2d', '#482c18', 1, 'Z', .5, .1); kx = kayu('mesin cetak x', '#7a4f2d', '#482c18', 1, 'X', .5, .1); px, py = 2.7, 3.7; [kubus((.42, .55, 5.6), (px + s * 1.35, py, 2.2), k, .04) for s in (-1, 1)]; [kubus((3.5, .62, .55), (px, py, z), kx, .05) for z in (4.75, 3.45)]; pipa([(px + .19 * cos(a), py + .19 * sin(a), 1.9 + a * .042) for a in [i * .35 for i in range(110)]], .055, k); silinder(.17, 1.9, (px, py, 1.75), k, .02); kubus((1.75, 1.3, .22), (px, py, 1.55), kx, .03); kubus((2.5, 2.4, .35), (px, py - .2, .72), kx, .04); antara((px - .1, py - .15, 2.35), (px - 2.0, py - 1.0, 2.45), .06, kx, .045)
    kt = mat('kertas', '#f3e6c8', .92, benjol=.15, frek=30, jarak=.004, ragam=.12, gelap='#dcc79c'); t = mat('tinta', '#2b221b', .9); tali = mat('tali', '#a58a5c', .9); pipa([(-5.6, 4.4, 4.35), (-2.6, 4.4, 4.0), (.6, 4.4, 4.25)], .018, tali)
    for i in range(4): x = -4.7 + 1.18 * i; zz = 4.26 - .24 * sin(pi * (i + .6) / 4.4); o = lembar(lambda a, b: ((a - .5) * .95, .05 * sin(b * 5 + i), -.02 - b * 1.25), 8, 12, kt, (x, 4.4, zz)); _lingkar_tegak(x, 4.33, zz - .55, t)
    # bukunya terbuka
    random.seed(12); sp = mat('sampul kulit', '#6b3a22', .55, lapis=.2, benjol=.3, frek=30, jarak=.006); kubus((4.5, 2.95, .07), (0, 0, .035), sp, .02)
    def hal(s): return lambda a, b: (s * (.02 + 2.08 * a), (b - .5) * 2.72, .10 + .20 * sin(pi * min(1, a * 1.35 + .02)) ** .8 * (1 - a) ** .6 + .06 * (1 - a))
    for s in (-1, 1): [lembar(lambda a, b, q=q: (lambda P: (P[0] * (1 - .006 * q), P[1] * (1 - .003 * q), P[2] - .022 * q))(hal(s)(a, b)), 36, 2, kt) for q in range(5)]
    def tempel(o, s):   # menempelkan gambar datar ke halaman yang melengkung
        for v in o.data.vertices: x = abs(v.co.x + o.location.x); v.co.z = hal(s)(max(0, min(1, (x - .02) / 2.08)), .5)[2] + .004 + v.co.z * .5; v.co.x += o.location.x; v.co.y += o.location.y
        o.location = (0, 0, 0)
    C = (1.08, .10); mt = bpy.data.materials.new('tinta datar')
    def cincin(r, w): n = 120; o = jala('lingkaran', [(C[0] + q * cos(2 * pi * i / n), C[1] + q * sin(2 * pi * i / n), 0) for q in (r - w, r + w) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], t, halus=False); tempel(o, 1)
    def noktah(x, y, r, m, n=28): o = jala('noktah', [(x, y, .002)] + [(x + r * cos(2 * pi * i / n), y + r * sin(2 * pi * i / n), .002) for i in range(n)], [(0, i + 1, (i + 1) % n + 1) for i in range(n)], m, halus=False); tempel(o, 1)
    [cincin(r, .0065) for r in (.17, .29, .41, .54, .67, .80, .90)]; noktah(*C, .085, mat('emas Matahari', '#e2951c', .5))
    for r, a in ((.17, .6), (.29, 2.5), (.41, 4.3), (.54, 1.2), (.67, 3.4), (.80, 5.4)): noktah(C[0] + r * cos(a), C[1] + r * sin(a), .030, mat('tinta biru', '#2d5f86', .8) if r == .41 else t)
    def baris(s, x0, x1, y):
        x = x0
        while x < x1: l = min(random.uniform(.05, .17), x1 - x); o = jala('kata', [(x, y - .014, 0), (x + l / 2, y - .014, 0), (x + l, y - .014, 0), (x + l, y + .014, 0), (x + l / 2, y + .014, 0), (x, y + .014, 0)], [(0, 1, 4, 5), (1, 2, 3, 4)], t, halus=False); tempel(o, s); x += l + .028
    [baris(-1, -1.85, -.30, 1.08 - .118 * i) for i in range(19)]; [baris(1, .32, 1.86, -.98 - .118 * i) for i in range(3)]; baris(1, .70, 1.46, 1.16)
    # huruf timah, bantalan tinta, dan lilin
    h = mat('timah', '#8c8f96', .35, logam=.8); kubus((1.5, .9, .10), (-3.15, .35, .05), kayu('kotak huruf', '#9a6a3f', '#5f3d22', 1, 'X', .5, .1), .02); [kubus((.075, .11, random.uniform(.18, .22)), (-3.72 + .105 * i, .02 + .17 * j, .2), h, .006) for i in range(12) for j in range(5) if random.random() < .9]; bubut([(0, 0), (.30, .02), (.36, .14), (.30, .28), (.10, .34), (.055, .40), (.05, .80), (.075, .88), (0, .92)], mat('bantalan tinta', '#231d1a', .5, lapis=.3), (-2.75, -1.05, .02), rot=(0, 0, 0)); [(lambda g_, q: induk(g_, q, skala=2.3))(_kumpul7(lambda t_=t_: lilin((0, 0, 0), t_, 3)), q) for t_, q in ((.26, (2.75, .45, 0)), (.17, (3.35, .95, 0)))]
    L = [(-1, '#5b4a3a'), (0, '#e6cfa6'), (1, '#f6e6c8')]; langit(L, .22); lampu((-5.5, -2.2, 5.2), 520, 2.2, '#ffe3b4', (0, .4, .2)); lampu((3.5, -4.5, 3.5), 90, 2.5, '#ffd9a0', (0, .4, .2)); lampu((-2, 2.5, 5.5), 160, 2, '#ffe0b0', (1.5, 4.5, 1.5)); kamera((.10, -4.55, 3.55), (.12, .62, .62), 33, 7, (.3, 0, .2)); return dict(terang=.25)
def _kumpul7(buat):
    with Kumpul() as g: buat()
    return g.isi
def _lingkar_tegak(x, y, z, m): [pipa([(x + r * cos(a), y, z + r * sin(a)) for a in [2 * pi * i / 40 for i in range(40)]], .008, m, True) for r in (.10, .18, .26, .34)]
def ts7_galileo():
    """Balkon di Padua, Januari 1610: teleskop mengarah ke Jupiter dan empat titik di dekatnya. Jupiternya digambar jauh lebih besar daripada yang tampak oleh mata."""
    bt = mat('batu balkon', '#a99b8c', .9, benjol=.5, frek=6, jarak=.02, ragam=.3); kubus((14, .75, .26), (0, 2.0, .62), bt, .05); [bubut([(0, 0), (.20, 0), (.20, .06), (.11, .12), (.18, .42), (.17, .60), (.09, .86), (.10, 1.0), (.19, 1.08), (.19, 1.14), (0, 1.14)], bt, (-5.4 + .9 * i, 2.0, -.62), seg=40) for i in range(13)]; k = kayu('meja', '#8f5c36', '#54321b', 1, 'X', .45, .3); kubus((6.6, 2.4, .14), (-.2, -.45, -.07), k, .03)
    kl = mat('kulit', '#8c2f2a', .42, lapis=.35, benjol=.4, frek=40, jarak=.004); kn = mat('kuningan', '#e2b355', .2, logam=1); k2 = mat('kertas tua', '#d9b98a', .7, ragam=.4)
    with Kumpul() as g:
        for r, a, b, mm in ((.115, 0, 1.05, kl), (.098, 1.05, 1.75, k2), (.082, 1.75, 2.2, kl)): bubut([(r - .02, a), (r, a), (r, b), (r - .02, b), (r - .02, a)], mm)
        for r, z, h in ((.135, -.03, .11), (.128, .45, .05), (.13, 1.0, .09), (.112, 1.70, .08), (.105, 2.13, .10)): bubut([(r - .035, z), (r - .008, z), (r, z + .012), (r, z + h - .012), (r - .008, z + h), (r - .035, z + h), (r - .035, z)], kn)
    pb = Vector((14.5, 60, 24.5)); P = Vector((-1.55, .15, 1.12)); arah = (pb - P).normalized(); e = induk(g.isi, tuple(P + arah * 1.10)); e.rotation_euler = (-arah).to_track_quat('Z', 'Y').to_euler(); bubut([(0, 0), (.42, 0), (.45, .03), (.43, .07), (.16, .11), (.07, .2), (.055, .5), (.08, .56), (.05, .62), (.045, .88), (0, .88)], kayu('tiang', '#7a4a2a', '#452613', 1, 'Z', .4, .4), (P.x, P.y, 0)); antara((P.x, P.y, .88), tuple(P), .04, kn); bubut([(.12, -.05), (.145, -.05), (.145, .05), (.12, .05), (.12, -.05)], kn, tuple(P)).rotation_euler = arah.to_track_quat('Z', 'Y').to_euler()
    # catatannya: lingkaran Jupiter dan titik-titik yang berpindah dari malam ke malam (letaknya rekaan)
    t = mat('tinta', '#4a3426', .9)
    with Kumpul() as g:
        lembar(lambda a, b: ((a - .5) * 1.9, (b - .5) * 1.5, .004 + .02 * (abs(a - .5) * 2) ** 5), 24, 4, mat('kertas', '#f1e6cc', .92, ragam=.15, gelap='#dcc9a0'))
        for i, D in enumerate(((-.42, -.24, .30), (.22, .40, .58), (-.50, -.22, .26, .52), (-.30, .20, .36, .64), (-.58, -.38, -.20, .34))):
            y = .54 - .27 * i; _lingkar7((0, y), .055, t, .007, .014, 32); [bola(.020, (x, y + .006 * sin(x * 30), .012), t, (1, 1, .4), 12) for x in D]; pipa([(-.86, y - .01, .012), (-.80, y + .015, .012), (-.75, y - .012, .012)], .006, t)
    induk(g.isi, (.95, -.72, 0), (0, 0, -.12)); antara((1.55, -1.15, .03), (2.25, -.75, .12), .012, mat('pena', '#efe8d8', .6), .003); lembar(lambda a, b: (1.75 + .75 * a, -1.03 + .43 * a + (b - .5) * .20 * sin(pi * min(1, a * 1.2)) , .06 + .10 * a + .02 * abs(b - .5)), 20, 6, mat('bulu pena', '#f2ece0', .8, sss=.2)); bubut([(0, 0), (.12, 0), (.13, .02), (.12, .12), (.06, .16), (.07, .19), (.05, .19), (.04, .14), (0, .13)], mat('botol tinta', '#1d2a3f', .15, lapis=.8), (2.25, -.05, 0)); lilin((2.75, .15, 0), .40, 8); buku((-3.0, -.35, 0), (.9, .66, .16), '#2f5d50', .2); buku((-2.95, -.33, .16), (.78, .58, .12), '#7b3b2e', -.1)
    # kota di kejauhan: rumah beratap pelana, menara lonceng persegi, dan satu kubah gereja
    c = mat('siluet kota', '#0b1228', 1); random.seed(10); kubus((500, 170, 1), (0, 90, -5.6), mat('tanah gelap', '#0a1024', 1), 0); lembar(lambda i, j: (-150 + 300 * i, 190, -6 + j * (8 + 4 * sin(i * 8 + 1) + 2 * noise.noise(Vector((i * 12, 0, 0))))), 120, 1, mat('bukit kota', '#101a3c', 1))
    for i in range(44):
        x, u, h = -74 + 3.4 * i, random.uniform(3, 5.2), random.uniform(3.6, 7.2); yy = 92 + random.uniform(-8, 6); kubus((u, 4, h), (x, yy, -5 + h / 2), c, .02); jala('pelana', [(x - u / 2 - .2, yy - 2, h - 5), (x + u / 2 + .2, yy - 2, h - 5), (x + u / 2 * (i % 2), yy - 2, h - 5 + u * .34), (x - u / 2 - .2, yy + 2, h - 5), (x + u / 2 + .2, yy + 2, h - 5), (x + u / 2 * (i % 2), yy + 2, h - 5 + u * .34)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], c, halus=False)
    for x, h, u in ((-31, 9.5, 2.6), (17, 11.0, 2.4), (39, 8.0, 2.8)): kubus((u, u, h + 5), (x, 86, (h - 5) / 2), c, .02); jala('limas', [(x - u * .6, 86 - u * .6, h), (x + u * .6, 86 - u * .6, h), (x + u * .6, 86 + u * .6, h), (x - u * .6, 86 + u * .6, h), (x, 86, h + u * 1.15)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], c, halus=False)
    silinder(4.0, 8, (-17, 86, -4), c, .02, seg=8); bola(3.9, (-17, 86, 4), c, (1, 1, 1.12)); silinder(.8, 1.5, (-17, 86, 8.1), c, .02, seg=8); bubut([(.9, 0), (0, 1.1)], c, (-17, 86, 9.6), seg=8); kubus((14, 5, 7), (-17, 88, -1.5), c, .02)
    [bola(.14, (random.uniform(-60, 60), 81, random.uniform(-4.2, .8)), pijar('jendela kota', '#ffc673', 5), seg=8) for _ in range(52)]
    # Jupiter dan keempat bulannya
    kam = Vector((.05, -5.6, 2.1)); J = Vector((14.5, 60, 24.5)); r = 1.25; bola(r, tuple(J), pijar_pita('Jupiter langit'), (1, 1, .94), 64); halo(tuple(J + Vector((0, 2, 0))), 6.0, '#c9b7a0', .45, kam); u = Vector((1, 0, .32)).normalized(); [(bola(.23, tuple(J + u * d), pijar('bulan Jupiter', '#fff6e6', 9), seg=16), halo(tuple(J + u * d + Vector((0, .5, 0))), .9, '#dfe6ff', .8, kam)) for d in (-6.4, -3.3, 2.7, 5.2)]
    L = [(-1, '#0b1431'), (0, '#31508c'), (.12, '#1d3068'), (.4, '#101d4c'), (1, '#080e2a')]; langit(L, .5, (L, 1.0)); bintang(620, 300, .5, 4); lampu((-3.4, -3.6, 3.8), 190, 1.6, '#ffd9a6', (0, 0, .5)); lampu((3.4, 4.5, 5.0), 260, 3, '#9fb9ff', (-.5, .8, .6)); kamera(tuple(kam), (.25, 1.6, 1.86), 25); return dict(terang=.35)
def pijar_pita(nama):
    m, n, l, p = kit_dasar(nama); s = n.new('ShaderNodeSeparateXYZ'); l.new(_satuan(n, l), s.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -1; l.new(s.outputs['Z'], q.inputs[0]); r = kit_jenjang(n, [(0, '#b99a78'), (.30, '#e9d3b0'), (.40, '#b57c52'), (.46, '#f3e4c8'), (.55, '#f6ead2'), (.60, '#a86a45'), (.68, '#ecd7b4'), (1, '#b99a78')]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.5; p.inputs['Base Color'].default_value = (0, 0, 0, 1); return m
