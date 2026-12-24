"""Gambar untuk IPA 2 Kelas 8 (Sistem Pernapasan dan Ekskresi). Awalan n8s_ untuk pembuka dan cerita, n8_ untuk benda alat dan diagram.
Tokohnya Boneka(): ukuran, kepala, dan rambutnya sama dengan orang(), tetapi sendinya tiga arah, sikunya dihitung dari letak tangan, dan tangannya berjari.
1 satuan = kira-kira 57 cm pada k = .5 (tokoh setinggi 2,8 satuan)."""
from kit import *
import numpy as np
from adegan_fisika import pohon, cemara, rumah, buku
from adegan_gerak import kapsul, profil, cakram, cincin
from adegan_sampul8 import _siang, _padang, _pepohonan, _dinding
from adegan_gelombang8 import _cerah, _meja_tua
from adegan_campuran8 import _acak, _butiran, _gundukan, _uap, _gelas, _es, _piring, _lengkung, _gradasi, _air_padat, _daun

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
        b, c, m = mat('baju', baju, .75, benjol=.15, frek=18), mat('celana', celana, .8, benjol=.15, frek=18), mat('kulit', kulit, .55, sss=.15); I3 = s.I.to_3x3(); V = lambda p: s.I @ Vector(p); D = lambda d: (I3 @ Vector(d)).normalized(); L = s.leher
        with Kumpul() as g:
            kapsul((0, 0, .1), (L.x * .92, L.y * .92, L.z * .86), .43, b, .47); kapsul((0, -.13, 0), (0, .13, 0), .40, c); antara(tuple(L * .9), tuple(L + Vector((0, 0, .5))), .17, m)
            if masuk: bubut([(.2, -.50), (.36, -.42), (.455, -.25), (.485, -.05), (.482, .16), (.44, .19), (.3, .19)], c, seg=48).scale = (1, 1.14, 1); bubut([(.47, .08), (.497, .085), (.497, .165), (.47, .17)], mat('ikat pinggang', '#1d2029', .5, lapis=.2), seg=48).scale = (1, 1.14, 1)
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
    def _ujung_baju(s, b):
        """Bagian bawah kaus: mengikuti badan yang condong, lalu melebar menutup pinggul."""
        L = s.leher; a, z = Vector((0, 0, .1)), Vector((L.x * .92, L.y * .92, L.z * .86)); R = ((-.17, .47, .55), (-.18, .495, .585), (-.15, .50, .59), (.0, .497, .575), (.15, .485, .55), (.32, .47, .51), (.50, .455, .47), (.62, .43, .43))
        def f(i, j):
            k = min(int(j * 7), 6); q = j * 7 - k; h, u, v = (R[k][n] + (R[k + 1][n] - R[k][n]) * q for n in range(3)); c = a.lerp(z, (h - .1) / (L.z * .86 - .1)) if h > .1 else Vector((0, 0, h)); w = 2 * pi * i; return (c.x + u * cos(w), c.y + v * sin(w), c.z)
        lembar(f, 56, 28, b)
    def _kepala(s, m, rambut, gaya, mulut, mata, alis):
        F = lambda y, z, d=0: ((.60 + d) * max(0, 1 - (y / .57) ** 2 - (z / .636) ** 2) ** .5, y * (1 + d), z * (1 + d)); gl = mat('gelap', '#1c1512', .2); bb = mat('bibir', '#7d3f33', .6)
        bola(.60, (0, 0, 0), m, (1, .95, 1.06)); bola(.10, (.60, 0, -.06), m)
        if gaya == 'hijab': bola(.655, (-.075, 0, .045), mat('hijab', rambut, .85, benjol=.2, frek=5, jarak=.04), (1, 1, 1.08))
        else:
            r = mat('rambut', rambut, .7, benjol=.5, frek=9, jarak=.05); bola(.635, (-.12, 0, .13), r, (1, 1, .98), goyang=.05); [bola(.13, (-.02, q * .575, -.08), m, (.62, .42, 1), 24) for q in (-1, 1)]
            if gaya == 'kuncir': bola(.17, (-.72, 0, .24), mat('ikat rambut', '#d9483b', .6), (.7, 1, 1), 24); bola(.27, (-.86, 0, .2), r); kapsul((-.93, 0, .12), (-1.06, 0, -.72), .23, r, .1)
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
