"""IPA Kelas 10 bab 6, Keanekaragaman Makhluk Hidup. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, cairan, kepulan, lebur, pasang, dua_warna, loreng
from fauna import hewan, HEWAN, _mulus
from adegan_fisika import pohon, cemara
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _dalam, _padang, _teratai
from adegan_hijau import _cahaya_gambar
import json, os
PETA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'peta_nusantara.json'), encoding='utf8'))
LEMBAR = ('gajah', 'harimau', 'badak', 'komodo', 'anoa', 'maleo', 'walabi', 'cendrawasih', 'kasuari', 'orangutan', 'rangkong', 'monyet', 'kupu', 'paus', 'hiu', 'sapi', 'kuda_nil', 'ayam', 'bangau', 'ikan_kecil', 'ikan_besar', 'katak', 'udang', 'laba', 'wereng', 'lumba', 'badut', 'kakatua', 'bebek', 'pelatuk')
def s10k_fauna():
    """30 hewan untuk alat, 6 x 5 kotak berukuran 80 x 60."""
    UKUR = {'gajah': .98, 'harimau': 1.0, 'badak': 1.02, 'komodo': .86, 'anoa': 1.15, 'maleo': 1.45, 'walabi': 1.1, 'cendrawasih': .98, 'kasuari': 1.0, 'orangutan': 1.3, 'rangkong': 1.25, 'monyet': 1.25, 'kupu': 1.2, 'paus': .92, 'hiu': 1.05, 'sapi': 1.12, 'kuda_nil': 1.1, 'ayam': 1.4, 'bangau': 1.0, 'ikan_kecil': 1.9, 'ikan_besar': 1.5, 'katak': 1.9, 'udang': 1.15, 'laba': 1.45, 'wereng': 1.9, 'lumba': 1.25, 'badut': 1.9, 'kakatua': 1.3, 'bebek': 1.5, 'pelatuk': 1.45}
    for i, n in enumerate(LEMBAR):
        e, isi = hewan(n, (0, 0, 0), UKUR[n], 0 if n == 'kupu' else -.35); bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in isi if o.type in ('MESH', 'CURVE') for c in o.bound_box]; x, z = (min(p.x for p in P) + max(p.x for p in P)) / 2, (min(p.z for p in P) + max(p.z for p in P)) / 2
        e.location = (-20 + 8 * (i % 6) - x, 0, 12 - 6 * (i // 6) - z)
        for o in isi: o.visible_glossy = False
    _cahaya_gambar(2.7); kamera_datar(48, 4); return dict(tembus=True)

# ---------- pisang ----------
def _pisang(pos, s=1, w='#5da23f', batang='#93ad5c', sakit=False, benih=0, n=8, tinggi=2.4):
    a = random.Random(benih); m = mat('daun pisang ' + w, w, .5, lapis=.25, ragam=.3, gelap=campur(w, '#000000', .22), frek2=2); tl = mat('tulang pisang ' + w, campur(w, '#ffffff', .45), .6)
    with Kumpul() as g:
        antara((0, 0, 0), (0, 0, tinggi), .34, mat('batang pisang ' + batang, batang, .7, ragam=.5, gelap=campur(batang, '#5a3a20', .55)), .24)
        for i in range(n):
            q = i * 2.4 + a.uniform(-.2, .2); L = a.uniform(2.2, 2.9) * (.66 if sakit else 1); naik = (1.3 - 1.0 * i / n) if not sakit else (.25 - .6 * i / n); jatuh = .95 if not sakit else 1.25
            def fn(u, v, q=q, L=L, naik=naik, jatuh=jatuh):
                x = (u - .5) * 2 * (.3 if sakit else .5) * sin(pi * min(1, v * .92 + .06)) ** .7; r = .22 + L * v * .86; return (cos(q) * r - sin(q) * x, sin(q) * r + cos(q) * x, tinggi + L * (naik * v - jatuh * v * v) - .9 * x * x)
            lembar(fn, 8, 16, m, tebal=.02); pipa([tuple(Vector(fn(.5, v)) + Vector((0, 0, .02))) for v in (0, .25, .5, .75, .97)], .035, tl, ujung=lambda t: 1.3 - t)
    induk(g.isi, pos, (0, 0, a.uniform(0, 6)), s); return g.isi
RUPA = (('#5da23f', '#93ad5c', 2.4), ('#3f8a4c', '#7d9a55', 2.9), ('#8fb53a', '#b3b65a', 2.0), ('#7a4a4e', '#8a5a5a', 2.5), ('#4f9d8a', '#7fae9a', 2.2), ('#a6a03a', '#c0a85a', 2.7))
def s10k_kebun():
    """Dua kebun pisang: kiri satu varietas dan semuanya sakit, kanan beragam dan sebagian besar sehat."""
    _padang('#8fb866', '#6f9a4c'); t = mat('tanah kebun', '#9a6f45', .95, ragam=.5, frek=1.5, benjol=.4); a = random.Random(3)
    for x in (-5.6, 5.6): kubus((9.4, 9.2, .16), (x, 1.6, .02), t, .06)
    for i in range(3):
        for j in range(3): x, y = 2.95 * (i - 1), 2.95 * (j - 1); _pisang((-5.6 + x, 1.6 + y, .08), .92, '#b79a3f', '#9a7a46', True, 10 * i + j); k = (i * 3 + j * 2 + (i == 2)) % 6; w, b, h = RUPA[k]; _pisang((5.6 + x + a.uniform(-.2, .2), 1.6 + y, .08), .92, '#b79a3f' if (i, j) == (0, 0) else w, '#9a7a46' if (i, j) == (0, 0) else b, (i, j) == (0, 0), 40 + 10 * i + j, tinggi=h)
    kubus((.9, 9.6, .1), (0, 1.6, .04), mat('jalan kebun', '#c9b48c', .95), .04); [pohon(x, y, 0, q) for x, y, q in ((-12, 12, 2), (-5, 13, 1.8), (3, 13.5, 2.2), (11, 12, 1.9), (17, 10, 2), (-18, 10, 2.1))]
    _siang((.45, .55, -.75), 3.1); kamera((0, -19.6, 9.4), (0, 1.6, 1.7), 40); return dict(terang=.06)
def s10k_pisang():
    """Lembar 7 tanaman pisang: enam varietas sehat dan satu yang mati, kotak berukuran 50 x 56."""
    for i in range(7):
        w, b, h = RUPA[i] if i < 6 else ('#a08040', '#8a6a40', 1.9)
        for o in _pisang((-15 + 5 * i, 0, -2.7), .84, w, b, i == 6, 5 + i, 7, h): o.visible_glossy = False
    _cahaya_gambar(2.6); kamera_datar(35, 12); return dict(tembus=True)

# ---------- peta ----------
def _peta(es=False):
    S = .72; k = lambda p: ((p[0] - 118) * S, (p[1] + 1.5) * S); dasar = lambda P: _mulus([k(p) for p in P], 3); kubus((60, 40, .2), (0, 0, -.6), mat('laut dalam', '#2f78b8', .35, lapis=.4, benjol=.3, frek=1.2, jarak=.05, ragam=.25, gelap='#256399'), 0)
    pp = mat('daratan zaman es', '#cdbb7a', .9, ragam=.35, frek=.9, benjol=.3) if es else mat('laut dangkal', '#6fb9de', .35, lapis=.4)
    for n in ('sunda', 'sahul'): lempeng(dasar(PETA[n]), .3 if es else .1, pp, (0, 0, -.3 if es else -.46), tumpul=.05)
    h = mat('pulau', '#5fa850', .85, ragam=.55, gelap='#3f7f3c', frek=1.1, benjol=.6, jarak=.12)
    for P in PETA['pulau']: lempeng(dasar(P) if len(P) > 7 else [k(p) for p in P], .5, h, (0, 0, -.12), tumpul=.07)
    langit([(-1, '#aab2c6'), (0, '#eef1f8'), (1, '#ffffff')], .75); matahari((.6, -.5, -.9), 2.8, '#fff3e0', 5); kamera_datar(36, 90); return {}
def s10k_peta(): return _peta()
def s10k_peta_es(): return _peta(True)

# ---------- cerita ----------
def _gunung(x, y, r, t, w='#5f8f5a', z=0, benih=1):
    a = random.Random(benih); f = a.uniform(0, 9); P = lambda u, v: (lambda q, s: (x + r * s * cos(q) * (1 + .12 * sin(5 * q + f)), y + r * s * sin(q) * (1 + .12 * sin(4 * q + f)), z + t * (1 - s) ** 1.7 * (1 + .1 * sin(9 * q + f) * s) - .02))(2 * pi * u, max(.05, v)); return lembar(P, 90, 40, mat('gunung ' + w, w, .95, ragam=.6, frek=.6, gelap=campur(w, '#4a3a2a', .5), benjol=.8, jarak=.25), sudut=0)
def _laut(w='#3f93c9', y0=0, z=0): kubus((160, 160, .3), (0, 40 + y0, z - .15), mat('laut', w, .08, lapis=1, benjol=.7, frek=1.3, jarak=.14), 0)
def _perahu(pos, s=1, putar=0):
    with Kumpul() as g:
        k = kayu('lambung', '#8a5a34', '#5d3a22', 1, 'X', .5, .3); b = lambda u, v: (lambda x, h: (x, (v - .5) * 2 * .75 * (1 - (abs(x) / 2.9) ** 2.6) , .15 + .62 * abs((v - .5) * 2) ** 2.2 + .55 * (abs(x) / 2.9) ** 3))((u - .5) * 5.7, 0); lembar(b, 40, 16, k, tebal=.09); kubus((2.4, 1.1, .08), (0, 0, .62), kayu('geladak', '#b98a58', '#8a5f38', 1), .02)
        antara((.3, 0, .5), (.3, 0, 4.6), .07, k); antara((-1.9, 0, 1.15), (.5, 0, 1.25), .05, k); l = mat('layar', '#f3e8cf', .9, benjol=.15, frek=20); lembar(lambda u, v: (.25 - 2.1 * u * (1 - v), -.35 * sin(pi * u) * (1 - v), 1.35 + 3.1 * v), 14, 20, l, tebal=.02); lembar(lambda u, v: (.42 + 2.0 * u * (1 - v), -.28 * sin(pi * u) * (1 - v), 1.0 + 3.0 * v), 14, 20, l, tebal=.02)
        for s_ in (-1, 1): antara((-1.6, s_ * 1.5, .22), (1.7, s_ * 1.5, .22), .07, mat('cadik', '#d9c08a', .7)); [antara((x, 0, .75), (x, s_ * 1.5, .25), .04, k) for x in (-1.0, 1.1)]
    induk(g.isi, pos, (0, 0, putar), s)
def s10k_perahu():
    """Perahu layar kecil mendekati pulau bergunung."""
    _laut(); _gunung(3.5, 34, 17, 9.5, '#6b9a62', 0, 2); _gunung(-13, 40, 11, 4.5, '#7aa36a', 0, 5); _perahu((-.6, 0, -.12), 1.15, .35)
    for i in range(9): kubus((1.5, .05, .02), (-3.5 - .5 * i, -.6 + .25 * i, .02), mat('buih', '#eaf6fb', .4, alfa=.55), 0, (0, 0, .5))
    _siang((.5, .6, -.6), 2.9, .75); kamera((.5, -13.5, 3.3), (.7, 0, 2.2), 38); return dict(terang=.05)
def _dahan(p, q, r=.2): return antara(p, q, r, mat('dahan', '#7a5638', .9, benjol=.7, frek=8), r * .7)
def _rimbun(x, y, z, n=30, r=1.2, benih=1, w='#4f9a43'):
    a = random.Random(benih); m = [mat('daun rimbun' + c, c, .55, lapis=.25) for c in (w, campur(w, '#ffffff', .15), campur(w, '#1f3f1a', .25))]
    for _ in range(n): d = Vector((a.gauss(0, 1), a.gauss(0, 1), a.gauss(0, 1))).normalized() * r * a.random() ** .4; bola(.34, (x + d.x, y + d.y, z + d.z), a.choice(m), (1.3, .6, .1), 18, (a.uniform(-.9, .9), a.uniform(-.9, .9), a.uniform(0, 6)))
def _bertengger(n, pos, s, putar):
    e, isi = hewan(n, (pos[0], pos[1], pos[2] - .82 * s), s, putar)
    for o in isi:
        if o.type == 'MESH' and o.data.materials and o.data.materials[0].name.startswith('kaki '): o.hide_render = True
    k = mat('cakar', '#6b7280', .5); [bola(.13 * s, (pos[0] + (.05 + d) * s * cos(putar) + .2 * sin(putar) * t * s, pos[1] - .2 * s * t, pos[2] + .06), k, (1.2, .7, .8), 16) for t in (-1, 1) for d in (-.1, .1)]
def s10k_kakatua():
    """Kakatua putih berjambul kuning di dahan, laut dan pulau di belakangnya."""
    _laut('#58a5d3', 6, -3.2); _gunung(-7, 42, 14, 7, '#7aa36a', -3.2, 3); _dahan((-6, .2, .1), (3.6, 0, .0), .26); _dahan((1.4, 0, .05), (4.2, .3, 1.5), .16); [_bertengger('kakatua', p, q, r) for p, q, r in (((-1.3, 0, .2), 1.15, -.45), ((1.75, .1, .5), .95, -2.6))]; _rimbun(4.6, .6, 2.2, 46, 1.7, 2); _rimbun(-5.6, .4, .6, 40, 1.4, 3); _rimbun(5.2, .2, -.3, 24, 1.1, 5)
    _siang((.4, .6, -.6), 2.8, .8); kamera((.3, -13.2, 2.7), (.2, 0, 1.45), 42, 7, (0, 0, 1.4)); return dict(terang=.05)
def s10k_peta_meja():
    """Peta kertas dengan garis merah di antara Kalimantan dan Sulawesi."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#8a5f3e', '#5f3d26', .5, 'X', .45, .3), .05); kubus((10.6, 6.0, .03), (0, .1, .03), mat('kertas peta', '#eadcb8', .95, ragam=.3, gelap='#d5c08f', frek=1.5), .005, (0, 0, .06)); S = .205; m = mat('pulau peta', '#a98f5a', .95); c, s_ = cos(.06), sin(.06)
    for P in PETA['pulau']: Q = [((x - 118) * S, (y + 1.5) * S) for x, y in P]; lempeng([(x * c - y * s_, x * s_ + y * c + .1) for x, y in Q], .02, m, (0, 0, .06), tumpul=.004)
    G = [(115.75, -10.6), (115.75, -8.6), (117.2, -6.5), (118.3, -3.5), (118.7, -.5), (119.8, 2.0), (122.5, 4.2), (126.5, 4.7)]; G = [((x - 118) * S, (y + 1.5) * S) for x, y in G]; pipa([(x * c - y * s_, x * s_ + y * c + .1, .09) for x, y in G], .035, mat('tinta merah', '#c4281f', .5)); r = mat('rangka', '#7a6440', .9); [kubus(u, p, r, 0, (0, 0, .06)) for u, p in (((10.1, .03, .01), (.16, 2.85, .05)), ((10.1, .03, .01), (-.16, -2.65, .05)), ((.03, 5.5, .01), (-5.05, -.2, .05)), ((.03, 5.5, .01), (5.05, .4, .05)))]
    antara((2.2, -1.2, .12), (4.6, -2.6, .75), .05, mat('gagang pena', '#2b2f38', .4), .07); antara((1.95, -1.06, .06), (2.2, -1.2, .12), .01, mat('mata pena', '#c9a04c', .25, logam=1), .05); bubut([(0, 0), (.62, 0), (.7, .1), (.66, .62), (.3, .75), (.3, .95), (.36, 1.0), (.24, 1.0), (.24, .7), (0, .7)], mat('botol tinta', '#23354f', .1, lapis=1), (5.6, 2.2, 0)); cincin_ = pipa([(-4.4 + .85 * cos(q), -2.1 + .85 * sin(q), .16) for q in [2 * pi * i / 40 for i in range(40)]], .09, mat('kuningan lup', '#c9a04c', .25, logam=1), siklik=True); silinder(.8, .05, (-4.4, -2.1, .13), kaca_jernih(), .02); antara((-5.05, -2.7, .16), (-6.3, -3.8, .2), .12, kayu('gagang lup', '#6d4527', '#3f2716', 1, 'X'), .14)
    _dalam(); lampu((-6, -5, 9), 1100, 2.5, '#ffe9c8', (0, 0, 0)); lampu((8, -3, 6), 200, 5, '#dbe8ff', (0, 1, 0)); kamera((.2, -8.8, 10.0), (0, -.1, 0), 42); return dict(terang=.12)

# ---------- hutan ----------
def _tajuk(x, y, z, s, m, benih):
    a = random.Random(benih); return [bola(s * r, (x + dx * s, y + dy * s, z + dz * s), m, (1, 1, .85), 20, goyang=.18, frek=2.2) for dx, dy, dz, r in ((0, 0, 1.0, .72), (.42, .1, .8, .5), (-.38, .22, .78, .52), (.05, -.42, .75, .5))]
def _hutan(tempat, benih=1, s=1.0):
    """Pohon disalin dari enam tajuk, supaya ratusan pohon tetap ringan."""
    a = random.Random(benih); W = ('#3f8f3d', '#4fa046', '#2f7a3a', '#5dab4a', '#3a8544', '#6aa83f'); C = []
    for i, w in enumerate(W): C.append([(o.data, tuple(o.location)) for o in _tajuk(0, 0, 0, 1, mat('tajuk ' + w, w, .9, benjol=.7, frek=4, jarak=.15, ragam=.5), i)]); [setattr(o, 'hide_render', True) for o in list(kol.objects)[-4:]]
    for x, y in tempat:
        k = a.choice(C); u = s * a.uniform(.8, 1.2); q = a.uniform(0, 6.3); t = a.uniform(.2, .6)
        for d, p in k: o = bpy.data.objects.new('tajuk', d); kol.objects.link(o); o.location = (x + (p[0] * cos(q) - p[1] * sin(q)) * u, y + (p[0] * sin(q) + p[1] * cos(q)) * u, p[2] * u + t); o.scale = (u,) * 3; o.rotation_euler = (0, 0, q)
def s10k_hutan():
    """Hutan yang terpotong jalan dan kebun, dilihat dari udara."""
    _padang('#7fae5a', '#5f8f45'); a = random.Random(4); jalan = lambda x: 1.4 * sin(x * .22) - 1.5; T = []
    for i in range(-24, 25):
        for j in range(-9, 26):
            x, y = i * 1.15 + a.uniform(-.35, .35), j * 1.15 + a.uniform(-.35, .35); kebun = (4.5 < x < 15 and -9 < y < -2.6) or (-13 < x < -3.4 and 3.6 < y < 11)
            if abs(y - jalan(x)) > 1.95 and not kebun: T.append((x, y))
    _hutan(T, 2, 1.0); pipa([(x, jalan(x), .02) for x in range(-32, 33, 2)], .75, mat('jalan hutan', '#5a606c', .95)).scale = (1, 1, .08); pipa([(x, jalan(x), .09) for x in range(-32, 33, 2)], .05, mat('marka', '#f1ead6', .8)).scale = (1, 1, .5)
    t = mat('tanah kebun', '#a97a4c', .95, ragam=.5, frek=1.2); kubus((10.6, 6.6, .12), (9.75, -5.8, .02), t, .05); kubus((9.7, 7.6, .12), (-8.2, 7.3, .02), t, .05); m = mat('sawit muda', '#8cb64a', .85, benjol=.6, frek=4, jarak=.1)
    for x0, y0, nx, ny in ((5.3, -8.4, 9, 6), (-12.4, 4.2, 8, 7)):
        for i in range(nx):
            for j in range(ny): bola(.4, (x0 + i * 1.1, y0 + j * 1.05, .3), m, (1, 1, .6), 14, goyang=.2)
    _siang((.5, .5, -.75), 3.1); kamera((0, -23.5, 22.5), (.2, .4, 0), 40); return dict(terang=.05)
def s10k_petak():
    """Empat petak dilihat dari atas untuk alat habitat: tiga tajuk pohon dan satu lahan terbuka, 28 x 28."""
    W = ('#3f8f3d', '#4fa046', '#2f7a3a')
    for i in range(3): _tajuk(-4.2 + 2.8 * i, 0, 0, 1.28, mat('tajuk ' + W[i], W[i], .9, benjol=.7, frek=4, jarak=.15, ragam=.5), i)
    kubus((2.66, 2.66, .3), (4.2, 0, .1), mat('tanah kebun', '#b98a58', .95, ragam=.5, frek=2), .12); [bola(.27, (4.2 + x, y, .35), mat('sawit muda', '#93bb4d', .85, benjol=.6, frek=4), (1, 1, .6), 16, goyang=.2) for x in (-.65, .65) for y in (-.65, .65)]
    _cahaya_gambar(2.6); kamera_datar(11.2, 90); return dict(tembus=True)

# ---------- laboratorium ----------
def _planlet(x, y, z, s, benih):
    a = random.Random(benih); m = mat('planlet', '#5fbf4a', .45, lapis=.4); antara((x, y, z), (x, y, z + .35 * s), .05 * s, m)
    for i in range(7): q = i * 2.4 + a.uniform(-.3, .3); L = a.uniform(.45, .75) * s; bola(1, (x + cos(q) * L * .5, y + sin(q) * L * .5, z + (.3 + .07 * i) * s), m, (L * .55, L * .2, .02), 18, (0, -.65, q))
def _botol(x, y, z=0, s=1, isi=True, benih=0):
    k = kaca_jernih(); wadah(.92 * s, 2.0 * s, .06 * s, k, (x, y, z), bulat=.18 * s); silinder(.98 * s, .34 * s, (x, y, z + 1.95 * s), mat('tutup botol', '#dfe6ee', .4, lapis=.4), .06 * s)
    if isi: silinder(.85 * s, .55 * s, (x, y, z + .08 * s), mat('agar', '#e9d9a4', .25, lapis=.6, sss=.3), .06 * s); [_planlet(x + dx * s, y + dy * s, z + .6 * s, 1.15 * s, benih + i) for i, (dx, dy) in enumerate(((0, 0), (.36, .2), (-.34, .16), (.02, -.36)))]
def _anggrek(pos, s=1, w='#d978c9', benih=0, n=6, pot=True):
    a = random.Random(benih); d = mat('daun anggrek', '#3f8a45', .4, lapis=.5); k = mat('kelopak ' + w, w, .5, sss=.2); b = mat('bibir anggrek', campur(w, '#6a1a5a', .6), .5)
    with Kumpul() as g:
        if pot: bubut([(0, 0), (.75, 0), (1.0, 1.1), (1.08, 1.15), (.9, 1.2), (.85, 1.0), (0, 1.0)], mat('pot', '#b8623a', .8), (0, 0, 0))
        z = 1.1 if pot else 0
        for i in range(6): q = i * 1.05; lembar(lambda u, v, q=q: (lambda x, r: (cos(q) * r - sin(q) * x, sin(q) * r + cos(q) * x, z + 1.0 * v - 1.15 * v * v + .5 * abs(x)))((u - .5) * .55 * sin(pi * min(1, v * .85 + .12)), 1.9 * v), 6, 12, d, tebal=.05)
        T = [(0, 0, z), (.1, 0, z + 1.8), (.45, 0, z + 3.1), (1.2, 0, z + 3.9), (2.2, 0, z + 3.9)]; pipa(T, .05, mat('tangkai anggrek', '#6f8f3f', .6))
        for i in range(n):
            t = i / max(1, n - 1); P = Vector((.25 + 1.95 * t, -.15, z + 2.55 + 1.4 * sin(t * 1.65))); u = .42 - .1 * t
            for q in (90, 210, 330): bola(1, P + Vector((cos(rad(q)) * u * .75, 0, sin(rad(q)) * u * .75)), k, (u * .72, .04, u * .38), 18, (0, -rad(q), 0))
            for q in (15, 165): bola(1, P + Vector((cos(rad(q)) * u * .8, -.05, sin(rad(q)) * u * .8)), k, (u * .82, .04, u * .62), 18, (0, -rad(q), 0))
            bola(u * .3, P + Vector((0, -.12, -.06)), b, (1, .8, 1.2), 18)
    induk(g.isi, pos, (0, 0, 0), s)
def s10k_kultur():
    """Rak botol kultur jaringan dan anggrek yang sudah berbunga."""
    r = mat('rak putih', '#eef1f4', .5, lapis=.3); layar('#cfd9e2', 40, 9, 20, 3, -.2, mat('dinding lab', '#d5dee6', .95)); kubus((40, 12, .3), (0, 0, -.15), mat('meja lab', '#e6ebf0', .35, lapis=.4), .05)
    kubus((9.6, 2.6, .18), (-2.6, 1.4, 3.35), r, .05); [kubus((.2, 2.6, 6.2), (x, 1.4, 3.1), r, .04) for x in (-7.4, 2.2)]; kubus((9.6, 2.6, .18), (-2.6, 1.4, 6.3), r, .05); [kubus((8.6, .28, .12), (-2.6, .7, z), pijar('lampu tabung', '#fff4e6', 3.2), .05) for z in (3.2, 6.15)]
    for i in range(4): _botol(-6.0 + 2.25 * i, 1.2, 0, 1.05, True, 10 * i); _botol(-6.0 + 2.25 * i, 1.2, 3.45, 1.05, True, 50 + 10 * i)
    _anggrek((5.0, .2, 0), 1.18, '#d978c9', 1); langit([(-1, '#c6d0de'), (0, '#f4f8ff'), (1, '#ffffff')], .55); lampu((-6, -7, 9), 900, 3, '#ffffff', (0, 0, 2)); lampu((8, -5, 6), 350, 4, '#ffe9d8', (4, 0, 2.5)); kamera((.4, -20.6, 4.9), (.25, 0, 3.15), 42); return dict(terang=.05)
def s10k_botol():
    """Satu botol kultur untuk alat, 36 x 44."""
    _botol(0, 0, -2.05, 1.72, True, 3)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(4.4, 6); return dict(tembus=True)
def s10k_petri():
    """Cawan petri dengan koloni bakteri dan ose."""
    kubus((40, 30, .4), (0, 4, -.2), mat('meja lab', '#dfe6ee', .3, lapis=.5), .05); k = kaca_jernih(); a = random.Random(5)
    for x, y, r, w, ag in ((-3.0, -.3, 2.7, ('#f3e3a0', '#f7f1d8', '#e9b85a'), '#e7d7a0'), (3.5, .9, 2.35, ('#d9566a', '#f0a0a8', '#f7e6d8'), '#c9d6b8')):
        wadah(r, .62, .07, k, (x, y, 0), bulat=.12); silinder(r - .1, .26, (x, y, .08), mat('agar ' + ag, ag, .18, lapis=.8, sss=.3), .04)
        for i in range(46):
            q, d = a.uniform(0, 6.3), (r - .45) * a.random() ** .55; u = a.uniform(.07, .24); bola(u, (x + d * cos(q), y + d * sin(q), .35), mat('koloni ' + w[i % 3], w[i % 3], .3, lapis=.6), (1, 1, .45), 20, goyang=.08)
    antara((1.0, -3.1, .16), (5.4, -2.2, .24), .09, mat('gagang ose', '#c9762c', .4, lapis=.4), tumpul=.03); antara((-.6, -3.42, .13), (1.0, -3.1, .16), .025, mat('kawat ose', '#c9ced6', .25, logam=1)); pipa([(-.75 + .17 * cos(q), -3.45 + .17 * sin(q), .13) for q in [2 * pi * i / 20 for i in range(20)]], .025, mat('kawat ose', '#c9ced6', .25, logam=1), siklik=True)
    langit([(-1, '#c6d0de'), (0, '#f4f8ff'), (1, '#ffffff')], .6); lampu((-6, -5, 9), 1000, 3, '#ffffff', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.2, -10.4, 8.6), (.2, -.35, .1), 40); return dict(terang=.08)
def s10k_rak():
    """Tiga hewan mainan di meja: paus, hiu, dan sapi."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kerja', '#d9b184', '#b98d5c', .5, 'X', .4, .25), .05); layar('#dbe7ee', 40, 9, 20, 3, -.2, mat('dinding', '#dbe7ee', .95)); hewan('paus', (-.1, .3, -.42), .92, -.35); hewan('hiu', (-6.5, -.4, -.66), .9, -.3); hewan('sapi', (5.6, -.2, .0), .8, -.45)
    langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .7); lampu((-6, -6, 9), 1300, 3, '#fff0d8', (0, 0, 1.2)); lampu((8, -4, 6), 380, 5, '#dbe8ff', (0, 0, 1.2)); kamera((-.2, -21.2, 5.6), (-.25, 0, 1.5), 42); return dict(terang=.1)

# ---------- tempe, sawah, kolam ----------
def _tempe(pos, u, putar=0, benih=1):
    a = random.Random(benih); L, W, T = u; m = mat('miselium', '#f7f3e8', .95, benjol=1, frek=30, jarak=.05, sss=.2); d = mat('kedelai', '#d9b46a', .6, sss=.15, ragam=.3, gelap='#b98d45')
    with Kumpul() as g:
        kubus((L, W, T), (0, 0, T / 2), m, .16)
        for i in range(int(L / .42)):
            for j in range(int(T / .36)): bola(.21, (-L / 2 + .32 + i * .42 + a.uniform(-.05, .05), -W / 2 - .0, .24 + j * .36 + a.uniform(-.04, .04)), d, (1.05, .42, .8), 20, (0, a.uniform(-1, 1), 0))
        for i in range(int(W / .42)):
            for j in range(int(T / .36)): bola(.21, (L / 2, -W / 2 + .32 + i * .42 + a.uniform(-.05, .05), .24 + j * .36 + a.uniform(-.04, .04)), d, (.42, 1.05, .8), 20, (a.uniform(-1, 1), 0, 0))
    induk(g.isi, pos, (0, 0, putar))
def s10k_tempe():
    """Tempe yang diiris di atas talenan, kedelai di sampingnya."""
    kubus((40, 30, .4), (0, 4, -.2), mat('meja dapur', '#8fb0a4', .6), .05); kubus((11.2, 6.2, .42), (-.7, .3, .2), kayu('talenan', '#c08a55', '#94623a', .8, 'X', .5, .25), .2); _tempe((-2.6, .6, .42), (4.6, 2.6, 1.75), .12, 1); [_tempe((1.6 + 1.15 * i, .1 - .18 * i, .42), (.62, 2.6, 1.75), .12 + .1 * i, 5 + i) for i in range(2)]; _tempe((-1.4, -2.1, .42), (2.6, 1.5, .5), -.2, 9)
    bubut([(0, .1), (1.0, .1), (1.6, .75), (1.7, .75), (1.1, 0), (0, 0)], mat('mangkuk', '#f3ede2', .4, lapis=.6), (6.4, .9, 0)); a = random.Random(6); d = mat('kedelai mentah', '#e6c77f', .45, lapis=.4)
    for i in range(170): q, r = a.uniform(0, 6.3), 1.35 * a.random() ** .5; bola(.17, (6.4 + r * cos(q), .9 + r * sin(q), .5 + .55 * (1 - (r / 1.5) ** 2) * a.random()), d, (1, .85, .85), 14)
    for i in range(16): bola(.17, (5.6 + a.uniform(-1.0, 1.4), -1.7 + a.uniform(-.7, .5), .15), d, (1, .85, .85), 14)
    _dalam(); lampu((-6, -5, 9), 1100, 2.5, '#fff0d8', (0, 0, 0)); lampu((8, -3, 6), 260, 5, '#dbe8ff', (0, 1, 0)); kamera((.5, -11.6, 6.6), (.45, -.1, .75), 40); return dict(terang=.1)
def _rumpun(x, y, n=9, t=5.5, benih=1, w='#6fae3f', r=.45):
    a = random.Random(benih); m = mat('padi ' + w, w, .55, lapis=.2, ragam=.3, gelap=campur(w, '#234a1a', .4)); b = mat('batang padi', campur(w, '#e6e08a', .3), .6)
    for i in range(n):
        q, d = a.uniform(0, 6.3), r * a.random() ** .5; bx, by = x + d * cos(q), y + d * sin(q); h = t * a.uniform(.75, 1); antara((bx, by, 0), (bx + .15 * cos(q), by + .15 * sin(q), h * .62), .07, b, .05)
        for k in range(2):
            z0 = h * (.3 + .25 * k); v = q + a.uniform(-1, 1); L = h * .55; lembar(lambda u, s, v=v, z0=z0, L=L, bx=bx, by=by: (lambda c, e: (bx + cos(v) * e - sin(v) * c, by + sin(v) * e + cos(v) * c, z0 + L * (1.35 * s - .75 * s * s)))((u - .5) * .2 * (1 - s) ** .5, L * .75 * s), 3, 12, m, tebal=.01)
def s10k_sawah():
    """Batang padi dari dekat dengan wereng dan laba-laba pemangsanya."""
    kubus((60, 60, .2), (0, 20, -.1), mat('air sawah', '#7f9aa0', .08, lapis=1, benjol=.2, frek=3), 0); a = random.Random(7)
    for i in range(-9, 10):
        for j in range(5): _rumpun(i * 2.6 + a.uniform(-.3, .3), 7 + j * 3.4, 8, 6.4, 100 + 20 * j + i, '#77b445')
    for x, s in ((-3.3, .1), (0.2, -.05), (3.6, .12)): antara((x, 0, -.2), (x + s * 9, 0, 9), .34, mat('batang besar', '#93bd55', .5, lapis=.3, ragam=.35, gelap='#6f9a3a', frek2=1.5), .3); [antara((x + s * z - .02, 0, z), (x + s * z + .02, 0, z + .12), .39, mat('buku batang', '#7da144', .6)) for z in (1.6, 4.6)]
    m = mat('daun besar', '#6cad3c', .5, lapis=.3, ragam=.3, gelap='#4f8a2f'); [lembar(lambda u, v, x=x, d=d, z=z: (x + d * 4.2 * v, (u - .5) * .75 * (1 - v) ** .6, z + 3.6 * v - 2.9 * v * v - .5 * abs(u - .5)), 6, 20, m, tebal=.02) for x, d, z in ((-3.2, -1, 1.6), (.2, 1, 4.7), (3.8, 1, 1.7), (-3.0, -1, 4.6))]
    for x, z, q, t in ((-3.0, 1.75, 1.45, .95), (-2.85, 4.5, 1.5, .85), (.42, 2.1, 1.5, .95), (3.9, 3.1, 1.5, .9)): e, _ = hewan('wereng', (x, -.42, z), t, 0); e.rotation_euler = (.0, -1.5, -.3)
    e, _ = hewan('laba', (.1, -.75, 3.9), .95, 0); e.rotation_euler = (1.25, .35, .0)
    _siang((.4, .6, -.65), 2.8, .8); kamera((.2, -13.2, 3.4), (.25, 0, 3.05), 42, 5, (0, 0, 3)); return dict(terang=.05)
def s10k_kolam():
    """Kolam dengan bangau, katak, teratai, dan ikan di bawah air."""
    kubus((90, 60, .3), (0, 34, .15), mat('padang', '#86b75f', .95, ragam=.35, gelap='#648f46', frek=1), .1); kubus((90, 40, .3), (0, -14, -2.4), mat('dasar kolam', '#8f8458', .95, ragam=.5, frek=1), 0); kubus((90, 40, .06), (0, -16, 0), mat('air kolam', '#4f9fb5', .04, lapis=1, benjol=.25, frek=1.8, jarak=.03, alfa=.2), 0)
    a = random.Random(8)
    for i in range(40): x = a.uniform(-11, 11); bola(a.uniform(.25, .6), (x, 3.8 + a.uniform(-.4, .4), .12), mat('batu' + str(i % 3), ('#9aa09c', '#8a8f94', '#a8a498')[i % 3], .85, benjol=.3, frek=4), (1.2, .9, .6), 22, (0, 0, a.uniform(0, 3)), .25)
    hewan('bangau', (-4.6, 2.6, -.4), 1.0, -.3); hewan('ikan_besar', (1.6, -.6, -1.5), .95, .3); hewan('ikan_kecil', (-2.4, -1.4, -1.3), .8, -.2); hewan('ikan_kecil', (-1.0, .2, -1.45), .75, -.1); hewan('udang', (4.6, -1.7, -1.6), .5, -.4)
    for x, y, r, q in ((3.6, 1.2, 1.15, .4), (5.6, .2, .85, 1.6), (.4, 2.2, .8, 2.7)): _teratai(x, y, .04, r, q, x > 5)
    hewan('katak', (3.55, 1.15, .1), .72, -.5)
    for x, y, b in ((-8.2, 3.4, 1), (7.8, 3.6, 2), (9.4, 2.6, 3), (-9.8, 2.4, 4)): _rumpun(x, y, 14, 4.6, b, '#7aa845', .7)
    [pohon(x, y, .3, q) for x, y, q in ((-9, 13, 2), (-2, 15, 2.2), (5, 13, 1.9), (12, 15, 2.3))]; _siang((.45, .6, -.7), 3, .75); kamera((0, -15.6, 8.4), (0, .2, .7), 39); return dict(terang=.05)

# ---------- gambar di alat dan diagram ----------
def _jagung(x, z, w, putar=0, s=1):
    b = mat('biji jagung ' + w, w, .35, lapis=.5); k = mat('kelobot', '#9cbf5a', .7, ragam=.3)
    with Kumpul() as g:
        bola(1, (0, 0, 0), mat('tongkol', '#efe2b0', .8), (.56, .56, 1.75), 28)
        for i in range(15):
            zz = -1.45 + .205 * i; r = .6 * (1 - (abs(zz) / 1.95) ** 2.4) + .02; n = 14
            for j in range(n): q = 2 * pi * (j + .5 * (i % 2)) / n; bola(.15, (r * cos(q), r * sin(q), zz), b, (1, 1, .8), 12)
        for t in (-1, 1): lembar(lambda u, v, t=t: (t * (.25 + 1.0 * v) + (u - .5) * .7 * sin(pi * min(1, v * .9 + .1)), .1 + .5 * (u - .5) ** 2, -1.7 + 2.4 * v), 8, 12, k, tebal=.03)
        antara((0, 0, -2.2), (0, 0, -1.6), .16, k)
    induk(g.isi, (x, 0, z), (0, putar, 0), s)
def _petak_ekosistem(x, z, jenis, benih=1):
    a = random.Random(benih); t = mat('tanah diorama', '#a07a50', .95, ragam=.4, frek=1.5)
    if jenis != 'bakau': kubus((9.6, 4.4, .9), (x, 0, z - .45), t, .15); kubus((9.6, 4.4, .22), (x, 0, z + .02), mat('rumput ' + jenis, '#6fa850' if jenis == 'hutan' else '#d3b65a', .9, ragam=.35, frek=2), .1)
    if jenis == 'hutan':
        for i in range(15): u, y = a.uniform(-4.2, 4.2), a.uniform(-1.6, 1.8); h = a.uniform(1.0, 1.9); antara((x + u, y, z), (x + u, y, z + h), .1, mat('batang', '#7a5638', .8)); [bola(r, (x + u + dx, y + dy, z + h + dz), mat('tajuk d' + str(i % 3), ('#3f8f3d', '#4fa046', '#2f7a3a')[i % 3], .9, benjol=.6, frek=4), goyang=.15, seg=24) for dx, dy, dz, r in ((0, 0, .5, .78), (.45, .1, .2, .5), (-.4, -.1, .25, .5))]
    elif jenis == 'sabana':
        rumput(x - 4.6, x + 4.6, -2, 2, 900, mat('rumput kering', '#c9a644', .85), (.3, .7), z + .1, .04)
        for u, h in ((-2.6, 2.1), (2.7, 1.7)): antara((x + u, .4, z), (x + u + .2, .4, z + h), .13, mat('batang', '#7a5638', .8)); [bola(1, (x + u + .2 + dx, .4 + dy, z + h + .2 + dz), mat('tajuk sabana', '#7f9a3f', .9, benjol=.6, frek=4), (1.15, 1.0, .32), 24, goyang=.1) for dx, dy, dz in ((0, 0, 0), (.7, .2, .12), (-.7, -.1, .1))]
    else:
        kubus((9.6, 4.4, .5), (x, 0, z - .65), t, .12); kubus((9.55, 4.35, .55), (x, 0, z - .2), mat('air bakau', '#4a9fb8', .08, lapis=1, alfa=.62), .04)
        for u, y in ((-3.3, .5), (-1.1, -.2), (1.2, .6), (3.3, -.1)):
            for q in range(6): v = q * 1.05; pipa([(x + u, y, z + .95), (x + u + .45 * cos(v), y + .45 * sin(v), z + .55), (x + u + .8 * cos(v), y + .8 * sin(v), z - .45)], .06, mat('akar bakau', '#8a5f3e', .9))
            antara((x + u, y, z + .85), (x + u, y, z + 1.8), .11, mat('akar bakau', '#8a5f3e', .9)); [bola(r, (x + u + dx, y, z + 1.95 + dz), mat('tajuk bakau', '#3f8a55', .85, benjol=.6, frek=4), goyang=.15, seg=24) for dx, dz, r in ((0, .3, .72), (.55, .1, .5), (-.5, .12, .5))]
def s10k_tingkat():
    """Tiga tingkat keanekaragaman: gen, spesies, ekosistem; 360 x 340, tiga baris."""
    for x, w, q in ((-11.5, '#f2c230', .12), (0, '#6a2f6e', -.08), (11.5, '#f3ead2', .1)): _jagung(x, 12.3, w, q, 1.18)
    for x, n, u, z in ((-11.5, 'ayam', 1.45, -.4), (0, 'bebek', 1.55, -.2), (11.5, 'bangau', .98, -.7)): hewan(n, (x - .2, 0, z), u, -.35)
    for x, j in ((-11.8, 'hutan'), (0, 'sabana'), (11.8, 'bakau')): _petak_ekosistem(x, -12.6, j, 3)
    for o in kol.objects:
        if o.type in ('MESH', 'CURVE'): o.visible_glossy = False
    _cahaya_gambar(2.6); kamera_datar(36, 14); return dict(tembus=True)
def _basil(x, z, L, q, m, r=.3): kapsul_(x - L / 2 * cos(q), z - L / 2 * sin(q), x + L / 2 * cos(q), z + L / 2 * sin(q), r, m)
def kapsul_(x0, z0, x1, z1, r, m): antara((x0, 0, z0), (x1, 0, z1), r, m, tumpul=0); bola(r, (x0, 0, z0), m, seg=28); bola(r, (x1, 0, z1), m, seg=28)
def s10k_gram():
    """Bakteri di bawah mikroskop: baris atas kokus (gram positif), baris bawah basil (gram negatif); kolom bening, ungu, merah muda. 3 x 2 kotak berukuran 80 x 80."""
    W = (('bening', '#cfdbe2', .55), ('ungu', '#6436b8', 1), ('merah muda', '#e2648f', 1))
    for c, (n, w, al) in enumerate(W):
        m = mat('gram ' + n, w, .35, lapis=.6, alfa=al)
        for r in range(2):
            a = random.Random(3 + r); X, Z = -8 + 8 * c, 4 - 8 * r
            if r == 0:
                for u, v in ((-1.6, 1.5), (1.4, .3), (-1.2, -1.7), (2.0, 2.4), (2.1, -2.3)):
                    for i in range(6): q = i * 1.05 + u; d = .55 if i else 0; bola(.36, (X + u + d * cos(q), a.uniform(-.2, .2), Z + v + d * sin(q)), m, seg=28)
            else:
                for u, v, q in ((-2.0, 2.0, .5), (.6, 2.5, -.4), (2.3, .9, 1.2), (-1.0, .3, -.9), (1.0, -.9, .3), (-2.4, -1.3, 1.4), (-.4, -2.5, .1), (2.3, -2.4, -.8)): _basil(X + u, Z + v, 1.05, q, m, .29)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.4); kamera_datar(24, 0); return dict(tembus=True)
def s10k_bentuk():
    """Delapan bentuk bakteri, 4 x 2 kotak berukuran 90 x 100; tulisannya ditambahkan kode."""
    b, h, j = (mat('bakteri ' + w, w, .35, lapis=.6, benjol=.1, frek=10) for w in ('#4f8fe0', '#3fae7c', '#ef8a3a')); C = [(-13.5 + 9 * (i % 4), 6.6 - 10 * (i // 4)) for i in range(8)]; a = random.Random(2)
    x, z = C[0]; bola(1.0, (x, 0, z), b); x, z = C[1]; bola(.95, (x - .85, 0, z), b); bola(.95, (x + .85, 0, z), b)
    x, z = C[2]; [bola(.62, (x - 2.9 + .97 * i, 0, z + .55 * sin(i * 1.0)), b) for i in range(7)]
    x, z = C[3]; [bola(.62, (x + u, a.uniform(-.5, .3), z + v), b) for u, v in ((0, 0), (1.0, .3), (-1.0, .2), (.45, 1.1), (-.55, 1.1), (.5, -.95), (-.5, -.95), (1.35, -.6), (-1.45, -.7), (0, 1.95))]
    x, z = C[4]; kapsul_(x - 1.3, z - .5, x + 1.3, z + .5, .78, h); x, z = C[5]; [kapsul_(x - 2.75 + 1.95 * i, z + .1 * (i % 2), x - 1.75 + 1.95 * i, z + .1 * (i % 2), .48, h) for i in range(4)]
    x, z = C[6]; pipa([(x - 1.4, 0, z - .9), (x - .9, 0, z + .5), (x + .4, 0, z + 1.0), (x + 1.5, 0, z + .35)], .55, j, ujung=lambda q: .82 + .5 * sin(pi * q)); bola(.45, (x - 1.4, 0, z - .9), j); bola(.45, (x + 1.5, 0, z + .35), j)
    x, z = C[7]; pipa([(x - 2.9 + 5.8 * i / 60, .55 * cos(i * .52), z + .78 * sin(i * .52)) for i in range(61)], .36, j)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(36, 0); return dict(tembus=True)
def s10k_daun():
    """Daun yang diuraikan, lima keadaan dari baru jatuh sampai tinggal tulangnya, 5 kotak berukuran 90 x 70."""
    a = random.Random(5); W = ('#c98a2e', '#a8702c', '#845a2c', '#64482a', '#523d28')
    for i, w in enumerate(W):
        x0 = -18 + 9 * i; tepi = _mulus([(-3.6, 0), (-2.4, 1.35), (-.6, 1.95), (1.4, 1.55), (3.3, .1), (1.4, -1.5), (-.6, -1.9), (-2.4, -1.3)], 6); m = mat('daun jatuh ' + w, w, .8, ragam=.45, gelap=campur(w, '#000000', .35), frek=3, benjol=.4); t = mat('tulang daun ' + w, campur(w, '#f0dcb0', .3), .7); L = []
        for _ in range((0, 4, 11, 17, 0)[i]):
            for _ in range(60):
                u, v, r = a.uniform(-2.6, 2.4), a.uniform(-1.35, 1.35), a.uniform(.14, (0, .3, .42, .52, 0)[i])
                if (u / 3.0) ** 2 + (v / 1.6) ** 2 < .82 and abs(v) > r * .75 and all((u - p) ** 2 + (v - q) ** 2 > (r + s_ + .07) ** 2 for p, q, s_ in L): L.append((u, v, r)); break
        if i < 4: lempeng([(x0 + u, v) for u, v in tepi], .1, m, (0, 0, 0), (pi / 2, 0, 0), lubang=[[(x0 + u + r * (1 + .25 * sin(3 * q + u)) * cos(q), v + r * (1 + .25 * sin(3 * q + u)) * sin(q)) for q in [2 * pi * k / 16 for k in range(16)]] for u, v, r in L], tumpul=.02)
        pipa([(x0 - 4.1, -.1, -.35), (x0 - 3.4, -.1, 0), (x0, -.1, .05), (x0 + 3.1, -.1, .08)], .085, t, ujung=lambda q: 1.25 - .8 * q)
        for u in (-2.4, -1.4, -.4, .6, 1.6):
            for s_ in (-1, 1): h = 1.25 * (1 - (abs(u + .3) / 3.4) ** 2); pipa([(x0 + u, -.09, .02), (x0 + u + .55, -.09, s_ * h * .6), (x0 + u + .95, -.09, s_ * h)], .035, t)
        if i == 4: [bola(a.uniform(.04, .11), (x0 + a.uniform(-3.2, 3.2), 0, a.uniform(-1.5, 1.5)), mat('remah daun', '#4a3524', .9), (1, .4, .7), 10) for _ in range(46)]
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(45, 0); return dict(tembus=True)
def _jamur(x, z, s=1, w='#b5442f', y=0):
    k = mat('batang jamur', '#f2e8d2', .75, benjol=.2, frek=8); bubut([(0, 0), (.42, 0), (.34, .8), (.28, 1.9), (0, 1.9)], k, (x, y, z)).scale = (s,) * 3; bubut([(0, 1.72), (.5, 1.62), (1.25, 1.72), (1.42, 1.85), (1.25, 2.35), (.75, 2.75), (0, 2.92)], mat('payung ' + w, w, .4, lapis=.5), (x, y, z)).scale = (s,) * 3; a = random.Random(int(x * 10))
    for i in range(9): q, t = i * 2.4, .25 + .6 * (i / 9); bola(.12 * s, (x + 1.28 * t * cos(q) * s, y + 1.28 * t * sin(q) * s, z + (2.92 - 1.0 * t ** 2.2) * s), mat('bintik', '#fbf6ea', .6), (1, 1, .4), 14)
def s10k_jamur():
    """Jamur di atas tanah dan miselium di bawahnya, 360 x 230."""
    kubus((35.6, 3, 12.4), (0, .8, -5.6), mat('tanah gelap', '#6b4a2f', .95, ragam=.5, frek=1, benjol=.4), .25); kubus((35.7, 3.1, .5), (0, .8, .5), mat('serasah', '#8a6a3c', .95, ragam=.6, frek=3, benjol=.6), .15); a = random.Random(9)
    for i in range(70): x = a.uniform(-17, 17); bola(1, (x, a.uniform(-.6, 2), .82 + a.uniform(0, .15)), mat('daun kering' + str(i % 3), ('#b8762c', '#9a5a2a', '#c9983c')[i % 3], .85), (a.uniform(.5, .9), .3, .05), 14, (a.uniform(-.3, .3), a.uniform(-.3, .3), a.uniform(0, 6)))
    for x, s_ in ((-8.6, 2.3), (-2.8, 1.45), (6.2, 2.0)): _jamur(x, .6, s_, '#b5442f')
    h = mat('hifa', '#f6efdd', .5, pijar=.12); jumlah = [0]
    def cabang(x, z, q, r, L, d):
        if d == 0 or jumlah[0] > 210: return
        jumlah[0] += 1; P = [(x, -.78, z)]
        for _ in range(4): q += a.uniform(-.32, .32); x += cos(q) * L / 4; z += sin(q) * L / 4; z = max(-11.2, min(.2, z)); P.append((max(-17.3, min(17.3, x)), -.78, z))
        pipa(P, r, h, ujung=lambda t: 1.1 - .4 * t); cabang(x, z, q + a.uniform(.25, .8), r * .78, L * .86, d - 1); cabang(x, z, q - a.uniform(.25, .8), r * .78, L * .86, d - 1)
    for x in (-8.6, -2.8, 6.2):
        jumlah[0] = 0
        for q in (-2.75, -2.1, -1.57, -1.0, -.4): cabang(x, .3, q, .115, 3.0, 5)
    _cahaya_gambar(2.6); kamera_datar(36, 6, (0, 0, -2.2)); return dict(tembus=True)
def s10k_lima():
    """Lima kingdom: bakteri, paramecium, jamur, paku, kupu-kupu; 5 kotak berukuran 72 x 84."""
    b = mat('bakteri ungu', '#7a5bd0', .35, lapis=.6); a = random.Random(2)
    for u, v, q in ((-1.1, 1.2, .5), (.9, .6, -.7), (-.4, -.9, .1), (1.3, -1.5, 1.1), (-1.8, -.4, 1.5)): _basil(-14.4 + u, v, 1.0, q, b, .42); [pipa([(-14.4 + u - .75 * cos(q), 0, v - .75 * sin(q)), (-14.4 + u - 1.2 * cos(q) + .15, 0, v - 1.2 * sin(q) + k * .25), (-14.4 + u - 1.7 * cos(q), 0, v - 1.7 * sin(q) - k * .1)], .035, b) for k in (-1, 1)]
    P = _mulus([(-2.6, -.3), (-1.7, .95), (.2, 1.2), (2.2, .75), (2.75, -.1), (1.6, -.95), (.1, -.7), (-1.4, -1.0)], 6); c = mat('paramecium', '#8fd0c8', .25, lapis=.7, alfa=.72, sss=.2); K = [(-7.2 + (x * cos(.5) - y * sin(.5)) * .95, (x * sin(.5) + y * cos(.5)) * .95) for x, y in P]; lempeng(K, .9, c, (0, 0, 0), (pi / 2, 0, 0), tumpul=.3); i_ = mat('inti sel', '#3f7f8a', .4, lapis=.4); bola(.5, (-7.1, -.35, .1), i_, (1.3, .6, .9)); [bola(.2, (-7.2 + u, -.4, v), mat('vakuola', '#e8f7f4', .2, lapis=.6), seg=18) for u, v in ((-1.2, -.7), (1.3, .7), (.8, -.2), (-.6, .75))]
    for k in range(0, len(K), 1): x, y = K[k]; dx, dy = x + 7.2, y; n = (dx * dx + dy * dy) ** .5; antara((x, 0, y), (x + dx / n * .38, 0, y + dy / n * .38), .025, mat('silia', '#6fb5ad', .5))
    _jamur(-.55, -3.0, 1.45, '#c9762c'); _jamur(1.6, -3.0, .85, '#c9762c', .5)
    d = mat('paku', '#4f9f43', .55, lapis=.3); 
    for q, L in ((-.75, 4.6), (-.25, 5.6), (.3, 5.4), (.8, 4.4)):
        T = [(7.2 + q * 3.1 * (u / 10) ** 1.2, 0, -3.1 + L * (u / 10) * (1 - .18 * (u / 10) * abs(q) * 2)) for u in range(11)]; pipa(T, .06, d, ujung=lambda t: 1.2 - .8 * t)
        for u in range(2, 11):
            for s_ in (-1, 1): l = .85 * (1 - .75 * (u / 10)) + .12; x, _, z = T[u]; bola(1, (x + s_ * l * .55, 0, z + .12), d, (l * .6, .04, .15), 14, (0, s_ * -.35, 0))
    with Kumpul() as g: HEWAN['kupu']()
    induk(g.isi, (14.4, 0, -2.6), (0, 0, 0), 1.35)
    for o in kol.objects:
        if o.type in ('MESH', 'CURVE'): o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(36, 4); return dict(tembus=True)
def s10k_simbiosis():
    """Tiga pasangan: ikan badut dan anemon, benalu di dahan, anggrek di batang; 3 kotak berukuran 120 x 116."""
    a = random.Random(4); n = [mat('tentakel' + w, w, .4, lapis=.5, sss=.3) for w in ('#d98ad0', '#c56fc0', '#e8a8dc')]; bubut([(0, 0), (2.6, 0), (2.9, .8), (2.4, 1.5), (0, 1.6)], mat('badan anemon', '#a8548f', .6), (-12, .5, -5.4))
    for i in range(84): q, d = a.uniform(0, 6.3), 2.6 * a.random() ** .5; x, y = -12 + d * cos(q), .5 + d * sin(q) * .8; h = a.uniform(2.2, 3.6); pipa([(x, y, -4.0), (x + .4 * cos(q), y, -4.0 + h * .5), (x + .9 * cos(q) + a.uniform(-.5, .5), y, -4.0 + h)], .17, n[i % 3], ujung=lambda t: 1.1 - .35 * t)
    hewan('badut', (-12.9, -2.2, -1.9), 1.75, -.25); hewan('badut', (-9.7, 1.2, 1.1), 1.2, .3 + pi)
    k = mat('dahan inang', '#7a5638', .9, benjol=.8, frek=5); pipa([(-5.6, 0, -3.4), (-2.0, 0, -1.6), (1.5, 0, -.9), (5.4, 0, 1.6)], .75, k, ujung=lambda t: 1.25 - .5 * t); b = [mat('benalu' + w, w, .45, lapis=.4) for w in ('#8fae3a', '#a9b84a', '#7f9f35')]
    for i in range(13): q = -1.4 + 2.8 * i / 12; L = a.uniform(2.2, 3.4); T = [(.3, -.2, -1.0), (.3 + L * .5 * sin(q), -.5, -1.0 + L * .55 * cos(q)), (.3 + L * sin(q), -.5 + a.uniform(-.4, .4), -1.0 + L * cos(q))]; pipa(T, .08, mat('ranting benalu', '#8a7a4a', .8)); [bola(1, Vector(T[2]) + Vector((a.uniform(-.7, .7), a.uniform(-.4, .3), a.uniform(-.6, .7))), b[(i + j) % 3], (.62, .22, .06), 16, (a.uniform(-.8, .8), a.uniform(-1.2, 1.2), a.uniform(0, 6))) for j in range(6)]
    for i in range(9): bola(.17, (.3 + a.uniform(-1.8, 1.8), -1.0, .6 + a.uniform(-.8, 1.4)), mat('buah benalu', '#e2543a', .3, lapis=.7), seg=16)
    antara((13.6, .8, -6), (12.9, .8, 6), 1.5, mat('kulit batang', '#8a6a4a', .95, benjol=1, frek=3, jarak=.2, ragam=.4), 1.35); _anggrek((11.4, -1.3, -1.9), 1.12, '#f0a8c8', 2, 6, False); _anggrek((13.3, -1.3, -3.6), .95, '#f6d25a', 5, 5, False); [pipa([(11.6 + a.uniform(-.8, 1.8), -1.0, -2 - a.uniform(0, 1.6)), (11.5 + a.uniform(-.8, 1.9), -1.1, -3.4), (11.7 + a.uniform(-1.0, 1.9), -.9, -4.8)], .07, mat('akar anggrek', '#d9dcc8', .7)) for _ in range(9)]
    for o in kol.objects:
        if o.type in ('MESH', 'CURVE'): o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(36, 6); return dict(tembus=True)
