"""Matematika Kelas 9 bab 4, Peluang dan Pemilihan Sampel. Awalan p9s_ untuk pembuka dan cerita, p9_ untuk benda di alat (1 satuan Blender = 10 satuan SVG)."""
from kit import *
from kit_sma import kaca_jernih
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import cincin, kapsul
from adegan_sampul8 import _padang, _meja, _angka
from adegan_gelombang8 import _cerah, _meja_tua, _terang
from adegan_campuran8 import _acak, _butiran, _uap
from adegan_kesebangunan import lempeng, lingkar
from adegan_bulat7 import _gerobak_es
from adegan_usaha8 import _berdiri, _boneka, _beruang
from adegan_peluang import dadu, _koin

# baju, celana, kulit, rambut, gaya rambut
ANAK = (('#e8452f', '#33456e', '#c98d62', '#2a1d18', 'pendek'), ('#f3c02e', '#4a4f63', '#a86f48', '#17130f', 'kuncir'), ('#2f8fe0', '#6a4a34', '#d9a878', '#2a1d18', 'pendek'), ('#37a06b', '#33415c', '#b97d54', '#17130f', 'pendek'), ('#f58ab4', '#3f5f9e', '#c98d62', '#3a2418', 'kuncir'),
        ('#7a4fc4', '#33415c', '#a5714a', '#17130f', 'pendek'), ('#f0762e', '#26386f', '#d9a878', '#2a1d18', 'kuncir'), ('#2fa59a', '#4a4f63', '#8a5a3a', '#17130f', 'pendek'), ('#fdf6e3', '#8a3f3a', '#c98d62', '#2a1d18', 'pendek'), ('#d9493a', '#33456e', '#b97d54', '#17130f', 'kuncir'),
        ('#5f9fd8', '#33415c', '#a86f48', '#2a1d18', 'pendek'), ('#e0b53a', '#3f5f4e', '#d9a878', '#3a2418', 'pendek'), ('#b04fa0', '#26386f', '#c98d62', '#17130f', 'kuncir'))
def _anak(i, x, y, hadap=0, s=.86, z=0, **w):
    b, c, k, r, g = ANAK[i % len(ANAK)]; return _berdiri(x, y, z, hadap, s, **{**dict(baju=b, celana=c, kulit=k, rambut=r, gaya=g, lengan=.55, langkah=.10 + .04 * (i % 3)), **w})

# ---------- pembuka ----------
def p9s_antre_es():
    """Tiga belas anak antre di gerobak es, dari kanan belakang ke kiri depan. Semuanya terlihat dan bisa dihitung."""
    _padang(); kubus((90, 13, .06), (0, -1.0, .0), mat('halaman', '#dcc7a0', .95, benjol=.4, frek=9, ragam=.35, gelap='#c6ac80', frek2=1.0), .02)
    with Kumpul() as g: _gerobak_es()
    induk(g.isi, (5.0, 2.7, .03), (0, 0, -.12), 1.12); _berdiri(7.55, 2.5, .03, pi - .12, 1.12, baju='#3f8fe0', celana='#33415c', kulit='#b97d54', topi=None, tangan=((7.0, 1.95, 1.62), (7.0, 3.0, 1.62)))
    P = [(2.95 - .66 * i, 2.85 - .34 * i - .016 * i * i) for i in range(13)]
    for i, (x, y) in enumerate(P):
        q = P[i - 1] if i else (3.7, 2.8); h = math.atan2(q[1] - y, q[0] - x); lihat = {2: (P[3][0], P[3][1] - 4, 1.8), 6: (P[6][0] + 2, -14, 3), 9: (P[10][0], P[10][1] - 2, 1.9), 12: (P[12][0] + 5, -12, 3.2)}.get(i); _anak(i, x, y, h, .84 + .035 * ((i * 5) % 4), .03, pandang=lihat)
    rumah(-6.5, 12.5, 0, 8.4, 5, 3.4, '#f7ecd3', '#c25d3c'); rumah(5.6, 14.0, 0, 7.4, 4.6, 3.2, '#d9ebe6', '#5e7f9e'); pg = mat('pagar', '#fdfbf3', .7); [kubus((.16, .08, 1.0), (-15 + .42 * i, 6.6, .5), pg, .02) for i in range(72)]; [kubus((30, .06, .1), (0, 6.66, z), pg, .01) for z in (.35, .75)]
    [pohon(x, y, 0, s) for x, y, s in ((-13.5, 9.5, 2.1), (-.4, 10.5, 1.9), (11.6, 9.4, 2.1))]; [cemara(x, 26, 0, 9) for x in (-21, -11, 1, 13, 22)]
    _cerah((.42, .65, -.65), 3.2); kamera((.2, -14.6, 4.7), (.05, 0, 1.85), 37); return dict(terang=.08)
def _cincin_angka(x, r, l, mulai, m, mt):
    """Satu cincin gembok angka di sumbu x; angka `mulai` menghadap kamera, angka berikutnya di bawahnya."""
    with Kumpul() as g:
        bubut([(r * .6, -l / 2), (r - .03, -l / 2), (r, -l / 2 + .03), (r, l / 2 - .03), (r - .03, l / 2), (r * .6, l / 2)], m, seg=80, rot=(0, pi / 2, 0))
        for i in range(10): a = -2 * pi * i / 10; o = teks(str((mulai + i) % 10), r * .50, (0, 0, 0), mt, tebal=.004); o.rotation_euler = (pi / 2 + a * -1, 0, 0); o.location = (0, -(r + .004) * cos(a), (r + .004) * sin(a))
    return induk(g.isi, (x, 0, 0))
def p9s_gembok():
    """Gembok sepeda dengan tiga cincin angka, terpasang pada roda belakang sepeda yang diparkir."""
    from adegan_tekanan8 import _sepeda_kota
    with Kumpul() as g: _sepeda_kota(0, 0, '#e0452f', 0)
    S = 3.0; induk(g.isi, (-3.2, 1.0, 0), (0, 0, 0), S)
    b, k, t = mat('badan gembok', '#23304a', .3, lapis=.7), mat('kuningan gembok', '#e8b84a', .25, logam=1), mat('angka gembok', '#fffdf5', .5); c = mat('cincin gembok', '#2f3b58', .35, lapis=.5)
    with Kumpul() as g:
        [_cincin_angka(-.66 + .66 * i, .62, .60, a, c, t) for i, a in enumerate((3, 8, 5))]
        for s in (-1, 1): bubut([(0, 0), (.60, 0), (.66, .05), (.66, .62), (.56, .74), (0, .74)], b, (s * 1.02, 0, 0), rot=(0, s * pi / 2, 0), seg=72); bubut([(.665, .16), (.685, .18), (.685, .30), (.665, .32)], k, (s * 1.02, 0, 0), rot=(0, s * pi / 2, 0), seg=72)
    L = (1.55, -1.75, .84); induk(g.isi, L, (0, .05, -.10), 1.25)
    kb = mat('kabel gembok', '#2fa59a', .35, lapis=.6); pipa([(L[0] - 2.1, L[1] + .2, L[2] + .10), (L[0] - 3.1, L[1] + .3, L[2] + .15), (-3.5, -.3, .95), (-4.0, .5, 1.9), (-3.4, 1.7, 2.9), (-1.2, 1.8, 3.5), (1.6, 1.4, 3.3), (4.0, .5, 2.5), (4.9, -.8, 1.35), (L[0] + 3.0, L[1] - .3, L[2] - .15), (L[0] + 2.1, L[1] - .2, L[2] - .10)], .19, kb, sisi=10)
    kubus((90, 30, .3), (0, 6, -.15), mat('lantai parkir', '#d8cdb8', .9, benjol=.25, frek=12, ragam=.25, gelap='#c3b69e', frek2=1.4), .02); kubus((90, .4, 20), (0, 6.2, 9), mat('dinding parkir', '#2f8f8a', .9, benjol=.12, frek=10), 0); kubus((90, .5, 1.0), (0, 6.05, .4), mat('plint parkir', '#f3e7cd', .8), .04)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -9, 11), 1900, 4, '#fff0d8', (0, 0, 2)); lampu((9, -7, 6), 520, 5, '#dbe8ff', (1, 0, 1)); kamera((.6, -13.4, 3.6), (.35, 0, 2.15), 41); return dict(terang=.12)
def _permen_bulat(p, w, r=.5): return bola(r, p, mat('permen ' + w, w, .22, lapis=.9, sss=.08), (1, 1, .96), 40)
def _toples9(x, y, R, h, tutup):
    k = kaca_jernih('toples peluang', '#8fc3d6', .7, .02); tanpa_bayang(wadah(R, h, .06, k, (x, y, 0), dasar=.10, bulat=.22, bibir=.05)); t = kayu('tutup ' + tutup, tutup, campur(tutup, '#000000', .3), .9, 'X', .45, .3); silinder(R + .07, .34, (x, y, h), t, .08, seg=96); bola(.26, (x, y, h + .52), t, (1, 1, .85))
def _isi_toples(x, y, R, r, per, merah, n, w1='#e02d24', w2='#f6c630', putar=.0):
    """n permen berjari-jari r, `per` butir selapis; indeks di `merah` berwarna w1."""
    d = R - .06 - r - .02
    for i in range(n): l = i // per; m = min(per, n - l * per); a = 2 * pi * (i % per) / per + putar + l * pi / per; q = 0 if m == 1 else d; _permen_bulat((x + q * cos(a), y + q * sin(a), .10 + r + l * r * 1.52), w1 if i in merah else w2, r)
def p9s_toples():
    """Dua toples permen di meja. Kiri: 12 butir, 4 merah. Kanan: 7 butir, 3 merah. Sisanya kuning."""
    _toples9(-2.75, 0, 1.55, 3.5, '#c98d52'); _isi_toples(-2.75, 0, 1.55, .56, 4, (3, 6, 7, 11), 12, putar=.35)
    _toples9(2.55, 0, 1.32, 3.0, '#c98d52'); _isi_toples(2.55, 0, 1.32, .56, 3, (2, 5, 6), 7, putar=.5)
    kubus((13, 6.0, .06), (0, -.4, .0), mat('taplak', '#fbf5e6', .9, benjol=.25, frek=40), .02); [kubus((13, .34, .02), (0, y, .036), mat('garis taplak', '#3f8fe0', .9), 0) for y in (-2.6, 1.7)]
    _meja('#c98d5a', '#a26c3e'); kubus((60, .3, 26), (0, 7.5, 9), mat('dinding hijau', '#5aa58c', .95), 0); kamera((-.1, -13.4, 4.2), (0, 0, 1.95), 40); return dict(terang=.1)
PERAHU = ('#e8452f', '#f0762e', '#f3b62e', '#8fbf3a', '#37a06b', '#2fa59a', '#2f8fe0', '#3f5fc4', '#7a4fc4', '#d2509a', '#7a5a44')
def _perahu(w, nomor=None, u=1):
    """Perahu mainan menghadap +y, panjang 1,3; layarnya papan bernomor yang menghadap kamera."""
    m, p, k = mat('lambung ' + w, w, .3, lapis=.7), mat('layar mainan', '#fffaf0', .6), kayu('tiang mainan', '#c98d52', '#8a5a30', 1, 'Z')
    with Kumpul() as g:
        lembar(lambda i, j: ((2 * i - 1) * .34 * (1 - max(0, j * 1.25 - .55) ** 2.0 * 1.9 if j > .44 else 1) * (.80 + .20 * abs(2 * i - 1)), -.62 + 1.3 * j, .30 - .34 * (1 - (2 * i - 1) ** 4) + .10 * max(0, j - .6)), 20, 26, m, tebal=.07); kubus((.50, .95, .05), (0, -.12, .20), k, .02)
        antara((0, .05, .2), (0, .05, 1.62), .035, k); kubus((.84, .035, .92), (0, .0, 1.10), p, .03); kubus((.84, .036, .10), (0, -.002, .69), m, .02)
        if nomor: _angka(str(nomor), .62, (0, -.03, 1.14), '#22304e')
    return induk(g.isi, skala=u)
def p9s_balap_perahu():
    """Sebelas perahu mainan bernomor 2 sampai 12 berjajar di garis mulai, masing-masing di lintasannya. Dua dadu di tepi depan."""
    n, u = 11, 1.22; L = n * u; Y0, Y1 = -1.6, 9.5; k = kayu('bak balap', '#b9793f', '#8a552a', .6, 'X', .4, .35); kubus((L + 1.6, .55, .8), (0, Y0 - .3, .1), k, .08); kubus((L + 1.6, .55, .8), (0, Y1 + .3, .1), k, .08); [kubus((.55, Y1 - Y0, .8), (s * (L / 2 + .53), (Y0 + Y1) / 2, .1), k, .08) for s in (-1, 1)]
    kubus((L + .6, Y1 - Y0, .1), (0, (Y0 + Y1) / 2, .12), mat('air balap', '#3fa9cc', .06, lapis=1, benjol=.35, frek=2.2, jarak=.05, ragam=.25, gelap='#2f8fb5', frek2=.8), 0); r_, p_ = mat('pelampung merah', '#e8452f', .4, lapis=.4), mat('pelampung putih', '#fffaf0', .4, lapis=.4)
    for i in range(1, n):
        x = -L / 2 + i * u
        for w, a in ((r_, 0), (p_, 1)): _butiran([(x, Y0 + .25 + .42 * (2 * j + a), .22, .085) for j in range(13)], w, 'pelampung', 2)
    for j in range(2):
        for i in range(int(L / .305)): kubus((.305, .26, .02), (-L / 2 + .15 + .305 * i, 8.3 + .27 * j, .185), mat('kotak akhir %d' % ((i + j) % 2), ('#22262f', '#fffaf0')[(i + j) % 2], .6), 0)
    for i, w in enumerate(PERAHU): o = _perahu(w, i + 2); o.location = (-L / 2 + (i + .5) * u, -.35, .16); o.scale = (1.12,) * 3
    dadu((-.95, -2.75, .57), 4, .35, 1.05); dadu((.75, -2.95, .57), 1, -.3, 1.05, '#f7f4ec', '#22252d')
    kubus((60, 50, .3), (0, 8, -.45), mat('meja balap', '#f0dcb4', .85, benjol=.1, frek=8), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .65); lampu((-8, -8, 12), 2300, 4, '#fff0d8', (0, 2, 0)); lampu((9, -5, 8), 500, 5, '#dbe8ff', (0, 1, 0)); kamera((0, -11.6, 7.0), (0, .95, .1), 33); return dict(terang=.1)
def _salin(isi, pos, rot=(0, 0, 0), skala=1):
    """Salinan sekelompok benda (jalanya dipakai bersama), ditaruh di letak baru."""
    M = {o: o.copy() for o in isi}
    for o, c in M.items(): kol.objects.link(c); c.parent = M.get(o.parent)
    return induk(list(M.values()), pos, rot, skala)
def _umbul(x0, x1, y, z, n, turun=.35, w=('#e02d24', '#fffaf0')):
    """Untaian bendera segitiga dua warna yang melengkung di antara dua titik."""
    P = [(x0 + (x1 - x0) * i / 40, y, z - turun * (1 - (2 * i / 40 - 1) ** 2)) for i in range(41)]; pipa(P, .025, mat('tali umbul', '#8a6a4a', .8), sisi=3); d = (x1 - x0) / n; m = [mat('umbul ' + q, q, .8) for q in w]
    for i in range(n): t = (i + .5) / n; x = x0 + (x1 - x0) * t; h = z - turun * (1 - (2 * t - 1) ** 2); jala('umbul', [(x - d * .40, y, h - .02), (x + d * .40, y, h - .02), (x, y - .03, h - d * .95)], [(0, 1, 2)], m[i % 2], halus=False)
def p9s_papan_kupon():
    """Papan 100 kupon bernomor di perlombaan 17 Agustus; anak menunjuk papannya, hadiahnya berjajar di meja."""
    k = kayu('tiang papan', '#b9793f', '#83522b', .8, 'Z', .5, .25); u, v = .70, .585; W, H = 10 * u + .5, 10 * v + .5; zc = 4.05; X0 = -1.0
    kubus((W + .3, .16, H + .3), (X0, .12, zc), k, .06); kubus((W, .1, H), (X0, .0, zc), mat('papan hijau', '#2f6f5f', .9), .02); [antara((X0 + s * (W / 2 - .3), .3, 0), (X0 + s * (W / 2 - .3), .3, zc), .13, k) for s in (-1, 1)]
    K = [mat('kupon ' + w, w, .85) for w in ('#fff3cf', '#ffe2d6', '#dff1fb', '#e6f5d6')]; t = mat('angka kupon', '#22304e', .7); r = _acak(4); pk = mat('paku kupon', '#e02d24', .3, lapis=.5)
    for i in range(100):
        x, z = X0 + (i % 10 - 4.5) * u, zc + (4.5 - i // 10) * v; a = r.uniform(-.045, .045); kubus((u - .09, .03, v - .10), (x, -.075, z), K[(i * 7 + i // 10) % 4], .012, (0, a, 0)); o = teks(str(i + 1), .29, (x, -.094, z - .02), t, tebal=.001); o.rotation_euler = (pi / 2, a, 0); bola(.032, (x, -.10, z + v * .37), pk, seg=12)
    kubus((W + .3, .2, .82), (X0, .05, zc + H / 2 + .55), mat('kepala papan', '#e02d24', .6), .08); _angka('PERLOMBAAN 17 AGUSTUS', .42, (X0, -.06, zc + H / 2 + .55), '#fffaf0')
    # meja hadiah
    kubus((3.9, 1.5, .12), (5.5, .1, 1.55), mat('taplak hadiah', '#fffaf0', .85), .04); kubus((3.8, 1.4, 1.5), (5.5, .1, .78), mat('kain meja', '#e02d24', .85, benjol=.1, frek=20), .04)
    for x, y, w, h, d, p in ((4.35, .3, 1.0, .8, '#3f8fe0', '#f6c630'), (5.35, .45, .8, 1.15, '#37a06b', '#fffaf0'), (6.55, .3, 1.2, .62, '#7a4fc4', '#f6c630'), (6.45, .35, .75, .55, '#f0762e', '#fffaf0')):
        z = 1.61 + (.62 if d == '#f0762e' else 0); kubus((w, .8, h), (x, y, z + h / 2), mat('kado ' + d, d, .5, lapis=.2), .04); kubus((.12, .82, h + .01), (x, y, z + h / 2), mat('pita ' + p, p, .4), .01); [bola(.13, (x + s * .13, y - .1, z + h + .06), mat('pita ' + p, p, .4), (1.2, .6, .6), 16) for s in (-1, 1)]
    # anak dan panitia
    _berdiri(-6.6, -.75, 0, .25, 1.28, baju='#f3c02e', celana='#33456e', kulit='#c98d62', gaya='kuncir', lengan=.5, pandang=(-3.6, 0, 4.2), tangan=((-5.35, -.85, 2.95), None)); _berdiri(3.45, -1.05, 0, pi - .3, 1.32, baju='#2f8fe0', celana='#4a4f63', kulit='#a86f48', rambut='#17130f', lengan=.5, pandang=(1.0, 0, 5.2), langkah=.14); _berdiri(8.1, .1, 0, pi + .15, 1.55, baju='#fdf6e3', celana='#33415c', kulit='#b97d54', gaya='sanggul', pandang=(3, -2.2, 2.6))
    _umbul(-12, 12, 1.2, 8.35, 34, .5); _umbul(-13, 13, 5.0, 8.6, 30, .8); kubus((90, 14, .06), (0, 2, .0), mat('lapangan', '#dcc7a0', .95, benjol=.4, frek=9, ragam=.35, gelap='#c6ac80', frek2=1.0), .02); _padang(); [pohon(x, y, 0, s) for x, y, s in ((-12, 13, 2.6), (-3.5, 16, 2.4), (6, 14, 2.5), (14, 12, 2.6))]; [cemara(x, 28, 0, 10) for x in (-20, -9, 2, 12, 22)]
    _cerah((.42, .65, -.65), 3.0); kamera((.45, -18.2, 4.5), (.45, 0, 4.35), 39); return dict(terang=.08)
def _kaus9(w, u=1):
    """Kaus kaki rebah: tumit dan ujungnya sedikit lebih gelap atau terang, panjangnya 2,4."""
    m = mat('rajut ' + w, w, .95, benjol=.45, frek=46, jarak=.008); e = mat('ujung ' + w, campur(w, '#7a7f8c', .32), .95, benjol=.4, frek=46, jarak=.008)
    with Kumpul() as g:
        T = [(1.45, 0, .16), (1.0, .02, .2), (.40, 0, .2), (-.12, .12, .2), (-.35, .6, .2), (-.40, 1.25, .2), (-.40, 1.85, .2)]; o = pipa(T, .42, m, sisi=10, ujung=lambda q: .84 if q < .1 else 1); o.scale = (1, 1, .5); o = bola(.44, (1.36, .01, .10), e, (.80, .98, .52), 32); o = bola(.47, (-.20, .05, .10), e, (.86, .90, .52), 32); o = pipa([(-.40, 1.52, .2), (-.40, 1.95, .2)], .455, m, jenis='POLY', sisi=10); o.scale = (1, 1, .52)
    return g.isi
def p9s_laci():
    """Laci terbuka di kamar yang lampunya padam: 4 kaus kaki hitam dan 4 putih tercampur. Anak merogoh laci tanpa melihat."""
    from adegan_cerna8 import _boneka as _boneka3
    from adegan_cerna8 import _lokal, _putar_ke
    k, k2, d = kayu('lemari laci', '#c98d5a', '#8f5a32', .6, 'X', .45, .3), kayu('muka laci', '#d99e68', '#a06a3c', .6, 'X', .42, .35), mat('dalam laci', '#efe2c8', .9); W, D = 7.6, 3.5
    # badan lemari di belakang dan laci yang ditarik ke depan
    kubus((W + .7, 2.6, 6.0), (0, 2.35, -.45), k, .08); kubus((W + 1.0, 2.9, .28), (0, 2.3, 2.62), k, .08); kubus((W + .1, .1, 1.55), (0, 1.06, 1.62), mat('lubang laci', '#3a2416', .9), .02)
    y0 = -2.55; kubus((W, D, .12), (0, y0 + D / 2 - .1, .95), d, .01); [kubus((.16, D, 1.25), (s * (W / 2 - .08), y0 + D / 2 - .1, 1.52), k, .03) for s in (-1, 1)]; kubus((W + .3, .2, 1.6), (0, y0 - .12, 1.55), k2, .06); [bola(.2, (x, y0 - .36, 1.55), mat('kenop', '#e0b34a', .25, logam=1), seg=28) for x in (-1.9, 1.9)]
    for z in (-.25, -2.05): kubus((W + .2, .14, 1.62), (0, 1.02, z), k2, .05); [bola(.2, (x, .84, z), mat('kenop', '#e0b34a', .25, logam=1), seg=28) for x in (-1.9, 1.9)]
    H, P = _kaus9('#262a35'), None
    for i, (x, y, a) in enumerate(((-2.65, -.30, -.35), (2.55, -.20, 2.75), (-1.30, -1.62, .35), (1.05, -1.30, 1.25))): (induk(H, (x, y, 1.05), (0, 0, a), .80) if i == 0 else _salin(H_, (x, y, 1.05 + .16 * (i % 2)), (0, 0, a), .80)); H_ = H if i == 0 else H_
    B = _kaus9('#fbf8f0')
    for i, (x, y, a) in enumerate(((-2.42, -1.30, 1.75), (-.70, -.25, .15), (1.00, -.10, -.55), (2.55, -1.65, .5))): (induk(B, (x, y, 1.10), (0, 0, a), .80) if i == 0 else _salin(B, (x, y, 1.12 + .16 * (i % 2)), (0, 0, a), .80))
    # anak di kiri, memejam dan merogoh laci
    B, tB, sB = (-5.35, -1.75, .10), 1.62, 1.62; _boneka3(B, tB, sB, leher=(.04, -.40, 1.66), tangan=(((-.62, -.30, .10), (.1, -.3, -1), (1, 0, 0), .3), (tuple(_lokal((-3.0, -1.02, 1.62), B, tB, sB)), _putar_ke((.75, .1, -.75), tB), _putar_ke((-.6, 0, -.7), tB), .1)), kutub=((-.7, .75, -.45), (.75, .1, .75)), baju='#3f8fe0', celana='#4a4f63', kulit='#c98d62', mata='pejam', raut='senyum', kepala=(.10, .12, 0))
    # atas lemari: jam beker, lampu padam
    silinder(.55, .34, (2.6, 1.62, 3.36), mat('jam beker', '#e8452f', .3, lapis=.6), .06, (pi / 2, 0, 0)); silinder(.46, .02, (2.6, 1.42, 3.36), mat('muka jam', '#fffaf0', .6), .004, (pi / 2, 0, 0)); [antara((2.6, 1.38, 3.36), (2.6 + a, 1.38, 3.36 + b), .025, mat('jarum jam', '#22262f', .5)) for a, b in ((.0, -.26), (.0, .36))]; [bola(.17, (2.6 + s * .32, 1.62, 3.98), mat('jam beker', '#e8452f', .3, lapis=.6), seg=24) for s in (-1, 1)]
    bubut([(0, 0), (.55, 0), (.55, .08), (.12, .16), (.08, .3), (.08, 1.25), (0, 1.25)], mat('kaki lampu', '#f0e2c4', .4, lapis=.4), (-2.5, 2.2, 2.76)); bubut([(.95, 0), (.55, 1.05), (.52, 1.05), (.92, 0)], mat('kap lampu', '#e9d3a6', .9), (-2.5, 2.2, 3.75))
    kubus((60, .3, 26), (0, 4.0, 6), mat('dinding malam', '#4f6f9f', .95), 0); kubus((60, 40, .2), (0, -4, -3.5), kayu('lantai kamar', '#a97f55', '#7a5634', .4, 'X', .5, .2), 0)
    langit([(-1, '#2f3b5c'), (0, '#7f97c4'), (1, '#a9c0e6')], .55); lampu((7, -8, 11), 1500, 3.5, '#cfe0ff', (0, 0, 1)); lampu((-9, -7, 6), 380, 4, '#ffd9a8', (-2, 0, 1)); kamera((-.95, -9.8, 11.3), (-1.2, -.68, 1.05), 40.5); return dict(terang=.22)
def _gelas_kertas(pos=(0, 0, 0), rot=(0, 0, 0), u=1, w='#fffaf0', p='#e8452f'):
    """Gelas kertas tinggi 1,5; jari-jari alas 0,46 dan mulut 0,68. Titik nolnya di tengah tinggi gelas."""
    m, s, d = mat('kertas gelas ' + w, w, .75), mat('pita gelas ' + p, p, .7), mat('dalam gelas', '#f3e9d4', .85); r = lambda z: .46 + .22 * (z + .75) / 1.5
    with Kumpul() as g:
        bubut([(0, -.70), (.44, -.70), (.44, -.75), (.46, -.75), (r(.72), .72), (r(.72) + .035, .735), (r(.72) + .035, .775), (r(.72) - .02, .78), (r(.72) - .03, .72), (.435, -.66), (0, -.66)], m, seg=96, sudut=30); bubut([(r(-.25) + .004, -.25), (r(.22) + .004, .22), (r(.22) - .01, .22), (r(-.25) - .01, -.25), (r(-.25) + .004, -.25)], s, seg=96)
        bubut([(r(.70) - .035, .70), (.425, -.655)], d, seg=96, tutup=False)
    return induk(g.isi, pos, rot, u)
def p9s_gelas_kertas():
    """Gelas kertas yang baru dilempar masih berputar di udara. Di meja ada tiga contoh cara gelas berhenti: tegak, terbalik, dan rebah."""
    U = 1.55; a = math.atan2(.22, 1.5); _gelas_kertas((-4.6, .5, .78 * U), (0, 0, 0), U); _gelas_kertas((4.7, .6, .78 * U), (pi, 0, .4), U); _gelas_kertas((1.15, -1.35, .605 * U), (pi / 2 - a, 0, .95), U); _gelas_kertas((-.95, .1, 3.75), (.95, .75, .3), U)
    # garis gerak lemparan
    m = mat('jejak lempar', '#ffffff', .6, alfa=.8, pijar=.4); [bola(.055 + .012 * i, (-3.15 + .46 * i - .02 * i * i, .3, 1.35 + .66 * i - .055 * i * i), m, seg=16) for i in range(4)]
    kubus((3.1, 2.3, .12), (-2.35, -2.35, .06), mat('buku catatan', '#2f8f8a', .6), .04); kubus((2.95, 2.15, .05), (-2.35, -2.37, .14), mat('halaman buku', '#fffdf6', .9), .02); [kubus((2.6, .02, .004), (-2.35, -3.15 + .3 * i, .168), mat('garis buku', '#a9c4dd', .9), 0) for i in range(6)]
    with Kumpul() as g: antara((0, 0, 0), (1.9, 0, 0), .09, mat('pensil', '#f3b62e', .4, lapis=.3), seg=6); antara((1.9, 0, 0), (2.2, 0, 0), .09, mat('kayu pensil', '#e9c79a', .8), .02, seg=16); antara((-.22, 0, 0), (0, 0, 0), .095, mat('penghapus', '#e58aa0', .8), seg=16)
    induk(g.isi, (-2.9, -2.55, .27), (0, 0, .35)); _meja('#d9a06a', '#b0763f'); kubus((60, .3, 26), (0, 7.5, 9), mat('dinding biru', '#4f8fc4', .95), 0); kamera((-.1, -14.2, 5.4), (0, 0, 2.2), 39); return dict(terang=.1)
def _roda_hadiah(z, r, W, tilt=.0):
    """Roda putar berjari-jari r: tiap warna di W satu juring; juring pertama di atas dan berbintang."""
    n = len(W)
    with Kumpul() as g:
        for i, w in enumerate(W):
            a = pi / 2 + 2 * pi * i / n; lempeng([(0, 0)] + [(r * cos(a - pi / n + 2 * pi / n * k / 10), r * sin(a - pi / n + 2 * pi / n * k / 10)) for k in range(11)], .16, mat('juring ' + w, w, .4, lapis=.5), tumpul=.01); b = a + pi / n; bola(.09, (r * .97 * cos(b), r * .97 * sin(b), .12), mat('paku roda', '#e9d9a8', .2, logam=1), seg=20)
        q = r * .66; lempeng([((.42 if k % 2 == 0 else .18) * cos(pi / 2 + pi * k / 5), q + (.42 if k % 2 == 0 else .18) * sin(pi / 2 + pi * k / 5)) for k in range(10)], .05, mat('bintang', '#fffdf5', .4, lapis=.4), (0, 0, .10), tumpul=.01)
        bubut([(r, -.1), (r + .22, -.1), (r + .26, 0), (r + .22, .14), (r, .14)], mat('pelek roda', '#c98d52', .4, lapis=.4)); bubut([(0, .08), (.34, .08), (.3, .22), (0, .28)], mat('poros roda', '#e0b34a', .22, logam=1))
    return g.isi
def p9s_stan_bazar():
    """Stan bazar: roda putar delapan bagian dengan satu juring berbintang, dan rak berisi 20 boneka beruang untuk hadiahnya."""
    W = ('#f6b521', '#2f8fe0', '#bfe0f5', '#2f8fe0', '#bfe0f5', '#2f8fe0', '#bfe0f5', '#5fb0ea'); z, r = 3.35, 2.15; X = -3.9
    induk(_roda_hadiah(z, r, W), (X, -.35, z), (pi / 2, .66, 0)); jala('penunjuk', [(X - .24, -.62, z + r + .66), (X + .24, -.62, z + r + .66), (X, -.62, z + r - .10), (X - .24, -.46, z + r + .66), (X + .24, -.46, z + r + .66), (X, -.46, z + r - .10)], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], mat('penunjuk roda', '#d9281e', .4), halus=False)
    k = kayu('tiang stan', '#b97b45', '#83522b', 1, 'Z', .5, .2); [antara((X + s * 1.6, .35, 0), (X + s * .15, .05, z + .1), .13, k) for s in (1, -1)]; kubus((4.2, 1.2, .2), (X, .2, .1), k, .05)
    # rak boneka: 4 papan x 5
    kr = kayu('rak hadiah', '#d9a06a', '#a8713e', .7, 'X', .5, .25); xr, wr = 2.55, 6.5; [kubus((wr, 1.3, .13), (xr, 1.7, .55 + 1.42 * j), kr, .03) for j in range(5)]; [kubus((.16, 1.3, 5.9), (xr + s * wr / 2, 1.7, 3.0), kr, .03) for s in (-1, 1)]; kubus((wr, .1, 5.9), (xr, 2.35, 3.0), mat('punggung rak', '#f3e3c3', .9), 0)
    B = [_beruang(w) for w in ('#b57b45',)][0]; [(_salin(B, (xr + (i - 2) * 1.24, 1.62, .62 + 1.42 * j), (0, 0, .0), .245)) for j in range(4) for i in range(5)]; induk(B, (0, 60, -20), skala=.01)
    # meja layan, atap, tokoh
    kubus((3.2, 1.0, 1.35), (8.6, .2, .68), mat('meja layan', '#e8452f', .6), .06); kubus((3.5, 1.25, .12), (8.6, .2, 1.41), kr, .04); _berdiri(8.9, 1.25, 0, -pi / 2 - .3, 1.45, baju='#fdf6e3', celana='#33415c', kulit='#a86f48', rambut='#17130f', topi=None)
    _anak(1, X - 2.9, -1.35, .35, 1.12, pandang=(X, -.4, 3.6), tangan=((X - 1.95, -.85, 2.55), None)); _anak(3, X + 3.05, -1.55, pi - .5, 1.05, pandang=(X, -.4, 3.9)); _anak(6, 6.35, -1.55, 2.2, 1.1, pandang=(3, 1.7, 3.4)); _anak(9, 7.55, -1.75, 2.4, 1.02, pandang=(3, 1.7, 3.0))
    for i in range(22): kubus((1.02, 3.6, .08), (-10.22 + 1.02 * i, .9, 6.95 - .0 * i), mat('atap stan %d' % (i % 2), ('#e8452f', '#fffaf0')[i % 2], .8), .02, (.28, 0, 0)); jala('rumbai', [(-10.73 + 1.02 * i, -.86, 6.47), (-9.71 + 1.02 * i, -.86, 6.47), (-9.77 + 1.02 * i, -.90, 6.12), (-10.22 + 1.02 * i, -.90, 5.95), (-10.67 + 1.02 * i, -.90, 6.12)], [(0, 1, 2, 3, 4)], mat('atap stan %d' % (i % 2), ('#e8452f', '#fffaf0')[i % 2], .8), halus=False)
    kubus((60, .2, 9), (0, 3.2, 4), mat('kain belakang', '#2f6f8f', .9, benjol=.1, frek=8), 0); kubus((60, 40, .2), (0, 4, -.1), mat('lantai bazar', '#dcc7a0', .9, benjol=.3, frek=9, ragam=.3, gelap='#c6ac80', frek2=1.1), 0)
    for i in range(18): bola(.11, (-9.5 + 1.1 * i, -.95, 5.75 - .10 * cos(i * 2.1)), mat('lampu stan', '#ffe9a8', .3, pijar=4), seg=16)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#cfe3fa')], .7); lampu((-7, -10, 9), 2300, 4, '#fff0d8', (0, 0, 3)); lampu((9, -9, 7), 900, 5, '#ffe9d0', (3, 1, 3)); kamera((.45, -17.9, 3.9), (.45, 0, 3.35), 38); return dict(terang=.1)
def _dapur9():
    """Meja dapur yang tepi belakangnya di y = 2, dan dinding berubin jauh di belakangnya."""
    kubus((60, 6.4, .5), (0, -1.2, -.25), kayu('meja dapur9', '#b98a5c', '#80573a', .5, 'X', .35, .4), .1); kubus((60, .3, 30), (0, 7.2, 10), mat('nat dapur9', '#dfe7ea', .8), 0); m = [mat(f'ubin dapur9 {i}', w, .2, lapis=.7) for i, w in enumerate(('#bfe0d8', '#cfe9e2', '#b3d9d0', '#d8eee8'))]; a = _acak(9)
    for i in range(-10, 11):
        for j in range(8): kubus((2.02, .16, 2.02), (2.14 * i, 6.98, -1.0 + 2.14 * j), a.choice(m), .06)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-9, -8, 13), 1700, 4.5, '#fff0d8', (0, 0, 2)); lampu((10, -7, 8), 480, 5, '#dbe8ff', (0, 0, 2))
def p9s_panci_sop():
    """Dapur: panci besar dan panci kecil berisi sop yang sama. Juru masak mengaduk panci besar sambil mencicipi sesendok."""
    from adegan_f11_termodinamika import _panci
    from adegan_cerna8 import _boneka as _boneka3
    K = '#e2a045'; _dapur9(); _panci(-4.55, .2, 0, 3.3, 2.7, '#e0452f', K, 2); _panci(5.7, -.2, 0, 1.4, 1.45, '#2f8fe0', K, 5); [_uap(x, .3, z, 2.6, 3.4, .5, i) for i, (x, z) in enumerate(((-5.6, 2.4), (-3.9, 2.4), (5.7, 1.2)))]
    s, X, Y = 1.9, .75, 2.75; L = lambda x, y, z: ((x - X) / s, (y - Y) / s, z / s); b = mat('sendok sop', '#d3d8e0', .2, logam=1)
    _boneka3((X, Y, .1), 0, s, tangan=((L(-1.35, .95, 3.35), (-.6, -.35, -.3), (0, -.3, -1), .85), (L(2.55, 1.05, 3.75), (-.7, .1, .35), (0, .4, .9), .85)), baju='#f3b62e', rompi='#fdf6e3', celana='#fdf6e3', kulit='#c98d62', gaya='jilbab', kerudung='#2fa59a', mata='pejam', raut='senyum', lengan='panjang', kepala=(-.05, .05, .06))
    antara((-1.05, 1.05, 3.62), (-3.35, .1, 2.35), .085, b); bubut([(0, -.30), (.34, -.22), (.52, .0), (.48, .0), (.31, -.17), (0, -.24)], b, (-3.62, .0, 2.32), rot=(0, .25, 0)); antara((2.75, .98, 3.72), (1.5, 1.05, 4.02), .06, b); bola(.24, (1.28, 1.08, 4.05), b, (1.35, .9, .42), 28); bola(.19, (1.28, 1.07, 4.10), mat('sesendok sop', K, .15, lapis=1), (1.25, .85, .35), 24)
    for x, y, r in ((2.35, -2.1, .3), (3.0, -2.35, -.2)): antara((x, y, .16), (x + 1.5 * cos(r), y + 1.5 * sin(r), .12), .17, mat('wortel meja', '#f07f1e', .5, benjol=.2, frek=14), .05); [antara((x, y, .16), (x - .45 * cos(r + q), y - .45 * sin(r + q), .3), .03, mat('daun wortel', '#4f9a3a', .7)) for q in (-.35, 0, .35)]
    for x, y in ((3.4, -1.0), (2.55, -.75)): bola(.36, (x, y, .32), mat('tomat meja', '#e0382a', .25, lapis=.7), (1, 1, .86), 32); bola(.09, (x, y, .63), mat('daun wortel', '#4f9a3a', .7), (1.5, 1.5, .4), 12)
    kamera((.35, -15.6, 6.4), (.35, .4, 2.55), 34); return dict(terang=.06)
def _ikan_atas(w='#d9b56a', tanda=None):
    """Ikan dari atas, panjang 2, kepalanya di x positif; tanda = warna manik di pangkal sirip punggung."""
    b, s = mat('sisik ' + w, w, .4, lapis=.6, benjol=.35, frek=26, jarak=.012, ragam=.25, gelap=campur(w, '#4a3a20', .5), frek2=2), mat('sirip ' + w, campur(w, '#fff0d0', .3), .5, lapis=.3)
    with Kumpul() as g:
        P = [(1.0, 0), (.86, .15), (.55, .27), (.1, .30), (-.35, .20), (-.68, .09)]; lembar(lambda i, j: ((t := 1.0 - 1.72 * i), (r := .30 * max(0, sin(pi * min(1, .06 + i * .90))) ** .62) * cos(2 * pi * j), r * .72 * sin(2 * pi * j) + .0), 40, 28, b); lembar(lambda i, j: (-.62 - .52 * i, (j - .5) * (.12 + .62 * i ** .8), .02 + .03 * sin(9 * j)), 10, 10, s, tebal=.02)
        for q in (-1, 1): lembar(lambda i, j, q=q: (.42 - .30 * i - .22 * j, q * (.24 + .34 * i), .0 - .05 * i), 8, 6, s, tebal=.015); bola(.045, (.80, q * .125, .10), mat('mata ikan', '#15161b', .1, lapis=1), seg=16)
        lembar(lambda i, j: (.30 - .85 * i, (j - .5) * .03, .18 + .13 * sin(pi * min(1, i * 1.1)) ** .6 * j), 14, 4, s, tebal=.012)
        if tanda: bola(.105, (.34, 0, .30), mat('tanda ikan', tanda, .35, lapis=.6, pijar=.25), seg=20)
    return g.isi
def p9s_kolam_ikan():
    """Kolam ikan di desa yang airnya keruh: hanya beberapa ikan di dekat permukaan yang kelihatan. Petambak mengangkat seekor ikan dengan serok; dua ikan memakai manik tanda merah."""
    T = lambda a, k=1: (-.9 + 6.9 * k * cos(a) * (1 + .05 * sin(3 * a)), 1.9 + 3.7 * k * sin(a) * (1 + .06 * cos(2 * a + 1)))
    lempeng([(-90, -40), (90, -40), (90, 160), (-90, 160)], .3, mat('padang kolam', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), (0, 0, -.15), lubang=([T(-2 * pi * i / 90, 1.04) for i in range(90)],), tumpul=.01); lembar(lambda i, j: (*T(2 * pi * i, 1.0 + .10 * j), -.55 + 1.35 * j ** .6 - .85 * j ** 3), 160, 10, mat('tepi kolam', '#a9855a', .95, benjol=.8, frek=6, jarak=.06, ragam=.4, gelap='#86663f'))
    air = mat('air kolam keruh', '#8f9f6c', .10, lapis=.8, benjol=.22, frek=1.6, jarak=.05, ragam=.35, gelap='#75875a', frek2=.5, alfa=.90); lempeng([T(2 * pi * i / 90, 1.03) for i in range(90)], .03, air, (0, 0, -.16), tumpul=.002); lempeng([T(2 * pi * i / 90, 1.03) for i in range(90)], .02, mat('dasar keruh', '#6b7a4c', 1), (0, 0, -.62), tumpul=.002)
    for x, y, a, w, t, z in ((-5.6, 1.6, .4, '#e0b95e', None, -.40), (-4.0, 3.4, 2.6, '#d9d2bf', None, -.42), (-3.6, .4, -.5, '#e59a4a', '#e8241c', -.20), (-1.6, 2.2, 1.1, '#d9d2bf', None, -.40), (-1.2, -.5, 2.9, '#e0b95e', None, -.24), (.4, 3.9, -.7, '#e59a4a', None, -.42), (1.7, .4, .2, '#d9d2bf', '#e8241c', -.20), (3.0, 3.0, 2.2, '#e0b95e', None, -.42), (-5.0, 4.2, -1.0, '#e59a4a', None, -.42)): induk(_ikan_atas(w, t), (x, y, z), (0, 0, a), 1.0)
    # petambak, serok, ember
    gx, gy, gz = 2.35, -.35, 1.75; p, q = (6.7, -.05, 2.62), (3.05, -.30, 1.78); _berdiri(6.45, .25, .0, pi + .12, 1.55, baju='#e8452f', celana='#4a4f63', kulit='#a5714a', rambut='#17130f', topi='caping', tangan=((5.65, -.10, 2.36), (6.45, -.12, 2.55)), pandang=(gx, gy, 1.4), langkah=.55); antara(p, q, .065, kayu('gagang serok', '#c98d52', '#8a5a30', 1, 'X')); cincin_ = [(gx + .74 * cos(a), gy + .74 * sin(a), gz + .02 * cos(a)) for a in [2 * pi * i / 40 for i in range(40)]]; pipa(cincin_, .05, mat('bingkai serok', '#8a93a3', .3, logam=1), True)
    jr = mat('jala serok', '#f3f6f8', .8, alfa=.9); [pipa([(gx + .74 * (1 - t ** 2.2) * cos(a), gy + .74 * (1 - t ** 2.2) * sin(a), gz - 1.05 * t) for t in [j / 8 for j in range(9)]], .012, jr, sisi=2) for a in [2 * pi * i / 20 for i in range(20)]]; [pipa([(gx + .74 * (1 - t ** 2.2) * cos(a), gy + .74 * (1 - t ** 2.2) * sin(a), gz - 1.05 * t) for a in [2 * pi * i / 30 for i in range(30)]], .012, jr, True, sisi=2) for t in (.18, .36, .54, .70, .84)]; induk(_ikan_atas('#e0b95e'), (gx, gy, gz - .55), (0, -.35, .5), .62)
    bubut([(0, 0), (.62, 0), (.80, 1.25), (.86, 1.25), (.86, 1.33), (.76, 1.33), (.58, .08), (0, .08)], mat('ember ikan', '#2f8fe0', .35, lapis=.5), (5.0, -2.15, 0)); silinder(.74, .04, (5.0, -2.15, 1.0), mat('air ember', '#9fd3e6', .05, lapis=1), .005); induk(_ikan_atas('#e59a4a', '#e8241c'), (5.0, -2.2, 1.06), (0, 0, 2.6), .60)
    rumah(-7.5, 13.5, 0, 7.0, 4.6, 3.2, '#f7ecd3', '#c25d3c'); [pohon(x, y, 0, s) for x, y, s in ((-13.5, 10.5, 2.2), (.5, 13, 2.1), (8.5, 11.5, 2.4), (14.5, 14, 2.5))]; [cemara(x, 28, 0, 10) for x in (-22, -12, 0, 11, 21)]; rumput(-11, 11, -6.2, -2.4, 9000, mat('helai kolam', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.08, .20), 0, .018)
    for x, y, s in ((-7.7, -1.5, .5), (-7.1, -2.0, .36), (3.4, -2.6, .34), (7.4, 4.6, .55)): bola(s, (x, y, s * .4), mat('batu tepi kolam', '#a7a29a', .9, benjol=.7, frek=5, jarak=.05, ragam=.4, gelap='#7d786f'), (1.2, 1, .7), 32, goyang=.25)
    _cerah((.42, .65, -.65), 3.1); kamera((1.0, -12.9, 6.4), (.85, 1.0, 1.15), 33); return dict(terang=.08)

# ---------- cerita: tiga cara melempar koin (1200 x 800) ----------
def _koin_kuno(pos, rot, r=.30, w='#d9a93f'):
    with Kumpul() as g: m = mat('koin kuno ' + w, w, .25, logam=1); silinder(r, .06, (0, 0, -.03), m, .015, seg=64); bubut([(r * .82, 0), (r * .92, 0), (r * .92, .02), (r * .82, .02)], m, (0, 0, .03), seg=64); bola(r * .45, (0, 0, .03), m, (.8, 1, .14), 24)
    return induk(g.isi, pos, rot)
def _turus(pos, rot, u, baris, m, b=3, w='#fdf8ea', lis=None):
    """Selembar catatan berisi turus: kelompok lima garis, empat tegak dan satu miring."""
    r = _acak(b)
    with Kumpul() as g:
        kubus((u[0], u[1], .03), (0, 0, .015), mat('lembar turus ' + w, w, .9), .008); n = int(u[0] * .86 / .36)
        for j in range(baris):
            y = u[1] * (.5 - (j + .75) / (baris + .5)); lis and kubus((u[0] * .9, .01, .004), (0, y - .13, .033), lis, 0)
            for i in range(n):
                x = -u[0] * .43 + .36 * i + .06
                if j == baris - 1 and i > n * .55: break
                [kubus((.018, .17, .006), (x + .055 * k + r.uniform(-.006, .006), y, .034), m, 0) for k in range(4)]; kubus((.018, .26, .006), (x + .082, y, .036), m, 0, (0, 0, -.95))
    return induk(g.isi, pos, (0, 0, rot))
def p9s_cerita_anak():
    """Prancis abad ke-18: seorang anak melempar koin ke udara, dan seorang ilmuwan mencatat hasilnya dengan pena bulu."""
    from adegan_cerna8 import _boneka as _tokoh3, _lokal, _putar_ke, _ruang_tua, _pena
    from adegan_kalor7 import _pria18
    k = kayu('meja ilmuwan', '#8a5a36', '#583418', .7, 'X', .4, .35); kubus((5.2, 2.2, .18), (2.9, .55, 2.36), k, .05); [antara((2.9 + a * 2.35, .55 + b * .85, 0), (2.9 + a * 2.35, .55 + b * .85, 2.3), .13, k) for a in (-1, 1) for b in (-1, 1)]; kubus((4.7, 1.7, .34), (2.9, .55, 2.12), k, .04)
    B, tB, sB = (-2.75, -.75, 1.80), .55, .80; T = (-1.85, -1.75, 3.35); _tokoh3(B, tB, sB, baju='#b5452f', lengan='panjang', celana='#d9c9a4', pendek=True, kulit='#e9bd97', rambut='#8a5a30', gaya='bob', raut='terbuka', kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', sepatu='#2b211c', kaus='#fbf7ec', kepala=(-.12, -.42, .05), tangan=(((-.72, -.25, .35), (.1, -.6, -.8), (1, 0, 0), .3), (tuple(_lokal(T, B, tB, sB)), _putar_ke((.5, -.5, .35), tB), _putar_ke((0, 0, 1), tB), .05)))
    _koin_kuno((-1.70, -1.75, 5.35), (.9, .5, .3), .30); [_koin_kuno((x, y, 2.485), (0, 0, a), .24) for x, y, a in ((1.05, -.15, .4), (1.45, -.32, 1.1))]
    C = (3.35, 2.15, 2.42); tuju = (2.72, .55, 2.80); _pria18(*C, -.30, 1.08, '#3f5f8f', '#d9c9a4', ((tuple(_lokal(tuju, C, -.30, 1.08)), _putar_ke((-.3, -.75, -.5), -.30), _putar_ke((.5, 0, -.8), -.30), .75), (tuple(_lokal((4.35, .75, 2.62), C, -.30, 1.08)), _putar_ke((-.7, -.6, -.1), -.30), (0, 0, -1), .1)), '#e4dfd2', kepala=(-.42, .16, 0))
    with Kumpul() as g: _pena((0, 0, 0), 0, 1.35)
    induk(g.isi, (2.46, .20, 2.50), (.15, rad(-62), .35)); _turus((2.55, -.02, 2.455), .06, (1.9, 1.15), 5, mat('tinta kuno', '#3a2a1c', .9), 3, '#f3e6c6'); bubut([(0, 0), (.17, 0), (.20, .12), (.12, .26), (.13, .30), (.08, .30), (.08, .1), (0, .1)], mat('botol tinta', '#22304e', .2, lapis=.8), (3.95, .1, 2.45))
    for i, (w, l) in enumerate((('#7a2f2a', 1.3), ('#2f5f4f', 1.2), ('#c9a24a', 1.05))): kubus((l, .85, .2), (4.85, .75, 2.56 + .21 * i), mat('buku kuno ' + w, w, .7), .04, (0, 0, .12 * (i - 1))); kubus((l - .06, .80, .13), (4.85 + .05, .72, 2.56 + .21 * i), mat('kertas buku kuno', '#efe2c4', .9), .01, (0, 0, .12 * (i - 1)))
    bubut([(0, 0), (.30, 0), (.32, .05), (.10, .12), (.08, .55), (.14, .62), (.10, .66), (0, .66)], mat('tempat lilin', '#c9983f', .28, logam=1), (.75, 1.15, 2.45)); silinder(.085, .8, (.75, 1.15, 3.08), mat('lilin kuno', '#fbf3dc', .5, sss=.4), .02); bola(.075, (.75, 1.15, 4.02), pijar('api lilin', '#ffc45a', 9), (1, 1, 1.9), 16); titik((.75, .9, 4.1), 60, '#ffb765', .1)
    kubus((40, 24, .4), (0, 6, -.2), kayu('lantai prancis', '#9a7046', '#64442a', .45, 'X', .5, .2), .02); kubus((9.5, 5.4, .05), (.4, .2, .02), mat('permadani', '#8f3a34', .95, benjol=.4, frek=30), .03); kubus((8.9, 4.8, .02), (.4, .2, .05), mat('permadani dalam', '#b98a4a', .95, benjol=.4, frek=30), .01); kubus((8.5, 4.4, .02), (.4, .2, .065), mat('permadani', '#8f3a34', .95, benjol=.4, frek=30), .01); _ruang_tua('#7f9a86', '#8a5730', 4.4, -.9)
    langit([(-1, '#6b5a44'), (0, '#e2cfaa'), (1, '#f6ecd8')], .55); lampu((-6, -6, 8), 900, 3, '#ffe9c4', (0, 0, 3)); lampu((6, -7, 7), 420, 4, '#e9efff', (1, 0, 3)); kamera((.65, -14.0, 4.2), (.65, 0, 3.15), 39); return dict(terang=.12)
def p9s_cerita_kamp():
    """Kamp tawanan di Denmark, 1940-an: seorang tawanan melempar koin di atas meja, temannya mencatat turusnya."""
    from adegan_cerna8 import _boneka as _tokoh3, _lokal, _putar_ke
    k = kayu('meja kamp', '#b98a5a', '#80583a', .6, 'X', .55, .15); [kubus((10.4, .92, .2), (0, -1.45 + .95 * i, -.1), k, .03) for i in range(4)]; kn = mat('kain kamp', '#4f7f6f', .95, benjol=.45, frek=30, jarak=.015); kubus((3.5, 2.5, .06), (-1.55, -.55, .03), kn, .03)
    B, tB, sB = (-2.15, 2.25, -.65), .22, 1.42; T = (-1.55, .05, 1.85); _tokoh3(B, tB, sB, baju='#e9e2d0', rompi='#8a5a3a', lengan='panjang', celana='#4a4f5b', kulit='#e6b893', rambut='#7a5230', gaya='pendek', raut='tenang', kepala=(.28, -.22, 0), tangan=((tuple(_lokal((-3.55, .75, .16), B, tB, sB)), _putar_ke((.5, -.8, 0), tB), _putar_ke((0, 0, -1), tB), .1), (tuple(_lokal(T, B, tB, sB)), _putar_ke((-.2, -.6, .5), tB), _putar_ke((-.3, .2, 1), tB), .15)))
    _koin_kuno((-.62, -.35, 3.30), (1.0, .55, .2), .29, '#cfd4dc'); [_koin_kuno((x, y, .10), (0, 0, a), .27, '#cfd4dc') for x, y, a in ((-.55, -1.05, .4),)]
    C, tC, sC = (2.35, 2.15, -.65), -.25, 1.42; q = (1.85, .10, .42); _tokoh3(C, tC, sC, baju='#7f9fc4', lengan='panjang', celana='#4a4f5b', kulit='#efc4a4', rambut='#c9a25a', gaya='pendek', raut='senyum', kerah='#7f9fc4', kepala=(-.30, .22, 0), tangan=((tuple(_lokal(q, C, tC, sC)), _putar_ke((-.2, -.8, -.5), tC), _putar_ke((.6, 0, -.7), tC), .8), (tuple(_lokal((3.55, .35, .16), C, tC, sC)), _putar_ke((-.6, -.7, 0), tC), _putar_ke((0, 0, -1), tC), .1)))
    antara((1.62, -.38, .10), (2.12, .42, .92), .055, mat('pensil kamp', '#d9481e', .5), seg=8); _turus((2.05, -.62, .0), -.05, (2.5, 1.75), 7, mat('tinta kamp', '#2b3550', .9), 5, '#fbf6e6', mat('garis kamp', '#b9c9d9', .9)); kubus((1.4, 1.0, .16), (4.35, -.85, .08), mat('buku kamp', '#5a6b7a', .8), .03, (0, 0, .25)); _turus((4.35, -.85, .16), .25, (1.25, .88), 3, mat('tinta kamp', '#2b3550', .9), 6, '#f6efdb')
    bubut([(0, 0), (.36, 0), (.38, .04), (.38, .74), (.36, .78), (.33, .74), (.33, .06), (0, .06)], mat('cangkir kaleng', '#dfe6ea', .3, lapis=.6), (-4.1, -.75, 0)); pipa([(-3.73, -.75, .62), (-3.45, -.75, .55), (-3.45, -.75, .28), (-3.73, -.75, .18)], .05, mat('cangkir kaleng', '#dfe6ea', .3, lapis=.6)); silinder(.33, .03, (-4.1, -.75, .55), mat('kopi kamp', '#4a2c1a', .15, lapis=1), .005); _uap(-4.1, -.75, .7, 1.0, 1.5, .45, 3)
    # barak: dinding papan, jendela bersalju, ranjang susun, lampu
    pp = [kayu(f'papan barak {i}', a, b, .5, 'Z', .6, .1) for i, (a, b) in enumerate((('#a97f55', '#7a5836'), ('#b58a5e', '#85603c'), ('#9f764d', '#715031')))]
    for i in range(26):
        x = -12.5 + i
        if -2.3 < x < 2.3: kubus((.96, .2, 3.0), (x, 5.2, -.6), pp[i % 3], .03); kubus((.96, .2, 4.0), (x, 5.2, 7.2), pp[i % 3], .03)
        else: kubus((.96, .2, 12), (x, 5.2, 3.2), pp[i % 3], .03)
    kz = mat('kusen barak', '#e9e2d0', .7); [kubus((.22, .34, 4.5), (x, 5.05, 3.05), kz, .03) for x in (-2.15, 2.15)]; [kubus((4.5, .34, .22), (0, 5.05, z), kz, .03) for z in (.95, 5.15)]; kubus((.12, .2, 4.2), (0, 5.05, 3.05), kz, .02); kubus((4.2, .2, .12), (0, 5.05, 3.05), kz, .02); kubus((4.9, .7, .16), (0, 4.8, .82), kz, .03)
    kubus((60, .2, 30), (0, 40, 6), pijar('langit salju', '#dbe8f3', 1.0), 0); kubus((80, 34, .2), (0, 23, .6), mat('salju', '#f4f8fc', .8, sss=.2, pijar=.25), 0); [cemara(x, y, -2.6, t, '#4f7a62') for x, y, t in ((-5, 20, 7.5), (-2.4, 24, 8.5), (1.2, 21, 7.2), (3.6, 25, 9), (6.5, 22, 8), (-8, 25, 9))]
    rk = kayu('ranjang kamp', '#8f6a45', '#64462b', .8, 'X', .6, .1)
    for s_ in (-1, 1):
        for z in (-.2, 3.1): kubus((3.6, 1.9, .16), (s_ * 5.6, 3.9, z), rk, .03); kubus((3.5, 1.8, .34), (s_ * 5.6, 3.9, z + .24), mat('kasur kamp', '#d9d2c0', .95), .12, seg=5); kubus((2.3, 1.86, .12), (s_ * 5.9, 3.88, z + .46), mat('selimut %d' % s_, ('#7a8a5a', '#8a5a4a')[s_ > 0], .95, benjol=.3, frek=16), .05)
        [antara((s_ * 5.6 + a * 1.75, 2.95, -3), (s_ * 5.6 + a * 1.75, 2.95, 5.2), .11, rk) for a in (-1, 1)]
    kubus((60, .1, 30), (-30 - 2.35, 5.4, 3), mat('celah barak', '#4a3422', .95), 0); kubus((60, .1, 30), (30 + 2.35, 5.4, 3), mat('celah barak', '#4a3422', .95), 0); [kubus((4.9, .1, 6), (0, 5.4, z), mat('celah barak', '#4a3422', .95), 0) for z in (-2.2, 8.3)]; titik((-.4, -.4, 5.6), 200, '#ffcf8a', .3)
    langit([(-1, '#5a5046'), (0, '#cfc3ae'), (1, '#e9eef6')], .45); lampu((-6, -7, 8), 900, 3.5, '#ffeccb', (0, 0, 1)); lampu((7, -7, 6), 380, 4, '#dfe9ff', (0, 0, 1)); kamera((0, -11.6, 4.1), (0, 0, 1.95), 36); return dict(terang=.12)
def _pot9(x, y, s=1):
    """Tanaman hias berdaun lebar dalam pot putih."""
    with Kumpul() as g:
        bubut([(0, 0), (.42, 0), (.52, .8), (.56, .8), (.56, .9), (.46, .9), (.44, .75), (0, .75)], mat('pot putih', '#fdf8ec', .5, lapis=.3)); m = mat('daun hias', '#3f8f56', .5, lapis=.2, ragam=.3, gelap='#2d6f42'); r = _acak(4)
        for i in range(13): a = i * 2.4; q = r.uniform(.7, 1.15); lembar(lambda u, v, a=a, q=q: ((v * q * .9) * cos(a) - (u - .5) * .42 * sin(pi * v) ** .7 * sin(a), (v * q * .9) * sin(a) + (u - .5) * .42 * sin(pi * v) ** .7 * cos(a), .8 + 1.7 * q * sin(1.9 * v) - .3 * v * v), 6, 14, m, tebal=.015)
    return induk(g.isi, (x, y, 0), skala=s)
def p9s_cerita_penelitian():
    """Penelitian terbaru: banyak orang melempar koin di ruang terang, dan kamera merekam setiap lemparan."""
    from adegan_cerna8 import _boneka as _tokoh3, _lokal, _putar_ke
    from adegan_tatasurya7 import _laptop
    mj = mat('meja penelitian', '#fbf7ee', .35, lapis=.4); ks = mat('kaki meja', '#8a93a3', .35, logam=.8); h = mat('kamera hitam', '#23262e', .45, lapis=.3); L_ = pijar('lensa', '#7fb8ff', .8)
    def meja(x, y, l=4.6): kubus((l, 1.9, .16), (x, y, 2.3), mj, .06); [antara((x + a * (l / 2 - .3), y + b * .7, 0), (x + a * (l / 2 - .3), y + b * .7, 2.25), .06, ks) for a in (-1, 1) for b in (-1, 1)]
    def kaki_tiga(x, y, hadap):
        z = 3.55; [antara((x, y, z), (x + .75 * cos(a), y + .75 * sin(a), 0), .045, h) for a in (.4, 2.5, 4.6)]
        with Kumpul() as g: kubus((.7, .42, .48), (0, 0, 0), h, .08); silinder(.17, .34, (0, -.21, 0), h, .03, (pi / 2, 0, 0)); silinder(.12, .02, (0, -.56, 0), L_, .003, (pi / 2, 0, 0)); bola(.05, (.25, -.22, .16), pijar('rekam', '#ff3a2e', 4), seg=12)
        induk(g.isi, (x, y, z + .26), (0, 0, hadap))
    W = (('#e8452f', '#33456e', '#d9a878', '#2a1d18', 'bob', '#fff'), ('#2f8fe0', '#4a4f63', '#8a5a3a', '#17130f', 'ikal', '#fff'), ('#37a06b', '#33415c', '#efc4a4', '#c9a25a', 'pendek', '#fff'), ('#f3b62e', '#26386f', '#c98d62', '#2a1d18', 'jilbab', '#7a4fc4'), ('#7a4fc4', '#33415c', '#e6b893', '#7a4a28', 'pendek', '#fff'), ('#fdf6e3', '#4a4f63', '#a86f48', '#17130f', 'kuncir', '#fff'))
    for i, (x, y, p, s, kz) in enumerate(((-4.0, -.1, .25, 1.0, 5.55), (-.35, .15, .05, 1.0, 6.0), (3.45, -.1, -.25, 1.0, 5.45), (-2.4, 5.1, .15, .98, 6.6), (1.45, 5.2, 0, .98, 6.9), (5.3, 5.0, -.2, .98, 6.5))):
        b, c, kl, r, gy, kr = W[i]; B = (x, y, 2.28 * s); T = (x + .55 * cos(p) + .1, y - 1.05, 3.55); _tokoh3(B, p, s, baju=b, celana=c, kulit=kl, rambut=r, gaya=gy, kerudung=kr, raut='senyum' if i % 2 else 'terbuka', kepala=(.05, -.32, 0), sepatu='#f2f2ee', tangan=(((-.66, -.35, .35), (.2, -.8, -.5), (1, 0, 0), .3), (tuple(_lokal(T, B, p, s)), _putar_ke((-.1, -.8, .35), p), _putar_ke((0, 0, 1), p), .08))); _koin_kuno((T[0] + .28, T[1] - .05, kz), (.7 + .5 * i, .4, .2), .24, ('#d9a93f', '#cfd4dc')[i % 2])
    meja(-2.15, -2.35, 7.2); meja(3.9, -2.35, 3.6); meja(.8, 3.1, 11.4); _laptop((-2.2, -2.45, 2.38), pi + .12, buka=1.85).scale = (.55,) * 3; _laptop((3.8, -2.45, 2.38), pi - .15, buka=1.85).scale = (.55,) * 3
    [_turus((x, y, 2.38), a, (1.2, .85), 3, mat('tinta kamp', '#2b3550', .9), i) for i, (x, y, a) in enumerate(((-4.6, -2.5, .1), (.35, -2.45, -.12)))]; kaki_tiga(-6.6, -1.9, 1.0); kaki_tiga(1.75, -1.3, -.05 + pi); kaki_tiga(6.7, -1.6, -1.05)
    kubus((60, 40, .2), (0, 6, -.1), kayu('lantai penelitian', '#dcb88c', '#b98f62', .4, 'X', .35, .35), .01); kubus((60, .3, 14), (0, 9.0, 6), mat('dinding penelitian', '#8fc4bd', .9), 0)
    for x in (-7.2, -2.4, 2.4, 7.2): kubus((3.9, .1, 4.6), (x, 8.8, 5.2), pijar('siang penelitian', '#cfe8ff', 1.5), 0); [kubus((.18, .3, 4.8), (x + a * 2.0, 8.72, 5.2), mat('kusen terang', '#fffdf6', .5), .03) for a in (-1, 0, 1)]; [kubus((4.2, .3, .18), (x, 8.72, z), mat('kusen terang', '#fffdf6', .5), .03) for z in (2.85, 7.55)]
    langit([(-1, '#cbbfae'), (0, '#fff6ea'), (1, '#e6f0ff')], .7); lampu((-7, -9, 11), 1700, 4.5, '#fff2de', (0, 0, 2.5)); lampu((8, -8, 8), 700, 5, '#e2ecff', (0, 0, 2.5)); [_pot9(x, 7.6, 1.5) for x in (-9.3, 0, 9.3)]; kamera((0, -15.6, 5.2), (0, 0, 3.65), 38); return dict(terang=.04)

# ---------- benda untuk alat ----------
def _petak9(i, n, w, z=0): return ((i - (n - 1) / 2) * w, 0, z)
def p9_dadu():
    """Lembar dadu 30 x 15 satuan, kotak 5 x 5. Baris atas: dadu merah bermata 1 sampai 6. Baris tengah: dadu putih 1 sampai 6. Baris bawah: sedang berguling, tiga merah lalu tiga putih."""
    M, P = dict(w='#d9372d', t='#fffdf7'), dict(w='#f7f4ec', t='#22252d')
    for j, g in enumerate((M, P)):
        for i in range(6): induk([dadu((0, 0, 0), i + 1, .32, 3.3, **g)], _petak9(i, 6, 5, 5 - 5 * j), (rad(58), 0, 0))
    for i, (a, r) in enumerate(((2, (.5, .9, .4)), (4, (1.3, -.5, 1.1)), (6, (.9, .4, 2.2)), (3, (.6, -.8, .5)), (5, (1.2, .6, 1.4)), (1, (.8, .9, 2.6)))): induk([dadu((0, 0, 0), a, 0, 3.0, **(M if i < 3 else P))], _petak9(i, 6, 5, -5), r)
    _terang(2.5); kamera_datar(30, 0); return dict(tembus=True)
def p9_koin():
    """Lembar koin 30 x 5 satuan, kotak 5 x 5: angka, gambar, lalu empat sikap berputar."""
    for i, (s_, r) in enumerate((('angka', (1.42, 0, 0)), ('gambar', (1.42, 0, 0)), ('angka', (.75, .3, .2)), ('gambar', (.12, .25, .3)), ('gambar', (2.3, -.3, .1)), ('angka', (.35, -.5, .6)))): _koin(_petak9(i, 6, 5), r, s_, 2.15, .32)
    langit([(-1, '#6f7787'), (-.1, '#aab3c4'), (.25, '#ffffff'), (1, '#cfd8e8')], .8); matahari((.5, .75, -.9), 2.6, '#fff3e0', 7); lampu((-9, -11, 9), 1500, 4, '#ffffff', (0, 0, 0)); kamera_datar(30, 0); return dict(tembus=True)
def p9_gelas():
    """Lembar gelas kertas 36 x 6 satuan, kotak 6 x 6: tegak, terbalik, rebah, lalu tiga sikap berputar. Tiga yang pertama beralas di y = 5,3."""
    U = 2.7; a = math.atan2(.22, 1.5); z = -2.2; _gelas_kertas(_petak9(0, 6, 6, z + .78 * U), (0, 0, 0), U); _gelas_kertas(_petak9(1, 6, 6, z + .78 * U), (pi, 0, .4), U); _gelas_kertas(_petak9(2, 6, 6, z + .605 * U), (pi / 2 - a, 0, .95), U)
    for i, r in enumerate(((.8, .6, .3), (2.2, .4, .2), (1.5, -.7, .8))): _gelas_kertas(_petak9(3 + i, 6, 6), r, U)
    _terang(2.4); kamera_datar(36, 12); return dict(tembus=True)
def _roda_warna(J, r, bintang=(), paku=True):
    """Roda datar berjari-jari r. J: [(warna, banyak bagian)], mulai dari atas searah jarum jam; bintang: nomor juring yang berbintang."""
    N = sum(b for _, b in J); a = pi / 2
    with Kumpul() as g:
        for i, (w, b) in enumerate(J):
            d = 2 * pi * b / N; n = max(12, int(120 * b / N)); R = r * 1.03; lempeng([(0, 0)] + [(R * cos(a - d * k / n), R * sin(a - d * k / n)) for k in range(n + 1)][::-1], .16 * r / 2.15, mat('juring ' + w, w, .4, lapis=.5), tumpul=.01)
            if paku: bola(.05 * r, (r * .97 * cos(a), r * .97 * sin(a), .06 * r), mat('paku roda', '#e9d9a8', .2, logam=1), seg=20)
            if i in bintang: c, q = a - d / 2, r * .66; lempeng([(q * cos(c) + r * (.19 if k % 2 == 0 else .082) * cos(c + pi * k / 5), q * sin(c) + r * (.19 if k % 2 == 0 else .082) * sin(c + pi * k / 5)) for k in range(10)], .03 * r, mat('bintang', '#fffdf5', .4, lapis=.4), (0, 0, .05 * r), tumpul=.01)
            a -= d
        bubut([(r, -.05 * r), (r * 1.10, -.05 * r), (r * 1.12, 0), (r * 1.10, .065 * r), (r, .065 * r)], mat('pelek roda', '#c98d52', .4, lapis=.4), seg=160); bubut([(0, .04 * r), (.16 * r, .04 * r), (.14 * r, .1 * r), (0, .13 * r)], mat('poros roda', '#e0b34a', .22, logam=1))
    return g.isi
EMAS, B1, B2 = '#f6b521', '#2f8fe0', '#bfe0f5'
def p9_roda():
    """Lembar roda 65 x 13 satuan, kotak 13 x 13, poros di tengah kotak, jari-jari luarnya 6,2: roda 8 bagian dengan 1, 2, 3, lalu 4 juring berhadiah (emas berbintang), dan roda merah-kuning-biru yang ketiga juringnya sama besar.
    Juring dihitung searah jarum jam mulai dari atas. Yang berhadiah: {0}, {0, 4}, {0, 3, 5}, {0, 2, 4, 6}."""
    for i, K in enumerate(((0,), (0, 4), (0, 3, 5), (0, 2, 4, 6))):
        J, c = [], 0
        for k in range(8): J.append((EMAS if k in K else (B1, B2)[(k + (i == 2)) % 2] if i != 3 else B1, 1))
        induk(_roda_warna(J, 5.5, K), _petak9(i, 5, 13), (pi / 2, 0, 0))
    induk(_roda_warna([('#e8452f', 1), ('#ffcc00', 1), ('#2f8fe0', 1)], 5.5), _petak9(4, 5, 13), (pi / 2, 0, 0)); _terang(2.4); kamera_datar(65, 0); return dict(tembus=True)
def p9_dua_roda():
    """Dua roda 36 x 17 satuan. Kiri (pusat 9; 8,5): merah, kuning, dan biru sama besar. Kanan (pusat 27; 8,5): merah setengah, kuning seperempat, biru seperempat. Jari-jari luar 7,4."""
    induk(_roda_warna([('#e8452f', 1), ('#ffcc00', 1), ('#2f8fe0', 1)], 6.6), (-9, 0, 0), (pi / 2, 0, 0)); induk(_roda_warna([('#e8452f', 2), ('#ffcc00', 1), ('#2f8fe0', 1)], 6.6), (9, 0, 0), (pi / 2, 0, 0)); _terang(2.4); kamera_datar(36, 0); return dict(tembus=True)
def p9_permen():
    """Dua butir permen, kotak 4 x 4: merah dan kuning. Garis tengahnya 3,6."""
    for i, (w, p) in enumerate((('#e02d24', 0), ('#ffd000', .3))): o = bola(1.8, _petak9(i, 2, 4), mat('permen ' + w, w, .22, lapis=.9, pijar=p), seg=64); o.visible_glossy = o.visible_diffuse = False
    _terang(2.5); lampu((-6, -12, 9), 700, 3, '#ffffff', (0, 0, 0)); kamera_datar(8, 0); return dict(tembus=True)
def p9_toples():
    """Toples kaca terbuka, 17 x 19 satuan. Dinding dalamnya x = 2,2 sampai 14,8; dasar dalamnya di y = 17,3; bibirnya di y = 1,6."""
    k = kaca_jernih('toples alat', '#7fb9cf', .8, .02); tanpa_bayang(wadah(6.5, 16.1, .2, k, (0, 0, -8.05), dasar=.45, bulat=.9, bibir=.28)); _terang(2.3); lampu((-10, -14, 10), 1500, 5, '#ffffff', (0, 0, 0)); kamera_datar(19, 3, (0, 0, .1)); return dict(tembus=True)
def _perahu_samping(w):
    """Perahu mainan dari samping, haluannya di kanan, panjang 6,6. Layarnya papan putih kosong untuk nomor."""
    m, p = mat('lambung ' + w, w, .3, lapis=.7), mat('layar mainan', '#fffaf0', .6)
    with Kumpul() as g:
        profil9 = [(-3.0, .1), (-2.6, -1.35), (2.1, -1.35), (3.3, .35), (2.2, .1)]; lempeng(profil9, 1.6, m, (0, .8, 0), (pi / 2, 0, 0), tumpul=.18); kubus((4.3, 1.0, .2), (-.35, 0, .12), kayu('dek mainan', '#c98d52', '#8a5a30', 1, 'X'), .06); antara((-.45, .2, .1), (-.45, .2, 3.6), .13, kayu('dek mainan', '#c98d52', '#8a5a30', 1, 'X')); kubus((4.3, .16, 2.75), (-.45, 0, 1.95), p, .12); kubus((4.3, .17, .28), (-.45, -.004, .66), m, .02)
    return g.isi
def p9_perahu():
    """Sebelas perahu nomor 2 sampai 12 dari samping, kotak 7,2 x 5,6. Papan putihnya berpusat di (3,15; 2,2) dan berukuran 4,3 x 2,5; dasar lambungnya di y = 5,4."""
    for i, w in enumerate(PERAHU): induk(_perahu_samping(w), _petak9(i, 11, 7.2, -1.1))
    _terang(2.4); kamera_datar(79.2, 4, (0, 0, 0)); return dict(tembus=True)
def p9_lintasan():
    """Kolam balap dari atas, 36 x 29 satuan: 11 lintasan mendatar setinggi 2,5 mulai y = 0,75. Garis mulai di x = 4,4 dan garis akhir di x = 33."""
    k = kayu('bak balap', '#b9793f', '#8a552a', .6, 'X', .4, .35); kubus((36, 29, .5), (0, 0, -.5), mat('air lintasan', '#4db4d6', .12, lapis=.8, benjol=.3, frek=1.1, jarak=.08, ragam=.28, gelap='#3a9cc4', frek2=.35), 0)
    for s_ in (-1, 1): kubus((36, .75, 1.0), (0, s_ * 14.125, 0), k, .12); kubus((.6, 29, 1.0), (s_ * 17.7, 0, 0), k, .12)
    r_, p_ = mat('pelampung merah', '#e8452f', .4, lapis=.4), mat('pelampung putih', '#fffaf0', .4, lapis=.4); y0 = 13.75
    for j in range(1, 11):
        for w, a in ((r_, 0), (p_, 1)): _butiran([(-16.9 + 1.3 * (2 * i + a), y0 - 2.5 * j, -.12, .19) for i in range(14) if -17 < -16.9 + 1.3 * (2 * i + a) < 17], w, 'pelampung', 2)
    for i in range(44):
        for q in range(2): kubus((.62, .625, .06), (14.7 + .62 * q, y0 - .31 - .625 * i, -.22), mat('kotak akhir %d' % ((i + q) % 2), ('#22262f', '#fffaf0')[(i + q) % 2], .6), 0)
    kubus((.22, 27.5, .06), (-13.6, 0, -.22), p_, 0); _terang(2.2); kamera_datar(36, 89.9); return dict(tembus=True)
def p9_papan():
    """Papan 100 kupon kosong, 33,6 x 28,8 satuan. Kotak kupon 3,28 x 2,8 mulai dari (0,4; 0,4)."""
    k = kayu('bingkai kupon', '#b9793f', '#83522b', .6, 'X', .5, .25); kubus((33.6, 1, 28.8), (0, .8, 0), k, .25); kubus((32.9, .6, 28.1), (0, .4, 0), mat('papan hijau', '#2f6f5f', .9), .05); m = mat('kupon polos', '#fff6dc', .85); r = _acak(4)
    for i in range(10):
        for j in range(10): kubus((2.96, .16, 2.48), (-16.4 + 3.28 * (i + .5), 0, 14 - 2.8 * (j + .5)), m, .08, (0, r.uniform(-.02, .02), 0))
    _terang(2.2); kamera_datar(33.6, 0); return dict(tembus=True)
def p9_kaus():
    """Dua kaus kaki, kotak 6 x 6: hitam dan putih."""
    for i, w in enumerate(('#262a35', '#fbf8f0')): induk(_kaus9(w), (_petak9(i, 2, 6)[0] - .9, 0, -1.62), (pi / 2 - .15, 0, 0), 2.12)
    _terang(2.4); kamera_datar(12, 0); return dict(tembus=True)
def p9_pohon_kaus():
    """Kaus kaki di simpul diagram pohon, 36 x 23 satuan. Petaknya 4,4 x 4,4 berpusat di (13; 6,2) hitam, (13; 16,8) putih, lalu (25,2; 3,2) hitam, (25,2; 8,8) putih, (25,2; 14,4) hitam, (25,2; 20) putih."""
    p = mat('petak kaus', '#a9b8d2', .8)
    for x, y, w in ((13, 6.2, 0), (13, 16.8, 1), (25.2, 3.2, 0), (25.2, 8.8, 1), (25.2, 14.4, 0), (25.2, 20, 1)):
        X, Z = x - 18, 11.5 - y; kubus((4.4, .3, 4.4), (X, 1.2, Z), p, .3); induk(_kaus9(('#262a35', '#fbf8f0')[w]), (X - .62, 0, Z - 1.12), (pi / 2 - .15, 0, 0), 1.46)
    _terang(2.4); kamera_datar(36, 0); return dict(tembus=True)
def p9_populasi():
    """48 siswa berdiri, 36 x 20 satuan: 12 kolom berjarak 3 mulai dari x = 1,5; telapaknya di y = 4,7; 9,5; 14,3; 19,1."""
    from adegan_cerna8 import _boneka as _boneka3
    r = _acak(12)
    for j in range(4):
        for i in range(12):
            w = dict(SISWA9[(i * 5 + j * 3 + (i * j) % 4) % 6]); w['kulit'] = r.choice(('#c98d62', '#a86f48', '#d9a878', '#8a5a3a', '#b97d54')); s = .70 + r.uniform(0, .06); _boneka3((-16.5 + 3 * i, 0, 10 - (4.7 + 4.8 * j) + 2.48 * s), 0, s, baju='#fbfaf5', celana='#26408f', sepatu='#23262e', kaus='#fbfaf5', kerah='#fbfaf5', **w)
    _terang(2.4); kamera_datar(36, 4); return dict(tembus=True)
def p9_beruang():
    """Boneka beruang menghadap depan, 5 x 5 satuan; alasnya di y = 4,8."""
    induk(_beruang(), (0, 0, -2.3), skala=1.04); _terang(2.5); kamera_datar(5, 5); return dict(tembus=True)
SISWA9 = (dict(gaya='pendek', kulit='#c98d62'), dict(gaya='kuncir', kulit='#a86f48', rok=True), dict(gaya='jilbab', kulit='#c98d62', kerudung='#fbfaf5', rok=True), dict(gaya='ikal', kulit='#8a5a3a'), dict(gaya='bob', kulit='#d9a878', rok=True), dict(gaya='pendek', kulit='#b97d54', rambut='#17130f'))
def p9_siswa():
    """Lembar siswa berdiri, 9 kotak masing-masing 3,6 x 6,6; telapaknya di y = 6,4 dan puncak rambutnya di y = 0,65. Enam berseragam putih-biru, tiga terakhir berkaus tim basket."""
    from adegan_cerna8 import _boneka as _boneka3
    for i, w in enumerate(SISWA9): _boneka3((*_petak9(i, 9, 3.6)[:2], -.62), 0, 1.0, baju='#fbfaf5', celana='#26408f', sepatu='#23262e', kaus='#fbfaf5', kerah='#fbfaf5', **w)
    for i, w in enumerate((dict(gaya='pendek', kulit='#a86f48'), dict(gaya='kuncir', kulit='#c98d62'), dict(gaya='ikal', kulit='#8a5a3a'))): _boneka3((*_petak9(6 + i, 9, 3.6)[:2], -.62), 0, 1.0, baju='#e8452f', celana='#e8452f', pendek=True, sepatu='#fbfaf5', kaus='#fbfaf5', kerah='#f6c630', sabuk='#f6c630', **w)
    _terang(2.4); kamera_datar(32.4, 4); return dict(tembus=True)
def p9_kolam():
    """Kolam ikan dari atas, 36 x 21 satuan. Airnya oval berpusat di (18; 10,5) dengan setengah sumbu 16,2 dan 8,9."""
    T = lambda a, k=1: (16.4 * k * cos(a) * (1 + .018 * sin(3 * a)), 9.1 * k * sin(a) * (1 + .025 * cos(2 * a + 1)))
    lempeng([(-24, -16), (24, -16), (24, 16), (-24, 16)], .5, mat('rumput kolam', '#86b85f', .95, benjol=.7, frek=5, jarak=.06, ragam=.45, gelap='#5f9446', frek2=1.6), (0, 0, -.3), lubang=([T(-2 * pi * i / 120, 1.05) for i in range(120)],), tumpul=.02); lembar(lambda i, j: (*T(2 * pi * i, .985 + .08 * j), -.9 + 1.25 * j ** .6 - .5 * j ** 3), 200, 10, mat('tepi kolam', '#a9855a', .95, benjol=.8, frek=4, jarak=.08, ragam=.4, gelap='#86663f'))
    lempeng([T(2 * pi * i / 120, 1.02) for i in range(120)], .05, mat('air kolam atas', '#6fb0a4', .10, lapis=.9, benjol=.25, frek=.9, jarak=.08, ragam=.35, gelap='#4f9488', frek2=.28), (0, 0, -.55), tumpul=.002); r = _acak(7)
    for i in range(26): a = 2 * pi * i / 26 + r.uniform(-.1, .1); x, y = T(a, 1.085 + r.uniform(0, .05)); bola(r.uniform(.35, .75), (x, y, .05), mat('batu kolam atas', '#aaa59c', .9, benjol=.7, frek=3, jarak=.06, ragam=.4, gelap='#7d786f'), (1.2, 1, .6), 24, goyang=.25)
    _terang(2.6); kamera_datar(36, 89.9); return dict(tembus=True)
def p9_ikan():
    """Lembar ikan dari atas, kepalanya ke kanan, kotak 5 x 3: tiga warna tanpa tanda, lalu tiga warna yang sama dengan manik merah."""
    for i in range(6): induk(_ikan_atas(('#e0b95e', '#e59a4a', '#d9d2bf')[i % 3], '#e8241c' if i > 2 else None), (_petak9(i, 6, 5)[0] + .15, 0, 0), (0, 0, 0), 2.15)
    _terang(2.6); kamera_datar(30, 89.9); return dict(tembus=True)
