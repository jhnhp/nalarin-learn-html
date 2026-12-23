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
    p, a, q = mat('voli putih', '#f4f2ea', .5, lapis=.2), mat('voli biru', '#2f62d9', .5, lapis=.2), mat('voli kuning', '#f2c02e', .5, lapis=.2)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=192, v_segments=96, radius=r)
    for f in bm.faces:
        c = f.calc_center_median().normalized(); s = max(range(3), key=lambda i: abs(c[i])); u = c[(s + 1) % 3] / abs(c[s]); g = -1 if u < -.33 else 1 if u > .33 else 0; tepi = min(abs(abs(u) - .33), abs(abs(u) - 1), abs(1 - max(abs(c[i]) for i in range(3) if i != s) / abs(c[s]))) < .022; f.material_index = 3 if tepi else (0 if g == 0 else 1 if (g > 0) == (c[s] > 0) else 2)
    o = dari_bm('voli', bm, p, pos, rot, True, 0); [o.data.materials.append(x) for x in (a, q, mat('jahitan voli', '#8f97a6', .8))]; return o
def ts7_kelereng():
    """Kelereng berpeta Bumi di lantai teras; di belakangnya bola pingpong 4 cm, bola tenis 6,7 cm, semangka 17 cm, dan bola voli 21 cm. 1 satuan = 10 cm."""
    for i in range(-14, 15):
        for j in range(-3, 9): kubus((1.97, 1.97, .1), (2 * i + (j % 2), 2 * j - 2, -.05), mat(f'ubin{(i * 7 + j * 3) % 3}', ('#d9b48f', '#d2aa84', '#dfbc99')[(i * 7 + j * 3) % 3], .42, lapis=.25, ragam=.12), .03)
    o = _hadap(bola(.078, (-.95, -4.55, .078), _bahan_bumi(), seg=96), 112, 4); o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 1; o.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = .25
    k = mat('kapur', '#fbfaf5', .95, ragam=.5, gelap='#d9c3a8', frek=30); bubut([(.20, .001), (.225, .001), (.225, .004), (.20, .004), (.20, .001)], k, (-.95, -4.55, 0)); antara((-.52, -4.72, .05), (.12, -4.5, .05), .05, mat('batang kapur', '#fbfaf5', .95))
    bola(.20 * 1.55, (-3.4, 1.0, .31), mat('pingpong', '#f08a24', .45), seg=64); m = mat('tenis', '#c9dd3a', .95, benjol=.6, frek=60, jarak=.01); bola(.335 * 1.35, (-1.35, 2.3, .452), m, seg=64); pipa([(-1.35 + .458 * cos(t) * (.75 + .25 * cos(2 * t)), 2.3 - .458 * abs(cos(.6 * sin(2 * t))) * .93 + .05, .452 + .44 * sin(t) * .9) for t in [2 * pi * i / 40 for i in range(40)]], .018, mat('garis tenis', '#f7f7ee', .9), True)
    _semangka(.98, (1.55, 3.0, .95)); _bola_voli(1.18, (4.7, 4.2, 1.18)); kubus((40, .3, 1.1), (0, 13.2, .5), mat('tembok', '#efe4d2', .95, benjol=.2, frek=8), .04); kubus((40, .5, .12), (0, 13.2, 1.1), mat('tembok atas', '#d8c4a6', .9), .03); kubus((160, 80, .1), (0, 54, -.1), mat('halaman', '#86b562', .95, ragam=.4), 0); _hutan7(((-13, 26, 3.4), (9, 30, 3.8), (20, 27, 3.2), (-24, 32, 4))); _siang7(); kamera((-.55, -6.55, .46), (.36, 1.5, .50), 30, 9, (-.95, -4.4, .1)); return dict(terang=.1)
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
