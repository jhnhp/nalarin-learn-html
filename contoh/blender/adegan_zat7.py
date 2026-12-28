"""Gambar pembuka dan cerita IPA 2 Kelas 7 (Zat dan Perubahannya). Awalan zt7s_. Benda untuk alatnya ada di adegan_zat7_alat.py."""
from math import hypot, atan2, sqrt, exp
from kit import *
from adegan_fisika import pohon, cemara
from adegan_gerak import kapsul, profil, cakram
from adegan_sampul8 import _padang, _angka
from adegan_gelombang8 import _terang
from adegan_campuran8 import _acak, _uap, _butiran, _gundukan, _piring, _sendok, _keramik, _kain, _lengkung
from adegan_tekanan8 import _awan, _siang8
from adegan_kesebangunan import lempeng
from adegan_aljabar7 import _ruang, _halus
from adegan_ipa10_ukur import baja
from adegan_f11_termodinamika import _kulkas, _tungku_dapur
from adegan_cerna8 import _boneka as _tokoh_tua, _lokal, _putar_ke, _pilar, _pena, _kertas_coret, _ruang_tua
from adegan_ilmiah7 import _papan_meja, _tembok
from bentuk_organik import _pakai_pengubah
from kit_sma import kaca_jernih, cairan, nyala_bahan, kepulan
from math import asin

V = Vector
MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA = '#d9493a', '#f2b632', '#2f62d9', '#2f9d5c', '#ee8a24', '#7a4fc4', '#17223c'

# ---------- benda bersama ----------
def _ubin(y, a='#eef3ef', b='#a9cfc4', z0=.7, nx=24, nz=9, u=1.3):
    """Dinding ubin dapur; ubin warnanya tersebar tidak teratur."""
    kubus((nx * u + 2, .2, nz * u + 2), (0, y + .12, z0 + nz * u / 2 - .7), mat('nat ubin', '#d8ddd8', .95), 0); k = [mat('ubin7' + w, w, .22, lapis=.7) for w in (a, b)]
    [kubus((u * .95, .12, u * .95), ((i - nx / 2 + .5) * u, y, z0 + j * u), k[(i * 7 + j * 5) % 11 == 0], .04) for i in range(nx) for j in range(nz)]
def _spuit(jenis, tarik=0, w=BIRU):
    """Suntikan tanpa jarum yang berdiri tegak; ujungnya tersumbat karet. Rongganya z = 0 sampai 3,3, jari-jari dalam 0,52. jenis: udara, air, atau kayu. tarik: naiknya penghisap."""
    k = kaca_jernih('plastik spuit', '#9fc3d8', 1, .04, 2.0); H = 2.45
    with Kumpul() as g:
        tanpa_bayang(bubut([(.52, .0), (.52, 3.7), (.60, 3.72), (.60, .02), (.40, -.10), (.17, -.16), (.17, -.45), (.10, -.45), (.10, -.10), (.52, 0)], k, seg=80, sudut=50)); tanpa_bayang(kubus((1.75, .72, .10), (0, 0, 3.72), mat('sayap spuit', '#dfeaf2', .3, lapis=.6, alfa=.75), .05))
        bubut([(0, -.72), (.27, -.72), (.30, -.66), (.30, -.30), (.20, -.22), (.17, -.22), (0, -.22)], mat('sumbat spuit' + w, w, .5, lapis=.3), seg=48)
        t = mat('garis spuit', '#33507a', .6); [tanpa_bayang(kubus((.30 if i % 2 == 0 else .18, .012, .026), (-.10 if i % 2 == 0 else -.16, -.605, .25 + .26 * i), t, 0)) for i in range(12)]
        if jenis == 'air': silinder(.505, H - .01, (0, 0, .005), cairan('air spuit', '#58b0e6', .62, .03), .03)
        if jenis == 'kayu': silinder(.50, H - .01, (0, 0, .005), kayu('kayu spuit', '#d9a566', '#9c6a38', 1.6, 'Z', .55, .15), .03)
        z = H + tarik; r = mat('karet penghisap7', '#2b303a', .55, lapis=.3); bubut([(0, 0), (.44, 0), (.51, .10), (.51, .20), (.44, .25), (.44, .33), (.51, .38), (.51, .48), (.44, .55), (0, .55)], r, (0, 0, z), seg=64)
        p = mat('batang spuit', '#f1f4f8', .35, lapis=.4); kubus((.78, .09, 2.35), (0, 0, z + 1.7), p, .02); kubus((.09, .78, 2.35), (0, 0, z + 1.7), p, .02); silinder(.62, .13, (0, 0, z + 2.86), p, .05)
    return g.isi
def _papan_nama(isi, x, y, z=0, w='#24304f', u=.42, l=1.9):
    """Papan nama kecil dari kertas tebal yang dilipat, menghadap kamera."""
    with Kumpul() as g: kubus((l, .05, .62), (0, 0, .30), mat('papan nama7', '#fffaf0', .8), .02, (-.22, 0, 0)); _angka(isi, u, (0, -.045, .30), w, (pi / 2 - .22, 0, 0))
    return induk(g.isi, (x, y, z))

# ---------- 1. tiga suntikan ----------
def zt7s_suntik():
    """Tiga suntikan tanpa jarum berdiri di rak kayu, ujungnya disumbat. Isinya udara, air, dan batang kayu."""
    r = kayu('rak spuit', '#d9a263', '#a8723c', .9, 'X', .5, .25)
    kubus((9.6, 2.1, .22), (0, .1, .11), r, .06)
    for x in (-4.55, 4.55): kubus((.24, 1.7, 2.35), (x, .1, 1.35), r, .06)
    # papan atas berlubang: bilah depan dan belakang, dan sekat di antara lubangnya
    [kubus((9.3, .42, .2), (0, .1 + s * .86, 2.35), r, .04) for s in (-1, 1)]; [kubus((w, 1.35, .2), (x, .1, 2.35), r, .03) for x, w in ((-4.02, .86), (-1.5, 1.72), (1.5, 1.72), (4.02, .86))]
    for x, j, w in ((-3.0, 'udara', MERAH), (0, 'air', BIRU), (3.0, 'kayu', HIJAU)):
        induk(_spuit(j, 0, w), (x, .1, .97)); _papan_nama(j, x, -1.25, 0)
    # benda di meja: gelas berisi air dan sumbat cadangan
    k = kaca_jernih('gelas zat7', '#9fc6d4', .9, .04, 2.0); wadah(.72, 1.5, .05, k, (6.35, .7, 0), bibir=.05); silinder(.66, .95, (6.35, .7, .07), cairan('air gelas zat7', '#7cc4ea', .6), .02)
    kubus((2.1, 1.5, .1), (-6.5, -.35, .05), mat('buku zat7', '#2f8f8a', .5, lapis=.3), .03, (0, 0, .2)); kubus((1.96, 1.38, .06), (-6.5, -.35, .12), mat('kertas zat7', '#fbf8ee', .9), .01, (0, 0, .2)); antara((-6.95, -.95, .2), (-5.75, .0, .2), .07, mat('pensil zat7', '#f0a52e', .45, lapis=.4)); [bubut([(0, 0), (.27, 0), (.30, .06), (.30, .4), (.2, .48), (0, .48)], mat('sumbat spuit' + w, w, .5, lapis=.3), (x, y, 0)) for x, y, w in ((5.35, -1.05, KUNING), (6.0, -1.35, UNGU))]
    _papan_meja('#e8c08c', '#c0935a'); _tembok('#cfe0ea', 5.5); s = kayu('rak dinding zat7', '#c98f50', '#96622f', .8); kubus((19, .9, .16), (0, 5.0, 5.0), s, .03); a = _acak(4)
    for i in range(15): h = a.uniform(.7, 1.25); w = ('#e2725b', '#f3c02e', '#5fa3a0', '#7a5fd0', '#e8edf0', '#4fae72')[i % 6]; bubut([(0, 0), (.36, 0), (.38, .05), (.38, h * .72), (.15, h * .86), (.15, h), (0, h)], mat('botol rak zat7' + w, w, .15, lapis=1), (-8.4 + 1.2 * i, 5.0, 5.08))
    _ruang(1250); kamera((0, -15.4, 5.6), (0, 0, 3.12), 38.5); return dict(terang=.06)

# ---------- 2. botol dingin di atas timbangan ----------
def _botol_air(isi=.80, tutup=BIRU, label=True, w='#bfe3f2'):
    """Botol plastik bening 600 mL yang tertutup rapat, tinggi 4,6, alasnya z = 0."""
    P = [(0, .10), (.35, .08), (.55, .0), (.74, .02), (.80, .14), (.80, .55), (.74, .66), (.80, .78), (.80, 2.35), (.74, 2.46), (.80, 2.58), (.79, 2.95), (.62, 3.45), (.34, 3.86), (.30, 3.98), (.30, 4.10)]; k = kaca_jernih('botol zat7', '#8fc4dc', .9, .04, 2.2)
    with Kumpul() as g:
        tanpa_bayang(bubut(P + [(max(r - .035, 0), z + .02) for r, z in P[::-1]], k, seg=96, sudut=50)); D = [(max(0, r - .045), z + .03) for r, z in P if z <= isi * 4.1]; q = isi * 4.1; bubut([(0, .13)] + D[1:] + [(D[-1][0] * .98, q), (0, q)], cairan('air botol zat7', '#8fcdf0', .55, .03), seg=96, sudut=50)
        t = mat('tutup botol zat7' + tutup, tutup, .4, lapis=.4); silinder(.37, .42, (0, 0, 4.08), t, .06); [kubus((.03, .05, .34), (.375 * cos(a), .375 * sin(a), 4.28), mat('alur tutup zat7', campur(tutup, '#0a1428', .25), .5), .01, (0, 0, a + pi / 2)) for a in [2 * pi * i / 28 for i in range(28)]]; silinder(.36, .07, (0, 0, 3.98), t, .02)
        if label: bubut([(.815, 1.0), (.825, 1.0), (.825, 2.1), (.815, 2.1), (.815, 1.0)], mat('label zat7', '#2f7fd6', .45, lapis=.4), seg=96); bubut([(.828, 1.22), (.834, 1.22), (.834, 1.88), (.828, 1.88), (.828, 1.22)], mat('pita label zat7', '#fdfbf4', .5), seg=96)
    return g.isi
def _timbangan_dapur(angka, x, y, s=1, putar=0):
    """Timbangan dapur digital: piring kaca bundar di atas badan putih, layarnya di depan."""
    with Kumpul() as g:
        b = mat('badan timbangan7', '#f4f5f7', .35, lapis=.6); kubus((4.2, 3.6, .46), (0, 0, .30), b, .2, seg=6); [silinder(.28, .1, (a, c, 0), mat('kaki timbangan7', '#3a3f4a', .8), .02) for a in (-1.6, 1.6) for c in (-1.3, 1.3)]
        silinder(1.72, .12, (0, .28, .56), baja('piring timbangan7', '#d6dbe3', .2), .04, seg=96); kubus((1.95, .05, .46), (0, -1.79, .30), mat('bingkai layar7', '#2a303c', .4, lapis=.5), .05); kubus((1.72, .05, .36), (0, -1.81, .30), mat('layar7', '#bfe0b4', .3, pijar=.35), .02); _angka(angka, .32, (0, -1.845, .30), '#17241a'); [silinder(.13, .05, (q, -1.78, .30), mat('tombol7' + w, w, .4, lapis=.4), .02, (pi / 2, 0, 0)) for q, w in ((-1.4, '#2f9d5c'), (1.4, '#8a92a3'))]
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def zt7s_botol():
    """Botol air dingin yang tertutup rapat, baru keluar dari kulkas, berdiri di atas timbangan dapur yang menunjuk 620 g."""
    _timbangan_dapur('620 g', .9, -.4, 1.0, -.08); induk(_botol_air(), (.92, -.12, .68))
    with Kumpul() as g: _kulkas(1.75, '#5f9fb0')
    induk(g.isi, (-4.9, 4.6, -4.3), (0, 0, .30), .66)
    # meja dapur, lap, dan buah
    kubus((19, 5.2, .4), (7.0, .0, -.2), kayu('meja dapur zat7', '#dcae74', '#ab7a44', .5, 'X', .42, .3), .08)
    _kain('#f6efe2', '#d9493a', (2.6, 1.9), (4.6, -1.0, .02), .18); bubut([(0, 0), (.9, 0), (1.5, .55), (1.62, .95), (1.52, .95), (1.38, .6), (.85, .12), (0, .12)], _keramik('#f0ead9'), (5.1, 1.0, 0)); [bola(.52, (5.1 + a, 1.0 + b, .72 + c), mat('jeruk zat7', '#f08c22', .42, lapis=.3, benjol=.3, frek=26, jarak=.012), (1, 1, .95), 36) for a, b, c in ((-.5, -.2, 0), (.45, -.35, .02), (.1, .45, .05), (0, -.05, .62))]
    _ubin(7.4, '#f3f1e8', '#8fc0b6', -2.2, 36, 12); kubus((70, 12, .3), (0, 4, -4.4), kayu('lantai dapur zat7', '#c99a64', '#94683c', .4, 'X', .5, .2), 0)
    langit([(-1, '#c9b8a5'), (0, '#fff4e4'), (1, '#e9f2ff')], .6); lampu((-5, -8, 9), 1150, 4, '#fff1da', (1, 0, 1)); lampu((9, -6, 6), 380, 5, '#e2ecff', (1, 0, 1)); kamera((-.55, -14.6, 5.0), (-.55, 0, 2.2), 38); return dict(terang=.07)

# ---------- 3. panci es di atas kompor ----------
def _es7(x, y, z, u, b):
    a = _acak(b); rot = [a.uniform(-.6, .6) for _ in range(3)]; tanpa_bayang(kubus((u, u, u), (x, y, z), mat('es zat7', '#dff3fc', .06, lapis=1, alfa=.62, pijar=.10), u * .16, rot, 5), kubus((u * .52, u * .52, u * .52), (x, y, z), mat('keruh es zat7', '#ffffff', .9, alfa=.55, pijar=.15), u * .16, rot, 4))
def _termometer_digital(p, q, angka, layar_, w='#f3f5f8'):
    """Termometer dapur: batang baja dari ujung p ke pegangan q, kabelnya menuju layar di layar_."""
    antara(p, q, .055, baja('batang termometer7', '#d9dee6', .2)); d = (V(q) - V(p)).normalized(); antara(q, tuple(V(q) + d * .85), .15, mat('pegangan termometer7', '#2b313d', .5, lapis=.3), .19); x, y, z = layar_
    pipa([tuple(V(q) + d * .85), tuple(V(q) + d * 1.25 + V((.35, 0, .1))), ((q[0] + x) / 2 + .8, (q[1] + y) / 2, max(q[2], z) + .35), (x - .1, y + .1, z + 1.35), (x, y + .12, z + .9)], .035, mat('kabel termometer7', '#3a414f', .6))
    with Kumpul() as g: kubus((2.3, .42, 1.5), (0, 0, .75), mat('badan termometer7', w, .35, lapis=.5), .14, seg=5); kubus((1.95, .05, .82), (0, -.2, .92), mat('bingkai layar7', '#2a303c', .4, lapis=.5), .04); kubus((1.78, .05, .68), (0, -.215, .92), mat('layar7', '#bfe0b4', .3, pijar=.35), .02); _angka(angka, .50, (0, -.25, .92), '#17241a'); [silinder(.10, .05, (a, -.2, .27), mat('tombol7' + c, c, .4, lapis=.4), .02, (pi / 2, 0, 0)) for a, c in ((-.5, '#d9493a'), (0, '#8a92a3'), (.5, '#2f62d9'))]
    induk(g.isi, (x, y, z), (-.12, 0, -.22))
def zt7s_panci():
    """Panci kaca berisi campuran es batu dan air di atas api kompor. Termometer dapur di dalamnya menunjuk 0 derajat Celsius."""
    kubus((30, 9, .6), (0, .8, -.3), mat('kaca kompor zat7', '#22262f', .14, lapis=1), .1)
    with Kumpul() as g: _tungku_dapur(0, 0, True)
    induk(g.isi, (-.6, .2, 0), (0, 0, .2), .92)
    k = kaca_jernih('panci kaca7', '#9fc9d8', 1, .04, 2.0); R, z0 = 2.35, .94; tanpa_bayang(bubut([(0, 0), (R - .3, 0), (R - .05, .12), (R, .4), (R, 2.35), (R + .12, 2.42), (R + .12, 2.5), (R - .04, 2.5), (R - .08, 2.35), (R - .08, .42), (R - .15, .2), (R - .35, .1), (0, .1)], k, (-.6, .2, z0), seg=128, sudut=50)); b = baja('gelang panci7', '#c8ced8', .22); bubut([(R + .01, 2.14), (R + .07, 2.14), (R + .07, 2.40), (R + .01, 2.40), (R + .01, 2.14)], b, (-.6, .2, z0), seg=96)
    for s in (-1, 1): pipa([(-.6 + s * (R + .03), -.35, z0 + 2.26), (-.6 + s * (R + .75), -.28, z0 + 2.3), (-.6 + s * (R + .75), .68, z0 + 2.3), (-.6 + s * (R + .03), .75, z0 + 2.26)], .12, mat('pegangan panci7', '#2b313d', .5, lapis=.3))
    silinder(R - .10, 1.42, (-.6, .2, z0 + .11), cairan('air panci7', '#7cc7ee', .50, .03), .12); a = _acak(9); T = []
    for i in range(4000):
        x, y = a.uniform(-1.85, 1.85), a.uniform(-1.85, 1.85); z = a.uniform(1.12, 1.62)
        if hypot(x, y) < 1.75 and all((x - p) ** 2 + (y - q) ** 2 + (z - r) ** 2 > .74 ** 2 for p, q, r in T): T.append((x, y, z))
        if len(T) == 17: break
    [_es7(-.6 + x, .2 + y, z0 + z, .66, i) for i, (x, y, z) in enumerate(T)]
    _termometer_digital((.35, -.35, z0 + .55), (1.62, -.62, z0 + 3.05), '0 °C', (4.75, -.9, 0))
    # kenop kompor, botol minyak, sendok sayur
    kubus((30, .5, 1.5), (0, -3.75, -1.0), mat('muka kompor7', '#c7ccd5', .25, logam=.8), .08); [(silinder(.42, .4, (x, -4.0, -.85), mat('kenop kompor7', '#2b313d', .45, lapis=.4), .06, (pi / 2, 0, 0)), kubus((.08, .06, .34), (x + (.14 if i == 1 else 0), -4.42, -.72), mat('tanda kenop7', '#f4f5f7', .5), .01, (0, (.5 if i == 1 else 0), 0))) for i, x in enumerate((-4.2, -.6, 3.0))]
    bubut([(0, 0), (.55, 0), (.58, .08), (.58, 1.7), (.30, 2.35), (.20, 2.6), (.20, 3.1), (0, 3.1)], mat('botol minyak7', '#e9b93a', .1, lapis=1, alfa=.85), (-5.3, 1.9, 0)); silinder(.24, .3, (-5.3, 1.9, 3.08), mat('tutup minyak7', '#d9493a', .4, lapis=.4), .04)
    silinder(.75, 1.7, (-6.9, 1.7, 0), _keramik('#5fa3a0'), .1); [antara((-6.9 + p, 1.7 + q, 1.2), (-6.9 + p * 2.4, 1.7 + q * 2, 3.6 + i * .2), .07, kayu('sendok kayu7', '#d9a566', '#9c6a38', 1, 'Z')) for i, (p, q) in enumerate(((-.3, .1), (.1, -.1), (.35, .15)))]
    _ubin(4.9, '#f6f3ea', '#f0a86a', .7, 26, 9); langit([(-1, '#c9b8a5'), (0, '#fff4e4'), (1, '#e9f2ff')], .5); lampu((-6, -7, 9), 1050, 4, '#fff0d8', (0, 0, 1)); lampu((8, -7, 6), 330, 5, '#e2ecff', (1, 0, 1)); kamera((.7, -13.0, 5.6), (.7, 0, 1.75), 38.5); return dict(terang=.07)

# ---------- 4. dua keping di toko emas ----------
def _emas(): return mat('emas zat7', '#ffc83d', .20, logam=1, benjol=.02, frek=30)
def _keping_emas(x, y, rot=0, s=1):
    """Keping logam 2,6 x 1,5 x 0,42 bertepi miring dengan bidang cekung di atasnya."""
    m = _emas(); a, b, h = 1.3, .75, .42
    with Kumpul() as g:
        kubus((2 * a, 2 * b, h), (0, 0, h / 2), m, .10, seg=6); kubus((2 * a - .36, 2 * b - .36, .05), (0, 0, h + .005), mat('bidang emas7', '#f0b02c', .36, logam=1, benjol=.05, frek=24), .02); P = [(-a + .16, -b + .16), (a - .16, -b + .16), (a - .16, b - .16), (-a + .16, b - .16)]; pipa([(p, q, h + .02) for p, q in P], .035, m, siklik=True, jenis='POLY')
        _angka('EMAS', .42, (0, .0, h + .035), '#8a5a10', (0, 0, 0))
    return induk(g.isi, (x, y, 0), (0, 0, rot), s)
def zt7s_emas():
    """Dua keping kuning mengilap yang persis sama bentuk dan ukurannya, di atas baki beludru di toko emas."""
    bl = mat('beludru7', '#26386f', .95, sss=.1, benjol=.35, frek=60, jarak=.012); kubus((10.4, 4.9, .22), (0, 0, .11), kayu('baki toko', '#6b3f22', '#43240f', .9, 'X', .35, .5), .08); kubus((9.7, 4.2, .16), (0, 0, .2), bl, .06)
    with Kumpul() as g: _keping_emas(-2.25, -.1, .10, 1.32); _keping_emas(2.25, -.1, -.10, 1.32)
    induk(g.isi, (0, 0, .28))
    # kaca pembesar, sarung tangan, perhiasan di belakang
    b = baja('gelang kuningan7', '#d9b25a', .25); pipa([(6.2 + .78 * cos(a), -1.05 + .78 * sin(a), .12) for a in [2 * pi * i / 48 for i in range(48)]], .09, b, siklik=True); silinder(.74, .06, (6.2, -1.05, .08), kaca_jernih('lensa zat7', '#a9cfe0', 1, .03, 2.4), .02); antara((6.72, -1.65, .13), (7.75, -2.75, .13), .13, kayu('gagang lup7', '#7a4526', '#4d2912', 1, 'X'))
    for i, (x, w) in enumerate(((-6.6, '#26386f'), (-3.9, '#8d1f33'), (-1.3, '#1f5a4a'), (1.3, '#26386f'), (3.9, '#8d1f33'), (6.6, '#1f5a4a'))):   # leher peraga dan kalung
        bubut([(0, 0), (.80, 0), (.85, .1), (.72, .5), (.42, 1.15), (.30, 1.75), (.30, 2.25), (0, 2.3)], mat('peraga' + w, w, .95, benjol=.3, frek=50, jarak=.01), (x, 4.3, .2)); [bola(.075, (x + (.80 - .03 * k) * cos(a) * (.55 + .06 * k), 4.3 - .30 - .50 * sin(a) * (.72 + .10 * k), 1.45 - .72 * sin(a) * (1 + .16 * k)), _emas(), seg=14) for k in (0, 2) for a in [pi * j / 26 for j in range(27)]]; bola(.15, (x, 4.3 - .80, .55), mat('permata7%d' % (i % 3), ('#d92f4a', '#2f7fe0', '#2fae72')[i % 3], .05, lapis=1), (1, .7, 1.2), 20)
    kubus((24, 2.6, .5), (0, 4.4, -.05), mat('lemari kaca toko', '#f0e6d4', .4, lapis=.4), .06); [antara((x, 3.0, 0), (x, 3.0, 5.6), .06, b) for x in (-8.4, 8.4)]; antara((-8.4, 3.0, 5.6), (8.4, 3.0, 5.6), .06, b)
    kubus((46, 30, .4), (0, 6, -.2), mat('kaca meja toko', '#23344a', .1, lapis=1), 0); _tembok('#f1dfc2', 7.5); [silinder(.5, .12, (x, 6.4, 6.1), pijar('lampu toko', '#ffe9bd', 6), .02) for x in (-6, -2, 2, 6)]
    langit([(-1, '#4a3a2c'), (0, '#ffe9c8'), (1, '#fff6e6')], .55); lampu((-5, -6, 8), 900, 3, '#fff0d2', (0, 0, .4)); lampu((6, -4, 6), 420, 3, '#ffe2b4', (0, 0, .4)); lampu((0, 6, 8), 500, 5, '#fff4e0', (0, 2, .5)); kamera((0, -11.6, 6.9), (0, .25, .75), 41); return dict(terang=.05)

# ---------- 5. jeruk utuh dan jeruk dikupas ----------
def _jeruk_utuh(p, r, rot=(0, 0, 0)):
    with Kumpul() as g: bola(r, (0, 0, 0), mat('kulit jeruk7', '#f28a1a', .40, lapis=.4, benjol=.35, frek=30, jarak=.012, sss=.15), (1, 1, .94), 96); bola(r * .10, (0, 0, r * .92), mat('tampuk jeruk7', '#6f8a35', .8), (1, 1, .5), 20); [antara((0, 0, r * .95), (r * .13 * cos(a), r * .13 * sin(a), r * .93), r * .03, mat('tampuk jeruk7', '#6f8a35', .8), r * .012) for a in [2 * pi * i / 5 for i in range(5)]]
    return induk(g.isi, tuple(p), rot)
def _jeruk_kupas(p, r, rot=(0, 0, 0), n=10):
    """Jeruk tanpa kulit: juringnya kelihatan, sisa serat putihnya tipis."""
    d = mat('daging jeruk7', '#f9a53a', .32, lapis=.55, sss=.35, benjol=.25, frek=16, jarak=.02, ragam=.35, gelap='#f38a1c', frek2=7); s = mat('serat jeruk7', '#fff1d2', .85, sss=.2)
    def f(i, j, k=1.0):
        t, q = 2 * pi * i, pi * (.012 + .976 * j); g = abs(sin(n * t / 2)) ** .45; a = r * (.90 + .10 * g * sin(q) ** .5) * k; return a * sin(q) * cos(t), a * sin(q) * sin(t), .90 * a * cos(q) * (1 - .10 * exp(-(sin(q) / .22) ** 2))
    with Kumpul() as g:
        lembar(f, 240, 60, d); [pipa([f(c / n, .02 + .96 * j / 24, 1.004) for j in range(25)], r * .012, s, sisi=3) for c in range(n)]; a = _acak(3)
        for c in range(n):
            for _ in range(3): j0 = a.uniform(.1, .7); w = a.uniform(-.25, .25); pipa([f((c + .10 + w * k / 5 * .8 + .1) / n, j0 + .20 * k / 5, 1.004) for k in range(6)], r * .006, s, sisi=2)
        bola(r * .13, (0, 0, .78 * r), s, (1, 1, .35), 20)
    return induk(g.isi, tuple(p), rot)
def _kulit_jeruk(p, r, a0, a1, rot, b=0):
    """Potongan kulit jeruk melengkung: luar jingga, dalam putih."""
    k, d = mat('kulit jeruk7', '#f28a1a', .40, lapis=.4, benjol=.35, frek=30, jarak=.012, sss=.15), mat('dalam kulit jeruk7', '#fdf0d6', .9, benjol=.3, frek=18); a = _acak(b); w = [a.uniform(-.10, .10) for _ in range(8)]
    def f(i, j, q=1.0): t = a0 + (a1 - a0) * i; u = .35 + 1.35 * j + w[int(i * 7)] * (1 if j in (0, 1) else 0); return r * q * sin(u) * cos(t), r * q * sin(u) * sin(t), r * q * cos(u)
    with Kumpul() as g: lembar(f, 20, 16, k); lembar(lambda i, j: f(i, j, .93), 20, 16, d)
    return induk(g.isi, tuple(p), rot)
def zt7s_jeruk():
    """Mangkuk kaca berisi air. Di sampingnya ada jeruk utuh dan jeruk yang kulitnya sudah dikupas habis."""
    k = kaca_jernih('mangkuk kaca7', '#8fc0d2', 1, .04, 2.0); R = 2.75; P = [(1.25, 0), (1.5, .02), (1.62, .12), (2.15, .62), (2.55, 1.35), (R, 2.35), (R + .06, 2.9)]; tanpa_bayang(bubut([(0, .0)] + P + [(R - .02, 2.9), (R - .08, 2.35), (2.46, 1.38), (2.07, .70), (1.55, .24), (0, .2)], k, (-2.6, .5, 0), seg=128, sudut=50)); bubut([(0, .21), (1.54, .25), (2.05, .71), (2.44, 1.38), (2.64, 2.18), (0, 2.18)], cairan('air mangkuk7', '#79c5ee', .42, .02), (-2.6, .5, 0), seg=128, sudut=40)
    _jeruk_utuh((2.25, .15, 1.02), 1.08, (.18, .1, .4)); _jeruk_kupas((5.0, -.35, .90), 1.0, (.35, .12, .2)); _kulit_jeruk((3.35, -2.0, 1.02), 1.08, .3, 1.75, (pi, 0, .3), 1); _kulit_jeruk((5.1, -2.35, 1.02), 1.08, 0, 1.35, (pi, .15, 1.9), 2); _kulit_jeruk((6.9, -1.5, 1.02), 1.08, 0, 1.45, (pi, 0, 3.3), 3)
    lembar(lambda u, v: (2.32 + .95 * u, .12 + (v - .5) * .62 * sin(pi * min(1, u * 1.02)) ** .8, 2.02 + .24 * sin(pi * u) - .12 * u), 18, 8, mat('daun jeruk7', '#3f8f3a', .45, lapis=.4), tebal=.015)
    kubus((26, 8.6, .4), (0, .6, -.2), kayu('meja kebun7', '#e0b57e', '#b5834a', .5, 'X', .45, .25), .08); [kubus((26.02, .06, .02), (0, y, .0), mat('celah meja7', '#7d5529', .9), 0) for y in (-2.0, -.2, 1.6, 3.4)]
    _padang(z=-4.2); [pohon(x, y, -4.2, s) for x, y, s in ((-15, 15, 3.0), (-6, 18, 2.8), (4.5, 16, 2.9), (13, 15, 3.0), (21, 19, 3.0))]; [bola(1.4, (x, 10.5, -3.7), mat('semak kebun7', '#5c9a45', .9, benjol=1, frek=4, jarak=.12), (1.6, 1, .9), 28, goyang=.25) for x in (-11, -7, -2.6, 2.4, 7.6, 11.6)]; [bola(.24, (x + a, 9.6 + b * .3, -3.0 + c), mat('jeruk pohon7', '#f28a1a', .5), seg=14) for x in (-11, -2.6, 7.6) for a, b, c in ((-.7, 0, .1), (.3, 1, .5), (.8, 0, -.2))]
    _awan(-14, 60, 13, 1.9, 3); _awan(12, 62, 15, 2.0, 6); _siang8((.42, .62, -.68), 3.0, '#c9b98c', '#ffeccb', .8); lampu((-5, -10, 8), 520, 6, '#fff3dc', (0, 0, 1)); kamera((.75, -13.4, 5.6), (.75, .2, 1.15), 36); return dict(terang=.05)

# ---------- 6. piring pecah dan roti gosong ----------
def _potong_prisma(o, P, z0, z1):
    """Menyisakan bagian benda o yang berada di dalam prisma beralas poligon P."""
    n = len(P); k = jala('prisma', [(x, y, z0) for x, y in P] + [(x, y, z1) for x, y in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], o.data.materials[0], halus=False)
    bpy.context.view_layer.update(); b = o.modifiers.new('b', 'BOOLEAN'); b.operation = 'INTERSECT'; b.object = k; b.solver = 'EXACT'; _pakai_pengubah(o); bpy.data.objects.remove(k, do_unlink=True); return o
def _piring_pecah(x, y, R=1.9, n=7, b=12, renggang=(.10, .42), z=0):
    """Piring keramik bertepi biru yang pecah menjadi n keping berserakan."""
    a = _acak(b); c = (.16 * R, -.10 * R); A = [2 * pi * (i + a.uniform(-.27, .27)) / n for i in range(n)]
    def retak(q): return [(c[0] + 2.6 * R * k / 9 * cos(q) - w * sin(q), c[1] + 2.6 * R * k / 9 * sin(q) + w * cos(q)) for k in range(1, 10) for w in (a.uniform(-.075, .075) * R if k < 9 else 0,)]
    G = [retak(q) for q in A]; pr = [(0, .02), (.52 * R, .02), (.60 * R, .05), (.98 * R, .27 * R * .62), (1.0 * R, .30 * R * .62), (.965 * R, .30 * R * .62), (.60 * R, .115), (.50 * R, .085), (0, .085)]; tp = [(.80 * R, .1175 * R), (.955 * R, .1775 * R), (.952 * R, .1885 * R), (.80 * R, .130 * R), (.80 * R, .1175 * R)]
    for i in range(n):
        q1, q2 = A[i], A[(i + 1) % n] + (2 * pi if i == n - 1 else 0); P = [c] + G[i] + [(c[0] + 2.6 * R * cos(q), c[1] + 2.6 * R * sin(q)) for q in [q1 + (q2 - q1) * k / 6 for k in range(1, 6)]] + G[(i + 1) % n][::-1]; qm = (q1 + q2) / 2; d = a.uniform(*renggang) * R
        with Kumpul() as g: _potong_prisma(bubut(pr, _keramik('#fbfaf5'), seg=128, sudut=40), P, -.5, 1.5); _potong_prisma(bubut(tp, mat('tepi biru7', '#2f62d9', .25, lapis=.7), seg=128, sudut=40, tutup=False), P, -.5, 1.5)
        induk(g.isi, (x + d * cos(qm), y + d * sin(qm), z + a.uniform(0, .02)), (a.uniform(-.05, .05), a.uniform(-.05, .05), a.uniform(-.22, .22)))
    [lempeng([(r * cos(t + e), r * sin(t + e)) for t, r in ((0, .13 * R / 1.9 * k), (2.0, .10 * k), (4.1, .15 * k))], .05, _keramik('#fbfaf5'), (x + c[0] + p, y + c[1] + q, z + .04), (0, 0, e), tumpul=.01) for p, q, k, e in ((.35, -.5, 1, .3), (-.7, .35, .8, 1.2), (.95, .5, .9, 2.0), (-.2, -1.05, .7, .8), (-1.35, -.55, .8, 2.6))]
def _roti_iris(m1, m2, u=1.0):
    """Irisan roti tawar tegak di bidang xz, lebar 1,5 u, alasnya z = 0. m1 bahan mukanya, m2 bahan kulitnya."""
    P = [(-.62, 0), (.62, 0), (.68, .10), (.66, .80), (.80, .98), (.78, 1.22), (.58, 1.40), (.30, 1.46), (-.30, 1.46), (-.58, 1.40), (-.78, 1.22), (-.80, .98), (-.66, .80), (-.68, .10)]
    with Kumpul() as g: profil([(x * u, z * u) for x, z in P], .20 * u, m2, 0, .05 * u); profil([(x * u * .90, .06 * u + z * u * .92) for x, z in P], .225 * u, m1, 0, .02 * u)
    return g.isi
def _gosong(): return mat('gosong7', '#2c1a13', .95, benjol=1, frek=20, jarak=.03, ragam=.7, gelap='#0f0a08', frek2=4), mat('kulit gosong7', '#1d110c', .9, benjol=.8, frek=16)
def zt7s_piring():
    """Piring yang jatuh dan pecah di sebelah kiri, roti yang gosong di pemanggang dan di talenan di sebelah kanan."""
    _piring_pecah(-3.15, -.65, 1.95)
    m = mat('pemanggang7', '#d9493a', .22, lapis=1); b = baja('krom pemanggang7', '#d6dbe3', .2)
    with Kumpul() as g:
        kubus((3.7, 1.9, 1.95), (0, 0, 1.12), m, .42, seg=8); kubus((3.2, 1.45, .12), (0, 0, 2.06), b, .05); kubus((3.76, 1.96, .16), (0, 0, .28), b, .06); [kubus((2.5, .34, .10), (0, y, 2.10), mat('celah pemanggang', '#15161b', .8), .04) for y in (-.32, .32)]; kubus((.26, .42, .16), (1.98, -.25, 1.35), mat('tuas pemanggang', '#24272f', .5, lapis=.3), .05); silinder(.24, .12, (1.80, .40, .85), b, .03, (0, pi / 2, 0)); [silinder(.16, .16, (x, y, .02), mat('kaki pemanggang', '#24272f', .7), .03) for x in (-1.4, 1.4) for y in (-.6, .6)]
        for y, z in ((-.32, 1.36), (.32, 1.46)): induk(_roti_iris(*_gosong(), 1.1), (0, y, z))
    induk(g.isi, (3.0, .95, 0), (0, 0, -.14)); kepulan(2.8, .9, 3.05, 3.0, .34, '#8b8784', 11, (.10, .05), .28, 3)
    k = kayu('talenan7', '#c68a52', '#94602f', 1, 'X', .5, .2); lempeng([(-1.5, -.85), (1.5, -.85), (1.6, -.75), (1.6, .75), (1.5, .85), (-1.5, .85), (-1.6, .75), (-1.6, -.75)], .16, k, (3.2, -1.7, .08), (0, 0, .10), tumpul=.03)
    with Kumpul() as g: induk(_roti_iris(*_gosong(), 1.0), (0, -.72, 0), (-pi / 2, 0, 0))
    induk(g.isi, (3.05, -1.65, .27), (0, 0, .22)); [bola(r, (x, y, z), mat('remah gosong', '#1b110d', .95, benjol=1, frek=12), (1.3, 1, .6), 10, goyang=.4) for x, y, z, r in ((4.2, -1.35, .19, .05), (4.45, -1.9, .19, .04), (1.95, -1.25, .19, .045), (4.25, -2.25, .19, .035), (5.1, -1.7, .03, .04), (1.45, -2.35, .03, .04))]
    kubus((40, 9.4, .4), (0, 1.1, -.2), kayu('meja makan7', '#e6c08e', '#bb8d56', .5, 'X', .42, .3), .06); _ubin(6.2, '#f4f1e6', '#f2c46a', .2, 30, 9); _ruang(1150, '#fff1da'); kamera((.15, -12.4, 6.6), (.15, -.05, 1.12), 38); return dict(terang=.07)

# ---------- 7. natrium, klorin, dan mangkuk bertutup ----------
def _labu_bulat(p, R, leher, k, isi=None, sumbat='#6b4a35'):
    """Labu bulat berleher di atas cincin gabus. isi: bahan gas atau cairan yang memenuhi bolanya."""
    x, y, z = p; Q = [pi * i / 40 for i in range(41)]; r0 = R * .24; q0 = pi - asin(r0 / R); L = [(R * sin(q), R - R * cos(q)) for q in Q if q <= q0] + [(r0, 2 * R - .06), (r0, 2 * R + leher), (r0 + .05, 2 * R + leher + .05)]
    tanpa_bayang(bubut(L + [(max(0, r - .05), h + (.05 if i < 3 else 0)) for i, (r, h) in enumerate(L)][::-1], k, (x, y, z), seg=128, sudut=50))
    if isi: tanpa_bayang(bubut([(max(0, r - .07), h + (.07 if i < 3 else 0)) for i, (r, h) in enumerate(L[:-2])] + [(r0 - .07, 2 * R + leher * .55), (0, 2 * R + leher * .55)], isi, (x, y, z), seg=128, sudut=50))
    bubut([(0, 0), (r0 - .02, 0), (r0 + .05, leher * .55), (0, leher * .55)], mat('sumbat labu7', sumbat, .85, benjol=.4, frek=20), (x, y, z + 2 * R + leher * .72), seg=48); bubut([(R * .36, -.16), (R * .62, -.16), (R * .66, -.05), (R * .60, .16), (R * .44, .14), (R * .36, 0), (R * .36, -.16)], mat('cincin gabus7', '#c99a64', .95, benjol=.6, frek=24), (x, y, z), seg=96)
def zt7s_garam():
    """Stoples natrium di dalam minyak, labu berisi gas klorin kuning kehijauan, dan mangkuk bertutup bertanda tanya."""
    k = kaca_jernih('kaca stoples7', '#9cc6d8', 1, .04, 2.0); x = -4.0; tanpa_bayang(bubut([(0, 0), (1.25, 0), (1.36, .10), (1.36, 2.5), (1.18, 2.78), (1.18, 3.0), (1.13, 3.0), (1.13, 2.75), (1.30, 2.47), (1.30, .14), (1.2, .07), (0, .07)], k, (x, .2, 0), seg=128, sudut=50)); bubut([(0, .08), (1.19, .08), (1.285, .16), (1.285, 2.05), (0, 2.05)], cairan('minyak natrium7', '#fbe9a8', .20, .03), (x, .2, 0), seg=96); bubut([(0, 0), (1.27, 0), (1.32, .05), (1.32, .42), (1.25, .5), (0, .5)], mat('tutup stoples7', '#2b313d', .5, lapis=.4), (x, .2, 2.88), seg=96)
    a = _acak(5); kn, sg = mat('kulit natrium7', '#a9adb3', .7, logam=.35, benjol=.7, frek=7, ragam=.4, gelap='#7f838b'), mat('natrium segar7', '#eef1f5', .22, logam=1)
    for i, (p, q, z, u) in enumerate(((-.55, -.25, .42, .60), (.42, -.42, .40, .56), (.02, .50, .42, .62), (-.15, -.30, .98, .54), (.45, .25, .98, .52))): r_ = [a.uniform(-.35, .35) for _ in range(3)]; kubus((u * 1.15, u, u * .9), (x + p, .2 + q, z), kn, u * .18, r_, 5); kubus((u * .92, .02, u * .68), (x + p, .2 + q - u * .5 - .005, z), sg, .01, (r_[0], r_[1], r_[2] * .3)) if i < 4 else None
    _labu_bulat((.0, .2, .18), 1.42, 1.05, k, cairan('klorin7', '#c6dc3c', .40, .4))
    x = 4.0; bubut([(0, 0), (.66, 0), (.70, .05), (.68, .14)] + [(1.50 * sin(q), .10 + 1.36 * (1 - cos(q))) for q in [pi / 2 * (.30 + .70 * i / 24) for i in range(25)]] + [(1.42, 1.46), (0, 1.2)], _keramik('#3f7fb0'), (x, .2, 0), seg=128, sudut=40); bubut([(1.54, 0), (1.58, .05), (1.55, .10)] + [(1.50 * cos(q), .10 + .78 * sin(q)) for q in [pi / 2 * i / 24 for i in range(1, 22)]] + [(.18, .90), (.17, 1.00), (.30, 1.10), (.32, 1.20), (.22, 1.30), (0, 1.33)], _keramik('#3f7fb0'), (x, .2, 1.44), seg=128, sudut=40)
    for q, t, w in ((-4.0, 'natrium', TINTA), (0, 'klorin', TINTA), (4.0, '?', MERAH)): _papan_nama(t, q, -1.75, 0, w, .44 if t != '?' else .52, 2.35 if t != '?' else 1.1)
    # penjepit, sendok, dan lembar catatan
    b = baja('penjepit zat7', '#c5cbd6', .28); [pipa([(-6.9, -1.0 + s * .03, .08), (-6.2, -.75 + s * .16, .08), (-5.75, -.62 + s * .07, .08)], .05, b) for s in (-1, 1)]
    kubus((44, 9.6, .4), (0, 1.0, -.2), mat('meja lab zat7', '#eef1f2', .3, lapis=.5), .06); kubus((44, .2, 4), (0, -3.75, -2.3), mat('muka meja zat7', '#3f7f95', .6), .02); _tembok('#b9c8dc', 5.6); s = kayu('rak dinding zat7', '#c98f50', '#96622f', .8); kubus((17, .9, .16), (0, 5.0, 4.6), s, .03); r = _acak(8)
    for i in range(14): h = r.uniform(.7, 1.2); w = ('#e8edf0', '#7a3b1c', '#3f7f95', '#7a3b1c', '#c9d3dd')[i % 5]; bubut([(0, 0), (.36, 0), (.38, .05), (.38, h * .72), (.15, h * .86), (.15, h), (0, h)], mat('botol gelap7' + w, w, .15, lapis=1), (-7.8 + 1.2 * i, 5.0, 4.68)); silinder(.18, .16, (-7.8 + 1.2 * i, 5.0, 4.68 + h), mat('tutup rak7', '#2b303a', .5), .03)
    _ruang(1200, '#fff6e8'); kamera((0, -14.2, 5.0), (0, 0, 1.92), 40); return dict(terang=.06)

# ---------- 8. teh bunga telang dan jeruk nipis ----------
def _telang(p, rot=(0, 0, 0), s=1, b=0):
    """Bunga telang yang terbuka ke arah z: satu kelopak lebar biru tua berhati putih kekuningan, dan dua kelopak kecil di pangkalnya. Pangkalnya di titik nol, ujungnya di y = 1,5."""
    m, h, kn = mat('kelopak telang', '#2f3bd0', .6, sss=.2, benjol=.2, frek=16, ragam=.35, gelap='#1d269c', frek2=3), mat('hati telang', '#f7f2cf', .6, sss=.2), mat('kuning telang', '#f0c93a', .6); a = _acak(b); w = a.uniform(0, 6)
    def z(x, y): q, t = hypot(x / .66, (y - .76) / .76), atan2(y - .76, x); return .13 * q ** 2 + .045 * q ** 3 * sin(7 * t + w) + .07 * exp(-(x / .16) ** 2) * max(0, 1 - y / 1.1)
    def f(i, j): t = 2 * pi * i; r = j * (1 + .03 * sin(9 * t + w)) * (1 - .15 * exp(-((t - pi / 2) / .20) ** 2)); x, y = .66 * r * cos(t), .76 + .76 * r * sin(t); return x, y, z(x, y)
    def hati(i, j, u, v, y0, dz): t = 2 * pi * i; x, y = u * j * cos(t), y0 + v * j * sin(t); return x, y, z(x, y) + dz
    with Kumpul() as g:
        lembar(f, 96, 16, m, tebal=.012); lembar(lambda i, j: hati(i, j, .20, .36, .52, .016), 40, 8, h, tebal=.004); lembar(lambda i, j: hati(i, j, .085, .22, .42, .026), 32, 6, kn, tebal=.004)
        for q in (-1, 1): lembar(lambda i, j, q=q: (q * (.03 + .16 * sin(pi * min(.98, .08 + .9 * j)) * i), .04 + .40 * j, .10 + .13 * sin(pi * j) * (1 - .4 * i)), 10, 14, m, tebal=.012)
        kapsul((0, -.34, .0), (0, .06, .03), .055, mat('kelopak hijau7', '#5d9440', .6), .09)
    return induk(g.isi, tuple(p), rot, s)
def _nipis(p, r, rot=(0, 0, 0), belah=False):
    """Jeruk nipis utuh, atau separuh yang penampangnya menghadap sumbu z setempat."""
    k = mat('kulit nipis7', '#6fae2f', .38, lapis=.5, benjol=.3, frek=30, jarak=.01, ragam=.25, gelap='#4f8f25')
    with Kumpul() as g:
        if not belah: bola(r, (0, 0, 0), k, (1.08, 1, 1), 64); bola(r * .16, (r * 1.08, 0, 0), k, (.8, 1, 1), 20)
        else:
            Q = [pi / 2 * i / 16 for i in range(17)]; bubut([(r * sin(q), -r * cos(q)) for q in Q] + [(r * .93, .005), (0, .005)], k, seg=96, sudut=40); bubut([(0, .008), (r * .93, .008), (r * .93, .018), (0, .018)], mat('putih nipis7', '#f2f6da', .7), seg=96)
            d = mat('daging nipis7', '#cfe58a', .2, lapis=.8, sss=.3, benjol=.35, frek=22, jarak=.02)
            for i in range(9): t = 2 * pi * i / 9; e = pi / 9 - .06; P = [(.10 * r, 0)] + [(r * .84 * cos(e * j / 6), r * .84 * sin(e * j / 6)) for j in range(-6, 7)]; o = lempeng(P, .03, d, (0, 0, .028), (0, 0, t), tumpul=.008)
    return induk(g.isi, tuple(p), rot)
def zt7s_telang():
    """Secangkir teh bunga telang yang biru tua. Di sekitarnya ada bunga telang segar dan jeruk nipis yang baru dibelah."""
    k = kaca_jernih('cangkir kaca7', '#a9cbdc', 1, .03, 2.0); bubut([(0, .04), (1.15, .04), (1.95, .20), (2.0, .27), (1.9, .27), (1.1, .13), (0, .13)], k, (-.5, .1, 0), seg=128, sudut=50)
    z = .14; tanpa_bayang(bubut([(0, 0), (.95, 0), (1.12, .10), (1.32, .8), (1.40, 1.75), (1.44, 2.1), (1.37, 2.1), (1.33, 1.75), (1.25, .82), (1.04, .16), (.92, .10), (0, .10)], k, (-.5, .1, z), seg=128, sudut=50)); bubut([(0, .11), (.92, .11), (1.03, .18), (1.24, .83), (1.315, 1.62), (0, 1.62)], cairan('teh telang7', '#1c34c0', .90, .03), (-.5, .1, z), seg=128, sudut=40); tanpa_bayang(pipa([(.86, .0, z + 1.65), (1.45, -.05, z + 1.75), (1.75, -.08, z + 1.2), (1.35, -.05, z + .62), (.78, .0, z + .62)], .10, k))
    _nipis((3.05, -.95, .70), .80, (1.02, 0, -.25), True); _nipis((4.75, -.1, .72), .78, (.95, .1, .35), True); _nipis((5.05, 1.6, .80), .82, (0, .1, .6)); _nipis((3.4, 1.55, .78), .78, (0, 0, 2.2))
    for i, (x, y, r, s, m, z) in enumerate(((-3.95, -1.75, .25, 1.18, .42, .10), (-5.75, -.95, -.35, 1.08, .40, .10), (-4.55, .35, .75, 1.05, .50, .10), (1.35, -2.35, -.55, 1.0, .40, .10), (-2.05, -2.55, -.75, .95, .36, .10), (-6.3, .95, .15, 1.0, .5, .10))): _telang((x, y, z), (m, 0, r), s, i)
    d = mat('daun telang7', '#4f9a45', .5, lapis=.3, sss=.15)
    for x, y, r in ((-4.45, -1.5, 2.6), (-2.9, -.35, .9), (-4.9, .55, 3.6), (.1, -2.35, 1.2)): c, q = cos(r), sin(r); lembar(lambda i, j, x=x, y=y, c=c, q=q: (lambda a, b: (x + a * c - b * q, y + a * q + b * c, .05 + .10 * sin(pi * j) + .10 * (i - .5) ** 2))(.95 * j, (i - .5) * .62 * sin(pi * min(1, .04 + .96 * j)) ** .8), 10, 18, d, tebal=.012)
    _kain('#fbf6ea', '#2f62d9', (5.2, 3.7), (-.4, .0, .0), .10); kubus((40, 10, .4), (0, 1.4, -.2), kayu('meja teras7', '#d8a468', '#a8763f', .5, 'X', .45, .25), .06)
    _padang(z=-4.2); [pohon(x, y, -4.2, s) for x, y, s in ((-16, 16, 3.0), (-7.5, 19, 2.8), (3.0, 17, 2.9), (11, 15, 3.0), (20, 19, 3.0))]; [bola(1.3, (x, 10, -3.6), mat('semak teras7', '#5c9a45', .9, benjol=1, frek=4, jarak=.12), (1.6, 1, .9), 28, goyang=.25) for x in (-12, -8, -3.6, 1.4, 6.6, 11)]; [bola(.16, (x + p, 8.9, -2.9 + q), mat('bunga jauh7', '#4a55dc', .6), seg=12) for x in (-12, -8, -3.6, 1.4, 6.6, 11) for p, q in ((-.8, 0), (-.2, .4), (.4, .1), (.9, .35), (.1, -.3))]
    _awan(-13, 60, 13, 1.8, 2); _awan(15, 62, 15, 1.9, 5); _siang8((.40, .62, -.68), 2.9, '#c9b98c', '#ffeccb', .8); lampu((-5, -9, 8), 560, 6, '#fff3dc', (0, 0, 1)); kamera((-.15, -11.2, 6.0), (-.15, .0, .85), 38); return dict(terang=.05)

# ---------- 9. spidol hijau dan kertas saring ----------
def _spidol(p, q, w, tutup=True, r=.23):
    """Spidol dari pangkal p ke ujung q; badan putih, pangkal dan tutupnya berwarna w."""
    p, q = V(p), V(q); L = (q - p).length
    with Kumpul() as g:
        c = mat('warna spidol' + w, w, .35, lapis=.5); bubut([(0, 0), (r * .82, 0), (r * .9, .06), (r * .9, .5), (0, .5)], c, seg=48); bubut([(r * .92, .5), (r, .56), (r, L - 1.35), (r * .96, L - 1.30), (0, L - 1.30)], mat('badan spidol7', '#f7f7f3', .4, lapis=.4), seg=48); bubut([(r * 1.004, .85), (r * 1.012, .85), (r * 1.012, 1.25), (r * 1.004, 1.25), (r * 1.004, .85)], c, seg=48)
        if tutup: bubut([(r * 1.02, L - 1.4), (r * 1.10, L - 1.35), (r * 1.06, L - .06), (r * .9, L), (0, L)], c, seg=48); kubus((.10, .10, .85), (0, -r * 1.14, L - .85), c, .03)
        else: bubut([(r * .80, L - 1.30), (r * .74, L - .70), (r * .42, L - .42), (r * .36, L - .30), (0, L - .30)], c, seg=48); bubut([(r * .32, L - .32), (r * .30, L - .06), (r * .16, L), (0, L)], mat('ujung spidol' + w, campur(w, '#0a1a10', .2), .9), seg=32)
    return induk(g.isi, tuple(p), (q - p).to_track_quat('Z', 'Y').to_euler())
def _tutup_spidol(p, w, r=.23, rot=(pi / 2, 0, .4)):
    c = mat('warna spidol' + w, w, .35, lapis=.5)
    with Kumpul() as g: bubut([(r * .95, 0), (r * 1.10, .02), (r * 1.06, 1.30), (r * .9, 1.36), (0, 1.36), (0, 1.28), (r * .9, 1.26), (r * .95, 0)], c, seg=48); kubus((.10, .10, .85), (0, -r * 1.14, .55), c, .03)
    return induk(g.isi, tuple(p), rot)
def zt7s_spidol():
    """Strip kertas saring bergaris spidol hijau tergantung di gelas. Airnya belum menyentuh garis itu."""
    k = kaca_jernih('gelas kromatografi7', '#9cc6d8', 1, .03, 2.0); X, R, H = -1.35, 1.55, 3.5; tanpa_bayang(wadah(R, H, .06, k, (X, .1, 0), bibir=.08, dasar=.12, bulat=.15)); bubut([(0, .13), (R - .12, .13), (R - .075, .18), (R - .075, .66), (0, .66)], cairan('air kromatografi7', '#7cc7ee', .5, .02), (X, .1, 0), seg=128)
    antara((X - 2.15, .1, H + .12), (X + 2.15, .1, H + .12), .11, mat('pensil gantung7', '#f0a52e', .45, lapis=.4)); antara((X + 2.15, .1, H + .12), (X + 2.5, .1, H + .12), .11, kayu('ujung pensil7', '#ecc993', '#cfa263'), .02); antara((X - 2.15, .1, H + .12), (X - 2.35, .1, H + .12), .115, mat('penghapus pensil7', '#e58c8c', .8))
    kt = mat('kertas saring7', '#fdfdf8', .95, benjol=.25, frek=60, jarak=.004); lembar(lambda i, j: (X - .52 + 1.04 * i, (lambda t: .1 - .115 * cos(t) if j > .86 else .1 - .118)(pi * (j - .86) / .14), .36 + (H - .24) * min(1, j / .86) + (.115 * sin(pi * (j - .86) / .14) if j > .86 else 0)), 6, 60, kt, tebal=.02)
    kubus((.80, .012, .13), (X, -.034, 1.22), mat('garis spidol hijau', '#1f8f45', .8), .003); kubus((1.0, .008, .018), (X, -.033, 1.10), mat('garis pensil7', '#8a8f99', .9), 0)
    _spidol((3.1, -2.05, .24), (1.05, -1.35, .24), HIJAU, False); _tutup_spidol((3.9, -1.55, .26), HIJAU, rot=(pi / 2, 0, 1.0))
    # gelas berisi spidol lain, kertas saring bundar, dan gunting
    bubut([(0, 0), (.82, 0), (.86, .06), (.86, 1.55), (.80, 1.55), (.78, .12), (0, .12)], _keramik('#f2b632'), (4.35, .8, 0), seg=96); [_spidol((4.35 + p * .4, .8 + q * .4, .2), (4.35 + p, .8 + q, 3.0 + h), w) for p, q, h, w in ((-.45, .1, 0, MERAH), (.05, .35, .2, '#2b2f38'), (.42, -.15, .05, JINGGA))]
    [silinder(1.15, .02, (-5.1 + .12 * i, -.55 + .1 * i, .02 + .025 * i), kt, .004, seg=96) for i in range(4)]; kubus((3.3, .9, .02), (-4.9, -2.1, .02), kt, .004, (0, 0, .12)); g_ = baja('gunting7', '#cfd5de', .22); hj = mat('gagang gunting7', '#2f62d9', .4, lapis=.4)
    with Kumpul() as g: [lempeng([(0, -.09), (1.9, -.02), (1.95, .02), (0, .12)], .04, g_, (0, 0, .05 + .04 * i), (0, 0, s * .16), tumpul=.008) for i, s in enumerate((-1, 1))]; [pipa([(-.75 + .42 * cos(t), s * .42 + .30 * sin(t), .08) for t in [2 * pi * j / 24 for j in range(24)]], .075, hj, siklik=True) for s in (-1, 1)]; [antara((0, 0, .08), (-.42, s * .30, .08), .07, hj) for s in (-1, 1)]; silinder(.09, .14, (.05, 0, .02), g_, .02)
    induk(g.isi, (-4.6, 1.6, 0), (0, 0, .5))
    _papan_meja('#e8c08c', '#c0935a', 'meja kromatografi7'); _tembok('#d6e6da', 6.0); _ruang(1200); kamera((.0, -12.2, 5.2), (.0, 0, 1.75), 38.5); return dict(terang=.07)

# ---------- cerita: dua ribu tahun air dikira unsur ----------
def _nyala7(x, y, z, t=1.0, daya=70):
    bubut([(0, 0), (.16 * t, .08 * t), (.24 * t, .36 * t), (.17 * t, .74 * t), (.06 * t, 1.10 * t), (0, 1.22 * t)], nyala_bahan('api cerita7', '#ff9330', 4, .9, 1.4), (x, y, z), seg=40); bubut([(0, 0), (.09 * t, .06 * t), (.12 * t, .26 * t), (.05 * t, .55 * t), (0, .62 * t)], nyala_bahan('api cerita dalam7', '#ffe08a', 6, .95, 1.2), (x, y, z + .02), seg=32); titik((x, y - .1, z + .6 * t), daya, '#ffb066', .12)
def zt7s_yunani():
    """Teras berpilar di tepi laut. Seorang filsuf berjubah berdiri di belakang meja batu dengan empat mangkuk: api, air, tanah, dan sehelai bulu yang melayang."""
    M = 2.25; G, tG = (-.10, .75, 2.33), -.04; H = V((-1.55, -.85, 3.42)); kr = '#6f655c'
    _tokoh_tua(G, tG, 1.06, baju='#f6efdf', jubah=True, serong='#2f6fb0', kulit='#d3a077', rambut=kr, gaya='ikal', janggut=kr, besar=.94, sepatu='#8a5a38', tangan=((tuple(_lokal(H, G, tG, 1.06)), _putar_ke((-.45, -.55, -.45), tG), _putar_ke((-.3, .2, -.9), tG), (.05, .5, .7, .8)), ((.72, -.70, 1.02), (.25, -.85, .10), (0, .2, 1), .1)), kutub=((-.7, .2, -1), (.8, .5, -.8)), kepala=(-.12, .14, .04), raut='terbuka')
    bt = mat('batu meja', '#e2d5bd', .5, lapis=.3, ragam=.3, gelap='#cbbb9c', frek2=2); kubus((8.4, 2.1, .24), (0, -1.15, M - .12), bt, .06); kubus((7.9, 1.8, .10), (0, -1.15, M - .28), bt, .03); [kubus((.8, 1.5, 1.95), (x, -1.15, .97), bt, .08) for x in (-3.0, 3.0)]
    tl = lambda x, w, r=.72: bubut([(0, 0), (r * .45, 0), (r * .48, .06), (r * .40, .12), (r * .86, .30), (r, .62), (r * .96, .66), (r * .88, .60), (r * .74, .36), (0, .24)], mat('gerabah7' + w, w, .5, lapis=.35), (x, -1.35, M), seg=96, sudut=45)
    tl(-2.9, '#5a3a2a'); a = _acak(3); [bola(.12, (-2.9 + a.uniform(-.34, .34), -1.35 + a.uniform(-.28, .28), M + .46), mat('arang7', '#231812', .9, benjol=1, frek=8, pijar=.0), (1.2, 1, .8), 14, goyang=.3) for _ in range(9)]; [_nyala7(-2.9 + p, -1.35 + q, M + .46, t, d) for p, q, t, d in ((0, 0, .95, 90), (-.26, .1, .62, 0.01), (.27, -.02, .68, .01))]
    tl(-1.0, '#b5562e'); silinder(.60, .02, (-1.0, -1.35, M + .47), cairan('air gerabah7', '#5fb7e6', .9, .03), .005, seg=80)
    tl(1.0, '#b5562e'); bola(.62, (1.0, -1.35, M + .42), mat('tanah cerita7', '#6b4327', .95, benjol=1, frek=9), (1, 1, .46), 48, goyang=.08, frek=6); tn = mat('tunas7', '#5fa043', .5, sss=.2); pipa([(1.0, -1.35, M + .62), (1.02, -1.36, M + .85), (1.0, -1.35, M + 1.05)], .028, tn); [bola(.13, (1.0 + q * .13, -1.35, M + 1.08), tn, (1.25, .55, .28), 20, (0, -q * .5, 0)) for q in (-1, 1)]
    tl(2.9, '#5a3a2a'); _pena((2.42, -1.42, M + 1.05), .32, .95); [pipa([(2.55 + .34 * i, -1.6, M + .70 + .02 * i), (2.62 + .34 * i, -1.6, M + .82), (2.52 + .34 * i, -1.6, M + .94)], .012, mat('angin7', '#ffffff', .9, alfa=.55, pijar=.4), sisi=4) for i in range(3)]
    [_pilar(x, 3.4) for x in (-6.2, -3.3, 3.3, 6.2)]; kubus((60, .5, .9), (0, 4.4, .45), mat('dinding rendah', '#e6d6b8', .8, ragam=.2, gelap='#d3c09c', frek2=1.5), .04); kubus((60, .9, 1.4), (0, 3.4, 9.0), mat('balok marmer', '#efe4cf', .6), .05); kubus((40, 14, .2), (0, 0, -.1), mat('lantai marmer', '#d8c5a4', .3, lapis=.4, ragam=.2, gelap='#c4ae88', frek2=1), 0)
    kubus((300, 160, .2), (0, 90, -2.2), mat('laut cerita7', '#2f86c4', .12, lapis=1, benjol=.6, frek=1.2, jarak=.12), 0); [bola(r, (x, y, -r * .35 - 1.4), mat('pulau' + str(x), c, .95, ragam=.25, gelap='#7a8f63', frek2=.6), (1.9, .7, .55), 40) for x, y, r, c in ((-26, 96, 12, '#94a878'), (24, 110, 15, '#8ba274'), (-4, 128, 10, '#a3b388'))]; [_awan(x, 120, z, q, i) for i, (x, z, q) in enumerate(((-34, 30, 3.4), (6, 35, 3.8), (40, 28, 3.2)))]
    _siang8((.45, .62, -.68), 2.9, '#b9b08c', '#ffeccb', .8); lampu((-5, -9, 8), 900, 4, '#ffeccb', (0, 0, 3)); lampu((7, -8, 6), 320, 4, '#e6efff', (1, 0, 3)); kamera((0, -12.4, 4.7), (0, 0, 3.42), 44); return dict(terang=.05)
def _bak_gas(x, y, r, isi, w='#5fb7e6', t=2.6):
    """Stoples terbalik di bak air: isi = bagian yang terisi gas (0 sampai 1)."""
    k = kaca_jernih('stoples gas7', '#9cc6d8', 1, .04, 2.0); Q = [pi / 2 * i / 16 for i in range(17)]; z1 = t - r * .62; tanpa_bayang(bubut([(r, 0)] + [(r * cos(q) ** .75, z1 + r * .62 * sin(q)) for q in Q[:-1]] + [(0, t), (0, t - .06)] + [((r - .06) * cos(q) ** .75, z1 + (r * .62 - .06) * sin(q)) for q in Q[-2::-1]] + [(r - .06, 0), (r, 0)], k, (x, y, .42), seg=96, sudut=50)); bola(.13, (x, y, .42 + t + .10), k, seg=24)
    h = (t - .2) * (1 - isi); silinder(r - .07, h, (x, y, .44), cairan('air stoples7', w, .62, .03), .02, seg=80) if h > .05 else None
def zt7s_london():
    """Ruang kerja di London. Seorang ilmuwan memandang bola kaca yang dinding dalamnya berembun; di sebelahnya dua stoples gas di bak air, yang satu berisi dua kali lipat."""
    G, tG, sG = (-2.35, 1.05, -.62), .52, 1.12; C = V((.55, .10, 1.62)); b = mat('kuningan bola7', '#c9983f', .26, logam=1); rb = '#d9d3c8'; T = C + V((-1.35, -.10, -.35))
    _tokoh_tua(G, tG, sG, leher=(.12, -.30, 1.70), baju='#6a5a86', jas='#6a5a86', lengan='panjang', celana='#4a3f60', kulit='#e6bd97', rambut=rb, gaya='gondrong', besar=.94, kerah='#fbf7ec', ujung_lengan='#fbf7ec', kancing=False, kepala=(.10, .12, .02), raut='tenang', tangan=((tuple(_lokal((-1.75, -.85, .12), G, tG, sG)), _putar_ke((.7, -.7, -.05), tG), (0, 0, -1), .15), (tuple(_lokal(T, G, tG, sG)), _putar_ke((.95, -.15, .25), tG), _putar_ke((.2, -.3, .9), tG), .2)), kutub=((-.8, .3, -.8), (.7, .5, -.8)))
    # bola kaca bertangkai kuningan, dua kawat dan loncatan apinya, embun di dalamnya
    R = 1.02; tanpa_bayang(bola(R, tuple(C), kaca_jernih('bola gas7', '#9fcbe0', 1, .03, 2.0), seg=96)); bubut([(0, 0), (.62, 0), (.66, .06), (.55, .14), (.16, .22), (.09, .34), (.09, .52), (.20, .60), (.26, .68), (0, .68)], b, (C.x, C.y, 0), seg=72); antara((C.x, C.y, C.z + R - .02), (C.x, C.y, C.z + R + .34), .16, b, .13); antara((C.x - .22, C.y, C.z + R + .24), (C.x + .22, C.y, C.z + R + .24), .045, b); a = _acak(6)
    for s in (-1, 1): pipa([(C.x + s * 1.22, C.y - .1, C.z + .62), (C.x + s * .95, C.y, C.z + .30), (C.x + s * .16, C.y, C.z + .05)], .028, b, sisi=6)
    bola(.075, tuple(C + V((0, 0, .05))), pijar('loncatan api7', '#cfe4ff', 22), seg=16); [antara(tuple(C + V((0, 0, .05))), tuple(C + V((.26 * cos(q), -.05, .05 + .26 * sin(q)))), .016, pijar('loncatan api7', '#cfe4ff', 22), .002, seg=8) for q in [2 * pi * i / 7 + .3 for i in range(7)]]
    air = mat('embun7', '#cfeafa', .05, lapis=1, alfa=.9, pijar=.12)
    for i in range(110):
        q, h = a.uniform(-pi * .96, -pi * .04), a.uniform(-.92, .30); r = (1 - h * h) ** .5; u = a.uniform(.022, .055) * (1.25 - .5 * (h + .92)); bola(u, tuple(C + V((r * cos(q), r * sin(q), h)) * (R - .03)), air, (1, 1, 1.15), 10)
    bubut([(0, 0)] + [((R - .04) * sin(q), (R - .04) * (1 - cos(q))) for q in [.50 * i / 10 for i in range(1, 11)]] + [(0, (R - .04) * (1 - cos(.50)))], cairan('genangan7', '#5fb7e6', .8, .03), (C.x, C.y, C.z - R + .04), seg=64)
    # bak kayu berisi air dengan dua stoples terbalik; gasnya 2 : 1
    X, Y = 3.55, .25; w = kayu('bak kayu7', '#a06a3c', '#6f4524', .8, 'X', .5, .3); [kubus(u, (X + p, Y + q, .38), w, .04) for u, p, q in (((3.7, .16, .76), 0, -.98), ((3.7, .16, .76), 0, .98), ((.16, 1.9, .76), -1.77, 0), ((.16, 1.9, .76), 1.77, 0))]; kubus((3.5, 1.86, .52), (X, Y, .30), cairan('air bak7', '#5fb7e6', .85, .04), .01); _bak_gas(X - .82, Y, .66, .96); _bak_gas(X + .82, Y, .66, .48)
    _kertas_coret((-.55, -1.55, .01), (1.5, 1.05), .12, 4); _pena((.42, -1.62, .06), .8); bubut([(0, 0), (.24, 0), (.30, .06), (.28, .26), (.16, .34), (.18, .40), (0, .40)], mat('botol tinta cerita7', '#1f2a44', .1, lapis=1), (1.35, -1.30, 0))
    kubus((40, 24, .4), (0, 6, -.2), kayu('meja london', '#9a6a42', '#63412a', .5, 'X', .45, .25), .05); _ruang_tua('#6f8a86', '#7a4c2a', jendela=-4.6); langit([(-1, '#4a4c50'), (0, '#c9cfc9'), (1, '#eef2f4')], .62); lampu((-6, -4, 6.5), 820, 2.8, '#ffe9c0', (0, 0, 1)); lampu((5, -7, 6), 420, 4, '#ffe9cc', (.6, 0, 1)); kamera((.75, -11.6, 3.9), (.75, 0, 1.52), 45); return dict(terang=.2)
def zt7s_paris():
    """Sidang di Paris. Seorang ilmuwan menunjukkan tabung kaca tempat dua gas dibakar dan airnya menetes ke botol; para anggota duduk membelakangi kita."""
    G, tG, sG = (-.25, 1.55, -.55), -.10, 1.10; bk = '#efe9dc'; T = V((1.15, .35, 2.15))
    _tokoh_tua(G, tG, sG, baju='#8a2f3a', jas='#8a2f3a', lengan='panjang', celana='#2c3246', kulit='#e6bd97', rambut=bk, gaya='gondrong', besar=.94, kerah='#fbf7ec', ujung_lengan='#fbf7ec', kepala=(-.02, .06, .0), raut='terbuka', tangan=(((-1.05, -.72, 1.32), (-.75, -.45, .35), (.1, -.2, 1), .1), (tuple(_lokal(T, G, tG, sG)), _putar_ke((.75, -.35, .1), tG), _putar_ke((.1, -.9, .3), tG), (.05, .7, .8, .85))), kutub=((-.9, .3, -.6), (.9, .4, -.5)))
    # alat: lonceng kaca, dua pipa gas yang bertemu di nyala kecil, tetesan air, botol penampung
    b = mat('kuningan alat7', '#c9983f', .26, logam=1); X, Y = 2.55, .15; k = kaca_jernih('lonceng7', '#9cc6d8', 1, .04, 2.0); Q = [pi / 2 * i / 16 for i in range(17)]; tanpa_bayang(bubut([(.98, 0)] + [(.98 * cos(q) ** .75, 1.45 + .83 * sin(q)) for q in Q[:-1]] + [(0, 2.28), (0, 2.22)] + [(.92 * cos(q) ** .75, 1.45 + .77 * sin(q)) for q in Q[-2::-1]] + [(.92, 0), (.98, 0)], k, (X, Y, .95), seg=96, sudut=50)); bola(.13, (X, Y, 3.36), k, seg=24)
    silinder(1.22, .12, (X, Y, .84), b, .03, seg=80); [antara((X + 1.0 * cos(q), Y + 1.0 * sin(q), 0), (X + .85 * cos(q), Y + .85 * sin(q), .85), .06, b) for q in (.5, 2.6, 4.7)]
    for s in (-1, 1): pipa([(X + s * 2.0, Y + .25, 1.1), (X + s * 1.35, Y + .15, 1.55), (X + s * .95, Y, 1.55), (X + s * .12, Y, 1.60)], .055, b, sisi=6); bubut([(0, 0), (.42, 0)] + _lengkung([(.42, 0), (.60, .10), (.68, .38), (.64, .86), (.46, 1.22), (.20, 1.40), (.12, 1.50), (.10, 1.62)], 6) + [(0, 1.62)], mat('kantong gas7' + str(s), ('#b98a5a', '#9a6a45')[s > 0], .7, benjol=.3, frek=8, lapis=.2), (X + s * 2.05, Y + .25, 0), seg=64); bola(.12, (X + s * 2.05, Y + .25, 1.62), b, seg=20)
    bubut([(0, 0), (.09, .06), (.13, .22), (.08, .48), (0, .66)], nyala_bahan('api biru7', '#6fb2ff', 7, .9, 1.3), (X, Y, 1.62), seg=32); titik((X, Y - .1, 1.9), 40, '#a9d0ff', .1); a = _acak(4); air = mat('embun7', '#cfeafa', .05, lapis=1, alfa=.9, pijar=.12)
    for i in range(70): q, h = a.uniform(-pi * .97, -pi * .03), a.uniform(.12, 1.40); bola(a.uniform(.022, .05), (X + .90 * cos(q), Y + .90 * sin(q), .95 + h), air, (1, 1, 1.35), 10)
    antara((X, Y, .86), (X, Y, .50), .06, b); tanpa_bayang(wadah(.30, .46, .03, k, (X, Y, .0), bibir=.03)); silinder(.26, .22, (X, Y, .03), cairan('air tampung7', '#5fb7e6', .85, .03), .02)
    # meja bertaplak, buku, ruang sidang
    kubus((9.4, 2.7, .3), (.9, .15, -.15), kayu('meja sidang7', '#8a5730', '#543218', .6, 'X', .4, .4), .06); kubus((9.5, .06, 3), (.9, -1.22, -1.75), mat('taplak sidang7', '#2f4f6f', .95, benjol=.15, frek=14), .01); _kertas_coret((-2.35, -.35, .01), (1.35, .95), .15, 7); kubus((1.3, .95, .26), (-3.0, .55, .13), mat('buku sidang7', '#2f5a52', .5, lapis=.3), .03, (0, 0, -.2))
    # para anggota: hanya belakang kepala dan bahu yang kelihatan
    for i, (x, y, w, r) in enumerate(((-4.55, -3.2, '#33415c', .20), (-2.0, -3.6, '#5a4632', .08), (.70, -3.7, '#3a4a3c', -.04), (3.40, -3.6, '#4a3f60', -.14), (5.95, -3.2, '#33415c', -.26))): _tokoh_tua((x, y, -3.05), pi + r, 1.14, baju=w, jas=w, lengan='panjang', celana='#23262f', kulit='#e0b088', rambut=('#efe9dc', '#d9d3c8', '#efe9dc', '#e3dccd', '#efe9dc')[i], gaya='gondrong', besar=.94, kerah='#fbf7ec')
    _ruang_tua('#8f8468', '#6f4526', y=5.2, jendela=-3.9); w, h, x, z, y = 2.2, 3.0, 4.6, 3.75, 5.2; kubus((w, .04, h), (x, y - .03, z), pijar('siang di luar', '#fff0cc', 2.4), 0); kz = kayu('kusen tua', '#8a5a34', '#543218', 1, 'Z', .5, .2); [kubus((.17, .26, h + .34), (x + q * (w / 2 + .085), y - .12, z), kz, .03) for q in (-1, 1)]; [kubus((w, .25, .17), (x, y - .12, z + q * (h / 2 + .085)), kz, .03) for q in (-1, 1)]; [kubus((.05, .08, h), (x - w / 2 + w * i / 4, y - .07, z), kz, .01) for i in (1, 2, 3)]; [kubus((w, .07, .05), (x, y - .058, z - h / 2 + h * i / 5), kz, .01) for i in (1, 2, 3, 4)]
    kubus((40, 24, .4), (0, 6, -3.3), kayu('lantai sidang7', '#9a6a42', '#63412a', .5, 'X', .45, .25), .05); langit([(-1, '#5a4c3a'), (0, '#d6c29e'), (1, '#f4ead4')], .60); lampu((-6, -5, 7.5), 980, 3, '#ffe6b4', (0, 0, 1)); lampu((6, -7, 7), 460, 4, '#ffe9cc', (.6, 0, 1)); kamera((.55, -12.6, 4.1), (.55, 0, 1.55), 40); return dict(terang=.22)
