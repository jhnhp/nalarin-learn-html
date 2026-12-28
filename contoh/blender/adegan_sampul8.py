"""Gambar pembuka pelajaran Kelas 8, 1440 x 760. Satu pemandangan untuk setiap pelajaran selain rangkuman."""
import math
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import orang, bulan
import adegan_kelas8 as k8

WARNA = ('#2f62d9', '#37a06b', '#f0a02e', '#d9493a', '#7a4fc4')
BERDIRI = {'leher': (.03, 1.75), 'siku': [(.12, .95), (-.1, .95)], 'tangan': [(.22, .15), (-.02, .12)], 'lutut': [(.06, -1.15), (-.03, -1.15)], 'kaki': [(.02, -2.3), (-.07, -2.3)], 'tunduk': .02}

def _siang(arah=(.55, .5, -.75), kuat=3.2, langit_=.7): langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], langit_); matahari(arah, kuat, '#ffe9c4', 2)
def _padang(w='#8dbb66', g='#6fa04f', z=-.1): kubus((160, 160, .2), (0, 40, z), mat('padang', w, .95, ragam=.35, gelap=g, frek=1), 0)
def _pepohonan():
    for x, y, s in ((-11, 11, 1.9), (10.5, 10, 1.8), (-3, 15, 2), (17, 16, 2.2), (-19, 17, 2.2)): pohon(x, y, 0, s)
    for x in (-24, -12, 4, 14, 26): cemara(x, 30, 0, 8)
def _meja(a='#e3bd8c', b='#c79a64'):
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', a, b, .5, 'X', .4, .25), .05); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 10), 1100, 3.5, '#fff0d8', (0, 1, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0))
def _tokoh(x, y, baju, celana='#33415c', pose=BERDIRI, putar=0, s=1, **w):
    with Kumpul() as k: orang(pose, baju, celana, **w)
    return induk(k.isi, (x, y, 1.33 * s), (0, 0, putar), .5 * s)

def _pakai(fn, pos=(0, 0, 0), rot=(0, 0, 0), skala=1):
    """Memakai benda dari adegan alat (adegan_kelas8.py) tanpa cahaya dan kameranya."""
    lama = k8._siang, k8.kamera_datar; k8._siang = k8.kamera_datar = lambda *a, **b: None
    with Kumpul() as g: fn()
    k8._siang, k8.kamera_datar = lama; return induk(g.isi, pos, rot, skala)
def _dinding(w='#e9e4d8', lantai='#c9a27a', y=4):
    kubus((60, .3, 20), (0, y, 10), mat('dinding', w, .95), 0); kubus((60, 40, .2), (0, 0, -.1), kayu('lantai', lantai, campur(lantai, '#000000', .25), .4, 'X', .5, .2), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-6, -8, 9), 1300, 4, '#fff0d8', (0, 1, 1)); lampu((8, -6, 6), 350, 5, '#dbe8ff', (0, 1, 1))
def _angka(isi, u, pos, w='#fffdf7', rot=(pi / 2, 0, 0)): return teks(isi, u, pos, mat('angka' + w, w, .6), rot, tebal=.006)
def _akar(n, u, pos, w='#fffdf7', rot=(pi / 2, 0, 0)):
    """Tanda akar dan angkanya; huruf bawaan Blender menggambar tanda akar dengan cacat."""
    m = mat('angka' + w, w, .6)
    with Kumpul() as g: teks(str(n), u, (u * .24, 0, 0), m, (0, 0, 0), tebal=.004); pipa([(-u * .5, -u * .02, .006), (-u * .38, u * .06, .006), (-u * .24, -u * .36, .006), (-u * .04, u * .46, .006), (u * .56, u * .46, .006)], u * .035, m, jenis='POLY')
    return induk(g.isi, pos, rot)
def _balok_angka(x, y, z, isi, w, u=1.0, putar=0):
    with Kumpul() as g: kubus((u, u, u), (0, 0, u / 2), _balok(w), .09); _angka(isi, u * .66, (0, -u / 2 - .012, u * .5))
    return induk(g.isi, (x, y, z), (0, 0, putar))

# ---------- Matematika 1 Bilangan Berpangkat ----------
def k8s_kertas():
    """Tumpukan kertas menjulang dari padang ke arah Bulan. Ukurannya tidak sebanding."""
    random.seed(1)
    for i in range(46): kubus((2.0, 1.45, .13), (-1.9 + random.uniform(-.03, .03), random.uniform(-.03, .03), .07 + .14 * i), mat('kertas%d' % (i % 2), ('#fbf7ea', '#e4dcc6')[i % 2], .9), .02, (0, 0, random.uniform(-.05, .05)))
    bulan(3.4, 6.2, 1.4); bintang(700, 200, .32, 3); _padang('#4d7358', '#36573f'); [pohon(x, y, 0, s, '#3f7046') for x, y, s in ((-9.5, 8, 1.8), (8.5, 9, 1.9), (2, 14, 2), (16, 15, 2.2))]; [cemara(x, 26, 0, 8, '#2f5438') for x in (-20, -9, 7, 21)]
    _tokoh(.7, -.4, '#f0a02e', putar=pi - .2, pose=dict(BERDIRI, siku=[(.5, 1.7), (-.1, .95)], tangan=[(.95, 2.5), (-.02, .12)]))
    langit([(-1, '#22304f'), (0, '#51618f'), (.35, '#26335f'), (1, '#121a3a')], .75); matahari((-.45, .6, -.7), 1.9, '#d5e0ff', 3); lampu((-6, -7, 5), 260, 3, '#ffd9a0', (-1.5, 0, 2)); kamera((-.6, -13.5, 2.2), (.4, 0, 3.75), 30); return dict(terang=.45)
def k8s_faktor():
    """Balok bertanda 5: empat biru dan dua jingga."""
    for i, (x, y, r) in enumerate(((-4.3, 0, .1), (-3.0, -.25, -.12), (-1.7, .05, .06), (-.4, -.2, -.05))): _balok_angka(x, y, 0, '5', '#2f62d9', 1.1, r)
    for x, y, r in ((2.6, -.1, -.1), (3.95, .05, .12)): _balok_angka(x, y, 0, '5', '#f0962e', 1.1, r)
    _meja(); kamera((-1.8, -10.4, 4.2), (-.3, 0, .7), 38); return dict(terang=.1)
def k8s_baki():
    """Tiga kotak kayu, masing-masing berisi dua balok bertanda 5."""
    for i in range(3):
        x = (i - 1) * 3.5; k = kayu('kotak', '#d9a566', '#a9743f', .8, 'X', .45, .3); kubus((3.1, 1.9, .14), (x, 0, .07), k, .04)
        for u, p in (((3.1, .14, .3), (x, -.9, .15)), ((3.1, .14, .62), (x, .9, .31)), ((.14, 1.9, .62), (x - 1.48, 0, .31)), ((.14, 1.9, .62), (x + 1.48, 0, .31))): kubus(u, p, k, .04)
        for s in (-.68, .68): _balok_angka(x + s, 0, .14, '5', ('#2f62d9', '#37a06b', '#7a4fc4')[i], 1.15)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-1.8, -11, 5.0), (0, 0, .6), 37); return dict(terang=.1)
def k8s_tangga():
    """Tangga turun bertulisan 8, 4, 2, lalu dua anak tangga bertanda tanya."""
    for i, (n, w) in enumerate((('8', '#2f62d9'), ('4', '#2f8fe0'), ('2', '#37a06b'), ('?', '#f0a02e'), ('?', '#d9493a'))):
        h = 3.6 - .72 * i; x = (i - 2) * 2.2; kubus((2.2, 2.6, h), (x, 0, h / 2), mat('undak' + w, campur(w, '#ffffff', .18), .6, lapis=.2), .06); kubus((2.2, 2.66, .12), (x, 0, h - .04), mat('tepi' + w, campur(w, '#ffffff', .5), .6), .03); _angka(n, .85, (x, -1.32, h - .62))
    _tokoh(-4.5, -.1, '#f0a02e', s=1.15).location.z = 3.6 + 1.55; bola(.34, (-1.9, -.5, 2.88 + .36), mat('bola', '#d9493a', .3, lapis=.6)); _padang(); _pepohonan(); _siang(); kamera((-1.0, -16.5, 5.0), (0, 0, 3.1), 34); return dict(terang=.1)
def _lantai_petak(x, n, isi, w, polos=False):
    u = .82 * n if not polos else .82 * polos; kubus((u + .3, u + .3, .14), (x, 0, .07), mat('bingkai lantai', '#f4efe4', .7), .05)
    if polos: kubus((u, u, .08), (x, 0, .15), mat('polos', w, .6, lapis=.2), .02)
    else: [kubus((.79, .79, .08), (x + .82 * (i - (n - 1) / 2), .82 * (j - (n - 1) / 2), .15), mat('ubin%d%s' % ((i + j) % 2, w), (w, campur(w, '#ffffff', .4))[(i + j) % 2], .5, lapis=.3), .03) for i in range(n) for j in range(n)]
    with Kumpul() as g: kubus((1.5, .1, .7), (0, 0, .75), mat('papan', '#fffdf5', .7), .06); antara((0, .02, 0), (0, .02, .5), .05, mat('kaki', '#6d5a50', .7)); _angka(isi, .42, (0, -.06, .75), '#24407c')
    induk(g.isi, (x, -u / 2 - .55, 0))
def k8s_lantai():
    """Tiga lantai persegi seluas 9, 13, dan 16 satuan. Yang tengah belum diketahui sisinya."""
    _lantai_petak(-3.9, 3, '9 m²', '#2f62d9'); _lantai_petak(-.35, 0, '13 m²', '#f0a02e', 13 ** .5); _lantai_petak(3.75, 4, '16 m²', '#37a06b'); _padang(); _pepohonan(); _siang(); kamera((-.9, -9.4, 7.2), (0, -.35, .1), 34); return dict(terang=.1)
def k8s_ukur():
    """Dua anak di dua sisi lantai persegi, dengan pita ukur di tepinya."""
    u = 4.6; kubus((u + .3, u + .3, .14), (0, 0, .07), mat('bingkai lantai', '#f4efe4', .7), .05); kubus((u, u, .08), (0, 0, .15), mat('lantai persegi', '#5fa3d0', .5, lapis=.3, benjol=.05), .02)
    m = mat('pita', '#f3c53a', .5); kubus((u, .22, .02), (0, -u / 2 - .4, .02), m, 0); [kubus((.03, .1 if i % 5 else .2, .01), (-u / 2 + u * i / 20, -u / 2 - .4, .036), mat('garis', '#2a2f3d', .8), 0) for i in range(21)]; kubus((.55, .34, .5), (u / 2 + .25, -u / 2 - .4, .25), mat('rumah pita', '#d9493a', .35, lapis=.5), .12)
    _tokoh(-3.6, .2, '#2f62d9', putar=.0, s=1.15, pose=dict(BERDIRI, siku=[(.45, 1.0), (-.1, .95)], tangan=[(1.05, 1.1), (-.02, .12)])); _tokoh(3.6, .2, '#f0a02e', '#7a4a1a', putar=pi, s=1.15, kuncir=True, rambut='#17130f', kulit='#a86f48', pose=dict(BERDIRI, siku=[(.45, 1.0), (-.1, .95)], tangan=[(1.05, 1.1), (-.02, .12)]))
    _padang(); _pepohonan(); _siang(); kamera((-.6, -11.6, 5.8), (0, 0, 1.0), 40); return dict(terang=.1)
def k8s_batang():
    """Tiga batang kayu sepanjang akar 2, akar 3, dan akar 5 (kali 2), diletakkan tidak sejajar."""
    for n, w, x, y, r in ((2, '#2f62d9', -3.3, .2, .75), (3, '#37a06b', .1, .9, -.55), (5, '#f0962e', 2.6, -.9, .32)):
        with Kumpul() as g: kubus((2 * n ** .5, .75, .6), (0, 0, .3), _balok(w), .06); _akar(n, .62, (0, -.03, .612), rot=(0, 0, 0))
        induk(g.isi, (x, y, 0), (0, 0, r))
    _meja(); kamera((-1.2, -8.6, 7.6), (0, .1, .1), 42); return dict(terang=.1)
def k8s_papan_tulis():
    """Papan tulis berisi dua pecahan: 1 per akar 2 dan akar 2 per 2."""
    kubus((9, .2, 4.4), (0, 3.7, 3.3), mat('papan tulis', '#28594a', .85, benjol=.1, frek=8), .02); b = kayu('bingkai papan', '#b98a54', '#8a6236', .7, 'X', .5, .2)
    for u, p in (((9.5, .32, .26), (0, 3.66, 5.6)), ((9.5, .32, .26), (0, 3.66, 1.0)), ((.26, .32, 4.8), (-4.65, 3.66, 3.3)), ((.26, .32, 4.8), (4.65, 3.66, 3.3)), ((9, .6, .1), (0, 3.35, 1.1))): kubus(u, p, b, .04)
    for x, a, c in ((-2.3, '1', 2), (2.3, 2, '2')):
        for t, z in ((a, 4.25), (c, 2.35)): (_akar if t == 2 else _angka)(t, 1.35, (x, 3.58, z), '#fdfdf6')
        kubus((1.7, .02, .09), (x, 3.58, 3.3), mat('kapur', '#fdfdf6', .9), .01)
    for x, w in ((-3, '#ffffff'), (-2.4, '#f7d76a'), (-1.9, '#f2a0a0')): silinder(.06, .5, (x, 3.2, 1.22), mat('kapur' + w, w, .9), .01, (0, pi / 2, .2))
    kubus((8, 2.2, .16), (0, .3, .55), kayu('meja depan', '#d9a566', '#a9743f', .7, 'X', .45, .3), .05); [kubus((1.7, 1.2, .22), (2.3 + .06 * i, .2, .75 + .23 * i), mat('buku%d' % i, w, .6), .04, (0, 0, .1 * i)) for i, w in enumerate(('#d9493a', '#2f62d9', '#f0a02e'))]; bola(.32, (-2.6, .1, .95), mat('apel', '#d6312b', .25, lapis=.6))
    _dinding('#f1ead9'); kamera((-1.4, -8.6, 3.4), (0, 3, 2.75), 36); return dict(terang=.1)

# ---------- Matematika 4 Relasi dan Fungsi ----------
def k8s_kantin():
    """Tiga anak di depan meja kantin berisi donat, apel, es teh, dan semangka."""
    kubus((8.6, 1.7, 1.3), (1.7, 1.2, .65), mat('meja kantin', '#2f8f8a', .6, lapis=.2), .06); kubus((8.9, 2, .14), (1.7, 1.2, 1.36), kayu('papan meja', '#c98d52', '#965f33', .8, 'X', .45, .3), .05); _pakai(k8.k8_jajanan, (1.7, 1.1, 2.18), (0, 0, 0), .4)
    for x in (-2.4, 5.8): antara((x, 1.9, 1.3), (x, 1.9, 4.5), .08, kayu('tiang', '#a8703f', '#6b4123', 1, 'Z'))
    for i in range(10): kubus((.88, 2.7, .07), (-2.3 + .88 * i, 1.2, 4.4), mat('kain' + str(i % 2), ('#d9493a', '#fbf6ea')[i % 2], .8), .02, (.32, 0, 0))
    for x, w, c, r in ((-6.0, '#2f62d9', 0, '#c98d62'), (-4.7, '#f0a02e', 1, '#a86f48'), (-3.4, '#37a06b', 0, '#dba77c')): _tokoh(x, -.5, w, kuncir=bool(c), kulit=r, putar=.15)
    _padang(); _pepohonan(); _siang(); kamera((-1.4, -13.6, 3.6), (-.2, 0, 2.15), 34); return dict(terang=.1)
def k8s_mesin():
    """Tiga mesin minuman berjajar."""
    for x, w in ((-4.3, 0), (0, 0), (4.3, 0)): _pakai(k8.k8_mesin_minum, (x, 1, 2.2), (0, 0, 0), .115); kubus((3.8, .75, 1.0), (x, 1.4, .5), mat('kaki mesin', '#1c2742', .5), .06)
    _dinding('#efe6d6', '#b9b3a6', 3); _tokoh(-2.1, -1.5, '#37a06b', putar=.9, s=1.05); kamera((-1.6, -11.6, 3.0), (0, 0, 1.95), 33); return dict(terang=.1)
def k8s_kursi():
    """Tujuh kursi berjajar, tiga di antaranya dekat dengan tiga anak yang baru datang."""
    for i in range(7):
        x = -2.4 + 1.42 * i; w = WARNA[i % 5]; m = mat('kursi' + w, w, .45, lapis=.4); b = mat('besi', '#c9ced8', .3, logam=1); kubus((1.05, 1.0, .12), (x, 1.0, .95), m, .05); kubus((1.05, .12, 1.05), (x, 1.5, 1.7), m, .05); [antara((x + a, 1 + c, 0), (x + a, 1 + c, .95), .04, b) for a in (-.45, .45) for c in (-.42, .42)]
    for x, w, r in ((-6.5, '#2f62d9', .3), (-5.3, '#d9493a', .2), (-4.1, '#37a06b', .3)): _tokoh(x, .2, w, putar=r)
    _dinding('#e6eef2', '#c9a27a', 3.4); kamera((-1.2, -13.6, 3.7), (-.2, 0, 1.5), 34); return dict(terang=.1)
def k8s_mesin_fungsi():
    """Mesin fungsi di meja bengkel dengan bola siap masuk."""
    _pakai(k8.k8_mesin_fungsi, (0, .3, 2.35), (0, 0, 0), .3); bola(.42, (-3.78, .78, 4.35), mat('bola masuk', '#f0962e', .3, lapis=.6)); _angka('5', .5, (-3.78, .34, 4.35)); bola(.42, (4.5, .2, .42), mat('bola keluar', '#37a06b', .3, lapis=.6)); _angka('17', .42, (4.5, -.23, .44)); kubus((9.6, 2.6, .24), (.2, .8, .12), kayu('alas', '#a8703f', '#6b4123', .6, 'X', .5, .2), .08)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-1.8, -11.8, 4.0), (.2, 0, 2.2), 40); return dict(terang=.1)
def k8s_kotak_rahasia():
    """Kotak besi terkunci bertanda tanya dan dua kartu catatan."""
    b = mat('besi kotak', '#4a5f86', .35, logam=.5, lapis=.3); g = mat('kuningan', '#d9a83c', .25, logam=1); kubus((3.6, 2.4, 2.6), (0, .5, 1.3), b, .16); [kubus((3.7, 2.5, .2), (0, .5, z), g, .05) for z in (.2, 2.4)]; _angka('?', 1.6, (0, -.72, 1.35), '#ffe08a')
    kubus((.7, .22, .62), (1.25, -.78, .95), g, .1); pipa([(1.25 + .22 * cos(pi * i / 12), -.8, 1.26 + .32 * sin(pi * i / 12)) for i in range(13)], .05, mat('sengkang', '#d5dae3', .2, logam=1))
    for x, r, a in ((-3.7, .16, '1 → 7'), (3.8, -.14, '4 → ?')):
        with Kumpul() as k: kubus((2.4, .06, 1.35), (0, 0, .75), mat('kartu', '#fffdf5', .7), .04, (-.22, 0, 0)); _angka(a, .56, (0, -.05, .78), '#24407c', (pi / 2 - .22, 0, 0)); kubus((.9, .5, .1), (0, .05, .05), g, .03)
        induk(k.isi, (x, -.5, 0), (0, 0, r))
    _meja(); kamera((-1.6, -10.4, 3.9), (0, 0, 1.2), 35); return dict(terang=.1)
def k8s_loker():
    """Tiga loker dan tiga kunci di bangku panjang."""
    _pakai(k8.k8_loker, (0, 1.8, 2.75), (0, 0, 0), .32); [_angka(h, .8, (x, 1.62, 2.94), '#24407c') for h, x in (('A', -3.84), ('B', 0), ('C', 3.84))]; kubus((9, 1.5, .16), (0, -1.6, .95), kayu('bangku', '#d9a566', '#a9743f', .7, 'X', .45, .3), .05); [kubus((.2, 1.2, .9), (x, -1.6, .45), mat('kaki bangku', '#3b4660', .5), .04) for x in (-3.8, 3.8)]
    _pakai(k8.k8_kunci, (0, -1.6, 1.08), (0, 0, 0), .3); _dinding('#efe9dc', '#b9b3a6', 2.7); kamera((-1.4, -10.4, 4.6), (0, 0, 2.05), 36); return dict(terang=.1)
def k8s_pin():
    """Dua papan gabus: kiri hanya paku payung, kanan paku payung yang sama dihubungkan benang."""
    for x0 in (-3.1, 3.1):
        kubus((5.4, .2, 4.2), (x0, 2.6, 3.0), mat('gabus', '#d3a56d', .95, benjol=.5, frek=30, ragam=.35, gelap='#b5854f', frek2=8), .02); b = kayu('bingkai pin', '#8a5a38', '#5d3a22', .7, 'X', .45, .3)
        for u, p in (((5.8, .3, .22), (x0, 2.55, 5.15)), ((5.8, .3, .22), (x0, 2.55, .85)), ((.22, .3, 4.5), (x0 - 2.8, 2.55, 3)), ((.22, .3, 4.5), (x0 + 2.8, 2.55, 3))): kubus(u, p, b, .04)
        P = [(x0 - 2 + i, 1.4 + .8 * i) for i in range(5)]; [bola(.16, (x, 2.36, z), mat('paku', '#d9281e', .2, lapis=.8), seg=32) for x, z in P]
        if x0 > 0: antara((x0 - 2.35, 2.42, 1.12), (x0 + 2.35, 2.42, 4.88), .045, mat('benang', '#2f62d9', .7))
    _dinding('#e6eef2', '#c9a27a', 2.8); kubus((12, 1.4, .16), (0, 1.9, .3), kayu('lemari', '#e3bd8c', '#c79a64', .7, 'X', .45, .3), .05); kamera((-1.4, -9.6, 3.3), (0, 2, 2.75), 31); return dict(terang=.1)
def k8s_sandi():
    """Roda sandi kayu, amplop, dan kertas pesan rahasia."""
    with Kumpul() as g:
        _pakai(k8.k8_roda_sandi, (0, 0, .3), (0, 0, 0), .16); H = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        for r, u, z, d, w in ((1.98, .3, .305, 0, '#3a2415'), (1.4, .25, .43, 0, '#24407c')):
            for i, h in enumerate(H): a = pi / 2 - 2 * pi * i / 26; teks(H[(i + d) % 26], u, (r * cos(a), r * sin(a), z), mat('huruf' + w, w, .7), (0, 0, a - pi / 2), tebal=.002)
    induk(g.isi, (-2.3, .1, 0), (0, 0, .12)); kubus((4.0, 2.5, .03), (2.9, .75, .02), mat('kertas', '#fbf3dc', .9), .01, (0, 0, -.14)); teks('GRQDW', .82, (2.9, .75, .05), mat('tinta', '#7a2f22', .7), (0, 0, -.14), tebal=.002)
    kubus((2.8, 1.7, .05), (3.0, -1.7, .03), mat('amplop', '#e7c891', .85), .02, (0, 0, .12)); jala('tutup', [(1.62, -1.0, .07), (4.3, -.68, .07), (3.0, -2.0, .08)], [(0, 1, 2)], mat('amplop tua', '#d3ae72', .85), halus=False); silinder(.24, .08, (2.98, -1.85, .08), mat('segel', '#b3261e', .35, lapis=.5), .03); _meja('#c79a6b', '#a3754a'); kamera((-.6, -7.6, 8.4), (.3, -.1, 0), 37); return dict(terang=.1)

# ---------- Matematika 5 Persamaan Garis Lurus ----------
def k8s_lilin():
    """Lima lilin di meja pada malam hari, tingginya turun sama banyak."""
    l = mat('lilin', '#f3ead6', .45, sss=.4); a = mat('api', '#ffb02e', .4, pijar=9); t = mat('tatakan', '#d9a83c', .25, logam=1)
    for i in range(5):
        x, h = (i - 2) * 1.9, 3.6 - .6 * i; silinder(.6, .12, (x, 0, 0), t, .04); silinder(.3, h, (x, 0, .12), l, .07); antara((x, 0, h + .1), (x, 0, h + .3), .025, mat('sumbu', '#2a2420', .9)); bubut([(0, 0), (.08, .06), (.1, .14), (.05, .32), (0, .46)], a, (x, 0, h + .24)); titik((x, -.1, h + .55), 45, '#ffb765', .08)
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja malam', '#8a5a38', '#5d3a22', .5, 'X', .4, .3), .05); kubus((60, .3, 20), (0, 5, 8), mat('dinding malam', '#3a4570', .95), 0); langit([(-1, '#28304f'), (1, '#46548a')], .5); lampu((-4, -9, 6), 420, 3, '#ffcf96', (0, 0, 1.5)); kamera((-1.6, -11.6, 3.6), (0, 0, 1.85), 36); return dict(terang=.5)
def k8s_ram():
    """Teras dengan tangga, dan kursi roda yang membutuhkan jalur miring."""
    k = mat('teras', '#d9d2c4', .8, benjol=.2, frek=9); kubus((6.6, 5, 1.5), (4.6, 2, .75), k, .05); [kubus((.62, 2.4, .5 * (i + 1)), (1.05 - .62 * (2 - i) + .0, .9, .25 * (i + 1)), mat('undakan', '#c4bbab', .85, benjol=.2, frek=9), .03) for i in range(3)]
    d = mat('dinding rumah', '#f6ead6', .85); kubus((6, .3, 4.6), (4.9, 4.2, 3.7), d, .03); kubus((1.5, .14, 2.9), (3.6, 4.0, 2.95), kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'), .03); kubus((1.7, .14, 1.5), (6.2, 4.0, 3.5), mat('jendela', '#8fc1d8', .08, lapis=.6), .03); kubus((7.2, 3.4, .25), (4.8, 3.1, 6.05), mat('atap', '#c25d3c', .7), .05)
    _pakai(k8.k8_kursi_roda, (-4.0, .4, 1.32), (0, 0, 0), .34); kubus((60, 5, .06), (0, .2, .0), mat('trotoar', '#b9b6ae', .9, benjol=.2, frek=12), 0); _padang(); _pepohonan(); _siang(); kamera((-2.4, -13.6, 4.2), (.6, 0, 2.1), 38); return dict(terang=.1)
def k8s_bukit():
    """Lereng lurus dengan bendera P di bawah dan Q di atas."""
    g = mat('lereng', '#86b562', .95, ragam=.4, gelap='#679a49', frek=1.2); jala('lereng', [(x, y, z) for y in (-3, 6) for x, z in ((-6.2, 0), (6.4, 4.2), (14, 4.2), (14, -1), (-6.2, -1))], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], g, halus=False)
    f = lambda x: (x + 6.2) * 4.2 / 12.6; kubus((13.0, 1.5, .06), (.1, -.6, f(.1) + .02), mat('jalur', '#d9bf8f', .95, benjol=.3, frek=12), 0, (0, -math.atan2(4.2, 12.6), 0))
    for h, x, w in (('P', -3.8, '#2f62d9'), ('Q', 4.4, '#f0772e')): z = f(x); antara((x, -1.7, z - .1), (x, -1.7, z + 2.7), .06, mat('tiang', '#fbf6ea', .5)); kubus((1.25, .05, .85), (x + .66, -1.7, z + 2.2), mat('bendera' + w, w, .7), .02); _angka(h, .66, (x + .66, -1.74, z + 2.2))
    o = _tokoh(-.6, -.6, '#37a06b', pose=dict(BERDIRI, leher=(.25, 1.75), lutut=[(.55, -.85), (-.1, -1.15)], kaki=[(.55, -1.85), (-.5, -2.25)])); o.location.z += f(-.6) + .06; _padang(); [pohon(x, y, z, s) for x, y, z, s in ((-10, 8, 0, 1.8), (9.5, 3.5, 4.2, 1.5), (-3, 14, 0, 2))]; [cemara(x, 30, 0, 8) for x in (-26, -14, -5)]; _siang(); kamera((-1.0, -15.4, 4.4), (0, 0, 2.9), 33); return dict(terang=.1)
def k8s_tanaman():
    """Empat pot, tingginya 2, 7, 12, dan 17 satuan (dikali 0,2)."""
    for i in range(4):
        x = (i - 1.5) * 2.6; b = mat('pot', '#c9683f', .8, benjol=.1, frek=20); bubut([(0, 0), (.55, 0), (.75, 1.0), (.85, 1.0), (.85, 1.22), (.72, 1.22), (.7, 1.05), (0, 1.05)], b, (x, 0, 0)); _bibit(x, 0, 1.05, .2 * (2 + 5 * i)); kubus((.05, .05, 4), (x + 1.05, .1, 2), mat('mistar', '#f3c53a', .6), 0); [kubus((.2 if j % 5 else .34, .03, .025), (x + 1.05, .06, 1.05 + .2 * j), mat('garis', '#2a2f3d', .8), 0) for j in range(15)]
    kubus((14, 3, .3), (0, 0, -.15), kayu('papan kebun', '#c98d52', '#965f33', .8, 'X', .5, .15), .05); _padang(z=-.4); _pepohonan(); _siang(); kamera((-1.4, -14.2, 4.0), (0, 0, 2.15), 39); return dict(terang=.1)
def k8s_paku():
    """Penggaris kayu yang ditahan satu paku di dinding, bisa berputar."""
    kubus((24, .2, 14), (0, 2.6, 4), mat('dinding kayu', '#e9eef2', .9), 0); r = .42
    with Kumpul() as g:
        kubus((8.6, .12, .95), (0, 0, 0), kayu('penggaris', '#eec67f', '#cf9d52', .5, 'X', .45, .3), .05); [kubus((.03, .02, .34 if i % 5 else .55), (-4.2 + .42 * i, -.07, .46 - (.17 if i % 5 else .275)), mat('garis', '#3a2a1c', .8), 0) for i in range(21)]
    o = induk(g.isi, (0, 2.2, 3.2), (0, -r, 0)); silinder(.34, .2, (0, 2.1, 3.2), mat('payung', '#d9281e', .25, lapis=.7), .06, (pi / 2, 0, 0)); silinder(.17, .3, (0, 1.95, 3.2), mat('payung', '#d9281e', .25, lapis=.7), .05, (pi / 2, 0, 0))
    m = mat('jejak', '#9fb4d8', .7)
    for a0 in (r + .16, r + pi + .16): P = [(3.6 * cos(a0 + .75 * i / 16), 2.45, 3.2 + 3.6 * sin(a0 + .75 * i / 16)) for i in range(17)]; pipa(P, .05, m); e, d = Vector(P[-1]), Vector(P[-1]) - Vector(P[-2]); antara(tuple(e), tuple(e + d.normalized() * .5), .17, m, .01)
    _meja(); kamera((-1.4, -9.8, 3.6), (0, 2, 3.05), 34); return dict(terang=.1)
def k8s_binatu():
    """Tempat cuci: tiga mesin cuci dan dua keranjang pakaian."""
    p, h, c = mat('badan mesin', '#f7f8fb', .35, lapis=.4), mat('karet', '#2b3350', .5), mat('kaca mesin', '#7fb6d9', .06, lapis=1)
    for x in (-4.4, -1.6, 1.2): kubus((2.5, 2.2, 3.1), (x, 2, 1.55), p, .12); silinder(.92, .16, (x, .92, 1.4), mat('ring', '#c9ced8', .25, logam=1), .04, (pi / 2, 0, 0)); silinder(.72, .2, (x, .9, 1.4), c, .05, (pi / 2, 0, 0)); kubus((2.1, .08, .45), (x, .88, 2.75), mat('panel', '#dfe5ee', .4), .04); silinder(.14, .14, (x + .75, .86, 2.75), h, .03, (pi / 2, 0, 0)); kubus((.7, .04, .2), (x - .4, .84, 2.75), mat('layar', '#2a3b5f', .2, pijar=.1), .02)
    kubus((8.4, 2.3, .14), (-1.6, 2, 3.2), kayu('papan atas', '#c98d52', '#965f33', .8, 'X', .45, .3), .04); W = ('#4b72ee', '#f0a63a', '#2fae9f', '#f6f1e6', '#d9634f'); [kubus((1.3, 1.2, .2), (2.0, 2, 3.4 + .21 * i), mat('handuk' + w, w, .95), .08) for i, w in enumerate(W[:4])]
    o = _pakai(k8.k8_cucian, (4.2, -1.0, 1.02), (0, 0, 0), .175); kubus((5.2, 1.6, .5), (4.2, -1.0, .25), kayu('bangku', '#d9a566', '#a9743f', .7, 'X', .45, .3), .05); _dinding('#d9ecea', '#cfc8ba', 3.6); kamera((-1.0, -10.8, 3.8), (.6, 0, 1.75), 31); return dict(terang=.1)
def k8s_rel():
    """Rel lurus membentang sampai ke kejauhan."""
    kubus((3.6, 160, .16), (0, 60, .0), mat('kerikil', '#9a968f', .95, ragam=1, gelap='#6c6864', frek2=3, benjol=.9, frek=6, jarak=.15), 0); b = kayu('bantalan', '#7a5636', '#553a22', .8, 'X', .5, .4); s = mat('baja', '#c3c9d3', .25, logam=1)
    for i in range(130): kubus((2.7, .34, .16), (0, -9 + .8 * i, .12), b, .03)
    for x in (-.85, .85): kubus((.09, 160, .2), (x, 60, .28), s, .02); kubus((.24, 160, .05), (x, 60, .2), mat('kaki rel', '#6d5a50', .7), .01)
    _padang(); random.seed(3)
    for i in range(16): y = 2 + 5 * i; [pohon(t * random.uniform(5.5, 9), y, 0, random.uniform(1.3, 1.9)) for t in (-1, 1)] if i < 9 else [cemara(t * random.uniform(6, 14), y, 0, 7) for t in (-1, 1)]
    rumput(-7, -2, -6, 5, 5000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .22), lebar=.02); rumput(2, 7, -6, 5, 5000, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .22), lebar=.02); _siang(); kamera((.5, -9.5, 2.5), (0, 6, .9), 34); return dict(terang=.1)
def k8s_kincir():
    """Kincir angin dengan empat baling-baling yang saling tegak lurus."""
    bubut([(0, 0), (1.7, 0), (1.15, 4.4), (0, 4.4)], mat('menara', '#f6ead6', .85, benjol=.15, frek=14), (0, 1, 0)); bubut([(0, 0), (1.4, 0), (1.0, .7), (0, 1.35)], mat('atap', '#c25d3c', .7), (0, 1, 4.35)); kubus((.9, .1, 1.7), (0, -.62, .85), kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'), .03, (-.12, 0, 0)); kubus((.6, .12, .6), (0, -.32, 3.0), mat('jendela', '#5fa3d0', .1, lapis=1), .03, (-.12, 0, 0))
    antara((0, .8, 4.6), (0, -.75, 4.6), .13, mat('poros', '#6b4123', .6)); k = kayu('bilah', '#a8703f', '#6b4123', 1, 'X'); a0 = math.atan(2)
    for i in range(4):
        a = a0 + i * pi / 2; d = Vector((cos(a), 0, sin(a))); n = Vector((-sin(a), 0, cos(a))); o = Vector((0, -.7, 4.6)); antara(tuple(o), tuple(o + d * 3.7), .07, k); w = '#2f62d9' if i % 2 == 0 else '#f0962e'
        jala('layar%d' % i, [tuple(o + d * p + n * q + Vector((0, -.02, 0))) for p, q in ((.8, .08), (3.6, .08), (3.6, .95), (.8, .95))], [(0, 1, 2, 3)], mat('kain kincir' + w, w, .8), halus=False); [antara(tuple(o + d * p + n * .02 + Vector((0, -.06, 0))), tuple(o + d * p + n * .98 + Vector((0, -.06, 0))), .025, k) for p in (.8, 1.5, 2.2, 2.9, 3.6)]
    for i in range(5):
        for j in range(16): x = random.uniform(-9, 9); y = -1.6 - .8 * i; bola(.16, (x, y, .45), mat('tulip%d' % (i % 3), ('#d9493a', '#f3c53a', '#e0669a')[i % 3], .5), (.8, .8, 1.1), 14); antara((x, y, 0), (x, y, .4), .025, mat('tangkai', '#4f9a45', .7))
    _padang(); _pepohonan(); _siang(); kamera((-2.6, -15.4, 3.4), (.4, 0, 3.9), 30); return dict(terang=.1)
def k8s_sewa_sepeda():
    """Tempat sewa dengan sepeda biru dan sepeda jingga."""
    with Kumpul() as g: k8._sepeda(0, 0, '#3f69e8')
    induk(g.isi, (-2.7, -.6, 0), (0, 0, .12), 1.15)
    with Kumpul() as g: k8._sepeda(0, 0, '#f0962e')
    induk(g.isi, (1.7, -.6, 0), (0, 0, -.1), 1.15); d = mat('kios', '#2f8f8a', .6, lapis=.2); kubus((7.6, 1.8, 3.2), (-.4, 3, 1.6), d, .06); kubus((6.4, .12, 1.5), (-.4, 2.08, 2.0), mat('dalam kios', '#21445a', .6), .02); kubus((6.7, .8, .14), (-.4, 1.85, 1.25), kayu('meja kios', '#c98d52', '#965f33', .8, 'X', .45, .3), .04)
    for i in range(9): kubus((.86, 1.9, .07), (-3.84 + .86 * i, 1.6, 3.35), mat('kain' + str(i % 2), ('#f3c53a', '#fbf6ea')[i % 2], .8), .02, (.3, 0, 0))
    kubus((4.6, .16, .85), (-.4, 1.55, 4.15), mat('papan nama', '#24407c', .6), .06); _angka('SEWA SEPEDA', .5, (-.4, 1.45, 4.15)); _tokoh(5.0, -.3, '#d9493a', putar=pi - .2, kuncir=True); kubus((60, 5, .06), (0, -.4, 0), mat('jalan', '#b9b6ae', .9, benjol=.2, frek=12), 0); _padang(); _pepohonan(); _siang(); kamera((-1.2, -12.6, 3.1), (.4, 0, 1.95), 38); return dict(terang=.1)
def k8s_tandon():
    """Tangki air di atas menara dengan keran yang menetes ke ember."""
    b = mat('besi menara', '#6d7f9c', .4, logam=.5); [antara((x * 1.6, y * 1.3 + 1, 0), (x * 1.25, y * 1.0 + 1, 3.1), .11, b) for x in (-1, 1) for y in (-1, 1)]; [antara((-1.5 * s, -.2, .6), (1.3 * s, .05, 2.8), .05, b) for s in (1, -1)]; kubus((3.6, 3.0, .2), (0, 1, 3.15), kayu('lantai menara', '#a8703f', '#6b4123', .8, 'X', .5, .2), .04)
    m = mat('tangki', '#2f8fe0', .45, lapis=.3); bubut([(0, 0), (1.45, 0), (1.5, .1), (1.5, 2.3), (1.1, 2.75), (.5, 2.95), (.5, 3.1), (0, 3.1)], m, (0, 1, 3.25)); [bubut([(1.49, 0), (1.57, .06), (1.57, .16), (1.49, .22)], m, (0, 1, 3.6 + .55 * i), tutup=False) for i in range(4)]
    k = mat('pipa', '#d5dae3', .3, logam=.8); pipa([(1.4, .5, 3.5), (2.3, .5, 3.5), (2.6, .5, 3.3), (2.6, .5, 1.9)], .1, k); pipa([(2.6, .5, 1.95), (2.6, .2, 1.85), (2.6, -.1, 1.8), (2.6, -.2, 1.55)], .1, k); kubus((.4, .1, .1), (2.6, .2, 2.05), mat('tuas', '#d9493a', .4), .03); a = mat('air', '#8fd3f0', .05, lapis=1, alfa=.75); antara((2.6, -.2, .75), (2.6, -.2, 1.5), .06, a)
    wadah(.62, .95, .05, mat('ember', '#f0a02e', .4, lapis=.4), (2.6, -.2, 0), bibir=.05); silinder(.56, .05, (2.6, -.2, .7), a, 0); _tokoh(-3.8, -.4, '#37a06b', putar=.1, pose=dict(BERDIRI, siku=[(.45, 1.5), (-.1, .95)], tangan=[(.95, 2.1), (-.02, .12)])); _rumah_kecil(-7.6, 6, .62, '#f3e7d3', '#c25d3c', .2)
    _padang(); [pohon(x, y, 0, s) for x, y, s in ((6.6, 7, 1.7), (11, 11, 2), (1, 15, 2.1), (-14, 13, 2))]; [cemara(x, 30, 0, 8) for x in (-22, 5, 16, 27)]; _siang(); kamera((-1.8, -14.2, 3.0), (-.3, 0, 3.05), 36); return dict(terang=.1)

def _rumah_kecil(x, y, s, dinding, atap, putar=0):
    with Kumpul() as k: rumah(0, 0, 0, 6, 4.4, 3, dinding, atap)
    return induk(k.isi, (x, y, 0), (0, 0, putar), s)

# ---------- Matematika 6 Statistika ----------
def k8s_gelas():
    """Lima gelas sirup dengan tinggi isi 2, 6, 3, 5, dan 4 bagian."""
    for i, n in enumerate((2, 6, 3, 5, 4)):
        x = (i - 2) * 2.05; wadah(.78, 3.0, .05, kaca('gelas', '#ffffff'), (x, 0, 0), seg=64); silinder(.71, .42 * n, (x, 0, .06), mat('sirup', '#f2566a', .2, lapis=.5, pijar=.45), .03)
        for k in range(1, 7): kubus((.26 if k % 2 else .4, .02, .025), (x, -.79, .06 + .42 * k), mat('garis', '#fffdf7', .6), 0)
    _meja(); kamera((-1.6, -13.2, 4.4), (0, 0, 1.35), 40); return dict(terang=.1)

def k8s_kelereng():
    """Kantong kain dan empat belas kelereng: biru 5, jingga 3, hijau 4, merah 2."""
    random.seed(6); L = [w for w, n in (('#3f69e8', 5), ('#f0962e', 3), ('#22a58f', 4), ('#d8483a', 2)) for _ in range(n)]; random.shuffle(L)
    P = [(-1.3, -.9), (-.2, -1.6), (.5, -.4), (1.5, -1.3), (2.4, -.2), (3.3, -1.5), (.9, .8), (2.1, 1.2), (3.4, .6), (4.3, -.5), (-.5, .2), (4.6, 1.3), (1.9, -2.4), (.4, -2.6)]
    for w, (x, y) in zip(L, P): bola(.42, (x, y, .42), mat('kelereng' + w, w, .06, lapis=1, ragam=.6, gelap=campur(w, '#ffffff', .4), frek2=.5), seg=64)
    k = mat('kain', '#8a5fbf', .95, benjol=.35, frek=30); bubut([(0, 0), (1.2, 0), (1.6, .5), (1.65, 1.2), (1.2, 1.95), (.55, 2.35), (.5, 2.5), (.8, 2.95), (.72, 2.98), (.42, 2.5)], k, (-3.7, .7, 0)); pipa([(-3.7 + .56 * cos(2 * pi * i / 20), .7 + .56 * sin(2 * pi * i / 20), 2.42) for i in range(20)], .07, mat('tali', '#f3d27a', .7), siklik=True)
    _meja('#d9b184', '#b9875a'); kamera((-1.2, -11.2, 6.4), (.3, -.2, .75), 40); return dict(terang=.1)

def k8s_rumah():
    """Enam rumah kecil dan satu rumah besar bertingkat."""
    _padang()
    for i, x in enumerate((-9.6, -6.6, -3.6, -.6, 2.4)): _rumah_kecil(x, 0, .42, ('#f3e7d3', '#dfeaf2', '#f6e0c8')[i % 3], ('#c25d3c', '#8a4a35', '#b5683f')[i % 3])
    _rumah_kecil(11.4, 0, .42, '#dfeaf2', '#8a4a35'); d, k, g = mat('dinding vila', '#fbf6ea', .7), mat('jendela vila', '#5fa3d0', .1, lapis=1), mat('atap vila', '#36506f', .5, lapis=.3)
    for t, w in enumerate((5.2, 4.8, 4.2)):
        kubus((w, 3.4, 1.9), (6.9, .8, .95 + 2 * t), d, .04); kubus((w + .4, 3.8, .16), (6.9, .8, 1.97 + 2 * t), g, .03)
        for j in range(4): kubus((.62, .08, 1.05), (6.9 + (j - 1.5) * w / 4.3, -.92, 1.0 + 2 * t), k, .02)
    kubus((60, 2.2, .06), (0, -3.6, .02), mat('jalan', '#5a6070', .9, benjol=.2, frek=20), 0); [kubus((1.2, .12, .02), (-14 + 2.6 * i, -3.6, .06), mat('marka', '#f4f1e6', .8), 0) for i in range(13)]
    _pepohonan(); _siang(); kamera((-3.2, -21, 6.6), (1.0, 0, 2.2), 32); return dict(terang=.1)

def _bibit(x, y, z, t):
    h, d = mat('batang', '#5fa04a', .7), mat('daun', '#6fbf57', .55, sss=.1); antara((x, y, z), (x, y, z + t), .05, h)
    n = max(1, round(t / .42))
    for i in range(1, n + 1):
        q = z + t * i / n; [bola(.2, (x + s * .22, y, q), d, (1.25, .55, .16), 20, rot=(0, -s * .5, i * 1.1 * s)) for s in (1, -1)]
def k8s_bibit():
    """Dua bak bibit: kiri hampir sama tinggi, kanan tidak seragam. Rata-rata tingginya sama, 1,5."""
    for x0, H, w in ((-3.1, (1.4, 1.5, 1.6, 1.5, 1.5), '#d97a45'), (3.1, (.5, 2.3, 1.2, 2.8, .7), '#4b83c9')):
        b = mat('bak' + w, w, .55, lapis=.3); kubus((5.2, 1.6, 1), (x0, 0, .5), b, .1); kubus((5.4, 1.8, .16), (x0, 0, 1.0), b, .05); kubus((4.9, 1.35, .1), (x0, 0, 1.07), mat('tanah', '#5b3b24', .95, benjol=.9, frek=14), .03)
        for i, t in enumerate(H): _bibit(x0 + (i - 2) * .95, 0, 1.1, t)
    kubus((16, 4.4, .3), (0, 0, -.15), kayu('papan kebun', '#c98d52', '#965f33', .8, 'X', .5, .15), .05); _padang(z=-.4); _pepohonan(); _siang(); kamera((-1.4, -14.2, 4.6), (0, 0, 1.8), 40); return dict(terang=.1)

def k8s_cokelat():
    """Sebatang cokelat utuh di talenan, dengan pisau di depannya."""
    c = mat('cokelat', '#5a3018', .32, lapis=.5, sss=.05); kubus((8.0, 2.3, .34), (0, .5, .42), c, .06)
    for i in range(12):
        for j in range(3): kubus((.58, .66, .2), (-3.63 + .66 * i, -.26 + .76 * j, .64), c, .08)
    kubus((10.4, 5.2, .24), (0, 0, .12), kayu('talenan', '#d9a566', '#a9743f', .7, 'X', .5, .2), .12); k = mat('kertas emas', '#e2b23c', .25, logam=1); kubus((8.1, 1.0, .03), (.3, 2.45, .26), k, .01, (0, 0, .05))
    profil_ = [(-2.4, -.32), (1.9, -.32), (2.7, .1), (2.4, .22), (-2.4, .22)]; jala('pisau', [(x, y, z) for z in (.3, .36) for x, y in profil_], [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9)] + [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)], mat('baja', '#dfe4ec', .15, logam=1), (.6, -1.75, 0), halus=False); kubus((1.9, .46, .24), (-2.7, -1.8, .38), mat('gagang', '#2d2420', .45, lapis=.3), .1)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-1.6, -9.6, 7.0), (0, .2, .2), 40); return dict(terang=.1)

def k8s_model():
    """Model kayu diagram kotak garis: 2, 6, 9, 14, 20 pada penggaris 0-20."""
    X = lambda v: (v - 10) * .52; kubus((11.6, 1.5, .2), (0, 0, .1), kayu('alas', '#d9a566', '#a9743f', .8, 'X', .45, .3), .06); g = mat('tinta', '#2a2f3d', .8)
    for v in range(21): kubus((.035, .5 if v % 5 == 0 else .28, .01), (X(v), -.5, .205), g, 0)
    for v in range(0, 21, 5): teks(str(v), .38, (X(v), -.98, .16), g, (rad(78), 0, 0), tebal=.004)
    besi = mat('batang', '#c9ced8', .25, logam=1); antara((X(2), .15, 1.5), (X(20), .15, 1.5), .06, besi)
    for v in (2, 20): kubus((.2, .5, 1.5), (X(v), .15, .95), kayu('tiang', '#2f6f8f', '#224f68', .8, 'Z', .5, .3), .04)
    kubus((X(9) - X(6) - .06, .9, 1.1), ((X(6) + X(9)) / 2 - .03, .15, 1.5), _balok('#3f69e8'), .07); kubus((X(14) - X(9) - .06, .9, 1.1), ((X(9) + X(14)) / 2 + .03, .15, 1.5), _balok('#5f86f2'), .07); kubus((.14, 1.0, 1.3), (X(9), .15, 1.5), mat('median', '#f0a02e', .4, lapis=.4), .03)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-2.4, -10.8, 4.6), (0, 0, 1.0), 33); return dict(terang=.1)
def _balok(w): return kayu('balok ' + w, w, campur(w, '#000000', .2), .9, 'X', .45, .3)

def _bola_basket(x, y, z, r):
    bola(r, (x, y, z), mat('kulit bola', '#e07a2c', .65, benjol=.5, frek=14, jarak=.02), seg=64); h = mat('alur', '#2a211c', .8)
    for f in (lambda t: (cos(t), sin(t), 0), lambda t: (0, cos(t), sin(t)), lambda t: (cos(t), .3, sin(t))): P = [Vector(f(2 * pi * i / 48)).normalized() * r * 1.003 for i in range(48)]; pipa([(x + p.x, y + p.y, z + p.z) for p in P], r * .035, h, siklik=True)
def k8s_basket():
    """Dua pemain basket menunggu dipilih di dekat ring."""
    kubus((60, 40, .2), (0, 8, -.1), mat('lapangan', '#c96f4a', .85, benjol=.15, frek=10), 0); g = mat('garis', '#fbf6ea', .8); kubus((60, .12, .02), (0, 3.2, .01), g, 0); pipa([(3.4 + 3 * cos(pi + pi * i / 24), 3.2 + 3 * sin(pi + pi * i / 24), .02) for i in range(25)], .055, g)
    t = mat('tiang', '#3b4660', .5, lapis=.2); antara((3.4, 4.6, 0), (3.4, 4.6, 4.6), .12, t); antara((3.4, 4.6, 4.4), (3.4, 3.7, 4.6), .09, t); kubus((2.6, .1, 1.7), (3.4, 3.6, 4.9), mat('papan pantul', '#f7f9fc', .3, lapis=.4), .03); r = mat('bingkai', '#d9493a', .5)
    for a, b in (((-1, -.72), (1, -.72)), ((-1, .72), (1, .72)), ((-1, -.72), (-1, .72)), ((1, -.72), (1, .72))): antara((3.4 + 1.25 * a[0], 3.53, 4.9 + a[1] * 1.12), (3.4 + 1.25 * b[0], 3.53, 4.9 + b[1] * 1.12), .05, r)
    q = lambda R, z: [(3.4 + R * cos(2 * pi * i / 24), 2.95 + R * sin(2 * pi * i / 24), z) for i in range(24)]; pipa(q(.52, 4.35), .045, r, siklik=True); n = mat('jaring', '#ffffff', .8)
    for s in (1, -1):
        for i in range(12): a = 2 * pi * i / 12; pipa([(3.4 + (.52 - .2 * u) * cos(a + s * .9 * u), 2.95 + (.52 - .2 * u) * sin(a + s * .9 * u), 4.35 - .8 * u) for u in (0, .25, .5, .75, 1)], .014, n)
    pegang = dict(BERDIRI, siku=[(.45, .9), (-.1, .95)], tangan=[(1.0, .75), (-.02, .12)]); _tokoh(-3.4, 0, '#2f62d9', '#24407c', pegang, -.5, 1.25); _tokoh(-.6, .1, '#f0a02e', '#7a4a1a', dict(pegang), -.5, 1.25, rambut='#17130f', kulit='#a86f48')
    _bola_basket(-2.72, -.5, 2.24, .3); _bola_basket(.08, -.4, 2.24, .3); [_bola_basket(x, y, .3, .3) for x, y in ((-5.2, .9), (1.8, -.6), (5.6, .7))]
    for x, y, s in ((-9, 13, 1.9), (9.5, 14, 2), (-1, 18, 2.2), (18, 18, 2.2), (-18, 18, 2.2)): pohon(x, y, 0, s)
    for i in range(24): antara((-23 + 2 * i, 10, 0), (-23 + 2 * i, 10, 2.2), .05, t)
    antara((-24, 10, 2.1), (24, 10, 2.1), .05, t); antara((-24, 10, .9), (24, 10, .9), .04, t); _siang(); kamera((-1.8, -12.6, 3.3), (.3, 0, 2.55), 38); return dict(terang=.1)

# ---------- Matematika 2 Teorema Pythagoras ----------
def _prisma(P, t, m, pos=(0, 0, 0), rot=(0, 0, 0)):
    """Segi banyak P (berlawanan arah jarum jam) setebal t, rebah di bidang xy."""
    n = len(P); return jala('prisma', [(x, y, z) for z in (0, t) for x, y in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, pos, rot, halus=False)
def k8s_lemari():
    """Lemari yang tersangkut di kamar; adegannya dari adegan_lain.py, dibingkai lebih lebar."""
    import adegan_lain; adegan_lain.lain_lemari(); kamera((-4.3, -5.0, 1.45), (.45, .85, 1.18), 38); return dict(terang=.1)
def k8s_segitiga():
    """Tiga segitiga siku-siku kayu, masing-masing diputar ke arah yang berbeda."""
    for (a, b), w, x, y, r in (((3.6, 2.4), '#2f62d9', -5.0, -1.2, 0), ((2.3, 3.5), '#f0a02e', 1.2, -1.0, 2.45), ((3.9, 2.1), '#37a06b', 2.0, .75, -.45)):
        with Kumpul() as g:
            _prisma([(0, 0), (a, 0), (0, b)], .34, _balok(w)); s = mat('siku', '#fffdf7', .6); kubus((.42, .06, .02), (.25, .43, .35), s, 0); kubus((.06, .42, .02), (.43, .25, .35), s, 0)
        induk(g.isi, (x, y, 0), (0, 0, r))
    _meja('#dfe7ea', '#c7d3d8'); kamera((-.6, -9.2, 10.4), (.1, -.25, 0), 38); return dict(terang=.1)
def k8s_tali():
    """Tali lingkar bersimpul dua belas direntangkan pada tiga pasak di lapangan."""
    u = 1.45; A, B, C = Vector((-2.9, -1.6, .28)), Vector((-2.9 + 4 * u, -1.6, .28)), Vector((-2.9, -1.6 + 3 * u, .28)); t, s = mat('tali', '#f4e3b2', .85, benjol=.3, frek=60), mat('simpul', '#d9493a', .5, lapis=.3)
    for p, q, n in ((A, B, 4), (B, C, 5), (C, A, 3)): antara(p, q, .06, t); [bola(.17, tuple(p.lerp(q, i / n)), s, (1, 1, .8), 24) for i in range(n)]
    k = kayu('pasak', '#a8703f', '#6b4123', .6, 'Z')
    for p in (A, B, C): antara((p.x, p.y, 0), (p.x, p.y, .9), .1, k)
    tarik = dict(BERDIRI, siku=[(.45, .95), (.3, .9)], tangan=[(.95, .55), (.85, .5)]); _tokoh(-4.0, -1.5, '#2f62d9', putar=0, pose=tarik, s=1.25); _tokoh(4.1, -1.2, '#f0a02e', '#7a4a1a', dict(tarik), pi, 1.25, rambut='#17130f', kulit='#a86f48')
    _padang(); _pepohonan(); _siang(); kamera((-1.4, -10.6, 7.6), (.1, .25, .5), 34); return dict(terang=.1)
def k8s_bingkai():
    """Dua bingkai jendela bersandar di dinding: satu siku, satu agak miring."""
    _dinding('#dfe8ea', '#c9a27a', 2.2); k = kayu('bingkai', '#b9793f', '#7d4a24', .8, 'X', .45, .25); L, H, d = 4.4, 3.1, .3
    for x0, g in ((-5.1, 0), (.7, .62)):
        Q = [(0, 0), (L, 0), (L + g, H), (g, H)]; q = [(d, d), (L - d, d), (L + g - d - .06, H - d), (g + d - .06, H - d)]
        with Kumpul() as h:
            for i in range(4): j = (i + 1) % 4; _prisma([Q[i], Q[j], q[j], q[i]], .22, k)
        induk(h.isi, (x0, 1.35, 0), (rad(82), 0, 0))
    kn = mat('meteran', '#ffd24a', .35, lapis=.4); silinder(.36, .3, (-.2, -1.0, 0), kn, .06); kubus((2.6, .3, .02), (-1.6, -1.0, .06), mat('pita', '#ffe98a', .5), 0); g = mat('garis', '#2a2f3d', .8); [kubus((.03, .12 if i % 5 else .22, .01), (-2.85 + .125 * i, -1.0, .078), g, 0) for i in range(20)]
    kamera((-1.2, -10.6, 3.1), (.15, 1, 1.55), 35); return dict(terang=.1)
def k8s_roti():
    """Roti tawar persegi dipotong menurut diagonalnya menjadi dua segitiga."""
    kr, r = mat('kulit roti', '#b5702f', .7, benjol=.3, frek=20), mat('roti', '#fbe6bf', .95, benjol=.7, frek=26, jarak=.03); s = 3.7; talenan = kayu('talenan', '#d9a566', '#a9743f', .7, 'X', .5, .2); kubus((8.6, 5.6, .24), (-.3, .1, .12), talenan, .12)
    for x, y, p in ((-2.35, -1.75, 0), (1.75, 2.35, pi)):
        with Kumpul() as g: _prisma([(0, 0), (s, 0), (0, s)], .6, kr); _prisma([(.14, .14), (s - .32, .14), (.14, s - .32)], .03, r, (0, 0, .6))
        induk(g.isi, (x - .15, y - .1, .25), (0, 0, p))
    profil_ = [(-2.4, -.3), (1.9, -.3), (2.7, .1), (2.4, .2), (-2.4, .2)]
    with Kumpul() as g: _prisma(profil_, .06, mat('baja', '#dfe4ec', .15, logam=1), (.6, 0, 0)); kubus((1.9, .46, .24), (-2.7, 0, .04), mat('gagang', '#2d2420', .45, lapis=.3), .1)
    induk(g.isi, (4.9, -.2, .12), (0, 0, 1.4)); _meja('#dfe7ea', '#c7d3d8'); kamera((-1.0, -9.6, 8.6), (.45, 0, .2), 37); return dict(terang=.1)
def k8s_rambu():
    """Rambu beri jalan berbentuk segitiga sama sisi di tepi jalan."""
    s = 3.9; h = s * 3 ** .5 / 2; m, p = mat('merah rambu', '#d42d2a', .4, lapis=.4), mat('putih rambu', '#fbfaf5', .45, lapis=.3); T = [(0, 0), (s / 2, h), (-s / 2, h)]; f = .62; c = 2 * h / 3
    with Kumpul() as g: _prisma(T, .1, m); _prisma([(x * f, c + (y - c) * f) for x, y in T], .03, p, (0, 0, .1))
    induk(g.isi, (1.6, 0, 1.75), (pi / 2, 0, .06)); antara((1.6, .1, 0), (1.6, .1, 4.9), .1, mat('tiang', '#9aa3b2', .35, logam=1))
    kubus((60, 5, .06), (0, 6.4, .02), mat('jalan', '#5a6070', .9, benjol=.2, frek=20), 0); [kubus((1.6, .16, .02), (-22 + 3.4 * i, 6.4, .06), mat('marka', '#f4f1e6', .8), 0) for i in range(14)]
    _tokoh(-2.6, -.2, '#f0a02e', putar=.5, s=1.5, pose=dict(BERDIRI, siku=[(.5, 1.7), (-.1, .95)], tangan=[(.95, 2.3), (-.02, .12)])); _padang(); [pohon(x, y, 0, q) for x, y, q in ((-11, 13, 1.9), (9.5, 14, 1.9), (-3, 18, 2), (19, 17, 2.2))]; [cemara(x, 30, 0, 8) for x in (-24, -12, 4, 14, 26)]; _siang(); kamera((-1.6, -13.2, 2.4), (.2, 0, 2.85), 36); return dict(terang=.1)
def k8s_peta():
    """Maket kota berpetak dengan dua pin; jalan pintasnya garis miring."""
    u = 1.25; kubus((10 * u, 6 * u, .3), (0, 0, -.13), mat('jalan peta', '#eef1f4', .8), .1); random.seed(3)
    for i in range(9):
        for j in range(5):
            x, y = (i - 4) * u, (j - 2) * u; taman = (i, j) in ((3, 2), (6, 1), (1, 3), (7, 3)); kubus((u * .8, u * .8, .1), (x, y, .05), mat('taman' if taman else 'blok', '#8cc47a' if taman else '#d5dbe2', .8), .04)
            if taman: [bola(.17, (x + a, y + b, .3), mat('pohon', '#4f9a55', .8), seg=20) for a, b in ((-.2, .15), (.2, -.1), (0, -.25), (.15, .25))]
            elif 0 < i < 8 or j != 2:
                for a in (-1, 1): h = random.uniform(.12, .4); kubus((u * .32, u * .6, h), (x + a * u * .19, y, .1 + h / 2), mat('gedung%d' % ((i + j + a) % 3), ('#fbf6ea', '#c9dced', '#f3d3b8')[(i + j + a) % 3], .7), .02)
    P, Q = (-3.5 * u, -1.5 * u), (2.5 * u, 1.5 * u)
    for (x, y), w in ((P, '#2f62d9'), (Q, '#d9493a')): m = mat('pin' + w, w, .25, lapis=.8); bubut([(0, 0), (.06, .12), (.34, .95), (.4, 1.25), (.3, 1.5), (0, 1.62)], m, (x, y, .02)); bola(.17, (x, y - .27, 1.27), mat('mata pin', '#ffffff', .4), seg=24)
    antara((P[0], P[1], .75), (Q[0], Q[1], .75), .045, mat('garis pintas', '#f0a02e', .5)); _meja('#c98d52', '#965f33'); kamera((-1.2, -10.6, 8.6), (-.3, -.15, .1), 36); return dict(terang=.1)
def k8s_seluncur():
    """Perosotan di taman bermain: tangga tegak, papan miring, dan tanah mendatar."""
    t, H, L = 1.6, 3.6, 5.2; b, m = mat('besi', '#2f62d9', .4, lapis=.4), mat('perosotan', '#f0a02e', .3, lapis=.6); x0 = -1.9; k = kayu('papan', '#c98d52', '#965f33', .8)
    for y in (-.75, .75):
        for x in (x0 - 1.5, x0): antara((x, y, 0), (x, y, H + (1.2 if x < x0 else 1.0)), .09, b)
        antara((x0 - 1.5, y, H + 1.1), (x0, y, H + .95), .06, b)
    [antara((x0 - 1.5, -.75, .5 + .52 * i), (x0 - 1.5, .75, .5 + .52 * i), .07, b) for i in range(6)]; kubus((1.7, 1.7, .14), (x0 - .75, 0, H - .07), k, .04)
    v = Vector((L, 0, -H)); a = -v.normalized().z; r = (0, math.atan2(H, L), 0); p = Vector((x0, 0, H)) + v / 2; kubus((v.length, 1.5, .1), tuple(p), m, .03, r); [kubus((v.length, .1, .42), (p.x, s * .75, p.z + .16), m, .04, r) for s in (-1, 1)]
    _tokoh(x0 - .75, 0, '#d9493a', s=1.05).location.z += H; _tokoh(4.9, .6, '#37a06b', putar=pi, s=1.25, kulit='#a86f48', rambut='#17130f')
    _padang(); kubus((9.5, 3.4, .06), (.6, 0, .02), mat('pasir', '#ecd9a4', .95, benjol=.4, frek=16), .1); _pepohonan(); _siang(); kamera((-.8, -16.5, 3.4), (.5, 0, 3.0), 34); return dict(terang=.1)
def k8s_kardus():
    """Kardus terbuka dan payung yang belum tentu muat di dalamnya."""
    k = mat('kardus', '#c99a63', .85, benjol=.12, frek=30); P, L, T, t = 5.0, 2.6, 2.3, .09; x0 = -1.6
    for u, p in (((P, L, t), (x0, 0, .05)), ((P, t, T), (x0, -L / 2, T / 2)), ((P, t, T), (x0, L / 2, T / 2)), ((t, L, T), (x0 - P / 2, 0, T / 2)), ((t, L, T), (x0 + P / 2, 0, T / 2))): kubus(u, p, k, .02)
    kubus((P, 1.2, t), (x0, L / 2 + .42, T + .4), k, .02, (rad(45), 0, 0)); kubus((P, 1.2, t), (x0, -L / 2 - .3, T - .52), k, .02, (rad(62), 0, 0)); kubus((1.1, L, t), (x0 - P / 2 - .4, 0, T + .36), k, .02, (0, rad(42), 0)); kubus((1.1, L, t), (x0 + P / 2 + .4, 0, T + .36), k, .02, (0, -rad(42), 0)); kubus((1.1, .02, .3), (x0, -L / 2 - .06, .7), mat('lakban', '#e9d7a8', .5), 0)
    with Kumpul() as g:
        bubut([(0, 0), (.1, 0), (.14, .3), (.36, 1.2), (.4, 2.4), (.26, 3.5), (.07, 3.9), (.05, 4.3), (0, 4.32)], mat('kain payung', '#2f62d9', .6, lapis=.2, benjol=.4, frek=6), (0, 0, 1.1)); antara((0, 0, .2), (0, 0, 1.2), .06, mat('gagang', '#d9a566', .4)); pipa([(0, 0, .25), (0, 0, 0), (.12, 0, -.25), (.42, 0, -.3), (.6, 0, -.05)], .09, mat('gagang', '#d9a566', .4)); silinder(.43, .16, (0, 0, 2.9), mat('pengikat', '#f0a02e', .5), .03)
    induk(g.isi, (6.9, -1.9, .42), (0, rad(-90), rad(-52)))
    _dinding('#dfe8ea', '#c9a27a', 3.4); kamera((-1.4, -12.6, 6.8), (1.0, 0, 1.35), 34); return dict(terang=.1)

# ---------- Matematika 3 Persamaan dan Pertidaksamaan Linear ----------
def k8s_kalimat():
    """Kalimat dari balok: kotak bertanda tanya, tambah, 4, sama dengan, 9."""
    for x, c, w in ((-4.7, '?', '#f0a02e'), (-2.35, '+', '#7f8ba0'), (0, '4', '#2f62d9'), (2.35, '=', '#7f8ba0'), (4.7, '9', '#37a06b')): _balok_angka(x, 0, 0, c, w, 1.75, .05 * (x % 3 - 1))
    _meja(); kamera((-2.0, -12.6, 4.6), (0, 0, .8), 37); return dict(terang=.1)
def k8s_timbangan():
    """Timbangan seimbang: dua kantong dan tiga bola di kiri, sebelas bola di kanan."""
    b, l = mat('besi hijau', '#2f7f78', .4, lapis=.4), mat('kuningan', '#d9a93c', .25, logam=1); kubus((3.4, 1.7, .3), (0, .5, .15), b, .1); bubut([(0, 0), (.42, 0), (.3, .6), (.17, 1.2), (.15, 3.6), (0, 3.7)], b, (0, .5, .3)); antara((-3.5, .5, 3.7), (3.5, .5, 3.7), .12, l); bola(.28, (0, .5, 3.75), l)
    for s in (-1, 1):
        x = 3.4 * s; silinder(1.95, .13, (x, .5, 1.35), l, .05); bubut([(1.95, 0), (2.02, 0), (2.02, .28), (1.95, .28)], l, (x, .5, 1.35))
        for a in (.6, 2.55, 4.7): antara((x, .5, 3.65), (x + 1.95 * cos(a), .5 + 1.95 * sin(a), 1.6), .025, l)
    k, t, m = mat('kantong', '#4b72ee', .9, benjol=.3, frek=22), mat('tali', '#f3d27a', .7), mat('bola berat', '#f0962e', .15, lapis=.9)
    for x, y in ((-4.35, .55), (-3.1, .95)): bubut([(0, 0), (.5, 0), (.66, .35), (.55, .8), (.2, 1.05), (.18, 1.12), (.34, 1.36), (0, 1.3)], k, (x, y, 1.48)); pipa([(x + .22 * cos(2 * pi * i / 12), y + .22 * sin(2 * pi * i / 12), 2.57) for i in range(12)], .045, t, siklik=True)
    [bola(.27, (x, y, 1.75), m, seg=32) for x, y in ((-3.6, -.55), (-2.95, -.35), (-2.35, .05))]
    [bola(.27, (3.4 + dx, .5 + dy, 1.75), m, seg=32) for dy, X in ((-1.0, (-.95, -.32, .32, .95)), (-.1, (-1.3, -.45, .45, 1.3)), (.85, (-.85, 0, .85))) for dx in X]
    _meja('#dfe7ea', '#c7d3d8'); kamera((0, -11.8, 7.2), (0, .3, 1.8), 37); return dict(terang=.1)
def _kado(x, y, u, w, pita, terbuka=False, putar=0):
    with Kumpul() as g:
        m, p = mat('kado' + w, w, .5, lapis=.3), mat('pita' + pita, pita, .4, lapis=.4); h = u * .8
        if terbuka: [kubus(a, q, m, .03) for a, q in (((u, u, .1), (0, 0, .05)), ((u, .1, h), (0, -u / 2, h / 2)), ((u, .1, h), (0, u / 2, h / 2)), ((.1, u, h), (-u / 2, 0, h / 2)), ((.1, u, h), (u / 2, 0, h / 2)))]; kubus((u * .16, .13, h + .01), (0, -u / 2, h / 2), p, .01)
        else:
            kubus((u, u, h), (0, 0, h / 2), m, .05); kubus((u * 1.08, u * 1.08, u * .2), (0, 0, h), m, .05); kubus((u * .16, u * 1.1, u * .21), (0, 0, h), p, .01); kubus((u * 1.1, u * .16, u * .212), (0, 0, h), p, .01); kubus((u * .16, u * 1.02, h), (0, 0, h / 2), p, .01)
            for s in (-1, 1): pipa([(0, 0, h + u * .1), (s * u * .18, 0, h + u * .34), (s * u * .36, 0, h + u * .28), (s * u * .26, 0, h + u * .12), (0, 0, h + u * .1)], u * .035, p)
    return induk(g.isi, (x, y, 0), (0, 0, putar))
def k8s_kado():
    """Kado di dalam kado: dua kotak sudah dibuka, kotak terkecil masih terbungkus."""
    _kado(-3.7, .7, 3.3, '#2f62d9', '#f4f1e6', True, .12); _kado(.55, .2, 2.4, '#37a06b', '#f3d27a', True, -.1); _kado(3.5, -.4, 1.5, '#f0a02e', '#d9493a', False, .2)
    m = mat('kado#2f62d9', '#2f62d9', .5, lapis=.3); kubus((3.55, 3.55, .5), (-3.0, 4.1, 1.7), m, .06, (rad(72), 0, .1)); kubus((2.6, 2.6, .4), (1.7, 3.3, 1.25), mat('kado#37a06b', '#37a06b', .5, lapis=.3), .06, (rad(70), 0, -.15))
    _meja(); kamera((-1.4, -11.6, 6.6), (0, .5, 1.05), 38); return dict(terang=.1)
def k8s_bekal():
    """Tiga baki yang isinya sama: satu kotak bekal dan dua apel."""
    for i in range(3):
        x = (i - 1) * 3.9; kubus((3.4, 2.5, .16), (x, 0, .1), kayu('baki', '#d9a566', '#a9743f', .8, 'X', .45, .3), .1); kubus((1.5, 1.5, .85), (x - .7, .1, .62), mat('bekal', '#2f62d9', .4, lapis=.4), .14); kubus((1.58, 1.58, .22), (x - .7, .1, 1.1), mat('tutup bekal', '#7ea2ff', .4, lapis=.4), .08); _angka('?', .7, (x - .7, -.67, .6))
        for y in (-.45, .5): bubut([(0, .1), (.2, .02), (.4, .12), (.47, .42), (.36, .72), (.14, .76), (0, .66)], mat('apel', '#d23b2f', .3, lapis=.6, ragam=.25, gelap='#e88a3c', frek=2), (x + .85, y, .18)); antara((x + .85, y, .82), (x + .93, y, 1.08), .03, mat('tangkai', '#5b3b24', .8)); bola(.16, (x + 1.05, y, 1.04), mat('daun', '#5fa04a', .6), (1.3, .6, .2), 16)
    _meja('#dfe7ea', '#c7d3d8'); kamera((-1.8, -11.6, 6.0), (0, 0, .5), 37); return dict(terang=.1)
def k8s_wahana():
    """Anak berdiri di dekat tiang pengukur tinggi di pintu masuk komidi putar."""
    p = mat('papan ukur', '#fbf6ea', .6); kubus((.75, .16, 4.4), (.35, .3, 2.2), p, .05); g = mat('garis', '#2a2f3d', .8); [kubus((.5 if i % 5 == 0 else .28, .02, .035), (.2 if i % 5 == 0 else .1, .21, .3 + .19 * i), g, 0) for i in range(21)]
    kubus((3.0, .14, .16), (-.75, .22, 2.85), mat('panah batas', '#d9493a', .5), .03); _tokoh(-1.2, 0, '#2f62d9', s=.94)
    kn, m = mat('kanopi merah', '#d9493a', .5, lapis=.3), mat('kanopi putih', '#fbf6ea', .5, lapis=.3); c = (6.0, 6.0)
    silinder(3.7, .35, (*c, 0), mat('alas wahana', '#2f62d9', .5), .06); silinder(.4, 4.4, (*c, .3), m)
    for i in range(16): a, b = 2 * pi * i / 16, 2 * pi * (i + 1) / 16; jala('kanopi', [(c[0] + 4 * cos(a), c[1] + 4 * sin(a), 4.4), (c[0] + 4 * cos(b), c[1] + 4 * sin(b), 4.4), (*c, 6.3), (c[0] + 4 * cos(a), c[1] + 4 * sin(a), 3.9), (c[0] + 4 * cos(b), c[1] + 4 * sin(b), 3.9)], [(0, 1, 2), (3, 4, 1, 0)], (kn, m)[i % 2], halus=False)
    bola(.3, (*c, 6.4), mat('emas', '#e2b23c', .2, logam=1))
    for i in range(8):
        a = 2 * pi * i / 8 + .2; x, y, z = c[0] + 2.9 * cos(a), c[1] + 2.9 * sin(a), 1.7 + .35 * (i % 2); antara((x, y, .3), (x, y, 4.3), .06, mat('emas', '#e2b23c', .2, logam=1)); w = mat('kuda%d' % (i % 3), ('#fbf6ea', '#c98d62', '#6f7d95')[i % 3], .4, lapis=.4)
        with Kumpul() as k: bola(.5, (0, 0, 0), w, (1.5, .7, .8), 24); antara((.55, 0, .15), (.95, 0, .75), .2, w, .16); bola(.24, (1.1, 0, .8), w, (1.5, .8, .8), 20); [antara((sx * .5, sy * .2, -.2), (sx * .75, sy * .2, -.85), .09, w) for sx in (-1, 1) for sy in (-1, 1)]
        induk(k.isi, (x, y, z), (0, 0, a + pi / 2), .85)
    pg = mat('pagar', '#f0a02e', .5); [antara((x, 1.6, 0), (x, 1.6, 1.3), .08, pg) for x in (-10, -8, -6, -4, -2)]; [antara((-10.5, 1.6, z), (-1.6, 1.6, z), .06, pg) for z in (.6, 1.2)]
    _padang(); kubus((40, 4.4, .06), (0, .4, .0), mat('jalan taman', '#ecd9b4', .95, benjol=.2, frek=16), 0); [pohon(x, y, 0, s) for x, y, s in ((-11, 11, 1.9), (-4, 15, 2), (14, 15, 2.1))]; [cemara(x, 30, 0, 8) for x in (-24, -12, 4, 14, 26)]; _siang(); kamera((-1.6, -12.6, 2.8), (1.0, 0, 2.45), 34); return dict(terang=.1)
def k8s_garis():
    """Jalan setapak bernomor -3 sampai 5; bendera dipasang di patok 1 dan seorang anak berjalan ke kanan."""
    for i, v in enumerate(range(-3, 6)):
        x = (v - 1) * 1.75; w = '#37a06b' if v > 1 else '#8d97a8' if v < 1 else '#d9493a'; kubus((1.5, 1.7, .2), (x, 0, .1), mat('ubin' + w, w, .6, lapis=.2), .08); _angka(str(v).replace('-', '−'), .85, (x, -.35, .215), rot=(0, 0, 0))
    antara((0, .65, .2), (0, .65, 3.2), .06, mat('tiang', '#e8ecf2', .3)); jala('bendera', [(0, .65, 3.15), (1.35, .65, 2.75), (0, .65, 2.35)], [(0, 1, 2)], mat('bendera', '#d9493a', .7), halus=False)
    _tokoh(3.5, .1, '#2f62d9', pose=dict(leher=(.12, 1.9), siku=[(-.3, .95), (.35, 1.0)], tangan=[(-.55, .3), (.85, .5)], lutut=[(.5, -1.0), (.0, -1.1)], kaki=[(.7, -2.15), (-.75, -1.95)]), s=1.1).location.z += .2
    _padang(); _pepohonan(); _siang(); kamera((-1.0, -15.6, 7.0), (.15, .2, 1.05), 34); return dict(terang=.1)
def k8s_laut():
    """Tiang bernomor yang sebagian terendam: burung di 2 dan 5, ikan di -2 dan -5."""
    u = .62; z = lambda v: 3.4 + u * v; air = mat('air', '#4aa8dc', .1, lapis=.6, alfa=.42); kubus((15, 3.4, 3.4), (0, 1.0, 1.7), air, .02); kubus((15, 3.4, .5), (0, 1.0, -.2), mat('pasir', '#e6cf9a', .95, benjol=.5, frek=12), .05)
    kubus((.7, .3, 7.0), (0, -.3, 3.4), kayu('tiang', '#f3ead6', '#d9c7a0', .7, 'Z', .5), .04); g = mat('angka', '#24407c', .7)
    for v in range(-5, 6): kubus((.7, .02, .03), (0, -.46, z(v) - .22), g, 0); teks(str(v).replace('-', '−'), .42, (0, -.47, z(v) + .02), mat('angka nol' if v == 0 else 'angka', '#d9493a' if v == 0 else '#24407c', .7), tebal=.004)
    for v, x in ((2, 2.2), (5, 4.2)):
        w = mat('burung', '#fbf6ea', .7); bola(.34, (x, 0, z(v)), w, (1.7, .8, .8), 24); bola(.22, (x + .55, 0, z(v) + .16), w, seg=24); bubut([(.09, 0), (0, .3)], mat('paruh', '#f0a02e', .5), (x + .74, 0, z(v) + .14), rot=(0, pi / 2, 0)); bola(.035, (x + .68, -.17, z(v) + .22), mat('mata', '#1c1512', .3), seg=12)
        for s in (-1, 1): jala('sayap', [(x - .3, s * .1, z(v) + .15), (x + .3, s * .1, z(v) + .15), (x - .1, s * 1.0, z(v) + .85), (x - .5, s * .9, z(v) + .8)], [(0, 1, 2, 3)], mat('sayap', '#c3cbd8', .7), halus=False)
    for v, x, w in ((-2, -2.2, '#f0962e'), (-5, -4.2, '#d9493a')):
        m = mat('ikan' + w, w, .4, lapis=.4); y = -.95; bola(.38, (x, y, z(v)), m, (1.6, .55, .95), 28); jala('ekor', [(x - .5, y, z(v)), (x - 1.0, y, z(v) + .38), (x - 1.0, y, z(v) - .38)], [(0, 1, 2)], m, halus=False); bola(.06, (x + .38, y - .16, z(v) + .08), mat('mata', '#1c1512', .3), seg=12)
    langit([(-1, '#d9c9a4'), (0, '#e4f2fd'), (.12, '#b5dafa'), (1, '#5b9fe2')], .85); matahari((.45, .6, -.75), 3.0, '#ffe9c4', 3); kubus((160, 90, .2), (0, 38, -.55), mat('pantai', '#ecd9a8', .95, benjol=.25, frek=14), 0); kamera((-1.2, -17.0, 4.6), (0, 0, 3.55), 34); return dict(terang=.1)
def k8s_celengan():
    """Celengan ayam dan empat tumpuk koin yang tingginya bertambah tetap."""
    m = mat('gerabah', '#d2703f', .45, lapis=.4); bola(1.55, (-3.8, .3, 1.5), m, (1.2, 1, .95)); bola(.8, (-2.35, .3, 2.85), m, (1, .95, 1)); bubut([(.2, 0), (0, .5)], mat('paruh', '#f0c23a', .5), (-1.65, .3, 2.8), rot=(0, pi / 2, 0)); [bola(.26, (-2.6 + .32 * i, .3, 3.62 - .06 * i * i), mat('jengger', '#c22f2a', .5, lapis=.3), seg=20) for i in range(3)]; [bola(.09, (-1.95, .3 + s * .62, 3.05), mat('mata', '#1c1512', .3), seg=16) for s in (-1, 1)]; kubus((.75, .12, .05), (-3.9, .3, 2.98), mat('lubang', '#4a2412', .9), .01); [bola(.75, (-5.3, .3 + .28 * j, 2.3 + .25 * abs(j)), m, (.9, .22, 1.1), 24, rot=(0, -.6, 0)) for j in (-1, 0, 1)]; silinder(.9, .3, (-3.8, .3, 0), m, .08)
    k = mat('koin', '#e2b23c', .25, logam=1); random.seed(4)
    for i, n in enumerate((4, 7, 10, 13)): [silinder(.55, .15, (.7 + 1.55 * i + random.uniform(-.03, .03), random.uniform(-.03, .03), .16 * j), k, .03) for j in range(n)]
    _meja(); kamera((-1.6, -13.2, 5.0), (-.25, 0, 1.55), 37); return dict(terang=.1)
def k8s_perahu():
    """Anak-anak mengantre di dermaga, sebuah perahu kecil menunggu."""
    kubus((120, 80, .1), (0, 20, -1.0), mat('danau', '#3f97c4', .08, lapis=.8, benjol=.5, frek=2.5, jarak=.05), 0); d = kayu('dermaga', '#c98d52', '#965f33', .8, 'Y', .5, .15)
    for i in range(14): kubus((.6, 2.4, .16), (-8.6 + .63 * i, 0, .1), d, .02)
    [antara((x, y, -1.4), (x, y, .75), .13, d) for x in (-8, -4.4, -.6) for y in (-1.15, 1.15)]
    for i, (w, c, k, r) in enumerate((('#2f62d9', '#33415c', '#c98d62', '#2a1d18'), ('#37a06b', '#24407c', '#a86f48', '#17130f'), ('#f0a02e', '#7a4a1a', '#c98d62', '#2a1d18'), ('#d9493a', '#33415c', '#a86f48', '#17130f'), ('#7a4fc4', '#24407c', '#c98d62', '#2a1d18'))): _tokoh(-7.6 + 1.45 * i, .1 * (-1) ** i, w, c, s=.95 - .05 * (i % 3), kulit=k, rambut=r).location.z += .18
    with Kumpul() as g: _pakai(k8.k8_perahu, (0, 0, 0))
    induk(g.isi, (4.0, -1.0, -.45), (0, 0, .12), .78); q = kayu('bangku', '#f0dcb4', '#c9a878', .8, 'Y'); [kubus((.45, 1.5, .1), (4.0 + x, -1.0 + .12 * x, .08), q, .02) for x in (-2.2, -.7, .8, 2.3)]
    kubus((160, 30, 1.4), (0, 40, -.7), mat('tepi danau', '#7fb35c', .95, ragam=.3, gelap='#5f9446', frek=1), .4); [pohon(x, 30, 0, 2.4) for x in (-18, -9, 3, 12, 22)]; [cemara(x, 36, 0, 8) for x in (-26, -13, 7, 17, 30)]; _siang(); kamera((-.6, -17.4, 5.8), (-.25, 0, .75), 35); return dict(terang=.1)
