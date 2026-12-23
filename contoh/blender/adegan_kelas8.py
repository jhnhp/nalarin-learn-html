"""Adegan bab Kelas 8. Yang berlatar tembus memakai 1 satuan Blender = 10 satuan SVG; angka dan garisnya digambar kode."""
from kit import *

def _siang(kuat=2.4):
    langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .55); matahari((.5, .75, -.9), kuat, '#fff3e0', 7)
def _cat(nama, a, b): return kayu(nama, a, b, .9, 'X', .42, .3)   # kayu bercat, seratnya masih terlihat
def _biru(): return _cat('biru', '#4b72ee', '#3557cf')
def _jingga(): return _cat('jingga', '#f0a63a', '#d98a1e')
def _hijau(): return _cat('hijau', '#2fae9f', '#1c8d80')

# ---------- Matematika 1 Bilangan Berpangkat ----------
def _sambung(n):
    """Lapisan mana yang bersambung di kanan dan di kiri setelah selembar kertas dilipat dua n kali."""
    if not n: return [], []
    ka, ki = _sambung(n - 1); L = 2 ** n
    return [(i, L - 1 - i) for i in range(L // 2)], ki + [(L - 1 - b, L - 1 - a) for a, b in ka]
def k8_lipat():
    """Kertas dilipat 0, 1, 2, dan 3 kali, 36 x 21,2 satuan. Tebal kertasnya diperbesar supaya lapisannya bisa dihitung."""
    k = mat('kertas', '#f3dca8', .85, benjol=.12, frek=9, jarak=.02); pp = kayu('papan', '#b9793f', '#83502a', .7, 'X', .42, .25); D, H, W = 3.4, 1.12, 4.6
    for n, x in enumerate((-12.9, -4.3, 4.3, 12.9)):
        kubus((7.4, 4.6, .5), (x, 0, -1.55), pp, .08); z = lambda i: -1.1 + i * H; ka, ki = _sambung(n)
        for i in range(2 ** n): kubus((W, D, .2), (x, 0, z(i)), k, .02)
        for sisi, daftar in ((1, ka), (-1, ki)):
            for a, b in daftar:
                r = (b - a) * H / 2; g = .36 + .07 * (b - a); c = z(a) + r
                lembar(lambda u, v, r=r, g=g, c=c, s=sisi: (x + s * (W / 2 - .03 + g * sin(pi * u)), (v - .5) * D, c - r * cos(pi * u)), 24, 1, k, tebal=.2, sudut=0)
    _siang(); kamera_datar(36, 14); return dict(tembus=True, terang=-.1)

def k8_tujuan():
    """Monas, Gunung Everest, dan Bulan dalam tiga kotak 6 x 6 satuan. Ukurannya tidak sebanding."""
    m = mat('marmer', '#efe9dd', .5, benjol=.15, frek=6); e = mat('emas', '#e2a72e', .22, logam=1); x = -6
    for w, z, h in ((3.4, -2.5, .22), (2.5, -2.28, .2)): kubus((w, w, h), (x, 0, z), m, .04)
    bubut([(0, 0), (.45, 0), (.5, .5), (1.25, .95), (1.28, 1.05), (0, 1.05)], m, (x, 0, -2.2), seg=4, rot=(0, 0, pi / 4), sudut=20)
    bubut([(0, 0), (.38, 0), (.17, 3.1), (0, 3.1)], m, (x, 0, -1.2), seg=4, rot=(0, 0, pi / 4), sudut=20); kubus((.62, .62, .1), (x, 0, 1.92), m, .02); bola(.24, (x, 0, 2.28), e, (1, 1, 1.5), goyang=.25, frek=2)
    def gunung(a, b):
        r, t = 2.75 * b, 2 * pi * a; u, v = r * cos(t), r * sin(t) / 1.1; r = math.hypot(u, v * 1.1); h = 4.7 * max(0, 1 - r / 2.75) ** 1.15; q = noise.fractal(Vector((u * 1.1, v * 1.1, 4)), 1, 2, 6); return (u, v, h * (1 + .3 * q) + .12 * q * min(1, h * 2))
    lembar(gunung, 260, 120, lapisan('batu', [(0, '#6d6a72'), (.42, '#7f8391'), (.5, '#f4f8ff'), (1, '#ffffff')], -2.5, 2.2, .5, 1.2), (0, 0, -2.5))
    b = mat('bulan', '#dcd8cf', .95, benjol=.8, frek=5, jarak=.06, ragam=.8, gelap='#928e88', frek2=1.0); bola(2.5, (6, 0, 0), b, seg=96)
    _siang(3); kamera_datar(18, 10); return dict(tembus=True)

def k8_balok():
    """Balok kayu biru dan jingga dalam dua kotak 4 x 4 satuan. Angka 5 ditulis kode."""
    for x, w in ((-2, _biru()), (2, _jingga())): kubus((3.36, 3.3, 1.5), (x, 0, -.75), w, .32, seg=5)
    _siang(); kamera_datar(8, 72); return dict(tembus=True)
def k8_baki():
    """Baki kayu 22 x 5 satuan dilihat hampir tegak lurus dari atas; di alat, tengahnya dipotong supaya bisa lebih pendek."""
    a = kayu('alas', '#c99257', '#a87440', .6, 'X', .5, .1); t = kayu('tepi', '#8e5a30', '#6a4020', .6, 'X', .45, .2)
    kubus((21, 4.2, .2), (0, 0, -.9), a, .03)
    for y in (-2.05, 2.05): kubus((21.2, .3, 1), (0, y, -.6), t, .08)
    for x in (-10.45, 10.45): kubus((.3, 4.2, 1), (x, 0, -.6), t, .08)
    _siang(); kamera_datar(22, 76); return dict(tembus=True)

def k8_ubin():
    """Ubin biru, ubin krem, dan lantai jingga polos, masing-masing 6 x 6 satuan sampai ke tepi gambar."""
    kubus((30, 12, .2), (0, 0, -.3), mat('nat', '#f3efe6', .95), 0)
    for x, a, b in ((-6, '#86a9f2', '#7599e6'), (0, '#e9eefb', '#d3ddf5')): kubus((5.82, 5.82, .3), (x, 0, -.12), mat('ubin' + a, a, .22, lapis=.7, ragam=.5, gelap=b, frek2=.5, benjol=.05, frek=1.5), .1, seg=5)
    kubus((5.96, 5.96, .3), (6, 0, -.12), mat('polos', '#f2b65a', .5, ragam=.5, gelap='#e6a340', frek2=.7, benjol=.15, frek=8, jarak=.02), .05)
    langit([(-1, '#b9bfd0'), (0, '#dfe6f6'), (1, '#ffffff')], .6); matahari((.6, -.5, -1), 2.0, '#fff3e0', 5); kamera_datar(18, 89.9); return dict(terang=.1)

def k8_kubus():
    """27 kubus kayu menjadi satu kubus, di kiri gambar 36 x 19,2 satuan."""
    a, b = kayu('muda', '#e3b677', '#c79452', .8, 'X', .5, .15), kayu('tua', '#c98f50', '#a56d35', .8, 'X', .5, .15); e = 2.75
    with Kumpul() as g:
        for i in range(27): x, y, z = i % 3, i // 3 % 3, i // 9; kubus((e - .05,) * 3, ((x - 1) * e, (y - 1) * e, (z - 1) * e), a if (x + y + z) % 2 else b, .13)
    induk(g.isi, (-8.4, 0, 0), (0, 0, pi / 4)); langit([(-1, '#b9bfd0'), (0, '#e8ecf6'), (1, '#ffffff')], .5); matahari((.75, .45, -.75), 2.6, '#fff3e0', 6); kamera_datar(36, 30); return dict(tembus=True)

def _svg(x, y, tinggi, miring): return (x - 180) / 10, (tinggi / 2 - y) / 10 / sin(rad(miring))   # titik SVG ke satuan Blender
def _balok5(x, y, tinggi, w): kubus((3.36, 3.3, 1.5), (*_svg(x, y, tinggi, 72), -.75), w, .32, seg=5)
def k8_faktor():
    """Balok di faktor-berjajar.svg, 36 x 35,2 satuan. Coretannya digambar kode."""
    b, j = _biru(), _jingga(); X = [35, 76, 117, 158, 207, 248]
    for i, x in enumerate(X): _balok5(x, 57, 352, b if i < 4 else j); _balok5(x, 217, 352, b)
    for x in X[4:]: _balok5(x, 271, 352, j)
    _siang(); kamera_datar(36, 72); return dict(tembus=True)
def k8_kelompok():
    """Tiga baki berisi dua balok di kelompok-pangkat.svg, 36 x 21,4 satuan."""
    b, a, t = _biru(), kayu('alas', '#c99257', '#a87440', .6, 'X', .5, .1), kayu('tepi', '#8e5a30', '#6a4020', .6, 'X', .45, .2)
    for x in (68, 180, 292):
        c, y = _svg(x, 65, 214, 72); kubus((10, 6.2, .2), (c, y, -1.6), a, .03)
        for q in (-3.05, 3.05): kubus((10.2, .3, 1.2), (c, y + q, -1.2), t, .08)
        for q in (-4.95, 4.95): kubus((.3, 6.2, 1.2), (c + q, y, -1.2), t, .08)
        for q in (-21, 21): _balok5(x + q, 65, 214, b)
    _siang(); kamera_datar(36, 72); return dict(tembus=True)

def _lantai(x, y, u, k, tinggi, polos=False):
    """Lantai persegi bersisi u satuan SVG dari k x k ubin; sudut kiri atasnya di (x, y)."""
    a, b = _svg(x + u / 2, y + u / 2, tinggi, 90); L = u / 10; kubus((L, L, .4), (a, b, -.3), mat('nat', '#dfe4f0', .95), .02); p = L / k
    w = [mat('jingga polos', '#f2b65a', .5, ragam=.5, gelap='#e6a340', frek2=.7, benjol=.15, frek=8, jarak=.02)] * 2 if polos else [mat('ubin' + c, c, .22, lapis=.7, ragam=.5, gelap=g, frek2=.5) for c, g in (('#86a9f2', '#7599e6'), ('#e9eefb', '#d3ddf5'))]
    for i in range(k * k): kubus((p - .1, p - .1, .3), (a - L / 2 + (i % k + .5) * p, b - L / 2 + (i // k + .5) * p, 0), w[(i % k + i // k) % 2], .06, seg=4)
def k8_lantai_akar(): _lantai(26, 46, 168, 3, 264); _siang(2); kamera_datar(36, 89.9); return dict(tembus=True, terang=.1)
def k8_lantai_sisi():
    """Lantai seluas 9, 13, dan 16 di sisi-persegi.svg; 1 m = 25 satuan SVG."""
    _lantai(16, 53, 75, 3, 196); _lantai(117, 128 - 13 ** .5 * 25, 13 ** .5 * 25, 1, 196, True); _lantai(241, 28, 100, 4, 196); _siang(2); kamera_datar(36, 89.9); return dict(tembus=True, terang=.1)

def _batang(x, y, p, w, d=2.8): kubus((p - .06, d, 1.7), (x + p / 2, y, 0), w, .12)   # x = ujung kiri; panjangnya p satuan, tepat
def k8_batang():
    """Potongan untuk alat batang, 36 x 9 satuan: panjang akar dikali 3,3. Atas: √12, √27. Bawah: √2, √3 jingga, √3 biru."""
    j, b = _jingga(), _biru(); s = 1 / sin(rad(55))
    _batang(-17.5, 2.25 * s, 12 ** .5 * 3.3, j); _batang(-3.5, 2.25 * s, 27 ** .5 * 3.3, j); _batang(-17.5, -2.25 * s, 2 ** .5 * 3.3, j); _batang(-10.5, -2.25 * s, 3 ** .5 * 3.3, j); _batang(-3.5, -2.25 * s, 3 ** .5 * 3.3, b)
    _siang(); kamera_datar(36, 55); return dict(tembus=True)
def k8_sejenis():
    """Batang di akar-sejenis.svg, 36 x 26,2 satuan: panjang akar dikali 4,4."""
    j, b = _jingga(), _biru(); s = 1 / sin(rad(55)); p = 2 ** .5 * 4.4
    for i in range(5): _batang(-16.2 + i * p, 8.0 * s, p, b if i < 3 else j, 2.5)
    _batang(-16.2, -5.6 * s, p, b, 2.5); _batang(-16.2 + p, -5.6 * s, 3 ** .5 * 4.4, _hijau(), 2.5)
    _siang(); kamera_datar(36, 55); return dict(tembus=True)

def k8_bulan_darah():
    """Pembuka Bentuk Baku: Bulan dan sel darah merah dalam satu gambar. Ukurannya tidak sebanding."""
    b = mat('bulan', '#dedad0', .95, benjol=.9, frek=5.5, jarak=.05, ragam=.8, gelap='#8d8984', frek2=.9); bola(2.1, (-2.6, 3, .5), b, seg=160); halo((-2.6, 5.4, .5), 4.2, '#8fa9ff', .35, (0, -12, .5))
    m = mat('sel darah', '#d3232b', .38, lapis=.35, sss=.35, benjol=.12, frek=6, jarak=.02); r = 1
    profil = [(0, -.05)] + [(r * t, -(.05 + .29 * sin(pi * min(1, t / .72) / 2) ** 2)) for t in (.2, .35, .5, .62, .72)] + [(.72 + .28 * sin(a), -.34 * cos(a)) for a in (.35, .7, 1.05, 1.4, 1.75, 2.1, 2.45, 2.8)] + [(r * t, .05 + .29 * sin(pi * min(1, t / .72) / 2) ** 2) for t in (.72, .62, .5, .35, .2)] + [(0, .05)]
    for x, y, z, s, rt in ((2.5, 0, .1, 1.25, (1.2, .3, 0)), (4.5, 1.6, 1.5, .85, (1.3, -.5, .3)), (1.2, 1.4, -1.5, .7, (.5, .5, 0)), (4.6, -.6, -1.4, .75, (.4, -.6, 0)), (1.4, 2.6, 2.0, .5, (1.7, .3, 0)), (-.4, .2, -2.0, .42, (1.0, -.4, 0))):
        o = bubut(profil, m, (x, y, z), rot=rt, sudut=0); o.scale = (s,) * 3
    langit([(-1, '#1a1f45'), (0, '#141a3c'), (1, '#0b0f28')], .5); bintang(260, 200, .28, 2.2); lampu((-6, -6, 6), 900, 2.5, '#fff2de', (0, 1, 0)); lampu((7, -3, 1), 260, 2, '#ffb3a8', (2.5, 0, 0)); lampu((3, 5, 5), 300, 2, '#9fb6ff', (2.5, 0, 0))
    kamera((0, -12, .4), (.5, 0, .05), 50); return dict(terang=.25)
