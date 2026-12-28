"""Fisika Kelas 11 bab 5, Gelombang, Bunyi, dan Cahaya. Semuanya ilustrasi: pembuka pelajaran, panel cerita, dan benda untuk alat.
Benda untuk alat berlatar tembus: 1 satuan Blender = 10 satuan SVG, dan (0, 0) di tengah gambarnya."""
import numpy as np
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah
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

# ---------- pelajaran 6: memeriksa pipa dengan ultrasonik ----------
def f11gel_retak():
    """Pipa baja yang dilas di atas balok kayu, diperiksa dengan alat ultrasonik kuning. Di layarnya ada gema kecil sebelum gema dinding pipa."""
    b, k = mat('pipa baja', '#8f98a6', .32, logam=1, benjol=.12, frek=40, jarak=.004), kayu('balok ganjal', '#b98350', '#8a5a34', .8, 'X'); R = 1.75; Z = 2.35
    bubut([(R, -7.5), (R, 7.5), (R * .84, 7.5), (R * .84, -7.5)], b, (-1.2, 1.2, Z), rot=(0, pi / 2, 0)); las = mat('las', '#c9cfd9', .28, logam=1, benjol=.5, frek=14, jarak=.03)
    for i in range(44): a = 2 * pi * i / 44; bola(.17, (-1.9 + .04 * sin(i * 2.4), 1.2 + (R + .02) * cos(a), Z + (R + .02) * sin(a)), las, (1.25, .8, .8), 14)
    for x in (-5.4, 3.0):
        for s in (-1, 1): kubus((1.3, 1.5, .85), (x, 1.2 + s * 1.28, .43), k, .06, seg=3)
    c, h = mat('alat kuning', '#f2b21d', .38, lapis=.6), mat('karet alat', '#22262f', .7)
    with Kumpul() as g:
        kubus((3.5, .75, 2.5), (0, 0, 1.3), c, .22, seg=6); kubus((3.62, .5, .5), (0, .02, .26), h, .16, seg=5); kubus((2.75, .06, 1.62), (-.2, -.38, 1.52), mat('layar alat', '#07251f', .15, lapis=.8, pijar=.4), .05)
        t = pijar('jejak gema', '#7dffb0', 2.6); m = pijar('gema retak', '#ffb03a', 3.2); X = lambda u: -1.45 + 2.5 * u; T = lambda u: 1.0 + .95 * math.exp(-((u - .05) / .022) ** 2) + .82 * math.exp(-((u - .86) / .024) ** 2) + .03 * sin(u * 90)
        pipa([(X(i / 90), -.43, T(i / 90)) for i in range(91)], .024, t, jenis='POLY', sisi=2); pipa([(X(.47 + .1 * i / 20), -.44, 1.0 + .5 * math.exp(-((i / 20 - .5) / .2) ** 2)) for i in range(21)], .03, m, jenis='POLY', sisi=2)
        for i in range(5): silinder(.13, .1, (1.42, -.4, 2.2 - .36 * i), mat('tombol alat', '#d9493a' if i == 0 else '#e9ecf2', .5), .03, (pi / 2, 0, 0))
        pipa([(-1.5, .15, 2.5), (-1.5, .15, 3.05), (1.5, .15, 3.05), (1.5, .15, 2.5)], .13, h, jenis='POLY')
    induk(g.isi, (2.7, -2.5, 0), (-.13, 0, -.22), 1.12)
    p = (-.55, 1.2 - R * .62, Z + R * .79); silinder(.3, .62, (p[0], p[1] - .02, p[2] - .06), mat('peraba', '#2b303c', .35, lapis=.5), .05, (.66, 0, 0)); silinder(.33, .16, (p[0], p[1] + .02, p[2] - .1), _logam(), .03, (.66, 0, 0)); pipa([(p[0], p[1] - .4, p[2] + .5), (p[0] + .1, p[1] - 1.3, p[2] + .6), (.5, -2.3, 2.2), (.9, -2.3, .4), (1.4, -2.2, .25), (1.75, -2.1, 1.6), (1.95, -2.3, 2.9)], .07, h)
    kubus((40, 22, .4), (0, 4, -.2), mat('meja bengkel', '#5f6b7d', .6, benjol=.1, frek=6), .05); kubus((60, .3, 30), (0, 9, 10), mat('dinding bengkel', '#c5cedb', .95), 0); bubut([(0, 0), (.55, 0), (.55, 1.5), (.35, 1.7), (.35, 1.95), (0, 1.95)], mat('botol gel', '#3b82d0', .35, lapis=.6), (-4.6, -2.3, 0)); kubus((.72, .06, .7), (-4.6, -2.84, .8), mat('label gel', '#f4f1ea', .6), .02)
    langit([(-1, '#8fa0b8'), (0, '#d9e2ee'), (1, '#f4f7fb')], .6); lampu((-5, -7, 9), 620, 5, '#fff3dd', (0, 0, 1.5)); lampu((7, -3, 6), 200, 3, '#cfe0ff', (0, 0, 2)); kamera((.3, -14.2, 6.9), (-.1, -.1, 1.75), 37); return dict(terang=.05)

# ---------- pelajaran 7: gitar ----------
def _halus(T, n=10):
    """Titik di antara T dihaluskan (Catmull-Rom)."""
    P = [T[0], *T, T[-1]]; o = []
    for a, b, c, d in zip(P, P[1:], P[2:], P[3:]):
        for i in range(n): u = i / n; o.append(tuple(.5 * (2 * q + (r - p) * u + (2 * p - 5 * q + 4 * r - s) * u * u + (3 * q - p - 3 * r + s) * u ** 3) for p, q, r, s in zip(a, b, c, d)))
    return o + [T[-1]]
def _gitar():
    """Gitar akustik terbentang di sumbu x, permukaannya menghadap -y. Senarnya dari x = -4,7 (nut) sampai x = 3,7 (jembatan)."""
    A = _halus([(-.02, 0), (.04, .55), (.35, 1.08), (1.1, 1.40), (2.0, 1.17), (2.9, 1.55), (3.85, 1.95), (4.75, 1.62), (5.2, .85), (5.3, 0)]); O = A + [(x, -z) for x, z in A[-2:0:-1]]
    s, t, g = kayu('sisi gitar', '#7a3f1e', '#54280f', .7, 'X', .25, .8), kayu('muka gitar', '#e8b878', '#d39d58', .5, 'X', .28, .7), kayu('papan nada', '#4a2c1c', '#2e1a10', .8, 'X', .4, .3); profil(O, 1.0, s, 0, .06); C = (2.55, 0); profil([(C[0] + (x - C[0]) * .975, z * .97) for x, z in O], .06, t, -.505, .01); pipa([(x, -.52, z) for x, z in O], .035, mat('tepi gitar', '#f4ead2', .4), siklik=True, jenis='POLY')
    cakram(1.85, -.545, 0, .56, .03, mat('lubang gitar', '#140a05', .9), .0)
    for r, w in ((.62, '#2e1a10'), (.70, '#f4ead2'), (.76, '#2e1a10')): pipa([(1.85 + r * cos(a), -.54, r * sin(a)) for a in [2 * pi * i / 60 for i in range(60)]], .022, mat('cincin' + w, w, .4), siklik=True, jenis='POLY')
    kubus((4.9, .42, .72), (-2.35, -.36, 0), s, .16, seg=5); kubus((5.95, .12, .78), (-1.72, -.6, 0), g, .03); logam = _logam('#e3d9b8', .25)
    for n in range(1, 18): kubus((.035, .05, .76), (-4.7 + 8.4 * (1 - 2 ** (-n / 12)), -.67, 0), logam, .008)
    for n in (3, 5, 7, 9): x = -4.7 + 8.4 * (1 - (2 ** (-n / 12) + 2 ** (-(n - 1) / 12)) / 2); cakram(x, -.655, 0, .075, .02, mat('titik nada', '#f4f1ea', .3), 0)
    kubus((.09, .1, .74), (-4.73, -.68, 0), mat('tulang nut', '#f4ead2', .4), .01); profil([(-4.76, .38), (-5.1, .55), (-6.5, .50), (-6.62, .3), (-6.62, -.3), (-6.5, -.50), (-5.1, -.55), (-4.76, -.38)], .3, s, -.42, .05); kubus((.42, .16, 1.6), (3.78, -.6, 0), g, .05); kubus((.08, .1, 1.0), (3.7, -.69, 0), mat('tulang nut', '#f4ead2', .4), .01)
    for i in range(6):
        z, u = -.27 + .108 * i, -.40 + .16 * i; pipa([(-4.73, -.74, z), (3.7, -.75, u), (3.86, -.66, u)], .010 + .0035 * (5 - i), logam if i < 3 else _logam('#dfe4ec', .2), jenis='POLY', sisi=3); q = -1 if i < 3 else 1; x = -5.15 - .48 * (i if i < 3 else 5 - i); antara((-4.73, -.74, z), (x, -.62, q * .28), .010 + .0035 * (5 - i), logam); silinder(.05, .2, (x, -.56, q * .28), logam, .01, (pi / 2, 0, 0)); antara((x, -.42, q * .46), (x, -.42, q * .72), .035, logam); bola(.14, (x, -.42, q * .82), mat('putaran senar', '#f4ead2', .35, lapis=.5), (1, .5, .85), 20)
def f11gel_gitar():
    """Gitar akustik di atas karpet, dilihat dari dekat dari arah jembatannya; senarnya berjalan ke kejauhan."""
    with Kumpul() as g: _gitar()
    induk(g.isi, (-.6, .4, .62), (-pi / 2, 0, -.42), 1.0); kubus((40, 30, .1), (0, 4, -.05), mat('karpet', '#c8553d', .95, benjol=.6, frek=60, jarak=.02), 0); m = mat('bantal', '#2f6f8f', .85, benjol=.2, frek=30); bola(1, (-5.4, 4.7, .9), m, (2.1, 1.3, 1.1), 48); kubus((60, .3, 20), (0, 11, 8), mat('dinding kamar', '#f0dcc0', .95), 0)
    with Kumpul() as k: kubus((.7, .5, .06), (0, 0, 0), mat('pemetik', '#2f62d9', .3, lapis=.7), .02)
    induk(k.isi, (4.4, -2.6, .05), (0, 0, .5), .9); langit([(-1, '#b99a80'), (0, '#f7e6cf'), (1, '#fff6e6')], .55); lampu((-3, -4, 8), 520, 3.5, '#ffe6bd', (0, 0, .5)); lampu((8, 2, 6), 160, 3, '#dfe8ff', (0, 0, .5)); kamera((5.3, -7.6, 7.2), (.35, .3, .5), 34); return dict(terang=.08)
def f11gel_gitar_atas():
    """Gitar dari depan untuk alat, 360 x 130: nut di x = 36, jembatan di x = 288, senar di y = 65."""
    with Kumpul() as g: _gitar()
    k = 25.2 / 8.4; induk(g.isi, (-14.4 + 4.7 * k, 0, 0), skala=k); return _selesai(36, 0)

# ---------- pelajaran 8: suling ----------
def _bambu(p, q, r, n=0, w=('#e2c078', '#c79a4c'), lubang=()):
    """Tabung bambu berlubang dari p ke q; ruasnya n buah, dan lubang nadanya di bagian-bagian `lubang` (0..1) menghadap kamera."""
    p, q = Vector(p), Vector(q); d = q - p; m = kayu('bambu' + w[0], w[0], w[1], .35, 'Z', .35, .5)
    with Kumpul() as g:
        bubut([(r, 0), (r, d.length), (r * .74, d.length), (r * .74, 0)], m, sudut=30); silinder(r * .74, .02, (0, 0, .05), mat('dalam bambu', '#3a2a16', .9), 0)
        for i in range(n): pipa([(r * 1.01 * cos(a), r * 1.01 * sin(a), d.length * (i + .7) / (n + .4)) for a in [2 * pi * j / 28 for j in range(28)]], r * .09, mat('ruas bambu', '#a87b3a', .5), siklik=True)
        for u in lubang: silinder(r * .3, .02, (0, -r * 1.0, d.length * u), mat('dalam bambu', '#3a2a16', .9), 0, (pi / 2, 0, 0))
    return induk(g.isi, p, d.to_track_quat('Z', 'X').to_euler())
def f11gel_sasando():
    """Sasando dari Pulau Rote: dawai mengelilingi tabung bambu, diganjal kayu, dengan mangkuk daun lontar di belakangnya."""
    lontar, ganjal, baja, tua = mat('daun lontar', '#dcb877', .8, benjol=.25, frek=30, ragam=.15, gelap='#b98d4c'), mat('ganjal sasando', '#2b1c14', .4, lapis=.4), _logam('#e9edf4', .18), kayu('kayu sasando', '#7a4a28', '#4f2e18', .5, 'Z', .35, .5); Z = 4.0
    def daun(u, v):
        a, q = 2 * pi * u, .04 + 1.62 * v; lipat = .5 + .5 * cos(a * 34); r = 3.25 * sin(q) * (1 + .05 * lipat * v) + .32 * v ** 6 * lipat
        return r * cos(a) * 1.04, 2.45 * cos(q) + .35 + .20 * lipat * v, Z + r * sin(a) * 1.08
    lembar(daun, 272, 26, lontar, tebal=.05); pipa([(3.36 * cos(a), .42, Z + 3.48 * sin(a)) for a in [2 * pi * i / 80 for i in range(80)]], .07, mat('anyaman tepi', '#a87b3a', .8), siklik=True)
    _bambu((0, 0, .9), (0, 0, 7.2), .46, 1); silinder(.56, .55, (0, 0, 7.1), tua, .08); silinder(.60, .55, (0, 0, .75), tua, .08); a = random.Random(5)
    for i in range(17):
        t = -pi / 2 + (i - 8) * .19; zw = 2.2 + 3.5 * (.5 + .5 * sin(i * .72 + .4)) ; f = lambda r, z: (r * cos(t), r * sin(t), z); pipa([f(.49, 7.0), f(.62, zw + 1.0 if zw < 5 else zw), f(.49, 1.1)], .017, baja, jenis='POLY')
        with Kumpul() as g: profil([(-.16, 0), (.16, 0), (.04, .20), (-.04, .20)], .13, ganjal, 0, .02)
        induk(g.isi, f(.43, zw + 1.0 if zw < 5 else zw), (0, 0, t + pi / 2)); bola(.05, f(.60, 7.12), baja, seg=12)
    kubus((40, 24, .3), (0, 5, -.15), kayu('meja sasando', '#8a5a34', '#5d3a20', .5, 'X', .4, .5), .02); silinder(1.15, .5, (0, .3, .24), tua, .1); kubus((60, .2, 20), (0, 9, 8), mat('dinding sasando', '#2f7480', .9), 0)
    langit([(-1, '#6b5a4a'), (0, '#cfe0e6'), (1, '#f4f7fb')], .4); lampu((-5, -7, 9), 760, 4, '#ffe6bd', (0, .5, 4)); lampu((6, -5, 6), 200, 3, '#cfe0ff', (0, 1, 4)); lampu((0, 6, 9), 260, 4, '#ffd9a0', (0, 2, 5)); kamera((1.9, -14.6, 5.6), (0, .5, 3.95), 42); return dict(terang=.05)
def f11gel_suling():
    """Tiga suling bambu yang panjangnya berbeda di atas kain, dan sebuah seruling Pan dari tabung-tabung bambu."""
    for i, (L, y) in enumerate(((9.4, -2.7), (7.3, -1.35), (5.5, -.05))):
        with Kumpul() as g: _bambu((0, 0, 0), (L, 0, 0), .30, 2, lubang=()); d = mat('dalam bambu', '#3a2a16', .9); [silinder(.085, .02, (L * u, 0, .295), d, 0) for u in (.36, .44, .52, .64, .72, .80)]; kubus((.32, .16, .02), (.75, 0, .295), d, .01); pipa([(.42, .31 * cos(a), .31 * sin(a)) for a in [2 * pi * j / 24 for j in range(24)]], .035, mat('rotan', '#8a4b1f', .6), siklik=True)
        induk(g.isi, (-6.3 + .35 * i, y, .3), (0, 0, .10))
    with Kumpul() as g:
        for i in range(9): h = 4.6 * 2 ** (-i / 9.5); _bambu((-2.1 + .52 * i, 0, 4.7 - h), (-2.1 + .52 * i, 0, 4.7), .25, 1, ('#d9b266', '#b98a3e'))
        t = mat('tali seruling', '#b5402f', .7)
        for z in (3.95, 3.7): pipa([(-2.4, -.27, z), (2.4, -.27, z)], .05, t, jenis='POLY'); pipa([(-2.4, .27, z), (2.4, .27, z)], .05, t, jenis='POLY')
    induk(g.isi, (3.7, 1.7, .32), (-1.15, 0, -.12)); kubus((40, 24, .3), (0, 5, -.2), kayu('lantai suling', '#8a5a34', '#5d3a20', .5, 'X'), .02); kain = mat('kain batik', '#2c3f6b', .9, benjol=.2, frek=50); lembar(lambda u, v: (-8.5 + 17 * u, -4.6 + 9.2 * v, .012 + .03 * sin(u * 19) * sin(v * 11)), 60, 40, kain); e = mat('motif batik', '#e2c078', .8)
    for i in range(15):
        for y in (-4.25, 4.25): x = -7.9 + 1.13 * i; pipa([(x + .3 * cos(a), y + .17 * sin(a), .055) for a in [2 * pi * j / 20 for j in range(20)]], .028, e, siklik=True); bola(.08, (x, y, .05), e, (1, 1, .4), 14)
    langit([(-1, '#8a7a66'), (0, '#f2e2c8'), (1, '#fff5e2')], .6); lampu((-5, -6, 9), 620, 4, '#ffe9c4', (0, 0, 0)); lampu((7, 3, 7), 190, 3, '#dfe8ff', (1, 0, 0)); kamera((-.1, -12.2, 11.4), (-.35, .75, .4), 36); return dict(terang=.08)

# ---------- pelajaran 9: gelas yang pecah oleh suara ----------
def f11gel_gelas():
    """Gelas anggur di depan pengeras suara, bagian atasnya pecah menjadi kepingan."""
    from kit_sma import kaca_jernih
    a, k = random.Random(8), kaca_jernih('kaca gelas', '#a9c9d9', .75); G = (2.2, 0, 0); bubut([(0, 0), (1.25, 0), (1.28, .06), (.5, .16), (.13, .34), (.10, 1.9), (.16, 2.1), (.62, 2.42), (1.05, 2.95), (1.02, 2.97), (.58, 2.46), (0, 2.22)], k, G)
    R = [(1.05, 2.95), (1.24, 3.5), (1.27, 4.1), (1.20, 4.7), (1.10, 5.2)]; n = 11
    for i in range(n):
        for j in range(4):
            a0, a1 = 2 * pi * i / n + a.uniform(0, .1), 2 * pi * (i + 1) / n - .05; (r0, z0), (r1, z1) = R[j], R[j + 1]; o = lambda u, v: (cos(a0 + (a1 - a0) * u * (1 - .55 * v if (i + j) % 2 else .45 + .55 * v)) * (r0 + (r1 - r0) * v), sin(a0 + (a1 - a0) * u * (1 - .55 * v if (i + j) % 2 else .45 + .55 * v)) * (r0 + (r1 - r0) * v), z0 + (z1 - z0) * v)
            c = Vector(o(.5, .5)); q = (.10 + .42 * j) * a.uniform(.8, 1.3); arah = Vector((c.x, c.y, 0)).normalized()
            with Kumpul() as g: lembar(lambda u, v: tuple(Vector(o(u, v)) - c), 8, 6, k, tebal=.045)
            induk(g.isi, Vector(G) + c + arah * q + Vector((.25 * q, 0, q * a.uniform(-.25, .45))), (a.uniform(-1, 1) * q, a.uniform(-1, 1) * q, a.uniform(-.7, .7) * q))
    with Kumpul() as g:
        c, h, l = _cat('#e07a2a'), mat('corong', '#22262f', .6), _logam(); kubus((3.0, 2.4, 4.8), (0, 0, 0), c, .22, seg=5)
        for z, r in ((-.75, 1.18), (1.45, .62)): silinder(r, .16, (0, -1.15, z), l, .05, (pi / 2, 0, 0)); silinder(r * .86, .14, (0, -1.22, z), h, .04, (pi / 2, 0, 0)); bola(r * .42, (0, -1.26, z), mat('tengah corong', '#4a5060', .4, lapis=.5), (1, .5, 1), 32)
    induk(g.isi, (-3.3, .5, 2.42), (0, 0, 1.02)); _meja_studio('#9b7bb8', '#7d5f9c'); lampu((3.5, 4.5, 6.5), 420, 2.5, '#dff1ff', (2.2, 0, 3)); kamera((.35, -14.6, 4.9), (-.05, .1, 2.95), 38); return dict(terang=.08)

# ---------- pelajaran 10: ambulans dan kereta peniup terompet ----------
def _ambulans(x, y, z, s=1, putar=0):
    """Mobil ambulans menghadap kanan (sumbu x), panjangnya 6,2 satuan, rodanya menyentuh z."""
    c, k, j, l = mat('cat ambulans', '#f4f6fa', .25, lapis=1), mat('kaca ambulans', '#1f2c3f', .06, lapis=1), _cat('#e8562a', .3), mat('bemper', '#3a4150', .6)
    with Kumpul() as g:
        profil([(-3.1, .55), (3.0, .55), (3.12, 1.25), (2.95, 1.62), (2.05, 1.85), (1.35, 3.0), (1.05, 3.2), (-3.0, 3.2), (-3.12, 3.05)], 2.5, c, 0, .12); profil([(1.18, 1.82), (1.92, 1.82), (1.40, 2.72), (1.18, 2.72)], 2.54, k, 0, .05); profil([(.2, 1.82), (1.02, 1.82), (1.02, 2.72), (.2, 2.72)], 2.54, k, 0, .06); kubus((.05, 2.0, 1.05), (1.70, 0, 2.42), k, .02, (0, -.55, 0))
        for u in (-1, 1): kubus((6.1, .03, .26), (-.03, u * 1.262, 1.42), j, .01); kubus((6.1, .03, .08), (-.03, u * 1.262, 1.14), mat('garis biru', '#2f62d9', .4), .01)
        tulis('AMBULANS', .62, (-1.45, -1.275, 2.25), '#d9382c'); kubus((6.0, 2.3, .3), (0, 0, .55), l, .08); [ban(a, b, .55, .55, .34) for a in (-1.95, 1.95) for b in (-1.1, 1.1)]; kubus((.12, 1.9, .3), (3.12, 0, .72), l, .05); [kubus((.1, .42, .24), (3.06, u * .82, 1.12), mat('lampu depan', '#fff4d0', .2, pijar=1.2), .04) for u in (-1, 1)]
        kubus((.5, 1.9, .10), (.65, 0, 3.24), l, .03); [kubus((.42, .8, .26), (.65, u * .5, 3.4), mat('sirene ' + w, w, .2, lapis=1, pijar=2.2), .1) for u, w in ((-1, '#ff3b30'), (1, '#2f7bff'))]
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def f11gel_ambulans():
    """Ambulans melaju di jalan. Dua anak di trotoar menoleh, yang satu menutup telinga."""
    _padang(); kubus((60, 7.4, .1), (0, 1.6, .02), mat('aspal', '#565d6b', .9, benjol=.2, frek=30), 0); [kubus((1.7, .16, .02), (-13.5 + 3.4 * i, 1.6, .08), mat('marka', '#f4f1ea', .8), 0) for i in range(12)]; kubus((60, 3.2, .3), (0, -3.6, .06), mat('trotoar', '#d5cfc2', .9, ragam=.15, gelap='#c2bbad', frek=4), .05); [kubus((.9, .22, .34), (-12 + 1.8 * i, -2.0, .08), mat('kanstin ' + str(i % 2), '#22262f' if i % 2 else '#f4f1ea', .8), .03) for i in range(16)]
    _ambulans(2.1, 1.0, .08, 1.0)
    diam = dict(leher=(0, 2.0), siku=((.3, 1.55), (.3, 1.55)), tangan=((.18, 2.72), (.18, 2.72)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
    _anak(-4.0, -3.5, .2, .42, .75, diam, baju='#f0b429', celana='#33415c', kuncir=True, dy=.36); _anak(-5.5, -3.2, .2, .45, .55, dict(DIAM, siku=((.55, 1.5), (-.1, .9)), tangan=((1.35, 1.9), (.1, -.05))), baju='#2f8f8a', celana='#5a4636')
    for x, w, a in ((-9.5, '#f3e7d3', '#c25d3c'), (-1.2, '#dfe9f2', '#7a5a8c'), (7.6, '#f6dfc4', '#3f7f78')): rumah(x, 9.5, 0, 6.2, 4.4, 3.4, w, a)
    pohon(-5.4, 7.4, 0, 1.25); pohon(3.2, 7.2, 0, 1.15); pohon(12.4, 7.6, 0, 1.3); _semak(-11.5, 6.4); _semak(5.4, 6.6); _siang((.4, .7, -.75), 3.2); kamera((-2.4, -13.6, 4.8), (-.95, .8, 1.9), 35); return dict(terang=.1)
def f11gel_ambulans_samping():
    """Ambulans dari samping untuk alat, 90 x 52, menghadap kanan; rodanya menyentuh y = 48."""
    _ambulans(0, 0, -2.2, 1.28); return _selesai(9, 0)
def f11gel_motor():
    """Pengendara motor dari samping untuk alat, 64 x 60, menghadap kanan; rodanya menyentuh y = 56."""
    with Kumpul() as g:
        c, d = mat('cat motor', '#2f8f8a', .25, lapis=1), mat('mesin', '#4b505c', .4, logam=.7); ban(-1.45, 0, .62, .62, .26); ban(1.45, 0, .62, .62, .26)
        profil([(-1.9, 1.35), (-1.5, 1.6), (-.3, 1.35), (.35, .95), (.75, 1.9), (1.0, 1.95), (.95, 1.2), (.65, .62), (-.6, .62), (-1.0, 1.05)], .55, c, 0, .08); profil([(1.0, 1.15), (1.5, 1.42), (2.0, 1.15), (1.5, 1.27)], .3, c, 0, .03); kubus((1.5, .5, .2), (-.85, 0, 1.62), mat('jok', '#22242b', .7), .08); kubus((.9, .45, .5), (-.3, 0, .62), d, .1); antara((1.45, 0, .62), (.95, 0, 2.0), .07, d); antara((.85, -.45, 2.15), (.85, .45, 2.15), .06, d); antara((-1.9, .32, .6), (-.3, .32, .5), .1, mat('knalpot', '#b9bec9', .25, logam=1)); bola(.17, (1.08, 0, 1.78), mat('lampu', '#fff3c8', .1, pijar=.7))
        with Kumpul() as o: orang(dict(leher=(.35, 1.95), siku=((.95, .95),) * 2, tangan=((1.75, .55),) * 2, lutut=((1.2, -.25),) * 2, kaki=((1.25, -1.35),) * 2), baju='#e07a2a', celana='#2c3344', helm='#f0b429', dy=.42)
        induk(o.isi, (-.8, 0, 1.95), skala=.7)
    induk(g.isi, (0, 0, -2.6), skala=1.12); return _selesai(6.4, 0)
def _loko(x, y, z, s=1):
    """Lokomotif uap menghadap kanan dengan satu gerbong datar di belakangnya; roda menyentuh z."""
    h, m, k = mat('besi loko', '#2c4a3f', .35, lapis=.6), _cat('#c0392b'), _logam('#d9a441', .25)
    with Kumpul() as g:
        silinder(.95, 3.6, (-1.2, 0, 2.05), h, .06, (0, pi / 2, 0)); silinder(.98, .12, (2.35, 0, 2.05), k, .03, (0, pi / 2, 0)); [silinder(.97, .08, (-.9 + i * 1.05, 0, 2.05), k, .02, (0, pi / 2, 0)) for i in range(3)]; bubut([(0, 0), (.24, 0), (.24, 1.1), (.42, 1.45), (.42, 1.55), (0, 1.55)], h, (1.7, 0, 2.85)); bubut([(0, 0), (.42, 0), (.42, .35), (.25, .62), (0, .7)], k, (.35, 0, 2.9))
        kubus((1.5, 2.1, .16), (-2.0, 0, 4.0), m, .05); kubus((1.3, 1.9, 1.1), (-2.0, 0, 1.7), h, .05); [antara((-2.0 + a, b, 2.2), (-2.0 + a, b, 3.95), .06, h) for a in (-.58, .58) for b in (-.88, .88)]; kubus((5.6, 1.5, .28), (-.2, 0, 1.05), m, .05); kubus((.2, 2.1, .4), (2.65, 0, .95), m, .05)
        for a, r in ((-1.9, .8), (-.1, .8), (1.6, .55)):
            for b in (-.95, .95): cakram(a, b - .08, r, r, .16, mat('roda loko', '#22262f', .5), .03); cincin_ = pipa([(a + r * .82 * cos(t), b + (-.1 if b < 0 else .1), r + r * .82 * sin(t)) for t in [2 * pi * i / 24 for i in range(24)]], .035, m, siklik=True); [antara((a, b + (-.1 if b < 0 else .1), r), (a + r * .8 * cos(t), b + (-.1 if b < 0 else .1), r + r * .8 * sin(t)), .035, m, tumpul=0) for t in [2 * pi * i / 6 for i in range(6)]]
        antara((-1.9, -1.16, .62), (-.1, -1.16, .62), .06, _logam()); p = kayu('papan gerbong', '#a9794b', '#7a5230', .8, 'X'); kubus((6.0, 2.3, .22), (-6.6, 0, 1.2), p, .04); kubus((.5, .3, .15), (-3.3, 0, 1.0), h, .03)
        for a in (-8.6, -4.7):
            for b in (-.9, .9): cakram(a, b - .08, .5, .5, .16, mat('roda loko', '#22262f', .5), .03); cakram(a, b - .12 if b < 0 else b + .04, .5, .2, .1, m, .02)
        for a in (-9.4, -7.5, -5.6, -3.8): antara((a, 1.05, 1.3), (a, 1.05, 2.3), .05, h)
        antara((-9.4, 1.05, 2.3), (-3.8, 1.05, 2.3), .05, h)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def _rel(y, z=0):
    k, b = kayu('bantalan rel', '#7a5a3c', '#54391f', .8, 'Y'), _logam('#9aa3b2', .3); [kubus((.42, 3.2, .16), (-22 + 1.1 * i, y, z + .05), k, .03) for i in range(42)]; [kubus((50, .14, .2), (0, y + u * .95, z + .2), b, .02) for u in (-1, 1)]
def _asap(x, y, z, n=9, w='#eef1f5', benih=3):
    a = random.Random(benih); m = mat('asap loko', w, 1); [bola(.32 + .10 * i, (x - .62 * i + a.uniform(-.2, .2), y + a.uniform(-.2, .2), z + .42 * i + a.uniform(-.1, .2)), m, (1.2, 1, .9), 28, goyang=.12, frek=2.4) for i in range(n)]
def _peniup(x, y, z, baju, putar=0, tiup=True):
    """Peniup terompet berdiri di gerbong."""
    q = dict(leher=(0, 2.0), siku=((.55, 1.15), (.55, 1.15)), tangan=((1.2, 2.25), (1.0, 2.2)) if tiup else ((.7, .4), (.6, .4)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
    with Kumpul() as g:
        orang(q, baju=baju, celana='#2c3344', dy=.30); k = _logam('#e3b23c', .2); u = [(.72, 0, 2.62), (1.5, 0, 2.62), (2.1, 0, 2.66)] if tiup else [(.75, 0, 1.0), (.75, 0, .2), (.8, 0, -.4)]; pipa(u, .055, k, jenis='POLY'); p, r = Vector(u[-1]), Vector(u[-1]) - Vector(u[-2])
        with Kumpul() as c: bubut([(.055, 0), (.09, .3), (.2, .55), (.42, .72), (.40, .72), (.17, .53), (.06, .3)], k)
        induk(c.isi, p, r.to_track_quat('Z', 'Y').to_euler()); v = [(.95, 0, 2.62), (.95, 0, 2.32), (1.7, 0, 2.32), (1.7, 0, 2.62)] if tiup else [(.75, 0, .8), (1.05, 0, .8), (1.05, 0, .1), (.75, 0, .1)]; pipa(v, .045, k, jenis='POLY'); bola(.60, (0.02, 0, 3.12), mat('topi peniup', '#22262f', .8), (1, 1, .35), 28); silinder(.42, .55, (.02, 0, 3.14), mat('topi peniup', '#22262f', .8), .05)
    return induk(g.isi, (x, y, z + 2.38 * .42), (0, 0, putar), .42)
def f11gel_cerita_1842():
    """Balkon di malam hari: teropong kuningan dan buku catatan, dengan sepasang bintang kuning dan biru di langit."""
    w = kayu('lantai balkon', '#8a5a34', '#5d3a20', .6, 'X'); kubus((14, 7, .3), (0, 0, -.15), w, .03); b = mat('batu pagar', '#8d93a8', .85, benjol=.3, frek=12); kubus((15, .55, .3), (0, 2.9, 1.75), b, .06); kubus((15, .6, .25), (0, 2.9, .1), b, .05)
    for i in range(13): bubut([(.18, 0), (.12, .2), (.24, .65), (.1, 1.1), (.18, 1.45)], b, (-6.6 + 1.1 * i, 2.9, .2))
    k = mat('kuningan teropong', '#d9a441', .22, logam=1); t = kayu('kaki teropong', '#7a4a28', '#54301a', 1, 'Z')
    for i in range(3): a = 2 * pi * i / 3 + .4; antara((-.9 + 1.0 * cos(a), .6 + 1.0 * sin(a), 0), (-.9 + .1 * cos(a), .6 + .1 * sin(a), 2.3), .07, t)
    bola(.24, (-.9, .6, 2.4), k); antara((-2.35, .15, 1.75), (.35, 1.0, 3.0), .2, k, .27); antara((.35, 1.0, 3.0), (.72, 1.12, 3.17), .33, k); antara((-2.75, .02, 1.56), (-2.35, .15, 1.75), .12, k)
    kubus((2.6, 1.7, .12), (3.7, .3, 1.5), w, .04); [antara((3.7 + a, .3 + c, 0), (3.7 + a, .3 + c, 1.5), .08, t) for a in (-1.1, 1.1) for c in (-.65, .65)]; kubus((1.3, .95, .09), (3.35, .15, 1.61), mat('sampul catatan', '#7a2f2a', .6), .03, (0, 0, .2)); [kubus((.58, .85, .07), (3.35 + u * .30, .15 + u * .06, 1.69), mat('halaman catatan', '#f7f0de', .8), .03, (0, -u * .07, .2)) for u in (-1, 1)]; _pensil((3.0, -.35, 1.75), (3.75, .1, 1.77), '#2f62d9'); silinder(.42, .07, (4.62, .2, 1.56), k, .02); silinder(.15, .72, (4.62, .2, 1.62), mat('lilin', '#f7ecd2', .5, sss=.6), .03); bubut([(0, 0), (.07, .09), (.085, .2), (.045, .38), (0, .52)], pijar('api lilin', '#ffb04a', 14), (4.62, .2, 2.38)); titik((4.62, .2, 2.75), 90, '#ffb765', .08)
    kota = mat('siluet kota', '#1c2542', .95); a = random.Random(5)
    for i in range(26): h = a.uniform(1.2, 3.6); x = -26 + 2.1 * i; kubus((1.9, 1.5, h), (x, 30, h / 2 - 1.5), kota, 0); (bubut([(0, 0), (.95, 0), (0, 2.2 + a.random())], kota, (x, 30, h - 1.5), seg=4) if a.random() < .45 else None); [kubus((.2, .04, .3), (x + a.uniform(-.6, .6), 29.2, a.uniform(-.6, h - 2.1)), pijar('jendela kota', '#ffcf7a', 1.6), 0) for _ in range(2)]
    langit([(-1, '#0c1330'), (0, '#24356b'), (.35, '#101a42'), (1, '#070b20')], .8); bintang(520, 300, .32, 3)
    for p, r, w_, q in (((4.6, 34, 14.6), .46, '#ffd98a', 6), ((6.7, 34, 13.7), .36, '#9cc4ff', 7)): bola(r, p, pijar('bintang ' + w_, w_, q)); halo(p, r * 5.2, w_, .9, (0, -13, 3.6))
    lampu((-3, -7, 7), 620, 4, '#b4c4ff', (0, 0, 1.5)); lampu((5.5, -4, 4), 60, 2, '#ffc27a', (3.6, .2, 1.6)); kamera((0, -13, 3.6), (.5, 1.5, 3.25), 34); return dict(terang=.15)
def f11gel_cerita_salju():
    """Februari 1845: lokomotif uap berhenti di tengah salju lebat; para peniup terompet menurunkan alatnya."""
    salju = mat('salju', '#eef3fb', .85, benjol=.3, frek=2, jarak=.05); kubus((120, 90, .2), (0, 30, -.1), salju, 0); _rel(1.2); _loko(3.6, 1.2, .3); _asap(4.9, 1.2, 5.0, 8, '#c9d1de'); kubus((5.9, 2.2, .14), (-3.0, 1.2, 1.67), salju, .06); kubus((1.55, 2.15, .16), (1.6, 1.2, 4.42), salju, .07); [bola(1, (-22 + 1.7 * i, 2.9 if i % 2 else -.6, .02), salju, (1.3, .5, .28), 24) for i in range(27)]
    [_peniup(x, 1.0, 1.72, w, p, False) for x, w, p in ((-5.0, '#2f4f8f', -.5), (-3.2, '#8f3b32', .1), (-1.4, '#3f6b45', -.9))]
    for x, y, t in ((-11, 12, 6), (-7.5, 15, 7.5), (-2.5, 13, 6.4), (3.5, 16, 7.8), (8.5, 12.5, 6.2), (12.5, 15, 7)): cemara(x, y, 0, t, '#6d8f86'); bola(1, (x, y, t * .97), salju, (.35, .35, .3), 20)
    a = random.Random(9); f = mat('butir salju', '#ffffff', 1, pijar=.35); [bola(a.uniform(.035, .075), (a.uniform(-9, 9), a.uniform(-6, 7), a.uniform(.3, 8.5)), f, seg=8) for _ in range(420)]
    langit([(-1, '#aab6c9'), (0, '#c7d1e0'), (1, '#93a2ba')], .85); lampu((-4, -8, 9), 260, 6, '#e6edff', (0, 1, 1)); kamera((-1.6, -13.2, 4.2), (-.5, 1.2, 2.55), 34); return dict(terang=.05)
def f11gel_cerita_terompet():
    """Juni 1845: kereta melaju dengan tiga peniup terompet di gerbong terbuka, dan dua pemusik mendengarkan di tepi rel."""
    _padang(); _rel(1.6); _loko(5.0, 1.6, .3); _asap(6.2, 1.6, 5.0, 10); [_peniup(x, 1.3, 1.6, w, .0) for x, w in ((-3.9, '#2f4f8f'), (-2.2, '#8f3b32'), (-.5, '#3f6b45'))]
    catat = dict(leher=(0, 2.0), siku=((.45, 1.05), (.35, 1.0)), tangan=((1.0, 1.35), (.95, 1.2)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))); dengar = dict(DIAM, siku=((.35, 1.45), (.1, .9)), tangan=((.35, 2.6), (.25, -.05)))
    _anak(-5.6, -2.6, .02, .46, .6, dengar, baju='#6b4f8f', celana='#33415c'); _anak(-4.0, -3.0, .02, .46, .8, catat, baju='#c98a3a', celana='#4a3a2c'); kubus((.62, .46, .06), (-3.55, -2.75, 1.74), mat('papan catat', '#f4f1ea', .7), .02, (0, -.45, .8))
    for x, y, s in ((-12, 13, 1.5), (-7, 16, 1.7), (1.5, 15, 1.5), (9, 13, 1.6), (14, 16, 1.8)): pohon(x, y, 0, s)
    kincir = mat('badan kincir', '#c9a27a', .85, benjol=.2, frek=8); bubut([(1.6, 0), (1.05, 4.2), (0, 5.0)], kincir, (-3.4, 19, 0)); [antara((-3.4, 17.6, 4.1), (-3.4 + 3.1 * cos(t), 17.6, 4.1 + 3.1 * sin(t)), .12, mat('bilah kincir', '#f4f1ea', .7)) for t in (.5, .5 + pi / 2, .5 + pi, .5 + 3 * pi / 2)]
    [_semak(x, -4.6, .7) for x in (-9.5, 6.4, 9.0)]; _siang((.4, .7, -.75), 3.2); kamera((-1.4, -13.4, 4.4), (-.3, 1.2, 2.45), 34); return dict(terang=.1)
def f11gel_cerita_1868():
    """1868: teleskop besar di kubah menghadap Sirius, dan pita spektrum dengan garis gelap yang bergeser."""
    k, h, w = mat('kuningan teropong', '#d9a441', .22, logam=1), _cat('#2c4a5f'), kayu('lantai kubah', '#8a5a34', '#5d3a20', .6, 'X'); kubus((24, 14, .3), (0, 2, -.15), w, .03); d = mat('dinding kubah', '#33415f', .9)
    for a0, a1 in ((.0, 1.18), (1.96, pi)): lembar(lambda u, v: (9 * cos(a0 + (a1 - a0) * u) * 1.05, 7.5 - 1.5 * v, 7.8 * sin(a0 + (a1 - a0) * u) * .98 + .2), 40, 2, d, tebal=.4)
    bubut([(1.3, 0), (1.0, .4), (.7, 2.4), (.9, 2.7), (0, 2.7)], h, (-1.6, 2.0, 0)); p, q = Vector((-4.1, 1.5, 1.5)), Vector((1.5, 2.7, 5.6)); antara(p, q, .42, h, .62); antara(q - (q - p) * .03, q + (q - p) * .05, .72, k); antara(p - (q - p) * .06, p, .3, k); antara(p - (q - p) * .13, p - (q - p) * .06, .16, k); [antara(p + (q - p) * u, p + (q - p) * (u + .02), .46 + .2 * u, k) for u in (.2, .55, .85)]
    kubus((.9, .5, .5), tuple(p - (q - p) * .1 + Vector((-.1, 0, -.3))), k, .08); _anak(-6.2, .3, 0, .62, .35, dict(leher=(.1, 2.0), siku=((.5, 1.25), (.4, 1.1)), tangan=((1.25, 1.6), (1.1, 1.3)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#4a3f6b', celana='#22262f', rambut='#8d8d92')
    warna_ = [(0, '#5b2bd9'), (.18, '#2f55e8'), (.36, '#22b0c9'), (.5, '#39b54a'), (.66, '#f2d21f'), (.82, '#f08a24'), (1, '#d9302c')]
    for j, (z, g) in enumerate(((3.6, .30), (2.2, .37))):
        kubus((5.4, .16, 1.0), (4.6, .9, z), kayu('bingkai spektrum', '#7a4a28', '#54301a', .6, 'X'), .05)
        for i in range(48):
            u = i / 47; a, b = next((a, b) for a, b in zip(warna_, warna_[1:]) if u <= b[0] + 1e-9); t = (u - a[0]) / (b[0] - a[0]); rgb = [round(int(a[1][n:n + 2], 16) * (1 - t) + int(b[1][n:n + 2], 16) * t) for n in (1, 3, 5)]; kubus((.108, .04, .72), (4.6 - 2.5 + 5.0 * u, .80, z), pijar('pita %d' % i, '#%02x%02x%02x' % tuple(rgb), 1.5), 0)
        kubus((.10, .05, .74), (4.6 - 2.5 + 5.0 * g, .775, z), mat('garis gelap', '#05060a', 1), 0)
    langit([(-1, '#0c1330'), (0, '#24356b'), (.35, '#101a42'), (1, '#070b20')], .8); bintang(420, 300, .32, 3); s = (3.9, 40, 18.2); bola(.55, s, pijar('Sirius', '#dfeaff', 8)); halo(s, 4.2, '#bcd4ff', 1.0, (0, -15, 4.2)); lampu((-3, -8, 8), 720, 5, '#ffe2b8', (-1, 1, 2)); lampu((7, -6, 6), 160, 4, '#9fb4ff', (4, 1, 3)); kamera((0, -15, 4.2), (.1, 1.5, 3.55), 33); return dict(terang=.15)

# ---------- pelajaran 11: dua gangsa ----------
def _gangsa(x, y, s=1, putar=0, ayun=True):
    """Gangsa Bali: sepuluh bilah perunggu di atas tabung bambu, dengan rumah kayu berukir merah dan emas."""
    m, e, b, k = mat('kayu merah', '#a3271f', .45, lapis=.5), mat('emas ukir', '#e0a93a', .28, logam=1, benjol=.7, frek=9, jarak=.05), _logam('#c98a3a', .24), mat('tali bilah', '#f4ead2', .8)
    with Kumpul() as g:
        kubus((8.6, 2.5, .5), (0, 0, .25), m, .1); kubus((8.8, .12, .26), (0, -1.28, .28), e, .05)
        for u in (-1, 1):
            profil([(u * 4.2, .5), (u * 4.75, .6), (u * 4.9, 1.6), (u * 4.6, 2.3), (u * 5.0, 3.1), (u * 4.55, 3.4), (u * 4.15, 2.7), (u * 4.05, 1.4)][::u], 2.3, m, 0, .1); profil([(u * 4.32, .9), (u * 4.62, 1.0), (u * 4.7, 1.6), (u * 4.45, 2.2), (u * 4.7, 2.9), (u * 4.5, 3.05), (u * 4.3, 2.5), (u * 4.22, 1.4)][::u], .12, e, -1.2, .04)
        kubus((8.0, .16, 1.15), (0, -1.12, 1.05), m, .05)
        for i in range(9): x0 = -3.5 + .875 * i; bola(.3, (x0, -1.2, 1.05), e, (1, .3, 1.25), 20); bola(.12, (x0 + .44, -1.2, 1.05), e, (1, .4, 1), 14)
        for i in range(10):
            x0 = -3.65 + .81 * i; L = 2.05 - .07 * i; silinder(.25, 1.5 - .06 * i, (x0, .05, .6), kayu('tabung gangsa', '#d9b266', '#b98a3e', .4, 'Z'), .03)
            lembar(lambda u, v: (x0 + .33 * (2 * u - 1), L * (v - .5) + .05, 2.5 + .13 * (1 - (2 * u - 1) ** 2) + (.05 if ayun and i == 4 else 0)), 10, 2, b, tebal=.10); [silinder(.05, .06, (x0, .05 + a * L * .3, 2.62), k, .01) for a in (-1, 1)]
        for a in (-1, 1): pipa([(-4.2, .05 + a * .56, 2.52), (4.2, .05 + a * .48, 2.52)], .035, k, jenis='POLY')
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def f11gel_gangsa():
    """Dua gangsa Bali yang berpasangan, masing-masing dengan palu kayunya."""
    _gangsa(-1.6, -.6, 1, .12); _gangsa(2.6, 4.6, 1, .02, False); w, h = kayu('gagang panggul', '#c79a64', '#9b6d41', .8, 'X'), kayu('kepala panggul', '#7a4a28', '#54301a', .8, 'X')
    with Kumpul() as g: antara((0, 0, 0), (2.9, 0, .5), .07, w, .06); profil([(-.5, -.25), (.12, -.25), (.12, .22), (-.35, .30), (-.62, .1)], .5, h, 0, .08)
    induk(g.isi, (-1.95, -1.1, 2.98), (0, -.14, -.75), 1.05); kubus((60, 40, .2), (0, 8, -.1), kayu('lantai pendapa', '#9b6d41', '#734c2a', .4, 'X', .3, .5), 0); kain = mat('kain poleng', '#f4f1ea', .85); hitam = mat('kain poleng hitam', '#22262f', .85); kubus((60, .2, 14), (0, 12, 7), mat('dinding pendapa', '#5a2f28', .9), 0)
    for i in range(30):
        for j in range(3): kubus((1.0, .1, 1.0), (-15 + 1.0 * i, 11.7, 5.4 + 1.0 * j), hitam if (i + j) % 2 else kain, 0)
    for x in (-8.2, 8.6): kubus((.9, .9, 14), (x, 9.5, 7), mat('kayu merah', '#a3271f', .45, lapis=.5), .1); kubus((1.2, 1.2, .8), (x, 9.5, .4), mat('batu pagar', '#8d93a8', .85, benjol=.3, frek=12), .08)
    langit([(-1, '#6b4a3a'), (0, '#f0d9b8'), (1, '#fff2dc')], .5); lampu((-6, -8, 10), 900, 4, '#ffe2b0', (0, 1, 2)); lampu((8, -2, 8), 260, 3, '#ffd2a0', (2, 3, 2)); kamera((-1.6, -13.6, 8.6), (.1, 1.5, 1.85), 36); return dict(terang=.05)

# ---------- pelajaran 12: pabrik garmen ----------
def _mesin_jahit(x, y, z, s=1, putar=0, w='#f4f6fa'):
    """Mesin jahit, lengannya memanjang di sumbu x, jarumnya di kiri."""
    c, k, j = mat('badan mesin ' + w, w, .3, lapis=.7), _logam(), _cat('#2f8f8a', .3)
    with Kumpul() as g:
        kubus((3.6, 1.3, .3), (0, 0, .15), c, .1, seg=5); profil([(1.7, .28), (1.7, 2.35), (1.45, 2.6), (-1.35, 2.6), (-1.6, 2.4), (-1.6, 1.35), (-1.05, 1.35), (-.95, 1.65), (.55, 1.7), (.75, 1.45), (.8, .28)], .95, c, 0, .12); kubus((2.1, .03, .3), (.2, -.49, 2.12), j, .02); silinder(.5, .2, (1.74, 0, 1.98), j, .05, (0, pi / 2, 0))
        antara((-1.32, 0, 1.4), (-1.32, 0, .38), .035, k); kubus((.34, .3, .05), (-1.32, 0, .36), k, .01); silinder(.12, .12, (-1.32, -.42, 1.95), k, .02, (pi / 2, 0, 0)); silinder(.17, .55, (.2, .1, 2.6), _cat('#d9493a'), .03); silinder(.20, .05, (.2, .1, 3.15), k, .01)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def f11gel_garmen():
    """Ruang pabrik garmen dengan barisan mesin jahit dan para penjahitnya."""
    kubus((60, 60, .2), (0, 14, -.1), mat('lantai pabrik', '#a9b8c9', .5, lapis=.3), 0); meja, kaki = mat('meja jahit', '#e2c79c', .5, lapis=.3), _logam('#8d97a8', .4); a = random.Random(6); baju = ('#d9493a', '#2f62d9', '#f0b429', '#37a06b', '#8a5aa8', '#e07a2a'); kain = ('#f2a7b5', '#9cc4ff', '#ffd98a', '#a8dcc0', '#d7b8ea')
    duduk = dict(leher=(.18, 2.0), tunduk=.22, siku=((.75, 1.0), (.75, 1.0)), tangan=((1.65, 1.02), (1.65, 1.02)), lutut=((1.15, .05), (1.15, .05)), kaki=((1.2, -1.15), (1.2, -1.15)))
    for j in range(5):
        for i in range(4):
            x, y = -6.6 + 4.4 * i + .25 * (j % 2), -1.5 + 4.6 * j; kubus((3.4, 1.9, .14), (x, y, 1.72), meja, .04); [antara((x + u, y + v, 0), (x + u, y + v, 1.7), .06, kaki) for u in (-1.5, 1.5) for v in (-.75, .75)]; _mesin_jahit(x + .42, y - .1, 1.79, .46); w = kain[(i + 2 * j) % 5]
            lembar(lambda u, v: (x - 1.5 + 1.25 * u, y - 1.02 + 1.7 * v, 1.95 + .05 * sin(u * 9 + j) + .05 * cos(v * 11) - (.5 * max(0, .16 - v) / .16)), 16, 20, mat('kain ' + w, w, .85), tebal=.03)
            with Kumpul() as g: orang(duduk, baju=baju[(i * 2 + j) % 6], celana='#3a4460', rambut='#22181a', kuncir=(i + j) % 3 == 0)
            induk(g.isi, (x - .35, y + 1.8, 1.30), (0, 0, -pi / 2), .58); kubus((.95, .95, .12), (x - .2, y + 1.8, 1.0), mat('kursi jahit', '#5b6b86', .6), .04); [antara((x - .2 + u, y + 1.8 + v, 0), (x - .2 + u, y + 1.8 + v, .96), .05, kaki) for u in (-.4, .4) for v in (-.4, .4)]
    for y in range(-2, 26, 5): kubus((15, .4, .16), (0, y, 8.2), mat('lampu pabrik', '#ffffff', .5, pijar=2.2), .04)
    kubus((60, .3, 14), (0, 27, 6), mat('dinding pabrik', '#9fc2c4', .9), 0); langit([(-1, '#aeb8c6'), (0, '#e2e9f2'), (1, '#f4f7fb')], .75); lampu((-3, -6, 9), 480, 6, '#fff3dd', (0, 4, 1)); lampu((2, 10, 8), 480, 6, '#fff3dd', (0, 9, 1)); kamera((-1.8, -11.6, 6.2), (.35, 2.6, 2.05), 32); return dict(terang=-.12)
def f11gel_mesin_jahit():
    """Mesin jahit untuk alat, 60 x 48; alasnya di y = 44."""
    _mesin_jahit(0, 0, -2.0, 1.3); return _selesai(6, 8)

# ---------- pelajaran 13-16: cahaya ----------
def _cie(l):
    """Tanggapan mata (CIE 1931, hampiran Gauss) untuk panjang gelombang l dalam nanometer, langsung sebagai merah, hijau, biru linear."""
    g = lambda a, m, p, q: a * np.exp(-.5 * ((l - m) / np.where(l < m, p, q)) ** 2)
    x, y, z = g(1.056, 599.8, 37.9, 31.0) + g(.362, 442.0, 16.0, 26.7) + g(-.065, 501.1, 20.4, 26.2), g(.821, 568.8, 46.9, 40.5) + g(.286, 530.9, 16.3, 31.1), g(1.217, 437.0, 11.8, 36.0) + g(.681, 459.0, 26.0, 13.8)
    return np.stack([3.2406 * x - 1.5372 * y - .4986 * z, -.9689 * x + 1.8758 * y + .0415 * z, .0557 * x - .2040 * y + 1.0570 * z], -1)
LAMBDA = np.linspace(400, 700, 61)
def _campur_cahaya(kuat):
    """Warna cahaya putih setelah setiap panjang gelombang di LAMBDA dilemahkan sebesar kuat[..., 61]; putih tanpa pelemahan = (1, 1, 1)."""
    c = _cie(LAMBDA); return np.clip(kuat @ c / c.sum(0), 0, None)
def _poster(a, lebar, tinggi, pos=(0, 0, 0), rot=(0, 0, 0), kuat=1, tembus=False):
    """Bidang bergambar yang menyala; a = larik tinggi x lebar x 3 (linear, baris pertama di bawah). tembus: bagian gelapnya bening."""
    h, w = a.shape[:2]; im = bpy.data.images.new('poster', w, h, alpha=True, float_buffer=True); im.pixels.foreach_set(np.concatenate([a, np.ones((h, w, 1))], -1).astype(np.float32).ravel())
    m = bpy.data.materials.new('poster'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); t = n.new('ShaderNodeTexImage'); t.image = im; t.extension = 'EXTEND'; e = n.new('ShaderNodeEmission'); e.inputs[1].default_value = kuat; l.new(t.outputs[0], e.inputs[0]); o = n.new('ShaderNodeOutputMaterial')
    if tembus: b = n.new('ShaderNodeBsdfTransparent'); s = n.new('ShaderNodeAddShader'); l.new(e.outputs[0], s.inputs[0]); l.new(b.outputs[0], s.inputs[1]); l.new(s.outputs[0], o.inputs[0])
    else: l.new(e.outputs[0], o.inputs[0])
    b = jala('poster', [(-lebar / 2, 0, -tinggi / 2), (lebar / 2, 0, -tinggi / 2), (lebar / 2, 0, tinggi / 2), (-lebar / 2, 0, tinggi / 2)], [(0, 1, 2, 3)], m, pos, halus=False); b.rotation_euler = rot; u = b.data.uv_layers.new(name='uv')
    for i, v in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): u.data[i].uv = v
    b.visible_shadow = False; return b
def _sabun(nama, tipis=120, tebal=640):
    """Selaput sabun: bening, dengan warna interferensi menurut tebalnya (nanometer), makin tebal ke bawah."""
    m = mat(nama, '#ffffff', 0, tembus=1, ior=1.0); n, l = m.node_tree.nodes, m.node_tree.links; p = next(x for x in n if x.type == 'BSDF_PRINCIPLED'); p.inputs['Thin Film IOR'].default_value = 1.33
    k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Generated'], s.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.6; t.inputs['Distortion'].default_value = 1.4; l.new(k.outputs['Generated'], t.inputs['Vector'])
    a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .55; l.new(t.outputs[0], a.inputs[0]); l.new(s.outputs['Z'], a.inputs[2]); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = .1; q.inputs[2].default_value = 1.35; q.inputs[3].default_value = tebal; q.inputs[4].default_value = tipis; l.new(a.outputs[0], q.inputs[0]); l.new(q.outputs[0], p.inputs['Thin Film Thickness']); return m
def f11gel_gelembung():
    """Anak meniup gelembung sabun di taman; selaputnya berwarna-warni."""
    _padang('#6f9f55', '#4f7f3e'); tiup = dict(leher=(.06, 2.0), siku=((.50, 1.05), (.1, .9)), tangan=((1.12, 2.35), (.25, -.05)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
    _anak(-4.6, .2, 0, .72, .0, tiup, baju='#e0633a', celana='#2f4a7a', kuncir=True); k = _cat('#2f62d9')
    pipa([(-3.78, -.30, 3.35), (-3.42, -.30, 3.52)], .05, k); pipa([(-3.12 + .30 * cos(t) * .35, -.30 + .30 * sin(t), 3.66 + .30 * cos(t)) for t in [2 * pi * i / 24 for i in range(24)]], .045, k, True)
    for i, (x, y, z, r) in enumerate(((2.75, -1.6, 3.05, 1.42), (-.35, -.6, 4.55, .72), (-1.9, -.5, 3.75, .36), (.35, .8, 2.55, .52), (5.35, .5, 5.35, .62), (4.9, -.4, 2.1, .48), (1.0, 1.4, 5.7, .34), (-2.4, .2, 5.0, .24), (6.4, 1.2, 3.7, .34))): bola(r, (x, y, z), _sabun('sabun %d' % i, 120 + 25 * (i % 3), 560 + 60 * (i % 4)), seg=96, rot=(.12 * i, .1 * i, .7 * i)).visible_shadow = False
    for i, (x, y, s) in enumerate(((-14, 15, 3.0), (-10, 18, 3.4), (-6.2, 15, 2.9), (-2, 18, 3.5), (1.6, 15, 3.0), (5.4, 18, 3.4), (9, 15, 3.0), (13, 18, 3.4))): pohon(x, y, 0, s, '#33682f')
    [bola(1.5, (-14 + 2.4 * i, 11 + (i % 2), .9), mat('pagar perdu', '#3f7f3f', .85, benjol=.8, frek=5, jarak=.1, ragam=.6), (1.2, 1, 1.1), 32, goyang=.12) for i in range(13)]
    langit([(-1, '#6f8f5a'), (0, '#e8f3ff'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .95); matahari((.55, .6, -.75), 3.0, '#ffe9c4', 2); lampu((-5, -11, 9), 700, 6, '#ffffff', (2, 0, 3)); lampu((9, -9, 7), 420, 4, '#ffffff', (2, 0, 3)); kamera((.6, -14.5, 3.3), (.45, 0, 3.25), 38); return dict(terang=.05)
def f11gel_pensil():
    """Dua pensil dirapatkan di depan mata; cahaya lampu jauh yang lewat celahnya melebar menjadi pita berwarna."""
    r = .52
    for u, w in ((-1, '#e8b52f'), (1, '#d9493a')): _pensil((u * (r + .055), 0, -5.5), (u * (r + .055), 0, 1.72 + .12 * u), w, r)
    x = np.linspace(-1, 1, 1400); I = np.sinc(x[:, None] * 6.1 * 550 / LAMBDA[None, :]) ** 2; c = _campur_cahaya(I); c = c * (c.max(-1, keepdims=True) + 1e-6) ** -.45; z = np.linspace(-1, 1, 90)[:, None, None]; _poster(c[None] * np.exp(-(z * 2.5) ** 2), 9.4, .95, (0, -.75, 0), kuat=2.6, tembus=True)
    a = random.Random(12); W = ['#ffcf7a', '#ff9d5c', '#8fb8ff', '#ffe3a8', '#7fd0c9', '#ff7f6b']
    for i in range(46): q = a.uniform(30, 70); bola(a.uniform(.25, .5), (a.uniform(-.62, .62) * q, q, a.uniform(-.33, .10) * q), pijar('lampu kota %d' % (i % 6), W[i % 6], a.uniform(1.2, 2.6)), seg=16)
    s = mat('siluet gedung malam', '#151d38', .95); [kubus((a.uniform(5, 9), 4, a.uniform(14, 30)), (-52 + 8 * i, 78, -14), s, 0) for i in range(14)]; bola(1.0, (0, 60, 0), pijar('lampu jauh', '#fff6e0', 60)); langit([(-1, '#0a1024'), (0, '#243a6e'), (.4, '#101a3d'), (1, '#070b1c')], .8)
    lampu((-4.5, -5, 4.5), 150, 3, '#c9d8ff', (0, 0, 0)); lampu((4.5, -4, 3), 70, 3, '#ffd2a0', (0, 0, 0)); titik((0, -.9, 0), 6, '#fff1d6', .3); kamera((0, -9, 0), (0, 0, 0), 38, 1.1, (0, -.5, 0)); return dict(terang=.1)
def _palem(x, y, t, m, benih=1):
    a = random.Random(benih); p = [(x + .10 * t * (i / 8) ** 2, y, t * i / 8) for i in range(9)]; pipa(p, .10 * t ** .5, m, jenis='POLY'); u = p[-1]
    for i in range(11): s, l = 2 * pi * i / 11 + a.uniform(-.2, .2), t * a.uniform(.34, .44); lembar(lambda q, v: (u[0] + l * q * cos(s) - (v - .5) * .16 * t * sin(s) * sin(pi * min(1, q * 1.02)) ** .7, u[1] + l * q * sin(s) + (v - .5) * .16 * t * cos(s) * sin(pi * min(1, q * 1.02)) ** .7, u[2] + l * (.55 * q - 1.15 * q * q) - .05 * t * abs(v - .5)), 14, 4, m)
def f11gel_gerhana():
    """Gerhana matahari total: korona di langit gelap, teleskop dengan kotak pengurai cahaya, dan para pengamat."""
    n = 900; Y, X = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]; R = np.hypot(X, Y) / .27 + 1e-6; T = np.arctan2(Y, X); alur = np.clip(.42 + .34 * np.cos(2 * T + .5) + .20 * np.cos(5 * T + 1.9 + .5 * R) + .13 * np.cos(11 * T + .4 - .6 * R) + .08 * np.cos(23 * T + R) + .05 * np.cos(41 * T), .04, 2); I = np.where(R > 1, .95 * R ** -6.5 + .62 * R ** -2.1 * alur * np.clip((R - .9) * 2.2, 0, 1), 0) * np.clip((1 / .27 - R) / 1.5, 0, 1) ** 1.3
    warna_ = np.stack([I * 1.0, I * .97, I * .98], -1); semburat = np.where(R > 1, np.exp(-((R - 1) / .035) ** 2) * (.35 + .9 * np.clip(np.cos(3 * T + 1.2), 0, 1) ** 6), 0); warna_ += semburat[..., None] * np.array([1.0, .22, .30]); S = (5.6, 60, 22.5); K = Vector((-.3, -14.6, 3.1)); hadap = (K - Vector(S)).normalized().to_track_quat('-Y', 'Z').to_euler(); _poster(warna_, 34, 34, S, hadap, 1.15, True)
    b = bola(4.62, (S[0], S[1] + .6, S[2]), pijar('Bulan gelap', '#060a18', 1), (1, .02, 1), 96); b.rotation_euler = hadap
    tanah = mat('tanah gerhana', '#4a4038', .95, benjol=.5, frek=1.2, jarak=.12, ragam=.4, gelap='#2f2a2c'); kubus((160, 160, .3), (0, 40, -.15), tanah, 0); g = mat('siluet palem', '#141a30', .95)
    for i, (x, y, t) in enumerate(((-13.5, 17, 9.5), (-10.2, 20, 8.2), (-6.0, 24, 7.2), (15.5, 19, 8.8), (12.2, 25, 7.0))): _palem(x, y, t, g, i)
    [bola(1.4, (-24 + 3.4 * i, 30 + i % 3, .2), g, (1.6, 1, .9), 20, goyang=.2) for i in range(16)]
    kain = mat('kain tenda', '#c9b48c', .9, benjol=.15, frek=8); [lembar(lambda u, v: (-7.6 + u * 3.4, 5.2 + s * 1.9 * v, 3.0 * (1 - v) + .02 - .22 * sin(pi * v) * 1), 12, 10, kain, tebal=.05) for s in (-1, 1)]; kubus((.12, .12, 3.1), (-7.6, 5.2, 1.55), kayu('tiang tenda', '#7a4a28', '#54301a', 1, 'Z'), .02); kubus((.12, .12, 3.1), (-4.2, 5.2, 1.55), kayu('tiang tenda', '#7a4a28', '#54301a', 1, 'Z'), .02)
    k, t = mat('kuningan teropong', '#d9a441', .22, logam=1), kayu('kaki teropong', '#7a4a28', '#54301a', 1, 'Z'); P = Vector((-.4, .6, 3.75)); arah = (Vector(S) - P).normalized(); arah = Vector((arah.x * 1.9, arah.y * .55, arah.z * 1.25)).normalized()
    for i in range(3): a = 2 * pi * i / 3 + .4; antara((P.x + 1.25 * cos(a), P.y + 1.25 * sin(a), 0), (P.x + .1 * cos(a), P.y + .1 * sin(a), 3.6), .075, t)
    bola(.26, tuple(P), k); antara(P - arah * 1.45, P + arah * 1.85, .22, k, .30); antara(P + arah * 1.85, P + arah * 2.3, .37, k); antara(P - arah * 1.75, P - arah * 1.45, .13, k)
    q = P - arah * 2.1; c = mat('kotak pengurai', '#2c3a5f', .35, lapis=.6); kubus((.62, .5, .62), tuple(q), c, .07, tuple(arah.to_track_quat('Z', 'Y').to_euler())); antara(q, q + Vector((-.75, -.35, .02)), .10, k)
    amati = dict(leher=(.35, 1.95), siku=((.75, 1.2), (.65, 1.1)), tangan=((1.35, 1.55), (1.25, 1.35)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)), tunduk=.18); tunjuk = dict(DIAM, siku=((.35, 2.35), (-.1, .9)), tangan=((.75, 3.1), (.05, -.05)))
    _anak(-3.55, -.35, 0, .60, .10, amati, baju='#efe6d2', celana='#5b4a38', rambut='#3a2a22'); _anak(3.6, -.2, 0, .58, .45, tunjuk, baju='#c9563a', celana='#2f3a5a'); _anak(5.2, .7, 0, .56, 2.5, dict(DIAM, siku=((.5, 1.0), (.35, 1.0)), tangan=((.95, 1.35), (.85, 1.2))), baju='#3f7a6b', celana='#3a3340', kuncir=True)
    kubus((1.9, 1.2, .1), (-6.0, .4, 1.35), t, .03); [antara((-6.0 + u, .4 + v, 0), (-6.0 + u, .4 + v, 1.3), .05, t) for u in (-.8, .8) for v in (-.45, .45)]; kubus((.75, .55, .06), (-6.1, .3, 1.44), mat('halaman catatan', '#f7f0de', .8), .02, (0, 0, .25)); silinder(.16, .42, (-5.4, .55, 1.41), k, .04); bola(.15, (-5.4, .55, 1.95), pijar('nyala lentera', '#ffc266', 9), seg=20); titik((-5.4, .3, 2.05), 55, '#ffb765', .12)
    langit([(-1, '#2a2430'), (-.01, '#e8955a'), (.035, '#c9785f'), (.10, '#5d4f7e'), (.24, '#222c5c'), (1, '#0a1030')], .75); bintang(120, 300, .34, 2.4); bola(.32, (-15, 60, 24), pijar('Venus', '#ffffff', 7)); lampu((7, -9, 11), 520, 5, '#c4cdf5', (0, 0, 1.5)); lampu((-9, -6, 5), 180, 4, '#ffb98a', (-2, 0, 1.5)); kamera((-.3, -14.6, 3.1), (.1, 0, 4.2), 31); return dict(terang=.25)
def f11gel_polaroid():
    """Laptop dengan dua lembar polaroid yang sama di depan layarnya: yang tegak tembus, yang diputar 90 derajat menjadi hitam."""
    b, h = _logam('#b9c1cf', .32), mat('bingkai layar', '#171b24', .35, lapis=.5); kubus((9.4, 6.0, .26), (0, -2.2, .13), b, .12, seg=5); kubus((8.5, 2.7, .03), (0, -1.35, .265), h, .03); t = mat('tuts', '#2f3542', .55)
    for j in range(5):
        for i in range(14):
            if j == 4 and 3 < i < 10: continue
            kubus((.53, .44, .09), (-3.90 + .60 * i, -.32 - .51 * j, .31), t, .05)
    kubus((3.55, .44, .09), (0 - .0, -2.36, .31), t, .05); kubus((2.9, 1.55, .03), (0, -4.0, .262), mat('bantalan sentuh', '#a9b2c2', .4, logam=.6), .06)
    miring = -.17; Q = Matrix.Translation((0, .86, .25)) @ Matrix.Rotation(miring, 4, 'X'); taruh = lambda v: tuple(Q @ Vector(v))
    n, m = 860, 500; Y, X = np.mgrid[0:1:m * 1j, 0:1:n * 1j]; a = np.zeros((m, n, 3)); hex_ = lambda s: np.array([(int(s[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)]); atas, tengah, bawah = hex_('#3d2fb8'), hex_('#f0587a'), hex_('#ffc84a'); v = np.clip((Y - .34) / .66, 0, 1)[..., None]; a = np.where(v < .5, bawah * (1 - 2 * v) + tengah * 2 * v, tengah * (2 - 2 * v) + atas * (2 * v - 1)); a = np.where(np.hypot((X - .5) * 1.72, Y - .52)[..., None] < .17, hex_('#fff3c4'), a)
    for i, (z0, w, k, f) in enumerate(((.46, '#2f6fd9', 9, .3), (.36, '#2257b8', 7, 1.7), (.25, '#1b4598', 6, 3.1), (.13, '#143474', 5, 4.4))): a = np.where((Y < z0 + .035 * np.sin(2 * pi * k * X / 2 + f) + .012 * np.sin(2 * pi * k * X * 1.3 + 2 * f))[..., None], hex_(w), a)
    kubus((9.4, .22, 5.9), taruh((0, .12, 2.95)), b, .12, (miring, 0, 0), 5); kubus((9.2, .05, 5.7), taruh((0, -.005, 2.95)), h, .08, (miring, 0, 0)); _poster(a, 8.75, 5.2, taruh((0, -.045, 3.02)), (miring, 0, 0), 1.15)
    bening = bpy.data.materials.new('polaroid bening'); bening.use_nodes = True; N, L = bening.node_tree.nodes, bening.node_tree.links; N.clear(); u, g, x, o = N.new('ShaderNodeBsdfTransparent'), N.new('ShaderNodeBsdfGlossy'), N.new('ShaderNodeMixShader'), N.new('ShaderNodeOutputMaterial'); u.inputs[0].default_value = (.60, .62, .66, 1); g.inputs['Roughness'].default_value = .08; x.inputs[0].default_value = .05; L.new(u.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], o.inputs[0])
    gelap, tepi, putih = mat('polaroid gelap', '#05060a', .12, lapis=.6), mat('tepi polaroid', '#8f98aa', .4), mat('stiker', '#ffffff', .5, pijar=.35)
    for x0, l, z, isi in ((-2.15, 2.5, 3.5, bening), (2.0, 3.5, 2.5, gelap)):
        with Kumpul() as c:
            kubus((l, .035, z), (0, 0, z / 2), isi, 0); [kubus((l + .06, .05, .05), (0, 0, y), tepi, .01) for y in (0, z)]; [kubus((.05, .05, z), (y, 0, z / 2), tepi, .01) for y in (-l / 2, l / 2)]; tegak = z > l; e = (0, -.06, z - .55) if tegak else (l / 2 - .6, -.06, z / 2); d = (0, 0, 1) if tegak else (1, 0, 0); p = Vector(e); D = Vector(d); silinder(.40, .03, (e[0], e[1] + .03, e[2]), putih, .01, (pi / 2, 0, 0)); antara(tuple(p - D * .16 + Vector((0, -.02, 0))), tuple(p + D * .16 + Vector((0, -.02, 0))), .035, mat('panah stiker', '#1d2536', .5)); [antara(tuple(p + D * .12 * s + Vector((0, -.02, 0))), tuple(p + D * .31 * s + Vector((0, -.02, 0))), .10, mat('panah stiker', '#1d2536', .5), .002) for s in (-1, 1)]
        q = induk(c.isi, taruh((x0, -.42, .06)), (miring + .10, 0, 0))
    _meja_studio('#4f6fa8', '#35507f'); lampu((-6, -7, 8), 260, 4, '#ffffff', (0, 0, 2)); lampu((6, -6, 6), 120, 3, '#ffe2c0', (0, 0, 2)); kamera((0, -15.4, 6.7), (0, -.55, 2.82), 39); return dict(terang=.05)
