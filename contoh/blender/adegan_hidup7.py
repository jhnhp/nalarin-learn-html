"""Gambar pembuka dan cerita IPA 5 Kelas 7 (Karakteristik dan Klasifikasi Makhluk Hidup). Awalan mh7s_. Benda untuk alatnya ada di adegan_hidup7_alat.py."""
from math import hypot, atan2, sqrt, exp
import colorsys
from kit import *
from bentuk_organik import lebur, lubangi, belah
from adegan_fisika import pohon, cemara
from adegan_gerak import kapsul, profil, cakram, cincin
from adegan_sampul8 import _padang, _angka
from adegan_gelombang8 import _terang, _cerah
from adegan_campuran8 import _acak, _butiran, _gundukan, _uap, _lengkung, _besi, _keramik
from adegan_kesebangunan import lempeng
from adegan_tanah8 import _pembuluh, _mw, _jala_np, _medan, _halus3, _garis, _daunan, _bantal_lumut, _paku, _kayu_tua, _cacing_utuh, _daun_gugur, _rumput, _badan, _aduk, _de, _gumpal
from adegan_ekologi7 import _siput, _laba, _katak
from adegan_aljabar7 import _ruang
from adegan_ilmiah7 import _papan_meja, _tembok
from adegan_tekanan8 import _siang8, _awan
from adegan_cerna8 import _boneka, _lokal, _putar_ke, _dunia, _jendela, _ruang_tua, _kertas_coret, _pena, _letak_kepala, _mulus, _mikroskop, _arah, _tekuk

V = Vector
MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA = '#d9493a', '#f2b632', '#2f62d9', '#2f9d5c', '#ee8a24', '#7a4fc4', '#17223c'

# ---------- benda bersama ----------
def _robot(pos=(0, 0, 0), putar=0, s=1, w='#2d333f', nyala='#39d0a0'):
    """Robot penyedot debu berbentuk cakram menghadap +x, garis tengahnya 3,4 dan tingginya 0,95. Sikat sampingnya di depan kanan."""
    b, h, bp = mat('badan robot ' + w, w, .28, lapis=.7), mat('atas robot ' + w, campur(w, '#ffffff', .10), .22, lapis=.9), mat('bemper robot', '#14171e', .45, lapis=.4)
    with Kumpul() as g:
        bubut([(0, .10), (1.55, .10), (1.66, .16), (1.70, .28), (1.70, .62), (1.64, .72), (1.52, .75), (0, .75)], b, seg=128); bubut([(0, .75), (1.42, .75), (1.44, .765), (1.42, .785), (0, .79)], h, seg=128)
        bubut([(1.70, .22), (1.79, .24), (1.80, .30), (1.80, .56), (1.77, .62), (1.70, .63), (1.70, .22)], bp, a0=rad(-78), a1=rad(78), seg=80); cincin_(1.06, .80, .018, mat('garis robot', '#5a6475', .3, lapis=.6))
        silinder(.44, .20, (-.28, 0, .78), bp, .05, seg=64); silinder(.36, .05, (-.28, 0, .97), mat('tutup lidar', campur(w, '#ffffff', .2), .25, lapis=.8), .02, seg=64); [silinder(.15, .03, (.62, y, .785), mat('tombol robot', '#e8ecf2', .3, lapis=.6), .01, seg=36) for y in (-.22, .22)]; bubut([(.17, .79), (.20, .80), (.17, .81), (.17, .79)], pijar('nyala robot ' + nyala, nyala, 5), (.62, .22, 0), seg=40); bubut([(.17, .79), (.20, .80), (.17, .81), (.17, .79)], pijar('nyala robot ' + nyala, nyala, 5), (.62, -.22, 0), seg=40)
        for a in (0, 2.09, 4.19): antara((1.12, -1.18, .06), (1.12 + .62 * cos(a + .4), -1.18 + .62 * sin(a + .4), .04), .035, mat('sikat robot', '#d8dde6', .6), .015)
        silinder(.12, .10, (1.12, -1.18, .02), bp, .02, seg=30); [silinder(.24, .16, (-.1, q * 1.15, .22), mat('roda robot', '#1b1e25', .8), .04, (pi / 2, 0, 0), 40) for q in (-1, 1)]
    return induk(g.isi, pos, (0, 0, putar), s)
def cincin_(r, z, t, m): return bubut([(r - t, z - t * .4), (r + t, z - t * .4), (r + t, z + t * .4), (r - t, z + t * .4), (r - t, z - t * .4)], m, seg=96)
def _biji_hijau(titik, w='#6d8440', nama='kacang hijau', lonjong=1.38):
    """Banyak biji kacang hijau: lonjong mengilap dengan garis putih kecil di satu sisinya. titik: [(x, y, z, r)]."""
    m = mat(nama, w, .5, lapis=.22, ragam=.45, gelap='#4d6128', frek2=1.6); return _butiran(titik, m, nama, 2, (lonjong, 1, 1))
def _stoples_biji(x, y, z=0, r=.95, h=2.5, isi=1.75, n=3600, b=3):
    """Stoples kaca berisi kacang hijau dengan tutup kayu."""
    a = _acak(b); kc = kaca('kaca stoples biji', '#fbfdff', 0, 1.42); P = _lengkung([(.02, 0), (r * .9, .01), (r, .10), (r, h * .72), (r * .86, h * .90), (r * .80, h * .96), (r * .84, h)], 5); D = [(q - .06 if q > .1 else q, k + (.06 if k < .1 else 0)) for q, k in reversed(P)]
    tanpa_bayang(bubut(P + D, kc, (x, y, z), seg=96)); T = []; u = .064
    silinder(r - .19, isi - .12, (x, y, z + .10), mat('isi dalam biji', '#56682f', .9), .1, seg=64)
    for _ in range(n):
        q, k = a.uniform(0, 6.283), a.uniform(.13, isi); e = r - .155 if a.random() < .74 else (r - .16) * a.random() ** .5
        if e < r - .16: k = isi + .02 + .06 * noise.noise(V((e * cos(q) * 2, e * sin(q) * 2, b)))
        T.append((x + e * cos(q), y + e * sin(q), z + k, u))
    _biji_hijau(T); kt = kayu('tutup stoples', '#c98d52', '#965f33', .8, 'X'); silinder(r * .92, .30, (x, y, z + h - .02), kt, .07, seg=72); bubut([(r * .84, 0), (r * .90, .03), (r * .90, .08), (r * .84, .11), (r * .84, 0)], mat('karet stoples', '#e9e2d2', .6), (x, y, z + h - .12), seg=72)

# ---------- 1. robot dan sestoples kacang hijau ----------
def mh7s_robot():
    """Robot penyedot debu sedang berkeliling di lantai kayu dan meninggalkan jalur bersih. Di bangku pendek ada sestoples kacang hijau yang diam."""
    a = _acak(4); L = kayu('lantai robot', '#d9ab74', '#b98650', .5, 'X', .30, .35); [kubus((9.6, .86, .2), (-24 + 9.62 * i + (4.8 if j % 2 else 0), -7 + .875 * j, -.10 - .0012 * ((i * 7 + j * 3) % 5)), L, .012) for j in range(19) for i in range(7)]
    _robot((-2.5, -2.6, 0), .06, 1.12)
    # remah dan debu di depan robot, lantai di belakangnya sudah bersih
    D = [(x, y, .02, a.uniform(.018, .055)) for x, y in ((a.uniform(-.2, 9), a.uniform(-6.4, .4)) for _ in range(430)) if not (x < .1 and abs(y + 2.6) < 2.0)]; _butiran(D, mat('remah lantai', '#a8743c', .9), 'remah', 1, (1.3, 1, .7)); _butiran([(x + .1, y - .06, .015, r * .7) for x, y, z, r in D[::2]], mat('debu lantai', '#8b8780', .95), 'debu', 1, (1.5, 1.2, .5))
    # bangku pendek dan stoples
    k = kayu('bangku robot', '#8f5f38', '#5f3c22', .7, 'X', .42, .3); X, Y = 3.55, .75; kubus((3.9, 2.5, .22), (X, Y, 1.50), k, .08); [antara((X + p * 1.55, Y + q * .9, 1.42), (X + p * 1.75, Y + q * 1.05, 0), .14, k, .10) for p in (-1, 1) for q in (-1, 1)]
    _stoples_biji(X - .35, Y + .05, 1.61, .98, 2.55, 1.85, 1900); T = [(X + 1.15 + a.gauss(0, .22), Y - .55 + a.gauss(0, .20), 1.68, .064) for _ in range(34)]; _biji_hijau(T)
    bubut([(0, 0), (.30, 0), (.34, .04), (.58, .34), (.60, .40), (.54, .39), (.30, .10), (0, .08)], _keramik('#f3efe6'), (X + 1.25, Y + .35, 1.61), seg=64); _biji_hijau([(X + 1.25 + .40 * sqrt(a.random()) * cos(q), Y + .35 + .40 * sqrt(a.random()) * sin(q), 1.61 + .30 + a.uniform(0, .05), .064) for q in [a.uniform(0, 6.3) for _ in range(190)]])
    # dinding, papan bawah, lemari, dan karpet
    _tembok('#8fb9b4', 6.2); kubus((70, .16, .75), (0, 6.0, .37), mat('plin', '#f6f2e8', .5, lapis=.3), .03); lm = mat('lemari dapur', '#f5efe2', .5, lapis=.3); kubus((6.4, 1.5, 4.4), (-6.2, 5.2, 2.5), lm, .08); [kubus((2.95, .08, 3.9), (-6.2 + q * 1.56, 4.42, 2.5), mat('pintu lemari', '#fbf7ee', .45, lapis=.3), .05) for q in (-1, 1)]; [bola(.11, (-6.2 + q * .28, 4.32, 2.7), _besi('#c9983f', .3), seg=20) for q in (-1, 1)]; kubus((6.6, 1.7, .2), (-6.2, 5.15, 4.82), kayu('meja lemari', '#b98046', '#8a5a30', .6, 'X', .4, .3), .05)
    bubut([(0, 0), (.42, 0), (.5, .06), (.62, .7), (.52, 1.1), (.38, 1.25), (.42, 1.32), (.36, 1.3), (.3, 1.2), (0, 1.2)], _keramik('#e0785a'), (-7.6, 5.1, 4.92), seg=64); [kubus((.34, .95, h), (-5.5 + .37 * i, 5.2, 4.92 + h / 2), mat('buku resep' + w, w, .6), .03) for i, (h, w) in enumerate(((1.35, '#3c6fb4'), (1.15, '#d9493a'), (1.45, '#f0b429'), (1.2, '#3f8f6a')))]
    kubus((9, 5, .05), (7.4, 3.4, .02), mat('karpet robot', '#d8674a', .95, benjol=.5, frek=40, jarak=.01), .02); _ruang(1500); lampu((2, -9, 5), 380, 5, '#fff1dc', (0, 0, 1)); kamera((.35, -14.6, 5.2), (.25, 0, 1.62), 40); return dict(terang=.12)

# ---------- 2. kulit bawang di meja lab ----------
def _mikroskop7(pos=(0, 0, 0), putar=0, s=1, w='#eef1f5', aksen='#2f6fc4', lampu_=True, revolver=0):
    """Mikroskop cahaya sekolah menghadap -x (lensa okuler di kiri atas, lengannya di kanan). Tingginya 7,6; tengah meja preparatnya di (-0,9, 0, 2,72)."""
    b, a_, hi, bs = mat('badan mikroskop' + w, w, .30, lapis=.7), mat('aksen mikroskop' + aksen, aksen, .32, lapis=.7), mat('hitam mikroskop', '#1d222c', .42, lapis=.5), _besi('#cfd5de', .18)
    with Kumpul() as g:
        # kaki dan lampu
        kubus((4.3, 2.5, .62), (-.15, 0, .36), b, .24, seg=8); kubus((4.36, 2.56, .16), (-.15, 0, .09), hi, .07); silinder(.52, .36, (-.9, 0, .66), hi, .05, seg=64); silinder(.40, .05, (-.9, 0, 1.0), pijar('lampu mikroskop', '#fff3cf', 7 if lampu_ else .2), .01, seg=48)
        # lengan
        lebur([pipa([(1.45, 0, .5), (1.62, 0, 1.8), (1.60, 0, 3.4), (1.25, 0, 4.7), (.35, 0, 5.35), (-.5, 0, 5.35)], .44, b, ujung=lambda t: 1.18 - .22 * t), kubus((1.5, 1.25, .75), (-.72, 0, 5.32), b, .2)], b, .07, 10, 'lengan mikroskop')
        # tabung dan okuler, condong ke kiri
        d = V((-.62, 0, 1)).normalized(); p = V((-.95, 0, 5.62)); antara(tuple(p), tuple(p + d * 1.35), .40, b, .37); antara(tuple(p + d * 1.30), tuple(p + d * 1.48), .43, a_, .43); antara(tuple(p + d * 1.45), tuple(p + d * 2.05), .335, hi, .335); antara(tuple(p + d * 2.03), tuple(p + d * 2.22), .42, hi, .36); antara(tuple(p + d * 2.20), tuple(p + d * 2.232), .25, mat('kaca okuler', '#7fa6c9', .05, lapis=1), .25)
        # revolver dan tiga objektif
        silinder(.66, .26, (-.9, 0, 4.72), hi, .05, seg=72); bubut([(0, 0), (.42, .02), (.62, .16), (.62, .22), (0, .22)], bs, (-.9, 0, 4.52), seg=64)
        for i, (q, l, c) in enumerate(((0, 1.32, '#2f6fc4'), (2.2, .95, '#f2b632'), (4.1, .70, '#d9493a'))):
            q = q + revolver; e = V((.10 * cos(q) - (.0 if i else .0), .10 * sin(q), 0)); arah = V((0, 0, -1)) if i == 0 else V((.52 * cos(q), .52 * sin(q), -.85)).normalized(); t = V((-.9, 0, 4.55)) + (V((0, 0, 0)) if i == 0 else V((.32 * cos(q), .32 * sin(q), .02)))
            antara(tuple(t), tuple(t + arah * l * .62), .215, bs, .215); antara(tuple(t + arah * l * .40), tuple(t + arah * l * .50), .222, mat('gelang' + c, c, .35, lapis=.6), .222); antara(tuple(t + arah * l * .60), tuple(t + arah * l), .20, bs, .105)
        # meja preparat, penjepit, preparat
        kubus((2.7, 2.35, .20), (-.75, 0, 2.62), hi, .06); kubus((.9, .8, .5), (1.05, 0, 2.55), b, .12); [pipa([(.25, q * .62, 2.75), (-.35, q * .60, 2.83), (-.75, q * .42, 2.775)], .035, bs, sisi=4) for q in (-1, 1)]; kubus((.62, 1.95, .035), (-.9, 0, 2.74), mat('kaca preparat', '#cfe6ee', .05, lapis=1, alfa=.75), .01)
        # kondensor dan diafragma
        silinder(.46, .40, (-.9, 0, 2.10), bs, .04, seg=56); silinder(.55, .16, (-.9, 0, 1.92), hi, .03, seg=56); antara((-.9, -.5, 2.0), (-1.15, -1.02, 2.0), .05, bs, .04); bola(.085, (-1.17, -1.06, 2.0), hi, seg=20)
        # makrometer dan mikrometer di kedua sisi
        for q in (-1, 1): silinder(.52, .32, (1.42, q * .74 - .16, 1.62), hi, .06, (pi / 2, 0, 0), 56) if False else antara((1.42, q * .46, 1.62), (1.42, q * .82, 1.62), .52, hi, .52, tumpul=.05); antara((1.42, q * .80, 1.62), (1.42, q * 1.12, 1.62), .30, a_, .30, tumpul=.05)
    return induk(g.isi, pos, (0, 0, putar), s)
def _bawang(pos, r=.8, belah_=False, rot=(0, 0, 0), w='#a83a68'):
    """Bawang merah besar utuh atau separuhnya; muka potongannya menghadap -y."""
    P = _lengkung([(0, -.98), (.42, -.86), (.86, -.42), (1.0, .04), (.86, .50), (.46, .84), (.20, 1.06), (.12, 1.32), (.04, 1.42), (0, 1.42)], 6); m = mat('kulit bawang ' + w, w, .28, lapis=.75, ragam=.5, gelap='#7c2348', frek=2, frek2=5, benjol=.10)
    with Kumpul() as g:
        if not belah_: bubut(P, m, seg=80); [pipa([(.05 * cos(q), .05 * sin(q), -.95), (.16 * cos(q), .16 * sin(q), -1.12), (.26 * cos(q + .4), .26 * sin(q + .4), -1.2)], .012, mat('akar bawang', '#d9c39a', .9), sisi=3) for q in [6.283 * i / 11 for i in range(11)]]
        else:
            bubut(P, m, a0=0, a1=pi, seg=56); isi = mat('isi bawang', '#fbf1f5', .30, lapis=.6, sss=.35); cn = mat('cincin bawang', '#c86a94', .35, lapis=.5, sss=.2)
            for k in (.985, .86, .72, .57, .42, .27): lempeng([(x * k, z * k * (1 if z < 0 else .98)) for x, z in P[1:]] + [(-x * k, z * k * (1 if z < 0 else .98)) for x, z in reversed(P[1:-1])], .03, cn, (0, -.012 - .12 * (1 - k), 0), (pi / 2, 0, 0), tumpul=.004); lempeng([(x * (k - .042), z * (k - .042) * (1 if z < 0 else .98)) for x, z in P[1:]] + [(-x * (k - .042), z * (k - .042) * (1 if z < 0 else .98)) for x, z in reversed(P[1:-1])], .03, isi, (0, -.016 - .12 * (1 - k), 0), (pi / 2, 0, 0), tumpul=.004)
    return induk(g.isi, pos, rot, r)
def mh7s_bawang():
    """Meja lab: mikroskop menyala, bawang merah yang dibelah, dan selaput kulitnya yang tipis serta bening di atas kaca preparat, dipegang pinset."""
    _mikroskop7((3.55, 1.5, 0), .32, .80)
    _bawang((-3.85, .9, .98), 1.0, True, (0, -.14, .30)); _bawang((-5.75, 1.9, .92), .92, False, (.25, .5, 0))
    # kaca preparat besar di depan dengan selaput bawang
    kubus((3.5, 1.35, .07), (-.95, -1.75, .06), mat('kaca objek besar', '#cfe9f1', .04, lapis=1, alfa=.62), .02, (0, 0, .10)); sl = mat('selaput bawang', '#e39bbd', .25, lapis=.7, sss=.3, alfa=.60, benjol=.5, frek=9, jarak=.02)
    f = lambda i, j: (-1.35 + 1.30 * (i - .5) + .06 * sin(9 * j), -1.70 + .92 * (j - .5) + .05 * sin(8 * i), .125 + .05 * sin(6 * i + 2) * sin(5 * j) + .85 * max(0, i - .72) ** 1.5); lembar(f, 40, 30, sl, tebal=.012)
    bs = _besi('#d3d9e2', .16); u, v = V((-.62, -1.62, .30)), V((1.65, -.35, 1.35)); [pipa([tuple(u + V((0, q * .012, 0))), tuple(u.lerp(v, .35) + V((0, q * .10, .02))), tuple(u.lerp(v, .7) + V((0, q * .13, .03))), tuple(v)], .045, bs, sisi=5, ujung=lambda t: .55 + .8 * min(1, 3 * t)) for q in (-1, 1)]
    # botol pewarna, pipet, cawan
    x, y = -2.35, 2.2; bubut(_lengkung([(.02, 0), (.52, 0), (.56, .06), (.56, 1.05), (.40, 1.28), (.22, 1.36), (.22, 1.55)], 4) + [(0, 1.55)], mat('botol iodin', '#7a3f16', .10, lapis=1), (x, y, 0), seg=64); silinder(.27, .34, (x, y, 1.52), mat('tutup iodin', '#22262e', .5, lapis=.4), .04, seg=40); bubut([(0, 0), (.13, .02), (.19, .18), (.20, .42), (.13, .60), (0, .66)], mat('karet pipet', '#d9493a', .5, lapis=.3), (x, y, 1.84), seg=40); kubus((.70, .02, .52), (x, y - .562, .62), mat('label iodin', '#fbf6e6', .8), .01, (0, 0, 0))
    bubut([(0, 0), (.92, 0), (.95, .03), (.95, .26), (.91, .26), (.90, .06), (0, .05)], mat('cawan', '#dff0f6', .05, lapis=1, alfa=.55), (-3.0, -.95, .02), seg=80); bubut([(0, .07), (.88, .07), (.88, .13), (0, .13)], mat('air cawan', '#bfe0ea', .04, lapis=1, alfa=.7), (-3.0, -.95, .02), seg=64)
    _papan_meja('#dcb98a', '#b78e5a', 'meja bawang'); _tembok('#6fa3b5', 6.5); r = mat('rak lab', '#f4efe3', .5, lapis=.3); kubus((9.0, 1.2, .22), (-3.6, 5.7, 4.3), r, .04)
    for i, (w, h, q) in enumerate((('#3f9c7a', 1.5, .46), ('#e0a03a', 1.15, .40), ('#5a7fd0', 1.75, .42), ('#c9553f', 1.25, .48), ('#8a63c4', 1.55, .40), ('#e9e4d6', 1.35, .50))): bubut(_lengkung([(.02, 0), (q, .01), (q, h * .62), (q * .42, h * .84), (q * .42, h)], 4) + [(0, h)], mat('botol rak' + w, w, .12, lapis=1), (-7.3 + 1.45 * i, 5.7, 4.41), seg=48)
    _ruang(1500); lampu((6, -7, 5), 420, 4, '#fff6e4', (0, 0, 1)); kamera((-.45, -13.6, 5.6), (-.45, 0, 2.42), 40); return dict(terang=.10)

# ---------- 3. toko yang raknya ditata menurut warna ----------
def _barang(jenis, x, y, z, w, a, s=1):
    """Satu barang toko: kotak, kaleng, botol, stoples, atau bungkus. Warnanya w, alasnya di z."""
    m, l = mat('barang' + w, w, .38, lapis=.45), mat('label' + w, campur(w, '#ffffff', .72), .5, lapis=.2); q = a.uniform(-.06, .06)
    with Kumpul() as g:
        if jenis == 0: h, u = a.uniform(1.05, 1.32), a.uniform(.62, .82); kubus((u, .60, h), (0, 0, h / 2), m, .025); kubus((u * .72, .02, h * .34), (0, -.305, h * .58), l, .008); kubus((u * .5, .02, h * .07), (0, -.306, h * .26), l, .004)
        elif jenis == 1: h = a.uniform(.72, .95); silinder(.34, h, (0, 0, 0), m, .02, seg=40); silinder(.345, h * .42, (0, 0, h * .30), l, .004, seg=40); [bubut([(.34, 0), (.355, .02), (.34, .04)], _besi('#d3d8e0', .25), (0, 0, z_), seg=40) for z_ in (.0, h - .04)]
        elif jenis == 2: h = a.uniform(1.12, 1.35); bubut(_lengkung([(.02, 0), (.27, .01), (.29, .10), (.29, h * .55), (.13, h * .78), (.11, h * .88)], 4) + [(0, h * .88)], m, seg=36); silinder(.13, h * .13, (0, 0, h * .87), l, .02, seg=28); silinder(.294, h * .26, (0, 0, h * .20), l, .004, seg=36)
        elif jenis == 3: bubut(_lengkung([(.02, 0), (.32, .01), (.36, .10), (.36, .58), (.28, .70)], 4) + [(0, .70)], m, seg=40); silinder(.30, .17, (0, 0, .69), l, .03, seg=40)
        else: lembar(lambda i, j: ((i - .5) * .78 * (1 - .10 * sin(pi * j)), -.20 * sin(pi * i) * sin(pi * min(1, j * 1.02)) ** .6, 1.12 * j), 16, 16, m, tebal=.03); lembar(lambda i, j: ((i - .5) * .78, .20 * sin(pi * i) * sin(pi * min(1, j * 1.02)) ** .6, 1.12 * j), 12, 12, m, tebal=.03); kubus((.40, .02, .34), (0, -.205, .58), l, .008)
    return induk(g.isi, (x, y, z), (0, 0, q), s)
def mh7s_toko():
    """Rak toko yang barangnya ditata menurut warna, dari merah sampai ungu, jadi sabun, biskuit, dan cat tercampur. Seorang anak membawa keranjang dan bingung mencari."""
    a = _acak(12); k = kayu('rak toko', '#d8a567', '#ad7a42', .6, 'X', .45, .25); kd = mat('dinding rak', '#f7f1e3', .8)
    kubus((19.4, .2, 9.4), (0, 3.1, 4.4), kd, .02); [kubus((19.4, 1.5, .16), (0, 2.35, z), k, .03) for z in (.55, 2.35, 4.15, 5.95, 7.75)]; [kubus((.2, 1.6, 9.2), (x, 2.35, 4.4), k, .03) for x in (-9.7, 9.7)]
    for i, z in enumerate((.63, 2.43, 4.23, 6.03)):
        x = -9.25
        while x < 9.2:
            t = (x + 9.4) / 18.8; h = (t * .80) % 1; w = '#%02x%02x%02x' % tuple(round(255 * c) for c in colorsys.hsv_to_rgb(h, a.uniform(.62, .82), a.uniform(.80, .97) - (.10 if .52 < h < .7 else 0))); j = a.choice((0, 0, 1, 2, 2, 3, 4)); _barang(j, x + .2, 2.0 + a.uniform(-.06, .06), z, w, a, 1.02); (_barang(a.choice((0, 2)), x + .3, 2.75, z, w, a, 1.02) if a.random() < .75 else None); x += {0: .84, 1: .80, 2: .68, 3: .84, 4: .90}[j] + a.uniform(.0, .05)
    # anak dengan keranjang belanja
    B, tB, sB = (4.05, -2.05, 2.36), 2.62, 1.12
    def keranjang():
        m, c = mat('keranjang toko', '#e23f38', .45, lapis=.4), (.98, -.18, -.62)
        with Kumpul() as h:
            [bubut([(.0, 0), (.40, 0), (.40, .05), (0, .05)], m, seg=4)]; [antara((.52 * cos(q), .36 * sin(q), 0), (.66 * cos(q), .46 * sin(q), .62), .022, m) for q in [6.283 * i / 22 for i in range(22)]]; [pipa([((.52 + .14 * u) * cos(q), (.36 + .10 * u) * sin(q), .62 * u) for q in [6.283 * i / 30 for i in range(30)]], .026, m, siklik=True, sisi=4) for u in (0, .35, .7, 1)]; pipa([(-.60, 0, .60), (-.42, 0, 1.0), (0, 0, 1.15), (.42, 0, 1.0), (.60, 0, .60)], .034, m, sisi=5)
        induk(h.isi, (c[0], c[1], c[2] - .55), (0, 0, .2))
    _boneka(B, tB, sB, baju='#3f7fd0', celana='#33415c', kulit='#c98d62', rambut='#2a1d18', gaya='bob', raut='tenang', kepala=(.25, -.16, .10), lengan='pendek', tangan=(((-.56, -.42, 2.25), (.45, .30, .85), (.7, -.3, .2), .5), ((.98, -.18, .02), (0, -.1, -1), (-1, 0, 0), .85)), isi=keranjang)
    kubus((60, 40, .2), (0, 5, -.1), mat('lantai toko', '#e6ddcc', .25, lapis=.5, ragam=.10, gelap='#d6cab4', frek2=1.2), 0); _tembok('#7fb7ae', 3.5); _ruang(1700); lampu((0, -9, 9), 700, 7, '#fffaf0', (0, 2, 3.5)); kamera((.1, -15.4, 5.0), (.1, 0, 3.95), 38); return dict(terang=.12)

# ---------- 4. dua keranjang bernama gedang ----------
def _keranjang_anyam(x, y, z, r=1.5, h=.95, w='#d3a45f', b=1):
    """Keranjang bambu bundar yang dianyam, bibirnya di z + h."""
    m, m2 = mat('anyaman' + w, w, .75, benjol=.3, frek=30, jarak=.01), mat('anyaman gelap' + w, campur(w, '#6b4320', .35), .8); n = 44
    with Kumpul() as g:
        for i in range(9):
            u = i / 8; R = r * (.80 + .20 * u); pipa([((R + .035 * (1 if (k + i) % 2 else -1)) * cos(6.28318 * k / n), (R + .035 * (1 if (k + i) % 2 else -1)) * sin(6.28318 * k / n), .06 + (h - .12) * u) for k in range(n)], .058, m if i % 2 else m2, siklik=True, sisi=4)
        for k in range(n): q = 6.28318 * k / n; antara((r * .79 * cos(q), r * .79 * sin(q), .02), (r * cos(q), r * sin(q), h - .02), .032, m2)
        for z_, t in ((h, .085), (.04, .07)): pipa([((r if z_ > .1 else r * .8) * cos(q), (r if z_ > .1 else r * .8) * sin(q), z_) for q in [6.28318 * i / 48 for i in range(48)]], t, m, siklik=True, sisi=6)
        silinder(r * .80, .06, (0, 0, .02), m2, .01, seg=48)
    return induk(g.isi, (x, y, z), (0, 0, b))
def _sisir_pisang(pos, rot=(0, 0, 0), s=1, n=7, b=1, w='#f3c71f'):
    """Satu sisir pisang; pangkalnya di titik nol, buahnya menjulur ke -y lalu melengkung ke atas."""
    a = _acak(b); m = mat('kulit pisang7' + w, w, .42, lapis=.35, ragam=.25, gelap='#c79a14', frek2=2.6, frek=5); u = mat('ujung pisang', '#4a3a1c', .85); t = mat('tangkai pisang', '#a9b23a', .6)
    with Kumpul() as g:
        for i in range(n):
            q = (i - (n - 1) / 2) * .26 + a.uniform(-.03, .03); d = V((sin(q), -cos(q), 0)); L = a.uniform(.95, 1.08); P = [V((d.x * .10, d.y * .10, .0)), d * .38 * L + V((0, 0, -.10)), d * .95 * L + V((0, 0, -.13)), d * 1.50 * L + V((0, 0, .10)), d * 1.88 * L + V((0, 0, .46))]
            pipa([tuple(p) for p in P], .215, m, sisi=8, ujung=lambda k: max(.20, min(1, .30 + 3.2 * k) * (1 - max(0, k - .80) * 3.4))); bola(.055, tuple(P[-1] + V((d.x * .02, d.y * .02, .03))), u, seg=14)
        lebur([bola(.20, (.09 * k, 0, .03), None, (1.2, .9, .8), 20) for k in range(-3, 4)], t, .05, 6, 'pangkal sisir')
    return induk(g.isi, pos, rot, s)
def _pepaya7(pos, rot=(0, 0, 0), s=1, w='#f0a22c', g_='#8aa83a', belah_=False):
    """Pepaya matang sepanjang 2,5; pangkal tangkainya di +z. belah_: separuhnya, daging jingga dan biji hitam menghadap -y."""
    P = _lengkung([(0, -1.30), (.16, -1.26), (.46, -1.0), (.68, -.45), (.70, .05), (.55, .62), (.33, 1.04), (.16, 1.22), (0, 1.24)], 6); m = mat('kulit pepaya7' + w, w, .40, lapis=.4, ragam=.75, gelap=g_, frek2=1.2, frek=4)
    with Kumpul() as g:
        if not belah_: bubut(P, m, seg=72); antara((0, 0, 1.18), (.04, 0, 1.44), .085, mat('tangkai pepaya', '#8a8f45', .8), .07)
        else:
            bubut(P, m, a0=0, a1=pi, seg=48); d = mat('daging pepaya', '#f07a2a', .32, lapis=.55, sss=.4, ragam=.2, gelap='#e0601a', frek2=3); lempeng([p for p in P[1:-1]] + [(-x, z) for x, z in reversed(P[1:-1])], .04, d, (0, -.03, 0), (pi / 2, 0, 0), tumpul=.012)
            lempeng([(x * .46, z * .58 - .05) for x, z in P[1:-1]] + [(-x * .46, z * .58 - .05) for x, z in reversed(P[1:-1])], .03, mat('rongga pepaya', '#c94f16', .5, lapis=.3), (0, -.055, 0), (pi / 2, 0, 0), tumpul=.008); a = _acak(4); T = []
            while len(T) < 150:
                z = a.uniform(-.75, .62); r = .46 * next((p[0] + (q[0] - p[0]) * ((z + .05) / .58 - p[1]) / (q[1] - p[1] + 1e-9) for p, q in zip(P, P[1:]) if p[1] <= (z + .05) / .58 <= q[1]), 0); x = a.uniform(-1, 1) * max(0, r - .05); T.append((x, -.085 + a.uniform(-.02, .01), z, .052))
            _butiran(T, mat('biji pepaya', '#1d1f22', .25, lapis=.8), 'biji pepaya', 2)
    return induk(g.isi, pos, rot, s)
def _papan_harga(isi, x, y, z, rot=0, u=.52, l=2.5, t=1.0, w='#26343a'):
    """Papan tulis kecil berbingkai kayu di atas tongkat."""
    with Kumpul() as g: kubus((l, .08, t), (0, 0, 0), mat('papan tulis' + w, w, .9, benjol=.1, frek=20), .02); k = kayu('bingkai papan', '#c98d52', '#8a5a30', 1, 'X'); [kubus((l + .16, .13, .10), (0, 0, q * t / 2), k, .025) for q in (-1, 1)]; [kubus((.10, .13, t), (q * l / 2, 0, 0), k, .025) for q in (-1, 1)]; _angka(isi, u, (0, -.055, -.02), '#fdfbf2'); kubus((.13, .10, 1.3), (0, .06, -.9), k, .02)
    return induk(g.isi, (x, y, z), (-.10, 0, rot))
def mh7s_gedang():
    """Kios buah: dua keranjang bertuliskan sama, gedang. Yang kiri berisi pisang, yang kanan berisi pepaya."""
    X = 3.0
    _keranjang_anyam(-X, 0, 0, 1.75, .95, '#d3a45f', .2); _keranjang_anyam(X, 0, 0, 1.75, .95, '#c9975a', .9)
    for p, r, s, b in (((-X - .62, .95, 1.10), (.10, 0, -.22), 1.02, 1), ((-X + .68, .92, 1.12), (.10, 0, .24), 1.02, 2), ((-X + .02, .85, 1.62), (.16, 0, .0), 1.06, 3)): _sisir_pisang(p, r, s, 7, b)
    silinder(1.5, .7, (-X, 0, .12), mat('alas daun pisang', '#4d8f3a', .6, lapis=.2), .1, seg=48); silinder(1.5, .7, (X, 0, .12), mat('alas daun pisang', '#4d8f3a', .6, lapis=.2), .1, seg=48)
    for p, r, s, w in (((X - .85, .55, 1.35), (.2, 1.25, .25), .92, '#f0a22c'), ((X + .70, .75, 1.35), (.1, 1.35, -.35), .95, '#eeb038'), ((X - .10, .30, 2.02), (.1, 1.42, .10), .95, '#f29a26'), ((X + .55, -.45, 1.42), (.3, 1.40, .15), .88, '#eda733')): _pepaya7(p, r, s, w)
    _pepaya7((X - .75, -.72, 1.55), (-.35, 1.25, .10), .90, belah_=True)
    _papan_harga('GEDANG', -X, -1.78, .42, .05); _papan_harga('GEDANG', X, -1.78, .42, -.05)
    # kios: meja, tiang, atap kain bergaris, dan buah lain di belakang
    kubus((16, 6.4, .3), (0, .4, -.16), kayu('meja kios', '#b98046', '#80512c', .5, 'X', .55, .15), .05); kubus((15.8, .12, 2.6), (0, -2.75, -1.6), kayu('depan kios', '#a56f3b', '#6f4526', .5, 'Z', .6, .1), .03); k = kayu('tiang kios', '#8f5f38', '#5f3c22', .7, 'Z', .5, .2); [kubus((.32, .32, 11), (q * 7.35, 2.9, 3), k, .05) for q in (-1, 1)]
    for i in range(16): lembar(lambda u, v: (-8.4 + 1.05 * (i + u), -2.6 + 5.8 * v, 5.15 + 1.35 * v - .16 * sin(pi * u) - .10 * sin(pi * v)), 6, 12, mat('kain atap%d' % (i % 2), ('#e2503c', '#fbf4e4')[i % 2], .85, sss=.15), tebal=.03); lembar(lambda u, v: (-8.4 + 1.05 * (i + u), -2.62 - .04 * v, 5.13 - .16 * sin(pi * u) - v * .62 * (.55 + .45 * sin(pi * u) ** .5)), 8, 6, mat('kain atap%d' % (i % 2), ('#e2503c', '#fbf4e4')[i % 2], .85, sss=.15), tebal=.03)
    a = _acak(9); kr = kayu('peti buah', '#d0a066', '#a3733f', .7, 'X', .6, .1)
    for x, w, r in ((-5.6, '#e2492e', .33), (-1.75, '#7fae2f', .36), (1.75, '#f39a1f', .35), (5.7, '#b8452e', .30)):
        kubus((3.1, 1.6, .9), (x, 2.75, .55), kr, .05); m = mat('buah kios' + w, w, .35, lapis=.5, ragam=.3, gelap=campur(w, '#5a2a10', .3), frek2=2); [bola(r, (x - 1.2 + .60 * i + (.3 if j % 2 else 0), 2.2 + .48 * j, 1.12 + .22 * j + a.uniform(-.04, .04)), m, seg=28) for j in range(3) for i in range(5 - j % 2)]
    pb = kayu('papan belakang kios', '#cfa36c', '#a87a45', .5, 'Z', .6, .15); [kubus((1.18, .16, 7.4), (-8.6 + 1.2 * i, 4.3, 2.9), pb, .03) for i in range(15)]
    for x, b in ((-3.95, 7), (0, 8), (3.95, 9)): antara((x, 3.3, 6.6), (x, 3.3, 4.62), .035, mat('tali kios', '#8a6a42', .9)); _sisir_pisang((x, 3.35, 4.6), (-1.25, 0, .1 * (b - 8)), .84, 7, b, '#e9c62a'); _sisir_pisang((x, 3.1, 4.0), (-1.15, 0, .5 + .1 * b), .80, 6, b + 3, '#dcc433')
    langit([(-1, '#c9b596'), (0, '#fff0dc'), (1, '#bfe0f8')], .85); matahari((.35, .75, -.75), 2.6, '#ffe8c4', 3); lampu((0, -9, 5), 620, 6, '#fff3de', (0, 0, 1.2)); kamera((0, -13.8, 4.7), (0, 0, 1.75), 41); return dict(terang=.12)

# ---------- 5. kumbang di atas buku tulis ----------
def _kumbang(pos=(0, 0, 0), putar=0, s=1, w='#2f8f5c', bintik=False, tanduk=False, antena=False, tinta='#16202a', kaki=True, w_bintik='#ffd35a', kilap=.18):
    """Kumbang menghadap +x, panjang badannya sekitar 3; alasnya di z = 0. antena: sungutnya panjang. tanduk: ada tanduk di kepala."""
    c, h, d = mat('sayap kumbang ' + w, w, kilap, lapis=1, logam=.25), mat('hitam kumbang ' + tinta, tinta, .25, lapis=.8), mat('dada kumbang ' + w, campur(w, tinta, .45), .22, lapis=.9)
    with Kumpul() as g:
        for q in (-1, 1):
            o = bola(1, (-.55, q * .035, .52), c, (1.32, .92, .74), 64)
            for v in o.data.vertices:
                if v.co.y * q < 0: v.co.y = 0
        bola(1, (-.52, 0, .42), h, (1.26, .86, .56), 48); bola(1, (.88, 0, .50), d, (.56, .74, .50), 48); bola(1, (1.42, 0, .42), h, (.38, .46, .34), 40); [bola(.115, (1.58, q * .33, .50), mat('mata kumbang', '#0b0e14', .08, lapis=1), seg=20) for q in (-1, 1)]
        if bintik:
            mb = mat('bintik kumbang' + w_bintik, w_bintik, .3, lapis=.6)
            for x, y, r in ((.15, .42, .19), (-.62, .54, .22), (-1.28, .36, .17), (-.45, .20, .0)):
                if not r: continue
                for q in (-1, 1): n = V(((x + .55) / 1.32 ** 2, q * y / .92 ** 2, 0)); z = .52 + .74 * max(0, 1 - ((x + .55) / 1.32) ** 2 - (y / .92) ** 2) ** .5; n.z = (z - .52) / .74 ** 2; n.normalize(); silinder(r, .035, tuple(V((x, q * y, z)) - n * .02), mb, .012, tuple(V((0, 0, 1)).rotation_difference(n).to_euler()), 30)
        if tanduk: pipa([(1.62, 0, .60), (2.02, 0, .78), (2.24, 0, 1.18), (2.16, 0, 1.62)], .12, h, sisi=8, ujung=lambda t: 1.2 - .95 * t); pipa([(1.10, 0, .92), (1.36, 0, 1.16), (1.62, 0, 1.22)], .10, h, sisi=8, ujung=lambda t: 1.2 - .9 * t)
        L = 2.35 if antena else .62
        for q in (-1, 1):
            P = [(1.66, q * .20, .54), (1.66 + L * .30, q * (.20 + L * .20), .74 + .10 * L), (1.66 + L * .62, q * (.20 + L * .46), .70 + .10 * L), (1.66 + L * .78, q * (.20 + L * .80), .55 + .06 * L)]; pipa(P, .038 if antena else .045, h, sisi=6, ujung=lambda t: 1.15 - .5 * t if antena else .8 + .9 * max(0, t - .6)); (bola(.09, P[-1], h, seg=16) if not antena else None)
            if kaki:
                for x, dx, r in ((.95, .55, 1.05), (.25, -.05, 1.22), (-.45, -.75, 1.18)): pipa([(x, q * .55, .30), (x + dx * .35, q * (.55 + r * .42), .66), (x + dx * .8, q * (.55 + r * .85), .10), (x + dx * 1.15, q * (.55 + r * 1.05), .035)], .062, h, sisi=6, ujung=lambda t: 1.25 - .65 * t)
    return induk(g.isi, pos, (0, 0, putar), s)
def mh7s_kumbang():
    """Seekor kumbang hijau mengilap hinggap di buku tulis yang terbuka. Di sampingnya ada pensil dan kaca pembesar; jendela kelas ada di belakang."""
    kt = mat('kertas buku', '#fdfbf3', .85, sss=.05); tepi = mat('tepi buku', '#e9e2d0', .9); gr = mat('garis buku', '#a9c4e6', .8); mr = mat('garis merah', '#e59a94', .8); al = mat('sampul buku7', '#d9493a', .5, lapis=.3)
    f = lambda q: (lambda i, j: (q * (.06 + 4.7 * i), -2.9 + 5.8 * j, .16 + .30 * sin(pi * min(1, i * 1.05)) ** .8 * (1 - .55 * i)))
    with Kumpul() as g:
        for q in (-1, 1):
            lembar(f(q), 40, 6, kt, tebal=.02); kubus((4.75, 5.8, .14), (q * 2.43, 0, .09), tepi, .03)
            for k in range(13): y = -2.45 + .41 * k; pipa([tuple(V(f(q)(i / 24, (y + 2.9) / 5.8)) + V((0, 0, .016))) for i in range(1, 24)], .009, gr, sisi=3, jenis='POLY')
            pipa([tuple(V(f(q)(.13, j / 10)) + V((0, 0, .017))) for j in range(11)], .009, mr, sisi=3, jenis='POLY')
        kubus((9.9, 6.0, .06), (0, 0, .0), al, .02)
        a = _acak(6); t = mat('tulisan tangan', '#3a4f86', .8)
        for k in range(6):
            y = 2.05 - .41 * k; x = .95; X_ = a.uniform(3.4, 4.3) if k < 5 else 2.2
            while x < X_: l = a.uniform(.25, .65); pipa([tuple(V((x + l * u, y + .06 * sin(u * 26 * l + k) * (1 if a else 1), 0)) + V((0, 0, f(1)((x + l * u - .06) / 4.7, 0)[2] + .025))) for u in [i / 12 for i in range(13)]], .014, t, sisi=3); x += l + .14
    induk(g.isi, (-.3, .2, .03), (0, 0, .10))
    _kumbang((-1.55, -.55, .43), .62, .78, '#2fa05f', False, True)
    # kaca pembesar dan pensil
    m = _besi('#c9983f', .25); X, Y = 4.55, -1.75; pipa([(X + 1.28 * cos(q), Y + 1.28 * sin(q), .62) for q in [6.28318 * i / 60 for i in range(60)]], .12, m, siklik=True, sisi=8); tanpa_bayang(bola(1.22, (X, Y, .62), kaca('lensa lup', '#f4fbff', 0, 1.45), (1, 1, .16), 72)); d = V((.72, -.62, 0)).normalized(); antara(tuple(V((X, Y, .62)) + d * 1.30), tuple(V((X, Y, .60)) + d * 1.62), .13, m, .13); antara(tuple(V((X, Y, .60)) + d * 1.58), tuple(V((X, Y, .30)) + d * 3.7), .20, kayu('gagang lup', '#5f3c22', '#3a2413', 1, 'X', .3, .6), .24)
    p, q = V((-6.3, -1.9, .20)), V((-3.7, -3.2, .20)); u = (q - p).normalized(); antara(tuple(p), tuple(q), .17, mat('pensil', '#f0b429', .35, lapis=.5), .17, seg=6); antara(tuple(q), tuple(q + u * .48), .17, mat('serut pensil', '#e3c08f', .8), .035, seg=20); antara(tuple(q + u * .40), tuple(q + u * .55), .055, mat('grafit', '#2a2c33', .5), .01); antara(tuple(p - u * .18), tuple(p), .175, _besi('#cfd3da', .3), .175); antara(tuple(p - u * .46), tuple(p - u * .17), .165, mat('penghapus', '#e8848a', .8), .17)
    _papan_meja('#d9ac74', '#b18148', 'meja kumbang'); _tembok('#f0d9a8', 6.6); _jendela(-4.4, 6.4, 5.0, 5.4, 4.4, kisi=(1, 1), tirai=None); _jendela(4.4, 6.4, 5.0, 5.4, 4.4, kisi=(1, 1), tirai=None)
    bubut([(0, 0), (.62, 0), (.66, .05), (.80, 1.3), (.86, 1.34), (.84, 1.42), (.74, 1.40), (.70, 1.2), (0, 1.2)], mat('pot jendela', '#c9643f', .8, benjol=.2, frek=14), (-6.9, 3.6, 0), seg=64); m = mat('daun jendela', '#4f9a4a', .5, lapis=.3, ragam=.3, gelap='#2f7a3a'); a = _acak(3)
    for i in range(16): q, l = 2.4 * i, a.uniform(1.4, 2.3); lembar(lambda i_, j, q=q, l=l: (-6.9 + cos(q) * (.15 + l * .55 * j) - sin(q) * (i_ - .5) * .42 * sin(pi * min(1, j * .96 + .02)) ** .8, 3.6 + sin(q) * (.15 + l * .55 * j) + cos(q) * (i_ - .5) * .42 * sin(pi * min(1, j * .96 + .02)) ** .8, 1.2 + l * (1.35 * j - .85 * j * j)), 6, 14, m, tebal=.015)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-6, 2.5, 8), 1300, 3.0, '#fff0d2', (0, 0, 0)); lampu((7, -7, 7), 520, 5, '#dbe8ff', (0, 0, .5)); kamera((.05, -12.0, 7.1), (.05, -.1, .95), 42); return dict(terang=.10)

# ---------- 6. isi setetes air kolam ----------
def _bening7(nama, w, alfa, kasar=.12, lapis=.6, sss=0): return mat(nama, w, kasar, lapis=lapis, sss=sss, alfa=alfa)
def _paramecium(L=5, b=1, badan='#c2e0c0', silia=True):
    """Paramecium sepanjang L di sumbu x, bagian depannya (tumpul) di +x, lekuk mulutnya menghadap -y. Isinya: inti merah ungu, vakuola makanan hijau cokelat, dua vakuola berdenyut."""
    a = _acak(b); R = L * .155
    def r(t): return R * (max(0, 1 - (2 * t - 1) ** 2) ** .46) * (.72 + .52 * t - .10 * t * t)      # t 0 = belakang (runcing), 1 = depan (tumpul)
    def f(t, s):
        q = max(0, 1 - ((s + pi / 2 + .5 * (t - .55)) / .62) ** 2) * max(0, 1 - ((t - .62) / .26) ** 2); k = r(t) * (1 - .42 * q); return V((L * (t - .5), k * sin(s), k * cos(s) * 1.0))
    def n(t, s): e = .004; p = f(t, s); return ((f(min(1, t + e), s) - f(max(0, t - e), s)).cross(f(t, s + e) - p)).normalized()
    with Kumpul() as g:
        lembar(lambda i, j: tuple(f(.5 - .5 * cos(pi * j), 2 * pi * i)), 64, 72, _bening7('kulit paramecium', badan, .50, .10, .9))
        lembar(lambda i, j: tuple(f(.5 - .5 * cos(pi * j), 2 * pi * i) * .93), 48, 56, _bening7('isi paramecium', '#86b878', .40, .6, 0))
        kapsul((-.16 * L, .02, .02 * L), (.06 * L, .02, -.02 * L), .062 * L, mat('inti besar', '#9c3f86', .5, sss=.2)); bola(.020 * L, (.08 * L, -.05, .035 * L), mat('inti kecil', '#6d2f77', .5), seg=20)
        for _ in range(26): t, q, k = a.uniform(.14, .90), a.uniform(0, 6.3), a.uniform(.25, .72); bola(a.uniform(.012, .026) * L, (L * (t - .5), r(t) * k * sin(q), r(t) * k * cos(q)), mat('vakuola makan%d' % (a.randrange(3)), ('#7fa04a', '#a98a46', '#8db866')[a.randrange(3)], .4, lapis=.4), seg=18)
        for t in (.22, .80):
            c = V((L * (t - .5), -r(t) * .45, r(t) * .35)); m = mat('vakuola denyut', '#f3fbff', .10, lapis=1); bola(.034 * L, tuple(c), m, seg=28); [antara(tuple(c), tuple(c + V((cos(q) * .085 * L, 0, sin(q) * .070 * L))), .008 * L, m, .003 * L) for q in [6.283 * i / 7 for i in range(7)]]
        if silia:
            D, w1, w2 = [], warna('#e9f5ec'), warna('#ffffff')
            for i in range(46):
                for j in range(40):
                    t = .5 - .5 * cos(pi * (i + .5) / 46); s = 2 * pi * (j + .5 * (i % 2)) / 40; p, k = f(t, s), n(t, s); k = k if k.dot(p - V((p.x, 0, 0))) > 0 else -k; h = L * .042 * (1.6 if t < .02 else 1); u = V((-.55 - .25 * sin(i * .7 + j * .3), 0, 0)); D.append(([tuple(p), tuple(p + k * h * .6 + u * h * .25), tuple(p + (k * .85 + u) * h)], [L * .0026, L * .0021, L * .0011], w1, w2))
            _pembuluh(D, _mw('silia', .4, .3), 4, 'silia')
    return g.isi
def _ameba(b=1, badan='#e3ecc9'):
    """Ameba selebar kira-kira 6 di bidang xz yang sedang menjulurkan kaki semu ke +x; ekornya di -x. Isinya inti, vakuola denyut, dan ganggang yang sedang dicerna."""
    a = _acak(b); K = [([(.7, .1), (1.7, .75), (2.55, 1.25), (3.25, 1.30)], .50, 1.75), ([(.6, -.3), (1.6, -.85), (2.45, -1.15)], .42, 1.8), ([(-.1, .5), (.05, 1.35), (.45, 2.10)], .34, 2.0), ([(-.7, -.5), (-1.0, -1.35), (-1.55, -1.95)], .36, 1.9), ([(-1.0, .1), (-2.0, .25), (-2.75, .05)], .46, 1.7), ([(-.6, .5), (-1.35, 1.15), (-1.75, 1.45)], .30, 2.0)]
    def bentuk(k): L = [bola(1.25 * k, (0, 0, 0), None, (1.25, .52, .86), 40), bola(.80 * k, (1.15, 0, .15), None, (1.1, .5, .9), 32), bola(.72 * k, (-1.15, 0, -.05), None, (1.1, .5, .9), 32)]; L += [pipa([(x, 0, z) for x, z in P], r * k, None, sisi=8, ujung=lambda t, e=e: e - (e - .95) * t) for P, r, e in K]; L += [bola(r * k * 1.02, (P[-1][0], 0, P[-1][1]), None, (1.05, .8, 1), 24) for P, r, e in K]; return L
    with Kumpul() as g:
        lebur(bentuk(1), _bening7('kulit ameba', badan, .30, .08, 1), .06, 14, 'ameba'); lebur(bentuk(.66), _bening7('isi ameba', '#b9c472', .36, .6, 0), .06, 10, 'isi ameba')
        bola(.40, (-.45, -.10, .15), mat('inti ameba', '#9c4a86', .45, sss=.2), (1, .8, .9), 32); bola(.10, (-.40, -.40, .18), mat('anak inti', '#5f2a5c', .5), seg=18); bola(.28, (-1.55, -.12, .15), mat('vakuola denyut', '#f3fbff', .10, lapis=1), seg=32)
        for x, z, r in ((.55, -.35, .30), (1.45, .55, .24), (.35, .75, .20), (-.75, -.85, .20)): bola(r, (x, -.10, z), _bening7('vakuola ameba', '#fbfae2', .50), seg=28); [bola(r * .42, (x + r * .4 * cos(q), -.14, z + r * .4 * sin(q)), mat('ganggang dicerna', '#4f9434', .5), seg=16) for q in (.4, 2.6, 4.6)]
        T = []; jp = lambda v, m: max(-m, min(m, v))   # butirnya tidak keluar dari badan
        while len(T) < 520:
            P, r, e = a.choice(K); t = a.random() * (len(P) - 1); i = min(int(t), len(P) - 2); u = t - i; x = P[i][0] + (P[i + 1][0] - P[i][0]) * u; z = P[i][1] + (P[i + 1][1] - P[i][1]) * u; T.append((x + jp(a.gauss(0, r * .32), r * .62), a.uniform(-.28, .05), z + jp(a.gauss(0, r * .32), r * .62), a.uniform(.016, .040)))
        T += [(jp(1.2 * a.gauss(0, .55), 1.35), a.uniform(-.42, .1), jp(.8 * a.gauss(0, .5), .62), a.uniform(.018, .042)) for _ in range(260)]; _butiran(T, mat('butir ameba', '#7f8440', .6), 'butir ameba', 1)
    return g.isi
def _euglena(L=2.6, b=1):
    """Euglena sepanjang L di sumbu x, kepalanya di +x: hijau, berbintik mata merah, dan berbulu cambuk."""
    a = _acak(b); R = L * .125; r = lambda t: R * max(0, sin(pi * t ** .82)) ** .62 * (.5 + .62 * t)
    with Kumpul() as g:
        lembar(lambda i, j: (L * (j - .5), r(j) * sin(2 * pi * i), r(j) * cos(2 * pi * i)), 48, 64, _bening7('kulit euglena', '#a9d88a', .40, .12, .8))
        pipa([(-L * .5, 0, 0), (-L * .56, 0, -.01 * L), (-L * .62, 0, .0)], .010 * L, _bening7('kulit euglena', '#a9d88a', .40, .12, .8), sisi=5)
        for i in range(34):
            t, q, k = a.uniform(.10, .80), a.uniform(0, 6.3), a.uniform(.35, .80)
            if abs(t - .46) < .07 and k < .5: continue
            bola(.036 * L, (L * (t - .5), r(t) * k * sin(q), r(t) * k * cos(q)), mat('kloroplas euglena', '#3f9a3a', .4, lapis=.4, sss=.2), (1.35, .55, 1), 18, (a.uniform(0, 3), a.uniform(0, 3), 0))
        bola(.050 * L, (-.03 * L, 0, 0), mat('inti besar', '#9c3f86', .5, sss=.2), seg=24); bola(.024 * L, (.375 * L, -.042 * L, .025 * L), mat('bintik mata', '#d8301f', .3, lapis=.6), seg=20); bola(.026 * L, (.40 * L, 0, -.022 * L), mat('vakuola denyut', '#f3fbff', .10, lapis=1), seg=18)
        pipa([(L * (.47 + .072 * i), .0, L * (.0 + .042 * sin(i * 1.15) * min(1, i / 2))) for i in range(13)], .0062 * L, mat('bulu cambuk', '#eefae6', .4), sisi=5)
    return g.isi
def _spirogyra(n=6, l=1.9, r=.42, b=1):
    """Ganggang hijau berbentuk benang sepanjang sumbu x: sel-sel tabung dengan kloroplas berpilin."""
    with Kumpul() as g:
        m, h = _bening7('dinding spirogyra', '#dff3cf', .22, .06, 1), mat('pilin hijau', '#3f9d33', .4, lapis=.4, sss=.25); x0 = -n * l / 2
        for i in range(n):
            x = x0 + l * i; antara((x + .015, 0, 0), (x + l - .015, 0, 0), r, m, r, seg=56, tumpul=.05); antara((x - .02, 0, 0), (x + .02, 0, 0), r * .985, _bening7('sekat spirogyra', '#c5e6ae', .55), r * .985, seg=48)
            P = [(x + .10 + (l - .2) * t, r * .80 * sin(7.4 * pi * t + i), r * .80 * cos(7.4 * pi * t + i)) for t in [k / 60 for k in range(61)]]; lembar(lambda u, v, P=P: tuple(V(P[min(60, round(u * 60))]) + V((.13 * (v - .5), 0, 0))), 60, 3, h, tebal=.035); [bola(.052, tuple(V(P[k])), mat('pirenoid', '#d9efb0', .4), seg=14) for k in range(4, 60, 8)]
            bola(.12, (x + l / 2, 0, 0), mat('inti besar', '#9c3f86', .5, sss=.2), (1.2, .9, .8), 22)
    return g.isi
def _diatom(L=2.0, b=1, w='#d9a040'):
    """Ganggang keersikan berbentuk perahu sepanjang L di sumbu x, cangkang kacanya bergaris halus."""
    f = lambda t: L * .17 * max(0, sin(pi * t)) ** .72
    with Kumpul() as g:
        P = [(L * (t - .5), f(t)) for t in [i / 40 for i in range(41)]]; P = P + [(x, -z) for x, z in reversed(P[1:-1])]; lempeng(P, L * .15, _bening7('cangkang diatom', '#f3e3bd', .30, .05, 1), rot=(pi / 2, 0, 0), tumpul=L * .03); lempeng([(x * .86, z * .70) for x, z in P], L * .08, mat('isi diatom' + w, w, .45, lapis=.4, sss=.25), rot=(pi / 2, 0, 0), tumpul=L * .025)
        gr = mat('garis diatom', '#fff7e0', .4, lapis=.4); [antara((L * (t - .5), -L * .078, q * f(t) * .20), (L * (t - .5), -L * .078, q * f(t) * .90), L * .0048, gr) for t in [.10 + .8 * i / 30 for i in range(31)] for q in (-1, 1)]; antara((-L * .42, -L * .08, 0), (L * .42, -L * .08, 0), L * .007, gr); bola(L * .022, (0, -L * .08, 0), gr, seg=18)
    return g.isi
def _basil_(titik, r=.05, w='#e7dcf4'):
    """Bakteri berbentuk batang. titik: [(x, y, z, arah, panjang)]."""
    m = mat('bakteri ' + w, w, .3, lapis=.5, sss=.2)
    for x, y, z, q, l in titik: kapsul((x - l / 2 * cos(q), y, z - l / 2 * sin(q)), (x + l / 2 * cos(q), y, z + l / 2 * sin(q)), r, m)
def mh7s_tetes():
    """Isi setetes air kolam di bawah mikroskop: Paramecium bersilia, ameba berkaki semu, euglena, ganggang benang, ganggang keersikan, dan titik-titik kecil bakteri."""
    a = _acak(5); induk(_paramecium(5.2, 1), (2.9, 0, 1.0), (.25, -.36, .12)); induk(_ameba(2), (-3.45, .4, -.75), (0, .06, 0), .98); induk(_euglena(2.7, 1), (-.55, -.6, 2.95), (0, -.5, .2)); induk(_euglena(2.5, 4), (6.3, 1.6, 3.6), (0, .7, .2)); induk(_spirogyra(9, 1.9, .42), (-2.2, 3.4, 4.05), (0, .20, 0)); induk(_spirogyra(9, 1.9, .40), (4.5, 5.2, -2.6), (0, -.32, .1))
    induk(_diatom(2.3), (.55, -.9, -2.45), (.1, .42, 0)); induk(_diatom(1.8, 2, '#c98f34'), (-6.7, .3, 2.6), (0, -.9, .1)); induk(_diatom(1.6, 3, '#e0ad4c'), (6.4, -.4, -1.9), (.1, -.25, 0)); T = []
    for x, z, n, s in ((.4, -.7, 26, .62), (5.9, .1, 18, .5), (-1.0, 1.35, 14, .45), (3.1, -2.4, 22, .7), (-6.5, -2.6, 14, .5)): T += [(x + a.gauss(0, s), a.uniform(-1.2, .6), z + a.gauss(0, s), a.uniform(0, 3.1), a.uniform(.12, .20)) for _ in range(n)]
    _basil_(T, .036, '#f6e9c8'); [bola(r, (x, y, z), _bening7('gelembung tetes', '#ffffff', .16, .02, 1), seg=36) for x, y, z, r in ((-5.1, 2.2, 3.4, .32), (1.7, 2.6, 3.4, .22), (7.3, 2, .9, .30), (-7.4, 2.4, .2, .24), (-.9, 3, -3.1, .26))]
    langit([(-1, '#0b6f7e'), (-.16, '#1f9a9c'), (.04, '#7ad6bf'), (.22, '#3fb3ac'), (1, '#dffff2')], .95); lampu((-5, -9, 8), 900, 6, '#ffffff', (0, 0, 0)); lampu((7, 7, 5), 1300, 7, '#f4ffe9', (0, 0, 0)); lampu((0, 6, -7), 500, 7, '#d7fff0', (0, 0, 0)); kamera((0, -17.5, .3), (0, 0, .55), 42, 3.2, (0, -.2, .5)); return dict(terang=.10)

# ---------- 7. roti berjamur ----------
def _iris_roti(t=.55, kulit='#b8743a', isi='#f4e3bf', s=1):
    """Seiris roti tawar berdiri, mukanya menghadap -y, lebarnya 3,2 dan tingginya 3,1; alasnya di z = 0."""
    P = _lengkung([(-1.38, .10), (-1.24, 0), (-.6, 0), (.6, 0), (1.24, 0), (1.38, .10), (1.42, .45), (1.40, 1.7), (1.62, 2.12), (1.52, 2.72), (1.02, 3.02), (0, 3.10), (-1.02, 3.02), (-1.52, 2.72), (-1.62, 2.12), (-1.40, 1.7), (-1.42, .45)], 5)
    with Kumpul() as g:
        lempeng([(x, z) for x, z in P], t, mat('kulit roti ' + kulit, kulit, .7, benjol=.25, frek=14, ragam=.4, gelap=campur(kulit, '#5a2f12', .4), frek2=2), rot=(pi / 2, 0, 0), tumpul=.05); lempeng([(x * .925, 1.52 + (z - 1.52) * .925) for x, z in P], t + .02, mat('isi roti ' + isi, isi, .92, benjol=1.0, frek=11, jarak=.05, sss=.12, ragam=.22, gelap=campur(isi, '#c79a5a', .35), frek2=5), rot=(pi / 2, 0, 0), tumpul=.02)
    return induk(g.isi, skala=s)
def _bercak_jamur(titik, y=-.30, b=1, muda=False, rambut=1100):
    """Bercak jamur di muka roti yang menghadap -y. titik: [(x, z, r, warna spora)]; tepinya benang putih halus, tengahnya serbuk spora."""
    a = _acak(b); D, w1, w2 = [], warna('#f3f3ea'), warna('#ffffff')
    for x, z, r, w in titik:
        for _ in range(int(rambut * r * (1 + r))):
            q, k = a.uniform(0, 6.283), a.random() ** .5; e = r * (1 + .22 * _de(cos(q) * 1.6 + x, sin(q) * 1.6 + z) * 1.4) * k; p = V((x + e * cos(q), y, z + e * sin(q))); h = a.uniform(.07, .17) * (1.1 - .5 * k); d = V((cos(q) * k * .7 + a.gauss(0, .3), -1, sin(q) * k * .7 + a.gauss(0, .3))).normalized(); D.append(([tuple(p), tuple(p + d * h * .6), tuple(p + d * h + V((a.gauss(0, .02), 0, a.gauss(0, .02) - .015)))], [.0075, .006, .004], w1, w2))
        T = []
        for _ in range(int(1500 * r * r * (0 if muda else 1)) + (0 if muda else 60)): q, k = a.uniform(0, 6.283), a.random() ** .62 * .74; e = r * (1 + .22 * _de(cos(q) * 1.6 + x, sin(q) * 1.6 + z) * 1.4) * k; T.append((x + e * cos(q), y - a.uniform(.05, .15) * (1.15 - .6 * k), z + e * sin(q), a.uniform(.014, .030)))
        if T: _butiran(T, mat('spora ' + w, w, .95, ragam=.5, gelap=campur(w, '#1c2b2a', .3), frek2=3), 'spora', 1)
    _pembuluh(D, _mw('benang jamur roti', .9, sss=.25), 4, 'benang jamur')
def mh7s_roti():
    """Roti tawar yang terlupa beberapa hari di dapur: di dua irisnya tumbuh bercak jamur hijau kebiruan bertepi benang putih."""
    k = kayu('talenan roti', '#c98d52', '#8f5c2e', .7, 'X', .35, .3); kubus((8.6, 4.2, .30), (-.6, -.1, .16), k, .12, seg=6); [silinder(.22, .34, (3.25, y, .0), mat('lubang talenan', '#5a3a1e', .9), .02, seg=30) for y in (-.0,)]
    # sisa roti utuh di belakang kiri, dua iris rebah ke depan
    for i in range(7): induk([_iris_roti(.52)], (-2.7 + .10 * i, 1.55 - .56 * i + .30, .32), (-.03 * (i > 4), 0, .06))
    o = Kumpul()
    with o: _iris_roti(.50); _bercak_jamur([(-.62, 2.12, .46, '#5f8f86'), (.48, 1.18, .62, '#6d9a8a'), (.92, 2.38, .26, '#7fa58f'), (-.72, .78, .24, '#5a877f')], -.27, 3)
    induk(o.isi, (1.42, -.75, .36), (-.42, 0, -.22)); u = Kumpul()
    with u: _iris_roti(.50); _bercak_jamur([(.55, 2.0, .34, '#6d9a8a'), (-.35, 1.0, .22, '#7fa58f')], -.27, 5)
    induk(u.isi, (-2.75, -1.58, .36), (-.30, 0, .10))
    a = _acak(8); _butiran([(a.gauss(.4, 1.9), a.uniform(-2.6, -1.4), .33 if abs(y_) < 9 else 0, a.uniform(.02, .06)) for y_ in range(70)], mat('remah roti', '#e6c48b', .9), 'remah roti', 1, (1.2, 1, .8))
    # pisau roti, mentega, dan cangkir di belakang
    bs = _besi('#d8dde5', .16); lempeng([(0, 0), (3.1, 0), (3.35, .16), (3.1, .36), (0, .36)], .04, bs, (3.3, -2.25, .06), (0, 0, .16), tumpul=.012); antara((3.35, -2.05, .13), (1.95, -2.28, .13), .14, kayu('gagang pisau', '#5f3c22', '#3a2413', 1, 'X', .35, .4), .12)
    bubut(_lengkung([(.02, 0), (.55, 0), (.60, .05), (.72, .95), (.74, 1.05)], 4) + [(.68, 1.05), (.66, .95), (.54, .12), (0, .10)], _keramik('#3f86b8'), (4.55, 1.35, 0), seg=72); pipa([(5.25, 1.35, .85), (5.72, 1.35, .82), (5.72, 1.35, .32), (5.18, 1.35, .28)], .085, _keramik('#3f86b8'), sisi=8)
    _papan_meja('#e6dccb', '#cbbda6', 'meja dapur roti'); ub = mat('ubin dapur', '#eaf2f0', .16, lapis=.8); nt = mat('nat dapur', '#c9d6d2', .9); kubus((60, .2, 14), (0, 5.2, 5.0), nt, 0); [kubus((1.52, .10, 1.02), (-12 + 1.58 * i + (.79 if j % 2 else 0), 5.08, .42 + 1.08 * j), mat('ubin dapur%d' % ((i * 5 + j * 3) % 4), ('#eaf2f0', '#dfece9', '#f4f8f6', '#d3e6e2')[(i * 5 + j * 3) % 4], .16, lapis=.8), .04) for i in range(16) for j in range(8)]
    bubut(_lengkung([(.02, 0), (.78, 0), (.86, .10), (.86, 1.75), (.70, 2.0)], 4) + [(0, 2.0)], _keramik('#f0b94a'), (-6.5, 3.3, 0), seg=72); silinder(.76, .26, (-6.5, 3.3, 1.98), kayu('tutup stoples', '#c98d52', '#965f33', .8, 'X'), .07, seg=60)
    _ruang(1500); lampu((-7, -6, 7), 700, 3.5, '#fff2dc', (0, 0, 1.2)); kamera((.45, -12.6, 4.4), (.45, 0, 1.72), 42); return dict(terang=.10)

# ---------- 8. lumut di kaki pohon raksasa ----------
def _banir(x, y, r, H, b=1, n=7, w=('#7a5d43', '#9a7a59', '#4f3a29'), lumut=.0, nx=230, ny=130):
    """Pangkal pohon raksasa berbanir: kulitnya beralur, akarnya melebar di dekat tanah. lumut: seberapa banyak yang hijau di sisi bawah."""
    C = [warna(c) for c in w]; L = [warna(c) for c in ('#4c6f2c', '#6f8f3e')]; a = _acak(b); G = [(6.283 * (i + a.uniform(-.25, .25)) / n, a.uniform(.8, 1.5), a.uniform(2.6, 5.2)) for i in range(n)]
    def jari(s, z):
        k = 1 + .05 * _de(cos(s) * 2, sin(s) * 2, z * .2 + b) + .028 * sin(34 * s + 5 * _de(cos(s) * 3, sin(s) * 3, z * .35)) + .02 * _de(cos(s) * 14, sin(s) * 14, z * .9)
        for q, l, h in G: d = (s - q + pi) % (2 * pi) - pi; k += l * exp(-(d / .20) ** 2) * exp(-z / h * 1.5) + .16 * exp(-(d / .32) ** 2) * exp(-z / h / 2.4)
        return r * k * (1 - .012 * z)
    def f(i, j): s, z = 2 * pi * i, H * j ** 1.7; k = jari(s, z); return x + k * cos(s), y + k * sin(s), z - .15
    def wr(X, Y, Z): q = _de(X * 1.3, Y * 1.3, Z * .35); c = _aduk(_aduk(C[0], C[1], .5 + 1.5 * q), C[2], max(0, 1.9 * _de(X * 4.2, Y * 4.2, Z * .5))); h = lumut * (1.35 - Z / 4.5) + 1.5 * _de(X * .9, Y * .9, Z * .9 + 7) - .3; return _aduk(c, _aduk(L[0], L[1], .5 + _de(X * 5, Y * 5, Z * 5)), max(0, min(1, h * 1.6)))
    return _medan(f, wr, nx, ny, _mw('kulit banir', .95, benjol=.8, frek=8, jarak=.05), 'banir')
def _lumut_sporofit(titik, n, b=1):
    """Tangkai spora di atas bantal lumut. titik sama dengan _bantal_lumut."""
    a = _acak(b); S = []
    for x, y, z, r, h in titik:
        for _ in range(int(n * r)): q, k = a.uniform(0, 6.3), a.random() ** .5 * .75; p = V((x + r * k * cos(q), y + r * k * sin(q), z + h * (1 - k * k) ** .5 - .04)); l = a.uniform(.38, .70); e = p + V((a.gauss(0, .07), a.gauss(0, .07), l)); d = V((a.gauss(0, .5), a.gauss(0, .5), .25)).normalized(); S.append(([tuple(p), tuple(p.lerp(e, .6)), tuple(e)], [.010, .009, .007], warna('#a3642f'), warna('#c98146'))); S.append(([tuple(e), tuple(e + d * .05), tuple(e + d * .13), tuple(e + d * .19)], [.012, .030, .027, .007], warna('#9a5f2a'), warna('#d99a52')))
    _pembuluh(S, _mw('tangkai spora lumut', .5, .2), 7, 'spora lumut')
def mh7s_lumut():
    """Bantal lumut setinggi jari di depan kaki pohon hutan yang batangnya menjulang keluar dari gambar. Seorang anak berdiri di sampingnya dan mendongak."""
    a = _acak(2); tz = lambda x, y: .22 * _de(x * .35, y * .35, 3) + .10 * _de(x * 1.1, y * 1.1, 5); _medan(lambda i, j: (-26 + 52 * i, -10.5 + 46 * j, tz(-26 + 52 * i, -10.5 + 46 * j) - .05), lambda X, Y, Z: _aduk(warna('#5a4330'), warna('#7d9a4a'), .35 + 1.3 * _de(X * .6, Y * .6, 2)), 150, 130, _mw('tanah hutan', .95, benjol=.7, frek=6, jarak=.05), 'tanah hutan')
    _banir(4.1, 4.4, 2.5, 26, 3, 7, lumut=.55); [_banir(x, y, r, 30, 10 + i, 6, w, .25, 90, 60) for i, (x, y, r, w) in enumerate(((-9.5, 15, 1.3, ('#8a7a60', '#a8977a', '#6a5a45')), (-3.4, 21, 1.5, ('#9aa088', '#b3b79c', '#7f8770')), (13.5, 17, 1.4, ('#8f8a6c', '#a9a487', '#73704f')), (-15.5, 23, 1.6, ('#a3ac92', '#b9c0a6', '#8a947a')), (9.3, 27, 1.5, ('#a9b59c', '#bcc6ae', '#939f86'))))]
    _daun_gugur((-9, 11, -8.6, 9), 520, 3, (.35, .62), tinggi=lambda x, y: tz(x, y) + .02)
    T = [(x, y, tz(x, y) - .06, r, h) for x, y, r, h in ((-3.55, -8.0, 1.05, .80), (-2.35, -8.3, .78, .58), (-4.75, -7.5, .82, .62), (-1.35, -7.9, .62, .44), (-3.2, -7.0, .85, .60), (-5.8, -7.9, .72, .50), (-2.0, -7.1, .55, .38), (3.4, -7.4, .62, .42), (4.4, -7.0, .80, .56), (5.4, -7.6, .60, .44), (1.0, -2.0, .7, .4), (6.6, -.6, .9, .5), (2.6, .2, .8, .5))]; _bantal_lumut(T, 4, rapat=2100, tinggi=(.07, .16)); _lumut_sporofit(T[:10], 9, 6)
    D, S = [], []; [_paku(x, y, tz(x, y), R, b, 11, D, S) for x, y, R, b in ((9.6, -2.6, 2.9, 1), (-9.6, -1.4, 2.7, 2), (-7.6, 4.5, 2.6, 3), (10.2, 6.0, 3.0, 4), (-1.2, 9.5, 2.6, 5), (.2, 5.2, 1.9, 6))]; _pembuluh(S, _mw('tangkai paku', .6)); _daunan(D, _mw('daun paku', .5, .2, .08), 4, lambda t: (1 - t ** 1.6) * min(1, .5 + 3 * t))
    _boneka((-1.25, 1.6, 1.62), 2.45, .74, baju='#e2503c', celana='#3a4a63', kulit='#c98d62', rambut='#2a1d18', gaya='pendek', raut='tenang', kepala=(.0, -.55, 0), lengan='pendek')
    _gumpal([(a.uniform(-24, 24), 32 + a.uniform(-3, 3), a.uniform(0, 5), a.uniform(2.5, 4.5)) for _ in range(34)], ('#9dbf8a', '#b5cf9e', '#8bb07c'), _mw('hutan jauh', .95, benjol=.6, frek=3, jarak=.1), 3)
    langit([(-1, '#5d6b45'), (-.05, '#d3ebb4'), (.25, '#cfeccd'), (.6, '#bfe6e4'), (1, '#dff1ee')], 1.0); matahari((.55, .55, -.80), 2.9, '#fff0cd', 3); lampu((-6, -13, 5), 700, 6, '#fff6e0', (-1, 0, 1)); kamera((-.3, -14.6, 1.55), (.35, 0, 3.05), 33, 5.6, (-1.5, -4.5, 1.5)); return dict(terang=.12)

# ---------- 9. di balik kayu lapuk ----------
def _lipan(P, r=.13, b=1, w=('#9a4a1e', '#c9702e', '#e8a24e')):
    """Lipan di atas tanah mendatar sepanjang P (kepala di titik pertama): badannya pipih, sepasang kaki panjang di tiap ruas."""
    H = _halus3([(x, y, .16) for x, y in P], 30); L = [0]; [L.append(L[-1] + (q - p).length) for p, q in zip(H, H[1:])]; n = 21; m, m2, k = mat('lipan', w[0], .22, lapis=.9), mat('kepala lipan', w[1], .22, lapis=.9), mat('kaki lipan', w[2], .35, lapis=.6)
    def di(s): i = next((i for i in range(1, len(L)) if L[i] >= s), len(L) - 1); t = (s - L[i - 1]) / max(1e-6, L[i] - L[i - 1]); return H[i - 1].lerp(H[i], t), (H[i] - H[i - 1]).normalized()
    for i in range(n):
        p, d = di(L[-1] * (i + .5) / n); q = atan2(d.y, d.x); u = V((-d.y, d.x, 0)); e = 1 - .45 * max(0, (i / n - .75) / .25); bola(1, tuple(p), m2 if i == 0 else m, (L[-1] / n * .62, r * 1.25 * e, r * .62), 28, (0, 0, q))
        for s in (-1, 1):
            if i: g = .25 * sin(i * 1.1 + (s > 0)); pipa([tuple(p + u * s * r * .9), tuple(p + u * s * r * 2.3 + d * (g - .12) + V((0, 0, .06))), tuple(p + u * s * r * 3.5 + d * (g - .30) + V((0, 0, -.14)))], .026, k, sisi=5, ujung=lambda t: 1.2 - .7 * t)
            else: pipa([tuple(p - d * .10 + u * s * r * .5), tuple(p - d * .55 + u * s * r * 2.0 + V((0, 0, .10))), tuple(p - d * 1.0 + u * s * r * 3.4 + V((0, 0, .02)))], .022, k, sisi=5, ujung=lambda t: 1.1 - .6 * t)
    p, d = di(L[-1]); u = V((-d.y, d.x, 0)); [pipa([tuple(p), tuple(p + d * .35 + u * s * .18), tuple(p + d * .75 + u * s * .30)], .03, k, sisi=5) for s in (-1, 1)]
def _kutu_kayu(x, y, z, q, s=.3, w='#5d6470'):
    """Kutu kayu (Isopoda) lonjong berkulit ruas-ruas."""
    m = mat('kutu kayu' + w, w, .35, lapis=.5)
    with Kumpul() as g:
        for i in range(9): t = (i + .5) / 9; r = sin(pi * (t * .9 + .05)) ** .55; bola(1, (1.0 - 2.0 * t, 0, .12), m, (.20, .62 * r, .46 * r), 28)
        for s_ in (-1, 1): [pipa([(.6 - 1.2 * i / 6, s_ * .45, .10), (.6 - 1.2 * i / 6, s_ * .82, -.02)], .035, m, sisi=4) for i in range(7)]; pipa([(1.0, s_ * .15, .15), (1.35, s_ * .40, .22), (1.65, s_ * .42, .10)], .035, m, sisi=4)
    return induk(g.isi, (x, y, z), (0, 0, q), s)
def mh7s_kayu():
    """Sebatang kayu lapuk baru digulingkan. Di tanah lembap bekas tempatnya ada lipan, cacing tanah, siput, laba-laba, kutu kayu, kumbang, dan seekor katak kecil."""
    a = _acak(7); rongga = lambda x, y: exp(-((y + .55) / 1.15) ** 2) * max(0, min(1, (6.1 - abs(x)) / 1.2)); tz = lambda x, y: .16 * _de(x * .5, y * .5, 2) + .05 * _de(x * 2.4, y * 2.4, 9) - .42 * rongga(x, y)
    _medan(lambda i, j: (-17 + 34 * i, -7.5 + 26 * j, tz(-17 + 34 * i, -7.5 + 26 * j)), lambda X, Y, Z: _aduk(_aduk(warna('#6d4f37'), warna('#8a6a48'), .5 + 1.2 * _de(X * 1.4, Y * 1.4, 4)), warna('#3a281c'), min(1, 1.15 * rongga(X, Y))), 240, 190, _mw('tanah kayu', .96, benjol=.9, frek=9, jarak=.05), 'tanah kayu')
    _kayu_tua((-5.9, 2.35, 1.02), (5.7, 2.75, 1.10), 1.28, 5, n=70, sisi=60); boleh = lambda x, y: None if rongga(x, y) > .22 or y > 1.0 and y < 3.6 and abs(x) < 6 else tz(x, y) + .03; _daun_gugur((-10, 10, -7, 12), 620, 5, (.55, .95), tinggi=boleh)
    T = [(x, y, z, r, h) for x, y, z, r, h in ((-4.2, 1.72, 1.85, .55, .30), (-3.4, 1.95, 2.10, .60, .32), (-4.9, 2.0, 1.95, .45, .26), (3.1, 2.1, 2.22, .62, .32), (3.9, 2.3, 2.28, .48, .28), (2.4, 2.35, 2.32, .42, .24))]; _bantal_lumut(T, 3, rapat=1700, tinggi=(.07, .15))
    # jamur papan di sisi kayu
    for x, z, r, w in ((-.9, 1.55, .52, '#d98a3a'), (-.1, 1.25, .44, '#e09a48'), (.75, 1.62, .48, '#cf7d30')): bubut([(0, -.10), (r * .7, -.05), (r, .02), (r * .96, .07), (r * .5, .13), (0, .15)], mat('jamur papan' + w, w, .6, lapis=.2, benjol=.2, frek=8), (x, 1.22, z), a0=-pi, a1=0, seg=48); bubut([(r * .99, .0), (r * 1.03, .03), (r * .98, .065)], mat('tepi jamur papan', '#fbeccb', .7), (x, 1.22, z), a0=-pi, a1=0, seg=48)
    dasar = lambda x, y, h=0: (x, y, tz(x, y) + h)
    _lipan([(-1.4, -1.05), (-2.2, -.55), (-3.3, -.95), (-4.4, -.45), (-5.2, -.8)], .15); induk([o for o in bpy.context.scene.objects if o.name.startswith('_')], (0, 0, 0)) if False else None
    _cacing_utuh([(.2, -1.35, tz(.2, -1.35) + .14), (.9, -.95, tz(.9, -.95) + .14), (1.6, -1.35, tz(1.6, -1.35) + .14), (2.45, -.95, tz(2.45, -.95) + .13), (3.1, -1.30, tz(3.1, -1.3) + .06), (3.4, -1.2, tz(3.4, -1.2) - .14)], .16); _cacing_utuh([(-.7, .25, tz(-.7, .25) + .12), (.1, .05, tz(.1, .05) + .13), (.7, .40, tz(.7, .4) + .12), (1.2, .30, tz(1.2, .3) - .10)], .13)
    with Kumpul() as g: _siput()
    induk(g.isi, dasar(3.55, -2.55, .55), (0, 0, 2.75), .34)
    with Kumpul() as g: _laba()
    induk(g.isi, dasar(4.3, .05, .44), (0, 0, -2.3), .27)
    with Kumpul() as g: _katak()
    induk(g.isi, dasar(-4.05, -2.75, .62), (0, 0, -.55), .42); _kutu_kayu(*dasar(-.35, -2.0, .10), 2.4, .30); _kutu_kayu(*dasar(1.9, .35, .10), .5, .28, '#6b6f78'); _kutu_kayu(*dasar(-2.9, .25, .10), -.3, .27); _kutu_kayu(*dasar(2.55, -.05, .08), 1.7, .24, '#53585f'); _kumbang(dasar(-1.55, -2.75, .05), .5, .36, '#7a2f1c', False, False)
    D, S = [], []; [_paku(x, y, tz(x, y), R, b, 11, D, S) for x, y, R, b in ((-9.2, 4.0, 3.2, 1), (8.9, 4.4, 3.4, 2), (9.6, -3.6, 2.4, 3))]; _pembuluh(S, _mw('tangkai paku', .6)); _daunan(D, _mw('daun paku', .5, .2, .08), 4, lambda t: (1 - t ** 1.6) * min(1, .5 + 3 * t))
    langit([(-1, '#5d6b45'), (0, '#dfeccb'), (1, '#f6fbe6')], .7); matahari((.45, .50, -.90), 3.0, '#ffefcf', 3); lampu((-5, -9, 8), 800, 5, '#fff6e4', (0, -.5, 0)); kamera((-.25, -12.2, 7.1), (-.25, -.15, .30), 41); return dict(terang=.10)

# ---------- panel cerita: London 1665, Delft 1674, London 1677 ----------
def _kutu(m, s=1):
    """Gambar garis seekor kutu dari samping di bidang xz, menghadap -x, lebarnya kira-kira 3,4."""
    q = lambda P, r=.022: pipa([(x * s, 0, z * s) for x, z in P], r * s, m, sisi=3)
    B = [(-1.05, .18), (-.75, .62), (-.15, .92), (.55, .98), (1.15, .70), (1.42, .15), (1.20, -.35), (.55, -.62), (-.25, -.55), (-.85, -.25), (-1.05, .18)]; q(_lengkung(B, 5), .030)
    for x0, z0, x1, z1 in ((-.55, .76, -.62, -.38), (-.12, .92, -.18, -.56), (.32, .97, .28, -.60), (.74, .90, .72, -.58), (1.10, .72, 1.08, -.42)): q(_lengkung([(x0, z0), ((x0 + x1) / 2 + .14, (z0 + z1) / 2), (x1, z1)], 5))
    q(_lengkung([(-1.02, .30), (-1.30, .30), (-1.52, .08), (-1.42, -.20), (-1.10, -.18), (-.98, .02)], 5), .028); q([(-1.40, -.18), (-1.55, -.55)], .024); q([(-1.42, .27), (-1.62, .48)], .018); bola(.05 * s, (-1.36 * s, 0, .08 * s), m, seg=14)
    for P in ([(-.80, -.28), (-1.15, -.62), (-1.0, -.98), (-1.30, -1.20)], [(-.35, -.52), (-.62, -.95), (-.38, -1.22), (-.66, -1.42)], [(.45, -.62), (.95, -.98), (.42, -1.32), (.78, -1.62), (.60, -1.78)], [(.10, -.58), (.35, -1.02), (.02, -1.30), (.22, -1.55)]): q(P, .034)
    for i in range(26): t = i / 25; k = 1.0 + 0 * t; x = -.70 + 1.95 * t; z = .95 * sin(pi * min(1, max(0, (x + 1.05) / 2.5))) ** .8; q([(x, z), (x + .12, z + .07)], .010)
def mh7s_cerita_hooke():
    """London, 1665: seorang ilmuwan menggambar dengan pena bulu. Di mejanya ada mikroskop tabung kuningan dan lampu; gambar kutu yang diperbesar disandarkan di sebelahnya."""
    H, tH, sH = (-2.30, 1.15, -.55), .62, 1.12; rb = '#5a3f2a'; T = V((-.92, -.72, .22))
    _boneka(H, tH, sH, leher=(.14, -.40, 1.69), baju='#7a3f34', lengan='panjang', celana='#3d3026', kulit='#e3b08a', rambut=rb, gaya='gondrong', besar=.94, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', kepala=(.06, .30, .04), raut='senyum',
        tangan=((tuple(_lokal((-2.45, -.72, .13), H, tH, sH)), _putar_ke((.6, -.8, -.05), tH), (0, 0, -1), .15), (tuple(_lokal(tuple(T), H, tH, sH)), _putar_ke((.55, -.75, -.35), tH), _putar_ke((-.5, -.3, -.6), tH), .75)), kutub=((-.9, .3, -.7), (.8, .5, -.7)))
    _kertas_coret((-1.35, -1.25, .01), (2.2, 1.45), .10, 6); m = mat('bulu pena', '#fbf7ec', .8); u = T + V((.10, -.18, -.12)); pipa([tuple(u), tuple(u + V((.10, .16, .35))), tuple(u + V((.34, .30, .85)))], .016, mat('tulai', '#efe0bd', .5), sisi=3); lembar(lambda i, j: tuple(u + V((.10 + .26 * j + (i - .5) * .26 * sin(pi * min(1, .10 + j * .9)) ** .7, .16 + .15 * j, .35 + .55 * j + .05 * (i - .5)))), 8, 20, m, tebal=.01)
    a = V((-.30, .10, 1)).normalized(); C = V((.52, .35, 0)); _mikroskop(C + a * 2.35, a, C); b = mat('kuningan lilin', '#c9983f', .26, logam=1)
    # lampu minyak dan bola air pemusat cahaya
    X, Y = 1.55, 1.05; bubut([(0, 0), (.34, 0), (.38, .05), (.30, .10), (.08, .16), (.06, .70), (.28, .84), (.34, 1.0), (.28, 1.12), (.08, 1.16), (0, 1.16)], b, (X, Y, 0), seg=56); bubut([(0, 0), (.06, .06), (.085, .17), (.05, .32), (0, .45)], pijar('api lilin', '#ffb347', 15), (X, Y, 1.17), seg=32); titik((X, Y - .05, 1.42), 90, '#ffb457', .10)
    # gambar kutu besar di papan miring
    with Kumpul() as g: kubus((3.9, .07, 3.0), (0, 0, 0), kayu('papan gambar tua', '#8a5a34', '#543218', .8, 'X', .5, .3), .03); kubus((3.55, .02, 2.68), (0, -.045, 0), mat('kertas kutu', '#f4e8cb', .9, ragam=.2, gelap='#e2cfa4', frek2=2), .004); o = Kumpul(); o.__enter__(); _kutu(mat('tinta kutu', '#3f2c1c', .85), .92); o.__exit__(None, None, None); induk(o.isi, (.0, -.062, .22))
    induk(g.isi, (3.50, 1.05, 1.56), (-.20, 0, -.20)); antara((3.7, 2.2, .02), (3.55, 1.45, 2.3), .05, kayu('penyangga', '#6f4524', '#4a2c16', 1, 'Z', .5, .3))
    bubut([(0, 0), (.24, 0), (.30, .06), (.28, .26), (.16, .34), (.18, .40), (0, .40)], mat('botol tinta cerita7', '#1f2a44', .1, lapis=1), (.35, -1.15, 0))
    with Kumpul() as g:
        for i, (w, l) in enumerate((('#2f5a52', 1.35), ('#8a3b2c', 1.22), ('#4a4a78', 1.12))): kubus((l, .92 - .05 * i, .20), (0, 0, .10 + .205 * i), mat('buku tua' + w, w, .6, lapis=.2), .04, (0, 0, .12 * i)); kubus((l - .06, .86 - .05 * i, .15), (.05, -.01, .10 + .205 * i), mat('tepi kertas tua', '#e8d9b4', .9), .01, (0, 0, .12 * i))
    induk(g.isi, (-3.95, -.55, 0), (0, 0, .2))
    kubus((40, 24, .4), (0, 6, -.2), kayu('meja hooke', '#9a6a42', '#63412a', .5, 'X', .45, .25), .05); _ruang_tua('#7c8a62', '#7a4c2a', jendela=.35); langit([(-1, '#4a4c50'), (0, '#d3ccb8'), (1, '#f4efe2')], .62); lampu((-6, -4, 6.5), 820, 2.8, '#ffe9c0', (0, 0, 1)); lampu((5, -7, 6), 420, 4, '#ffe9cc', (.6, 0, 1)); kamera((.45, -11.0, 3.9), (.45, 0, 1.52), 45); return dict(terang=.2)
def _kincir7(x, y, z, s=1, putar=.4):
    """Kincir angin tua Belanda: menara segi delapan, tudung, dan empat bilah berkisi."""
    with Kumpul() as g:
        bubut([(0, 0), (1.55, 0), (1.05, 3.6), (0, 3.6)], mat('dinding kincir', '#9a5b42', .9, benjol=.3, frek=9), seg=8); bubut([(1.62, 1.35), (1.95, 1.35), (1.95, 1.47), (1.62, 1.47)], mat('serambi kincir', '#f2e9d8', .8), seg=32); bubut([(0, 3.55), (1.18, 3.6), (1.02, 4.25), (.55, 4.75), (0, 4.88)], mat('tudung kincir', '#5a4a3c', .85), seg=40); k = kayu('bilah kincir', '#e8dcc4', '#b9a584', 1, 'X'); c = V((0, -1.35, 4.15)); antara((0, -.6, 4.15), (0, -1.45, 4.15), .13, k)
        for i in range(4):
            q = putar + pi / 2 * i; e, f = V((cos(q), 0, sin(q))), V((-sin(q), 0, cos(q))); antara(tuple(c), tuple(c + e * 3.5), .055, k)
            for j in range(12): p = c + e * (.75 + .25 * j); antara(tuple(p), tuple(p + f * .62), .020, k)
            for h in (.21, .42, .62): antara(tuple(c + e * .75 + f * h), tuple(c + e * 3.5 + f * h), .020, k)
            lembar(lambda i_, j_: tuple(c + e * (.8 + 2.6 * i_) + f * (.03 + .56 * j_) + V((0, .03 + .04 * sin(pi * i_), 0))), 10, 4, mat('layar kincir', '#fbf3e2', .9), tebal=.01)
        [kubus((.34, .05, .46), (x_, -1.34 + .12 * abs(x_) - .11 * (z_ - 1), z_), mat('jendela kincir', '#3d4a56', .3, lapis=.5), .01) for x_, z_ in ((0, 2.35),)]; kubus((.55, .06, .95), (0, -1.49, .48), mat('pintu kincir', '#4c7a58', .7), .01)
    return induk(g.isi, (x, y, z), (0, 0, .25), s)
def mh7s_cerita_danau():
    """Danau dekat Delft, 1674: seorang pedagang kain di ujung dermaga mengangkat tabung kaca berisi air danau yang kehijauan. Di belakangnya ada perahu, alang-alang, dan kincir angin."""
    a = _acak(4); kubus((120, 70, .1), (0, 30, -.55), mat('air danau7', '#5f9a7a', .08, lapis=1, benjol=.45, frek=2.2, jarak=.06), 0); _medan(lambda i, j: (-40 + 80 * i, 19 + 16 * j, -.75 + .75 * min(1, 4 * j) + .25 * _de(i * 20, j * 3)), lambda X, Y, Z: _aduk(warna('#7fae5a'), warna('#a9c878'), .5 + _de(X * .3, Y * .3, 1)), 80, 12, _mw('tepi danau', .95, benjol=.4, frek=4), 'tepi danau'); _rumput((-30, 30, 18.6, 20.5), 2600, ('#6f9a4a', '#8fb55c', '#a9b968'), (.5, 1.5), .06, lambda x, y: -.45, 5, .4)
    _kincir7(-9.6, 24, 0, 1.7, .5); _kincir7(8.8, 34, 0, 1.25, .95); [bola(r, (x, y, z), mat('pohon danau%d' % (i % 2), ('#6f9f5a', '#5f8f55')[i % 2], .95, benjol=.7, frek=3, jarak=.1), (1, 1, .8), 30, goyang=.15) for i, (x, y, z, r) in enumerate(((-15, 27, .8, 2.3), (-18.5, 29, .8, 2.8), (1.6, 28, .6, 1.7), (3.9, 29, .6, 2.0), (14.5, 29, .8, 2.4), (18.5, 30, .9, 3.0)))]; kubus((2.6, 2.2, 1.7), (3.2, 26, .85), mat('rumah danau', '#e6c9a0', .9), .03); lembar(lambda i, j: (3.2 + (i - .5) * 3.0, 26 + (j - .5) * 2.8, 1.65 + 1.35 * (1 - abs(2 * j - 1))), 2, 8, mat('atap danau', '#b5523a', .85), tebal=.08)
    # dermaga
    k = kayu('dermaga danau', '#a57c52', '#745233', .8, 'Y', .45, .3); [kubus((.62, 7.2, .14), (-3.1 + .66 * i, -2.3, -.02 - .008 * (i % 3)), k, .03) for i in range(7)]; [antara((x, y, -1.4), (x, y, .62), .15, kayu('tiang dermaga', '#7f5c3a', '#543a22', 1, 'Z', .6, .3), .15, tumpul=.04) for x, y in ((-3.6, 1.15), (1.35, 1.15), (-3.6, -2.6), (1.35, -2.6))]
    # Leeuwenhoek dengan tabung kaca
    B, tB, sB = (-1.25, -.55, 2.35), .22, 1.10; rb = '#6d4a30'; T = V((-.02, -1.35, 4.12)); K = (.40, -.05, .02)
    _boneka(B, tB, sB, baju='#4a5f7f', lengan='panjang', celana='#3b3128', kulit='#e6b792', rambut=rb, gaya='gondrong', kumis=rb, besar=.96, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', kepala=K, raut='senyum', kancing=True,
        tangan=(((-.72, -.12, .10), (.05, -.12, -1), (1, 0, 0), .3), (tuple(_lokal(tuple(T), B, tB, sB)), _putar_ke((.25, -.10, .95), tB), _putar_ke((-.7, -.6, 0), tB), .85)), kutub=((-.8, .6, -.5), (.9, .3, -.7)))
    u = T + V((.02, -.20, -.18)); tanpa_bayang(bubut([(0, 0), (.13, .03), (.17, .12), (.17, 1.05), (.20, 1.08), (.20, 1.12), (.15, 1.12), (.14, 1.04), (.14, .14), (.10, .06), (0, .05)], kaca('tabung danau', '#f6fffb', 0, 1.42), tuple(u), seg=56)); bubut([(0, .06), (.10, .07), (.135, .15), (.135, .74), (0, .74)], mat('air danau tabung', '#a9d08a', .05, lapis=1, alfa=.72), tuple(u), seg=48); _butiran([(u.x + a.uniform(-.10, .10), u.y - .05 + a.uniform(-.06, .06), u.z + a.uniform(.14, .70), .012) for _ in range(46)], mat('butir hijau danau', '#4f8f3c', .7), 'butir danau', 1)
    # perahu dayung, alang-alang, ember
    from adegan_ekologi7 import _rumpun
    L_ = kayu('perahu danau', '#b5763f', '#7d4c26', .8, 'X', .45, .3)
    with Kumpul() as g: lembar(lambda i, j: ((-2.6 + 5.2 * i), (.95 * sin(pi * (.06 + .88 * i)) ** .55) * cos(pi * j) * (1 - .25 * sin(pi * j)), .10 + .62 * (1 - sin(pi * j)) + .28 * (2 * i - 1) ** 2 * (1 - sin(pi * j) * .6)), 40, 20, L_, tebal=.07); [kubus((.5, 1.55, .07), (x, 0, .52), kayu('bangku perahu', '#d3a063', '#a3733f', .8, 'Y'), .02) for x in (-.9, .8)]
    induk(g.isi, (3.75, 1.5, -.62), (.02, .02, .28), 1.05); D = []; S = []
    for x, y, n in ((-5.2, .6, 46), (5.6, -.9, 40), (6.6, 3.6, 36), (-6.6, 3.4, 40)):
        for _ in range(n): p = V((x + a.gauss(0, .5), y + a.gauss(0, .35), -.6)); h = a.uniform(1.6, 3.1); q = p + V((a.gauss(0, .22), a.gauss(0, .15), h)); S.append(([tuple(p), tuple(p.lerp(q, .55) + V((a.gauss(0, .04), 0, 0))), tuple(q)], [.034, .028, .012], warna('#6f8f3f'), warna('#a9b95a'))); (S.append(([tuple(q - (q - p) * .02), tuple(q + V((0, 0, .02))), tuple(q + V((.0, 0, .42))), tuple(q + V((0, 0, .46)))], [.02, .062, .062, .015], warna('#6b4426'), warna('#8a5a34'))) if a.random() < .28 else None); D.append((tuple(p + V((0, 0, .2))), (a.gauss(0, .3), a.gauss(0, .2), 1), (1, 0, 0), h * a.uniform(.6, .95), .09, a.uniform(.3, 1.1), .2, '#7fa04a', '#a9bf62'))
    _pembuluh(S, _mw('alang danau', .7), 6, 'alang'); _daunan(D, _mw('daun alang', .6, .1, .08), 7, lambda t: (1 - t) ** .6 * min(1, .5 + 3 * t)); bubut([(0, 0), (.42, 0), (.52, .85), (.55, .88), (.50, .88), (.42, .10), (0, .10)], kayu('ember tua', '#a57a4c', '#6f4c2a', 1.2, 'Z', .5, .3), (.62, -2.35, .06), seg=48); [bubut([(.44 + .10 * z, z * .9), (.47 + .10 * z, z * .9), (.485 + .10 * z, z * .9 + .07), (.44 + .10 * z, z * .9 + .07)], _besi('#8a8f98', .4), (.62, -2.35, .06), seg=48) for z in (.15, .7)]
    _siang8(.55) if False else langit([(-1, '#6f8f6a'), (-.02, '#fbeed2'), (.18, '#cfe6f2'), (1, '#7fb9e6')], .9); matahari((.60, .62, -.62), 3.0, '#ffeccb', 3); lampu((-4, -9, 6), 520, 5, '#fff3de', (-1, 0, 3)); kamera((.25, -12.8, 3.9), (.25, 0, 2.85), 40); return dict(terang=.12)
def mh7s_cerita_lada():
    """London, 1677: seorang ilmuwan mengintip lewat mikroskop, dua orang lain menunggu giliran. Di meja ada stoples air rendaman lada dan lilin."""
    M, tM, sM = (-1.62, .95, -.78), .86, 1.12; L = (.10, -.52, 1.64); K = (.02, .34, .05); bs = .94; rb = '#5a3f2a'
    mata_ = _letak_kepala(M, tM, sM, L, K, bs, (-.205, -.60, .035)); a_ = V((-.36, .20, 1)).normalized(); E = mata_ + V((-.01, -.05, .035)); C = E - a_ * (E.z / a_.z); T1 = E - a_ * .72 + V((-.05, -.13, 0)); T2 = V((C.x - .50, C.y + .42, .16))
    _boneka(M, tM, sM, leher=L, baju='#7a3f34', lengan='panjang', celana='#3d3026', kulit='#e3b08a', rambut=rb, gaya='gondrong', besar=bs, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', kepala=K, raut='senyum', mata='intip', tangan=((tuple(_lokal(T1, M, tM, sM)), _putar_ke((.9, .25, .25), tM), _putar_ke((.1, 1, -.1), tM), .55), (tuple(_lokal(T2, M, tM, sM)), _putar_ke((.9, -.5, -.1), tM), (0, 0, -1), .2)), kutub=((-.9, .1, -.9), (.9, .3, -.5)))
    _mikroskop(E, a_, C)
    for p, q, w, r, h, km, kp, rt in (((C.x + 1.75, 2.15, -.55), -.55, '#3f5a6f', '#d9d3c8', '#e6bd97', '#d9d3c8', (-.10, .12, .04), 'terbuka'), ((C.x + 3.45, 1.55, -.62), -.85, '#4f6a4a', '#3b2a20', '#dda67c', None, (-.05, .10, -.03), 'senyum')):
        _boneka(p, q, 1.10, leher=(0, -.16, 1.74), baju=w, lengan='panjang', celana='#33302c', kulit=h, rambut=r, gaya='gondrong', kumis=km, besar=.94, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', kepala=kp, raut=rt, tangan=(((-.42, -.62, .82), (.75, -.15, .55), (0, .9, .2), .35), ((.50, -.60, .55), (-.75, -.35, .15), (0, -.3, 1), .3)), kutub=((-.9, .4, -.7), (.9, .4, -.7)))
    # stoples air lada, butir lada, lilin, kertas
    X, Y = C.x + 1.55, C.y - .35; tanpa_bayang(bubut(_lengkung([(.02, 0), (.46, .01), (.52, .08), (.52, .92), (.44, 1.04), (.42, 1.12), (.47, 1.16)], 5) + [(.44, 1.16), (.39, 1.11), (.41, 1.03), (.48, .91), (.48, .10), (.42, .05), (.02, .04)], kaca('stoples lada', '#f8fcfa', 0, 1.42), (X, Y, 0), seg=80)); bubut([(0, .06), (.42, .07), (.465, .12), (.465, .78), (0, .78)], mat('air lada', '#d9c48f', .05, lapis=1, alfa=.34), (X, Y, 0), seg=64); a = _acak(5); ml = mat('butir lada', '#2a211b', .8, benjol=.7, frek=20, jarak=.02); _butiran([(X + .38 * a.random() ** .5 * cos(q), Y + .38 * a.random() ** .5 * sin(q), .12 + a.uniform(0, .10), .055) for q in [a.uniform(0, 6.3) for _ in range(60)]], ml, 'lada', 2); _butiran([(X + .95 + a.gauss(0, .20), Y - .48 + a.gauss(0, .14), .055, .055) for _ in range(16)], ml, 'lada', 2)
    b = mat('kuningan lilin', '#c9983f', .26, logam=1); x, y = C.x + .95, C.y + .95; bubut([(0, 0), (.42, 0), (.46, .05), (.42, .10), (.12, .13), (.07, .22), (.07, .42), (.15, .50), (.16, .58), (0, .58)], b, (x, y, 0), seg=56); silinder(.125, .95, (x, y, .55), mat('lilin', '#fbf1d8', .45, sss=.5), .03, seg=40); bubut([(0, 0), (.055, .06), (.075, .16), (.045, .30), (0, .42)], pijar('api lilin', '#ffb347', 15), (x, y, 1.53), seg=32); titik((x, y - .05, 1.75), 90, '#ffb457', .10); _kertas_coret((C.x + .10, C.y - 1.20, .01), (1.7, 1.10), .10, 9); _pena((C.x + .72, C.y - 1.45, .06), .7)
    # rak buku di dinding
    r = kayu('rak lama', '#7a4c2a', '#4a2c16', .7, 'X', .5, .2); X0 = C.x + 2.6; [kubus((5.6, .7, .12), (X0, 3.75, z), r, .02) for z in (2.35, 3.75, 5.15)]; [kubus((.14, .75, 3.6), (X0 + q * 2.8, 3.75, 3.7), r, .02) for q in (-1, 1)]; x = X0 - 2.65
    while x < X0 + 2.6:
        for z in (2.41, 3.81): t, h, w = .20, a.uniform(.85, 1.15), a.choice(('#7a2f2a', '#2f4a5a', '#5a4a2a', '#3f5a3c', '#8a6a3a', '#4a3a5a')); kubus((.19, .55, h), (x, 3.70, z + h / 2), mat('punggung buku' + w, w, .6, lapis=.2), .03); kubus((.195, .02, .04), (x, 3.425, z + h * .72), mat('pita emas', '#d9b25a', .3, logam=.6), 0)
        x += .225
    kubus((40, 24, .4), (0, 6, -.2), kayu('meja lada', '#a37248', '#6c472d', .5, 'X', .45, .25), .05); _ruang_tua('#8a6f5a', '#6f4526', jendela=-4.4); langit([(-1, '#4a4458'), (0, '#cdbfae'), (1, '#f2ead8')], .60); lampu((-5.5, -5, 6.5), 820, 3, '#fff0d4', (0, 0, 1)); lampu((5, -6, 6), 430, 4, '#ffe2b8', (.6, 0, 1)); kamera((C.x + 1.05, -11.2, 3.75), (C.x + 1.05, 0, 1.62), 45); return dict(terang=.2)
