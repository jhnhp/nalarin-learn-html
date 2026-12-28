"""Adegan IPA 5 Kelas 8, Gelombang dan Cahaya: k8s_* gambar pembuka 1440 x 760, k8_* benda untuk alat dan diagram."""
import math
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import orang
from adegan_sampul8 import _siang, _padang, _pepohonan, _meja, _dinding, _tokoh, _pakai, _angka, BERDIRI
import adegan_kelas8 as k8
from kit import _dasar as kit_dasar, _jenjang as kit_jenjang

def _cerah(arah=(.5, .55, -.72), kuat=3.2, bawah='#a9c0a0'):
    """Langit biru cerah. Yang dilihat kamera sedikit lebih terang daripada cahaya yang jatuh ke benda."""
    langit([(-1, bawah), (0, '#eaf6ff'), (.14, '#b5dcfb'), (1, '#4a94de')], .8, ([(-1, bawah), (0, '#cfe8ff'), (.12, '#8ec7fa'), (.5, '#4f9be8'), (1, '#2f7fd6')], 1.1)); matahari(arah, kuat, '#ffe9c4', 2)
halus = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(max(0, min(1, (x - a) / (b - a))))

# ---------- gambar pembuka ----------
def _ayunan(x, H, L, ayun, baju, dudukan, tiang, **w):
    """Rangka ayunan dilihat dari samping: palang di ketinggian H, tali sepanjang L, terayun sebesar `ayun`."""
    b = mat('tiang' + tiang, tiang, .4, lapis=.5)
    for y in (-1.25, 1.25): [antara((x + s * .3 * H, y, 0), (x, y, H), .11, b) for s in (-1, 1)]; antara((x - .165 * H, y, .45 * H), (x + .165 * H, y, .45 * H), .07, b)
    antara((x, -1.45, H), (x, 1.45, H), .13, b)
    with Kumpul() as g:
        t = mat('tali ayunan', '#e8d9b8', .8)
        for y in (-.42, .42): antara((0, y, 0), (0, y, -L), .035, t); bola(.09, (0, y, 0), mat('cincin', '#8a93a3', .3, logam=1), seg=16)
        kubus((.62, 1.05, .1), (0, 0, -L), mat('dudukan' + dudukan, dudukan, .5, lapis=.4), .04)
        with Kumpul() as k: orang({'leher': (-.22, 1.72), 'siku': [(.42, .95), (.42, .95)], 'tangan': [(.12, 1.62), (.12, 1.62)], 'lutut': [(1.02, .05), (1.02, -.02)], 'kaki': [(1.5, -.95), (1.42, -1.02)], 'tunduk': .1}, baju, **w)
        induk(k.isi, (0, 0, -L + .27), (0, 0, 0), .5)
    induk(g.isi, (x, 0, H), (0, -ayun, 0))
def k8s_ayunan():
    """Dua ayunan: tali panjang di kiri dan tali pendek di kanan."""
    _ayunan(-3.4, 6.5, 5.5, .42, '#f0a02e', '#2f62d9', '#d9493a', kuncir=True, kulit='#a86f48', rambut='#17130f'); _ayunan(3.7, 3.9, 2.95, -.5, '#2f62d9', '#d9493a', '#37a06b', celana='#24407c')
    kubus((30, 6.5, .12), (0, .3, -.02), mat('pasir', '#e9d3a0', .95, benjol=.3, frek=16), .05); _padang(z=-.12); _pepohonan(); [bola(r, (x, y, r * .5), mat('semak', '#6aa54e', .9, benjol=.7, frek=4, jarak=.1), goyang=.2, seg=28) for x, y, r in ((-9.6, 5, .9), (-8.4, 5.4, .7), (8.8, 5.2, .8), (9.9, 5, 1.0))]
    _cerah(); kamera((-1.6, -15.2, 4.2), (.1, 0, 3.15), 35); return dict(terang=.1)

def _bola_pantai(r, pos, rot):
    P = [(r * sin(pi * i / 24), -r * cos(pi * i / 24)) for i in range(25)]
    with Kumpul() as g:
        for i, w in enumerate(('#d9493a', '#fbf6ea', '#2f62d9', '#fbf6ea', '#f0b42e', '#fbf6ea')): bubut(P, mat('bola pantai' + w, w, .3, lapis=.6), a0=i * pi / 3, a1=(i + 1) * pi / 3, seg=14, tutup=False)
        for s in (-1, 1): silinder(r * .14, .02, (0, 0, s * r * .995 - .01), mat('pentil', '#fbf6ea', .4), .005)
    return induk(g.isi, pos, rot)
def _ombak(x, y): return -.55 * halus(-3.1, -4.3, y) + halus(130, 45, y) * .34 * halus(-3.2, 2, y) * sin(2 * pi * (y + .5 * sin(x * .22)) / 4.6) + .07 * noise.noise(Vector((x * .5, y * .8, 0))) + .03 * noise.noise(Vector((x * 2, y * 2.4, 3)))
def k8s_ombak():
    """Bola pantai terapung di laut, ombaknya berjalan ke pantai tempat seorang anak berdiri."""
    lembar(lambda u, v: ((u - .5) * (40 + 260 * v), -4.3 + 184 * v ** 2.1, _ombak((u - .5) * (40 + 260 * v), -4.3 + 184 * v ** 2.1)), 260, 560, mat('laut', '#1f86b4', .07, lapis=.7, benjol=.35, frek=5, jarak=.04)); kubus((200, 200, .1), (0, 270, -.12), mat('laut', '#1f86b4', .07, lapis=.7, benjol=.35, frek=5, jarak=.04), 0); kubus((90, 24, .1), (0, -2, -.75), mat('dasar pantai', '#d9c088', .95), 0)
    pasir = lambda x, y: .34 - .5 * halus(-7, -2.4, y) + .04 * noise.noise(Vector((x * .7, y * .9, 2))); lembar(lambda u, v: ((u - .5) * 60, -14 + 13 * v, pasir((u - .5) * 60, -14 + 13 * v)), 200, 90, mat('pasir pantai', '#ecd5a0', .95, benjol=.35, frek=14))
    def buih(u, v): x = (u - .5) * 60; y = -3.35 + .4 * noise.noise(Vector((x * .5, 1, 0))) + v * (.55 + .4 * noise.noise(Vector((x * .8, 5, 0)))); return (x, y, max(pasir(x, y), _ombak(x, y) if y > -3.2 else -9) + .012 + .03 * sin(pi * v))
    lembar(buih, 400, 8, mat('buih', '#ffffff', .9))
    _bola_pantai(.85, (1.5, 3.2, .46), (.5, .35, .2)); _tokoh(-3.15, -4.0, '#37a06b', '#f0a02e', putar=1.1, s=1.0, pose=dict(BERDIRI, siku=[(.45, 1.55), (-.1, .95)], tangan=[(.95, 2.0), (-.02, .12)])).location.z = 1.33 + .1
    with Kumpul() as g: _pakai(k8.k8_perahu, (0, 0, 0)); antara((-.4, 0, 0), (-.4, 0, 6.2), .12, kayu('tiang layar', '#c98d52', '#965f33', 1, 'Z')); jala('layar', [(-.2, 0, 1.6), (4.2, 0, 1.9), (-.2, 0, 6.0)], [(0, 1, 2)], mat('kain layar', '#fbf6ea', .8), halus=False)
    induk(g.isi, (12.5, 26, .5), (0, 0, .1), .42); _cerah((.5, .55, -.62), 3.2, '#d9c9a4'); kamera((-.6, -12.4, 3.2), (.1, 2, 1.0), 34); return dict(terang=.1)

def k8s_tali_ombak():
    """Dua anak memegang ujung tali panjang; tiga bukit gelombang berjalan di sepanjang tali."""
    p = dict(BERDIRI, leher=(.12, 1.75), siku=[(.62, .95), (-.1, .95)], tangan=[(1.35, 1.05), (-.02, .12)], lutut=[(.35, -1.1), (-.25, -1.12)], kaki=[(.3, -2.3), (-.5, -2.25)]); _tokoh(-5.9, 0, '#d9493a', putar=0, s=1.25, pose=p); _tokoh(5.9, 0, '#2f62d9', '#7a4a1a', putar=pi, s=1.25, pose=p, kuncir=True, kulit='#a86f48', rambut='#17130f')
    A, B = -5.9 + 1.35 * .625, 5.9 - 1.35 * .625; y = -.33; pipa([(A + (B - A) * i / 120, y + (2 * .33) * i / 120, 2.32 + .74 * halus(0, .06, i / 120) * halus(0, .06, 1 - i / 120) * sin(2 * pi * 3 * i / 120)) for i in range(121)], .085, mat('tali', '#f0962e', .7, benjol=.6, frek=22, jarak=.03))
    _padang('#9ac273', '#7dab58'); _pepohonan(); _cerah(); kamera((-1.2, -13.8, 3.3), (0, 0, 2.05), 35); return dict(terang=.1)

def _bambu(r, h, m, ruas=(), pos=(0, 0, 0)):
    """Tabung bambu dengan buku-buku di ketinggian `ruas`."""
    P = [(0, 0), (r * .9, 0), (r, .03)]
    for z in ruas: P += [(r, z - .07), (r * 1.1, z - .02), (r * 1.1, z + .02), (r, z + .07)]
    return bubut(P + [(r, h - .02), (r * .93, h), (0, h)], m, pos, seg=40)
def _angklung(x, s, m, gelap):
    """Satu angklung setinggi 4 s: rangka tiga tiang dan dua tabung bersuara yang ujung atasnya dipotong seperti lidah."""
    with Kumpul() as g:
        antara((-1.05, 0, 0), (1.15, 0, 0), .14, m); [antara((a, 0, 0), (a, 0, h), .05, gelap) for a, h in ((-.9, 4.0), (.22, 4.0), (1.0, 2.9))]; antara((-1.0, 0, 3.85), (.35, 0, 3.85), .05, gelap); antara((.1, 0, 2.75), (1.12, 0, 2.75), .05, gelap)
        for a, r, h in ((-.36, .3, 3.5), (.62, .2, 2.45)):
            _bambu(r, h * .5, m, (h * .06, h * .3), (a, -.05, .22)); bubut([(r, 0), (r, h * .5), (r * .82, h * .5), (r * .82, 0)], m, (a, -.05, .22 + h * .49), a0=.05, a1=pi - .05, seg=28); kubus((r * 1.2, .06, .1), (a, -.05, .15), gelap, .02)
    return induk(g.isi, (x, 0, 0), (0, 0, 0), s)
def k8s_angklung():
    """Tujuh angklung berjajar dari yang besar sampai yang kecil di gantungan kayu."""
    m = mat('bambu', '#e3bf72', .42, lapis=.4, ragam=.35, gelap='#c79a4c', frek=3); d = mat('bambu tua', '#9a6a34', .5, lapis=.3); k = kayu('gantungan', '#8a5a38', '#5d3a22', .8, 'X', .4, .3); x = -5.6
    for i in range(7):
        s = .98 * .86 ** i; a = x + 1.12 * s; o = _angklung(a, s, m, d); o.location.z = 4.62 - 3.85 * s; pipa([(a - .3 * s, -.02, 4.62 - .02), (a - .3 * s, 0, 4.98), (a - .3 * s, .16, 4.98), (a - .3 * s, .12, 4.6)], .035, mat('rotan', '#7a4a24', .7)); x = a + 1.24 * s
    antara((-6.5, .06, 4.86), (6.5, .06, 4.86), .13, k)
    for s in (-1, 1): antara((s * 6.2, .06, 0), (s * 6.2, .06, 5.35), .15, k); kubus((.5, 2.2, .22), (s * 6.2, .06, .11), k, .08)
    kubus((40, 6, .5), (0, .8, -.2), kayu('panggung', '#c98d52', '#965f33', .5, 'X', .4, .3), .04); _dinding('#2f7f86', '#7d5a3c', 3.6); lampu((0, -5, 9), 700, 2.5, '#ffdca0', (0, 0, 2.5)); kamera((-1.0, -14.2, 3.4), (0, 0, 2.62), 37); return dict(terang=.1)

def _kapal(m='#d9493a'):
    """Kapal riset menghadap kanan, panjang 8 satuan, garis airnya di z = 0."""
    N = 40; l = mat('lambung' + m, m, .35, lapis=.5); p = mat('putih kapal', '#f7f5ee', .4, lapis=.4); g = mat('kaca kapal', '#22344f', .08, lapis=1); b = mat('biru kapal', '#24407c', .4, lapis=.4); f = lambda t: (1 - max(0, t) ** 2.6) * (1 - .25 * max(0, -t) ** 6)
    def badan(u, v): t = 2 * u - 1; a = pi * v; w = 1.05 * f(t) + .02; at = 1.0 + .5 * max(0, t) ** 2; return (4 * t + .5 * max(0, t) * abs(cos(a)), -w * cos(a), at - (at + .75) * sin(a) ** .55)
    lembar(badan, N, 20, l, tebal=.08); lembar(lambda u, v: (-3.95 + 7.6 * u, (2 * v - 1) * 1.0 * f(2 * u - 1), .82 + .36 * max(0, 2 * u - 1) ** 2), 30, 4, mat('geladak', '#c9a878', .7)); pipa([(x, y - .03, z) for x, y, z in (badan(i / 40, 0) for i in range(41))], .07, p)
    kubus((3.0, 1.5, .95), (-.9, 0, 1.3), p, .12); kubus((1.9, 1.35, .8), (-.55, 0, 2.15), p, .12); kubus((1.5, 1.4, .34), (-.4, 0, 2.24), g, .05); kubus((2.1, 1.5, .1), (-.55, 0, 2.6), b, .04); [silinder(.17, .06, (x, -.78, 1.36), g, .02, (pi / 2, 0, 0), 24) for x in (-1.9, -1.2, -.5, .2)]
    antara((-1.0, 0, 2.6), (-1.0, 0, 4.0), .06, b); antara((-1.4, 0, 3.4), (-.6, 0, 3.4), .04, b); bola(.2, (-1.0, 0, 4.05), p, (1, 1, .6)); silinder(.24, .9, (-2.0, 0, 1.7), b, .05); silinder(.26, .22, (-2.0, 0, 2.3), l, .03)
    antara((-3.2, 0, .9), (-3.2, 0, 2.2), .07, mat('derek', '#f0b42e', .4, lapis=.4)); antara((-3.2, 0, 2.15), (-4.4, 0, 2.6), .06, mat('derek', '#f0b42e', .4, lapis=.4))
def _dasar(x, y=0): return -6.6 + 1.7 * math.exp(-((x + 7.5) / 3.6) ** 2) + 2.0 * math.exp(-((x - 9.6) / 3.0) ** 2) - 1.5 * math.exp(-((x - 4.0) / 1.7) ** 2) + .35 * noise.noise(Vector((x * .8, y * .6, 1))) + .16 * noise.noise(Vector((x * 2.4, y * 2, 4)))
def _ikan(x, y, z, s, w, arah=1):
    m = mat('ikan' + w, w, .4, lapis=.4)
    with Kumpul() as g: bola(.38, (0, 0, 0), m, (1.6, .5, .85), 24); jala('ekor', [(-.5, 0, 0), (-1.0, 0, .36), (-1.0, 0, -.36)], [(0, 1, 2)], m, halus=False); jala('sirip', [(.1, 0, .28), (-.35, 0, .62), (-.35, 0, .2)], [(0, 1, 2)], m, halus=False); bola(.06, (.36, -.16, .08), mat('mata', '#1c1512', .3), seg=10)
    return induk(g.isi, (x, y, z), (0, 0, 0 if arah > 0 else pi), s)
def k8s_sonar():
    """Kapal riset di permukaan laut yang dibelah, dengan dasar laut yang naik turun jauh di bawahnya."""
    lembar(lambda u, v: ((u - .5) * 40, -.02 + 7 * v, _dasar((u - .5) * 40, 7 * v)), 260, 40, mat('dasar laut', '#b98d5c', .95, ragam=.5, gelap='#8a6640', frek=2, benjol=.6, jarak=.08)); lembar(lambda u, v: ((u - .5) * 40, -.02, -12 + (12 + _dasar((u - .5) * 40, 0)) * v), 260, 6, mat('potongan', '#9a6c3c', .95, ragam=.6, gelap='#6f4a26', frek=1.4))
    kubus((60, .2, 30), (0, 8.6, -15.05), pijar('laut dalam', '#1d6ea3', .55), 0); kubus((60, 9, 9.4), (0, 4.53, -4.72), mat('air laut', '#2f9bd0', 1, alfa=.2), 0); lembar(lambda u, v: ((u - .5) * 60, -.12 + 40 * v ** 1.6, .09 * sin((u - .5) * 60 * 1.3 + 3 * v) + .05 * noise.noise(Vector((u * 50, v * 20, 0)))), 300, 60, mat('muka laut', '#3aa3d6', .08, lapis=.7, benjol=.3, frek=5, jarak=.04))
    with Kumpul() as g: _kapal()
    induk(g.isi, (-1.6, 2.4, .1), (0, 0, 0), .82); [_ikan(*a) for a in ((-6.2, 1.2, -2.3, .7, '#f0962e', 1), (-7.6, 1.6, -2.9, .55, '#f0b42e', 1), (6.3, 1.0, -2.0, .75, '#e2574b', -1), (7.7, 1.4, -2.7, .55, '#f7d76a', -1), (1.6, 2.0, -3.9, .5, '#fbf6ea', 1))]
    _cerah((.4, .6, -.8), 3.0, '#2a6f9d'); lampu((0, -9, -2), 500, 8, '#bfe3ff', (0, 1, -5)); kamera((0, -21.5, -.6), (0, 0, -2.55), 34); return dict(terang=.1)

def k8s_danau():
    """Gunung dan pepohonan tercermin di danau. Air di kiri tenang, air di kanan beriak."""
    def gunung(u, v):
        x, y = -2 + (u - .5) * 130, 46 + 60 * v; r = math.hypot(x + 7, y - 78); h = 25 * math.exp(-(r / 17) ** 1.15) + 9 * math.exp(-((x - 30) / 15) ** 2 - ((y - 74) / 13) ** 2) + 7 * math.exp(-((x + 42) / 13) ** 2 - ((y - 72) / 12) ** 2); q = Vector((x * .09, y * .09, 0)); return (x, y, h * (1 + .22 * noise.noise(q * 2.2)) + 1.5 * noise.noise(q * 4) * min(1, h / 5) - 1.0)
    m, n, l, p = kit_dasar('gunung'); k = n.new('ShaderNodeTexCoord'); z = n.new('ShaderNodeSeparateXYZ'); t = n.new('ShaderNodeMapRange'); t.inputs[1].default_value = 0; t.inputs[2].default_value = 24; l.new(k.outputs['Object'], z.inputs[0]); l.new(z.outputs['Z'], t.inputs[0]); r = kit_jenjang(n, [(0, '#5e8f6a'), (.28, '#6f9488'), (.6, '#7f8fae'), (1, '#a9a3b8')]); l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .95
    lembar(gunung, 240, 110, m); random.seed(5)
    lembar(lambda u, v: ((u - .5) * 110, 26 + 22 * v, 2.6 * halus(0, .5, v) + .5 * noise.noise(Vector((u * 30, v * 4, 1))) - .25), 160, 20, mat('tepi hutan', '#5a8a4c', .95, ragam=.5, gelap='#3f6b3a', frek=1.2))
    for i in range(46): x = -46 + 2.05 * i + random.uniform(-.6, .6); y = random.uniform(28, 38); cemara(x, y, 2.2 * halus(26, 37, y) - .3, random.uniform(3.6, 6.4), random.choice(('#3f6b45', '#4b7a48', '#35604a')))
    def air(u, v): x, y = (u - .5) * 90, -13 + 43 * v ** 1.4; a = .045 * halus(-.6, 3.2, x + .16 * (y + 6)) * halus(16, 4, y); return (x, y, a * (sin(4.2 * y + 1.6 * sin(.9 * x)) + .8 * sin(2.9 * x + 3.1 * y) + noise.noise(Vector((x * 1.6, y * 2.2, 0)))))
    lembar(air, 420, 420, mat('danau', '#1f4a63', .015, lapis=1))
    k = kayu('dermaga kecil', '#c98d52', '#965f33', .8, 'X', .5, .2); [kubus((1.7, .42, .1), (-5.0, -9.5 + .47 * i, .42), k, .02) for i in range(12)]; [antara((-5.0 + s * .75, y, -.8), (-5.0 + s * .75, y, .75), .09, k) for s in (-1, 1) for y in (-6.6, -4.2)]
    w = [(-1, '#5c7f8c'), (0, '#ffe3c2'), (.1, '#fbd9c4'), (.3, '#a8cdf0'), (1, '#4a86cf')]; langit(w, .9, (w, 1.15)); matahari((-.75, .5, -.42), 3.0, '#ffd9a8', 3); kamera((0, -14.6, 1.9), (0, 10, 2.1), 30); return dict(terang=.15)

def _sendok(x, z, m, cekung, s=1):
    """Sendok tegak menghadap kamera. cekung: bagian dalamnya yang menghadap ke depan."""
    a, b, d = 1.02, 1.42, .43; t = 1 if cekung else -1; q0 = -.25
    with Kumpul() as g:
        P = [[(a * u * cos(2 * pi * v + q0) * (1 + .07 * u * sin(2 * pi * v + q0)), t * d * (1 - u * u), b * u * sin(2 * pi * v + q0)) for v in [j / 160 for j in range(160)]] for u in [i / 60 for i in range(1, 61)]]; v = [(0, t * d, 0)] + [q for r in P for q in r]; f = [(0, 1 + j, 1 + (j + 1) % 160) for j in range(160)] + [(1 + 160 * i + j, 1 + 160 * (i + 1) + j, 1 + 160 * (i + 1) + (j + 1) % 160, 1 + 160 * i + (j + 1) % 160) for i in range(59) for j in range(160)]; o = jala('mangkuk sendok', v, f, m, sudut=0); c = o.modifiers.new('t', 'SOLIDIFY'); c.thickness = .05; c.offset = 0
        lembar(lambda u, v: ((v - .5) * (.34 + .1 * u ** 3 + .42 * (1 - u) ** 7), t * (-.02 + .3 * sin(pi * u)) * .6 - t * .06 * (1 - (2 * v - 1) ** 2), -1.34 - 3.4 * u), 60, 14, m, tebal=.07)
    return induk(g.isi, (x, 0, z), (0, 0, 0), s)
def _wajah_pantulan(pos):
    """Tokoh besar di samping kamera. Yang terlihat di gambar hanya pantulannya di sendok."""
    with Kumpul() as g:
        k = mat('kulit pantul', '#d99a68', .6); r = mat('rambut pantul', '#1d1410', .7); b = mat('baju pantul', '#e8452c', .7); bola(1, (0, 0, 0), k, (1, .95, 1.08)); bola(1.05, (0, .16 * -1, .2), r, (1, 1, 1)); bola(1.0, (0, .2, -.12), k, (.98, .92, 1.0))
        for s in (-1, 1): bola(.13, (s * .36, 1.08, .12), mat('mata pantul', '#120c0a', .3)); bola(.2, (s * 1.0, .1, -.05), k)
        pipa([(-.34, 1.1, -.36), (0, 1.17, -.5), (.34, 1.1, -.36)], .055, mat('mulut', '#7d2320', .5)); kapsul_((-0, -.1, -1.2), (0, -.1, -3.0), 1.25, b); [kapsul_((s * 1.2, 0, -1.7), (s * 1.9, .3, .4 if s > 0 else -3), .3, k if s > 0 else b) for s in (-1, 1)]; bola(.36, (1.9, .3, .6), k)
    return induk(g.isi, pos, (0, 0, 0), 1)
def kapsul_(p, q, r, m): antara(p, q, r, m, tumpul=r * .4); bola(r, p, m, seg=28); bola(r, q, m, seg=28)
def k8s_sendok():
    """Dua sendok mengkilap: bagian luarnya di kiri, bagian dalamnya di kanan. Pantulannya dihitung Blender."""
    m = mat('baja', '#dfe3ea', .03, logam=1); _sendok(-2.15, 3.35, m, False, 1.5); _sendok(2.15, 3.35, m, True, 1.5); w = _wajah_pantulan((0, -7.4, 5.9)); w.scale = (1.5,) * 3; w.rotation_euler = (-.32, 0, 0)
    [setattr(o, 'visible_camera', False) for o in w.children]; [setattr(o, 'visible_shadow', False) for o in w.children]
    k = kayu('dudukan', '#d9a566', '#a9743f', .8, 'X', .45, .3); kubus((7.4, 1.7, .9), (0, 0, .2), k, .12); kubus((40, 16, .4), (0, 0, -.44), kayu('meja', '#e3bd8c', '#c79a64', .5, 'X', .4, .25), .05); kubus((60, .3, 26), (0, 7, 9), mat('dinding biru', '#4f7fc4', .95), 0); kubus((60, .3, 26), (0, -22, 9), mat('dinding belakang', '#f4e7cf', .95), 0)
    for x in (-9, 9): kubus((4.2, .1, 5.2), (x, -21.7, 8), pijar('jendela', '#dff0ff', 3.2), 0)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .7); lampu((-7, -9, 11), 1500, 3, '#fff0d8', (0, 0, 3)); lampu((8, -8, 7), 500, 4, '#dbe8ff', (0, 0, 3)); kamera((0, -14.6, 3.5), (0, 0, 2.72), 43); return dict(terang=.05)

def _gelas_air(pos, r, h, isi, m=None):
    """Gelas kaca lurus. isi: tinggi airnya, 0 berarti kosong."""
    x, y, z = pos; k = m or kaca('kaca gelas', '#fbfdff', 0, 1.5); tanpa_bayang(wadah(r, h, r * .07, k, pos, dasar=r * .16, bulat=r * .12)); m = mat('bayang gelas', '#ffffff', 1, alfa=.12); m.surface_render_method = 'BLENDED'
    if isi: tanpa_bayang(silinder(r * .925, isi, (x, y, z + r * .165), kaca('air minum', '#f4fbff', 0, 1.333), .006))
def k8s_sedotan():
    """Sedotan bergaris di gelas berisi air. Patahannya di permukaan air dihitung Blender."""
    _gelas_air((0, 0, 0), 1.55, 4.3, 2.75); A, B = Vector((-1.05, .1, .34)), Vector((2.1, -.25, 6.6)); m = [mat('sedotan%d' % i, w, .35, lapis=.5) for i, w in enumerate(('#e2382e', '#fdfaf2'))]
    for i in range(18): antara(tuple(A + (B - A) * i / 18), tuple(A + (B - A) * (i + 1) / 18), .17, m[i % 2], tumpul=0)
    for i, (x, y, r) in enumerate(((-3.9, 1.2, .72), (-3.0, .2, .62))): bola(r, (x, y, r), mat('jeruk nipis', '#8cc63f', .45, benjol=.4, frek=20, lapis=.3), (1.12, 1, 1))
    for x, y, r in ((3.5, .4, .25), (4.3, -.2, .1)): silinder(.72, .16, (x, y, 0), mat('kulit', '#7ab833', .5), .02); silinder(.63, .17, (x, y, 0), mat('daging', '#e3f2a4', .4, sss=.3), .01); [kubus((.03, .6, .012), (x + .3 * sin(a), y + .3 * cos(a), .172), mat('sekat', '#f8fce8', .6), 0, (0, 0, -a)) for a in [pi / 4 * j for j in range(8)]]
    kubus((40, 24, .4), (0, 5, -.2), kayu('meja minum', '#e3bd8c', '#c79a64', .5, 'X', .4, .25), .05); kubus((60, .3, 26), (0, 9, 9), mat('dinding kuning', '#f2c45a', .95), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .8); lampu((-7, -7, 10), 1300, 3.5, '#fff0d8', (0, 1, 1)); lampu((8, -4, 7), 420, 5, '#dbe8ff', (0, 1, 1)); kamera((-.4, -14.5, 3.7), (.25, 0, 2.85), 41); return dict(terang=.1)

def _panah_papan(x, y, z, u, m):
    """Panah ke kanan setebal papan, panjangnya 2u."""
    jala('panah', [(x + a * u, y, z + b * u) for a, b in ((-1, -.21), (.12, -.21), (.12, -.55), (1, 0), (.12, .55), (.12, .21), (-1, .21))], [tuple(range(7))], m, halus=False)
def k8s_panah():
    """Dua kartu berpanah sama, masing-masing di belakang sebuah gelas. Gelas kanan berisi air, jadi panahnya terlihat terbalik."""
    m = mat('panah', '#e2382e', .7); p = mat('kartu', '#fdfaf2', .9)
    for x, isi in ((-3.0, 0), (3.0, 4.0)): _gelas_air((x, 0, 0), 1.6, 4.7, isi); kubus((4.6, .08, 4.2), (x * 1.28, 5.2, 2.6), p, .04); _panah_papan(x * 1.28, 5.13, 2.6, 1.25, m); [kubus((.3, 1.2, .5), (x * 1.28 + s * 1.7, 5.3, .25), kayu('kaki kartu', '#a8703f', '#6b4123', .8, 'Y'), .05) for s in (-1, 1)]
    kubus((40, 30, .4), (0, 5, -.2), kayu('meja minum', '#e3bd8c', '#c79a64', .5, 'X', .4, .25), .05); kubus((60, .3, 26), (0, 12, 9), mat('dinding hijau', '#3f9a7e', .95), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .8); lampu((-7, -7, 11), 1500, 3.5, '#fff0d8', (0, 2, 1)); lampu((8, -4, 8), 520, 5, '#dbe8ff', (0, 2, 1)); lampu((0, 1.5, 9), 420, 3, '#fff6e4', (0, 5, 2)); kamera((0, -17.5, 3.3), (0, 0, 2.5), 40); return dict(terang=.1)

def k8s_kacamata():
    """Papan huruf yang kabur di kejauhan. Lewat lensa kacamata, hurufnya terlihat tajam."""
    K = Vector((0, -9.0, 2.7)); y0 = 7.0; t = (0 - K.y) / (y0 - K.y); h = mat('huruf papan', '#171c2c', .8); R = 1.42; b = mat('bingkai kacamata', '#2f62d9', .25, lapis=.9)
    kubus((30, .1, 14), (0, y0, 2.7), mat('papan huruf', '#fdfdf8', .9), .03); H = [((j - 5) * 1.58, 2.7 + (3 - i) * 1.5, c) for i, r in enumerate(('XKLVHEPTZNA', 'TNEAKVLHXPR', 'LRHEKNTAVFZ', 'VAZTNRPHFKE', 'NKFVLAEXTHP', 'EXPRTZHKNLV', 'KHTLXAVPEZR')) for j, c in enumerate(r)]
    for x, z, c in H: teks(c, 1.2, (x, y0 - .07, z), h)
    for s in (-1, 1):
        cx = s * 1.78; L = [(cx + R * 1.1 * math.copysign(abs(cos(a)) ** .8, cos(a)), .0, 2.7 + R * .92 * math.copysign(abs(sin(a)) ** .8, sin(a))) for a in [2 * pi * i / 48 for i in range(48)]]; pipa(L, .13, b, siklik=True); jala('lensa', [(cx, .02, 2.7)] + [(x, .02, z) for x, _, z in L], [(0, i + 1, (i + 1) % 48 + 1) for i in range(48)], mat('papan lewat lensa', '#fbfdff', .9), halus=False)
        for x, z, c in H:
            q = K + (Vector((x, y0, z)) - K) * t
            if abs(q.x - cx) < R * 1.1 - .3 and abs(q.z - 2.7) < R * .92 - .2: teks(c, 1.2 * t, (q.x, -.01, q.z), h)
        pipa([(s * (1.78 + R * 1.1), 0, 3.1), (s * 3.75, .1, 3.2), (s * 3.95, 1.2, 3.2), (s * 4.0, 4.4, 2.9)], .12, b)
    pipa([(-.24, 0, 2.95), (0, -.06, 3.12), (.24, 0, 2.95)], .12, b)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .9); lampu((-7, -8, 10), 1300, 4, '#fff0d8', (0, 3, 3)); lampu((8, -6, 7), 600, 5, '#dbe8ff', (0, 3, 3)); lampu((0, 2, 9), 700, 5, '#ffffff', (0, 7, 3)); kamera(tuple(K), (0, 0, 2.7), 39, .13, (0, 0, 2.7)); return dict(terang=.1)

# ---------- cerita penemuan (1200 x 800) ----------
def _meja_tua(): kubus((40, 24, .4), (0, 6, -.2), kayu('meja tua', '#8a5a38', '#56361f', .5, 'X', .5, .2), .05)
def k8s_cerita_euclid():
    """Gulungan papirus bergambar mata, garis lurus, dan sebuah kendi; di sebelahnya kendi sungguhan."""
    k = mat('papirus', '#e6cd96', .9, benjol=.4, frek=14, ragam=.25, gelap='#cdb078'); t = mat('tinta', '#3b2616', .9); lembar(lambda u, v: ((u - .5) * 9.4, (v - .5) * 5.0, .03 + .55 * (abs(u - .5) * 2) ** 9), 80, 8, k, (0, -.4, 0), (0, 0, .04))
    for s in (-1, 1): silinder(.42, 5.3, (s * 4.75, -3.05 + s * .19, .5), k, .05, (-pi / 2, 0, .04)); silinder(.12, 6.0, (s * 4.75, -3.4 + s * .19, .5), kayu('batang gulungan', '#8a5a38', '#5d3a22', 1, 'Z'), .04, (-pi / 2, 0, .04))
    q = lambda x, y: (x, y - .4, .062); garis = lambda P, r=.035: pipa([q(*p) for p in P], r, t)
    garis([(-3.4, 0), (-2.9, .42), (-2.3, .5), (-1.75, .3), (-1.35, 0)]); garis([(-3.4, 0), (-2.9, -.4), (-2.3, -.48), (-1.75, -.3), (-1.35, 0)]); silinder(.27, .012, q(-2.1, 0), t, .002); silinder(.4, .008, q(-2.1, 0), mat('iris', '#8a5a2c', .9), .002)
    for i in range(5): z = (i - 2) * .62; antara(q(-1.3, 0), q(2.35 - .1 * abs(i - 2), z), .022, t)
    garis([(2.55, -1.45), (3.35, -1.45), (3.75, -.6), (3.6, .3), (3.15, .7), (3.2, 1.3), (3.45, 1.45), (2.45, 1.45), (2.7, 1.3), (2.75, .7), (2.3, .3), (2.15, -.6), (2.55, -1.45)], .04)
    bubut([(0, 0), (.62, 0), (.7, .1), (1.25, 1.1), (1.3, 1.75), (.95, 2.6), (.5, 3.05), (.46, 3.6), (.72, 3.9), (.66, 3.95), (.4, 3.65), (0, 3.6)], mat('kendi', '#b9592f', .5, lapis=.25), (3.1, 4.0, 0)); [silinder(r, .07, (3.1, 4.0, z), mat('hiasan', '#2c1a12', .5), .02) for z, r in ((1.42, 1.305), (1.9, 1.29))]
    silinder(.5, .55, (-3.6, 3.7, 0), mat('pelita', '#a9713f', .6), .12); bola(.17, (-3.25, 3.35, .78), pijar('api', '#ffb04a', 14), (.8, .8, 1.5)); titik((-3.25, 3.2, 1.2), 160, '#ffab52', .15); _meja_tua(); kubus((60, .3, 26), (0, 10, 9), mat('dinding batu', '#b79a72', .95, ragam=.3, gelap='#98794f', frek=2), 0)
    langit([(-1, '#6b5340'), (0, '#c9a878'), (1, '#e8d2ac')], .4); lampu((-6, -7, 10), 1500, 3, '#ffe6c0', (0, 0, 0)); kamera((-.4, -9.8, 8.6), (.05, .5, .5), 38); return dict(terang=.3)
def _lampion(x, y, z, w='#ffc46b'):
    k = mat('kuningan lampu', '#b9832f', .3, logam=1); silinder(.42, .12, (x, y, z - .62), k, .03); silinder(.42, .1, (x, y, z + .5), k, .03); bubut([(.4, 0), (.1, .34), (0, .36)], k, (x, y, z + .6)); [antara((x + .37 * cos(a), y + .37 * sin(a), z - .52), (x + .37 * cos(a), y + .37 * sin(a), z + .52), .03, k) for a in [pi / 3 * i for i in range(6)]]; bola(.2, (x, y, z - .15), pijar('api lampu', '#ffb04a', 26), (.8, .8, 1.5)); antara((x, y, z + .95), (x, y, 6.6), .025, k); titik((x, y, z), 130, w, .15)
def k8s_cerita_kamar():
    """Ruang gelap dibelah dari samping. Dua lampu di luar, satu lubang di dinding, dan dua bercak cahaya di dinding dalam."""
    d = mat('dinding kamar', '#c9ad84', .95, ragam=.25, gelap='#ab8c60', frek=2); g = mat('dalam kamar', '#6b5a49', .95); z0 = 2.7
    for u, p in (((.45, 6, 2.55), (-.6, 1.5, 1.275)), ((.45, 6, 3.4), (-.6, 1.5, 4.55)), ((.45, 2.85, .3), (-.6, -.05, z0)), ((.45, 2.85, .3), (-.6, 3.1, z0))): kubus(u, p, d, .02)
    kubus((.45, 6, 6.25), (6.0, 1.5, 3.12), g, .02); kubus((6.2, 6, .4), (2.7, 1.5, 6.4), d, .02); kubus((6.2, .3, 6.2), (2.7, 4.5, 3.1), g, .02); kubus((40, 14, .4), (0, 3, -.2), mat('lantai batu', '#a58a63', .95, ragam=.35, gelap='#84693f', frek=1.5), 0)
    for x, z, w in ((-6.0, 4.2, '#ffcf7a'), (-4.2, 1.75, '#ffcf7a')):
        _lampion(x, 1.52, z, w); q = z0 + (z0 - z) * (5.75 + .6) / (-.6 - x); silinder(.34, .03, (5.75, 1.52, q), pijar('bercak', '#ffd98a', 9), .005, (0, pi / 2, 0)); o = antara((x + .2, 1.52, z - (z - z0) * .04), (5.72, 1.52, q), .035, pijar('berkas', '#ffcf7a', 1.6)); o.visible_shadow = False
    antara((-7.0, 1.5, 6.6), (-.6, 1.5, 6.6), .09, kayu('palang lampu', '#8a5a38', '#5d3a22', 1, 'X')); o = _tokoh(2.6, 2.6, '#2f8f8a', '#e9dfc8', putar=.0, s=1.15, rambut='#2a1d18', kulit='#c98d62'); bubut([(0, .62), (.36, .5), (.4, .18), (.34, 0), (0, 0)], mat('serban', '#f4efe2', .85, benjol=.6, frek=6), (2.62, 2.6, 2.98)); titik((3.2, 0, 4.6), 60, '#ffce8a', .6)
    kubus((60, .3, 30), (0, 9, 9), mat('malam', '#22345e', .95), 0); langit([(-1, '#1a2340'), (0, '#33477a'), (1, '#101a38')], .6); lampu((-3, -9, 8), 520, 5, '#c9d6ff', (0, 1, 3)); kamera((.35, -14.5, 3.9), (.45, 0, 3.15), 37); return dict(terang=.35)
def k8s_cerita_kepler():
    """Lilin di depan bola kaca berisi air; di kertas di baliknya jatuh bayangan lilin yang terbalik."""
    k = mat('kuningan tua', '#b9832f', .3, logam=1); L = mat('lilin malam', '#f7ecd2', .5, sss=.5)
    bubut([(0, 0), (.95, 0), (1.0, .08), (.9, .2), (.25, .3), (.2, .6), (.42, .8), (.42, .95), (0, .95)], k, (-4.1, 0, 0)); silinder(.27, 2.1, (-4.1, 0, .9), L, .04); antara((-4.1, 0, 3.0), (-4.1, 0, 3.18), .025, mat('sumbu', '#222222', .9)); bubut([(0, 0), (.13, .18), (.16, .4), (.09, .75), (0, 1.0)], pijar('api', '#ffb04a', 16), (-4.1, 0, 3.12)); titik((-4.1, -.1, 3.6), 260, '#ffab52', .15)
    tanpa_bayang(bola(1.35, (0, 0, 2.95), kaca('bola air', '#f7fcff', 0, 1.33), seg=96)); bubut([(0, 0), (1.1, 0), (1.15, .1), (1.0, .24), (.22, .4), (.16, 1.1), (.5, 1.45), (.72, 1.78), (.66, 1.8), (.42, 1.52), (0, 1.4)], k, (0, 0, 0))
    kubus((.08, 3.0, 3.6), (4.1, 0, 2.6), mat('kertas layar', '#f6ecd0', .9), .01); kubus((.8, 3.2, .3), (4.1, 0, .15), kayu('kaki layar', '#8a5a38', '#5d3a22', 1, 'Y'), .05); [kubus((.16, .16, 4.3), (4.1, y, 2.3), kayu('kaki layar', '#8a5a38', '#5d3a22', 1, 'Y'), .03) for y in (-1.58, 1.58)]
    x = 4.04; b = lambda P, m: jala('bayangan', [(x, y, z) for y, z in P], [tuple(range(len(P)))], m, halus=False); b([(.14 * sin(a), 2.45 + .36 * cos(a) - (.12 if cos(a) < 0 else 0) * cos(a) ** 2) for a in [2 * pi * i / 32 for i in range(32)]], pijar('bayangan api', '#ffb04a', 7)); b([(-.13, 2.82), (.13, 2.82), (.13, 3.7), (-.13, 3.7)], pijar('bayangan lilin', '#d9b98a', .75))
    kubus((2.6, 1.9, .3), (-2.0, -2.6, .15), mat('buku kulit', '#6d2f22', .5, lapis=.2), .05, (0, 0, .25)); kubus((2.45, 1.75, .2), (-1.96, -2.62, .17), mat('kertas buku', '#efe4c8', .9), .02, (0, 0, .25)); _meja_tua(); kubus((60, .3, 26), (0, 8, 9), mat('dinding gelap', '#5a6590', .95), 0)
    langit([(-1, '#2a2438'), (0, '#5a5470'), (1, '#8a86a8')], .35); lampu((-5, -8, 9), 1100, 4, '#dfe4ff', (0, 0, 2)); kamera((-1.6, -12.2, 4.3), (.05, 0, 2.15), 37); return dict(terang=.6)

# ---------- benda untuk alat dan diagram (tembus pandang, 1 satuan = 10 satuan SVG) ----------
def _terang(kuat=2.4): langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .55); matahari((.5, .75, -.9), kuat, '#fff3e0', 7)
def k8_statif():
    """Tiang bandul, 36 x 30 satuan. Penjepitnya di (18, 2,6) dari kiri atas; alasnya di bawah."""
    b, k, h = mat('besi tiang', '#aeb6c4', .25, logam=1), kayu('alas tiang', '#b98a54', '#8a6236', .6, 'X', .45, .3), mat('penjepit', '#24304f', .5, lapis=.3); kubus((24, 7, 1.4), (4, 0, -13.6), k, .3); antara((13.2, 0, -13), (13.2, 0, 14.0), .42, b); bola(.6, (13.2, 0, 14.1), b); antara((14.6, 0, 12.4), (-1.6, 0, 12.4), .32, b); kubus((1.9, 1.9, 1.9), (13.2, 0, 12.4), h, .3); kubus((1.6, 1.7, 1.7), (0, 0, 12.4), h, .3); silinder(.3, 1.4, (0, 0, 10.9), b, .05)
    _terang(); kamera_datar(36, 4); return dict(tembus=True)
def k8_beban():
    """Tiga bola bandul berukuran sama: kayu, besi, dan karet merah. 12 x 4 satuan, pusatnya di x = 2, 6, 10."""
    for x, m in ((-4, kayu('bola kayu', '#dba567', '#a9743f', .9, 'X', .4, .4)), (0, mat('bola besi', '#8b93a3', .18, logam=1)), (4, mat('bola karet', '#d9493a', .5, lapis=.3))): o = bola(1.45, (x, 0, 0), m); o.visible_glossy = False; silinder(.28, .3, (x, 0, 1.36), mat('kait', '#c9983f', .3, logam=1), .05)
    _terang(); kamera_datar(12, 4); return dict(tembus=True)
def k8_manik():
    """Manik biru, manik jingga, ulir slinki, dan ulir jingga. 16 x 4 satuan, pusatnya di x = 2, 6, 10, 14."""
    for x, r, w in ((-6, 1.2, '#2f62d9'), (-2, 1.5, '#f0962e')): bola(r, (x, 0, 0), mat('manik' + w, w, .25, lapis=.7)).visible_glossy = False
    for x, m in ((2, mat('ulir', '#aab4c6', .2, logam=1)), (6, mat('ulir jingga', '#f0962e', .3, lapis=.6))): o = pipa([(1.75 * cos(a), 0, 1.75 * sin(a)) for a in [2 * pi * i / 48 for i in range(48)]], .17, m, siklik=True); o.location = (x, 0, 0); o.rotation_euler = (0, 0, rad(70)); o.visible_glossy = False
    _terang(); kamera_datar(16, 4); return dict(tembus=True)
def k8_pemegang():
    """Dua anak di kedua ujung tali, talinya digambar kode. 36 x 15 satuan; genggamannya di x = 6,1 dan 29,9, 7 satuan dari tepi atas."""
    p = dict(BERDIRI, leher=(.12, 1.75), siku=[(.62, .95), (-.1, .95)], tangan=[(1.35, 1.05), (-.02, .12)], lutut=[(.35, -1.1), (-.25, -1.12)], kaki=[(.3, -2.3), (-.5, -2.25)])
    for x, r, b, c, w in ((-15.0, 0, '#d9493a', '#33415c', {}), (15.0, pi, '#2f62d9', '#7a4a1a', dict(kuncir=True, kulit='#a86f48', rambut='#17130f'))):
        with Kumpul() as k: orang(p, b, c, **w)
        induk(k.isi, (x, 0, -1.9), (0, 0, r), 2.3)
    _terang(); kamera_datar(36, 2); return dict(tembus=True)
def k8_tali_slinki():
    """Atas: tali bergelombang dua panjang gelombang. Bawah: slinki dengan rapatan dan renggangan. 36 x 22 satuan."""
    pipa([(-16 + 32 * i / 160, 0, 5.4 + 2.6 * sin(2 * pi * 2 * i / 160)) for i in range(161)], .42, mat('tali', '#f0962e', .7, benjol=.6, frek=7, jarak=.06)); P = []; N = 46
    for i in range(N * 20 + 1): t = i / 20; u = t / N; x = -16 + 32 * (u - .040 * sin(2 * pi * 2.5 * u - pi / 2) - .040); a = 2 * pi * t; P.append((x + .12 * cos(a), -2.1 * cos(a), -5.4 + 2.1 * sin(a)))
    pipa(P, .15, mat('slinki', '#8fa3c9', .22, logam=.9), sisi=3); _terang(); kamera_datar(36, 8, (0, 0, 0)); return dict(tembus=True)
def k8_pipa_bambu():
    """Delapan pipa bambu tergantung, dari yang panjang ke yang pendek. 36 x 20 satuan; panjangnya 340/(4f), 1 satuan = 2 cm."""
    m = mat('bambu', '#e3bf72', .42, lapis=.4, ragam=.35, gelap='#c79a4c', frek=1.2); k = kayu('gantungan', '#8a5a38', '#5d3a22', .6, 'X', .4, .3)
    for i, f in enumerate((262, 294, 330, 349, 392, 440, 494, 523)): L = 34000 / 4 / f / 2; x = -15.4 + 4.4 * i; r = 1.45; _bambu(r, L, m, (L * .36, L * .7), (x, 0, 7.4 - L)); silinder(r * .86, .03, (x, 0, 7.4), mat('rongga', '#4a3216', .9), 0); antara((x, 0, 7.2), (x, 0, 9.0), .1, mat('rotan', '#7a4a24', .7))
    antara((-17.8, 0, 9.0), (17.8, 0, 9.0), .45, k); _terang(); kamera_datar(36, 6); return dict(tembus=True)
def k8_kapal():
    """Kapal riset, 10 x 6 satuan. Garis airnya di tengah tinggi gambar."""
    _kapal(); _terang(); kamera_datar(10, 3, (-.1, 0, 1.25)); return dict(tembus=True)
def dasar_laut(x):
    """Kedalaman dasar laut (satuan SVG di bawah permukaan) di x = 0..360. Rumusnya sama dengan di alat/gelombang.js."""
    P = ((0, 75), (30, 50), (75, 50), (120, 100), (165, 100), (210, 150), (255, 200), (300, 75), (345, 25), (360, 22))
    for (a, p), (b, q) in zip(P, P[1:]):
        if a <= x <= b: t = (x - a) / (b - a); return p + (q - p) * t * t * (3 - 2 * t)
    return P[0][1] if x < 0 else P[-1][1]
def k8_dasar_laut():
    """Dasar laut dari samping, 36 x 24 satuan: permukaan air 3 satuan dari tepi atas, bangkai kapal di x = 142."""
    Z = lambda x, y=0: 9 - dasar_laut((x + 18) * 10) / 10 + (.28 * noise.noise(Vector((x * .9, y * .8, 1))) + .1 * noise.noise(Vector((x * 3, y * 3, 2)))) * (y > .2) + .35 * max(0, y - 1) ** .7
    kubus((44, .3, 40), (0, 14, 0), pijar('biru dalam', '#2f8cc4', .8), 0); lembar(lambda u, v: ((u - .5) * 42, 12 * v, Z((u - .5) * 42, 12 * v)), 300, 50, mat('dasar laut', '#c79a66', .95, ragam=.5, gelap='#8f6a41', frek=1.3, benjol=.6, jarak=.1)); lembar(lambda u, v: ((u - .5) * 42, 0, -14 + (14 + Z((u - .5) * 42)) * v), 300, 6, mat('potongan', '#9a6c3c', .95, ragam=.6, gelap='#6f4a26', frek=.9))
    random.seed(8)
    for x, w in ((-14.6, '#e2574b'), (-13.2, '#f0a02e'), (-12.0, '#e2574b'), (8.8, '#f0a02e'), (15.6, '#e2574b'), (16.8, '#c05bb0')): [antara((x, 1.4, Z(x, 1.4) - .1), (x + 1.1 * sin(a) + random.uniform(-.2, .2), 1.4 + .3 * cos(a), Z(x, 1.4) + random.uniform(.9, 1.7)), .2, mat('karang' + w, w, .7), .08) for a in (-.9, -.4, 0, .4, .9)]
    with Kumpul() as g: _kapal('#7a4b34')
    induk(g.isi, (-3.8, 2.6, Z(-3.8, 2.6) + .35), (.12, .16, .1), .5); langit([(-1, '#2a6f9d'), (0, '#9fd2f0'), (1, '#dff1ff')], .6); matahari((.3, .6, -.9), 2.2, '#e9f6ff', 6); kamera_datar(36, 0); return dict(terang=.1)
def k8_optik():
    """Laser (8 x 2), cermin datar (8 x 1), dan sasaran (4 x 4). 24 x 4 satuan, pusatnya di x = 4, 13, 21."""
    h, g, r = mat('badan laser', '#24304f', .3, lapis=.6), mat('cincin laser', '#c9ced8', .25, logam=1), mat('tombol', '#d9493a', .4); antara((-11.6, 0, 0), (-5.0, 0, 0), .85, h, tumpul=.15); antara((-5.2, 0, 0), (-4.4, 0, 0), .62, g, tumpul=.1); kubus((1.1, .5, .3), (-8.6, -.5, .85), r, .1); [silinder(.88, .22, (x, 0, 0), g, .03, (0, pi / 2, 0)) for x in (-11.0, -6.2)]
    kubus((7.6, 1.6, .34), (1, 0, -.17), mat('punggung cermin', '#24304f', .5), .06); kubus((7.6, 1.6, .16), (1, 0, .1), mat('muka cermin', '#eaf4fb', .03, logam=1), .03)
    for r_, w, y in ((1.8, '#fdfaf2', 0), (1.36, '#d9493a', -.05), (.92, '#fdfaf2', -.1), (.46, '#d9493a', -.15)): silinder(r_, .3, (9, y + .15, 0), mat('cakram' + w, w, .5, lapis=.3), .04, (pi / 2, 0, 0))
    _terang(); kamera_datar(24, 4); return dict(tembus=True)
def k8_buah():
    """Apel merah, pisang kuning, anggur ungu, dan cangkir biru di atas meja putih. 36 x 20 satuan, untuk disinari warna lain."""
    A = mat('kulit apel', '#e0201c', .3, lapis=.5); bubut([(3.05 * (sin(a) ** .82) * (1 + .1 * cos(a)), 2.75 - 2.75 * cos(a) * (1 - .32 * (abs(cos(a)) ** 9))) for a in [pi * i / 60 for i in range(61)]], A, (-11.6, 0, -6.75)); pipa([(-11.6, 0, -2.2), (-11.5, 0, -1.2), (-11.1, 0, -.6)], .14, mat('tangkai', '#5d3a22', .8))
    P = mat('kulit pisang', '#ffcf00', .4, lapis=.3)
    for j, (dx, dz, a) in enumerate(((0, 0, 0), (.5, .7, .16), (1.0, 1.35, .32))): pipa([(-3.4 + dx + 6.0 * sin(q), -.5 * j, 1.6 + dz - 6.4 * cos(q)) for q in [-1.05 + a + 1.75 * i / 14 for i in range(15)]], 1.0, P, ujung=lambda t: .28 + .86 * sin(pi * min(1, max(0, t))) ** .5)
    random.seed(3)
    for i, n in enumerate((5, 4, 3)): [bola(1.02, (4.0 + 1.75 * k + .87 * i, .4 * i, -5.6 + 1.6 * i), mat('anggur', '#6b2fb3', .25, lapis=.6), seg=32) for k in range(n)]
    B = mat('cangkir', '#1f4fe0', .25, lapis=.7); wadah(2.5, 5.0, .3, B, (14.6, 0, -6.6)); pipa([(17.0, 0, -2.6), (18.2, 0, -2.7), (18.4, 0, -4.2), (17.0, 0, -5.4)], .3, B); jala('meja', [(-60, -40, -6.6), (60, -40, -6.6), (60, 10, -6.6), (-60, 10, -6.6)], [(0, 1, 2, 3)], mat('meja putih', '#f7f7f4', .9), halus=False); layar('#f7f7f4', 60, 9, 40, 5, -6.62); langit([(-1, '#d8d8d8'), (0, '#f4f4f4'), (1, '#ffffff')], .55); lampu((-9, -16, 18), 5200, 9, '#ffffff', (0, 0, -4)); lampu((14, -14, 10), 1500, 9, '#ffffff', (0, 0, -4)); kamera_datar(40, 14, (.8, 0, -2.6)); return dict(terang=.1)
def k8_lilin_tegak():
    """Lilin menyala, 3 x 6 satuan. Alasnya di tepi bawah, ujung apinya di tepi atas."""
    silinder(.62, 3.9, (0, 0, -3), mat('lilin', '#f3d9a8', .5, sss=.4), .1); silinder(.66, .5, (0, 0, -3), mat('kuningan', '#c9983f', .28, logam=1), .08); antara((0, 0, .85), (0, 0, 1.2), .05, mat('sumbu', '#222222', .9)); api = lambda r, h: [(r * sin(pi * (i / 30) ** .62) * (1 - .12 * i / 30), h * i / 30) for i in range(31)]; bubut(api(.42, 1.85), pijar('api', '#ff8a14', 1.7), (0, 0, 1.12)); bubut(api(.2, 1.0), pijar('inti api', '#ffe9a0', 2.4), (0, -.5, 1.2)); _terang(); kamera_datar(6, 2); return dict(tembus=True)
def k8_lensa():
    """Lensa cembung dan lensa cekung dari samping, 12 x 16 satuan, pusatnya di x = 3 dan 9."""
    m = mat('kaca lensa', '#8fd0f7', .06, lapis=1, alfa=.62); n = 40; z = [-7 + 14 * i / n for i in range(n + 1)]; tepi = lambda f: [(f(q), q) for q in z] + [(-f(q), q) for q in z[::-1]]
    for x, f in ((-3, lambda q: 1.35 * (1 - (q / 7) ** 2) + .1), (3, lambda q: .3 + 1.15 * (q / 7) ** 2)): _pelat([(x + a, b) for a, b in tepi(f)], 0, 1.6, m, .14)
    _terang(); kamera_datar(16, 0); return dict(tembus=True)
def _pelat(P, y, t, m, tumpul=.1):
    """Bidang datar P (x, z) yang diberi tebal t; mukanya di y - t, menghadap kamera."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z)) for x, z in P]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, -t, 0), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if tumpul: bmesh.ops.bevel(bm, geom=[e for e in bm.edges if all(abs(v.co.y - (y - t)) < 1e-5 for v in e.verts)], offset=tumpul, segments=3, profile=.5, affect='EDGES')
    return dari_bm('pelat', bm, m, (0, 0, 0), (0, 0, 0), True, 50)
def k8_mata_belah():
    """Mata dibelah dari samping, 36 x 24 satuan. Bola matanya berpusat di x = 17,4 dan berjari-jari 10; cahaya masuk dari kiri."""
    cx = -.6; q = lambda r, a: (cx - r * cos(a), r * sin(a)); busur = lambda r, a, b, n=80: [q(r, a + (b - a) * i / n) for i in range(n + 1)]; C = lambda r1, r0, a, m, t, y=0: _pelat(busur(r1, a, 2 * pi - a) + busur(r0, 2 * pi - a, a), y, t, m)
    C(10, 9.4, .60, mat('sklera', '#f6f3ec', .5, lapis=.3), 1.6); C(9.4, 8.95, .66, mat('koroid', '#a8322c', .6), 1.45); C(8.95, 8.4, 1.15, mat('retina', '#f2a35e', .6), 1.3); _pelat(busur(8.5, .60, 2 * pi - .60), 0, .5, mat('badan kaca', '#cfe6f2', .3, lapis=.5), .05)
    k = [(cx - 7.9 - 3.6 * cos(a) , 5.75 * sin(a)) for a in [-pi / 2 + pi * i / 40 for i in range(41)]]; k0 = [(cx - 7.9 - 3.05 * cos(a), 5.3 * sin(a)) for a in [-pi / 2 + pi * i / 40 for i in range(41)]]; _pelat(k + k0[::-1], 0, 1.4, mat('kornea', '#9fd3f0', .08, lapis=1, alfa=.85), .12); _pelat(k0 + [(cx - 6.6, 4.9), (cx - 6.6, -4.9)], .05, .5, mat('cairan mata', '#def2fc', .15, lapis=.6), .05)
    for s in (-1, 1): _pelat([(cx - 7.75, s * 1.7), (cx - 7.2, s * 1.75), (cx - 6.85, s * 5.3), (cx - 7.5, s * 5.45)], 0, 1.5, mat('iris', '#7a4a26', .55, lapis=.3), .12)
    L = [(cx - 5.55 + (1.15 if cos(a) < 0 else 1.75) * cos(a), 3.7 * sin(a)) for a in [2 * pi * i / 80 for i in range(80)]]; _pelat(L, 0, 1.5, mat('lensa mata', '#ffe9ae', .12, lapis=1), .3)
    for s in (-1, 1): bola(1, (cx - 5.95, -.7, s * 5.9), mat('otot siliar', '#d9685e', .55, lapis=.2), (.72, .8, 1.15), 28, (0, s * .35, 0)); [antara((cx - 5.6 + d, -1.0, s * 3.5), (cx - 5.95 + d, -1.0, s * 4.95), .09, mat('serat', '#fff6e0', .6)) for d in (-.25, .1)]
    w = .34; A = (cx + 9.0 * cos(w), -9.0 * sin(w)); d = (cos(w), -sin(w)); e = (sin(w), cos(w)); T = lambda u, v: (A[0] + d[0] * u + e[0] * v, A[1] + d[1] * u + e[1] * v); _pelat([T(-.75, -1.05), T(-.75, 1.05), T(1.2, 1.25), T(8.0, 1.35), T(8.0, -1.35), T(1.2, -1.25)], 0, 1.75, mat('saraf optik', '#eab64f', .55, lapis=.2), .2); _pelat([T(-1.0, -.95), T(-1.0, .95), T(-.55, .95), T(-.55, -.95)], 0, 1.85, mat('bintik buta', '#fff0c4', .5), .1); _pelat([T(-.6, -.24), T(-.6, .24), T(8.02, .3), T(8.02, -.3)], 0, 1.95, mat('pembuluh', '#c2322c', .5), .1)
    _terang(2.6); kamera_datar(36, 0); return dict(tembus=True)
def k8_ayun():
    """Bandul di tiga kedudukan: A di kiri, O di tengah, B di kanan. 36 x 22 satuan, porosnya 2 satuan dari tepi atas."""
    k = kayu('palang', '#b98a54', '#8a6236', .6, 'X', .45, .3); kubus((14, 2, 1.1), (0, 0, 9.6), k, .2); P = (0, 0, 9.0); L = 14.0
    for a, t in ((-.42, .42), (0, 1), (.42, .42)): x, z = L * sin(a), 9.0 - L * cos(a); antara(P, (x, 0, z), .09, mat('benang%s' % t, '#8a93a3', .7, alfa=t)); bola(1.5, (x, 0 if t == 1 else .4, z), mat('bola ayun%s' % t, '#d9493a', .35, lapis=.5, alfa=t))
    _terang(); kamera_datar(36, 2); return dict(tembus=True)
def k8_tebing():
    """Anak berteriak ke arah tebing. 36 x 18 satuan; mulutnya di x = 6, dinding tebingnya di x = 29."""
    lembar(lambda u, v: ((u - .5) * 44, -3 + 14 * v, -7.4 + .12 * noise.noise(Vector((u * 24, v * 7, 1))) - 2.2 * max(0, 1 - v * 8)), 160, 40, mat('rumput', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=.6)); T = mat('tebing', '#b9977a', .95, ragam=.6, gelap='#8a6a52', frek=.8, benjol=.9, jarak=.2)
    lembar(lambda u, v: (11.2 + .5 * noise.noise(Vector((u * 5, v * 9, 3))) + .35 * noise.noise(Vector((u * 14, v * 20, 6))) + 1.1 * v ** 6, -3 + 12 * u, -9.6 + 17.4 * v), 60, 90, T); lembar(lambda u, v: (11.2 + 1.1 + 9 * v, -3 + 12 * u, 7.8 + .4 * noise.noise(Vector((u * 6, v * 5, 1)))), 40, 30, mat('rumput atas', '#7fb35c', .95, ragam=.35, gelap='#5f9446', frek=.8)); lembar(lambda u, v: (11.2 + .4 * noise.noise(Vector((0, v * 9, 3))) + 1.1 * v ** 6 + 10 * u, -3, -9.6 + 17.4 * v), 40, 60, T)
    with Kumpul() as g: orang(dict(BERDIRI, siku=[(.75, 1.5), (.7, 1.5)], tangan=[(.95, 2.3), (.9, 2.3)]), '#2f62d9', '#33415c')
    induk(g.isi, (-13.2, 1.6, -4.55), (0, 0, 0), 1.12); [pohon(x, y, -7.5, s) for x, y, s in ((-4.5, 8.5, 1.9), (3.2, 9.5, 1.6), (-16.8, 9, 1.5))]; _terang(2.8); kamera_datar(36, 4); return dict(tembus=True)
def k8_permukaan():
    """Kiri: cermin yang rata. Kanan: permukaan batu yang kasar. 36 x 16 satuan, permukaannya 13,5 satuan dari tepi atas."""
    kubus((15.6, 4, .5), (-9.2, 0, -.25), mat('kaca cermin', '#dcecf6', .06, logam=1), .06); kubus((15.6, 4, .7), (-9.2, 0, -.85), mat('punggung cermin', '#24304f', .5), .1); lembar(lambda u, v: (1.4 + 15.6 * u, -2 + 4 * v, .42 * noise.noise(Vector((u * 13, v * 2.5, 4))) + .16 * noise.noise(Vector((u * 30, v * 6, 1)))), 140, 20, mat('batu kasar', '#b7a48c', .95, ragam=.5, gelap='#8f7c65', frek=1.4, benjol=.7, jarak=.1)); kubus((15.6, 3.9, 1.8), (9.2, .05, -1.0), mat('batu kasar', '#b7a48c', .95, ragam=.5, gelap='#8f7c65', frek=1.4, benjol=.7, jarak=.1), .15); _terang(); kamera_datar(36, 10, (0, 0, 5.6)); return dict(tembus=True)
def k8_prisma_kaca():
    """Prisma kaca segitiga dari samping di tengah gambar 36 x 18 satuan; puncaknya (0, 4,75), alasnya di z = -4,6 selebar 10,8."""
    v = [(-5.4, -1.6, -4.6), (5.4, -1.6, -4.6), (0, -1.6, 4.75)]; v += [(x, 1.6, z) for x, _, z in v]; o = jala('prisma', v, [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], mat('kaca prisma', '#bfe0f5', .04, lapis=1, alfa=.5), halus=False); b = o.modifiers.new('b', 'BEVEL'); b.width = .12; b.segments = 3; _terang(); kamera_datar(36, 6); return dict(tembus=True)
def k8_dua_lensa():
    """Lensa cembung (x = 9) dan lensa cekung (x = 27) dari samping. 36 x 15 satuan, tinggi lensanya 11 satuan."""
    m = mat('kaca lensa', '#8fd0f7', .06, lapis=1, alfa=.62); n = 40; z = [-5.5 + 11 * i / n for i in range(n + 1)]; tepi = lambda f: [(f(q), q) for q in z] + [(-f(q), q) for q in z[::-1]]
    for x, f in ((-9, lambda q: 1.15 * (1 - (q / 5.5) ** 2) + .1), (9, lambda q: .26 + 1.0 * (q / 5.5) ** 2)): _pelat([(x + a, b) for a, b in tepi(f)], 0, 1.6, m, .14)
    _terang(); kamera_datar(36, 0); return dict(tembus=True)
def k8_kolam():
    """Anak di tepi kolam yang dibelah melihat bola merah di dasarnya. 36 x 20 satuan; permukaan airnya 9,5 satuan dari tepi atas, dasarnya 18."""
    b = mat('beton kolam', '#d9d3c6', .8, ragam=.35, gelap='#bdb5a4', frek=.8); u = mat('ubin', '#e8f2f6', .35, lapis=.4); L = 1.05
    for x0, x1, z0, z1 in ((-20, -5, -12, 1.2), (-5, 17.2, -12, -8), (17.2, 20, -12, 1.2)): kubus((x1 - x0, 6, z1 - z0), ((x0 + x1) / 2, 0, (z0 + z1) / 2), b, .015)
    for i, (x0, x1, z0, z1) in enumerate(((-5.1, -4.75, -7.9, 1.22), (-5.12, 17.32, -8.12, -7.7), (16.95, 17.3, -7.9, 1.22))): kubus((x1 - x0, 6.04 + .02 * (i == 1), z1 - z0), ((x0 + x1) / 2, 0, (z0 + z1) / 2), u, .02)
    kubus((22.3, .2, 8.9), (6.1, 2.95, -3.4), mat('dinding belakang kolam', '#cfeaf5', .6), 0); a = mat('air kolam', '#5fc0e6', .06, lapis=1, alfa=.42); kubus((21.7, 5.6, 8.2), (6.1, .1, -3.6), a, .05)
    bola(.62, (8.0, -3.5, -7.15), mat('bola kolam', '#e0332a', .35, lapis=.5), seg=48)
    with Kumpul() as g: orang(dict(BERDIRI, siku=[(.55, .3), (.5, .3)], tangan=[(.5, -.55), (.45, -.55)]), '#e07a2f', '#33415c')
    induk(g.isi, (-8.6, -.4, 1.2 + 2.95), (0, 0, 0), 1.12); _terang(2.8); kamera_datar(36, 3, (0, 0, 0)); return dict(tembus=True)
