"""Pemandangan pembuka pelajaran Kelas 7, 1440 x 760, satu adegan untuk satu pelajaran. 1 satuan = kira-kira 1 meter."""
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import orang, mobil, sepeda, ban, profil, cakram, cincin, papan_luncur, _jalan, DORONG, KIRI, KANAN
from adegan_kesebangunan import lempeng, lingkar

# ---------- perkakas ----------
WARNA = ('#2f62d9', '#e08a1e', '#2f9e6b', '#d9483b', '#7c4fd0')
TEGAK = dict(leher=(.03, 1.95), siku=((.12, 1.05), (-.1, 1.05)), tangan=((.24, .2), (0, .16)), lutut=((.06, -1.05), (-.03, -1.05)), kaki=((.04, -2.1), (-.05, -2.1)))
TUNJUK = {**TEGAK, 'siku': ((.75, 1.7), (-.1, 1.05)), 'tangan': ((1.55, 2.25), (0, .16)), 'tunduk': .0}
TULIS = {**TEGAK, 'siku': ((.15, 1.0), (.1, 1.0)), 'tangan': ((.95, 1.15), (.85, 1.25)), 'tunduk': .14}
DUDUK = dict(leher=(0, 1.95), siku=((.1, 1.0), (.05, 1.0)), tangan=((.7, .5), (.7, .5)), lutut=((1.05, .05), (1.05, .05)), kaki=((1.05, -1.0), (1.05, -1.0)))
def _siang(arah=(.5, .6, -.75), kuat=3.2, sinar=.7): langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], sinar); matahari(arah, kuat, '#ffe9c4', 2)
def _padang(z=0): kubus((160, 160, .2), (0, 40, z - .1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
def _helai(x0, x1, y0, y1, n, z=0): rumput(x0, x1, y0, y1, n, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.06, .16), z, .015)
def _hutan(P, T=()): [pohon(x, y, 0, s) for x, y, s in P]; [cemara(x, y, 0, t) for x, y, t in T]
def _dalam(): langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((-5, -6, 6), 620, 3, '#ffeed6', (0, 1, 1)); lampu((6, -5, 4), 170, 4, '#dbe8ff', (0, 1, 1))
def _grup(buat, pos, rot=0, s=1):
    with Kumpul() as g: buat()
    return induk(g.isi, pos, (0, 0, rot), s)
def _tokoh(pose, x, y, rot=0, z=0, s=.3, **w): return _grup(lambda: orang(pose, **w), (x, y, z + 2.36 * s), rot, s)   # telapaknya di z; tinggi 1,7 pada s = 0,3
def _aspal(y0, y1, henti=99):
    """Jalan sejajar sumbu x. Lalu lintasnya di kiri: yang ke kanan gambar ada di lajur yang jauh."""
    kubus((90, y1 - y0, .1), (0, (y0 + y1) / 2, -.03), mat('aspal', '#565b66', .95, benjol=.4, frek=30, ragam=.15), 0); g = mat('marka', '#f2efe6', .8)
    for y in (y0 + .18, y1 - .18): kubus((90, .1, .02), (0, y, .025), g, 0)
    [kubus((1.6, .12, .02), (-30 + 3.2 * i, (y0 + y1) / 2, .025), g, 0) for i in range(20) if not henti - .8 < -30 + 3.2 * i < henti + 3.4]
def _motor(baju='#4b5fae', helm='#1f9a7c', cat='#d9372e'):
    c, d = mat('cat motor' + cat, cat, .25, lapis=1), mat('mesin', '#4b505c', .4, logam=.7); ban(-1.45, 0, .62, .62, .26); ban(1.45, 0, .62, .62, .26)
    profil([(-1.9, 1.35), (-1.5, 1.6), (-.3, 1.35), (.35, .95), (.75, 1.9), (1.0, 1.95), (.95, 1.2), (.65, .62), (-.6, .62), (-1.0, 1.05)], .55, c, 0, .08); profil([(1.0, 1.15), (1.5, 1.42), (2.0, 1.15), (1.5, 1.27)], .3, c, 0, .03); kubus((1.5, .5, .2), (-.85, 0, 1.62), mat('jok', '#22242b', .7), .08); kubus((.9, .45, .5), (-.3, 0, .62), d, .1)
    antara((1.45, 0, .62), (.95, 0, 2.0), .07, d); antara((.85, -.45, 2.15), (.85, .45, 2.15), .06, d); antara((-1.9, -.32, .6), (-.3, -.32, .5), .1, mat('knalpot', '#b9bec9', .25, logam=1)); bola(.17, (1.08, 0, 1.78), mat('lampu', '#fff3c8', .1, pijar=.7))
    _grup(lambda: orang(dict(leher=(.35, 1.95), siku=((.95, .95),) * 2, tangan=((1.75, .55),) * 2, lutut=((1.2, -.25),) * 2, kaki=((1.25, -1.35),) * 2), baju=baju, celana='#2c3344', helm=helm, dy=.42), (-.8, 0, 1.95), 0, .7)

# ---------- IPA 4, Gerak dan Gaya ----------
def ipa7_peron():
    """Kereta melaju di samping peron: dua penumpang duduk di dalam, seorang lagi berdiri di peron."""
    p, m = mat('badan kereta', '#eef1f5', .3, lapis=.8), mat('pita', '#d2342c', .35, lapis=.6); dlm = mat('dalam kereta', '#d9cfbd', .8); y = 2.2
    for z, t in ((1.0, 1.0), (3.15, .7)): kubus((40, .16, t), (0, y, z + t / 2 - .1), p, .03)
    kubus((40, .18, .16), (0, y - .01, 1.55), m, .01); kubus((40, 3, .3), (0, y + 1.5, 3.75), p, .12); kubus((40, .1, 3), (0, y + 2.4, 2.2), dlm, 0); kubus((40, 2.6, .1), (0, y + 1.2, .95), mat('lantai kereta', '#8b92a0', .7), 0); kubus((40, 2.4, .5), (0, y + 1.2, .4), mat('bogi', '#33373f', .7), 0)
    for i in range(16): kubus((.42, .17, 1.35), (-17.5 + 2.4 * i, y, 2.55), p, .03)
    for x in (-3.9, -1.5, .9, 3.3, 5.7): kubus((.5, .5, 1.0), (x - .35, y + .75, 1.75), mat('kursi', '#2f62d9', .7), .1)
    _tokoh(DUDUK, -1.35, y + .7, 0, 1.25, .33, **KIRI); _tokoh(DUDUK, 1.05, y + .7, 0, 1.25, .33, baju='#2f9e6b', celana='#33415c'); lampu((0, y + 1, 3.55), 90, 5, '#fff4dc', (0, y + 1, 0))
    kubus((60, 7, 1.0), (0, -2.0, .4), mat('peron', '#cfc7b8', .9, benjol=.15, frek=14, ragam=.3, gelap='#bbb2a2'), .04); kubus((60, .34, .02), (0, .95, .91), mat('garis kuning', '#f0b429', .8), 0)
    _tokoh(TEGAK, 3.4, -.1, 2.3, .9, .32, **KANAN); kubus((.5, .3, .62), (3.95, .05, 1.22), mat('koper', '#7c4fd0', .5, lapis=.3), .08); antara((3.95, .05, 1.5), (3.95, .05, 1.85), .03, mat('gagang', '#59606e', .4))
    for x in (-5.4, 6.6): antara((x, .3, .9), (x, .3, 5), .09, mat('tiang', '#2f6f8f', .5))
    kubus((60, 40, .2), (0, 24, -.1), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); _hutan(((-9, 14, 2.6), (0, 17, 2.8), (9, 14, 2.5))); _siang((.35, .8, -.6), 2.9); kamera((-1.6, -7.4, 2.75), (.3, 1, 2.05), 34); return dict(terang=.12)
def ipa7_motor():
    """Motor di jalan kota, melewati rambu batas kelajuan 50."""
    _padang(); _aspal(-2.6, 2.6); [kubus((90, 1.5, .24), (0, y, .06), mat('trotoar', '#d6cfc2', .9, benjol=.2, frek=8), .03) for y in (3.4,)]; _grup(_motor, (-1.1, 1.2, .02), 0, .5); _grup(lambda: mobil(0, 0, '#2f62d9', 1.08), (4.1, -1.3, .02), pi)
    x = 1.75; antara((x, 3.0, .1), (x, 3.0, 2.8), .045, mat('tiang rambu', '#9aa2b0', .35, logam=.8)); [cakram(x, 2.95 - .012 * i, 2.9, r, .05, mat('rambu' + w, w, .5), .01) for i, (r, w) in enumerate(((.56, '#d92d20'), (.44, '#fbfaf5')))]; teks('50', .46, (x, 2.86, 2.9), mat('angka rambu', '#17191f', .7), tebal=.004)
    for x, w, a in ((-9.5, '#f3e7d3', '#c25d3c'), (-2.2, '#dfe9ef', '#6d7f94'), (6.6, '#f5dcc0', '#a9523a')): rumah(x, 8.6, 0, 5.6, 4.2, 2.9, w, a)
    _hutan(((-6, 6, .95), (3.3, 6.2, 1.0), (10.4, 6.4, 1.1), (-13, 12, 2), (13, 14, 2.2)), ((1.5, 14, 6), (-6, 15, 7))); _siang(); kamera((-2.6, -7.2, 2.5), (.45, 1, 1.35), 38); return dict(terang=.1)
def ipa7_jalan_lurus():
    """Orang berjalan di jalan taman yang lurus, dengan bangku di depannya."""
    _padang(); kubus((90, 1.9, .08), (0, 0, 0), mat('jalan taman', '#d9c8a4', .95, benjol=.5, frek=12, ragam=.4, gelap='#c4b086'), .02); [kubus((90, .16, .14), (0, y, .02), mat('tepi jalan', '#b9b1a3', .9, benjol=.2), .03) for y in (-1.03, 1.03)]
    _tokoh(_jalan(.13), -1.9, 0, 0, .04, .32, baju='#2f6fd0', celana='#33415c'); k = kayu('bangku', '#c98a4b', '#8e5a2c', 1, 'X', .5, .2); b = mat('besi', '#3a3f4a', .5, logam=.6)
    for x in (2.9,):
        [kubus((1.9, .13, .05), (x, 1.62 + .17 * i, .5), k, .02) for i in range(3)]; [kubus((1.9, .05, .13), (x, 2.12, .72 + .18 * i), k, .02) for i in range(2)]; [antara((x + d, y, 0), (x + d, y, h), .035, b) for d in (-.8, .8) for y, h in ((1.62, .5), (2.14, 1.0))]
    for x in (-5.4, .3, 6.0): antara((x, 1.6, 0), (x, 1.6, 2.7), .05, b); bola(.2, (x, 1.6, 2.85), mat('bola lampu', '#fff8e6', .4, pijar=.4))
    for i in range(7): kubus((.26, .11, .012), (-2.75 - .55 * i, .12 if i % 2 else -.12, .045), mat('jejak', '#b59f74', 1), .005)
    _helai(-9, 9, -4.6, -1.15, 16000); _helai(-9, 9, 1.15, 5, 12000); _hutan(((-8, 8, 1.5), (-2.4, 9.5, 1.7), (4.6, 8.4, 1.5), (10, 11, 2), (-14, 14, 2.3)), ((-5, 18, 6), (1.6, 19, 7), (8, 19, 6), (15, 20, 7))); _siang(); kamera((-.9, -7.2, 2.2), (.2, .8, 1.05), 36); return dict(terang=.1)
def ipa7_lampu_hijau():
    """Lampu lalu lintas menyala hijau; motor dan mobil mulai melaju dari garis henti."""
    _padang(); _aspal(-3.6, 3.2, 1.1); g = mat('marka', '#f2efe6', .8); kubus((.3, 6.4, .022), (1.1, -.2, .027), g, 0); [kubus((1.7, .42, .022), (2.7, -3.0 + .8 * i, .027), g, 0) for i in range(8)]
    _grup(_motor, (-.35, -1.7, .02), 0, .5); _grup(lambda: mobil(0, 0, '#e08a1e', 1.08), (-1.5, 1.25, .02)); h = mat('kotak lampu', '#23262e', .5, lapis=.3); x = 1.5; antara((x, 3.8, 0), (x, 3.8, 3.0), .07, mat('tiang lampu', '#59606e', .4, logam=.7)); kubus((.56, .4, 1.5), (x, 3.75, 3.55), h, .08)
    for i, (w, p) in enumerate((('#4a1a18', 0), ('#4d3c14', 0), ('#35e06f', 4))): cakram(x, 3.52, 4.0 - .45 * i, .17, .04, mat(f'lampu {i}', w, .3, pijar=p), .01); kubus((.44, .16, .04), (x, 3.46, 4.2 - .45 * i), h, .015)
    kubus((90, 1.6, .2), (0, 4.2, .05), mat('trotoar', '#d6cfc2', .9, benjol=.2, frek=8), .03)
    for i, (w, t, l) in enumerate((('#e6c9a5', 5.6, 5), ('#b7cbd8', 7.4, 4.4), ('#e9ddc8', 5.0, 5.4), ('#d8a98f', 6.6, 4.6), ('#c5d3bd', 5.4, 5))):
        x = -11.5 + 5.6 * i; kubus((l, 4, t), (x, 11, t / 2), mat('gedung' + w, w, .85, benjol=.1, frek=16), .06); [kubus((.8, .06, 1.0), (x + dx * 1.35, 8.98, 1.3 + 1.7 * dz), mat('jendela', '#48617c', .1, lapis=1), .03) for dx in (-1, 0, 1) for dz in range(int((t - .6) // 1.7))]
    _hutan(((-4.6, 6.4, 1.05), (5, 6.4, 1.1), (-10.5, 6.6, 1.1), (10.6, 6.8, 1.2))); _siang(); kamera((3.7, -8.6, 2.6), (.1, .8, 1.65), 36); return dict(terang=.1)
def ipa7_tambang():
    """Dua tim tarik tambang di lapangan; pita merahnya tepat di tengah."""
    _padang(); h = 1.02; m = mat('tali', '#d8bd8a', .9, benjol=.8, frek=9, jarak=.05); antara((-4.9, 0, h), (4.9, 0, h), .045, m); A = dict(leher=(-1.05, 1.72), tunduk=.10, siku=((.0, 1.0), (.2, 1.05)), tangan=((.95, 1.35), (1.65, 1.35)), lutut=((1.0, -.62), (.45, -.95)), kaki=((1.75, -1.88), (.95, -1.98)))
    K = (('#2f6fd0', '#2a1d18', '#c98d62', False), ('#2f6fd0', '#17130f', '#b97b52', True), ('#2f6fd0', '#4a2f1e', '#d39a6c', False))
    for s in (-1, 1):
        for i, (b, r, k, q) in enumerate(K): _grup(lambda: orang(A, baju=b if s < 0 else '#e08a1e', celana='#33415c' if s < 0 else '#4a3a63', rambut=r, kulit=k, kuncir=q if s < 0 else i == 0, arah=-s), (s * (1.75 + 1.25 * i), 0, h - 1.35 * .33), 0, .33)
    t = mat('pita', '#d92d20', .7); kubus((.12, .16, .16), (0, 0, h), t, .03); [kubus((.08, .02, .36), (d, -.09, h - .23), t, .01, (0, r, 0)) for d, r in ((-.05, .2), (.05, -.2))]; kubus((.1, 2.4, .012), (0, 0, .012), mat('kapur', '#fbfaf5', .9), 0)
    _helai(-8, 8, -4, 4, 26000); _hutan(((-8.5, 9, 1.8), (-2.5, 12, 2), (4.5, 10, 1.7), (10, 12, 2.1), (-15, 16, 2.4), (17, 17, 2.4)), ((-6, 20, 7), (1, 21, 6), (8, 21, 8))); b = [mat('bendera' + w, w, .7) for w in WARNA]
    T = [(-9 + 18 * i / 30, 6, 3.3 - .5 * sin(pi * (i % 10) / 10)) for i in range(31)]; pipa(T, .015, mat('benang', '#f4f4f0', .8)); [jala('segitiga', [(x - .2, y, z), (x + .2, y, z), (x, y, z - .45)], [(0, 1, 2)], b[i % 5], halus=False) for i, (x, y, z) in enumerate(T)]
    [antara((x, 6, 0), (x, 6, 3.35), .05, mat('tiang', '#f4f4f0', .5)) for x in (-9, -3, 3, 9)]; _siang(); kamera((-1.4, -10.2, 2.9), (0, .4, 1.2), 34); return dict(terang=.1)
def _mangga(x, y, z, s=.2, rot=.2): bola(s, (x, y, z), mat('mangga', '#e9a52c', .4, lapis=.4, ragam=.7, gelap='#7fa03a', frek=2), (.82, .78, 1.15), 32, rot=(0, rot, 0))
def ipa7_mangga():
    """Pohon mangga; satu buah lepas dari dahan dan sedang jatuh."""
    _padang(); b = kayu('batang mangga', '#8a6242', '#5d4029', 1.2, 'Z', .85, 0); pipa([(-1.7, 1, -.2), (-1.65, 1, 1.4), (-1.8, 1, 4.2)], .26, b); [pipa([(-1.75, 1, 1.9), (a, 1, 2.7), (c, .9, 3.3)], .12, b) for a, c in ((-.6, .7), (-2.7, -3.6))]; d = mat('daun mangga', '#4f8f42', .8, benjol=.9, frek=4, jarak=.15, ragam=.7, gelap='#356b30', frek2=1.5)
    for x, y, z, r in ((-1.8, 1.3, 4.3, 1.6), (-.2, 1.2, 4.0, 1.25), (-3.4, 1.2, 3.9, 1.3), (1.1, 1.1, 3.75, .85), (-2.6, .5, 3.6, .9), (-.9, .5, 3.6, .9)): bola(r, (x, y, z), d, (1.05, 1, .78), 40, goyang=.2, frek=2.2)
    for x, y, z in ((-3.95, .1, 2.8), (-3.05, -.3, 2.55), (-2.75, -.2, 2.95), (-1.15, -.3, 2.6), (-.85, -.35, 2.95), (.1, -.1, 2.8), (1.5, .3, 2.75)): antara((x, y, z + .2), (x, y + .1, z + .75), .014, b); _mangga(x, y, z)
    _mangga(.75, -.1, 1.72, .21, .5); [antara((.75 + dx, -.1, 2.12), (.75 + dx, -.1, 2.12 + l), .011, mat('garis gerak', '#fffdf7', .8, pijar=.3)) for dx, l in ((-.12, .3), (0, .45), (.12, .3))]
    k = kayu('keranjang', '#c99a5b', '#94683a', 2.4, 'X', .8, 0); wadah(.42, .42, .04, k, (2.55, -.9, 0), bibir=.05); [_mangga(2.55 + .2 * cos(a), -.9 + .2 * sin(a), .42, .17, a) for a in (0, 2.1, 4.2)]; _tokoh(TUNJUK, 2.9, .3, pi, 0, .32, **KIRI)
    _helai(-7, 7, -4.4, 5, 30000); _hutan(((7.4, 9, 1.7), (3.2, 12, 1.9), (12, 14, 2.2), (-9, 12, 2.2)), ((0, 20, 7), (6, 21, 6), (-5, 20, 6))); _siang((.55, .55, -.7)); kamera((.6, -9.2, 2.1), (-.1, .5, 1.85), 36); return dict(terang=.12)
def ipa7_lemari():
    """Lemari kayu yang didorong di lantai kamar."""
    for j in range(12):
        x = -9
        while x < 9: w = random.uniform(1.6, 3); kubus((w - .015, .485, .1), (x + w / 2, -2.8 + .5 * j, -.05), kayu(f'papan {random.randint(0, 2)}', random.choice(('#d2a066', '#c99457')), '#a87843', .9, 'X', .4, .3), .01); x += w
    kubus((24, .2, 6), (0, 2.6, 3), mat('dinding', '#dfe8e4', .95, benjol=.08, frek=18), 0); kubus((24, .06, .22), (0, 2.47, .11), mat('lis', '#fbfaf5', .6), .02); k = kayu('lemari', '#b9783f', '#80502a', 1.1, 'Z', .42, .3); k2 = kayu('pintu', '#c98a4e', '#935f33', 1.1, 'Z', .42, .3); e = mat('gagang', '#d8a23a', .2, logam=1); X = 1.1
    kubus((1.75, .85, 2.35), (X, .5, 1.25), k, .03); kubus((1.9, .95, .1), (X, .48, 2.46), k, .03); [kubus((.8, .05, 1.55), (X + s * .42, .06, 1.52), k2, .03) for s in (-1, 1)]; [kubus((.56, .03, 1.2), (X + s * .42, .03, 1.52), k, .03) for s in (-1, 1)]; [bola(.045, (X + s * .09, 0, 1.45), e) for s in (-1, 1)]; kubus((1.62, .05, .42), (X, .06, .42), k2, .03); [bola(.045, (X + s * .4, 0, .42), e) for s in (-1, 1)]; [kubus((.12, .12, .1), (X + s * .78, .2, .04), k, .02) for s in (-1, 1)]
    P = dict(leher=(.75, 1.75), tunduk=.02, siku=((1.35, 1.45), (1.45, 1.6)), tangan=((2.1, 1.75), (2.15, 1.95)), lutut=((.55, -1.0), (-.55, -.95)), kaki=((.35, -2.05), (-1.35, -1.8))); _tokoh(P, -.5, .45, 0, 0, .34, **KANAN)
    kubus((1.7, .08, 1.35), (-3.1, 2.46, 2.35), mat('langit jendela', '#cfe6f7', .3, pijar=.8), 0); [kubus(u, p, mat('kusen', '#fbfaf5', .5), .02) for u, p in (((1.9, .14, .1), (-3.1, 2.44, 3.05)), ((1.9, .2, .1), (-3.1, 2.42, 1.65)), ((.1, .14, 1.45), (-3.98, 2.44, 2.35)), ((.1, .14, 1.45), (-2.22, 2.44, 2.35)), ((.05, .12, 1.4), (-3.1, 2.44, 2.35)))]
    kubus((.9, .05, .68), (3.6, 2.47, 2.2), kayu('pigura', '#8e5a2c', '#6a4122', 1, 'X'), .02); kubus((.76, .06, .54), (3.6, 2.45, 2.2), mat('gambar', '#8cc3f2', .8), 0); jala('bukit', [(3.24, 2.41, 1.94), (3.96, 2.41, 1.94), (3.7, 2.41, 2.25), (3.5, 2.41, 2.1)], [(0, 1, 2, 3)], mat('bukit', '#5f9a4a', .9), halus=False)
    bubut([(0, 0), (.24, 0), (.3, .5), (.26, .5), (.24, .44), (0, .44)], mat('pot', '#c96a45', .8), (3.5, 1.7, 0)); [bola(.34, (3.5 + .26 * cos(a), 1.7 + .26 * sin(a), .95 + .12 * sin(3 * a)), mat('daun', '#4f9f4a', .5, ragam=.3), (.32, .12, 1), 24, rot=(.5 * sin(a), .55 * cos(a), a)) for a in [2 * pi * i / 9 for i in range(9)]]; _dalam(); kamera((-.5, -6.6, 2.0), (.15, .5, 1.3), 36); return dict(terang=.12)
def _troli(isi):
    """Kereta belanja menghadap kanan, panjang 1; gagangnya di x = -0,55 dan z = 1."""
    b = mat('kawat', '#aeb5c2', .25, logam=1); a = lambda t: (-.42 - .02 * t, .52 + .04 * t, .24 + .05 * t)   # t: 0 dasar, 1 bibir keranjang
    def cincin4(t): x0, x1, w = a(t); z = .45 + .45 * t; P = [(x0, -w, z), (x1, -w, z), (x1, w, z), (x0, w, z)]; [antara(P[i], P[(i + 1) % 4], .014 if t in (0, 1) else .007, b, tumpul=0) for i in range(4)]
    [cincin4(i / 6) for i in range(7)]; (x0, x1, w0), (X0, X1, w1) = a(0), a(1)
    for i in range(13): q = i / 12; [antara((x0 + (x1 - x0) * q, s * w0, .45), (X0 + (X1 - X0) * q, s * w1, .9), .007, b, tumpul=0) for s in (1, -1)]
    for i in range(6): q = i / 5; [antara((x, w0 * (2 * q - 1), .45), (X, w1 * (2 * q - 1), .9), .007, b, tumpul=0) for x, X in ((x0, X0), (x1, X1))]; antara((x0, w0 * (2 * q - 1), .45), (x1, w0 * (2 * q - 1), .45), .007, b, tumpul=0)
    for s in (1, -1): antara((x0, s * .24, .45), (-.38, s * .24, .16), .016, b); antara((-.38, s * .24, .16), (.46, s * .24, .16), .016, b); antara((X0, s * .28, .9), (-.58, s * .28, 1.02), .016, b); [cakram(x, s * .24 - .02, .075, .075, .045, mat('roda troli', '#2a2c34', .6), .015) for x in (-.36, .44)]
    antara((-.58, -.29, 1.02), (-.58, .29, 1.02), .028, mat('pegangan', '#d9483b', .4))
    if isi:
        random.seed(6)
        for lapis in range(4):
            for i in range(4):
                for j in range(2): w = random.choice(WARNA + ('#f0c14a', '#f4efe4')); h = random.uniform(.13, .2); kubus((.2, .19, h), (-.3 + .235 * i, -.12 + .23 * j, .47 + .15 * lapis + h / 2), mat('dus' + w, w, .6), .015, (0, 0, random.uniform(-.2, .2)))
def ipa7_troli():
    """Dua kereta belanja di lorong toko: yang kiri kosong, yang kanan penuh."""
    kubus((40, 30, .1), (0, 4, -.05), mat('lantai toko', '#e9e6de', .25, lapis=.5), 0); [kubus((40, .012, .004), (0, -5 + 1.0 * i, .001), mat('nat', '#cfcac0', .8), 0) for i in range(9)]; [kubus((.012, 12, .004), (-8 + 1.0 * i, 0, .001), mat('nat', '#cfcac0', .8), 0) for i in range(17)]
    r = mat('rak', '#f4f4f0', .5); kubus((16, .1, 3.2), (0, 3.1, 1.6), mat('punggung rak', '#d5dbe2', .8), 0); random.seed(3)
    for z in (.12, .82, 1.5, 2.18): 
        kubus((16, .7, .06), (0, 2.75, z), r, .01); kubus((16, .02, .1), (0, 2.39, z), mat('label rak', '#e9b43c', .6), 0); x = -6.4
        while x < 6.4:
            n = random.randint(3, 5); w = random.choice(WARNA + ('#f0c14a', '#e7e0d0', '#4fb0c6')); l, h = random.uniform(.2, .3), random.uniform(.34, .54); bulat = random.random() < .4; m = mat('barang' + w, w, .45, lapis=.3); t = mat('tutup barang', '#fbfaf5', .5)
            for i in range(n): X = x + (l + .03) * i; (silinder(l / 2, h, (X, 2.6, z + .03), m, .02, seg=28), silinder(l / 2.3, .04, (X, 2.6, z + .03 + h), t, .01, seg=28)) if bulat else (kubus((l, .3, h), (X, 2.6, z + .03 + h / 2), m, .015), kubus((l * .7, .31, h * .3), (X, 2.595, z + .03 + h * .6), t, .005))
            x += (l + .03) * n + .08
    P = dict(leher=(.3, 1.95), siku=((.75, 1.2), (.75, 1.2)), tangan=((1.5, .95), (1.5, .95)), lutut=((.45, -.98), (-.3, -1.0)), kaki=((.5, -2.05), (-.8, -1.95))); Q = {**P, 'leher': (.75, 1.8), 'siku': ((1.2, 1.3), (1.2, 1.3)), 'tangan': ((1.85, 1.0), (1.85, 1.0)), 'lutut': ((.4, -.98), (-.5, -.95)), 'kaki': ((.2, -2.05), (-1.35, -1.8))}
    _tokoh(P, -2.75, 0, 0, 0, .33, **KIRI); _grup(lambda: _troli(False), (-1.68, 0, 0)); _tokoh(Q, .95, 0, 0, 0, .33, **KANAN); _grup(lambda: _troli(True), (2.14, 0, 0)); _dalam(); lampu((0, -1, 5), 260, 6, '#ffffff', (0, 1, 0)); kamera((-.3, -6.6, 1.95), (.1, .5, 1.15), 37); return dict(terang=.1)
def ipa7_luncur():
    """Dua anak di papan luncur saling menempelkan tangan, siap mendorong."""
    _padang(); kubus((24, 6.4, .1), (0, .6, -.02), mat('lantai taman', '#cfc9be', .9, benjol=.2, frek=9, ragam=.3, gelap='#bcb5a8'), .03); [kubus((.03, 6.4, .01), (-10 + 2 * i, .6, .032), mat('celah', '#a39c90', 1), 0) for i in range(11)]; [kubus((24, .03, .01), (0, -1.6 + 1.6 * i, .032), mat('celah', '#a39c90', 1), 0) for i in range(4)]
    s = .34
    for x, a, w in ((-2.34 * s, 1, KIRI), (2.34 * s, -1, {**KANAN, 'baju': '#2f6fd0'})): _grup(lambda: (papan_luncur(0, 0, w['baju']), _grup(lambda: orang(DORONG, arah=a, **w), (0, 0, 3.08))), (x, 0, .03), 0, s)
    k = kayu('tepi', '#c98a4b', '#8e5a2c', 1, 'X', .5, .2); [(kubus((3.2, .5, .1), (x, 3.0, .5), k, .03), [kubus((.14, .42, .46), (x + d, 3.0, .24), mat('kaki bangku', '#8b92a0', .7), .03) for d in (-1.3, 1.3)]) for x in (-4.2, 4.4)]
    jala('tanjakan', [(5.0, y, 0) for y in (.6, 2.4)] + [(7.6, y, 0) for y in (.6, 2.4)] + [(7.6, y, 1.1) for y in (.6, 2.4)], [(0, 1, 5, 4), (0, 4, 2), (1, 3, 5), (2, 4, 5, 3)], mat('tanjakan', '#2f8f8a', .6), halus=False); _helai(-9, 9, 3.9, 8, 14000)
    _hutan(((-7.2, 7.6, 1.6), (-1.4, 9, 1.8), (5.4, 8, 1.6), (11, 11, 2), (-13, 13, 2.2)), ((-4.5, 18, 6), (2, 19, 7), (8.5, 19, 6))); _siang(); kamera((-.8, -5.9, 1.75), (0, .5, 1.12), 38); return dict(terang=.1)

# ---------- Matematika 5, Kesebangunan ----------
def _foto(l, pos, rot=(0, 0, 0)):
    """Foto 5 x 4 berbingkai selebar l; bolanya bulat di setiap ukuran."""
    def buat():
        f = lambda n, w, P, y: lempeng(P, .01, mat('foto ' + n, w, .7), (0, y, 0), (pi / 2, 0, 0), tumpul=0); B = lambda x0, x1, z0, z1: [(x0, z0), (x1, z0), (x1, z1), (x0, z1)]
        kubus((5.7, .22, 4.7), (0, .16, 0), kayu('bingkai', '#8e5a2c', '#63401f', .8, 'X', .4, .3), .08); f('tepi', '#fbfaf5', B(-2.62, 2.62, -2.12, 2.12), .03); f('langit', '#a9d6f7', B(-2.5, 2.5, -2, 2), .01); f('matahari', '#ffd45c', lingkar(-1.6, 1.25, .34), -.005)
        f('gunung', '#8ea8c0', [(-2.5, -.4), (-1.2, .9), (-.3, -.1), (.9, 1.35), (2.5, -.4)], -.01); f('salju', '#ffffff', [(.55, .98), (.9, 1.35), (1.2, 1.02), (.95, .86), (.78, 1.0)], -.016); f('rumput', '#86b862', B(-2.5, 2.5, -2, -.35), -.02); f('rumah', '#f6ead4', B(.35, 1.75, -.75, .15), -.03); f('atap', '#c25d3c', [(.2, .15), (1.9, .15), (1.05, .75)], -.035); f('pintu', '#7a5638', B(.9, 1.2, -.75, -.25), -.04)
        f('batang', '#7a5638', B(-1.85, -1.65, -.8, -.1), -.03); f('daun', '#4f8f42', lingkar(-1.75, .2, .55), -.035); f('bola', '#d9483b', lingkar(-.4, -1.2, .42), -.04)
    with Kumpul() as g: buat()
    return induk(g.isi, pos, rot, l / 5.7)
def mtk7_foto_dinding():
    """Foto kecil di meja dan cetakan besarnya di dinding; bentuknya sama, yang besar tiga kali."""
    kubus((40, .3, 20), (0, 3, 6), mat('dinding', '#e4ece8', .95, benjol=.08, frek=16), 0); kubus((9.5, 2.0, .16), (0, 1.75, -.08), kayu('meja', '#c98a4e', '#935f33', 1, 'X', .42, .3), .04); kubus((9.1, 1.8, 2), (0, 1.8, -1.15), mat('lemari meja', '#f7f4ec', .5), .04); [bola(.06, (x, .84, -.7), mat('gagang', '#d8a23a', .2, logam=1)) for x in (-3, 0, 3)]; [kubus((.02, .02, 1.6), (x, .895, -1.1), mat('celah', '#cfc9bd', .8), 0) for x in (-1.5, 1.5)]
    _foto(3.9, (.75, 2.72, 2.35)); _foto(1.3, (-2.75, 1.45, .55), (-.16, 0, .22)); bubut([(0, 0), (.3, 0), (.42, .35), (.2, .8), (.26, .95), (.2, .95), (.15, .8), (0, .75)], mat('vas', '#2f8f8a', .25, lapis=.8), (3.6, 1.75, 0)); random.seed(2)
    for i in range(7): a = 2 * pi * i / 7; q = (3.6 + .4 * cos(a), 1.75 + .3 * sin(a), 1.55 + .22 * sin(2 * a)); antara((3.6, 1.75, .8), q, .018, mat('tangkai', '#4f8a45', .7)); bola(.14, q, mat('bunga' + str(i % 3), ('#f0a02e', '#e0669a', '#fbfaf5')[i % 3], .6), (1, 1, .7), 20)
    for i, w in enumerate(('#d9483b', '#2f62d9')): kubus((1.1 - .1 * i, .75, .17), (-4.0 + 5.7, 1.5, .085 + .17 * i), mat('buku' + w, w, .5), .02, (0, 0, .1 - .25 * i))
    _dalam(); kamera((-.7, -7.6, 2.05), (.1, 2, 1.82), 40); return dict(terang=.1)

# ---------- Matematika 6, Data dan Diagram ----------
def data_jalan():
    """Siswa mencatat kendaraan yang lewat di depan sekolah."""
    from adegan_data7 import _bus, _truk
    _padang(); _aspal(-1.2, 5.0); kubus((90, 2.2, .22), (0, -2.3, .03), mat('trotoar', '#d6cfc2', .9, benjol=.2, frek=8), .03); kubus((90, 1.4, .22), (0, 5.8, .03), mat('trotoar', '#d6cfc2', .9, benjol=.2, frek=8), .03)
    _grup(lambda: mobil(0, 0, '#d9483b', 1.05), (1.6, .35, .02), pi); _grup(lambda: (sepeda(0, 0), _grup(lambda: orang(dict(leher=(1.0, 1.75), tunduk=.15, siku=((1.35, .7),) * 2, tangan=((2.1, .35),) * 2, lutut=((1.0, -.75), (.75, -.35)), kaki=((.6, -1.9), (.75, -1.3))), baju='#7c4fd0', celana='#33415c'), (-.5, 0, 2.08), 0, .66)), (4.95, .3, .02), pi, .5)
    _grup(_bus, (-3.9, 3.4, .02), 0, .86); _grup(_truk, (4.6, 3.4, .02), 0, .72)
    s = mat('sekolah', '#f3e2c4', .85, benjol=.1, frek=18); kubus((17, 4, 3.6), (0, 11.5, 1.8), s, .05); kubus((17.8, 4.8, .3), (0, 11.5, 3.75), mat('atap sekolah', '#b9523a', .7), .08); kubus((4, 1, 4.6), (0, 9.3, 2.3), s, .05); jala('puncak', [(-2.3, 8.7, 4.6), (2.3, 8.7, 4.6), (0, 8.7, 5.9), (-2.3, 10, 4.6), (2.3, 10, 4.6), (0, 10, 5.9)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], mat('atap sekolah', '#b9523a', .7), halus=False); teks('SEKOLAH', .62, (0, 8.77, 3.95), mat('tulisan', '#24407c', .7), tebal=.02)
    [kubus((1.3, .06, 1.3), (x, 9.47, 2.0), mat('jendela', '#48617c', .1, lapis=1), .03) for x in (-7.4, -5.4, -3.4, 3.4, 5.4, 7.4)]; antara((-7, 7, 0), (-7, 7, 5.2), .05, mat('tiang', '#eceff4', .4, logam=.5)); kubus((1.3, .03, .45), (-6.3, 7, 4.9), mat('merah', '#d92d20', .7), 0); kubus((1.3, .03, .45), (-6.3, 7, 4.45), mat('putih', '#fbfaf5', .7), 0)
    _tokoh(TULIS, -1.7, -2.3, .9, .14, .33, **KIRI); _grup(lambda: (kubus((.3, .02, .4), (0, 0, 0), kayu('papan jalan', '#b9783f', '#80502a', 1, 'Z'), .01), kubus((.25, .012, .33), (0, -.015, -.01), mat('kertas', '#fffdf5', .8), 0)), (-1.42, -1.98, 1.3), .9); _hutan(((-10.5, 8, 1.5), (9.8, 8, 1.4)), ()); _siang(); kamera((-2.2, -9.8, 3.5), (.2, 2, 1.35), 35); return dict(terang=.12)
def data_kantin():
    """Kantin sekolah: penjual es jeruk di belakang meja penuh gelas."""
    kubus((40, .3, 14), (0, 3.4, 4), mat('dinding', '#f3e2c4', .95, benjol=.08, frek=16), 0); kubus((40, 16, .1), (0, 0, -.05), mat('lantai', '#c9b8a0', .7, ragam=.1), 0); k = kayu('meja kantin', '#c98a4e', '#935f33', 1, 'X', .42, .3); kubus((6.4, 1.1, .1), (0, 0, 1.0), k, .03); kubus((6.2, .9, .95), (0, .05, .48), mat('depan meja', '#2f8f8a', .6, lapis=.2), .03); [kubus((.03, .02, .85), (-2.7 + .6 * i, -.41, .48), mat('alur', '#24736f', .7), 0) for i in range(10)]
    _tokoh({**TEGAK, 'siku': ((.75, 1.35), (.1, 1.0)), 'tangan': ((1.35, .95), (.7, .5))}, .55, 1.15, -pi / 2 + .5, .12, .34, baju='#e08a1e', celana='#33415c'); kc = mat('gelas', '#eef6fb', .3, alfa=.07); j = mat('es jeruk', '#f28a12', .25, lapis=.6); q = mat('es batu', '#fdf3df', .1, lapis=1); sd = [mat('sedotan' + w, w, .5) for w in WARNA]; random.seed(8); t = 1.05
    def gelas(x, y, i): wadah(.095, .3, .008, kc, (x, y, t), seg=36); silinder(.084, .23, (x, y, t + .012), j, .01, seg=36); [kubus((.055,) * 3, (x + .035 * cos(a), y + .035 * sin(a), t + .25), q, .01, (a, a, a)) for a in (.4, 2.5, 4.6)]; antara((x, y, t + .05), (x + .07, y, t + .43), .009, sd[i % 5])
    [gelas(-2.75 + .29 * i + .1 * (r % 2), -.3 + .28 * r, i + r) for r in range(2) for i in range(8)]; [gelas(1.0 + .29 * i, -.28, i) for i in range(3)]
    x = 2.45; wadah(.34, .72, .015, kc, (x, .05, t + .12), seg=64); silinder(.32, .56, (x, .05, t + .14), j, .02, seg=64); silinder(.36, .07, (x, .05, t + .84), mat('tutup', '#fbfaf5', .4), .02); silinder(.3, .12, (x, .05, t), mat('dudukan', '#59606e', .4), .02); antara((x, -.28, t + .2), (x, -.4, t + .2), .03, mat('keran', '#c9ced8', .2, logam=1)); [cakram(x + .15 * cos(a), -.26, t + .42 + .14 * sin(a * 2), .075, .012, mat('irisan', '#ffc15a', .5), .003) for a in (0, 2, 4)]
    wadah(.32, .2, .02, mat('mangkuk', '#fbfaf5', .3, lapis=.5), (.2, -.1, t), bibir=.02); [bola(.11, (.2 + .16 * cos(a), -.1 + .16 * sin(a), t + .2), mat('jeruk', '#f08a1c', .45, benjol=.3, frek=40), seg=28) for a in (0, 1.3, 2.6, 3.9, 5.2)]; bola(.11, (.2, -.1, t + .32), mat('jeruk', '#f08a1c', .45), seg=28)
    kubus((3.4, .08, .8), (0, 3.2, 3.15), mat('papan nama', '#2f6f8f', .6), .04); teks('KANTIN', .62, (0, 3.14, 3.15), mat('tulisan', '#fffdf7', .6), tebal=.01)
    for i in range(14): kubus((.55, 1.5, .05), (-3.6 + .55 * i, .1, 3.35), mat('kain' + str(i % 2), ('#e8574a', '#fbf6ea')[i % 2], .8), .015, (.35, 0, 0))
    [antara((s * 3.1, .6, 0), (s * 3.1, .6, 3.55), .05, k) for s in (-1, 1)]; kubus((3.2, .4, .06), (-3.4, 3.05, 2.0), k, .01); [silinder(.11, .3, (-4.6 + .34 * i, 3.0, 2.03), mat('stoples' + str(i % 5), WARNA[i % 5], .4, lapis=.4), .02, seg=28) for i in range(8)]
    _dalam(); kamera((-.9, -5.9, 2.3), (0, .4, 1.62), 35); return dict(terang=.12)
