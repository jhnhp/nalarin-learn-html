"""Fisika Kelas 11 bab 2, Kinematika. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG.
Yang dilihat dari atas memakai _atas(): titik SVG (x, y) ada di (x/10 - 18, H/20 - y/10)."""
import kit
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import _selesai, _di, _jalan, cakram, cincin, kapsul, profil, orang, ban, DIAM
from adegan_kesebangunan import lempeng, lingkar
from adegan_kuadrat import _siang, _padang, _semburan, _bahan_air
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
def f11kin_ojek():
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
def f11kin_peta():
    """Peta 360 x 252, satu petak 36 satuan. Persimpangan kiri atas ada di (18, 18)."""
    _kota(18, 18, 9, 6, 36, 252, {(0, 4): _masjid, (8, 3): _sekolah, (3, 0): _pasar}); return _atas()
def f11kin_ojek_atas():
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
def f11kin_tol():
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
def f11kin_tol_samping():
    """Latar alat 360 x 96: perumahan di kiri, gedung kota di kanan, jalan tol di depannya. Permukaan jalan di y = 84."""
    H = 96; z = _di(0, 84, H)[1]; kubus((36.6, 6, .5), (0, 0, z - .25), mat('aspal', '#6b717d', .9), .1); kubus((36.6, .2, .06), (0, -2.9, z + .02), mat('marka', '#f7f4ea', .7), .02); kubus((36.6, 9, .3), (0, 7, z - .1), mat('rumput latar', '#a9cf8c', .95), .05)
    for x, w, a in ((-16.0, '#f6e6cd', '#c25d3c'), (-12.6, '#dfe9ee', '#7f9fc4')): kubus((2.7, 1.8, 1.7), (x, 5, z + .85), mat('dinding' + w, w, .85), .04); jala('atap', [(x - 1.6, 3.8, z + 1.65), (x + 1.6, 3.8, z + 1.65), (x + 1.6, 6.2, z + 1.65), (x - 1.6, 6.2, z + 1.65), (x, 5, z + 3.0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('atap' + a, a, .7), halus=False); kubus((.6, .06, 1.1), (x - .4, 4.05, z + .55), mat('pintu', '#8a5a38', .6), .02); kubus((.7, .06, .6), (x + .65, 4.05, z + .95), mat('jendela', '#8fc1d8', .1, lapis=.6), .02)
    k = mat('kaca gedung', '#5c8fc9', .15, lapis=.8)
    for x, w, t, c in ((11.0, 2.3, 5.4, '#e8e2d5'), (13.7, 2.5, 7.4, '#cfd8e6'), (16.4, 2.2, 4.6, '#f0dcc4')):
        kubus((w, 1.8, t), (x, 5, z + t / 2), mat('gedung' + c, c, .7), .05); [kubus((w * .74, .06, .34), (x, 4.07, z + .8 + .72 * i), k, .02) for i in range(int((t - .9) / .72) + 1)]
    for x, s in ((-9.6, .85), (-5.4, .7), (-1.6, .95), (2.6, .75), (6.0, .9), (8.6, .7)): pohon(x, 5.5, z, s)
    return _selesai(36, 7)
def f11kin_mobil():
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
def f11kin_travelator():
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
def f11kin_kereta_merah():
    """160 x 48; rel ada di y = 36."""
    _krl('#d9372e'); return _selesai(16, MIRING_REL, (0, 0, 1.2 / cos(rad(MIRING_REL))))
def f11kin_kereta_kuning(): _krl('#f0b429'); return _selesai(16, MIRING_REL, (0, 0, 1.2 / cos(rad(MIRING_REL))))
def f11kin_stasiun():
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
def f11kin_menyeberang():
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
def f11kin_sungai():
    """Sungai dari atas, 360 x 290: tepi air di y = 55 dan y = 235, dermaga di x = 90."""
    kubus((38, 18, .2), (0, 0, -.6), mat('sungai peta', '#74bcd0', .25, lapis=.6, benjol=.35, frek=2.2, jarak=.06, ragam=.25, gelap='#5ea9bf'), 0); t = mat('tepi peta', '#a9cf8c', .95, ragam=.15, gelap='#98c179'); p = mat('pasir tepi', '#e3cf9f', .95); random.seed(8)
    for s in (1, -1): kubus((38, 5.7, .8), (0, s * 11.85, -.3), t, .12); kubus((38, .5, .5), (0, s * 9.05, -.3), p, .1)
    k = kayu('dermaga peta', '#c09262', '#8d653d', 1, 'X'); [[kubus((1.7, .3, .1), (-9.0, s * (8.3 + .34 * i), .25), k, .02) for i in range(8)] for s in (1, -1)]
    for s in (1, -1):
        for x, w in ((-15.5, '#c9643f'), (-3.0, '#7f9fc4'), (4.5, '#d9775a'), (13.0, '#b9826a')): x += random.uniform(-.8, .8); kubus((1.9, 1.3, .6), (x, s * 12.2, .3), mat('tembok', '#f6efe2', .9), .02); _atap(x, s * 12.2, 2.2, 1.6, .6, w, .6)
        for _ in range(17): x = random.uniform(-17.5, 17.5); r = random.uniform(.24, .42); y = random.choice((10.2, 13.8)) + random.uniform(-.3, .3); (abs(x + 9) > 1.8 or y > 13) and bola(r, (x, s * y, .1 + r), mat('daun tepi', random.choice(('#5f9f4c', '#74b05a', '#4e8b46')), .9, benjol=.8, frek=5, jarak=.1), goyang=.2, frek=3, seg=24)
    return _atas()
def f11kin_perahu_atas():
    """Perahu bermotor dari atas, 48 x 48, haluannya ke kanan dan pusatnya di tengah."""
    _perahu(.15, 0, 0, 4.0, 1.5, '#c98d55', 2); kubus((.5, .5, .5), (-1.95, 0, .8), mat('mesin tempel', '#2b2f38', .4, lapis=.5), .12); kapsul((-.95, -.3, .7), (-.95, .3, .7), .2, mat('baju', '#f0b429', .6)); bola(.27, (-.92, 0, 1.0), mat('rambut', '#2a1d18', .7)); return _atas(4.8)
def _payung(x, z, miring, w='#d9372e', r=1.35):
    """Payung terbuka; (x, z) letak genggamannya, miring dalam radian ke kanan."""
    with Kumpul() as g:
        n = 8; kain = [mat('kain payung' + w, w, .6, lapis=.2), mat('kain payung terang', campur(w, '#ffffff', .82), .6, lapis=.2)]
        for i in range(n): lembar(lambda u, v, i=i: ((r * sin(v * 1.2) / sin(1.2)) * cos(2 * pi * (i + u) / n) * (1 - .06 * v * sin(pi * u)), (r * sin(v * 1.2) / sin(1.2)) * sin(2 * pi * (i + u) / n) * (1 - .06 * v * sin(pi * u)), 2.55 - .95 * (1 - cos(v * 1.2)) / (1 - cos(1.2))), 8, 12, kain[i % 2], tebal=.03)
        k = mat('gagang payung', '#39435a', .4, lapis=.4); antara((0, 0, -.35), (0, 0, 2.75), .05, k); bola(.09, (0, 0, 2.78), k); pipa([(0, 0, -.35), (.02, 0, -.5), (.14, 0, -.58), (.26, 0, -.5), (.28, 0, -.38)], .055, kayu('pegangan payung', '#a8703f', '#6b4123', 1, 'X'))
    return induk(g.isi, (x, -.45, z), (0, miring, 0))
def f11kin_hujan():
    """Latar 360 x 190: orang berdiri dan orang yang berjalan cepat ke kanan, masing-masing berpayung. Tanahnya di y = 176."""
    H = 190; z = _di(0, 176, H)[1]; S = 1.12
    for x, q, m in ((-9.2, dict(DIAM, siku=((-.1, .9), (.42, 1.0)), tangan=((.1, -.05), (.72, 1.55))), 0), (7.6, dict(_jalan(.13), siku=((-.4, 1.0), (.5, 1.0)), tangan=((-.35, .2), (.85, 1.6))), .62)):
        with Kumpul() as g: orang(q, baju='#f0b429', celana='#33415c', kuncir=True); _payung(q['tangan'][1][0], q['tangan'][1][1], m, r=1.95)
        induk(g.isi, (x, 0, z + 2.38 * S), skala=S)
    kubus((36.6, 5, .3), (0, 0, z - .15), mat('trotoar hujan', '#c3c9d3', .35, lapis=.4), .1); return _selesai(36, 6)

# ---------- pelajaran 5: kecepatan sesaat ----------
LARI = dict(leher=(.55, 1.9), tunduk=.1, siku=((-.55, 1.2), (.95, 1.15)), tangan=((-.75, .45), (1.45, 1.8)), lutut=((1.0, -.45), (-.45, -1.0)), kaki=((.75, -1.45), (-1.5, -1.2)))
def f11kin_pelari():
    """Pelari cepat di lintasan; dua pelari lain di belakangnya, tribun di latar."""
    t = mat('lintasan', '#c65a41', .85, benjol=.25, frek=40, ragam=.12, gelap='#b34c35', frek2=1.5); kubus((120, 13.2, .1), (0, 0, -.05), t, 0); p = mat('garis lintasan', '#fbf7ee', .7); [kubus((120, .1, .02), (0, -5.5 + 2.2 * i, .01), p, 0) for i in range(6)]; kubus((160, 60, .1), (0, 36.6, -.06), mat('rumput stadion', '#7fb35c', .95, ragam=.3, gelap='#679a46', frek=1), 0); kubus((160, 40, .1), (0, -26.6, -.06), mat('rumput stadion', '#7fb35c', .95, ragam=.3, gelap='#679a46', frek=1), 0)
    for i, x in enumerate((5.4, 5.65, 5.9)): kubus((.14, 13.2, .02), (x, 0, .02), p, 0) if i == 1 else None
    _anak(1.0, -2.2, .06, .62, 0, LARI, baju='#f0b429', celana='#1f7a4d'); _anak(-2.6, .1, .06, .62, 0, dict(LARI, siku=((.95, 1.15), (-.55, 1.2)), tangan=((1.4, 1.75), (-.75, .45)), lutut=((-.45, -1.0), (1.0, -.45)), kaki=((-1.5, -1.2), (.75, -1.45))), baju='#2f62d9', celana='#26324f', kulit='#b97b52'); _anak(-4.9, 2.2, .06, .62, 0, LARI, baju='#d9372e', celana='#33415c', rambut='#17130f')
    r = random.Random(6); kubus((100, 2.2, 1.0), (0, 17.6, .5), mat('dinding tribun', '#2f62d9', .5, lapis=.3), .05)
    for j in range(6):
        kubus((100, 1.9, .5), (0, 19.4 + 1.9 * j, 1.0 + .9 * j), mat('undakan', '#c9ced8', .8), .03)
        for i in range(56): x = -30 + 1.08 * i + r.uniform(-.2, .2); w = r.choice(('#d9372e', '#f0b429', '#37a06b', '#f4f1ea', '#8a4bd1', '#e0722f', '#5fa8d8')); kapsul((x, 19.4 + 1.9 * j, 1.5 + .9 * j), (x, 19.4 + 1.9 * j, 2.1 + .9 * j), .3, mat('penonton' + w, w, .8)); bola(.24, (x, 19.3 + 1.9 * j, 2.62 + .9 * j), mat('kepala', r.choice(('#c98d62', '#b97b52', '#2a1d18')), .7), seg=14)
    _siang((.5, .55, -.75), 3.1); kamera((3.4, -13.0, 2.7), (.2, 0, 1.9), 40, 3.2, (1.0, -2.2, 1.6)); return dict(terang=.08)

# ---------- pelajaran 6: percepatan ----------
def f11kin_lift():
    """Lift kaca di gedung terbuka, sedang naik mendekati lantai tiga."""
    d, l, k, b = mat('dinding atrium', '#efe6d8', .85), mat('lantai atrium', '#d3c4ab', .6, lapis=.2), mat('kaca lift', '#cfeaf5', .05, alfa=.07, lapis=1), mat('baja lift', '#aeb6c2', .3, logam=.8); kubus((60, .4, 30), (0, 4.4, 12), d, 0); kubus((60, 40, .3), (0, -12, -.15), l, 0)
    for i in range(1, 4):
        z = 4.4 * i
        for s in (-1, 1):
            kubus((16, 3.2, .4), (s * 10.6, 2.8, z), mat('pelat lantai', '#fbf6ec', .7), .05); [kubus((.1, .1, 1.1), (s * (2.8 + 1.6 * j), 1.3, z + .75), b, .02) for j in range(10)]; kubus((15.8, .12, .1), (s * 10.6, 1.3, z + 1.32), b, .03)
            for j, w in ((0, '#8fc1d8'), (1, '#e9c58d'), (2, '#9fc7a5')): kubus((2.4, .1, 2.6), (s * (5.2 + 4.1 * j), 4.18, z + 1.55), mat('etalase' + w, w, .2, lapis=.6), .04)
            for x in (4.0, 9.8): bubut([(0, 0), (.3, 0), (.4, .55), (.36, .55), (0, .5)], mat('pot', '#c96f45', .7), (s * x, 2.2, z + .2)); [bola(.34, (s * x + a, 2.2 + c, z + 1.05 + e), mat('daun pot', '#4f9a43', .8, benjol=.6, frek=6), goyang=.2, seg=24) for a, c, e in ((0, 0, .2), (.22, .1, 0), (-.22, -.05, .02))]
    for x in (-1.75, 1.75): kubus((.28, .3, 20), (x, 3.0, 10), b, .04)
    kubus((3.8, .5, 20), (0, 3.9, 10), mat('dinding lift', '#c7d2dd', .5, lapis=.3), .02); z0 = 6.05
    kubus((3.5, 3.0, .3), (0, 1.4, z0), mat('lantai lift', '#39435a', .4, lapis=.5), .06); kubus((3.5, 3.0, .3), (0, 1.4, z0 + 3.9), mat('atap lift', '#39435a', .4, lapis=.5), .06); kubus((2.9, 2.4, .06), (0, 1.4, z0 + 3.73), mat('lampu lift', '#fff3cf', .4, pijar=2.2), .02)
    for x in (-1.68, 1.68): [kubus((.1, .1, 3.7), (x, y, z0 + 1.95), b, .02) for y in (-.02, 2.8)]
    kubus((3.3, .06, 3.6), (0, -.05, z0 + 1.95), k, .01); [kubus((.06, 2.8, 3.6), (x, 1.4, z0 + 1.95), k, .01) for x in (-1.68, 1.68)]; [antara((x, 1.6, z0 + 4.0), (x, 1.6, 22), .035, mat('kabel', '#2b2f38', .5)) for x in (-.35, .35)]
    _anak(-.72, 1.2, z0 + .16, .5, -pi / 2 + .25, DIAM, baju='#d9372e', celana='#33415c'); _anak(.8, 1.5, z0 + .16, .46, -pi / 2 - .3, DIAM, baju='#f0b429', celana='#4a3a63', kuncir=True)
    m = pijar('panah naik', '#37d07a', 3.0); jala('segitiga naik', [(-.34, -.02, 0), (.34, -.02, 0), (0, -.02, .5)], [(0, 1, 2)], m, (0, -.08, z0 + 4.35), halus=False); kubus((1.1, .1, .95), (0, .0, z0 + 4.58), mat('papan panah', '#17191f', .4), .06)
    langit([(-1, '#d8cbb8'), (0, '#fff4e2'), (1, '#eaf2ff')], .85); lampu((-8, -12, 18), 2600, 6, '#fff0d8', (0, 2, 7)); lampu((9, -10, 7), 700, 7, '#dbe8ff', (0, 2, 7)); kamera((-2.2, -13.6, 6.9), (0, 1.8, 7.7), 35); return dict(terang=.1)
def f11kin_troli():
    """Troli percobaan dari samping, 60 x 30; kedua ujungnya sama. Rodanya menyentuh y = 28."""
    z = _di(0, 28, 30)[1]; kubus((4.8, 1.7, .62), (0, 0, z + .95), mat('badan troli', '#2f8f83', .35, lapis=.7), .2, seg=5); kubus((4.2, 1.2, .2), (0, 0, z + 1.32), mat('atas troli', '#23756b', .4, lapis=.5), .06)
    [ban(x, -.72, z + .42, .42, .3) for x in (-1.5, 1.5)]; [cakram(x, -.8, z + .42, .2, .3, mat('velg', '#c9ced8', .3, logam=1)) for x in (-1.5, 1.5)]; [antara((s * 2.35, 0, z + .95), (s * 2.75, 0, z + .95), .12, mat('bumper', '#2b2f38', .5)) for s in (-1, 1)]; kubus((.12, .9, .62), (0, 0, z + 1.65), mat('bendera kecil', '#d9372e', .5), .03); return _selesai(6, 8)

# ---------- pelajaran 7: jalur tunggal ----------
def _kereta_panjang(pos, putar, w, gerbong=3):
    """Rangkaian dengan kabin miring di ujung kanan (sumbu x positif). Roda di z = 0."""
    with Kumpul() as g:
        b, c, k, d = mat('badan kereta', '#f3f5f9', .28, lapis=.8), mat('pita kereta' + w, w, .3, lapis=.7), mat('kaca kereta', '#1f2c3f', .08, lapis=1), mat('bawah kereta', '#3a3f4b', .7)
        profil([(-5.2, .7), (-5.2, 2.5), (-5.0, 2.72), (3.6, 2.72), (4.3, 2.45), (5.3, 1.35), (5.45, .7)], 2.4, b, 0, .16, 4); profil([(-5.22, .74), (-5.22, 1.12), (5.2, 1.12), (5.47, .74)], 2.44, c, 0, .02); profil([(4.02, 2.5), (4.42, 2.3), (5.1, 1.56), (4.85, 1.56), (4.1, 2.34)], 2.1, k, 0, .03); [bola(.16, (5.36, y, .98), mat('lampu kereta', '#fff3c8', .1, pijar=2.5)) for y in (-.8, .8)]
        [kubus((1.35, 2.43, .7), (x, 0, 1.95), k, .06) for x in (-4.1, -2.2, -.3, 1.6)]; kubus((9.2, 1.9, .5), (0, 0, .45), d, .1)
        for i in range(1, gerbong): x0 = -10.9 * i + .1; kubus((10.4, 2.4, 2.05), (x0, 0, 1.7), b, .22, seg=5); kubus((10.44, 2.44, .38), (x0, 0, .93), c, .05); [kubus((1.35, 2.43, .7), (x0 - 3.9 + 1.95 * j, 0, 1.95), k, .06) for j in range(5)]; kubus((9.2, 1.9, .5), (x0, 0, .45), d, .1); kubus((.7, 1.6, 1.8), (x0 + 5.45, 0, 1.6), d, .05)
        [silinder(.36, .2, (x - 10.9 * i, y + .1, .36), d, .03, (pi / 2, 0, 0)) for i in range(gerbong) for x in (-3.9, -2.9, 2.9, 3.9) for y in (-.8, .8)]
    return induk(g.isi, pos, (0, 0, putar))
def _rel(P, l=1.44):
    """Rel mengikuti titik-titik P di tanah, dengan bantalan kayu dan kerikil."""
    n = 90; T = [Vector(P(i / n)) for i in range(n + 1)]; a = [(T[min(i + 1, n)] - T[max(i - 1, 0)]).normalized() for i in range(n + 1)]; N = [Vector((-q.y, q.x, 0)) for q in a]; b = mat('rel', '#b9bfca', .25, logam=1)
    lembar(lambda u, v: tuple(T[round(u * n)] + N[round(u * n)] * (v - .5) * 3.6 + Vector((0, 0, .06))), n, 2, mat('kerikil', '#b9b4aa', .95, benjol=.9, frek=14, jarak=.08, ragam=.3)); [pipa([tuple(T[i] + N[i] * s * l / 2 + Vector((0, 0, .24))) for i in range(n + 1)], .07, b, jenis='POLY') for s in (-1, 1)]
    L = sum((T[i + 1] - T[i]).length for i in range(n)); m = int(L / .85); [kubus((.3, 2.5, .12), tuple(Vector(P(i / m)) + Vector((0, 0, .13))), kayu('bantalan', '#9a7450', '#6e4f33', 1, 'Y'), .02, (0, 0, math.atan2(a[round(i / m * n)].y, a[round(i / m * n)].x))) for i in range(m + 1)]
def f11kin_silang():
    """Dua kereta berpapasan di stasiun kecil; di luar stasiun relnya hanya satu."""
    _padang('#94c06f', '#78aa56'); h = lambda x: 1 / (1 + math.exp(-(x + 13.5) * .55)) * 1 / (1 + math.exp((x - 17.5) * .55)); _rel(lambda q: (-60 + 130 * q, 0, 0)); _rel(lambda q: (-26 + 56 * q, 4.4 * h(-26 + 56 * q), .01))
    _kereta_panjang((7.6, 0, .28), 0, '#d9372e', 3); _kereta_panjang((-6.4, 4.4, .28), pi, '#f0b429', 3)
    kubus((26, 3.2, .9), (2.0, 8.2, .35), mat('peron kecil', '#e4ddcf', .85, benjol=.1, frek=10), .05); kubus((26, .25, .04), (2.0, 6.85, .82), mat('garis kuning', '#f0b429', .6), .01); rumah(3.5, 13.4, 0, 9, 4.6, 3.6, '#f6e6cd', '#b9563c'); [antara((x, 9.2, .8), (x, 9.2, 3.8), .1, mat('tiang peron', '#5c6b84', .4, logam=.5)) for x in (-5, -1, 8, 12)]; kubus((20, 2.6, .16), (3.5, 8.9, 3.9), mat('atap peron', '#4b6fb8', .4, lapis=.5), .06)
    for x, w, c, q in ((-7.0, '#f0b429', '#33415c', -pi / 2), (0.4, '#37a06b', '#4a3a63', -pi / 2 + .3), (13.4, '#8a4bd1', '#2f4a7a', -pi / 2)): _anak(x, 7.9, .8, .4, q, baju=w, celana=c)
    [pohon(x, y, 0, s) for x, y, s in ((-15, 11, 2.2), (-21, 15, 2.4), (17, 12, 2.2), (24, 14, 2.5), (-9, 15, 2.0))]; [_semak(x, y, r) for x, y, r in ((-14, 8, 1), (19, 8.4, 1.1), (-4, 11.6, .9))]; _belakang(26); _siang((.5, .6, -.75), 3.1); kamera((-15.5, -16.5, 10.2), (1.2, 3.0, .9), 33); return dict(terang=.1)

# ---------- pelajaran 8: mobil remot ----------
def _mobil_remot(p, putar=0, s=1, w='#d9372e'):
    """Mobil balap mainan menghadap sumbu x positif, panjangnya 3,4."""
    with Kumpul() as g:
        c, h, y = mat('cat remot' + w, w, .22, lapis=1), mat('hitam remot', '#22252d', .5), mat('kuning remot', '#f0b429', .3, lapis=.6); profil([(-1.6, .5), (-1.55, .95), (-.5, 1.0), (-.2, 1.35), (.45, 1.35), (.75, .95), (1.65, .72), (1.75, .45), (1.5, .35), (-1.5, .35)], 1.0, c, 0, .09); profil([(-.1, 1.02), (-.02, 1.29), (.4, 1.29), (.62, 1.0)], 1.04, mat('kaca remot', '#1f2c3f', .06, lapis=1), 0, .03); profil([(-1.6, .62), (-1.6, .74), (1.6, .66), (1.7, .56)], 1.03, y, 0, .01)
        [(silinder(.46, .42, (x, t * .74 + .21, .46), h, .09, (pi / 2, 0, 0)), silinder(.24, .46, (x, t * .74 + .23, .46), y, .03, (pi / 2, 0, 0))) for x in (-1.05, 1.08) for t in (-1, 1)]; [antara((-1.45, t * .35, .95), (-1.6, t * .35, 1.5), .05, h) for t in (-1, 1)]; kubus((.5, 1.5, .07), (-1.65, 0, 1.52), c, .03, (0, -.18, 0)); antara((-.8, .3, .95), (-1.15, .3, 2.5), .018, h); bola(.05, (-1.15, .3, 2.5), y, seg=16)
    return induk(g.isi, p, (0, 0, putar), s)
def f11kin_remot():
    """Anak bermain mobil remot di halaman; jejak rodanya maju lalu mundur."""
    kubus((90, 60, .2), (0, 14, -.1), mat('lantai halaman', '#dcc9a6', .9, benjol=.2, frek=12, ragam=.12, gelap='#cdb78f', frek2=.6), 0); g = mat('nat halaman', '#c2ab82', .9); [kubus((.06, 60, .01), (x, 14, .005), g, 0) for x in range(-30, 31, 3)]; [kubus((90, .06, .01), (0, y, .005), g, 0) for y in range(-15, 13, 3)]
    _mobil_remot((1.9, -1.7, 0), .12, 1.0); pegang = dict(DIAM, siku=((.15, .95), (.15, .95)), tangan=((.85, 1.0), (.85, 1.0))); _anak(-3.6, 1.5, 0, .62, -.45, pegang, baju='#37a06b', celana='#33415c'); h = mat('remot', '#22252d', .4, lapis=.5)
    with Kumpul() as r: kubus((.42, 1.0, .26), (0, 0, 0), h, .1); [antara((.02, y, .1), (.02, y, .34), .05, h) for y in (-.28, .28)]; [bola(.09, (.02, y, .36), mat('tuas', '#d9372e', .3), seg=16) for y in (-.28, .28)]; antara((.18, 0, .05), (.6, 0, 1.0), .025, mat('antena', '#c9ced8', .3, logam=1))
    induk(r.isi, (-3.6 + .95 * .62 * cos(-.45), 1.5 + .95 * .62 * sin(-.45), 2.38 * .62 + 1.02 * .62), (0, 0, -.45), .72)
    for x, y, w in ((6.4, 1.6, '#e0722f'), (7.6, -.6, '#e0722f'), (5.4, 3.7, '#e0722f')): bubut([(0, 0), (.62, 0), (.62, .08), (.4, .1), (.08, 1.3), (0, 1.3)], mat('kerucut', w, .5), (x, y, 0), seg=40); bubut([(.29, .55), (.21, .85)], mat('pita kerucut', '#fbf5ea', .5), (x, y, 0), seg=40)
    a = mat('jejak roda', '#a99065', .95)
    for t in (-.74, .74): lembar(lambda u, v, t=t: (-3.0 + 4.0 * u, -2.32 + t + .5 * u * .9 + (v - .5) * .34, .012), 20, 1, a)
    kubus((90, .4, 2.2), (0, 9.5, 1.1), mat('tembok halaman', '#efe2c9', .9), .05); kubus((90, .6, .2), (0, 9.5, 2.25), mat('kepala tembok', '#c96f45', .8), .05); [_semak(x, 8.0, r) for x, r in ((-9, 1.1), (-6.4, .9), (3.4, 1.0), (10.6, 1.2))]; _belakang(17); _siang((.5, .55, -.8), 3.1); kamera((1.2, -11.2, 5.6), (.6, .6, 1.0), 38); return dict(terang=.1)
def f11kin_remot_samping():
    """Mobil remot dari samping, 60 x 30, menghadap ke kanan; rodanya menyentuh y = 28."""
    _mobil_remot((-.1, 0, _di(0, 28, 30)[1]), 0, 1.46); return _selesai(6, 7)

# ---------- pelajaran 9: jarak henti ----------
def f11kin_bola_jalan():
    """Bola menggelinding ke jalan di depan mobil yang mulai mengerem; anaknya menunggu di trotoar."""
    _padang(); _jalan_raya(-3.2, 3.2, putus=True)
    from adegan_gerak import mobil
    with Kumpul() as g: mobil(0, 0, '#2f62d9', 1)
    induk(g.isi, (-5.0, -1.5, .06), (0, 0, 0), 1.0)
    r, x, y = .46, 2.6, -.9; bola(r, (x, y, .06 + r), mat('bola', '#fbf5ea', .4, lapis=.4)); w = mat('panel bola', '#d9372e', .4, lapis=.4)
    for q in ((1, 0, .2), (-.6, -.75, .3), (.1, -.8, -.55), (.35, -.55, .78), (-.55, .2, .85)): v = Vector(q).normalized(); o = silinder(.2, .03, (0, 0, 0), w, .01, seg=5); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o.location = Vector((x, y, .06 + r)) + v * (r - .012)
    _anak(3.2, 4.0, .2, .46, -pi / 2 - .35, dict(DIAM, siku=((-.1, .9), (.5, 1.5)), tangan=((.1, -.05), (1.1, 1.3))), baju='#f0b429', celana='#33415c')
    rumah(-3.0, 11, 0, 7, 4.6, 3.2, '#f6e6cd', '#c25d3c'); rumah(8.5, 11.6, 0, 6.4, 4.4, 3.1, '#dfe9ee', '#7a8fb0'); [pohon(a, b, 0, c) for a, b, c in ((2.8, 7.6, 1.6), (-9.4, 7.4, 1.7), (13.6, 7.8, 1.7))]; [_semak(a, b, c) for a, b, c in ((-6.6, 6.6, .8), (.2, 6.7, .8), (6.0, 6.6, .9))]; _belakang(20)
    m = mat('tiang rambu', '#aab1be', .4, logam=.7); antara((6.4, 4.1, .2), (6.4, 4.1, 3.3), .07, m); silinder(.62, .06, (6.4, 4.02, 3.3), mat('rambu tepi', '#d9302c', .4, lapis=.4), .02, (pi / 2, 0, 0)); silinder(.48, .07, (6.4, 4.01, 3.3), mat('rambu putih', '#fbf7ee', .5), .01, (pi / 2, 0, 0)); teks('30', .62, (6.4, 3.93, 3.3), mat('angka rambu', '#17191f', .7), tebal=.004)
    _siang((.55, .6, -.8), 3.1); kamera((-1.6, -14.4, 6.2), (-.5, .7, 1.0), 36); return dict(terang=.1)
def f11kin_jalan_samping():
    """Latar alat 360 x 96: jalan perumahan dari samping. Permukaan jalannya di y = 84."""
    H = 96; z = _di(0, 84, H)[1]; kubus((36.6, 6, .5), (0, 0, z - .25), mat('aspal', '#6b717d', .9), .1); p = mat('marka', '#f7f4ea', .7); [kubus((1.0, .2, .06), (-17.4 + 2.0 * i, -2.0, z + .01), p, .02) for i in range(18)]; kubus((36.6, 1.4, .34), (0, 3.4, z), mat('trotoar', '#d6cebf', .85), .04); kubus((36.6, 9, .3), (0, 8.4, z - .02), mat('rumput latar', '#a9cf8c', .95), .05)
    for x, w, a, l in ((-14.2, '#f6e6cd', '#c25d3c', 3.6), (-5.0, '#dfe9ee', '#7f9fc4', 3.2), (4.6, '#f3dfc9', '#b9563c', 3.6), (14.0, '#e5ecd9', '#8a7a5c', 3.3)):
        kubus((l, 2.2, 2.0), (x, 6.6, z + 1.1), mat('dinding' + w, w, .85), .04); b = l / 2 + .4; jala('atap', [(x - b, 5.1, z + 2.05), (x + b, 5.1, z + 2.05), (x + b, 8.1, z + 2.05), (x - b, 8.1, z + 2.05), (x - b * .45, 6.6, z + 3.5), (x + b * .45, 6.6, z + 3.5)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], mat('atap' + a, a, .7), halus=False)
        kubus((.7, .06, 1.35), (x, 5.46, z + .8), mat('pintu', '#8a5a38', .6), .02); [(kubus((.84, .06, .74), (x + s * l * .32, 5.46, z + 1.3), mat('kusen', '#fbf7ee', .6), .02), kubus((.68, .08, .58), (x + s * l * .32, 5.45, z + 1.3), mat('jendela', '#8fc1d8', .1, lapis=.6), .02)) for s in (-1, 1)]
    for x, s in ((-17.6, .8), (-10.6, .95), (-8.2, .7), (-1.0, .9), (1.2, .7), (8.6, .95), (10.6, .75), (17.6, .85)): pohon(x, 7.0, z, s)
    d = mat('semak kecil', '#5f9f4c', .9, benjol=.8, frek=6, jarak=.1); [bola(.42, (x + a, 5.0, z + .32), d, (1.15, 1, .85), 24, goyang=.2) for x in (-12.0, -2.8, 2.7, 6.8, 12.0, 16.2) for a in (-.3, .32)]; return _selesai(36, 7)
def f11kin_motor():
    """Motor dan pengendaranya dari samping, 48 x 52, menghadap ke kanan; bannya menyentuh y = 50."""
    _ojek((0, 0, _di(0, 50, 52)[1]), 0, 1.06, '#2f62d9', '#d9372e'); return _selesai(4.8, 6)

# ---------- pelajaran 10: gerak vertikal ----------
LEMPAR = dict(leher=(-.08, 2.0), tunduk=-.02, siku=((.8, 1.12), (-.2, .95)), tangan=((1.75, 1.6), (.05, .05)), lutut=((.22, -1.02), (-.2, -1.02)), kaki=((.3, -2.1), (-.4, -2.05)))
TANGKAP = dict(leher=(.5, 1.9), tunduk=.24, siku=((1.25, 1.12), (1.2, 1.35)), tangan=((2.15, .98), (2.05, 1.5)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
def _gantungan(pos, rot=(0, 0, 0), s=1):
    """Dua anak kunci dalam satu cincin dengan gantungan merah, tingginya kira-kira 2 satuan; pusatnya di (0, 0, 0), menghadap sumbu -y."""
    from adegan_kesebangunan import KUNCI
    with Kumpul() as g:
        k, p = mat('kuningan', '#e6ad3f', .28, logam=.85, lapis=.4), mat('perak kunci', '#d3d8e2', .28, logam=.9); cincin(0, 0, .55, .34, .05, mat('cincin kunci', '#aeb6c2', .2, logam=1))
        for m, a, y in ((k, -.42, -.08), (p, .3, .08)):
            with Kumpul() as h: lempeng([(x * .15, z * .15) for x, z in KUNCI], .07, m, (0, 0, 0), (0, 0, 0), (lingkar(-.7, 0, .105),), .012)
            induk(h.isi, (.34 * sin(a) + .7 * sin(a), y, .22 - .7 * cos(a)), (pi / 2, pi / 2 - a, 0))
        kubus((.5, .16, .72), (-.36, 0, 1.12), mat('gantungan', '#d9372e', .4, lapis=.6), .1, (0, -.45, 0))
    return induk(g.isi, pos, rot, s)
def _jendela(x, y, z, l, t, bingkai='#ffffff'):
    """Jendela di dinding yang menghadap sumbu -y; z tepi bawahnya."""
    kubus((l + .3, .18, t + .3), (x, y - .02, z + t / 2), mat('kusen' + bingkai, bingkai, .6), .04); k = mat('kaca jendela', '#6fa3bd', .1, lapis=1); [kubus((l / 2 - .06, .16, t), (x + s * (l / 4 + .02), y - .06, z + t / 2), k, .01) for s in (-1, 1)]; kubus((l + .5, .4, .14), (x, y - .12, z - .2), mat('kusen' + bingkai, bingkai, .6), .03)
def _teralis(P, z, t, m, jarak=.42, r=.05):
    """Pagar jeruji mengikuti titik-titik P (x, y); z lantainya, t tingginya."""
    for u, v in zip(P, P[1:]):
        L = math.dist(u, v); n = max(2, round(L / jarak)); T = lambda q, h: (u[0] + (v[0] - u[0]) * q, u[1] + (v[1] - u[1]) * q, z + h)
        antara(T(0, t), T(1, t), r * 2, m, seg=16); antara(T(0, .16 * t), T(1, .16 * t), r * 1.2, m, seg=12); [antara(T(i / n, 0), T(i / n, t), r, m, seg=10) for i in range(n + 1)]
def _tanaman(x, y, z, s=1, bunga='#e2703a', benih=1):
    a = random.Random(benih); bubut([(0, 0), (.26, 0), (.34, .5), (.4, .52), (.38, .6), (.3, .52), (0, .48)], mat('pot tanah liat', '#c0633a', .85), (x, y, z), seg=32).scale = (s,) * 3
    for i in range(24): q, r = a.uniform(0, 2 * pi), a.uniform(.02, .36); bola(a.uniform(.1, .17) * s, (x + r * cos(q) * s, y + r * sin(q) * s, z + (.64 + a.uniform(0, .48)) * s), mat('daun tanaman', '#5d9a4c', .8) if i % 4 else mat('bunga ' + bunga, bunga, .6), seg=14)
def f11kin_balkon():
    """Anak di halaman melempar kunci lurus ke atas ke temannya yang menunggu di balkon lantai dua."""
    _padang(); kubus((40, 6.4, .14), (0, -.6, 0), mat('paving halaman', '#dccbaa', .9, benjol=.25, frek=16, ragam=.15, gelap='#cbb78f', frek2=.8), .03); n = mat('nat paving', '#c3af88', .9); [kubus((.05, 6.4, .01), (x * 1.6, -.6, .072), n, 0) for x in range(-12, 13)]; [kubus((40, .05, .01), (0, -3.6 + 1.5 * i, .072), n, 0) for i in range(5)]
    d, g, c = mat('dinding rumah', '#f6e2c0', .9, benjol=.08, frek=14), mat('lis rumah', '#d9775a', .8), mat('lantai balkon', '#e9e0d0', .8); kubus((14.4, .6, 12), (5.6, 3.0, 6), d, .04); kubus((14.6, .7, .4), (5.6, 2.96, 5.1), g, .04); kubus((.5, .8, 12), (-1.5, 2.95, 6), g, .04)
    zb = 5.3; kubus((6.6, 2.5, .34), (5.0, 1.5, zb - .17), c, .05); _teralis([(1.85, 2.6), (1.85, .4), (8.15, .4), (8.15, 2.6)], zb, 1.5, mat('pagar balkon', '#33506b', .4, logam=.3))
    kubus((2.7, .2, 3.9), (4.9, 2.66, zb + 1.95), mat('kusen#ffffff', '#ffffff', .6), .04); [kubus((1.14, .2, 3.6), (4.9 + s * .62, 2.6, zb + 1.85), mat('kaca jendela', '#6fa3bd', .1, lapis=1), .02) for s in (-1, 1)]; _jendela(8.9, 2.7, zb + 1.3, 1.9, 2.1); _jendela(.2, 2.7, zb + 1.3, 1.5, 2.1)
    kubus((2.0, .2, 3.7), (3.1, 2.66, 1.85), mat('kusen#ffffff', '#ffffff', .6), .04); kubus((1.7, .2, 3.5), (3.1, 2.6, 1.75), kayu('pintu rumah', '#a8683a', '#74431f', 1, 'Z'), .03); bola(.1, (3.75, 2.45, 1.7), mat('gagang', '#e8b93c', .3, logam=1), seg=20); _jendela(6.6, 2.7, 1.4, 2.6, 1.9); _jendela(10.6, 2.7, 1.4, 2.2, 1.9)
    [_tanaman(x, y, z, s, w, i) for i, (x, y, z, s, w) in enumerate(((7.6, 1.0, zb, 1.35, '#d2477f'), (6.5, .95, zb, 1.1, '#f0b429'), (1.75, 2.0, .07, 1.15, '#e2703a'), (4.9, 1.9, .07, 1.5, '#d2477f'), (8.6, 1.8, .07, 1.7, '#f0b429')))]
    _anak(2.5, .95, zb, .47, pi + .2, TANGKAP, baju='#f0b429', celana='#33415c', kuncir=True); _anak(-.42, .35, .07, .47, 0, LEMPAR, baju='#37a06b', celana='#2f4a7a')
    xk = .46; _gantungan((xk, .35, 5.75), (0, 0, 0), .62); b = mat('jejak kunci', '#ffffff', .8, alfa=.6)
    for i in range(1, 6): t = .13 * i; bola(.1, (xk, .35, 2.2 + 8.4 * t - 5.3 * t * t), b, seg=16)
    rumah(-10.5, 10.5, 0, 6.4, 4.6, 3.2, '#dfe9ee', '#7a8fb0'); [pohon(x, y, 0, s) for x, y, s in ((-4.4, 6.6, 2.1), (-14.5, 8, 1.9), (-7.6, 13, 2.2))]; [_semak(x, y, r) for x, y, r in ((-3.2, 3.6, .8), (-6.4, 4.2, .9), (-9.4, 4.0, .8))]; _belakang(20); _siang((.6, .6, -.72), 3.1); kamera((-3.4, -15.0, 4.1), (1.4, .8, 4.05), 32); return dict(terang=.1)
def f11kin_gedung():
    """Gedung tiga lantai dari depan, 276 x 352; 30 satuan SVG = 1 m. Tanahnya di y = 342, lantai atapnya di y = 18 (10,8 m).
    Dinding kanannya di x = 195, balkonnya sampai x = 225, dan tangan orang di balkon lantai dua kira-kira di (232, 210)."""
    X, Z = lambda x: x / 10 - 13.8, lambda y: 17.6 - y / 10; z0 = Z(342); kubus((27.2, 7, .9), (0, 2, z0 - .45), mat('trotoar gedung', '#c9ced8', .85), .15); d, g = mat('dinding gedung', '#f4dfbc', .9), mat('lis gedung', '#d9775a', .8)
    F = [z0 + f for f in (0, 9.9, 21.15, 32.4)]; kubus((15, 6, 32.4), (X(120), 3, z0 + 16.2), d, .05); [kubus((15.5, 6.4, .7), (X(120), 3, f - .1), g, .08) for f in F[1:]]; kubus((15.5, 6.4, 1.0), (X(120), 3, F[3] + .5), g, .1)
    for i in range(3):
        for j, x in enumerate((74, 120, 166)):
            if i == 0 and j == 1: kubus((3.4, .3, 6.6), (X(x), -.05, z0 + 3.3), mat('kusen#ffffff', '#ffffff', .6), .05); kubus((2.9, .3, 6.2), (X(x), -.12, z0 + 3.1), mat('pintu gedung', '#2f6b8a', .3, lapis=.6), .04); kubus((4.6, 1.6, .3), (X(x), -.6, z0 + 7.4), g, .06)
            else: _jendela(X(x), 0, F[i] + (3.3 if i else 2.7), 2.8, 4.6)
    p = mat('pagar balkon', '#33506b', .4, logam=.3)
    for z in F[1:3]: kubus((3.1, 5, .5), (X(210), 2.6, z - .25), mat('lantai balkon', '#e9e0d0', .8), .06); _teralis([(X(195), .3), (X(224), .3), (X(224), 4.9)], z, 3.0, p, .55, .07)
    _tanaman(X(203), 1.4, F[2], 2.4, '#e2703a', 2); _anak(X(211), 2.4, F[1], .89, 0, TANGKAP, baju='#f0b429', celana='#33415c', kuncir=True); return _selesai(35.2, 4, terang=.35)
def f11kin_pelempar():
    """Orang melempar ke atas, 64 x 60, menghadap ke kanan. Kakinya di y = 58, tangannya di (47, 22) atau 1,2 m di atas tanah untuk 30 satuan = 1 m."""
    z = 3.0 - 5.8; _anak(-.25, 0, z, .89, 0, LEMPAR, baju='#37a06b', celana='#2f4a7a'); return _selesai(6.4, 4)
def f11kin_kunci():
    """Dua anak kunci bergantungan merah, 24 x 30."""
    _gantungan((-.03, 0, -.1), (0, 0, 0), 1.1); return _selesai(3.0, 0)

# ---------- pelajaran 11: lemparan mendatar ----------
def _keping(pos, w='#e6ad3f', r=.42, rot=(0, 0, 0)):
    """Koin dengan tepi menonjol dan bintang di tengahnya, terletak mendatar."""
    with Kumpul() as g:
        m, d = mat('koin' + w, w, .28, logam=.9, lapis=.3), mat('koin gelap' + w, campur(w, '#5a4020', .35), .4, logam=.8); silinder(r, r * .16, (0, 0, 0), m, r * .03, seg=72); bubut([(r * .84, 0), (r * .96, 0), (r * .96, r * .05), (r * .84, r * .05)], m, (0, 0, r * .15), seg=72)
        lempeng([(r * (.5 if i % 2 == 0 else .22) * cos(pi / 2 + pi * i / 5), r * (.5 if i % 2 == 0 else .22) * sin(pi / 2 + pi * i / 5)) for i in range(10)], r * .05, d, (0, 0, r * .17), tumpul=.004)
    return induk(g.isi, pos, rot)
def _lantai_kayu(y1=5.2, a='#d9a566', b='#b07a42'):
    for i in range(9): kubus((60, 1.96, .1), (0, -12 + 2 * i, -.05), kayu(f'lantai {i % 3}', campur(a, '#ffffff', .06 * (i % 3)), b, .7, 'X', .5, .25), .02) if -12 + 2 * i < y1 else None
def f11kin_koin_meja():
    """Dua koin di tepi laci kayu. Seorang anak siap menyentil koin emasnya; di lantai menunggu sebuah piring kecil."""
    k, t, h = kayu('laci', '#b9804a', '#885530', 1, 'X'), kayu('atas laci', '#d3a066', '#9c6a3a', 1, 'X'), mat('gagang laci', '#e8b93c', .3, logam=1); z = 2.7
    kubus((7.6, 2.3, z - .3), (-3.0, 0, (z - .3) / 2 + .1), k, .05); kubus((8.1, 2.7, .26), (-3.0, 0, z - .13), t, .06); [(kubus((3.4, .12, 1.0), (x, -1.18, q), mat('muka laci', '#e9d3ac', .6, lapis=.2), .05), bola(.13, (x, -1.32, q), h, seg=24)) for x in (-4.85, -1.15) for q in (.8, 1.95)]
    _keping((.55, .1, z + .02), '#e6ad3f', .44); _keping((.55, -.86, z + .02), '#d3d8e2', .44)
    _anak(-.55, 1.62, .55, .62, -1.0, dict(leher=(.35, 1.95), tunduk=.3, siku=((1.05, 1.32), (.75, 1.2)), tangan=((2.1, 1.22), (1.35, 1.02)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#d9372e', celana='#33415c', kuncir=True)
    bubut([(0, 0), (.5, 0), (.62, .05), (.86, .2), (.9, .24), (.84, .25), (.6, .11), (0, .08)], mat('piring kecil', '#5fa8d8', .25, lapis=.8), (3.75, 1.25, .05), seg=72); bubut([(.62, .0), (.68, .0), (.68, .03), (.62, .03)], mat('lis piring', '#fbf7ee', .4), (3.75, 1.25, .165), seg=72)
    kubus((1.5, 1.05, .32), (-5.4, .15, z + .16), mat('buku biru', '#2f62d9', .5, lapis=.3), .05, (0, 0, .15)); kubus((1.3, .95, .26), (-5.35, .15, z + .46), mat('buku kuning', '#f0b429', .5, lapis=.3), .05, (0, 0, -.12)); _tanaman(-3.2, .35, z, 1.15, '#d2477f', 5)
    _lantai_kayu(); kubus((60, .3, 14), (0, 5.4, 7), mat('dinding kamar', '#cfe3e6', .9), 0); kubus((60, .2, .5), (0, 5.2, .25), mat('lis lantai', '#ffffff', .6), .04); _jendela(5.6, 5.2, 2.9, 4.4, 4.2)
    kubus((9.5, 4.6, .05), (1.6, -1.4, .02), mat('karpet', '#e9d9b6', .95, benjol=.5, frek=40), .02)
    langit([(-1, '#c9b8a5'), (0, '#fff4e2'), (1, '#eaf2ff')], .72); lampu((6, -7, 10), 1150, 3.2, '#fff0d8', (1, 0, 1.5)); lampu((-9, -8, 7), 420, 5, '#dbe8ff', (0, 0, 2)); kamera((4.6, -8.6, 5.7), (1.0, .4, 2.0), 38); return dict(terang=.12)
def f11kin_meja():
    """Meja dari samping untuk alat, 90 x 140: permukaannya di y = 8 dan tepi kanannya di x = 82. Kakinya panjang, dipotong alat di lantai."""
    k, t = kayu('kaki meja', '#b9804a', '#885530', 1, 'Z'), kayu('daun meja', '#d3a066', '#9c6a3a', 1, 'X'); X, Z = lambda x: x / 10 - 4.5, lambda y: 7 - y / 10; kubus((8.1, 3, .55), (X(41.5), 0, Z(8) - .275), t, .08); kubus((7.0, 2.6, .9), (X(41), 0, Z(8) - 1.0), mat('bingkai meja', '#a8713f', .6), .05); kubus((2.6, .1, .6), (X(41), -1.34, Z(8) - 1.0), mat('muka laci', '#e9d3ac', .6, lapis=.2), .04); bola(.14, (X(41), -1.45, Z(8) - 1.0), mat('gagang laci', '#e8b93c', .3, logam=1), seg=24)
    [kubus((.75, .7, 13), (X(x), y, Z(8) - 7), k, .06) for x in (11, 71) for y in (-.88, .88)]; return _selesai(14, 6)
def f11kin_piring():
    """Piring kecil dari samping agak ke atas, 34 x 12; dasarnya di y = 11."""
    a = rad(16); z = -.42 / cos(a); bubut([(0, 0), (.9, 0), (1.1, .1), (1.58, .42), (1.64, .5), (1.52, .5), (1.05, .2), (0, .16)], mat('piring kecil', '#5fa8d8', .25, lapis=.8), (0, 0, z), seg=72); bubut([(1.12, 0), (1.22, .06), (1.18, .1), (1.08, .04)], mat('lis piring', '#fbf7ee', .4), (0, 0, z + .22), seg=72); return _selesai(3.4, 16, (0, 0, -.12))
def f11kin_koin_emas(): _keping((0, 0, -.06), '#e6ad3f', .82, (0, 0, .2)); return _selesai(1.8, 22)
def f11kin_koin_perak(): _keping((0, 0, -.06), '#cfd6e2', .82, (0, 0, .2)); return _selesai(1.8, 22)

# ---------- pelajaran 11: cerita penemuannya ----------
def _roda_jari(x, y, z, r, m, b, n=12):
    """Roda kayu berjari-jari dengan ban besi; porosnya sejajar sumbu y."""
    cincin(x, y, z, r, .12, b); cincin(x, y, z, r * .9, .13, m); cakram(x, y, z, r * .2, .42, m, .05); cakram(x, y - .06, z, r * .1, .5, b, .03); [antara((x, y, z), (x + r * .88 * cos(a), y, z + r * .88 * sin(a)), .065, m, seg=12) for a in [2 * pi * i / n + .1 for i in range(n)]]
def _menara(x, y, r, t, m, a):
    silinder(r, t, (x, y, 0), m, .05); silinder(r * 1.14, .7, (x, y, t - .2), m, .05); [kubus((r * .34, r * .3, .7), (x + r * 1.02 * cos(q), y + r * 1.02 * sin(q), t + .8), m, .03, (0, 0, q)) for q in [2 * pi * i / 10 for i in range(10)]]; antara((x, y, t + .4), (x, y, t + 3.2), .06, a); jala('panji', [(x, y, t + 3.1), (x + 1.7, y, t + 2.7), (x, y, t + 2.3)], [(0, 1, 2)], mat('panji merah', '#c8322b', .7), halus=False)
def f11kin_meriam():
    """Meriam di depan benteng. Titik-titik putih menggambar dugaan lama tentang lintasan peluru: lurus, melengkung, lalu jatuh tegak."""
    _padang('#a5bf78', '#86a35b'); p, k, b = mat('perunggu meriam', '#b9853c', .3, logam=1, benjol=.05, frek=30), kayu('kayu meriam', '#8f5f36', '#5f3d21', 1, 'X'), mat('besi meriam', '#4a5160', .45, logam=.7); e = rad(45); xc, zc = -5.6, 1.9
    with Kumpul() as g: bubut([(0, 0), (.5, 0), (.62, .12), (.62, .5), (.74, .55), (.74, .72), (.62, .78), (.54, 1.9), (.63, 1.95), (.63, 2.12), (.52, 2.18), (.43, 3.7), (.57, 3.82), (.57, 4.05), (.44, 4.1), (.25, 4.1), (.25, 3.5), (0, 3.5)], p, (0, 0, -1.5)); bola(.25, (0, 0, -1.7), p); antara((0, -.95, 0), (0, .95, 0), .17, p)
    induk(g.isi, (xc, 0, zc), (0, pi / 2 - e, 0)); [_roda_jari(xc, y, 1.25, 1.25, k, b) for y in (-1.02, 1.02)]; [antara((xc + .5, y, 1.75), (xc - 3.1, y * .7, .3), .22, k) for y in (-.6, .6)]; antara((xc, -1.2, 1.25), (xc, 1.2, 1.25), .13, b); kubus((.5, 1.3, .3), (xc - 2.7, 0, .4), k, .05)
    S = Vector((xc + 2.75 * cos(e), zc + 2.75 * sin(e))); d = Vector((cos(e), sin(e))); P = S + d * 3.9; R = 2.3; C = P + Vector((d.y, -d.x)) * R; J = [S + d * (3.9 * i / 9) for i in range(1, 9)] + [C + R * Vector((cos(q), sin(q))) for q in [pi * .75 - pi * .75 * i / 13 for i in range(14)]] + [Vector((C.x + R, C.y - .45 * i)) for i in range(1, int(C.y / .45))]; m = pijar('lintasan dugaan', '#ffffff', 1.5); [bola(.095, (q.x, 0, q.y), m, seg=16) for i, q in enumerate(J) if i != 15]
    bola(.3, (J[15].x, 0, J[15].y), mat('peluru', '#2b2f38', .35, logam=.6)); [bola(.27, (xc - 1.7 + .56 * i + .28 * j, -2.3, .27 + .46 * j), mat('peluru', '#2b2f38', .35, logam=.6)) for j in range(3) for i in range(3 - j)]; silinder(.9, .06, (C.x + R, 0, -.02), mat('tanah kena', '#8b6a45', .95, benjol=.6, frek=6), .02)
    _anak(xc - 2.3, 1.9, 0, .62, -.25, dict(DIAM, siku=((.55, 1.6), (-.1, .9)), tangan=((1.3, 1.9), (.1, -.05))), baju='#7b3b2e', celana='#e3d3ae', rambut='#4a2f1e'); silinder(.62, .12, (xc - 2.27, 1.9, 3.42), mat('topi baret', '#24325c', .8), .05)
    s = mat('batu benteng', '#d8c5a0', .9, benjol=.4, frek=3, ragam=.3, gelap='#bfa77d', frek2=.7); a = mat('tiang panji', '#6b4a2b', .7); [_menara(x, y, r, t, s, a) for x, y, r, t in ((7.0, 15, 1.7, 7.2), (14.5, 17, 2.0, 9.0), (1.0, 18, 1.5, 6.4))]; kubus((15, 1.2, 4.6), (7.8, 17, 2.3), s, .05); [kubus((.8, 1.3, .8), (1.6 + 1.6 * i, 17, 4.9), s, .03) for i in range(10)]; kubus((2.0, .2, 2.8), (10.6, 16.35, 1.4), mat('gerbang', '#5f3d21', .7), .05)
    [cemara(x, y, 0, t, '#4a7a4a') for x, y, t in ((-13, 17, 7), (-10.5, 19, 8), (-7.6, 18, 7.4), (-16, 21, 8), (21, 18, 8), (24, 21, 9))]; [cemara(x, 44 + x % 5, 0, 10) for x in range(-60, 62, 6)]; _helai(-14, 12, -6.5, -1.6, 2600, h=(.1, .28)); _siang((.5, .6, -.72), 3.1); kamera((-1.5, -16.6, 3.9), (-1.3, 0, 3.75), 37); return dict(terang=.08)
def f11kin_meja_galileo():
    """Bola perunggu menggelinding di papan luncur, lepas dari tepi meja, dan jatuh makin jauh kalau dilepas makin tinggi."""
    k, t = kayu('meja bengkel', '#a8713f', '#6d4526', 1, 'X'), kayu('papan luncur', '#d9a866', '#a97a42', 1, 'X'); H = 3.0; kubus((5.6, 2.6, .26), (-4.4, 0, H - .13), k, .05); [kubus((.34, .34, H - .2), (x, y, (H - .2) / 2), k, .04) for x in (-6.9, -1.95) for y in (-1.0, 1.0)]; kubus((5.0, .2, .3), (-4.4, 0, .9), k, .03)
    # papan luncur: lurus miring, melengkung, lalu mendatar di tepi meja
    Q = [(-6.7, 5.35), (-4.0, 3.78)] + [(-4.0 + 1.9 * u, 3.78 - 1.1 * u + .52 * u * u) for u in (.25, .5, .75, 1)] + [(-1.55, 3.2)]; atas = [(x, z) for x, z in Q]; bawah = [(x, z - .22) for x, z in reversed(Q)]; profil(atas + bawah, .9, t, 0, .03); [pipa([(x, y, z + .02) for x, z in Q], .05, k, jenis='POLY') for y in (-.3, .3)]; kubus((.24, .8, 2.1), (-6.45, 0, 4.05), k, .03); kubus((.24, .8, .62), (-4.2, 0, 3.32), k, .03)
    b = mat('perunggu bola', '#c98f3c', .22, logam=1); x0, z0, u = -1.55, 3.36, .003623; m = [mat('jejak' + w, w, .5, pijar=.35) for w in ('#7fb0ff', '#ffb23e', '#ff7f6b', '#c39bff')]; tinta = mat('tinta lantai', '#33271c', .9); T = 3.2
    for j, D in enumerate((800, 1172, 1328, 1500)):
        L = D * u; [bola(.1, (x0 + L * q, 0, z0 - T * q * q), m[j], seg=14) for q in [i / 13 for i in range(1, 13)]]; bola(.13, (x0 + L, 0, .1), tinta, (1, 1, .3), 20)
    bola(.2, (x0 + 1172 * u * .62, 0, z0 - T * .62 ** 2), b); bola(.2, (-5.9, 0, 5.12), b)
    kubus((6.4, 1.5, .03), (2.4, 0, .06), mat('kertas lantai', '#f1e4c4', .95, ragam=.2, gelap='#e0cc9e', frek=2), .005)
    kubus((2.2, 1.6, .9), (-3.7, 2.2, .45), k, .05); _anak(-3.75, 1.75, .9, .72, pi + .35, dict(leher=(.2, 2.0), tunduk=.14, siku=((1.05, 1.75), (.9, 1.35)), tangan=((2.0, 2.3), (1.6, .75)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1))), baju='#2f4538', celana='#2b2f3d', rambut='#8a8178'); c = mat('janggut', '#a39a90', .9, benjol=.8, frek=9, jarak=.05); q = pi + .35; bola(.27, (-3.75 + .62 * .72 * cos(q), 1.75 + .62 * .72 * sin(q), .9 + (2.38 + 2.3) * .72), c, (.9, .95, 1.2), 24, goyang=.12)
    d = mat('dinding bengkel', '#c9b796', .95, benjol=.45, frek=1.6, ragam=.35, gelap='#ab966f', frek2=.8); kubus((60, .4, 14), (0, 5.4, 7), d, 0); _jendela(3.4, 5.2, 3.3, 3.4, 4.2, '#8f5f36'); kubus((60, 40, .3), (0, -6, -.12), mat('ubin bengkel', '#b98a63', .85, benjol=.3, frek=2.2, ragam=.35, gelap='#9a6d49'), 0); n = mat('nat bengkel', '#7d5638', .9); [kubus((.06, 40, .02), (x * 2.2, -6, .035), n, 0) for x in range(-9, 10)]; [kubus((60, .06, .02), (0, -14 + 2.2 * i, .035), n, 0) for i in range(9)]; kubus((4.4, .5, .16), (-3.4, 5.0, 6.6), k, .03); [(silinder(.26, .7, (x, 4.95, 6.68), mat('botol' + w, w, .3, lapis=.6), .1)) for x, w in ((-5.0, '#5b8a72'), (-4.3, '#b9563c'), (-1.9, '#d9b45a'))]; [kubus((.24, .4, 1.0), (-3.6 + .3 * i, 4.95, 7.18), mat('buku' + w, w, .6), .03) for i, w in enumerate(('#7b3b2e', '#2e5b73', '#8a7a3c', '#5a3f6b'))]
    langit([(-1, '#4a3a2c'), (0, '#c9ad86'), (1, '#dfe4ee')], .5); lampu((5, -7, 9), 1500, 3, '#ffe6bc', (0, 0, 1.6)); lampu((3.4, 4.6, 7), 260, 3, '#dbe8ff', (1, 0, 0)); lampu((-9, -7, 6), 380, 5, '#ffdcae', (-3, 0, 2)); kamera((-.6, -14.6, 4.9), (-1.6, 0, 2.75), 36); return dict(terang=.12)
def f11kin_buku_1638():
    """Buku tua terbuka bergambar separuh parabola: jarak mendatarnya sama, jarak turunnya 1, 4, 9."""
    a = random.Random(5); p = mat('kertas tua', '#efe2bf', .9, ragam=.15, gelap='#ddcb9c'); t = mat('tinta', '#3b3027', .8); z = lambda x: .26 * (1 - (abs(x) / 3.1) ** 2.2) ** .5 + .1 if abs(x) < 3.1 else .1; tinggi = lambda x: z(.35 + 2.7 * abs(x) / 3.08) + .03
    with Kumpul() as g:
        kubus((6.5, 4.6, .1), (0, 0, .05), mat('sampul buku', '#4a3a63', .6), .03); [lembar(lambda u, v, s=s: (s * (.03 + 3.05 * u), -2.15 + 4.3 * v, z(.35 + 2.7 * u) - .22 * max(0, 1 - u * 6)), 30, 2, p, tebal=.02) for s in (-1, 1)]
        G = lambda P, r=.02, m=t: pipa([(x, y, tinggi(x) + .005) for (x0, y0), (x1, y1) in zip(P, P[1:]) for x, y in [(x0 + (x1 - x0) * i / 8, y0 + (y1 - y0) * i / 8) for i in range(9)]], r, m, jenis='POLY', sisi=2)
        [G([(-2.75, 1.75 - .3 * j), (-2.75 + a.uniform(2.0, 2.35), 1.75 - .3 * j)]) for j in range(12)]; [G([(.5, y), (.5 + l, y)]) for y, l in ((-1.2, 2.2), (-1.5, 2.1), (-1.8, 1.4))]
        x0, y0, u, q = .62, 1.6, .62, .26; G([(x0 - .1, y0), (x0 + 3 * u + .2, y0)], .022); [G([(x0 + i * u, y0), (x0 + i * u, y0 - q * i * i)], .016) for i in (1, 2, 3)]; G([(x0, y0), (x0, y0 - q * 9.4)], .022); [G([(x0, y0 - q * i * i), (x0 + i * u, y0 - q * i * i)], .012) for i in (1, 2, 3)]; G([(x0 + 3 * u * i / 16, y0 - q * 9 * (i / 16) ** 2) for i in range(17)], .042, mat('tinta biru', '#2447a8', .6)); [bola(.075, (x0 + i * u, y0 - q * i * i, tinggi(x0 + i * u) + .03), mat('tinta merah', '#b3322a', .5), seg=20) for i in (0, 1, 2, 3)]
    induk(g.isi, (-.35, -.05, 0), (0, 0, .07)); m = mat('bulu', '#f4f1ea', .8)
    with Kumpul() as h: lembar(lambda u, v: (2.6 * u, 2.0 * u + (v - .5) * .75 * sin(pi * min(1, u * 1.05 + .02)) ** .7, .15 + .9 * u ** 1.5), 40, 6, m, tebal=.01); pipa([(-.5, -.4, .1), (.8, .6, .3), (2.6, 2.0, 1.05)], .035, m)
    induk(h.isi, (3.3, -1.9, 0)); bubut([(0, 0), (.55, 0), (.62, .1), (.6, .6), (.35, .8), (.4, .92), (.28, .92), (.25, .8), (0, .75)], mat('botol tinta', '#24324f', .1, lapis=1), (4.5, 1.8, 0)); silinder(.72, .12, (-4.9, 1.5, 0), mat('tatakan', '#cf9a3c', .3, logam=1), .04); antara((-4.9, 1.5, .1), (-4.9, 1.5, 1.5), .3, mat('lilin tua', '#f4ecd6', .5, sss=.4)); bola(.12, (-4.9, 1.5, 1.76), pijar('api lilin', '#ffc45a', 12), (1, 1, 2)); titik((-4.9, 1.1, 2.1), 150, '#ffb45a', .2); [bola(r, (x, y, r), mat('perunggu bola', '#c98f3c', .22, logam=1)) for x, y, r in ((-4.7, -1.2, .42), (-3.95, -1.9, .28))]
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja tua', '#7a4d2c', '#4b2c17', .5, 'X', .5, .2), .05); langit([(-1, '#5a4a38'), (0, '#c9ad86'), (1, '#dfe4ee')], .4); lampu((5, -6, 9), 640, 3, '#ffe6c0', (0, 0, 0)); kamera((0, -9.0, 7.0), (0, .05, .1), 37); return dict(terang=.12)

# ---------- pelajaran 12: gerak parabola ----------
def _bunga(x, y, z, t, w='#f0b429', r=.3, condong=0):
    """Setangkai bunga berkelopak enam, tangkainya setinggi t."""
    d, k = mat('tangkai bunga', '#4f8f3f', .7), mat('kelopak ' + w, w, .6, sss=.1); p = (x + condong * t, y, z + t); antara((x, y, z), p, .035, d, seg=10); [bola(.16, (x + condong * t * q + s * .13, y - .02, z + t * q), d, (1, .45, .35), 14, (0, -s * .6, 0)) for q, s in ((.35, 1), (.55, -1))]
    [bola(r * .42, (p[0] + r * .62 * cos(a), p[1] - .06, p[2] + r * .62 * sin(a)), k, (1, .45, 1), 16) for a in [2 * pi * i / 6 for i in range(6)]]; bola(r * .36, (p[0], p[1] - .12, p[2]), mat('putik bunga', '#8a4f1f' if w != '#8a4f1f' else '#f0b429', .7), (1, .6, 1), 18)
def _rumpun(x, y, z, s=1, W=('#f0b429', '#d2477f', '#ffffff', '#e2703a'), n=7, benih=1):
    """Rumpun bunga dengan daun lebat di pangkalnya, lebarnya kira-kira 3 satuan."""
    a = random.Random(benih); d = mat('daun rumpun', '#5d9a4c', .8, benjol=.3, frek=8)
    [bola(a.uniform(.28, .42) * s, (x + a.uniform(-1.15, 1.15) * s, y + a.uniform(-.4, .4) * s, z + a.uniform(.15, .5) * s), d, (1, .8, .8), 18, goyang=.15) for _ in range(15)]; [_bunga(x + (-1.15 + 2.3 * i / (n - 1)) * s, y - .35 * s + a.uniform(-.15, .2) * s, z + .3 * s, a.uniform(.9, 1.9) * s, W[i % len(W)], .34 * s, a.uniform(-.12, .12)) for i in range(n)]
def f11kin_selang():
    """Anak menyiram kebun dengan selang; pancuran airnya melengkung ke bedeng bunga di seberang jalan setapak."""
    _padang('#8fc26a', '#6fa54d'); a = _bahan_air('#dff3fd'); kubus((3.4, 60, .06), (.1, 20, 0), mat('jalan setapak', '#e6d2ab', .95, benjol=.4, frek=12, ragam=.25, gelap='#d3bb8c'), .02)
    for y, W, b in ((.3, ('#f0b429', '#e2703a', '#f7f2e8'), 1), (2.6, ('#d2477f', '#f7f2e8', '#8a5bd1'), 2)):
        kubus((8.4, 1.7, .5), (6.6, y, .22), kayu('papan bedeng', '#b9804a', '#885530', 1, 'X'), .05); kubus((8.0, 1.3, .1), (6.6, y, .46), mat('tanah bedeng', '#6b4a33', .95, benjol=.8, frek=9), .02); [_rumpun(3.9 + 2.7 * i, y, .46, 1.0, W, 6, b * 7 + i) for i in range(3)]
    p = dict(leher=(-.05, 2.0), siku=((.6, 1.25), (.55, 1.15)), tangan=((1.35, 1.45), (1.1, 1.2)), lutut=((.15, -1.05), (-.15, -1.05)), kaki=((.2, -2.1), (-.3, -2.08))); X, Y = -4.6, -.2; _anak(X, Y, 0, .66, 0, p, baju='#2f62d9', celana='#33415c')
    k, h = mat('kuningan selang', '#d9a441', .28, logam=1), mat('selang hijau', '#37a06b', .5, lapis=.4); m = Vector((X + 1.62, Y - .1, 2.72)); antara(tuple(m - Vector((.62, 0, .66))), tuple(m), .13, k, .075); pipa([tuple(m - Vector((.62, 0, .66))), (X + .6, Y - .2, 1.6), (X + .1, Y - .75, .5), (X - .6, Y - .9, .12), (X - 2.4, Y - .2, .1), (X - 4.6, Y + 1.0, .1), (X - 7.5, Y + .6, .1)], .1, h)
    _semburan(lambda q: (m.x + (5.9 - m.x) * q, m.y + (.3 - m.y) * q, m.z + 8.6 * q - (8.6 + m.z - 1.4) * q * q), 60, a, .085, 70, 520); [_semburan(lambda q, d=d: (m.x + (5.9 + d - m.x) * q, m.y + (.3 + d * .3 - m.y) * q, m.z + (8.6 + d * .5) * q - (8.6 + d * .5 + m.z - 1.4) * q * q), 60, a, .03, 50, 130, benih=9 + i) for i, d in enumerate((-.45, .4))]
    g = mat('pagar kebun', '#fbf7ee', .7); [profil([(x - .17, .1), (x - .17, 1.7), (x, 1.95), (x + .17, 1.7), (x + .17, .1)], .08, g, 6.2, .02) for x in [-14 + .56 * i for i in range(56)] if abs(x) > 1.9]; [kubus((14.2, .06, .16), (s * 9.1, 6.28, z), g, .01) for s in (-1, 1) for z in (.6, 1.35)]
    rumah(-9.4, 12.4, 0, 7, 4.8, 3.3, '#f6e6cd', '#c25d3c'); [pohon(x, y, 0, s) for x, y, s in ((-3.4, 10.5, 1.9), (6.0, 11.5, 2.1), (12.6, 9.6, 1.8), (-14.6, 9.5, 1.9))]; [_semak(x, y, r) for x, y, r in ((-6.6, 5.2, .8), (-10.4, 5.0, .9), (3.0, 5.3, .7), (10.8, 5.2, .8))]; _helai(-11, -1.9, -4.2, 4.6, 5200, h=(.08, .2)); _helai(2, 12, -4.4, -.8, 2600, 'helai 2', (.08, .2)); _belakang(21)
    _siang((.45, .65, -.7), 3.1); kamera((-.9, -13.2, 4.7), (.5, .4, 2.05), 34); return dict(terang=.1)
def f11kin_bak():
    """Bak tanam panjang untuk alat, 324 x 36: tanahnya di y = 12, dasar papannya di y = 32."""
    Z = lambda y: 1.8 - y / 10; k = kayu('papan bak', '#b9804a', '#885530', 1, 'X'); kubus((32, 2.8, 2.0), (0, 0, Z(22)), k, .08); kubus((31.4, 2.3, .1), (0, 0, Z(12)), mat('tanah bak', '#6b4a33', .95, benjol=.8, frek=6), .03); [kubus((.5, .12, 2.05), (-15.6 + 5.2 * i, -1.44, Z(22)), kayu('bilah bak', '#a06a3a', '#74481f', 1, 'Z'), .04) for i in range(7)]
    a = random.Random(4); d = mat('tunas bak', '#6bb04f', .7)
    for i in range(38):
        x = -15.2 + .82 * i; t = a.uniform(.35, .6); [bola(.2, (x + s * .13, .75, Z(12) + t), d, (1, .5, .4), 14, (0, -s * .7, 0)) for s in (-1, 1)]; antara((x, .75, Z(12)), (x, .75, Z(12) + t), .035, d, seg=8)
    return _selesai(32.4, 8)
def f11kin_rumpun():
    """Rumpun bunga untuk alat, 44 x 38; pangkalnya di y = 36."""
    _rumpun(0, 0, -1.72, 1.2, benih=5); return _selesai(4.4, 6)
def f11kin_nosel():
    """Ujung selang mendatar ke kanan, 30 x 14; mulutnya di (29, 7)."""
    k, h = mat('kuningan selang', '#d9a441', .28, logam=1), mat('gagang nosel', '#d9372e', .4, lapis=.6); bubut([(0, 0), (.36, 0), (.42, .1), (.42, .5), (.34, .58), (.34, 1.0), (.44, 1.1), (.44, 1.5), (.3, 1.7), (.26, 2.6), (.34, 2.68), (.34, 2.84), (.2, 2.9), (0, 2.9)], k, (-1.5, 0, 0), rot=(0, pi / 2, 0)); bubut([(.45, .12), (.47, .16), (.47, .44), (.45, .48)], h, (-1.5, 0, 0), rot=(0, pi / 2, 0)); return _selesai(3.0, 0)

# ---------- pelajaran 13: tendangan bebas ----------
MENENDANG = dict(leher=(-.14, 2.0), siku=((.72, 1.25), (-.6, 1.1)), tangan=((1.15, .75), (-1.1, .7)), lutut=((.78, -.7), (-.05, -1.05)), kaki=((1.6, -1.2), (-.18, -2.1)))
BERTAHAN = dict(leher=(0, 2.0), siku=((.32, .92), (.32, .92)), tangan=((.52, .05), (.52, .05)), lutut=((.05, -1.05), (-.05, -1.05)), kaki=((0, -2.1), (0, -2.1)))
def _gawang_jala(l, t, d, r=.07, jarak=.32):
    """Gawang menghadap sumbu -x; garis gawangnya di x = 0, jalanya memanjang ke +x."""
    m, j = mat('tiang gawang', '#ffffff', .35, lapis=.5), mat('jala gawang', '#f4f6fa', .9, alfa=.75); q = d * .42; [antara((0, s * l / 2, 0), (0, s * l / 2, t), r, m) for s in (-1, 1)]; antara((0, -l / 2, t), (0, l / 2, t), r, m); [antara((0, s * l / 2, .03), (d, s * l / 2, .03), r * .6, m) for s in (-1, 1)]; antara((d, -l / 2, .03), (d, l / 2, .03), r * .6, m)
    n = max(6, round(l / jarak)); T = lambda y, u: (q * min(1, u * 2.5), y, t) if u < .4 else (q + (d - q) * (u - .4) / .6, y, t * (1 - (u - .4) / .6)); [pipa([T(-l / 2 + l * i / n, u) for u in (0, .2, .4, .7, 1)], .016, j, jenis='POLY', sisi=2) for i in range(n + 1)]; [pipa([T(-l / 2, u), T(l / 2, u)], .016, j, jenis='POLY', sisi=2) for u in (.15, .3, .4, .52, .64, .76, .88)]
    for s in (-1, 1): [pipa([(q * u, s * l / 2, t), (d * u, s * l / 2, 0)], .016, j, jenis='POLY', sisi=2) for u in (.33, .66, 1)]; [pipa([(0, s * l / 2, t * v), ((q + (d - q) * (1 - v)) , s * l / 2, t * v)], .016, j, jenis='POLY', sisi=2) for v in (.2, .4, .6, .8)]
def f11kin_tendangan():
    """Tendangan bebas dilihat dari belakang penendang: bolanya baru melewati kepala pagar betis, menuju gawang."""
    [kubus((90, 5.5, .1), (0, -24.75 + 5.5 * i, -.05), mat(f'belang {i % 2}', ('#84c062', '#75b155')[i % 2], .95, ragam=.15, gelap=('#76b154', '#68a349')[i % 2], frek=1.2), 0) for i in range(20)]; p = mat('garis lapangan', '#ffffff', .8); [kubus(u, (x, y, .01), p, 0) for u, x, y in (((60, .14, .02), 1.2, 11), ((20, .14, .02), 1.2, 5.0), ((.14, 6, .02), -8.8, 8), ((.14, 6, .02), 11.2, 8), ((44, .14, .02), 1.2, -7.0), ((.14, 18, .02), -20.8, 2), ((.14, 18, .02), 23.2, 2))]
    with Kumpul() as g: _gawang_jala(8.05, 2.68, 2.2, .1, .36)
    induk(g.isi, (1.2, 11, 0), (0, 0, pi / 2)); s = .36; _anak(-2.35, -9.75, 0, s, pi / 2 - .3, MENENDANG, baju='#2f62d9', celana='#ffffff', rambut='#17130f'); [_anak(-1.15 + .78 * i, 0, 0, s * (1, 1.04, .98, 1.02)[i], -pi / 2 - .15, BERTAHAN, baju='#d9372e', celana='#26324f', rambut=('#17130f', '#4a2f1e', '#2a1d18', '#17130f')[i], kulit=('#c98d62', '#b97b52', '#d9a077', '#c98d62')[i]) for i in range(4)]
    _anak(1.5, 10.5, 0, s * 1.05, -pi / 2, dict(DIAM, siku=((.3, 1.5), (.3, 1.5)), tangan=((.5, 2.4), (.5, 2.4)), lutut=((.3, -1.0), (.3, -1.0)), kaki=((.1, -2.0), (.1, -2.0))), baju='#f0b429', celana='#1f7a4d'); f = lambda q: (-1.7 + 6.3 * q, -8.7 + 19.7 * q, .3 + 13.0 * q - 11.2 * q * q); b = mat('jejak bola', '#ffffff', .9, alfa=.8); [bola(.07, f(.56 * i / 14), b, seg=14) for i in range(1, 14)]; bola_kaki(.27, f(.56), 1.0)
    kubus((90, .3, 1.3), (0, 15.6, .65), mat('papan tepi', '#2f62d9', .5, lapis=.3), .04); [kubus((6.5, .34, 1.1), (-36 + 13 * i, 15.58, .66), mat('papan tepi terang', '#f4f6fa', .5), .04) for i in range(7)]; [pohon(x, 21 + (x * 7) % 4, 0, 1.7 + .15 * (x % 3)) for x in range(-34, 40, 5)]; [cemara(x, 34 + x % 4, 0, 8) for x in range(-60, 62, 6)]
    _siang((.5, .5, -.75), 3.1); kamera((2.6, -19.0, 3.9), (.35, 0, 1.75), 33); return dict(terang=.1)
def f11kin_gawang():
    """Gawang dari samping untuk alat, 44 x 44; 14,5 satuan = 1 m. Tiang depannya di x = 5, tanahnya di y = 42, mistarnya di y = 6,6."""
    with Kumpul() as g: _gawang_jala(2.4, 3.54, 3.4, .12, .4)
    induk(g.isi, (-1.7, 0, -2.0)); return _selesai(4.4, 5)
def f11kin_betis():
    """Pagar betis dari samping untuk alat, 26 x 34: tingginya 27,5 satuan atau 1,9 m, kakinya di y = 32."""
    s = 2.75 / 5.62; [_anak(.12 * i - .3, .55 * i - .8, -1.5, s * (1, .97, 1, .98)[i], pi, BERTAHAN, baju='#d9372e', celana='#26324f', rambut=('#17130f', '#4a2f1e', '#2a1d18', '#17130f')[i]) for i in range(4)]; return _selesai(3.4, 5)
def f11kin_penendang():
    """Penendang dari samping untuk alat, 40 x 32, menghadap ke kanan; kakinya di y = 30."""
    _anak(-.35, 0, -1.4, .47, 0, MENENDANG, baju='#2f62d9', celana='#ffffff', rambut='#17130f'); return _selesai(4.0, 4)
def f11kin_bola():
    """Bola sepak, 12 x 12."""
    bola_kaki(.56, (0, 0, 0), .4); return _selesai(1.2, 0)
def f11kin_lapangan():
    """Tanah lapangan dari samping, 360 x 24; rumputnya mulai y = 6."""
    Z = lambda y: 1.2 - y / 10; kubus((35.6, 2.4, 1.5), (0, 0, Z(15.5)), mat('tanah lapangan', '#7a5236', .95, benjol=.8, frek=5, ragam=.5), .12); rumput(-17.6, 17.6, -1.2, 1.2, 9000, mat('helai lapangan', '#6aa544', .8, ragam=.6, gelap='#3f7a2c', frek=.9), (.12, .3), Z(8), .04); kubus((35.62, 2.42, .12), (0, 0, Z(8)), mat('dasar lapangan', '#4f8436', .95), .04); return _selesai(36, 6)

# ---------- pelajaran 14: komidi putar ----------
def _kuda(x, y, z, s=1, putar=0, w='#fbf7ee', surai='#d9a441', pelana='#d9372e', tiang=None):
    """Kuda komidi putar yang sedang melompat, menghadap sumbu x positif; badannya di z + 1,7 s. tiang: (bawah, atas) sebelum diperbesar."""
    with Kumpul() as g:
        c, m, e, k = mat('kuda ' + w, w, .3, lapis=.7), mat('surai ' + surai, surai, .45, lapis=.3), mat('emas kuda', '#e0ae45', .25, logam=1), mat('kuku kuda', '#5b4636', .5); p = mat('pelana ' + pelana, pelana, .45, lapis=.4)
        bola(.6, (0, 0, 1.7), c, (1.5, .68, .82)); bola(.55, (.62, 0, 1.8), c, (1, .72, 1)); bola(.57, (-.68, 0, 1.76), c, (1, .74, 1)); antara((.78, 0, 1.95), (1.28, 0, 2.78), .36, c, .22); bola(.26, (1.3, 0, 2.82), c); antara((1.3, 0, 2.86), (1.86, 0, 2.5), .24, c, .16); bola(.17, (1.88, 0, 2.48), c)
        [antara((1.2, y, 2.98), (1.16, y * 1.25, 3.3), .08, c, .02) for y in (-.12, .12)]; [bola(.045, (1.5, y, 2.84), mat('mata kuda', '#20242c', .2, lapis=1)) for y in (-.21, .21)]
        [bola(.17, (1.12 - .5 * i / 6 + .02, 0, 2.98 - .82 * i / 6), m, (.8, .55, 1.15), 20, (0, .5, 0)) for i in range(7)]; bola(.13, (1.38, 0, 3.02), m, (1.3, .7, .8)); pipa([(-1.16, 0, 1.95), (-1.5, 0, 2.0), (-1.72, 0, 1.6), (-1.7, 0, .95)], .15, m, ujung=lambda q: 1.1 - .7 * q)
        for a, b, d, u in (((.8, 1.5), (1.35, 1.2), (1.2, .62), -.24), ((.7, 1.45), (1.15, 1.42), (1.45, .95), .24), ((-.85, 1.5), (-1.12, 1.0), (-1.62, .72), -.24), ((-.8, 1.5), (-.8, .92), (-1.25, .55), .24)): kapsul((a[0], u, a[1]), (b[0], u, b[1]), .2, c, .13); kapsul((b[0], u, b[1]), (d[0], u, d[1]), .13, c, .09); antara((d[0], u, d[1]), (d[0] + (d[0] - b[0]) * .22, u, d[1] + (d[1] - b[1]) * .22), .12, k, .14)
        bola(.5, (-.05, 0, 1.98), p, (1.0, .82, .55)); bola(.2, (-.48, 0, 2.3), p, (.6, 1.3, 1)); pipa([(.05, -.47, 1.7), (.05, -.5, 1.3)], .035, e); [pipa([(1.62, 0, 2.62), (1.3, s * .3, 2.45), (.4, s * .32, 2.35)], .035, e) for s in (-1, 1)]; cincin(1.66, 0, 2.62, .19, .035, e)
        if tiang: antara((.12, 0, tiang[0]), (.12, 0, tiang[1]), .065, e)
    return induk(g.isi, (x, y, z), (0, 0, putar), s)
BERKUDA = dict(leher=(.05, 2.0), siku=((.5, 1.15), (.5, 1.15)), tangan=((1.0, 1.5), (1.0, 1.35)), lutut=((.75, -.5), (.75, -.5)), kaki=((.55, -1.5), (.55, -1.5)))
def _di_kuda(r, a, z, s, w, surai, pelana, anak=None, H=6.0):
    """Kuda di jarak r dan sudut a dari pusat komidi, menghadap arah putarannya; anak: pakaian penunggangnya."""
    x, y, p = r * cos(a), r * sin(a), a + pi / 2; _kuda(x, y, z, s, p, w, surai, pelana, ((.55 - z) / s, (H - z) / s))
    if anak:
        with Kumpul() as g: orang(BERKUDA, **anak)
        induk(g.isi, (x - .28 * s * cos(p), y - .28 * s * sin(p), z + 2.42 * s), (0, 0, p), .43)
def f11kin_komidi():
    """Komidi putar di taman bermain: kuda putih dekat pusatnya dan kuda kuning di tepinya, masing-masing ditunggangi seorang anak."""
    _padang('#8fc26a', '#6fa54d'); kubus((80, 26, .06), (0, -2, 0), mat('lantai taman', '#e2cda6', .92, benjol=.3, frek=14, ragam=.2, gelap='#cfb68a'), .02); R = 5.5; m, k, e, b = mat('merah komidi', '#d9372e', .4, lapis=.5), mat('krem komidi', '#fbf1dc', .5, lapis=.3), mat('emas komidi', '#e0ae45', .3, logam=1), mat('biru komidi', '#2f62d9', .4, lapis=.5)
    silinder(R, .45, (0, 0, .05), m, .08, seg=96); silinder(R - .12, .06, (0, 0, .5), kayu('lantai komidi', '#d9a566', '#b07c46', 1, 'X'), .02, seg=96); [bola(.1, (R * 1.005 * cos(q), R * 1.005 * sin(q), .28), pijar('lampu komidi', '#ffe9a8', 2), seg=14) for q in [2 * pi * i / 44 for i in range(44)]]
    bubut([(0, .5), (1.35, .5), (1.35, 1.2), (1.05, 1.35), (1.05, 4.6), (1.35, 4.8), (1.35, 5.6), (0, 5.6)], k, seg=10, sudut=20); [(kubus((.5, .06, 2.4), (1.03 * cos(q), 1.03 * sin(q), 3.0), (b, m)[i % 2], .05, (0, 0, q + pi / 2)), bola(.13, (1.1 * cos(q), 1.1 * sin(q), 3.0), e)) for i, q in enumerate([2 * pi * (i + .5) / 10 for i in range(10)])]
    n = 20; [bubut([(0, 7.9), (.5, 7.3), (R + .35, 6.15), (R + .35, 6.0), (0, 6.0)], (m, k)[i % 2], a0=2 * pi * i / n, a1=2 * pi * (i + 1) / n, seg=5) for i in range(n)]; [bola(.44, ((R + .33) * cos(q), (R + .33) * sin(q), 5.95), (k, m)[i % 2], (.14, 1, 1), 24, (0, 0, q)) for i, q in enumerate([2 * pi * (i + .5) / (2 * n) for i in range(2 * n)])]; bubut([(R + .2, 5.92), (R + .5, 5.92), (R + .54, 6.0), (R + .54, 6.32), (R + .5, 6.4), (R + .2, 6.4)], b, seg=96); [bola(.09, ((R + .55) * cos(q), (R + .55) * sin(q), 6.16), pijar('lampu komidi', '#ffe9a8', 2), seg=14) for q in [2 * pi * i / 48 for i in range(48)]]; bola(.34, (0, 0, 8.1), e); antara((0, 0, 8.3), (0, 0, 9.0), .04, e)
    A = rad(-90); _di_kuda(4.35, A + rad(19), .75, .82, '#f3b32b', '#7a4a1e', '#2f62d9', dict(baju='#37a06b', celana='#33415c', rambut='#17130f')); _di_kuda(2.35, A - rad(24), .85, .74, '#fffdf8', '#d9a441', '#d9372e', dict(baju='#d2477f', celana='#2f4a7a', rambut='#2a1d18', kuncir=True))
    for r, a, z, s, w, u, p in ((4.35, -72, 1.0, .8, '#8fb7e6', '#fbf7ee', '#f0b429'), (4.35, 74, .8, .8, '#e88f95', '#fbf7ee', '#37a06b'), (4.35, 104, 1.0, .8, '#9fd0a4', '#7a4a1e', '#d9372e'), (4.35, 130, .8, .8, '#c9a3dc', '#fbf7ee', '#f0b429'), (4.35, 178, 1.0, .8, '#e9a05c', '#7a4a1e', '#2f62d9'), (2.35, 66, .9, .72, '#c9ced8', '#5b6472', '#2f62d9'), (2.35, 150, 1.0, .72, '#d9b38c', '#5b3a22', '#37a06b')): _di_kuda(r, A + rad(a), z, s, w, u, p)
    _kios(-10.4, 4.6, .3, s=1.0); _kios(10.6, 5.0, -.3, '#2f62d9', 1.0); _anak(8.6, -1.2, .03, .5, pi - .15, MELAMBAI, baju='#f0b429', celana='#2f4a7a'); [pohon(x, y, 0, s) for x, y, s in ((-15.5, 9, 2.2), (-7.0, 13, 2.3), (6.6, 13.5, 2.4), (15.6, 9.5, 2.2), (0, 16, 2.4))]; _belakang(22)
    _siang((.45, .6, -.75), 3.1); kamera((1.2, -19.5, 5.6), (.35, 0, 3.8), 37); return dict(terang=.12)
def f11kin_korsel():
    """Lantai komidi putar dari atas untuk alat, 236 x 236; 1 m = 22 satuan SVG, jari-jari lantainya 5,2 m."""
    n = 20; R = 11.4; W = [mat('lantai komidi %d' % i, w, .55, lapis=.2, benjol=.05, frek=20) for i, w in enumerate(('#f3dcb4', '#e7c592'))]; [bubut([(0, 0), (R, 0), (R, .3), (0, .3)], W[i % 2], a0=2 * pi * i / n, a1=2 * pi * (i + 1) / n, seg=8) for i in range(n)]
    bubut([(R, -.1), (R + .35, -.1), (R + .35, .42), (R, .42)], mat('tepi komidi', '#d9372e', .4, lapis=.5), seg=128); [bola(.13, ((R + .17) * cos(q), (R + .17) * sin(q), .46), pijar('lampu tepi', '#ffe9a8', 1.2), seg=12) for q in [2 * pi * i / 40 for i in range(40)]]
    silinder(1.25, .9, (0, 0, .1), mat('tiang komidi', '#2f62d9', .4, lapis=.5), .1, seg=48); silinder(.95, .95, (0, 0, .1), mat('krem komidi', '#fbf1dc', .5), .08, seg=48); jala('bintang', [(0, 0, 1.12)] + [((.8 if i % 2 == 0 else .34) * cos(pi / 2 + pi * i / 5), (.8 if i % 2 == 0 else .34) * sin(pi / 2 + pi * i / 5), 1.08) for i in range(10)], [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], mat('emas komidi', '#e0ae45', .35, logam=1), halus=False); return _atas(23.6)
def f11kin_kuda_kuning():
    """Kuda kuning dari atas, 44 x 20, kepalanya di kanan."""
    _kuda(-.12, 0, 0, 1.12, 0, '#f3b32b', '#7a4a1e', '#2f62d9', (3.0, 3.4)); return _atas(4.4)
def f11kin_kuda_putih():
    """Kuda putih dari atas, 44 x 20, kepalanya di kanan."""
    _kuda(-.12, 0, 0, 1.12, 0, '#fffdf8', '#d9a441', '#d9372e', (3.0, 3.4)); return _atas(4.4)

# ---------- pelajaran 15: gir dan rantai ----------
def _gir(x, y, z, r, n, tebal, m, putar=0, lubang=0, tinggi=.5):
    """Gir berbentuk pelat bergigi n, porosnya sejajar sumbu y; lubang: banyak lubang di piringannya."""
    p = 2 * pi / n; h = 2 * pi * r / n * tinggi; profil([(x + q * cos(b), z + q * sin(b)) for i in range(n) for q, b in [(r + d, putar + p * (i + e)) for d, e in ((-h * .55, -.32), (h, -.14), (h, .14), (-h * .55, .32))]], tebal, m, y, 0)
    if lubang: g = mat('lubang gir', '#2b2f38', .8); [cakram(x + r * .62 * cos(a), y - tebal * .5 - .003, z + r * .62 * sin(a), r * .2, .012, g, 0) for a in [putar + 2 * pi * i / lubang for i in range(lubang)]]
def _rantai(p, r1, q, r2, y, n, m, m2, t=.1):
    """Rantai bermata n di sekeliling dua gir berpusat p dan q (x, z)."""
    d = Vector((q[0] - p[0], q[1] - p[1])); L = d.length; a = math.atan2(d.y, d.x); b = math.acos((r1 - r2) / L); T = []
    for i in range(61): c = a + b + (2 * pi - 2 * b) * i / 60; T.append((p[0] + r1 * cos(c), p[1] + r1 * sin(c)))
    for i in range(41): c = a - b + 2 * b * i / 40; T.append((q[0] + r2 * cos(c), q[1] + r2 * sin(c)))
    T.append(T[0]); J = [0]
    for u, v in zip(T, T[1:]): J.append(J[-1] + math.hypot(v[0] - u[0], v[1] - u[1]))
    def di(s):
        s %= J[-1]; i = next(i for i in range(len(J) - 1) if J[i + 1] >= s); f = (s - J[i]) / max(1e-9, J[i + 1] - J[i]); return T[i][0] + (T[i + 1][0] - T[i][0]) * f, T[i][1] + (T[i + 1][1] - T[i][1]) * f
    w = J[-1] / n
    for i in range(n):
        u, v = di(w * i), di(w * (i + 1)); c = math.atan2(v[1] - u[1], v[0] - u[0]); o = .5 if i % 2 else .3; [kubus((w * 1.28, .025, w * .62), ((u[0] + v[0]) / 2, y + e * t * o * 2, (u[1] + v[1]) / 2), m if i % 2 else m2, .012, (0, -c, 0)) for e in (-1, 1)]; antara((u[0], y - t * 1.15, u[1]), (u[0], y + t * 1.15, u[1]), w * .2, m2, seg=10, tumpul=0)
def f11kin_gir_sepeda():
    """Gir depan dan gir belakang sepeda dilihat dekat, dihubungkan rantai; sebuah sepatu menginjak pedalnya."""
    _padang('#9dc978', '#7fb05a'); kubus((120, 9, .1), (0, 1.0, .01), mat('jalan sepeda', '#a9b0bc', .9, benjol=.25, frek=20, ragam=.15, gelap='#969ead'), 0); c, s, d, h = mat('rangka sepeda', '#d9372e', .25, lapis=.9), mat('baja gir', '#c5ccd8', .24, logam=1), mat('baja rantai', '#8f97a6', .3, logam=1), mat('karet sepeda', '#22242b', .75, benjol=.4, frek=12)
    B, P = (-3.5, 4.3), (2.6, 3.95); R = 3.95; pipa([(B[0] + R * cos(2 * pi * i / 96), .25, B[1] + R * sin(2 * pi * i / 96)) for i in range(96)], .3, h, True); pipa([(B[0] + (R - .42) * cos(2 * pi * i / 96), .25, B[1] + (R - .42) * sin(2 * pi * i / 96)) for i in range(96)], .15, s, True); antara((B[0], -.35, B[1]), (B[0], .8, B[1]), .26, d)
    for i in range(32): a = 2 * pi * i / 32; b = a + (.5 if i % 2 else -.5); u = .55 if i % 4 < 2 else -.02; antara((B[0] + .24 * cos(b), .25 + u - .25, B[1] + .24 * sin(b)), (B[0] + (R - .5) * cos(a), .25, B[1] + (R - .5) * sin(a)), .022, s, tumpul=0, seg=8)
    for y in (-.75, 1.1): antara((B[0], y, B[1]), (P[0], y * .55 + .1, P[1]), .15, c); antara((B[0], y, B[1]), (1.05, y * .35 + .15, 8.9), .13, c)
    antara((P[0], .2, P[1]), (.95, .2, 9.6), .24, c); antara((P[0], .2, P[1]), (8.6, .2, 9.2), .28, c); antara((P[0], -.35, P[1]), (P[0], .75, P[1]), .36, c); q = .1309; _gir(P[0], -.62, P[1], 1.6, 48, .1, s, .02, 6); _gir(B[0], -.62, B[1], .5333, 16, .1, s, .1); cakram(P[0], -.72, P[1], .34, .14, d); cakram(B[0], -.72, B[1], .2, .2, d); _rantai(P, 1.6, B, .5333, -.62, 90, s, d)
    k = rad(-38); E = (P[0] + 2.35 * cos(k), P[1] + 2.35 * sin(k)); antara((P[0], -.86, P[1]), (E[0], -.92, E[1]), .16, s); antara((E[0], -.85, E[1]), (E[0], -2.2, E[1]), .09, d); kubus((1.5, 1.05, .26), (E[0], -1.65, E[1]), h, .06)
    with Kumpul() as g: w, p = mat('kain sepatu', '#2f62d9', .7, benjol=.2, frek=30), mat('sol sepatu', '#f7f4ea', .6); bola(.62, (.35, 0, .38), w, (1.55, .72, .62)); bola(.55, (-.55, 0, .5), w, (.95, .78, .85)); kubus((2.35, .86, .22), (.02, 0, .06), p, .1); kapsul((-.62, 0, .8), (-.95, 0, 3.4), .44, mat('kaus kaki', '#fbf7ee', .8, benjol=.3, frek=40), .5); kapsul((-.95, 0, 3.2), (-.7, 0, 5.4), .52, mat('kulit', '#c98d62', .55, sss=.15), .66); [antara((.1 + .22 * i, -.36, .82 - .07 * i), (.1 + .22 * i, .36, .82 - .07 * i), .045, p, seg=10) for i in range(4)]
    induk(g.isi, (E[0] + .1, -1.65, E[1] + .14), (0, -.05, 0)); kx, kz = P[0] - 2.35 * cos(k), P[1] - 2.35 * sin(k); antara((P[0], .8, P[1]), (kx, .9, kz), .16, s); kubus((1.5, 1.05, .26), (kx, 1.7, kz), h, .06)
    [pohon(x, y, 0, z) for x, y, z in ((-13, 14, 3.0), (-3, 18, 3.4), (8, 15, 3.1), (18, 18, 3.4))]; [_semak(x, 8.4, 1.4) for x in (-10, -5.5, 5.0, 11)]; _helai(-16, 16, 5.4, 8, 2400, h=(.15, .4)); _siang((.4, .75, -.7), 3.1); kamera((-.1, -17.5, 5.0), (.35, 0, 4.35), 44, 1.6, (0, -.7, 4)); return dict(terang=.1)

# ---------- pelajaran 16: gasing ----------
def _gasing(x, y, z, s=1, miring=(0, 0, 0), putar=0):
    """Gasing kayu bercat; ujung bawahnya di (x, y, z), tingginya 3,1 satuan sebelum diperbesar."""
    with Kumpul() as g:
        k, b = kayu('gasing kayu', '#c98a4b', '#93592c', 1.4, 'X', .35, .6), mat('besi gasing', '#aab2c0', .25, logam=1); bubut([(0, 0), (.07, .02), (.11, .16), (.13, .32), (0, .32)], b); bubut([(0, .28), (.14, .28), (.3, .5), (.85, .92), (1.32, 1.18), (1.5, 1.38), (1.52, 1.6), (1.42, 1.78), (1.1, 1.92), (.6, 2.0), (.36, 2.1), (.26, 2.3), (.25, 2.8), (.3, 2.95), (.24, 3.06), (0, 3.1)], k, seg=96)
        for r0, r1, z0, z1, w in ((1.44, 1.26, 1.775, 1.865, '#d9372e'), (1.0, .8, 1.953, 1.985, '#f0b429'), (1.02, .8, 1.04, .895, '#2f62d9')): m = mat('cat gasing ' + w, w, .35, lapis=.6); bubut([(r0, z0 - .02), (r0 + .012, z0 + .01), (r1 + .012, z1 + .014), (r1, z1 - .02)], m, seg=96)
        [bola(.12, (1.26 * cos(q), 1.26 * sin(q), 1.875), mat('titik gasing', '#fbf7ee', .4), (1, 1, .3), 16) for q in [putar + 2 * pi * i / 6 for i in range(6)]]
    return induk(g.isi, (x, y, z), miring, s)
JONGKOK_LIHAT = dict(leher=(.55, 1.85), tunduk=.24, siku=((.95, 1.0), (.95, 1.0)), tangan=((1.35, .45), (1.35, .45)), lutut=((1.05, .1), (1.05, .1)), kaki=((.35, -.85), (.35, -.85)))
def f11kin_gasing():
    """Gasing kayu berputar di halaman, dan dua anak jongkok memperhatikannya; tali pelontarnya tergeletak di dekatnya."""
    _padang('#8fc26a', '#6fa54d'); kubus((60, 13, .1), (0, -1.0, .0), mat('halaman tanah', '#d9bf94', .95, benjol=.45, frek=9, ragam=.3, gelap='#c4a678'), .03); _gasing(.1, -1.3, .05, .92, (rad(5), rad(8), .3)); u = mat('garis putar', '#ffffff', .9, alfa=.6)
    for r, z, a, b in ((1.95, 1.75, 200, 262), (1.95, 1.75, 292, 344), (2.2, 1.2, 215, 285)): pipa([(.35 + r * cos(rad(a + (b - a) * i / 16)), -1.35 + r * sin(rad(a + (b - a) * i / 16)), z) for i in range(17)], .03, u, ujung=lambda q: .25 + 1.5 * min(q, 1 - q))
    t = mat('tali gasing', '#f6ecd6', .9, benjol=.6, frek=50); pipa([(-3.0 + 1.0 * cos(.62 * i) * (1 - i / 34) + .05 * i, -3.0 + .62 * sin(.62 * i) * (1 - i / 34), .12 + .012 * (i % 5)) for i in range(26)], .055, t); s = .66
    _anak(-4.3, .5, -1.25 * s, s, -.38, JONGKOK_LIHAT, baju='#2f62d9', celana='#33415c', rambut='#17130f'); _anak(4.5, .7, -1.25 * s, s, pi + .4, JONGKOK_LIHAT, baju='#f0b429', celana='#2f4a7a', rambut='#2a1d18', kuncir=True)
    rumah(-10.6, 12.6, 0, 7, 4.8, 3.3, '#f6e6cd', '#c25d3c'); [pohon(x, y, 0, z) for x, y, z in ((-2.4, 11, 2.0), (5.6, 12, 2.2), (13, 10.4, 2.0))]; [_semak(x, y, r) for x, y, r in ((-7.0, 6.9, .9), (2.0, 7.0, .8), (9.0, 6.8, 1.0))]; _helai(-14, 14, 5.6, 9, 3600, h=(.1, .28)); _belakang(22)
    _siang((.45, .6, -.72), 3.1); kamera((.2, -12.6, 5.3), (.1, .1, 1.45), 38); return dict(terang=.1)
def f11kin_gasing_atas():
    """Gasing dari atas untuk alat, 150 x 150; jari-jarinya 70 satuan SVG."""
    W = [mat('juring gasing %d' % i, w, .4, lapis=.5) for i, w in enumerate(('#f0b429', '#fbf7ee', '#2f62d9', '#fbf7ee', '#d9372e', '#fbf7ee'))]; R = 7.0; bubut([(0, -.5), (6.2, -.5), (6.9, -.1), (R, .3), (6.8, .62), (6.3, .8), (0, .8)], kayu('gasing atas', '#c98a4b', '#93592c', .5, 'X', .4, .4), seg=128)
    [bubut([(2.2, .78), (5.6, .78), (5.6, .86), (2.2, .86)], W[i], a0=2 * pi * i / 6 + .02, a1=2 * pi * (i + 1) / 6 - .02, seg=20) for i in range(6)]; bubut([(0, .8), (1.7, .8), (1.5, 1.1), (1.1, 1.3), (1.05, 2.2), (.8, 2.4), (0, 2.45)], kayu('gasing gagang', '#b9793c', '#83501f', .6, 'X', .4, .5), seg=64); return _atas(15)
