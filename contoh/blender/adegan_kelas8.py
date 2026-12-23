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

# ---------- Matematika 4 Relasi dan Fungsi ----------
def k8_jajanan():
    """Donat, apel, es teh, dan semangka dalam empat kotak 5 x 5 satuan."""
    a = mat('adonan', '#d99a52', .6, benjol=.2, frek=6, jarak=.03, ragam=.4, gelap='#b87632'); g = mat('gula', '#f58ab4', .25, lapis=.6); x = -7.5
    def cincin(R, r, m, z, bawah=0): return bubut([(R + r * cos(q), z + r * .82 * sin(q)) for q in [bawah + (2 * pi if not bawah else pi - 2 * bawah) * i / 40 for i in range(41)]], m, (x, 0, 0), sudut=0)
    with Kumpul() as d:
        cincin(1.25, .72, a, 0); bubut([(1.25 + .77 * cos(q), .06 + .63 * sin(q)) for q in [.12 + (pi - .24) * i / 30 for i in range(31)]], g, (x, 0, 0), sudut=0)
        for _ in range(46):
            q, p = random.uniform(0, 2 * pi), random.uniform(.5, pi - .5); R = 1.25 + .77 * cos(p); kubus((.2, .07, .07), (x + R * cos(q), R * sin(q), .09 + .64 * sin(p)), mat('tabur' + str(_ % 4), ('#ffe066', '#7ad0f2', '#ffffff', '#8bd98b')[_ % 4], .4), .03, (0, 0, random.uniform(0, pi)))
    e = induk(d.isi); e.rotation_euler = (rad(34), 0, 0); e.location = (0, 0, -.2)
    m = mat('apel', '#d6312b', .25, lapis=.6, ragam=.5, gelap='#a81f1f', frek2=1.2); x = -2.5
    bubut([(1.72 * sin(q) * (1 - .1 * (1 - cos(q)) / 2 * (q > pi / 2) - .12 * max(0, -cos(q))), 1.62 * cos(q) - .75 * math.exp(-(q / .38) ** 2) + .22 * math.exp(-((pi - q) / .3) ** 2)) for q in [pi * i / 60 for i in range(60, -1, -1)]], m, (x, 0, 0), sudut=0); antara((x, 0, .95), (x + .18, 0, 1.9), .06, mat('tangkai', '#6b4423', .7))
    bola(.55, (x + .7, 0, 1.75), mat('daun', '#4c9a45', .5), (1, .45, .22), rot=(0, -.35, 0))
    x = 2.5; o = wadah(1.15, 3.3, .08, kaca('gelas', '#f6fdff'), (x, 0, -1.8)); t = bubut([(0, .1), (1.03, .1), (1.05, .2), (1.05, 2.7), (0, 2.7)], mat('teh', '#b5561a', .1, tembus=.35, sss=.2), (x, 0, -1.8)); tanpa_bayang(o, t)
    for p, q, z in ((-.35, -.4, .75), (.4, -.2, .8), (0, .4, .7)): kubus((.62, .62, .62), (x + p, q, z), mat('es', '#eef8ff', .08, tembus=.6), .08, (.3 * p, .5, q))
    antara((x - .2, .2, -1.4), (x + .75, .2, 2.4), .09, mat('sedotan', '#2b8ae0', .4))
    x = 7.5; r = 2.2; al = [(r * cos(q), r * sin(q)) for q in [pi + pi * i / 40 for i in range(41)]]
    for s, m, d in ((1, mat('kulit', '#2f8a3b', .35, lapis=.4), .8), (.93, mat('putih', '#e9f6d8', .6), .82), (.87, mat('merah', '#e8413c', .45, sss=.2, ragam=.3, gelap='#cf2f2f'), .84)):
        v = [(a_ * s, -d / 2, b_ * s) for a_, b_ in al] + [(a_ * s, d / 2, b_ * s) for a_, b_ in al]; n = 41
        jala('semangka', v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], m, (x, 0, .95 + (1 - s) * .4), sudut=30)
    for p, z in ((-1.1, .45), (-.5, .1), (.1, .5), (.7, .15), (1.2, .5), (-.75, -.5), (0, -.35), (.65, -.55), (-.1, -1.0)): bola(.1, (x + p, -.42, .95 + z - .55), mat('biji', '#2a1a12', .3), (.7, .4, 1.2), 12)
    _siang(); kamera_datar(20, 14); return dict(tembus=True)

def k8_mesin_minum():
    """Mesin minuman, 36 x 22 satuan. Tombolnya di x = 226 dan 290, y = 62 dan 116 (satuan SVG); lubang keluarnya berpusat di (110, 178)."""
    m = mat('badan', '#2f6fd0', .35, lapis=.5); g = mat('gelap', '#1c2742', .5); p = mat('pelat', '#e9eef8', .4, lapis=.3); X = lambda x: (x - 180) / 10; Z = lambda y: (110 - y) / 10
    kubus((33, 5, 21), (0, 2.6, 0), m, .7, seg=5); kubus((15.4, .5, 12.4), (X(110), 0, Z(80)), g, .3)
    for z in (Z(82), Z(138)): kubus((14.4, 1.6, .25), (X(110), -.4, z), mat('rak', '#a9b6cc', .3, logam=.6), .05)
    for j, z in enumerate((Z(82), Z(138))):
        for i in range(5):
            w = ('#e2563f', '#f2b134', '#5bb56a', '#8d6be0', '#3fb3d9')[(i + 2 * j) % 5]; x = X(110) - 5.6 + i * 2.8
            silinder(.85, 3.1, (x, -.5, z + .15), mat('kaleng' + w, w, .3, logam=.35, lapis=.4), .14); silinder(.72, .1, (x, -.5, z + 3.22), mat('tutup', '#d5dae3', .25, logam=1), .03)
    kubus((13.4, 1.2, 11), (X(258), -.1, Z(89)), p, .5)
    kubus((13, 1.0, 5.6), (X(110), -.1, Z(180)), g, .4)
    for x in (226, 290):
        for y in (62, 116): kubus((5.2, 1.0, 4.2), (X(x), -.6, Z(y)), mat('tombol', '#f6c445', .35, lapis=.5), .5, seg=5)
    _siang(); kamera_datar(36, 4); return dict(tembus=True)
def k8_gelas():
    """Gelas teh, jeruk, susu, dan cokelat dalam empat kotak 5 x 5 satuan."""
    for i, w in enumerate(('#b5561a', '#ff9a1f', '#fbf8f0', '#6b3d22')):
        x = -7.5 + i * 5; o = wadah(1.35, 3.4, .1, kaca('gelas', '#f6fdff'), (x, 0, -1.7)); c = bubut([(0, .12), (1.2, .12), (1.24, .25), (1.24, 2.7), (0, 2.7)], mat('isi' + w, w, .3, sss=.2), (x, 0, -1.7)); tanpa_bayang(o, c)
    _siang(); kamera_datar(20, 14); return dict(tembus=True)

def k8_mesin_fungsi():
    """Mesin fungsi 36 x 15 satuan: corong masuk di kiri (54, 38), layar di tengah (180, 78), pipa keluar di kanan (318, 112) dalam satuan SVG."""
    b = mat('badan', '#5a45c8', .35, lapis=.5); k = mat('kuningan', '#d9a83c', .25, logam=1); g = mat('layar', '#141b38', .25, lapis=.6); X = lambda x: (x - 180) / 10; Z = lambda y: (75 - y) / 10
    kubus((18, 5, 10.6), (0, 2, Z(80)), b, 1.0, seg=6); kubus((13.6, .6, 6.2), (0, -.6, Z(78)), k, .5); kubus((12.8, .6, 5.4), (0, -.8, Z(78)), g, .4)
    pipa([(X(54), 1.6, Z(50)), (X(54), 1.6, Z(84)), (X(60), 1.6, Z(100)), (X(76), 1.6, Z(104)), (X(100), 1.6, Z(104))], .85, k); bubut([(.85, 0), (2.3, 2.6), (2.45, 2.7), (2.2, 2.7), (.7, .1)], k, (X(54), 1.6, Z(52)))
    pipa([(X(262), 1.6, Z(58)), (X(296), 1.6, Z(58)), (X(314), 1.6, Z(62)), (X(318), 1.6, Z(78)), (X(318), 1.6, Z(90))], .95, k); silinder(1.25, .5, (X(318), 1.6, Z(95)), k, .1)
    for x in (-7.2, 7.2): silinder(.9, .9, (x, 1.5, Z(139)), g, .15)
    for i, w in enumerate(('#ff6b5e', '#ffd04d', '#58d68d')): bola(.34, (X(156) + i * 2.4, -.6, Z(38)), mat('lampu' + w, w, .2, pijar=.7))
    _siang(); kamera_datar(36, 8); return dict(tembus=True)

def k8_loker():
    """Tiga loker, 36 x 15 satuan, berpusat di x = 60, 180, 300 (satuan SVG). Hurufnya ditulis kode."""
    m = mat('loker', '#6f8fb5', .4, logam=.35, lapis=.3); d = mat('pintu', '#8fb0d6', .38, logam=.3, lapis=.3); g = mat('celah', '#33445f', .7); k = mat('gagang', '#e4e8ef', .25, logam=1)
    for x in (-12, 0, 12):
        kubus((10.4, 4, 14), (x, 2, 0), m, .25); kubus((9.4, .5, 13), (x, -.1, 0), d, .2)
        for i in range(3): kubus((4.6, .2, .3), (x, -.36, 5.2 - i * .75), g, .08)
        kubus((.5, .6, 2), (x + 3.7, -.5, 0), k, .15); kubus((4.4, .15, 3.6), (x, -.38, .6), mat('label', '#f7f8fb', .6), .2)
    _siang(); kamera_datar(36, 5); return dict(tembus=True)
def k8_kunci():
    """Kunci biru, jingga, dan hijau dalam tiga kotak 8 x 4 satuan."""
    for i, w in enumerate(('#4b72ee', '#f0a63a', '#2fae9f')):
        x = -8 + 8 * i; l = mat('logam', '#cfd5df', .25, logam=1); c = mat('kepala' + w, w, .35, lapis=.5)
        silinder(1.35, .5, (x - 1.9, 0, 0), c, .15); silinder(.34, .7, (x - 2.7, 0, -.05), mat('lubang', '#ffffff', .7), .02); kubus((4, .55, .3), (x + 1.2, 0, .25), l, .08)
        for q, h in ((1.5, .7), (2.2, .5), (2.8, .8)): kubus((.38, h, .3), (x + q, -.2 - h / 2, .25), l, .05)
    _siang(); kamera_datar(24, 78); return dict(tembus=True)

def k8_roda_sandi():
    """Dua piringan kayu sesumbu, 30 x 30 satuan. Hurufnya ditulis kode, dan hanya hurufnya yang berputar."""
    a = kayu('luar', '#c99257', '#a06d3a', .35, 'X', .5, .2); b = kayu('dalam', '#efd3a2', '#d3ab70', .35, 'X', .5, .2); k = mat('kuningan', '#d9a83c', .25, logam=1)
    silinder(14.4, 1, (0, 0, -1), a, .3, seg=128); silinder(10.4, 1, (0, 0, -.2), b, .3, seg=128); silinder(1.2, .7, (0, 0, .8), k, .2)
    bubut([(14.0, 0), (14.4, 0), (14.4, .12), (14.0, .12)], k, (0, 0, 0), seg=128)
    _siang(); kamera_datar(30, 89.9); return dict(tembus=True)

# ---------- Matematika 5 Persamaan Garis Lurus ----------
def k8_lilin_baris():
    """Lilin yang sama setelah 0-4 jam, 36 x 19 satuan. Kakinya di y = 170 dan tingginya 120, 100, 80, 60, 40 satuan SVG, sumbunya di x = 60, 120, ..., 300."""
    l = mat('lilin', '#f3ead6', .45, sss=.4); s = mat('sumbu', '#2a2420', .9); a = mat('api', '#ffb02e', .4, pijar=4); t = mat('tatakan', '#d9a83c', .25, logam=1)
    for i in range(5):
        x, h = -12 + 6 * i, 12 - 2 * i; silinder(1.9, .35, (x, 0, -7.85), t, .1); silinder(.95, h, (x, 0, -7.5), l, .22)
        antara((x, 0, -7.6 + h), (x, 0, -6.9 + h), .07, s); bubut([(0, 0), (.22, .16), (.27, .4), (.14, .85), (0, 1.2)], a, (x, 0, -7.1 + h))
    _siang(1.9); kamera_datar(36, 3); return dict(tembus=True)

def k8_kursi_roda():
    """Kursi roda dari samping menghadap ke kanan, 8 x 8 satuan. Rodanya menyentuh tanah di tepi bawah gambar."""
    b = mat('ban', '#23252c', .7); s = mat('jeruji', '#cfd5df', .25, logam=1); r = mat('rangka', '#3f69e8', .3, lapis=.6); k = mat('jok', '#2b3350', .8)
    for y in (-1.3, 1.3):
        pipa([(-.9 + 2.45 * cos(2 * pi * i / 48), y, -1.3 + 2.45 * sin(2 * pi * i / 48)) for i in range(48)], .2, b, siklik=True)
        pipa([(-.9 + 2.05 * cos(2 * pi * i / 48), y - .25 * (y < 0) + .25 * (y > 0), -1.3 + 2.05 * sin(2 * pi * i / 48)) for i in range(48)], .07, s, siklik=True)
        for i in range(12): q = 2 * pi * i / 12; antara((-.9, y, -1.3), (-.9 + 2.3 * cos(q), y, -1.3 + 2.3 * sin(q)), .035, s, tumpul=0)
        silinder(.35, .3, (-.9, y + .15, -1.3), s, .05, (pi / 2, 0, 0)); silinder(.72, .3, (2.3, y * .8 + .15, -3.05), b, .1, (pi / 2, 0, 0))
        for p, q in (((-1.7, 3.2), (-1.5, -.4)), ((-1.5, -.1), (1.8, -.1)), ((-1.6, 1.3), (1.2, 1.3)), ((1.2, 1.3), (1.4, -.1)), ((1.8, -.1), (2.7, -2.2)), ((2.7, -2.2), (3.5, -2.2)), ((2.1, -.9), (2.3, -2.6))): antara((p[0], y * .85, p[1]), (q[0], y * .85, q[1]), .13, r)
        antara((-1.7, y * .85, 3.2), (-2.5, y * .85, 3.3), .15, k)
    kubus((3.1, 2.1, .4), (.1, 0, .15), k, .15); kubus((.35, 2.1, 2.7), (-1.6, 0, 1.75), k, .15); kubus((1.1, 1.9, .16), (3.1, 0, -2.2), k, .05); kubus((1.7, .4, .22), (.1, -1.1, 1.45), k, .1)
    _siang(); kamera_datar(8.2, 5); return dict(tembus=True)

def k8_paku():
    """Paku payung dari depan, 4 x 4 satuan, berpusat di tengah gambar."""
    m = mat('payung', '#e0493b', .25, lapis=.6); silinder(1.5, .4, (0, 0, 0), m, .18); silinder(.75, .9, (0, 0, .8), m, .2); silinder(1.05, .3, (0, 0, 1.05), m, .14)
    _siang(); kamera_datar(4, 80); return dict(tembus=True)

def k8_cucian():
    """Keranjang berisi 3 dan 5 lipatan pakaian, 36 x 19 satuan, berpusat di x = 90 dan 270 satuan SVG."""
    k = mat('keranjang', '#e9edf5', .5, lapis=.2); W = ('#4b72ee', '#f0a63a', '#2fae9f', '#f6f1e6', '#d9634f')
    for x, n in ((-9, 3), (9, 5)):
        for z in range(4): kubus((11, 6, .85), (x, 0, -4 + z * 1.15), k, .3)
        for a in (-5.1, 0, 5.1): kubus((.8, 6.3, 4.4), (x + a, 0, -2.3), k, .25)
        for i in range(n): kubus((8.6 - .3 * (i % 2), 4.4, 1.25), (x + .15 * (i % 2), 0, .4 + i * 1.3), mat('kain%d' % i, W[i], .95, benjol=.25, frek=5, jarak=.04), .55, seg=5)
    _siang(); kamera_datar(36, 12); return dict(tembus=True)

def k8_rel():
    """Rel lurus dilihat tepat dari atas, 36 x 14 satuan, sampai ke tepi gambar. Kedua batang relnya di y = 40 dan 100 satuan SVG."""
    kubus((60, 30, .4), (0, 0, -.8), mat('kerikil', '#8d8a86', .95, ragam=1, gelap='#5f5c59', frek2=3, benjol=.9, frek=6, jarak=.25), 0)
    b = kayu('bantalan', '#7a5636', '#553a22', .8, 'Y', .5, .4); s = mat('baja', '#c3c9d3', .25, logam=1); g = mat('kaki', '#6d5a50', .7)
    for i in range(-5, 6): kubus((1.7, 10.6, .5), (i * 3.6, 0, -.4), b, .1)
    for y in (-3, 3): kubus((60, 1.1, .2), (0, y, 0), g, .05); kubus((60, .5, .6), (0, y, .3), s, .12)
    _siang(); kamera_datar(36, 89.9); return dict()

def _sepeda(x, z, w):
    f, b = mat('rangka' + w, w, .3, lapis=.6), mat('ban', '#23252c', .7); s = mat('jeruji', '#c9ced8', .3, logam=1); P = lambda a, c: (x + a, 0, z + c)
    for a in (-1.25, 1.25):
        pipa([(x + a + .74 * cos(2 * pi * i / 40), 0, z + .8 + .74 * sin(2 * pi * i / 40)) for i in range(40)], .07, b, siklik=True)
        for i in range(10): t = 2 * pi * i / 10; antara(P(a, .8), P(a + .7 * cos(t), .8 + .7 * sin(t)), .014, s, tumpul=0)
    for p, q in (((-1.25, .8), (-.1, .72)), ((-.1, .72), (-.45, 1.85)), ((-.45, 1.7), (.85, 1.75)), ((-.1, .72), (.85, 1.65)), ((-1.25, .8), (-.42, 1.65)), ((1.25, .8), (.8, 2.05))): antara(P(*p), P(*q), .06, f)
    antara((x + .9, -.35, z + 2.1), (x + .9, .35, z + 2.1), .05, b); kubus((.6, .3, .12), P(-.48, 1.92), b, .05); silinder(.24, .1, (x - .1, .05, z + .72), s, .02, (pi / 2, 0, 0))
def k8_dua_sepeda():
    """Sepeda biru dan sepeda jingga dalam dua kotak 5 x 3 satuan."""
    _sepeda(-2.5, -1.2, '#3f69e8'); _sepeda(2.5, -1.2, '#f0962e'); _siang(); kamera_datar(10, 4); return dict(tembus=True)

def k8_tandon():
    """Tangki berjendela 16 x 18 satuan. Isi tangkinya terlihat di antara x = 28 dan 132, y = 40 dan 160 satuan SVG (lebar 160); airnya digambar kode."""
    r = mat('rangka', '#8fa0ba', .35, logam=.7); d = mat('dasar', '#24304f', .6); k = mat('kran', '#d9a83c', .25, logam=1); X = lambda x: (x - 80) / 10; Z = lambda y: (90 - y) / 10
    kubus((11.6, .4, 13.2), (0, .5, Z(100)), d, .1)
    for x in (22, 138): kubus((1.2, 1.3, 12.6), (X(x), 0, Z(100)), r, .2)
    for y in (34, 166): kubus((12.8, 1.4, 1.2), (0, 0, Z(y)), r, .25)
    pipa([(X(80), .3, Z(2)), (X(80), .3, Z(28))], .55, k); silinder(.95, .5, (X(80), .3, Z(22)), k, .1); pipa([(X(140), .3, Z(152)), (X(152), .3, Z(152)), (X(154), .3, Z(158)), (X(154), .3, Z(168))], .45, k)
    for x in (34, 126): kubus((1, 1.2, 1), (X(x), 0, Z(175)), r, .1)
    _siang(); kamera_datar(16, 2); return dict(tembus=True)

# ---------- Matematika 6 Statistika ----------
def k8_jungkat():
    """Papan, tumpuan, dan pemberat jungkat-jungkit dalam satu lembar 36 x 12 satuan: papan setinggi 1 satuan berpusat di (180, 20), tumpuan 5 x 5 di (60, 80), pemberat 3 x 3 di (180, 80)."""
    p = kayu('papan', '#d9a566', '#b07a40', .5, 'X', .45, .2); kubus((33, 3, 1), (0, 0, 4), p, .2)
    b = mat('besi', '#5a45c8', .35, lapis=.5); bubut([(0, 0), (3.1, 0), (3.1, .5), (.35, 4.7), (0, 4.8)], b, (-12, 0, -4.4), seg=4, rot=(0, 0, pi / 4), sudut=20)
    o = _jingga(); kubus((2.7, 2.7, 2.7), (0, 0, -2), o, .4, seg=5)
    _siang(); kamera_datar(36, 4); return dict(tembus=True)

def k8_kelereng():
    """Kelereng menurut warna: biru 5, jingga 3, hijau 4, merah 2, dalam empat baris; 36 x 16 satuan. Baris di y = 20, 60, 100, 140 dan kelereng di x = 120, 160, ..., 280 satuan SVG."""
    for j, (w, n) in enumerate((('#3f69e8', 5), ('#f0962e', 3), ('#22a58f', 4), ('#d8483a', 2))):
        for i in range(n): bola(1.6, (-6 + 4 * i, 0, 6 - 4 * j), mat('kelereng' + w, w, .08, lapis=1, ragam=.32, gelap='#ffffff', frek2=.4), seg=64)
    _siang(); kamera_datar(36, 3); return dict(tembus=True)

def k8_sasaran():
    """Dua papan panahan dari depan, 36 x 21,6 satuan, berpusat di (90, 92) dan (270, 92) satuan SVG. Lima gelang selebar 15 satuan SVG."""
    b = kayu('bingkai', '#b98a54', '#8a6236', .6, 'X', .5, .2)
    for x in (-9, 9):
        for i, w in enumerate(('#f4f1ea', '#2b3040', '#3f8fe0', '#d9483b', '#f2c53d')): silinder(7.5 - 1.5 * i, .3, (x, 1.6, -.6 + .12 * i), mat('gelang' + w, w, .75, benjol=.15, frek=9, jarak=.02), .03, seg=128)
        bubut([(7.5, 0), (7.8, 0), (7.8, .5), (7.5, .5)], b, (x, 1.6, -.6), seg=128)
    _siang(); kamera_datar(36, 89.9); return dict(tembus=True)

def k8_basket():
    """Bola basket, 6 x 6 satuan."""
    r = 2.6; bola(r, (0, 0, 0), mat('kulit', '#e07a2c', .65, benjol=.5, frek=14, jarak=.03), seg=96); h = mat('alur', '#2a211c', .8); L = lambda f: pipa([tuple(r * 1.002 * c for c in f(2 * pi * i / 96)) for i in range(96)], .07, h, siklik=True)
    a, b = .35, .5; P = lambda x, y, z: (x * cos(b) - y * sin(b), x * sin(b) + y * cos(b), z); Q = lambda x, y, z: P(x, y * cos(a) - z * sin(a), y * sin(a) + z * cos(a))
    L(lambda t: Q(cos(t), sin(t), 0)); L(lambda t: Q(0, cos(t), sin(t)))
    for s in (-1, 1): L(lambda t: Q(s * (.62 + .2 * cos(2 * t)), math.sqrt(max(0, 1 - (.62 + .2 * cos(2 * t)) ** 2)) * cos(t), math.sqrt(max(0, 1 - (.62 + .2 * cos(2 * t)) ** 2)) * sin(t)))
    _siang(); kamera_datar(6, 5); return dict(tembus=True)

# ---------- Matematika 3 Persamaan dan Pertidaksamaan Linear ----------
def k8_anak():
    """Anak berdiri menghadap kanan, 3 x 6 satuan. Telapak kakinya di tepi bawah, rambutnya di tepi atas."""
    from adegan_gerak import orang
    orang({'leher': (.03, 1.75), 'siku': [(.12, .95), (-.1, .95)], 'tangan': [(.22, .15), (-.02, .12)], 'lutut': [(.06, -1.15), (-.03, -1.15)], 'kaki': [(.02, -2.3), (-.07, -2.3)], 'tunduk': .02}, '#f0a02e', '#33415c')
    _siang(); kamera_datar(6.2, 2, (0, 0, .3)); return dict(tembus=True)   # gambar tegak, jadi 6,2 satuan itu tingginya
def k8_perahu():
    """Perahu kayu dari samping, 12 x 3 satuan. Bibirnya di z = 1, dasarnya di z = -1."""
    N, k = 40, kayu('lambung', '#c9713a', '#94491f', .7, 'X', .4, .4); f = lambda t: (1 - abs(t) ** 3.2)
    def badan(u, v):
        t = 2 * u - 1; a = pi * v; w = 1.25 * f(t) + .03; atas = 1 + .45 * abs(t) ** 3; return (5.7 * t * (1 - .1 * sin(a)), -w * cos(a), atas - (atas + 1 - .9 * abs(t) ** 4) * sin(a) ** .7)
    lembar(badan, N, 16, k, tebal=.1); p = kayu('bibir', '#f0dcb4', '#c9a878', .8, 'X')
    for s in (0, 1): pipa([badan(i / 30, s) for i in range(31)], .13, p)
    pipa([(x, y - .02, z) for x, y, z in (badan(.06 + .88 * i / 30, .17) for i in range(31))], .06, mat('strip', '#fbf6ea', .6)); _siang(); kamera_datar(12, 6, (0, 0, .2)); return dict(tembus=True)
def k8_neraca():
    """Bagian timbangan, 36 x 24 satuan: lengan di atas, tiang di kiri, piring di tengah, kantong dan bola di kanan."""
    b, l, r = mat('besi hijau', '#2f8a80', .4, lapis=.4), mat('kuningan', '#e0b04a', .3, logam=1), mat('rantai', '#c99a3c', .35, logam=1)
    antara((-11, 0, 9.6), (11, 0, 9.6), .32, l); bola(.8, (0, 0, 9.6), l); [bola(.42, (x, 0, 9.6), l, seg=24) for x in (-11, 11)]
    kubus((8.4, 3.6, 1.0), (-12, 0, -10.4), b, .3); bubut([(0, 0), (1.5, 0), (1.1, 1.6), (.62, 3.6), (.5, 16.4), (0, 16.8)], b, (-12, 0, -9.9))
    bubut([(0, 0), (4.2, .1), (5.7, .55), (6.0, .95), (5.8, .98), (5.5, .72), (4.0, .32), (0, .24)], l, (2, 0, -8.6)); [antara((2, 0, 2.2), (2 + 5.85 * cos(q), 5.85 * sin(q), -7.7), .09, r) for q in (0, pi / 2, pi)]; bola(.3, (2, 0, 2.2), l, seg=20)
    k, t = mat('kantong', '#4b72ee', .9, benjol=.3, frek=10), mat('tali', '#f3d27a', .7); bubut([(0, 0), (1.05, 0), (1.45, .7), (1.25, 1.75), (.5, 2.4), (.44, 2.6), (.8, 3.2), (.6, 3.15), (0, 2.9)], k, (13, 0, -1)); pipa([(13 + .54 * cos(2 * pi * i / 16), .54 * sin(2 * pi * i / 16), 1.5) for i in range(16)], .12, t, siklik=True)
    bola(.82, (13, 0, -6), mat('bola berat', '#f0962e', .15, lapis=.9)); _siang(); kamera_datar(36, 12); return dict(tembus=True)
def k8_bungkus():
    """Kotak kado yang sisi depannya terbuka, 36 x 32 satuan: luar (17 x 13), tengah (12 x 8,6), inti (6,6 x 5), dan papan angka."""
    def kotak(x, z, W, H, D, w, pita, t=.8, padat=False):
        m, p = mat('kado' + w, w, .5, lapis=.3), mat('pita' + pita, pita, .4, lapis=.4)
        if padat: kubus((W, D, H), (x, 0, z + H / 2), m, .25)
        else: [kubus(u, q, m, .12) for u, q in (((W, D, t), (x, 0, z + t / 2)), ((W, D, t), (x, 0, z + H - t / 2)), ((t, D - .06, H - 2 * t + .3), (x - W / 2 + t / 2 + .03, 0, z + H / 2)), ((t, D - .06, H - 2 * t + .3), (x + W / 2 - t / 2 - .03, 0, z + H / 2)))]; kubus((W - 1.2 * t, .3, H - 1.2 * t), (x, D / 2 - .15, z + H / 2), mat('dalam' + w, campur(w, '#ffffff', .55), .7), 0)
        kubus((W * .1, D + .1, .1), (x, 0, z + H + .02), p, .02)
        for s in (-1, 1): pipa([(x, 0, z + H + .15), (x + s * .9, 0, z + H + 1.25), (x + s * 1.9, 0, z + H + .95), (x + s * 1.3, 0, z + H + .2), (x, 0, z + H + .15)], .2, p)
        bola(.3, (x, -.1, z + H + .25), p, seg=20)
    kotak(-8.5, .5, 17, 13, 5, '#2f62d9', '#f4f1e6'); kotak(10, 2, 12, 8.6, 4.6, '#37a06b', '#f3d27a', .75); kotak(-11, -13.5, 6.6, 5, 4.2, '#f0a02e', '#d9493a', padat=True)
    kubus((9.4, .8, 7), (3, 0, -10), kayu('papan angka', '#f2d8a2', '#d2ae70', .6, 'X', .5, .3), .5); _siang(); kamera_datar(36, 8); return dict(tembus=True)
def k8_nampan():
    """Baki 8 x 4,6, kotak bekal 3,4 x 2,6 x 2,2, dan apel berjari-jari 0,85; berjajar dalam 36 x 9 satuan, dilihat agak dari atas."""
    kubus((8, 4.6, .4), (-12, 0, -.2), kayu('baki', '#d9a566', '#a9743f', .7, 'X', .45, .3), .2); [kubus(u, p, kayu('baki', '#d9a566', '#a9743f', .7, 'X', .45, .3), .1) for u, p in (((8, .3, .45), (-12, -2.2, .15)), ((8, .3, .45), (-12, 2.2, .15)), ((.3, 4.6, .45), (-15.9, 0, .15)), ((.3, 4.6, .45), (-8.1, 0, .15)))]
    kubus((3.4, 2.6, 1.9), (0, 0, .95), mat('bekal', '#2f62d9', .4, lapis=.4), .28); kubus((3.6, 2.8, .5), (0, 0, 2.05), mat('tutup bekal', '#7ea2ff', .4, lapis=.4), .18)
    bubut([(0, .2), (.42, .04), (.8, .25), (.95, .88), (.74, 1.5), (.3, 1.58), (0, 1.38)], mat('apel', '#d23b2f', .3, lapis=.6, ragam=.25, gelap='#e88a3c', frek=1), (11, 0, 0)); antara((11, 0, 1.4), (11.14, 0, 2.0), .07, mat('tangkai', '#5b3b24', .8)); bola(.34, (11.45, 0, 1.92), mat('daun', '#5fa04a', .6), (1.3, .6, .2), 16)
    _siang(); kamera_datar(36, 26, (0, 0, .7)); return dict(tembus=True)
def k8_papanukur():
    """Papan pengukur tinggi, 2,4 x 20 satuan, dari depan. Gambarnya tegak: 21 satuan itu tingginya."""
    kubus((2.4, .5, 20), (0, 0, 0), kayu('papan ukur', '#f2d8a2', '#cfa968', .5, 'Z', .5, .2), .25); _siang(); kamera_datar(21, 2); return dict(tembus=True)
def k8_koin():
    """Tumpukan 40 koin, masing-masing setebal 0,4 satuan. Gambarnya tegak: 17,4 satuan itu tingginya."""
    k = mat('koin', '#f6cf58', .34, logam=.75); random.seed(8); [silinder(1.1, .37, (random.uniform(-.04, .04), 0, -8 + .4 * j), k, .06) for j in range(40)]; _siang(); kamera_datar(17.4, 14); return dict(tembus=True)
