"""Fisika Kelas 11 bab 1, Vektor. Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG.
Yang dilihat dari atas memakai _atas(): titik SVG (x, y) ada di (x/10 - 18, H/20 - y/10)."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin, kertas
from adegan_gerak import _selesai, _peta, cakram, cincin, orang, ban, profil, kapsul, peti, gerobak, mobil, DIAM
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
    x, y = _polar(15, 325); at = mat('atap sekolah', '#3f7fd0', .65); [kubus(u, (x + dx, y + dy, .35), at, .1) for u, dx, dy in (((4.4, 1.25, .8), 0, 1.0), ((1.25, 2.05, .7), -1.58, -.68), ((1.25, 2.05, .7), 1.58, -.68))]; kubus((1.7, 1.6, .05), (x, y - .5, -.14), mat('halaman', '#e6dcc4', .9), .02)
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
    P = [(-12, -1.6), (3.2, -1.6), (3.2, -4.7), (12.6, 0), (3.2, 4.7), (3.2, 1.6), (-12, 1.6)]; tepi, dalam = pijar('drone tepi', '#2fc4f2', 1.7), pijar('drone dalam', '#4a78ff', 1.9)
    for p, q in zip(P, P[1:] + P[:1]):
        n = max(1, round(math.dist(p, q) / .95))
        for i in range(n): bola(.28, (p[0] + (q[0] - p[0]) * i / n, 34, 13.4 + p[1] + (q[1] - p[1]) * i / n), tepi, seg=12)
    [bola(.24, (-10.9 + 1.2 * i, 34, 13.4), dalam, seg=12) for i in range(18)]; [bola(.24, (4.5 + 1.25 * i, 34, 13.4 + z), dalam, seg=12) for i, k in ((0, 2.9), (0, 1.45), (1, 2.0), (2, 1.2)) for z in (-k, k)]
    kubus((60, 7, .5), (0, -2.6, -.12), mat('tepi danau', '#2c4a3a', .95, ragam=.4, gelap='#1f3529', frek=2), .1); W = (('#d9493a', '#33415c'), ('#f0b429', '#2b2f3d'), ('#2f8f8a', '#33415c'), ('#8a4fd0', '#2b2f3d'), ('#e08a1e', '#33415c'), ('#4c88e0', '#2b2f3d')); tunjuk = dict(leher=(-.08, 2.0), tunduk=-.12, siku=((.55, 1.7), (.1, .95)), tangan=((1.1, 2.75), (.25, .1)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
    for i, x in enumerate((-5.6, -3.9, -1.2, 1.1, 3.9, 5.5)): _anak(x, -.9 + .35 * (i % 2), .12, (.4, .3, .4, .33, .38, .4)[i], pi / 2 + (.2, -.1, .1, -.25, .15, -.1)[i], tunjuk if i in (1, 4) else dict(DIAM, tunduk=-.1), baju=W[i][0], celana=W[i][1], kuncir=i in (1, 3))
    lampu((-3, -11, 7), 900, 5, '#ffe3bd', (0, 0, 1)); titik((0, 26, 13), 6500, '#7fd8ff', 3); kamera((0, -15.4, 2.7), (0, 10, 6.0), 29); return dict(terang=.35)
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
    r = mat('rumput', '#8fbf72', .95, ragam=.35, gelap='#74a65b', frek=2); kubus((37, 25, .2), (0, 0, -.5), mat('air', '#57a6dc', .16, lapis=.7, benjol=.25, frek=3, jarak=.04, ragam=.12, gelap='#3f8fc9'), 0)
    for t, y in ((1, 8.0), (-1, -8.0)): T = [(-18.5 + .5 * i, y + (.10 * sin(i * .9) + .06 * sin(i * 2.3)) * t) for i in range(75)]; lempeng((T + [(18.5, 13 * t), (-18.5, 13 * t)])[::-t], .5, r, (0, 0, -.2), tumpul=.02); lempeng((T + [(p, q + .4 * t) for p, q in T[::-1]])[::-t], .5, mat('pasir', '#e3cf9c', .95), (0, 0, -.185), tumpul=.02)
    [_dermaga(-7, y0, y1, 1.5, .1) for y0, y1 in ((-10.4, -7.6), (7.6, 10.4))]; d = mat('daun', '#4f9147', .85, benjol=.7, frek=4, jarak=.15, ragam=.6); [bola(q, (x, y, 1), d, (1, 1, .9), 32, goyang=.25) for x, y, q in ((-15.2, 10.6, 1.2), (-11.2, 11.2, .8), (-2.6, 10.8, 1), (3.2, 11.3, .8), (8.8, 10.7, 1.1), (14.6, 10.9, 1.0), (-16.4, -10.7, 1.0), (-12, -11.2, .8), (-1.8, -11.0, .9), (4.6, -10.7, 1.1), (10.8, -11.1, .85), (16.2, -10.6, 1.1))]; return _atas(tembus=False)
def f11v_perahu_atas():
    """Perahu kayu dari atas, haluannya ke kanan; 44 x 20."""
    T = lambda k: [(1.95 * k * u, .72 * k * (1 - abs(u) ** 2.4) ** .8 * q) for q, D in ((1, range(-20, 21)), (-1, range(19, -20, -1))) for u in (i / 20 for i in D)]
    lempeng(T(1), .3, mat('lambung polos', '#d9493a', .4, lapis=.5), (0, 0, 0), tumpul=.05); lempeng(T(.84), .3, kayu('lantai perahu', '#e3bd8c', '#b98a55', .8, 'X'), (0, 0, .05), tumpul=.02); [kubus((.26, 1.12 - .3 * abs(x), .14), (x, 0, .26), mat('bangku perahu', '#8d6035', .7), .03) for x in (-.95, 0, .95)]; return _atas(4.4)
def _palem_atas(x, y, putar, s=1):
    """Pohon kelapa dilihat dari atas: tujuh pelepah."""
    d = mat('pelepah', '#4f9a4a', .7, benjol=.2, frek=20, ragam=.25, gelap='#3c7f3a'); isi = lambda: [lembar(lambda u, v, a=2 * pi * i / 7 + .25 * (i % 2): (u * 1.75 * cos(a) - (v - .5) * .62 * sin(pi * min(1, u * .96 + .04)) ** .6 * sin(a), u * 1.75 * sin(a) + (v - .5) * .62 * sin(pi * min(1, u * .96 + .04)) ** .6 * cos(a), .55 * sin(2.4 * u) - .12 * abs(v - .5)), 12, 2, d, tebal=.03) for i in range(7)] + [bola(.17, (.2 * cos(q), .2 * sin(q), .3), mat('kelapa', '#8a5a34', .7), seg=16) for q in (0, 2.1, 4.2)]
    return _grup(isi, (x, y, .2), putar, s)
def f11v_pulau():
    """Pulau harta karun dari atas, 360 x 300."""
    kubus((38, 32, .2), (0, 0, -1.2), mat('laut peta', '#7cc3df', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.25, gelap='#62b0d2'), 0); n = 90
    def tepi(k, benih): return [((15.2 * k + 1.9 * noise.noise(Vector((2.1 * cos(2 * pi * i / n), 2.1 * sin(2 * pi * i / n), benih)))) * cos(2 * pi * i / n), (12.6 * k + 1.9 * noise.noise(Vector((2.1 * cos(2 * pi * i / n), 2.1 * sin(2 * pi * i / n), benih)))) * sin(2 * pi * i / n)) for i in range(n)]
    lempeng(tepi(1.09, 3), .3, mat('dangkal', '#a9e0de', .4, lapis=.4), (0, 0, -1.05)); lempeng(tepi(1.0, 3), .5, mat('pasir pulau', '#efdcae', .95, benjol=.25, frek=9, ragam=.2, gelap='#dcc48e'), (0, 0, -.85), tumpul=.12); lempeng(tepi(.84, 3), .5, mat('rumput pulau', '#a9d089', .95, ragam=.35, gelap='#8dba6d', frek=1.3), (0, 0, -.72), tumpul=.12)
    for x, y, q, s in ((-12.6, 3.4, .2, 1), (-11.2, 6.6, 1.1, .85), (-13.0, -4.2, .7, .9), (-9.2, -8.6, .1, 1.05), (12.4, -4.6, .5, 1), (10.6, -7.8, 1.3, .85), (3.4, -10.2, .9, .9), (13.4, 1.6, .3, .8), (-6.8, 10.4, .6, .9)): _palem_atas(x, y, q, s)
    a = random.Random(5); [bola(a.uniform(.25, .55), (x + a.uniform(-.5, .5), y + a.uniform(-.4, .4), -.4), mat('batu pulau', '#b7b2a8', .85, ragam=.3), (1.25, 1, .7), 20, goyang=.15) for x, y in ((13.6, 6.2), (12.9, 7.0), (-14.8, 1.0), (-3.2, -11.6), (-2.2, -11.9), (7.6, 10.6), (14.8, -1.2))]; return _atas(tembus=False)
def f11v_peti_harta():
    """Peti harta karun terbuka, 38 x 32."""
    k, b, e = kayu('peti harta', '#a9683a', '#6f3f20', 1.4, 'X'), mat('besi peti', '#565c69', .4, logam=.6), mat('emas peti', '#f0bb3c', .25, logam=.9)
    kubus((2.8, 1.7, 1.15), (0, 0, .58), k, .08); [kubus((.22, 1.78, 1.2), (x, 0, .6), b, .03) for x in (-1.05, 1.05)]; kubus((.5, .1, .5), (0, -.9, .85), e, .04); kubus((2.5, 1.4, .1), (0, 0, 1.12), e, .03); random.seed(3)
    [silinder(.2, .07, (random.uniform(-1.05, 1.05), random.uniform(-.5, .45), 1.2 + .22 * random.random()), e, .02, (random.uniform(-.5, .5), random.uniform(-.5, .5), 0), 24) for _ in range(34)]
    _grup(lambda: (bubut([(0, 0), (.86, 0), (.86, 2.8), (0, 2.8)], k, (-1.4, 0, 0), 0, pi, rot=(0, pi / 2, 0)), [bubut([(0, 0), (.9, 0), (.9, .22), (0, .22)], b, (x, 0, 0), 0, pi, rot=(0, pi / 2, 0)) for x in (-1.16, .94)]), (0, .98, 1.5)); return _selesai(4.3, 24, (0, .3, 1.32))

# ---------- pelajaran 3: cerita penemuannya ----------
def _buku_besar(pos, u, w, putar=0):
    x, y, z = pos; _grup(lambda: (kubus((u[0], u[1], u[2]), (0, 0, u[2] / 2), mat('sampul ' + w, w, .55, lapis=.2, benjol=.15, frek=20), .05), kubus((u[0] - .1, u[1] + .02, u[2] - .16), (.08, 0, u[2] / 2), mat('tepi kertas', '#efe4c8', .9, benjol=.3, frek=40), .01)), (x, y, z), putar)
def _lilin_besar(x, y, t=1.5, nyala=60):
    bubut([(0, 0), (.62, 0), (.7, .1), (.2, .16), (.2, .3), (0, .3)], mat('kuningan', '#c9983f', .28, logam=1), (x, y, 0)); silinder(.24, t, (x, y, .3), mat('lilin', '#f7ecd2', .5, sss=.6), .05); bola(.12, (x, y, t + .5), pijar('api', '#ffb04a', 12), (1, 1, 2)); titik((x, y - .2, t + .8), nyala, '#ffab52', .1)
def f11v_cerita_1586():
    """Rantai empat belas bola di baji kayu: empat di lereng landai, dua di lereng curam, delapan menggantung."""
    s, z0 = .84, 3.15; L, R = Vector((-2.236 * s, z0)), Vector((2.236 * s, z0)); T = Vector((1.342 * s, z0 + 1.789 * s)); a = 1.132 * s; k = kayu('baji', '#d9a866', '#a97a42', 1, 'X'); profil([tuple(L), tuple(R), tuple(T)], 1.9, k, 0, .05)
    k2 = kayu('kaki baji', '#8f5f36', '#5f3d21', 1, 'Z'); kubus((.7, .5, z0 + .1), (0, .72, (z0 + .1) / 2), k2, .04); kubus((3.2, 1.7, .22), (0, .72, .11), kayu('alas baji', '#8f5f36', '#5f3d21', 1, 'X'), .04)
    n1, n2 = Vector((-(T - L).y, (T - L).x)).normalized(), Vector(((T - R).y, -(T - R).x)).normalized(); P = [L + (T - L) * ((i + .5) / 4) + n1 * .3 for i in range(4)] + [T + (R - T) * ((i + .5) / 2) + n2 * .3 for i in range(2)]
    for i in range(8): l = (i + .5) * s - 4 * s; x = -a * math.asinh(l / a); P.append(Vector((x, z0 - 3.02 * s + a * (math.sqrt(1 + (x and math.sinh(x / a)) ** 2) - 1))))
    pipa([(p.x, 0, p.y) for p in P], .05, mat('tali bola', '#efe3c4', .8), True, 'POLY'); W = [mat('bola biru', '#2f6fd0', .3, lapis=.7), mat('bola jingga', '#e88a1c', .3, lapis=.7), mat('bola abu', '#aab2c2', .3, lapis=.6)]; [bola(.3, (p.x, 0, p.y), W[0 if i < 4 else 1 if i < 6 else 2]) for i, p in enumerate(P)]
    _buku_besar((-4.3, 1.0, 0), (2.5, 1.8, .5), '#7b3b2e', .2); _buku_besar((-4.2, 1.05, .5), (2.2, 1.6, .4), '#2e5b73', -.15); _lilin_besar(4.0, 1.0); kertas((3.4, -1.3, .01), (2.0, 2.6), -.25, baris=8); layar('#4a6472', 40, 6, 20, 2.5, -.2); _meja_studio('#a9794b', '#7a5230'); kamera((0, -11.2, 4.4), (0, .2, 2.35), 42); return dict(terang=.05)
def _buku_terbuka(gambar, benih=3):
    """Buku tua terbuka 6,5 x 4,5. gambar(z, t) menggambar di halaman kanan; z(x) tinggi kertasnya, t tintanya."""
    a = random.Random(benih); p = mat('kertas tua', '#efe2bf', .9, ragam=.15, gelap='#ddcb9c'); z = lambda x: .32 * (1 - (abs(x) / 3.1) ** 2.2) ** .5 * .8 + .1 if abs(x) < 3.1 else .1; t = mat('tinta', '#3b3027', .8); kubus((6.5, 4.5, .1), (0, 0, .05), mat('sampul', '#6b2f26', .6), .03)
    for s in (-1, 1): lembar(lambda u, v, s=s: (s * (.03 + 3.05 * u), -2.1 + 4.2 * v, z(.35 + 2.7 * u) - .22 * max(0, 1 - u * 6)), 30, 2, p, tebal=.02)
    tinggi = lambda x: z(.35 + 2.7 * abs(x) / 3.08) + .03; baris = lambda x0, x1, y: pipa([(x0 + (x1 - x0) * i / 12, y, tinggi(x0 + (x1 - x0) * i / 12)) for i in range(13)], .022, t, jenis='POLY', sisi=2); [baris(-2.75, -2.75 + a.uniform(1.9, 2.3), 1.7 - .3 * j) for j in range(12)]; gambar(tinggi, t, baris)
def f11v_cerita_1687():
    """Buku tua dengan gambar jajar genjang gaya, pena bulu, apel, dan lilin."""
    def isi(z, t, baris):
        [baris(.5, .5 + l, y) for l, y in ((2.2, 1.7), (2.05, 1.42), (2.2, -1.45), (1.5, -1.73))]; A, B, C = (.6, .1), (2.05, .85), (1.35, -.95); E = (B[0] + C[0] - A[0], B[1] + C[1] - A[1]); W = [mat('gaya 1', '#2f62d9', .6), mat('gaya 2', '#e07b1a', .6), mat('hasil', '#7a3fd0', .6)]
        for p, q, m, r in ((A, B, W[0], .035), (A, C, W[1], .035), (B, E, t, .018), (C, E, t, .018), (A, E, W[2], .045)): pipa([(p[0] + (q[0] - p[0]) * i / 10, p[1] + (q[1] - p[1]) * i / 10, z(p[0] + (q[0] - p[0]) * i / 10) + .02) for i in range(11)], r, m, jenis='POLY', sisi=3)
    _grup(lambda: _buku_terbuka(isi), (-.3, 0, 0), .06); m = mat('bulu', '#f4f1ea', .8); _grup(lambda: (lembar(lambda u, v: (2.6 * u, 2.0 * u + (v - .5) * .75 * sin(pi * min(1, u * 1.05 + .02)) ** .7, .15 + .9 * u ** 1.5), 40, 6, m, tebal=.01), pipa([(-.5, -.4, .1), (.8, .6, .3), (2.6, 2.0, 1.05)], .035, m)), (3.35, -2.1, 0))
    bubut([(0, 0), (.55, 0), (.62, .1), (.6, .6), (.35, .8), (.4, .92), (.28, .92), (.25, .8), (0, .75)], mat('botol tinta', '#24324f', .1, lapis=1), (4.4, 1.9, 0)); _lilin_besar(-5.2, 1.5)
    bubut([(0, .12), (.28, .02), (.62, .2), (.78, .62), (.66, 1.04), (.3, 1.2), (.08, 1.1), (0, 1.06)], mat('apel', '#c8322b', .3, lapis=.6, ragam=.5, gelap='#dd8a35', frek=3), (-4.6, -1.5, 0)); antara((-4.6, -1.5, 1.05), (-4.5, -1.45, 1.45), .04, mat('tangkai', '#5a3a22', .8)); _meja_studio('#8c623c', '#5f3f25'); kamera((0, -8.8, 7.6), (0, .2, .1), 32); return dict(terang=.05)
def f11v_cerita_1843():
    """Seseorang bertopi menggores rumus di dinding batu sebuah jembatan kanal."""
    a = random.Random(6); W = [mat(f'batu jembatan {i}', w, .85, benjol=.35, frek=12, jarak=.03, ragam=.3, gelap=campur(w, '#5a5346', .22)) for i, w in enumerate(('#b9b2a3', '#a9a294', '#c6bfb0'))]; cx, r = 4.3, 2.3; busur = [(cx + r * cos(pi - pi * i / 24), .1 + r * sin(pi * i / 24)) for i in range(25)]
    profil([(-9, -1), (cx - r, -1)] + busur + [(cx + r, -1), (12, -1), (12, 4.6), (-9, 4.6)], .9, mat('semen', '#8d8778', .95), .5, 0)
    for j in range(8):
        x = -9 + (.0 if j % 2 else -.7)
        while x < 12:
            l = a.uniform(1.15, 1.6); K = [(x, .56 * j), (x + l, .56 * j), (x, .56 * j + .56), (x + l, .56 * j + .56)]
            if all(math.hypot(p - cx, q - .1) > r + .42 for p, q in K): kubus((l - .06, .3, .5), (x + l / 2, 0, .56 * j + .28), a.choice(W), .05)
            x += l
    for i in range(13): q0, q1 = pi * i / 13 + .012, pi * (i + 1) / 13 - .012; profil([(cx + k * cos(q), .1 + k * sin(q)) for k, q in ((r, q0), (r + .55, q0), (r + .55, q1), (r, q1))], .5, W[i % 3], .05, .04)
    kubus((22, 1.3, .35), (1.5, .4, 4.72), W[2], .06); kubus((21, .62, .7), (1.5, .55, 5.2), W[0], .05); kubus((9, .1, 1.2), (-3.1, -.2, 2.5), W[2], .05); teks('i² = j² = k² = ijk = −1', .78, (-2.35, -.27, 2.52), mat('goresan batu', '#2f2a24', .9), tebal=.01)
    _grup(lambda: orang(dict(leher=(.12, 2.0), tunduk=.12, siku=((.95, 1.55), (.1, .95)), tangan=((1.6, 2.35), (.25, 0)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#2b2f3d', celana='#4a4136', rambut='#5b4a3a'), (-7.35, -1.05, 1.32), .35, .56); m = mat('topi', '#1d2028', .5); _grup(lambda: (silinder(.62, .08, (0, 0, 0), m, .02), silinder(.42, .85, (0, 0, .05), m, .04)), (-7.25, -1.02, 3.25), 0, .72)
    kubus((9.6, 6, .3), (-6.6, -3.1, -.12), mat('jalan kanal', '#cbb98f', .95, benjol=.3, frek=8, ragam=.3, gelap='#bba779'), .05); kubus((60, 40, .1), (0, -5, -.55), mat('air kanal', '#3f7f8f', .08, lapis=.6, benjol=.25, frek=2.5, jarak=.05), 0); kubus((8, 6, .3), (10.9, -3.1, -.12), mat('tepi kanan', '#8dbb66', .95, ragam=.3, gelap='#6fa04f'), .05); _helai(-11.2, -1.9, -2.6, -.3, 900, h=(.1, .3)); [_semak(x, y, r) for x, y, r in ((9.0, -1.4, .7), (10.6, -1.9, .9))]
    kubus((80, 60, .2), (0, 34, -.3), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); [pohon(x, 9, 0, 2.2) for x in (-11, -6, 0, 6, 11)]; _siang((.45, .6, -.6), 3.0); kamera((-1.6, -14.4, 3.7), (-2.0, 0, 2.55), 34); return dict(terang=.05)
def f11v_cerita_1881():
    """Papan tulis kelas dengan tiga sumbu dan anak panah, dan setumpuk buku tipis di meja."""
    kubus((9.4, .2, 5.2), (0, 3.0, 4.3), kayu('bingkai papan', '#a56c3c', '#6b4123', 1, 'X'), .06); kubus((8.9, .1, 4.7), (0, 2.88, 4.3), mat('papan tulis', '#2c4a42', .85), .02); c = mat('kapur', '#f3f1e8', .95); W = [mat('kapur biru', '#7fb2ff', .9), mat('kapur jingga', '#ffb35c', .9), mat('kapur hijau', '#7fdd9a', .9)]; y = 2.8
    def panah(p, q, m, r=.045):
        p, q = Vector((p[0], y, p[1])), Vector((q[0], y, q[1])); d = (q - p).normalized(); antara(p, q - d * .3, r, m); antara(q - d * .38, q, r * 3.4, m, .004)
    O = (-2.1, 3.6); panah(O, (.1, 3.6), W[0]); panah(O, (-2.1, 5.9), W[1]); panah(O, (-3.5, 2.55), W[2]); [teks(t, .52, (x, y, z), c, tebal=.004) for t, x, z in (('i', .35, 3.55), ('k', -1.8, 6.05), ('j', -3.75, 2.75))]; panah((1.3, 2.9), (3.4, 3.7), W[0]); panah((3.4, 3.7), (3.0, 5.6), W[1]); panah((1.3, 2.9), (3.0, 5.6), c, .055)
    [teks(t, .46, (x, y, z), c, tebal=.004) for t, x, z in (('A', 2.6, 2.9), ('B', 3.65, 4.75), ('A + B', 1.35, 4.65))]; kubus((9.2, .3, .1), (0, 2.75, 1.72), kayu('rak kapur', '#a56c3c', '#6b4123', 1, 'X'), .03); [antara((x, 2.68, 1.83), (x + .5, 2.72, 1.83), .06, m) for x, m in ((-1.2, c), (-.3, W[1]), (.7, W[0]))]
    w = ['#b9c7a8', '#d8c39a', '#a9bdd1']; [_buku_besar((2.9 + a_, -.55 + b_, .2 * i), (2.3, 3.0, .2), w[i % 3], q) for i, (a_, b_, q) in enumerate(((0, 0, .1), (.05, .05, -.06), (-.04, 0, .14), (.06, .03, .02), (0, -.02, -.1)))]; t = mat('tinta', '#3a3a34', .9); _grup(lambda: ([teks(k, u, (0, z_, .004), t, (0, 0, 0)) for k, u, z_ in (('ELEMENTS OF', .2, .85), ('VECTOR', .4, .4), ('ANALYSIS', .32, -.05), ('1881', .24, -.9))]), (2.9, -.57, 1.005), -.1)
    kertas((-2.6, -.6, .01), (2.3, 3.0), .15, baris=9); antara((-1.0, -1.2, .08), (-.1, -.7, .08), .07, c); kubus((1.5, .7, .4), (-4.6, .3, .2), mat('penghapus', '#6b4123', .7), .06); kubus((1.5, .72, .18), (-4.6, .3, .06), mat('kain penghapus', '#d9d2c4', .95), .04)
    kubus((60, .2, 24), (0, 3.3, 8), mat('dinding kelas', '#d8cdb8', .95), 0); _meja_studio('#9a6b41', '#6b4525'); lampu((0, -4, 10), 700, 4, '#fff1dc', (0, 3, 4)); kamera((0, -11.6, 5.2), (0, 1.3, 3.05), 36); return dict(terang=.05)

# ---------- pelajaran 4: rentang resultan ----------
TARIK = dict(leher=(-1.05, 1.72), tunduk=.10, siku=((0, 1.0), (.2, 1.05)), tangan=((.95, 1.35), (1.65, 1.35)), lutut=((1.0, -.62), (.45, -.95)), kaki=((1.75, -1.88), (.95, -1.98)))
def _ban_rebah(x, y, z, r, s=1): return bubut([(r * p, r * q) for p, q in ((.52, .06), (.6, 0), (.88, 0), (.98, .07), (1, .16), (1, .36), (.98, .45), (.88, .52), (.6, .52), (.52, .46), (.52, .06))], mat('ban rebah', '#2b2e36', .8, benjol=.35, frek=16, jarak=.03), (x, y, z), seg=96, tutup=False)
def _tambang(p, q, r=.045): m = mat('tali', '#e3c78f', .9, benjol=.8, frek=9, jarak=.03); antara(p, q, r, m)
def f11v_ban():
    """Dua anak menarik satu ban dengan dua tali yang membentuk sudut."""
    _padang(); _ban_rebah(0, -1.5, 0, 1.25); [cincin_tanah(0, -1.5, r, .02, mat('alur ban', '#3b3f49', .8), .655) for r in (.8, .95, 1.1)]; kubus((1.9, 5, .04), (0, -4.6, .0), mat('jejak seret', '#b99a63', .95, benjol=.6, frek=8, ragam=.4), .02)
    for x, y, w in ((-3.9, 1.5, dict(baju='#2f6fd0', celana='#33415c')), (3.9, 1.5, dict(baju='#e08a1e', celana='#4a3a63', kuncir=True, rambut='#17130f'))):
        q = math.atan2(-1.5 - y, -x); s = .52; _grup(lambda: orang(TARIK, **w), (x, y, 2.2 * s), q, s); h = (x + 1.35 * s * cos(q), y + 1.35 * s * sin(q), (2.2 + 1.35) * s); e = (-1.18 * cos(q), -1.5 - 1.18 * sin(q), .42); _tambang(h, e); _tambang(h, (x + .3 * cos(q), y + .3 * sin(q), 1.6))
    [pohon(x, y, 0, s) for x, y, s in ((-8.6, 6.4, 1.3), (8.4, 6.9, 1.35), (-3.2, 9.6, 1.4), (3.4, 10.2, 1.5))]; [_semak(x, y, r) for x, y, r in ((-6.4, 3.8, .6), (6.6, 3.7, .65), (0, 7.2, .7), (-8.4, -1.2, .5), (8.2, -1.0, .5))]; _helai(-9, 9, -5.5, 4, 7000); _belakang(18); _siang((.5, .6, -.75), 3.2); kamera((0, -11.6, 6.1), (0, .1, .9), 32); return dict(terang=.1)
def f11v_ban_atas(): _ban_rebah(0, 0, 0, 2.0); [cincin_tanah(0, 0, r, .05, mat('alur ban', '#454a56', .7), 1.02) for r in (1.28, 1.55, 1.8)]; return _atas(4.8)
def _penarik_atas(baju, **w): _grup(lambda: orang(TARIK, arah=-1, baju=baju, celana='#33415c', **w), (.1, 0, 0), 0, .9); return _atas(4.4)
def f11v_penarik_biru():
    """Anak yang menarik tali ke kanan, dilihat dari atas; genggamannya di tepi kiri. 44 x 30."""
    return _penarik_atas('#2f6fd0')
def f11v_penarik_jingga(): return _penarik_atas('#e08a1e', rambut='#17130f', kuncir=True)
def f11v_rumput_atas():
    """Lapangan rumput dari atas dengan bunga kecil, 360 x 230."""
    kubus((38, 26, .2), (0, 0, -.3), mat('rumput lapangan', '#a4cf82', .95, ragam=.35, gelap='#86b867', frek=1.4, benjol=.3), 0); a = random.Random(8); b = [mat('bunga putih', '#ffffff', .6), mat('bunga kuning', '#ffd75e', .6)]
    for _ in range(46): x, y = a.uniform(-17.4, 17.4), a.uniform(-11, 11); m = b[a.random() < .4]; [bola(.09, (x + .13 * cos(q), y + .13 * sin(q), -.12), m, (1, 1, .5), 10) for q in (0, 1.26, 2.51, 3.77, 5.03)]; bola(.07, (x, y, -.1), b[1], seg=10)
    return _atas(tembus=False)

# ---------- pelajaran 5: komponen vektor ----------
def _pesawat(w='#d9302c'):
    """Pesawat aerobatik bersayap rendah, hidungnya ke kanan, panjangnya kira-kira 5,6 satuan."""
    b, p, h = mat('badan pesawat', '#f4f5f8', .3, lapis=.8), mat('cat pesawat', w, .3, lapis=.8), mat('hitam pesawat', '#23262e', .5)
    bubut([(0, 0), (.1, 0), (.2, .25), (.42, 1.9), (.5, 3.0), (.5, 4.0), (0, 4.0)], b, (-2.75, 0, 0), rot=(0, pi / 2, 0)); bubut([(0, 0), (.505, 0), (.5, .75), (.4, 1.15), (.2, 1.3), (0, 1.3)], p, (1.2, 0, 0), rot=(0, pi / 2, 0)); bubut([(0, 0), (.2, 0), (.13, .28), (0, .4)], h, (2.45, 0, 0), rot=(0, pi / 2, 0)); silinder(1.0, .02, (2.55, 0, 0), mat('baling pesawat', '#aeb8cc', .3, alfa=.28), .004, (0, pi / 2, 0))
    lempeng([(-.55, -3.1), (.05, -3.1), (.75, 0), (.05, 3.1), (-.55, 3.1), (-.7, 0)], .15, p, (.45, 0, -.24), tumpul=.05); lempeng([(-.25, -1.15), (.1, -1.15), (.4, 0), (.1, 1.15), (-.25, 1.15), (-.3, 0)], .1, p, (-2.4, 0, .06), tumpul=.03); profil([(-2.8, .05), (-1.75, .12), (-2.35, 1.1), (-2.85, 1.1)], .1, p, 0, .03)
    bola(.44, (.3, 0, .4), mat('kanopi', '#26394f', .06, lapis=1), (1.75, .78, .82)); [(antara((.95, .55 * q, -.2), (1.05, .8 * q, -.78), .05, b), silinder(.2, .13, (1.05, .8 * q + .065, -.82), h, .03, (pi / 2, 0, 0))) for q in (-1, 1)]; [kubus((1.7, .02, .09), (-.85, q * .43, .06), p, .01) for q in (-1, 1)]
def f11v_pesawat():
    """Pesawat kecil dari samping, hidungnya ke kanan; 64 x 32."""
    _pesawat(); return _selesai(6.4, 9, (0, 0, .1))
def f11v_lepas_landas():
    """Pesawat aerobatik menanjak di atas landasan saat matahari tepat di atas; bayangannya jatuh lurus di bawahnya."""
    _padang('#93c06d', '#76a855'); a = mat('aspal landasan', '#596070', .92, benjol=.2, frek=20); kubus((120, 5.6, .08), (0, 0, 0), a, 0); p = mat('marka landasan', '#f6f6f2', .8); [kubus((120, .14, .02), (0, y, .05), p, 0) for y in (-2.55, 2.55)]; [kubus((2.4, .3, .02), (-44 + 4.6 * i, 0, .05), p, 0) for i in range(20)]
    q = rad(30); x, z = 2.7, 4.75; _grup(lambda: [_grup(_pesawat, (0, 0, 0), 0, 1)], (0, 0, 0)); g = [o for o in kol.objects if o.type == 'EMPTY'][-1]; g.location = (x, 0, z); g.rotation_euler = (0, -q, 0); r = random.Random(5); m = mat('asap', '#ffffff', .95, alfa=.62, sss=.2)
    for i in range(46): u = i / 45; d = 2.9 + 6.3 * u; s = .1 + .34 * u; o = bola(s * r.uniform(.8, 1.15), (x - d * cos(q) + r.uniform(-.1, .1) * u, r.uniform(-.2, .2) * u, z - d * sin(q) + r.uniform(-.12, .12) * u), m, seg=20); o.visible_shadow = False
    _grup(lambda: (silinder(3.5, 6, (0, 3, 0), mat('hanggar', '#dfe4ee', .6), .06, (pi / 2, 0, 0), 64, 0, pi), silinder(3.62, 5.6, (0, 2.9, 0), mat('atap hanggar', '#4c78c8', .5), .04, (pi / 2, 0, 0), 64, 0, pi), kubus((4.4, .12, 2.3), (0, -3.03, 1.15), mat('pintu hanggar', '#7c8aa5', .5), .03), [kubus((.06, .14, 2.3), (x, -3.05, 1.15), mat('rusuk pintu', '#5f6d8a', .5), 0) for x in (-1.1, 0, 1.1)]), (-9.0, 15, 0), .18); _grup(lambda: (kubus((1.5, 1.5, 5), (0, 0, 2.5), mat('menara kendali', '#eef1f6', .6), .08), kubus((2.3, 2.3, 1.1), (0, 0, 5.4), mat('kaca menara', '#3b5f86', .1, lapis=1), .1), kubus((2.6, 2.6, .25), (0, 0, 6.05), mat('atap menara', '#d9493a', .5), .06)), (12.2, 14, 0), -.1)
    antara((-7.2, 4.2, 0), (-7.2, 4.2, 2.6), .06, mat('tiang angin', '#f4f4f0', .5)); [antara((-7.2 + .42 * i, 4.2, 2.5 - .03 * i), (-7.2 + .42 * (i + 1), 4.2, 2.47 - .03 * i), .27 - .035 * i, mat(f'kantong angin {i % 2}', ('#e8562c', '#ffffff')[i % 2], .7), .235 - .035 * i) for i in range(5)]; _belakang(24, 4); [_semak(x_, y_, r_) for x_, y_, r_ in ((-5.2, 6.4, .6), (5.4, 6.0, .55), (3.8, 7.2, .7), (-11.4, 5.4, .6), (11.6, 5.8, .7))]
    langit([(-1, '#a9c0a0'), (0, '#fdf3dd'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .75); matahari((0, .03, -1), 3.2, '#fff4de', 1.5); kamera((.1, -14.9, 6.5), (.05, 0, 2.95), 31); return dict(terang=.1)
def _langit_datar(H, bawah='#b9e0fb', atas='#4a9deb'): kubus((38, .2, H / 10 + 2), (0, 14, 0), _gradasi('langit siang', [(0, '#fdf3df'), (.3, bawah), (1, atas)], 1.75), 0)
def _awan(x, y, z, s, m=None): m = m or mat('awan', '#ffffff', 1, sss=.3, pijar=.8); [bola(r * s, (x + dx * s, y, z + dz * s), m, (1.2, 1, .8), 32) for dx, dz, r in ((0, 0, .6), (.6, -.08, .45), (-.6, -.05, .48), (.25, .25, .4), (-1.05, -.15, .3), (1.05, -.18, .28))]
def f11v_landasan():
    """Landasan dari samping dengan langit, 360 x 250; permukaan landasannya di y = 218."""
    _langit_datar(250); z = -9.3; [_awan(x, 10, h, s) for x, h, s in ((-3.5, 9.2, 1.5), (6.5, 10.2, 1.1), (13.2, 5.2, 1.7), (3.2, 4.4, 1.0))]; [lembar(lambda u, v, k=k: (-20 + 40 * u, 9 - k, z - 1 + v * (1 + (2.6 - k) * (.75 + .5 * noise.noise(Vector((u * 4 + 7 * k, k, 0)))))), 120, 3, mat(f'bukit {k}', w, .95)) for k, w in enumerate(('#a8cbb0', '#8dbd84'))]
    [cemara(x, 6, z - .1, t) for x, t in ((-16.6, 1.9), (-15.4, 1.5), (-8.6, 1.6), (4.4, 1.5), (11.6, 1.8), (15.8, 1.6), (17, 2.0))]; kubus((38, 6, .9), (0, 1, z - .45), mat('landasan', '#5d6474', .9, benjol=.2, frek=12), .04); kubus((38, 6.02, 3), (0, 1, z - 2.4), mat('tanah landasan', '#b08c62', .95, benjol=.2, frek=5, ragam=.2, gelap='#9a7850'), .04); kubus((38, .06, .16), (0, -2.03, z - .1), mat('tepi landasan', '#f4f4f0', .8), 0); return _selesai(36, 0, terang=.1) | dict(tembus=False)

# ---------- pelajaran 6: besar dan arah dari komponen ----------
def _kapal_ikan(w='#2f7fd0'):
    """Kapal nelayan kayu, haluannya ke kanan, panjangnya kira-kira 7 satuan."""
    f = lambda u: max(.02, (1 - max(0, (u - .45) / .55) ** 2.4) ** .8 * (.82 + .18 * min(1, u / .25))); naik = lambda u: 1.35 * max(0, (u - .5) / .5) ** 2 + .25 * max(0, (.25 - u) / .25) ** 2; badan = lambda u, v, k=1: ((u - .5) * 7 + .35 * max(0, u - .8) * 3 * abs(2 * v - 1), sin((v - .5) * pi) * 1.15 * f(u) * k, .95 - .95 * cos((v - .5) * pi) * (.5 + .5 * f(u)) + naik(u) * abs(2 * v - 1) ** .7)
    lembar(badan, 40, 16, mat('lambung ikan', w, .35, lapis=.5), tebal=.07); [pipa([badan(i / 30, q, 1.02) for i in range(31)], .075, mat('bibir kapal', '#fdf8ea', .4, lapis=.4), jenis='POLY') for q in (0, 1)]; [pipa([(badan(i / 30, q, 1.03)[0], badan(i / 30, q, 1.03)[1], badan(i / 30, q)[2] - .22) for i in range(30)], .05, mat('garis kapal', '#e8562c', .4), jenis='POLY') for q in (.03, .97)]
    lembar(lambda u, v: ((u * .88 + .03 - .5) * 7, (2 * v - 1) * 1.08 * f(u * .88 + .03), .78 + .55 * max(0, (u - .6) / .4) ** 2), 30, 4, kayu('geladak ikan', '#d9a866', '#a97a42', 1, 'X')); pt = mat('kabin ikan', '#fbfaf5', .45, lapis=.4); kubus((1.7, 1.45, 1.15), (-1.55, 0, 1.35), pt, .08); kubus((2.0, 1.75, .14), (-1.55, 0, 1.98), mat('atap kabin', '#e8562c', .4, lapis=.4), .05); k = mat('kaca kabin', '#26394f', .08, lapis=1); kubus((.06, 1.1, .5), (-.69, 0, 1.55), k, .03); [kubus((1.2, .04, .45), (-1.55, q * .73, 1.55), k, .03) for q in (-1, 1)]
    m = mat('tiang ikan', '#7a5638', .7); antara((.35, 0, .8), (.35, 0, 4.0), .07, m); antara((.35, 0, 3.4), (-2.3, 0, 2.5), .045, m); antara((.35, 0, 3.6), (3.1, 0, 2.1), .025, m); j = mat('bendera kecil', '#f0b429', .7); [jala('kain', [(x, 0, 3.6 - (x - .35) * .545), (x + .34, 0, 3.6 - (x + .34 - .35) * .545), (x + .17, .05, 3.2 - (x + .17 - .35) * .545)], [(0, 1, 2)], (j, mat('bendera merah', '#e8562c', .7), mat('bendera hijau', '#2f9a78', .7))[i % 3], halus=False) for i, x in enumerate((.55, 1.0, 1.45, 1.9, 2.35))]
    [bola(r, (x, y, 1.0), mat('jala', '#3f8f7a', .95, benjol=1, frek=16, jarak=.06), (1.3, 1, .55), 24, goyang=.2) for x, y, r in ((1.15, -.25, .42), (1.55, .25, .36))]; [bola(.13, (1.2 + .22 * i, -.62 + .05 * i, 1.12), mat('pelampung jala', '#f0b429', .4, lapis=.4), seg=16) for i in range(4)]
def f11v_nelayan():
    """Kapal nelayan di laut terbuka pagi hari, daratan tinggal garis tipis di belakangnya."""
    _laut(420, 460); _grup(_kapal_ikan, (.2, .4, -.38), -.32, 1); b = mat('buih', '#eef8fc', .6, alfa=.7); a = random.Random(2)
    for i in range(60): u = a.random(); x, y = -3.4 - 4.6 * u, 1.55 + 1.5 * u + a.uniform(-.55, .55) * (.5 + u); lembar(lambda p, q, x=x, y=y, r=a.uniform(.05, .15): (x + r * 2.4 * (2 * p - 1), y + r * .5 * (2 * q - 1), .07), 2, 1, b)
    [lembar(lambda u, v, k=k: (-150 + 320 * u, 150 + 20 * k + v * 8, -1 + v * (5 + 7 * k) * max(.03, .35 + .7 * noise.noise(Vector((u * 6 + k * 5, k, 0))))), 200, 3, mat(f'pulau {k}', w, .95)) for k, w in enumerate(('#7f9fae', '#a9bccb'))]; w = mat('camar', '#ffffff', .8)
    for x, y, z, s in ((-5.4, 8, 3.7, .5), (-4.2, 10, 4.3, .42), (5.6, 9, 4.0, .5)): pipa([(x - s, y, z + s * .28), (x - s * .4, y, z + s * .42), (x, y, z), (x + s * .4, y, z + s * .42), (x + s, y, z + s * .28)], .05, w)
    langit([(-1, '#8fb4c9'), (0, '#ffe3bd'), (.12, '#fbd9b8'), (.35, '#b5d3ee'), (1, '#6ea6df')], .95); matahari((-.55, .5, -.6), 3.4, '#ffdca8', 2); kamera((0, -12.6, 4.2), (0, .4, 1.8), 34); return dict(terang=.1)
def f11v_laut_peta():
    """Laut dari atas dengan pulau pelabuhan di tengah (180, 150), 360 x 300."""
    kubus((38, 32, .2), (0, 0, -.5), mat('laut peta', '#7cc3df', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.2, gelap='#6ab7d6'), 0); n = 60; T = lambda k: [((k + .22 * k * noise.noise(Vector((cos(2 * pi * i / n) * 1.3, sin(2 * pi * i / n) * 1.3, 4)))) * cos(2 * pi * i / n), (k + .22 * k * noise.noise(Vector((cos(2 * pi * i / n) * 1.3, sin(2 * pi * i / n) * 1.3, 4)))) * sin(2 * pi * i / n)) for i in range(n)]
    [lempeng(T(k), .2, mat(f'pulau {k}', w, .9), (0, 0, z), tumpul=.05) for k, w, z in ((2.5, '#a9dfe2', -.42), (2.0, '#efdcae', -.32), (1.6, '#9ccb7f', -.22))]; silinder(.42, .3, (0, 0, -.1), mat('suar peta', '#f7f4ea', .6), .04); silinder(.3, .3, (0, 0, .1), mat('suar merah peta', '#d9493a', .5), .04); bola(.17, (0, 0, .45), pijar('lampu suar', '#ffe9a8', 2)); [_rumah_atas(x, y, w, .3, q) for x, y, w, q in ((-.95, .5, '#c9643f', .3), (.85, .75, '#8f9fc0', -.4), (.75, -.75, '#d9775a', .5))]; [bola(.22, (x, y, 0), mat('daun peta', '#5f9f4c', .85, benjol=.6, frek=4), seg=20, goyang=.2) for x, y in ((-.5, 1.05), (-1.0, -.5), (.1, -1.1), (1.2, .05))]
    return _atas(tembus=False)
def _cincin_pelampung(x, y):
    """Pelampung penolong berbelang di geladak."""
    [_potongan_cincin(x, y, a, w) for a, w in ((0, '#ffffff'), (45, '#e8562c'), (90, '#ffffff'), (135, '#e8562c'), (180, '#ffffff'), (225, '#e8562c'), (270, '#ffffff'), (315, '#e8562c'))]
def _potongan_cincin(x, y, a, w): lembar(lambda u, v: (x + (.27 + .085 * cos(2 * pi * v)) * cos(rad(a) + u * pi / 4), y + (.27 + .085 * cos(2 * pi * v)) * sin(rad(a) + u * pi / 4), .42 + .085 * sin(2 * pi * v)), 12, 16, mat('pelampung' + w, w, .5, lapis=.3))
def _kapal_atas(w, atap, jala_=True):
    """Kapal kecil dari atas, haluannya ke kanan; 44 x 20."""
    S = lambda k: [(-1.9 * k, -.62 * k), (.5 * k, -.72 * k), (1.35 * k, -.45 * k), (2.05 * k, 0), (1.35 * k, .45 * k), (.5 * k, .72 * k), (-1.9 * k, .62 * k)]; lempeng(S(1), .4, mat('lambung atas', w, .4, lapis=.5), tumpul=.08); lempeng(S(.86), .4, kayu('geladak atas', '#e0b47c', '#b3834c', 1, 'X'), (0, 0, .07), tumpul=.03); kubus((1.15, .92, .5), (-.85, 0, .5), mat('kabin atas', '#fbfaf5', .5), .1); kubus((.8, .62, .1), (-.85, 0, .8), mat('atap atas', atap, .5), .04); [bola(.2, (x, y, .35), mat('jala', '#3f8f7a', .95, benjol=1, frek=16), (1.2, 1, .5), 20) for x, y in ((.35, -.2), (.7, .18)) if jala_]; jala_ or _cincin_pelampung(.55, 0); return _atas(4.4)
def f11v_kapal_atas(): return _kapal_atas('#2f7fd0', '#e8562c')
def f11v_penolong(): return _kapal_atas('#e8562c', '#2f5fb0', False)

# ---------- pelajaran 7: vektor di ruang ----------
def _plus(x, z, r, t): return [(x + a, z + b) for a, b in ((-t, -r), (t, -r), (t, -t), (r, -t), (r, t), (t, t), (t, r), (-t, r), (-t, t), (-r, t), (-r, -t), (-t, -t))]
def f11v_obat():
    """Drone membawa kotak obat ke atap rumah sakit."""
    _padang(); w, c = mat('dinding rs', '#f6f8fb', .6), mat('jendela rs', '#7fb6d9', .08, lapis=.8); kubus((9.5, 6, 3.4), (1.6, 3.2, 1.7), w, .08); kubus((4.2, 5, 5.6), (7.0, 4.4, 2.8), w, .08); [kubus((.95, .08, .85), (-2.3 + 1.45 * i, .17, 1.05 + 1.35 * j), c, .04) for i in range(5) for j in range(2)]; [kubus((.8, .08, .8), (5.75 + 1.2 * i, 1.87, 1.1 + 1.35 * j), c, .04) for i in range(3) for j in range(4)]
    kubus((9.7, 6.2, .22), (1.6, 3.2, 3.5), mat('atap rs', '#c9d2df', .8), .05); silinder(1.75, .08, (.7, 2.9, 3.6), mat('landasan rs', '#3f6fd0', .7), .02); silinder(1.55, .02, (.7, 2.9, 3.68), mat('cincin landasan', '#ffffff', .7), .004); silinder(1.42, .02, (.7, 2.9, 3.695), mat('landasan rs 2', '#3f6fd0', .7), .004); teks('H', 1.9, (.7, 2.9, 3.725), mat('huruf H', '#ffffff', .7), (0, 0, 0), .004); profil(_plus(4.6, 2.95, .5, .17), .16, mat('tanda plus', '#2f9a78', .5, lapis=.4), .06, .03)
    def d(): _drone(1, '#f4f5f8', '#4fe08a'); kubus((1.3, 1.0, .85), (0, 0, -1.35), mat('kotak obat', '#fbfaf5', .5), .1); profil(_plus(0, -1.35, .28, .09), .06, mat('plus kotak', '#2f9a78', .5), -.52, .01); [antara((x, y, -.35), (x * .9, y * .9, -.95), .03, mat('tali kotak', '#5a6072', .7)) for x in (-.5, .5) for y in (-.35, .35)]
    _grup(d, (-2.9, -.4, 5.9), .35, .72); _anak(-1.75, 1.5, 3.61, .34, .15, dict(leher=(0, 2.0), tunduk=-.08, siku=((.6, 1.55), (.65, 1.55)), tangan=((1.2, 2.35), (1.25, 2.3)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#3fb8a8', celana='#3fb8a8', kuncir=True)
    kubus((60, 4, .06), (0, -4.6, .0), mat('jalan rs', '#646b7a', .9), 0); [kubus((1.5, .12, .02), (-14 + 3 * i, -4.6, .04), mat('marka', '#f4f4f0', .8), 0) for i in range(10)]; [_semak(x, y, r) for x, y, r in ((-4.0, -.9, .55), (-2.4, -1.1, .5), (1.2, -1.1, .55), (3.2, -1.0, .5), (8.4, .6, .6), (-7.4, 1.0, .7))]; [pohon(x, y, 0, s) for x, y, s in ((-7.0, 5.6, 1.4), (-9.6, 3.6, 1.3), (11.4, 3.2, 1.4))]; _belakang(18); _siang((.5, .6, -.75), 3.2); kamera((-.6, -12.4, 7.4), (.5, 1.4, 3.05), 30); return dict(terang=.05)

# ---------- pelajaran 8: penjumlahan lewat komponen ----------
TENDANG = dict(leher=(-.12, 2.0), siku=((.7, 1.2), (-.6, 1.1)), tangan=((1.1, .7), (-1.1, .65)), lutut=((.75, -.75), (-.05, -1.05)), kaki=((1.55, -1.3), (-.15, -2.1)))
def _garis_lapangan(m, z=0):
    """Garis lapangan sepak bola 66 x 44 m, 1 m = 0,5 satuan, berpusat di (0, 0)."""
    [kubus(u, (x, y, z), m, 0) for u, x, y in (((33, .14, .02), 0, 11), ((33, .14, .02), 0, -11), ((.14, 22, .02), 16.5, 0), ((.14, 22, .02), -16.5, 0), ((.14, 22, .02), 0, 0))]; cincin_tanah(0, 0, 3.4, .07, m, z); silinder(.2, .02, (0, 0, z), m, .004)
    for q in (-1, 1): [kubus(u, (q * x, y, z), m, 0) for u, x, y in (((.14, 13, .02), 11.5, 0), ((5, .14, .02), 14, 6.5), ((5, .14, .02), 14, -6.5), ((.14, 6, .02), 14.4, 0), ((2.1, .14, .02), 15.45, 3), ((2.1, .14, .02), 15.45, -3))]
def f11v_lapangan():
    """Lapangan sepak bola dari atas, 360 x 250; garis tepinya dari (15, 15) sampai (345, 235), 1 m = 5 satuan."""
    kubus((38, 27, .2), (0, 0, -.31), mat('rumput belang 1', '#7dba5c', .95, ragam=.15, gelap='#74ad55', frek=3), 0); [lembar(lambda u, v, i=i: (-18 + 6 * i + 3 * u, -13.5 + 27 * v, -.205), 1, 1, mat('rumput belang 0', '#8fc96d', .95, ragam=.15, gelap='#84bd63', frek=3)) for i in range(6)]; _garis_lapangan(mat('garis lapangan', '#ffffff', .8), -.19); return _atas(tembus=False)
def _gawang(x, y, putar, s=1):
    def isi():
        m, j = mat('tiang gawang', '#ffffff', .35, lapis=.5), mat('jaring gawang', '#ffffff', .9, alfa=.6); [antara((0, q * 2.6, 0), (0, q * 2.6, 2.0), .08, m) for q in (-1, 1)]; antara((0, -2.6, 2.0), (0, 2.6, 2.0), .08, m); [pipa([(0, -2.6 + .325 * i, 2.0), (.7, -2.6 + .325 * i, 1.95), (1.5, -2.6 + .325 * i, 0)], .012, j, jenis='POLY', sisi=2) for i in range(17)]; [pipa([(.7 + .8 * u, -2.6, 1.95 * (1 - u)), (.7 + .8 * u, 2.6, 1.95 * (1 - u))], .012, j, jenis='POLY', sisi=2) for u in (0, .17, .34, .5, .67, .84, 1)]
    return _grup(isi, (x, y, 0), putar, s)
def f11v_sepak_bola():
    """Tiga anak mengoper bola di lapangan; bolanya baru ditendang."""
    kubus((160, 160, .2), (0, 40, -.1), mat('rumput bola', '#7fbb5e', .95, ragam=.3, gelap='#68a54a', frek=1.2), 0); p = mat('garis lapangan', '#ffffff', .8); [kubus(u, (x, y, .01), p, 0) for u, x, y in (((40, .16, .02), 0, 7.4), ((.16, 20, .02), 8.6, -2.6), ((5.4, .16, .02), 5.9, 4.4), ((.16, 7.6, .02), 3.2, .6), ((5.4, .16, .02), 5.9, -3.2))]; _gawang(8.7, .6, 0, .95)
    _anak(-5.0, -2.2, 0, .5, .35, TENDANG, baju='#d9493a', celana='#ffffff', rambut='#17130f'); _anak(-.9, 3.6, 0, .5, -2.2, dict(DIAM, siku=((.55, 1.15), (.45, 1.1)), tangan=((.95, .7), (.9, .6)), lutut=((.35, -1.0), (.15, -1.05)), kaki=((.1, -2.05), (-.1, -2.1))), baju='#d9493a', celana='#ffffff', kuncir=True); _anak(4.4, -1.6, 0, .5, 2.7, dict(DIAM, siku=((.4, 1.7), (.1, .9)), tangan=((.7, 2.7), (.25, .1))), baju='#d9493a', celana='#ffffff', rambut='#4a2f1e')
    bola_kaki(.34, (-3.0, -.85, .42), 1.1); b = mat('jejak bola', '#ffffff', .9, alfa=.5); [bola(.05 + .012 * i, (-4.1 + .16 * i, -1.55 + .1 * i, .3 + .015 * i), b, seg=12) for i in range(5)]; k = mat('kerucut', '#f08a24', .5); [bubut([(0, 0), (.3, 0), (.28, .05), (.06, .6), (0, .6)], k, (x, y, 0)) for x, y in ((-7.4, 1.8), (-6.2, 4.4), (1.2, -4.0))]
    _helai(-10, 10, -6.5, 6, 9000, h=(.05, .13)); _belakang(15, 6); [_semak(x, 10.5, r) for x, r in ((-8.4, .8), (-3.6, .7), (2.0, .8), (6.4, .75), (11, .8))]; _siang((.5, .6, -.75), 3.2); kamera((.1, -12.4, 6.2), (.3, .4, .85), 31); return dict(terang=.1)
def f11v_pemain_atas():
    """Pemain bola dari atas, menghadap ke kanan, 26 x 26."""
    _grup(lambda: orang(dict(DIAM, siku=((.75, 1.25), (.35, 1.1)), tangan=((1.15, .75), (.75, .55)), lutut=((.45, -.95), (-.1, -1.05)), kaki=((.35, -2.05), (-.5, -1.95))), baju='#d9493a', celana='#ffffff', rambut='#17130f'), (-.25, 0, 0), 0, .9); return _atas(2.4)
def f11v_bola_atas():
    """Bola sepak dari atas, 16 x 16."""
    bola_kaki(1.0, (0, 0, 0), .55); return _atas(2.2)

# ---------- pelajaran 9: rumus kosinus dan sinus ----------
def _peti_kemas(x, y, z, l, b, t, w):
    """Peti kemas bergaris-garis tegak di sisinya."""
    kubus((l, b, t), (x, y, z), mat('peti kemas ' + w, w, .6), .02); g = mat('alur ' + w, w, .75, gelap='#1d2330', ragam=.25); [kubus((.03, b + .03, t * .86), (x - l / 2 + l * (i + .5) / 9, y, z), g, 0) for i in range(9)]
KEMAS = ('#c8452f', '#2f6fb0', '#e0a030', '#2f8f74', '#8a93a6', '#d9743a', '#3f5f8f', '#b8bfca')
def _kapal_besar():
    """Kapal peti kemas, haluannya ke +x, panjangnya 20; garis airnya z = 0."""
    f = lambda u: max(.03, (1 - max(0, (u - .72) / .28) ** 2.2) ** .75 * (.9 + .1 * min(1, u / .06))); naik = lambda u: 1.0 * max(0, (u - .82) / .18) ** 1.5; q = lambda v, e: (1 if v > 0 else -1) * abs(v) ** e
    badan = lambda u, v: ((u - .5) * 20 + 1.7 * max(0, (u - .86) / .14) * abs(2 * v - 1) ** 3, q(sin((v - .5) * pi), .35) * 1.9 * f(u), 2.1 + naik(u) * abs(2 * v - 1) ** 2 - 3.3 * max(0, cos((v - .5) * pi)) ** .35)
    lembar(badan, 120, 60, mat('lambung besar', '#26395f', .4, lapis=.4), tebal=.05); [pipa([(badan(i / 60, e)[0], badan(i / 60, e)[1] * 1.012, badan(i / 60, e)[2] - .06) for i in range(61)], .07, mat('bibir besar', '#f4f4ee', .5), jenis='POLY') for e in (0, 1)]
    P = [((u - .5) * 20 + 1.6 * max(0, (u - .86) / .14), 1.84 * f(u)) for u in [i / 40 * .985 for i in range(41)]]; lempeng(P + [(x, -y) for x, y in reversed(P)], .1, mat('geladak besar', '#8c4a3c', .8), (0, 0, 1.75), tumpul=.02)
    a = random.Random(4)
    for i in range(6):
        for j in range(4):
            for k in range(3 - (i in (0, 5)) - (a.random() < .25)): _peti_kemas(-4.6 + 2.05 * i, -1.35 + .9 * j, 2.3 + .78 * k, 1.95, .84, .74, a.choice(KEMAS))
    pt, kc = mat('anjungan besar', '#f6f7f9', .5), mat('kaca besar', '#24364d', .08, lapis=1); kubus((1.9, 3.3, 3.2), (-7.4, 0, 3.4), pt, .05); kubus((1.5, 3.8, .75), (-7.2, 0, 5.3), pt, .05); kubus((.06, 3.5, .42), (-6.44, 0, 5.36), kc, .01); [kubus((.06, .36, .36), (-6.44, -1.2 + .6 * i, 2.7 + .8 * k), kc, .02) for i in range(5) for k in range(3)]; kubus((1.1, 1.1, 1.5), (-8.7, 0, 5.2), mat('cerobong besar', '#d9493a', .5), .08); kubus((1.14, 1.14, .3), (-8.7, 0, 5.6), mat('pita cerobong', '#f4f4ee', .5), .04); antara((-7.2, 0, 5.6), (-7.2, 0, 7.2), .06, pt)
    silinder(.09, .55, (8.6, 0, 3.0), mat('bolar', '#2b2e36', .5), .02); antara((8.2, 0, 2.6), (8.2, 0, 4.4), .05, pt)
def _tunda(w='#e8762c'):
    """Kapal tunda, haluannya ke +x, panjangnya 6; bannya menjadi bantalan."""
    f = lambda u: max(.05, (1 - max(0, (u - .62) / .38) ** 2.6) ** .7 * (.88 + .12 * min(1, u / .15))); naik = lambda u: .7 * max(0, (u - .45) / .55) ** 2; badan = lambda u, v, k=1: ((u - .5) * 6, sin((v - .5) * pi) * 1.25 * f(u) * k, .85 - 1.1 * max(0, cos((v - .5) * pi)) ** .6 + naik(u) * abs(2 * v - 1) ** .7)
    lembar(badan, 50, 24, mat('lambung tunda', '#1f2c44', .45, lapis=.3), tebal=.08); [pipa([badan(i / 30, e, 1.02) for i in range(31)], .08, mat('bibir tunda', w, .5), jenis='POLY') for e in (0, 1)]; lembar(lambda u, v: ((u * .92 + .02 - .5) * 6, (2 * v - 1) * 1.18 * f(u * .92 + .02), .7 + .55 * max(0, (u - .5) / .5) ** 2), 30, 4, mat('geladak tunda', '#4f8f86', .8))
    k = mat('ban bantalan', '#17191f', .9)
    for e in (0, 1):
        for i in range(9): u = .12 + .1 * i; x, y, z = badan(min(u, .97), e, 1.1); pipa([(x + .24 * cos(2 * pi * j / 14), y, z - .34 + .24 * sin(2 * pi * j / 14)) for j in range(14)], .09, k, siklik=True)
    pt, kc = mat('kabin tunda', '#fbfaf5', .45, lapis=.4), mat('kaca kabin', '#26394f', .08, lapis=1); kubus((2.3, 1.7, 1.0), (.55, 0, 1.35), pt, .1); kubus((1.5, 1.45, .95), (.75, 0, 2.3), pt, .1); [kubus((1.1, .04, .42), (.75, e * .73, 2.45), kc, .02) for e in (-1, 1)]; [kubus((.04, 1.1, .42), (.75 + e * .755, 0, 2.45), kc, .02) for e in (-1, 1)]; kubus((1.8, 1.7, .14), (.75, 0, 2.86), mat('atap tunda', w, .5, lapis=.3), .04); [silinder(.2, 1.1, (-.75, e * .5, 1.7), mat('atap tunda', w, .5, lapis=.3), .03) for e in (-1, 1)]; [silinder(.21, .2, (-.75, e * .5, 2.75), k, .02) for e in (-1, 1)]; antara((.75, 0, 2.9), (.75, 0, 4.2), .05, pt); bola(.1, (.75, 0, 4.25), pijar('lampu tunda', '#ffe08a', 2)); silinder(.16, .5, (-1.75, 0, .7), k, .03)
def f11v_tunda():
    """Dua kapal tunda menarik satu kapal peti kemas masuk pelabuhan."""
    _laut(420, 460); arah = -pi / 2; _grup(_kapal_besar, (0, 11.4, 0), arah, 1); b = mat('buih', '#eef8fc', .6, alfa=.75); a = random.Random(5)
    for x, y, q in ((-6.0, -4.6, arah - .62), (6.0, -4.6, arah + .62)):
        _grup(_tunda, (x, y, .05), q, .95); _tambang((0 + (.25 if x > 0 else -.25), 2.6, 3.0), (x - 1.75 * .95 * cos(q), y - 1.75 * .95 * sin(q), 1.1), .06)
        for _ in range(46): u = a.random(); d = 3.1 + 3.0 * u; e = a.uniform(-1, 1) * (.75 + .5 * u); r = a.uniform(.07, .2); px, py = x - d * cos(q) - e * sin(q), y - d * sin(q) + e * cos(q); bola(r, (px, py, .05), b, (1.3, 1, .25), 14)
    [lembar(lambda u, v, k=k: (-150 + 320 * u, 150 + 20 * k + v * 8, -1 + v * (5 + 7 * k) * max(.03, .35 + .7 * noise.noise(Vector((u * 6 + k * 5, k, 0))))), 200, 3, mat(f'pulau {k}', w, .95)) for k, w in enumerate(('#7f9fae', '#a9bccb'))]
    dr, m = mat('dermaga beton', '#a7adb8', .9), mat('derek', '#e2574c', .55); kubus((60, 16, 2.6), (-38, 60, .3), dr, .1); kubus((60, 16, 2.6), (44, 64, .3), dr, .1)
    for x, y in ((-26, 56), (-15.5, 57), (25, 60), (37, 61)): [antara((x + dx, y + dy, 1.4), (x + dx, y + dy, 5.2), .2, m) for dx in (-1.5, 1.5) for dy in (-1.6, 1.6)]; [antara((x - 1.5, y + dy, 5.2), (x + 1.5, y + dy, 5.2), .2, m) for dy in (-1.6, 1.6)]; [antara((x + dx, y - 7, 5.4), (x + dx, y + 3, 5.4), .2, m) for dx in (-.7, .7)]; antara((x, y + 1.6, 5.2), (x, y + 1.6, 7.6), .18, m); antara((x, y + 1.6, 7.6), (x, y - 6.4, 5.5), .1, m); [_peti_kemas(x + 5.2, y - 3 + 2.0 * j, 2.0 + .95 * k, 3.0, 1.8, .9, a.choice(KEMAS)) for j in range(2) for k in range(2 + (a.random() < .5))]
    w = mat('camar', '#ffffff', .8)
    for x, y, z, s in ((-7.4, 6, 7.4, .5), (-8.8, 8, 8.2, .42), (8.6, 8, 8.4, .5)): pipa([(x - s, y, z + s * .28), (x - s * .4, y, z + s * .42), (x, y, z), (x + s * .4, y, z + s * .42), (x + s, y, z + s * .28)], .05, w)
    langit([(-1, '#8fb4c9'), (0, '#e9f3f8'), (.12, '#cfe6f5'), (.35, '#9fcdf0'), (1, '#5b9fe0')], .95); matahari((-.5, .55, -.75), 3.4, '#fff0d4', 2); kamera((0, -19.8, 9.0), (0, 1.4, 2.35), 30); return dict(terang=.1)
def f11v_pelabuhan_atas():
    """Air pelabuhan dari atas dengan dermaga peti kemas di tepi kanan, 360 x 222; airnya x < 326."""
    kubus((38, 26, .2), (0, 0, -.5), mat('laut peta', '#7cc3df', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.2, gelap='#6ab7d6'), 0); kubus((4, 24, .5), (16.6, 0, -.2), mat('dermaga atas', '#b9bec8', .9), .04); kubus((.18, 24, .1), (14.85, 0, .08), mat('garis dermaga', '#f0c33c', .7), .01); a = random.Random(3)
    [_peti_kemas(16.9, -10.4 + 1.3 * j, .35, 1.9, 1.0, .5, a.choice(KEMAS)) for j in range(17)]; [silinder(.14, .2, (14.95, -10 + 2.5 * i, .15), mat('bolar', '#2b2e36', .5), .02) for i in range(9)]; [(bola(.17, (x, y, -.3), mat('pelampung merah', '#e2574c', .4, lapis=.4), seg=20)) for x, y in ((-15.6, 8.4), (-15.6, -8.4), (-3.5, 9.6), (8.5, -9.2))]; return _atas(tembus=False)
def f11v_kapal_besar_atas():
    """Kapal peti kemas dari atas, haluannya ke kanan, 104 x 28."""
    S = lambda k, e=0: [(e - 5.0, -1.12 * k), (3.0, -1.2 * k), (4.2 - e, -.85 * k), (5.0 - 2 * e, 0), (4.2 - e, .85 * k), (3.0, 1.2 * k), (e - 5.0, 1.12 * k)]; lempeng(S(1), .5, mat('lambung besar', '#26395f', .4, lapis=.4), tumpul=.08); lempeng(S(.86, .12), .5, mat('geladak besar', '#8c4a3c', .8), (0, 0, .08), tumpul=.03); a = random.Random(6); [_peti_kemas(-2.35 + 1.13 * i, -.72 + .48 * j, .85, 1.06, .44, .4, a.choice(KEMAS)) for i in range(5) for j in range(4)]; pt = mat('anjungan besar', '#f6f7f9', .5); kubus((.95, 2.2, .9), (-3.9, 0, .8), pt, .06); kubus((.5, .5, .5), (-4.55, 0, 1.0), mat('cerobong besar', '#d9493a', .5), .05); silinder(.1, .2, (4.15, 0, .65), mat('bolar', '#2b2e36', .5), .02); return _atas(10.4)
def f11v_tunda_atas():
    """Kapal tunda dari atas, haluannya ke kanan, 40 x 20."""
    S = lambda k: [(-1.8 * k, -.68 * k), (.6 * k, -.74 * k), (1.35 * k, -.5 * k), (1.8 * k, 0), (1.35 * k, .5 * k), (.6 * k, .74 * k), (-1.8 * k, .68 * k)]; lempeng(S(1), .4, mat('ban bantalan', '#17191f', .9), tumpul=.12); lempeng(S(.86), .42, mat('geladak tunda', '#4f8f86', .8), (0, 0, .05), tumpul=.03); kubus((1.25, .95, .5), (.35, 0, .5), mat('kabin tunda', '#fbfaf5', .45, lapis=.4), .1); kubus((.85, .78, .14), (.45, 0, .85), mat('atap tunda', '#e8762c', .5, lapis=.3), .05); [silinder(.13, .4, (-.5, e * .28, .5), mat('atap tunda', '#e8762c', .5, lapis=.3), .02) for e in (-1, 1)]; silinder(.12, .25, (-1.2, 0, .3), mat('bolar', '#2b2e36', .5), .02); return _atas(4.0)

# ---------- pelajaran 10: kesetimbangan dan tegangan tali ----------
def _kulit(): return mat('kulit kayu', '#7a5638', .95, benjol=1, frek=5, jarak=.08, ragam=.5, gelap='#553823')
def _batang_besar(x, y, z0, z1, r):
    """Batang pohon besar dengan akar yang melebar."""
    bubut([(0, z0)] + [(r * (1 + .75 * max(0, 1 - (z - z0) / (1.6 * r)) ** 2) * (1 - .12 * (z - z0) / (z1 - z0)), z) for z in [z0 + (z1 - z0) * i / 24 for i in range(25)]] + [(0, z1)], _kulit(), (x, y, 0), seg=40)
def _rimbun(x, y, z, s, benih=1):
    a = random.Random(benih); d = mat('daun kemah', '#5f9a4a', .85, benjol=.8, frek=3, jarak=.2, ragam=.7, gelap='#46803a', frek2=1.2); [bola(s * a.uniform(.75, 1.1), (x + s * a.uniform(-1.5, 1.5), y + s * a.uniform(-.8, .8), z + s * a.uniform(-.35, .9)), d, goyang=.16, frek=2.4, seg=40) for _ in range(9)]
def _ransel(w='#e8762c'):
    """Ransel yang digantung dari gelang di atasnya; gelangnya di (0, 0, 0)."""
    m, g, h = mat('ransel', w, .85, benjol=.15, frek=60), mat('ransel gelap', '#2b3f63', .85, benjol=.15, frek=60), mat('gesper', '#d7dbe4', .35, logam=.6); kubus((1.9, 1.05, 2.3), (0, 0, -1.75), m, .34, seg=6); kubus((1.96, 1.15, .62), (0, -.02, -.72), g, .22, seg=6); kubus((1.35, .4, .95), (0, -.62, -2.25), m, .16, seg=5); kubus((1.38, .42, .2), (0, -.64, -1.82), g, .06); [kubus((.42, .8, 1.0), (e * 1.1, 0, -2.3), g, .14, seg=5) for e in (-1, 1)]; [kubus((.14, .06, .9), (e * .5, -.6, -1.15), g, .02) for e in (-1, 1)]; [kubus((.22, .1, .16), (e * .5, -.64, -1.5), h, .03) for e in (-1, 1)]; [pipa([(e * .45, .55, -.9), (e * .62, .95, -1.4), (e * .62, .95, -2.2), (e * .5, .55, -2.7)], .09, g) for e in (-1, 1)]; pipa([(-.28, 0, -.45), (-.2, 0, -.05), (0, 0, .06), (.2, 0, -.05), (.28, 0, -.45)], .06, g)
def _tenda_kemah(x, y, putar, s=1, w='#3f8f8a'):
    def isi():
        m = mat('kain tenda', w, .8, benjol=.1, frek=40); lembar(lambda u, v: (2.6 - 5.2 * u, (2 * v - 1) * 2.0, 2.7 * (1 - abs(2 * v - 1)) - .12 * sin(pi * u) * (1 - abs(2 * v - 1))), 24, 24, m, tebal=.05); [jala('pintu tenda', [(e * 2.58, -1.95, .02), (e * 2.58, 1.95, .02), (e * 2.58, 0, 2.66)], [(0, 1, 2)], mat('pintu tenda', '#2c6a68', .85), halus=False) for e in (-1, 1)]; [jala('bukaan', [(e * 2.6, -.8, .02), (e * 2.6, .8, .02), (e * 2.6, 0, 2.0)], [(0, 1, 2)], mat('dalam tenda', '#1f3440', .95), halus=False) for e in (-1, 1)]; p = mat('tali tenda', '#e8dcc0', .8); [antara((e * 2.55, 0, 2.68), (e * 4.0, 0, .02), .025, p) for e in (-1, 1)]
    return _grup(isi, (x, y, 0), putar, s)
def f11v_perkemahan():
    """Tas makanan digantung di tengah tali di antara dua pohon; seorang anak mengencangkan talinya."""
    _padang(); [_batang_besar(x, .4, 0, 9.6, .62) for x in (-5.6, 5.6)]; [_rimbun(x, 1.4, 8.9, 1.6, b) for x, b in ((-6.2, 1), (6.2, 4))]; t = mat('tali kemah', '#e8cf9a', .9, benjol=.8, frek=9, jarak=.03); q = (0, .2, 4.35); antara((-5.0, .2, 5.0), q, .055, t); antara(q, (5.0, .2, 5.0), .055, t); [pipa([(x + .68 * cos(2 * pi * i / 20), .4 + .68 * sin(2 * pi * i / 20), 5.0 + .07 * k) for i in range(20)], .055, t, siklik=True) for x in (-5.6, 5.6) for k in range(3)]; _grup(lambda: _ransel(), (0, .2, 4.35), 0, .86)
    antara((6.0, -.25, 5.0), (4.62, -2.2, 2.1), .05, t); _anak(4.0, -3.1, 0, .5, .98, dict(leher=(-.75, 1.85), tunduk=-.1, siku=((.35, 1.55), (.45, 1.6)), tangan=((1.05, 2.15), (1.15, 2.05)), lutut=((.55, -.85), (.05, -1.0)), kaki=((.85, -1.95), (.35, -2.05))), baju='#f0b429', celana='#33415c', rambut='#17130f'); _tenda_kemah(-2.6, 7.6, .32, 1.05)
    a = random.Random(3); b = mat('batu api', '#8d929c', .9, benjol=.5, frek=5, ragam=.3); [bola(.2, (-3.3 + .62 * cos(q_), -2.4 + .62 * sin(q_), .1), b, (1, 1, .75), 20, goyang=.2) for q_ in [2 * pi * i / 11 for i in range(11)]]; [antara((-3.3 + .55 * cos(q_), -2.4 + .55 * sin(q_), .08), (-3.3 - .12 * cos(q_), -2.4 - .12 * sin(q_), .5), .08, _kulit()) for q_ in (0.3, 1.5, 2.6, 3.9, 5.2)]
    [bubut([(0, 0)] + [(r * sin(pi * min(1, k / 10) ** .55) * (1 - .25 * k / 10), h * k / 10) for k in range(1, 10)] + [(0, h)], pijar(f'api {i}', w, 2.6), (-3.3 + dx, -2.4 + dy, .22), seg=24) for i, (r, h, w, dx, dy) in enumerate(((.26, 1.0, '#ff8a2a', 0, 0), (.18, .75, '#ffb23a', .16, -.1), (.16, .62, '#ffd35a', -.15, -.08)))]; _helai(-9, 9, -6, 4, 7000); [_semak(x, y, r) for x, y, r in ((-7.8, 1.6, .6), (7.9, 1.2, .65), (3.4, 5.2, .7), (-6.4, 5.4, .6))]; _belakang(17); langit([(-1, '#a9c0a0'), (0, '#dcecf5'), (.2, '#a9d2f5'), (1, '#5b9fe2')], .75); matahari((.5, .6, -.75), 3.2, '#ffe9c4', 2); kamera((0, -14.6, 4.3), (0, 0, 3.05), 33); return dict(terang=.1)
def f11v_dua_pohon():
    """Dua pohon dari samping, 360 x 200: sisi dalam batangnya di x = 38 dan 322, permukaan tanahnya di y = 186."""
    _langit_datar(200); z = -8.6; [_awan(x, 10, h, s) for x, h, s in ((-4.5, 7.4, 1.3), (6.2, 8.2, 1.0))]; [lembar(lambda u, v, k=k: (-20 + 40 * u, 13 - k, z - 1 + v * (1 + (3.4 - k) * (.75 + .5 * noise.noise(Vector((u * 4 + 7 * k, k, 2)))))), 120, 3, mat(f'bukit {k}', w, .95)) for k, w in enumerate(('#a8cbb0', '#8dbd84'))]
    with Kumpul() as jauh: [cemara(x, 6, z - .1, t) for x, t in ((-10.6, 2.4), (-8.9, 1.9), (-6.8, 2.2), (4.8, 2.0), (7.6, 2.6), (9.6, 2.1))]
    tanpa_bayang(*jauh.isi)
    kubus((38, 6, 3), (0, 1, z - 1.5), mat('tanah kemah', '#8a6240', .95, benjol=.4, frek=5, ragam=.3, gelap='#6f4b2f'), .04); kubus((38.02, 6.02, .3), (0, 1, z - .12), mat('rumput kemah', '#74ad55', .95, ragam=.3, gelap='#5f9645'), .04); rumput(-18, 18, -2.2, .4, 5000, mat('helai kemah', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.12, .32), z, lebar=.03)
    [_batang_besar(x, 0, z, 11, 1.15) for x in (-15.35, 15.35)]; [_rimbun(x, .4, 9.7, 1.75, b) for x, b in ((-16.2, 2), (16.2, 5))]; return _selesai(36, 0, terang=.1) | dict(tembus=False)
def f11v_tas():
    """Ransel dari depan, 48 x 56; gelang gantungannya 5 satuan di bawah tepi atas."""
    _ransel(); return _selesai(3.6, 4, (0, 0, -1.4))
def f11v_meja_gaya():
    """Meja gaya dari atas, 360 x 270: pusatnya di (180, 135), jari-jarinya 112."""
    kubus((38, 29, .2), (0, 0, -.6), kayu('meja kerja', '#d9b183', '#b98a58', .5, 'X', .5, .2), 0); silinder(11.2, .5, (0, 0, -.5), mat('piringan gaya', '#f3f5f9', .4, lapis=.3), .1); [cincin_tanah(0, 0, r, t, mat('alur piringan', '#b9c1cf', .6), 0) for r, t in ((10.9, .05), (7.2, .025), (3.6, .025))]; silinder(.16, .5, (0, 0, 0), mat('pasak', '#5a6072', .3, logam=.8), .04); return _atas(tembus=False)
def f11v_katrol():
    """Katrol penjepit di tepi meja gaya, dari atas; talinya datang dari kiri lewat tengahnya, 40 x 24."""
    m, g = mat('penjepit', '#3f4a63', .4, logam=.5), mat('roda katrol', '#c9cfda', .3, logam=.7); kubus((1.5, 1.7, .5), (-.35, 0, 0), m, .12); [kubus((1.7, .22, .6), (.75, e * .42, .3), m, .06) for e in (-1, 1)]; silinder(.62, .34, (1.0, .17, .45), g, .06, rot=(pi / 2, 0, 0)); antara((1.0, -.62, .45), (1.0, .62, .45), .1, g); silinder(.32, .3, (-.55, 0, .25), mat('sekrup penjepit', '#d9a441', .3, logam=.6), .06); return _atas(4.0)

# ---------- pelajaran 11: perkalian titik dan usaha ----------
def _kereta(labu=True):
    """Gerobak mainan merah, depannya ke +x; rodanya menapak di z = 0, kaitnya di (2,6; 0; 1,1)."""
    m, b, r, v = mat('bak merah', '#d93a2b', .35, lapis=.6), mat('besi kereta', '#c9ced8', .3, logam=.8), mat('roda kereta', '#1f222a', .8), mat('velg kereta', '#f4f4ee', .4); kubus((4.2, 2.2, .14), (0, 0, 1.0), m, .05); [kubus((4.2, .12, .8), (0, e * 1.06, 1.36), m, .05) for e in (-1, 1)]; [kubus((.12, 2.2, .8), (e * 2.06, 0, 1.36), m, .05) for e in (-1, 1)]; pipa([(-2.1, -1.1, 1.78), (2.1, -1.1, 1.78), (2.1, 1.1, 1.78), (-2.1, 1.1, 1.78)], .07, m, siklik=True, jenis='POLY')
    for x in (-1.35, 1.35):
        antara((x, -1.2, .6), (x, 1.2, .6), .08, b); [cakram(x, e * 1.24, .6, .6, .28, r, .08) for e in (-1, 1)]; cakram(x, -1.3, .6, .34, .28, v, .04); cakram(x, -1.36, .6, .1, .28, b, .02); [kubus((.16, .2, .5), (x, e * .8, .85), b, .03) for e in (-1, 1)]
    antara((2.1, 0, 1.1), (2.5, 0, 1.1), .07, b); cincin(2.6, 0, 1.1, .13, .05, b)
    if labu:
        o = mat('labu', '#e8872a', .5, lapis=.3, benjol=.15, frek=6)
        for x, y, r_ in ((-1.2, -.1, .72), (.25, .15, .66), (1.35, -.2, .5)): [bola(r_ * .62, (x + r_ * .42 * cos(q), y + r_ * .42 * sin(q), 1.05 + r_ * .8), o, (1, 1, 1.18), 28) for q in [2 * pi * i / 9 for i in range(9)]]; antara((x, y, 1.05 + r_ * 1.4), (x + .08, y, 1.05 + r_ * 1.85), .07, mat('tangkai labu', '#5f7a3a', .8), .05)
def f11v_gerobak():
    """Dua anak menarik gerobak yang sama: satu talinya rebah, satu lagi hampir tegak."""
    _padang(); kubus((60, 6.4, .06), (0, 1.0, .0), mat('jalan taman', '#dcc79c', .95, benjol=.25, frek=12, ragam=.25, gelap='#cbb285'), .01); s = .78; t = mat('tali', '#e3c78f', .9, benjol=.8, frek=9, jarak=.03)
    for x, y, dx, w, p in ((-1.0, -1.0, 3.5, dict(baju='#2f6fd0', celana='#33415c'), dict(leher=(.95, 1.72), tunduk=.12, siku=((.1, .95), (.05, 1.0)), tangan=((-.95, .75), (-.75, .8)), lutut=((.75, -.8), (-.35, -1.0)), kaki=((.95, -2.0), (-1.2, -1.75)))), (-5.5, 2.9, .55, dict(baju='#e08a1e', celana='#4a3a63', kuncir=True, rambut='#17130f'), dict(leher=(.1, 2.0), siku=((-.15, 1.15), (-.1, 1.15)), tangan=((-.75, 1.65), (-.65, 1.6)), lutut=((.2, -1.05), (-.15, -1.05)), kaki=((.25, -2.1), (-.35, -2.05))))):
        _grup(_kereta, (x, y, .03), 0, s); u = .56; T = [(p['tangan'][0][i] + p['tangan'][1][i]) / 2 for i in (0, 1)]; k = (x + 2.6 * s, y, 1.1 * s + .03); h = (k[0] + dx, y, .03 + (T[1] + 2.38) * u); antara(k, h, .04, t); _anak(h[0] - T[0] * u, y, .03, u, 0, p, **w)
    [pohon(x, y, 0, q) for x, y, q in ((-9, 8.2, 1.6), (-3.2, 9.4, 1.8), (3.6, 8.6, 1.6), (9.4, 9.2, 1.75))]; [_semak(x, y, r) for x, y, r in ((-7.2, 5.6, .6), (-.6, 5.9, .7), (6.6, 5.7, .65))]; _helai(-11, 11, -7, -2.6, 6000); _helai(-11, 11, 4.6, 8, 3000, 'helai jauh'); _belakang(19); langit([(-1, '#a9c0a0'), (0, '#dcecf5'), (.2, '#a9d2f5'), (1, '#5b9fe2')], .75); matahari((.5, .6, -.75), 3.2, '#ffe9c4', 2); kamera((.4, -15.2, 5.4), (.3, .6, 1.75), 34); return dict(terang=.1)
def f11v_jalan_taman():
    """Jalan taman dari samping, 360 x 170; permukaan jalannya di y = 140."""
    _langit_datar(170); z = -5.5; [_awan(x, 10, h, s) for x, h, s in ((-10.5, 6.2, 1.2), (1.8, 6.9, .9), (12.0, 5.6, 1.3))]; [lembar(lambda u, v, k=k: (-20 + 40 * u, 13 - k, z - 1 + v * (1 + (3.6 - k) * (.75 + .5 * noise.noise(Vector((u * 4 + 7 * k, k, 5)))))), 120, 3, mat(f'bukit {k}', w, .95)) for k, w in enumerate(('#a8cbb0', '#8dbd84'))]
    with Kumpul() as jauh: [pohon(x, 7, z - .1, q) for x, q in ((-15.4, 1.5), (-8.2, 1.25), (-1.4, 1.4), (6.4, 1.2), (13.6, 1.55))]
    tanpa_bayang(*jauh.isi); kubus((38, 6, 3.2), (0, 1, z - 1.6), mat('tanah taman', '#a98258', .95, benjol=.3, frek=5, ragam=.3, gelap='#8c6a45'), .04); kubus((38.02, 6.02, .34), (0, 1, z - .15), mat('jalan taman', '#dcc79c', .95, benjol=.25, frek=12, ragam=.25, gelap='#cbb285'), .04); rumput(-18, 18, 3.2, 3.9, 3500, mat('helai kemah', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.2, .5), z, lebar=.04); return _selesai(36, 0, terang=.1) | dict(tembus=False)
def f11v_kereta():
    """Gerobak dari samping, 88 x 50; kaitnya di (82, 32) dan rodanya menapak di y = 49."""
    _kereta(); return _selesai(6.0, 3, (0.0, 0, 1.6))

# ---------- pelajaran 12: perkalian silang dan momen gaya ----------
def _gelang(x, y, z, r, t, m):
    """Cincin yang bulat sempurna dan menghadap kamera."""
    return bubut([(r + t * cos(2 * pi * i / 16), t * sin(2 * pi * i / 16)) for i in range(17)], m, (x, y, z), rot=(pi / 2, 0, 0), nama='gelang')
def f11v_roda():
    """Seseorang menekan ujung kunci roda yang panjang untuk melepas mur."""
    _padang(); kubus((60, 9.5, .06), (0, -.6, .0), mat('aspal bahu', '#8d929c', .95, benjol=.25, frek=14, ragam=.25, gelap='#7c818b'), .01); kubus((60, .22, .07), (0, 3.4, .01), mat('garis bahu', '#f4f4ee', .7), 0); s = 2.6; x0, xw = -3.6, -3.6 + 1.16 * s
    mobil(x0, .03, '#f1e4c8', s); b = mat('baja kunci', '#cfd5df', .22, logam=1); n = (xw + .16, -2.62, 1.12); h = (xw + 2.75, -2.62, 1.24); antara((n[0], n[1] + .4, n[2]), (n[0], n[1] - .1, n[2]), .17, b); antara((n[0], n[1], n[2]), h, .075, b); antara((h[0] - .95, h[1], h[2] - .045), (h[0] + .18, h[1], h[2] + .008), .12, mat('gagang kunci', '#d8402f', .6))
    u = .74; p = dict(leher=(.95, 1.62), tunduk=.34, siku=((1.5, .7), (1.38, .66)), tangan=((2.0, -.22), (1.62, -.26)), lutut=((.9, -.66), (.25, -.92)), kaki=((.6, -1.56), (-.62, -1.5))); _anak(h[0] + 1.8 * u, -2.62, .03 - .55 * u, u, pi, p, baju='#2f8f5b', celana='#33415c')
    with Kumpul() as g: ban(0, 0, 0, .95, .5)
    induk(g.isi, (xw + 5.9, -3.3, .3), (-pi / 2, 0, .4))
    [pohon(x, y, 0, q) for x, y, q in ((-10.5, 9.4, 1.6), (-4.4, 10.4, 1.85), (2.6, 9.0, 1.6), (8.8, 9.8, 1.8))]; [_semak(x, y, r) for x, y, r in ((-7.4, 6.4, .7), (-.8, 6.2, .75), (6.2, 6.4, .7))]; _helai(-13, 13, -8, -5.6, 4500); _helai(-13, 13, 4.6, 8, 3500, 'helai jauh'); _belakang(20); langit([(-1, '#a9c0a0'), (0, '#dcecf5'), (.2, '#a9d2f5'), (1, '#5b9fe2')], .75); matahari((.5, .6, -.75), 3.2, '#ffe9c4', 2); kamera((.6, -15.6, 4.6), (.1, .4, 1.75), 34); return dict(terang=.1)
def f11v_roda_dekat():
    """Roda mobil dari dekat, 360 x 230; porosnya di (86, 115), mur kanannya di (103, 115), dan 1 cm = 3 satuan."""
    X, Z = -9.4, 0; c = mat('cat krem', '#efe4cc', .28, lapis=.9); g = mat('ruang roda', '#15171d', .95); v = mat('velg cerah', '#d5dae3', .28, logam=.85); k = mat('krom mur', '#f2f4f8', .12, logam=1); d = mat('plastik mobil', '#2b2e37', .6)
    kubus((44, .4, 22), (0, 4, 6.4), c, .1); cakram(X, 3.4, Z, 10.2, .3, g, .02); pipa([(X + 10.25 * cos(a), 3.0, Z + 10.25 * sin(a)) for a in [rad(-26 + 232 * i / 40) for i in range(41)]], .42, c); kubus((44, 1.0, 1.3), (0, 3.4, -4.9), d, .35); kubus((44, 6, 6), (0, 7, -8), g, 0)
    cakram(X, .8, Z, 9, 4.4, mat('ban', '#23252c', .75), .9); [_gelang(X, -1.42, Z, r, t, mat('alur ban', '#3b3e48', .8)) for r, t in ((7.7, .07), (7.1, .05))]; cakram(X, -1.2, Z, 6.3, .5, mat('dalam velg', '#4a4f5b', .55, logam=.5), .03); _gelang(X, -1.6, Z, 6.15, .34, v)
    for i in range(5): a = rad(36 + 72 * i); kubus((4.4, .5, 1.5), (X + 3.95 * cos(a), -1.6, Z + 3.95 * sin(a)), v, .22, (0, -a, 0)); q = rad(72 * i); silinder(.52, .7, (X + 1.7 * cos(q), -2.0, Z + 1.7 * sin(q)), k, .06, (pi / 2, 0, 0), seg=6)
    cakram(X, -1.75, Z, 2.6, .6, v, .18); cakram(X, -2.2, Z, .72, .4, mat('tutup poros', '#2f62d9', .3, lapis=.8), .1); kubus((44, 16, 6), (0, 0, -12), mat('aspal dekat', '#8d929c', .95, benjol=.3, frek=5, ragam=.3, gelap='#767b86'), .05); return _selesai(36, 0, terang=.1) | dict(tembus=False)
def f11v_kunci_roda():
    """Kunci roda dari depan, 172 x 26; pusat cincinnya di (12, 13) dan ujungnya 52 cm dari situ."""
    b = mat('baja kunci', '#c3cad6', .25, logam=1); r = mat('karet gagang', '#262932', .7); m = mat('gelang kunci', '#d8402f', .45, lapis=.4); _gelang(0, 0, 0, .82, .3, b); antara((1.05, 0, 0), (8.6, 0, 0), .3, b, .36); kapsul((8.3, 0, 0), (15.05, 0, 0), .5, r); [antara((x, 0, 0), (x + .34, 0, 0), .56, m) for x in (8.2, 14.75)]; return _selesai(17.2, 0, (7.4, 0, 0))
