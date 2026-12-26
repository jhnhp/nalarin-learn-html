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
