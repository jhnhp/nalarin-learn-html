"""Gambar untuk IPA 2 Kelas 8 (Sistem Pernapasan dan Ekskresi). Awalan n8s_ untuk pembuka dan cerita, n8_ untuk benda alat dan diagram.
Tokohnya Boneka(): ukuran, kepala, dan rambutnya sama dengan orang(), tetapi sendinya tiga arah, sikunya dihitung dari letak tangan, dan tangannya berjari.
1 satuan = kira-kira 57 cm pada k = .5 (tokoh setinggi 2,8 satuan)."""
from kit import *
from kit import _dasar
import numpy as np
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import kapsul, profil, cakram, cincin
from adegan_sampul8 import _siang, _padang, _pepohonan, _dinding
from adegan_gelombang8 import _cerah, _meja_tua
from adegan_kesebangunan import lempeng
from adegan_campuran8 import _acak, _butiran, _gundukan, _uap, _gelas, _es, _piring, _lengkung, _gradasi, _air_padat, _daun, _kotak_sel, _kaca_tembus, _kc, _selubung, _besi

# ---------- tokoh ----------
def _sendi(p, q, a, b, kutub):
    """Siku atau lutut di antara p dan q untuk ruas sepanjang a dan b; menekuk ke arah `kutub`."""
    d = q - p; L = d.length; assert L < (a + b) * 1.05, f'anggota badan tidak sampai: {L / (a + b):.2f} kali'
    if L >= (a + b) * .999: return p + d * a / (a + b)
    u = d / L; h = (a * a - b * b + L * L) / (2 * L); n = Vector(kutub); n = (n - u * n.dot(u)).normalized(); return p + u * h + n * max(a * a - h * h, 0) ** .5
class Boneka:
    """Badannya menghadap +x sebelum diputar, sisi kirinya y positif. (x, y) letak pinggul; z = None berarti berdiri di `lantai`.
    leher: letak leher dari pinggul. toleh (ke kiri positif), angguk (menunduk positif), miring: gerak kepala. w() dan h(): titik di badan dan di kepala menjadi titik dunia."""
    def __init__(s, x, y, z=None, putar=0, k=.5, leher=(.03, 0, 1.75), toleh=0, angguk=0, miring=0, lantai=0, putaran=None):
        s.k = k; R = putaran.to_matrix() if putaran else Euler((0, 0, putar)).to_matrix(); s.M = Matrix.Translation((x, y, lantai + 2.59 * k if z is None else z)) @ R.to_4x4() @ Matrix.Scale(k, 4); s.I = s.M.inverted(); s.leher = Vector(leher)
        s.H = Matrix.Translation(s.leher + Vector((0, 0, .2))) @ Matrix.Rotation(toleh, 4, 'Z') @ Matrix.Rotation(angguk, 4, 'Y') @ Matrix.Rotation(miring, 4, 'X') @ Matrix.Translation((.06, 0, .58))
    def w(s, *p): return s.M @ Vector(p)
    def h(s, *p): return s.M @ s.H @ Vector(p)
    def mulut(s, d=.66): return s.h(d, 0, -.28)
    def buat(s, baju='#2f6fd0', celana='#33415c', kulit='#c08257', rambut='#17130f', gaya='pendek', mulut='senyum', mata='buka', alis=0, tangan=(None, None), siku=(None, None), kaki=(None, None), lutut=(None, None), ujung=(None, None), lengan='pendek', tungkai='panjang', sepatu='#f2f2ee', kerah=None, rok=None, pilin=0, perut=0, masuk=False):
        b, c, m = mat('baju', baju, .75, benjol=.15, frek=18) if isinstance(baju, str) else baju, mat('celana', celana, .8, benjol=.15, frek=18), mat('kulit', kulit, .55, sss=.15); I3 = s.I.to_3x3(); V = lambda p: s.I @ Vector(p); D = lambda d: (I3 @ Vector(d)).normalized(); L = s.leher
        with Kumpul() as g:
            kapsul((0, 0, .1), (L.x * .92, L.y * .92, L.z * .86), .43, b, .47); kapsul((0, -.13, 0), (0, .13, 0), .40, c); antara(tuple(L * .9), tuple(L + Vector((0, 0, .5))), .17, m)
            if isinstance(masuk, tuple): s._ujung_baju(b, masuk)
            elif masuk: s._ujung_baju(b, ((.15, .468, .535), (.22, .478, .54), (.34, .474, .525), (.50, .458, .485), (.66, .44, .44), (.74, .42, .42))); bubut([(.2, -.50), (.36, -.42), (.455, -.25), (.485, -.05), (.482, .16), (.44, .19), (.3, .19)], c, seg=48).scale = (1, 1.14, 1); bubut([(.47, .08), (.497, .085), (.497, .165), (.47, .17)], mat('ikat pinggang', '#1d2029', .5, lapis=.2), seg=48).scale = (1, 1.14, 1)
            else: s._ujung_baju(b)
            if perut: bola(.44, (.16, 0, .55), b, (.75 + perut, 1, 1.25))
            if kerah: pipa([(L.x * .97 + .25 * cos(a) + .03, L.y * .97 + .25 * sin(a), L.z + .23 - .05 * cos(a)) for a in [2 * pi * i / 16 for i in range(16)]], .06, mat('kerah', kerah, .75), siklik=True)
            if rok: bubut([(.36, .28), (.42, .1), (.50, -.4), (.62, -1.15), (.58, -1.16), (.44, -.4), (.34, .1), (.30, .28)], mat('rok', rok, .8, benjol=.15, frek=18), seg=48)
            s.T = []
            for i, q in enumerate((-1, 1)):
                # tungkai
                P = Vector((0, q * .24, 0)); mt = kaki[i]; K = Vector((-.05 + .07 * i, q * .256, -2.3)) if mt is None else V(mt) + D((0, 0, 1)) * .29; X = _sendi(P, K, 1.15, 1.15, D(lutut[i]) if lutut[i] else Vector((1, 0, .2)))
                if tungkai == 'panjang': kapsul(tuple(P), tuple(X), .30, c, .25); kapsul(tuple(X), tuple(K), .247, c, .19)
                else: kapsul(tuple(P), tuple(P.lerp(X, .8)), .31, c, .29); kapsul(tuple(P.lerp(X, .6)), tuple(X), .22, m, .205); kapsul(tuple(X), tuple(K), .202, m, .15)
                f = Vector((1, 0, 0)) if not ujung[i] else D(ujung[i]); up = D((0, 0, 1)); up = up - f * up.dot(f)
                if up.length < .5: up = X - K; up = up - f * up.dot(f)
                up.normalize(); f = (f - up * f.dot(up)).normalized(); Rf = Matrix((f, up.cross(f), up)).transposed().to_euler(); A = K + f * .15 - up * .10
                if sepatu: bola(.27, tuple(A), mat('sepatu', sepatu, .5), (1.55, .85, .72), rot=Rf); bola(.275, tuple(A - up * .115), mat('sol', campur(sepatu, '#5a5f6b', .45), .6), (1.56, .87, .30), rot=Rf)
                else: bola(.235, tuple(A - up * .02), m, (1.55, .8, .66), rot=Rf); [bola(.062 if j else .078, tuple(A + f * (.325 - .035 * j) - up * .06 + up.cross(f) * q * (.13 - .072 * j) * -1), m, seg=16) for j in range(5)]
                # lengan
                S = Vector((L.x * .9 - sin(pilin) * q * .44, L.y * .9 + cos(pilin) * q * .44, L.z * .86)); t = tangan[i]; t = dict(t) if isinstance(t, dict) else dict(p=t) if t else dict(p=s.M @ (S + Vector((.12, q * .10, -1.56)))); j = t.get('jenis', 'santai'); C = V(t['p'])
                if j == 'genggam':
                    u = D(t.get('u', (0, 0, 1))); R = t.get('r', .1) / s.k; tt = D(t['t']) if 't' in t else C - S; tt = (tt - u * tt.dot(u)).normalized(); n = u.cross(tt) * -q; H = C - n * (R + .075)
                else: H = C
                E = _sendi(S, H, .78, .84, D(siku[i]) if siku[i] else Vector((-.6, q * .5, -.7))); a = (H - E).normalized()
                if lengan == 'pendek': kapsul(tuple(S), tuple(E), .165, m, .147); antara(tuple(S), tuple(S.lerp(E, .68)), .215, b, .205); bola(.215, tuple(S), b, seg=32); kapsul(tuple(E), tuple(H - a * .1), .15, m, .115)
                else: kapsul(tuple(S), tuple(E), .215, b, .187); kapsul(tuple(E), tuple(H - a * .22), .19, b, .165); antara(tuple(H - a * .3), tuple(H - a * .05), .12, m, .11)
                if j == 'genggam': _jari_genggam(H, C, u, tt, n, R, m)
                else: n = D(t['telapak']) if 'telapak' in t else Vector((0, -q, 0)); a2 = D(t['jari']) if 'jari' in t else a; n = (n - a2 * n.dot(a2)).normalized(); _jari(H, a2, n, a2.cross(n) * -q, m, j)
                s.T.append(s.M @ H)
            with Kumpul() as w: s._kepala(m, rambut, gaya, mulut, mata, alis)
            e = induk(w.isi); e.matrix_local = s.H
            if gaya == 'hijab': bubut([(0, .52), (.30, .50), (.42, .28), (.52, .02), (.64, -.36), (.69, -.62), (.64, -.64), (.5, -.3), (0, .2)], mat('hijab', rambut, .85, benjol=.35, frek=5, jarak=.05), tuple(L))
        e = induk(g.isi); e.matrix_local = s.M; return s
    def _ujung_baju(s, b, R=((-.17, .47, .55), (-.18, .495, .585), (-.15, .50, .59), (.0, .497, .575), (.15, .485, .55), (.32, .47, .51), (.50, .455, .47), (.62, .43, .43))):
        """Bagian bawah kaus: mengikuti badan yang condong, lalu melebar menutup pinggul."""
        L = s.leher; a, z = Vector((0, 0, .1)), Vector((L.x * .92, L.y * .92, L.z * .86)); n = len(R) - 1
        def f(i, j):
            k = min(int(j * n), n - 1); q = j * n - k; h, u, v = (R[k][x] + (R[k + 1][x] - R[k][x]) * q for x in range(3)); c = a.lerp(z, (h - .1) / (L.z * .86 - .1)) if h > .1 else Vector((0, 0, h)); w = 2 * pi * i; return (c.x + u * cos(w), c.y + v * sin(w), c.z)
        lembar(f, 56, 4 * n, b)
    def _kepala(s, m, rambut, gaya, mulut, mata, alis):
        F = lambda y, z, d=0: ((.60 + d) * max(0, 1 - (y / .57) ** 2 - (z / .636) ** 2) ** .5, y * (1 + d), z * (1 + d)); gl = mat('gelap', '#1c1512', .2); bb = mat('bibir', '#7d3f33', .6)
        bola(.60, (0, 0, 0), m, (1, .95, 1.06)); bola(.10, (.60, 0, -.06), m)
        if gaya == 'hijab': bola(.655, (-.075, 0, .045), mat('hijab', rambut, .85, benjol=.2, frek=5, jarak=.04), (1, 1, 1.08))
        else:
            r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.635, (-.12, 0, .13), r, (1, 1, .98), goyang=.05); [bola(.13, (-.02, q * .575, -.08), m, (.62, .42, 1), 24) for q in (-1, 1)]
            if gaya == 'kuncir': bola(.17, (-.72, 0, .24), mat('ikat rambut', '#d9483b', .6), (.7, 1, 1), 24); bola(.27, (-.86, 0, .2), r); kapsul((-.93, 0, .12), (-1.06, 0, -.72), .23, r, .1)
            if gaya == 'kuncir angin': bola(.17, (-.72, 0, .24), mat('ikat rambut', '#d9483b', .6), (.7, 1, 1), 24); pipa([(-.76, 0, .24), (-1.02, 0, .40), (-1.32, -.03, .36), (-1.62, .03, .52), (-1.95, 0, .50)], .24, r, ujung=lambda t: 1.0 + .25 * sin(pi * min(1, t * 1.6)) - .78 * t ** 1.6); [pipa([(-.78, q * .05, .30 + q * .05), (-1.1, q * .10, .50 + q * .16), (-1.45, q * .12, .42 + q * .18), (-1.85, q * .13, .56 + q * .22)], .07, r, ujung=lambda t: 1 - .8 * t) for q in (-1, 1)]
            if gaya == 'panjang': kapsul((-.34, 0, .0), (-.40, 0, -.62), .5, r, .40)
            if gaya == 'sanggul': bola(.30, (-.66, 0, .34), r, (.9, 1, 1), goyang=.06)
        for q in (-1, 1):
            if mata == 'buka': bola(.068, (.545, q * .24, .02), gl)
            elif mata == 'tutup': pipa([F(q * (.24 + d), .01 + .055 * (1 - (d / .1) ** 2), .012) for d in (-.1, -.05, 0, .05, .1)], .02, gl, sisi=3)
            elif mata == 'pejam': pipa([F(q * (.24 + d), .03 - .05 * (1 - (d / .1) ** 2), .012) for d in (-.1, -.05, 0, .05, .1)], .02, gl, sisi=3)
            elif mata == 'rapat': [antara(F(q * .16, .02, .015), F(q * .34, .02 + d, .012), .02, gl) for d in (-.075, .075)]
            if alis is not None: pipa([F(q * y, .19 + .05 * (1 - ((y - .24) / .11) ** 2) + alis * (.24 - y), .012) for y in (.13, .185, .24, .295, .35)], .019, mat('alis', campur(rambut, '#4a3426', .5) if gaya != 'hijab' else '#33241c', .8), sisi=3)
        if mulut == 'senyum': pipa([F(y, -.24 - .065 * (1 - (y / .17) ** 2), .008) for y in (-.17, -.09, 0, .09, .17)], .02, bb, sisi=3)
        elif mulut == 'sedih': pipa([F(y, -.33 + .05 * (1 - (y / .13) ** 2), .008) for y in (-.13, -.07, 0, .07, .13)], .02, bb, sisi=3)
        elif mulut == 'datar': pipa([F(y, -.28, .008) for y in (-.11, -.05, 0, .05, .11)], .02, bb, sisi=3)
        elif mulut in ('tawa', 'batuk'):
            t = mulut == 'tawa'; x, _, z = F(0, -.29); bola(1, (x - .035, 0, z), mat('mulut', '#5a1a1c', .6), (.07, .19 if t else .13, .12 if t else .15), 32, (0, .32, 0)); bola(1, (x - .015, 0, z - (.06 if t else .08)), mat('lidah', '#d9716b', .5), (.055, .11 if t else .08, .05), 24, (0, .32, 0))
            if t: bola(1, (x + .0, 0, z + .065), mat('gigi', '#fbfaf5', .3), (.05, .13, .028), 24, (0, .32, 0))
        elif mulut == 'tiup':
            x, _, z = F(0, -.27); pipa([(x + .035, .062 * cos(a), z + .062 * sin(a)) for a in [2 * pi * i / 12 for i in range(12)]], .036, mat('bibir tiup', '#b5665a', .5), siklik=True); bola(.05, (x + .02, 0, z), gl, (.5, 1, 1), 16); [bola(.21, (.38, q * .33, -.24), m, (1, 1, .95), 32) for q in (-1, 1)]
def _elips(P, a, n, u, m):
    """Bola lonjong di P; u = jari-jarinya sepanjang a, sepanjang n x a, dan sepanjang n."""
    bola(1, tuple(P), m, u, 24, Matrix((a, n.cross(a), n)).transposed().to_euler())
def _jari(H, a, n, b, m, jenis):
    """Tangan di H: a arah jari, n arah telapak, b sisi ibu jari."""
    J = (-.115, -.04, .04, .115); K = lambda *q: tuple(H + a * q[0] + b * q[1] + n * q[2])
    if jenis == 'kepal':
        _elips(H, a, n, (.16, .165, .13), m); [pipa([K(.05, f, -.10), K(.17, f, -.10), K(.225, f, .02), K(.17, f, .15), K(.05, f, .165), K(-.02, f, .11)], .054, m, sisi=4) for f in (-.125, -.042, .042, .125)]; pipa([K(-.06, .15, .03), K(.03, .205, .10), K(.09, .15, .20), K(.10, .03, .225)], .056, m, sisi=4)
    elif jenis == 'datar': _elips(H, a, n, (.17, .155, .075), m); [pipa([K(.08, f, 0), K(.18, f * 1.12, .0), K(.27, f * 1.25, .01), K(.36 - .3 * abs(f - .02), f * 1.35, .025)], .047, m, sisi=4) for f in J]; pipa([K(-.06, .10, .02), K(.0, .2, .03), K(.08, .27, .035), K(.14, .29, .04)], .05, m, sisi=4)
    else: _elips(H, a, n, (.165, .145, .09), m); [pipa([K(.06, f, 0), K(.18, f, .01), K(.26, f, .06), K(.29 - .25 * abs(f), f, .13)], .049, m, sisi=4) for f in J]; pipa([K(-.06, .09, .02), K(.0, .18, .04), K(.09, .20, .07), K(.16, .18, .10)], .052, m, sisi=4)
def _jari_genggam(H, C, u, t, n, R, m):
    """Jari melingkari batang berjari-jari R yang sumbunya u lewat C; t arah jari, n dari telapak ke sumbu."""
    r = R + .05; K = lambda q, d: tuple(C + u * d + (t * sin(q) - n * cos(q)) * r); p = min(.44 / r, 2.5); q0 = min(.10 / r, .8); _elips(H, t, n, (.15, .16, .085), m)
    for f in (-.125, -.042, .042, .125): pipa([K(q0 + (p - .25 * abs(f)) * i / 5, f) for i in range(6)], .05, m, sisi=4)
    pipa([tuple(H - t * .05 + u * .10), *[K(-q0 - min(.30 / r, 1.9) * i / 3, .15 + .02 * i) for i in range(4)]], .054, m, sisi=4)

# ---------- perlengkapan ----------
def _es_teh(x, y, z, u=1, rot=(0, 0, 0), isi=.7, b=0, sedotan='#e23b3b'):
    """Gelas es teh: jari-jari .17 u, tinggi .48 u, alasnya di (x, y, z)."""
    with Kumpul() as g:
        _gelas((0, 0, 0), .17, .48, .48 * isi, kaca('es teh', '#e08a3c', 0, 1.34)); [_es(p, q, .48 * isi - .02 + h, .115, b + i) for i, (p, q, h) in enumerate(((-.06, -.05, .0), (.065, -.03, .02), (.0, .07, .01), (.02, -.02, -.12), (-.05, .05, -.13)))]
        if sedotan: antara((-.05, .02, .06), (.11, .05, .72), .018, mat('sedotan' + sedotan, sedotan, .4, lapis=.5))
    return induk(g.isi, (x, y, z), rot, u)
def _gorengan(x, y, z, r=.42, b=1):
    """Sepiring gorengan: bakwan, pisang goreng, dan cabai rawit."""
    a = _acak(b); _piring(x, y, z, r); W = [mat('gorengan%d' % i, c, .62, benjol=1, frek=16, jarak=.03, ragam=.7, gelap=d, frek2=7, lapis=.15) for i, (c, d) in enumerate((('#dc9a3c', '#9c5a1e'), ('#e6ad52', '#b06c28'), ('#cf8630', '#8f4f1a')))]
    for n, q, h, u in ((8, .60, .085, .125), (5, .34, .19, .125), (2, .10, .29, .12)):
        for i in range(n): t = 2 * pi * (i + h * 3) / n + a.uniform(-.15, .15); bola(u * a.uniform(.9, 1.15), (x + r * q * cos(t), y + r * q * sin(t), z + h * r / .42), W[(i + n) % 3], (a.uniform(1.2, 1.55), .9, .62), 28, (a.uniform(-.35, .35), a.uniform(-.35, .35), t + a.uniform(-.8, .8)), goyang=.28, frek=2.6)
    cb = mat('cabai rawit', '#3f9a3a', .3, lapis=.6)
    for i in range(5): t = -2.3 + i * .36; X = Vector((x + r * .86 * cos(t), y + r * .86 * sin(t), z + .10)); d = Vector((-sin(t + .3), cos(t + .3), .12)) * .10; pipa([tuple(X - d), tuple(X - d * .3 + Vector((0, 0, .015))), tuple(X + d * .4 + Vector((0, 0, .012))), tuple(X + d)], .026, cb, ujung=lambda t: .75 + .25 * sin(pi * t) if t < .7 else 1 - (t - .7) * 2.6, sisi=4)
def _toples(x, y, z, r, h, w, tutup='#d9483b', b=0):
    """Toples kaca berisi butiran berwarna w."""
    a = _acak(b); tanpa_bayang(wadah(r, h, r * .06, kaca('kaca toples', '#fbfdff', 0, 1.45), (x, y, z), dasar=.03, bulat=r * .2)); silinder(r * 1.04, h * .16, (x, y, z + h), mat('tutup' + tutup, tutup, .4, lapis=.4), .02, seg=40); u = r * .24; T = []
    for k in range(int(h * .8 / (u * 1.45))):
        for i in range(9): t = 2 * pi * i / 9 + k * .5; T.append((x + r * .68 * cos(t), y + r * .68 * sin(t), z + .05 + u * (1 + k * 1.45), u))
        for i in range(3): t = 2 * pi * i / 3 + k; T.append((x + r * .28 * cos(t), y + r * .28 * sin(t), z + .05 + u * (1 + k * 1.45), u))
    for q, c in enumerate(w if isinstance(w, (list, tuple)) else (w,)): _butiran([t for i, t in enumerate(T) if i % (len(w) if isinstance(w, (list, tuple)) else 1) == q], mat('isi' + c, c, .45, lapis=.4), bulat=2)
def _renceng(x, y, z, n, w, u=1):
    """Untaian saset yang menggantung dari z ke bawah."""
    a = _acak(int(abs(x) * 50)); k = mat('saset' + w, w, .3, lapis=.6); t = mat('bidang saset', '#fdf8ea', .35, lapis=.5); v = mat('hias' + w, campur(w, '#ffffff', .45), .35, lapis=.4)
    for i in range(n): r = (a.uniform(-.12, .12), a.uniform(-.05, .05), a.uniform(-.12, .12)); Z = z - .27 * u * (i + .5); kubus((.25 * u, .035 * u, .25 * u), (x, y, Z), k, .012, r); cakram(x, y - .022 * u, Z + .01 * u, .075 * u, .012 * u, t if i % 2 else v)
def _bergambar(nama, A, u, bidang='xy', geser=(0, 0), kasar=.7, lapis=0, benjol=0, jarak=.02, pijar=0):
    """Bahan dari larik A (baris x kolom x 3, sRGB 0..1, baris pertama di bawah) yang diulang setiap u = (lebar, tinggi) satuan pada bidang bendanya."""
    h, w = A.shape[:2]; g = bpy.data.images.new(nama, w, h); g.pixels.foreach_set(np.dstack([A[..., :3], np.ones((h, w))]).astype('f4').ravel()); g.pack(); m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; p = n['Principled BSDF']
    k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); c = n.new('ShaderNodeCombineXYZ'); q = n.new('ShaderNodeMapping'); q.inputs['Scale'].default_value = (1 / u[0], 1 / u[1], 1); q.inputs['Location'].default_value = (*geser, 0); l.new(k.outputs['Object'], s.inputs[0]); [l.new(s.outputs[x.upper()], c.inputs[i]) for i, x in enumerate(bidang)]; l.new(c.outputs[0], q.inputs[0])
    t = n.new('ShaderNodeTexImage'); t.image = g; l.new(q.outputs[0], t.inputs[0]); l.new(t.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = kasar; p.inputs['Coat Weight'].default_value = lapis
    if pijar: l.new(t.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = pijar
    if benjol: b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = benjol; b.inputs['Distance'].default_value = jarak; l.new(t.outputs[0], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal'])
    return m
def _rgb(w): return np.array([int(w.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def _anyaman(w, n=8, sel=24, kepar=2, b=1):
    """Larik anyaman n x n sel; w: satu warna atau (warna lungsin, warna pakan). kepar 1 = selang-seling, 2 = miring seperti gedek."""
    a, c = (_rgb(w), _rgb(w)) if isinstance(w, str) else map(_rgb, w); r = np.random.default_rng(b); N = n * sel; J, I = np.mgrid[0:N, 0:N]; i, j = I // sel, J // sel; u, v = (I % sel + .5) / sel, (J % sel + .5) / sel; datar = ((i + j) // kepar) % 2 == 0 if kepar > 1 else (i + j) % 2 == 0
    t = np.where(datar, v, u); s = .62 + .38 * np.sin(pi * t) ** .55; serat = np.where(datar, r.uniform(.9, 1.06, N)[J], r.uniform(.9, 1.06, N)[I]); bilah = np.where(datar, r.uniform(.88, 1.04, n)[j], r.uniform(.88, 1.04, n)[i]); return np.clip(np.where(datar[..., None], a, c) * (s * serat * bilah)[..., None], 0, 1)
def _cipratan(P, arah, n, panjang, r, m, b=4, sebar=.35):
    """Titik-titik cairan yang tersembur dari P ke arah `arah`."""
    a = _acak(b); d = Vector(arah).normalized(); T = []
    for i in range(n): q = (i + .6) / n; v = d * panjang * q + Vector([a.uniform(-1, 1) for _ in range(3)]) * panjang * q * sebar - Vector((0, 0, .5 * panjang * q * q)); T.append((*(Vector(P) + v), r * a.uniform(.5, 1.2) * (1.1 - .5 * q)))
    return _butiran(T, m, bulat=3)
def _banyak_pipa(L, r, m, siklik=False, sisi=3):
    """Banyak pipa sejenis (kawat, tali) dalam satu objek. L: daftar jalur titik."""
    c = bpy.data.curves.new('kawat', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = sisi; c.use_fill_caps = True; c.resolution_u = 6
    for P in L:
        q = c.splines.new('NURBS'); q.points.add(len(P) - 1); [setattr(a, 'co', (*b, 1)) for a, b in zip(q.points, P)]; q.use_cyclic_u = siklik; q.order_u = min(4, len(P)); q.use_endpoint_u = not siklik
    o = bpy.data.objects.new('kawat', c); kol.objects.link(o); c.materials.append(m); return o
def _kipas_angin(x, y, z=0, t=2.2, putar=0, w='#2f9fd0', angguk=0, R=.55, badan='#f4f5f2'):
    """Kipas angin berdiri yang anginnya ke arah +x sebelum diputar. Pusat sangkarnya setinggi t."""
    p = mat('plastik kipas', badan, .35, lapis=.5); g = mat('gelap kipas', '#3a4250', .5, lapis=.2); k = mat('kawat kipas', '#e8ecf1', .3, lapis=.5); d = mat('baling' + w, w, .25, lapis=.8)
    with Kumpul() as q:
        bubut([(0, 0), (.44, 0), (.46, .03), (.44, .07), (.18, .11), (.09, .16), (0, .16)], p, seg=64); antara((0, 0, .1), (0, 0, t - .35), .05, p); antara((0, 0, .1), (0, 0, (t - .35) * .55), .07, g); kubus((.2, .2, .34), (0, 0, t - .42), p, .06); [silinder(.022, .03, (.10, -.05 + .05 * i, t - .42), g, .008, (0, pi / 2, 0), 16) for i in range(3)]
        with Kumpul() as h:
            bubut([(0, -.44), (.10, -.43), (.155, -.38), (.17, -.28), (.17, -.12), (.10, -.08), (0, -.08)], p, rot=(0, pi / 2, 0), seg=48); sudut = [2 * pi * i / 40 for i in range(40)]; F = lambda r, a, b: (b, r * sin(a), r * cos(a))
            _banyak_pipa([[F(.10, a, .17), F(R * .55, a, .165), F(R * .93, a, .10), F(R, a, .0), F(R * .93, a, -.10), F(R * .5, a, -.16), F(.12, a, -.17)] for a in sudut], .0065, k); _banyak_pipa([[F(r, a, b) for a in [2 * pi * i / 28 for i in range(28)]] for r, b in ((R * 1.005, 0), (R * .72, .155))], .014, k, True); cincin_ = bubut([(R * 1.0, -.022), (R * 1.035, -.022), (R * 1.035, .022), (R * 1.0, .022), (R * 1.0, -.022)], p, rot=(0, pi / 2, 0)); silinder(.105, .03, (.165, 0, 0), p, .012, (0, pi / 2, 0)); silinder(.075, .16, (-.10, 0, 0), g, .02, (0, pi / 2, 0))
            for i in range(3):
                A = 2 * pi * i / 3 + .4; lembar(lambda u, v: F(.07 + (R * .86 - .07) * v, A + (u - .5) * (1.55 - .25 * v) + .35 * v, .055 - .11 * u * (1 - .35 * v)), 14, 14, d, tebal=.012)
        induk(h.isi, (0, 0, t), (0, angguk, 0))
    return induk(q.isi, (x, y, z), (0, 0, putar))
def _dinding_lubang(y, x0, x1, z0, z1, m, tebal=.2, X=(-14, 14), Z=6):
    """Dinding pada bidang y dengan lubang jendela x0..x1, z0..z1."""
    for a, b, c, d in ((X[0], x0, 0, Z), (x1, X[1], 0, Z), (x0, x1, 0, z0), (x0, x1, z1, Z)): kubus((b - a, tebal, d - c), ((a + b) / 2, y + tebal / 2, (c + d) / 2), m, 0)
def _kusen(y, x0, x1, z0, z1, m, n=2, t=.09, tengah=True, ambang=True, bagi=None):
    """Bingkai jendela dengan n daun; ambangnya menjorok ke dalam ruangan."""
    for x in [x0 + t / 2, x1 - t / 2]: kubus((t, .26, z1 - z0), (x, y + .1, (z0 + z1) / 2), m, .012)
    for z in (z0 + t / 2, z1 - t / 2): kubus((x1 - x0 - .02, .24, t), ((x0 + x1) / 2, y + .1, z), m, .012)
    for x in bagi or [x0 + (x1 - x0) * i / n for i in range(1, n)]: kubus((t * .9, .12, z1 - z0 - .02), (x, y + .1, (z0 + z1) / 2), m, .01)
    if tengah: kubus((x1 - x0, .08, t * .55), ((x0 + x1) / 2, y + .1, z0 + (z1 - z0) * .68), m, .008)
    if ambang: kubus((x1 - x0 + .3, .42, .07), ((x0 + x1) / 2, y - .12, z0 - .035), m, .015)
def _gorden(x0, x1, z0, z1, y, w, lipat=7, m=None, kumpul=0):
    """Korden berlipit; kumpul > 0 mengikatnya ke samping di sepertiga bawah."""
    m = m or mat('gorden' + w, w, .85, sss=.15, benjol=.2, frek=30); c = (x0 + x1) / 2
    def f(i, j): z = z1 + (z0 - z1) * j; k = 1 - kumpul * math.exp(-((j - .62) / .16) ** 2); return (c + (x0 + (x1 - x0) * i - c) * k, y + .055 * sin(2 * pi * lipat * i) * (.6 + .4 * j) + .015 * sin(9 * i + 5 * j), z)
    lembar(f, lipat * 12, 30, m, tebal=.012); return m
def _tempelan(nama, A, l, t, pos, rot=(0, 0, 0), pijar=0):
    """Bidang tegak l x t di bidang xz (muka ke -y) bergambar larik A (baris x kolom x 4, sRGB dan alfa 0..1, baris pertama di bawah)."""
    h, w = A.shape[:2]; g = bpy.data.images.new(nama, w, h, alpha=True); g.pixels.foreach_set(A.astype('f4').ravel()); g.pack(); m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; k = m.node_tree.links; p = n['Principled BSDF']
    c = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeCombineXYZ'); k.new(c.outputs['Generated'], s.inputs[0]); k.new(s.outputs['X'], q.inputs[0]); k.new(s.outputs['Z'], q.inputs[1]); i = n.new('ShaderNodeTexImage'); i.image = g; i.extension = 'EXTEND'; k.new(q.outputs[0], i.inputs[0]); k.new(i.outputs[0], p.inputs['Base Color']); k.new(i.outputs[1], p.inputs['Alpha']); p.inputs['Roughness'].default_value = .8
    if pijar: k.new(i.outputs[0], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = pijar
    return jala(nama, [(-l / 2, 0, -t / 2), (l / 2, 0, -t / 2), (l / 2, 0, t / 2), (-l / 2, 0, t / 2)], [(0, 1, 2, 3)], m, pos, rot, halus=False)
def _derau(n, frek, b=0):
    """Larik derau halus n x n bernilai 0..1."""
    r = np.random.default_rng(b); Z = np.zeros((n, n)); berat = 0
    for o in range(4):
        k = frek * 2 ** o + 1; g = r.random((k + 1, k + 1)); t = np.linspace(0, k - 1e-6, n); i = t.astype(int); f = t - i; f = f * f * (3 - 2 * f); a = g[i][:, i] * (1 - f) + g[i][:, i + 1] * f; c = g[i + 1][:, i] * (1 - f) + g[i + 1][:, i + 1] * f; Z += (a * (1 - f[:, None]) + c * f[:, None]) / 2 ** o; berat += 1 / 2 ** o
    return Z / berat
def _di_balon(P, arah, R, t, sisi):
    """Titik di kulit balon pada bagian t (0 leher, 1 ujung) ke arah `sisi`, dan arah keluarnya."""
    d = Vector(arah).normalized(); n = Vector(sisi); n = (n - d * n.dot(d)).normalized(); return Vector(P) + d * (.09 + 2.3 * R * t) + n * R * 2.32 * t ** .80 * (1 - t) ** .5, n
def _balon(P, arah, R, w):
    """Balon yang lehernya di P dan mengembang ke arah `arah`; R jari-jari terlebarnya, panjangnya 2,3 R."""
    n = 46; Q = [(.030, 0), (.040, .012), (.026, .03), (.028, .09)] + [(max(.028, R * 2.32 * t ** .80 * (1 - t) ** .5), .09 + 2.3 * R * t) for t in [(i / n) ** 1.15 for i in range(1, n)]] + [(0, .09 + 2.3 * R)]
    o = bubut(Q, mat('balon' + w, w, .10, lapis=1, sss=.35, pijar=.06), tuple(P), seg=96, sudut=0); o.rotation_euler = Vector(arah).to_track_quat('Z', 'Y').to_euler(); return o
def _umbai(P, Q, n, turun, u=.28, W=('#d9262e', '#fbfaf5')):
    """Tali berbendera segitiga dari P ke Q, melengkung turun sejauh `turun`."""
    P, Q = Vector(P), Vector(Q); F = lambda t: P.lerp(Q, t) - Vector((0, 0, turun * 4 * t * (1 - t))); _banyak_pipa([[tuple(F(i / 20)) for i in range(21)]], .012, mat('tali', '#f2ead8', .8)); d = (Q - P).normalized(); M_ = [mat('umbai' + w, w, .75) for w in W]
    for i in range(n): c = F((i + .5) / n); a = .10 * sin(i * 2.1); jala('umbai', [tuple(c - d * u * .46), tuple(c + d * u * .46), tuple(c + Vector((-d.y * a, d.x * a, -u * 1.15)))], [(0, 1, 2)], M_[i % len(W)], halus=False)
def _umbul(x, y, t, w, w2, arah=1):
    """Umbul-umbul: kain panjang di tiang bambu yang ujungnya melengkung."""
    b = mat('bambu umbul', '#c9a55a', .5, lapis=.3); T = [(x, y, 0), (x, y, t * .6), (x, y, t * .85), (x + arah * .12 * t, y, t), (x + arah * .24 * t, y, t * .97)]; pipa(T, .035, b, ujung=lambda q: 1.2 - .7 * q); m = [mat('umbul' + c, c, .8, sss=.1) for c in (w, w2)]
    for k in range(5):
        def f(i, j): q = (k + j) / 5; l = .17 * t * (1 - .55 * q); return (x + arah * (.03 + l * i), y + .05 * sin(5 * q + 3 * i), t * (.93 - .72 * q) + arah * 0 + .03 * i)
        lembar(f, 6, 6, m[k % 2], tebal=.008)
def _pada(B, buat):
    """Menempelkan benda yang ditulis dalam satuan badan boneka B (tas, topi, noda basah) ke badannya."""
    with Kumpul() as g: buat()
    e = induk(g.isi); e.matrix_local = B.M; return e
def _ransel(B, w='#d9483b'):
    """Tas punggung di punggung boneka B yang berdiri tegak."""
    def f():
        k, t = mat('ransel' + w, w, .75, benjol=.2, frek=24), mat('ransel tua' + w, campur(w, '#000000', .3), .75, benjol=.2, frek=24); kubus((.46, .86, 1.15), (-.70, 0, 1.0), k, .17, seg=6); kubus((.20, .66, .52), (-.94, 0, .74), t, .09, seg=5); pipa([(-.93, -.30, 1.30), (-.955, 0, 1.33), (-.93, .30, 1.30)], .022, mat('ritsleting', '#f3efe4', .5)); pipa([(-.62, -.12, 1.55), (-.66, -.08, 1.72), (-.66, .08, 1.72), (-.62, .12, 1.55)], .035, t)
        for q in (-1, 1): pipa([(-.50, q * .26, 1.42), (-.30, q * .29, 1.88), (.05, q * .29, 2.02), (.40, q * .29, 1.80), (.51, q * .30, 1.35), (.42, q * .38, .85), (-.10, q * .52, .55), (-.50, q * .34, .56)], .062, t)
    return _pada(B, f)
def _pita_asap(T, l0, l1, kuat=.6, b=1, ulang=1.0):
    """Asap tipis sepanjang jalur T (titik-titik x, y, z); lebarnya l0 di pangkal dan l1 di ujung, tepinya memudar."""
    h, w = 160, 640; r = np.random.default_rng(b); U, V = np.linspace(0, 1, w), np.linspace(-1, 1, h); X, Y = np.meshgrid(U, V); A = np.zeros((h, w)); g = _derau(640, 3, b)[:h * 2:2, :]
    for i in range(9): f, q, a = r.uniform(1.0, 3.2), r.uniform(0, 6.3), r.uniform(.15, .55); c = (a * np.sin(6.28 * f * X * ulang + q) + r.uniform(-.35, .35)) * np.minimum(1, .15 + X * 1.6); d = np.abs(Y - c - .5 * (g - .5)); A += r.uniform(.35, .8) * np.exp(-(d / (.05 + .13 * X)) ** 2) + .22 * np.exp(-(d / (.25 + .2 * X)) ** 2)
    A *= np.clip((1 - np.abs(Y)) / .45, 0, 1) ** 1.2 * np.clip(X / .03, 0, 1) * np.clip((1 - X) / .42, 0, 1) ** 1.1 * (1 - .35 * X); A = np.clip(A * kuat, 0, .9); G = np.ones((h, w, 4)); G[..., 3] = A
    n = 90; P = [Vector(p) for p in T]; m_ = len(P) - 1
    def pos(t): k = min(int(t * m_), m_ - 1); q = t * m_ - k; a, b_, c, d = P[max(k - 1, 0)], P[k], P[k + 1], P[min(k + 2, m_)]; return .5 * (2 * b_ + (c - a) * q + (2 * a - 5 * b_ + 4 * c - d) * q * q + (3 * b_ - a - 3 * c + d) * q ** 3)
    v = []; f = []
    for i in range(n + 1): t = i / n; c = pos(t); d = pos(min(1, t + .01)) - pos(max(0, t - .01)); s_ = Vector((-d.z, 0, d.x)).normalized() * (l0 + (l1 - l0) * t ** .8) / 2; v += [c - s_, c + s_]
    f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]; o = jala('asap', v, f, None, halus=False); uv = o.data.uv_layers.new(name='UVMap')
    for k in o.data.polygons:
        for l in k.loop_indices: j = o.data.loops[l].vertex_index; uv.data[l].uv = ((j // 2) / n, j % 2)
    g = bpy.data.images.new('asap', w, h, alpha=True); g.pixels.foreach_set(G.astype('f4').ravel()); g.pack(); m = bpy.data.materials.new('asap'); m.use_nodes = True; n_ = m.node_tree.nodes; l = m.node_tree.links; n_.clear(); i_ = n_.new('ShaderNodeTexImage'); i_.image = g; e = n_.new('ShaderNodeEmission'); e.inputs[0].default_value = warna('#ffffff'); e.inputs[1].default_value = .95; t = n_.new('ShaderNodeBsdfTransparent'); x = n_.new('ShaderNodeMixShader'); u = n_.new('ShaderNodeOutputMaterial'); l.new(i_.outputs[1], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], u.inputs[0]); o.data.materials.append(m); tanpa_bayang(o); return o
def _rokok(P, arah, L=.26, r=.026):
    """Rokok dari pangkal P ke arah `arah`; mengembalikan ujung yang menyala."""
    P, d = Vector(P), Vector(arah).normalized(); T = lambda q: tuple(P + d * L * q); antara(T(0), T(.28), r, mat('saring', '#d99a55', .8), tumpul=.002); antara(T(.28), T(.93), r * .98, mat('kertas rokok', '#fdfcf8', .7), tumpul=.002); antara(T(.93), T(1.0), r * .95, mat('abu', '#9a9590', .95, benjol=.5, frek=60), r * .8); antara(T(.915), T(.945), r * 1.02, pijar('bara', '#ff6a2a', 3)); return P + d * L
def _angkot(x, y, z=0, s=1.45, w='#2f8f9e', w2='#f4c04e', arah=-1):
    """Angkot menghadap kiri (arah = -1): pintu penumpangnya di sisi kiri mobil, yaitu sisi yang menghadap kamera, dan terbuka."""
    c, g, d = mat('cat angkot', w, .25, lapis=1), mat('kaca angkot', '#22303d', .08, lapis=1), mat('karet angkot', '#2b2e37', .6); k = mat('strip angkot', w2, .35, lapis=.5); pt = mat('bagian putih', '#f4f5f2', .35, lapis=.5)
    with Kumpul() as q:
        profil([(-2.02, .38), (-2.06, .72), (-1.98, 1.02), (-1.80, 1.16), (-1.30, 1.98), (-1.08, 2.10), (1.92, 2.12), (2.04, 1.96), (2.06, .42), (1.9, .34), (-1.9, .34)], 1.62, c, 0, .09, 5)
        kubus((3.95, 1.66, .13), (.05, 0, .82), k, .01); profil([(-1.86, 1.16), (-1.36, 1.98), (-1.28, 1.98), (-1.76, 1.16)], 1.38, g, 0, .02)
        for a in ([(-1.56, 1.14), (-1.18, 1.86), (-.62, 1.86), (-.62, 1.14)], [(.92, 1.14), (.92, 1.86), (1.84, 1.86), (1.84, 1.14)]): profil(a, .03, g, -.82, .012)
        kubus((1.28, .05, 1.42), (.16, -.815, 1.18), mat('dalam angkot', '#3a3f4a', .9), .02); kubus((1.18, .10, .26), (.16, -.80, .78), mat('jok angkot', '#b5503c', .7), .05); kubus((1.18, .06, .4), (.16, -.80, 1.12), mat('jok angkot', '#b5503c', .7), .04); kubus((.95, .05, 1.36), (1.28, -.875, 1.2), c, .03); kubus((.7, .03, .56), (1.30, -.905, 1.52), g, .02); kubus((.16, .03, .05), (.92, -.91, 1.12), d, .01)
        antara((-.55, -.83, .5), (-.55, -.83, 1.98), .025, d); kubus((.2, .03, .05), (-.80, -.83, 1.02), d, .01)
        for a in (-1.30, 1.30): cakram(a, -.72, .40, .44, .22, d, .03); _roda_kecil(a, -.80, .37, .35); _roda_kecil(a, .80, .37, .35)
        for b in (-.52, .52): silinder(.13, .06, (-2.05, b, .84), mat('lampu depan', '#fff6d8', .1, pijar=1.2), .02, (0, -pi / 2, 0), 32); kubus((.05, .22, .09), (-2.06, b, .62), mat('sein', '#ff9a2e', .2, pijar=.4), .02)
        kubus((.14, 1.62, .16), (-2.03, 0, .44), pt, .05); kubus((.03, .46, .14), (-2.11, 0, .46), mat('pelat', '#20232c', .5), .01); kubus((.05, .7, .2), (-2.02, 0, .84), d, .03)
        kubus((.07, .10, .22), (-1.62, -.98, 1.32), d, .03); antara((-1.55, -.8, 1.2), (-1.62, -.96, 1.28), .018, d)
    return induk(q.isi, (x, y, z), (0, 0, 0 if arah < 0 else pi), s)
def _roda_kecil(x, y, z, r):
    t = mat('ban angkot', '#23252b', .85, benjol=.3, frek=30); silinder(r, .22, (x, y + .11, z), t, .05, (pi / 2, 0, 0)); silinder(r * .62, .24, (x, y + .12, z), mat('velg', '#d3d8df', .3, logam=.7), .02, (pi / 2, 0, 0)); silinder(r * .2, .26, (x, y + .13, z), mat('dop', '#8b92a0', .4, logam=.6), .02, (pi / 2, 0, 0))
def _tong(x, y, w, s_=1.0, isi=None, tutup=1.9):
    """Tong sampah beroda dengan tutup terbuka ke belakang. Mukanya menghadap -y; mulutnya setinggi 1,38 s_."""
    c, t, g = mat('tong' + w, w, .42, lapis=.35), mat('tong tua' + w, campur(w, '#000000', .28), .45, lapis=.3), mat('roda tong', '#2b2e37', .7)
    with Kumpul() as q:
        a, b, h = (.40, .36), (.50, .46), 1.32; L = lambda u, z, k: [(-u[0] + k, -u[1] + k, z), (u[0] - k, -u[1] + k, z), (u[0] - k, u[1] - k, z), (-u[0] + k, u[1] - k, z)]
        o = jala('badan tong', L(a, .10, 0) + L(b, h, 0) + L(b, h, .05) + L(a, .16, .05), [(3, 2, 1, 0), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 9, 8), (5, 6, 10, 9), (6, 7, 11, 10), (7, 4, 8, 11), (8, 9, 13, 12), (9, 10, 14, 13), (10, 11, 15, 14), (11, 8, 12, 15), (12, 13, 14, 15)], c, halus=False); v = o.modifiers.new('b', 'BEVEL'); v.width = .045; v.segments = 4; v.limit_method = 'ANGLE'; v.angle_limit = rad(40)
        for p, u in (((0, -.475, h), (1.06, .07, .09)), ((0, .475, h), (1.06, .07, .09)), ((-.515, 0, h), (.07, 1.0, .09)), ((.515, 0, h), (.07, 1.0, .09))): kubus(u, p, t, .03)
        with Kumpul() as r: kubus((1.10, 1.02, .07), (0, -.51, .035), c, .03); kubus((.86, .78, .05), (0, -.51, .085), t, .02); kubus((.34, .07, .06), (0, -1.05, .03), t, .02)
        induk(r.isi, (0, .53, h + .05), (-tutup, 0, 0)); antara((-.44, .52, h + .03), (.44, .52, h + .03), .035, g)
        for u in (-.36, .36): silinder(.15, .10, (u - .05 if u < 0 else u - .05, .36, .15), g, .03, (0, pi / 2, 0), 40)
        if isi: isi()
    return induk(q.isi, (x, y, 0), skala=s_)
def _botol_plastik(P, rot, u=1, w='#8fd0ea', tutup='#2f6fd0'):
    """Botol plastik kosong, tinggi 1 u, pusatnya di P."""
    with Kumpul() as g:
        tanpa_bayang(bubut([(0, -.46), (.10, -.47), (.145, -.44), (.15, -.30), (.138, -.27), (.15, -.24), (.15, -.10), (.138, -.07), (.15, -.04), (.15, .12), (.12, .24), (.055, .34), (.05, .40), (0, .40)], mat('botol plastik' + w, w, .12, lapis=1, alfa=.62), seg=48)); silinder(.066, .085, (0, 0, .385), mat('tutup botol' + tutup, tutup, .4, lapis=.3), .012, seg=32); bubut([(.152, -.22), (.154, -.22), (.154, .06), (.152, .06)], mat('label botol', '#fdf8ea', .5), seg=48)
    return induk(g.isi, tuple(P), rot, u)
def _kulit_pisang(P, rot, u=1, layu=0):
    """Kulit pisang terbuka dengan empat lidah; tangkainya di atas. layu = 1: lidahnya menjuntai ke bawah."""
    k, d = mat('kulit pisang', '#f2c52e', .5, ragam=.35, gelap='#a9781f', frek=6), mat('dalam kulit', '#f8ecc4', .7)
    with Kumpul() as g:
        antara((0, 0, .02), (.02, 0, .30), .055, k, .028)
        for i in range(4):
            a = pi / 2 * i + .3
            for m_, h in ((k, 0), (d, -.014)): lembar(lambda p, q: ((.02 + (.44 - .26 * layu) * sin(q * (1.57 + .5 * layu))) * cos(a) - (p - .5) * .20 * (1 - q * .8) * sin(a), (.02 + (.44 - .26 * layu) * sin(q * (1.57 + .5 * layu))) * sin(a) + (p - .5) * .20 * (1 - q * .8) * cos(a), .06 + .16 * sin(pi * q * .9) * (1 - .6 * layu) - (.32 + .22 * layu) * q * q + h - .06 * (2 * p - 1) ** 2), 6, 12, m_, tebal=.012)
    return induk(g.isi, tuple(P), rot, u)
def _botol_kaca(P, rot, u=1, w='#5fae74'):
    with Kumpul() as g: tanpa_bayang(bubut([(0, -.45), (.13, -.46), (.145, -.43), (.145, .02), (.11, .14), (.052, .24), (.05, .42), (.064, .43), (.064, .47), (0, .47)], kaca('kaca botol' + w, w, .02, 1.45), seg=48))
    return induk(g.isi, tuple(P), rot, u)
def _tetes(B, titik_, r=.036):
    """Tetes keringat (runcing di atas) yang menempel di wajah boneka B; titik_ (y, z) dalam satuan kepala."""
    m = mat('tetes keringat', '#9fd8f7', .03, lapis=1, pijar=.12, alfa=.86)
    for i, (y, z) in enumerate(titik_):
        x = .60 * max(0, 1 - (y / .57) ** 2 - (z / .636) ** 2) ** .5; n = Vector((x / .36, y / .325, z / .404)).normalized(); u = Vector((0, 0, 1)); u = (u - n * u.dot(n)).normalized(); q = r * B.k * (1.15 if i % 3 == 0 else .85 if i % 3 == 1 else 1)
        o = bubut([(0, -1), (.5, -.87), (.87, -.5), (1, 0), (.84, .5), (.5, 1.05), (.2, 1.6), (0, 1.95)], m, seg=24); o.scale = (q, q, q); R = (B.M.to_3x3().normalized() @ B.H.to_3x3()); a, b = (R @ u).normalized(), (R @ n).normalized(); o.rotation_euler = Matrix((b.cross(a) * -1, b, a)).transposed().to_euler(); o.location = B.h(x + .004, y, z); o.scale[1] = q * .6
def _kain_basah(w, titik_, r=.2, gelap=.42):
    """Bahan kaus dengan noda keringat: makin gelap di dekat titik-titik dunia titik_ [(x, y, z, r)], tepinya tak rata."""
    m, n, l, p = _dasar('kaus basah'); g = n.new('ShaderNodeNewGeometry'); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 7; t.inputs['Detail'].default_value = 3; l.new(g.outputs['Position'], t.inputs['Vector']); T = None
    for x, y, z, q in titik_:
        d = n.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; d.inputs[1].default_value = (x, y, z); l.new(g.outputs['Position'], d.inputs[0]); a = n.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = -.16; l.new(t.outputs['Fac'], a.inputs[0]); l.new(d.outputs['Value'], a.inputs[2]); u = n.new('ShaderNodeMapRange'); u.interpolation_type = 'SMOOTHSTEP'; u.inputs[1].default_value = q - .115; u.inputs[2].default_value = q - .055; u.inputs[3].default_value = 1; u.inputs[4].default_value = 0; l.new(a.outputs[0], u.inputs[0])
        if T: x_ = n.new('ShaderNodeMath'); x_.operation = 'MAXIMUM'; l.new(T, x_.inputs[0]); l.new(u.outputs[0], x_.inputs[1]); T = x_.outputs[0]
        else: T = u.outputs[0]
    c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.inputs[6].default_value = warna(w); c.inputs[7].default_value = warna(campur(w, '#0a1428', gelap)); l.new(T, c.inputs[0]); l.new(c.outputs[2], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .7; return m
def _botol_minum(P, arah, w='#2f9fd0', u=1):
    """Botol minum olahraga dari mulut botol P ke arah `arah` (menjauhi mulut); panjang .64 u."""
    with Kumpul() as g:
        silinder(.028, .07, (0, 0, -.01), mat('corong', '#f4f5f2', .4), .008, seg=24); bubut([(0, .04), (.065, .05), (.10, .09), (.105, .14), (0, .14)], mat('tutup minum', '#f4c04e', .4, lapis=.4), seg=48); bubut([(0, .13), (.10, .135), (.118, .17), (.118, .32), (.103, .35), (.103, .40), (.118, .43), (.118, .60), (.10, .635), (0, .64)], mat('botol minum' + w, w, .15, lapis=1, alfa=.78), seg=56)
        bubut([(.119, .20), (.1205, .20), (.1205, .29), (.119, .29)], mat('strip botol', '#fdf8ea', .5), seg=48)
    o = induk(g.isi, tuple(P), skala=u); o.rotation_euler = Vector(arah).to_track_quat('Z', 'Y').to_euler(); return o
def _raket(P, rot, w='#e23b3b', u=1):
    """Raket bulu tangkis sepanjang 1,55 u; pangkal gagangnya di P, menjulur ke +x."""
    with Kumpul() as g:
        r = mat('rangka raket' + w, w, .3, lapis=.7); L = lambda a: (1.24 + .235 * cos(a), .175 * sin(a), 0); _banyak_pipa([[L(2 * pi * i / 40) for i in range(40)]], .013, r, True, 5); antara((.40, 0, 0), (1.01, 0, 0), .010, mat('batang raket', '#d9dee6', .25, logam=.8)); antara((0, 0, 0), (.42, 0, 0), .026, mat('gagang raket', '#2c313c', .8, benjol=.6, frek=30), .019); bola(.03, (0, 0, 0), mat('ujung gagang', w, .4), (.6, 1, 1), 16)
        S = [[(1.24 + x, -.170 * (1 - (x / .228) ** 2) ** .5, 0), (1.24 + x, .170 * (1 - (x / .228) ** 2) ** .5, 0)] for x in [-.20 + .0267 * i for i in range(16)]] + [[(1.24 - .228 * (1 - (y / .17) ** 2) ** .5, y, 0), (1.24 + .228 * (1 - (y / .17) ** 2) ** .5, y, 0)] for y in [-.145 + .0264 * i for i in range(12)]]; _banyak_pipa(S, .0026, mat('senar', '#f7f7f2', .5), sisi=2)
    return induk(g.isi, tuple(P), rot, u)
def _kok(P, rot, u=1):
    """Kok bulu tangkis setinggi .26 u, gabusnya di P, bulunya ke +z."""
    b = mat('bulu kok', '#fbfbf8', .7, sss=.2)
    with Kumpul() as g:
        bola(.045, (0, 0, 0), mat('gabus kok', '#f6f1e4', .6), (1, 1, .9), 24); bubut([(.046, .004), (.047, .012), (.046, .02)], mat('pita kok', '#2f9e6b', .5), seg=32)
        for i in range(16):
            a = 2 * pi * i / 16; lembar(lambda p, q: ((.036 + .075 * q ** 1.1) * cos(a) - (p - .5) * .044 * min(1, q * 2.4 + .1) * sin(a), (.036 + .075 * q ** 1.1) * sin(a) + (p - .5) * .044 * min(1, q * 2.4 + .1) * cos(a), .02 + .20 * q - .016 * (2 * p - 1) ** 2 * (q > .9)), 2, 8, b, rot=(0, 0, 0), tebal=.003)
        _banyak_pipa([[(r * cos(a), r * sin(a), z) for a in [2 * pi * i / 24 for i in range(24)]] for r, z in ((.062, .085), (.078, .125))], .0028, mat('benang kok', '#d9dcd6', .6), True)
    return induk(g.isi, tuple(P), rot, u)
def _handuk_angin(B, w='#fbfbf8', strip='#2f7fd6'):
    """Handuk kecil di leher boneka B; kedua ujungnya terbang ke belakang tertiup kipas."""
    m, st = mat('handuk' + w, w, .95, sss=.1, benjol=.5, frek=60, jarak=.01), mat('strip handuk' + strip, strip, .95)
    def f():
        L = B.leher
        lembar(lambda i, j: (L.x - .06 + (.36 + .05 * j) * cos(2.35 * (i * 2 - 1) * .92), (.35 + .05 * j) * sin(2.35 * (i * 2 - 1) * .92), L.z + .26 - .20 * j - .03 * cos(2.35 * (i * 2 - 1))), 44, 6, m, tebal=.05)
        for q in (-1, 1):
            def P(i, j, z=0): t = i; return (L.x - .20 - 1.15 * t, q * (.36 + .12 * t + .05 * sin(5 * t)), L.z + .20 + .10 * sin(6.0 * t + .6 * q) * t + .10 * t - (.34 + .04 * sin(4 * t)) * j)
            lembar(P, 30, 6, m, tebal=.035); [lembar(lambda i, j: P(a + .05 * i, j), 3, 6, st, tebal=.045) for a in (.80, .89)]
    return _pada(B, f)
def _mesin_dialisis(x, y, putar=0):
    """Mesin cuci darah masa kini: layar, dua pompa bundar, tabung saringan di sisi kirinya, dan tiang infus. Alasnya di z = 0, tingginya 2,7. Mengembalikan letak dunia ujung-ujung selangnya."""
    p, b, g, k = mat('badan mesin darah', '#f6f8fa', .3, lapis=.5), mat('sisi mesin darah', '#3f8fc4', .35, lapis=.4), mat('gelap mesin', '#2b3342', .4, lapis=.3), mat('krom', '#cfd6de', .2, logam=1)
    with Kumpul() as q:
        kubus((1.15, .95, .16), (0, 0, .20), g, .06); [(_roda_kecil(a, c, .09, .09)) for a in (-.45, .45) for c in (-.40, .40)]; kubus((1.02, .86, 1.72), (0, 0, 1.12), p, .09, seg=5); kubus((1.06, .80, .34), (0, 0, .50), b, .05)
        kubus((1.10, .34, .82), (0, -.08, 2.30), p, .08, (-.10, 0, 0), seg=5); kubus((.94, .02, .62), (0, -.262, 2.31), mat('layar darah', '#12344a', .12, lapis=1, pijar=.35), .02, (-.10, 0, 0))
        gr = [pijar('garis ' + w, w, 1.6) for w in ('#59e0a5', '#ffd35a', '#6fc6ff')]
        for i, m in enumerate(gr): _banyak_pipa([[(-.40 + .56 * j / 40, -.285 + .10 * (-.13 + .17 * i) * -1, 2.31 + (.17 - .17 * i) + .045 * (math.exp(-((j % 13 - 6) / 1.3) ** 2) if i == 0 else sin(j * (.5 + .25 * i)) * .6)) for j in range(41)]], .007, m)
        [kubus((.16, .012, .09), (.32, -.292 - .10 * d, 2.31 + d), gr[i], .01, (-.10, 0, 0)) for i, d in enumerate((.17, 0, -.17))]
        for a, z in ((-.24, 1.60), (.26, 1.60)): silinder(.20, .07, (a, -.42, z), mat('pompa', '#dfe5ec', .35, lapis=.4), .02, (pi / 2, 0, 0), 48); silinder(.145, .09, (a, -.43, z), g, .02, (pi / 2, 0, 0), 48); kubus((.23, .05, .055), (a, -.54, z), k, .02, (0, .6, 0)); bola(.035, (a, -.56, z), mat('knop', '#f0a63a', .4), seg=16)
        [silinder(.045, .03, (-.30 + .15 * i, -.43, 1.18), mat('tombol darah%d' % i, w, .35, lapis=.5), .01, (pi / 2, 0, 0), 24) for i, w in enumerate(('#37a06b', '#f0b42e', '#d9dee6', '#d9dee6', '#d9483b'))]
        antara((.62, .22, 1.9), (.62, .22, 3.28), .028, k); antara((.62, .22, 3.24), (1.02, .22, 3.24), .02, k); pipa([(1.0, .22, 3.24), (1.0, .22, 3.17), (1.03, .22, 3.14), (1.06, .22, 3.17)], .012, k)
        # kantong cairan bening
        tanpa_bayang(kubus((.32, .10, .48), (1.0, .22, 2.88), mat('kantong infus', '#cfe9f7', .08, lapis=1, alfa=.62), .045)); kubus((.21, .012, .14), (1.0, .16, 2.90), mat('label kantong', '#fdfcf6', .5), .005); antara((1.0, .22, 2.64), (1.0, .22, 2.54), .02, mat('leher kantong', '#2f7fd6', .4)); _banyak_pipa([[(1.0, .22, 2.54), (1.0, .22, 2.1), (.92, .22, 1.75), (.70, .18, 1.62), (.52, .1, 1.62)]], .012, mat('selang infus', '#e4f4fb', .05, lapis=1, alfa=.6))
        # tabung saringan
        X = (-.78, -.12); kubus((.34, .08, .07), (-.64, -.05, 1.72), g, .02); [bubut([(.135, z - .025), (.165, z - .025), (.165, z + .025), (.135, z + .025), (.135, z - .025)], g, (*X, 0), seg=40) for z in (1.72,)]
        silinder(.108, .94, (*X, 1.25), mat('serat saringan', '#ffffff', .8, benjol=.5, frek=7, jarak=.02, pijar=.12), .01, seg=48); tanpa_bayang(bubut([(.125, 1.20), (.132, 1.20), (.132, 2.24), (.125, 2.24), (.125, 1.20)], mat('selongsong', '#d9eef8', .04, lapis=1, alfa=.22), (*X, 0), seg=48))
        for z, w, s_ in ((2.22, '#d9483b', 1), (1.22, '#2f6fd0', -1)): bubut([(0, 0), (.150, 0), (.155, .02), (.155, .10), (.12, .15), (.045, .18), (.04, .27), (0, .27)], mat('tutup saringan' + w, w, .35, lapis=.5), (*X, z), rot=(0 if s_ > 0 else pi, 0, 0), seg=48)
    e = induk(q.isi, (x, y, 0), (0, 0, putar)); M_ = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(putar, 4, 'Z'); return e, lambda *p: M_ @ Vector(p)
def _kursi_rebah(x, y, putar=0, w='#2fa59a'):
    """Kursi rebah pasien menghadap +x: sandaran, dudukan, tumpuan kaki, dua lengan, dan bantal kepala. Dudukannya setinggi .98."""
    m, d, k, h = mat('bantalan' + w, w, .5, lapis=.25, benjol=.08, frek=10), mat('bantalan tua' + w, campur(w, '#0d2b3a', .35), .55), mat('krom', '#cfd6de', .2, logam=1), mat('putih kursi', '#f4f6f6', .4, lapis=.4)
    with Kumpul() as q:
        kubus((1.25, 1.02, .24), (.05, 0, .86), m, .10, (0, .05, 0), seg=6); s_ = Vector((-sin(.72), 0, cos(.72)))
        kubus((.24, 1.02, 1.55), tuple(Vector((-.58, 0, .92)) + s_ * .80), m, .10, (0, -.72, 0), seg=6); kubus((.20, .66, .34), tuple(Vector((-.58, 0, .92)) + s_ * 1.42 + Vector((cos(.72), 0, sin(.72))) * .16), h, .09, (0, -.72, 0), seg=6)
        kubus((.22, .98, 1.02), (1.02, 0, .56), m, .09, (0, -.62, 0), seg=6)
        for c in (-1, 1): kubus((1.05, .20, .12), (.05, c * .66, 1.24), h, .05, seg=5); antara((-.30, c * .66, 1.2), (-.30, c * .66, .55), .035, k); antara((.42, c * .66, 1.2), (.42, c * .66, .55), .035, k); antara((-.72, c * .55, .46), (.95, c * .55, .46), .04, k); [antara((a, c * .55, .46), (a, c * .55, .14), .035, k) for a in (-.6, .72)]; [_roda_kecil(a, c * .55, .10, .10) for a in (-.6, .72)]
        kubus((1.2, .9, .16), (.05, 0, .62), d, .04)
    return induk(q.isi, (x, y, 0), (0, 0, putar))
def _jas(B, kemeja='#a9c8e6', dasi='#8a2f36', w='#f9f9f5', stetoskop=True):
    """Jas dokter: bagian bawah sampai lutut, kerah, kancing, dan dasi. Badan bonekanya diberi baju berwarna sama dan lengan panjang."""
    m, g, k = mat('jas', w, .8, benjol=.12, frek=16), mat('lipatan jas', '#cfd3d6', .85), mat('kancing', '#8f8a7d', .4)
    def f():
        L = B.leher; a, z = Vector((0, 0, .1)), Vector((L.x * .92, L.y * .92, L.z * .86)); C = lambda h: a.lerp(z, (h - .1) / (L.z * .86 - .1)) if h > .1 else Vector((0, 0, h)); R = ((-1.42, .58, .70), (-1.44, .60, .72), (-1.40, .605, .725), (-.8, .565, .665), (-.2, .525, .61), (.15, .50, .56), (.35, .478, .52), (.55, .458, .475), (.66, .44, .44)); n = len(R) - 1
        def rr(h):
            for p, q in zip(R, R[1:]):
                if min(p[0], q[0]) <= h <= max(p[0], q[0]): t = (h - p[0]) / (q[0] - p[0] or 1); return p[1] + (q[1] - p[1]) * t, p[2] + (q[2] - p[2]) * t
            return (.43 + .04 * max(0, min(1, (h - .1) / (L.z * .86 - .1))),) * 2
        def P(w_, h, d=0): u, v = rr(h); c = C(h); return (c.x + (u + d) * cos(w_), c.y + (v + d) * sin(w_), c.z)
        def bawah(i, j): q = j * n; k_ = min(int(q), n - 1); q -= k_; h = R[k_][0] + (R[k_ + 1][0] - R[k_][0]) * q; b = .02 + .03 * max(0, min(1, (.1 - h) / 1.4)); return P(b + (2 * pi - 2 * b) * i, h)
        lembar(bawah, 60, 4 * n, m); kj, ds = mat('kemeja', kemeja, .75), mat('dasi', dasi, .6)
        lembar(lambda i, j: P((i - .5) * 2 * .50 * j, .95 + .60 * j, .012), 14, 14, kj); lembar(lambda i, j: P((i - .5) * (.13 + .06 * sin(pi * min(1, j * 1.2))) * (1 if j > .08 else .3 + j * 9), 1.0 + .58 * j, .03), 6, 14, ds); kubus((.05, .13, .09), P(0, 1.56, .035), ds, .02)
        for q in (-1, 1): lembar(lambda i, j: P(q * (.02 + .50 * j + (.05 + .22 * sin(pi * min(1, j * 1.05)) ** .8) * i), .93 + .62 * j - .10 * i * sin(pi * j), .028 - .008 * i), 6, 14, g if False else m, tebal=.02)
        _banyak_pipa([[P(.0, .92 - .84 * i / 8, .006) for i in range(9)]], .008, g); [bola(.035, P(.09, h, .012), k, (.5, 1, 1), 16) for h in (.78, .46, .14)]
        if stetoskop:
            t, l_ = mat('selang stetoskop', '#2b3342', .4, lapis=.4), mat('krom', '#cfd6de', .2, logam=1); N = lambda a, r=.335: (L.x * .97 + r * cos(a), L.y * .97 + r * sin(a), L.z + .235 + .05 * (cos(a) < 0)); pipa([P(.42, .98, .055), P(.44, 1.22, .06), P(.60, 1.50, .06), N(1.05), N(1.75), N(2.5), N(pi), N(-2.5), N(-1.75), N(-1.05), P(-.60, 1.50, .06), P(-.44, 1.22, .06), P(-.40, 1.04, .055)], .034, t)
            c, d = Vector(P(.42, .95, .02)), Vector(P(.42, .95, .10)); antara(tuple(c), tuple(d), .095, l_); antara(tuple(c + (d - c) * .8), tuple(d + (d - c) * .12), .078, t); [pipa([P(-.40, 1.06, .055), P(-.40 + e * .10, .92, .055), P(-.40 + e * .09, .74, .055)], .018, l_) for e in (-1, 1)]; [bola(.036, P(-.40 + e * .09, .72, .055), t, seg=16) for e in (-1, 1)]
        [lembar(lambda i, j: P(q * (.55 + .34 * i), -.42 + .02 * i + .34 * j, .022), 6, 4, m, tebal=.016) for q in (-1, 1)]; [_banyak_pipa([[P(q * (.55 + .34 * i / 6), -.08, .036) for i in range(7)]], .008, g) for q in (-1, 1)]
    return _pada(B, f)
def _ranjang(x, y, putar=0, s_=1, kosong=True, selimut='#6f93b8'):
    """Tempat tidur besi zaman dulu sepanjang 3,5 satuan, kepalanya di -x; permukaan kasurnya setinggi 1,06."""
    b, k, sp = mat('besi ranjang', '#eef0ea', .35, lapis=.5), mat('kuningan ranjang', '#d0a044', .25, logam=1), mat('seprai', '#fbfbf7', .85, benjol=.35, frek=4, jarak=.04)
    with Kumpul() as q:
        for X, t in ((-1.74, 2.05), (1.74, 1.62)):
            for Y in (-.72, .72): antara((X, Y, 0), (X, Y, t), .045, b); bola(.075, (X, Y, t + .05), k, seg=24)
            for z in (.62, t - .08): antara((X, -.72, z), (X, .72, z), .032, b)
            for i in range(1, 7): Y = -.72 + 1.44 * i / 7; antara((X, Y, .62), (X, Y, t - .08), .018, b)
        for Y in (-.70, .70): antara((-1.74, Y, .66), (1.74, Y, .66), .04, b)
        kubus((3.34, 1.36, .30), (0, 0, .86), mat('kasur', '#e9e4d4', .9, benjol=.2, frek=12), .09, seg=5); kubus((3.38, 1.42, .10), (0, 0, 1.0), sp, .05, seg=5); kubus((3.0, .02, .34), (.15, -.715, .88), sp, .008); bola(1, (-1.22, 0, 1.14), mat('bantal putih', '#ffffff', .85, benjol=.25, frek=5, jarak=.04), (.38, .56, .15), 40)
        if kosong: kubus((1.70, 1.46, .075), (.72, 0, 1.075), mat('selimut ranjang', selimut, .95, benjol=.5, frek=22, jarak=.012), .035, seg=4); kubus((1.72, .035, .42), (.72, -.74, .88), mat('selimut ranjang', selimut, .95, benjol=.5, frek=22, jarak=.012), .012); kubus((.34, 1.47, .035), (-.02, 0, 1.115), sp, .015)
    return induk(q.isi, (x, y, 0), (0, 0, putar), s_)
def _tromol(x, y, z=0, putar=0, s_=1):
    """Mesin cuci darah tromol, 1943: tromol bilah kayu mendatar berlilit pipa selofan, separuhnya di dalam bak berlapis enamel; di kirinya motor kecil bersabuk, di atasnya botol kaca di tiang."""
    kt, kd = kayu('bilah tromol', '#d6a560', '#a3713a', .9, 'X', .5, .2), kayu('rangka mesin', '#a8703f', '#6b4123', .8, 'X', .5, .2); kz = kayu('rangka mesin tegak', '#a8703f', '#6b4123', .8, 'Z', .5, .2); e, tp, lg = mat('enamel', '#f7f8f4', .2, lapis=.8), mat('tepi enamel', '#2f5f9e', .3, lapis=.6), mat('logam mesin', '#9aa3ae', .3, logam=1); R, Lb, zc = .72, 2.5, 1.62
    with Kumpul() as q:
        # rangka dan bak: setengah tabung dengan bibir biru
        for a in (-1.38, 1.38):
            for b in (-.72, .72): kubus((.13, .13, 1.10), (a, b, .55), kz, .02)
            kubus((.13, 1.57, .13), (a, 0, .98), kayu('rangka lintang', '#a8703f', '#6b4123', .8, 'Y', .5, .2), .02); kubus((.10, 1.40, .10), (a, 0, .30), kayu('rangka lintang', '#a8703f', '#6b4123', .8, 'Y', .5, .2), .02)
        for b in (-.72, .72): kubus((2.9, .13, .13), (0, b, .98), kd, .02)
        rb = .92; n = 40; prof = [(rb * cos(pi + pi * i / n), zc + rb * sin(pi + pi * i / n)) for i in range(n + 1)]; dl = [((rb - .05) * cos(2 * pi - pi * i / n), zc + (rb - .05) * sin(2 * pi - pi * i / n)) for i in range(n + 1)]; P = prof + dl; v = [(X, y_, z_) for X in (-1.45, 1.45) for y_, z_ in P]; N = len(P); f = [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)] + [tuple(range(N))[::-1], tuple(range(N, 2 * N))]; jala('bak', v, f, e, sudut=30)
        for X in (-1.45, 1.45): jala('tutup bak', [(X, y_, z_) for y_, z_ in prof], [tuple(range(n + 1))], e, halus=False).modifiers.new('t', 'SOLIDIFY').thickness = .05
        _banyak_pipa([[(-1.47, -rb, zc), (1.47, -rb, zc)], [(-1.47, rb, zc), (1.47, rb, zc)], [(-1.47, -rb, zc), (-1.47, rb, zc)], [(1.47, -rb, zc), (1.47, rb, zc)]], .035, tp, sisi=5); kubus((2.88, 2 * rb - .12, .02), (0, 0, zc - .10), mat('cairan bak', '#bfe3ee', .04, lapis=1, alfa=.75), 0)
        # tromol
        with Kumpul() as t:
            for i in range(26): A = 2 * pi * i / 26; kubus((Lb, .125, .05), (0, R * cos(A), R * sin(A)), kt, .012, (A - pi / 2, 0, 0))
            for X in (-Lb / 2 + .06, 0, Lb / 2 - .06): cincin_ = bubut([(R - .13, -.03), (R - .03, -.03), (R - .03, .03), (R - .13, .03), (R - .13, -.03)], lg, (X, 0, 0), rot=(0, pi / 2, 0))
            for X in (-Lb / 2 + .06, Lb / 2 - .06): [antara((X, 0, 0), (X, (R - .08) * cos(A), (R - .08) * sin(A)), .028, lg) for A in [2 * pi * i / 6 + .3 for i in range(6)]]; silinder(.12, .10, (X - .05, 0, 0), lg, .02, (0, pi / 2, 0), 32)
            nl = 21; _banyak_pipa([[(-Lb / 2 + .16 + (Lb - .32) * i / (nl * 24), (R + .062) * cos(2 * pi * i / 24), (R + .062) * sin(2 * pi * i / 24)) for i in range(nl * 24 + 1)]], .043, mat('selofan', '#f2f6f4', .06, lapis=1, alfa=.40, pijar=.05), sisi=5)
        induk(t.isi, (0, 0, zc)); antara((-1.78, 0, zc), (1.78, 0, zc), .045, lg); [(kubus((.12, .20, .74), (X, 0, 1.40), kz, .02), kubus((.14, .28, .16), (X, 0, zc), lg, .03)) for X in (-1.60, 1.60)]
        # motor dan sabuk di kanan
        silinder(.34, .07, (1.74, 0, zc), kayu('roda sabuk', '#c98d52', '#935f33', 1, 'Y'), .02, (0, pi / 2, 0), 64); silinder(.10, .09, (1.73, -.10, .62), lg, .02, (0, pi / 2, 0), 32); _banyak_pipa([[(1.775, .355 * cos(a), zc + .355 * sin(a)) for a in [pi * .06 + i * pi * .88 / 14 for i in range(15)]] + [(1.775, -.10 + .11 * cos(a), .62 + .11 * sin(a)) for a in [pi + .1 + i * (pi - .2) / 8 for i in range(9)]]], .022, mat('sabuk', '#4a3527', .8), True)
        silinder(.20, .46, (1.25, -.10, .62), mat('motor', '#3f5f55', .45, lapis=.3), .05, (0, pi / 2, 0), 48); [kubus((.36, .012, .02), (1.48, -.10 - .20, .62 + d), mat('sirip', '#2f473f', .6), 0) for d in (-.06, 0, .06)]; kubus((.62, .56, .07), (1.42, -.10, .38), kd, .02); kubus((.4, .3, .08), (1.48, -.10, .44), lg, .02)
        # tiang botol dan selang karet
        antara((-1.50, .55, 1.0), (-1.50, .55, 3.45), .032, lg); antara((-1.50, .55, 3.36), (-1.50, .22, 3.36), .024, lg); tanpa_bayang(bubut([(0, .02), (.06, 0), (.07, .10), (.20, .24), (.21, .62), (.17, .72), (.10, .74), (.10, .80), (0, .80)], mat('botol kaca mesin', '#dff0f4', .03, lapis=1, alfa=.40), (-1.50, .16, 2.50), seg=48)); bubut([(.212, .30), (.216, .30), (.216, .52), (.212, .52)], mat('garis botol', '#fbfaf2', .6), (-1.50, .16, 2.50), a0=-2.2, a1=-1.2, seg=16); bubut([(.215, .60), (.235, .60), (.235, .66), (.215, .66), (.215, .60)], lg, (-1.50, .16, 2.50)); antara((-1.50, .22, 3.13), (-1.50, .40, 3.13), .02, lg)
        pipa([(-1.50, .16, 2.50), (-1.50, .14, 2.25), (-1.72, .05, 2.0), (-1.92, .0, 1.80), (-1.80, 0, zc)], .032, mat('selang karet', '#c9764a', .6))
    return induk(q.isi, (x, y, z), (0, 0, putar), s_)
def _kaleng(x, y, z, r=.16, h=.42, w='#e0a02e', buka=True):
    """Kaleng jus bekas dengan pita warna."""
    b = mat('kaleng', '#c9ced4', .25, logam=1); wadah(r, h, .012, b, (x, y, z), dasar=.02) if buka else silinder(r, h, (x, y, z), b, .015); bubut([(r + .002, h * .14), (r + .006, h * .14), (r + .006, h * .86), (r + .002, h * .86)], mat('pita kaleng' + w, w, .55), (x, y, z), seg=40); bubut([(r + .006, h * .44), (r + .009, h * .44), (r + .009, h * .58), (r + .006, h * .58)], mat('garis kaleng', '#fbf4e0', .6), (x, y, z), seg=40)
DOKTER = dict(baju='#f9f9f5', lengan='panjang', celana='#5b6270', kulit='#e8b790', rambut='#7a5230', sepatu='#3a2b22', kerah='#a9c8e6')
SAWO, KUNING, COKELAT = '#c08257', '#d39a6c', '#a86d45'

# ---------- gambar pembuka ----------
def n8s_warung():
    """Dua anak di warung: yang satu terbatuk-batuk karena tersedak es teh, temannya menepuk punggungnya."""
    zm = 1.0; k = kayu('meja warung', '#c98d52', '#935f33', .8, 'X', .42, .3); kubus((7.4, 1.25, .1), (.3, -.75, zm - .05), k, .03); kubus((7.2, .08, .22), (.3, -1.28, zm - .2), kayu('sisi meja', '#a9713c', '#74491f', .8, 'X'), .02)
    A = Boneka(.42, .42, .73, -.42, leher=(.62, .02, 1.60), angguk=.22, toleh=-.42); G = A.w(1.40, .40, 1.05)
    A.buat(baju='#2f6fd0', kulit=SAWO, mulut='batuk', mata='rapat', alis=.5, tangan=(dict(p=A.w(.94, -.20, 1.20), telapak=tuple(A.w(0, 0, 0) - A.w(1, -.25, .15)), jari=tuple(A.w(0, 1, .75) - A.w(0, 0, 0)), jenis='datar'), dict(p=G, jenis='genggam', r=.17)), siku=((.2, -1, -.6), None), kaki=(A.w(1.1, -.3, -1.4), A.w(1.1, .3, -1.4)))
    _es_teh(*(G - Vector((.02, 0, .22))), 1, (.05, .16, 0), .55, 3, None); _cipratan(A.mulut(.68), A.h(1, -.1, -.02) - A.h(0, 0, 0), 60, 1.15, .02, mat('percik teh', '#c8702a', .08, lapis=1, sss=.2), 5, .32)
    B = Boneka(-.52, .5, .73, -.30, leher=(.22, 0, 1.74), toleh=-.05, angguk=.08); B.buat(baju='#e08a1e', celana='#4a3a63', kulit=KUNING, rambut='#2a1d18', gaya='kuncir', mulut='sedih', alis=.6, tangan=(dict(p=A.w(-.24, -.08, 1.12), jenis='datar', telapak=tuple(A.w(1, 0, 0) - A.w(0, 0, 0)), jari=(.2, .1, 1)), dict(p=B.w(.95, .45, .72), jenis='santai', telapak=(0, 0, -1))), kaki=(B.w(1.1, -.3, -1.4), B.w(1.1, .3, -1.4)))
    _gorengan(1.75, -.72, zm, .46); _es_teh(-1.05, -.72, zm, 1, (0, 0, 2), .78, 11, '#2f9e6b')
    for x, w in ((-1.95, '#cf3a2e'), (-2.25, '#3a2418')): bubut([(0, 0), (.115, 0), (.12, .02), (.12, .36), (.05, .44), (.045, .5), (.012, .62), (0, .62)], mat('botol saus' + w, w, .35, lapis=.5), (x, -.55 - (x + 2.25) * .5, zm))
    # tenda: dinding gedek, rak toples, untaian saset, terpal biru
    d = _bergambar('gedek', _anyaman('#e2c48c'), (1.3, 1.3), 'xz', kasar=.75, benjol=.5); kubus((5.4, .08, 3.2), (2.35, 2.5, 1.6), d, 0); bb = mat('bambu', '#b98f4a', .5, lapis=.3, ragam=.4, gelap='#8a6530', frek=6); [antara((x, y, 0), (x, y, 3.1), .06, bb) for x, y in ((-.38, 2.42), (5.0, 2.42), (-.85, -.1 + 2.2))]
    kubus((4.6, .5, .07), (2.5, 2.2, 1.62), k, .02); [_toples(x, 2.18, 1.66, .2, .42, w, t, i) for i, (x, w, t) in enumerate(((.55, ('#e23b3b', '#f0b42e', '#37a06b'), '#d9483b'), (1.1, '#f3d9a4', '#2f6fd0'), (1.65, ('#f28a12', '#fdf3df'), '#2f9e6b'), (2.2, '#8a4f2a', '#d9483b'), (2.75, ('#d6458a', '#7c4fd0', '#f0b42e'), '#e08a1e'), (3.3, '#f6d9b0', '#2f6fd0')))]
    [_renceng(.5 + .36 * i, 2.1, 2.72, 2, w) for i, w in enumerate(('#e23b3b', '#2f9e6b', '#f0a63a', '#7c4fd0', '#2f6fd0', '#e08a1e', '#d6458a', '#37a06b'))]
    t = mat('terpal', '#2b7fd6', .45, lapis=.25, benjol=.25, frek=2, jarak=.06, pijar=.28); lembar(lambda i, j: (-1.6 + 7.2 * i, -1.2 + 4.1 * j, 3.12 - .5 * j - .10 * sin(pi * i) * sin(pi * j) + .02 * sin(i * 40)), 60, 30, t, tebal=.02)
    # jalan dan rumah di kiri
    kubus((160, 160, .2), (0, 60, -.1), mat('tanah', '#c4a57c', .95, ragam=.3, gelap='#a98a62', frek=2), 0); kubus((90, 3.6, .1), (0, 9, -.03), mat('aspal', '#5d626c', .95, benjol=.4, frek=30, ragam=.15), 0); [kubus((1.1, .1, .02), (-24 + 2.6 * i, 9, .03), mat('marka', '#f2efe6', .8), 0) for i in range(14)]
    rumah(-12.5, 34, 0, 7, 5, 3.2); rumah(-23, 35, 0, 7, 5, 3.2, '#dfe9e4', '#a9543c'); [pohon(x, y, 0, q) for x, y, q in ((-6.8, 31, 1.9), (-18, 31, 1.8), (-3.5, 36, 2.2))]; kubus((90, 10, .1), (0, 17.6, .0), mat('rumput tepi', '#8dbb66', .95, ragam=.4, gelap='#6fa04f', frek=3), 0); sm = mat('semak', '#5f9a4a', .9, benjol=.9, frek=5, jarak=.12, ragam=.6, frek2=2); [bola(.62 + .12 * sin(i * 2.3), (-15 + 1.05 * i, 13.4, .4), sm, (1.1, .8, .85), 28, goyang=.22) for i in range(15)]
    langit([(-1, '#b59a78'), (0, '#ffe3bd'), (.25, '#f7d9b8'), (1, '#7fb0dc')], .75, ([(-1, '#ffe0b0'), (0, '#ffe2b8'), (.12, '#fbd9b4'), (.4, '#a9cbe8'), (1, '#6fa8de')], 1.1)); matahari((.75, .42, -.5), 3.0, '#ffe2b8', 2); lampu((-3.2, -5, 4), 300, 2.5, '#fff1de', (.2, 0, 1.5)); lampu((4, -4, 3), 110, 3, '#e4edff', (.4, 0, 1.5))
    kamera((.25, -5.6, 2.25), (.38, 0, 1.70), 44, 5.6, (.2, .1, 1.6)); return dict(terang=.4)
def n8s_buku():
    """Anak telentang di tikar; buku tebal di atas perutnya terangkat sedikit. Kedua tangannya tidak menyentuh buku."""
    lt = mat('ubin', '#e9e2d3', .25, lapis=.5); kubus((40, 14, .2), (0, -1.5, -.1), lt, 0); nt = mat('nat', '#cfc6b3', .8); [kubus((.018, 14, .004), (x, -1.5, .0), nt, 0) for x in [-12 + 1.1 * i for i in range(23)]]; [kubus((40, .018, .004), (0, y, .0), nt, 0) for y in [-6 + 1.1 * i for i in range(9)]]
    tk = _bergambar('tikar', _anyaman(('#ecd8a4', '#dcc083'), 8, 20, 1), (.42, .42), 'xy', kasar=.7, benjol=.4); kubus((4.3, 1.9, .03), (.18, .0, .015), tk, .01)
    for q in (-1, 1): [kubus((4.3, w, .034), (.18, q * d, .016), _bergambar('pinggir' + c, _anyaman(c, 8, 20, 1), (.42, .42), 'xy', kasar=.7, benjol=.4), .008) for w, d, c in ((.13, .86, '#c8372f'), (.06, .72, '#2f8f6b'))]
    Q = Matrix(((0, 0, -1), (0, 1, 0), (1, 0, 0))).to_euler(); A = Boneka(.42, .02, .25, putaran=Q, leher=(.12, 0, 1.75), angguk=.42, toleh=-.12); lembar(lambda i, j: (-1.62 + 1.0 * i, -.62 + 1.24 * j, .03 + .26 * (max(0, 1 - (2 * i - 1) ** 4) * max(0, 1 - (2 * j - 1) ** 6)) ** .5 * (1 - .35 * math.exp(-((i - .55) * 3.2) ** 2 - ((j - .5) * 2.6) ** 2))), 40, 40, mat('bantal', '#f4c04e', .85, benjol=.2, frek=30))
    A.buat(baju='#2f6fd0', celana='#33415c', kulit=SAWO, mulut='senyum', tungkai='pendek', sepatu=None, perut=.30, tangan=(dict(p=(.30, -.52, .10), telapak=(0, .2, -1), jari=(1, -.1, 0)), dict(p=(-.98, .34, .20), telapak=(0, -.3, 1), jari=(-.4, -1, 0))), siku=((0, -1, 0), (-.3, 1, -.1)), kaki=((1.57, -.17, -.02), (1.22, .17, .03)), ujung=((.35, -.15, 1), None), lutut=(None, (1, 0, .4)))
    with Kumpul() as g:
        buku((0, 0, 0), (.66, .86, .20), '#e2552f', 0); e = mat('emas sampul', '#f6d48a', .4, lapis=.4); silinder(.13, .008, (.02, .05, .197), e, .002); [kubus((.40, .03, .008), (.02, y, .2), e, .002) for y in (-.22, -.29, .32)]
    induk(g.isi, (.17, -.02, .545), (.03, -.05, .32))
    # dinding, jendela, kipas, dan hiasan
    d = mat('dinding kuning', '#f3d38c', .95, benjol=.05, frek=16); _dinding_lubang(2.6, -.75, 1.35, 1.12, 3.2, d, Z=5); kubus((40, .06, .22), (0, 2.57, .11), mat('plin', '#b98a57', .6), .01); pt = mat('kusen putih', '#fbfaf5', .45, lapis=.3); _kusen(2.6, -.75, 1.35, 1.12, 3.2, pt); gm = _gorden(-1.35, -.62, .85, 3.3, 2.42, '#2f9f94', 5, kumpul=.35); _gorden(1.22, 1.95, .85, 3.3, 2.42, '#2f9f94', 5, gm, .35); antara((-1.55, 2.4, 3.33), (2.15, 2.4, 3.33), .03, kayu('batang gorden', '#a8703f', '#6b4123'))
    _kipas_angin(-1.80, 1.62, 0, 1.44, -.72, '#3aa0d8', .12, .46); kubus((1.5, .6, .62), (2.9, 1.95, .31), kayu('lemari pendek', '#b97a45', '#7d4c28', .8, 'X', .45, .3), .04); [kubus((.62, .03, .46), (2.55 + .7 * i, 1.64, .31), kayu('pintu lemari', '#c98d52', '#935f33', .9, 'X', .45, .3), .02) for i in (0, 1)]
    silinder(.16, .3, (2.75, 1.95, .62), mat('pot', '#f4f1e8', .35, lapis=.5), .05); h = mat('daun hias', '#3f9a55', .5, ragam=.4, gelap='#2f7a42'); a = _acak(5)
    for i in range(13): t = 2 * pi * i / 13; r = a.uniform(.22, .42); pipa([(2.75, 1.95, .9), (2.75 + .5 * r * cos(t), 1.95 + .4 * r * sin(t), 1.12 + .2 * a.random()), (2.75 + r * cos(t), 1.95 + .7 * r * sin(t), 1.32 + .25 * a.random()), (2.75 + 1.35 * r * cos(t), 1.95 + .9 * r * sin(t), 1.15 + .2 * a.random())], .045, h, ujung=lambda q: .25 + 1.6 * sin(pi * min(1, q * 1.02)) ** .8 * (1 - .4 * q), sisi=3)
    kubus((1.0, .06, .72), (-1.98, 2.57, 2.55), kayu('bingkai', '#a8703f', '#6b4123'), .02); _tempelan('lukisan gunung', _lukisan(), .86, .58, (-1.98, 2.53, 2.55))
    _padang(z=-.4); [pohon(x, y, -.3, q) for x, y, q in ((-1.9, 9, 1.6), (2.4, 10, 1.8), (.4, 14, 2.1))]; _cerah((.35, -.75, -.62), 3.2); lampu((-3.5, -4.2, 4.5), 330, 3, '#fff0da', (0, 0, .5)); lampu((4, -4, 3.5), 130, 3.5, '#e2ecff', (0, 0, .5)); kamera((.16, -5.35, 2.75), (.16, .3, .92), 47); return dict(terang=.25)
def _lukisan():
    """Lukisan kecil: langit, dua gunung, dan sawah."""
    h, w = 116, 172; A = np.ones((h, w, 4)); Y, X = np.mgrid[0:h, 0:w]; A[..., :3] = _rgb('#bfe3f5'); g1 = 88 - np.abs(X - 58) * .95; g2 = 72 - np.abs(X - 118) * .8; A[(X - 140) ** 2 + (Y - 92) ** 2 < 110, :3] = _rgb('#f7c64a'); A[Y < g1, :3] = _rgb('#5f86b5'); A[Y < g2, :3] = _rgb('#4c9a78'); A[Y < 30 + 4 * np.sin(X / 14), :3] = _rgb('#9ccb5a'); A[(Y < 30) & ((X + Y * 2) % 22 < 3), :3] = _rgb('#6fa73c'); return A
def n8s_balon():
    """Lomba meniup balon Agustusan: balon anak di kiri hampir meletus, balon anak di kanan masih kecil."""
    A = Boneka(-1.62, 0, putar=-.10, leher=(.05, 0, 1.75), angguk=.0, toleh=-.10); d = A.h(1, 0, .03) - A.h(0, 0, 0); P = A.mulut(.70); _balon(P, d, .66, '#e8322f'); d = d.normalized(); c, n = _di_balon(P, d, .66, .17, (0, -.75, -1))
    A.buat(baju='#2f6fd0', kulit=SAWO, mulut='tiup', mata='tutup', tangan=(dict(p=c + n * .04, jenis='datar', telapak=tuple(-n), jari=(1, .1, -.45)), dict(p=P + d * .07, jenis='genggam', r=.035, u=tuple(d), t=(0, -.2, 1))), siku=((-.2, -.6, -1), (0, 1, -1)))
    B = Boneka(1.66, .02, putar=pi + .12, leher=(.05, 0, 1.75), angguk=.0, toleh=.12); d = (B.h(1, 0, .0) - B.h(0, 0, 0)).normalized(); P = B.mulut(.70); _balon(P, d, .20, '#f7b51e'); c, n = _di_balon(P, d, .20, .55, (0, -.4, -1))
    B.buat(baju='#e08a1e', celana='#4a3a63', kulit=KUNING, rambut='#2a1d18', gaya='kuncir', mulut='tiup', mata='buka', alis=.35, tangan=(dict(p=P + d * .07, jenis='genggam', r=.035, u=tuple(d), t=(0, .2, 1)), dict(p=c + n * .04, jenis='datar', telapak=tuple(-n), jari=(-1, .1, -.1))), siku=((0, 1, -1), (0, -.6, -1)))
    # penonton duduk di rumput sambil bersorak
    for x, y, w, q, g, kl, m_ in ((-.72, 2.3, '#2f9e6b', -pi / 2 + .12, 'pendek', COKELAT, 'tawa'), (.10, 2.55, '#d6458a', -pi / 2, 'kuncir', KUNING, 'tawa'), (.90, 2.35, '#7c4fd0', -pi / 2 - .15, 'pendek', SAWO, 'tawa')):
        C = Boneka(x, y, .20, putar=q, k=.46, angguk=-.12); C.buat(baju=w, kulit=kl, gaya=g, mulut=m_, mata='tutup', tungkai='pendek', tangan=(C.w(.42, -.72, 2.55), C.w(.42, .72, 2.55)), siku=((0, -1, -.2), (0, 1, -.2)), kaki=(C.w(.62, .18, -.42), C.w(.72, -.20, -.42)), lutut=(tuple(C.w(.8, -1, .35) - C.w(0, 0, 0)), tuple(C.w(.8, 1, .35) - C.w(0, 0, 0))))
    _padang(); _helai_(-7, 7, -2, 9, 5200); rumah(-5.4, 11.5, 0, 6.4, 4.4, 3.1, '#f7ead2', '#c4532f'); rumah(5.9, 12.0, 0, 6.4, 4.4, 3.1, '#d8ebe2', '#b5502f'); [pohon(x, y, 0, q) for x, y, q in ((-3.4, 21, 2.6), (3.9, 22, 2.6), (-11.5, 13, 2.3), (12.5, 14, 2.3))]
    p = mat('cat pagar', '#fbfaf5', .7); [kubus((.16, .05, .85), (-9 + .34 * i, 7.0, .42), p, .02) for i in range(54)]; [kubus((19, .04, .08), (0, 7.05, z), p, .01) for z in (.28, .65)]
    [_umbul(x, y, t, a, b, s_) for x, y, t, a, b, s_ in ((-3.2, 2.6, 4.2, '#d9262e', '#f7b51e', 1), (3.35, 2.8, 4.3, '#2f6fd0', '#fbfaf5', -1), (-4.9, 5.2, 4.4, '#2f9e6b', '#f7b51e', 1), (4.9, 5.4, 4.4, '#d6458a', '#fbfaf5', -1))]
    _umbai((-4.2, 1.2, 3.35), (4.2, 1.2, 3.3), 26, .42, .30); _umbai((-5, 5.6, 4.3), (5, 5.6, 4.3), 26, .5, .34)
    _cerah((.45, .6, -.7), 3.3); lampu((-2, -6, 3.5), 220, 4, '#fff2e0', (0, 0, 1.8)); kamera((.02, -6.6, 1.95), (.02, 0, 1.93), 44, 5.6, (0, 0, 1.9)); return dict(terang=.12)
def _helai_(x0, x1, y0, y1, n): rumput(x0, x1, y0, y1, n, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.07, .18), 0, .018)
def _embun_kaca(n=640):
    """Larik embun napas: bercak putih bertepi lembut, dengan gambar senyum yang digores jari."""
    Y, X = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1; r = np.hypot(X, Y); d = _derau(n, 5, 4); a = np.clip((.97 + .09 * (d - .5) * 2 - r) / .46, 0, 1); a = a * a * (3 - 2 * a) * (.74 + .18 * _derau(n, 60, 9)); s = np.hypot(X, Y - .10)
    g = np.where(Y < -.04, np.abs(s - .40), 9.0); g = np.minimum(g, np.hypot(np.abs(X) - .374, Y + .04))
    for x in (-.19, .19): g = np.minimum(g, np.hypot(X - x, np.maximum(np.abs(Y - .30) - .07, 0)))
    a *= 1 - .93 * np.clip((.070 - g) / .025, 0, 1); A = np.ones((n, n, 4)); A[..., 3] = np.clip(a, 0, .97); return A
def n8s_jendela():
    """Pagi berkabut: anak meniup kaca jendela dari dalam rumah dan kacanya berembun."""
    from adegan_tatasurya7 import _pisang, _jam_dinding
    kubus((30, 12, .2), (0, -6, -.1), kayu('lantai kayu', '#b98352', '#8a5a33', .4, 'X', .5, .2), 0); _jam_dinding((-3.25, -.02, 3.02), .36, 6, 5, '#f0a63a'); d = mat('dinding toska', '#7cc0b4', .95, benjol=.05, frek=16); x0, x1, z0, z1 = -1.36, 2.30, 1.36, 3.35; _dinding_lubang(0, x0, x1, z0, z1, d, .22, (-9, 6), 5); k = kayu('kusen kayu', '#c08550', '#885732', .9, 'X', .45, .3); _kusen(0, x0, x1, z0, z1, k, 2, .1, False, True, [.62])
    A = Boneka(-.80, -.74, putar=pi / 2 - .72, leher=(.34, 0, 1.70), angguk=.0, toleh=-.05); P = A.mulut(.66); A.buat(baju='#f0a63a', lengan='panjang', kulit=SAWO, mulut='tiup', mata='buka', kerah='#fbfaf5', tangan=(dict(p=(-.16, -.36, z0 + .06), jenis='datar', telapak=(0, 0, -1), jari=(.5, 1, 0)), dict(p=(-.62, -.22, z0 + .06), jenis='datar', telapak=(0, 0, -1), jari=(.2, 1, 0))))
    tanpa_bayang(kubus((x1 - x0, .012, z1 - z0), ((x0 + x1) / 2, .10, (z0 + z1) / 2), kaca('kaca jendela', '#f4fbff', 0, 1.06), 0)); _tempelan('embun', _embun_kaca(), 1.22, 1.22, (P.x + .36, .085, P.z + .02), pijar=.6)
    _gorden(-2.1, -1.28, .8, 3.45, -.20, '#e8604a', 5, kumpul=.3); _gorden(1.66, 2.42, .8, 3.45, -.20, '#e8604a', 5, kumpul=.3); antara((-2.3, -.22, 3.48), (3.2, -.22, 3.48), .03, k)
    random.seed(4); _padang('#6fa84f', '#4f8a3c', -.4); [_pisang(x, y, -.3, q) for x, y, q in ((-.9, 2.5, 1.45), (1.9, 3.4, 1.35), (-2.8, 3.9, 1.6), (.6, 5.2, 1.6), (4.2, 5.4, 1.6), (-5.4, 6.5, 1.7))]; sm = mat('semak', '#62a950', .9, benjol=.9, frek=5, jarak=.12, ragam=.6, gelap='#4a8a3e', frek2=2); [bola(.8, (-6.5 + 1.25 * i, 3.6 + .5 * sin(i * 2.1), .35), sm, (1.1, .8, .95), 28, goyang=.22) for i in range(10)]; [pohon(x, y, 0, q) for x, y, q in ((-2, 13, 2.2), (4, 14, 2.4), (9, 13, 2.2), (-8, 13, 2.4), (-13, 15, 2.4))]
    for i, y in enumerate((4.6, 8.5, 11.8, 17)): o = kubus((120, .01, 30), (0, y, 8), mat('kabut%d' % i, '#e4f1f6', 1, alfa=(.10, .30, .36, .45)[i], pijar=.75), 0); tanpa_bayang(o)
    langit([(-1, '#b9c9b8'), (0, '#eef5f8'), (1, '#cfe4f2')], .9); matahari((.3, -.7, -.6), 1.8, '#fff0d8', 6); lampu((-1.6, -4.2, 3.2), 230, 2, '#ffe0b4', (-.3, 0, 1.8)); lampu((3.2, -3.6, 3.4), 110, 2.5, '#ffe9cc', (0, 0, 1.8)); kamera((3.35, -3.35, 2.2), (.30, -.25, 2.04), 39); return dict(terang=.25)
def _pohon_jalan(P): [pohon(x, y, 0, q) for x, y, q in P]
def n8s_asap():
    """Anak berseragam menunggu angkot sambil menutup hidung; asap rokok dua orang di bangku warung kopi melayang ke arahnya."""
    A = Boneka(-1.98, -.05, putar=-.42, leher=(.0, 0, 1.75), toleh=.12, angguk=.02, miring=-.06); m = A.h(.80, .02, -.20)
    A.buat(baju='#fbfbf8', celana='#26385f', kulit=SAWO, masuk=True, mulut=None, mata='rapat', alis=.55, kerah='#fbfbf8', tangan=(dict(p=A.w(1.06, -.62, 1.62), jenis='datar', telapak=(1, .1, .1), jari=(.05, -.2, 1)), dict(p=m, jenis='datar', telapak=tuple(A.h(0, 0, 0) - A.h(1, 0, 0)), jari=tuple(A.h(0, -1, .35) - A.h(0, 0, 0)))), siku=((0, -.5, -1), (0, .8, -1))); _ransel(A, '#d9483b')
    # bangku dan dua orang dewasa
    k = kayu('bangku warung', '#c08a55', '#835630', .8, 'X', .45, .3); kubus((2.9, .52, .09), (2.02, .30, .66), k, .03); [kubus((.1, .42, .62), (x, .30, .31), kayu('kaki bangku', '#a9713c', '#74491f', .8, 'Z'), .02) for x in (.82, 3.2)]
    def dewasa(x, putar, tangan, **w): D = Boneka(x, .30, .70 + .21, putar=putar, k=.56, **w.pop('pose')); D.buat(kaki=(D.w(1.02, -.26, -1.63), D.w(1.02, .26, -1.63)), tangan=tangan(D), **w); return D
    def kumis(D):
        def f(): g = mat('kumis', '#241a15', .8); [pipa([(.585, 0, -.155), (.575, q * .10, -.15), (.545, q * .19, -.205)], .034, g, ujung=lambda t: 1 - .6 * t) for q in (-1, 1)]
        with Kumpul() as g: f()
        e = induk(g.isi); e.matrix_local = D.M @ D.H
    D1 = dewasa(1.32, -pi / 2 - .95, lambda D: (dict(p=D.w(.92, -.18, .55), jenis='santai', telapak=(0, 0, -1)), dict(p=D.w(1.02, .62, 1.30), jenis='santai', telapak=tuple(D.w(0, -1, .2) - D.w(0, 0, 0)), jari=tuple(D.w(.5, -.1, 1) - D.w(0, 0, 0)))), pose=dict(toleh=-.05, angguk=-.05, leher=(.05, 0, 1.75)), baju='#4f8f5a', celana='#5b4a3a', kulit=COKELAT, mulut='tiup', mata='tutup', alis=0, sepatu='#4a3a30'); kumis(D1)
    D2 = dewasa(2.72, -pi / 2 - .30, lambda D: (dict(p=D.w(1.0, -.52, 1.36), jenis='santai', telapak=tuple(D.w(0, 1, .2) - D.w(0, 0, 0)), jari=tuple(D.w(.4, .1, 1) - D.w(0, 0, 0))), dict(p=D.w(.92, .25, .55), jenis='santai', telapak=(0, 0, -1))), pose=dict(toleh=-.45, angguk=.0, leher=(.05, 0, 1.75)), baju='#c9853f', celana='#33415c', kulit=SAWO, mulut='tawa', mata='tutup', alis=0, sepatu='#3a3d46', rambut='#5a5552')
    u1 = _rokok(D1.T[1] + (D1.w(.12, .06, .30) - D1.w(0, 0, 0)), D1.w(.55, .5, .55) - D1.w(0, 0, 0)); u2 = _rokok(D2.T[0] + (D2.w(.12, -.06, .30) - D2.w(0, 0, 0)), D2.w(.6, -.35, .55) - D2.w(0, 0, 0)); mt = D1.mulut(.75)
    _pita_asap([tuple(u1), (u1.x - .15, u1.y - .02, u1.z + .35), (u1.x - .55, u1.y - .05, u1.z + .72), (u1.x - 1.15, u1.y - .1, u1.z + .72), (u1.x - 1.95, u1.y - .1, u1.z + .95), (u1.x - 2.9, u1.y, u1.z + .95)], .05, .85, .55, 3); _pita_asap([tuple(mt), (mt.x - .5, mt.y - .15, mt.z + .02), (mt.x - 1.1, mt.y - .2, mt.z + .10), (mt.x - 2.0, mt.y - .2, mt.z + .05), (mt.x - 3.0, mt.y - .1, mt.z + .2)], .08, .95, .50, 8)
    _pita_asap([tuple(u2), (u2.x + .05, u2.y - .02, u2.z + .4), (u2.x - .2, u2.y - .02, u2.z + .85), (u2.x - .7, u2.y - .05, u2.z + 1.15), (u2.x - 1.5, u2.y - .05, u2.z + 1.25)], .05, .75, .5, 5)
    # warung kopi: dinding papan hijau, meja, termos, gelas kopi, atap seng
    for i in range(12): kubus((.31, .08, 3.0), (1.05 + .325 * i, 1.75, 1.5), kayu('papan hijau%d' % (i % 3), ('#6fae8f', '#7ab999', '#65a285')[i % 3], ('#4c8469', '#559174', '#467a61')[i % 3], .8, 'Z', .6, .1), .01)
    kubus((3.9, .62, .09), (2.85, 1.38, 1.42), k, .02); kubus((3.8, .07, 1.36), (2.85, 1.12, .70), kayu('muka meja', '#d9a566', '#a9743f', .8, 'X', .5, .2), .02); lembar(lambda i, j: (.62 + 4.6 * i, -.35 + 2.3 * j, 3.05 + .12 * j + .03 * sin(i * 95)), 190, 6, mat('seng', '#c3cad0', .4, logam=.6, ragam=.5, gelap='#8f7f70', frek=5), tebal=.015); [antara((x, -.25, 0), (x, -.25, 3.05), .05, kayu('tiang', '#a9713c', '#74491f', .8, 'Z')) for x in (4.15,)]
    bubut([(0, 0), (.2, 0), (.21, .03), (.21, .55), (.12, .64), (.12, .74), (0, .74)], mat('termos', '#d9483b', .3, lapis=.6), (2.05, 1.38, 1.465)); [_toples(x, 1.42, 1.465, .19, .40, w, t, i + 3) for i, (x, w, t) in enumerate(((2.6, '#5a3a24', '#e08a1e'), (3.08, '#f3e6c8', '#2f6fd0'), (3.56, ('#e0a94f', '#c98231'), '#d9483b')))]
    kc = kaca('gelas kopi', '#fbfdff', 0, 1.45); [(tanpa_bayang(wadah(.11, .27, .01, kc, (x, .24, .705), dasar=.02, bulat=.02)), silinder(.097, .18, (x, .24, .728), mat('kopi', '#2e1a10', .15, lapis=.8), .004)) for x in (2.02,)]
    # jalan dan angkot
    kubus((160, 160, .2), (0, 84, -.13), mat('padang jauh', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); kubus((90, 8, .2), (0, -1.2, -.10), mat('tepi jalan', '#cdb692', .95, benjol=.4, frek=8, ragam=.3, gelap='#b59c76'), 0); kubus((90, 6.6, .1), (0, 6.2, -.08), mat('aspal', '#5d626c', .95, benjol=.4, frek=30, ragam=.15), 0); [kubus((1.5, .13, .02), (-28 + 3.2 * i, 6.2, -.02), mat('marka', '#f2efe6', .8), 0) for i in range(20)]; kubus((90, .3, .16), (0, 2.85, -.02), mat('tepi beton', '#d6cfc2', .9), .03)
    _angkot(.95, 4.35, -.03, 1.36); rumah(-7.5, 17, 0, 7, 4.6, 3.2); rumah(3.0, 18, 0, 7, 4.6, 3.2, '#dfe9e4', '#a9543c'); _pohon_jalan(((-3.0, 14, 2.1), (-12.5, 14, 2.2), (8.5, 14, 2.2), (-.2, 17, 2.2)))
    _cerah((.42, .55, -.72), 3.0); lampu((-3, -6, 3.6), 280, 3, '#fff2e0', (0, 0, 1.5)); lampu((3.5, -4.5, 2.6), 130, 2, '#ffe9cc', (2, 0, 1.3)); kamera((-.05, -7.9, 2.3), (.42, 0, 1.55), 43, 7.1, (0, 0, 1.6)); return dict(terang=.15)
def n8s_sampah():
    """Anak memilah sampah: tiga tong berbeda warna, masing-masing bergambar daun, botol plastik, dan stoples kaca."""
    pt = mat('lambang', '#fdfbf2', .55); random.seed(5); a = _acak(4)
    def daun():
        with Kumpul() as g: _pelat_([(0, -.27), (.12, -.17), (.19, .0), (.16, .15), (.0, .33), (-.16, .15), (-.19, .0), (-.12, -.17)], pt, .02); [antara((0, -.40, .012), (0, .20, .014), .014, mat('tulang', '#2f8a45', .6))]; [antara((0, h, .014), (q * .10, h + .09, .014), .010, mat('tulang', '#2f8a45', .6)) for h in (-.12, .0, .10) for q in (-1, 1)]
        return g.isi
    def botol():
        with Kumpul() as g: _pelat_([(-.12, -.33), (.12, -.33), (.14, -.30), (.14, .06), (.06, .20), (.06, .26), (-.06, .26), (-.06, .20), (-.14, .06), (-.14, -.30)], pt, .012); kubus((.15, .07, .02), (0, .315, .01), pt, .008); [kubus((.28, .018, .024), (0, h, .012), mat('ulir', '#1f63b5', .6), 0) for h in (-.20, -.10, .0)]
        return g.isi
    def stoples():
        with Kumpul() as g: _pelat_([(-.17, -.31), (.17, -.31), (.20, -.27), (.20, .10), (.14, .17), (-.14, .17), (-.20, .10), (-.20, -.27)], pt, .014); kubus((.32, .10, .02), (0, .245, .01), pt, .012); kubus((.045, .28, .024), (-.11, -.08, .012), mat('kilap', '#c98a12', .6), .008)
        return g.isi
    X = (-.52, .82, 2.16); W = ('#37a052', '#2f7fd6', '#f0b42e')
    def isi0(): [_kulit_pisang((-.16, .02, 1.27), (.1, .1, .4), .58), _kulit_pisang((.20, .10, 1.25), (-.2, .15, 2.0), .56)]; [_daun_segar((a.uniform(-.26, .26), a.uniform(-.20, .20), 1.12 + a.uniform(0, .10)), a.uniform(0, 6.3), .30, i) for i in range(16)]; bola(.36, (0, 0, .92), mat('sampah dapur', '#6f8f3f', .9, benjol=.9, frek=6, jarak=.1), (1.1, 1, .5), goyang=.2)
    def isi1(): [_botol_plastik((x, y, z), r, .72, w, t) for x, y, z, r, w, t in ((-.20, -.10, 1.18, (.5, .9, .3), '#9ed8ee', '#e23b3b'), (.20, .05, 1.16, (-.6, .5, 1.2), '#c9ecd6', '#2f6fd0'), (.0, .24, 1.22, (.2, -.7, 2.4), '#9ed8ee', '#f0a63a'))]; bola(.38, (0, 0, .86), mat('kantong plastik', '#eef3f6', .35, lapis=.4, benjol=.5, frek=5, jarak=.08), (1.1, 1, .55), goyang=.25)
    def isi2(): [_botol_kaca((x, y, z), r, .85, w) for x, y, z, r, w in ((-.20, -.05, 1.20, (.25, -.35, 0), '#5fae74'), (.18, .10, 1.18, (-.2, .3, 0), '#b5723a'), (.05, -.20, 1.10, (.5, .15, .5), '#8fc7d6'))]
    for x, w, f, l in zip(X, W, (isi0, isi1, isi2), (daun, botol, stoples)): _tong(x, .55, w, 1.0, f); induk(l(), (x, .115, .74), (pi / 2 - .085, 0, 0), 1.08)
    A = Boneka(-1.72, -.02, putar=.12, leher=(.12, 0, 1.75), toleh=-.38, angguk=.18); G = A.w(1.30, -.16, 1.30); A.buat(baju='#e08a1e', celana='#4a3a63', kulit=KUNING, rambut='#2a1d18', gaya='kuncir', mulut='senyum', sepatu='#3f6fb5', tangan=(dict(p=G, jenis='santai', telapak=(.3, .2, -1), jari=(1, .1, -.5)), dict(p=A.w(.42, .62, .05), jenis='santai')), siku=((0, -.7, -1), None)); _kulit_pisang(G + Vector((.09, -.02, -.30)), (.05, -.08, .5), .95, 1)
    h = A.T[1]; kt = mat('kresek', '#2c2f38', .35, lapis=.5, benjol=.5, frek=7, jarak=.05); bola(.36, (h.x + .02, h.y, h.z - .62), kt, (.82, .72, 1.05), goyang=.18, frek=2.4); [pipa([(h.x + q * .12, h.y, h.z - .28), (h.x + q * .09, h.y, h.z - .12), (h.x + q * .02, h.y, h.z + .02)], .035, kt) for q in (-1, 1)]
    # halaman: jalan semen, rumput, rumah, pagar tanaman
    kubus((160, 160, .2), (0, 70, -.16), mat('rumput halaman', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0); kubus((60, 3.4, .14), (0, .35, -.07), mat('semen', '#d5cdbd', .92, benjol=.25, frek=9, ragam=.25, gelap='#c0b6a3'), .03); [kubus((.02, 3.4, .01), (x, .35, .0), mat('nat semen', '#b0a692', .9), 0) for x in (-4.8, -2.4, 0, 2.4, 4.8)]
    rumput(-9, 9, 2.1, 9, 5200, mat('helai', '#79ab54', .8, ragam=.5, gelap='#548a38'), (.07, .18), -.06, .018); kubus((17, .3, 6.5), (1.5, 9.2, 3.2), mat('dinding rumah', '#f5e6cc', .9, benjol=.1, frek=14), 0); kubus((17, .34, .5), (1.5, 9.18, .2), mat('lis bawah', '#b5694a', .8), 0)
    pk = mat('kusen putih', '#fbfaf5', .5); kd = kayu('pintu rumah', '#3f8f86', '#2a655f', 1, 'Z', .5, .3); kubus((1.9, .2, 3.9), (-1.9, 9.0, 1.9), pk, .03); kubus((1.6, .2, 3.6), (-1.9, 8.95, 1.8), kd, .03); bola(.07, (-1.25, 8.8, 1.8), mat('gagang', '#d9b04a', .3, logam=1)); kubus((3.0, .2, 2.1), (3.2, 9.0, 2.5), pk, .03)
    for x in (2.5, 3.9): kubus((1.2, .2, 1.8), (x, 8.95, 2.5), mat('kaca rumah', '#8fc1d8', .08, lapis=.6), .02)
    kubus((18, 2.2, .2), (1.5, 8.4, 4.75), mat('atap teras', '#c25d3c', .7, ragam=.5, frek2=3), .04, (.16, 0, 0)); sm = mat('semak', '#5f9a4a', .9, benjol=.9, frek=5, jarak=.12, ragam=.6, frek2=2)
    for i, x in enumerate((-5.6, -4.4, .35, 1.4, 5.5, 6.6)): bola(.72, (x, 8.0, .45), sm, (1.1, .8, .95), 32, goyang=.2); [bola(.09, (x + a.uniform(-.65, .65), 7.45 + a.uniform(-.05, .1), .45 + a.uniform(-.1, .6)), mat('bunga%d' % (i % 3), ('#e8557a', '#f6c53a', '#fbfaf5')[i % 3], .6), seg=14) for _ in range(9)]
    pohon(-7.4, 7.0, 0, 2.0); _cerah((.5, .6, -.72), 3.1); lampu((-3, -6, 4), 240, 3.5, '#fff2e0', (.3, 0, 1)); kamera((.25, -7.0, 3.2), (.24, .3, 1.47), 43, 7.1, (0, 0, 1.3)); return dict(terang=.12)
def _pelat_(P, m, bulat=.01, t=.02):
    """Lempeng datar kecil di bidang xy setebal t, dari titik-titik tepinya."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, 0)) for x, y in P]); g = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, t), verts=[e for e in g['geom'] if isinstance(e, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return dari_bm('pelat', bm, m, (0, 0, 0), (0, 0, 0), False)
def _daun_segar(P, a, u, i=0):
    m = mat('daun sampah%d' % (i % 3), ('#5fa03e', '#86b84a', '#c79a3a')[i % 3], .6); return lembar(lambda p, q: ((q - .5) * u, (p - .5) * .5 * u * sin(pi * min(1, q + .04)), .10 * u * ((2 * p - 1) ** 2 + 2 * (q - .5) ** 2)), 4, 8, m, P, (.3 * sin(i * 1.7), .3 * cos(i * 2.3), a))
def n8s_punggung():
    """Di kelas, seorang anak menempelkan kepalan tangannya ke punggung bawah; temannya melihat kepalan tangannya sendiri. Model torso di meja guru tidak memperlihatkan ginjal."""
    A = Boneka(-.22, 0, putar=pi / 2 + .30, leher=(.02, 0, 1.75), toleh=-1.28, angguk=.10); H = A.w(-.60, -.16, .60); A.buat(baju='#fbfbf8', celana='#26385f', kulit=KUNING, rambut='#2a1d18', gaya='kuncir', masuk=True, tungkai='pendek', rok='#26385f', mulut='senyum', kerah='#fbfbf8', tangan=(dict(p=H, jenis='kepal', telapak=tuple(A.w(-1, 0, 0) - A.w(0, 0, 0)), jari=tuple(A.w(0, 1, .06) - A.w(0, 0, 0))), None), siku=((1, -.25, .05), None))
    B = Boneka(1.42, .20, putar=pi + .45, leher=(.03, 0, 1.75), toleh=.05, angguk=.26); H = B.w(.98, .20, 1.42); B.buat(baju='#fbfbf8', celana='#26385f', kulit=SAWO, masuk=True, mulut='senyum', kerah='#fbfbf8', alis=0, tangan=(None, dict(p=H, jenis='kepal', telapak=tuple(B.w(-1, 0, 0) - B.w(0, 0, 0)), jari=(0, 0, 1))), siku=(None, (0, .5, -1)))
    # meja guru dan model torso
    k = kayu('meja guru', '#b97a45', '#7d4c28', .8, 'X', .45, .3); kubus((2.9, 1.3, .1), (-2.55, 2.5, 1.32), k, .03); kubus((2.6, .08, .9), (-2.55, 1.98, .84), kayu('muka meja guru', '#c98d52', '#935f33', .8, 'X', .45, .3), .02); [kubus((.12, 1.1, 1.3), (x, 2.5, .64), k, .02) for x in (-3.85, -1.25)]
    _torso_sekolah((-2.55, 2.45, 1.37), .072, .22); [buku((-1.62 + .02 * i, 2.35, 1.37 + .11 * i), (.62, .46, .11), w, .15 - .2 * i) for i, w in enumerate(('#d9483b', '#2f6fd0', '#f0b42e'))]
    # papan tulis, dinding, bangku siswa
    kubus((40, .2, 9), (0, 4.4, 4.5), mat('dinding kelas', '#f2dfb4', .95, benjol=.05, frek=16), 0); kubus((40, .06, 1.5), (0, 4.29, .75), mat('dinding bawah', '#7fb5a5', .8), 0); kubus((40, .09, .1), (0, 4.28, 1.52), mat('lis kelas', '#fbfaf5', .6), .01); kubus((5.6, .08, 2.1), (1.4, 4.26, 2.95), mat('papan tulis', '#2f6f5a', .85, ragam=.25, gelap='#285f4d', frek=2), .01); kb = kayu('bingkai papan', '#c98d52', '#935f33', .8, 'X'); [kubus((5.8, .14, .12), (1.4, 4.24, z), kb, .02) for z in (1.86, 4.04)]; [kubus((.12, .14, 2.3), (x, 4.24, 2.95), kb, .02) for x in (-1.44, 4.24)]; kubus((1.2, .16, .05), (.8, 4.14, 1.94), kb, .01)
    kp = mat('kapur', '#f4f2e8', .9); [kubus((l, .01, .035), (x + l / 2, 4.21, z), kp, 0) for x, z, l in ((-1.0, 3.72, 1.25), (-1.0, 3.50, .95), (2.75, 3.72, 1.1), (2.75, 3.50, 1.3), (2.75, 3.28, .8))]
    kubus((40, 20, .1), (0, 0, -.05), mat('lantai kelas', '#d9cfbf', .35, lapis=.4), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .62); lampu((-4.5, -5.5, 5.5), 620, 3.5, '#fff0d8', (0, .5, 1.4)); lampu((4.5, -5, 4), 260, 4, '#dbe8ff', (.4, 0, 1.4)); lampu((-1.5, .8, 5), 160, 3, '#fff6e6', (-2, 3, 1.5)); kamera((.12, -6.3, 2.2), (.12, 0, 1.74), 46, 4.0, (0, -.2, 1.5)); return dict(terang=.1)
def _torso_sekolah(P, s_, putar=0):
    """Model torso plastik: kulit, paru-paru, jantung, hati, lambung, dan usus di sisi depan. Ginjal tidak ada di gambarnya."""
    from bentuk_organik import torso, lebur
    with Kumpul() as g:
        torso(lengan=False); pr = mat('paru model', '#e98a92', .45, lapis=.4, sss=.2); hj = mat('jantung model', '#c2382f', .4, lapis=.5); ht = mat('hati model', '#8f4334', .4, lapis=.5); lb = mat('lambung model', '#eeb49a', .4, lapis=.5); us = mat('usus model', '#f0a08c', .4, lapis=.5); ub = mat('usus besar model', '#c97f5e', .45, lapis=.4)
        lebur([bola(1.35, (-1.75, -.3, 12.6), None, (.95, .7, 1.35)), bola(1.45, (-1.95, -.3, 11.2), None, (1.0, .7, 1.0))], pr, .12, 6); lebur([bola(1.35, (1.75, -.3, 12.6), None, (.95, .7, 1.35)), bola(1.4, (2.0, -.3, 11.2), None, (.95, .7, 1.0))], pr, .12, 6); lebur([bola(1.0, (.25, -1.0, 11.6), None, (1, .8, 1.1)), bola(.8, (.7, -1.0, 10.8), None, (1, .8, 1))], hj, .1, 6); antara((0, -.6, 15.2), (0, -.6, 13), .32, mat('trakea model', '#f0ead8', .5))
        lebur([bola(1.5, (-1.5, -.6, 9.0), None, (1.2, .75, .72)), bola(1.0, (.4, -.7, 9.2), None, (1.4, .7, .6))], ht, .11, 6); lebur([bola(1.0, (1.8, -.7, 8.5), None, (1, .8, 1.15)), bola(.6, (1.0, -.8, 7.7), None, (1.4, .8, .8))], lb, .1, 6)
        pipa([(-2.3, -.5, 3.3), (-2.4, -.5, 5.2), (-2.3, -.5, 7.0), (0, -.55, 7.1), (2.3, -.5, 7.0), (2.45, -.5, 5.0), (2.0, -.5, 3.2)], .42, ub); pipa([(-1.6, -.7, 6.0), (0, -.8, 6.25), (1.6, -.7, 6.0), (1.7, -.75, 5.4), (0, -.85, 5.35), (-1.6, -.75, 5.2), (-1.6, -.75, 4.55), (0, -.85, 4.55), (1.6, -.75, 4.4), (1.4, -.75, 3.7), (0, -.85, 3.7), (-1.3, -.75, 3.6)], .36, us)
        silinder(4.0, .5, (0, .3, .35), mat('alas model', '#2b2e37', .5, lapis=.4), .1)
    return induk(g.isi, tuple(P), (0, 0, putar), s_)
def n8s_lapangan():
    """Sesudah lama main bola pada sore hari, seorang anak berkeringat minum dari botolnya; temannya masih menggiring bola di depan gawang bambu."""
    A = Boneka(-1.18, -.30, putar=-.34, leher=(-.06, 0, 1.75), angguk=-.40, toleh=-.12); m = A.mulut(.68); d = (A.h(1, 0, .50) - A.h(0, 0, 0)).normalized(); G = m + d * .20; W = A.w
    A.buat(baju=_kain_basah('#2f7fe0', [(*W(.42, 0, 1.72), .30), (*W(.46, 0, 1.30), .21), (*W(.10, -.56, 1.16), .24), (*W(-.46, 0, 1.45), .30)]), celana='#fbfbf8', kulit=SAWO, tungkai='pendek', mulut=None, mata='pejam', alis=.1, tangan=(dict(p=W(.20, -.60, .16), jenis='kepal', telapak=tuple(W(0, 1, 0) - W(0, 0, 0)), jari=tuple(W(.3, .5, -1) - W(0, 0, 0))), dict(p=G, jenis='genggam', r=.10, u=tuple(-d), t=(-.2, -1, .2))), siku=((-.7, -1, .1), (.3, 1, -.3))); _botol_minum(m - d * .01, d, '#38a9e6', .86)
    _tetes(A, [(-.30, .27), (-.10, .36), (-.44, .13), (-.47, -.12), (-.37, -.35), (.12, .33), (-.24, .08)], .038)
    # teman menggiring bola
    x, y = 1.95, 2.9; B = Boneka(x, y, 1.27, putar=pi + .25, leher=(.32, 0, 1.70), toleh=.2, angguk=.22); q = pi + .25; f = Vector((cos(q), sin(q), 0)); O = Vector((x, y, 0))
    B.buat(baju='#e23b3b', celana='#26385f', kulit=COKELAT, tungkai='pendek', mulut='tawa', tangan=(B.w(.75, -.45, 1.05), B.w(-.75, .55, .95)), kaki=(tuple(O - f * .62 + Vector((0, 0, .30))), tuple(O + f * .42 + Vector((0, 0, .02)))), ujung=((f.x, f.y, -.7), None)); bola_kaki(.21, tuple(O + f * .95 + Vector((0, 0, .21))), .6)
    # gawang bambu, pohon, lapangan tanah
    bb = mat('bambu gawang', '#d9b45c', .5, lapis=.3, ragam=.4, gelap='#a07c36', frek=6); [antara((x, 7.6, 0), (x, 7.6, 2.75), .075, bb) for x in (-.2, 4.9)]; antara((-.45, 7.6, 2.72), (5.15, 7.6, 2.72), .075, bb); _banyak_pipa([[(-.2 + 5.1 * i / 17, 7.7, 2.7), (-.2 + 5.1 * i / 17, 8.3, 1.4), (-.2 + 5.1 * i / 17, 8.8, .02)] for i in range(18)] + [[(-.2, 7.7 + 1.1 * j / 9, 2.7 * (1 - j / 9) + .02), (2.3, 7.75 + 1.1 * j / 9, 2.66 * (1 - j / 9) + .02), (4.9, 7.7 + 1.1 * j / 9, 2.7 * (1 - j / 9) + .02)] for j in range(10)], .012, mat('jaring', '#f7f4ea', .8))
    kubus((160, 160, .2), (0, 70, -.1), mat('tanah lapang', '#cfa36c', .95, benjol=.5, frek=5, jarak=.04, ragam=.45, gelap='#b0834f', frek2=1.2), 0); rumput(-16, 16, 9.5, 14, 5200, mat('helai kering', '#8fae4c', .8, ragam=.5, gelap='#6c8a38'), (.12, .32), 0, .02); kubus((160, 80, .1), (0, 51, .0), mat('rumput jauh', '#8fb257', .95, ragam=.4, gelap='#728f45', frek=1), 0); [kubus((40, .10, .012), (0, y_, .004), mat('kapur lapangan', '#f4efe2', .9), 0) for y_ in (7.35,)]
    _pohon_jalan(((-6.5, 14, 2.4), (-2.6, 17, 2.2), (2.6, 18, 2.3), (7.6, 15, 2.5), (12, 18, 2.4), (-12, 17, 2.4))); langit([(-1, '#b08e63'), (0, '#ffdca8'), (.3, '#f3cfa0'), (1, '#7fa6d0')], .72, ([(-1, '#ffd79a'), (0, '#ffdc9f'), (.10, '#ffd2a0'), (.35, '#b9c9d8'), (1, '#7fb0de')], 1.1)); matahari((.78, .42, -.42), 3.6, '#ffd08a', 1.5); lampu((-3.5, -5, 3.2), 230, 3, '#ffeed8', (-1, 0, 1.6)); lampu((3.5, -4.5, 3), 90, 3, '#dfe8ff', (-.5, 0, 1.6)); kamera((-.05, -6.1, 1.95), (.16, 0, 1.86), 43, 4.5, (-1, -.5, 2)); return dict(terang=.15)
def n8s_kipas():
    """Sesudah main bulu tangkis: anak yang berkeringat duduk di depan kipas angin; kuncir dan handuknya terbang ke belakang."""
    A = Boneka(-.78, .02, .215, putar=.12, leher=(-.16, 0, 1.73), angguk=-.12, toleh=-.30); W = A.w; D = lambda *v: tuple(W(*v) - W(0, 0, 0))
    A.buat(baju=_kain_basah('#f0912a', [(*W(.40, 0, 1.70), .26), (*W(.08, -.56, 1.14), .20), (*W(-.46, 0, 1.45), .30)], gelap=.34), celana='#3a4a86', kulit=KUNING, rambut='#2a1d18', gaya='kuncir angin', mulut='senyum', mata='tutup', tungkai='pendek', sepatu='#fbfbf8', masuk=((.06, .475, .545), (.02, .492, .562), (.05, .497, .566), (.16, .485, .55), (.32, .47, .51), (.50, .455, .47), (.62, .43, .43)), tangan=(dict(p=W(.86, -.36, 1.17), jenis='santai', telapak=D(-.2, 0, -1), jari=D(1, .1, -.45)), dict(p=W(1.0, .34, 1.02), jenis='santai', telapak=D(-.2, 0, -1), jari=D(1, -.1, -.45))), siku=(D(-.1, -1, -.7), D(-.1, 1, -.7)), kaki=[(W(*k).x, W(*k).y, 0) for k in ((1.42, -.34, 0), (1.74, .28, 0))], lutut=(D(.4, -.15, 1), D(.4, .1, 1)))
    _handuk_angin(A); _tetes(A, [(-.27, .27), (-.41, .15), (-.47, -.10), (-.37, -.33), (.02, .33)])
    _kipas_angin(1.62, .72, 0, 1.52, pi + .34, '#2f8fd6', .06, .60)
    _raket((-.62, -.84, .035), (0, 0, pi - .08), '#2f6fd0', 1.05); _raket((-.50, -.60, .035), (0, 0, pi - .36), '#e23b3b', 1.05); _kok((.72, -.76, .055), (0, 1.25, .5), 1.05); _kok((1.14, -.50, .055), (.4, 1.32, 2.5), 1.05)
    # aula: lantai lapangan, garis, net, dinding berjendela
    kubus((40, 24, .2), (0, 5, -.1), mat('lantai aula', '#3f9a6e', .35, lapis=.35, benjol=.04, frek=6), 0); g = mat('garis lapangan', '#f7f7f2', .6); [kubus((40, .09, .006), (0, y, .002), g, 0) for y in (1.75, 8.6)]; kubus((.09, 6.9, .006), (-2.9, 5.2, .002), g, 0); kubus((.09, 6.9, .006), (3.6, 5.2, .002), g, 0)
    tb = mat('tiang net', '#e23b3b', .35, lapis=.5); [antara((x, 4.4, 0), (x, 4.4, 2.72), .05, tb) for x in (-5.6, 5.6)]; kubus((11.2, .035, .13), (0, 4.4, 2.66), mat('pita net', '#fbfbf8', .7), .005); _banyak_pipa([[(-5.6 + 11.2 * i / 84, 4.4, 1.72), (-5.6 + 11.2 * i / 84, 4.4, 2.6)] for i in range(85)] + [[(-5.6, 4.4, 1.72 + .125 * j), (5.6, 4.4, 1.72 + .125 * j)] for j in range(8)], .009, mat('jaring net', '#22303c', .8), sisi=2)
    kubus((40, .2, 10), (0, 10.4, 5), mat('dinding aula', '#f4e3bd', .95, benjol=.04, frek=12), 0); kubus((40, .08, 1.5), (0, 10.28, .75), mat('dinding bawah aula', '#f0a45c', .8), 0); [(kubus((1.9, .1, 1.5), (x, 10.26, 4.35), pijar('jendela aula', '#cfeafd', 1.35), .02), kubus((2.06, .12, .1), (x, 10.24, 3.6), g, .01), kubus((.07, .14, 1.5), (x, 10.22, 4.35), g, .01)) for x in (-6.6, -4.2, -1.8, .6, 3.0, 5.4, 7.8)]
    kb = kayu('bangku aula', '#c98d52', '#935f33', .8, 'X', .45, .3); kubus((3.0, .5, .09), (-5.4, 9.6, .72), kb, .02); [kubus((.1, .44, .68), (x, 9.6, .34), kb, .02) for x in (-6.7, -4.1)]; tas_ = kubus((.9, .4, .6), (-5.0, 9.55, 1.07), mat('tas raket', '#7c4fd0', .6), .12, seg=5)
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .62); lampu((-3.8, -5, 5), 520, 3, '#fff0d8', (0, 0, .8)); lampu((4.2, -4.5, 3.6), 220, 3.5, '#dbe8ff', (0, 0, .8)); lampu((0, 5, 7), 420, 5, '#fff8ea', (0, 6, 0)); kamera((-.06, -6.25, 1.78), (-.02, .1, 1.06), 43, 5, (0, 0, 1)); return dict(terang=.15)
def n8s_dialisis():
    """Ruang cuci darah: kursi rebah kosong, mesin dengan tabung saringan, dan dua selang bening di antaranya."""
    _kursi_rebah(-1.55, .55, -.32); _, T = _mesin_dialisis(1.30, .85, -.22); s_ = mat('selang bening', '#e4f4fb', .05, lapis=1, alfa=.36); K = Matrix.Translation((-1.55, .55, 0)) @ Matrix.Rotation(-.32, 4, 'Z'); P = lambda *p: K @ Vector(p)
    # selang dari lengan kursi ke pompa, dan dari bawah tabung saringan kembali ke lengan kursi
    a, b = P(.30, -.60, 1.33), P(.05, -.66, 1.33); at, bw, pm = T(-.78, -.12, 2.50), T(-.78, -.12, .94), T(-.24, -.50, 1.60)
    pipa([tuple(a), tuple(a + Vector((.35, -.18, .10))), (-.35, -.35, .92), (.10, -.30, .80), (.45, .05, 1.10), tuple(pm + Vector((-.32, -.10, -.22))), tuple(pm + Vector((-.21, -.02, -.02)))], .032, s_); pipa([tuple(pm + Vector((.0, -.04, .21))), tuple(pm + Vector((-.05, -.10, .60))), tuple(at + Vector((.18, -.05, .32))), tuple(at + Vector((.0, .0, .28))), tuple(at)], .032, s_); pipa([tuple(bw), tuple(bw + Vector((0, 0, -.22))), tuple(bw + Vector((-.22, -.25, -.42))), (-.15, -.55, .42), (-.75, -.55, .62), tuple(b + Vector((.15, -.42, -.10))), tuple(b + Vector((.02, -.06, .02)))], .032, s_)
    for c in (a, b): kubus((.13, .16, .05), tuple(c), mat('plester', '#f7e2c4', .8), .02, (0, 0, -.32))
    # meja kecil, bantal, selimut, tanaman
    kubus((.62, .5, .05), (-3.05, 1.2, 1.05), mat('meja samping', '#f4f6f6', .4, lapis=.3), .02); antara((-3.05, 1.2, 0), (-3.05, 1.2, 1.05), .04, mat('krom', '#cfd6de', .2, logam=1)); silinder(.27, .05, (-3.05, 1.2, 0), mat('krom', '#cfd6de', .2, logam=1), .02); _gelas((-2.92, 1.10, 1.075), .085, .24, .15, kaca('air minum', '#dff1fa', 0, 1.33)); buku((-3.17, 1.24, 1.075), (.26, .34, .07), '#f0a63a', .3)
    m_ = Matrix.Translation((-1.55, .55, 0)) @ Matrix.Rotation(-.32, 4, 'Z'); sl = mat('selimut', '#f6c65b', .95, benjol=.4, frek=30, jarak=.01); [kubus((.62, .84, .055), tuple(m_ @ Vector((.22, 0, 1.01 + .055 * i))), sl, .025, (0, .05, -.32)) for i in range(3)]
    silinder(.24, .42, (3.10, 1.9, 0), mat('pot putih', '#f7f7f2', .35, lapis=.5), .06); r = _acak(6); h = mat('daun ruang', '#3f9a55', .5, ragam=.4, gelap='#2f7a42')
    for i in range(16): t = 2 * pi * i / 16 + r.uniform(-.2, .2); q = r.uniform(.30, .62); z = r.uniform(1.15, 1.9); pipa([(3.10, 1.9, .4), (3.10 + .35 * q * cos(t), 1.9 + .3 * q * sin(t), .4 + (z - .4) * .55), (3.10 + .8 * q * cos(t), 1.9 + .6 * q * sin(t), z), (3.10 + 1.35 * q * cos(t), 1.9 + .9 * q * sin(t), z - .12)], .055, h, ujung=lambda q_: .22 + 1.7 * sin(pi * min(1, max(0, q_ * 1.35 - .33))) ** .8, sisi=3)
    # ruangan
    d = mat('dinding ruang rawat', '#8fc6cf', .95, benjol=.04, frek=14); _dinding_lubang(3.0, -2.35, .15, 1.55, 3.95, d, X=(-10, 10), Z=6); pt = mat('kusen putih', '#fbfaf5', .45, lapis=.3); _kusen(3.0, -2.35, .15, 1.55, 3.95, pt); gm = _gorden(-3.0, -2.2, .9, 4.15, 2.80, '#fbf3df', 6); _gorden(.05, .85, .9, 4.15, 2.80, '#fbf3df', 6, gm); antara((-3.3, 2.78, 4.18), (1.15, 2.78, 4.18), .03, mat('krom', '#cfd6de', .2, logam=1)); kubus((40, .06, .2), (0, 2.97, .10), pt, .01)
    kubus((40, 14, .2), (0, -2, -.1), mat('lantai rawat', '#e6e3da', .22, lapis=.6), 0); nt = mat('nat', '#cfcabd', .8); [kubus((.016, 14, .004), (-12 + 1.5 * i, -2, .0), nt, 0) for i in range(17)]; [kubus((40, .016, .004), (0, -6 + 1.5 * i, .0), nt, 0) for i in range(7)]
    _padang(z=-.4); [pohon(x, y, -.3, q, '#a6d67a') for x, y, q in ((-4.5, 14, 1.25), (-.7, 15, 1.35), (-2.9, 20, 1.2))]; sm = mat('semak', '#8fcf6a', .9, benjol=.9, frek=5, jarak=.12, ragam=.6, frek2=2); [bola(.8, (-6 + 1.25 * i, 9.5, .0), sm, (1.1, .8, .85), 28, goyang=.2) for i in range(8)]; _cerah((.38, -.75, -.60), 3.0); lampu((-1.2, 4.5, 6), 900, 6, '#fff6e0', (-1.4, 12, 2.5)); lampu((-3.6, -5, 5), 560, 3.5, '#fff4e4', (0, .5, 1.1)); lampu((4.5, -4.5, 4), 260, 4, '#e2ecff', (0, .5, 1.1)); kamera((.10, -7.1, 2.5), (-.02, .4, 1.60), 41); return dict(terang=.15)
def _bangsal(jendela, y=3.2, atas='#e8dfc6', bawah='#8fb0a2', lantai='#c9a27a', Z=6.5):
    """Dinding dua warna dengan jendela tinggi; jendela: [(x0, x1, z0, z1)]."""
    d, w, k = mat('dinding bangsal', atas, .95, benjol=.05, frek=12), mat('dinding bawah bangsal', bawah, .85), mat('kusen bangsal', '#f7f4ea', .5, lapis=.2); X = [-14]
    for x0, x1, z0, z1 in jendela: kubus((x0 - X[-1], .2, Z), ((x0 + X[-1]) / 2, y + .1, Z / 2), d, 0); kubus((x1 - x0, .2, z0), ((x0 + x1) / 2, y + .1, z0 / 2), d, 0); kubus((x1 - x0, .2, Z - z1), ((x0 + x1) / 2, y + .1, (Z + z1) / 2), d, 0); X.append(x1)
    kubus((14 - X[-1], .2, Z), ((14 + X[-1]) / 2, y + .1, Z / 2), d, 0); kubus((28, .06, 1.42), (0, y - .02, .71), w, 0); kubus((28, .10, .09), (0, y - .04, 1.45), k, .01); kubus((28, .10, .20), (0, y - .05, .10), kayu('plin tua', '#7a5234', '#4d311d', .8, 'X'), .01); kubus((28, 16, .2), (0, y - 8, -.1), kayu('lantai papan', lantai, campur(lantai, '#000000', .3), .4, 'X', .45, .25), 0); al = mat('sela papan', '#5a3c26', .9); [kubus((28, .014, .004), (0, y - .5 * i, .001), al, 0) for i in range(1, 26)]; return k
def n8s_kolff1():
    """Groningen, 1938: di bangsal tua, seorang dokter muda berdiri menunduk di samping tempat tidur yang kini kosong."""
    k = _bangsal([(-3.35, -1.95, 1.75, 4.7), (-.55, .85, 1.75, 4.7), (2.25, 3.65, 1.75, 4.7)])
    for x0, x1 in ((-3.35, -1.95), (-.55, .85), (2.25, 3.65)): _kusen(3.2, x0, x1, 1.75, 4.7, k, 2, .09, False); [kubus((x1 - x0, .07, .05), ((x0 + x1) / 2, 3.3, z), k, .008) for z in (2.72, 3.70)]
    _ranjang(-.62, .35); A = Boneka(1.72, .62, putar=pi + .42, k=.60, leher=(.12, 0, 1.73), angguk=.46, toleh=.10); W = A.w; D = lambda *v: tuple(W(*v) - W(0, 0, 0)); A.buat(**DOKTER, gaya='pendek', mulut='sedih', mata='pejam', alis=.55, tangan=(dict(p=W(.70, -.10, .34), jenis='santai', telapak=D(-1, .3, 0), jari=D(.05, 1, -.45)), dict(p=W(.80, .10, .30), jenis='santai', telapak=D(-1, -.3, 0), jari=D(.05, -1, -.45))), siku=(D(-.5, -1, -.3), D(-.5, 1, -.3))); _jas(A)
    # deret ranjang di belakang, meja kecil, kursi
    _ranjang(-3.9, 2.0, 0, .85, True, '#8aa6a0'); _ranjang(4.3, 2.05, 0, .85, True, '#8aa6a0'); m = kayu('meja kecil', '#a8703f', '#6b4123', .8, 'X', .5, .25); kubus((.72, .62, .07), (-2.84, -.05, 1.18), m, .02); kubus((.62, .52, .72), (-2.84, -.05, .80), m, .03); kubus((.5, .02, .24), (-2.84, -.32, .98), kayu('laci', '#c08a55', '#835630', .8, 'X'), .015); bola(.03, (-2.84, -.34, .98), mat('knop laci', '#d0a044', .3, logam=1), seg=16); [antara((-2.84 + a, -.05 + b, 0), (-2.84 + a, -.05 + b, .5), .035, m) for a in (-.27, .27) for b in (-.22, .22)]
    _gelas((-2.98, -.12, 1.215), .10, .28, .10, kaca('air minum', '#dff1fa', 0, 1.33)); buku((-2.68, -.02, 1.215), (.30, .40, .08), '#5f7a8f', .3)
    _padang('#a9c295', '#8aa876', -.5); [pohon(x, y, -.4, q, '#b3cc98') for x, y, q in ((-6.2, 15, 1.5), (-.6, 17, 1.6), (6.4, 15, 1.5), (2.6, 21, 1.6))]; lampu((0, 4.5, 6), 700, 6, '#f6f4ea', (0, 14, 2.5)); langit([(-1, '#b9bfb2'), (0, '#f2f3ee'), (.3, '#d9e6ec'), (1, '#b3cfe0')], .85); matahari((.30, -.78, -.60), 2.6, '#fff1d6', 2); lampu((-3.8, -5, 5), 430, 3.5, '#fff1dc', (0, .3, 1.2)); lampu((4.6, -4.6, 4.4), 230, 4, '#dfe9f5', (.6, .2, 1.4)); kamera((.02, -7.3, 2.75), (-.14, .2, 1.72), 40.5); return dict(terang=.12)
def n8s_kolff2():
    """Kampen, 1943: malam hari di ruang belakang rumah sakit, dokter itu menguji tromol kayu berlilit selofan yang dirakit dari barang seadanya."""
    kubus((28, .2, 7), (0, 2.9, 3.5), mat('dinding gudang', '#4f83a0', .95, benjol=.05, frek=10), 0); kubus((28, 16, .2), (0, -5, -.1), kayu('lantai gudang', '#b98a5e', '#7a5434', .4, 'X', .45, .25), 0); al = mat('sela papan', '#4a301f', .9); [kubus((28, .014, .004), (0, 2.9 - .55 * i, .001), al, 0) for i in range(1, 24)]; kubus((28, .10, .20), (0, 2.76, .10), kayu('plin tua', '#7a5234', '#4d311d', .8, 'X'), .01)
    _tromol(-.50, .55, 0, .08, 1.0); A = Boneka(1.98, .98, putar=pi + .34, k=.60, leher=(.22, 0, 1.72), angguk=.22, toleh=.04); W = A.w; D = lambda *v: tuple(W(*v) - W(0, 0, 0)); q = Matrix.Translation((-.50, .55, 0)) @ Matrix.Rotation(.08, 4, 'Z'); Q = lambda *v: tuple(q @ Vector(v))
    A.buat(**DOKTER, gaya='pendek', mulut='senyum', alis=0, tangan=(dict(p=Q(1.80, .16, 1.99), jenis='santai', telapak=(0, -.2, -1), jari=D(1, .1, -.25)), dict(p=Q(1.86, -.30, 1.84), jenis='santai', telapak=(-.2, .8, -.6), jari=D(1, -.1, -.3))), siku=(D(-.3, -1, -.6), D(-.3, 1, -.7))); _jas(A, stetoskop=False)
    # meja kerja: lampu, kaleng bekas, gulungan selofan
    k = kayu('meja kerja tua', '#b07a48', '#6f4627', .7, 'X', .5, .2); kubus((2.6, 1.0, .10), (-3.52, 1.80, 1.32), k, .02); [kubus((.12, .12, 1.28), (x, y, .64), k, .02) for x in (-4.7, -2.36) for y in (1.40, 2.20)]
    for x, y, z, w, b in ((-2.40, 1.62, 1.37, '#e0a02e', True), (-2.74, 1.56, 1.37, '#d9483b', True), (-2.58, 1.94, 1.37, '#3f9a5a', False), (-2.58, 1.90, 1.79, '#e0a02e', True)): _kaleng(x, y, z, .155, .42, w, b)
    from adegan_tatasurya7 import _lampu_meja
    with Kumpul() as l: _lampu_meja((0, 0, 0), '#d9483b')
    induk(l.isi, (-3.28, 1.98, 1.37), (0, 0, 2.5), .86); sf = mat('gulungan selofan', '#f3f1e2', .1, lapis=1, alfa=.7); [pipa([(-3.22 + (.19 + .012 * i) * cos(a), 1.50 + (.19 + .012 * i) * sin(a), 1.41 + .030 * i) for a in [2 * pi * j / 20 for j in range(20)]], .026, sf, siklik=True) for i in range(5)]
    # rancangannya di dinding
    kt = mat('kertas rancangan', '#fbf3dc', .8); tn = mat('tinta', '#2f4f86', .7); kubus((1.24, .02, .92), (-1.42, 2.78, 3.16), kt, .005, (0, .04, 0)); G = lambda x, z: (-1.42 + x, 2.762, 3.16 + z - .04 * x); _banyak_pipa([[G(-.50, .20), G(.04, .20)], [G(-.50, -.10), G(.04, -.10)], [G(-.50, .20), G(-.50, -.10)], [G(.04, .20), G(.04, -.10)], *[[G(-.46 + .085 * i, .20), G(-.42 + .085 * i, -.10)] for i in range(6)], [G(-.57, .05), G(.11, .05)], [G(-.55, .0), G(-.52, -.22), G(.06, -.22), G(.09, .0)], [G(-.48, -.34), G(-.02, -.34)], [G(.20, -.34), G(.48, -.34)], *[[G(.35, .05), G(.35 + .15 * cos(a), .05 + .15 * sin(a))] for a in [pi * i / 4 for i in range(8)]], [G(.35 + .205 * cos(a), .05 + .205 * sin(a)) for a in [pi + pi * i / 12 for i in range(13)]]], .009, tn, sisi=2); _banyak_pipa([[G(.35 + .15 * cos(a), .05 + .15 * sin(a)) for a in [2 * pi * i / 20 for i in range(20)]]], .009, tn, True, 2); [bola(.03, G(a, .40), mat('paku payung', '#d9483b', .4), seg=16) for a in (-.56, .56)]
    # bagian mesin cuci bekas: bak berkaki dengan pemeras rol
    wb = mat('mesin cuci tua', '#e6eeea', .3, lapis=.6); lg = mat('logam tua', '#9aa3ae', .35, logam=1); cx, cy = 3.30, 1.95; bubut([(0, .55), (.44, .55), (.50, .60), (.54, 1.24), (.57, 1.26), (.57, 1.30), (.51, 1.30), (.48, .66), (0, .62)], wb, (cx, cy, 0), seg=64); [antara((cx + .38 * cos(a), cy + .38 * sin(a), .60), (cx + .47 * cos(a), cy + .47 * sin(a), 0), .045, lg) for a in (.8, 2.4, 3.95, 5.5)]; bubut([(.545, .98), (.562, .98), (.562, 1.06), (.545, 1.06)], mat('strip mesin tua', '#2f6fb8', .4), (cx, cy, 0), seg=64)
    [kubus((.09, .13, .90), (cx + d, cy, 1.72), lg, .02) for d in (-.38, .38)]; [silinder(.09, .67, (cx - .335, cy, z), mat('rol pemeras', '#f1e8d2', .6), .02, (0, pi / 2, 0), 40) for z in (1.62, 1.82)]; kubus((.88, .15, .10), (cx, cy, 2.18), lg, .02); antara((cx + .40, cy, 1.82), (cx + .56, cy, 1.82), .03, lg); antara((cx + .56, cy, 1.82), (cx + .56, cy - .20, 1.56), .03, lg); antara((cx + .56, cy - .20, 1.56), (cx + .74, cy - .20, 1.56), .04, kayu('engkol', '#a8703f', '#6b4123'))
    # di lantai: kotak perkakas, kaleng, kunci pas
    kubus((.86, .44, .34), (-1.92, -.72, .17), mat('kotak perkakas', '#d9483b', .45, lapis=.3), .04); kubus((.90, .48, .05), (-1.92, -.72, .33), mat('tepi kotak', '#a83428', .45, lapis=.3), .02); pipa([(-2.18, -.72, .34), (-2.14, -.72, .54), (-1.70, -.72, .54), (-1.66, -.72, .34)], .03, lg); _kaleng(-1.02, -.70, 0, .155, .42, '#3f9a5a')
    with Kumpul() as g: antara((-.42, 0, 0), (.30, 0, 0), .035, lg); bubut([(.05, -.03), (.14, -.03), (.14, .03), (.05, .03), (.05, -.03)], lg, (.38, 0, 0), a0=.5, a1=2 * pi - .5)
    induk(g.isi, (.30, -.80, .035), (0, 0, .22), 1.1)
    # jendela bertirai rapat
    kd = mat('kusen gudang', '#efe8d6', .55); kubus((2.36, .10, 2.0), (1.10, 2.78, 2.90), kd, .02); kubus((2.60, .24, .10), (1.10, 2.70, 1.88), kd, .02); antara((-.42, 2.52, 3.96), (2.62, 2.52, 3.96), .045, kayu('rel tirai', '#8a5a38', '#5d3a22')); [bola(.075, (x, 2.52, 3.96), mat('ujung rel', '#d0a044', .3, logam=1), seg=24) for x in (-.44, 2.64)]; t_ = _gorden(-.22, 1.12, 1.96, 3.92, 2.54, '#d8784a', 6); _gorden(1.08, 2.42, 1.96, 3.92, 2.54, '#d8784a', 6, t_)
    langit([(-1, '#343c50'), (0, '#7486b0'), (1, '#9db0dc')], .40); lampu((-3.6, -4.4, 4.6), 470, 2.0, '#ffdba6', (-.5, .5, 1.4)); lampu((4.4, -4.6, 4.8), 250, 3.5, '#a9beff', (1, .3, 1.4)); titik((-2.85, 1.70, 2.70), 170, '#ffc067', .14); lampu((2.4, -2.4, 5.4), 150, 2, '#ffe2b8', (1.7, .8, 2.4)); kamera((.05, -7.6, 2.95), (.0, .3, 1.68), 42); return dict(terang=.25)
def n8s_kolff3():
    """Kampen, 1945: pagi hari, mesin yang sama di samping tempat tidur; seorang pasien sudah duduk dan menoleh ke dokternya. Wajah pasien tidak terlihat."""
    k = _bangsal([(-1.55, .95, 1.70, 4.45)], 3.2, '#f0e2bd', '#8dbdae', '#cfa67a')
    for q, x in ((-1, -1.55), (1, .95)):   # dua daun jendela terbuka ke dalam
        with Kumpul() as g: [kubus((.09, .07, 2.7), (a, 0, 0), k, .01) for a in (.045, 1.18)]; [kubus((1.2, .07, .09), (.61, 0, z), k, .01) for z in (-1.31, -.45, .45, 1.31)]; tanpa_bayang(kubus((1.1, .012, 2.6), (.61, 0, 0), kaca('kaca jendela', '#f4fbff', 0, 1.06), 0))
        induk(g.isi, (x, 3.12, 3.075), (0, 0, -1.95 if q > 0 else -1.19))
    _kusen(3.2, -1.55, .95, 1.70, 4.45, k, 1, .10, False)
    _ranjang(-1.12, .30, 0, .96, False); sl = mat('selimut pasien', '#5f93cf', .95, benjol=.5, frek=20, jarak=.012)
    A = Boneka(-1.60, .28, 1.27, putar=.05, k=.54, leher=(-.05, 0, 1.75), toleh=1.30, angguk=-.16); W = A.w; A.buat(baju='#ea7f9c', lengan='panjang', celana='#ea7f9c', kulit='#ecbf9c', rambut='#d3d6da', gaya='sanggul', mulut='senyum', alis=0, sepatu=None, kerah='#fbf3ee', tangan=(dict(p=W(.86, -.24, .56), jenis='santai', telapak=(0, 0, -1), jari=(1, .5, -.1)), dict(p=W(.90, .22, .56), jenis='santai', telapak=(0, 0, -1), jari=(1, -.5, -.1))), siku=((-.2, -1, -.4), (-.2, 1, -.4)), kaki=((-.385, .16, .98), (-.385, .44, .98)), lutut=((0, 0, 1), (0, 0, 1)), ujung=((.3, 0, 1), (.3, 0, 1)))
    def H(x, y): u = max(0, min(1, (.10 - x) / .46)); d = abs(y - .30) / .72; return (.475 - .035 * sin(pi * max(0, min(1, (x + 1.5) / 1.1)))) * u * u * (3 - 2 * u) * max(0, 1 - d ** 2.6) ** .8
    lembar(lambda i, j: (-1.62 + 2.14 * i, -.44 + 1.46 * j, 1.035 + H(-1.62 + 2.14 * i, -.44 + 1.46 * j) + .010 * sin(17 * i + 9 * j)), 90, 60, sl, tebal=.03); kubus((2.14, .035, .46), (-.55, -.445, .84), sl, .012)
    D = Boneka(-.22, 1.52, putar=-pi + .50, k=.60, leher=(.10, 0, 1.75), toleh=.02, angguk=.16); W = D.w; V = lambda *v: tuple(W(*v) - W(0, 0, 0)); D.buat(**DOKTER, gaya='pendek', mulut='senyum', alis=0, tangan=(dict(p=W(.62, -.62, .62), jenis='santai'), dict(p=W(.98, .40, .92), jenis='datar', telapak=V(-.25, -.2, 1), jari=V(1, .1, .1))), siku=(V(-.4, -1, -.4), V(-.4, 1, -.7))); _jas(D)
    _tromol(2.40, .55, 0, -.10, .82)
    # meja dan vas bunga di sisi jauh, di antara kepala ranjang dan pasien
    X_, Y_, Z_ = -2.72, 1.75, 1.30; m = kayu('meja kecil', '#a8703f', '#6b4123', .8, 'X', .5, .25); kubus((.86, .66, .07), (X_, Y_, Z_), m, .02); [antara((X_ + a, Y_ + b, 0), (X_ + a * .85, Y_ + b * .85, Z_ - .02), .04, m) for a in (-.34, .34) for b in (-.25, .25)]
    bubut([(0, 0), (.11, 0), (.15, .06), (.155, .16), (.09, .30), (.075, .38), (.10, .43), (.08, .43), (.06, .38), (0, .30)], mat('vas', '#3f8fc4', .2, lapis=.8), (X_, Y_, Z_ + .035)); r = _acak(4); tk = mat('tangkai', '#4f9a4a', .6)
    for i, w in enumerate(('#f2553f', '#f6c53a', '#fbfaf5', '#e8557a', '#f6c53a', '#f2553f', '#fbfaf5')):
        a = 2 * pi * i / 7; p = Vector((X_ + .24 * cos(a) * (.55 + .45 * (i % 2)), Y_ + .20 * sin(a), Z_ + .75 + .14 * r.random())); pipa([(X_, Y_, Z_ + .3), (X_ + .4 * (p.x - X_), Y_ + .4 * (p.y - Y_), Z_ + .58), tuple(p), tuple(p + Vector((0, 0, .01)))], .013, tk); mw = mat('kelopak' + w, w, .6, sss=.15); [bola(.062, tuple(p + Vector((.075 * cos(b), -.03 + .02 * sin(b), .075 * sin(b)))), mw, (1, .55, 1), 16) for b in [2 * pi * j / 6 for j in range(6)]]; bola(.045, tuple(p + Vector((0, -.055, 0))), mat('putik', '#e09a1e' if w != '#f6c53a' else '#8a5a24', .7), seg=16)
    # lukisan kincir angin di dinding kanan
    with Kumpul() as l:
        kubus((1.62, .07, 1.22), (0, .02, 0), kayu('pigura', '#b98450', '#7a5230', .8, 'X'), .03); kubus((1.40, .03, 1.00), (0, -.02, 0), mat('langit lukisan', '#a9d8ee', .8), 0); kubus((1.40, .02, .34), (0, -.030, -.33), mat('padang lukisan', '#86bf62', .8), 0); [kubus((1.40, .02, .045), (0, -.036, -.27 - .075 * i), mat('tulip%d' % i, w, .8), 0) for i, w in enumerate(('#e8557a', '#f6c53a', '#e2503f'))]
        bubut([(.135, 0), (.075, .44), (0, .44)], mat('kincir', '#f4ead2', .8), (.18, -.03, -.20), seg=32).scale = (1, .25, 1); bubut([(.095, 0), (.0, .13)], mat('atap kincir', '#8a4a34', .8), (.18, -.03, .24), seg=32).scale = (1, .25, 1); bl = mat('baling kincir', '#7a5230', .7); [antara((.18, -.075, .22), (.18 + .34 * cos(a), -.075, .22 + .34 * sin(a)), .013, bl) for a in [.5 + pi / 2 * i for i in range(4)]]; [kubus((.25, .008, .065), (.18 + .20 * cos(a) - .036 * sin(a), -.072, .22 + .20 * sin(a) + .036 * cos(a)), mat('layar kincir', '#fbfaf5', .8), 0, (0, -a, 0)) for a in [.5 + pi / 2 * i for i in range(4)]]
    induk(l.isi, (2.95, 3.12, 3.35), (0, 0, 0), .95)
    _padang('#8fc868', '#74ab52', -.5); [pohon(x, y, -.4, q, '#a6d67a') for x, y, q in ((-3.2, 15, 1.35), (1.9, 17, 1.5), (-.6, 22, 1.4))]; sm = mat('semak', '#8fcf6a', .9, benjol=.9, frek=5, jarak=.12, ragam=.6, frek2=2); [bola(.8, (-6 + 1.25 * i, 10, .1), sm, (1.1, .8, .85), 28, goyang=.2) for i in range(10)]
    _cerah((.42, -.74, -.52), 3.6); lampu((-1, 5.5, 6), 700, 5, '#fff3d6', (-.5, 13, 2)); lampu((-3.8, -5, 5), 520, 3.5, '#fff0d4', (0, .3, 1.2)); lampu((4.6, -4.6, 4.4), 260, 4, '#e6eefb', (.6, .2, 1.4)); kamera((.42, -7.95, 2.95), (.46, .3, 1.72), 41); return dict(terang=.2)

# ==================== benda untuk alat dan diagram (latar tembus) ====================
# Organ dibangun dari medan jarak (negatif di dalam benda), lalu kulitnya diambil. Warnanya dari gambar yang diproyeksikan (_bergambar) atau dari letak titiknya (_mw).
def _hm(a, b, k):
    """Gabungan mulus dua medan; k = lebar sambungannya."""
    if not k: return np.minimum(a, b)
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25
def _hx(a, b, k=0): return -_hm(-a, -b, k)
def _lin(c): c = np.asarray(c, 'f4'); return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def _ramp(t, D):
    """Warna (sRGB 0..1) dari daftar [(t, warna)]; t larik."""
    X = [d[0] for d in D]; C = np.array([_rgb(d[1]) for d in D]); return np.stack([np.interp(t, X, C[:, i]) for i in range(3)], -1)
class Medan:
    """Medan jarak di dalam kotak a..b bervoksel v. Setiap bentuk hanya dihitung di sekitar dirinya. k = lebar sambungan mulus. jenis: 'tambah', 'kurang', atau 'iris'."""
    def __init__(s, a, b, v=.1):
        s.v = v; s.a = tuple(a); s.S = [p + v * np.arange(int((q - p) / v) + 2, dtype='f4') for p, q in zip(a, b)]; s.D = np.full([len(t) for t in s.S], 9., 'f4')
    def kotak(s, lo, hi):
        I = [slice(min(max(0, int((p - o) / s.v)), len(t) - 1), max(1, min(len(t), int((q - o) / s.v) + 2))) for p, q, o, t in zip(lo, hi, s.a, s.S)]; x, y, z = [t[i] for t, i in zip(s.S, I)]; return tuple(I), x[:, None, None], y[None, :, None], z[None, None, :]
    def pakai(s, f, k=0, jenis='tambah', lo=None, hi=None):
        I, x, y, z = s.kotak(lo or s.a, hi or [t[-1] for t in s.S]); d = f(x, y, z); s.D[I] = _hm(s.D[I], d, k) if jenis == 'tambah' else _hx(s.D[I], -d if jenis == 'kurang' else d, k); return s
    def elips(s, p, u, k=0, jenis='tambah', rot=None):
        """Bola lonjong; u = (rx, ry, rz) atau satu angka. rot = Matrix 3 x 3 dari sumbu benda ke dunia."""
        u = (u,) * 3 if isinstance(u, (int, float)) else u; m = max(u) + k + 2 * s.v; R = np.array(rot) if rot is not None else None
        def f(x, y, z):
            q = [x - p[0], y - p[1], z - p[2]]
            if R is not None: q = [sum(R[j][i] * q[j] for j in range(3)) for i in range(3)]
            if max(u) - min(u) < 1e-6: return np.sqrt(q[0] ** 2 + q[1] ** 2 + q[2] ** 2) - u[0]
            a = np.sqrt(sum((c / r) ** 2 for c, r in zip(q, u))); b = np.sqrt(sum((c / r ** 2) ** 2 for c, r in zip(q, u))); return a * (a - 1) / np.maximum(b, 1e-6)
        return s.pakai(f, k, jenis, [c - m for c in p], [c + m for c in p])
    def tabung(s, P, r, k=0, jenis='tambah', pipih=1):
        """Selang lewat titik-titik P; r satu angka atau daftar sepanjang P. pipih: tebal arah y dibanding lebarnya."""
        P = [tuple(map(float, p)) for p in P]; R = [r] * len(P) if isinstance(r, (int, float)) else list(r); m = max(R) + k + 3 * s.v; lo, hi = [[g(p[i] for p in P) + e * m for i in range(3)] for g, e in ((min, -1), (max, 1))]; I, x, y, z = s.kotak(lo, hi); T = np.full(s.D[I].shape, 9., 'f4'); o = [i.start for i in I]
        for (p, a), (q, b) in zip(zip(P, R), zip(P[1:], R[1:])):
            w = max(a, b) + k + 2.5 * s.v; J, X, Y, Z = s.kotak([min(c, d) - w for c, d in zip(p, q)], [max(c, d) + w for c, d in zip(p, q)]); e = [d - c for c, d in zip(p, q)]; L = sum(c * c for c in e) + 1e-12
            t = np.clip(((X - p[0]) * e[0] + (Y - p[1]) * e[1] + (Z - p[2]) * e[2]) / L, 0, 1); d = np.sqrt((X - p[0] - t * e[0]) ** 2 + ((Y - p[1] - t * e[1]) / pipih) ** 2 + (Z - p[2] - t * e[2]) ** 2) - (a + (b - a) * t); K = tuple(slice(j.start - c, j.stop - c) for j, c in zip(J, o)); T[K] = np.minimum(T[K], d)
        s.D[I] = _hm(s.D[I], T, k) if jenis == 'tambah' else _hx(s.D[I], -T if jenis == 'kurang' else T, k); return s
    def pelat(s, d, y0, y1, r=.1, k=0, jenis='tambah'):
        """Bentuk datar d(x, z) (larik jarak pada kisi medan) yang diberi tebal dari y0 sampai y1; tepinya membulat dengan jari-jari r."""
        w = r + k + 3 * s.v if jenis != 'iris' else 99; A = d < w; I, J = np.where(A.any(1))[0], np.where(A.any(0))[0]
        if not len(I): return s
        I, J, H = slice(I[0], I[-1] + 1), slice(J[0], J[-1] + 1), slice(max(0, int((y0 - w - s.a[1]) / s.v)), max(1, int((y1 + w - s.a[1]) / s.v) + 2)); W = (I, H, J)
        y = s.S[1][None, H, None]; a = (d[I, J] + r)[:, None, :]; b = np.maximum(y0 + r - y, y - y1 + r); e = np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2) + np.minimum(np.maximum(a, b), 0) - r; s.D[W] = _hm(s.D[W], e, k) if jenis == 'tambah' else _hx(s.D[W], -e if jenis == 'kurang' else e, k); return s
    def gembung(s, P, tebal, k=0, y=0., alur=None):
        """Benda bertepi P (segi banyak x, z) yang menggembung seperti bantal; paling tebal `tebal` ke tiap sisi. alur: larik 0..1 pada kisi (x, z) yang menipiskannya."""
        x, z = s.xz(); d = _jarak2(P, x, z, 3.); T = d < 0; u = np.zeros(x.shape); c = np.add.outer(np.arange(x.shape[0]), np.arange(x.shape[1])) % 2 == 0; g = np.zeros(x.shape)
        for i in range(2 * max(x.shape) + 120): g[1:-1, 1:-1] = .25 * (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2] + 1); u = np.where(T & (c if i % 2 else ~c), u + 1.93 * (g - u), u)
        u *= tebal ** 2 / u.max(); tepi = T & (d > -3 * s.v) & (d < -.6 * s.v); u = np.where(T, u, -d * np.mean(u[tepi] / -d[tepi])); u = u if alur is None else np.where(T, u * (1 - alur), u); a, b = np.gradient(u, s.v)
        h = s.S[1][None, :, None] - y; e = (h * h - u[:, None, :]) / (np.sqrt(4 * h * h + (a * a + b * b)[:, None, :]) + .12 * tebal); s.D = _hm(s.D, e.astype('f4'), k); return d
    def xz(s): return np.meshgrid(s.S[0], s.S[2], indexing='ij')
    def potong(s, p, n, k=0):
        """Membuang bagian di sisi n dari bidang yang lewat p."""
        n = Vector(n).normalized(); return s.pakai(lambda x, y, z: (x - p[0]) * n[0] + (y - p[1]) * n[1] + (z - p[2]) * n[2], k, 'iris')
    def jadi(s, m, halus=2, warna_=None, nama='medan', sudut=0):
        """Mengambil kulitnya menjadi jala. warna_(P) mengembalikan warna sRGB tiap titik (n x 3), untuk bahan _mw()."""
        D, n = s.D, s.D.shape; d = D < 0; c = np.zeros([k - 1 for k in n], 'i1'); O = [(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)]
        for i, j, k in O: c += d[i:n[0] - 1 + i, j:n[1] - 1 + j, k:n[2] - 1 + k]
        A = (c > 0) & (c < 8); I = np.argwhere(A); N = np.full(A.shape, -1, 'i4'); N[A] = np.arange(len(I)); P = np.zeros((len(I), 3), 'f4'); W = np.zeros(len(I), 'f4'); L = D.ravel(); g = np.array([n[1] * n[2], n[2], 1]); B = I @ g; E3 = np.eye(3, dtype=int)
        for a in range(3):
            for o in O:
                if o[a]: continue
                o = np.array(o); p, q = L[B + o @ g], L[B + (o + E3[a]) @ g]; M = (p < 0) != (q < 0); t = p[M] / (p[M] - q[M]); P[M] += o + t[:, None] * E3[a]; W[M] += 1
        P = (I + P / W[:, None]) * s.v + np.array(s.a); F = []
        for a in range(3):
            b, e = (a + 1) % 3, (a + 2) % 3; u, v = [slice(None)] * 3, [slice(None)] * 3; u[a], v[a] = slice(0, n[a] - 1), slice(1, n[a])
            for w in (b, e): u[w] = v[w] = slice(1, n[w] - 1)
            p = d[tuple(u)]; E = np.argwhere(p != d[tuple(v)]); ke = p[tuple(E.T)]; E = E + E3[b] + E3[e]; Q = np.stack([N[tuple((E - E3[b] - E3[e]).T)], N[tuple((E - E3[e]).T)], N[tuple(E.T)], N[tuple((E - E3[b]).T)]], 1); Q[~ke] = Q[~ke][:, ::-1]; F.append(Q)
        return _jala_np(nama, P, np.concatenate(F), m, halus, warna_, sudut)
def _jala_np(nama, P, F, m, halus=0, warna_=None, sudut=0):
    """Jala segi empat dari larik numpy (cepat untuk ratusan ribu muka)."""
    me = bpy.data.meshes.new(nama); me.vertices.add(len(P)); me.vertices.foreach_set('co', np.asarray(P, 'f4').ravel()); me.loops.add(4 * len(F)); me.loops.foreach_set('vertex_index', np.asarray(F, 'i4').ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, 4 * len(F), 4, dtype='i4')); me.update(calc_edges=True); me.validate()
    if warna_ is not None: a = me.color_attributes.new('warna', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([_lin(warna_(P)), np.ones((len(P), 1))], 1).astype('f4').ravel())
    o = benda(nama, me, m, sudut=sudut)
    if halus: q = o.modifiers.new('s', 'SMOOTH'); q.iterations = halus; q.factor = .5
    return o
def _mw(nama, kasar=.45, **w):
    """Bahan yang warnanya diambil dari titik-titik jalanya."""
    m = mat(nama, '#ffffff', kasar, **w); n, l = m.node_tree.nodes, m.node_tree.links; a = n.new('ShaderNodeVertexColor'); a.layer_name = 'warna'; l.new(a.outputs[0], n['Principled BSDF'].inputs['Base Color']); return m
def _kv(P, n=8, tutup=True):
    """Kurva halus lewat titik-titik P (boleh 2 atau 3 sumbu), n potong per ruas."""
    P = np.array(P, float); k = len(P); H = []
    for i in range(k if tutup else k - 1):
        a, b, c, d = (P[(i + j) % k] if tutup else P[min(max(i + j, 0), k - 1)] for j in (-1, 0, 1, 2))
        for j in range(n): t = j / n; H.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    if not tutup: H.append(P[-1])
    return np.array(H)
def _jarak2(P, x, z, tepi=2.):
    """Jarak bertanda dari titik (x, z) ke segi banyak P; negatif di dalam. Lebih jauh dari `tepi` cukup kira-kira."""
    P = np.asarray(P, 'f4'); lo, hi = P.min(0) - tepi, P.max(0) + tepi; J = np.where((z[0] >= lo[1]) & (z[0] <= hi[1]))[0]; I = np.where((x[:, 0] >= lo[0]) & (x[:, 0] <= hi[0]))[0]; H = np.full(x.shape, tepi, 'f4')
    if not len(I) or not len(J): return H
    w = (slice(I[0], I[-1] + 1), slice(J[0], J[-1] + 1)); X, Z = x[w], z[w]; d = np.full(X.shape, 1e9, 'f4'); dalam = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(P, np.roll(P, -1, 0)):
        u, v = c - a, e - b; t = np.clip(((X - a) * u + (Z - b) * v) / (u * u + v * v + 1e-12), 0, 1); d = np.minimum(d, (X - a - t * u) ** 2 + (Z - b - t * v) ** 2)
        if b != e: dalam ^= ((b > Z) != (e > Z)) & (X < u * (Z - b) / v + a)
    H[w] = np.where(dalam, -1, 1) * np.sqrt(d); return H
def _garis2(P, x, z, tepi=2.):
    """Jarak dari titik (x, z) ke garis patah P (tidak tertutup)."""
    P = np.asarray(P, 'f4'); d = np.full(x.shape, tepi * tepi, 'f4')
    for (a, b), (c, e) in zip(P, P[1:]):
        J = np.where((z[0] >= min(b, e) - tepi) & (z[0] <= max(b, e) + tepi))[0]; I = np.where((x[:, 0] >= min(a, c) - tepi) & (x[:, 0] <= max(a, c) + tepi))[0]
        if not len(I) or not len(J): continue
        w = (slice(I[0], I[-1] + 1), slice(J[0], J[-1] + 1)); X, Z = x[w], z[w]; u, v = c - a, e - b; t = np.clip(((X - a) * u + (Z - b) * v) / (u * u + v * v + 1e-12), 0, 1); d[w] = np.minimum(d[w], (X - a - t * u) ** 2 + (Z - b - t * v) ** 2)
    return np.sqrt(d)
def _batang2(P, R, x, z, tepi=2.):
    """Jarak bertanda ke batang lengkung lewat P yang setengah lebarnya R (daftar sepanjang P)."""
    P, R = np.asarray(P, 'f4'), np.asarray(R, 'f4'); H = np.full(x.shape, tepi, 'f4')
    for (a, b), (c, e), r, q in zip(P, P[1:], R, R[1:]):
        w = max(r, q) + tepi; J = np.where((z[0] >= min(b, e) - w) & (z[0] <= max(b, e) + w))[0]; I = np.where((x[:, 0] >= min(a, c) - w) & (x[:, 0] <= max(a, c) + w))[0]
        if not len(I) or not len(J): continue
        w = (slice(I[0], I[-1] + 1), slice(J[0], J[-1] + 1)); X, Z = x[w], z[w]; u, v = c - a, e - b; t = np.clip(((X - a) * u + (Z - b) * v) / (u * u + v * v + 1e-12), 0, 1); H[w] = np.minimum(H[w], np.hypot(X - a - t * u, Z - b - t * v) - r - (q - r) * t)
    return H
def _besar(A, n):
    """Memperbesar larik (x, z) n kali dengan cara lurus, supaya tepinya halus di gambar."""
    for s in (0, 1):
        k = A.shape[s]; t = np.arange((k - 1) * n + 1) / n; i = np.minimum(t.astype(int), k - 2); f = (t - i).astype('f4').reshape((-1, 1) if s == 0 else (1, -1)); A = np.take(A, i, s) * (1 - f) + np.take(A, i + 1, s) * f
    return A
def _desau(x, z, frek, b=0, okt=4):
    """Derau halus -1..1 pada larik (x, z)."""
    r = np.random.default_rng(b); H = np.zeros(np.broadcast(x, z).shape, 'f4'); A = 1.
    for o in range(okt):
        T = r.uniform(-1, 1, (64, 64)).astype('f4'); u, v = x * frek + 7.3 * o, z * frek + 3.1 * o; i, j = np.floor(u).astype(int), np.floor(v).astype(int); f, g = u - i, v - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); H += A * ((T[i % 64, j % 64] * (1 - f) + T[(i + 1) % 64, j % 64] * f) * (1 - g) + (T[i % 64, (j + 1) % 64] * (1 - f) + T[(i + 1) % 64, (j + 1) % 64] * f) * g); A *= .5; frek *= 2
    return H / 1.9
class Kanvas:
    """Bidang (x, z) untuk mewarnai muka potongan: x0..x1, z0..z1, n titik gambar per satuan."""
    def __init__(s, x0, x1, z0, z1, n=30, dasar='#ffffff'):
        s.b = (x0, x1, z0, z1); X = np.linspace(x0, x1, round((x1 - x0) * n) + 1, dtype='f4'); Z = np.linspace(z0, z1, round((z1 - z0) * n) + 1, dtype='f4'); s.x, s.z = np.meshgrid(X, Z, indexing='ij'); s.A = np.ones((*s.x.shape, 3), 'f4') * _rgb(dasar)
    @classmethod
    def dari(k, M, n=3, dasar='#ffffff'):
        """Kanvas yang titiknya n kali lebih rapat daripada voksel medan M, jadi larik jarak _besar(d, n) langsung cocok."""
        return k(M.S[0][0], M.S[0][-1], M.S[2][0], M.S[2][-1], n / M.v, dasar)
    def cat(s, d, w, lunak=.03, kuat=1):
        """Mengecat di tempat d < 0. w: satu warna, atau larik warna."""
        a = np.clip(.5 - d / (2 * lunak), 0, 1)[..., None] * kuat; s.A = s.A * (1 - a) + (np.asarray(_rgb(w)) if isinstance(w, str) else w) * a; return s
    def garis(s, d, w, lebar=.06, kuat=.5):
        """Garis tepi lembut di d = 0."""
        a = np.exp(-(d / lebar) ** 2)[..., None] * kuat; s.A = s.A * (1 - a) + _rgb(w) * a; return s
    def bahan(s, nama, kasar=.5, lapis=.25, sss=0, benjol=0, jarak=.02):
        m = _bergambar(nama, np.clip(s.A, 0, 1).transpose(1, 0, 2), (s.b[1] - s.b[0], s.b[3] - s.b[2]), 'xz', (-s.b[0] / (s.b[1] - s.b[0]), -s.b[2] / (s.b[3] - s.b[2])), kasar, lapis, benjol, jarak); t = next(n for n in m.node_tree.nodes if n.type == 'TEX_IMAGE'); t.extension = 'EXTEND'; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Subsurface Weight'].default_value = sss; p.inputs['Subsurface Radius'].default_value = (1, .5, .35); p.inputs['Subsurface Scale'].default_value = .08; return m
def _studio(kuat=2.2, isi=.6):
    """Cahaya untuk benda berlatar tembus: utama dari kiri atas depan, pengisi dari kanan, dan garis terang di tepi belakang supaya tetap terbaca di latar gelap."""
    langit([(-1, '#c3c6d4'), (0, '#eceff8'), (1, '#ffffff')], isi); matahari((.52, .78, -.72), kuat, '#fff4e4', 6); matahari((-.8, .35, -.2), kuat * .22, '#dfe8ff', 12); matahari((.1, -.8, -.45), kuat * .22, '#ffffff', 10)

# ---------- tenggorok ----------
# Satuan irisan kepala: 1 cm = 1,35 satuan; hidung di kiri; titik nol di tengah kotak 30 x 30. Di torso, 1 satuan irisan = 0,185 satuan torso.
MUKA = [(-9.35, 13.2), (-8.95, 12), (-9.6, 10.6), (-10.8, 8.8), (-11.9, 7.3), (-12.55, 6.4), (-12.4, 5.6), (-11.6, 5.25), (-10.9, 5.2), (-10.4, 4.85), (-10.5, 4.1), (-10.95, 3.3), (-11.1, 2.75), (-10.75, 2.35), (-10.35, 2.2), (-10.7, 1.95), (-10.95, 1.45), (-10.75, .85), (-10.2, .35), (-10.25, -.5), (-10.6, -1.5), (-10.45, -2.7), (-9.7, -3.6), (-8.2, -3.95), (-6.5, -4.1), (-5.4, -4.6), (-5.05, -5.4), (-5.2, -6.3), (-4.95, -7.4), (-4.65, -9)]
TENGKUK = [(10.6, -9.5), (10.4, -6), (10.8, -2.5), (11.8, 1), (13, 4.5), (13.8, 8), (14.2, 11.5), (14.2, 15)]
UBUN = [(13.2, 20), (10.2, 24.2), (5, 27), (-1, 27.2), (-6, 24.8), (-9, 20.8), (-9.9, 16.8)]
def _ke_torso(P, xc=1.2, u=.185): return [((a - 0) / u + xc, (b - 17.55) / u) for a, b in P]   # letak torso menjadi letak irisan
BAHU = [(-1.12, 15.3), (-1.6, 14.85), (-2.5, 14.4), (-3.5, 13.85), (-4.25, 13.15), (-4.55, 12.3), (-4.45, 11.3), (-4.2, 10.2), (-3.95, 9.1), (-3.78, 8.1), (-3.72, 7.3), (-3.70, 6.75), (-3.35, 6.42), (-1.8, 6.38), (0, 6.38), (1.8, 6.38), (3.35, 6.42), (3.70, 6.75), (3.72, 7.3), (3.78, 8.1), (3.95, 9.1), (4.2, 10.2), (4.45, 11.3), (4.55, 12.3), (4.25, 13.15), (3.5, 13.85), (2.75, 14.4), (2.1, 14.95)]
def _sela(A, B, t): return [(a + (c - a) * t, b + (d - b) * t) for (a, b), (c, d) in zip(A, B)]   # garis di antara dua garis yang banyak titiknya sama
def _lipat(A, B, t):
    """Seperti _sela, tetapi yang diantarai sudut dan panjang tiap ruasnya, jadi lembaran yang melipat tidak memendek di tengah jalan."""
    P = _sela(A[:1], B[:1], t)
    for a, b, c, d in zip(A, A[1:], B, B[1:]):
        (u, p), (v, q) = [(math.atan2(n[1] - m[1], n[0] - m[0]), math.dist(m, n)) for m, n in ((a, b), (c, d))]; w, L = u + (v - u) * t, p + (q - p) * t; P.append((P[-1][0] + L * cos(w), P[-1][1] + L * sin(w)))
    return P
def _leher(telan=0, badan=False):
    """Irisan tengah kepala dan leher. telan 0 sampai 1: laring terangkat, epiglotis menutup, langit-langit lunak naik (lebih dulu), dan kerongkongan terbuka (paling akhir).
    badan: seluruh kepala dari samping, bahu, dan dada dari depan yang rongganya terbuka (untuk torso pernapasan)."""
    M = Medan((-25, -1.2, -61.4), (27.5, 3.2, 29), .1) if badan else Medan((-15, -1.1, -15.3), (15, 2.5, 15.3), .075); x, z = M.xz(); J = lambda P, n=6, t=2.: _jarak2(_kv(P, n), x, z, t); t = telan; tp, tk = min(1, 1.35 * t), max(0, (t - .3) / .7); gx, gz = -.7 * t, 2. * t; G = lambda P: [(a + gx, b + gz) for a, b in P]
    luar = _jarak2(_kv(MUKA + (_ke_torso(BAHU) if badan else [(-4.55, -11), (-4.65, -13), (-5.6, -17), (-7, -22), (18, -22), (13.2, -17), (11.4, -13)]) + TENGKUK + UBUN, 6), x, z, 4.); kulit = luar + (.7 if badan else .5); ujung = -99 if not badan else -12.5
    # rongga
    hidung = J([(-11.95, 5.0), (-11.35, 4.9), (-11.05, 5.9), (-10.2, 6.25), (-8, 6.15), (-5.5, 6.2), (-3.3, 6.25), (-1.5, 6.2), (.6, 6.0), (2.15, 5.6), (2.25, 7.1), (1.8, 8.5), (.6, 9.5), (-1, 10.0), (-2.8, 10.2), (-4.5, 11.0), (-6.4, 11.5), (-8.0, 11.1), (-9.1, 9.9), (-10.2, 8.2), (-11.5, 6.6)])
    mulut = J([(-9.25, 1.6), (-9.35, 3.2), (-9.0, 4.2), (-8.1, 4.8), (-6.5, 5.15), (-4.5, 5.2), (-3.2, 5.3), (-1.8, 5.2), (-1.2, 3.5), (-1.3, 1.5), (-3, .5), (-6, .5), (-8.6, .6)])
    F0 = [(-3.2, 6.1), (0, 6.3), (2.2, 5.8), (2.3, 3), (2.25, 0), (2.2, -3), (2.15, -6), (2.1, -8.2), (1.75, -9.0), (1.42, -8.2), (1.38, -6.8), (1.25, -5.4), (.8, -4.75), (.35, -5.1), (.15, -6.4), (.08, -8), (.1, -10), (.1, -13), (.15, -17), (-2.9, -17), (-2.8, -13), (-2.75, -9.5), (-2.8, -7.3), (-2.75, -6.2), (-2.6, -5.2), (-2.25, -3.9), (-2.2, -2.6), (-1.75, -1.6), (-1.45, -.4), (-1.5, 1.2), (-1.9, 2.6), (-2.6, 4.4)]
    F1 = [(-3.2, 6.1), (0, 6.3), (2.2, 5.8), (2.3, 3), (2.25, 0), (2.25, -3), (2.45, -5), (2.6, -6.6), (1.7, -7.6), (.75, -6.6), (.68, -4.8), (.55, -3.4), (.1, -2.75), (-.35, -3.1), (-.55, -4.4), (-.62, -6), (-.62, -8), (-.6, -11), (-.55, -17), (-3.6, -17), (-3.5, -11), (-3.45, -7.5), (-3.5, -5.3), (-3.45, -4.2), (-3.3, -3.2), (-2.9, -2.3), (-1.7, -1.1), (-1.15, .1), (-1.3, 1.3), (-1.7, 2.6), (-2.6, 4.4)]
    faring = F0 if t <= 0 else F1 if t >= 1 else _sela(F0, F1[:26] + [(-2.3, -1.7)] + F1[26:], t)
    faring = _jarak2(_kv(faring, 6), x, z); K = [(1.78 - .08 * tk, -8.9 + 1.9 * tk), (1.66, -10), (1.6, -13), (1.55, -17)]; kr = _garis2(_kv(K, 6, False), x, z, 3.); tali = .17 + .75 * tk; lumen = kr - tali; dinding = np.maximum(kr - (.98 + .34 * tk), .04 - faring)
    # benda di dalam rongga
    L0, L1 = [(-3.6, 6.1), (-2.3, 5.95), (-1.05, 5.05), (-.35, 3.7), (-.2, 2.4), (-.5, 1.8), (-.95, 2.15), (-1.2, 3.3), (-2.0, 4.4), (-3.6, 5.3)], [(-3.6, 6.1), (-2.0, 6.5), (-.4, 7.0), (1.0, 7.05), (2.3, 6.5), (2.45, 5.0), (1.7, 4.6), (.9, 5.2), (-.4, 5.6), (-2, 5.5), (-3.6, 5.3)]; lunak = J(L0 if t <= 0 else L1 if t >= 1 else _sela(L0[:8] + [(-1.6, 3.87)] + L0[8:], L1, tp))
    lidah = J([(-9.0, 1.9), (-8.6, 2.6), (-7.6, 3.4), (-6.2, 3.95), (-4.8, 4.05), (-3.4, 3.55), (-2.3, 2.6), (-1.5, 1.3), (-1.5 + .3 * t, -.2), (-1.7, -1.3), (-2.5, -2.1), (-3.6, -2.6), (-4.8, -2.5), (-6.2, -2.1), (-7.4, -1.4), (-8.0, -.5), (-8.05, .4), (-8.45, 1.1), (-8.9, 1.4)])
    E0, E1 = [(-2.65, -5.9), (-2.45, -4.9), (-1.95, -3.6), (-1.3, -2.3), (-.75, -1.15), (-.3, -.1), (.12, .62)], [(-3.35, -3.75), (-3.1, -2.95), (-2.35, -2.38), (-1.3, -2.12), (-.3, -2.15), (.55, -2.5), (.95, -2.9)]; ep = _batang2(_kv(_lipat(E0, E1, t), 6, False), np.interp(np.linspace(0, 1, 37), [0, .25, .6, .85, 1], [.24, .48, .54, .46, .26]), x, z)
    # tulang dan tulang rawan
    otak = J([(-8.0, 17), (-7.7, 13.6), (-6.6, 12.6), (-4.2, 12.3), (-2.2, 11.7), (-.4, 11.0), (1.2, 10.0), (2.8, 8.9), (4.3, 7.9), (6.4, 7.7), (8.6, 8.0), (11, 9.2), (12.2, 11.4), (12.5, 15), (11.6, 19.4), (8.9, 22.9), (4.5, 25.2), (-.8, 25.4), (-5, 23.2), (-7.4, 20.1)], 5, 3.); tengkorak = otak - .85
    langit2 = J([(-10.15, 5.75), (-9.2, 5.95), (-6.5, 5.9), (-3.5, 6.0), (-3.2, 5.72), (-3.6, 5.5), (-6.5, 5.42), (-8.4, 5.05), (-9.0, 4.5), (-9.9, 4.4), (-10.15, 5.0)]); rahang = J([(-9.95, .95), (-9.2, 1.05), (-8.9, 0), (-8.8, -1.6), (-8.95, -2.9), (-9.6, -3.05), (-9.95, -2.2), (-9.85, -.8)])
    gigi = np.minimum(J([(-9.95, 4.8), (-9.35, 4.75), (-9.55, 3.4), (-9.95, 2.45), (-10.2, 3.3)]), J([(-9.8, .7), (-9.25, .7), (-9.3, 1.8), (-9.6, 2.5), (-9.85, 1.8)])); hyoid = J([(-5.45 + gx, -3.15 + .7 * gz), (-4.8 + gx, -2.75 + .7 * gz), (-4.0 + gx, -3.05 + .7 * gz), (-4.7 + gx, -3.6 + .7 * gz)])
    ruas = []
    for i, c in enumerate([4.35, 1.5, -1.25, -4.0, -6.75, -9.5, -12.3, -15.1][:6 if badan else 8]):
        u = 4.15 + .10 * sin(i * .9); h = 1.02; ruas.append(J([(u - 1.05, c - h), (u - .9, c), (u - 1.05, c + h), (u, c + h * .96), (u + 1.05, c + h), (u + .95, c), (u + 1.05, c - h), (u, c - h * .96)], 4)); ruas.append(J([(u + 3.05, c + .25), (u + 4.0, c + .35), (u + 5.1, c - .35), (u + 5.7, c - 1.1), (u + 5.1, c - 1.35), (u + 4.0, c - .75), (u + 3.05, c - .55)], 4))
    ruas.append(J([(3.4, 4.6), (3.35, 6.8), (3.85, 7.35), (4.35, 6.8), (4.7, 4.6)], 4)); ruas = np.minimum.reduce(ruas); saraf = _garis2(_kv([(5.2, 9.5), (5.75, 6.5), (6.0, 2), (6.0, -4), (5.85, -9)] + ([] if badan else [(5.8, -17)]), 5, False), x, z) - .5
    gondok = J(G([(-4.75, -4.5), (-4.25, -4.5), (-3.75, -6.1), (-3.35, -7.8), (-3.8, -8.05), (-4.3, -6.6), (-4.75, -5.4)])); krikoid = np.minimum(J(G([(-3.75, -8.6), (-3.2, -8.55), (-3.15, -9.4), (-3.65, -9.5)])), J(G([(.5, -6.7), (.95, -6.7), (1.0, -8.0), (.85, -9.3), (.45, -9.3), (.4, -8)]))); arit = J(G([(.55, -5.35), (.95, -5.4), (1.05, -6.2), (.45, -6.25)]))
    cx = -3.22; cc = [c for c in [-10.35 + gz - 1.36 * i for i in range(-1 if t else 0, 6)] if c < (-9.9 + gz)]; cincin_ = np.minimum.reduce([J([(cx + gx - .28, c - .42), (cx + gx + .2, c - .38), (cx + gx + .2, c + .38), (cx + gx - .28, c + .42)], 4) for c in cc])
    if badan: faring, dinding, lumen, cincin_ = [np.maximum(d, -13.5 - z) for d in (faring, dinding, lumen, cincin_)]
    # medan: badan, dinding kerongkongan, rongga, lalu bendanya
    M.pelat(luar, 0, 3.1 if badan else 2.45, .5 if badan else .12)
    satu = _hm(_hm(hidung, mulut, .5), faring, .5); satu = _hm(satu, lumen, .3) if t > .5 else satu; M.pelat(satu, -3, 1.35, .8, .05, 'kurang'); M.pelat(lumen, -3, 1.0, tali, .05, 'kurang'); M.pelat(np.maximum(dinding, -(lumen - .02)), -.10, 1.2, .1, .05)
    for i in range(3):   # tiga lipatan di dinding hidung
        P = _kv([(-8.9 + .35 * i, 7.35 + 1.25 * i), (-6.8 + .2 * i, 7.75 + 1.25 * i), (-4.6, 7.55 + 1.2 * i), (-3.0 - .3 * i, 7.1 + 1.2 * i)], 6, False); M.pelat(np.maximum(_garis2(P, x, z) - .42 + .06 * i, hidung + .1), .62, 1.6, .38, .12)
    M.pelat(lidah, -.38, 1.6, .5, .1); M.pelat(lunak, -.12, 1.5, .24, .12); M.pelat(ep, -.30, 1.35, .24, .05)
    for d, t, r in ((tengkorak, .05, .06), (langit2, .13, .1), (rahang, .16, .14), (hyoid, .16, .14), (ruas, .13, .12), (gondok, .17, .12), (krikoid, .17, .12), (arit, .15, .12), (cincin_, .17, .12)): M.pelat(d, -t, .4, r)
    M.pelat(gigi, -.26, .9, .14)
    # pita suara dan lipatan di atasnya: dua gelang mendatar di dinding laring
    pita = [np.maximum(_garis2(_kv(G([(-3.0, a), (-1.4, a + .05), (.3, a + .22)]), 5, False), x, z) - w, faring - .02) for a, w in ((-6.45, .17), (-7.15, .2))]
    for d, y in zip(pita, (.85, .72)): M.pelat(d, y, 1.7, .16, .1)
    lekuk = np.minimum.reduce([np.abs(z - c) for c in cc]); tr = np.maximum(faring, z - (-9.7 + gz)); M.pelat(np.maximum(lekuk - .36, tr + .1), 1.12, 1.7, .2, .2)
    if badan: dada, iga = _rongga_dada(M, x, z)
    # warna
    n3 = 2 if badan else 3; K = Kanvas.dari(M, n3, '#f0b29d'); B = lambda d: _besar(d, n3); n = _desau(K.x, K.z, .9, 1); K.A *= (1 + .05 * n)[..., None]; X, Z = K.x, K.z
    oto = B(J([(6.4, 6.6), (9, 7.2), (12.6, 7.6), (12.4, 4.5), (11.2, 1), (10.2, -2.5), (9.8, -6), (10, -9.5)] + ([(8.6, -11.5), (7.2, -11), (6.7, -9), (6.8, 0)] if badan else [(10.8, -13), (12.6, -17.5), (6.6, -17.5), (6.7, -9), (6.8, 0)]), 5, 4.)); ur = np.sin((X * 1.0 + Z * .16) * 5.2 + 1.3 * n); K.cat(oto, (_rgb('#d98275')[None, None] * (1 + .07 * ur + .05 * n)[..., None]), .12); K.garis(oto, '#f6cfae', .16, .8)
    pr = B(np.maximum(_garis2(_kv([(2.75, 6), (2.8, 0), (2.75, -8), (2.8, -17)], 4, False), x, z) - .34, np.maximum(z - 6, ujung + 2 - z))); K.cat(pr, '#d98275', .06)
    K.cat(B(tengkorak), '#f2e4c0'); f = _desau(X, Z, .55, 5, 2); K.cat(B(otak), _rgb('#f2c8b7') * (1 - .11 * np.exp(-(f / .04) ** 2) - .11 * np.exp(-((np.abs(f) - .36) / .04) ** 2))[..., None]); K.garis(B(otak), '#b98d72', .07, .7); K.cat(B(saraf), '#f7e6ad'); K.garis(B(saraf), '#c9a25e', .06, .6)
    K.cat(B(ruas), _rgb('#f4e7c6') * (1 + .05 * _desau(X, Z, 5, 3))[..., None]); K.garis(B(ruas), '#b9925f', .08, .7)
    sk = B(kulit); K.cat(-sk, '#e0ab82' if badan else '#c98a5c', .04); K.garis(sk, '#f8d9b4', .10, .7)
    dl = B(dinding); K.cat(dl, '#c4605a', .04); K.garis(dl, '#8f3a3a', .07, .6)
    rg = lambda d, w, w2: K.cat(d, _ramp(np.clip(-d / 1.3, 0, 1), [(0, w), (1, w2)]), .03)
    rg(B(hidung), '#d8837a', '#c96a66'); rg(B(mulut), '#c8605c', '#a94a4b'); rg(B(faring), '#d07a72', '#bf6763'); a = np.clip((-5.2 + .5 * gz - 1.6 * (1 - t) - Z) / 3.2, 0, 1)[..., None]; w_ = lambda p, q: _ramp(np.clip(-B(lumen) / 1.3, 0, 1), [(0, p), (1, q)]); K.cat(B(lumen), w_('#d07a72', '#bf6763') * (1 - a) + w_('#9c4344', '#7f3033') * a, .03); K.cat(np.maximum(B(faring), Z - (-9.6 + gz)), '#d99a94', .1)
    lk = B(np.maximum(lekuk - .36, tr)); K.cat(lk, '#dfe3e6', .05, .85)
    [K.cat(B(d), w, .04) for d, w in zip(pita, ('#dd8a80', '#fbf3e4'))]
    ld = B(lidah); q = np.arctan2(Z + 3.2, X + 5.6); r = np.hypot(X + 5.6, Z + 3.2); K.cat(ld, _rgb('#e27b77') * (1 + .06 * np.sin(q * 46 + .8 * n) * np.clip(r / 3 - .3, 0, 1) + .03 * n)[..., None]); K.garis(ld, '#b24a4c', .10, .75); K.cat(np.maximum(ld, -(ld + .42)), '#ee9d97', .12, .55)
    lu = B(lunak); K.cat(lu, '#e79a90'); K.garis(lu, '#b24a4c', .08, .7); ee = B(ep); K.cat(ee, '#f4bd3c'); K.garis(ee, '#a8641c', .09, .8)
    [(K.cat(B(d), w), K.garis(B(d), t, .07, .75)) for d, w, t in ((langit2, '#f4e7c6', '#b9925f'), (rahang, '#f4e7c6', '#b9925f'), (hyoid, '#f4e7c6', '#b9925f'), (gondok, '#d3e4ee', '#6d93ab'), (krikoid, '#d3e4ee', '#6d93ab'), (arit, '#d3e4ee', '#6d93ab'), (cincin_, '#d3e4ee', '#6d93ab'), (gigi, '#fdfcf6', '#b9a98a'))]
    if badan: d = B(dada); K.cat(d, '#fbe9da', .05); K.garis(d, '#d58a78', .16, .6); d = B(iga); K.cat(d, '#f4e7c6', .05); K.garis(d, '#b9925f', .12, .7)
    return M.jadi(K.bahan('irisan leher', .42, .35), 2)
def _dinding_trakea():
    """Dinding trakea diperbesar, rongganya di kanan dan tenggorokan di atas: tulang rawan, jaringan, sel-sel bersilia, dan sel penghasil lendir. Lendirnya digambar kode."""
    M = Medan((-15, -1.2, -15.3), (4.6, 1.8, 15.3), .075); x, z = M.xz(); r = _acak(5); J = lambda P, n=5, t=2.: _jarak2(_kv(P, n), x, z, t)
    dasar = x + 3.35 + .16 * np.sin(z * .55); M.pelat(np.maximum(dasar, -99 - x), 0, 1.6, .12)
    rawan = [J([(-12.5, c - h), (-10.4, c - h - .5), (-8.4, c - h + .2), (-7.9, c - h * .4), (-8.1, c + h * .5), (-8.7, c + h), (-10.6, c + h + .45), (-12.6, c + h - .1), (-13.0, c)], 6, 3.) for c, h in ((-11.8, 4.1), (.2, 4.3), (12.0, 4.2))]; rw = np.minimum.reduce(rawan); M.pelat(rw, -.35, .9, .35, .05)
    # sel: (bawah, atas, jenis)
    B_, c = [], -16.4; L = [3.3, 3.1, 3.5, 2.9, 3.3, 3.2, 3.0, 3.4, 3.1, 3.4, 3.2]; piala = {2, 6, 9}
    for i, h in enumerate(L): B_.append((c, c + h, i in piala)); c += h
    sel, inti, butir = [], [], []
    for i, (a, b, g) in enumerate(B_):
        m = (a + b) / 2; h = (b - a) / 2 - .09; q = .75 if g else 1; u = 3.75 if g else 3.45; d = J([(-3.0, m - h * (.62 if g else .96)), (-.6, m - h * q), (1.6, m - h * 1.0), (u - .15, m - h * .86), (u + (.35 if g else .02), m), (u - .15, m + h * .86), (1.6, m + h), (-.6, m + h * q), (-3.0, m + h * (.62 if g else .96)), (-3.25, m)], 5); sel.append(d); M.pelat(d, -.62, 1.4, .55, .04)
        p = (-1.9 if g else -1.2 + .5 * r.uniform(-1, 1), m + r.uniform(-.1, .1)); n_ = np.hypot((x - p[0]) / 1.35, (z - p[1]) / 1.0) * 1.0 - (.62 if g else .82); inti.append(n_); M.pelat(n_, -.86, .4, .3, .05)
        if g: [butir.append(np.hypot(x - e, z - m - f) - s_) for e, f, s_ in ((.2, .35, .34), (.25, -.45, .36), (.95, .05, .38), (1.1, .8, .33), (1.15, -.75, .34), (1.8, .4, .36), (1.85, -.38, .37), (2.6, .02, .38), (2.6, .78, .32), (2.65, -.74, .32), (3.3, .42, .30), (3.3, -.36, .30))]
    bt = np.minimum.reduce(butir); M.pelat(bt, -.80, .4, .28, .05)
    pd = [(-5.6, -8.2, .62), (-5.4, 4.6, .7), (-5.8, 11.6, .55)]; dr = np.minimum.reduce([np.hypot(x - a, z - b) - q for a, b, q in pd]); M.pelat(dr, -.4, .9, .35, .05)
    K = Kanvas.dari(M, 3, '#f3bda9'); X, Z = K.x, K.z; n = _desau(X, Z, 1.1, 3); K.A *= (1 + .05 * n + .05 * np.sin(Z * 2.2 + X * 1.6 + 2.6 * n))[..., None]; B = lambda d: _besar(d, 3)
    d = B(rw); K.cat(d, _rgb('#cfe2ee') * (1 + .05 * n)[..., None]); K.garis(d, '#6d93ab', .12, .8)
    for i in range(46):   # sel tulang rawan, dua-dua
        a, b = r.uniform(-12.4, -8.7), r.uniform(-15, 15); s_ = r.uniform(.15, .21)
        if float(np.interp(a, M.S[0], np.array([np.interp(b, M.S[2], rw[k]) for k in range(0, len(M.S[0]))]))) < -.75: [K.cat(np.hypot((X - a) / 1.3, Z - b - q) - s_, '#8fb2c9', .04) for q in (-.22, .22)]
    e = B(dr); K.cat(e, '#c94b42'); K.garis(e, '#8f3a3a', .09, .8); K.cat(np.abs(B(dasar) + .22) - .10, '#d98275', .05)
    for (a, b, g), d in zip(B_, sel):
        d = B(d); K.cat(d, _ramp(np.clip((X + 3.3) / 6.8, 0, 1), [(0, '#d9ece4'), (.35, '#a9ddd2'), (1, '#7ccfc2')] if g else [(0, '#e98f88'), (.7, '#f4aca2'), (.93, '#f8c4b8'), (1, '#e8958c')]) * (1 + .03 * n)[..., None]); K.garis(d, '#3f948a' if g else '#b0524f', .11, .75)
    d = B(bt); K.cat(d, '#c9f1ea'); K.garis(d, '#4fb0a4', .07, .7); d = B(np.minimum.reduce(inti)); K.cat(d, '#8c3f58'); K.garis(d, '#5f2740', .10, .7)
    return [M.jadi(K.bahan('dinding trakea', .42, .35, 0, .0), 2)]
def n8_tenggorok():
    """Irisan samping kepala dan leher, hidung di kiri: lima sikap menelan (0, 1/4, 1/2, 3/4, 1), lalu dinding trakea yang diperbesar. Tiga kolom dan dua baris; kotak ke-k (dari 0) mulai di x = 300 (k mod 3), y = 5 + 310 (k div 3), masing-masing 300 x 300 satuan SVG. Bagian yang tidak bergerak persis sama di kelima sikapnya.
    Sikap 0 bernapas: lubang hidung (33; 101), faring (161; 130), epiglotis dari pangkal (124; 209) ke ujung (151; 144), pita suara (136; 222), trakea lebar 29 dengan tengah x = 136 dari y 235 sampai 300, kerongkongan tertutup x = 167.
      jalan udara 33,101 40,83 52,70 80,66 110,72 135,80 152,93 160,112 161,140 157,168 148,190 139,208 136,222 136,250 136,298
      jalan salah (tersedak) 75,107 95,102 115,104 131,115 145,130 154,145 152,165 143,188 137,208
    Sikap 4 menelan: epiglotis mendatar dari (117; 188) lewat puncak (137; 171) ke ujung (160; 179), langit-langit lunak menutup rongga hidung di (172; 95), laring naik 20, tengah trakea x = 129,5, kerongkongan terbuka x 158 sampai 176 mulai y 215.
      jalan makanan 75,107 95,102 115,104 131,115 146,132 156,150 163,168 168,186 168,205 167,225 166,260 165,298
    Kotak 5 dinding trakea: tenggorokan di atas, rongga trakea di kanan. Tepi sel bersilia x = 184,5; silia, lendir, dan debunya digambar kode di x 184 sampai 300. Sel penghasil lendir di y 11, 107, dan 232."""
    X = _kotak_sel(3, 30); Z = (15.5, -15.5)
    for k in range(5): _leher(k / 4).location = (X[k % 3], 0, Z[k // 3])
    induk(_dinding_trakea(), (X[2], 0, Z[1])); _studio(); kamera_datar(90, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- dada: paru-paru, cabang napas, diafragma ----------
# Satuan torso: 1 satuan = 4 cm, x positif = kiri pemilik tubuh, z seperti di bentuk_organik.torso().
RONGGA_DADA = [(-.62, 15.2), (-1.5, 14.92), (-2.5, 14.2), (-3.25, 13.2), (-3.68, 12), (-3.74, 10.6), (-3.55, 9.2), (-3.32, 8.0), (-3.22, 7.3), (-2.6, 6.92), (0, 6.88), (2.6, 6.92), (3.22, 7.3), (3.32, 8.0), (3.55, 9.2), (3.74, 10.6), (3.68, 12), (3.25, 13.2), (2.5, 14.2), (1.5, 14.92), (.62, 15.2)]
PARU_KANAN = [(-1.35, 15.15), (-.92, 14.7), (-.72, 13.8), (-.66, 12.8), (-.74, 11.8), (-.92, 10.9), (-1.0, 10.15), (-1.55, 10.2), (-2.15, 10.0), (-2.7, 9.5), (-3.2, 8.75), (-3.38, 9.6), (-3.42, 10.8), (-3.3, 12.0), (-2.95, 13.2), (-2.45, 14.2), (-1.9, 14.85)]
PARU_KIRI = [(1.35, 15.15), (1.9, 14.85), (2.45, 14.2), (2.95, 13.2), (3.3, 12.0), (3.42, 10.8), (3.38, 9.4), (3.2, 8.3), (2.7, 9.0), (2.15, 9.45), (1.6, 9.5), (1.32, 9.75), (1.62, 10.35), (1.86, 11.0), (1.72, 11.7), (1.2, 12.15), (.76, 12.7), (.7, 13.8), (.92, 14.7)]
def _gelambir(x, z, kiri=False, sela=.03, W=None, g=(0, 0, 0)):
    """Jarak datar tiap gelambir paru-paru. Kanan: atas, tengah, bawah. Kiri: atas, bawah. g menggeser celahnya: mendatar, ujung samping celah miring, ujung dasarnya."""
    d = _jarak2(_kv(W or (PARU_KIRI if kiri else PARU_KANAN), 7), x, z)
    def celah(p, q, c): u = np.array(q) - np.array(p); L = np.hypot(*u); u = u / L; t = (x - p[0]) * u[0] + (z - p[1]) * u[1]; return (z - p[1]) * u[0] - (x - p[0]) * u[1] - c * np.sin(np.clip(t / L, 0, 1) * pi)
    if kiri: f = celah((1.75, 9.3 + g[2]), (3.45, 12.5 + g[1]), .14); return [np.maximum(d, sela - f), np.maximum(d, f + sela)]
    f1 = celah((-3.45, 11.95 + g[0]), (-.6, 12.15 + g[0]), .10); f2 = celah((-3.5, 11.35 + g[1]), (-1.55, 9.9 + g[2]), .10); return [np.maximum(d, sela - f1), np.maximum(np.maximum(d, f1 + sela), sela - f2), np.maximum(np.maximum(d, f2 + sela), f1 + sela)]
def _cabang(akar, arah, D, T, r0=.17, r1=.04, langkah=.14, b=3, y=0, pangkat=2.5):
    """Pohon cabang napas: tiap sasaran T disambung ke titik pohon yang paling dekat dan searah. Hasil: daftar (titik, jari-jari) dan ujung-ujungnya. D(p) < 0 di dalam paru-paru."""
    a = _acak(b); N = [Vector(akar)]; U = [Vector(arah).normalized()]; I = [-1]; ujung = []
    for t in sorted([Vector(t) for t in T], key=lambda t: (t - N[0]).length):
        best = min(range(len(N)), key=lambda i: (t - N[i]).length * (1.0 + .55 * (1 - U[i].dot((t - N[i]).normalized() if (t - N[i]).length > 1e-4 else U[i]))) + .05 * (N[i] - N[0]).length); p, u = N[best], U[best]; L = (t - p).length; k = max(2, int(L / langkah)); q = p; j = best
        for i in range(1, k + 1): s = i / k; c = p.lerp(t, s) + u * L * .32 * s * (1 - s) ** 2 * 1.6; c.y += .05 * a.uniform(-1, 1); N.append(c); U.append((c - q).normalized() if (c - q).length > 1e-5 else u); I.append(j); j = len(N) - 1; q = c
        ujung.append(j)
    n = [0] * len(N)
    for j in ujung:
        while j >= 0: n[j] += 1; j = I[j]
    r = [max(r1, r0 * (c / max(n)) ** (1 / pangkat)) for c in n]; lihat = set(); H = []
    for j in sorted(ujung, key=lambda j: -(N[j] - N[0]).length):
        P = []
        while j >= 0:
            P.append((tuple(N[j]), r[j]))
            if j in lihat: P[-1] = (P[-1][0], P[-2][1] if len(P) > 1 else r[j]); break
            lihat.add(j); j = I[j]
        if len(P) > 1: H.append(P[::-1])
    return H, [N[j] for j in ujung]
def _ranting(L, m, sisi=4, nama='ranting'):
    """Banyak selang berjari-jari berubah dalam satu objek. L: daftar jalur [(titik, jari-jari)]."""
    c = bpy.data.curves.new(nama, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = 1; c.bevel_resolution = sisi; c.use_fill_caps = True; c.resolution_u = 4
    for P in L:
        q = c.splines.new('NURBS'); q.points.add(len(P) - 1)
        for a, (b, r) in zip(q.points, P): a.co = (*b, 1); a.radius = r
        q.order_u = min(4, len(P)); q.use_endpoint_u = True; q.use_smooth = True
    o = bpy.data.objects.new(nama, c); kol.objects.link(o); c.materials.append(m); return o
def _pipa_bercincin(P, r, jarak, m, mc, tebal=.05, terbuka=.0, naik=.5):
    """Selang napas: pipa lunak m berjari-jari r (angka atau daftar) dengan cincin tulang rawan mc setiap `jarak`."""
    P = [Vector(p) for p in _kv(P, 10, False)]; R = [r] * len(P) if isinstance(r, (int, float)) else list(np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r)); _ranting([[(tuple(p), a) for p, a in zip(P, R)]], m, 8); L = [0]
    for p, q in zip(P, P[1:]): L.append(L[-1] + (q - p).length)
    H = []; s = jarak * naik
    while s < L[-1] - jarak * .3:
        i = max(j for j in range(len(L)) if L[j] <= s); i = min(i, len(P) - 2); f = (s - L[i]) / max(L[i + 1] - L[i], 1e-6); p = P[i].lerp(P[i + 1], f); d = (P[i + 1] - P[i]).normalized(); u = d.cross(Vector((0, 1, 0))).normalized(); v = d.cross(u); q = R[i] + (R[i + 1] - R[i]) * f; H.append([tuple(p + (u * cos(a) + v * sin(a)) * q * 1.02) for a in [2 * pi * k / 14 for k in range(14)]]); s += jarak
    o = _banyak_pipa(H, tebal, mc, True, 3); return o
def _sasaran(D, x, z, b, jarak, dalam=.2, y=(-.05, .05)):
    """Titik-titik yang tersebar rata di daerah D < -dalam (larik pada kisi x, z)."""
    r = _acak(b); I = np.argwhere(D < -dalam); H = []
    for i in r.sample(range(len(I)), len(I)):
        p = (float(x[I[i][0], 0]), float(z[0, I[i][1]]))
        if all((p[0] - a) ** 2 + (p[1] - c) ** 2 > jarak ** 2 for a, _, c in H): H.append((p[0], r.uniform(*y), p[1]))
    return H
def _rongga_dada(M, x, z):
    """Menggali rongga dada di badan irisan dan memasang penampang tulang rusuk di dindingnya; mengembalikan jarak datar keduanya."""
    d = _jarak2(_kv(_ke_torso(RONGGA_DADA), 8), x, z, 4.); M.pelat(d, -3, 2.1, 1.6, .1, 'kurang'); g = np.full(x.shape, 4., 'f4')
    for i in range(7):
        c = 13.35 - .92 * i; a = float(np.interp(c, [6.8, 8, 9.2, 10.6, 12, 13.2, 14.2], [3.2, 3.32, 3.55, 3.74, 3.68, 3.25, 2.5])) + .26
        for s in (-1, 1): p = _ke_torso([(s * a, c)])[0]; t = s * (.95 if i == 0 else .35); u, w = (x - p[0]) * cos(t) + (z - p[1]) * sin(t), -(x - p[0]) * sin(t) + (z - p[1]) * cos(t); g = np.minimum(g, np.hypot(u / .60, w / 1.0) * .8 - .85)
    M.pelat(g, -.30, .6, .3, .05); return d, g
WARNA_PARU = ('#f2a6a2', '#ea9390', '#de7f80')
def _paru_potong(kiri, v=.04, b=1, cabang=True, W=None, warna_=WARNA_PARU, jarak=.5, T=None, g=(0, 0, 0)):
    """Satu paru-paru terbelah, tiap gelambir warnanya sedikit berbeda, dengan cabang bronkiolus dan gugus alveolus di mukanya. Mukanya di y = -0,55."""
    P = W or (PARU_KIRI if kiri else PARU_KANAN); lo, hi = np.min(P, 0) - .4, np.max(P, 0) + .4; M = Medan((lo[0], -.95, lo[1]), (hi[0], 1.1, hi[1]), v); x, z = M.xz(); G = _gelambir(x, z, kiri, W=W, g=g); [M.pelat(d, -.55, .9, .30, 0) for d in G]
    K = Kanvas.dari(M, 2, warna_[0]); X, Z = K.x, K.z; n = _desau(X, Z, 7, 4, 3); w = [warna_[0], warna_[2]] if kiri else warna_
    for d, c in zip(G, w): e = _besar(d, 2); K.cat(e - .05, _rgb(c) * (1 + .07 * n)[..., None], .04); K.garis(e + .03, '#a8484c', .05, .65); K.cat(np.abs(e + .16) - .05, '#fbd3c9', .05, .5)
    o = M.jadi(K.bahan('paru potong', .5, .25, .1), 2)
    if not cabang: return o, G, x, z
    d = np.minimum.reduce(G); T = T or _sasaran(d, x, z, b, jarak, .2, (-.60, -.50)); L, U = _cabang((1.02, -.52, 12.02) if kiri else (-.80, -.52, 12.12), (.8, 0, -.45) if kiri else (-.7, 0, -.6), None, T, .15, .032, b=b)
    _ranting(L, mat('bronkiolus', '#fdf0e2', .45, sss=.15, lapis=.3), 4); r = _acak(b); _butiran([(p.x + r.uniform(-.085, .085), p.y - .05 + r.uniform(-.05, .05), p.z + r.uniform(-.085, .085), .062) for p in U for _ in range(7)], mat('gugus alveolus', '#c74a57', .4, sss=.15, lapis=.4), bulat=2); return o, G, x, z
def _diafragma(datar=0., y0=-.75, y1=.7, tebal=.44, m=None, v=.045):
    """Lengkung otot di bawah paru-paru. datar = 0 santai (kubah tinggi), 1 berkontraksi (turun dan mendatar)."""
    A = lambda P, Q: [(a[0], a[1] + (b[1] - a[1]) * datar) for a, b in zip(P, Q)]; atas = A([(-3.62, 7.7), (-3.42, 8.45), (-2.85, 9.35), (-2.1, 9.88), (-1.4, 10.02), (-.6, 9.82), (.2, 9.55), (1.0, 9.42), (1.9, 9.32), (2.7, 8.88), (3.35, 8.1), (3.62, 7.4)], [(-3.72, 7.5), (-3.5, 7.95), (-2.85, 8.4), (-2.1, 8.68), (-1.4, 8.78), (-.6, 8.7), (.2, 8.55), (1.0, 8.5), (1.9, 8.42), (2.7, 8.15), (3.4, 7.72), (3.72, 7.2)])
    P = _kv(atas, 8, False); n = np.gradient(P, axis=0); n = np.stack([n[:, 1], -n[:, 0]], 1) / np.hypot(*n.T)[:, None]; t = tebal * (.55 + .45 * np.sin(np.linspace(0, pi, len(P))))[:, None]; Q = np.concatenate([P, (P + n * t)[::-1]]); lo, hi = Q.min(0) - .3, Q.max(0) + .3
    M = Medan((lo[0], y0 - .2, lo[1]), (hi[0], y1 + .2, hi[1]), v); x, z = M.xz(); d = _jarak2(Q, x, z); M.pelat(d, y0, y1, .09); K = Kanvas.dari(M, 2, '#c75f55'); X, Z = K.x, K.z; q = np.arctan2(X, Z - 4.5); K.A *= (1 + .10 * np.sin(q * 90 + 1.5 * _desau(X, Z, 2, 5)))[..., None]; e = _besar(d, 2); K.garis(e, '#8d3532', .06, .8); K.cat(np.abs(e + .13) - .035, '#e79a8a', .04, .6)
    return M.jadi(K.bahan('diafragma', .5, .3), 2)
def _trakea(z1=15.35, x1=-.38, m=None, mc=None):
    """Batang tenggorok sampai percabangan di (0; 12,8), lalu dua bronkus. Bronkus kanan lebih tegak dan lebih lebar."""
    m = m or mat('pipa napas', '#e2958c', .45, sss=.1, lapis=.3); mc = mc or mat('cincin napas', '#dbe7ee', .35, lapis=.4); y = -.62
    _pipa_bercincin([(0, y, 12.62), (.04, y, 13.4), (-.06, y, 14.3), (x1, y, z1)], [.27, .255, .25, .25], .20, m, mc, .062); _pipa_bercincin([(-.02, y, 12.85), (-.32, y, 12.52), (-.80, y + .05, 12.12)], [.22, .20, .185], .17, m, mc, .052); _pipa_bercincin([(.02, y, 12.85), (.42, y, 12.45), (1.04, y + .05, 12.02)], [.20, .175, .165], .17, m, mc, .050)
def _badan_potong(t=0., v=.05, leher=16.25, pinggang=6.5):
    """Badan tanpa kepala dan lengan dilihat dari depan, dadanya terbuka. t = 0 sesudah mengembuskan napas, 1 sesudah menarik napas (dada melebar). Mukanya di y = 0."""
    w = lambda P: [(a * (1 + .055 * t * max(0, min(1, (15.2 - b) / 2.5)) * max(0, min(1, (b - 6.8) / 2))), b + .22 * t * max(0, min(1, (b - 8) / 4)) * max(0, min(1, (15.6 - b) / 1.2))) for a, b in P]
    P = [(-1.38, leher), (-1.36, 15.7), (-1.6, 15.05), (-2.5, 14.5), (-3.5, 13.9), (-4.25, 13.15), (-4.55, 12.3), (-4.45, 11.3), (-4.2, 10.2), (-3.95, 9.1), (-3.78, 8.1), (-3.72, 7.3), (-3.70, pinggang + .35), (-3.35, pinggang + .04), (-1.8, pinggang), (0, pinggang)]; P = P + [(-a, b) for a, b in P[-2::-1]] + [(1.0, leher + .16), (0, leher + .18), (-1.0, leher + .16)]
    M = Medan((-5.1, -.4, pinggang - .4), (5.1, 1.5, leher + .6), v); x, z = M.xz(); luar = _jarak2(_kv(w(P), 7), x, z); D = _jarak2(_kv(w(RONGGA_DADA[:9] + [(-3.22, pinggang + .9), (-2.6, pinggang + .5), (0, pinggang + .46), (2.6, pinggang + .5), (3.22, pinggang + .9)] + RONGGA_DADA[14:]), 7), x, z); M.pelat(luar, 0, .9, .1); M.pelat(D, -3, .55, .4, .02, 'kurang')
    K = Kanvas.dari(M, 2, '#f0b29d'); X, Z = K.x, K.z; K.A *= (1 + .05 * _desau(X, Z, 4, 1))[..., None]; e = _besar(luar, 2); K.cat(-(e + .13), '#e0ab82', .02); K.garis(e + .13, '#f8d9b4', .03, .7); d = _besar(D, 2); K.cat(d, '#fbe9da', .02); K.garis(d, '#d58a78', .035, .6); return M.jadi(K.bahan('badan potong', .45, .3), 2)
def n8_torso_napas():
    """Saluran napas lengkap, 360 x 400 satuan SVG. Kepala dari samping (hidung di kiri), dada dari depan (kanan gambar = kiri pemilik tubuh). x_svg = 180 + 23,5 x; y_svg = 200 - 23,5 (z - 14,53).
    Hidung (124; 108), faring (180; 120), epiglotis (165; 135), pita suara (169; 160), trakea (178; 215), percabangan (180; 242), bronkus kanan (161; 257), bronkus kiri (204; 259), puncak diafragma (147; 306) dan (225; 322).
    Paru-paru kanan tiga gelambir x 100-164, kiri dua gelambir x 196-260, y 185-350. Kosong untuk label: x < 70 dan x > 290, juga kiri dan kanan kepala (x < 115, x > 245, y < 190).
    Jalan udara 124,108 131,98 146,95 166,101 178,113 179,130 173,150 169,160 170,180 178,215 180,240 161,257"""
    s = 2.35; o = _leher(False, True); o.scale = (.185,) * 3; o.location = (-1.2 * .185, 0, 17.55)
    with Kumpul() as g: _paru_potong(False, b=2); _paru_potong(True, b=5); _diafragma(); _trakea()
    induk([o, *g.isi], (0, 0, -14.53 * s), (0, 0, 0), s); _studio(); kamera_datar(40, 0, (0, 0, 0)); return dict(tembus=True)
def _rusuk(t=0., m=None, mc=None):
    """Tulang rusuk 1-10, tulang rawannya, dan tulang dada dari depan. t = 1: terangkat dan melebar."""
    m = m or mat('tulang rusuk', '#f6ead0', .5, sss=.15, lapis=.25); mc = mc or mat('rawan rusuk', '#c9dfec', .4, sss=.1, lapis=.3); nd = .26 * t; L, C, atas_ = [], [], {}
    X = [1.5, 2.3, 2.85, 3.2, 3.42, 3.54, 3.58, 3.52, 3.36, 3.1]; ZL = [14.72, 14.22, 13.6, 12.85, 12.05, 11.25, 10.45, 9.7, 9.0, 8.4]; XA = [.8, 1.05, 1.25, 1.45, 1.7, 2.0, 2.35, 2.62, 2.80, 2.86]; ZA = [14.4, 13.25, 12.5, 11.75, 11.0, 10.3, 9.7, 9.12, 8.55, 8.02]; ZS = [14.25, 13.35, 12.8, 12.25, 11.75, 11.35, 11.0, 0, 0, 0]
    for i in range(10):
        k = 1 + .075 * t; a = .50 * t * min(1, .35 + .12 * i); l = .30 * t * min(1, .3 + .12 * i); zl, za = ZL[i] + l, ZA[i] + a
        for s in (-1, 1):
            P = [(s * X[i] * k * .97, .45, zl + .10), (s * X[i] * k, .05, zl), (s * (X[i] * k * .93), -.62, zl - (zl - za) * .45), (s * (XA[i] + (X[i] * k - XA[i]) * .45), -1.08, zl - (zl - za) * .82), (s * XA[i], -1.22, za)]; L.append([(tuple(p), .135) for p in _kv(P, 5, False)])
            if ZS[i]: b = ZS[i] + nd; q = [(s * XA[i], -1.22, za), (s * (XA[i] * .72 + .1), -1.27, za + (b - za) * .22 - .02), (s * .42, -1.30, b - .03), (s * .26, -1.30, b)]
            else: e = atas_[s]; q = [(s * XA[i], -1.22, za), (s * (XA[i] - .20), -1.24, za + .07), (s * (abs(e[0]) + .10), -1.22, e[2] - .22), (e[0], -1.17, e[2])]
            q = _kv(q, 5, False); atas_[s] = q[7 if ZS[i] else 9]; C.append([(tuple(p), .115) for p in q])
    _ranting(L, m, 5); _ranting(C, mc, 5); z0 = nd; M = Medan((-.8, -1.7, 9.5), (.8, -.9, 15.3), .04); x, z = M.xz()
    d = _jarak2(_kv([(0, 14.55 + z0), (.34, 14.68 + z0), (.62, 14.42 + z0), (.46, 13.75 + z0), (.27, 13.35 + z0), (.33, 12.6 + z0), (.40, 11.6 + z0), (.32, 10.95 + z0), (.13, 10.65 + z0), (.10, 10.1 + z0), (0, 9.92 + z0), (-.10, 10.1 + z0), (-.13, 10.65 + z0), (-.32, 10.95 + z0), (-.40, 11.6 + z0), (-.33, 12.6 + z0), (-.27, 13.35 + z0), (-.46, 13.75 + z0), (-.62, 14.42 + z0), (-.34, 14.68 + z0)], 6), x, z); M.pelat(d, -1.46, -1.16, .12); M.jadi(m, 2)
def _paru_napas(t):
    """Garis tepi kedua paru-paru saat t = 0 (embus) sampai 1 (tarik): dasarnya turun mengikuti diafragma dan sisinya melebar."""
    w = lambda P: [(a * (1 + .05 * t * max(0, min(1, (14.5 - b) / 2))), b - (1.22 * t * max(0, min(1, (11.8 - b) / 1.7)))) for a, b in P]; return w(PARU_KANAN), w(PARU_KIRI)
def n8_torso_rusuk():
    """Dada dari depan, 360 x 270 satuan SVG, dua sikap: kiri (tengah x = 90) sesudah menarik napas, kanan (tengah x = 270) sesudah mengembuskan. Bedanya sedikit dilebihkan.
    Ujung atas trakea y = 43; tulang dada y 72-154. Puncak diafragma: tarik (66; 178) dan (123; 184), embus (246; 156) dan (303; 168). Tepi rusuk di y = 149: tarik x 24 dan 156, embus x 208 dan 332.
    Kosong untuk tulisan: y < 40 dan y > 220."""
    X = _kotak_sel(2, 18); s = 1.72
    for x, t in zip(X, (1, 0)):
        with Kumpul() as g:
            _badan_potong(t); a, b = _paru_napas(t); [_paru_potong(k, .04, cabang=False, W=w, g=(-.12 * t, -.45 * t, -1.2 * t)) for k, w in ((False, a), (True, b))]; _trakea(16.6, 0); _diafragma(t, -.5, .5); _rusuk(t)
        induk(g.isi, (x, 0, -11.2 * s - .1), (0, 0, 0), s)
    _studio(); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- alveolus dan sel darah ----------
def _warnai(o, fn, m):
    """Mengganti kurva atau jala menjadi jala yang warnanya menurut letak titiknya di dunia: fn(P) -> sRGB n x 3."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); me.transform(o.matrix_world); bpy.data.objects.remove(o, do_unlink=True); P = np.empty(3 * len(me.vertices), 'f4'); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3)
    [me.color_attributes.remove(a) for a in list(me.color_attributes)]; a = me.color_attributes.new('warna', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.concatenate([_lin(fn(P)), np.ones((len(P), 1))], 1).astype('f4').ravel()); me.materials.clear(); me.shade_smooth(); q = bpy.data.objects.new('berwarna', me); kol.objects.link(q); me.materials.append(m); return q
DARAH = ['#5f1b29', '#a02730', '#dc3028']   # sedikit oksigen, tengah, banyak oksigen
def _warna_darah(t): return _ramp(np.clip(t, 0, 1), [(0, DARAH[0]), (.5, DARAH[1]), (1, DARAH[2])])
def _sel_darah(P, n, r, m, seg=40):
    """Sel darah merah: cakram yang cekung di kedua sisinya. n = arah sumbunya."""
    f = lambda q: .5 * max(0, 1 - q * q) ** .5 * (.207 + 2.003 * q * q - 1.123 * q ** 4); Q = [q / 14 for q in range(15)]; Q = [sin(q * pi / 2) for q in Q]; o = bubut([(q * r, -f(q) * r * 1.15) for q in Q] + [(q * r, f(q) * r * 1.15) for q in Q[-2::-1]], m, tuple(P), seg=seg, sudut=0); o.rotation_euler = Vector(n).to_track_quat('Z', 'Y').to_euler(); return o
def _jaring(P, r, b=1, bagian=1, acak=.16, buka=lambda p: True):
    """Jaring pembuluh di permukaan bola berpusat P: segi enam dari kebalikan bola segi dua puluh. Hasilnya daftar jalur."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=bagian + 1, radius=1, matrix=Euler((b * 1.3, b * 2.1, b * .7)).to_matrix().to_4x4()); bm.faces.ensure_lookup_table(); a = _acak(b); C = []
    for f in bm.faces: c = f.calc_center_median().normalized(); C.append((c + Vector([a.uniform(-acak, acak) for _ in range(3)])).normalized())
    H = {}
    for e in bm.edges:
        i, j = [f.index for f in e.link_faces]; p, q = C[i], C[j]; w = Vector([a.uniform(-.05, .05) for _ in range(3)]); L = [Vector(P) + ((p.lerp(q, s) + w * 4 * s * (1 - s)).normalized()) * r for s in (0, .25, .5, .75, 1)]
        if all(buka(v) for v in L): H[i, j] = [tuple(v) for v in L]
    bm.free()
    while True:   # ujung yang menggantung dibuang
        n = {}; [n.__setitem__(k, n.get(k, 0) + 1) for e in H for k in e]; s = [e for e in H if min(n[e[0]], n[e[1]]) < 2]
        if not s: return list(H.values())
        for e in s: H.pop(e)
def _alveolus_belah(sel=True):
    """Gugus alveolus, bronkiolus, dan satu alveolus terbelah bersama kapilernya. sel: sel darah merah di dalam kapilernya ikut digambar."""
    C = (2., 0., -1.); r0, r1, rs, rk = 5.6, 6.05, 7.25, 1.2; A0, A1 = -95, 30; rad_ = lambda d: d * pi / 180; busur = lambda a, b, n, y=0: [(C[0] + rs * cos(rad_(a + (b - a) * i / n)), y, C[2] + rs * sin(rad_(a + (b - a) * i / n))) for i in range(n + 1)]
    utuh = [(-7.4, .7, .4, 3.7), (-5.9, 1.5, -5.3, 3.5), (-11.6, 1.6, 4.4, 3.1), (-1.2, 1.2, 8.0, 3.5), (4.6, 2.6, 8.3, 3.1), (-11.9, 2.8, -2.2, 3.0)]
    napas = [(-19, .2, 14.4), (-15.4, .2, 12.2), (-11.6, .2, 9.9), (-8.4, .1, 7.6), (-5.4, 0, 5.2), (-3.2, 0, 3.4)]
    # gugus alveolus yang utuh
    M = Medan((-16, -3.8, -10), (9, 6.4, 12.6), .11); [M.elips((x, y, z), q, .7) for x, y, z, q in utuh]; [M.tabung([(-6.2, .8, 5.8), (x, y, z)], 1.5, .8) for x, y, z, q in utuh[:4]]; M.pakai(lambda x, y, z: np.sqrt((x - C[0]) ** 2 + y * y + (z - C[2]) ** 2) - r1 - .05, .3, 'kurang'); M.tabung([(-8.4, .1, 7.6), (-5.4, 0, 5.2), (-1, 0, 1.6)], 1.85, 0, 'kurang');
    M.jadi(mat('alveolus utuh', '#f2aca2', .42, sss=.25, lapis=.4, benjol=.12, frek=2.2, jarak=.05), 2)
    # bronkiolus: utuh di pangkalnya, lalu dibelah sampai masuk ke alveolus
    otot = mat('otot polos', '#d27a70', .5, lapis=.25); P = _kv(napas[:4], 6, False)
    H = []
    for i in range(2, 17, 2):
        p = Vector(P[i]); d = (Vector(P[i + 1]) - Vector(P[i - 1])).normalized(); u = d.cross(Vector((0, 1, 0))).normalized(); v = d.cross(u); H.append([tuple(p + (u * cos(a) + v * sin(a)) * 1.96 + d * .28 * sin(a)) for a in [2 * pi * k / 18 for k in range(18)]])
    _banyak_pipa(H, .20, otot, True, 4)
    M = Medan((-19.5, -2.2, -10.4), (11.4, 7.2, 16), .085); M.elips(C, r1); M.tabung(_kv(napas, 6, False), 1.86, .5); M.tabung(busur(A0, A1, 60), rk + .28, .25); M.elips(C, r0, 0, 'kurang'); M.tabung([tuple(p) for p in _kv(napas, 6, False)] + [(-1.4, 0, 1.9)], 1.5, .35, 'kurang'); M.tabung(busur(A0 - 20, A1 + 20, 60), rk, 0, 'kurang', .6); M.pakai(lambda x, y, z: np.maximum(y, -((x + 8.7) * .8 - (z - 7.75) * .6)), 0, 'kurang')
    x, z = M.xz(); K = Kanvas.dari(M, 2, '#f7cabd'); X, Z = K.x, K.z; q = np.hypot(X - C[0], Z - C[2]); a = np.degrees(np.arctan2(Z - C[2], X - C[0])); n = _desau(X, Z, .8, 2); K.A *= (1 + .03 * n)[..., None]
    s = np.clip((a - A0) / (A1 - A0), 0, 1); lk = (a > A0 - 22) & (a < A1 + 22); K.cat(np.where(lk, np.abs(q - rs) - rk - .30, 9), '#c9605e', .03); K.cat(np.where(lk, np.abs(q - rs) - rk, 9), _warna_darah(s) * .42 + np.array([.97, .68, .60]) * .58, .03); K.cat(np.abs(q - (r0 + r1) / 2) - .225, '#f3b3a3', .02); K.garis(q - (r0 + .22), '#a8484c', .035, .8); K.garis(q - r0, '#d98275', .05, .6)
    d2 = _garis2(_kv(napas, 6, False)[:, [0, 2]], X, Z, 3.); u = (X + 8.7) * .8 - (Z - 7.75) * .6; K.cat(np.where((q > r1) & (u > 0), np.abs(d2 - 1.68) - .18, 9), '#dc8a7d', .03); K.cat(u, _rgb('#eeb0a2') * (1 + .03 * n)[..., None], .02)
    M.jadi(K.bahan('alveolus belah', .32, .5, .12), 2)
    # sel darah di dalam kapiler
    r = _acak(9)
    for i, d in enumerate(np.linspace(A0 + 3, A1 - 4, 11) if sel else ()): p = (C[0] + (rs + r.uniform(-.14, .14)) * cos(rad_(d)), -.05 + r.uniform(-.1, .2), C[2] + (rs + r.uniform(-.14, .14)) * sin(rad_(d))); t = (-sin(rad_(d)), 0, cos(rad_(d))); n_ = Vector((t[0] * .45 + r.uniform(-.5, .5), -1 + r.uniform(0, .3), t[2] * .45 + r.uniform(-.5, .5))); w = _warna_darah(np.array([(i + .2) / 10]))[0]; _sel_darah(p, n_, .96, mat('sel darah%d' % i, '#' + ''.join('%02x' % int(c * 255) for c in w), .35, sss=.15, lapis=.45))
    # pembuluh: datang dari kiri bawah (sedikit oksigen), pergi ke kanan atas (banyak oksigen)
    bd = _mw('pembuluh', .38, lapis=.45, sss=.15); warna_ = lambda P: _warna_darah((P[:, 0] * .55 + P[:, 2] * .62 + 7.5) / 13.5)
    def _pembuluh(P, r, t): _warnai(_ranting([[(p, q) for p, q in zip(_kv(P, 6, False), np.interp(np.linspace(0, 1, (len(P) - 1) * 6 + 1), np.linspace(0, 1, len(r)), r))]], None, 8), lambda P: _warna_darah(P[:, 0] * 0 + t), bd)
    _pembuluh([(-19, .4, -11.3), (-13, .4, -11.1), (-7.4, .3, -10.4), (-3.4, .1, -9.1), (-.8, 0, -8.4)] + busur(A0, A0 + 5, 1), [1.25, 1.35, 1.49], 0); _pembuluh(busur(A1 - 5, A1, 1) + [(7.55, 0, 4.9), (8.1, .1, 7.3), (10.2, .3, 9.8), (13.6, .4, 11.2), (19, .4, 11.8)], [1.49, 1.35, 1.25], 1)
    H = []
    for i, (x, y, z, q) in enumerate(utuh):
        lain = [u for j, u in enumerate(utuh) if j != i]; buka = lambda p, lain=lain: p.y < 1.6 and all((p - Vector(u[:3])).length > u[3] - .05 for u in lain) and math.hypot(p.x - C[0], p.z - C[2]) > r1 + .3 and min(math.hypot(p.x - a, p.z - b) for a, _, b in _kv(napas, 6, False)) > 1.7; H += _jaring((x, y, z), q + .08, i + 2, 1, .10, buka)
    simpul = [Vector(p) for L in H for p in (L[0], L[-1])]; _warnai(_banyak_pipa(H, .27, None, False, 3), warna_, bd)
    for k, (t, y) in enumerate(((0, -1.35), (1, -1.0))):   # sepasang pembuluh yang menyertai bronkiolus
        P = _kv(napas[:4], 6, False); u = [(-.62, -.78), (.62, .78)][k]; L = [(p[0] + u[0] * 1.9, y, p[2] + u[1] * 1.9) for p in P[:-2]]; e = min(simpul, key=lambda p: (p - Vector((-8.3, -3.2, 2.6) if k == 0 else (-3.0, -1.9, 9.6))).length); L += [(-9.6, -1.9, 4.6)] if k == 0 else [(-5.2, -1.0, 9.9)]; L += [tuple(e + Vector((-.35, -.35, .55) if k == 0 else (-.7, -.25, .1))), tuple(e)]; _pembuluh(L, [.62, .58, .5, .27], t)
def n8_alveolus():
    """Gugus alveolus di ujung bronkiolus, 360 x 250 satuan SVG. Satu alveolus dan kapilernya dibelah tepat di tengah. x_svg = 180 + 10 x, y_svg = 125 - 10 z.
    Rongga alveolus: lingkaran berpusat (200; 135) jari-jari 56. Dinding pemisah: jari-jari 56 sampai 60,5. Kapiler terbelah: jari-jari 60,5 sampai 84,5 (tengahnya 72,5) dari (194; 207) lewat bawah dan kanan ke (263; 99), berisi 11 sel darah merah gelap ke merah terang.
      tengah kapiler: M194,207 A72.5,72.5 0 0 0 263,99
    Darah datang (sedikit oksigen) -10,238 50,236 106,229 146,216 172,209; darah pergi (banyak oksigen) 256,76 261,52 282,27 316,13 370,7.
    Udara lewat bronkiolus 26,3 64,26 96,49 126,73 148,91 166,106 200,135. Kosong untuk tulisan: x > 292 dengan y > 40, dan sudut kanan bawah (x > 250, y > 215)."""
    _alveolus_belah(); _studio(2.3, .65); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)
def n8_tukar_paru():
    """Bagian kanan n8_alveolus diperbesar 1,6 kali, 360 x 288 satuan SVG, kapilernya tanpa sel darah (digambar kode). x_svg = 80 + 16 x, y_svg = 112 - 16 z.
    Rongga alveolus: lingkaran berpusat (112; 128) jari-jari 89,6; dinding pemisah sampai jari-jari 96,8; kapiler sampai jari-jari 135 (tengahnya 116), terbuka dari sudut -90 sampai 25 derajat."""
    _alveolus_belah(False); _studio(2.3, .65); kamera_datar(22.5, 0, (6.25, 0, -2)); return dict(tembus=True)
def _serat_otot(cx, cz, r, y0, y1, arah, b=0, inti=(), dinding=False, w=('#eaa299', '#d9807a', '#a94f4a')):
    """Satu serat otot yang memanjang ke belakang (y) dan bergeser `arah` = (x, z) tiap satuan: sisinya bergaris melintang, muka depannya terpotong datar di y0 dan memperlihatkan berkas serabutnya.
    inti: sudut (derajat) letak inti sel di tepinya. dinding: tepinya digambar sebagai dinding pemisah setebal .45."""
    ax, az = arah; Y = np.linspace(y0, y1, int((y1 - y0) / .06) + 1); A = np.linspace(0, 2 * pi, 120, endpoint=False); G = 1 + .012 * np.sin(5 * A + b)
    P = np.stack([(cx + ax * (Y - y0))[:, None] + r * np.cos(A) * G, np.repeat(Y[:, None], 120, 1), (cz + az * (Y - y0))[:, None] + r * np.sin(A) * G], -1).reshape(-1, 3); n = len(Y); I = np.arange((n - 1) * 120); J = I + 1 - 120 * (I % 120 == 119)
    def belang(P): t = (P[:, 1] - y0) / .74; t = t - np.floor(t); return _ramp(np.where(t < .5, t, 1 - t) * 2, [(0, w[2]), (.28, w[1]), (.62, w[0]), (1, w[0])])
    _jala_np('serat', P, np.stack([I, J, J + 120, I + 120], 1), _mw('sisi serat otot', .40, lapis=.45, sss=.15), 0, belang)
    M = Medan((cx - r - .3, y0 - .4, cz - r - .3), (cx + r + .3, y0 + .5, cz + r + .3), .075); M.pakai(lambda x, y, z: np.maximum(np.sqrt((x - cx) ** 2 + (z - cz) ** 2) - r, np.abs(y - y0 - .15) - .15) + 0 * y, .06)
    K = Kanvas.dari(M, 3, w[0]); X, Z = K.x, K.z; q = np.hypot(X - cx, Z - cz); u, v = X - cx + .16 * _desau(X, Z, .45, b + 1), Z - cz + .16 * _desau(X, Z, .45, b + 5); a = .92; h = a * .866; t = lambda ox, oz: np.hypot(u - ox - a * np.round((u - ox) / a), v - oz - 2 * h * np.round((v - oz) / (2 * h))); d = np.minimum(t(0, 0), t(a / 2, h)); dalam = r - (.45 if dinding else .14)
    K.A *= (1 + .035 * _desau(X, Z, .7, b))[..., None]; K.cat(np.maximum(d - .385, q - dalam + .42), w[1], .05, .62); K.garis(np.where(q < dalam - .36, d - .40, 9), w[2], .045, .35)
    rr = _acak(b + 3)
    for i in range(30):   # mitokondria di tepi serat, tempat oksigen dipakai
        s_ = rr.uniform(0, 2 * pi); k = dalam - rr.uniform(.30, 1.1); p, c = (cx + k * cos(s_), cz + k * sin(s_)), s_ + pi / 2 + rr.uniform(-.5, .5); g, e = (X - p[0]) * cos(c) + (Z - p[1]) * sin(c), -(X - p[0]) * sin(c) + (Z - p[1]) * cos(c); K.cat((np.sqrt((g / .23) ** 2 + (e / .11) ** 2) - 1) * .11, '#d1663f', .03, .85)
    for g_ in inti: s_ = g_ * pi / 180; k = dalam - .34; g, e = -(X - cx) * sin(s_) + (Z - cz) * cos(s_), (X - cx) * cos(s_) + (Z - cz) * sin(s_) - k; e = e + .06 * g * g; z_ = (np.sqrt((g / .92) ** 2 + (e / .27) ** 2) - 1) * .27; K.cat(z_, '#8a6bab', .03); K.garis(z_, '#5d4480', .05, .6)
    if dinding: K.cat(np.abs(q - (r - .225)) - .225, '#f3b3a3', .02); K.garis(q - (r - .23), '#a8484c', .035, .8); K.garis(q - (r - .45), '#d98275', .05, .6)
    else: K.garis(q - r + .07, w[2], .07, .7)
    M.jadi(K.bahan('muka serat otot%d' % b, .36, .45, .12), 2)
def n8_tukar_otot():
    """Satu serat otot kaki yang terpotong melintang dan kapiler yang memeluknya, 360 x 288 satuan SVG, letaknya persis sama dengan n8_tukar_paru: muka serat berpusat (112; 128) jari-jari 89,6, dinding pemisah sampai 96,8, kapiler sampai 135.
    Darah datang dari kiri bawah (banyak oksigen, merah terang) dan pergi ke kanan atas (sedikit oksigen, merah gelap). Kapilernya tanpa sel darah (digambar kode)."""
    C = (2., 0., -1.); r0, r1, rs, rk = 5.6, 6.05, 7.25, 1.2; A0, A1 = -95, 30; rad_ = lambda d: d * pi / 180; busur = lambda a, b, n, y=0: [(C[0] + rs * cos(rad_(a + (b - a) * i / n)), y, C[2] + rs * sin(rad_(a + (b - a) * i / n))) for i in range(n + 1)]; arah = (-.60, .46)
    _serat_otot(C[0], C[2], r1, -.15, 15, arah, 1, (150, 205, 68), True)
    for i, (a, d, r, y0) in enumerate(((98, 12.75, 5.9, 1.4), (158, 12.7, 5.8, .8), (214, 12.9, 5.9, 2.6), (62, 19.5, 5.9, 5.0))): _serat_otot(C[0] + d * cos(rad_(a)), C[2] + d * sin(rad_(a)), r, y0, y0 + 14, arah, i + 2, (a + 170, a - 80), False, ('#dd938a', '#c9716a', '#984640'))
    M = Medan((-3.4, -.4, -10.6), (11.4, 2.6, 6.6), .085); M.tabung(busur(A0, A1, 60), rk + .28, 0); M.tabung(busur(A0 - 20, A1 + 20, 60), rk, 0, 'kurang', .6); M.pakai(lambda x, y, z: y + 0 * x + 0 * z, 0, 'kurang')
    K = Kanvas.dari(M, 2, '#f3b3a3'); X, Z = K.x, K.z; q = np.hypot(X - C[0], Z - C[2]); a = np.degrees(np.arctan2(Z - C[2], X - C[0])); s = 1 - np.clip((a - A0) / (A1 - A0), 0, 1); K.cat(np.abs(q - rs) - rk - .30, '#c9605e', .03); K.cat(np.abs(q - rs) - rk, _warna_darah(s) * .42 + np.array([.97, .68, .60]) * .58, .03); M.jadi(K.bahan('kapiler belah', .32, .5, .12), 2)
    bd = _mw('pembuluh', .38, lapis=.45, sss=.15)
    for P, r, t in (([(-19, .4, -11.3), (-13, .4, -11.1), (-7.4, .3, -10.4), (-3.4, .1, -9.1), (-.8, 0, -8.4)] + busur(A0, A0 + 5, 1), [1.25, 1.35, 1.49], 1), (busur(A1 - 5, A1, 1) + [(7.55, 0, 4.9), (8.1, .1, 7.3), (10.2, .3, 9.8), (13.6, .4, 11.2), (19, .4, 11.8)], [1.49, 1.35, 1.25], 0)):
        _warnai(_ranting([[(p, q) for p, q in zip(_kv(P, 6, False), np.interp(np.linspace(0, 1, (len(P) - 1) * 6 + 1), np.linspace(0, 1, len(r)), r))]], None, 8), lambda Q, t=t: _warna_darah(Q[:, 0] * 0 + t), bd)
    _studio(2.3, .65); kamera_datar(22.5, 0, (6.25, 0, -2)); return dict(tembus=True)
def n8_sel_darah():
    """Tiga sel darah merah cekung di kedua sisinya, 300 x 150 satuan SVG: pusatnya (54; 74), (152; 77), dan (249; 74), jari-jari 45,5. Yang kiri dari depan, yang tengah miring (x 111-193, y 36-118), yang kanan hampir dari samping (x 220-278)."""
    m = mat('sel darah merah', '#d32d28', .32, sss=.25, lapis=.5)
    for x, z, n in ((-9.6, .1, (-.22, -1, .16)), (.2, -.2, (.52, -.62, .58)), (9.9, .1, (.93, -.34, .22))): _sel_darah((x, 0, z), n, 4.55, m, 96)
    _studio(2.3, .6); kamera_datar(30, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- ginjal ----------
# Satuan ginjal: panjangnya 22 (11 cm, 1 satuan = 0,5 cm), pusatnya di titik nol, cekungannya (hilum) ke kanan gambar, seperti ginjal kanan pemilik tubuh dilihat dari depan.
GINJAL = [(1.2, 11.0), (-1.2, 10.75), (-3.4, 9.3), (-4.9, 6.9), (-5.75, 3.7), (-5.95, .2), (-5.6, -3.5), (-4.6, -6.9), (-3.0, -9.4), (-.9, -10.8), (1.3, -10.9), (3.2, -9.9), (4.4, -8.1), (4.65, -6.0), (4.1, -4.1), (3.2, -2.5), (2.75, -.8), (2.75, .9), (3.25, 2.5), (4.2, 4.1), (4.85, 6.0), (4.6, 8.3), (3.2, 10.2)]
def _bentuk_ginjal(M, tebal=3.3, d=None):
    """Badan ginjal: garis tepinya GINJAL, penampangnya lonjong setebal 2 x tebal."""
    x, z = M.xz(); d = _jarak2(_kv(GINJAL, 7), x, z, 6.); y = M.S[1][None, :, None]; R = 5.2; a = np.maximum(d + R, 0)[:, None, :]; e = np.sqrt(a * a + (y * R / tebal) ** 2) - R; M.D = _hm(M.D, e, 0); return d
AR, VN, PK_ = '#c5322c', '#34679f', '#f0cf8f'   # arteri, vena, pelvis dan ureter
def _pembuluh_ginjal(s=1, jauh=9.5, ureter=-15.5, y=0., belah=False):
    """Vena di depan, arteri di belakang atasnya, ureter keluar paling belakang lalu turun."""
    a, v, u = mat('arteri ginjal', AR, .35, lapis=.5, sss=.1), mat('vena ginjal', VN, .35, lapis=.5, sss=.1), mat('ureter', PK_, .42, lapis=.35, sss=.15); L = lambda P, r: [(tuple(p), q) for p, q in zip(_kv(P, 6, False), np.interp(np.linspace(0, 1, (len(P) - 1) * 6 + 1), np.linspace(0, 1, len(r)), r))]
    _ranting([L([(jauh, y + .6, 2.6), (6.5, y + .5, 2.3), (4.6, y + .3, 1.9), (2.2, y + .2, 2.7), (.8, y + .2, 3.4)], [.78, .78, .74, .5, .4]), L([(5.0, y + .4, 1.95), (3.6, y + .3, 1.2), (1.6, y + .2, .3)], [.55, .5, .4])], a, 8)
    _ranting([L([(jauh, y - .5, .2), (6.6, y - .5, .1), (4.8, y - .6, -.2), (2.6, y - .4, -1.3), (1.0, y - .2, -2.0)], [1.05, 1.02, .95, .62, .45]), L([(5.6, y - .5, 0), (3.9, y - .5, .7), (2.0, y - .3, 1.3)], [.72, .62, .45])], v, 8)
    _ranting([L([(1.2, y + .9, -.9), (3.4, y + 1.0, -1.6), (5.0, y + .9, -3.2), (5.5, y + .8, -6), (5.55, y + .7, -10), (5.3, y + .6, ureter)], [1.3, 1.25, .95, .66, .56, .54])], u, 8)
def _ginjal_utuh(**w):
    M = Medan((-6.8, -4.2, -11.9), (6.2, 4.2, 12), .12); _bentuk_ginjal(M); M.elips((3.6, 0, .1), (2.4, 1.5, 3.0), 1.4, 'kurang'); m = mat('ginjal', '#a9473c', .36, sss=.12, lapis=.45, benjol=.10, frek=1.6, jarak=.05, ragam=.14, gelap='#97392f', frek2=.5); M.jadi(m, 3); _pembuluh_ginjal(**w)
PIRAMIDA = [((1.75, 5.5), (2.35, 8.35), 1.35), ((.45, 5.05), (-1.0, 8.15), 1.45), ((-.75, 3.2), (-3.3, 5.45), 1.55), ((-1.15, 1.0), (-3.8, 1.85), 1.5), ((-1.15, -1.45), (-3.8, -2.0), 1.5), ((-.6, -3.7), (-3.05, -5.55), 1.5), ((.55, -5.35), (-.75, -8.15), 1.45), ((1.8, -5.6), (2.2, -8.4), 1.3)]   # ujung (papila), tengah alas, setengah lebar alas
SALURAN = [([(3.0, -.7), (1.75, 1.5), (1.05, 3.5)], [1.0, .72, .55]), ([(3.0, -.8), (1.8, -2.5), (1.15, -4.0)], [1.0, .72, .55]), ([(2.8, -.7), (1.2, -.35), (.15, -.2)], [1.0, .7, .5]), ([(1.05, 3.5), (1.5, 4.4), (1.72, 5.35)], [.45, .42, .78]), ([(1.05, 3.5), (.75, 4.2), (.48, 4.9)], [.45, .42, .78]), ([(1.2, 3.0), (.3, 3.05), (-.62, 3.12)], [.45, .42, .78]), ([(.2, -.1), (-.4, .55), (-1.0, .95)], [.45, .42, .78]), ([(.2, -.2), (-.4, -.95), (-1.0, -1.42)], [.45, .42, .78]), ([(1.25, -3.6), (.35, -3.6), (-.48, -3.65)], [.45, .42, .78]), ([(1.15, -4.0), (.85, -4.6), (.6, -5.2)], [.45, .42, .78]), ([(1.15, -4.0), (1.55, -4.7), (1.78, -5.45)], [.45, .42, .78])]
PELVIS = ([(2.6, -.65), (3.6, -1.1), (4.75, -2.35), (5.35, -4.6), (5.55, -8), (5.5, -12), (5.3, -15.6)], [1.35, 1.2, .82, .56, .5, .48, .48])
def _ginjal_belah(v=.085, jauh=9.5, pembuluh=True):
    """Ginjal terbelah membujur: korteks, piramida medula, papila, kaliks, pelvis, dan ureter. Muka potongannya di y = 0; saluran urinenya terbuka."""
    M = Medan((-6.8, -.8, -16), (6.9, 3.7, 12), v); luar = _bentuk_ginjal(M, 3.0); x, z = M.xz(); L = lambda P: _kv(P, 6, False); R = lambda P, r, t=0: np.interp(np.linspace(0, 1, (len(P) - 1) * 6 + 1), np.linspace(0, 1, len(r)), r) + t; T3 = lambda P: [(a, 0, b) for a, b in L(P)]
    sinus = _jarak2(_kv([(2.6, 5.9), (1.0, 5.75), (-.4, 4.6), (-1.35, 2.6), (-1.6, .6), (-1.6, -1.4), (-1.2, -3.4), (-.1, -5.2), (1.2, -6.0), (2.7, -5.9), (3.0, -4.4), (3.6, -2.6), (4.4, 0), (3.7, 2.6), (3.1, 4.4)], 6), x, z); M.pelat(sinus, -3, 1.1, .5, .05, 'kurang')
    semua = SALURAN + [PELVIS]; [M.tabung(T3(P), list(R(P, r, .20)), .12) for P, r in semua]
    M.pelat(sinus, .22, 1.8, .2, .1); M.pakai(lambda x, y, z: np.maximum(y, -np.maximum(z + 4.6, 4.78 - x)), 0, 'kurang')
    for P, r in semua: M.tabung(T3(P)[:26], list(R(P, r))[:26], .05, 'kurang')
    pir = []
    for A, B, w in PIRAMIDA:
        A, B = np.array(A), np.array(B); u = (B - A) / np.hypot(*(B - A)); q = np.array([-u[1], u[0]]); H = np.hypot(*(B - A)); d = _jarak2(_kv([A + q * .30 + u * .1, A + u * H * .5 + q * w * .60, B + q * w * .93 - u * .12, B + q * w * .5 + u * .28, B + u * .36, B - q * w * .5 + u * .28, B - q * w * .93 - u * .12, A + u * H * .5 - q * w * .60, A - q * .30 + u * .1], 6), x, z); pir.append((d, A, u, q, w, H)); M.pelat(d, -.24, .8, .30, .06)
    K = Kanvas.dari(M, 3, '#c4604c'); X, Z = K.x, K.z; B3 = lambda d: _besar(d, 3); n = _desau(X, Z, 1.4, 4); K.A *= (1 + .07 * n + .05 * _desau(X, Z, 7, 6, 2))[..., None]; e = B3(luar)
    r = _acak(8); bt = np.full(X.shape, 9., 'f4')   # bintik glomerulus di korteks
    for i, (a, _, b) in enumerate(_sasaran(np.maximum(luar + .25, -(luar + 2.0)), x, z, 3, .52, .1)): I = slice(max(0, int((a - .4 - K.b[0]) * 3 / v)), int((a + .4 - K.b[0]) * 3 / v)); J = slice(max(0, int((b - .4 - K.b[2]) * 3 / v)), int((b + .4 - K.b[2]) * 3 / v)); bt[I, J] = np.minimum(bt[I, J], np.hypot(X[I, J] - a, Z[I, J] - b) - r.uniform(.07, .12))
    K.cat(bt, '#9c3b34', .03, .8); K.cat(-(e + .20), '#e9b99a', .03); K.garis(e + .22, '#a04a3a', .05, .6)
    sn = B3(sinus); K.cat(sn, _rgb('#f4cd62') * (1 + .10 * _desau(X, Z, 3.2, 9))[..., None], .04); dl = np.minimum.reduce([_batang2(L(P), R(P, r), x, z) for P, r in semua]); dl = B3(dl); K.cat(dl - .20, '#fbeccb', .03); K.cat(dl, _ramp(np.clip(-dl / .9, 0, 1), [(0, '#e9bf7c'), (1, '#dba75c')]), .03); K.garis(dl - .20, '#b98a4a', .045, .6); K.cat(np.maximum(np.maximum(dl - .20, Z + 4.6), 4.78 - X), '#f0cf8f', .02)
    for d, A, u, q, w, H in pir:
        d = B3(d); t = ((X - A[0]) * u[0] + (Z - A[1]) * u[1]) / H; s = ((X - A[0]) * q[0] + (Z - A[1]) * q[1]) / np.maximum(.30 + t * w * .8, .2); K.cat(d, _ramp(np.clip(t, 0, 1), [(0, '#dc8f80'), (.30, '#b9524a'), (1, '#93322f')]) * (1 + .10 * np.sin(s * 19) + .03 * n)[..., None], .03); K.garis(d, '#6f2424', .06, .55)
    M.jadi(K.bahan('ginjal belah', .40, .35, .06), 2)
    if pembuluh:
        a, b = mat('arteri dalam', AR, .35, lapis=.5), mat('vena dalam', VN, .35, lapis=.5); G = lambda P, y, r: [((p[0], h, p[1]), q) for p, q, h in zip(L(P), R(P, r), R(P, y))]
        _ranting([G([(jauh, 2.6), (6.4, 2.4), (4.4, 2.15), (3.0, 2.5), (1.9, 2.35), (1.0, 2.2)], [-.2, -.25, -.3, -.2, .1, .7], [.72, .72, .64, .46, .38, .32]), G([(4.4, 2.15), (3.4, 3.1), (2.75, 4.3), (2.45, 5.1)], [-.3, -.2, .1, .7], [.46, .38, .32, .28])], a, 8); _ranting([G([(jauh, .55), (6.8, .45), (5.0, .5), (3.6, .95), (2.6, 1.05), (1.7, .95)], [-.45, -.5, -.55, -.45, 0, .7], [.95, .92, .80, .56, .46, .38])], b, 8)
        H = {0: [], 1: []}; taper = lambda P, r, q: [(p, r * (1 - q * i / (len(P) - 1))) for i, p in enumerate(P)]   # pembuluh halus di kolom antarpiramida, bercabang di sepanjang alas piramida
        for (A, B, w), (C_, D, e) in zip(PIRAMIDA, PIRAMIDA[1:]):
            A, B, C_, D = map(np.array, (A, B, C_, D)); p, q = (A + C_) / 2, (B + D) / 2; u = (q - p) / np.hypot(*(q - p)); n_ = np.array([-u[1], u[0]]); s = 1 if (B - D) @ n_ > 0 else -1; p = p + u * 1.15
            for i in (0, 1):
                g_ = n_ * (.14 if i else -.14); m_ = q + u * .45 + g_; c = p + g_; r_ = .115 if i else .10; H[i].append(taper([(c[0] - u[0] * .9, .35, c[1] - u[1] * .9), (c[0] - u[0] * .3, .02, c[1] - u[1] * .3), (c[0] + u[0] * .5, -.05, c[1] + u[1] * .5), (*(m_ - u * .8)[:1], -.05, (m_ - u * .8)[1]), (m_[0], -.05, m_[1])], r_, .1))
                for f in (-1, 1): H[i].append(taper([(k[0], y, k[1]) for k, y in ((m_ - u * .3, -.05), (m_ + u * .10 + n_ * f * .32, -.05), (m_ + u * .20 + n_ * f * .95, -.05), (m_ + u * .08 + n_ * f * 1.6, -.03), (m_ - u * .1 + n_ * f * 2.1, .10))], r_ * .92, .5))
        _ranting(H[0], a, 3); _ranting(H[1], b, 3)
def n8_ginjal_belah():
    """Ginjal terbelah membujur, 360 x 300 satuan SVG. x = 140 + 12 x, y = 150 - 12 z. Ginjal x 69-196, y 18-281; kosong x > 262.
    Korteks (81; 150), piramida medula (109; 133), papila (126; 138), kaliks (132; 141), pelvis (178; 161), ureter (206; 246), arteri (236; 120), vena (236; 144).
    Arah urine keluar: 126,138 140,146 171,158 183,163 197,178 204,205 207,246 206,300."""
    with Kumpul() as g: _ginjal_belah()
    induk(g.isi, (-4, 0, 0), (0, 0, 0), 1.2); _studio(); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- nefron ----------
# Kotak 36 x 30 satuan, titik nol di tengah. Kutub pembuluh glomerulus di kanan, kutub urinenya di kiri, jadi salurannya tidak pernah bersilangan.
GLO = (-5.0, 0., 8.3)
PROKSIMAL = [(-8.6, .1, 8.0), (-10.2, .1, 8.7), (-11.7, .2, 10.4), (-13.7, .2, 11.2), (-15.4, .1, 9.9), (-14.8, 0, 7.9), (-12.5, .1, 7.2), (-11.2, .2, 5.6), (-12.7, .1, 4.0), (-15.1, 0, 4.1), (-16.1, .1, 2.3), (-14.4, .2, .9), (-11.8, .1, 1.7), (-9.6, 0, 2.8), (-7.7, 0, 2.1), (-7.0, 0, .3), (-6.95, 0, -2.2)]
HENLE = [(-6.95, 0, -2.2), (-6.95, 0, -5), (-6.95, 0, -8), (-6.9, 0, -11), (-6.3, 0, -13.0), (-4.85, 0, -13.75), (-3.4, 0, -13.0), (-2.8, 0, -11), (-2.75, 0, -7.5), (-2.75, 0, -4), (-2.5, 0, -1.4)]
DISTAL = [(-2.5, 0, -1.4), (-1.9, 0, .9), (-.9, -.1, 3.4), (-.25, -.3, 6.0), (-.3, -.4, 8.4), (.5, -.3, 10.8), (2.3, 0, 12.0), (4.4, .1, 11.4), (4.8, .1, 9.4), (3.0, 0, 8.4), (2.0, -.1, 6.7), (3.4, 0, 5.2), (5.6, .1, 5.7), (7.4, .1, 7.0), (8.8, .1, 6.7), (9.9, .1, 5.6)]
PENGUMPUL = [(10, .1, 15.6), (10, .1, 10), (10, .1, 5), (10, .1, -2), (10, .1, -9), (10, .1, -15.8)]
W_NEFRON = dict(kapsul='#f3bd45', proksimal='#f0b437', henle='#93bf62', distal='#ef8a45', pengumpul='#cfa873')
def _jr(P, r, n=6): return [(tuple(p), q) for p, q in zip(_kv(P, n, False), np.interp(np.linspace(0, 1, (len(P) - 1) * n + 1), np.linspace(0, 1, len(r)), r))]
def _lilit(P, r, pitch, arah, b=1, fase=0., n=12):
    """Kapiler yang melilit saluran lewat P (jari-jari r) seperti sulur; pitch = jarak satu putaran."""
    P = [Vector(p) for p in _kv(P, 8, False)]; R = [r] * len(P) if isinstance(r, (int, float)) else list(np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r)); a = _acak(b); H = []; q = fase; f = 1.; D = [(P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized() for i in range(len(P))]; dpn = Vector((0, -1, 0))
    for i in range(len(P) - 1):
        L = (P[i + 1] - P[i]).length; m = max(1, int(L / pitch * n))
        for j in range(m):
            t = j / m; d = D[i].lerp(D[i + 1], t).normalized(); u = (dpn - d * dpn.dot(d)).normalized(); v = d.cross(u); p = P[i].lerp(P[i + 1], t); f += .25 * (a.uniform(.6, 1.4) - f); H.append(tuple(p + (u * cos(q) + v * sin(q)) * R[i])); q += arah * 2 * pi * L / m / pitch * f
    return H
def _glomerulus(P, R=2.35, r=.34, b=4, n=17):
    """Gumpalan kapiler seperti gulungan benang: lingkaran-lingkaran yang tumpang tindih di permukaan bola."""
    P = Vector(P); a = _acak(b); L = []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; f = i * 2.39996 + a.uniform(-.2, .2); c = Vector((((1 - z * z) ** .5) * cos(f), z * .98 - .12, ((1 - z * z) ** .5) * sin(f))).normalized(); u = c.orthogonal().normalized(); v = c.cross(u); g = a.uniform(0, 6.3); k = a.uniform(.50, .72); q = R * a.choice((.90, 1.0, 1.10)); H = []
        for j in range(18): t = 2 * pi * j / 18; al = k * (1 + .22 * sin(3 * t + g)); H.append(tuple(P + (c * cos(al) + (u * cos(t) + v * sin(t)) * sin(al)) * q * (1 + .05 * sin(2 * t + g))))
        L.append(H)
    return L
def _ruas_warna(P, daftar):
    """Fungsi warna menurut letak di sepanjang jalur P: daftar [(indeks titik awal, warna)]."""
    Q = _kv(P, 6, False); W = np.zeros((len(Q), 3)); [W.__setitem__(slice(i * 6, None), _rgb(w)) for i, w in daftar]
    def f(V): i = np.concatenate([np.argmin(((v[:, None, :] - Q[None]) ** 2).sum(-1), 1) for v in np.array_split(V, max(1, len(V) // 4000))]); return W[i]
    return f
def _nefron(kapiler=True):
    """Satu nefron: glomerulus di dalam kapsul Bowman yang dibelah, tubulus proksimal, lengkung Henle, tubulus distal, saluran pengumpul, dan kapiler di sekelilingnya."""
    B = lambda k, **w: mat(k + ' nefron', W_NEFRON[k], .38, sss=.15, lapis=.45, **w)
    # kapsul dan pangkal tubulus proksimal menjadi satu, separuh depannya dibuka
    M = Medan((-16.8, -4.3, 4.0), (-.8, 4.3, 12.8), .08); pk = [(-7.2, .05, 8.1)] + [tuple(p) for p in _kv(PROKSIMAL[:6], 6, False)]; M.elips(GLO, 3.75); M.tabung(pk, .95, .8); M.elips(GLO, 3.40, 0, 'kurang'); M.tabung([(-6.6, .05, 8.1)] + pk[:20], .64, .45, 'kurang'); M.elips((-1.4, 0, 8.3), (1.3, 1.6, 1.5), .3, 'kurang'); M.pakai(lambda x, y, z: np.maximum(y, -((x + 10.35) * .80 - (z - 8.85) * .60)), 0, 'kurang')
    W = W_NEFRON; M.jadi(_mw('kapsul nefron', .38, sss=.12, lapis=.45), 2, lambda P: np.where((np.hypot(P[:, 0] - GLO[0], P[:, 2] - GLO[2], ) < 3.36)[:, None], _rgb('#f9dc92'), _rgb(W['proksimal'])))
    J = PROKSIMAL[4:-1] + HENLE[:-1] + DISTAL; p, h = len(PROKSIMAL) - 5, len(PROKSIMAL) - 5 + len(HENLE) - 1; r = [.945] * (p - 1) + [.90] + [.84, .60, .52, .52, .52, .52, .52, .58, .72, .78] + [.80] * (len(DISTAL) - 1) + [.72]; _warnai(_ranting([_jr(J, r)], None, 8), _ruas_warna(J, [(0, W['proksimal']), (p, W['henle']), (h, W['distal'])]), _mw('tubulus', .38, sss=.12, lapis=.45))
    _ranting([_jr(PENGUMPUL, [1.08, 1.1, 1.15, 1.2, 1.28, 1.36]), _jr([(10, .1, 11.6), (11.6, .3, 12.3), (13.2, .4, 13.5)], [.72, .72, .5]), _jr([(10, .1, .2), (11.7, .3, 1.2), (13.0, .4, 2.6)], [.72, .7, .5])], B('pengumpul'), 8)
    # glomerulus dan arteriolnya
    bd = _mw('kapiler nefron', .36, lapis=.45, sss=.12); mr = mat('glomerulus', '#d8302a', .32, lapis=.55, sss=.12); bola(2.0, GLO, mat('inti glomerulus', '#8f1f24', .5), seg=40); _banyak_pipa(_glomerulus(GLO), .36, mr, True, 5); _ranting([_jr([(-3.3, -.3, 16), (-3.0, -.4, 13.6), (-1.95, -.4, 11.2), (-1.75, -.3, 9.7), (-3.0, -.2, 8.9)], [.72, .70, .66, .62, .5]), _jr([(-3.0, -.2, 7.7), (-1.8, -.3, 6.9), (-2.05, -.35, 5.2), (-3.1, -.4, 3.8)], [.46, .44, .42, .40])], mr, 6)
    if kapiler:
        S = PROKSIMAL[2:-1] + HENLE[:-1] + DISTAL[:-1]; q = [1.10] * 13 + [1.02, .84, .74, .72, .72, .72, .74, .80, .88, .94, .96] + [.98] * 14; n = len(S); q = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(q)), q); Q = _kv(S, 6, False); mulai = 14 * 6; U = np.concatenate([np.linspace(.85, 0, mulai), np.linspace(0, 1, len(Q) - mulai)])
        def t_(V): i = np.concatenate([np.argmin(((v[:, None, :] - Q[None]) ** 2).sum(-1), 1) for v in np.array_split(V, max(1, len(V) // 4000))]); return _warna_darah(1 - .95 * U[i])
        L = [_lilit(S, q, 3.3, 1, 3, pi), _lilit(S, q, 3.7, -1, 6, pi)]
        for i in (0, 1):   # ujungnya disembunyikan di balik saluran
            while L[i][-1][1] < .55: L[i].pop()
        _warnai(_banyak_pipa(L, .165, None, False, 3), t_, bd); semua = [Vector(p) for l in L for p in l if p[1] < -.5]; dekat = lambda *p: min(semua, key=lambda v: (v - Vector(p)).length); a, b, c = dekat(-7.0, -1, .9), dekat(-2.2, -1, .6), dekat(8.2, -1, 7.4)
        _ranting([_jr([(-3.1, -.4, 3.8), (-4.3, -.75, 2.9), tuple(a.lerp(Vector((-4.3, -.75, 2.9)), .4) + Vector((0, -.12, .12))), tuple(a)], [.40, .32, .23, .165]), _jr([(-3.02, -.38, 4.0), (-3.0, -.8, 2.6), tuple(b.lerp(Vector((-3.0, -.8, 2.6)), .4)), tuple(b)], [.36, .28, .21, .165])], mr, 6)
        _ranting([_jr([tuple(c), tuple(c + Vector((-.15, -.15, .9))), (7.6, -.4, 10.4), (7.45, -.3, 13), (7.4, -.3, 16)], [.165, .30, .48, .56, .6])], mat('vena nefron', DARAH[0], .36, lapis=.45, sss=.12), 6)
def n8_nefron():
    """Satu nefron, 360 x 300 satuan SVG. x = 180 + 10 x, y = 150 - 10 z. Batas korteks dan medula di y = 155 (digambar kode, karena latarnya tembus).
    Glomerulus (130; 67) jari-jari 27 di dalam kapsul berjari-jari 34. Arteriol masuk 147,0 150,14 160,38 162,53 150,61; arteriol keluar 150,73 162,81 160,98 149,112. Tubulus distal menyentuh kutub pembuluh di (177; 66).
    Jalan cairan: tubulus proksimal 94,70 78,63 63,46 43,38 26,51 32,71 55,78 68,94 53,110 29,109 19,127 36,141 62,133 84,122 103,129 110,147 110,172; lengkung Henle 110,172 110,200 110,230 111,260 117,280 131,288 146,280 152,260 152,225 152,190 155,164; tubulus distal 155,164 161,141 171,116 177,90 177,66 185,42 203,30 224,36 228,56 210,66 200,83 214,98 236,93 254,80 268,83 279,94; saluran pengumpul x 280 dari y 0 sampai 300, lebarnya 22-27.
    Kosong untuk tulisan: kiri bawah (x < 95, y > 160), tengah bawah (x 165-265, y > 155), kanan (x > 300)."""
    _nefron(); _studio(2.3, .6); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- hati, ginjal di dalam badan ----------
HATI = [(-9.9, -.6), (-9.4, 2.6), (-7.6, 5.0), (-4.6, 6.1), (-1.6, 5.95), (.9, 5.15), (3.6, 5.1), (6.4, 4.75), (8.8, 3.85), (9.95, 2.5), (9.2, 1.4), (7.0, .6), (4.6, -.35), (2.9, -1.4), (2.0, -2.05), (1.45, -1.35), (.95, -2.3), (-.7, -3.3), (-2.9, -4.0), (-5.2, -5.2), (-7.4, -5.9), (-9.2, -4.8), (-9.9, -2.8)]
def _hati_besar(v=.08, empedu=True):
    """Hati dari depan, lebar 20 satuan: gelambir kanan yang besar di kiri gambar, gelambir kiri yang kecil di kanan gambar, kantong empedu hijau mengintip di tepi bawah."""
    M = Medan((-10.6, -4.2, -6.7), (10.7, 1.2, 6.9), v); x, z = M.xz(); L = _kv([(.95, 5.7), (1.15, 3.2), (1.35, .9), (1.45, -1.6)], 8, False); q = _garis2(L, x, z); M.gembung(_kv(HATI, 7), 3.3, alur=.22 * np.exp(-(q / .50) ** 2)); r = _acak(3); T = np.array([(r.uniform(-9, 9), r.uniform(-5, 5)) for _ in range(9)])
    def f(P): q = _garis2(L, P[:, 0:1], P[:, 2:3]); n = _desau(P[:, 0:1], P[:, 2:3], .55, 7) * .5 + _desau(P[:, 0:1], P[:, 2:3], 3.4, 8, 2) * .25; w = _rgb('#7b3328') * (1 + .16 * n); return np.clip(w + (_rgb('#e8b6a0') - w) * np.clip(1.35 - q / .17, 0, 1) * .9, 0, 1)
    M.jadi(_mw('hati besar', .33, sss=.1, lapis=.5), 6, f)
    if empedu: M = Medan((-7, -2.4, -8.2), (-.4, 2.6, -.6), v); M.tabung([tuple(p) for p in _kv([(-2.0, .5, -1.6), (-2.5, .3, -3.2), (-3.2, .0, -4.7), (-3.75, -.2, -5.9)], 6, False)], list(np.interp(np.linspace(0, 1, 19), [0, .3, .7, 1], [.35, .75, 1.22, 1.28])), .1); M.jadi(mat('kantong empedu', '#6c9a35', .30, sss=.15, lapis=.55), 3)
def _badan_bawah(v=.05, atas=16.25, bawah=.75, leher=True):
    """Badan dari depan dari leher (atau dari z = atas) sampai pangkal paha, rongga dada dan perutnya terbuka. Mukanya di y = 0."""
    A = [(-1.38, 16.25), (-1.36, 15.7), (-1.6, 15.05), (-2.5, 14.5), (-3.5, 13.9), (-4.25, 13.15), (-4.55, 12.3), (-4.45, 11.3), (-4.2, 10.2)] if leher else [(-4.35, atas + 1.2), (-4.2, 10.2)]
    P = A + [(-3.92, 9.1), (-3.72, 8.1), (-3.62, 6.9), (-3.76, 5.4), (-4.12, 3.8), (-4.40, 2.2), (-4.36, 1.2), (-4.0, bawah), (-2.2, bawah - .02), (-.75, bawah + .02), (0, bawah + .28)]; P = P + [(-a, b) for a, b in P[-2::-1]] + ([(1.0, 16.41), (0, 16.43), (-1.0, 16.41)] if leher else [])
    D = (RONGGA_DADA[:9] if leher else [(-3.75, atas + 1.2), (-3.72, 10.2), (-3.55, 9.2), (-3.32, 8.0)]) + [(-3.10, 6.9), (-3.16, 5.4), (-3.36, 4.0), (-3.30, 2.8), (-2.5, 1.75), (-1.2, 1.32), (0, 1.25)]; D = D + [(-a, b) for a, b in (D[-2::-1] if leher else D[-2::-1])]
    M = Medan((-5.0, -.4, bawah - .4), (5.0, 1.5, (atas + .6) if leher else atas), v); x, z = M.xz(); luar, d = [_jarak2(_kv(q, 7), x, z) for q in (P, D)]; M.pelat(luar, 0, .9, .1); M.pelat(d, -3, .55, .4, .02, 'kurang')
    K = Kanvas.dari(M, 2, '#f0b29d'); X, Z = K.x, K.z; K.A *= (1 + .05 * _desau(X, Z, 4, 1))[..., None]; e = _besar(luar, 2); K.cat(-(e + .13), '#e0ab82', .02); K.garis(e + .13, '#f8d9b4', .03, .7); q = _besar(d, 2); K.cat(q, '#fbe9da', .02); K.garis(q, '#d58a78', .035, .6); return M.jadi(K.bahan('badan bawah', .45, .3), 2)
KEMIH = (0, -.25, 2.15)
def _saluran_kemih(pembuluh=True, atas=10.6, tulang=True):
    """Sepasang ginjal, ureter, kandung kemih, dan uretra di dalam badan (satuan torso). Ginjal kanan (kiri gambar) 0,6 satuan lebih rendah."""
    gj = mat('ginjal badan', '#c4553f', .36, sss=.12, lapis=.45); ur = mat('ureter badan', '#f0cf8f', .42, sss=.15, lapis=.4); u = .128
    if tulang:
        m = mat('ruas pinggang', '#f1e4c6', .55, lapis=.15); c = mat('bantalan', '#d5e2e8', .5)
        for i in range(12):
            z = 2.9 + .86 * i
            if z < atas + .4: bubut([(0, -.33), (.50, -.33), (.54, -.28), (.46, 0), (.54, .28), (.50, .33), (0, .33)], m, (0, .55, z), seg=40).scale = (1.1, .8, 1); silinder(.47, .19, (0, .55, z + .335), c, .05).scale = (1.1, .8, 1); [bola(.2, (s * .82, .75, z + .05), m, (1.7, .8, .7), 20) for s in (-1, 1)]
    for s, z in ((-1, 7.0), (1, 7.6)):   # s = -1: ginjal kanan pemilik tubuh
        M = Medan((-6.8, -4.2, -11.9), (6.2, 4.2, 12), .2); _bentuk_ginjal(M); M.elips((3.6, 0, .1), (2.4, 1.5, 3.0), 1.4, 'kurang'); o = M.jadi(gj, 2); o.scale = (-s * u, u, u); o.rotation_euler = (0, s * .16, 0); o.location = (s * 1.72, -.10, z)
        _ranting([_jr([(s * 1.42, .02, z - .05), (s * 1.12, .0, z - .22), (s * .98, -.05, z - .85), (s * 1.0, -.10, 5.2), (s * 1.16, -.15, 4.1), (s * 1.02, -.12, 3.1), (s * .52, 0, 2.35)], [.20, .17, .115, .105, .105, .105, .10])], ur, 8)
    if pembuluh:
        a, v = mat('aorta', AR, .35, lapis=.45), mat('vena kava', VN, .35, lapis=.45); _ranting([_jr([(.22, -.10, atas + .5), (.20, -.10, 8), (.16, -.10, 5.1)], [.25, .24, .22]), *[_jr([(.16, -.10, 5.3), (s * .45, -.12, 4.6), (s * 1.0, -.05, 3.8), (s * 1.7, .1, 2.7)], [.17, .15, .14, .12]) for s in (-1, 1)], _jr([(.2, -.02, 7.75), (-.5, .12, 7.5), (-1.45, .05, 7.12)], [.12, .11, .10]), _jr([(.2, -.02, 8.0), (.8, .05, 7.95), (1.45, .02, 7.75)], [.12, .11, .10])], a, 6)
        _ranting([_jr([(-.36, -.16, atas + .5), (-.36, -.16, 8), (-.34, -.14, 5.0)], [.29, .28, .26]), *[_jr([(-.34, -.12, 5.2), (-.34 + s * .42, -.05, 4.5), (-.2 + s * 1.05, .02, 3.6), (s * 1.85, .2, 2.6)], [.19, .17, .15, .13]) for s in (-1, 1)], _jr([(-.36, -.22, 7.15), (-.85, -.20, 7.05), (-1.45, -.12, 6.98)], [.15, .15, .13]), _jr([(-.3, -.26, 7.55), (.2, -.40, 7.62), (.8, -.22, 7.62), (1.45, -.12, 7.58)], [.15, .15, .15, .13])], v, 6)
    k = mat('kandung kemih', '#eda98f', .36, sss=.2, lapis=.45); M = Medan((-1.6, -1.4, .9), (1.6, 1.0, 3.4), .05); M.elips(KEMIH, (1.12, .78, .84)); M.tabung([(0, -.25, 1.6), (0, -.25, 1.05)], [.42, .16], .35); M.jadi(k, 3); _ranting([_jr([(0, -.25, 1.35), (0, -.25, 1.0), (0, -.22, .72)], [.15, .13, .13])], ur, 6)
def n8_ginjal_tingkat():
    """Empat tingkat perbesaran, tiap kotak 250 x 250 satuan SVG (kotak ke-n ditambah 250 (n - 1) pada x). Kiri gambar = kanan pemilik tubuh.
    1 (bidang 40 cm): x = 125 + 25 x, y = 257,5 - 25 z satuan torso. Ginjal kanan (82; 82), ginjal kiri (168; 67), kandung kemih (125; 204), aorta x 130, vena besar x 116.
      Ureter kanan 90,83 97,88 100,104 100,128 96,155 99,180 112,199; ureter kiri 160,69 153,73 149,89 150,128 154,155 150,180 138,199.
    2 (14 cm): x = 116 + 9 x, y = 125 - 9 z. Ginjal x 62-160, y 26-223. Arteri keluar di (190; 102), vena (190; 123), ureter turun di (166; 250).
    3 (12 cm): x = 115 + 10,5 x, y = 125 - 10,5 z. Korteks (63; 125), piramida (88; 110), papila (102; 114), kaliks (109; 117), pelvis (148; 136), ureter (173; 210). Arteri masuk 202,98 181,100 160,103 146,99; vena 202,119 181,120 160,119 139,115; urine keluar 142,132 153,137 165,150 171,173 173,209 173,250.
    4 (8 mm): x = 144 + 8,3 x, y = 122 - 8,3 z. Glomerulus (102; 53) jari-jari 22, arteriol masuk 117,0 119,9 128,29 129,42 119,48.
      Jalan tetes: 80,55 73,56 59,50 47,36 30,29 16,40 21,56 40,62 51,76 39,89 19,88 10,103 24,115 46,108 64,99 80,105 86,120 86,140 86,163 86,188 87,213 92,230 104,236 116,230 121,213 121,184 122,155 123,134 128,115 137,94 142,72 141,52 148,32 163,22 181,27 184,44 169,52 161,66 172,79 190,75 205,64 217,66 226,75 227,122 227,197 227,250."""
    X = _kotak_sel(4, 25)
    with Kumpul() as g: _badan_bawah(.05, 10.7, leher=False); _saluran_kemih()
    induk(g.isi, (X[0], 0, -5.3 * 2.5), (0, 0, 0), 2.5)
    with Kumpul() as g: _ginjal_utuh(jauh=8.3)
    induk(g.isi, (X[1] - .9, 0, 0), (0, 0, 0), .90)
    with Kumpul() as g: _ginjal_belah(jauh=8.3)
    induk(g.isi, (X[2] - 1.0, 0, 0), (0, 0, 0), 1.05)
    with Kumpul() as g: _nefron()
    induk(g.isi, (X[3] + 1.9, 0, .3), (0, 0, 0), .83); _studio(); kamera_datar(100, 0, (0, 0, 0)); return dict(tembus=True)
def n8_hati():
    """Hati dari depan, 250 x 200 satuan SVG. x = 125 + 11,2 x, y = 93 - 11,2 z. Gelambir kanan (besar) di sekitar (75; 90), gelambir kiri (kecil) (190; 65), batasnya dari (136; 35) ke (141; 108), kantong empedu (84; 158)."""
    with Kumpul() as g: _hati_besar()
    induk(g.isi, (0, 0, .7), (0, 0, 0), 1.12); _studio(); kamera_datar(25, 0, (0, 0, 0)); return dict(tembus=True)
def _tetes_bola(P, m, skala=(1, .7, 1.2)): return [bola(r, p, m, skala, 20) for *p, r in P]
def n8_torso_ekskresi():
    """Badan dari depan dengan empat organ ekskresi, 360 x 400 satuan SVG. x = 180 + 21 x, y = 389 - 21 z satuan torso; kiri gambar = kanan pemilik tubuh.
    Paru-paru kanan (135; 142), kiri (228; 142), y 71-215. Hati (150; 208), kantong empedu (149; 230). Ginjal kanan (144; 242) sebagian tertutup hati, ginjal kiri (216; 229). Ureter turun ke kandung kemih (180; 344). Kulit berkeringat: lengan kanan gambar (283; 160), lengan kiri gambar (77; 160).
    Kosong untuk tulisan: kiri dan kanan leher (x < 145 atau x > 215, y < 85) serta di bawah lengan (x < 88 atau x > 272, y > 205)."""
    s = 2.1; k = mat('kulit lengan', '#dfa27a', .42, sss=.15, lapis=.35, benjol=.08, frek=5)
    with Kumpul() as g:
        _badan_bawah(.05); _saluran_kemih(atas=8.8); [_paru_potong(q, .04, 2, cabang=False) for q in (False, True)]; _trakea(16.6, 0); _diafragma(0, -.72, .5)
        with Kumpul() as h: _hati_besar(.13)
        induk(h.isi, (-.72, -.42, 8.50), (0, 0, 0), .183)
        for i in (-1, 1): M = Medan((min(2.2 * i, 6.7 * i), -1.4, 8.2), (max(2.2 * i, 6.7 * i), 2.0, 14.8), .06); M.tabung([tuple(p) for p in _kv([(i * 2.75, .62, 14.12), (i * 3.35, .55, 13.72), (i * 4.02, .50, 13.0), (i * 4.62, .45, 12.0), (i * 5.02, .42, 10.8), (i * 5.30, .40, 9.4), (i * 5.40, .40, 7.6)], 5, False)], list(np.interp(np.linspace(0, 1, 31), np.linspace(0, 1, 7), [.22, .55, .92, 1.02, .97, .88, .82])), .1); M.potong((0, 0, 9.05), (0, 0, -1), .12); M.jadi(k, 3)
        r = _acak(5); a = mat('tetes keringat', '#c9ecf5', .04, lapis=1, alfa=.88); T = []
        while len(T) < 26:
            i = 1 if len(T) < 17 else -1; z = r.uniform(9.4, 13.1); c = float(np.interp(z, [9.4, 11, 12.5, 13.05], [5.35, 5.1, 4.65, 4.3])); R = float(np.interp(z, [9.4, 11, 12.5], [.86, .98, 1.02])); u = r.uniform(-.72, .80); q = r.uniform(.10, .19)
            if all(math.hypot(c * i + u * R * i - p[0], z - p[2]) > q + p[3] + .09 for p in T): T.append((c * i + u * R * i, .40 - R * (1 - u * u) ** .5, z, q))
        _tetes_bola(T, a)
    induk(g.isi, (0, 0, -9.0 * s), (0, 0, 0), s); _studio(); kamera_datar(40, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- kulit ----------
def _balok_kulit(x0, x1, D, H, kelenjar=(), rambut=(), v=.11, b=3, akar=True):
    """Balok potongan kulit: muka depan di y = 0, permukaan kulit di z = 0, dalamnya D, tingginya H. Lapisan luar tipis, lapisan dalam merah muda, lemak kuning di bawah.
    kelenjar: daftar (x, z gulungan, jari-jari gulungan); porinya tepat di (x, 0, 0). rambut: daftar (x pangkal, z pangkal, x di permukaan)."""
    M = Medan((x0 - .6, -1.0, -H - .6), (x1 + .6, D + .6, .7), v); x, z = M.xz(); kotak = np.maximum(np.maximum(x0 - x, x - x1), np.maximum(-H - z, z)); M.pelat(kotak, 0, D, .28); r = _acak(b)
    X, Y = np.meshgrid(M.S[0], M.S[1], indexing='ij'); h = -.10 + .10 * np.clip(_desau(X * .6 + Y * .8, X * .8 - Y * .6, 1.1, 5, 3) * 1.4, -1, .4); M.pakai(lambda x, y, z: z - h[:, :, None], .15, 'iris')
    ze = lambda X: -1.75 - .42 * np.sin(X * 2 * pi / 2.35) - .10 * np.sin(X * 1.3 + 1); zl = lambda X: -.665 * H - .35 * np.sin(X * .55 + .6) - .16 * np.sin(X * 1.7)   # batas lapisan luar-dalam dan dalam-lemak
    M.pelat(np.maximum(kotak + .08, ze(x) - z), -.16, .5, .16, .05); S = []   # lapisan luar sedikit menonjol
    for _ in range(4000):
        p = (r.uniform(x0 - .5, x1 + .5), r.uniform(-H - .5, -.6 * H))
        if all(math.hypot(p[0] - q[0], (p[1] - q[1]) * 1.15) > 1.55 for q in S): S.append(p)
    q = np.sort(np.stack([np.hypot(x - a, (z - c) * 1.15) for a, c in S]), 0); sel = (q[0] - q[1]) / 2 + .10; lemak = np.maximum(np.maximum(sel, z - zl(x) + .12), kotak + .06); M.pelat(lemak, -.30, .5, .42, .04)
    for a, *_ in kelenjar: M.elips((a, -.1, .05), (.50, .55, .62), .12, 'kurang')
    for a, c, e in rambut: M.elips((e, -.1, .05), (.55, .6, .5), .15, 'kurang')
    K = Kanvas.dari(M, 3, '#f1ab9a'); X, Z = K.x, K.z; B = lambda d: _besar(d, 3); K.A *= (1 + .05 * _desau(X, Z, 1.6, 3) + .05 * _desau(X * .35, Z, 6, 9, 2))[..., None]; K.cat(Z - zl(X), '#eab45c', .05); K.cat(B(lemak), _rgb('#f8d56c') * (1 + .05 * _desau(X, Z, 1.2, 6))[..., None], .05); K.garis(B(lemak) + .22, '#fdeeb0', .10, .5)
    e = ze(X) - Z; K.cat(e, _ramp(np.clip(-Z / 1.9, 0, 1), [(0, '#e9b98f'), (.24, '#e2a877'), (.30, '#c9804f'), (1, '#a85d3c')]), .03); K.garis(e, '#8d4a35', .06, .7); K.cat(-(Z + .16), '#e8b88e', .05); M.jadi(K.bahan('balok kulit', .5, .22, .08), 2)
    pori = mat('pori kecil', '#9c6242', .7)
    for _ in range(int((x1 - x0) * D * .16)): silinder(r.uniform(.07, .12), .02, (r.uniform(x0 + .5, x1 - .5), r.uniform(1.0, D - .5), -.085), pori, .004, seg=14)
    # pembuluh darah: nadi merah terang dan balik merah gelap di dasar lapisan dalam, cabang naik ke bawah lapisan luar
    a, g = mat('nadi kulit', '#d5302b', .35, lapis=.45), mat('balik kulit', '#6d1f30', .35, lapis=.45); zd = -.60 * H; W = lambda f, r_, y=-.06, n=40: [((t, y, f(t)), r_) for t in np.linspace(x0 + .12, x1 - .12, n)]; fa, fv = lambda t: zd + .9 + .30 * sin(t * .5), lambda t: zd + .30 * sin(t * .5 + .3); sa, sv = lambda t: -3.0 + .12 * sin(t * .9), lambda t: -3.55 + .12 * sin(t * .9 + .4)
    LA, LV = [W(fa, .27), W(sa, .13)], [W(fv, .32), W(sv, .15)]; n = max(2, round((x1 - x0) / 6)); bebas = lambda t: all(abs(t - k[0]) > .75 for k in kelenjar) and all(abs(t - (k[0] * .35 + k[2] * .65)) > 1.0 for k in rambut)
    for i in range(n):
        c = x0 + (i + .5) * (x1 - x0) / n + r.uniform(-.5, .5)
        while not (bebas(c) and bebas(c + .55)): c += .3
        for L, f, s_, q, u in ((LA, fa, sa, .16, 0), (LV, fv, sv, .19, .55)): c_ = c + u; L.append(_jr([(c_ - .5, -.05, f(c_ - .5)), (c_ - .12, -.10, f(c_) + .5), (c_ + .1, -.10, (f(c_) + s_(c_)) / 2), (c_ - .08, -.10, s_(c_) - .6), (c_ + .35, -.05, s_(c_ + .35))], [q, q, q * .9, q * .85, q * .7]))
    t = x0 + .55
    while t < x1 - .4:   # lengkung kapiler menuju puncak lapisan dalam
        k = round((t * 2 / 2.35 + .5) / 2) * 2.35 - 2.35 / 4; t += 2.35
        if x0 + .5 < k < x1 - .5 and bebas(k): z1 = float(ze(k)) - .38; LA.append(_jr([(k - .42, -.06, sa(k - .42)), (k - .24, -.08, (z1 + sa(k)) / 2), (k - .05, -.08, z1)], [.10, .085, .08])); LV.append(_jr([(k - .05, -.08, z1), (k + .20, -.08, (z1 + sv(k)) / 2), (k + .34, -.06, sv(k + .34))], [.08, .09, .10]))
    # kelenjar keringat dan salurannya
    kl = mat('kelenjar keringat', '#5fb3bd', .34, sss=.12, lapis=.5)
    for i, (c, zk, R) in enumerate(kelenjar):
        bola(R * .80, (c, .1, zk), mat('inti kelenjar', '#2f7d88', .5), seg=32); _banyak_pipa(_glomerulus((c, -.10, zk), R * .82, 0, 7 + i, 13), R * .175, kl, True, 5); z0 = zk + R * .6; P = [(c + R * .35, -.45, z0), (c + .35, -.35, z0 + (R * .6 + .3))]; m_ = max(2, int((-2.3 - P[-1][2]) / 1.1)); P += [(c + .30 * (-1) ** j * (1 if j < m_ - 1 else .5), -.22, P[1][2] + (-2.2 - P[1][2]) * (j + 1) / m_) for j in range(m_)]; P += [(c + .30 * sin(q), -.20 - .16 * cos(q), -2.0 + 1.75 * q / (4 * pi)) for q in np.linspace(.4, 4 * pi, 18)] + [(c, -.12, -.12)]; _ranting([[(tuple(p), .235) for p in _kv(P, 4, False)]], kl, 7)
        for j in range(5 if R > 1.2 else 3):   # kapiler yang membungkus gulungannya
            f = r.uniform(-1.0, 1.0); u, w = cos(f), sin(f); H_ = [(c + (u * q - w * .22 * j_) * R, -.12 - 1.10 * R * max(0, 1 - q * q) ** .5, zk + (w * q + u * .22 * j_) * R) for j_ in [(j - 2) * 1.1] for q in np.linspace(-1.02, 1.02, 13)]; (LA if j % 2 else LV).append([(p, .085) for p in H_])
        (LA.append(_jr([(c - R * 1.0, -.15, zk - .1), (c - R * 1.25, -.1, zk - R * .7), (c - R * .8, -.06, fa(c - R * .8))], [.085, .12, .15])))
    _ranting(LA, a, 5); _ranting(LV, g, 5)
    for x_, zb, xs in rambut:
        d = np.array((xs - x_, -zb)); P = [(x_, -.12, zb + .15), (x_ + d[0] * .30, -.12, zb + d[1] * .36), (x_ + d[0] * .68, -.10, zb + d[1] * .72), (xs, -.08, -.10)]; sr = mat('selubung rambut', '#c9744f', .45, sss=.15, lapis=.3); _ranting([_jr([(p[0], .22, p[2]) for p in P], [.62, .60, .56, .52])], sr, 7); bola(.92, (x_ - .05, .15, zb), sr, (1, .75, 1.12), 32); bola(.50, (x_ - .05, -.32, zb - .12), mat('umbi rambut', '#5a3527', .5, lapis=.3), (1, .8, 1.1), 28); bola(.24, (x_ - .08, -.62, zb - .38), a, (1, .7, 1.1), 20)
        L = float(np.hypot(*d)); u = d / L; P2 = P + [(xs + u[0] * 1.6, -.02, 1.6 * u[1] + .1), (xs + u[0] * 3.6, .1, 3.3 * u[1]), (xs + u[0] * 6.6, .3, 5.1 * u[1])]; _ranting([_jr([(p[0], p[1] - .30 if p[2] < -.05 else p[1], p[2]) for p in P2], [.20, .21, .21, .20, .19, .15, .05])], mat('rambut', '#33211a', .35, lapis=.4), 6)
def n8_kulit():
    """Balok potongan kulit, 360 x 250 satuan SVG, dilihat 13 derajat dari atas. Muka depan: x = 180 + 10 x, y = 116 - 9,74 z. Tepi depan permukaan kulit y = 116, tepi belakangnya y = 96.
    Pori (118; 116) dan (286; 116). Saluran keringat kiri 118,117 117,122 119,126 117,130 119,134 117,139 119,145 121,150 121,158 122,166 121,174, yang kanan ditambah 168 pada x; gulungan kelenjar (118; 184) jari-jari 18 dan (286; 179) jari-jari 14. Akar rambut (196; 188), rambut keluar di (214; 116).
    Lapisan luar y 116-135, lapisan dalam y 135-201, lemak y 201-245. Nadi merah terang y 185, balik merah gelap y 193, cabang halus y 146-151. Kosong untuk butir keringat, uap, dan tulisan: y < 94 (kecuali rambut x 214-245)."""
    _balok_kulit(-15.6, 15.6, 9, 13.2, [(-6.2, -6.9, 1.75), (10.6, -6.4, 1.35)], [(1.6, -7.4, 3.4)]); _studio(2.3, .65); kamera_datar(36, 13, (0, 0, -.9)); return dict(tembus=True)

# ---------- usus besar dan lembar ikon ----------
def _usus_besar(v=.10):
    """Usus besar dari depan, kira-kira 12 x 13 satuan: usus buntu di kiri bawah gambar, naik, mendatar, turun di kanan gambar, lalu rektum di tengah bawah."""
    Q = _kv([(-3.9, -5.0), (-4.45, -3.4), (-4.6, -.6), (-4.55, 2.4), (-3.9, 4.35), (-1.9, 4.2), (.3, 3.55), (2.5, 4.35), (4.35, 5.0), (4.95, 3.4), (4.85, .6), (4.75, -2.0), (4.1, -4.1), (2.6, -4.7), (1.3, -3.6), (.1, -3.8), (-.25, -5.2), (-.25, -6.9)], 16, False); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]); n = int(s[-1] / .16); t = np.linspace(0, s[-1], n); X, Z = np.interp(t, s, Q[:, 0]), np.interp(t, s, Q[:, 1]); f = t / s[-1]
    r = np.interp(f, [0, .06, .2, .5, .72, .8, .88, 1], [1.35, 1.42, 1.30, 1.16, 1.05, .88, .92, .80]) * (1 - .20 * np.abs(np.cos(pi * t / 1.62)) ** 7 * (f < .90)); M = Medan((-6.6, -1.8, -7.8), (6.8, 1.8, 6.8), v); M.tabung([(a, .0, b) for a, b in zip(X, Z)], list(r)); M.tabung([(-4.0, .1, -5.6), (-3.7, .1, -6.7), (-2.9, .0, -7.15), (-2.2, .0, -6.7)], [.36, .27, .24, .22], .12); M.tabung([(-3.9, -.1, -3.6), (-2.7, -.25, -3.35), (-1.7, -.2, -3.75)], [.55, .52, .50], .2)
    M.jadi(mat('usus besar', '#dca06f', .38, sss=.18, lapis=.4, benjol=.08, frek=2, jarak=.05), 2); _ranting([[((a, -q * .985, b), .13) for a, b, q in zip(X[6:int(n * .88):3], Z[6:int(n * .88):3], r[6:int(n * .88):3])]], mat('pita usus', '#f3d0a8', .4, sss=.1, lapis=.35), 4)
def n8_organ_ikon():
    """Lembar lima ikon organ, tiap kotak 150 x 150 satuan SVG: sepasang ginjal, sepasang paru-paru, potongan kulit berkeringat, hati, usus besar. Ukurannya disamakan, bukan sebanding aslinya."""
    X = _kotak_sel(5, 15)
    with Kumpul() as g:   # sepasang ginjal
        u = .44; gj = mat('ginjal ikon', '#b84c3c', .36, sss=.12, lapis=.45); a, v, ur = mat('aorta ikon', AR, .35, lapis=.45), mat('vena ikon', VN, .35, lapis=.45), mat('ureter ikon', '#f0cf8f', .42, lapis=.35)
        for s, z in ((-1, .55), (1, 1.75)):
            M = Medan((-6.8, -4.2, -11.9), (6.2, 4.2, 12), .16); _bentuk_ginjal(M); M.elips((3.6, 0, .1), (2.4, 1.5, 3.0), 1.4, 'kurang'); o = M.jadi(gj, 3); o.scale = (-s * u, u, u); o.rotation_euler = (0, s * .14, 0); o.location = (s * 4.05, 0, z)
            _ranting([_jr([(s * 2.85, .3, z - .15), (s * 2.0, .3, z - .7), (s * 1.75, .3, z - 2.6), (s * 1.70, .3, z - 4.6), (s * 1.45, .3, -6.4)], [.55, .50, .34, .31, .31])], ur, 8)
        _ranting([_jr([(.62, .1, 6.5), (.62, .1, 0), (.62, .1, -6.4)], [.58, .56, .50]), _jr([(.6, .1, 2.0), (1.6, .1, 2.0), (3.0, .1, 1.95)], [.34, .32, .30]), _jr([(.6, .35, 1.0), (-1.2, .5, .9), (-3.0, .3, .75)], [.34, .32, .30])], a, 7); _ranting([_jr([(-.68, 0, 6.5), (-.68, 0, 0), (-.68, 0, -6.4)], [.66, .64, .58]), _jr([(-.6, -.25, 1.35), (.7, -.62, 1.4), (3.0, -.1, 1.45)], [.36, .36, .32]), _jr([(-.6, -.1, .35), (-1.7, -.15, .30), (-3.0, -.1, .25)], [.36, .36, .32])], v, 7)
    induk(g.isi, (X[0], 0, 0), (0, 0, 0), .98)
    with Kumpul() as g: [_paru_potong(q, .04, 2, cabang=False) for q in (False, True)]; _trakea(15.95, 0)
    induk(g.isi, (X[1], 0, -12.12 * 1.68), (0, 0, 0), 1.68)
    with Kumpul() as g: _balok_kulit(-5.6, 5.6, 6, 8.6, [(-1.7, -4.7, 1.45)], [(2.2, -4.9, 3.4)], .09, 4); m = mat('tetes keringat', '#bfe9f4', .04, lapis=1, alfa=.9); _tetes_bola([(-1.7, .1, .55, .62), (-3.9, 2.4, .40, .46), (.7, 3.2, .42, .50), (4.6, 1.6, .36, .42)], m, (1, 1, 1.05))
    induk(g.isi, (X[2], 0, 1.75), (.24, 0, 0), 1.10)
    with Kumpul() as g: _hati_besar(.10)
    induk(g.isi, (X[3], 0, .45), (0, 0, 0), .66)
    with Kumpul() as g: _usus_besar()
    induk(g.isi, (X[4], 0, .4), (0, 0, 0), .96); _studio(2.3, .6); kamera_datar(75, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- paru-paru sehat dan emfisema ----------
def _paru_spons(sehat, v=.03):
    """Paru-paru kanan terbelah (satuan torso). Yang rusak penuh lubang besar dan warnanya lebih pudar."""
    P = PARU_KANAN; lo, hi = np.min(P, 0) - .3, np.max(P, 0) + .3; M = Medan((lo[0], -.95, lo[1]), (hi[0], .9, hi[1]), v); x, z = M.xz(); G = _gelambir(x, z, False); [M.pelat(d, -.55, .7, .28, 0) for d in G]; d = np.minimum.reduce(G); r = _acak(6); L = []
    if not sehat:
        for a, _, c in _sasaran(d, x, z, 4, .30, .13): q = r.uniform(.06, .13) + (.13 * r.random() ** 2 if c > 11.4 else .06 * r.random()); q = min(q, float(-d[int((a - M.S[0][0]) / v), int((c - M.S[2][0]) / v)]) - .05); (q > .05) and L.append((a, c, q)); 
        for a, c, q in L: M.elips((a, -.55, c), (q, .13 + q * .55, q * r.uniform(.8, 1.15)), .03, 'kurang')
    w = ('#f2a6a2', '#ea9390', '#de7f80') if sehat else ('#d9a99c', '#d09c90', '#c58d83'); K = Kanvas.dari(M, 2, w[0]); X, Z = K.x, K.z; n = _desau(X, Z, 7, 4, 3); h = _desau(X, Z, 26, 14, 2)
    for e, c in zip(G, w): e = _besar(e, 2); K.cat(e - .05, _rgb(c) * (1 + .06 * n + (.16 if sehat else .10) * h)[..., None], .04); K.garis(e + .03, '#a8484c' if sehat else '#8a5650', .05, .65); K.cat(np.abs(e + .14) - .04, '#fbd3c9' if sehat else '#ecc9ba', .05, .5)
    if L: e = np.minimum.reduce([np.hypot(X - a, (Z - c)) - q for a, c, q in L]); K.cat(e, _ramp(np.clip(-e / .12, 0, 1), [(0, '#b47a6c'), (1, '#94584d')]), .02); K.garis(e - .015, '#f0d6c6', .022, .7)
    M.jadi(K.bahan('paru spons%d' % sehat, .5, .25, .08), 2); T = _sasaran(d, x, z, 3, .47 if sehat else .66, .2, (-.62, -.54)); L_, U = _cabang((-.80, -.52, 12.12), (-.7, 0, -.6), None, T, .13, .026, b=3); _ranting(L_, mat('bronkiolus', '#fdf0e2', .45, sss=.15, lapis=.3), 4)
def _spons(R, sehat, v=.07, b=2):
    """Potongan jaringan paru-paru yang diperbesar, bulat berjari-jari R. Sehat: banyak alveolus kecil berdinding tipis. Emfisema: dindingnya hilang, tinggal beberapa ruang besar."""
    M = Medan((-R - .3, -.6, -R - .3), (R + .3, 2.8, R + .3), v); x, z = M.xz(); M.pelat(np.hypot(x, z) - R, -.05, 2.6, .06); r = _acak(b if sehat else 5); j = 1.42 if sehat else 2.62; S, C = [], []
    for lap in ((0, 1) if sehat else (0,)):
        for i in range(-6, 7):
            for k in range(-6, 7):
                p = ((i + .5 * (k % 2)) * j + (.5 * j if lap else 0) + r.uniform(-.13, .13) * j, k * j * .866 + (.29 * j if lap else 0) + r.uniform(-.13, .13) * j)
                if math.hypot(*p) < R + j * .45: S.append((p[0], (.05 if lap == 0 else 1.15) + r.uniform(-.1, .1), p[1], j * (r.uniform(.445, .485) if sehat else r.uniform(.43, .50))))
    if not sehat: C = [((a[0] + c[0]) / 2, .10, (a[2] + c[2]) / 2, r.uniform(.55, .80)) for i, a in enumerate(S) for c in S[:i] if math.hypot(a[0] - c[0], a[2] - c[2]) < j * 1.25 and r.random() < .62]   # dinding yang sudah hilang
    for a, y, c, q in S: M.elips((a, y, c), (q, q if sehat else 1.9, q), .06, 'kurang')
    for a, y, c, q in C: M.elips((a, y, c), (q, 1.25, q), .25, 'kurang')
    M.pakai(lambda x, y, z: np.hypot(x, z) - R, 0, 'iris'); K = Kanvas.dari(M, 2, '#f3b2a6' if sehat else '#e3bcac'); X, Z = K.x, K.z; D0 = np.sort(np.stack([np.hypot(X - a, Z - c) - q for a, y, c, q in S if y < .6]), 0); e = np.minimum(D0[0], np.minimum.reduce([np.hypot(X - a, Z - c) - q for a, y, c, q in C])) if C else D0[0]; K.cat(e + .05, _ramp(np.clip(-e / (.55 * j), 0, 1), [(0, '#f0a79b'), (1, '#f9cfc2')] if sehat else [(0, '#cf9a8a'), (.5, '#a86f62'), (1, '#8d574c')]), .05)
    K.garis(np.where(e > -.05, (D0[1] - D0[0]) / 2, 9), '#cf2f2c' if sehat else '#a5403c', .085, .95 if sehat else .8); M.jadi(K.bahan('spons%d' % sehat, .42, .4, .1), 2)
    pipa([(R * 1.02 * cos(a), -.05, R * 1.02 * sin(a)) for a in [2 * pi * i / 48 for i in range(48)]], .17, mat('bingkai lensa', '#8794ab', .3, lapis=.6), siklik=True, sisi=6)
def n8_paru_banding():
    """Paru-paru sehat (kiri) dan emfisema (kanan), 360 x 300 satuan SVG; tiap belahan 180, yang kanan ditambah 180 pada x. Paru-paru x 7-70, y 12-156. Lingkaran kecil di paru-paru (44; 100) jari-jari 7,5; lingkaran perbesaran (129; 100) jari-jari 46. Kosong untuk nama dan sisipan silia: y > 160."""
    X = _kotak_sel(2, 18); s = 2.25
    for x, sehat in zip(X, (True, False)):
        with Kumpul() as g: _paru_spons(sehat)
        induk(g.isi, (x - .6, 0, 6.6 - 11.95 * s), (0, 0, 0), s)
        with Kumpul() as g: _spons(4.55, sehat)
        induk(g.isi, (x + 3.9, -2.6, 5.0), (0, 0, 0), 1); pipa([(x - 4.6 + .75 * cos(a), -1.75, 5.0 + .75 * sin(a)) for a in [2 * pi * i / 32 for i in range(32)]], .13, mat('bingkai lensa', '#8794ab', .3, lapis=.6), siklik=True)
    _studio(2.3, .65); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)

# ---------- benda kaca dan alat ----------
def _kaca_bersih(nama='kaca bersih', w='#c9d6e6', w_tepi='#71849f', dasar=.03, tepi=.95, pangkat=3.4, kilau=((-50, 5.5, .42), (-38, 1.6, .26), (56, 2.6, .24))):
    """Kaca tanpa derau untuk gambar tembus: pekatnya hanya bergantung pada sudut pandang, jadi latar dan cairan di belakangnya kelihatan jelas dan alfanya halus. Tidak membiaskan, jadi letak benda di dalamnya tidak bergeser.
    kilau: garis pantulan tegak di sisi depan (arah dalam derajat dari depan, setengah lebar, pekat)."""
    sc.cycles.min_transparent_bounces = 16; m = bpy.data.materials.new(nama); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    def h(op, *a, **k):
        q = n.new('ShaderNodeMath'); q.operation = op; q.use_clamp = k.get('clamp', False)
        for i, v in enumerate(a): l.new(v, q.inputs[i]) if hasattr(v, 'links') else setattr(q.inputs[i], 'default_value', v)
        return q.outputs[0]
    f = n.new('ShaderNodeLayerWeight'); f.inputs['Blend'].default_value = .5; g = n.new('ShaderNodeNewGeometry'); p = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'], p.inputs[0]); a = h('ADD', dasar, h('MULTIPLY', tepi - dasar, h('POWER', f.outputs['Facing'], pangkat)))
    az = h('MULTIPLY', h('ARCTAN2', p.outputs[0], h('MULTIPLY', p.outputs[1], -1)), 180 / pi); datar = h('SUBTRACT', 1, h('MULTIPLY', h('ABSOLUTE', p.outputs[2]), 1.25), clamp=True); K = 0
    for c, b, k in kilau: K = h('ADD', K, h('MULTIPLY', k, h('SMOOTH_MIN', 1, h('MULTIPLY', 1.8, h('SUBTRACT', 1, h('DIVIDE', h('ABSOLUTE', h('SUBTRACT', az, c)), b), clamp=True)), .5)))
    K = h('MULTIPLY', h('MULTIPLY', K, datar), h('SUBTRACT', 1, g.outputs['Backfacing'])); y, x = n.new('ShaderNodeMix'), n.new('ShaderNodeMix'); y.data_type = x.data_type = 'RGBA'; y.inputs[6].default_value = warna(w); y.inputs[7].default_value = warna(w_tepi); l.new(h('POWER', f.outputs['Facing'], 1.5), y.inputs[0]); l.new(y.outputs[2], x.inputs[6]); x.inputs[7].default_value = warna('#ffffff'); l.new(h('MULTIPLY', K, 2.4, clamp=True), x.inputs[0])
    d, e, c, o = n.new('ShaderNodeBsdfTransparent'), n.new('ShaderNodeEmission'), n.new('ShaderNodeMixShader'), n.new('ShaderNodeOutputMaterial'); l.new(x.outputs[2], e.inputs[0]); l.new(h('ADD', a, K, clamp=True), c.inputs[0]); l.new(d.outputs[0], c.inputs[1]); l.new(e.outputs[0], c.inputs[2]); l.new(c.outputs[0], o.inputs[0]); return m
def _botol_paru(d):
    """Model paru-paru dari botol tanpa dasar, di tengah kotak 25 x 27. d = tarikan karet, 0 (melengkung ke atas) sampai 1 (hampir mendatar)."""
    z0, R = -8.1, 6.3; q = 2.9 - 3.6 * d; tepi = [(R, z0), (R, z0 + 9.8)] + [(2.25 + (R - 2.25) * (.5 + .5 * cos(a)) , z0 + 9.8 + 6.0 * (a / pi) ** .92) for a in [pi * i / 16 for i in range(1, 17)]] + [(2.25, z0 + 17.3), (2.6, z0 + 17.4), (2.6, z0 + 18.0), (2.28, z0 + 18.1)]
    tanpa_bayang(_selubung(tepi, .20, _kaca_bersih(), seg=128)); kr = mat('karet lembar', '#bd4f47', .62, sss=.12, lapis=.08); P = [(r, z0 - .05 + q * (1 - (r / (R + .1)) ** 2) ** (.85 if q > 0 else 1.6)) for r in [(R + .1) * i / 22 for i in range(23)]] + [(R + .16, z0 + .1), (R + .16, z0 + 1.15)]
    bubut(P + [(r + .10 * (1 if i > 22 else 0), z - (.13 if i <= 22 else 0)) for i, (r, z) in reversed(list(enumerate(P)))], kr, seg=128, sudut=60); pipa([((R + .30) * cos(a), (R + .30) * sin(a), z0 + .75) for a in [2 * pi * i / 48 for i in range(48)]], .17, mat('gelang karet', '#7d3a34', .5), siklik=True)
    c = z0 - .1 + q; antara((0, 0, c), (0, 0, c - 3.3), .13, mat('tali karet', '#e9e2d2', .7)); bola(.36, (0, 0, c - .08), kr, (1, 1, .8), 24); pipa([(.55 * cos(a), 0, c - 3.75 + .55 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]], .16, mat('gelang tarik', '#d9a441', .3, lapis=.6), siklik=True)
    bubut([(0, z0 + 16.4), (1.80, z0 + 16.4), (2.02, z0 + 18.1), (2.45, z0 + 18.15), (2.45, z0 + 19.3), (2.25, z0 + 19.5), (0, z0 + 19.5)], mat('sumbat', '#b98352', .75, benjol=.4, frek=9)); pp = mat('pipa Y', '#f1f5fa', .28, lapis=.55, sss=.1, pijar=.12); zc = z0 + 12.9
    M = Medan((-3.6, -.7, z0 + 9.3), (3.6, .7, z0 + 20.9), .07); M.tabung([(0, 0, z0 + 20.3), (0, 0, zc)], .50, .2); [M.tabung([(0, 0, zc), (s * 1.3, 0, zc - 1.1), (s * 2.55, 0, zc - 2.2), (s * 2.75, 0, zc - 3.2)], .43, .25) for s in (-1, 1)]; M.elips((0, 0, z0 + 20.45), (.34, .34, .6), 0, 'kurang'); M.jadi(pp, 3)
    r, L = 1.22 + 1.10 * d, 3.6 + 2.5 * d; bl = mat('balon paru', '#f08f98', .30, sss=.25, lapis=.5)
    for s in (-1, 1):
        g_ = lambda t: .50 + (r - .50) * (lambda a: a * a * (3 - 2 * a))(min(1, t / .52)); prof = [(g_(t), -L * t) for t in [.60 * i / 24 for i in range(25)]] + [(r * cos(a), -L * (.60 + .40 * sin(a))) for a in [pi / 2 * i / 16 for i in range(1, 17)]]; prof[-1] = (0, prof[-1][1]); o = bubut(prof, bl, (s * 2.75, 0, zc - 2.75), seg=64, sudut=0); o.visible_glossy = False; o.rotation_euler = (0, s * (.03 + .05 * d), 0); pipa([(s * 2.75 + .56 * cos(a), .56 * sin(a), zc - 2.95) for a in [2 * pi * i / 20 for i in range(20)]], .11, mat('ikat balon', '#c9505f', .4, lapis=.3), siklik=True)
def n8_botol():
    """Model paru-paru dari botol, enam belas sikap karet ditarik k/15 (k = 0..15), delapan kolom dan dua baris, tiap kotak 140 x 270 satuan SVG. Di dalam kotaknya x = 70 + 10 x, y = 135 - 10 z.
    Sikap k ada di kolom k mod 8 dan baris k div 8: kotaknya mulai dari (140 (k mod 8); 270 (k div 8)).
    Botol x 7-133, y 35-216 (lehernya x 47-93 di y 43-58, badan lurusnya mulai y 118); mulut pipa (70; 9); simpang pipa (70; 87); pangkal balon (42,5; 114,5) dan (97,5; 114,5).
    Puncak karet y = 187,5 + 2,4 k, pinggirannya y 204-217, pegangannya (70; 225,5 + 2,4 k). Balon: lebar 24,4 + 1,467 k, paling lebar di y = 136 + 0,98 k, ujung bawah y = 150,5 + 1,667 k. Tempat lubang di botol: (133; 140).
    Balon dan karet tidak pernah melewati y = 183, jadi balon dari satu sikap boleh dipasang di atas karet dari sikap lain (dipotong di y = 183)."""
    X = _kotak_sel(8, 14)
    for k in range(16):
        with Kumpul() as g: _botol_paru(k / 15)
        for o in g.isi[1:]: o.visible_glossy = False   # tanpa pantulan merah di bahu kacanya
        induk(g.isi, (X[k % 8], 0, 13.5 - 27 * (k // 8)))
    _studio(2.2, .7); _kaca_tembus(); kamera_datar(112, 0, (0, 0, 0)); return dict(tembus=True)
def _spiro(lapis_, V=0):
    """Satu lapis spirometer bak air. 0 rangka kayu, katrol, dan papan skala; 1 lonceng; 2 bak air, selang, dan corong tiup; 3 beban penyeimbang. V = udara di dalam lonceng (liter)."""
    ky, kn, lg = kayu('kayu spiro', '#a8703f', '#6b4123'), mat('kuningan spiro', '#e0b04c', .24, logam=.85, lapis=.3), mat('lonceng', '#d9dee6', .26, logam=.8, lapis=.4); h = .3 + 1.0125 * V; ling = lambda r, z, n=48: [(r * cos(a), r * sin(a), z) for a in [2 * pi * i / n for i in range(n)]]
    if lapis_ == 0:
        kubus((15.6, 7.6, 1.0), (.6, .4, -11.4), ky, .25); kubus((14.2, 6.4, .5), (.6, .4, -10.7), ky, .15); kubus((13.4, 1.0, 1.0), (0, .9, 10.8), ky, .2); [kubus((.75, .75, 21.6), (s * 5.75, .9, .2), ky, .12) for s in (-1, 1)]
        for x in (1.02, 5.75): silinder(1.0, .42, (x, .1, 9.9), kn, .08, (pi / 2, 0, 0)); silinder(.24, .8, (x, .4, 9.9), lg, .04, (pi / 2, 0, 0))
        _banyak_pipa([[(1.02 - 1.02 * cos(a), 0, 9.9 + 1.02 * sin(a)) for a in [pi / 2 * i / 8 for i in range(9)]] + [(3.4, 0, 10.92)] + [(5.75 + 1.02 * sin(a), 0, 9.9 + 1.02 * cos(a)) for a in [pi / 2 * i / 8 for i in range(9)]]], .11, mat('tali spiro', '#f3ead6', .8))
        kubus((1.5, .22, 6.7), (-5.75, .36, 2.83), mat('papan skala', '#fbf6e6', .6), .06); g = mat('garis skala', '#2b3550', .6); [kubus((.95 if i % 2 == 0 else .5, .06, .13 if i % 2 == 0 else .09), (-5.12 - (.95 if i % 2 == 0 else .5) / 2, .23, .3 + 1.0125 * i / 2), g, 0) for i in range(11)]
    if lapis_ == 1:
        bubut([(3.35, -10.0), (3.35, 0)] + [(3.35 * cos(a), 2.3 * sin(a)) for a in [pi / 2 * i / 18 for i in range(1, 18)]] + [(0, 2.3), (0, 2.1)] + [(3.18 * cos(a), 2.1 * sin(a)) for a in [pi / 2 * i / 18 for i in range(17, 0, -1)]] + [(3.18, 0), (3.18, -10.0), (3.35, -10.0)], lg, (0, 0, h), seg=96, sudut=60); bola(.42, (0, 0, h + 2.55), kn, seg=24); gl = mat('garis lonceng', '#8f9bb0', .4); [pipa(ling(3.37, h - 2.1 * i), .07, gl, siklik=True) for i in range(5)]
        jr = mat('jarum spiro', '#d23a34', .35, lapis=.5); lempeng([(-5.2, h), (-4.55, h + .26), (-4.55, h + .11), (-3.2, h + .11), (-3.2, h - .11), (-4.55, h - .11), (-4.55, h - .26)], .16, jr, (0, -.2, 0), (pi / 2, 0, 0))
    if lapis_ == 2:
        tanpa_bayang(wadah(4.3, 10.2, .20, _kaca_bersih(), (0, 0, -10.45), dasar=.35, bulat=.3)); tanpa_bayang(silinder(4.06, 7.6, (0, 0, -10.05), _kaca_bersih('air spiro', '#7cc6e8', '#3f8fb8', .34, .72, 2.5, ()), .02)); [pipa(ling(4.32, z), .24, kn, siklik=True) for z in (-10.3, -.35)]
        o = silinder(3.37, 15, (0, 0, -2.45), mat('lubang lonceng', '#000000', 1), 0, seg=96); o.is_holdout = True; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False   # bagian di belakang lonceng dikosongkan
        P = _kv([(-3.2, -2.6, -9.7), (-4.6, -3.8, -9.6), (-7.2, -3.6, -8.6), (-8.6, -2.6, -5.6), (-8.3, -2.0, -1.6), (-7.7, -1.8, 2.0), (-8.3, -1.8, 4.6)], 8, False); pipa([tuple(p) for p in P], .52, mat('selang karet', '#b5523c', .5, lapis=.25), sisi=8)
        o = bubut([(0, -.4), (.62, -.4), (.78, 0), (.62, .5), (.70, 1.4), (1.15, 2.5), (1.35, 2.75), (1.2, 2.9), (.85, 2.75), (.5, 1.6), (0, 1.5)], mat('corong kayu', '#c98d4e', .45, lapis=.4, benjol=.15, frek=5), (-8.3, -1.8, 4.6), seg=48); o.rotation_euler = Vector((-.42, 0, .9)).to_track_quat('Z', 'Y').to_euler()
    if lapis_ == 3: bubut([(0, -1.6), (.95, -1.6), (.95, 1.3), (.3, 1.7), (0, 1.75)], kn, (6.77, 0, 5.0 - 1.0125 * V)); pipa([(6.77 + .28 * cos(a), 0, 6.95 - 1.0125 * V + .28 * sin(a)) for a in [2 * pi * i / 20 for i in range(20)]], .09, kn, siklik=True)
def n8_spirometer():
    """Spirometer bak air dalam empat lapis, tiap kotak 200 x 250 satuan SVG: 1 rangka, 2 lonceng, 3 bak air dan corong tiup, 4 beban. Ditumpuk urut 1, 2, 3, 4 di tempat yang sama.
    Lonceng dan bebannya digambar di letak 0 liter. Untuk V liter udara di dalamnya (0 sampai 5) lapis 2 digeser 10 V ke atas dan lapis 4 digeser 10 V ke bawah.
    Talinya digambar kode sesudah lapis 1: dari (110,5; 23) ke (110,5; 89 - 10 V), dan dari (178,2; 23) ke (178,2; 50 + 10 V), tebal 2,2, warna #e8dcc4.
    Garis skala V liter di y = 117,5 - 10 V (papannya x 45-60, y 59-125), ujung jarum merah (58,5; 118 - 10 V). Permukaan air (110,5; 145), corong tiup (15; 52), selang turun lewat (28; 140) ke (75; 220)."""
    for i, x in enumerate(_kotak_sel(4, 20)):
        with Kumpul() as g: _spiro(i)
        induk(g.isi, (x + 1.05, 0, .45))
    _studio(2.3, .65); _kaca_tembus(); kamera_datar(80, 9, (0, 0, 0)); return dict(tembus=True)
def n8_gelas_urine():
    """Tiga gelas kaca kosong, 300 x 150 satuan SVG, dilihat 8 derajat dari atas. Tengahnya x = 50, 150, 250. Ruang dalamnya: setengah lebar 33, dasar y = 126, bibir y = 20.
    Cairan setinggi t: sisi lurus dari y = 126 sampai 126 - t, permukaan dan dasarnya elips 33 x 4,6."""
    kb, bb, al = _kaca_bersih(), _kaca_bersih('bibir gelas', '#a9b9cd', '#7f93ad', .72, .92, 2, ()), _kaca_bersih('alas gelas', '#a3b5cb', '#8599b3', .10, .45, 2, ())
    for x in _kotak_sel(3, 10): tanpa_bayang(wadah(3.5, 11.4, .20, kb, (x, 0, -5.9), dasar=.7, bulat=.45, bibir=.04, seg=128), silinder(3.38, .5, (x, 0, -5.82), al, .2, seg=96), pipa([(x + 3.42 * cos(a), 3.42 * sin(a), 5.5) for a in [2 * pi * i / 64 for i in range(64)]], .085, bb, siklik=True))
    _studio(2.3, .7); _kaca_tembus(); kamera_datar(30, 8, (0, 0, 0)); return dict(tembus=True)
def _selang_kaca(p, q, r, m, tebal=.13):
    """Selang bening lurus yang kosong dari p ke q."""
    p, q = Vector(p), Vector(q); h = (q - p).length; o = bubut([(r, 0), (r, h), (r - tebal, h), (r - tebal, 0), (r, 0)], m, p, seg=64); o.rotation_euler = (q - p).to_track_quat('Z', 'Y').to_euler(); tanpa_bayang(o); return o
def n8_mesin_dialisis():
    """Tabung saringan cuci darah dan satu seratnya yang diperbesar, 360 x 250 satuan SVG. x = 180 + 10 x, y = 125 - 10 z.
    Tabung: x 86-274, y 32-87, sumbunya y 59; tutup merah (darah masuk) x 47-86, tutup biru (darah keluar) x 274-313. Selang darah y 52-66 di x < 50 dan x > 310; selang cairan pembilas x 97-111 dan x 249-263 di y < 24. Penjepit (24; 59). Lingkaran kecil (180; 59) jari-jari 10,5.
    Serat yang diperbesar x 9-351: dinding atas y 139-149, rongga darah y 149-213, dinding bawah y 213-223. Cairan pembilas di luarnya: y 100-137 dan y 225-250.
    Lubang dindingnya sekitar 5 satuan, tengahnya di x = 14.5 25.5 38 50 62 73.5 85.5 97.5 108 121 132 145 155.5 167.5 180 191.5 204 215.5 226.5 239 250.5 262.5 274 286 297 310 322 333 345 (atas dan bawah sama, bedanya paling banyak 1)."""
    z0, R = 6.6, 2.75; Y = (0, pi / 2, 0); kc = _kaca_bersih(); hj = lambda n, w: mat(n, w, .30, lapis=.6, sss=.05); r = _acak(4); T = []
    tanpa_bayang(bubut([(R, -9.4), (R, 9.4), (R - .16, 9.4), (R - .16, -9.4), (R, -9.4)], kc, (0, 0, z0), seg=96, rot=Y))
    for i in range(-9, 10):   # berkas serat berongga
        for k in range(-9, 10):
            u, w = (i + .5 * (k % 2)) * .315, k * .273
            if math.hypot(u, w) < R - .36: T.append((u + r.uniform(-.03, .03), w + r.uniform(-.03, .03)))
    _banyak_pipa([[(x, u + .05 * sin(x * .5 + u * 9), z0 + w + .05 * sin(x * .43 + w * 7)) for x in np.linspace(-9.6, 9.6, 13)] for u, w in T], .118, mat('serat', '#fbf5e6', .4, sss=.25, lapis=.3), False, 3)
    for s, w in ((-1, '#d23a34'), (1, '#2f69b8')):
        t = hj('tutup' + w, w); pb = hj('sambungan samping', '#e9edf2'); x = s * 7.6
        with Kumpul() as g:
            silinder(R - .18, 1.2, (s * 8.75 - .6, 0, z0), mat('resin', '#f3ecd9', .3, sss=.3, lapis=.5), .05, Y); bubut([(R + .42, -.1), (R + .42, 1.5), (R + .1, 1.9), (1.4, 2.6), (.80, 3.0), (.74, 4.0), (0, 4.0), (0, 1.6), (R - .1, 1.4), (R + .02, -.1), (R + .42, -.1)], t, (s * 9.4, 0, z0), seg=96, rot=(0, s * pi / 2, 0))
            for i in range(26): a = 2 * pi * i / 26; antara((s * 9.5, (R + .40) * sin(a), z0 + (R + .40) * cos(a)), (s * 10.7, (R + .40) * sin(a), z0 + (R + .40) * cos(a)), .10, t, seg=8)
            bubut([(R + .18, -.65), (R + .18, .65), (R - .02, .65), (R - .02, -.65), (R + .18, -.65)], pb, (x, 0, z0), rot=Y); bubut([(.95, R - .1), (.95, R + .55), (.74, R + .7), (.72, R + 1.25), (0, R + 1.25), (0, R - .1)], pb, (x, 0, z0), seg=48)
        tanpa_bayang(*g.isi); _selang_kaca((x, 0, z0 + R + .8), (x, 0, 13.4), .66, kc); _selang_kaca((s * 13.0, 0, z0), (s * 18.6, 0, z0), .66, kc)
    jp = hj('penjepit', '#46587a'); kubus((1.5, 1.7, .42), (-15.9, 0, z0 + .92), jp, .15); kubus((1.5, 1.7, .42), (-15.9, 0, z0 - .92), jp, .15); kubus((.36, 1.5, 2.2), (-15.3, .1, z0), jp, .1); kubus((.8, .8, .3), (-16.1, -.2, z0 + 1.22), hj('kancing penjepit', '#f2c744'), .1); tanpa_bayang(pipa([(1.05 * cos(a), -3.4, z0 + 1.05 * sin(a)) for a in [2 * pi * i / 32 for i in range(32)]], .15, mat('bingkai lensa', '#5f7196', .3, lapis=.6), siklik=True))
    # satu serat yang diperbesar, dibelah membujur; dindingnya berlubang-lubang halus
    zs, Ro, Ri = -5.6, 4.2, 3.2; M = Medan((-17.6, -.5, zs - Ro - .4), (17.6, Ro + .4, zs + Ro + .4), .11); M.pakai(lambda x, y, z: np.maximum(np.sqrt(y * y + (z - zs) ** 2) - Ro, Ri - np.sqrt(y * y + (z - zs) ** 2))); M.pakai(lambda x, y, z: np.maximum(np.abs(x) - 17.1, -y), .06, 'iris')
    L = []
    for i in range(-14, 15):
        for a in (0, 22, 45, 67, 90, 112, 135, 158, 180): q = i * 1.18 + (.59 if (a // 22) % 2 else 0) + r.uniform(-.06, .06); u = (sin(a * pi / 180), cos(a * pi / 180)); abs(q) < 16.8 and L.append(((q, u[0] * (Ri - .4), zs + u[1] * (Ri - .4)), (q + r.uniform(-.1, .1), u[0] * (Ro + .4), zs + u[1] * (Ro + .4))))
    for p, q in L: M.tabung([p, q], .23, .06, 'kurang')
    A, B = np.array([p for p, q in L]), np.array([q for p, q in L])
    def w_(P): d = np.concatenate([np.min(np.linalg.norm(p[:, None] - A[None] - np.clip(((p[:, None] - A[None]) * (B - A)[None]).sum(-1) / ((B - A) ** 2).sum(-1)[None], 0, 1)[..., None] * (B - A)[None], axis=-1), 1) for p in np.array_split(P, max(1, len(P) // 3000))]); return _ramp(np.clip((d - .21) / .10, 0, 1), [(0, '#9a7443'), (1, '#f5e6c4')])
    M.jadi(_mw('dinding serat', .45, sss=.2, lapis=.3), 1, w_); _studio(2.3, .7); _kaca_tembus(); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True)
