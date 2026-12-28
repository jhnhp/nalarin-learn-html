"""Gambar untuk Matematika 3 Kelas 7, Rasio dan Perbandingan. Awalan rs7s_ untuk pembuka dan cerita, rs7_ untuk benda alat.
Di seluruh bab: biru = besaran pertama, jingga = besaran kedua, hijau = hasilnya."""
from math import exp
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import kapsul, profil, cakram, mobil
from adegan_sampul8 import _siang, _padang, _pepohonan, _meja, _angka
from adegan_gelombang8 import _cerah, _meja_tua, _terang, _pelat
from adegan_campuran8 import _acak, _butiran, _gundukan, _gelas, _kotak_sel, _selubung, _uap
from adegan_tekanan8 import _boneka, _tegak, _awan, _pot, _paving, _nn, _bata
from adegan_kesebangunan import lempeng, lingkar
from adegan_tatasurya7 import _kelapa, _laut7
from adegan_ekologi7 import _batu
from adegan_rasional7 import _kaus
from kit_sma import lebur
from fauna import komodo

V = Vector
BIRU, JINGGA, HIJAU, TINTA = '#2f62d9', '#ee8a24', '#23946a', '#17223c'
def _tulis(isi, u, x, y, z=0, w=TINTA, a=0): return _angka(isi, u, (x, y, z), w, (0, 0, a))   # tulisan rebah di meja

# ---------- pembuka 1 sampai 5 ----------
def _gelas_kecil(x, y, jenis, r=.42, h=1.02, isi=.80, z=0, b=0):
    """Gelas takar kecil berisi sirup, air, beras, atau kosong."""
    tanpa_bayang(wadah(r, h, .045, kaca('kaca gelas kecil', '#f4fbff', 0, 1.45), (x, y, z), dasar=.09, bulat=.06))
    if jenis == 'sirup': silinder(r - .055, isi, (x, y, z + .10), mat('sirup merah', '#d92a2f', .12, lapis=.9, sss=.15, pijar=.10), .02)
    if jenis == 'air': silinder(r - .055, isi, (x, y, z + .10), mat('air gelas', '#8ecbf0', .08, lapis=1, sss=.2, pijar=.12), .02)
    if jenis == 'beras':
        a = _acak(int(x * 97 + b) % 999); silinder(r - .075, isi - .04, (x, y, z + .10), mat('inti beras', '#fff6e2', .9, pijar=.35), .02); T = []
        for _ in range(520):
            q, d = a.uniform(0, 6.283), (r - .085) * a.random() ** .5; T.append((x + d * cos(q), y + d * sin(q), z + .10 + isi - .05 + .05 * (1 - (d / r) ** 2) + a.uniform(-.02, .02), .026))
        for _ in range(900): q = a.uniform(0, 6.283); T.append((x + (r - .070) * cos(q), y + (r - .070) * sin(q), z + .12 + a.uniform(0, isi - .06), .024))
        _butiran(T, mat('butir beras', '#fffaf0', .6, pijar=.42), 'beras', 1, (1.7, .8, .8))
def _kendi(x, y, s=1, huruf=None, putar=0):
    """Kendi kaca kosong bergagang, tingginya 4,1 s; huruf = tanda bulat di perutnya."""
    g = kaca('kaca kendi', '#f2fafd', 0, 1.46); P = [(0, 0), (1.12, 0), (1.30, .10), (1.42, .75), (1.40, 1.55), (1.16, 2.45), (.92, 3.05), (.88, 3.45), (1.00, 3.95), (1.06, 4.08)]
    H = [P[0], P[1]]
    for a, b in zip(P[1:], P[2:]): H += [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (.5, 1)]
    with Kumpul() as k:
        tanpa_bayang(_selubung(H, .07, g)); bubut([(.99, 4.02), (1.09, 4.04), (1.10, 4.13), (.99, 4.13)], mat('bibir kendi', '#dff0f7', .1, lapis=1, alfa=.85)); silinder(1.24, .10, (0, 0, .03), mat('dasar kendi', '#cfe6f0', .1, lapis=1, alfa=.55), .04)
        tanpa_bayang(pipa([(.96, 0, 3.55), (1.65, 0, 3.62), (2.12, 0, 2.95), (2.02, 0, 2.05), (1.36, 0, 1.55)], .13, mat('gagang kendi', '#cbe6f1', .06, lapis=1, alfa=.85)))
        if huruf: silinder(.62, .05, (0, -1.40, 1.32), mat('tanda kendi' + huruf[0], huruf[1], .45, lapis=.4), .02, (pi / 2, 0, 0)); _angka(huruf[0], .80, (0, -1.46, 1.32), '#ffffff')
    return induk(k.isi, (x, y, 0), (0, 0, putar), s)
def rs7s_sirup():
    """Dua resep sirup di meja teras. Kendi A: 1 gelas sirup dan 2 gelas air. Kendi B: 3 gelas sirup dan 4 gelas air. Kendinya masih kosong."""
    _kendi(-4.15, 1.15, 1.0, ('A', BIRU), .15); _kendi(2.75, 1.15, 1.0, ('B', JINGGA), .15)
    [_gelas_kecil(-5.35 + 1.12 * i, -1.55, j) for i, j in enumerate(('sirup', 'air', 'air'))]; [_gelas_kecil(-.35 + 1.04 * i, -1.55, j) for i, j in enumerate(('sirup',) * 3 + ('air',) * 4)]
    for x, l in ((-4.23, 3.75), (2.77, 7.55)): kubus((l, 1.5, .10), (x, -1.55, -.03), kayu('nampan sirup', '#f0d3a0', '#cfa468', .8, 'X', .5, .2), .05)
    # botol sirup, jeruk nipis, daun pandan
    m = mat('botol sirup', '#c41f2a', .10, lapis=1, sss=.1, pijar=.06); bubut([(0, 0), (.50, 0), (.56, .06), (.56, 1.75), (.42, 2.15), (.20, 2.50), (.18, 2.95), (0, 2.95)], m, (-.85, 1.85, 0)); silinder(.23, .32, (-.85, 1.85, 2.92), mat('tutup botol', '#f3c02e', .35, lapis=.5), .04); bubut([(.572, .45), (.572, 1.40)], mat('label botol', '#fff6df', .6), (-.85, 1.85, 0), -pi / 2 - 1.15, -pi / 2 + 1.15, 32, tutup=False); _angka('SIRUP', .27, (-.85, 1.26, .95), '#b01d26')
    [bola(.34, (x, y, .33), mat('jeruk nipis', '#8fc93f', .4, lapis=.4, benjol=.25, frek=26, jarak=.01), (1.06, 1, .96)) for x, y in ((6.15, .75), (6.75, .15), (.15, 2.35))]
    kubus((40, 10.4, .3), (0, .7, -.24), kayu('meja teras', '#c08a55', '#8b5b33', .55, 'X', .5, .25), .05); [kubus((40, .05, .02), (0, y, -.085), mat('celah meja', '#5e3a20', .9), 0) for y in (-2.6, .2, 3.0, 5.0)]
    kubus((160, 120, .2), (0, 66, -2.2), mat('halaman teras', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
    for i in range(9): bola(1.75 + .3 * sin(i * 2.1), (-15 + 3.7 * i, 13 + .8 * cos(i * 1.7), -.4), mat('semak%d' % (i % 2), ('#5f9a4a', '#74ad55')[i % 2], .9, benjol=1, frek=4, jarak=.2, ragam=.5, gelap='#3f7436'), (1.3, 1, 1), 40, goyang=.25)
    [pohon(x, y, -2.2, s_) for x, y, s_ in ((-13, 24, 2.4), (-4, 28, 2.6), (6.5, 25, 2.3), (15, 27, 2.6))]
    _cerah((.55, .50, -.70), 3.2); lampu((-6, -8, 7), 480, 5, '#fff0d8', (0, 0, 1)); kamera((.05, -12.9, 4.6), (.05, .1, 1.46), 31); return dict(terang=.08)

def _panci(x, y, s=1, w='#c9ced8', tutup=True):
    with Kumpul() as k:
        b = mat('panci' + w, w, .22, logam=1) if w == '#c9ced8' else mat('panci' + w, w, .25, lapis=.9); wadah(1.5, 1.75, .07, b, (0, 0, 0), dasar=.1, bulat=.22); bubut([(1.48, 1.70), (1.60, 1.72), (1.60, 1.80), (1.44, 1.80)], b); [pipa([(s_ * 1.46, -.30, 1.32), (s_ * 1.92, -.26, 1.36), (s_ * 1.92, .26, 1.36), (s_ * 1.46, .30, 1.32)], .085, mat('gagang panci', '#26262e', .5)) for s_ in (-1, 1)]
        if tutup: bubut([(1.52, 1.80), (1.50, 1.90), (1.05, 2.12), (.35, 2.24), (0, 2.25)], b, sudut=60); silinder(.09, .2, (0, 0, 2.2), b, .02); bola(.22, (0, 0, 2.46), mat('gagang panci', '#26262e', .5), (1, 1, .75))
    return induk(k.isi, (x, y, 0), (0, 0, .2), s)
def rs7s_nasi():
    """Dapur. Kiri: 2 gelas beras dan 3 gelas air di depan panci kecil. Kanan: 5 gelas beras di depan panci besar; gelas airnya belum ditakar."""
    _panci(-4.35, 1.25, .95); _panci(3.35, 1.35, 1.32, '#d9493a')
    [_gelas_kecil(-6.35 + 1.0 * i, -1.55, j, b=i) for i, j in enumerate(('beras', 'beras', 'air', 'air', 'air'))]; [_gelas_kecil(.05 + 1.0 * i, -1.55, 'beras', b=i) for i in range(5)]
    for x, l in ((-4.35, 5.35), (2.05, 5.35)): kubus((l, 1.42, .10), (x, -1.55, -.03), kayu('alas gelas', '#e9c48c', '#c1945a', .8, 'X', .5, .2), .05)
    # kendi air dengan tanda tanya
    with Kumpul() as g: silinder(1.0, 2.05, (0, 0, .10), mat('air kendi nasi', '#8ecbf0', .08, lapis=1, sss=.2, pijar=.08), .1); tanpa_bayang(wadah(1.10, 2.75, .06, kaca('kaca kendi nasi', '#f4fbff', 0, 1.45), (0, 0, 0), dasar=.1, bulat=.15)); tanpa_bayang(pipa([(1.05, 0, 2.3), (1.75, 0, 2.3), (1.80, 0, .95), (1.05, 0, .75)], .11, mat('gagang kendi', '#cbe6f1', .06, lapis=1, alfa=.85)))
    induk(g.isi, (6.05, -.75, 0), (0, 0, -.5), .72); silinder(.46, .05, (5.95, -1.62, .82), mat('tanda tanya', HIJAU, .45, lapis=.4), .02, (pi / 2, 0, 0)); _angka('?', .66, (5.95, -1.68, .82), '#ffffff')
    # karung beras, talenan, sendok sayur
    kr = mat('karung beras', '#e9dcc0', .95, benjol=.6, frek=34, jarak=.015); lebur([((-.85, 2.3, .95), (.25, 2.3, .95), .95, .95), ((-.85, 2.3, 1.7), (.25, 2.3, 1.7), .72, .72)], kr, .09); bubut([(0, 0), (.72, 0), (.80, .10), (.62, .16), (0, .30)], mat('butir beras atas', '#fff8ea', .8, benjol=.8, frek=60, jarak=.01), (-.3, 2.3, 2.28), sudut=0).scale = (1.35, 1, 1); _angka('BERAS', .42, (-.3, 1.30, 1.18), '#7d5a2f')
    kubus((40, 11, .3), (0, 1.9, -.24), mat('meja dapur nasi', '#f4ead6', .28, lapis=.5, ragam=.25, gelap='#e2d2b2', frek=6), .04)
    for i in range(21):
        for j in range(4): kubus((1.28, .1, 1.28), (-13.4 + 1.34 * i, 5.0, .52 + 1.34 * j), mat('keramik nasi%d' % ((i + j) % 2), ('#fbf6ea', '#9fd0c4')[(i + j) % 2], .22, lapis=.7), .04)
    kubus((60, .3, 12), (0, 5.2, 10.5), mat('dinding dapur nasi', '#f6d98f', .95), 0); br = mat('batang gantung', '#c9ced8', .2, logam=1); antara((-7.5, 4.6, 4.75), (7.5, 4.6, 4.75), .06, br)
    for x, l, j in ((-1.9, 1.5, 0), (-.7, 1.7, 1), (.5, 1.45, 2)): antara((x, 4.5, 4.7), (x, 4.5, 4.7 - l), .05, kayu('gagang sutil', '#b9783f', '#80502a', 1, 'Z')); (bola(.36, (x, 4.45, 4.5 - l), br, (1, .5, .8)) if j != 1 else kubus((.5, .06, .7), (x, 4.45, 4.45 - l), br, .05))
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-7, -6, 9), 1050, 3.5, '#fff0d8', (0, 0, .8)); lampu((8, -4, 6), 300, 5, '#dbe8ff', (0, 0, 1)); lampu((0, -12, 8), 260, 8, '#fff6e6', (0, 0, 1)); kamera((-.05, -13.0, 4.7), (-.05, .1, 1.55), 30.5); return dict(terang=.08)

def _ember(x, y, w, isi=None, s=1, z=0, b=1):
    """Ember plastik setinggi 1,5 s; isi: semen, pasir, kerikil, air, atau kosong."""
    with Kumpul() as k:
        m = mat('ember' + w, w, .4, lapis=.4); bubut([(0, 0), (.62, 0), (.66, .04), (.90, 1.42), (.96, 1.44), (.96, 1.52), (.86, 1.52), (.60, .08), (0, .08)], m, seg=64); bs = mat('kawat ember', '#aab1bd', .3, logam=1); [bola(.07, (s_ * .92, 0, 1.36), bs, seg=12) for s_ in (-1, 1)]; pipa([(.95 * cos(pi * i / 14), -.30 * sin(pi * i / 14), 1.36 - .10 * sin(pi * i / 14)) for i in range(15)], .028, bs); a = _acak(b * 7 + 3)
        if isi == 'kerikil':
            silinder(.80, .3, (0, 0, 1.02), mat('dasar kerikil', '#6d6f76', .95), .02)
            for i in range(62): q, d = a.uniform(0, 6.283), .74 * a.random() ** .5; bola(a.uniform(.11, .17), (d * cos(q), d * sin(q), 1.36 + .26 * (1 - (d / .8) ** 2) + a.uniform(-.03, .03)), mat('kerikil%d' % (i % 4), ('#8d9099', '#a7a9ae', '#777b85', '#b9b4a8')[i % 4], .9, benjol=.4, frek=8, jarak=.02), (1.15, .9, .8), 14, (0, 0, a.uniform(0, 3)), goyang=.25)
        elif isi in ('pasir', 'semen'): _gundukan(0, 0, 1.30, .83, .42, mat(isi + ' ember', *(('#dcb16b', .95) if isi == 'pasir' else ('#9da3ad', .95)), ragam=.35, gelap='#c0914a' if isi == 'pasir' else '#858b96', frek=5, benjol=.6, frek2=2, jarak=.02), .07, 7, 70)
        elif isi == 'air': silinder(.84, .02, (0, 0, 1.24), mat('air ember', '#8ecbf0', .05, lapis=1, benjol=.2, frek=4), 0)
    return induk(k.isi, (x, y, z), (0, 0, .3 * sin(b * 2.4)), s)
def _busa(T, b=1):
    a = _acak(b); P = []
    for x, y, z, r, n in T:
        for _ in range(n): d = V((a.gauss(0, .5), a.gauss(0, .5), a.gauss(0, .45))) * r; P.append((x + d.x, y + d.y, max(.02, z + d.z), a.uniform(.05, .15)))
    return _butiran(P, mat('busa sabun', '#ffffff', .25, lapis=.5, sss=.4, pijar=.18), 'busa', 2)
def rs7s_cuci_mobil():
    """Dua orang mencuci mobil tetangga. Yang berbaju jingga membilas dengan slang, yang berbaju biru menggosok sebentar. Amplop upahnya bertuliskan Rp80.000."""
    mobil(0, 0, '#17a398', 2.05)
    # penggosok berbaju biru di moncong kanan, penyiram berbaju jingga di kiri
    _tegak(4.75, -1.15, pi + .12, 1.42, ((1.35, .30, 1.05), (1.15, -.35, .75)), ((.18, -.30), (-.18, .30)), baju=BIRU, celana='#26386f', kulit='#c98d62'); kubus((.42, .55, .26), (3.62, -1.18, 2.40), mat('spons', '#ffd23c', .9, benjol=.8, frek=14, jarak=.03), .08, (0, .3, .2))
    _tegak(-5.35, -1.35, .16, 1.46, ((1.25, .10, 1.10), (.95, .45, .55)), ((.22, -.30), (-.20, .30)), baju=JINGGA, celana='#33415c', kulit='#a86f48', rambut='#17130f', kuncir=True)
    sl = mat('slang hijau', '#3f9a52', .45, lapis=.4); pipa([(-4.36, -1.36, 2.62), (-4.72, -1.62, 2.25), (-4.95, -2.0, 1.1), (-5.8, -2.3, .12), (-7.6, -1.4, .08), (-8.6, .8, .08), (-10, 1.2, .08)], .085, sl); antara((-4.44, -1.37, 2.58), (-3.98, -1.30, 2.70), .095, mat('nosel', '#d9493a', .4, lapis=.4), .06)
    a = _acak(8); T = []
    for i in range(520): t = a.random(); q = V((-3.96, -1.30, 2.70)).lerp(V((-1.55, -1.45, 2.35)), t); T.append((q.x, q.y + a.gauss(0, .10 + .32 * t), q.z + .42 * t - .62 * t * t + a.gauss(0, .06 + .30 * t), a.uniform(.012, .034)))
    _butiran(T, mat('butir air', '#d6f0ff', .05, lapis=1, pijar=.35, alfa=.85), 'air', 1)
    _busa([(2.35, -1.55, 2.45, .55, 150), (1.0, -1.45, 3.45, .42, 90), (2.9, -1.75, 1.55, .42, 90), (3.4, -1.3, 1.95, .35, 80), (.1, -1.70, 1.75, .35, 60), (3.2, -2.3, .06, .85, 150), (1.4, -2.3, .06, .6, 80)], 4)
    _ember(6.05, -2.05, '#d9493a', 'air', .9, b=2); _busa([(6.05, -2.05, 1.20, .52, 130)], 6)
    # bangku dengan amplop upah
    k = kayu('bangku upah', '#c98d52', '#8f5c31', 1, 'X', .5, .2); kubus((1.9, 1.05, .12), (-1.35, -3.35, .72), k, .04); [antara((-1.35 + a_, -3.35 + b, 0), (-1.35 + a_ * .92, -3.35 + b * .92, .70), .07, k) for a_ in (-.75, .75) for b in (-.36, .36)]
    with Kumpul() as g: kubus((1.62, .05, 1.0), (0, 0, .5), mat('amplop', '#f6e6bd', .8), .03); jala('tutup amplop', [(-.80, -.032, 1.0), (.80, -.032, 1.0), (0, -.036, .56)], [(0, 1, 2)], mat('lipatan amplop', '#e8d199', .85), halus=False); _angka('Rp80.000', .30, (0, -.045, .27), TINTA)
    induk(g.isi, (-1.35, -3.42, .78), (-.22, 0, .04))
    # halaman rumah
    kubus((60, 9.5, .2), (0, -.2, -.1), _paving('paving cuci', '#cfc5b4', '#bdb19d', '#9b907d', 1.2), .02); kubus((60, .3, .34), (0, 4.6, .1), mat('tepi halaman', '#e6ddcb', .8), .04); _padang(z=-.12); rumah(-4.2, 14, 0, 11, 6, 4.6, '#f6e3b8', '#c25d3c'); rumah(10.5, 17, 0, 9, 6, 4.4, '#dfe9ee', '#4f7fa8')
    for i in range(8): bola(.95 + .15 * sin(i * 2), (-13.5 + 3.8 * i, 6.4, .55), mat('pagar semak%d' % (i % 2), ('#5f9a4a', '#74ad55')[i % 2], .9, benjol=1, frek=5, jarak=.15, ragam=.5, gelap='#3f7436'), (1.9, .9, .95), 36, goyang=.18)
    pohon(5.6, 9.5, 0, 1.7); pohon(-13, 12, 0, 1.9); _awan(1.5, 60, 15, 2.6, 2); _awan(-22, 64, 17, 2.4, 5); _cerah((.50, .55, -.70), 3.2); kamera((.25, -14.6, 4.7), (.25, 0, 1.80), 33); return dict(terang=.06)

def _molen(x, y, s=1):
    """Mesin pengaduk beton: drum jingga miring di atas rangka beroda."""
    with Kumpul() as k:
        b, d = mat('drum molen', '#ee8a24', .4, lapis=.5), mat('rangka molen', '#3b4a63', .5, lapis=.2)
        with Kumpul() as dr: bubut([(0, -1.45), (.75, -1.42), (1.25, -.75), (1.38, -.1), (1.34, .35), (.80, 1.30), (.78, 1.42), (.70, 1.42), (1.24, .34), (0, .30)], b, seg=80); bubut([(1.385, -.16), (1.47, -.14), (1.47, .04), (1.375, .06)], mat('gigi molen', '#2b3242', .5)); [kubus((.10, .06, .16), (1.50 * cos(2 * pi * i / 36), 1.50 * sin(2 * pi * i / 36), -.05), mat('gigi molen', '#2b3242', .5), .01, (0, 0, 2 * pi * i / 36)) for i in range(36)]; silinder(1.18, .3, (0, 0, .2), mat('adukan', '#8f959e', .7, benjol=.8, frek=5, jarak=.05), .05)
        induk(dr.isi, (0, 0, 2.35), (.38, .62, 0)); [antara((s_ * 1.72, 0, 2.3), (s_ * 1.35, -1.0, .1), .09, d) for s_ in (-1, 1)]; [antara((s_ * 1.72, 0, 2.3), (s_ * 1.35, 1.0, .1), .09, d) for s_ in (-1, 1)]; [antara((s_ * 1.35, -1.0, .35), (s_ * 1.35, 1.0, .35), .08, d) for s_ in (-1, 1)]; antara((-1.35, -1.0, .35), (1.35, -1.0, .35), .08, d); kubus((.75, .9, .95), (-1.95, .1, 1.35), mat('mesin molen', '#d9493a', .4, lapis=.4), .08); pipa([(1.98, .46 * cos(2 * pi * i / 24), 2.3 + .46 * sin(2 * pi * i / 24)) for i in range(24)], .05, d, siklik=True); [antara((1.98, -.46 * cos(pi * i / 3), 2.3 - .46 * sin(pi * i / 3)), (1.98, .46 * cos(pi * i / 3), 2.3 + .46 * sin(pi * i / 3)), .03, d) for i in range(3)]
        for s_ in (-1, 1): bubut([(.18, -.09), (.40, -.10), (.46, -.05), (.46, .05), (.40, .10), (.18, .09)], mat('ban molen', '#22252c', .8), (s_ * 1.52, -1.0, .46), rot=(0, pi / 2, 0)); silinder(.2, .2, (s_ * 1.42, -1.0, .46), mat('velg molen', '#e6e9ee', .4), .02, (0, pi / 2, 0))
    return induk(k.isi, (x, y, 0), (0, 0, -.25), s)
def rs7s_beton():
    """Halaman yang dicor. Satu ember semen, dua ember pasir, tiga ember kerikil berjajar di depan molen."""
    X = (-5.55, -3.05, -1.15, 1.35, 3.25, 5.15)
    for i, (x, j, w) in enumerate(zip(X, ('semen', 'pasir', 'pasir', 'kerikil', 'kerikil', 'kerikil'), (BIRU, JINGGA, JINGGA, HIJAU, HIJAU, HIJAU))): _ember(x, -1.55, w, j, 1.0, b=i + 1)
    pp = kayu('papan resep', '#d9a566', '#a9743f', .8, 'X', .5, .2)
    for x, l, t in ((-5.55, 1.7, 'semen'), (-2.10, 3.4, 'pasir'), (3.25, 5.3, 'kerikil')):
        with Kumpul() as g: kubus((l, .10, .62), (0, 0, .31), pp, .03); _angka(t, .36, (0, -.062, .32), '#3a2415')
        induk(g.isi, (x, -3.05, .0), (-.30, 0, 0))
    _molen(-.35, 2.55, 1.12); ps = mat('pasir timbunan', '#dcb16b', .95, ragam=.35, gelap='#c0914a', frek=3, benjol=.6, frek2=1, jarak=.03); _gundukan(-7.4, 4.0, -.05, 3.2, 2.0, ps, .06, 5, 110); a = _acak(3); T = []
    for _ in range(2600): q, d = a.uniform(0, 6.283), 3.1 * a.random() ** .5; T.append((7.2 + d * cos(q), 4.2 + d * sin(q), 1.75 * max(0, 1 - (d / 3.1) ** 1.3) + a.uniform(0, .06), a.uniform(.09, .17)))
    [_butiran(T[i::4], mat('kerikil timbunan%d' % i, w, .9), 'kerikil', 1, (1.2, .9, .8)) for i, w in enumerate(('#8d9099', '#a7a9ae', '#777b85', '#b9b4a8'))]
    # tukang dengan sekop di pasir, sak semen
    def helm(u): bubut([(.74 * u, .10 * u), (.74 * u, .2 * u), (.66 * u, .5 * u), (.42 * u, .74 * u), (0, .82 * u)], mat('helm proyek', '#ffd23c', .3, lapis=.8), (-.05 * u, 0, 0), sudut=0); bola(.98 * u, (.12 * u, 0, .13 * u), mat('helm proyek', '#ffd23c', .3, lapis=.8), (1, .86, .05))
    _tegak(-4.2, 2.6, 2.75, 1.42, ((1.10, .35, .35), (.75, -.45, 1.0)), ((.25, -.32), (-.25, .32)), baju='#2f8f8a', celana='#33415c', kulit='#a86f48', topi=helm); kg = kayu('gagang sekop', '#c98d52', '#8f5c31', 1, 'X'); antara((-4.75, 2.35, 2.55), (-6.2, 3.15, .95), .06, kg); kubus((.75, .5, .06), (-6.45, 3.3, .72), mat('daun sekop', '#8b93a1', .35, logam=1), .06, (.2, .75, -.5))
    for x, y, z, r in ((3.55, 2.9, .28, .1), (3.75, 2.8, .82, -.1), (5.0, 1.9, .28, .5)): kubus((1.9, 1.15, .52), (x, y, z), mat('sak semen', '#e8dcc3', .9, benjol=.25, frek=12), .16, (0, 0, r), seg=5); kubus((1.0, .02, .30), (x + .58 * sin(r), y - .59 * cos(r), z), mat('cap semen', BIRU, .7), 0, (0, 0, r))
    kubus((60, 14, .2), (0, 1.5, -.12), mat('tanah proyek', '#c7a57c', .95, ragam=.4, gelap='#a98558', frek=1.6, benjol=.4, frek2=.7), 0); _padang(z=-.22); rumah(-9.5, 17, 0, 10, 6, 4.6, '#f3e7d3', '#8d5a43'); bt = mat('dinding bata baru', '#c0603e', .92, benjol=.4, frek=8, ragam=.4, gelap='#9c4a2f'); [kubus((l, .4, h), (x, 11, h / 2), bt, .02) for x, l, h in ((6.0, 9, 2.8), (12.5, 5, 1.8))]; [kubus((.5, .5, 4.2), (x, 10.9, 2.1), mat('kolom beton', '#b8bcc4', .8), .03) for x in (1.6, 7.0, 11.5)]
    pohon(-15, 15, 0, 2.0); pohon(2.5, 20, 0, 2.3); _awan(-8, 60, 15, 2.6, 3); _awan(17, 64, 17, 2.4, 6); _cerah((.50, .52, -.70), 3.2); kamera((-.15, -14.2, 5.2), (-.15, 0, 1.62), 31.5); return dict(terang=.05)

def _bukit(x, y, z, r, t, w='#c3b45c', g='#94934a', b=1):
    """Bukit sabana berlekuk."""
    def f(i, j):
        a, q = 2 * pi * i, j; k = 1 + .22 * noise.noise(V((cos(a) * 1.4, sin(a) * 1.4, b * 3.1))); h = t * (cos(pi * min(1, q)) * .5 + .5) ** .85; return r * q * k * cos(a), r * q * k * sin(a), h * (1 + .30 * noise.noise(V((cos(a) * q * 2.4, sin(a) * q * 2.4, b)))) - .05
    return lembar(f, 160, 60, mat('sabana%d' % b, w, .95, ragam=.6, gelap=g, frek=1.1, benjol=.7, frek2=.35, jarak=.12), (x, y, z))
def _lontar(x, y, z, t=4.5, b=1):
    """Pohon lontar: batang lurus dan tajuk daun kipas yang bulat."""
    a = _acak(b); antara((x, y, z), (x + .1, y, z + t), .17, mat('batang lontar', '#8b7a63', .9, benjol=.6, frek=14), .12); m = [mat('daun lontar%d' % i, w, .7, ragam=.4) for i, w in enumerate(('#6f9a45', '#86ab52', '#5b8a3c'))]
    for i in range(22):
        q, e = a.uniform(0, 6.283), a.uniform(-.5, 1.35); D = V((cos(q) * cos(e), sin(q) * cos(e), sin(e))); O = V((x + .1, y, z + t)) + D * .62; S = D.cross(V((0, 0, 1))).normalized(); U = S.cross(D); lembar(lambda u, v: tuple(O + D * (.95 * v * cos((u - .5) * 2.3)) + S * (.95 * v * sin((u - .5) * 2.3)) + U * (.05 * cos(u * 40) * v - .12 * v * v)), 22, 4, m[i % 3])
def rs7s_komodo():
    """Dua komodo di padang sabana. Di laut di belakangnya tampak pulau besar dan pulau kecil."""
    with Kumpul() as g: komodo()
    induk(g.isi, (-2.3, -1.0, .02), (0, 0, -.30), 1.55)
    with Kumpul() as g: komodo()
    induk(g.isi, (9.0, 5.6, .06), (0, 0, -2.35), 1.0)
    lembar(lambda i, j: ((x := -26 + 52 * i), (y := -7 + 17 * j), .16 * _nn(x * .35, y * .35, 2) + .05 * _nn(x * 1.6, y * 1.6, 4) - 1.6 * max(0, j - .72) ** 1.4 * 3), 260, 120, mat('tanah sabana', '#c9b25f', .95, ragam=.55, gelap='#a48f45', frek=2.2, benjol=.5, frek2=.6, jarak=.03)); a = _acak(9); random.seed(11)
    [rumput(x0, x1, y0, y1, n, mat('rumput kering%d' % i, w, .85), t, z=-.05, lebar=.05) for i, (x0, x1, y0, y1, n, w, t) in enumerate(((-9, 9, 1.4, 6.5, 1500, '#d3be6a', (.25, .60)), (-9, 9, 1.0, 6.5, 1000, '#a9a250', (.2, .5)), (-8.5, -4.6, -3.6, 1, 520, '#d3be6a', (.3, .7)), (3.6, 8.5, -3.4, 1.4, 620, '#b8ab55', (.25, .6)), (-7, 7, -4.2, -2.9, 420, '#d3be6a', (.18, .42)))) ]
    [_batu(x, y, .12, r, '#a59b8b') for x, y, r in ((5.6, -1.7, .55), (6.5, -1.1, .32), (-6.6, 1.6, .5), (2.4, 1.9, .3))]; _lontar(-6.9, 5.2, -.1, 4.6, 1); _lontar(-5.3, 6.6, -.2, 5.4, 2); _lontar(10.0, 8.6, -.5, 5.4, 3)
    _laut7('#2f9fbd', 9, 260, -1.2, .05); _bukit(-19, 78, -1.2, 30, 12.5, '#b9b35a', '#8a8f47', 2); _bukit(4, 92, -1.2, 14, 7.5, '#aeb058', '#83904a', 5); _bukit(25, 60, -1.2, 7.2, 4.4, '#c3b45c', '#94934a', 8); [bubut([(0, .06), (r, .06), (r * 1.05, -.3)], mat('pasir pantai pulau', '#f0dcae', .9), (x, y, -1.2)) for x, y, r in ((25, 60, 7.9), (-19, 78, 31), (4, 92, 14.6))]
    _awan(-14, 150, 34, 5.0, 2); _awan(24, 160, 38, 5.6, 7); _cerah((.50, .55, -.68), 3.3); kamera((0, -13.6, 4.0), (0, 0, 1.95), 34); return dict(terang=.05)

# ---------- pembuka 6 sampai 9 ----------
def _angka_tujuh(isi, u, x, y, z, m, jarak=.72):
    """Angka tujuh ruas yang tegak menghadap kamera; ':' = titik dua."""
    R = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}; w, h, t = .42 * u, .84 * u, .10 * u; x -= (len(isi) - 1) * jarak * u / 2
    for i, c in enumerate(isi):
        X = x + i * jarak * u
        if c == ':': [kubus((t, .02, t), (X, y, z + s_ * .20 * u), m, .01) for s_ in (-1, 1)]; continue
        for k in R[c]: a, b, p, q = {'a': (0, h / 2, w, t), 'g': (0, 0, w, t), 'd': (0, -h / 2, w, t), 'f': (-w / 2, h / 4, t, h / 2), 'b': (w / 2, h / 4, t, h / 2), 'e': (-w / 2, -h / 4, t, h / 2), 'c': (w / 2, -h / 4, t, h / 2)}[k]; kubus((p, .02, q), (X + a, y, z + b), m, .01)
def _ikan_mas(x, y, z, s=1, rot=0):
    with Kumpul() as g:
        m, f = mat('ikan mas', '#f0762a', .3, lapis=.7, ragam=.25, gelap='#d9541c'), mat('sirip mas', '#ffb25e', .4, sss=.3, alfa=.9); bola(.5, (0, 0, 0), m, (1.15, .62, .82), 32); [lembar(lambda u, v, q=q: (-.45 - .75 * v, .10 * sin(v * 3) * q, q * (.05 + .55 * v * (.4 + .6 * u)) + .04), 6, 8, f, tebal=.02) for q in (-1, 1)]
        lembar(lambda u, v: (.18 - .55 * u - .12 * v, 0, .36 + .34 * v * sin(pi * min(1, .25 + .75 * u))), 8, 5, f, tebal=.02); [(bola(.10, (.40, s_ * .22, .10), mat('mata putih', '#ffffff', .2)), bola(.055, (.46, s_ * .27, .10), mat('mata', '#1c1512', .2))) for s_ in (-1, 1)]
    return induk(g.isi, (x, y, z), (0, 0, rot), s)
def rs7s_akuarium():
    """Akuarium kosong yang diisi lewat slang. Pada menit ke-2, tinggi airnya 6 cm menurut penggaris di kacanya. 1 cm = 0,2 satuan."""
    q = .2; L, D, H = 6.6, 2.6, 4.2; g = kaca('kaca akuarium', '#f2fbfd', 0, 1.45); X = -.75
    [tanpa_bayang(kubus(u, p, g, .01)) for u, p in (((L, .08, H), (X, -D / 2, H / 2)), ((L, .08, H), (X, D / 2, H / 2)), ((.08, D, H), (X - L / 2, 0, H / 2)), ((.08, D, H), (X + L / 2, 0, H / 2)))]; r = mat('rangka akuarium', '#26313f', .4, lapis=.4)
    for z in (.02, H): [kubus((L + .24, .16, .20), (X, s_ * D / 2, z), r, .04) for s_ in (-1, 1)]; [kubus((.16, D + .24, .20), (X + s_ * L / 2, 0, z), r, .04) for s_ in (-1, 1)]
    kubus((L - .1, D - .1, .06), (X, 0, .13), mat('alas akuarium', '#dfeaf0', .5), .01); z0 = .16; w = kubus((L - .12, D - .12, 6 * q), (X, 0, z0 + 3 * q), mat('air akuarium', '#5fb8e6', .04, lapis=1, alfa=.55, pijar=.10), .01); lembar(lambda i, j: (X + (i - .5) * (L - .12), (j - .5) * (D - .12), z0 + 6 * q + .008 + .035 * _nn(i * 9, j * 5, 3) * exp(-((i - .84) / .25) ** 2)), 80, 40, mat('muka air', '#a9dcf5', .04, lapis=1, alfa=.75, pijar=.15))
    kubus((L - .10, .012, .035), (X, -D / 2 + .035, z0 + 6 * q), mat('garis air', '#f2fbff', .3, pijar=.6), 0)
    # penggaris menempel di kaca depan
    px = X - 1.75; kubus((.95, .05, 20 * q + .24), (px, -D / 2 - .09, z0 + 10 * q), mat('penggaris kaca', '#ffd84a', .4, lapis=.3, pijar=.12), .02); ht = mat('garis hitam', TINTA, .6)
    for i in range(21): l = .44 if i % 5 == 0 else .22; kubus((l, .012, .026 if i % 5 else .04), (px - .475 + l / 2, -D / 2 - .12, z0 + i * q), ht, 0); (i % 5 == 0) and _angka(str(i), .34, (px + .24, -D / 2 - .125, z0 + i * q + (.10 if i == 0 else -.10 if i == 20 else 0)), TINTA)
    # slang dan curahan air
    sl = mat('slang biru', '#2f7fd6', .4, lapis=.5); a = X + 2.35; pipa([(a, .1, 3.75), (a, .1, 4.55), (a + .75, .1, 4.95), (a + 1.65, .1, 4.4), (a + 1.9, .3, 2.2), (a + 1.9, .8, .4), (a + 3.2, 1.6, .12), (a + 7, 2.0, .12)], .15, sl); wadah(.19, .3, .05, mat('mulut slang', '#d9dee6', .25, logam=1), (a, .1, 3.62)); pipa([(a, .1, 3.7), (a + .02, .1, 2.6), (a, .1, z0 + 6 * q)], .10, mat('curahan air', '#bfe6fa', .04, lapis=1, alfa=.8, pijar=.2)); T = []; b = _acak(4)
    for _ in range(170): e, d = b.uniform(0, 6.283), abs(b.gauss(0, .32)); T.append((a + d * cos(e), .1 + d * .7 * sin(e), z0 + 6 * q + abs(b.gauss(0, .13)), b.uniform(.02, .055)))
    _butiran(T, mat('percik', '#e6f6ff', .05, lapis=1, pijar=.25), 'percik', 2)
    # penghitung waktu dan ikan yang menunggu
    kubus((1.75, .55, 1.05), (4.35, -1.35, .54), mat('badan pewaktu', '#ffffff', .35, lapis=.6), .12, (0, 0, -.12)); kubus((1.42, .04, .62), (4.31, -1.635, .62), mat('layar pewaktu', '#142430', .2, lapis=1), .04, (0, 0, -.12))
    with Kumpul() as t_: _angka_tujuh('02:00', .52, 0, 0, 0, mat('ruas pewaktu', '#7dffb0', .3, pijar=2.2), .54)
    induk(t_.isi, (4.31, -1.665, .62), (0, 0, -.12)); silinder(.16, .10, (4.8, -1.35, 1.06), mat('tombol pewaktu', '#d9493a', .4, lapis=.5), .03)
    x, y = -6.05, -.55; P = [(.0, .02), (.62, .02), (.95, .35), (1.12, .85), (1.05, 1.35), (.78, 1.70)]; tanpa_bayang(_selubung(P, .05, kaca('kaca mangkuk ikan', '#f2fbfd', 0, 1.45), (x, y, 0))); bubut([(0, .08), (.58, .08), (.90, .38), (1.05, .85), (1.0, 1.25), (0, 1.25)], mat('air mangkuk', '#7cc6ec', .05, lapis=1, alfa=.16, pijar=.05), (x, y, 0)); _ikan_mas(x + .05, y - .35, .82, 1.0, .25)
    kubus((40, 9.6, .4), (0, 0, -.22), kayu('lemari akuarium', '#c98d52', '#8f5c31', .6, 'X', .4, .3), .06); kubus((40, .3, 26), (0, 5.0, 9), mat('dinding akuarium', '#f2c98f', .95), 0)
    kubus((4.4, .16, 3.4), (4.7, 4.75, 4.2), kayu('kusen akuarium', '#fdf6e6', '#e8dcc0', 1, 'X'), .04); kubus((4.0, .18, 3.0), (4.7, 4.72, 4.2), mat('langit jendela', '#bfe4fa', .5, pijar=1.0), .02); [kubus(u, (4.7, 4.60, 4.2), kayu('kusen akuarium', '#fdf6e6', '#e8dcc0', 1, 'X'), .02) for u in ((.12, .1, 3.0), (4.0, .1, .12))]; _pot(-6.6, 3.0, 0, .85, '#5fa3a0', 2)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-6, -8, 9), 1150, 4, '#fff0d8', (0, 0, 1.5)); lampu((8, -5, 6), 380, 5, '#dbe8ff', (0, 0, 1.5)); kamera((-.45, -13.4, 3.3), (-.45, 0, 2.10), 34); return dict(terang=.08)

def _kemah(x, y, s, w, rot=0):
    """Tenda segitiga dengan pintu terbuka menghadap kamera."""
    with Kumpul() as g:
        m, d = mat('kain tenda' + w, w, .8, benjol=.15, frek=6), mat('dalam tenda' + w, campur(w, '#1a1420', .55), .9); lembar(lambda i, j: (lambda q: ((q - .5) * 3.4, -1.9 + 3.8 * j, 2.35 * (1 - abs(2 * q - 1) ** 1.05) + .10 * sin(pi * j) * -1))(i), 60, 14, m, tebal=.05)
        jala('muka kiri', [(-1.70, -1.9, 0), (-.72, -1.9, 0), (0, -1.9, 2.32)], [(0, 1, 2)], m, halus=False); jala('muka kanan', [(1.70, -1.9, 0), (.72, -1.9, 0), (0, -1.9, 2.32)], [(0, 1, 2)], m, halus=False); jala('belakang', [(-1.70, 1.8, 0), (1.70, 1.8, 0), (0, 1.8, 2.32)], [(0, 1, 2)], d, halus=False); kubus((3.2, 3.6, .05), (0, 0, .03), d, 0)
        [jala('kelepak%d' % s_, [(s_ * .72, -1.93, 0), (s_ * 1.18, -2.25, 0), (s_ * .5, -2.05, 1.2), (0, -1.93, 2.32)], [(0, 1, 2, 3)], mat('kelepak' + w, campur(w, '#ffffff', .25), .8), halus=False) for s_ in (-1, 1)]; antara((0, -2.0, 0), (0, -2.0, 2.45), .045, mat('tiang tenda', '#e6dcc4', .5)); [antara((0, -2.0, 2.4), (s_ * 1.2, -3.3, 0), .015, mat('tali tenda', '#fdfbf4', .8)) for s_ in (-1, 1)]
    return induk(g.isi, (x, y, 0), (0, 0, rot), s)
def _duduk(x, y, hadap, w, s=1.12, k='#c98d62', **q):
    """Anak duduk di atas batang kayu menghadap `hadap`."""
    F, L, u = V((cos(hadap), sin(hadap), 0)), V((-sin(hadap), cos(hadap), 0)), .5 * s; P = V((x, y, .92)); antara(P - L * .75 - V((0, 0, .58)), P + L * .75 - V((0, 0, .58)), .32, kayu('batang duduk', '#9a6a40', '#6b4526', 1.2, 'X', .8, .05)); return _boneka(P, P + F * .06 + V((0, 0, 1.75 * u)), [P + F * 1.35 * u - L * .32 * u + V((0, 0, .62 * u)), P + F * 1.35 * u + L * .32 * u + V((0, 0, .62 * u))], [P + F * 1.35 * u - L * .30 * u - V((0, 0, .92)), P + F * 1.35 * u + L * .30 * u - V((0, 0, .92))], hadap, s=s, baju=w, kulit=k, lutut=[(F.x, F.y, .55), (F.x, F.y, .55)], **q)
def rs7s_kemah():
    """Senja di perkemahan. Enam anak mengelilingi api unggun, dengan sekarung beras di sampingnya."""
    A = (-14, 27, 66, 114, 153, 194); R = 3.05; W = ('#ee8a24', '#f3c02e', '#d9493a', '#2f8f8a', '#7a4fc4', '#2f62d9'); K = ('#a86f48', '#c98d62', '#dba77c', '#a86f48', '#c98d62', '#8a5a3a')
    for i, d in enumerate(A): a = rad(d); _duduk(R * cos(a) * 1.18, .2 + R * sin(a) * .78, a + pi, W[i], 1.12, K[i], celana=('#33415c', '#26386f')[i % 2], kuncir=i % 2 == 0, rambut=('#17130f', '#2a1d18')[i % 2])
    # api unggun, periuk di gantungan
    br = kayu('kayu bakar', '#8a5a38', '#4a2c1a', 1.3, 'X', .85, 0); [antara((.85 * cos(a), .1 + .85 * sin(a), .10), (-.1 * cos(a), .1 - .1 * sin(a), .46), .11, br) for a in [2 * pi * i / 7 for i in range(7)]]; [_batu(1.12 * cos(a), .1 + 1.0 * sin(a), .10, .22, '#8f8a84') for a in [2 * pi * i / 13 for i in range(13)]]
    for i, (r, h, w, k_) in enumerate(((.42, 1.25, '#ff7a1c', 7), (.29, 1.0, '#ffb52e', 11), (.16, .70, '#fff0b0', 16))): bubut([(0, 0), (r * .8, .10), (r, .30 * h), (r * .62, .62 * h), (0, h)], pijar('api kemah%d' % i, w, k_), (.05 * i - .05, .0 - .12 * i, .22), sudut=0).visible_shadow = False
    [bola(.20, (a_, .1 + b, .22), pijar('bara', '#ff5a1a', 5), (1, 1, .6), 16) for a_, b in ((.35, -.2), (-.32, -.1), (.1, .3))]; titik((0, -.35, 1.15), 330, '#ff9a3c', .35)
    ts = kayu('tiang periuk', '#8a5a38', '#5a3820', 1, 'Z', .8, 0); [antara((s_ * 1.42, .1 + b, 0), (s_ * 1.30, .1, 2.35), .065, ts) for s_ in (-1, 1) for b in (-.42, .42)]; antara((-1.55, .1, 2.30), (1.55, .1, 2.30), .06, ts); pr = mat('periuk kemah', '#3b414c', .4, logam=.7); bubut([(0, 1.28), (.42, 1.30), (.58, 1.48), (.60, 1.82), (.55, 1.90), (.50, 1.90), (.52, 1.5), (0, 1.42)], pr, (0, .1, 0)); silinder(.52, .02, (0, .1, 1.82), mat('nasi periuk', '#fff3d8', .8, benjol=.8, frek=30), 0); pipa([(-.57, .1, 1.86), (-.35, .1, 2.18), (0, .1, 2.27), (.35, .1, 2.18), (.57, .1, 1.86)], .025, pr); _uap(0, 0, 1.9, 1.5, 1.7, .5, 3)
    kr = mat('karung kemah', '#e4d3ac', .95, benjol=.5, frek=30, jarak=.015)
    with Kumpul() as g: lebur([((-.42, 0, .62), (.42, 0, .62), .62, .62), ((-.34, 0, 1.15), (.34, 0, 1.15), .50, .50)], kr, .07); bubut([(.34, 1.52), (.20, 1.66), (.36, 1.95), (0, 1.90)], kr, sudut=0); bubut([(.215, 1.62), (.25, 1.66), (.215, 1.70)], mat('tali karung', '#8f4a2a', .8)); _angka('BERAS', .36, (0, -.64, .82), '#7d4a1f')
    induk(g.isi, (4.25, -2.75, 0), (0, 0, -.2), .95)
    kubus((160, 60, .2), (0, 20, -.12), mat('rumput senja', '#5f7f4a', .95, ragam=.45, gelap='#46643a', frek=1.4, benjol=.4, frek2=.5), 0); [rumput(x0, x1, y0, y1, n, mat('helai senja', '#6f9450', .8), (.12, .30), lebar=.04) for x0, x1, y0, y1, n in ((-8, -4.6, -4, 1, 260), (4.6, 8, -4, 1, 220), (-8, 8, 4.2, 9, 700))]
    _kemah(-6.6, 6.4, 1.35, '#e0703a', .28); _kemah(6.9, 6.9, 1.35, '#3f78c8', -.30); _kemah(.2, 9.4, 1.25, '#e8b43a', 0)
    for x, y, t in ((-12, 13, 7.5), (-9.4, 16, 9), (-5.2, 18, 8), (4.4, 18, 8.6), (9.6, 15, 9), (12.6, 12.5, 7.4), (-15, 19, 9), (15, 19, 9)): cemara(x, y, 0, t, '#4a7a5e')
    for x, y, r, t, w in ((-30, 95, 26, 13, '#8086b8'), (12, 110, 34, 19, '#6f77ae'), (46, 90, 24, 11, '#8086b8')): bubut([(r, 0), (r * .55, t * .42), (r * .22, t * .80), (0, t)], mat('gunung senja' + w, w, 1, ragam=.2, gelap=campur(w, '#30355c', .4)), (x, y, -1), sudut=0, seg=40)
    langit([(-1, '#6a7080'), (0, '#ffd3a0'), (.12, '#f7a888'), (.36, '#a592cf'), (1, '#4a5cae')], 1.15); matahari((.55, .62, -.42), 1.9, '#ffc79a', 3); lampu((-5, -10, 7), 760, 6, '#ffe0bd', (0, 1, 1)); lampu((6, -4, 9), 420, 8, '#c9d4ff', (0, 8, 2)); r_ = _acak(12); [bola(.13, (r_.uniform(-60, 60), 150, r_.uniform(38, 66)), pijar('bintang', '#fff6da', 6), seg=8) for _ in range(34)]; kamera((.1, -12.8, 4.5), (.1, .6, 1.85), 34); return dict(terang=.25)

def rs7s_jemuran():
    """Lima kaus basah berjajar di tali jemuran halaman belakang. Di keranjang masih ada lima kaus lagi."""
    W = ('#ee8a24', '#2f62d9', '#f7f2e6', '#37a06b', '#d9493a'); z = 4.35; T = lambda x: z - .22 * (1 - (x / 7.4) ** 2)
    pipa([(x, .4, T(x)) for x in [-7.4 + 14.8 * i / 20 for i in range(21)]], .035, mat('tali jemuran', '#fdfbf4', .7)); tk = kayu('tiang jemuran', '#c98d52', '#8f5c31', 1, 'Z', .6, .1)
    for s_ in (-1, 1): antara((s_ * 7.4, .4, -.1), (s_ * 7.4, .4, 4.95), .12, tk); antara((s_ * 7.4, -.55, 4.55), (s_ * 7.4, 1.35, 4.55), .09, tk)
    for i, w in enumerate(W):
        x = -4.9 + 2.45 * i
        with Kumpul() as g: _kaus(w, 1.0, ('#ffffff', '#f3c02e', '#2f62d9', '#fdf3c8', '#ffffff')[i])
        induk(g.isi, (x, .4, T(x) - .10), (0, .02 * (-1) ** i, .10 * sin(i * 2.2)), 1.02); a = _acak(i + 2)
        [bola(.045, (x + a.uniform(-.7, .7), .22, a.uniform(.2, 1.5)), mat('tetes jemuran', '#bfe6fa', .05, lapis=1, pijar=.2), (1, 1, 1.35), 12) for _ in range(4)]
    # keranjang rotan berisi kaus basah
    rt = mat('rotan', '#d9a860', .75, benjol=.5, frek=24, ragam=.35, gelap='#a97a3c', frek2=8); x0, y0 = 3.9, -2.5
    for j in range(9): r = 1.0 + .035 * j; pipa([(x0 + (r + .035 * (-1) ** (i + j)) * 1.28 * cos(2 * pi * i / 40), y0 + (r + .035 * (-1) ** (i + j)) * sin(2 * pi * i / 40), .10 + .115 * j) for i in range(40)], .065, rt, siklik=True)
    silinder(1.0, .08, (x0, y0, .04), rt, .02).scale = (1.28, 1, 1); pipa([(x0 + 1.34 * 1.28 * cos(2 * pi * i / 40), y0 + 1.34 * sin(2 * pi * i / 40), 1.14) for i in range(40)], .10, rt, siklik=True)
    for i, (a_, b, c, w) in enumerate(((-.62, .1, 1.02, '#7a4fc4'), (.55, .2, 1.05, '#f3c02e'), (.0, -.35, 1.12, '#2f8f8a'), (.1, .45, 1.22, '#e2725b'), (-.2, .05, 1.38, '#8fc1e3'))): bola(.62, (x0 + a_, y0 + b, c), mat('kaus gulung' + w, w, .85, benjol=1.0, frek=5, jarak=.10), (1.05, .8, .50), 40, (.1 * i, 0, i), goyang=.22, frek=2.2)
    # jam meja di bangku
    k = kayu('bangku jemuran', '#d9a566', '#a9743f', 1, 'X', .5, .2); kubus((2.3, 1.1, .14), (-4.6, -2.65, .50), k, .04); [antara((-4.6 + a_, -2.65 + b, 0), (-4.6 + a_ * .9, -2.65 + b * .9, .46), .08, k) for a_ in (-.9, .9) for b in (-.40, .40)]
    x, y, zc = -4.6, -2.7, 1.36; jm = mat('badan jam jemuran', '#d9493a', .35, lapis=.7); silinder(.78, .34, (x, y + .17, zc), jm, .08, (pi / 2, 0, 0)); silinder(.66, .02, (x, y - .175, zc), mat('muka jam', '#fdfaf1', .6), .005, (pi / 2, 0, 0)); h = mat('jarum', '#22262f', .5); Q = lambda s_, d: (x + s_ * sin(d), y - .20, zc + s_ * cos(d)); [antara(Q(.52 if i % 3 else .47, pi * i / 6), Q(.60, pi * i / 6), .014 if i % 3 else .024, h, tumpul=.001) for i in range(12)]; antara(Q(0, 0), Q(.33, 9 * pi / 6), .032, h); antara(Q(0, 0), Q(.50, 0), .022, h); bola(.05, Q(0, 0), h, seg=16); [bola(.24, (x + s_ * .45, y + .1, zc + .82), jm, (1, .8, .75)) for s_ in (-1, 1)]; [antara((x + s_ * .42, y, zc - .62), (x + s_ * .56, y, zc - .80), .06, jm) for s_ in (-1, 1)]
    # halaman
    kubus((160, 120, .2), (0, 50, -.12), mat('halaman jemuran', '#86b95c', .95, ragam=.45, gelap='#689a48', frek=1.1, benjol=.4, frek2=.5), 0); [rumput(x0, x1, y0, y1, n, mat('helai halaman', '#79ad50', .8), (.10, .26), lebar=.035) for x0, x1, y0, y1, n in ((-8.5, 8.5, -4.6, 5, 2600),)]; pg = mat('pagar halaman', '#fdfaf0', .6, lapis=.2)
    for i in range(34): x = -14.5 + .88 * i; profil([(x - .33, 0), (x + .33, 0), (x + .33, 1.75), (x, 2.1), (x - .33, 1.75)], .10, pg, 7.0, .02)
    [kubus((32, .08, .22), (0, 7.1, z_), pg, .02) for z_ in (.55, 1.45)]; rumah(-9.8, 17, 0, 9, 6, 4.4, '#f6e3b8', '#c25d3c'); pohon(9.2, 11.5, 0, 2.2); pohon(2.2, 16, 0, 2.2); pohon(-2.6, 13, 0, 1.6); _awan(5, 60, 21, 2.6, 3); _awan(-17, 64, 25, 2.4, 6)
    _cerah((.50, .55, -.72), 3.4); kamera((.0, -14.8, 4.4), (0, 0, 2.28), 35); return dict(terang=.05)

def _tinggi_pulau(x, y):
    """Ketinggian peta rekaan (cm di kertas); lebih dari nol berarti daratan."""
    h = -.42
    for a, b, r, s_, t in ((-2.55, .75, 1.45, 1.05, 1.30), (-1.25, .15, 1.25, .80, 1.10), (-3.35, -.35, .80, .75, .95), (2.35, -.10, 1.30, 1.15, 1.35), (3.25, .95, .95, .75, 1.05), (1.65, -1.15, .70, .55, .85), (.45, 1.75, .42, .30, .80), (.10, -1.75, .36, .30, .75), (-.60, 2.05, .25, .20, .68), (3.9, -1.65, .40, .30, .75)): h += t * exp(-((x - a) / r) ** 2 - ((y - b) / s_) ** 2)
    return h + .20 * _nn(x * 1.5, y * 1.5, 3) + (.10 * _nn(x * 4, y * 4, 5) + .05 * _nn(x * 9, y * 9, 8)) * (1 if h < .3 else 1.7)
def _peta_timbul(L, B, m_z=.16, nx=420, ny=280, warna_laut='#7cc7e2', dasar=0):
    """Lembar peta berelief: laut, pantai, dataran, dan gunung diwarnai menurut ketinggiannya. Ukuran L x B satuan; dasar = letak muka lautnya."""
    A = .05 * L / 10; Z = m_z * L / 10 * .86; k = A / (A + Z); K = lambda q: k + (1 - k) * q
    m = lapisan('peta relief', [(0, warna_laut), (k * .80, campur(warna_laut, '#ffffff', .10)), (k * .97, campur(warna_laut, '#ffffff', .50)), (K(.02), '#f2e2b0'), (K(.09), '#b5d683'), (K(.38), '#7fb45a'), (K(.62), '#c8b065'), (K(.84), '#a97f4e'), (1, '#f7f2ea')], dasar - A, dasar + Z, 0, .5, .85, .18); return lembar(lambda i, j: ((x := (i - .5) * L), (y := (j - .5) * B), max(0, min(1.0, .60 * _tinggi_pulau(x * 10 / L, y * 10 / L))) * m_z * (L / 10) + (0 if _tinggi_pulau(x * 10 / L, y * 10 / L) > 0 else max(-.042, _tinggi_pulau(x * 10 / L, y * 10 / L) * .10))), nx, ny, m)
def rs7s_peta():
    """Peta rekaan di meja. Penggaris menunjukkan jarak dua kota di peta itu 3 cm. Skalanya 1 : 2.000.000. 1 cm = 1,5 satuan."""
    q = 1.5; L, B = 11.6, 7.2; kubus((L + .5, B + .5, .06), (0, 0, .03), mat('kertas peta', '#f7ecd0', .85, benjol=.1, frek=12), .02); o = _peta_timbul(L, B, dasar=.11); o.location = (0, 0, .11); br = mat('bingkai peta', '#b8874a', .7); [kubus(u, p, br, .01) for u, p in (((L + .12, .07, .10), (0, B / 2, .09)), ((L + .12, .07, .10), (0, -B / 2, .09)), ((.07, B, .10), (L / 2, 0, .09)), ((.07, B, .10), (-L / 2, 0, .09)))]
    ax, ay = -2.25, -.55; bx = ax + 3 * q
    for x, w, h in ((ax, BIRU, 'A'), (bx, JINGGA, 'B')): m = mat('pin peta' + w, w, .3, lapis=.9); antara((x, ay, .15), (x + .05, ay + .10, .85), .035, mat('jarum pin', '#c9ced8', .2, logam=1)); bola(.27, (x + .07, ay + .13, 1.05), m, (1, 1, .95)); silinder(.14, .02, (x, ay, .16), mat('titik kota', '#ffffff', .5), .005); silinder(.09, .03, (x, ay, .165), m, .005)
    # penggaris bening
    y0 = ay - .78; pg = mat('penggaris peta', '#ffe27a', .15, lapis=.9, alfa=.82, pijar=.15); kubus((6.1 * q, 1.05, .07), (ax + 2.55 * q, y0, .30), pg, .02); ht = mat('garis hitam', TINTA, .6)
    for i in range(0, 52): l = .40 if i % 10 == 0 else .29 if i % 5 == 0 else .18; kubus((.026 if i % 10 else .042, l, .01), (ax + i * q / 10, y0 + .525 - l / 2, .345), ht, 0)
    for i in range(6): _tulis(str(i), .40, ax + i * q, y0 - .16, .35, '#d9322a')
    # keterangan skala, mawar angin, benda di sekitar peta
    kubus((3.45, .62, .03), (-3.75, -3.02, .22), mat('kertas skala', '#fffaf0', .8), .01); _tulis('Skala 1 : 2.000.000', .335, -3.75, -3.02, .24, TINTA); mw = mat('mawar angin', '#8f4a2a', .7); [lempeng([(0, 0), (.13, .13), (0, .85 if i % 2 == 0 else .6), (-.13, .13)], .03, mat('mawar%d' % (i % 2), ('#8f4a2a', '#e6b36a')[i % 2], .7), (4.85, 2.30, .16), (0, 0, pi * i / 4)) for i in range(8)]; _tulis('U', .36, 4.85, 3.30, .17, '#8f4a2a')
    kj = kayu('meja peta', '#8a5a38', '#5a3a22', .5, 'X', .45, .25); kubus((40, 26, .4), (0, 3, -.21), kj, .05)
    with Kumpul() as g: silinder(1.0, .30, (0, 0, 0), mat('kuningan kompas', '#d9a441', .22, logam=1), .06); silinder(.86, .02, (0, 0, .295), mat('muka kompas', '#fdf8ea', .5), .005); [kubus((.03, .16, .01), (.72 * sin(pi * i / 8), .72 * cos(pi * i / 8), .318), ht, 0, (0, 0, -pi * i / 8)) for i in range(16)]; lempeng([(-.10, 0), (0, .62), (.10, 0)], .03, mat('jarum utara', '#d9322a', .4), (0, 0, .34)); lempeng([(-.10, 0), (0, -.62), (.10, 0)], .03, mat('jarum selatan', '#e6e9ee', .4), (0, 0, .34)); bola(.07, (0, 0, .37), mat('kuningan kompas', '#d9a441', .22, logam=1))
    induk(g.isi, (5.35, -3.05, .12), (0, 0, .5), .92)
    antara((-7.6, -2.3, .14), (-6.5, .9, .14), .12, mat('pensil peta', '#f3b62e', .4, lapis=.4), seg=6); antara((-6.5, .9, .14), (-6.37, 1.28, .14), .12, mat('kayu pensil', '#e8c896', .7), .02, 6); antara((-7.6, -2.3, .14), (-7.69, -2.56, .14), .125, mat('hapus pensil', '#e2725b', .7))
    for a in (0, 1): pipa([(7.2 + .95 * cos(t) * (1 + .05 * a), -2.4 + .75 * sin(t), .06 + .10 * a) for t in [2 * pi * i / 20 for i in range(20)]], .06, mat('tali peta', '#e8dcc0', .9), siklik=True)
    langit([(-1, '#a99a86'), (0, '#ffeedb'), (1, '#e6f0ff')], .55); lampu((-7, 3, 9), 1250, 3.0, '#ffedd0', (0, 0, 0)); lampu((7, -5, 8), 340, 5, '#dbe8ff', (0, 0, 0)); kamera((.05, -8.6, 9.6), (.05, -.12, 0), 32.5); return dict(terang=.06)

# ---------- cerita: 1/50 lingkaran ----------
def rs7s_cerita_sumur():
    """Syene, Mesir, tengah hari di pertengahan musim panas: cahaya Matahari jatuh lurus ke dasar sumur, dan bayangan orang ada tepat di bawah kakinya."""
    kubus((120, 90, .2), (0, 34, -.1), mat('pasir syene', '#e8cb90', .95, ragam=.35, gelap='#d1ad6c', frek=1.2, benjol=.35, frek2=.5), 0).name = 'pasir'
    b = mat('batu sumur', '#d6b27c', .9, benjol=.5, frek=7, ragam=.35, gelap='#b48a52', frek2=1.6); a = _acak(5)
    for j in range(3):
        for i in range(16): t = 2 * pi * (i + .5 * (j % 2)) / 16; kubus((.68, .62, .40), (1.62 * cos(t), -.6 + 1.62 * sin(t), .20 + .41 * j), mat('batu sumur%d' % ((i * 3 + j) % 3), ('#d6b27c', '#c9a269', '#e0c08e')[(i * 3 + j) % 3], .9, benjol=.5, frek=7, ragam=.3, gelap='#b48a52', frek2=1.6), .07, (0, 0, t + pi / 2 + a.uniform(-.03, .03)))
    silinder(1.36, .02, (0, -.6, .28), mat('air sumur', '#3f8fa8', .03, lapis=1, benjol=.05, frek=3), 0); silinder(.62, .006, (.02, -.62, .302), pijar('pantulan surya', '#fff3c4', 3.2), 0); bubut([(.62, .303), (1.0, .303)], mat('halo surya', '#ffe9a0', .4, pijar=.7, alfa=.45), (.02, -.62, 0))
    # orang yang menengok ke dalam sumur
    kl = '#a9693f'; _boneka((-2.62, .15, 1.36), (-2.38, .08, 2.34), [(-1.66, -.62, 1.46), (-1.58, .50, 1.46)], [(-2.75, -.22, 0), (-2.72, .50, 0)], -.18, -.18, .55, 1.12, kl, '#f6efdc', rambut='#17130f', kulit=kl, sepatu=kl); bubut([(0, 1.66), (.27, 1.64), (.33, 1.4), (.42, .72), (.38, .70)], mat('kain pinggang', '#f8f3e4', .9, benjol=.3, frek=12), (-2.64, .14, 0), seg=40)
    _tegak(3.55, .35, pi - .15, 1.14, ((.75, -.35, .75), (.10, .60, -.15)), baju='#f6efdc', celana='#f6efdc', kulit='#8a5a3a', rambut='#17130f', sepatu='#8a5a3a'); wadah(.34, .62, .05, mat('tempayan', '#b5623a', .8, benjol=.2), (2.35, -.75, 0), dasar=.06, bulat=.2)
    dg = mat('bata lumpur syene', '#cf9d62', .95, benjol=.5, frek=7, ragam=.35, gelap='#b58148', frek2=1.5)
    for x, y, l, t in ((-7.5, 9, 6, 3.6), (-1.0, 11, 5, 2.8), (6.8, 9.5, 6, 3.9)): kubus((l, 3, t), (x, y, t / 2), dg, .08); kubus((l + .3, 3.2, .3), (x, y, t), dg, .06); kubus((1.0, .2, 1.9), (x + .8, y - 1.52, .95), mat('pintu gelap', '#5a3d25', .9), .04); [kubus((.6, .2, .6), (x - 1.4 + .1 * k, y - 1.52, t - 1.1), mat('pintu gelap', '#5a3d25', .9), .04) for k in (0,)]
    _kelapa(-4.4, 7.4, 0, 5.4, .5, 1.1); _kelapa(3.0, 8.4, 0, 6.0, -.5, 1.15); _kelapa(10.8, 8, 0, 5.2, .6, 1.0); kubus((200, 16, .1), (0, 40, .02), mat('sungai nil', '#4f9fb8', .08, lapis=1, benjol=.2, frek=1.4), 0); [_bukit(x, 74, 0, r, t, '#dcb77a', '#c39a5e', i + 3) for i, (x, r, t) in enumerate(((-26, 22, 8), (12, 26, 9.5)))]
    langit([(-1, '#e0c08e'), (0, '#fff0cf'), (.16, '#bfe2f7'), (1, '#4a94de')], .62, ([(-1, '#d8bd8a'), (0, '#fdeecb'), (.12, '#a9d8f6'), (1, '#2f7fd6')], 1.0)); matahari((0, .001, -1), 4.0, '#fff2d0', .6); lampu((-4, -9, 5), 260, 6, '#ffe9c4', (0, 0, 1)); kamera((-.1, -8.8, 6.9), (0, .15, 1.02), 35); return dict(terang=.05)
def rs7s_cerita_tongkat():
    """Iskandariah pada saat yang sama: tongkat yang tegak lurus punya bayangan pendek. Eratosthenes mengukur sudutnya."""
    m = mat('lantai iskandariah', '#efe2c8', .4, lapis=.4, ragam=.25, gelap='#dcc8a2', frek=1.3); kubus((40, 14, .3), (0, 2.0, -.15), m, .02); [kubus((40, .03, .01), (0, -4.5 + 1.6 * i, .003), mat('nat lantai', '#c9b48c', .9), 0) for i in range(9)]; [kubus((.03, 14, .01), (-12 + 1.6 * i, 2, .003), mat('nat lantai', '#c9b48c', .9), 0) for i in range(16)]
    H = 3.6; antara((.55, -.75, 0), (.55, -.75, H), .085, kayu('tongkat gnomon', '#8a5230', '#5a3320', 1, 'Z', .5, .3), .07); silinder(.15, .10, (.55, -.75, 0), mat('alas gnomon', '#c9973c', .25, logam=1), .04); p = H * math.tan(rad(7.2))
    kubus((p, .11, .006), (.55 + p / 2, -.75, .006), mat('bayang gnomon', '#8d7a58', .95), 0); kubus((.05, .22, .012), (.55 + p, -.75, .02), mat('tanda bayang', '#d9322a', .5, pijar=.3), 0); antara((.55, -.75, H), (.55 + p, -.75, .01), .012, mat('benang ukur', '#d9322a', .6, pijar=.4))
    tg = '#f7f1e2'; _boneka((2.55, -.35, .62), (2.30, -.45, 1.72), [(1.30, -.95, .62), (1.55, -.05, .85)], [(1.75, -.98, .02), (2.95, .55, .02)], pi + .18, pi + .22, .42, 1.42, tg, tg, rambut='#d9d4c8', kulit='#c98d62', panjang=True, sepatu='#8a5a3a', lutut=[(-1, -.3, .7), (-.6, .2, -.6)], topi=lambda u: bola(.42 * u, (.30 * u, 0, -.50 * u), mat('janggut', '#e6e1d6', .85, benjol=.6, frek=9), (.62, .85, .95)))
    bubut([(0, 1.10), (.36, 1.06), (.54, .82), (.80, .38), (.98, .06), (.9, .02)], mat('jubah eratosthenes', tg, .9, benjol=.35, frek=7), (2.62, -.30, 0), seg=48).scale = (1.15, .9, 1); pipa([(2.05, -.95, 1.62), (2.35, -.98, 1.15), (2.85, -.88, .62)], .10, mat('selempang', '#2f6f9f', .85))
    # murid yang mencatat
    _tegak(-2.75, .55, -.35, 1.28, ((.95, -.25, .95), (.85, .40, .75)), baju='#c8553a', celana='#f1e4ca', kulit='#a86f48', rambut='#17130f', sepatu='#8a5a3a', panjang=False); u = .64; bubut([(.44 * u, 2.95 * u), (.52 * u, 2.6 * u), (.78 * u, 1.0 * u), (.86 * u, .5 * u), (.8 * u, .48 * u)], mat('tunik murid', '#c8553a', .9, benjol=.3, frek=12), (-2.75, .55, 0), seg=40); kubus((.62, .06, .82), (-2.02, .28, 2.12), kayu('papan lilin', '#c98d52', '#8a5a30', 1, 'X'), .02, (-.6, 0, -.35))
    mr = mat('marmer tiang', '#fbf5e8', .4, lapis=.35)
    for x in (-8.4, -5.6, 5.8, 8.6): bubut([(.62, 0), (.62, .18), (.48, .30), (.44, .36), (.38, 5.2), (.46, 5.35), (.60, 5.5), (0, 5.5)], mr, (x, 5.4, 0), seg=48); [kubus((.05, .05, 4.7), (x + .435 * cos(t), 5.4 + .435 * sin(t), 2.8), mat('alur tiang', '#dccfb4', .7), .01) for t in [pi + pi * i / 9 for i in range(10)]]; kubus((1.35, 1.35, .22), (x, 5.4, 5.6), mr, .03)
    [kubus((5.6, 1.5, .7), (x, 5.4, 6.05), mr, .04) for x in (-7.0, 7.2)]; _laut7('#2f93b8', 9, 240, -.6, .05)
    with Kumpul() as g: b = mat('mercusuar', '#f3e9d2', .8); kubus((4.2, 4.2, 5.2), (0, 0, 2.6), b, .05); bubut([(1.45, 5.2), (1.15, 8.2), (0, 8.2)], b, seg=8); bubut([(.7, 8.2), (.6, 9.8), (0, 9.8)], b); bubut([(.8, 9.8), (0, 10.7)], mat('atap mercusuar', '#b9763a', .6)); bola(.35, (0, -.5, 9.4), pijar('api mercusuar', '#ffcf6a', 4)); [kubus((.4, .1, .7), (x, -2.12, z), mat('jendela mercu', '#6b563c', .9), .02) for x in (-1.2, 0, 1.2) for z in (1.8, 3.6)]
    induk(g.isi, (-3.4, 58, -.8), (0, 0, .3), 1.12); bubut([(9, 0), (8.6, .5), (0, .7)], mat('pulau mercu', '#d9c08c', .95, benjol=.4, frek=2), (-3.4, 58, -.9)); _awan(13, 120, 24, 4.0, 4); _awan(-32, 130, 30, 4.4, 9); langit([(-1, '#d8c9a8'), (0, '#fff3d8'), (.14, '#bfe2f7'), (1, '#4a94de')], .7, ([(-1, '#d8c9a8'), (0, '#e6f4fd'), (.12, '#9fd2f8'), (1, '#2f7fd6')], 1.05)); matahari((math.tan(rad(7.2)), 0, -1), 3.8, '#fff0cf', .5); lampu((-6, -9, 6), 620, 5, '#ffe9c4', (0, 0, 1)); kamera((.15, -9.6, 3.9), (.15, .3, 1.62), 35); return dict(terang=.06)
def rs7s_cerita_iris():
    """Penampang Bumi di meja kerja yang dibagi 50 iris sama besar. Satu iris jingga: jarak Iskandariah ke Syene."""
    _meja_tua(); R = 2.75; n = 50
    with Kumpul() as g:
        for i in range(n):
            a0, a1 = 2 * pi * (i - .5) / n + pi / 2 - .5, 2 * pi * (i + .5) / n + pi / 2 - .5; j = i == 0; e = .42 if j else 0; am = (a0 + a1) / 2; w = '#ee8a24' if j else ('#3f86c4', '#5a9fd6')[i % 2]; P = [(0.02 * cos(am), .02 * sin(am))] + [(R * cos(a0 + (a1 - a0) * t / 4), R * sin(a0 + (a1 - a0) * t / 4)) for t in range(5)]
            lempeng(P, .34, mat('iris bumi' + w, w, .4, lapis=.4), (e * cos(am), e * sin(am), .17 + (.10 if j else 0)), tumpul=.012)
            if not j: K = [((R + .015) * cos(a0 + (a1 - a0) * t / 4), (R + .015) * sin(a0 + (a1 - a0) * t / 4)) for t in range(5)]; Q = [((R + .20) * cos(a0 + (a1 - a0) * t / 4), (R + .20) * sin(a0 + (a1 - a0) * t / 4)) for t in range(5)]; lempeng(K + Q[::-1], .36, mat('kulit bumi%d' % (int(i * .23 + .4) % 2), ('#4f9f56', '#2f6fae')[int(i * .23 + .4) % 2], .7, benjol=.4, frek=8), (0, 0, .17), tumpul=.02)
        silinder(.16, .10, (0, 0, .34), mat('pusat bumi', '#ffd23c', .3, lapis=.6, pijar=.3), .03)
    induk(g.isi, (-.15, .75, 2.02), (.72, 0, 0)); kd = kayu('kuda-kuda', '#8a5230', '#5a3320', 1, 'X'); kubus((4.4, .34, .30), (-.15, -1.55, .15), kd, .04); [antara((-.15 + s_ * 1.7, -1.35, .1), (-.15 + s_ * .9, 2.7, 3.6), .10, kd) for s_ in (-1, 1)]; [antara((-.15 + s_ * .9, 2.7, 3.6), (-.15 + s_ * 1.5, 4.2, 0), .10, kd) for s_ in (-1, 1)]
    kt = mat('papirus hitung', '#ecd9a4', .9, benjol=.4, frek=26, jarak=.01, ragam=.25, gelap='#d3b979'); kubus((2.6, 1.75, .02), (3.95, -2.05, .02), kt, .005, (0, 0, -.16)); [antara((3.95 - 1.3 * cos(.16) * s_ - .14, -2.05 + 1.3 * sin(.16) * s_ - .86, .10), (3.95 - 1.3 * cos(.16) * s_ + .14, -2.05 + 1.3 * sin(.16) * s_ + .86, .10), .09, kt) for s_ in (-1, 1)]
    _tulis('1 : 50', .52, 3.98, -1.72, .034, '#5a2a1c', -.16); _tulis('5.000 : ?', .44, 3.90, -2.38, .034, '#5a2a1c', -.16); antara((1.6, -2.95, .05), (2.45, -2.05, .32), .035, mat('buluh pena', '#8a6a34', .8))
    lebur([((-4.7, .9, .55), (-4.7, .9, .62), .55, .58), ((-4.7, .9, 1.1), (-4.7, .9, 1.2), .40, .36), ((-4.7, .9, 1.5), (-4.7, .9, 1.6), .22, .22)], mat('kendi tanah', '#b5623a', .75, benjol=.2, frek=12), .06); bubut([(.20, 1.62), (.34, 1.82), (.30, 1.86), (.16, 1.70)], mat('kendi tanah', '#b5623a', .75, benjol=.2, frek=12), (-4.7, .9, 0))
    for i, (x, y, w) in enumerate(((-4.4, -1.5, '#ecd9a4'), (-4.1, -1.95, '#e0c98c'))): antara((x - .9, y, .17), (x + .9, y + .25, .17), .17, mat('gulungan%d' % i, w, .9, benjol=.3, frek=20)); [bola(.12, (x + s_ * .95, y + .125 + s_ * .13, .17), mat('ujung gulungan', '#8f4a2a', .6), seg=20) for s_ in (-1, 1)]
    bubut([(0, 0), (.42, 0), (.18, .10), (.12, .55), (.42, .70), (.46, .80), (0, .74)], mat('pelita', '#b98a3e', .3, logam=1), (4.9, 1.9, 0)); bola(.13, (4.9, 1.8, .98), pijar('api pelita', '#ffcf6a', 14), (.8, .8, 1.7), 16); titik((4.9, 1.7, 1.15), 60, '#ffb765', .12)
    kubus((60, .3, 26), (0, 6.5, 9), mat('dinding kamar kuno', '#b98d5c', .95, benjol=.25, frek=5, ragam=.25, gelap='#9a7044'), 0); langit([(-1, '#a99a86'), (0, '#ffe9c8'), (1, '#dfeaf8')], .5); lampu((-6, -4, 9), 1050, 3.2, '#ffe9c4', (0, 0, 0)); lampu((6, -7, 7), 260, 5, '#dbe8ff', (0, 0, 0)); kamera((0, -10.4, 5.6), (0, .1, 1.62), 36); return dict(terang=.10)

# ---------- benda alat, 1 satuan = 10 satuan SVG ----------
def _atas(kuat=2.4): langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .6); matahari((.45, .45, -.9), kuat, '#fff3e0', 6)
def rs7_kendi():
    """Kendi kaca lurus 16 x 17 satuan. Isinya digambar kode di belakang gambar: x = -6,2 sampai 3,8 dan alasnya di z = -7,2, tingginya sampai 14."""
    X = -1.2; g = mat('kaca kendi alat', '#e8f6fc', .06, lapis=1, alfa=.06); r = mat('rangka kendi', '#bfe0ee', .12, lapis=1, alfa=.88); wadah(5.4, 14.9, .4, g, (X, 0, -7.9), dasar=.6, bulat=.5); bubut([(5.0, 6.9), (5.45, 6.8), (5.75, 7.1), (5.75, 7.5), (5.35, 7.7), (5.0, 7.55)], r, (X, 0, 0)); bubut([(0, -7.95), (5.1, -7.95), (5.45, -7.7), (5.45, -7.25), (0, -7.25)], r, (X, 0, 0)); pipa([(X + 5.3, 0, 4.9), (X + 7.6, 0, 5.1), (X + 8.6, 0, 2.6), (X + 8.4, 0, -1.4), (X + 7.0, 0, -3.6), (X + 5.3, 0, -3.5)], .46, r)
    [kubus((.4, .06, l), (X + a, -5.32, z), mat('kilau kendi', '#ffffff', .3, pijar=.9, alfa=.5), .03) for a, l, z in ((-3.7, 10.5, .4), (-2.9, 4.0, 3.2))]; _terang(2.4); kamera_datar(17, 0); return dict(tembus=True)
def rs7_gelas():
    """Empat gelas takar 5 x 6 satuan: sirup, air, beras, dan kosong."""
    X = _kotak_sel(4, 5); r = mat('rangka gelas takar', '#bfe0ee', .12, lapis=1, alfa=.88); a = _acak(3)
    for x, j in zip(X, ('sirup', 'air', 'beras', '')):
        wadah(1.95, 4.7, .16, mat('kaca gelas takar', '#e8f6fc', .06, lapis=1, alfa=.10), (x, 0, -2.5), dasar=.3, bulat=.2); bubut([(1.82, 2.10), (2.0, 2.08), (2.06, 2.2), (2.0, 2.32), (1.82, 2.28)], r, (x, 0, 0)); bubut([(0, -2.55), (1.8, -2.55), (1.98, -2.42), (1.98, -2.18), (0, -2.18)], r, (x, 0, 0))
        if j in ('sirup', 'air'): silinder(1.76, 3.55, (x, 0, -2.15), mat('isi ' + j, '#d92a2f' if j == 'sirup' else '#6fbdeb', .15, lapis=.8, pijar=.12), .08)
        if j == 'beras':
            silinder(1.66, 3.4, (x, 0, -2.15), mat('inti beras alat', '#fff3dc', .9, pijar=.3), .05); T = [(x + 1.68 * cos(q), 1.68 * sin(q), z, .135) for q, z in [(a.uniform(pi, 2 * pi), a.uniform(-2.1, 1.25)) for _ in range(620)]] + [(x + d * cos(q), d * sin(q), 1.30 + a.uniform(-.05, .12), .135) for q, d in [(a.uniform(0, 6.283), 1.65 * a.random() ** .5) for _ in range(240)]]; _butiran(T, mat('butir beras alat', '#fffaf0', .6, pijar=.30), 'beras', 1, (1.75, .75, .75))
        kubus((.16, .05, 3.0), (x - 1.25, -1.93, .1), mat('kilau gelas takar', '#ffffff', .3, pijar=.9, alfa=.55), .02)
    _terang(2.4); kamera_datar(20, 6); return dict(tembus=True)
def rs7_balok():
    """Tiga balok kayu 6 x 6 satuan: biru, jingga, hijau. Mukanya polos untuk ditulisi angka."""
    for x, a, b in zip(_kotak_sel(3, 6), ('#4b72ee', '#f39a3c', '#3bab7c'), ('#3557cf', '#d97a1c', '#23855c')): kubus((5.3, 5.3, 5.3), (x, 0, 0), kayu('balok' + a, a, b, .9, 'X', .4, .35), .42, seg=6)
    _terang(2.4); kamera_datar(18, 5); return dict(tembus=True)
def rs7_toples():
    """Toples kaca lebar 14 x 15 satuan untuk kelereng. Bagian dalamnya x = -5,6 sampai 5,6 dan alasnya di z = -6,4."""
    g = mat('kaca toples alat', '#e8f6fc', .06, lapis=1, alfa=.07); r = mat('rangka toples', '#bfe0ee', .12, lapis=1, alfa=.88); wadah(6.1, 12.2, .45, g, (0, 0, -7.1), dasar=.7, bulat=1.2); bubut([(5.5, 5.0), (6.2, 4.9), (6.6, 5.2), (6.6, 5.75), (6.15, 6.0), (5.5, 5.85)], r); bubut([(0, -7.15), (5.3, -7.15), (5.8, -6.9), (5.95, -6.45), (0, -6.45)], r); [kubus((.42, .06, l), (a, -6.0, z), mat('kilau toples', '#ffffff', .3, pijar=.9, alfa=.5), .03) for a, l, z in ((-4.4, 8.0, -.4), (-3.5, 3.0, 2.0))]; _terang(2.4); kamera_datar(15, 0); return dict(tembus=True)
def rs7_kelereng():
    """Dua kelereng kaca 3 x 3 satuan: biru dan jingga, berpilin di dalamnya."""
    for x, w, p in ((-1.5, '#2f7fe0', '#dff0ff'), (1.5, '#ee8a24', '#fff0d0')):
        bola(1.38, (x, 0, 0), mat('kelereng' + w, w, .08, lapis=1, pijar=.10), seg=64)
        for k in range(3): pipa([(x + 1.385 * cos(a * 1.3 + k * 2.1) * cos(b), -1.385 * abs(sin(a * 1.3 + k * 2.1)) * cos(b) - .0, 1.385 * sin(b)) for a, b in [(i / 14 * 2.4, -1.05 + 2.1 * i / 14) for i in range(15)]], .13, mat('pilin' + w, p, .1, lapis=1, pijar=.2), ujung=lambda t: sin(pi * t) ** .6 + .05)
        bola(.24, (x - .52, -1.18, .62), mat('kilau kelereng', '#ffffff', .1, pijar=1.4), (1.3, .5, 1), 20)
    _terang(2.6); kamera_datar(6, 0); return dict(tembus=True)
def _botol_sabun(s):
    """Botol sabun cuci piring berpompa pendek; labelnya kosong untuk ditulisi. Tinggi 7,2 s."""
    h, p = mat('sabun hijau', '#7cc53a', .12, lapis=1, sss=.2, pijar=.10), mat('tutup sabun', '#fdfaf2', .35, lapis=.6)
    with Kumpul() as g:
        P = [(0, -3.6), (1.45, -3.6), (1.72, -3.35), (1.75, .9), (1.55, 1.75), (.80, 2.35), (.55, 2.5), (0, 2.5)]; o = bubut(P, h, seg=80); o.scale = (1.15, .72, 1); bubut([(0, 2.45), (.72, 2.45), (.72, 3.0), (.40, 3.12), (.32, 3.6), (0, 3.62)], p); o = bubut([(1.765, -2.7), (1.785, -2.7), (1.785, .55), (1.765, .55)], mat('label sabun', '#fffdf4', .6), a0=-pi / 2 - 1.02, a1=-pi / 2 + 1.02, seg=40); o.scale = (1.15, .72, 1); bola(.42, (0, -1.32, 1.10), mat('jeruk label', '#ffe04a', .35, lapis=.5), (1, .16, .8), 32)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), s)
def rs7_botol():
    """Dua botol sabun cuci piring yang sebangun, masing-masing di kotak 9 x 14 satuan: kecil dan besar. Alasnya 0,5 satuan dari tepi bawah."""
    for x, s in ((-4.5, 1.42), (4.5, 1.78)): _botol_sabun(s).location = (x, 0, -6.5 + 3.6 * s)
    _terang(2.5); kamera_datar(18, 3); return dict(tembus=True)
def rs7_mobil():
    """Dua mobil mainan menghadap kanan, kotak 9 x 5 satuan: biru dan jingga. Rodanya 0,3 satuan dari tepi bawah."""
    for x, w in ((-4.5, BIRU), (4.5, JINGGA)):
        with Kumpul() as g: mobil(0, 0, w, 1)
        induk(g.isi, (x, 0, -2.2), (0, 0, 0), 2.15)
    _terang(2.6); kamera_datar(18, 0); return dict(tembus=True)
def rs7_akuarium():
    """Akuarium kaca 24 x 17 satuan. Airnya digambar kode di belakang gambar: x = -11 sampai 11, alasnya di z = -7,4, tingginya sampai 14. Mulut slangnya di x = 7, z = 7,4."""
    g = mat('kaca akuarium alat', '#dff1fb', .08, lapis=1, alfa=.08); r = mat('rangka akuarium alat', '#2b3a4d', .4, lapis=.5); kubus((22.4, 1.2, 14.6), (0, 0, -.2), g, .05); [kubus((23.4, 1.8, .7), (0, 0, z), r, .16) for z in (-7.85, 7.0)]; [kubus((.55, 1.8, 14.6), (s_ * 11.4, 0, -.3), r, .12) for s_ in (-1, 1)]; kubus((.42, .06, 9), (-9.6, -.72, .6), mat('kilau akuarium', '#ffffff', .3, pijar=.9, alfa=.45), .03)
    sl = mat('slang akuarium', '#2f7fd6', .4, lapis=.5); pipa([(7, 0, 6.6), (7, 0, 7.6), (7.6, 0, 8.05), (9.4, 0, 8.0), (12.6, 0, 7.9)], .55, sl); _terang(2.4); kamera_datar(24, 0); return dict(tembus=True)
def rs7_mangkuk():
    """Mangkuk nasi dilihat dari depan agak ke atas, 5 x 4 satuan: berisi nasi dan kosong."""
    a = _acak(2)
    for x, i in ((-2.5, 1), (2.5, 0)):
        k = mat('mangkuk biru', '#4b86d9', .25, lapis=.9); bubut([(0, -1.55), (.85, -1.55), (.95, -1.30), (1.75, -.55), (2.15, .45), (2.22, .50), (2.05, .52), (1.62, -.45), (.8, -1.05), (0, -1.1)], k, (x, 0, 0)); bubut([(1.955, .02), (2.10, .30)], mat('garis mangkuk', '#fffdf4', .4), (x, 0, 0), tutup=False)
        if i: _gundukan(x, 0, .20, 1.95, 1.20, mat('nasi alat', '#fffaf0', .8, sss=.2, pijar=.22, benjol=.5, frek=5), .05, 6, 80); _butiran([(x + d * cos(q), d * sin(q), .24 + 1.18 * max(0, 1 - (d / 1.95) ** 1.4) ** 1.15, .10) for q, d in [(a.uniform(0, 6.283), 1.8 * a.random() ** .5) for _ in range(330)]], mat('butir nasi alat', '#fffdf6', .6, pijar=.28), 'nasi', 1, (1.8, .8, .8))
    _terang(2.5); kamera_datar(10, 26, (0, 0, -.05)); return dict(tembus=True)
def _roda_gigi(n, w, m=.5, t=1.1, lubang=True):
    """Roda gigi bergigi n dengan modul m, rebah di bidang xy; satu giginya bertanda putih di sumbu +x."""
    r = n * m / 2; ra, rf = r + .92 * m, r - 1.05 * m; P = []
    for i in range(n):
        a = 2 * pi * i / n; q = 2 * pi / n
        for f, u in ((-.30, rf), (-.245, r), (-.125, ra), (.125, ra), (.245, r), (.30, rf)): P.append((u * cos(a + f * q), u * sin(a + f * q)))
    c = mat('gir' + w, w, .32, logam=.25, lapis=.6); L = [lingkar(0, 0, .30 * rf)]
    if n >= 16: L += [[(.62 * rf * cos(2 * pi * k / 5 + .63) + .185 * rf * cos(2 * pi * j / 28), .62 * rf * sin(2 * pi * k / 5 + .63) + .185 * rf * sin(2 * pi * j / 28)) for j in range(28)] for k in range(5)]
    lempeng(P, t, c, (0, 0, 0), lubang=L if lubang else (), tumpul=.05); bubut([(.16 * rf + .1, -.2), (.30 * rf + .16, -.2), (.30 * rf + .16, t * .5 + .28), (.16 * rf + .1, t * .5 + .28)], mat('poros gir' + w, campur(w, '#ffffff', .25), .3, logam=.3, lapis=.5)); silinder(.16 * rf + .12, t + .5, (0, 0, -.3), mat('baja gir', '#c9ced8', .22, logam=1), .04); silinder(.30, .06, (r - 1.25 * m - .32, 0, t / 2), mat('tanda gir', '#ffffff', .4, pijar=.4), .01)
def rs7_gir():
    """Lima roda gigi dari atas di kotak 19 x 19 satuan: biru 24 gigi, lalu jingga 8, 12, 16, dan 36 gigi. Jari-jarinya seperempat jumlah giginya; tanda putihnya di kanan."""
    for x, n, w in zip(_kotak_sel(5, 19), (24, 8, 12, 16, 36), (BIRU, JINGGA, JINGGA, JINGGA, JINGGA)):
        with Kumpul() as g: _roda_gigi(n, w)
        induk(g.isi, (x, 0, 0))
    _atas(2.5); kamera_datar(95, 89.9); return dict(tembus=True)
def _jeriken(x, y, z, s=1):
    with Kumpul() as g: m = mat('jeriken', '#d9322a', .4, lapis=.5); kubus((2.6, 1.3, 3.2), (0, 0, 1.6), m, .35, seg=5); kubus((1.5, .5, .35), (-.2, 0, 3.75), m, .12); [kubus((.35, .5, .7), (-.2 + a, 0, 3.4), m, .1) for a in (-.6, .6)]; silinder(.32, .5, (.95, 0, 3.15), mat('tutup jeriken', '#f3c02e', .4, lapis=.4), .06, (0, .5, 0)); [antara((-.8, -.66, .7), (.8, -.66, 2.5), .07, mat('lekuk jeriken', '#b3231d', .5)), antara((.8, -.66, .7), (-.8, -.66, 2.5), .07, mat('lekuk jeriken', '#b3231d', .5))]
    return induk(g.isi, (x, y, z), (0, 0, -.25), s)
def rs7_pilah():
    """Delapan gambar kecil, kotak 8 x 7 satuan: jeruk, mobil, kaus basah, kue ulang tahun, helm proyek dan sekop, jeriken bensin, keran dan ember, gendang."""
    X = _kotak_sel(8, 8); z = -2.75
    for a, b, c in ((-1.35, 0, 0), (1.35, 0, 0), (0, -.9, 0), (0, .35, 1.9)): bola(1.32, (X[0] + a, b, z + 1.32 + c), mat('jeruk pilah', '#f7941d', .45, benjol=.3, frek=14, jarak=.03, lapis=.35), (1, 1, .95), 40); silinder(.14, .12, (X[0] + a, b, z + 2.56 + c), mat('tangkai pilah', '#5f8f3a', .7), .02)
    with Kumpul() as g: mobil(0, 0, '#17a398', 1)
    induk(g.isi, (X[1], 0, z), (0, 0, 0), 1.78)
    with Kumpul() as g: _kaus('#d9493a', 1, '#ffffff')
    induk(g.isi, (X[2], 0, 2.35), (0, 0, 0), 1.72); antara((X[2] - 3.7, 0, 2.62), (X[2] + 3.7, 0, 2.62), .07, mat('tali pilah', '#8f6a44', .7)); [bola(.17, (X[2] + a, -.3, q), mat('tetes pilah', '#5fb8e6', .05, lapis=1, pijar=.15), (1, 1, 1.4), 16) for a, q in ((-.9, -2.35), (.2, -2.75), (1.0, -2.2))]
    k, cr = mat('kue pilah', '#f2b6c6', .6, lapis=.2), mat('krim pilah', '#fffaf0', .6); silinder(2.5, 1.7, (X[3], 0, z), k, .2); silinder(1.75, 1.35, (X[3], 0, z + 1.7), cr, .2); [bola(.30, (X[3] + 2.4 * cos(q), 2.4 * sin(q), z + 1.72), cr, seg=16) for q in [2 * pi * i / 18 for i in range(18)]]; [(antara((X[3] + a, b, z + 3.0), (X[3] + a, b, z + 4.1), .12, mat('lilin pilah%d' % i, w, .5)), bola(.19, (X[3] + a, b - .02, z + 4.42), pijar('api pilah', '#ffb52e', 5), (.8, .8, 1.6), 16)) for i, (a, b, w) in enumerate(((-.9, -.2, BIRU), (0, -.7, '#37a06b'), (.9, -.2, JINGGA)))]
    h = mat('helm pilah', '#ffd23c', .3, lapis=.8); bubut([(2.05, 0), (2.02, .5), (1.75, 1.35), (1.1, 1.95), (0, 2.15)], h, (X[4] - .55, 0, z + .28), sudut=0); bubut([(0, .05), (2.75, .0), (2.8, .12), (2.0, .34), (0, .34)], h, (X[4] - .55, -.2, z + .14)).scale = (1, 1.1, 1); [kubus((.4, 3.2, .3), (X[4] - .55 + a, 0, z + 2.2 - .28 * abs(a)), h, .12) for a in (-.75, 0, .75)]; kg = kayu('gagang pilah', '#c98d52', '#8f5c31', 1, 'Z'); antara((X[4] + 2.9, .9, z + 1.9), (X[4] + 2.55, .9, z + 5.6), .14, kg); antara((X[4] + 1.95, .9, z + 5.6), (X[4] + 3.15, .9, z + 5.7), .16, kg); lempeng([(-.85, 0), (-.8, -1.4), (0, -2.0), (.8, -1.4), (.85, 0)], .14, mat('daun sekop pilah', '#8b93a1', .35, logam=1), (X[4] + 2.95, .9, z + 2.0), (pi / 2, .09, 0))
    _jeriken(X[5], 0, z, 1.28); kn = mat('kuningan keran pilah', '#e0a63c', .2, logam=1); x = X[6]; pipa([(x - 3.2, 0, 2.0), (x - 1.2, 0, 2.0), (x - .1, 0, 2.0), (x + .05, 0, 1.7), (x + .05, 0, 1.0)], .42, kn, jenis='POLY'); silinder(.24, .75, (x - 1.4, 0, 2.3), kn, .04); kubus((1.9, .45, .36), (x - 1.4, 0, 3.1), mat('gagang keran pilah', BIRU, .35, lapis=.7), .15); antara((x + .05, 0, 1.0), (x + .05, 0, z + 1.6), .20, mat('air keran pilah', '#8ecbf0', .05, lapis=1, pijar=.15)); _ember(x + .1, 0, '#d9493a', 'air', 1.75, z)
    x = X[7]; kl = kayu('badan gendang', '#b5633a', '#7d3f22', 1, 'Z', .4, .5); bubut([(0, 0), (1.95, 0), (2.45, 1.7), (2.15, 3.5), (0, 3.5)], kl, (x, 0, z)); bubut([(2.18, 3.35), (2.28, 3.45), (2.24, 3.75), (0, 3.78)], mat('kulit gendang', '#f6ead0', .7), (x, 0, z)); [antara((x + 2.22 * cos(q), 2.22 * sin(q), z + 3.4), (x + 1.98 * cos(q + .17 * s_), 1.98 * sin(q + .17 * s_), z + .15), .055, mat('tali gendang', '#f6ead0', .7)) for q in [2 * pi * i / 16 for i in range(16)] for s_ in (-1, 1)]; [(antara(p, q, .11, kg), bola(.27, q, kg, seg=20)) for p, q in (((x - 2.9, -1.2, z + 5.7), (x - .35, -.6, z + 4.05)), ((x + 2.9, -1.0, z + 5.6), (x + .55, -.4, z + 4.05)))]
    _terang(2.6); kamera_datar(64, 14, (0, 0, .25)); return dict(tembus=True)
def rs7_bata():
    """Tiga bata dari depan, kotak 5 x 2,5 satuan: bata merah, bata jingga muda untuk pekerja tambahan, dan bata pucat yang belum terpasang."""
    for x, w, g in zip(_kotak_sel(3, 5), ('#c0603e', '#e8973f', '#d9d3c8'), ('#97452b', '#c07420', '#bdb6a8')): kubus((4.72, 2.2, 2.22), (x, 0, 0), mat('bata alat' + w, w, .92, benjol=.55, frek=2.6, jarak=.06, ragam=.45, gelap=g, frek2=.9), .16, seg=4)
    _terang(2.5); kamera_datar(15, 0); return dict(tembus=True)
def rs7_tukang():
    """Dua tukang berhelm dari depan, kotak 6 x 8 satuan: berbaju hijau tua dan berbaju jingga. Telapak kakinya 0,3 satuan dari tepi bawah."""
    for x, b, k in ((-3, '#2f8f8a', '#a86f48'), (3, '#e8973f', '#c98d62')):
        def helm(u): h = mat('helm tukang', '#ffd23c', .3, lapis=.8); bubut([(.75 * u, .10 * u), (.74 * u, .2 * u), (.66 * u, .5 * u), (.42 * u, .74 * u), (0, .82 * u)], h, (-.05 * u, 0, 0), sudut=0); bola(.98 * u, (.12 * u, 0, .13 * u), h, (1, .86, .05)); kapsul((-.5 * u, 0, .62 * u), (.45 * u, 0, .66 * u), .07 * u, h)
        with Kumpul() as g: _tegak(0, 0, -pi / 2 + .18, 2.45, ((.75, -.70, .55), (.15, .72, -.15)), baju=b, celana='#33415c', kulit=k, topi=helm)
        induk(g.isi, (x, 0, -3.65))
        antara((x - 1.25, -1.0, -.05), (x - 1.75, -1.15, -.75), .12, kayu('gagang cetok', '#b9783f', '#80502a', 1, 'Z')); lempeng([(-.42, 0), (0, -1.0), (.42, 0)], .08, mat('daun cetok', '#c9ced8', .25, logam=1), (x - 1.78, -1.2, -.75), (pi / 2, 0, 0))
    _terang(2.6); kamera_datar(12, 0); return dict(tembus=True)
def rs7_peta():
    """Peta rekaan berelief dari atas, 36 x 24 satuan; diperbesar oleh alat sampai empat kali."""
    _peta_timbul(36, 24, .16, 900, 600); langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .75); matahari((.6, -.45, -.75), 2.0, '#fff3e0', 4); kamera_datar(36, 89.9); return dict(terang=.05)
def rs7_kamar():
    """Kamar tidur 6 m x 4 m dilihat dari atas, 24 x 16 satuan (4 satuan = 1 m), lantainya penuh sampai tepi; dindingnya digambar kode."""
    kubus((24.4, 16.4, .4), (0, 0, -.2), kayu('lantai kamar alat', '#e2b783', '#c08f58', .28, 'X', .45, .2), 0); [kubus((24.4, .05, .02), (0, -7.2 + 1.6 * i, .0), mat('celah lantai kamar', '#8f6439', .9), 0) for i in range(10)]
    kb, sp, sl = kayu('ranjang alat', '#a96a3c', '#7a4524', .6, 'X', .5, .2), mat('seprai alat', '#fdfaf2', .85, benjol=.15, frek=6), mat('selimut alat', '#4b86d9', .85, benjol=.35, frek=3); kubus((6.4, 8.6, 1.6), (-8.6, 3.5, .8), kb, .3); kubus((5.8, 7.9, 1.0), (-8.6, 3.4, 1.6), sp, .4, seg=5); kubus((6.0, 5.0, 1.1), (-8.6, 1.9, 1.72), sl, .4, seg=5); [kubus((2.4, 1.6, .8), (-8.6 + a, 6.3, 2.2), mat('bantal alat', '#ffffff', .8, sss=.2), .38, seg=5) for a in (-1.35, 1.35)]
    kubus((3.0, 7.0, 6), (10.4, -3.4, 3), kayu('lemari alat', '#c98d52', '#9a6233', .5, 'Y', .5, .2), .15); kubus((.06, 6.6, .1), (10.4, -3.4, 6.05), mat('celah lemari', '#6b4123', .8), 0); mj = kayu('meja belajar alat', '#d9a566', '#a9743f', .5, 'X', .45, .3); kubus((7.0, 3.0, 2.8), (6.6, 6.4, 1.4), mj, .15); kubus((2.2, 1.5, .1), (6.0, 6.3, 2.9), mat('buku alat', '#d9493a', .6), .05, (0, 0, .2)); kubus((1.9, 1.35, .3), (8.8, 6.6, 3.0), mat('laptop alat', '#4a5468', .4), .08); silinder(1.05, .5, (6.4, 3.3, 1.9), mat('kursi alat', '#2f8f8a', .7), .15)
    bubut([(0, 0), (3.6, 0), (3.6, .12), (0, .14)], mat('karpet alat', '#e2725b', .95, benjol=.8, frek=14, jarak=.03), (.6, -2.2, 0)); bubut([(2.7, .13), (3.0, .15)], mat('garis karpet', '#fdf3c8', .95), (.6, -2.2, 0), tutup=False)
    for i in range(8): q = 2 * pi * i / 8; bola(1.05, (-10.3 + .8 * cos(q), -6.3 + .8 * sin(q), 2.4 + .3 * (i % 2)), mat('tanaman alat%d' % (i % 2), ('#4f9f45', '#74b85c')[i % 2], .8, benjol=.8, frek=4), (1, .7, .5), 24, (0, 0, q), goyang=.2)
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .7); matahari((.45, -.40, -.85), 2.3, '#fff3e0', 4); kamera_datar(24, 89.9); return dict(terang=.05)
