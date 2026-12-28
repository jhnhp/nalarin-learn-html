"""Fisika Kelas 11 bab 3, Dinamika Gerak Partikel, pelajaran 18-21: momen gaya, keseimbangan, momen inersia, dan momentum sudut.
Semuanya ilustrasi. Gambar untuk alat dan diagram: 1 satuan Blender = 10 satuan SVG."""
import kit
from kit import *
from kit_sma import lebur
from adegan_fisika import pohon
from adegan_gerak import _selesai, _di, cakram, cincin, kapsul, profil, orang, DIAM
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _padang
from adegan_trigonometri import _anak, _semak, _helai, _belakang
from adegan_f11_dinamika_newton import _ruang, _baja

def _langit_biru(): langit([(-1, '#a9c0a0'), (0, '#c4e1f8'), (.22, '#86c0f3'), (1, '#3f8bdb')], .95)

# ---------- pelajaran 18: engkol sepeda ----------
# Ukuran sepeda: 35 satuan = 1 m. Poros engkol di (0, 0, 0), sepeda menghadap ke kanan, gir di sisi dekat kamera (y negatif).
ENGKOL, RODA, AS_BELAKANG, AS_DEPAN = 7, 11.9, (-14.7, 2.45), (21.2, 2.45)
def _roda_sepeda(x, z, r=RODA):
    b, v, s = mat('ban sepeda', '#23252c', .85, benjol=.35, frek=26), mat('pelek', '#b9c0cc', .25, logam=1), mat('jeruji sepeda', '#dfe3ea', .3, logam=1)
    cincin(x, 0, z, r - .7, .7, b); cincin(x, 0, z, r - 1.75, .42, v); silinder(.62, 2.4, (x, 1.2, z), v, .1, (pi / 2, 0, 0))
    for i in range(28): a = 2 * pi * i / 28; q = a + (.2 if i % 4 < 2 else -.2); antara((x + .5 * cos(q), .7 * (-1) ** i, z + .5 * sin(q)), (x + (r - 2) * cos(a), 0, z + (r - 2) * sin(a)), .05, s, tumpul=0)
def _rangka_sepeda(w='#d9483b'):
    f = mat('cat rangka', w, .22, lapis=1); h = mat('hitam rangka', '#23262e', .5); (x, z), (u, v) = AS_BELAKANG, AS_DEPAN
    for p, q, r in (((0, 0, 0), (-5.6, 0, 17.4), .52), ((0, 0, 0), (15.2, 0, 15.4), .68), ((-5.3, 0, 16.6), (14.6, 0, 17.9), .55), ((15.5, 0, 14.6), (14.3, 0, 18.8), .72)): antara(p, q, r, f)
    for s in (-1, 1): antara((-.4, .5 * s, .1), (x, 1.25 * s, z), .33, f); antara((-5.3, .4 * s, 16.4), (x, 1.25 * s, z), .26, f); antara((15.7, .75 * s, 14.2), (u, 1.1 * s, v), .4, f)
    silinder(.95, 2.6, (0, 1.3, 0), f, .12, (pi / 2, 0, 0)); antara((-5.6, 0, 17.4), (-6.3, 0, 19.8), .4, _baja()); profil([(-10.6, 20.6), (-10.2, 21.3), (-6, 21.0), (-1.9, 20.9), (-1.4, 20.5), (-3, 20.2), (-9.4, 19.8)], 2.4, h, 0, .5)
def _rantai(y=-1.55, r1=3.42, r2=1.5):
    """Rantai yang melingkari gir depan (di poros engkol) dan gir belakang."""
    x, z = AS_BELAKANG; b, g = math.atan2(z, x), math.acos((r1 - r2) / math.hypot(x, z)); a0, a1 = b - g, b + g; p = []
    p += [(x + r2 * cos(a0 + (a1 - a0) * i / 20), z + r2 * sin(a0 + (a1 - a0) * i / 20)) for i in range(21)]; p += [(r1 * cos(a1 + (2 * pi + a0 - a1) * i / 40), r1 * sin(a1 + (2 * pi + a0 - a1) * i / 40)) for i in range(41)]; p.append(p[0])
    m, k = mat('rantai', '#8a8f9a', .32, logam=1), mat('rantai gelap', '#565b66', .4, logam=1); sisa, i = 0, 0
    for (u, v), (s, t) in zip(p, p[1:]):
        L = math.hypot(s - u, t - v); e = sisa
        while e < L: kubus((.42, .16 if i % 2 else .3, .3), (u + (s - u) * e / L, y, v + (t - v) * e / L), k if i % 2 else m, .06, (0, -math.atan2(t - v, s - u), 0), 1); e += .444; i += 1
        sisa = e - L
def _gir(r, n, y, m, tebal=.2, x=0, z=0):
    t = []
    for i in range(n): a = 2 * pi * i / n; d = 2 * pi / n; t += [((r + e) * cos(a + d * f), (r + e) * sin(a + d * f)) for e, f in ((0, 0), (0, .3), (.3, .45), (.3, .6), (0, .75))]
    q = [((r - .85) * cos(2 * pi * i / 60), (r - .85) * sin(2 * pi * i / 60)) for i in range(60)]; return lempeng(t, tebal, m, (x, y, z), (pi / 2, 0, 0), (q,), .03)
def _engkol(sudut, gir=True, y=-1.55, s=1):
    """Lengan engkol sepanjang 0,2 m yang diputar `sudut` radian searah jarum jam dari atas; punya dua lubang pedal, 0,1 m dan 0,2 m."""
    a, h = mat('aluminium engkol', '#d5dae2', .22, logam=1), mat('lubang pedal', '#2b2f38', .5)
    with Kumpul() as g:
        if gir:
            _gir(3.36, 38, y, mat('gir depan', '#3a3f4a', .3, logam=.9))
            for i in range(5): q = 2 * pi * (i + .5) / 5; antara((.5 * sin(q), y - .1, .5 * cos(q)), (2.75 * sin(q), y, 2.75 * cos(q)), .3, a, .24)
        profil([(-.72, -.7), (-.4, -1.0), (.4, -1.0), (.72, -.7), (.52, ENGKOL + .3), (.3, ENGKOL + .62), (-.3, ENGKOL + .62), (-.52, ENGKOL + .3)], .55, a, y - .85 * s, .16)
        cakram(0, y - 1.18 * s, 0, .55, .12, h, .04); [cakram(0, y - 1.15 * s, z, .3, .08, h, .02) for z in (ENGKOL / 2, ENGKOL)]
    return induk(g.isi, (0, 0, 0), (0, sudut, 0), 1)
def _sepatu_pedal(x, z, y=-4.6, celana='#33415c', sepatu='#f0a52e', lutut=None):
    """Kaki bersepatu di atas pedal; bola kakinya tepat di atas as pedal (x, z). lutut: titik (x, z) ujung atas tulang kering."""
    p, k = mat('pedal', '#2b2f38', .55), mat('pin pedal', '#c3c8d2', .3, logam=1); w, sol = mat('sepatu ' + sepatu, sepatu, .6, benjol=.2, frek=20), mat('sol sepatu', '#e9ebf0', .8)
    with Kumpul() as g:
        kubus((3.3, 3.4, .5), (0, 0, 0), p, .14); [kubus((3.0, .22, .2), (0, e, .25), p, .04) for e in (-1.3, 0, 1.3)]; [silinder(.1, .2, (e, f, .24), k, .03) for e in (-1.4, 1.4) for f in (-1.2, 0, 1.2)]
        L0, L1 = -6.6, 3.0; lebar_ = lambda u: 1.72 * (.62 + .38 * sin(min(1, u * 1.15) * pi * .95)) * min(1, (u / .06) ** .5, ((1 - u) / .13) ** .5 if u < 1 else 0)
        tinggi = lambda u: (3.5 * (u / .05) ** .4 if u < .05 else 3.5 + .45 * sin((u - .05) / .25 * pi) if u < .3 else 3.5 - 2.05 * ((u - .3) / .42) ** .85 if u < .72 else 1.45 * max(0, 1 - ((u - .72) / .285) ** 2.4) ** .5)
        def f(u, v): a = pi * v; c, d = cos(a), sin(a); return L0 + (L1 - L0) * u, lebar_(u) * (abs(c) ** .8) * (1 if c > 0 else -1), .95 + tinggi(u) * d ** .75
        lembar(f, 60, 26, w, tebal=.08); S = [(L0 - .1 + (L1 - L0 + .3) * u, 1.12 * lebar_(u) + .06) for u in [i / 30 for i in range(31)]]
        lempeng([(a, -b) for a, b in S] + [(a, b) for a, b in reversed(S)], .62, sol, (0, 0, .68), tumpul=.12)
        for i in range(4): e = -.35 - .72 * i; h = .98 + tinggi((e - L0) / (L1 - L0)); kapsul((e, -.62, h - .16), (e, 0, h + .02), .1, sol); kapsul((e, 0, h + .02), (e, .62, h - .16), .1, sol)
        c = mat('celana kaki ' + celana, celana, .85, benjol=.35, frek=16, jarak=.03); kaus = mat('kaus kaki', '#f4f5f8', .9, benjol=.6, frek=40); m = (-4.7, 0, 4.2); antara((-4.7, 0, 3.6), (-4.6, 0, 6.4), 1.12, kaus)
        q = (lutut[0] - x, 0, lutut[1] - z) if lutut else (-1.2, 0, 17.5); kapsul((-4.55, 0, 6.3), q, 1.62, c, 2.05); silinder(1.72, .5, (-4.62, 0, 5.75), c, .15)
    return induk(g.isi, (x, y, z), (0, 0, 0), 1)
def f11din_engkol():
    """Kaki menginjak pedal yang tepat di titik teratas; gaya yang lurus ke poros tidak memutar engkol."""
    z = AS_BELAKANG[1] - RODA; _langit_biru(); matahari((.45, .5, -.8), 3.4, '#ffe9c4', 2); _padang('#9cc46c', '#7dab52', z - .3); kubus((160, 15, .2), (0, -2, z - .1), mat('aspal', '#8c94a1', .9, benjol=.3, frek=6), .02); kubus((160, .5, .1), (0, -7.6, z + .02), mat('garis tepi', '#f2f4f8', .7), .01)
    kubus((160, 1.2, .9), (0, 6.6, z + .2), mat('kanstin', '#d5dae2', .85), .1); r = random.Random(4); [_semak(x + r.uniform(-1, 1), 13 + r.uniform(-1, 2), r.uniform(3.4, 4.8)) for x in range(-40, 50, 8)]
    [pohon(x, 30 + r.uniform(-3, 5), z, r.uniform(5, 7)) for x in (-42, -25, -8, 12, 30, 48)]
    _rangka_sepeda(); _roda_sepeda(*AS_BELAKANG); _roda_sepeda(*AS_DEPAN); _rantai(); _gir(1.45, 16, -1.55, _baja(), .2, *AS_BELAKANG); _engkol(0); g = _engkol(pi, False, 1.55, -1)
    pinggul = (-6.2, 22.5); _sepatu_pedal(0, ENGKOL + .1, lutut=(5.6, 21.5)); _sepatu_pedal(0, -ENGKOL, 4.6, lutut=(4.2, 10.6)); c = mat('celana kaki #33415c', '#33415c', .85)
    kapsul((5.6, -4.6, 21.5), (pinggul[0], -2.6, pinggul[1]), 2.1, c, 2.7); kapsul((4.2, 4.6, 10.6), (pinggul[0], 2.6, pinggul[1]), 2.1, c, 2.7)
    kamera((8.5, -48, 8.5), (.8, 0, 4.3), 46, 2.2, (0, -4, 6)); return dict(terang=.05)
def f11din_engkol_dasar():
    """Rangka, roda, dan rantai untuk alat pedal, 36 x 23 satuan; poros engkol di (190, 110) pada SVG."""
    kubus((44, 5, .6), (-1, 0, AS_BELAKANG[1] - RODA - .3), mat('jalan pedal', '#a9b1bd', .9, benjol=.2, frek=8), .1); _rangka_sepeda(); _roda_sepeda(*AS_BELAKANG); _roda_sepeda(*AS_DEPAN); _rantai(); _gir(1.45, 16, -1.55, _baja(), .2, *AS_BELAKANG)
    return _selesai(36, 0, (-1, 0, -.5))
def f11din_engkol_putar():
    """Gir depan dan lengan engkol yang menunjuk ke atas, 17 x 17 satuan; porosnya di tengah gambar."""
    _engkol(0); return _selesai(17, 0)
def f11din_sepatu_pedal():
    """Kaki bersepatu di atas pedal, 13 x 15 satuan; as pedalnya 5 satuan dari kanan dan 1,5 satuan dari bawah gambar."""
    _sepatu_pedal(0, 0); return _selesai(15, 0, (-1.5, 0, 6))
def f11din_kunci():
    """Untuk lengan-gaya.svg, 360 x 176: kunci pas mendatar; pusat bautnya di (70, 96), ujung gagangnya di (300, 96)."""
    H = 176; x0, z0 = _di(70, 96, H); m, h = _baja(), mat('baut', '#c9974a', .3, logam=1); L = 23
    kubus((13, 1.2, 13), (x0 - 1.2, 2.0, z0), mat('pelat mesin', '#9fb0c4', .45, lapis=.3, benjol=.1, frek=20), .5); [silinder(.55, .5, (x0 - 1.2 + a, 1.45, z0 + b), mat('sekrup pelat', '#6d7a8c', .4, logam=1), .1, (pi / 2, 0, 0)) for a in (-5.2, 5.2) for b in (-5.2, 5.2)]
    q = [2.85 * 1 for _ in range(1)][0]; busur = [(q * cos(rad(a)), q * sin(rad(a))) for a in range(-152, 153, 8)]; lempeng([*busur, (-1.5, 1.42), (.5, 1.42), (1.35, .8), (1.35, -.8), (.5, -1.42), (-1.5, -1.42)], 1.3, m, (x0, .2, z0), (pi / 2, 0, 0), tumpul=.14)
    lempeng([(2.2, 1.05), (19.6, .8), (19.6, -.8), (2.2, -1.05)], .9, m, (x0, .2, z0), (pi / 2, 0, 0), tumpul=.16); lempeng([(3.6, .5), (18.6, .36), (18.6, -.36), (3.6, -.5)], .98, mat('alur kunci', '#6b7380', .35, logam=1), (x0, .2, z0), (pi / 2, 0, 0), tumpul=.05)
    c = [(L - 1.7 + 2.0 * cos(2 * pi * i / 48), 2.0 * sin(2 * pi * i / 48)) for i in range(48)]; d = [(L - 1.7 + 1.12 * cos(2 * pi * (i + .5) / 6), 1.12 * sin(2 * pi * (i + .5) / 6)) for i in range(6)]; lempeng(c, 1.2, m, (x0, .2, z0), (pi / 2, 0, 0), (d,), tumpul=.14)
    lempeng([(1.5 * cos(2 * pi * i / 6), 1.5 * sin(2 * pi * i / 6)) for i in range(6)], 1.9, h, (x0, .5, z0), (pi / 2, 0, pi / 6 * 0), tumpul=.12); silinder(.72, 2.6, (x0, .6, z0), h, .1, (pi / 2, 0, 0)); return _selesai(36, 0)

# ---------- pelajaran 19: jungkat-jungkit dan papan perancah ----------
DUDUK = dict(leher=(-.05, 2.0), tunduk=.05, siku=((.45, 1.05),) * 2, tangan=((1.15, .75),) * 2, lutut=((1.05, -.12),) * 2, kaki=((1.0, -1.35),) * 2)
AYAH, ADIK = dict(baju='#2f7fbf', celana='#3b4256', rambut='#1c1512', kulit='#b97b52'), dict(baju='#f0a52e', celana='#7a4fb5', rambut='#241812', kulit='#c98d62', kuncir=True)
def _duduk(x, y, z, s, arah, **w):
    """Tokoh mainan yang duduk; z = permukaan tempat duduknya."""
    with Kumpul() as g: orang(dict(DUDUK), arah=arah, **w)
    return induk(g.isi, (x, y, z + .42 * s), (0, 0, 0), s)
def _papan_jungkit(L, l=1.5, t=.28, gagang=()):
    k = kayu('papan jungkit', '#e2a75c', '#b87a37', 1.2, 'X', .4, .4); kubus((L, l, t), (0, 0, 0), k, .1); m = mat('cat gagang', '#e0483a', .3, lapis=.7)
    [kubus((.16, l + .04, t + .05), (x, 0, 0), m, .04) for x in (-L / 2 + .3, L / 2 - .3)]
    for x in gagang: antara((x, 0, 0), (x, 0, .95), .07, m); antara((x, -.42, .95), (x, .42, .95), .08, m)
def f11din_jungkit():
    """Ayah duduk dekat poros dan anaknya duduk di ujung; papannya mendatar."""
    _langit_biru(); matahari((.5, .55, -.8), 3.3, '#ffe9c4', 2); _padang('#94c565', '#74a64a', -.1); _belakang(15, 5); r = random.Random(2)
    bola(1, (0, .3, -.02), mat('pasir main', '#e9cf9c', .95, benjol=.5, frek=9), (8.6, 3.3, .07), 64); _helai(-13, 13, -4.6, -3.1, 1500); _helai(-14, 14, 4.2, 7, 1400); [_semak(x, 9 + r.uniform(-.5, .8), r.uniform(1.0, 1.5)) for x in (-15, -12.6, -9.5, 9.8, 12.4, 15)]
    b, k = mat('cat biru main', '#2f62d9', .3, lapis=.7), mat('cat kuning main', '#f5b82e', .3, lapis=.7); [antara((s * 1.0, y, 0), (0, y, 1.62), .13, b) for s in (-1, 1) for y in (-1.0, 1.0)]; antara((0, -1.15, 1.6), (0, 1.15, 1.6), .15, k)
    with Kumpul() as g: _papan_jungkit(13, gagang=(-1.15, 5.15))
    induk(g.isi, (0, 0, 1.9), (0, 0, 0), 1); _duduk(-2.05, 0, 2.04, .66, 1, **AYAH); _duduk(6.05, 0, 2.04, .43, -1, **ADIK)
    t = mat('tiang ayunan', '#e0483a', .35, lapis=.6); [antara((-10 + a, 6.4 + s * 1.0, 0), (-10 + a, 6.4, 4.6), .11, t) for a in (0, 5) for s in (-1, 1)]; antara((-10, 6.4, 4.6), (-5, 6.4, 4.6), .12, t)
    for x in (-8.6, -6.5): [antara((x + e, 6.4, 4.6), (x + e, 6.4, 1.2), .03, mat('rantai ayunan', '#8a8f9a', .4, logam=1)) for e in (-.4, .4)]; kubus((1.0, .5, .1), (x, 6.4, 1.15), k, .04)
    kamera((1.6, -21, 5.0), (1.3, 0, 2.35), 41); return dict(terang=.05)
def f11din_papan_jungkit():
    """Papan untuk alat jungkit, 34 x 1,6 satuan, tanpa orang dan tanpa penyangga."""
    k = kayu('papan alat', '#e2a75c', '#b87a37', .45, 'X', .4, .4); kubus((32, 2.4, 1.0), (0, 0, 0), k, .16); m = mat('cat gagang', '#e0483a', .3, lapis=.7); [kubus((.8, 2.45, 1.06), (x, 0, 0), m, .1) for x in (-15.2, 15.2)]; kubus((1.4, 2.5, 1.1), (0, 0, 0), _baja(), .12); return _selesai(34, 0)
def f11din_penyangga_jungkit():
    """Penyangga segitiga untuk alat jungkit, 9 x 6 satuan; puncaknya di z = 2,6."""
    b = mat('cat biru main', '#2f62d9', .3, lapis=.7); [antara((s * 3.2, y, -2.6), (0, y, 2.3), .42, b) for s in (-1, 1) for y in (-1, 1)]; [antara((-1.9, y, -.6), (1.9, y, -.6), .3, b) for y in (-1, 1)]; cakram(0, -1.9, 2.1, .85, .8, mat('cat kuning main', '#f5b82e', .3, lapis=.7), .1); kubus((8.4, 3, .5), (0, 0, -2.75), mat('kaki penyangga', '#6d7484', .6), .12); return _selesai(9, 0)
def f11din_ayah_duduk():
    """Ayah yang duduk menghadap ke kanan, 6 x 8 satuan; tempat duduknya di z = 0, 2,4 satuan dari bawah gambar."""
    _duduk(0, 0, 0, 1.42, 1, **AYAH); return _selesai(8, 0, (.6, 0, 1.6))
def f11din_anak_duduk():
    """Anak yang duduk menghadap ke kiri, 5 x 6 satuan; tempat duduknya di z = 0, 1,9 satuan dari bawah gambar."""
    _duduk(0, 0, 0, 1.0, -1, **ADIK); return _selesai(6, 0, (-.3, 0, 1.1))
def f11din_papan_perancah():
    """Papan kayu untuk alat perancah, 25 x 1,4 satuan (6 satuan = 1 m); permukaan atasnya 0,3 satuan dari atas gambar."""
    k = kayu('papan perancah', '#d9a25f', '#a8713a', .5, 'X', .55, .15); kubus((24, 2.4, .8), (0, 0, 0), k, .1); [kubus((.35, 2.45, .86), (x, 0, 0), _baja(), .05) for x in (-11.6, 11.6)]; return _selesai(25, 0)
def f11din_kuda_kuda():
    """Kuda-kuda besi penyangga papan, 6 x 6,4 satuan; puncaknya 0,2 satuan dari atas gambar."""
    m = mat('kuda-kuda', '#5d6b80', .4, logam=.6); kubus((2.6, 2.4, .5), (0, 0, 2.75), m, .1); [antara((s * .7, y, 2.6), (s * 2.3, y, -2.85), .2, m) for s in (-1, 1) for y in (-.9, .9)]; antara((-1.45, -.9, 0), (1.45, -.9, 0), .15, m); [kubus((1.0, 2.6, .28), (s * 2.35, 0, -2.95), mat('karet kuda-kuda', '#2b2f38', .8), .08) for s in (-1, 1)]; return _selesai(6.4, 0)
def f11din_tukang():
    """Tukang cat yang berdiri di papan, 6 x 11 satuan; telapaknya 0,4 satuan dari bawah gambar."""
    s = 1.72; z = -5.1 + 2.36 * s
    with Kumpul() as g: orang(dict(leher=(.02, 2.0), tunduk=.02, siku=((-.42, 1.0), (.62, 1.35)), tangan=((-.2, .1), (1.35, 1.75)), lutut=((.08, -1.05), (-.06, -1.05)), kaki=((.16, -2.1), (-.24, -2.1))), '#e8edf4', '#4a7bd0', 1, helm=None, rambut='#1c1512', kulit='#b97b52')
    induk(g.isi, (0, 0, z), (0, 0, 0), s); h = mat('helm kerja', '#f5b82e', .3, lapis=.7); bola(1.16, (-.02, 0, z + 2.98 * s), h, (1, .95, .78)); silinder(1.42, .16, (.16, 0, z + 2.92 * s), h, .06)
    antara((1.35 * s, -.55, z + 1.6 * s), (1.35 * s + .5, -.55, z + 2.35 * s), .12, mat('gagang rol', '#d9534a', .4)); silinder(.36, 1.5, (1.35 * s + .55, .2, z + 2.55 * s), mat('rol cat', '#f4f5f8', .9, benjol=.5, frek=20), .1, (pi / 2, 0, 0)); return _selesai(11, 0)

# ---------- tokoh dengan sendi tiga dimensi ----------
def _siku(S, H, a, b, arah):
    """Letak siku untuk lengan atas a dan lengan bawah b dari bahu S ke tangan H; sikunya menekuk ke `arah`."""
    S, H, n = Vector(S), Vector(H), Vector(arah); d = H - S; L = min(d.length, (a + b) * .999); e = d.normalized(); t = (a * a - b * b + L * L) / (2 * L); h = max(0, a * a - t * t) ** .5; n = n - e * n.dot(e); return tuple(S + e * t + (n.normalized() * h if n.length > 1e-6 else Vector((0, 0, 0))))
def _tokoh(tangan, kaki, leher=(0, 0, 2.0), baju='#8a3fc0', bawah=None, kulit='#c98d62', rambut='#2a1d18', sepatu='#f4f5f8', sanggul=False, rok=0, pisau=False, siku=(-.25, 1, -.55), lutut=(1, 0, 0)):
    """Tokoh mainan setinggi 5,6 satuan yang menghadap +x, pinggulnya di (0, 0, 0). tangan dan kaki: dua titik (x, y, z), kanan (y negatif) lebih dulu."""
    k, b = mat('kulit', kulit, .55, sss=.15), mat('baju tokoh ' + baju, baju, .5, benjol=.12, frek=18, lapis=.2); c = mat('bawah tokoh ' + str(bawah), bawah, .8, benjol=.15, frek=18) if bawah else k; sp = mat('sepatu tokoh', sepatu, .4, lapis=.3); lx, ly, lz = leher
    kapsul((0, 0, .1), (lx * .9, ly * .9, lz * .84), .40, b, .43); kapsul((0, -.13, 0), (0, .13, 0), .39, b if rok else c); kapsul((lx * .9, ly * .9 - .34, lz * .87), (lx * .9, ly * .9 + .34, lz * .87), .23, b)
    K = (lx * 1.1 + .06, ly * 1.1, lz + .78); antara((lx, ly, lz * .92), K, .17, k); bola(.58, K, k, (1, .94, 1.06)); bola(.09, (K[0] + .58, K[1], K[2] - .06), k); r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.62, (K[0] - .11, K[1], K[2] + .12), r, (1, .98, .99), goyang=.04)
    if sanggul: bola(.3, (K[0] - .55, K[1], K[2] + .48), r, goyang=.03); cincin(K[0], K[1], K[2], .01, .01, r)
    [bola(.062, (K[0] + .53, K[1] + y, K[2] + .02), mat('mata', '#1c1512', .2)) for y in (-.22, .22)]
    for i, t in enumerate((-1, 1)):
        S = (lx * .9, ly * .9 + .42 * t, lz * .86); H = tangan[i]; E = _siku(S, H, 1.02, 1.05, (siku[0], siku[1] * t, siku[2])); kapsul(S, E, .19, b, .16); kapsul(E, H, .15, k, .12); bola(.165, H, k)
        P = (0, .19 * t, -.05); F = kaki[i]; J = _siku(P, F, 1.08, 1.08, lutut); kapsul(P, J, .29, c, .235); kapsul(J, F, .222, c, .17)
        with Kumpul() as g:
            bola(.25, (.13, 0, -.08), sp, (1.6, .85, .8)); kapsul((0, 0, 0), (0, 0, .28), .21, sp)
            if pisau: kubus((1.02, .07, .12), (.12, 0, -.46), _baja(), .02); [kubus((.12, .07, .2), (.12 + e, 0, -.33), _baja(), .01) for e in (-.3, .3)]
        induk(g.isi, F, (0, 0, 0), 1)
    if rok: bubut([(.40, .42), (.44, .25), (.62, .06), (rok, -.12), (rok + .1, -.17), (rok, -.18), (.6, 0), (.4, .2)], b, seg=64)

# ---------- pelajaran 20: momen inersia ----------
def f11din_pejalan_tali():
    """Pejalan tali memegang tongkat yang sangat panjang di atas lembah."""
    langit([(-1, '#c7dcea'), (0, '#dcebf6'), (.12, '#a9d3f6'), (1, '#4b95e0')], 1); matahari((-.6, .35, -.75), 2.9, '#ffe9c4', 2)
    for j, (x, z, h, w) in enumerate(((-120, -14, 20, '#5d87ad'), (-85, -22, 17, '#3d7683'), (-58, -27, 13, '#3c8350'))): lembar(lambda u, v, x=x, z=z, h=h, j=j: (x + 30 * (1 - v), -230 + 460 * u, z - 34 + (34 + h * (.5 + .9 * noise.noise(Vector((u * (8 + 3 * j), j * 7.3, 0))) + .25 * noise.noise(Vector((u * 36, j * 3.1, 0))))) * v ** .7 + 2.6 * v * (1 - v) * noise.noise(Vector((u * 30, v * 4, j)))), 260, 40, mat('bukit ' + w, w, .95, benjol=.3, frek=.6))
    r = random.Random(6); awan = mat('awan tali', '#ffffff', 1, sss=.2, pijar=.25)
    for x, y, z, q in ((-95, -48, 16, 1), (-100, 30, 22, 1.3), (-90, 62, 9, .9), (-110, -14, 30, 1.1)): [setattr(bola(q * r.uniform(2.2, 4.2), (x, y + q * 3.6 * i, z + q * r.uniform(-.8, 1.2)), awan, (1, 1.25, .62), 24, goyang=.08), 'visible_shadow', False) for i in range(-2, 3)]
    t = mat('tali baja', '#4a505c', .45, logam=.6); pipa([(x, 0, .0012 * x * x - .06) for x in range(-60, 31, 6)], .1, t)
    with Kumpul() as g:
        _tokoh(((.78, -.85, .62), (.78, .85, .62)), ((.85, -.02, -2.02), (-.75, .02, -2.02)), (.04, 0, 2.0), '#d9343f', '#2b3550', rambut='#1c1512', kulit='#b97b52', sepatu='#2b303b', siku=(-.6, 1, -.6))
        pipa([(.8, y, .62 - .0085 * y * y) for y in range(-12, 13, 2)], .085, kayu('tongkat tali', '#e6b566', '#b5803c', 2, 'Y', .4, .3)); [bola(.17, (.8, y, .62 - .0085 * 144), mat('ujung tongkat', '#d9343f', .4, lapis=.4)) for y in (-12, 12)]
    induk(g.isi, (0, 0, 2.46), (0, 0, 0), 1); kamera((21, -7.5, 4.6), (0, -.1, 2.55), 40); return dict(terang=.05)
def f11din_meja_putar():
    """Empat lengan berskala dilihat dari atas untuk alat inersia, 23 x 23 satuan; 20 satuan = 1 m."""
    m, h = _baja(), mat('hub meja', '#2f62d9', .3, lapis=.7); silinder(2.3, .8, (0, 0, -.4), h, .12); silinder(1.5, 1.2, (0, 0, .2), mat('hub atas', '#e9edf5', .3, lapis=.5), .15); silinder(.42, .5, (0, 0, 1.2), m, .08)
    for i in range(4):
        with Kumpul() as g: antara((1.6, 0, .4), (10.9, 0, .4), .34, m); bola(.42, (10.95, 0, .4), h); [silinder(.42, .12, (2 * j, 0, .4), mat('cincin skala', '#f4f5f8', .5), .03, (0, pi / 2, 0)) for j in (1, 2, 3, 4, 5)]
        induk(g.isi, (0, 0, 0), (0, 0, pi / 2 * i), 1)
    return _selesai(23, 90)
def f11din_beban_putar():
    """Beban kuningan dilihat dari atas, 3 x 3 satuan."""
    silinder(1.3, 1.4, (0, 0, 0), mat('beban kuningan', '#d9a441', .28, logam=1), .18); silinder(.5, .5, (0, 0, 1.35), mat('baut beban', '#5d6474', .4, logam=1), .08); return _selesai(3, 90)
def f11din_bentuk():
    """Untuk bentuk-inersia.svg, 360 x 262: cincin, silinder pejal, bola pejal, bola berongga, batang berporos di tengah, dan batang berporos di ujung."""
    H = 262; a = rad(24); c = cos(a); P = [(_di(60 + 120 * i, 0, H)[0], 0, _di(0, y, H)[1] / c) for y in (50, 181) for i in range(3)]; g, i_, b, s = mat('gelang inersia', '#d9a441', .28, logam=1), mat('pejal inersia', '#3f78dd', .35, lapis=.6), mat('isi pejal', '#e8894a', .7, benjol=.2, frek=14), mat('sumbu inersia', '#2b303b', .4)
    def sumbu(x, z, h=3.7): antara((x, 0, z - h * .82), (x, 0, z + h), .09, s); bola(.17, (x, 0, z + h), mat('ujung sumbu', '#d9343f', .4, lapis=.5))
    [sumbu(x, z) for x, _, z in P[:5]]; x, _, z = P[5]; sumbu(x - 3.4, z)
    x, _, z = P[0]; pipa([(x + 3.0 * cos(2 * pi * i / 24), 3.0 * sin(2 * pi * i / 24), z) for i in range(24)], .34, g, siklik=True); [antara((x, 0, z), (x + 3.0 * cos(q), 3.0 * sin(q), z), .06, s) for q in (0, 2 * pi / 3, 4 * pi / 3)]
    x, _, z = P[1]; silinder(3.0, 1.7, (x, 0, z - .85), i_, .14, seg=96)
    r = 2.75; w0, w1 = -pi / 2 + .75, 3 * pi / 2 - .75; x, _, z = P[2]; o = bubut([(r * sin(pi * i / 40), -r * cos(pi * i / 40)) for i in range(41)], i_, (x, 0, z), w0 + .25, w1 + .25 - .5, 96)
    [jala('irisan', [(0, 0, -r * .985)] + [(r * .985 * sin(pi * i / 40) * cos(q), r * .985 * sin(pi * i / 40) * sin(q), -r * .985 * cos(pi * i / 40)) for i in range(41)], [(0, i, i + 1) for i in range(1, 41)], b, (x + .012 * cos(q + t), .012 * sin(q + t), z), halus=False) for q, t in ((w0 + .25, -pi / 2), (w1 - .25, pi / 2))]
    x, _, z = P[3]; q = r - .34; bubut([(r * sin(pi * i / 40), -r * cos(pi * i / 40)) for i in range(41)] + [(q * sin(pi * i / 40), -q * cos(pi * i / 40)) for i in range(40, -1, -1)], i_, (x, 0, z), w0 + .25, w1 - .25, 96)
    k = mat('batang inersia', '#37a06b', .35, lapis=.6); x, _, z = P[4]; antara((x - 3.6, 0, z), (x + 3.6, 0, z), .34, k, tumpul=.08); x, _, z = P[5]; antara((x - 3.75, 0, z), (x + 3.6, 0, z), .34, k, tumpul=.08); return _selesai(36, 24)

# ---------- pelajaran 21: momentum sudut ----------
def _penari(q, baju='#8a3fc0', rok=None):
    """Penari es yang berputar di atas satu kaki. q = 1 lengan terentang, q = 0 lengan rapat di dada."""
    H = [(.62 * (1 - q) ** .8 + .02, t * (.22 + 2.24 * q), 1.80 - .42 * (1 - q)) for t in (-1, 1)]; _tokoh(H, ((.02, -.05, -2.12), (.22 - 1.42 * q, .10 + .62 * q, -1.74 + .16 * q)), (.0, 0, 2.0), baju, None, '#d8a27a', '#241812', '#f6f7fa', True, rok or 1.05 + .12 * (1 - q), True, (.05 - .5 * q, 1, -.42), (1, .15, 0))
def f11din_penari():
    """Penari es yang sama pada dua saat: lengannya terentang, lalu dirapatkan dan putarannya makin cepat."""
    kubus((90, 60, .4), (0, 10, -.2), mat('es arena', '#d9ebf6', .09, lapis=1, ragam=.3, gelap='#bcd9ea', frek=.35), 0); r = random.Random(5)
    for x, n, w in ((-4.3, 2, .05), (4.6, 5, .05)): [pipa([(x + (1.1 + .42 * j) * cos(a), (1.1 + .42 * j) * sin(a), .012) for a in [2 * pi * i / 40 + j for i in range(33)]], w * .5, mat('gores putar', '#ffffff', .5)) for j in range(n)]
    p = mat('papan arena', '#f4f6fa', .4, lapis=.3); kubus((60, .5, 2.6), (0, 9.4, 1.3), p, .08); kubus((60, .56, .22), (0, 9.36, 2.66), mat('bibir arena', '#2f62d9', .4, lapis=.4), .05); kubus((60, .55, .35), (0, 9.36, .2), mat('kaki arena', '#f5b82e', .5), .02)
    for b in range(5):
        for i in range(56):
            if r.random() < .85: w = r.choice(('#d9534a', '#2f6fd0', '#f0b429', '#37a06b', '#8a5bd1', '#c9d1de', '#e07b39')); x = -28 + i * 1.02 + .5 * (b % 2); y, z = 12 + 1.7 * b, 2.4 + 1.05 * b; kapsul((x, y, z), (x, y, z + .5), .34, mat('penonton ' + w, w, .8)); bola(.29, (x, y, z + 1.1), mat('kulit penonton', r.choice(('#c98d62', '#b97b52', '#8f5a38')), .6), seg=16)
    lembar(lambda u, v: (-40 + 80 * u, 11 + 11 * v, 1.2 + 6.6 * v), 2, 8, mat('tribun arena', '#27304a', .9)); kubus((90, .4, 30), (0, 26, 10), mat('dinding arena', '#1b2440', .9), 0)
    for x, q, s in ((-4.3, 1, -.55), (4.6, 0, -.75)):
        with Kumpul() as g: _penari(q)
        induk(g.isi, (x, 0, 2.12 + .52), (0, 0, s), 1)
    langit([(-1, '#20294a'), (0, '#3a4670'), (1, '#4a5684')], .55); lampu((-9, -9, 14), 2600, 3, '#fff1dc', (-4, 0, 2)); lampu((11, -8, 14), 2600, 3, '#e4ecff', (4.6, 0, 2)); lampu((0, 7, 12), 900, 5, '#ffd9f2', (0, 0, 2)); kamera((0, -19.5, 4.3), (.1, 0, 2.85), 41); return dict(terang=.1)
SIKAP = (1, .75, .5, .25, 0)
def f11din_penari_samping():
    """Lima sikap penari dilihat dari samping untuk alat penari, 30 x 6,6 satuan; tiap kotak 6 satuan, es di 0,3 satuan dari bawah gambar."""
    for i, q in enumerate(SIKAP):
        with Kumpul() as g: _penari(q)
        induk(g.isi, (-12 + 6 * i, 0, -3.0 + 2.64), (0, 0, -pi / 2 + .35), 1)
    return _selesai(30, 0)
def f11din_penari_atas():
    """Lima sikap penari dilihat dari atas untuk alat penari, 30 x 6 satuan; poros putarnya di tengah tiap kotak."""
    for i, q in enumerate(SIKAP):
        with Kumpul() as g: _penari(q)
        induk(g.isi, (-12 + 6 * i, 0, 0), (0, 0, 0), 1)
    return _selesai(30, 90)
def _komidi(x, z, R=5.6):
    """Komidi putar bermain berjari-jari R, dilihat miring dari atas."""
    W = ('#d9534a', '#f5b82e', '#2f62d9', '#37a06b', '#e07b39', '#8a5bd1')
    with Kumpul() as g:
        [silinder(R, .5, (0, 0, 0), mat('juring ' + w, w, .35, lapis=.5), .1, a0=2 * pi * i / 6, a1=2 * pi * (i + 1) / 6, seg=16) for i, w in enumerate(W)]; silinder(R * .22, .9, (0, 0, .1), mat('hub komidi', '#e9edf5', .4, lapis=.4), .12); m = _baja()
        for i in range(6): q = 2 * pi * i / 6; u, v = R * .86 * cos(q), R * .86 * sin(q); antara((u, v, .4), (u, v, 2.3), .11, m); pipa([(u, v, 2.3), (u * .6, v * .6, 2.5), (0, 0, 2.5)], .1, m)
        antara((0, 0, .4), (0, 0, 2.5), .14, m); silinder(R * .5, .5, (0, 0, -.5), mat('kaki komidi', '#7a8496', .6), .1)
    return induk(g.isi, (x, 0, z), (0, 0, .3), 1)
def f11din_komidi():
    """Untuk komidi.svg, 360 x 176: anak berlari di samping komidi putar (kiri), lalu berdiri di tepinya (kanan)."""
    H = 176; a = rad(36); z = _di(0, 104, H)[1] / cos(a); xa, xb = _di(98, 0, H)[0], _di(272, 0, H)[0]; [_komidi(x, z) for x in (xa, xb)]; w = dict(baju='#f4f5f8', bawah='#33415c', rambut='#1c1512', kulit='#b97b52')
    def anak(x, y, zz, putar, tangan, kaki):
        with Kumpul() as g: _tokoh(tangan, kaki, (.05, 0, 2.0), **w)
        induk(g.isi, (x, y, zz + 2.36 * .72), (0, 0, putar), .72)
    anak(xa - 7.2, -1.0, z - .4, .15, ((.75, -.5, .9), (-.7, .5, .8)), ((.85, -.19, -1.9), (-.95, .19, -1.75))); anak(xb - 4.3, -1.6, z + .5, .35, ((.85, -.3, 1.2), (.85, .4, 1.25)), ((.05, -.22, -2.08), (-.05, .22, -2.08))); return _selesai(36, 36)
