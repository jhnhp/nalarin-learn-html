"""Kimia Kelas 11 bab 2, Ikatan Kimia. Warna atom sama dengan bab Kimia yang lain; elektron biru, dan jingga kalau asalnya dari atom pasangannya."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, lebur
from adegan_gerak import cakram, cincin, kapsul
from adegan_kuadrat import _dalam, _meja_studio
from adegan_f11_kalor import tulis, _baja

BIRU, JINGGA, HIJAU, MERAH = '#2f62d9', '#f0a02e', '#37a06b', '#d9493a'
ATOM = {'H': ('#f2f4f8', .42), 'C': ('#33373f', .66), 'N': ('#3a62d8', .64), 'O': ('#d9302c', .62), 'F': ('#8fce5a', .58), 'Cl': ('#3a9f47', .8), 'S': ('#e8c22a', .8), 'P': ('#ee8a2c', .82), 'Na': ('#8a5bd0', .78), 'B': ('#eaa49c', .68), 'Br': ('#9c3b22', .88), 'I': ('#5b2d82', 1.0)}
def _atom(a, p, s=1, seg=48): w, r = ATOM[a]; return bola(r * s, p, mat('atom' + a, w, .22, lapis=.8), seg=seg)
def _elektron(p, r=.17, w=BIRU): return bola(r, p, mat('elektron' + w, w, .2, lapis=.8), seg=32)

# ---------- pelajaran 1: oktet dan duplet ----------
SUDUT = [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]
def _kubus_lewis(pos, s, warna_sudut, rot=0):
    """Atom kubus: kerangka kayu tipis, dan bola elektron di sudut yang terisi (None = kosong)."""
    r = Matrix.Rotation(rot, 3, 'Z'); P = [Vector(pos) + r @ (Vector(v) * s / 2) for v in SUDUT]; k = mat('rusuk', '#8a6a48', .55, lapis=.2)
    for i in range(8):
        for j in range(i): (Vector(SUDUT[i]) - Vector(SUDUT[j])).length < 2.1 and antara(P[i], P[j], s * .022, k, seg=12)
    kubus((s * .97,) * 3, pos, mat('isi kubus', '#ffe9c4', .25, lapis=.5, alfa=.1), .01, (0, 0, rot)); [_elektron(P[i], s * .125, w) for i, w in enumerate(warna_sudut) if w]; return P
def _kertas(w, h, pos=(0, 0, 0), rot=0): return kubus((w, h, .03), (pos[0], pos[1], pos[2] + .015), mat('kertas memo', '#f3e8cf', .9, benjol=.12, frek=20), .02, (0, 0, rot))
def k11i_neon():
    """Lampu neon berbentuk huruf Ne di dinding gelap, di depannya toples berisi potongan natrium di dalam minyak."""
    d = mat('dinding neon', '#27304f', .85, benjol=.25, frek=14, ragam=.25); kubus((40, .4, 24), (0, 3.2, 8), d, 0); kubus((40, 14, .5), (0, -2, -.25), kayu('meja neon', '#7a4a2c', '#4f2d1a', .5, 'X', .35, .4), .05)
    g = pijar('gas neon', '#ff4a1c', 9); x0, z0 = -4.5, 1.75; N = [(x0, 2.75, z0), (x0, 2.75, z0 + 3.4), (x0 + 2.2, 2.75, z0), (x0 + 2.2, 2.75, z0 + 3.4)]; [antara(p, q, .12, g, seg=20) for p, q in zip(N, N[1:])]; [bola(.12, p, g, seg=20) for p in N]
    xe, ze, r = x0 + 4.2, z0 + 1.08, 1.08; E = [(xe - r, 2.75, ze), (xe + r, 2.75, ze)] + [(xe + r * cos(a), 2.75, ze + r * sin(a)) for a in [rad(12 + 26.5 * i) for i in range(12)]]; antara(E[0], E[1], .12, g, seg=20); pipa(E[1:], .12, g); [bola(.12, p, g, seg=20) for p in (E[0], E[1], E[-1])]
    for x, z in ((x0, z0 + 2.9), (x0 + 2.2, z0 + .7), (xe, ze - 1.05), (xe, ze + r)): antara((x, 3.0, z), (x, 2.62, z), .05, mat('penjepit', '#c7cede', .3, logam=.8), seg=12); cincin(x, 2.75, z, .17, .035, mat('penjepit', '#c7cede', .3, logam=.8))
    titik((x0 + 1.2, 1.4, z0 + 1.8), 210, '#ff6a35', .8); titik((xe, 1.4, ze), 170, '#ff6a35', .7)
    xt, yt = 4.1, -.4; wadah(1.55, 3.3, .07, kaca_jernih('toples', '#d8e6f0', .5), (xt, yt, 0), bibir=.1); bubut([(0, .08), (1.46, .08), (1.46, 2.6), (0, 2.6)], cairan('minyak', '#ffd98a', .22, .03), (xt, yt, 0)); random.seed(5); m = mat('natrium', '#eef0f4', .42, logam=.55, benjol=.3, frek=5)
    for x, y, z, s, a in ((-.62, .1, .5, .82, .3), (.5, -.35, .46, .76, 1.0), (.2, .62, .48, .8, .6), (-.2, -.1, 1.2, .78, .15), (.66, .3, 1.16, .66, .8)): kubus((s, s * .92, s * .86), (xt + x, yt + y, z), m, .07, (random.uniform(-.2, .2), random.uniform(-.2, .2), a))
    silinder(1.62, .5, (xt, yt, 3.32), mat('tutup toples', '#2d3344', .4, lapis=.4), .08); kubus((1.5, .04, .8), (xt, yt - 1.6, 2.35), mat('label', '#f7f3e6', .8), .02); tulis('Na', .62, (xt, yt - 1.625, 2.35), '#3b2a63')
    langit([(-1, '#1a2036'), (0, '#3a4670'), (1, '#6c7bb0')], .5); lampu((6.5, -8, 5), 760, 2.5, '#fff1dc', (xt, 0, 1.2)); lampu((8.5, 1.5, 3.5), 240, 2, '#ffe6bd', (xt, yt, 1.2)); lampu((-7, -7, 6), 110, 5, '#c5d3ff', (-2, 0, 2)); kamera((.35, -13.6, 4.0), (.35, 0, 2.55), 38); return dict(terang=.1)
def k11i_kubus():
    """Lembar catatan dengan delapan atom kubus: sudutnya terisi satu sampai delapan elektron."""
    _kertas(12.6, 8.2, rot=.03)
    for n in range(8): x, y = -4.2 + 2.8 * (n % 4), 2.0 - 3.9 * (n // 4); _kubus_lewis((x, y, .75), 1.3, [BIRU if i < n + 1 else None for i in range(8)], .42)
    _meja_studio('#b98a5c', '#8a5f38'); kamera((0, -10.4, 12.6), (0, -.25, .3), 41); return dict(terang=.1)
def k11i_dua_kubus():
    """Dua atom kubus berbagi satu rusuk, jadi dua elektron dipakai bersama."""
    s = 2.3; B, J = BIRU, JINGGA; _kubus_lewis((-s / 2 ** .5, 0, 1.5), s, [B, B, B, B, B, J, B, B], pi / 4); _kubus_lewis((s / 2 ** .5, 0, 1.5), s, [J, J, J, None, J, J, J, None], pi / 4)
    _kertas(10.2, 6.4, rot=-.04); _meja_studio('#b98a5c', '#8a5f38'); lampu((0, -5, 5), 160, 3, '#ffffff', (0, 0, 1.5)); kamera((.7, -10.2, 5.4), (0, 0, 1.4), 39); return dict(terang=.1)
def k11i_titik():
    """Dua ubin huruf Cl dengan bola sebagai elektron: tiga pasang di sekeliling masing-masing, dan sepasang di tengah."""
    u = mat('ubin huruf', '#f6efe0', .4, lapis=.4)
    for x, w in ((-1.95, BIRU), (1.95, JINGGA)):
        kubus((2.0, 2.0, .42), (x, 0, .21), u, .12); tulis('Cl', 1.35, (x, -.02, .43), '#2b7a38', (0, 0, 0)); s = -1 if x < 0 else 1
        [_elektron((x + d, q * 1.42, .2), .2, w) for d in (-.32, .32) for q in (-1, 1)]; [_elektron((x + s * 1.42, d, .2), .2, w) for d in (-.32, .32)]
    _elektron((0, .34, .2), .2, BIRU); _elektron((0, -.34, .2), .2, JINGGA); kubus((9.6, 5.2, .1), (0, 0, -.02), kayu('papan huruf', '#9a6b45', '#6f4629', .8), .06); _meja_studio('#d9c4a4', '#b99a70'); kamera((0, -5.6, 7.2), (0, -.05, .15), 40); return dict(terang=.1)

# ---------- pelajaran 2 dan 3: ikatan ion ----------
def _lab_gelap(a='#2b3550', b='#9aa7c4'):
    """Meja laboratorium berwarna gelap, supaya nyala dan kaca terlihat."""
    kubus((40, 14, .5), (0, -1, -.25), mat('meja lab', '#3a4258', .35, lapis=.4), .05); kubus((40, .4, 24), (0, 5.2, 8), mat('dinding lab', a, .9), 0); langit([(-1, '#1c2338'), (0, b), (1, '#e3eaff')], .45); lampu((-7, -7, 9), 620, 3.5, '#fff1dc', (0, 0, 1.4)); lampu((8, -5, 6), 240, 5, '#cfe0ff', (0, 0, 1.4))
def k11i_garam():
    """Natrium menyala di dalam tabung gas klorin; di sebelahnya semangkuk garam dapur dan sendok kayu."""
    random.seed(8); x = -2.6; wadah(1.75, 4.9, .07, kaca_jernih('tabung klorin', '#d8e6f0', .55), (x, 0, 0), bibir=.1); bubut([(0, .08), (1.66, .08), (1.66, 4.4), (0, 4.4)], cairan('gas klorin', '#cfe06a', .2, .3), (x, 0, 0)); silinder(1.85, .12, (x, 0, 4.96), kaca_jernih('tutup kaca', '#d8e6f0', .5), .04)
    b = _baja('#aab1bd', .3); antara((x, 0, 6.4), (x, 0, 1.75), .05, b); bubut([(0, 0), (.42, .02), (.55, .28), (.5, .3), (.38, .08), (0, .06)], b, (x, 0, 1.45)); bola(.3, (x, 0, 1.72), pijar('natrium menyala', '#ffd23a', 14), goyang=.3, seg=20); [bola(r, (x + dx, 0, 1.72 + dz), pijar('api natrium', '#ff9a1f', k), (1, 1, 1.6), seg=20) for r, dx, dz, k in ((.24, .02, .42, 7), (.15, -.05, .85, 4), (.08, .05, 1.2, 3))]; titik((x, -.6, 2.1), 420, '#ffb23a', .4); kepulan(x, 0, 2.6, 1.7, .5, '#ffffff', 12, (.1, 0), .3, 4)
    xg = 3.3; bubut([(0, 0), (.9, 0), (1.0, .1), (1.75, .75), (2.05, 1.35), (1.93, 1.4), (1.62, .82), (.9, .2), (0, .18)], kayu('mangkuk garam', '#a8703f', '#6b4123', 1.4), (xg, -.2, 0)); g = mat('garam dapur', '#f7f9fc', .55, benjol=.5, frek=60, jarak=.03); bola(1.72, (xg, -.2, 1.27), g, (1, 1, .34), seg=96, goyang=.05, frek=3)
    k = mat('butir garam', '#ffffff', .15, lapis=.8); [kubus((s, s, s), (xg + r * cos(a), -.2 + r * sin(a) * .8, .03 + s / 2), k, .008, (0, 0, a)) for a, r, s in [(random.uniform(-2.9, -.2), random.uniform(2.1, 2.9), random.uniform(.05, .1)) for _ in range(46)]]
    w = kayu('sendok garam', '#d3a269', '#a97842', 1.2); antara((xg + .5, -.5, 1.85), (xg + 2.3, .5, 3.4), .1, w); bola(.42, (xg + .35, -.6, 1.74), w, (1, .8, .45), rot=(0, -.7, .4)); _lab_gelap(); kamera((.3, -14.6, 5.0), (.3, 0, 2.55), 38); return dict(terang=.1)
def _kristal(u, pos, rot=(0, 0, 0)): return kubus(u, pos, mat('halit', '#eef4fb', .08, lapis=1, tembus=.72, ior=1.54, benjol=.05, frek=5), .035, rot)
def k11i_palu():
    """Bongkahan garam bening yang terbelah rata, serpihannya, dan sebuah palu."""
    random.seed(12); _kristal((1.7, 2.3, 2.3), (-2.35, .3, 1.15), (0, 0, .12)); _kristal((1.35, 2.3, 2.3), (-.35, .1, 1.15), (0, 0, -.1)); _kristal((1.0, 1.0, .8), (.95, -1.5, .4), (0, 0, .5)); _kristal((.7, .9, .6), (-2.6, -1.9, .3), (0, 0, -.4)); _kristal((.5, .5, .45), (-.6, -2.0, .22), (0, 0, .9))
    [_kristal((s, s * random.uniform(.6, 1), s * .7), (random.uniform(-3.6, 1.9), random.uniform(-2.9, -1.4), s * .35), (0, 0, random.uniform(0, 3))) for s in [random.uniform(.08, .26) for _ in range(30)]]
    b = _baja('#8f97a6', .3); w = kayu('gagang palu', '#b9824d', '#7d5230', 1.2)
    with Kumpul() as h:
        antara((0, 0, 0), (0, 0, 4.6), .2, w, .16); kubus((.6, .8, .62), (0, 0, 4.75), b, .06); antara((0, -.35, 4.75), (0, -1.0, 4.75), .33, b, .36, tumpul=.05); antara((0, -1.0, 4.75), (0, -1.22, 4.75), .44, b, tumpul=.05); antara((0, .35, 4.75), (0, 1.35, 4.75), .3, b, .09, tumpul=.03)
    induk(h.isi, (7.3, -.2, .25), (0, rad(-87), rad(14))); _meja_studio('#7f8aa0', '#5f6a80'); lampu((-2, 6, 4), 520, 3, '#dfeaff', (-1, 0, 1)); kamera((.55, -11.6, 5.2), (.55, 0, .95), 40); return dict(terang=.1)

# ---------- pelajaran 4 dan 5: ikatan kovalen dan struktur Lewis ----------
ATOM['Ar'] = ('#3fa9b5', .72)
def _studio(w, dalam=7):
    """Studio polos: lantai yang melengkung menjadi dinding, dengan lampu yang sama seperti _meja_studio."""
    layar(w, dalam=dalam); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 10), 1100, 3.5, '#fff0d8', (0, 1, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0))
def _pasangan(a, p, arah, s=1):
    """Molekul dua atom sejenis yang saling menempel, pusatnya di p."""
    d = Vector(arah).normalized() * ATOM[a][1] * .74 * s; _atom(a, Vector(p) + d, s); _atom(a, Vector(p) - d, s)
def k11i_udara():
    """Sekotak udara yang diperbesar: pasangan nitrogen dan oksigen, dan satu atom argon."""
    k = kaca_jernih('kotak udara', '#cfe2f5', .35); kubus((9.6, 4.2, 5.2), (0, 0, 2.7), k, .06); t = mat('rusuk kotak', '#7f94b8', .3, lapis=.6)
    for x in (-4.8, 4.8):
        for y in (-2.1, 2.1): antara((x, y, .1), (x, y, 5.3), .05, t)
    for z in (.1, 5.3): [antara((-4.8, y, z), (4.8, y, z), .05, t) for y in (-2.1, 2.1)]; [antara((x, -2.1, z), (x, 2.1, z), .05, t) for x in (-4.8, 4.8)]
    for a, p, v in (('N', (-3.7, -.4, 4.3), (1, .2, .5)), ('N', (-1.4, .3, 1.1), (1, .3, -.3)), ('O', (-3.6, -.6, 1.6), (.6, .2, 1)), ('N', (-1.0, -.5, 3.5), (.3, .4, 1)), ('N', (1.3, .6, 4.4), (1, .2, -.2)), ('O', (3.6, -.3, 3.9), (1, .4, .6)), ('N', (3.4, .4, 1.3), (.8, .2, .6)), ('N', (1.2, -.6, 2.2), (1, .1, .9))): _pasangan(a, p, v, .86)
    _atom('Ar', (.35, -1.1, .95), .95); _studio('#c3d3e8', 8); kamera((1.6, -14.8, 5.0), (0, 0, 2.6), 41); return dict(terang=.15)
def k11i_semprot():
    """Botol pembersih tangan bertuas dan kaleng semprot yang mengeluarkan kabut halus."""
    x = -3.0; bubut([(0, 0), (1.05, 0), (1.12, .1), (1.12, 2.7), (.95, 3.05), (.42, 3.2), (.42, 3.5), (0, 3.5)], mat('botol bening', '#d6eef4', .08, lapis=1, tembus=.55), (x, 0, 0), sudut=60); bubut([(0, .08), (1.0, .08), (1.0, 2.35), (0, 2.35)], cairan('cairan etanol', '#8fd6e6', .55, .03), (x, 0, 0)); p = mat('tuas putih', '#f5f7fa', .3, lapis=.6); silinder(.5, .5, (x, 0, 3.45), p, .05); antara((x, 0, 3.9), (x, 0, 4.35), .12, p); kubus((1.5, .5, .24), (x + .42, 0, 4.42), p, .1); antara((x + 1.1, 0, 4.36), (x + 1.16, 0, 4.12), .08, p); kubus((1.5, .05, 1.2), (x, -1.12, 1.45), mat('label etanol', '#ffffff', .6), .05); tulis('ETANOL', .3, (x, -1.16, 1.45), '#1f6f86')
    x = 1.6; m = mat('kaleng biru', '#3f6fd0', .25, logam=.55, lapis=.7); silinder(.95, 3.5, (x, 0, .1), m, .06); silinder(.99, .12, (x, 0, 0), _baja(), .04); bubut([(.95, 0), (.9, .12), (.5, .45), (.36, .5), (0, .5)], _baja(), (x, 0, 3.6)); silinder(.3, .42, (x, 0, 4.05), mat('kepala semprot', '#f5f7fa', .35, lapis=.5), .08); cakram(x + .02, -.3, 4.26, .05, .04, mat('lubang semprot', '#22262f', .6), .01); silinder(.965, 1.5, (x, 0, 1.15), mat('label kaleng', '#f3c13a', .5, lapis=.3), .01); [silinder(.97, .09, (x, 0, z), mat('garis kaleng', '#ffffff', .5), .01) for z in (1.32, 2.4)]
    k = mat('titik kabut', '#ffffff', .4); random.seed(3)
    for _ in range(2600): t = random.random() ** .72; b = .03 + t * .6; bola(random.uniform(.008, .024), (x + .36 + t * 4.6, random.gauss(0, b), 4.27 + random.gauss(0, b) - .25 * t * t), k, seg=6)
    _studio('#6f8db3', 7); kamera((.6, -14.2, 4.3), (.6, 0, 2.5), 39); return dict(terang=.1)

# ---------- pelajaran 6 dan 7: ikatan koordinasi dan penyimpangan oktet ----------
def k11i_knalpot():
    """Pantat mobil di garasi yang pintunya tertutup; asap tipis keluar dari knalpot dan memenuhi lantai."""
    from adegan_f11_dinamika_melingkar import _pantat_mobil
    with Kumpul() as g: _pantat_mobil('#3f6fd0')
    induk(g.isi, (-1.2, 1.2, 0), (0, 0, rad(-16)), 2.5); b = _baja('#c3c9d4', .2); antara((-.35, .2, .58), (-.62, -1.75, .58), .21, b); cakram(-.625, -1.79, .58, .165, .04, mat('lubang knalpot', '#15171c', .9), .01)
    kepulan(-.45, -2.0, .6, .75, .3, '#e4e8ef', 9, (6.2, -.5), .2, 5)
    kubus((30, 16, .4), (0, 0, -.2), mat('lantai garasi', '#8a8f99', .8, benjol=.15, frek=8), .02); d = mat('dinding garasi', '#cfc6b4', .9); kubus((30, .3, 12), (0, 5.4, 6), d, 0)
    p = mat('pintu garasi', '#b9c0cc', .45, logam=.4); [kubus((9.5, .16, .62), (-1.2, 5.15, .35 + i * .66), p, .06) for i in range(9)]; kubus((10.1, .24, .3), (-1.2, 5.1, 6.25), _baja('#6f7787', .4), .04); [kubus((.3, .24, 6.4), (-1.2 + q * 5.0, 5.1, 3.1), _baja('#6f7787', .4), .04) for q in (-1, 1)]
    w = kayu('rak garasi', '#a77b4c', '#7a5632', 1.2); [kubus((2.6, .9, .12), (6.6, 4.7, z), w, .02) for z in (1.6, 3.2)]; [kubus((.14, .8, 3.3), (6.6 + q * 1.25, 4.7, 1.65), w, .02) for q in (-1, 1)]; [silinder(.32, h, (x, 4.6, z), mat('kaleng rak ' + c, c, .4, lapis=.5), .04) for x, h, z, c in ((5.9, .8, 1.66, '#d9583b'), (6.7, .6, 1.66, '#3b8f6a'), (7.3, .75, 1.66, '#e0b23c'), (6.2, .7, 3.26, '#5b6bb8'), (7.1, .55, 3.26, '#b9bfca'))]
    langit([(-1, '#2a2f3b'), (0, '#8b94a6'), (1, '#c8d2e4')], .35); lampu((1, -2, 7.5), 700, 1.2, '#ffe6bf', (0, 1, 0)); lampu((-7, -8, 6), 260, 4, '#dbe6ff', (0, 0, 1)); kamera((3.4, -12.6, 3.6), (.9, .4, 1.75), 40); return dict(terang=.1)
def k11i_perahu():
    """Akuarium kaca berisi gas yang tidak terlihat; perahu aluminium foil mengapung di tengahnya."""
    k = kaca_jernih('akuarium', '#dcecf7', .3); t = mat('bingkai akuarium', '#2c3650', .35, lapis=.6); L, W, T = 4.2, 1.9, 4.4
    [kubus((2 * L, .07, T), (0, q * W, T / 2 + .1), k, .01) for q in (-1, 1)]; [kubus((.07, 2 * W, T), (q * L, 0, T / 2 + .1), k, .01) for q in (-1, 1)]; kubus((2 * L + .2, 2 * W + .2, .16), (0, 0, .08), t, .04)
    for z in (.2, T + .1): [antara((-L, q * W, z), (L, q * W, z), .07, t) for q in (-1, 1)]; [antara((q * L, -W, z), (q * L, W, z), .07, t) for q in (-1, 1)]
    [antara((p * L, q * W, .1), (p * L, q * W, T + .1), .07, t) for p in (-1, 1) for q in (-1, 1)]
    kubus((2 * L - .12, 2 * W - .12, 2.0), (0, 0, 1.18), mat('gas SF6', '#9db9f2', .05, alfa=.13), .01)
    a = mat('aluminium foil', '#dfe4ec', .24, logam=.95, benjol=.5, frek=9, jarak=.03); z0 = 2.02; n = 24; v, f = [], []
    for i in range(n + 1):
        u = -1 + 2 * i / n; x = 1.65 * u; lebar = .72 * (1 - abs(u) ** 2.6) + .015; dasar = -.42 + .5 * abs(u) ** 3; puncak = .34 + .32 * abs(u) ** 2.4
        v += [(x, -lebar, puncak), (x * .96, -lebar * .55, dasar), (x * .96, lebar * .55, dasar), (x, lebar, puncak)]
    for i in range(n): b = 4 * i; f += [(b + j, b + j + 1, b + j + 5, b + j + 4) for j in range(3)]
    o = jala('perahu foil', v, f, a, (-.5, -.1, z0 + .1), (rad(3), rad(-4), rad(-12)), sudut=30); m = o.modifiers.new('tebal', 'SOLIDIFY'); m.thickness = .035
    s = mat('tabung gas', '#5d6fa8', .35, logam=.3, lapis=.6); silinder(.72, 3.1, (6.5, .4, 0), s, .12); bola(.72, (6.5, .4, 3.05), s, (1, 1, .55)); silinder(.2, .5, (6.5, .4, 3.35), _baja('#b59a55', .3), .03); kubus((.7, .14, .14), (6.5, .4, 3.9), _baja('#b59a55', .3), .04); pipa([(6.2, .4, 3.62), (5.6, .2, 4.2), (4.8, 0, 5.2), (3.9, 0, 5.0), (3.7, 0, 3.6)], .07, mat('selang gas', '#d65a3a', .5, lapis=.3))
    _studio('#7f9cc4', 7); kamera((1.1, -14.6, 4.8), (1.1, 0, 2.45), 39); return dict(terang=.1)

# ---------- pelajaran 8 dan 9: ikatan polar dan ikatan logam ----------
def k11i_tambang():
    """Dua anak menarik tambang; yang kanan lebih besar, jadi pita merahnya bergeser ke arahnya."""
    from adegan_gerak import orang
    sikap = dict(leher=(-1.05, 1.72), tunduk=.10, siku=((.0, 1.0), (.2, 1.05)), tangan=((.95, 1.35), (1.65, 1.35)), lutut=((1.0, -.62), (.45, -.95)), kaki=((1.75, -1.88), (.95, -1.98))); tali = mat('tali', '#d8bd8a', .9, benjol=.8, frek=9, jarak=.05); ujung = []
    for x, a, s, w in ((-5.3, 1, .8, dict(baju='#2f6fd0', celana='#33415c')), (5.4, -1, 1.16, dict(baju='#e08a1e', celana='#4a3a63', kulit='#b97b52', rambut='#17130f'))):
        with Kumpul() as g: orang(sikap, arah=a, **w)
        induk(g.isi, (x, 0, 2.16 * s), (0, 0, 0), s); ujung.append((x + a * 1.3 * s, -.05, (2.16 + 1.35) * s, a, s))
    (xa, y, za, *_), (xb, _, zb, *_) = ujung; p, q = Vector((xa - 1.5, y, za + .05)), Vector((xb + 2.2, y, zb + .05)); antara(p, q, .11, tali); k = mat('pita', '#d92d20', .7); u = .66; m = Vector((xa, y, za)).lerp(Vector((xb, y, zb)), u); kubus((.3, .42, .42), tuple(m), k, .08); [kubus((.2, .05, .95), (m.x + d, m.y - .28, m.z - .6), k, .02, (0, r, 0)) for d, r in ((-.13, .2), (.13, -.2))]
    tengah = (xa + xb) / 2; g = mat('garis tengah', '#ffffff', .8); kubus((.18, 5, .03), (tengah, -1, .02), g, 0); kubus((60, 40, .3), (0, 10, -.15), mat('rumput lapangan', '#8fc46b', .95, benjol=.35, frek=7, ragam=.15, gelap='#7ab257'), 0)
    [bola(r, (x, y, -r * .35), mat('bukit', '#7fb56a', .95, ragam=.15), (1.7, 1, .62), 48) for x, y, r in ((-13, 24, 9), (4, 27, 11), (17, 24, 8))]
    langit([(-1, '#9cc887'), (0, '#dff0fb'), (.35, '#9fcdf2'), (1, '#5d9fe0')], .8, latar=([(-1, '#9cc887'), (0, '#e4f3fc'), (.35, '#a9d3f4'), (1, '#6fb0ea')], .9)); matahari((-.5, .55, -.8), 3.6); kamera((0, -17.5, 4.4), (0, 0, 2.75), 41); return dict(terang=.05)
def k11i_gong():
    """Gong perunggu membara di atas landasan besi, palu yang baru saja memukul, dan percikan api."""
    from adegan_f11_termodinamika import _palu_besi
    b = _baja('#5d6472', .42); kubus((4.6, 2.2, .75), (0, .3, 2.05), b, .12); kubus((2.2, 1.6, 1.1), (0, .3, 1.2), b, .16); kubus((3.6, 2.4, .6), (0, .3, .3), b, .14); antara((2.2, .3, 2.12), (4.1, .3, 2.32), .52, b, .06)
    m = mat('perunggu membara', '#ff5a10', .45, logam=.25, pijar=.95, benjol=.35, frek=8, jarak=.03, ragam=.35, gelap='#c63c08', frek2=1.6); r = mat('tepi gong', '#a4531f', .38, logam=.8, pijar=.35, benjol=.4, frek=9, jarak=.03)
    with Kumpul() as g: bubut([(0, .62), (.34, .6), (.52, .48), (.6, .3), (1.75, .22), (1.75, .1), (.52, .16), (.4, .34), (.28, .46), (0, .48)], m); bubut([(1.75, .22), (2.02, .16), (2.12, .02), (2.1, -.62), (1.98, -.62), (1.98, -.02), (1.75, .1)], r)
    induk(g.isi, (-.1, -.1, 3.05), (rad(17), rad(-5), 0)); _palu_besi((1.0, -.1, 4.75), (0, rad(118), rad(-12)), .92); titik((0, -1.2, 4.2), 260, '#ff8a3a', .5)
    random.seed(6); a = pijar('percik api', '#ffb23d', 9)
    for _ in range(90): q = random.uniform(0, 2 * pi); j = random.uniform(.25, 2.4) ** 1.05; z = 3.75 + random.uniform(.05, 1.25) * (1 - j / 4.2); p = Vector((.7 + j * cos(q), -.4 + j * sin(q) * .6, z)); d = Vector((cos(q), sin(q) * .6, .35)).normalized() * random.uniform(.04, .16); antara(p, p + d, random.uniform(.007, .018), a, .003, 6, 0)
    kubus((30, 16, .4), (0, 0, -.2), mat('lantai bengkel', '#4a4038', .9, benjol=.4, frek=6), .02); kubus((30, .4, 14), (0, 6, 6), mat('dinding bengkel', '#5b4d43', .95), 0)
    t = mat('tungku', '#6b5647', .95, benjol=.6, frek=5); bubut([(0, 0), (1.9, 0), (2.0, .2), (1.8, 1.7), (1.5, 1.75), (1.35, 1.2), (0, 1.1)], t, (-5.9, 2.6, 0)); random.seed(2); [bola(random.uniform(.14, .3), (-5.9 + random.gauss(0, .62), 2.5 + random.gauss(0, .5), 1.35 + random.uniform(0, .35)), pijar('bara', random.choice(('#ff5a14', '#ff8a2a', '#e0400a')), random.uniform(1.5, 5)) if random.random() < .6 else mat('arang', '#1b1715', .9), goyang=.3, seg=16) for _ in range(46)]; titik((-5.9, 1.6, 2.6), 420, '#ff7a28', .6)
    langit([(-1, '#140f0c'), (0, '#4a3b30'), (1, '#7f8aa3')], .35); lampu((-5, -8, 8), 520, 3, '#ffe2bd', (0, 0, 2.5)); lampu((8, -3, 7), 380, 3, '#b9cdf5', (0, 0, 3)); kamera((-.2, -14.2, 6.5), (-.35, 0, 2.95), 42); return dict(terang=.15)

# ---------- pelajaran 10 dan 11: sifat zat dan bentuk molekul ----------
def _sendok_lilin(x, isi):
    """Sendok baja mendatar di atas lilin menyala, pusat cekungannya di x; isi('gula' atau 'garam')."""
    b = _baja('#c3cad6', .16); lil = mat('lilin putih', '#fbf4e2', .4, sss=.5); bubut([(0, 0), (1.15, 0), (1.25, .08), (1.25, .22), (1.0, .28), (0, .28)], _baja('#c9a35a', .3), (x, 0, 0), sudut=40); bubut([(0, 0), (.52, 0), (.52, 1.5), (.44, 1.6), (.26, 1.53), (0, 1.52)], lil, (x, 0, .26), sudut=50); antara((x, 0, 1.75), (x, 0, 2.02), .035, mat('sumbu', '#241c17', .9))
    bola(.2, (x, 0, 2.24), pijar('inti api', '#fff1b8', 9), (1, 1, 1.9), seg=24); bola(.27, (x, 0, 2.32), nyala_bahan('api lilin', '#ff9a2a', 5, .8), (1, 1, 2.1), seg=32); titik((x, -.5, 2.5), 170, '#ffb04a', .25)
    bubut([(0, 0), (.5, .03), (.86, .16), (1.08, .4), (1.02, .42), (.82, .22), (.48, .1), (0, .07)], b, (x, 0, 3.12), sudut=60); o = pipa([(x + 1.0, 0, 3.5), (x + 1.7, 0, 3.72), (x + 3.0, .1, 3.86), (x + 4.2, .2, 3.8)], .13, b, ujung=lambda q: .75 + .6 * q)
    if isi == 'gula':
        bola(.86, (x, 0, 3.36), mat('karamel', '#b8651a', .1, lapis=1, sss=.25), (1, 1, .13), seg=64); [bola(r, (x + p, q, 3.47), mat('gelembung karamel', '#d58a35', .1, lapis=1, alfa=.6), seg=20) for p, q, r in ((-.4, -.3, .1), (-.1, -.5, .07), (.3, -.25, .12), (.5, .1, .07), (-.5, .15, .08), (.05, .1, .06))]; bola(.42, (x + .3, .28, 3.5), mat('gula sisa', '#f3e5cc', .8, benjol=.8, frek=26, jarak=.05), (1.1, 1, .45), goyang=.12, seg=48); kepulan(x - .1, 0, 3.9, 1.5, .22, '#ffffff', 7, (.12, 0), .2, 3)
    else:
        bola(.95, (x, 0, 3.4), mat('garam dapur', '#f7f9fc', .55, benjol=.6, frek=40, jarak=.04), (1, 1, .42), goyang=.06, frek=3, seg=80)
def k11i_sendok():
    """Gula meleleh menjadi karamel di satu sendok, garam tetap putih di sendok lain."""
    _sendok_lilin(-4.4, 'gula'); _sendok_lilin(1.4, 'garam'); _lab_gelap('#3a4766', '#93a3c4'); lampu((-3, -9, 9), 520, 2.5, '#fff3df', (-1.5, 0, 3.4)); kamera((-.4, -13.2, 7.7), (-.4, 0, 2.45), 40); return dict(terang=.1)
def _balon(p, arah, w, r=1.0):
    """Balon karet yang ujung ikatannya di p dan mengembang ke arah `arah`."""
    d = Vector(arah).normalized(); m = mat('balon ' + w, w, .16, lapis=1, sss=.25); T = [i / 30 for i in range(31)]
    return bubut([(max(0, 1.86 * t ** .9 * (1 - t ** 2.2) ** .5) * r if 0 < t < 1 else 0, 2.8 * t * r) for t in T], m, tuple(p), seg=72, rot=d.to_track_quat('Z', 'Y').to_euler(), sudut=80)
def k11i_balon():
    """Dua, tiga, dan empat balon yang diikat di satu titik; masing-masing berhenti di susunan yang paling lega."""
    W = ('#e2483d', '#2f7be0', '#f2b632', '#3fae62'); t = mat('simpul', '#ffffff', .6)
    for x, z, D in ((-6.6, 3.0, [(-1, 0, .02), (1, 0, .02)]), (0, 2.75, [(0, -.05, 1), (-sin(rad(120)), -.05, cos(rad(120))), (sin(rad(120)), -.05, cos(rad(120)))]), (6.5, 2.75, [(0, 0, 1), (-.94, -.2, -.33), (.64, -.72, -.33), (.35, .88, -.33)])):
        for d, w in zip(D, W): _balon((x, 0, z), d, w, .9)
        bola(.13, (x, -.02, z), t); antara((x, .05, .06), (x, .05, z), .035, _baja('#8d96a6', .3)); silinder(.62, .08, (x, .05, 0), _baja('#8d96a6', .3), .03)
    _studio('#dbe5f1', 7); kamera((0, -23.5, 5.2), (0, 0, 2.7), 41); return dict(terang=.12)

# ---------- pelajaran 12 dan 13: lima dan enam pasang, dan hibridisasi ----------
def _model_styrofoam(pos, arah, tengah, tepi, R=2.35):
    """Model molekul dari bola styrofoam yang dicat dan tusuk sate; arah = (kanan, atas, ke kamera)."""
    p = Vector(pos); t = kayu('tusuk sate', '#dcb67c', '#b98a4e', 2.2, 'Z'); f = lambda w: mat('styrofoam ' + w, w, .82, benjol=.55, frek=34, jarak=.025); bola(.98, pos, f(tengah), seg=80, goyang=.012, frek=6)
    for x, y, z in arah: d = Vector((x, -z, y)); antara(p + d * .8, p + d * (R - .55), .07, t, seg=16); bola(.84, tuple(p + d * R), f(tepi), seg=80, goyang=.012, frek=6)
def _putar_tegak(q): return (cos(rad(q)), 0, sin(rad(q)))
def k11i_model():
    """Dua model molekul dari bola styrofoam: lima bola hijau di sekitar bola jingga, dan enam bola hijau muda di sekitar bola kuning."""
    TEGAK = [(0, 1, 0), (0, -1, 0)]; dasar = kayu('tatakan model', '#a8703f', '#6b4123', 1.2)
    for x, D, a, b in ((-4.1, [28, 148, 268], '#ee8a2c', '#3a9f47'), (4.1, [28, 118, 208, 298], '#e8c22a', '#a4d86c')): bubut([(0, 0), (1.0, 0), (1.06, .1), (.86, .42), (.76, .44), (.5, .3), (0, .22)], dasar, (x, 0, 0)); _model_styrofoam((x, 0, 3.4), TEGAK + [_putar_tegak(q) for q in D], a, b)
    t = kayu('tusuk sate', '#dcb67c', '#b98a4e', 2.2, 'Z'); [antara((x, y, .07), (x + 2.6 * cos(a), y + 2.6 * sin(a), .07), .07, t, .02, seg=16) for x, y, a in ((-1.3, -2.9, .12), (-1.0, -3.4, -.06), (-.9, -2.5, .3))]
    for x, y in ((-.62, -.6), (.75, .5)): bola(.8, (x, y, .8), mat('styrofoam polos', '#fbfcff', .85, benjol=.55, frek=34, jarak=.025), seg=80, goyang=.012, frek=6)
    _meja_studio('#c79a68', '#94683f'); kamera((0, -17.6, 7.2), (0, 0, 3.0), 41); return dict(terang=.1)
def k11i_gelas():
    """Dua rak: di atas satu gelas air biru dan tiga gelas air kuning, di bawah empat gelas air hijau yang sama."""
    k = kaca_jernih('gelas minum', '#e6eef6', .5); r = kayu('papan rak', '#b98455', '#7f5431', .8, 'X', .5, .2)
    for z, W in ((3.75, ('#2f62d9', '#f2c522', '#f2c522', '#f2c522')), (0, ('#6db33a',) * 4)):
        kubus((13.6, 2.6, .28), (0, 0, z - .14), r, .05)
        for i, w in enumerate(W): x = -4.65 + 3.1 * i; bubut([(0, 0), (.78, 0), (.98, 2.55), (.92, 2.55), (.73, .14), (0, .14)], k, (x, -.1, z)); bubut([(0, .15), (.725, .15), (.858, 1.85), (0, 1.85)], cairan('air ' + w, w, .5, .12), (x, -.1, z))
    kubus((40, .3, 24), (0, 1.6, 4), mat('dinding rak', '#eadfce', .95), 0); [kubus((.3, 1.7, .9), (s * 5.4, .6, z - .72), r, .05) for s in (-1, 1) for z in (3.75, 0)]
    langit([(-1, '#d8cbb8'), (0, '#f3ece2'), (1, '#ffffff')], .55); lampu((-6, -9, 10), 720, 3, '#fff1dc', (0, 0, 3)); lampu((8, -7, 6), 260, 5, '#dbe6ff', (0, 0, 3)); kamera((0, -17.6, 4.6), (0, 0, 2.98), 42); return dict(terang=.12)

# ---------- pelajaran 14 dan 15: kepolaran molekul dan gaya London ----------
def k11i_microwave():
    """Microwave menyala; di dalamnya semangkuk sup mengepul di atas piring kaca."""
    W, D, H = 7.6, 4.4, 4.5; b = mat('badan microwave', '#e6e9ef', .3, lapis=.5); g = mat('pintu microwave', '#20242e', .22, lapis=.7); d = mat('dinding dalam', '#f1e6d4', .5, lapis=.3); y = -D / 2; x0, x1 = -W / 2 + .08, W / 2 - 1.75; xc = (x0 + x1) / 2
    for u, p in (((W, D, .3), (0, 0, .4)), ((W, D, .22), (0, 0, H)), ((.22, D, H - .3), (-W / 2 + .11, 0, H / 2 + .2)), ((1.75, D, H - .3), (W / 2 - .875, 0, H / 2 + .2)), ((W, .2, H - .3), (0, D / 2 - .1, H / 2 + .2))): kubus(u, p, b, .07)
    kubus((x1 - x0 - .2, .06, H - .6), (xc, D / 2 - .25, H / 2 + .2), d, 0); kubus((x1 - x0 - .2, D - .5, .05), (xc, 0, .58), d, 0); [kubus((.05, D - .5, H - .6), (x, 0, H / 2 + .2), d, 0) for x in (x0 + .17, x1 - .03)]; kubus((x1 - x0 - .2, D - .5, .05), (xc, 0, H - .14), d, 0); [silinder(.14, .3, (x, q, .1), mat('kaki microwave', '#2b2f38', .7), .03) for x in (-3.2, 3.2) for q in (-1.6, 1.6)]
    t, z0, z1 = .5, .3, H + .06; [kubus(u, p, g, .06) for u, p in (((x1 - x0, .2, t), (xc, y - .1, z0 + t / 2)), ((x1 - x0, .2, t), (xc, y - .1, z1 - t / 2)), ((t, .2, z1 - z0 - 2 * t + .02), (x0 + t / 2, y - .1, (z0 + z1) / 2)), ((t + .1, .2, z1 - z0 - 2 * t + .02), (x1 - t / 2 - .05, y - .1, (z0 + z1) / 2)))]
    kubus((x1 - x0 - 2 * t, .04, z1 - z0 - 2 * t), (xc, y - .06, (z0 + z1) / 2), kaca_jernih('jendela microwave', '#59606f', .35), 0); kapsul((x1 - .3, y - .42, z0 + .8), (x1 - .3, y - .42, z1 - .8), .09, _baja('#c6ccd6', .25)); [antara((x1 - .3, y - .42, z), (x1 - .3, y - .1, z), .06, _baja('#c6ccd6', .25)) for z in (z0 + .85, z1 - .85)]
    xp = W / 2 - .86; kubus((1.5, .1, H - .55), (xp, y - .03, H / 2 + .2), mat('panel microwave', '#2a2f3b', .3, lapis=.5), .05); kubus((1.16, .06, .56), (xp, y - .08, H - .62), mat('layar jam', '#0d1a16', .2, lapis=.8), .03); teks('1:30', .42, (xp, y - .12, H - .62), pijar('angka jam', '#63ffb4', 3)); k = mat('tombol', '#c9cfda', .4, lapis=.3)
    [kubus((.32, .08, .22), (xp + dx, y - .09, 2.95 - .34 * i), k, .04) for i in range(4) for dx in (-.42, 0, .42)]; cakram(xp, y - .22, 1.05, .36, .2, k, .05); kubus((.06, .05, .26), (xp, y - .25, 1.18), mat('garis kenop', '#d9493a', .5), .01)
    silinder(1.75, .07, (xc, -.1, .72), kaca_jernih('piring putar', '#cfe4ee', .5), .02); m = mat('mangkuk sup', '#3f78c9', .2, lapis=.9); bubut([(0, 0), (.6, 0), (.66, .1), (1.18, .75), (1.32, 1.15), (1.24, 1.17), (1.08, .8), (.55, .2), (0, .16)], m, (xc, -.1, .8)); bola(1.2, (xc, -.1, 1.78), mat('kuah sup', '#e58a2c', .16, lapis=.9, sss=.2), (1, 1, .06), seg=64)
    random.seed(3); [kubus((s, s, s), (xc + r * cos(a), -.1 + r * sin(a), 1.86), mat('potongan ' + w, w, .4, lapis=.5), .04, (random.random(), random.random(), a)) for a, r, s, w in [(random.uniform(0, 6.3), random.uniform(.15, .9), random.uniform(.16, .26), random.choice(('#f0b429', '#e4572e', '#6aa84f', '#f7e3b0'))) for _ in range(22)]]
    kepulan(xc, -.1, 2.1, 1.35, .3, '#ffffff', 7, (.12, 0), .32, 4); titik((xc + 1.2, -.9, H - .5), 170, '#ffdca8', .3); titik((xc - 1.3, -1.2, H - .6), 90, '#ffdca8', .3)
    p = mat('piring tumpuk', '#f5f2ea', .2, lapis=.8); [bubut([(0, 0), (.7, 0), (.78, .06), (1.35, .24), (1.33, .3), (.74, .13), (0, .1)], p, (-5.55, -.4, .13 * i)) for i in range(5)]; c = mat('cangkir', '#d9584a', .22, lapis=.8); bubut([(0, 0), (.62, 0), (.68, .08), (.72, 1.3), (.64, 1.3), (.6, .14), (0, .14)], c, (5.7, -.5, 0)); pipa([(6.36, -.5, 1.05), (6.85, -.5, 1.0), (6.95, -.5, .62), (6.7, -.5, .3), (6.34, -.5, .28)], .09, c)
    kubus((40, 9, .5), (0, 0, -.25), kayu('meja dapur', '#c08a57', '#8a5b34', .6, 'X', .4, .4), .06); u = mat('ubin dapur', '#d5e4e2', .2, lapis=.7); kubus((40, .2, 20), (0, 3.4, 6), mat('nat ubin', '#f4f7f7', .9), 0); [kubus((1.9, .12, 1.25), (-13 + 2.0 * i + (j % 2), 3.27, .7 + 1.35 * j), u, .06) for i in range(14) for j in range(6)]
    langit([(-1, '#b9a68e'), (0, '#f0ece4'), (1, '#ffffff')], .45); lampu((-6, -9, 9), 560, 3.5, '#fff1dc', (0, 0, 2)); lampu((8, -7, 6), 200, 5, '#dbe6ff', (0, 0, 2)); kamera((.2, -17.4, 5.5), (.1, 0, 2.2), 43); return dict(terang=.12)
def k11i_tokek():
    """Tokek merayap miring di kaca jendela saat senja; bantalan jarinya melebar menempel di kaca."""
    A = rad(-62); R = lambda x, z: (x * cos(A) - z * sin(A), x * sin(A) + z * cos(A)); y0 = -.42
    def P(x, z, y=y0): u, v = R(x, z); return (u + .85, y, v + .12)
    k = mat('kulit tokek', '#7f93a6', .62, benjol=.55, frek=30, jarak=.03, ragam=.35, gelap='#5d7084', lapis=.15); T = [(0, -1.2), (-.1, -2.1), (-.45, -3.0), (-1.05, -3.7), (-1.85, -4.05)]; ruas = [(P(0, -1.15), P(0, .75), .5, .54), (P(0, .75), P(0, 1.35), .5, .4), (P(0, 1.55), P(0, 2.05), .56, .5), (P(0, 2.05), P(0, 2.6), .48, .26)] + [(P(*a), P(*b), r, s) for a, b, r, s in zip(T, T[1:], (.44, .36, .26, .16), (.36, .26, .16, .07))]
    KAKI = []
    for s in (-1, 1): KAKI += [((s * .4, .75), (s * 1.25, .95), (s * 1.6, 1.75), 90 - s * 22), ((s * .35, -.95), (s * 1.3, -.75), (s * 1.75, -1.5), -90 + s * 28)]
    for a, b, c, q in KAKI: ruas += [(P(*a), P(*b, y0 + .02), .27, .2), (P(*b, y0 + .02), P(*c, y0 + .16), .19, .13)]
    lebur(ruas, k, .045, 8); j = mat('bantalan jari', '#d9cdb8', .6, benjol=.3, frek=40, jarak=.015); w = mat('jari tokek', '#8d9fae', .6)
    for a, b, c, q in KAKI:
        for i in range(5): d = rad(q + (i - 2) * 33); u = (c[0] + .3 * cos(d), c[1] + .3 * sin(d)); v = (c[0] + .62 * cos(d), c[1] + .62 * sin(d)); antara(P(*c, y0 + .2), P(*v, y0 + .28), .075, w, .06, seg=16); o = bola(.155, P(*v, y0 + .3), j, (1.25, .35, .8), seg=24); o.rotation_euler = (0, -(d + A), 0)
    random.seed(4); t = mat('bintik tokek', '#e8742a', .5, lapis=.2)
    for _ in range(64): x, z = random.uniform(-.44, .44), random.uniform(-1.3, 2.3); r = .52; q = min(.98, abs(x) / r); bola(random.uniform(.045, .085), P(x, z, y0 - r * (1 - q * q) ** .5 * (1.0 if z < 1 else .97) + .01), t, (1, .4, 1), seg=16)
    m = mat('mata tokek', '#d9b13a', .12, lapis=1); h = mat('celah mata', '#17130c', .2, lapis=1)
    for s in (-1, 1): bola(.2, P(s * .4, 2.12, y0 - .2), m, seg=32); antara(P(s * .43, 2.04, y0 - .39), P(s * .43, 2.2, y0 - .39), .028, h, seg=12)
    kubus((13.4, .06, 7.4), (0, -.0, 0), kaca_jernih('kaca jendela', '#a9c4dc', .28), 0); r = kayu('kusen', '#8a5a36', '#5e3a20', .8, 'X', .45, .25); kubus((16, .5, .7), (0, .05, -3.4), r, .06); kubus((.8, .6, 9), (6.45, .02, 0), r, .06)
    random.seed(9); [bola(random.uniform(.2, .55), (random.uniform(-16, 16), 26, random.uniform(-7.5, -1.5)), pijar('lampu jauh ' + c, c, .9), seg=24) for c in ('#ffd58a', '#ffb45e', '#ffe9b8', '#ff9d6b') for _ in range(9)]
    langit([(-1, '#2c3a5c'), (-.1, '#f0a878'), (.25, '#8c86b8'), (1, '#3b4a7d')], .5, latar=([(-1, '#28345a'), (-.2, '#5b5f92'), (.02, '#e79a72'), (.3, '#8580b4'), (1, '#36447a')], .8)); lampu((-7, -10, 11), 1500, 3, '#fff0dc', (0, 0, 0)); lampu((17, -8, -1), 700, 5, '#c9d8ff', (0, 0, 0)); kamera((0, -17.2, .1), (0, 0, 0), 47); return dict(terang=.12)

# ---------- pelajaran 16 dan 17: gaya dipol dan ikatan hidrogen ----------
def k11i_akuarium():
    """Akuarium kaca dengan empat ikan, tanaman air, dan gelembung dari pompa udara."""
    from fauna import _ikan
    from adegan_hayati import _rumpun
    W, D, H = 12.4, 4.4, 6.2; r = mat('rangka akuarium', '#2b3342', .35, lapis=.5); g = kaca_jernih('kaca akuarium', '#a8cfe0', .5, .04, 1.4)
    kubus((W + .3, D + .3, .5), (0, 0, .25), r, .08); [kubus((W + .3, .28, .34), (0, s * (D / 2 + .02), H), r, .06) for s in (-1, 1)]; [kubus((.28, D + .3, .34), (s * (W / 2 + .02), 0, H), r, .06) for s in (-1, 1)]; [kubus((.12, .12, H - .5), (s * W / 2, q * D / 2, H / 2 + .2), r, .02) for s in (-1, 1) for q in (-1, 1)]
    kubus((W - .1, .05, H - .6), (0, D / 2 - .05, H / 2 + .15), mat('latar akuarium', '#3a93b5', .8, ragam=.3, gelap='#256f92', frek=.35), 0); kubus((W, .04, H - .6), (0, -D / 2, H / 2 + .15), g, 0); kubus((W - .12, D - .2, 4.6), (0, 0, 2.85), cairan('air akuarium', '#bfe9f5', .1, .02), 0); kubus((W - .12, D - .2, .03), (0, 0, 5.16), cairan('muka air', '#e6f8ff', .5, .03), 0)
    random.seed(12); kubus((W - .15, D - .15, .4), (0, 0, .62), mat('pasir akuarium', '#d9b98a', .95, benjol=.7, frek=16, ragam=.3), .1); [bola(random.uniform(.12, .26), (random.uniform(-5.9, 5.9), random.uniform(-1.9, 1.6), .84), mat('kerikil ' + w, w, .6, lapis=.3), (1.2, 1, .7), 16, (0, 0, random.random() * 3), .12) for w in ('#c98f5a', '#8f9aa6', '#e6d9c2', '#a7674a') for _ in range(28)]
    for x, b, w in ((-5.2, 3, '#4f9a45'), (-4.3, 5, '#6fb04a'), (4.9, 7, '#3f8a52'), (.6, 9, '#5aa24a')): _rumpun(x, 1.2, 10, 3.5 if abs(x) > 1 else 2.2, b, w, .55)
    [bola(q, (x, .5, .95), mat('batu akuarium', '#7d8793', .8, benjol=.4, frek=4), (1.3, .9, .8), goyang=.2) for x, q in ((-1.7, .55), (-.9, .38), (2.7, .5))]
    for x, y, z, L, a, w, p in ((-2.6, -.5, 3.4, 2.1, .12, '#f0782a', '#ffe2b8'), (1.7, -.9, 2.3, 1.9, pi - .15, '#f2b42c', '#fff2c4'), (.4, .4, 4.2, 1.6, .2, '#e4573c', '#ffd9c8'), (-4.2, -.9, 2.2, 1.5, .25, '#f2b42c', '#fff2c4')):
        with Kumpul() as k: _ikan(w, p, L, L * .27, 0, None, .035)
        induk(k.isi, (x, y, z), (0, 0, a))
    s = mat('selang udara', '#e9eef4', .3, alfa=.75); pipa([(5.0, 1.6, 8.0), (4.4, 1.2, 6.4), (4.0, .2, 5.0), (3.9, -.3, 2.6), (3.9, -.5, 1.05)], .06, s); kapsul((3.55, -.5, .98), (4.25, -.5, .98), .17, mat('batu udara', '#4f8fd6', .8, benjol=.4, frek=20)); e = mat('gelembung', '#f4fcff', .05, lapis=1, alfa=.62)
    [bola(random.uniform(.05, .13) * (.7 + z / 6), (3.9 + random.gauss(0, .16 + z * .035), -.5 + random.gauss(0, .15), z), e, seg=20) for z in [random.uniform(1.2, 5.05) for _ in range(74)]]
    kubus((40, 9, .5), (0, 0, -.25), kayu('meja akuarium', '#b98455', '#7f5431', .6, 'X', .4, .35), .06); kubus((40, .3, 24), (0, 4.4, 8), mat('dinding akuarium', '#e9e2d6', .95), 0); titik((0, -.4, 7.6), 420, '#fff6e2', .8); titik((-3.6, -.8, 7.4), 190, '#fff6e2', .6)
    langit([(-1, '#b9a68e'), (0, '#eee9e1'), (1, '#ffffff')], .45); lampu((-7, -10, 9), 620, 3.5, '#fff1dc', (0, 0, 3)); lampu((8, -8, 6), 240, 5, '#dbe6ff', (0, 0, 3)); kamera((.2, -19.6, 5.2), (0, 0, 3.15), 45); return dict(terang=.12)
def k11i_anggang():
    """Anggang-anggang berdiri di permukaan kolam; air di bawah setiap ujung kakinya melekuk, tetapi tidak robek."""
    from adegan_kuadrat import _teratai
    from adegan_hayati import _rumpun
    A = rad(24); R = lambda x, y: (x * cos(A) - y * sin(A), x * sin(A) + y * cos(A)); KAKI = []
    for s in (-1, 1): KAKI += [((1.15, s * .2), (1.75, s * .75, .62), (2.35, s * .95), (.28, .1)), ((.35, s * .24), (.9, s * 1.9, 1.35), (1.5, s * 3.5), (.75, .35)), ((-.15, s * .22), (-1.3, s * 1.55, 1.3), (-2.9, s * 2.55), (-.85, .4))]
    P = [R(*c) for _, _, c, _ in KAKI]
    def muka(u, v):
        x, y = -17 + 34 * u, -9 + 26 * v; z = .016 * noise.noise(Vector((x * .7, y * 1.1, 0))); return (x, y, z - sum(.2 * math.exp(-((x - a) ** 2 + (y - b) ** 2) / .2) - .035 * math.exp(-((((x - a) ** 2 + (y - b) ** 2) ** .5 - .95) / .22) ** 2) for a, b in P))
    lembar(muka, 420, 300, mat('muka kolam', '#2f7484', .045, lapis=1, ragam=.25, gelap='#245f70', frek=.25)); b = mat('badan anggang', '#3a2f27', .42, lapis=.4, benjol=.15, frek=30); t = mat('sisi anggang', '#b98d55', .5, lapis=.2); k = mat('kaki anggang', '#2a221d', .45, lapis=.3)
    q = lambda x, y, z: (*R(x, y), z); lebur([(q(-1.75, 0, .74), q(-.6, 0, .82), .09, .2), (q(-.6, 0, .82), q(.7, 0, .84), .2, .24), (q(.7, 0, .84), q(1.35, 0, .82), .24, .15)], b, .03, 6); [pipa([q(-1.6, s * .1, .78), q(-.3, s * .23, .84), q(1.0, s * .21, .85)], .035, t) for s in (-1, 1)]; [bola(.1, q(1.36, s * .15, .87), mat('mata anggang', '#120e0b', .1, lapis=1), seg=20) for s in (-1, 1)]; [pipa([q(1.48, s * .07, .86), q(1.85, s * .28, 1.0), q(2.2, s * .3, .88)], .022, k) for s in (-1, 1)]
    for (x, y), (u, v, w), (a, c), (d, e) in KAKI: antara(q(x, y, .78), q(u, v, w), .055, k, .04, seg=12); bola(.05, q(u, v, w), k, seg=12); antara(q(u, v, w), q(a, c, -.1), .04, k, .026, seg=12); antara(q(a, c, -.1), q(a + d, c + (e if c > 0 else -e), -.03), .026, k, .012, seg=12)
    for x, y, r, a, f in ((6.4, 4.6, 1.5, .4, True), (8.6, 2.2, 1.1, 1.7, False), (-7.2, 5.6, 1.35, 2.6, False)): _teratai(x, y, .05, r, a, f)
    for x, y, n in ((-9.5, 9.5, 2), (-6.0, 11, 4), (7.6, 10.5, 6), (11.5, 9.5, 8)): _rumpun(x, y, 18, 5.4, n, '#6f9f42', 1.0)
    langit([(-1, '#36585a'), (0, '#cfe3d4'), (.12, '#a9d0c8'), (.45, '#dff0f6'), (1, '#7fb6dd')], .85, latar=([(-1, '#3c5f55'), (0, '#8fb58a'), (.1, '#a9cda6'), (.4, '#dcefe9'), (1, '#8fc2e2')], .85)); matahari((.55, .5, -.75), 3.4); kamera((-.4, -12.6, 6.0), (.15, -.1, .2), 44); return dict(terang=.08)
