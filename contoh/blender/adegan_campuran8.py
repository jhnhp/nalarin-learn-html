"""Adegan IPA 6 Kelas 8, Pemisahan Campuran: k8s_* gambar pembuka 1440 x 760 dan cerita 1200 x 800, k8_* benda untuk alat dan diagram."""
import math
from kit import *
from adegan_fisika import pohon, cemara, buku
from adegan_gerak import orang
from adegan_sampul8 import _padang, _pepohonan, _meja, _dinding, _tokoh, BERDIRI
from adegan_gelombang8 import _cerah, _meja_tua, _terang, _pelat, halus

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

# ---------- benda untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG ----------
def _kaca_tembus():
    """Kaca di gambar berlatar tembus ikut tembus pandang, jadi cairan yang digambar kode bisa ditaruh di belakangnya."""
    sc.cycles.film_transparent_glass = True; sc.cycles.film_transparent_roughness = .3
def _lab(kuat=2.4): _terang(kuat); lampu((-12, -16, 16), 2400, 8, '#ffffff', (0, 0, 0)); _kaca_tembus()
def _kc(): return kaca('kaca alat', '#fbfdff', 0, 1.46)
def _lengkung(P, n=8):
    """Kurva halus (Catmull-Rom) lewat titik-titik P."""
    Q = [P[0], *P, P[-1]]; H = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): t = i / n; H.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return H + [P[-1]]
def _selubung(P, tebal, m, pos=(0, 0, 0), seg=96, rot=(0, 0, 0)):
    """Kulit kaca setebal `tebal` dari profil luar P (r, z), dari bawah ke atas."""
    return bubut(P + [(max(r - tebal, .02), z) for r, z in reversed(P)] + [P[0]], m, pos, seg=seg, rot=rot)
def _air_padat(nama='air alat', w='#7cc4ea', alfa=.5): return mat(nama, w, .08, lapis=1, alfa=alfa)
def _tiang(x, y, h, z=0, alas=(7, 6)):
    """Statif besi: alas dan batang."""
    kubus((*alas, .7), (x, y, z + .35), mat('alas statif', '#4a5468', .45, lapis=.4), .2); antara((x, y, z + .5), (x, y, z + h), .28, _besi('#b7bdc8')); bola(.36, (x, y, z + h), _besi('#b7bdc8'), seg=24)
def _jepit(x, y, z, x2): b = _besi('#8f97a5', .3); antara((x - .9 * (1 if x2 > x else -1), y, z), (x2, y, z), .2, b); kubus((1.1, 1.1, 1.1), (x, y, z), mat('mur statif', '#24304f', .5, lapis=.3), .2)

def _panggung_gelap(z=7.4):
    kubus((80, 30, 1), (0, 5, -.5), kayu('meja gelap', '#6b5240', '#443226', .5, 'X', .5, .2), .05); kubus((90, .3, 60), (0, 12, 10), mat('dinding gelap', '#2a3654', .95), 0); langit([(-1, '#1a2233'), (0, '#3a4a6e'), (1, '#5a6c96')], .75)
    for x in (-24, 24): o = kubus((.4, 8, 26), (x, -3, 9), pijar('pinggir', '#cfe0ff', 5.5), 0); o.visible_camera = False
    lampu((-14, -16, 24), 2600, 7, '#dfe8ff', (0, 0, 4)); lampu((14, 8, 20), 2600, 6, '#9fb9ff', (0, 0, 5)); lampu((6, -20, 8), 520, 9, '#ffe9cf', (0, 0, 5)); kamera_datar(36, 8, (0, 0, z)); return dict(terang=.55)
def _tiga(isi, saring=False):
    """Tiga gelas di ruang gelap (pusat x = 6,6; 18,6; 30,6), masing-masing dengan senter di kirinya. Sorotnya setinggi z = 4,2."""
    h = mat('badan senter', '#e0a22e', .35, lapis=.6); g = mat('kepala senter', '#2b3346', .4, lapis=.5); k = kayu('balok senter', '#8a6a4a', '#5d442c', .6, 'X', .6, .1)
    for i, x in enumerate((-11.4, .6, 12.6)):
        _gelas((x, 0, .02), 2.3, 9.6 if not saring else 7.6, 0); b, m = isi[i]
        kubus((2.8, 2.0, 3.35), (x - 4.7, 0, 1.68), k, .12); antara((x - 6.2, 0, 4.2), (x - 4.2, 0, 4.2), .58, h, tumpul=.08); antara((x - 4.3, 0, 4.2), (x - 3.4, 0, 4.2), .6, g, .92, tumpul=.05); silinder(.8, .04, (x - 3.42, 0, 4.2), mat('lensa senter', '#dfe8f2', .1, lapis=1), .01, (0, pi / 2, 0))
        r = 2.3 * .925; z = .02 + 2.3 * .165; tinggi = 7.4 if not saring else 4.6
        for (t, w) in b: silinder(r, t * tinggi, (x, 0, z), w, .01); z += t * tinggi
        if saring:
            _selubung([(.32, 6.0), (.32, 8.3), (.5, 8.9), (2.75, 13.0), (2.85, 13.2)], .1, kaca('kaca corong gelap', '#fbfdff', 0, 1.46), (x, 0, 0)); bubut([(.02, 9.1), (2.5, 13.15), (2.42, 13.15), (.02, 9.25)], mat('kertas saring %d' % i, m, .95, benjol=.2, frek=8), (x, 0, 0), a0=.06, a1=pi - .06, seg=48)
            if i == 2: bubut([(.02, 9.28), (1.42, 11.55), (1.1, 11.75), (.02, 11.9)], mat('lumpur basah', '#7a5230', .55, benjol=.5, frek=5), (x, 0, 0), a0=0, a1=pi, seg=40)
    return _panggung_gelap()
def _bahan_tiga(): return _bening('air gula', '#f4fbff'), mat('air susu', '#dfe7ee', .35, sss=.4, tembus=.35, ior=1.34), mat('air lumpur', '#8f6538', .4, sss=.15)
def k8_tiga_gelas():
    """Baru diaduk: air gula, air bersusu, dan air lumpur. 36 x 19 satuan."""
    a, b, c = _bahan_tiga(); return _tiga([([(1, a)], 0), ([(1, b)], 0), ([(1, c)], 0)])
def k8_tiga_gelas_endap():
    """Satu jam kemudian: hanya lumpurnya yang turun ke dasar. 36 x 19 satuan."""
    a, b, c = _bahan_tiga(); return _tiga([([(1, a)], 0), ([(1, b)], 0), ([(.16, mat('endapan', '#6f4b28', .6, benjol=.4, frek=4)), (.84, mat('air agak keruh', '#e9dcc2', .06, tembus=.9, ior=1.333))], 0)])
def k8_tiga_saring():
    """Ketiganya disaring dengan kertas saring: hanya lumpur yang tertinggal di kertas. 36 x 19 satuan."""
    a, b, c = _bahan_tiga(); return _tiga([([(1, a)], '#f3f1e8'), ([(1, b)], '#f0efe9'), ([(1, mat('air tersaring', '#f2ead8', .05, tembus=.93, ior=1.333))], '#d9c3a0')], True)

def _kotak_sel(n, w): return [(i - (n - 1) / 2) * w for i in range(n)]
def k8_zat():
    """Kawat tembaga, gula pasir, gembok kuningan, dan bongkahan beton. Empat kotak 9 x 11; 1,7 satuan paling bawah kosong untuk namanya."""
    X = _kotak_sel(4, 9); t = mat('tembaga', '#d5804a', .22, logam=1); N = 7
    pipa([(X[0] + (2.7 + .06 * sin(a * 3)) * cos(a), (2.7) * sin(a) * .9, -3.1 + a / (2 * pi) * .62) for a in [2 * pi * N * i / 260 for i in range(261)]] + [(X[0] + 3.1, .4, 1.6), (X[0] + 3.6, 1.0, 2.6)], .29, t)
    bubut([(0, -3.6), (1.7, -3.6), (1.9, -3.3), (2.9, -2.2), (3.5, -.4), (3.55, -.2), (3.35, -.2), (2.7, -1.9), (1.6, -2.9), (0, -3.0)], _keramik('#5b86d6'), (X[1], 0, 0)); _gundukan(X[1], 0, -.75, 3.2, 2.0, mat('gula', '#ffffff', .8, sss=.3, benjol=.8, frek=7, jarak=.12), .1, 6)
    k = mat('kuningan', '#d9ab45', .22, logam=1); kubus((4.6, 1.9, 3.9), (X[2], 0, -1.6), k, .45, seg=5); pipa([(X[2] - 1.45, 0, .2), (X[2] - 1.45, 0, 1.6), (X[2] - 1.35, 0, 2.9), (X[2], 0, 3.7), (X[2] + 1.35, 0, 2.9), (X[2] + 1.45, 0, 1.6), (X[2] + 1.45, 0, .2)], .36, _besi('#d3d8e0', .15)); silinder(.5, .08, (X[2], -.97, -1.5), mat('lubang kunci', '#5a4118', .6), .02, (pi / 2, 0, 0)); kubus((.3, .1, .9), (X[2], -.99, -1.95), mat('lubang kunci', '#5a4118', .6), .02)
    r = _acak(6); b = mat('beton', '#b9b5ab', .95, benjol=.8, frek=4, jarak=.08, ragam=.4, gelap='#97938a', frek2=1.2); bola(3.1, (X[3], 0, -.6), b, (1.12, .9, .95), 64, goyang=.34, frek=1.3)
    for i in range(26): a, c = r.uniform(-1.1, 1.1), r.uniform(-1.0, 1.0); d = Vector((sin(a) * cos(c), -cos(a) * cos(c), sin(c))); p = Vector((d.x * 3.45, d.y * 2.75, d.z * 2.9)) * r.uniform(.9, 1.0); bola(r.uniform(.28, .62), (X[3] + p.x, p.y, p.z - .6), mat('batu beton%d' % (i % 3), ('#6f7480', '#8a6a4e', '#d8d2c4')[i % 3], .7, benjol=.3, frek=4), (1.2, .7, .9), 20, (r.uniform(0, 3), r.uniform(0, 3), 0), .25)
    _terang(2.6); kamera_datar(36, 16, (0, 0, -.9)); return dict(tembus=True)

def k8_gelas_besar():
    """Gelas kimia besar kosong, 16 x 16 satuan. Dasarnya di y = 15, bibirnya di y = 2, dinding dalamnya x = 2,3 sampai 13,7."""
    tanpa_bayang(wadah(6, 13, .26, _kc(), (0, 0, 0), dasar=.35, bulat=.8, bibir=.3)); _lab(); kamera_datar(16, 4, (0, 0, 7)); return dict(tembus=True)
def k8_gula():
    """Tiga gula batu, gundukan gula pasir, gundukan gula halus, dan sendok berdiri. Empat kotak 8 x 5; alasnya 0,4 satuan dari tepi bawah."""
    X = _kotak_sel(4, 8); g = mat('gula batu', '#ffffff', .75, sss=.3, benjol=.7, frek=6, jarak=.1); z = -2.1; [kubus((1.9, 1.9, 1.9), (X[0] + a, b, z + c), g, .18, (0, 0, q)) for a, b, c, q in ((-1.35, 0, .95, .3), (1.25, .2, .95, -.35), (-.1, .1, 2.85, .15))]
    _gundukan(X[1], 0, z, 3.4, 2.6, mat('gula pasir', '#ffffff', .8, sss=.25, benjol=.9, frek=9, jarak=.14), .08, 9, 90); _gundukan(X[2], 0, z, 3.4, 2.5, mat('gula halus', '#ffffff', .95, sss=.3, benjol=.25, frek=5, jarak=.06), .02, 3, 90, 1.7)
    b = _besi('#d3d8e0', .2)
    with Kumpul() as s: lembar(lambda i, j: ((i - .5) * 1.9 * max(0, 1 - ((j - .5) * 2) ** 2) ** .5, .55 * (((i - .5) * 2) ** 2 * max(0, 1 - ((j - .5) * 2) ** 2) + ((j - .5) * 2) ** 2) - .55, (j - .5) * 2.9), 20, 26, b, tebal=.1); pipa([(0, -.02, 1.35), (0, .1, 2.0), (0, .05, 3.2), (0, 0, 5.6)], .15, b, ujung=lambda t: .8 + 1.0 * t ** 3)
    induk(s.isi, (X[3] - 2.2, 0, -.9), (0, rad(62), 0), .95); _terang(2.6); kamera_datar(32, 8); return dict(tembus=True)
def k8_timbangan():
    """Timbangan digital, 36 x 8 satuan. Atas piringannya di y = 3,7; layarnya x = 14 sampai 22, y = 4,9 sampai 6,7."""
    b = mat('badan timbangan', '#eef1f5', .35, lapis=.6); kubus((23, 9, 2.7), (0, 0, 1.45), b, .7, seg=6); kubus((22, 8.4, .4), (0, 0, .15), mat('kaki', '#4a5468', .6), .1); silinder(7.6, .5, (0, .3, 2.78), _besi('#c9ced8', .22), .14, seg=96); kubus((8.2, .3, 1.75), (0, -4.42, 1.5), mat('layar', '#17241f', .15, lapis=1), .1); [silinder(.45, .25, (x, -4.5, 1.5), mat('tombol' + w, w, .4, lapis=.5), .06, (pi / 2, 0, 0)) for x, w in ((6.2, '#37a06b'), (7.8, '#8f97a5'))]
    _terang(2.5); kamera_datar(36, 8, (0, 0, 3)); return dict(tembus=True)

def k8_ayakan_dapur():
    """Ayakan yang dibelah di atas nampan, 36 x 24 satuan. Kawatnya digambar kode di y = 10,3 antara x = 5,4 dan 30,6; dasar nampan di y = 22,6."""
    k = kayu('bingkai ayakan', '#d8a262', '#a9733c', .5, 'Z', .5, .2); kd = kayu('bingkai belakang', '#c08a4c', '#8f5f30', .5, 'X', .6, .1)
    for s in (-1, 1): kubus((1.3, 5.6, 6.6), (s * 13.25, 0, 16.7), k, .18)
    kubus((25.4, .5, 6.6), (0, 2.6, 16.7), kd, .06); n = _besi('#c3c9d3', .35); nd = _besi('#a5acb8', .4)
    kubus((31, 8, .5), (0, 0, 1.1), n, .12); [kubus((.5, 8, 3.8), (s * 15.4, 0, 2.7), n, .12) for s in (-1, 1)]; kubus((31, .5, 3.8), (0, 3.9, 2.7), nd, .12); kubus((31, .4, .9), (0, -4, 1.4), n, .12); _terang(2.5); kamera_datar(36, 6, (0, 0, 12)); return dict(tembus=True)
def k8_butir():
    """Biji jagung, kacang hijau, dan kristal gula. Tiga kotak 4 x 4."""
    X = _kotak_sel(3, 4); o = bola(1.55, (X[0], 0, .1), mat('jagung', '#f4b223', .3, lapis=.5, sss=.2), (1.0, .7, 1.12), 48); o.scale = (1, 1, 1)
    for v in o.data.vertices: q = (v.co.z + 1.7) / 3.4; v.co.x *= .62 + .5 * q; v.co.z -= .28 * max(0, 1 - (v.co.x / .9) ** 2) * (v.co.z > 1.0)
    bola(.5, (X[0], -.1, -1.42), mat('pangkal jagung', '#f7e7bd', .6), (1, .8, .7), 24); bola(1.3, (X[1], 0, 0), mat('kacang hijau', '#6f9b3c', .35, lapis=.4), (1.28, 1, 1), 40); kubus((.75, .1, .22), (X[1], -1.3, .1), mat('mata kacang', '#f0eed8', .7), .05); kubus((2.3, 2.3, 2.3), (X[2], 0, 0), mat('kristal gula', '#ffffff', .1, lapis=1, alfa=.86), .16, (.35, .3, .5)); _terang(2.6); kamera_datar(12, 8); return dict(tembus=True)
def k8_logam():
    """Paku, klip, koin 1.000, baut, kaleng aluminium, koin 500, kawat tembaga, dan penghapus. Delapan kotak 6 x 6."""
    X = _kotak_sel(8, 6); b = _besi('#c3c9d4', .25); antara((X[0] - 2.2, 0, -1.7), (X[0] + 1.75, 0, 1.55), .24, b); antara((X[0] + 1.7, 0, 1.51), (X[0] + 1.95, 0, 1.72), .62, b); antara((X[0] - 2.65, 0, -2.07), (X[0] - 2.15, 0, -1.66), .02, b, .24, tumpul=.001)
    x = X[1]; pipa([(x - 1.1, 0, -1.2), (x - 1.1, 0, 1.4), (x - .8, 0, 2.3), (x, 0, 2.5), (x + .8, 0, 2.3), (x + 1.1, 0, 1.4), (x + 1.1, .02, -1.5), (x + .75, .02, -2.3), (x + .1, .02, -2.5), (x - .55, .02, -2.3), (x - .8, .02, -1.5), (x - .8, -.05, .9), (x - .5, -.05, 1.55), (x, -.05, 1.7), (x + .5, -.05, 1.55), (x + .72, -.05, .9), (x + .72, -.05, -1.0)], .17, b)
    for x, w, t in ((X[2], '#d9dde5', '1000'), (X[5], '#eceef2', '500')):
        m = mat('koin' + t, w, .28, logam=.9); silinder(2.3, .32, (x, .16, 0), m, .08, (pi / 2, 0, 0), 96); bubut([(2.0, 0), (2.26, 0), (2.26, .1), (2.0, .1), (2.0, 0)], m, (x, -.16, 0), rot=(pi / 2, 0, 0)); teks(t, 1.25 if len(t) > 3 else 1.6, (x, -.2, 0), mat('angka koin', '#5b6474', .5), tebal=.03)
    x = X[3]; bubut([(0, 0), (1.05, 0), (1.2, .12), (1.2, .9), (1.05, 1.02), (0, 1.02)], b, (x, 0, 1.2), seg=6, sudut=20); silinder(.56, 3.9, (x, 0, -2.6), b, .06); [bubut([(.55, z - .09), (.68, z), (.55, z + .09)], b, (x, 0, -2.6), seg=32) for z in [.2 + .27 * i for i in range(10)]]
    x = X[4]; al = _besi('#dfe3ea', .25); bubut([(0, -2.6), (1.1, -2.6), (1.45, -2.2), (1.45, 1.9), (1.15, 2.4), (1.15, 2.55), (1.0, 2.55), (.95, 2.4), (0, 2.4)], al, (x, 0, 0)); bubut([(1.46, -2.0), (1.475, -1.95), (1.475, 1.75), (1.46, 1.8)], mat('label kaleng', '#d9493a', .3, lapis=.6), (x, 0, 0)); bubut([(1.478, -.5), (1.482, -.45), (1.482, .35), (1.478, .4)], mat('pita kaleng', '#fbf6ea', .4), (x, 0, 0))
    x = X[6]; pipa([(x + 1.75 * cos(a), .5 * sin(a) - .3 + .1 * a, 1.75 * sin(a)) for a in [2 * pi * 4 * i / 150 for i in range(151)]], .2, mat('tembaga', '#d5804a', .22, logam=1)); x = X[7]; kubus((2.4, 1.4, 1.7), (x + 1.0, 0, 0), mat('penghapus', '#f7f5ee', .8), .25, (0, -.35, 0)); kubus((2.3, 1.5, 1.8), (x - .85, 0, -.68), mat('sarung penghapus', '#2f62d9', .6), .08, (0, -.35, 0)); _terang(2.6); kamera_datar(48, 10); return dict(tembus=True)
def k8_magnet():
    """Magnet tapal kuda dengan kutub di bawah, 8 x 8 satuan. Ujung kutubnya di y = 7,4."""
    R, r = 3.3, 1.55; U = lambda a: [(a * cos(q), .3 + a * sin(q)) for q in [pi * i / 40 for i in range(41)]]; _pelat(U(R) + [(-R, -1.7), (-r, -1.7)] + U(r)[::-1] + [(r, -1.7), (R, -1.7)], .8, 1.7, mat('magnet', '#d9352c', .35, lapis=.6), .16)
    [kubus((R - r, 1.7, 1.75), (s * (R + r) / 2, -.05, -2.52), _besi('#d3d8e0', .3), .12) for s in (-1, 1)]; _terang(2.6); kamera_datar(8, 6); return dict(tembus=True)
def k8_saringan():
    """Corong berkertas saring yang dibelah, di atas gelas kimia. 36 x 24 satuan; corongnya di x = 18."""
    _tiang(-8.6, 1.5, 18.2, 0, (8, 6)); _jepit(-8.6, 1.5, 13.6, -4.4); pipa([(4.35 * cos(a), 4.35 * sin(a), 13.6) for a in [2 * pi * i / 48 for i in range(48)]], .2, _besi('#8f97a5', .3), siklik=True)
    P = _lengkung([(.42, 6.6), (.42, 9.2), (.6, 10.2), (1.3, 11.2), (4.7, 15.6), (4.85, 15.8)], 6); tanpa_bayang(_selubung(P, .13, _kc())); bubut([(.02, 10.55), (4.35, 15.95), (4.25, 15.95), (.02, 10.75)], mat('kertas saring', '#fbf8ee', .95, benjol=.2, frek=5), (0, 0, 0), a0=.04, a1=pi - .04, seg=60); bubut([(.02, 10.8), (2.3, 13.65), (1.5, 13.75), (.02, 13.55)], mat('residu', '#8a5a30', .8, benjol=.8, frek=5, jarak=.12), (0, .02, 0), a0=0, a1=pi, seg=60)
    tanpa_bayang(wadah(3.8, 6.4, .2, _kc(), (0, 0, .05), dasar=.28, bulat=.5, bibir=.25)); tanpa_bayang(silinder(3.55, 2.7, (0, 0, .36), _air_padat('filtrat', '#8ccfee', .55), .1)); bola(.24, (0, 0, 5.5), _air_padat('tetes', '#5fb6e2', .9), (1, 1, 1.35), 24); _lab(2.6); kamera_datar(36, 5, (0, 0, 8.4)); return dict(tembus=True)

def _gradasi(bawah, atas, z0, z1):
    """Latar yang menyala sendiri, warnanya berubah menurut ketinggian."""
    m = bpy.data.materials.new('gradasi'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); k = n.new('ShaderNodeNewGeometry'); p = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = z0; q.inputs[2].default_value = z1; x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = warna(bawah); x.inputs[7].default_value = warna(atas)
    e = n.new('ShaderNodeEmission'); o = n.new('ShaderNodeOutputMaterial'); l.new(k.outputs['Position'], p.inputs[0]); l.new(p.outputs['Z'], q.inputs[0]); l.new(q.outputs[0], x.inputs[0]); l.new(x.outputs[2], e.inputs[0]); l.new(e.outputs[0], o.inputs[0]); return m
def k8_petak():
    """Petak garam yang dibelah, 36 x 20 satuan. Lubangnya x = 4,5 sampai 31,5; dasarnya di y = 16,9 dan bibirnya di y = 11,4. Airnya digambar kode."""
    t = mat('tanah petak', '#8f6b47', .95, benjol=.7, frek=2.4, jarak=.12, ragam=.5, gelap='#6b4c30', frek2=.9); a = mat('atas pematang', '#b39870', .95, benjol=.6, frek=3, jarak=.08, ragam=.35, gelap='#957a55', frek2=1)
    for s in (-1, 1): kubus((9.0, 14, 14), (s * 18.0, 3, -8.05), t, .12); kubus((9.05, 14.05, .5), (s * 18.0, 3, -1.2), a, .16)
    kubus((27.4, 14, 8), (0, 3, -10.5), t, .05); kubus((27.4, .8, 6), (0, 9.8, -4), t, .05); kubus((60, .9, .5), (0, 9.8, -1.2), a, .16); kubus((27.1, 13.6, .12), (0, 3, -6.48), mat('dasar petak', '#a98a63', .9, benjol=.3, frek=3), 0)
    kubus((90, .2, 40), (0, 30, 8), _gradasi('#d9effc', '#7fbdf2', .6, 7), 0); kubus((90, .2, 20), (0, 29, -9.35), _gradasi('#2b78a6', '#5fb0d6', -3, .7), 0); _pakai_kincir(-12.5, 12.5, 1.5); _pakai_kincir(13.8, 17, 1.15)
    langit([(-1, '#a99a80'), (0, '#ffeccf'), (.12, '#c4e2f7'), (1, '#4a94de')], .8, ([(-1, '#9fc4e0'), (0, '#cfe9fb'), (.04, '#a9d6f7'), (.12, '#7cbcf3'), (1, '#2f7fd6')], 1.1)); matahari((.45, .6, -.75), 3.0, '#ffe9c4', 2); kamera_datar(36, 6); return dict(terang=.1)
def _pakai_kincir(x, y, s):
    o = _kincir_tambak(x, y, s, .35); o.location.z = -1.2; return o
def k8_kristal():
    """Tiga kristal tawas (delapan muka) dan tiga kristal garam (kubus). Enam kotak 4 x 4."""
    X = _kotak_sel(6, 4); m = mat('kristal tawas', '#d8ecf8', .07, lapis=1, alfa=.93); n = mat('kristal garam', '#ffffff', .12, lapis=1, alfa=.95)
    for i, (r, k) in enumerate(((1.65, (.25, .3, .4)), (1.65, (-.2, .1, -.25)), (1.65, (.5, -.25, .9)))):
        o = jala('tawas', [(r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)], [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)], m, (X[i], 0, 0), k, halus=False); b = o.modifiers.new('b', 'BEVEL'); b.width = .1; b.segments = 1
    for i, k in enumerate(((.3, .25, .5), (.1, -.3, .9), (.55, .1, -.3))): kubus((2.2, 2.2, 2.2), (X[3 + i], 0, 0), n, .1, k, 1)
    _terang(2.7); lampu((6, -10, 8), 500, 3, '#bfe0ff', (0, 0, 0)); kamera_datar(24, 12); return dict(tembus=True)

def k8_distilasi():
    """Rangkaian distilasi, 36 x 27 satuan (kamera lurus). Pusat labu didih (6,5; 20,1) berjari-jari 3,3; ujung pendingin (26,6; 22,2); labu penampung di x = 26,6 dan 33.
    Cairan, air raksa, dan tetesannya digambar kode di balik kacanya."""
    k = _kc(); b = mat('badan pemanas', '#4d5a72', .45, lapis=.4); L = (-11.5, 0, -6.6); R = 3.3
    bubut([(0, -5.9), (4.2, -5.9), (4.4, -5.6), (4.5, -1.2), (4.3, -.8), (3.65, -.8), (3.5, -1.3), (3.2, -2.2), (1.8, -3.2), (0, -3.5)], b, L); silinder(.5, .3, (L[0] - 1.5, -4.35, L[2] - 3.9), mat('kenop pemanas', '#dfe5ee', .4, lapis=.4), .08, (pi / 2, 0, 0)); bubut([(3.55, -.9), (4.35, -.9), (4.35, -.6), (3.55, -.6), (3.55, -.9)], mat('kain asbes', '#c9ced8', .9, benjol=.4, frek=6), L)
    P = [(R * sin(a), -R * cos(a)) for a in [pi * i / 40 for i in range(1, 37)] if R * sin(a) > .82 or a < 1.5] + [(.82, 3.4), (.82, 7.6), (1.0, 7.75)]; tanpa_bayang(_selubung([(.02, -R)] + P, .14, k, L)); silinder(.72, 1.1, (L[0], 0, L[2] + 7.1), mat('sumbat', '#b5603c', .7), .12); tanpa_bayang(_selubung([(.05, .0), (.26, .15), (.26, 9.8), (.2, 10.0), (.02, 10.05)], .07, k, (L[0], 0, L[2] + 5.0)))
    # pipa samping dan pendingin
    A, B = Vector((L[0] + .7, 0, L[2] + 5.6)), Vector((7.0, 0, -7.0)); d = (B - A).normalized(); T = lambda t: tuple(A + (B - A) * t); q = d.to_track_quat('Z', 'Y').to_euler(); H = (B - A).length; tanpa_bayang(_selubung([(.42, 0), (.42, H)], .1, k, tuple(A), 48, q)); t0, t1 = .2, .86; tanpa_bayang(_selubung([(.5, 0), (1.05, .35), (1.05, H * (t1 - t0) - .35), (.5, H * (t1 - t0))], .1, k, T(t0), 64, q)); kr = mat('karet', '#b5603c', .7); [silinder(.62, .5, tuple(Vector(T(t)) - d * .25), kr, .08, q) for t in (t0, t1)]
    n = Vector((-d.z, 0, d.x)); a1, a2 = Vector(T(.79)), Vector(T(.27)); s1 = -1 if n.z > 0 else 1
    for p, s, w in ((a1, s1, '#2f7fd6'), (a2, -s1, '#5b9fe2')): u = p + n * s * 1.0; v = p + n * s * 1.9; antara(tuple(u), tuple(v), .3, k); e = v + n * s * .5; pipa([tuple(v - n * s * .5), tuple(v), tuple(e), tuple(e + Vector((.5 * s, 1.2, -.2 if s > 0 else .8))), tuple(e + Vector((1.4 * s if s < 0 else .8, 4, -2.6 if s < 0 else 1.6)))], .4, mat('selang' + w, w, .5, lapis=.3))
    tanpa_bayang(_selubung([(.42, 0), (.42, .5)], .1, k, tuple(B), 40, q)); tanpa_bayang(pipa([tuple(B - d * .2), tuple(B + d * .7), (8.35, 0, -7.75), (8.6, 0, -8.3), (8.6, 0, -9.2)], .38, mat('ujung pendingin', '#dfeef8', .1, lapis=1, alfa=.45)))
    for x in (8.6, 15.0): tanpa_bayang(_selubung(_lengkung([(.02, -12.55), (2.3, -12.55), (2.6, -12.2), (2.2, -11.2), (1.05, -9.2), (.9, -8.7), (.9, -8.0), (1.05, -7.85)], 6), .13, k, (x, 0, 0)))
    # statif di belakang
    antara((-15.6, 1.6, -12.4), (-15.6, 1.6, 7.6), .28, _besi('#b7bdc8')); kubus((3.0, 5, .7), (-15.6, 1.6, -12.25), mat('alas statif', '#4a5468', .45, lapis=.4), .2); _jepit(-15.6, 1.6, -.6, L[0] - .7); antara((1.2, 2.2, -12.4), (1.2, 2.2, 2.4), .28, _besi('#b7bdc8')); kubus((6, 5, .7), (1.2, 2.2, -12.25), mat('alas statif', '#4a5468', .45, lapis=.4), .2); m = Vector(T(.62)); antara((1.2, 2.2, m.z + .2), (m.x, .9, m.z), .2, _besi('#8f97a5', .3)); kubus((1.0, 1.0, 1.0), (1.2, 2.2, m.z + .2), mat('mur statif', '#24304f', .5, lapis=.3), .2)
    _lab(2.6); kamera_datar(36, 2); return dict(tembus=True)

def k8_cawan():
    """Tiga cawan keramik, 36 x 7 satuan, pusatnya di x = 6, 18, 30; benda diletakkan di y = 4,2."""
    for x in (-12, 0, 12): bubut([(0, -1.6), (2.2, -1.6), (2.5, -1.4), (4.6, .3), (4.7, .5), (4.5, .55), (2.4, -.75), (0, -.95)], _keramik('#f4f1e8'), (x, 0, 0))
    _terang(2.6); kamera_datar(36, 20); return dict(tembus=True)
def k8_sublim():
    """Es batu, es kering, kapur barus, dan genangan air. Empat kotak 8 x 6."""
    X = _kotak_sel(4, 8); a = mat('es padat', '#cfeafb', .06, lapis=1, alfa=.72); kubus((3.6, 3.6, 3.6), (X[0], 0, 0), a, .5, (0, 0, .5), 5); kubus((2.0, 2.0, 2.0), (X[0], 0, 0), mat('keruh es', '#ffffff', .9, alfa=.5), .6, (0, 0, .5), 5)
    kubus((4.0, 3.4, 2.9), (X[1], 0, -.3), mat('es kering', '#f4f8fc', .8, sss=.3, benjol=.8, frek=3, jarak=.12), .3, (0, 0, .45), 4); bola(2.1, (X[2], 0, -.2), mat('kapur barus', '#ffffff', .35, sss=.5, lapis=.3), seg=64); bola(1, (X[3], 0, -.8), mat('genangan', '#8fd0f0', .05, lapis=1, alfa=.62), (3.2, 2.6, .22), 48, goyang=.12, frek=1.3); _terang(2.6); kamera_datar(32, 18); return dict(tembus=True)
def k8_sublim_alat():
    """Pemurnian lewat sublimasi, 36 x 22 satuan: gelas kimia di atas pemanas, labu berisi air es di mulutnya, kristal menempel di bawah labu."""
    b = mat('badan pemanas', '#4d5a72', .45, lapis=.4); kubus((13, 8, 2.4), (0, 0, -9.2), b, .4, seg=5); silinder(4.6, .3, (0, 0, -8.05), mat('piringan', '#8b2f22', .5, pijar=.35), .08); silinder(.55, .3, (-4.2, -4.0, -9.2), mat('kenop pemanas', '#dfe5ee', .4, lapis=.4), .08, (pi / 2, 0, 0)); [silinder(.2, .2, (3.6 + i * .9, -4.0, -9.2), mat('lampu%d' % i, w, .3, pijar=p), .05, (pi / 2, 0, 0)) for i, (w, p) in enumerate((('#ff6a4a', 2), ('#6b7690', 0)))]
    tanpa_bayang(wadah(4.9, 9.2, .22, _kc(), (0, 0, -7.7), dasar=.3, bulat=.7, bibir=.3)); r = _acak(3); g = mat('zat kotor', '#c9c4b6', .9); _gundukan(0, 0, -7.42, 3.9, 1.5, mat('kapur kotor', '#dcd8cc', .9, benjol=.8, frek=5, jarak=.12), .1, 6); _butiran([(r.uniform(-3, 3), r.uniform(-2.6, .4), -7.42 + r.uniform(.2, 1.1), r.uniform(.08, .16)) for _ in range(90)], mat('pengotor', '#6b4b30', .9))
    R = 4.75; C = (0, 0, 4.9); P = [(R * sin(a), -R * cos(a)) for a in [pi * i / 48 for i in range(1, 44)]] + [(1.3, 4.65), (1.3, 6.2), (1.5, 6.35)]; tanpa_bayang(_selubung([(.02, -R)] + P, .16, _kc(), C)); w = [(0, -R + .2)] + [((R - .2) * sin(a), -(R - .2) * cos(a)) for a in [pi * i / 60 for i in range(1, 36)]]; tanpa_bayang(bubut(w + [(0, w[-1][1])], _air_padat('air es', '#8ccfee', .5), C)); [kubus((1.7, 1.7, 1.7), (C[0] + a, -.6 + c, C[2] + z), mat('es padat', '#e9f6fe', .06, lapis=1, alfa=.8), .25, (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 1)), 4) for a, c, z in ((-1.9, 0, .5), (.2, -.6, .75), (2.0, .2, .45), (-.9, .9, -.9), (1.2, .8, -1.0))]
    kb = mat('kristal murni', '#ffffff', .25, lapis=.8, sss=.3)
    for i in range(110): a, f = r.uniform(0, 2 * pi), r.random() ** .5 * .82; p = Vector((sin(f) * cos(a), sin(f) * sin(a), -cos(f))); o = Vector(C) + p * (R + .02); u = r.uniform(.5, 1.15); antara(tuple(o), tuple(o + (p + Vector((r.uniform(-.3, .3), r.uniform(-.3, .3), 0))).normalized() * u), .13, kb, .03, seg=6)
    _lab(2.6); kamera_datar(36, 4, (0, 0, .35)); return dict(tembus=True)

def k8_kroma():
    """Kertas saring tergantung di atas bak air, 36 x 27 satuan. Kertasnya x = 7 sampai 29, y = 3,2 sampai 23; permukaan airnya di y = 22,3. Nodanya digambar kode."""
    k = kayu('tiang kroma', '#c98d52', '#965f33', .5, 'Z', .45, .3); kh = kayu('palang kroma', '#c98d52', '#965f33', .5, 'X', .45, .3); kubus((33, 8, 1), (0, 0, -.5), kh, .25)
    for s in (-1, 1): kubus((1.1, 1.1, 23.6), (s * 14.4, .4, 11.8), k, .15)
    antara((-15.6, .4, 23.2), (15.6, .4, 23.2), .4, kh); kubus((22, .12, 19.9), (0, 0, 12.55), mat('kertas kroma', '#fdfbf3', .95, benjol=.2, frek=5, jarak=.04, pijar=.22), 0)
    for x in (-8, 8): kubus((1.1, .8, 2.0), (x, -.1, 22.6), mat('penjepit kertas', '#2f62d9', .4, lapis=.5), .15)
    tanpa_bayang(kubus((26, 5.6, .3), (0, 0, .2), _kc(), .1)); [tanpa_bayang(kubus((26, .25, 3.9), (0, y, 2.0), _kc(), .08)) for y in (-2.7, 2.7)]; [tanpa_bayang(kubus((.25, 5.6, 3.9), (x, 0, 2.0), _kc(), .08)) for x in (-12.9, 12.9)]; tanpa_bayang(kubus((25.5, 5.1, 3.0), (0, 0, 1.85), _air_padat('air bak', '#8ccfee', .38), .05)); _lab(2.6); kamera_datar(36, 3, (0, 0, 12.3)); return dict(tembus=True)

def k8_mesin_putar():
    """Mesin sentrifus dari atas, 17 x 17 satuan. Ruang putarnya di tengah, berjari-jari 6,7."""
    p = mat('badan mesin', '#eef1f5', .32, lapis=.6); g_ = mat('abu mesin', '#5d6675', .4, lapis=.3); kubus((16.4, 16.4, 3), (0, 0, -1.5), p, 1.4, seg=8); bubut([(7.4, 0), (7.4, .35), (7.0, .5), (6.7, .2), (6.7, -2.2), (0, -2.2), (0, -2.4), (7.0, -2.4), (7.4, 0)], g_, (0, .5, 0)); silinder(6.72, .03, (0, .5, 0), mat('ruang putar', '#232a38', .6), 0, seg=96); [silinder(.42, .3, (x, -7.3, 0), mat('tombol' + w, w, .4, lapis=.5), .1) for x, w in ((4.4, '#37a06b'), (5.7, '#d9493a'))]; kubus((5.2, 1.1, .2), (-3.6, -7.3, 0), mat('layar', '#17241f', .15, lapis=1), .08); _terang(2.6); kamera_datar(17, 90); return dict(tembus=True)
def k8_rotor():
    """Rotor berisi delapan tabung dari atas, 13 x 13 satuan; diputar kode di tengah mesinnya."""
    a = _besi('#aeb6c4', .32); bubut([(0, .8), (.7, .8), (.9, .5), (1.6, .35), (6.1, .1), (6.2, -.1), (6.1, -.3), (0, -.3)], a, (0, 0, 0)); bola(.62, (0, 0, .9), mat('mur rotor', '#24304f', .4, lapis=.5), (1, 1, .5), 32)
    for i in range(8):
        q = 2 * pi * i / 8; c, d = cos(q), sin(q); P = lambda r, z=.35: (r * c, r * d, z); antara(P(2.0), P(3.0), .56, mat('tutup tabung', '#7a4fc4', .5), tumpul=.1); antara(P(3.0), P(4.2), .46, mat('plasma', '#f0c14a', .2, lapis=.8), tumpul=0); antara(P(4.2), P(5.2), .46, mat('sel darah', '#a5161c', .25, lapis=.8), tumpul=0); bola(.46, P(5.2), mat('sel darah', '#a5161c', .25, lapis=.8), seg=28)
    _terang(2.6); kamera_datar(13, 90); return dict(tembus=True)
def k8_tabung_besar():
    """Tabung sampel kosong bertutup ungu, 8 x 22 satuan. Dalamnya x = 1,75 sampai 6,25, dasarnya di y = 20,8, batas cairannya di y = 5."""
    R = 2.45; P = [(R * sin(a), R - R * cos(a)) for a in [pi / 2 * i / 12 for i in range(1, 13)]] + [(R, 17.2), (R + .1, 17.3)]; tanpa_bayang(_selubung([(.02, 0)] + P, .2, _kc(), (0, 0, -10))); silinder(2.75, 3.6, (0, 0, 6.6), mat('tutup tabung', '#7a4fc4', .5), .3); [kubus((.18, .2, 3.0), (2.72 * sin(a), -2.72 * cos(a), 8.3), mat('tutup tabung', '#7a4fc4', .5), .06, (0, 0, a)) for a in [-1.3 + .26 * i for i in range(11)]]; _lab(2.6); kamera_datar(22, 0); return dict(tembus=True)

PROFIL_CORONG = [(.36, -6.6), (.36, -3.6), (.5, -3.0), (1.3, -1.2), (2.9, 2.2), (3.8, 4.8), (3.95, 6.6), (3.5, 8.6), (2.3, 10.2), (1.15, 10.9), (.95, 11.4), (.95, 12.6), (1.15, 12.8)]
def k8_corong():
    """Corong pisah di statif dan gelas kimia di bawahnya, 36 x 32 satuan, porosnya di x = 18. Cairannya digambar kode di balik kacanya."""
    _tiang(-9.4, 1.5, 29.6, -16, (8, 6)); _jepit(-9.4, 1.5, 3.4, -3.6); pipa([(3.62 * cos(a), 3.62 * sin(a), 3.4) for a in [2 * pi * i / 48 for i in range(48)]], .22, _besi('#8f97a5', .3), siklik=True); tanpa_bayang(_selubung(_lengkung(PROFIL_CORONG, 6), .13, _kc())); silinder(1.0, 1.5, (0, 0, 12.3), mat('sumbat corong', '#2f62d9', .4, lapis=.5), .2)
    antara((-1.3, 0, -4.4), (1.5, 0, -4.4), .62, mat('rumah keran', '#dfe5ee', .35, lapis=.5), tumpul=.12); tanpa_bayang(wadah(4.4, 7.6, .22, _kc(), (0, 0, -15.6), dasar=.3, bulat=.6, bibir=.28)); _lab(2.6); kamera_datar(36, 3); return dict(tembus=True)
def k8_keran():
    """Gagang keran corong pisah, 6 x 6 satuan, tertutup (mendatar). Diputar kode."""
    m = mat('keran', '#2f62d9', .4, lapis=.5); silinder(.8, .7, (0, .2, 0), m, .14, (pi / 2, 0, 0)); kubus((4.6, .6, .85), (0, -.3, 0), m, .26); _terang(2.6); kamera_datar(6, 0); return dict(tembus=True)

def _cairan_miring(r, tinggi, putar, pos, m, datar):
    """Isi gelas yang dimiringkan: silinder yang dipotong mendatar di ketinggian `datar`."""
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=72, radius1=r, radius2=r, depth=tinggi, matrix=Matrix.Translation(pos) @ Matrix.Rotation(putar, 4, 'Y') @ Matrix.Translation((0, 0, tinggi / 2))); h = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, datar), plane_no=(0, 0, 1), clear_outer=True); e = [x for x in h['geom_cut'] if isinstance(x, bmesh.types.BMEdge)]; bmesh.ops.contextual_create(bm, geom=e); return dari_bm('cairan', bm, m, (0, 0, 0), (0, 0, 0), True, 30)
def k8_dekantasi():
    """Air jernih dituang perlahan dari endapannya, 36 x 20 satuan: gelas miring di kiri, gelas penampung di kanan."""
    q = rad(58); P = (-9.6, 0, -1.6); h = 10.5; r = 4.0
    with Kumpul() as g: tanpa_bayang(wadah(r, h, .22, _kc(), (0, 0, 0), dasar=.3, bulat=.6, bibir=.28))
    induk(g.isi, P, (0, q, 0)); bibir = Vector(P) + Euler((0, q, 0)).to_matrix() @ Vector((r, 0, h)); d = bibir.z - .15; a = _air_padat('air jernih', '#8ccfee', .5); M = Euler((0, q, 0)).to_matrix(); tanpa_bayang(_cairan_miring(r - .27, h, q, Vector(P) + M @ Vector((0, 0, .32)), a, d))
    # endapan di dasar gelas, permukaannya mendatar di pojok bawah
    tanpa_bayang(_cairan_miring(r - .24, h, q, Vector(P) + M @ Vector((0, 0, .3)), mat('endapan pasir', '#b07a42', .9, benjol=.6, frek=4, jarak=.1), P[2] - .95)); B = (6.6, 0, -9.2); tanpa_bayang(wadah(4.6, 8.4, .22, _kc(), B, dasar=.3, bulat=.6, bibir=.28)); tanpa_bayang(silinder(4.33, 2.7, (B[0], 0, B[2] + .33), a, .1))
    k = antara((bibir.x + 2.1, -.1, bibir.z + 5.0), (B[0] + .2, -.1, B[2] + 2.0), .2, mat('batang kaca', '#cfe6f2', .08, lapis=1, alfa=.75)); pipa([tuple(bibir + Vector((-.5, 0, .05))), tuple(bibir + Vector((.35, -.05, 0))), tuple(bibir + Vector((1.3, -.1, -1.2))), (B[0] - 1.6, -.1, -3.4), (B[0] - .2, -.1, B[2] + 3.0)], .3, _air_padat('aliran', '#7cc4ea', .75)); _lab(2.6); kamera_datar(36, 4, (0, 0, -.4)); return dict(tembus=True)

def _mangkuk(x, r=6.0, h=3.4, w='#f4f1e8'): return bubut([(0, 0), (.5 * r, 0), (.55 * r, .12 * h), (.9 * r, .7 * h), (r, h), (.965 * r, h), (.85 * r, .72 * h), (.5 * r, .3 * h), (0, .26 * h)], _keramik(w), (x, 0, 0))
def k8_lapis():
    """Mangkuk kosong, lalu garam, serbuk gergaji, serbuk besi, dan kerikil yang masing-masing tersebar di tempat yang sama. Lima kotak 14 x 9, ditumpuk oleh alatnya."""
    X = _kotak_sel(5, 14); _mangkuk(X[0]); r = _acak(21); T = lambda R, z=1.95: (lambda a, q: (R * q * cos(a), R * q * sin(a), z + .85 * (1 - q * q)))(r.uniform(0, 2 * pi), r.random() ** .5)
    _gundukan(X[1], 0, 1.55, 5.05, 1.5, mat('garam', '#ffffff', .8, sss=.25, benjol=.9, frek=8, jarak=.12), .07, 9, 90, 2.0)
    s = mat('serbuk gergaji', '#d9a866', .9); L = [T(4.7) for _ in range(420)]; _butiran([(X[2] + x, y, z + .3, r.uniform(.10, .19)) for x, y, z in L], s, skala=(1.8, .7, .4), kotak=True); f = mat('serbuk besi', '#3f4550', .4, logam=.7); L = [T(4.8) for _ in range(520)]; _butiran([(X[3] + x, y, z + .32, r.uniform(.055, .1)) for x, y, z in L], f, skala=(1.5, .7, .7))
    for i in range(24): x, y, z = T(4.4, 2.05); bola(r.uniform(.42, .68), (X[4] + x, y, z + .2), mat('kerikil%d' % (i % 3), ('#8f8a80', '#b0a894', '#6f7480')[i % 3], .8, benjol=.4, frek=4), (1.2, .95, .8), 24, (r.uniform(0, 3), r.uniform(0, 3), 0), .22)
    _terang(2.6); kamera_datar(70, 38, (0, 0, 2.75)); return dict(tembus=True)
def k8_hasil():
    """Empat mangkuk kecil berisi kerikil, serbuk besi, serbuk gergaji, dan garam. Empat kotak 9 x 6."""
    X = _kotak_sel(4, 9); r = _acak(31); [_mangkuk(x, 3.8, 2.2, w) for x, w in zip(X, ('#cfe0f2', '#cfe0f2', '#cfe0f2', '#cfe0f2'))]
    for i in range(17): a, q = r.uniform(0, 2 * pi), r.random() ** .5; bola(r.uniform(.4, .6), (X[0] + 2.4 * q * cos(a), 2.4 * q * sin(a), 1.5 + .8 * (1 - q)), mat('kerikil%d' % (i % 3), ('#8f8a80', '#b0a894', '#6f7480')[i % 3], .8, benjol=.4, frek=4), (1.2, .95, .8), 24, (r.uniform(0, 3), r.uniform(0, 3), 0), .22)
    _gundukan(X[1], 0, 1.35, 2.62, 1.4, mat('serbuk besi padat', '#434955', .5, logam=.5, benjol=1, frek=9, jarak=.14), .1, 8); _gundukan(X[2], 0, 1.35, 2.62, 1.5, mat('serbuk gergaji padat', '#d9a866', .9, benjol=1, frek=8, jarak=.16, ragam=.4, gelap='#b98243'), .12, 8); _gundukan(X[3], 0, 1.35, 2.62, 1.5, mat('garam', '#ffffff', .8, sss=.25, benjol=.9, frek=8, jarak=.12), .08, 8); _terang(2.6); kamera_datar(36, 30, (0, 0, 1.1)); return dict(tembus=True)
def k8_stoples():
    """Stoples kaca besar kosong, 14 x 17 satuan. Dalamnya x = 1,9 sampai 12,1, dasarnya di y = 15,6, bibirnya di y = 2."""
    tanpa_bayang(wadah(5.4, 13.4, .3, _kc(), (0, 0, -7.2), dasar=.5, bulat=1.2, bibir=.35)); _lab(2.6); kamera_datar(17, 4, (0, 0, 0)); return dict(tembus=True)
def k8_apungan():
    """Dua daun kering, ranting, dan kantong plastik kecil. Empat kotak 5 x 4."""
    X = _kotak_sel(4, 5)
    for x, w, q in ((X[0], '#8a6a2e', .5), (X[1], '#5f8a3c', -.6)): lembar(lambda i, j: ((i - .5) * 1.9 * sin(pi * min(1, .04 + .96 * j)) ** .8, .3 * ((i - .5) * 2) ** 2 + .25 * sin(j * 3), (j - .5) * 3.4), 14, 24, mat('daun air' + w, w, .7), (x, 0, 0), (0, q, 0), .05); antara((x - 1.6 * sin(q), -.12, -1.6 * cos(q)), (x + 1.5 * sin(q), .1, 1.5 * cos(q)), .06, mat('tulang' + w, campur(w, '#ffffff', .35), .7))
    k = kayu('ranting', '#7a5638', '#4a3220', 1, 'X'); antara((X[2] - 2.0, 0, -.5), (X[2] + 2.0, 0, .5), .16, k, .1); antara((X[2] - .2, 0, -.05), (X[2] + .9, 0, 1.2), .1, k, .05); antara((X[2] + .7, 0, .2), (X[2] + 1.5, 0, -.8), .09, k, .04); lembar(lambda i, j: ((i - .5) * 2.9 + .2 * sin(j * 9), .3 * sin(i * 11 + j * 5), (j - .5) * 2.5 + .25 * sin(i * 8)), 24, 20, mat('plastik kresek', '#e8edf5', .3, lapis=.6, alfa=.85), (X[3], 0, 0), (0, .2, 0)); _terang(2.6); kamera_datar(20, 6); return dict(tembus=True)
