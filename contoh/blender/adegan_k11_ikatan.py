"""Kimia Kelas 11 bab 2, Ikatan Kimia. Warna atom sama dengan bab Kimia yang lain; elektron biru, dan jingga kalau asalnya dari atom pasangannya."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan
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
    kubus((40, 14, .5), (0, -1, -.25), mat('meja lab', '#3a4258', .35, lapis=.4), .05); kubus((40, .4, 24), (0, 5.2, 8), mat('dinding lab', a, .9, ragam=.2), 0); langit([(-1, '#1c2338'), (0, b), (1, '#e3eaff')], .45); lampu((-7, -7, 9), 620, 3.5, '#fff1dc', (0, 0, 1.4)); lampu((8, -5, 6), 240, 5, '#cfe0ff', (0, 0, 1.4))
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
