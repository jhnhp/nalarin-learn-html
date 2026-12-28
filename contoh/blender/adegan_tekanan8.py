"""Gambar untuk IPA 4 Kelas 8, Tekanan pada Zat. Awalan p8s_ untuk pembuka dan cerita, p8_ untuk benda alat dan diagram.
_boneka() adalah tokoh yang sama dengan orang(), tetapi letak tangan dan kakinya ditentukan langsung, jadi benda yang dipegang pasti tersentuh."""
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import kapsul, profil, cakram, mobil, tas
from adegan_tatasurya7 import _kelapa, _pisang
from adegan_gelombang8 import halus, _meja_tua, _terang
from adegan_campuran8 import _acak, _butiran, _gundukan, _besi, _sekop, _gradasi, _lab, _kc, _kaca_tembus, _lengkung, _selubung, _uap, _es
from bentuk_organik import lebur, lubangi, belah, _pakai_pengubah

V = Vector
_nn = lambda x, y, z=0.: noise.noise(V((x, y, z)))

# ---------- tokoh ----------
def _tekuk(a, b, p, q, ke, nama=''):
    """Letak siku atau lutut di antara a dan b; panjang ruasnya p dan q, menekuk ke arah `ke`."""
    d = b - a; L = d.length; n = d / L
    if L > (p + q) * 1.001: print('#TOKOH %s kurang panjang %.2f' % (nama, L - p - q)); return a + d * p / (p + q)
    x = (p * p - q * q + L * L) / (2 * L); k = V(ke); k = k - n * k.dot(n); return a + n * x + k.normalized() * max(0, p * p - x * x) ** .5
def _boneka(pinggul, leher, tangan, kaki, hadap=0, toleh=None, tunduk=.05, s=1, baju='#2f6fd0', celana='#33415c', rambut='#2a1d18', kulit='#c98d62', sepatu='#f2f2ee', siku=None, lutut=None, jari=None, topi=None, kuncir=False, pendek=False, panjang=False, maju=.1, buka=.52, kerah=None, kaus=None):
    """Tokoh mainan setinggi 2,8 s. pinggul dan leher: titik dunia. tangan dan kaki: (kanan, kiri) menurut si tokoh; kaki = letak telapaknya.
    hadap: arah badan (0 = ke kanan gambar, positif berlawanan jarum jam dari atas). siku, lutut, jari: arah tekukan dan arah ujung kaki kalau perlu lain."""
    u = .5 * s; H, N = V(pinggul), V(leher); F = V((cos(hadap), sin(hadap), 0)); L = V((-sin(hadap), cos(hadap), 0)); Z = V((0, 0, 1)); d = N - H
    b, c, k, sp = mat('baju', baju, .75, benjol=.15, frek=18), mat('celana', celana, .8, benjol=.15, frek=18), mat('kulit', kulit, .55, sss=.15), mat('sepatu', sepatu, .5)
    kapsul(H + d.normalized() * .1 * u, H + d * .86, .43 * u, b, .47 * u); kapsul(H - L * .13 * u, H + L * .13 * u, .40 * u, c); K = N + F * maju * u + Z * .78 * u; kb = mat('kaus kaki', kaus, .85, benjol=.2, frek=20) if kaus else k
    if kerah: bubut([(.14 * u, .22 * u), (.27 * u, .19 * u), (.60 * u, -.10 * u), (.62 * u, -.15 * u), (.55 * u, -.16 * u), (.14 * u, .06 * u)], mat('kerah', kerah, .85, benjol=.2, frek=20), N - Z * .02 * u, sudut=0, rot=d.to_track_quat('Z', 'Y').to_euler()); antara(H + d * .9, K, .17 * u, k)
    with Kumpul() as g:
        bola(.60 * u, (0, 0, 0), k, (1, .95, 1.06)); bola(.10 * u, (.60 * u, 0, -.06 * u), k); r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.635 * u, (-.12 * u, 0, .13 * u), r, (1, 1, .98), goyang=.05)
        if kuncir: bola(.3 * u, (-.78 * u, 0, .22 * u), r); kapsul((-.85 * u, 0, .15 * u), (-1.0 * u, 0, -.75 * u), .23 * u, r, .1 * u)
        for y in (-.24, .24): bola(.065 * u, (.545 * u, y * u, .02 * u), mat('mata', '#1c1512', .2))
        if topi: topi(u)
    induk(g.isi, K, (0, tunduk, hadap if toleh is None else toleh))
    for i, t in enumerate((-1, 1)):
        P, T = H + L * t * .24 * u, V(kaki[i]); f = V(jari[i]) if jari and jari[i] else F; f = f.normalized(); A = T + Z * .294 * u; q = _tekuk(P, A, 1.15 * u, 1.15 * u, lutut[i] if lutut and lutut[i] else F + L * t * .15, 'kaki')
        kapsul(P, q, .30 * u, c, .25 * u); kapsul(q, A, *((.2 * u, kb, .16 * u) if pendek else (.25 * u, c, .19 * u))); o = bola(.27 * u, A + f * .15 * u - Z * .10 * u, sp, (1.55, .85, .72)); o.rotation_euler = f.to_track_quat('X', 'Z').to_euler()
        S, T = H + d * .86 + L * t * .44 * u, V(tangan[i]); q = _tekuk(S, T, .86 * u, .90 * u, siku[i] if siku and siku[i] else Z * -.8 - F * .5 + L * t * buka, 'tangan')
        kapsul(S, q, .21 * u, b, .18 * u); kapsul(q, T, .16 * u if panjang else .15 * u, b if panjang else k, .13 * u); bola(.18 * u, T, k)
    return K

# topi: ditaruh di kepala tokoh, satuannya u (setengah s)
def _caping(u):
    m = mat('caping', '#e0bd72', .8, benjol=.7, frek=26, jarak=.02, ragam=.4, gelap='#c0954a', frek2=9); P = [(1.32, .0), (1.3, .05), (.85, .33), (.42, .62), (.12, .84), (0, .88)]; bubut([(r * u, z * u) for r, z in P] + [(max(r - .05, 0) * u, (z - .06) * u) for r, z in P[::-1]], m, (-.03 * u, 0, .30 * u), sudut=0)
    for r, z in ((1.31, .0), (.86, .335), (.43, .625)): pipa([(r * u * cos(a), r * u * sin(a), (z + .31) * u) for a in [2 * pi * i / 32 for i in range(32)]], .022 * u, mat('jahitan caping', '#a5793a', .8), siklik=True)
    pipa([(.1 * u, -.62 * u, .35 * u), (.22 * u, -.60 * u, -.25 * u), (.3 * u, 0, -.66 * u), (.22 * u, .60 * u, -.25 * u), (.1 * u, .62 * u, .35 * u)], .022 * u, mat('tali caping', '#7d4a2a', .8))
def _helm(u, w='#f3c02e'):
    m = mat('helm', w, .3, lapis=.8); bubut([(.75 * u, .10 * u), (.74 * u, .2 * u), (.66 * u, .5 * u), (.42 * u, .74 * u), (0, .82 * u)], m, (-.05 * u, 0, 0), sudut=0); bola(.98 * u, (.12 * u, 0, .13 * u), m, (1, .86, .05)); kapsul((-.5 * u, 0, .62 * u), (.45 * u, 0, .66 * u), .07 * u, m)

# ---------- latar bersama ----------
def _awan(x, y, z, s=1, b=1, w='#ffffff', pj=.25):
    """Awan mainan: gumpalan yang alasnya rata."""
    a = _acak(b); m = mat('awan', w, 1, sss=.3, pijar=pj); n = 8
    for i in range(n): t = 2 * i / (n - 1) - 1; r = s * (.5 + .85 * (1 - t * t)) * a.uniform(.8, 1.15); bola(r, (x + t * 2.9 * s, y + a.uniform(-.5, .5) * s, z + r * .62), m, (1.15, .8, .82), 32, goyang=.1).visible_shadow = False
def _bakau(x, y, z=0, s=1, b=1, akar=True):
    """Pohon bakau: akar tunjang yang melengkung ke lumpur dan tajuk rimbun."""
    a = _acak(b); k = mat('akar bakau', '#8d7258', .9, benjol=.5, frek=8, ragam=.4, gelap='#6a523c'); d = [mat('tajuk bakau%d' % i, w, .85, benjol=1, frek=4.5, jarak=.2, ragam=.7, gelap=campur(w, '#14351d', .55), frek2=1.6) for i, w in enumerate(('#4f9150', '#5fa257', '#447f49'))]
    P = lambda *q: tuple(V((x, y, z)) + V(q) * s); pipa([P(0, 0, .9), P(.05, 0, 1.7), P(-.05, .05, 2.6)], .14 * s, k)
    if akar:
        for i in range(11): q = 2 * pi * i / 11 + a.uniform(-.2, .2); r = a.uniform(.75, 1.5); h = a.uniform(.8, 1.7); pipa([P(.05 * cos(q), .05 * sin(q), h), P(r * .55 * cos(q), r * .55 * sin(q), h * .92), P(r * .95 * cos(q), r * .95 * sin(q), h * .4), P(r * cos(q), r * sin(q), -.15)], .05 * s, k, ujung=lambda t: 1.2 - .5 * t)
    for i in range(9): q = 2 * pi * i / 9 + a.uniform(-.3, .3); r = a.uniform(.5, 1.25) if i else 0; e = a.uniform(.62, .95); bola(e * s, P(r * cos(q), r * sin(q), 2.75 + a.uniform(-.25, .75)), d[i % 3], (1.15, 1.1, .85), 40, goyang=.28, frek=2.6)
def _kuntul(x, y, z, s=1, arah=1, b=0):
    """Burung kuntul putih yang mencari makan di lumpur."""
    p, h = mat('kuntul', '#fbfbf7', .7, sss=.1), mat('kaki kuntul', '#3a3a3a', .6); P = lambda a, c, y_=0: (x + arah * a * s, y + y_ * s, z + c * s)
    bola(.34 * s, P(0, 1.35), p, (1.5, .75, .8), 32, (0, arah * .25, 0)); bola(.2 * s, P(-.55, 1.25), p, (1.6, .6, .5), 24, (0, arah * .3, 0)); H = [P(.35, 1.5), P(.62, 1.75), P(.45, 2.1), P(.6, 2.4), P(.78, 2.42)] if not b else [P(.35, 1.45), P(.8, 1.55), P(1.0, 1.15), P(1.15, .75), P(1.25, .6)]
    pipa(H, .09 * s, p, ujung=lambda t: 1.35 - .5 * t); e = V(H[-1]); bola(.12 * s, e, p, (1.2, .8, .85), 20); antara(e, e + V((arah * .5 * s, 0, (-.06 if not b else -.42) * s)), .045 * s, mat('paruh kuntul', '#e8a62c', .4), .008 * s)
    for i in (-1, 1): antara(P(.02 + i * .08, 1.1, i * .1), P(-.02 + i * .16, 0, i * .1), .025 * s, h)
def _kerang(titik, m, alur=None, seg=22):
    """Kerang darah berusuk, semuanya dalam satu jala. titik: [(x, y, z, r)]; alur = bahan di sela rusuknya."""
    bm = bmesh.new(); a = _acak(4)
    for x, y, z, r in titik:
        q = bmesh.ops.create_uvsphere(bm, u_segments=seg * 2, v_segments=seg, radius=1)['verts']; M = Matrix.Translation((x, y, z)) @ Euler([a.uniform(-.7, .7), a.uniform(-.7, .7), a.uniform(0, 6.3)]).to_matrix().to_4x4() @ Matrix.Diagonal((r, r * .86, r * .72, 1))
        for f in {f for v in q for f in v.link_faces}: k = f.calc_center_median(); f.material_index = 1 if cos(math.atan2(k.y, k.x + 1.05) * 26) < -.25 or abs(k.z) < .05 else 0
        for v in q: t = math.atan2(v.co.y, v.co.x + 1.05); v.co = M @ (v.co * (1 + .06 * cos(t * 26) * min(1, 1.2 * (1 + v.co.x))))
    o = dari_bm('kerang', bm, m, (0, 0, 0), (0, 0, 0), True, 0); o.data.materials.append(alur or mat('alur kerang', '#7a5640', .8)); return o

# ---------- pembuka ----------
LANGIT = ([(-1, '#cfe8ff'), (0, '#dcf0ff'), (.05, '#aed8fb'), (.18, '#62aef3'), (.5, '#3a8fe6'), (1, '#2674cf')], 1.12)
def _siang8(arah=(.45, .7, -.62), kuat=3.6, bawah='#b9b08c', w='#ffe6bd', langit_=.85): langit([(-1, bawah), (0, '#eef7ff'), (.14, '#b5dcfb'), (1, '#4a94de')], langit_, LANGIT); matahari(arah, kuat, w, 1.5)
def _gelap_dalam(m, z0, z1, w='#1d1510'):
    """Menggelapkan bahan m menurut kedalaman: utuh di z0, warna w di z1. Dipakai supaya lubang terbaca dalam."""
    n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; s = p.inputs['Base Color'].links[0].from_socket; g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0]); q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs[1].default_value = z1; q.inputs[2].default_value = z0; l.new(x.outputs['Z'], q.inputs[0])
    c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; l.new(q.outputs[0], c.inputs[0]); c.inputs[6].default_value = warna(w); l.new(s, c.inputs[7]); l.new(c.outputs[2], p.inputs['Base Color']); k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; k.inputs[1].default_value = p.inputs['Coat Weight'].default_value; l.new(q.outputs[0], k.inputs[0]); l.new(k.outputs[0], p.inputs['Coat Weight']); r = n.new('ShaderNodeMapRange'); r.inputs[3].default_value = .95; r.inputs[4].default_value = p.inputs['Roughness'].default_value; l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Roughness']); return m
def _selaput(nama, w, a, kuat=1):
    """Lapisan tipis berwarna yang tembus pandang rata dan tidak menerima bayangan."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); t = n.new('ShaderNodeBsdfTransparent'); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); e.inputs[1].default_value = kuat; x = n.new('ShaderNodeMixShader'); x.inputs[0].default_value = a; o = n.new('ShaderNodeOutputMaterial'); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o.inputs[0]); return m
def _kabur_jauh(m, y0, y1, w):
    """Warna bahan m berangsur menjadi w dari y0 ke y1, seperti dasar laut yang hilang di air keruh."""
    n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; s = p.inputs['Base Color'].links[0].from_socket; g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0]); q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs[1].default_value = y0; q.inputs[2].default_value = y1; l.new(x.outputs['Y'], q.inputs[0])
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); f = n.new('ShaderNodeMixShader'); l.new(q.outputs[0], f.inputs[0]); l.new(p.outputs[0], f.inputs[1]); l.new(e.outputs[0], f.inputs[2]); o = next(k for k in n if k.type == 'OUTPUT_MATERIAL'); l.new(f.outputs[0], o.inputs[0]); return m
def p8s_lumpur():
    """Pencari kerang meluncur di atas papan tongkah di pantai berlumpur saat surut; di dekatnya sederet lubang bekas kaki yang dalam."""
    HADAP, O = -.30, V((-.15, .1, 0)); c, d = cos(HADAP), sin(HADAP); D = lambda a, b, z=0: V((O.x + a * c - b * d, O.y + a * d + b * c, z)); lokal = lambda x, y: ((x - O.x) * c + (y - O.y) * d, -(x - O.x) * d + (y - O.y) * c)
    jejak = [(-4.7 + 1.12 * i, -2.0 + .27 * (-1) ** i + .06 * sin(i * 2.1)) for i in range(9)]; kaki = (-1.56, -.64); lubang = [(e, f, .31 + .03 * sin(i * 3), .27 + .02 * sin(i * 5), i) for i, (e, f) in enumerate(jejak)] + [(*kaki, .24, .19, 20)]
    genang = [(-4.9, 2.9, 2.5, .12), (4.6, 2.2, 2.0, .12), (1.0, 5.2, 2.8, .11), (5.0, -2.9, 1.2, .10), (-3.4, 8.2, 3.6, .12), (6.4, 8.2, 3.0, .12)]
    def lumpur(x, y):
        a, b = lokal(x, y); h = .02 + .05 * _nn(x * .5, y * .7) + .024 * _nn(x * 1.9, y * 2.6, 3) + .010 * _nn(x * 6, y * 7, 5)
        for gx, gy, r, dl in genang:
            q = ((x - gx) / r) ** 2 + ((y - gy) / (r * .45)) ** 2
            if q < 6: h -= dl * math.exp(-q)
        if -1.2 < b < 1.2 and a < 2.7:
            w = abs(b) / .5; m = halus(-1.3, -1.8, a) * halus(1.12, .9, w); h = h * (1 - m) + (-.05 + .01 * _nn(a * 1.2, b * 9) + .006 * _nn(a * 9, b * 9)) * m + .08 * math.exp(-((w - 1.22) / .17) ** 2) * halus(-1.3, -1.8, a) * (.8 + .6 * _nn(a * 2.2, b, 2))
            p = halus(1.05, .92, w) * halus(-1.85, -1.75, a) * halus(2.6, 2.3, a); h = h * (1 - p) + min(h, .0) * p + .06 * math.exp(-((w - 1.12) / .13) ** 2) * halus(-1.8, -1.6, a) * halus(2.5, 2.0, a)
        if -4 < b < 0:
            for e, f, r1, r2, i in lubang:
                if abs(a - e) < .8: q = (((a - e) / r1) ** 2 + ((b - f) / r2) ** 2) ** .5 * (1 + .22 * _nn(a * 4, b * 4, i)); h += -.7 * halus(1.08, .7, q) + (.075 + .05 * _nn(a * 5, b * 5, i + 9)) * math.exp(-((q - 1.32) / .22) ** 2)
        return h
    lm = _gelap_dalam(mat('lumpur', '#a08a70', .34, lapis=.5, benjol=.35, frek=9, jarak=.03, ragam=.6, gelap='#705c49', frek2=1.4), -.05, -.125); air = mat('genangan', '#5f7f92', .025, lapis=1, ior=1.33)
    lembar(lambda i, j: ((x := (i - .5) * 13 + 40 * (i - .5) ** 5 * 2.2), (y := -5.6 + 10.6 * j), lumpur(x, y)), 500, 380, lm); lembar(lambda i, j: ((x := (i - .5) * (19 + 150 * j)), (y := 4.96 + 60 * j ** 1.7), lumpur(x, y) if y < 40 else 0), 260, 140, lm)
    [silinder(1, .01, (gx, gy, -.072), air, 0).__setattr__('scale', (r * 1.35, r * .62, 1)) for gx, gy, r, _ in genang]; kubus((400, 80, .02), (0, 52, -.066), air, 0); kubus((900, 300, .1), (0, 235, -.05), mat('laut jauh', '#4f9fc4', .25, lapis=.5), 0)
    # papan tongkah
    kp = kayu('papan tongkah', '#c89058', '#85552d', .9, 'X', .5, .2); naik = lambda t: max(0, (t - .66) / .34)
    with Kumpul() as g: lembar(lambda i, j: (-1.78 + 4.9 * i - .15 * naik(i) ** 3, (2 * j - 1) * .475 * (1 - .66 * naik(i) ** 2.6) * (1 - .3 * max(0, (.05 - i) / .05) ** 2), .075 + .62 * naik(i) ** 2), 70, 12, kp, tebal=.09)
    induk(g.isi, O, (0, 0, HADAP))
    # baskom berisi kerang
    bs = mat('baskom', '#1f78e0', .3, lapis=.6); p = D(1.12, 0, .12); bubut([(0, 0), (.36, 0), (.40, .03), (.55, .40), (.60, .42), (.61, .45), (.58, .46), (.52, .42), (.37, .05), (0, .05)], bs, p, seg=72); r = _acak(6); kr = mat('kerang', '#f0dfc2', .55, lapis=.3, ragam=.5, gelap='#b58f6c', frek2=7)
    isi = []
    for i in range(80): q, e = r.uniform(0, 6.3), r.random() ** .55 * .39; isi.append((p.x + e * cos(q), p.y + e * sin(q), p.z + .335 + .25 * (1 - (e / .5) ** 2) * r.uniform(.6, 1.05), r.uniform(.10, .135)))
    _kerang(isi + [(*D(a, b, .05), .13) for a, b in ((2.95, -1.3), (3.35, -1.12), (1.35, -3.05))], kr)
    # pencari kerang
    _boneka(D(-.62, 0, .95), D(.32, 0, 1.62), [D(.68, -.36, .64), D(.68, .36, .64)], [D(*kaki, -.22), D(-1.34, .2, .07)], HADAP, tunduk=.12, s=1.3, baju='#ea5a2c', celana='#3b4f86', kulit='#a86c45', sepatu='#a86c45', panjang=True, pendek=True, lutut=[None, D(1, 0) - D(0, 0) - V((0, 0, 1))], jari=[D(1, 0) - D(0, 0) - V((0, 0, .2)), D(-1, 0) - D(0, 0) - V((0, 0, .12))], topi=_caping, maju=.22)
    # latar: garis bakau, kuntul, awan pagi
    a = _acak(3); [_bakau(x, y, -.1, s, i, True) for i, (x, y, s) in enumerate(((-9.3, 15, 1.3), (-15.5, 18, 1.7), (12.6, 16.5, 1.5), (17.8, 19, 1.7)))]; tj = [mat('bakau jauh%d' % i, w, .95, benjol=1, frek=2.4, jarak=.3, ragam=.7, gelap=campur(w, '#1d3f2c', .5), frek2=.9) for i, w in enumerate(('#5b9560', '#6aa267', '#4f8857'))]
    for y, e0, z in ((62, 1.5, 1.5), (59, 1.15, .95)):
        for i in range(84): x = -66 + i * 1.6; e = e0 * a.uniform(.8, 1.25); bola(e, (x + a.uniform(-.4, .4), y + a.uniform(-1, 1), z + e * .3), tj[i % 3], (1.2, .8, .9), 24, goyang=.3, frek=2.4)
    kubus((140, .3, 1.6), (0, 60, .5), mat('sela bakau', '#33422c', 1), 0); ak = mat('akar jauh', '#7d6a55', .95); [antara((x, 58.5, .9), (x + a.uniform(-.5, .5), 58, -.1), .07, ak) for x in [-60 + .8 * i for i in range(150)]]
    _kuntul(-5.6, 8.5, -.05, .62, 1); _kuntul(-3.9, 10.2, -.05, .6, -1, 1); _kuntul(6.2, 10.0, -.05, .62, -1); _awan(-19, 90, 9.6, 1.9, 2, '#fff6ea'); _awan(21, 95, 11.0, 2.2, 5, '#fff6ea'); _awan(5, 110, 13.5, 1.5, 8, '#fff6ea')
    langit([(-1, '#a8937a'), (0, '#ffe3bd'), (.16, '#cfe4f2'), (1, '#4f97de')], .85, ([(-1, '#ffe9cc'), (0, '#ffe3bd'), (.02, '#ffedd2'), (.06, '#b5e0fb'), (.12, '#74bcf6'), (.3, '#3f95e8'), (1, '#2674cf')], 1.12)); matahari((.62, .5, -.5), 4.4, '#ffd9a0', 1.5); lampu((5, -7, 5), 200, 5, '#cfe2ff', (0, 0, 1)); kamera((-.9, -9.6, 2.75), (.05, .2, 1.3), 36); return dict(terang=.18)

def _blirik(w='#2f9468', alas='#f3f3ea'):
    """Email lurik (perabot blirik): bintik-bintik rapat di atas warna dasar."""
    m = mat('blirik' + w, w, .22, lapis=.8); n, l = m.node_tree.nodes, m.node_tree.links; k = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = 7; x.inputs['Detail'].default_value = 1.5; l.new(k.outputs['Object'], x.inputs['Vector'])
    r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = .50, warna(w); e[1].position, e[1].color = .57, warna(alas); l.new(x.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color']); return m
def _rapat(o, d=1e-4):
    """Menyatukan titik yang berimpit di sambungan jala, supaya garis sambungannya tidak terlihat."""
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=d); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth(); return o
def _nampan(pos, a, b, h, m, tepi, rot=0, n=4.5):
    """Nampan bersudut bulat (setengah panjang a, setengah lebar b, tinggi h)."""
    J = [(0, .05), (.5, .05), (.90, .05), (.935, .07), (.99, h - .06), (1.0, h - .02), (1.015, h), (1.04, h - .01), (1.05, h - .05)]
    def f(i, j):
        q = 2 * pi * i; c, s = cos(q), sin(q); k = (abs(c) ** n + abs(s) ** n) ** (-1 / n); x = j * (len(J) - 1); p = min(int(x), len(J) - 2); e, z = [J[p][o] + (J[p + 1][o] - J[p][o]) * (x - p) for o in (0, 1)]; d = (e - 1) * min(a, b); return ((a + d) * k * c if e > .85 else a * e * k * c, (b + d) * k * s if e > .85 else b * e * k * s, z)
    with Kumpul() as g: _rapat(lembar(f, 160, 40, m, tebal=.05)); pipa([((a + .045 * b) * k * c, (b + .045 * b) * k * s, h - .02) for c, s, k in [(cos(q), sin(q), (abs(cos(q)) ** n + abs(sin(q)) ** n) ** (-1 / n)) for q in [2 * pi * i / 90 for i in range(90)]]], .05, tepi, siklik=True)
    return induk(g.isi, pos, (0, 0, rot))
BOTOL = [(0, .07), (.62, .06), (.74, 0), (.92, .03), (1.03, .14), (1.06, .32), (1.06, 1.44), (1.045, 1.5), (1.015, 1.56), (1.045, 1.62), (1.06, 1.68), (1.06, 3.04), (1.045, 3.1), (1.015, 3.16), (1.045, 3.22), (1.06, 3.28), (1.06, 4.18), (1.045, 4.32), (.98, 4.5), (.86, 4.66), (.74, 4.78), (.68, 4.86), (.66, 4.92), (.66, 4.95), (.78, 4.97), (.78, 5.02), (.64, 5.04), (.63, 5.1), (.67, 5.13), (.63, 5.17), (.67, 5.21), (.63, 5.25), (.63, 5.36), (.60, 5.40)]   # r, z; 1 satuan = 5 cm
def _isi_botol(P, tinggi, k):
    """Profil isi botol: mengikuti dinding P yang dimasukkan sejauh k, berhenti mendatar di `tinggi`."""
    Q = [(max(r - k, 0), z + (k if z < .3 else 0)) for r, z in P if z < tinggi]; a = next(i for i, (r, z) in enumerate(P) if z >= tinggi); (r0, z0), (r1, z1) = P[a - 1], P[a]; e = r0 + (r1 - r0) * (tinggi - z0) / (z1 - z0) - k; return Q + [(e, tinggi), (0, tinggi)]
def _teko_blirik(pos, putar=0, s=1):
    """Teko email lurik hijau setinggi 4,1 s; coratnya ke arah `putar`."""
    e = _blirik()
    with Kumpul() as g:
        bubut([(0, 0), (1.0, 0), (1.12, .06), (1.26, .5), (1.3, 1.1), (1.18, 1.9), (.95, 2.6), (.80, 3.0), (.80, 3.1), (.86, 3.16), (.82, 3.2), (.76, 3.14), (0, 3.12)], e, sudut=60); bubut([(.88, 3.16), (.86, 3.24), (.55, 3.5), (.16, 3.62), (.10, 3.72), (0, 3.72)], e); bola(.2, (0, 0, 3.86), mat('kenop', '#1f2a28', .3, lapis=.6)); bubut([(1.27, .0), (1.31, .04), (1.27, .08)], mat('garis teko', '#1f2a28', .4), (0, 0, 1.06)); pipa([(1.05, 0, 1.0), (1.55, 0, 1.25), (1.8, 0, 2.0), (2.25, 0, 2.85)], .24, e, ujung=lambda q: 1.35 - .75 * q)
        pipa([(-.85, 0, 2.75), (-1.6, 0, 2.95), (-2.0, 0, 2.1), (-1.75, 0, 1.1), (-1.18, 0, .8)], .11, mat('gagang teko', '#1f2a28', .35, lapis=.6))
    return induk(g.isi, pos, (0, 0, putar), s)
def p8s_botol_bocor():
    """Meja di teras: botol plastik besar penuh air tanpa tutup di atas nampan, tiga potong selotip jingga menutup lubang di sisinya, dengan teko dan tutup botol di dekatnya. Tidak ada air yang memancar."""
    X, Z0 = -1.35, .12
    with Kumpul() as g:
        tanpa_bayang(bubut(BOTOL + [(r - .035, z) for r, z in BOTOL[::-1] if z > .1] + [(0, .105)], kaca('plastik botol', '#f3fbff', 0, 1.42), seg=128, sudut=60)); tanpa_bayang(bubut(_isi_botol(BOTOL, 4.42, .04), kaca('air botol', '#cfeaf8', 0, 1.333), seg=128, sudut=60)); pipa([(.905 * cos(q), .905 * sin(q), 4.425) for q in [2 * pi * i / 48 for i in range(48)]], .018, mat('tepi air', '#ffffff', .2, alfa=.55), siklik=True)
        st = mat('selotip', '#ff8216', .38, lapis=.35, benjol=.25, frek=5, jarak=.02); A = -.52
        for z in (.8, 2.4, 4.0):
            r = lambda q, z_=z: 1.072 + (.0 if abs(q) < .5 else .0) + .006 * _nn(q * 4, z_, 1)
            lembar(lambda i, j, z=z: (r(0) * cos(A + (i - .5) * 1.16) if i < .92 else r(0) * cos(A + .42 * 1.16) - sin(A + .42 * 1.16) * (i - .92) * 5.2 + cos(A + .42 * 1.16) * (i - .92) * 2.6, r(0) * sin(A + (i - .5) * 1.16) if i < .92 else r(0) * sin(A + .42 * 1.16) + cos(A + .42 * 1.16) * (i - .92) * 5.2 + sin(A + .42 * 1.16) * (i - .92) * 2.6, z + (j - .5) * .46 + .02 * sin(i * 7 + z)), 50, 6, st, tebal=.016)
    induk(g.isi, (X, .2, Z0)); _nampan((1.15, .35, 0), 4.45, 2.15, .42, mat('email putih', '#f7f7f1', .2, lapis=.8), mat('tepi nampan', '#2467c9', .25, lapis=.7))
    # tutup botol, gulungan selotip, teko blirik
    tb = mat('tutup botol', '#1f78e0', .35, lapis=.4)
    with Kumpul() as g: bubut([(0, .5), (.66, .5), (.74, .46), (.76, .4), (.76, .02), (.72, 0), (.69, .02), (.69, .42), (0, .42)], tb, seg=96); [kubus((.03, .05, .36), (.765 * cos(q), .765 * sin(q), .22), tb, .01, (0, 0, q), 1) for q in [2 * pi * i / 44 for i in range(44)]]
    induk(g.isi, (1.75, -3.0, .0), (0, 0, .4)); g_ = mat('gulungan', '#ff8216', .4, lapis=.35, benjol=.3, frek=14, jarak=.01)
    with Kumpul() as g: bubut([(.62, 0), (1.0, 0), (1.02, .02), (1.02, .44), (1.0, .46), (.62, .46), (.62, 0)], g_, seg=96); bubut([(.55, .01), (.62, .01), (.62, .45), (.55, .45), (.55, .01)], mat('karton', '#c69a66', .9), seg=96)
    induk(g.isi, (4.45, -2.85, 0), skala=.92); _teko_blirik((-5.75, 2.4, 0), -.35, .98)
    # meja papan, teras, pot, dan kebun
    k = [kayu('papan meja%d' % i, a, b, .55, 'X', .42, .3) for i, (a, b) in enumerate((('#cf9a5f', '#96602f'), ('#c68f55', '#8c582b'), ('#d8a66c', '#a06a37')))]; [kubus((26, 1.66, .4), (0, -6.4 + 1.7 * i, -.2), k[i % 3], .05) for i in range(7)]
    kubus((60, 14, .2), (0, 11, -5.5), mat('lantai teras', '#c9603f', .5, lapis=.2, ragam=.3, gelap='#b05236', frek=1), 0); dn = mat('dinding teras', '#fbf4e3', .9); kubus((60, .8, 3.4), (0, 14, -3.9), dn, .06); kubus((60, 1.2, .3), (0, 14, -2.1), mat('bibir teras', '#e6d7b8', .8), .08); [kubus((1.0, 1.0, 16), (x, 14, 2), dn, .1) for x in (-13.5, 14.5)]
    for x, w, s in ((-9.6, '#d2653f', 1.0), (-3.0, '#2f8f9d', .85), (4.4, '#e0a02c', .95), (10.0, '#d2653f', 1.05)): _pot(x, 14, -1.95, s, w, int(x * 7) % 5)
    kubus((300, 120, .2), (0, 76, -5.6), mat('rumput kebun', '#84bd55', .95, ragam=.4, gelap='#669c42', frek=.6), 0); [pohon(x, y, -5.5, s, w) for x, y, s, w in ((-15, 34, 5.6, '#5f9f47'), (-3.5, 42, 5.8, '#6fae50'), (9.5, 36, 5.4, '#5a9a45'), (21, 42, 6, '#6fae50'), (-27, 44, 6, '#6aa84e'))]
    langit([(-1, '#c9b79a'), (0, '#fff0dc'), (.3, '#cfe6fb'), (1, '#8fc1f2')], .75, ([(-1, '#cfe8ff'), (0, '#dff1ff'), (.15, '#a5d5fb'), (1, '#4f9be8')], 1.1)); matahari((.55, .62, -.62), 2.6, '#ffe6bd', 3); lampu((-9, -7, 9), 1300, 4, '#fff0d8', (0, 0, 2)); lampu((9, -6, 6), 420, 5, '#dbe8ff', (0, 0, 2)); kamera((.25, -15.6, 4.5), (.35, 0, 2.28), 41, .42, (X, -1, 2.4)); return dict(terang=.12)
def _pot(x, y, z, s, w, b=0):
    """Tanaman hias di pot untuk latar teras."""
    a = _acak(b + 3); bubut([(0, 0), (.75, 0), (.8, .05), (1.05, 1.35), (1.15, 1.4), (1.15, 1.65), (1.0, 1.65), (.95, 1.45), (0, 1.4)], mat('pot' + w, w, .7, lapis=.1), (x, y, z), seg=48).scale = (s,) * 3; d = [mat('daun pot%d' % i, q, .5, lapis=.2, ragam=.3) for i, q in enumerate(('#4f9f45', '#69b455', '#3f8a45'))]
    for i in range(16):
        q, r, h = 2 * pi * i / 16 + a.uniform(-.2, .2), a.uniform(1.0, 1.9) * s, a.uniform(1.6, 3.4) * s; O = V((x, y, z + 1.4 * s)); F = V((cos(q), sin(q), 0)); S = V((-sin(q), cos(q), 0))
        lembar(lambda u, v: tuple(O + F * r * v ** 1.2 + V((0, 0, h * (1.5 * v - .85 * v * v))) + S * (u - .5) * .75 * s * sin(pi * min(1, .1 + .9 * v)) ** .8 + V((0, 0, -.25 * s * abs(u - .5)))), 4, 10, d[i % 3])

def _bata(W=('#c0603e', '#cb6d48', '#b1532f')):
    """Tiga jala bata yang dipakai berulang, supaya dinding berisi ratusan bata tetap ringan."""
    H = []
    for i, w in enumerate(W):
        o = kubus((.6, .29, .2), (0, 0, 0), mat('bata%d' % i, w, .92, benjol=.5, frek=9, jarak=.02, ragam=.45, gelap=campur(w, '#5a2a1a', .4), frek2=3), .018, seg=2); H.append(o.data); bpy.data.objects.remove(o)
    return H
def _taruh(me, pos, rot=(0, 0, 0), s=(1, 1, 1)):
    o = bpy.data.objects.new('bata', me); kol.objects.link(o); o.location = pos; o.rotation_euler = rot; o.scale = s; return o
def _tembok(H, x0, x1, z0, baris, tepi=None, b=1, y=0, siar='#c9c2b5'):
    """Dinding bata sejajar sumbu x di antara x0 dan x1. tepi(k) = (x kiri, x kanan) baris ke-k untuk dinding yang belum jadi. Tebal .29, mukanya di y - .145."""
    a = _acak(b); m = mat('siar', siar, .95, benjol=.4, frek=12)
    if not tepi: kubus((x1 - x0, .262, baris * .235 + .06), ((x0 + x1) / 2, y, z0 + baris * .235 / 2 - .02), m, 0)
    for k in range(baris):
        l, r = tepi(k) if tepi else (x0, x1); x = x0 - (.32 if k % 2 else 0); z = z0 + k * .235; ada = []
        while x < r - .05:
            p, q = max(x, l), min(x + .605, r)
            if q - p > .12 and (x >= l - .33 and x + .605 <= r + .33): _taruh(H[a.randrange(3)], ((p + q) / 2, y + a.uniform(-.006, .006), z + .1), s=((q - p) / .6, 1, 1)); ada += [p, q]
            x += .64
        if ada and tepi: kubus((max(ada) - min(ada) - .02, .25, .27), ((max(ada) + min(ada)) / 2, y, z + .1), m, 0)
def p8s_selang_tukang():
    """Rumah setengah jadi. Selang bening berisi air biru melewati gundukan pasir dan tumpukan bata; tinggi air kedua ujungnya sama. Tukang menandai dinding kanan setinggi air itu."""
    AIR, XK, XN = 2.3, -4.75, 4.95; tanah = lambda x, y=0: -.075 * x + .03 * _nn(x * .9, y * .9) + .012 * _nn(x * 4, y * 4, 2)
    tm = mat('tanah halaman', '#b88f63', .96, benjol=.6, frek=7, jarak=.04, ragam=.45, gelap='#94704a', frek2=1.1); lembar(lambda i, j: ((x := (i - .5) * 60), (y := -9 + 38 * j), tanah(x, y)), 240, 150, tm); H = _bata()
    # dua dinding depan di atas pondasi batu, sudutnya menerus ke belakang
    bk = mat('batu kali', '#8f8d88', .9, benjol=.7, frek=5, ragam=.6, gelap='#64635f', frek2=2); a = _acak(12); sm = mat('adukan pondasi', '#bdb6a8', .95, benjol=.5, frek=9); slf = mat('sloof', '#aaa69d', .9, benjol=.35, frek=8, ragam=.4)
    def pondasi(x0, x1, y=0):
        kubus((x1 - x0 + .16, .5, 1.4), ((x0 + x1) / 2, y, -.42), sm, .03); kubus((x1 - x0 + .1, .42, .22), ((x0 + x1) / 2, y, .39), slf, .02)
        n = int((x1 - x0) / .42)
        for k in range(3): [bola(a.uniform(.2, .27), (x0 + (x1 - x0) * (i + .5 + .5 * (k % 2)) / (n + .5), y - .2, .1 - k * .36), bk, (1.05, .5, .8), 20, (0, a.uniform(-.5, .5), 0), goyang=.25) for i in range(n)]
    pondasi(-8.2, -3.65); pondasi(3.75, 8.6)
    _tembok(H, -8.2, -3.65, .5, 20, lambda k: (-8.2, -3.65 - max(0, k - 14) * .64), 3); _tembok(H, 3.75, 8.6, .5, 20, lambda k: (3.75 + max(0, k - 15) * .64, 8.6), 5)
    with Kumpul() as g: _tembok(H, 0, 5.6, .5, 15, lambda k: (0, 5.6 - max(0, k - 7) * .32), 7); kubus((5.7, .42, 1.6), (2.8, 0, -.3), slf, .02)
    induk(g.isi, (-3.80, .15, 0), (0, 0, pi / 2))
    with Kumpul() as g: _tembok(H, 0, 5.6, .5, 15, lambda k: (0, 5.6 - max(0, k - 9) * .32), 8); kubus((5.7, .42, 1.6), (2.8, 0, -.3), slf, .02)
    induk(g.isi, (3.90, .15, 0), (0, 0, pi / 2)); _tembok(H, -3.9, -1.9, .5, 11, lambda k: (-3.9, -1.9 - max(0, k - 6) * .32), 9, 5.7); _tembok(H, .1, 3.9, .5, 11, lambda k: (.1 + max(0, k - 5) * .64, 3.9), 10, 5.7); kubus((8, .4, 1.4), (0, 5.7, -.2), slf, .02)
    # gundukan pasir dan tumpukan bata
    P0, R, T = (-1.35, .55), 1.95, 1.5; ps = mat('pasir', '#e3bf80', .97, benjol=.6, frek=26, jarak=.02, ragam=.3, gelap='#c9a262', frek2=4); _gundukan(P0[0], P0[1], tanah(*P0) - .08, R, T, ps, .05, 5, 110)
    bx, by = 1.75, .35
    for k in range(4):
        for i in range(3):
            for j in range(2): (_taruh(H[a.randrange(3)], (bx - .64 + .64 * i + a.uniform(-.02, .02), by - .16 + .32 * j, tanah(bx) + .11 + .205 * k), (0, 0, a.uniform(-.03, .03))) if k % 2 == 0 else _taruh(H[a.randrange(3)], (bx - .80 + .32 * (i * 2 + j) , by + a.uniform(-.02, .02), tanah(bx) + .11 + .205 * k), (0, 0, pi / 2 + a.uniform(-.03, .03))))
    # selang: lintasannya mengikuti pasir dan bata; airnya sampai AIR di kedua ujung
    def dasar(x, y):
        q = ((x - P0[0]) ** 2 + (y - P0[1]) ** 2) ** .5 / R; z = tanah(x, y)
        if q < 1: z = max(z, tanah(*P0) - .08 + T * (1 - q ** 1.4) ** 1.15)
        if bx - .98 < x < bx + .98: z = max(z, tanah(bx) + .83)
        return z
    r1, r2 = .12, .096; ya = -.145 - .1 - r1
    N = [(-4.75, ya), (-4.7, ya), (-4.35, -.5), (-3.7, -.75), (-3.1, -.6), (-2.6, -.3), (-2.1, .0), (-1.6, .1), (-1.1, .1), (-.6, 0), (-.1, -.1), (.35, -.05), (.72, .1), (.95, .2), (1.4, .28), (1.9, .28), (2.45, .2), (2.72, .05), (3.0, -.2), (3.5, -.55), (4.1, -.75), (4.7, -.5), (4.93, ya), (4.95, ya)]
    J = [(x, y, dasar(x, y) + r1 + .01) for x, y in N[2:-2]]; bawah = [(XK, ya, z) for z in (AIR, 1.9, 1.4, .95)] + J + [(XN, ya, z) for z in (.35, .9, 1.5, AIR)]
    w = mat('air selang', '#0f7be0', .15, lapis=.6, pijar=.22); k = mat('selang bening', '#eaf6ff', .08, lapis=1, alfa=.17); tanpa_bayang(pipa(bawah, r2, w)); tanpa_bayang(pipa(bawah, r1, k)); ks = mat('selang kosong', '#c4dcea', .06, lapis=1, alfa=.62); [pipa([(x, ya, z) for z in (AIR - .02, 2.6, 2.9, 3.12)], r1, ks) for x in (XK, XN)]; [bubut([(r1 - .03, 0), (r1 + .006, 0), (r1 + .006, .03), (r1 - .03, .03), (r1 - .03, 0)], mat('bibir selang', '#f4fbff', .2, lapis=.6), (x, ya, 3.1), seg=32) for x in (XK, XN)]
    # bilah kayu di kedua dinding: selang diikat di situ, tinggi airnya ditandai garis merah
    bl = kayu('bilah patok', '#f3dcae', '#d9b67c', .8, 'Z', .6, .05); mr = mat('pensil merah', '#e0201a', .6, pijar=.1); kw = mat('klem', '#3f4756', .4, logam=.6)
    for x in (XK, XN): kubus((.74, .1, 3.0), (x, -.195, 1.95), bl, .02); [silinder(.035, .03, (x + e, -.25, z), kw, .008, (pi / 2, 0, 0), 16) for e in (-.28, .28) for z in (.75, 3.2)]; kubus((.74, .012, .07), (x, -.249, AIR), mr, 0); [kubus((.36, .1, .1), (x, ya + .02, z), kw, .03) for z in (2.86, 1.05)]
    # tukang
    X, Y = 3.42, -1.15; z = tanah(X); u = .5 * 1.18; uj = V((XN - .33, -.27, AIR)); pg = uj + V((-.52, -.30, -.26))
    _boneka((X, Y, z + 2.60 * u), (X + .16, Y + .05, z + 4.40 * u), [pg, (XN - .13, ya - .13, 2.66)], [(X + .34, Y - .26, z), (X - .34, Y + .12, z)], .22, toleh=-.34, tunduk=.0, s=1.18, baju='#2f77d0', celana='#6a4a34', kulit='#a86c45', topi=_helm)
    antara(pg - (uj - pg) * .35, uj, .055, mat('pensil', '#ffc21f', .4, lapis=.4)); antara(pg + (uj - pg) * .86, uj, .056, mat('ujung pensil', '#f0d9b0', .7), .012); _sekop((.05, 1.35, 2.35), (-.55, 1.0, .75), 1.5)
    # ember adukan, perancah bambu, pohon
    with Kumpul() as g: bubut([(0, 0), (.42, 0), (.56, .78), (.6, .8), (.6, .84), (.54, .84), (.41, .06), (0, .06)], mat('ember cor', '#2d3340', .5, lapis=.2)); silinder(.52, .1, (0, 0, .62), mat('adukan', '#a9a59b', .95, benjol=.8, frek=8)); pipa([(-.57, 0, .8), (-.62, -.3, .55), (0, -.62, .42), (.62, -.3, .55), (.57, 0, .8)], .02, kw)
    induk(g.isi, (-5.9, -1.5, tanah(-5.9, -1.5))); bb = kayu('bambu', '#d3b05f', '#a5823f', 1, 'Z')
    for x in (-3.0, .3, 3.2): antara((x, 7.6, -.4), (x, 7.6, 6.4), .1, bb)
    for zz in (2.9, 5.2): antara((-4.4, 7.5, zz), (4.6, 7.5, zz), .085, kayu('bambu palang', '#d3b05f', '#a5823f', 1, 'X'))
    [pohon(x, y, 0, s, w) for x, y, s, w in ((-9.5, 16, 2.4, '#62a549'), (-3.6, 19, 2.5, '#6fb052'), (2.4, 17, 2.3, '#5f9f47'), (8.4, 18, 2.6, '#6aab4e'), (14.5, 20, 2.7, '#5f9f47'))]; kubus((200, 80, .1), (0, 58, -.3), mat('rumput jauh', '#86bd58', .95), 0); _awan(-9, 60, 21, 2.2, 3); _awan(9, 70, 26, 2.4, 6)
    _siang8((.42, .72, -.62), 3.7, '#c9ab84'); r = _acak(21); _butiran([(x, y, tanah(x, y) + .01, r.uniform(.025, .07)) for x, y in [(r.uniform(-9, 9), r.uniform(-7, -.7)) for _ in range(420)]], mat('kerikil', '#9c8f80', .9, ragam=.5), 'kerikil'); [_taruh(H[i], (x, y, tanah(x, y) + .09), (0, e, q), (l, 1, 1)) for i, x, y, q, e, l in ((0, -3.2, -2.6, .5, 0, 1), (2, -2.75, -2.15, -.4, 0, .55), (1, .55, -1.7, 1.2, 0, 1))]; kamera((-.2, -16.6, 3.35), (.12, 0, 2.38), 41); return dict(terang=.14)

def _roda(x, y, z, r, t, kempis=0, velg='#dfe3ea', sisi=-1, miring=(0, 0, 0)):
    """Roda truk: ban beralur, velg baja, dan mur. `sisi` = arah muka luarnya (y). kempis: dasar bannya memipih setinggi itu dan menggembung ke samping."""
    k, v, d, c = mat('ban', '#25272e', .8, benjol=.2, frek=20), mat('velg', velg, .3, logam=.35, lapis=.4), mat('lubang velg', '#30343d', .6), mat('mur', '#8d95a3', .3, logam=1)
    h = t / 2; P = [(r * .60, -h * .72), (r * .70, -h * .98), (r * .84, -h * 1.02), (r * .94, -h * .92), (r * .985, -h * .74), (r, -h * .5), (r, -h * .30), (r * .965, -h * .27), (r * .965, -h * .20), (r, -h * .17), (r, h * .17), (r * .965, h * .20), (r * .965, h * .27), (r, h * .30), (r, h * .5), (r * .985, h * .74), (r * .94, h * .92), (r * .84, h * 1.02), (r * .70, h * .98), (r * .60, h * .72)]
    with Kumpul() as g:
        b = bubut(P + [P[0]], k, rot=(0, 0, 0), seg=96, sudut=35); me = b.data
        for q in me.vertices:   # sumbu roda = z lokal; bawah roda = -y lokal
            a = -q.co.y
            if kempis and a > 0:
                e = max(0, a - (r - kempis)); q.co.y = -min(a, r - kempis); s = halus(.35, 1, a / r) * halus(r * .62, r * .84, math.hypot(q.co.x, a)); q.co.z *= 1 + .55 * s; q.co.x *= 1 + .10 * s
        bubut([(0, h * .30), (r * .16, h * .32), (r * .2, h * .05), (r * .40, -h * .05), (r * .50, h * .45), (r * .565, h * .72), (r * .615, h * .86), (r * .63, h * .80), (r * .60, h * .55), (r * .60, -h * .7), (0, -h * .7)], v, seg=72); bubut([(0, h * .75), (r * .12, h * .73), (r * .15, h * .6), (r * .155, h * .2)], mat('naf', '#6a7180', .35, logam=.8), seg=48)
        [silinder(r * .062, .02, (r * .455 * cos(a), r * .455 * sin(a), h * .30), d, .004, (0, .55 * cos(a) * 0, 0), 20) for a in [2 * pi * (i + .5) / 8 for i in range(8)]]; [silinder(r * .035, h * .28, (r * .255 * cos(a), r * .255 * sin(a), h * .02), c, .008, seg=6) for a in [2 * pi * i / 6 for i in range(6)]]
    e = induk(g.isi, (0, 0, 0), (pi / 2, 0, 0 if sisi < 0 else pi)); f = induk([e], (x, y, z), miring); return f
def _truk_bak():
    """Truk bak kayu kabin kuning menghadap +x, muka bak kirinya di y = 1,45, tanah di z = 0. Poros belakang di x = -2,1 dan poros depan di x = 2,75; roda dipasang terpisah."""
    c, kc, h, bj, cr = mat('cat kabin', '#f7b21c', .25, lapis=1), mat('kaca truk', '#1c3046', .06, lapis=1), mat('plastik hitam', '#2a2d35', .6), mat('rangka truk', '#3b404b', .5, logam=.4), mat('krom', '#dfe3ea', .2, logam=1)
    lk = [(2.75 + .93 * cos(a), .74 + .93 * sin(a)) for a in [rad(8 + 12.4 * i) for i in range(12)]]; P = [(1.98, 3.25), (2.12, 3.46), (3.2, 3.48), (3.42, 3.36), (3.9, 2.12), (4.0, 1.95), (4.02, .82), (3.92, .74)] + lk + [(1.98, 1.35)]
    profil(P, 2.56, c, 0, .07); profil([(2.35, 2.12), (2.35, 3.12), (3.18, 3.12), (3.58, 2.12)], 2.60, kc, 0, .03); profil([(3.36, 3.30), (3.43, 3.24), (3.86, 2.18), (3.79, 2.16)], 2.24, kc, 0, .02); kubus((.10, 2.3, .34), (4.0, 0, 1.52), h, .03); kubus((.22, 2.62, .34), (4.02, 0, .86), mat('bemper', '#e9ecf1', .35, lapis=.4), .06)
    for s in (-1, 1):
        kubus((.08, .42, .3), (4.01, s * .95, 1.52), mat('lampu truk', '#fff6d8', .1, lapis=1, pijar=.5), .04); kubus((.2, .05, .16), (3.72, s * 1.29, 1.7), mat('sein', '#ff8a1c', .2, lapis=1, pijar=.3), .03); pipa([(2.28, s * 1.285, 1.5), (2.28, s * 1.285, 3.18), (3.24, s * 1.285, 3.18), (3.68, s * 1.285, 2.06), (3.68, s * 1.285, 1.72)], .014, h); kubus((.26, .05, .07), (2.55, s * 1.31, 1.92), h, .02)
        pipa([(3.45, s * 1.28, 2.9), (3.72, s * 1.55, 2.95), (3.76, s * 1.56, 2.8)], .025, h); kubus((.1, .26, .5), (3.76, s * 1.58, 2.55), h, .05); kubus((.5, .3, .07), (2.0, s * 1.15, .62), bj, .02)
    # rangka, tangki, per daun, poros belakang
    for s in (-1, 1):
        kubus((7.9, .16, .28), (-.15, s * .62, 1.2), bj, .03); [pipa([(-3.25, s * .98, 1.12 - .015 * i), (-2.65 - .1 * i, s * .98, .93 - .06 * i), (-2.1, s * .98, .86 - .06 * i), (-1.55 + .1 * i, s * .98, .93 - .06 * i), (-.95, s * .98, 1.12 - .015 * i)], .042, mat('per daun', '#565d6b', .45, logam=.8)) for i in range(3)]; kubus((.2, .42, .34), (-3.25, s * .86, 1.17), bj, .03); kubus((.2, .42, .34), (-.95, s * .86, 1.17), bj, .03); kubus((.34, .3, .1), (-2.1, s * .98, .97), bj, .02)
    antara((-2.1, -1.25, .74), (-2.1, 1.25, .74), .13, bj); bola(.36, (-2.1, 0, .74), bj, (1, .9, 1)); antara((-1.8, 0, .8), (1.6, 0, 1.0), .07, cr); silinder(.34, 1.3, (-.15, 1.18, .98), mat('tangki', '#c4cad4', .3, logam=.8), .05, (0, -pi / 2, 0)); [kubus((.06, .74, .74), (x, 1.18, .98), bj, .02) for x in (-.4, -1.2)]
    # bak: lantai, tiang, papan bercat, bak belakang, dan lampu
    L0, L1, W = -4.35, 1.78, 1.45; kubus((L1 - L0, 2 * W, .16), ((L0 + L1) / 2, 0, 1.56), mat('lantai bak', '#4d5563', .6, logam=.3), .03); wr = ['#1f8f86', '#2aa59b', '#1f8f86', '#f3eee0']; pn = [kayu('papan bak%d' % i, w, campur(w, '#0f3d3a', .35), .7, 'X', .5, .2) for i, w in enumerate(wr)]; tg = mat('tiang bak', '#d8432f', .4, lapis=.4)
    for i, w in enumerate(pn):
        z = 1.82 + .335 * i
        for s in (-1, 1): kubus((L1 - L0 - .06, .09, .31), ((L0 + L1) / 2, s * (W - .05), z), w, .025)
        for x in (L0 + .05, L1 - .05): kubus((.09, 2 * W - .1, .31), (x, 0, z), w, .025)
    for s in (-1, 1): [kubus((.13, .12, 1.52), (x, s * (W + .02), 2.3), tg, .03) for x in (L0 + .08, -2.85, -1.32, .2, L1 - .08)]; kubus((L1 - L0 + .06, .16, .1), ((L0 + L1) / 2, s * (W - .03), 3.1), tg, .03)
    for x in (L0 + .03, L1 - .03): kubus((.16, 2 * W + .02, .1), (x, 0, 3.1), tg, .03)
    [kubus((.1, .09, 1.45), (L0 - .02, y, 2.3), tg, .03) for y in (-.5, .5)]; kubus((.14, 2.5, .2), (L0 + .05, 0, 1.12), mat('bemper', '#e9ecf1', .35, lapis=.4), .04)
    for s in (-1, 1): kubus((.08, .44, .18), (L0 - .02, s * 1.02, 1.36), mat('lampu rem', '#d9241c', .15, lapis=1, pijar=.35), .03); kubus((.07, .16, .18), (L0 - .025, s * .7, 1.36), mat('sein', '#ff8a1c', .2, lapis=1, pijar=.3), .03)
    # muatan karung beras
    a = _acak(4); kr = [mat('karung%d' % i, w, .9, benjol=.35, frek=30, jarak=.012, ragam=.25, gelap=campur(w, '#8a7a5a', .4), frek2=2) for i, w in enumerate(('#f4efe0', '#ece4cf', '#f9f6ec'))]
    for k in range(2):
        for i in range(5):
            for j in range(3): o = bola(.56, (L0 + .72 + 1.17 * i + (.2 if k else 0) + a.uniform(-.04, .04), -.93 + .93 * j, 2.92 + .52 * k), kr[a.randrange(3)], (1.12, .84, .52), 36, (a.uniform(-.06, .06), a.uniform(-.06, .06), a.uniform(-.08, .08)), goyang=.07) if not (k and (i in (0, 4))) else None
def _dongkrak(x, y, z, angkat=.3, arah=0):
    """Dongkrak botol merah; puncaknya di z + .68 + angkat. Mengembalikan pangkal dan ujung soket tuasnya."""
    m, b, h = mat('cat dongkrak', '#e02a20', .28, lapis=1), _besi('#d5dae3', .2), mat('alas dongkrak', '#a81c14', .4, lapis=.6)
    with Kumpul() as g:
        kubus((.62, .56, .09), (0, 0, .045), h, .03); bubut([(0, .08), (.25, .08), (.25, .12), (.215, .16), (.215, .52), (.235, .54), (.235, .64), (.2, .68), (0, .68)], m); silinder(.115, .10 + angkat, (0, 0, .62), b, .01); silinder(.15, .07, (0, 0, .68 + angkat - .06), mat('kepala dongkrak', '#5b626f', .4, logam=.8), .015)
        silinder(.09, .34, (.27, 0, .08), m, .02); silinder(.045, .16, (.27, 0, .40), b, .008); antara((.2, 0, .60), (.40, 0, .56), .05, b); antara((.30, 0, .56), (.62, 0, .72), .065, h)
    induk(g.isi, (x, y, z), (0, 0, arah)); R = lambda p: V((x + p[0] * cos(arah), y + p[0] * sin(arah), z + p[2])); return R((.45, 0, .635)), R((.62, 0, .72))
def p8s_dongkrak_truk():
    """Truk bermuatan karung berhenti di bahu kiri jalan, ban belakangnya kempis. Sopir berjongkok menekan tuas dongkrak botol merah; ban cadangan bersandar di bak, segitiga pengaman di belakang truk."""
    X0 = -.55; tm = mat('bahu jalan', '#c2a274', .96, benjol=.6, frek=9, jarak=.04, ragam=.5, gelap='#a08256', frek2=1.2); t_ = lambda x, y: .02 * _nn(x * 1.2, y * 1.2) - .02
    lembar(lambda i, j: ((x := (i - .5) * 50), (y := -9 + 11 * j), t_(x, y)), 200, 60, tm); kubus((200, 6.4, .1), (0, 5.15, -.01), mat('aspal', '#5d626e', .92, benjol=.4, frek=30, ragam=.2), 0); g = mat('marka', '#f7f5ee', .7); [kubus((200, .12, .02), (0, y, .045), g, 0) for y in (2.2, 8.1)]; [kubus((1.7, .13, .02), (-34 + 3.6 * i, 5.15, .045), g, 0) for i in range(20)]
    # sawah, bukit, dan pohon di seberang jalan
    kubus((300, 5, .1), (0, 10.8, -.06), mat('tepi jalan', '#8fb85a', .95, ragam=.4, gelap='#6f9a43', frek=1), 0); rumput(-26, 26, 8.6, 13, 2600, mat('rumput tepi', '#79ab48', .8), (.2, .5), 0, .05); sw = [mat('sawah%d' % i, w, .9, ragam=.35, gelap=campur(w, '#3f7a2b', .4), frek=1.5, benjol=.5) for i, w in enumerate(('#a5cf58', '#8cc152', '#b9d968'))]
    [kubus((13.6, 9.4, 1.0 + .5 * j), (-49 + 14 * i + (j % 2) * 5, 18.5 + 10 * j, -.35 + .25 * j), sw[(i + 2 * j) % 3], .1) for i in range(8) for j in range(4)]; [kubus((300, 9.2, .9 + .5 * j), (0, 18.6 + 10 * j, -.35 + .25 * j), mat('pematang petak', '#a9b862', .95), 0) for j in range(4)]; kubus((300, 60, .1), (0, 40, -.08), mat('pematang sawah', '#8aa352', .95), 0)
    for x, y, r, h, w in ((-30, 120, 44, 15, '#6fa889'), (22, 135, 52, 20, '#7fb3a0'), (70, 125, 42, 13, '#6fa889'), (-78, 130, 40, 17, '#7fb3a0')): lembar(lambda i, j: (x + r * (2 * i - 1), y, -1 + (h * cos(pi / 2 * (2 * i - 1)) ** 1.3 * (1 + .18 * _nn(i * 6, x))) * j), 60, 1, pijar('bukit jauh', w, .85))
    [pohon(x, y, 0, s, w) for x, y, s, w in ((-13.5, 13.5, 1.9, '#5f9f47'), (11.5, 14.5, 2.0, '#6aab4e'), (17, 18, 2.3, '#5f9f47'), (-21, 19, 2.4, '#6fb052'), (3.2, 26, 2.1, '#62a549'), (-6, 27, 2.1, '#6aab4e'))]; _awan(-9, 100, 21.5, 2.6, 3); _awan(27, 108, 24, 2.4, 6); _awan(-38, 108, 22, 2.2, 9)
    # truk miring sedikit ke sisi ban yang kempis
    with Kumpul() as g: _truk_bak()
    induk(g.isi, (X0, 0, .02), (rad(1.6), 0, pi)); W = lambda x: X0 - x
    _roda(W(-2.1), -1.2, .74 - .23, .74, .42, .23); _roda(W(-2.1), 1.2, .74, .74, .42, sisi=1); _roda(W(2.75), -1.12, .74, .74, .42); _roda(W(2.75), 1.12, .74, .74, .42, sisi=1); _roda(-1.35, -3.45, .24, .74, .42, miring=(rad(-90), 0, .5))
    # dongkrak dan sopir
    A, B = _dongkrak(W(-3.18), -1.12, 0, .26, -.5); U = A + V((1.22, -.56, .34)); antara(A, U, .04, _besi('#cfd4de', .22)); antara(A + (U - A) * .82, U + (U - A) * .06, .062, mat('karet tuas', '#23262e', .7), tumpul=.03)
    u = .5 * 1.2; X, Y = U.x + 1.04, U.y + .34; _boneka((X, Y, .50), (X - .42, Y + .02, 1.46), [(X - .66, Y + .33, 1.03), U - (U - A) * .05], [(X - .62, Y + .26, 0), (X - .30, Y - .30, 0)], pi - .02, toleh=pi + .30, tunduk=.20, s=1.2, baju='#e8662b', celana='#3a4a78', kulit='#9a6440', lutut=[V((-1, .25, .9)), V((-1, -.45, .7))])
    # segitiga pengaman dan kunci roda
    with Kumpul() as g:
        mr, pt = mat('segitiga', '#e3241b', .3, lapis=.6, pijar=.25), mat('segitiga putih', '#ffffff', .5, pijar=.2); T = [(1.0 * cos(a), 1.0 * sin(a)) for a in (pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3)]
        for i in range(3): p, q = T[i], T[(i + 1) % 3]; kapsul((p[0], 0, p[1] + .6), (q[0], 0, q[1] + .6), .1, mr)
        kubus((.5, .3, .05), (0, .1, .03), mat('kaki segitiga', '#2a2d35', .6), .01); [antara((s * .55, .32, .03), (s * .3, 0, .22), .03, mat('kaki segitiga', '#2a2d35', .6)) for s in (-1, 1)]
    induk(g.isi, (6.72, 1.2, 0), (0, 0, .36), .62); kb = _besi('#aab1bf', .3); antara((1.0, -3.15, .06), (2.1, -2.95, .06), .045, kb); antara((1.45, -3.6, .06), (1.65, -2.5, .06), .045, kb)
    _siang8((.42, .75, -.62), 3.7); lampu((3, -9, 2.2), 260, 4, '#fff0d8', (2, 0, .8)); kamera((2.2, -11.2, 2.35), (.72, 0, 1.72), 31); return dict(terang=.12)

def p8s_sumur():
    """Sumur dibelah dari depan: dinding cincin beton, tanah berlapis, dan air di bagian bawah. Ember penuh masih terendam; talinya lewat katrol ke tangan anak yang menarik."""
    X0, R, T, DS, MA, Y = -1.75, 1.62, .28, -4.7, -2.5, .9
    # tanah yang dibelah: warnanya berlapis, lebih gelap di bawah muka air tanah
    tn = lapisan('tanah berlapis', [(0, '#6b6257'), (.30, '#7a6a55'), (.52, '#927551'), (.57, '#c39a62'), (.70, '#cf9f5f'), (.76, '#b8703f'), (.88, '#a85f35'), (.93, '#6e4a30'), (1, '#4f3522')], -6, 0, .26, .5, .95, .8)
    k1, k2 = X0 - R - T + .02, X0 + R + T - .02; jala('tanah', [(x, .015, z) for x in (-40, k1, k2, 40) for z in (-7, DS, -.02)], [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 7, 4), (6, 9, 10, 7), (7, 10, 11, 8)], tn, halus=False); r = _acak(8); bt = [mat('batu tanah%d' % i, w, .9, benjol=.6, frek=4, ragam=.5) for i, w in enumerate(('#a59c8d', '#8b8274', '#bdb29d'))]
    for i in range(58):
        x, z = r.uniform(-9.5, 9.5), r.uniform(-5.2, -.75)
        if abs(x - X0) > R + T + .3: q = r.uniform(.07, .22) * (1.5 if z < -3 else 1); bola(q, (x, .02, z), bt[i % 3], (1.25, .5, .85), 20, (0, r.uniform(-.5, .5), 0), goyang=.3)
    ak = mat('akar', '#c9a77c', .85)
    for x in (-8.6, -7.7, 5.3, 6.4, 7.6): [pipa([(x + q * .1, -.01, .05), (x + q * .25, -.03, -.4), (x + q * .55 + .1 * sin(x), -.02, -.85 - .25 * abs(q))], .035, ak, ujung=lambda u: 1.3 - 1.1 * u) for q in (-1, .1, .9)]
    # cincin beton sumur, separuh belakangnya
    bn = mat('beton sumur', '#cfcac0', .9, benjol=.4, frek=7, jarak=.03, ragam=.55, gelap='#a7a294', frek2=1.3); bubut([(R, DS), (R, .9), (R + .02, .95), (R + T - .02, .95), (R + T, .9), (R + T, DS)], bn, (X0, 0, 0), 0, pi, 72); nt = mat('nat', '#7f7a70', .95)
    for k in range(6): z = .02 - .94 * k; pipa([(X0 + (R - .004) * cos(q), (R - .004) * sin(q), z) for q in [pi * i / 24 for i in range(25)]], .022, nt); [kubus((T, .012, .035), (X0 + s * (R + T / 2), -.003, z), nt, 0) for s in (-1, 1)]
    bubut([(0, 0), (R, 0), (R, .16), (0, .16)], mat('pasir dasar', '#b9a888', .95, benjol=.8, frek=9), (X0, 0, DS - .02), 0, pi, 48)
    # air
    tanpa_bayang(bubut([(0, DS + .1), (R - .008, DS + .1), (R - .008, MA), (0, MA)], mat('air sumur', '#0d9df5', 1, alfa=.12), (X0, 0, 0), 0, pi, 72), bubut([(R - .03, DS + .1), (R - .03, MA)], mat('air dalam sumur', '#0b93ee', 1, alfa=.46), (X0, 0, 0), 0, pi, 72, tutup=False), bubut([(0, 0), (R - .01, 0), (R - .01, .01), (0, .01)], mat('muka air sumur', '#a5dcf7', .05, lapis=1, benjol=.25, frek=3, jarak=.03, alfa=.62), (X0, 0, MA), 0, pi, 72)); kubus((2 * R - .02, .02, .035), (X0, -.004, MA), mat('garis air', '#e6f7ff', .2, pijar=.35), 0)
    # ember, tali, katrol
    em = mat('ember', '#ff5a14', .35, lapis=.5, pijar=.12); E = V((X0, Y, -4.38)); bubut([(0, 0), (.50, 0), (.54, .05), (.68, 1.05), (.73, 1.07), (.73, 1.15), (.66, 1.15), (.51, .08), (0, .08)], em, E); pipa([E + V(p) for p in ((-.70, 0, 1.08), (-.62, 0, 1.45), (0, 0, 1.82), (.62, 0, 1.45), (.70, 0, 1.08))], .035, _besi('#e3e7ee', .25)); G = E + V((0, 0, 1.70))
    C, rk = V((X0 + .40, Y, 3.12)), .40; X = X0 + 3.95; L2 = V((X - .46, Y - .08, 1.92)); f = math.atan2(L2.z - C.z, L2.x - C.x); f = math.atan2(L2.z - (C.z + rk * cos(f)), L2.x - (C.x - rk * sin(f))); S = V((C.x - rk * sin(f), Y, C.z + rk * cos(f))); a1 = math.atan2(S.z - C.z, S.x - C.x); L1 = L2 + (S - L2).normalized() * .44; tl = mat('tali timba', '#e2bd76', .85, benjol=.8, frek=22, jarak=.02)
    pipa([G, (C.x - rk, Y, 0), *[(C.x + rk * cos(q), Y, C.z + rk * sin(q)) for q in [pi + (a1 - pi) * i / 10 for i in range(11)]], L2, L2 + V((.10, -.04, -.22)), L2 + V((.16, -.10, -1.1)), L2 + V((.1, -.2, -1.80)), L2 + V((-.35, -.25, -1.84)), L2 + V((-.5, .0, -1.82)), L2 + V((.0, .15, -1.82))], .052, tl, jenis='POLY'); bola(.10, G + V((0, 0, .06)), tl, (1, 1, 1.2), 20)
    kt = mat('katrol', '#3d82d8', .35, lapis=.6); o = bubut([(0, -.09), (rk + .1, -.09), (rk + .1, -.06), (rk - .02, -.03), (rk - .02, .03), (rk + .1, .06), (rk + .1, .09), (0, .09)], kt, C, seg=72); o.rotation_euler = (pi / 2, 0, 0); cakram(C.x, C.y - .1, C.z, .09, .24, _besi('#8d95a3', .3)); [kubus((.1, .035, .74), (C.x, C.y + s * .14, C.z + .28), _besi('#6f7683', .4), .01) for s in (-1, 1)]
    ky = kayu('tiang timba', '#a8703f', '#6b4123', .8, 'Z'); kx = kayu('palang timba', '#a8703f', '#6b4123', .8, 'X'); PX = X0 - 2.35; kubus((.3, .3, 4.3), (PX, Y, 2.05), ky, .04); kubus((3.5, .28, .28), (PX + 1.52, Y, 3.88), kx, .04); antara((PX + .05, Y, 2.6), (PX + 1.25, Y, 3.8), .11, ky)
    # anak yang menarik tali
    u = .5 * 1.2; _boneka((X, Y - .08, 1.40), (X + .24, Y - .08, 2.45), [L2, L1], [(X + .40, Y + .16, .10), (X - .62, Y - .30, .10)], pi, toleh=pi + .30, tunduk=.12, s=1.2, baju='#f7c52b', celana='#2f62c9', kulit='#b97d54', kuncir=True, pendek=True, sepatu='#e0453a')
    # permukaan: lantai semen setengah lingkaran, rumput, gentong, halaman
    lembar(lambda i, j: ((d := (R + T - .05) + 90 * j ** 2.2), (X0 + d * cos(pi * i), d * sin(pi * i), .015 * _nn(d * cos(pi * i), d * sin(pi * i)) * min(1, d)))[1], 90, 60, mat('rumput halaman', '#8ec25a', .95, ragam=.45, gelap='#6b9c42', frek=1.5, benjol=.4)); bubut([(R + T - .03, -.03), (R + T - .03, .10), (4.55, .10), (4.6, .06), (4.6, -.03)], mat('lantai semen', '#d8d2c4', .9, benjol=.3, frek=9, ragam=.4, gelap='#bdb6a6', frek2=1), (X0, 0, 0), 0, pi, 90)
    rp = mat('bilah rumput', '#76ad46', .8); rumput(-12, X0 - 4.6, 0, .5, 700, rp, (.16, .42), 0, .03); rumput(X0 + 4.6, 12, 0, .5, 900, rp, (.16, .42), 0, .03); rumput(-26, 26, 6, 22, 3000, rp, (.2, .45), 0, .05)
    gt = mat('gentong', '#cf6a40', .6, lapis=.25, benjol=.25, frek=9, ragam=.4, gelap='#b2532e', frek2=2); bubut([(0, 0), (.5, 0), (.62, .08), (.98, .7), (1.0, 1.1), (.78, 1.6), (.58, 1.78), (.62, 1.92), (.72, 1.98), (.68, 2.03), (.52, 1.96), (.5, 1.8), (0, 1.8)], gt, (X0 - 4.75, 1.6, 0), sudut=60); silinder(.52, .02, (X0 - 4.75, 1.6, 1.86), mat('air gentong', '#8fc9e6', .05, lapis=1), 0)
    with Kumpul() as g: rumah(0, 0, 0, 7.4, 4.6, 3.2, '#fbeccb', '#cf5a37')
    induk(g.isi, (8.6, 15, 0), (0, 0, -.18)); [_pisang(x, y, 0, s) for x, y, s in ((-11.9, 9.5, 2.2), (2.9, 13, 1.8))]; [pohon(x, y, 0, s, w) for x, y, s, w in ((-14.5, 19, 2.5, '#5f9f47'), (-5.5, 22, 2.4, '#6fb052'), (1.6, 24, 2.2, '#62a549'), (15.5, 22, 2.7, '#6aab4e'))]; _awan(-17, 80, 12.2, 1.7, 3); _awan(4.5, 80, 13.0, 1.6, 6); _awan(17, 90, 12.8, 1.7, 9)
    _siang8((.38, .72, -.66), 3.4); lampu((X0 - 1, -11, -1.0), 620, 5, '#eaf6ff', (X0, 0, -2.6)); kamera((.35, -19.5, 1.25), (.35, 0, -.36), 38.6); return dict(terang=.16)

def _feri():
    """Kapal feri putih-biru menghadap kanan, panjang 11,6 satuan, garis airnya di z = 0, lunasnya di z = -1,2. Buritannya di x = -5,4."""
    L = 5.4; pt, bi, kc, jg, hm = mat('putih feri', '#fbfaf4', .35, lapis=.5), mat('biru feri', '#1f63c4', .35, lapis=.5), mat('kaca feri', '#1b3350', .08, lapis=1), mat('jingga sekoci', '#ff7a1f', .35, lapis=.5), mat('besi feri', '#39414f', .5)
    # lambung: warnanya menurut ketinggian (merah di bawah garis air, garis putih, lalu biru)
    m = mat('lambung feri', '#ffffff', .33, lapis=.5); n, l = m.node_tree.nodes, m.node_tree.links; g = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = -2; q.inputs[2].default_value = 2; l.new(g.outputs['Position'], s.inputs[0]); l.new(s.outputs['Z'], q.inputs[0])
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'; e = r.color_ramp.elements; e[0].position, e[0].color = 0, warna('#c8322a'); e[1].position, e[1].color = .535, warna('#f7f5ee'); x = e.new(.565); x.color = warna('#1f63c4'); x = e.new(.75); x.color = warna('#fbfaf4'); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color'])
    w = lambda t: 1.36 * (1 - .97 * max(0, (t - .3) / .7) ** 2.3) * (1 - .10 * max(0, -t) ** 4); at = lambda t: 1.22 + .5 * max(0, (t - .3) / .7) ** 2; ba = lambda t: -1.2 + .55 * max(0, (t - .8) / .2) ** 2 + .75 * max(0, (-t - .72) / .28) ** 1.4
    def badan(u, v): t = 2 * u - 1; a = pi * v; c, d = cos(a), sin(a); zt, zb = at(t), ba(t); z = zt - (zt - zb) * d ** .42; return (L * t + .95 * max(0, (t - .3) / .7) ** 1.6 * (z - zb) / (zt - zb), -(w(t) + .015) * math.copysign(abs(c) ** .62, c), z)
    lembar(badan, 90, 44, m, tebal=.03); jala('buritan', [badan(0, i / 44) for i in range(45)], [tuple(range(45))], m, halus=False); lembar(lambda i, j: (L * (2 * i - 1) + .8 * max(0, ((2 * i - 1) - .3) / .7) ** 1.6, (2 * j - 1) * w(2 * i - 1) * .97, at(2 * i - 1) - .10), 60, 4, mat('geladak feri', '#6fa37f', .7)); pipa([(p[0], p[1] - .015, p[2] + .02) for p in (badan(i / 60, 0) for i in range(61))], .045, pt)
    bola(.36, (L - .05, 0, -.72), m, (1.9, .8, .95)); [silinder(.09, .06, (-L - .02 + .1 * 0, y, -.55), hm, .01) for y in ()]; antara((-L + .35, 0, -.62), (-L - .22, 0, -.62), .07, _besi('#c9a24a', .3)); [bola(.26, (-L - .2, .2 * cos(a), -.62 + .2 * sin(a)), _besi('#d9ac45', .3), (.18, .75, .42), 16, (a, 0, 0)) for a in (.3, 1.87, 3.44, 5.0)]; kubus((.34, .08, .85), (-L - .42, 0, -.55), m, .03)
    # bangunan atas
    kubus((8.0, 2.35, 1.02), (-.95, 0, 1.68), pt, .1); kubus((7.0, 2.15, .92), (-1.2, 0, 2.68), pt, .1); kubus((8.3, 2.55, .09), (-.95, 0, 2.22), pt, .03); kubus((7.3, 2.45, .09), (-1.2, 0, 3.18), pt, .03); kubus((1.9, 2.0, .82), (1.35, 0, 3.6), pt, .12); kubus((1.55, 2.06, .36), (1.56, 0, 3.68), kc, .06); kubus((2.1, 2.2, .08), (1.33, 0, 4.04), bi, .03)
    [kubus((.46, .06, .36), (-4.3 + .72 * i, -1.175, 1.80), kc, .07) for i in range(10)]; [kubus((.40, .06, .34), (-4.1 + .64 * i, -1.075, 2.78), kc, .07) for i in range(10)]; kubus((8.02, 2.37, .1), (-.95, 0, 1.37), bi, .02); [silinder(.13, .05, (3.9 + .5 * i, -(w((3.9 + .5 * i) / L) + .02), .92), kc, .02, (pi / 2, 0, -.0), 24) for i in ()]
    for z, a, b, y in ((2.27, -4.95, 3.1, -1.22), (3.23, -4.7, .3, -1.17)): [antara((a + .42 * i, y, z), (a + .42 * i, y, z + .3), .014, pt) for i in range(int((b - a) / .42) + 1)]; [antara((a, y, z + h), (b, y, z + h), .016, pt) for h in (.15, .3)]
    for x in (-3.6, -2.1, -.6): kapsul((x - .36, -1.12, 3.56), (x + .36, -1.12, 3.56), .19, jg); kubus((.9, .3, .05), (x, -1.12, 3.58), pt, .02); [pipa([(x + s_ * .4, -.85, 3.2), (x + s_ * .4, -.9, 3.95), (x + s_ * .4, -1.12, 3.98), (x + s_ * .4, -1.12, 3.75)], .025, hm) for s_ in (-1, 1)]
    bubut([(0, 0), (.52, 0), (.46, 1.25), (.42, 1.3), (0, 1.3)], bi, (-3.1, .1, 3.2), seg=48).scale = (1.25, .8, 1); bubut([(.505, 0), (.515, .0), (.49, .3), (.47, .3)], pt, (-3.1, .1, 3.72), seg=48).scale = (1.27, .82, 1); antara((1.1, 0, 4.05), (1.1, 0, 5.05), .05, pt); kubus((.7, .08, .1), (1.1, 0, 4.7), pt, .02); antara((.8, 0, 4.5), (1.4, 0, 4.5), .03, pt); bola(.13, (1.45, .4, 4.2), pt)
    antara((4.9, 0, 1.6), (4.9, 0, 2.6), .04, pt); kubus((.55, .75, .2), (4.2, 0, 1.62), hm, .05)
def _ikan8(x, y, z, s, w, arah=1, belang=None):
    """Ikan kecil berbadan pipih."""
    m = mat('ikan' + w, w, .4, lapis=.4); b = mat('belang' + w, belang or campur(w, '#ffffff', .6), .4, lapis=.4)
    with Kumpul() as g:
        bola(.4, (0, 0, 0), m, (1.5, .38, .85), 32); lembar(lambda i, j: (-.52 - .5 * i, .02 * sin(j * 6), (j - .5) * (.18 + .75 * i) - 0.0), 6, 8, b, tebal=.03); lembar(lambda i, j: (.25 - .75 * i - .12 * j, 0, .30 + .22 * j * sin(pi * min(1, i + .1)) - .08 * i), 8, 4, b, tebal=.03); lembar(lambda i, j: (.1 - .45 * i - .1 * j, 0, -.30 - .18 * j * sin(pi * min(1, i + .1)) + .06 * i), 8, 4, b, tebal=.03)
        if belang: [bubut([(.345 * k, -.05), (.35 * k, 0), (.345 * k, .05)], b, (px, 0, 0), rot=(0, pi / 2, 0), seg=32).__setattr__('scale', (.87, .40, 1)) for px, k in ((.22, .93), (-.2, .96))]
        bola(.055, (.40, -.115, .09), mat('mata ikan', '#101318', .2), seg=12)
    return induk(g.isi, (x, y, z), (0, 0, 0 if arah > 0 else pi), s)
def _baut(L=1.75, r=.23, pt=.09):
    """Baut baja segi enam berulir, kepalanya di atas (z = L)."""
    b = _besi('#c4cbd6', .22); P = [(0, 0), (r * .66, 0), (r * .80, .07)]; n = int(L * .72 / pt)
    for i in range(n): z = .08 + i * pt; P += [(r * .80, z), (r * .80, z + pt * .12), (r, z + pt * .46), (r, z + pt * .6), (r * .80, z + pt * .94)]
    P += [(r * .95, .08 + n * pt + .05), (r * .97, L), (0, L)]
    with Kumpul() as g: bubut(P, b, seg=64, sudut=70); bubut([(0, L - .02), (r * 1.55, L - .02), (r * 1.95, L + .05), (r * 1.95, L + .34), (r * 1.6, L + .43), (0, L + .43)], b, seg=6, sudut=20); silinder(r * 1.75, .05, (0, 0, L - .06), b, .01)
    return g.isi
def p8s_pelabuhan():
    """Pelabuhan dilihat tepat di garis air. Di atas: feri putih-biru dan dermaga. Di bawah: badan kapal yang tercelup dan baut baja yang tenggelam dengan jejak gelembung. Bautnya dibesarkan."""
    # dasar laut dan air di belakang
    ds = lambda x, y: -4.45 + .22 * _nn(x * .35, y * .3, 4) + .06 * sin(x * 3.2 + 1.6 * _nn(x * .5, y * .7)) * (.6 + .4 * _nn(x, y, 8)) + .03 * y * .5; lembar(lambda i, j: ((x := (i - .5) * 40), (y := -.02 + 10 * j), ds(x, y)), 300, 80, _kabur_jauh(mat('pasir laut', '#efd8a2', .95, ragam=.35, gelap='#cdab70', frek=2, benjol=.4, jarak=.03), 1.5, 8.5, '#2387c4')); lembar(lambda i, j: ((x := (i - .5) * 40), -.03, -7 + (7 + ds(x, 0)) * j), 300, 2, mat('pasir potongan', '#c79d5f', .95, ragam=.5, gelap='#a57c45', frek=1.5))
    tanpa_bayang(kubus((90, .2, 8.4), (0, 9.6, -4.15), _gradasi('#1673b8', '#5fcdee', -3.6, -.1), 0), kubus((60, .01, 7), (0, .0, -3.52), _selaput('selaput air', '#2f9fdc', .07), 0)); [tanpa_bayang(kubus((60, .01, 6), (0, y, -3.03), _selaput('kabut air', '#2b97d6', a), 0)) for y, a in ((6.5, .20),)]
    om = lambda x, y: .05 * sin(x * 1.5 + 1.2 * sin(y * .8)) + .05 * _nn(x * .7, y * .9) + .02 * _nn(x * 2.6, y * 3, 2); tanpa_bayang(lembar(lambda i, j: ((x := (i - .5) * (40 + 460 * j ** 1.5)), (y := .0 + 240 * j ** 2.4), om(x, y) * (1 - .8 * j)), 320, 170, mat('muka laut', '#2f97cf', .10, lapis=.7, benjol=.35, frek=4, jarak=.04, ior=1.33))); tanpa_bayang(lembar(lambda i, j: ((x := (i - .5) * 40), -.03, om(x, 0) - .075 * (1 - j)), 320, 2, mat('garis air laut', '#e9fbff', .2, pijar=.45)))
    with Kumpul() as g: _feri()
    FX, FY = 1.75, 3.1; induk(g.isi, (FX, FY, 0))
    # dermaga: lantai beton, tiang pancang, ban penahan, tali tambat, mobil yang akan naik
    bt = mat('beton dermaga', '#cdc8bd', .9, benjol=.4, frek=7, jarak=.03, ragam=.45, gelap='#a9a397', frek2=1.2); tp = lapisan('tiang pancang', [(0, '#6d7f6a'), (.42, '#7c8b6d'), (.52, '#8a8a78'), (.6, '#bdb8ac'), (1, '#cbc6ba')], -4.6, 3, .2, 1.5, .9, .7); DX = -5.15; kubus((14, 9, .55), (DX - 7, 5.2, 1.12), bt, .06); kubus((14, .3, .3), (DX - 7, .62, 1.46), mat('tepi kuning', '#f3bd2c', .6), .04)
    [silinder(.34, 6.2, (x, y, -5.2), tp, .03) for x in (DX - .75, DX - 3.6, DX - 6.6) for y in (1.6, 5.2)]; bn = mat('ban penahan', '#24262d', .8); o = [bubut([(.24, -.15), (.36, -.19), (.50, -.15), (.54, 0), (.50, .15), (.36, .19), (.24, .15), (.24, -.15)], bn, (DX + .10, y, .92), rot=(0, pi / 2, 0), seg=48) for y in (1.6, 3.2)]
    silinder(.17, .42, (DX - .65, 1.5, 1.38), mat('tambatan', '#2f3542', .5, lapis=.3), .05); silinder(.27, .1, (DX - .65, 1.5, 1.78), mat('tambatan', '#2f3542', .5, lapis=.3), .04); pipa([(DX - .62, 1.45, 1.66), (DX + .2, 1.6, 1.28), (FX - 5.0, FY - 1.2, 1.35)], .035, mat('tali tambat', '#e6c88f', .9)); jala('pintu rampa', [(DX + .02, 2.2, 1.42), (DX + .02, 4.0, 1.42), (FX - 5.38, 4.0, 1.05), (FX - 5.38, 2.2, 1.05)], [(0, 1, 2, 3)], mat('rampa', '#8b93a2', .5, logam=.4), halus=False).modifiers.new('t', 'SOLIDIFY').thickness = .1
    for x, w in ((-2.0, '#e23b30'),):
        with Kumpul() as g: mobil(0, 0, w, .44)
        induk(g.isi, (DX + x, 3.1, 1.40))
    # baut dan gelembungnya
    P0 = V((-2.45, .95, -3.42)); induk(_baut(1.75, .30, .115), P0, (.10, rad(-42), .2)); r = _acak(5); gb = mat('gelembung', '#f2fdff', .05, lapis=1, alfa=.5, pijar=.3); Q = [(P0.x - 1.62 - .62 * q - .12 * sin(q * 9) + r.uniform(-.2, .2), .95 + r.uniform(-.2, .2), -1.82 + 1.68 * q, r.uniform(.028, .085) * (1.0 + .35 * q)) for q in [i / 25 for i in range(26)]]; [tanpa_bayang(bola(d, (x, y, z), gb, seg=16)) for x, y, z, d in Q]
    # batu, karang, rumput laut, ikan
    kr = [mat('karang%d' % i, w, .8, benjol=.7, frek=8, jarak=.04) for i, w in enumerate(('#f2785c', '#f7b04a', '#b86fd0'))]; bk = mat('batu laut', '#8f9a94', .9, benjol=.7, frek=4, ragam=.6, gelap='#5f6e6a'); [bola(e, (x, y, ds(x, y) + e * .3), bk, (1.3, 1, .75), 28, goyang=.3) for x, y, e in ((6.6, 1.6, .55), (7.6, 2.2, .8), (-7.9, 1.4, .6), (1.0, 3.5, .5), (3.4, 1.2, .28))]
    for x, y, i in ((5.6, 1.5, 0), (-7.0, 1.2, 1), (.4, 1.9, 2), (8.6, 1.4, 1)):
        for k in range(9): a = 2 * pi * k / 9 + x; h = r.uniform(.45, .85); z = ds(x, y); pipa([(x, y, z - .05), (x + .22 * cos(a), y + .15 * sin(a), z + h * .55), (x + .38 * cos(a), y + .25 * sin(a), z + h)], .06, kr[i], ujung=lambda q: 1.3 - .4 * q)
    rl = [mat('lamun%d' % i, w, .6, sss=.1) for i, w in enumerate(('#4fae5b', '#79c257'))]
    for i in range(130): x = r.choice((-6.0, 2.4, 4.4, 7.4, -1.2)) + r.gauss(0, .5); y = r.uniform(.3, 2.6); h = r.uniform(.4, 1.0); z = ds(x, y); b = r.uniform(-.25, .25); lembar(lambda u, v: (x + (u - .5) * .07 * (1 - v ** 3) + b * v * v + .05 * sin(v * 5 + x), y, z - .04 + h * v), 1, 8, rl[i % 2])
    [_ikan8(*a) for a in ((5.3, 1.6, -2.5, .62, '#ffb52e', -1, '#ffffff'), (6.4, 2.0, -2.95, .5, '#ffb52e', -1, '#ffffff'), (4.6, 2.2, -3.2, .46, '#ff7a3c', -1), (-.6, 2.0, -3.1, .5, '#3f7fe8', 1, '#ffe14a'), (.55, 2.4, -2.65, .42, '#3f7fe8', 1, '#ffe14a'), (8.2, 3, -2.0, .5, '#ff7a3c', -1))]
    # latar atas: bukit pulau, awan, camar
    for x, y, q, h, w in ((-34, 150, 34, 11, '#6fae93'), (30, 165, 42, 14, '#7fb8a6'), (4, 190, 36, 8, '#93c4b8')): lembar(lambda i, j: (x + q * (2 * i - 1), y, -.5 + h * cos(pi / 2 * (2 * i - 1)) ** 1.2 * (1 + .25 * _nn(i * 5, x)) * j), 60, 1, pijar('pulau jauh', w, .85))
    _awan(-26, 120, 19, 2.6, 3); _awan(22, 130, 25, 3.0, 6); _awan(1, 140, 34, 2.4, 9); cm = mat('camar', '#ffffff', .8, pijar=.2)
    for x, y, z, s in ((-3.6, 6, 4.9, .3), (-2.4, 8, 5.6, .26), (6.9, 7, 5.3, .3)): [lembar(lambda i, j, k=k: (x + s * (j - .5) * .5 * (1 - .7 * i), y + k * 0, z + s * (.55 * sin(pi * min(1, i * .9)) - .1 * i)) if False else (x + k * s * 1.5 * i, y + (j - .5) * s * .6 * (1 - .8 * i), z + s * (.62 * sin(pi * i * .8) )), 8, 3, cm, tebal=.02) for k in (-1, 1)]
    _siang8((.42, .68, -.68), 3.3, '#3a9fd0'); lampu((0, -9, -1.5), 520, 9, '#c9f0ff', (0, 1, -3)); kamera((.2, -17.2, .62), (.2, 0, .42), 36); return dict(terang=.14)

PET = [(0, .50), (.03, .62), (.10, .72), (.24, .78), (.5, .80), (3.05, .80), (3.35, .76), (3.65, .63), (3.88, .46), (4.02, .33), (4.10, .285), (4.42, .28)]   # z, r botol minum
def _jari_pet(z):
    for (z0, r0), (z1, r1) in zip(PET, PET[1:]):
        if z <= z1: q = (z - z0) / (z1 - z0); return r0 + (r1 - r0) * q
    return PET[-1][1]
def _botol_penyok(pos, rot=(0, 0, 0), s=1, A=.36, putar=.12, tutup=True, isi=None):
    """Botol minum plastik bertutup rapat yang mengerut dari segala arah: dindingnya masuk di empat sisi dan membentuk rusuk-rusuk tajam, dasar dan lehernya tetap bulat."""
    lk_ = lambda: min(1, A / .10)
    def jari(q, z):
        c = halus(.18, 1.15, z) * halus(3.85, 2.9, z); f = q - putar - .42 * sin(z * 1.25 + .4) - .14 * sin(z * 3.1); g = abs(cos(2 * f)) ** .8; k = _nn(cos(q) * 1.5, sin(q) * 1.5, z * 1.3); r = _jari_pet(z)
        lipat = max(0, 1 - abs(((z * 1.15 + .35 * sin(4 * f)) % 1) - .5) * 6) * .075 * g; rusuk = .012 * sin(z * 2 * pi / .24) * (1 if z < 1.15 or 2.95 < z < 3.3 else 0); return r * (1 - c * (A * g * (.92 + .6 * k) + lipat * lk_())) + rusuk * (1 - .5 * c)
    if isi is not None:                                                              # isi = volume yang tersisa (1 = utuh); besar kerutannya dicari dengan membagi dua
        def vol(a):
            nonlocal A; A = a; return sum(jari(2 * pi * i / 48, 4.0 * (j + .5) / 60) ** 2 for i in range(48) for j in range(60))
        u, lo, hi = vol(0), 0, .7
        for _ in range(22): t = (lo + hi) / 2; lo, hi = (t, hi) if vol(t) > isi * u else (lo, t)
        A = 0 if isi >= 1 else lo; lk = min(1, (1 - isi) / .12)
    else: lk = 1
    sumbu = lambda z: (lk * .10 * sin(z * .8) * halus(0, 1.5, z), .05 * lk * sin(z * 1.3 + 1) * halus(0, 1.5, z)); T = lambda r_, q, z: (sumbu(z)[0] + r_ * cos(q), sumbu(z)[1] + r_ * sin(q), z)
    pl = kaca('plastik botol', '#f1fbff', .015, 1.40); lb, gb = mat('label biru', '#1c74da', .35, lapis=.35), mat('label putih', '#fbfbf6', .4, lapis=.3)
    with Kumpul() as g:
        tanpa_bayang(_rapat(lembar(lambda i, j: T(jari(2 * pi * i, 4.42 * j), 2 * pi * i, 4.42 * j), 220, 240, pl, tebal=.028))); tanpa_bayang(bubut([(0, .10), (.2, .10), (.42, .02), (.5, .0)], pl, seg=64))
        L = _rapat(lembar(lambda i, j: T(jari(2 * pi * i, 1.32 + 1.42 * j) + .014, 2 * pi * i, 1.32 + 1.42 * j), 220, 90, lb)); L.data.materials.append(gb)
        for f in L.data.polygons: x, y, z = f.center; q = math.atan2(y - sumbu(z)[1], x - sumbu(z)[0]); h = (z - 1.32) / 1.42; f.material_index = 1 if h < .05 or h > .95 or .10 < h < .10 + .34 * max(0, 1 - abs(((q + 5.0) % 1.05) / .525 - 1) * 1.15) else 0
        tb = mat('tutup biru', '#1669d6', .35, lapis=.4); O = V((*sumbu(4.42), 0))
        if tutup: bubut([(0, 4.92), (.33, 4.92), (.37, 4.88), (.38, 4.80), (.38, 4.50), (.36, 4.48), (.30, 4.48)], tb, O); [kubus((.022, .035, .34), (O.x + .385 * cos(q), O.y + .385 * sin(q), 4.68), tb, .008, (0, 0, q), 1) for q in [2 * pi * i / 40 for i in range(40)]]
        else: bubut([(.255, 4.42), (.255, 4.90), (.27, 4.92), (.285, 4.90)] + [(.285 + .03 * (i % 2), 4.86 - .05 * i) for i in range(8)] + [(.28, 4.42), (.255, 4.42)], pl, O)
        bubut([(.30, 4.34), (.38, 4.34), (.39, 4.37), (.39, 4.42), (.38, 4.45), (.30, 4.45)], tb, O); bubut([(.28, 4.18), (.42, 4.18), (.43, 4.21), (.42, 4.24), (.28, 4.24)], pl, O)
    return induk(g.isi, pos, rot, s)
def _perahu_layar(x, y, s, w, l):
    """Perahu bercadik dengan dua layar; w = warna lambung, l = warna layar."""
    with Kumpul() as g:
        lembar(lambda i, j: ((2 * i - 1) * 3.0, (2 * j - 1) * .55 * (1 - abs(2 * i - 1) ** 2.4), .30 + .75 * abs(2 * i - 1) ** 2.6 - .62 * (1 - (2 * j - 1) ** 2) * (1 - abs(2 * i - 1) ** 3)), 40, 12, mat('perahu' + w, w, .4, lapis=.4), tebal=.08); antara((-.2, 0, 0), (-.2, 0, 4.6), .06, kayu('tiang layar', '#b98252', '#7c4f2c', 1, 'Z')); lembar(lambda i, j: (-.1 + 2.6 * i * (1 - j) + .1, -.35 * sin(pi * i) * (1 - j), .95 + 3.4 * j), 14, 14, mat('layar' + w, l, .8), tebal=.03); lembar(lambda i, j: (-.3 - 1.5 * i * (1 - j), -.25 * sin(pi * i) * (1 - j), .95 + 2.9 * j), 14, 14, mat('layar' + w, l, .8), tebal=.03)
        for q in (-1.3, 1.3): pipa([(q, 0, .35), (q, -1.1, .38), (q, -1.7, .05)], .05, kayu('cadik', '#d9b56a', '#a5823f', 1, 'X'))
        kapsul((-2.2, -1.7, .0), (2.2, -1.7, .0), .09, mat('cadik putih', '#fff7e6', .5))
    return induk(g.isi, (x, y, -.25), (0, 0, .12), s)
def p8s_botol_penyok():
    """Botol plastik kosong bertutup rapat yang penyok sendiri, berdiri di pasir pantai. Di belakangnya tas ransel, laut, perahu, dan gunung biru yang tinggi."""
    ps = lambda x, y: .10 * _nn(x * .35, y * .35) + .045 * _nn(x * 1.1, y * 1.3, 3) + .012 * _nn(x * 5, y * 5, 6) - .9 * halus(15, 23, y); pm = mat('pasir pantai', '#ffe4ab', .95, benjol=.45, frek=22, jarak=.03, ragam=.3, gelap='#ecc684', frek2=1.6)
    lembar(lambda i, j: ((x := (i - .5) * (22 + 50 * j)), (y := -7.5 + 34 * j ** 1.4), ps(x, y)), 420, 330, pm)
    # laut, buih, perahu, dan gunung
    lt = mat('laut pantai', '#0f93cf', .16, lapis=.7, benjol=.4, frek=3.2, jarak=.06, ior=1.33); lembar(lambda i, j: ((x := (i - .5) * (60 + 620 * j ** 1.4)), (y := 18.6 + 420 * j ** 2.2), -.34 + .07 * sin(y * 1.1 + .6 * sin(x * .3)) * (1 - j) + .06 * _nn(x * .4, y * .6)), 260, 180, lt)
    for y0, a in ((18.9, .75), (22.5, .5)): lembar(lambda i, j: ((x := (i - .5) * 70), (y := y0 + .8 * _nn(x * .25, y0) + .35 * _nn(x * 1.2, y0, 4) + (j - .5) * (a + .5 * _nn(x * .6, y0, 7))), max(ps(x, y), -.27) + .02 + .04 * sin(pi * j)), 300, 6, mat('buih', '#ffffff', .8, pijar=.15))
    G = lambda i: math.exp(-abs((i - .50) * 4.6) ** 1.55) + .30 * math.exp(-((i - .80) * 8.5) ** 2) + .24 * math.exp(-((i - .17) * 9.5) ** 2)
    def gunung(i, j): k = G(i); r = .5 + .5 * abs(sin(i * 34 + 2.4 * _nn(i * 5, 1))); return ((i - .5) * 330 + 34, 300 - 60 * j, -1 + 74 * k * (1 - j) ** 1.05 * (1 - .13 * r * sin(pi * min(1, j * 1.5 + .12))) + 1.5 * _nn(i * 40, j * 12))
    gm = lapisan('gunung biru', [(0, '#8fc4b4'), (.10, '#79b3b6'), (.34, '#5f9cc6'), (.7, '#4a82bd'), (1, '#416fae')], -2, 74, 5, .02, 1, 0); p = gm.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value = warna('#6fa9d8'); p.inputs['Emission Strength'].default_value = .30; lembar(gunung, 240, 50, gm); [_awan(x, 215, z, s, b) for x, z, s, b in ((8, 27, 4.2, 3), (62, 32, 4.8, 6))]; _awan(-49, 230, 50, 3.9, 8); _awan(107, 240, 53, 4.6, 11)
    _perahu_layar(1.0, 46, .95, '#e8452f', '#fff3d6'); _perahu_layar(33.5, 70, 1.05, '#2f9e6b', '#ffd34a')
    # ransel
    with Kumpul() as g: tas(0, 0, 1.18, '#ff7a24')
    induk(g.isi, (3.75, 4.3, ps(3.75, 4.3) - .16), (rad(-7), rad(2), -.30)); _botol_penyok((-1.55, -.35, ps(-1.55, -.35) - .10), (rad(-1), rad(2.5), .25), 1.02)
    # kerang, bintang laut, kelapa
    r = _acak(9); _kerang([(x, y, ps(x, y) + .05, e) for x, y, e in ((1.35, -1.9, .20), (.75, -2.5, .14), (-4.4, -1.2, .17))], mat('kerang pantai', '#fff0dc', .5, lapis=.3), mat('alur kerang', '#e0a28a', .7)); bl = mat('bintang laut', '#ff7d4a', .7, benjol=.6, frek=18, jarak=.03)
    lembar(lambda i, j: ((a := 2 * pi * i), (e := (.17 + .36 * (abs(cos(2.5 * a)) ** 2.2)) * j), (3.25 + e * cos(a), -2.05 + e * sin(a) * .95, ps(3.25, -2.05) + .02 + .12 * (1 - j ** 2)))[2], 100, 10, bl); _butiran([(x, y, ps(x, y) + .005, r.uniform(.012, .035)) for x, y in [(r.uniform(-8, 8), r.uniform(-6.5, 4)) for _ in range(500)]], mat('pecahan kerang', '#fff6e6', .8, ragam=.4), 'pecahan')
    random.seed(4); _kelapa(-9.6, 9.5, ps(-9.6, 9.5) - .1, 7.4, 1.9, 1.5)
    _siang8((.44, .70, -.60), 3.7, '#d9c9a4'); lampu((3, -9, 5), 260, 4, '#ffffff', (-1.5, 0, 2)); kamera((.1, -12.6, 2.75), (.25, 0, 2.55), 34); return dict(terang=.08)

def _paving(nama, a, b, nat, skala=1.0, l=.5, t=.25):
    """Lantai paving: petak bata dua warna dengan nat."""
    m = mat(nama, a, .9, benjol=.25, frek=16); n, k = m.node_tree.nodes, m.node_tree.links; c = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeTexBrick'); x.inputs['Scale'].default_value = skala; x.inputs['Brick Width'].default_value = l; x.inputs['Row Height'].default_value = t; x.inputs['Mortar Size'].default_value = .012; x.inputs['Mortar Smooth'].default_value = .3; x.inputs['Bias'].default_value = -.1
    for i, w in (('Color1', a), ('Color2', b), ('Mortar', nat)): x.inputs[i].default_value = warna(w)
    k.new(c.outputs['Object'], x.inputs['Vector']); k.new(x.outputs['Color'], n['Principled BSDF'].inputs['Base Color']); return m
def _sepeda_kota(x, y=0, w='#13a3a0', kempis=.09, rot=0):
    """Sepeda berkeranjang menghadap kanan; poros roda belakang di x. Ban belakangnya kempis. Panjang 3,7 satuan. Mengembalikan letak pentil ban belakang."""
    R, WB = .72, 2.28; f, kr, bn, kl, vl = mat('rangka sepeda', w, .28, lapis=.8), mat('krom sepeda', '#e3e7ee', .18, logam=1), mat('ban sepeda', '#25272d', .75), mat('sadel', '#7a4a2c', .55, lapis=.3), mat('velg sepeda', '#cfd5de', .25, logam=1); zr = R - kempis; P = lambda a, c, b=0: (a, b, c)
    with Kumpul() as g:
        for cx, cz, kp in ((0, zr, kempis), (WB, R, 0)):
            o = bubut([(R - .062 + .062 * cos(q), .058 * sin(q)) for q in [2 * pi * i / 16 for i in range(17)]], bn, seg=120, sudut=0)
            for v in o.data.vertices:
                h = -v.co.y
                if kp and h > 0: s = halus(R - kp * 3.2, R - kp * .6, h); v.co.y = -min(h, R - kp + .004); v.co.z *= 1 + 1.1 * s; v.co.x *= 1 + .06 * s
            o.location = (cx, 0, cz); o.rotation_euler = (pi / 2, 0, 0); o = bubut([(R - .125, -.03), (R - .10, -.035), (R - .10, .035), (R - .125, .03), (R - .125, -.03)], vl, (cx, 0, cz), rot=(pi / 2, 0, 0), seg=96); cakram(cx, -.07, cz, .05, .14, kr, .01)
            for i in range(22): q = 2 * pi * i / 22 + .1; e = q + (.5 if i % 2 else -.5); antara((cx + .045 * cos(e), (.05 if i % 4 < 2 else -.05), cz + .045 * sin(e)), (cx + (R - .12) * cos(q), 0, cz + (R - .12) * sin(q)), .0075, kr, seg=8, tumpul=0)
            sp = lembar(lambda i, j, cx=cx, cz=cz: (cx + (R + .075) * cos(rad(8) + i * rad(168)), (j - .5) * .17, cz + kp + (R + .075 - .03 * abs(2 * j - 1) ** 2) * sin(rad(8) + i * rad(168))), 48, 8, f, tebal=.015)
        A, B, S, H1, H0 = P(0, zr), P(.92, .62), P(.58, 1.66), P(1.86, 1.76), P(1.95, 1.42)
        antara(B, S, .055, f); antara(S, P(.53, 1.875), .034, kr); antara(H0, H1, .062, f); antara(B, P(1.93, 1.48), .055, f); pipa([P(.70, 1.30), P(1.1, 1.18), P(1.55, 1.40), P(1.89, 1.64)], .05, f)
        for s in (-1, 1):
            antara(P(.60, 1.58, s * .05), P(0, zr, s * .085), .026, f); antara(P(.92, .62, s * .06), P(0, zr, s * .085), .03, f); pipa([P(1.95, 1.44, s * .05), P(2.02, 1.22, s * .085), P(2.12, .98, s * .085), P(WB, R, s * .085)], .032, f); pipa([P(1.80, 2.0, 0), P(1.93, 2.08, s * .20), P(1.80, 2.13, s * .42), P(1.45, 2.08, s * .45)], .030, kr); antara(P(1.60, 2.10, s * .452), P(1.36, 2.065, s * .45), .048, kl)
        antara(H1, P(1.80, 2.02), .034, kr); lembar(lambda i, j: (.86 - .72 * i, (2 * j - 1) * (.045 + .155 * i ** 1.5), 1.90 - .05 * (2 * j - 1) ** 2 * i + .05 * i ** 3 - .02 * sin(pi * i)), 20, 10, kl, tebal=.07)
        # engkol, rantai, pedal, boncengan, standar, keranjang, lampu
        cakram(.92, -.12, .62, .19, .025, kr, .004); cakram(0, -.10, zr, .08, .03, kr, .004); [antara(P(.92, .62 + s * .19, -.12), P(0, zr + s * .08, -.10), .011, mat('rantai', '#5b616d', .4, logam=1), seg=8) for s in (-1, 1)]
        for s, q in ((-1, rad(-35)), (1, rad(145))): e = P(.92 + .30 * cos(q), .62 + .30 * sin(q), s * .16); antara(P(.92, .62, s * .14), e, .024, kr); kubus((.24, .16, .045), (e[0], s * .27, e[2]), mat('pedal', '#2b2e36', .7), .015)
        for s in (-1, 1): antara(P(.50, 1.60, s * .14), P(-.62, 1.56, s * .14), .018, kr); antara(P(-.45, 1.56, s * .14), P(0, zr, s * .10), .015, kr)
        [antara(P(.40 - .25 * i, 1.585, -.14), P(.40 - .25 * i, 1.585, .14), .014, kr) for i in range(5)]; antara(P(.62, .55, -.08), P(.48, .02, -.36), .025, kr); kubus((.1, .07, .16), (-.645, 0, 1.52), mat('lampu belakang sepeda', '#e23b30', .2, lapis=1, pijar=.4), .02); bola(.09, P(2.10, 1.62), kr, (1, 1, 1), 24); bola(.075, P(2.145, 1.62), mat('lampu sepeda', '#fff6d8', .1, pijar=.6), (.9, 1, 1), 20)
        an = mat('anyaman', '#e2b36a', .8, benjol=.3, frek=20); sud = [(-.24, -.26), (.24, -.26), (.24, .26), (-.24, .26)]
        for z, k_ in ((1.72, .80), (1.84, .86), (1.96, .92), (2.08, 1.0)): pipa([(2.26 + a * k_, b * k_, z) for a, b in sud] , .022, an, siklik=True, jenis='POLY')
        for a, b in [(sud[i][0] + (sud[(i + 1) % 4][0] - sud[i][0]) * j / 5, sud[i][1] + (sud[(i + 1) % 4][1] - sud[i][1]) * j / 5) for i in range(4) for j in range(5)]: antara((2.26 + a * .8, b * .8, 1.72), (2.26 + a, b, 2.08), .013, an, seg=8)
        kubus((.38, .42, .025), (2.26, 0, 1.715), an, .005); [pipa([P(1.90, 1.56, s * .05), P(2.02, 1.66, s * .10), P(2.36, 1.69, s * .12)], .018, kr) for s in (-1, 1)]; q = rad(214); pn = (0 + (R - .13) * cos(q), 0, zr + (R - .13) * sin(q)); pv = (0 + (R - .29) * cos(q), 0, zr + (R - .29) * sin(q)); antara(pn, pv, .018, kr)
    induk(g.isi, (x, y, 0), (0, 0, rot)); c, s = cos(rot), sin(rot); return V((x + pv[0] * c, y + pv[0] * s, pv[2]))
def p8s_pompa_ban():
    """Halaman rumah: anak menekan gagang pompa berdiri yang sudah turun setengah, badannya condong. Selang pompa tersambung ke pentil ban belakang sepeda yang kempis."""
    kubus((60, 12, .2), (0, -1.6, -.1), _paving('paving', '#e3d6bd', '#d2c1a2', '#a99a80', 1, .62, .31), 0); kubus((60, 2.6, .34), (0, 5.6, -.03), mat('teras rumah', '#c9603f', .5, lapis=.25, ragam=.3, gelap='#b05236', frek=2), .05)
    PX = -1.42; tr = _sepeda_kota(.42, .15)
    # pompa
    kn, ht, kr = mat('badan pompa', '#ffb81f', .3, lapis=.7), mat('hitam pompa', '#23262e', .6), _besi('#dfe4ec', .18); kubus((.98, .36, .07), (PX, 0, .035), ht, .03); [kubus((.24, .40, .03), (PX + s * .33, 0, .08), mat('injakan', '#4a4f5b', .8), .01) for s in (-1, 1)]; bubut([(0, .07), (.17, .07), (.17, .13), (.135, .18), (.135, 1.0), (.15, 1.0), (.15, 1.10), (.06, 1.13), (0, 1.13)], kn, (PX, 0, 0)); [bubut([(.136, z), (.139, z + .01), (.139, z + .05), (.136, z + .06)], mat('garis pompa', '#fff7e0', .4), (PX, 0, 0)) for z in (.40, .50)]
    ZG = 1.46; antara((PX, 0, 1.1), (PX, 0, ZG), .036, kr); bola(.075, (PX, 0, ZG), ht); antara((PX, -.56, ZG), (PX, .56, ZG), .045, ht); [antara((PX, s * .17, ZG), (PX, s * .58, ZG), .068, mat('pegangan', '#e23b30', .5, lapis=.3), tumpul=.03) for s in (-1, 1)]
    sl = mat('selang pompa', '#e23b30', .4, lapis=.5); d = V((cos(rad(214)), 0, sin(rad(214)))); pipa([(PX + .13, -.04, .13), (PX + .34, -.10, .12), (PX + .62, -.42, .055), (PX + .98, -.46, .055), (tr.x - .30, tr.y - .26, .10), (tr.x - .12, tr.y - .10, .25), tuple(tr + V((.04, -.02, .05)))], .045, sl); antara(tuple(tr + d * .06), tuple(tr - d * .15), .055, ht); antara(tuple(tr - d * .03), tuple(tr + V((.06, -.17, .10))), .025, kr)
    # anak yang memompa
    u = .5 * 1.25; X = PX - .92; _boneka((X - .08, 0, 1.46), (X + .58, 0, 2.36), [(PX, -.34, ZG + .03), (PX, .34, ZG + .03)], [(PX - .31, -.17, .09), (X - .66, .17, 0)], 0, toleh=-.16, tunduk=.30, s=1.25, baju='#7a4fd0', celana='#33415c', kulit='#b97d54', pendek=True, sepatu='#f4f1e8', siku=[V((-.2, -1, .1)), V((-.2, 1, .1))])
    # rumah: dinding, jendela berdaun, pintu, atap teras
    dn = mat('dinding rumah', '#ffdf9a', .9, benjol=.15, frek=14); kubus((40, .3, 9), (0, 7.0, 4.4), dn, 0); kubus((40, .36, .9), (0, 6.98, .5), mat('plint', '#d9824f', .85), .02); pu, kc, hj = mat('kusen putih', '#fffaf0', .6), mat('kaca jendela', '#7fc0e0', .08, lapis=.8), mat('daun jendela', '#1f8f86', .55, lapis=.2)
    for x in (-5.1, 1.35):
        kubus((2.5, .2, 2.2), (x, 6.82, 3.05), pu, .04); kubus((2.2, .1, 1.9), (x, 6.74, 3.05), kc, .02); kubus((.1, .14, 1.9), (x, 6.70, 3.05), pu, .01); kubus((2.2, .12, .1), (x, 6.70, 3.25), pu, .01); kubus((2.7, .36, .12), (x, 6.72, 1.92), pu, .03)
        for s in (-1, 1): kubus((1.05, .1, 2.1), (x + s * 1.82, 6.76, 3.05), hj, .03); [kubus((.86, .04, .07), (x + s * 1.82, 6.69, 2.25 + .2 * i), mat('bilah jendela', '#2fb0a5', .55), .01, (.5, 0, 0)) for i in range(9)]
    pk = kayu('pintu rumah', '#a8653a', '#6f3f22', .8, 'Z'); kubus((1.9, .2, 4.0), (5.6, 6.82, 2.1), pu, .04); kubus((1.6, .12, 3.7), (5.6, 6.74, 2.0), pk, .03); [kubus((.56, .05, 1.3), (5.6 + s * .38, 6.67, z), pk, .04) for s in (-1, 1) for z in (1.15, 2.95)]; bola(.08, (5.0, 6.6, 2.0), _besi('#e0b34a', .25)); gn = [mat('genteng%d' % i, w, .75, benjol=.2, ragam=.3) for i, w in enumerate(('#cf5f3c', '#c25534', '#da6c47'))]; kubus((40, .14, .34), (0, 4.75, 4.90), mat('lisplang', '#fff6e2', .6), .02); kubus((40, 2.6, .08), (0, 6.0, 5.22), mat('plafon', '#f0dfbe', .9), 0, (.18, 0, 0)); [antara((-12 + .42 * i, 4.45, 5.20), (-12 + .42 * i, 7.4, 5.92), .235, gn[i % 3], seg=24) for i in range(58)]
    for x, y, s, w, b in ((-6.75, 5.35, .80, '#2f77d0', 1), (7.05, 5.4, .72, '#2f77d0', 6)): _pot(x, y, .13, s, w, b)
    _siang8((.46, .74, -.62), 3.3, '#c9b79a'); lampu((-5, -9, 6), 300, 4, '#fff0d8', (0, 0, 1)); kamera((.05, -10.6, 2.15), (.05, 0, 1.62), 36); return dict(terang=.1)

def _kelapa_tinggi(B, K, lengkung=1.8, r=(.80, .44, .30), s=1, n=24, b=1, ruas=.46, buah=True, depan=True):
    """Pohon kelapa dewasa: batang beruas dari pangkal B ke pucuk K yang melengkung lalu tegak, pelepah menyirip, dan tandan buah hijau."""
    a = _acak(b); B, K = V(B), V(K); d = K - B; P = lambda q: V((B.x + d.x * (1 - (1 - q) ** lengkung), B.y + d.y * (1 - (1 - q) ** lengkung), B.z + d.z * q)); N = int(d.length / ruas); m = 7; T = N * m
    jr = lambda q: r[2] + (r[1] - r[2]) * (1 - q) ** 1.1 + (r[0] - r[1]) * max(0, 1 - q * d.length / (3.2 * r[0] / .8)) ** 2.4
    def f(i, j):
        t = P(j); g = (P(min(1, j + .004)) - P(max(0, j - .004))).normalized(); e = V((0, 1, 0)).cross(g).normalized(); h = g.cross(e); w = 2 * pi * i; x = (j * N) % 1; return tuple(t + (e * cos(w) + h * sin(w)) * jr(j) * (1 + .085 * x ** 3 - .05 * (x < .02) + .05 * _nn(cos(w) * 1.6, sin(w) * 1.6, j * N * .8)))
    o = lembar(f, 40, T, mat('batang kelapa%d' % b, '#b39a78', .9, benjol=.7, frek=9, jarak=.03, ragam=.55, gelap='#86704f', frek2=2.2)); o.data.materials.append(mat('ruas kelapa', '#6b5640', .95))
    for p in o.data.polygons: p.material_index = 1 if (p.index // 40) % m == m - 1 else 0
    # pelepah: yang muda tegak di tengah, yang tua terkulai
    v, F, tua = [], [], []; hj = mat('daun kelapa tinggi', '#4e9a34', .5, ragam=.6, gelap='#2f7424', frek2=.9, pijar=.10); tl = mat('tulang pelepah', '#a9b857', .6)
    for i in range(n):
        t = i / (n - 1); w = i * 2.39996 + a.uniform(-.15, .15); L = s * a.uniform(7.6, 8.8) * (.62 + .38 * min(1, t * 3.2)); e0 = 1.38 - 1.62 * t + a.uniform(-.08, .08); lk = 1.15 + .75 * t; h = V((cos(w), sin(w), 0)); k = V((-sin(w), cos(w), 0)); p = K + h * .12 * s; J = 44; Q = [p]
        if not depan and h.y < -.86 and t > .25: continue                                  # pelepah yang menghadap kamera hanya terlihat sebagai bidang datar
        for j in range(J): e = e0 - lk * ((j + .5) / J) ** 1.35; p = p + (h * cos(e) + V((0, 0, sin(e)))) * L / J; Q.append(p)
        pipa([Q[j] for j in range(0, J + 1, 4)], .10 * s, tl, sisi=3, ujung=lambda t: 1.15 - .95 * t)
        for j in range(5, J + 1):
            q = j / J; g = (Q[min(J, j + 1)] - Q[j - 1]).normalized(); u = g.cross(k) if g.cross(k).z > 0 else k.cross(g); l = 1.75 * s * sin(pi * (.10 + .82 * q)) ** .55 * a.uniform(.9, 1.08); lw = .085 * s
            for y in (-1, 1): c = (k * y * .86 + g * .5 + u * .16).normalized(); x = Q[j] + c * l * .55 - V((0, 0, .09 * l)); z = Q[j] + c * l * .96 - V((0, 0, (.34 + .22 * t) * l)); i0 = len(v); v += [Q[j] - g * lw * .55, Q[j] + g * lw * .55, x + g * lw, x - g * lw, z]; F += [(i0, i0 + 1, i0 + 2, i0 + 3), (i0 + 3, i0 + 2, i0 + 4)]
    jala('pelepah', v, F, hj, halus=False); bola(.46 * s, K - V((0, 0, .25 * s)), mat('sabut pucuk', '#9a7448', .95, benjol=1, frek=6, jarak=.08), (1, 1, 1.5), goyang=.1)
    if buah:
        bh = [mat('buah kelapa%d' % i, w, .38, lapis=.35, ragam=.25, gelap=campur(w, '#6d9a2a', .4), frek2=2, pijar=.12) for i, w in enumerate(('#bfe04a', '#a9d43f', '#d3e257'))]; tk = mat('tangkai buah', '#c0a050', .7)
        for i in range(6):
            w = i * 2 * pi / 6 + .35; h = V((cos(w), sin(w), 0)); k = V((-sin(w), cos(w), 0)); c = K + h * .95 * s - V((0, 0, 1.25 * s)); pipa([K - V((0, 0, .35 * s)), K + h * .75 * s - V((0, 0, .2 * s)), c + V((0, 0, .3 * s))], .07 * s, tk)
            for j, (x, y, z) in enumerate(((0, 0, 0), (.1, .62, .12), (.05, -.60, .10), (.45, .1, .32), (-.1, .28, -.62), (-.05, -.38, -.58))[:4 + i % 3]): bola(.53 * s, c + h * x * s * 1.1 + k * y * s * 1.1 + V((0, 0, z * s * 1.1)), bh[(i + j) % 3], (1, 1, 1.12), 28)
    return P
def _camar(x, y, z, s=1, arah=0, kepak=.5):
    """Burung camar terbang. arah: 0 = ke kanan."""
    p, h = mat('camar', '#ffffff', .7, pijar=.15), mat('ujung sayap camar', '#4a4f5c', .7)
    with Kumpul() as g:
        bola(.16, (0, 0, 0), p, (2.3, .8, .8), 20); bola(.12, (.36, 0, .05), p, seg=16); antara((.45, 0, .04), (.62, 0, .0), .035, mat('paruh camar', '#f0a02a', .5), .008)
        for t in (-1, 1): lembar(lambda i, j: (.16 - .34 * i * (1 - .75 * j) - .28 * j ** 2, t * (.08 + 1.25 * j), .06 + kepak * sin(1.9 * j) * (1 - .25 * j)), 6, 16, p, tebal=.03); lembar(lambda i, j: (.16 - .34 * i * (1 - .75 * (.8 + .2 * j)) - .28 * (.8 + .2 * j) ** 2, t * (.08 + 1.25 * (.8 + .2 * j)), .065 + kepak * sin(1.9 * (.8 + .2 * j)) * (1 - .25 * (.8 + .2 * j))), 4, 4, h, tebal=.04)
    return induk(g.isi, (x, y, z), (.12, -.08, arah), s)
def p8s_kelapa():
    """Pohon kelapa yang sangat tinggi dilihat dari dekat pangkalnya. Seorang anak di bawahnya mendongak dan menunjuk buah hijau di pucuk; di belakangnya pantai dan laut."""
    ps = lambda x, y: .12 * _nn(x * .3, y * .3) + .05 * _nn(x * 1.0, y * 1.2, 3) + .014 * _nn(x * 4.5, y * 4.5, 6) - 1.1 * halus(9, 17, y) + .30 * math.exp(-((x + 4.0) ** 2 + y * y) / 4)
    lembar(lambda i, j: ((x := (i - .5) * (30 + 60 * j)), (y := -11 + 32 * j ** 1.25), ps(x, y)), 420, 300, mat('pasir pantai', '#ffdf9e', .95, benjol=.45, frek=20, jarak=.03, ragam=.35, gelap='#e9bf78', frek2=1.6))
    lt = lapisan('laut terbuka', [(0, '#27c1c9'), (.5, '#27c1c9'), (1, '#27c1c9')], 0, 1, 0, 1, .55, .25); lembar(lambda i, j: ((x := (i - .5) * (90 + 900 * j ** 1.4)), (y := 14.2 + 520 * j ** 2.2), -.52 + .07 * sin(y * 1.1 + .6 * sin(x * .3)) * (1 - j) + .06 * _nn(x * .4, y * .6)), 260, 180, _kabur_jauh(lt, 19, 60, '#1c8fdc'))
    for y0, w in ((14.0, .8), (18.5, .55), (25, .6)): lembar(lambda i, j: ((x := (i - .5) * 110), (y := y0 + .9 * _nn(x * .2, y0) + .35 * _nn(x * 1.1, y0, 4) + (j - .5) * (w + .6 * _nn(x * .5, y0, 7))), max(ps(x, y), -.45) + .02 + .05 * sin(pi * j)), 380, 6, mat('buih', '#ffffff', .8, pijar=.25))
    B = V((-5.0, -.2, -1.0)); K = V((3.3, 7.0, 22.4)); _kelapa_tinggi(B, K, 1.75, (.66, .38, .27), .92)
    # anak yang mendongak dan menunjuk ke pucuk
    x, y = -1.05, -1.9; z = ps(x, y); _boneka((x, y, z + 1.30), (x - .08, y, z + 2.16), [(x + .63, y - .26, z + 2.93), (x + .02, y + .64, z + 1.33)], [(x + .12, y - .20, z), (x - .20, y + .19, z)], .15, tunduk=-.55, s=1.0, baju='#f04a2f', celana='#2c5cb8', kulit='#b97d54', sepatu='#ffd34a', pendek=True, toleh=-.10)
    # latar: kelapa lain yang jauh lebih pendek, semak, buah yang jatuh, burung camar, dan awan
    for i, (bx, by, kx, ky, kz, e) in enumerate(((-17.5, 10, -15.2, 11, 11.2, .74), (-23.5, 13, -25.5, 14, 9.4, .74), (18.5, 9, 16.6, 10, 8.6, .72), (24.5, 12, 26.5, 13, 11.4, .76))): _kelapa_tinggi((bx, by, ps(bx, by) - .4), (kx, ky, kz), 1.7, (.46, .30, .22), e, 20, i + 5, .5, False)
    a = _acak(5); sm = [mat('semak pantai%d' % i, w, .85, benjol=1, frek=7, jarak=.2, ragam=.7, gelap=campur(w, '#14401d', .5), frek2=2.6) for i, w in enumerate(('#5fae4a', '#79bf57', '#4a9a40'))]
    for bx, by, n in ((-17.5, 8.5, 26), (-25, 10, 18), (22.5, 8.5, 26)):
        for i in range(n): e = a.uniform(.35, .85); u, w = bx + a.gauss(0, 2.2), by + a.uniform(-1, 1.4); bola(e, (u, w, ps(u, w) + e * .45 + max(0, .55 - .12 * abs(u - bx))), sm[i % 3], (1.15, 1, .85), 24, goyang=.3, frek=3)
    bk = mat('kelapa jatuh', '#9a7a48', .7, benjol=.5, frek=9, ragam=.4, gelap='#6d5230'); [bola(.36, (u, w, ps(u, w) + .24), m, (1.15, 1, 1), 28, (0, .3, q)) for u, w, m, q in ((3.6, -3.4, bk, .4), (-6.2, -3.0, bk, 1.9), (4.4, -2.6, mat('kelapa jatuh hijau', '#a3bf3e', .45, lapis=.3), 1.2))]
    rumput(-13.5, -6.8, -4.6, 1.5, 420, mat('rumput pantai', '#8fbf4a', .7, ragam=.4, gelap='#5d9438'), (.3, .8), -.02, .05); rumput(7.0, 14.5, -4.6, 2.0, 460, mat('rumput pantai', '#8fbf4a', .7, ragam=.4, gelap='#5d9438'), (.3, .8), -.02, .05)
    _camar(-7.6, 6, 17.6, 1.3, -.4, .55); _camar(-11.2, 8, 20.0, 1.2, -.25, .35); _camar(12.2, 7, 17.5, 1.25, pi + .3, .5); _perahu_layar(20, 74, 1.5, '#e8452f', '#ffd34a')
    [_awan(x_, 95, z_, s_, b_, '#ffffff', .4) for x_, z_, s_, b_ in ((-33, 38, 7.6, 3), (60, 60, 7.4, 6), (-92, 74, 7.4, 8), (36, 22, 4.6, 11))]
    langit([(-1, '#d9c9a4'), (0, '#eef7ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .9, ([(-1, '#cfe8ff'), (0, '#dcf3ff'), (.06, '#a9defe'), (.2, '#5fb6fb'), (.5, '#2f92f0'), (1, '#1f78dc')], 1.3)); matahari((.40, .72, -.57), 3.8, '#ffe6bd', 1.5); lampu((4, -10, 3), 420, 5, '#fff4dc', (0, 0, 8)); kamera((.8, -15.4, 1.7), (.8, 0, 8.0), 14); return dict(terang=.12)

# ---------- cerita: Magdeburg, 1650-an ----------
def _topi_lebar(u, w='#26242c', pita='#a8322c', bulu=None):
    """Topi laken bertepi lebar, dipakai pria di abad ke-17."""
    m = mat('laken' + w, w, .85, benjol=.3, frek=14); lembar(lambda i, j: ((a := 2 * pi * i), (r := (.45 + .72 * j) * u), (-.10 * u + r * cos(a), r * sin(a), (.40 + .10 * j ** 2 * (1 + .8 * sin(a) ** 2)) * u))[2], 64, 10, m, tebal=.05 * u); bubut([(.60 * u, .36 * u), (.585 * u, .62 * u), (.53 * u, .98 * u), (.47 * u, 1.05 * u), (0, 1.06 * u)], m, (-.10 * u, 0, 0), sudut=0); bubut([(.60 * u, .42 * u), (.625 * u, .44 * u), (.612 * u, .60 * u), (.58 * u, .62 * u)], mat('pita' + pita, pita, .5), (-.10 * u, 0, 0), sudut=0)
    if bulu: pipa([(-.1 * u, -.60 * u, .55 * u), (-.4 * u, -.80 * u, .95 * u), (-.9 * u, -.70 * u, 1.0 * u), (-1.25 * u, -.55 * u, .70 * u)], .16 * u, mat('bulu' + bulu, bulu, .9, benjol=.6, frek=14), ujung=lambda t: .35 + 1.1 * sin(pi * min(1, .12 + .85 * t)) ** .8)
def _topi_kain(u, w='#b5402f'):
    m = mat('topi kain' + w, w, .9, benjol=.4, frek=14); bola(.66 * u, (-.10 * u, 0, .36 * u), m, (1.06, 1.06, .62), goyang=.10, frek=3); pipa([(-.09 * u + .635 * u * cos(a), .635 * u * sin(a), .24 * u + .10 * u * (cos(a) > 2)) for a in [2 * pi * i / 24 for i in range(24)]], .085 * u, m, siklik=True)
def _kuningan(w='#e0a63c', kasar=.2): return mat('kuningan' + w, w, kasar, logam=1, benjol=.06, frek=5)
def _tong(x, y, z, h=3.0, R=1.32, r=1.04, n=16, b=1, ter=True):
    """Tong kayu berdiri: papan melengkung, simpai besi, dan ter hitam di celah papannya. Mengembalikan fungsi jari-jari menurut ketinggian 0..h."""
    J = lambda t: r + (R - r) * sin(pi * min(1, max(0, t))) ** .85; K = [kayu('papan tong%d' % i, w, g, 1.3, 'Z', .5, .25) for i, (w, g) in enumerate((('#d9a25c', '#a06a35'), ('#cf9450', '#94602e'), ('#e0ad68', '#aa733c')))]; tr = mat('ter hitam', '#15100d', .22, lapis=.7, benjol=.5, frek=9, jarak=.02); S = 14; N = n * S; M = 90
    lebar = lambda k, t: .070 + .07 * max(0, _nn(k * 3.7 + b, t * 5.5)) + .24 * max(0, _nn(k * 9.1 + b, t * 2.6, 4) - .18)
    def f(i, j): k = i * n; e = abs(k - round(k)); w = lebar(round(k) % n, j); a = 2 * pi * i; q = J(j) + (.016 * (1 - (e / w) ** 2) if ter and e < w else -.03 * math.exp(-(e / .05) ** 2)); return q * cos(a), q * sin(a), h * j
    o = lembar(f, N, M, K[0], (x, y, z)); [o.data.materials.append(m) for m in (K[1], K[2], tr)]
    for p in o.data.polygons: c = p.index % N; t = (p.index // N + .5) / M; k = (c + .5) / S; e = abs(k - round(k)); p.material_index = 3 if ter and e < lebar(round(k) % n, t) else (int(k) * 7 + b) % 3
    bs = _besi('#59606c', .42)
    for t in (.05, .20, .36, .66, .82, .95): t0, t1 = t - .024, t + .024; bubut([(J(t0) + .0, h * t0), (J(t0) + .05, h * t0), (J(t1) + .05, h * t1), (J(t1) + .0, h * t1)], bs, (x, y, z), seg=96); [bola(.035, (x + (J(t) + .055) * cos(a), y + (J(t) + .055) * sin(a), z + h * t), bs, seg=10) for a in (-1.25, -1.05)]
    silinder(r - .03, .08, (x, y, z + h * .955), K[1], .01); return J
def _pompa(p, arah=0, L=1.9, r=.34, tarik=.8, s=1):
    """Pompa kuningan mendatar mulai dari mulutnya di p: keran, tabung bersimpai, batang pengisap, dan cincin gagang. Mengembalikan pusat cincinnya."""
    k, kt, bs = _kuningan(), _kuningan('#c98a2e', .3), _besi('#aeb6c2', .22); x1 = .62
    with Kumpul() as g:
        Z = lambda P, m, x=0: bubut(P, m, (x, 0, 0), rot=(0, pi / 2, 0), seg=72)
        Z([(0, -.25), (.13, -.25), (.13, 0), (.24, 0), (.27, .03), (.27, .09), (.24, .12), (.12, .12), (.12, x1)], k); silinder(.19, .46, (.36, 0, -.23), kt, .04); antara((.36, 0, .2), (.36, 0, .42), .05, kt); kapsul((.36, -.24, .45), (.36, .24, .45), .055, kt)
        Z([(0, x1 - .02), (.18, x1), (r * .92, x1 + .12), (r + .09, x1 + .13), (r + .11, x1 + .17), (r + .09, x1 + .24), (r, x1 + .25), (r, x1 + L * .47), (r + .05, x1 + L * .48), (r + .05, x1 + L * .53), (r, x1 + L * .54), (r, x1 + L - .12), (r + .09, x1 + L - .11), (r + .11, x1 + L - .06), (r + .09, x1 + L), (.13, x1 + L + .02), (.12, x1 + L + .12), (.08, x1 + L + .13), (0, x1 + L + .13)], k)
        e = x1 + L + tarik; antara((x1 + L, 0, 0), (e, 0, 0), .065, bs); pipa([(e + .26 + .26 * cos(a), 0, .26 * sin(a)) for a in [2 * pi * i / 20 for i in range(20)]], .07, bs, siklik=True)
    induk(g.isi, p, (0, 0, arah), s); return V(p) + V((cos(arah), sin(arah), 0)) * (e + .52) * s
def _jendela_tua(x, y, z, w, h, cahaya='#fff0c8', kuat=2.0):
    """Jendela kecil abad ke-17: kaca belah ketupat bertimah, kusen kayu, dan ambang batu."""
    kubus((w, .06, h), (x, y, z), _gradasi('#ffe9b8', '#bfe3ff', z - h / 2, z + h / 2) if cahaya is None else pijar('kaca jendela tua', cahaya, kuat), 0); t = mat('timah', '#4b4a50', .6); n = 4
    for s in (-1, 1):
        for i in range(-6, 7):
            # garis miring yang dipotong di tepi jendela
            c = i * w / n; P = []
            for q in (-h / 2, h / 2): P.append((c + s * q * (w / n) / (h / 6), q))
            (a, b_), (c_, d) = P; f = lambda u: (a + (c_ - a) * u, b_ + (d - b_) * u); U = [u / 60 for u in range(61) if abs(f(u / 60)[0]) <= w / 2]
            if len(U) > 1: (x0, z0), (x2, z2) = f(U[0]), f(U[-1]); antara((x + x0, y - .05, z + z0), (x + x2, y - .05, z + z2), .022, t, seg=8)
    k = kayu('kusen tua', '#7c5230', '#4f301a', 1, 'X', .55); [kubus((w + .42, .26, .2), (x, y - .06, z + q * (h / 2 + .08)), k, .03) for q in (-1, 1)]; [kubus((.2, .26, h + .1), (x + q * (w / 2 + .08), y - .06, z), k, .03) for q in (-1, 1)]; kubus((.12, .16, h), (x, y - .08, z), k, .02); kubus((w + .9, .62, .2), (x, y - .22, z - h / 2 - .28), mat('ambang batu', '#cfc5b2', .9, benjol=.5, frek=6), .04)
def p8s_cerita_tong():
    """Bengkel abad ke-17: tong kayu yang celahnya dilapisi ter, pompa kuningan di sisi bawahnya, dua pekerja menarik pengisapnya, dan sang wali kota mendengarkan bunyi udara yang menyusup masuk."""
    ty, tx, tz = .15, -2.0, 1.28; J = _tong(tx, ty, tz)
    # kaki tong
    k = kayu('balok kuda-kuda', '#9a6a3e', '#66421f', .8, 'X', .6); kv = kayu('kaki kuda-kuda', '#9a6a3e', '#66421f', .8, 'Z', .6)
    for q in (-.62, .62): kubus((3.0, .34, .32), (tx, ty + q, tz - .17), k, .04); [kubus((.30, .30, 1.12), (tx + e * 1.15, ty + q, .55), kv, .04, (0, e * .12, 0)) for e in (-1, 1)]
    kubus((.2, 1.5, .2), (tx - 1.18, ty, .45), kv, .03); kubus((.2, 1.5, .2), (tx + 1.18, ty, .45), kv, .03)
    # pompa, penyangganya, dan tali
    z = tz + .56; c = _pompa((tx + J(.56 / 3) - .02, ty, z), 0, 1.75, .35, .75); kubus((.34, .8, z - .42), (tx + 2.9, ty, (z - .42) / 2), kv, .04); kubus((1.0, 1.0, .16), (tx + 2.9, ty, .08), k, .04); kubus((.46, .86, .16), (tx + 2.9, ty, z - .42), k, .03)
    tl = mat('tali rami', '#d3b27a', .9, benjol=1, frek=26, jarak=.03, ragam=.3, gelap='#a98650', frek2=20); ujung = lambda x: V((x, ty - .02, c.z + (1.98 - c.z) * halus(c.x, c.x + 1.0, x)))
    gl = [(5.95 + (.62 - .11 * q / 3) * cos(-1.2 + q * .7), -.75 + (.42 - .075 * q / 3) * sin(-1.2 + q * .7), .07 + .012 * q) for q in range(22)]
    pipa([c + V((-.06, 0, 0)), *[ujung(x) for x in (c.x + .5, c.x + 1.0, 3.2, 3.8, 4.8, 5.3)], V((5.72, ty - .02, 1.84)), V((6.05, ty - .06, 1.0)), V((6.05, ty - .38, .16)), *gl], .075, tl); [pipa([(c.x - .02 + .16 * i, ty + .11 * cos(a), c.z + .11 * sin(a)) for a in [2 * pi * q / 12 for q in range(12)]], .045, tl, siklik=True) for i in (1, 2)]
    # dua pekerja menarik tali sambil condong ke belakang
    for x, bj, cl, tp, kl, ks in ((2.95, '#f1e4c6', '#7a4a2c', lambda u: _topi_kain(u, '#c2452f'), '#d79d73', '#e9e2cf'), (4.95, '#4f8f6a', '#4b3a2e', lambda u: _topi_kain(u, '#3f6d9c'), '#c98d62', '#d8c7a4')):
        g1, g2 = ujung(x), ujung(x + .42); _boneka((x + 1.10, ty + .42, 1.28), (x + 1.62, ty + .42, 2.14), [g2 + V((0, .02, 0)), g1 + V((0, .02, 0))], [(x + 1.30, ty + .80, 0), (x + .18, ty + .16, 0)], pi, tunduk=-.05, s=1.14, baju=bj, celana=cl, kulit=kl, sepatu='#4a3020', kaus=ks, pendek=True, toleh=pi + .30, topi=tp, siku=[(0, .4, -1), (0, -.5, -1)], lutut=[(-1, .2, .3), (-1, 0, 1)])
    # wali kota mendengarkan
    x = tx - 2.32; _boneka((x - .16, ty - .2, 1.50), (x + .14, ty - .2, 2.52), [(x + .06, ty - .60, 2.93), (x + 1.22, ty + .10, 2.52)], [(x + .02, ty - .42, 0), (x - .45, ty + .12, 0)], 0, tunduk=.16, s=1.16, baju='#2b3350', celana='#2b3350', kulit='#e0ab84', rambut='#8d8a86', sepatu='#241d1a', kaus='#efe9dc', pendek=True, panjang=True, toleh=-.42, kerah='#fbf8ee', topi=lambda u: _topi_lebar(u, '#23222a', '#b23a2e', '#f4efe2'), siku=[(-.6, -.7, -.7), None])
    # ember ter dengan kuas, palu kayu, dan sebuah tong kecil
    ub = kayu('ember kayu', '#a5733f', '#6e4722', 1, 'Z', .6); bubut([(0, 0), (.40, 0), (.50, .72), (.45, .72), (.37, .08), (0, .08)], ub, (-.55, -2.1, 0)); silinder(.455, .03, (-.55, -2.1, .56), mat('ter cair', '#120d0b', .06, lapis=1), .005); [bubut([(.41 + .1 * q, .72 * q - .04), (.445 + .1 * q, .72 * q - .04), (.45 + .1 * q, .72 * q + .05), (.41 + .1 * q, .72 * q + .05)], _besi('#59606c', .42), (-.55, -2.1, 0)) for q in (.2, .75)]; antara((-.62, -2.05, .42), (-.05, -2.25, 1.42), .045, ub); kapsul((-.62, -2.05, .42), (-.52, -2.09, .62), .10, mat('bulu kuas ter', '#120d0b', .4))
    lembar(lambda i, j: ((a := 2 * pi * i), (r := j * (.34 + .10 * _nn(cos(a), sin(a), 2))), (.35 + r * cos(a) * 1.5, -2.6 + r * sin(a), .012 + .02 * (1 - j ** 4)))[2], 40, 8, mat('ter tumpah', '#120d0b', .1, lapis=1))
    kp = kayu('palu kayu', '#c79055', '#8c5c2e', 1, 'X'); antara((2.2, -2.2, .16), (3.5, -2.5, .10), .055, kp); antara((2.1, -2.55, .24), (2.28, -1.85, .24), .22, kp); _tong(7.0, 2.7, 0, 1.75, .74, .60, 14, 3, False); _tong(-6.0, 2.6, 0, 1.5, .64, .52, 13, 5, False)
    # simpai dan perkakas di dinding, jendela, lentera, balok langit-langit
    H = _bata(('#a9705a', '#9a614c', '#b67f67')); _tembok(H, -10, 11, -.1, 36, y=4.1, b=4, siar='#c3b8a4'); bs = _besi('#59606c', .45); [pipa([(5.1 + d + R * cos(a), 3.80 - .05 * i, 5.0 - R + R * sin(a) + .12) for a in [2 * pi * q / 28 for q in range(28)]], .035, bs, siklik=True) for i, (d, R) in enumerate(((0, .72), (.06, .56), (-.05, .42)))]; antara((5.1, 4.0, 5.08), (5.1, 3.6, 5.12), .05, kv)
    kubus((3.1, .16, .22), (1.6, 3.86, 5.35), k, .03)
    for x_, L in ((.5, 1.15), (1.35, 1.5), (2.2, 1.0), (2.85, 1.3)): antara((x_, 3.72, 5.35), (x_, 3.72, 5.35 - L), .05, kp)
    kubus((.52, .2, .26), (.5, 3.72, 4.12), _besi('#7b8390', .35), .04); lembar(lambda i, j: (1.35 + (i - .5) * .34 * (1 - .55 * j), 3.72, 3.86 - .85 * j), 4, 8, _besi('#aeb6c2', .3), tebal=.03); kubus((.62, .22, .24), (2.2, 3.72, 4.28), kp, .05); pipa([(2.85, 3.72, 4.1), (3.0, 3.72, 3.85), (2.7, 3.72, 3.65), (2.95, 3.72, 3.45), (2.85, 3.72, 3.3)], .035, _besi('#aeb6c2', .3))
    _jendela_tua(-5.15, 3.9, 5.15, 1.7, 2.2, None); kubus((24, .7, .55), (0, 3.6, 7.45), kayu('balok langit-langit', '#6b4526', '#41280f', .7, 'X', .7), .06)
    kubus((40, 24, .2), (0, 2, -.1), _paving('lantai batu tua', '#a89c8a', '#8f8475', '#6a6055', .42, .62, .42), 0)
    langit([(-1, '#4a3a2c'), (0, '#c0a888'), (1, '#efe2cc')], .62); lampu((-6.5, -6.5, 9), 1500, 3, '#ffe0a8', (0, 0, 2)); lampu((8, -7, 6), 520, 4, '#ffd9b0', (2, 0, 2)); lampu((-5, 2.6, 5.6), 160, 1.2, '#fff0cc', (-2, 0, 2.5)); kamera((.62, -13.2, 3.5), (.72, 0, 2.66), 37); return dict(terang=.25)
def _belahan(pos, arah, R=1.3, katup=False, cincin_=True, tarik=False, w='#d4793f'):
    """Setengah bola tembaga berongga; bibirnya yang rata menghadap `arah`. tarik: cincin besinya lurus searah sumbu (sedang ditarik), bukan tergantung."""
    A = V(arah).normalized(); lr, dl, bb, bs = _besi(w, .27), mat('tembaga dalam', '#a5542c', .42, logam=1), _besi('#eaa06a', .2), _besi('#59606c', .4); lr.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = .3; t = .09; n = 28
    P = [(R * sin(a), -R * cos(a)) for a in [pi / 2 * i / n for i in range(n)]] + [(R + .02, -.17), (R + .22, -.15), (R + .235, -.13), (R + .235, -.015), (R + .22, 0), (R - t, 0)] + [((R - t) * cos(a), -(R - t) * sin(a)) for a in [pi / 2 * i / n for i in range(1, n + 1)]]; k = len(P) - 1
    with Kumpul() as g:
        o = bubut(P, lr, seg=96, sudut=35); [o.data.materials.append(m) for m in (bb, dl)]
        for p in o.data.polygons: j = p.index % k; p.material_index = 0 if j < n + 4 else 1 if j == n + 4 else 2
        silinder(.24, .06, (0, 0, -R - .035), lr, .02); antara((0, 0, -R + .02), (0, 0, -R - .16), .11, bs); pipa([(.13 * cos(a), 0, -R - .26 + .13 * sin(a)) for a in [2 * pi * i / 16 for i in range(16)]], .055, bs, siklik=True)
        for i in range(4): a = pi / 4 + i * pi / 2; e = V((cos(a) * sin(1.12), sin(a) * sin(1.12), -cos(1.12))); c = e * (R + .05); h = V((-sin(a), cos(a), 0)); pipa([c + h * .13 * cos(b) + e * .13 * sin(b) for b in [2 * pi * j / 14 for j in range(14)]], .035, bs, siklik=True)
    induk(g.isi, pos, A.to_track_quat('Z', 'Y').to_euler()); m = V(pos) - A * (R + .28); h = V((0, 0, 1)).cross(A).normalized()
    if cincin_: q = -A if tarik else V((0, 0, -1)); c = m + q * .30; pipa([c + h * .33 * cos(a) + q * .33 * sin(a) for a in [2 * pi * i / 24 for i in range(24)]], .06, bs, siklik=True); return c + q * .33
    return m
def _pelana(c, arah, z0, R, d, m, l=1.9, t=.34):
    """Papan penyangga bercoak bulat, tegak lurus sumbu `arah`, menopang bola berjari-jari R yang pusatnya di c; d = jaraknya dari pusat."""
    A = V(arah).normalized(); r = (R * R - d * d) ** .5; H = c[2] - z0; b = l / 2; a0 = math.asin(min(1, b * .80 / r)); P = [(-b, 0), (b, 0), (b, H - r * cos(a0)), (r * sin(a0), H - r * cos(a0))] + [(r * sin(a), H - r * cos(a)) for a in [a0 * (1 - 2 * i / 24) for i in range(1, 24)]] + [(-r * sin(a0), H - r * cos(a0)), (-b, H - r * cos(a0))]
    with Kumpul() as g: profil(P, t, m, 0, .03)
    return induk(g.isi, (c[0] + A.x * d, c[1] + A.y * d, z0), (0, 0, math.atan2(A.y, A.x) + pi / 2))
def _pompa_tegak(x, y, z=0, h=2.5, r=.46):
    """Pompa kuningan tegak di atas alas kayu. Mengembalikan letak lubang isapnya (di sebelah kiri bawah)."""
    k, kt, bs, ky = _kuningan(), _kuningan('#c98a2e', .3), _besi('#aeb6c2', .22), kayu('alas pompa', '#8a5a38', '#56361f', .9, 'X', .45, .3); kubus((1.9, 1.7, .22), (x, y, z + .11), ky, .05); kubus((1.55, 1.35, .14), (x, y, z + .29), ky, .04); z += .36
    bubut([(0, 0), (r + .24, 0), (r + .26, .05), (r + .22, .13), (r + .06, .2), (r, .28), (r, h * .46), (r + .06, h * .47), (r + .06, h * .53), (r, h * .54), (r, h - .22), (r + .10, h - .20), (r + .12, h - .14), (r + .09, h - .06), (.30, h), (.2, h + .10), (.17, h + .24), (.10, h + .25), (0, h + .25)], k, (x, y, z), seg=96, sudut=35); [bola(.05, (x + (r + .16) * cos(a), y + (r + .16) * sin(a), z + .12), kt, seg=12) for a in [2 * pi * i / 8 + .2 for i in range(8)]]
    antara((x, y, z + h), (x, y, z + h + 1.15), .07, bs); g = kayu('gagang pompa', '#a5703f', '#6b4222', 1, 'X', .4, .3); bubut([(0, -.95), (.10, -.93), (.14, -.8), (.11, -.5), (.13, -.16), (.15, 0), (.13, .16), (.11, .5), (.14, .8), (.10, .93), (0, .95)], g, (x, y, z + h + 1.15), rot=(0, pi / 2, .25)); bola(.17, (x, y, z + h + 1.15), k); p = V((x - r - .30, y, z + .52)); bubut([(0, 0), (.2, 0), (.2, .1), (.13, .12), (.13, .34), (0, .34)], kt, p, rot=(0, pi / 2, 0)); return p
def p8s_cerita_bola():
    """Meja kerja: sepasang belahan bola tembaga yang terbuka dengan cincin kulit di antaranya; di sebelahnya bola yang sudah tertutup, tersambung ke pompa kuningan."""
    R = 1.3; q = -.52; A = V((cos(q), sin(q), 0)); ky = kayu('dudukan bola', '#b07c48', '#75491f', .9, 'X', .5, .25)
    # belahan yang terbuka; semuanya duduk di atas satu papan
    C = V((-3.10, .1, 1.84)); a, b = C - A * 1.27, C + A * 1.27; _belahan(a, A, R); _belahan(b, -A, R); kl = mat('cincin kulit', '#e2b980', .7, benjol=.5, frek=20, jarak=.015, ragam=.35, gelap='#b98a52', frek2=6)
    bubut([(R - .10, -.055), (R + .22, -.055), (R + .24, 0), (R + .22, .055), (R - .10, .055), (R - .12, 0), (R - .10, -.055)], kl, C, rot=A.to_track_quat('Z', 'Y').to_euler(), sudut=30)
    for c, s in ((a, -1), (b, 1)): _pelana(c, A * s, .16, R + .012, .62, ky, 2.0, .3)
    with Kumpul() as g: kubus((5.5, 1.55, .16), (0, 0, .08), ky, .04); [kubus((.16, 1.1, .34), (e, 0, .32), ky, .03) for e in (-.16, .16)]
    induk(g.isi, (C.x, C.y, 0), (0, 0, q))
    # bola yang tertutup, katup, pipa, dan pompa
    D = V((2.55, .9, 1.84)); _belahan(D - A * .045, A, R); _belahan(D + A * .045, -A, R, cincin_=False); bubut([(R - .10, -.045), (R + .19, -.045), (R + .19, .045), (R - .10, .045), (R - .10, -.045)], kl, D, rot=A.to_track_quat('Z', 'Y').to_euler(), sudut=30); [_pelana(D, A * s, .16, R + .012, .66, ky, 2.0, .3) for s in (-1, 1)]
    with Kumpul() as g: kubus((2.7, 1.75, .16), (0, 0, .08), ky, .04)
    induk(g.isi, (D.x, D.y, 0), (0, 0, q)); L = _pompa_tegak(5.42, .55)
    kt, k = _kuningan('#c98a2e', .3), _kuningan(); e = (A * .62 + V((.35, -.55, .25))).normalized(); p0 = D + e * (R - .03); p1 = p0 + e * .62; antara(p0, p0 + e * .12, .24, kt); antara(p0, p1, .12, k); antara(p0 + e * .26 , p0 + e * .54, .2, kt); u = e.cross(V((0, 0, 1))).normalized(); w = u.cross(e); m = p0 + e * .4; antara(m, m + w * .42, .055, kt); kapsul(m + w * .44 - u * .26, m + w * .44 + u * .26, .06, kt)
    pipa([p1 - e * .05, p1 + e * .22, p1 + e * .42 + V((0, 0, -.25)), V((L.x - .55, L.y - .12, L.z + .35)), V((L.x - .35, L.y, L.z)), L + V((.1, 0, 0))], .10, _besi('#b9743f', .3))
    # lembar rancangan, pena bulu, tinta, jangka, lilin, dan buku
    kr = mat('kertas rancangan', '#f3e4bd', .92, benjol=.35, frek=16, ragam=.25, gelap='#dcc48f'); tn = mat('tinta', '#4a2f1d', .9)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * 3.3, (j - .5) * 2.15, .025 + .30 * (abs(i - .5) * 2) ** 12 * (i > .5) + .05 * (abs(j - .5) * 2) ** 8), 60, 20, kr)
        for t in (-1, 1): pipa([(.12 + t * (.16 + .62 * sin(pi * i / 16)), .62 * cos(pi * i / 16), .045) for i in range(17)], .02, tn); antara((.12 + t * .16, -.74, .045), (.12 + t * .16, .74, .045), .02, tn, seg=8); pipa([(.12 + t * (.16 + .62 + .13 + .12 * cos(i * pi / 8)), .12 * sin(i * pi / 8), .045) for i in range(16)], .014, tn, siklik=True)
        [antara((-1.48, y, .045), (-1.05 + .08 * sin(y * 40), y, .045), .012, tn, seg=6) for y in (.72, .58, .44, -.44, -.58, -.72)]
    induk(g.isi, (-.1, -2.75, .01), (0, 0, -.10)); pn = mat('bulu pena', '#fbf7ec', .9, benjol=.4, frek=20); t0, t1 = V((2.70, -2.58, .30)), V((3.38, -2.20, 1.95)); antara(t0, t1, .022, mat('tangkai pena', '#e9dcb8', .6), .02)
    lembar(lambda i, j: tuple(t0.lerp(t1, .34 + .72 * j) + V((.86, -.1, -.36)) * ((i - .5) * .42 * sin(pi * min(1, .10 + .88 * j)) ** .7) + V((0, -.06 * abs(i - .5), 0))), 8, 24, pn, tebal=.012)
    bubut([(0, 0), (.36, 0), (.40, .06), (.38, .42), (.20, .56), (.20, .66), (.25, .70), (.15, .70), (.14, .5), (0, .46)], mat('botol tinta', '#23486b', .2, lapis=.8), (2.75, -2.55, 0)); [antara((-3.35, -2.75, .06), (-4.45 + .05 * s, -2.55 + .42 * s, .05), .07, _kuningan(), .02) for s in (-1, 1)]; bola(.13, (-3.35, -2.75, .10), _kuningan())
    with Kumpul() as g: buku((0, 0, 0), (1.9, 1.35, .32), '#7b2f2b', .1); buku((.05, .05, .32), (1.7, 1.25, .26), '#2f5a52', -.15); buku((0, 0, .58), (1.45, 1.1, .22), '#b0803a', .2)
    induk(g.isi, (-.35, 3.5, 0), (0, 0, .15), 1.2)
    with Kumpul() as g: lilin((0, 0, 0), .16, 0)
    induk(g.isi, (.1, 3.3, .96), (0, 0, 0), 7)
    _meja_tua(); kubus((40, .3, 20), (0, 6.2, 8), mat('plester hijau tua', '#5d8a80', .95, benjol=.25, frek=3, jarak=.05, ragam=.3, gelap='#4c776d', frek2=.7), 0); _jendela_tua(-3.9, 5.95, 5.15, 2.3, 2.1, None)
    kubus((4.6, .9, .16), (3.4, 5.6, 5.0), ky, .04); [kubus((.16, .7, .5), (x, 5.7, 4.7), ky, .03) for x in (1.7, 5.1)]
    for x, h, w, tb in ((1.75, 1.15, '#4b8a6a', .4), (2.75, .85, '#c08a2e', .44), (3.75, 1.3, '#8a5c9a', .36)): tanpa_bayang(bubut([(0, 0), (tb, 0), (tb + .03, .06), (tb, h * .62), (tb * .4, h * .8), (tb * .4, h), (tb * .5, h + .02), (tb * .5, h + .08), (0, h + .08)], mat('botol rak' + w, w, .12, lapis=.9), (x, 5.55, 5.08)))
    [kubus((.24, .62, h), (4.45 + .27 * i, 5.55, 5.08 + h / 2), mat('punggung buku' + w, w, .6, lapis=.2), .03) for i, (h, w) in enumerate(((1.1, '#8a3b2f'), (1.25, '#2f5a78'), (1.0, '#b98a3a'), (1.18, '#47633f')))]
    langit([(-1, '#3a3228'), (0, '#a89880'), (1, '#efe2cc')], .6); lampu((-6, -6, 8.5), 1300, 3, '#ffe2ae', (0, 0, 1.5)); lampu((7, -7, 6), 460, 4, '#ffe0c0', (1, 0, 1.5)); lampu((-3.6, 4.6, 6.4), 260, 1.6, '#fff0cc', (0, 0, 1)); kamera((.15, -14.2, 5.3), (.25, 0, 2.15), 40); return dict(terang=.3)
def _ganda(daftar, pos=(0, 0, 0), rot=0, s=1, ganti=None, cermin=False):
    """Salinan ringan (jala bersama) dari benda-benda di `daftar` yang dibuat di sekitar titik nol. ganti: {bahan lama: bahan baru}."""
    e = bpy.data.objects.new('ganda', None); kol.objects.link(e); H = []
    for o in daftar:
        q = o.copy(); kol.objects.link(q); q.parent = e; H.append(q)
        for k in q.material_slots:
            if ganti and k.material in ganti: b = ganti[k.material]; k.link = 'OBJECT'; k.material = b
    e.location = pos; e.rotation_euler = (0, 0, rot); e.scale = (s, -s if cermin else s, s); return H
def _simpan(daftar):
    """Menyembunyikan benda cetakan, supaya hanya salinannya yang tampil."""
    for o in daftar: o.hide_render = True
def _kuda(kulit, surai, ujung_kaki, kerah, kulit_tali, pose=0):
    """Kuda penarik yang badannya condong ke depan, menghadap ke kanan. Telapaknya di z = 0, punuknya 1,6, dari moncong ke ekor 2,5. Mengembalikan daftar bendanya."""
    K = lambda a, b, r, r2=None: kapsul(a, b, r, kulit, r2); m_ = lambda x, y, z, r, s=(1, 1, 1): bola(r, (x, y, z), kulit, s, 28)
    # (bahu/pinggul, siku/lutut belakang, lutut/tumit, mata kaki, ujung kuku) dalam (x, z)
    DP = [(.40, 1.02), (.62, .80), (.74, .66), (.55, .37), (.63, .27)], [(.36, 1.0), (.29, .76), (.19, .55), (-.01, .17), (.03, .05)]
    BL = [(-.44, 1.14), (-.30, .88), (-.60, .56), (-.52, .17), (-.47, .05)], [(-.46, 1.12), (-.56, .84), (-.93, .55), (-1.14, .17), (-1.10, .05)]
    if pose: DP = DP[::-1]; BL = BL[::-1]
    with Kumpul() as g:
        with Kumpul() as t:
            m_(0, 0, 1.20, 1, (.60, .31, .33)); m_(.36, 0, 1.17, 1, (.33, .28, .38)); m_(-.44, 0, 1.26, 1, (.36, .31, .35)); m_(.24, 0, 1.46, .15, (1.7, .7, .75)); pipa([(.36, 0, 1.18), (.62, 0, 1.40), (.84, 0, 1.63), (1.02, 0, 1.77)], .25, kulit, ujung=lambda t: 1.12 - .54 * t); K((1.0, 0, 1.72), (1.31, 0, 1.40), .14, .088); m_(1.06, 0, 1.60, .135, (1, .82, 1)); m_(1.335, 0, 1.375, .095, (1.05, 1.0, .95))
            for i, y in enumerate((-.17, .17)):
                a, b, c, d, e = [(x, y * (1 if j else .8), z) for j, (x, z) in enumerate(DP[i])]; K(a, b, .17, .115); K(b, c, .11, .078); m_(*c, .078); K(c, d, .066, .058); m_(*d, .068); K(d, e, .056, .062)
                a, b, c, d, e = [(x, y * (1 if j else .9), z) for j, (x, z) in enumerate(BL[i])]; K(a, b, .24, .16); K(b, c, .145, .075); m_(*c, .080); K(c, d, .070, .060); m_(*d, .070); K(d, e, .058, .064)
        lebur(t.isi, kulit, .024, 5, 'badan kuda')
        for y in (-1, 1): antara((.99, y * .075, 1.84), (.985, y * .105, 2.02), .045, kulit, .006); bola(.030, (1.125, y * .115, 1.685), mat('mata kuda', '#120d0a', .1, lapis=1), seg=14); bola(.018, (1.395, y * .062, 1.415), surai, seg=10)
        kuku = mat('kuku kuda', '#2b2420', .5)
        for L in (*DP, *BL): i = 0 if L in (DP[0], BL[0]) else 1; y = (-.17, .17)[i]; (x0, z0), (x1, z1) = L[3], L[4]; d = V((x1 - x0, 0, z1 - z0)).normalized() if z1 > .1 else V((0, 0, -1)); p = V((x1, y, z1)); antara(p - d * .03, p + d * .05, .068, kuku, .090)
        # warna gelap di kaki bagian bawah
        for L in (*DP, *BL):
            if ujung_kaki is None: break
            i = 0 if L in (DP[0], BL[0]) else 1; y = (-.17, .17)[i]; c, d, e = [V((x, y, z)) for x, z in L[2:]]; f = c.lerp(d, .35); kapsul(f, d, .071, ujung_kaki, .068); bola(.079, d, ujung_kaki, seg=18); kapsul(d, e, .068, ujung_kaki, .072)
        # surai, jambul, dan ekor
        S = [(1.03, 0, 1.90), (.92, -.03, 1.86), (.80, -.05, 1.76), (.69, -.07, 1.65), (.58, -.08, 1.56), (.47, -.07, 1.50), (.36, -.03, 1.50)]
        with Kumpul() as t: [bola(.10 - .004 * i, p, surai, (1.0, .75, 1.15), 20, goyang=.2, frek=3) for i, p in enumerate(S)]; [bola(.085, (p[0] - .02, p[1] - .10, p[2] - .10), surai, (.9, .55, 1.4), 20, goyang=.25, frek=3) for p in S[1:6]]; kapsul((1.06, 0, 1.90), (1.19, 0, 1.72), .055, surai, .03)
        lebur(t.isi, surai, .020, 3, 'surai')
        pipa([(-.76, 0, 1.38), (-.90, 0, 1.36), (-1.02, 0, 1.14), (-1.04, 0, .84), (-1.12, 0, .60), (-1.10, 0, .48)], .10, surai, ujung=lambda t: .55 + .85 * sin(pi * min(1, t * .95)) ** .8 - .3 * t)
        # abah-abah: kalung leher, tali perut, tali kekang, dan dua tali tarik ke belakang
        pipa([(.545 + .17 * sin(a) * .9, .265 * cos(a), 1.30 + .37 * sin(a) - .09 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]], .062, kerah, siklik=True)
        pipa([(.02, .325 * cos(a), 1.20 + .345 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]], .026, kulit_tali, siklik=True); pipa([(1.215 + .045 * sin(a), .118 * cos(a), 1.50 + .125 * sin(a) + 0) for a in [2 * pi * i / 18 for i in range(18)]], .016, kulit_tali, siklik=True); pipa([(1.02 - .01 * sin(a), .142 * cos(a), 1.70 + .17 * sin(a)) for a in [2 * pi * i / 18 for i in range(18)]], .016, kulit_tali, siklik=True)
        for y in (-1, 1): antara((1.20, y * .120, 1.50), (1.02, y * .140, 1.72), .014, kulit_tali, seg=8); pipa([(.60, y * .28, 1.17), (.30, y * .335, 1.12), (-.35, y * .35, 1.02), (-1.16, y * .33, .82)], .024, kulit_tali); pipa([(1.22, y * .118, 1.42), (.95, y * .25, 1.42), (.62, y * .24, 1.56), (.42, y * .08, 1.60)], .012, kulit_tali)
    return g.isi
def _tegak(x, y, hadap=0, s=.62, tangan=((.12, -.62, -.2), (.12, .62, -.2)), kaki=((.10, -.27), (-.08, .27)), gaun=None, celemek=None, **w):
    """Orang berdiri menghadap `hadap`. tangan: (maju, ke kiri, ke atas) dari pinggul dan kaki: (maju, ke kiri), dalam satuan u = .5 s; kanan dulu, lalu kiri."""
    u = .5 * s; F, L = V((cos(hadap), sin(hadap), 0)), V((-sin(hadap), cos(hadap), 0)); O = V((x, y, 2.52 * u)); T = lambda a, b, c: O + F * a * u + L * b * u + V((0, 0, c * u)); K = _boneka(O, T(.05, 0, 1.75), [T(*q) for q in tangan], [T(a, b, -2.52) for a, b in kaki], hadap, s=s, **w)
    if gaun: bubut([(.36 * u, 2.95 * u), (.50 * u, 2.5 * u), (.78 * u, 1.3 * u), (1.02 * u, .12 * u), (.98 * u, .06 * u), (.3 * u, .1 * u)], mat('gaun' + gaun, gaun, .85, benjol=.2, frek=14), (x, y, 0), seg=40)
    if gaun and celemek: bubut([(.40 * u, 2.93 * u), (.53 * u, 2.5 * u), (.81 * u, 1.3 * u), (.98 * u, .5 * u)], mat('celemek' + celemek, celemek, .85), (x, y, 0), hadap - .8, hadap + .8, 16, tutup=False)
    return K
def _rantai(p, q, l=.17, r=.022, m=None):
    """Rantai lurus dari p ke q; mata rantainya bergantian tegak dan rebah."""
    p, q = V(p), V(q); d = q - p; n = max(1, round(d.length / (l * .74))); t = d.normalized(); a = t.cross(V((0, 0, 1))).normalized(); b = a.cross(t); H = []
    for i in range(n): c = p + d * (i + .5) / n; e = a if i % 2 else b; H.append(pipa([c + t * l * .5 * cos(k) + e * l * .30 * sin(k) for k in [2 * pi * j / 12 for j in range(12)]], r, m, siklik=True, sisi=3))
    return H
def _rumah_tua(x, y, l, d, t, g, dinding, atap, muka=True, b=0):
    """Rumah kota abad ke-17 untuk latar jauh: atap curam; muka = segitiga atapnya menghadap kamera."""
    m, a, j = mat('dinding' + dinding, dinding, .95), mat('atap' + atap, atap, .9, ragam=.3, frek2=1.2), mat('jendela jauh', '#6f8ba6', .6)
    if muka: profil([(x - l / 2, 0), (x + l / 2, 0), (x + l / 2, t), (x, t + g), (x - l / 2, t)], d, m, y, 0); [jala('atap', [(x, y - d / 2 - .15, t + g + .12), (x, y + d / 2, t + g + .12), (x + s * (l / 2 + .25), y + d / 2, t - .22), (x + s * (l / 2 + .25), y - d / 2 - .15, t - .22)], [(0, 1, 2, 3)], a, halus=False) for s in (-1, 1)]
    else: kubus((l, d, t), (x, y, t / 2), m, 0); jala('atap', [(x - l / 2 - .2, y - d / 2 - .25, t - .15), (x + l / 2 + .2, y - d / 2 - .25, t - .15), (x + l / 2 - .3, y, t + g), (x - l / 2 + .3, y, t + g)], [(0, 1, 2, 3)], a, halus=False)
    n = max(2, int(l / 1.15)); [kubus((.42, .1, .62), (x - l / 2 + l * (i + .5) / n, y - d / 2 - .03, z), j, 0) for i in range(n) for z in [1.1 + 1.5 * k for k in range(int((t - .5) / 1.5))]]
def _kota_magdeburg(y=100, haze=.20):
    """Kota tua di kejauhan: tembok kota, rumah beratap merah, dan katedral bermenara kembar."""
    h = lambda w, t=haze: campur(w, '#b7d5f0', t); a = _acak(5); X = -62
    while X < 64:
        l = a.uniform(3.4, 5.4)
        if abs(X + l / 2 - 21) > 7.5: _rumah_tua(X + l / 2, y + a.uniform(-1, 1), l, 5, a.uniform(3.8, 6.0), a.uniform(2.4, 3.6), h(a.choice(('#f2dfb8', '#e9cda0', '#f0e6d4', '#dfb58e', '#e8d8c4'))), h(a.choice(('#c4573a', '#b5482f', '#d06a45', '#a9503c')), haze * .7), a.random() < .6)
        X += l * .93
    X = -60
    while X < 62: l = a.uniform(4, 6); _rumah_tua(X, y + 9, l, 5, a.uniform(6.2, 8.0), a.uniform(2.6, 3.8), h('#e6d3b4', haze + .1), h(a.choice(('#c4573a', '#b5482f')), haze), a.random() < .5); X += l * 1.25
    bt, tb = mat('batu katedral', h('#c9b490'), .95), mat('tembaga hijau', h('#5f9a86'), .8); gl = mat('lubang menara', h('#5a6478'), .9); x = 21
    kubus((9.5, 16, 8), (x, y + 8, 4), bt, 0); jala('atap nave', [(x - 5, y - .2, 7.8), (x + 5, y - .2, 7.8), (x, y - .2, 14), (x - 5, y + 16, 7.8), (x + 5, y + 16, 7.8), (x, y + 16, 14)], [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2)], mat('atap katedral', h('#5d7389'), .9), halus=False)
    for s in (-1, 1):
        kubus((4.0, 4.0, 13), (x + s * 3.3, y - 1.5, 6.5), bt, 0); bubut([(2.0, 13), (2.0, 14.4), (1.75, 14.5), (.05, 21.5), (0, 21.6)], tb, (x + s * 3.3, y - 1.5, 0), seg=8, sudut=20, rot=(0, 0, pi / 8)); [kubus((.8, .2, 2.0), (x + s * 3.3 + q, y - 3.55, 10.8), gl, 0) for q in (-.8, .8)]; [kubus((.7, .2, 1.6), (x + s * 3.3 + q, y - 3.55, 6.9), gl, 0) for q in (-.8, .8)]
    kubus((2.4, .3, 3.4), (x, y - .4, 1.7), gl, 0); silinder(1.3, .3, (x, y - .3, 9.6), gl, 0, (pi / 2, 0, 0), 24)
    for s in (-1, 1): kubus((2.6, 2.6, 10), (-22 + s * 2.0, y - 1.5, 5), bt, 0); bubut([(1.9, 10), (.05, 17), (0, 17)], tb, (-22 + s * 2.0, y - 1.5, 0), seg=4, sudut=20, rot=(0, 0, pi / 4)); kubus((.7, .2, 1.5), (-22 + s * 2.0, y - 2.85, 8.2), gl, 0)
    kubus((7, 8, 7), (-22, y + 3, 3.5), bt, 0); tk = mat('tembok kota', h('#b9a88c'), .95, benjol=.4, frek=3); kubus((140, 1.2, 2.7), (0, y - 6, 1.35), tk, 0); [kubus((.9, 1.2, .7), (-69 + 1.9 * i, y - 6, 2.95), tk, 0) for i in range(74)]
    for q in (-46, -31, -7, 7, 38, 54): silinder(1.9, 4.6, (q, y - 6.4, 0), tk, 0, seg=24); bubut([(2.2, 4.6), (0, 7.2)], mat('atap menara', h('#c4573a', haze * .7), .9), (q, y - 6.4, 0), seg=24)
def _warga(i):
    """Satu cetakan penonton abad ke-17 yang berdiri di titik nol menghadap kamera; tingginya sekitar 1,7."""
    H = -pi / 2; tr = ((.12, -.62, -.2), (.12, .62, -.2)); sr = ((.35, -.80, 3.0), (.12, .62, -.2)); tj = ((1.45, -.35, 1.9), (.12, .62, -.2)); kg = ((.62, -.10, .75), (.62, .10, .75)); d2 = ((.35, -.80, 3.0), (.35, .80, 3.0))
    D = [dict(baju='#2f3f66', celana='#2f3f66', kerah='#f7f3e8', topi=lambda u: _topi_lebar(u, '#26242c', '#b23a2e'), tangan=tr), dict(baju='#c8553d', gaun='#c8553d', celemek='#f3ecdc', topi=lambda u: _topi_kain(u, '#f7f3ea'), tangan=kg), dict(baju='#6b8f4e', celana='#6b4a30', topi=lambda u: _topi_kain(u, '#8a4a2c'), tangan=sr),
         dict(baju='#3f7fae', gaun='#35618a', celemek='#f3ecdc', kerah='#f7f3e8', topi=lambda u: _topi_kain(u, '#fbf8ef'), tangan=tj), dict(baju='#d9a441', celana='#5a4632', topi=lambda u: _topi_lebar(u, '#7a5230', '#3b2a1c'), tangan=d2), dict(baju='#7a4a86', gaun='#7a4a86', kerah='#f7f3e8', rambut='#7d4a26', tangan=kg), dict(baju='#efe6d0', celana='#8a5a3a', topi=lambda u: _topi_kain(u, '#3f6d9c'), tangan=tr), dict(baju='#3b3a44', celana='#3b3a44', kerah='#f7f3e8', topi=lambda u: _topi_lebar(u, '#1f1e25', '#d7c08a'), tangan=tj)]
    with Kumpul() as g: _tegak(0, 0, H, .62, kulit=('#e0ab84', '#e8b891', '#d79d73')[i % 3], sepatu='#3a2a20', kaus='#efe9dc', pendek=True, panjang=True, **D[i])
    return g.isi
def p8s_cerita_kuda():
    """Magdeburg, 1657: delapan kuda menarik rantai ke kiri dan delapan ke kanan, di tengahnya belahan bola tembaga yang tidak mau lepas. Penonton berderet di belakang, kota tua di kejauhan. Garis tengah bolanya 1,4 m (dibesarkan; aslinya sekitar 0,5 m)."""
    a = _acak(8); X0, P, ZB = 3.15, 2.50, .88; bs, ky, tl = _besi('#59606c', .4), kayu('palang tarik', '#a5703f', '#6b4222', 1.2, 'Y'), mat('tali kulit', '#3b2417', .6)
    # kuda: dua cetakan sikap, lima warna bulu
    kl, sr, uk, kr = mat('kulit kuda', '#9a5b34', .6, lapis=.15), mat('surai', '#2a1c16', .85), mat('ujung kaki', '#2a1c16', .7), mat('kalung', '#c2342c', .5, lapis=.3); C = [_kuda(kl, sr, uk, kr, tl, i) for i in (0, 1)]
    W = [[mat('bulu%d%d' % (i, j), w, .62, lapis=.12, benjol=.05) for j, w in enumerate(q)] for i, q in enumerate((('#9a5b34', '#2a1c16', '#2a1c16'), ('#e6e2da', '#a9a7a6', '#b9b6b1'), ('#b8622f', '#d9a25c', '#e9dcc6'), ('#4a3a36', '#1d1716', '#1d1716'), ('#d3a566', '#f0e3c4', '#efe4cf')))]; KR = [mat('kalung%d' % i, w, .5, lapis=.3) for i, w in enumerate(('#c93a2e', '#2f62b8'))]
    U = ([0, 1, 2, 3, 4, 0, 1, 2], [2, 4, 0, 1, 3, 2, 4, 0]); T = [_warga(i) for i in range(8)]
    with Kumpul() as baris:
        for r, s in enumerate((-1, 1)):
            for k in range(4):
                for j, y in enumerate((-.56, .56)): q = W[U[r][2 * k + j]]; _ganda(C[(k + j) % 2], (s * (X0 + P * k + (.10 if j == 0 else -.24)), y, 0), 0 if s > 0 else pi, 1, {kl: q[0], sr: q[1], uk: q[2], kr: KR[r]}, s < 0)
                x = s * (X0 + P * k - 1.26); antara((x, -1.05, .82), (x, 1.05, .82), .055, ky); [bola(.075, (x, y, .82), bs, seg=14) for y in (-1.05, 1.05, 0)]
            _rantai((s * 1.24, 0, ZB), (s * (X0 - 1.30), 0, .82), .20, .028, bs); _rantai((s * (X0 - 1.22), 0, .82), (s * (X0 + P * 3 - 1.30), 0, .82), .20, .028, bs)
        # bola tembaga di atas dudukan kayu
        with Kumpul() as g: [_belahan((s * .05, 0, 0), (-s, 0, 0), 1.3, tarik=True) for s in (-1, 1)]; bubut([(1.2, -.05), (1.49, -.05), (1.49, .05), (1.2, .05), (1.2, -.05)], mat('cincin kulit', '#e2b980', .7), rot=(0, pi / 2, 0), sudut=30)
        induk(g.isi, (0, 0, ZB), (0, 0, 0), .53); kd = kayu('dudukan', '#b07c48', '#75491f', .9, 'X', .55); [_pelana((0, 0, ZB), (s, 0, 0), 0, .70, .34, kd, 1.05, .15) for s in (-1, 1)]
        # Guericke menunjuk bolanya; dua kusir menyemangati kudanya dari sisi jauh
        _tegak(-1.35, -1.95, .80, .68, ((1.45, -.10, 1.55), (.10, .66, -.2)), baju='#2b3350', celana='#2b3350', kulit='#e0ab84', rambut='#8d8a86', sepatu='#241d1a', kaus='#efe9dc', pendek=True, panjang=True, kerah='#fbf8ee', topi=lambda u: _topi_lebar(u, '#23222a', '#b23a2e', '#f4efe2'))
        for x, h, bj in ((-6.9, pi, '#d9772f'), (6.6, 0, '#4f8f6a')): _tegak(x, 1.75, h, .64, ((.7, -.5, 3.0), (.12, .62, -.2)) if h == 0 else ((.12, -.62, -.2), (.7, .5, 3.0)), baju=bj, celana='#5a4632', topi=lambda u: _topi_kain(u, '#6b3a2a'), sepatu='#3a2a20'); f = 1 if h == 0 else -1; antara((x + f * .20, 1.9, 1.70), (x + f * 1.5, 1.5, 2.35), .02, tl, .008)
        # penonton
        akhir = -1
        for y in (4.6, 5.5, 6.4):
            x = -24 + a.uniform(0, .5)
            while x < 15:
                i = a.randrange(8); i = (i + 3) % 8 if i == akhir else i; akhir = i; _ganda(T[i], (x, y + a.uniform(-.18, .18), 0), max(-.7, min(.7, x * .055)) + a.uniform(-.2, .2), a.uniform(.92, 1.08) * (.72 if a.random() < .1 else 1)); x += a.uniform(.62, .92)
        # tanah yang terinjak
        tn = mat('tanah terinjak', '#c0a06c', .95, benjol=.5, frek=6, jarak=.04, ragam=.4, gelap='#a5844f', frek2=1.1); lembar(lambda i, j: ((i - .5) * 30, (j - .5) * (4.4 + 1.5 * _nn(i * 9, 3 if j > .5 else 8) + .5 * _nn(i * 40, j * 2)) * (1 - max(0, abs(i - .5) * 2 - .9) * 6) + .1, .004), 200, 4, tn)
    for t in (*C, *T): _simpan(t)
    induk(baris.isi, (0, 0, 0), (0, 0, -rad(17)))
    # penonton di depan, dilihat dari belakang
    _tegak(-3.55, -8.5, .80, .66, ((1.35, .55, 2.0), (.12, .62, -.2)), baju='#a8432f', celana='#5a3a26', topi=lambda u: _topi_lebar(u, '#4a3526', '#d9b25a'), sepatu='#3a2a20', kaus='#efe9dc', pendek=True, panjang=True, rambut='#3a2618'); _tegak(-2.75, -8.9, .9, .46, ((.4, -.75, 2.95), (.4, .75, 2.95)), baju='#e8b84a', celana='#3f6d9c', sepatu='#3a2a20', rambut='#8a5a2c')
    _tegak(-4.4, -8.2, .75, .63, ((.62, -.10, .75), (.62, .10, .75)), baju='#3c7c74', gaun='#2f665f', celemek='#f3ecdc', topi=lambda u: _topi_kain(u, '#fbf8ef'), sepatu='#3a2a20', panjang=True)
    _tegak(5.75, -9.3, 1.75, .67, ((.35, -.80, 3.0), (.12, .66, -.2)), baju='#4a5a94', celana='#33405f', kerah='#f7f3e8', topi=lambda u: _topi_lebar(u, '#2a2a33', '#c9a24a', '#f4efe2'), sepatu='#2a201a', kaus='#efe9dc', pendek=True, panjang=True, rambut='#6b4528'); _tegak(6.6, -9.0, 1.95, .63, ((.62, -.10, .75), (.62, .10, .75)), baju='#c98a2e', gaun='#b87822', celemek='#f3ecdc', kerah='#f7f3e8', sepatu='#3a2a20', panjang=True, rambut='#5a3520', kuncir=True)
    # lapangan: rumput dan bunga
    kubus((400, 400, .2), (0, 100, -.1), mat('padang', '#93bf62', .95, ragam=.45, gelap='#78a850', frek=1, frek2=.35), 0)
    with Kumpul() as g: [(rumput(-17, 15, -9.5, -2.7, 3400, w, (.06, .17), 0, .018), rumput(-26, 16, 2.7, 4.2, 900, w, (.06, .16), 0, .02)) for w in [mat('rumput%d' % i, w, .8) for i, w in enumerate(('#7fb54e', '#a3cc6a', '#5f9a44'))]]; [_butiran([(a.uniform(-12, 11), a.uniform(-9, -3.4), .15, .035) for _ in range(m_)], mat('bunga' + w, w, .7), skala=(1.3, 1.3, .6)) for w, m_ in (('#fff6e0', 46), ('#f6d14a', 38))]
    induk(g.isi, (0, 0, 0), (0, 0, -rad(17)))
    # pepohonan, kota, langit
    for x, y, s in ((-30, 30, 2.6), (-37, 34, 3), (-23, 38, 2.5), (23, 24, 2.3), (30, 29, 2.8), (40, 36, 3)): pohon(x, y, 0, s, '#6aa54e')
    pj = mat('perdu jauh', '#82ab6b', .95, benjol=.8, frek=1.6, jarak=.2); [bola(a.uniform(1.4, 2.6), (x + a.uniform(-1, 1), 80, .6), pj, (1.5, 1, .8), 20, goyang=.25) for x in range(-66, 68, 4)]; _kota_magdeburg()
    [_awan(x_, 180, z_, s_, b_, '#ffffff', .4) for x_, z_, s_, b_ in ((-72, 33, 6.5, 3), (-4, 35, 5.4, 6), (96, 31, 6.6, 8))]
    langit([(-1, '#b9b08c'), (0, '#eef7ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .85, LANGIT); matahari((.42, .75, -.62), 3.5, '#ffe6bd', 1.5); kamera((2.4, -18.6, 5.6), (2.35, 0, 1.9), 27.4); return dict(terang=.1)

# ---------- benda untuk alat dan diagram ----------
def _skala(l, t, m=0):
    """Pengubah letak SVG menjadi letak Blender untuk kamera_datar yang berpusat di titik nol dan miring m derajat: X(x) dan Z(y, kedalaman)."""
    return (lambda x: (x - l / 2) / 10), (lambda y, b=0: ((t / 2 - y) / 10 - b * sin(rad(m))) / cos(rad(m)))
def p8_papan_paku():
    """Lima alas kayu bertiang dengan 1, 4, 9, 25, dan 100 paku: 5 kotak 20 x 25 satuan, miring 22 dan barisnya berselang-seling supaya setiap ujungnya terlihat. Di dalam kotak (satuan SVG), semuanya berpusat di x = 100: ujung paku baris tengah y = 198 (baris terdepan 100 paku y = 208, terbelakang y = 188); pangkal paku y = 222; alas x 5 sampai 195, tepi bawahnya y = 246. Dua tiang tegak berpusat di x = 26 dan 174, tebal 5, puncaknya y = 37; papan penekan bergeser di antaranya."""
    M = 22; X, Z = _skala(1000, 250, M); k, b, g = kayu('alas paku', '#c08a55', '#8a5a30', .7, 'X', .45, .3), _besi('#7f8a9c', .28), _besi('#8a94a6', .22); z0, z1 = Z(222), Z(198); pk = bubut([(0, 0), (.15, 0), (.15, z1 - z0 - .72), (.012, z1 - z0), (0, z1 - z0)], g, seg=20, sudut=30); me = pk.data; me.materials.append(mat('ujung paku', '#f4f7fb', .3, logam=.6, pijar=.35)); [setattr(q, 'material_index', 1) for q in me.polygons if q.center.z > z1 - z0 - .7]; bpy.data.objects.remove(pk); t = z0 - Z(246, -3.4); kd = kayu('muka alas paku', '#a06c3c', '#6f4623', .7, 'X', .5, .25)
    for i, (n, d) in enumerate(((1, 0), (2, 2.7), (3, 2.15), (5, 1.22), (10, .60))):
        x = X(200 * i + 100); kubus((19, 6.8, t), (x, 0, z0 - t / 2), k, .10); kubus((18.9, .06, t - .08), (x, -3.4, z0 - t / 2), kd, .02); [_taruh(me, (x + (u - (n - 1) / 2 + (v % 2 - .5) / 2 * (n > 1)) * d, (v - (n - 1) / 2) * d, z0)) for u in range(n) for v in range(n)]
        for s in (-1, 1): antara((x + s * 7.4, 0, z0), (x + s * 7.4, 0, Z(40)), .25, b); bola(.36, (x + s * 7.4, 0, Z(40.5)), b, seg=24); bubut([(0, 0), (.62, 0), (.62, .14), (.40, .30), (.25, .34)], b, (x + s * 7.4, 0, z0), seg=40)
    _terang(2.5); kamera_datar(100, M); return dict(tembus=True)
def p8_balon_buku():
    """Balon merah utuh, sobekan balon, papan penekan, dan tiga buku (merah bata, hijau, kuning): 6 kotak 16 x 11 satuan, miring 22 seperti papan-paku. Semuanya berpusat di x = 80 dan duduk di tepi bawah kotak (y = 110).
    Balon: y 10 sampai 110, badannya x 34 sampai 126, simpulnya di kanan sampai x = 137; di bidang yang disentuhnya, papan dan paku menutupi 4 satuan tepinya. Papan: muka depan x 3 sampai 157 dan y 102 sampai 110, muka atasnya terlihat 20 di atas itu; gelang dan potongan tiangnya di x = 6 dan 154. Buku: punggungnya x 15 sampai 145 dan y 96 sampai 110, sampul atasnya terlihat 20 di atas itu.
    Menumpuk: kedalaman papan dan buku sama, jadi buku pertama digeser naik 8 dari papan dan buku berikutnya 14. Tepi bawah papan = puncak gambar balon + 14, tepi bawah balon = ujung paku baris tengah + 4."""
    M = 22; X, Z = _skala(960, 110, M); D = 5.4; c = lambda i: X(160 * i + 80); m = mat('karet balon', '#e8322c', .16, lapis=.6, sss=.12); m2 = mat('karet sobek', '#e8322c', .28, lapis=.45, sss=.12); bs = _besi('#7f8a9c', .28)
    # balon utuh, rebah: lehernya di kanan
    P = [(5.0 * max(0, 1 - (t / 4.6) ** 2) ** .5, t) for t in [-4.6 * cos(pi * i / 60) for i in range(56)]]; P = [(r, t) for r, t in P if t < 4.42] + [(1.02, 4.52), (.62, 4.70), (.42, 4.86), (.36, 5.0)]
    bubut(P, m, (c(0), 0, Z(60)), rot=(0, pi / 2, 0), seg=128, sudut=0); pipa([(c(0) + 5.05, .36 * cos(a) * .9, Z(60) + .36 * sin(a) * .9) for a in [2 * pi * i / 16 for i in range(16)]], .17, m, siklik=True); bubut([(.22, 0), (.36, .16), (.60, .52), (.56, .56), (.16, .2)], m, (c(0) + 5.12, 0, Z(60)), rot=(0, pi / 2 + .25, 0), seg=40, sudut=0)
    # sobekan: satu lembar besar yang tepinya menggulung dengan leher balon, dan tiga serpihan
    z0 = Z(110, -1.7)
    def robek(x, y, R, b, naik, p=(1, 1)):
        f = lambda a: R * (1 + .50 * _nn(cos(a) * 1.4 + b, sin(a) * 1.4, b) + .30 * _nn(cos(a) * 3.6, sin(a) * 3.6 + b, 2))
        def g(i, j): a = 2 * pi * i; r = f(a) * j; h = naik * j ** 2 * (.8 + 1.3 * _nn(cos(a) * 1.1, sin(a) * 1.1 + b * 2, 7)) + .05 * R * _nn(r * cos(a) * .6, r * sin(a) * .6 + b, 4) * (1 - j); k = 1 - .16 * j ** 3; return x + r * k * cos(a) * p[0], y + r * k * sin(a) * p[1], z0 + .10 + max(-.04, h)
        return lembar(g, 90, 22, m2, tebal=.08)
    robek(c(1) - .3, .2, 3.4, 1.7, 1.5, (1.15, .60)); robek(c(1) + 5.0, -.5, 1.15, 4.1, .7, (1.2, .75)); robek(c(1) - 5.2, -.9, .95, 6.3, .5, (1.2, .8)); robek(c(1) + 3.6, 1.4, .8, 8.8, .4, (1.3, .8))
    O = V((c(1) - 3.5, .5, z0 + .55)); u = V((-.86, -.22, .38)).normalized(); pipa([O + V((1.5, 0, -.30)), O + V((.7, 0, -.05)), O, O + u * .75], .34, m2, ujung=lambda t: 2.0 - 1.1 * t); w = u.cross(V((0, 0, 1))).normalized(); h = u.cross(w); pipa([O + u * .80 + (w * cos(a) + h * sin(a)) * .36 for a in [2 * pi * i / 14 for i in range(14)]], .17, m2, siklik=True)
    # papan penekan dengan dua gelang tiang; potongan tiangnya ikut digambar supaya menyambung dengan tiang di belakang papan
    t = .8 / cos(rad(M)); zb = Z(110, -D / 2); kubus((15.4, D, t), (c(2), 0, zb + t / 2), kayu('papan penekan', '#e0b273', '#b98448', .8, 'X', .42, .3), .08); kubus((15.3, .06, t - .06), (c(2), -D / 2, zb + t / 2), kayu('muka papan penekan', '#b27b42', '#86572a', .8, 'X', .5, .25), .02); [(bubut([(.26, 0), (.52, 0), (.52, .34), (.46, .42), (.26, .42), (.26, 0)], bs, (c(2) + s * 7.4, 0, zb + t), seg=40), antara((c(2) + s * 7.4, 0, zb + t), (c(2) + s * 7.4, 0, zb + t + 1.25), .25, bs)) for s in (-1, 1)]
    # buku bersampul tebal, punggungnya menghadap kamera
    t = 1.4 / cos(rad(M))
    for i, w in enumerate(('#c2523a', '#2f8a5d', '#e6ae2e')):
        x = c(3 + i); kt = mat('sampul buku%d' % i, w, .5, lapis=.3, benjol=.12, frek=30, jarak=.01); em = mat('emas buku', '#f3dc9a', .35, lapis=.4); kubus((13, D, .16), (x, 0, zb + .08), kt, .05); kubus((13, D, .16), (x, 0, zb + t - .08), kt, .05); kubus((12.6, D - .5, t - .28), (x, .2, zb + t / 2), mat('kertas buku', '#f6efdc', .9), .02)
        lembar(lambda u, v: (x + (u - .5) * 13, -D / 2 + .30 - .30 * sin(pi * v) ** .55, zb + t * v), 2, 24, kt); [lembar(lambda u, v, q=q, h=h: (x + q + (u - .5) * h, -D / 2 + .288 - .30 * sin(pi * v) ** .55, zb + .01 + (t - .02) * v), 2, 24, em) for q, h in ((-5.5, .26), (-4.9, .12), (5.5, .26), (4.9, .12))]; kubus((11.2, D - 1.5, .02), (x, .1, zb + t), mat('garis sampul%d' % i, campur(w, '#ffffff', .16), .5, lapis=.3), .005)
    _terang(2.5); kamera_datar(96, M); return dict(tembus=True)
def _busa(x, y0, z, l, d, t, f, m, garis):
    """Balok busa yang muka atasnya turun sejauh f(x, y); (x, y0, z) = tengah sisi depan bagian bawah. Garis warna di sisinya ikut melekuk."""
    n, k = 90, 70; H = lambda i, j: (x + (i - .5) * l, y0 + j * d, z + t - f((i - .5) * l, y0 + j * d)); lembar(H, n, k, m)
    for tepi, q in (((lambda u: (u, 0)), 90), ((lambda u: (0, 1 - u)), 70), ((lambda u: (1, u)), 70)):
        o = lembar(lambda u, v: (H(*tepi(u))[0], H(*tepi(u))[1], z + (H(*tepi(u))[2] - z) * v), q, 24, m); o.data.materials.append(garis)
        for p in o.data.polygons: p.material_index = 1 if (p.index // q) in (9, 10, 11, 17, 18, 19) else 0
def p8_kardus():
    """Kardus buku yang sama (60 x 50 x 20 cm) di atas tiga busa: rebah, miring, tegak; 36 x 22,5 satuan (y 160 ke bawah kosong untuk tulisan luas dan tekanan), miring 12, 1 satuan = 7 cm. Pusat kolomnya x = 60, 180, 300; busanya selebar 114, sisi depannya y 126 sampai 158. Lekukan busa sebanding tekanannya: 600, 1.500, 1.800 Pa."""
    M = 12; X, Z = _skala(360, 160, M); s = 1 / 7; A, B, C = 60 * s, 50 * s, 20 * s; yd, D, T = -4.3, 8.6, 3.3; z0 = Z(158, yd); kr = mat('kardus', '#cb965d', .85, benjol=.3, frek=26, jarak=.015, ragam=.3, gelap='#b57f47', frek2=1.2); lk = mat('lakban', '#ecd09a', .3, lapis=.5); lb = mat('label kardus', '#f7f4ea', .7); bk = mat('gambar buku', '#2f62b8', .7); bs = mat('busa', '#ffd23f', .95, benjol=1, frek=30, jarak=.05, ragam=.25, gelap='#f0b52c', frek2=9); gr = mat('busa bergaris', '#f08a3c', .95, benjol=1, frek=30, jarak=.05, ragam=.25, gelap='#dd7228', frek2=9)
    def kotak():
        with Kumpul() as g:
            kubus((A, B, C), (0, 0, 0), kr, .10); kubus((A + .03, 1.0, C + .03), (0, 0, 0), lk, .04); kubus((2.6, 1.8, .03), (-A / 2 + 2.1, -B / 2 + 1.65, C / 2 + .01), lb, .01)
            for e in (-1, 1): lembar(lambda i, j, e=e: (-A / 2 + 2.1 + e * (.06 + i * .80), -B / 2 + 1.65 + (j - .5) * 1.1 - .10 * sin(pi * i), C / 2 + .035), 10, 2, bk)
        return g.isi
    for x, l, d, h, P in ((60, A, B, C, 600), (180, A, C, B, 1500), (300, B, C, A, 1800)):
        q = P * .00070; cx = X(x); y0 = yd + .18; f = lambda u, v, l=l, d=d, q=q, y0=y0: q * math.exp(-(max(0, abs(u) - l / 2) ** 2 + max(0, y0 - v, v - y0 - d) ** 2) ** .5 / .60); _busa(cx, yd, z0, 11.4, D, T, f, bs, gr)
        e = induk(kotak()); e.location = (cx, y0 + d / 2, z0 + T - q + h / 2); e.rotation_euler = (0, 0, 0) if P == 600 else (pi / 2, 0, 0)
        if P == 1800: e.rotation_mode = 'QUATERNION'; e.rotation_quaternion = (Matrix.Rotation(pi / 2, 3, 'Y') @ Matrix.Rotation(pi / 2, 3, 'X')).to_quaternion()
    _terang(2.6); kamera_datar(36, M, (0, -3.25 * sin(rad(M)), -3.25 * cos(rad(M)))); return dict(tembus=True)
def p8_botol_lubang():
    """Dua kotak 10 x 22 satuan, miring 0, 1 cm = 7 satuan SVG. Kotak 1: botol plastik bening bermulut lebar setinggi 26 cm; dinding dalamnya x 13 sampai 87, dasar dalamnya y = 219, bagian lurusnya sampai y = 50 (24 cm), bibirnya y = 38; tiga corong lubang di dinding kanan pada y = 192, 136, 80, mulut luarnya x = 92. Kotak 2: balok ganjal kayu x 8 sampai 92, y 199 sampai 220."""
    X, Z = _skala(200, 220); x, z = X(50), Z(219.7); r = 3.84; rusuk = lambda h: .07 * sum(math.exp(-((h - q) / .16) ** 2) for q in (1.45, 1.95, 5.3, 5.8, 10.9, 11.4, 15.6, 16.1)); L = [(r - rusuk(.3 + 16.5 * i / 200), .3 + 16.5 * i / 200) for i in range(201)]
    P = [(0, 0), (3.52, 0), (3.72, .05), (3.82, .16)] + L + [(3.82, 16.95), (3.72, 17.18), (3.46, 17.38), (3.24, 17.46), (3.18, 17.55), (3.18, 17.62), (3.27, 17.67), (3.18, 17.73), (3.18, 17.80), (3.27, 17.85), (3.18, 17.91), (3.18, 18.0), (3.30, 18.05), (3.30, 18.16), (3.22, 18.2)]
    I = [(q - .14, max(h, .07)) for q, h in P[1:]]; tanpa_bayang(bubut(P + I[::-1] + [(0, .07)], kaca('plastik botol', '#f4fbff', 0, 1.42), (x, 0, z), seg=128, sudut=60))
    cr = mat('corong', '#ff7a1c', .35, lapis=.5)
    for y in (192, 136, 80): bubut([(.20, 0), (.46, 0), (.46, .10), (.30, .14), (.30, .56), (.20, .56), (.20, 0)], cr, (X(86.4), 0, Z(y)), rot=(0, pi / 2, 0), seg=40, sudut=30)
    kubus((8.4, 5, 2.08), (X(150), 0, Z(209.4)), kayu('balok ganjal', '#c98f55', '#94602f', .8, 'X', .5, .25), .14)
    _lab(); kamera_datar(22, 0); return dict(tembus=True)
def _simpul(m):
    """Pembantu menyusun bahan: H(op, a, b, …) hitungan, S(x, a, b, c, d) peralihan halus dari c ke d."""
    n, l = m.node_tree.nodes, m.node_tree.links
    def H(op, *v):
        q = n.new('ShaderNodeMath'); q.operation = op
        for i, x in enumerate(v): l.new(x, q.inputs[i]) if hasattr(x, 'links') else setattr(q.inputs[i], 'default_value', x)
        return q.outputs[0]
    def S(x, a, b, c=0., d=1., jenis='SMOOTHSTEP'): q = n.new('ShaderNodeMapRange'); q.interpolation_type = jenis; l.new(x, q.inputs[0]); [setattr(q.inputs[i + 1], 'default_value', v) for i, v in enumerate((a, b, c, d))]; return q.outputs[0]
    return n, l, H, S
def _air_dalam(nama, jenjang, z0, z1, sinar=None, kuat=1, berkas=.42):
    """Air laut yang menyala sendiri: warnanya berjenjang dari z0 (0) ke z1 (1), dengan berkas cahaya dari titik sinar = (x, z) di atas permukaan."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n, l, H, S = _simpul(m); n.clear(); g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0]); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[0].color = jenjang[0][0], warna(jenjang[0][1]); e[1].position, e[1].color = jenjang[-1][0], warna(jenjang[-1][1])
    for p, w in jenjang[1:-1]: q = e.new(p); q.color = warna(w)
    l.new(S(x.outputs['Z'], z0, z1, jenis='LINEAR'), r.inputs[0]); em = n.new('ShaderNodeEmission'); em.inputs[1].default_value = kuat; o = n.new('ShaderNodeOutputMaterial'); l.new(em.outputs[0], o.inputs[0])
    if not sinar: l.new(r.outputs[0], em.inputs[0]); return m
    a = H('DIVIDE', H('SUBTRACT', x.outputs['X'], sinar[0]), H('SUBTRACT', sinar[1], x.outputs['Z'])); t = n.new('ShaderNodeTexNoise'); t.noise_dimensions = '1D'; l.new(H('MULTIPLY', a, 7.5), t.inputs['W']); t.inputs['Detail'].default_value = 2; t.inputs['Scale'].default_value = 1
    k = H('MULTIPLY', S(t.outputs['Fac'], .46, .74), H('POWER', S(x.outputs['Z'], z0 + .22 * (z1 - z0), z1, jenis='LINEAR'), 1.3)); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'ADD'; l.new(H('MULTIPLY', k, berkas), c.inputs[0]); l.new(r.outputs[0], c.inputs[6]); c.inputs[7].default_value = warna('#bff6ff'); l.new(c.outputs[2], em.inputs[0]); return m
def p8_laut_dalam():
    """Penampang laut berlatar penuh, 36 x 30 satuan, miring 0. Langit y 0 sampai 40, permukaan air y = 40, air dari toska terang ke biru tua dengan berkas cahaya, dasar berpasir dan berbatu mulai y = 280. Bagian tengahnya sengaja kosong untuk penyelam, kapal selam, skala, dan grafik."""
    X, Z = _skala(360, 300); za, zb = Z(40), Z(280); r = _acak(3)
    kubus((40, .1, 27), (0, 9, za - 13.5), _air_dalam('air laut dalam', [(0, '#0a2a57'), (.16, '#0d3c74'), (.45, '#1467a5'), (.74, '#1f9cc9'), (.92, '#4fcbdc'), (1, '#86e6e6')], zb - .6, za, (-4.0, 26), 1.0), 0)
    # butiran halus yang melayang dan rombongan ikan kecil di kejauhan
    pl = pijar('plankton', '#bfefff', .75); _butiran([(r.uniform(-18, 18), 8, r.uniform(zb, za - .5), r.uniform(.014, .034)) for _ in range(150)], pl); ik = pijar('ikan jauh', '#0f5a93', 1)
    for x0, z0, k in ((8.0, Z(196), 13), (-13.4, Z(158), 9)):
        for _ in range(k): x, z, s = x0 + r.gauss(0, 1.5), z0 + r.gauss(0, .55), r.uniform(.14, .2); o = bola(s, (x, 7, z), ik, (1.7, .3, .62), 14); jala('ekor ikan', [(x - 1.5 * s, 7, z), (x - 2.5 * s, 7, z + .7 * s), (x - 2.5 * s, 7, z - .7 * s)], [(0, 1, 2)], ik, halus=False)
    # permukaan air dan langit
    om = lambda x: .05 * sin(x * 1.7) + .035 * sin(x * 3.9 + 1); lembar(lambda i, j: ((x := (i - .5) * 40), 8.5, za + om(x) - .20 * (1 - j)), 300, 1, pijar('garis air laut dalam', '#eafcff', 3)); lembar(lambda i, j: ((x := (i - .5) * 40), 8.7, za - .1 + 6 * j), 1, 2, _air_dalam('langit laut', [(0, '#cdebff'), (.35, '#7cc6fb'), (1, '#3f9ff0')], za, za + 4.4, kuat=1.55))
    for x, q, h, w, y in ((-13.5, 6.5, 1.35, '#7dbd9c', 8.60), (-8.6, 5, .85, '#9ad0bd', 8.65), (15.5, 6, 1.05, '#8cc7ae', 8.65)): lembar(lambda i, j: (x + q * (2 * i - 1), y, za - .1 + h * cos(pi / 2 * (2 * i - 1)) ** 1.2 * (1 + .25 * _nn(i * 5, x)) * j + .1), 60, 1, pijar('pulau dangkal' + w, w, 1.5))
    aw = pijar('awan pipih', '#ffffff', 4); [[bola(s * (1 - abs(t) * .28), (x + t * s * 1.5, 8.6, Z(y) + (1 - abs(t)) * s * .32), aw, (1.35, .1, .62), 24) for t in (-1, -.4, .3, 1)] for x, y, s in ((-3.2, 15, .52), (5.6, 21, .40), (12.6, 11, .46))]
    # dasar: lereng pasir yang naik ke belakang, batu, spons, dan karang lunak
    ds = lambda x, y: Z(300) - .4 + (2.55 + .28 * _nn(x * .22, 5.1)) * min(1, y / 6) ** .75 + .16 * _nn(x * .5, y * .6, 4) + .035 * sin(x * 4 + 2 * _nn(x * .5, y * .7)); ps = mat('pasir dalam', '#86a9a6', .95, ragam=.45, gelap='#557f8c', frek=2, benjol=.5, jarak=.04); lembar(lambda i, j: ((x := (i - .5) * 40), (y := 6 * j), ds(x, y)), 260, 50, ps)
    bt = mat('batu dalam', '#5b7a8a', .9, benjol=.9, frek=4, jarak=.08, ragam=.6, gelap='#2c4a63'); [bola(e, (x, y, ds(x, y) + e * .28), bt, (1.35, 1, .8), 32, goyang=.38, frek=1.8) for x, y, e in ((-16.4, 3.2, 1.35), (-14.2, 2.0, .7), (-6.4, 4.2, .62), (15.0, 3.0, 1.25), (17.2, 2.4, 1.5), (12.4, 1.6, .5), (5.6, 4.6, .5), (-1.2, 1.4, .34), (-9.8, 1.2, .42))]
    kr = [mat('spons%d' % i, w, .85, benjol=.6, frek=9, jarak=.03) for i, w in enumerate(('#c96a62', '#c9954a', '#8d6fb5'))]
    for x, y, i, s in ((-12.6, 1.9, 0, .85), (-17.3, 1.2, 1, .8), (13.6, 1.4, 2, .9), (10.4, 2.6, 0, .7), (-7.6, 2.4, 2, .6), (3.2, 2.0, 1, .5)):
        for k in range(7): a = 2 * pi * k / 7 + x; h = r.uniform(.55, 1.05) * s; z = ds(x, y); pipa([(x, y, z - .08), (x + .26 * s * cos(a), y + .16 * sin(a), z + h * .55), (x + .46 * s * cos(a), y + .26 * sin(a), z + h)], .085 * s, kr[i], ujung=lambda q: 1.35 - .4 * q)
    langit([(-1, '#0a2747'), (0, '#1f6fa5'), (1, '#8fd8ee')], .7); lampu((-7, -12, 12), 1900, 9, '#c4f2ff', (0, 2, -13)); lampu((10, -10, 2), 500, 8, '#7fc4ff', (4, 2, -14)); kamera_datar(36, 0); return dict(terang=.1)
def _selam_kapal():
    """Kapal selam jingga menghadap kanan, badannya sepanjang 8,2 dan setinggi 2,6 berpusat di titik nol; menara ke atas, dua jendela tangki kosong di x = -2 dan 2."""
    jg, pt, hm, kc, kn = mat('jingga selam', '#ff7a1a', .32, lapis=.6), mat('putih selam', '#fbfaf4', .35, lapis=.5), mat('besi selam', '#39414f', .45, lapis=.3), mat('kaca selam', '#9fdcf5', .08, lapis=1, pijar=.25), _kuningan('#e0ae4c', .25); R = 1.30
    P = [(R * max(0, 1 - abs(t) ** 2.6) ** .5 if t > 0 else R * max(0, 1 - abs(t) ** 2.2) ** .62, 4.1 * t) for t in [-cos(pi * i / 80) for i in range(81)]]; o = bubut(P, jg, rot=(0, pi / 2, 0), seg=96, sudut=0); o.data.materials.append(pt)
    for p in o.data.polygons: p.material_index = 1 if -.36 < p.center.x < -.02 and False else 0
    lembar(lambda i, j: (-3.75 + 7.45 * i, -(q := R * 1.004 * max(0, 1 - abs((-3.75 + 7.45 * i) / 4.1) ** (2.6 if i > .503 else 2.2)) ** (.5 if i > .503 else .62)) * cos(a := -.86 + .20 * j), q * sin(a)), 60, 4, pt)
    # menara, periskop, tangga, sirip
    kubus((1.9, 1.15, 1.35), (.15, 0, 1.70), jg, .32, seg=6); kubus((2.05, 1.25, .16), (.15, 0, 2.38), pt, .07); pipa([(.45, 0, 2.3), (.45, 0, 2.95), (.50, 0, 3.06), (.80, 0, 3.08)], .075, hm); antara((-.25, .1, 2.3), (-.25, .1, 2.82), .035, hm); silinder(.21, .10, (.15, -.61, 1.78), kn, .02, (pi / 2, 0, 0)); silinder(.155, .12, (.15, -.63, 1.78), kc, .02, (pi / 2, 0, 0))
    for y in (-1, 1): kubus((.95, .9, .10), (.15, y * .85, 1.42), pt, .045); kubus((1.0, 1.3, .10), (-3.55, y * .8, 0), pt, .045)
    profil([(-3.1, .55), (-4.05, .75), (-4.30, 1.55), (-3.85, 1.55)], .12, pt, 0, .04); profil([(-3.1, -.55), (-4.05, -.75), (-4.30, -1.40), (-3.85, -1.40)], .12, pt, 0, .04)
    # baling-baling
    antara((-4.0, 0, 0), (-4.55, 0, 0), .14, kn); [bola(.42, (-4.50, .42 * cos(a), .42 * sin(a)), kn, (.20, .62, .34), 20, (a, .0, 0)) for a in (.5, 2.07, 3.64, 5.21)]; pipa([(-4.48, .88 * cos(a), .88 * sin(a)) for a in [2 * pi * i / 32 for i in range(32)]], .07, hm, siklik=True)
    # jendela bulat dan lampu
    for x in (-.52, .0 + .0, .52): silinder(.215, .16, (x, -1.17, .12), kn, .03, (pi / 2, 0, 0)); silinder(.155, .18, (x, -1.19, .12), kc, .02, (pi / 2, 0, 0))
    silinder(.23, .2, (3.62, -.42, -.12), kn, .04, (pi / 2, 0, .75)); bola(.17, (3.74, -.55, -.12), mat('lampu selam', '#fff3b8', .1, pijar=1.6), seg=20)
    # jendela tangki: bingkai baja, bagian dalamnya gelap dan kosong
    for x in (-2.0, 2.0): kubus((2.12, .5, 1.52), (x, -1.12, 0), hm, .20, seg=5); kubus((1.80, .06, 1.20), (x, -1.36, 0), mat('dalam tangki', '#10243c', .6), .02); [silinder(.055, .06, (x + a * .97, -1.36, b * .67), kn, .01, (pi / 2, 0, 0), 14) for a in (-1, 1) for b in (-1, 1)]
def _penyelam():
    """Penyelam Bajo yang menukik ke kanan bawah: kacamata kayu, baju selam pendek kuning, sabuk pemberat, dan alat ukur di pergelangan tangan yang sedang dibacanya. Panjangnya sekitar 11 satuan."""
    u = 1.30; s = 2 * u; ky = kayu('kacamata kayu', '#b9783f', '#7a4a22', 2, 'X', .4, .4); lens = mat('lensa', '#bfeaf5', .05, lapis=1, pijar=.35); hm = mat('sabuk', '#23262f', .6)
    def kacamata(u_):
        for y in (-1, 1): a = y * .42; d = V((cos(a), sin(a), 0)); p = V((.44 * u_, y * .27 * u_, .03 * u_)); q = d.to_track_quat('Z', 'Y').to_euler(); bubut([(.13 * u_, .10 * u_), (.235 * u_, .06 * u_), (.225 * u_, .245 * u_), (.165 * u_, .255 * u_), (.155 * u_, .20 * u_), (.13 * u_, .10 * u_)], ky, p, rot=q, seg=40); silinder(.17 * u_, .03 * u_, p + d * .20 * u_, lens, .005, q, 32)
        pipa([(.60 * u_ * cos(a) - .02 * u_, .645 * u_ * sin(a) * 1.02, .05 * u_ + .10 * u_ * (1 - cos(a)) * .5) for a in [.5 + (2 * pi - 1.0) * i / 24 for i in range(25)]], .035 * u_, hm); antara((.66 * u_, -.12 * u_, .03 * u_), (.66 * u_, .12 * u_, .03 * u_), .035 * u_, ky)
    with Kumpul() as g:
        H = V((0, 0, 0)); N = V((.12 * u, 0, 1.75 * u)); T = lambda a, b, c: V((a * u, b * u, c * u)); _boneka(H, N, [T(1.62, -.52, 1.62), T(.98, .46, 2.98)], [T(-.36, -.24, -2.46), T(.36, .26, -2.46)], 0, 0, -1.02, s, '#f6c431', '#22314f', '#241a16', '#b9774a', '#b9774a', siku=[(.35, -.35, -1), (.6, 1, -.2)], lutut=[(.8, 0, .4), (1, 0, .2)], jari=[(-.35, 0, -1), (.25, 0, -1)], topi=kacamata, pendek=True)
        # sabuk pemberat dan alat ukur
        pipa([(.02 * u + .49 * u * cos(a), .49 * u * sin(a), .30 * u) for a in [2 * pi * i / 28 for i in range(28)]], .075 * u, hm, siklik=True); [kubus((.20 * u, .13 * u, .24 * u), (.02 * u + .56 * u * cos(a), .56 * u * sin(a), .30 * u), _besi('#aab3c0', .35), .03 * u, (0, 0, a + pi / 2)) for a in (-2.6, -2.05, -1.5, -.95, -.4, .5, 2.4)]
        S = N * .86 + V((0, -.44 * u, 0)); K = _tekuk(S, T(1.62, -.52, 1.62), .86 * u, .90 * u, V((.35, -.35, -1))); d = (T(1.62, -.52, 1.62) - K).normalized(); p = K + d * .60 * u; h = V((0, -1, 0)) - d * V((0, -1, 0)).dot(d); h = h.normalized(); antara(p - d * .10 * u, p + d * .10 * u, .185 * u, hm); q = h.to_track_quat('Z', 'Y').to_euler(); silinder(.27 * u, .14 * u, p + h * .13 * u, mat('badan alat ukur', '#f05a28', .4, lapis=.5), .02, q, 40); silinder(.21 * u, .02 * u, p + h * .27 * u, mat('muka alat ukur', '#fdfdf6', .4, pijar=.25), .004, q, 40); antara(p + h * .295 * u, p + h * .295 * u + (d * .6 + h.cross(d) * .5) * .20 * u, .022 * u, mat('jarum ukur', '#d3202a', .4))
    return g.isi
def p8_laut_benda():
    """Dua kotak 12 x 6 satuan, miring 4. Kotak 1: penyelam Bajo yang menukik ke kanan bawah (x 5 sampai 115, y 6 sampai 56), dada di sekitar (66, 33); bajunya kuning supaya terlihat di air yang dalam. Kotak 2: kapal selam jingga menghadap kanan, x 14 sampai 101 dan y 5 sampai 52, pusat badannya (60, 36). Dua jendela tangkinya gelap dan kosong: x 31 sampai 49 dan x 71 sampai 89, y 30 sampai 42; isi tangki digambar kode di atasnya."""
    X, Z = _skala(240, 60, 4); g = _penyelam(); e = induk(g, (X(53), 0, Z(23)), (0, rad(90 + 13), 0), 1.18)
    with Kumpul() as k: _selam_kapal()
    induk(k.isi, (X(120 + 60), 0, Z(36)), (0, 0, 0)); _terang(2.6); lampu((-10, -16, 10), 1400, 8, '#ffffff', (0, 0, 0)); kamera_datar(24, 4); return dict(tembus=True, terang=.1)
def _awan_pipih(titik, y, warna_='#ffffff', kuat=4):
    """Awan datar untuk latar kamera sejajar. titik: [(x, z, ukuran)]."""
    m = pijar('awan pipih', warna_, kuat); [[bola(s * (1 - abs(t) * .28), (x + t * s * 1.5, y, z + (1 - abs(t)) * s * .32), m, (1.35, .1, .62), 24) for t in (-1, -.4, .3, 1)] for x, z, s in titik]
def _bukit(x, y, q, z0, h, m, b=1, kasar=.3):
    """Punggung bukit pipih untuk latar, selebar 2q dan setinggi h."""
    return lembar(lambda i, j: (x + q * (2 * i - 1), y + .6 * (1 - j), z0 + h * max(0, cos(pi / 2 * (2 * i - 1))) ** .9 * (1 + kasar * _nn(i * q * .35, b) + .10 * _nn(i * q * 1.6, b + 4)) * j), 160, 14, m)
def p8_bendungan():
    """Penampang bendungan berlatar penuh, 36 x 21 satuan, miring 5, 1 m = 4 satuan SVG. Permukaan air y = 30, dasar y = 190 (40 m). Sisi air dindingnya tegak di x = 190; puncaknya x 190 sampai 212 di y = 18; sisi hilirnya miring dari (212, 46) ke (300, 190). Daerah air x 0 sampai 190 polos untuk panah dan tulisan. Kanan: rumah turbin, sungai, dan bukit hijau."""
    M = 5; X, Z = _skala(360, 210, M); D = 9.0; a = _acak(4); W = X(190)
    # air: muka potongan dan permukaan waduk
    air = _air_dalam('air waduk', [(0, '#0e4a86'), (.35, '#1a74b4'), (.75, '#3fa9d6'), (1, '#8fdcec')], Z(190), Z(30), (-12, 16), berkas=.24); kubus((W + 18.5, .02, Z(30) - Z(190)), ((W - 18.5) / 2, 0, (Z(30) + Z(190)) / 2), air, 0)
    jala('permukaan waduk', [(-18.5, 0, Z(30)), (W, 0, Z(30)), (W, D, Z(30)), (-18.5, D, Z(30))], [(0, 1, 2, 3)], pijar('permukaan waduk', '#9fdcf2', 1.0), halus=False); lembar(lambda i, j: (-18.5 + (W + 18.5) * i, -.03, Z(30) + .03 - .13 * j), 2, 1, pijar('tepi air waduk', '#f2fdff', 2.6))
    [antara((x, y, Z(30) + .01), (x + l, y, Z(30) + .01), .012, pijar('riak', '#d8f5ff', 1.2)) for x, y, l in [(a.uniform(-17.5, -1), a.uniform(1, D - .6), a.uniform(.5, 1.6)) for _ in range(26)]]
    # dinding beton: muka potongannya berbutir, bergaris sambungan tiap 5 m
    bt = mat('beton potongan', '#d3cdc0', .9, benjol=.7, frek=16, jarak=.03, ragam=.45, gelap='#a9a294', frek2=3.2); gr = mat('sambungan beton', '#9d968a', .9); P = [(X(190), Z(198)), (X(190), Z(18)), (X(212), Z(18)), (X(212), Z(46)), (X(300), Z(190)), (X(300), Z(198))]; profil(P, D, bt, D / 2, 0)
    for y in range(50, 190, 20): xr = X(212 + 88 * max(0, (y - 46) / 144)); antara((X(190) + .03, -.01, Z(y)), (xr - .03, -.01, Z(y)), .022, gr, seg=8)
    [_butiran([(X(x), -.01, Z(y), q) for x, y, q in [(a.uniform(191.5, 298), a.uniform(20, 195), a.uniform(.035, .085)) for _ in range(230)] if x < (209 if y < 48 else 209 + 88 * (y - 46) / 144)], mat('kerikil' + w, w, .9), skala=(1.2, .3, .9)) for w in ('#a59d90', '#bdb5a6', '#8f887d')]
    # lorong pemeriksaan
    lg = pijar('lorong', '#3a3f4a', .5); profil([(X(209), Z(183)), (X(209), Z(176))] + [(X(213) - .4 * cos(q), Z(176) + .4 * sin(q)) for q in [pi * i / 14 for i in range(1, 14)]] + [(X(217), Z(176)), (X(217), Z(183))], .06, lg, -.02, 0); bola(.09, (X(213), -.08, Z(175.4)), pijar('lampu lorong', '#ffd98a', 4), seg=12)
    # puncak: jalan dan pagar
    jl = mat('jalan bendungan', '#6d7480', .9); kubus((1.5, D, .05), (X(201), D / 2, Z(18) + .03), jl, 0); pg = mat('pagar bendungan', '#f4f1e8', .5)
    for x in (191.4, 210.6): [antara((X(x), .15 + i * 1.1, Z(18)), (X(x), .15 + i * 1.1, Z(18) + .42), .05, pg, seg=10) for i in range(9)]; antara((X(x), .1, Z(18) + .42), (X(x), D, Z(18) + .42), .05, pg, seg=10); antara((X(x), .1, Z(18) + .22), (X(x), D, Z(18) + .22), .03, pg, seg=10)
    # tanah dan batuan di bawah
    lembar(lambda i, j: ((x := -18.5 + 37 * i), -.04, (zt := Z(190) + (.0 if x < X(301) else .02)) + (Z(214) - zt) * j), 2, 30, lapisan('batuan dasar', [(0, '#7d6652'), (.4, '#94785c'), (.62, '#a98a66'), (.8, '#8f7354'), (1, '#b2946c')], Z(212), Z(190), .16, .55, .95, .7)); _butiran([(x, -.05, a.uniform(Z(209), Z(195 if x < 11 else 203)), a.uniform(.12, .32)) for x in [a.uniform(-18, 18) for _ in range(46)]], mat('batu dasar', '#6f6258', .95, benjol=.6, frek=6), skala=(1.4, .25, .8))
    # lembah: rumput, sungai, rumah turbin
    hj = mat('rumput lembah', '#86bf58', .95, ragam=.4, gelap='#649a40', frek=1, frek2=.6, benjol=.5); jala('lembah', [(X(250), .05, Z(190)), (18.5, .05, Z(190)), (18.5, 30, Z(190)), (X(250), 30, Z(190))], [(0, 1, 2, 3)], hj, halus=False)
    sg = pijar('sungai', '#58bfe0', 1.0); lembar(lambda i, j: (X(302) + (18.5 - X(302)) * i, -.05 + 2.0 * j + .25 * sin(i * 5) * j, Z(190) + .03), 40, 2, sg); kubus((18.5 - X(302), .03, .55), ((18.5 + X(302)) / 2, -.07, Z(190) - .22), pijar('potongan sungai', '#2f93c6', 1.0), 0); lembar(lambda i, j: (X(302) + (18.5 - X(302)) * i, -.10, Z(190) + .07 - .09 * j), 2, 1, pijar('tepi sungai', '#eefcff', 2.2))
    dn, ap, kc = mat('dinding turbin', '#f3ead8', .85), mat('atap turbin', '#d2553a', .7), mat('kaca turbin', '#7fb8d8', .1, lapis=.7); xc = X(329); yb = 4.2; zb = Z(190); kubus((3.9, 2.6, 2.5), (xc, yb, zb + 1.25), dn, .04); jala('atap turbin', [(xc - 2.2, yb - 1.55, zb + 2.4), (xc + 2.2, yb - 1.55, zb + 2.4), (xc + 2.2, yb, zb + 3.45), (xc - 2.2, yb, zb + 3.45)], [(0, 1, 2, 3)], ap, halus=False).modifiers.new('t', 'SOLIDIFY').thickness = .12
    [kubus((.72, .08, .95), (xc - 1.25 + 1.25 * i, yb - 1.32, zb + 1.35), kc, .03) for i in range(3)]; [kubus((.86, .06, .10), (xc - 1.25 + 1.25 * i, yb - 1.34, zb + .84), mat('ambang', '#c9bda3', .8), .02) for i in range(3)]
    # tiang listrik
    ls = mat('besi listrik', '#7d8796', .5, logam=.3); x = X(351.5); [antara((x + s * .55, 6, zb), (x + s * .12, 6, zb + 5.6), .045, ls, seg=8) for s in (-1, 1)]; [antara((x - .55 + .085 * k, 6, zb + 1.1 * k), (x + .55 - .085 * (k + 1), 6, zb + 1.1 * (k + 1)), .03, ls, seg=8) for k in range(5)]; [antara((x - w, 6, zb + z), (x + w, 6, zb + z), .045, ls, seg=8) for z, w in ((4.4, .95), (5.2, .7))]
    # bukit, pohon, langit
    z1 = Z(183); _bukit(9.0, 26, 17, z1 - 1, 9.4, mat('bukit jauh', '#9cc9a4', .95, ragam=.3, gelap='#86b893', frek2=.5), 2, .16); _bukit(16.5, 22, 13, z1 - 1, 8.0, mat('bukit tengah', '#7fb878', .95, ragam=.4, gelap='#659f60', frek2=.7), 5, .18); _bukit(8, 18, 9.5, z1 - 1.0, 4.4, mat('bukit dekat', '#6aa956', .95, ragam=.5, gelap='#4f8a42', frek2=.9), 8, .2)
    zl = Z(30) + D * .087; _bukit(-13, 14, 9, zl - 1.4, 2.35, mat('bukit waduk', '#7fb878', .95, ragam=.4, gelap='#659f60', frek2=.7), 3); _bukit(-3.2, 15, 7.5, zl - 1.4, 2.0, mat('bukit waduk jauh', '#9cc9a4', .95, ragam=.3, gelap='#86b893', frek2=.6), 6)
    for x, y, s in ((3.4 + 9.2, 10, .95), (14.0, 12, 1.1), (15.4, 9.5, .85), (17.6, 11, 1.2), (12.9, 14, 1.2)): pohon(x, y, zb, s, '#5f9f47')
    for x, y, t in ((11.9, 13, 2.5), (16.6, 14, 2.9), (13.4, 15, 2.6)): cemara(x, y, zb, t)
    with Kumpul() as g: _perahu_layar(0, 0, .36, '#e8452f', '#ffd34a')
    induk(g.isi, (X(52), 5.4, Z(30)))
    kubus((60, .1, 40), (0, 40, 5), _air_dalam('langit bendungan', [(0, '#dcf1ff'), (.4, '#8fccfc'), (1, '#3d9bf0')], Z(200), Z(0) + 3.6, kuat=1.45), 0); _awan_pipih([(5.6, 10.4, .75), (13.6, 8.4, .95), (-8.4, 13.2, .5)], 38)
    langit([(-1, '#b9b08c'), (0, '#eef7ff'), (1, '#9cc9f2')], .75); matahari((.45, .62, -.75), 3.2, '#ffeccb', 2); kamera_datar(36, M); return dict(terang=.1)
JALAN = [(40, 222), (130, 193), (215, 164), (285, 135), (235, 106), (300, 77), (265, 48)]   # 0, 500, … 3.000 m di gambar gunung
def p8_gunung():
    """Gunung di tepi pantai berlatar penuh, 36 x 25 satuan, miring 10. Jalannya melewati (40, 222) 0 m; (130, 193) 500 m; (215, 164) 1.000 m; (285, 135) 1.500 m; (235, 106) 2.000 m; (300, 77) 2.500 m; (265, 48) 3.000 m, di antaranya lengkung Catmull-Rom lewat titik-titik itu. Kiri atas (x 15 sampai 170, y 5 sampai 158) langit polos untuk kaca pembesar."""
    M = 10; cm, sm = cos(rad(M)), sin(rad(M)); a = _acak(6); PX, PY, H, ZC = 8.6, 10.0, 16.6, 9.18 / cm
    pantai = lambda x, y: ((x + 18) * .909 - (y + 6.5) * .413)                      # jarak ke darat dari garis pantai
    def T(x, y):
        d = pantai(x, y); r = ((x - PX) ** 2 * (1 if x < PX else .46 + .40 * halus(5, 16, x - PX)) + (y - PY) ** 2 + .7) ** .5 - .45; q = math.atan2(y - PY, x - PX); s = halus(1.2, 13, d); alur = (1 - .12 * abs(sin(q * 4.5 + .35 * r)) * halus(3.5, 10, r) * halus(20, 11, r)); g = H * (1.09 * math.exp(-(r / 9.7) ** 1.06) - .055) * alur
        return s * max(0, g) + .10 * halus(-1, 2.5, d) * min(3.2, max(0, d)) + (.55 * _nn(x * .28, y * .28, 3) + .22 * _nn(x * .8, y * .8, 6)) * halus(3, 9, d) * (1 - .4 * halus(8, 2, r)) - .5 * halus(.3, -1.5, d)
    S = lambda x, y, z: (180 + 10 * x, 125 - 10 * ((z - ZC) * cm + y * sm)); lembar(lambda i, j: ((x := -19 + 38 * i), (y := -28 + 51 * j ** .95), T(x, y)), 380, 440, None).data.materials.append(m := mat('lereng', '#5f9f45', .95, benjol=.8, frek=5, jarak=.08))
    # warna lereng menurut ketinggian dan kecuraman: pasir, rumput, hutan, lalu batu di puncak
    n, l, hi, sl = _simpul(m); p = n['Principled BSDF']; g = n.new('ShaderNodeNewGeometry'); x = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'], x.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = .55; t.inputs['Detail'].default_value = 7; l.new(g.outputs['Position'], t.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; J = [(0, '#f1dcab'), (.030, '#efd7a0'), (.042, '#9ccb62'), (.12, '#86bd55'), (.30, '#5f9f45'), (.55, '#4c8a42'), (.70, '#668a51'), (.80, '#9a8f79'), (1, '#b3a793')]; e[0].color = warna(J[0][1]); e[1].position, e[1].color = 1, warna(J[-1][1])
    for q, w in J[1:-1]: k = e.new(q); k.color = warna(w)
    l.new(hi('ADD', sl(x.outputs['Z'], 0, 16.4, jenis='LINEAR'), hi('MULTIPLY', hi('SUBTRACT', t.outputs['Fac'], .5), sl(x.outputs['Z'], .6, 6, 0, .34))), r.inputs[0]); t2 = n.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value = 2.6; t2.inputs['Detail'].default_value = 6; l.new(g.outputs['Position'], t2.inputs['Vector']); c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'MULTIPLY'; l.new(sl(t2.outputs['Fac'], .40, .62, .30, 0), c.inputs[0]); l.new(r.outputs[0], c.inputs[6]); c.inputs[7].default_value = warna('#4b6a4a'); l.new(c.outputs[2], p.inputs['Base Color'])
    # laut
    jala('laut gunung', [(-40, -40, 0), (40, -40, 0), (40, 17.6, 0), (-40, 17.6, 0)], [(0, 1, 2, 3)], mat('laut gunung', '#2f9fc9', .12, lapis=.6, benjol=.35, frek=2.2, jarak=.05, ragam=.35, gelap='#1f86b8', frek2=.35), halus=False); bh = pijar('buih', '#ffffff', 2.2); L = V((.413, .909, 0))
    for d, lb in ((.05, .16), (-.65, .06), (-1.5, .05)): pipa([V((-18, -6.5, .05)) + L * t_ + V((.909, -.413, 0)) * (d + .16 * sin(t_ * 1.3 + d * 4)) for t_ in [-12 + 38 * i / 120 for i in range(121)] if ((-6.5 + .909 * t_) < 17.4)], lb * .5, bh)
    # jalan: pita yang ditempelkan ke lereng tepat di titik-titik JALAN
    def tempel(xs, ys):
        X_ = (xs - 180) / 10; s = (125 - ys) / 10; f = lambda y: (T(X_, y) - ZC) * cm + y * sm - s; y0 = -27.
        while f(y0) < 0 and y0 < 22: y0 += .05
        lo, hi_ = y0 - .05, y0
        for _ in range(30): mid = (lo + hi_) / 2; lo, hi_ = (mid, hi_) if f(mid) < 0 else (lo, mid)
        return V((X_, hi_, T(X_, hi_)))
    J2 = _lengkung(JALAN, 26); K = V((0, -cm, sm))                                     # K = arah ke kamera
    def pita(lebar, m_, naik, bagian=None, awal=0):
        v, f = [], []
        for i, (xs, ys) in enumerate(J2):
            (x0, y0), (x1, y1) = J2[max(0, i - 1)], J2[min(len(J2) - 1, i + 1)]; dx, dy = x1 - x0, y1 - y0; q = (dx * dx + dy * dy) ** .5; nx, ny = -dy / q * lebar / 2, dx / q * lebar / 2; O = tempel(xs, ys) + K * (naik + 4.6 * min(1, max(0, 1 - (i - 3) / 23)))
            v += [O + V((nx / 10, 0, 0)) + (-ny / 10) * V((0, sm, cm)), O - V((nx / 10, 0, 0)) - (-ny / 10) * V((0, sm, cm))]
        for i in range(awal, len(J2) - 1):
            if bagian is None or i % bagian[0] < bagian[1]: f.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
        return jala('jalan', v, f, m_, halus=False)
    tanpa_bayang(pita(7.4, mat('bahu jalan', '#e9d3a0', .95), .10, awal=1), pita(5.0, mat('jalan gunung', '#6b7280', .9), .16), pita(.7, mat('garis jalan', '#fff6d8', .8, pijar=.4), .20, (6, 3)))
    for (xs, ys), nk in ((JALAN[0], 3.0), (JALAN[-1], 0)): O = tempel(xs, ys) + K * nk; [tanpa_bayang(jala('ujung jalan', [O + K * q + V((e * cos(b_), 0, 0)) + V((0, sm, cm)) * e * .62 * sin(b_) for b_ in [2 * pi * i / 32 for i in range(32)]], [tuple(range(32))], w_, halus=False)) for e, q, w_ in ((.72, .08, mat('bahu jalan', '#e9d3a0', .95)), (.56, .13, mat('jalan gunung', '#6b7280', .9)))]
    P_ = V((PX, PY, T(PX, PY) - .1)); antara(P_, P_ + V((0, 0, 1.35)), .045, mat('tiang bendera', '#f4f4f0', .4)); [lembar(lambda i, j, e=e: (P_.x + .04 + .85 * i, P_.y - .10 * sin(i * 5), P_.z + .80 + .26 * e + .26 * j), 12, 2, mat('kain' + w_, w_, .8, pijar=.15)) for e, w_ in ((0, '#ffffff'), (1, '#e0242b'))]
    # pohon di lereng, dijauhkan dari jalan
    dp = lambda xs, ys: min((xs - q[0]) ** 2 + (ys - q[1]) ** 2 for q in J2) ** .5; B = {0: [], 1: [], 2: []}; k = 0
    for _ in range(4200):
        x_, y_ = a.uniform(-16, 18.5), a.uniform(-15, 16); z = T(x_, y_); d = pantai(x_, y_)
        if d < 5.2 or z > 11.2 or z < .4: continue
        xs, ys = S(x_, y_, z)
        if dp(xs, ys) < 7.5 or dp(xs, ys - 5) < 7: continue
        if a.random() < .25 + .5 * _nn(x_ * .4, y_ * .4, 9) + .25: q = a.uniform(.20, .36); B[k % 3].append((x_, y_, z + q * .7, q)); k += 1
    for i, w in enumerate(('#4e8f3f', '#64a64c', '#3f7d3b')): _butiran(B[i], mat('tajuk lereng%d' % i, w, .9, benjol=.6, frek=6), bulat=2, skala=(1, 1, 1.25))
    # pantai: kelapa, perahu, rumah kecil
    for x_, y_, t_, d_, s_ in ((-14.7, -8.6, 5.0, -.7, 1.05), (-12.2, 2.4, 3.6, -.8, .8), (-10.6, 6.2, 3.3, .6, .75), (-11.8, -12.2, 4.3, .9, 1.0)): random.seed(int(x_ * -10)); _kelapa(x_, y_, T(x_, y_), t_, d_, s_)
    with Kumpul() as g_: _perahu_layar(0, 0, .55, '#e8452f', '#ffd34a')
    induk(g_.isi, (-16.4, 5.0, .15)); dn = mat('dinding rumah desa', '#fbf1dc', .85)
    for x_, y_, w, q in ((-5.4, -9.4, '#d2553a', .1), (-2.9, -11.4, '#c8643c', -.15), (-.4, -9.2, '#d2553a', .05), (3.2, -12.0, '#3f7fae', .1), (-7.6, -12.2, '#d9803c', -.1)):
        z = T(x_, y_) - .05
        with Kumpul() as g_: kubus((1.5, 1.1, .85), (0, 0, .42), dn, .02); jala('atap desa', [(-.95, -.80, .72), (.95, -.80, .72), (.8, 0, 1.36), (-.8, 0, 1.36), (-.95, .80, .72), (.95, .80, .72)], [(0, 1, 2, 3), (3, 2, 5, 4)], mat('atap desa' + w, w, .8), halus=False); kubus((.28, .04, .5), (-.35, -.56, .27), mat('pintu desa', '#7a4c2c', .8), 0); kubus((.34, .04, .28), (.3, -.56, .45), mat('jendela desa', '#7fb8d8', .3), 0)
        induk(g_.isi, (x_, y_, z), (0, 0, q), 1.05)
    # batu di puncak, awan tipis, langit
    bt = mat('batu puncak', '#a79c88', .95, benjol=.9, frek=5, jarak=.06, ragam=.5, gelap='#7d7465'); [bola(a.uniform(.22, .5), (x_, y_, T(x_, y_) + .05), bt, (1.2, 1, .8), 20, goyang=.35) for x_, y_ in [(PX + a.uniform(-2.2, 2.2), PY - a.uniform(.4, 3)) for _ in range(26)] if dp(*S(x_, y_, T(x_, y_))) > 6]
    kubus((80, .1, 60), (0, 44, 0), _air_dalam('langit gunung', [(0, '#d3ecff'), (.35, '#86c9fc'), (1, '#2f8ff0')], -3, 16, kuat=1.4), 0); _awan_pipih([(15.4, 7.6, .62), (3.4, 9.0, .62)], 42)
    langit([(-1, '#b9b08c'), (0, '#eef7ff'), (1, '#9cc9f2')], .7); matahari((.55, .55, -.63), 3.6, '#ffeccb', 1.5); kamera_datar(36, M, (0, 0, ZC)); return dict(terang=.1)
def _selang(P, r, t, m, seg=72):
    """Pipa kaca berongga di bidang y = 0 sepanjang titik P = [(x, z)]: jari-jari dalam r, dinding t ke arah luar, kedua mulutnya berbibir bulat."""
    P = [V((x, 0, z)) for x, z in P]; n = len(P); A = [(P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized() for i in range(n)]; Q = [pi * i / 8 for i in range(1, 8)]
    L = [(i, r + t, 0) for i in range(n)] + [(n - 1, r + t / 2 + t / 2 * cos(q), t / 2 * sin(q)) for q in Q] + [(i, r, 0) for i in reversed(range(n))] + [(0, r + t / 2 - t / 2 * cos(q), -t / 2 * sin(q)) for q in Q]; v = []
    for i, j, g in L: a = A[i]; u = V((-a.z, 0, a.x)); v += [P[i] + a * g + (u * cos(2 * pi * k / seg) + V((0, 1, 0)) * sin(2 * pi * k / seg)) * j for k in range(seg)]
    N = len(L); bm = bmesh.new(); W = [bm.verts.new(x) for x in v]; [bm.faces.new((W[a * seg + k], W[a * seg + (k + 1) % seg], W[((a + 1) % N) * seg + (k + 1) % seg], W[((a + 1) % N) * seg + k])) for a in range(N) for k in range(seg)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return dari_bm('selang kaca', bm, m, (0, 0, 0), (0, 0, 0), True, 0)
def _satukan(daftar):
    """Menyatukan benda padat yang bertumpuk; tepi pertemuannya tetap tajam (lebur() membuatnya bulat)."""
    o, *L = daftar
    for k in L: b = o.modifiers.new('g', 'BOOLEAN'); b.operation = 'UNION'; b.object = k; b.solver = 'EXACT'
    _pakai_pengubah(o); [bpy.data.objects.remove(k, do_unlink=True) for k in L]; return o
def _busur(cx, cz, r, a0, a1, n=20): return [(cx + r * cos(rad(a0 + (a1 - a0) * i / n)), cz + r * sin(rad(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def p8_bejana():
    """Bejana berhubungan dari kaca, 36 x 24 satuan, miring 0, tanpa penyangga. Bentuk dalamnya (satuan SVG): pipa dasar x 50 sampai 310, y 196 sampai 214, ujungnya setengah lingkaran (rx 9); tabung A x 62 sampai 78; B x 110 sampai 170; C miring, dasarnya x 205 sampai 221 di y 196, mulutnya x 235 sampai 251 di y 40; D berleher x 282 sampai 298 dengan perut elips berpusat (290, 118), rx 26, ry 40. Semua mulut di y = 40. Dindingnya 3 satuan ke arah luar. Sambungannya dilebur membulat, karena sambungan yang tajam membiaskan bintik hitam."""
    X, Z = _skala(360, 240); G = _kc()
    def tabung(x, r, d, y0, y1, geser=0, bibir=False):                               # tabung tegak berpenampang lonjong sisi lurus: setengah lebar r, setengah dalam d, dari y0 (bawah) ke y1 (atas); geser = kemiringannya
        R, h = d / 10, (y0 - y1) / 10; o = bubut([(0, 0), (R, 0)] + ([(R, h - .44), (R + .06, h - .40), (R + .13, h - .33), (R + .15, h - .20), (R + .13, h - .07), (R + .05, h)] if bibir else [(R, h)]) + [(0, h)], G, (0, 0, 0), seg=160)
        for v in o.data.vertices: a, b, c = v.co; v.co = V((X(x) + a + (0 if abs(a) < 1e-5 else math.copysign((r - d) / 10, a)) + geser * (196 - y0 + c * 10) / 10, b, Z(y0) + c))
        return o
    def isi(t):
        k = bubut([(0, 0)] + [((9 + t) / 10 * sin(a), (9 + t) / 10 * (1 - cos(a))) for a in [pi / 2 * i / 16 for i in range(1, 17)]] + [((9 + t) / 10 * cos(a), (26 + 2 * t / 10) - (9 + t) / 10 * (1 - sin(a))) for a in [pi / 2 * i / 16 for i in range(16)]] + [(0, 26 + 2 * t / 10)], G, (X(50 - t), 0, Z(205)), seg=128, rot=(0, pi / 2, 0)); u = 40 if t else 20
        return lebur([k, *[tabung(x, r + t, d + t, 205, u, g, t > 0) for x, r, d, g in ((70, 8, 8, 0), (140, 30, 8.4, 0), (213, 8, 8, 30 / 156), (290, 8, 8, 0))], bola(1, (X(290), 0, Z(118)), G, ((26 + t) / 10, (17 + t) / 10, (40 + t) / 10), 128)], G, .08, 70)
    o = lubangi(isi(3), [isi(0)]); o.data.set_sharp_from_angle(angle=rad(32)); tanpa_bayang(o); _lab(); kamera_datar(36, 0); return dict(tembus=True)
def p8_pipa_u():
    """Pipa U dari kaca di atas alas kayu, 36 x 24 satuan, miring 0. Garis tengah pipanya: M121 20 V178 A24 24 0 0 0 145 202 H215 A24 24 0 0 0 239 178 V20, garis tengah dalamnya 22: kaki kiri x 110 sampai 132, kaki kanan x 228 sampai 250, bagian bawah y 191 sampai 213. Alas y 222 sampai 236. Dua klem besi di x 145 sampai 155 dan 205 sampai 215 menutupi pipa bawahnya."""
    X, Z = _skala(360, 240); x0, x1, zb = X(121), X(239), Z(202); R = 2.4; z0, z1 = Z(20), zb + R
    tanpa_bayang(_selang([(x0, z0 + (z1 - z0) * i / 12) for i in range(12)] + _busur(x0 + R, z1, R, 180, 270, 24) + _busur(x1 - R, z1, R, 270, 360, 24) + [(x1, z1 + (z0 - z1) * i / 12) for i in range(1, 13)], 1.1, .3, _kc()))
    k = kayu('alas pipa', '#c98f55', '#94602f', .8, 'X', .5, .3); kubus((21.6, 8, 1.4), (0, 0, Z(229)), k, .22); b, h = _besi('#aeb6c4', .28), mat('ganjal pipa', '#24304f', .55, lapis=.3)
    for x in (X(150), X(210)):
        kubus((2.0, 3.4, 1.15), (x, 0, Z(216.8)), h, .12); bubut([(1.42, -.5), (1.56, -.5), (1.56, .5), (1.42, .5), (1.42, -.5)], b, (x, 0, zb), rot=(0, pi / 2, 0), seg=64)
    for x in (X(88), X(272)): silinder(.62, .32, (x, 0, Z(239)), mat('kaki karet', '#2b3346', .7), .06)
    _lab(); kamera_datar(36, 0); return dict(tembus=True)
def p8_suntikan():
    """Suntikan mendatar, dua baris @ 36 x 13 satuan, miring 0, 2,5 satuan SVG = 1 mL. Baris 1: tabung bening, rongganya mulai x = 40 (0 mL) sampai x = 190 (60 mL), y 41 sampai 89; tabungnya berlanjut sampai bibir jari di x = 208; tutup karet biru x 10 sampai 36; garis skala tiap 5 mL di sisi bawahnya (y 74 sampai 87). Baris 2 (tambah 130 ke y): penghisap, muka karetnya x = 40, karetnya sampai x = 52, batang bersilang, pelat jempol x 195 sampai 203, tingginya y 39 sampai 91."""
    X, Z = _skala(360, 260); z = Z(65); mendatar = (0, pi / 2, 0); p = kaca('plastik suntik', '#f4fbff', 0, 1.44)
    I = [(0, 4.0), (2.28, 4.0), (2.4, 4.12), (2.4, 20.8)]; L = [(2.68, 20.4), (3.5, 20.36), (3.62, 20.5), (3.62, 20.72), (3.5, 20.86), (2.5, 20.86)]; tanpa_bayang(bubut([(0, 1.7), (.42, 1.7), (.5, 3.3), (.9, 3.62), (2.4, 3.68), (2.62, 3.8), (2.68, 3.96)] + L + I[::-1], p, (X(0), 0, z), rot=mendatar, seg=144, sudut=50))
    bubut([(0, 1.05), (.52, 1.05), (.66, 1.16), (.72, 1.36), (.72, 3.2), (.86, 3.26), (.86, 3.52), (.8, 3.58), (0, 3.58)], mat('tutup suntik', '#2f7fe0', .45, lapis=.4), (X(0), 0, z), rot=mendatar, seg=64); [kubus((1.55, .08, .09), (X(0) + 2.2, -.73 * cos(a), z + .73 * sin(a)), mat('alur tutup', '#1f62bd', .5), .02, (a, 0, 0)) for a in (-.9, -.45, 0, .45, .9)]
    t = mat('garis skala', '#2468e8', .6, pijar=.45)
    for i in range(13):
        a, b = (rad(-23 if i % 2 == 0 else -38), rad(-66)); w = .08 if i % 2 == 0 else .06; R = 2.70; n = 10
        tanpa_bayang(jala('garis', [(X(40 + 12.5 * i) + s, -R * cos(q), z + R * sin(q)) for q in [a + (b - a) * j / n for j in range(n + 1)] for s in (-w, w)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], t))
    z = Z(195); g = mat('karet penghisap', '#2c323d', .55, lapis=.25); bubut([(0, 4.0), (2.2, 4.0), (2.36, 4.08), (2.38, 4.2), (2.38, 4.36), (2.12, 4.46), (2.12, 4.62), (2.38, 4.72), (2.38, 5.02), (2.3, 5.2), (0, 5.2)], g, (X(0), 0, z), rot=mendatar, seg=96, sudut=50)
    q = mat('plastik penghisap', '#cbd8eb', .38, lapis=.4, sss=.15); silinder(2.15, .3, (X(52), 0, z), q, .06, mendatar); kubus((14.1, .34, 2.9), (X(125.5), 0, z), q, .08); kubus((14.1, 2.9, .34), (X(125.5), 0, z), q, .08); silinder(1.75, .26, (X(178), 0, z), q, .06, mendatar); silinder(2.62, .8, (X(195), 0, z), q, .22, mendatar); [bubut([(r - .06, 0), (r, .05), (r + .06, 0)], q, (X(203), 0, z), rot=mendatar) for r in (1.0, 1.6, 2.1)]
    _lab(); kamera_datar(36, 0); return dict(tembus=True)
def p8_gelas_balik():
    """Gelas terbalik berisi air yang ditahan selembar karton, 36 x 22 satuan, miring 0, 1 cm = 8 satuan SVG. Airnya y 40 (dasar gelas) sampai 136 (mulut), lebar dalamnya x 145 sampai 215 di mulut dan x 150 sampai 210 di dasar; karton x 136 sampai 224, y 136 sampai 139; penjepit di y 0 sampai 62. Di bawah y = 142 dan di kanan kirinya kosong."""
    X, Z = _skala(360, 220); zm, zd = Z(136), Z(40); r = lambda z: 3.5 - .5 * (z - zm) / (zd - zm); t = .24
    P = [(r(zm) + .02, zm + .01), (r(zm) + t * .6, zm - .0), (r(zm) + t, zm + .1), (r(zd) + t, zd + .28), (r(zd) + t - .1, zd + .42), (r(zd) + t - .28, zd + .48), (0, zd + .48), (0, zd), (r(zd) - .12, zd), (r(zd), zd - .12), (r(zm) + .02, zm + .01)]; tanpa_bayang(bubut(P, _kc(), (0, 0, 0), seg=144, sudut=50))
    tanpa_bayang(bubut([(0, zm + .02), (r(zm) - .03, zm + .02), (r(zd) - .03, zd - .14), (r(zd) - .15, zd - .02), (0, zd - .02)], _air_padat8('#58b4ee', .55), seg=144)); kubus((8.8, 8.8, .3), (0, 0, Z(137.5)), mat('karton', '#f0a63c', .75, benjol=.2, frek=20), .06)
    b, h, g = _besi('#a9b1bf', .28), mat('badan penjepit', '#2b3a5e', .5, lapis=.4), mat('karet penjepit', '#e8582f', .7); antara((0, 0, Z(-4)), (0, 0, Z(22)), .36, b); kubus((8.6, 1.9, 1.05), (0, 0, Z(25.4)), h, .22); silinder(.62, .5, (0, -1.0, Z(25.4)), b, .08, (pi / 2, 0, 0)); kubus((.72, .1, .14), (0, -1.52, Z(25.4)), h, .03)
    for s in (-1, 1): kubus((.62, 1.7, 3.9), (s * 3.98, 0, Z(42)), h, .2); kubus((.42, 1.9, 1.9), (s * 3.5, 0, Z(52)), g, .14)
    _lab(); kamera_datar(36, 0); return dict(tembus=True)
def _air_padat8(w='#5db4ea', alfa=.5, nama='air dalam gelas'): return mat(nama + w, w, .06, lapis=1, alfa=alfa)
def _iris(o, m, y=.0017):
    """Membuang bagian depan benda dari bidang y; muka potongannya berbahan m. y tidak tepat 0, karena titik jala yang jatuh di bidangnya membuat mukanya tidak tertutup."""
    o = belah(o, (0, y, 0), (0, -1, 0), m); o.data.set_sharp_from_angle(angle=rad(35)); return o
def _separuh(P, m, mp, pos, rot=(0, 0, 0), seg=48):
    """Benda putar yang tinggal separuh belakangnya; muka potongannya berbahan mp."""
    o = bubut(P, m, pos, 0, pi, seg, rot); o.data.materials.append(mp)
    for f in o.data.polygons:
        if all(abs(o.data.vertices[i].co.y) < 1e-5 for i in f.vertices): f.material_index = 1; f.use_smooth = False
    return o
def _pantul(u, pos, w, kuat=0):
    """Kartu yang hanya terlihat di pantulan, supaya logam punya terang dan gelap."""
    o = kubus(u, pos, pijar('kartu' + w, w, kuat) if kuat else mat('kartu' + w, w, .9), 0); o.visible_camera = o.visible_shadow = o.visible_diffuse = o.visible_transmission = False
def _mur(x, y, z, r, m, tebal=.28, rot=0):
    """Kepala baut segi enam menghadap kamera."""
    silinder(r * 1.45, .10, (x, y, z), mat('ring baut', '#8c97a8', .35, logam=.9), .03, (pi / 2, 0, 0)); bubut([(0, 0), (r, 0), (r, tebal - .07), (r * .84, tebal), (0, tebal)], m, (x, y - .08, z), rot=(pi / 2, rot, 0), seg=6, sudut=20)
def p8_dongkrak():
    """Bagian dongkrak hidrolik, 36 x 24 satuan, miring 0. Baris 1: badan baja x 30 sampai 330, y 5 sampai 120, bautnya di (42, 17), (42, 108), (125, 17), (125, 110), (320, 17), (320, 108); bagian lain polos, tempat kode menggambar rongganya. Baris 2: kepala penghisap x 10 sampai 110, y 130 sampai 146; pelat x 10 sampai 110, y 160 sampai 168; batang x 130 sampai 150, y 130 sampai 210; mobil x 190 sampai 290, y 194 sampai 240, rodanya di tepi bawah."""
    X, Z = _skala(360, 240); bd = mat('badan dongkrak', '#8da3c4', .40, logam=.30, lapis=.4, benjol=.22, frek=30, jarak=.015); b = _besi('#cfd6e1', .22)
    kubus((30, 6, 11.5), (0, 3, Z(62.5)), bd, .55, seg=6); [_mur(X(x), -.02, Z(y), .42, b, rot=q) for x, y, q in ((42, 17, .2), (42, 108, .5), (125, 17, .9), (125, 110, .1), (320, 17, .4), (320, 108, .7))]
    g = mat('karet dongkrak', '#272d39', .5, lapis=.3); bubut(tab(5, 1.6, .16), b, (X(60), 0, Z(146)), seg=128); [silinder(5.02, .2, (X(60), 0, Z(146) + h), g, .06, seg=128) for h in (.42, .98)]
    bubut(tab(5, .8, .16), _besi('#9fabbf', .3), (X(60), 0, Z(168)), seg=128); bubut(tab(1, 8, .1), b, (X(140), 0, Z(210)), seg=96); mobil(X(240), Z(240) + .06, '#e0332a', 2.6)
    for o in list(kol.objects): o.visible_glossy = False
    [_pantul((.1, 90, 90), (x, -20, 0), '#66738c') for x in (-46, 46)]; _pantul((9, .1, 70), (-26, -40, 0), '#ffffff', 3.2)
    _terang(2.6); lampu((-10, -18, 14), 1500, 7, '#ffffff', (0, 0, 0)); kamera_datar(36, 0); return dict(tembus=True)
def p8_rem():
    """Rem cakram motor yang dibelah, 36 x 20 satuan, miring 6, minyaknya sudah berisi. Setang dan tuas di kiri atas (poros tuas (92, 62), ujungnya (8, 52)); tabung utama x 94 sampai 160, y 35 sampai 64, penghisap kecil x 100 sampai 113 setinggi y 43 sampai 55; selang M166 49 H187 A30 30 0 0 1 217 79 V90; kaliper x 200 sampai 320, y 92 sampai 176; dua penghisap besar x 222 sampai 240 dan 280 sampai 298, y 118 sampai 162; kampas x 243 sampai 257 dan 263 sampai 277; cakram terlihat dari tepinya di x = 260, y 113 sampai 200."""
    M = 6; X, Z = _skala(360, 200, M); bd, pt = mat('badan rem', '#41506f', .38, lapis=.6), mat('potongan rem', '#97a9cb', .62); bj, bp = _besi('#cdd4df', .22), mat('potongan baja', '#e4e9f1', .4, logam=.25); kr, kp = mat('karet rem', '#232937', .6, lapis=.25), mat('potongan karet', '#56627c', .7); my = mat('minyak rem', '#ffbf00', .4, pijar=.18); D = (0, pi / 2, 0)
    tb = lambda x0, x1, y, r, m: silinder(r, (x1 - x0) / 10, (X(x0), 0, Z(y)), m, .015, D, 128)
    tg = lambda x, y0, y1, r, m: silinder(r, Z(y0) - Z(y1), (X(x), 0, Z(y1)), m, .01, seg=64)
    urut = iter(range(99)); minyak = lambda o: _iris(o, my, .03 + .004 * next(urut))                # dalamnya berbeda sedikit supaya bagian yang bertumpuk tidak berkedip
    # setang, gagang, tuas
    pipa([(X(x), .9, Z(y, .9)) for x, y in ((58, 22), (100, 22), (138, 22), (158, 17), (172, 5), (180, -8))], .5, bj); P = [(0, 0), (.8, 0), (.95, .12), (.95, .42), (.8, .5)]; n = 15
    for i in range(n): h = .62 + i * .4; P += [(.74, h), (.84, h + .06), (.84, h + .26), (.74, h + .32)]
    P += [(.74, 6.6), (.92, 6.64), (.92, 6.86), (0, 6.86)]; bubut(P, mat('gagang karet', '#38425a', .7, lapis=.2), (X(3), .9, Z(22, .9)), rot=D, seg=64, sudut=50)
    kubus((1.7, 2.2, 2.4), (X(128), .9, Z(30, .9)), bd, .2); bubut([(.5, 0), (.92, 0), (.92, 1.7), (.5, 1.7), (.5, 0)], bd, (X(119.5), .9, Z(22, .9)), rot=D, seg=48)
    kubus((1.5, 1.2, 1.5), (X(95), .6, Z(61, .6)), bd, .25); pipa([(X(x), -.55, Z(y, -.55)) for x, y in ((92, 62), (80, 67), (62, 68.5), (40, 65), (22, 58), (9, 52))], .38, bj, ujung=lambda t: 1.15 - .35 * t); bola(.5, (X(8), -.55, Z(51.6, -.55)), bj)
    kapsul((X(92), -.55, Z(62, -.55)), (X(88.6), -.3, Z(49, -.3)), .34, bj, .28); _mur(X(92), -.92, Z(62, -.92), .34, _besi('#9aa5b7', .3), .2, .3)
    # tabung utama
    o = lubangi(_iris(kubus((6.6, 3.2, 2.9), (X(127), 0, Z(49)), bd, .3), pt), [_satukan([tb(86, 148, 49, .62, pt), tb(146, 166, 49, .26, pt)])], mat('rongga rem', '#8492ad', .5)); o.data.set_sharp_from_angle(angle=rad(35))
    _iris(tb(100, 113, 49, .59, bj), bp); [_iris(tb(a, a + 2, 49, .625, kr), kp, -.004) for a in (102.5, 108.5)]; antara((X(88.6), 0, Z(49)), (X(101), 0, Z(49)), .16, bj); minyak(tb(113, 148, 49, .61, my)); minyak(tb(147, 168, 49, .25, my))
    # selang
    J = [(X(164), Z(49)), (X(175), Z(49))] + _busur(X(187), Z(79), 3.0, 90, 0, 28) + [(X(217), Z(84)), (X(217), Z(93))]; _iris(_selang(J, .26, .24, kr), kp); minyak(_selang(J, .001, .249, my)); mr = _besi('#aab4c4', .3)
    _separuh([(.27, 0), (.56, 0), (.56, .75), (.27, .75)], mr, bp, (X(159.6), 0, Z(49)), D); _separuh([(.27, 0), (.58, 0), (.58, .8), (.27, .8)], mr, bp, (X(217), 0, Z(92.4)))
    # kaliper, penghisap, kampas, cakram
    zt = (Z(92) + Z(176)) / 2; o = _iris(kubus((12.0, 5.6, Z(92) - Z(176)), (X(260), 0, zt), bd, .6, seg=6), pt); R = mat('rongga rem', '#8492ad', .5)
    o = lubangi(o, [_satukan([kubus((4.0, 8, 9), (X(260), 0, Z(110) - 4.5), R, .12), tb(208, 242, 140, 2.2, R), tb(278, 312, 140, 2.2, R), tb(214.6, 305.4, 101, .26, R), tg(217, 88, 122, .26, R), tg(303, 99, 122, .26, R)])], R); o.data.set_sharp_from_angle(angle=rad(35))
    for s in (-1, 1):
        q = lambda a, b: (260 + s * a, 260 + s * b) if s > 0 else (260 - b, 260 - a)
        _iris(tb(*q(20, 38), 140, 2.17, bj), bp); [_iris(tb(*q(a, a + 3), 140, 2.27, kr), kp, -.004) for a in (26, 32)]; minyak(tb(*q(38, 51.7), 140, 2.185, my))
        _iris(kubus((.3, 4.6, 4.9), (X(260 + s * 18.5), 0, Z(140)), bj, .04), bp); _iris(kubus((1.4, 4.4, 4.7), (X(260 + s * 10), 0, Z(140)), mat('kampas', '#70402a', .9, benjol=.5, frek=18), .06), mat('potongan kampas', '#a35d3b', .85, benjol=.3, frek=22, ragam=.4, gelap='#7f452c'))
    minyak(tb(214.8, 305.2, 101, .25, my)); minyak(tg(217, 88, 122, .25, my)); minyak(tg(303, 99, 122, .25, my))
    _iris(silinder(Z(113) - Z(190), .6, (X(257), 0, Z(190)), bj, .05, D, 160), mat('potongan cakram', '#5d6c8a', .45, logam=.3), -.012); _iris(tb(246, 274, 190, 1.0, mr), mat('potongan poros', '#3f4c69', .5, logam=.3))
    _terang(2.6); lampu((-10, -18, 14), 1500, 7, '#ffffff', (0, 0, 0)); kamera_datar(36, M); return dict(tembus=True)
def p8_gelas_pancur():
    """Perabot percobaan Archimedes, 36 x 31 satuan, miring 4, 1 cm = 10 satuan SVG. Tiang x = 30; wajah neraca polos berpusat di (110, 36), jari-jari 26 di dalam gelang berjari-jari 30, talinya mulai di y = 70; gelas berpancuran: dinding dalam x 60 sampai 160, permukaan cairan y = 180, dasar y = 292, bibir y = 164; pancurannya dari (160, 176) ke (222, 189); gelas penampung: dinding dalam x 210 sampai 281, bibir y = 195, dasar y = 283; layar timbangan kosong x 225 sampai 266, y 290 sampai 302. Meja mulai di y = 302. Daerah x 200 sampai 350, y 12 sampai 150 kosong."""
    M = 4; X, Z = _skala(360, 310, M); G = _kc(); zm = Z(302); kd = kayu('meja celup', '#c8935c', '#97663a', .7, 'X', .5, .3)
    kubus((35.6, 9.5, 1.6), (0, .6, zm - .8), kd, .18); b, h = _besi('#aeb7c6', .26), mat('klem celup', '#26345a', .45, lapis=.5)
    # tiang, lengan, neraca
    kubus((5.0, 6.0, .55), (X(31), .6, zm + .27), h, .2); antara((X(30), .6, zm + .4), (X(30), .6, Z(7, .6)), .34, b); bola(.42, (X(30), .6, Z(7, .6)), h); antara((X(24), .6, Z(36, .6)), (X(100), .6, Z(36, .6)), .26, b); kubus((1.5, 1.4, 1.5), (X(30), .6, Z(36, .6)), h, .22); silinder(.34, .5, (X(30), -.1, Z(36, .1)), b, .08, (pi / 2, 0, 0))
    x, z = X(110), Z(36, -.4); T = (pi / 2, 0, 0); bubut([(0, 0), (2.9, 0), (3.0, .1), (3.0, .75), (2.86, .9), (2.66, .9), (2.6, .78), (2.6, .7), (0, .7)], mat('gelang neraca', '#d23a2c', .28, lapis=.8), (x, .3, z), rot=T, seg=128); silinder(2.62, .06, (x, -.40, z), mat('wajah neraca', '#fffdf6', .6, pijar=.55), .01, T, 128)
    antara((x, -.1, z - 2.9), (x, -.1, z - 3.18), .17, b); pipa([(x + .15 * cos(a), -.1, z - 3.32 + .15 * sin(a)) for a in [2 * pi * i / 16 for i in range(16)]], .055, b, siklik=True)
    # gelas berpancuran di atas ganjal kayu
    kubus((11.6, 8.6, .5), (X(110), .2, Z(299.6)), kayu('ganjal celup', '#a9713f', '#7c4f2a', .7, 'X', .5, .3), .12); zg, zc = Z(297), Z(164)
    pc = lambda r, x0, x1, m: antara((X(x0), 0, Z(176 + (x0 - 160) * 13 / 62)), (X(x1), 0, Z(176 + (x1 - 160) * 13 / 62)), r, m, seg=64, tumpul=.05)
    luar = _satukan([silinder(5.28, zc - zg, (X(110), 0, zg), G, .16, seg=192), pc(.56, 150, 222, G)]); dalam = _satukan([silinder(5.0, 16, (X(110), 0, Z(292)), G, .35, seg=192), pc(.40, 140, 226, G)]); o = lubangi(luar, [dalam]); o.data.set_sharp_from_angle(angle=rad(32)); tanpa_bayang(o)
    # gelas penampung di atas timbangan
    zb = Z(285); w = mat('badan timbangan', '#eef2f8', .4, lapis=.5); kubus((8.8, 5.4, zb - zm - .42), (X(245.5), -.3, (zb + zm) / 2 - .16), w, .28); kubus((8.0, 4.6, .3), (X(245.5), 0, zb - .18), _besi('#c3cbd8', .3), .08); kubus((4.1, .12, 1.12), (X(245.5), -3.0, Z(296, -3.0)), mat('layar timbangan', '#1c2a3f', .25, lapis=.8), .06); [silinder(.24, .1, (X(x_), -3.0, Z(296, -3.0)), mat('tombol timbangan%d' % i, w_, .45, lapis=.4), .03, T) for i, (x_, w_) in enumerate(((274, '#e8582f'), (282, '#3a7bd8')))]
    tanpa_bayang(wadah(3.55 + .22, Z(195) - zb, .22, G, (X(245.5), 0, zb), .2, .3, seg=160))
    _lab(); kamera_datar(36, M); return dict(tembus=True)
def _pasang(o, x0, x1, z0, z1):
    """Menarik jala o supaya pas di dalam kotak x0 sampai x1, z0 sampai z1."""
    bpy.context.view_layer.update(); A = [o.matrix_world @ v.co for v in o.data.vertices]; a, b, c, d = min(p.x for p in A), max(p.x for p in A), min(p.z for p in A), max(p.z for p in A); I = o.matrix_world.inverted()
    for v, p in zip(o.data.vertices, A): v.co = I @ V((x0 + (p.x - a) * (x1 - x0) / (b - a), p.y, z0 + (p.z - c) * (z1 - z0) / (d - c)))
    return o
def p8_benda_celup():
    """Tiga kotak @ 10 x 10 satuan (100 x 100 satuan SVG), miring 0: bola besi, bola aluminium (keduanya berpusat di (50, 55), garis tengah 58, jadi y 26 sampai 84), batu sungai (x 10 sampai 90, y 15 sampai 90). Puncak lubang kaitnya: bola y = 15, batu y = 4."""
    X, Z = _skala(300, 100); k = _besi('#c9d0db', .25)
    def kait(x, y): pipa([(X(x) + .34 * sin(a), 0, Z(y) + .62 - .34 * cos(a)) for a in [2 * pi * i / 24 for i in range(24)]], .105, k, siklik=True); silinder(.26, .3, (X(x), 0, Z(y) - .14), k, .05)
    bola(2.9, (X(50), 0, Z(55)), mat('besi celup', '#4a4f5a', .40, logam=.65, lapis=.12, benjol=.3, frek=9, jarak=.03, ragam=.3, gelap='#6b4a3a', frek2=.9), seg=128); bola(2.9, (X(150), 0, Z(55)), mat('aluminium celup', '#e9edf3', .24, logam=1, benjol=.05, frek=40, jarak=.004), seg=128); kait(50, 26); kait(150, 26)
    o = bola(4, (X(250), 0, 0), mat('batu celup', '#9a9ca3', .78, benjol=.35, frek=8, jarak=.05, ragam=.4, gelap='#7f838d', frek2=1.6), (1, .8, .92), 128, (.3, .5, .2), .15, .85); _pasang(o, X(210), X(290), Z(90), Z(15)); kait(250, 16)
    for o in list(kol.objects): o.visible_glossy = False
    _pantul((300, 300, .1), (0, 0, -9), '#8791a6')
    _terang(2.6); kamera_datar(30, 0); return dict(tembus=True)
def _warna_titik(nama, kasar=.5, logam=0, lapis=0, sss=0, benjol=0, frek=12, jarak=.02):
    """Bahan yang warnanya dibaca dari atribut 'w' di setiap titik jala, jadi batas dua warnanya halus."""
    m = mat(nama, '#ffffff', kasar, logam, lapis, sss, benjol=benjol, frek=frek, jarak=jarak); n = m.node_tree.nodes; a = n.new('ShaderNodeAttribute'); a.attribute_name = 'w'; m.node_tree.links.new(a.outputs['Color'], n['Principled BSDF'].inputs['Base Color']); return m
def _cat(o, fn):
    """Mengisi atribut 'w': fn(titik) memberi warna '#rrggbb' atau daftar [(warna, bobot), …] yang ditumpuk berurutan."""
    C = {}; w = lambda h: C.setdefault(h, warna(h)); a = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT')
    for v, q in zip(o.data.vertices, a.data):
        k = fn(v.co)
        if isinstance(k, str): q.color = w(k); continue
        r = w(k[0][0])
        for h, t in k[1:]:
            if t > 0: r = tuple(i + (j - i) * min(1, t) for i, j in zip(r, w(h)))
        q.color = r
    return o
def _kilau(P, y, kuat):
    """Pantulan jendela di muka kaca: bidang (x, z) yang putihnya memudar; kuat = pekatnya di setiap titik sudut."""
    m = mat('kilau', '#ffffff', 1, pijar=1); n = m.node_tree.nodes; a = n.new('ShaderNodeAttribute'); a.attribute_name = 'w'; m.node_tree.links.new(a.outputs['Fac'], n['Principled BSDF'].inputs['Alpha'])
    o = jala('kilau', [(x, y, z) for x, z in P], [tuple(range(len(P)))], m, halus=False); c = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT'); [setattr(q, 'color', (k, k, k, 1)) for q, k in zip(c.data, kuat)]; tanpa_bayang(o); return o
def p8_akuarium():
    """Akuarium kaca kosong di atas meja kayu, 36 x 24 satuan, miring 0. Dinding dalam x 14 sampai 274, bibir y = 50, dasar y = 212, bingkai biru tua di y 47 sampai 52 dan 212 sampai 216; meja x 2 sampai 286, y 216 sampai 240. x > 286 kosong. Pantulan jendela yang tipis ada di x 24 sampai 78."""
    X, Z = _skala(360, 240); G = _kc(); zd, zb, xm = Z(212), Z(50), X(144); o = lubangi(kubus((26.5, 11, zb - zd + .3), (xm, 0, (zb + zd - .3) / 2), G, .05), [kubus((26.0, 10.5, 20), (xm, 0, zd + 10), G, .06)]); o.data.set_sharp_from_angle(angle=rad(30)); tanpa_bayang(o)
    b = mat('bingkai akuarium', '#2c4f8c', .4, lapis=.5)
    for z, t in ((Z(49.6), .52), (Z(214.0), .40)):
        for y in (-5.55, 5.55): kubus((26.9, .22, t), (xm, y, z), b, .08)
        for x in (-13.36, 13.36): kubus((.22, 11.2, t), (xm + x, 0, z), b, .08)
    for x0, x1, k in ((44, 62, .30), (68, 74, .22)): _kilau([(X(x0 - 20), Z(204)), (X(x1 - 20), Z(204)), (X(x1), Z(56)), (X(x0), Z(56))], -5.56, (0, 0, k, k))
    kubus((28.4, 14, 2.4), (xm, 0, Z(228)), kayu('meja akuarium', '#c8935c', '#93622f', .6, 'X', .5, .3), .16); _lab(); kamera_datar(36, 0); return dict(tembus=True)
def _lempung(w='#43b562'): return mat('plastisin' + w, w, .58, lapis=.12, sss=.12, benjol=.35, frek=5, jarak=.05)
def _kelereng(x, z, r, w, a, b, putar=0):
    """Kelereng kaca bergaris pusar: warna dasar w, pita a dan b yang memuntir."""
    R = Euler((.5, .35, putar)).to_matrix()
    def f(p):
        q = R @ (p / r); u = math.atan2(q.y, q.x) + 1.9 * q.z + .35 * sin(3 * q.z); c = lambda t0, l: halus(l + .10, l, abs((u - t0 + pi) % (2 * pi) - pi)) * halus(.98, .86, abs(q.z))
        return [(w, 1), (campur(w, '#000000', .45), .75 * halus(-.2, -1, p.z / r)), (a, c(0, .34)), (b, c(.72, .15)), (a, c(3.3, .30)), (b, c(4.0, .13))]
    return _cat(bola(r, (x, 0, z), _warna_titik('kelereng' + w, .03, lapis=1, sss=.1), seg=128), f)
def p8_plastisin():
    """Dua baris @ enam kotak 17 x 8 satuan (170 x 80 satuan SVG), miring 8, pusat kotak x = 85, semuanya duduk di tepi bawah kotaknya (y = 80; baris 2 y = 160).
    Baris 1, benda utuh: 1 bola garis tengah 62; 2 lempeng lebar 118 tebal 12; 3 piring lebar 120 tinggi 29; 4 mangkuk lebar 126 tinggi 43; 5 perahu lebar 156 tinggi 55, haluannya di kanan; 6 kelereng biru garis tengah 30.
    Baris 2, benda yang sama dibelah di tengahnya (muka potongannya hijau muda), supaya ruang kosong dan kelereng di dalamnya terlihat; kotak 6 kelereng jingga. Lantai dalamnya 6 di atas tepi bawah (y = 74); bibir terendahnya 29, 43, dan 43,5 di atas tepi bawah (piring, mangkuk, perahu)."""
    M = 8; X, Z = _skala(1020, 160, M); m, mp = _lempung(), mat('potongan plastisin', '#9be3a4', .7, sss=.1, benjol=.25, frek=6, jarak=.04); c = [X(85 + 170 * i) for i in range(6)]; dsr = lambda r, y=80: Z(y, -r)                                 # tinggi alas yang tepi depannya (jari-jari r) menyentuh tepi bawah kotak
    ry = lambda o, a=.10, f=.55: [setattr(v, 'co', v.co + v.co.normalized() * a * _nn(v.co.x * f + o.location.x, v.co.y * f, v.co.z * f)) for v in o.data.vertices]
    def dua(o, i, l, r, t):                                                          # memasang benda utuh di baris 1 dan belahannya di baris 2; l = setengah lebar, r = jari-jari alas, t = tinggi
        k = bpy.data.objects.new(o.name, o.data.copy()); kol.objects.link(k); z = dsr(r); _pasang(o, c[i] - l, c[i] + l, z, z + t); z = dsr(0, 160); _pasang(k, c[i] - l, c[i] + l, z, z + t); belah(k, (0, .031, 0), (0, -1, 0), mp).data.set_sharp_from_angle(angle=rad(50))
    o = bola(3.1, (0, 0, 0), m, seg=128); ry(o, .10); k = bpy.data.objects.new('bola', o.data.copy()); kol.objects.link(k); o.location = (c[0], 0, 0); _pasang(o, c[0] - 3.1, c[0] + 3.1, Z(49) - 3.1, Z(49) + 3.1); k.location = (c[0], 0, 0); _pasang(k, c[0] - 3.1, c[0] + 3.1, Z(160), Z(160) + 6.2); belah(k, (0, .003, 0), (0, -1, 0), mp).data.set_sharp_from_angle(angle=rad(50))
    def putar(x, P, t):                                                              # benda putar yang dinding luarnya P, dilebur supaya tepinya bulat seperti dipilin tangan
        o = lebur([bubut(P, m, (x, 0, 0), seg=96)], m, .09, 10); o.data.materials.clear(); o.data.materials.append(m)
        for v in o.data.vertices: q = math.atan2(v.co.y, v.co.x - x); k = 1 + t * _nn(cos(q) * 1.4 + x, sin(q) * 1.4, v.co.z * .3); v.co.x = x + (v.co.x - x) * k; v.co.y *= k
        return o
    dua(putar(c[1], [(0, 0), (5.5, 0), (5.85, .25), (5.9, .6), (5.8, 1.0), (5.5, 1.2), (0, 1.2)], .05), 1, 5.9, 5.6, 1.2)
    hl = lambda *P: [(0, P[0][1])] + _lengkung(P, 6) + [(0, P[-1][1])]                  # profil benda putar yang dihaluskan, dari alas luar ke lantai dalam
    dua(putar(c[2], hl((3.2, 0), (4.1, .10), (4.85, .62), (5.5, 1.62), (5.98, 2.62), (5.86, 2.88), (5.55, 2.80), (5.0, 1.85), (4.4, 1.05), (3.7, .64), (2.8, .56)), .035), 2, 6, 4.3, 2.9)
    dua(putar(c[3], hl((2.2, 0), (3.2, .12), (4.35, .72), (5.35, 1.80), (6.0, 3.10), (6.30, 4.05), (6.12, 4.28), (5.80, 4.14), (5.42, 3.20), (4.80, 2.12), (3.95, 1.25), (2.95, .72), (2.0, .56)), .035), 3, 6.3, 3.6, 4.3)
    # perahu: buritan bulat di kiri, haluan lancip yang melengkung naik di kanan. Setiap penampang berbentuk U: setengah lebar lb, dasar al, bibir bb
    lb = lambda u: 3.7 * (1 - (1 - min(1, u / .30)) ** 2.6) ** .5 * (1 - max(0, (u - .40) / .60) ** 2.3); al = lambda u: 4.9 * max(0, (u - .60) / .40) ** 2.3 + 1.7 * max(0, (.13 - u) / .13) ** 1.8; bb = lambda u: 4.35 + 1.15 * max(0, (u - .40) / .60) ** 1.7 + .30 * max(0, (.35 - u) / .35) ** 1.6
    def lambung(k):
        def f(i, j):
            u = min(max(i, .004), .997); w = max(.02, lb(u) - k); q = pi * j; b = bb(u); a = min(al(u) + k * 1.05, b - .05); return (-7.8 + .95 * k + (15.6 - 2.5 * k) * u, -w * cos(q), b - (b - a) * max(0, sin(q)) ** .55)
        return f
    F, D = lambung(0), lambung(.60); n, k = 110, 56; v = [F(i / n, j / k) for i in range(n + 1) for j in range(k + 1)] + [D(i / n, j / k) for i in range(n + 1) for j in range(k + 1)]; N = (n + 1) * (k + 1); W = lambda i, j, s_=0: s_ * N + i * (k + 1) + j
    f = [(W(i, j), W(i + 1, j), W(i + 1, j + 1), W(i, j + 1)) for i in range(n) for j in range(k)] + [(W(i, j, 1), W(i, j + 1, 1), W(i + 1, j + 1, 1), W(i + 1, j, 1)) for i in range(n) for j in range(k)] + [(W(i, j), W(i, j, 1), W(i + 1, j, 1), W(i + 1, j)) if j == 0 else (W(i, j), W(i + 1, j), W(i + 1, j, 1), W(i, j, 1)) for i in range(n) for j in (0, k)] + [x for i in (0, n) for x in (tuple(W(i, j) for j in range(k + 1)), tuple(W(i, j, 1) for j in range(k + 1)), (W(i, 0), W(i, k), W(i, k, 1), W(i, 0, 1)))]          # buritan dan haluannya ditutup
    dua(lebur([jala('lambung', v, f, m, (c[4], 0, 0))], m, .085, 12), 4, 7.8, .3, 5.5)
    _kelereng(c[5], Z(65), 1.5, '#2f7bf2', '#ffffff', '#ffd23f', .4); _kelereng(c[5], Z(145), 1.5, '#f0641e', '#fff3d6', '#2f62d9', 1.7)
    for o in list(kol.objects): o.visible_glossy = False
    _terang(2.7); kamera_datar(102, M); return dict(tembus=True)
def p8_tiga_benda():
    """Tiga gelas besar berisi air, 36 x 21,2 satuan (y 170 ke bawah kosong untuk tulisan), miring 2. Dinding dalam x 30 sampai 110, 140 sampai 220, 250 sampai 330; permukaan air y = 50, dasar y = 155, bibir gelas y = 24, alas gelas y = 160. Balok kayu terapung: x 48 sampai 92, y 36 sampai 70 (60% tercelup), pusat (70, 53). Telur melayang berpusat di (180, 102), lebar 36, tinggi 46, airnya agak keruh. Batu di dasar: x 266 sampai 314, y 121 sampai 155, pusat (290, 138)."""
    M = 2; X, Z = _skala(360, 170, M); G = _kc()
    for i, (x, w, a) in enumerate(((70, '#4fb0ea', .30), (180, '#a9cfdf', .42), (290, '#4fb0ea', .30))):
        tanpa_bayang(wadah(4.0 + .26, Z(24) - Z(160), .26, G, (X(x), 0, Z(160)), .5, .5, seg=160)); tanpa_bayang(silinder(3.97, Z(50) - Z(154.6), (X(x), 0, Z(154.6)), _air_padat8(w, a), .22, seg=128)); tanpa_bayang(bubut([(3.80, .0), (3.97, .0), (3.97, .07), (3.80, .0)], pijar('tepi air', '#dff4ff', .9), (X(x), 0, Z(50)), seg=128))
    k = kubus((4.4, 3.6, 3.4), (X(70), 0, Z(53)), kayu('balok apung', '#e2a75c', '#a2672f', .9, 'X', .6, .2), .16)
    P = [(1.8 * sin(q) * (1 + .13 * cos(q) * -1) , -2.3 * cos(q)) for q in [pi * i / 40 for i in range(41)]]; o = bubut([(max(0, r), z) for r, z in P], mat('kulit telur', '#ffd0a4', .5, sss=.2, benjol=.12, frek=30, jarak=.01, pijar=.12), (X(180), 0, 0), seg=96); _pasang(o, X(162), X(198), Z(125), Z(79)); tanpa_bayang(k, o)
    o = bola(3, (X(290), 0, 0), mat('batu tenggelam', '#c2bdb4', .8, benjol=.5, frek=7, jarak=.06, ragam=.5, gelap='#8d8983', frek2=1.6, pijar=.10), (1, .9, .7), 96, (.2, .4, 1.0), .16, .9); _pasang(o, X(266), X(314), Z(155), Z(121)); tanpa_bayang(o)
    _lab(); kamera_datar(36, M, (0, -2.1 * sin(rad(M)), -2.1 * cos(rad(M)))); return dict(tembus=True)
def _bungkus(x, z, f, terbuka=False, putar=rad(-48)):
    """Bungkus keripik hijau-perak selebar 7,6 dan setinggi 12 satuan, berpusat di (x, z) dan diputar supaya tebalnya terlihat. f = isi udaranya: 0,7 kempis sampai 1,3 kencang seperti bantal."""
    B, T = 7.6, 11.2; g = max(0, min(1, (f - .7) / .6)); D = .40 + 2.45 * g ** 1.15; ln = 1 - .12 * g; tg = 1 - .06 * g; pr, ks, kn, kr = '#b9c3d6', '#159a55', '#ffd23f', '#f8d98a'; tp = '#a9621a'
    kf = _warna_titik('foil bungkus', .30, .30, .6); sg = mat('segel foil', '#c3ccdc', .28, logam=.8); dl = mat('dalam foil', '#c9d1de', .3, logam=.75)
    R = Matrix.Rotation(putar, 3, 'Z'); O = V((x, 0, z))
    def titik(i, j, s):
        a, b = 2 * i - 1, 2 * j - 1; pt = halus(0, .10, j) * halus(1, .90, j); e = max(0, 1 - a * a) ** (.62 - .16 * g); v = max(0, 1 - abs(b) ** (3.0 + 1.0 * g)) ** .75; y = D * e * v
        lipit = (.55 + .75 * g) * .15 * sin(a * 21 + 3 * _nn(j * 3, s, 2)) * (math.exp(-(1 - abs(b)) / (.13 + .09 * g)) - math.exp(-(1 - abs(b)) / .03)) * (1 - a ** 6)
        layu = (1 - g) ** 1.3 * (.70 * _nn(a * 1.5 + 4 * s, b * 2.2, 5 + s) + .38 * _nn(a * 3.4, b * 4.2 + 7 * s, 2) - .22 * abs(_nn(a * 2.4 + 1, b * 1.7, 8 + s))) * e ** .5 * v; kerut = .06 * (.35 + g) * abs(_nn(a * 5 + s, b * 1.4, 9)) * e * v
        X_ = a * B / 2 * (ln + (1 - ln) * abs(b) ** 5) * (1 - .02 * (1 - g) * _nn(b * 3, 0, 4)); Z_ = b * T / 2 * tg * (1 - .035 * g * (1 - a * a) * abs(b) ** 5) + (1 - g) * .10 * _nn(a * 2, b * 2, 3) * pt
        if terbuka and j > .55: q = halus(.55, 1, j); y = y * (1 - q) + q * (1.05 * e ** .8 + .10 * sin(a * 9 + s * 2)); Z_ += -q * (.22 * sin(a * 5 + 1.3 * s) + (.38 if s < 0 else -.05)); layu *= 1 - .4 * q; lipit *= 1 - q
        return O + R @ V((X_, -s * (y + layu + lipit - kerut), Z_))
    nx, ny = 150, 220
    def corak(i, j, belakang):
        """Warna muka bungkus: hijau dengan dua gelombang kuning, tiga keping keripik, dan pita perak di kedua ujungnya."""
        a, b = (i - .5) * B, (j - .5) * T; t = lambda d, l=.035: max(0, min(1, .5 - d / (2 * l))); L = [(ks, 1)]
        for q, h in ((.80, 0), (.19, 2)): L.append((kn, t(abs(b - (q - .5 + .03 * sin(i * 6.3 + h)) * T) - .24)))
        for cx, cz, r1, r2, s in () if belakang else ((.40, -.70, 1.70, 1.24, .5), (2.28, -.22, 1.52, 1.18, -.45), (1.35, 1.16, 1.66, 1.14, .1)):
            u, w = (a - cx) * cos(s) + (b - cz) * sin(s), -(a - cx) * sin(s) + (b - cz) * cos(s); d = ((u / r1) ** 2 + (w / r2) ** 2) ** .5 - 1; L += [(tp, t(d * 1.3)), (kr, t((d + .10) * 1.3)), (tp, .75 * t((d + .13) * 1.3) * t(.36 - abs(((w * 2.1) % 1) - .5) + .045, .09))]
        L.append((pr, max(t(abs(b) * -1 + .445 * T, .03), 0))); return L
    for s in (1, -1):
        o = lembar(lambda i, j: titik(i, j, s), nx, ny, kf); W = {}; w = lambda h: W.setdefault(h, warna(h)); at = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT')
        for q, d in enumerate(at.data):
            r = w(ks)
            for h, t in corak((q % (nx + 1)) / nx, (q // (nx + 1)) / ny, s < 0):
                if t > 0: r = tuple(u + (v - u) * t for u, v in zip(r, w(h)))
            d.color = r
        if terbuka and s < 0:
            o.data.materials.append(dl)
            for q, p_ in enumerate(o.data.polygons): p_.material_index = 1 if q // nx > .55 * ny else 0
    def segel(b): return lambda i, j: O + R @ V(((i - .5) * B, .03 * sin(j * 40), b * (T / 2 * tg * (1 - .035 * g * (1 - (2 * i - 1) ** 2)) + .02 + .46 * j + .05 * abs(((i * 38) % 1) - .5) * j)))
    for b in ((-1,) if terbuka else (-1, 1)): lembar(segel(b), 152, 12, sg, tebal=.03)
def p8_botol_keripik():
    """Dua baris @ enam kotak 10 x 14 satuan (100 x 140 satuan SVG), miring 2. Baris 1, botol plastik bertutup biru: tanpa tutup, lalu berisi udara 100, 92, 85, 77, dan 69% (volumenya dihitung); alasnya y = 135, puncak tutupnya y = 7. Baris 2, bungkus keripik yang diputar 48 derajat supaya tebalnya terlihat: terbuka, lalu 70, 85, 100, 115, dan 130%, berpusat di (50, 70). Segelnya x 24 sampai 76, y 8 sampai 131; perutnya paling lebar x 19 sampai 81."""
    X, Z = _skala(600, 280, 2)
    for i, v in enumerate((1, 1, .92, .85, .77, .69)): _botol_penyok((X(50 + 100 * i), 0, Z(135)), s=2.6, isi=v, tutup=i > 0)
    for i, v in enumerate((.74, .70, .85, 1.0, 1.15, 1.30)): _bungkus(X(50 + 100 * i), Z(210), v, i == 0)
    _pantul((16, .1, 170), (-80, -66, 0), '#ffffff', 2.6); _lab(); kamera_datar(60, 2); return dict(tembus=True)
def _topi_rimba(u, w='#f6dfa6', pita='#b9552e'):
    m = mat('topi rimba', w, .85, benjol=.3, frek=26, jarak=.02); bubut([(1.04 * u, -.02 * u), (1.06 * u, .02 * u), (.70 * u, .16 * u), (.66 * u, .22 * u), (.60 * u, .62 * u), (.44 * u, .76 * u), (0, .80 * u)], m, (-.05 * u, 0, .16 * u), sudut=0, rot=(0, .06, 0)); bubut([(.685 * u, .20 * u), (.70 * u, .22 * u), (.675 * u, .38 * u), (.655 * u, .38 * u)], mat('pita rimba', pita, .8), (-.05 * u, 0, .16 * u), sudut=0, rot=(0, .06, 0))
def _pendaki(x, langkah):
    """Siswa beransel yang berjalan ke kanan sambil sedikit menghadap kamera; telapaknya di z = 0. langkah 0 sampai 3: empat sikap satu putaran langkah kaki."""
    h = -.42; F, L = V((cos(h), sin(h), 0)), V((-sin(h), cos(h), 0)); O = V((x, 0, 0)); at = lambda a, b, z: O + F * a + L * b + V((0, 0, z)); kn, kr, pg, ay = [((.40, .02), (-.42, .10), 1.19, -.34), ((.02, 0), (-.16, .30), 1.27, -.05), ((-.42, .10), (.40, .02), 1.19, .34), ((-.16, .30), (.02, 0), 1.27, .05)][langkah]
    H = at(0, 0, pg); N = at(.10, 0, pg + .86); _boneka(H, N, [at(.30 + ay * .5, -.36, pg + .28), at(.16 - ay, .40, pg + .10)], [at(kn[0], -.13, kn[1]), at(kr[0], .13, kr[1])], h, tunduk=.02, baju='#f0402c', celana='#31406b', kulit='#b97d54', sepatu='#ffd34a', topi=_topi_rimba)
    # ransel di punggung, talinya di bahu, dan tongkat di tangan kanan
    b, t = mat('ransel biru', '#2468e8', .7, benjol=.25, frek=20), mat('ransel tua', '#173f96', .75); r = (0, .11, h); c = at(-.44, 0, pg + .50); kubus((.46, .66, .86), c, b, .16, r, 4); kubus((.50, .70, .22), c + V((0, 0, .38)), t, .10, r, 3); kubus((.16, .46, .36), c - F * .26 - V((0, 0, .14)), t, .07, r, 3)
    for q in (-1, 1): pipa([at(-.24, q * .19, pg + .80), at(-.02, q * .21, pg + .98), at(.20, q * .21, pg + .80), at(.20, q * .24, pg + .46), at(-.20, q * .26, pg + .26)], .045, t)
    g = at(.30 + ay * .5, -.36, pg + .28); antara(g + V((0, 0, .16)) - F * .05, at(.42 + ay * .75, -.40, 0), .034, kayu('tongkat', '#e2b87a', '#9a6a35', .6, 'Z'))
def p8_pendaki():
    """Empat kotak 4 x 4 satuan (40 x 40 satuan SVG), miring 10: siswa beransel yang berjalan ke kanan, empat sikap untuk satu putaran langkah. Telapak kakinya di (20, 36) di dalam kotak, puncak topinya sekitar y = 7. Untuk berjalan ke kiri gambarnya dicerminkan."""
    X, Z = _skala(160, 40, 10)
    for i in range(4):
        with Kumpul() as k: _pendaki(0, i)
        induk(k.isi, (X(20 + 40 * i), 0, Z(36)), (0, 0, 0))
    _lab(); matahari((.40, .60, -.70), 2.2, '#fff1d6', 2); kamera_datar(16, 10); return dict(tembus=True)
def _baskom(x, y, w, r=2.75, h=1.75):
    """Baskom plastik berbibir; airnya nanti setinggi z = 1,38."""
    m = mat('baskom' + w, w, .32, lapis=.5, sss=.08); k = lambda q: r * (.70 + .30 * q ** .75)
    bubut([(0, 0), (r * .66, 0), (r * .68, .05)] + [(k(i / 10), .05 + (h - .11) * i / 10) for i in range(11)] + [(r + .20, h - .03), (r + .24, h - .10), (r + .30, h - .08), (r + .28, h + .03), (r + .05, h + .05), (r - .09, h - .02)] + [(k(i / 10) - .10, .13 + (h - .19) * i / 10) for i in range(9, -1, -1)] + [(0, .13)], m, (x, y, 0), seg=128, sudut=50)
BOTOL_KACA = [(0, .06), (.45, .07), (.62, .01), (.76, 0), (.86, .05), (.92, .18), (.92, 2.15), (.90, 2.42), (.80, 2.75), (.62, 3.05), (.46, 3.32), (.38, 3.62), (.35, 4.05), (.35, 4.22), (.41, 4.26), (.42, 4.36), (.39, 4.43)]
def p8_balon_botol():
    """Dua botol kaca yang sama dengan balon merah di mulutnya, berlatar penuh. Kiri: baskom jingga berisi air panas yang beruap, balonnya menggembung tegak. Kanan: baskom biru berisi air es, balonnya mengerut dan terkulai."""
    mk = kaca('kaca botol balon', '#e2f6ee', 0, 1.47); mb = mat('karet balon', '#e8322c', .18, lapis=.6, sss=.14); L, R = -4.15, 4.15; Y = 0
    for x, w, wa in ((L, '#f28a24', '#a9d9dc'), (R, '#2c74d8', '#9fd6f5')):
        _baskom(x, Y, w); tanpa_bayang(silinder(2.50, .06, (x, Y, 1.33), mat('air baskom' + w, wa, .03, lapis=1, alfa=.82, benjol=.35, frek=2.2, jarak=.03), .01, seg=128)); silinder(1.78, .04, (x, Y, .16), mat('dasar air' + w, campur(wa, w, .35), .6), .01)
        P = BOTOL_KACA; tanpa_bayang(_selubung(P[1:], .06, mk, (x, Y, .16), 128))
        # bibir balon yang menjepit leher botol
        bubut([(.36, 3.62), (.41, 3.60), (.44, 3.64), (.40, 3.70), (.395, 3.95), (.44, 4.2), (.455, 4.42), (.42, 4.56), (.36, 4.56)], mb, (x, Y, .16), seg=64, sudut=0)
    # kiri: balon menggembung
    G = _lengkung([(.42, 4.40), (.40, 4.62), (.52, 4.86), (.92, 5.18), (1.34, 5.72), (1.52, 6.35), (1.42, 6.98), (1.06, 7.48), (.52, 7.76), (.02, 7.83)], 10); bubut(G, mb, (L, Y, .16), seg=128, sudut=0)
    for b, (dx, dy, l, t, k) in enumerate(((-1.75, -.5, 1.9, 3.9, .62), (1.75, .2, 1.9, 4.3, .60), (-.75, 1.2, 2.2, 4.6, .55), (.9, -1.2, 1.7, 2.8, .50))): _uap(L + dx, Y + dy, 1.5, l, t, k, b + 3)
    # kanan: balon kempis, leher tegak lalu terkulai ke kanan
    S = [V((R + x, Y - y, .16 + z)) for x, y, z in ((0, 0, 4.40), (.03, 0, 4.78), (.24, .06, 5.14), (.68, .14, 5.22), (1.10, .24, 4.92), (1.36, .34, 4.34), (1.44, .40, 3.66), (1.42, .44, 3.05), (1.38, .46, 2.72))]
    n = len(S) - 1
    def sumbu(t):
        t = min(max(t, 0), 1) * n; i = min(int(t), n - 1); f = t - i; a, b, c, d = S[max(i - 1, 0)], S[i], S[i + 1], S[min(i + 2, n)]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3)
    def kempis(i, j):
        c = sumbu(j); g = (sumbu(j + .01) - sumbu(j - .01)).normalized(); k = V((0, 1, 0)); e = k.cross(g).normalized(); k = g.cross(e).normalized(); q = 2 * pi * i; tp = max(0, 1 - max(0, (j - .74) / .26) ** 2.2) ** .5
        lb = (.41 + .34 * halus(.18, .62, j)) * tp; tb = (.41 - .20 * halus(.10, .45, j) + .10 * halus(.55, .9, j)) * tp; r = 1 + (.10 * sin(5 * q + 9 * j) + .07 * sin(9 * q - 14 * j)) * halus(.06, .3, j) + .34 * _nn(cos(q) * 1.3, sin(q) * 1.3, j * 5) * halus(.1, .4, j)
        return tuple(c + e * cos(q) * lb * r + k * sin(q) * tb * r)
    lembar(kempis, 96, 150, mb)
    a = _acak(5); E = [(-1.75, -.65, .82), (-1.05, -1.55, .78), (.1, -1.85, .84), (1.25, -1.35, .80), (1.85, -.35, .78), (-1.75, .75, .80), (1.6, .9, .82), (.55, 1.65, .8), (-.7, 1.6, .78), (-.35, -1.1, .62), (.95, -.55, .60)]
    [_es(R + x, Y + y, 1.36 + a.uniform(-.06, .12), u, i + 3) for i, (x, y, u) in enumerate(E)]
    # teko air panas di belakang kiri, cetakan es di kanan depan
    _teko_blirik((-7.6, 4.6, 0), -.25, 1.05); ct = mat('cetakan es', '#f4f7fb', .4, lapis=.4, sss=.1)
    with Kumpul() as g:
        o = lubangi(kubus((3.5, 1.5, .52), (0, 0, .28), ct, .1), [kubus((.46, .56, .6), ((i - 2.5) * .55, (j - .5) * .68, .40), ct, .08) for i in range(6) for j in range(2)]); o.data.set_sharp_from_angle(angle=rad(40))
        for i in range(6):
            for j in range(2):
                if (i, j) not in ((0, 0), (0, 1), (1, 0)): kubus((.44, .54, .34), ((i - 2.5) * .55, (j - .5) * .68, .35), mat('es cetakan', '#cfe9f8', .08, lapis=1, sss=.3, ragam=.5, gelap='#a9d3ec', frek2=3), .1)
    induk(g.isi, (5.25, -4.25, 0), (0, 0, .16), 1.0); _es(2.72, -3.75, .27, .54, 91); _es(3.05, -4.55, .25, .50, 92)
    k = [kayu('papan meja%d' % i, a_, b_, .55, 'X', .42, .3) for i, (a_, b_) in enumerate((('#d9a869', '#a26c38'), ('#cf9c5c', '#966030'), ('#e0b277', '#aa7440')))]; [kubus((34, 1.9, .4), (0, -7.2 + 1.94 * i, -.2), k[i % 3], .05) for i in range(9)]
    kubus((60, .3, 26), (0, 10.4, 8), mat('dinding dapur', '#2f8f93', .9, ragam=.12, gelap='#277d82', frek=1), 0); ub = mat('ubin dapur', '#f3efe2', .25, lapis=.5); [kubus((1.9, .12, 1.9), (-19 + 2 * i, 10.18, 1.0 + 2 * j - 2.0), ub, .06) for i in range(20) for j in range(3)]; kubus((60, .16, 6.1), (0, 10.24, .88), mat('nat ubin', '#cfc8b4', .9), 0)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-8, -9, 12), 1500, 4, '#fff0d8', (0, 0, 2.4)); lampu((10, -7, 8), 620, 5, '#d8e8ff', (1, 0, 2.4)); kamera((0, -20.5, 8.4), (0, 0, 3.15), 41); return dict(terang=.1)
# ---------- tumbuhan ----------
def _helaian(D, m, nama='helaian', nu=7, nv=4):
    """Banyak helai daun dalam satu jala. D: [(pangkal, arah, muka, panjang, lebar, lengkung, warna)]; muka = arah permukaan atasnya, lengkung = turunnya ujung daun."""
    v, f, w = [], [], []
    for P, d, u, L, B, lk, wr in D:
        P, d, u = V(P), V(d).normalized(), V(u); k = d.cross(u); k = (k if k.length > 1e-3 else d.orthogonal()).normalized(); u = k.cross(d).normalized(); i0 = len(v); a, b = warna(wr), warna(campur(wr, '#f4ffd0', .45))
        for i in range(nu + 1):
            t = i / nu; l = B * .5 * (sin(pi * min(1, t ** .80 * .985 + .012)) ** .85) * (1 - .10 * t); c = P + d * L * (t - .10 * lk * t * t) - u * L * lk * t * t * .55
            for j in range(nv + 1): q = 2 * j / nv - 1; v.append(c + k * l * q + u * abs(q) * l * .28); w.append(b if abs(q) < .1 else a)
        f += [(i0 + i * (nv + 1) + j, i0 + i * (nv + 1) + j + 1, i0 + (i + 1) * (nv + 1) + j + 1, i0 + (i + 1) * (nv + 1) + j) for i in range(nu) for j in range(nv)]
    o = jala(nama, v, f, m, sudut=0); a = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [x for c in w for x in c]); return o
def _ranting(P, r0, r1, m, n=8):
    """Batang atau akar melengkung halus lewat titik-titik P yang mengecil dari r0 ke r1."""
    P = [V(p) for p in P]; return pipa(P, 1, m, ujung=lambda t: r0 + (r1 - r0) * t ** .8, sisi=n)
def _tanah_belah(x, l, z0, z1, y=-2.2, d=4.4, b=1):
    """Balok tanah yang muka depannya dibelah rata: humus gelap di atas, tanah cokelat dan kerikil di bawah."""
    a = _acak(b); m = lapisan('tanah belah%d' % b, [(0, '#8a5b34'), (.45, '#7c5030'), (.80, '#62402a'), (1, '#452c1f')], z0, z1, .35, 1.1, .95, .8); kubus((l, d, z1 - z0), (x, y + d / 2, (z0 + z1) / 2), m, .28, seg=4)
    kr = [mat('kerikil%d' % i, w, .8, benjol=.4, frek=6, ragam=.4, gelap=campur(w, '#000000', .25)) for i, w in enumerate(('#b3a99b', '#94897b', '#c4b79f'))]
    for i in range(16): r = a.uniform(.10, .30); bola(r, (x + a.uniform(-.44, .44) * l, y - r * .15, z0 + .35 + (z1 - z0 - 1.3) * a.random()), kr[i % 3], (1.25, .8, .9), 20, (0, a.uniform(-.5, .5), 0), .15)
    H = [];
    for i in range(70): q = x + a.uniform(-.47, .47) * l; H.append(((q, y + a.uniform(.1, 1.2), z1 - .06), (a.uniform(-.45, .45), -.1, 1), (a.uniform(-1, 1), -1, .2), a.uniform(.35, .85), .10, .25, a.choice(('#5f9f3a', '#74b248', '#4e8c33'))))
    _helaian(H, _warna_titik('rumput belah', .7), 'rumput belah', 4, 2)
def _akar(P, arah, L, r, m, b, cabang=3, y=0, turun=.5, dalam=0, atas=None):
    """Akar bercabang di bidang muka tanah: mulai di P, menuju `arah` (sudut), panjang L. Semuanya tetap di dekat bidang y."""
    a = _acak(b); n = 9; p = V(P); q = arah; Q = [p]; atas = P[2] - .10 - min(r, .16) if atas is None else atas
    for i in range(n):
        q += a.uniform(-.34, .34) + (-pi / 2 - q) * .10 * turun; t = p + V((cos(q), 0, sin(q))) * L / n
        if t.z > atas: q = -.12 if cos(q) > 0 else -pi + .12; t = p + V((cos(q), 0, sin(q))) * L / n; t.z = min(t.z, max(atas, p.z - .05))
        p = t; p.y = y + a.uniform(-.03, .03); Q.append(p.copy())
    _ranting(Q, r, r * .22, m, 4)
    if dalam < 2:
        for i in range(cabang): k = 2 + int((n - 3) * (i + a.random() * .7) / max(1, cabang)); s = a.choice((-1, 1)) if i % 2 else (1 if i % 4 == 0 else -1); _akar(Q[k], math.atan2(Q[k + 1].z - Q[k].z, Q[k + 1].x - Q[k].x) + s * a.uniform(.55, 1.05), L * a.uniform(.34, .52), r * .50, m, b * 7 + i + 1, 2, y, turun, dalam + 1, atas)
def _cabai(x, z0, z1, b=1):
    """Tanaman cabai berbuah merah: batang pendek yang bercabang dua berulang kali, daunnya lonjong, buahnya menggantung."""
    a = _acak(b); bt = mat('batang cabai', '#6f9a3f', .6, benjol=.2, frek=8, ragam=.3, gelap='#587c33'); H = z1 - z0; D, U, F = [], [], []; hj = ('#2f8a37', '#3f9c3f', '#267a31', '#4aa845', '#56b04c'); PJ = (0, .168, .150, .124, .10, .072)
    def daun(c, e, l=1): D.append((c + e * .10, e, V((-.25 * e.x, -.60, 1)), a.uniform(1.55, 2.25) * l, a.uniform(.70, .98) * l, a.uniform(.35, .9), a.choice(hj)))
    def cabang(p, d, L, r, k):
        d = d.normalized(); m1 = p + d * L * .5 + V((a.uniform(-.12, .12), 0, .05)); q = p + d * L; _ranting([p, m1, q], r, r * .74, bt, 5)
        for t in ((.45, .8, 1.0) if k < 4 else (.3, .6, .9) if k < 5 else (.35, .7, 1.0, 1.0, 1.0)): w = a.uniform(0, 2 * pi); daun(p.lerp(q, t), V((cos(w), .75 * sin(w) - .35, a.uniform(-.30, .55))))
        if k >= 2: U.append(q)
        if k < 5:
            s = a.uniform(.27, .40); w = a.uniform(-.7, .7)
            for i in (-1, 1): e = Matrix.Rotation(i * s, 3, V((sin(w), -cos(w), 0))) @ d; cabang(q, V((e.x * .94, e.y * .8, e.z + .22)), H * PJ[k + 1] * a.uniform(.90, 1.10), r * .72, k + 1)
    zc = z0 + H * .27; _ranting([(x, 0, z0 - .2), (x + .05, 0, z0 + H * .13), (x, 0, zc)], .34, .27, bt, 8)
    for i in range(3): w = i * 2.6 + .3; daun(V((x + .1 * cos(w), -.1, z0 + H * (.14 + .05 * i))), V((cos(w), -.4, .15)), 1.05)
    cabang(V((x, 0, zc)), V((0, 0, 1)), H * .06, .27, 0)
    _helaian(D, _warna_titik('daun cabai', .42, lapis=.3, sss=.08), 'daun cabai', 8, 4)
    mr = [mat('buah cabai%d' % i, w, .2, lapis=.75, sss=.1) for i, w in enumerate(('#e0231c', '#cf1a18', '#e8391f', '#5da83a'))]; a.shuffle(U); U.sort(key=lambda p: round(p.y)); n = 0
    for p in U:
        if n >= 15: break
        if any(abs(p.x - q.x) < .75 and abs(p.z - q.z) < 2.0 for q in F): continue
        F.append(p); n += 1; e = V((a.uniform(-.35, .35), -.6, 0)); c = p + V((e.x, e.y, -.30)); L = a.uniform(1.75, 2.3); _ranting([p, p + V((e.x * .7, e.y * .7, .12)), c], .06, .09, bt, 4); m = mr[3] if n % 6 == 0 else mr[n % 3]
        bubut([(0, .05), (.18, .04), (.22, -.06), (.16, -.14)], bt, c, seg=20); g = [c + V((e.x * .5 * t ** 1.5 + .10 * sin(t * 4), 0, -L * t)) for t in [i / 8 for i in range(9)]]; pipa(g, .215, m, sisi=6, ujung=lambda t: (1.0 - .25 * t) * (1 - max(0, (t - .62) / .38) ** 1.7 * .97))
def _pepaya(x, z0, z1, b=1):
    """Pohon pepaya: batang tegak berparut bekas daun, tajuk daun menjari di ujungnya, buah berkerumun di bawah tajuk."""
    a = _acak(b); H = z1 - z0; zt = z0 + H * .777; bt = mat('batang pepaya', '#a9a184', .85, benjol=.35, frek=7, ragam=.4, gelap='#86805f', frek2=1.6); jr = lambda q: .56 - .20 * q + .16 * max(0, 1 - q / .10) ** 2
    N = 26; T = zt - z0; PR = [(i * 2.39996, z0 + T * (.07 + .90 * (i / 54) ** .92)) for i in range(54)]; o = lembar(lambda i, j: (x + jr(j) * cos(2 * pi * i) * (1 + .018 * sin(j * N * 2 * pi)), jr(j) * sin(2 * pi * i) * (1 + .018 * sin(j * N * 2 * pi)), z0 - .2 + (T + .2) * j), 48, 420, _warna_titik('kulit pepaya', .85, benjol=.3, frek=7))
    def kulit(p):
        q = math.atan2(p.y, p.x - x); r = [(('#b9b092', 1)), ('#968d6c', max(0, .55 * _nn(cos(q) * 1.5, sin(q) * 1.5, p.z * .8) + .25)), ('#9fae6a', max(0, (p.z - zt + 2.5) / 3.2))]
        for w, z in PR:
            if abs(p.z - z) < .30: d = ((((q - w + pi) % (2 * pi) - pi) * jr((z - z0) / T) / .30) ** 2 + ((p.z - z + .10 * abs((q - w + pi) % (2 * pi) - pi)) / .11) ** 2) ** .5; r += [('#cdc5a8', .8 * halus(1.30, 1.05, d)), ('#8b8261', .9 * halus(1.0, .70, d))]
        return r
    _cat(o, kulit)
    C = V((x, 0, zt)); tk, dn = mat('tangkai pepaya', '#a7bf62', .5, lapis=.2), _warna_titik('daun pepaya', .48, lapis=.25, sss=.08); D = []; hj = ('#3c9a3f', '#2f8737', '#4aa945', '#358f3a')
    bola(.40, C, bt, (1, 1, 1.1), 24); n = 17
    for i in range(n):
        t = i / (n - 1); w = i * 2.39996 + .5; e0 = 1.36 - 1.25 * t; L = (2.3 + 1.45 * min(1, t * 2.2)) * a.uniform(.92, 1.06); h = V((cos(w), .72 * sin(w), 0)); p0 = C + V((0, 0, .25 - .75 * t)) + h * .25; p1 = p0 + (h * cos(e0) + V((0, 0, sin(e0)))) * L * .55; p2 = p0 + (h * cos(e0) + V((0, 0, sin(e0)))) * L - V((0, 0, .30 * L * t)); _ranting([p0, p1, p2], .12, .075, tk, 5)
        d = (h * (.9 if t > .15 else .35) + V((0, 0, .55 - 1.35 * t))).normalized(); u = V((.35 * h.x, -.75, .85)); u = (u - d * u.dot(d)).normalized(); k = d.cross(u); R = (1.55 + .45 * min(1, t * 2.5)) * a.uniform(.92, 1.05); wr = hj[i % 4]
        for s, q in ((0, 1.0), (.62, .94), (-.62, .94), (1.25, .80), (-1.25, .80), (1.95, .58), (-1.95, .58)): e = d * cos(s) + k * sin(s); D.append((p2 - e * .10, e, u, R * q, R * .50 * q, .30 + .25 * t, wr))
        for s, q in ((.33, .62), (-.33, .62), (.95, .55), (-.95, .55), (1.6, .42), (-1.6, .42)): e = d * cos(s) + k * sin(s); D.append((p2 - e * .06 - u * .02, e, u, R * q, R * .42 * q, .25, wr))
    _helaian(D, dn, 'daun pepaya', 8, 4)
    bh = [mat('buah pepaya%d' % i, w, .38, lapis=.4, sss=.1, ragam=.35, gelap=campur(w, '#2f7a2c', .45), frek2=.9) for i, w in enumerate(('#7fb63c', '#5f9f35', '#f0b02e', '#8fbd3f'))]
    for i in range(11):
        w = i * 2.39996; t = i / 10; z = zt - .55 - 2.35 * t; r = .78 - .12 * t; q = V((x + r * cos(w), r * sin(w), z)); _ranting([(x + .3 * cos(w), .3 * sin(w), z + .62), tuple(q + V((0, 0, .52)))], .07, .06, tk, 4)
        bubut(_lengkung([(.02, .60), (.16, .58), (.30, .40), (.40, .05), (.42, -.30), (.32, -.60), (.14, -.76), (.02, -.80)], 6), bh[2 if i in (8, 10) else i % 2 if i % 3 else 3], q, seg=36, sudut=0, rot=(-.16 * sin(w), .16 * cos(w), w))
def p8_tanaman():
    """Tiga tanaman yang digambar sama tinggi, kotak @ 15 x 26 satuan (150 x 260 satuan SVG), miring 0: cabai 0,5 m, pepaya 4 m, kelapa 25 m. Di dalam kotak: permukaan tanah y = 190, pucuk y = 5, tanah yang dibelah x 4 sampai 146 dan y 190 sampai 258 dengan akarnya di muka depan. Garis tengah batangnya: cabai x = 75 dari y = 190 sampai 140, lalu bercabang dua; pepaya x = 75 sampai tajuknya di y = 46; kelapa dari (70, 190) ke (76, 28), hampir lurus."""
    X, Z = _skala(450, 260); zt, zp = Z(190), Z(5); ak = mat('akar', '#e3c08c', .75, benjol=.3, frek=10, ragam=.3, gelap='#c79f68'); y = -2.24
    for i in range(3): _tanah_belah(X(75 + 150 * i), 14.2, Z(258), zt, b=i + 2)
    # cabai: akar tunggang dengan banyak cabang halus
    x = X(75); _cabai(x, zt, zp, 4); _akar((x, y, zt), -pi / 2, 5.2, .30, ak, 3, 6, y, .9)
    for i, q in enumerate((-.45, -.75, -pi + .45, -pi + .8)): _akar((x, y, zt - .35 - .12 * i), q, 4.4 - .5 * (i % 2), .15, ak, 11 + i, 4, y, .35)
    # pepaya: akar tunggang gemuk
    x = X(225); _pepaya(x, zt, zp, 2); _akar((x, y, zt), -pi / 2 + .05, 5.4, .50, ak, 21, 5, y, .9)
    for i, q in enumerate((-.35, -.7, -pi + .35, -pi + .75)): _akar((x + (.25 if i < 2 else -.25), y, zt - .25), q, 5.0 - .6 * (i % 2), .24, ak, 31 + i, 4, y, .3)
    # kelapa: akar serabut
    x = X(375); _kelapa_tinggi((x - .5, 0, zt - .1), (x + .15, 0, Z(28)), 1.6, (.62, .36, .25), .56, 24, 5, .42, depan=False); a = _acak(9)
    for i in range(17): q = -.12 - (pi - .24) * i / 16; _akar((x - .5 + .42 * cos(q), y, zt - .02), q, a.uniform(4.0, 5.6) * (.72 + .28 * abs(cos(q))), .115, ak, 51 + i, 2, y, .25)
    _terang(2.7); kamera_datar(45, 0); return dict(tembus=True)
def _pembuluh(p, arah, L, r, m, mp, air, cincin=.95, t=.30):
    """Pembuluh xilem yang dibelah memanjang: separuh belakang dinding tebalnya, penebalan berbentuk cincin, dan airnya. arah: 'Z' ke atas atau 'X' ke kanan dari titik p."""
    rot = (0, 0, 0) if arah == 'Z' else (0, pi / 2, 0); _separuh([(r, 0), (r + t, 0), (r + t, L), (r, L), (r, 0)], m, mp, p, rot, 64)
    for i in range(int(L / cincin)): z = cincin * (i + .5); _separuh([(r - .16, z - .11), (r + .02, z - .15), (r + .02, z + .15), (r - .16, z + .11), (r - .16, z - .11)], m, mp, p, rot, 48)
    b = _separuh([(0, 0), (r - .02, 0), (r - .02, L), (0, L)], air, air, tuple(V(p) + V((0, .02, 0))), rot, 48); tanpa_bayang(b)
def _jaringan(celah=6.9, daun_saja=False):
    """Isi p8_jaringan. celah: jarak pusat sel penjaga dari tengah stomata (5,6 = tertutup, selnya lebih pipih). daun_saja: hanya lingkaran daunnya."""
    X, Z = _skala(360, 300); a = _acak(6); Q = lambda c, u, w, y=0.: V((X(200 + u), y, Z(c - w))); CX = (55, 150, 245)
    # topeng: hanya bagian di dalam lingkaran yang terlihat
    h = bpy.data.materials.new('topeng'); h.use_nodes = True; n = h.node_tree.nodes; n.clear(); h.node_tree.links.new(n.new('ShaderNodeHoldout').outputs[0], n.new('ShaderNodeOutputMaterial').inputs[0]); bk = mat('bingkai pembesar', '#4a7bd0', .28, lapis=.7)
    for c in CX[:1] if daun_saja else CX:
        N = 128; v, f = [], []
        for i in range(N): q = 2 * pi * i / N; x, z = cos(q), sin(q); k = min((58 if x < 0 else 64) / max(abs(x), 1e-6), (60 if (c, z < 0) in ((55, False), (245, True)) else 49.5) / max(abs(z), 1e-6)); v += [Q(c, 42.5 * x, 42.5 * z, -8), Q(c, k * x, k * z, -8)]
        f = [(2 * i, 2 * ((i + 1) % N), 2 * ((i + 1) % N) + 1, 2 * i + 1) for i in range(N)]; o = jala('topeng', v, f, h, halus=False); o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
        tanpa_bayang(bubut([(4.16, -.2), (4.22, -.3), (4.48, -.3), (4.60, -.12), (4.60, .12), (4.48, .3), (4.22, .3), (4.16, .2), (4.16, -.2)], bk, tuple(Q(c, 0, 0, -8.4)), seg=160, rot=(pi / 2, 0, 0)))
    layar_ = lambda c, w, y=3.2, r=4.5: silinder(r, .1, tuple(Q(c, 0, 0, y)), pijar('latar' + w, w, .92), .01, (pi / 2, 0, 0), 96)
    air = mat('air xilem', '#3fa9f0', .08, lapis=.8, alfa=.50, pijar=.12); dx, px = mat('dinding xilem', '#b87a45', .55, benjol=.2, frek=8), mat('potongan xilem', '#e2ab6c', .6)
    # 1. penampang daun
    c = CX[0]; layar_(c, '#dff1fb'); kubus((9, .1, 5.6), tuple(Q(c, 0, 1, 2.7)), pijar('dalam daun', '#d3e9ae', .9), 0); bola(1, tuple(Q(c, 10, -17, 2.6)), pijar('rongga daun', '#e4f3fa', .92), (1.35, .15, 1.30), 48); kubus((.62, .1, 1.6), tuple(Q(c, 10, -28, 2.55)), pijar('rongga daun', '#e4f3fa', .92), 0)
    ep, ps, bk_, gc = mat('epidermis', '#c9e08f', .4, lapis=.4, sss=.25), mat('sel palisade', '#63b448', .42, lapis=.35, sss=.2), mat('sel bunga karang', '#8ccb62', .42, lapis=.35, sss=.2), mat('sel penjaga', '#45a848', .38, lapis=.45, sss=.15); kl = mat('kloroplas', '#1f7a2e', .45, lapis=.3); K = []
    lembar(lambda i, j: tuple(Q(c, -46 + 92 * i, 33.4 + 1.6 * j, -1.2 + 2 * j)), 40, 2, mat('kutikula', '#f4f8d8', .1, lapis=1), tebal=.10)
    for i in range(8): kubus((1.25, 1.7, .92), tuple(Q(c, -45.5 + 13 * i + (i % 2) * .4, 28)), ep, .30, seg=5)
    for i in range(11):
        u = -45 + 9 * i; z0, z1 = Q(c, u, 3 + a.uniform(-1, 1)), Q(c, u, 18.5); kapsul(z0, z1, .425, ps)
        for j in range(9): q = a.uniform(-1.1, 1.1); K.append((X(200 + u) + .37 * sin(q), -.40 * cos(q), z0.z + (z1.z - z0.z) * (j + a.uniform(.1, .9)) / 9, .115))
    for u, w, r in ((-39, -19, 6.8), (-26, -20, 6.4), (-12.5, -18.5, 6.6), (-5, -7.5, 6.2), (7, -5.5, 6.0), (19, -6.5, 6.6), (32, -7.5, 6.8), (27, -19.5, 6.6), (39.5, -20, 6.6), (45, -8, 6), (-42, 1, 0)):
        if r:
            p_ = Q(c, u, w); bola(r / 10, tuple(p_), bk_, (1.05, 1, .95), 40, goyang=.12)
            for j in range(7): q, e = a.uniform(0, 2 * pi), a.uniform(.15, .8); K.append((p_.x + r * .1 * e * cos(q), -r * .1 * (1 - e * e) ** .5 * 1.0 - .02, p_.z + r * .1 * e * sin(q), .11))
    _pembuluh(tuple(Q(c, -47, -7, -.55)), 'X', 3.45, .44, dx, px, air, .55, .16)
    for i, u in enumerate((-45, -32, -19, -6.6, 26.4, 39.5)): kubus((1.22, 1.6, .80), tuple(Q(c, u, -29.2)), ep, .28, seg=5)
    for t in (-1, 1): bola(1, tuple(Q(c, 10 + t * celah, -29.4, -.2)), gc, (.46, .95, .64) if celah > 6 else (.58, .95, .50), 48, (0, t * (.30 if celah > 6 else .12), 0)); K += [(X(200 + 10 + t * (celah - .3 + d)), -1.08, Z(c + 29.4 + e), .10) for d, e in ((0, 0), (1.6, -2.6), (.6, 3.0), (-1.2, -3.0) if celah > 6 else (-2.6, .8))]
    _butiran(K, kl, 'kloroplas', 2, (1.25, .6, .9))
    if daun_saja: _terang(2.6); kamera_datar(9.2, 0, (X(200), 0, Z(55))); return dict(tembus=True)
    # 2. xilem batang
    c = CX[1]; layar_(c, '#cfe3a6'); sb = [mat('sel batang%d' % i, w, .45, lapis=.3, sss=.25) for i, w in enumerate(('#dcebb0', '#cfe39a', '#e6efbf'))]
    for u, r, b in ((0, 1.02, 0), (-29, .62, .4), (29, .62, .2)): _pembuluh(tuple(Q(c, u, -47 + b * 10, -.2)), 'Z', 9.4, r, dx, px, air, .92, .28)
    for i, u in enumerate((-43.5, -16.8, 16.8, 43.5)):
        for j in range(7): kubus((.60 if abs(u) < 20 else 1.0, 1.0, 1.28), tuple(Q(c, u, -47 + 13.4 * j + (i % 2) * 6, .1)), sb[(i + j) % 3], .26, seg=5)
    # 3. rambut akar di antara butir tanah
    c = CX[2]; layar_(c, '#58aee0'); kr, kl2, ke = [mat('sel akar%d' % i, w, .45, lapis=.3, sss=.3) for i, w in enumerate(('#f4e1b4', '#eed59d', '#e8c987'))]; kubus((5.0, .1, 9.4), tuple(Q(c, -27, 0, 2.6)), pijar('dalam akar', '#e2c68c', .8), 0); _pembuluh(tuple(Q(c, -32, -47, -.2)), 'Z', 9.4, .44, dx, px, air, .62, .18)
    for j in range(9):
        kubus((.52, 1.0, 1.02), tuple(Q(c, -42.5, -46 + 11 * j)), kl2, .22, seg=5); kubus((.94, 1.0, 1.04), tuple(Q(c, -20.6, -44 + 11 * j)), kr, .34, (0, a.uniform(-.08, .08), 0), 6); kubus((.94, 1.0, 1.04), tuple(Q(c, -10.7, -49 + 11 * j)), kl2, .34, (0, a.uniform(-.08, .08), 0), 6)
    RA = [(17, 29, .5), (-3, 33, 2.2), (-22, 27, 4.0)]
    for j in range(8): w = -44 + 12.6 * j; kubus((.52, 1.1, 1.20), tuple(Q(c, -2.2, w)), ke, .20, seg=5)
    jalur = lambda w, L, f: [Q(c, -3 + (L + 3) * t, w + 1.9 * sin(t * 5 + f) * t, -.25) for t in [i / 10 for i in range(11)]]
    for w, L, f in RA: pipa(jalur(w, L, f), .27, ke, ujung=lambda t: 1.35 - .40 * min(1, t * 5) if t < .95 else .72)
    for w, L, f in RA: bola(.225, tuple(jalur(w, L, f)[-1]), ke, seg=24)
    T = []; tj = [mat('butir tanah%d' % i, w, .85, benjol=.6, frek=5, jarak=.06, ragam=.4, gelap=campur(w, '#000000', .35)) for i, w in enumerate(('#8a5a35', '#6d452a', '#a5794c', '#8f8578'))]; J = [p_ for q in RA for p_ in jalur(*q)]
    for r0, tahan in ((8.2, 500), (6.0, 1500), (4.2, 3000), (2.8, 4000), (1.8, 5000)):
        for _ in range(tahan):
            r = r0 * a.uniform(.86, 1.08); u, w = a.uniform(2.4 + r, 46), a.uniform(-44, 44)
            if all(((u - x) ** 2 + (w - z) ** 2) ** .5 > r + k + .35 for x, z, k in T) and all(((u - (X(200) * -10 + p_.x * 10)) ** 2 + (w - (p_.z - Z(c)) * 10) ** 2) ** .5 > r + 2.7 for p_ in J): T.append((u, w, r))
    for i, (u, w, r) in enumerate(T): bola(r / 10, tuple(Q(c, u, w, .3)), tj[(i * 7 + i // 3) % 4], (1, .9, .95), 36, (a.uniform(0, 3), a.uniform(0, 3), 0), .22, 1.6)
    # pohon kecil
    zt = Z(206); xb = X(64); _tanah_belah(X(64), 10.8, Z(291), zt, b=12); kb = mat('kulit batang', '#8d6440', .85, benjol=.7, frek=7, jarak=.05, ragam=.4, gelap='#6a4729', frek2=2); ak = mat('akar', '#e3c08c', .75, benjol=.3, frek=10, ragam=.3, gelap='#c79f68')
    P0 = V((xb, 0, zt)); _ranting([P0 - V((0, 0, .2)), P0 + V((.10, 0, 2.2)), P0 + V((-.10, 0, 4.4)), P0 + V((.05, 0, 7.2)), P0 + V((0, 0, 10))], .74, .30, kb, 10); D = []; hj = ('#3f9c3d', '#2f8736', '#57b04a', '#4aa342')
    G = [(-3.4, 8.6, 1.75), (3.5, 8.9, 1.75), (-1.9, 11.2, 1.9), (2.0, 11.6, 1.9), (0, 9.4, 2.1), (-3.9, 11.0, 1.35), (4.0, 11.4, 1.35), (0, 13.9, 2.2), (-2.3, 13.6, 1.6), (2.5, 13.9, 1.6), (.2, 16.1, 1.6)]
    for i, (x, z, r) in enumerate(G):
        q = P0 + V((x, 0, z)); p0 = P0 + V((0, 0, min(z - 2.2, 4.4 + .45 * i))); _ranting([p0, p0.lerp(q, .5) + V((0, 0, -.25)), q], .27, .09, kb, 5)
        for j in range(int(46 * r)):
            e = V((a.gauss(0, 1), a.gauss(-.35, 1), a.gauss(.1, 1))).normalized(); D.append((q + e * r * a.uniform(.55, 1.0), V((e.x, e.y * .6, e.z * .5 - .35)), V((e.x * .4, -.7 + e.y * .2, .9)), a.uniform(1.0, 1.45), a.uniform(.42, .60), a.uniform(.3, .8), a.choice(hj)))
    _helaian(D, _warna_titik('daun pohon', .45, lapis=.25, sss=.08), 'daun pohon', 6, 4)
    y = -2.24; _akar((xb, y, zt), -pi / 2, 5.6, .48, ak, 71, 5, y, .9)
    for i, q in enumerate((-.4, -.8, -pi + .4, -pi + .8)): _akar((xb + (.2 if i < 2 else -.2), y, zt - .2), q, 4.4 - .5 * (i % 2), .22, ak, 81 + i, 4, y, .3)
    _terang(2.6); kamera_datar(36, 0, (0, 0, -.6)); return dict(tembus=True)
def p8_jaringan():
    """Jalur air di tumbuhan, 36 x 31,2 satuan (y 292 ke bawah kosong untuk tulisan), miring 0. Kiri: pohon kecil, tajuknya x 6 sampai 127 dan y 24 sampai 148, batangnya di x = 64, tanahnya x 10 sampai 118 dan y 206 sampai 291, akarnya sampai y = 262. Kanan: tiga lingkaran pembesar berpusat di x = 200 dengan jari-jari 42 (bingkainya sampai 46).
    y = 55, penampang daun: tulang daun berisi air dari (158, 62) ke (188, 62), rongga udara di atas stomata, celah stomata di (210, 85), udara luar di bawah y = 90. y = 150, tiga pembuluh xilem dibelah memanjang: yang tengah x 187 sampai 213, yang kecil berpusat di x = 171 dan 229. y = 245, akar: xilem di x 163 sampai 173, sel-sel akar sampai x = 200, tiga rambut akar menjulur ke kanan di y = 229, 248, dan 267, ujungnya di x 229, 234, dan 227, di antara butir tanah yang basah. x > 250 kosong."""
    return _jaringan()
def p8_stomata_tutup():
    """Lingkaran daun dari p8_jaringan pada malam hari: kedua sel penjaganya merapat, jadi stomatanya tertutup. 9,2 x 9,2 satuan (92 x 92 satuan SVG), miring 0; pusat lingkarannya di (46, 46), jadi letaknya sama dengan `jaringan` dikurangi (154, 9)."""
    return _jaringan(5.6, True)
def p8_pembanding():
    """Dua benda yang ukurannya dikenal siswa, untuk membandingkan tinggi tanaman. Dua kotak @ 5 x 9 satuan (50 x 90 satuan SVG), miring 0, keduanya berdiri di y = 88 dan berpusat di x = 25 di dalam kotaknya. 1: botol minum 600 mL, tingginya 83 (22,5 cm pada skala cabai). 2: anak dari gambar pembuka yang mendongak dan menunjuk ke kanan atas, tingginya 69 sampai puncak kepala (1,5 m pada skala pepaya)."""
    X, Z = _skala(100, 90); _botol_penyok((X(25), 0, Z(88)), s=8.3 / 4.92, isi=1)
    with Kumpul() as g: _boneka((0, 0, 1.30), (-.08, 0, 2.16), [(.63, -.26, 2.93), (.02, .64, 1.33)], [(.12, -.20, 0), (-.20, .19, 0)], .15, tunduk=-.55, s=1.0, baju='#f04a2f', celana='#2c5cb8', kulit='#b97d54', sepatu='#ffd34a', pendek=True, toleh=-.10)
    induk(g.isi, (X(75), 0, Z(88)), (0, 0, 0), 6.9 / 2.86); _lab(); kamera_datar(10, 0); return dict(tembus=True)
