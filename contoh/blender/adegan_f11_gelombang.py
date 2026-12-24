"""Fisika Kelas 11 bab 5, Gelombang, Bunyi, dan Cahaya. Semuanya ilustrasi: pembuka pelajaran, panel cerita, dan benda untuk alat.
Benda untuk alat berlatar tembus: 1 satuan Blender = 10 satuan SVG, dan (0, 0) di tengah gambarnya."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import orang, DIAM, cakram, kapsul, profil, ban, _selesai
from adegan_kuadrat import _siang, _meja_studio, _padang, _pensil
from adegan_kesebangunan import lempeng, lingkar
from adegan_kelas9 import _perahu
from adegan_trigonometri import _anak, _semak, _belakang
from adegan_m11_bivariat import tulis

def _logam(w='#c9ced8', kasar=.28): return mat('logam ' + w, w, kasar, logam=1)
def _cat(w, kasar=.35): return mat('cat ' + w + str(kasar), w, kasar, lapis=.5)

# ---------- pelajaran 1: ombak penonton ----------
def _penonton(q, baju, kulit='#c98d62', rambut='#2a1d18'):
    """Satu penonton sebagai satu jala, menghadap sumbu -y. q: 0 duduk, 1 berdiri dengan tangan terangkat. Jala yang sama dipakai banyak kursi."""
    bm = bmesh.new()
    def bola_(p, r, i, s=(1, 1, 1)):
        n = len(bm.faces); bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=10, radius=r, matrix=Matrix.Translation(p) @ Matrix.Diagonal((*s, 1))); bm.faces.ensure_lookup_table()
        for f in bm.faces[n:]: f.material_index = i
    def batang_(p, r, i, *lain):
        for a, b in zip((p, *lain), lain):
            n = len(bm.faces); a, b = Vector(a), Vector(b); d = b - a; bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=r, radius2=r, depth=d.length, matrix=Matrix.Translation((a + b) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()); bm.faces.ensure_lookup_table()
            for f in bm.faces[n:]: f.material_index = i
            bola_(a, r, i); bola_(b, r, i)
    z = .42 + .40 * q; y = .12 - .22 * q
    batang_((0, y, z + .12), .23, 0, (0, y - .02, z + .56)); bola_((0, y - .03, z + .98), .215, 1); bola_((0, y + .035, z + 1.04), .225, 2); [bola_((u * .08, y - .225, z + 1.0), .026, 2) for u in (-1, 1)]; batang_((0, y, z + .6), .08, 1, (0, y - .02, z + .85))
    for s in (-1, 1):
        t = lambda a, b: tuple(u + (v - u) * q for u, v in zip(a, b))
        siku = t((s * .36, y - .10, z + .28), (s * .42, y - .02, z + 1.0)); tangan = t((s * .20, y - .40, z + .16), (s * .36, y - .04, z + 1.52))
        batang_((s * .27, y, z + .58), .085, 0, siku); batang_(siku, .07, 1, tangan); lutut = t((s * .13, y - .48, z), (s * .13, y - .06, z * .5)); batang_((s * .12, y, z), .11, 3, lutut, (s * .13, lutut[1] + .02, .06))
    me = bpy.data.meshes.new('penonton'); bm.to_mesh(me); bm.free(); me.shade_smooth()
    for m in (mat('kaus' + baju, baju, .75), mat('kulit' + kulit, kulit, .55), mat('rambut' + rambut, rambut, .7), mat('celana penonton', '#39435a', .8)): me.materials.append(m)
    return me
def f11gel_stadion():
    """Tribun penuh penonton. Sebagian berdiri dengan tangan terangkat, dan bagian yang berdiri itu berpindah ke samping."""
    a = random.Random(4); kaus = ('#d9493a', '#2f62d9', '#f0b429', '#f4f1ea', '#37a06b', '#e07a2a'); kulit = ('#c98d62', '#a8703f', '#e0b48c'); T = {}
    beton, kursi = mat('beton tribun', '#cfd4dc', .85, benjol=.1, frek=10), mat('kursi tribun', '#3b6fd1', .5, lapis=.3)
    for j in range(11):
        y, z = 1.05 * j, .62 * j; kubus((44, 1.05, z + 1.2), (0, y + .1, (z + 1.2) / 2 - 1.2), beton, .02); kubus((44, .1, .55), (0, y + .5, z + .42), kursi, .04); kubus((44, .5, .1), (0, y + .28, z + .32), kursi, .04)
        for i in range(-22, 23):
            x = .94 * i + a.uniform(-.07, .07); q = math.exp(-((x - 1.4 - .16 * j) / 3.0) ** 2) + a.uniform(-.09, .09); q = max(0, min(4, round(q * 4))) / 4; k = (q, a.choice(kaus), a.choice(kulit))
            if k not in T: T[k] = _penonton(*k)
            o = bpy.data.objects.new('orang', T[k]); kol.objects.link(o); o.location = (x, y, z); o.rotation_euler = (0, 0, a.uniform(-.12, .12))
    for i in range(12): x = -22 + 4 * i; antara((x, 11.6, 6.6), (x, 11.6, 10.4), .06, _logam('#e6ebf1')); w = ('#d9493a', '#f4f1ea', '#f0b429')[i % 3]; lembar(lambda u, v: (x + 1.9 * u, 11.6 + .22 * sin(u * 7 + i), 9.2 + 1.15 * v - .12 * u), 24, 4, mat('bendera' + w, w, .7), tebal=.02)
    for i in range(9): kubus((4.7, .12, .95), (-19.2 + 4.8 * i, -1.9, .1), mat('papan tepi' + str(i % 3), ('#2f62d9', '#f4f1ea', '#d9493a')[i % 3], .45, lapis=.4), .03)
    kubus((90, 30, .2), (0, -17, -.5), mat('rumput lapangan', '#6fae4e', .95, ragam=.3, gelap='#5b9640', frek=2), 0); kubus((90, .16, .02), (0, -3.6, -.39), mat('garis lapangan', '#ffffff', .7), 0)
    _siang((.35, .75, -.7), 3.2); kamera((-3.6, -19.5, 5.2), (.2, 3.4, 3.3), 38); return dict(terang=.05)

# ---------- pelajaran 2 dan 3: ombak laut ----------
def _ombak(A, L, x0=0, lebar=(-60, 60), dalam=(-9, 80), n=(700, 260), w='#2f8db5', g='#2577a0', sudut=0):
    """Laut berombak dengan panjang gelombang L di sepanjang sumbu x; puncaknya di x0."""
    k = 2 * pi / L; c, s = cos(sudut), sin(sudut)
    def z(x, y): p = k * ((x - x0) * c + y * s); return A * cos(p) + .10 * A * cos(2 * p)
    def titik_(u, v): x, y = lebar[0] + (lebar[1] - lebar[0]) * u, dalam[0] + (dalam[1] - dalam[0]) * v ** 1.6; return (x, y, z(x, y) * max(.15, 1 - max(0, y - 20) / 70) + .05 * noise.noise(Vector((x * .9, y * 1.2, 0))) + .02 * noise.noise(Vector((x * 3, y * 3, 4))))
    lembar(titik_, *n, mat('ombak', w, .1, lapis=.6, ragam=.22, gelap=g, frek=.5)); return z
def _pulau(y=75, w=('#7fa89a', '#a9c3c6')):
    for k, c in enumerate(w): lembar(lambda u, v: (-90 + 190 * u, y + 8 * k + v * 4, -1 + v * (4 + 5 * k) * max(.04, .42 + .6 * noise.noise(Vector((u * 6 + k * 5, k, 0))))), 200, 3, mat(f'pulau {k}', c, .95))
def f11gel_selancar():
    """Barisan ombak menuju pantai. Seorang peselancar duduk di papannya, dan sebuah pelampung terapung di puncak berikutnya."""
    z = _ombak(.72, 8.6, -1.6, sudut=.32); m = mat('pelampung', '#e8562c', .4, lapis=.5)
    x, y = -1.7, .4; k = -.72 * 2 * pi / 8.6 * sin(2 * pi / 8.6 * ((x + 1.6) * cos(.32) + y * sin(.32)))
    with Kumpul() as g:
        lempeng([(1.55 * cos(a) * (1.12 if cos(a) > 0 else 1), .36 * sin(a) * (1 - .18 * cos(a))) for a in [2 * pi * i / 48 for i in range(48)]], .1, mat('papan selancar', '#fbf3df', .25, lapis=.8), (0, 0, 0)); kubus((2.7, .07, .02), (0, 0, .06), mat('garis papan', '#d9493a', .4, lapis=.6), 0)
        _anak(-.25, 0, -.42, .33, 0, dict(leher=(-.12, 2.0), siku=((.42, 1.2), (.35, 1.2)), tangan=((1.0, .55), (.95, .5)), lutut=((1.0, .05), (.95, .0)), kaki=((1.35, -1.05), (1.25, -1.1))), baju='#24324f', celana='#24324f')
    induk(g.isi, (x, y, z(x, y) + .02), (0, -math.atan(k), .12), 1.15)
    for a, b in ((5.4, 5.6),): c = z(a, b); bubut([(0, -.25), (.34, -.2), (.38, .12), (.12, .55), (.06, 1.1), (0, 1.1)], m, (a, b, c + .1), seg=40); bola(.1, (a, b, c + 1.28), pijar('lampu pelampung', '#ffe27a', 2))
    _pulau(); _siang((-.45, .6, -.62), 3.3); kamera((1.2, -14.6, 4.6), (.9, 2.0, 1.0), 36); return dict(terang=.1)
def _nelayan(x, y, z, miring, w, baju):
    """Perahu kayu dengan seorang nelayan yang duduk memegang pancing."""
    with Kumpul() as g:
        _perahu(0, 0, 0, 3.7, 1.15, w, 3); _anak(-.35, 0, -.28, .27, 0, dict(leher=(.05, 2.0), siku=((.5, 1.2), (.45, 1.2)), tangan=((1.1, 1.35), (1.05, 1.3)), lutut=((.95, .1), (.9, .1)), kaki=((1.0, -1.0), (.95, -1.0))), baju=baju)
        pipa([(-.05, -.12, .72), (.9, -.12, 1.55), (1.9, -.12, 1.95)], .022, mat('joran', '#6b4123', .5), ujung=lambda t: 1 - .7 * t); bubut([(0, 0), (.62, 0), (.5, .08), (.12, .3), (0, .34)], mat('caping', '#d9b36a', .85, benjol=.3, frek=40), (-.34, 0, 1.13), seg=48)
    return induk(g.isi, (x, y, z), (0, miring, 0))
def f11gel_dua_perahu():
    """Dua perahu di ombak yang sama: yang kiri di puncak, yang kanan di lembah."""
    L = 9.4; z = _ombak(.85, L, -2.9); _nelayan(-2.9, .3, z(-2.9, 0) - .16, 0, '#d9493a', '#2f62d9'); _nelayan(-2.9 + L / 2, .3, z(-2.9 + L / 2, 0) - .02, 0, '#2f8f8a', '#e07a2a')
    _pulau(); _siang((.4, .6, -.65), 3.3); kamera((0, -13.5, 2.9), (-.35, .6, .55), 41); return dict(terang=.1)
def f11gel_perahu():
    """Perahu dan nelayannya dari samping untuk alat, 100 x 70; garis airnya di y = 58."""
    with Kumpul() as g: _nelayan(0, 0, 0, 0, '#d9493a', '#2f62d9')
    induk(g.isi, (-.15, 0, -2.9), skala=2.1); return _selesai(10, 4)
def f11gel_perahu_dua():
    """Perahu kedua untuk alat, 100 x 70; garis airnya di y = 58."""
    with Kumpul() as g: _nelayan(0, 0, 0, 0, '#2f8f8a', '#e07a2a')
    induk(g.isi, (-.15, 0, -2.9), skala=2.1); return _selesai(10, 4)
def f11gel_lengan():
    """Lengan yang memegang ujung tali untuk alat, 70 x 40, datang dari kiri; genggamannya di (56, 20)."""
    b, k = mat('lengan baju', '#2f62d9', .75, benjol=.1, frek=8), mat('kulit lengan', '#c98d62', .55, sss=.12); antara((-4.6, 0, 0), (-1.2, 0, 0), 1.05, b, .85); antara((-1.4, 0, 0), (1.5, 0, 0), .62, k, .5); bola(.86, (2.0, 0, 0), k, (1.05, .9, .95))
    for i in range(4): kapsul((1.55 + .1 * i, -.62, .52 - .35 * i), (2.55, -.72, .5 - .35 * i), .2, k)
    kapsul((1.7, -.75, .75), (2.5, -.95, .35), .21, k); return _selesai(7, 0)

# ---------- pelajaran 4: ombak buatan komputer ----------
def f11gel_animasi():
    """Meja animator: layar menampilkan jaring permukaan laut buatan komputer, dengan papan gambar digital dan lampu meja."""
    h, b = mat('badan layar', '#20242e', .35, lapis=.5), _logam('#b9c1cf', .35); kubus((8.6, .3, 5.0), (0, 1.2, 3.75), h, .12, seg=5); kubus((8.2, .04, 4.6), (0, 1.03, 3.78), mat('muka layar', '#0d1a38', .2, lapis=.7, pijar=.6), .04); kubus((.7, .3, 1.6), (0, 1.5, .8), b, .08); kubus((2.8, 1.6, .12), (0, 1.4, .06), b, .05)
    terang, redup = pijar('garis jaring', '#7fd0ff', 1.8), pijar('garis jaring jauh', '#3b78c9', 1.1)
    def P(u, v):   # u ke samping, v menjauh; dilihat miring di layar
        d = 1 + 1.9 * v; x = (u - .5) * 11.5 / d; t = .62 * sin(u * 13 - v * 5.5) * (1 - .15 * v) / d + .16 * sin(u * 31 + v * 9) / d; return (x, .99, 3.0 + 2.6 * (1 - 1 / d) + t - .85)
    for j in range(17): v = j / 16; T = [P(i / 90, v) for i in range(91)]; T = [p for p in T if abs(p[0]) < 4.0]; pipa(T, .018 - .008 * v, terang if j < 8 else redup, jenis='POLY', sisi=2)
    for i in range(41):
        T = [P(i / 40, j / 30) for j in range(31)]; T = [p for p in T if abs(p[0]) < 4.0]
        if len(T) > 2: pipa(T, .011, redup, jenis='POLY', sisi=2)
    kubus((5.0, 3.0, .16), (-.2, -1.9, .1), mat('papan digital', '#2b303c', .5), .1, (0, 0, .03)); kubus((3.9, 2.4, .02), (-.35, -1.9, .19), mat('muka papan', '#3b4252', .35, lapis=.3), .01, (0, 0, .03)); _pensil((2.0, -3.0, .16), (3.3, -.9, .16), '#f4f1ea')
    L = mat('lampu meja', '#d9493a', .35, lapis=.6); silinder(.8, .14, (-5.9, .7, 0), L, .05); antara((-5.9, .7, .1), (-6.5, .9, 2.9), .08, b); antara((-6.5, .9, 2.9), (-5.2, .1, 4.6), .08, b); bubut([(.16, .5), (.3, .45), (.85, -.35), (.8, -.35), (.26, .38), (0, .42)], L, (-5.0, 0, 4.55), rot=(.15, -.35, 0)); bola(.24, (-4.9, -.05, 4.32), pijar('bohlam', '#ffe3a8', 9)); lampu((-4.9, -.1, 4.1), 130, .5, '#ffd89a', (-3.6, -.6, 0))
    bubut([(0, 0), (.5, 0), (.56, .1), (.56, 1.1), (.5, 1.1), (.5, .14), (0, .12)], mat('cangkir', '#f0b429', .3, lapis=.7), (5.3, -.8, 0)); pipa([(5.84, -.8, .9), (6.3, -.8, .85), (6.3, -.8, .3), (5.84, -.8, .25)], .08, mat('cangkir', '#f0b429', .3, lapis=.7)); silinder(.48, .02, (5.3, -.8, .92), mat('kopi', '#4a2c1a', .2, lapis=.8), 0)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja animasi', '#a9794b', '#7a5230', .5, 'X', .4, .25), .05); kubus((60, .3, 30), (0, 8, 10), mat('dinding studio', '#3a4766', .95), 0); langit([(-1, '#2b3550'), (0, '#6f7fa6'), (1, '#b9c8ea')], .45); lampu((6, -7, 9), 420, 4, '#dfe8ff', (0, 0, 2)); kamera((.2, -14.2, 6.0), (0, .1, 2.65), 38); return dict(terang=.1)

# ---------- pelajaran 5: cokelat di oven gelombang mikro ----------
def f11gel_cokelat():
    """Sebatang cokelat dari oven gelombang mikro tanpa piring putar: hanya tiga tempat yang meleleh, dan jaraknya sama. Penggarisnya 1 satuan = 2 cm."""
    c, l, g = mat('cokelat', '#5a3220', .42, lapis=.35), mat('cokelat leleh', '#4a2614', .08, lapis=1), mat('gosong', '#2b140a', .3, lapis=.8); kubus((11.2, 3.95, .12), (0, .17, .06), mat('baki', '#f4f6fa', .25, lapis=.7), .06, seg=4); kubus((9.4, 2.9, .24), (0, .1, .24), c, .05)
    leleh = [-3.05, 0, 3.05]   # 6,1 cm
    for i in range(10):
        for j in range(3):
            x, y = -4.23 + .94 * i, .1 + .94 * (j - 1); d = min(math.hypot(x - q, (y - .1) * .9) for q in leleh); t = max(0, min(1, (d - .55) / .7))
            if t > .05: kubus((.84, .84, .22 * t), (x, y, .36 + .11 * t), c, .07 * t, seg=4)
    for q in leleh: bola(1, (q, .1, .36), l, (.98, .92, .10), 48, goyang=.10, frek=2.2); bola(1, (q + .1, .05, .43), g, (.30, .26, .05), 32, goyang=.15); bola(1, (q * 1.05, -1.42, .13), l, (.55, .32, .06), 40, goyang=.15, frek=2)
    p = mat('penggaris', '#f0c45a', .4, lapis=.6); kubus((10.6, 1.0, .1), (0, -2.4, .05), p, .02); t = mat('garis ukur', '#2b2e37', .7)
    for i in range(101): kubus((.02, .42 if i % 10 == 0 else .3 if i % 5 == 0 else .2, .01), (-5 + .1 * i, -1.91 - (.21 if i % 10 == 0 else .15 if i % 5 == 0 else .1), .105), t, 0)
    for i in range(0, 21, 2): tulis(str(i), .27, (-5 + .5 * i, -2.6, .11), '#2b2e37', (0, 0, 0))
    b, k = mat('badan oven', '#e6eaf0', .35, lapis=.5), mat('dalam oven', '#cfd6e0', .5, lapis=.2); z = 0
    for u, q in (((10.6, .3, 5.4), (0, 8.0, 2.9)), ((10.6, 4.6, .3), (0, 5.8, 5.45)), ((10.6, 4.6, .3), (0, 5.8, .25)), ((.3, 4.6, 5.4), (-5.2, 5.8, 2.9)), ((2.7, 4.6, 5.4), (4.0, 5.8, 2.9))): kubus(u, q, b if q[1] < 7.9 else k, .06)
    kubus((1.7, .06, .8), (4.05, 3.48, 4.75), mat('layar oven', '#16233a', .2, lapis=.8, pijar=.3), .03); tulis('0:20', .5, (4.05, 3.43, 4.75), '#7fe0a8', (pi / 2, 0, 0))
    for i in range(3):
        for j in range(3): kubus((.42, .08, .32), (3.5 + .55 * i, 3.48, 3.8 - .5 * j), mat('tombol oven', '#b9c1cf', .5), .04)
    kubus((1.7, .08, .6), (4.05, 3.48, 1.6), mat('tombol buka', '#8d97a8', .5), .05); lampu((-1.5, 6.0, 5.1), 90, 2, '#ffe2a6', (-1.5, 5.5, 0)); silinder(.55, .16, (-1.3, 5.6, .4), mat('poros piring', '#aab2c0', .5), .03)
    with Kumpul() as d: kubus((7.7, .35, 5.3), (-3.85, 0, 0), b, .08); kubus((6.0, .06, 3.7), (-3.9, -.18, 0), mat('kaca oven', '#1f2733', .12, lapis=1), .05); kubus((6.0, .06, 3.7), (-3.9, .18, 0), mat('kaca oven', '#1f2733', .12, lapis=1), .05)
    induk(d.isi, (-5.25, 3.5, 2.9), (0, 0, .95)); _meja_studio('#c79a6b', '#9b6d41'); kamera((.1, -15.2, 13.4), (.1, .75, .7), 48); return dict(terang=.1)
