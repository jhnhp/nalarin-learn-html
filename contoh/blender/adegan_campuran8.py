"""Adegan IPA 6 Kelas 8, Pemisahan Campuran: k8s_* gambar pembuka 1440 x 760 dan cerita 1200 x 800, k8_* benda untuk alat dan diagram."""
import math
from kit import *
from adegan_fisika import pohon, cemara, buku
from adegan_gerak import orang
from adegan_sampul8 import _padang, _pepohonan, _meja, _dinding, _tokoh, BERDIRI
from adegan_gelombang8 import _cerah, _meja_tua, _terang, halus

# ---------- bahan dan benda bersama ----------
def _acak(b): return random.Random(b)
def _bening(nama='bening', w='#f4fbff', ior=1.333): return kaca(nama, w, 0, ior)
def _gelas(pos, r, h, isi=0, m=None, w='#fbfdff'):
    """Gelas kaca lurus berisi zat m setinggi `isi`."""
    x, y, z = pos; tanpa_bayang(wadah(r, h, r * .07, kaca('kaca gelas' + w, w, 0, 1.5), pos, dasar=r * .16, bulat=r * .12))
    if isi: tanpa_bayang(silinder(r * .925, isi, (x, y, z + r * .165), m or _bening(), .006))
def _es(x, y, z, u, b):
    """Es batu kotak dengan bagian tengah yang keruh."""
    a = _acak(b); rot = [a.uniform(-.5, .5) for _ in range(3)]; tanpa_bayang(kubus((u, u, u), (x, y, z), kaca('es batu', '#f3fbff', .02, 1.2), u * .16, rot), kubus((u * .5, u * .5, u * .5), (x, y, z), mat('keruh es', '#ffffff', .9, alfa=.28), u * .14, rot))
def _butiran(titik, m, nama='butiran', bulat=1, skala=(1, 1, 1), kotak=False):
    """Banyak butir dalam satu jala. titik: [(x, y, z, r)]."""
    bm = bmesh.new(); a = _acak(7)
    for x, y, z, r in titik:
        M = Matrix.Translation((x, y, z)) @ Euler([a.uniform(0, 6.3) for _ in range(3)]).to_matrix().to_4x4() @ Matrix.Diagonal((*[s * a.uniform(.8, 1.2) for s in skala], 1))
        if kotak: bmesh.ops.create_cube(bm, size=2 * r, matrix=M)
        else: bmesh.ops.create_icosphere(bm, subdivisions=bulat, radius=r, matrix=M)
    return dari_bm(nama, bm, m, (0, 0, 0), (0, 0, 0), not kotak, 0)
def _gundukan(x, y, z, r, h, m, kasar=.06, frek=3, n=70, puncak=1.4):
    """Tumpukan butiran berbentuk gunungan."""
    def f(u, v):
        a, q = 2 * pi * u, v; k = 1 + .12 * noise.noise(Vector((cos(a) * 1.7, sin(a) * 1.7, x + y))); p = Vector((r * q * k * cos(a), r * q * k * sin(a), 0)); t = h * (1 - q ** puncak) ** 1.15 if q < 1 else 0
        return p.x, p.y, t + kasar * h * noise.noise(Vector((p.x * frek / r, p.y * frek / r, 3 + x))) * (1 - q) ** .5
    return lembar(f, n, n // 2, m, (x, y, z), sudut=0)
def _uap(x, y, z, lebar, tinggi, kuat=.55, b=1):
    """Kepulan uap tipis di atas benda panas: selembar bidang yang pekatnya diatur derau, memudar ke semua tepinya."""
    m = bpy.data.materials.new('uap'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); k = n.new('ShaderNodeTexCoord')
    def simpul(jenis, op, *masuk):
        q = n.new(jenis); q.operation = op
        for i, v in enumerate(masuk):
            if hasattr(v, 'default_value') or hasattr(v, 'links'): l.new(v, q.inputs[i])
            else: q.inputs[i].default_value = v
        return q.outputs[0]
    p = n.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = (2.6 / lebar, 1, 1.5 / tinggi); p.inputs['Location'].default_value = (b * 1.7, 0, b * 2.3); l.new(k.outputs['Object'], p.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.6; t.inputs['Detail'].default_value = 3; t.inputs['Distortion'].default_value = 1.6; l.new(p.outputs[0], t.inputs['Vector'])
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = .44; r.inputs[2].default_value = .72; l.new(t.outputs['Fac'], r.inputs[0])
    q = n.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (2 / lebar, 1, 2 / tinggi); q.inputs['Location'].default_value = (0, 0, .12); l.new(k.outputs['Object'], q.inputs[0]); g = n.new('ShaderNodeTexGradient'); g.gradient_type = 'SPHERICAL'; l.new(q.outputs[0], g.inputs[0]); a = simpul('ShaderNodeMath', 'POWER', g.outputs['Fac'], 1.1); c = simpul('ShaderNodeMath', 'MULTIPLY', simpul('ShaderNodeMath', 'MULTIPLY', a, r.outputs[0]), kuat * 1.9)
    c2 = n.new('ShaderNodeClamp'); l.new(c, c2.inputs[0]); d = n.new('ShaderNodeBsdfTransparent'); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna('#ffffff'); e.inputs[1].default_value = 1; x_ = n.new('ShaderNodeMixShader'); l.new(c2.outputs[0], x_.inputs[0]); l.new(d.outputs[0], x_.inputs[1]); l.new(e.outputs[0], x_.inputs[2]); o = n.new('ShaderNodeOutputMaterial'); l.new(x_.outputs[0], o.inputs[0])
    w, h = lebar / 2, tinggi / 2; f = jala('uap', [(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], [(0, 1, 2, 3)], m, (x, y, z + h), halus=False); tanpa_bayang(f); return f
def _keramik(w='#f7f4ec'): return mat('keramik' + w, w, .22, lapis=.7)
def _piring(x, y, z, r, w='#f7f4ec', dalam=.16): return bubut([(0, .03 * r), (.55 * r, .03 * r), (.62 * r, .05 * r), (r, dalam * r), (r * 1.01, dalam * r + .03 * r), (r * .97, dalam * r + .035 * r), (.6 * r, .1 * r), (.52 * r, .075 * r), (0, .075 * r)], _keramik(w), (x, y, z), seg=96)
def _besi(w='#c9ced8', kasar=.24): return mat('baja' + w, w, kasar, logam=1)
def _sendok(pos, rot=0, u=1, miring=(0, 0)):
    """Sendok teh rebah, panjangnya 3 u."""
    b = _besi()
    with Kumpul() as g:
        lembar(lambda i, j: (.42 * (i - .5) * 2 * (1 - ((j - .45) * 1.9) ** 2 * .72) ** .5 if abs((j - .45) * 1.9) < 1.17 else 0, -.62 + 1.2 * j, .17 * (((i - .5) * 2) ** 2 + ((j - .45) * 1.9) ** 2) * .55), 22, 26, b, tebal=.03)
        pipa([(0, .5, .1), (0, .8, .16), (0, 1.5, .2), (0, 2.45, .12)], .055, b, ujung=lambda t: .8 + 1.1 * t ** 3)
    return induk(g.isi, pos, (miring[0], miring[1], rot), u)
def _kain(w1, w2, u, pos, rot=0):
    """Taplak kecil bergaris."""
    kubus((u[0], u[1], .03), pos, mat('kain' + w1, w1, .95, benjol=.4, frek=60, jarak=.01), .012, (0, 0, rot)); c, s = cos(rot), sin(rot)
    for d in (-.36, -.3, .3, .36): kubus((u[0] * .02, u[1] * .999, .034), (pos[0] + c * d * u[0], pos[1] + s * d * u[0], pos[2]), mat('garis' + w2, w2, .95), 0, (0, 0, rot))

def _kaleng_kerupuk(x, y, z, u, putar=0):
    """Kaleng kerupuk warung: kotak kaleng bercat biru dengan jendela kaca di depannya."""
    c = mat('cat kaleng', '#2f6fb8', .35, lapis=.6); p = mat('cat putih', '#f6f1e4', .4, lapis=.5); r = _acak(int(abs(x) * 10))
    with Kumpul() as g:
        kubus((2.6, 2.0, 3.2), (0, 0, 1.6), c, .1); kubus((2.1, .1, 1.9), (0, -1.0, 1.75), p, .03); kubus((1.8, .08, 1.6), (0, -1.04, 1.75), mat('dalam kaleng', '#59422c', .9), .02); silinder(.78, .22, (0, 0, 3.2), p, .05); silinder(.86, .12, (0, 0, 3.36), c, .04)
        for i in range(34):
            a, b, d = r.uniform(-.72, .72), r.uniform(1.12, 2.35), r.uniform(.15, .24)
            lembar(lambda i, j: (d * (.25 + .75 * j) * cos(6.2832 * i), d * (.25 + .75 * j) * sin(6.2832 * i), .045 * sin(5 * 6.2832 * i) * j), 26, 4, mat('kerupuk%d' % (i % 3), ('#fbeed3', '#f6d9b0', '#f3c7a0')[i % 3], .8), (a, -1.09 - r.uniform(0, .05), b), (pi / 2 + r.uniform(-.4, .4), r.uniform(-.4, .4), 0), .03)
        tanpa_bayang(kubus((1.8, .02, 1.6), (0, -1.2, 1.75), kaca('kaca kaleng', '#fbfdff', 0, 1.1), 0)); teks('KERUPUK', .36, (0, -1.02, .42), p, tebal=.01)
    return induk(g.isi, (x, y, z), (0, 0, putar), u)

# ---------- gambar pembuka ----------
def k8s_minuman():
    """Tiga minuman yang baru diaduk: es sirup, susu, dan kopi tubruk."""
    _gelas((-4.1, .1, .05), 1.2, 3.9, 2.95, kaca('sirup', '#ff6a50', 0, 1.34)); [_es(-4.1 + a, .1 + b, 2.85 + c, .72, i) for i, (a, b, c) in enumerate(((-.42, -.3, .1), (.4, -.25, .02), (.05, .45, .12), (-.1, -.15, -.72)))]
    m = [mat('sedotan%d' % i, w, .35, lapis=.5) for i, w in enumerate(('#2f9e6e', '#fdfaf2'))]; A, B = Vector((-3.75, .55, .5)), Vector((-2.75, .75, 5.3)); [antara(tuple(A + (B - A) * i / 16), tuple(A + (B - A) * (i + 1) / 16), .12, m[i % 2], tumpul=0) for i in range(16)]
    _gelas((0, -.25, .05), 1.15, 3.35, 2.6, mat('susu', '#fffaf0', .3, sss=.5, lapis=.6))
    _piring(4.15, -.1, .02, 1.95); _gelas((4.15, -.1, .2), 1.12, 2.75, 2.15, mat('kopi', '#4a2a16', .16, sss=.1, lapis=.7)); silinder(1.02, .02, (4.15, -.1, .2 + .185 + 2.14), mat('busa kopi', '#a9763f', .7, ragam=.6, gelap='#6b4322', frek=5), .008); pipa([(5.18, -.1, 2.35), (5.95, -.15, 2.3), (6.05, -.15, 1.55), (5.85, -.12, .95), (5.2, -.1, .9)], .13, kaca('kaca gagang', '#fbfdff', 0, 1.5))
    _sendok((3.0, -1.75, .12), -1.35, .78)
    _kain('#f6efdf', '#c8553d', (15.5, 6.2), (0, .1, .02), 0); _meja('#b9804d', '#8a5a33'); kubus((60, .3, 26), (0, 8.5, 9), mat('dinding hijau tua', '#3c8f86', .95), 0)
    _kaleng_kerupuk(3.12, 5.4, .02, .94, -.08)
    kamera((-.5, -14.6, 4.3), (.25, 0, 2.05), 41); return dict(terang=.12)

def k8s_es_teh():
    """Teh panas dan es teh. Gula di es teh menumpuk di dasar gelas."""
    _gelas((-3.2, 0, .02), 1.35, 3.2, 2.5, kaca('teh panas', '#d9742a', 0, 1.34)); pipa([(-1.92, 0, 2.7), (-1.05, -.05, 2.6), (-.95, -.05, 1.7), (-1.2, -.03, 1.05), (-1.9, 0, 1.0)], .15, kaca('kaca gagang', '#fbfdff', 0, 1.5)); _uap(-3.2, -.2, 2.55, 3.4, 3.6, .7, 2)
    _gelas((2.9, 0, .02), 1.35, 4.3, 3.5, kaca('es teh', '#e2924a', 0, 1.34)); _gundukan(2.9, 0, .27, 1.17, .62, mat('gula', '#ffffff', .85, sss=.3, benjol=.8, frek=40, jarak=.03, pijar=.35), .12, 4)
    [_es(2.9 + a, b, 3.42 + c, .8, i + 20) for i, (a, b, c) in enumerate(((-.5, -.35, .12), (.5, -.3, .02), (.02, .55, .15), (.05, -.2, -.82), (-.45, .3, -.75)))]
    _sendok((-.1, -2.1, .1), .95, .9)
    # stoples gula
    tanpa_bayang(wadah(1.0, 1.9, .07, kaca('kaca stoples', '#fbfdff', 0, 1.5), (6.5, 1.2, 0), dasar=.12, bulat=.2)); silinder(.9, 1.05, (6.5, 1.2, .13), mat('gula stoples', '#ffffff', .9, pijar=.25, benjol=.7, frek=30, jarak=.03), .02); silinder(1.06, .3, (6.5, 1.2, 1.9), kayu('tutup', '#c98d52', '#965f33', .8, 'X'), .06); bola(.22, (6.5, 1.2, 2.34), kayu('tutup', '#c98d52', '#965f33', .8, 'X'))
    for x, y, r in ((-6.6, .8, .78), (-7.4, -.9, .7)): bola(r, (x, y, r * .95), mat('jeruk', '#f3a52c', .45, benjol=.3, frek=30, jarak=.02, lapis=.3))
    _meja(); kubus((60, .3, 26), (0, 8.5, 9), mat('dinding kuning', '#efc45f', .95), 0); kamera((-.3, -14.4, 3.9), (.35, 0, 2.2), 40); return dict(terang=.1)

def _sekop(p, q, u=1):
    """Sekop dengan gagang dari p ke q; daunnya di q."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); k = kayu('gagang sekop', '#c98d52', '#965f33', 1, 'Z'); antara(tuple(p), tuple(q), .045 * u, k); antara(tuple(p + Vector((0, -.13 * u, 0))), tuple(p + Vector((0, .13 * u, 0))), .045 * u, k)
    with Kumpul() as g: lembar(lambda i, j: ((i - .5) * .62 * (1 - .45 * j ** 3), .06 * ((i - .5) * 2) ** 2, .62 * j), 14, 12, _besi('#8f96a3', .4), tebal=.02)
    return induk(g.isi, tuple(q - d * .04), (d.to_track_quat('Z', 'Y')).to_euler(), u)
def k8s_ayakan():
    """Pekerja melempar pasir ke ayakan kawat yang miring: kerikil menggelinding ke depan, pasir menembus ke belakang."""
    k = kayu('rangka ayakan', '#c98d52', '#8a5a33', .8, 'Y', .6, .1); kw = _besi('#7d838e', .45); L, W, a = 4.4, 3.7, rad(52)
    with Kumpul() as g:
        with Kumpul() as s:
            for y in (-W / 2, W / 2): kubus((L, .14, .22), (L / 2, y, 0), k, .02)
            for x in (.07, L / 2, L - .07): kubus((.14, W, .2), (x, 0, 0), k, .02)
            for i in range(1, 30): pipa([(L * i / 30, -W / 2, 0), (L * i / 30, W / 2, 0)], .012, kw, jenis='POLY', sisi=2)
            for i in range(1, 26): pipa([(0, -W / 2 + W * i / 26, 0), (L, -W / 2 + W * i / 26, 0)], .012, kw, jenis='POLY', sisi=2)
        induk(s.isi, (0, 0, .06), (0, -a, 0)); T = (L * cos(a), L * sin(a))
        for y in (-W / 2 + .2, W / 2 - .2): antara((T[0] - .25, y, T[1] - .3), (T[0] + 1.35, y, 0), .07, kayu('tiang ayakan', '#a8703f', '#6b4123', .8, 'Z'))
        r = _acak(4); ps = mat('pasir bangunan', '#d6b37a', .97, benjol=.9, frek=22, jarak=.05, ragam=.35, gelap='#b48f58', frek2=6); kr = mat('kerikil', '#9a978f', .85, benjol=.5, frek=9, jarak=.03, ragam=.7, gelap='#6b6862', frek2=2)
        _gundukan(2.7, .1, 0, 2.1, 1.35, ps, .1, 5); _butiran([(2.0 + r.gauss(0, .55), r.uniform(-1.3, 1.3), r.uniform(1.0, 2.1), r.uniform(.012, .03)) for _ in range(900)], ps)
        # kerikil di kaki ayakan dan yang masih menggelinding di kawat
        p = [(-.55 - abs(r.gauss(0, .55)), r.gauss(0, .95), 0, r.uniform(.07, .15)) for _ in range(330)]; _butiran([(x, y, .08 + .62 * max(0, 1 - ((x + .75) / 1.0) ** 2 - (y / 1.9) ** 2) * r.random(), q) for x, y, z, q in p], kr, bulat=2, skala=(1.15, .95, .75))
        q = [(r.uniform(.4, 3.4), r.uniform(-1.4, 1.4)) for _ in range(46)]; _butiran([(u * cos(a) - .14 * sin(a), v, u * sin(a) + .14 * cos(a) + .06, r.uniform(.07, .14)) for u, v in q], kr, bulat=2, skala=(1.15, .95, .75))
        # pasir yang baru dilempar
        s = []
        for i in range(1500): t = r.random() ** .8; x = -3.3 + 4.7 * t; z = 1.35 + 2.55 * t - .95 * t * t; h = .16 + .55 * t; s.append((x + r.gauss(0, .1), .1 + r.gauss(0, h * .75), z + r.gauss(0, h * .33), r.uniform(.012, .034) if r.random() < .93 else r.uniform(.06, .1)))
        _butiran(s, ps)
        o = _tokoh(-5.0, .2, '#e0852b', '#3d4a63', dict(BERDIRI, leher=(.42, 1.68), siku=[(.98, 1.0), (.55, .75)], tangan=[(1.75, 1.0), (.95, .28)], lutut=[(.55, -1.05), (-.45, -1.05)], kaki=[(.62, -2.3), (-.95, -2.2)], tunduk=.14), 0, 1.3, kulit='#9a6440'); _sekop((-4.62, -.02, 1.72), (-3.15, .12, 2.12), 1.35)
        # topi proyek
        bubut([(.62, 0), (.6, .12), (.5, .36), (.28, .54), (0, .6)], mat('helm proyek', '#f3c02e', .3, lapis=.8), (-4.63, .2, 3.36), rot=(0, .12, 0)); silinder(.8, .05, (-4.58, .2, 3.34), mat('helm proyek', '#f3c02e', .3, lapis=.8), .02, (0, .12, 0))
        _gundukan(-6.9, 1.3, 0, 1.9, 1.15, ps, .1, 5)
    induk(g.isi, (.9, .3, 0), (0, 0, .5))
    kubus((60, 40, .1), (0, 8, -.05), mat('tanah', '#b9a07a', .97, benjol=.7, frek=6, jarak=.05, ragam=.4, gelap='#9a815c', frek2=1), 0)
    # tembok bata yang belum jadi
    bt = [mat('bata%d' % i, w, .9, benjol=.4, frek=16) for i, w in enumerate(('#b9573a', '#c4664a', '#a84c33'))]; r = _acak(9)
    for b in range(9):
        for i in range(26 if b < 6 else 15 - (b - 6) * 4): kubus((.92, .45, .3), (-12.4 + i * .98 + (b % 2) * .49, 8.4, .17 + b * .35), bt[r.randrange(3)], .02)
    kubus((26, .36, 2.05), (0, 8.42, 1.05), mat('semen', '#b8b3a8', .95), 0)
    for x in (4.1, 9.4): antara((x, 8, 0), (x, 8, 6.2), .1, kayu('bambu tiang', '#c9a75c', '#a07f3d', 1, 'Z'))
    for z in (2.6, 5.0): antara((2.8, 7.9, z), (11.5, 7.9, z), .08, kayu('bambu palang', '#c9a75c', '#a07f3d', 1, 'X'))
    _pepohonan(); _cerah((.45, .6, -.7), 3.1, '#cbb68e'); kamera((-1.4, -14.0, 4.6), (.1, 0, 1.75), 37); return dict(terang=.1)

def _kincir_tambak(x, y, s, putar=.3):
    """Kincir kayu berbilah enam yang memompa air ke petak garam."""
    k = kayu('kayu kincir', '#8a6a4a', '#5d442c', 1, 'Z', .7, .05); b = mat('bilah kincir', '#f1e7d2', .85)
    with Kumpul() as g:
        for u, v in ((-.55, -.55), (.55, -.55), (-.55, .55), (.55, .55)): antara((u, v, 0), (u * .25, v * .25, 4.2), .06, k)
        for z in (1.2, 2.5): w = .55 * (1 - z / 5.6); [antara((-w, q * w, z), (w, q * w, z), .04, k) for q in (-1, 1)]; [antara((q * w, -w, z), (q * w, w, z), .04, k) for q in (-1, 1)]
        antara((0, -.75, 4.2), (0, .6, 4.2), .09, k)
        for i in range(6):
            a = putar + i * pi / 3; c, d = cos(a), sin(a); antara((0, -.7, 4.2), (1.75 * c, -.7, 4.2 + 1.75 * d), .035, k); P = lambda u, v: (u * c - v * d, -.72 - .12 * v / .4, 4.2 + u * d + v * c); jala('bilah', [P(.35, 0), P(1.72, 0), P(1.72, .46), P(.35, .3)], [(0, 1, 2, 3)], b, halus=False).modifiers.new('t', 'SOLIDIFY').thickness = .03
        jala('ekor', [(-.3, .6, 4.2), (.0, 1.5, 4.7), (.0, 1.5, 3.8)], [(0, 1, 2)], b, halus=False)
    return induk(g.isi, (x, y, 0), (0, 0, .25), s)
def k8s_tambak():
    """Tambak garam: petak-petak air laut, tumpukan garam di pematang, petani menggaruk garam, dan kincir angin."""
    kubus((300, 60, .2), (0, 14, -.32), mat('lumpur', '#8f7b62', .9, benjol=.4, frek=3), 0); kubus((900, 500, .2), (0, 290, -.3), mat('laut jauh', '#2f7fae', .75), 0); pm = mat('pematang', '#a78f6e', .95, benjol=.8, frek=7, jarak=.06, ragam=.4, gelap='#86704f'); X = [-35, -28, -21, -14, -7, 0, 7, 14, 21, 28, 35]; Y = [-6, -1.2, 4.2, 10.5, 18, 27, 38]
    air = mat('air tambak', '#7fb2c4', .03, lapis=1, benjol=.12, frek=2, jarak=.02); asin = mat('air garam', '#c7dfe4', .05, lapis=1, benjol=.15, frek=3, jarak=.02); kb = mat('hamparan garam', '#f6f7f5', .8, benjol=.9, frek=12, jarak=.04, ragam=.4, gelap='#d8dfe2', frek2=3)
    for i in range(10):
        for j in range(6): kubus((X[i + 1] - X[i], Y[j + 1] - Y[j], .06), ((X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2, -.13), kb if (i, j) in ((5, 1), (4, 2)) else asin if (i + j) % 3 == 0 else air, 0)
    for x in X: kubus((.75, 46, .34), (x, 16, -.06), pm, .12)
    for y in Y: kubus((71, .75, .34), (0, y, -.072), pm, .12)
    g = mat('garam', '#ffffff', .8, sss=.25, benjol=.9, frek=16, jarak=.04); [_gundukan(x, y, z, r, h, g, .08, 6, 50) for x, y, r, h, z in ((-3.6, -.9, 1.0, 1.05, .1), (-1.5, -1.0, .95, 1.0, .1), (1.6, 4.3, .8, .85, .1), (3.6, 4.4, .82, .9, .1), (5.5, 4.3, .8, .85, .1), (-5.0, 4.4, .8, .86, .1), (-8.8, 10.6, .8, .85, .1), (-10.8, 10.6, .8, .9, .1), (3.4, 10.7, .8, .8, .1), (8.9, 10.6, .8, .85, .1), (11.2, 10.6, .8, .85, .1))]
    _tokoh(2.6, 1.0, '#3b6fc4', '#6a4a34', dict(BERDIRI, leher=(.3, 1.7), siku=[(.75, 1.0), (.35, .8)], tangan=[(1.4, .72), (.95, .35)], lutut=[(.35, -1.1), (-.3, -1.1)], kaki=[(.35, -2.3), (-.55, -2.25)], tunduk=.12), -.35, 1.25, kulit='#8a5a3a')
    bubut([(1.05, 0), (.55, .22), (.28, .42), (0, .62)], mat('caping', '#d9b56a', .8, benjol=.6, frek=20), (2.85, .91, 3.2), rot=(.02, .1, 0)); kg = kayu('garuk', '#c98d52', '#965f33', 1, 'X'); antara((3.35, .45, 1.95), (5.75, -.15, .05), .04, kg); kubus((.12, 1.3, .24), (5.8, -.16, .06), kg, .02, (0, .4, -.25)); _gundukan(6.05, .35, -.1, .75, .38, g, .1, 6, 40)
    _kincir_tambak(-7.0, 7.4, 1.0, .35); _kincir_tambak(8.6, 15.5, 1.0, .75); _kincir_tambak(-15, 22, 1.0, .1); [bola(r, (x, 41 + abs(x) * .02, r * .3), mat('bakau', '#4f8a54', .95, benjol=.8, frek=3, jarak=.1), (1.6, 1, .8), 24, goyang=.25) for x, r in [(-34 + 3.1 * i, 1.5 + .5 * sin(i * 2.3)) for i in range(9)] + [(14 + 3.1 * i, 1.4 + .5 * sin(i * 1.7)) for i in range(8)]]
    langit([(-1, '#a99a80'), (0, '#ffeccf'), (.12, '#c4e2f7'), (1, '#4a94de')], .8, ([(-1, '#cfe3ee'), (0, '#eaf5fd'), (.07, '#b9defa'), (.25, '#78b7f0'), (1, '#2f7fd6')], 1.1)); matahari((.62, .45, -.6), 3.4, '#ffe2b4', 1.5); kamera((-1.2, -11.8, 4.2), (.4, 0, 2.0), 31); return dict(terang=.05)

def _daun(x, y, z, u, m, rot):
    """Sehelai daun kering yang melengkung."""
    lembar(lambda i, j: ((i - .5) * .5 * u * sin(pi * min(1, .06 + j)) ** .8, (j - .5) * u, .12 * u * (((i - .5) * 2) ** 2 + (j - .5) ** 2 * 1.4)), 6, 8, m, (x, y, z), rot)
def k8s_nilam():
    """Penyulingan minyak nilam di halaman: ketel di atas tungku, pipa uap lewat bak air dingin, lalu wadah penampung."""
    bt = [mat('bata%d' % i, w, .9, benjol=.4, frek=16) for i, w in enumerate(('#b9573a', '#c4664a', '#a84c33'))]; r = _acak(5); X = -2.6
    for b in range(5):
        for i in range(26):
            a = 2 * pi * (i + .5 * (b % 2)) / 26
            if b < 3 and abs((a + pi / 2 + pi) % (2 * pi) - pi) < .42: continue
            kubus((.44, .3, .27), (X + 1.62 * cos(a), 1.62 * sin(a), .16 + b * .3), bt[r.randrange(3)], .03, (0, 0, a + pi / 2))
    silinder(1.5, 1.35, (X, 0, .02), mat('dalam tungku', '#2a1712', .95), .02); kubus((.95, .2, .22), (X, -1.62, 1.02), bt[1], .03)
    [bola(q, (X + a, -1.2 + b, .22 + c), pijar('bara', '#ff7a22', 5), (1, .8, 1.5), 20, goyang=.3) for q, a, b, c in ((.2, -.22, 0, .1), (.24, .1, .05, .12), (.15, .32, 0, .05))]; [antara((X + a, -2.75, .1), (X + a * .5, -1.05, .2), .075, kayu('kayu bakar', '#8a5a38', '#56361f', 1, 'Y')) for a in (-.3, 0, .28)]; titik((X, -2.1, .5), 90, '#ff8a3a', .2)
    b = _besi('#b7bdc8', .3); bubut(tab(1.32, 2.9, .06), b, (X, 0, 1.5)); [bubut([(1.32, z - .04), (1.38, z), (1.32, z + .04)], b, (X, 0, 1.5)) for z in (.5, 1.45, 2.4)]; bubut([(1.4, 0), (1.42, .1), (1.3, .2), (.5, .78), (.26, .95), (.24, 1.3), (0, 1.3)], b, (X, 0, 4.4)); [silinder(.06, .2, (X + 1.36 * cos(a), 1.36 * sin(a), 4.36), _besi('#7d838e'), .02) for a in [2 * pi * i / 14 for i in range(14)]]
    # pipa uap, bak pendingin, wadah penampung
    t = mat('tembaga', '#c8763f', .3, logam=1); pipa([(X, 0, 5.6), (X, 0, 6.0), (X + .5, 0, 6.3), (X + 2.6, 0, 5.9), (1.75, 0, 4.7), (2.1, 0, 3.7), (2.1, 0, 2.4)], .17, t); [pipa([(2.9 + .95 * cos(a), .85 * sin(a), 1.98 - z) for a in [2 * pi * i / 24 for i in range(24)]], .12, t, siklik=True) for z in (0, .3)]
    sm = mat('semen bak', '#c3beb2', .92, benjol=.5, frek=8, jarak=.03, ragam=.5, gelap='#ada798', frek2=1.2); L, W, H = 3.3, 2.7, 1.75
    for s_ in (-1, 1): kubus((L, .2, H), (2.9, s_ * W / 2, H / 2 + .35), sm, .03); kubus((.2, W, H), (2.9 + s_ * L / 2, 0, H / 2 + .35), sm, .03)
    kubus((L, W, .2), (2.9, 0, .42), sm, .02); kubus((L - .2, W - .2, .1), (2.9, 0, 1.93), mat('air bak', '#5fb3cf', .04, lapis=1, benjol=.2, frek=3, jarak=.03, alfa=.75), 0); kubus((L + .3, W + .3, .4), (2.9, 0, .17), mat('alas bak', '#a49f94', .95), .03)
    pipa([(4.4, -.7, 1.55), (5.0, -.85, 1.75), (5.6, -1.0, 1.8), (5.75, -1.0, 1.72), (5.78, -1.0, 1.58)], .12, t); kubus((2.0, 1.8, .16), (5.8, -1.0, .12), kayu('alas wadah', '#a8703f', '#6b4123', .8, 'X'), .03)
    with Kumpul() as w_: tanpa_bayang(wadah(.8, 1.55, .055, kaca('kaca penampung', '#fbfdff', 0, 1.45), (0, 0, 0), dasar=.08, bulat=.14)); tanpa_bayang(silinder(.735, .56, (0, 0, .09), kaca('air suling', '#d9f0fa', 0, 1.333), .005), silinder(.735, .3, (0, 0, .655), mat('minyak nilam', '#e39a22', .15, tembus=.5, ior=1.4), .005))
    induk(w_.isi, (5.8, -1.0, .2), (0, 0, 0), .8); bola(.055, (5.78, -1.0, 1.48), kaca('tetes', '#f0b04a', 0, 1.4), (1, 1, 1.4), 16)
    # daun nilam kering, karung, dan pekerja
    dn = [mat('nilam%d' % i, w, .85) for i, w in enumerate(('#8d8a45', '#a3914e', '#7b7a3c', '#b39a5c'))]; r = _acak(8)
    for _ in range(420): a, q = r.uniform(0, 6.3), r.random() ** .6; _daun(-7.0 + 1.65 * q * cos(a), .5 + 1.3 * q * sin(a), .12 + 1.15 * (1 - q) * r.uniform(.75, 1.05), r.uniform(.32, .5), dn[r.randrange(4)], (r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(0, 6.3)))
    _gundukan(-7.0, .5, 0, 1.6, 1.1, dn[2], .1, 4, 40)
    _tokoh(-4.85, -1.3, '#3f8f6a', '#4a3b30', dict(BERDIRI, leher=(.38, 1.68), siku=[(.95, 1.05), (.5, .8)], tangan=[(1.55, .8), (1.05, .4)], lutut=[(.3, -1.1), (-.25, -1.1)], kaki=[(.35, -2.3), (-.5, -2.25)], tunduk=.12), .15, 1.3, kulit='#9a6440'); antara((-3.95, -1.35, 2.25), (-3.0, -1.7, .75), .07, kayu('kayu bakar', '#8a5a38', '#56361f', 1, 'Z'))
    kubus((60, 40, .1), (0, 8, -.05), mat('tanah gubuk', '#a98b66', .97, benjol=.7, frek=6, jarak=.05, ragam=.4, gelap='#8a6e4c', frek2=1), 0); _pepohonan(); [bola(q, (x, y, q * .5), mat('semak', '#6aa54e', .9, benjol=.7, frek=4, jarak=.1), goyang=.2, seg=28) for x, y, q in ((-10.5, 7, 1.3), (-6.5, 8, 1.1), (6.5, 7.5, 1.2), (9.6, 7, 1.4), (.2, 8.6, 1.0))]
    _cerah((.4, .7, -.55), 2.9, '#b8a07c'); lampu((0, -8, 6), 420, 5, '#ffe6c4', (0, 0, 2)); kamera((-.9, -14.6, 5.6), (-.35, 0, 2.6), 33); return dict(terang=.15)

def _kemeja(x, y, z, w, u=1):
    """Kemeja terlipat."""
    m = mat('kemeja' + w, w, .9, benjol=.35, frek=50, jarak=.01); kubus((2.3 * u, 1.7 * u, .24), (x, y, z + .12), m, .1); return m
def k8s_kapur_barus():
    """Isi lemari: tiga kapur barus yang baru di piring kiri, dan tiga yang sudah tiga bulan di piring kanan."""
    k = kayu('lemari', '#c98d52', '#8f5c33', .5, 'X', .45, .3); kt = kayu('lemari tegak', '#c08449', '#87562f', .5, 'Z', .45, .3); kb = mat('kapur barus', '#ffffff', .38, sss=.55, lapis=.25)
    kubus((16, 5.4, .3), (0, .6, -.15), k, .04); [kubus((7.4, .3, 2.6), (s * 3.85, -1.95, -1.7), k, .06) for s in (-1, 1)]; [bola(.2, (s * 3.85, -2.3, -1.35), mat('kenop', '#c9983f', .28, logam=1), seg=24) for s in (-1, 1)]; kubus((16, .1, 3), (0, -1.8, -1.7), mat('celah', '#3a2415', .9), 0); kubus((16, .2, 9), (0, 3.1, 4.4), kayu('punggung lemari', '#a8703f', '#6f4626', .5, 'Z', .6, .1), 0); [kubus((.35, 5.4, 9), (s * 7.7, .6, 4.4), kt, .04) for s in (-1, 1)]; kubus((.24, 5.0, 9), (0, .7, 4.4), kt, .04)
    for x, daftar in ((-4.0, ('#3b6fc4', '#f6f1e4', '#d9493a', '#2f9e8a')), (4.0, ('#f0a02e', '#f6f1e4', '#5d6b85', '#7a4fc4'))):
        for i, w in enumerate(daftar): _kemeja(x - 1.75, 1.7, .02 + i * .27, w, 1.42); _kemeja(x + 1.8, 1.8, .02 + i * .27, daftar[(i + 2) % 4], 1.42)
    # baju yang digantung
    for i, (x, w) in enumerate(((-6.2, '#e9c46a'), (-5.1, '#3f8f6a'), (-4.0, '#c8553d'), (-2.9, '#8fb8de'), (-1.8, '#f6f1e4'), (1.8, '#7a4fc4'), (2.9, '#f6f1e4'), (4.0, '#2f6fb8'), (5.1, '#e58f6b'), (6.2, '#37606f'))): lembar(lambda i, j: ((.42 + .06 * sin(j * 9)) * (i - .5) * 2 * .9 + .05 * sin(j * 14), .9 * sin((i - .5) * 6) * .12, 2.05 + 6 * j), 24, 30, mat('gantung' + w, w, .92, benjol=.3, frek=40, jarak=.01), (x, 1.6, 0), tebal=.05)
    for x, R in ((-3.7, .46), (3.7, .2)):
        _piring(x, -1.0, 0, 1.6, '#cfe0ec'); r = _acak(int(R * 100))
        for i in range(3): a = 2 * pi * i / 3 + .5; bola(R, (x + .66 * cos(a), -1.0 + .58 * sin(a), .13 + R * .96), kb, (1, 1, 1 if R > .4 else .86), 40, goyang=.02 if R > .4 else .14, frek=1.6)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .5); lampu((-6, -9, 8), 1050, 3.5, '#fff0d8', (0, 0, .5)); lampu((7, -8, 5), 420, 5, '#dbe8ff', (0, 0, .8)); kamera((0, -11.6, 3.9), (0, 0, 1.0), 31); return dict(terang=.15)

def k8s_permen():
    """Permen cokelat warna-warni di piring dan stoples; satu yang hijau di depan."""
    W = ['#3fae49', '#7a3fa8', '#ef7d1a', '#2f7fd6', '#f2c81e', '#d6312b', '#6b3f22']; m = [mat('permen' + w, w, .16, lapis=1, sss=.1) for w in W]; r = _acak(12)
    def permen(x, y, z, i, rot=(0, 0, 0), u=1): return bola(.62 * u, (x, y, z), m[i], (1, 1, .52), 40, rot)
    _piring(-2.9, .6, 0, 3.0, '#f7f4ec', .13); isi = [(a * cos(b), a * sin(b)) for a, b in [(0, 0)] + [(1.12, 2 * pi * i / 6 + .3) for i in range(6)] + [(2.2, 2 * pi * i / 11) for i in range(11)]]
    for i, (a, b) in enumerate(isi): q = (a * a + b * b) ** .5; permen(-2.9 + a, .6 + b, .52 + .02 * q + (.12 if q > 2 else 0), i % 7, (r.uniform(-.12, .12), r.uniform(-.12, .12), 0))
    for i, (a, b) in enumerate(((-.62, -.3), (.55, -.42), (.05, .62), (-1.15, .75), (1.2, .6))): permen(-2.9 + a, .6 + b, 1.12 + .05 * (i % 2), (i * 3 + 1) % 7, (r.uniform(-.25, .25), r.uniform(-.25, .25), 0))
    tanpa_bayang(wadah(1.75, 3.7, .1, kaca('kaca stoples', '#fbfdff', 0, 1.48), (4.6, 1.6, 0), dasar=.18, bulat=.35))
    for z in range(6):
        for i in range(7 if z % 2 else 6): a = 2 * pi * i / (7 if z % 2 else 6) + z * .7; permen(4.6 + 1.0 * cos(a), 1.6 + 1.0 * sin(a), .5 + z * .47, r.randrange(7), (r.uniform(-.7, .7), r.uniform(-.7, .7), 0), .93)
        permen(4.6, 1.6, .5 + z * .47, r.randrange(7), (r.uniform(-.5, .5), r.uniform(-.5, .5), 0), .93)
    k = kayu('tutup stoples', '#c98d52', '#965f33', .8, 'X'); silinder(1.82, .42, (4.6, 1.6, 3.68), k, .08); bola(.3, (4.6, 1.6, 4.3), k)
    permen(1.15, -2.3, .33, 0, u=1.05); permen(2.75, -1.5, .6, 1, (1.1, .2, .3)); permen(-6.5, -1.3, .32, 2); permen(-5.6, -2.3, .32, 4); permen(6.9, -1.7, .32, 5); permen(-6.9, 2.6, .32, 3)
    _meja('#ecd3b0', '#d3b083'); kubus((60, .3, 26), (0, 9, 9), mat('dinding merah muda', '#e98f8a', .95), 0); kamera((-.4, -13.2, 5.6), (.35, 0, 1.15), 38); return dict(terang=.12)

def _tabung_darah(x, y, z, pisah, u=1, rot=(0, 0, 0), tutup='#7a4fc4'):
    """Tabung sampel bertutup. pisah: sel darahnya sudah turun, plasma kuning di atasnya."""
    r, h = .3, 2.5
    with Kumpul() as g:
        P = [(0, 0)] + [(r * sin(a), r - r * cos(a)) for a in [pi / 2 * i / 8 for i in range(1, 9)]]; tanpa_bayang(bubut(P + [(r, h), (r * .88, h), (r * .88, r)] + [(r * .88 * sin(a), r - r * .88 * cos(a)) for a in [pi / 2 * i / 8 for i in range(7, -1, -1)]], kaca('kaca tabung', '#fbfdff', 0, 1.46), seg=48))
        q = r * .86; D = [(0, r - q)] + [(q * sin(a), r - q * cos(a)) for a in [pi / 2 * i / 8 for i in range(1, 9)]]; merah = mat('sel darah', '#a5161c', .25, lapis=.5, sss=.1); H = 1.85; b = .3 + .45 * (H - .3)
        if pisah: bubut(D + [(q, b), (0, b)], merah, seg=40); silinder(q, .05, (0, 0, b), mat('lapisan putih', '#efe3cf', .5), .005, seg=40); silinder(q, H - b - .05, (0, 0, b + .05), mat('plasma', '#f0c14a', .2, sss=.3, tembus=.35, ior=1.34), .005, seg=40)
        else: bubut(D + [(q, H), (0, H)], merah, seg=40)
        silinder(r * 1.16, .5, (0, 0, h - .16), mat('tutup' + tutup, tutup, .5), .05, seg=40)
    return induk(g.isi, (x, y, z), rot, u)
def k8s_sentrifus():
    """Meja laboratorium: rak tabung darah yang sudah dan belum diputar, dan mesin sentrifus yang terbuka."""
    p = mat('badan mesin', '#eef1f5', .32, lapis=.6); g_ = mat('abu mesin', '#5d6675', .4, lapis=.3); X = 3.4
    kubus((6.2, 5.0, 2.0), (X, .8, 1.0), p, .45, seg=6); kubus((6.0, 4.8, .25), (X, .8, .14), g_, .1); bubut([(2.0, .02), (2.12, .1), (2.12, .2), (1.92, .24), (1.86, .1), (1.8, -.9), (0, -.9)], g_, (X, .7, 1.95)); silinder(2.0, .01, (X, .7, 2.0), mat('lubang', '#20242c', .5), 0)
    bubut([(0, 0), (.36, 0), (.42, .3), (1.1, .42), (1.55, .3), (1.6, .42), (1.12, .62), (.4, .66), (.34, .9), (0, .92)], _besi('#aeb6c4', .3), (X, .7, 1.98))
    for i in range(8): a = 2 * pi * i / 8 + .2; _tabung_darah(X + .98 * cos(a), .7 + .98 * sin(a), 2.0, True, .52, (0, .5, a)) if i in (0, 2, 4, 6) else silinder(.17, .05, (X + 1.12 * cos(a), .7 + 1.12 * sin(a), 2.4), mat('lubang', '#20242c', .5), .01)
    with Kumpul() as t: kubus((5.2, 4.4, .5), (0, 0, 2.2), p, .24, seg=6); silinder(1.75, .06, (0, 0, 1.92), g_, .02)
    induk(t.isi, (X, 3.1, 2.1), (-1.25, 0, 0));
    kubus((2.6, .08, .6), (X, -1.72, 1.2), g_, .03, (.0, 0, 0)); teks('3000', .4, (X - .5, -1.78, 1.2), pijar('angka mesin', '#7df0b0', 1.6), tebal=.004); [silinder(.13, .08, (X + .55 + i * .38, -1.74, 1.2), mat('tombol%d' % i, w, .4, lapis=.5), .02, (pi / 2, 0, 0)) for i, w in enumerate(('#37a06b', '#d9493a'))]
    # rak kayu
    k = mat('rak', '#3f8fd0', .4, lapis=.5)
    for z in (.12, 1.35): kubus((6.4, 1.3, .16), (-4.1, -.5, z), k, .05)
    for x in (-7.2, -1.0): kubus((.18, 1.3, 1.5), (x, -.5, .75), k, .05)
    for i, x in enumerate((-6.35, -5.25, -4.1, -2.95, -1.85)): _tabung_darah(x, -.5, .2, i < 3, 1.25, tutup='#7a4fc4' if i < 3 else '#d9493a')
    kubus((60, 40, .4), (0, 6, -.2), mat('meja lab', '#dfe5ec', .3, lapis=.5), .05); kubus((80, .3, 30), (0, 10, 10), mat('dinding lab', '#9cc7d8', .95), 0)
    for x in (-9, -3.2, 2.6, 8.4): kubus((5.4, .4, 3.6), (x, 9.7, 6.9), mat('lemari lab', '#f3f5f7', .5, lapis=.3), .06); kubus((.12, .1, .8), (x + 2.2, 9.42, 5.8), g_, .02)
    langit([(-1, '#c5ccd6'), (0, '#f3f7fd'), (1, '#ffffff')], .6); lampu((-7, -7, 10), 1200, 4, '#fff6e6', (0, 0, 1)); lampu((8, -5, 8), 500, 5, '#dbe8ff', (0, 0, 1)); kamera((-1.6, -15.2, 5.6), (-.55, 0, 2.05), 34); return dict(terang=.05)

def _kolam_bulat(x, y, r, w, keruh=0):
    """Kolam pengendap bundar dengan jembatan penyapu."""
    c = mat('beton', '#d3cfc6', .85, benjol=.3, frek=6); wadah(r, 1.0, .26, c, (x, y, 0), dasar=.3, bulat=.05); silinder(r - .27, .05, (x, y, .74), mat('air' + w, w, .05, lapis=1, benjol=.15, frek=4, jarak=.02), 0)
    b = mat('jembatan', '#2f6fb8', .4, lapis=.5); kubus((r * 2 + .5, .42, .1), (x, y, 1.12), b, .02, (0, 0, .5)); silinder(.42, 1.35, (x, y, .3), c, .04)
    for s in (-.19, .19):
        for t in [i / 8 for i in range(9)]: q = (t - .5) * (2 * r); antara((x + q * cos(.5) - s * sin(.5), y + q * sin(.5) + s * cos(.5), 1.15), (x + q * cos(.5) - s * sin(.5), y + q * sin(.5) + s * cos(.5), 1.5), .02, b)
        antara((x - r * cos(.5) - s * sin(.5), y - r * sin(.5) + s * cos(.5), 1.5), (x + r * cos(.5) - s * sin(.5), y + r * sin(.5) + s * cos(.5), 1.5), .025, b)
def k8s_instalasi():
    """Instalasi pengolahan air: sungai cokelat di kiri, kolam pengendap, bak saringan pasir, dan bak air bersih di kanan."""
    lembar(lambda i, j: (-17.6 + 6.0 * i + 1.3 * sin(j * 5), -12 + 48 * j, .02), 20, 90, mat('sungai', '#a8743c', .42, lapis=.15, benjol=.35, frek=2, jarak=.04)); _padang('#93c06c', '#74a653', -.12)
    for y in (-3, 1.6): kubus((3.4, .28, .3), (-9.0, y, .25), mat('pipa besar', '#4a86b8', .4, lapis=.5), .13)
    kubus((2.2, 5.8, 1.9), (-10.3, -.7, .95), mat('rumah pompa', '#f1e6cf', .85), .05); kubus((2.6, 6.2, .22), (-10.3, -.7, 2.0), mat('atap pompa', '#b9573a', .7), .05)
    _kolam_bulat(-5.6, -2.0, 2.7, '#a98f5c'); _kolam_bulat(-4.6, 5.2, 2.7, '#8f9f6a')
    c = mat('beton', '#d3cfc6', .85, benjol=.3, frek=6)
    for i in range(4):
        for j in range(2):
            x, y = .1 + i * 1.75, -2.2 + j * 5.4; kubus((1.7, 5.0, .9), (x, y, .45), c, .03); kubus((1.4, 4.7, .1), (x, y, .88), mat('air saring', '#6fb6b4' if j else '#7fae98', .05, lapis=1, benjol=.12, frek=4, jarak=.02), 0)
    kubus((7.2, .5, .12), (2.7, .5, 1.02), mat('jalan setapak', '#b9b4a8', .9), .02); kubus((5.0, 9.0, 1.1), (10.6, .6, .55), c, .05); kubus((4.6, 8.6, .1), (10.6, .6, 1.07), mat('air bersih', '#2f9fe0', .04, lapis=1, benjol=.15, frek=3, jarak=.02), 0)
    kubus((5.6, 3.2, 3.2), (3.0, 9.6, 1.6), mat('kantor', '#f6f1e4', .85), .05); kubus((6.0, 3.6, .3), (3.0, 9.6, 3.3), mat('atap kantor', '#2f6fb8', .5, lapis=.3), .06); [kubus((.8, .1, .9), (.9 + i * 1.4, 7.98, 1.8), mat('kaca jendela', '#7fb6dc', .1, lapis=1), .02) for i in range(4)]
    bubut([(1.0, 0), (.42, .5), (.36, 4.8), (.5, 5.1), (1.5, 5.9), (1.55, 7.1), (1.2, 7.5), (0, 7.8)], mat('menara air', '#e8eef4', .5, lapis=.4), (12.6, 9.0, 0)); bubut([(1.57, 6.2), (1.58, 6.7), (1.56, 6.71)], mat('pita menara', '#2f6fb8', .5), (12.6, 9.0, 0))
    _tokoh(7.3, -3.6, '#f0a02e', '#33415c', putar=2.2, s=.85); bubut([(.4, 0), (.38, .1), (.28, .26), (0, .36)], mat('helm proyek', '#f3f4f4', .3, lapis=.8), (7.28, -3.6, 2.2)); [pohon(x, y, 0, s) for x, y, s in ((-8.2, 12, 1.5), (8.2, 13.5, 1.6), (-3, 14, 1.7), (17.5, 6, 1.5), (-22, 6, 1.7), (-21, 14, 2), (14.5, 16, 1.8), (2, 18, 1.8))]; [cemara(x, 27, 0, 7) for x in (-18, -9, 0, 9, 18, 27)]
    _cerah((.45, .6, -.72), 3.1); kamera((-3.8, -20.5, 11.2), (-.7, 1.4, .8), 34); return dict(terang=.1)

# ---------- Cerita penemuannya: kromatografi ----------
def _statif_kayu(x, y, h, lengan):
    k = kayu('statif tua', '#8a5a38', '#56361f', 1, 'Z', .5, .25); kubus((1.9, 1.4, .18), (x, y, .09), kayu('alas statif', '#8a5a38', '#56361f', 1, 'X', .5, .25), .04); antara((x + .55, y, .1), (x + .55, y, h), .07, k); [(antara((x + .55, y, z), (x - .22, y, z), .05, k), bubut([(.3, -.09), (.36, -.09), (.36, .09), (.3, .09), (.3, -.09)], mat('kuningan', '#c9983f', .28, logam=1), (x - .5, y, z))) for z in lengan]
def k8s_cerita_kolom():
    """Tahun 1906: tabung kaca berisi serbuk kapur; sari daun hijau terpisah menjadi cincin-cincin warna."""
    _statif_kayu(.5, 0, 5.4, (2.35, 4.35)); X = 0; W = [('kapur', '#f6f3ea'), ('jingga', '#e9a33a'), ('kapur', '#f6f3ea'), ('kuning', '#ecd24a'), ('kapur', '#f6f3ea'), ('hijau biru', '#2f8f7a'), ('hijau kuning', '#8fae3a'), ('kapur', '#f1f0de')]; T = [1.45, .22, .32, .26, .3, .3, .28, .22]; z = 1.55
    for (n, w), t in zip(W, T): silinder(.232, t, (X, 0, z), mat('serbuk ' + n, w, .95, benjol=.3, frek=40, jarak=.01), 0); z += t
    silinder(.232, .5, (X, 0, z), kaca('pelarut hijau', '#8fbf4a', 0, 1.4), .004); tanpa_bayang(bubut([(.06, .55), (.06, 1.2), (.27, 1.5), (.27, 5.35), (.33, 5.42), (.30, 5.46), (.24, 5.36), (.24, 1.52), (.035, 1.22), (.035, .55), (.06, .55)], kaca('kaca kolom', '#fbfdff', 0, 1.46), (X, 0, 0)))
    tanpa_bayang(bubut([(0, 0), (.5, 0), (.56, .06), (.2, .72), (.16, 1.0), (.2, 1.04), (.13, 1.0), (.17, .72), (.5, .1), (0, .06)], kaca('kaca labu', '#fbfdff', 0, 1.46), (X, 0, 0))); tanpa_bayang(bubut([(0, .07), (.48, .1), (.4, .26), (0, .26)], kaca('tampungan', '#f3d98a', 0, 1.35), (X, 0, 0)))
    # lumpang, daun, buku, botol
    bubut([(0, 0), (.6, 0), (.62, .1), (.5, .2), (.86, .85), (.9, .95), (.82, .95), (.55, .35), (0, .3)], _keramik('#efe9da'), (-2.35, -.5, 0)); kapsul_ = antara((-2.5, -.5, .5), (-1.55, -.75, 1.75), .1, _keramik('#e4dcc8'), .16); r = _acak(3); dn = [mat('daun segar%d' % i, w, .6) for i, w in enumerate(('#4f9a45', '#3f8a3c', '#67ad52'))]
    [_daun(-2.35 + r.uniform(-.45, .45), -.5 + r.uniform(-.4, .4), .7 + r.uniform(0, .2), .7, dn[i % 3], (r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(0, 6.3))) for i in range(12)]; [_daun(-3.6 + r.uniform(-.7, .7), -1.7 + r.uniform(-.35, .35), .1 + r.uniform(0, .12), .85, dn[i % 3], (r.uniform(-.3, .3), r.uniform(-.3, .3), r.uniform(0, 6.3))) for i in range(9)]
    with Kumpul() as g: buku((0, 0, 0), (1.6, 1.15, .24), '#7b3b2e', .2); buku((.05, .05, .24), (1.45, 1.05, .2), '#2f5a52', -.12)
    induk(g.isi, (3.0, .7, 0), (0, 0, -.2), 1.25)
    for x, y, w, h in ((2.1, 1.9, '#7a4a24', 1.5), (4.3, 2.0, '#2f6f5a', 1.8), (-1.5, 2.3, '#5d6b85', 1.6)): bubut([(0, 0), (.42, 0), (.45, .06), (.45, h * .6), (.16, h * .78), (.16, h), (.2, h), (.2, h + .06), (0, h + .06)], kaca('botol' + w, w, .02, 1.45), (x, y, 0)); silinder(.15, .22, (x, y, h + .02), mat('gabus', '#c49a6a', .9), .03)
    silinder(.55, .02, (2.7, -1.2, 0), mat('kapur tumpah', '#f6f3ea', .95), .005); _gundukan(2.7, -1.2, .02, .5, .3, mat('serbuk kapur', '#fbf9f2', .95, benjol=.5, frek=20), .1)
    _meja_tua(); kubus((40, .3, 20), (0, 5, 8), mat('dinding tua', '#5f7a74', .95), 0); kubus((3.0, .12, 4.0), (-4.2, 4.8, 4.6), pijar('jendela', '#ffe9bd', 2.2), .03); [kubus((3.2, .16, .14), (-4.2, 4.7, z), kayu('kusen', '#6b4123', '#432815', 1, 'X'), .02) for z in (2.55, 4.6, 6.65)]; [kubus((.14, .16, 4.2), (x, 4.7, 4.6), kayu('kusen', '#6b4123', '#432815', 1, 'Z'), .02) for x in (-5.75, -4.2, -2.65)]
    langit([(-1, '#3a3228'), (0, '#a89880'), (1, '#e8dcc4')], .55); lampu((-6, -5, 8), 900, 3, '#ffe2ae', (0, 0, 2)); lampu((6, -6, 6), 300, 4, '#ffd9a0', (0, 0, 2)); kamera((-.5, -11.6, 3.9), (.1, 0, 2.55), 40); return dict(terang=.42)

def _kertas_noda(noda, w, h, pos, rot=0, serat='#f4efe0'):
    """Selembar kertas saring tergantung dengan bercak warna. noda: [(x, z, rx, rz, warna)] dari tengah kertas."""
    with Kumpul() as g:
        kubus((w, .02, h), (0, 0, 0), mat('kertas saring', serat, .95, benjol=.25, frek=30, jarak=.005), 0)
        for x, z, a, b, c in noda: bola(1, (x, -.012, z), mat('noda' + c, c, .95), (a, .004, b), 28)
    return induk(g.isi, pos, (0, 0, rot))
def k8s_cerita_kertas():
    """Tahun 1944: lembar kertas saring tergantung di peti kaca, bercak-bercak warna terpisah di atasnya."""
    k = kayu('rangka peti', '#a8703f', '#6b4123', 1, 'X', .5, .2); kz = kayu('rangka tegak', '#a8703f', '#6b4123', 1, 'Z', .5, .2)
    for x in (-2.6, 2.6):
        for y in (-1.0, 1.0): antara((x, y, .1), (x, y, 5.0), .085, kz)
    for z in (.15, 5.0):
        for y in (-1.0, 1.0): kubus((5.4, .2, .2), (0, y, z), k, .03)
        for x in (-2.6, 2.6): kubus((.17, 1.86, .17), (x, 0, z), kayu('rangka samping', '#a8703f', '#6b4123', 1, 'Y', .5, .2), .03)
    tanpa_bayang(kubus((5.0, .04, 4.7), (0, 1.0, 2.6), kaca('kaca peti', '#fbfdff', 0, 1.1), 0)); kubus((4.6, .5, .3), (0, 0, 4.62), _keramik('#e8eef0'), .06); kubus((4.4, .3, .05), (0, 0, 4.77), mat('pelarut', '#8fc4cf', .05, lapis=1), 0); kubus((4.6, .7, .22), (0, 0, .36), _keramik('#e8eef0'), .05)
    U = '#7d4fa6'; _kertas_noda([(-1.3, 1.45, .13, .11, U), (-.5, .95, .16, .15, U), (-1.35, .35, .15, .14, '#9466b8'), (.35, .5, .17, .15, U), (.1, -.25, .15, .13, '#c9803a'), (1.0, -.05, .17, .16, U), (-.6, -.55, .14, .13, U), (1.35, -.95, .19, .17, '#8a5cb0'), (.5, -1.2, .18, .16, U), (-.2, 1.5, .1, .09, '#8a5cb0')], 3.7, 4.05, (0, -.02, 2.62))
    # gulungan wol, pinset, botol
    for x, y, r, w in ((-4.3, -.7, .75, '#f1e8d6'), (-5.2, .8, .62, '#e6d9c0'), (-3.6, -2.0, .5, '#f6efe0')):
        o = bola(r, (x, y, r * .95), mat('wol' + w, w, .97, sss=.2, benjol=.6, frek=26, jarak=.03), goyang=.04)
        for i in range(16): a, b = i * .5, i * .9; m_ = Euler((a, b, i)).to_matrix(); pipa([tuple(Vector((x, y, r * .95)) + m_ @ Vector((r * 1.0 * cos(t), r * 1.0 * sin(t), .12 * r * sin(3 * t)))) for t in [2 * pi * j / 26 for j in range(26)]], .035, mat('benang' + w, campur(w, '#b8a684', .25), .95), siklik=True, sisi=3)
    for x, y, w, h in ((3.8, -.9, '#6b3f22', 1.7), (4.9, .2, '#2f6f8a', 2.0), (4.0, 1.0, '#7a4a24', 1.5)): bubut([(0, 0), (.45, 0), (.5, .06), (.5, h * .58), (.17, h * .76), (.17, h), (.22, h), (.22, h + .06), (0, h + .06)], kaca('botol' + w, w, .02, 1.45), (x, y, 0)); silinder(.16, .24, (x, y, h + .02), mat('gabus', '#c49a6a', .9), .03); kubus((.6, .02, .42), (x, y - .5, h * .34), mat('etiket', '#f3ead2', .9), .0)
    _meja_tua(); kubus((40, .3, 20), (0, 5, 8), mat('dinding 1944', '#8f9a86', .95), 0); langit([(-1, '#4a4438'), (0, '#c9c0aa'), (1, '#eef0ea')], .6); lampu((-6, -6, 8), 900, 3, '#fff0cf', (0, 0, 2.5)); lampu((6, -6, 7), 420, 4, '#ffe2b4', (0, 0, 2)); kamera((-.6, -11.8, 4.0), (0, 0, 2.35), 38); return dict(terang=.15)

def k8s_cerita_medali():
    """Tahun 1952: medali emas polos di kotak beludru, di sebelah pita kertas dengan bercak warna."""
    em = mat('emas', '#e0b04a', .22, logam=1); kubus((3.6, 3.4, .5), (-1.5, .2, .25), mat('kotak medali', '#6d1f2a', .7, benjol=.2, frek=40), .1); kubus((3.1, 2.9, .04), (-1.5, .2, .51), mat('beludru', '#8f2433', .97, sss=.1, benjol=.4, frek=60), .02); bubut([(0, .1), (1.02, .1), (1.06, .16), (1.12, .16), (1.18, .12), (1.18, .02), (1.12, 0), (0, 0)], em, (-1.5, .2, .53))
    # hiasan medali: dua ranting daun mengelilingi tabung reaksi, tanpa meniru medali sungguhan
    for s in (-1, 1):
        for i in range(8): a = -pi / 2 + s * (.35 + i * .33); bola(.13, (-1.5 + .82 * cos(a), .2 + .82 * sin(a), .64), em, (1.25, .5, .22), 20, (0, 0, a + s * 1.1))
    antara((-1.5, -.2, .65), (-1.5, .62, .65), .13, em, tumpul=.05); bola(.13, (-1.5, -.2, .65), em, seg=20); kubus((.42, .07, .1), (-1.5, .62, .66), em, .02)
    with Kumpul() as t: kubus((3.7, .3, 3.4), (0, 0, 1.7), mat('kotak medali', '#6d1f2a', .7, benjol=.2, frek=40), .1); kubus((3.2, .04, 2.9), (0, -.16, 1.7), mat('satin', '#f3ead8', .55, benjol=.2, frek=6), .02)
    induk(t.isi, (-1.5, 1.95, .45), (-.5, 0, 0))
    P = [[(0, -1.1, .11, .12, '#2f6fd0'), (0, .1, .13, .15, '#d9493a'), (0, 1.1, .12, .13, '#f0b42e')], [(0, -.5, .12, .14, '#7a4fc4'), (0, .75, .13, .14, '#37a06b')], [(0, -1.2, .12, .13, '#37a06b'), (0, -.1, .12, .14, '#ef7d1a'), (0, .9, .12, .12, '#d6458a')]]
    for i, q in enumerate(P): o = _kertas_noda(q, .72, 3.6, (2.5 + i * 1.05, .3 - i * .1, .06 + i * .012), 0); o.rotation_euler = (-pi / 2, 0, -.18 + i * .12)
    _meja_tua(); kubus((40, .3, 20), (0, 6, 8), mat('dinding biru tua', '#2f4a63', .95), 0); langit([(-1, '#3a3630'), (0, '#a8a294'), (1, '#eef0f4')], .5); lampu((-5, -5, 8), 800, 2.5, '#ffe9c0', (-1, 0, .5)); lampu((6, -6, 7), 420, 4, '#ffe2b4', (1, 0, .5)); lampu((0, 3.5, 7), 260, 3, '#fff6e4', (-1, 0, .6)); kamera((.3, -10.2, 7.0), (.5, .55, 1.05), 41); return dict(terang=.15)
