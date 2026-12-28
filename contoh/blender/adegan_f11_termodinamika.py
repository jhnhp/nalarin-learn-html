"""Fisika Kelas 11 bab 7, Termodinamika. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Semuanya ilustrasi."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, asap_bahan, lebur
from adegan_fisika import pohon, cemara, rumah, buku, kertas
from adegan_gerak import _selesai, cakram, kapsul, profil, orang
from adegan_kuadrat import _siang, _dalam, _padang, _meja_studio
from adegan_kesebangunan import lempeng, lingkar

HURUF = next((p for p in ('C:/Windows/Fonts/segoeuib.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf') if os.path.exists(p)), '')
def _tulis(isi, ukuran, pos, m, rot=(pi / 2, 0, 0), **o): return _teks(isi, ukuran, pos, m, rot, huruf=HURUF, **o)
def _baja(w='#c6ccd6', kasar=.26): return mat('baja ' + w, w, kasar, logam=1)
def _cat(w, kasar=.35): return mat('cat ' + w, w, kasar, lapis=.55)
def _karet(w='#24262d'): return mat('karet ' + w, w, .6)

# ---------- benda bersama: silinder kaca, torak, pemanas, es, manometer ----------
JARI, TINGGI = 5.5, 16.6   # jari-jari dalam silinder dan tinggi kacanya
def _silinder_kaca(x=0, z=0, t=TINGGI, r=JARI, y=0):
    k = kaca_jernih(); bubut([(r, 0), (r + .32, 0), (r + .32, t), (r, t), (r, 0)], k, (x, y, z)); b = _baja('#aeb6c3', .3)
    bubut([(0, -1.1), (r + .75, -1.1), (r + .8, -1.0), (r + .8, -.25), (r + .5, -.05), (r + .5, .35), (r + .3, .35), (r + .3, 0), (0, 0)], b, (x, y, z), sudut=50); bubut([(r - .02, t - .35), (r + .62, t - .35), (r + .7, t - .2), (r + .62, t + .25), (r - .02, t + .25), (r - .02, t - .35)], b, (x, y, z), sudut=50)
def _torak(x=0, z=0, r=JARI, batang=9.5, piring=2.9, y=0):
    """Torak: alasnya di z. Batangnya ke atas dan berujung piring."""
    b, g = _baja('#d3d8e1', .24), _karet(); q = r - .06; bubut([(0, 0), (q - .15, 0), (q, .15), (q, .45), (q - .12, .5), (q - .12, .62), (q, .67), (q, .95), (q - .12, 1.0), (q - .12, 1.12), (q, 1.17), (q, 1.5), (q - .2, 1.7), (0, 1.7)], b, (x, y, z), sudut=35)
    for h in (.56, 1.06): pipa([(x + (q - .08) * cos(2 * pi * i / 40), y + (q - .08) * sin(2 * pi * i / 40), z + h) for i in range(40)], .1, g, True)
    bubut([(0, 1.7), (1.25, 1.7), (1.25, 2.2), (.62, 2.45), (.55, 2.6), (.55, batang), (0, batang)], b, (x, y, z), sudut=35); bubut([(0, batang), (piring, batang), (piring + .1, batang + .12), (piring + .1, batang + .45), (piring, batang + .55), (0, batang + .55)], b, (x, y, z), sudut=35)
def _tegak(lebar, tinggi, miring=8, pusat=(0, 0, 0), terang=0): return _selesai(max(lebar, tinggi), miring, pusat, terang)   # gambar tegak: sisi terpanjang yang menentukan skala kamera
def f11t_alas():
    """Alas dan cincin atas silinder; kacanya digambar di SVG. 14 x 20 satuan, dasar gasnya di z = 0."""
    b = _baja('#c3cad6', .3); r = JARI; t = TINGGI
    bubut([(0, -1.2), (r + .75, -1.2), (r + .85, -1.1), (r + .85, -.3), (r + .55, -.05), (r + .55, .3), (r + .3, .3), (r + .3, 0), (0, 0)], b, sudut=50); bubut([(r + .02, t - .3), (r + .62, t - .3), (r + .7, t - .18), (r + .62, t + .25), (r + .02, t + .25), (r + .02, t - .3)], b, sudut=50)
    return _tegak(14, 20, 8, (0, 0, 7.82))
def f11t_torak(): _torak(0, 0); return _selesai(14, 8, (0, 0, 4.9))
def f11t_beban():
    """Satu anak timbangan besi 6 x 3 satuan."""
    b = mat('besi beban', '#6d7789', .42, logam=.75, benjol=.08, frek=20); bubut([(0, 0), (2.5, 0), (2.6, .1), (2.6, 1.9), (2.5, 2.0), (0, 2.0)], b, sudut=35); bubut([(0, 2.0), (.55, 2.0), (.55, 2.25), (.85, 2.5), (.7, 2.8), (0, 2.9)], b, sudut=50); return _selesai(6, 8, (0, 0, 1.35))
def f11t_kompor():
    """Tungku gas laboratorium: kepala lebar dengan lubang api, 14 x 5."""
    b, d = _baja('#8d95a4', .35), mat('besi tungku', '#2f343f', .5, logam=.5); bubut([(0, 0), (4.4, 0), (4.6, .2), (4.6, .7), (4.2, .95), (0, .95)], d, sudut=35); bubut([(0, .95), (1.1, .95), (1.1, 2.1), (4.7, 2.6), (4.9, 2.8), (4.9, 3.4), (4.6, 3.6), (0, 3.6)], b, sudut=35)
    for i in range(28): a = 2 * pi * i / 28; bola(.17, (4.5 * cos(a), 4.5 * sin(a), 3.5), mat('lubang api', '#15171c', .8), seg=10)
    cakram(5.6, -1.2, 1.4, .8, .5, _cat('#d9493a'), .1); antara((1.0, -1.2, 1.4), (5.4, -1.2, 1.4), .22, d); return _selesai(14, 8, (0, 0, 1.9))
def f11t_api():
    """Deretan lidah api biru dengan ujung kuning, 12 x 4."""
    lidah = lambda t, r: [(r * 2.05 * (u ** .62) * (1 - u) ** .95, t * u) for u in [i / 22 for i in range(23)]]
    a = random.Random(4); luar, dalam = nyala_bahan('api luar', '#1f63ff', 1.15, 1, .8, w2='#ff9d1f'), nyala_bahan('api dalam', '#9fdcff', 1.6, 1, .8)
    for i in range(9):
        x = -4.6 + 9.2 * i / 8; t = a.uniform(2.7, 3.5) * (1 - .12 * abs(i - 4) / 4); bubut(lidah(t, .5), luar, (x, a.uniform(-.8, .8), 0), seg=40, sudut=0); bubut(lidah(1.5, .26), dalam, (x, -1.2, .08), seg=32, sudut=0)
    return _selesai(12, 4, (0, 0, 1.8), .2)
def f11t_es():
    """Baki berisi es batu, 14 x 5."""
    a = random.Random(7); b = _baja('#9fb0c4', .3); lempeng([(-6.4, -3.6), (6.4, -3.6), (6.4, 3.6), (-6.4, 3.6)], .3, b, (0, 0, .15), tumpul=.1)
    for x, y, u in ((0, -3.5, (12.9, .22, 2.1)), (-6.35, 0, (.22, 7.1, 2.1)), (6.35, 0, (.22, 7.1, 2.1)), (0, 3.5, (12.9, .22, 2.1))): kubus(u, (x, y, 1.1), b, .08)
    e = mat('es batu', '#e6f6ff', .16, sss=.35, lapis=.8, benjol=.12, frek=5, pijar=.12)
    for i in range(34): s = a.uniform(1.3, 1.75); kubus((s, s, s), (a.uniform(-5.4, 5.4), a.uniform(-2.8, 2.8), a.uniform(1.4, 2.9)), e, .22, (a.uniform(0, 3), a.uniform(0, 3), a.uniform(0, 3)))
    return _selesai(14, 14, (0, 0, 1.9))
def _manometer(x, y, z, r=4.4, tanda=True, merah=.8, jarum=None):
    """Manometer: skalanya dari -135 sampai +135 derajat. Untuk alat, jarumnya digambar di SVG."""
    b, p, t = _baja('#cfd5df', .3), mat('muka manometer', '#fbfaf5', .55), mat('tanda manometer', '#22262f', .5); bubut([(r * .9, 0), (r * 1.02, 0), (r * 1.08, .08 * r), (r * 1.04, .22 * r), (r * .95, .22 * r), (r * .92, .1 * r), (r * .9, .1 * r), (r * .9, 0)], b, (x, y, z), rot=(pi / 2, 0, 0), sudut=60); cakram(x, y - .02 * r, z, r * .94, .05 * r, p, .002)
    if tanda:
        for i in range(41):
            a = rad(-135 + 270 * i / 40); u = i % 5 == 0; h = r * (.15 if u else .08); kubus((r * (.03 if u else .014), .01 * r, h), (x + (r * .84 - h / 2) * sin(a), y - .05 * r, z + (r * .84 - h / 2) * cos(a)), mat('merah', '#d2342c', .5) if i >= 40 * merah else t, .002, (0, a, 0))
    if jarum is not None: a = rad(jarum); cakram(x, y - .06 * r, z, r * .1, .05 * r, t); antara((x - .14 * r * sin(a), y - .09 * r, z - .14 * r * cos(a)), (x + .68 * r * sin(a), y - .09 * r, z + .68 * r * cos(a)), r * .032, mat('jarum manometer', '#d2342c', .4), r * .012)
    antara((x, y, z - r * 1.02), (x, y, z - r * 1.35), r * .13, b); return b
def f11t_manometer(): _manometer(0, 0, .35, 4.2); return _selesai(10, 0, (0, 0, 0))

# ---------- pelajaran 1: tekanan dari tumbukan ----------
def _ring(x, y, z, r, tebal, m, n=72): return pipa([(x + r * cos(2 * pi * i / n), y, z + r * sin(2 * pi * i / n)) for i in range(n)], tebal, m, True)
def _roda(x, y, z, r=3.0, jeruji=28):
    _ring(x, y, z, r, .3, mat('ban sepeda', '#22242a', .75, benjol=.5, frek=9, jarak=.03)); _ring(x, y, z, r - .36, .13, _baja('#cdd3dd', .22)); s = _baja('#dfe4ec', .3); antara((x, y - .42, z), (x, y + .42, z), .2, _baja('#9aa3b2'))
    for i in range(jeruji):
        a = 2 * pi * i / jeruji; b = a + (.34 if i % 2 else -.34); d = .2 if i % 4 < 2 else -.2; antara((x + .17 * cos(b), y + d, z + .17 * sin(b)), (x + (r - .42) * cos(a), y, z + (r - .42) * sin(a)), .018, s, tumpul=0)
def _sepeda(w='#2f7fc4'):
    """Sepeda setinggi kira-kira 7 satuan; roda belakangnya di x = 0, roda depan di x = 8,4."""
    c, h, s = _cat(w, .25), _karet('#1d1f25'), _baja('#d5dae3', .22); R = 3.0; _roda(0, 0, R + .3); _roda(8.4, 0, R + .3); z = R + .3; bb = (3.35, 0, z - .35); st = (2.35, 0, z + 3.4); hd, hb = (7.0, 0, z + 3.35), (7.25, 0, z + 2.5)
    for p, q, r in ((bb, st, .17), (st, hd, .17), (bb, hb, .21), (hd, hb, .24)): antara(p, q, r, c, tumpul=.02)
    for y in (-.42, .42): antara((0, y, z), (bb[0], y * .5, bb[2]), .1, c); antara((0, y, z), (st[0], y * .3, st[2] - .3), .09, c); antara((8.4, y, z), (7.32, y * .7, z + 2.3), .12, c)
    antara(st, (2.1, 0, z + 4.3), .12, s); bola(.62, (2.0, 0, z + 4.45), h, (1.5, .72, .32)); antara(hd, (6.8, 0, z + 4.05), .11, s); pipa([(6.2, -1.7, z + 4.3), (6.7, -1.2, z + 4.25), (6.95, 0, z + 4.1), (6.7, 1.2, z + 4.25), (6.2, 1.7, z + 4.3)], .11, s); [antara((6.75, y, z + 4.26), (6.0, y * 1.32, z + 4.32), .16, h) for y in (-1.3, 1.3)]
    cakram(bb[0], -.3, bb[2], .85, .1, s); antara((bb[0], -.4, bb[2]), (bb[0] + .75, -.45, bb[2] - 1.25), .1, s); kubus((.75, .5, .16), (bb[0] + .78, -.75, bb[2] - 1.3), h, .05); pipa([(0, -.32, z + .33), (bb[0], -.36, bb[2] + .85), (bb[0] + .85, -.36, bb[2]), (bb[0], -.36, bb[2] - .85), (0, -.32, z - .33), (-.33, -.32, z)], .045, h, True); antara((3.2, .5, .9), (3.0, 1.9, .05), .09, s)
def _pompa_lantai(x, y, z=0, naik=2.1, ke=None):
    """Pompa kaki satu: tabung tegak, gagang T, manometer di alas, dan selang ke pentil."""
    m, h, s = _cat('#e2a32b', .3), _karet('#23252c'), _baja('#d5dae3', .2); kubus((2.6, .9, .2), (x, y, z + .1), h, .08); kubus((.9, 1.9, .2), (x, y, z + .1), h, .08); antara((x, y, z + .2), (x, y, z + 4.6), .36, m, tumpul=.05); antara((x, y, z + 4.55), (x, y, z + 4.95), .44, h, tumpul=.06); antara((x, y, z + 4.9), (x, y, z + 4.95 + naik), .1, s); antara((x - 1.25, y, z + 5.0 + naik), (x + 1.25, y, z + 5.0 + naik), .22, h, tumpul=.1)
    with Kumpul() as g: _manometer(0, 0, 0, .72, jarum=20)
    induk(g.isi, (x, y - .62, z + 1.05)); 
    if ke: pipa([(x + .3, y, z + .55), (x + .9, y - .3, z + .5), (x + 1.4, y - .7, z + 1.5), ((x + ke[0]) / 2, y - .9, z + 3.1), (ke[0] - .7, ke[1] - .5, ke[2] + 1.6), (ke[0], ke[1] - .1, ke[2] + .5), ke], .1, h); antara(ke, (ke[0], ke[1], ke[2] + .5), .15, mat('kepala pompa', '#d9493a', .4, lapis=.4))
def _halaman_rumah():
    """Halaman berpaving dengan rumput, pagar, dan pohon di belakang."""
    kubus((60, 16, .3), (0, 3, -.15), mat('semen halaman', '#cfc9bd', .92, ragam=.25, frek=2, benjol=.2), .05); [kubus((60, .06, .02), (0, y, .005), mat('nat', '#a9a294', .95), 0) for y in (-3.5, 0, 3.5, 7)]; [kubus((.06, 16, .02), (x, 3, .005), mat('nat', '#a9a294', .95), 0) for x in range(-28, 29, 4)]
    kubus((160, 100, .2), (0, 61, -.1), mat('rumput halaman', '#86b85e', .95, ragam=.35, gelap='#6a9c4a', frek=1), 0); p = _cat('#f4efe4', .6)
    for i in range(-14, 15): kubus((1.1, .14, 2.7), (i * 1.6, 12.2, 1.5), p, .06)
    [kubus((48, .12, .22), (0, 12.32, z), p, .03) for z in (.9, 2.2)]; [pohon(x, y, 0, s) for x, y, s in ((-15, 19, 2.6), (-6, 24, 3.0), (6, 21, 2.5), (15.5, 20, 2.9), (24, 24, 3))]
def f11t_pompa_ban():
    """Sepeda yang ban belakangnya sedang dipompa dengan pompa lantai."""
    _halaman_rumah()
    with Kumpul() as g: _sepeda()
    induk(g.isi, (-1.2, 1.0, 0)); _pompa_lantai(-5.6, .2, 0, 2.0, (-1.2 - 1.9, .75, 1.35)); _siang((.45, .55, -.75), 3.2, .75); kamera((-.6, -20.0, 6.2), (.3, 1.0, 3.75), 41, 5.6, (-1, 0, 3)); return dict(terang=.05)
def f11t_payung():
    """Payung merah di bawah hujan deras; tetesnya memercik di kain."""
    a = random.Random(5); n = 8; R, T = 4.6, 1.9; f = lambda u, v: ((R * v) * cos(2 * pi * u), (R * v) * sin(2 * pi * u), T * (1 - v ** 2.1) - .26 * v ** 3 * abs(sin(pi * n * u)) * -1)
    q = mat('kain payung', '#d9372f', .38, lapis=.5, benjol=.05, frek=30)
    lembar(f, 128, 24, q, (0, 0, 5.2), tebal=.05); s = _baja('#d5dae3', .25); antara((0, 0, .4), (0, 0, 7.6), .09, s); pipa([(0, 0, .6), (0, 0, .1), (.2, 0, -.35), (.7, 0, -.4), (.95, 0, .0)], .17, kayu('gagang payung', '#9a6236', '#64391c', 1)); [antara((.0, 0, 6.6), (R * .97 * cos(2 * pi * i / n), R * .97 * sin(2 * pi * i / n), 5.25), .03, s) for i in range(n)]
    t = mat('tetes hujan', '#cfe6f5', .05, lapis=1, pijar=.25, alfa=.75)
    for _ in range(330):
        x, y, z = a.uniform(-12, 12), a.uniform(-5, 7), a.uniform(-1, 13); r = math.hypot(x, y)
        if r < R and z < 5.2 + T * (1 - (r / R) ** 2.1) + .1: continue
        l = a.uniform(.35, .8); antara((x, y, z), (x + .05 * l, y, z + l), .012, t, .028, 8)
    for _ in range(120):
        u, v = a.random(), a.random() ** .5; x, y, z = f(u, v); z += 5.24
        for k in range(5): b = 2 * pi * k / 5 + a.random(); d = a.uniform(.12, .32); bola(a.uniform(.018, .045), (x + d * cos(b), y + d * sin(b), z + a.uniform(.1, .34)), t, seg=10)
    for i in range(40): b = 2 * pi * a.random(); bola(.09, ((R + .05) * cos(b), (R + .05) * sin(b), a.uniform(1, 5.0)), t, (1, 1, 1.5), 12)
    langit([(-1, '#6f7c8a'), (0, '#9aa8b5'), (1, '#c9d3dc')], .9); lampu((-7, -8, 12), 1500, 5, '#eef4fb', (0, 0, 5)); lampu((8, 6, 9), 900, 4, '#dfe9f5', (0, 0, 5)); kamera((0, -17, 7.4), (0, 0, 4.4), 44); return dict(terang=.1)

# ---------- pelajaran 2: suhu dan kecepatan molekul ----------
def f11t_parfum():
    """Botol parfum menyemprot; satu molekul wanginya menempuh jalan berliku di antara molekul udara."""
    a = random.Random(12); emas = _baja('#d9b25c', .22); k = kaca_jernih('kaca parfum', '#c98fa6', .9, .03, 1.5); kubus((2.5, 1.3, 2.7), (-5.6, .3, 1.35), k, .32, seg=6); kubus((2.1, .95, 1.6), (-5.6, .3, 1.02), mat('cairan parfum', '#f27d9b', .08, lapis=1, sss=.3), .2, seg=5); kubus((2.42, 1.22, .3), (-5.6, .3, .18), mat('dasar parfum', '#f6d9e1', .05, lapis=1), .12)
    bubut([(0, 0), (.62, 0), (.62, .22), (.42, .3), (.42, .62), (.55, .7), (.55, 1.35), (.4, 1.5), (0, 1.5)], emas, (-5.6, .3, 2.68), sudut=40); antara((-5.6, .3, 3.75), (-4.75, .3, 3.75), .13, emas); bola(.17, (-4.72, .3, 3.75), emas); pipa([(-5.9, .3, 3.75), (-6.6, .3, 3.9), (-7.1, .2, 3.3), (-7.5, .1, 2.6)], .09, _karet('#c8506c')); bola(.72, (-7.7, .05, 1.95), mat('bola karet', '#d9607c', .45, lapis=.3), (1, 1, 1.1)); pipa([(-7.75, 0, 1.2), (-7.8, -.1, .7), (-7.6, -.2, .25)], .06, emas)
    kabut = asap_bahan('kabut parfum', '#ffeef2', .34, 1.6)
    for i in range(16): q = i / 15; o = bola(.18 + .75 * q, (-4.3 + 3.2 * q, .3 + a.uniform(-.25, .25) * q, 3.8 + a.uniform(-.3, .3) * q + .25 * q), kabut, seg=28, goyang=.25); o.visible_shadow = False
    u = mat('molekul udara', '#8fb8ea', .3, lapis=.7); P = [(-2.6, 0, 4.1), (-1.5, .1, 5.2), (-.9, -.1, 3.4), (.2, .1, 4.6), (-.3, 0, 2.5), (1.5, .1, 3.1), (1.2, -.1, 5.3), (2.7, 0, 4.2), (2.3, .1, 2.0), (4.0, 0, 2.9), (4.4, .1, 5.0), (5.6, 0, 3.6)]
    for (x, y, z), (x2, y2, z2) in zip(P, P[1:]):
        d = (Vector((x2, y2, z2)) - Vector((x, y, z))).normalized(); bola(.23, tuple(Vector((x2, y2, z2)) + d * .42), u, seg=28)
    for _ in range(46):
        q = Vector((a.uniform(-3.4, 9), a.uniform(-.6, 2.8), a.uniform(1.0, 6.9)))
        if min((q - Vector(p)).length for p in P) > .75: bola(.2, tuple(q), u, seg=24)
    pipa(P, .045, pijar('lintasan wangi', '#e0486c', 1.1), jenis='POLY'); bola(.3, P[-1], mat('molekul wangi', '#e0486c', .25, lapis=.8, pijar=.15)); layar('#dbe6f3', dalam=7, z=-3); kubus((40, 9, .4), (0, 1.0, -.2), kayu('meja rias', '#d9ab74', '#a87a48', .5, 'X', .4, .3), .06)
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .65); lampu((-7, -7, 11), 1300, 4, '#fff0d8', (0, 0, 2)); lampu((9, -6, 8), 420, 5, '#dbe8ff', (0, 0, 2)); kamera((-.4, -16.5, 4.6), (-.4, 0, 3.15), 36); return dict(terang=.1)

# ---------- pelajaran 3: hukum Boyle ----------
def _keripik(x, y, z, isi=1.0, w='#e23f2e', putar=0, tegak=.12, s=1):
    """Bungkus keripik berdiri; isi = 1 biasa, 2 menggembung."""
    m = mat('bungkus ' + w, w, .28, lapis=.8, benjol=.12, frek=3, jarak=.05); W, T = 3.1, 4.3
    def f(d):
        def g(u, v):
            q, r = 2 * u - 1, 2 * v - 1; e = max(0, 1 - abs(r) ** 5) * max(0, 1 - abs(q) ** 3); keriput = .10 * noise.noise(Vector((q * 3.2, r * 3.4, d * 4 + isi))) * (1.7 - .55 * isi) * (1 - abs(r) ** 8); W2 = W * (1 - .055 * isi * (1 - r * r)); return (q * W2 / 2, d * (.62 * isi * e ** .55 + .03) + keriput * d, r * T / 2 * (1 - .012 * isi))
        return g
    with Kumpul() as g:
        for d in (-1, 1): lembar(f(d), 56, 72, m)
        for r in (-1, 1): kubus((W * .985, .05, .3), (0, 0, r * (T / 2 - .06)), _baja('#e4e7ec', .3), .01); [kubus((.03, .07, .3), (-W * .47 + W * .94 * i / 30, 0, r * (T / 2 - .06)), _baja('#c9ced8', .35), 0) for i in range(31)]
        muka = -(.62 * isi + .06); kuning, p = mat('label keripik', '#ffd34d', .4, lapis=.5), mat('tulisan keripik', '#ffffff', .4, lapis=.4); bola(1, (0, muka + .06, -.35), kuning, (1.02, .12, .78), 48); _tulis('KERIPIK', .52, (0, muka - .05, 1.02), p, tebal=.05)
        for i, (u, v) in enumerate(((-.32, -.2), (.3, -.32), (.0, -.62))): bola(.42, (u, muka - .02, v), mat('keripik', '#e8a93a', .5, benjol=.4, frek=8), (1, .14, .72), 28, (0, .5 * i, 0))
    return induk(g.isi, (x, y, z + T / 2 * s), (-tegak, 0, putar), s)
def f11t_keripik():
    """Dua bungkus keripik yang sama: di pantai kempis, di gunung menggembung. Gambarnya terbelah dua."""
    kubus((.1, 60, 40), (0, 20.5, 0), pijar('sekat', '#ffffff', 1.0), 0); pasir = mat('pasir pantai', '#ecd3a0', .95, benjol=.4, frek=14, jarak=.03); lembar(lambda u, v: (-40 + 39.9 * u, -14 + 24 * v, .12 * noise.noise(Vector((u * 18, v * 9, 0))) - .05), 80, 50, pasir); air = mat('laut pantai', '#2fa3c4', .08, lapis=1, benjol=.5, frek=1.4, jarak=.12); kubus((60, 110, .1), (-30.1, 64.5, -.02), air, 0)
    for i in range(3): pipa([(-40 + 2 * j, 9.6 + i * 1.7 + .35 * sin(j * .9 + i), .05) for j in range(20)], .035, mat('buih', '#ffffff', .8))
    from adegan_energi import _kelapa
    _kelapa(-11.5, 7.5, 0, 7.5, 2, 1.6); h = mat('rumput gunung', '#7fae5c', .95, ragam=.4, gelap='#5f8d45', frek=2, benjol=.4); lembar(lambda u, v: (.1 + 40 * u, -14 + 40 * v, .18 * noise.noise(Vector((u * 14, v * 12, 4)))), 80, 70, h); g = mat('lereng gunung', '#6f7f8f', .95, ragam=.6, gelap='#4c5a68', frek=.35, benjol=.8, jarak=.4)
    for x, y, t, r in ((17, 52, 17, 20), (32, 60, 22, 25), (6.5, 66, 13, 17)): bubut([(r * (1 - q) + 1.2 * q, t * q ** 1.25) for q in [i / 14 for i in range(15)]] + [(0, t * .94)], g, (x + 6, y, -1), seg=64)
    for i, (x, y) in enumerate(((9.5, 14), (12.5, 18), (16, 15), (6.6, 22))): cemara(x, y, 0, 5.5 + i % 2)
    for i in range(9): o = bola(2.2, (4 + i * 4, 40 + (i % 3) * 3, 3.2 + .6 * sin(i)), asap_bahan('kabut gunung', '#ffffff', .5), (2.6, 1, .5), 24); o.visible_shadow = False
    _keripik(-4.3, 0, .0, .55, putar=.62); _keripik(4.3, 0, .1, 1.9, putar=-.62); langit([(-1, '#a9c0a0'), (0, '#fdf0dc'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .75); matahari((.4, .6, -.75), 3.1, '#fff1d8', 2); kamera((0, -15.5, 3.4), (0, 0, 2.5), 37); return dict(terang=.02)
def f11t_penyelam():
    """Penyelam di dalam laut; gelembung napasnya membesar selama naik."""
    a = random.Random(8); k = mat('baju selam', '#23304a', .55, lapis=.2); garis = mat('garis selam', '#f2b01e', .45, lapis=.3); kulit = mat('kulit penyelam', '#c98d62', .55, sss=.15)
    with Kumpul() as g:
        kapsul((0, 0, 0), (2.3, 0, .35), .62, k, .72); bola(.6, (3.25, 0, .72), k, (1.05, .95, 1)); bola(.42, (3.55, -.12, .66), kulit, (.8, .95, .95)); kubus((.5, .95, .52), (3.78, -.06, .82), mat('masker', '#16202f', .08, lapis=1), .16); kubus((.3, .5, .28), (3.98, -.1, .34), _karet(), .08)
        for y in (-.42, .42): kapsul((-.1, y * .8, -.05), (-1.6, y * 1.1, .25 - y * .5), .34, k, .27); kapsul((-1.6, y * 1.1, .25 - y * .5), (-2.9, y, .1 + y * .5), .26, k, .2); lempeng([(0, -.18), (.9, -.42), (1.75, -.5), (1.85, 0), (1.75, .5), (.9, .42), (0, .18)], .09, garis, (-2.95, y, .1 + y * .5), (pi, 0, 0), tumpul=.03).rotation_euler = (0, pi - .12 * (1 if y > 0 else -1), 0)
        kapsul((2.2, -.7, .3), (2.9, -1.05, -.6), .24, k, .2); kapsul((2.9, -1.05, -.6), (3.9, -.85, -.55), .19, k, .15); bola(.2, (4.05, -.83, -.55), kulit); kapsul((.1, .05, .98), (2.0, .05, 1.22), .42, _cat('#e2b13b', .25)); antara((2.35, .05, 1.26), (2.62, .05, 1.3), .14, _baja()); pipa([(2.6, .05, 1.3), (3.1, -.6, 1.5), (4.0, -.75, .9), (4.02, -.3, .36)], .06, _karet()); [antara((x, -.05, -.62), (x, -.05, 1.0), .05, garis) for x in ()]
    induk(g.isi, (-3.2, 0, -2.6), (0, -.12, .12), .95); gm = mat('gelembung', '#e9fbff', .02, tembus=1, ior=1.06, lapis=1, pijar=.05); gt = mat('kilau gelembung', '#ffffff', .1, pijar=1.2)
    for i in range(15):
        q = i / 14; r = .12 + .50 * q ** 1.15; x, y, z = 1.15 + .55 * sin(i * 1.3) + .9 * q, -.4 + a.uniform(-.3, .3), -1.6 + 8.2 * q ** .92; bola(r, (x, y, z), gm, (1.12, 1.12, .9), 32); bola(r * .2, (x - r * .4, y - r * .75, z + r * .35), gt, seg=12)
    for i in range(20): q = a.random(); bola(.05 + .1 * q, (1.2 + a.uniform(-.7, 1.2) + .8 * q, a.uniform(-.8, .5), -1.4 + 8 * q), gm, seg=16)
    from adegan_iklim import _karang
    dasar = mat('dasar laut', '#c9b98a', .95, benjol=.6, frek=2, jarak=.15); lembar(lambda u, v: (-22 + 44 * u, -4 + 24 * v, -5.6 + .5 * noise.noise(Vector((u * 6, v * 4, 1)))), 60, 40, dasar)
    for x, y, s, w, b in ((-8.2, 3, 1.2, '#f07f6a', 1), (-5.6, 5, 1.0, '#e8b23c', 2), (6.6, 3.4, 1.25, '#c86fd0', 3), (9.2, 5.5, 1.1, '#f07f6a', 4), (3.4, 6.5, 1, '#58c0a8', 5)): _karang(x, y, -5.4, s, w, b)
    from fauna import hewan
    for x, y, z, s, p in ((7.0, 2.5, .6, .42, 0), (8.6, 4.0, 1.7, .36, 0), (-7.4, 4, 1.6, .4, pi)): hewan('ikan_kecil', (x, y, z), s, p)
    langit([(-1, '#0d4d74'), (-.1, '#1f86ae'), (.25, '#4fb9d6'), (1, '#c4f3fb')], .95); matahari((.15, .35, -1), 2.2, '#dff8ff', 6); lampu((-4, -9, 6), 700, 5, '#d8f4ff', (0, 0, 0)); kamera((0, -15.5, .4), (0, 0, .2), 36); return dict(terang=.1)
def f11t_tongkat():
    """Tongkat suntikan mendatar: karet di kiri, piring ibu jari di kanan. 16 x 7 satuan, muka karetnya di x = -7,6."""
    p, h = mat('plastik suntikan', '#eef2f7', .35, lapis=.4, sss=.1), _karet('#2a2d35'); r = 2.28; x0 = -7.6
    bubut([(0, 0), (.9, .0), (r - .5, .55), (r - .06, .8), (r, .95), (r, 1.15), (r - .2, 1.3), (r - .2, 1.6), (r, 1.75), (r, 1.95), (r - .2, 2.1), (0, 2.1)], h, (x0, 0, 0), rot=(0, pi / 2, 0), sudut=50)
    for q in (0, pi / 2): kubus((12.6, 3.3, .3), (x0 + 8.3, 0, 0), p, .06, (q + .35, 0, 0))
    for x in (x0 + 2.2, x0 + 6.4, x0 + 10.6): bubut([(0, 0), (1.75, 0), (1.75, .25), (0, .25)], p, (x, 0, 0), rot=(0, pi / 2, 0))
    bubut([(0, 0), (2.7, 0), (2.85, .1), (2.85, .45), (2.7, .55), (0, .55)], p, (x0 + 14.5, 0, 0), rot=(0, pi / 2, 0), sudut=40); return _selesai(16, 8)


# ---------- pelajaran 4: hukum Charles dan Gay-Lussac ----------
def _halus(P, n=6):
    """Titik-titik kurva halus (Catmull-Rom) lewat P."""
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1)))
    return o + [P[-1]]
def _balon_kertas(x, y, z, R, T, warna_, benih=0, sirip=16, pita=9):
    """Balon udara dari kertas bersirip dan berpita, mulutnya di z. Tanpa keranjang, ditahan tali."""
    P = _halus([(.30, 0), (.40, .07), (.66, .2), (.88, .36), (1.0, .54), (.96, .7), (.78, .84), (.48, .94), (.16, .99), (0, 1)], 6); n = len(P) - 1
    for j in range(pita):
        q = P[round(n * j / pita):round(n * (j + 1) / pita) + 1]
        for i in range(sirip):
            k = (abs((i * 2) % 8 - 4) + j + benih) % len(warna_); bubut([(R * u, T * v) for u, v in q], mat('kertas balon ' + warna_[k], warna_[k], .62, sss=.12, benjol=.05, frek=5), (x, y, z), 2 * pi * i / sirip, 2 * pi * (i + 1) / sirip, seg=5, sudut=60, tutup=False)
    pipa([(x + R * .3 * cos(2 * pi * i / 24), y + R * .3 * sin(2 * pi * i / 24), z) for i in range(24)], .05, mat('gelang balon', '#5a4632', .7), True)
def f11t_balon_udara():
    """Balon udara kertas yang ditahan tali di ladang, dengan gunung di belakangnya."""
    from adegan_hayati import _gunung
    from adegan_gerak import orang
    a = random.Random(3); h = mat('ladang', '#7fae55', .95, ragam=.45, gelap='#5c8c3f', frek=1.2, benjol=.4); kubus((200, 170, .2), (0, 66, -.1), h, 0); t = mat('guludan', '#8a6a45', .95, benjol=.5, frek=5); s = mat('sayur', '#4f9a47', .8, ragam=.5, frek=6, gelap='#357336', benjol=.4)
    for i in range(26):
        x = -31 + 2.5 * i
        if abs(x) > 6.5: antara((x, 5, .02), (x * 1.0, 34, .02), .42, t); [bola(a.uniform(.34, .48), (x + a.uniform(-.1, .1), 6 + 1.15 * k, .42), s, (1, 1, .8), 14, goyang=.2) for k in range(24)]
    _gunung(-34, 150, 62, 38, '#7b98ab', -2, 3); _gunung(44, 175, 78, 47, '#8ca8bd', -2, 5); [pohon(x, y, 0, u) for x, y, u in ((-17, 40, 3.2), (-10, 44, 2.7), (13, 42, 3.0), (20, 39, 3.4), (28, 44, 2.8), (-27, 43, 3))]
    A, B = ['#e2483a', '#f6c33c', '#fbf6ea', '#2f6fc4'], ['#3f9c5f', '#fbf6ea', '#e8792f', '#f6c33c']; _balon_kertas(-2.3, 6, 3.0, 3.35, 9.2, A); _balon_kertas(9.6, 22, 6.4, 3.2, 8.8, B, 1); _balon_kertas(-20.5, 36, 10.5, 3.3, 9.0, ['#2f6fc4', '#fbf6ea', '#e2483a'], 2); tali = mat('tali balon', '#6b5638', .8)
    for (x, y, z), K in (((-2.3, 6, 3.0), ((-6.2, 4.4), (2.0, 3.6), (1.6, 9.5), (-6.4, 9))), ((9.6, 22, 6.4), ((5, 20), (13, 19), (14, 25)))):
        for u, v in K: antara((x + .9 * (1 if u > x else -1), y + .3 * (1 if v > y else -1), z), (u, v, .55), .028, tali); 
    P = dict(leher=(-.25, 1.95), siku=((.55, 1.6), (.5, 1.5)), tangan=((1.15, 2.2), (1.1, 1.9)), lutut=((.35, -1.0), (-.25, -1.05)), kaki=((.5, -2.05), (-.75, -2.0)))
    for x, y, d, w in ((-6.9, 4.4, 1, '#d9493a'), (2.7, 3.6, -1, '#2f8f6a'), (2.3, 9.5, -1, '#e2a32b')):
        with Kumpul() as g: orang(P, w, '#33415c', d)
        induk(g.isi, (x, y, .75), skala=.33)
    _siang((.55, .5, -.7), 3.2, .75); kamera((-.4, -15.3, 2.6), (.2, 6, 6.1), 30.5); return dict(terang=.03)
def _pingpong(x, y, z, r, m, penyok=None, dalam=.62):
    """Bola pingpong; penyok = arah lekuknya: tudung bola yang terbalik ke dalam."""
    d = Vector(penyok).normalized() if penyok else None
    def f(u, v):
        p = Vector((cos(2 * pi * u) * sin(pi * v), sin(2 * pi * u) * sin(pi * v), cos(pi * v)))
        if d is not None and p.dot(d) > dalam: p = p - 2 * (p.dot(d) - dalam) * d
        return tuple(p * r)
    return lembar(f, 160, 100, m, (x, y, z), sudut=35)
def f11t_pingpong():
    """Bola pingpong penyok di meja, dan bola yang sudah bulat lagi di mangkuk berisi air panas."""
    b = mat('bola pingpong', '#ff9b3d', .42, sss=.18); kubus((40, 14, .4), (0, 2, -.2), kayu('meja pingpong', '#d9ab74', '#a87a48', .5, 'X', .4, .3), .06); layar('#dfe8f0', dalam=8, z=-3); _pingpong(-4.0, -.5, 1.25, 1.25, b, (.45, -1, .55))
    k = kaca_jernih('kaca mangkuk', '#8fb7cb', .7); R = 3.5; P = [(1.3, 0)] + [(1.3 + (R - 1.3) * sin(pi / 2 * q), 3.0 * (1 - cos(pi / 2 * q)) ** .8) for q in [i / 12 for i in range(13)]]; bubut([(0, 0)] + P + [(R - .12, 3.0)] + [(max(0, u - .12), v + .1) for u, v in P[::-1]], k, (2.4, .3, .02), sudut=60)
    air = [(max(0, 1.18 + (R - 1.3) * sin(pi / 2 * q)), .1 + 3.0 * (1 - cos(pi / 2 * q)) ** .8) for q in [i / 11 for i in range(10)]]; bubut([(0, .1)] + air + [(0, air[-1][1])], cairan('air panas', '#9fd6ec', .42), (2.4, .3, .02), sudut=60); _pingpong(2.2, .1, air[-1][1] + .72, 1.25, b)
    for i, x in enumerate((.7, 2.6, 4.2)): [setattr(o, 'visible_shadow', False) for o in (kepulan(x, .9, 3.2, 3.2, .34, '#ffffff', 9, (.3, 0), .13, i) or [])]
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .6); lampu((-7, -7, 11), 1300, 4, '#fff0d8', (0, 0, 1)); lampu((9, -5, 8), 420, 5, '#dbe8ff', (0, 0, 1)); kamera((-.3, -14.5, 6.2), (-.3, 0, 1.9), 41); return dict(terang=.08)

# ---------- pelajaran 5: persamaan keadaan ----------
def _tangki(x, y, z, t=6.4, r=1.0, w='#e2b13b', putar=0, selang=False):
    """Tabung selam berdiri: tabung baja dicat, sepatu karet, dan katup."""
    with Kumpul() as g:
        bubut([(0, .12), (r * .97, .12), (r, .3), (r, t - r * .9)] + [(r * cos(q), t - r * .9 + r * .95 * sin(q)) for q in [pi / 2 * i / 10 for i in range(1, 9)]] + [(.3, t + .06), (.3, t + .3), (0, t + .3)], _cat(w, .22), sudut=35); bubut([(0, 0), (r + .07, 0), (r + .1, .06), (r + .1, .95), (r + .02, 1.0), (0, 1.0)], _karet('#1f2229'), sudut=40); s = _baja('#d5dae3', .2)
        bubut([(0, t + .28), (.34, t + .28), (.34, t + .75), (.24, t + .85), (0, t + .85)], s, sudut=40); antara((-.75, 0, t + .55), (.8, 0, t + .55), .17, s); bubut([(0, 0), (.3, 0), (.34, .06), (.34, .34), (.28, .4), (0, .4)], _karet('#15171c'), (-.72, 0, t + .55), rot=(0, -pi / 2, 0)); bubut([(r + .004, t * .62), (r + .012, t * .62), (r + .012, t * .74), (r + .004, t * .74)], mat('pita tangki', '#fbfaf5', .5), sudut=30)
        if selang: h = _karet('#1a1c22'); kubus((.5, .5, .5), (.95, 0, t + .55), s, .12); pipa([(1.1, 0, t + .55), (2.0, -.3, t + .7), (2.5, -.7, t - .8), (2.1, -1.0, t - 2.6), (1.5, -1.15, t - 3.4)], .1, h); bubut([(0, 0), (.5, 0), (.56, .1), (.56, .4), (.4, .5), (0, .5)], h, (1.45, -1.2, t - 3.9), rot=(pi / 2, 0, 0)); pipa([(1.1, .1, t + .5), (1.6, -.6, t + .2), (1.2, -1.1, t - 1.0), (.75, -1.15, t - 1.7)], .08, h)
        if selang:
            with Kumpul() as m: _manometer(0, 0, 0, .52, jarum=60)
            induk(m.isi, (.72, -1.2, t - 2.2))
    return induk(g.isi, (x, y, z), (0, 0, putar))
def f11t_tangki(): _tangki(0, 0, 0, 6.4, 1.05); return _tegak(5, 9, 6, (0, 0, 3.75))
def f11t_penyelam_berdiri():
    """Penyelam berdiri dengan tabung di punggung, untuk pembanding tinggi. 6 x 10 satuan, telapak kaki di z = 0."""
    from adegan_gerak import orang
    k, garis = mat('baju selam', '#23304a', .55, lapis=.2), mat('garis selam', '#f2b01e', .45, lapis=.3); P = dict(leher=(0, 2.0), siku=((.1, .9), (.05, .9)), tangan=((.65, .15), (.55, .1)), lutut=((.12, -1.05), (-.02, -1.05)), kaki=((.0, -2.1), (-.1, -2.1)))
    with Kumpul() as g:
        orang(P, '#23304a', '#23304a', 1, rambut='#1a1c22', dy=.34); kapsul((-.78, 0, .35), (-.78, 0, 1.75), .4, _cat('#e2b13b', .25)); antara((-.78, 0, 2.1), (-.78, 0, 2.45), .12, _baja()); pipa([(-.7, 0, 2.4), (-.2, -.7, 2.75), (.55, -.6, 2.55), (.72, -.1, 2.55)], .07, _karet()); kubus((.34, .86, .42), (.5, 0, 2.86), mat('masker', '#16202f', .08, lapis=1), .12); [antara((-.3, y, 1.75), (.36, y * .9, .2), .06, garis) for y in (-.44, .44)]
    induk(g.isi, (0, 0, 2.42)); return _tegak(6, 10, 4, (0, 0, 3.3))
def f11t_tabung_selam():
    """Tabung selam, sirip, dan masker di dermaga kayu, dengan laut dan pulau di belakang."""
    from adegan_hayati import _gunung
    from adegan_energi import _awan
    k = kayu('papan dermaga', '#b98a58', '#7d5733', .7, 'Y', .7, .1); [kubus((1.92, 17, .4), (-29 + 2 * i, 1.2, -.2 + .03 * (i % 3)), k, .06) for i in range(30)]; air = mat('laut dermaga', '#2a9cbf', .1, lapis=1, benjol=.6, frek=1.1, jarak=.16); kubus((220, 190, .2), (0, 104, -2.2), air, 0); [silinder(.55, 4.6, (x, 9.4, .1), kayu('tiang dermaga', '#8f6843', '#5e3f24', .8, 'Z', .8, .05), .1) for x in (-15, -5, 5, 15)]; [antara((x, 9.4, 1.7), (x + 10, 9.4, 1.7), .12, mat('tali dermaga', '#d8c7a0', .9)) for x in (-25, -15, -5, 5, 15)]
    _tangki(-3.4, 1.6, 0, 6.4, 1.05, '#e2b13b', .25, True); _tangki(-6.9, 2.8, 0, 6.4, 1.05, '#2f7fc4', -.3); sr = mat('sirip', '#f2b01e', .4, lapis=.4); kr = _karet('#23252c')
    for x, y, q in ((1.0, .2, .5), (3.5, -.2, .3)):
        with Kumpul() as g: lempeng([(-.62, 0), (.62, 0), (.95, 2.2), (1.15, 4.0), (.9, 4.4), (.3, 4.15), (0, 4.3), (-.3, 4.15), (-.9, 4.4), (-1.15, 4.0), (-.95, 2.2)], .14, sr, (0, 0, .2), tumpul=.05); kubus((1.25, 1.8, .85), (0, -.55, .45), kr, .3); [antara((u, .2, .3), (u * 1.35, 4.0, .3), .07, kr) for u in (-.7, .7)]
        induk(g.isi, (x, y, 0), (0, 0, -q))
    with Kumpul() as g: kubus((2.3, .55, 1.25), (0, 0, .75), kr, .3); kubus((1.95, .1, .92), (0, -.28, .78), mat('kaca masker', '#7fc4dd', .04, lapis=1, pijar=.05), .26); pipa([(1.1, .1, .9), (1.6, 1.0, .75), (0, 1.8, .6), (-1.6, 1.0, .75), (-1.1, .1, .9)], .1, kr)
    induk(g.isi, (6.35, -1.0, 0), (0, 0, .35)); [_gunung(x, 170, r, t, '#5f9a72', -3, i) for i, (x, r, t) in enumerate(((-48, 42, 15), (30, 52, 19), (78, 34, 11)))]; [_awan(x, 150, z, s, '#ffffff', i) for i, (x, z, s) in enumerate(((-36, 40, 5), (14, 47, 6), (62, 41, 5)))]
    _siang((.5, .55, -.7), 3.2, .75); kamera((.4, -17.0, 6.2), (.4, 1.5, 3.1), 38); return dict(terang=.03)

# ---------- pelajaran 6: sistem dan hukum ke-0 ----------
def _panci(x, y, z, r=3.2, t=3.4, w='#d9493a', kuah=None, benih=1, logam=False):
    """Panci bergagang dua, dasarnya di z. kuah = warna isinya; tanpa itu bagian dalamnya kosong."""
    b, s = _baja('#cfd5df', .25) if logam else _cat(w, .18), _baja('#d5dae3', .2); bubut([(0, 0), (r - .35, 0), (r - .05, .18), (r, .45), (r, t - .1), (r + .12, t), (r + .12, t + .1), (r - .06, t + .1), (r - .12, t - .1), (r - .12, .4), (r - .3, .2), (0, .2)], b, (x, y, z), sudut=50); pipa([(x + (r + .06) * cos(2 * pi * i / 60), y + (r + .06) * sin(2 * pi * i / 60), z + t + .06) for i in range(60)], .09, s, True)
    for d in (-1, 1): pipa([(x + d * (r - .05), y - .75, z + t - .75), (x + d * (r + .75), y - .7, z + t - .65), (x + d * (r + .75), y + .7, z + t - .65), (x + d * (r - .05), y + .75, z + t - .75)], .17, _karet('#2a2d35') if not logam else s)
    if kuah:
        a = random.Random(benih); h = z + t - .55; silinder(r - .13, .06, (x, y, h), mat('kuah ' + kuah, kuah, .12, lapis=1, benjol=.25, frek=3), .01)
        for i in range(26):
            q, d = a.uniform(0, 2 * pi), (r - .7) * a.random() ** .5; j = i % 3; p = (x + d * cos(q), y + d * sin(q), h + .08)
            if j == 0: silinder(.36, .16, p, mat('wortel', '#f07f1e', .4, lapis=.4), .05, (a.uniform(-.3, .3), a.uniform(-.3, .3), 0))
            elif j == 1: bola(.2, p, mat('kacang polong', '#6fb23f', .4, lapis=.4), seg=18)
            else: kubus((.5, .5, .3), p, mat('kentang', '#f1d98a', .5, lapis=.2), .1, (a.uniform(-.3, .3), a.uniform(-.3, .3), a.uniform(0, 3)))
def _tutup(x, y, z, r=3.2, w='#d9493a', miring=0, logam=False):
    """Tutup panci berkubah; tepinya di z."""
    b = _baja('#cfd5df', .22) if logam else _cat(w, .18)
    with Kumpul() as g: bubut([(r + .16, 0), (r + .2, .08), (r + .12, .18)] + [(r * cos(q) * .98, .18 + .85 * sin(q)) for q in [pi / 2 * i / 10 for i in range(1, 10)]] + [(0, 1.04)], b, (0, 0, 0), sudut=50); bubut([(0, 1.0), (.3, 1.0), (.26, 1.3), (.6, 1.45), (.66, 1.65), (.5, 1.8), (0, 1.84)], _karet('#2a2d35'), sudut=50)
    return induk(g.isi, (x, y, z), (0, miring, 0))
def _termos(x, y, z=0, t=6.6, r=1.35, w='#2f8f8a'):
    b, s = _cat(w, .3), _baja('#d5dae3', .2); bubut([(0, 0), (r - .1, 0), (r, .12), (r, .5), (r - .02, .55), (0, .55)], s, (x, y, z), sudut=40); bubut([(0, .55), (r, .55), (r, t - 1.9), (r - .1, t - 1.6), (r - .32, t - 1.35), (0, t - 1.35)], b, (x, y, z), sudut=40); bubut([(0, t - 1.4), (r - .3, t - 1.4), (r - .3, t - 1.15), (r - .22, t - 1.1), (r - .3, t - .1), (r - .4, t), (0, t)], s, (x, y, z), sudut=40)
    [bubut([(r - .27, h), (r - .22, h + .05), (r - .27, h + .1)], s, (x, y, z)) for h in (t - .9, t - .6)]; pipa([(x + r - .05, y, z + t - 2.2), (x + r + .75, y, z + t - 2.3), (x + r + .8, y, z + 2.0), (x + r - .05, y, z + 1.8)], .16, _karet('#23262e'))
def _dapur(w='#dfe7ea', ubin='#eef3f4', meja=('#b98a5c', '#80573a')):
    """Meja dapur kayu dengan dinding ubin di belakangnya."""
    kubus((60, 11, .5), (0, 1.5, -.25), kayu('meja dapur', meja[0], meja[1], .5, 'X', .35, .4), .1); kubus((60, .3, 30), (0, 7.2, 10), mat('nat dapur', w, .8), 0); m = [mat(f'ubin dapur {i}', campur(ubin, c, .06), .2, lapis=.7) for i, c in enumerate(('#ffffff', '#9fb6bd', '#ffffff', '#c9d8dc'))]; a = random.Random(9)
    for i in range(-12, 13):
        for j in range(8): kubus((2.02, .16, 2.02), (2.14 * i + (1.07 if j % 2 else 0), 6.98, 1.0 + 2.14 * j), a.choice(m), .06)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-9, -8, 13), 1700, 4.5, '#fff0d8', (0, 0, 2)); lampu((10, -7, 8), 480, 5, '#dbe8ff', (0, 0, 2))
def _uap(x, y, z, tinggi, r=.4, n=8, pekat=.12, benih=1, arah=(.2, 0)): [setattr(o, 'visible_shadow', False) for o in (kepulan(x, y, z, tinggi, r, '#ffffff', n, arah, pekat, benih) or [])]
def f11t_sup():
    """Sup yang sama di tiga wadah: panci terbuka, panci tertutup rapat, dan termos."""
    _dapur(); _panci(-7.0, .4, 0, 3.0, 3.3, '#e0763a', '#d99a3e', 2); [_uap(-7.9 + 1.0 * i, .5, 3.4, 3.8, .45, 9, .12, i + 3) for i in range(3)]; _panci(.6, .4, 0, 3.0, 3.3, logam=True); _tutup(.6, .4, 3.42, 3.0, logam=True); s = _baja('#aab2bf', .3)
    for q in (rad(-55), rad(-125), rad(55), rad(125)): kubus((.55, .3, .9), (.6 + 3.2 * cos(q), .4 + 3.2 * sin(q), 3.3), s, .08, (0, 0, q)); bola(.2, (.6 + 3.35 * cos(q), .4 + 3.35 * sin(q), 3.85), _karet('#d2342c'), seg=20)
    _termos(7.6, .2, 0, 7.4, 1.55); kamera((.1, -18.0, 8.2), (.1, .6, 3.05), 30); return dict(terang=.04)
def f11t_panci(): _panci(0, 0, 0, 5.2, 6.2, '#d9493a'); return _selesai(16, 6, (0, 0, 3.0))
def f11t_tutup(): _tutup(0, 0, 0, 5.2, '#d9493a'); return _selesai(16, 6, (0, 0, .9))

# ---------- pelajaran 7: energi dalam ----------
def f11t_kamar():
    """Kamar tidur di pagi hari: ranjang, jendela, meja kecil, dan lampu."""
    k = [kayu(f'lantai kamar {i}', campur('#c89a66', w, .1), '#9a6f42', .7, 'X', .4, .3) for i, w in enumerate(('#ffffff', '#000000', '#c89a66'))]; a = random.Random(5)
    for j in range(16):
        x = -20 - a.uniform(0, 3)
        while x < 20: w = a.uniform(4, 7); kubus((w - .03, 1.08, .2), (x + w / 2, 6.4 - 1.1 * j, -.1), a.choice(k), .025); x += w
    d = mat('dinding biru muda', '#cfe0ea', .9, benjol=.08, frek=8); p = mat('kusen putih', '#fbfaf6', .45, lapis=.2)
    for u, q in (((13.2, .3, 14), (-9.4, 7.1, 7)), ((13.2, .3, 14), (12.4, 7.1, 7)), ((8.6, .3, 3.4), (1.5, 7.1, 1.7)), ((8.6, .3, 4), (1.5, 7.1, 12))): kubus(u, q, d, 0)
    kubus((44, .16, .5), (0, 6.9, .25), p, .04); [kubus(u, q, p, .05) for u, q in (((9.0, .4, .35), (1.5, 6.95, 3.4)), ((9.0, .4, .3), (1.5, 6.95, 10)), ((.3, .4, 6.8), (-2.8, 6.95, 6.7)), ((.3, .4, 6.8), (5.8, 6.95, 6.7)), ((.16, .25, 6.6), (1.5, 6.98, 6.7)), ((8.4, .25, .16), (1.5, 6.98, 6.7)))]
    kubus((60, 1, 40), (0, 40, 6), mat('langit luar', '#bfe0f5', 1, pijar=.75), 0); [bola(3.2, (x, 22, z), mat('daun luar', '#7fb56a', .9, pijar=.25, benjol=.6, frek=3), (1.3, 1, 1), 32, goyang=.35) for x, z in ((-5, 1.5), (0, .5), (5.5, 1.8), (10, 1))]
    g = mat('gorden', '#f2b84f', .85, sss=.2, benjol=.1, frek=20); [lembar(lambda u, v, x0=x0: (x0 + 1.9 * u, 6.55 + .16 * sin(u * 2 * pi * 4.5), 2.4 + 8.4 * v), 90, 4, g, tebal=.03) for x0 in (-4.6, 5.7)]; antara((-5.2, 6.5, 10.9), (8.2, 6.5, 10.9), .1, _baja('#8d95a4'))
    r, s, q = kayu('ranjang', '#a8703f', '#6b4123', .8, 'X', .4, .3), mat('seprai', '#fbf7ee', .9, benjol=.2, frek=6), mat('selimut', '#3f7fb8', .92, benjol=.35, frek=9, jarak=.03)
    kubus((11.6, 6.4, 1.1), (-9.2, 3.0, 1.1), r, .1); kubus((.5, 6.8, 5.0), (-15.0, 3.0, 2.5), r, .15); kubus((.4, 6.6, 2.4), (-3.4, 3.0, 1.3), r, .12); [kubus((.5, .5, 1.0), (x, y, .45), r, .05) for x in (-14.4, -3.8) for y in (.1, 5.9)]; kubus((11.2, 6.1, 1.2), (-9.2, 3.0, 2.2), s, .35); lembar(lambda u, v: (-11.6 + 8.1 * u, -.22 + 6.5 * v, 2.92 + .1 * noise.noise(Vector((u * 7, v * 6, 2))) - 1.25 * max(0, .045 - v) * 20 * .9), 90, 80, q, tebal=.16)
    for y in (1.6, 4.5): bola(1, (-13.3, y, 3.15), mat('bantal', '#fdfbf5', .9, benjol=.2, frek=5), (1.15, 1.3, .48), 40)
    kubus((3.4, 3.0, .25), (10.6, 4.6, 3.3), r, .06); [kubus((.25, .25, 3.2), (10.6 + x, 4.6 + y, 1.6), r, .03) for x in (-1.45, 1.45) for y in (-1.25, 1.25)]; bubut([(0, 0), (.75, 0), (.8, .1), (.35, .25), (.12, .4), (.12, 1.9), (0, 1.9)], _baja('#c9a35a'), (10.2, 4.8, 3.43)); bubut([(1.15, 0), (.7, 1.35), (.67, 1.35), (1.1, 0)], mat('kap lampu', '#fff0c9', .8, pijar=.5), (10.2, 4.8, 5.1), sudut=20); buku((11.5, 4.1, 3.5), (1.5, 1.1, .3), '#b8432f', .2); buku((11.5, 4.1, 3.8), (1.3, .95, .25), '#2f7f6f', -.15)
    bola(1, (3.2, .4, .02), mat('karpet kamar', '#e7dcc6', .97, benjol=.5, frek=40), (4.6, 3.2, .05), 64); matahari((-.25, -.75, -.6), 3.2, '#fff0d0', 1.2); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .55); lampu((8, -9, 11), 1300, 6, '#fff3df', (-4, 3, 2)); kamera((3.4, -16.4, 8.6), (-1.1, 3.2, 4.2), 25.5); return dict(terang=.04)
from adegan_fisika import buku

# ---------- pelajaran 8 dan 9: usaha dan hukum pertama ----------
def _tungku_dapur(x, y, api=True, s=1):
    """Satu mata kompor gas dengan lingkaran api biru; permukaannya di z = 0, dudukan pancinya di z = 1."""
    h, k = mat('besi kompor hitam', '#24272e', .5, logam=.4), mat('kuningan kompor ku', '#c9a04c', .3, logam=1); silinder(2.5, .12, (x, y, 0), mat('alas kompor ku', '#8d949f', .25, logam=1), .05); silinder(1.2, .4, (x, y, .1), k, .06); silinder(1.05, .14, (x, y, .48), h, .05)
    for i in range(4): q = pi / 4 + i * pi / 2; kubus((2.7, .18, .18), (x + 1.8 * cos(q), y + 1.8 * sin(q), .92), h, .04, (0, 0, q)); kubus((.18, .18, .95), (x + 3.05 * cos(q), y + 3.05 * sin(q), .47), h, .04, (0, 0, q))
    if api:
        luar, dalam = nyala_bahan('api kompor ku', '#2f7dff', 4.5, .8, 1.1, False), nyala_bahan('api kompor dalam', '#9fd8ff', 6, .75, 1.2)
        for i in range(30): q = 2 * pi * i / 30; d = 1.32; bola(.2, (x + d * cos(q), y + d * sin(q), .52), luar, (.7, .7, 2.0), 14, (.35 * sin(q), -.35 * cos(q), 0)); bola(.1, (x + d * cos(q), y + d * sin(q), .42), dalam, (.7, .7, 1.8), 12)
        lampu((x, y - 1.5, .8), 60, 1.5, '#5b9bff', (x, y, .5))
def f11t_tutup_panci():
    """Panci di atas kompor; tutupnya terangkat miring oleh uap yang menyembur dari celahnya."""
    _dapur('#e3e6ea', '#f3efe6', ('#5d6570', '#414852')); kubus((15, 8.6, .3), (0, .2, .1), mat('muka kompor', '#1d2027', .12, lapis=1), .12); _tungku_dapur(0, .4); _panci(0, .4, 1.05, 3.5, 3.9, '#2f7fc4', '#dff1f8', 5); _tutup(.18, .4, 5.42, 3.5, '#2f7fc4', -.13)
    for i in range(7): q = rad(-70 + 23 * i); _uap(3.4 * cos(q), .4 + 3.0 * sin(q), 5.2, 2.6, .34, 8, .2, i + 2, (.9 * cos(q), .3 * sin(q)))
    kamera((0, -17.0, 8.4), (0, .4, 4.05), 38); return dict(terang=.05)
def _paku(pos, rot, s=1, panas=0):
    """Paku 3,6 satuan: kepalanya di atas, ujungnya di (0, 0, 0). panas 0..1 membuat ujungnya berpijar."""
    b = _baja('#aeb6c3', .32)
    with Kumpul() as g:
        bubut([(0, 0), (.13, .42), (.14, .5), (.14, 3.35), (.34, 3.42), (.36, 3.5), (.3, 3.58), (0, 3.6)], b, sudut=40)
        if panas: bubut([(0, -.01), (.137, .42), (.147, .5), (.147, 1.5), (0, 1.5)], mat('paku pijar', '#ff7a2e', .5, pijar=2.2 * panas), sudut=40)
    return induk(g.isi, pos, rot, s)
def _palu_besi(pos, rot, s=1):
    with Kumpul() as g:
        b = _baja('#8d96a6', .34); antara((0, 0, -4.6), (0, 0, .5), .22, kayu('gagang palu', '#c58f56', '#8a5c30', 1, 'Z'), .17); kubus((.9, .72, .72), (0, 0, 0), b, .08); bubut([(0, 0), (.42, 0), (.46, .06), (.46, .5), (.34, .62), (.34, .95), (0, .95)], b, (-1.28, 0, 0), rot=(0, pi / 2, 0), sudut=40); profil([(.4, .34), (1.15, .12), (1.5, -.14), (1.42, -.2), (1.0, -.1), (.4, -.34)], .6, b, 0, .05)
    return induk(g.isi, pos, rot, s)
def f11t_dua_paku():
    """Dua paku yang sama panasnya: satu dipanaskan di api lilin, satu dipukul palu berkali-kali."""
    kubus((44, 14, .4), (0, 2.5, -.2), kayu('meja kerja', '#a9764a', '#6f4a2b', .5, 'X', .45, .2), .06); layar('#dcdfe6', dalam=9, z=-4); lil = mat('lilin putih', '#fbf4e2', .4, sss=.5); bubut([(0, 0), (1.5, 0), (1.6, .1), (1.6, .3), (1.3, .38), (0, .38)], _baja('#c9a35a', .3), (-5.4, .2, 0), sudut=40); bubut([(0, 0), (.72, 0), (.72, 2.5), (.62, 2.62), (.4, 2.52), (0, 2.5)], lil, (-5.4, .2, .36), sudut=50); antara((-5.4, .2, 2.8), (-5.4, .2, 3.25), .04, _karet())
    P = [(.34 * (u ** .55) * (1 - u) ** .8 * 2.1, 1.9 * u) for u in [i / 24 for i in range(25)]]; bubut(P, nyala_bahan('api lilin ku', '#ffb03a', 6, .95, .8, w2='#ffdf7a'), (-5.4, .2, 3.05), sudut=0); bubut([(a * .5, b * .45) for a, b in P], nyala_bahan('api lilin inti', '#fff3c9', 9, .9, .8), (-5.4, .15, 3.1), sudut=0); lampu((-5.4, -.8, 4.0), 90, .8, '#ffb35a', (-5.4, .2, 1))
    _paku((-5.55, .2, 4.45), (0, rad(68), 0), 1.15, 1); s = _baja('#7f8897', .35)
    for d in (-.17, .17): pipa([(-2.15, .2 + d * 1.2, 5.75 + d), (-1.3, .2 + d * .6, 6.15 + d * .8), (.5, .2 - d * .8, 6.9 - d * 1.2), (2.8, .2 - d, 7.9 - d * 3)], .11, s)
    kubus((5.6, 3.8, 1.5), (5.4, .4, .75), kayu('balok kayu', '#d3a366', '#a3743f', .7, 'X', .6), .1); _paku((4.9, .2, 1.05), (0, 0, 0), 1.0, 0); _palu_besi((4.95, .2, 6.2), (0, -1.42, 0), 1.18); k = pijar('garis pukul', '#f2a51e', 2)
    for q in (-62, -25, 25, 62): a = rad(q); antara((4.9 + .75 * sin(a), .1, 4.75 + .75 * cos(a) * .3), (4.9 + 1.5 * sin(a), .1, 4.75 + 1.25 * cos(a) * .6), .045, k)
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .5); lampu((-7, -8, 12), 1300, 4, '#fff0d8', (0, 0, 2)); lampu((10, -6, 9), 520, 5, '#dbe8ff', (2, 0, 2)); kamera((0, -17.5, 6.2), (0, .3, 3.9), 38); return dict(terang=.03)
def _botol(x, y, z=0, t=6.2, r=1.35, l=.46):
    """Botol kaca kosong berleher sempit; mulutnya di z + t dan jari-jari lehernya l."""
    bahu = [(l + (r - l) * (1 + cos(pi * i / 14)) / 2, t * (.5 + .27 * i / 14)) for i in range(15)]; d = .1; k = kaca_jernih()
    luar = [(0, 0), (r - .2, 0), (r - .05, .06), (r, .22)] + bahu + [(l, t - .42), (l + .09, t - .38), (l + .09, t - .08), (l + .04, t)]
    dalam = [(l - d, t)] + [(max(a - d, .02), b) for a, b in bahu[::-1]] + [(r - d, .3), (r - .28, .16), (0, .16)]; return bubut(luar + dalam, k, (x, y, z), sudut=50)
def _balon_karet(x, y, z, w, R=0, l=.46):
    """Balon di mulut botol. z = tinggi mulutnya, R = jari-jari balon; R = 0 berarti kempis dan terkulai."""
    m = mat('balon karet ' + w, w, .28, lapis=.6, sss=.12); bubut([(l + .1, -.62), (l + .17, -.6), (l + .17, -.5), (l + .11, -.45), (l + .1, 0), (l + .08, .12), (0, .12)], m, (x, y, z), sudut=40)
    if R: return bubut([(l + .1, -.1)] + [(max((l + .1) * (1 - u) ** 2, R * 2 * (u * (1 - u)) ** .5 * (.5 + .5 * min(1, u / .62) ** .8)), -.05 + 2.3 * R * u) for u in [(1 - cos(pi * i / 48)) / 2 for i in range(3, 48)]] + [(0, -.05 + 2.3 * R)], m, (x, y, z), sudut=0)
    o = lebur([((0, 0, -.1), (.05, 0, .55), .5, .42), ((.05, 0, .55), (.55, 0, .95), .42, .4), ((.55, 0, .95), (1.1, 0, .55), .4, .46), ((1.1, 0, .55), (1.3, 0, -.75), .46, .6)], m, .05, 8); o.location = (x, y, z); o.scale = (1, .62, 1); return o
def f11t_balon_botol():
    """Botol yang mulutnya ditutup balon: di meja balonnya kempis, di mangkuk air hangat balonnya berdiri."""
    _dapur('#e6e2ea', '#f4eef2', ('#b98a5c', '#80573a')); _botol(-4.6, .2); _balon_karet(-4.6, .2, 6.2, '#e2392f'); m = mat('mangkuk porselen', '#fbfaf5', .16, lapis=.8, sss=.1); b = mat('garis mangkuk', '#2f6fd0', .2, lapis=.8); x = 4.3
    P = [(0, 0), (1.7, 0), (1.75, .25)] + [(1.75 + 1.85 * sin(q), .25 + 2.35 * (1 - cos(q))) for q in [pi / 2 * i / 14 for i in range(1, 15)]]; bubut(P + [(3.56, 2.72), (3.46, 2.66)] + [(max(a - .16, 0), c + .1) for a, c in P[::-1][:-2]] + [(0, .3)], m, (x, .2, 0), sudut=50); bubut([(3.55, 2.2), (3.63, 2.25), (3.64, 2.42), (3.61, 2.47)], b, (x, .2, 0), sudut=40)
    silinder(3.36, .05, (x, .2, 2.12), cairan('air hangat', '#bfe4f3', .5), .01); _botol(x, .2, .32); _balon_karet(x, .2, 6.52, '#e2392f', 1.75); [_uap(x + d, .2 + e, 2.3, 3.2, .3, 8, .14, i + 4) for i, (d, e) in enumerate(((-2.4, -.4), (2.3, .2), (-1.9, 1.2), (2.0, -1.4)))]
    kamera((0, -19.5, 8.6), (0, .3, 4.9), 34); return dict(terang=.04)

# ---------- pelajaran 10: empat proses dasar ----------
def _beban_besi(z, n=1, u=1):
    b = mat('besi beban', '#6d7789', .42, logam=.75, benjol=.08, frek=20)
    for i in range(n): bubut([(0, 0), (2.5 * u, 0), (2.6 * u, .1), (2.6 * u, 1.5), (2.5 * u, 1.6), (0, 1.6)], b, (0, 0, z + 1.62 * i), sudut=35)
    bubut([(0, 0), (.6, 0), (.6, .3), (.95, .55), (.8, .9), (0, 1.0)], b, (0, 0, z + 1.62 * n - .02), sudut=50)
def _gas_silinder(pos, h, s, w, pekat=.3, tambah=None):
    """Silinder kaca bertorak berisi gas berwarna; tambah() menaruh perlengkapan dalam satuan yang sama (jari-jari 5,5)."""
    with Kumpul() as g:
        _silinder_kaca(); _torak(0, h); silinder(JARI - .05, h - .05, (0, 0, .03), mat('gas ' + w, w, .6, alfa=pekat), .01)
        if tambah: tambah()
    return induk(g.isi, pos, (0, 0, 0), s)
def _tungku_lab(x, y, s, api=True):
    """Tungku laboratorium dengan kaki tiga di atasnya; dudukannya di z = 7 s."""
    with Kumpul() as g:
        b, d = _baja('#8d95a4', .35), mat('besi tungku', '#2f343f', .5, logam=.5); bubut([(0, 0), (4.0, 0), (4.2, .2), (4.2, .6), (0, .8)], d, sudut=35); bubut([(0, .8), (1.0, .8), (1.0, 1.9), (3.7, 2.4), (3.9, 2.6), (3.9, 3.1), (3.6, 3.3), (0, 3.3)], b, sudut=35); antara((1.0, -.8, 1.3), (5.6, -.8, 1.3), .22, d); bola(.55, (5.8, -.8, 1.3), _cat('#d9493a'))
        pipa([(6.3 * cos(2 * pi * i / 40), 6.3 * sin(2 * pi * i / 40), 6.75) for i in range(40)], .24, d, True); [antara((6.3 * cos(q), 6.3 * sin(q), 6.75), (7.0 * cos(q), 7.0 * sin(q), 0), .24, d) for q in (rad(-30), rad(90), rad(210))]; [antara((-6.2, y_, 6.75), (6.2, y_, 6.75), .13, d) for y_ in (-2.2, 0, 2.2)]
        if api:
            luar, dalam = nyala_bahan('api tungku', '#2f7dff', 3.2, .85, 1.0, False), nyala_bahan('api tungku dalam', '#a9dcff', 5, .8, 1.1)
            for i in range(20): q = 2 * pi * i / 20; bola(.42, (3.3 * cos(q), 3.3 * sin(q), 4.2), luar, (.75, .75, 2.4), 14); bola(.2, (3.3 * cos(q), 3.3 * sin(q), 3.8), dalam, (.7, .7, 2), 12)
    if api: lampu((x, y - 1.2, 4 * s), 40, .8, '#6aa5ff', (x, y, 5 * s))
    return induk(g.isi, (x, y, 0), (0, 0, 0), s)
def f11t_empat_silinder():
    """Empat silinder berisi gas yang sama: beban tetap, torak dikunci, di dalam bak air, dan dibungkus busa."""
    s = .35; kubus((60, 15, .5), (0, 2, -.25), kayu('meja empat', '#b98a5c', '#80573a', .5, 'X', .4, .3), .08); layar('#d9e2ec', dalam=10, z=-5); alas = 7.4 * s; kk = kayu('balok empat', '#d7ab72', '#a77a48', .7, 'X', .55); m = _cat('#d9382c', .3)
    _tungku_lab(-8.5, .6, s); _gas_silinder((-8.5, .6, alas), 9.6, s, '#f2602c', .34, lambda: _beban_besi(9.6 + 10.05, 1))
    _tungku_lab(-2.85, .6, s)
    def kunci():
        kubus((15.4, 1.5, 1.1), (0, 0, 17.6), m, .15); [kubus((1.1, 1.5, 18.6), (d * 7.2, 0, 8.3), m, .15) for d in (-1, 1)]; [kubus((2.0, 1.5, .8), (d * 6.6, 0, -1.3), m, .12) for d in (-1, 1)]; antara((0, 0, 15.0), (0, 0, 19.6), .55, _baja('#c9d0da', .25)); antara((-1.9, 0, 19.6), (1.9, 0, 19.6), .34, _baja('#c9d0da', .25))
    _gas_silinder((-2.85, .6, alas), 4.6, s, '#e0508a', .36, kunci)
    kubus((5.4, 4.6, alas - 1.55 * s), (2.85, .6, (alas - 1.55 * s) / 2), kk, .08)
    def bak():
        k = kaca_jernih(); [kubus(u, p, k, .05) for u, p in (((15.4, .3, 13.4), (0, -6.6, 5.4)), ((15.4, .3, 13.4), (0, 6.6, 5.4)), ((.3, 13.2, 13.4), (-7.6, 0, 5.4)), ((.3, 13.2, 13.4), (7.6, 0, 5.4)), ((15.4, 13.4, .3), (0, 0, -1.35)))]
        kubus((14.9, 12.9, 11.0), (0, 0, 4.35), cairan('air bak', '#8fd0ea', .26), .05); pipa([(x_, y_, 12.1) for x_, y_ in ((-7.7, -6.7), (7.7, -6.7), (7.7, 6.7), (-7.7, 6.7))], .16, _baja('#aeb6c3'), True, jenis='POLY'); antara((6.6, -5.6, .8), (6.9, -5.6, 16.6), .42, mat('termometer empat', '#f4f6f8', .2, lapis=.8)); antara((6.61, -6.02, .8), (6.78, -6.02, 9.6), .16, mat('raksa merah', '#d8362b', .3)); bola(.62, (6.6, -5.6, .7), mat('raksa merah', '#d8362b', .3))
    _gas_silinder((2.85, .6, alas), 9.6, s, '#8a6be0', .34, bak)
    kubus((5.4, 4.6, alas - 2.6 * s), (8.6, .6, (alas - 2.6 * s) / 2), kk, .08)
    def busa(): b = mat('busa putih', '#fbf3dc', .9, benjol=.5, frek=9, jarak=.05); bubut([(6.7, -1.2), (8.6, -1.2), (8.6, 15.0), (6.7, 15.0), (6.7, -1.2)], b, a0=rad(-90 + 52), a1=rad(270 - 52), sudut=40); bubut([(0, -2.5), (8.6, -2.5), (8.6, -1.2), (0, -1.2)], b, sudut=40)
    _gas_silinder((8.6, .6, alas), 9.6, s, '#2f86ea', .36, busa)
    p, h = mat('kartu empat', '#fdfcf7', .7), mat('tinta kartu', '#1b2140', .6)
    for x, t in ((-8.5, 'p tetap'), (-2.85, 'V tetap'), (2.85, 'T tetap'), (8.6, 'Q = 0')): kubus((4.3, .12, 1.35), (x, -3.6, .66), p, .05, (-.25, 0, 0)); _tulis(t, 1.02, (x, -3.7, .64), h, (pi / 2 - .25, 0, 0))
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .55); lampu((-8, -9, 13), 1500, 4.5, '#fff0d8', (-2, 0, 3)); lampu((11, -8, 10), 700, 5, '#dbe8ff', (3, 0, 3)); kamera((0, -26, 8.8), (0, .4, 4.5), 35.5); return dict(terang=.04)

# ---------- pelajaran 11: gobek api dan awan di puncak gunung ----------
GB = (.8, 1.45, 8.0, .8)   # gobek: jari-jari lubang, jari-jari luar, panjang, tebal dasar
def _gobek_tabung(belah=0):
    """Tabung gobek berdiri di z = 0, terbuat dari kayu berukir. belah = setengah sudut (derajat) bagian depan yang dibuang."""
    i, r, t, d = GB; k = kayu('kayu gobek', '#9a5b32', '#5a3019', 1.2, 'Z', .35, .4); P = [(0, 0), (r * .8, 0), (r * 1.12, .12), (r * 1.12, .5), (r * .92, .66), (r * .9, 1.0), (r, 1.15)] + [(r * (1 - .03 * (1 - abs(2 * u - 1))), 1.15 + (t - 2.0) * u) for u in [j / 8 for j in range(9)]] + [(r * .93, t - .72), (r * 1.06, t - .6), (r * 1.06, t - .12), (r * .98, t), (i + .06, t), (i, t - .08), (i, d), (0, d)]
    bubut(P, k, a0=rad(-90 + belah) if belah else 0, a1=rad(270 - belah) if belah else 2 * pi, sudut=35)
    if not belah: q = _baja('#c9a35a', .3); [bubut([(r * 1.07, z), (r * 1.1, z + .06), (r * 1.07, z + .12)], q) for z in (t - .5, t - .32)]
def _gobek_torak(panas=0):
    """Batang gobek; ujungnya yang berisi serabut di z = 0, pegangannya di atas."""
    i, r, t, d = GB; k = kayu('kayu gobek muda', '#c08a55', '#7d4e2a', 1.2, 'Z', .35, .4); s = mat('benang gobek', '#e9dcc0', .8); bubut([(i * .45, .1), (i * .45, 0), (i * .8, 0), (i * .9, .08), (i * .9, 7.3), (i * 1.5, 7.45), (r * 1.05, 7.7), (r * 1.1, 8.1), (r * .95, 8.5), (r * .5, 8.75), (0, 8.8)], k, sudut=40); [pipa([(i * .93 * cos(2 * pi * j / 30), i * .93 * sin(2 * pi * j / 30), z) for j in range(30)], .07, s, True) for z in (.42, .55, .68, .81)]
    a = random.Random(3); f = mat('serabut gobek' + ('' if not panas else ' pijar'), '#5d3b22' if not panas else '#ff7a2a', .95, pijar=2.6 * panas); [bola(.13, (a.uniform(-.24, .24), a.uniform(-.24, .24), a.uniform(-.02, .14)), f, (1, 1, .8), 12, goyang=.4) for _ in range(16)]
def _mendatar(fn, x, *o, **q):
    with Kumpul() as g: fn(*o, **q)
    return induk(g.isi, (x, 0, 0), (0, pi / 2, 0))
def f11t_gobek_tabung(): _mendatar(_gobek_tabung, -4, 64); return _selesai(8.4, 8, (0, 0, 0), .05)
def f11t_gobek_torak(): _mendatar(_gobek_torak, -4.4); return _selesai(9.0, 8, (0, 0, 0), .05)
def f11t_gobek_api():
    """Gobek api di atas meja bambu: tabungnya berdiri, batangnya baru dicabut, dan serabut di ujungnya membara."""
    k = [kayu(f'bilah {i}', w, '#8d6336', .8, 'X', .4, .35) for i, w in enumerate(('#cf9f63', '#c4935a', '#d6a96e'))]; [kubus((44, 1.5, .5), (0, -5.6 + 1.56 * i, -.25), k[i % 3], .16) for i in range(12)]; b = random.Random(8); w_ = [[kayu(f'gedek {q}{u}', c, campur(c, '#8a6a3f', .5), 1.1, q, .55, .1) for u, c in enumerate(('#e6d2a6', '#d9c08c', '#eedcb6'))] for q in 'XZ']
    for u in range(-16, 17):
        for v in range(0, 11): q = (u + v) % 2; kubus((1.62, .12, 1.5) if q else (1.5, .12, 1.62), (1.6 * u, 8.5 + (.05 if q else 0), .8 + 1.6 * v), b.choice(w_[q]), .05)
    with Kumpul() as g: _gobek_tabung()
    induk(g.isi, (-5.6, .3, 0), (0, 0, .4), .92)
    with Kumpul() as g: _gobek_torak(1)
    induk(g.isi, (-1.3, -1.9, 4.6), (0, rad(97), rad(36)), .95); kubus((1.7, 1.9, 3.15), (3.6, 1.65, 1.57), kayu('ganjal', '#8c5a33', '#5a371e', 1, 'Z', .4), .12, (0, 0, .6)); lampu((-2.6, -3.4, 4.4), 60, .5, '#ff8a3a', (-1.6, -1.9, 4.4)); [setattr(o, 'visible_shadow', False) for o in kepulan(-1.55, -2.1, 5.0, 5.4, .22, '#e9edf2', 24, (-.14, 0), .16, 4)]
    a = random.Random(6); f = [mat(f'ijuk {i}', w, .9) for i, w in enumerate(('#8a6238', '#b98d57', '#6d4a2a', '#d3ad76'))]
    for i in range(230): q, r = a.uniform(0, 2 * pi), 2.1 * a.random() ** .5; c = a.uniform(0, 2 * pi); l = a.uniform(.7, 1.5); h = .15 + .75 * (1 - (r / 2.1) ** 2) * a.random(); p = (-1.9 + r * cos(q), -1.9 + .75 * r * sin(q), h); pipa([(p[0] - l * cos(c), p[1] - l * sin(c), h * .7), (p[0], p[1], h + a.uniform(.05, .35)), (p[0] + l * cos(c + .4), p[1] + l * sin(c + .4), h * .6)], .028, a.choice(f), sisi=2)
    langit([(-1, '#3a3226'), (0, '#c9b28d'), (1, '#e9edf2')], .42); lampu((-8, -9, 12), 1500, 3.5, '#ffe2b4', (-1, 0, 2)); lampu((10, -5, 8), 520, 4, '#cfe0ff', (0, 0, 3)); kamera((0, -20, 7.6), (-.3, 0, 3.7), 36, .35, (-1.3, -1.9, 4.6)); return dict(terang=.02)
def f11t_awan_gunung():
    """Gunung api dengan awan topi di puncaknya, dilihat dari sawah di pagi hari."""
    from adegan_hayati import _gunung
    a = random.Random(2); kubus((260, 200, .2), (0, 90, -.1), mat('sawah', '#86b34f', .95, ragam=.5, gelap='#5f9340', frek=1.1, benjol=.4), 0); t = mat('pematang', '#6f8a3e', .95, ragam=.4, frek=4); [antara((-60, 4 + 5.5 * i ** 1.25, 0), (60, 4 + 5.5 * i ** 1.25 + a.uniform(-1.5, 1.5), 0), .28, t) for i in range(12)]; [antara((x, 0, 0), (x * 2.4, 90, 0), .22, t) for x in (-22, -9, 7, 20)]
    _gunung(0, 120, 62, 44, '#5f7f78', -1, 4); _gunung(-78, 175, 60, 26, '#8aa3b8', -2, 6); _gunung(86, 180, 66, 30, '#93abc0', -2, 9); [pohon(x, y, 0, u) for x, y, u in ((-19, 34, 3), (-14.5, 36, 2.6), (17, 35, 3.1), (22.5, 38, 3.4), (28, 42, 3))]
    m = mat('awan topi', '#ffffff', 1, sss=.35, pijar=.12); [bola(1, (dx, 112, 37.5 + z), m, (r, r * .8, h), 64, goyang=.06, frek=3) for dx, z, r, h in ((0, 0, 21, 3.4), (.8, 2.4, 16.5, 3.0), (-.6, 4.8, 11.5, 2.6), (.4, 6.8, 6.5, 1.8))]
    _siang((.6, .45, -.6), 3.4, .8); kamera((0, -26, 5.2), (0, 30, 12.0), 33); return dict(terang=.03)

# ---------- pelajaran 12: kapasitas kalor gas ----------
def _rangka_kunci():
    """Rangka merah bersekrup yang menahan piring torak setinggi 4,6 (satuan silinder)."""
    m = _cat('#d9382c', .3); s = _baja('#c9d0da', .25); kubus((15.4, 1.5, 1.1), (0, 0, 17.6), m, .15); [kubus((1.1, 1.5, 18.6), (d * 7.2, 0, 8.3), m, .15) for d in (-1, 1)]; [kubus((2.0, 1.5, .8), (d * 6.6, 0, -1.3), m, .12) for d in (-1, 1)]; antara((0, 0, 15.0), (0, 0, 19.6), .55, s); antara((-1.9, 0, 19.6), (1.9, 0, 19.6), .34, s)
def _termometer_berdiri(x, y, t=6.2, isi=.4):
    """Termometer kaca besar pada papan skala putih."""
    r = mat('raksa merah', '#d8362b', .3); kubus((1.15, .16, t), (x, y + .16, t / 2 + .25), mat('papan termometer', '#fdfcf7', .5, lapis=.3), .06); kubus((1.7, .9, .25), (x, y + .1, .12), kayu('kaki termometer', '#8c5a33', '#5a371e', 1), .05); g = mat('garis termometer', '#2a3040', .6)
    [kubus((.3 if i % 5 else .5, .02, .035), (x + .36 - (.1 if i % 5 else 0), y + .07, .95 + (t - 1.4) * i / 20), g, 0) for i in range(21)]; antara((x - .1, y, .75), (x - .1, y, t - .1), .13, kaca_jernih()); antara((x - .1, y - .02, .7), (x - .1, y - .02, .95 + (t - 1.4) * isi), .075, r); bola(.2, (x - .1, y, .68), r, seg=24)
def f11t_dua_silinder():
    """Dua silinder berisi gas yang sama di atas dua tungku yang sama; torak kiri dikunci, torak kanan bebas."""
    s = .42; alas = 7.4 * s; kubus((60, 15, .5), (0, 2, -.25), kayu('meja empat', '#b98a5c', '#80573a', .5, 'X', .4, .3), .08); layar('#e4ddd2', dalam=10, z=-5)
    for x, f in ((-5.6, _rangka_kunci), (3.8, None)): _tungku_lab(x, .6, s); _gas_silinder((x, .6, alas), 4.6, s, '#8a6be0', .36, f); _termometer_berdiri(x + 4.5, .2, 7.4, .34)
    p, h = mat('kartu empat', '#fdfcf7', .7), mat('tinta kartu', '#1b2140', .6)
    for x, t in ((-5.6, 'torak dikunci'), (3.8, 'torak bebas')): kubus((6.0, .12, 1.3), (x, -3.8, .64), p, .05, (-.25, 0, 0)); _tulis(t, .92, (x, -3.9, .62), h, (pi / 2 - .25, 0, 0))
    langit([(-1, '#c9cfdd'), (0, '#f4f1ec'), (1, '#e6efff')], .55); lampu((-8, -9, 13), 1500, 4.5, '#fff0d8', (-2, 0, 3)); lampu((11, -8, 10), 700, 5, '#dbe8ff', (3, 0, 3)); kamera((.3, -25, 8.6), (.3, .4, 5.0), 34.5); return dict(terang=.04)

# ---------- pelajaran 13: mesin kalor ----------
def f11t_pltu_pantai():
    """Pembangkit listrik tenaga uap di tepi laut: gedung ketel, cerobong, timbunan batu bara, kapal tongkang, dan saluran air laut."""
    from adegan_hayati import _laut, _gunung
    from adegan_energi import _awan
    a = random.Random(4); _laut('#3f93c4', 0, -.6); r = mat('tanah pltu', '#a8b56e', .95, ragam=.4, gelap='#7d9150', frek=1.2); kubus((200, 90, 1.6), (0, 47, -.5), r, .2); b = mat('beton pltu', '#c9c8c0', .85, benjol=.2, frek=10); kubus((200, 1.2, 1.9), (0, 1.8, -.55), b, .08); kubus((46, 20, .14), (0, 14, .34), mat('pelataran', '#bdbbb1', .9, benjol=.1, frek=8), .02)
    d, e, h, p = mat('dinding ketel', '#dfe5ea', .6), mat('dinding turbin', '#c5d3dd', .6), mat('baja pltu', '#6d7a8c', .5, logam=.4), mat('strip pltu', '#2f6fb0', .5)
    kubus((8, 8, 15), (-3.2, 15, 7.9), d, .08); kubus((8.1, 8.1, 1.2), (-3.2, 15, 13.2), p, .05); [kubus((.3, .3, 15), (-3.2 + u * 4.05, 15 - 4.05, 7.9), h, .02) for u in (-1, -.5, 0, .5, 1)]; [kubus((8.2, .16, .22), (-3.2, 10.9, z), h, .02) for z in (3.4, 6.4, 9.4)]; kubus((6, 6, 3), (-3.2, 15, 16.8), d, .08)
    kubus((17, 8, 7), (9.6, 13.6, 3.9), e, .08); kubus((17.4, 8.4, .5), (9.6, 13.6, 7.6), h, .05); j = mat('jendela pltu', '#7fb4d0', .15, lapis=.8); [kubus((1.5, .12, 3.0), (2.8 + 2.0 * i, 9.56, 4.9), j, .03) for i in range(8)]
    for x in (-10.4, -14.6):
        bubut([(0, 0), (1.35, 0), (.85, 25), (.98, 25), (.98, 25.7), (.62, 25.7), (.62, 25)], mat('cerobong pltu', '#eceae4', .8), (x, 18, .3)); [bubut([(.93 + .02 * (25 - z), z), (.97 + .02 * (25 - z), z + .1), (.93 + .02 * (25 - z), z + 1.5)], mat('gelang merah', '#d2453a', .7), (x, 18, .3)) for z in (18.5, 22)]
        kepulan(x, 18, 26.4, 9, 1.0, '#ffffff', 13, (1.15, .2), .34, int(-x))
    k = mat('batu bara', '#26272b', .8, benjol=.9, frek=5); [bola(1, (x, y, .2), k, (s * 2.0, s * 1.6, s), 40, goyang=.25, frek=4) for x, y, s in ((-24, 15, 3.0), (-30, 17, 3.4), (-19.5, 12, 2.1))]; antara((-20, 13, 1.5), (-7.2, 15, 12.6), .55, h); [antara((-15.6, 13.7, 5.3), (-15.6 + q, 13.7, .3), .14, h) for q in (-.8, .8)]
    pi_ = mat('pipa laut', '#4d9a6c', .4, lapis=.4); [pipa([(x, 9.3, 1.3), (x, 5, 1.3), (x, 2.4, 1.2), (x, .4, .4), (x, -.8, -1.2)], .62, w) for x, w in ((6.2, mat('pipa masuk', '#2f7fd0', .4, lapis=.4)), (13.0, mat('pipa keluar', '#e07b2f', .4, lapis=.4)))]; [setattr(o, 'visible_shadow', False) for i in range(4) for o in (_uap(13 + a.uniform(-1.3, 1.3), -2.2 + a.uniform(-1, 1), -.3, 2.2, .3, 6, .14, i + 20) or []) if o]
    for x in (22, 29, 36): [antara((x + u * 1.5, 24 + v * 1.5, 0), (x + u * .25, 24 + v * .25, 14), .12, h) for u in (-1, 1) for v in (-1, 1)]; [antara((x - w, 24, z), (x + w, 24, z), .11, h) for z, w in ((10, 2.7), (12.2, 2.0))]
    [pipa([(18 + 7 * i + (11 if i < 1 else 0) * 0, 24, 12.0) if q == 0 else (18 + 7 * i + 7 * q, 24, 12.0 - 1.4 * (1 - (2 * q - 1) ** 2)) for q in (0, .25, .5, .75, 1)], .05, _karet()) for i in range(0, 4)]
    with Kumpul() as g: profil([(-8, 1.5), (8, 1.5), (7.2, -.6), (-7.2, -.6)], 5, mat('tongkang', '#7a3b2f', .7), 0, .06); [bola(1, (x, 0, 1.3), k, (2.4, 2.0, 1.3), 32, goyang=.25, frek=4) for x in (-5, -1.2, 2.6)]; kubus((1.6, 3, 2.6), (6.4, 0, 2.6), mat('anjungan tongkang', '#f4f5f7', .5), .08)
    induk(g.isi, (-14.5, -6.5, -.35), (0, 0, .1), .8); [pohon(x, y, .3, u) for x, y, u in ((23.5, 8, 2.4), (28, 9, 2.8), (-38, 9, 3.0), (33.5, 7.5, 2.5), (21, 21, 3))]; _gunung(-30, 130, 60, 22, '#8aa7b4', -1, 7); _gunung(50, 150, 70, 26, '#98b2c0', -1, 5); _awan(26, 70, 34, 5.5, '#ffffff', 3); _awan(-66, 80, 33, 6, '#ffffff', 5)
    _siang((.5, .55, -.65), 3.2, .8); kamera((1.0, -36, 11.5), (-1.0, 12, 9.6), 24.5); return dict(terang=.03)

# ---------- pelajaran 14: hukum kedua ----------
def _pasir_istana(): return mat('pasir istana', '#dcb879', .95, benjol=.5, frek=46, jarak=.02, ragam=.16, gelap='#c39c5c', frek2=3)
MENARA = [(-2.75, -1.7), (2.75, -1.7), (-2.75, 1.7), (2.75, 1.7)]   # letak keempat menara sudut istana pasir
def _bendera(p, rot, w='#e0412f'):
    with Kumpul() as g: antara((0, 0, 0), (0, 0, 1.9), .045, kayu('tusuk bendera', '#d9b27c', '#a87c48', .6, 'Z')); lempeng([(0, 0), (1.25, .38), (0, .8)], .03, mat('kertas bendera ' + w, w, .7), (.03, 0, 1.08), (pi / 2, 0, 0), tumpul=.005)
    return induk(g.isi, p, rot)
def _istana_pasir(p, s=1):
    """Istana pasir utuh: tembok bergerigi, empat menara sudut, dan satu menara tinggi berbendera."""
    m, d = _pasir_istana(), mat('pintu istana', '#8a6636', .95, benjol=.4, frek=40, jarak=.02)
    with Kumpul() as g:
        o = bubut([(0, 0), (4.9, 0), (4.5, .16), (3.9, .3), (0, .34)], m, sudut=30); o.scale = (1, .78, 1); kubus((5.4, 3.3, 2.0), (0, 0, 1.2), m, .1)
        for x, y, ux in [(-2.0 + .8 * i, -1.5, 1) for i in range(6)] + [(-2.0 + .8 * i, 1.5, 1) for i in range(6)]: kubus((.44, .34, .42), (x, y, 2.38), m, .06)
        for x, y in MENARA:
            bubut([(0, 0), (1.08, 0), (1.0, .5), (.86, 3.0), (1.0, 3.12), (1.0, 3.35), (0, 3.35)], m, (x, y, 0), sudut=30); [kubus((.34, .26, .4), (x + .84 * cos(a), y + .84 * sin(a), 3.5), m, .05, (0, 0, a + pi / 2)) for a in [2 * pi * i / 8 for i in range(8)]]
        bubut([(0, 1.5), (1.25, 1.5), (1.1, 4.5), (1.32, 4.62), (1.32, 4.85), (0, 4.85)], m, (0, .3, 0), sudut=30); [kubus((.4, .3, .42), (1.13 * cos(a), .3 + 1.13 * sin(a), 5.02), m, .05, (0, 0, a + pi / 2)) for a in [2 * pi * i / 9 for i in range(9)]]; bubut([(0, 4.85), (.78, 4.85), (0, 6.5)], m, (0, .3, 0), sudut=30)
        cakram(0, -1.67, 1.02, .52, .06, d, .02); kubus((1.04, .06, .82), (0, -1.65, .62), d, .02); [kubus((.3, .05, .5), (x, -1.66, 1.55), d, .05) for x in (-1.35, 1.35)]; kubus((.32, .06, .6), (0, -.83, 3.4), d, .05); _bendera((0, .3, 6.35), (0, .06, 0))
    return induk(g.isi, p, (0, 0, 0), s)
def _istana_runtuh(p, s=1):
    """Istana yang sama setelah berkali-kali kena ombak: tinggal gundukan dengan sisa menara yang membulat."""
    def f(u, v):
        x, y = 5.6 * v * cos(2 * pi * u), 4.3 * v * sin(2 * pi * u); q = x * x / 11.5 + y * y / 6.4; z = 1.35 * math.exp(-q ** 1.5) + .34 * math.exp(-(q / 2.0) ** 3) - .5 * max(0, v - .86) / .14
        for i, (a, b) in enumerate(MENARA): z += (.95, .55, .7, .85)[i] * math.exp(-(((x - a) ** 2 + (y - b) ** 2) / .75) ** 1.4)
        z += 1.35 * math.exp(-(((x - .15) ** 2 + (y - .3) ** 2) / 1.25) ** 1.3); return x, y, z + .16 * min(1, z) * noise.noise(Vector((x * 1.1, y * 1.1, 3))) + .05 * min(1, z) * noise.noise(Vector((x * 4, y * 4, 7)))
    with Kumpul() as g: lembar(f, 300, 150, _pasir_istana()); _bendera((1.6, -3.0, .5), (0, 1.36, -.45)); [bola(r, (x, y, r * .5), _pasir_istana(), (1.2, 1, .8), 24, goyang=.4) for x, y, r in ((-3.9, -2.5, .34), (-1.2, -3.0, .26), (3.9, -1.9, .3), (4.4, .2, .22), (-4.6, -.6, .24))]
    return induk(g.isi, p, (0, 0, 0), s)
def f11t_istana_pasir():
    """Istana pasir yang sama, sebelum dan sesudah kena ombak."""
    from adegan_hayati import _laut, _gunung
    from adegan_energi import _awan
    pantai = mat('pasir pantai istana', '#ecd3a0', .95, benjol=.4, frek=30, jarak=.03, ragam=.2, gelap='#dcbf86', frek2=.7); lembar(lambda u, v: (-32 + 64 * u, -14 + 27 * v, .05 * noise.noise(Vector((u * 26, v * 12, 1))) - .02 * max(0, v * 27 - 14) ** 1.5), 200, 90, pantai); _laut('#3f9fc6', 12, -.34); _gunung(-24, 95, 34, 11, '#8fb0b8', -1, 4); _awan(17, 60, 21, 4.4, '#ffffff', 3); _awan(-15, 64, 24, 3.6, '#ffffff', 6)
    tepi = lambda x: 9.4 - 13.4 / (1 + math.exp(-(x - 1.2) * 2.2)) + .5 * noise.noise(Vector((x * .55, 2, 1))) + .22 * noise.noise(Vector((x * 1.7, 5, 1))); X = [-32 + 64 * i / 260 for i in range(261)]
    lembar(lambda u, v: (-32 + 64 * u, tepi(-32 + 64 * u) + (14 - tepi(-32 + 64 * u)) * v, .16 + .03 * noise.noise(Vector((u * 40, v * 14, 2)))), 260, 40, mat('air ombak', '#7cc6dd', .08, lapis=1, alfa=.72, benjol=.35, frek=2.2, jarak=.05)); b = mat('buih ombak', '#ffffff', .85, benjol=.8, frek=9, jarak=.05); a = random.Random(3)
    pipa([(x, tepi(x), .15) for x in X], .15, b, ujung=lambda q: .8 + .5 * noise.noise(Vector((q * 60, 0, 0)))); [bola(a.uniform(.1, .26), (x + a.uniform(-.2, .2), tepi(x) + a.uniform(.1, 1.0), .16), b, (1.8, 1, .4), 16, goyang=.4) for x in [-14 + 34 * i / 130 for i in range(130)]]
    _istana_pasir((-5.9, -.4, 0), 1.06); _istana_runtuh((6.6, .3, .04), 1.06); r = mat('ember mainan', '#d9493a', .35, lapis=.6)
    with Kumpul() as g: bubut([(0, 0), (.95, 0), (1.25, 2.1), (1.38, 2.12), (1.38, 2.28), (1.2, 2.28), (.88, .12), (0, .12)], r, sudut=35); pipa([(1.3 * cos(pi * i / 16), .3 + .9 * sin(pi * i / 16), 2.1 - .55 * sin(pi * i / 16)) for i in range(17)], .06, mat('gagang ember', '#f5f6f8', .4))
    induk(g.isi, (-11.9, -4.3, 1.0), (1.42, .1, .75), .8); _siang((.5, .55, -.62), 3.2, .8); kamera((0, -24.0, 10.2), (0, .6, 2.55), 32); return dict(terang=.04)

# ---------- pelajaran 15: siklus Carnot dan cerita penemuannya ----------
def _roda_loko(x, y, z, r, w='#b8332a', jari=10):
    """Roda lokomotif berjari-jari r di bidang xz, sisi depannya menghadap -y."""
    b, m = _baja('#aeb5c0', .35), mat('cat roda loko', w, .5, lapis=.3); bubut([(r * .8, -.12), (r * .97, -.12), (r, -.06), (r, .14), (r * 1.08, .18), (r * 1.08, .24), (r * .8, .24)], b, (x, y, z), rot=(-pi / 2, 0, 0), sudut=35); pipa([(x + r * .8 * cos(2 * pi * i / 40), y, z + r * .8 * sin(2 * pi * i / 40)) for i in range(40)], .07 * r / .85, m, True)
    [antara((x, y, z), (x + r * .8 * cos(a), y, z + r * .8 * sin(a)), .05 * r / .85, m) for a in [2 * pi * i / jari for i in range(jari)]]; cakram(x, y - .12, z, .2 * r / .85, .28, m, .03)
def _lokomotif(p, s=1, putar=0):
    """Lokomotif uap kecil menghadap kanan, panjangnya kira-kira 9 satuan; rodanya menyentuh z = 0."""
    h, k, g, d, m, r = _cat('#2c7a52', .3), mat('kotak asap', '#23262d', .5, logam=.4), mat('kuningan loko', '#d3a243', .22, logam=1), _baja('#8d95a3', .35), mat('merah loko', '#b8332a', .45, lapis=.4), mat('rangka loko', '#2b2f38', .55)
    with Kumpul() as q:
        kubus((8.7, 1.5, .4), (.15, 0, 1.45), r, .06); kubus((.3, 2.7, .62), (4.6, 0, 1.45), m, .05);
        silinder(.98, 5.3, (-1.75, 0, 2.75), h, .04, (0, pi / 2, 0)); [silinder(1.0, .1, (x, 0, 2.75), g, .02, (0, pi / 2, 0)) for x in (-1.6, .1, 1.8, 3.45)]; silinder(1.04, 1.0, (3.55, 0, 2.75), k, .06, (0, pi / 2, 0)); silinder(.82, .12, (4.55, 0, 2.75), k, .05, (0, pi / 2, 0)); silinder(.14, .1, (4.66, 0, 2.75), g, .02, (0, pi / 2, 0))
        bubut([(0, 0), (.42, 0), (.34, .14), (.32, .7), (.62, 1.25), (.66, 1.5), (.5, 1.72), (.36, 1.78), (.36, 1.4), (0, 1.4)], k, (4.05, 0, 3.6), sudut=40); bubut([(.62, 0), (.52, .12), (.5, .5), (.38, .78), (0, .9)], g, (1.0, 0, 3.6), sudut=60); bubut([(.5, 0), (.42, .1), (.4, .42), (.26, .6), (0, .66)], h, (2.5, 0, 3.62), sudut=60); bubut([(0, 0), (.1, 0), (.1, .5), (.17, .62), (.1, .8), (0, .82)], g, (-.6, 0, 3.7), sudut=40)
        kubus((.34, .5, .5), (4.5, 0, 4.05), k, .06); silinder(.2, .08, (4.66, 0, 4.05), mat('kaca lampu loko', '#fff3c8', .1, pijar=.9), .02, (0, pi / 2, 0))
        for y in (-1.15, 1.15):
            kubus((2.2, .1, 1.35), (-2.85, y, 2.3), h, .03); kubus((2.2, .12, .12), (-2.85, y, 3.0), g, .02); [kubus((.14, .1, 1.35), (x, y, 3.65), h, .02) for x in (-3.88, -2.85, -1.82)]
            kubus((6.0, .5, .1), (1.4, y * 1.02, 1.95), r, .02); silinder(.4, 1.25, (3.0, y * 1.12, 1.12), h, .05, (0, pi / 2, 0)); silinder(.43, .1, (2.98, y * 1.12, 1.12), g, .02, (0, pi / 2, 0)); silinder(.43, .1, (4.2, y * 1.12, 1.12), g, .02, (0, pi / 2, 0))
            for x in (-2.2, -.35, 1.5): _roda_loko(x, y * .82, .92, .84)
            e = -.22 if y < 0 else .22; antara((-2.2 + .34, y * .82 + e, .7), (1.5 + .34, y * .82 + e, .7), .085, d); antara((-.35 + .34, y * .82 + e * 1.5, .7), (3.0, y * 1.12, 1.12), .07, d); [cakram(x + .34, y * .82 + e * 1.2, .7, .14, .3, d, .02) for x in (-2.2, -.35, 1.5)]
        kubus((.1, 2.3, 2.6), (-1.75, 0, 2.95), h, .02); lembar(lambda u, v: (-4.35 + 3.0 * u, -1.45 + 2.9 * v, 4.32 + .28 * sin(pi * v)), 4, 20, k, tebal=.09)
    return induk(q.isi, p, (0, 0, putar), s)
def _lori(p, isi='tebu', s=1, benih=1):
    """Lori pabrik gula sepanjang 4,4 satuan, berisi tebu atau kayu bakar."""
    a = random.Random(benih); r, m = mat('rangka lori', '#59493c', .7, ragam=.2), mat('besi lori', '#3a3f4a', .5, logam=.5)
    with Kumpul() as q:
        kubus((4.3, 1.9, .24), (0, 0, 1.05), r, .04); [_roda_loko(x, y, .5, .44, '#3a3f4a', 6) for x in (-1.3, 1.3) for y in (-.72, .72)]; [antara((x, y, 1.1), (x, y * 1.18, 3.1), .06, m) for x in (-1.95, -.65, .65, 1.95) for y in (-.95, .95)]
        if isi == 'tebu':
            t = [mat(f'batang tebu {i}', w, .5, ragam=.25, gelap=g) for i, (w, g) in enumerate((('#a7b04a', '#7c8a35'), ('#8f6a56', '#6d4a45'), ('#bfae58', '#8f8a3c')))]; d = [mat(f'daun tebu {i}', w, .8) for i, w in enumerate(('#6fa23f', '#8fb85a', '#c9b96a'))]
            for i in range(150):
                y = a.uniform(-.92, .92); z = 1.25 + 2.35 * a.random() * (1 - .25 * abs(y)); w = a.uniform(-.06, .06); antara((-2.35 + a.uniform(-.3, .3), y, z), (2.35 + a.uniform(-.3, .3), y + w, z + a.uniform(-.1, .1)), .068, a.choice(t))
            for i in range(60): x, y, z = 2.3 * a.choice((-1, 1)), a.uniform(-.9, .9), a.uniform(1.4, 3.5); q_ = 1 if x > 0 else -1; pipa([(x, y, z), (x + q_ * .4, y + a.uniform(-.1, .1), z + .12), (x + q_ * a.uniform(.7, 1.0), y + a.uniform(-.2, .2), z - a.uniform(.0, .4))], .035, a.choice(d), ujung=lambda u: 1.2 - u)
        else: [antara((-1.9, y, z), (1.9, y + a.uniform(-.05, .05), z), .2, kayu('kayu bakar', '#a97b50', '#6b4526', 1, 'X')) for z, n in ((1.38, 5), (1.74, 4), (2.1, 3)) for y in [(-.4 * (n - 1) / 2) * 1.05 + .42 * i for i in range(n)]]
    return induk(q.isi, p, (0, 0, 0), s)
def f11t_loko_tebu():
    """Lokomotif uap pabrik gula menarik lori berisi tebu di antara kebun tebu."""
    from adegan_hayati import _gunung
    from adegan_energi import _awan
    _padang(); b, k = mat('batu rel', '#b8ad9c', .95, benjol=.9, frek=9, ragam=.3, gelap='#94897a'), kayu('bantalan rel', '#7a5638', '#4f3522', 1.4, 'Y'); kubus((90, 3.6, .3), (0, 0, -.02), b, .1); [kubus((.34, 2.7, .16), (-26 + .82 * i, 0, .18), k, .03) for i in range(66)]; [kubus((90, .13, .2), (0, y, .34), _baja('#a5acb8', .3), .03) for y in (-.72, .72)]
    _lokomotif((3.4, 0, .44), 1.0); _lori((-3.6, 0, .44), 'kayu'); _lori((-8.6, 0, .44), 'tebu', 1, 3); _lori((-13.6, 0, .44), 'tebu', 1, 5); kepulan(7.45, 0, 6.3, 4.6, .55, '#f1f1ee', 13, (-2.1, .1), .5, 4); _uap(6.5, -1.4, 1.1, .9, .22, 6, .22, 9, (.9, -.6))
    a = random.Random(8); hijau = [mat(f'kebun tebu {i}', w, .8, ragam=.2) for i, w in enumerate(('#6fa23f', '#86b34f', '#5c8f38', '#a3bd5c'))]; v, f = [[] for _ in hijau], [[] for _ in hijau]
    for i in range(5200):
        x, y = a.uniform(-34, 34), 4.6 + 10 * a.random() ** 1.4; t, c, l = a.uniform(2.6, 4.2), a.randrange(4), a.uniform(.07, .13); u = a.uniform(0, 2 * pi); dx, dy = cos(u), sin(u); e = a.uniform(.3, 1.3); n = len(v[c]); v[c] += [(x - l * dy, y + l * dx, 0), (x + l * dy, y - l * dx, 0), (x + l * dy + dx * e * .25, y - l * dx + dy * e * .25, t * .75), (x - l * dy + dx * e * .25, y + l * dx + dy * e * .25, t * .75), (x + dx * e, y + dy * e, t * (.92 if e > .8 else 1.05))]; f[c] += [(n, n + 1, n + 2, n + 3), (n + 3, n + 2, n + 4)]
    for c, m in enumerate(hijau): jala(f'daun {c}', v[c], f[c], m)
    _gunung(-26, 120, 52, 20, '#86a9b6', -1, 4); _gunung(40, 140, 60, 17, '#98b6c2', -1, 7); _awan(17, 70, 27, 4.8, '#ffffff', 3); [pohon(x, y, 0, u) for x, y, u in ((-17, 19, 2.6), (15.5, 18, 2.9), (21, 20, 2.4))]
    _siang((-.45, .6, -.65), 3.2, .8); kamera((8.6, -18.0, 5.8), (.55, 0, 3.75), 30.5); return dict(terang=.03)
def f11t_cerita_1824():
    """Kincir air dari kayu yang diputar air terjun kecil dari talang."""
    from adegan_m11_lingkaran import _roda_air
    from adegan_trigonometri import _belakang, _semak
    z, r = 3.0, 2.75; k = kayu('rangka kincir tua', '#9a6a3f', '#5f3f25', 1, 'X'); ks = kayu('tiang kincir tua', '#9a6a3f', '#5f3f25', 1, 'Z'); air = mat('air terjun', '#d9f1fa', .12, lapis=.8, alfa=.78, benjol=.6, frek=7, jarak=.06); buih = mat('buih kincir', '#ffffff', .8, benjol=.8, frek=8, jarak=.05)
    with Kumpul() as g: _roda_air(r)
    induk(g.isi, (0, 0, z)); antara((0, -1.35, z), (0, 2.1, z), .13, mat('poros', '#3a3e48', .5)); [kubus((.36, .3, 3.5), (x, -1.2, 1.3), ks, .03, (0, q, 0)) for x, q in ((-.7, .4), (.7, -.4))]
    # talang air dari kiri, airnya jatuh ke sudu di sisi kiri atas
    [kubus((7.4, .12, .5), (-5.3, y, z + r + .5), k, .03) for y in (-.62, .62)]; kubus((7.4, 1.2, .12), (-5.3, 0, z + r + .3), k, .02); kubus((7.4, 1.1, .2), (-5.3, 0, z + r + .5), air, .04); [kubus((.26, 1.5, 6.4), (x, 0, 2.6), ks, .03) for x in (-7.8, -4.6)]
    for y in (-.36, 0, .36): lembar(lambda u, v, y=y: (-1.62 + .95 * v ** .6 - .05 + .1 * sin(u * 6), y + .46 * (u - .5), z + r + .55 - 2.1 * v ** 1.6), 10, 26, air, tebal=.12)
    a = random.Random(5); [bola(a.uniform(.025, .07), (-1.05 + a.gauss(0, .42), a.uniform(-.8, .5), z + r - 1.45 + a.gauss(0, .3)), buih, (1, 1, 1), 12) for _ in range(90)]; [bola(a.uniform(.1, .28), (a.uniform(-2.6, 2.0), a.uniform(-1.4, .8), .22), buih, (1.7, 1.1, .4), 16, goyang=.35) for _ in range(46)]
    rumah(3.3, 4.9, .1, 6.2, 4.6, 3.6); lembar(lambda u, v: (-22 + 44 * u, -6.5 + 8.4 * v, .08 + .07 * noise.noise(Vector((44 * u * 1.2, 8 * v * 1.6, 0)))), 420, 90, mat('sungai kincir', '#3d9cc4', .1, lapis=.6, ragam=.25, gelap='#2b7fa6', frek=1)); kubus((120, 60, .5), (0, 31.9, -.02), mat('padang', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), .1)
    [bola(a.uniform(.2, .5), (x + a.uniform(-.2, .2), 1.95 + a.uniform(-.2, .15), .14), mat('batu sungai', '#b9b3a8', .85, ragam=.3), (1.3, 1, .7), 20, goyang=.15) for x in [-12 + .6 * i for i in range(42)]]; pohon(-7.6, 7.4, .2, 1.8); pohon(9.8, 7.2, .2, 1.7); [_semak(x, 2.9, q) for x, q in ((-9.4, .7), (-3.2, .6), (8.0, .7))]; _belakang(17)
    _siang((.55, .65, -.7), 3.2, .8); kamera((-1.6, -14.2, 4.5), (-1.0, .4, 3.35), 36); return dict(terang=.05)
def _meja_malam(lampu_utama=900):
    kubus((40, 24, .4), (0, 3, -.2), kayu('meja malam', '#7a4a2a', '#4a2a17', .45, 'X', .35, .5), .05); langit([(-1, '#6b5a48'), (0, '#f0dcc0'), (1, '#c9d3e2')], .4); lampu((-6, -4, 9), lampu_utama, 2.4, '#ffdfae', (0, 0, 0)); lampu((8, -3, 6), 210, 5, '#cfdcf5', (0, 1, 0))
def _lilin_meja(x, y, t=1.5, nyala=60):
    bubut([(0, 0), (.62, 0), (.7, .1), (.2, .16), (.2, .3), (0, .3)], mat('kuningan', '#c9983f', .28, logam=1), (x, y, 0)); silinder(.24, t, (x, y, .3), mat('lilin', '#f7ecd2', .5, sss=.6), .05); bola(.12, (x, y, t + .5), pijar('api', '#ffb04a', 12), (1, 1, 2)); titik((x, y - .2, t + .8), nyala, '#ffab52', .1)
def f11t_cerita_1832():
    """Peti kayu berisi gulungan kertas dan buku catatan, tutupnya terbuka, dengan lilin di sampingnya."""
    _meja_malam(760); p, q, b = kayu('peti tua', '#8a5a34', '#55351d', .9, 'X', .45, .4), kayu('peti dalam', '#5f3f26', '#3c2616', .9, 'X'), mat('besi peti', '#4a4f5b', .4, logam=.8); L, B, T = 5.6, 3.2, 2.2
    for u, x in (((L, .2, T), (0, -B / 2, T / 2)), ((L, .2, T), (0, B / 2, T / 2)), ((.2, B, T), (-L / 2, 0, T / 2)), ((.2, B, T), (L / 2, 0, T / 2)), ((L, B, .2), (0, 0, .1))): kubus(u, x, p, .04)
    kubus((L - .3, B - .3, .1), (0, 0, .7), q, 0); [kubus((.22, .06, T + .02), (x, -B / 2 - .11, T / 2), b, .02) for x in (-1.9, 1.9)]; kubus((.6, .1, .7), (0, -B / 2 - .12, T - .4), mat('kuningan', '#c9983f', .28, logam=1), .06); cakram(0, -B / 2 - .16, T - .42, .09, .06, b, .01)
    with Kumpul() as g: kubus((L + .1, B + .1, .24), (0, B / 2, .12), p, .05); [kubus((.22, B + .16, .06), (x, B / 2, .27), b, .02) for x in (-1.9, 1.9)]
    induk(g.isi, (0, B / 2, T + .02), (1.92, 0, 0)); a = random.Random(4); k = [mat(f'kertas gulung {i}', w, .9, ragam=.25, gelap=g_) for i, (w, g_) in enumerate((('#f3ead2', '#dccb9f'), ('#efe2c2', '#d6c08f')))]
    for i in range(15): x, y, r = -2.1 + .3 * i, a.uniform(-.7, .9), a.uniform(.15, .22); m = a.choice(k); t = a.uniform(.9, 1.7); d = Vector((a.uniform(-.35, .35), a.uniform(-.2, .35), 1)).normalized(); o = Vector((x, y, .8)); antara(o, o + d * (t + .6), r, m); antara(o + d * (t * .55), o + d * (t * .55 + .09), r + .02, mat('pita gulungan', '#b8332a', .6))
    [buku((x, y, z), (1.5, 1.05, .22), w, rot) for x, y, z, w, rot in ((-4.4, -1.6, 0, '#2f4a6b', .35), (-4.35, -1.55, .23, '#7b3b2e', .1))]; [kertas((x, y, .0 + .012 * i), (1.7, 2.2), rot, '#f3ead2', 11) for i, (x, y, rot) in enumerate(((3.9, -2.2, -.25), (4.5, -1.7, .2)))]; _lilin_meja(4.6, 1.3, 1.7, 90)
    kamera((-.3, -10.2, 6.4), (.05, .1, 1.55), 41); return dict(terang=.1)
def f11t_cerita_1834():
    """Siklus Carnot yang digambar dengan tinta sebagai grafik tekanan terhadap volume, dengan pena bulu dan botol tinta."""
    _meja_malam(980); m = mat('kertas grafik', '#f5ecd4', .92, ragam=.2, gelap='#e4d3a8', frek=2); t, w, j = mat('tinta sepia', '#3b2a1d', .8), mat('tinta biru', '#2a58b8', .7), mat('tinta merah', '#b4402a', .7)
    with Kumpul() as g:
        lembar(lambda u, v: (7.6 * (u - .5), 5.6 * (v - .5), .02 + .1 * (abs(u - .5) * 2) ** 8 * v), 40, 30, m, tebal=.012); x0, y0 = -2.9, -2.05
        F = lambda V, T: (x0 + .82 * V, y0 + 1.02 * T / V, .05); r = 1.55; a, b = 1.05, 2.15; c, d = b * r ** 1.5, a * r ** 1.5; T1, T2 = 4.0, 4.0 / r
        garis = lambda P, k, tb=.032: pipa(P, tb, k, jenis='POLY'); iso = lambda A, B, T: [F(A + (B - A) * i / 30, T) for i in range(31)]; adi = lambda A, B, T: [F(V, T * (A / V) ** (2 / 3)) for V in [A + (B - A) * i / 30 for i in range(31)]]
        [garis(iso(A, B, T), mat('tinta samar', '#a8946f', .9), .014) for A, B, T in ((.88, 6.3, T1), (.62, 6.6, T2))]; garis(iso(a, b, T1), j, .042); garis(adi(b, c, T1), t); garis(iso(d, c, T2), w, .042); garis(adi(a, d, T1), t)
        antara((x0, y0 - .1, .05), (x0, 2.35, .05), .024, t); antara((x0 - .1, y0, .05), (3.1, y0, .05), .024, t); antara((x0, 2.3, .05), (x0, 2.6, .05), .09, t, .004); antara((3.05, y0, .05), (3.35, y0, .05), .09, t, .004)
        [_tulis(s, .44, (x, y, .13), t, (0, 0, 0)) for s, x, y in (('p', x0 - .34, 2.15), ('V', 3.1, y0 - .38), ('a', F(a, T1)[0] - .24, F(a, T1)[1] + .2), ('b', F(b, T1)[0] + .22, F(b, T1)[1] + .24), ('c', F(c, T2)[0] + .24, F(c, T2)[1] + .24), ('d', F(d, T2)[0] - .1, F(d, T2)[1] - .32))]; [bola(.075, F(V, T), t, seg=16) for V, T in ((a, T1), (b, T1), (c, T2), (d, T2))]
    induk(g.isi, (-.35, -.1, 0), (0, 0, .06)); b_ = mat('bulu', '#f4f1ea', .8)
    with Kumpul() as g: lembar(lambda u, v: (2.6 * u, 2.0 * u + (v - .5) * .8 * sin(pi * min(1, u * 1.05 + .02)) ** .7, .15 + .9 * u ** 1.5), 40, 6, b_, tebal=.01); pipa([(-.6, -.46, .08), (.8, .6, .3), (2.6, 2.0, 1.05)], .035, b_)
    induk(g.isi, (2.6, -1.5, 0), (0, 0, -.12)); bubut([(0, 0), (.55, 0), (.62, .1), (.6, .6), (.35, .8), (.4, .92), (.28, .92), (.25, .8), (0, .75)], mat('botol tinta', '#24324f', .1, lapis=1), (4.5, 1.9, 0), sudut=40); buku((-5.1, 1.6, 0), (2.0, 1.4, .32), '#2f4a6b', .3); buku((-5.05, 1.65, .33), (1.8, 1.25, .26), '#7b3b2e', .12); _lilin_meja(-4.6, -1.9, 1.2, 50)
    kamera((0, -8.4, 7.9), (-.05, -.05, .1), 38); return dict(terang=.08)
def f11t_cerita_1848():
    """Kios buku bekas di tembok tepi sungai: seorang pemuda bertanya, penjualnya mengangkat bahu."""
    from adegan_gerak import orang, DIAM
    from adegan_trigonometri import _belakang
    a = random.Random(12); batu = [mat(f'batu tepi {i}', w, .85, benjol=.3, frek=10, jarak=.03, ragam=.25, gelap=campur(w, '#5a5346', .2)) for i, w in enumerate(('#cfc6b4', '#c2b8a4', '#d8d0c0'))]; kubus((60, 9, .3), (0, -3.6, -.15), mat('jalan batu', '#cdbf9f', .95, benjol=.4, frek=7, ragam=.3, gelap='#b3a47f'), .05); kubus((60, .7, 1.3), (0, 1.4, .65), batu[1], .02)
    for j in range(2):
        for i in range(-13, 14): kubus((1.52, .1, .6), (1.6 * i + .8 * (j % 2), 1.02, .33 + .64 * j), a.choice(batu), .05)
    kubus((60, 1.0, .22), (0, 1.4, 1.4), batu[2], .05); h, k = _cat('#2f6b4f', .5), mat('dalam kios', '#234c39', .8); W = ['#7b3b2e', '#2f4a6b', '#8a6a2f', '#5a2f4f', '#3d6b56', '#a65a34', '#c9b48a', '#454b5c']
    for x0 in (-5.2, -.6, 4.0):
        kubus((4.2, 1.5, .14), (x0, 1.3, 1.6), h, .03); kubus((4.2, .12, .75), (x0, .58, 1.95), h, .03); [kubus((.12, 1.5, .95), (x0 + s * 2.05, 1.3, 2.0), h, .03) for s in (-1, 1)]; kubus((4.2, .12, 1.0), (x0, 2.0, 2.05), k, .03)
        with Kumpul() as g: kubus((4.2, 1.5, .1), (0, .75, 0), h, .03)
        induk(g.isi, (x0, 2.02, 2.55), (1.95, 0, 0)); x = x0 - 1.9
        while x < x0 + 1.75: l, t = a.uniform(.12, .27), a.uniform(.78, 1.12); kubus((l - .02, .74, t), (x + l / 2, 1.12, 1.67 + t / 2), mat('sampul ' + (w := a.choice(W)), w, .6, benjol=.1, frek=30), .02, (0, a.uniform(-.03, .03), 0)); x += l
        x = x0 - 1.85
        while x < x0 + 1.7: l, t = a.uniform(.12, .25), a.uniform(1.15, 1.45); kubus((l - .02, .5, t), (x + l / 2, 1.72, 1.67 + t / 2), mat('sampul ' + (w := a.choice(W)), w, .6, benjol=.1, frek=30), .02); x += l
    with Kumpul() as g: orang(dict(DIAM, siku=((-.2, .95), (.55, 1.05)), tangan=((-.05, .05), (1.3, 1.35))), baju='#2b3f66', celana='#4a4136', rambut='#5b3a24', kulit='#e6b890'); kubus((.5, .04, .36), (1.5, .52, 1.42), mat('kertas nama', '#f7f0dc', .9), .01, (0, .3, .2))
    induk(g.isi, (-2.9, -1.4, 2.42), (0, 0, .1), 1.02)
    with Kumpul() as g: orang(dict(DIAM, tunduk=.02, siku=((-.55, 1.0), (.55, 1.0)), tangan=((-1.15, 1.45), (1.15, 1.45))), baju='#6b4a35', celana='#2f3340', arah=-1, rambut='#8d8a86', kulit='#e0ac84'); silinder(.62, .1, (-.03, 0, 3.32), mat('topi pet', '#2f3340', .7), .04); silinder(.5, .3, (.06, 0, 3.36), mat('topi pet', '#2f3340', .7), .1)
    induk(g.isi, (2.1, -1.25, 2.42), (0, 0, -.12), 1.02)
    kubus((160, 34, .3), (0, 19, -1.9), mat('sungai kota', '#6fa9bd', .1, lapis=.8, benjol=.45, frek=1.6, jarak=.08), 0); kubus((160, 1.2, 3.2), (0, 36, -.6), batu[0], .05); d = [mat(f'gedung {i}', w, .85, ragam=.12, frek=.4) for i, w in enumerate(('#e8dcc2', '#dccfb0', '#efe6d2'))]; at, jd = mat('atap kota', '#6b7686', .7), mat('jendela kota', '#8aa0ae', .3)
    for i, x in enumerate(range(-46, 47, 8)):
        t = a.uniform(9, 12); kubus((7.8, 6, t), (x, 41, t / 2 + .8), d[i % 3], .05); profil([(x - 4, t + .8), (x + 4, t + .8), (x + 3.2, t + 3.2), (x - 3.2, t + 3.2)], 6.2, at, 41, .05); [kubus((.8, .1, 1.5), (x - 2.6 + 1.75 * p, 37.95, 2.6 + 2.6 * q), jd, .02) for p in range(4) for q in range(int((t - 2) / 2.6))]
    bt = mat('jembatan batu', '#d3c8b2', .85, benjol=.2, frek=6, ragam=.2); P = [(-70, 3.4), (-70, 1.9)]
    for i in range(-6, 7): c = 9.5 * i; P += [(c + 3.9 * cos(pi - pi * u / 14), -1.7 + 3.2 * sin(pi * u / 14)) for u in range(15)]
    profil([(-70, -1.7)] + P[2:] + [(70, -1.7), (70, 2.6), (-70, 2.6)], 3, bt, 25, 0); kubus((140, 3.3, .3), (0, 25, 2.75), bt, .05)
    _siang((.5, .6, -.62), 3.0, .8); kamera((-.4, -14.6, 4.6), (-.4, .6, 3.0), 40); return dict(terang=.04)

# ---------- pelajaran 16: kulkas dan pompa kalor ----------
def _botol_minum(x, y, z, t=2.7, r=.42, w='#4da3d8'):
    bubut([(0, 0), (r, .04), (r, t * .6), (r * .5, t * .8), (r * .46, t * .9), (0, t * .9)], mat('botol ' + w, w, .12, lapis=.9, sss=.15), (x, y, z), sudut=50); silinder(r * .56, t * .13, (x, y, z + t * .88), mat('tutup botol', '#f4f6f8', .4), .03)
def _semangka(x, y, z, r=1.05): bola(r, (x, y, z + r * .96), mat('semangka', '#2f7d3c', .3, lapis=.5, ragam=.9, gelap='#8fc268', frek2=2.4), (1.12, 1, .96), 40)
def _tomat(x, y, z, r=.42): bola(r, (x, y, z + r * .86), mat('tomat', '#e2392f', .18, lapis=.8, sss=.2), (1, 1, .88), 28); bola(r * .3, (x, y, z + r * 1.62), mat('tangkai tomat', '#4c8a3a', .7), (1, 1, .4), 16)
def _telur(x, y, z, r=.36): bola(r, (x, y, z + r * 1.1), mat('telur', '#e2b48c', .5, sss=.2), (1, 1, 1.25), 24)
def _susu(x, y, z, t=2.3):
    p = mat('kotak susu', '#f7f8fa', .35, lapis=.3); kubus((1.05, 1.05, t * .74), (x, y, z + t * .37), p, .04); profil([(x - .52, z + t * .73), (x + .52, z + t * .73), (x + .08, z + t), (x - .08, z + t)], 1.0, p, y, .02); kubus((1.07, 1.07, .62), (x, y, z + t * .34), mat('pita susu', '#2f78c8', .35, lapis=.3), .03)
def _mangkuk_isi(x, y, z, r=1.0, w='#f2b84f', isi='#c9502c'):
    P = [(.45 * r, 0), (.7 * r, .12), (.95 * r, .45), (r, .85)]; bubut([(0, 0)] + P + [(r - .08, .85)] + [(max(a - .09, 0), b + .06) for a, b in P[::-1]] + [(0, .1)], mat('mangkuk ' + w, w, .2, lapis=.7), (x, y, z), sudut=50); bola(r * .86, (x, y, z + .74), mat('lauk ' + isi, isi, .5, benjol=.7, frek=7, jarak=.08), (1, 1, .36), 30)
def _selada(x, y, z, r=.95): bola(r, (x, y, z + r * .8), mat('selada', '#8cc152', .55, sss=.25, benjol=1, frek=5, jarak=.25, ragam=.5, gelap='#5a9a35'), (1.1, 1, .85), 48, goyang=.28, frek=3.2)
def _isi_rak(x0, x1, y, z, tiga=True):
    """Makanan di rak kulkas; z = tinggi ketiga raknya, x0 sampai x1 = lebar raknya."""
    u = lambda q: x0 + (x1 - x0) * q
    _semangka(u(.22), y, z[0]); _selada(u(.64), y, z[0]); _tomat(u(.9), y - .5, z[0]); _tomat(u(.93), y + .4, z[0], .38)
    _susu(u(.14), y, z[1]); _mangkuk_isi(u(.5), y, z[1]); _mangkuk_isi(u(.86), y, z[1], .72, '#5fb0a8', '#e7c25a')
    if tiga: _botol_minum(u(.1), y, z[2]); _botol_minum(u(.28), y + .1, z[2], 2.5, .4, '#f08a3c'); [_telur(u(.52 + .14 * i), y - .35 + .8 * j, z[2] + .12) for i in range(4) for j in range(2)]; kubus((3.0 * (x1 - x0) / 5.4, 1.9, .3), (u(.73), y, z[2] + .12), mat('tempat telur', '#b9c3cf', .7), .1)
def _kulkas(buka=1.95, w='#5fa9ad'):
    """Kulkas dua pintu setinggi 16,5 satuan, menghadap -y; pintu bawahnya terbuka sejauh `buka` radian, engselnya di kiri."""
    c, p, k = mat('cat kulkas ' + w, w, .22, lapis=.9), mat('dalam kulkas', '#f7fafc', .35, lapis=.4, pijar=.12), _karet('#5b6470'); s = _baja('#d7dce4', .22)
    for u, q in (((.5, 6, 16.5), (-2.95, 3, 8.25)), ((.5, 6, 16.5), (2.95, 3, 8.25)), ((6.4, .5, 16.5), (0, 5.75, 8.25)), ((6.4, 6, 1.0), (0, 3, .5)), ((6.4, 6, .5), (0, 3, 16.25)), ((6.4, 6, .7), (0, 3, 11.55))): kubus(u, q, c, .1)
    for u, q in (((.08, 5.2, 10.2), (-2.66, 2.95, 6.1)), ((.08, 5.2, 10.2), (2.66, 2.95, 6.1)), ((5.4, .08, 10.2), (0, 5.46, 6.1)), ((5.4, 5.2, .08), (0, 2.95, 1.05)), ((5.4, 5.2, .08), (0, 2.95, 11.16))): kubus(u, q, p, .02)
    kubus((6.4, .75, 4.75), (0, -.42, 14.05), c, .22); antara((2.55, -1.05, 12.3), (2.55, -1.05, 14.3), .13, s); [antara((2.55, -1.05, z), (2.55, -.75, z), .1, s) for z in (12.4, 14.2)]; [antara((x, -.35, .0), (x, -.35, .3), .3, k) for x in (-2.6, 2.6)]
    kr = mat('rak kaca', '#a9d3e4', .08, lapis=1, alfa=.55); tp = mat('tepi rak', '#e9eef3', .3, lapis=.5); [(kubus((5.24, 4.4, .1), (0, 3.2, z), kr, .02), kubus((5.24, .16, .2), (0, 1.0, z), tp, .04)) for z in (3.55, 6.1, 8.65)]
    kubus((5.1, 4.2, 2.1), (0, 3.2, 2.2), mat('laci kulkas', '#cfe6ee', .15, lapis=.8, alfa=.45), .12); [bola(.55, (-1.8 + 1.15 * i, 2.0 + .5 * (i % 2), 1.75), mat('jeruk', '#f39a2c', .4, sss=.2, benjol=.2, frek=30), seg=24) for i in range(4)]
    _isi_rak(-2.5, 2.5, 2.2, (3.6, 6.15, 8.7)); lm = kubus((2.2, .5, .22), (0, 4.4, 11.0), pijar('lampu kulkas', '#fffdf2', 9), .06); titik((0, 1.2, 10.4), 520, '#f4fbff', .5); titik((0, .6, 5.2), 210, '#e6f6ff', .5)
    with Kumpul() as d:
        kubus((6.4, .75, 11.2), (3.2, -.42, 6.0), c, .22); kubus((5.7, .12, 10.4), (3.2, .0, 6.0), p, .04); antara((5.75, -1.05, 7.6), (5.75, -1.05, 10.6), .13, s); [antara((5.75, -1.05, z), (5.75, -.75, z), .1, s) for z in (7.7, 10.5)]
        for z in (1.7, 4.9, 8.1): kubus((5.3, 1.0, .12), (3.2, .5, z), p, .03); kubus((5.3, .1, .9), (3.2, 1.0, z + .45), mat('tepi rak pintu', '#bfe0ec', .1, lapis=.8, alfa=.6), .03)
        [_botol_minum(1.2 + 1.05 * i, .5, 1.76, t, .4, q) for i, (t, q) in enumerate(((2.8, '#4da3d8'), (2.5, '#7fbf5a'), (2.9, '#4da3d8'), (2.4, '#d95f4a'), (2.7, '#f2c14a')))]; [silinder(.42, 1.3, (1.3 + 1.25 * i, .5, 4.96), mat(f'stoples {i}', q, .2, lapis=.8), .08) for i, q in enumerate(('#b5402f', '#e9c46a', '#6b8f3c', '#8a4b2d'))]; [_telur(1.1 + .85 * i, .5, 8.14) for i in range(6)]
    induk(d.isi, (-3.2, 0, 0), (0, 0, -buka))
def f11t_kulkas_terbuka():
    """Dapur siang hari: kulkasnya dibuka lebar dan seorang anak duduk mendinginkan diri di depannya."""
    a = random.Random(3); u = [mat(f'ubin lantai {i}', c, .25, lapis=.5, benjol=.05, frek=12) for i, c in enumerate(('#e9d9bd', '#dcc7a2'))]; [kubus((3.94, 3.94, .3), (4 * i, 4 * j - 14, -.15), u[(i + j) % 2], .03) for i in range(-9, 10) for j in range(0, 7)]
    d = mat('dinding dapur', '#f6e3b8', .9, benjol=.08, frek=8); p = mat('kusen dapur', '#fbfaf6', .45, lapis=.2)
    for x0, x1, z0, z1 in ((-60, 4, 0, 40), (13.4, 60, 0, 40), (4, 13.4, 0, 8.6), (4, 13.4, 18.4, 40)): kubus((x1 - x0, .4, z1 - z0), ((x0 + x1) / 2, 10.2, (z0 + z1) / 2), d, 0)
    kubus((120, .4, 1.1), (0, 9.8, .55), p, .06); [kubus(q, r, p, .06) for q, r in (((10.2, .8, .5), (8.7, 9.9, 8.6)), ((10.0, .6, .45), (8.7, 10, 18.4)), ((.45, .6, 10), (4, 10, 13.5)), ((.45, .6, 10), (13.4, 10, 13.5)), ((.28, .4, 9.8), (8.7, 10.1, 13.5)), ((9.4, .4, .28), (8.7, 10.1, 13.5)))]
    kubus((90, 1, 60), (10, 60, 14), mat('langit siang', '#a9dcf7', 1, pijar=1.0), 0); [bola(4.2, (x, 34, z), mat('daun siang', '#74b45c', .9, pijar=.35, benjol=.6, frek=3), (1.3, 1, 1), 32, goyang=.35) for x, z in ((4, 5), (11, 3.5), (18, 6.5), (24, 4))]; bola(1.8, (18.4, 50, 18.4), pijar('matahari siang', '#fff3b0', 7), seg=32)
    m = kayu('lemari dapur', '#c98f56', '#8a5a30', .8, 'Z', .45, .3); kubus((24, 6.4, 7.6), (28, 6.8, 3.9), m, .08); kubus((24.6, 7.0, .5), (28, 6.6, 7.95), mat('meja batu', '#e9e6df', .2, lapis=.7, ragam=.2, gelap='#cfcac0', frek=6), .1); [(kubus((3.6, .16, 5.8), (18.1 + 4.0 * i, 3.55, 4.1), kayu('pintu lemari', '#d9a26a', '#9a683a', .8, 'Z', .45, .3), .12), antara((19.4 + 4.0 * i, 3.3, 5.0), (19.4 + 4.0 * i, 3.3, 6.2), .1, _baja('#c6ccd6'))) for i in range(3)]
    _panci(20.0, 6.6, 8.2, 2.1, 2.4, '#e0763a', '#d99a3e', 2); [_uap(19.4 + .8 * i, 6.6, 10.6, 3.4, .4, 9, .14, i + 5) for i in range(2)]
    with Kumpul() as g: _kulkas()
    induk(g.isi, (-5.2, 1.0, 0), (0, 0, .30))
    with Kumpul() as g: orang(dict(leher=(-.12, 1.95), tunduk=-.02, siku=((.72, 1.36), (.66, 1.2)), tangan=((1.52, 1.75), (1.46, 1.38)), lutut=((1.02, .12), (1.08, -.02)), kaki=((1.2, -1.12), (1.5, -1.12))), baju='#e2533f', celana='#33507a', arah=-1, rambut='#241812', kulit='#b97b52')
    induk(g.isi, (8.0, -3.4, 3.6), (0, 0, .34), 2.55); bk = kayu('bangku', '#b9793f', '#7a4b25', 1, 'X', .45, .3); kubus((3.6, 3.0, .45), (8.2, -3.4, 2.2), bk, .12, (0, 0, .34)); [antara((8.2 + x, -3.4 + y, 2.1), (8.2 + 1.18 * x, -3.4 + 1.18 * y, .0), .2, bk) for x in (-1.3, 1.3) for y in (-.9, .9)]
    kubus((1.5, .3, 5.2), (.9, 9.85, 14.2), mat('papan suhu', '#fdfdfb', .4, lapis=.4), .3); me = mat('raksa merah', '#d92d20', .3, lapis=.6, pijar=.15); kubus((.26, .2, 3.1), (.9, 9.66, 14.05), me, .08); bola(.36, (.9, 9.66, 12.4), me); [kubus((.42, .1, .07), (1.32, 9.68, 12.9 + .42 * i), mat('garis suhu', '#4b5563', .6), 0) for i in range(8)]
    tn = mat('daun pot', '#3f8f4e', .5, sss=.2, lapis=.3); bubut([(0, 0), (1.5, 0), (2.0, 3.0), (1.75, 3.0), (1.7, 2.7), (0, 2.7)], mat('pot tanah', '#c8683d', .7, benjol=.15, frek=16), (-17.0, 5.4, 0), sudut=40)
    for i in range(11):
        q = 2 * pi * i / 11 + a.uniform(-.2, .2); l = a.uniform(3.6, 5.6); h = a.uniform(5.0, 8.2); pipa([(-17, 5.4, 2.6), (-17 + .4 * l * cos(q), 5.4 + .4 * l * sin(q), 2.6 + .8 * h), (-17 + l * cos(q), 5.4 + l * sin(q), 2.6 + h)], .09, tn); bola(1.0, (-17 + 1.05 * l * cos(q), 5.4 + 1.05 * l * sin(q), 2.4 + h), tn, (1.25, .75, .16), 24, (a.uniform(-.5, .5), .55, q))
    langit([(-1, '#d9b98a'), (0, '#ffe9c4'), (1, '#eaf3ff')], .55); lampu((16, 4, 24), 3600, 5, '#ffe2ad', (0, 0, 2)); lampu((-14, -26, 26), 5200, 9, '#fff0d8', (0, 0, 5)); lampu((22, -22, 14), 1500, 8, '#ffe6c8', (4, 0, 5)); kamera((1.2, -44, 13.0), (1.2, 2, 8.3), 41); return dict(terang=.04)
def _kulkas_potong(buka=False):
    """Kulkas dilihat dari samping dan dibelah: depannya di x = 0, punggungnya di x = 9. 1 satuan = 10 satuan SVG."""
    c, p, b = mat('cat kulkas potong', '#5fa9ad', .22, lapis=.9), mat('dalam potong', '#f3f8fb', .45, lapis=.3, pijar=.1), mat('busa kulkas', '#f7dc93', .85, benjol=.25, frek=16); h = mat('kompresor', '#2b2f38', .35, lapis=.5, logam=.2); D = 5.6
    kubus((9.0, .3, 14.1), (4.5, D / 2 + .1, 9.95), p, .02)
    for (x0, x1, z0, z1) in ((0, 9, 16.2, 17), (8.2, 9, 3.0, 16.2), (0, 8.2, 2.5, 3.3)):
        u, q = ((x1 - x0), (z1 - z0)), ((x0 + x1) / 2, (z0 + z1) / 2); kubus((u[0], D, u[1]), (q[0], 0, q[1]), c, .06); kubus((max(u[0] - .22, .3), .06, max(u[1] - .22, .3)), (q[0], -D / 2 - .01, q[1]), b, .02)
    kubus((5.2, D, 2.3), (2.6, 0, 1.45), c, .1); kubus((9, D, .3), (4.5, 0, .35), mat('kaki kulkas', '#4b5560', .6), .05); kubus((3.8, .3, 2.2), (7.1, D / 2, 1.5), mat('ruang kompresor', '#8b96a3', .7), .02)
    kr, tp = mat('rak potong', '#a9d3e4', .08, lapis=1, alfa=.6), mat('tepi rak potong', '#dfe7ee', .3, lapis=.5); [(kubus((7.0, 4.6, .12), (3.9, .2, z), kr, .02), kubus((7.0, .14, .2), (3.9, -2.1, z), tp, .04)) for z in (6.35, 9.55, 12.75)]
    _isi_rak(.9, 7.0, -.2, (3.32, 6.42, 9.62)); titik((3.8, -1.9, 13.4), 130, '#f4fbff', .3); titik((3.8, -1.9, 8.0), 70, '#f4fbff', .3)
    es = mat('pipa dingin', '#8fd0ea', .25, lapis=.7, logam=.2); P = [(1.0, -1.6, 15.5)]
    for i in range(5): P += [(1.2 + 1.24 * i, -1.6, 15.5), (1.2 + 1.24 * i, -1.6, 14.0), (1.82 + 1.24 * i, -1.6, 14.0), (1.82 + 1.24 * i, -1.6, 15.5)]
    pipa(P + [(7.5, -1.6, 15.5), (7.5, -1.6, 14.4), (7.75, -1.6, 13.6), (7.75, -1.6, 5.0), (7.75, -1.6, 3.4), (7.5, -1.6, 2.4)], .16, es)
    bubut([(0, 0), (1.15, 0), (1.32, .25), (1.32, 1.35), (1.0, 1.75), (0, 1.9)], h, (7.2, -1.1, .5), sudut=40); [antara((7.2 + s * .8, -1.1, .5), (7.2 + s * 1.1, -1.1, .3), .14, h) for s in (-1, 1)]
    hg = mat('pipa panas', '#3a3f4a', .4, lapis=.4); K = [(8.3, -1.6, 1.5), (9.6, -1.6, 1.5), (10.9, -1.6, 1.8)]
    for i in range(6): z = 2.7 + 2.05 * i; K += [(10.9, -1.6, z), (9.6, -1.6, z), (9.6, -1.6, z + 1.02), (10.9, -1.6, z + 1.02)]
    pipa(K + [(10.9, -1.6, 15.2), (9.6, -1.6, 15.4), (8.6, -1.6, 15.5), (7.9, -1.6, 15.5)], .17, hg); [antara((x, -1.45, 2.4), (x, -1.45, 14.6), .05, _baja('#7e8794', .4)) for x in (9.85, 10.05, 10.25, 10.45, 10.65)]; kubus((.62, .7, .6), (7.86, -1.6, 15.5), _baja('#e0ab3c', .3), .12)
    if not buka: kubus((1.15, D, 13.9), (-.68, 0, 9.95), c, .1); kubus((.9, .06, 13.6), (-.68, -D / 2 - .02, 9.95), b, .02); kubus((.14, D - .5, 13.0), (-.08, 0, 9.95), p, .03); antara((-1.55, -1.6, 9.0), (-1.55, -1.6, 12.0), .14, _baja()); [antara((-1.55, -1.6, z), (-1.2, -1.6, z), .11, _baja()) for z in (9.1, 11.9)]
    else:
        kubus((6.3, .8, 13.9), (-3.7, 2.5, 9.95), c, .22); kubus((5.7, .12, 13.2), (-3.7, 2.08, 9.95), p, .04)
        for z in (3.9, 7.3, 11.0): kubus((5.2, 1.1, .14), (-3.7, 1.6, z), p, .03); kubus((5.2, .1, .95), (-3.7, 1.05, z + .5), mat('tepi rak pintu', '#bfe0ec', .1, lapis=.8, alfa=.6), .03)
        [_botol_minum(-5.7 + 1.0 * i, 1.6, 3.98, u, .4, q) for i, (u, q) in enumerate(((2.9, '#4da3d8'), (2.6, '#7fbf5a'), (3.0, '#4da3d8'), (2.5, '#d95f4a'), (2.8, '#f2c14a')))]; [silinder(.44, 1.5, (-5.6 + 1.25 * i, 1.6, 7.38), mat(f'stoples {i}', q, .2, lapis=.8), .08) for i, q in enumerate(('#b5402f', '#e9c46a', '#6b8f3c', '#8a4b2d'))]; [_telur(-5.8 + .85 * i, 1.6, 11.08) for i in range(6)]
def f11t_kulkas_tutup(): _kulkas_potong(); return _selesai(19, 3, (2.1, 0, 8.5), .03)
def f11t_kulkas_buka(): _kulkas_potong(True); return _selesai(19, 3, (2.1, 0, 8.5), .03)
def _pinus(x, y, z=0, t=12, salju=False):
    """Pinus bertingkat setinggi t; salju=True menaruh salju di setiap tingkatnya."""
    antara((x, y, z), (x, y, z + .25 * t), .035 * t, mat('batang pinus', '#6d4a2f', .85, benjol=.4, frek=8)); d = mat('daun pinus', '#2f6b48', .85, benjol=1, frek=7, jarak=.15, ragam=.5, gelap='#1f4a33', frek2=3); s = mat('salju pinus', '#f4f8ff', .6, sss=.3)
    for i in range(5):
        r, h, a = t * (.225 - .037 * i), t * .30, z + t * (.13 + .155 * i); bubut([(0, h)] + [(r * q ** .85, h * (1 - q) ** 1.1) for q in (.1, .25, .45, .65, .85, 1)] + [(r * .86, -.012 * t), (0, .05 * t)], d, (x, y, a), seg=40)
        if salju: bubut([(0, h + .03 * t)] + [(r * q ** .85, h * (1 - q) ** 1.1 + .022 * t * (1 - (q / .8) ** 4) + .003 * t) for q in (.12, .28, .45, .6, .72, .8)], s, (x, y, a), seg=40, tutup=False)
def f11t_rumah_ac():
    """Potongan rumah selebar 36 satuan (360 satuan SVG): kamar, unit dalam di dinding, dan unit luar. Udaranya kosong, warnanya digambar di SVG."""
    D = 5; tn = mat('tanah rumah', '#8c6b48', .95, benjol=.3, frek=5); rp = mat('rumput rumah', '#7fb04f', .9, benjol=.6, frek=9, jarak=.08); kubus((36, D, 1.2), (0, 0, -.75), tn, .25); kubus((36, D + .05, .35), (0, 0, -.12), rp, .15)
    d, c, l = mat('dinding rumah', '#f3e2c4', .85, benjol=.1, frek=12), mat('potongan dinding', '#c9b48d', .9, benjol=.25, frek=14), kayu('lantai rumah', '#c99b62', '#95683a', .8, 'X', .4, .3)
    kubus((22, D, .5), (-5.6, 0, .25), l, .05)
    for u, q in (((.9, D, 12.0), (-16.1, 0, 6.2)), ((.9, D, 12.0), (4.95, 0, 6.2)), ((22, D, .7), (-5.6, 0, 12.4))): kubus(u, q, d, .05); kubus((u[0] - .16, .06, u[2] - .16), (q[0], -D / 2 - .01, q[2]), c, .02)
    a = mat('genteng rumah', '#c4553a', .6, ragam=.4, gelap='#93371f', frek2=2); [kubus((12.9, D + 1.2, .55), (-5.6 + s * 5.85, 0, 14.75), a, .12, (0, s * .36, 0)) for s in (-1, 1)]; [kubus((.34, D + 1.3, .3), (-5.6 + s * (1.0 + 1.55 * i) , 0, 16.85 - .583 * i), a, .1, (0, s * .36, 0)) for i in range(8) for s in (-1, 1)]; _pinus(15.2, .8, 0, 9.5); antara((-5.6, -D / 2 - .7, 17.15), (-5.6, D / 2 + .7, 17.15), .42, a)
    r, s, q = kayu('ranjang rumah', '#a8703f', '#6b4123', .8, 'X', .4, .3), mat('seprai rumah', '#fbf7ee', .9, benjol=.2, frek=6), mat('selimut rumah', '#3f7fb8', .92, benjol=.35, frek=9, jarak=.03)
    kubus((8.6, 3.8, .8), (-10.6, .3, 1.5), r, .1); kubus((.45, 4.0, 3.6), (-15.0, .3, 2.3), r, .15); [kubus((.4, .4, .9), (x, y, .85), r, .05) for x in (-14.6, -6.7) for y in (-1.3, 1.9)]; kubus((8.3, 3.7, .9), (-10.6, .3, 2.3), s, .3); kubus((5.4, 3.86, .95), (-9.1, .3, 2.36), q, .3); bola(1, (-13.4, .3, 3.0), s, (1.05, 1.5, .5), 32)
    kubus((2.6, 2.4, .25), (-3.6, .4, 3.2), r, .08); [kubus((.25, .25, 2.7), (-3.6 + x, .4 + y, 1.8), r, .04) for x in (-1, 1) for y in (-.9, .9)]; bubut([(0, 0), (.7, 0), (.6, .2), (.16, .4), (.16, 1.4), (0, 1.4)], _baja('#c6a15c', .3), (-3.6, .4, 3.32), sudut=40); bubut([(1.0, 0), (.6, 1.3), (.56, 1.3), (.95, 0)], mat('kap lampu', '#ffe3a1', .7, sss=.4, pijar=.6), (-3.6, .4, 4.4), tutup=False)
    w, g_ = mat('plastik ac', '#f6f8fa', .3, lapis=.5), mat('celah ac', '#3d4653', .5); kubus((1.9, 4.0, 2.2), (3.45, 0, 9.5), w, .35); kubus((1.5, 4.06, .16), (3.2, 0, 8.75), g_, .04); kubus((.06, 1.4, .3), (2.49, -.6, 9.9), mat('panel ac', '#7fd1a8', .3, pijar=.5), .02)
    kubus((5.4, 3.0, 4.2), (9.2, 0, 2.5), w, .25); bubut([(0, 0), (1.62, 0), (1.62, .1), (0, .1)], g_, (8.6, -1.5, 2.5), rot=(pi / 2, 0, 0)); [pipa([(8.6 + q * cos(2 * pi * i / 32), -1.66, 2.5 + q * sin(2 * pi * i / 32)) for i in range(32)], .05, w, True) for q in (.5, .85, 1.2, 1.62)]; [kubus((1.5, .07, .28), (8.6 + .62 * cos(v), -1.6, 2.5 + .62 * sin(v)), _baja('#9aa4b2', .4), .03, (0, -v, 0)) for v in (0, 2.1, 4.2)]; bola(.24, (8.6, -1.62, 2.5), w, seg=20)
    [kubus((.1, .08, 3.2), (10.75 + .28 * i, -1.5, 2.5), g_, .02) for i in range(4)]; [kubus((.8, 2.6, .4), (x, 0, .25), g_, .06) for x in (7.3, 11.1)]; [pipa([(4.2, y, 9.0), (5.7, y, 9.0), (6.0, y, 8.6), (6.0, y, 4.2), (6.2, y, 3.6), (6.7, y, 3.5)], .15, w_) for y, w_ in ((-.9, mat('pipa rumah 1', '#e9edf2', .5)), (-.4, mat('pipa rumah 2', '#2f3540', .5)))]
    return _selesai(36, 3, (0, 0, 8.4), .04)
def _unit_luar(x, y, z, s=1):
    """Unit luar AC atau pompa kalor, 5,4 x 3 x 4,2 satuan; dasarnya di z dan kisinya menghadap -y."""
    w, g_ = mat('plastik unit', '#f1f4f7', .35, lapis=.4), mat('celah unit', '#343c48', .5)
    with Kumpul() as g:
        kubus((5.4, 3.0, 4.2), (0, 0, 2.1), w, .25); bubut([(0, 0), (1.62, 0), (1.62, .1), (0, .1)], g_, (-.6, -1.5, 2.1), rot=(pi / 2, 0, 0)); [pipa([(-.6 + q * cos(2 * pi * i / 40), -1.68, 2.1 + q * sin(2 * pi * i / 40)) for i in range(40)], .045, w, True) for q in (.35, .6, .85, 1.1, 1.35, 1.62)]
        [kubus((1.45, .07, .3), (-.6 + .62 * cos(v), -1.61, 2.1 + .62 * sin(v)), _baja('#9aa4b2', .4), .03, (0, -v, 0)) for v in (.3, 2.4, 4.5)]; bola(.24, (-.6, -1.64, 2.1), w, seg=20); [kubus((.1, .08, 3.2), (1.55 + .28 * i, -1.5, 2.1), g_, .02) for i in range(4)]; [kubus((.5, 3.2, .4), (u, 0, -.15), g_, .06) for u in (-1.9, 1.9)]
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def f11t_rumah_salju():
    """Rumah kayu merah di musim salju: jendelanya terang, unit luar pompa kalor terpasang di dindingnya."""
    a = random.Random(7); sj = mat('salju', '#f4f8ff', .6, sss=.4, benjol=.25, frek=3, jarak=.05); pr = [kayu(f'papan merah {i}', c, campur(c, '#4a1210', .45), .7, 'X', .6, .1) for i, c in enumerate(('#b23a2f', '#a93429', '#bb4236'))]; pu = mat('kusen salju', '#fbfaf6', .5, lapis=.2)
    lembar(lambda u, v: (-60 + 130 * u, -16 + 90 * v, .35 * noise.noise(Vector((u * 9, v * 7, 1))) + .9 * max(0, v - .3) * 6 * noise.noise(Vector((u * 5, v * 3, 4))) + .5 * math.exp(-((-16 + 90 * v - 3.2) / 1.6) ** 2) * (1 if -60 + 130 * u < 6.6 else 0)), 160, 110, sj)
    [kubus((25, .34, .86), (-6.2, 4.3 + .05 * (i % 2), .7 + .84 * i), pr[a.randrange(3)], .05) for i in range(16)]; kubus((.9, .7, 14), (6.5, 4.15, 6.9), pu, .06); kubus((24.6, 9, 13.4), (-6.2, 9.0, 6.7), pr[0], .02)
    kubus((27.4, 7, .5), (-6.0, 5.6, 14.0), pu, .06, (rad(24), 0, 0)); lembar(lambda u, v: (-19.8 + 27.6 * u, 1.6 + 8.5 * v, 14.05 + .445 * (8.5 * v - 4) + .62 + .16 * noise.noise(Vector((u * 14, v * 3, 2))) - .75 * max(0, 1 - v * 16) ** 2), 140, 40, sj, tebal=.7)
    es = mat('es talang', '#cfe8f7', .08, lapis=1, alfa=.75); [bubut([(0, -l), (.05, -l * .8), (r, 0), (0, 0)], es, (x, 2.0, 12.55), seg=16) for x, l, r in [(-18.5 + .78 * i + a.uniform(-.2, .2), a.uniform(.4, 1.7), a.uniform(.09, .17)) for i in range(32)]]
    kubus((7.4, .5, 6.4), (-11.5, 4.0, 7.3), pu, .06); kubus((6.5, .12, 5.5), (-11.5, 3.76, 7.3), mat('jendela hangat', '#ffc766', .5, pijar=1.7), 0); [kubus(u, q, pu, .04) for u, q in (((.24, .2, 5.6), (-11.5, 3.66, 7.3)), ((6.6, .2, .24), (-11.5, 3.66, 7.8)))]; [lembar(lambda u, v, x0=x0: (x0 + 1.5 * u, 3.7 + .07 * sin(u * 2 * pi * 3.5), 4.6 + 5.4 * v), 60, 4, mat('gorden salju', '#fff3da', .9, sss=.3, pijar=.35), tebal=.02) for x0 in (-14.7, -9.8)]
    kubus((7.9, 1.0, .3), (-11.5, 3.6, 3.95), pu, .06); bola(1, (-11.5, 3.45, 4.12), sj, (3.9, .55, .34), 40); titik((-11.5, 1.6, 6.8), 260, '#ffc071', .7)
    [kubus((.35, 2.6, .35), (.4 + u, 3.2, 2.35), mat('siku unit', '#c9d0d9', .4, logam=.6), .05) for u in (-1.9, 1.9)]; _unit_luar(.4, 2.5, 2.7); bola(1, (.4, 2.5, 6.95), sj, (2.75, 1.55, .5), 48); kubus((1.0, .7, 7.4), (4.3, 3.9, 8.9), pu, .15); pipa([(2.9, 2.9, 4.2), (3.6, 3.1, 4.2), (4.3, 3.6, 4.6), (4.3, 3.8, 5.4)], .16, mat('pipa unit', '#e6eaef', .5))
    [_pinus(x, y, 0, t, True) for x, y, t in ((11.5, 12, 12.5), (17.5, 17, 16), (24, 13, 12), (30, 24, 19), (14, 30, 17), (37, 28, 19), (22, 36, 19), (6, 42, 18))]
    b = mat('serpih', '#ffffff', .6, pijar=.6); [bola(a.uniform(.05, .1), (a.uniform(-22, 34), a.uniform(-10, 14), a.uniform(0, 20)), b, seg=8) for _ in range(260)]
    langit([(-1, '#c4d2ea'), (0, '#dfe6f4'), (.25, '#9db6de'), (1, '#4d72b4')], .85); lampu((14, -26, 24), 3600, 12, '#dbe7ff', (0, 3, 6)); kamera((-1.2, -31, 8.2), (.2, 3, 6.9), 36); return dict(terang=.06)
