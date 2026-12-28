"""IPA Kelas 10 bab 4, Hukum Dasar Kimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna atom mengikuti kebiasaan model molekul."""
from kit import *
from adegan_gerak import _selesai
from adegan_kuadrat import _meja_studio
from adegan_ipa10_ukur import tulis, baja, _lab, _air, _labu
from adegan_ipa10_virus import _studio

ATOM = {'H': ('#f2f4f8', .42), 'O': ('#d9302c', .62), 'C': ('#33373f', .66), 'N': ('#3a62d8', .64), 'S': ('#e8c22a', .8), 'Fe': ('#b8743c', .8)}
def _atom(a, p, s=1): w, r = ATOM[a]; return bola(r * s, p, mat('atom' + a, w, .22, lapis=.8), seg=48)
def _molekul(jenis, pos, rot=(0, 0, 0), s=1):
    """Model bola yang saling menempel; pusatnya di atom tengah."""
    B = {'H2': [('H', -.3, 0), ('H', .3, 0)], 'O2': [('O', -.46, 0), ('O', .46, 0)], 'N2': [('N', -.46, 0), ('N', .46, 0)], 'H2O': [('O', 0, 0), ('H', -.6, -.44), ('H', .6, -.44)], 'CO2': [('C', 0, 0), ('O', -.86, 0), ('O', .86, 0)], 'CO': [('C', -.45, 0), ('O', .45, 0)]}[jenis]
    with Kumpul() as g: [_atom(a, (x, 0, z)) for a, x, z in B]
    return induk(g.isi, pos, rot, s)
def _gelas(x, y, cairan, t=1.5, r=.85, h=2.1):
    with Kumpul() as g: wadah(r, h, .05, kaca(), (x, y, 0), bibir=.08); bubut([(0, .06), (r - .06, .06), (r - .06, t + .05), (0, t)], cairan, (x, y, 0))
    tanpa_bayang(*g.isi)   # supaya isinya tetap terang

# ---------- pelajaran 1 dan 2 ----------
def i10_empat_gelas():
    """Empat gelas: gula larut, tablet berbusa, endapan kuning, dan larutan yang berubah warna."""
    random.seed(5); _gelas(-4.8, 0, mat('air gula', '#cfeaf5', .05, alfa=.4, lapis=1)); [bola(random.uniform(.03, .06), (-4.8 + random.uniform(-.5, .5), random.uniform(-.5, .5), .1 + random.uniform(0, .05)), mat('gula', '#ffffff', .3), seg=8) for _ in range(40)]; antara((-4.7, 0, .3), (-4.15, .2, 3.0), .045, baja('sendok', '#d5dae3', .2)); bola(.2, (-4.72, 0, .32), baja('sendok', '#d5dae3', .2), (1, .7, .4))
    _gelas(-1.6, 0, mat('air tablet', '#bfe3f2', .05, alfa=.4, lapis=1)); silinder(.36, .14, (-1.6, 0, .1), mat('tablet', '#ffb35a', .7), .04); b = mat('gelembung', '#ffffff', .05, alfa=.5, lapis=1); [bola(random.uniform(.03, .1), (-1.6 + random.gauss(0, .28), random.gauss(0, .28), .25 + 1.3 * random.random() ** .7), b, seg=14) for _ in range(150)]; [bola(random.uniform(.05, .12), (-1.6 + .72 * cos(a) * q, .72 * sin(a) * q, 1.56), b, seg=14) for a, q in [(random.uniform(0, 6.28), random.random() ** .5) for _ in range(90)]]
    _gelas(1.6, 0, mat('keruh', '#f6e08a', .1, alfa=.42, lapis=1)); [bola(random.uniform(.07, .16), (1.6 + .62 * q * cos(a), .62 * q * sin(a), .12 + random.uniform(0, .28) * (1.2 - q)), mat('endapan', '#f2b90f', .8), goyang=.3, seg=12) for a, q in [(random.uniform(0, 6.28), random.random() ** .5) for _ in range(170)]]
    _gelas(4.8, 0, mat('ungu', '#c2409f', .05, alfa=.85, lapis=1)); wadah(.3, .75, .04, kaca(), (5.95, -1.3, 0)); bubut([(0, .05), (.25, .05), (.25, .4), (0, .4)], _air('#9fd8f0'), (5.95, -1.3, 0))
    _lab(); kamera((-.4, -12.8, 4.6), (.3, 0, 1.25), 35); return dict(terang=.15)
def i10_model_reaksi():
    """Dua molekul hidrogen dan satu oksigen di kiri, dua molekul air di kanan, di papan kayu."""
    kubus((13.4, 4.6, .3), (0, 0, .15), kayu('papan', '#c08a55', '#8f5f35', .8), .08); [_molekul('H2', (-5.0, y, .3 + .42 * 1.15), (0, 0, r), 1.15) for y, r in ((1.0, .3), (-1.0, -.25))]; _molekul('O2', (-2.5, 0, .3 + .62 * 1.15), (0, 0, .5), 1.15)
    for y, r in ((1.05, .25), (-1.05, -.2)): _molekul('H2O', (3.9, y, .3 + .62 * 1.15), (rad(-70), 0, r), 1.15)
    m = mat('panah', '#2f62d9', .4, lapis=.4); kubus((1.5, .3, .14), (.3, 0, .4), m, .04); jala('mata', [(1.0, -.5, .33), (1.8, 0, .33), (1.0, .5, .33), (1.0, -.5, .47), (1.8, 0, .47), (1.0, .5, .47)], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], m, halus=False)
    _meja_studio('#dfe7ea', '#c7d3d8'); kamera((-.6, -12.0, 7.4), (0, -.1, .4), 36); return dict(terang=.1)

# ---------- cerita Lavoisier ----------
def _bejana(x, y, z, isi='#8d8f98', tutup=True):
    """Bejana kaca berleher bengkok yang tertutup, dengan logam di dasarnya."""
    k = kaca(); bubut([(0, 0), (.6, .05), (1.05, .45), (1.1, .95), (.8, 1.5), (.35, 1.85), (.27, 2.2), (.22, 2.2), (.3, 1.83), (.76, 1.46), (1.05, .95), (1.0, .48), (.58, .1), (0, .05)], k, (x, y, z), sudut=60); pipa([(x, y, z + 2.15), (x, y, z + 2.6), (x + .4, y, z + 3.0), (x + 1.2, y, z + 2.95), (x + 1.9, y, z + 2.5)], .2, mat('leher', '#e4eef5', .04, alfa=.35, lapis=1), isi=True)
    if tutup: bola(.23, (x + 1.92, y, z + 2.47), mat('segel', '#c8372d', .35, lapis=.5))
    [bola(random.uniform(.1, .2), (x + random.uniform(-.5, .5), y + random.uniform(-.4, .4), z + .2), mat('logam' + isi, isi, .35, logam=.8), seg=14) for _ in range(16)]
def i10_retort():
    """Bejana tertutup dipanaskan di atas tungku arang."""
    random.seed(3); b = mat('bata', '#a5543a', .9, benjol=.5, frek=9, ragam=.3)
    for i in range(5):
        for j in range(12): a = 2 * pi * (j + .5 * (i % 2)) / 12; kubus((.78, .42, .36), (1.5 * cos(a), 1.5 * sin(a), .2 + i * .38), b, .04, (0, 0, a + pi / 2))
    [bola(random.uniform(.16, .28), (random.uniform(-1, 1), random.uniform(-1, 1), 1.75 + random.uniform(0, .15)), pijar('bara', random.choice(('#ff5a1f', '#ff8a2a', '#c8320f')), random.uniform(.6, 2.2)), goyang=.4, seg=14) for _ in range(46)]; titik((0, 0, 2.4), 90, '#ff7a30', .4); antara((-1.7, 0, 2.02), (1.7, 0, 2.02), .05, baja()); antara((0, -1.7, 2.02), (0, 1.7, 2.02), .05, baja()); _bejana(0, 0, 2.08)
    kubus((1.0, .7, 1.0), (4.0, .8, .5), kayu('kotak arang', '#7a4f2e', '#553319'), .05); [bola(.24, (3.7 + .3 * i, .6 + .3 * (i % 2), 1.05), mat('arang', '#1c1a1a', .8), goyang=.5, seg=12) for i in range(4)]
    kubus((30, 20, .3), (0, 3, -.15), mat('lantai batu', '#8d867a', .85, benjol=.4, frek=3, ragam=.3), .02); layar('#cbb795', dalam=7); langit([(-1, '#5a4a38'), (0, '#c9ad86'), (1, '#e8dcc4')], .5); lampu((-6, -5, 8), 700, 3, '#ffe2b4', (0, 0, 2)); lampu((6, -4, 5), 180, 3, '#bcd0ff', (0, 0, 2)); kamera((-1.6, -10.4, 5.0), (.6, 0, 2.7), 35); return dict(terang=.1)
def i10_neraca_lavoisier():
    """Neraca teliti: bejana tertutup di satu sisi, anak timbangan di sisi lain, seimbang."""
    random.seed(4); k = mat('kuningan', '#cf9a3c', .28, logam=1); kubus((8.2, 2.6, .4), (0, 0, .2), kayu('alas neraca', '#7a4526', '#4a2714', 1), .08); antara((0, 0, .4), (0, 0, 5.6), .15, k); antara((-3.0, 0, 5.5), (3.0, 0, 5.5), .09, k); bola(.24, (0, 0, 5.6), k); antara((0, -.16, 5.5), (0, -.16, 3.4), .03, k)
    for s in (-1, 1): p = Vector((s * 3.0, 0, 5.5)); [antara(p, p + Vector((1.25 * cos(a), 1.25 * sin(a), -4.2)), .016, k) for a in (.5, 2.6, 4.7)]; bubut([(0, 0), (1.2, .04), (1.4, .16), (1.37, .19), (1.18, .08), (0, .05)], k, p + Vector((0, 0, -4.3)))
    with Kumpul() as g: _bejana(0, 0, 0, '#cfd3da')
    induk(g.isi, (-3.2, 0, 1.28), (0, 0, 0), .82); [silinder(r, h, (3.0 + x, y, 1.27), k, .04) for r, h, x, y in ((.42, .95, -.35, 0), (.32, .7, .42, .15), (.22, .45, .1, -.55))]; [silinder(.09, .18, (3.0 + x, y, 1.27 + h), k, .02) for h, x, y in ((.95, -.35, 0), (.7, .42, .15), (.45, .1, -.55))]
    _meja_studio('#b98a5c', '#8a5f38'); layar('#d9cbb0', dalam=8); kamera((1.0, -12.4, 5.0), (0, 0, 2.95), 40); return dict(terang=.1)
def i10_buku_kimia():
    """Buku terbuka dengan gambar alat laboratorium, pena bulu, dan botol tinta."""
    p = mat('halaman', '#f4ead2', .9)
    for s in (-1, 1): lembar(lambda u, v, s=s: (s * (.05 + 2.9 * u), (v - .5) * 4.0, .18 + .34 * sin(pi * min(1, u * 1.05)) * (1 - .45 * u)), 24, 4, p, tebal=.02); kubus((2.95, 4.05, .2), (s * 1.5, 0, .1), mat('tumpukan', '#e2d3b0', .95), .03)
    kubus((6.2, 4.3, .06), (0, 0, .02), mat('kulit buku', '#6b2f26', .6), .03); t = mat('tinta', '#33302b', .8); z = lambda x: .22 + .34 * sin(pi * min(1, abs(x) / 2.9 * 1.05)) * (1 - .45 * abs(x) / 2.9)
    [kubus((2.1 - (.7 if i % 5 == 4 else 0), .05, .012), (-1.55 - (.35 if i % 5 == 4 else 0), 1.5 - .24 * i, z(-1.55) + .012), t, 0) for i in range(13)]; G = lambda P: pipa([(x, y, z(x) + .015) for x, y in P], .022, t, sisi=2)
    G([(1.0, -.5), (.75, -.1), (.8, .4), (1.15, .75), (1.2, 1.2)]); G([(1.0, -.5), (1.6, -.5), (1.85, -.1), (1.8, .4), (1.45, .75), (1.42, 1.0)]); G([(1.2, 1.2), (1.6, 1.45), (2.3, 1.2), (2.5, .6)]); G([(.7, -.8), (1.95, -.8)]); G([(2.2, .5), (2.75, .5), (2.7, -.4), (2.25, -.4), (2.2, .5)]); [kubus((1.6, .05, .012), (1.6, -1.2 - .22 * i, z(1.6) + .012), t, 0) for i in range(3)]
    wadah(.45, .7, .08, mat('botol tinta', '#24304f', .1, lapis=1, alfa=.85), (4.4, 1.2, 0)); pipa([(4.4, 1.2, .5), (4.7, 1.4, 1.7), (5.3, 1.7, 3.0)], .035, mat('tangkai bulu', '#f2ead8', .6)); lembar(lambda u, v: (4.62 + .75 * u + .35 * (v - .5) * sin(pi * u) ** .6, 1.36 + .36 * u, 1.3 + 1.9 * u - .5 * (v - .5) * sin(pi * u) ** .6), 18, 6, mat('bulu', '#f8f4ea', .8), tebal=.01)
    antara((-4.6, 1.3, 0), (-4.6, 1.3, 1.5), .32, mat('lilin', '#f4ecd6', .5, sss=.4)); bola(.13, (-4.6, 1.3, 1.78), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); titik((-4.6, .9, 2.1), 120, '#ffb65a', .1); _meja_studio('#8a5f38', '#5d3d22'); kamera((-.4, -8.6, 7.0), (.1, .05, .2), 42); return dict(terang=0)

# ---------- pelajaran 3 sampai 8 ----------
def _neraca(x, y, angka, s=1):
    with Kumpul() as g: kubus((3.4, 2.6, .6), (0, 0, .3), mat('neraca', '#eef0f4', .4, lapis=.4), .14); silinder(1.25, .1, (0, .2, .62), baja('piring neraca', '#cfd4dd', .22), .02); kubus((1.7, .04, .4), (0, -1.31, .3), mat('layar', '#b7d3b0', .3), .02); tulis(angka, .34, (0, -1.335, .3), mat('angka', '#1d2a1d', .7))
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def _sabut(pos, w, r=.75, n=60, nyala=False):
    m = baja('sabut' + w, w, .35) if not nyala else mat('sabut hangus', w, .7, logam=.3); random.seed(6); b = pijar('bara sabut', '#ff7a1f', 6)
    for i in range(n): a = [Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, .7))).normalized() * r * random.uniform(.55, 1) for _ in range(5)]; pipa([Vector(pos) + v for v in a], .018, b if nyala and i % 6 == 0 else m, sisi=1)
def i10_sabut_besi():
    """Dua neraca: sabut besi sebelum dibakar dan sesudah dibakar, yang sesudah lebih berat."""
    _neraca(-2.9, 0, '5,0 g', 1.15); _sabut((-2.9, .23, 1.45), '#b9c0cc'); _neraca(2.9, 0, '6,4 g', 1.15); _sabut((2.9, .23, 1.42), '#3a4056', nyala=True); titik((2.9, 0, 1.7), 25, '#ff8a3a', .2)
    _lab(); kamera((-.6, -10.6, 4.4), (0, 0, 1.0), 37); return dict(terang=.1)
def i10_paku():
    """Paku ditimbang di stoples: menghitung dengan menimbang."""
    random.seed(8); _neraca(0, .4, '600 g', 1.5); tanpa_bayang(wadah(1.15, 1.9, .06, kaca(), (0, .7, 1.09), bibir=.07)); m = baja('paku', '#aeb6c4', .3)
    def paku(p, q): p, q = Vector(p), Vector(q); d = (q - p).normalized(); antara(p, q, .045, m, .045, seg=10); antara(p - d * .03, p, .12, m, seg=14); antara(q, q + d * .12, .045, m, .004, seg=10)
    for i in range(130): a, r = random.uniform(0, 6.28), .85 * random.random() ** .5; c = Vector((r * cos(a), .7 + r * sin(a), 1.25 + 1.15 * random.random())); u = Vector((random.gauss(0, 1), random.gauss(0, 1), random.gauss(0, .4))).normalized() * .36; k = min(1, .98 / max(.01, max(((c + s * u).xy - Vector((0, .7))).length for s in (-1, 1)))); c = Vector((c.x * k, .7 + (c.y - .7) * k, c.z)); paku(c - u * k, c + u * k)
    for x, y, r in ((3.6, -.9, .4), (4.1, .1, 1.2), (3.4, .6, -.5), (-3.7, -.8, 2.4), (-4.2, .4, .2)): paku((x - .5 * cos(r), y - .5 * sin(r), .06), (x + .5 * cos(r), y + .5 * sin(r), .06))
    _lab(); kamera((-.5, -10.6, 5.0), (0, .2, 1.45), 42); return dict(terang=.1)
def _bukit(x, y, r, h, m, benih=1): return bola(1, (x, y, .0), m, (r, r, h), 64, goyang=.12, frek=3)
def i10_besi_belerang():
    """Serbuk besi, serbuk belerang, dan hasil reaksinya di tiga cawan."""
    p = mat('cawan porselen', '#f7f7fb', .25, lapis=.8); s = lambda w, w2: mat('serbuk' + w, w, .9, benjol=1, frek=70, jarak=.04, ragam=.4, gelap=w2)
    for x, m, r in ((-4.0, s('#8d929c', '#5d626c'), 1.05), (0, s('#f2cf2a', '#d1a814'), 1.05), (4.2, s('#3d3a3a', '#1e1c1c'), 1.2)): bubut([(0, .02), (.9, .02), (1.5, .28), (1.72, .5), (1.68, .54), (1.42, .34), (.86, .1), (0, .1)], p, (x, 0, 0)); bola(1, (x, 0, .2), m, (r, r, .62), 64, goyang=.12, frek=3)
    m = mat('tanda', '#24304f', .5); [kubus(u, q, m, .03) for u, q in (((.7, .16, .12), (-2.0, 0, .3)), ((.16, .7, .12), (-2.0, 0, .3)), ((.8, .16, .12), (2.0, 0, .3)))]; jala('mata panah', [(2.3, -.32, .24), (2.75, 0, .24), (2.3, .32, .24), (2.3, -.32, .36), (2.75, 0, .36), (2.3, .32, .36)], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], m, halus=False)
    _lab(); kamera((-.4, -11.6, 5.6), (.2, 0, .4), 36); return dict(terang=.1)
def i10_dua_oksida():
    """Model karbon monoksida dan karbon dioksida berdampingan."""
    k = kayu('dudukan', '#a8703f', '#6b4123', 1, 'X', .4, .3)
    for x in (-3.0, 3.0): silinder(.8, .16, (x, 0, 0), k, .04); silinder(.05, 1.5, (x, 0, .12), baja())
    _molekul('CO', (-3.0, 0, 2.3), (0, 0, .25), 1.7); _molekul('CO2', (3.0, 0, 2.3), (0, 0, -.2), 1.7); _studio('#e4e9f3', '#c3cde0'); kamera((0, -12.4, 3.4), (.1, 0, 1.75), 35); return dict(terang=.1)
def i10_balon():
    """Tiga balon yang sama besar, masing-masing diikat pada pemberat."""
    for x, w, z in ((-3.4, '#2f7fe0', 3.6), (0, '#e8503a', 3.6), (3.4, '#35a86a', 3.6)):
        m = mat('balon' + w, w, .18, lapis=1, sss=.35); bola(1.42, (x, 0, z), m, (1, 1, 1.14), 64); bubut([(.05, 0), (.2, -.12), (.17, -.16), (0, -.05)], m, (x, 0, z - 1.6)); pipa([(x, 0, z - 1.7), (x + .12, 0, z - 2.3), (x - .1, 0, z - 2.9), (x, 0, .5)], .018, mat('tali balon', '#f2f2ee', .8)); kubus((.7, .7, .5), (x, 0, .25), mat('pemberat', '#3a4150', .4, lapis=.4), .08)
    _studio('#e8edf5', '#c3cde0'); kamera((-.6, -14, 4.0), (0, 0, 2.6), 40); return dict(terang=.1)
def i10_tanur():
    """Besi cair dituang dari kuali ke cetakan di pabrik."""
    random.seed(2); g = mat('besi gelap', '#3a3d46', .6, logam=.5, benjol=.3, frek=6); c = pijar('besi cair', '#ff7a18', 2.6); w = pijar('besi cair terang', '#ffa030', 3.6)
    with Kumpul() as k: bubut([(0, 0), (1.3, .05), (1.7, .5), (1.95, 2.6), (2.1, 2.65), (2.1, 2.8), (1.8, 2.8), (1.55, .6), (0, .3)], g); silinder(1.72, .08, (0, 0, 2.2), c, .01); [antara((s * 1.9, 0, 1.8), (s * 2.5, 0, 1.8), .22, g) for s in (-1, 1)]
    induk(k.isi, (-1.9, .6, 3.0), (0, rad(38), 0), 1); [antara((s, .6 + t, 4.9), (s, .6 + t, 9), .09, g) for s, t in ((-1.2, -2.0), (-1.2, 2.0))]
    pipa([(.75, .6, 4.1), (1.35, .6, 3.8), (1.75, .6, 2.9), (1.85, .6, 1.2)], .2, w, ujung=lambda t: 1.2 - .45 * t); kubus((3.4, 2.4, 1.1), (2.2, .6, .55), g, .1); kubus((2.6, 1.6, .06), (2.2, .6, 1.1), c, .02); [bola(random.uniform(.02, .05), (1.85 + random.gauss(0, .8), .6 + random.gauss(0, .5), 1.3 + abs(random.gauss(0, .8))), pijar('percik', '#ffc060', 6), seg=6) for _ in range(90)]
    [kubus((1.6, 1.0, .5), (5.6, -.6 + 1.3 * i, .25), pijar('batang' + str(i), h, q), .08) for i, (h, q) in enumerate((('#a8280f', .8), ('#d9481a', 1.6)))]; titik((1.8, -.4, 2.6), 500, '#ff9a40', .5); titik((-.6, -1, 5.4), 260, '#ff8a30', .5)
    kubus((40, 30, .3), (0, 6, -.15), mat('lantai pabrik', '#4a4a50', .6, benjol=.3, frek=3, ragam=.3), .02); [kubus((.6, .6, 12), (x, 9, 6), g, .04) for x in (-9, -4.5, 0, 4.5, 9)]; [kubus((24, .5, .5), (0, 9, z), g, .04) for z in (4, 8.2)]; langit([(-1, '#15161c'), (0, '#2a2f3c'), (1, '#4a5570')], .5); lampu((-7, -7, 9), 1500, 5, '#b4c6ff', (0, 0, 2)); lampu((8, -6, 6), 500, 4, '#ffd0a0', (2, 0, 2)); kamera((-1.4, -12.4, 5.2), (1.0, .4, 2.9), 38); return dict(terang=.1)

# ---------- gambar alat timbang ----------
def i10_neraca_alat():
    """Neraca digital dari depan, 20 × 6 satuan; layarnya kosong, angkanya ditulis kode."""
    kubus((18, 9, 4.2), (0, 0, -.6), mat('neraca', '#e6e9ef', .4, lapis=.4), .5); kubus((7.4, .1, 2.3), (0, -4.55, -.6), mat('layar', '#b7d3b0', .3), .08); kubus((14.5, 7.5, .55), (0, 0, 2.1), baja('piring', '#c3cad6', .28), .2); return _selesai(20, 0)
def i10_toples_alat():
    """Stoples kaca dari depan, 14 × 15 satuan, tanpa tutup."""
    g = mat('kaca toples', '#cfe2ee', .05, alfa=.18, lapis=1); t = mat('tepi toples', '#8fb2cc', .2, lapis=.8); kubus((11.4, 1, 12.6), (0, .6, -.4), g, .3); pipa([(-5.2, 0, 6.6), (-5.2, 0, 5.8), (-6.0, 0, 5.0), (-6.0, 0, -6.2), (-5.4, 0, -6.9), (5.4, 0, -6.9), (6.0, 0, -6.2), (6.0, 0, 5.0), (5.2, 0, 5.8), (5.2, 0, 6.6)], .22, t, jenis='POLY'); kubus((.5, .4, 7), (-4.7, -.4, -.6), mat('kilau', '#ffffff', .1, alfa=.5), .2); return _selesai(14, 0)
def i10_isi_toples():
    """Tiga sel 10 × 6: sabut besi, sabut hangus, dan air dengan tablet."""
    for x, w, n in ((-10, '#b9c0cc', False), (0, '#3a4056', True)): _sabut((x, 0, 0), w, 2.7, 90, n)
    [setattr(o.data, 'bevel_depth', .075) for o in kol.objects if o.type == 'CURVE']; kubus((9.6, .8, 5.0), (10, 0, -.4), mat('air toples', '#8fcbe8', .1, alfa=.55, lapis=1), .3); kubus((2.6, 1, .9), (10, -.6, -2.3), mat('tablet', '#ffa84a', .7), .3); random.seed(3); [bola(random.uniform(.12, .32), (10 + random.gauss(0, 1.1), -.8, -1.6 + 3.5 * random.random()), mat('gelembung', '#ffffff', .1, alfa=.75, lapis=1), seg=14) for _ in range(46)]; return _selesai(30, 0)
