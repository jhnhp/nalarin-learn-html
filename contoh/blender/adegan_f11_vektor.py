"""Fisika Kelas 11 bab 1, Vektor. Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG.
Yang dilihat dari atas memakai _atas(): titik SVG (x, y) ada di (x/10 - 18, H/20 - y/10)."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin, kertas
from adegan_gerak import _selesai, _peta, cakram, cincin, orang, ban, profil, kapsul, peti, gerobak, DIAM
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_trigonometri import _anak, _semak, _helai, _belakang
from adegan_kelas9 import _perahu
from adegan_m11_lingkaran import _atas, _laut, _rumah_atas

# ---------- perkakas bab ini ----------
def _grup(fn, pos=(0, 0, 0), putar=0, s=1):
    """Semua benda yang dibuat fn() dipindah, diputar, dan diperbesar bersama."""
    with Kumpul() as g: fn()
    return induk(g.isi, pos, (0, 0, putar), s)
def _ruas(p, q, lebar, m, z=.02, t=.05):
    """Pita lurus di tanah dari p ke q: jalan, dermaga, garis lapangan."""
    p, q = Vector((*p, 0)), Vector((*q, 0)); d = q - p; c = (p + q) / 2; return kubus((d.length, lebar, t), (c.x, c.y, z), m, .01, (0, 0, math.atan2(d.y, d.x)))
def _tenda(l, d, z, w, n=8):
    """Atap terpal belang selebar l dan sedalam d, miring ke depan (y negatif)."""
    for i in range(n): kubus((l / n - .01, d, .09), (-l / 2 + l / n * (i + .5), -d * .32, z), mat(f'terpal {i % 2} {w}', (w, '#fdf8ea')[i % 2], .75), .03, (.36, 0, 0))
def _warung(w='#d9493a'):
    k = kayu('papan warung', '#c98d55', '#8f5f36', 1.2, 'X'); kubus((3.0, 1.7, 1.1), (0, .2, .55), k, .04); kubus((3.3, .8, .12), (0, -.72, 1.14), kayu('meja warung', '#e3bd8c', '#b98a55', 1, 'X'), .03)
    [antara((x, y, 0), (x, y, 2.5), .07, mat('tiang warung', '#7a5638', .8)) for x in (-1.4, 1.4) for y in (-1.05, 1.0)]; kubus((3.0, .1, 1.3), (0, 1.0, 1.75), mat('dinding warung', '#f4e4c4', .85), .02); _tenda(3.6, 2.7, 2.72, w)
    bola(.26, (.6, -.7, 1.34), mat('mangkuk', '#fbfaf5', .3, lapis=.6), (1, 1, .55)); silinder(.2, .5, (-.7, -.6, 1.2), mat('termos', '#2f8f8a', .3, lapis=.6), .05)
def _tiang_tugu(x, y, z, t, m, a=.36, b=.2):
    """Tiang persegi yang mengecil ke atas."""
    v = [(x + i * q, y + j * q, z + h) for q, h in ((a, 0), (b, t)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; return jala('tugu', v, [(3, 2, 1, 0), (4, 5, 6, 7)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], m, halus=False)
BACA = dict(leher=(.06, 2.0), tunduk=.2, siku=((.35, 1.0), (.35, 1.0)), tangan=((1.05, 1.4), (1.05, 1.4)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
def _pembaca(x, y, s, putar, **w):
    """Tokoh yang sedang membaca ponselnya."""
    def isi():
        orang(BACA, **w); kubus((.1, .56, 1.0), (1.22, 0, 1.62), mat('ponsel', '#1d2430', .3, lapis=.6), .05, (0, -.35, 0)); kubus((.02, .48, .86), (1.165, 0, 1.64), pijar('layar ponsel', '#bfe3ff', 1.3), .02, (0, -.35, 0))
    return _grup(isi, (x, y, 2.38 * s), putar, s)

# ---------- pelajaran 1: skalar dan vektor ----------
def f11v_kampung():
    """Persimpangan kampung: lima jalan bertemu di sebuah tugu, dan seseorang membaca pesan di ponselnya."""
    _padang(); p = mat('jalan kampung', '#e2d5ba', .92, benjol=.25, frek=16); silinder(3.0, .1, (0, 0, -.02), p, .03); [_ruas((2.4 * cos(a), 2.4 * sin(a)), (32 * cos(a), 32 * sin(a)), 1.5, p) for a in (rad(12), rad(62), rad(122), rad(171), rad(238), rad(302))]
    b = mat('batu tugu', '#e9e6df', .7, benjol=.15, frek=14); silinder(1.05, .28, (0, .5, .05), b, .05); silinder(.78, .26, (0, .5, .32), mat('batu tugu tua', '#b9bcc6', .7), .04); _tiang_tugu(0, .5, .56, 2.9, b); bola(.2, (0, .5, 3.6), mat('emas tugu', '#e9b43c', .2, logam=1))
    _pembaca(-1.55, -1.5, .5, -.75, baju='#f0b429', celana='#33415c')
    for x, y, q, s, dd, at in ((-7.4, 4.6, .55, .62, '#f3e7d3', '#c25d3c'), (6.9, 4.4, -.6, .62, '#eaf0e6', '#a8573c'), (.2, 9.4, 0, .66, '#f6ecd9', '#c9714d'), (-13.5, 9.8, .3, .7, '#eef1f6', '#7f8fb0'), (13.2, 9.6, -.3, .7, '#f3e7d3', '#b5603f')): _grup(lambda: rumah(0, 0, dinding=dd, atap=at), (x, y, 0), q, s)
    _grup(lambda: _warung('#d9493a'), (-8.6, -.9, 0), .95, .95); _grup(lambda: _warung('#2f8f8a'), (8.7, -.6, 0), -.95, .95)
    [pohon(x, y, 0, s) for x, y, s in ((-4.2, 6.9, 1.2), (4.3, 7.4, 1.15), (-11.4, 4.2, 1.2), (10.9, 4.6, 1.3), (-5.4, -4.4, .8), (5.6, -4.2, .85), (-9.6, 13.5, 1.5), (6.6, 13.8, 1.6))]; [_semak(x, y, r) for x, y, r in ((-3.5, 3.0, .5), (3.6, 3.1, .55), (-6.1, 1.4, .45), (6.2, 1.5, .45), (3.0, -4.6, .5), (-2.9, -5.2, .45))]
    _belakang(20); _siang((.5, .6, -.75), 3.2); kamera((0, -13.2, 7.4), (0, .9, 1.0), 31); return dict(terang=.1)

SKALA_PETA = 3  # 100 m di peta kampung = 3 satuan Blender = 30 satuan SVG
def _polar(r, a): return r * cos(rad(a)), r * sin(rad(a))
def f11v_kampung_atas():
    """Kampung dari atas, 360 x 270; tugunya di (180, 135) dan 100 m = 30 satuan. Warung 300 m di 140 derajat, masjid 400 m di 30,
    lapangan 350 m di 250, sekolah 500 m di 325."""
    kubus((38, 29, .2), (0, 0, -.3), mat('padang kampung', '#b4d593', .95, ragam=.3, gelap='#9dc57c', frek=1.1), 0); p = mat('jalan peta', '#eadfc6', .95); silinder(1.25, .05, (0, 0, -.22), p, .01)
    for a, r in ((140, 3), (30, 4), (250, 3.5), (325, 5), (185, 9), (90, 9)): _ruas((0, 0), _polar(r * SKALA_PETA, a), .62, p, -.19, .02)
    silinder(.55, .3, (0, 0, -.18), mat('alas tugu', '#c9ccd6', .7), .04); bubut([(0, 0), (.3, 0), (.12, 1.2), (0, 1.3)], mat('batu tugu', '#ffffff', .6), (0, 0, .1), seg=4, sudut=20)
    x, y = _polar(9, 140); _grup(lambda: _tenda(3.0, 2.4, .8, '#d9302c', 8), (x, y + .3, 0), 0, 1); kubus((2.5, 1.2, .5), (x, y + .2, .2), mat('bangku warung', '#c98d55', .8), .05)
    x, y = _polar(12, 30); kubus((2.9, 2.9, .8), (x, y, .3), mat('dinding masjid', '#f7f6f0', .6), .08); bola(.95, (x, y, .75), mat('kubah', '#2f9a78', .3, lapis=.7), (1, 1, .85)); bola(.13, (x, y, 1.62), mat('emas', '#e9b43c', .2, logam=1)); [silinder(.24, 1.0, (x + i, y + j, .3), mat('menara masjid', '#f7f6f0', .6), .04) for i in (-1.55, 1.55) for j in (-1.55, 1.55)]; [bola(.26, (x + i, y + j, 1.35), mat('kubah', '#2f9a78', .3, lapis=.7), (1, 1, .85)) for i in (-1.55, 1.55) for j in (-1.55, 1.55)]
    x, y = _polar(10.5, 250); kubus((5.0, 3.2, .06), (x, y, -.16), mat('lapangan', '#6fb457', .95), .02); g = mat('garis lapangan', '#ffffff', .8); [kubus(u, (x + dx, y + dy, -.12), g, 0) for u, dx, dy in (((4.7, .08, .02), 0, 1.42), ((4.7, .08, .02), 0, -1.42), ((.08, 2.9, .02), 2.32, 0), ((.08, 2.9, .02), -2.32, 0), ((.08, 2.9, .02), 0, 0))]; cincin_tanah(x, y, .55, .045, g, -.12)
    x, y = _polar(15, 325); at = mat('atap sekolah', '#3f7fd0', .65, ragam=.15); [kubus(u, (x + dx, y + dy, .35), at, .1) for u, dx, dy in (((4.4, 1.25, .8), 0, 1.0), ((1.25, 2.05, .7), -1.58, -.68), ((1.25, 2.05, .7), 1.58, -.68))]; kubus((1.7, 1.6, .05), (x, y - .5, -.14), mat('halaman', '#e6dcc4', .9), .02)
    random.seed(7); W = ['#c9643f', '#d9775a', '#b9826a', '#a8573c', '#e39a6b', '#8f9fc0']
    for i, (r, a) in enumerate(((9, 18), (9, 72), (9, 108), (9, 202), (9, 292), (9, 340), (5.4, 60), (5.6, 165), (5.2, 285), (13, 160), (13.4, 205), (14.6, 187), (12.2, 47), (14.4, 12), (13.2, 268), (14.4, 303), (15.8, 145), (11.6, 118), (11.4, 68), (15.6, 170), (15.8, 350))):
        x, y = _polar(r, a); _rumah_atas(x, y, W[i % 6], .72, random.uniform(-.4, .4))
    d = mat('daun peta', '#5f9f4c', .85, benjol=.6, frek=4, ragam=.4); rumahnya = [_polar(r, a) for r, a in ((9, 140), (12, 30), (10.5, 250), (15, 325), (9, 18), (9, 72), (9, 108), (9, 202), (9, 292), (9, 340), (5.4, 60), (5.6, 165), (5.2, 285), (13, 160), (13.4, 205), (14.6, 187), (12.2, 47), (14.4, 12), (13.2, 268), (14.4, 303), (15.8, 145), (11.6, 118), (11.4, 68), (15.6, 170), (15.8, 350))]
    n = 0
    while n < 58:
        x, y = random.uniform(-17.6, 17.6), random.uniform(-13.1, 13.1); jl = min(abs(x * sin(rad(a)) - y * cos(rad(a))) if x * cos(rad(a)) + y * sin(rad(a)) > 0 else 9 for a in (140, 30, 250, 325, 185, 90))
        if min(math.dist((x, y), q) for q in rumahnya) > 1.9 and math.dist((x, y), rumahnya[2]) > 3.4 and math.dist((x, y), rumahnya[3]) > 3.2 and jl > .8 and math.hypot(x, y) > 2: bola(random.uniform(.36, .62), (x, y, .1), d, seg=24, goyang=.25); n += 1
    return _atas(tembus=False)
def cincin_tanah(x, y, r, t, m, z=0): return pipa([(x + r * cos(2 * pi * i / 40), y + r * sin(2 * pi * i / 40), z) for i in range(40)], t, m, siklik=True)

def f11v_bola():
    """Bola di tepi kiri lapangan rumput, 360 x 200: pusat bolanya di (64, 146), rumputnya mulai y = 163."""
    t = mat('tanah', '#7a5236', .95, benjol=1, frek=6, jarak=.08, ragam=.6); kubus((35.4, 3.0, 2.6), (0, .1, -7.7), t, .12); rumput(-17.5, 17.5, -1.35, 1.5, 15000, mat('helai', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.22, .5), -6.42, .045); kubus((35.42, 3.02, .14), (0, .1, -6.45), mat('dasar rumput', '#4f8436', .95), .05)
    bola_kaki(1.72, (-11.6, -.2, -4.6), .5); return _selesai(36, 6)

def f11v_blok():
    """Blok kota dari atas, 360 x 208: jalannya di setiap kelipatan 36 mulai (18, 14)."""
    _peta(18, 342, 14, 194, 36, 208); return _selesai(36, 90, terang=.35)

# ---------- pelajaran 2: vektor sama, berlawanan, dan berlipat ----------
def _gradasi(nama, daftar, kuat=1):
    """Bahan menyala yang warnanya berubah dari bawah ke atas bendanya; untuk langit di gambar tanpa perspektif."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); k = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Generated'], x.inputs[0]); r = kit._jenjang(n, daftar); l.new(x.outputs['Z'], r.inputs[0]); e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = kuat; l.new(r.outputs[0], e.inputs[0]); o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); return m
def _drone(s=1, w='#f4f5f8', lampu_='#4fe08a'):
    """Drone empat baling-baling, lebarnya kira-kira 4,6 satuan."""
    b, g, h = mat('badan drone' + w, w, .3, lapis=.7), mat('lengan drone', '#3a4152', .4), mat('baling', '#8fa3c4', .3, alfa=.45); bola(.95, (0, 0, .1), b, (1.15, .8, .42)); kubus((1.1, .7, .24), (0, 0, -.32), g, .1); bola(.24, (.72, -.5, -.3), mat('kamera drone', '#14181f', .1, lapis=1)); bola(.11, (-.8, -.62, .1), pijar('lampu drone' + lampu_, lampu_, 9))
    for i, j in ((-1, -1), (1, -1), (-1, 1), (1, 1)): antara((i * .5, j * .35, .05), (i * 1.65, j * .95, .3), .11, g); silinder(.2, .3, (i * 1.65, j * .95, .22), g, .04); silinder(.78, .03, (i * 1.65, j * .95, .56), h, .005); antara((i * .55, j * .4, -.35), (i * .75, j * .5, -.85), .06, g)
def f11v_drone(): _drone(); return _selesai(5.2, 14, (0, 0, -.05))
def f11v_drone_malam():
    """Pertunjukan drone di atas danau kota: puluhan drone membentuk satu anak panah."""
    langit([(-1, '#0b1230'), (0, '#3a4f8f'), (.1, '#22336d'), (.45, '#0e1740'), (1, '#070b22')], .75); bintang(320, 300, .32, 2.4); kubus((300, 200, .2), (0, 60, -.1), mat('danau', '#0c1a3d', .06, benjol=.12, frek=3, jarak=.03), 0)
    a = random.Random(4); jd = [pijar(f'jendela {i}', w, 1.7) for i, w in enumerate(('#ffd98a', '#ffe9bd', '#9fd0ff'))]; gd = [mat(f'gedung {i}', w, .8) for i, w in enumerate(('#1c2750', '#243060', '#17204a'))]
    for i in range(34):
        x, l, t, y = -40 + 2.45 * i + a.uniform(-.4, .4), a.uniform(1.6, 2.6), a.uniform(1.6, 6.8), 46 + a.uniform(0, 6); kubus((l, 2, t), (x, y, t / 2), a.choice(gd), .04)
        [kubus((.2, .05, .26), (x + (u - 1.5) * l / 4.4, y - 1.03, .55 + .62 * v), a.choice(jd), 0) for u in range(4) for v in range(int((t - .5) / .62)) if a.random() < .42]
    P = [(-8, -1.05), (2.2, -1.05), (2.2, -3.1), (8.4, 0), (2.2, 3.1), (2.2, 1.05), (-8, 1.05)]; tepi, dalam = pijar('drone tepi', '#8fe9ff', 14), pijar('drone dalam', '#5b8dff', 9)
    for p, q in zip(P, P[1:] + P[:1]):
        n = max(1, round(math.dist(p, q) / .78))
        for i in range(n): bola(.15, (p[0] + (q[0] - p[0]) * i / n, 34, 12.2 + p[1] + (q[1] - p[1]) * i / n), tepi, seg=12)
    [bola(.12, (-7.2 + .95 * i, 34, 12.2), dalam, seg=12) for i in range(16)]; [bola(.12, (3.1 + .85 * i, 34, 12.2 + z), dalam, seg=12) for i, k in ((0, 2), (1, 1.4), (2, .8)) for z in (-k, k)]
    kubus((60, 7, .5), (0, -2.6, -.12), mat('tepi danau', '#2c4a3a', .95, ragam=.4, gelap='#1f3529', frek=2), .1); W = (('#d9493a', '#33415c'), ('#f0b429', '#2b2f3d'), ('#2f8f8a', '#33415c'), ('#8a4fd0', '#2b2f3d'), ('#e08a1e', '#33415c'), ('#4c88e0', '#2b2f3d')); tunjuk = dict(leher=(-.08, 2.0), tunduk=-.12, siku=((.55, 1.7), (.1, .95)), tangan=((1.1, 2.75), (.25, .1)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
    for i, x in enumerate((-5.6, -3.9, -1.2, 1.1, 3.9, 5.5)): _anak(x, -.9 + .35 * (i % 2), .12, (.4, .3, .4, .33, .38, .4)[i], pi / 2 + (.2, -.1, .1, -.25, .15, -.1)[i], tunjuk if i in (1, 4) else dict(DIAM, tunduk=-.1), baju=W[i][0], celana=W[i][1], kuncir=i in (1, 3))
    lampu((0, -9, 7), 260, 6, '#9fb8ff', (0, 0, 1)); titik((0, 30, 12), 5200, '#7fd8ff', 3); kamera((0, -12.5, 2.4), (0, 10, 6.1), 27); return dict(terang=.35)
def f11v_langit_malam():
    """Langit malam di atas kota, 360 x 250; atap gedungnya di bawah y = 212."""
    kubus((38, .2, 26.4), (0, 12, 0), _gradasi('langit malam', [(0, '#3d5596'), (.25, '#22336d'), (.6, '#121c48'), (1, '#0a1030')]), 0); a = random.Random(9); b = pijar('bintang kecil', '#dfe6ff', 1.6); [bola(a.uniform(.035, .085), (a.uniform(-17.8, 17.8), 11, a.uniform(-6, 12.2)), b, seg=8) for _ in range(90)]
    jd = [pijar(f'jendela {i}', w, 1.1) for i, w in enumerate(('#ffd98a', '#ffe9bd', '#9fd0ff'))]; x = -18
    while x < 18:
        l, t = a.uniform(1.5, 2.8), a.uniform(1.3, 3.6); kubus((l - .12, 1, t + 1), (x + l / 2, 6 + a.random(), -12.5 + t / 2 - .5), mat(f'gedung {round(t)}', ('#141c42', '#1a2450', '#101739')[round(t) % 3], .9), .04)
        [kubus((.2, .05, .26), (x + l / 2 + (u - 1.5) * l / 4.6, 5.2, -12.1 + .6 * v), a.choice(jd), 0) for u in range(4) for v in range(int((t - .3) / .6)) if a.random() < .45]; x += l
    kamera_datar(36, 0); return {}

# ---------- pelajaran 3: penjumlahan dengan gambar ----------
def _dermaga(x, y0, y1, l=1.3, z=.18):
    k = kayu('papan dermaga', '#c8965c', '#8d6035', 1.2, 'X'); n = max(2, round(abs(y1 - y0) / .3)); [kubus((l, .27, .1), (x, y0 + (y1 - y0) * (i + .5) / n, z), k, .02) for i in range(n)]
    t = mat('tiang dermaga', '#6b4a30', .85); [antara((x + s * l * .46, y, -.9), (x + s * l * .46, y, z + .32), .09, t) for s in (-1, 1) for y in (y0, (y0 + y1) / 2, y1)]
def _tepian(y0, y1, arah, benih=1, amp=.22):
    """Tebing berumput di satu sisi sungai; tepinya bergelombang di y0."""
    g = mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1); s = mat('pasir', '#e3cf9c', .95, benjol=.3, frek=10); e = lambda x: y0 + amp * noise.noise(Vector((x * .5, y0 + benih, 0))); T = [(-60 + i, e(-60 + i)) for i in range(121)]; Q = T + [(60, y1), (-60, y1)]
    lempeng(Q if arah > 0 else Q[::-1], .5, g, (0, 0, -.26), tumpul=.03); lempeng([(x, y - .4 * arah) for x, y in T] + [(x, y + .2 * arah) for x, y in T[::-1]], .5, s, (0, 0, -.32), tumpul=.03)
MENDAYUNG = dict(leher=(.3, 1.95), siku=((1.0, 1.35), (.75, 1.1)), tangan=((1.6, .95), (1.5, .55)), lutut=((1.0, -.1), (1.0, -.1)), kaki=((1.35, -1.05), (1.35, -1.05)))
def f11v_perahu():
    """Perahu penyeberangan diarahkan ke dermaga di seberang, tetapi arus membawanya ke kanan."""
    air = lambda x, y: -.35 + .045 * noise.noise(Vector((x * .55 - y * .1, y * 1.9, 0))); lembar(lambda u, v: (-34 + 68 * u, -2.2 + 13.2 * v, air(-34 + 68 * u, -2.2 + 13.2 * v)), 560, 160, mat('sungai', '#3d9cc4', .1, lapis=.5, ragam=.25, gelap='#2d83aa', frek=.8)); _tepian(-1.6, -34, -1); _tepian(9.6, 90, 1, 5)
    _dermaga(-3.4, -3.0, .9); _dermaga(-3.4, 8.2, 10.6); m = mat('bendera', '#d9302c', .6); antara((-2.6, 10.6, .1), (-2.6, 10.6, 2.6), .06, mat('tiang bendera', '#f4f4f0', .5)); jala('kain', [(-2.6, 10.6, 2.6), (-2.6, 10.6, 1.75), (-1.2, 10.6, 2.2)], [(0, 1, 2)], m, halus=False)
    def p():
        _perahu(0, 0, 0, 4.3, 1.55, '#d9493a', 3); _grup(lambda: orang(MENDAYUNG, baju='#2f6fd0', celana='#33415c', rambut='#17130f'), (-1.0, 0, 1.0), 0, .34); _grup(lambda: orang(dict(DIAM, lutut=((1.0, -.1),) * 2, kaki=((1.1, -1.1),) * 2), baju='#f0b429', celana='#4a3a63', kuncir=True), (.75, 0, 1.0), 0, .32); antara((-.55, .1, 1.35), (.5, -1.7, .05), .045, kayu('dayung', '#e3bd8c', '#b98a55', 1, 'Z')); bola(.22, (.55, -1.78, 0), kayu('dayung', '#e3bd8c', '#b98a55', 1, 'Z'), (1, .5, .25))
    _grup(p, (-.2, 3.6, -.42), pi / 2, 1); b = mat('buih', '#e6f6fc', .5, alfa=.75)
    for i in range(26): q = i / 25; lembar(lambda u, v, x=-2.7 + 2.0 * q + random.uniform(-.25, .25), y=1.0 + 1.7 * q + random.uniform(-.1, .1), r=random.uniform(.05, .12): (x + r * 2.2 * (u - .5) * 2, y + r * .5 * (v - .5) * 2, -.29), 2, 1, b)
    a = random.Random(3); [bola(a.uniform(.16, .34), (x, y, -.12), mat('batu sungai', '#b9b3a8', .85, ragam=.3), (1.3, 1, .7), 20, goyang=.15) for x, y in ((-6.6, -1.4), (-5.8, -1.7), (.6, -1.6), (3.6, -1.5), (4.3, -1.75), (7.5, -1.4), (6.2, 9.4), (-8.4, 9.4))]
    [_semak(x, y, r) for x, y, r in ((-7.6, 11.4, .8), (2.2, 11.2, .7), (6.4, 11.8, .9), (10.2, 11.2, .7), (6.9, -3.0, .6), (-7.4, -3.2, .55))]; [pohon(x, y, 0, s) for x, y, s in ((-9.8, 13.6, 1.7), (-5.4, 14.6, 1.6), (4.4, 14.2, 1.8), (9.4, 14.6, 1.7), (13.8, 13.4, 1.8), (-14.6, 13.8, 1.8), (.2, 16.6, 1.6))]; [cemara(x, 30, 0, 9) for x in range(-40, 42, 7)]; _helai(-11, 11, -8, -1.9, 9000); _siang((.5, .5, -.75), 3.2); kamera((1.4, -9.8, 6.0), (-.3, 3.5, .1), 31); return dict(terang=.1)
def f11v_sungai_atas():
    """Sungai dari atas, 360 x 240; airnya antara y = 40 dan y = 200 (80 m, 1 m = 2 satuan), dermaganya di x = 110."""
    r = mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2); kubus((37, 25, .2), (0, 0, -.5), mat('air', '#4f9fd8', .12, lapis=1, benjol=.35, frek=3, jarak=.05, ragam=.25), 0)
    for t, y in ((1, 8.0), (-1, -8.0)): T = [(-18.5 + .5 * i, y + (.10 * sin(i * .9) + .06 * sin(i * 2.3)) * t) for i in range(75)]; lempeng((T + [(18.5, 13 * t), (-18.5, 13 * t)])[::-t], .5, r, (0, 0, -.2), tumpul=.02); lempeng((T + [(p, q + .4 * t) for p, q in T[::-1]])[::-t], .5, mat('pasir', '#e3cf9c', .95), (0, 0, -.185), tumpul=.02)
    [_dermaga(-7, y0, y1, 1.5, .1) for y0, y1 in ((-10.4, -7.6), (7.6, 10.4))]; d = mat('daun', '#4f9147', .85, benjol=.7, frek=4, jarak=.15, ragam=.6); [bola(q, (x, y, 1), d, (1, 1, .9), 32, goyang=.25) for x, y, q in ((-15.2, 10.6, 1.2), (-11.2, 11.2, .8), (-2.6, 10.8, 1), (3.2, 11.3, .8), (8.8, 10.7, 1.1), (14.6, 10.9, 1.0), (-16.4, -10.7, 1.0), (-12, -11.2, .8), (-1.8, -11.0, .9), (4.6, -10.7, 1.1), (10.8, -11.1, .85), (16.2, -10.6, 1.1))]; return _atas(tembus=False)
def f11v_perahu_atas(): _perahu(0, 0, 0, 3.9, 1.5, '#d9493a', 3); return _atas(4.4)
def f11v_pulau():
    """Pulau harta karun dari atas, 360 x 300."""
    kubus((38, 32, .2), (0, 0, -1.2), mat('laut peta', '#7cc3df', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.25, gelap='#62b0d2'), 0); n = 90
    def tepi(k, benih): return [((15.2 * k + 1.9 * noise.noise(Vector((2.1 * cos(2 * pi * i / n), 2.1 * sin(2 * pi * i / n), benih)))) * cos(2 * pi * i / n), (12.6 * k + 1.9 * noise.noise(Vector((2.1 * cos(2 * pi * i / n), 2.1 * sin(2 * pi * i / n), benih)))) * sin(2 * pi * i / n)) for i in range(n)]
    lempeng(tepi(1.09, 3), .3, mat('dangkal', '#a9e0de', .4, lapis=.4), (0, 0, -1.05)); lempeng(tepi(1.0, 3), .5, mat('pasir pulau', '#efdcae', .95, benjol=.25, frek=9, ragam=.2, gelap='#dcc48e'), (0, 0, -.85), tumpul=.12); lempeng(tepi(.84, 3), .5, mat('rumput pulau', '#a9d089', .95, ragam=.35, gelap='#8dba6d', frek=1.3), (0, 0, -.72), tumpul=.12); return _atas(tembus=False)
