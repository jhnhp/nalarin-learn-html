"""IPA 7 Kelas 7, Bumi dan Tata Surya: benda untuk alat dan gambar penjelas (batu, pantai, belahan Bumi, lempeng, gunung, peta).
Garis pantai di peta dari Natural Earth 1:10 juta (domain publik) lewat paket npm world-atlas; batas zona waktunya disederhanakan."""
import json, os
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import KIRI, KANAN
from adegan_pembuka7 import TEGAK, _tokoh, _grup
from adegan_tatasurya7 import kit_dasar, kit_jenjang, kit_tekstur, _bahan_bumi, _udara, _kelapa

def _sorot7(kuat=2.9, sinar=.7): langit([(-1, '#b9b2a8'), (0, '#fff1de'), (1, '#e6f0ff')], sinar); matahari((.55, .6, -.8), kuat, '#fff0da', 5)
def _prisma7(P, y0, y1, m, halus=False):
    """Bidang datar di xz yang ditarik sepanjang y: potongan melintang tanah, lempeng, atau air."""
    n = len(P); return jala('prisma', [(x, y, z) for y in (y0, y1) for x, z in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, halus=halus)

# ---------- batu dari angkasa ----------
def _batu_kawah(r, pos, m, n=22, benih=3, skala=(1, 1, 1), kasar=.32, seg=160):
    random.seed(benih); K = [(Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, 1))).normalized(), random.uniform(.12, .42)) for _ in range(n)]; bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1)
    for v in bm.verts:
        d = v.co.normalized(); h = 1 + kasar * noise.fractal(d * 1.25 + Vector((benih, 0, 0)), 1, 2.1, 5)
        for k, a in K:
            q = d.angle(k) / a
            if q < 1.4: h += .42 * a * ((q * q - 1) if q < 1 else 0) + .11 * a * math.exp(-((q - 1.0) * 5) ** 2)
        v.co = Vector((d.x * skala[0], d.y * skala[1], d.z * skala[2])) * h * r
    return dari_bm('batu', bm, m, pos, (0, 0, 0), True, 0)
def ts7_batu():
    """Empat kotak 6 x 6: butir pasir, kerikil, bongkah, dan inti komet."""
    bola(1.85, (-9, 0, 0), mat('butir pasir', '#e6bd78', .22, tembus=.35, ior=1.5, lapis=.5, benjol=.5, frek=2.5, jarak=.1), (1.12, .9, .95), 72, goyang=.2, frek=1.5)
    bola(2.15, (-3, 0, 0), mat('kerikil langit', '#9a8f82', .8, benjol=1, frek=3.2, jarak=.12, ragam=.7, gelap='#5f564c', frek2=1.4), (1.14, .9, .82), 110, goyang=.24, frek=1.3)
    _batu_kawah(2.15, (3, 0, 0), mat('bongkah langit', '#7f7469', .88, benjol=1, frek=4.5, jarak=.1, ragam=.6, gelap='#463f39', frek2=1.1), 17, 5, (1.10, .95, .92), .13)
    m, n, l, p = kit_dasar('inti komet'); t = kit_tekstur(n, l, 1.1, 7, acak=False, distorsi=.6); r = kit_jenjang(n, [(.40, '#3b3632'), (.52, '#5a524b'), (.60, '#b9c6cf'), (.70, '#eef7fb')]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .7; b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .8; b.inputs['Distance'].default_value = .12; t2 = kit_tekstur(n, l, 3.6, 7, acak=False); l.new(t2.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal'])
    _batu_kawah(1.35, (8.05, 0, -.35), m, 12, 8, (1.05, .9, 1), .15); _batu_kawah(1.65, (9.95, .1, .25), m, 14, 12, (1.1, .95, .95), .15); _sorot7(3.2, .55); kamera_datar(24, 0); return dict(tembus=True, terang=.05)
def ts7_tanah():
    """Permukaan Bumi di kaki langit alat meteor: bukit, desa, sungai, dan awan rendah. 360 x 130 satuan gambar."""
    tn = mat('rumput', '#7fb257', .95, benjol=.6, frek=2.5, jarak=.12, ragam=.5, gelap='#5c9140', frek2=.35); S = lambda x, y: abs(x - 3.5 - 2.6 * sin(y * .45) - .1 * y)
    def z(x, y): return .35 * noise.noise(Vector((x * .22, y * .22, 3))) + max(0, y - 6) * .16 * (1.1 + 1.0 * sin(x * .33 + 1.2) + .9 * noise.noise(Vector((x * .16, 0, 9)))) - .55 * max(0, 1 - S(x, y) / 1.0) ** .6 * (y < 9.5)
    lembar(lambda i, j: (-19 + 38 * i, -4 + 18 * j, z(-19 + 38 * i, -4 + 18 * j)), 300, 160, tn); lembar(lambda i, j: (lambda y: (3.5 + 2.6 * sin(y * .45) + .1 * y - .75 + 1.5 * i, y, -.22 + .10 * noise.noise(Vector((3.5 * .22, y * .22, 3)))))(-4 + 13 * j), 4, 60, mat('sungai', '#4aa3c9', .12, lapis=.6)); _prisma7([(-19 + 38 * i / 120, z(-19 + 38 * i / 120, -4) + .02) for i in range(121)] + [(19, -5), (-19, -5)], -4.05, -3.9, mat('tanah potong', '#9a6b43', .95, benjol=.6, frek=2, jarak=.1, ragam=.3))
    random.seed(5)
    for _ in range(40):
        x, y = random.uniform(-17.5, 17.5), random.uniform(-2.5, 12)
        if S(x, y) > 1.5: (pohon if random.random() < .7 else (lambda a, b, c, s: cemara(a, b, c, 3.2 * s)))(x, y, z(x, y) - .05, random.uniform(.42, .66))
    for x, y, a, r in ((-9, .5, '#c25d3c', .3), (-12.2, 2.6, '#a94f3a', -.2), (-6.3, 3.2, '#c9763c', .1), (10.5, 1.2, '#b9523a', -.3), (13.4, 3.4, '#c25d3c', .25)): _grup(lambda: rumah(0, 0, 0, 6, 4.4, 3, atap=a), (x, y, z(x, y) - .05), r, .28)
    aw = mat('awan', '#ffffff', 1, sss=.5); random.seed(8)
    for x, zz, s in ((-13, 7.0, .95), (-3.5, 8.2, .75), (7.5, 6.9, 1.05), (15.5, 8.3, .7)):
        for k in range(9): a = (k - 4) / 4; bola(s * (.55 + .75 * (1 - a * a)) * random.uniform(.8, 1.1), (x + 2.3 * s * a, 2 + random.uniform(-.6, .6), zz + .35 * s * (1 - a * a) + random.uniform(-.1, .15)), aw, (1.1, 1, .72), 32, goyang=.12, frek=2)
    _sorot7(3.0, .75); kamera_datar(36, 14, (0, 0, 4.2)); return dict(tembus=True, terang=.05)

# ---------- pasang surut di dermaga ----------
AIR7 = (-3, -2.25, -1.5, -.75, 0, .75, 1.5, 2.25, 3)
def _dermaga(x0, h):
    """Satu kotak 36 x 21: pantai miring di kiri, dermaga dan tongkat ukur di kanan, dengan permukaan air di ketinggian h."""
    D = 16; f = lambda x, y: 5.4 - 11.8 / (1 + math.exp(-(x + 7.5 - .42 * y) * .34)) + .10 * noise.noise(Vector((x * .8, y * .8, 2))); ps = mat('pasir pantai', '#ecd09a', .92, benjol=.35, frek=6, jarak=.03, ragam=.2, gelap='#d9b67c')
    lembar(lambda i, j: (x0 - 17.9 + 35.8 * i, D * j, f(-17.9 + 35.8 * i, D * j)), 150, 60, ps); xs = [-17.9 + 35.8 * i / 90 for i in range(91)]; _prisma7([(x0 + x, f(x, 0)) for x in xs] + [(x0 + 17.9, -12), (x0 - 17.9, -12)], -.02, .05, mat('pasir potong', '#c99e63', .95, benjol=.5, frek=3, jarak=.05, ragam=.16, gelap='#b0854f'))
    # latar: langit, laut jauh, dan pulau
    ln, n, l, p = kit_dasar('latar langit'); g = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], s.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -4; q.inputs[2].default_value = 16; l.new(s.outputs['Z'], q.inputs[0]); r = kit_jenjang(n, [(0, '#e9f5fb'), (.35, '#bfe3f5'), (1, '#6fb7e8')]); l.new(q.outputs[0], r.inputs[0]); e = n.new('ShaderNodeEmission'); l.new(r.outputs[0], e.inputs[0]); e.inputs[1].default_value = .95; l.new(e.outputs[0], n['Material Output'].inputs[0]); o = jala('langit', [(x0 - 18, D + 9, -14), (x0 + 18, D + 9, -14), (x0 + 18, D + 9, 20), (x0 - 18, D + 9, 20)], [(0, 1, 2, 3)], ln, halus=False); o.visible_shadow = False
    lembar(lambda i, j: (x0 - 7 + 24 * i, D + 7, -9 + j * (1.5 + 13.5 * sin(pi * i) ** .8 + 1.1 * noise.noise(Vector((i * 9, 0, 1))) * sin(pi * i))), 90, 1, mat('pulau jauh', '#7fae9c', 1))
    # airnya
    a = mat('air laut', '#1f9fc4', .06, lapis=.4, ior=1.2, alfa=.62); b = mat('muka air', '#38b3d2', .08, lapis=.7, ior=1.33, alfa=.86); w = lambda x, y: h + .10 * sin(x * 1.1 + y * .5) * min(1, y) + .06 * sin(x * 2.3 - y * .9 + 1) * min(1, y); xi = next(x for x in [-18 + .05 * i for i in range(720)] if f(x, 0) < h); xs = [xi + (17.9 - xi) * i / 60 for i in range(61)]
    _prisma7([(x0 + x, h) for x in xs] + [(x0 + x, f(x, 0) + .02) for x in reversed(xs)], -.05, -.03, a)
    lembar(lambda i, j: (lambda y: (lambda xk: (x0 + xk + (17.9 - xk) * i, y, w(xk + (17.9 - xk) * i, y)))(next(x for x in [-18 + .05 * k for k in range(720)] if f(x, y) < h + .02)))((D + 6.8) * j), 120, 60, b)
    bu = mat('buih', '#ffffff', .9, alfa=.85); pipa([(lambda y: (x0 + next(x for x in [-18 + .05 * k for k in range(720)] if f(x, y) < h + .03) + .12 * sin(y * 2.1), y, h + .06))(D * i / 26) for i in range(27)], .13, bu)
    # dermaga kayu, tongkat ukur, dan perahu
    k = kayu('papan dermaga', '#b98652', '#7d5431', .8, 'Y', .6, .05); t = kayu('tiang dermaga', '#8a6442', '#553b25', .8, 'Z', .8, 0); [kubus((.86, 5.4, .30), (x0 + 5.3 + .95 * i, 6.6, 5.1), k, .05) for i in range(14)]; [silinder(.38, 13.4, (x0 + x, y, -8.2), t, .05, seg=28) for x in (6.2, 11.4, 16.6) for y in (4.5, 8.8)]; [antara((x0 + 5, y, 4.75), (x0 + 18, y, 4.75), .16, t) for y in (4.5, 8.8)]
    [silinder(.13, 1.7, (x0 + x, 4.1, 5.2), t, .03, seg=16) for x in (6.2, 9.4, 12.6, 15.8)]; pipa([(x0 + 6.2 + 9.6 * i / 24, 4.1, 6.75 - .35 * abs(sin(i / 8 * pi))) for i in range(25)], .05, mat('tali', '#e5cf9f', .9)); mp, mm = mat('ukur putih', '#fbfaf5', .6), mat('ukur merah', '#d9372e', .6); [kubus((.72, .22, .75), (x0 + 3.2, 1.0, -3.375 + .75 * i), (mp, mm)[i % 2], .02) for i in range(12)]; antara((x0 + 3.2, 1.2, -8), (x0 + 3.2, 1.2, 5.6), .14, t)
    with Kumpul() as g_:
        L = lambda u, v: (lambda X, s_: (X, 1.15 * max(0, 1 - abs(2 * u - 1) ** 2.4) ** .7 * math.copysign(abs(s_) ** .6, s_), -.55 + 1.15 * abs(s_) ** 2.2 + .75 * abs(2 * u - 1) ** 2.6))((u - .5) * 6.4, (v - .5) * 2); lembar(L, 60, 24, mat('lambung', '#e0572f', .45, lapis=.4), tebal=.10); [pipa([L(i / 40, v) for i in range(41)], .08, mat('tepi perahu', '#fdf6e6', .5)) for v in (0, 1)]; [kubus((.5, 1.9, .08), (x, 0, .32), k, .02) for x in (-1.3, 1.1)]; antara((-.2, 0, -.2), (-.2, 0, 3.6), .07, t)
        lembar(lambda i, j: (-.1 + 2.5 * i * (1 - j) + .15 * sin(pi * i), .35 * sin(pi * i) * sin(pi * min(1, j + .1)), .8 + 2.7 * j), 14, 14, mat('layar', '#fff3d9', .8, sss=.3), tebal=.03)
    induk(g_.isi, (x0 - .9, 7.5, h + .10), (0, rad(1.5), rad(8)), .95); [_kelapa(x0 + x, y, f(x, y) - .1, 3.6, d, .85) for x, y, d in ((-13.6, 7.5, .9), (-16.2, 10.5, .6))]
def ts7_dermaga():
    """Sembilan kotak 36 x 21 dari surut sampai pasang; alatnya memilih kotak menurut tinggi air."""
    n = len(AIR7)
    for i, h in enumerate(AIR7): random.seed(4); _dermaga(36 * (i - (n - 1) / 2), h)
    langit([(-1, '#a9c0a0'), (0, '#fdf2df'), (1, '#8fc6ee')], .85); matahari((.45, .55, -.85), 3.1, '#fff0d2', 3); kamera_datar(36 * n, 13, (0, 0, 2.1)); return dict(terang=.05)

# ---------- belahan Bumi ----------
BELAH = dict(R=10.0, putar=-24, miring=14, bujur=168.75)   # dipakai juga oleh alat turun.js untuk letak penunjuknya
def _bahan_lapis(R):
    """Warna menurut jarak dari pusat: kerak, mantel, inti luar, inti dalam (perbandingan tebalnya sesungguhnya)."""
    m, n, l, p = kit_dasar('lapisan Bumi'); k = n.new('ShaderNodeTexCoord'); d = n.new('ShaderNodeVectorMath'); d.operation = 'LENGTH'; l.new(k.outputs['Object'], d.inputs[0]); t = kit_tekstur(n, l, .55, 7, acak=False, distorsi=1.2); a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .30; a.inputs[2].default_value = -.15; l.new(t.outputs['Fac'], a.inputs[0])
    q = n.new('ShaderNodeMath'); q.operation = 'DIVIDE'; q.inputs[1].default_value = R; l.new(d.outputs['Value'], q.inputs[0]); r = kit_jenjang(n, [(0, '#ffe9a6'), (.1905, '#ffd978'), (.1915, '#ff9a2a'), (.40, '#f07a1c'), (.5455, '#e4631a'), (.5465, '#b93a1d'), (.72, '#a53220'), (.892, '#8a2a1e'), (.897, '#6d241c'), (.9925, '#5f211b'), (.9935, '#c9a06a'), (1, '#c9a06a')]); l.new(q.outputs[0], r.inputs[0])
    t2 = kit_tekstur(n, l, .9, 8, acak=False, distorsi=1.6); r2 = kit_jenjang(n, [(.32, '#a8a8a8'), (.66, '#ffffff')]); l.new(t2.outputs['Fac'], r2.inputs[0]); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .75; l.new(r.outputs[0], c.inputs[6]); l.new(r2.outputs[0], c.inputs[7]); l.new(c.outputs[2], p.inputs['Base Color']); l.new(c.outputs[2], p.inputs['Emission Color'])
    e = kit_jenjang(n, [(0, '#ffffff'), (.1905, '#f2f2f2'), (.1915, '#bcbcbc'), (.5455, '#8c8c8c'), (.5465, '#2c2c2c'), (.90, '#101010'), (1, '#000000')]); l.new(q.outputs[0], e.inputs[0]); s = n.new('ShaderNodeMath'); s.operation = 'MULTIPLY'; s.inputs[1].default_value = .85; l.new(e.outputs[0], s.inputs[0]); l.new(s.outputs[0], p.inputs['Emission Strength']); p.inputs['Roughness'].default_value = .85; return m
def ts7_belah():
    """Bumi yang seperdelapannya dibuka: kerak setipis garis, mantel, inti luar, dan inti dalam."""
    R = BELAH['R']; b = _bahan_bumi(); la = _bahan_lapis(R)
    with Kumpul() as g:
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=256, v_segments=128, radius=R); g0 = rad(BELAH['bujur']); M = Matrix.Rotation(g0, 3, 'Z'); buang = [f for f in bm.faces if (lambda c: c.x > 1e-4 and c.y < -1e-4 and c.z > 1e-4)(M @ f.calc_center_median())]; bmesh.ops.delete(bm, geom=buang, context='FACES'); dari_bm('kulit', bm, b, (0, 0, 0), (0, 0, g0), True, 0)
        for fn in (lambda r, a: (r * cos(a), 0, r * sin(a)), lambda r, a: (0, -r * cos(a), r * sin(a)), lambda r, a: (r * cos(a), -r * sin(a), 0)): lembar(lambda i, j: fn(R * (.0005 + .9995 * j), pi / 2 * i), 96, 60, la)
        bola(R * .191, (0, 0, 0), la, seg=96)
    # peta di kulitnya: Indonesia di sisi yang utuh
    e = induk(g.isi); e.rotation_euler = (0, 0, rad(BELAH['putar']))
    lampu((-14, -26, 18), 5200, 9, '#fff2dc', (0, 0, 0)); lampu((22, -18, 6), 1500, 9, '#ffd9b0', (0, 0, 0)); langit([(-1, '#8f8a96'), (0, '#d9d4d8'), (1, '#dfe8f6')], .55); kamera_datar(22, BELAH['miring']); return dict(tembus=True, terang=.05)

# ---------- lempeng bergerak ----------
def _bahan_mantel():
    m, n, l, p = kit_dasar('astenosfer'); g = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], s.inputs[0]); t = kit_tekstur(n, l, .28, 7, acak=False, distorsi=1.4); a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 5; l.new(t.outputs['Fac'], a.inputs[0]); l.new(s.outputs['Z'], a.inputs[2]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -13; q.inputs[2].default_value = 0; l.new(a.outputs[0], q.inputs[0]); r = kit_jenjang(n, [(0, '#f08a2c'), (.45, '#dd5f22'), (.8, '#b8401f'), (1, '#9c331c')]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); l.new(r.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = .28; p.inputs['Roughness'].default_value = .9; return m
def _bahan_lempeng():
    return dict(samudra=mat('kerak samudra', '#5b626e', .85, benjol=.6, frek=2.2, jarak=.08, ragam=.45, gelap='#3f454f'), benua=mat('kerak benua', '#b98a5c', .9, benjol=.6, frek=1.8, jarak=.08, ragam=.45, gelap='#94683f'), keras=mat('mantel keras', '#8c7a5f', .9, benjol=.5, frek=1.6, jarak=.08, ragam=.4, gelap='#6b5b45'), muda=mat('kerak baru', '#8a93a3', .8, benjol=.6, frek=2.2, jarak=.08, ragam=.4, gelap='#626b7a'), air=mat('laut lempeng', '#2f9fd0', .1, lapis=.4, ior=1.2, alfa=.55), rumput=mat('rumput benua', '#7fb257', .95, benjol=.6, frek=3, jarak=.08, ragam=.45, gelap='#5c9140'), magma=pijar('magma', '#ff4a08', 1.15), batu=mat('batu gunung', '#7a6a60', .9, benjol=.8, frek=3, jarak=.1, ragam=.5, gelap='#574a43'), asap=mat('asap', '#eceff4', 1, sss=.4))
D7 = 8.0
def _pita_lempeng(garis, t0, t1, m, y0=0, y1=D7, x0=0):
    """Pita setebal t0..t1 (ke bawah) di sepanjang garis (x, z); dipakai untuk lempeng yang menekuk ke bawah."""
    n = len(garis); A, B = [], []
    for i, (x, z) in enumerate(garis): a, b = garis[max(0, i - 1)], garis[min(n - 1, i + 1)]; d = math.hypot(b[0] - a[0], b[1] - a[1]); nx, nz = (b[1] - a[1]) / d, -(b[0] - a[0]) / d; A.append((x0 + x + nx * t0, z + nz * t0)); B.append((x0 + x + nx * t1, z + nz * t1))
    return _prisma7(A + B[::-1], y0, y1, m, halus=False)
def _dekat(x0, t, B):
    """Lempeng samudra menyusup di bawah lempeng benua; makin dalam, makin banyak magma yang naik."""
    zl = -2.0; L = 4.5 + 9.4 * t; G = [(-17, zl), (-13, zl), (-9, zl), (-6.5, zl)]; x, z, a, s = -6.5, zl, 0, 0
    while s < L: s += .3; a = min(rad(44), a + rad(3.4)); x += .3 * cos(a); z -= .3 * sin(a); G.append((x, z))
    _pita_lempeng(G, 0, .85, B['samudra'], -.06, D7 - .06, x0); _pita_lempeng(G, .85, 3.0, B['keras'], -.05, D7 - .06, x0)
    # tepi benua mengikuti punggung lempeng yang menyusup
    P, a, x, z = [], 0, -6.5, zl
    while z > -6.4: P.append((x + .02, z + .06)); a = min(rad(44), a + rad(3.4)); x += .3 * cos(a); z -= .3 * sin(a)
    k = lambda x: -1.9 + 2.35 / (1 + math.exp(-(x + 2.6) * 1.5)) + .35 / (1 + math.exp(-(x - 3) * 1.1)); ats = [(-6.2 + 23.2 * i / 90, k(-6.2 + 23.2 * i / 90)) for i in range(91)]; tp = next(p for p in P if p[1] < -3.6); bawah = [p for p in P if p[1] > -3.6]
    _prisma7([(x0 + a, b) for a, b in ats] + [(x0 + 17, -3.4)] + [(x0 + tp[0], -3.4)] + [(x0 + a, b) for a, b in reversed(bawah)], 0, D7, B['benua']); _prisma7([(x0 + tp[0], -3.4), (x0 + 17, -3.4), (x0 + 17, -6.2)] + [(x0 + a, b) for a, b in reversed([p for p in P if p[1] <= -3.4])], -.01, D7, B['keras'])
    lembar(lambda i, j: (x0 - 2.0 + 19 * i, D7 * j, k(-2.0 + 19 * i) + .05 + .10 * noise.noise(Vector((i * 14, j * 5, 2)))), 90, 30, B['rumput'])
    # gunung api tumbuh di atas tempat magma naik
    gx, gy = 5.4, 3.4; h = .5 + 3.9 * t; r = 1.0 + 3.0 * t; lembar(lambda i, j: (lambda q, a: (x0 + gx + (.28 + r * q) * cos(a), gy + (.28 + r * q) * sin(a), .55 + h * (1 - q) ** 1.6 * (1 + .10 * sin(9 * a) * q) - .12 * (q < .03)))(j, 2 * pi * i), 72, 26, B['batu'])
    if t > .15:
        M = (t - .15) / .85; pipa([(x0 + 5.0 + .5 * sin(q * 5), -.10, -7.6 + q * (8.1 + h) * min(1, M * 1.6)) for q in [i / 14 for i in range(15)]], .16 + .16 * M, B['magma']); [bola(q, (x0 + a, -.08, b), B['magma'], (1.35, .35, .8), 28, goyang=.2) for q, a, b in ((.55 * M + .15, 4.7, -7.9), (.42 * M + .1, 6.3, -8.7), (.38 * M + .1, 3.6, -7.2), (.75 * M + .1, 5.2, -4.4))]
        if M > .45: silinder(.26, .03, (x0 + gx, gy, .47 + h), B['magma'], .01); [bola(.35 + .34 * i, (x0 + gx + .5 * i ** 1.2, gy, .9 + h + .72 * i), B['asap'], (1.15, 1, .8), 28, goyang=.3) for i in range(int(2 + 4 * M))]
    _laut_blok(x0, -17, lambda y: -2.62, B, zl)
    for a, b, s in ((9.6, 2.0, .8), (12.6, 4.6, 1.0), (14.8, 1.6, .7), (10.6, 6.0, .8)): pohon(x0 + a, b, k(a) - .05, s * .8)
def _laut_blok(x0, xa, tepi, B, dasar, xb=None):
    xb = tepi(0) if xb is None else xb; _prisma7([(x0 + xa, 0), (x0 + xb, 0), (x0 + xb - .3, -.9), (x0 + xb - 2.6, dasar + .1), (x0 + xa, dasar)], -.03, -.02, B['air']); lembar(lambda i, j: (x0 + xa + (xb - xa) * i, D7 * j, .03 * sin(i * 60 + j * 9)), 60, 24, mat('muka laut', '#3bb0dc', .08, lapis=.7, alfa=.72))
def _jauh(x0, t, B):
    """Dua lempeng samudra saling menjauh; celahnya terisi magma yang membeku menjadi kerak baru."""
    w = .35 + 7.2 * t; top = lambda x: -2.7 + 1.75 * math.exp(-(abs(x) / 3.6) ** 1.3) - .50 * math.exp(-(x / .45) ** 2)
    for s in (-1, 1):
        lua = [(s * (w + (17 - w) * i / 40), top(s * (w + (17 - w) * i / 40))) for i in range(41)]; teb = lambda x: .9 + 2.6 * min(1, abs(x) / 12); _prisma7([(x0 + x, z) for x, z in lua] + [(x0 + x, z - .9) for x, z in reversed(lua)], 0, D7, B['samudra']); _prisma7([(x0 + x, z - .9) for x, z in lua] + [(x0 + x, z - .9 - teb(x) + .9 * 0) for x, z in reversed(lua)], .02, D7, B['keras'])
        n = max(2, int(w / .9)); [(lambda a, b, i: _prisma7([(x0 + s * (a + (b - a) * q / 6), top(a + (b - a) * q / 6)) for q in range(7)] + [(x0 + s * (a + (b - a) * q / 6), top(a + (b - a) * q / 6) - .9) for q in reversed(range(7))], 0, D7, B['muda'] if i % 2 else mat('kerak baru gelap', '#737c8c', .8, benjol=.6, frek=2.2, jarak=.08, ragam=.4, gelap='#545c69')))(w * i / n, w * (i + 1) / n, i) for i in range(n)]
        _prisma7([(x0 + s * w * i / 12, top(w * i / 12) - .9) for i in range(1, 13)] + [(x0 + s * w * i / 12, top(w * i / 12) - .9 - teb(w * i / 12) * min(1, i / 7)) for i in reversed(range(1, 13))], .02, D7, B['keras'])
        x = s * (w + 2.2); bubut([(.9, 0), (.45, .75), (0, 1.0)], B['samudra'], (x0 + x, 2.6, top(x) - .05), seg=40); x = s * (w + 5.4); bubut([(.7, 0), (.35, .55), (0, .75)], B['samudra'], (x0 + x, 5.4, top(x) - .05), seg=40)
    W = lambda q: .16 + 3.0 * q ** 2.1; P = [(-W(q), -1.55 - 8.2 * q) for q in [i / 24 for i in range(25)]] + [(3.16 * cos(a), -9.75 + 1.3 * sin(a)) for a in [pi + pi * i / 20 for i in range(1, 20)]] + [(W(q), -1.55 - 8.2 * q) for q in [i / 24 for i in reversed(range(25))]]; _prisma7([(x0 + x, z) for x, z in P], -.03, .3, B['magma']); lembar(lambda i, j: (x0 - .20 + .40 * i, D7 * j, top(0) + .03), 2, 20, B['magma']); _laut_blok(x0, -17, None, B, -2.5, 17)
def _sejajar(x0, t, B):
    """Dua lempeng berpapasan: sungai, jalan, dan pagar yang tadinya lurus menjadi patah."""
    g = 3.4 * t
    for s in (-1, 1):
        dy = s * g / 2; X0, X1 = sorted((s * .03, s * 17)); n = 46; zt = lambda x, y: .45 + .16 * noise.noise(Vector((x * .35, y * .35, 4))) + .30 * math.exp(-(x / 1.6) ** 2)
        xs = [X0 + (X1 - X0) * i / n for i in range(n + 1)]; _prisma7([(x0 + x, zt(x, 0)) for x in xs] + [(x0 + X1, -3.4), (x0 + X0, -3.4)], dy, D7 + dy, B['benua']); _prisma7([(x0 + X0, -3.4), (x0 + X1, -3.4), (x0 + X1, -6.0), (x0 + X0, -6.0)], dy + .01, D7 + dy, B['keras']); lembar(lambda i, j: (x0 + X0 + (X1 - X0) * i, dy + D7 * j, zt(X0 + (X1 - X0) * i, D7 * j) + .04), 70, 40, B['rumput'])
        R = lambda x: 4.6 + .8 * sin(x * .32); lembar(lambda i, j: (lambda x: (x0 + x, dy + R(x) - .55 + 1.1 * j, zt(x, R(x)) + .09))(X0 + (X1 - X0) * i), 70, 3, mat('sungai lempeng', '#3f9fd6', .1, lapis=.7)); lembar(lambda i, j: (lambda x: (x0 + x, dy + 1.45 + .8 * j, zt(x, 1.8) + .10))(X0 + (X1 - X0) * i), 70, 2, mat('jalan', '#5a5f69', .85)); [kubus((.75, .07, .02), (x0 + s * (1.0 + 1.9 * i), dy + 1.85, zt(s * (1.0 + 1.9 * i), 1.8) + .12), mat('marka', '#fbfaf5', .7), 0) for i in range(9)]
        [(lambda x: antara((x0 + x, dy + 6.9, zt(x, 6.9)), (x0 + x, dy + 6.9, zt(x, 6.9) + .85), .06, kayu('pagar', '#c9a26a', '#93703f', 1, 'Z', .8, 0)))(s * (.45 + .95 * i)) for i in range(18)]; pipa([(x0 + s * (.2 + 16.6 * i / 30), dy + 6.9, zt(s * (.2 + 16.6 * i / 30), 6.9) + .62) for i in range(31)], .045, kayu('pagar x', '#c9a26a', '#93703f', 1, 'X', .8, 0))
        for a, b, q in ((4.5, 3.2, .8), (9.5, 3.4, .95), (13.6, 6.2, .8), (7.0, 6.1, .75)): pohon(x0 + s * a, dy + b, zt(s * a, b) - .05, q * .8)
def _lembar_lempeng(fn, miring):
    B = _bahan_lempeng(); m = _bahan_mantel()
    for i in range(6): x0 = 36 * (i - 2.5); random.seed(6); fn(x0, i / 5, B); kubus((34, D7 - .5, 10.2), (x0, D7 / 2 + .35, -7.9 if fn is not _sejajar else -10.7), m, 0)
    langit([(-1, '#a9a3a0'), (0, '#fff1de'), (1, '#dfeaf8')], .75); matahari((.45, .55, -.85), 3.0, '#fff0da', 4); return miring
def ts7_lempeng_dekat(): kamera_datar(216, _lembar_lempeng(_dekat, 24), (0, 0, -2.6)); return dict(tembus=True, terang=.05)
def ts7_lempeng_jauh(): kamera_datar(216, _lembar_lempeng(_jauh, 24), (0, 0, -3.6)); return dict(tembus=True, terang=.05)
def ts7_lempeng_sejajar(): kamera_datar(216, _lembar_lempeng(_sejajar, 38), (0, 0, -1.6)); return dict(tembus=True, terang=.05)

# ---------- penampang gunung api ----------
def ts7_gunung():
    """Gunung api dibelah dari depan: dapur magma, pipa magma, kawah, lava, awan panas, dan lahar. 36 x 26 satuan."""
    D = 9; H = lambda x, k=1: .9 + 12.2 * k * math.exp(-abs(x) / (3.3 + 2.4 * k)); T = lambda x: H(x) if abs(x) > .95 else H(.95) - .85 * (1 - (x / .95) ** 2); X = [-17 + 34 * i / 240 for i in range(241)]
    lap = [mat('lava lama', '#5f4f49', .9, benjol=.7, frek=3, jarak=.07, ragam=.35, gelap='#463a36'), mat('abu lama', '#b8a28c', .95, benjol=.6, frek=4, jarak=.05, ragam=.3, gelap='#98836e')]; K = [0, .16, .30, .45, .58, .72, .85, 1]
    for i in range(7): fa = (lambda x, k=K[i + 1]: min(T(x), H(x, k)) if k < 1 else T(x)); fb = (lambda x, k=K[i]: .9 if k == 0 else min(T(x), H(x, k))); _prisma7([(x, fa(x)) for x in X] + [(x, fb(x) - .002) for x in reversed(X)], .02 * i, D, lap[i % 2])
    for w, g, z0, z1 in (('#c2996a', '#a37d50', .92, -1.6), ('#a87a4e', '#8a613b', -1.6, -4.4), ('#8a6a58', '#6d5143', -4.4, -10.6)): e = lambda x, z: z + (.28 * sin(x * .35 + z) + .12 * sin(x * .9 + 2 * z) if z not in (.92, -10.6) else 0); _prisma7([(x, e(x, z0)) for x in X[::4]] + [(x, e(x, z1)) for x in reversed(X[::4])], .15, D, mat('lapis' + w, w, .95, benjol=.6, frek=2.2, jarak=.08, ragam=.4, gelap=g))
    m = pijar('magma terang', '#ff4f0a', 1.2); mg = mat('magma tepi', '#c23a12', .7, pijar=.55); E = lambda q: [(q * (5.0 + .35 * sin(3 * a) + .25 * sin(5 * a + 1)) * cos(a), -5.5 + q * (1.95 + .16 * sin(4 * a)) * sin(a)) for a in [2 * pi * i / 80 for i in range(80)]]; _prisma7(E(1.07), .06, .5, mg); _prisma7(E(1), -.02, .5, m)
    lb = lambda z: .62 - .30 * min(1, max(0, (z + 5) / 17)); Z = [-4.3 + (T(0) + 4.45) * i / 40 for i in range(41)]; g = lambda z: .22 * sin(z * .55); _prisma7([(g(z) - lb(z) - .12, z) for z in Z] + [(g(z) + lb(z) + .12, z) for z in reversed(Z)], .05, .5, mg); _prisma7([(g(z) - lb(z), z) for z in Z] + [(g(z) + lb(z), z) for z in reversed(Z)], -.04, .5, m)
    C = [(.1 - 4.4 * q, -.6 + 6.2 * q - 1.2 * q * q) for q in [i / 16 for i in range(17)]]; [_prisma7([(x, z - b) for x, z in C] + [(x, z + b) for x, z in reversed(C)], a, .5, c) for b, a, c in ((.30, .055, mg), (.19, -.035, m))]
    # lereng: rumput di kaki, lalu lava di kiri dan awan panas di kanan
    L = lambda i, j: (-17 + 34 * i, D * j, T(-17 + 34 * i) + .04 - .035 * (D * j) ** 1.5 * max(0, 1 - abs(-17 + 34 * i) / 15)); lembar(L, 240, 30, lapisan('lereng gunung', [(0, '#6fa24b'), (.28, '#7fae57'), (.42, '#8f9a5e'), (.60, '#85776b'), (1, '#6f635d')], .4, 13, .5, .5, .95, .5))
    lv = mat('kerak lava', '#4a2a22', .85, benjol=.8, frek=4, jarak=.08, ragam=.6, gelap='#2a1916'); random.seed(3); lembar(lambda i, j: (lambda x: (x, -.28 + 2.6 * j + .3 * sin(i * 14), T(x) + .10 + .30 * sin(pi * j) ** .5 * (1 - i ** 6)))(-.8 - 6.6 * i), 70, 12, m); [bola(random.uniform(.14, .34), ((x := -1.2 - 6.0 * random.random()), random.uniform(-.2, 1.9), T(x) + .38), lv, (1.3, 1, .5), 16, (0, rad(-38), 0), .3) for _ in range(46)]
    ap = mat('awan panas', '#a7988c', 1, sss=.3, benjol=.4, frek=2, jarak=.1); [bola((.50 + 1.05 * q) * random.uniform(.75, 1.15), ((x := 1.4 + 8.6 * q + random.uniform(-.35, .35)), random.uniform(-.5, 2.2), T(x) + (.25 + 1.15 * q) * random.uniform(.3, 1.25)), ap, (1.15, 1, .85), 30, goyang=.3, frek=1.8) for q in [i / 44 for i in range(45)]]
    as_ = mat('asap letusan', '#8d8a90', 1, sss=.3, benjol=.4, frek=1.6, jarak=.12); a2 = mat('asap terang', '#c9c7cc', 1, sss=.4, benjol=.4, frek=1.6, jarak=.12)
    for i in range(54): q = i / 53; r = .5 + 2.5 * q ** 1.2; a = random.uniform(0, 2 * pi); bola(r * random.uniform(.55, .85), (r * .75 * cos(a) + 1.6 * q * q, 1.2 + r * .5 * sin(a), T(0) + .5 + 7.2 * q + random.uniform(-.3, .3)), as_ if sin(a) < .3 else a2, (1.1, 1, .9), 32, goyang=.3, frek=1.5)
    [bola(random.uniform(.10, .20), (random.uniform(-3.4, 3.4), .2, random.uniform(13.6, 17.2)), m if random.random() < .5 else lv, seg=12) for _ in range(20)]
    # lahar: lumpur dan batu yang terbawa air hujan di lembah kiri
    lh = mat('lahar', '#8a6a4c', .35, lapis=.4, benjol=.5, frek=3, jarak=.05, ragam=.4, gelap='#6b5038'); lembar(lambda i, j: (lambda x: (x, -.25 + 2.2 * j + .25 * sin(i * 11), T(x) + .06 + .20 * sin(pi * j) ** .6))(-8.6 - 8.4 * i), 60, 10, lh); [bola(random.uniform(.12, .30), ((x := random.uniform(-16.6, -9)), random.uniform(-.1, 1.5), T(x) + .26), mat('batu lahar', '#77695e', .9), (1.2, 1, .75), 16, goyang=.25) for _ in range(20)]
    for x, y, q in ((12.6, 3.0, .62), (14.6, 1.6, .55), (16.2, 3.6, .6), (11.6, 5.6, .6), (-12.4, 5.2, .6), (-15.0, 4.6, .6), (-10.4, 5.8, .5)): pohon(x, y, T(x) - .15, q)
    _grup(lambda: rumah(0, 0, 0, 6, 4.4, 3), (15.2, 5.0, T(15.2) - .1), -.2, .30); langit([(-1, '#a9a3a0'), (0, '#fff1de'), (1, '#dfeaf8')], .75); matahari((.45, .60, -.8), 3.0, '#fff0da', 4); kamera_datar(36, 12, (0, 0, 5.3)); return dict(tembus=True, terang=.05)

# ---------- peta dari Natural Earth ----------
def _peta7(kotak, isi, skala, laut_='#4d9fc7'):
    """Peta dilihat tepat dari atas; 1 derajat = `skala` satuan, pusat kotaknya di (0, 0). isi: [(daftar poligon, bahan, tinggi)]."""
    x0, y0, x1, y1 = kotak; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    lt = mat('laut peta', laut_, .35, lapis=.25, benjol=.35, frek=1.1, jarak=.06, ragam=.35, gelap=campur(laut_, '#1d5f8a', .55), frek2=.16); kubus(((x1 - x0) * skala + 4, (y1 - y0) * skala + 4, .4), (0, 0, -.2), lt, 0)
    for P, m, t in isi:
        for q in P:
            c = bpy.data.curves.new('pulau', 'CURVE'); c.dimensions = '2D'; c.fill_mode = 'BOTH'; c.extrude = t / 2; c.bevel_depth = .022; c.bevel_resolution = 2; s = c.splines.new('POLY'); s.points.add(len(q) - 1); s.use_cyclic_u = True
            for a, b in zip(s.points, q): a.co = ((b[0] - cx) * skala, (b[1] - cy) * skala, 0, 1)
            o = bpy.data.objects.new('pulau', c); kol.objects.link(o); c.materials.append(m); o.location = (0, 0, t / 2)
    langit([(-1, '#c9c4bc'), (0, '#fff4e4'), (1, '#e9f2ff')], .75); matahari((.55, -.60, -.58), 3.0, '#fff0da', 4); kamera_datar((x1 - x0) * skala, 90)
INDONESIA = (92, -13, 142, 9); JAWA = (104.9, -10.2, 115.6, -5.4)   # dipakai juga oleh lapisan SVG dan alat gempa.js
def _data_peta(): return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'peta_indonesia.json')))
def _darat(nama, w, g=None): return mat(nama, w, .85, benjol=.8, frek=2.6, jarak=.09, ragam=.3, gelap=g or campur(w, '#3f3a20', .28), frek2=.8)
def ts7_peta_zona(): d = _data_peta()['indonesia']; z = d['zona']; _peta7(INDONESIA, [(d['lain'], _darat('tetangga', '#cfc9bb'), .16), (z['wib'], _darat('wib', '#eda83c'), .30), (z['wita'], _darat('wita', '#5fb06c'), .30), (z['wit'], _darat('wit', '#b27bd0'), .30)], .72); return dict(terang=.05)
def ts7_peta_lempeng(): d = _data_peta()['indonesia']; z = d['zona']; _peta7(INDONESIA, [(d['lain'], _darat('tetangga', '#cdb98f'), .22), (z['wib'] + z['wita'] + z['wit'], _darat('nusantara', '#7fb257'), .30)], .72, '#3f86b5'); return dict(terang=.05)
def ts7_peta_jawa(): d = _data_peta()['jawa']; _peta7(JAWA, [(d['id'], _darat('jawa', '#86b45c'), .45)], 36 / (JAWA[2] - JAWA[0]), '#4a97c2'); return dict(terang=.05)

# ---------- jalur evakuasi tsunami ----------
TANAH7 = lambda x: -1.6 + 2.1 / (1 + math.exp(-(x + 10.6) * 1.1)) + 6.2 / (1 + math.exp(-(x - 9.6) * 1.15))   # tinggi tanah di alat evakuasi.js
def ts7_evakuasi():
    """Dari pantai ke bukit tempat berkumpul: 36 x 15 satuan; laut di depannya digambar alat."""
    D = 10; T = lambda x, y=0: TANAH7(x - .16 * y) + .06 * noise.noise(Vector((x * .8, y * .8, 1))); X = [-18 + 36 * i / 200 for i in range(201)]
    m, n, l, p = kit_dasar('tanah pantai'); g = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], s.inputs[0]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -13; q.inputs[2].default_value = -5; l.new(s.outputs['X'], q.inputs[0]); t = kit_tekstur(n, l, .5, 6, acak=False); r = kit_jenjang(n, [(0, '#ecd09a'), (.55, '#e6cb92'), (.72, '#8db763'), (1, '#7cab54')]); l.new(q.outputs[0], r.inputs[0]); r2 = kit_jenjang(n, [(.3, '#b9b9b9'), (.6, '#ffffff')]); l.new(t.outputs['Fac'], r2.inputs[0]); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; c.inputs[0].default_value = .7; l.new(r.outputs[0], c.inputs[6]); l.new(r2.outputs[0], c.inputs[7]); l.new(c.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95
    lembar(lambda i, j: (-18 + 36 * i, D * j, T(-18 + 36 * i, D * j)), 200, 50, m); _prisma7([(x, T(x)) for x in X] + [(18, -6), (-18, -6)], -.02, .1, mat('tanah potong', '#a87c50', .95, benjol=.6, frek=2, jarak=.08, ragam=.25, gelap='#8a6340'))
    lembar(lambda i, j: (lambda x: (x, .7 + 1.0 * j, T(x, 1.2) + .05))(-8.5 + 25.5 * i), 160, 3, mat('jalan evakuasi', '#d9d2c4', .9, benjol=.3, frek=8, jarak=.02)); random.seed(12)
    for x, y, a, b in ((-6.4, 4.6, '#c25d3c', .1), (-3.6, 6.6, '#a94f3a', -.12), (-1.2, 4.0, '#c9763c', .05), (1.6, 6.2, '#b9523a', .1), (3.6, 3.8, '#c25d3c', -.05)): _grup(lambda: rumah(0, 0, 0, 6, 4.4, 3, atap=a), (x, y, T(x, y) - .04), b, .36)
    [_kelapa(x, y, T(x, y) - .1, h, d, .62) for x, y, h, d in ((-9.4, 3.2, 2.9, .7), (-8.2, 6.4, 3.3, -.6), (-10.4, 6.8, 2.7, .5))]; [pohon(x, y, T(x, y) - .05, q) for x, y, q in ((6.4, 6.6, .8), (8.4, 4.4, .7), (10.2, 7.4, .9), (17.0, 6.6, .9), (-4.9, 8.4, .8), (.2, 8.2, .8), (5.4, 8.6, .8))]
    h = mat('rambu hijau', '#1f8f5a', .5, lapis=.3); pt = mat('rambu putih', '#fbfaf5', .6)
    for x in (-7.4, 4.9): zz = T(x, 2.2); antara((x, 2.2, zz), (x, 2.2, zz + 1.75), .05, mat('tiang rambu', '#c9ced8', .3, logam=.8)); kubus((1.25, .06, .72), (x, 2.12, zz + 1.75), h, .05); jala('panah', [(x - .38, 2.08, zz + 1.68), (x + .08, 2.08, zz + 1.68), (x + .08, 2.08, zz + 1.52), (x + .42, 2.08, zz + 1.75), (x + .08, 2.08, zz + 1.98), (x + .08, 2.08, zz + 1.82), (x - .38, 2.08, zz + 1.82)], [tuple(range(7))], pt, halus=False)
    zz = T(14.6, 3); antara((14.6, 3.0, zz), (14.6, 3.0, zz + 2.6), .06, mat('tiang rambu', '#c9ced8', .3, logam=.8)); kubus((1.7, .07, 1.0), (14.6, 2.93, zz + 2.4), h, .05); [bola(.13, (14.6 + d, 2.86, zz + 2.62), pt, seg=16) for d in (-.36, 0, .36)]; [kubus((.22, .03, .34), (14.6 + d, 2.87, zz + 2.32), pt, .06) for d in (-.36, 0, .36)]
    for x, y, b, k in ((13.2, 2.4, '#e08a1e', True), (15.9, 2.2, '#2f6fd0', False), (16.7, 2.8, '#d9483b', False)): _tokoh(TEGAK, x, y, .3, T(x, y), .30, baju=b, kuncir=k)
    langit([(-1, '#a9c0a0'), (0, '#fdf2df'), (1, '#9fcdf0')], .75); matahari((.45, .55, -.8), 3.1, '#fff0d2', 3); kamera_datar(36, 14, (0, 0, 3.5)); return dict(tembus=True, terang=.05)
