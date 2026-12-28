"""Benda untuk alat dan latar diagram IPA 5 Kelas 7 (Karakteristik dan Klasifikasi Makhluk Hidup). Awalan mh7_. Satu satuan = 10 satuan SVG; semua latarnya tembus."""
from math import hypot, atan2, sqrt, exp
from kit import *
import kit_sma, fauna
from bentuk_organik import lebur, lubangi, belah
from fauna import hewan
from adegan_gerak import kapsul, profil, cakram, cincin, _selesai
from adegan_gelombang8 import _terang, _cerah
from adegan_campuran8 import _acak, _butiran, _gundukan, _lengkung, _besi, _keramik
from adegan_kesebangunan import lempeng
from adegan_tanah8 import _pembuluh, _mw, _jala_np, _medan, _halus3, _garis, _daunan, _bantal_lumut, _paku, _cacing_utuh, _rumput, _badan, _aduk, _de, _gumpal, _semut, _jagung, _pasang_daun
from adegan_ekologi7 import _siput, _laba, _katak, _belalang, _ikan
from adegan_ilmiah7_alat import _penyu
from adegan_hidup7 import _robot, _biji_hijau, _mikroskop7, _bawang, _kumbang, _paramecium, _ameba, _euglena, _spirogyra, _diatom, _basil_, _bening7, _iris_roti, _bercak_jamur, _sisir_pisang, _pepaya7, _lipan, _lumut_sporofit

V = Vector
MERAH, KUNING, BIRU, HIJAU, JINGGA, UNGU, TINTA = '#d9493a', '#f2b632', '#2f62d9', '#2f9d5c', '#ee8a24', '#7a4fc4', '#17223c'

def _kisi(daftar, kolom, w, h, miring=12, dasar=1.0):
    """Lembar gambar kecil: daftar fungsi yang masing-masing membuat benda di titik nol (alasnya z = 0, muka ke -y), disusun `kolom` per baris di petak w x h satuan."""
    n = -(-len(daftar) // kolom); k = cos(rad(miring))
    for i, f in enumerate(daftar):
        if f is None: continue
        with Kumpul() as g: f()
        induk(g.isi, (-kolom * w / 2 + w * (i % kolom + .5), 0, (n * h / 2 - h * (i // kolom + 1) + dasar) / k))
    return _selesai(kolom * w, miring, (0, 0, 0), .10)
def _pot(r=2.0, h=2.6, w='#c4643a', tanah=True):
    """Pot tanah liat berdiri di titik nol, bibirnya di z = h."""
    m = mat('pot ' + w, w, .8, benjol=.2, frek=8); bubut([(0, 0), (r * .70, 0), (r * .74, .08), (r * .92, h * .74), (r * 1.06, h * .76), (r * 1.08, h * .98), (r * 1.0, h), (r * .92, h * .97), (r * .90, h * .80), (0, h * .80)], m, seg=72)
    if tanah: silinder(r * .92, .2, (0, 0, h * .80), mat('tanah pot', '#4a3524', .97, benjol=1, frek=9, jarak=.08), .05, seg=56)

# ---------- pelajaran 1: uji lima benda ----------
def _putri(n=5, tutup=False, bunga=0, b=1, H=5.4):
    """Putri malu di pot kecil: daunnya menyirip dua kali. tutup: anak daunnya terlipat dan tangkainya terkulai."""
    a = _acak(b); _pot(1.75, 2.4); S, D = [], []; z0 = 2.0; c1, c2 = warna('#8a4a3a'), warna('#a8794a'); B = _halus3([(0, 0, z0), (.25, 0, z0 + H * .35), (-.15, 0, z0 + H * .72), (.20, 0, z0 + H)], 10); S.append(([tuple(p) for p in B], [.13 - .06 * i / (len(B) - 1) for i in range(len(B))], c1, warna('#7f9a4a')))
    for i in range(n):
        t = .30 + .66 * i / max(1, n - 1); p = B[min(len(B) - 1, int(t * (len(B) - 1)))]; q = pi * (i % 2) + a.uniform(-.35, .35); e = V((cos(q), sin(q) * .5, 0)).normalized(); L = 2.25 * (1.1 - .35 * t); naik = -.85 if tutup else .42
        T = _halus3([tuple(p), tuple(p + e * L * .5 + V((0, 0, L * .5 * (naik + (.55 if tutup else .25))))), tuple(p + e * L * (.82 if tutup else 1) + V((0, 0, L * naik)))], 8); S.append(([tuple(u) for u in T], [.06] * len(T), warna('#a8604a'), warna('#8fa04a'))); u0 = T[-1]
        for j in range(4):
            s = (j - 1.5) * (.16 if tutup else .46); d = (e * cos(s) + V((-e.y, e.x, 0)) * sin(s) * .6 + V((0, 0, (-1.1 if tutup else .05) + .32 * (1.5 - j) * (0 if tutup else 1)))).normalized(); l = 2.0 * (1.1 - .3 * t); R = [u0 + d * l * k / 11 + V((0, 0, -.25 * (k / 11) ** 2)) for k in range(12)]; S.append(([tuple(r) for r in R], [.026] * 12, warna('#8fa04a'), warna('#a9bf5a'))); smp = V((0, 0, 1)).cross(d).normalized(); smp = smp if smp.length > .1 else V((0, 1, 0)); lintang = (V((d.z, 0, -d.x)) if abs(d.y) < .8 else V((1, 0, 0))).normalized(); lintang = lintang if lintang.z > 0 else -lintang
            for k in range(1, 12):
                for q_ in (-1, 1):
                    if tutup: h = (d * .92 + lintang * q_ * .20).normalized(); D.append((tuple(R[k]), tuple(h), (0, -1, 0), .40, .10, .0, .0, '#5f8a4a', '#7fa55c'))
                    else: h = (lintang * q_ + d * .28).normalized(); D.append((tuple(R[k]), tuple(h), (0, -1, 0), .50 * (1 - .25 * abs(k / 11 - .45)), .17, .12, .15, '#4f9a45', '#7cc063'))
    for i in range(bunga):
        p = B[int((.72 + .2 * i) * (len(B) - 1))]; c = p + V((.95 - 1.7 * i, -.3, .75)); S.append(([tuple(p), tuple(p.lerp(c, .5) + V((0, 0, .12))), tuple(c)], [.04, .035, .03], c2, warna('#a9bf5a'))); G = []
        for k in range(230): z = 1 - 2 * (k + .5) / 230; r = sqrt(1 - z * z); f = 2.39996 * k; n_ = V((r * cos(f), r * sin(f), z)); G.append(([tuple(c + n_ * .12), tuple(c + n_ * a.uniform(.46, .58))], [.014, .010], warna('#e79ac4'), warna('#f7c6e2')))
        _pembuluh(G, _mw('bunga putri malu', .6, sss=.2), 4, 'bunga'); bola(.20, tuple(c), mat('pusat bunga putri', '#d977ad', .7), seg=20)
    _pembuluh(S, _mw('batang putri malu', .6, .1), 7, 'batang'); _daunan(D, _mw('daun putri malu', .5, .2, .10), 4, lambda t: sin(pi * min(1, t * .9 + .08)) ** .5)
def _kecambah(n=7, b=1):
    """Kacang hijau yang sudah berkecambah di piring berkapas."""
    a = _acak(b); _piring_kapas(); S, D = [], []; T = []
    for i in range(n):
        x = -3.0 + 6.0 * i / (n - 1) + a.uniform(-.15, .15); y = a.uniform(-.5, .5); h = a.uniform(3.2, 5.0); k = a.uniform(-.35, .35); P = _halus3([(x, y, .75), (x + k * .5, y, h * .5), (x + k, y, h * .86), (x + k + .30, y, h)], 8); S.append(([tuple(p) for p in P], [.17 - .05 * j / (len(P) - 1) for j in range(len(P))], warna('#f6f2df'), warna('#c9dd9a'))); e = P[-1]; T.append((e.x - .10, e.y - .05, e.z - .02, .24))
        for q in (-1, 1): D.append((tuple(e + V((.05, 0, .05))), (q * .9 + .15, -.25, .75), (0, -1, .4), a.uniform(1.0, 1.4), .52, .5, .2, '#5fa53f', '#8fcc5c'))
    _pembuluh(S, _mw('batang kecambah', .4, .3, .25), 10, 'kecambah'); _daunan(D, _mw('daun kecambah', .45, .25, .12), 8, lambda t: sin(pi * min(1, t * .92 + .06) ** .8) ** .8); _biji_hijau(T, nama='kulit biji')
def _piring_kapas():
    bubut([(0, 0), (2.6, 0), (3.1, .12), (4.1, .62), (4.2, .72), (4.05, .74), (3.0, .26), (0, .20)], _keramik('#e9f1f4'), seg=96); a = _acak(3); [bola(a.uniform(.7, 1.0), (x, y, .42), mat('kapas', '#ffffff', .95, sss=.2, benjol=.8, frek=6, jarak=.08), (1.1, 1, .48), 30, goyang=.18) for x, y in ((-2.4, 0), (-1.2, -.6), (0, .2), (1.2, -.5), (2.4, 0), (-1.6, .7), (.8, .8), (1.9, .8), (-.4, -.9))]
def _lilin():
    k = mat('kuningan lilin', '#d1a044', .26, logam=1); bubut([(0, 0), (2.5, 0), (2.9, .10), (3.15, .45), (3.0, .48), (2.7, .24), (1.25, .24), (1.2, .75), (1.05, .78), (0, .30)], k, seg=96); silinder(1.0, 4.9, (0, 0, .30), mat('lilin', '#fbf1d8', .45, sss=.5), .12, seg=64); [bola(r, (x, y, z), mat('lilin', '#fbf1d8', .45, sss=.5), (1, 1, s), 24) for x, y, z, r, s in ((-.85, -.52, 4.3, .20, 2.6), (.65, -.80, 4.6, .17, 2.0), (.15, -1.0, 3.9, .15, 2.8))]; antara((0, 0, 5.1), (.05, 0, 5.75), .06, mat('sumbu', '#2a2420', .9), .04)
    bubut([(0, 0), (.28, .22), (.46, .70), (.42, 1.25), (.22, 1.95), (0, 2.75)], pijar('api luar', '#ff9d2e', 5.5), (.05, 0, 5.45), seg=40); bubut([(0, 0), (.18, .18), (.27, .55), (.20, 1.0), (0, 1.5)], pijar('api dalam', '#fff0b8', 11), (.05, -.30, 5.60), seg=32)
def _batu7(r=3.6, w='#8d8f94'): o = bola(r, (0, 0, r * .62), mat('batu uji', w, .92, benjol=1.0, frek=2.4, jarak=.14, ragam=.55, gelap='#62656c', frek2=1.4), (1.12, .85, .72), 72, goyang=.22, frek=.55); return o
def _biji_kering(b=2):
    a = _acak(b); bubut([(0, 0), (2.6, 0), (3.1, .12), (4.1, .62), (4.2, .72), (4.05, .74), (3.0, .26), (0, .20)], _keramik('#e9f1f4'), seg=96); T = []
    for k in range(210): q, e = a.uniform(0, 6.3), 3.2 * a.random() ** .6; T.append((e * cos(q), e * sin(q), .42 + 1.75 * max(0, 1 - (e / 3.3) ** 1.6) * a.uniform(.45, 1), .30))
    _biji_hijau(T, lonjong=1.35)
def mh7_uji():
    """Delapan petak 12 x 12 satuan (4 x 2): batu, lilin menyala, robot penyedot debu, sepiring kacang hijau kering; kacang hijau berkecambah, putri malu, putri malu yang terlipat, putri malu dua minggu kemudian."""
    return _kisi([_batu7, _lilin, lambda: _robot((0, 0, 0), -.75, 2.45), _biji_kering, lambda: _kecambah(7, 3), lambda: _putri(5, False, 0, 2), lambda: _putri(5, True, 0, 2), lambda: _putri(8, False, 2, 2, 6.4)], 4, 12, 12, 14, .9)
def mh7_kardus():
    """Kotak kardus yang sisi depannya dibuka, 36 x 30 satuan. Di dalamnya ada pot kecil; bagian dalam kotak: x -14,6..14,6 dan z -13,6..12,4."""
    k, d = mat('kardus', '#c99a63', .9, benjol=.15, frek=6, ragam=.2, gelap='#b5854f', frek2=1.2), mat('kardus dalam', '#a87c4b', .95, benjol=.15, frek=6, ragam=.2, gelap='#94693c', frek2=1.2); t = 1.0; y0, y1 = -.5, 9
    kubus((31.2, .5, 28), (0, y1, -.6), d, .02); [kubus((t, y1 - y0, 25.98), (q * 15.1, (y0 + y1) / 2, -.6), k, .02) for q in (-1, 1)]; kubus((31.2, y1 - y0, t), (0, (y0 + y1) / 2, 12.9), k, .06); kubus((31.2, y1 - y0, t), (0, (y0 + y1) / 2, -14.1), k, .06)
    w = mat('gelombang kardus', '#e0bb86', .9); [pipa([(x0 + (x1 - x0) * i / 120 + (0 if x1 != x0 else .22 * sin(i * 1.6)), y0 - .06, z0 + (z1 - z0) * i / 120 + (.22 * sin(i * 1.6) if x1 != x0 else 0)) for i in range(121)], .07, w, sisi=3) for x0, z0, x1, z1 in ((-15.1, -13.6, -15.1, 12.4), (15.1, -13.6, 15.1, 12.4), (-14.8, 12.9, 14.8, 12.9), (-14.8, -14.1, 14.8, -14.1))]
    with Kumpul() as g: _pot(2.5, 3.6)
    induk(g.isi, (0, 3.2, -13.5)); langit([(-1, '#d9d2c6'), (1, '#ffffff')], .55); lampu((-6, -26, 18), 5200, 12, '#fff6e6', (0, 4, -2)); lampu((14, -24, 4), 2600, 12, '#e9f0ff', (0, 4, -2)); kamera_datar(36, 0); return dict(tembus=True, terang=.10)
def mh7_daun_kecambah():
    """Dua daun kecambah kacang hijau yang membuka, 6 x 5 satuan; pangkalnya di tengah bawah (0, -1,9)."""
    D = [((0, 0, -1.9), (q * .80, -.10, .62), (0, -1, .15), 2.9, 1.55, .55, .22, '#4f9a3a', '#93cf5f') for q in (-1, 1)]; _daunan(D, _mw('daun kecambah', .42, .3, .12), 16, lambda t: sin(pi * min(1, t * .93 + .05) ** .78) ** .85); bola(.42, (0, -.05, -1.85), mat('pucuk kecambah', '#a9cf7a', .5, sss=.2), (1, .8, .9), 28); _terang(2.6); lampu((-6, -12, 9), 700, 6, '#fff6e6'); kamera_datar(6, 0); return dict(tembus=True, terang=.12)
def _anak_ayam(w='#f7d048'):
    m = mat('bulu anak ayam', w, .95, sss=.2, benjol=.8, frek=22, jarak=.04); bola(.95, (0, 0, .98), m, (1.12, .92, .95), 40); bola(.66, (.62, 0, 1.92), m, (1, .95, .95), 36); antara((1.18, 0, 1.86), (1.55, 0, 1.78), .14, mat('paruh anak', '#ee8a24', .4), .03); [bola(.09, (1.02, q * .40, 2.05), mat('mata anak', '#14161c', .1, lapis=1), seg=18) for q in (-1, 1)]; [bola(.5, (-.15, q * .82, 1.05), m, (1, .28, .62), 24) for q in (-1, 1)]; [(antara((.05, q * .32, .32), (.12, q * .32, .05), .06, mat('kaki anak', '#ee8a24', .5)), [antara((.12, q * .32, .05), (.12 + .34 * cos(u), q * .32 + .34 * sin(u), .03), .045, mat('kaki anak', '#ee8a24', .5)) for u in (-.5, 0, .5)]) for q in (-1, 1)]
def mh7_ayam():
    """Induk ayam dan dua anaknya di halaman berumput, 34 x 19 satuan. Sarang berisi telur di kiri, cangkir air dan biji-bijian di kanan."""
    a = _acak(2); bubut([(0, -1.2), (14.0, -1.2), (15.6, -.7), (16.2, 0), (0, 0)], mat('tanah halaman', '#b98f5f', .95, benjol=.5, frek=5, ragam=.3, gelap='#9a7347'), (0, 0, -6.4), seg=120).scale = (1, .42, 1); _rumput((-15, 15, 1.5, 6.2), 1500, ('#6fae4a', '#8cc25c', '#5a9a3f'), (.6, 1.5), .07, lambda x, y: -6.4 if hypot(x / 15.6, y / 6.5) < 1 else None, 4, .5, _mw('rumput halaman', .6, sss=.08))
    hewan('ayam', (.2, .6, -6.4), 3.05, -.30)
    for x, y, q, s in ((6.9, -1.2, 2.6, 1.55), (9.9, -.6, 2.95, 1.45)):
        with Kumpul() as g: _anak_ayam()
        induk(g.isi, (x, y, -6.4), (0, 0, q), s)
    j = mat('jerami sarang', '#d9b465', .9); G = []
    for _ in range(420): q = a.uniform(0, 6.28); r = a.uniform(1.7, 2.9); z = a.uniform(0, 1.25) * (1 - abs(r - 2.3) / 1.2); p = V((r * cos(q), r * .8 * sin(q), z)); d = V((-sin(q) + a.gauss(0, .3), cos(q) * .8 + a.gauss(0, .3), a.gauss(0, .18))).normalized(); G.append(([tuple(p - d * .7), tuple(p + V((0, 0, .05))), tuple(p + d * .7)], [.035, .045, .03], warna('#c99d4a'), warna('#ecd08a')))
    with Kumpul() as g: _pembuluh(G, _mw('jerami', .9), 4, 'sarang'); silinder(2.0, .4, (0, 0, .05), j, .1, seg=48); [bola(.72, (x, y, .95), mat('telur ayam', '#efd2b0', .5, sss=.2), (1, .82, .82), 32, (0, 0, q)) for x, y, q in ((-.75, .1, .4), (.65, .25, -.5), (0, -.65, .1))]
    induk(g.isi, (-10.2, -.7, -6.35)); _butiran([(3.6 + a.gauss(0, 1.1), -2.6 + a.gauss(0, .45), -6.28, .17) for _ in range(46)], mat('jagung pipil', '#f0b429', .4, lapis=.3), 'pipil', 2, (1.2, 1, .8)); _terang(2.7); lampu((-12, -26, 18), 4200, 12, '#fff6e6'); kamera_datar(34, 12); return dict(tembus=True, terang=.10)
# ---------- pelajaran 2: mikroskop ----------
def _objektif(l, w):
    """Lensa objektif sepanjang l yang menghadap ke bawah; ujung lensanya di z = 0."""
    b, h = _besi('#cfd5de', .20), mat('hitam objektif', '#1d222c', .4, lapis=.5); bubut([(0, 0), (.55, 0), (.62, .05), (1.15, 1.0), (1.35, 1.25), (1.35, l), (0, l)], b, seg=80); bubut([(1.36, l * .62), (1.41, l * .62), (1.41, l * .62 + .32), (1.36, l * .62 + .32)], mat('gelang ' + w, w, .35, lapis=.6), seg=80); silinder(.50, .05, (0, 0, -.03), mat('kaca objektif', '#8fc0de', .05, lapis=1), .01, seg=48); silinder(1.6, 1.0, (0, 0, l - .02), h, .08, seg=80)
def mh7_lensa():
    """Tiga petak 6 x 9 satuan: objektif 4x (pendek, gelang merah), 10x (gelang kuning), 40x (panjang, gelang biru). Ujung atas semuanya di tepi atas petak; ujung lensanya di z = 4,5 - panjang - 1."""
    for i, (l, w) in enumerate(((3.2, MERAH), (4.9, KUNING), (7.0, '#2f6fc4'))):
        with Kumpul() as g: _objektif(l, w)
        induk(g.isi, (-6 + 6 * i, 0, 4.5 - l - 1.0))
    return _selesai(18, 0)
def mh7_meja_preparat():
    """Meja mikroskop dari samping, 18 x 4 satuan, dengan lubang cahaya di tengah dan kaca preparat di atasnya (muka atas kaca di z = 0,55)."""
    h = mat('meja mikroskop', '#262c37', .45, lapis=.5); [kubus((7.6, 5, 1.1), (q * 5.0, 0, -.55), h, .12) for q in (-1, 1)]; kubus((9.5, 2.6, .28), (0, -1.0, .16), mat('kaca preparat samping', '#bfe2ee', .06, lapis=1, alfa=.85), .04); kubus((2.6, 2.2, .12), (0, -1.0, .36), mat('bahan preparat', '#d98cb0', .5, alfa=.9), .03); kubus((3.4, 2.4, .10), (0, -1.0, .47), mat('kaca penutup samping', '#e9f7fb', .05, lapis=1, alfa=.8), .02); [kubus((1.6, .9, .34), (q * 4.4, -1.4, .42), _besi('#cfd5de', .25), .08) for q in (-1, 1)]; return _selesai(18, 0)
def mh7_mikroskop():
    """Mikroskop cahaya dilihat dari samping, 26 x 32 satuan, okulernya di kiri atas."""
    _mikroskop7((0, 0, -15.0), 0, 3.72); return _selesai(26, 6, (0, 0, 0), .08)

# ---------- hewan (menghadap kamera atau +x, alasnya z = 0, tingginya kira-kira 9) ----------
def _mata7(x, y, z, r=.17, kilau=True): bola(r, (x, y, z), mat('mata hewan7', '#14161c', .08, lapis=1), seg=20); (bola(r * .32, (x + r * .30, y - r * .80, z + r * .40), pijar('kilau mata7', '#ffffff', 2.2), seg=12) if kilau else None)
def _bulu(nama, w, gelap=None): return mat('bulu ' + nama, w, .95, sss=.06, benjol=.55, frek=16, jarak=.035, ragam=.25, gelap=gelap or campur(w, '#000000', .25), frek2=2)
def _duduk(badan, kaki, kepala, dada=None, s=1):
    """Badan beruang yang duduk menghadap kamera: badan, lengan, kaki; kepalanya dipasang terpisah di z = 7."""
    kit_sma.lebur([((0, .25, 2.1), (0, .20, 3.9), 2.30 * s, 1.85 * s)], badan, .09)
    kit_sma.lebur([((-1.75, .15, 4.75), (1.75, .15, 4.75), .92, .92)] + [r for q in (-1, 1) for r in (((q * 1.85, -.05, 4.6), (q * 2.35, -1.35, 3.2), .86, .70), ((q * 2.35, -1.35, 3.2), (q * 1.05, -2.35, 3.25), .70, .58))], kaki, .08); kit_sma.lebur([r for q in (-1, 1) for r in (((q * 1.35, -.6, 1.15), (q * 2.45, -2.35, 1.0), 1.10, .92), ((q * 2.45, -2.35, 1.0), (q * 2.6, -2.75, 1.55), .85, .72))], kaki, .08)
def _panda():
    p, h = _bulu('putih panda', '#f7f3ea', '#e6dfd0'), _bulu('hitam panda', '#24252b', '#17181d'); _duduk(p, h, p); bola(2.12, (0, -.30, 7.15), p, (1.14, .94, .94), 64); [bola(.74, (q * 1.62, .05, 8.85), h, (1, .6, 1), 32) for q in (-1, 1)]; bola(.86, (0, -2.0, 6.45), p, (1.15, .62, .78), 40)
    for q in (-1, 1): bola(.60, (q * .92, -2.02, 7.25), h, (.80, .34, 1.12), 32, (0, q * .55, 0)); _mata7(q * .86, -2.26, 7.34, .19)
    bola(.27, (0, -2.52, 6.80), mat('hidung panda', '#1a1b20', .3, lapis=.6), (1.35, .7, .8), 24); pipa([(-.36, -2.50, 6.28), (0, -2.60, 6.38), (.36, -2.50, 6.28)], .045, mat('hidung panda', '#1a1b20', .3, lapis=.6), sisi=4); b = mat('bambu', '#6fa53a', .4, lapis=.4); antara((-2.7, -2.55, 1.9), (2.6, -3.05, 4.9), .19, b); [antara((-2.7 + 5.3 * t - .06, -2.55 - .5 * t, 1.9 + 3 * t - .03), (-2.7 + 5.3 * t + .06, -2.55 - .5 * t, 1.9 + 3 * t + .03), .23, mat('ruas bambu', '#8fbf55', .4), .23) for t in (.2, .5, .8)]
    _daunan([((2.4, -3.05, 4.75), (cos(q), -.2, sin(q)), (0, -1, 0), 1.7, .42, .4, .2, '#5f9a34', '#8fc455') for q in (.3, .95, 1.6, 2.2)], _mw('daun bambu', .5, .2, .1), 8, lambda t: sin(pi * min(1, t * .92 + .06) ** .7) ** .9)
def _beruang_madu():
    h, m = _bulu('beruang madu', '#2a2523', '#1a1615'), _bulu('moncong madu', '#c99a63', '#a87a48'); _duduk(h, h, h, s=.92); bola(1.80, (0, -.25, 6.95), h, (1.08, .95, .98), 64); [bola(.42, (q * 1.62, -.05, 8.05), h, (1, .55, 1), 28) for q in (-1, 1)]; bola(1.02, (0, -1.72, 6.45), m, (1.0, .92, .78), 44); bola(.95, (0, -1.30, 7.15), m, (1.18, .60, .62), 36)
    for q in (-1, 1): _mata7(q * .66, -1.92, 7.34, .15)
    bola(.30, (0, -2.60, 6.72), mat('hidung panda', '#1a1b20', .3, lapis=.6), (1.3, .7, .8), 24); pipa([(-.34, -2.50, 6.14), (0, -2.60, 6.24), (.34, -2.50, 6.14)], .045, mat('hidung panda', '#1a1b20', .3, lapis=.6), sisi=4)
    pipa([(-1.35, -1.98, 5.05), (-.95, -2.18, 4.35), (0, -2.28, 3.98), (.95, -2.18, 4.35), (1.35, -1.98, 5.05)], .30, _bulu('sabit madu', '#f0b04a', '#d98f2c'), sisi=6, ujung=lambda t: .55 + .75 * sin(pi * t))
def _panda_merah():
    r, h, p = _bulu('panda merah', '#b8481c', '#8f3212'), _bulu('kaki panda merah', '#2c1a15', '#1b0f0c'), _bulu('muka panda merah', '#fbf1e2', '#e9d9c0'); _duduk(r, h, r, s=.86); bola(1.6, (0, -.75, 3.3), h, (1.0, .72, 1.25), 40)
    P = _halus3([(1.2, 1.0, 1.1), (3.4, .6, 1.0), (4.65, .1, 2.6), (4.25, -.1, 4.7)], 14); n = len(P) - 1
    for i in range(12): a_, b_ = P[int(n * i / 12)], P[int(n * (i + 1) / 12)]; antara(tuple(a_), tuple(b_ + (b_ - a_) * .15), .82, r if i % 2 else _bulu('cincin ekor', '#e39a5a', '#cf8242'), .82, tumpul=.2)
    bola(.80, tuple(P[-1]), h, seg=30); bola(1.85, (0, -.25, 6.95), r, (1.15, .92, .92), 64)
    for q in (-1, 1): kit_sma.lebur([((q * 1.35, 0, 8.1), (q * 1.85, .05, 8.95), .55, .30)], r, .05); kit_sma.lebur([((q * 1.40, -.38, 8.15), (q * 1.78, -.28, 8.75), .34, .18)], p, .04); bola(.55, (q * 1.30, -1.42, 6.55), p, (.85, .45, .72), 28, (0, q * .3, 0)); bola(.30, (q * .72, -1.86, 7.72), p, (1.0, .4, .6), 22); _mata7(q * .70, -1.95, 7.18, .17); pipa([(q * .82, -1.95, 6.95), (q * 1.02, -1.86, 6.5), (q * 1.08, -1.66, 6.05)], .14, r, sisi=5)
    bola(.70, (0, -1.85, 6.42), p, (1.15, .62, .75), 36); bola(.24, (0, -2.30, 6.72), mat('hidung panda', '#1a1b20', .3, lapis=.6), (1.3, .7, .8), 24); pipa([(-.28, -2.24, 6.22), (0, -2.32, 6.32), (.28, -2.24, 6.22)], .04, mat('hidung panda', '#1a1b20', .3, lapis=.6), sisi=4)
def _orangutan7(kal=True):
    """Orang utan jantan duduk. kal: Kalimantan, bulunya lebih gelap dan bantalan pipinya melebar; kalau tidak, Sumatra, bulunya lebih terang dan berjanggut panjang."""
    w = '#8f3a17' if kal else '#d2702c'; r, k = _bulu('orangutan' + w, w, campur(w, '#2a0f05', .35)), mat('kulit orangutan', '#4a3a34', .7, benjol=.2, frek=12)
    kit_sma.lebur([((0, .2, 2.0), (0, .15, 4.3), 2.35, 1.75)] + [r_ for q in (-1, 1) for r_ in (((q * 1.6, .1, 5.0), (q * 3.05, -.6, 3.1), .82, .72), ((q * 3.05, -.6, 3.1), (q * 2.7, -1.9, 1.1), .70, .58), ((q * 1.1, -.9, 1.3), (q * 2.0, -2.1, .85), 1.0, .72))], r, .09); a = _acak(3); bola(1.55, (0, -.1, 6.9), r, (1.05, .95, 1.05), 56); bola(1.15, (0, -.95, 6.85), k, (1.0, .72, 1.08), 48); bola(.80, (0, -1.50, 6.28), k, (1.12, .80, .82), 40)
    if kal: [bola(1.0, (q * 1.45, -.72, 6.85), k, (.72, .32, 1.25), 36, (0, q * -.12, q * .2)) for q in (-1, 1)]
    else: [bola(.75, (q * 1.18, -.75, 6.90), k, (.55, .32, 1.10), 32, (0, 0, q * .2)) for q in (-1, 1)]
    for q in (-1, 1): _mata7(q * .40, -1.70, 7.22, .13); bola(.07, (q * .13, -2.12, 6.62), mat('lubang hidung', '#1d1512', .6), seg=12); bola(.62, (q * 2.65, -2.05, .75), k, (.8, 1.1, .6), 24)
    pipa([(-.48, -2.02, 6.05), (0, -2.14, 6.0), (.48, -2.02, 6.05)], .04, mat('lubang hidung', '#1d1512', .6), sisi=4); B = []
    for _ in range(420 if not kal else 160): x = a.gauss(0, .42); p = V((x, -1.80 + .3 * abs(x), 5.80 + .10 * a.random())); l = a.uniform(.5, 1.0) * (1.75 if not kal else .75); B.append(([tuple(p), tuple(p + V((x * .15, -.12, -l * .55))), tuple(p + V((x * .25, .05, -l)))], [.05, .035, .01], warna(campur(w, '#ffffff', .12)), warna(campur(w, '#ffe6c0', .45))))
    _pembuluh(B, _mw('rambut orangutan', .85), 4, 'janggut'); C = []
    for _ in range(300): q = a.uniform(0, pi); p = V((1.35 * cos(q), -.35 + a.uniform(-.4, .5), 7.35 + 1.05 * sin(q))); C.append(([tuple(p), tuple(p + V((.25 * cos(q), 0, .38 * sin(q) + .05)))], [.05, .012], warna(w), warna(campur(w, '#ffd9a8', .25))))
    _pembuluh(C, _mw('rambut orangutan', .85), 4, 'jambul')
def _kelelawar():
    """Kalong yang membentangkan sayap, lebarnya kira-kira 11, tengah badannya di z = 4,5."""
    b, m, t = _bulu('kalong', '#7a4a2a', '#5a331c'), mat('selaput sayap', '#3a2a2a', .5, lapis=.25, sss=.2), mat('jari sayap', '#6b4a3a', .6)
    kit_sma.lebur([((0, 0, 3.6), (0, 0, 5.1), .95, .85)], b, .05); bola(.78, (0, -.25, 6.35), b, (1, .95, 1), 44); bola(.42, (0, -1.02, 6.12), mat('moncong kalong', '#4a3028', .7), (.85, 1.05, .78), 28); bola(.12, (0, -1.46, 6.22), mat('hidung panda', '#1a1b20', .3, lapis=.6), seg=16); bola(.92, (0, -.42, 5.35), _bulu('leher kalong', '#d08a3c', '#b06e28'), (1.05, .72, .62), 36)
    for q in (-1, 1):
        _mata7(q * .34, -.92, 6.52, .13); kit_sma.lebur([((q * .45, .05, 6.95), (q * .72, .05, 7.75), .24, .10)], b, .035); B, S = V((q * .75, .1, 5.35)), V((q * 2.55, .15, 6.75)); W = V((q * 3.05, .1, 6.95)); ujung = [V((q * 5.55, .15, 7.25)), V((q * 5.35, .2, 4.9)), V((q * 3.95, .2, 3.3)), V((q * 2.15, .2, 2.75)), V((q * .65, .15, 2.55))]
        [pipa([tuple(W), tuple(W.lerp(u, .5) + V((0, -.03, .20))), tuple(u)], .055, t, sisi=5, ujung=lambda k: 1.2 - .7 * k) for u in ujung[:3]]; antara(tuple(B), tuple(S), .17, t, .12); antara(tuple(S), tuple(W), .13, t, .10); bola(.10, (q * 3.05, -.05, 7.18), t, seg=14)
        for u, v in zip(ujung, ujung[1:]):
            asal = W if u is not ujung[3] else S
            lembar(lambda i, j, u=u, v=v, asal=asal: tuple(asal.lerp(u, j).lerp((asal if v is not ujung[4] else B).lerp(v, j), i) + V((0, .10 * sin(pi * i) * j, .34 * sin(pi * i) * j * j))), 14, 16, m, tebal=.03)
        lembar(lambda i, j: tuple(B.lerp(S, i).lerp(ujung[4].lerp(ujung[3], i), j) + V((0, .06 * sin(pi * i), 0))), 12, 14, m, tebal=.03); antara((q * .35, 0, 3.0), (q * .42, -.05, 2.35), .10, t, .07)
def _dugong(w='#8d8f86'):
    """Duyung (dugong) dari samping menghadap +x, panjangnya kira-kira 11, tengahnya di z = 3."""
    m = mat('kulit dugong', w, .55, lapis=.3, benjol=.35, frek=7, jarak=.04, ragam=.25, gelap='#70726a', frek2=1.4); kit_sma.lebur([((-3.2, 0, 3.25), (-.4, 0, 3.25), .75, 1.55), ((-.4, 0, 3.25), (1.9, 0, 3.15), 1.62, 1.35), ((1.9, 0, 3.15), (3.5, 0, 2.85), 1.25, .92), ((3.5, 0, 2.85), (4.35, 0, 2.15), .88, .72), ((-3.2, 0, 3.25), (-4.4, 0, 3.55), .70, .38)], m, .07)
    lembar(lambda i, j: (-4.3 - 1.75 * j + .55 * abs(2 * i - 1) ** 2 * j, (2 * i - 1) * (.35 + 1.75 * sin(pi / 2 * j)), 3.55 + .42 * j), 24, 14, m, tebal=.16); [bola(1, (1.75, q * 1.15, 2.05), m, (1.15, .16, .48), 28, (0, .85, q * .35)) for q in (-1, 1)]; bola(.86, (4.55, 0, 1.88), mat('moncong dugong', '#a3a298', .7, benjol=.5, frek=14), (.55, 1.0, .82), 32); [bola(.09, (4.62, q * .30, 2.62), mat('lubang hidung', '#1d1512', .6), seg=14) for q in (-1, 1)]; _mata7(3.35, -.86, 3.12, .13); pipa([(4.05, -.62, 1.62), (4.4, -.80, 1.45), (4.8, -.66, 1.35)], .04, mat('mulut dugong', '#5f6059', .8), sisi=4)
def _ikan_mas(): induk_ = Kumpul(); induk_.__enter__(); _ikan('#ef8a24', '#f6b04a', .62); [pipa([(x + .28 * cos(q), -2.4 * .42 * max(0, 1 - ((x + .28 * cos(q)) / 2.7) ** 2 - ((z + .32 * sin(q)) / 1.5) ** 2) ** .5 - .02, z + .32 * sin(q)) for q in [pi / 2 + pi * i / 8 for i in range(9)]], .028, mat('sisik ikan mas', '#c9641a', .5), sisi=3) for x, z in [(-1.6 + .52 * i + (.26 if j % 2 else 0), -.85 + .42 * j) for i in range(6) for j in range(5)] if (x / 2.45) ** 2 + (z / 1.35) ** 2 < .72]; induk_.__exit__(None, None, None); return induk(induk_.isi, (0, 0, 3.0), (0, 0, 0), 1.35)
def _skala(f, s, z=0, putar=0, x=0):
    """Memasang benda f dengan skala s, naik z, berputar `putar`."""
    def g():
        with Kumpul() as k: f()
        induk(k.isi, (x, 0, z), (0, 0, putar), s)
    return g
def _fauna(nama, s, putar=-.35, z=0, x=0): return lambda: hewan(nama, (x, 0, z), s, putar)
def _kupu_burung():
    with Kumpul() as g: fauna.kupu('#35a35a', '#14181c'); bola(.17, (0, -.22, 2.75), mat('kepala kupu', '#14181c', .4, lapis=.5), seg=20); kapsul((0, -.20, 1.05), (0, -.24, 1.95), .15, mat('perut kupu', '#f0c02e', .5), .17); [bola(.10, (q * x, -.14, z), mat('bintik kupu', '#f0c02e', .4), (1, .3, 1), 16) for q in (-1, 1) for x, z in ((1.05, 1.42), (.82, 1.18), (1.22, 1.72))]
    induk(g.isi, (0, 0, -.6), (0, 0, 0), 2.35)
def _kelapa_():
    from adegan_tatasurya7 import _kelapa
    random.seed(4); _kelapa(-.9, 0, 0, 7.0, 1.2, 1.55); bola(1, (-.9, 0, .02), mat('tanah kelapa', '#b98f5f', .95, benjol=.5, frek=5), (2.6, 1.5, .35), 40)
def _katak7():
    _katak(); b = mat('katak', '#5fa03f', .3, lapis=.7, ragam=.5, gelap='#3f7a2c', frek=6)
    for s_ in (-1, 1): bola(.21, (.5, s_ * 2.0, -1.4), b, seg=20); [antara((.45, s_ * 2.0, -1.45), (.45 + .55 * cos(q), s_ * 2.0 + .55 * sin(q), -1.52), .09, b, .07) for q in (-.5, 0, .5)]; bola(.25, (1.9, s_ * 1.35, -1.35), b, seg=20); [antara((1.9, s_ * 1.35, -1.42), (1.9 + .55 * cos(q), s_ * 1.35 + .55 * sin(q), -1.52), .09, b, .07) for q in (-.6, 0, .6)]
def mh7_takson():
    """Delapan petak 12 x 12 satuan (4 x 2): panda raksasa, beruang madu, panda merah, orang utan kalimantan; orang utan sumatra, komodo, kupu-kupu sayap burung, pohon kelapa."""
    return _kisi([_skala(_panda, 1.02), _skala(_beruang_madu, 1.05), _skala(_panda_merah, 1.02, x=-.7), _skala(lambda: _orangutan7(True), 1.10), _skala(lambda: _orangutan7(False), 1.10), _fauna('komodo', 1.62, -.30, 1.6, .3), _skala(_kupu_burung, 1.0, .4), _skala(_kelapa_, .98)], 4, 12, 12, 10, .8)
def mh7_hewan_tebak():
    """Sepuluh petak 12 x 10 satuan (5 x 2): sapi, kalong, lumba-lumba, harimau, ikan mas; hiu, ayam, bebek, katak, duyung (dugong)."""
    return _kisi([_fauna('sapi', 1.85, -.35, .3, -.4), _skala(_kelelawar, .98, -.9), _fauna('lumba', 1.95, -.30, 1.4), _fauna('harimau', 1.55, -.35, .3, .3), _skala(_ikan_mas, .98, 1.2), _fauna('hiu', 1.55, -.30, 1.2, .2), _fauna('ayam', 2.0, -.35, .3), _fauna('bebek', 2.15, -.35, .3), _skala(_katak7, 1.55, 2.7, -.45), _skala(_dugong, 1.0, .8, -.18)], 5, 12, 10, 10, .5)

# ---------- pelajaran 4: sayur di pasar dan papan nama kebun raya ----------
def _kentang7():
    a = _acak(4); m = mat('kulit kentang7', '#c9a066', .85, benjol=.35, frek=10, jarak=.03, ragam=.4, gelap='#a87c48', frek2=2.4); t = mat('mata kentang', '#8a6236', .9)
    for x, y, z, r, q in ((-1.9, .2, 1.45, 1.75, .3), (1.75, .6, 1.35, 1.6, -.4), (.35, -1.35, 1.2, 1.4, .1)):
        bola(r, (x, y, z), m, (1.28, .95, .86), 48, (0, q, q), goyang=.10, frek=.9); [bola(.10, (x + r * 1.2 * sin(f) * cos(g_), y - r * .90 * cos(f), z + r * .80 * sin(f) * sin(g_)), t, (1.5, .5, .7), 14) for f, g_ in [(a.uniform(.15, .8), a.uniform(0, 6.3)) for _ in range(5)]]
def _tomat7():
    m, h = mat('tomat7', '#d8321f', .16, lapis=1, sss=.15), mat('kelopak tomat', '#4f8f35', .6)
    for x, y, r in ((-1.75, .2, 1.85), (1.85, -.1, 1.75)):
        lembar(lambda i, j, x=x, y=y, r=r: (x + r * 1.08 * sin(pi * j) * cos(2 * pi * i) * (1 + .035 * cos(10 * pi * i) * sin(pi * j)), y + r * 1.08 * sin(pi * j) * sin(2 * pi * i) * (1 + .035 * cos(10 * pi * i) * sin(pi * j)), r * .88 - r * .88 * cos(pi * (1 - j)) * -1 * (1 if j > .5 else 1) - .22 * r * exp(-((1 - j) / .13) ** 2)), 64, 36, m); z = r * 1.62; [antara((x, y, z - .02), (x + r * .62 * cos(q), y + r * .62 * sin(q), z + .14), .13, h, .02) for q in [6.283 * i / 6 + .3 for i in range(6)]]; antara((x, y, z - .05), (x + .15, y, z + .62), .11, h, .09)
def _terung7():
    u, h = mat('terung7', '#4a2360', .10, lapis=1), mat('kelopak terung', '#6f9a45', .6, benjol=.3, frek=10); P = _lengkung([(0, -4.0), (.7, -3.9), (1.35, -3.2), (1.5, -2.2), (1.25, -.8), (.95, .6), (.72, 1.7), (.45, 2.2), (0, 2.3)], 6)
    for (x, y, z), q in (((.2, .3, 1.5), 1.18), ((.5, -1.5, 1.35), 1.42)):
        with Kumpul() as g: bubut(P, u, seg=72); bubut([(0, 2.45), (.55, 2.35), (.86, 1.75), (.92, 1.35), (.80, 1.5), (0, 1.9)], h, seg=6); antara((0, 0, 2.3), (.15, 0, 3.3), .20, h, .24)
        induk(g.isi, (x, y, z), (0, q, .12), .92)
def _ubi7():
    m = mat('ubi jalar7', '#a24a4f', .75, benjol=.4, frek=9, jarak=.03, ragam=.35, gelap='#7f3339', frek2=2.2); k = mat('ubi jingga', '#ef9a3e', .5, lapis=.3, sss=.2)
    for (x, y, z), q, s in (((-.3, .7, 1.5), .22, 1), ((.6, -.9, 1.1), -.18, .82)):
        P = _halus3([(-4.0, 0, .35), (-2.2, 0, -.05), (0, 0, .12), (2.0, 0, -.12), (3.7, 0, .25)], 12); n = len(P) - 1
        with Kumpul() as g: _jala_np('ubi', *_tabung(P, lambda t: 1.42 * max(.02, sin(pi * min(1, .03 + t * .95))) ** .72 * (1 + .06 * sin(9 * t)), 40, ('#a24a4f', '#8a3b42')), _mw('kulit ubi', .75, benjol=.45, frek=9, jarak=.03, bintik=.25)); [pipa([(-4.0, 0, .35), (-4.5, 0, .5), (-4.9, 0, .4)], .06, m, sisi=4), pipa([(3.7, 0, .25), (4.2, 0, .42)], .06, m, sisi=4)]
        induk(g.isi, (x, y, z), (0, q, q), s)
def _tabung(P, r, sisi, w):
    """Selang tertutup sepanjang P dengan jari-jari r(t); mengembalikan V, F, W untuk _jala_np."""
    P = [V(p) for p in P]; n = len(P) - 1; Q, F, W = [], [], []; u = None; c1, c2 = warna(w[0]), warna(w[1])
    for i, p in enumerate(P):
        d = (P[min(i + 1, n)] - P[max(i - 1, 0)]).normalized(); u = d.orthogonal().normalized() if u is None else (u - d * u.dot(d)).normalized(); v = d.cross(u); e = r(i / n)
        for j in range(sisi): Q.append(tuple(p + (u * cos(2 * pi * j / sisi) + v * sin(2 * pi * j / sisi)) * e)); W.append(_aduk(c1, c2, .5 + .8 * _de(p.x * .8, j * .4, p.z))[:3])
    F = [(sisi * i + j, sisi * i + (j + 1) % sisi, sisi * i + sisi + (j + 1) % sisi, sisi * i + sisi + j) for i in range(n) for j in range(sisi)]; return Q, F, W
def _kangkung7():
    a = _acak(6); S, D = [], []
    for i in range(11):
        x = -1.1 + .22 * i; p = V((x * .55, a.uniform(-.5, .5), .35)); q = V((x * 2.6 + a.gauss(0, .2), a.uniform(-.6, .6), a.uniform(5.2, 7.0))); T = _halus3([tuple(p), tuple(p.lerp(q, .5) + V((-.25 * x, 0, 0))), tuple(q)], 10); S.append(([tuple(u) for u in T], [.17 - .06 * k / (len(T) - 1) for k in range(len(T))], warna('#a9cf7a'), warna('#6fae4a')))
        for t in (.55, .72, .88, 1.0):
            c = T[min(len(T) - 1, int(t * (len(T) - 1)))]; s_ = 1 if (i + int(t * 20)) % 2 else -1; e = V((s_ * a.uniform(.5, 1), -.35, a.uniform(.35, .9))).normalized(); l = a.uniform(1.6, 2.3); S.append(([tuple(c), tuple(c + e * .4), tuple(c + e * .75)], [.06, .05, .04], warna('#8fc060'), warna('#7fb552'))); D.append((tuple(c + e * .7), tuple(e), (0, -1, .3), l, l * .36, .5, .25, '#3f8f35', '#6fb84e'))
    _pembuluh(S, _mw('batang kangkung', .4, .3, .1), 8, 'kangkung'); _daunan(D, _mw('daun kangkung', .42, .3, .08), 10, lambda t: (1 - t) ** .75 * min(1, .35 + 9 * t)); pipa([(1.05 * cos(q), .62 * sin(q), 1.55) for q in [6.283 * i / 30 for i in range(30)]], .13, mat('tali bambu', '#d9b465', .8), siklik=True, sisi=4)
def _singkong7():
    m = _mw('kulit singkong', .9, benjol=.6, frek=10, jarak=.04, bintik=.35); p = mat('daging singkong', '#fbf5e6', .6, sss=.2)
    for (x, y, z), q, s, potong in (((-.3, .8, 1.35), .16, 1, False), ((.4, -.9, 1.15), -.12, .90, True)):
        P = _halus3([(-4.1, 0, .2), (-2.3, 0, -.05), (.2, 0, .1), (2.4, 0, -.1), (3.9 if not potong else 2.6, 0, .05)], 12); r = lambda t: 1.15 * min(1, .12 + 3.2 * t) ** .6 * ((max(.03, 1 - t) ** .30) if not potong else 1) * (1 - .10 * t)
        with Kumpul() as g:
            _jala_np('singkong', *_tabung(P, r, 36, ('#7a5535', '#5f3f26')), m)
            if potong: antara((2.58, 0, .05), (2.72, 0, .05), 1.00, mat('kulit dalam singkong', '#d9a7a0', .7), 1.00); antara((2.66, 0, .05), (2.80, 0, .05), .90, p, .88); antara((2.78, 0, .05), (2.82, 0, .05), .07, mat('sumbu singkong', '#c9b58a', .8), .07)
        induk(g.isi, (x, y, z), (0, q, q - .18), s)
def _wortel7():
    m, r = mat('wortel7', '#ee7a22', .5, lapis=.25, benjol=.25, frek=6), mat('garis wortel', '#c75e14', .7); a = _acak(3); S, D = [], []
    for (x, y, z), q in (((.3, .5, 1.05), 1.36), ((.0, -.95, .95), 1.62)):
        with Kumpul() as g: bubut(_lengkung([(0, -4.2), (.10, -4.0), (.42, -2.4), (.78, -.4), (.98, 1.2), (.95, 1.75), (.6, 2.05), (0, 2.0)], 6), m, seg=56); [pipa([((.985 - .0 * z_) * u * cos(q_), (.985) * u * sin(q_), z_) for q_ in [k + .12 * i for i in range(9)]], .022, r, sisi=3) for z_, u, k in [(1.1 - .62 * i, 1.0 - .115 * i, a.uniform(3.4, 5.4)) for i in range(7)]]
        induk(g.isi, (x, y, z), (0, -q, .1), 1.0); e = V((sin(-q) , 0, cos(-q))); c = V((x, y, z)) + e * 1.95
        for i in range(9): d = (e + V((a.gauss(0, .12), a.gauss(0, .3), a.gauss(.12, .22)))).normalized(); u = c + d * a.uniform(2.2, 3.2); S.append(([tuple(c), tuple(c.lerp(u, .5) + V((0, 0, .12))), tuple(u)], [.075, .055, .025], warna('#8fbf55'), warna('#5f9a3c'))); [D.append((tuple(c.lerp(u, t)), tuple((d * .6 + V((a.gauss(0, .5), a.gauss(0, .5), a.gauss(0, .6)))).normalized()), (0, 0, 1), a.uniform(.5, .9), .16, .3, .1, '#3f8a30', '#6fb548')) for t in [.35 + .65 * k / 10 for k in range(11)]]
    _pembuluh(S, _mw('tangkai wortel', .6), 6, 'tangkai wortel'); _daunan(D, _mw('daun wortel', .6, .1, .08), 4)
def _bawang_putih7():
    m, g_ = mat('bawang putih7', '#f7f1e6', .55, lapis=.2, sss=.2, benjol=.25, frek=20, ragam=.25, gelap='#dccbc0', frek2=2.5), mat('garis bawang putih', '#c9a9b5', .7)
    for x, y, s in ((-1.75, .3, 1.0), (1.85, -.1, .90)):
        with Kumpul() as g:
            f = lambda i, j: ((lambda k, q, z: (k * cos(q), k * sin(q), z))(1.95 * (sin(pi * min(1, j * 1.02)) ** .62 * (1 - .55 * j) + .10 * (1 if j > .8 else 0)) * (1 + .075 * abs(cos(4.5 * 2 * pi * i)) * (1 - j)), 2 * pi * i, .1 + 3.9 * j ** 1.05)); lembar(f, 108, 40, m); [pipa([tuple(V(f((k + .5) / 9, j / 14)) * 1.004) for j in range(1, 13)], .02, g_, sisi=3) for k in range(9)]; antara((0, 0, 3.7), (.2, 0, 4.7), .17, mat('batang bawang putih', '#d9cbb0', .85), .13)
        induk(g.isi, (x, y, 0), (0, 0, .2), s)
def _cabai7():
    m, h = mat('cabai7', '#d3261c', .14, lapis=1), mat('tangkai cabai', '#5f9a3c', .5)
    for x, y, q, s, w in ((-1.6, .3, .35, 1, 0), (.2, -.2, -.12, 1.05, 0), (1.9, .4, -.45, .92, 1)):
        P = _halus3([(0, 0, 4.2), (.05, 0, 2.6), (-.05, 0, 1.2), (.25, 0, .1)], 12)
        with Kumpul() as g: pipa([tuple(p) for p in P], .52, mat('cabai hijau7', '#5fa035', .14, lapis=1) if w else m, sisi=10, ujung=lambda t: max(.04, min(1, .72 + 1.5 * t) * (1 - t ** 2.2))); bubut([(0, .25), (.40, .12), (.50, -.15), (.42, -.12), (0, .05)], h, (0, 0, 4.2), seg=24); pipa([(0, 0, 4.35), (.1, 0, 4.9), (.35, 0, 5.4)], .11, h, sisi=6)
        induk(g.isi, (x, y, .15), (0, q, 0), s)
def mh7_sayur():
    """Sepuluh petak 10 x 9 satuan (5 x 2): kentang, tomat, terung, ubi jalar, kangkung; singkong, wortel, bawang merah, bawang putih, cabai."""
    return _kisi([_skala(_kentang7, 1.12, .3), _skala(_tomat7, 1.12, .3), _skala(_terung7, 1.0, .9), _skala(_ubi7, .92, .5), _skala(_kangkung7, .98, .2), _skala(_singkong7, .92, .4), _skala(_wortel7, .92, .5, 0, .9), _skala(lambda: [_bawang((x, y, .98 * r), r, False, (.12, q, .3), '#a83a68') for x, y, r, q in ((-2.0, .3, 1.65, -.12), (1.75, .5, 1.55, .2), (.1, -1.5, 1.35, .05))], 1.05, .4), _skala(_bawang_putih7, 1.08, .3), _skala(_cabai7, 1.12, .3)], 5, 10, 9, 14, .4)
def mh7_papan():
    """Papan nama tanaman di kebun raya, 34 x 17 satuan; bidang tulisnya kosong: x -15..15, z -4,2..6,2 (dilihat datar)."""
    k = kayu('papan kebun', '#8f5f38', '#5f3c22', .6, 'X', .5, .25); kubus((32.4, .9, 12.6), (0, .3, 1.0), k, .35, seg=6); kubus((30.4, .5, 10.8), (0, -.18, 1.0), mat('bidang papan', '#f8f1de', .7, benjol=.05, frek=20), .22, seg=5); [kubus((1.5, 1.0, 9), (q * 9.5, .9, -5.0), k, .15) for q in (-1, 1)]; [(silinder(.34, .2, (x, -.42, z), _besi('#c9b27a', .3), .06, (pi / 2, 0, 0), 28)) for x in (-15.55, 15.55) for z in (-4.7, 6.7)]
    a = _acak(5); D = []
    for i in range(150): x = a.uniform(-16.5, 16.5); y = a.uniform(-1.6, 1.4); D.append(((x, y, -8.2), (a.gauss(0, .6), a.gauss(0, .5), 1), (0, -1, .2), a.uniform(1.6, 3.4), .42, a.uniform(.3, 1.0), .2, '#3f8a38', '#82c05c'))
    _daunan(D, _mw('daun semak papan', .5, .2, .08), 8); _terang(2.7); lampu((-12, -26, 18), 4200, 12, '#fff6e6'); kamera_datar(34, 0); return dict(tembus=True, terang=.12)

# ---------- pelajaran 5: enam belas kumbang dan delapan hewan ----------
def _kumbang16(i, s=1.0):
    """Kumbang nomor 0-15: bit 8 merah (tanpa: hijau), bit 4 berbintik, bit 2 bertanduk, bit 1 bersungut panjang. Kepalanya ke atas, punggungnya menghadap kamera."""
    with Kumpul() as g: _kumbang((0, 0, 0), 0, 1, '#c8382c' if i & 8 else '#2f9a58', bool(i & 4), bool(i & 2), bool(i & 1), w_bintik='#ffe07a', kilap=.22)
    with Kumpul() as h: induk(g.isi, (0, 0, 0), (0, 0, pi / 2))
    return induk(h.isi, (0, 0, 3.0), (rad(66), 0, 0), s)
def mh7_kumbang():
    """Enam belas kumbang, petak 7 x 8 satuan (8 x 2), nomor 0 sampai 15 dari kiri atas. Lihat _kumbang16 untuk arti nomornya."""
    return _kisi([lambda i=i: _kumbang16(i, 1.12) for i in range(16)], 8, 7, 8, 8, .15)
def _lele():
    """Ikan lele dari samping menghadap +x: kulitnya licin tanpa sisik, kepalanya pipih, berkumis."""
    m = kit_sma.dua_warna('kulit lele', '#474b46', '#b9b3a0', 2.35, .55, .16, .9); kit_sma.lebur([((3.1, 0, 2.75), (1.4, 0, 3.0), .80, 1.12), ((1.4, 0, 3.0), (-1.4, 0, 3.05), 1.12, .92), ((-1.4, 0, 3.05), (-4.0, 0, 3.05), .90, .42)], m, .06); f = mat('sirip lele', '#5a5e56', .4, lapis=.4)
    profil([(1.3, 3.95), (.9, 4.75), (-1.2, 4.60), (-3.6, 4.05), (-3.9, 3.4), (-1.0, 3.75)], .14, f, 0, .05); profil([(-.2, 2.15), (-.8, 1.55), (-3.2, 1.95), (-3.9, 2.75), (-1.2, 2.35)], .14, f, 0, .05); profil([(-4.0, 3.35), (-5.2, 3.95), (-5.7, 3.05), (-5.2, 2.15), (-4.0, 2.75)], .14, f, 0, .05); [bola(.78, (1.75, q * .98, 2.25), f, (1.05, .16, .52), 24, (0, .55, q * .5)) for q in (-1, 1)]
    k = mat('kumis lele', '#3a3d38', .5)
    for q in (-1, 1): [pipa([(3.55, q * .45, z), (4.3, q * (.75 + b), z + c * .4), (5.1, q * (.95 + b * 1.6), z + c)], .055, k, sisi=5, ujung=lambda t: 1.2 - .9 * t) for z, b, c in ((2.95, .05, .85), (2.75, .25, .15), (2.45, .15, -.75), (2.35, -.05, -1.15))]; _mata7(3.05, q * .62, 3.28, .12)
    pipa([(3.55, -.62, 2.45), (3.88, -.30, 2.42), (3.95, 0, 2.42)], .05, mat('mulut lele', '#8f8a78', .7), sisi=4)
def _cicak():
    """Cicak menghadap +x di permukaan datar, tubuhnya pucat berbintik, jari kakinya melebar."""
    m = mat('kulit cicak', '#cbab8c', .75, benjol=.45, frek=22, jarak=.02, ragam=.5, gelap='#9c7a5c', frek2=3.2); kit_sma.lebur([((-1.6, 0, 1.05), (1.3, 0, 1.15), .72, .70), ((1.3, 0, 1.15), (2.3, 0, 1.45), .52, .58), ((2.3, 0, 1.45), (3.5, 0, 1.32), .74, .40), ((-1.6, 0, 1.05), (-3.4, .1, .72), .55, .42), ((-3.4, .1, .72), (-5.4, -.35, .38), .42, .12)] + [r for x, d in ((1.05, .55), (-1.35, -.45)) for q in (-1, 1) for r in (((x, q * .55, .95), (x + d, q * 1.55, .95), .30, .24), ((x + d, q * 1.55, .95), (x + d * 1.9, q * 2.0, .28), .24, .17))], m, .05)
    for x, d in ((1.05, .55), (-1.35, -.45)):
        for q in (-1, 1): c = V((x + d * 1.9, q * 2.0, .22)); [(antara(tuple(c), tuple(c + V((.55 * cos(u), .55 * sin(u) * 1, -.08))), .075, m, .06), bola(.13, tuple(c + V((.58 * cos(u), .58 * sin(u), -.10))), m, (1, 1, .5), 16)) for u in [q * (.1 + .42 * i) + (0 if d > 0 else q * .5) for i in range(5)]]
    [(bola(.24, (2.72, q * .48, 1.78), mat('mata cicak', '#d9b04a', .15, lapis=1), seg=22), bola(.12, (2.80, q * .66, 1.82), mat('mata hewan', '#14161c', .08, lapis=1), (.5, .6, 1.4), 16)) for q in (-1, 1)]
def mh7_delapan():
    """Delapan petak 12 x 10 satuan (4 x 2): kalong, bebek, penyu, cicak; katak, ikan mas, lele, belalang."""
    return _kisi([_skala(_kelelawar, .98, -.9), _fauna('bebek', 2.15, -.35, .3), lambda: _penyu(-.4, 0, 1.4, (.35, 0, -.45), 2.35), _skala(_cicak, 1.12, .8, -.45, .7), _skala(_katak7, 1.55, 2.7, -.45), _skala(_ikan_mas, .98, 1.2), _skala(_lele, .98, 1.0, -.15, .2), _skala(_belalang, 1.25, 2.6, -.35)], 4, 12, 10, 12, .5)
def mh7_lima_kelas():
    """Latar diagram lima kelas, 11 x 45 satuan: ikan mas, katak, komodo, ayam, dan sapi bertumpuk dari atas ke bawah, setiap baris 9 satuan."""
    for i, f in enumerate((_skala(_ikan_mas, .80, .5), _skala(_katak7, 1.22, 2.1, -.45), _fauna('komodo', 1.30, -.30, .6, .3), _fauna('ayam', 1.62, -.35, .1), _fauna('sapi', 1.50, -.35, .1, -.3))):
        with Kumpul() as g: f()
        induk(g.isi, (0, 0, (22.5 - 9 * (i + 1) + .9) / cos(rad(10))))
    return _selesai(11, 10, (0, 0, 0), .10)
