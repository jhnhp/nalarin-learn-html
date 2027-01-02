"""IPA Kelas 7 bab 6, Ekologi dan Pelestarian Lingkungan: makhluk hidup kecil, delapan pembuka, dan latar alatnya.
Makhluknya menghadap kanan, dibuat di sekitar titik asal dengan panjang kira-kira 7 satuan, lalu dikecilkan lewat _grup."""
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, kapsul, profil, orang, KIRI, KANAN
from adegan_pembuka7 import _grup, _tokoh, _siang, _padang, _helai, _hutan, TEGAK, TUNJUK

# ---------- makhluk hidup ----------
def _mata(x, y, z, r=.16, putih=True):
    for s in (-1, 1):
        if putih: bola(r, (x, s * y, z), mat('putih mata', '#fbfaf5', .2, lapis=.8), seg=20)
        bola(r * .62, (x + r * .28, s * (y + r * .55), z), mat('hitam mata', '#14161c', .1, lapis=1), seg=16)
def _ikan(w='#e08a1e', sirip=None, tinggi=.62, pita=None):
    m, f = mat('ikan' + w, w, .3, lapis=.6, ragam=.25, gelap=campur(w, '#000000', .25)), mat('sirip' + (sirip or w), sirip or campur(w, '#ffffff', .15), .5)
    bola(2.4, (0, 0, 0), m, (1.12, .42, tinggi), 40); profil([(-2.3, .12), (-3.9, 1.35), (-3.45, 0), (-3.9, -1.35), (-2.3, -.12)], .16, f, 0, .05)
    k = 2.4 * tinggi; profil([(1.0, k * .82), (.2, k + .75), (-1.5, k * .9), (-1.6, k * .55)], .14, f, 0, .05); profil([(.2, -k * .85), (-.5, -k - .55), (-1.2, -k * .75)], .14, f, 0, .05)
    [bola(.62, (.7, s * .95, -.25), f, (1.1, .14, .55), 20, rot=(0, .5, -s * .5)) for s in (-1, 1)]; _mata(1.75, .62, .28, .24)
    for x, c in (pita or ()): q = max(0, 1 - (x / 2.7) ** 2) ** .5; pipa([(x + .1 * cos(a), 2.4 * .42 * q * cos(a) * 1.03, k * q * sin(a) * 1.03) for a in [2 * pi * i / 20 for i in range(20)]], .19, mat('pita' + c, c, .35, lapis=.5), siklik=True)
def _badut(): _ikan('#ef7a1a', '#f08c2e', .6, ((1.15, '#fbfaf5'), (-.45, '#fbfaf5'), (-1.85, '#fbfaf5')))
def _burung(w='#8a6242', perut='#d9c7ab', kepala=None, sayap=None, paruh='#4a4038', tegak=.35, ujung=None, topeng=None, bengkok=False, kaki=True, warna_kaki='#7d5a3e'):
    """Burung bertengger; kakinya menapak di z = -2,6."""
    b, p, k, s = mat('badan' + w, w, .8, benjol=.5, frek=6), mat('perut' + perut, perut, .8, benjol=.4, frek=6), mat('kepala' + (kepala or w), kepala or w, .75, benjol=.3, frek=8), mat('sayap' + (sayap or w), sayap or campur(w, '#000000', .2), .7, benjol=.6, frek=5)
    c, d = cos(tegak), sin(tegak); T = lambda x, z: (x * c - z * d, x * d + z * c)
    x, z = T(0, 0); bola(1.55, (x, 0, z), b, (1.25, .82, .9), 36, rot=(0, -tegak, 0)); x, z = T(.35, -.32); bola(1.3, (x, 0, z), p, (1.1, .88, .82), 36, rot=(0, -tegak, 0)); hx, hz = 1.25 * c + .15, 1.5 + 1.1 * d; bola(.95, (hx, 0, hz), k, (1.02, .92, .95), 32); bola(.8, ((x + hx) / 2 + .1, 0, (z + hz) / 2 + .2), b if kepala is None else k, seg=28)
    m = mat('paruh' + paruh, paruh, .35, lapis=.4); pipa([(hx + .75, 0, hz), (hx + 1.35, 0, hz + .05), (hx + 1.6, 0, hz - .45)], .27, m, ujung=lambda t: 1 - .85 * t) if bengkok else antara((hx + .75, 0, hz - .02), (hx + 1.65, 0, hz - .12), .27, m, .03)
    if topeng: [bola(.42, (hx + .42, q * .62, hz + .1), mat('topeng', topeng, .5), (1.3, .5, .62), 20) for q in (-1, 1)]
    _mata(hx + .42, .72 if not topeng else .8, hz + .16, .15, False)
    for q in (-1, 1): x, z = T(-.55, .12); bola(1.3, (x, q * 1.1, z), s, (1.35, .22, .62), 28, rot=(0, -tegak + .12, q * .1))
    if ujung: [bola(.6, (*((lambda a: (a[0], q * 1.18, a[1]))(T(-1.95, .0))),), mat('ujung', ujung, .7), (1.2, .22, .42), 20, rot=(0, -tegak + .12, 0)) for q in (-1, 1)]
    x0, z0 = T(-1.3, .1); x1, z1 = T(-3.6, .15); profil([(x0, z0 + .4), (x1, z1 + .32), (x1 - .05, z1 - .3), (x0, z0 - .4)], .75, s, 0, .08)
    for q in (-.38, .38) if kaki else (): pipa([(.1, q, -1.0), (.05, q, -1.8), (.15, q, -2.55)], .1, mat('kaki' + warna_kaki, warna_kaki, .6)); [antara((.1, q, -2.55), (.1 + .6 * cos(a), q + .5 * sin(a), -2.6), .07, mat('kaki' + warna_kaki, warna_kaki, .6)) for a in (-.6, 0, .6, pi)]
def _gereja(): _burung('#94663f', '#dccbb0', '#7a4a2c', '#6f4527', '#3a332e')
def _elang(): _burung('#5e4330', '#a67c52', '#7d5a3c', '#43301f', '#e9b43c', .95, bengkok=True)
def _jalak():
    """Jalak bali: putih, jambul panjang yang jatuh ke tengkuk, kulit biru di sekitar mata, ujung sayap dan ekornya hitam."""
    _burung('#fbfaf6', '#ffffff', None, '#f4f3ee', '#d9b25a', .5, '#1d2028', '#3f7fd6', warna_kaki='#77808c'); j = mat('jambul', '#e9e6dc', .75)
    for y, p, n in ((0, 1.0, .1), (-.24, .9, 0), (.24, .9, 0), (-.46, .72, -.14), (.46, .72, -.14)): pipa([(1.55, y * .6, 2.86 + n), (.95, y, 3.14 + n), (.25, y * 1.15, 2.86 + n), (.25 - .75 * p, y * 1.25, 2.86 + n - 1.0 * p)], .17, j, ujung=lambda t: 1.05 - .85 * t ** 2)
    profil([(-2.72, -.96), (-3.27, -1.23), (-3.33, -1.93), (-2.72, -1.7)], .82, mat('ujung', '#1d2028', .7), 0, .08)
def _belalang():
    h, g = mat('belalang', '#7fb23c', .5, lapis=.3), mat('belalang tua', '#5c8a2a', .55); bola(1, (0, 0, 0), h, (2.4, .48, .5), 32, rot=(0, .1, 0)); bola(.62, (2.3, 0, -.05), h, (.85, .85, 1.1), 24); profil([(1.4, .5), (-2.9, .75), (-3.0, .35), (1.2, -.05)], .75, g, 0, .1); _mata(2.5, .4, .25, .17, False)
    for s in (-1, 1): pipa([(-.2, s * .5, 0), (-1.5, s * 1.0, 1.75), (-1.75, s * 1.05, 1.9)], .24, h, ujung=lambda t: 1 - .55 * t); pipa([(-1.7, s * 1.05, 1.85), (-2.3, s * 1.1, -.3), (-2.6, s * 1.1, -1.7), (-2.1, s * 1.15, -1.8)], .1, g); [pipa([(x, s * .35, -.2), (x + .25, s * .95, -.7), (x + .1, s * 1.1, -1.75)], .1, g) for x in (.8, 1.7)]; pipa([(2.6, s * .2, .45), (3.4, s * .5, 1.3), (4.1, s * .7, 1.35)], .05, g)
def _ulat():
    for i in range(9): bola(.72 - .02 * abs(i - 4), (-3 + .75 * i, 0, .55 * sin(i * .75) ** 2), mat('ulat' + str(i % 2), ('#a5cf4a', '#8abf3a')[i % 2], .5, lapis=.3), seg=24); antara((-3 + .75 * i, -.35, -.3), (-3 + .75 * i, -.4, -.85), .15, mat('kaki ulat', '#6b5a2a', .7))
    bola(.78, (3.6, 0, .35), mat('kepala ulat', '#d9702c', .4, lapis=.4), seg=24); _mata(3.95, .42, .55, .17); [antara((3.7, s * .25, .95), (4.0, s * .4, 1.5), .06, mat('kaki ulat', '#6b5a2a', .7)) for s in (-1, 1)]
def _tikus():
    b, p = mat('tikus', '#8d7a6b', .85, benjol=.5, frek=9), mat('kulit tikus', '#e0a49a', .6); bola(1.7, (-.4, 0, 0), b, (1.3, .8, .85), 36); bola(1.05, (1.9, 0, .15), b, (1.25, .85, .85), 32); antara((2.7, 0, .05), (3.5, 0, -.12), .5, b, .16); bola(.17, (3.55, 0, -.1), p, seg=16); _mata(2.5, .55, .45, .16, False)
    [bola(.62, (1.4, s * .72, 1.1), p, (.35, .8, 1), 24) for s in (-1, 1)]; pipa([(-2.4, 0, -.4), (-3.3, .1, -1.1), (-4.2, .1, -.7), (-5.0, 0, .1)], .15, p, ujung=lambda t: 1 - .6 * t); [kapsul((x, s * .7, -1.0), (x + .35, s * .75, -1.45), .2, p) for x in (-1.3, 1.1) for s in (-1, 1)]
def _laba():
    b = mat('laba-laba', '#6b4a35', .7, benjol=.5, frek=8, ragam=.5, gelap='#3f2a1d'); bola(1.25, (-1.1, 0, .2), b, (1.15, .95, .95), 32); bola(.85, (.75, 0, -.05), b, (1, .9, .8), 28); _mata(1.4, .3, .2, .15, False)
    for s in (-1, 1): [pipa([(.6, s * .5, 0), (.6 + 1.5 * cos(a), s * (.6 + 1.3 * sin(abs(a) * .3 + .6)), 1.25), (.6 + 2.6 * cos(a), s * 1.9, .1), (.6 + 3.1 * cos(a), s * 2.0, -1.3)], .12, b) for a in (.25, 1.1, 2.0, 2.8)]
def _kadal():
    b = mat('kadal', '#8b8a45', .5, lapis=.3, ragam=.6, gelap='#5b5a28', frek=8, benjol=.4); pipa([(-5.2, .3, -.95), (-3.8, .1, -.8), (-2.2, 0, -.25), (0, 0, 0), (1.6, 0, .15), (2.6, 0, .35)], .8, b, ujung=lambda t: .12 + .95 * sin(min(1, t * 1.25) * pi / 2) - .25 * max(0, t - .8) * 5); bola(.75, (3.0, 0, .5), b, (1.35, .85, .75), 28); _mata(3.3, .5, .85, .17, False)
    for x in (-1.4, 1.5): [pipa([(x, s * .5, -.1), (x + .1, s * 1.35, .1), (x + .45, s * 1.5, -1.0), (x + .9, s * 1.6, -1.1)], .22, b, ujung=lambda t: 1 - .4 * t) for s in (-1, 1)]
def _ular():
    b = mat('ular', '#4f7f4a', .35, lapis=.5, ragam=.8, gelap='#26432a', frek=5, benjol=.3); T = [(-4.4, 0, -1.2), (-3.5, .5, -1.15), (-2.5, -.8, -1.0), (-1.2, .8, -1.0), (.2, -.8, -1.0), (1.4, .4, -.95), (1.9, 0, .2), (1.7, 0, 1.3), (2.6, 0, 1.75)]
    pipa(T, .58, b, ujung=lambda t: .15 + .85 * min(1, t * 2.2)); bola(.72, (3.0, 0, 1.8), b, (1.35, .95, .62), 28); _mata(3.3, .5, 2.05, .15, False); pipa([(3.9, 0, 1.7), (4.6, 0, 1.65), (5.0, 0, 1.8)], .05, mat('lidah', '#c4312a', .5))
def _katak():
    b, p = mat('katak', '#5fa03f', .3, lapis=.7, ragam=.5, gelap='#3f7a2c', frek=6), mat('perut katak', '#dfe5b0', .5); bola(1.75, (-.2, 0, 0), b, (1.2, .95, .8), 36, rot=(0, -.4, 0)); bola(1.25, (1.35, 0, .85), b, (1.05, 1.05, .72), 32); bola(1.2, (1.0, 0, .05), p, (1, .95, .8), 28)
    for s in (-1, 1): bola(.42, (1.6, s * .75, 1.6), b, seg=20); bola(.24, (1.8, s * .95, 1.68), mat('hitam mata', '#14161c', .1, lapis=1), seg=16); bola(1.0, (-1.2, s * 1.35, -.65), b, (1.35, .55, .75), 24, rot=(0, .3, 0)); pipa([(-1.9, s * 1.6, -1.1), (-.4, s * 1.8, -1.35), (.5, s * 2.0, -1.4)], .2, b); pipa([(1.2, s * .9, -.2), (1.4, s * 1.2, -.9), (1.9, s * 1.35, -1.35)], .24, b)
def _capung(w='#d9483b'):
    b = mat('capung' + w, w, .35, lapis=.5); pipa([(-3.8, 0, .1), (-1.5, 0, 0), (.4, 0, 0)], .24, b); bola(.6, (1.0, 0, .05), b, (1.3, .85, .9), 24); bola(.5, (2.0, 0, .1), mat('mata capung', '#3c7a5a', .2, lapis=1), (.8, 1.25, .95), 20); s = mat('sayap capung', '#dff0fa', .1, lapis=1, alfa=.45)
    for q in (-1, 1): [bola(1, (.7 + d, q * 2.2, .55), s, (.52, 2.2, .03), 24, rot=(q * .2, 0, r * q)) for d, r in ((.35, -.15), (-.6, .2))]
def _siput():
    c, k = mat('siput', '#c9a77f', .5, lapis=.4), mat('rumah siput', '#8e5a2c', .35, lapis=.6, ragam=.7, gelap='#5d3a1a', frek=5); pipa([(-2.6, 0, -1.1), (-.5, 0, -1.0), (1.4, 0, -.85), (2.2, 0, -.1)], .55, c, ujung=lambda t: .3 + .7 * min(1, t * 2)); [antara((2.3, s * .25, .2), (2.9, s * .5, 1.1), .09, c) for s in (-1, 1)]
    P = [(-.4 + (1.5 - .32 * a / pi) * cos(a + .4) * .8, -.05 * a, .25 + (1.5 - .32 * a / pi) * sin(a + .4) * .8) for a in [i * pi / 6 for i in range(25)]]; pipa(P, .72, k, ujung=lambda t: 1.05 - .75 * t); bola(1.15, (-.4, 0, .2), k, (1, .62, 1), 28)
def _kerbau(w='#5a5560'):
    b, t = mat('kerbau' + w, w, .75, benjol=.4, frek=6, ragam=.3, gelap='#3d3943'), mat('tanduk', '#d8cdb8', .4, lapis=.3); bola(2.2, (-.3, 0, .3), b, (1.45, .78, .82), 40); bola(1.5, (1.9, 0, .7), b, (1.0, .8, .95), 32); kapsul((2.6, 0, .8), (4.0, 0, .75), .85, b, .62); bola(.62, (4.45, 0, .55), mat('moncong', '#3a3640', .5), (.8, 1, .8), 24)
    for s in (-1, 1): pipa([(3.5, s * .45, 1.4), (3.4, s * 1.6, 1.75), (2.7, s * 2.1, 2.4), (2.1, s * 1.7, 2.8)], .25, t, ujung=lambda q: 1 - .75 * q); bola(.5, (3.1, s * 1.15, .95), b, (.5, 1.2, .5), 20); [(kapsul((x, s * .85, -.7), (x + .05, s * .85, -2.6), .48, b, .32), silinder(.36, .4, (x + .05, s * .85, -3.05), mat('kuku', '#26242a', .5), .05)) for x in (-2.4, 1.6)]
    _mata(3.85, .62, 1.12, .15, False); pipa([(-3.4, 0, .8), (-3.9, 0, 0), (-3.8, 0, -1.4)], .13, b)
def _rusa(makan=False):
    """Rusa kutub; kakinya menapak di z = -3,6."""
    b, p, t = mat('rusa', '#8b6a50', .85, benjol=.5, frek=8, ragam=.4, gelap='#5f4532'), mat('leher rusa', '#e6dccb', .9, benjol=.6, frek=7), mat('tanduk rusa', '#c2a27c', .6); bola(1.75, (-.3, 0, .2), b, (1.5, .72, .85), 36); hx, hz = (3.6, -2.3) if makan else (3.3, 2.2)
    kapsul((1.6, 0, .5), (hx - .6, 0, hz - .1), .95, p, .6); kapsul((hx - .3, 0, hz), (hx + 1.0, 0, hz - (.75 if makan else .3)), .58, b, .36); bola(.32, (hx + 1.25, 0, hz - (.9 if makan else .35)), mat('hidung', '#2f2622', .5), seg=16); _mata(hx + .2, .5, hz + .2, .13, False)
    for s in (-1, 1): [(kapsul((x, s * .6, -.5), (x + d, s * .6, -2.1), .3, b, .19), kapsul((x + d, s * .6, -2.1), (x, s * .6, -3.4), .19, b, .16), bola(.26, (x + .08, s * .6, -3.5), mat('kuku', '#26242a', .5), (1.2, 1, .6), 16)) for x, d in ((-2.2, -.25), (1.3, .15))]; q = hz + .45; pipa([(hx - .3, s * .3, q), (hx - 1.3, s * .9, q + 1.3), (hx - .9, s * 1.3, q + 2.7), (hx + .2, s * 1.2, q + 3.4)], .14, t, ujung=lambda u: 1 - .5 * u); [antara((hx - x, s * y, q + z), (hx - x + .9, s * (y + .1), q + z + .75), .09, t, .04) for x, y, z in ((.75, .65, .75), (1.2, 1.05, 1.7), (.75, 1.3, 2.75))]
    bola(.4, (-2.9, 0, .7), p, (.8, .7, 1), 16)
def _gandum(n=5, tinggi=6, lebar=2.4, sebar=.6):
    k, g = mat('batang gandum', '#c9a545', .7), mat('gandum', '#e2b64a', .6)
    for i in range(n):
        x = -lebar + 2 * lebar * i / max(1, n - 1); y = random.uniform(-sebar, sebar); t = tinggi * random.uniform(.85, 1.05); X = x + random.uniform(-.6, .6); pipa([(x, y, 0), (x, y, t * .5), (X, y, t)], .09, k); pipa([(x, y, t * .2), (x + .7, y, t * .5), (x + 1.5, y, t * .42)], .12, k, ujung=lambda q: 1.2 - q)
        for j in range(5): [bola(.28, (X + s * .2 + (X - x) * .07 * j, y - .05, t - .2 + .36 * j), g, (.7, .7, 1.25), 14, rot=(0, s * .4, 0)) for s in (-1, 1)]
        bola(.26, (X + (X - x) * .35, y, t + 1.7), g, (.7, .7, 1.3), 14)
def _rumpun(n=26, tinggi=5.5, w='#6aa845', lebar=2.0):
    m = [mat(f'rumpun {i}' + w, campur(w, '#22401c', .12 * i), .6) for i in range(3)]
    for i in range(n): a = random.uniform(-1, 1); t = tinggi * random.uniform(.6, 1) * (1 - .3 * abs(a)); y = random.uniform(-.7, .7); pipa([(a * .8, y, 0), (a * lebar * .7, y, t * .6), (a * lebar * 1.7, y, t * random.uniform(.75, 1))], .17, m[i % 3], sisi=2, ujung=lambda q: 1.1 - q)
def _lembar(daftar, w, h, miring=8):
    """Deretan gambar kecil berlatar tembus, tiap kotak w x h satuan; dipilih dengan Alat.sikap."""
    n = len(daftar)
    for i, (f, z, s, r) in enumerate(daftar): random.seed(4); _grup(f, (-w * n / 2 + w * (i + .5), 0, z), r, s)
    return _selesai(w * n, miring, terang=.25)
def eko7_makhluk():
    """Sepuluh penghuni ladang gandum, kotak 5 x 4: gandum, rumput, belalang, ulat, tikus, burung gereja, laba-laba, kadal, ular, elang."""
    return _lembar(((_gandum, -1.75, .43, 0), (_rumpun, -1.6, .55, 0), (_belalang, 0, .56, -.35), (_ulat, -.05, .52, -.3), (_tikus, -.05, .52, -.35), (_gereja, .05, .6, -.4), (_laba, 0, .62, -.5), (_kadal, .1, .4, -.45), (_ular, -.1, .48, -.3), (_elang, .05, .58, -.45)), 5, 4, 14)
def eko7_laut_kecil():
    """Empat penghuni laut untuk piramida energi, kotak 6 x 4: fitoplankton, zooplankton, teri, dan tongkol. Ukurannya tidak sebanding."""
    def fito(): g = mat('fitoplankton', '#5fb04a', .3, lapis=.6, ragam=.5, gelap='#2f7a34'); [(bola(.55 + .2 * (i % 3), (2.6 * cos(i * 2.4) * (i / 9) ** .5, sin(i * 5), 1.7 * sin(i * 2.4) * (i / 9) ** .5), g, (1.5, .8, .8) if i % 2 else (1, 1, 1), 20, rot=(0, i, 0))) for i in range(10)]
    def zoo():
        c = mat('zooplankton', '#e8a06a', .2, lapis=.8, alfa=.9); bola(1.3, (0, 0, 0), c, (1.6, .7, .8)); [pipa([(-1.7 - .7 * i, 0, 0), (-2.4 - .7 * i, 0, 0)], .34 - .08 * i, c) for i in range(2)]; bola(.24, (1.6, -.5, .25), mat('mata zoo', '#c4312a', .3), seg=16); [pipa([(1.8, s * .3, .3), (1.4, s * 1.6, 1.6), (-.8, s * 2.2, 1.9)], .11, c) for s in (-1, 1)]; [pipa([(x, -.6, -.6), (x + .3, -.9, -1.5)], .1, c) for x in (-.6, 0, .6, 1.2)]
    def teri(): [_grup(lambda: _ikan('#9fb6c9', '#7f97ad', .36), (x, y, z), 0, .6) for x, y, z in ((-1.4, 0, 1.0), (1.3, .4, .1), (-1.0, -.4, -1.0))]
    return _lembar(((fito, 0, .62, 0), (zoo, 0, .68, 0), (teri, 0, .72, 0), (lambda: _ikan('#3f6488', '#e9c04a', .5), 0, .78, 0)), 6, 4)

# ---------- perkakas tempat ----------
def _air(u, pos, w='#4f9fb0', gelombang=.35): return kubus((*u, .04), pos, mat('air ' + w, w, .06, lapis=1, benjol=gelombang, frek=3, jarak=.05, alfa=.86), 0)
def _batu(x, y, z, r, w='#9b978e', s=(1, .85, .65)): return bola(r, (x, y, z), mat('batu' + w, w, .9, benjol=.7, frek=5, jarak=.05, ragam=.4, gelap=campur(w, '#4a463e', .4)), s, 32, goyang=.3, frek=1.7)
def _dalam_laut(jauh='#2f86a8', dekat='#8fd3dc'): langit([(-1, '#2a6b86'), (-.1, jauh), (.35, dekat), (1, '#e8fbff')], .95); matahari((.25, .35, -.9), 3.0, '#e6fbff', 4)
def _pasir_laut(w='#dcc9a0'): return lembar(lambda i, j: (-30 + 60 * i, -6 + 46 * j, .25 * sin(i * 60) * sin(j * 34) + 1.6 * j ** 2 - .1), 90, 60, mat('pasir laut', w, .95, benjol=.5, frek=9, ragam=.35, gelap=campur(w, '#7a6a48', .4)))
def _karang(x, y, w, s=1, jenis=0):
    m = mat('karang' + w, w, .75, benjol=.8, frek=9, jarak=.05); random.seed(int(x * 7 + y * 3))
    if jenis: bola(.8 * s, (x, y, .4 * s), m, (1.2, 1, .8), 36, goyang=.25, frek=3); return
    for i in range(9): a = 2 * pi * i / 9 + random.uniform(-.2, .2); r = random.uniform(.25, .75) * s; h = random.uniform(1.0, 1.9) * s; pipa([(x, y, 0), (x + r * .5 * cos(a), y + r * .5 * sin(a), h * .5), (x + r * cos(a), y + r * sin(a), h)], .11 * s, m); bola(.14 * s, (x + r * cos(a), y + r * sin(a), h), m, seg=16)
def _teratai(x, y, z, r=.42, bunga=False, w='#4f9a4a'):
    silinder(r, .03, (x, y, z), mat('daun teratai' + w, w, .4, lapis=.4, ragam=.4, gelap=campur(w, '#0f3018', .35)), .01, (0, 0, x), 40, .18, 2 * pi - .18)
    if bunga: [bola(.16, (x + .13 * k * cos(a), y + .13 * k * sin(a), z + .13 + .05 * (2 - k)), mat('teratai', ('#fbe3ee', '#f08fb4')[k - 1], .5), (1.05, .42, .3), 20, rot=(0, -.55 - .4 * (2 - k), a)) for k in (1, 2) for a in [2 * pi * i / 8 + k * .4 for i in range(8)]]; bola(.07, (x, y, z + .2), mat('sari', '#f0b429', .6))

# ---------- delapan pembuka ----------
def _kolam(gelap=False):
    """gelap: kolam yang sama sesudah berminggu-minggu tanpa cahaya. Letak bendanya tidak berubah, jadi kedua gambarnya bisa ditumpuk."""
    daun, bunga, alang, ekor, w = ('#7d6a3c', False, '#9a8450', '#6b4a2c', '#56603c') if gelap else ('#4f9a4a', True, '#5f9a45', '#7a4a26', '#3f93a4')
    _padang(-.02); random.seed(8); kubus((9.4, 5.2, .5), (0, .6, -.2), mat('tanah kolam', '#8a6b4a', .95, benjol=.6, frek=7), .2); _air((8.6, 4.4), (0, .6, .06), w, .25)
    for i in range(34): a = 2 * pi * i / 34; _batu(4.55 * cos(a) + random.uniform(-.1, .1), .6 + 2.45 * sin(a), .12, random.uniform(.24, .4), random.choice(('#a7a298', '#8e8a82', '#b8b0a0')))
    _batu(2.6, .1, .3, .75, '#a7a298')
    for x, y, r, b in ((-1.7, .6, .55, 1), (-2.6, 1.2, .45, 0), (-.7, 1.5, .5, 0), (-2.35, .0, .38, 0), (1.2, 2.0, .45, 1)): _teratai(x, y, .09, r, b and bunga, daun)
    if gelap:
        m = lambda: _ikan('#b9b39c', '#9d977f'); [setattr(_grup(m, p, 0, k), 'rotation_euler', (pi / 2 - .3, 0, r)) for p, r, k in (((.2, -.5, .14), .25, .2), ((1.15, .45, .14), 2.7, .17))]; g = mat('ganggang mati', '#6f7340', .8, benjol=.8, frek=9); [bola(random.uniform(.12, .3), (random.uniform(-3.4, 3.4), random.uniform(-1.0, 2.2), .07), g, (1.5, 1, .12), 18, goyang=.4, frek=3) for _ in range(26)]; random.seed(8)
    else:
        _grup(_siput, (2.55, -.12, .92), .3, .12); _grup(_katak, (-2.35, 0, .33), -.3, .16); [_grup(f, p, r, k) for f, p, r, k in ((lambda: _ikan('#f08a24'), (.2, -.5, .1), .25, .2), (lambda: _ikan('#f4f0e6', '#e8572f'), (1.15, .45, .1), 2.7, .17))]; _grup(_capung, (.55, .2, 1.55), .5, .2)
    random.seed(21); m, c = mat('alang' + alang, alang, .7), mat('ekor alang', ekor, .8)
    for i in range(16): x = random.choice((-1, 1)) * random.uniform(2.6, 4.1); y = random.uniform(2.0, 3.0); h = random.uniform(1.2, 2.1); k = random.uniform(-.3, .3); pipa([(x, y, 0), (x + .05, y, h * .6), (x + k * (2.6 if gelap else 1), y, h * (.72 if gelap else 1))], .035, m); (i % 3 == 0) and antara((x, y, h * (.55 if gelap else .8)), (x, y, h * (.55 if gelap else .8) + .35), .07, c)
    kubus((2.4, 1.0, .1), (-3.2, -1.95, .1), mat('lumpur', '#6b4f36', .45, lapis=.4, benjol=.9, frek=5, jarak=.08), .05); random.seed(5)
    _helai(-9, 9, -4.5, -2.4, 11000, 0); _helai(-9, 9, 3.4, 7, 9000, 0); _hutan(((-7.5, 8, 1.6), (-2, 10, 1.9), (4, 9, 1.6), (9.5, 11, 2.1), (-13, 14, 2.4)), ((1, 18, 6), (7, 19, 7))); kamera((0, -7.4, 3.5), (0, .55, .55), 37)
    if gelap: langit([(-1, '#59655c'), (0, '#7d8790'), (1, '#4d5868')], .8); matahari((.45, .55, -.7), 1.1, '#d5deea', 8); return dict(terang=.3)
    _siang((.45, .55, -.7)); return dict(terang=.12)
def eko7_kolam():
    """Kolam di tepi kebun: ikan, katak, capung, siput, teratai, batu, lumpur, air, dan sinar matahari. Dipakai juga oleh alat kolam."""
    return _kolam()
def eko7_kolam_gelap():
    """Kolam yang sama sesudah delapan minggu ditutup: tumbuhannya layu dan ikannya mengambang. Ditumpuk di atas eko7_kolam oleh alat gelap."""
    return _kolam(True)
def _ladang(n=430, x=(-7, 7), y=(-.6, 13)):
    k, g = mat('batang gandum', '#cfa94a', .7), mat('gandum', '#e6bb52', .6, ragam=.3, gelap='#c08f30', frek=3); random.seed(5); B, F = [], []
    with Kumpul() as s: _gandum(5, 6, 1.6, 1.1)
    e = induk(s.isi, (0, 0, -50), (0, 0, 0), 1)
    for i in range(n):
        px, py = random.uniform(*x) * (1 + .09 * max(0, 4)), random.uniform(*y); q = random.uniform(.15, .185); r = random.uniform(0, 6); M = Matrix.Translation((px, py, 0)) @ Matrix.Rotation(r, 4, 'Z') @ Matrix.Scale(q, 4)
        for o in s.isi: c = o.copy(); c.parent = None; c.matrix_world = M @ o.matrix_basis; kol.objects.link(c)
def eko7_ladang():
    """Kawanan burung gereja di ladang gandum yang siap panen; seorang petani melihatnya dari tepi ladang."""
    kubus((120, 120, .2), (0, 30, -.1), mat('tanah ladang', '#b98f52', .95, benjol=.5, frek=5, ragam=.4, gelap='#94703c'), 0); _ladang(300); kubus((60, 34, .85), (0, 27, .42), mat('hamparan gandum', '#dcb352', .95, benjol=1, frek=14, jarak=.3, ragam=.4, gelap='#b98a34'), .1)
    k = kayu('pagar', '#a87a4c', '#6d4826', 1.2, 'X', .8, 0); [kubus((16, .07, .13), (0, -1.35, z), k, .02) for z in (.42, .82)]; [kubus((.14, .14, 1.15), (x, -1.3, .55), k, .03) for x in (-4.4, -2.1, .2, 2.4, 4.6)]
    for x, r, s in ((-2.45, .2, .12), (-1.1, .1, .125), (.0, pi - .3, .12), (.95, -.2, .115)): _grup(_gereja, (x, -1.36, .885 + 2.6 * s), r, s)
    def terbang(): _burung('#94663f', '#dccbb0', '#7a4a2c', '#94663f', '#3a332e', .1, kaki=False); [bola(1, (-.3, s * 2.3, 1.6), mat('sayap terbang', '#5b3820', .7), (1.1, 2.1, .1), 24, rot=(s * .8, 0, -s * .25)) for s in (-1, 1)]
    for x, y, z, r in ((-3.0, 1.0, 2.2, .2), (-1.8, 2.5, 2.7, .4), (.2, 1.4, 2.35, .1), (1.7, 3.2, 3.0, .3), (-.4, 4.4, 3.3, .3), (2.9, 1.8, 2.2, .5), (-3.0, 4.4, 3.4, .2)): _grup(terbang, (x, y, z), r, .13)
    _tokoh(dict(leher=(.03, 1.95), siku=((-.55, 1.15), (.55, 1.15)), tangan=((.05, .75), (.05, .75)), lutut=((.1, -1.05), (-.06, -1.05)), kaki=((.12, -2.1), (-.08, -2.1))), 2.35, -.75, pi, 0, .33, baju='#3f7fc4', celana='#5a4632'); bubut([(0, .3), (.12, .26), (.2, .05), (.46, 0), (.46, -.03), (.2, 0), (0, .02)], mat('caping', '#d9b56a', .85, benjol=.6, frek=20), (2.35, -.75, 1.78))
    rumah(-8.5, 26, 0, 6, 4.4, 3, '#efe3cc', '#8e5a3c'); _hutan(((-3, 30, 2.6), (3, 33, 3), (9, 29, 2.6), (14, 32, 3), (-15, 30, 3))); _siang((.45, .6, -.65), 3.3); kamera((-.4, -6.6, 1.95), (.15, 1, 1.45), 37); return dict(terang=.08)
def eko7_laut():
    """Laut lepas: ribuan ikan kecil dan satu ikan besar."""
    _dalam_laut(); _pasir_laut(); random.seed(4)
    with Kumpul() as s: _ikan('#a9c0d2', '#8aa2b6', .34)
    induk(s.isi, (0, 0, -60))
    for i in range(330):
        a = random.uniform(0, 2 * pi); r = random.random() ** .5; x, y, z = 3.4 + 4.6 * r * cos(a), 4 + random.uniform(-2.2, 4), 2.7 + 1.45 * r * sin(a) + .25 * cos(a * 2); q = random.uniform(.05, .07); M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(.18 * sin(x) + .1, 4, 'Y') @ Matrix.Rotation(random.uniform(-.2, .2), 4, 'Z') @ Matrix.Scale(q, 4)
        for o in s.isi: c = o.copy(); c.parent = None; c.matrix_world = M @ o.matrix_basis; kol.objects.link(c)
    _grup(lambda: _ikan('#35597c', '#e6bd48', .47), (-3.1, 1.4, 2.35), .12, .47); [_karang(*k) for k in ((-6, 3.5, '#d9705a', .8), (-4.8, 1.8, '#e0b04a', .5, 1), (6.2, 3, '#b86fb0', .8), (.4, 5.5, '#d98a4a', .8, 1), (4.2, .8, '#cf6a86', .5))]; [_batu(x, y, .2, r, '#7f8a88') for x, y, r in ((-6.8, 2.2, .9), (5.4, 2.2, .7), (2.1, 6.4, 1))]
    bs = mat('gelembung', '#ffffff', .05, tembus=1, ior=1.1); [bola(random.uniform(.03, .08), (random.uniform(-6, 6), random.uniform(0, 5), random.uniform(1, 5)), bs, seg=16) for _ in range(30)]; kamera((0, -7.8, 2.2), (0, 1, 2.2), 36); return dict(terang=.15)
def eko7_karang():
    """Ikan badut di antara tentakel anemon, dan seekor ikan besar yang menjaga jarak."""
    _dalam_laut('#2b7fa0', '#7fccd8'); _pasir_laut(); random.seed(3); t, u = mat('tentakel', '#c8b7e6', .35, lapis=.5, sss=.3), mat('ujung tentakel', '#f3a6d0', .35, lapis=.5); X = -.7
    _batu(X, 1.2, .1, 1.9, '#8d8478', (1.3, 1, .55)); bubut([(0, .5), (1.2, .5), (1.65, 1.1), (1.5, 1.2), (0, 1.0)], mat('anemon', '#a889cf', .5), (X, 1.0, 0))
    for i in range(150): a = random.uniform(0, 2 * pi); r = 1.5 * random.random() ** .5; h = random.uniform(.75, 1.15) * (1.15 - .25 * r); o = r * 1.32 + .1; x, y = r * cos(a), r * sin(a); q = (X + o * cos(a) + .12 * sin(i), 1 + o * sin(a), 1.1 + h); pipa([(X + x, 1 + y, 1.05), (X + (x + o * cos(a)) / 2, 1 + (y + o * sin(a)) / 2, 1.1 + h * .65), q], .075, t); bola(.1, q, u, seg=14)
    [_grup(_badut, p, r, s) for p, r, s in (((X + .25, -.4, 1.95), -.15, .19), ((X - 1.35, .1, 2.35), .5, .15), ((X + .5, 1.4, 2.75), pi - .4, .14))]; _grup(lambda: _ikan('#5f7f5a', '#3f5a40', .55), (4.0, 3.8, 2.9), pi - .25, .38)
    [_karang(*k) for k in ((-5.4, 2.6, '#e0694f', 1), (3.0, 1.2, '#e0b04a', .7, 1), (5.6, 1.6, '#cf6a86', .8), (-3.9, .4, '#e8a04a', .45, 1), (1.9, 5, '#5fa8a0', 1.1), (-3.2, 6, '#c77fbf', 1.2))]; bs = mat('gelembung', '#ffffff', .05, tembus=1, ior=1.1); [bola(random.uniform(.03, .07), (random.uniform(-5, 5), random.uniform(0, 4), random.uniform(1, 4.5)), bs, seg=16) for _ in range(26)]
    kamera((.3, -6.4, 2.35), (.25, 1, 1.95), 37); return dict(terang=.15)
def eko7_api():
    """Api unggun di tepi hutan saat senja: kayu yang tinggi tinggal sedikit abu."""
    langit([(-1, '#3a3a44'), (-.02, '#e9a067'), (.18, '#8d7ba6'), (.6, '#3c4f86'), (1, '#26345f')], .55); matahari((.7, .75, -.22), .9, '#ffb88a', 6); kubus((160, 160, .2), (0, 40, -.1), mat('padang senja', '#6f8a4a', .95, ragam=.35, gelap='#4b6a36', frek=1), 0); silinder(1.75, .05, (0, 0, -.02), mat('tanah api', '#6d5540', .95, benjol=.6, frek=7), .02); silinder(.95, .05, (0, 0, .02), mat('abu', '#cfcac2', .95, benjol=.9, frek=9, ragam=.4, gelap='#8a857e'), .02)
    for i in range(11): a = 2 * pi * i / 11; _batu(1.2 * cos(a), 1.2 * sin(a), .1, random.uniform(.2, .27), '#8f8a82')
    k = kayu('kayu bakar', '#8a6040', '#4a3222', 1.4, 'Z', .85, 0); h = mat('arang', '#26211f', .9, benjol=.8, frek=9, pijar=0); [(antara((.85 * cos(a), .85 * sin(a), .08), (.12 * cos(a), .12 * sin(a), 1.0), .1, k), antara((.3 * cos(a), .3 * sin(a), .76), (.1 * cos(a), .1 * sin(a), 1.03), .108, h)) for a in [2 * pi * i / 6 + .3 for i in range(6)]]
    for r, t, w, p in ((.42, 1.5, '#f2560a', 1.6), (.3, 1.2, '#ff9a1a', 2.4), (.17, .85, '#ffdf6a', 3.2)): [bubut([(0, 0)] + [(q * r * sin(pi * min(1, u * 1.02)) ** .7 * (1 - u * .5), u * t * q) for u in [j / 14 for j in range(1, 14)]] + [(0, t * q)], pijar('api' + w, w, p), (dx, dy - {1.5: 0, 1.2: .22, .85: .42}[t], .15), seg=20, rot=(ty, tx, 0)) for dx, dy, q, tx, ty in ((0, 0, 1, .05, 0), (.22, .05, .7, .22, 0), (-.24, 0, .75, -.2, .05), (.02, .22, .8, 0, -.2))]
    titik((0, -.2, .9), 420, '#ff9a48', .35); [bola(.012, (random.uniform(-.5, .6), random.uniform(-.3, .3), random.uniform(1.6, 3.2)), pijar('percik', '#ffb04a', 14), seg=8) for _ in range(28)]
    b = kayu('batang duduk', '#8a6242', '#553a28', 1.1, 'X', .85, 0); [antara((x, y, .27), (x + 1.7 * cos(r), y + 1.7 * sin(r), .27), .27, b) for x, y, r in ((-3.2, .2, .35), (1.75, .95, -.5))]; D = dict(leher=(.12, 1.95), siku=((.55, 1.1), (.5, 1.1)), tangan=((1.35, 1.0), (1.3, .95)), lutut=((.95, -.42), (.95, -.42)), kaki=((1.2, -1.7), (1.2, -1.7))); _tokoh(D, -2.35, .45, -.15, -.03, .3, **KIRI); _tokoh(D, 2.5, .6, pi + .15, -.03, .3, **KANAN)
    for i in range(9): antara((3.0 + .24 * (i % 3), -1.6, .12 + .2 * (i // 3)), (3.1 + .24 * (i % 3), -.4, .12 + .2 * (i // 3)), .11, kayu('kayu tumpuk', '#a87a50', '#6b4830', 1.4, 'Z', .85, 0))
    _helai(-8, 8, 2, 7, 9000); _hutan(((-6.5, 6.5, 1.7), (-2.6, 9, 2.0), (3.4, 8, 1.8), (7.8, 7, 1.8), (12, 12, 2.4), (-12, 11, 2.4)), ((-4.4, 12, 7), (.6, 13, 8), (5.6, 12, 7), (9, 16, 9), (-9, 15, 9))); kamera((0, -7.6, 2.1), (0, .5, 1.3), 37); return dict(terang=.45)
def eko7_pulau():
    """Rusa kutub di pulau dingin yang sepi: padang lumut, salju tersisa, dan laut di kejauhan."""
    g = mat('tundra', '#9aa05a', .95, benjol=.7, frek=5, jarak=.06, ragam=.6, gelap='#82733f', frek2=.7); H = lambda x, y: (lambda i, j: .35 * sin(i * 9) * sin(j * 5) + .06 * sin(i * 31 + j * 17) + 1.3 * max(0, 1 - ((i - .22) / .2) ** 2) * max(0, 1 - ((j - .85) / .3) ** 2))((x + 22) / 44, (y + 6) / 26); lembar(lambda i, j: (-22 + 44 * i, -6 + 26 * j, H(-22 + 44 * i, -6 + 26 * j)), 120, 80, g)
    _air((300, 260), (0, 150, -.35), '#4d86a6', .3); random.seed(12); l = mat('lumut rusa', '#d2d3a3', .95, benjol=1, frek=14, jarak=.05, ragam=.4, gelap='#b3b67e'); [bola(random.uniform(.1, .3), (x, y, H(x, y)), l, (1.2, 1, .45), 16, goyang=.4, frek=4) for x, y in [(random.uniform(-8, 8), random.uniform(-3.5, 9)) for _ in range(150)]]
    sj = mat('salju', '#f6fafc', .8, benjol=.3, frek=4); [bola(r, (x, y, H(x, y)), sj, (2.2, 1, .12), 32, goyang=.35, frek=2) for x, y, r in ((-5.4, 6, 1.1), (3.8, 8, 1.3), (6.8, 3.4, .7))]; [_batu(x, y, H(x, y) + .05, r, '#8f8e8a') for x, y, r in ((-6.5, 1.6, .7), (4.9, .2, .42), (1.1, 6.2, .5), (-1.7, -2.4, .3))]
    for x, y, r, s, m in ((-2.3, .3, .15, .3, 0), (1.7, .9, pi - .25, .28, 1), (-.2, 3.4, .5, .27, 1), (4.0, 4.4, pi + .2, .26, 0), (-4.4, 4.6, -.3, .26, 1), (.9, 7.5, .1, .25, 0)): _grup(lambda: _rusa(m), (x, y, H(x, y) + 3.6 * s), r, s)
    langit([(-1, '#8fa39a'), (0, '#eef0ee'), (.25, '#b9d0e0'), (1, '#6f9fcb')], .8); matahari((.55, .5, -.5), 2.7, '#ffeed6', 2); kamera((0, -7.2, 2.5), (0, 1.2, 1.15), 37); return dict(terang=.1)
def eko7_sungai():
    """Sungai di desa: air berbusa dan beberapa ikan mati mengambang di dekat jembatan, warga melihatnya."""
    _padang(-.02); random.seed(6); kubus((60, 6.2, .1), (0, .4, -.04), mat('dasar sungai', '#6b5238', .95), 0); _air((60, 5.6), (0, .4, .05), '#7c8a5e', .3)
    for i in range(70): x = -9 + 18 * i / 70; s = 1 if i % 2 else -1; _batu(x + random.uniform(-.1, .1), .4 + s * 2.9 + random.uniform(-.1, .1), .08, random.uniform(.16, .36), random.choice(('#a7a298', '#8e8a82')))
    b = mat('busa', '#fbfaf4', .35, lapis=.4, sss=.2); [bola(random.uniform(.03, .11), (cx + random.gauss(0, .6), cy + random.gauss(0, .3), .08), b, (1, 1, .6), 16) for cx, cy, n in ((-2.6, -.6, 34), (.9, 1.1, 30), (3.4, -.6, 34), (-4, 1.6, 26), (4.8, 1.6, 20)) for _ in range(4 * n)]
    def mati(): _ikan('#c3cbd0', '#9fa9b0', .5)
    for x, y, a, s in ((-.9, -1.0, .3, .15), (1.9, -.3, 2.6, .13), (-3.7, .6, -.4, .13), (2.7, -1.5, .5, .12)): e = _grup(mati, (x, y, .13), 0, s); e.rotation_euler = (pi / 2 - .35, 0, a)
    k = kayu('jembatan', '#a87a4c', '#6d4826', 1.2, 'Y', .7, 0); [kubus((.3, 8.4, .1), (-7.0 + .33 * i, 1, 1.0), k, .02) for i in range(5)]; [kubus((.09, 8.4, .1), (x, 1, 1.75), k, .02) for x in (-7.15, -5.5)]; [kubus((.1, .1, 1.7), (x, y, .9), k, .02) for x in (-7.15, -5.5) for y in (-2.6, -.8, 1, 2.8, 4.6)]
    _tokoh({**TUNJUK, 'tangan': ((1.5, .9), (0, .16)), 'siku': ((.8, 1.25), (-.1, 1.05))}, -3.1, 3.9, -.7, .05, .3, **KIRI); _tokoh(TEGAK, -2.1, 4.2, -1.1, .05, .3, **KANAN)
    for x, y, w, a in ((3.4, 8.5, '#f3e7d3', '#c25d3c'), (-7.6, 11, '#dfe9ef', '#6d7f94'), (11, 9.5, '#f5dcc0', '#a9523a')): rumah(x, y, 0, 5.4, 4, 2.7, w, a)
    _helai(-9, 9, 3.5, 7, 9000); _hutan(((-1.6, 9.5, 1.5), (7.6, 8.5, 1.4), (-12, 9, 1.8), (0, 16, 2.6), (13, 16, 2.6)), ((5, 20, 7), (-6, 20, 7))); _siang((.5, .5, -.7)); kamera((.2, -7.3, 3.3), (-.1, .9, .75), 37); return dict(terang=.1)
def eko7_jalak():
    """Jalak bali di dahan dekat kotak sarang, di hutan taman nasional."""
    langit([(-1, '#6f9a63'), (0, '#dcefc8'), (.3, '#a9d6d8'), (1, '#6fb2dc')], .85); matahari((.45, .55, -.7), 3.4, '#ffeccb', 2); kubus((120, 120, .2), (0, 40, -4), mat('padang jauh', '#7fae58', .95, ragam=.4, gelap='#5f8f44', frek=1), 0)
    b = kayu('dahan', '#8d7358', '#5a4633', 1.1, 'X', .85, 0); pipa([(4.6, .5, -5), (4.4, .5, 0), (4.3, .4, 2.6), (4.6, .4, 7)], .5, b); pipa([(4.4, .4, .5), (2.2, 0, .95), (-.5, -.1, .72), (-3.4, 0, 1.15), (-5.8, .1, 1.5)], .17, b, ujung=lambda t: 1.35 - t); pipa([(-1.4, 0, .85), (-2.0, .2, 1.9), (-2.4, .3, 3.0)], .08, b, ujung=lambda t: 1.2 - .9 * t); pipa([(1.6, 0, .9), (2.0, -.2, .1), (2.0, -.3, -.7)], .07, b, ujung=lambda t: 1.2 - .9 * t)
    for x, z, r, s in ((-1.75, 1.02, -.2, .24), (-.25, .82, pi + .2, .23)): _grup(_jalak, (x, -.1, z + 2.6 * s), r, s)
    k = kayu('kotak sarang', '#c98a4e', '#8a5a30', 1.3, 'Z', .7, 0); K = 1.78; kubus((.95, .85, 1.35), (2.45, -.1, K), k, .03); kubus((1.2, 1.15, .1), (2.45, -.2, K + .75), k, .03, (.14, 0, 0)); silinder(.2, .03, (2.45, -.52, K + .2), mat('lubang', '#1d1612', .9), .005, (pi / 2, 0, 0)); antara((2.45, -.5, K - .15), (2.45, -.85, K - .15), .035, k); _grup(_jalak, (2.4, -.35, K + .83 + 2.6 * .2), pi - .15, .2)
    d = mat('daun dahan', '#5a9a42', .5, lapis=.2, ragam=.4, gelap='#3c7430'); random.seed(9)
    for cx, cz, n, s in ((-2.4, 3.1, 40, .9), (-4.8, 1.7, 44, 1.0), (2.0, -.8, 26, .6), (5.2, 4.8, 50, 1.4), (-5.2, 4.4, 60, 1.3)): [bola(.3, (cx + random.gauss(0, s * .6), random.gauss(.2, .35), cz + random.gauss(0, s * .42)), d, (1, .42, .09), 14, rot=(random.uniform(-.8, .8), random.uniform(-.8, .8), random.uniform(0, 6))) for _ in range(n)]
    _hutan(()); [pohon(x, y, -4, s) for x, y, s in ((-9, 13, 3.0), (-3.5, 16, 3.4), (2.4, 14, 2.8), (8.5, 15, 3.4), (-15, 20, 4), (15, 20, 4), (0, 24, 4))]; kamera((0, -8.2, 2.2), (.1, 0, 2.15), 38, 1.1, (0, -.1, 1.6)); return dict(terang=.1)

# ---------- latar dan benda untuk alat dan diagram ----------
def eko7_bentang():
    """Potongan bentang alam 36 x 24: laut di kiri, padang dengan pohon dan kerbau, pabrik, gunung, lalu tanah dan batu bara di bawahnya. Permukaan tanahnya z = -1."""
    langit([(-1, '#d8c9ae'), (-.12, '#e9f4fb'), (.35, '#a9d2f5'), (1, '#7db4ea')], .85); matahari((.4, .65, -.7), 3, '#ffeccb', 2); G = -1.0
    kubus((60, 1, 60), (0, 46, 0), pijar('langit belakang', '#a9d4f2', .95), 0); r = mat('rumput atas', '#7fb35a', .95, benjol=.5, frek=6, ragam=.4, gelap='#5f9443'); kubus((40, 16, .7), (11.2, 6, G - .35), r, .05)
    kubus((40, 14, 13), (11.2, 6, G - 7.0), lapisan('tanah', [(0, '#6d655d'), (.2, '#857a6c'), (.42, '#9c8059'), (.7, '#8a5f3c'), (.92, '#5d3f28')], G - 13.5, G - .6, .35, .25), .05); bb = mat('batu bara', '#1f1f24', .45, lapis=.5, benjol=.9, frek=4, jarak=.1); random.seed(3)
    [bola(random.uniform(.5, .75), (1.2 + .62 * i, -1.0, G - 8.4 + .35 * sin(i * .7)), bb, (1.1, .7, .8), 16, goyang=.4, frek=3) for i in range(24)]; [_batu(x, -1.0, z, s, '#8c8378') for x, z, s in ((-6, -9.5, .7), (-3.4, -7.2, .45), (-1, -10.6, .8), (6, -5.6, .4), (14.4, -5.0, .5))]
    a = mat('air laut', '#3d8fb8', .08, lapis=1, benjol=.25, frek=2, jarak=.06); kubus((12, 14, 9.6), (-14.8, 6, G - 5.2), a, .05); kubus((14, 14, 5), (-15, 5.6, G - 11), mat('dasar laut', '#c9b286', .95, benjol=.4, frek=5), .1)
    bubut([(0, 9.4), (.8, 8.6), (2.4, 6.2), (4.4, 3.2), (7.2, 0)], lapisan('gunung', [(0, '#6d9a54'), (.42, '#7b8f68'), (.62, '#8f8c86'), (.8, '#f4f8fb')], 0, 9.4, .5, .4), (13.2, 17, G), seg=64); bubut([(0, 5.6), (1.6, 4.6), (3.6, 2.2), (5.6, 0)], mat('bukit', '#7aa862', .95, ragam=.4, gelap='#5f8d4a', frek=1), (5.6, 18, G), seg=48)
    pohon(-5.4, 1, G, 2.35); pohon(-1.6, 6.5, G, 1.7); cemara(1.4, 9, G, 5); _grup(_kerbau, (2.6, -.2, G + 1.85), pi - .15, .55); [pohon(x, y, G, s) for x, y, s in ((5.6, 9.5, 1.4), (8, 11, 1.6))]
    d = mat('pabrik', '#d9d3c8', .8, benjol=.1, frek=9); kubus((5.4, 3.6, 2.5), (12.2, 1.6, G + 1.25), d, .06); [jala('atap', [(9.5 + 1.8 * i, -.2, G + 2.5), (9.5 + 1.8 * i, 3.4, G + 2.5), (11.3 + 1.8 * i, -.2, G + 2.5), (11.3 + 1.8 * i, 3.4, G + 2.5), (9.5 + 1.8 * i, -.2, G + 3.6), (9.5 + 1.8 * i, 3.4, G + 3.6)], [(0, 2, 4), (1, 5, 3), (4, 2, 3, 5), (0, 4, 5, 1)], mat('atap pabrik', '#8e4f3a', .7), halus=False) for i in range(3)]
    [(antara((x, 2.4, G), (x, 2.4, G + 6.6), .52, mat('cerobong', '#c98a6a', .8, benjol=.2, frek=8), .38), antara((x, 2.4, G + 5.7), (x, 2.4, G + 6.2), .44, mat('pita cerobong', '#fbfaf5', .7), .41)) for x in (15.6, 16.9)]; [kubus((.7, .06, .8), (10.3 + 1.25 * i, -.22, G + 1.4), mat('jendela', '#48617c', .1, lapis=1), .03) for i in range(4)]
    m = mat('akar', '#8a6a48', .8); [pipa([(-5.4, -.6, G), (-5.4 + .8 * d1, -1.0, G - .9), (-5.4 + 1.7 * d1, -1.05, G - l)], .16, m, ujung=lambda t: 1.1 - .8 * t) for d1, l in ((-1, 2), (-.4, 2.8), (.3, 2.6), (1, 2.1))]; kamera_datar(36, 8); return dict(terang=.1)
def sungai_y(x): return 1.9 * sin(x / 5.2 + .4)
def eko7_aliran():
    """Sungai dilihat dari atas miring 52 derajat, mengalir dari kiri (hulu) ke kanan (hilir): kandang, sawah, kampung, dan pabrik tahu di tepinya. Titik (x, y, 0) jatuh di SVG (180 + 10x, 105 - 7,88y)."""
    r = mat('padang', '#8dbb66', .95, ragam=.4, gelap='#6fa04f', frek=1, benjol=.3); kubus((60, 60, .4), (0, 0, -.5), r, 0); X = [-22 + 44 * i / 120 for i in range(121)]
    def pita(l0, m, z): jala('sungai', [(x, sungai_y(x) + s * l0, z) for x in X for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(120)], m, sudut=0)
    pita(2.0, mat('tepi sungai', '#c3ab7c', .95, benjol=.5, frek=6), -.26); pita(1.55, mat('air sungai', '#4d9fc4', .08, lapis=1, benjol=.3, frek=2, jarak=.06), -.2); random.seed(4)
    for x in X[::3]:
        for s in (-1, 1): random.random() < .6 and _batu(x + random.uniform(-.3, .3), sungai_y(x) + s * (1.85 + random.uniform(-.1, .2)), -.15, random.uniform(.16, .36), '#a7a298')
    def kecil(x, y, w, a): _grup(lambda: rumah(0, 0, 0, 6, 4.4, 3, w, a), (x, y, -.3), 0, .42)
    # kandang ternak, di selatan x = -12
    k = kayu('pagar', '#a87a4c', '#6d4826', 1.2, 'X', .8, 0); y = -6.2; kecil(-14.1, y + 1.2, '#d8b98e', '#7a5638'); [kubus((4.6, .1, .14), (-11.6, q, .3), k, .02) for q in (y - 1.1, y + 1.7)]; [kubus((.14, .14, .8), (x, q, .1), k, .02) for x in (-13.8, -12.3, -10.8, -9.4) for q in (y - 1.1, y + 1.7)]; [_grup(lambda: _kerbau('#8a6a55'), p, a, .2) for p, a in (((-12.4, y, .4), .2), ((-10.6, y + .7, .4), pi - .3))]
    # sawah, di utara x = -6
    p = mat('pematang', '#9c7a4c', .95, benjol=.4, frek=7); h = mat('padi muda', '#a6cf4e', .7); a = mat('air sawah', '#8fb7a0', .1, lapis=1); [(kubus((3.1, 2.3, .3), (cx, cy, -.28), p, .08), kubus((2.8, 2.0, .3), (cx, cy, -.25), a, .02), rumput(cx - 1.3, cx + 1.3, cy - .9, cy + .9, 420, h, (.3, .55), -.1, .035)) for cx in (-7.7, -4.5) for cy in (4.6, 7.1)]
    # kampung, di selatan x = 0
    [kecil(x, y, w, t) for x, y, w, t in ((-1.6, -5.2, '#f3e7d3', '#c25d3c'), (1.9, -4.8, '#dfe9ef', '#6d7f94'), (.2, -8.0, '#f5dcc0', '#a9523a'), (3.6, -7.8, '#e9ddc8', '#c25d3c'))]
    # pabrik tahu, di utara x = 6
    d = mat('pabrik tahu', '#e6dfd0', .8); kubus((4.2, 2.6, 1.7), (6.4, 6.6, .5), d, .05); kubus((4.6, 3.0, .16), (6.4, 6.6, 1.4), mat('seng', '#9fb0ba', .4, logam=.5, benjol=.5, frek=9), .03, (.1, 0, 0)); antara((8.0, 7.2, 0), (8.0, 7.2, 4.0), .32, mat('cerobong', '#b9684a', .8), .25); [silinder(.45, .8, (4.9 + 1.05 * i, 4.7, -.3), mat('drum', '#3f7fc4', .4, lapis=.3), .04) for i in range(3)]
    _hutan(((-16, 6, 1.0), (-13, 7.6, 1.1), (-11, 4.6, .8), (12.4, 7.4, 1.1), (15.2, 5.6, 1.0), (11.2, -5.4, .9), (13.6, -7.4, 1.1), (16.4, -4.2, .9), (-5.6, -6.6, 1.0), (7.0, -7.6, 1.0), (-17, -8.6, 1.0), (1.4, 7.6, 1.0), (-.6, 6.0, .8)), ((9.8, 8.6, 2.6), (-7.4, -8.2, 2.6), (17, 8.8, 2.8))); matahari((.5, .45, -.75), 3.2, '#ffeccb', 2); langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (1, '#b9d8f2')], .75); kamera_datar(36, 52); return dict(terang=.05)
def _pasangan(i):
    if i == 0: _grup(_kerbau, (0, 0, -.9), 0, .78); _grup(_jalak_kecil, (-.9, 0, 1.52), .1, .3)
    if i == 1:
        t = mat('tangkai cabai', '#5f9a45', .5, lapis=.3); pipa([(-4.6, .3, -2.4), (-1.5, 0, -.4), (1.5, 0, .4), (4.6, .2, 2.3)], .42, t); [bola(1.3, p, t, (1.3, .5, .1), 24, rot=r) for p, r in (((-3.2, .6, .5), (.4, -.5, .8)), ((3.0, .5, -.7), (-.3, .6, -.4)))]
        for x, z in ((-2.4, -.45), (-1.1, .2), (.1, .5), (1.3, .85), (2.5, 1.4), (-.5, -.75), (.9, -.35)): bola(.42, (x, -.42, z), mat('kutu daun', '#c9d96a', .35, lapis=.5), (1.25, .9, .9), 20, rot=(0, -.5, 0)); [antara((x + .3, -.42, z + .2), (x + .75, -.6, z + .55 + d), .035, mat('sungut', '#6d6a2a', .5)) for d in (0, .2)]
    if i == 2:
        b = mat('batang inang', '#7d5a3e', .9, benjol=1, frek=5, jarak=.1, ragam=.4, gelap='#573b27'); pipa([(-1.4, .6, -4), (-1.3, .6, 0), (-1.6, .6, 4)], 1.25, b); d = mat('paku', '#5fae4a', .5, lapis=.3, ragam=.3, gelap='#3f8a36'); random.seed(3)
        for k in range(13): a = -1.9 + 3.4 * k / 12; l = random.uniform(2.4, 3.4); profil_ = [(-.4 + .4 * cos(a), -.5, .3), (-.2 + l * .55 * cos(a * .8), -1.3 + .2 * sin(k), .5 + l * .5 * (1 - abs(a) * .2)), (.2 + l * 1.05 * cos(a * .75) * (1 if a > -1.4 else -.6), -1.1, .3 - .9 * abs(a) + 1.0)]; pipa(profil_, .3, d, sisi=2, ujung=lambda t: .5 + 1.1 * sin(pi * min(1, t * .9 + .1)) * (1 - t * .55))
        bola(.7, (-.45, -.45, .2), mat('pangkal paku', '#8a6a3a', .9, benjol=.8, frek=8), (1, .8, .9), 24)
    if i == 3: _grup(_kadal, (-1.1, 0, -.6), 0, .72); _grup(_belalang, (3.1, 0, -.75), pi - .2, .42); kubus((9, 2.6, .3), (0, .2, -1.65), mat('batu datar', '#a39c90', .9, benjol=.5, frek=5), .12)
    if i == 4:
        bubut([(0, -2.8), (1.5, -2.8), (2.0, -.6), (2.15, -.6), (2.15, -.2), (1.9, -.2), (1.85, -.5), (0, -.5)], mat('pot', '#c96a45', .8), (0, 0, 0)); d = mat('daun bibit', '#5aa046', .5, lapis=.3); g = mat('batang bibit', '#79a55a', .6)
        for x, t, s in ((-.7, 3.4, 1), (.75, 2.0, .62)):
            pipa([(x, 0, -.5), (x * 1.1, 0, t * .5), (x * 1.3, 0, t)], .11, g); [bola(.75 * s, (x * 1.2 + .75 * s * cos(a), .4 * sin(a), z), d, (1.15, .55, .09), 20, rot=(0, -.35 * cos(a), a)) for z, n in ((t * .45, 2), (t * .72, 2), (t, 4)) for a in [2 * pi * q / n + z for q in range(n)]]
    if i == 5:
        r = mat('akar kacang', '#d9c3a0', .8); n = mat('bintil', '#e3a48f', .6, lapis=.2); random.seed(5); g = mat('batang bibit', '#79a55a', .6); d = mat('daun bibit', '#5aa046', .5, lapis=.3); pipa([(0, 0, .8), (.05, 0, 2.4)], .16, g); [bola(.7, (.9 * cos(a), .3 * sin(a), 2.55 + .25 * sin(a * 2)), d, (1, .65, .09), 20, rot=(0, -.3 * cos(a), a)) for a in (.3, 1.4, 2.7, 3.5, 5.6)]
        for a in (-1.15, -.75, -.35, 0, .4, .8, 1.2): P = [(0, 0, .8), (1.3 * sin(a), -.1, -.5), (2.7 * sin(a), -.1, -.9 - 1.9 * cos(a))]; pipa(P, .15, r, ujung=lambda t: 1.2 - .8 * t); [bola(random.uniform(.16, .27), (P[1][0] * (1 - q) + P[2][0] * q + .1 * s, -.25, P[1][2] * (1 - q) + P[2][2] * q), n, seg=16) for q, s in ((.05, 1), (.35, -1), (.65, 1))]
def _jalak_kecil(): _burung('#3a3a40', '#5a5a60', None, '#26262b', '#e9b43c', .3, '#fbfaf5')
def eko7_pasangan():
    """Enam pasangan makhluk hidup, kotak 10 x 7: jalak dan kerbau, kutu daun dan cabai, paku dan pohon, kadal dan belalang, dua bibit di satu pot, bakteri bintil dan akar kacang."""
    return _lembar([(lambda i=i: _pasangan(i), (0, 0, 0, 0, -.35, .2)[i], (.82, .86, .8, .95, .92, 1)[i], 0) for i in range(6)], 10, 7, 10)
def eko7_cerita_usir():
    """Tahun 1958: panci dan sendok untuk mengusir burung; kawanan burung gereja terbang di atas ladang."""
    kubus((120, 120, .2), (0, 30, -.1), mat('tanah ladang', '#b98f52', .95, benjol=.5, frek=5, ragam=.4, gelap='#94703c'), 0); kubus((60, 34, .85), (0, 24, .42), mat('hamparan gandum', '#dcb352', .95, benjol=1, frek=14, jarak=.3, ragam=.4, gelap='#b98a34'), .1); random.seed(3)
    for x, b, s in ((-1.5, '#5d7a9c', KIRI), (1.45, '#8a5a4a', KANAN)):
        a = 1 if x < 0 else -1; _tokoh(dict(leher=(.03, 1.95), siku=((.6, 1.5), (.35, 1.1)), tangan=((1.2, 2.0), (1.05, 1.35)), lutut=((.12, -1.05), (-.1, -1.05)), kaki=((.16, -2.1), (-.14, -2.1))), x, 0, 0 if a > 0 else pi, 0, .42, **{**s, 'baju': b, 'celana': '#4a4438'})
        X = x + a * .56; wadah(.26, .3, .02, mat('panci', '#aeb5bf', .3, logam=.8), (X - a * .06, -.05, 1.42), rot=(0, a * 1.2, 0)); antara((X - a * .1, -.1, 1.83), (X + a * .3, -.12, 1.72), .025, kayu('sendok', '#c98a4b', '#8e5a2c')); bola(.07, (X + a * .32, -.12, 1.7), mat('kepala sendok', '#c98a4b', .6), (1, .5, .8), 16)
    def terbang(): _burung('#94663f', '#dccbb0', '#7a4a2c', '#94663f', '#3a332e', .1, kaki=False); [bola(1, (-.3, s * 2.3, 1.6), mat('sayap terbang', '#5b3820', .7), (1.1, 2.1, .1), 24, rot=(s * .8, 0, -s * .25)) for s in (-1, 1)]
    for i in range(13): _grup(terbang, (-3.6 + .62 * i, 2 + 2.5 * random.random(), 2.9 + 1.0 * random.random()), random.uniform(-.3, .5), .12)
    _hutan(((-7, 30, 2.6), (0, 33, 3), (6, 29, 2.6), (13, 32, 3), (-14, 30, 3))); _siang((.45, .6, -.65), 3); kamera((0, -6.6, 2.1), (0, 1, 1.75), 38); return dict(terang=.05)
def eko7_cerita_belalang():
    """Tahun berikutnya: belalang memenuhi batang gandum dan bulirnya habis dimakan."""
    kubus((120, 120, .2), (0, 30, -.1), mat('tanah ladang', '#b08a55', .95, benjol=.5, frek=5, ragam=.4, gelap='#8a6a3c'), 0); random.seed(8); k = mat('batang gandum', '#cfa94a', .7); g = mat('gandum', '#e2b64a', .6)
    for i in range(150):
        x, y = random.uniform(-6, 6), random.uniform(-.4, 9); h = random.uniform(.8, 1.7); pipa([(x, y, 0), (x + random.uniform(-.1, .1), y, h * .6), (x + random.uniform(-.35, .35), y, h)], .025, k)
        if i % 6 == 0: [bola(.05, (x + s * .035, y, h + .07 * j), g, (.7, .7, 1.25), 10) for j in range(3) for s in (-1, 1)]
    for x, y, h, d in ((-2.2, -.9, 1.9, .1), (-.75, -1.1, 2.15, -.1), (.8, -1.0, 1.85, .12), (2.3, -.9, 2.1, -.12)): pipa([(x, y, 0), (x + d, y, h * .6), (x + 2 * d, y, h)], .045, k)
    for x, y, z, r, t, s in ((-2.05, -1.1, 1.1, .1, -.9, .15), (-.95, -1.3, 1.6, .2, -1.1, .16), (.85, -1.2, .8, pi, 1.0, .15), (1.05, -1.2, 1.6, pi, .8, .14), (2.05, -1.1, 1.3, .1, -.8, .15), (-1.2, .4, .15, .4, 0, .15), (.3, -.6, .15, pi - .4, 0, .16), (2.0, .6, .15, .3, 0, .14)): e = _grup(_belalang, (x, y, z + .12), 0, s); e.rotation_euler = (0, t, r)
    _hutan(((-7, 26, 2.6), (1, 29, 3), (8, 26, 2.6))); _siang((.45, .6, -.65), 2.8); kamera((0, -6.0, 1.7), (0, .5, 1.15), 40); return dict(terang=0)
def eko7_lumut():
    """Lumut kerak abu-abu kehijauan di batang pohon."""
    b = mat('kulit pohon', '#7d5f45', .95, benjol=1, frek=4, jarak=.16, ragam=.6, gelap='#4c3626', frek2=2); antara((-1.2, 0, -4), (-1.0, 0, 9), 1.9, b, 1.75, 96); random.seed(7)
    for i in range(20):
        a = random.uniform(-2.7, -.45); z = random.uniform(.2, 4.4); R = random.uniform(.16, .42); w = random.choice(('#b9c8ad', '#cfd6bd', '#a3b88f', '#d8c86a')); m = mat('lumut kerak' + w, w, .9, benjol=1, frek=12, jarak=.05); c = (-1.1 + 1.86 * cos(a), 1.86 * sin(a), z)
        for j in range(9): q = 2 * pi * j / 9; e = R * random.uniform(.55, .95); bola(R * .38, (c[0] - sin(a) * e * cos(q), c[1] + cos(a) * e * cos(q), c[2] + e * sin(q)), m, (1, 1, 1), 14, goyang=.35, frek=3)
        bola(R * .55, c, m, seg=18, goyang=.3, frek=3)
    _padang(-1.5); _hutan(()); [pohon(x, y, -1.5, s) for x, y, s in ((5, 9, 2.2), (9, 14, 2.6), (2.4, 15, 2.6), (-7, 13, 2.6), (14, 20, 3))]; _siang((.3, .75, -.55), 3); kamera((.5, -8.6, 2.4), (.55, 0, 2.3), 42, 1.2, (-1, -1.8, 2.3)); return dict(terang=.1)
def eko7_tingkat():
    """Empat tingkat dari kiri ke kanan: satu ikan, sekawanan ikan, lalu ikan bersama makhluk lain, lalu semuanya beserta air, batu, dan lumpurnya. Kotak 36 x 11."""
    i = lambda: _ikan('#f08a24'); t = lambda x, z, s: _grup(lambda: _rumpun(9, 5, '#5f9a45', .9), (x, .5, z), 0, s); _grup(i, (-13.5, 0, 1), 0, .8)
    [_grup(i, (-4.6 + x, 0, 1 + z), r, .42) for x, z, r in ((-2, 1.7, 0), (1.5, 2.2, .2), (-.3, .1, 0), (2.4, -.7, .1), (-2.3, -1.6, -.1))]
    def isi(X): _grup(i, (X - .9, -.6, 1.6), 0, .42); _grup(i, (X + 1.6, -.4, .4), pi, .36); _grup(_siput, (X + 1.9, -.9, -1.55), 0, .42); _grup(_katak, (X - 2.0, -.8, -1.45), .1, .42); t(X + .2, -2.2, .75)
    isi(4.5); isi(13.5); kubus((7.6, 3.4, .7), (13.5, .2, -2.45), mat('lumpur', '#7a5b3e', .9, benjol=.6, frek=6), .15); [_batu(13.5 + x, .3, -2.0, r) for x, r in ((-3.1, .55), (3.0, .5), (-.6, .4))]
    kubus((7.6, 3.4, 5.4), (13.5, .2, .55), mat('air kotak', '#7cc4de', .05, lapis=1, alfa=.22), .12); return _selesai(36, 6, (0, 0, 0), .2)
# alat pulau: 36 x 11, dilihat miring 30 derajat; dua keadaan ditumpuk, lumut kerak lebat di atas yang gundul
def _tundra(lebat):
    langit([(-1, '#8fa39a'), (0, '#eef0ee'), (1, '#b9d0e0')], .85); matahari((.5, .5, -.6), 2.7, '#ffeed6', 2); H = lambda x, y: .45 * sin(x * .42) * sin(y * .5 + 1) + .1 * sin(x * 1.7 + y)
    a, b = ('#9aa05a', '#7d7a44') if lebat else ('#a58d62', '#7e6644'); lembar(lambda i, j: (-24 + 48 * i, -16 + 23.5 * j, H(-24 + 48 * i, -16 + 23.5 * j) - 1.6 * max(0, j - .93) * 14), 140, 80, mat('tundra', a, .95, benjol=.7, frek=4, jarak=.08, ragam=.6, gelap=b, frek2=.5)); _air((80, 60), (0, 36, -1.2), '#4d86a6', .3)
    random.seed(12); [_batu(x, y, H(x, y), r, '#8f8e8a') for x, y, r in ((-14, 1, .8), (-3.4, 4.6, .55), (6.2, -5.4, .6), (13.4, 2.6, .9), (15.6, -6.6, .5), (-10.4, -7.4, .45))]; m = mat('lumut rusa', '#d2d3a3', .95, benjol=1, frek=9, jarak=.1, ragam=.4, gelap='#b3b67e'); n = mat('lumut sisa', '#b9b184', .95, benjol=1, frek=9, jarak=.08)
    for i in range(420 if lebat else 26): x, y = random.uniform(-18.5, 18.5), random.uniform(-12, 5.6); bola(random.uniform(.25, .62) * (1 if lebat else .55), (x, y, H(x, y)), m if lebat else n, (1.25, 1, .5), 14, goyang=.4, frek=4)
    e = mat('es', '#f3f9fc', .5, lapis=.4); [bola(r, (x, y, -1.15), e, (2.2, 1.2, .16), 20, goyang=.3) for x, y, r in ((-15, 9.4, .9), (-6, 10.6, .7), (3.4, 9.2, .8), (11.6, 10.4, 1.0))]; kamera_datar(36, 30); return dict(terang=.1)
def eko7_tundra(): return _tundra(True)
def eko7_tundra_gundul(): return _tundra(False)
def eko7_kawanan():
    """Tiga sikap rusa kutub, kotak 5 x 4: berdiri, merumput, dan berdiri menghadap kiri."""
    return _lembar(((lambda: _rusa(False), -.45, .36, -.15), (lambda: _rusa(True), -.2, .38, .2), (lambda: _rusa(False), -.45, .36, pi + .2)), 5, 4, 22)
# alat pulih: 36 x 13; burungnya hinggap di enam dahan, tindakannya berdiri di tanah
DAHAN = (4.3, 2.15, .05)   # tinggi dahan di dekat batang; ujungnya naik .5
def eko7_dahan():
    """Pohon dengan tiga pasang dahan mendatar di hutan; burung dan tindakannya ditaruh oleh alatnya."""
    langit([(-1, '#6f9a63'), (0, '#dcefc8'), (.3, '#a9d6d8'), (1, '#6fb2dc')], .85); matahari((.45, .55, -.7), 3.1, '#ffeccb', 2); kubus((70, .5, 60), (0, 40, 0), pijar('langit hutan', '#bfe0dc', .9), 0); kubus((60, 40, 1.4), (0, 14, -5.9), mat('rumput hutan', '#86b564', .95, ragam=.4, gelap='#669a4a', frek=1, benjol=.3), .05)
    b = kayu('batang', '#8d7358', '#5a4633', .8, 'Z', .85, 0); c = kayu('dahan', '#8d7358', '#5a4633', .8, 'X', .85, 0); pipa([(0, 0, -5.4), (.15, 0, -1), (-.1, 0, 3), (.1, 0, 7.5)], .85, b, ujung=lambda t: 1.25 - .6 * t)
    for z in DAHAN: [pipa([(0, 0, z - .5), (s * 4, -.1, z - .1), (s * 10, -.1, z + .2), (s * 16.4, 0, z + .5)], .26, c, ujung=lambda t: 1.4 - .95 * t) for s in (-1, 1)]
    d = mat('daun dahan', '#5a9a42', .5, lapis=.2, ragam=.4, gelap='#3c7430'); random.seed(9)
    for z in DAHAN:
        for s in (-1, 1): [bola(.42, (s * random.gauss(16.6, .8), random.uniform(.2, 1), z + .55 + random.gauss(0, .42)), d, (1, .42, .09), 14, rot=(random.uniform(-.8, .8), random.uniform(-.8, .8), random.uniform(0, 6))) for _ in range(20)]
    [bola(.45, (random.gauss(0, 2.4), random.uniform(.4, 1.6), 6.2 + random.gauss(0, .5)), d, (1, .42, .09), 14, rot=(random.uniform(-.8, .8), random.uniform(-.8, .8), random.uniform(0, 6))) for _ in range(80)]; [pohon(x, y, -5.4, t, '#7fb56a') for x, y, t in ((-14, 14, 3.0), (-7.4, 18, 3.4), (7, 16, 3.1), (14.4, 15, 2.9), (0, 24, 3.6), (-19, 22, 3.6), (20, 22, 3.6))]
    kamera_datar(36, 6); return dict(terang=.1)
def eko7_hinggap():
    """Dua sikap jalak bali, kotak 5 x 4: menghadap kanan dan kiri. Kakinya 2 satuan di bawah tengah kotak dikurangi 0,1."""
    return _lembar(((_jalak, -.232, .64, -.3), (_jalak, -.232, .64, pi + .3)), 5, 4, 6)
def _sangkar(r, h, pos, burung=True):
    k = mat('kawat sangkar', '#b98a4a', .5, lapis=.3); x, y, z = pos; [pipa([(x + r * cos(a), y + r * sin(a), z), (x + r * cos(a), y + r * sin(a), z + h * .62), (x + r * .55 * cos(a), y + r * .55 * sin(a), z + h * .92), (x, y, z + h)], .035, k, sisi=2) for a in [2 * pi * i / 16 for i in range(16)]]
    silinder(r * 1.05, .14, (x, y, z - .1), k, .04); [pipa([(x + r * cos(a), y + r * sin(a), z + q) for a in [2 * pi * i / 24 for i in range(24)]], .04, k, siklik=True, sisi=2) for q in (h * .3, h * .62)]
    if burung: _grup(_jalak, (x, y, z + .1 + 2.6 * .24), -.2, .24)
def eko7_tindakan():
    """Enam tindakan, kotak 6 x 6, semuanya berdiri di 2,8 satuan di bawah tengah kotak: kotak sarang, kandang lepas, warga penangkar, petugas patroli, pohon buah, papan larangan."""
    D = -2.8; k = kayu('tiang', '#a87a4c', '#6d4826', 1.2, 'Z', .8, 0); f = kayu('kotak', '#c98a4e', '#8a5a30', 1.3, 'Z', .7, 0)
    def sarang(): antara((0, .2, D), (0, .2, 1.2), .16, k); kubus((1.7, 1.4, 2.2), (0, 0, 1.0), f, .05); kubus((2.1, 1.9, .16), (0, -.1, 2.2), f, .04, (.14, 0, 0)); silinder(.36, .06, (0, -.68, 1.35), mat('lubang', '#1d1612', .9), .01, (pi / 2, 0, 0)); antara((0, -.6, .75), (0, -1.15, .75), .06, k)
    def kandang():
        w = mat('kawat kandang', '#8b95a3', .4, logam=.7); [antara((x, y, D), (x, y, D + 3.6), .1, k) for x in (-1.9, 1.9) for y in (-.8, .8)]; [antara((x, -.8, D + .1), (x, -.8, D + 3.5), .025, w) for x in [-1.9 + .27 * i for i in range(15)] if not .2 < x < 1.6]; [antara((-1.9, y, z), (1.9, y, z), .07, k) for y in (-.8, .8) for z in (D + .1, D + 3.5)]; kubus((4.3, 2.1, .16), (0, 0, D + 3.65), mat('atap kandang', '#4f8f5a', .7), .05); _grup(lambda: [antara((-.7 + .28 * i, 0, 0), (-.7 + .28 * i, 0, 3.1), .025, w) for i in range(6)], (1.9, -1.3, D + .2), 1.1); _grup(_jalak, (-.7, .1, D + .2 + 2.6 * .34), 0, .34); _grup(_jalak, (.4, -.2, D + 3.75 + 2.6 * .3), .1, .3)
    def warga(): _tokoh({**TUNJUK, 'siku': ((.7, 1.35), (-.1, 1.05)), 'tangan': ((1.35, 1.75), (0, .16))}, -1.2, 0, 0, D, .72, **{**KIRI, 'baju': '#d9702c'}); antara((1.25, .1, D), (1.25, .1, D + 2.5), .1, k); _sangkar(.85, 1.9, (1.25, .1, D + 2.6))
    def patroli(): _tokoh({**TEGAK, 'siku': ((.55, 1.3), (-.1, 1.05)), 'tangan': ((1.05, 1.05), (0, .16))}, 0, 0, 0, D, .8, **{**KANAN, 'baju': '#6a7a3f', 'celana': '#3f4a2c'}); h = mat('topi rimba', '#5b6636', .85); bubut([(0, .62), (.55, .6), (.72, .1), (1.25, 0), (1.25, -.07), (.7, 0), (0, .05)], h, (.02, 0, D + 4.5)); m = mat('senter', '#2b2f38', .4, logam=.5); antara((.86, -.2, D + 2.76), (1.4, -.25, D + 2.72), .11, m, .17)
    def buah(): pohon(0, 0, D, 1.55, '#5f9a4a'); random.seed(3); [bola(.17, (1.3 * cos(a) * r, -1.45 + .3 * r, D + 3.0 + 1.1 * sin(a) * r), mat('buah', '#e0562c', .35, lapis=.5), seg=18) for a, r in [(2.4 * i, .45 + .5 * (i % 4) / 3) for i in range(11)]]
    def papan(): [antara((x, .1, D), (x, .1, D + 3.2), .13, k) for x in (-1.2, 1.2)]; kubus((3.6, .22, 2.4), (0, 0, D + 3.5), mat('papan', '#f6f1e4', .7), .08); r = mat('merah larangan', '#d92d20', .5); pipa([(.88 * cos(a), -.18, D + 3.5 + .88 * sin(a)) for a in [2 * pi * i / 28 for i in range(28)]], .12, r, siklik=True); h = mat('gambar sangkar', '#2b2f38', .5); kubus((1.06, .06, .09), (0, -.15, D + 3.06), h, .01); [antara((x, -.15, D + 3.06), (x, -.15, D + 3.62 + .42 * (1 - (x / .5) ** 2) ** .5), .035, h) for x in (-.46, -.24, .24, .46)]; pipa([(.48 * cos(a), -.15, D + 3.62 + .45 * sin(a)) for a in [pi * i / 14 for i in range(15)]], .045, h); antara((0, -.15, D + 4.05), (0, -.15, D + 4.2), .05, h); _grup(_burung_hitam, (-.02, -.15, D + 3.44), 0, .13); antara((-.62, -.3, D + 4.12), (.62, -.3, D + 2.88), .11, r)
    return _lembar([(x, 0, 1, 0) for x in (sarang, kandang, warga, patroli, buah, papan)], 6, 6, 6)
def _burung_hitam(): _burung('#2b2f38', '#2b2f38', None, '#2b2f38', '#2b2f38', .35)
