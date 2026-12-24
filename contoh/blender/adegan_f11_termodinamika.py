"""Fisika Kelas 11 bab 7, Termodinamika. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Semuanya ilustrasi."""
import os
from kit import *
from kit import teks as _teks
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, asap_bahan
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, cakram, kapsul, profil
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
