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
from adegan_tanah8 import _pembuluh, _mw, _jala_np, _medan, _halus3, _garis, _daunan, _bantal_lumut, _paku, _cacing_utuh, _rumput, _badan, _aduk, _de, _gumpal, _semut, _jagung, _pasang_daun, _hijau_daun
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
    return _selesai(max(kolom * w, n * h), miring, (0, 0, 0), .10)   # sisi terpanjang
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
    _mikroskop7((0, 0, -15.0), 0, 3.72); return _selesai(32, 6, (0, 0, 0), .08)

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
        induk(g.isi, (x - (.5 if potong else 0), y, z), (0, q, -.62 if potong else q), s)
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
    """Latar diagram lima kelas, 36 x 45 satuan: ikan mas, katak, komodo, ayam, dan sapi bertumpuk di kolom kiri selebar 11 satuan, setiap baris 9 satuan. Sisanya untuk keterangan."""
    for i, f in enumerate((_skala(_ikan_mas, .80, .5), _skala(_katak7, 1.22, 2.1, -.45), _fauna('komodo', 1.30, -.30, .6, .3), _fauna('ayam', 1.62, -.35, .1), _fauna('sapi', 1.50, -.35, .1, -.3))):
        with Kumpul() as g: f()
        induk(g.isi, (0, 0, (22.5 - 9 * (i + 1) + .9) / cos(rad(10))))
    return _selesai(45, 10, (12.5, 0, 0), .10)

# ---------- pelajaran 6: penghuni air kolam, dua macam sel, nasi kotak ----------
def _tanpa_inti(f, x=0, z=4.5, s=1, rot=(0, 0, 0)):
    """Memasang makhluk mikro f di tengah petak; intinya disembunyikan (digambar alat saat diberi pewarna)."""
    def g():
        with Kumpul() as k: f()
        for o in k.isi:
            if o.type in ('MESH', 'CURVE') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('inti', 'anak inti')): o.hide_render = True
        induk(k.isi, (x, 0, z), rot, s)
    return g
def _anabaena():
    a = _acak(4); m, h = mat('sel anabaena', '#3f9f86', .35, lapis=.5, sss=.25), _bening7('heterosista', '#cfe9b8', .75)
    for i in range(12): x = -4.95 + .90 * i; bola(.50, (x, 0, .42 * sin(i * .55)), h if i == 7 else m, (1.02, 1, 1.04) if i != 7 else (1.2, 1.2, 1.25), 28)
def _basil_kolam(): a = _acak(5); _basil_([(a.uniform(-4.4, 4.4), a.uniform(-.3, .3), a.uniform(-2.9, 2.9), a.uniform(0, 3.1), a.uniform(1.2, 1.7)) for _ in range(15)], .33, '#e2c9a0')
def mh7_mikro():
    """Delapan petak 12 x 9 satuan (4 x 2), tanpa inti: Paramecium, ameba, euglena, spirogyra (tiga sel); diatom, bakteri batang, sianobakteri berantai, kosong. Tengah petaknya di tengah gambar kecilnya."""
    z = 4.5 - .5
    for i, f in enumerate((_tanpa_inti(lambda: _paramecium(9.6, 1), 0, z), _tanpa_inti(lambda: _ameba(2), -.4, z, 1.60), _tanpa_inti(lambda: _euglena(6.0, 1), -1.6, z), _tanpa_inti(lambda: _spirogyra(3, 3.6, 1.0), 0, z), _tanpa_inti(lambda: _diatom(9.4), 0, z), _tanpa_inti(_basil_kolam, 0, z), _tanpa_inti(_anabaena, 0, z))):
        with Kumpul() as g: f()
        induk(g.isi, (-24 + 12 * (i % 4 + .5), 0, 9 - 9 * (i // 4 + 1) + .5))
    return _selesai(48, 0, (0, 0, 0), .12)
def _mito(x, y, z, s, q=0):
    m, d = mat('mitokondria7', '#e2693a', .4, lapis=.4, sss=.2), mat('lipatan mitokondria', '#f6b48c', .5)
    with Kumpul() as g: bola(1, (0, 0, 0), m, (1.0, .5, .52), 36); [pipa([(-.62 + .31 * i, -.44, -.26), (-.55 + .31 * i, -.52, 0), (-.62 + .31 * i, -.44, .26)], .05, d, sisi=4) for i in range(5)]
    return induk(g.isi, (x, y, z), (0, q, 0), s)
def mh7_dua_sel():
    """Dua sel yang dibuka sisi depannya, 36 x 21 satuan, tiga satuan teratas kosong untuk judul. Kiri: bakteri (x -17..-3) dengan benang DNA tanpa selubung. Kanan: sel berinti (x 1..17) dengan inti berselubung, mitokondria, dan ribosom."""
    a = _acak(3); w, mb, si = mat('dinding bakteri', '#e39a4a', .5, lapis=.3, sss=.15), mat('membran bakteri', '#f6d28a', .5, sss=.2), mat('sitoplasma bakteri', '#fbeec4', .6, sss=.2)
    with Kumpul() as g:
        for r, L, m in ((3.5, 3.1, w), (3.12, 3.1, mb), (2.86, 3.1, si)): bubut([(r * sin(q), -L - r * cos(q)) for q in [pi / 2 * i / 14 for i in range(15)]] + [(r * cos(q), L + r * sin(q)) for q in [pi / 2 * i / 14 for i in range(15)]], m, a0=0, a1=pi, seg=64, tutup=False).modifiers.new('t', 'SOLIDIFY').thickness = .20
    induk(g.isi, (-10.2, 0, 0), (0, pi / 2, 0)); P = []; k = 150
    for i in range(k): q = 2 * pi * i / k; P.append((-10.2 + 3.3 * cos(q) * (.55 + .45 * sin(5 * q + .4)) + .5 * sin(11 * q), -.5 + .5 * sin(7 * q), 1.25 * sin(q) * (.6 + .4 * cos(4 * q)) + .45 * cos(9 * q)))
    pipa(P, .15, mat('dna bakteri', '#7a4fc4', .35, lapis=.5), siklik=True, sisi=6); rb = mat('ribosom7', '#4f7f9f', .5); T = []
    while len(T) < 90:
        x, z = a.uniform(-5.6, 5.6), a.uniform(-2.5, 2.5)
        if hypot(max(0, abs(x) - 3.1), z) < 2.5: T.append((-10.2 + x, a.uniform(.2, .9), z, .14))
    _butiran(T, rb, 'ribosom', 2); f = mat('flagel bakteri', '#c98a4a', .5); [pipa([(-16.7 + .0, .4, z0), (-17.0, .4, z0 + .5 * s), (-17.3, .4, z0 + 1.1 * s), (-17.0, .4, z0 + 1.8 * s), (-17.4, .4, z0 + 2.5 * s), (-17.1, .4, z0 + 3.2 * s)], .09, f, sisi=5) for z0, s in ((.3, 1), (-.3, -1))]
    [antara((-10.2 + x, .6, q * 3.55), (-10.2 + x + a.uniform(-.2, .2), .6, q * 4.15), .05, f, .03) for x in [-3 + .75 * i for i in range(9)] for q in (-1, 1)]
    # sel berinti: mangkuk bulat yang depannya terbuka
    m1, m2 = mat('membran sel7', '#5fb7a0', .45, lapis=.3, sss=.2), mat('sitoplasma sel7', '#dff3ea', .6, sss=.2); C = V((9.4, 0, 0)); R = 7.4
    for r, m in ((R, m1), (R - .35, m2)): lembar(lambda i, j, r=r: (C.x + r * 1.03 * sin(pi / 2 * j) * cos(2 * pi * i) * (1 + .03 * sin(3 * 2 * pi * i)), .1 + r * .55 * cos(pi / 2 * j), C.z + r * sin(pi / 2 * j) * sin(2 * pi * i) * (1 + .03 * sin(3 * 2 * pi * i))), 96, 28, m, tebal=.3)
    N = C + V((-.6, -.2, .7)); bubut([(3.05 * sin(q), -3.05 * cos(q)) for q in [pi * i / 40 for i in range(41)]], mat('selubung inti', '#a06ad0', .4, lapis=.4, sss=.2), tuple(N), a0=0, a1=pi, seg=60, tutup=False).modifiers.new('t', 'SOLIDIFY').thickness = .28; bubut([(2.72 * sin(q), -2.72 * cos(q)) for q in [pi * i / 40 for i in range(41)]], mat('isi inti7', '#ead9fa', .6, sss=.2), tuple(N), a0=0, a1=pi, seg=60, tutup=False); K = [tuple(N + V((1.85 * cos(q) * (.6 + .4 * sin(4 * q)) + .3 * sin(9 * q), -.35 + .3 * sin(6 * q), 1.75 * sin(q) * (.65 + .35 * cos(5 * q)) + .3 * cos(8 * q)))) for q in [2 * pi * i / 130 for i in range(130)]]; pipa(K, .15, mat('dna bakteri', '#7a4fc4', .35, lapis=.5), siklik=True, sisi=6); bola(.62, tuple(N + V((.9, -.2, -.9))), mat('anak inti7', '#5f2a8c', .45, lapis=.4), seg=28)
    for x, z, s, q in ((4.6, -3.4, 1.35, .5), (-4.7, -3.2, 1.30, -.6), (4.9, 2.9, 1.2, -.9), (.6, -5.3, 1.25, .1), (-5.2, 2.4, 1.05, 1.1)): _mito(C.x + x, -.1, C.z + z, s, q)
    T = []
    while len(T) < 110:
        x, z = a.uniform(-6.6, 6.6), a.uniform(-6.6, 6.6)
        if hypot(x, z) < 6.5 and hypot(x + .6, z - .7) > 3.5: T.append((C.x + x, a.uniform(.3, 1.2), C.z + z, .13))
    _butiran(T, rb, 'ribosom', 2); return _selesai(36, 0, (0, 0, 1), .10)
def _kotak_nasi():
    """Kotak bekal terbuka: nasi putih, telur dadar gulung, buncis, dan wortel; alasnya z = 0, lebarnya 9."""
    a = _acak(7); m = mat('kotak bekal', '#e2503c', .35, lapis=.5); L, W, H = 9.0, 6.2, 2.3; [kubus(u, p, m, .10) for u, p in (((L, .3, H), (0, -W / 2, H / 2)), ((L, .3, H), (0, W / 2, H / 2)), ((.3, W, H), (-L / 2 + .15, 0, H / 2)), ((.3, W, H), (L / 2 - .15, 0, H / 2)), ((L, W, .25), (0, 0, .13)), ((.18, W - .3, H * .8), (1.35, 0, H * .42)))]
    kubus((5.6, 5.6, 1.5), (-1.55, 0, .95), mat('dasar nasi7', '#f4f1e8', .8), .1); nasi = mat('butir nasi7', '#fdfbf4', .5, lapis=.25, sss=.35); T = []
    for _ in range(1500): x, y = a.uniform(-4.2, 1.1), a.uniform(-2.7, 2.7); T.append((x, y, 1.72 + .38 * sin(pi * (x + 4.3) / 5.6) * sin(pi * (y + 2.8) / 5.6) + a.uniform(-.05, .08), .125))
    _butiran(T, nasi, 'nasi', 2, (1.75, .85, .85)); [antara((2.75 + .05 * i, -2.55 + 1.05 * i, 1.65), (2.80 + .05 * i, -1.65 + 1.05 * i, 1.70), .78, mat('dadar gulung', '#f4c542', .5, sss=.2, ragam=.3, gelap='#dba02a', frek2=3), .76, tumpul=.12) for i in range(3)]; [antara((1.9 + a.uniform(0, 1.4), .95 + .16 * i, 1.6 + .10 * (i % 3)), (3.4 + a.uniform(0, .7), 1.0 + .16 * i, 1.7 + .10 * (i % 3)), .17, mat('buncis', '#4f9a3a', .4, lapis=.3), .15) for i in range(11)]
def mh7_nasi():
    """Dua petak 18 x 15 satuan: kotak nasi di atas meja, dan kotak nasi di rak kulkas."""
    k = kayu('meja bekal', '#c98d52', '#8f5c2e', .6, 'X', .35, .3)
    with Kumpul() as g: kubus((17.0, 8.2, 1.0), (0, .6, -.5), k, .2); [antara((x, 1.5, -1), (x * 1.05, 1.5, -4.4), .5, k, .38) for x in (-7.2, 7.2)]
    induk(g.isi, (-9, 0, -2.2)); w, dl, b = mat('dinding kulkas', '#dfe9f2', .35, lapis=.4), mat('dalam kulkas', '#f4f9fd', .3, lapis=.5), mat('rak kulkas', '#bfe0ee', .08, lapis=1, alfa=.75)
    with Kumpul() as g:
        kubus((16.6, .6, 14.0), (0, 5.4, .2), dl, .1); [kubus((.9, 9.6, 14.0), (q * 7.9, .9, .2), w, .3) for q in (-1, 1)]; kubus((16.7, 9.6, .9), (0, .9, 7.0), w, .3); kubus((16.7, 9.6, .9), (0, .9, -6.6), w, .3); kubus((14.9, 8.6, .28), (0, .8, -2.35), b, .08); kubus((14.9, .3, .5), (0, -3.5, -2.35), _besi('#cfd6df', .25), .1); kubus((14.9, 8.6, .22), (0, .8, 4.35), b, .08); kubus((3.4, .25, 1.0), (0, 5.0, 5.8), pijar('lampu kulkas', '#eaf6ff', 3), .1)
        [bubut(_lengkung([(.02, 0), (.85, 0), (.9, .1), (.9, h * .6), (.45, h * .85), (.45, h)], 4) + [(0, h)], mat('botol kulkas' + c, c, .15, lapis=1), (x, 2.6, -6.1), seg=40) for x, h, c in ((-5.6, 3.2, '#6fae4a'), (-3.4, 2.8, '#f0b429'), (4.4, 3.1, '#d9493a'))]; [bola(.95, (x, 1.8, -5.2), mat('apel kulkas', '#c9382c', .25, lapis=.6), seg=30) for x in (0, 1.9)]
    induk(g.isi, (9, 0, -.2)); [induk([o for o in _jadi(_kotak_nasi)], (x, y, z), (0, 0, q)) for x, y, z, q in ((-9, .4, -2.15, .12), (9, .3, -2.35, -.10))]; return _selesai(36, 16, (0, 0, 0), .10)
def _jadi(f):
    with Kumpul() as g: f()
    return g.isi

# ---------- pelajaran 7: roti berjamur, lumut kerak, bagian jamur ----------
BERCAK = (((-.62, 2.12, '#5f8f86'), (.48, 1.18, '#6d9a8a'), (.92, 2.38, '#7fa58f'), (-.72, .78, '#5a877f')), ((), (.07, .06, 0, 0), (.24, .20, .08, .06), (.44, .52, .26, .22), (.62, .80, .42, .44)))
def _roti_depan(k):
    _iris_roti(.55); T = [(x, z, r, w) for (x, z, w), r in zip(*[BERCAK[0], BERCAK[1][k] or (0,) * 4]) if r > 0]
    if T: _bercak_jamur(T, -.30, 3, muda=k < 2, rambut=1300 if k > 1 else 2600)
def _roti_potong(k):
    """Potongan roti dari samping, 3,1 x 1,5: muka berjamurnya di atas. Benangnya menembus makin dalam lebih cepat daripada bercaknya melebar."""
    a = _acak(9); isi = '#f4e3bf'; kubus((3.0, .5, 1.45), (0, 0, .75), mat('isi roti ' + isi, isi, .92, benjol=1.0, frek=11, jarak=.05, sss=.12, ragam=.22, gelap=campur(isi, '#c79a5a', .35), frek2=5), .03); [kubus((.12, .52, 1.47), (q * 1.52, 0, .75), mat('kulit roti #b8743a', '#b8743a', .7, benjol=.25, frek=14), .03) for q in (-1, 1)]; D = []; w1, w2 = warna('#ffffff'), warna('#e9f0ea')
    for (x, z, w), r, jauh in zip(BERCAK[0], BERCAK[1][k] or (0,) * 4, (0, .55, .95, 1.25, 1.42)[k:k + 1] * 4):
        if r <= 0: continue
        for _ in range(int(16 + 150 * r)):
            p = V((x + a.gauss(0, r * .55), -.262, 1.47)); q = -pi / 2 + a.gauss(0, .55); P = [tuple(p)]; n = max(3, int(jauh * a.uniform(.45, 1) / .07))
            for _ in range(n):
                q += a.gauss(0, .28); q = -pi / 2 + (q + pi / 2) * .93; p = p + V((cos(q) * .07, 0, sin(q) * .07))
                if abs(p.x) > 1.42 or p.z < .05: break
                P.append(tuple(p))
            if len(P) > 2: D.append((P, [.0085] * (len(P) - 1) + [.004], w1, w2))
        T = [(x + a.gauss(0, r * .45), a.uniform(-.24, .2), 1.50 + a.uniform(0, .10) * min(1, r * 3), a.uniform(.016, .032)) for _ in range(int(900 * r))]; (_butiran(T, mat('spora ' + w, w, .95, ragam=.5, gelap=campur(w, '#1c2b2a', .3), frek2=3), 'spora', 1) if k > 1 else None)
        for _ in range(int(500 * r + 40)): u = x + a.gauss(0, r * .6); h = a.uniform(.05, .16); D.append(([(u, a.uniform(-.25, .2), 1.46), (u + a.gauss(0, .03), a.uniform(-.27, .2), 1.46 + h)], [.007, .004], w1, w1))
    if D: _pembuluh(D, _mw('benang jamur roti', .9, sss=.25), 4, 'benang jamur')
def mh7_roti():
    """Sepuluh petak 9 x 8,5 satuan (5 x 2). Baris atas: muka seiris roti, dari bersih sampai penuh bercak. Baris bawah: potongannya dari samping pada tahap yang sama, benang putihnya menembus ke dalam."""
    return _kisi([_skala(lambda k=k: _roti_depan(k), 2.45, .3) for k in range(5)] + [_skala(lambda k=k: _roti_potong(k), 2.55, 2.2) for k in range(5)], 5, 9, 8.5, 6, .1)
def _batu_datar(b=1, w=('#8d8f94', '#a5a7ab', '#74777d'), kerak=0, pucat=None):
    """Batu pipih selebar 10 satuan; kerak: luas bercak lumut kerak (0 sampai 1)."""
    C = [warna(c) for c in w]; L = [warna(c) for c in ('#b9c9a4', '#d5dfc0', '#8fa582', '#e0a03c')]; pusat = [(-1.9, .5, 1.75, 0), (1.3, -.9, 1.75, 0), (3.3, .5, 1.15, 3), (-3.9, -.6, .95, 3), (.1, 1.4, 1.1, 0), (-.6, -2.1, .75, 3), (3.2, -1.5, .9, 0), (-2.4, -1.9, .7, 0)]
    def f(i, j): q, t = 2 * pi * i, pi * j; r = 1 + .10 * _de(cos(q) * sin(t) * 1.3 + b, sin(q) * sin(t) * 1.3, cos(t) * 1.3) + .04 * _de(cos(q) * 4, sin(q) * 4 * sin(t), cos(t) * 4 + b); return 5.0 * r * sin(t) * cos(q), 3.1 * r * sin(t) * sin(q), 1.9 + 1.9 * r * cos(t)
    def wr(X, Y, Z):
        c = _aduk(_aduk(C[0], C[1], .5 + 1.4 * _de(X * .9, Y * .9, Z * .9 + b)), C[2], max(0, 1.6 * _de(X * 3.4, Y * 3.4, Z * 3.4)))
        if Z > .9:
            for x, y, r, k in pusat:
                d = hypot(X - x, (Y - y) * 1.0) / (r * max(.001, kerak)) + .30 * _de(X * 2.6, Y * 2.6, k + 2)
                if kerak and d < 1: g = L[k] if k == 3 else _aduk(L[0], L[1], .5 + 1.4 * _de(X * 5, Y * 5, 3)); c = _aduk(g, L[1] if k != 3 else warna('#f2c266'), max(0, (d - .72) / .28)); break
        return c
    return _medan(f, wr, 300, 190, _mw('batu kerak7', .92, benjol=.8, frek=6, jarak=.05), 'batu kerak')
def mh7_kerak():
    """Empat petak 12 x 8 satuan: batu kering kosong; benang jamur yang mengering di batu; ganggang yang mengering; lumut kerak yang tumbuh."""
    def jamur_():
        _batu_datar(1); a = _acak(4); D = []
        for _ in range(420): x, y = a.gauss(0, 1.8), a.gauss(-.3, .9); z = 1.9 + 1.9 * max(0, 1 - (x / 5) ** 2 - (y / 3.1) ** 2) ** .5; p = V((x, y, z + .02)); d = V((a.gauss(0, 1), a.gauss(0, 1), a.uniform(0, .35))).normalized(); D.append(([tuple(p), tuple(p + d * .35 + V((0, 0, .10))), tuple(p + d * .75)], [.030, .024, .010], warna('#e6e1d2'), warna('#b9ad94')))
        _pembuluh(D, _mw('hifa kering', .95), 4, 'hifa kering')
    def ganggang_():
        _batu_datar(1); a = _acak(6); T = []
        for _ in range(900): x, y = a.gauss(.2, 1.7), a.gauss(-.4, .8); z = 1.9 + 1.9 * max(0, 1 - (x / 5) ** 2 - (y / 3.1) ** 2) ** .5; T.append((x, y, z + .03, a.uniform(.05, .11)))
        _butiran(T, mat('ganggang kering', '#a3a06a', .95, ragam=.6, gelap='#7f7a4c', frek2=3), 'ganggang kering', 1, (1.3, 1.1, .5))
    return _kisi([lambda: _batu_datar(1), jamur_, ganggang_, lambda: _batu_datar(1, kerak=1)], 4, 12, 8, 24, .1)
def _payung(x, y, z, h, r, w='#c9572f', belah_=False, b=1):
    """Jamur berpayung setinggi h dengan tudung berjari-jari r. belah_: separuh belakangnya saja, supaya bilah dan tangkainya terlihat."""
    a = _acak(b); a0, a1 = (0, pi) if belah_ else (0, 2 * pi); t, k = mat('tudung jamur' + w, w, .45, lapis=.35, ragam=.35, gelap=campur(w, '#5a1f10', .4), frek2=2), mat('tangkai jamur', '#f6ecd6', .7, sss=.2, benjol=.2, frek=12); Z = h - r * .62
    bubut([(r * .98, Z - .02), (r * 1.02, Z + .06), (r * .94, Z + r * .26), (r * .70, Z + r * .50), (r * .38, Z + r * .62), (0, Z + r * .66)], t, (x, y, z), a0=a0, a1=a1, seg=72); bubut([(0, Z + r * .50), (r * .5, Z + r * .40), (r * .88, Z + r * .10), (r * .97, Z - .01), (r * .97, Z - .03)], mat('daging jamur', '#fbf3e2', .7, sss=.25), (x, y, z), a0=a0, a1=a1, seg=72)
    g = mat('bilah jamur', '#e2c39a', .8); n = 46
    for i in range(n):
        q = a0 + (a1 - a0) * (i + .5) / n; e = V((cos(q), sin(q), 0)); jala('bilah', [tuple(V((x, y, z)) + e * u + V((0, 0, v))) for u, v in ((r * .20, Z + r * .36), (r * .95, Z - .01), (r * .90, Z + r * .08), (r * .5, Z + r * .40), (r * .2, Z + r * .45))], [(0, 1, 2, 3, 4)], g, halus=False).modifiers.new('t', 'SOLIDIFY').thickness = .04
    bubut([(0, 0), (r * .24, 0), (r * .22, h * .12), (r * .165, h * .45), (r * .185, Z + r * .42), (0, Z + r * .46)], k, (x, y, z), a0=a0, a1=a1, seg=48)
    if belah_: lempeng([(-r * .24, 0), (r * .24, 0), (r * .22, h * .12), (r * .165, h * .45), (r * .185, Z + r * .42), (-r * .185, Z + r * .42), (-r * .165, h * .45), (-r * .22, h * .12)], .05, mat('irisan jamur', '#fdf7ea', .7, sss=.25), (x, y - .01, z), (pi / 2, 0, 0), tumpul=.01); lempeng(_lengkung([(r * 1.0, Z + .02), (r * .93, Z + r * .25), (r * .69, Z + r * .48), (r * .38, Z + r * .60), (0, Z + r * .64), (-r * .38, Z + r * .60), (-r * .69, Z + r * .48), (-r * .93, Z + r * .25), (-r * 1.0, Z + .02)], 4) + [(-r * .90, Z + r * .10), (-r * .72, Z + r * .26), (-r * .5, Z + r * .39), (-r * .2, Z + r * .45), (r * .2, Z + r * .45), (r * .5, Z + r * .39), (r * .72, Z + r * .26), (r * .90, Z + r * .10)], .05, mat('irisan jamur', '#fdf7ea', .7, sss=.25), (x, y - .02, z), (pi / 2, 0, 0), tumpul=.01)
def mh7_jamur():
    """Jamur berpayung di tanah yang dipotong, 34 x 25 satuan. Permukaan tanah di z = -3. Kiri: utuh (x -8). Kanan: dibelah (x 6). Benang jamur menyebar di dalam tanah."""
    a = _acak(5); zt = -3.0; tanah = mat('tanah jamur', '#6b4a33', .97, benjol=.9, frek=5, jarak=.08, ragam=.4, gelap='#4f3525', frek2=1.6); kubus((33.6, 7.5, 9.0), (0, 3.2, zt - 4.5), tanah, .5, seg=5); lembar(lambda i, j: (-16.8 + 33.6 * i, -.5 + 7.4 * j, zt + .12 + .18 * _de(i * 14, j * 4)), 90, 20, mat('humus jamur', '#4a3324', .97, benjol=1, frek=8, jarak=.08), tebal=.3)
    _payung(-7.6, 1.2, zt, 11.6, 5.4, '#c9572f', False, 1); _payung(6.6, .4, zt, 11.8, 5.6, '#c9572f', True, 2); _payung(-14.0, 1.6, zt, 3.6, 1.6, '#d4663a', False, 3); _payung(.1, 1.8, zt, 5.0, 2.2, '#d4663a', False, 4); D = []
    from adegan_tanah8 import _benang
    for x0 in (-14, -7.6, .1, 6.6):
        for _ in range(13 if x0 in (-7.6, 6.6) else 7): q = -pi / 2 + a.uniform(-1.15, 1.15); _benang(D, (x0 + a.uniform(-.7, .7), zt - .1), (cos(q), sin(q)), a.uniform(5, 11), .062, a, lambda x, z: -.62, .20, .16, 3, ('#fdfaf0', '#efe4cc'), .34, lambda x, z: abs(x) < 16.2 and zt - 8.4 < z < zt + .05)
    _pembuluh(D, _mw('benang jamur tanah', .7, sss=.2), 5, 'miselium'); _daunan([((x, a.uniform(-.4, 4), zt + .3), (cos(q), sin(q), a.uniform(-.05, .3)), (a.gauss(0, .2), a.gauss(0, .2), 1), l, l * .5, a.uniform(-.4, .8), .2, c, campur(c, '#f0cf84', .2)) for x, q, l, c in [(a.uniform(-16, 16), a.uniform(0, 6.3), a.uniform(1.2, 2.1), a.choice(('#a8662c', '#8a4e22', '#c98a3a'))) for _ in range(38)]], _mw('daun gugur', .7, .1, .04), 7); return _selesai(34, 6, (0, 0, 0), .10)

# ---------- pelajaran 8: batang di air merah, irisan batang, delapan tumbuhan ----------
def _tajuk_lumut(S, D, x, z, n=7, b=1, H=3.0, merah=0, s=1):
    """Serumpun lumut daun yang dibesarkan: batang kecil berdaun rapat, beberapa bertangkai spora."""
    a = _acak(b)
    for i in range(n):
        u = V((x + (i - (n - 1) / 2) * .62 * s + a.uniform(-.1, .1), a.uniform(-.5, .5) * s, z)); h = H * a.uniform(.72, 1.05); e = u + V((a.gauss(0, .12) * s, 0, h)); S.append(([tuple(u), tuple(u.lerp(e, .5)), tuple(e)], [.075 * s, .065 * s, .04 * s], warna('#8a7a3a'), warna('#7f9a3f')))
        for k in range(46): t = .06 + .94 * k / 45; c = u.lerp(e, t); q = 2.39996 * k; D.append((tuple(c), (cos(q), sin(q) * .8, .62), (0, 0, 1), .62 * s * (1.05 - .25 * t), .15 * s, .25, .1, *(('#5f8f2f', '#93bf4a') if k % 3 else ('#4a7a2a', '#7fae3c'))))
        if i % 2: g = e + V((a.gauss(0, .1), 0, a.uniform(1.6, 2.2))) * s; S.append(([tuple(e), tuple(e.lerp(g, .6)), tuple(g)], [.034 * s, .030 * s, .026 * s], warna('#a3642f'), warna('#c98146'))); f = g + V((.22, 0, .42)) * s; S.append(([tuple(g), tuple(g.lerp(f, .3)), tuple(g.lerp(f, .7)), tuple(f)], [.04 * s, .12 * s, .11 * s, .03 * s], warna('#9a5f2a'), warna('#d99a52')))
def _bibit(kind, S, D, x, z, merah=False):
    """Batang yang dicelupkan ke air, 'jagung' atau 'pacar'. merah: batang dan tulang daunnya diwarnai merah."""
    a = _acak(4 if kind == 'jagung' else 7); m1, m2 = ('#c8281f', '#e2574a') if merah else (('#a9c96a', '#8fbf55') if kind == 'jagung' else ('#cfe0a8', '#b5d58a'))
    if kind == 'jagung':
        J = [[], [], []]; _jagung(J, S, x, 0, z, 15.5, 4, 7, (lambda i, n: _hijau_daun('#3f8a38', '#6fae4a', '#d23a30')) if merah else None, 1.25, .12, 5.8, False, 0, (m1, m2), 1.35, .36, .92, (1.5, 2.1), .62, .12); _pasang_daun(J, _mw('daun jagung', .62, .06, .06, benjol=.15, frek=20, jarak=.01))
    else:
        B = [V((x + .18 * sin(t * 5), 0, z + 12.4 * t)) for t in [i / 12 for i in range(13)]]; S.append(([tuple(p) for p in B], [.62 - .30 * i / 12 for i in range(13)], warna(m1), warna(m2)))
        for i in range(15):
            t = .34 + .64 * i / 14; p = B[int(t * 12)]; q = 2.39996 * i; e = V((cos(q), sin(q) * .6 - .15, .42)); c = p + e.normalized() * .8; S.append(([tuple(p), tuple(p.lerp(c, .5)), tuple(c)], [.12, .09, .07], warna(m1), warna(m2))); l = 3.3 * (1.05 - .45 * t); D.append((tuple(c), tuple(e), (0, -.5, 1), l, l * .34, .75, .25, '#3f8f3a', '#7fc05c'))
def _bunga_pacar(x, z):
    m = [mat('bunga pacar%d' % i, w, .45, sss=.3) for i, w in enumerate(('#ef6a8f', '#f78fae'))]
    for dx, y, dz, s in ((-1.7, -1.2, 9.3, 1), (1.6, -1.0, 10.6, .95), (.1, -1.3, 12.9, 1.05)): [bola(.62 * s, (x + dx + .62 * s * cos(q), y - .1 * i, z + dz + .62 * s * sin(q)), m[i % 2], (1, .32, .82), 26, (0, -q, 0)) for i, q in enumerate([.6, 1.85, 3.1, 4.3, 5.5])]; bola(.22 * s, (x + dx, y - .45, z + dz), mat('pusat pacar', '#fbe08a', .5), seg=18)
def _batang(merah):
    S, D = [], []; X = (-12, 0, 12); z0 = -11.6
    [_tajuk_lumut(S, D, X[0] + dx, z0 + .1, n, b, 3.4, s=1.0) for dx, n, b in ((0, 9, 2),)]; _bibit('jagung', S, D, X[1], z0 + .2, merah); _bibit('pacar', S, D, X[2], z0 + .2, merah)
    if merah:
        S = [k for k in S if k[2] != warna('#8a7a3a')]; S += [([(X[0] + (i - 4) * .62, -.6, z0 + .1), (X[0] + (i - 4) * .62, -.6, z0 + 1.0)], [.16, .10], warna('#c8281f'), warna('#e2574a')) for i in range(9)]
    _pembuluh(S, _mw('batang celup', .35, .4, .15), 10, 'batang'); _daunan(D, _mw('daun celup', .45, .25, .10), 14, lambda t: sin(pi * min(1, t * .93 + .06) ** .72) ** .85)
    (_bunga_pacar(X[2], z0) if True else None); kc = kaca('gelas celup', '#f6fbff', 0, 1.38); air = mat('air merah7', '#d8342c', .05, lapis=1, alfa=.62)
    for x in X: tanpa_bayang(bubut([(0, 0), (2.7, 0), (2.9, .12), (3.1, 5.4), (2.96, 5.4), (2.76, .32), (0, .28)], kc, (x, 0, z0 - .7), seg=96)); bubut([(0, .32), (2.74, .34), (2.80, 1.9 if x > -5 else 1.5), (0, 1.9 if x > -5 else 1.5)], air, (x, 0, z0 - .7), seg=80)
    return _selesai(36, 7, (0, 0, 0), .10)
def mh7_batang():
    """Tiga gelas berisi air merah, 36 x 27 satuan, dasarnya di z = -12,3: serumpun lumut (x -12), bibit jagung (x 0), dan pacar air (x 12)."""
    return _batang(False)
def mh7_batang_merah():
    """Gambar yang sama persis dengan mh7_batang, tetapi batang dan tulang daunnya merah; dipakai alat sebagai lapisan yang dibuka dari bawah."""
    return _batang(True)
def _irisan(jenis, x=0, z=0, R=4.3):
    """Batang yang dipotong melintang, mukanya menghadap kamera. jenis: lumut, jagung (berkas tersebar), pacar (berkas melingkar)."""
    a = _acak(6); W = {'lumut': ('#7f9a3f', '#cfdd9a'), 'jagung': ('#6fa544', '#e4efc0'), 'pacar': ('#7fae55', '#e9f2cf')}[jenis]; r = R * (.62 if jenis == 'lumut' else 1); silinder(r, 1.2, (x, .6, z), mat('kulit irisan ' + jenis, W[0], .6, lapis=.2, benjol=.2, frek=8), .12, (pi / 2, 0, 0), 96); silinder(r * .94, .08, (x, -.60, z), mat('isi irisan ' + jenis, W[1], .7, sss=.2), .02, (pi / 2, 0, 0), 96); u = .56 * R / 4.3; T = [(x + X, -.50, z + Z, u * .56) for X, Z in [(u * (i + .5 * (j % 2)), u * .87 * j) for i in range(-10, 11) for j in range(-11, 12)] if hypot(X, Z) < r * .90]
    _butiran(T, mat('sel irisan ' + jenis, campur(W[1], '#ffffff', .25), .5, lapis=.3, sss=.25), 'sel irisan', 2)
    P = [(.5 * r * sqrt(k_ / 26) * 1.72 * cos(2.39996 * k_), .5 * r * sqrt(k_ / 26) * 1.72 * sin(2.39996 * k_)) for k_ in range(1, 27)] if jenis == 'jagung' else [(r * .66 * cos(2 * pi * i / 11), r * .66 * sin(2 * pi * i / 11)) for i in range(11)] if jenis == 'pacar' else []
    for u, v in P: s = .42 if jenis == 'jagung' else .60; bola(s, (x + u, -.72, z + v), mat('selubung berkas', '#f6f0c9', .5, sss=.2), (1, .5, 1.15), 28); [bola(s * k_, (x + u + s * dx, -.98, z + v + s * dz), mat('pembuluh merah', '#c8281f', .35, lapis=.6), (1, .5, 1), 22) for dx, dz, k_ in ((-.34, .05, .34), (.34, .05, .34), (0, -.42, .22), (0, .46, .20))]
def mh7_irisan():
    """Tiga petak 10 x 10 satuan: irisan batang lumut, jagung, dan pacar air."""
    [_irisan(j, -10 + 10 * i, 0) for i, j in enumerate(('lumut', 'jagung', 'pacar'))]; return _selesai(30, 0, (0, 0, 0), .10)
def _daun_majemuk(S, D, p, d, L, n, l, w, lentur=.6, kaku=False, b=1, warna_=('#3f8a35', '#7fbf55'), tebal=.05):
    """Pelepah menyirip dari p ke arah d sepanjang L dengan n pasang anak daun sepanjang l dan selebar w."""
    d = V(d).normalized(); P = [V(p)]; k = 18; v = d.copy()
    for i in range(k): P.append(P[-1] + v * L / k); v = (v + V((0, 0, -lentur / k * 1.6))).normalized()
    S.append(([tuple(u) for u in P], [tebal * (1.1 - .7 * i / k) for i in range(k + 1)], warna('#7a5a34'), warna('#8fae4a')))
    for j in range(1, n + 1):
        t = .10 + .88 * j / n; i = min(k - 1, int(t * k)); c = P[i].lerp(P[i + 1], t * k - i); f = (P[i + 1] - P[i]).normalized(); s = f.cross(V((0, -1, 0))).normalized(); e = l * (sin(pi * min(1, .10 + t * .90)) ** .6 if not kaku else min(1, 3 * t) * min(1, 5 * (1.02 - t)) ** .5)
        for o in (-1, 1): h = (s * o + f * (.55 if kaku else .25)).normalized(); D.append((tuple(c), tuple(h), (0, -1, .2), e, w, .10 if kaku else .35, .15, *warna_))
def _suplir():
    a = _acak(3); _pot(1.9, 2.3); S, D = [], []
    for i in range(13):
        q = pi * (.12 + .76 * i / 12) + a.uniform(-.08, .08); d = V((cos(q) * 1.0, a.uniform(-.5, .3), .55 + .75 * sin(q))); L = a.uniform(4.6, 6.0); P = [V((0, 0, 2.0))]; v = d.normalized()
        for k in range(14): P.append(P[-1] + v * L / 14); v = (v + V((0, 0, -.085))).normalized()
        S.append(([tuple(p) for p in P], [.055 - .03 * k / 14 for k in range(15)], warna('#1f1512'), warna('#4a2c1c')))
        for k in range(4, 15):
            for o in (-1, 1): f = (P[k] - P[k - 1]).normalized(); s = f.cross(V((0, -1, 0))).normalized() * o; c = P[k] + (s + f * .3).normalized() * a.uniform(.25, .75); S.append(([tuple(P[k]), tuple(c)], [.022, .015], warna('#2a1a12'), warna('#4a2c1c'))); D.append((tuple(c), tuple((s * .6 + f * a.uniform(-.2, .8)).normalized()), (0, -1, .2), a.uniform(.62, .85), a.uniform(.62, .80), .15, .1, '#4f9a3f', '#93cf66'))
    _pembuluh(S, _mw('tangkai suplir', .4, .3), 5, 'tangkai suplir'); _daunan(D, _mw('daun suplir', .5, .2, .12), 7, lambda t: min(1, t * 1.45) ** .75 * (1 if t < .82 else max(0, 1 - ((t - .82) / .18) ** 2) ** .5)); K = [_halus3([(x, -.5, 2.1), (x * 1.6, -.6, 3.6), (x * 1.9 + .3, -.6, 4.4), (x * 1.9 + .1, -.6, 4.05)], 6) for x in (-.5, .6)]; [pipa([tuple(p) for p in k], .10, mat('daun muda suplir', '#a9c46a', .5), sisi=5) for k in K]
def _semanggi():
    a = _acak(4); S, D = [], []; bubut([(0, 0), (4.3, 0), (4.7, .5), (4.75, 1.3), (4.5, 1.3), (4.4, .6), (0, .45)], _keramik('#c9dfe6'), seg=96); bubut([(0, .5), (4.42, .55), (4.5, 1.05), (0, 1.05)], mat('air semanggi', '#8fcbd6', .05, lapis=1, alfa=.7), seg=80)
    for i in range(15):
        x, y = a.uniform(-3.6, 3.6), a.uniform(-1.0, 1.2); h = a.uniform(2.4, 5.2); c = V((x + a.gauss(0, .3), y, h)); S.append(([(x, y, .8), tuple(V((x, y, .8)).lerp(c, .5) + V((a.gauss(0, .15), 0, 0))), tuple(c)], [.06, .055, .05], warna('#8fae5a'), warna('#a9c96a')))
        for k in range(4): q = pi / 2 * k + pi / 4 + a.uniform(-.1, .1); D.append((tuple(c), (cos(q), sin(q) * .35 - .22, .22 + .55 * sin(q)), (0, -.8, .8), 1.35, 1.25, .12, .06, '#3f9340', '#86c95f'))
    _pembuluh(S, _mw('tangkai semanggi', .5), 6, 'tangkai semanggi'); _daunan(D, _mw('daun semanggi', .45, .3, .10), 8, lambda t: min(1, t * 1.25) * (1 if t < .80 else max(0, 1 - ((t - .80) / .20) ** 2) ** .5))
def _pakis_haji():
    a = _acak(5); S, D = [], []; m = mat('batang pakis haji', '#6b5038', .95, benjol=1, frek=6, jarak=.12); bubut([(0, 0), (1.15, 0), (1.25, .4), (1.10, 2.4), (1.0, 3.2), (.6, 3.5), (0, 3.55)], m, seg=48); [bola(.22, (1.14 * cos(q), 1.14 * sin(q), z), mat('sisik pakis haji', '#8a6a48', .95), (1, 1, .55), 14) for z in [.35 + .36 * i for i in range(8)] for q in [2 * pi * (k + .5 * (int(z / .36) % 2)) / 11 for k in range(11)] if sin(q) < .3]
    for i in range(17): q = pi * (-.10 + 1.2 * i / 16); _daun_majemuk(S, D, (.35 * cos(q), a.uniform(-.4, .4), 3.35), (cos(q), a.uniform(-.55, .35), .62 + .62 * max(0, sin(q))), a.uniform(5.0, 6.0), 26, 1.25, .13, .95, True, i, ('#2f7a30', '#6fae48'), .075)
    _pembuluh(S, _mw('pelepah pakis haji', .5), 6, 'pelepah'); _daunan(D, _mw('daun pakis haji', .35, .4, .04), 4, lambda t: min(1, .55 + 3 * t) * (1 - t) ** .5); bubut(_lengkung([(.02, 0), (.62, .1), (.80, .9), (.62, 2.0), (.25, 2.7), (0, 2.85)], 5), mat('runjung pakis haji', '#d9a24a', .8, benjol=1, frek=9, jarak=.12), (0, -.9, 3.45), seg=48)
def _melinjo():
    a = _acak(6); S, D = [], []; B = _halus3([(-4.6, 0, 7.6), (-2.0, 0, 6.6), (1.0, 0, 6.0), (4.4, 0, 4.6)], 12); S.append(([tuple(p) for p in B], [.22 - .12 * i / (len(B) - 1) for i in range(len(B))], warna('#7a5a3a'), warna('#6f8f3f')))
    for i in range(6):
        c = B[int((.12 + .17 * i) * (len(B) - 1))]
        for o in (-1, 1): e = V((.45, -.25, o * (1.0 if o > 0 else .75))).normalized(); q = c + e * .45; S.append(([tuple(c), tuple(q)], [.07, .05], warna('#6f8f3f'), warna('#6f8f3f'))); D.append((tuple(q), tuple(e), (0, -1, .1), a.uniform(3.0, 3.6), a.uniform(1.15, 1.4), .45, .22, '#2f7a2f', '#6fb04a'))
    _pembuluh(S, _mw('ranting melinjo', .6), 7, 'ranting'); _daunan(D, _mw('daun melinjo', .28, .6, .05), 12, lambda t: sin(pi * min(1, t * .92 + .05) ** .85) ** .8)
    for i, (x, z) in enumerate(((-2.7, 4.9), (-2.2, 3.7), (-1.5, 4.75), (.2, 4.2), (.75, 3.0), (1.35, 3.95), (2.9, 3.1), (3.4, 2.1))): bola(.52, (x, -.95, z), mat('biji melinjo%d' % (i % 3), ('#d8341f', '#e2542a', '#e39a2e')[i % 3], .22, lapis=.8, sss=.15), (.74, .74, 1.15), 30); pipa([(x, -.9, z + .55), (x + .1, -.6, z + 1.1), (x + .35, -.2, z + 1.7)], .045, mat('tangkai melinjo', '#7f9a4a', .6), sisi=4)
def _pinus7():
    a = _acak(7); S, D, G = [], [], []; B = _halus3([(-4.4, 0, 2.0), (-1.6, 0, 3.6), (1.5, 0, 5.2), (4.0, 0, 7.6)], 12); S.append(([tuple(p) for p in B], [.36 - .20 * i / (len(B) - 1) for i in range(len(B))], warna('#6b4a34'), warna('#8a6242')))
    for q, l, t in ((1.9, 2.8, .30), (.1, 3.0, .38), (2.1, 2.4, .62), (.2, 2.6, .70)): c = B[int(t * (len(B) - 1))]; e = c + V((cos(q) * l, -.3, sin(q) * l)); S.append(([tuple(c), tuple(c.lerp(e, .5) + V((0, 0, .1))), tuple(e)], [.18, .14, .10], warna('#6b4a34'), warna('#8a6242'))); G.append((c, e))
    G.append((B[len(B) // 2], B[-1]))
    for c, e in G:
        for k in range(150): t = .25 + .78 * a.random(); p = c.lerp(e, t); d = (e - c).normalized(); q = a.uniform(0, 6.3); u = d.orthogonal().normalized(); v = d.cross(u); h = (d * a.uniform(.35, .9) + u * cos(q) + v * sin(q)).normalized(); l = a.uniform(1.3, 2.0); S.append(([tuple(p), tuple(p + h * l * .55), tuple(p + h * l + V((0, 0, -.10)))], [.030, .026, .008], warna(a.choice(('#2f6b3a', '#3f7f42', '#4f8f48'))), warna('#86b96a')))
    _pembuluh(S, _mw('ranting pinus', .55, .15), 5, 'ranting pinus')
    for x, z, s in ((-2.6, .9, 1.0), (.9, 2.6, .88)):
        with Kumpul() as g:
            for i in range(64): t = (i + .5) / 64; q = 2.39996 * i; r = 1.18 * sin(pi * (.10 + .84 * t)) ** .8; bola(.34 * (1.15 - .5 * t), (r * cos(q), r * sin(q), 2.9 * (1 - t) - .1), mat('sisik runjung%d' % (i % 2), ('#8a5a34', '#a06f42')[i % 2], .8), (1.05, 1.05, .5), 18, (.0, .55 * cos(q), .0))
        induk(g.isi, (x, -.9, z), (.1, .25, 0), s)
def _jagung8():
    J, S = [[], [], []], []; _jagung(J, S, 0, 0, .2, 12.2, 6, 10, None, 1.05, .10, 5.6, True, 1, tebal=1.15, acak=.14); _pasang_daun(J, _mw('daun jagung', .62, .06, .06, benjol=.15, frek=20, jarak=.01)); a = _acak(4)
    [S.append(([(0, 0, .5), (.6 * cos(q), .6 * sin(q) - .1, .25), (1.6 * cos(q), 1.1 * sin(q) - .2, -.05)], [.12, .09, .04], warna('#c9b07a'), warna('#a98a5a'))) for q in [2 * pi * i / 11 + a.uniform(-.1, .1) for i in range(11)]]; _pembuluh(S, _mw('batang jagung8', .5, .2), 9, 'batang jagung')
def _cabai8():
    a = _acak(8); _pot(2.0, 2.5); S, D = [], []; m = mat('cabai7', '#d3261c', .14, lapis=1); T0 = V((0, 0, 2.2)); C = V((.05, 0, 4.9)); S.append(([tuple(T0), tuple(T0.lerp(C, .5)), tuple(C)], [.17, .15, .13], warna('#7f8f45'), warna('#6f9a45'))); U = []
    for q, l in ((2.35, 3.6), (1.9, 4.6), (1.25, 4.9), (.8, 3.8), (1.55, 5.6), (2.75, 2.6), (.42, 2.7)): e = C + V((cos(q) * l, a.uniform(-.6, .4), sin(q) * l)); S.append(([tuple(C), tuple(C.lerp(e, .5) + V((0, 0, .18))), tuple(e)], [.11, .08, .05], warna('#6f9a45'), warna('#7fae4f'))); U.append(e); [D.append((tuple(C.lerp(e, t)), (a.choice((-1, 1)) * a.uniform(.5, 1), -.35, a.uniform(-.1, .8)), (0, -.8, .6), a.uniform(1.5, 2.1), a.uniform(.72, .95), .6, .25, '#357f32', '#74b750')) for t in (.35, .5, .62, .75, .86, .97, 1.0)]
    _pembuluh(S, _mw('batang cabai', .5), 7, 'batang cabai'); _daunan(D, _mw('daun cabai', .40, .35, .07), 10, lambda t: sin(pi * min(1, t * .93 + .05) ** .78) ** .8); [pipa([(x, -1.1, z), (x + .05, -1.2, z - .8), (x - .05, -1.2, z - 1.5), (x + .12, -1.2, z - 2.0)], .22, m, sisi=8, ujung=lambda t: max(.05, min(1, .7 + 2 * t) * (1 - t ** 2.4))) for x, z in ((-1.5, 6.9), (.55, 7.9), (1.9, 6.6), (-.45, 6.0))]
    for x, z in ((-2.3, 8.3), (1.35, 9.4)): [bola(.36, (x + .34 * cos(q), -1.2, z + .34 * sin(q)), mat('bunga cabai', '#fdfdf8', .5, sss=.3), (1, .3, .62), 20, (0, -q, 0)) for q in [2 * pi * k / 5 + .3 for k in range(5)]]; bola(.15, (x, -1.35, z), mat('sari cabai', '#7f8fbf', .5), seg=16)
def _lumut8():
    S, D = [], []; _tajuk_lumut(S, D, 0, 1.0, 13, 3, 3.3, s=1.05); _pembuluh(S, _mw('batang lumut8', .6), 7, 'batang lumut'); _daunan(D, _mw('daun lumut8', .55, .2, .12), 5, lambda t: (1 - t) ** .6 * min(1, .6 + 3 * t)); bola(1, (0, 0, .75), mat('tanah lumut', '#5a4330', .97, benjol=1, frek=8, jarak=.08), (4.9, 2.2, .75), 56, goyang=.05)
def mh7_tumbuhan():
    """Delapan petak 12 x 13 satuan (4 x 2): lumut daun, suplir, semanggi, pakis haji; melinjo, pinus, jagung, cabai."""
    return _kisi([_skala(_lumut8, 1.0, .3), _skala(_suplir, 1.12, .2), _skala(_semanggi, 1.10, .2), _skala(_pakis_haji, 1.0, .2), _skala(_melinjo, 1.12, .2), _skala(_pinus7, 1.10, .2), _skala(_jagung8, .92, .2), _skala(_cabai8, 1.02, .2)], 4, 12, 13, 8, .3)
def mh7_tangga():
    """Empat undakan kayu berisi lumut, suplir, pinus, dan cabai, 36 x 24 satuan. Muka undakan dari kiri: z -9, -6, -3, dan 0; dasarnya z = -12."""
    w = ('#d3e8bd', '#bfdea3', '#a6d088', '#8cc26e')
    for i, (f, s) in enumerate(((_lumut8, .80), (_suplir, .82), (_pinus7, .84), (_cabai8, .82))):
        x, z = -13.5 + 9 * i, -9 + 3 * i; kubus((8.9, 6.4, z + 12), (x, 1.0, (z - 12) / 2), mat('undakan' + w[i], w[i], .6, lapis=.2), .25)
        with Kumpul() as g: f()
        induk(g.isi, (x, .6, z - (.55 if i == 2 else 0)), (0, 0, 0), s)
    return _selesai(36, 0, (0, 0, 0), .12)
def mh7_monodikotil():
    """Latar tabel monokotil dan dikotil, 36 x 36 satuan, tiga satuan teratas kosong untuk judul kolom. Tengah kolom monokotil x = -2,6, dikotil x = 10,8. Tengah baris dari atas: z 11,6 (akar), 3,6 (batang), -4,4 (daun), -12,4 (bunga)."""
    a = _acak(3); XM, XD = -2.6, 10.8; S = []; w1, w2 = warna('#d9bd86'), warna('#b9935a')
    for i in range(30): q = -pi / 2 + (i - 14.5) * .085; P = [V((XM + a.uniform(-.3, .3), a.uniform(-.4, .4), 14.9))]; [P.append(P[-1] + V((cos(q) * .62 + a.gauss(0, .07), 0, sin(q) * .62))) for _ in range(9)]; S.append(([tuple(p) for p in P], [.105 - .008 * k for k in range(10)], w1, w2))
    P = [V((XD + .10 * sin(k * .9), 0, 14.9 - .70 * k)) for k in range(10)]; S.append(([tuple(p) for p in P], [.52 * (1 - k / 10.5) + .03 for k in range(10)], w1, w2))
    for k in range(1, 9):
        for o in (-1, 1): p = P[k]; l = 3.3 * (1 - k / 12) * a.uniform(.7, 1.1); S.append(([tuple(p), tuple(p + V((o * l * .5, -.1, -.35 * l * .4))), tuple(p + V((o * l, 0, -.75 * l * .6)))], [.13, .09, .03], w1, w2)); [S.append(([tuple(p + V((o * l * t, 0, -.45 * l * t))), tuple(p + V((o * l * t + o * .35, -.05, -.45 * l * t - .75)))], [.05, .02], w1, w2)) for t in (.45, .72)]
    _pembuluh(S, _mw('akar tabel', .8, sss=.1), 7, 'akar'); [antara((x, 0, 14.6), (x, 0, 15.9), r, mat('pangkal batang tabel', '#8fbf55', .5), r) for x, r in ((XM, .75), (XD, .55))]; _irisan('jagung', XM, 3.6, 3.3); _irisan('pacar', XD, 3.6, 3.3)
    hj, tl = _mw('daun tabel', .5, .25, .08), mat('tulang daun tabel', '#e3f0b8', .6); D = [((XM - 5.9, 0, -4.4), (1, 0, 0), (0, -1, 0), 11.8, 2.6, .10, .10, '#4f9a3f', '#86c45c')]; _daunan(D, hj, 60, lambda t: min(1, 5.2 * t) ** .55 * max(0, 1 - t ** 3) ** .7); [pipa([(XM - 5.7 + 11.2 * t, -.16 - .10 * abs(k), -4.4 + k * .34 * min(1, 5.2 * t) ** .55 * max(0, 1 - t ** 3) ** .7) for t in [i / 14 for i in range(15)]], .030, tl, sisi=3) for k in range(-3, 4)]
    D = [((XD - 4.6, 0, -4.4), (1, 0, 0), (0, -1, 0), 9.4, 5.0, .10, .10, '#3f8f3a', '#7fc05c')]; _daunan(D, hj, 60, lambda t: max(0, sin(pi * t ** .72)) ** .75); pipa([(XD - 5.9, -.1, -4.4), (XD - 4.6, -.18, -4.4), (XD, -.30, -4.4), (XD + 4.5, -.18, -4.4)], .085, tl, sisi=4, ujung=lambda t: 1.4 - 1.1 * t)
    for i in range(6):
        t = .10 + .13 * i; x = XD - 4.6 + 9.4 * t; h = 2.1 * sin(pi * min(1, t + .09) ** .72) ** .75
        for o in (-1, 1): pipa([(x, -.22, -4.4), (x + .55, -.30, -4.4 + o * h * .55), (x + 1.25, -.22, -4.4 + o * h * .93)], .042, tl, sisi=3)
    def bunga(x, z, n, w, w2, r, l):
        m = mat('mahkota ' + w, w, .45, sss=.3, ragam=.0)
        for i in range(n): q = pi / 2 + 2 * pi * i / n; bola(1, (x + r * cos(q), -.12 * (i % 2), z + r * sin(q)), m, (1.72, .22, l), 36, (0, -q, 0))
        bola(.62, (x, -.35, z), mat('pusat ' + w, '#f2c53a', .6, benjol=.6, frek=16), (1, .7, 1), 28)
    bunga(XM, -12.4, 3, '#f0a3cf', '#d977ad', 1.75, 1.42); bunga(XD, -12.4, 5, '#f6d04a', '#e2a62a', 1.85, 1.10); return _selesai(36, 0, (0, 0, 1), .10)

# ---------- pelajaran 9: sembilan filum dan hewan beruas ----------
def _spons7():
    m, g_ = mat('spons laut', '#e7a93c', .9, benjol=1.0, frek=5, jarak=.12, ragam=.4, gelap='#c27f22', frek2=2), mat('pori spons', '#8f5416', .95); a = _acak(3)
    for x, y, r, h, q in ((-2.2, .3, 1.45, 5.2, -.10), (.55, -.2, 1.65, 7.0, .03), (3.0, .3, 1.25, 4.2, .16)):
        with Kumpul() as g:
            bubut(_lengkung([(.02, 0), (r * .72, .05), (r * .92, h * .35), (r, h * .72), (r * .92, h), (r * .72, h * 1.02), (r * .56, h * .92), (r * .45, h * .6)], 4) + [(0, h * .55)], m, seg=72); T = []
            for _ in range(90): f, z = a.uniform(pi, 2 * pi), a.uniform(.06, .95); k = r * (.72 + .28 * sin(pi / 2 * min(1, z * 1.35))) * 1.0; T.append((k * .955 * cos(f), k * .955 * sin(f), z * h, a.uniform(.10, .165)))
            _butiran(T, g_, 'pori', 1)
        induk(g.isi, (x, y, .5), (0, q, 0))
    bola(1, (.3, .2, .3), mat('batu spons', '#8b8f96', .95, benjol=.8, frek=4, jarak=.08), (4.6, 2.0, .75), 48, goyang=.05)
def _ubur7():
    m, d = _bening7('payung ubur', '#f3b3cf', .55, .08, 1, .3), _bening7('dalam ubur', '#f7d3e2', .65, .3, .3, .3); a = _acak(4); bubut(_lengkung([(3.5, 5.0), (3.62, 5.35), (3.3, 6.6), (2.3, 7.75), (1.0, 8.25), (0, 8.35)], 6), m, seg=96, tutup=False).modifiers.new('t', 'SOLIDIFY').thickness = .16; bubut(_lengkung([(3.3, 5.1), (2.7, 5.9), (1.5, 6.6), (0, 6.8)], 6), d, seg=80, tutup=False)
    [pipa([(cos(q) * 1.35 + .62 * cos(q + u), sin(q) * 1.35 + .62 * sin(q + u), 6.95 - .1 * abs(u)) for u in [-2.1 + 4.2 * i / 10 for i in range(11)]], .17, mat('cincin ubur', '#d9578f', .5, sss=.3), sisi=5) for q in (.4, 1.97, 3.54, 5.1)]; S = []
    for i in range(34): q = 2 * pi * i / 34; r = 3.45; l = a.uniform(2.6, 4.4); f = a.uniform(0, 6); S.append(([(r * cos(q) * (1 - .10 * t) + .16 * sin(5 * t + f), r * sin(q) * (1 - .1 * t), 5.05 - l * t) for t in [k / 9 for k in range(10)]], [.045 * (1.1 - .7 * k / 9) for k in range(10)], warna('#f7c6da'), warna('#fbe6ee')))
    _pembuluh(S, _mw('tentakel ubur', .4, .3, .3), 5, 'tentakel')
    for k in range(4): q = pi / 2 * k + .5; lembar(lambda i, j, q=q, k=k: ((.55 + .10 * j) * cos(q) + (i - .5) * .95 * (1 - .5 * j) * -sin(q) + .18 * sin(9 * j + k), (.55 + .1 * j) * sin(q) * .8 + (i - .5) * .95 * (1 - .5 * j) * cos(q) + .22 * sin(16 * j + 5 * i), 5.9 - 5.2 * j), 8, 50, _bening7('lengan mulut ubur', '#f59cc0', .85, .4, .3, .3), tebal=.05)
def _planaria7():
    L = ((0, .0), (.05, .42), (.12, .86), (.165, 1.62), (.215, 1.02), (.33, 1.08), (.52, 1.18), (.72, .98), (.90, .52), (1, .0))
    def lebar(t): k = next(k for k in range(1, len(L)) if t <= L[k][0] + 1e-9); (a_, x), (b_, y) = L[k - 1], L[k]; u = (t - a_) / (b_ - a_); return x + (y - x) * u * u * (3 - 2 * u)
    m = mat('planaria', '#8a6a4a', .35, lapis=.6, ragam=.55, gelap='#5f452e', frek2=3)
    with Kumpul() as g:
        for q in (1, -1): lembar(lambda i, j, q=q: (4.6 - 9.2 * i, lebar(i) * (2 * j - 1) * q, q * .40 * max(0, 1 - (2 * j - 1) ** 2) ** .5 * min(1, lebar(i) * 1.4)), 150, 22, m)
        [(bola(.34, (3.0, q * .44, .30), mat('putih mata planaria', '#fbf7ec', .3), (1, .8, .40), 24), bola(.17, (2.98, q * .32, .42), mat('mata hewan7', '#14161c', .08, lapis=1), (1, 1, .4), 18)) for q in (-1, 1)]; pipa([(2.2, 0, .36), (0, 0, .40), (-3.4, 0, .33)], .12, mat('garis planaria', '#b0906c', .5), sisi=4)
    induk(g.isi, (0, 0, 4.3), (rad(62), 0, .12), 1.12)
def _gelang7(): _jala_np('cacing gelang', *_tabung(_halus3([(-4.7, 0, 3.0), (-2.9, 0, 4.7), (-.9, -.2, 4.6), (.3, 0, 3.0), (1.7, .2, 1.9), (3.4, 0, 2.7), (4.7, 0, 4.6)], 14), lambda t: .60 * max(.02, min(1, 5.5 * t, 5.5 * (1 - t))) ** .8, 24, ('#f3d6c4', '#e9bfa9')), _mw('kulit cacing gelang', .12, 1, .3))
def _tanah7(): _cacing_utuh([(4.9, 0, 3.7), (3.3, 0, 2.6), (1.5, -.2, 3.5), (-.4, 0, 4.7), (-2.2, .2, 3.7), (-3.6, 0, 2.3), (-4.9, 0, 3.0)], .66, n=26)
def _gurita7():
    r, k = mat('gurita7', '#c4553f', .45, lapis=.4, ragam=.45, gelap='#96362a', frek2=2.4, benjol=.2, frek=12), mat('batil gurita', '#f2c9b4', .5); A = [(-4.6, 1.3, -.4), (-3.5, .5, -1.9), (-1.6, .35, -2.7), (.9, .35, -2.8), (3.0, .5, -2.1), (4.6, 1.4, -.5), (-2.9, 2.3, 1.2), (3.1, 2.4, 1.2)]; kit_sma.lebur([((0, .5, 4.6), (.2, .7, 6.7), 1.35, 1.75), ((0, .3, 2.6), (0, .5, 4.4), 1.55, 1.25)], r, .07)
    for i, (x, z, y) in enumerate(A):
        q = 1 if x > 0 else -1; P = _halus3([(x * .16, y * .2, 2.3), (x * .55, y * .62, 1.25 + .3 * z), (x * .92, y * .95, z), (x * 1.08 + q * .1, y * 1.02, z + .55), (x * 1.02, y, z + 1.05), (x * .90, y, z + .92)], 8); pipa([tuple(p) for p in P], .60, r, sisi=8, ujung=lambda t: 1.15 - .95 * t ** .8); [bola(.12 * (1.2 - .7 * j / 14), tuple(P[int((.18 + .055 * j) * (len(P) - 1))] + V((0, -.50 * (1.1 - .9 * (.18 + .055 * j)), -.10))), k, (1, .5, 1), 12) for j in range(13)]
    for q in (-1, 1): bola(.44, (q * .78, -.85, 4.25), mat('kelopak gurita', '#d97a5f', .5), seg=26); bola(.30, (q * .80, -1.12, 4.28), mat('mata gurita', '#fbf3dc', .15, lapis=1), seg=24); bola(.16, (q * .80, -1.36, 4.28), mat('mata hewan7', '#14161c', .08, lapis=1), (1.5, .5, .8), 16)
def _belangkas():
    """Belangkas dilihat dari atas depan, kepalanya ke -x."""
    m, d = mat('cangkang belangkas', '#7d5f3c', .35, lapis=.6, ragam=.4, gelap='#59401f', frek2=2), mat('duri belangkas', '#4a3418', .5)
    with Kumpul() as g:
        def f(i, j): q = 2 * pi * i; s = sin(pi / 2 * j); k = 1 if cos(q) < 0 else 1 - .42 * cos(q) ** 2; return -1.1 + 3.1 * s * cos(q) * k, 2.85 * s * sin(q), .15 + 1.85 * cos(pi / 2 * j) ** .75
        lembar(f, 80, 26, m); lembar(lambda i, j: (-.10 + 3.5 * j, (2 * i - 1) * (1.95 - .95 * j), .15 + 1.15 * (1 - (2 * i - 1) ** 2) ** .6 * (1 - .35 * j)), 24, 20, m); antara((3.3, 0, .55), (7.0, 0, .45), .23, d, .05); [antara((.95 + .42 * k, q * (1.82 - .15 * k), .30), (1.30 + .42 * k, q * (2.35 - .15 * k), .25), .09, d, .02) for k in range(6) for q in (-1, 1)]; [pipa([(-3.3, q * 1.15, 1.02), (-2.0, q * 1.45, 1.62), (-.3, q * 1.35, 1.62)], .07, d, sisi=4) for q in (-1, 1)]; pipa([(-3.9, 0, .95), (-2.2, 0, 1.98), (.2, 0, 1.85)], .07, d, sisi=4); [bola(.20, (-1.55, q * 1.62, 1.52), mat('mata hewan7', '#14161c', .08, lapis=1), (1.2, .7, .8), 16) for q in (-1, 1)]
    induk(g.isi, (-.9, 0, 2.6), (rad(32), 0, .35), 1.05)
def _bintang7():
    m, b = mat('bintang laut7', '#e8652c', .6, benjol=.6, frek=9, jarak=.05, ragam=.3, gelap='#c24a18', frek2=2), mat('bintil bintang', '#f9b98a', .5); L = []; T = []
    with Kumpul() as g:
        for i in range(5):
            q = pi / 2 + 2 * pi * i / 5; L.append(((.4 * cos(q), 0, .4 * sin(q)), (4.3 * cos(q), 0, 4.3 * sin(q)), 1.35, .42))
            for k in range(9): r = .6 + .46 * k; T.append((r * cos(q), -(1.30 - .22 * r), r * sin(q), .16 - .008 * k)); [T.append((r * cos(q) + o * .52 * (1 - k / 11) * -sin(q), -(1.02 - .18 * r), r * sin(q) + o * .52 * (1 - k / 11) * cos(q), .11)) for o in (-1, 1)]
        kit_sma.lebur(L, m, .07); _butiran(T, b, 'bintil', 2)
    for o in g.isi: o.scale.y *= .62
    induk(g.isi, (0, 0, 4.6), (0, .12, 0), 1.0)
def _kuda_laut():
    m = _mw('kulit kuda laut', .5, .35, .1, benjol=.3, frek=14, jarak=.02); P = _halus3([(1.15, 0, 8.7), (.35, 0, 9.3), (-.55, 0, 8.7), (-.35, 0, 7.4), (.35, 0, 6.0), (.55, 0, 4.6), (-.10, 0, 3.2), (-.85, 0, 2.0), (-.45, 0, .9), (.55, 0, .75), (.95, 0, 1.55), (.40, 0, 2.05), (.02, 0, 1.55)], 12)
    def r(t):
        P_ = ((0, .55), (.07, .78), (.14, .62), (.24, .85), (.36, 1.28), (.46, 1.10), (.58, .62), (.72, .42), (.88, .30), (1, .12)); k = next(k for k in range(1, len(P_)) if t <= P_[k][0] + 1e-9); (a_, x), (b_, y) = P_[k - 1], P_[k]; return (x + (y - x) * (t - a_) / (b_ - a_)) * (1 + .055 * abs(sin(46 * pi * t)) - .03)
    _jala_np('kuda laut', *_tabung(P, r, 28, ('#f0b03c', '#d98a26')), m); c = mat('moncong kuda laut', '#e9a233', .5, lapis=.3); antara((.95, 0, 8.65), (3.0, 0, 7.75), .36, c, .22); bola(.27, (3.02, 0, 7.74), c, seg=20); [antara((-.05 + .32 * k, 0, 9.65 - .06 * k), (-.35 + .42 * k, 0, 10.45), .14, c, .03) for k in range(3)]; bola(.26, (.80, -.62, 8.95), mat('putih mata kuda laut', '#fbf3dc', .2, lapis=1), seg=22); bola(.14, (.86, -.84, 8.97), mat('mata hewan7', '#14161c', .08, lapis=1), seg=16)
    lembar(lambda i, j: (-.55 - 1.65 * i * sin(pi * (.12 + .80 * j)) ** .6, .10 * sin(12 * j), 6.9 - 2.4 * j - .3 * i), 8, 24, _bening7('sirip kuda laut', '#f9dc9a', .8, .4, .2, .3), tebal=.05); [pipa([(-.55, -.02, 6.9 - 2.4 * j), (-.55 - 1.6 * sin(pi * (.12 + .80 * j)) ** .6, -.06, 6.6 - 2.4 * j)], .035, c, sisi=3) for j in [i / 8 for i in range(9)]]
FILUM = [(_spons7, 1.0, .3, .0), (_ubur7, 1.02, .2, .0), (_planaria7, .98, .2, .0), (_gelang7, 1.0, .6, .0), (_tanah7, 1.0, .6, .0), (_gurita7, 1.0, 1.4, .0), (_belangkas, 1.0, .5, .0), (_bintang7, .98, .2, .0), (_kuda_laut, .88, .2, -.4), (None, 1, 0, 0)]
def _siput7():
    with Kumpul() as g: _siput(); bola(.56, (2.18, 0, -.08), mat('siput', '#c9a77f', .5, lapis=.4), seg=28); [bola(.13, (2.92, q * .5, 1.12), mat('mata hewan7', '#14161c', .08, lapis=1), seg=16) for q in (-1, 1)]
    induk(g.isi, (0, 0, 2.6), (0, 0, -.3), 1.75)
def mh7_filum():
    """Sepuluh petak 12 x 10,5 satuan (5 x 2): spons, ubur-ubur, planaria, cacing gelang, cacing tanah; gurita, belangkas, bintang laut, kuda laut, siput."""
    return _kisi([_skala(f, s, z, 0, x) if f else _siput7 for f, s, z, x in FILUM], 5, 12, 10.5, 6, .3)
def mh7_sembilan():
    """Latar diagram sembilan filum, 36 x 39 satuan (3 x 3 petak, 12 x 13): spons, ubur-ubur, planaria; cacing gelang, cacing tanah, siput; belangkas, bintang laut, kuda laut. Gambarnya di 8,5 satuan teratas tiap petak."""
    F = {f: (s, z, x) for f, s, z, x in FILUM if f}; D = [_spons7, _ubur7, _planaria7, _gelang7, _tanah7, _siput7, _belangkas, _bintang7, _kuda_laut]
    return _kisi([_skala(f, F.get(f, (1, 0, 0))[0] * .80, F.get(f, (1, 0, 0))[1] * .8, 0, F.get(f, (1, 0, 0))[2]) for f in D], 3, 12, 13, 6, 4.3)
def _kaki7(m, P, r=.15): pipa([(x, y, z) for x, z, y in [(p[0], p[1], p[2] if len(p) > 2 else 0) for p in P]], r, m, sisi=6, ujung=lambda t: 1.25 - .65 * t)
def _pasang7(m, P, r=.15): [_kaki7(m, [(q * p[0], p[1], *(p[2:] or ())) for p in P], r) for q in (-1, 1)]
def _lonj(x, z, u, v, m, y=0, t=.8, q=0): return bola(1, (x, y, z), m, (u, min(u, v) * t, v), 40, (0, q, 0))
def _semut7():
    m = mat('semut7', '#a6431c', .22, lapis=.9); _lonj(0, -2.75, 1.30, 1.75, m); _lonj(0, -.95, .38, .42, m); _lonj(0, .45, .78, 1.20, m); _lonj(0, 2.45, 1.10, 1.00, m); [bola(.17, (q * .72, -.55, 2.75), mat('mata hewan7', '#14161c', .08, lapis=1), seg=16) for q in (-1, 1)]; _pasang7(m, [(.35, 3.2), (1.55, 4.05), (1.25, 5.25)], .11); _pasang7(m, [(.35, 3.25), (.55, 3.75), (.12, 3.95)], .12)
    for a_, b_, c_ in (((.55, 1.05), (2.45, 2.25, -.5), (3.75, 3.75)), ((.65, .45), (2.95, .75, -.5), (4.60, .05)), ((.55, -.15), (2.45, -1.55, -.5), (3.85, -3.75))): _pasang7(m, [a_, b_, c_], .15)
def _laba7():
    m, k = mat('laba7', '#6f4a30', .7, benjol=.6, frek=14, jarak=.04, ragam=.4, gelap='#472c1a'), mat('kaki laba7', '#7f5636', .6); _lonj(0, -1.95, 1.85, 2.25, m); _lonj(0, 1.35, 1.30, 1.45, m); [bola(.13, (x, -1.0, 2.35 + z), mat('mata hewan7', '#14161c', .08, lapis=1), seg=14) for x, z in ((-.52, 0), (-.18, .18), (.18, .18), (.52, 0))]
    for a_, b_, c_ in (((.75, 2.2), (2.35, 4.25, -.6), (3.05, 5.75)), ((1.05, 1.6), (3.55, 2.35, -.6), (5.35, 2.75)), ((1.05, .95), (3.45, .15, -.6), (5.25, -1.0)), ((.80, .35), (2.75, -1.7, -.6), (3.95, -4.6))): _pasang7(k, [a_, b_, c_], .19)
def _kalajengking7():
    m, k = mat('kalajengking7', '#3f3a34', .3, lapis=.7), mat('kaki kalajengking', '#6b5a3f', .4, lapis=.5); _lonj(0, 1.75, 1.15, 1.05, m); [_lonj(0, .85 - .62 * i, 1.18 - .07 * i, .48, m) for i in range(6)]; P = [(0, -2.85), (.15, -3.75), (.75, -4.55), (1.75, -4.95), (2.80, -4.65), (3.45, -3.85)]; [_lonj(x, z, .50 - .03 * i, .56, m, q=(0, .3, .9, 1.5, 2.1, 2.6)[i]) for i, (x, z) in enumerate(P)]; pipa([(3.55, -.1, -3.5), (3.95, -.2, -3.0), (3.75, -.3, -2.35)], .26, m, sisi=6, ujung=lambda t: 1.3 - 1.15 * t)
    for a_, b_, c_ in (((.85, 2.1), (2.3, 2.6, -.5), (3.5, 2.05)), ((.95, 1.6), (2.75, 1.45, -.5), (4.15, .55)), ((.95, 1.1), (2.65, .35, -.5), (3.95, -1.0)), ((.95, .55), (2.25, -.75, -.5), (3.3, -2.3))): _pasang7(k, [a_, b_, c_], .14)
    for q in (-1, 1): _kaki7(m, [(q * .65, 2.55), (q * 1.95, 3.15, -.3), (q * 1.75, 4.15, -.4)], .26); _lonj(q * 1.65, 4.65, .52, .72, m, -.4); [_kaki7(m, [(q * 1.65 + d * .28, 5.1, -.4), (q * 1.65 + d * .42, 5.6, -.4), (q * 1.65 + d * .08, 6.05, -.4)], .17) for d in (-1, 1)]
def _kepiting7():
    m, k = mat('kepiting7', '#d9552a', .3, lapis=.8, ragam=.3, gelap='#b03c18', frek2=2, benjol=.2, frek=10), mat('kaki kepiting', '#e2703f', .35, lapis=.6); _lonj(0, 0, 3.0, 2.05, m, t=.62); [(antara((q * .62, -.6, 1.75), (q * .72, -.8, 2.45), .13, k), bola(.24, (q * .74, -.85, 2.55), mat('mata hewan7', '#14161c', .08, lapis=1), seg=18)) for q in (-1, 1)]
    for a_, b_, c_ in (((2.55, .75), (4.15, 1.55, -.5), (5.45, .70)), ((2.75, .10), (4.45, .25, -.5), (5.65, -1.10)), ((2.65, -.55), (4.05, -1.25, -.5), (4.95, -2.90)), ((2.20, -1.15), (3.05, -2.45, -.5), (3.45, -4.15))): _pasang7(k, [a_, b_, c_], .20)
    for q in (-1, 1): _kaki7(m, [(q * 2.1, 1.35), (q * 3.65, 2.35, -.3), (q * 3.35, 3.55, -.5)], .34); _lonj(q * 2.95, 4.15, .78, 1.02, m, -.5); [_kaki7(m, [(q * 2.95 + d * .42, 4.75, -.5), (q * 2.75 + d * .55, 5.35, -.5), (q * 2.55 + d * .10, 5.85, -.5)], .27) for d in (-1, 1)]
def _udang7():
    m, k = mat('udang7', '#e88a5a', .25, lapis=.8, sss=.2), mat('kaki udang', '#f2ab80', .4, lapis=.4); _lonj(0, 2.05, .98, 1.75, m); antara((0, -.3, 3.5), (0, -.45, 4.9), .20, m, .03); [_lonj(0, .15 - .74 * i, .92 - .09 * i, .52, m) for i in range(6)]; [bola(1, (d * .95, 0, -4.75 - .25 * (1 - abs(d))), k, (.42, .12, .92), 24, (0, d * -.55, 0)) for d in (-1, -.45, 0, .45, 1)]; [bola(.20, (q * .72, -.55, 3.35), mat('mata hewan7', '#14161c', .08, lapis=1), seg=16) for q in (-1, 1)]
    _pasang7(k, [(.35, 3.5), (1.6, 5.0), (3.4, 5.4), (4.9, 4.3)], .07)
    for i, (z, dx, dz) in enumerate(((3.0, 3.3, 1.35), (2.45, 3.75, .35), (1.90, 3.85, -.65), (1.35, 3.6, -1.6), (.80, 3.1, -2.45))): _pasang7(k, [(.75, z), (.75 + (dx - .75) * .52, z + dz * .25 + .45, -.5), (dx, z + dz)], .13); ([_lonj(q * dx, z + dz + .1, .22, .34, k, q=q * .5) for q in (-1, 1)] if i < 2 else None)
def _lipan7():
    m, k = mat('lipan7', '#8a3f1a', .22, lapis=.9), mat('kaki lipan7', '#e8a24e', .35, lapis=.6); n = 17; X = lambda t: .75 * sin(6.3 * t)
    for i in range(n):
        t = i / (n - 1); z = 4.3 - 8.7 * t; x = X(t); d = .75 * 6.3 * cos(6.3 * t) / -8.7; _lonj(x, z, .62 * (1 - .30 * max(0, t - .75) / .25), .34, m, q=d)
        for q in (-1, 1): w = .22 * sin(i * 1.0); _kaki7(k, [(x + q * .5, z), (x + q * 1.35, z + .22 + w, -.35), (x + q * 2.35, z - .25 + w)], .085)
    _lonj(X(0), 4.75, .62, .46, mat('kepala lipan7', '#b9582a', .22, lapis=.9)); _pasang7(k, [(.25, 5.0), (.95, 5.55), (2.2, 5.75)], .07); _pasang7(k, [(.3, -4.45), (.75, -5.0), (1.0, -5.75)], .085)
def _seribu7():
    m, m2, k = mat('kaki seribu7', '#5a3a2a', .22, lapis=.9), mat('cincin seribu7', '#c9853f', .3, lapis=.7), mat('kaki kecil seribu', '#d99a5a', .5); n = 26; X = lambda t: 1.25 * sin(5.4 * t + .4)
    for i in range(n):
        t = i / (n - 1); z = 4.6 - 9.4 * t; x = X(t); d = 1.25 * 5.4 * cos(5.4 * t + .4) / -9.4; e = V((cos(-d), 0, sin(-d) * -1)) if False else V((cos(d), 0, -sin(d))); _lonj(x, z, .80 * (1 - .25 * max(0, t - .85) / .15), .26, m if i % 2 else m2, q=d)
        if 0 < i < n - 1:
            for q in (-1, 1):
                for o in (-.10, .10): p = V((x, 0, z + o)) + e * q * .7; r = p + e * q * .75 + V((0, 0, -.10 + .10 * sin(i * 1.3))); _kaki7(k, [(p.x, p.z), (r.x, r.z, -.15)], .05)
    _lonj(X(0), 5.0, .70, .52, m); [_kaki7(k, [(X(0) + q * .35, 5.3), (X(0) + q * .75, 5.85), (X(0) + q * 1.35, 6.0)], .065) for q in (-1, 1)]
def _kumbang7():
    with Kumpul() as g: _kumbang((0, 0, 0), 0, 1, '#3f63b5', False, False, False, w_bintik='#ffe07a', kilap=.22)
    with Kumpul() as h: induk(g.isi, (0, 0, 0), (0, 0, pi / 2))
    induk(h.isi, (0, 0, -.4), (rad(78), 0, 0), 2.05)
def mh7_beruas():
    """Delapan petak 12 x 12,5 satuan (4 x 2), semuanya dilihat dari atas dengan kepala di atas: semut, kumbang, laba-laba, kalajengking; kepiting, udang, lipan, kaki seribu."""
    return _kisi([_skala(f, s, 6.25 + z) for f, s, z in ((_semut7, .98, -.2), (_kumbang7, 1.0, 0), (_laba7, .98, -.3), (_kalajengking7, .98, -.4), (_kepiting7, .98, -.6), (_udang7, .98, -.1), (_lipan7, .96, 0), (_seribu7, .96, -.3))], 4, 12, 12.5, 0, 0)

# ---------- diagram tujuh tingkat ----------
def _kera7(w, muka, ekor=False): return lambda: _tegakkan(lambda: fauna._kera(w, muka, 1, ekor), 1.55, 1.05)
def _tegakkan(f, s, putar): induk(_jadi(f), (0, 0, 0), (0, 0, -putar), s)
def _salin(isi):
    """Salinan sekumpulan benda (jalanya dipakai bersama), susunan induknya ikut disalin."""
    M = {o: o.copy() for o in isi}
    for o, c in M.items(): kol.objects.link(c); c.parent = M.get(o.parent, o.parent)
    return list(M.values())
def mh7_tingkat():
    """Latar diagram tujuh tingkat, 36 x 42 satuan, tujuh baris setinggi 6 satuan. Dari kiri: kupu-kupu, komodo, panda raksasa, monyet, simpanse, orang utan sumatra, orang utan kalimantan; setiap baris ke bawah kehilangan yang paling kiri. Tengah kolom ke-k (0-6): x = -5,3 + 3,6 k."""
    F = [(_skala(_kupu_burung, .30, .1), 0), (_fauna('komodo', .50, -.30, .5, .1), 0), (_skala(_panda, .34), 0), (_skala(_kera7('#94826d', '#d9a98c', True), .50), .1), (_skala(_kera7('#2f2624', '#b08a74'), .50), .1), (_skala(lambda: _orangutan7(False), .35), 0), (_skala(lambda: _orangutan7(True), .35), 0)]
    for k, (f, dx) in enumerate(F):
        asli = _jadi(f); semua = [asli] + [_salin(asli) for _ in range(k)]
        for b, isi in enumerate(semua): induk(isi, (-5.3 + 3.6 * k + dx, 0, 21 - 6 * (b + 1) + 1.15))
    return _selesai(42, 0, (0, 0, 0), .10)
