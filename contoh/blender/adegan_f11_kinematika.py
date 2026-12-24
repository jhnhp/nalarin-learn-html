"""Fisika Kelas 11 bab 2, Kinematika. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG.
Yang dilihat dari atas memakai _atas(): titik SVG (x, y) ada di (x/10 - 18, H/20 - y/10)."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, _di, _jalan, cakram, cincin, kapsul, profil, orang, ban, DIAM
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _padang
from adegan_trigonometri import _anak, _semak, _helai, _belakang
from adegan_sistem_linear import _mobil, _motor
from adegan_m11_lingkaran import _atas
from adegan_kelas9 import _perahu

# ---------- pelajaran 1: posisi dan perpindahan ----------
MELAMBAI = dict(DIAM, siku=((.5, 2.35), (.2, 1.0)), tangan=((.35, 3.5), (.95, .75)))
def _jalan_raya(y0, y1, panjang=90, z=0, putus=True):
    """Jalan aspal membujur sumbu x, dari y0 sampai y1, dengan trotoar di kedua tepinya."""
    y = (y0 + y1) / 2; kubus((panjang, y1 - y0, .1), (0, y, z), mat('aspal jalan', '#626873', .9, benjol=.25, frek=26, ragam=.22, gelap='#50555f', frek2=1.4), 0); t = mat('trotoar', '#d6cebf', .85, benjol=.2, frek=14); k = mat('kerb', '#f3efe6', .7)
    for s, e in ((-1, y0), (1, y1)): kubus((panjang, 1.7, .22), (0, e + s * .95, z + .09), t, .03); kubus((panjang, .16, .26), (0, e + s * .08, z + .09), k, .03)
    if putus: p = mat('marka', '#f7f4ea', .7); [kubus((1.7, .13, .02), (x, y, z + .06), p, 0) for x in range(-42, 43, 4)]
def _ojek(pos, putar=0, s=1, jaket='#1f9a5c', cat='#d9372e'):
    """Motor bebek dengan pengemudi berjaket, menghadap sumbu x positif; panjangnya kira-kira 4 satuan."""
    with Kumpul() as g:
        c, d, h = mat('cat motor' + cat, cat, .25, lapis=1), mat('mesin', '#4b505c', .4, logam=.7), mat('jok', '#22242b', .7); [(ban(x, -.13, .62, .62, .26), cakram(x, -.16, .62, .30, .32, mat('velg', '#c9ced8', .3, logam=1))) for x in (-1.45, 1.45)]
        profil([(-1.9, 1.35), (-1.5, 1.6), (-.3, 1.35), (.35, .95), (.75, 1.9), (1.0, 1.95), (.95, 1.2), (.65, .62), (-.6, .62), (-1.0, 1.05)], .55, c, 0, .08); profil([(1.0, 1.15), (1.5, 1.42), (2.0, 1.15), (1.5, 1.27)], .3, c, 0, .03); kubus((1.5, .5, .2), (-.85, 0, 1.62), h, .08); kubus((.9, .45, .5), (-.3, 0, .62), d, .1)
        antara((1.45, 0, .62), (.95, 0, 2.0), .07, d); antara((.85, -.55, 2.15), (.85, .55, 2.15), .06, h); antara((-1.9, -.32, .6), (-.3, -.32, .5), .1, mat('knalpot', '#b9bec9', .25, logam=1)); bola(.17, (1.08, 0, 1.78), mat('lampu', '#fff3c8', .1, pijar=.7)); [antara((.85, y, 2.15), (.8, y * 1.25, 2.6), .03, h) for y in (-.4, .4)]; [bola(.13, (.8, y, 2.66), h, (.4, 1.2, .9), 20) for y in (-.52, .52)]
        with Kumpul() as o: orang(dict(leher=(.35, 1.95), siku=((.95, .95),) * 2, tangan=((1.75, .55),) * 2, lutut=((1.2, -.25),) * 2, kaki=((1.25, -1.35),) * 2), baju=jaket, celana='#2c3344', helm=jaket, dy=.42)
        induk(o.isi, (-.8, 0, 1.95), skala=.7)
    return induk(g.isi, pos, (0, 0, putar), s)
def _kios(x, y, putar=0, w='#d9372e', s=1):
    """Kios kecil bertenda garis-garis, menghadap sumbu -y sebelum diputar."""
    with Kumpul() as g:
        d, k, p = mat('dinding kios' + w, w, .5, lapis=.3), kayu('meja kios', '#d9a566', '#a8743f', 1, 'X'), mat('putih kios', '#fbf5ea', .6); kubus((3.0, .16, 2.7), (0, .95, 1.35), d, .03); [kubus((.16, 2.0, 2.7), (a, 0, 1.35), d, .03) for a in (-1.42, 1.42)]; kubus((3.0, .16, 1.0), (0, -.95, .5), d, .03); kubus((3.3, .8, .12), (0, -1.05, 1.06), k, .03); kubus((3.2, 2.3, .14), (0, 0, 2.76), d, .04)
        for i in range(8): m = d if i % 2 == 0 else p; kubus((.42, 1.25, .06), (-1.47 + .42 * i, -1.45, 2.42), m, .02, (.42, 0, 0)); bola(.2, (-1.47 + .42 * i, -2.0, 2.14), m, (1, .35, .8), 20)
        for i, c in enumerate(('#f0b429', '#37a06b', '#e0722f', '#2f62d9', '#f0b429', '#d978c9')): silinder(.16, .34, (-1.1 + .44 * i, -1.05, 1.12), mat('toples' + c, c, .25, lapis=.8), .04); silinder(.13, .06, (-1.1 + .44 * i, -1.05, 1.46), p, .02)
        kubus((2.6, .1, .06), (0, .7, 1.75), k, .01); [kubus((.3, .3, .42), (-1.0 + .4 * i, .68, 2.0), mat('kotak' + c, c, .5), .03) for i, c in enumerate(('#f0b429', '#5fa8d8', '#37a06b', '#e88f95', '#f6f1e6', '#8a6bd1'))]
    return induk(g.isi, (x, y, .1), (0, 0, putar), s)
def f11k_ojek():
    """Pengemudi ojek berhenti di jalan. Calon penumpangnya melambai di seberang, di sebelah kios merah."""
    _padang(); _jalan_raya(-2.6, 2.4); _ojek((-1.9, -.7, .05), .14, .74); _kios(5.6, 5.0, 0, s=1.05); _anak(2.7, 3.35, .2, .47, pi + .95, MELAMBAI, baju='#f0b429', celana='#2f4a7a', kuncir=True)
    rumah(-8.5, 9.6, 0, 6.5, 4.6, 3.1, '#f6e6cd', '#c25d3c'); rumah(1.8, 11.5, 0, 6.2, 4.4, 3.1, '#dfe9ee', '#7a8fb0'); rumah(13.5, 10, 0, 6, 4.4, 3.2, '#f3dfc9', '#b9563c')
    [pohon(x, y, 0, s) for x, y, s in ((-3.6, 6.4, 1.5), (10.6, 6.4, 1.6), (-14.5, 6.2, 1.7), (17, 6.6, 1.6))]; [_semak(x, y, r) for x, y, r in ((-6.2, 5.6, .7), (-10.8, 5.7, .8), (.3, 6.6, .8), (14, 6.3, .8))]; _belakang(19); _siang((.55, .6, -.8), 3.1); kamera((-.6, -11.6, 5.0), (1.6, 1.9, 1.3), 42); return dict(terang=.1)

def _petak_kota(cx, cy, L):
    """Satu petak biasa: rumput, kadang rumah beratap limas, dan beberapa pohon."""
    u = random.random(); kubus((L, L, .1), (cx, cy, .03), mat('rumput kota', random.choice(('#a9cf8c', '#9cc67e', '#b5d79a')), .95), .05)
    if u < .62:
        w, d = random.uniform(1.0, 1.4), random.uniform(.8, 1.0); w, d = (w, d) if random.random() < .5 else (d, w); x, y, t = cx + random.uniform(-.35, .35) * (L - w), cy + random.uniform(-.35, .35) * (L - d), .55; kubus((w * .9, d * .9, t), (x, y, t / 2), mat('tembok', '#f6efe2', .9), .02); _atap(x, y, w, d, t, random.choice(('#d9775a', '#c9643f', '#e39a6b', '#7f9fc4', '#b9826a')))
    for _ in range(random.randint(1, 3) if u < .62 else random.randint(3, 5)): r = random.uniform(.16, .27); bola(r, (cx + random.uniform(-.5, .5) * (L - 2 * r), cy + random.uniform(-.5, .5) * (L - 2 * r), .25 + r), mat('daun kota', random.choice(('#5f9f4c', '#74b05a', '#4e8b46')), .9, benjol=.8, frek=5, jarak=.1), goyang=.2, frek=3, seg=24)
def _atap(x, y, w, d, t, warna_, naik=.5):
    v = [(x - w / 2, y - d / 2, t), (x + w / 2, y - d / 2, t), (x + w / 2, y + d / 2, t), (x - w / 2, y + d / 2, t)]; v += [(x - w / 2, y, t + naik), (x + w / 2, y, t + naik)] if w >= d else [(x, y - d / 2, t + naik), (x, y + d / 2, t + naik)]
    jala('atap', v, [(0, 1, 5, 4), (2, 3, 4, 5), (3, 0, 4), (1, 2, 5)] if w >= d else [(1, 2, 5, 4), (3, 0, 4, 5), (0, 1, 4), (2, 3, 5)], mat('atap ' + warna_, warna_, .7), halus=False)
def _masjid(cx, cy, L):
    p, h = mat('dinding masjid', '#fbf7ee', .7), mat('kubah', '#2f9e78', .3, lapis=.7); kubus((L, L, .1), (cx, cy, .03), mat('pelataran', '#e7dcc6', .9), .05); kubus((1.75, 1.75, .8), (cx, cy, .4), p, .04); kubus((1.95, 1.95, .1), (cx, cy, .82), p, .03); bola(.62, (cx, cy, .9), h); bola(.09, (cx, cy, 1.6), mat('puncak', '#e8b93c', .3, logam=1)); [bola(.17, (cx + a * .78, cy + b * .78, .92), h, seg=24) for a in (-1, 1) for b in (-1, 1)]; silinder(.13, 2.0, (cx + 1.08, cy - 1.08, 0), p, .02); bola(.17, (cx + 1.08, cy - 1.08, 2.05), h, seg=24)
def _sekolah(cx, cy, L):
    kubus((L, L, .1), (cx, cy, .03), mat('halaman', '#b5d79a', .95), .05); [(kubus((w * .94, d * .92, .6), (cx + x, cy + y, .3), mat('tembok sekolah', '#fdf3dc', .9), .02), _atap(cx + x, cy + y, w, d, .6, '#d9553c', .38)) for x, y, w, d in ((0, .88, 2.4, .72), (-.9, -.2, .68, 1.5), (.9, -.2, .68, 1.5))]
    kubus((.86, 1.2, .02), (cx, cy - .35, .09), mat('lapangan', '#7f9fc4', .8), 0); antara((cx, cy - 1.1, 0), (cx, cy - 1.1, 1.8), .04, mat('tiang bendera', '#c9ced8', .3, logam=1)); [kubus((.5, .02, .16), (cx + .27, cy - 1.1, z), mat('kain' + w, w, .7), 0) for z, w in ((1.7, '#e0342c'), (1.54, '#ffffff'))]
def _pasar(cx, cy, L):
    kubus((L, L, .1), (cx, cy, .03), mat('lantai pasar', '#d9c7a4', .9), .05)
    for i in range(3):
        for j in range(3):
            x, y, a = cx - .86 + .86 * i, cy - .86 + .86 * j, .37; c = ('#e0483a', '#f0b429', '#2f62d9', '#37a06b', '#e0722f')[(i * 2 + j * 3) % 5]; jala('tenda', [(x - a, y - a, .5), (x + a, y - a, .5), (x + a, y + a, .5), (x - a, y + a, .5), (x, y, .82)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('tenda' + c, c, .7), halus=False)
def _kota(x0, y0, kolom, baris, P, H, khusus, benih=5):
    """Kota kecil dari atas dengan jalan di setiap garis petak. khusus: {(kolom, baris): bangunan}, dihitung dari kiri atas."""
    random.seed(benih); q = P / 10; X, Y = lambda x: x / 10 - 18, lambda y: H / 20 - y / 10; kubus((kolom * q + 1, baris * q + 1, .3), (X(x0 + kolom * P / 2), Y(y0 + baris * P / 2), -.15), mat('jalan kota', '#c9ced9', .9), .12)
    for i in range(kolom):
        for j in range(baris): khusus.get((i, j), _petak_kota)(X(x0 + P * (i + .5)), Y(y0 + P * (j + .5)), q - .95)
def f11k_peta():
    """Peta 360 x 252, satu petak 36 satuan. Persimpangan kiri atas ada di (18, 18)."""
    _kota(18, 18, 9, 6, 36, 252, {(0, 4): _masjid, (8, 3): _sekolah, (3, 0): _pasar}); return _atas()
def f11k_ojek_atas():
    """Motor ojek dari atas, 40 x 40, menghadap ke kanan."""
    j, h = mat('jaket', '#1f9a5c', .5), mat('helm', '#1f9a5c', .2, lapis=1); s = 1.12
    with Kumpul() as g: _motor((0, 0, 0), '#d9372e'); kapsul((-.3, -.32, 1.6), (.3, -.32, 1.6), .2, j); [kapsul((x * .34, -.3, 1.6), (x * .42, .46, 1.32), .11, j, .09) for x in (-1, 1)]; bola(.36, (0, -.2, 2.0), h); kubus((.44, .16, .2), (0, .12, 2.0), mat('kaca helm', '#1d2430', .08, lapis=1), .06)
    induk(g.isi, (0, 0, 0), (0, 0, -pi / 2), s); return _atas(4)

# ---------- pelajaran 2: kelajuan rata-rata ----------
CAT = ('#d9372e', '#2f62d9', '#f4f1ea', '#f0b429', '#4b505c', '#37a06b', '#c9ced8', '#8a4bd1')
def _truk(p, w='#f0b429', putar=0, s=1):
    """Truk boks menghadap sumbu y positif, 1,9 x 5,2."""
    with Kumpul() as g:
        c, k, b = mat('kabin' + w, w, .3, lapis=.8), mat('kaca truk', '#1f2c3f', .06, lapis=1), mat('ban', '#22252d', .8); kubus((1.8, 1.3, 1.5), (0, 1.85, 1.15), c, .16, seg=5); kubus((1.6, .1, .62), (0, 2.49, 1.45), k, .04); kubus((1.9, 3.6, 2.1), (0, -.75, 1.65), mat('boks', '#eef0f4', .5, lapis=.2), .06); kubus((1.5, 4.8, .3), (0, 0, .5), mat('rangka truk', '#3a3f4b', .6), .05)
        [silinder(.44, .28, (x - .14, y, .44), b, .05, (0, pi / 2, 0)) for x in (-.78, .78) for y in (-1.9, -.9, 1.75)]; [kubus((.3, .06, .16), (x, -2.57, .72), mat('lampu rem', '#d9302c', .3, pijar=.3), .03) for x in (-.7, .7)]
    return induk(g.isi, p, (0, 0, putar), s)
def f11k_tol():
    """Jalan tol: lajur kiri macet menjauhi kamera, lajur kanan nyaris kosong."""
    _padang('#97c072', '#79aa58'); a = mat('aspal tol', '#666c78', .9, benjol=.2, frek=20, ragam=.15, gelap='#575d69', frek2=.8); kubus((23, 190, .1), (0, 60, 0), a, 0); p = mat('marka tol', '#f7f4ea', .7); [kubus((.16, 190, .02), (x, 60, .06), p, 0) for x in (-11, -1.15, 1.15, 11)]
    [kubus((.16, 2.4, .02), (x, y, .06), p, 0) for x in (-7.7, -4.4, 4.4, 7.7) for y in range(-22, 130, 6)]; profil([(-.42, .05), (-.16, .5), (-.1, 1.0), (.1, 1.0), (.16, .5), (.42, .05)], 190, mat('pembatas', '#dcd8cf', .85), 60, .03); g = mat('pagar tol', '#c9ced8', .35, logam=.8)
    for x in (-12.1, 12.1): kubus((.1, 190, .34), (x, 60, .72), g, .02); [kubus((.14, .14, .8), (x, y, .4), g, .02) for y in range(-14, 120, 4)]
    r = random.Random(4)
    for j, x in enumerate((-9.4, -6.05, -2.75)):
        y = -9.5 + 1.7 * j
        while y < 92:
            if r.random() < .13: _truk((x, y + .8, .05), r.choice(('#f0b429', '#2f62d9', '#37a06b')), 0, 1.02); y += 7.0 + r.uniform(0, .8)
            else: _mobil((x + r.uniform(-.15, .15), y, .05), r.choice(CAT), 0, 1.18); y += 5.1 + r.uniform(0, 1.0)
    _mobil((6.05, 1.5, .05), '#d9372e', pi, 1.18); _mobil((2.8, 31, .05), '#f4f1ea', pi, 1.18); _mobil((9.4, 62, .05), '#2f62d9', pi, 1.18)
    t = mat('tiang gapura', '#aab1be', .4, logam=.6); [antara((x, 34, 0), (x, 34, 8.6), .2, t) for x in (-12.6, 12.6)]; antara((-12.6, 34, 8.3), (12.6, 34, 8.3), .16, t); antara((-12.6, 34, 7.4), (12.6, 34, 7.4), .12, t); [kubus((7.2, .2, 2.4), (x, 33.8, 7.8), mat('papan hijau', '#1f7a4d', .5, lapis=.3), .1) for x in (-6.2, 6.2)]; [kubus((5.4, .04, .22), (x, 33.67, z), p, .02) for x in (-6.2, 6.2) for z in (8.25, 7.5)]
    [pohon(s * (15.5 + (y * 7) % 5), y, 0, 1.9 + .1 * (y % 5)) for y in range(4, 110, 8) for s in (-1, 1)]; [cemara(x, 118 + x % 7, 0, 13) for x in range(-90, 92, 7)]
    langit([(-1, '#a9c0a0'), (0, '#fdebd0'), (.3, '#a9d2f5'), (1, '#5b9fe2')], .7); matahari((.6, .55, -.8), 3.1, '#ffe9c4', 2); kamera((.4, -19.5, 10.6), (0, 15, 1.7), 36); return dict(terang=.1)
def f11k_tol_samping():
    """Latar alat 360 x 96: perumahan di kiri, gedung kota di kanan, jalan tol di depannya. Permukaan jalan di y = 84."""
    H = 96; z = _di(0, 84, H)[1]; kubus((36.6, 6, .5), (0, 0, z - .25), mat('aspal', '#6b717d', .9), .1); kubus((36.6, .2, .06), (0, -2.9, z + .02), mat('marka', '#f7f4ea', .7), .02); kubus((36.6, 9, .3), (0, 7, z - .1), mat('rumput latar', '#a9cf8c', .95), .05)
    for x, w, a in ((-16.0, '#f6e6cd', '#c25d3c'), (-12.6, '#dfe9ee', '#7f9fc4')): kubus((2.7, 1.8, 1.7), (x, 5, z + .85), mat('dinding' + w, w, .85), .04); jala('atap', [(x - 1.6, 3.8, z + 1.65), (x + 1.6, 3.8, z + 1.65), (x + 1.6, 6.2, z + 1.65), (x - 1.6, 6.2, z + 1.65), (x, 5, z + 3.0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('atap' + a, a, .7), halus=False); kubus((.6, .06, 1.1), (x - .4, 4.05, z + .55), mat('pintu', '#8a5a38', .6), .02); kubus((.7, .06, .6), (x + .65, 4.05, z + .95), mat('jendela', '#8fc1d8', .1, lapis=.6), .02)
    k = mat('kaca gedung', '#5c8fc9', .15, lapis=.8)
    for x, w, t, c in ((11.0, 2.3, 5.4, '#e8e2d5'), (13.7, 2.5, 7.4, '#cfd8e6'), (16.4, 2.2, 4.6, '#f0dcc4')):
        kubus((w, 1.8, t), (x, 5, z + t / 2), mat('gedung' + c, c, .7), .05); [kubus((w * .74, .06, .34), (x, 4.07, z + .8 + .72 * i), k, .02) for i in range(int((t - .9) / .72) + 1)]
    for x, s in ((-9.6, .85), (-5.4, .7), (-1.6, .95), (2.6, .75), (6.0, .9), (8.6, .7)): pohon(x, 5.5, z, s)
    return _selesai(36, 7)
def f11k_mobil():
    """Mobil dari samping, 60 x 30, menghadap ke kanan; bannya menyentuh tepi bawah y = 28."""
    from adegan_gerak import mobil
    mobil(0, _di(0, 28, 30)[1], '#e0722f', 1.36); return _selesai(6, 7)

# ---------- pelajaran 3: gerak relatif ----------
def _pesawat(pos, putar=0, s=1, w='#2f62d9'):
    """Pesawat penumpang menghadap sumbu x positif, panjangnya kira-kira 12 satuan."""
    with Kumpul() as g:
        b, c, k = mat('badan pesawat', '#f7f8fb', .25, lapis=.8), mat('ekor' + w, w, .3, lapis=.7), mat('jendela pesawat', '#26394f', .1, lapis=1); kapsul((-4.2, 0, 0), (4.0, 0, 0), .95, b); bola(.95, (4.0, 0, 0), b, (2.0, 1, 1)); antara((-4.2, 0, 0), (-6.6, 0, .5), .94, b, .24, tumpul=0); bola(.24, (-6.6, 0, .5), b)
        for t in (1, -1): lempeng([(1.5, .6 * t), (-1.0, 6.4 * t), (-2.0, 6.4 * t), (-1.4, .6 * t)][::t], .14, b, (0, 0, -.42), tumpul=.03); lempeng([(-5.3, .2 * t), (-6.5, 2.4 * t), (-7.1, 2.4 * t), (-6.6, .2 * t)][::t], .1, b, (0, 0, .5), tumpul=.02); kapsul((.9, 2.4 * t, -1.0), (-.7, 2.4 * t, -1.0), .44, c)
        profil([(-4.8, .7), (-6.3, 3.1), (-7.1, 3.1), (-6.7, .5)], .16, c, 0, .04); [bola(.12, (x * .5, -.93, .22), k, (1, .3, 1.3), 16) for x in range(-8, 9)]; kubus((.7, 1.3, .34), (5.05, 0, .42), k, .12, (0, .35, 0))
    return induk(g.isi, pos, (0, 0, putar), s)
def f11k_travelator():
    """Bandara: satu orang berjalan di atas travelator, adiknya berjalan di lantai dengan langkah yang sama."""
    kubus((80, 60, .2), (0, 10, -.1), mat('lantai bandara', '#e4dfd6', .5, lapis=.15), 0); g = mat('garis lantai', '#cbc5ba', .6); [kubus((.05, 60, .01), (x, 10, .005), g, 0) for x in range(-30, 31, 3)]; [kubus((80, .05, .01), (0, y, .005), g, 0) for y in range(-14, 16, 3)]
    b, p, k = mat('ban travelator', '#2b2f38', .7), mat('pegangan', '#17191f', .35, lapis=.6), mat('kaca pagar', '#d6ebf2', .3, alfa=.16); kubus((44, 2.3, .16), (0, 0, .08), b, .02); [kubus((.05, 2.1, .02), (-21.8 + .55 * i, 0, .17), mat('alur', '#565c69', .6), 0) for i in range(80)]
    for y in (-1.3, 1.3): kubus((44, .1, 1.15), (0, y, .7), k, .02); kubus((44, .3, .2), (0, y, .1), mat('rangka pagar', '#aeb6c2', .3, logam=.8), .04); pipa([(x, y, 1.38) for x in range(-22, 23, 2)], .1, p)
    q = .16; _anak(.9, 0, .17, .56, 0, _jalan(q), baju='#d9372e', celana='#33415c'); _anak(-2.3, -2.7, 0, .47, 0, _jalan(q), baju='#f0b429', celana='#2f4a7a', kuncir=True)
    with Kumpul() as t: kubus((.95, .55, 1.25), (0, 0, .82), mat('koper', '#2f8f83', .35, lapis=.6), .14); [kubus((.97, .57, .03), (0, 0, z), mat('koper gelap', '#23756b', .4), .01) for z in (.55, .82, 1.09)]; [antara((x, 0, 1.4), (x, 0, 2.05), .03, g) for x in (-.18, .18)]; kubus((.46, .08, .08), (0, 0, 2.05), p, .03); [bola(.09, (x, y, .1), p, seg=16) for x in (-.35, .35) for y in (-.18, .18)]
    induk(t.isi, (-.75, -.3, .17), (0, .32, 0), .84)
    d = mat('tiang jendela', '#f1f3f6', .4); [kubus((.22, .3, 9), (x, 7, 4.5), d, .03) for x in range(-32, 33, 4)]; [kubus((70, .3, .22), (0, 7, z), d, .03) for z in (.12, 4.4, 8.8)]; kubus((120, 60, .2), (0, 38, -.5), mat('landasan', '#8d96a3', .9, ragam=.1), 0); _pesawat((3.4, 19, 2.0), pi + .28, .95, '#1f9a7c'); [antara((x, 19 + y, -.4), (x, 19 + y, 1.2), .16, p) for x, y in ((-1.0, 0), (4.8, 1.6), (4.8, -1.6))]
    [cemara(x, 62, -.4, 6 + x % 3) for x in range(-50, 52, 5)]; [kubus((3.4, .9, .1), (x, 4.8, .85), mat('kursi tunggu', '#3f68c0', .5, lapis=.3), .05) for x in (-9.5, 8.6)]; [kubus((3.4, .1, .9), (x, 5.25, 1.35), mat('kursi tunggu', '#3f68c0', .5, lapis=.3), .05) for x in (-9.5, 8.6)]; [kubus((.1, .7, .8), (x + a, 4.8, .4), d, .02) for x in (-9.5, 8.6) for a in (-1.4, 1.4)]
    langit([(-1, '#c9ccd4'), (0, '#fff4e2'), (.35, '#b5d8f5'), (1, '#6aa8e6')], .95); matahari((-.35, -.75, -.75), 2.3, '#fff0d8', 3); lampu((-5, -10, 11), 900, 8, '#ffffff', (0, 0, 0)); kamera((-1.8, -12.4, 4.9), (.35, 1.0, 1.55), 36); return dict(terang=.12)
MIRING_REL = 28
def _krl(w):
    """Gerbong kereta 15 satuan, kedua ujungnya sama supaya arahnya tidak tertebak dari bentuknya. Roda di z = 0."""
    b, c, k, d = mat('badan kereta', '#eef1f6', .3, lapis=.8), mat('pita kereta' + w, w, .3, lapis=.7), mat('kaca kereta', '#1f2c3f', .08, lapis=1), mat('bawah kereta', '#3a3f4b', .7); kubus((15, 2.4, 2.2), (0, 0, 1.6), b, .32, seg=6); kubus((15.06, 2.44, .5), (0, 0, .92), c, .2, seg=5); kubus((13.6, 1.9, .5), (0, 0, .4), d, .1)
    for i in range(5): x = -5.6 + 2.8 * i; kubus((1.5, .06, .74), (x, -1.2, 2.0), k, .03)
    for x in (-4.2, -1.4, 1.4, 4.2): kubus((.86, .06, 1.7), (x, -1.21, 1.62), mat('pintu kereta', '#d5dbe6', .35, lapis=.6), .03); kubus((.6, .07, .62), (x, -1.22, 2.02), k, .02)
    for x in (-3.6, 0, 3.6): kubus((1.9, 1.3, .26), (x, 0, 2.8), mat('pendingin', '#c3cad6', .5), .08)
    kubus((15.02, 1.0, .1), (0, 0, 2.71), c, .04); [silinder(.32, .2, (x, -.72, .32), d, .03, (pi / 2, 0, 0)) for x in (-5.8, -4.6, 4.6, 5.8)]
def f11k_kereta_merah():
    """160 x 48; rel ada di y = 36."""
    _krl('#d9372e'); return _selesai(16, MIRING_REL, (0, 0, 1.2 / cos(rad(MIRING_REL))))
def f11k_kereta_kuning(): _krl('#f0b429'); return _selesai(16, MIRING_REL, (0, 0, 1.2 / cos(rad(MIRING_REL))))
def f11k_stasiun():
    """Latar 364 x 190 yang berulang setiap 360 (kelebihan 2 di tiap sisi menutup sambungannya): peron di belakang, rel merah di y = 84, rel kuning di y = 160."""
    m = rad(MIRING_REL); L = lambda y_svg, z=0: ((95 - y_svg) / 10 - z * cos(m)) / sin(m); a, b = L(84), L(160); kubus((80, 70, .3), (0, 0, -.33), mat('rumput rel', '#a9cf8c', .95, benjol=.3, frek=5, ragam=.15, gelap='#93bd74'), 0)
    for y in (a, b):
        kubus((80, 3.6, .2), (0, y, -.12), mat('kerikil', '#b9b4aa', .95, benjol=.9, frek=16, jarak=.08, ragam=.3), .05); [kubus((.42, 2.9, .12), (-29.4 + 1.2 * i, y, -.02), kayu('bantalan', '#9a7450', '#6e4f33', 1, 'Y'), .02) for i in range(50)]; [kubus((80, .13, .12), (0, y + e, .05), mat('rel', '#c9ced8', .25, logam=1), .02) for e in (-.72, .72)]
    y0 = a + 2.3; kubus((80, 5.2, 1.0), (0, y0 + 2.6, .2), mat('peron', '#e4ddcf', .85, benjol=.12, frek=12), .04); kubus((80, .3, .04), (0, y0 + .45, .71), mat('garis kuning', '#f0b429', .6), .01); z = .7
    for x in (-13.5, 4.5): t = mat('tiang peron', '#5c6b84', .4, logam=.5); antara((x, y0 + 3.6, z), (x, y0 + 3.6, z + 3.0), .1, t); kubus((6.2, 2.4, .16), (x, y0 + 3.4, z + 3.05), mat('atap peron', '#4b6fb8', .4, lapis=.5), .06)
    for x in (-13.5, 4.5): kubus((2.4, .6, .1), (x + 1.7, y0 + 3.9, z + .5), kayu('bangku peron', '#c98d55', '#8f5f36', 1, 'X'), .03); [kubus((.1, .5, .5), (x + 1.7 + e, y0 + 3.9, z + .25), mat('kaki bangku', '#39435a', .5), .02) for e in (-.95, .95)]
    for x, w, c, k in ((-7.2, '#37a06b', '#33415c', False), (-3.0, '#8a4bd1', '#2f4a7a', True), (12.4, '#e0722f', '#33415c', False)): _anak(x, y0 + 2.6, z, .34, -pi / 2, baju=w, celana=c, kuncir=k)
    for x in (-10.4, 0.6, 9.4, 15.6): _semak(x, y0 + 6.4, .8)
    return _selesai(36.4, MIRING_REL)

# ---------- pelajaran 4: menyeberang sungai ----------
def _air(z=0, w='#58b0c4', g='#469fb5', x=70, y0=-30, y1=70): lembar(lambda u, v: (-x + 2 * x * u, y0 + (y1 - y0) * v, z + .05 * noise.noise(Vector(((-x + 2 * x * u) * .45, (y0 + (y1 - y0) * v) * .9, 0))) + .025 * noise.noise(Vector(((-x + 2 * x * u) * 1.5, (y0 + (y1 - y0) * v) * 2.4, 4)))), 420, 420, mat('air sungai', w, .1, lapis=.6, ragam=.2, gelap=g, frek=.4))
def _rumah_panggung(x, y, z, w, a, s=1, putar=0):
    with Kumpul() as g:
        k = kayu('tiang rumah', '#8f6a45', '#604429', 1, 'Z'); [antara((i, j, -2.2), (i, j, .1), .12, k) for i in (-1.9, 0, 1.9) for j in (-1.3, 1.3)]; kubus((5.0, 3.9, .2), (0, -.3, .1), kayu('lantai rumah', '#b98a58', '#8a5f38', 1, 'X'), .03); kubus((4.0, 2.8, 2.1), (0, 0, 1.2), kayu('dinding papan' + w, w, campur(w, '#000000', .25), .8, 'X', .8, 0), .04)
        jala('atap panggung', [(-2.5, -2.0, 2.2), (2.5, -2.0, 2.2), (2.5, 1.9, 2.2), (-2.5, 1.9, 2.2), (-1.5, 0, 3.9), (1.5, 0, 3.9)], [(0, 1, 5, 4), (2, 3, 4, 5), (3, 0, 4), (1, 2, 5)], mat('atap panggung' + a, a, .75, benjol=.2, frek=14), halus=False); kubus((.8, .08, 1.5), (-.7, -1.42, .95), mat('pintu panggung', '#6b4529', .6), .02); kubus((.9, .08, .7), (.9, -1.42, 1.35), mat('jendela panggung', '#2f4f63', .2, lapis=.5), .02)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
def _dermaga(x, y0, y1, z=.5, l=1.7):
    k = kayu('dermaga', '#c09262', '#8d653d', 1, 'X'); n = int((y1 - y0) / .42); [kubus((l, .36, .1), (x, y0 + .21 + .42 * i, z), k, .02) for i in range(n)]; [antara((x + e, y, -1.6), (x + e, y, z + .5), .1, kayu('tiang dermaga', '#8f6a45', '#604429', 1, 'Z')) for e in (-l / 2, l / 2) for y in [y0 + .2 + (y1 - y0 - .4) * i / 3 for i in range(4)]]
def f11k_menyeberang():
    """Perahu bermotor menuju dermaga seberang, tetapi sudah hanyut ke hilir (kanan)."""
    _air(); kubus((150, 40, 1.4), (0, 41.5, -.1), mat('tepi seberang', '#86b765', .95, ragam=.3, gelap='#6b9d4d', frek=1), .3); _dermaga(-3.4, 17.6, 21.6); _dermaga(-3.4, -8.6, -2.9, .5, 2.0)
    for x, w, a, p in ((-12.5, '#5fa8b8', '#b9563c', .06), (2.6, '#e3b35a', '#7a5a45', -.05), (11.5, '#c9705a', '#4f6a86', .08), (-21, '#d9c7a4', '#8a5a45', 0), (20.5, '#7fae7a', '#a5523c', 0)): _rumah_panggung(x, 23.4, 1.9, w, a, 1.18, p)
    [pohon(x, 30 + x % 4, .5, 2.2 + .1 * (x % 5)) for x in range(-40, 42, 6)]; [cemara(x, 46 + x % 5, .5, 10) for x in range(-60, 62, 5)]
    r = .92
    with Kumpul() as g:
        _perahu(0, 0, 0, 5.4, 1.75, '#d9493a', 3); kubus((.42, .5, .75), (-2.75, 0, .75), mat('mesin tempel', '#2b2f38', .4, lapis=.5), .1); antara((-2.75, 0, .5), (-2.85, 0, -.5), .07, mat('kaki mesin', '#565c69', .4)); antara((-2.6, 0, .95), (-1.9, 0, 1.05), .04, mat('kemudi', '#17191f', .5)); D_ = dict(leher=(.05, 1.95), siku=((-.35, 1.0), (.35, 1.0)), tangan=((-1.1, .5), (.8, .5)), lutut=((.95, .05),) * 2, kaki=((1.1, -.95),) * 2)
        with Kumpul() as o: orang(D_, baju='#f0b429', celana='#33415c')
        induk(o.isi, (-1.35, 0, .55), skala=.42)
        with Kumpul() as o: orang(dict(D_, siku=((.3, 1.0),) * 2, tangan=((.85, .5),) * 2), baju='#37a06b', celana='#4a3a63', kuncir=True)
        induk(o.isi, (.75, 0, .52), skala=.42)
    induk(g.isi, (1.7, 4.2, -.12), (0, 0, pi / 2), 1.12); b = mat('buih', '#f4fbfd', .5, alfa=.42); P = lambda q: (-3.0 + 4.7 * q ** 1.15, -2.7 + 3.9 * q)
    for e in (-1, 1): lembar(lambda u, v, e=e: (P(u)[0] + e * (.2 + .75 * (1 - u)) + (v - .5) * (.1 + .28 * (1 - u)), P(u)[1], .09), 40, 2, b)
    for i in range(46): x, y = random.uniform(-17, 17), random.uniform(-3, 16); l, t = random.uniform(.7, 1.9), .05; lembar(lambda u, v, x=x, y=y, l=l, t=t: (x + (u - .5) * l, y + (v - .5) * t * sin(pi * u) + .05 * sin(5 * u + x), .085), 14, 2, b)
    _siang((.45, .6, -.75), 3.1); kamera((-1.0, -14.9, 7.9), (-.2, 5.7, .4), 34); return dict(terang=.1)
def f11k_sungai():
    """Sungai dari atas, 360 x 290: tepi air di y = 55 dan y = 235, dermaga di x = 90."""
    kubus((38, 18, .2), (0, 0, -.6), mat('sungai peta', '#74bcd0', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.25, gelap='#5ea9bf'), 0); t = mat('tepi peta', '#a9cf8c', .95, ragam=.15, gelap='#98c179'); p = mat('pasir tepi', '#e3cf9f', .95); random.seed(8)
    for s in (1, -1): kubus((38, 5.7, .8), (0, s * 11.85, -.3), t, .12); kubus((38, .5, .5), (0, s * 9.05, -.3), p, .1)
    k = kayu('dermaga peta', '#c09262', '#8d653d', 1, 'X'); [[kubus((1.7, .3, .1), (-9.0, s * (8.3 + .34 * i), .25), k, .02) for i in range(8)] for s in (1, -1)]
    for s in (1, -1):
        for x, w in ((-15.5, '#c9643f'), (-3.0, '#7f9fc4'), (4.5, '#d9775a'), (13.0, '#b9826a')): x += random.uniform(-.8, .8); kubus((1.9, 1.3, .6), (x, s * 12.2, .3), mat('tembok', '#f6efe2', .9), .02); _atap(x, s * 12.2, 2.2, 1.6, .6, w, .6)
        for _ in range(17): x = random.uniform(-17.5, 17.5); r = random.uniform(.24, .42); y = random.choice((10.2, 13.8)) + random.uniform(-.3, .3); (abs(x + 9) > 1.8 or y > 13) and bola(r, (x, s * y, .1 + r), mat('daun tepi', random.choice(('#5f9f4c', '#74b05a', '#4e8b46')), .9, benjol=.8, frek=5, jarak=.1), goyang=.2, frek=3, seg=24)
    return _atas()
def f11k_perahu_atas():
    """Perahu bermotor dari atas, 48 x 48, haluannya ke kanan dan pusatnya di tengah."""
    _perahu(.15, 0, 0, 4.0, 1.5, '#c98d55', 2); kubus((.5, .5, .5), (-1.95, 0, .8), mat('mesin tempel', '#2b2f38', .4, lapis=.5), .12); kapsul((-.95, -.3, .7), (-.95, .3, .7), .2, mat('baju', '#f0b429', .6)); bola(.27, (-.92, 0, 1.0), mat('rambut', '#2a1d18', .7)); return _atas(4.8)
def _payung(x, z, miring, w='#d9372e', r=1.35):
    """Payung terbuka; (x, z) letak genggamannya, miring dalam radian ke kanan."""
    with Kumpul() as g:
        n = 8; kain = [mat('kain payung' + w, w, .6, lapis=.2), mat('kain payung terang', campur(w, '#ffffff', .82), .6, lapis=.2)]
        for i in range(n): lembar(lambda u, v, i=i: ((r * sin(v * 1.2) / sin(1.2)) * cos(2 * pi * (i + u) / n) * (1 - .06 * v * sin(pi * u)), (r * sin(v * 1.2) / sin(1.2)) * sin(2 * pi * (i + u) / n) * (1 - .06 * v * sin(pi * u)), 2.55 - .95 * (1 - cos(v * 1.2)) / (1 - cos(1.2))), 8, 12, kain[i % 2], tebal=.03)
        k = mat('gagang payung', '#39435a', .4, lapis=.4); antara((0, 0, -.35), (0, 0, 2.75), .05, k); bola(.09, (0, 0, 2.78), k); pipa([(0, 0, -.35), (.02, 0, -.5), (.14, 0, -.58), (.26, 0, -.5), (.28, 0, -.38)], .055, kayu('pegangan payung', '#a8703f', '#6b4123', 1, 'X'))
    return induk(g.isi, (x, -.45, z), (0, miring, 0))
def f11k_hujan():
    """Latar 360 x 190: orang berdiri dan orang yang berjalan cepat ke kanan, masing-masing berpayung. Tanahnya di y = 176."""
    H = 190; z = _di(0, 176, H)[1]; S = 1.12
    for x, q, m in ((-9.2, dict(DIAM, siku=((-.1, .9), (.42, 1.0)), tangan=((.1, -.05), (.72, 1.55))), 0), (7.6, dict(_jalan(.13), siku=((-.4, 1.0), (.5, 1.0)), tangan=((-.35, .2), (.85, 1.6))), .62)):
        with Kumpul() as g: orang(q, baju='#f0b429', celana='#33415c', kuncir=True); _payung(q['tangan'][1][0], q['tangan'][1][1], m, r=1.95)
        induk(g.isi, (x, 0, z + 2.38 * S), skala=S)
    kubus((36.6, 5, .3), (0, 0, z - .15), mat('trotoar hujan', '#c3c9d3', .35, lapis=.4), .1); return _selesai(36, 6)
