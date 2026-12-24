"""Fisika Kelas 11 bab 3, Dinamika Gerak Partikel, pelajaran 14-17: momentum, impuls, dan tumbukan. Semuanya ilustrasi.
Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from adegan_gerak import _selesai, _di, cakram, cincin, kapsul, orang, DIAM
from adegan_kesebangunan import lempeng
from adegan_m11_lingkaran import _bumi
from adegan_f11_dinamika_newton import _ruang, _baja, _buku_rebah
from adegan_f11_dinamika_melingkar import _mobil_lengkap, _udara

# ---------- pelajaran 14: telur ----------
def _kulit_telur(t): return .80 * sin(t) * (1 + .13 * cos(t)), 1.06 * (1 - cos(t))
def _telur(p, s=1, rot=(0, 0, 0)):
    """Telur setinggi 2,12 satuan, ujung lebarnya di bawah menyentuh titik p."""
    with Kumpul() as g: bubut([_kulit_telur(pi * i / 40) for i in range(41)], mat('kulit telur', '#eccba6', .55, sss=.08, benjol=.12, frek=60, jarak=.004))
    return induk(g.isi, p, rot, s)
def _separuh_kulit(p, rot, s=1, benih=0):
    r = random.Random(benih); gigi = [r.uniform(-.2, .24) for _ in range(22)]
    def f(u, v): i = u * 22; a = gigi[int(i) % 22]; b = gigi[(int(i) + 1) % 22]; t = v * (1.72 + a + (b - a) * (i % 1)); x, z = _kulit_telur(t); return x * cos(2 * pi * u), x * sin(2 * pi * u), z
    with Kumpul() as g: lembar(f, 176, 22, mat('kulit telur', '#eccba6', .55, sss=.08, benjol=.12, frek=60, jarak=.004), tebal=.045, sudut=40)
    return induk(g.isi, p, rot, s)
def _telur_pecah(p, s=1):
    """Telur pecah di lantai: putih, kuning, dan dua potong kulitnya; selebar kira-kira 5,6 satuan."""
    with Kumpul() as g:
        def putih(u, v): a = 2 * pi * u; r = v * (2.15 + .38 * noise.noise(Vector((cos(a) * 1.3, sin(a) * 1.3, 2)))); return r * cos(a) * 1.18, r * sin(a) * .9, .17 * (1 - v ** 5) + .02
        lembar(putih, 120, 26, mat('putih telur', '#fdf9ec', .1, lapis=1, alfa=.82)); bola(.78, (-.25, -.15, .28), mat('kuning telur', '#f7a417', .16, lapis=1, sss=.15), (1, 1, .62), 64)
        _separuh_kulit((1.75, .25, .55), (.5, 1.25, .3), 1, 3); _separuh_kulit((-2.0, .35, .8), (.3, -2.0, -.4), 1, 8)
        [bola(q, (x, y, .05), mat('kulit telur', '#eccba6', .55), (1, .7, .25), 8, (0, 0, x)) for x, y, q in ((.7, -1.5, .16), (-1.2, -1.45, .12), (1.5, -.95, .12), (.2, 1.3, .13))]
    return induk(g.isi, p, (0, 0, 0), s)
def _bantal(p, s=1, w='#4f86d9', cekung=.5):
    """Bantal selebar 13 satuan dan setebal 2,8; titik p di tengah permukaan atasnya, sebelum tertekan."""
    def sisi(q):
        def f(u, v): X, Y = 2 * u - 1, 2 * v - 1; h = (max(0, 1 - X ** 6) * max(0, 1 - Y ** 6)) ** .42; x, y = 6.5 * X * (1 - .07 * (1 - Y * Y)), 3.1 * Y * (1 - .07 * (1 - X * X)); return x, y, -1.4 + q * 1.4 * h - (q > 0) * cekung * exp(-(x * x + y * y) / 2.6) + .04 * noise.noise(Vector((x * .8, y * .8, q)))
        return f
    with Kumpul() as g: m = mat('bantal ' + w, w, .85, benjol=.25, frek=26, jarak=.01); [lembar(sisi(q), 110, 60, m) for q in (1, -1)]
    return induk(g.isi, p, (0, 0, 0), s)
exp = math.exp
def _garis_jatuh(x, y, z0, z1, w='#7b8aa3'): [antara((x + e, y, z0 + abs(e) * .5), (x + e, y, z1 - abs(e) * .7), .03, mat('garis jatuh' + w, w, .6, alfa=.75)) for e in (-.34, 0, .34)]
def f11din_telur():
    """Dua telur dijatuhkan dari ketinggian yang sama: yang di keramik pecah, yang di bantal utuh."""
    _ruang('#dfe9ea', ('#c9a67a', '#9c7548'), 5.5); k, n = mat('keramik', '#f6f7f9', .16, lapis=.8), mat('nat', '#aab3bf', .9)
    kubus((6.4, 5.0, .22), (-4.3, -.6, .11), n, .04); [kubus((2.04, 1.58, .1), (-4.3 + 2.12 * i, -.6 + 1.66 * j, .24), k, .04) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    _telur_pecah((-4.3, -.9, .29), .92); _bantal((4.05, -.6, 1.66), .6, cekung=1.1); _telur((4.05, -.6, 1.02), .92, (.12, .1, 0)); _garis_jatuh(-4.3, -.9, 2.1, 5.2); _garis_jatuh(4.05, -.6, 3.4, 6.3)
    kamera((0, -18.5, 6.2), (0, -.2, 2.75), 37); return dict(terang=.1)
def f11din_telur_utuh():
    """Telur untuk alat telur, 2,4 x 2,8 satuan; dasarnya di z = 0 dan pusat gambarnya di z = 1,06."""
    _telur((0, 0, 0)); return _selesai(2.4, 0, (0, 0, 1.06))
def f11din_telur_ceplok():
    """Telur pecah untuk alat telur, 7,8 x 2,6 satuan; lantainya di 0,9 satuan dari bawah gambar."""
    _telur_pecah((0, 0, 0)); return _selesai(7.8, 16, (0, 0, .4))
def f11din_alas_lantai():
    """Alas keras untuk alat telur, 14 x 3,4 satuan; permukaan atasnya di z = 0, 0,5 satuan dari atas gambar."""
    kubus((13.4, 4, 2.4), (0, 0, -1.5), mat('beton alas', '#a9afba', .9, benjol=.35, frek=9), .1); [kubus((2.6, 3.9, .32), (-5.36 + 2.68 * i, 0, -.16), mat('keramik alas', '#f3f5f8', .16, lapis=.8), .05) for i in range(5)]; return _selesai(14, 8, (0, 0, -1.2))
def f11din_alas_handuk():
    """Handuk terlipat untuk alat telur, seukuran alas lantai."""
    m, n = mat('handuk', '#36a39a', .95, benjol=1, frek=34, jarak=.03), mat('garis handuk', '#f4f5f8', .95, benjol=1, frek=34, jarak=.03)
    for i in range(5): z = -.28 - .55 * i; kubus((12.8 - .3 * (i % 2), 3.9, .53), (.12 * (-1) ** i, 0, z), m, .25, seg=5); [kubus((.5, 3.94, .54), (x, 0, z), n, .25, seg=5) for x in (-4.9, 4.9)]
    return _selesai(14, 8, (0, 0, -1.2))
def f11din_alas_bantal():
    """Bantal untuk alat telur, seukuran alas lantai."""
    _bantal((0, 0, 0), cekung=0); return _selesai(14, 8, (0, 0, -1.2))
def f11din_bola_tembok():
    """Untuk bola-tembok.svg, 360 x 156: bola di dekat tembok sebelum (212, 44) dan sesudah (212, 116) memantul."""
    H = 156; x0 = _di(318, 0, H)[0]; r = random.Random(4); kubus((4.4, 2.2, 15.6), (x0 + 2.2, 0, 0), mat('adukan', '#d8cfc2', .95), 0)
    for j in range(17):
        for i in range(-1, 3): x = x0 + 1.0 + 2.1 * i + (j % 2) * 1.05; a, b = max(x - .98, x0 - .06), min(x + .98, x0 + 4.4); b > a and kubus((b - a, 2.4, .8), ((a + b) / 2, 0, -7.5 + .93 * j), mat(f'bata {r.randrange(3)}', ('#b9573f', '#a84c37', '#c56a4e')[r.randrange(3)], .9, benjol=.5, frek=9), .06)
    for q, y in enumerate((44, 116)): x, z = _di(212, y, H); bola_kaki(2.0, (x, 0, z), .5 + 1.1 * q)
    return _selesai(36, 0)

# ---------- pelajaran 15: melempar tas di angkasa, dua anak di atas es ----------
LEPAS_DEPAN = dict(leher=(-.12, 2.0), tunduk=-.04, siku=((.95, 1.72), (.95, 1.55)), tangan=((1.95, 1.95), (1.95, 1.6)), lutut=((.55, -.95), (.1, -1.05)), kaki=((.25, -2.0), (-.65, -1.8)))
def _antariksawan(sendi, p, rot=(0, 0, 0), s=1):
    """Astronaut berhelm dan bertransel menghadap ke kiri; pinggulnya di titik p."""
    with Kumpul() as g:
        orang(sendi, baju='#eef1f6', celana='#dfe4ec', helm='#f4f6fa', kulit='#e8ecf3', arah=-1); kubus((.66, 1.15, 1.6), (.72, 0, 1.12), mat('ransel antariksa', '#c9d1de', .5, lapis=.3), .14); kubus((.1, .5, .34), (-.42, 0, 1.25), mat('panel baju', '#2f62d9', .4), .04)
    return induk(g.isi, p, rot, s)
def _tas_alat(p, s=1, rot=(0, 0, 0)):
    with Kumpul() as g: kubus((2.2, 1.2, 1.3), (0, 0, 0), mat('tas alat', '#e8562c', .55, lapis=.3), .16); kubus((2.26, 1.24, .16), (0, 0, .28), mat('garis tas', '#f4f5f8', .5), .04); pipa([(-.5, 0, .62), (-.5, 0, .98), (.5, 0, .98), (.5, 0, .62)], .08, mat('pegangan tas', '#2b303b', .5), jenis='POLY'); kubus((.4, .1, .3), (0, -.62, .2), _baja(), .03)
    return induk(g.isi, p, rot, s)
def _modul(p, s=1, rot=(0, 0, 0)):
    """Modul stasiun luar angkasa; pintunya bulat di ujung kiri (sumbunya ke arah x) dan ruang dalamnya terang."""
    with Kumpul() as g:
        w, a, h = mat('dinding modul', '#e9edf3', .4, lapis=.4), mat('tepi modul', '#aeb7c6', .35, logam=.6), mat('panel modul', '#c9d1de', .5); q = (0, pi / 2, 0)
        bubut([(1.5, 0), (2.9, 0), (3.2, .3), (3.2, 9), (0, 9), (0, 8.8), (1.5, 8.8)], w, (0, 0, 0), rot=q); bubut([(1.5, -.12), (1.95, -.12), (1.95, .1), (1.5, .1)], a, rot=q); [bubut([(3.2, z), (3.32, z), (3.32, z + .28), (3.2, z + .28)], a, rot=q) for z in (.6, 4.4, 8.2)]
        bubut([(0, 1.2), (1.5, 1.2)], pijar('ruang terang', '#ffd98a', 2.2), rot=q); [kubus((2.6, .1, .8), (2.6 + 3.8 * i, 3.24 * cos(b) * -1, 3.24 * sin(b)), h, .04, (b - pi / 2 + pi / 2, 0, 0)) for i in (0, 1) for b in (0, .75, -.75)]
        antara((6.4, 0, 3.2), (6.4, 0, 4.6), .1, a); [kubus((2.3, .08, 4.4), (4.6 + 3.6 * i, 0, 7.0), mat('sel surya', '#2450b4', .18, lapis=1), .02) for i in (0, 1)]; kubus((6.2, .1, .14), (6.4, 0, 4.75), a, .02)
        [[kubus((2.34, .1, .05), (4.6 + 3.6 * i, 0, 5.2 + .72 * j), w, 0) for j in range(6)] for i in (0, 1)]
    return induk(g.isi, p, rot, s)
def f11din_lempar_angkasa():
    """Astronaut melempar tas alat ke kiri supaya terdorong ke pintu stasiunnya di kanan."""
    _bumi(-6.5, -10.2, 8.4); _udara(-6.5, -10.2, 8.4)
    with Kumpul() as g: _modul((4.9, -5, 2.0), .62, (0, -.06, .66)); _antariksawan(LEPAS_DEPAN, (.9, -6, 2.0), (0, .38, .25), .56); _tas_alat((-3.3, -6, 3.0), .56, (.3, .5, .4)); [antara((-2.45 + .1 * abs(e), -6, 2.86 + .3 * e), (-1.35 + .1 * abs(e), -6, 2.62 + .3 * e), .025, mat('garis gerak', '#dfe6ff', .5, pijar=.8, alfa=.8)) for e in (-1, 0, 1)]
    for o in g.isi: o.visible_shadow = False
    bintang(700, 260, .34, 3); langit([(-1, '#04060f'), (1, '#0a1226')], .45); matahari((.42, .55, -.72), 4.2, '#fff6e8', .6); lampu((-7, -15, 6), 420, 5, '#cfe0ff', (0, -5, 2)); kamera((0, -19, 2.6), (.3, 0, 1.9), 36); return dict(terang=.15)
def f11din_astronaut_apung():
    """Astronaut untuk alat astronaut, 7 x 7 satuan, menghadap ke kiri dengan tangan ke depan; pusatnya di tengah gambar."""
    _antariksawan(LEPAS_DEPAN, (.35, 0, -.55), (0, .12, .18)); return _selesai(7, 0)
def f11din_tas_alat():
    """Tas alat untuk alat astronaut, 2,8 x 2,4 satuan."""
    _tas_alat((0, 0, -.1), rot=(0, 0, .25)); return _selesai(2.8, 6)
def f11din_pintu_stasiun():
    """Ujung stasiun dengan pintu terbuka untuk alat astronaut, 12 x 17 satuan; pusat pintunya kira-kira 2,6 satuan dari kiri gambar."""
    _modul((-1.8, 0, 0), 1.02, (0, 0, .72)); return _selesai(12, 0)
def f11din_dua_anak_es():
    """Untuk dua-anak-es.svg, 360 x 190: dua anak bersepatu es baru saja saling mendorong. Es di y = 160, kaki anak di x = 112 dan x = 252."""
    H = 190; z0 = _di(0, 160, H)[1]; kubus((36, 7, 1.6), (0, 1.0, z0 - .8), mat('es dua anak', '#cfe8f6', .08, lapis=1, ragam=.35, gelap='#a6d2ea', frek=.7), .08); r = random.Random(3)
    [pipa([(x + 5 * t, y + .25 * sin(3 * t + x), z0 + .01) for t in (0, .33, .66, 1)], .018, mat('gores es', '#ffffff', .4)) for x, y in ((-17, -1.5), (-8, 2.4), (3, -1.9), (10, 1.6), (-3, 3.4))]
    def anak(x, s, q, baju, celana, **k):
        a = _di(x, 0, H)[0]
        with Kumpul() as g:
            orang(dict(leher=(-.12, 1.98), tunduk=0, siku=((.8, 1.65), (.8, 1.5)), tangan=((1.7, 1.75), (1.7, 1.5)), lutut=((.28, -1.0), (-.12, -1.02)), kaki=((.12, -2.05), (-.42, -2.0))), baju, celana, q, **k)
            for i, y in enumerate((-.26, .26)): fx, fz = ((.12, -2.05), (-.42, -2.0))[i]; kubus((1.0, .07, .16), ((fx + .16) * q, y, fz - .42), _baja(), .02); [kubus((.1, .07, .2), ((fx + .16 + e) * q, y, fz - .3), _baja(), .01) for e in (-.3, .3)]
        induk(g.isi, (a, -.6, z0 + 2.56 * s), (0, 0, 0), s)
    anak(112, 1.62, 1, '#2f6fd0', '#2b3550', rambut='#1c1512', kulit='#c08457'); anak(252, 1.36, -1, '#e8562c', '#37415a', rambut='#241812', kulit='#b97b52', kuncir=True); return _selesai(36, 5)

# ---------- pelajaran 16: ayunan Newton, kereta, bola memantul ----------
def f11din_ayunan_newton():
    """Ayunan Newton di atas meja: bola paling kiri diangkat, empat bola lain diam."""
    kubus((80, .4, 40), (0, 13, 12), mat('dinding ayunan', '#d3dbe4', .9), 0); kubus((8, .3, 10), (-9, 12.7, 9), pijar('jendela ayunan', '#f3f8ff', 1.5), 0); [kubus(u, (-9, 12.5, 9), mat('kusen', '#f7f8fa', .5), .04) for u in ((.35, .3, 10.4), (8.4, .3, .35))]; langit([(-1, '#b9c2cc'), (0, '#f1f4f8'), (1, '#dfe8f5')], .7); lampu((9, -6, 9), 520, 5, '#ffe9cf', (0, 0, 2)); kubus((60, 14, .6), (0, 1, -.3), kayu('meja ayunan', '#b98352', '#7a4f2c', .5, 'X', .35, .5), .08); b, c = _baja(), mat('krom', '#d9dee6', .06, logam=1); kubus((9.4, 4.4, .5), (0, 0, .25), kayu('alas ayunan', '#5b3b26', '#2f1d12', .8, 'X', .3, .7), .12)
    for y in (-1.7, 1.7): pipa([(-4.1, y, .4), (-4.1, y, 6.3), (4.1, y, 6.3), (4.1, y, .4)], .13, c, jenis='POLY'); [bola(.13, (x, y, 6.3), c) for x in (-4.1, 4.1)]
    R, L, t = .68, 4.5, mat('benang', '#e8edf4', .5)
    for i in range(5):
        x0 = 1.36 * (i - 2); a = rad(-40) if i == 0 else 0; p = Vector((x0 + L * sin(a), 0, 6.3 - L * cos(a))); bola(R, p, c, seg=96); [antara((x0, y, 6.3), tuple(p + Vector((-sin(a) * R * .9, 0, cos(a) * R * .9))), .022, t) for y in (-1.7, 1.7)]
    [pipa([(-2.72 + L * sin(rad(-q - 7 * u)), 0, 6.3 - L * cos(rad(-q - 7 * u))) for u in (0, .5, 1)], .035, mat('jejak ayunan', '#2f62d9', .5, alfa=.5)) for q in (8, 18, 28)]; _buku_rebah(9.4, 3.4, 0, 6.2, 4.4, 1.0, '#2f7f6f'); _buku_rebah(9.6, 3.4, 1.0, 5.6, 4.2, .8, '#d9534a')
    lampu((-4, -9, 12), 900, 5, '#ffffff', (0, 0, 3)); kamera((-4.4, -17.5, 5.6), (-.5, 0, 3.05), 38, 5, (-1, -.8, 2.4)); return dict(terang=.15)
def _kereta_lab(w):
    kubus((7.0, 2.8, 1.25), (0, 0, 1.45), mat('kereta ' + w, w, .3, lapis=.8), .3, seg=5); [kubus((.5, 1.7, .8), (3.62 * q, 0, 1.45), mat('bantalan', '#2b303b', .7), .14) for q in (-1, 1)]
    for x in (-2.2, 2.2): cakram(x, -1.42, .72, .72, .36, mat('roda lab', '#23262f', .55), .08); cakram(x, -1.62, .72, .3, .2, _baja(), .04)
    return _selesai(8, 0, (0, 0, 1.3))
def f11din_kereta_merah():
    """Kereta untuk alat tumbukan, 8 x 2,8 satuan; rodanya menyentuh z = 0, 0,1 satuan dari bawah gambar."""
    return _kereta_lab('#d9534a')
def f11din_kereta_biru(): return _kereta_lab('#2f62d9')
def _bola_tenis(r, p, alfa=1, putar=0):
    with Kumpul() as g: m = mat(f'bola tenis {alfa}', '#c8dc3c', .85, benjol=.8, frek=40, jarak=.01, alfa=alfa); bola(1, (0, 0, 0), m); pipa([(.75 * cos(t) + .25 * cos(3 * t), .75 * sin(t) - .25 * sin(3 * t), .866 * sin(2 * t)) for t in [2 * pi * i / 48 for i in range(48)]], .05, mat(f'jahitan tenis {alfa}', '#f7f8ef', .8, alfa=alfa), siklik=True)
    return induk(g.isi, p, (.5, putar, .4), r)
def f11din_pantulan():
    """Untuk pantulan.svg, 360 x 200: bola dilepas dari 2 m di (44, 46) dan memantul setinggi 1,28 m lalu 0,82 m. Lantai di y = 176 + 9, 65 satuan SVG tiap meter."""
    H = 200; z0 = _di(0, 185, H)[1]; kubus((36, 4.4, 1.5), (0, .4, z0 - .75), kayu('lantai pantul', '#cfa271', '#96683a', .6, 'X', .35, .4), .05); g = 10; t1 = (2 * 2 / g) ** .5; v = [(2 * g * h) ** .5 for h in (1.28, .8192, .5243)]
    def tinggi(t):
        if t < t1: return 2 - g * t * t / 2
        t -= t1
        for u in v:
            if t < 2 * u / g: return u * t - g * t * t / 2
            t -= 2 * u / g
        return 0
    kunci = [0, t1 + v[0] / g, t1 + 2 * v[0] / g + v[1] / g]
    for t in [.1 * i for i in range(1, 30)]:
        if min(abs(t - k) for k in kunci) > .06: a, z = _di(44 + 105 * t, 176 - 65 * tinggi(t), H); _bola_tenis(.8, (a, .6, z), .3, 2 * t)
    for t in kunci: a, z = _di(44 + 105 * t, 176 - 65 * tinggi(t), H); _bola_tenis(.9, (a, 0, z), 1, 2 * t)
    return _selesai(36, 0)

# ---------- pelajaran 17: biliar dan simpang empat ----------
def f11din_biliar():
    """Meja biliar sesaat setelah bola putih menabrak: bola-bolanya berpencar ke dua arah."""
    f = mat('kain biliar', '#1f8a5b', .95, benjol=.3, frek=60, jarak=.004); k = kayu('bibir meja', '#8a4f2c', '#4e2a15', .7, 'X', .3, .7); d = mat('lubang meja', '#0d0f14', .9); kubus((30, 17, .6), (0, 2.5, -.3), f, 0)
    for y in (11.3, -6.3): kubus((31.6, 1.2, 1.3), (0, y, .15), k, .16); kubus((29, .5, .7), (0, y - .8 * (1 if y > 0 else -1), .3), mat('karet meja', '#17724a', .9), .12)
    for x in (-15.4, 15.4): kubus((1.2, 18.6, 1.3), (x, 2.5, .15), k, .16)
    [silinder(.95, .2, (x, y, .0), d, .02) for x in (-14, 0, 14) for y in (10.2,)]; [bola(.16, (x, 11.3, .84), mat('titik meja', '#f4e6c8', .3)) for x in (-10.5, -7, -3.5, 3.5, 7, 10.5)]
    def b(x, y, w, garis=False): bola(.62, (x, y, .62), mat('bola biliar ' + w, w, .08, lapis=1), seg=72); garis and bola(.625, (x, y, .62), mat('gelang biliar', '#f7f4ea', .08, lapis=1), (1, 1, .52), 72); bola(.2, (x - .12, y - .50, .96), mat('lingkar nomor', '#fbfaf5', .1, lapis=1), (1, .55, .9))
    j = mat('jejak biliar', '#ffffff', .6, pijar=.35, alfa=.5); jejak = lambda p, q: antara((*p, .03), (*q, .03), .07, j)
    jejak((-9.5, -3.6), (-1.5, .2)); jejak((-1.5, .2), (2.0, -2.3)); jejak((-.6, .9), (3.6, 6.6)); b(2.0, -2.3, '#f8f6ef'); b(3.6, 6.6, '#d9343f'); b(-6.2, 5.2, '#f0b429'); b(8.2, 2.6, '#2f62d9'); b(-10.8, 7.6, '#7a3fa8'); b(9.6, 8.2, '#e8762c'); b(-3.6, 8.8, '#1d2430')
    with Kumpul() as g: antara((0, 0, 0), (13, 0, 0), .11, kayu('stik', '#d9a860', '#b07d3c', 1, 'X', .3, .7), .24); antara((-.3, 0, 0), (0, 0, 0), .1, mat('ujung stik', '#4f86d9', .8), .11)
    induk(g.isi, (-10.4, -4.0, .75), (0, -.06, pi + .443)); langit([(-1, '#1a1410'), (0, '#3a2c22'), (1, '#1b1613')], .5); lampu((-4, 1, 11), 1500, 5, '#fff0d2', (-1, 2, 0)); lampu((7, 3, 11), 1100, 4, '#fff0d2', (5, 3, 0)); lampu((0, -16, 7), 260, 6, '#cfdcff', (0, 0, 0)); kubus((80, .4, 40), (0, 26, 8), mat('dinding biliar', '#5b4636', .95), 0)
    kamera((-3.0, -16.5, 9.6), (-1.4, 1.2, .2), 31); return dict(terang=.1)
def f11din_simpang_atas():
    """Simpang empat dari atas untuk alat simpang, 360 x 270: pusatnya di (150, 135), jalannya selebar 60."""
    H = 270; cx, cz = _di(150, 135, H); a, g, t = mat('aspal simpang', '#5f6673', .9, benjol=.25, frek=16), mat('garis simpang', '#f4f5f8', .7), mat('trotoar', '#d4cfc4', .9, benjol=.2, frek=8); kubus((44, 34, .2), (0, 0, -.1), a, 0); r = random.Random(12)
    for q in (-1, 1):
        for p in (-1, 1):
            x0, x1 = (cx + 3, 24) if q > 0 else (-24, cx - 3); y0, y1 = (cz + 3, 18) if p > 0 else (-18, cz - 3); kubus((x1 - x0, y1 - y0, .3), ((x0 + x1) / 2, (y0 + y1) / 2, .1), t, .12); kubus((x1 - x0 - 1.2, y1 - y0 - 1.2, .3), ((x0 + x1) / 2 + .1 * q, (y0 + y1) / 2 + .1 * p, .16), mat('taman simpang', '#86ba62', .95, ragam=.3, gelap='#6c9f4c', frek=1.4), .1)
            for _ in range(7): x, y = r.uniform(x0 + 1.4, x1 - 1.4), r.uniform(y0 + 1.4, y1 - 1.4); s = r.uniform(.6, 1.15); bola(s, (x, y, .3 + s * .5), mat('semak simpang', '#4f8f45', .85, benjol=.8, frek=4, ragam=.6), (1, 1, .8), 24, goyang=.14)
    for i in range(-14, 15):
        if abs(i * 1.8) > 5.4: kubus((1.0, .16, .02), (cx + i * 1.8, cz, .01), g, 0); kubus((.16, 1.0, .02), (cx, cz + i * 1.8, .01), g, 0)
    [(kubus((1.1, .34, .02), (cx + q * 4.1, cz - 2.55 + .73 * i, .012), g, 0), kubus((.34, 1.1, .02), (cx - 2.55 + .73 * i, cz + q * 4.1, .012), g, 0)) for i in range(8) for q in (-1, 1)]
    langit([(-1, '#d9e0ea'), (1, '#ffffff')], .7); matahari((.45, .5, -.75), 2.4, '#fff3e0', 4); kamera_datar(36, 90); return dict(terang=0)
def f11din_mobil_biru():
    """Mobil biru dari atas menghadap ke kanan, 4,4 x 2,4 satuan."""
    _mobil_lengkap('#2f62d9'); return _selesai(4.4, 90)
