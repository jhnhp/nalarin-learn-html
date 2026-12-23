"""IPA Kelas 10 bab 7, Energi Terbarukan. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, lebur
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import profil, kapsul
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _dalam, _padang
from adegan_hijau import _cahaya_gambar, cincin_datar
from adegan_hayati import _gunung, _laut
from fauna import hewan

# ---------- benda yang dipakai berulang ----------
def _panel(u=(3.2, 2.0), pos=(0, 0, 0), rot=(0, 0, 0), kol=4, bar=3):
    """Panel surya; menghadap ke +z sebelum diputar."""
    with Kumpul() as g:
        kubus((u[0], u[1], .1), (0, 0, 0), mat('bingkai panel', '#c9d0da', .35, logam=.8), .02); s = mat('sel surya', '#1d3566', .12, lapis=1); w, h = (u[0] - .14) / kol, (u[1] - .14) / bar
        for i in range(kol):
            for j in range(bar): kubus((w * .94, h * .94, .03), (-u[0] / 2 + .07 + w * (i + .5), -u[1] / 2 + .07 + h * (j + .5), .06), s, .015)
        g_ = mat('garis sel', '#8fa6c9', .4, logam=.6); [kubus((.018, u[1] - .16, .005), (-u[0] / 2 + .07 + w * (i + q), 0, .079), g_, 0) for i in range(kol) for q in (.33, .67)]
    return induk(g.isi, pos, rot), g.isi
def _kincir(pos, t=9, r=4.6, putar=0, hadap=0, s=1, menara=True):
    p = mat('putih kincir', '#f3f5f7', .4, lapis=.4)
    with Kumpul() as g:
        if menara: bubut([(0, 0), (.42, 0), (.24, t), (0, t)], p, (0, 0, 0), seg=40)
        kapsul((0, -.45, t + .12), (0, .9, t + .12), .34, p, .28); bubut([(0, -.4), (.2, -.36), (.36, 0), (0, 0)], p, (0, -.8, t + .12), rot=(pi / 2, 0, 0)).rotation_euler = (-pi / 2 + pi, 0, 0)
        for i in range(3):
            q = putar + i * 2 * pi / 3; P = [(-.12, .2), (-.3, .9), (-.26, 1.6), (-.1, r * .7), (-.02, r), (.06, r), (.1, r * .7), (.18, 1.4), (.16, .7), (.1, .2)]; o = lempeng(P, .09, p, (0, -.78, t + .12), (pi / 2, 0, 0), tumpul=.03); o.rotation_euler = (pi / 2, q, 0)
    return induk(g.isi, pos, (0, 0, hadap), s)
def _awan(x, y, z, s=1, w='#ffffff', benih=1): return kepulan_datar(x, y, z, s, w, benih)
def kepulan_datar(x, y, z, s, w, benih):
    a = random.Random(benih); m = mat('awan ' + w, w, 1, sss=.3); return [bola(s * a.uniform(.5, .9), (x + s * (i - 2.5) * .62, y + a.uniform(-.2, .2) * s, z + s * (.32 * sin(i * .62) + a.uniform(-.05, .15))), m, (1.1, .8, .72), 28, goyang=.1) for i in range(6)]
def _kelapa(x, y, z=0, t=6.5, benih=1, condong=.9, buah=True):
    """Pohon kelapa: batang melengkung, pelepah menyirip."""
    a = random.Random(benih); b = mat('batang kelapa', '#a08560', .9, benjol=.5, frek=6, jarak=.06); d = mat('daun kelapa', '#4f9a3a', .6, lapis=.2, ragam=.3, gelap='#3a7a2c'); T = [(x + condong * (u / 8) ** 1.8, y, z + t * u / 8) for u in range(9)]; pipa(T, .24, b, ujung=lambda q: 1.35 - .6 * q); px, py, pz = T[-1]
    for i in range(17):
        q = i * 2.39996; n = 1.0 - 1.15 * i / 17; L = a.uniform(2.6, 3.1); P = [(px + cos(q) * L * u, py + sin(q) * L * u, pz + L * (n * u - .85 * u * u)) for u in [j / 9 for j in range(10)]]; pipa(P, .045, d, ujung=lambda w: 1.2 - w)
        for j in range(1, 10):
            p = Vector(P[j]); r = Vector((-sin(q), cos(q), 0)); c = Vector((cos(q), sin(q), 0))
            for s_ in (-1, 1): l = 1.1 * (1 - .45 * j / 9); jala('anak daun kelapa', [p - c * .2, p + c * .2, p + r * s_ * l + c * .3 * l + Vector((0, 0, -.42 * l))], [(0, 1, 2)], d, halus=False)
    if buah: [bola(.3, (px + .38 * cos(q), py + .38 * sin(q), pz - .28), mat('buah kelapa', '#7d9a3f', .5, lapis=.3), (1, 1, 1.15), 24) for q in (-2.6, -1.4, -.3)]
    return px, py, pz
def _tiang_listrik(x, y, t=6):
    b = mat('tiang listrik', '#8d95a3', .5, logam=.5); antara((x, y, 0), (x, y, t), .12, b, .08); kubus((2.0, .14, .14), (x, y, t - .5), b, .02); [silinder(.09, .3, (x + u, y, t - .42), mat('isolator', '#e8e4da', .3, lapis=.7), .03) for u in (-.85, 0, .85)]

# ---------- pembuka ----------
def s10e_tambang():
    """Tambang batu bara bertingkat dengan ekskavator dan truk, PLTU di kejauhan."""
    t = mat('tanah tambang', '#a5784c', .95, ragam=.55, frek=.7, benjol=.5, gelap='#7d5836'); h = mat('batu bara', '#24242a', .55, ragam=.4, frek=2, benjol=.8, lapis=.2, gelap='#101014'); kubus((90, 60, .4), (0, 20, -.2), t, .1)
    for i in range(5): kubus((60, 10, 1.25), (0, 12.5 + 2.6 * i, .5 + 1.2 * i), h if i in (0, 1) else t, .12)
    a = random.Random(3); [bola(a.uniform(.15, .5), (a.uniform(-11, 11), a.uniform(3.5, 7), .1), h, (1.1, .9, .7), 14, (0, 0, a.uniform(0, 3)), .3) for _ in range(90)]
    k = mat('kuning alat berat', '#f2b01e', .4, lapis=.5); g = mat('besi gelap', '#2c2f37', .6, logam=.3); c = mat('kaca kabin', '#26384f', .1, lapis=1)
    with Kumpul() as e:   # ekskavator
        for s_ in (-1, 1): kubus((3.4, .62, .8), (0, s_ * 1.05, .42), g, .3)
        kubus((2.7, 2.1, 1.0), (-.15, 0, 1.45), k, .15); kubus((1.05, .95, 1.25), (.55, -.6, 2.35), k, .12); kubus((.9, .98, .8), (.62, -.6, 2.45), c, .08); kubus((1.0, 2.0, .9), (-1.2, 0, 1.6), g, .15); [antara(p, q, r, k, .16) for p, q, r in (((.9, .35, 1.7), (3.1, .35, 3.9), .27), ((3.1, .35, 3.9), (4.7, .35, 2.3), .2))]; antara((1.3, .35, 1.9), (2.5, .35, 3.0), .09, mat('hidraulik', '#c9ced6', .2, logam=1)); lebur([((4.55, -.2, 1.95), (4.55, .9, 1.95), .5, .5)], g, .06)
    induk(e.isi, (-5.2, 1.2, .0), (0, 0, .35), 1.05)
    with Kumpul() as u:   # truk tambang
        kubus((4.4, 2.3, .5), (0, 0, 1.25), g, .1); profil([(-2.6, 1.5), (1.2, 1.5), (1.9, 3.1), (-2.9, 2.9)], 2.7, k, 0, .1); kubus((1.3, 2.2, 1.5), (1.75, 0, 1.9), k, .15); kubus((.4, 1.9, .7), (2.32, 0, 2.2), c, .06); [silinder(.85, .6, (x, y, .85), g, .18, (pi / 2, 0, 0)) for x in (-1.5, 1.6) for y in (-.85, 1.5)]; [silinder(.4, .62, (x, y, .85), k, .05, (pi / 2, 0, 0)) for x in (-1.5, 1.6) for y in (-.87, 1.48)]; [bola(a.uniform(.3, .6), (a.uniform(-2.2, 1.3), a.uniform(-.9, .9), 3.0), h, (1.1, 1, .7), 16, goyang=.3) for _ in range(26)]
    induk(u.isi, (4.6, .2, 0), (0, 0, pi - .25), 1.05)
    for x in (9, 13.5): bubut([(0, 0), (1.05, 0), (.7, 9), (.8, 9), (.8, 9.4), (.55, 9.4), (.55, 9)], mat('cerobong pltu', '#d9d4c8', .85), (x, 27, 6)); cincin_datar(x, 27, 14, .76, mat('merah cerobong', '#c9402f', .7), .14); kepulan(x, 27, 15.6, 5, 1.1, '#9a9ca2', 9, (.8, 0), .5, int(x))
    kubus((9, 5, 4), (4, 28, 8), mat('gedung pltu', '#b8bcc4', .8), .1); _siang((.5, .5, -.7), 3, .75); kamera((0, -21.5, 9.2), (0, 4.0, 4.0), 36); return dict(terang=.05)
def s10e_pantai():
    """Pohon kelapa di pantai, satu buahnya sedang jatuh."""
    _laut('#48a5cf', 9, -.35); kubus((70, 22, .8), (0, 0, -.4), mat('pasir', '#ecd6a4', .95, ragam=.25, gelap='#d9bd84', frek=1, benjol=.25, frek2=.6), .4); px, py, pz = _kelapa(-3.4, 1.0, 0, 7.2, 2, 1.5); _kelapa(5.4, 3.4, 0, 6.2, 5, -1.1); m = mat('buah jatuh', '#8a6238', .6, benjol=.3, frek=10); bola(.42, (px + .75, py - .5, 3.6), m, (1, 1, 1.15), 32)
    for i in range(4): bola(.4, (px + .75, py - .5, 4.5 + .62 * i ** .9), mat('bayang jatuh' + str(i), '#8a6238', .8, alfa=(.34, .24, .16, .1)[i]), (1, 1, 1.15), 24)
    [bola(.38, (x, y, .3), m, (1, 1, 1.1), 24) for x, y in ((-.5, .2), (.45, .7))]; a = random.Random(4); [bola(a.uniform(.06, .16), (a.uniform(-9, 9), a.uniform(-4, 4), .02), mat('kerang', '#f7efe0', .5), (1, .8, .5), 12) for _ in range(30)]
    [_awan(x, 60, z, s, benih=i) for i, (x, z, s) in enumerate(((-22, 17, 3.2), (12, 20, 3.8), (30, 14, 2.8)))]; _siang((.45, .55, -.7), 3.2, .85); kamera((.4, -15.2, 3.4), (.3, 0, 3.7), 36); return dict(terang=.05)
def s10e_senter():
    """Senter menyala di meja gelap, dua baterai di sampingnya."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja gelap', '#6d4a30', '#452d1d', .5, 'X', .45, .3), .05); layar('#2b3550', 40, 9, 20, 3, -.2, mat('dinding malam', '#33405f', .95)); k = mat('badan senter', '#c9402f', .35, lapis=.7); b = mat('karet senter', '#22252d', .7); p = mat('logam senter', '#c9ced6', .2, logam=1)
    with Kumpul() as g:
        bubut([(0, 0), (.62, 0), (.66, .06), (.66, 3.4), (.7, 3.5), (1.05, 4.3), (1.05, 4.9), (.96, 4.9), (.9, 4.4), (0, 4.0)], k, (0, 0, 0), seg=64); [bubut([(.66, z), (.7, z + .03), (.7, z + .17), (.66, z + .2)], b, (0, 0, 0), seg=64, tutup=False) for z in (.5, .85, 1.2, 1.55, 1.9)]; silinder(.95, .05, (0, 0, 4.72), pijar('kaca senter', '#fff1c4', 9), .01); bubut([(1.05, 4.75), (1.1, 4.8), (1.1, 4.95), (.98, 4.95)], p, (0, 0, 0), seg=64, tutup=False); kubus((.5, .2, .8), (0, -.68, 2.7), b, .08)
    induk(g.isi, (-5.2, .2, .72), (0, pi / 2, .12)); s = bubut([(1.0, 0), (3.3, 9.5)], nyala_bahan('sorot', '#ffe9ad', .32, .5, .9), (-.3, .8, .78), seg=64, rot=(0, pi / 2, .12), tutup=False); s.visible_shadow = False
    for x, y, q in ((-3.6, -2.3, .2), (-1.3, -2.7, -.15)):
        with Kumpul() as g: silinder(.42, 1.7, (0, 0, 0), mat('baterai', '#2f62d9', .35, lapis=.6), .05); silinder(.425, .45, (0, 0, 1.25), mat('pita baterai', '#f2b01e', .35, lapis=.6), .02); silinder(.14, .14, (0, 0, 1.7), p, .03)
        induk(g.isi, (x, y, .42), (0, pi / 2, q))
    l = bpy.data.lights.new('sorot senter', 'SPOT'); l.energy = 2600; l.spot_size = rad(38); l.spot_blend = .5; l.color = warna('#ffe2a0')[:3]; l.shadow_soft_size = .4; o = bpy.data.objects.new('sorot senter', l); kol.objects.link(o); o.location = (-.1, .82, .85); o.rotation_euler = Vector((1, .13, -.02)).to_track_quat('-Z', 'Y').to_euler(); hewan('bebek', (5.2, 1.5, 0), 1.05, 2.75)
    langit([(-1, '#1a2036'), (0, '#33405f'), (1, '#4a5c86')], .32); lampu((-6, -7, 8), 260, 4, '#b8c9ff', (-1, 0, .8)); kamera((.2, -14.4, 5.2), (.2, 0, 1.2), 42); return dict(terang=.25)
def _teko(pos, s=1, uap=True):
    m = mat('teko', '#d8dde4', .16, logam=1); g_ = mat('gagang teko', '#2b2f38', .5, lapis=.3)
    with Kumpul() as g:
        bubut([(0, 0), (1.35, 0), (1.5, .12), (1.45, 1.0), (1.05, 2.1), (.8, 2.35), (.8, 2.45), (0, 2.45)], m, (0, 0, 0), seg=96); bubut([(0, 2.42), (.78, 2.42), (.7, 2.6), (.25, 2.72), (0, 2.72)], m, (0, 0, 0), seg=64); bola(.17, (0, 0, 2.86), g_); pipa([(1.2, 0, 1.0), (1.8, 0, 1.35), (2.05, 0, 2.05), (2.35, 0, 2.3)], .24, m, ujung=lambda q: 1.35 - .6 * q); pipa([(-.95, 0, 2.25), (-1.7, 0, 2.75), (-2.25, 0, 2.2), (-2.15, 0, 1.2), (-1.42, 0, .75)], .15, g_)
    induk(g.isi, pos, (0, 0, 0), s)
    if uap: kepulan(pos[0] + 2.45 * s, pos[1], pos[2] + 2.5 * s, 2.6, .3, '#ffffff', 9, (.35, 0), .3, 4)
def s10e_teko():
    """Teko di atas kompor listrik, dengan termometer dan segelas air."""
    kubus((40, 30, .4), (0, 4, -.2), mat('meja dapur', '#dfe5e1', .4, lapis=.4), .05); dg = mat('ubin dapur', '#a9cbbf', .35, lapis=.5)
    for i in range(-9, 10):
        for j in range(6): kubus((1.52, .2, 1.52), (i * 1.6, 6.2, .75 + j * 1.6), dg, .06)
    kubus((5.4, 4.6, .5), (-1.6, 0, .25), mat('badan kompor listrik', '#30343d', .3, lapis=.7), .15); silinder(1.75, .1, (-1.6, 0, .5), mat('pelat panas', '#4a3a3a', .4, pijar=.0), .03); [cincin_datar(-1.6, 0, .62, r, mat('kumparan', '#ff5a2a', .4, pijar=2.6), .05) for r in (.5, .85, 1.2, 1.55)]; silinder(.28, .16, (.5, -2.36, .28), mat('kenop', '#d8dde4', .3, logam=.8), .04, (pi / 2, 0, 0)); _teko((-1.6, 0, .64), 1.02)
    kc = kaca_jernih(); wadah(.85, 2.3, .06, kc, (4.0, -.3, 0), bulat=.15); silinder(.77, 1.6, (4.0, -.3, .07), cairan('air gelas', '#bfe3f2', .4), .04); antara((4.3, -.45, .5), (4.75, -.6, 3.5), .09, mat('termometer', '#f4f6f8', .2, lapis=.8)); antara((4.3, -.56, .55), (4.52, -.63, 2.0), .035, mat('raksa merah', '#d8362b', .3)); bola(.14, (4.29, -.46, .45), mat('raksa merah', '#d8362b', .3))
    langit([(-1, '#c9b8a5'), (0, '#ffffff'), (1, '#ffffff')], .6); lampu((-6, -6, 8), 1000, 3, '#fff0d8', (0, 0, 1.4)); lampu((7, -4, 5), 330, 5, '#dbe8ff', (0, 0, 1.4)); kamera((.4, -14.8, 4.6), (.5, 0, 1.95), 42); return dict(terang=.08)
def s10e_meteran():
    """Meteran listrik di dinding, dengan setrika, penanak nasi, dan lampu di meja."""
    kubus((40, .6, 24), (0, 4.4, 9), mat('dinding rumah', '#f1e4cd', .9, benjol=.08, frek=30), 0); kubus((40, 8.6, .4), (0, 0, -.2), kayu('meja setrika', '#c08a5a', '#93643c', .5, 'X', .45, .3), .05); b = mat('badan meteran', '#eef1f4', .35, lapis=.5)
    with Kumpul() as g:
        kubus((3.6, .8, 4.4), (0, 0, 0), b, .2); kubus((2.9, .2, 1.25), (0, -.4, 1.1), mat('layar meteran', '#b9cf9e', .3, lapis=.6), .05); teks('128,4', .92, (.0, -.53, 1.12), mat('angka meteran', '#1f2a1a', .6), tebal=.004); teks('kWh', .4, (0, -.42, .15), mat('tulisan meteran', '#3b4250', .6), tebal=.004); [kubus((.52, .16, .4), (-.75 + .75 * i, -.42, -.6 - .56 * j), mat('tombol meteran', '#c9d0da', .5), .06) for i in range(3) for j in range(3)]; bola(.1, (1.35, -.42, 1.95), mat('lampu meteran', '#e8402f', .3, pijar=3)); pipa([(0, 0, -2.2), (0, 0, -3.4), (.1, 0, -5.2)], .14, mat('kabel meteran', '#3b4250', .6)); pipa([(0, 0, 2.2), (0, 0, 4), (.2, 0, 7)], .14, mat('kabel meteran', '#3b4250', .6))
    induk(g.isi, (-4.6, 3.75, 5.0))
    with Kumpul() as s:   # setrika
        P = [(-1.6, -.75), (.4, -.8), (1.9, 0), (.4, .8), (-1.6, .75)]; from_ = [(x * 1.0, y) for x, y in P]; lempeng(from_, .18, mat('tapak setrika', '#c9ced6', .15, logam=1), (0, 0, .1), tumpul=.05); lempeng([(x * .93, y * .9) for x, y in from_], .75, mat('badan setrika', '#3f7fd6', .3, lapis=.7), (0, 0, .55), tumpul=.18); pipa([(-1.35, 0, .85), (-1.3, 0, 1.65), (-.2, 0, 1.85), (.75, 0, 1.55), (.95, 0, .85)], .2, mat('gagang setrika', '#26324a', .4, lapis=.5)); pipa([(-1.4, 0, 1.4), (-2.6, .3, 1.6), (-3.2, .8, .3), (-4.4, 1.2, .08)], .07, mat('kabel meteran', '#3b4250', .6))
    induk(s.isi, (.2, -1.2, 0), (0, 0, -.25), 1.05)
    bubut([(0, 0), (1.5, 0), (1.65, .15), (1.7, 1.5), (1.6, 1.75), (0, 1.75)], mat('penanak nasi', '#f6f7f8', .3, lapis=.7), (5.0, .8, 0)); bubut([(0, 1.72), (1.62, 1.72), (1.5, 2.15), (.6, 2.45), (0, 2.48)], mat('tutup penanak', '#e2574a', .3, lapis=.7), (5.0, .8, 0)); kubus((.5, .16, .24), (5.0, .8, 2.55), mat('gagang setrika', '#26324a', .4, lapis=.5), .06); kubus((.7, .1, .5), (4.75, -.86, .75), mat('panel penanak', '#3b4250', .4), .05)
    pipa([(1.6, 2.6, 14), (1.6, 2.6, 7.4)], .05, mat('kabel meteran', '#3b4250', .6)); bubut([(.15, 0), (1.25, -.95), (1.3, -.95), (.2, .1)], mat('kap lampu', '#2f9e8a', .4, lapis=.5), (1.6, 2.6, 7.3)); bola(.42, (1.6, 2.6, 6.55), pijar('bohlam rumah', '#fff0c8', 9)); titik((1.6, 2.3, 6.2), 260, '#ffdf9e', .4)
    langit([(-1, '#8a7a6a'), (0, '#ffe9d0'), (1, '#fff6e8')], .4); lampu((-6, -8, 9), 700, 3, '#fff0d8', (0, 0, 2)); lampu((8, -6, 6), 200, 4, '#dbe8ff', (0, 0, 2)); kamera((.4, -18.6, 6.0), (.3, 0, 3.55), 41); return dict(terang=.1)
def _rumah_surya(x, y, s=1, malam=False):
    """Rumah dengan panel surya di atap yang menghadap kamera."""
    with Kumpul() as g:
        d = mat('dinding surya', '#f3e7d3', .85, benjol=.1, frek=20); kubus((7.4, 5.0, 3.1), (0, 0, 1.55), d, .05); q = atan2_(2.3, 3.0); a = mat('atap surya', '#b5583c', .7, ragam=.4, frek2=3)
        for t in (-1, 1): kubus((8.4, 3.95, .16), (0, t * 1.62, 4.12), a, .04, (t * -q, 0, 0))
        [jala('segitiga', [(x_, -2.5, 3.1), (x_, 2.5, 3.1), (x_, 0, 5.05)], [(0, 1, 2)], d, halus=False) for x_ in (-3.7, 3.7)]
        for i in range(2):
            for j in range(3): e, _ = _panel((2.1, 1.45), (0, 0, 0)); v = -.8 + 1.6 * i; e.location = (-2.3 + 2.3 * j, -1.62 + v * cos(q), 4.12 + v * sin(q) + .16); e.rotation_euler = (q, 0, 0)
        k = mat('kusen', '#ffffff', .6); c = pijar('jendela malam', '#ffd98a', 3.2) if malam else mat('jendela siang', '#8fc1d8', .1, lapis=.7); p = kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'); kubus((1.15, .1, 2.15), (.2, -2.52, 1.08), p, .02)
        for dx in (-2.35, 2.45): kubus((1.65, .1, 1.35), (dx, -2.51, 1.7), k, .02); kubus((1.45, .1, 1.15), (dx, -2.54, 1.7), c, .01); kubus((.07, .12, 1.15), (dx, -2.55, 1.7), k, .01); kubus((1.45, .12, .07), (dx, -2.55, 1.7), k, .01)
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def atan2_(a, b): return math.atan2(a, b)
def s10e_atap():
    """Rumah dengan enam panel surya di atap, siang hari."""
    _padang(); _rumah_surya(-.6, 1.0, 1.05); [pohon(x, y, 0, q) for x, y, q in ((-9.4, 4, 2.1), (8.6, 3.6, 1.9), (12, 9, 2.4), (-13, 10, 2.5), (6.6, -.6, 1.0))]; kubus((2.4, 5.5, .06), (-.4, -4.2, .03), mat('jalan setapak', '#d9cdb4', .9), .02); a = random.Random(5); rumput(-12, 12, -6, 0, 2600, mat('rumput halaman', '#7fb257', .85, ragam=.4), (.1, .28), 0, .03)
    for i in range(24): x = a.uniform(-10, 10); y = a.uniform(-4.6, -1.8); bola(.12, (x, y, .32), mat('bunga' + str(i % 3), ('#e8556a', '#f7cf4a', '#ffffff')[i % 3], .6), seg=12) if abs(x + .4) > 1.6 else None
    bola(1.9, (13.5, 40, 21), pijar('matahari', '#fff3c4', 9)); [_awan(x, 60, z, s, benih=i) for i, (x, z, s) in enumerate(((-26, 21, 3.4), (-4, 25, 2.8)))]; _siang((-.35, .55, -.75), 3.3, .8); kamera((.2, -17.2, 6.0), (0, 0, 2.9), 38); return dict(terang=.03)
def s10e_kincir():
    """Kincir angin di perbukitan hijau dekat laut."""
    _laut('#4a9fd0', 40, -3.0); h = mat('bukit', '#83b45c', .95, ragam=.45, gelap='#5f8f45', frek=.35, benjol=.3); lembar(lambda u, v: ((u - .5) * 90, -14 + 62 * v, 2.2 * sin(u * 9 + 1) * sin(v * 5 + .4) + 1.3 * sin(u * 17) * cos(v * 7) - 1.2 - 5.0 * max(0, v - .72)), 120, 80, h, sudut=0)
    for x, y, z, p, s_ in ((-7.5, 6, -.6, .3, 1.0), (.4, 11, -.4, 1.1, 1.0), (8.2, 7.5, .4, .7, 1.0), (-13.5, 20, .2, 1.6, 1.0), (14.8, 21, .1, .1, 1.0), (4.6, 24, .4, .9, 1.0)): _kincir((x, y, z), 9.4, 4.7, p, .25, s_)
    a = random.Random(6); [pohon(x, y, -.8, q) for x, y, q in ((-11.5, 1.5, 1.0), (-10.2, .6, .8), (11.5, 1.2, 1.1), (12.8, 2.4, .9))]; [_awan(x, 90, z, s, benih=i) for i, (x, z, s) in enumerate(((-34, 26, 4.2), (6, 32, 5.0), (40, 24, 3.8)))]; _siang((.45, .5, -.7), 3.1, .85); kamera((0, -18.5, 4.6), (0, 6, 5.6), 35); return dict(terang=.03)
def s10e_airterjun():
    """Air terjun, pipa pesat, dan rumah turbin di kaki bukit."""
    b = mat('batu tebing', '#8f8a80', .95, ragam=.6, frek=.8, benjol=.9, jarak=.25, gelap='#5f5b54'); h = mat('bukit hutan', '#6fa04f', .95, ragam=.5, gelap='#4f7f3c', frek=.8, benjol=.6); lembar(lambda u, v: (-22 + 44 * u, 3.6 + .9 * sin(u * 21) + .5 * sin(v * 9 + u * 13) + 2.2 * v, 9.2 * v), 90, 40, b, sudut=0); kubus((60, 30, 1.0), (0, 20.5, 8.9), h, .3); kubus((60, 16, .6), (0, -4.2, -.35), h, .2)
    air = mat('air terjun', '#e8f6fd', .25, lapis=.8, pijar=.25, alfa=.92); a = random.Random(7); [pipa([(-5.2 + a.uniform(-1.1, 1.1), 5.4, 9.5), (-5.2 + a.uniform(-1.2, 1.2), 4.0 + a.uniform(-.3, .1), 8.9), (-5.2 + a.uniform(-1.3, 1.3), 3.0 + a.uniform(-.4, .2), 4.5), (-5.2 + a.uniform(-1.5, 1.5), 2.3 + a.uniform(-.5, .3), .1)], a.uniform(.09, .2), air) for _ in range(46)]; kubus((3.4, 12, .1), (-5.2, 11, 9.42), mat('sungai atas', '#5fb2dc', .08, lapis=1), .03)
    lembar(lambda u, v: (-5.2 + 5.5 * (u - .5) * (1 - .35 * v) + 5.5 * v * v, 3.0 - 13 * v, -.02 + .02 * sin(u * 9)), 30, 40, mat('sungai bawah', '#5fb2dc', .08, lapis=1, benjol=.6, frek=2, jarak=.05), sudut=0); [bola(a.uniform(.25, .7), (-5.2 + a.uniform(-3.2, 3.2), 2.2 + a.uniform(-1.0, .6), .1), b, (1.1, .9, .7), 18, goyang=.25) for _ in range(26)]; [bola(a.uniform(.3, .6), (-5.2 + a.uniform(-1.6, 1.6), 2.0 + a.uniform(-.7, .4), .25), mat('buih', '#ffffff', .8, alfa=.7), seg=16) for _ in range(22)]
    k = mat('pipa pesat', '#3f7fb0', .35, logam=.4, lapis=.4); kubus((2.4, 2.0, 1.3), (3.0, 7.4, 9.9), mat('bak penampung', '#c9c8c1', .9), .08); pipa([(3.0, 6.4, 9.6), (3.2, 4.8, 8.8), (4.6, 2.2, 3.6), (5.2, 1.2, 1.0), (5.3, .4, .8)], .32, k); [kubus((.9, .5, .9), (x, y, z), mat('dudukan pipa', '#c9c8c1', .9), .05) for x, y, z in ((3.7, 3.9, 6.2), (4.6, 2.3, 3.0))]
    kubus((3.6, 2.8, 2.0), (5.6, -1.1, 1.0), mat('rumah turbin', '#efe6d4', .85), .05); [kubus((4.2, 1.95, .14), (5.6, -1.1 + s_ * .82, 2.45), mat('atap turbin', '#c25d3c', .7), .04, (s_ * -.5, 0, 0)) for s_ in (-1, 1)]; kubus((.8, .1, 1.4), (5.0, -2.52, .72), kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'), .02); kubus((.9, .1, .7), (6.5, -2.52, 1.2), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02); _tiang_listrik(9.2, -1.8, 5.2); [pipa([(6.6, -1.2, 2.6), (7.9, -1.5, 3.7 + .1 * j), (9.2 + (j - 1) * .85, -1.8, 4.85)], .025, mat('kabel meteran', '#3b4250', .6)) for j in range(3)]
    [pohon(x, y, z, q) for x, y, z, q in ((-11.5, 1.5, 0, 1.6), (-9.6, -1.6, 0, 1.2), (11.5, 1.2, 0, 1.7), (-1.0, 8.5, 9.3, 1.3), (6.8, 9.5, 9.3, 1.5), (-9.4, 8.6, 9.3, 1.5), (1.2, 11, 9.3, 1.4), (10.5, 9.5, 9.3, 1.6))]; _siang((.45, .6, -.65), 3, .8); kamera((.4, -22.5, 7.6), (.3, 0, 4.75), 38); return dict(terang=.05)
def s10e_pltp():
    """Pembangkit panas bumi: sumur, pipa uap, turbin, dan menara pendingin di kaki gunung api."""
    _padang('#86b060', '#5f8a48'); _gunung(-9, 46, 20, 15, '#6f8f62', 0, 3); _gunung(17, 60, 18, 11, '#7f9f70', 0, 6); g_ = mat('gedung turbin', '#dfe5ea', .6); kubus((7.2, 4.4, 3.2), (4.2, 3.4, 1.6), g_, .06); kubus((7.6, 4.8, .3), (4.2, 3.4, 3.3), mat('atap gedung', '#3f7fb0', .5), .05); [kubus((.9, .1, .8), (1.8 + 1.6 * i, 1.18, 2.1), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02) for i in range(4)]
    for i in range(3): x = 9.6 + 2.7 * i; kubus((2.4, 3.2, 2.7), (x, 4.2, 1.35), mat('menara pendingin', '#c7cfd6', .7), .06); silinder(.95, .55, (x, 4.2, 2.7), mat('kipas menara', '#8f99a6', .5), .05); kepulan(x, 4.2, 3.4, 4.6, .8, '#ffffff', 10, (.35, 0), .5, i + 3)
    p = mat('pipa uap', '#d9dee4', .25, logam=.85); k = mat('kaki pipa', '#7a8494', .6)
    for j, (x, y) in enumerate(((-9.4, -1.4), (-6.6, 1.2), (-3.6, -1.9))): silinder(.5, .5, (x, y, 0), k, .05); silinder(.24, 1.5, (x, y, .4), mat('kepala sumur', '#c9402f', .4, lapis=.5), .04); cincin_datar(x, y, 1.55, .42, mat('kepala sumur', '#c9402f', .4, lapis=.5), .07); pipa([(x, y, 1.2), (x + .8, y + .2, 1.25), (x + 1.6, 2.1 - .2 * j, 1.1), (x + 3.2, 2.6 - .3 * j, 1.05), (.7, 2.6 - .3 * j, 1.05)], .22, p)
    [kubus((.18, 1.6, .95), (x, 2.3, .48), k, .02) for x in (-5.2, -3.2, -1.2)]; bubut([(0, 0), (.8, 0), (.95, .5), (.95, 2.6), (.6, 3.2), (0, 3.3)], p, (-1.5, 4.8, 0)); _tiang_listrik(14.5, -1.2, 5.6); _tiang_listrik(8.2, -1.8, 5.6); [pohon(x, y, 0, q) for x, y, q in ((-13, 6, 1.8), (-11.5, 9, 1.6), (17.5, 1.5, 1.7), (-14, -1, 1.2), (.5, 9.5, 1.5))]; kepulan(-9, 46, 15, 5, 1.5, '#e8ebee', 8, (.5, 0), .4, 9); _siang((.45, .55, -.7), 3, .85); kamera((1.4, -19.5, 7.6), (1.6, 2, 2.9), 36); return dict(terang=.04)
def s10e_malam():
    """Rumah bertenaga surya di malam hari, jendelanya menyala, dengan kotak baterai di sampingnya."""
    _padang('#5f8a58', '#3f6440'); _rumah_surya(-1.2, 1.0, 1.05, True); kubus((1.5, .9, 2.0), (4.5, -1.5, 1.0), mat('kotak baterai', '#eef1f4', .35, lapis=.5), .1); [kubus((.95, .06, .2), (4.5, -1.98, .55 + .34 * i), pijar('daya baterai' + str(i), '#4fe08a' if i < 3 else '#3a5a48', 2.4 if i < 3 else .2), .03) for i in range(4)]; pipa([(3.7, -1.4, 1.6), (3.2, -1.7, 1.9), (2.7, -1.72, 2.4)], .06, mat('kabel meteran', '#3b4250', .6)); [pohon(x, y, 0, q) for x, y, q in ((-9.6, 4, 2.0), (9.6, 4.6, 2.1), (13, 9, 2.4), (-14, 10, 2.5))]; bola(1.25, (10.5, 40, 20), pijar('bulan', '#f4f1dc', 3.2)); bintang(360, 200, .28, 3.4); titik((-3.6, -3.0, 1.6), 90, '#ffcf7a', .5); titik((1.4, -3.0, 1.6), 90, '#ffcf7a', .5)
    langit([(-1, '#141b33'), (0, '#27375f'), (.5, '#16203f'), (1, '#0b1026')], .75); matahari((-.4, .5, -.7), .5, '#a9c0ff', 3); kamera((.4, -17.4, 5.2), (.5, 0, 3.0), 38); return dict(terang=.45)

def s10e_kandang():
    """Dua sapi di kandang, kubah pencerna biogas, dan pipa gas menuju kompor."""
    r = mat('rumput kandang', '#8fbf62', .95, ragam=.35, frek=.5, gelap='#6f9f48', benjol=.3); kubus((90, 60, .4), (0, 16, -.2), r, .1); ky = kayu('kayu kandang', '#9a6b43', '#6b452a', .6); at = mat('atap jerami', '#d9b566', .95, ragam=.4, frek=3, benjol=.8, gelap='#b58f45')
    kubus((9.6, 5.6, .16), (-6.6, 3.6, .02), mat('lantai kandang', '#b9a68a', .95, ragam=.3), .05); [antara((x, y, 0), (x, y, 4.6 if y > 3 else 5.2), .16, ky) for x in (-11.0, -6.6, -2.2) for y in (1.2, 6.0)]; kubus((10.6, 6.6, .3), (-6.6, 3.5, 5.15), at, .12, (-.12, 0, 0)); [antara((-11.0, 1.2, z), (-2.2, 1.2, z), .09, ky) for z in (.9, 1.7)]
    hewan('sapi', (-8.7, 3.1, 0), .92, .25); hewan('sapi', (-4.9, 3.9, 0), .92, -.2); a = random.Random(6); [antara((x, y, .1), (x + a.uniform(-.4, .4), y + a.uniform(-.3, .3), .22), .03, at) for x, y in ((a.uniform(-10.4, -2.8), a.uniform(1.6, 2.4)) for _ in range(110))]
    b = mat('bata kubah', '#c97b5a', .9, benjol=.4, frek=5, ragam=.25); bubut([(2.5, 0), (2.42, .7), (2.0, 1.45), (1.2, 1.95), (0, 2.1)], b, (1.7, 2.4, 0), seg=72); bubut([(2.7, 0), (2.7, .22), (2.45, .22)], mat('kaki kubah', '#a9a29a', .95), (1.7, 2.4, 0), seg=72, tutup=False); silinder(.42, .4, (1.7, 2.4, 2.0), mat('tutup kubah', '#8d95a3', .4, logam=.6), .05)
    kubus((1.5, 1.5, 1.0), (-1.5, .4, .4), mat('bak kotoran', '#a9a29a', .95), .08); kubus((1.2, 1.2, .1), (-1.5, .4, .86), mat('kotoran', '#5f4427', .9, benjol=.6, frek=6), .03); antara((-1.0, .8, .4), (.0, 1.5, .25), .22, mat('pipa kotoran', '#8d95a3', .5, logam=.4)); g_ = mat('pipa gas', '#f2b01e', .35, lapis=.6); pipa([(1.7, 2.4, 2.3), (1.7, 2.4, 3.3), (2.3, 2.3, 3.6), (5.2, 1.6, 3.6), (6.0, 1.2, 3.2), (6.1, 1.0, 2.2), (6.6, .7, 1.95)], .11, g_)
    kubus((4.6, 2.2, .2), (8.0, .6, 1.6), ky, .05); [antara((x, y, 0), (x, y, 1.5), .13, ky) for x in (6.0, 10.0) for y in (-.3, 1.5)]; kubus((2.5, 1.5, .36), (7.8, .5, 1.9), mat('badan kompor', '#3b4250', .35, lapis=.6), .1); api = nyala_bahan('api biogas', '#4aa0ff', 3.0, .9, .8); [bubut([(.1, 0), (.06, .16), (0, .3)], api, (7.8 + .52 * cos(q), .5 + .52 * sin(q), 2.12), seg=10) for q in [i * pi / 7 for i in range(14)]]; m = mat('panci', '#d3d9e0', .2, logam=1); bubut([(0, 0), (.92, 0), (1.0, .1), (1.0, 1.05), (1.06, 1.1), (.94, 1.1), (.9, .16), (0, .14)], m, (7.8, .5, 2.42), seg=64); bubut([(0, .34), (.3, .3), (.98, .06), (.98, 0)], m, (7.8, .5, 3.52), seg=64, tutup=False); bola(.13, (7.8, .5, 3.95), mat('pegangan', '#22252d', .5)); [pipa([(7.8 + s_ * 1.0, .5, 3.1), (7.8 + s_ * 1.4, .5, 3.15), (7.8 + s_ * 1.4, .5, 3.35), (7.8 + s_ * 1.0, .5, 3.4)], .07, mat('pegangan', '#22252d', .5)) for s_ in (-1, 1)]
    [pohon(x, y, 0, s_) for x, y, s_ in ((-13.5, 11, 1.5), (4.5, 13, 1.35), (12.5, 11, 1.6), (-1.5, 17, 1.3))]; _siang((.45, .6, -.7), 3.1, .8); kamera((-.7, -23.0, 8.0), (-.7, 1.6, 2.0), 38); return dict(terang=.05)

# ---------- cerita ----------
def s10e_cerita_1839():
    """Dua lempeng logam di dalam larutan yang disinari, terhubung ke alat ukur berjarum."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kuno', '#8a5f3e', '#5f3d26', .5, 'X', .45, .3), .05); layar('#5d4a3a', 40, 9, 20, 3, -.2, mat('dinding kuno', '#7a6350', .95)); wadah(1.75, 3.0, .09, kaca_jernih(), (-1.7, 0, 0), bulat=.2); silinder(1.62, 2.2, (-1.7, 0, .1), cairan('larutan', '#bfe0c8', .42), .05); p = mat('lempeng logam', '#d3d8de', .2, logam=1); [kubus((.12, 1.2, 2.9), (-1.7 + s_ * .62, 0, 1.95), p, .02) for s_ in (-1, 1)]; k = mat('kawat tembaga', '#c9762c', .3, logam=1)
    with Kumpul() as g: kubus((3.0, 1.3, .35), (0, 0, .18), kayu('kaki galvanometer', '#6d4527', '#3f2716', 1), .08); silinder(1.25, .5, (0, .25, 1.55), mat('kuningan ukur', '#c9a04c', .25, logam=1), .06, (pi / 2, 0, 0)); silinder(1.08, .04, (0, -.27, 1.55), mat('muka ukur', '#f7f1df', .7), .01, (pi / 2, 0, 0)); [antara((.85 * cos(rad(q)), -.31, 1.35 + .85 * sin(rad(q))), (.97 * cos(rad(q)), -.31, 1.35 + .97 * sin(rad(q))), .02, mat('garis ukur', '#2b2f38', .6)) for q in range(30, 151, 15)]; antara((0, -.34, 1.2), (.62, -.34, 2.05), .035, mat('jarum ukur', '#b3261c', .4), .012)
    induk(g.isi, (3.4, -.2, 0), (0, 0, -.12)); pipa([(-2.32, 0, 3.4), (-2.3, -.6, 4.4), (.2, -.9, 3.9), (1.2, -1.0, 1.6), (1.95, -.7, .35)], .05, k); pipa([(-1.08, 0, 3.4), (-.9, -.3, 3.9), (.7, -.3, 3.1), (1.4, -.3, 1.2), (1.95, -.2, .35)], .05, k); s_ = bubut([(.2, 0), (2.1, 7.5)], nyala_bahan('sinar', '#fff0b8', .5, .55, .9), (-1.7, 0, 1.6), seg=64, rot=(0, -.62, 0), tutup=False); s_.visible_shadow = False
    langit([(-1, '#4a3a2c'), (0, '#8a745c'), (1, '#e8d9bd')], .4); lampu((-7, -3, 9), 1500, 1.5, '#ffe9b8', (-1.7, 0, 1.2)); lampu((7, -6, 5), 160, 4, '#dbe8ff', (1, 0, 1.4)); kamera((.4, -13.6, 5.0), (.5, 0, 2.05), 45); return dict(terang=.18)
def s10e_cerita_1954():
    """Sel silikon bundar yang disinari lampu dan memutar kipas kecil."""
    kubus((40, 30, .4), (0, 4, -.2), mat('meja lab lama', '#b9b4a6', .5, lapis=.3), .05); layar('#8fa39a', 40, 9, 20, 3, -.2, mat('dinding lab lama', '#9fb3a9', .95)); s = mat('silikon', '#2b3a5e', .12, lapis=1); p = mat('logam sel', '#c9ced6', .25, logam=1); kubus((6.0, 3.4, .22), (-2.0, -.2, .75), mat('papan sel', '#e8e4d8', .6), .06, (.28, 0, 0))
    for i in range(4):
        for j in range(2): x, v = -4.1 + 1.42 * i, -.95 + 1.45 * j; silinder(.6, .08, (x, v * cos(.28) - .23, .88 + v * sin(.28)), s, .02, (.28, 0, 0)); [kubus((1.05, .025, .02), (x, (v + q) * cos(.28) - .26, .975 + (v + q) * sin(.28)), p, 0, (.28, 0, 0)) for q in (-.25, 0, .25)]
    with Kumpul() as g: silinder(.9, .2, (0, 0, 0), mat('kaki kipas', '#2f6f5e', .4, lapis=.5), .06); antara((0, 0, .2), (0, 0, 1.7), .1, p); silinder(.34, .7, (0, .3, 2.0), mat('motor kipas', '#c9402f', .35, lapis=.6), .06, (pi / 2, 0, 0)); [bola(1, (.62 * cos(q), -.5, 2.0 + .62 * sin(q)), mat('baling', '#f2b01e', .35, lapis=.6), (.52, .06, .26), 24, (0, -q, 0)) for q in (.4, .4 + 2 * pi / 3, .4 + 4 * pi / 3)]; bola(.15, (0, -.54, 2.0), p)
    induk(g.isi, (4.1, -.3, 0), (0, 0, -.35), 1.15); k = mat('kawat merah', '#c9402f', .5); pipa([(1.0, -.6, .8), (1.8, -1.4, .08), (2.8, -1.2, .08), (3.5, -.7, .2)], .05, k); pipa([(1.0, .3, .95), (2.0, .2, .08), (3.0, .3, .08), (3.6, 0, .2)], .05, mat('kawat hitam', '#22252d', .5))
    antara((-7.4, 1.6, 0), (-7.0, 1.4, 4.4), .1, p); bubut([(.18, 0), (1.3, -1.1), (1.36, -1.1), (.24, .12)], mat('kap lampu meja', '#3b4250', .4, lapis=.5), (-5.8, .5, 4.9), rot=(.1, -.6, 0)); antara((-7.0, 1.4, 4.4), (-5.9, .6, 4.9), .09, p); bola(.45, (-5.5, .4, 4.4), pijar('bohlam meja', '#fff0c8', 12)); lampu((-5.2, .2, 4.3), 520, .8, '#ffe2a0', (-2.4, -.4, .8))
    langit([(-1, '#5d6a66'), (0, '#a9bab2'), (1, '#e8efe9')], .4); lampu((6, -7, 8), 480, 4, '#ffffff', (0, 0, 1)); kamera((-.5, -16.4, 6.2), (-.9, 0, 2.05), 44); return dict(terang=.12)
def s10e_cerita_1958():
    """Satelit bulat berantena enam dengan sel surya, di atas Bumi."""
    bintang(500, 300, .35, 3); b = mat('bumi laut', '#2a63a8', .35, lapis=.6, ragam=.5, gelap='#1d4a86', frek=.12); bola(46, (6, 40, -52), b, seg=160); a = random.Random(3); d = [mat('benua' + w, w, .9, ragam=.4, frek=.3) for w in ('#4f8f4a', '#8a9a55')]; aw = mat('awan bumi', '#ffffff', .9, alfa=.75)
    for i in range(34): u, v = a.uniform(-.75, .75), a.uniform(.2, .95); q = Vector((sin(u) * cos(v), -cos(u) * cos(v), sin(v))); r = a.uniform(2.5, 6.5); m = aw if i % 2 else d[i % 4 // 2]; o = bola(1, Vector((6, 40, -52)) + q * (46.1 if i % 2 else 45.95), m, (r, r * a.uniform(.4, .8), .25), 28, tuple(q.to_track_quat('Z', 'Y').to_euler()), .3)
    with Kumpul() as g:
        m = mat('badan satelit', '#e6ebf1', .3, logam=.25, lapis=.5); bola(1.55, (0, 0, 0), m, seg=96); s = mat('sel satelit', '#1d2f5e', .1, lapis=1)
        for q in [rad(60 * i) for i in range(6)]: d_ = Vector((cos(q) * .82, sin(q) * .82, .57 if int(round(q / rad(60))) % 2 else -.57)).normalized(); antara(tuple(d_ * 1.5), tuple(d_ * 5.6), .045, m); e = d_.to_track_quat('Z', 'Y').to_euler(); kubus((.82, .82, .1), tuple(Vector((cos(q + .52) * .9, sin(q + .52) * .9, 0)).normalized() * 1.54), s, .02, tuple(Vector((cos(q + .52), sin(q + .52), 0)).to_track_quat('Z', 'Y').to_euler()))
    induk(g.isi, (-1.6, 0, 1.1), (.5, .3, .35), 1.05); langit([(-1, '#05070f'), (1, '#05070f')], .4); matahari((.7, .55, -.45), 4.2, '#fff6e4', .6); lampu((-4, -9, -3), 260, 5, '#7fa8ff', (-1.6, 0, 1)); kamera((0, -13.5, 1.4), (.2, 0, .5), 45); return dict(terang=.05)

# ---------- benda di alat ----------
def s10e_bak():
    """Bak kaca dengan keran masuk di kiri atas dan keran keluar di kanan bawah, 200 x 150. Isinya digambar kode."""
    m = mat('pipa keran', '#aeb7c3', .25, logam=.9); r = mat('gagang keran', '#c9402f', .35, lapis=.6); lempeng([(-5.6, -5.4), (5.6, -5.4), (5.6, 4.6), (5.25, 4.6), (5.25, -5.0), (-5.25, -5.0), (-5.25, 4.6), (-5.6, 4.6)], 2.0, mat('dinding bak kaca', '#a9cddd', .1, lapis=1, alfa=.5), (0, 0, 0), (pi / 2, 0, 0), tumpul=.05); kubus((12.6, 2.6, .8), (0, 0, -5.85), mat('kaki bak', '#7a8494', .5), .15)
    antara((-9.8, 0, 6.0), (-3.6, 0, 6.0), .42, m); bola(.44, (-3.6, 0, 6.0), m); antara((-3.6, 0, 6.0), (-3.6, 0, 4.9), .42, m, .36); silinder(.6, .5, (-6.4, 0, 6.3), m, .08); antara((-7.5, -.2, 7.0), (-5.3, -.2, 7.0), .16, r); antara((-6.4, 0, 6.5), (-6.4, 0, 7.0), .14, m)
    antara((5.2, 0, -4.0), (8.2, 0, -4.0), .42, m); bola(.44, (8.2, 0, -4.0), m); antara((8.2, 0, -4.0), (8.2, 0, -5.2), .42, m, .36); silinder(.55, .4, (6.7, 0, -3.7), m, .08); antara((5.8, -.2, -3.0), (7.6, -.2, -3.0), .15, r); antara((6.7, 0, -3.6), (6.7, 0, -3.0), .13, m); _cahaya_gambar(2.4); kamera_datar(20, 0); return dict(tembus=True)
def s10e_kelapa():
    """Pohon kelapa untuk alat jatuh, 150 x 210."""
    kubus((14.6, 3, .9), (0, .3, -9.9), mat('pasir', '#e3c98f', .95, ragam=.3, frek=1.2), .3); _kelapa(-4.2, 0, -9.6, 15.6, 2, 3.4, False)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.6); kamera_datar(21, 4); return dict(tembus=True)
def s10e_buah():
    """Buah kelapa dan bola, dua kotak 24 x 24."""
    bola(1.02, (-1.2, 0, 0), mat('buah jatuh', '#8a6238', .6, benjol=.3, frek=10), (1, 1, 1.08), 48); bola(1.05, (1.2, 0, 0), mat('bola merah', '#d8432f', .25, lapis=.9), seg=64)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(4.8, 0); return dict(tembus=True)
def s10e_lintasan():
    """Lintasan lengkung seperti huruf U, 360 x 170; permukaannya z = -6.2 + 0.052 x^2 untuk |x| <= 14.5."""
    Z = lambda x: -6.2 + .052 * x * x; m = mat('papan lintasan', '#e0a458', .5, lapis=.4, ragam=.15); r = mat('rel lintasan', '#c9402f', .35, lapis=.6); lembar(lambda u, v: ((u - .5) * 29, (v - .5) * 2.6, Z((u - .5) * 29) - .16), 120, 2, m, tebal=.3); [pipa([(x / 4, s_ * 1.35, Z(x / 4) + .02) for x in range(-58, 59, 2)], .13, r) for s_ in (-1, 1)]; k = mat('tiang lintasan', '#8a5f3e', .7)
    for x in (-13.8, -10.6, -7.2, 7.2, 10.6, 13.8): [antara((x, s_ * .95, -8.3), (x, s_ * .95, Z(x) - .3), .2, k) for s_ in (-1, 1)]; antara((x, -.95, (Z(x) - 8.3) / 2), (x, .95, (Z(x) - 8.3) / 2), .12, k)
    kubus((35.6, 4.2, .5), (0, 0, -8.35), mat('lantai lintasan', '#7fb75a', .9, ragam=.3, frek=2), .15); _cahaya_gambar(2.6); kamera_datar(36, 6); return dict(tembus=True)
def s10e_ketel():
    """Ketel listrik berbadan kaca, 150 x 150; airnya digambar kode."""
    k = mat('plastik ketel', '#2b2f38', .4, lapis=.5); m = mat('baja ketel', '#c9ced6', .2, logam=1); lempeng([(-3.9, -4.6), (3.3, -4.6), (2.9, 4.0), (-3.4, 4.0)], .5, mat('badan ketel kaca', '#a9cddd', .1, lapis=1, alfa=.24), (0, 0, 0), (pi / 2, 0, 0), tumpul=.1); [antara(p, q, .13, m) for p, q in (((-3.9, -.2, -4.6), (-3.4, -.2, 4.0)), ((3.3, -.2, -4.6), (2.9, -.2, 4.0)))]
    kubus((8.0, 2.4, 1.2), (-.3, 0, -5.2), m, .2); kubus((8.8, 2.8, .7), (-.3, 0, -6.2), k, .2); kubus((6.6, 2.2, .7), (-.25, 0, 4.3), k, .25); kubus((1.5, 1.2, .5), (-.25, 0, 4.85), k, .2); pipa([(2.6, 0, 4.3), (5.4, 0, 4.4), (6.1, 0, 2.6), (5.9, 0, -2.2), (3.4, 0, -4.4)], .52, k); profil([(-3.4, 4.1), (-3.6, 2.4), (-5.2, 3.9), (-4.9, 4.2)], 1.6, m, 0, .1); kubus((.9, .3, .4), (3.0, -1.3, -5.2), mat('sakelar ketel', '#ff5a3a', .3, pijar=2.2), .08); _cahaya_gambar(2.4); kamera_datar(15, 0); return dict(tembus=True)
def s10e_alat():
    """Delapan alat rumah: lampu, kipas, televisi, kulkas, penanak nasi, setrika, pendingin udara, mesin cuci; 8 kotak 60 x 60."""
    pt, kl, bg = mat('putih alat', '#f3f5f7', .3, lapis=.6), mat('kelabu alat', '#8f99a6', .4, lapis=.3), mat('gelap alat', '#262b36', .35, lapis=.5); X = [-21 + 6 * i for i in range(8)]
    x = X[0]; bola(1.25, (x, 0, .55), mat('bohlam alat', '#fff1c0', .25, lapis=.8, pijar=.9), seg=48); bubut([(.75, 0), (.6, -.9), (0, -.9)], pt, (x, 0, -.45)); silinder(.55, .9, (x, 0, -2.1), kl, .1)
    x = X[1]; silinder(1.2, .35, (x, 0, -2.5), bg, .1); antara((x, 0, -2.3), (x, 0, .4), .16, kl); [cincin_(x, .7, r, .06, kl) for r in (1.7, 1.15, .55)]; [bola(1, (x + .75 * cos(q), -.1, .7 + .75 * sin(q)), mat('baling biru', '#3f8fd6', .35, lapis=.6), (.7, .07, .36), 24, (0, -q, 0)) for q in (.3, .3 + 2 * pi / 3, .3 + 4 * pi / 3)]; bola(.28, (x, -.3, .7), kl)
    x = X[2]; kubus((4.8, .3, 2.9), (x, 0, .3), bg, .1); kubus((4.45, .1, 2.55), (x, -.16, .3), mat('layar tv', '#2f8fd0', .2, lapis=.7, pijar=.35), .03); kubus((1.6, 1.0, .18), (x, 0, -1.75), bg, .06); antara((x, 0, -1.7), (x, 0, -1.1), .18, bg)
    x = X[3]; kubus((2.7, 1.8, 4.9), (x, 0, 0), mat('kulkas', '#c9d6e2', .3, lapis=.6), .2); kubus((2.74, 1.7, .05), (x, -.1, .95), kl, 0); [antara((x + 1.0, -1.0, z0), (x + 1.0, -1.0, z1), .1, kl) for z0, z1 in ((1.3, 2.1), (-.7, .55))]
    x = X[4]; bubut([(0, 0), (1.7, 0), (1.85, .15), (1.9, 1.7), (0, 1.7)], pt, (x, 0, -2.0)); bubut([(0, 0), (1.88, 0), (1.7, .55), (.6, .9), (0, .92)], mat('tutup alat', '#e2574a', .3, lapis=.7), (x, 0, -.3)); kubus((.9, .3, .3), (x, -.2, .75), bg, .1); kubus((.8, .12, .55), (x, -1.86, -1.2), bg, .05)
    x = X[5]; profil([(x - 2.0, -1.6), (x + 2.2, -1.6), (x + .9, -.35), (x - 1.9, -.35)], 1.8, mat('setrika alat', '#3f7fd6', .3, lapis=.7), 0, .2); kubus((4.3, 1.9, .16), (x + .1, 0, -1.72), mat('tapak alat', '#c9ced6', .15, logam=1), .05); pipa([(x - 1.6, 0, -.4), (x - 1.6, 0, 1.0), (x - .2, 0, 1.2), (x + .7, 0, .5), (x + .8, 0, -.4)], .28, bg)
    x = X[6]; kubus((5.0, 1.3, 1.6), (x, 0, .9), pt, .3); kubus((4.3, .12, .16), (x, -.66, .42), bg, .03); [pipa([(x - 1.4 + 1.4 * i, -.6, -.1), (x - 1.6 + 1.4 * i, -.7, -.8), (x - 1.2 + 1.4 * i, -.7, -1.5), (x - 1.4 + 1.4 * i, -.7, -2.2)], .1, mat('angin dingin', '#7fc4ea', .4, alfa=.85), ujung=lambda q: 1.1 - .6 * q) for i in range(3)]
    x = X[7]; kubus((3.7, 2.0, 4.3), (x, 0, -.2), pt, .2); silinder(1.25, .2, (x, -.95, -.55), kl, .05, (pi / 2, 0, 0)); silinder(.98, .24, (x, -.98, -.55), mat('kaca cuci', '#3f7fb0', .1, lapis=1), .06, (pi / 2, 0, 0)); kubus((1.3, .1, .4), (x - .9, -1.0, 1.45), bg, .04); silinder(.24, .16, (x + 1.1, -1.0, 1.45), kl, .04, (pi / 2, 0, 0))
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(48, 5); return dict(tembus=True)
def cincin_(x, z, r, t, m): return pipa([(x + r * cos(2 * pi * i / 32), 0, z + r * sin(2 * pi * i / 32)) for i in range(32)], t, m, siklik=True)
def s10e_panel_samping():
    """Panel surya dilihat dari samping, 120 x 20; diputar kode mengelilingi titik tengahnya."""
    kubus((11.4, 1.0, .5), (0, 0, 0), mat('bingkai panel', '#c9d0da', .35, logam=.8), .08); kubus((11.0, .9, .34), (0, -.12, .28), mat('sel surya', '#1d3f86', .12, lapis=1), .05); [kubus((.06, .95, .36), (-4.6 + 2.3 * i, -.14, .29), mat('garis sel', '#8fa6c9', .4, logam=.6), 0) for i in range(5)]; _cahaya_gambar(2.6); kamera_datar(12, 0); return dict(tembus=True)
def s10e_menara():
    """Menara kincir dan rumah generatornya, 60 x 200; porosnya di (30, 24)."""
    p = mat('putih kincir', '#eef1f4', .4, lapis=.4); bubut([(0, 0), (.95, 0), (.5, 17.0), (0, 17.0)], p, (0, 0, -9.8), seg=48); kubus((2.0, 2.6, 1.4), (0, .6, 7.7), p, .4); kubus((5.6, 2.4, .5), (0, 0, -9.7), mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=2), .2); _cahaya_gambar(2.5); kamera_datar(20, 0); return dict(tembus=True)
def s10e_rotor():
    """Tiga bilah kincir dari depan, 180 x 180, porosnya di tengah."""
    p = mat('putih kincir', '#eef1f4', .4, lapis=.4); r = 8.8
    for i in range(3): o = lempeng([(-.25, .4), (-.62, 1.8), (-.52, 3.2), (-.22, r * .72), (-.04, r), (.1, r), (.2, r * .72), (.34, 2.8), (.3, 1.3), (.22, .4)], .14, p, (0, 0, 0), tumpul=.05); o.rotation_euler = (pi / 2, i * 2 * pi / 3, 0)
    bola(.75, (0, -.3, 0), mat('hidung kincir', '#d3dae2', .35, lapis=.5), (1, .9, 1)); _cahaya_gambar(2.5); kamera_datar(18, 0); return dict(tembus=True)
def s10e_bukit():
    """Lereng bukit, rumah turbin, dan sungai untuk alat mikrohidro, 360 x 220. Lerengnya garis lurus dari (-18, 8) ke (7, -7.2)."""
    t = mat('tanah potong', '#a07a50', .95, ragam=.5, frek=1.0, benjol=.3); h = mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=1.6); profil([(-18, -10.9), (18, -10.9), (18, -8.0), (12.6, -8.0), (12.6, -7.3), (7, -7.3), (-14, 5.6), (-18, 5.6)], 3.4, t, .5, .1); profil([(-18, 5.4), (-14.1, 5.4), (6.9, -7.5), (12.7, -7.5), (12.7, -7.0), (7.1, -7.0), (-13.9, 6.0), (-18, 6.0)], 3.5, h, .5, .1); kubus((5.4, 3.3, .7), (15.3, .5, -8.1), mat('air sungai', '#4fa6d8', .08, lapis=1), .06)
    kubus((3.6, 2.4, 2.4), (9.7, .3, -5.8), mat('rumah turbin', '#efe6d4', .85), .06); profil([(7.5, -4.6), (11.9, -4.6), (9.7, -3.0)], 2.8, mat('atap turbin', '#c25d3c', .7), .3, .08); silinder(.95, .3, (9.0, -.95, -5.95), mat('turbin', '#3f7fb0', .3, logam=.5, lapis=.5), .06, (pi / 2, 0, 0)); [kubus((.16, .34, .7), (9.0 + .55 * cos(q), -1.1, -5.95 + .55 * sin(q)), mat('sudu', '#dfe5ea', .3, logam=.7), .02, (0, pi / 2 - q, 0)) for q in [i * pi / 4 for i in range(8)]]; kubus((1.0, .5, 1.0), (10.7, -1.0, -5.95), mat('generator', '#d98a2e', .4, lapis=.5), .12); [pohon(x, 1.4, z, .62) for x, z in ((-16.6, 5.9), (3.4, -4.9))]; _cahaya_gambar(2.6); kamera_datar(36, 4); return dict(tembus=True)
def s10e_waduk():
    """Bak penampung kecil untuk alat mikrohidro, 60 x 34."""
    b = mat('beton', '#c9c8c1', .9, benjol=.15, frek=6); kubus((5.4, 2.4, .4), (0, 0, -1.2), b, .06); [kubus((.4, 2.4, 2.2), (s_ * 2.5, 0, -.3), b, .06) for s_ in (-1, 1)]; kubus((5.0, .3, 2.2), (0, 1.05, -.3), b, .04); kubus((4.7, 1.9, 1.5), (0, 0, -.35), mat('air sungai', '#4fa6d8', .08, lapis=1, alfa=.85), .04); _cahaya_gambar(2.6); kamera_datar(6, 6); return dict(tembus=True)
def s10e_bendungan():
    """Bendungan pasang surut dengan terowongan turbin di tengah, 360 x 170. Air di kiri (laut) dan kanan (teluk) digambar kode."""
    b = mat('beton', '#bfc3c4', .9, benjol=.15, frek=4); t = mat('dasar laut', '#b99a68', .95, ragam=.5, frek=1.2, benjol=.3); kubus((35.8, 3, 1.4), (0, .4, -7.7), t, .2); kubus((6.0, 2.8, 8.6), (0, .4, 1.4), b, .12); kubus((6.0, 2.8, 1.5), (0, .4, -6.4), b, .12); kubus((6.0, .3, 3.4), (0, 1.6, -4.2), mat('dinding terowongan', '#6f7a80', .9), 0); kubus((7.4, 3.2, .5), (0, .4, 5.8), mat('jalan bendungan', '#5a606c', .9), .08); hewan('ikan_kecil', (-13.8, 0, -6.6), .55, 0); hewan('ikan_kecil', (12.6, 0, -6.4), .5, pi)
    k = mat('poros turbin', '#d98a2e', .35, lapis=.5); lebur([((-.9, 0, -4.2), (1.2, 0, -4.2), .62, .5)], k, .05); [bola(1, (-1.35, .0, -4.2 + 1.0 * s_), mat('sudu', '#dfe5ea', .3, logam=.7), (.16, .2, .72), 20, (0, s_ * .3, 0)) for s_ in (-1, 1)]; [antara((.3, 0, -4.2), (.3, 0, z), .14, b) for z in (-2.4, -5.9)]; _cahaya_gambar(2.6); kamera_datar(36, 5); return dict(tembus=True)
def s10e_bawah():
    """Penampang bawah tanah: gunung api dan kantong magma di kiri, daerah biasa di kanan, 360 x 260."""
    n = 9; W = ('#c9a873', '#b98f5c', '#a97a4c', '#9a6840', '#8d5738', '#824a33', '#783f2f', '#6f362c', '#672f2a')
    for i, w in enumerate(W): kubus((35.8, 3, 2.05), (0, .5, 4.6 - 1.95 * i), mat('lapis ' + w, w, .95, ragam=.35, frek=1.2, benjol=.3), .1)
    kubus((35.9, 3.1, .5), (0, .5, 5.7), mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=2), .15); lembar(lambda u, v: (-11 + 6.8 * (1 - v) * cos(2 * pi * u) * (1 + .06 * sin(10 * pi * u)), 1.0 + 2.2 * (1 - v) * sin(2 * pi * u), 5.8 + 6.4 * v ** 1.35), 80, 24, mat('gunung api', '#7d8f68', .95, ragam=.6, frek=1.2, gelap='#5a5046', benjol=.5), sudut=0); kepulan(-11, 1, 12.0, 1.9, .5, '#d9dcdf', 6, (.6, 0), .6, 3)
    m = nyala_bahan('magma', '#ff5a1a', 2.1, 1, .35); m2 = mat('tepi magma', '#b3261c', .6, pijar=.7); o = bola(1, (-11.2, -1.0, -8.6), m2, (5.6, .25, 2.7), 64, goyang=.08); bola(1, (-11.2, -1.25, -8.7), mat('magma inti', '#ff8a2a', .5, pijar=1.7), (4.6, .2, 2.0), 64, goyang=.08); pipa([(-11.2, -1.1, -7.0), (-10.8, -1.1, -3.5), (-11.3, -1.1, 0), (-11.0, -1.1, 3.5), (-11.0, -1.1, 6)], .3, m2, ujung=lambda q: 1.4 - .8 * q)
    a = random.Random(4); w_ = mat('batuan basah', '#4f9fc9', .35, lapis=.5, ragam=.6, frek=2.4, gelap='#7a5a4a', benjol=.3); bola(1, (-5.0, -.95, -2.9), w_, (3.3, .16, 1.5), 64, goyang=.12); [bola(a.uniform(.07, .16), (-5.0 + 2.7 * r_ * cos(q), -1.12, -2.9 + 1.15 * r_ * sin(q)), mat('air panas', '#bfe6f7', .1, lapis=1), seg=14) for r_, q in ((a.uniform(.1, 1), a.uniform(0, 6.28)) for _ in range(26))]; kubus((3.0, 1.6, 1.3), (-5.0, -.2, 6.5), mat('rumah turbin', '#efe6d4', .85), .06); kubus((3.2, 1.8, .22), (-5.0, -.2, 7.2), mat('atap gedung', '#3f7fb0', .5), .04); kubus((3.0, 1.6, 1.3), (9.5, -.2, 6.5), mat('rumah turbin', '#efe6d4', .85), .06); kubus((3.2, 1.8, .22), (9.5, -.2, 7.2), mat('atap gedung', '#3f7fb0', .5), .04); [pohon(x, .4, 5.8, .75) for x in (2.6, 5.0, 14.8, 16.6)]; _cahaya_gambar(2.5); kamera_datar(36, 4); return dict(tembus=True)
def s10e_digester():
    """Tangki pencerna biogas dipotong, dengan pipa ke kompor, 360 x 170. Isinya digambar kode."""
    t = mat('tanah potong', '#a07a50', .95, ragam=.5, frek=1.0, benjol=.3); h = mat('rumput potong', '#7fb75a', .9, ragam=.3, frek=1.6); b = mat('bata digester', '#c0785a', .9, benjol=.2, frek=5); kubus((35.8, 2.0, 7.4), (0, 1.8, -4.7), t, .1); [kubus((l, 3.2, 7.4), (x, .4, -4.7), t, .1) for x, l in ((-14.9, 6.0), (11.0, 13.8))]; [kubus((l, 3.3, .5), (x, .4, -1.1), h, .12) for x, l in ((-14.9, 6.0), (11.0, 13.8))]; kubus((16.2, 3.2, 1.2), (-3.9, .4, -7.8), t, .1)
    P = [(5.9 * cos(q), 5.9 * sin(q) * .92) for q in [pi * i / 40 for i in range(41)]]; O = [(5.35 * cos(q), 5.35 * sin(q) * .9) for q in [pi * i / 40 for i in range(41)]]; lempeng(P + [(-5.9, -5.0), (5.9, -5.0)][0:2] + O[::-1] if False else P + [(-5.9, -5.0), (-5.35, -5.0)] + O[::-1] + [(5.35, -5.0), (5.9, -5.0)], 2.6, b, (-3.9, .3, -2.0), (pi / 2, 0, 0), tumpul=.05); kubus((11.8, 2.6, .6), (-3.9, .3, -7.2), b, .05); lempeng(O + [(-5.35, -5.0), (5.35, -5.0)], .1, mat('dalam digester', '#5a4a44', .95), (-3.9, 1.4, -2.0), (pi / 2, 0, 0))
    antara((-13.6, 0, 1.0), (-9.3, 0, -4.6), .5, mat('pipa masuk', '#8d95a3', .5, logam=.4)); bubut([(.4, 0), (1.5, 1.3), (1.7, 1.3), (.6, -.1)], mat('corong', '#8d95a3', .5, logam=.4), (-13.9, 0, 1.2)); g = mat('pipa gas', '#f2b01e', .35, lapis=.6); pipa([(-3.9, 0, 3.2), (-3.9, 0, 5.2), (-2.6, 0, 5.8), (6.4, 0, 5.8), (8.6, 0, 5.4), (8.8, 0, 3.4), (8.8, 0, 1.4), (10.2, 0, .9)], .22, g); kubus((5.4, 2.4, 1.0), (12.3, .2, -.1), mat('badan kompor', '#3b4250', .35, lapis=.6), .15); silinder(1.0, .25, (12.3, .2, .4), mat('tungku', '#8d95a3', .4, logam=.7), .05); _cahaya_gambar(2.5); kamera_datar(36, 4); return dict(tembus=True)
