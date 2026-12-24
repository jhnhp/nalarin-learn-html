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
