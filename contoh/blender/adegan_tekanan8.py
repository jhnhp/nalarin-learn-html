"""Gambar untuk IPA 4 Kelas 8, Tekanan pada Zat. Awalan p8s_ untuk pembuka dan cerita, p8_ untuk benda alat dan diagram.
_boneka() adalah tokoh yang sama dengan orang(), tetapi letak tangan dan kakinya ditentukan langsung, jadi benda yang dipegang pasti tersentuh."""
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import kapsul, profil, cakram
from adegan_gelombang8 import halus
from adegan_campuran8 import _acak, _butiran, _gundukan, _besi, _sekop

V = Vector
_nn = lambda x, y, z=0.: noise.noise(V((x, y, z)))

# ---------- tokoh ----------
def _tekuk(a, b, p, q, ke, nama=''):
    """Letak siku atau lutut di antara a dan b; panjang ruasnya p dan q, menekuk ke arah `ke`."""
    d = b - a; L = d.length; n = d / L
    if L > (p + q) * 1.001: print('#TOKOH %s kurang panjang %.2f' % (nama, L - p - q)); return a + d * p / (p + q)
    x = (p * p - q * q + L * L) / (2 * L); k = V(ke); k = k - n * k.dot(n); return a + n * x + k.normalized() * max(0, p * p - x * x) ** .5
def _boneka(pinggul, leher, tangan, kaki, hadap=0, toleh=None, tunduk=.05, s=1, baju='#2f6fd0', celana='#33415c', rambut='#2a1d18', kulit='#c98d62', sepatu='#f2f2ee', siku=None, lutut=None, jari=None, topi=None, kuncir=False, pendek=False, panjang=False, maju=.1, buka=.52):
    """Tokoh mainan setinggi 2,8 s. pinggul dan leher: titik dunia. tangan dan kaki: (kanan, kiri) menurut si tokoh; kaki = letak telapaknya.
    hadap: arah badan (0 = ke kanan gambar, positif berlawanan jarum jam dari atas). siku, lutut, jari: arah tekukan dan arah ujung kaki kalau perlu lain."""
    u = .5 * s; H, N = V(pinggul), V(leher); F = V((cos(hadap), sin(hadap), 0)); L = V((-sin(hadap), cos(hadap), 0)); Z = V((0, 0, 1)); d = N - H
    b, c, k, sp = mat('baju', baju, .75, benjol=.15, frek=18), mat('celana', celana, .8, benjol=.15, frek=18), mat('kulit', kulit, .55, sss=.15), mat('sepatu', sepatu, .5)
    kapsul(H + d.normalized() * .1 * u, H + d * .86, .43 * u, b, .47 * u); kapsul(H - L * .13 * u, H + L * .13 * u, .40 * u, c); K = N + F * maju * u + Z * .78 * u; antara(H + d * .9, K, .17 * u, k)
    with Kumpul() as g:
        bola(.60 * u, (0, 0, 0), k, (1, .95, 1.06)); bola(.10 * u, (.60 * u, 0, -.06 * u), k); r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.635 * u, (-.12 * u, 0, .13 * u), r, (1, 1, .98), goyang=.05)
        if kuncir: bola(.3 * u, (-.78 * u, 0, .22 * u), r); kapsul((-.85 * u, 0, .15 * u), (-1.0 * u, 0, -.75 * u), .23 * u, r, .1 * u)
        for y in (-.24, .24): bola(.065 * u, (.545 * u, y * u, .02 * u), mat('mata', '#1c1512', .2))
        if topi: topi(u)
    induk(g.isi, K, (0, tunduk, hadap if toleh is None else toleh))
    for i, t in enumerate((-1, 1)):
        P, T = H + L * t * .24 * u, V(kaki[i]); f = V(jari[i]) if jari and jari[i] else F; f = f.normalized(); A = T + Z * .294 * u; q = _tekuk(P, A, 1.15 * u, 1.15 * u, lutut[i] if lutut and lutut[i] else F + L * t * .15, 'kaki')
        kapsul(P, q, .30 * u, c, .25 * u); kapsul(q, A, *((.2 * u, k, .16 * u) if pendek else (.25 * u, c, .19 * u))); o = bola(.27 * u, A + f * .15 * u - Z * .10 * u, sp, (1.55, .85, .72)); o.rotation_euler = f.to_track_quat('X', 'Z').to_euler()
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
    for i in range(n): t = 2 * i / (n - 1) - 1; r = s * (.5 + .85 * (1 - t * t)) * a.uniform(.8, 1.15); bola(r, (x + t * 2.9 * s, y + a.uniform(-.5, .5) * s, z + r * .62), m, (1.15, .8, .82), 32, goyang=.1)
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
    induk(g.isi, (4.45, -2.85, 0), skala=.92); e = _blirik()
    with Kumpul() as g:
        bubut([(0, 0), (1.0, 0), (1.12, .06), (1.26, .5), (1.3, 1.1), (1.18, 1.9), (.95, 2.6), (.80, 3.0), (.80, 3.1), (.86, 3.16), (.82, 3.2), (.76, 3.14), (0, 3.12)], e, sudut=60); bubut([(.88, 3.16), (.86, 3.24), (.55, 3.5), (.16, 3.62), (.10, 3.72), (0, 3.72)], e); bola(.2, (0, 0, 3.86), mat('kenop', '#1f2a28', .3, lapis=.6)); bubut([(1.27, .0), (1.31, .04), (1.27, .08)], mat('garis teko', '#1f2a28', .4), (0, 0, 1.06)); pipa([(1.05, 0, 1.0), (1.55, 0, 1.25), (1.8, 0, 2.0), (2.25, 0, 2.85)], .24, e, ujung=lambda q: 1.35 - .75 * q)
        pipa([(-.85, 0, 2.75), (-1.6, 0, 2.95), (-2.0, 0, 2.1), (-1.75, 0, 1.1), (-1.18, 0, .8)], .11, mat('gagang teko', '#1f2a28', .35, lapis=.6))
    induk(g.isi, (-5.75, 2.4, 0), (0, 0, -.35), .98)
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

def _bata():
    """Tiga jala bata yang dipakai berulang, supaya dinding berisi ratusan bata tetap ringan."""
    H = []
    for i, w in enumerate(('#c0603e', '#cb6d48', '#b1532f')):
        o = kubus((.6, .29, .2), (0, 0, 0), mat('bata%d' % i, w, .92, benjol=.5, frek=9, jarak=.02, ragam=.45, gelap=campur(w, '#5a2a1a', .4), frek2=3), .018, seg=2); H.append(o.data); bpy.data.objects.remove(o)
    return H
def _taruh(me, pos, rot=(0, 0, 0), s=(1, 1, 1)):
    o = bpy.data.objects.new('bata', me); kol.objects.link(o); o.location = pos; o.rotation_euler = rot; o.scale = s; return o
def _tembok(H, x0, x1, z0, baris, tepi=None, b=1, y=0, siar='#c9c2b5'):
    """Dinding bata sejajar sumbu x di antara x0 dan x1. tepi(k) = (x kiri, x kanan) baris ke-k untuk dinding yang belum jadi. Tebal .29, mukanya di y - .145."""
    a = _acak(b); m = mat('siar', siar, .95, benjol=.4, frek=12)
    for k in range(baris):
        l, r = tepi(k) if tepi else (x0, x1); x = x0 - (.32 if k % 2 else 0); z = z0 + k * .235; ada = []
        while x < r - .05:
            p, q = max(x, l), min(x + .605, r)
            if q - p > .12 and (x >= l - .33 and x + .605 <= r + .33): _taruh(H[a.randrange(3)], ((p + q) / 2, y + a.uniform(-.006, .006), z + .1), s=((q - p) / .6, 1, 1)); ada += [p, q]
            x += .64
        if ada: kubus((max(ada) - min(ada) - .02, .25, .27), ((max(ada) + min(ada)) / 2, y, z + .1), m, 0)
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
