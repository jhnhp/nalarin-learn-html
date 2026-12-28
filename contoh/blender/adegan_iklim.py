"""IPA Kelas 10 bab 8, Perubahan Iklim. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG."""
from kit import *
from kit_sma import kaca_jernih, nyala_bahan, kepulan, cairan, lebur, pasang
from fauna import hewan, _mata, _mulus
from adegan_fisika import pohon, rumah
from adegan_gerak import profil, kapsul
from adegan_kesebangunan import lempeng
from adegan_kuadrat import _siang, _padang
from adegan_hayati import _gunung, _laut, _hutan, _rumpun
from adegan_hijau import ATOM, MOLEKUL, _cahaya_gambar, _pabrik, _palem, _api, cincin_datar
from adegan_energi import _panel, _kincir, _awan, _kelapa, _tiang_listrik
from adegan_ipa10_virus import _nyamuk
from adegan_peluang import _lampu_jalan
from adegan_sistem_linear import _mobil, _motor

# ---------- benda yang dipakai berulang ----------
def _tanah(w='#7fb75a'): return mat('rumput iklim', w, .9, ragam=.3, frek=1.6)
def _potongan(w='#a07a50'): return mat('tanah iklim', w, .95, ragam=.5, frek=1.0, benjol=.3)
def _karang(x, y, z, s, w, benih=1, lebat=1):
    """Karang bercabang: tiap cabang membelah dua sampai tiga kali."""
    a = random.Random(benih); m = mat('karang ' + w, w, .7, benjol=.5, frek=14, jarak=.03, ragam=.2); isi = []
    def cabang(p, arah, L, r, n):
        q = p + arah * L; isi.append(antara(tuple(p), tuple(q), r, m, r * .8, 14)); isi.append(bola(r * .82, tuple(q), m, seg=14))
        if n:
            for _ in range(2 if n < 3 else 3): cabang(q, (arah + Vector((a.uniform(-.75, .75), a.uniform(-.6, .6), a.uniform(.0, .35)))).normalized(), L * a.uniform(.68, .85), r * .78, n - 1)
    for i in range(int(5 * lebat)): v = i * 2.4; cabang(Vector((x + .35 * s * cos(v), y + .35 * s * sin(v), z)), Vector((.75 * cos(v), .75 * sin(v), 1)).normalized(), .95 * s, .2 * s, 3)
    return isi
def _otak(x, y, z, r, w): return bola(r, (x, y, z), mat('karang otak ' + w, w, .8, benjol=1, frek=6, jarak=.12), (1.15, 1, .75), 48)
def _bongkah(x, y, z, r, benih=1, t=.55):
    """Bongkah es laut: tepinya bersudut, permukaannya bersalju."""
    a = random.Random(benih); n = 9; P = [(r * a.uniform(.78, 1.1) * cos(2 * pi * i / n), r * a.uniform(.78, 1.1) * sin(2 * pi * i / n)) for i in range(n)]
    lempeng([(u * 1.03, v * 1.03) for u, v in P], t, mat('tepi es', '#8fd0e8', .15, lapis=.8, sss=.3), (x, y, z), tumpul=.08); return lempeng([(u * .98, v * .98) for u, v in P], t * .6, mat('salju', '#f6fafd', .7, sss=.3, benjol=.35, frek=3, jarak=.05), (x, y, z + t * .45), tumpul=.12)
def _beruang(pos, putar=0, s=1):
    m = mat('bulu beruang', '#f3ead6', .9, benjol=.35, frek=16, jarak=.03, sss=.1); h = mat('hidung beruang', '#1c1a1c', .35, lapis=.5)
    with Kumpul() as g:
        lebur([((-1.6, 0, 2.05), (.9, 0, 2.15), 1.0, .88), ((1.1, 0, 2.3), (2.35, 0, 2.55), .68, .46), ((2.35, 0, 2.62), (2.75, 0, 2.58), .5, .44), ((2.8, 0, 2.5), (3.35, 0, 2.38), .3, .22)] + pasang([((-1.7, .5, 1.5), (-1.75, .52, .35), .55, .36), ((-1.75, .52, .24), (-1.45, .54, .2), .32, .26), ((.95, .5, 1.5), (1.05, .5, .35), .48, .34), ((1.05, .5, .24), (1.4, .52, .2), .3, .25)]), m, .05)
        bola(.13, (3.53, 0, 2.45), h, (.8, 1.1, .8))
        for t in (-1, 1): bola(.17, (2.3, t * .36, 3.05), m, (.6, 1, 1)); _mata((2.98, t * .27, 2.78), .06); [bola(.05, (x + .32, .52 * t + .12 * j, .12), h, seg=12) for x in (-1.45, 1.4) for j in (-1, 0, 1)]
    return induk(g.isi, pos, (0, 0, putar), s)
def _bakau(x, y, z=0, s=1, benih=1):
    a = random.Random(benih); b = mat('batang bakau', '#6f5138', .9, benjol=.5, frek=8); d = mat('daun bakau', '#3f8a45', .8, benjol=.7, frek=4, jarak=.15, ragam=.5)
    antara((x, y, z + .7 * s), (x, y, z + 1.9 * s), .11 * s, b, .08 * s); [pipa([(x, y, z + 1.0 * s), (x + .45 * s * cos(q), y + .45 * s * sin(q), z + .75 * s), (x + .7 * s * cos(q), y + .7 * s * sin(q), z - .1)], .05 * s, b) for q in [i * pi / 3.5 + a.uniform(-.2, .2) for i in range(7)]]
    [bola(s * r, (x + u * s, y + v * s, z + w * s), d, (1.1, 1, .8), 24, goyang=.2, frek=2.4) for u, v, w, r in ((0, 0, 2.3, .72), (.55, .1, 2.05, .5), (-.52, -.1, 2.1, .52))]
def _knalpot(x, y, z, arah, n=3, s=1): [kepulan(x + arah * .2 * i, y, z + .1 * i, .55 * s, .16 * s, '#b4b7bd', 6, (arah * 1.6, 0), .55, i + 3) for i in range(n)]
def _rumah_mini(x, y, z, s, dinding='#f3e7d3', atap='#c25d3c'):
    with Kumpul() as g: rumah(0, 0, 0, 5.2, 4.0, 2.7, dinding, atap)
    return induk(g.isi, (x, y, z), (0, 0, 0), s)
def _nyamuk_bersayap(pos, rot, s):
    m = mat('sayap iklim', '#eef4fa', .15, alfa=.72, lapis=.8); u_ = mat('urat sayap', '#7d8794', .6)
    with Kumpul() as g:
        _nyamuk((0, 0, 0), (0, 0, 0))
        for t in (1, -1): lempeng([(x, t * y) for x, y in _mulus([(0, .02), (-.5, .3), (-1.3, .5), (-1.75, .34), (-1.6, .12), (-.8, -.02)], 5)][::t], .03, m, (.05, t * .06, .3), (0, .32, t * -.28), tumpul=.01); antara((.05, t * .1, .32), (-1.5, t * .82, .8), .018, u_)
    return induk(g.isi, pos, rot, s)
def _tabung_baring(x0, x1, y, z, r, m): return antara((x0, y, z), (x1, y, z), r, m, tumpul=.04)
def _molekul_gambar(isi, pos, s=1):
    A = {**ATOM, 'Cl': (1.12, '#59b84c')}
    with Kumpul() as g: [bola(A[a][0], (x, 0, z), mat('atom iklim ' + a, A[a][1], .28, lapis=.9), seg=56) for a, x, z in isi]
    return induk(g.isi, pos, (0, 0, 0), s)
def _alkana(n):
    P = [(-1.28 * (n - 1) / 2 + 1.28 * i) for i in range(n)]; return [('C', x, 0) for x in P] + [('H', x, z) for x in P for z in (1.16, -1.16)] + [('H', P[0] - 1.12, 0), ('H', P[-1] + 1.12, 0)]

# ---------- pembuka ----------
def s10i_stasiun():
    """Sangkar termometer dan penakar hujan di padang kering, di bawah langit berawan."""
    _padang('#c8a85e', '#a3813f'); p = mat('putih sangkar', '#f4f5f3', .6); k = mat('kelabu sangkar', '#c9ced4', .6)
    with Kumpul() as g:
        [antara((x, y, 0), (x, y, 2.6), .1, p) for x in (-1.2, 1.2) for y in (-.8, .8)]; kubus((3.0, 2.2, .14), (0, 0, 2.6), p, .03)
        for i in range(9): z = 2.86 + .25 * i; kubus((3.0, .1, .2), (0, -1.08, z), p, .02, (-.6, 0, 0)); [kubus((.1, 2.2, .2), (s_ * 1.5, 0, z), p, .02, (0, s_ * .6, 0)) for s_ in (-1, 1)]
        kubus((2.8, 1.9, 2.3), (0, .05, 3.85), k, .02); [kubus((.14, .16, 2.5), (x, -1.12, 3.9), p, .02) for x in (-1.5, 0, 1.5)]; [kubus((3.7, 1.55, .14), (0, t * .72, 5.42), p, .04, (t * -.26, 0, 0)) for t in (-1, 1)]
    induk(g.isi, (-2.2, .5, 0), (0, 0, .28), 1.05); silinder(.42, 1.5, (2.8, -.4, 0), mat('penakar hujan', '#b9c1ca', .3, logam=.8), .04); bubut([(.42, 1.5), (.5, 1.55), (.5, 1.95), (.44, 1.95), (.2, 1.6)], mat('penakar hujan', '#b9c1ca', .3, logam=.8), (2.8, -.4, 0), tutup=False)
    b = mat('tiang angin', '#7d8794', .4, logam=.6); antara((6.6, 2.2, 0), (6.6, 2.2, 6.4), .1, b); [antara((6.6, 2.2, 6.4), (6.6 + .85 * cos(q), 2.2 + .85 * sin(q), 6.4), .04, b) for q in (.4, .4 + 2 * pi / 3, .4 + 4 * pi / 3)]; [bola(.24, (6.6 + .9 * cos(q), 2.2 + .9 * sin(q), 6.4), mat('mangkuk angin', '#c9402f', .4, lapis=.5), seg=24) for q in (.4, .4 + 2 * pi / 3, .4 + 4 * pi / 3)]
    a = random.Random(3); rumput(-13, 13, -5, 6, 2400, mat('rumput kering', '#c9a44e', .9, ragam=.4), (.12, .38), 0, .03); [pohon(x, y, 0, s_, '#a9a04a') for x, y, s_ in ((-11, 9, 1.8), (11.5, 11, 2.0), (3.4, 15, 1.7))]; [_awan(x, y, z, s_, '#e4e8ee', i) for i, (x, y, z, s_) in enumerate(((-20, 55, 15, 3.4), (-6, 60, 18, 3.8), (9, 55, 16.5, 3.2), (24, 60, 17.5, 3.8)))]
    langit([(-1, '#8c8a78'), (0, '#d3d6d8'), (.35, '#9aa6b5'), (1, '#75839a')], .85); matahari((.5, .5, -.75), 1.9, '#f2f0ea', 8); kamera((.5, -15.6, 3.7), (.6, 0, 3.55), 38); return dict(terang=.2)
def s10i_dua_planet():
    """Dua bola batuan yang sama: satu membeku tanpa udara, satu berlaut di balik selimut udara."""
    bintang(500, 300, .34, 3)
    a = random.Random(5); bola(2.7, (-3.7, 0, 0), mat('planet beku', '#e3eef6', .55, ragam=.5, frek=1.3, gelap='#a9c3d6', benjol=.6, jarak=.1), seg=128); [bola(1, tuple(Vector((-3.7, 0, 0)) + d * 2.66), mat('kawah beku', '#b9cddc', .7), (r, r, .08), 24, tuple(d.to_track_quat('Z', 'Y').to_euler())) for d, r in ((Vector((a.uniform(-.8, .8), -1, a.uniform(-.8, .8))).normalized(), a.uniform(.12, .4)) for _ in range(16)) ]
    c = Vector((3.7, 0, 0)); bola(2.7, tuple(c), mat('laut planet', '#2a6fb5', .25, lapis=.6, ragam=.3, frek=1.2, gelap='#1d5596'), seg=128)
    for i in range(26): d = Vector((a.uniform(-1, 1), -a.uniform(.25, 1), a.uniform(-.95, .95))).normalized(); r = a.uniform(.35, .95); awan = i % 5 > 2; bola(1, tuple(c + d * (2.74 if awan else 2.66)), mat('awan planet', '#ffffff', .9, alfa=.85) if awan else mat('benua planet', '#5c9a50', .9, ragam=.5, frek=2, gelap='#9a8a50'), (r * (1.5 if awan else 1), r * .6, .1), 28, tuple(d.to_track_quat('Z', 'Y').to_euler()), .35)
    [bola(.95, tuple(c + Vector((0, -.35, t * 2.36))), mat('kutub planet', '#f7fbfd', .7), (1.1, .9, .42), 32, goyang=.15) for t in (-1, 1)]; o = bola(3.02, tuple(c), nyala_bahan('selimut udara', '#6fc0ff', 1.6, .55, 2.2, False), seg=96); o.visible_shadow = False
    langit([(-1, '#05070f'), (1, '#05070f')], .5); matahari((.55, .8, -.35), 4.0, '#fff6e4', .6); lampu((-3, -11, 2), 160, 6, '#9fc0ff', (0, 0, 0)); kamera((0, -19, .6), (0, 0, 0), 46); return dict(terang=.08)
def s10i_lahan():
    """Hutan yang baru dibakar: tunggul, asap, dan sisa hutan di belakang; bibit sawit di depan."""
    kubus((90, 60, .4), (0, 16, -.2), mat('tanah terbakar', '#5b4636', .95, ragam=.6, frek=.9, benjol=.6, gelap='#2f2620'), .1); a = random.Random(8); ar = mat('arang kayu', '#231f1e', .9, benjol=.8, frek=6, jarak=.1)
    for i in range(24):
        x, y = a.uniform(-13, 13), a.uniform(.5, 10); r = a.uniform(.18, .42); t = a.uniform(.5, 1.5) if i % 3 else a.uniform(3, 5.2); antara((x, y, -.1), (x + a.uniform(-.25, .25), y, t), r, ar, r * .72, 16)
    for i in range(9): x, y, q = a.uniform(-11, 11), a.uniform(-1.5, 7), a.uniform(0, 3); L = a.uniform(1.5, 2.8); antara((x - L * cos(q), y - L * sin(q), .25), (x + L * cos(q), y + L * sin(q), .32), .26, ar, .2, 16)
    _hutan([(a.uniform(-26, 26), a.uniform(15, 30)) for _ in range(190)], 3, 2.1); [_api(x, y, 0, t, i) for i, (x, y, t) in enumerate(((-8.5, 11.5, 2.4), (-6.2, 12, 1.7), (7.6, 12, 2.2), (10, 11.6, 1.5), (.8, 12.4, 1.6)))]; [kepulan(x, y, 1.8, t, r, '#8f8b88', 11, (.45, 0), .5, i) for i, (x, y, t, r) in enumerate(((-8.5, 12, 9, 1.2), (.8, 12.6, 7, .9), (7.6, 12.4, 9, 1.2)))]
    d = mat('bibit sawit', '#6fb344', .6, lapis=.2)
    for i in range(6):
        x, y = -7.6 + 3.05 * i, -3.2 + .3 * (i % 2); bola(.42, (x, y, 0), mat('gundukan', '#7a5a40', .95), (1.2, 1.2, .4), 20)
        for j in range(8): q = j * .785 + i; pipa([(x, y, .1), (x + .38 * cos(q), y + .38 * sin(q), .85), (x + 1.0 * cos(q), y + 1.0 * sin(q), .75)], .075, d, ujung=lambda u: 1.3 - u)
    [titik((x, 10.8, 1.2), 260, '#ff8a3a', .5) for x in (-7.5, 8.5)]; langit([(-1, '#6b5a4c'), (0, '#e6c9a4'), (.35, '#c0ab98'), (1, '#8d8f98')], .7); matahari((-.5, .5, -.6), 2.0, '#ffd9ac', 6); kamera((0, -14.5, 5.6), (0, 3, 2.3), 34); return dict(terang=.45)
def s10i_lampu_merah():
    """Mobil dan motor berhenti di lampu merah, asap tipis keluar dari knalpotnya."""
    kubus((90, 13, .3), (0, .2, -.15), mat('aspal iklim', '#4c515b', .95, ragam=.3, frek=6, benjol=.4, gelap='#3b3f48'), .02); kubus((90, 30, .5), (0, 22.5, -.05), mat('trotoar', '#c4bfb3', .9, ragam=.2, frek=2), .05); [kubus((2.2, .22, .02), (-15 + 4.4 * i, -1.2, .02), mat('garis jalan', '#f2f2ec', .8), 0) for i in range(5)]; kubus((.4, 6.2, .02), (6.4, 2.6, .02), mat('garis jalan', '#f2f2ec', .8), 0); [kubus((1.7, .55, .02), (8.8, -4.6 + 1.25 * i, .02), mat('garis jalan', '#f2f2ec', .8), 0) for i in range(9)]
    q = -pi / 2; _mobil((3.2, 3.6, 0), '#c9402f', q, 1.45); _mobil((-4.2, 3.6, 0), '#e8edf2', q, 1.45); _mobil((-11.4, 3.6, 0), '#2f62d9', q, 1.45); _motor((3.9, .5, 0), '#2f9e8a', q, 1.45); _motor((-.2, .1, 0), '#f2b01e', q, 1.45); _motor((-4.6, .6, 0), '#3f6fb0', q, 1.45)
    for x, y in ((.3, 3.4), (-7.1, 3.4), (1.75, .9), (-2.35, .5), (-6.75, 1.0)): _knalpot(x, y, .35, -1, 1, 1.2)
    _lampu_jalan(6.9, 6.3, 'merah', .92); W = ('#d9b48a', '#c7d3da', '#e6cfae', '#b9c7b0', '#d8b9a8', '#c4c9d6')
    for i in range(6): t = (6, 9, 5, 8, 10, 6.5)[i]; x = -17 + 7 * i; kubus((6.4, 5, t), (x, 16, t / 2), mat('gedung kota' + str(i), W[i], .85), .05); [kubus((.9, .1, 1.0), (x - 2.1 + 1.4 * k, 13.46, 1.6 + 1.9 * j), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02) for k in range(4) for j in range(int((t - 1) // 1.9))]
    [pohon(x, 9.6, .1, 1.25) for x in (-13, -6.5, 1.4, 13.5)]; _siang((.45, .55, -.7), 2.9, .8); kamera((-1.4, -14.8, 5.6), (-1.0, 2.2, 1.7), 37); return dict(terang=.05)
def s10i_beruang():
    """Beruang kutub di bongkah es kecil, dikelilingi laut terbuka."""
    _laut('#1f5f86', 0, -.35); _bongkah(0, 0, 0, 4.0, 4, .7); _beruang((-.5, -.1, .42), -.5, .98); a = random.Random(6)
    for i in range(26):
        x, y = a.uniform(-24, 24), a.uniform(3, 42); r = a.uniform(.5, 1.9)
        if abs(x) > 5.5 or y > 9: _bongkah(x, y, -.12, r, i + 10, .4)
    [_bongkah(x, y, -.15, r, i + 50, .35) for i, (x, y, r) in enumerate(((-6.6, -2.6, 1.0), (6.4, -1.6, 1.4), (5.0, -4.0, .6), (-8.8, 1.2, 1.3)))]; [bola(1, (x, 62, -.5), mat('gunung es', '#dcecf5', .6, benjol=.5, frek=.6, jarak=.3), (r, 3, t), 48, goyang=.35, frek=1.6) for x, r, t in ((-17, 7, 5.5), (13, 9, 4.2), (28, 6, 6))]
    langit([(-1, '#8fa9b8'), (0, '#fbe9d2'), (.25, '#bcd9ea'), (1, '#6ea3cf')], .8); matahari((.6, .45, -.45), 3.0, '#ffeccf', 2.5); kamera((.4, -13.4, 3.6), (.3, 0, 1.5), 40); return dict(terang=.05)
def s10i_karang():
    """Terumbu karang: sebagian masih berwarna, sebagian sudah memutih."""
    kubus((80, 50, .4), (0, 12, -.2), mat('pasir laut', '#d9cda2', .95, ragam=.3, frek=1.5, benjol=.4, gelap='#b9ab80'), .1); W = ('#e2703a', '#c2489a', '#e0a52e', '#7a55c2', '#3f9f7a'); a = random.Random(9); b = mat('batu karang', '#7c7466', .95, benjol=.8, frek=3, jarak=.15, ragam=.5)
    [bola(r, (x, y, 0), b, (1.4, 1.1, .6), 32, goyang=.3) for x, y, r in ((-6, 2.6, 2.1), (-2.4, 3.6, 1.7), (3.2, 3.2, 2.0), (7.4, 2.6, 2.1), (.6, 6, 2.2))]
    for i, (x, y, z, s_) in enumerate(((-7.4, 1.2, .7, .85), (-5.3, .6, .4, 1.0), (-3.2, 2.2, .6, .95), (-6.4, 4.0, 1.2, 1.0), (-1.4, .4, .0, .7))): _karang(x, y, z, s_, W[i], i + 1)
    for i, (x, y, z, s_) in enumerate(((2.2, 1.6, .5, .95), (4.4, .5, .2, 1.05), (6.4, 1.8, .9, .95), (8.2, .6, .5, .85), (3.4, 4.2, 1.2, 1.0))): _karang(x, y, z, s_, '#f4f1e8', i + 11)
    _otak(-3.6, -1.6, .25, .8, '#a7b04a'); _otak(-8.0, -1.4, .2, .65, '#c98a4a'); _otak(6.6, -1.5, .25, .85, '#efece2'); _otak(2.0, -1.8, .2, .6, '#f1eee6')
    for n, x, y, z, s_, q in (('badut', -4.4, -1.2, 2.0, .42, 0), ('badut', -2.7, -.6, 2.7, .36, .3), ('ikan_kecil', -6.6, .2, 3.1, .42, 0), ('ikan_kecil', -1.0, 2.2, 3.5, .38, .2), ('ikan_kecil', -4.6, 3, 4.0, .36, 0), ('ikan_kecil', 5.4, 5, 4.2, .34, pi)): hewan(n, (x, y, z), s_, q)
    langit([(-1, '#14506e'), (0, '#2f8fb5'), (.5, '#6fc6dd'), (1, '#c8f0f5')], .85); matahari((.25, .35, -.9), 2.6, '#dff6ff', 4); lampu((-5, -9, 7), 420, 5, '#e8fbff', (-1, 0, 1)); kubus((90, .2, 40), (0, 26, 14), pijar('air jauh', '#2c86ab', .8), 0); kamera((0, -13.4, 3.3), (0, 0, 1.95), 38); return dict(terang=.05)
def s10i_sawah():
    """Satu bingkai, dua sawah: retak karena kering di kiri, terendam di kanan."""
    a = random.Random(12); t = mat('tanah retak', '#b58f62', .95, ragam=.4, frek=2, benjol=.4, gelap='#94714a'); kubus((40, 60, .3), (-20.3, 20, -.45), mat('celah', '#4a3424', 1), 0)
    for i in range(17):   # lempeng tanah retak: kisi yang titiknya digeser acak
        for j in range(36):
            K = lambda p, q: (-17.6 + 1.05 * p + .32 * sin(p * 12.9 + q * 78.2), -7 + 1.15 * q + .36 * sin(p * 39.3 + q * 11.1)); P = [K(i, j), K(i + 1, j), K(i + 1, j + 1), K(i, j + 1)]; c = Vector((sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4)); lempeng([tuple(c + (Vector(p) - c) * .92) for p in P], .3, t, (0, 0, -.2 + a.uniform(-.03, .03)), tumpul=.06)
    kr = '#b79a4c'; [_rumpun(-15.5 + 2.1 * i + a.uniform(-.4, .4), .5 + 3.0 * j, 5, 1.5, 20 * i + j, kr, .28) for i in range(8) for j in range(5)]
    kubus((40, 60, .3), (20.3, 20, -.28), mat('air genangan', '#8d8a6a', .06, lapis=1, benjol=.25, frek=2, jarak=.04), 0); [_rumpun(1.9 + 2.1 * i + a.uniform(-.3, .3), .2 + 2.6 * j, 6, 1.25, 300 + 20 * i + j, '#6fa544', .3) for i in range(8) for j in range(6)]
    kubus((.9, 60, .7), (0, 20, -.1), mat('pematang', '#8a6a45', .95, benjol=.5, frek=3, ragam=.4), .25); rumput(-.4, .4, -7, 18, 700, mat('rumput pematang', '#7f9a4a', .9, ragam=.4), (.15, .4), .22, .03)
    [bola(9, (x, 58, -3), mat('bukit jauh ' + w, w, .95, ragam=.3, frek=.5), (1.8, .6, r), 48, goyang=.15) for x, r, w in ((-26, .8, '#a8a26a'), (-9, .65, '#b3a870'), (12, .7, '#6f9a6a'), (29, .85, '#5f8c62'))]; [pohon(x, 20, 0, 1.6, w) for x, w in ((-14, '#a39a4a'), (-6, '#a8984a'), (7, '#5f9a4a'), (15, '#4f8f44'))]; [_awan(x, 56, z, s_, '#7f8a9c', i) for i, (x, z, s_) in enumerate(((9, 17, 4.5), (22, 19, 5.2), (33, 16, 4.6)))]
    bola(1.5, (-17, 70, 25), pijar('matahari', '#fff3c4', 9)); _siang((.4, .55, -.7), 2.9, .8); kamera((0, -13.8, 5.6), (0, 3, .9), 34); return dict(terang=.04)
def s10i_nyamuk():
    """Nyamuk di bibir ember berisi air, di pekarangan desa pegunungan."""
    kubus((60, 40, .3), (0, 12, -.15), mat('tanah desa', '#9a8a60', .95, ragam=.4, frek=2, benjol=.3, gelap='#7a6a44'), .02); b = mat('ember', '#3f8fc9', .35, lapis=.6); bubut([(0, 0), (1.9, 0), (2.3, 3.0), (2.42, 3.05), (2.42, 3.2), (2.2, 3.2), (1.8, .2), (0, .2)], b, (-2.4, 0, 0), seg=96); silinder(2.15, .05, (-2.4, 0, 2.62), mat('air ember', '#7fb3c0', .04, lapis=1, alfa=.92), .01); _nyamuk_bersayap((.35, -.55, 4.25), (.1, .15, .45), 1.05)
    a = random.Random(4); d = mat('daun gugur', '#8fae3f', .6); [bola(1, (-2.4 + a.uniform(-1.3, 1.3), a.uniform(-1.2, 1.2), 2.7), d, (.32, .16, .03), 16, (0, 0, a.uniform(0, 3))) for _ in range(5)]
    rumah(6.4, 9, 0, 6, 4.4, 3); rumah(-9.5, 13, 0, 5.4, 4, 2.8, '#dfe6e0', '#8f5a48'); [_gunung(x, 48, r, t, w, 0, i) for i, (x, r, t, w) in enumerate(((-19, 19, 15, '#5f8f62'), (9, 22, 20, '#6b9a72'), (32, 17, 13, '#7fa886')))]; [pohon(x, y, 0, s_) for x, y, s_ in ((11.5, 7, 1.6), (1.4, 14, 1.7), (-5.2, 11, 1.3))]; rumput(-9, 10, -2, 7, 1800, mat('rumput desa', '#86ac52', .9, ragam=.4), (.12, .4), 0, .03)
    [_awan(x, 44, z, s_, benih=i) for i, (x, z, s_) in enumerate(((-9, 12, 1.8), (17, 13, 2.2)))]; _siang((.45, .5, -.7), 3.0, .8); kamera((.2, -11.5, 4.9), (.2, 0, 3.0), 42, 3.4, (-.4, -.6, 4.2)); return dict(terang=.04)
def s10i_kaleng():
    """Kaleng semprot dan kulkas gaya tahun 1970-an."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja 70an', '#a8703f', '#6b4123', .5, 'X', .4, .3), .05); w = mat('dinding 70an', '#d9a441', .9); kubus((40, .4, 24), (0, 6.4, 9), w, 0)
    for i in range(-6, 7):
        for j in range(5): cincin_('#c2632f', i * 2.3, 6.15, 1.2 + 2.3 * j, .85); cincin_('#f0e2bd', i * 2.3, 6.13, 1.2 + 2.3 * j, .48)
    for i, (x, y, t, c, g_) in enumerate(((-5.4, .5, 3.4, '#c9402f', '#f0e2bd'), (-3.1, -.6, 2.9, '#2f8f8a', '#f2b01e'), (-.9, .5, 3.7, '#e07a2e', '#f7f1df'), (1.1, -.8, 2.7, '#7a4a9a', '#f0e2bd'))):
        silinder(.8, t, (x, y, 0), mat('kaleng ' + c, c, .3, lapis=.6, logam=.2), .06); [bubut([(.81, z), (.815, z + .02), (.815, z + h_), (.81, z + h_ + .02)], mat('pita ' + g_, g_, .4, lapis=.4), (x, y, 0), seg=64, tutup=False) for z, h_ in ((t * .3, .5), (t * .62, .18))]; bubut([(.8, t), (.55, t + .3), (.3, t + .38), (0, t + .38)], mat('logam kaleng', '#c9ced6', .2, logam=1), (x, y, 0)); silinder(.24, .36, (x, y, t + .36), mat('tombol semprot', '#f4f4f0', .4), .06)
    s_ = bubut([(.04, 0), (.9, 2.6)], nyala_bahan('kabut', '#ffffff', .8, .5, 1.1), (-1.15, .2, 4.25), seg=48, rot=(0, -1.35, 0), tutup=False); s_.visible_shadow = False; k = mat('kulkas 70an', '#8fae7a', .3, lapis=.7); kr = mat('krom 70an', '#d3d8de', .15, logam=1); kubus((4.2, 3.0, 8.6), (6.4, 3.0, 4.3), k, .45, seg=6); kubus((4.24, .1, .1), (6.4, 1.52, 6.0), kr, .02); [antara((4.8, 1.2, a_), (4.8, 1.2, b_), .11, kr) for a_, b_ in ((6.5, 7.6), (3.6, 5.4))]
    langit([(-1, '#8a7a6a'), (0, '#ffe9d0'), (1, '#fff6e8')], .45); lampu((-6, -7, 9), 1050, 3, '#fff0d8', (0, 0, 2)); lampu((8, -6, 6), 260, 4, '#dbe8ff', (2, 0, 2)); kamera((.5, -14.2, 4.6), (.6, 0, 2.95), 40); return dict(terang=.08)
def cincin_(w, x, y, z, r): return pipa([(x + r * cos(2 * pi * i / 24), y, z + r * sin(2 * pi * i / 24)) for i in range(24)], .13, mat('motif ' + w, w, .9), siklik=True)
def s10i_kota():
    """Kota pesisir dengan bakau, tanggul, panel surya di atap, dan kincir angin."""
    _laut('#3f93bd', -46, -.35); kubus((90, 60, 1.0), (0, 31, -.5), mat('daratan kota', '#93ba6c', .95, ragam=.35, frek=.8, gelap='#73994f'), .1); tg = mat('tanggul', '#c3c5c4', .9, benjol=.25, frek=5); kubus((26, .9, 1.2), (8.6, 1.6, .5), tg, .15); kubus((26, 1.9, .5), (8.6, 1.4, .1), tg, .12)
    a = random.Random(7); [_bakau(-14 + 1.45 * i + a.uniform(-.3, .3), y + a.uniform(-.4, .4), -.4, a.uniform(.85, 1.15), 10 * i + j) for i in range(7) for j, y in enumerate((-1.6, .2, 1.8))]
    W = (('#f3e7d3', '#c25d3c'), ('#dfe6ea', '#7a4a3c'), ('#f0dcc0', '#b5583c'), ('#e6ecdd', '#8f5a48'))
    for i, (x, y) in enumerate(((-9.4, 7), (-2.6, 6.4), (4.4, 7), (11.4, 6.4), (-6, 13.5), (1.4, 13.5), (8.4, 14), (15.5, 13))):
        d, at = W[i % 4]; rumah(x, y, 0, 5.2, 4.0, 2.7, d, at)
        for j in range(2): e, _ = _panel((1.8, 1.2)); e.location = (x - 1.05 + 2.1 * j, y - 1.35, 3.75); e.rotation_euler = (.62, 0, 0)
    for i, (x, t) in enumerate(((-13, 7), (-7.6, 9.5), (4.6, 8.2), (11, 11), (17.5, 8))): kubus((4, 4, t), (x, 23, t / 2), mat('gedung jauh' + str(i), ('#c7d3da', '#d9c7b0', '#b9c7d6', '#d6d9dc', '#cdbfae')[i], .8), .05); [kubus((.7, .1, .8), (x - 1.2 + 1.2 * k, 20.96, 4.2 + 1.7 * j), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02) for k in range(3) for j in range(int((t - 4) // 1.7))]
    [_kincir((x, 33, 1), 10, 4.8, p, .2, 1.0) for x, p in ((-21, .3), (-1.5, 1.0), (23, .6))]; [pohon(x, y, 0, s_) for x, y, s_ in ((.9, 9.5, 1.2), (7.9, 9.5, 1.2), (-12.8, 10.5, 1.4), (15.4, 8.5, 1.3), (-2.4, 17, 1.4))]; [_awan(x, 80, z, s_, benih=i) for i, (x, z, s_) in enumerate(((-30, 27, 4), (12, 31, 4.6), (36, 25, 3.8)))]; _siang((.45, .55, -.7), 3.0, .8); kamera((0, -20.5, 9.8), (0, 5, 2.6), 35); return dict(terang=.04)

# ---------- cerita ----------
def _termometer(p, q, w='#f4f6f8', isi=.6):
    p, q = Vector(p), Vector(q); antara(tuple(p), tuple(q), .085, mat('termometer', w, .2, lapis=.8)); d = (q - p); antara(tuple(p + Vector((0, -.08, 0))), tuple(p + d * isi + Vector((0, -.08, 0))), .035, mat('raksa merah', '#d8362b', .3)); bola(.14, tuple(p), mat('raksa merah', '#d8362b', .3))
def s10i_cerita_1856():
    """Dua tabung kaca berisi termometer di ambang jendela yang disinari Matahari, dan pompa udara."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kuno', '#8a5f3e', '#5f3d26', .5, 'X', .45, .3), .05); kubus((40, .4, 24), (0, 5.4, 9), mat('dinding kuno', '#a98f73', .95), 0); kubus((8.6, .3, 6.4), (-1.6, 5.2, 6.2), pijar('langit jendela', '#cfe6f5', 1.5), 0); ks = mat('kusen kuno', '#efe7d6', .6); [kubus((.35, .5, 6.8), (x, 5.05, 6.2), ks, .04) for x in (-6.0, -1.6, 2.8)]; [kubus((9.2, .5, .35), (-1.6, 5.05, z), ks, .04) for z in (2.9, 6.2, 9.5)]
    k = kaca_jernih(); g_ = mat('kuningan', '#c9a04c', .25, logam=1)
    for x, isi in ((-4.0, .42), (-.6, .78)): silinder(1.15, .25, (x, 0, 0), g_, .06); wadah(1.0, 4.4, .06, k, (x, 0, .2), bulat=.2); silinder(1.08, .25, (x, 0, 4.55), g_, .06); [_termometer((x + s_, -.1, .75), (x + s_ * 1.1, -.1, 4.2), isi=isi) for s_ in (-.4, .4)]
    with Kumpul() as p: kubus((2.6, 1.6, .4), (0, 0, .2), kayu('kaki pompa', '#6d4527', '#3f2716', 1), .08); silinder(.55, 2.6, (0, 0, .4), g_, .06); antara((0, 0, 2.9), (0, 0, 4.1), .1, mat('batang pompa', '#c9ced6', .2, logam=1)); antara((-.75, 0, 4.1), (.75, 0, 4.1), .14, kayu('gagang pompa', '#6d4527', '#3f2716', 1))
    induk(p.isi, (3.9, .2, 0), (0, 0, -.2)); pipa([(3.4, .1, .75), (2.6, -.3, .25), (1.4, -.4, .2), (.5, 0, .3)], .09, mat('selang', '#5f3f33', .6)); langit([(-1, '#5a4a3a'), (0, '#c9b08d'), (1, '#f0e4cc')], .4); matahari((.55, -.6, -.6), .01); lampu((-7, 2, 9), 1700, 1.2, '#ffe6ac', (-1.6, 0, 1.6)); lampu((6, -7, 5), 260, 4, '#dbe8ff', (0, 0, 2)); kamera((.2, -13.6, 4.7), (.1, 0, 2.5), 44); return dict(terang=.14)
def s10i_cerita_1859():
    """Tabung panjang berisi gas, sumber panas di satu ujung, dan pengukur panas di ujung lain."""
    kubus((40, 30, .4), (0, 4, -.2), kayu('meja kuno', '#8a5f3e', '#5f3d26', .5, 'X', .45, .3), .05); layar('#5d4a3a', 40, 9, 20, 3, -.2, mat('dinding lab kuno', '#6f7f78', .95)); g_ = mat('kuningan', '#c9a04c', .25, logam=1); b = kayu('penyangga', '#6d4527', '#3f2716', 1); _tabung_baring(-2.9, 2.9, 0, 2.5, .72, g_); [_tabung_baring(x - .15, x + .15, 0, 2.5, .9, g_) for x in (-2.9, 0, 2.9)]; [kubus((.5, 1.3, 1.8), (x, 0, .9), b, .06) for x in (-1.9, 1.9)]; pipa([(0, 0, 3.2), (0, 0, 4.2), (.6, .2, 4.7), (1.6, .8, 4.6)], .11, g_); bola(.2, (0, 0, 3.6), g_)
    kubus((1.3, 1.3, 1.5), (-4.5, 0, 2.5), mat('kubus panas', '#2b2b32', .5, logam=.5), .06); antara((-4.5, 0, 0), (-4.5, 0, 1.75), .1, g_); _api(-4.5, 0, .9, 1.0, 3, 5); silinder(.5, .85, (-4.5, 0, 0), mat('lampu spiritus', '#9fb6c9', .1, lapis=1), .1); bubut([(.1, 0), (.75, 1.1)], g_, (3.4, 0, 2.5), rot=(0, -pi / 2, 0), tutup=False).rotation_euler = (0, pi / 2 + pi, 0); kubus((.7, .7, .7), (3.9, 0, 2.5), mat('termopil', '#3b4250', .4, logam=.4), .06); antara((3.9, 0, 0), (3.9, 0, 2.15), .1, g_)
    with Kumpul() as g: silinder(1.0, .35, (0, 0, 0), b, .06); silinder(.9, .1, (0, 0, .35), mat('muka ukur', '#f7f1df', .7), .02); [antara((.68 * cos(q), .68 * sin(q), .47), (.82 * cos(q), .82 * sin(q), .47), .02, mat('garis ukur', '#2b2f38', .6), seg=8) for q in [rad(30 * i) for i in range(12)]]; antara((-.5, -.3, .5), (.62, .38, .5), .035, mat('jarum ukur', '#b3261c', .4), .012)
    induk(g.isi, (5.0, -2.2, 0), (.0, 0, 0)); kw = mat('kawat tembaga', '#c9762c', .3, logam=1); [pipa([(4.2, s_, 2.4), (5.0, s_ - .4, 1.6), (5.4 + s_, -1.0, .2)], .045, kw) for s_ in (-.15, .15)]; langit([(-1, '#4a3a2c'), (0, '#8a7a64'), (1, '#e8d9bd')], .45); lampu((-6, -6, 9), 950, 2.5, '#ffe9c0', (0, 0, 1.8)); lampu((7, -6, 6), 240, 4, '#dbe8ff', (1, 0, 1.6)); kamera((.3, -14.6, 5.4), (.2, -.2, 2.15), 44); return dict(terang=.15)
def s10i_cerita_1958():
    """Pos pengamatan putih di lereng gunung api yang gersang, di atas lapisan awan."""
    lembar(lambda u, v: ((u - .5) * 70, -9 + 40 * v, 1.1 * sin(u * 7) * v + .5 * sin(u * 23 + v * 9) * v + 3.2 * v ** 1.5 * (1 - .8 * u) - .2), 120, 70, mat('lava', '#5a4a45', .95, ragam=.6, frek=.8, benjol=.9, jarak=.2, gelap='#33292a'), sudut=0); p = mat('dinding pos', '#f3f5f6', .6); b_ = mat('atap pos', '#5f8fb5', .5); kubus((5.4, 3.2, 2.2), (-1.8, 1.5, 1.2), p, .06); kubus((5.8, 3.6, .22), (-1.8, 1.5, 2.4), b_, .05); [kubus((.9, .1, .75), (-3.3 + 1.5 * i, -.12, 1.45), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02) for i in range(3)]
    k = mat('rangka menara', '#c9ced6', .3, logam=.8); [antara((4.0 + x, 1.6 + y, 0), (4.0 + x * .4, 1.6 + y * .4, 8.2), .07, k) for x in (-.9, .9) for y in (-.9, .9)]
    for j in range(6):
        z, c = 1.3 * j + .4, .9 * (1 - .6 * (1.3 * j + .4) / 8.2); c2 = .9 * (1 - .6 * (1.3 * j + 1.7) / 8.2); [antara((4.0 - s_ * c, 1.6 - c, z), (4.0 + s_ * c2, 1.6 - c2, z + 1.3), .035, k) for s_ in (-1, 1)]; antara((4.0 - c, 1.6 - c, z), (4.0 + c, 1.6 - c, z), .045, k)
    pipa([(4.0, .9, 8.4), (3.9, .6, 5), (2.4, .4, 2.9), (.9, .8, 2.5)], .06, mat('selang udara', '#e07a2e', .5)); silinder(1.0, 1.6, (-6.6, 2.2, 0), p, .05); bola(1.02, (-6.6, 2.2, 1.6), mat('kubah pos', '#dfe5ea', .3, logam=.6), (1, 1, .9), 48); a = random.Random(5); [bola(a.uniform(.1, .5), (a.uniform(-12, 12), a.uniform(-6, 0), a.uniform(-.1, .1)), mat('batu lava', '#463a38', .95, benjol=.6, frek=4), (1.1, 1, .7), 16, goyang=.35) for _ in range(60)]
    [_awan(-36 + 9 * i, 62 + 5 * (i % 2), -1.5 + .8 * (i % 3), 4.8, '#f4f7fb', i) for i in range(9)]; langit([(-1, '#c9d6e2'), (0, '#eaf3fa'), (.3, '#7fb7e6'), (1, '#2f6fbd')], .75); matahari((.5, .5, -.65), 3.2, '#fff3df', 1.5); kamera((.4, -14.5, 3.8), (0, 0, 3.2), 40); return dict(terang=.02)

# ---------- benda dan latar untuk alat ----------
def s10i_bumi_darat():
    """Potongan daratan dan laut untuk alat selimut, 360 x 60."""
    kubus((35.8, 3, 2.0), (0, .3, -2.0), _potongan(), .15); kubus((22, 3.1, .5), (-6.8, .3, -.9), _tanah(), .15); kubus((13.4, 3.05, .5), (11.1, .3, -.98), mat('air iklim', '#3f93c9', .08, lapis=1, benjol=.3, frek=2), .1); _rumah_mini(-11.5, .6, -.7, .55); [pohon(x, .4, -.7, s_) for x, s_ in ((-16.2, .95), (-14.4, .8), (-7.6, 1.0), (-5.6, .85), (2.6, .9))]; bubut([(0, 0), (.42, 0), (.34, 2.4), (.24, 2.4)], mat('cerobong iklim', '#c9c3b8', .8), (-1.2, .4, -.7)); kubus((2.0, 1.4, 1.1), (.5, .4, -.15), mat('pabrik iklim', '#a9b3bf', .7), .05); _cahaya_gambar(2.6); kamera_datar(36, 5); return dict(tembus=True)
def s10i_neraca():
    """Kota dan pabrik, lahan yang dibuka, hutan, lalu laut, untuk alat karbon, 360 x 90."""
    kubus((26.6, 3, 1.6), (-4.6, .3, -3.6), _potongan(), .15); kubus((26.7, 3.1, .5), (-4.6, .3, -2.7), _tanah(), .15); kubus((9.0, 3.0, 1.9), (13.4, .3, -3.45), mat('air iklim', '#3f93c9', .08, lapis=1, benjol=.3, frek=2), .12)
    for x, t, w in ((-17.0, 3.4, '#c7d3da'), (-15.4, 4.6, '#d9c7b0')): kubus((1.4, 1.4, t), (x, .5, -2.5 + t / 2), mat('gedung mini ' + w, w, .8), .05); [kubus((.3, .06, .35), (x - .35 + .7 * i, -.22, -1.9 + .75 * j), mat('jendela siang', '#5f9ab8', .2), 0) for i in range(2) for j in range(int(t / .85))]
    kubus((2.6, 1.6, 1.5), (-12.8, .4, -1.75), mat('pabrik iklim', '#a9b3bf', .7), .05); [bubut([(0, 0), (.34, 0), (.26, 3.4), (.16, 3.4)], mat('cerobong iklim', '#c9c3b8', .8), (x, .5, -1.0)) for x in (-13.4, -12.2)]
    ar = mat('arang kayu', '#2b2523', .9); [antara((x, .3, -2.5), (x + .1, .3, -2.5 + t), .16, ar, .12, 14) for x, t in ((-8.8, .7), (-7.9, 1.3), (-7.0, .6), (-6.0, .9))]; _api(-7.4, -.2, -2.5, 1.5, 4, 6); [pohon(x, y, -2.5, s_) for x, y, s_ in ((-2.8, .5, 1.25), (-.7, .1, 1.45), (1.5, .5, 1.3), (3.6, .1, 1.5), (5.7, .5, 1.3), (7.4, .2, 1.05))]; hewan('ikan_kecil', (14.6, -1.4, -4.2), .4, 0); _cahaya_gambar(2.6); kamera_datar(36, 5); return dict(tembus=True)
def s10i_pasifik():
    """Penampang Samudra Pasifik: Indonesia di kiri, Amerika Selatan di kanan, 360 x 200. Airnya digambar kode."""
    t = _potongan(); h = _tanah(); profil([(-18, -9.9), (-10.2, -9.9), (-11.4, -2.6), (-12.2, .7), (-18, .7)], 3, t, .4, .12); profil([(-18, .5), (-12.0, .5), (-12.4, 1.2), (-18, 1.2)], 3.1, h, .4, .1); profil([(12.2, -9.9), (18, -9.9), (18, .7), (14.2, .7), (13.4, -2.6)], 3, _potongan(), .4, .12); profil([(14.0, .5), (18, .5), (18, 1.2), (14.4, 1.2)], 3.1, mat('gurun pantai', '#cda868', .95, ragam=.3), .4, .1); kubus((24.8, 2.6, .8), (0, .4, -9.6), t, .1)
    lembar(lambda u, v: (-16.4 + 2.0 * (1 - v) * cos(2 * pi * u), .8 + 1.2 * (1 - v) * sin(2 * pi * u), 1.1 + 3.4 * v ** 1.3), 60, 20, mat('gunung mini', '#6f8f62', .95, ragam=.5, frek=1.2, gelap='#54604a', benjol=.4), sudut=0); [pohon(x, -.2, 1.1, s_) for x, s_ in ((-14.3, .62), (-13.2, .55))]; [bola(1, (x, 1.0, 1.0), mat('andes', '#a58e74', .95, ragam=.6, frek=1.2, benjol=.5, gelap='#7f6a56'), (1.5, 1, z), 40, goyang=.25) for x, z in ((16.2, 3.6), (17.6, 2.8))]; _cahaya_gambar(2.6); kamera_datar(36, 4); return dict(tembus=True)
def s10i_awan():
    """Awan hujan, 120 x 60."""
    a = random.Random(2); m = mat('awan hujan', '#9aa6ba', 1, sss=.2); [bola(r, (x, a.uniform(-.3, .3), z), m, (1.1, .8, .85), 40, goyang=.1) for x, z, r in ((-3.6, -.7, 1.3), (-2.0, .3, 1.7), (0, .8, 2.0), (2.0, .3, 1.7), (3.7, -.7, 1.3), (-1.0, -.9, 1.5), (1.2, -.9, 1.5))]; _cahaya_gambar(2.8); kamera_datar(12, 4); return dict(tembus=True)
def s10i_lereng():
    """Lereng gunung dengan empat desa di 500, 1.000, 1.400, dan 1.800 m, 360 x 240. Tinggi h m ada di x = -12 + 24h/2000, z = -9 + 17h/2000."""
    X = lambda q: -12 + 24 * q / 2000; Z = lambda q: -9 + 17 * q / 2000; D = (500, 1000, 1400, 1800); P = [(-18, -11.6), (18, -11.6), (18, 9.6), (13.6, 9.6), (12.4, 8.3)]
    for q in reversed(D): P += [(X(q) + 1.5, Z(q) + (1.06 if q < 1800 else .7)), (X(q) + 1.3, Z(q)), (X(q) - 1.3, Z(q)), (X(q) - 1.5, Z(q) - 1.06)]
    P += [(-12, -9), (-18, -9)]; profil(P, 3.2, mat('lereng iklim', '#8a7654', .95, ragam=.5, frek=1.1, benjol=.4, gelap='#66563c'), .5, .06)
    T = [p for p in P[4:]]; h = _tanah()
    for (x0, z0), (x1, z1) in zip(T, T[1:]):
        L = math.hypot(x1 - x0, z1 - z0); kubus((L + .1, 3.4, .38), ((x0 + x1) / 2, .45, (z0 + z1) / 2), h, .1, (0, -math.atan2(z1 - z0, x1 - x0), 0))
    kubus((2.6, 3.42, .42), (-16.6, .42, -9.0), mat('air iklim', '#3f93c9', .08, lapis=1), .08); [_rumah_mini(X(q) + dx, .3 + dy, Z(q) + .15, .25, w, at) for q in D for dx, dy, w, at in ((-.62, 0, '#f3e7d3', '#c25d3c'), (.72, .1, '#dfe6ea', '#a34a34'))]; [pohon(X(q), .5, Z(q) + .1, .5) for q in (120, 250, 720, 1210, 1600)]; pohon(16.2, .4, 9.6, .7); _cahaya_gambar(2.6); kamera_datar(36, 4); return dict(tembus=True)
def s10i_pantai():
    """Rumah di tepi laut untuk alat rob, 360 x 200. 1 m = 3 satuan; muka laut awal z = -5, tanah 0,5 m, lantai rumah 1 m di atasnya."""
    profil([(-18, -9.9), (18, -9.9), (18, -3.5), (-5.5, -3.5), (-9.5, -5.2), (-18, -8.4)], 3, mat('pasir iklim', '#c9ab72', .95, ragam=.4, frek=1.4, benjol=.3, gelap='#a98a55'), .4, .1); kubus((19, 3.1, .3), (8.4, .4, -3.55), _tanah(), .1); kubus((9.4, 2.8, 1.5), (5.2, .4, -2.75), mat('fondasi', '#b3aca0', .9, benjol=.2, frek=5), .06); kubus((8.4, 2.4, 7.4), (5.2, .5, 1.7), mat('dinding pantai', '#f3e7d3', .85), .05); k = mat('kusen', '#ffffff', .6)
    kubus((1.9, .1, 5.4), (5.2, -.74, .72), kayu('pintu', '#8a5a38', '#5d3a22', arah='Z'), .04); [(kubus((1.9, .1, 2.3), (x, -.72, 2.2), k, .03), kubus((1.6, .12, 2.0), (x, -.75, 2.2), mat('jendela siang', '#8fc1d8', .1, lapis=.7), .02), kubus((.1, .16, 2.0), (x, -.77, 2.2), k, 0)) for x in (2.6, 7.8)]; profil([(0, 5.2), (10.4, 5.2), (8.6, 8.4), (1.8, 8.4)], 3.4, mat('atap pantai', '#c25d3c', .7, ragam=.4, frek2=3), .4, .1); _bakau(-12.6, .4, -7.6, 1.0, 2); pohon(13.4, .4, -3.5, 2.0); _cahaya_gambar(2.6); kamera_datar(36, 4); return dict(tembus=True)
def s10i_karang_tiga():
    """Karang sehat, memutih, dan mati; 3 kotak 120 x 100."""
    b = mat('batu karang', '#7c7466', .95, benjol=.8, frek=3, jarak=.15, ragam=.5)
    for i, w in enumerate((('#e2703a', '#c2489a', '#a7b04a'), ('#f6f3ea',) * 3, ('#7d7a5c', '#6f7158', '#77745a'))): x = -12 + 12 * i; bola(2.0, (x, .5, -4.1), b, (2.3, 1, .55), 40, goyang=.2); _karang(x - 1.9, .2, -3.5, 1.05, w[0], 3); _karang(x + 2.1, .4, -3.5, .98, w[1], 6); _otak(x + .1, -1.0, -3.3, .95, w[2])
    _cahaya_gambar(2.6); kamera_datar(36, 8); return dict(tembus=True)
def s10i_laut_gelap():
    """Laut gelap dari atas miring, alas untuk alat es, 360 x 200."""
    kubus((80, 80, .3), (0, 0, -.15), mat('laut kutub', '#174a6b', .3, lapis=.35, benjol=.8, frek=1.1, jarak=.1, ragam=.3, gelap='#10384f'), 0); langit([(-1, '#6b8296'), (0, '#cfe0ea'), (1, '#dfeaf2')], .7); matahari((.5, .6, -.75), 2.2, '#fff0dc', 5); kamera_datar(36, 62); return {}
def s10i_bongkah():
    """Satu bongkah es dilihat miring dari atas, 100 x 80."""
    _bongkah(0, 0, 0, 4.3, 4, 1.0); langit([(-1, '#8fb0c4'), (0, '#dfeaf2'), (1, '#ffffff')], .8); matahari((.5, .6, -.75), 3.4, '#fff3e0', 5); kamera_datar(10.6, 62); return dict(tembus=True, terang=.25)
def s10i_aksi():
    """Delapan rencana kota: panel surya, bus listrik, hutan kota, kompos; bakau, tanggul, kolam penampung hujan, sirene peringatan; 8 kotak 60 x 60."""
    X = [-21 + 6 * i for i in range(8)]; h = _tanah(); alas = lambda x, m=None: silinder(2.6, .5, (x, 0, -2.5), m or h, .15); k = mat('besi iklim', '#5a6472', .4, logam=.5)
    x = X[0]; alas(x); antara((x, .2, -2.0), (x, .2, -.2), .2, k); e, _ = _panel((4.4, 3.0), kol=4, bar=3); e.location = (x, 0, .4); e.rotation_euler = (.95, 0, 0)
    x = X[1]; alas(x, mat('aspal mini', '#6b717c', .9)); b = mat('badan bus', '#2f9e8a', .3, lapis=.7); kubus((4.9, 1.7, 2.5), (x, 0, -.25), b, .3); kubus((4.4, 1.74, .85), (x, 0, .35), mat('kaca bus', '#26384f', .1, lapis=1), .1); [silinder(.46, .3, (x + u, -.72, -1.5), mat('ban mini', '#22252d', .8), .06, (pi / 2, 0, 0)) for u in (-1.5, 1.5)]; lempeng([(.35, .7), (-.4, -.05), (0, -.05), (-.3, -.75), (.45, .1), (.05, .1)], .08, mat('petir bus', '#f7cf4a', .4), (x, -.9, -.75), (pi / 2, 0, 0), tumpul=.02)
    x = X[2]; alas(x); [pohon(x + u, v, -2.1, s_) for u, v, s_ in ((-1.2, .3, 1.15), (1.2, .3, 1.1), (0, -.5, 1.4))]
    x = X[3]; alas(x); kb = kayu('kayu kompos', '#a9764a', '#7a5030', 1); [kubus((3.6, .16, .55), (x, -1.0, -1.6 + .68 * i), kb, .05) for i in range(3)]; [kubus((.16, 2.0, .55), (x + s_ * 1.75, 0, -1.6 + .68 * i), kb, .05) for i in range(3) for s_ in (-1, 1)]; bola(1.5, (x, 0, .05), mat('isi kompos', '#5f4427', .95, benjol=.9, frek=5, jarak=.12), (1.08, .6, .65), 40, goyang=.2); pipa([(x, 0, .8), (x, 0, 1.6)], .09, mat('tunas mini', '#6fb344', .5)); [bola(1, (x + s_ * .5, 0, 1.85), mat('tunas mini', '#6fb344', .5), (.55, .12, .26), 20, (0, s_ * -.5, 0)) for s_ in (-1, 1)]
    x = X[4]; alas(x, mat('air iklim', '#3f93c9', .08, lapis=1)); [_bakau(x + u, v, -2.0, s_, i) for i, (u, v, s_) in enumerate(((-1.1, .2, 1.25), (1.1, .3, 1.2), (0, -.6, 1.4)))]
    x = X[5]; alas(x, mat('air iklim', '#3f93c9', .08, lapis=1)); profil([(x - 1.0, -2.0), (x + 2.3, -2.0), (x + 1.4, 1.2), (x + .4, 1.2)], 3.0, mat('beton mini', '#bfc3c4', .9, benjol=.2, frek=4), 0, .1); [bola(.42, (x - 1.2 + .5 * i, -1.0 + .1 * (i % 2), -1.75), mat('batu tanggul', '#8d8a84', .95), goyang=.3, seg=18) for i in range(3)]
    x = X[6]; alas(x); bubut([(2.0, .3), (2.2, .4), (2.25, .15), (1.7, -.3), (0, -.35)], mat('tepi kolam', '#c9c3b4', .9), (x, 0, -1.9)); silinder(1.95, .1, (x, 0, -1.75), mat('air iklim', '#3f93c9', .08, lapis=1), .02); [bola(.8, (x - 1.0 + .85 * i, .4, 1.4 + .25 * (i == 1)), mat('awan mini', '#a9b4c6', .95), (1, .7, .75), 28) for i in range(3)]; [antara((x - 1.2 + .6 * i, .2, .5 - .2 * (i % 2)), (x - 1.3 + .6 * i, .2, -.1 - .2 * (i % 2)), .06, mat('tetes mini', '#3f8fd6', .2, lapis=.8)) for i in range(5)]
    x = X[7]; alas(x); antara((x, .1, -2.0), (x, .1, 1.2), .15, k); [bubut([(.12, 0), (.25, .5), (.95, 1.35), (1.0, 1.35), (.3, .45)], mat('corong sirene', '#e2574a', .35, lapis=.6), (x, 0, 1.4), seg=40, rot=(0, s_ * pi / 2, 0), tutup=False) for s_ in (-1, 1)]; kubus((.6, .6, .7), (x, 0, 1.4), k, .08)
    for o in kol.objects: o.visible_glossy = False
    _cahaya_gambar(2.5); kamera_datar(48, 8); return dict(tembus=True)
def s10i_molekul():
    """O2, CO2, H2O, O3, ClO, Cl, dan O; 7 kotak 60 x 40."""
    for i, m in enumerate((MOLEKUL['O2'], MOLEKUL['CO2'], MOLEKUL['H2O'], MOLEKUL['O3'], [('Cl', -.72, 0), ('O', .86, 0)], [('Cl', 0, 0)], [('O', 0, 0)])): _molekul_gambar(m, (-18 + 6 * i, 0, 0))
    _cahaya_gambar(2.6); kamera_datar(42, 0); return dict(tembus=True)
def s10i_bahan_bakar():
    """Heptana, pentana, dan etanol; 3 kotak 130 x 40."""
    for i, m in enumerate((_alkana(7), _alkana(5), MOLEKUL['C2H5OH'])): _molekul_gambar(m, (-13 + 13 * i, 0, 0))
    _cahaya_gambar(2.6); kamera_datar(39, 0); return dict(tembus=True)
