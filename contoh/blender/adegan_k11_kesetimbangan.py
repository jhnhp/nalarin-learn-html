"""Kimia Kelas 11 bab 7, Kesetimbangan Kimia. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Semuanya ilustrasi."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, asap_bahan, lebur
from adegan_fisika import pohon, cemara, rumah, buku, kertas
from adegan_gerak import _selesai, cakram, kapsul, profil, orang, DIAM, _jalan
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio
from adegan_kesebangunan import lempeng, lingkar

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def _tulis(isi, ukuran, pos, m, rot=(pi / 2, 0, 0), **o): return _teks(isi, ukuran, pos, m, rot, huruf=HURUF, **o)
def _baja(w='#c6ccd6', kasar=.26): return mat('baja ' + w, w, kasar, logam=1)
def _cat(w, kasar=.35): return mat('cat ' + w, w, kasar, lapis=.55)
def _karet(w='#24262d'): return mat('karet ' + w, w, .6)
def _kain(w): return mat('kain ' + w, w, .9, sss=.05, benjol=.3, frek=34, jarak=.02)
def _tegak(lebar, tinggi, miring=8, pusat=(0, 0, 0), terang=0): return _selesai(max(lebar, tinggi), miring, pusat, terang)

# ---------- pelajaran 1: mawar kertas, terusi, gel silika, enam peristiwa ----------
def _mawar(p, w, s=1, rot=(0, 0, 0), benih=1):
    """Mawar kertas: lima lingkar kelopak yang makin luar makin membuka."""
    a = random.Random(benih); m = mat('kertas mawar ' + w, w, .82, sss=.2, benjol=.3, frek=11, jarak=.03, ragam=.35, gelap=campur(w, '#1a1030', .3), frek2=2.2)
    with Kumpul() as g:
        for n, r0, r1, h, lebar, buka in [(3, .05, .2, 1.16, 2.7, 0), (4, .12, .38, 1.14, 2.0, .04), (5, .18, .60, 1.08, 1.6, .12), (5, .22, .84, .98, 1.5, .24), (6, .26, 1.06, .82, 1.22, .36), (6, .28, 1.24, .58, 1.18, .46)]:
            for i in range(n):
                q0 = 2 * pi * (i + .37 * n) / n + a.uniform(-.12, .12); l, t, k = lebar * a.uniform(.94, 1.06), h * a.uniform(.95, 1.05), a.uniform(-1, 1)
                def f(u, v, q0=q0, l=l, t=t, k=k):
                    d = (u - .5) * l * (.42 + .58 * sin(pi * min(.5, v * .62))); tepi = abs(2 * u - 1) ** 2.6; r = r0 + (r1 - r0) * v ** 1.35 * (1 - .24 * tepi * v) + buka * max(0, v - .62) ** 1.4 * 2.2 * (1 - .5 * tepi) + .02 * sin(9 * u + 5 * k) * v + .035 * k * v
                    return (r * cos(q0 + d), r * sin(q0 + d), t * sin(v * pi / 2 * .96) - .24 * t * tepi * v ** 2 + .05 * k * v - buka * max(0, v - .7) ** 1.3 * 1.7 * (1 + .3 * k * (2 * u - 1)))
                lembar(f, 18, 14, m, tebal=.022)
        d = mat('daun kertas', '#4f8f4c', .8, sss=.1, benjol=.3, frek=16, jarak=.02)
        for i in range(5):
            q = 2 * pi * i / 5; lembar(lambda u, v, q=q: ((.08 + .5 * v) * cos(q) - (u - .5) * .34 * sin(pi * (.15 + .85 * v)) * sin(q), (.08 + .5 * v) * sin(q) + (u - .5) * .34 * sin(pi * (.15 + .85 * v)) * cos(q), -.06 + .16 * v ** 2), 8, 10, d, tebal=.02)
        pipa([(0, 0, .1), (0, 0, -.6), (.06, 0, -1.4), (0, 0, -2.6)], .055, mat('kawat hijau', '#3f7a3c', .6))
        for z, q in ((-1.05, .4), (-1.4, 3.4)):
            lembar(lambda u, v, q=q, z=z: ((.1 + .95 * v) * cos(q) - (u - .5) * .62 * sin(pi * (.06 + .92 * v)) * sin(q), (.1 + .95 * v) * sin(q) + (u - .5) * .62 * sin(pi * (.06 + .92 * v)) * cos(q), z + .42 * v - .3 * v ** 2 + .1 * abs(u - .5)), 10, 14, d, tebal=.02)
    return induk(g.isi, p, rot, s)
def _awan(x, y, z, s, w='#ffffff', kuat=1.15):
    m = mat('awan' + w, w, 1, pijar=kuat * .5)
    for dx, dz, r in [(-1.5, -.1, .62), (-.7, .2, .9), (.25, .42, 1.08), (1.15, .12, .82), (1.9, -.14, .52)]: o = bola(r * s, (x + dx * s, y, z + dz * s), m, (1, .5, .82), 32, goyang=.16, frek=2.2); o.visible_shadow = False
def _jendela(x, cerah, L=5.6, T=6.4, y=0):
    """Satu jendela berkusen kayu dengan pemandangan di luarnya; alasnya di z = 0."""
    k = mat('kusen', '#f4efe6', .45, lapis=.3); [kubus((.34, .5, T + .34), (x + d * L / 2, y, T / 2), k, .05) for d in (-1, 1)]; [kubus((L - .33, .48, .34), (x, y, z), k, .05) for z in (0, T)]; [kubus((.16, .3, T - .3), (x, y + .05, T / 2), k, .03), kubus((L - .3, .26, .16), (x, y + .05, T * .60), k, .03)]
    kubus((L + 1.3, 2.4, .3), (x, y - 1.05, -.24), k, .07)
    if cerah:
        lembar(lambda u, v: (-18 * u, y + 14, -3 + 15 * v), 1, 1, pijar('langit cerah', '#7fbff2', 1.25)); _awan(x - 5.4, y + 12, 7.4, .95); _awan(x - .6, y + 12.5, 6.0, .62)
        bola(5, (x - 6.5, y + 13, -3.2), mat('bukit cerah', '#79b765', .95, pijar=.45, ragam=.4, gelap='#5b9a4e', frek=1.2), (1.5, .4, .95), 40, goyang=.06); bola(3, (x - .2, y + 12.6, -2.2), mat('bukit cerah 2', '#5fa556', .95, pijar=.42, ragam=.4, gelap='#478a45', frek=1.2), (1.4, .4, .9), 40, goyang=.06)
        kubus((L, .03, T), (x, y + .12, T / 2), mat('kaca jendela', '#ffffff', .02, alfa=.05), 0)
    else:
        lembar(lambda u, v: (18 * u, y + 14, -3 + 15 * v), 1, 1, pijar('langit hujan', '#8fa0b0', .82)); _awan(x + .4, y + 12, 7.6, 1.25, '#a9b5c1', .7); _awan(x + 5.4, y + 12.5, 7.0, 1.3, '#97a5b3', .62)
        bola(5, (x + 6.5, y + 13, -3.2), mat('bukit hujan', '#5b7a63', .95, pijar=.22, ragam=.4, gelap='#486452', frek=1.2), (1.5, .4, .95), 40, goyang=.06); bola(3, (x + .2, y + 12.6, -2.2), mat('bukit hujan 2', '#4c6d58', .95, pijar=.2), (1.4, .4, .9), 40, goyang=.06)
        a = random.Random(4); t = mat('garis hujan', '#e6eff6', .1, pijar=.5, alfa=.55)
        for _ in range(170):
            px, pz, l = a.uniform(x - L / 2, x + L / 2), a.uniform(.2, T), a.uniform(.35, .95); py = y + a.uniform(1.2, 7); o = antara((px, py, pz), (px + .16 * l, py, pz + l), .012, t, .012, 6); o.visible_shadow = False
        b = mat('butir kaca', '#eef6fb', .03, lapis=1, alfa=.62, pijar=.12)
        for _ in range(130): r = a.uniform(.02, .07); bola(r, (a.uniform(x - L / 2 + .3, x + L / 2 - .3), y + .02, a.uniform(.35, T - .3)), b, (1, .5, 1.25), 10)
def _vas(x, y, z, w, t=1.7, r=.62): bubut([(0, 0), (r * .72, 0), (r * .95, t * .16), (r, t * .42), (r * .72, t * .78), (r * .5, t * .93), (r * .62, t), (r * .54, t), (r * .42, t * .93), (r * .6, t * .7), (r * .8, t * .4), (0, t * .1)], mat('vas ' + w, w, .2, lapis=.8), (x, y, z), seg=72)
def k11e_mawar():
    """Dua mawar kertas berisi kobalt klorida: biru di jendela yang cerah, merah muda di jendela yang hujan."""
    d = mat('dinding kamar', '#e9dfcf', .95, benjol=.1, frek=24, jarak=.01)
    for x0, x1, z0, z1 in [(-16, -6.65, -6, 12), (-.98, .98, -.1, 6.45), (6.65, 16, -6, 12), (-6.65, 6.65, 6.45, 12), (-6.65, 6.65, -6, -.1)]: kubus((x1 - x0, .5, z1 - z0), ((x0 + x1) / 2, .3, (z0 + z1) / 2), d, 0)
    _jendela(-3.8, True); _jendela(3.8, False)
    _vas(-3.8, -1.2, -.08, '#f3f1ea'); _mawar((-3.8, -1.2, 3.12), '#2f6fe0', 1.32, (rad(32), 0, .2), 2)
    _vas(3.8, -1.2, -.08, '#f3f1ea'); _mawar((3.8, -1.2, 3.12), '#f07fae', 1.32, (rad(32), 0, -.35), 5)
    langit([(-1, '#d8cdbd'), (0, '#f3ead9'), (1, '#dfe9f5')], .55); lampu((-9, -8, 9), 900, 5, '#fff0d2', (-3.8, -1, 2)); lampu((9, -8, 9), 520, 5, '#dfe9f6', (3.8, -1, 2)); lampu((0, -12, 5), 260, 6, '#ffffff', (0, 0, 2.5))
    kamera((0, -16.5, 3.7), (0, 0, 2.75), 40); return dict(terang=.05)

def _bongkah(p, u, m, a):
    """Satu kristal terusi: balok miring (triklin) dengan ukuran acak."""
    x, y, z = u * a.uniform(.7, 1.25), u * a.uniform(.55, 1), u * a.uniform(.45, .8); s, t = .32 * x, .2 * y
    v = [(-x, -y, -z), (x, -y, -z), (x + s, y, -z), (-x + s, y, -z), (-x + t, -y, z), (x + t, -y, z), (x + s + t, y, z), (-x + s + t, y, z)]; o = jala('kristal', v, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m, p, (a.uniform(-.7, .7), a.uniform(-.7, .7), a.uniform(0, 6.3)), halus=False)
    b = o.modifiers.new('b', 'BEVEL'); b.width = u * .08; b.segments = 2; return o
def _cawan(w, ragam_, serbuk=False):
    """Cawan porselen berisi terusi. 13 x 6 satuan; mulutnya di z = 0."""
    p = mat('porselen', '#f6f5f1', .16, lapis=.9); bubut([(0, -4.1), (1.7, -4.1), (1.9, -3.95), (3.6, -2.9), (5.0, -1.3), (5.6, .1), (5.75, .2), (5.6, .32), (5.42, .18), (4.8, -1.2), (3.4, -2.6), (1.7, -3.55), (0, -3.7)], p, seg=120)
    a = random.Random(9); m = [mat(f'terusi {w} {i}', q, .28 if not serbuk else .85, lapis=.5 if not serbuk else 0, sss=.18, benjol=.12 if not serbuk else .5, frek=9 if not serbuk else 22, jarak=.03) for i, q in enumerate(ragam_)]
    bola(1, (0, 0, -1.75), m[0], (3.9, 3.9, 1.5), 64, goyang=.05, frek=4)
    for i in range(330):
        q, r = a.uniform(0, 2 * pi), 4.45 * a.random() ** .5; z = max(-1.3 + 1.6 * max(0, 1 - (r / 4.75) ** 2) ** .62, 1.0 * r - 5.0) + a.uniform(-.08, .1); _bongkah((r * cos(q), r * sin(q), z), a.uniform(.26, .5) * (.86 if serbuk else 1), a.choice(m), a)
    return _selesai(13, 24, (0, 0, -1.0), .1)
def k11e_cawan_biru(): return _cawan('biru', ['#1557c8', '#1f6fe0', '#2a7fe8', '#0f49b0'])
def k11e_cawan_putih(): return _cawan('putih', ['#e9ebe8', '#f4f4f0', '#dde1df', '#eceeed'], True)
def k11e_pelat():
    """Pelat pemanas laboratorium. Angka suhunya ditulis alat di layar kosongnya. 18 x 7 satuan."""
    b, h = mat('badan pelat', '#eef0f2', .32, lapis=.5), mat('pelat keramik', '#2e333d', .6, lapis=.1)
    profil([(-8.4, -5.2), (8.4, -5.2), (7.9, -1.4), (-7.9, -1.4)], 9, b, 0, .5, 6); kubus((14.6, 9.6, .5), (0, 0, -1.05), _baja('#b8bfca', .3), .2); kubus((14, 9.2, .7), (0, 0, -.45), h, .2)
    kubus((6.6, .25, 2.1), (-3.1, -4.62, -3.25), mat('layar mati', '#141b22', .15, lapis=.9), .12); silinder(1.15, .7, (4.6, -4.4, -3.25), mat('kenop', '#3a4150', .4, lapis=.5), .12, (pi / 2, 0, 0)); kubus((.18, .1, .7), (4.6, -5.14, -2.8), mat('tanda kenop', '#ff6a3d', .5, pijar=.4), .03)
    [silinder(.6, .5, (x, y, -5.7), _karet(), .08) for x in (-7, 7) for y in (-3.4, 3.4)]; return _selesai(18, 8, (0, 0, -2.9))
def k11e_pipet():
    """Pipet tetes berisi air, ujungnya di bawah. 3 x 12 satuan."""
    k = kaca_jernih(); bubut([(.12, 0), (.2, .3), (.24, 2.2), (.55, 3.1), (.58, 7.4), (.5, 7.4), (.47, 3.2), (.16, 2.2), (.08, .3), (.06, 0), (.12, 0)], k); bubut([(0, .3), (.1, .3), (.16, 2.2), (.46, 3.2), (.46, 5.6), (0, 5.6)], cairan('air pipet', '#7cc4ec', .75)); bubut([(0, 7.0), (.66, 7.0), (.7, 7.2), (.7, 7.7), (.62, 7.9), (.8, 8.6), (.86, 9.6), (.72, 10.7), (.34, 11.3), (0, 11.4)], mat('karet pipet', '#d9483b', .45, lapis=.3)); return _tegak(3, 12, 4, (0, 0, 5.7))

def _butir(n, fn, r, m, benih=1, seg=16):
    """n butir bola kecil; fn(acak) memberi letaknya. Semuanya satu jala, jadi cepat dibuat."""
    a = random.Random(benih); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=1); V = [v.co.copy() for v in bm.verts]; F = [[v.index for v in f.verts] for f in bm.faces]; bm.free(); v, f = [], []
    for _ in range(n):
        x, y, z = fn(a); q = r * a.uniform(.82, 1.12); i = len(v); v += [(x + q * c.x, y + q * c.y, z + q * c.z) for c in V]; f += [[i + k for k in g] for g in F]
    return jala('butir', v, f, m, sudut=0)
def k11e_silika():
    """Gel silika berisi kobalt klorida: biru saat kering, merah muda saat sudah menyerap uap air."""
    _meja_studio('#ead9bf', '#c9a878'); k = kaca_jernih()
    for x, w, g_ in ((-2.35, '#2458d6', '#17389a'), (2.35, '#f29abf', '#d86d9d')):
        bubut([(0, 0), (1.75, 0), (1.95, .15), (2.05, 1.2), (2.12, 1.3), (1.98, 1.3), (1.9, 1.18), (1.8, .25), (1.65, .14), (0, .14)], k, (x, 0, 0)); m = mat('gel ' + w, w, .14, lapis=.9, sss=.25, ragam=.25, gelap=g_, frek=2)
        def isi(a, x=x):
            r, q = 1.66 * a.random() ** .5, a.uniform(0, 2 * pi); return x + r * cos(q), r * sin(q), a.uniform(.28, .5 + .95 * (1 - (r / 1.75) ** 2) + .35)
        _butir(560, isi, .145, m, int(x * 10) + 40); a = random.Random(int(x * 7) + 60); [bola(.145, (x + a.uniform(-1.6, .1) * (1 if x < 0 else -1), -2.2 - a.uniform(0, .9), .145), m, seg=20) for _ in range(7)]
    m = mat('kantong gel', '#fbfaf6', .7, sss=.2, benjol=.35, frek=9, jarak=.03); f = lambda u, v: (1.5 * (u - .5) * 2, .95 * (v - .5) * 2, .3 * (sin(pi * u) * sin(pi * v)) ** .6)
    with Kumpul() as g:
        lembar(f, 40, 28, m, tebal=.03); _tulis('GEL SILIKA', .33, (0, .16, .36), mat('tinta gel', '#2b4f9e', .6), (0, 0, 0)); _tulis('jangan dimakan', .2, (0, -.2, .36), mat('tinta gel 2', '#c0392b', .6), (0, 0, 0))
    induk(g.isi, (.05, -2.45, .0), (0, 0, -.12), 1.0)
    langit([(-1, '#d9cfc0'), (0, '#fdf3e4'), (1, '#e8f0fb')], .55); lampu((-6, -5, 8), 520, 4, '#fff2dc'); lampu((7, -3, 6), 260, 4, '#dfe9fb'); kamera((0, -9.6, 6.6), (0, -.35, .35), 46); return dict(terang=.05)

def _studio_kecil(w='#dfe7ee', dalam=6): layar(w, 30, dalam, 16, 3); langit([(-1, '#cfd6dd'), (0, '#ffffff'), (1, '#e9f1fb')], .6); lampu((-6, -6, 9), 620, 4, '#fff3e0'); lampu((7, -4, 6), 300, 4, '#dfe9ff')
def _api(x, y, z, t, r=.42, benih=0):
    """Satu lidah api: jingga di luar, kuning di dalam, meruncing ke atas."""
    a = random.Random(benih); g1, g2 = nyala_bahan('api luar', '#ff5a14', 3.2, .9, 1.3, True, '#ffb02a'), nyala_bahan('api dalam', '#ffd75a', 5, .95, 1.5, True, '#fff3c0'); b, c = a.uniform(-.25, .25), a.uniform(-.2, .2)
    for q, m in ((1, g1), (.55, g2)):
        P = [(0, 0), (r * q * .75, .06 * t * q), (r * q, .22 * t * q), (r * q * .82, .45 * t * q), (r * q * .42, .74 * t * q), (0, t * q)]; o = bubut([(max(0, u), v) for u, v in P], m, (x, y - .02 * q, z), seg=32); o.modifiers.new('h', 'SUBSURF').render_levels = 2
        for v in o.data.vertices: k = v.co.z / t; v.co.x += b * k ** 1.6 * t * .5 + .1 * r * sin(5 * k + benih); v.co.y += c * k * t * .2
        o.visible_shadow = False
def k11e_p_kertas():
    """Selembar kertas yang terbakar di atas nampan logam."""
    _studio_kecil('#cfd7df'); silinder(3.1, .16, (0, 0, 0), _baja('#8f98a5', .4), .06); bubut([(3.0, .1), (3.25, .42), (3.32, .42), (3.1, .02)], _baja('#8f98a5', .4)); a = random.Random(3)
    f = lambda u, v: (4.0 * (u - .5) - .1 * sin(5 * v), 2.7 * (v - .5) + .08 * sin(6 * u), .32 + 1.5 * max(0, u - .55) ** 1.7 * 2 + .12 * sin(5 * u + 2 * v) + .07 * sin(9 * v)); m, n, l, p = _dasar_kertas(); lembar(f, 60, 40, m, tebal=.02)
    for i in range(11):
        v = i / 10; x, y, z = f(.93 - .05 * abs(sin(3 * i)), v); _api(x, y, z - .1, a.uniform(1.0, 2.0), a.uniform(.26, .42), i)
    titik((1.6, -.6, 2.4), 90, '#ff9a3c', .5); kamera((0, -9.4, 4.1), (.1, 0, 1.35), 46); return dict(terang=-.05)
def _dasar_kertas():
    """Kertas putih yang menghitam di ujung kanannya."""
    from kit import _dasar, _jenjang
    m, n, l, p = _dasar('kertas hangus'); k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Object'], s.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 2.4; t.inputs['Detail'].default_value = 6; l.new(k.outputs['Object'], t.inputs['Vector'])
    q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY_ADD'; q.inputs[1].default_value = .9; l.new(t.outputs['Fac'], q.inputs[0]); l.new(s.outputs['X'], q.inputs[2]); w = n.new('ShaderNodeMapRange'); w.inputs[1].default_value = .6; w.inputs[2].default_value = 2.1; l.new(q.outputs[0], w.inputs[0]); r = _jenjang(n, [(.0, '#fbfaf4'), (.42, '#f0dcae'), (.62, '#8a5a2b'), (.8, '#1d1815')]); l.new(w.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .9; return m, n, l, p
def k11e_p_ponsel():
    """Ponsel yang sedang diisi dayanya. Layarnya menampilkan baterai yang terisi."""
    _studio_kecil('#dfe6dd'); h, l_ = mat('badan ponsel', '#23262e', .25, lapis=.8), mat('layar ponsel', '#101b2e', .1, lapis=1, pijar=.35)
    with Kumpul() as g:
        kubus((2.5, 5.0, .26), (0, 0, 0), h, .22, seg=6); kubus((2.28, 4.78, .02), (0, 0, .135), l_, .16); g1, p_ = pijar('hijau baterai', '#45d47c', 1.3), pijar('putih baterai', '#eef4ff', 1.2)
        for u, q in [((1.16, .09, .02), (0, .98, .155)), ((1.16, .09, .02), (0, -1.12, .155)), ((.09, 2.19, .02), (-.56, -.07, .155)), ((.09, 2.19, .02), (.56, -.07, .155)), ((.46, .16, .02), (0, 1.12, .155))]: kubus(u, q, p_, .02)
        kubus((.88, 1.42, .02), (0, -.32, .155), g1, .04); jala('petir', [(.12, .55, .175), (-.3, -.42, .175), (-.02, -.36, .175), (-.14, -1.05, .175), (.3, -.12, .175), (.03, -.18, .175)], [(0, 1, 2), (0, 2, 5), (3, 4, 5), (3, 5, 2)], p_, halus=False); _tulis('62%', .5, (0, 1.72, .155), p_, (0, 0, 0))
    induk(g.isi, (.2, .2, 1.02), (rad(24), 0, rad(-13)), 1.0); k = mat('kabel', '#f2f3f5', .5, lapis=.2); kubus((.46, .6, .2), (-.42, -2.45, .06), k, .08, (rad(14), 0, rad(-13))); pipa([(-.46, -2.62, .02), (-.75, -3.3, .06), (-2.2, -3.1, .06), (-3.4, -1.4, .06), (-3.0, .8, .06), (-4.6, 2.2, .06), (-7, 2.4, .06)], .085, k)
    kubus((4.6, 1.5, .34), (.6, 2.0, .17), kayu('dudukan ponsel', '#c99a63', '#a87843'), .08); kamera((.3, -8.8, 6.4), (0, -.1, .8), 46); return dict(terang=.05)
def k11e_p_telur():
    """Telur ceplok di wajan."""
    _studio_kecil('#e6ddd0'); h = mat('wajan', '#2d3138', .38, lapis=.35); bubut([(0, 0), (2.7, 0), (2.95, .1), (3.4, .85), (3.5, .85), (3.28, .02), (2.8, -.14), (0, -.14)], h, (0, 0, .14)); antara((3.2, -.9, .75), (7.2, -2.6, 1.5), .24, mat('gagang wajan', '#8a4b2c', .4, lapis=.4), .3)
    f = lambda u, v: ((2.05 * v * (1 + .1 * sin(3 * 2 * pi * u) + .07 * sin(5 * 2 * pi * u + 1))) * cos(2 * pi * u), (1.85 * v * (1 + .09 * sin(2 * 2 * pi * u + 2) + .06 * sin(7 * 2 * pi * u))) * sin(2 * pi * u), .19 + .2 * (1 - v ** 5) + .035 * sin(8 * v + 6 * u))
    lembar(f, 96, 20, mat('putih telur', '#fffdf6', .28, lapis=.6, sss=.3), tebal=.05); bola(.78, (.1, -.1, .38), mat('kuning telur', '#ffab14', .16, lapis=.9, sss=.35), (1, 1, .62), 48); a = random.Random(2); [bola(a.uniform(.03, .08), (2.3 * cos(q), 2.1 * sin(q), .18), mat('minyak', '#f2c14a', .1, lapis=1, alfa=.7), (1, 1, .4), 12) for q in [a.uniform(0, 6.28) for _ in range(26)]]
    kamera((0, -8.6, 6.2), (.25, 0, .3), 46); return dict(terang=.05)
def _sel_darah(p, rot, m, s=1): bubut([(0, -.12), (.35, -.14), (.72, -.27), (.95, -.18), (1.02, 0), (.95, .18), (.72, .27), (.35, .14), (0, .12)], m, p, seg=48, rot=rot).scale = (s,) * 3
def k11e_p_darah():
    """Sel darah merah di dalam pembuluh, membawa molekul oksigen (pasangan bola merah terang)."""
    langit([(-1, '#5a1420'), (0, '#c94a55'), (1, '#f3a6a0')], .6); d = mat('dinding pembuluh', '#d5636a', .5, sss=.4, benjol=.35, frek=1.8, jarak=.1); a = random.Random(6); v = []; n, k = 72, 60
    for j in range(k + 1):
        for i in range(n): q = 2 * pi * i / n; r = 5.2 + .22 * sin(3 * q + j * .3) + .16 * sin(j * .55); v.append((r * 1.5 * cos(q), -9 + j * .75, r * sin(q)))
    o = jala('pembuluh', v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(k) for i in range(n)], d, sudut=0); o.visible_shadow = False
    m = mat('sel darah', '#c3202c', .32, lapis=.5, sss=.3); [_sel_darah(p, rot, m, s) for p, rot, s in [((-3.6, 0, 1.3), (1.1, .4, 0), 1.45), ((.4, 1.2, -.9), (.7, -.5, 0), 1.6), ((3.9, .6, 1.2), (1.3, .5, .4), 1.45), ((-1.2, 5, 2.6), (.5, .4, 0), 1.35), ((2.4, 7, -2.4), (1.1, -.3, 0), 1.5), ((-4.6, 6, -2.2), (.9, .2, .4), 1.4), ((5.6, 8, 2.2), (.4, .8, 0), 1.4), ((.6, 11, 1.2), (.9, .3, 0), 1.4), ((-3.2, 13, .4), (.6, -.5, 0), 1.4)]]
    w = mat('oksigen', '#ff4a3a', .2, lapis=.8, pijar=.35)
    for p, q in [((-2.1, -1.4, -.6), .3), ((1.7, -1.6, 1.1), 1.1), ((-.6, -.6, 1.9), -.5), ((3.0, -1.2, -1.2), .8), ((-4.4, -.8, -1.2), 1.4), ((5.4, -.4, -.6), .2)]: [bola(.3, (p[0] + e * .24 * cos(q), p[1], p[2] + e * .24 * sin(q)), w, seg=28) for e in (-1, 1)]
    lampu((-5, -10, 7), 1300, 5, '#ffe8dc', (0, 2, 0)); lampu((5, -8, -4), 500, 5, '#ffb8b0', (0, 2, 0)); titik((0, 16, 0), 900, '#ffc8b8', 1); kamera((0, -13, .4), (0, 2, .1), 40); return dict(terang=.1)
def k11e_p_kembang():
    """Kembang api di langit malam, di atas atap-atap rumah."""
    langit([(-1, '#0b1026'), (0, '#1b2350'), (.4, '#0d1433'), (1, '#070b1e')], .7); bintang(260, 120, .16, 2)
    for x, z, R, w, n, b in [(-4.2, 5.2, 2.9, '#ff6a4d', 90, 1), (3.6, 6.0, 3.3, '#ffd34d', 110, 2), (.1, 2.9, 1.9, '#6fd3ff', 70, 3)]:
        a = random.Random(b); m, u = pijar('kembang ' + w, w, 5), pijar('ujung ' + w, '#fff7e0', 9)
        for _ in range(n):
            d = Vector((a.gauss(0, 1), a.gauss(0, 1), a.gauss(0, 1))).normalized(); r = R * a.uniform(.8, 1.04); P = [Vector((x, 4, z)) + d * r * t + Vector((0, 0, -.32 * R * t * t * .6)) for t in (.28, .5, .75, 1)]; pipa([tuple(q) for q in P], .028, m, sisi=2, ujung=lambda t: .4 + .9 * t); bola(.055, tuple(P[-1]), u, seg=8)
        titik((x, 2.5, z), 260, w, .5)
    h = mat('atap malam', '#1a2038', .9); d = mat('dinding malam', '#2a3152', .9); j = pijar('jendela malam', '#ffc766', 2.4); a = random.Random(8)
    for i in range(9): x = -9 + 2.3 * i + a.uniform(-.3, .3); t = a.uniform(1.3, 2.1); kubus((2.0, 2, t), (x, 2, -2.2 + t / 2), d, .02); jala('atap', [(x - 1.25, .8, t - 2.2), (x + 1.25, .8, t - 2.2), (x, .8, t - 1.2), (x - 1.25, 3.2, t - 2.2), (x + 1.25, 3.2, t - 2.2), (x, 3.2, t - 1.2)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], h, halus=False); kubus((.42, .05, .5), (x + a.uniform(-.4, .4), .98, t - 3.0), j, .02)
    kamera((0, -13, .4), (0, 3, 2.9), 36); return dict(terang=.1)

# ---------- pelajaran 2: kesetimbangan dinamis ----------
def _kamar(lantai=('#c79a66', '#a4743f'), dinding='#dfe8ea', y=4.5, lis='#f6f4ee'):
    """Kamar sederhana: lantai kayu, dinding polos, dan lis putih."""
    kubus((60, 30, .2), (0, y - 15, -.1), kayu('lantai kamar', *lantai, 1, 'X', .4), 0); [kubus((60, .02, .012), (0, y - 1.2 * i, .002), mat('celah lantai', '#7c5630', .9), 0) for i in range(1, 14)]
    kubus((60, .4, 24), (0, y + .2, 11), mat('dinding polos', dinding, .95, benjol=.08, frek=20, jarak=.01), 0); kubus((60, .14, .6), (0, y - .05, .3), mat('lis', lis, .5, lapis=.2), .05)
def _tanaman(x, y, s=1, pot='#e8e3d8', benih=1, n=16):
    """Tanaman pot berdaun lebar."""
    a = random.Random(benih); bubut([(0, 0), (.72, 0), (.95, 1.35), (1.0, 1.5), (.88, 1.5), (.82, 1.3), (0, 1.25)], mat('pot ' + pot, pot, .5, lapis=.3), (x, y, 0)).scale = (s,) * 3; d = mat('daun pot', '#3f8f4a', .45, lapis=.3, sss=.15, ragam=.35, gelap='#2c6d38', frek=2)
    for i in range(n):
        q, t, l = 2 * pi * i / n + a.uniform(-.25, .25), a.uniform(1.3, 3.3), a.uniform(1.3, 2.2)
        def f(u, v, q=q, t=t, l=l): r = .1 + l * v * .82; w = .42 * sin(pi * min(1, v * .96 + .04)) ** .8 * (u - .5) * 2; z = 1.3 + t * sin(min(1.45, v * 1.5)) - .75 * v ** 3 * l * .7 + .12 * abs(u - .5); return (r * cos(q) - w * sin(q), r * sin(q) + w * cos(q), z)
        lembar(f, 8, 16, d, (x, y, 0), tebal=.02).scale = (s,) * 3
def k11e_lari():
    """Pelari di atas treadmill: kaki dan sabuknya terus bergerak, tempatnya tetap."""
    _kamar(('#c9a273', '#a57a49'), '#d9e6ea', 3.6); h, p, l = mat('rangka treadmill', '#2c313b', .35, lapis=.5), mat('sabuk', '#3a3f4a', .85, benjol=.3, frek=40, jarak=.01), mat('garis sabuk', '#f1f3f6', .7)
    kubus((8.4, 2.9, .5), (.2, 0, .42), h, .18); kubus((7.4, 2.1, .06), (-.1, 0, .70), p, .03); [kubus((.16, 1.9, .02), (-3.4 + 1.1 * i, 0, .735), l, 0) for i in range(7)]; [kubus((7.8, .3, .12), (0, y, .72), _baja('#aeb6c4', .35), .05) for y in (-1.22, 1.22)]
    for y in (-1.25, 1.25): antara((3.7, y, .6), (4.35, y, 5.2), .15, h); antara((4.3, y, 4.75), (2.5, y, 4.55), .11, h); bola(.13, (2.5, y, 4.55), h, seg=20)
    kubus((.5, 2.9, 1.5), (4.4, 0, 5.4), h, .16, (0, rad(-24), 0)); kubus((.04, 2.3, 1.0), (4.13, 0, 5.52), pijar('layar treadmill', '#8fe3ff', .9), .05, (0, rad(-24), 0))
    with Kumpul() as g: orang(dict(leher=(.42, 1.98), siku=((-.55, 1.25), (.62, 1.0)), tangan=((-.12, .55), (1.28, 1.42)), lutut=((.98, -.62), (-.32, -1.08)), kaki=((.86, -1.72), (-1.28, -1.36)), tunduk=.12), '#e2572f', '#24304a')
    induk(g.isi, (-.3, 0, 3.05), (0, 0, 0), 1.08); _tanaman(-7.4, 1.6, 1.15, '#f2efe6', 4); kubus((3.6, .12, 2.7), (-3.6, 3.36, 6.4), mat('bingkai lari', '#f7f5ef', .5), .05); lembar(lambda u, v: (-3.6 + 3.2 * (u - .5), 3.28, 6.4 + 2.3 * (v - .5)), 1, 1, mat('gambar lari', '#f2b84f', .8)); bola(.62, (-3.0, 3.3, 6.7), mat('lingkar gambar', '#e2572f', .8), (1, .05, 1), 32)
    langit([(-1, '#cfc7b8'), (0, '#fff6e8'), (1, '#e6f0ff')], .55); lampu((-7, -9, 10), 1300, 5, '#fff1da', (0, 0, 3)); lampu((8, -7, 7), 620, 5, '#dbe8ff', (0, 0, 3)); kamera((-2.4, -16.5, 5.2), (-.3, 0, 3.25), 40); return dict(terang=.05)
def _botol_air(x, y, isi, sumbat, s=1):
    """Botol kaca berisi air setinggi isi; pita merah menandai tinggi airnya mula-mula."""
    k = kaca_jernih(); P = [(0, 0), (1.12, 0), (1.25, .14), (1.27, 4.1), (1.1, 4.75), (.5, 5.35), (.46, 6.2), (.56, 6.3), (.56, 6.55), (.42, 6.55), (.36, 6.3), (.36, 5.4), (1.0, 4.65), (1.17, 4.1), (1.15, .22), (0, .16)]; bubut(P, k, (x, y, 0)); w = cairan('air botol', '#58b4e6', .72, .03); bubut([(0, .17), (1.13, .23), (1.15, isi), (1.13, isi + .03), (0, isi + .03)], w, (x, y, 0))
    m = mat('pita tanda', '#e2392f', .6); bubut([(1.275, 3.76), (1.295, 3.76), (1.295, 3.94), (1.275, 3.94), (1.275, 3.76)], m, (x, y, 0))
    if sumbat:
        silinder(.4, .95, (x, y, 6.0), mat('gabus', '#c99a63', .9, benjol=.5, frek=16, ragam=.4, gelap='#a47443'), .06); a = random.Random(5); t = mat('embun botol', '#e4f4fc', .04, lapis=1, alfa=.7)
        for _ in range(120): q, z = a.uniform(-pi, 0), a.uniform(4.0, 4.75); r = 1.14 if z < 4.15 else 1.14 - .72 * (z - 4.15); bola(a.uniform(.025, .065), (x + r * cos(q), y + r * sin(q), z), t, (1, .7, 1.2), 10)
def k11e_botol():
    """Dua botol sesudah dua minggu: yang tertutup airnya tetap, yang terbuka airnya berkurang."""
    kubus((40, 5, .4), (0, .6, -.2), kayu('meja botol', '#b98350', '#8b5a30'), .06); kubus((40, .3, 20), (0, 4, 6), mat('dinding botol', '#d8e4da', .95, benjol=.1, frek=22, jarak=.01), 0); _botol_air(-2.3, 0, 3.85, True); _botol_air(2.3, 0, 1.9, False); a = random.Random(3); u = mat('uap botol', '#ffffff', 1, alfa=.0)
    for i in range(3): pipa([(2.3 + .28 * (i - 1), 0, 6.8), (2.15 + .3 * (i - 1), 0, 7.2), (2.5 + .32 * (i - 1), 0, 7.6), (2.3 + .36 * (i - 1), 0, 8.05)], .035, mat('garis uap', '#ffffff', .8, alfa=.75), ujung=lambda t: 1 - .75 * t)
    langit([(-1, '#cdbfae'), (0, '#fff4e2'), (1, '#e6f1ff')], .6); lampu((-6, -7, 9), 620, 4, '#fff0d8', (0, 0, 3)); lampu((7, -4, 6), 320, 4, '#dfeaff', (0, 0, 3)); kamera((0, -16, 4.6), (0, 0, 3.75), 48); return dict(terang=.05)

# ---------- pelajaran 3: tungku kapur, ruang bakar, batu, dan gua ----------
def _batu(p, r, m, a, seg=20): return bola(r, p, m, (a.uniform(.8, 1.2), a.uniform(.8, 1.15), a.uniform(.62, .95)), seg, (a.uniform(0, 3), a.uniform(0, 3), a.uniform(0, 3)), goyang=.42, frek=1.5)
def _bahan_kapur(): return [mat(f'batu kapur {i}', w, .92, benjol=.7, frek=5, jarak=.06, ragam=.55, gelap=g, frek2=2.4) for i, (w, g) in enumerate([('#d8d2c2', '#a59c88'), ('#e6e1d4', '#b8b09d'), ('#c9c2b0', '#958c79')])]
def _tungku(x, y, s=1, R0=2.7, R1=2.05, T=5.8):
    """Tungku kapur dari bata: menara yang mengecil ke atas, mulutnya terbuka, dan ada lubang api di bawah."""
    a = random.Random(12); M = [mat(f'bata tungku {i}', w, .93, benjol=.5, frek=9, jarak=.03, ragam=.3) for i, w in enumerate(['#b5623d', '#a45433', '#c47350', '#96492d'])]; n, baris = 24, 17; t = T / baris
    with Kumpul() as g:
        for j in range(baris):
            z = (j + .5) * t; R = R0 + (R1 - R0) * z / T; w = 2 * pi * R / n
            for i in range(n):
                q = 2 * pi * (i + .5 * (j % 2)) / n; d = (q + pi / 2 + pi) % (2 * pi) - pi
                if abs(d) * R < .72 and z < 1.15 + .62 * max(0, 1 - (d * R / .72) ** 2) ** .5: continue
                kubus((.52, w * .95, t * .9), (R * cos(q), R * sin(q), z), a.choice(M), .035, (0, 0, q), 2)
        bubut([(R0 - .3, 0), (R1 - .3, T), (R1 - .5, T), (R0 - .5, 0)], mat('adukan', '#8b8276', .95), seg=48); kubus((1.9, .06, 2.2), (0, -R0 + .22, 1.0), mat('dalam tungku', '#33170d', .95), 0); kubus((1.4, .3, .14), (0, -R0 + .06, .09), pijar('bara tungku', '#ff5a12', 1.4), .05); silinder(R1 - .55, .1, (0, 0, T - .5), pijar('mulut tungku', '#ff9a45', 1.6))
        for z in (1.95, 3.6, 5.2): R = R0 + (R1 - R0) * z / T + .29; pipa([(R * cos(2 * pi * i / 40), R * sin(2 * pi * i / 40), z) for i in range(40)], .06, _baja('#5b6069', .5), True)
        for i in range(22): q = a.uniform(0, 2 * pi); r = a.uniform(0, R1 - .7); _batu((r * cos(q), r * sin(q), T - .15 + a.uniform(0, .3)), a.uniform(.28, .42), a.choice(_BK), a)
        [_api(dx, -R0 - .02, .05, t_, .3, i) for i, (dx, t_) in enumerate([(-.38, .75), (0, 1.05), (.36, .8)])]
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
_BK = None
def k11e_tungku():
    """Tungku kapur yang mulutnya terbuka, di kaki bukit kapur."""
    global _BK; _BK = _bahan_kapur(); a = random.Random(7); _siang((.5, .62, -.6), 3.3, .75); kubus((160, 160, .2), (0, 40, -.1), mat('tanah kapur', '#d3c3a2', .97, ragam=.5, gelap='#b39f7a', frek=1.2, benjol=.4, jarak=.05), 0)
    for x, y, r, h in [(-16, 26, 10, 1.05), (-3, 31, 12, .92), (13, 27, 10, .8), (26, 34, 12, .9), (-29, 34, 12, .9)]: bola(r, (x, y, -.4), mat('bukit kapur', '#a9b48e', .95, ragam=1, gelap='#4f7f3c', frek=.42, benjol=.8, jarak=.4, frek2=.5), (1.15, .7, h), 72, goyang=.24, frek=1.4)
    for x, y, s in [(-10.5, 11, 1.1), (-13.5, 14, 1.3), (9.8, 13, 1.2), (13.4, 11, 1.05), (6.6, 13.2, 1.0), (-7.6, 16, 1.0)]: pohon(x, y, 0, s)
    _tungku(-.9, 1.6); [setattr(o, 'visible_shadow', False) for o in kepulan(-.9, 1.6, 6.4, 5.6, .8, '#f4f2ee', 12, (.32, .1), .36, 5)]
    for i in range(130): q, r = a.uniform(0, 2 * pi), a.random() ** .6; _batu((5.3 + 2.5 * r * cos(q), .3 + 1.7 * r * sin(q), .12 + 1.75 * (1 - r) + a.uniform(-.05, .1)), a.uniform(.24, .42), a.choice(_BK), a, 14)
    for i in range(26): _batu((a.uniform(-7.5, 3), a.uniform(-3.4, -.9), .08), a.uniform(.08, .2), a.choice(_BK), a, 12)
    for i in range(3):   # karung kapur
        k = mat('karung kapur', '#f1ece0', .9, benjol=.4, frek=22, jarak=.02); lembar(lambda u, v, i=i: (-5.6 + 1.0 * i + .55 * (.75 + .25 * sin(pi * v)) * cos(2 * pi * u), -.2 + .16 * i + .42 * (.75 + .25 * sin(pi * v)) * sin(2 * pi * u), 1.55 * v), 32, 14, k); bola(.5, (-5.6 + 1.0 * i, -.2 + .16 * i, 1.55), k, (.95, .75, .3), 20)
    kamera((.8, -15.5, 4.0), (.5, 2, 3.35), 38); return dict(terang=.02)
def k11e_ruang():
    """Ruang bakar yang dibelah: dinding bata tahan api di dalam kulit baja, dengan pipa di atas. 20 x 21 satuan; ruang dalamnya x -8..8, z 1.6..15.4."""
    b, t = _baja('#8f99a8', .38), mat('bata api', '#d9b48a', .9, benjol=.4, frek=8, jarak=.04, ragam=.25, gelap='#c19a6c'); d = 5
    for u, p in [((19.6, d, .5), (0, d / 2, .25)), ((8.6, d, .5), (-5.5, d / 2, 16.75)), ((8.6, d, .5), (5.5, d / 2, 16.75)), ((.48, d - .02, 16.6), (-9.55, d / 2, 8.5)), ((.48, d - .02, 16.6), (9.55, d / 2, 8.5))]: kubus(u, p, b, .12)
    for i in range(9): kubus((2.0, d - .1, 1.05), (-8.3 + 2.075 * i, d / 2, 1.05), t, .06); (abs(-8.3 + 2.075 * i) > 1.2) and kubus((2.0, d - .1, 1.05), (-8.3 + 2.075 * i, d / 2, 15.95), t, .06)
    for j in range(7): [kubus((1.15, d - .1, 1.92), (s * 8.7, d / 2, 2.6 + 1.98 * j), t, .06) for s in (-1, 1)]
    kubus((17.4, .3, 14.2), (0, d, 8.5), mat('dinding ruang', '#6a4636', .95, benjol=.3, frek=5, ragam=.3, gelap='#53352a'), 0); [kubus((16.2, .2, .26), (0, d - .25, z), pijar('elemen panas', '#ff6a1c', 1.7), .1) for z in (4.6, 8.4, 12.2)]
    for s in (-1, 1): kubus((.35, d - .04, 5.3), (s * 1.2, d / 2, 18.05), b, .08)
    kubus((2.3, .3, 5.4), (0, d, 18.0), mat('dalam pipa', '#4a3a36', .8), 0); _selesai(20.8, 0, (0, 0, 10.2)); return dict(tembus=True, terang=0)
def k11e_batu():
    """Lembar 4 x 2: bongkah batu kapur (baris atas) dan bongkah yang sama sesudah menjadi kapur tohor (baris bawah). Tiap petak 4 x 3 satuan."""
    k, o = [mat(f'batu kelabu {i}', w, .92, benjol=.7, frek=5, jarak=.06, ragam=.55, gelap=g, frek2=2.4) for i, (w, g) in enumerate([('#a8a08d', '#7a725f'), ('#b4ac99', '#887f6c'), ('#9b937f', '#6d6554')])], mat('kapur tohor', '#ffffff', .95, benjol=.9, frek=7, jarak=.07, ragam=.15, gelap='#eef0f0', frek2=3)
    for i in range(4):
        for j in range(2): a = random.Random(20 + i); _batu((-6 + 4 * i, 0, 1.5 - 3 * j), 1.42, o if j else k[i % 3], a, 64)
    return _selesai(16, 0, (0, 0, 0), .05)
def k11e_gua():
    """Gua kapur dengan stalaktit di langit-langit dan stalagmit di lantai; airnya memantulkan cahaya."""
    a = random.Random(31); m = mat('batu gua', '#c9a877', .62, benjol=.9, frek=2.2, jarak=.14, ragam=.6, gelap='#8a6a45', frek2=.7, lapis=.25); s = mat('stalaktit', '#e6cfa3', .42, benjol=.55, frek=3.4, jarak=.08, ragam=.45, gelap='#b98f5c', frek2=1.1, lapis=.4)
    def dinding(u, v): q = -.35 + (pi + .7) * u; r = 7.2 + .9 * noise.noise(Vector((3 * u, 5 * v, 1))) + .5 * noise.noise(Vector((9 * u, 13 * v, 4))); return (r * 1.25 * cos(q), -4 + 22 * v, 1.6 + r * .82 * sin(q))
    lembar(dinding, 120, 90, m); kubus((40, 40, .1), (0, 6, -.35), mat('air gua', '#1c5a66', .04, lapis=1, benjol=.1, frek=.9, jarak=.05), 0); lembar(lambda u, v: (-12 + 24 * u, 15.5 - 5 * (2 * u - 1) ** 2 + 1.6 * noise.noise(Vector((6 * u, 5 * v, 9))) + .6 * noise.noise(Vector((17 * u, 13 * v, 2))), -2 + 13 * v), 90, 60, m)
    def kerucut(x, y, z, t, r, arah):
        P = [(r * (1 - q) ** 1.35 * (1 + .1 * sin(16 * q + x)) + .035, -arah * 0 + t * q) for q in [i / 22 for i in range(23)]] + [(0, t)]; o = bubut([(0, 0)] + P, s, (x, y, z), seg=28); o.rotation_euler = (0, pi, 0) if arah < 0 else (0, 0, a.uniform(0, 3))
        for v in o.data.vertices: k = 1 + .22 * noise.noise(Vector((v.co.x * 2.2 + x, v.co.y * 2.2, v.co.z * .9))); v.co.x *= k; v.co.y *= k
    for i in range(64):
        x, y = a.uniform(-7.2, 7.2), a.uniform(1.2, 14); z = 1.6 + 7.3 * .82 * max(0, 1 - (x / 9) ** 2) ** .5 + .35; kerucut(x, y, z, a.choice([.7, 1.1, 1.6, 2.3, 3.1]) * a.uniform(.8, 1.2) * (1 - .4 * abs(x) / 8), a.uniform(.18, .46), -1)
    for x, y, t, r in [(-4.9, 5.4, 2.6, .75), (-3.7, 7.6, 1.7, .6), (4.6, 6.0, 3.0, .85), (5.8, 8.6, 1.9, .7), (3.2, 9.8, 1.4, .5), (-6.0, 9.4, 2.0, .7), (-2.0, 11.5, 1.2, .5)]: kerucut(x, y, -.4, t, r, 1)
    t = mat('tetes gua', '#dff3fb', .02, lapis=1, pijar=.35, alfa=.85); [bola(.075, p, t, (1, 1, 1.35), 14) for p in ((-1.6, 3.0, 2.9), (1.9, 3.6, 2.2), (.4, 5.0, 3.4))]
    langit([(-1, '#0d1216'), (0, '#1a2126'), (1, '#0c1013')], .35); L = [lampu((0, 4, 7.0), 260, 2.4, '#ffe2ae', (0, 9, 1)), lampu((-3.5, -5, 4.5), 520, 3, '#ffe9c6', (0, 7, 3)), titik((4.6, 9.2, .9), 330, '#ff9f4a', .4), titik((-4.4, 11.0, .9), 420, '#6fd6e8', .5), titik((.4, 13.0, 1.4), 360, '#ffcf87', .5)]; [setattr(o, 'visible_glossy', False) for o in L]; kamera((0, -5.8, 2.7), (0, 6, 3.5), 26); return dict(terang=.3)

# ---------- pelajaran 4: empat tabung gas cokelat, dan tiga tempat dalam ceritanya ----------
def _erlen(x, y, z, w, isi=.5, s=1):
    """Labu erlenmeyer kaca berisi cairan berwarna w; isi = tinggi cairan dibanding tinggi kerucutnya."""
    k = kaca_jernih('kaca erlen', '#a9cbd8', .7, .03, 2.4); P = [(0, .02), (.82, .02), (.9, .1), (.3, 1.42), (.28, 1.95), (.34, 2.02)]; h = .1 + 1.32 * isi; r = lambda t: .84 - .58 * (t - .1) / 1.32
    with Kumpul() as g: bubut(P, k, seg=72); bubut([(0, .06), (.79, .06), (r(.1), .12), (r(h), h), (0, h)], mat('cair ' + w, w, .08, lapis=.8, alfa=.88), seg=72)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def _ampul(x, y, z, w, pekat, T=4.6, r=.62):
    """Tabung kaca yang ujungnya disegel, berisi gas berwarna."""
    k = kaca_jernih('kaca ampul', '#9cc0ce', .75, .02, 2.2); lingk = [(r * cos(q), r + r * sin(q)) for q in [-pi / 2 + pi / 2 * i / 8 for i in range(9)]]; atas = [(r, T - .9), (r * .86, T - .55), (r * .42, T - .2), (.13, T + .05), (.09, T + .5), (.12, T + .62), (0, T + .7)]
    bubut([(max(0, a), b) for a, b in lingk] + atas, k, (x, y, z), seg=72); q = .96
    bubut([(max(0, a * q), b * q + .06) for a, b in lingk] + [(r * q, T - .92), (r * .82, T - .58), (r * .37, T - .24), (.1, T + .02), (0, T + .3)], mat(f'gas ampul {x:.1f}', w, .9, alfa=pekat, pijar=.12), (x, y, z), seg=72)
def k11e_tabung():
    """Empat tabung tertutup berisi N2O4 dan NO2 dalam jumlah yang berbeda, dari kuning pucat sampai cokelat tua."""
    langit([(-1, '#cdbfae'), (0, '#fff6ea'), (1, '#eaf2ff')], .62); layar('#e9e4da', 60, 9, 22, 4); a = kayu('rak tabung', '#b98350', '#8a5a31', 1.2, 'X', .5, .25)
    kubus((12.4, 2.4, .5), (0, 0, .25), a, .1); kubus((12.4, .9, .3), (0, .1, 3.15), a, .07); [kubus((.42, 1.3, 3.3), (s * 5.95, .1, 1.65), a, .06) for s in (-1, 1)]
    for i, (w, p) in enumerate([('#d99a4e', .2), ('#c2752f', .4), ('#9c4d18', .62), ('#6b2a0c', .86)]):
        x = -4.2 + 2.8 * i; _ampul(x, .1, .5, w, p)
        kubus((1.0, .06, .62), (x, -1.24, .27), mat('kertas nomor', '#fbf8f0', .9), .02); _tulis(str(i + 1), .46, (x, -1.29, .27), mat('tinta nomor', '#2b2f3a', .8))
    lampu((-6, -7, 9), 900, 4, '#fff0d8', (0, 0, 2)); lampu((7, -3, 7), 360, 3, '#dfeaff', (0, 0, 2)); lampu((0, 6, 5), 700, 7, '#ffffff', (0, 0, 2.5)); kamera((0, -17.5, 4.4), (0, 0, 2.95), 50); return dict(terang=.1)
def _kurma(x, y, s=1, benih=1):
    """Pohon kurma: batang yang sedikit bengkok dan daun yang melengkung."""
    a = random.Random(benih); T = 4.6; b = a.uniform(-.5, .5); m, d = mat('batang kurma', '#8a6a48', .95, benjol=1, frek=9, jarak=.08), mat('daun kurma', '#5d8a3c', .75, ragam=.4, gelap='#3f6a2a', frek=3)
    with Kumpul() as g:
        pipa([(b * (t / T) ** 2, 0, t) for t in (0, 1.2, 2.4, 3.6, T)], .2, m)
        for i in range(13):
            q = 2 * pi * i / 13 + a.uniform(-.15, .15); L, k = a.uniform(2.0, 2.6), a.uniform(.55, 1.15)
            lembar(lambda u, v, q=q, L=L, k=k: (b + L * v * cos(q) - (u - .5) * .62 * sin(pi * (.06 + .9 * v)) * sin(q), L * v * sin(q) + (u - .5) * .62 * sin(pi * (.06 + .9 * v)) * cos(q), T + .75 * v * k - 1.75 * v ** 2 - .35 * abs(u - .5) * sin(pi * v)), 8, 14, d, tebal=.02)
        for i in range(9): bola(.14, (b + .3 * cos(i * .7), .3 * sin(i * .7), T - .25 - .1 * (i % 3)), mat('buah kurma', '#a4551f', .5), seg=16)
    return induk(g.isi, (x, y, 0), (0, 0, a.uniform(0, 6)), s)
def k11e_natron():
    """Danau di gurun Mesir, 1798: soda putih mengerak di tepi airnya."""
    a = random.Random(6); _siang((.62, .4, -.6), 3.5, .8); p = mat('pasir gurun', '#e0b87e', .97, ragam=.45, gelap='#c4935a', frek=.7, benjol=.5, jarak=.05); kubus((160, 160, .2), (0, 40, -.1), p, 0)
    for x, y, r, h in [(-13, 30, 10, .42), (4, 36, 13, .36), (19, 31, 10, .46)]: bola(r, (x, y, -1.2), p, (1.7, .7, h), 64, goyang=.05, frek=1)
    tepi = lambda q, k: k * (1 + .13 * sin(3 * q + .6) + .07 * sin(5 * q + 2) + .035 * sin(9 * q))
    for k, z, m in [(1.13, .02, mat('kerak soda', '#fbfaf4', .85, benjol=1.4, frek=6, jarak=.06, ragam=.2, gelap='#e6e0d0')), (1.0, .05, mat('air danau', '#3f8ea0', .06, lapis=1, benjol=.14, frek=2.4, jarak=.04, ragam=.4, gelap='#7a5f7d', frek2=.5))]: lembar(lambda u, v, k=k, z=z: (1.4 + 7.6 * v * tepi(2 * pi * u, k) * cos(2 * pi * u), 5.2 + 4.3 * v * tepi(2 * pi * u, k) * sin(2 * pi * u), z), 120, 24, m)
    s = mat('gumpal soda', '#ffffff', .8, benjol=.8, frek=8, jarak=.05)
    for i in range(230): q = a.uniform(0, 2 * pi); f = a.uniform(1.0, 1.15); r = a.uniform(.06, .2); bola(r, (1.4 + 7.6 * tepi(q, f) * cos(q), 5.2 + 4.3 * tepi(q, f) * sin(q), .05), s, (1.2, 1.1, .7), 12, goyang=.3)
    for x, y, z in [(-7.6, 9.5, 1.15), (-9.6, 12.5, 1.3), (-5.8, 13.4, 1.0), (11.2, 11.6, 1.2)]: _kurma(x, y, z, int(10 * abs(x)))
    for x, y in [(-3.0, 12.6), (.2, 13.8)]: bubut([(1.75, 0), (.05, 2.3), (0, 2.34)], mat('tenda', '#efe3c6', .9, benjol=.2, frek=6), (x, y, 0), seg=4, rot=(0, 0, .3), sudut=20); kubus((.7, .1, 1.1), (x + .15, y - 1.15, .5), mat('pintu tenda', '#6d5a40', .95), 0, (-.42, 0, .1))
    _erlen(-3.5, -1.0, 0, '#8fc7d8', .4, .66); _erlen(-2.4, -1.5, 0, '#f3f1e6', .28, .54); buku((-.7, -2.0, .02), (1.5, 1.1, .2), '#7b3b2e', .3); kamera((0, -10.5, 4.3), (.2, 4, 1.35), 34); return dict(terang=.05)
def _catatan(x, y, rot, benih):
    """Halaman buku catatan 1864: baris tulisan dan satu pecahan."""
    a = random.Random(benih); t = mat('tinta catatan', '#3a3550', .9)
    with Kumpul() as g:
        lembar(lambda u, v: ((u - .5) * 2.2, (v - .5) * 1.9, .03 + .05 * (2 * u - 1) ** 4), 16, 8, mat('halaman', '#f6eed8', .92), tebal=.012)
        for i in range(8):
            if i in (3, 4) and benih == 1: continue
            l = a.uniform(1.1, 1.75); kubus((l, .045, .012), (-.9 + l / 2, .72 - .2 * i, .045), t, 0)
        if benih == 1: kubus((.95, .035, .012), (.05, .02, .045), t, 0); [_tulis(q, .26, (.05, yy, .05), t, (0, 0, 0)) for q, yy in (('a b', .16), ('c d', -.13))]
    return induk(g.isi, (x, y, 0), (0, 0, rot))
def k11e_oslo():
    """Meja percobaan di Norwegia, 1864: deretan labu, buku catatan, dan salju di luar jendela."""
    d = mat('dinding hijau', '#6f8a7c', .95, benjol=.12, frek=20, jarak=.01); T, L = 5.4, 5.6; k = mat('kusen putih', '#efe9dc', .5, lapis=.25); y = 3.2
    kubus((9, .4, 14), (-7.4, y, 4), d, 0); kubus((9, .4, 14), (7.4, y, 4), d, 0); kubus((6, .3, 4), (0, y, -.9), d, 0); kubus((6, .3, 6), (0, y, 9.6), d, 0); [kubus((.3, .5, T + .3), (s * L / 2, y - .1, 1.2 + T / 2), k, .04) for s in (-1, 1)]; [kubus((L - .28, .46, .3), (0, y - .1, z), k, .04) for z in (1.1, 6.6)]; [kubus((.14, .3, T), (0, y, 1.2 + T / 2), k, .02), kubus((L, .24, .14), (0, y, 4.4), k, .02)]; kubus((L + 1, 1.1, .22), (0, y - .6, .98), k, .05)
    lembar(lambda u, v: (-14 + 28 * u, y + 20, -4 + 18 * v), 1, 1, pijar('langit salju', '#b9cfe6', .95)); sj = mat('salju', '#f7fbff', .8, pijar=.28, benjol=.2)
    for x, r in [(-7, 6.4), (3, 7.6), (10, 6)]: bola(r, (x, y + 17, -4.4), sj, (1.5, .5, 1), 48, goyang=.05)
    for x, yy, t in [(-2.3, 9, 3.4), (-.8, 11, 3.0), (1.3, 10, 3.6), (2.6, 8.4, 2.7)]: cemara(x, yy, -.6, t, '#3e6250'); [bola(.34 * t * .3 * (1 - q), (x, yy - .15, -.6 + .3 + q * t), sj, (1, .8, .4), 20) for q in (.35, .55, .75)]
    a = random.Random(3); [bola(a.uniform(.025, .06), (a.uniform(-3, 3), a.uniform(4.2, 8), a.uniform(1.2, 6.6)), mat('keping salju', '#ffffff', .8, pijar=.8), seg=8) for _ in range(150)]
    m = kayu('meja 1864', '#8a5a34', '#5f3a20', 1.4, 'X', .45, .3); kubus((18, 5.4, .4), (0, 0, -.2), m, .05)
    for i, (w, h) in enumerate([('#e3b23c', .62), ('#d98a2b', .5), ('#c4552d', .58), ('#7fb0c9', .45), ('#5b9a6c', .55), ('#e8dcae', .4)]): _erlen(-5.9 + 1.62 * i if i < 3 else -5.1 + 1.62 * (i - 3), .9 if i < 3 else -.75, 0, w, h, .82 if i < 3 else .74)
    _catatan(1.2, -.95, .1, 1); _catatan(3.5, -.8, -.07, 2); kubus((18, .2, 5), (0, 2.6, -2.9), d, 0); pn = mat('pena bulu', '#f4f4ef', .8); lembar(lambda u, v: (5.2 + .5 * v + (u - .5) * .34 * sin(pi * (.1 + .85 * v)), .3 + .25 * v, .6 + 2.0 * v), 6, 14, pn, tebal=.01); bubut([(0, 0), (.36, 0), (.4, .3), (.2, .52), (.22, .62), (0, .6)], mat('botol tinta', '#1e2a44', .15, lapis=1), (5.25, .28, 0), seg=48)
    lk = _baja('#c9a24a', .3); bubut([(0, 0), (.62, 0), (.58, .12), (.14, .3), (.12, .9), (.5, 1.05), (.52, 1.5), (.2, 1.62), (0, 1.62)], lk, (6.5, 1.1, 0), seg=64); bubut([(.34, 1.62), (.46, 2.1), (.3, 2.75), (.22, 3.1)], kaca_jernih('kaca lampu', '#ffe2b0', .5, .03, 2.2), (6.5, 1.1, 0), seg=64); _api(6.5, 1.1, 1.66, .62, .16, 2); titik((6.5, .5, 2.3), 130, '#ffb45c', .2)
    langit([(-1, '#6f6a60'), (0, '#b9c4cf'), (1, '#dfe8f2')], .35); lampu((0, 5.4, 5.4), 420, 5, '#d8e6f7', (0, -1, 0)); lampu((-5, -7, 7), 520, 4, '#ffdcae', (0, 0, 1)); kamera((.2, -13.2, 4.7), (.3, 0, 2.1), 32); return dict(terang=.16)
def _rumah_kanal(x, y, w, L, T, gaya, benih):
    """Rumah tepi kanal: sempit, tinggi, dan atapnya bertangga atau berlonceng."""
    a = random.Random(benih); b, p, kc = mat('bata kanal ' + w, w, .9, benjol=.5, frek=26, jarak=.015, ragam=.3, gelap=campur(w, '#20140f', .35), frek2=9), mat('kusen kanal', '#f4efe4', .6), mat('kaca kanal', '#2c3a4a', .08, lapis=1)
    kubus((L, 3, T), (x, y + 1.5, T / 2), b, .02); n = 4
    if gaya == 0: [(kubus((L * (1 - (i + 1) / (n + 1.6)), .5, .42), (x, y + .25, T + .21 + .42 * i), b, .02), kubus((L * (1 - (i + 1) / (n + 1.6)) + .14, .6, .09), (x, y + .25, T + .45 + .42 * i), p, .01)) for i in range(n)]
    else:
        P = [(L / 2, 0), (L / 2, .2), (L * .42, .55), (L * .26, .8), (L * .2, 1.4), (L * .22, 1.7), (.05, 2.05)]
        for i in range(26):
            z = 2.05 * (i + .5) / 26; k = next(k for k in range(len(P) - 1) if z <= P[k + 1][1]); w_ = P[k][0] + (P[k + 1][0] - P[k][0]) * (z - P[k][1]) / (P[k + 1][1] - P[k][1]); kubus((2 * w_, .5, .083), (x, y + .25, T + z), b, 0); kubus((2 * w_ + .14, .42, .083), (x, y + .27, T + z), p, 0)
    kubus((.42, .56, .62), (x, y + .24, T + .75), p, .03); kubus((.3, .6, .5), (x, y + .22, T + .75), kc, .02)
    for j in range(3):
        for i in range(3):
            if j == 0 and i == 1: continue
            u, z = x + (i - 1) * L * .3, 1.35 + (T - 1.6) * j / 2.6; kubus((L * .2 + .16, .16, 1.26), (u, y - .02, z), p, .02); kubus((L * .2, .2, 1.1), (u, y - .03, z), kc, .01); kubus((.05, .26, 1.1), (u, y - .03, z), p, 0); kubus((L * .2, .26, .05), (u, y - .03, z + .18), p, 0)
    kubus((L * .24, .2, 1.7), (x, y - .03, .85), mat(f'pintu kanal {benih}', ['#2f5d4a', '#7a2f2a', '#294a6d'][benih % 3], .4, lapis=.5), .03); kubus((L * .24 + .2, .12, 1.86), (x, y - .01, .93), p, .02); [kubus((L * .3, .3 + .3 * i, .14), (x, y - .2 - .12 * i, .23 - .14 * i), mat('batu tangga', '#b8b4a9', .9), .02) for i in range(2)]
def k11e_amsterdam():
    """Rumah-rumah di tepi kanal Amsterdam, 1877, dengan sebuah perahu."""
    _siang((.5, .6, -.75), 3.0, .8); x = -9.4
    for i, (w, L, T, g) in enumerate([('#8d4632', 2.9, 6.3, 0), ('#c08a5c', 2.7, 5.7, 1), ('#5c6d78', 3.1, 6.8, 0), ('#a9523a', 2.8, 6.0, 1), ('#d2bd98', 3.0, 6.5, 0), ('#7c3f30', 2.8, 5.8, 1), ('#b07a4e', 2.9, 6.4, 0)]): _rumah_kanal(x + L / 2, 3, w, L - .04, T, g, i); x += L
    j, t = mat('jalan batu', '#a39c8f', .95, benjol=.8, frek=10, jarak=.03), mat('dinding kanal', '#7b6f62', .95, benjol=.9, frek=5, jarak=.05, ragam=.4, gelap='#5b5146'); kubus((60, 2.6, .3), (0, 1.8, -.15), j, .02); kubus((60, .5, 1.5), (0, .3, -.72), t, .03); kubus((60, .62, .14), (0, .3, .06), mat('bibir kanal', '#c4bcad', .9), .02)
    lembar(lambda u, v: (-30 + 60 * u, -24 + 24.1 * v, -.95), 1, 1, mat('air kanal', '#3d5f5c', .05, lapis=1, benjol=.35, frek=1.6, jarak=.05))
    for px, py, s in [(-7.8, 1.2, .95), (1.9, 1.2, 1.05), (8.4, 1.2, .9)]: pohon(px, py, 0, s, '#7f9a45')
    for px in (-4.9, -1.2, 5.2): silinder(.09, 1.9, (px, .85, 0), mat('tiang lampu', '#25302c', .5, lapis=.4)); bubut([(0, 1.86), (.16, 1.9), (.24, 2.3), (0, 2.5)], pijar('lampu gas', '#ffe9b8', 1.1), (px, .85, 0), seg=6, sudut=20)
    kp = kayu('perahu', '#7d4f2d', '#563319', 1.5, 'X', .5, .25); f = lambda u, v: ((2 * u - 1) * 2.1, (.68 * (1 - abs(2 * u - 1) ** 2.6)) * sin(pi * (v - .5)), .62 * abs(2 * v - 1) ** 1.6 + .28 * abs(2 * u - 1) ** 3); lembar(f, 40, 20, kp, (-2.6, -3.2, -1.05), (0, 0, .12), tebal=.07); [kubus((.3, 1.05, .07), (-2.6 + d, -3.2 + d * .12, -.62), kp, .02, (0, 0, .12)) for d in (-.8, .5)]
    kamera((.3, -14.5, 2.7), (.4, 2, 2.75), 34); return dict(terang=.04)
def k11e_rontgen():
    """Foto rontgen di kotak lampu: lambung dan usus yang terisi barium sulfat tampak putih. Di depannya segelas cairan barium."""
    langit([(-1, '#28303f'), (0, '#4a566c'), (1, '#6d7b94')], .5); kubus((40, .4, 24), (0, 4.4, 4), mat('dinding klinik', '#4c5b73', .95), 0); m = kayu('meja klinik', '#caa278', '#a47c50', 1.3, 'X', .45, .3); kubus((40, 6, .4), (0, 1.2, -.2), m, .05)
    kubus((6.5, .5, 7.5), (-.9, 3.9, 4.05), mat('kotak lampu', '#d5dbe4', .4, lapis=.4), .12); kubus((6.0, .1, 7.0), (-.9, 3.62, 4.05), pijar('panel lampu', '#e6f1ff', 1.35), 0); kubus((5.3, .04, 6.3), (-.9, 3.52, 4.05), mat('film rontgen', '#0c1420', .35, lapis=.4), 0)
    t = lambda w, k: pijar(f'bayangan {w}{k}', w, k); x0, y = -.9, 3.44; bd = t('#2c3d52', .8); bola(1, (x0, y + .05, 3.9), bd, (2.3, .02, 3.05), 64)
    for i in range(11): kubus((.5, .03, .4), (x0, y, 1.35 + .52 * i), t('#7f97b2', .75), .08); kubus((.95, .025, .12), (x0, y + .01, 1.35 + .52 * i), t('#647b96', .7), .05)
    for j in range(5):
        for q in (-1, 1): pipa([(x0 + q * .25, y + .01, 6.35 - .56 * j), (x0 + q * 1.1, y + .01, 6.5 - .56 * j), (x0 + q * (1.75 + .06 * j), y + .01, 5.95 - .56 * j), (x0 + q * (1.55 + .06 * j), y + .01, 5.35 - .56 * j)], .075, t('#5d7490', .72))
    p = t('#ffffff', 1.5); lebur([((x0 + .75, y - .06, 4.75), (x0 + .95, y - .06, 4.0), .36, .5), ((x0 + .95, y - .06, 4.0), (x0 + .7, y - .06, 3.35), .5, .42), ((x0 + .7, y - .06, 3.35), (x0 + .05, y - .06, 3.05), .42, .26), ((x0 + .05, y - .06, 3.05), (x0 - .45, y - .06, 3.25), .26, .17), ((x0 + .7, y - .06, 4.9), (x0 + .35, y - .06, 6.6), .12, .1)], p, .05, 8)
    pipa([(x0 - .45, y - .05, 3.25), (x0 - .95, y - .05, 3.0), (x0 - .8, y - .05, 2.45)] + [(x0 + 1.05 * cos(pi * i) * (.75 + .1 * (i % 3)), y - .05, 2.45 - .17 * i) for i in range(1, 9)], .15, p, ujung=None)
    bubut([(0, .05), (.62, .05), (.74, 1.75), (.8, 1.78), (.8, 1.7), (.68, .02), (0, 0)], kaca_jernih('kaca gelas barium', '#a9cbd8', .7, .03, 2.4), (4.4, .3, 0), seg=64); bubut([(0, .08), (.58, .08), (.68, 1.35), (0, 1.35)], mat('cairan barium', '#fbfaf6', .5, sss=.2), (4.4, .3, 0), seg=64)
    antara((4.2, .1, .4), (5.0, .5, 2.5), .05, mat('sedotan', '#3c7be0', .4)); lampu((6, -6, 8), 620, 4, '#fff0dc', (3, 0, 1)); lampu((-7, -6, 6), 220, 4, '#cfe0ff', (0, 2, 2)); kamera((.6, -11.5, 4.3), (.55, 3, 3.6), 36); return dict(terang=.08)

# ---------- pelajaran 5: wadah reaksi dengan satu alat ukur, dan mesin gas darah ----------
def _layar_angka(x, y, z, baris, L=3.2, T=1.5, w='#7dffa6', rot=(0, 0, 0)):
    """Kotak alat ukur dengan layar gelap; baris: [(tulisan, ukuran, dx, dz, warna)]"""
    with Kumpul() as g:
        kubus((L, .9, T), (0, 0, T / 2), mat('badan alat ukur', '#e7ebf0', .4, lapis=.4), .12); kubus((L - .34, .06, T - .4), (0, -.46, T / 2), mat('layar alat', '#0d1a16', .25, lapis=.5), .03)
        for t, u, dx, dz, c in baris: _tulis(t, u, (dx, -.51, T / 2 + dz), pijar('angka layar ' + (c or w), c or w, 1.5))
    return induk(g.isi, (x, y, z), rot)
def k11e_pengukur():
    """Reaktor baja di laboratorium. Alat ukurnya hanya menampilkan satu gas: NH3."""
    langit([(-1, '#aeb6c4'), (0, '#e9eef6'), (1, '#ffffff')], .55); kubus((60, .4, 24), (0, 6.2, 6), mat('dinding lab', '#cfdbe4', .95), 0); lt = mat('lantai lab', '#b9c3cc', .35, lapis=.4); kubus((60, 30, .3), (0, -4, -.15), lt, 0); b, k = _baja('#c9d0da', .24), _baja('#8a93a3', .35)
    for i in range(-4, 5): kubus((.06, .1, 24), (3.2 * i, 5.97, 6), mat('nat dinding', '#b4c3cf', .9), 0)
    x = -2.6; bubut([(0, 1.0)] + [(2.05 * sin(q), 2.0 - 1.0 * cos(q)) for q in [pi / 2 * i / 14 for i in range(1, 15)]] + [(2.05, 4.6)] + [(2.05 * cos(q), 4.6 + 1.0 * sin(q)) for q in [pi / 2 * i / 14 for i in range(1, 15)]], b, (x, 1.2, 0), seg=96); [bubut([(2.05, z), (2.19, z), (2.19, z + .22), (2.05, z + .22)], k, (x, 1.2, 0), seg=96) for z in (2.0, 4.35)]
    [antara((x + 1.55 * cos(q), 1.2 + 1.55 * sin(q), 0), (x + 1.55 * cos(q), 1.2 + 1.55 * sin(q), 1.7), .13, k) for q in (.8, 2.35, 3.93, 5.5)]
    silinder(.62, .5, (x, -1.0, 3.15), k, .04, (pi / 2, 0, 0)); silinder(.46, .1, (x, -1.42, 3.15), pijar('jendela reaktor', '#ffb14d', .9), .02, (pi / 2, 0, 0)); [bola(.06, (x + .54 * cos(i * pi / 4), -1.5, 3.15 + .54 * sin(i * pi / 4)), b, seg=16) for i in range(8)]
    for dx, w in ((-.7, '#3c6be0'), (.7, '#dfe3e8')): pipa([(x + dx, 1.2, 5.3), (x + dx, 1.2, 6.6), (x + dx * 2.2, 1.4, 7.2), (x + dx * 6, 1.6, 7.3), (x + dx * 20, 1.8, 7.3)], .17, _cat(w)); bubut([(.17, 0), (.34, .02), (.34, .24), (.17, .26)], k, (x + dx, 1.2, 5.75), seg=40)
    kubus((5.4, 2.0, .24), (4.2, .5, 1.9), kayu('bangku lab', '#c99b66', '#9b6f42', 1.2, 'X', .5, .2), .05); [kubus((.2, 1.7, 1.9), (4.2 + s * 2.4, .5, .92), k, .03) for s in (-1, 1)]
    _layar_angka(4.2, .3, 2.02, [('NH', .62, -.98, .02, None), ('3', .36, -.49, -.15, None), ('2 mol', .62, .62, .02, None)], 3.7, 1.75); pipa([(x + 1.95, 1.0, 3.5), (.4, .9, 3.5), (1.1, .7, 3.1), (2.4, .5, 2.9)], .1, _karet('#343a46'))
    for i, (h, w) in enumerate([('N', '#3c6be0'), ('H', '#aeb6c2')]): px = -7.3 + 1.55 * i; bubut([(0, 0), (.62, 0), (.66, .1), (.66, 3.5), (.42, 4.1), (.2, 4.25), (.2, 4.6), (0, 4.6)], _cat(w), (px, 2.6, 0), seg=64); _tulis(h, .58, (px, 1.93, 2.5), mat('huruf tabung gas', '#ffffff' if i == 0 else '#30394a', .6)); _tulis('2', .34, (px + .33, 1.93, 2.32), mat('huruf tabung gas', '#ffffff' if i == 0 else '#30394a', .6))
    lampu((-7, -8, 9), 900, 5, '#fff2df', (-1, 0, 3)); lampu((8, -6, 7), 420, 4, '#dfe9ff', (2, 0, 3)); kamera((.2, -15.5, 4.7), (0, 1, 3.5), 38); return dict(terang=.02)
def k11e_gasdarah():
    """Mesin gas darah: pH dan pCO2 diukur, HCO3- dihitung."""
    langit([(-1, '#b7c4cf'), (0, '#f1f6fb'), (1, '#ffffff')], .55); layar('#dbe8ee', 40, 7, 20, 3); p, a = mat('badan mesin', '#f3f6f9', .35, lapis=.4), mat('aksen mesin', '#2f8f9d', .4, lapis=.4)
    kubus((6.6, 3.2, 1.7), (0, .6, .85), p, .22); kubus((6.62, 3.22, .22), (0, .6, .55), a, .04); kubus((5.6, .7, 4.0), (0, 1.3, 3.6), p, .2, (-.12, 0, 0)); kubus((5.0, .08, 3.4), (0, .92, 3.62), mat('layar mesin', '#0f1d2b', .2, lapis=.6), .04, (-.12, 0, 0))
    h, u = pijar('angka mesin', '#e8f6ff', 1.3), pijar('angka hitung', '#ffc861', 1.5)
    for i, (n, v, m) in enumerate([('pH', '7,40', h), ('pCO', '40', h), ('HCO', '24', u)]):
        z = 4.62 - 1.02 * i; y = .84 + .12 * (z - 3.62); _tulis(n, .62, (-1.35, y, z), m, (pi / 2 - .12, 0, 0)); _tulis(v, .7, (1.35, y, z), m, (pi / 2 - .12, 0, 0))
        if i: _tulis('2' if i == 1 else '3', .36, (-.61 if i == 1 else -.55, y, z - .19), m, (pi / 2 - .12, 0, 0))
        if i == 2: _tulis('−', .38, (-.5, y, z + .19), m, (pi / 2 - .12, 0, 0))
        if i < 2: kubus((4.5, .02, .03), (0, y - .01, z - .5), pijar('garis mesin', '#3f5a72', .8), 0, (-.12, 0, 0))
    silinder(.26, .5, (1.9, -1.0, .95), a, .03, (pi / 2, 0, 0)); g = kaca_jernih('kaca semprit', '#b8d4df', .7, .03, 2.4); q = (1.9, -1.35, .95); bubut([(0, 0), (.3, 0), (.3, 1.9), (0, 1.9)], g, (1.9, -3.3, .95), rot=(-pi / 2, 0, 0), seg=48); bubut([(0, .02), (.26, .02), (.26, 1.25), (0, 1.25)], mat('darah semprit', '#a01522', .25, lapis=.8), (1.9, -2.65, .95), rot=(-pi / 2, 0, 0), seg=48); silinder(.42, .1, (1.9, -4.05, .95), p, .02, (pi / 2, 0, 0)); silinder(.1, .8, (1.9, -3.65, .95), p, .02, (pi / 2, 0, 0))
    lampu((-6, -7, 8), 620, 5, '#fff4e6', (0, 0, 2.4)); lampu((6, -4, 6), 260, 4, '#dceaff', (0, 0, 2.5)); kamera((-1.6, -13.2, 4.4), (.05, 0, 2.85), 49); return dict(terang=.02)

# ---------- pelajaran 6: semangkuk bakso dengan cuka ----------
def _mangkuk(x, y, w='#f7f5ef', garis='#2f64c8', r=2.5, t=1.7):
    """Mangkuk keramik bergaris biru; mengembalikan tinggi permukaan kuahnya."""
    P = [(0, .12), (.95, .12), (.95, 0), (1.12, 0), (1.12, .2), (r * .72, .55), (r * .95, t * .72), (r, t), (r - .1, t + .03), (r - .16, t - .04), (r * .87, t * .7), (r * .62, .62), (0, .36)]
    bubut(P, mat('keramik ' + w, w, .16, lapis=.9), (x, y, 0), seg=128); bubut([(r * .985, t * .86), (r * 1.004, t * .93), (r * .996, t * .94), (r * .98, t * .87)], mat('garis mangkuk', garis, .2, lapis=.9), (x, y, 0), seg=128); return t * .74
def _botol_bumbu(x, y, isi, tulisan, tutup, s=1, ket=None, w_label='#fdfbf4', w_tulis='#1f2937', putar=0, u1=.36):
    with Kumpul() as g:
        P = [(0, 0), (.7, 0), (.78, .08), (.78, 2.3), (.7, 2.62), (.34, 3.05), (.3, 3.5), (.34, 3.52), (.34, 3.6), (0, 3.6)]; bubut(P, kaca_jernih('kaca botol bumbu', '#b9d5de', .6, .03, 2.4), seg=72); bubut([(0, .06), (.7, .06), (.72, .1), (.72, 2.28), (0, 2.28)], isi, seg=72)
        bubut([(0, 3.5), (.4, 3.5), (.4, 3.95), (.3, 4.05), (.12, 4.5), (0, 4.55)], _cat(tutup), seg=48); lembar(lambda u, v: (.795 * sin(1.9 * (u - .5)), -.795 * cos(1.9 * (u - .5)), .55 + 1.35 * v), 24, 2, mat('label ' + tulisan, w_label, .7), tebal=.01)
        for i, (t, u, z) in enumerate([(tulisan, u1, 1.4 if ket else 1.2)] + ([(ket, .4, .92)] if ket else [])):
            o = _tulis(t, u, (0, -.83, z), mat('tinta ' + tulisan, w_tulis, .7))
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def k11e_cuka():
    """Semangkuk bakso, sebotol cuka 5%, dan sebotol sambal di meja kayu."""
    langit([(-1, '#7d6a58'), (0, '#ffe9cf'), (1, '#fff8ee')], .5); a = random.Random(9); kubus((60, 16, .4), (0, 2, -.2), kayu('meja bakso', '#a86d3c', '#744321', 1.1, 'X', .45, .3), .05); kubus((60, .4, 24), (0, 9, 5), mat('dinding warung', '#d9b27c', .95, ragam=.3, gelap='#c2935a', frek=.5, frek2=.6), 0)
    for i in range(-6, 7): kubus((.08, .1, 24), (3.4 * i, 8.76, 5), mat('sela papan', '#a87b48', .95), 0)
    x, y = -2.0, .2; z = _mangkuk(x, y); bubut([(0, z - .3), (2.05, z - .3), (2.22, z), (0, z)], mat('kuah', '#c98d45', .06, lapis=1, alfa=.9), (x, y, 0), seg=96); mi, bk, dn = mat('mi', '#f0cf74', .4, sss=.2, lapis=.4), mat('bakso', '#b08a70', .55, sss=.15, benjol=.35, frek=7, jarak=.03, ragam=.35, gelap='#8f6a53', lapis=.35), mat('daun bawang', '#5da23c', .5, lapis=.3)
    for i in range(46):
        q, r, k = a.uniform(0, 2 * pi), a.uniform(.1, 1.25), a.uniform(.35, .8); cx, cy, f = x + r * cos(q) * .9 + .3, y + r * sin(q) * .8 + .45, a.uniform(0, 6); pipa([(cx + k * cos(f + 1.1 * j) * (1 + .15 * a.random()), cy + k * .8 * sin(f + 1.1 * j), z + .04 + .16 * a.random()) for j in range(5)], .045, mi)
    for bx, by, r in [(-1.05, -.75, .56), (.12, -1.12, .6), (1.18, -.55, .55), (-1.35, .42, .5), (1.4, .5, .5)]: bola(r, (x + bx, y + by, z + .16), bk, (1, 1, .92), 48, goyang=.03, frek=2)
    for i in range(34): q, r = a.uniform(0, 2 * pi), 1.85 * a.random() ** .5; bubut([(.07, 0), (.1, 0), (.1, .05), (.07, .05)], dn, (x + r * cos(q), y + r * sin(q), z + a.uniform(.2, .3) if r < 1.2 else z + .02), rot=(a.uniform(-.6, .6), a.uniform(-.6, .6), 0), seg=16)
    for i in range(26): q, r = a.uniform(0, 2 * pi), 1.3 * a.random() ** .5; bubut([(.05, 0), (.09, .02), (.05, .05)], mat('bawang goreng', '#a5561c', .5), (x + .3 + r * cos(q), y + .4 + r * sin(q), z + .3), rot=(a.uniform(-1, 1), a.uniform(-1, 1), 0), seg=10)
    [setattr(o, 'visible_shadow', False) for o in kepulan(x + .2, y + .4, z + .5, 3.2, .42, '#ffffff', 9, (.16, .05), .2, 4)]
    _botol_bumbu(2.6, .5, mat('isi cuka', '#eef5ee', .05, lapis=.8, alfa=.5), 'CUKA', '#d8352a', 1.08, '5%', putar=-.16); _botol_bumbu(4.75, 1.3, mat('isi sambal', '#c8321a', .35, lapis=.5), 'SAMBAL', '#2e7d3a', .98, None, '#fff3d6', '#a3200f', -.29, .27)
    b = _baja('#dfe3ea', .16); sd = bubut([(0, -.12), (.3, -.1), (.42, 0), (.38, 0), (.28, -.06), (0, -.08)], b, (3.0, -2.1, .16), seg=48); sd.scale = (1.35, 1, 1); sd.rotation_euler = (0, 0, .25); antara((3.45, -1.98, .17), (5.9, -1.4, .3), .07, b, .1)
    lampu((-6, -7, 9), 950, 4, '#ffe6c2', (-1, 0, 1)); lampu((7, -5, 7), 330, 4, '#fff4e6', (2, 0, 1)); kamera((.4, -13.6, 6.6), (.5, .2, 1.65), 45); return dict(terang=.04)

# ---------- pelajaran 7: bolu dan jam selam ----------
def _remah(nama='remah bolu', w='#f7dd98', lubang='#c98f3e'):
    """Bahan muka potongan bolu: rongga besar dan kecil yang tidak beraturan, dan remah yang kasar."""
    m = bpy.data.materials.get(nama)
    if m: return m
    from kit import _dasar, _jenjang
    m, n, l, p = _dasar(nama); p.inputs['Roughness'].default_value = .95; p.inputs['Subsurface Weight'].default_value = .18; k = n.new('ShaderNodeTexCoord'); goyah = n.new('ShaderNodeTexNoise'); goyah.inputs['Scale'].default_value = 3.4; goyah.inputs['Detail'].default_value = 4; l.new(k.outputs['Object'], goyah.inputs['Vector'])
    c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.blend_type = 'LINEAR_LIGHT'; c.inputs[0].default_value = .16; l.new(k.outputs['Object'], c.inputs[6]); l.new(goyah.outputs['Color'], c.inputs[7]); warna_ = tinggi = None
    for skala, dalam, a, b, kuat in ((3.6, .07, .10, .42, .8), (8, .035, .08, .46, .7), (17, .016, .1, .5, .5)):
        t = n.new('ShaderNodeTexVoronoi'); t.inputs['Scale'].default_value = skala; l.new(c.outputs[2], t.inputs['Vector']); r = _jenjang(n, [(a, '#000000'), (b, '#ffffff')]); l.new(t.outputs['Distance'], r.inputs[0])
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = warna(campur(w, lubang, kuat)); x.inputs[7].default_value = warna(w); l.new(r.outputs[0], x.inputs[0])
        if warna_: d = n.new('ShaderNodeMix'); d.data_type = 'RGBA'; d.blend_type = 'DARKEN'; d.inputs[0].default_value = 1; l.new(warna_, d.inputs[6]); l.new(x.outputs[2], d.inputs[7]); warna_ = d.outputs[2]
        else: warna_ = x.outputs[2]
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 1; bp.inputs['Distance'].default_value = dalam; l.new(r.outputs[0], bp.inputs['Height'])
        if tinggi: l.new(tinggi, bp.inputs['Normal'])
        tinggi = bp.outputs['Normal']
    h = n.new('ShaderNodeTexNoise'); h.inputs['Scale'].default_value = 26; h.inputs['Detail'].default_value = 6; l.new(k.outputs['Object'], h.inputs['Vector']); bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .8; bp.inputs['Distance'].default_value = .03; l.new(h.outputs['Fac'], bp.inputs['Height']); l.new(tinggi, bp.inputs['Normal'])
    l.new(warna_, p.inputs['Base Color']); l.new(bp.outputs['Normal'], p.inputs['Normal']); return m
def _bolu(p, tebal, rot=(0, 0, 0), s=1, n=56):
    """Sepotong bolu loyang; muka potongannya menghadap -y, alasnya di z = 0."""
    kulit = mat('kulit bolu', '#a9601f', .72, benjol=.45, frek=9, jarak=.03, ragam=.6, gelap='#7c3d10', frek2=1.3)
    def tepi(k): return [(k * x, k * (z - 1.3) + 1.3) for x, z in [(-1.5, 0), (1.5, 0)] + [(1.72 * cos(q) * (1 - .06 * sin(q)) , 1.9 + 1.25 * sin(q) ** .8 * (1 + .05 * cos(5 * q))) for q in [pi * i / (n - 3) for i in range(n - 2)]]]
    A, B = tepi(1), tepi(.955); K = len(A)
    with Kumpul() as g:
        v = [(x, 0, z) for x, z in A] + [(x, tebal, z) for x, z in A]; jala('kulit', v, [(i, i + K, (i + 1) % K + K, (i + 1) % K) for i in range(K)], kulit)
        for y, d in ((0, 1), (tebal, -1)):
            jala('pinggir', [(x, y, z) for x, z in A] + [(x, y, z) for x, z in B], [((i, (i + 1) % K, (i + 1) % K + K, i + K)[::d]) for i in range(K)], kulit, halus=False); jala('remah', [(x, y - .002 * d, z) for x, z in B], [tuple(range(K))[::d]], _remah(), halus=False)
    return induk(g.isi, p, rot, s)
def k11e_bolu():
    """Bolu yang baru dipotong, remahnya penuh rongga, dengan sekotak soda kue dan sesendok serbuknya."""
    langit([(-1, '#8b7a68'), (0, '#ffeeda'), (1, '#fffaf2')], .55); kubus((60, 18, .4), (0, 3, -.2), kayu('meja dapur bolu', '#c59463', '#94633a', 1.0, 'X', .42, .3), .05); kubus((60, .4, 24), (0, 11, 5), mat('dinding dapur', '#cfe0dc', .95), 0)
    u = mat('ubin dapur', '#e9f3f0', .18, lapis=.7)
    for i in range(-9, 10):
        for j in range(5): kubus((1.92, .16, 1.32), (2.02 * i + 1.0 * (j % 2), 10.74, .9 + 1.42 * j), u, .06)
    kubus((8.6, 4.6, .34), (-2.6, 2.2, .17), kayu('talenan bolu', '#d9ac74', '#ab7440', 1.6, 'X', .5, .2), .14); _bolu((-2.95, .5, .34), 3.3, (0, 0, .16), 1.12)
    pr = mat('piring bolu', '#fbfaf6', .14, lapis=.9); bubut([(0, .05), (1.5, .05), (1.7, .1), (2.5, .3), (2.57, .37), (2.47, .4), (1.7, .22), (1.4, .16), (0, .16)], pr, (1.55, -1.75, 0), seg=120)
    _bolu((1.5, -1.95, .19), .7, (-.07, 0, .14), .9)
    with Kumpul() as g:
        kubus((1.9, .95, 2.7), (0, 0, 1.35), mat('karton soda', '#f28c28', .5, lapis=.2), .05); kubus((1.72, .02, 1.25), (0, -.485, 1.55), mat('label soda', '#fffaf0', .6), .02); t = mat('huruf soda', '#a63d0a', .6); _tulis('SODA', .46, (0, -.505, 1.78), t); _tulis('KUE', .46, (0, -.505, 1.3), t); kubus((1.9, .02, .16), (0, -.48, .5), mat('pita soda', '#ffd9a0', .6), 0)
    induk(g.isi, (5.0, 1.3, 0), (0, 0, -.2), 1.12); b = _baja('#dfe3ea', .16)
    sd = bubut([(0, -.12), (.3, -.1), (.42, 0), (.38, 0), (.28, -.06), (0, -.08)], b, (4.75, -1.35, .14), seg=48); sd.scale = (1.35, 1, 1); sd.rotation_euler = (0, 0, .3); antara((5.22, -1.2, .16), (7.2, -.58, .3), .065, b, .095)
    s_ = mat('serbuk soda', '#ffffff', .95, benjol=.5, frek=18, jarak=.03); bola(.36, (4.75, -1.35, .17), s_, (1.25, .92, .52), 48, goyang=.08, frek=5); a = random.Random(3)
    for _ in range(46): q, r = a.uniform(0, 6.28), a.uniform(.55, 1.0) ** 1; bola(a.uniform(.014, .034), (4.6 + r * cos(q) * 1.2, -1.45 + r * sin(q) * .7, .02), s_, seg=8)
    lampu((-6, -8, 9), 1000, 4, '#fff0da', (-1, 0, 1)); lampu((8, -5, 6), 300, 4, '#eef5ff', (2, 0, 1)); kamera((.6, -14.4, 5.6), (.75, .2, 1.52), 45); return dict(terang=.04)
def k11e_selam():
    """Lengan penyelam di dalam laut dengan jam selam yang menunjukkan kedalaman 30 meter."""
    from fauna import hewan
    from adegan_iklim import _karang
    a = random.Random(12); n = mat('neoprena', '#20283a', .7, benjol=.18, frek=60, jarak=.006); pita = mat('garis neoprena', '#f2b01e', .5); s = mat('sarung selam', '#2c3344', .62, benjol=.15, frek=50, jarak=.006); krt = _karet('#15181f')
    with Kumpul() as g:
        antara((-9, 0, -.5), (-1.1, 0, .0), 1.25, n, .92, 64); antara((-1.35, 0, -.02), (-1.02, 0, .0), .96, pita, .945, 64); antara((-1.1, 0, 0), (2.1, 0, .12), .88, s, .8, 64)
        bola(1.05, (2.9, 0, .1), s, (1.12, .82, .98), 48)
        for i, (z, t) in enumerate([(.78, 0), (.32, .1), (-.14, .08), (-.58, -.04)]): kapsul((3.35, -.15, z * .9 + .08), (4.35 + t, -.55, z * .92 + .06), .3, s, .27); kapsul((4.35 + t, -.55, z * .92 + .06), (4.0 + t, -1.12, z * .84 + .04), .27, s, .24)
        kapsul((2.6, -.6, .72), (3.4, -1.2, .52), .31, s, .27); kapsul((3.4, -1.2, .52), (3.9, -1.34, .1), .27, s, .23)
        antara((-.1, 0, .03), (1.35, 0, .08), 1.0, krt, .96, 64); kubus((2.5, .34, 1.95), (.62, -1.0, .06), mat('badan jam selam', '#3a4150', .35, lapis=.4), .16); kubus((2.16, .06, 1.62), (.62, -1.18, .06), mat('layar jam selam', '#06140f', .15, lapis=.8), .1)
        w = pijar('angka jam', '#8dffb4', 1.6); _tulis('30 m', .62, (.62, -1.225, .32), w); _tulis('TEKANAN', .2, (.62, -1.225, -.12), pijar('huruf jam', '#d7f5ff', 1.1)); _tulis('4 atm', .42, (.62, -1.225, -.42), pijar('tekanan jam', '#ffd166', 1.4))
        for z in (.75, -.62): kubus((.16, .2, .3), (1.92, -1.0, z), _baja('#9aa3b2'), .05)
    induk(g.isi, (-.9, 0, .15), (0, -.1, .06), 1.12)
    gm = mat('gelembung', '#e9fbff', .02, tembus=1, ior=1.06, lapis=1, pijar=.05)
    for i in range(34): r = .05 + .17 * a.random() ** 2; bola(r, (a.uniform(4.2, 7.4), a.uniform(-1, 3), a.uniform(-4, 4.6)), gm, (1.1, 1.1, .92), 20)
    lembar(lambda u, v: (-30 + 60 * u, 4 + 30 * v, -6.4 + .6 * noise.noise(Vector((u * 7, v * 5, 1)))), 60, 40, mat('dasar laut dalam', '#8fa694', .95, benjol=.6, frek=2, jarak=.15))
    for x, y, k, w, b in ((-9, 9, 1.4, '#d9786a', 1), (-3.8, 13, 1.3, '#cda04a', 2), (7.4, 10, 1.6, '#a86ab4', 3), (12, 15, 1.5, '#d9786a', 4)): _karang(x, y, -6.0, k, w, b)
    for x, y, z, k, p in ((-6.4, 8, 3.2, .5, 0), (-4.6, 9, 4.1, .42, 0), (-8.2, 10, 4.5, .4, 0), (6.8, 9, -2.6, .5, pi)): hewan('ikan_kecil', (x, y, z), k, p)
    langit([(-1, '#0a3c5e'), (-.1, '#17709a'), (.25, '#3aa5c8'), (1, '#b4ecf7')], .9); matahari((.2, .4, -1), 2, '#dff8ff', 6); lampu((-4, -9, 6), 900, 5, '#e6f8ff', (0, 0, 0)); lampu((6, -7, -2), 260, 4, '#bfe9ff', (0, 0, 0)); kamera((0, -14.5, .9), (.1, 0, .1), 50); return dict(terang=.08)

# ---------- pelajaran 8: satu tabung diukur dua tim, dan ban mobil ----------
def k11e_dua_tim():
    """Satu tabung gas cokelat di tengah. Alat tim A menunjukkan Kc, alat tim B menunjukkan Kp."""
    langit([(-1, '#c9bca9'), (0, '#fff5e6'), (1, '#eaf2ff')], .55); kubus((60, 16, .4), (0, 3, -.2), kayu('meja dua tim', '#c79a67', '#96673c', 1.0, 'X', .42, .3), .05); kubus((60, .4, 24), (0, 10, 5), mat('dinding lab', '#d7e2e6', .95), 0)
    rk = kayu('rak lab', '#a97646', '#7a5130', 1.2, 'X', .5, .2)
    for z in (3.4, 5.6): kubus((26, 1.6, .22), (0, 9.2, z), rk, .05)
    a = random.Random(6); W = ['#2f7fd6', '#e0912f', '#3f9c62', '#c74a4a', '#8a5bc0', '#e6d9b8']
    for i in range(17):
        x, z = -11.4 + 2.05 * (i % 12) + a.uniform(-.2, .2), 3.51 if i < 12 else 5.71
        if i >= 12: x = -10 + 4.7 * (i - 12)
        _erlen(x, 9.1, z, W[i % 6], .5, .62) if i % 3 == 0 else bubut([(0, 0), (.42, 0), (.46, .06), (.46, 1.0), (.24, 1.22), (.24, 1.46), (0, 1.46)], mat('botol rak ' + W[i % 6], W[i % 6], .2, lapis=.7), (x, 9.1, z), seg=40)
    bs = _baja('#8d96a6', .3); kubus((2.5, 2.0, .28), (0, 0, .14), mat('alas statif', '#3a4252', .45, lapis=.3), .08); antara((-.95, .5, .2), (-.95, .5, 5.4), .08, bs)
    for z in (2.0, 3.9): antara((-.95, .5, z), (-.55, .1, z), .07, bs); bubut([(.66, -.12), (.74, -.12), (.74, .12), (.66, .12)], bs, (0, 0, z), seg=48)
    _ampul(0, 0, .3, '#9c4d18', .62, 4.7, .66)
    for s, tim, k_, w in ((-1, 'TIM A', 'Kc = 0,0059', '#7fc4ff'), (1, 'TIM B', 'Kp = 0,144', '#ffc266')):
        x = 4.35 * s; _layar_angka(x, .3, 0, [(tim, .4, 0, .42, '#ffffff'), (k_, .6, 0, -.4, w)], 4.9, 2.5, w, (0, 0, -.1 * s))
        for d in (-.5, 0, .5): silinder(.13, .12, (x + 1.9 * -s * .0 + 1.5 * d, -.32 + .15 * d * s, .16), mat('tombol alat', '#5b6577', .4), rot=(pi / 2, 0, 0))
    # tim A: berkas cahaya menembus tabung. tim B: pipa ke tabung
    lp = mat('rumah lampu', '#4a5366', .4, lapis=.4); antara((-1.75, 0, 3.0), (-1.1, 0, 3.0), .3, lp); antara((1.1, 0, 3.0), (1.5, 0, 3.0), .3, lp); o = antara((-1.1, 0, 3.0), (1.1, 0, 3.0), .13, nyala_bahan('berkas', '#ffe9a0', 2.2, .75), .13); o.visible_shadow = False
    pipa([(-1.75, .1, 3.0), (-2.3, .5, 3.3), (-2.9, .5, 3.0), (-3.1, .45, 2.45)], .06, _karet()); pipa([(0, 0, 5.5), (.1, 0, 6.1), (1.2, .1, 6.2), (2.9, .3, 5.2), (3.5, .35, 3.6), (3.6, .35, 2.45)], .07, _karet('#a33b2c'))
    lampu((-6, -8, 9), 950, 4, '#fff0da', (0, 0, 2)); lampu((8, -5, 7), 360, 4, '#e6efff', (1, 0, 2)); kamera((0, -17.2, 4.9), (0, .3, 2.95), 43); return dict(terang=.05)
def k11e_ban():
    """Ban mobil yang sedang diukur tekanannya dengan manometer genggam."""
    from adegan_f11_termodinamika import _manometer
    langit([(-1, '#8f8a80'), (0, '#eaf2f8'), (1, '#8fc4ee')], .8); kt = mat('karet ban', '#25272d', .75, benjol=.12, frek=40, jarak=.006); vl = _baja('#c9cfd9', .22); R = 3.0; cx, cz = 0, R
    bubut([(1.78, -.62), (1.9, -.8), (2.4, -.92), (2.78, -.84), (2.94, -.66), (R, -.4), (R, .4), (2.94, .66), (2.78, .84), (2.4, .92), (1.9, .8), (1.78, .62), (1.78, -.62)], kt, (cx, 0, cz), rot=(pi / 2, 0, 0), seg=160, sudut=30)
    with Kumpul() as g:
        for i in range(72): q = 2 * pi * i / 72; [kubus((.17, .34, .1), (cx + (R + .01) * cos(q + d * .035), d * .56, cz + (R + .01) * sin(q + d * .035)), kt, .02, (0, -q + pi / 2, 0)) for d in (-1, 1)]
    bubut([(1.2, .1), (1.62, -.1), (1.72, -.56), (1.84, -.72), (1.92, -.66), (1.8, -.4), (1.78, .6), (1.2, .5)], vl, (cx, 0, cz), rot=(pi / 2, 0, 0), seg=120); silinder(1.75, .1, (cx, .55, cz), mat('dalam velg', '#2b2f38', .6), rot=(pi / 2, 0, 0))
    for i in range(5): q = 2 * pi * i / 5 + pi / 2; kapsul((cx + .35 * cos(q), -.42, cz + .35 * sin(q)), (cx + 1.68 * cos(q), -.52, cz + 1.68 * sin(q)), .3, vl, .2)
    silinder(.55, .3, (cx, -.56, cz), vl, .06, (pi / 2, 0, 0)); silinder(.3, .08, (cx, -.75, cz), _cat('#1f4fae'), .02, (pi / 2, 0, 0)); [silinder(.07, .1, (cx + .42 * cos(q), -.74, cz + .42 * sin(q)), _baja('#6d7585'), rot=(pi / 2, 0, 0)) for q in [2 * pi * i / 5 + .9 for i in range(5)]]
    lengk = [(3.5 * cos(q), cz + 3.5 * sin(q)) for q in [rad(-28) + rad(236) * i / 60 for i in range(61)]]; bd = _cat('#c8322f', .22); lempeng([(12, 1.35)] + [(12, 9)] + [(-12, 9), (-12, 1.35)] + lengk[::-1], .5, bd, (0, .2, 0), (pi / 2, 0, 0), tumpul=.05); bubut([(3.48, -.75), (3.72, -.8), (3.72, -.3), (3.48, -.3)], bd, (cx, .1, cz), rad(-28), rad(208), 120, (pi / 2, 0, 0)); kubus((26, 2.4, 9), (0, 2.6, 5.4), mat('kolong', '#14161c', .9), 0)
    lembar(lambda u, v: (-30 + 60 * u, -14 + 26 * v, .0), 1, 1, mat('aspal', '#5a5c60', .95, benjol=.6, frek=30, jarak=.02, ragam=.4, gelap='#45474c', frek2=2))
    q = rad(-52); vx, vz = cx + 1.66 * cos(q), cz + 1.66 * sin(q); antara((vx, -.55, vz), (vx - .1, -.95, vz + .12), .06, _baja('#d9b25a', .3)); mx, my, mz = 4.35, -2.3, 1.35; _manometer(mx, my, mz, 1.18, True, .82, 32); kubus((.5, .5, .5), (mx - .05, my + .1, mz - 1.4), _karet(), .1)
    pipa([(vx - .1, -.95, vz + .12), (vx - .1, -1.7, vz + .05), (vx + .8, -2.5, vz - .55), (mx - 1.4, my - .1, .2), (mx - .5, my, .06), (mx, my + .1, .1)], .075, _karet()); lampu((-6, -9, 9), 1100, 4, '#fff3e0', (0, 0, 2.5)); lampu((8, -7, 5), 350, 4, '#e6efff', (2, 0, 2)); kamera((1.2, -13.9, 3.5), (1.25, 0, 2.6), 44); return dict(terang=.08)

# ---------- pelajaran 9: kabut cokelat dan konverter katalitik ----------
def _kabut(nama, w, pekat, kuat=.62):
    """Kabut tipis di selembar bidang: pekat di bawah, habis di tepi atasnya."""
    m = bpy.data.materials.new(nama); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); out = n.new('ShaderNodeOutputMaterial'); k = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Generated'], x.inputs[0])
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs['From Min'].default_value = .12; r.inputs['From Max'].default_value = 1; r.inputs['To Min'].default_value = pekat; r.inputs['To Max'].default_value = 0; l.new(x.outputs['Z'], r.inputs['Value'])
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); e.inputs[1].default_value = kuat; c = n.new('ShaderNodeMixShader'); l.new(r.outputs['Result'], c.inputs[0]); l.new(n.new('ShaderNodeBsdfTransparent').outputs[0], c.inputs[1]); l.new(e.outputs[0], c.inputs[2]); l.new(c.outputs[0], out.inputs[0]); return m
def k11e_kabut():
    """Kota yang tertutup kabut cokelat, dengan jalan yang macet di depannya."""
    from adegan_gerak import mobil
    a = random.Random(21); langit([(-1, '#7d5a36'), (0, '#b98548'), (.08, '#c99a62'), (.2, '#d6bd98'), (.36, '#b9cbd6'), (1, '#5f97c9')], .85); C = ['#8b94a3', '#a39a8c', '#77808f', '#b0a89b', '#6d7788', '#9aa7b3']
    for lapis_, (y, n, t0, t1) in enumerate([(9, 13, 1.7, 3.6), (17, 15, 2.6, 5.4), (27, 17, 3.6, 8.2), (40, 19, 4.6, 11.5)]):
        for i in range(n):
            l = a.uniform(1.7, 3.1) * (1 + .22 * lapis_); t = a.uniform(t0, t1); x = (i - (n - 1) / 2) * (3.1 + .9 * lapis_) + a.uniform(-.6, .6); w = a.choice(C); kubus((l, 2.4, t), (x, y + a.uniform(-1, 1), t / 2), mat('menara ' + w, w, .7), .03); j = mat('jendela menara', '#d9ecf5', .15, lapis=.7) if i % 3 else mat('jendela menara 2', '#50606f', .15, lapis=.7)
            for k in range(int(t / .62) - 1): kubus((l * .84, .06, .26), (x, y - 2.24, .8 + .62 * k), j, 0)
            if a.random() < .3: antara((x, y, t), (x, y, t + a.uniform(.8, 2)), .05, _baja('#6d7585'))
        o = lembar(lambda u, v, y=y: (-60 + 120 * u, y - 3.4, -.5 + (6 + 3.2 * lapis_) * v), 1, 1, _kabut(f'kabut {lapis_}', '#c08a4e', (.34, .5, .62, .74)[lapis_])); o.visible_shadow = False
    kubus((120, 5.4, .1), (0, .6, -.05), mat('aspal kota', '#4d525d', .95, benjol=.2, frek=20), 0); [kubus((1.5, .12, .02), (-21 + 3 * i, .7, .01), mat('marka', '#f4f4f0', .8), 0) for i in range(15)]; kubus((120, 1.4, .3), (0, 4.1, .05), mat('trotoar kota', '#b9b1a4', .9), .03); kubus((120, 5, .1), (0, -4.6, -.06), mat('trotoar depan', '#a79f92', .9, benjol=.2, frek=10), 0)
    W = ['#c8322f', '#e9edf2', '#2f6fd6', '#30343f', '#f0b429', '#8a94a6', '#2f8f5b']
    for i in range(6):
        with Kumpul() as g: mobil(0, 0, W[i % 7], 1)
        induk(g.isi, (-10.6 + 4.35 * i, -.6, 0)); [setattr(o, 'visible_shadow', False) for o in kepulan(-10.6 + 4.35 * i - 2.0, -.75, .38, .5, .1, '#a98a66', 5, (-1.1, 0), .4, i + 2)]
    for i in range(6):
        with Kumpul() as g: mobil(0, 0, W[(i + 3) % 7], 1)
        induk(g.isi, (-9.0 + 4.6 * i, 2.2, 0))
    for x in (-8.6, 0.2, 9.2): antara((x, 3.8, 0), (x, 3.8, 4.4), .06, _baja('#5b6474')); antara((x, 3.8, 4.4), (x, 2.4, 4.6), .05, _baja('#5b6474')); kubus((.26, .8, .1), (x, 2.2, 4.58), _baja('#5b6474'), .04)
    matahari((.5, .7, -.8), 2.4, '#ffe2b8', 4); lampu((-6, -12, 9), 700, 7, '#fff0dc', (0, 0, 2)); kamera((0, -17.5, 4.4), (0, 6, 3.5), 40); return dict(terang=0)
def _sarang(x, y, z, r=1.5, h=2.6, putar=0):
    """Bata sarang lebah konverter katalitik; muka berlubangnya menghadap -y."""
    k, d = mat('keramik konverter', '#cfc4ae', .8, benjol=.15, frek=40, jarak=.006), mat('lubang konverter', '#3a332b', .95); s = .118; u = .044; v, f = [], []
    with Kumpul() as g:
        silinder(r, h, (0, h, 0), k, .03, (pi / 2, 0, 0), 96); n = int(r / s) + 1
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                cx, cz = i * s, j * s
                if cx * cx + cz * cz < (r - .1) ** 2: b = len(v); v += [(cx - u, -.004, cz - u), (cx + u, -.004, cz - u), (cx + u, -.004, cz + u), (cx - u, -.004, cz + u)]; f.append((b, b + 1, b + 2, b + 3))
        jala('lubang', v, f, d, halus=False)
    return induk(g.isi, (x, y, z), (0, 0, putar))
def k11e_konverter():
    """Konverter katalitik knalpot, dan di sampingnya bata sarang lebah yang ada di dalamnya."""
    langit([(-1, '#8d9096'), (0, '#eef3f8'), (1, '#ffffff')], .6); kubus((40, 16, .4), (0, 3, -.2), mat('meja bengkel', '#5d6675', .5, lapis=.2, ragam=.3, gelap='#4a5260', frek=1.5), .05); kubus((40, .4, 24), (0, 9, 5), mat('dinding bengkel', '#c9d2dc', .95), 0)
    pp = mat('papan alat', '#a97a4c', .8); kubus((15, .2, 6.4), (0, 8.6, 5.2), pp, .05); kr = _baja('#aab2c0', .3); mr = _cat('#c8322f')
    for i, t in enumerate((2.0, 2.5, 3.0, 2.2, 2.7)): x = -5.8 + 1.3 * i; antara((x, 8.35, 6.9), (x, 8.35, 6.9 - t * .5), .13, mr); antara((x, 8.35, 6.9 - t * .5), (x, 8.35, 6.9 - t), .06, kr)
    for i in range(5): r = .34 + .07 * i; x = 1.6 + 1.25 * i; bubut([(r * .62, -.08), (r, -.08), (r, .08), (r * .62, .08)], kr, (x, 8.35, 7.0), rot=(pi / 2, 0, 0), seg=6, sudut=20); antara((x, 8.35, 7.0 - r * .9), (x, 8.35, 5.0), .11, kr)
    b, p = _baja('#b9bfca', .28), _baja('#8e95a3', .36); x0, z0 = -2.0, 1.45
    with Kumpul() as g:
        bubut([(0, -4.4), (.5, -4.4), (.5, -3.2), (.56, -3.1), (1.28, -2.0), (1.36, -1.9), (1.36, -1.7), (1.3, -1.64), (1.3, 1.64), (1.36, 1.7), (1.36, 1.9), (1.28, 2.0), (.56, 3.1), (.5, 3.2), (.5, 4.4), (0, 4.4)], b, rot=(0, pi / 2, 0), seg=120, sudut=30)
        for x in (-4.25, 4.25): bubut([(.5, -.12), (.86, -.12), (.86, .12), (.5, .12)], p, (x, 0, 0), rot=(0, pi / 2, 0), seg=60); [silinder(.09, .34, (x, .68 * cos(q), .68 * sin(q)), kr, rot=(0, pi / 2, 0), seg=6) for q in (.5, 2.6, 4.7)]
        for x in (-1.0, 0, 1.0): bubut([(1.3, -.09), (1.37, -.05), (1.37, .05), (1.3, .09)], p, (x, 0, 0), rot=(0, pi / 2, 0), seg=120)
    o = induk(g.isi, (x0, 1.5, z0), (0, 0, .22)); [kubus((.5, 1.7, .5), (x0 + d * 1.1, 1.5 + d * .24, .2), kayu('ganjal', '#c79a67', '#94683d', 1.4, 'Y'), .05) for d in (-1, 1)]
    _sarang(3.55, -1.1, 1.5, 1.5, 2.4, -.32)
    lampu((-6, -8, 9), 1000, 4, '#fff3e2', (0, 0, 1.5)); lampu((8, -6, 6), 420, 4, '#e6efff', (2, 0, 1.5)); kamera((.4, -13.8, 4.8), (.45, .6, 1.95), 43); return dict(terang=.05)

# ---------- pelajaran 10: dua tangki yang terhubung, dan model ginjal ----------
def _tangki(x, y, isi, R=1.55, T=4.7):
    """Tangki kaca bulat berisi air setinggi `isi`, dengan pinggiran baja dan garis ukur."""
    b = _baja('#9aa3b2', .3); bubut([(R - .08, .12), (R, .12), (R, T), (R - .08, T)], kaca_jernih('kaca tangki', '#9cc0ce', .6, .02, 2.4), (x, y, 0), seg=120); bubut([(0, 0), (R + .14, 0), (R + .14, .16), (0, .16)], b, (x, y, 0), seg=120); bubut([(R - .1, T - .06), (R + .06, T - .06), (R + .06, T + .1), (R - .1, T + .1)], b, (x, y, 0), seg=120)
    bubut([(0, .17), (R - .1, .17), (R - .1, isi), (0, isi)], cairan('air tangki', '#2f8fdc', .72), (x, y, 0), seg=120, sudut=30); bubut([(0, 0), (R - .1, 0), (R - .1, .03), (0, .03)], mat('muka air tangki', '#9fd4f6', .08, lapis=1, alfa=.75), (x, y, isi), seg=120)
    t = mat('garis ukur', '#ffffff', .6, pijar=.2)
    for i in range(1, 9): q = rad(-90 + 26); l = .34 if i % 2 == 0 else .2; bubut([(R + .004, 0), (R + .012, 0), (R + .012, .035), (R + .004, .035)], t, (x, y, .16 + .5 * i), q, q + l, 12)
def k11e_tangki():
    """Dua tangki kaca yang terhubung pipa di dasarnya. Air di tangki kiri jauh lebih tinggi, dan krannya sedang dibuka."""
    langit([(-1, '#8aa77a'), (0, '#e4f1f7'), (.3, '#a9d5f2'), (1, '#4f9fe0')], .85); lembar(lambda u, v: (-40 + 80 * u, -10 + 60 * v, -1.0 + .5 * noise.noise(Vector((u * 9, v * 7, 2))) * min(1, max(0, v * 3 - .7))), 80, 60, mat('rumput tangki', '#7db653', .95, ragam=.5, gelap='#5d9440', frek=2.5, frek2=1.2, benjol=.4, jarak=.05))
    a = random.Random(5)
    for x, y, s in ((-11, 16, 1.5), (-6.5, 21, 1.8), (8.5, 17, 1.6), (13, 22, 1.9), (3, 26, 1.8), (-16, 23, 1.9)): pohon(x, y, -1.0, s)
    kubus((13.4, 4.6, .3), (0, .2, -.15), kayu('dek tangki', '#c79a67', '#8e6038', 1.3, 'X', .55, .15), .05); [kubus((13.3, .05, .32), (0, -2.0 + .75 * i, -.14), mat('sela dek', '#6b4526', .9), 0) for i in range(7)]; [kubus((.4, .4, 1.2), (x, y, -.8), kayu('kaki dek', '#b0804e', '#7a5130', 1.3, 'Z'), .04) for x in (-6, 6) for y in (-1.6, 2)]
    _tangki(-3.1, .2, 4.1); _tangki(3.1, .2, 1.45); b, br = _baja('#9aa3b2', .3), _baja('#d0a546', .3)
    antara((-1.6, .2, .62), (1.6, .2, .62), .3, b); [bubut([(.3, -.1), (.46, -.1), (.46, .1), (.3, .1)], b, (x, .2, .62), rot=(0, pi / 2, 0), seg=48) for x in (-1.42, -.62, .62, 1.42)]; kubus((1.0, .82, .82), (0, .2, .62), br, .14); antara((0, .2, 1.0), (0, .2, 1.55), .1, br); m = _cat('#d2342c', .25)
    kubus((1.5, .26, .16), (0, .2, 1.6), m, .07); p = pijar('panah aliran', '#ffffff', .9); lempeng([(-.34, -.05), (.1, -.05), (.1, -.14), (.36, 0), (.1, .14), (.1, .05), (-.34, .05)], .02, p, (0, -.225, .62), (pi / 2, 0, 0), tumpul=.004)
    matahari((.4, .6, -1), 3.2, '#fff3dc', 3); lampu((-7, -9, 8), 500, 6, '#ffffff', (0, 0, 2)); kamera((0, -15.4, 3.9), (0, .2, 2.2), 43); return dict(terang=.02)
def k11e_ginjal():
    """Model ginjal di atas penyangga, segelas air, dan dua batu ginjal kecil di cawan kaca."""
    langit([(-1, '#c4b6a4'), (0, '#fff6ea'), (1, '#eaf2ff')], .6); kubus((60, 16, .4), (0, 3, -.2), kayu('meja klinik', '#d9b283', '#ae7f4e', 1.0, 'X', .42, .3), .05); kubus((60, .4, 24), (0, 9, 5), mat('dinding klinik', '#cfe3e6', .95), 0); a = random.Random(4)
    g1 = mat('ginjal', '#a93a34', .38, lapis=.5, sss=.12, benjol=.12, frek=5, jarak=.02, ragam=.3, gelap='#8a2a28', frek2=1.1); km, md, bi = mat('ureter', '#eec86a', .4, lapis=.4, sss=.1), mat('arteri', '#d8332b', .35, lapis=.5), mat('vena', '#3b62c4', .35, lapis=.5)
    x0, z0 = -2.5, 3.0; R = [(x0 - .15 + 1.02 * cos(rad(q)) * -1, .3, z0 + 1.5 * sin(rad(q))) for q in range(-78, 79, 13)]; lebur([(R[i], R[i + 1], .93 - .1 * abs(i - 5.5) / 5.5, .93 - .1 * abs(i - 4.5) / 5.5) for i in range(len(R) - 1)], g1, .06, 14)
    pipa([(x0 - .5, .3, z0 - .05), (x0 + .6, .25, z0 - .2), (x0 + 1.12, .2, z0 - .9), (x0 + 1.12, .2, z0 - 1.7), (x0 + 1.3, .2, z0 - 2.4)], .2, km); pipa([(x0 - .5, .3, z0 + .28), (x0 + .7, .2, z0 + .4), (x0 + 1.9, .2, z0 + .5)], .15, md); pipa([(x0 - .5, .3, z0 + .02), (x0 + .8, .1, z0 + .06), (x0 + 1.9, .1, z0 + .08)], .19, bi)
    bs = _baja('#8d96a6', .3); silinder(1.25, .22, (x0 - .5, .3, 0), kayu('alas model', '#8a5a36', '#5d3a20', 1.6, 'X'), .06); antara((x0 - .75, .3, .2), (x0 - .75, .3, 1.2), .09, bs)
    gx, gy = 1.75, .2; k = kaca_jernih('kaca gelas', '#9cc0ce', .7, .02, 2.2); bubut([(0, .05), (.82, .05), (.88, .14), (1.06, 3.1), (.99, 3.1), (.82, .24), (0, .24)], k, (gx, gy, 0), seg=96); bubut([(0, .25), (.815, .25), (.945, 2.55), (0, 2.55)], cairan('air minum', '#8fcaf0', .45), (gx, gy, 0), seg=96, sudut=30)
    cx, cy = 4.3, -.9; bubut([(0, .04), (1.0, .04), (1.08, .1), (1.12, .42), (1.05, .42), (1.0, .14), (0, .14)], k, (cx, cy, 0), seg=96); bt = mat('batu ginjal', '#b98d4f', .7, benjol=.9, frek=6, jarak=.09, ragam=.6, gelap='#7d5527', frek2=3)
    for bx, by, r in ((-.32, -.05, .36), (.4, .12, .27)):
        with Kumpul() as h:
            bola(r, (0, 0, 0), bt, (1.1, .9, .8), 40, goyang=.3, frek=3)
            for _ in range(46): q, f = a.uniform(0, 6.28), a.uniform(-.7, 1.4); d = Vector((cos(q) * cos(f), sin(q) * cos(f), sin(f) * .8)); antara(tuple(d * r * .8), tuple(d * r * a.uniform(1.12, 1.38)), r * .17, bt, r * .03, 6)
        induk(h.isi, (cx + bx, cy + by, .14 + r * .82))
    _tanaman(6.3, 3.6, 1.05, '#e8e3d8', 3); lampu((-6, -8, 9), 1000, 4, '#fff0da', (-1, 0, 1.5)); lampu((8, -5, 7), 380, 4, '#e6efff', (2, 0, 1.5)); kamera((.5, -14.2, 4.6), (.45, .2, 2.15), 45); return dict(terang=.05)

# ---------- pelajaran 11: darah palsu, dan ayam yang kepanasan ----------
def _botol_tetes(x, y, tulisan, isi, w_label, s=1, putar=0):
    """Botol pereaksi bertutup karet dengan label; isinya terlihat."""
    k = kaca_jernih('kaca botol tetes', '#9cc0ce', .7, .02, 2.2)
    with Kumpul() as g:
        bubut([(0, .04), (.72, .04), (.8, .12), (.8, 1.7), (.62, 2.0), (.34, 2.14), (.34, 2.5), (.27, 2.5), (.27, 2.1), (.56, 1.92), (.73, 1.66), (.73, .16), (0, .16)], k, seg=96); bubut([(0, .17), (.72, .17), (.72, 1.42), (0, 1.42)], cairan('isi ' + tulisan, isi, .8), seg=96, sudut=30)
        kr = _karet('#2a2d35'); bubut([(0, 2.46), (.4, 2.46), (.4, 2.74), (.2, 2.78), (.24, 3.0), (.22, 3.34), (0, 3.44)], kr, seg=64); bubut([(.81, .42), (.822, .42), (.822, 1.3), (.81, 1.3)], mat('label ' + tulisan, w_label, .6), a0=rad(-90 - 62), a1=rad(-90 + 62), seg=48)
        t = mat('huruf label tetes', '#1f2937', .6)
        with Kumpul() as h: _tulis(tulisan, .42, (0, -.835, .84), t)
    return induk(g.isi, (x, y, 0), (0, 0, putar), s)
def k11e_darah_palsu():
    """Papan pengambilan gambar film, gelas berisi larutan merah darah, dan dua botol pereaksinya."""
    langit([(-1, '#2a2f3d'), (0, '#c9b8a2'), (1, '#e8eefc')], .4); kubus((60, 16, .4), (0, 3, -.2), kayu('meja film', '#8d5f3a', '#5a3820', 1.0, 'X', .4, .35), .05); kubus((60, .4, 24), (0, 9, 5), mat('dinding studio film', '#39415a', .95), 0); a = random.Random(3)
    for i, (x, w) in enumerate([(-9, '#ff9d5c'), (-4.4, '#5cc8ff'), (.6, '#ffd36b'), (5.2, '#ff7fa8'), (9.6, '#7fe0b0')]): bola(.85 + .2 * (i % 2), (x, 8.2, 4.6 + 1.2 * (i % 2)), nyala_bahan(f'lampu kabur {i}', w, 1.5, .5, 1.2), (1, .1, 1), 32).visible_shadow = False
    ht, pt = mat('papan film', '#20242e', .45, lapis=.3), mat('garis film', '#f5f3ec', .55)
    with Kumpul() as g:
        kubus((4.6, .22, 3.0), (0, 0, 1.5), ht, .05); kubus((4.6, .26, .5), (0, 0, 3.3), ht, .04)
        with Kumpul() as h: kubus((4.6, .26, .5), (2.3, 0, .25), ht, .04); [lempeng([(-.26, -.25), (.1, -.25), (.36, .25), (0, .25)], .02, pt, (.42 + .84 * i, -.14, .25), (pi / 2, 0, 0), tumpul=.002) for i in range(5)]
        induk(h.isi, (-2.3, 0, 3.58), (0, -.3, 0)); [lempeng([(-.26, .25), (.1, .25), (.36, -.25), (0, -.25)], .02, pt, (-1.88 + .84 * i, -.14, 3.3), (pi / 2, 0, 0), tumpul=.002) for i in range(5)]
        for z in (2.2, 1.0): kubus((4.3, .02, .035), (0, -.115, z), pt, 0)
        kubus((.035, .02, .95), (0, -.115, .5), pt, 0); _tulis('ADEGAN 3', .5, (0, -.13, 2.56), pt); _tulis('DARAH PALSU', .5, (0, -.13, 1.6), mat('huruf merah film', '#ff6b5e', .5, pijar=.3)); _tulis('KAMERA 1', .3, (-1.08, -.13, .52), pt); _tulis('ULANG 2', .3, (1.1, -.13, .52), pt)
    induk(g.isi, (-3.3, 1.5, 0), (-.1, 0, .12), 1.02)
    x, y = 1.15, -.1; k = kaca_jernih('kaca gelas kimia', '#9cc0ce', .75, .02, 2.2); bubut([(0, .04), (1.18, .04), (1.28, .14), (1.28, 2.86), (1.4, 3.0), (1.33, 3.02), (1.2, 2.88), (1.2, .18), (0, .16)], k, (x, y, 0), seg=120); bubut([(0, .17), (1.19, .17), (1.19, 1.95), (0, 1.95)], mat('darah palsu', '#9c0f18', .12, lapis=.9, sss=.1), (x, y, 0), seg=120, sudut=30)
    t = mat('garis gelas kimia', '#f7fafc', .6, pijar=.15); [bubut([(1.284, 0), (1.292, 0), (1.292, .04), (1.284, .04)], t, (x, y, .55 + .42 * i), rad(-90 + 24), rad(-90 + 24 + (24 if i % 2 else 14)), 12) for i in range(5)]; antara((x - .5, y + .1, .4), (x + 1.0, y + .2, 4.2), .07, kaca_jernih('kaca batang', '#8fb6c6', .8, .02, 1.8))
    _botol_tetes(3.75, .5, 'Fe³⁺', '#dd9a2c', '#fff7e4', 1.0, -.16); _botol_tetes(5.55, -.35, 'SCN⁻', '#e8f0f2', '#eaf6ff', 1.0, -.26); m = mat('tetes darah palsu', '#a10f1a', .1, lapis=1); [bola(r, (px, py, .015), m, (1.2, 1, .22), 24) for px, py, r in ((2.75, -1.5, .2), (3.15, -1.75, .1), (2.4, -1.85, .07), (-.55, -1.2, .12))]
    lampu((-6, -8, 9), 1000, 4, '#fff0da', (-1, 0, 1.5)); lampu((8, -5, 7), 420, 4, '#dfe9ff', (2, 0, 1.5)); lampu((0, 7, 8), 300, 5, '#ffd9a8', (0, 1, 1)); kamera((.6, -15.2, 4.9), (.75, .3, 1.95), 45); return dict(terang=.05)
def k11e_ayam():
    """Ayam petelur yang megap-megap di siang yang panas, dengan sarang berisi telur di sampingnya."""
    from fauna import hewan
    from adegan_f11_dinamika_momentum import _telur
    a = random.Random(9); langit([(-1, '#b99a62'), (0, '#fdf0cf'), (.3, '#bfe0f0'), (1, '#5aa7e0')], .85); lembar(lambda u, v: (-30 + 60 * u, -8 + 40 * v, .16 * noise.noise(Vector((u * 14, v * 10, 3))) - .05), 90, 70, mat('tanah kandang', '#c79f68', .95, ragam=.5, gelap='#a67f4c', frek=3, frek2=1.6, benjol=.5, jarak=.04))
    ky = kayu('pagar kandang', '#b98852', '#7d5631', 1.2, 'X', .7, .05)
    for i in range(10): kubus((.34, .22, 3.2), (-13.5 + 3 * i, 9, 1.5), kayu('tiang pagar', '#b0804e', '#7a5130', 1.3, 'Z', .7, .05), .04)
    for z in (1.1, 2.4): kubus((34, .14, .34), (0, 8.8, z), ky, .04)
    for x, y, s in ((-9, 17, 1.4), (-2.5, 20, 1.6), (6.5, 17.5, 1.5), (12, 21, 1.7)): pohon(x, y, -.2, s)
    hewan('ayam', (-1.9, .2, 0), 1.5, 0); antara((-.15, .2, 4.0), (.36, .2, 3.6), .15, mat('paruh #efb23c', '#efb23c', .35, lapis=.5), .03, 20); bola(.09, (.02, .2, 3.93), mat('lidah ayam', '#d9566a', .4, lapis=.4), (1.7, .7, .5), 16, (0, .6, 0)); jr = [mat(f'jerami {i}', w, .9) for i, w in enumerate(('#e2be68', '#cfa548', '#f0d186'))]
    x0, y0 = 3.6, -.5
    for i in range(420): q = a.uniform(0, 6.28); r = a.gauss(1.55, .2); z = .1 + .52 * max(0, 1 - abs(r - 1.55) / .5) * a.random(); d = q + pi / 2 + a.uniform(-.5, .5); l = a.uniform(.35, .75); p = (x0 + r * cos(q), y0 + r * .8 * sin(q), z); antara((p[0] - l * cos(d), p[1] - l * sin(d), z - .05), (p[0] + l * cos(d), p[1] + l * sin(d), z + a.uniform(-.05, .14)), .024, jr[i % 3], .018, 5)
    for i in range(90): q = a.uniform(0, 6.28); r = 1.3 * a.random() ** .5; d = a.uniform(0, 3.14); antara((x0 + r * cos(q) - .3 * cos(d), y0 + .8 * r * sin(q) - .3 * sin(d), .12), (x0 + r * cos(q) + .3 * cos(d), y0 + .8 * r * sin(q) + .3 * sin(d), .15), .022, jr[i % 3], .016, 5)
    for x, y, rz in ((-.62, -.05, .5), (.1, -.42, 1.4), (.68, .06, 2.6), (.02, .42, .2)): _telur((x0 + x, y0 + y, .42), .46, (rad(82), 0, rz))
    bubut([(0, .02), (.95, .02), (1.02, .08), (1.12, .42), (1.05, .44), (.95, .14), (0, .12)], _cat('#d2453a', .4), (-5.4, -.9, 0), seg=72); bubut([(0, 0), (.99, 0), (.99, .02), (0, .02)], mat('air minum ayam', '#7fc0ea', .05, lapis=1, alfa=.85), (-5.4, -.9, .3), seg=72)
    matahari((.5, .7, -1), 3.6, '#ffe9bd', 2); lampu((-6, -9, 8), 420, 6, '#fff4e0', (0, 0, 1.5)); kamera((.2, -14.6, 4.3), (.2, .3, 1.85), 44); return dict(terang=.02)
