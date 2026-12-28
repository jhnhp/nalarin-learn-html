"""Benda di alat dan diagram bab Gerak dan Gaya. Latarnya tembus; 1 satuan Blender = 10 satuan SVG.
Orang, kendaraan, tas, dan gerobaknya bisa dipakai lagi di bab lain."""
from kit import *
from adegan_fisika import pohon
from adegan_gaya import _lampu_benda, _lintasan

# ---------- perkakas ----------
def _selesai(lebar, miring=10, pusat=(0, 0, 0), terang=0):
    _lampu_benda(); kamera_datar(lebar, miring, pusat); return dict(tembus=True, terang=terang)
def _di(x, y, H): return x / 10 - 18, (H / 2 - y) / 10   # letak di SVG selebar 360 -> x dan z di Blender
def kapsul(p, q, r, m, r2=None):
    r2 = r2 or r; antara(p, q, r, m, r2, tumpul=0); bola(r, p, m, seg=32); bola(r2, q, m, seg=32)
def profil(titik, tebal, m, y=0, tumpul=.1, seg=4):
    """Bidang (x, z) yang ditebalkan ke arah y, tepinya tumpul."""
    bm = bmesh.new(); v = [bm.verts.new((x, y - tebal / 2, z)) for x, z in titik]; f = bm.faces.new(v); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, tebal, 0), verts=[e for e in g['geom'] if isinstance(e, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if tumpul: bmesh.ops.bevel(bm, geom=[e for e in bm.edges], offset=tumpul, segments=seg, profile=.5, affect='EDGES', clamp_overlap=True)
    return dari_bm('profil', bm, m, (0, 0, 0), (0, 0, 0), True, 35)
def cakram(x, y, z, r, t, m, tumpul=.03): return silinder(r, t, (x, y + t / 2, z), m, tumpul, (pi / 2, 0, 0))
def cincin(x, y, z, r, tebal, m): return pipa([(x + r * cos(2 * pi * i / 24), y, z + r * sin(2 * pi * i / 24)) for i in range(24)], tebal, m, siklik=True)
def ban(x, y, z, r, t=.18):
    cakram(x, y, z, r, t, mat('ban', '#23252c', .75), .06); cakram(x, y - .03, z, r * .6, t, mat('velg', '#c3c8d2', .3, logam=.8), .03); cakram(x, y - .06, z, r * .17, t, mat('poros', '#4a4f5b', .4), .01)
    for i in range(5): a = 2 * pi * i / 5; kubus((r * .2, .04, r * .1), (x + r * .38 * cos(a), y - t / 2 - .05, z + r * .38 * sin(a)), mat('lubang', '#3a3e48', .6), .01, (0, -a, 0))

def orang(sendi, baju='#2f6fd0', celana='#33415c', arah=1, rambut='#2a1d18', kulit='#c98d62', helm=None, kuncir=False, dy=.32):
    """Tokoh mainan setinggi kira-kira 5,6 satuan, menghadap `arah` (1 kanan, -1 kiri), pinggul di (0, 0).
    sendi: leher, siku, tangan, lutut, kaki. Tiga yang terakhir dan siku berisi dua titik (kiri, kanan) berupa (x, z)."""
    b, c, k, s = mat('baju', baju, .75, benjol=.15, frek=18), mat('celana', celana, .8, benjol=.15, frek=18), mat('kulit', kulit, .55, sss=.15), mat('sepatu', '#f2f2ee', .5); t = lambda p, y: (p[0] * arah, y, p[1]); lx, lz = sendi['leher']
    kapsul((0, 0, .1), t((lx * .92, lz * .86), 0), .43, b, .47); kapsul((0, -.13, 0), (0, .13, 0), .40, c)
    kx, kz = lx + sendi.get('tunduk', .06), lz + .78; antara(t((lx, lz * .9), 0), t((kx, kz), 0), .17, k); bola(.60, t((kx, kz), 0), k, (1, .95, 1.06)); bola(.10, t((kx + .60, kz - .06), 0), k)
    if helm: bola(.70, t((kx - .04, kz + .08), 0), mat('helm', helm, .2, lapis=1)); kubus((.35, .86, .34), t((kx + .52, kz + .05), 0), mat('kaca helm', '#1d2430', .08, lapis=1), .1)
    else:
        r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.635, t((kx - .12, kz + .13), 0), r, (1, 1, .98), goyang=.05)
        if kuncir: bola(.3, t((kx - .78, kz + .22), 0), r); kapsul(t((kx - .85, kz + .15), 0), t((kx - 1.0, kz - .75), 0), .23, r, .1)
        for y in (-.24, .24): bola(.065, t((kx + .545, kz + .02), y), mat('mata', '#1c1512', .2))
    for i, y in enumerate((-dy, dy)):
        l, f = sendi['lutut'][i], sendi['kaki'][i]; kapsul((0, y * .75, 0), t(l, y * .8), .30, c, .25); kapsul(t(l, y * .8), t(f, y * .8), .25, c, .19); bola(.27, t((f[0] + .15, f[1] - .10), y * .8), s, (1.55, .85, .72))
        g, h = sendi['siku'][i], sendi['tangan'][i]; yy = y * 1.62; bahu = t((lx * .9, lz * .86), yy * .85); kapsul(bahu, t(g, yy), .21, b, .18); kapsul(t(g, yy), t(h, yy), .15, k, .13); bola(.18, t(h, yy), k)

DIAM = dict(leher=(0, 2.0), siku=((-.1, .9), (.1, .9)), tangan=((.1, -.05), (.25, -.05)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
def _jalan(q):
    """Sikap berjalan pada bagian q (0..1) dari satu ayunan penuh."""
    def tungkai(a): s, c = sin(a), cos(a); return (.62 * s + .12, -1.02), (.95 * s - .10 + .1 * max(0, c), -2.08 + .32 * max(0, c))
    a = 2 * pi * q; k1, f1 = tungkai(a); k2, f2 = tungkai(a + pi); lengan = lambda s: ((-.15 + .45 * s, .95), (.12 + .85 * s, .15))
    g1, h1 = lengan(-sin(a)); g2, h2 = lengan(sin(a)); return dict(leher=(.12, 2.0), siku=(g1, g2), tangan=(h1, h2), lutut=(k1, k2), kaki=(f1, f2))

def mobil(x, z, w='#2f62d9', s=1):
    """Mobil keluarga menghadap kanan, panjang 3,8 satuan; z = permukaan jalan."""
    c = mat('cat', w, .25, lapis=1); g = mat('kaca mobil', '#1f2c3f', .06, lapis=1); d = mat('plastik', '#2b2e37', .6)
    with Kumpul() as k:
        profil([(-1.88, .42), (-1.9, .95), (-1.72, 1.12), (-1.0, 1.18), (.62, 1.16), (1.5, 1.02), (1.88, .84), (1.9, .42), (1.75, .3), (-1.78, .3)], 1.6, c, 0, .09)
        profil([(-1.55, 1.08), (-1.12, 1.62), (-.8, 1.72), (.1, 1.70), (.45, 1.58), (1.05, 1.08)], 1.42, g, 0, .07); profil([(-1.18, 1.62), (-.8, 1.76), (.1, 1.74), (.42, 1.62), (.1, 1.66), (-.8, 1.67)], 1.38, c, 0, .02)
        for u, v in (((-.36, 1.7), (-.36, 1.1)), ((.40, 1.6), (.98, 1.1)), ((-1.14, 1.62), (-1.52, 1.1))): antara((u[0], -.72, u[1]), (v[0], -.76, v[1]), .055, c)
        for a in (-1.14, 1.16):
            cakram(a, -.72, .40, .47, .2, d, .02); ban(a, -.78, .38, .38, .2); ban(a, .7, .38, .38, .2)
        kubus((.06, .30, .13), (1.86, -.6, .82), mat('lampu', '#fff3c8', .1, pijar=.7), .02); kubus((.06, .30, .16), (-1.88, -.6, .92), mat('lampu belakang', '#e23b30', .2, pijar=.3), .02)
        for a in (-.12, -1.0): kubus((.24, .05, .05), (a, -.82, 1.0), d, .02)
    induk(k.isi, (x, 0, z), skala=s)

def peti(xc, z, L, y=0, bilah=5):
    """Peti kayu bersisi L, alasnya di ketinggian z."""
    p = kayu('peti', '#d8a262', '#a9733c', .8 * 4.8 / L, 'X', .5, .1); pt = kayu('peti tegak', '#c98f50', '#96622f', .8 * 4.8 / L, 'Z', .5, .1); pk = mat('paku', '#5a5f6b', .35, logam=1); q = L / 4.8; c = z + L / 2
    kubus((L * .9, L * .9, L * .9), (xc, y, c), mat('dalam', '#6b4322', .9), 0)
    for i in range(bilah):
        h = L / bilah; w = z + h * (i + .5)
        for s in (-1, 1): kubus((L - .1 * q, .22 * q, h - .05 * q), (xc, y + s * (L / 2 - .15 * q), w), p, .03 * q); kubus((.22 * q, L - .5 * q, h - .05 * q), (xc + s * (L / 2 - .15 * q), y, w), p, .03 * q)
        kubus((L - .1 * q, h - .05 * q, .22 * q), (xc, y - L / 2 + h * (i + .5), z + L - .1 * q), p, .03 * q)
    for s in (-1, 1):
        kubus((.62 * q, .2 * q, L), (xc + s * (L / 2 - .31 * q), y - L / 2 - .05 * q, c), pt, .04 * q); kubus((L - 1.2 * q, .2 * q, .62 * q), (xc, y - L / 2 - .05 * q, c + s * (L / 2 - .31 * q)), p, .04 * q)
        for t in (-1, 1): silinder(.1 * q, .06 * q, (xc + s * (L / 2 - .31 * q), y - L / 2 - .12 * q, c + t * (L / 2 - .3 * q)), pk, .02 * q, (pi / 2, 0, 0))
def papan_lantai(x0, x1, z, t=.3, dalam=3, a='#cfa06a', b='#a87843'):
    k = [kayu(f'lantai {i}', campur(a, w, .12), b, .8, 'X', .45, .2) for i, w in enumerate(('#000000', '#ffffff', a))]; n = 4
    for j in range(n):
        x = x0
        while x < x1 - .01: w = min(random.uniform(3, 6), x1 - x); w = x1 - x if x1 - x - w < 1 else w; kubus((w - .04, dalam / n - .02, t), (x + w / 2, -dalam / 2 + dalam / n * (j + .5), z - t / 2), random.choice(k), .035); x += w

def tas(x, z, s=1, w='#d8483a'):
    """Tas sekolah, tinggi 4 dan lebar 3,4 pada skala 1; z = alasnya."""
    k, g, h = mat('kain', w, .8, benjol=.3, frek=26), mat('kain tua', campur(w, '#000000', .28), .8, benjol=.3, frek=26), mat('logam', '#c9ccd4', .3, logam=1)
    with Kumpul() as q:
        profil([(-1.6, .1), (-1.62, 2.5), (-1.25, 3.4), (-.6, 3.75), (.6, 3.75), (1.25, 3.4), (1.62, 2.5), (1.6, .1)], 1.7, k, 0, .32, 6); profil([(-1.2, .3), (-1.2, 1.6), (1.2, 1.6), (1.2, .3)], .7, g, -.95, .2, 5)
        pipa([(-1.2, -1.32, 1.35), (0, -1.36, 1.38), (1.2, -1.32, 1.35)], .035, h); kubus((.09, .05, .26), (.8, -1.38, 1.22), h, .02); pipa([(-1.45, -.85, 2.35), (-.9, -.88, 2.95), (0, -.9, 3.15), (.9, -.88, 2.95), (1.45, -.85, 2.35)], .04, h)
        pipa([(-.55, 0, 3.7), (-.5, 0, 4.25), (0, 0, 4.42), (.5, 0, 4.25), (.55, 0, 3.7)], .12, g); [pipa([(i * 1.2, .5, 3.2), (i * 1.95, .3, 2.4), (i * 1.9, .3, 1.0), (i * 1.5, .5, .4)], .13, g) for i in (-1, 1)]
    induk(q.isi, (x, 0, z), skala=s)

def gerobak(x, z, n=0, beroda=True):
    """Gerobak kecil sepanjang 5,4 satuan berisi n kotak 1 kg (4 per lapis)."""
    m = kayu('gerobak', '#c98a4b', '#8e5a2c', .9, 'X', .45, .3); b = mat('besi', '#59606e', .4, logam=.8); kubus((5.4, 2.6, .26), (x, 0, z + 1.23), m, .05); kubus((5.2, .14, .34), (x, -1.32, z + 1.0), b, .04)
    kubus((.16, 2.6, .7), (x - 2.62, 0, z + 1.62), m, .04); antara((x + 2.7, 0, z + 1.2), (x + 3.0, 0, z + 1.2), .09, b)
    for a in (-1.5, 1.5) if beroda else (): roda_gerobak(x + a, z + .7)
    for i in range(n): kotak_kg(x + (-1.71 + 1.14 * (i % 4)), z + 1.36 + 1.06 * (i // 4))
def roda_gerobak(x, z):
    cakram(x, -1.42, z, .70, .3, mat('karet', '#2a2c34', .7), .08); cakram(x, -1.47, z, .5, .3, mat('velg', '#e9b43c', .4, lapis=.4), .03); cakram(x, -1.52, z, .14, .3, mat('poros', '#59606e', .3, logam=1), .02)
    for i in range(4): a = pi / 4 + pi / 2 * i; cakram(x + .3 * cos(a), -1.485, z + .3 * sin(a), .10, .3, mat('lubang', '#5b4210', .7), .01)
def kotak_kg(x, z):
    i = random.random(); kubus((1.08, 1.5, 1.02), (x, 0, z + .51), mat('kardus', campur('#4f86c6', '#6fa3dc', i), .6, benjol=.1, frek=20), .07); kubus((.24, 1.52, 1.03), (x, 0, z + .51), mat('pita', '#f1e7cf', .6), .02)

def papan_luncur(x, z, w='#e0572f'):
    k = kayu('papan', '#d9a363', '#9c6a38', 1.2, 'X', .4, .4); pipa([(x - 2.2, 0, z + .98), (x - 1.7, 0, z + .74), (x, 0, z + .72), (x + 1.7, 0, z + .74), (x + 2.2, 0, z + .98)], .13, k); lembar(lambda u, v: (x + (u - .5) * 4.4, (v - .5) * 1.3 * (1 - abs(2 * u - 1) ** 6 * .5), z + .74 + .26 * max(0, abs(2 * u - 1) - .7) ** 1.3 / .21), 40, 6, k, tebal=.14)
    for a in (-1.25, 1.25): kubus((.35, .7, .22), (x + a, 0, z + .52), mat('truk', '#8b92a0', .3, logam=1), .04); [cakram(x + a, y, z + .3, .3, .28, mat('roda', w, .5), .08) for y in (-.5, .5)]
DORONG = dict(leher=(.35, 1.95), siku=((1.15, 1.75), (1.15, 1.75)), tangan=((2.05, 1.75), (2.05, 1.75)), lutut=((.45, -.95), (-.35, -1.0)), kaki=((.55, -2.0), (-.75, -2.0)))
LUNCUR = dict(leher=(-.12, 2.0), siku=((.6, 1.35), (-.75, 1.4)), tangan=((1.3, 1.0), (-1.4, 1.15)), lutut=((.55, -.92), (-.35, -1.0)), kaki=((.55, -2.0), (-.75, -2.0)))
def _di_papan(x, z, pose, arah, **w):
    papan_luncur(x, z, w.get('baju', '#e0572f'))
    with Kumpul() as g: orang(pose, arah=arah, **w)
    induk(g.isi, (x, 0, z + 3.08))
KIRI, KANAN = dict(baju='#e08a1e', celana='#4a3a63', rambut='#2a1d18', kulit='#d39a6c', kuncir=True), dict(baju='#2f6fd0', celana='#33415c', rambut='#17130f', kulit='#b97b52')

# ---------- pelajaran 1: jarak dan perpindahan ----------
def _peta(x0, x1, y0, y1, P, H, jalan=.95):
    """Kota kecil dilihat tepat dari atas: jalan di setiap garis petak, rumah dan taman di antaranya. Satuannya SVG."""
    X = lambda x: x / 10 - 18; Y = lambda y: (H / 2 - y) / 10; q = P / 10; m = 1.0; kubus(((x1 - x0) / 10 + m, (y1 - y0) / 10 + m, .3), (X((x0 + x1) / 2), Y((y0 + y1) / 2), -.15), mat('aspal', '#c9ced9', .9), .12)
    atap = [mat(f'atap {w}', w, .7) for w in ('#d9775a', '#c9643f', '#e39a6b', '#7f9fc4', '#b9826a')]; rmp = [mat(f'rumput {w}', w, .95) for w in ('#a9cf8c', '#9cc67e', '#b5d79a')]; dd = [mat(f'daun {w}', w, .9, benjol=.8, frek=5, jarak=.1) for w in ('#5f9f4c', '#74b05a', '#4e8b46')]
    for i in range(round((x1 - x0) / P)):
        for j in range(round((y1 - y0) / P)):
            cx, cy, L = X(x0 + P * (i + .5)), Y(y0 + P * (j + .5)), q - jalan; kubus((L, L, .1), (cx, cy, .03), random.choice(rmp), .05); u = random.random()
            if L > 1.5 and u < .62:
                w, d = (random.uniform(1.0, 1.4), random.uniform(.8, 1.0)); w, d = (w, d) if random.random() < .5 else (d, w); ox, oy = random.uniform(-.35, .35) * (L - w), random.uniform(-.35, .35) * (L - d); a = random.choice(atap); t = .55; x, y = cx + ox, cy + oy; kubus((w * .9, d * .9, t), (x, y, t / 2), mat('tembok', '#f6efe2', .9), .02)
                v = [(x - w / 2, y - d / 2, t), (x + w / 2, y - d / 2, t), (x + w / 2, y + d / 2, t), (x - w / 2, y + d / 2, t)]; v += [(x - w / 2, y, t + .5), (x + w / 2, y, t + .5)] if w >= d else [(x, y - d / 2, t + .5), (x, y + d / 2, t + .5)]
                jala('atap', v, [(0, 1, 5, 4), (2, 3, 4, 5), (3, 0, 4), (1, 2, 5)] if w >= d else [(1, 2, 5, 4), (3, 0, 4, 5), (0, 1, 4), (2, 3, 5)], a, halus=False)
            for _ in range(random.randint(1, 3) if u < .62 else random.randint(3, 5)):
                r = random.uniform(.16, .27) * min(1, L / 1.6); a, b = (random.uniform(-.5, .5) * (L - 2 * r) for _ in range(2)); bola(r, (cx + a, cy + b, .25 + r), random.choice(dd), goyang=.2, frek=3, seg=24)
def gerak_peta():
    _peta(18, 342, 14, 230, 36, 246); return _selesai(36, 90, terang=.35)
def _tegak(isi, kemiringan):
    """Bangunan di peta: tingginya digeser ke utara supaya bagian depannya terlihat, sedangkan alasnya tetap di tempat."""
    bpy.context.view_layer.update(); G = Matrix(((1, 0, 0, 0), (0, 1, kemiringan, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    for o in isi:
        if o.type == 'MESH': o.data.transform(G @ o.matrix_world); o.parent = None; o.matrix_world = Matrix()
def gerak_rumah_sekolah():
    from adegan_fisika import rumah
    _peta(30, 330, 44, 204, 20, 252, .55); X, Y = lambda x: x / 10 - 18, lambda y: (126 - y) / 10
    kubus((2.6, 1.7, .12), (X(50), Y(193), .08), mat('halaman', '#b5d79a', .9), .05); kubus((6.2, 5.0, .12), (X(290), Y(68), .08), mat('halaman sekolah', '#e6dcc4', .9), .05)
    with Kumpul() as g: rumah(0, 0, 0, 6, 4.4, 3)
    induk(g.isi, (X(50), Y(189) + .55, .1), skala=.36); _tegak(g.isi, .75)
    with Kumpul() as g:
        t = mat('tembok', '#f7efdf', .9); a = mat('atap sekolah', '#c4573a', .7); jn = mat('jendela', '#6fa9c9', .15); kubus((5.4, 1.5, 1.7), (0, 0, .85), t, .03)
        jala('atap', [(-2.9, -1, 1.7), (2.9, -1, 1.7), (2.9, 1, 1.7), (-2.9, 1, 1.7), (-2.7, 0, 2.5), (2.7, 0, 2.5)], [(0, 1, 5, 4), (2, 3, 4, 5), (3, 0, 4), (1, 2, 5)], a, halus=False)
        for i in (-2.1, -1.3, 1.3, 2.1): kubus((.5, .06, .6), (i, -.77, .95), jn, .01)
        kubus((.8, .08, 1.15), (0, -.77, .58), mat('pintu', '#7a4a2c', .7), .01)
        antara((2.55, -1.7, 0), (2.55, -1.7, 2.7), .05, mat('tiang', '#d6d9e0', .3, logam=1)); kubus((.8, .04, .26), (2.1, -1.7, 2.52), mat('merah', '#d92d20', .7), 0); kubus((.8, .04, .26), (2.1, -1.7, 2.26), mat('putih', '#ffffff', .7), 0)
    induk(g.isi, (X(290), Y(70) - .2, .1), skala=.98); _tegak(g.isi, .75); return _selesai(36, 90, terang=.35)

# ---------- pelajaran 2-4: kendaraan ----------
def gerak_dasbor():
    """Spidometer 360 x 210; pusat jarumnya di (180, 150)."""
    def D(r, b): return [(r * cos(pi * i / 48), r * sin(pi * i / 48)) for i in range(49)] + [(-r, -b), (r, -b)]
    with Kumpul() as g:
        profil(D(13.2, 5.2), 1.2, mat('bingkai', '#3a404e', .35, lapis=.7), 0, .35, 5); profil(D(12.6, 4.6), .5, mat('krom', '#cfd4dd', .22, logam=1), -.55, .12); profil(D(12.2, 4.2), .3, mat('muka', '#151a2b', .6), -.72, .05)
        kubus((13.4, .16, 2.9), (0, -.9, -2.9), mat('layar', '#0b2a33', .25, lapis=1), .1)
    induk(g.isi, (0, 0, -4.5)); return _selesai(36, 0)
def gerak_jalan():
    kubus((35.2, 1.95, .02), (0, .1, .006), mat('aspal', '#5a606e', .9, benjol=.4, frek=14, ragam=.25), .0); w = mat('garis', '#f3f4f7', .7)
    for i in range(18): kubus((1.1, .1, .02), (-17 + i * 2, .1, .02), w, 0)
    for y in (-.78, .98): kubus((35.2, .07, .02), (0, y, .02), w, 0)
    rumput(-17.5, 17.5, 1.12, 1.52, 5000, mat('helai', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.12, .3), 0, .04); return _lintasan(mat('sisi', '#7d6a58', .95, benjol=.8, frek=6), mat('tepi', '#7aa65a', .95))
def gerak_mobil():
    mobil(0, 0); return _selesai(4.4, 8, (0, 0, .95))
def gerak_pejalan():
    """Delapan sikap berjalan, tiap kotak 32 x 64."""
    for i in range(8):
        with Kumpul() as g: orang(_jalan(i / 8), **KANAN)
        induk(g.isi, (-11.2 + 3.2 * i, 0, 2.4))
    return _selesai(25.6, 6, (0, 0, 2.95))
def sepeda(x, z):
    f, b = mat('rangka', '#d9483b', .3, lapis=.6), mat('ban', '#23252c', .7); s = mat('jeruji', '#c9ced8', .3, logam=1); P = lambda a, c: (x + a, 0, z + c)
    for a in (-1.25, 1.25):
        cincin(x + a, 0, z + .8, .74, .07, b); cakram(x + a, 0, z + .8, .1, .2, s)
        for i in range(10): t = 2 * pi * i / 10; antara(P(a, .8), P(a + .7 * cos(t), .8 + .7 * sin(t)), .014, s, tumpul=0)
    for p, q in (((-1.25, .8), (-.1, .72)), ((-.1, .72), (-.45, 1.85)), ((-.45, 1.7), (.85, 1.75)), ((-.1, .72), (.85, 1.65)), ((-1.25, .8), (-.42, 1.65)), ((1.25, .8), (.8, 2.05))): antara(P(*p), P(*q), .06, f)
    antara((x + .9, -.35, z + 2.1), (x + .9, .35, z + 2.1), .05, b); kubus((.6, .3, .12), P(-.48, 1.92), b, .05); cakram(x - .1, -.05, z + .72, .24, .1, s)
def gerak_kendaraan():
    """Lima baris setinggi 44 satuan; kendaraannya tidak seskala dengan batang jaraknya."""
    H = 236; Z = lambda i: _di(0, 46 + 44 * i, H)[1]; X = -14.2
    with Kumpul() as g: orang(_jalan(.13), **KIRI)
    induk(g.isi, (X, 0, Z(0) + 1.42), skala=.62)
    with Kumpul() as g:
        sepeda(0, 0)
        with Kumpul() as o: orang(dict(leher=(1.0, 1.75), tunduk=.15, siku=((1.35, .7),) * 2, tangan=((2.1, .35),) * 2, lutut=((1.0, -.75), (.75, -.35)), kaki=((.6, -1.9), (.75, -1.3))), baju='#1f9a7c', celana='#33415c')
        induk(o.isi, (-.5, 0, 2.08), skala=.66)
    induk(g.isi, (X, 0, Z(1)), skala=.84)
    with Kumpul() as g:
        c, d = mat('cat motor', '#d9372e', .25, lapis=1), mat('mesin', '#4b505c', .4, logam=.7); ban(-1.45, 0, .62, .62, .26); ban(1.45, 0, .62, .62, .26)
        profil([(-1.9, 1.35), (-1.5, 1.6), (-.3, 1.35), (.35, .95), (.75, 1.9), (1.0, 1.95), (.95, 1.2), (.65, .62), (-.6, .62), (-1.0, 1.05)], .55, c, 0, .08); profil([(1.0, 1.15), (1.5, 1.42), (2.0, 1.15), (1.5, 1.27)], .3, c, 0, .03); kubus((1.5, .5, .2), (-.85, 0, 1.62), mat('jok', '#22242b', .7), .08); kubus((.9, .45, .5), (-.3, 0, .62), d, .1); antara((1.45, 0, .62), (.95, 0, 2.0), .07, d); antara((.85, -.45, 2.15), (.85, .45, 2.15), .06, d); antara((-1.9, -.32, .6), (-.3, -.32, .5), .1, mat('knalpot', '#b9bec9', .25, logam=1)); bola(.17, (1.08, 0, 1.78), mat('lampu', '#fff3c8', .1, pijar=.7))
        with Kumpul() as o: orang(dict(leher=(.35, 1.95), siku=((.95, .95),) * 2, tangan=((1.75, .55),) * 2, lutut=((1.2, -.25),) * 2, kaki=((1.25, -1.35),) * 2), baju='#4b5fae', celana='#2c3344', helm='#1f9a7c', dy=.42)
        induk(o.isi, (-.8, 0, 1.95), skala=.7)
    induk(g.isi, (X, 0, Z(2)), skala=.76); mobil(X, Z(3), '#2f62d9', 1.12)
    p, k, r = mat('kereta', '#eceff4', .25, lapis=.9), mat('kaca kereta', '#1c2433', .06, lapis=1), mat('pita', '#d2342c', .3, lapis=.6); z = Z(4) + .18
    with Kumpul() as g:
        profil([(-3.0, .15), (-3.0, 2.0), (-2.8, 2.15), (.2, 2.15), (1.0, 1.95), (1.8, 1.45), (2.45, .85), (2.7, .45), (2.6, .15)], 1.9, p, 0, .22, 5); profil([(-3.02, .72), (-3.02, .86), (1.6, .86), (2.35, .72)], 1.94, r, 0, .01); profil([(.35, 1.98), (.75, 1.55), (1.55, 1.42), (1.0, 1.86)], 1.90, k, 0, .05)
        for i in range(4): kubus((.55, 1.93, .42), (-2.6 + i * .78, 0, 1.55), k, .06)
        kubus((5.4, 1.4, .22), (-.3, 0, .05), mat('bogi', '#3a3f4a', .6), .05); kubus((6, 1.7, .1), (-.1, 0, -.13), mat('rel', '#8b92a0', .4, logam=.6), .02)
    induk(g.isi, (X + .1, 0, z)); return _selesai(36, 6)

# ---------- pelajaran 5: tarik tambang, dinamometer, resultan ----------
def gerak_tambang():
    """Dua tim dan talinya, 360 x 84; tengah talinya di x = 180. Tanahnya di y = 78."""
    z = -3.6; h = z + 3.45; m = mat('tali', '#d8bd8a', .9, benjol=.8, frek=9, jarak=.05); antara((-14.6, -.1, h), (14.6, -.1, h), .13, m)
    for i in range(110): x = -14.5 + 29 * i / 109; pipa([(x - .1, -.1 - .13, h - .1), (x, -.1 - .15, h), (x + .1, -.1 - .13, h + .1)], .035, mat('pilin', '#b89a62', .9))
    for x, a, w in ((-11.8, 1, dict(baju='#2f6fd0', celana='#33415c')), (-7.9, 1, dict(baju='#4c88e0', celana='#2b2f3d', rambut='#4a2f1e', kulit='#d39a6c')), (7.9, -1, dict(baju='#e08a1e', celana='#4a3a63', kulit='#b97b52')), (11.8, -1, dict(baju='#eaa043', celana='#33415c', rambut='#17130f', kulit='#d39a6c'))):
        with Kumpul() as g: orang(dict(leher=(-1.05, 1.72), tunduk=.10, siku=((.0, 1.0), (.2, 1.05)), tangan=((.95, 1.35), (1.65, 1.35)), lutut=((1.0, -.62), (.45, -.95)), kaki=((1.75, -1.88), (.95, -1.98))), arah=a, **w)
        induk(g.isi, (x - a * .6, 0, h - 1.35))
    k = mat('pita', '#d92d20', .7); kubus((.34, .5, .5), (0, -.1, h), k, .08); [kubus((.22, .06, 1.0), (d, -.35, h - .65), k, .02, (0, r, 0)) for d, r in ((-.14, .2), (.14, -.2))]; return _selesai(36, 8)
def pegas(x, z0, z1, r, n, m, tebal=.07, y=0):
    pipa([(x + r * cos(2 * pi * n * i / (n * 16)), y - r * sin(2 * pi * n * i / (n * 16)), z0 + (z1 - z0) * i / (n * 16)) for i in range(n * 16 + 1)], tebal, m)
def gerak_dinamometer():
    H = 300; L = lambda x, y: _di(x, y, H); b, s = mat('besi', '#8f97a6', .28, logam=1), mat('badan', '#e9edf6', .35, lapis=.6); x, z = L(110, 126); cincin(x, 0, L(0, 18)[1], .9, .15, b); antara((x, 0, L(0, 27)[1]), (x, 0, L(0, 40)[1]), .16, b)
    kubus((7.6, 1.6, 17.8), (x, .5, z), mat('rangka', '#2f62d9', .35, lapis=.7), .7, seg=6); kubus((6.6, .5, 16.8), (x, -.3, z), s, .4, seg=5); kubus((2.6, .3, 15.4), (x - 1.35, -.55, z), mat('alur', '#c3cad9', .6), .25, seg=5)
    a = L(98, 0)[0]; pegas(a, L(0, 163)[1], L(0, 50)[1], .62, 12, mat('pegas', '#6d7585', .25, logam=1), .09, -1.5); m = mat('jarum', '#d92d20', .4, lapis=.5); kubus((3.9, .3, .3), (x - .15, -2.3, L(0, 163)[1] + .16), m, .06)
    antara((x, 0, L(0, 214)[1]), (x, 0, L(0, 236)[1]), .14, b); pipa([(x, 0, L(0, 234)[1]), (x + .55, 0, L(0, 240)[1]), (x + .4, 0, L(0, 249)[1]), (x - .3, 0, L(0, 250)[1]), (x - .6, 0, L(0, 244)[1])], .13, b)
    c = mat('kuningan', '#c98a2b', .25, logam=1); cincin(x, 0, L(0, 252)[1], .45, .1, c); bubut([(0, 0), (2.6, 0), (2.7, .15), (2.2, 3.0), (1.9, 3.35), (.5, 3.5), (.4, 4.0), (0, 4.0)], c, (x, 0, L(0, 292)[1])); return _selesai(36, 4)
def gerak_resultan():
    for x, y in ((38, 80), (86, 170), (108, 260)): a, z = _di(x, y, 286); peti(a, z, 3.6)
    return _selesai(36, 8)

# ---------- pelajaran 6: jenis gaya, massa, berat ----------
def gerak_jenis():
    H = 318; L = lambda x, y: _di(x, y, H)
    # otot
    x, z = L(32, 107); papan_lantai(x - 1.6, x + 5.6, z, .2, 2.4)
    with Kumpul() as g: orang(dict(leher=(.55, 1.85), siku=((1.2, 1.35),) * 2, tangan=((2.0, 1.35),) * 2, lutut=((.65, -.85), (-.5, -.9)), kaki=((.55, -2.0), (-1.2, -1.9))), **KANAN)
    induk(g.isi, (x - .1, 0, z + 1.65), skala=.75); peti(x + 3.2, z, 2.8)
    # pegas
    x, z = L(134, 40); b = mat('besi', '#8f97a6', .28, logam=1); kubus((4.4, 1.2, .3), (x, 0, z + .15), kayu('palang', '#b9793f', '#83502a', 1, 'X'), .05); pegas(x, z - 3.9, z, .55, 7, b, .08); peti(x, z - 6.4, 2.3); antara((x, 0, z - 4.1), (x, 0, z - 3.8), .1, b)
    # gesek
    x, z = L(231, 104); papan_lantai(x - 4, x + 2.6, z, .2, 2.4, '#b98d5c', '#7f5a34'); peti(x, z, 2.9)
    # normal
    x, z = L(307, 98); m = kayu('meja', '#b9793f', '#83502a', .9, 'X', .42, .25); kubus((6.2, 2.4, .35), (x, 0, z - .18), m, .06); [kubus((.35, .35, 2.0), (x + a, c, z - 1.2), m, .04) for a in (-2.7, 2.7) for c in (-.9, .9)]
    s = mat('sampul', '#2f6f8f', .45, lapis=.3); kubus((3.2, 1.9, .6), (x + .04, 0, z + .4), mat('kertas', '#f4ead2', .9), .02); [kubus((3.4, 2.0, .1), (x, 0, z + q), s, .03) for q in (.05, .75)]; kubus((.1, 2.0, .8), (x - 1.68, 0, z + .4), s, .03)
    # gravitasi
    x, z = L(66, 278); kubus((9.4, 2.4, .5), (x, 0, z - .1), mat('tanah', '#7a5236', .95, ragam=.5), .1); rumput(x - 4.6, x + 4.6, -1.1, 1.1, 2600, mat('helai', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.2, .5), z + .1, .04)
    z = L(0, 212)[1]; bubut([(.95 * sin(t) * (1 - .1 * cos(t)) + 1e-4 * (t < 1), -.85 * cos(t) - .32 * math.exp(-(sin(t) / .3) ** 2) * (t > 1.5)) for t in [pi * i / 40 for i in range(41)]], mat('apel', '#d2342c', .3, lapis=.6, ragam=.3, gelap='#a31f1c'), (x, 0, z)); antara((x, 0, z + .6), (x + .15, 0, z + 1.15), .06, mat('tangkai', '#5d4128', .8)); bola(.3, (x + .5, 0, z + 1.05), mat('daun', '#5f9f4c', .6), (1.3, .5, .35), rot=(0, -.4, 0))
    # magnet
    x, z = L(162, 232); r = mat('magnet', '#d2342c', .3, lapis=.7); u = mat('kutub', '#c9ced8', .25, logam=1); profil([(-.3 + 2.4 * cos(a), 2.4 * sin(a)) for a in [pi / 2 + pi * i / 24 for i in range(25)]] + [(.6, -2.4), (.6, -1.2)] + [(-.3 + 1.2 * cos(a), 1.2 * sin(a)) for a in [3 * pi / 2 - pi * i / 24 for i in range(25)]] + [(.6, 1.2), (.6, 2.4)], 1.2, r, 0, .08)
    o = kol.objects[-1]; o.location = (x, 0, z); [kubus((1.0, 1.24, 1.24), (x + 1.05, 0, z + a), u, .08) for a in (-1.8, 1.8)]; antara((x + 4.9, 0, z), (x + 6.8, 0, z), .13, u); antara((x + 4.75, 0, z), (x + 4.95, 0, z), .42, u); antara((x + 6.8, 0, z), (x + 7.5, 0, z), .13, u, .01)
    # listrik
    x, z = L(294, 207); profil([(-4, -.55), (-4, .55), (4, .55), (4, -.55)], .3, mat('mistar', '#5b8df0', .15, lapis=1), 0, .08); o = kol.objects[-1]; o.location = (x, 0, z); [kubus((.05, .05, .5 if i % 5 == 0 else .3), (x - 3.6 + i * .36, -.18, z - .3), mat('garis', '#12235c', .6), 0) for i in range(21)]
    for a, c, q in ((268, 254, .2), (288, 262, -.4), (308, 252, .6), (322, 264, -.2), (277, 266, 1.0), (300, 266, .1)): p, w = L(a, c); kubus((.85, .5, .05), (p, 0, w), mat('sobekan', '#ffffff', .9), .01, (.5, q, q))
    return _selesai(36, 8)
def bumi(x, z, r):
    bola(r, (x, 0, z), mat('laut', '#2f74c9', .3, lapis=.4)); m = mat('benua', '#5a9e4b', .8, ragam=.5, gelap='#a48b52', frek=5); v = Vector((3.3, 1.2, 7))
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1)
    for q in bm.verts: n = q.co.normalized(); q.co = n * r * (1 + .05 * max(-1, min(.5, (noise.noise(n * 1.7 + v) + .4 * noise.noise(n * 4 + v)) * 5 - .2)))
    dari_bm('benua', bm, m, (x, 0, z), (0, 0, 0)); w = mat('awan', '#ffffff', .9)
    for a, b, c in ((.3, .5, .5), (-.6, .1, .4), (.55, -.45, .4), (-.2, -.7, .35)): bola(r * c * .6, (x + a * r, -(max(0, 1.08 - a * a - b * b)) ** .5 * r, z + b * r), w, (1.6, .25, .35))
def mars(x, z, r): bola(r, (x, 0, z), mat('mars', '#cf7446', .9, ragam=.8, gelap='#8c3f24', frek=3 / r, benjol=.4, jarak=.05)); bola(r * .3, (x, -.05, z + r * .86), mat('es kutub', '#f3ece6', .9), (1.5, 1, .55))
def bulan(x, z, r):
    m = mat('bulan', '#b9bac0', .95, ragam=.6, gelap='#83858e', frek=3 / r, benjol=.5, jarak=.06); bola(r, (x, 0, z), m)
    for a, b, c in ((-.4, .35, .2), (.3, -.3, .26), (.2, .5, .13), (-.35, -.45, .15), (.62, .15, .12)): y = -(1 - a * a - b * b) ** .5; e = Vector((a, y, b)); o = pipa([(c * r * cos(2 * pi * i / 16), c * r * sin(2 * pi * i / 16), 0) for i in range(16)], .055 * r, m, siklik=True); o.location = Vector((x, 0, z)) + e * r; o.rotation_euler = e.to_track_quat('Z', 'Y').to_euler()
def gerak_berat():
    H = 262
    for x, f in ((62, bumi), (180, mars), (298, bulan)): a, z = _di(x, 27, H); f(a, z, 1.95); tas(a, _di(0, 116, H)[1], .92)
    return _selesai(36, 6)
def _tanah(m, hias=None):
    lembar(lambda u, v: ((u - .5) * 36, max(-3, -4 + v * 7), -.1 + 1.1 * (1 - (2 * u - 1) ** 2) + .12 * noise.noise(Vector((u * 14, v * 3, 1))) - 3 * max(0, 1 - v * 7)), 200, 42, m); [hias() for _ in (1,) if hias]; return _selesai(36, 20)
def gerak_tanah_bumi():
    z = lambda x: -.05 + 1.1 * (1 - (x / 18) ** 2); return _tanah(mat('tanah', '#5f9a40', .95, ragam=.4, frek=3), lambda: [rumput(x, x + 1, -3, 2.6, 900, mat('helai', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.2, .5), z(x + .5) - .05, .05) for x in range(-18, 18)])
def _kawah(m, n=14):
    for _ in range(n): x, y, r = random.uniform(-17, 17), random.uniform(-2.3, 2.3), random.uniform(.25, .8); o = pipa([(r * cos(2 * pi * i / 16), r * sin(2 * pi * i / 16), 0) for i in range(16)], .1 + r * .12, m, siklik=True); o.location = (x, y, 1.1 * (1 - (x / 18) ** 2) - .1)
def gerak_tanah_mars():
    m = mat('mars', '#c96f45', .95, ragam=.6, gelap='#8c4327', frek=2, benjol=.8, jarak=.08); return _tanah(m, lambda: [bola(random.uniform(.12, .38), (x, random.uniform(-2.4, 2.4), 1.1 * (1 - (x / 18) ** 2)), m, (1.2, 1, .8), 24, goyang=.4) for x in [random.uniform(-17, 17) for _ in range(36)]])
def gerak_tanah_bulan():
    m = mat('bulan', '#a9abb3', .95, ragam=.5, gelap='#7b7e88', frek=2, benjol=.8, jarak=.08); return _tanah(m, lambda: _kawah(m))
def gerak_tas(): tas(0, 0); return _selesai(5, 6, (0, 0, 2.25))
def gerak_pegas(): pegas(0, 0, 6, .85, 10, mat('pegas', '#7d8595', .25, logam=1), .12); return _selesai(6.2, 0, (0, 0, 3))
def gerak_neraca():
    """Neraca lengan 180 x 120: piringnya di ketinggian y = 62, 58 satuan di kiri dan kanan tiangnya."""
    k = mat('kuningan', '#cf9a3a', .25, logam=1); w = kayu('alas', '#9b6234', '#6a3f1e', 1, 'X', .4, .4); Z = lambda y: 6 - y / 10; kubus((8, 3, .8), (0, 0, Z(114)), w, .15); bubut([(0, 0), (.7, 0), (.5, .4), (.22, .9), (.2, 8.6), (.45, 8.9), (0, 9.6)], k, (0, 0, Z(110)))
    antara((-5.8, 0, Z(18)), (5.8, 0, Z(18)), .17, k); bola(.35, (0, 0, Z(18)), k)
    for s in (-1, 1):
        bola(.22, (5.8 * s, 0, Z(18)), k); [antara((5.8 * s, 0, Z(18)), (5.8 * s + 2.35 * cos(a), 1.2 * sin(a), Z(60)), .035, k) for a in (pi * .5, pi * 1.17, pi * 1.83)]; bubut([(0, 0), (1.6, .05), (2.4, .4), (2.55, .45), (2.4, .5), (1.5, .2), (0, .14)], k, (5.8 * s, 0, Z(64)))
    return _selesai(18, 6)
def gerak_anak_timbangan():
    bubut([(0, 0), (1.3, 0), (1.42, .12), (1.42, 1.9), (1.3, 2.05), (.5, 2.15), (.36, 2.5), (.55, 2.75), (.45, 3.0), (0, 3.08)], mat('kuningan', '#cf9a3a', .22, logam=1)); return _selesai(3.6, 6, (0, 0, 1.6))

# ---------- pelajaran 7: gaya gesek ----------
def gerak_gesek():
    for y in (65, 161, 257): x, z = _di(166, y, 292); papan_lantai(-16, 16, z, .35, 3.8); peti(x, z, 3.8)
    return _selesai(36, 10)
def gerak_peti(): peti(0, 0, 4.8); return _selesai(5.8, 10, (0, 0, 2.4))
def gerak_karpet():
    m = mat('karpet', '#b5384a', .95, benjol=1, frek=30, jarak=.05); rumput(-17.6, 17.6, -1.35, 1.5, 26000, mat('bulu', '#c04a5a', .95, ragam=.5, gelap='#8d2435', frek=1.2), (.10, .2), 0, .035)
    kubus((35.2, .3, .02), (0, -.95, .13), mat('pola', '#f0d9a8', .95), 0); return _lintasan(kayu('sisi', '#a56f3c', '#7c4e27', 1, 'X', .5), m)

# ---------- pelajaran 9: gerobak ----------
def gerak_gerobak():
    """Tiga belas muatan (0 sampai 12 kotak), tiap kotak gambar 64 x 56; rodanya terpisah supaya bisa berputar."""
    for n in range(13): gerobak(-38.4 + 6.4 * n, 0, n, False)
    return _selesai(83.2, 8, (0, 0, 2.5))
def gerak_roda(): roda_gerobak(0, 0); return _selesai(1.6, 0)
def gerak_tiga_gerobak():
    H = 268; m = mat('meja', '#dfe3ee', .8)
    for y, n in ((83, 2), (155, 2), (251, 4)): x, z = _di(47, y, H); gerobak(x, z, n); papan_lantai(-16.6, 16.6, z, .2, 3)
    return _selesai(36, 6)

# ---------- pelajaran 10: papan luncur ----------
def gerak_papan():
    """Empat kotak 60 x 72: kiri mendorong, kiri meluncur, kanan mendorong, kanan meluncur."""
    for i, (p, a, w) in enumerate(((DORONG, 1, KIRI), (LUNCUR, 1, KIRI), (DORONG, -1, KANAN), (LUNCUR, -1, KANAN))): _di_papan(-9 + 6 * i, 0, p, a, **w)
    return _selesai(24, 6, (0, 0, 3.3))
def gerak_dinding():
    b = [mat(f'bata {w}', w, .9, benjol=.4, frek=9, ragam=.3) for w in ('#c0603c', '#b4552f', '#cb7048')]; kubus((2.4, 1.9, 11), (0, 0, 5.5), mat('semen', '#cfc8bd', .95), .02)
    for j in range(14):
        for i in range(-1, 2):
            c, w = i * 1.34 + (.67 if j % 2 else 0), 1.26; l, r = max(-1.24, c - w / 2), min(1.24, c + w / 2)
            if r - l > .15: kubus((r - l, 2.0, .7), ((l + r) / 2, 0, .4 + j * .785), random.choice(b), .04)
    return _selesai(12, 6, (0, 0, 5.5))
def gerak_saling_dorong():
    H = 226; z = _di(0, 157, H)[1]; papan_lantai(-16.6, 16.6, z, .3, 3.4); _di_papan(_di(158, 0, H)[0], z, DORONG, 1, **KIRI); _di_papan(_di(202, 0, H)[0], z, DORONG, -1, **KANAN); return _selesai(36, 8)

# ---------- jejak mobil di atas grafik pelajaran 3 dan 4 ----------
def _jejak(H, y, letak, s):
    z = _di(0, y, H)[1]; kubus((34.4, 2.2, .3), (0, .2, z - .15), mat('aspal', '#7b8190', .9), .05); [kubus((1, .09, .02), (-16 + 2 * i, -.72, z + .01), mat('garis', '#f3f4f7', .7), 0) for i in range(17)]
    for x in letak: mobil(_di(x, 0, H)[0], z, s=s)
    return _selesai(36, 8)
def gerak_jejak_tetap(): return _jejak(290, 62, [30 + 60 * i for i in range(6)], .88)
def gerak_jejak_cepat(): return _jejak(322, 70, [28, 60.2, 120, 207.4, 322.4], .74)
