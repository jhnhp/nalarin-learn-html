"""Gambar untuk IPA 1 Kelas 8, Sistem Pencernaan dan Peredaran Darah.
Awalan c8s_ untuk pembuka (1440 x 760) dan panel cerita (1200 x 800), c8_ untuk benda alat dan diagram."""
import math, random
from kit import *
from bentuk_organik import lebur, lubangi, belah, torso
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import kapsul
from adegan_kesebangunan import lempeng
from adegan_gelombang8 import _cerah, _meja_tua, _terang
from adegan_campuran8 import _lengkung, _piring, _acak, _butiran, _gundukan, _uap, _keramik, _besi, _gelas, _sendok

V = Vector

# ---------- tokoh boneka yang bisa menghadap kamera, duduk, dan memegang benda ----------
def _tekuk(a, b, l1, l2, kutub):
    """Letak siku atau lutut di antara pangkal a dan ujung b; ruasnya sepanjang l1 dan l2, menekuk ke arah `kutub`."""
    a, b, k = V(a), V(b), V(kutub); d = b - a; L = min(d.length, (l1 + l2) * .998); u = d.normalized(); x = (l1 ** 2 - l2 ** 2 + L * L) / (2 * L)
    return a + u * x + (k - u * k.dot(u)).normalized() * max(l1 ** 2 - x * x, 0) ** .5
def _arah(f, h):
    """Putaran yang membawa sumbu z ke arah f dan sumbu y ke arah h (setegak mungkin terhadap f)."""
    f = V(f).normalized(); h = V(h); h = (h - f * h.dot(f)).normalized(); return Matrix((h.cross(f), h, f)).transposed().to_euler()
def _telapak(p, jari, hadap, m, sisi, genggam=.35, s=1, jempol=.5, voksel=.015, kuku=None, renggang=0, lengan=None):
    """Tangan dengan empat jari dan jempol. p: tengah telapak; jari: arah jarinya; hadap: arah telapak menghadap; sisi: -1 tangan kanan, 1 tangan kiri pemiliknya; genggam: 0 lurus, 1 mengepal, atau empat angka mulai dari telunjuk."""
    B = [kubus((.28, .13, .25), (0, 0, 0), m, .06), bola(.12, (0, 0, -.13), m, (1, .7, 1), 20)]; K = []
    for i, l in enumerate((.17, .19, .18, .14)):
        w = genggam[i] if isinstance(genggam, (tuple, list)) else genggam; x = sisi * (.102 - .068 * i); e = sisi * renggang * (1.5 - i); a = V((x, 0, .09)); t1 = w * 1.25; t2 = t1 + w * 1.6; d1 = V((e, sin(t1), cos(t1))).normalized(); d2 = V((e, sin(t2), cos(t2))).normalized(); b = a + d1 * l * .62; c = b + d2 * l * .55
        B += [antara(a, b, .043, m, seg=14), bola(.043, b, m, seg=14), antara(b, c, .042, m, .037, seg=14), bola(.038, c, m, seg=14)]; K.append((c - d2 * .004, d2))
    a, b, c = V((sisi * .10, .02, -.05)), V((sisi * (.20 - .04 * jempol), .05 + .06 * jempol, .03)), V((sisi * (.23 - .13 * jempol), .07 + .12 * jempol, .13)); B += [antara(a, b, .058, m, .052, seg=14), bola(.052, b, m, seg=14), antara(b, c, .05, m, .043, seg=14), bola(.043, c, m, seg=14)]
    if lengan:   # lengan bawah yang menyatu: letak siku di sumbu dunia
        e = _arah(jari, hadap).to_matrix().transposed() @ (V(lengan) - V(p)) / s; w = V((0, 0, -.17)); u = (e - w).normalized(); B += [antara(tuple(w), tuple(w + u * .30), .108, m, .125), bola(.108, tuple(w), m, seg=24), antara(tuple(w + u * .30), tuple(e), .125, m, .150), bola(.125, tuple(w + u * .30), m, seg=24)]
    o = lebur(B, m, voksel, 6 if lengan else 3, 'tangan'); o.location = p; o.rotation_euler = _arah(jari, hadap); o.scale = (s,) * 3
    if kuku:
        n = mat('kuku', kuku, .3, lapis=.5)
        with Kumpul() as g:
            for c_, d in K: h = V((0, -1, 0)); h = (h - d * h.dot(d)).normalized(); bola(.027, tuple(c_ + h * .028 - d * .004), n, (.88, .30, 1.0), 20, _arah(d, -h))
        induk(g.isi, tuple(V(p)), _arah(jari, hadap), s)
    return o

def _kulit_wajah(w):
    """Kulit dengan pipi merona yang memudar halus."""
    m = mat('kulit', w, .55, sss=.15); n = m.node_tree.nodes; l = m.node_tree.links; k = n.new('ShaderNodeTexCoord'); D = []
    for s in (-1, 1): d = n.new('ShaderNodeVectorMath'); d.operation = 'DISTANCE'; d.inputs[1].default_value = (s * .345, -.45, -.145); l.new(k.outputs['Object'], d.inputs[0]); D.append(d)
    q = n.new('ShaderNodeMath'); q.operation = 'MINIMUM'; l.new(D[0].outputs['Value'], q.inputs[0]); l.new(D[1].outputs['Value'], q.inputs[1]); r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = .03; r.inputs[2].default_value = .19; r.inputs[3].default_value = .42; r.inputs[4].default_value = 0; l.new(q.outputs[0], r.inputs[0])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = warna(w); x.inputs[7].default_value = warna(campur(w, '#e8503f', .75)); l.new(r.outputs[0], x.inputs[0]); l.new(x.outputs[2], n['Principled BSDF'].inputs['Base Color']); return m
def _kepala(kulit, rambut='#2a1d18', gaya='pendek', raut='senyum', kerudung='#f4f4f0', janggut=None, mata='buka', lirik=(0, 0), kunyah=0, kumis=None, jenggot=None, jilbab_lebar=1):
    """Kepala boneka menghadap -y, pusatnya di titik nol, jari-jarinya kira-kira 0,6. raut: senyum, tenang, meringis, terbuka. mata: buka atau pejam."""
    k = _kulit_wajah(kulit); g = mat('mata', '#1c1512', .15, lapis=.8); al = mat('alis', campur(rambut, '#000000', .15), .8); bibir = mat('bibir', campur(kulit, '#8a2f28', .62), .6)
    if kunyah: lebur([bola(.60, (0, 0, 0), None, (1, .95, 1.05), 64), bola(.27, (kunyah * .305, -.285, -.20), None, (1, .95, .92), 40)], k, .03, 14, 'kepala')
    else: bola(.60, (0, 0, 0), k, (1, .95, 1.05), 64)
    bola(.095, (0, -.585, -.09), k, (.95, .9, .85), 24)
    if gaya != 'jilbab': [bola(.13, (s * .585, .03, -.05), k, (.45, .9, 1.15), 24) for s in (-1, 1)]
    muka = lambda x, z, d=0: (x, -(max(.0, 1 - (x / .60) ** 2 - (z / .63) ** 2)) ** .5 * .57 - d, z)
    for s in (-1, 1):
        x, z = s * .205 + lirik[0], .035 + lirik[1]
        if mata == 'pejam' or (mata == 'intip' and s == 1): pipa([muka(x + a, z - .012 - .035 * (1 - (a / .085) ** 2), .008) for a in (-.085, -.045, 0, .045, .085)], .018, al)
        else: bola(.07, muka(x, z, -.012), g, (.92, .5, 1.22), 28); bola(.02, muka(x - .022, z + .034, .028), pijar('kilau mata', '#ffffff', 1.3), seg=12)
        q = {'meringis': .055, 'tenang': .012, 'senyum': .012, 'terbuka': .02}[raut]; pipa([muka(s * a, .215 + b, .012) for a, b in ((.115, .0 + q), (.20, .035), (.30, .0 - q * .8))], .021, al)
    if raut == 'terbuka': bola(.075, muka(0, -.285, -.02), mat('mulut', '#6b231f', .6), (1.15, .4, .8), 24)
    else: h = {'senyum': .05, 'tenang': .012, 'meringis': -.034}[raut]; w = {'senyum': .135, 'tenang': .085, 'meringis': .09}[raut]; pipa([muka(a * w, -.275 + h * (a * a - .5), .006) for a in (-1, -.6, 0, .6, 1)], .018, bibir)
    r = mat('rambut', rambut, .65, benjol=.55, frek=8, jarak=.05)
    if gaya == 'pendek': lebur([bola(.655, (0, .115, .125), None, (1, .98, .97)), *[bola(b, (x, y, z), None, (1.25, .8, .75), 20, (0, c, 0)) for x, y, z, b, c in ((-.40, -.33, .40, .15, -.5), (-.20, -.44, .47, .155, -.2), (.03, -.475, .49, .155, .1), (.25, -.42, .46, .15, .35), (.43, -.29, .37, .14, .7))], *[bola(.13, (s * .565, -.05, .16), None, (.5, .9, 1.4), 20) for s in (-1, 1)]], r, .035, 5, 'rambut')
    elif gaya in ('kuncir', 'bob'):
        P = [bola(.665, (0, .115, .12), None, (1, .98, .98)), *[bola(b, (x, y, z), None, (1.3, .75, .8), 20, (0, c, 0)) for x, y, z, b, c in ((-.42, -.30, .36, .17, -.75), (-.24, -.43, .46, .16, -.35), (.02, -.48, .49, .16, 0), (.26, -.42, .45, .16, .35), (.44, -.28, .35, .16, .75))]]
        if gaya == 'bob': P += [bola(.25, (s * .53, .12, -.18), None, (.62, 1.25, 1.75), 24) for s in (-1, 1)] + [bola(.5, (0, .3, -.18), None, (1.1, .8, 1), 24)]
        else: P += [bola(.13, (s * .575, -.02, .1), None, (.5, .95, 1.9), 20) for s in (-1, 1)]
        lebur(P, r, .035, 5, 'rambut')
        if gaya == 'kuncir': bola(.12, (0, .70, .38), mat('ikat', '#e5484d', .5), seg=20); lebur([bola(.2, (0, .84, .36), None), pipa([(0, .8, .38), (.02, 1.06, .25), (.03, 1.12, -.2), (.02, 1.0, -.62)], .2, r, ujung=lambda t: 1 - .55 * t ** 2)], r, .035, 3, 'kuncir')
    elif gaya == 'jilbab': _jilbab(kerudung, jilbab_lebar)
    elif gaya == 'gondrong':   # rambut sebahu, dahinya terbuka
        P = [bola(.655, (0, .165, .075), None, (1, .97, 1), 48), bola(.52, (0, .30, -.25), None, (1.12, .75, 1.15), 32)]
        for q in (-1, 1): P += [bola(b, (q * x, y, z), None, seg=18) for x, y, z, b in ((.50, -.12, .22, .15), (.57, -.06, .02, .16), (.60, -.02, -.20, .17), (.57, .0, -.42, .18), (.60, .06, -.62, .17), (.50, .02, -.78, .15), (.38, .22, -.80, .19), (.30, -.36, .50, .12), (.12, -.42, .55, .11))]
        lebur(P, mat('rambut', rambut, .65, benjol=.8, frek=7, jarak=.07), .035, 4, 'rambut')
    elif gaya == 'ikal':       # rambut pendek keriting
        q = _acak(9); P = [bola(.635, (0, .13, .11), None, (1, .98, .98), 40)]
        for i in range(90):
            z = q.uniform(-.25, 1); a = q.uniform(0, 6.283); c = (1 - z * z) ** .5; d = V((c * cos(a), c * sin(a), z))
            if d.y < -.30 and d.z < .66: continue
            P.append(bola(q.uniform(.085, .125), tuple(V((0, .12, .09)) + d * .625), None, seg=12))
        lebur(P, r, .032, 2, 'rambut')
    if janggut: _janggut(janggut)
    if jenggot: lebur([bola(.12, (0, -.455, -.47), None, (1.35, .75, .85), 20), antara((0, -.46, -.50), (0, -.51, -.70), .115, None, .05), bola(.05, (0, -.51, -.70), None, seg=16), *[bola(.065, (q * .16, -.465, -.40), None, seg=16) for q in (-1, 1)]], mat('jenggot', jenggot, .75, benjol=.6, frek=9, jarak=.05), .02, 5, 'jenggot')
    if kumis: m = mat('kumis', kumis, .75, benjol=.6, frek=9); lebur([pipa([muka(q * a, -.205 - .03 * a * a / .04, .012) for a in (.01, .08, .15, .21)], .042, m, ujung=lambda t: 1.1 - .75 * t) for q in (-1, 1)], m, .014, 3, 'kumis')
def _jilbab(w, l=1):
    """Kerudung sekolah: membingkai wajah, lalu menutup leher, bahu, dan dada bagian atas."""
    m = mat('kerudung', w, .85, benjol=.12, frek=5, jarak=.04); o = lebur([bola(.70, (0, .165, .035), None, (1, 1, 1.03), 48), bubut([(0, -.2), (.55, -.25), (.52 * l, -.55), (.60 * l, -.85), (.78 * l, -1.12), (.86 * l, -1.36), (.80 * l, -1.42), (0, -1.38)], None, (0, .10, 0), seg=64)], m, .04, 10, 'kerudung'); o.scale = (1, .95, 1)
    a = bola(.52, (0, -.50, -.02), None, (.94, 1, 1.05), 40); lubangi(o, [a], m)
def _janggut(w):
    m = mat('janggut', w, .75, benjol=.7, frek=9, jarak=.05); lebur([*[bola(b, (x, y, z), None, seg=18) for x, y, z, b in ((-.46, -.25, -.22, .13), (.46, -.25, -.22, .13), (-.36, -.36, -.40, .17), (.36, -.36, -.40, .17), (-.17, -.44, -.52, .19), (.17, -.44, -.52, .19), (0, -.46, -.62, .2), (0, -.42, -.78, .15))], *[bola(.075, (s * .1, -.565, -.205), None, (1.5, .7, .6), 18, (0, s * .3, 0)) for s in (-1, 1)]], m, .03, 4, 'janggut')

def _boneka(pos=(0, 0, 0), putar=0, s=1, leher=(0, 0, 1.75), tangan=None, kaki=None, kepala=(0, 0, 0), baju='#f3f3ee', celana='#26386f', kulit='#c98d62', lengan='pendek', kerah=None, pendek=False, rok=False, sepatu='#2b2b33', kaus='#f3f3ee', sabuk=None, rompi=None, kancing=False, jas=None, sarung=None, besar=1, rebah=False, gulung=(.62, .62), jubah=False, kerah_lebar=None, ujung_lengan=None, serong=None, puntir=0, isi=None, kutub=None, lebar=1, luar=False, **wajah):
    """Tokoh mainan setinggi kira-kira 5,6 satuan (s = 1) yang menghadap kamera (-y); pinggulnya di titik nol, tangan kanannya di x negatif.
    leher: pangkal leher. tangan: dua (tengah telapak, arah jari, arah telapak menghadap, genggam), kanan lalu kiri. kaki: dua letak mata kaki.
    kepala: (toleh, tunduk, miring) dalam radian. isi: fungsi yang membuat benda pegangan di sumbu tokoh yang sama. luar: kausnya dikeluarkan, menutup pinggang celana."""
    tangan = tangan or (((-.66, -.12, .12), (.05, -.12, -1), (1, 0, 0), .3), ((.66, -.12, .12), (-.05, -.12, -1), (-1, 0, 0), .3)); kaki = kaki or ((-.21, 0, -2.08), (.21, 0, -2.08)); kutub = kutub or ((-.7, .75, -.45), (.7, .75, -.45))
    b, c, k, sp = mat('baju', baju, .8, benjol=.16, frek=16), mat('celana', celana, .85, benjol=.16, frek=16), mat('kulit', kulit, .55, sss=.15), mat('sepatu', sepatu, .45, lapis=.3); L = V(leher); u = L.normalized(); R = Matrix.Rotation(puntir, 3, 'Z')
    with Kumpul() as g:
        o = bubut([(0, -.12), (.34, -.10), (.425, .02), (.435, .30), (.425, .65), (.455, 1.05), (.47, 1.32), (.43, 1.52), (.31, 1.67), (.19, 1.75), (0, 1.76)], mat('rompi', rompi, .9, benjol=.25, frek=22) if rompi else b, seg=64, sudut=0); o.scale = (1.06 * lebar, .86 * lebar, L.length / 1.75); o.rotation_euler = _arah(u, R @ V((0, 1, 0)))
        if kancing: _kancing((1.06 * lebar, .86 * lebar, L.length / 1.75), _arah(u, R @ V((0, 1, 0))), kerah or baju)
        if jas: _jas(jas, lebar)
        if jubah: _jubah(b)
        if serong: _selempang(mat('toga', serong, .9, benjol=.12, frek=6))
        if kerah_lebar: _kerah_lebar(L, u, R, kerah_lebar)
        kapsul((-.17, 0, -.03), (.17, 0, -.03), .36 if jas else .32 if jubah or luar else .395, c); kep = L + (u * .67 if rebah else (u * .4 + V((0, 0, .6))).normalized() * .72) + V((0, -.05, 0)); antara(tuple(L - u * .12), tuple(kep), .175, k)
        if luar: o = bubut([(.43, .62), (.442, .36), (.470, .10), (.500, -.10), (.492, -.125), (.476, -.11), (.45, .08)], b, seg=64); o.scale = (1.06 * lebar, .88 * lebar, 1)
        if sabuk: o = bubut([(.40, 0), (.462, 0), (.462, .11), (.40, .11), (.40, 0)], mat('sabuk', sabuk, .5), (0, 0, -.01), seg=64); o.scale = (1.06 * lebar, .88 * lebar, 1); kubus((.15, .04, .13), (0, -.41 * lebar, .045), _besi('#d8c27a', .3), .015)
        if kerah: _kerah(L, u, mat('kerah', kerah, .8), R)
        with Kumpul() as h: _kepala(kulit, **wajah)
        induk(h.isi, tuple(kep), (kepala[1], kepala[2], kepala[0]), besar)
        for i, q in enumerate((-1, 1)):
            p, f, hd, gg = (*tangan[i], .35)[:4]; f = V(f).normalized(); bahu = L * .855 + R @ V((q * .47 * lebar, 0, 0)); gel = V(p) - f * .17; siku = _tekuk(bahu, gel, .80, .76, kutub[i])
            if lengan == 'panjang': kapsul(tuple(bahu), tuple(siku), .215, b, .19); antara(tuple(siku), tuple(gel - (gel - siku).normalized() * .05), .19, b, .155); antara(tuple(siku), tuple(gel), .12, k); (antara(tuple(gel.lerp(siku, .16)), tuple(gel.lerp(siku, .02)), .175, mat('ujung lengan', ujung_lengan, .85), .20, tumpul=.02) if ujung_lengan else None)
            else: t = bahu.lerp(siku, gulung[i]); kapsul(tuple(bahu), tuple(siku), .15, k, .147); bola(.225, tuple(bahu), b, seg=28); antara(tuple(bahu), tuple(t), .222, b, .235, tumpul=.03); kapsul(tuple(siku), tuple(gel), .142, k, .112)
            _telapak(p, f, hd, mat('sarung tangan', sarung, .4, lapis=.4) if sarung else k, q, gg)
            a = V(kaki[i]); pangkal = V((q * .20, 0, -.04)); lt = _tekuk(pangkal, a, 1.035, 1.02, (q * .12, -1, .35)); hadap = V((q * .10, -1, 0)).normalized()
            if rok or jubah: pass
            elif pendek: kapsul(tuple(pangkal), tuple(lt), .205, k, .172); antara(tuple(pangkal), tuple(pangkal.lerp(lt, .78)), .285, c, .29, tumpul=.03); kapsul(tuple(lt), tuple(a), .165, k, .125)
            else: kapsul(tuple(pangkal), tuple(lt), .23 if jas else .29, c, .22 if jas else .245); antara(tuple(lt), tuple(lt.lerp(a, .93)), .245, c, .215, tumpul=.03)
            if not jubah: antara(tuple(lt.lerp(a, .62 if pendek else .8)), tuple(a), .152, mat('kaus kaki', kaus, .9), .135)
            _sepatu(a, hadap, sp)
        if rok: _rok(kaki, c)
        if isi: isi()
    return induk(g.isi, pos, (0, 0, putar), s)
def _kancing(sk, rot, w):
    """Belahan kancing dan saku di dada kiri kemeja."""
    m = mat('saku', campur(w, '#8a90a0', .10), .85); B = [(.02, .425), (.30, .435), (.65, .425), (1.05, .455), (1.32, .47), (1.52, .43)]
    def muka(x, z):
        for (a, r), (b, q) in zip(B, B[1:]):
            if a <= z <= b: r = r + (q - r) * (z - a) / (b - a); break
        return x * sk[0], -(max(r * r - x * x, 0)) ** .5 * sk[1], z * sk[2]
    with Kumpul() as g:
        pipa([tuple(V(muka(0, z)) + V((0, -.002, 0))) for z in (.12, .35, .65, .95, 1.2, 1.45)], .022, m, sisi=3); [bola(.022, tuple(V(muka(0, z)) + V((0, -.022, 0))), mat('kancing', '#c9ccd4', .3, lapis=.5), (1, .5, 1), 14) for z in (.40, .72, 1.04, 1.34)]
        lembar(lambda i, j: tuple(V(muka(.11 + .21 * i, .93 + .25 * j)) + V((0, -.008, 0))), 8, 8, m, tebal=.022)
    return induk(g.isi, (0, 0, 0), rot)
def _jas(w, lebar=1):
    """Bagian bawah jas panjang petugas, sampai di atas lutut."""
    m = mat('jas', w, .85, benjol=.12, frek=12); o = bubut([(.44, .34), (.50, .12), (.565, -.10), (.60, -.40), (.625, -.80), (.645, -1.15), (.625, -1.17), (.60, -.80), (.57, -.40), (.53, -.10), (.46, .12), (.42, .34), (.44, .34)], m, seg=80); o.scale = (1.06 * lebar, .90 * lebar, 1)
    g = mat('belahan jas', campur(w, '#7f8aa0', .30), .9); pipa([(0, -.90 * lebar * r - .004, z) for r, z in ((.50, .12), (.565, -.10), (.60, -.40), (.625, -.80), (.645, -1.15))], .012, g, sisi=3); return o
def _jubah(m):
    """Jubah panjang berlipit dari dada sampai mata kaki."""
    R = [(1.60, .36), (1.42, .475), (1.05, .50), (.55, .50), (.10, .53), (-.6, .60), (-1.4, .69), (-2.18, .78)]
    def f(i, j):
        z = R[0][0] + (R[-1][0] - R[0][0]) * j
        for (a, p), (b, q) in zip(R, R[1:]):
            if b <= z <= a: r = p + (q - p) * (a - z) / (a - b); break
        t = 2 * pi * i; k = 1 + (.012 + .055 * j) * sin(13 * t + 1.3 * sin(2 * t) + 2 * j); return 1.06 * r * k * cos(t), .90 * r * k * sin(t), z
    return lembar(f, 156, 40, m)
def _selempang(m):
    """Kain toga menyerong dari pinggul kanan ke bahu kiri, berlipat-lipat."""
    def f(i, j):
        t = 2 * pi * i; c, s_ = cos(t), sin(t); z = .98 + .60 * c + (j - .5) * (.50 + .10 * c); r = .535 + .045 * sin(j * 21) * (.6 + .4 * sin(3 * t)) + .05 * (1 - (2 * j - 1) ** 2) + (.03 if z < .3 else 0); k = 1 - .30 * max(0, (z - 1.28) / .45) ** 1.5; return 1.06 * r * k * c, .93 * r * k * s_, z + .10 * max(0, c) ** 3
    return lembar(f, 110, 40, m, tebal=.03)
def _kerah_lebar(L, u, R, w):
    """Kerah putih lebar abad ke-17 yang rebah di bahu, tepinya berenda."""
    m = mat('kerah renda', w, .8, benjol=.1, frek=20); T = [(.20, -.05), (.30, -.08), (.46, -.155), (.62, -.27), (.70, -.40)]
    def f(i, j):
        t = 2 * pi * i; x = j * (len(T) - 1); k = min(int(x), len(T) - 2); a, b = T[k], T[k + 1]; q = x - k; r = a[0] + (b[0] - a[0]) * q; z = a[1] + (b[1] - a[1]) * q; e = max(0, j - .72) / .28; r += .022 * e * sin(26 * t); return 1.02 * r * cos(t), .84 * r * sin(t), z - .06 * e * abs(sin(t)) + .012 * sin(9 * t) * j
    with Kumpul() as g: lembar(f, 208, 18, m, tebal=.03)
    return induk(g.isi, tuple(L), _arah(u, R @ V((0, 1, 0))))
def _sepatu(a, hadap, m):
    with Kumpul() as g: bola(.27, (0, -.13, -.08), m, (.74, 1.42, .72), 32); bola(.28, (0, -.13, -.19), mat('sol', '#ececea', .6), (.76, 1.42, .26), 32)
    induk(g.isi, tuple(a), (0, 0, math.atan2(hadap.x, -hadap.y)))
def _kerah(L, u, m, R):
    """Kerah kemeja: pita di pangkal leher dan dua lidah di depan."""
    with Kumpul() as g:
        bubut([(.20, -.10), (.33, -.16), (.36, -.13), (.25, .02), (.20, .03), (.20, -.10)], m, seg=48); [lempeng([(0, 0), (s * .22, .05), (s * .30, -.12), (s * .13, -.27)][::s], .035, m, (0, -.335, -.03), (pi / 2 - .5, 0, 0), tumpul=.012) for s in (-1, 1)]
    induk(g.isi, tuple(L - u * .02), _arah(u, R @ V((0, 1, 0))))
def _rok(kaki, m):
    """Rok panjang: mengikuti paha dan tungkai yang duduk, atau jatuh lurus saat berdiri."""
    P = []
    for q, a in zip((-1, 1), kaki): a = V(a); p = V((q * .18, 0, -.04)); l = _tekuk(p, a, 1.035, 1.02, (q * .1, -1, .35)); P += [kapsul_(p, l, .33, .32), kapsul_(l, l.lerp(a, .86), .32, .36)]
    B = [o for x in P for o in x]; a, b = [V(x) for x in kaki]; B.append(bola(.40, (0, 0, -.05), None, (1.15, 1, .9))); l = (_tekuk((-.18, 0, -.04), a, 1.035, 1.02, (-.1, -1, .35)) + _tekuk((.18, 0, -.04), b, 1.035, 1.02, (.1, -1, .35))) * .5; t = (a + b) * .5
    B += kapsul_(V((0, 0, -.04)), l, .33, .33) + kapsul_(l, l.lerp(t, .86), .33, .36)
    lebur(B, m, .06, 8, 'rok')
def kapsul_(p, q, r, r2): return [antara(tuple(p), tuple(q), r, None, r2, tumpul=0), bola(r, tuple(p), None, seg=24), bola(r2, tuple(q), None, seg=24)]

# ---------- pembantu bentuk ----------
def _tutup(P, n=8):
    """Kurva tertutup yang halus (Catmull-Rom) lewat titik-titik P."""
    H = []; k = len(P)
    for i in range(k):
        a, b, c, d = P[i - 1], P[i], P[(i + 1) % k], P[(i + 2) % k]
        for j in range(n): t = j / n; H.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3) for q in (0, 1)))
    return H
def _di_dalam(x, y, P):
    r = False
    for (a, b), (c, d) in zip(P, P[1:] + P[:1]):
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: r = not r
    return r
def _jarak_tepi(x, y, P):
    m = 1e9
    for (a, b), (c, d) in zip(P, P[1:] + P[:1]): e, f = c - a, d - b; t = max(0, min(1, ((x - a) * e + (y - b) * f) / (e * e + f * f + 1e-12))); m = min(m, (x - a - t * e) ** 2 + (y - b - t * f) ** 2)
    return m ** .5
def _lembar_bentuk(P, langkah, angkat, m, tebal=0, nama='lembar bentuk'):
    """Lembaran dengan garis tepi P (x, y) yang bagian dalamnya diisi jala segitiga rapat, lalu setiap titiknya dipindah oleh angkat(x, y) -> (x, y, z)."""
    from mathutils.geometry import delaunay_2d_cdt
    X, Y = [q[0] for q in P], [q[1] for q in P]; T = [Vector(q) for q in P]; n = len(P); nx, ny = int((max(X) - min(X)) / langkah), int((max(Y) - min(Y)) / langkah)
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = min(X) + (i + .5 * (j % 2)) * langkah, min(Y) + j * langkah
            if _di_dalam(x, y, P) and _jarak_tepi(x, y, P) > langkah * .45: T.append(Vector((x, y)))
    v, _, f, *_ = delaunay_2d_cdt(T, [(i, (i + 1) % n) for i in range(n)], [], 1, 1e-6); o = jala(nama, [angkat(*q) for q in v], [tuple(q) for q in f], m, sudut=0)
    if tebal: t = o.modifiers.new('t', 'SOLIDIFY'); t.thickness = tebal; t.offset = 0
    return o
def _jonjot(daftar, m, sisi=6, nama='jonjot'):
    """Banyak jari kecil dalam satu jala. daftar: [(pangkal, arah, panjang, jari-jari)]."""
    v, f = [], []; C = ((0, 1), (.55, 1.0), (.82, .86), (.96, .5))
    for p, d, l, r in daftar:
        p, d = V(p), V(d).normalized(); a = d.orthogonal().normalized(); b = d.cross(a); i = len(v)
        for t, k in C: v += [tuple(p + d * l * t + (a * cos(2 * pi * j / sisi) + b * sin(2 * pi * j / sisi)) * r * k) for j in range(sisi)]
        v.append(tuple(p + d * l)); f += [(i + q * sisi + j, i + q * sisi + (j + 1) % sisi, i + (q + 1) * sisi + (j + 1) % sisi, i + (q + 1) * sisi + j) for q in range(3) for j in range(sisi)] + [(i + 3 * sisi + j, i + 3 * sisi + (j + 1) % sisi, i + 4 * sisi) for j in range(sisi)]
    return jala(nama, v, f, m, sudut=0)
def _campur_letak(m, basah, sumbu, a, b, goyang=.3, frek=1.2, kasar=None):
    """Mengubah warna bahan m menjadi `basah` di sisi a dan tetap kering di sisi b sepanjang sumbu (0 x, 1 y, 2 z); batasnya bergelombang."""
    n = m.node_tree.nodes; l = m.node_tree.links; p = n['Principled BSDF']; asal = p.inputs['Base Color'].links[0].from_socket if p.inputs['Base Color'].links else None; k = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Position'], s.inputs[0])
    t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = frek; t.inputs['Detail'].default_value = 3; l.new(k.outputs['Position'], t.inputs['Vector']); c = n.new('ShaderNodeMath'); c.operation = 'MULTIPLY_ADD'; c.inputs[1].default_value = goyang * 2; l.new(t.outputs['Fac'], c.inputs[0]); l.new(s.outputs[sumbu], c.inputs[2])
    r = n.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'; r.inputs[1].default_value = a + goyang; r.inputs[2].default_value = b + goyang; r.inputs[3].default_value = 1; r.inputs[4].default_value = 0; l.new(c.outputs[0], r.inputs[0])
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = p.inputs['Base Color'].default_value; x.inputs[7].default_value = warna(basah); l.new(r.outputs[0], x.inputs[0]); (l.new(asal, x.inputs[6]) if asal else None); l.new(x.outputs[2], p.inputs['Base Color'])
    if kasar is not None: y = n.new('ShaderNodeMapRange'); y.inputs[3].default_value = p.inputs['Roughness'].default_value; y.inputs[4].default_value = kasar; l.new(r.outputs[0], y.inputs[0]); l.new(y.outputs[0], p.inputs['Roughness'])
    return m
def _jendela(x, y, z, w, h, luar=None, kusen='#f4efe4', sinar=1.5, tirai=None, kisi=(1, 1)):
    """Jendela di dinding: langit terang, pepohonan jauh, bingkai, dan tirai. (x, y, z) tengahnya, y muka dindingnya."""
    from adegan_campuran8 import _gradasi
    kubus((w, .04, h), (x, y - .02, z), luar or _gradasi('#ffe9c2', '#9fd2f7', z - h * .5, z + h * .4), 0); k = mat('kusen', kusen, .5, lapis=.2); b = .13
    for s in (-1, 1): kubus((b, .22, h + 2 * b), (x + s * (w / 2 + b / 2), y - .1, z), k, .03); kubus((w, .22, b), (x, y - .1, z + s * (h / 2 + b / 2)), k, .03)
    kubus((w + .7, .42, .1), (x, y - .2, z - h / 2 - b - .03), k, .03)
    for i in range(1, kisi[0] + 1): kubus((.07, .1, h), (x - w / 2 + w * i / (kisi[0] + 1), y - .08, z), k, .01)
    for i in range(1, kisi[1] + 1): kubus((w, .1, .07), (x, y - .062, z - h / 2 + h * i / (kisi[1] + 1)), k, .01)
    if tirai:
        t = mat('tirai' + tirai, tirai, .85, sss=.2, benjol=.08, frek=8); antara((x - w / 2 - .75, y - .38, z + h / 2 + .38), (x + w / 2 + .75, y - .38, z + h / 2 + .38), .05, kayu('batang tirai', '#b98046', '#7a4c25', 1, 'X'))
        for s in (-1, 1): lembar(lambda i, j: (x + s * (w / 2 + .62 - (i * (.95 - .45 * sin(pi * min(1, j * 1.25)) ** 2 * (1 if j < .8 else 1)))), y - .38 + .07 * sin(i * 34), z + h / 2 + .38 - j * (h + .75)), 60, 24, t, tebal=.02)

# ---------- pembuka 1 sampai 4 ----------
def _sendok_makan(pos, rot=0, u=1, m=None):
    """Sendok makan rebah; ujung cekungannya ke -y, gagangnya ke +y, panjangnya 3,6 u."""
    b = m or _besi('#d6dae2', .16)
    def f(i, j): a = 2 * pi * i + pi / 2; q = j ** .8; return .46 * q * cos(a) * (1 - .10 * sin(a)), .68 * q * sin(a), .20 * q ** 2.4
    with Kumpul() as g: lembar(f, 48, 12, b, tebal=.035); pipa([(0, .60, .19), (0, .86, .25), (0, 1.3, .30), (0, 2.1, .24), (0, 2.9, .10)], .07, b, ujung=lambda t: .75 + 1.0 * t ** 2)
    return induk(g.isi, pos, (0, 0, rot), u)
def _bakso():
    """Satu butir bakso; dipakai dua kali supaya keduanya persis sama."""
    m = mat('bakso', '#b39c84', .42, lapis=.55, sss=.2, benjol=.45, frek=10, jarak=.03, ragam=.10, gelap='#a48c74', frek2=6); return bola(.82, (0, 0, 0), m, (1, 1, .97), 96, goyang=.04, frek=3.5)
def _mangkuk_kuah(x, y, pinggir, b, asal):
    from adegan_campuran8 import _lengkung
    luar = _lengkung([(.84, 0), (.86, .14), (.80, .22), (1.22, .40), (1.68, .80), (1.90, 1.20), (1.98, 1.44)], 8); dalam = _lengkung([(1.90, 1.46), (1.80, 1.18), (1.56, .82), (1.12, .48), (.5, .36), (0, .34)], 8); k = _keramik('#f8f5ee')
    bubut([(0, .06), (.74, .06), (.78, 0)] + luar + [(1.955, 1.49), (1.92, 1.49)] + dalam, k, (x, y, 0), seg=128)
    w = mat('pinggir' + pinggir, pinggir, .22, lapis=.8); bubut([(1.875, 1.14), (1.93, 1.24), (1.992, 1.44), (1.965, 1.505), (1.915, 1.505), (1.88, 1.42), (1.80, 1.17), (1.875, 1.14)], w, (x, y, 0), seg=128); bubut([(1.80, .985), (1.838, 1.04), (1.815, 1.045), (1.775, .99), (1.80, .985)], w, (x, y, 0), seg=128)
    # kuah, bawang goreng, dan irisan daun bawang
    z = .80; bubut([(0, .35), (.5, .37), (1.1, .49), (1.50, .795), (1.52, z), (0, z)], mat('kuah', '#f2c26b', .06, lapis=1, tembus=.45, ior=1.33), (x, y, 0), seg=96); r = _acak(b)
    o = bpy.data.objects.new('bakso', asal.data); kol.objects.link(o); o.location = (x, y, 1.12)
    hj, pt, bw = mat('daun bawang', '#5fae3f', .5, lapis=.3), mat('dalam daun bawang', '#d5e8a8', .5, lapis=.3), mat('bawang goreng', '#a8602a', .7, benjol=.5, frek=20, ragam=.4, gelap='#7a3f18'); mn = mat('minyak', '#efb95a', .05, lapis=1, alfa=.55)
    T = []
    while len(T) < 26:
        a, q = r.uniform(0, 6.28), r.uniform(.93, 1.40)
        p = (q * cos(a), q * sin(a))
        if all((p[0] - c) ** 2 + (p[1] - d) ** 2 > .19 ** 2 for c, d in T): T.append(p)
    for i, (a, c) in enumerate(T):
        P = (x + a, y + c, z + .012)
        if i < 11: q = r.uniform(.085, .115); R = (r.uniform(-.35, .35), r.uniform(-.35, .35), 0); bubut([(q * .60, 0), (q, 0), (q, .075), (q * .60, .075), (q * .60, 0)], hj, P, seg=20, rot=R); bubut([(q * .52, .01), (q * .68, .01), (q * .68, .078), (q * .52, .078), (q * .52, .01)], pt, P, seg=20, rot=R)
        elif i < 19: bola(.13, P, bw, (1.1, .62, .22), 16, (r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(0, 6)), goyang=.35)
        else: silinder(r.uniform(.05, .11), .008, P, mn, .003, seg=24)
def c8s_bakso():
    """Dua mangkuk bakso di meja warung. Baksonya kembar; hanya warna pinggir mangkuknya yang berbeda."""
    b = _bakso(); _mangkuk_kuah(-2.55, 0, '#2f62d9', 3, b); _mangkuk_kuah(2.55, 0, '#2fa05a', 8, b); b.location = (0, 0, -30); b.hide_render = True
    for x, q in ((-2.55, 1), (2.55, 4)): _uap(x, .9, 1.5, 2.8, 2.7, .26, q)
    # sendok di atas lap bergaris, sambal, jeruk limau, dan botol
    from adegan_campuran8 import _kain, _piring
    _kain('#f4efe2', '#d9493a', (5.0, 1.35), (0, -2.75, .02), .03); _sendok_makan((-1.25, -2.75, .06), -pi / 2, 1.0)
    _piring(.0, 2.25, .02, .85); _gundukan(0, 2.25, .1, .62, .34, mat('sambal', '#c93a1e', .35, lapis=.6, benjol=.9, frek=14, jarak=.05, ragam=.5, gelap='#8f1f10', frek2=9), .12, 7, 50)
    j, jd = mat('limau', '#5d9e3a', .45, benjol=.5, frek=22, jarak=.015, lapis=.3), mat('daging limau', '#cfe08a', .3, lapis=.6, sss=.3)
    for x, y, q in ((1.35, 2.5, .3), (-1.35, 2.55, -.4)): bubut([(0, -.36), (.20, -.31), (.35, -.12), (.38, 0), (0, 0)], j, (x, y, .36), rot=(-.55, 0, q), seg=40); silinder(.335, .012, (x, y, .36), jd, .004, (-.55, 0, q), 40)
    for x, y, w, tt, h in ((-5.35, 2.9, '#3a1c12', '#e0b02e', 2.35), (-4.3, 3.5, '#c2361f', '#2f8a4a', 2.1)):
        bubut([(0, 0), (.50, 0), (.54, .08), (.54, h * .58), (.42, h * .70), (.17, h * .86), (.16, h), (0, h)], mat('botol' + w, w, .12, lapis=1), (x, y, 0), seg=64); bubut([(0, 0), (.21, 0), (.21, .28), (.09, .34), (.05, .62), (0, .62)], mat('tutup' + tt, tt, .35, lapis=.4), (x, y, h - .02), seg=40); bubut([(.545, h * .16), (.552, h * .17), (.552, h * .5), (.545, h * .51)], mat('etiket' + w, '#f6ecd2', .7), (x, y, 0), seg=64)
    bubut([(0, 0), (.80, 0), (.86, .08), (.95, 1.3), (.90, 1.3), (.82, .14), (0, .12)], mat('tempat sendok', '#2f8fa8', .4, lapis=.5), (5.3, 3.0, 0), seg=64); r = _acak(5); [(antara((5.3 + a * .5, 3.0 + c * .5, .3), (5.3 + a, 3.0 + c, 2.05 + e), .05, _besi('#d3d8e0', .2)), bola(.2, (5.3 + a * 1.08, 3.0 + c * 1.08, 2.27 + e), _besi('#d3d8e0', .2), (.8, .3, 1.35), 24)) for a, c, e in ((-.5, .1, .1), (-.15, -.35, 0), (.25, .2, .25), (.55, -.15, .05))]
    for i in range(9): kubus((26, 1.52, .3), (r.uniform(-.6, .6), -5.4 + i * 1.56, -.15), kayu(f'papan {i}', *random.choice((('#c98d52', '#96612f'), ('#d19a60', '#9f6a38'), ('#bf8349', '#8b5829'))), .55, 'X', .42, .3), .04)
    kubus((60, .3, 26), (0, 9.4, 9), mat('dinding warung', '#2f8f86', .9), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .6); lampu((-7, -5, 9), 1150, 3.5, '#fff0d8', (0, .5, 0)); lampu((8, -3, 6), 300, 5, '#dbe8ff', (0, 1, 0)); kamera((0, -11.4, 7.3), (0, .32, .92), 42.5, 6.5, (0, -.6, 1.2)); return dict(terang=.12)

def _roti(gigit=True, s=1):
    """Selembar roti tawar tegak (bidang xz), lebarnya 1 dan tingginya 1; tengahnya di titik nol. Gigitannya di tepi atas."""
    from adegan_gerak import profil
    def garis(k, dalam):
        c = .07 - k * .6; bw = [(-.43 + k + c - c * sin(a), -.5 + k + c - c * cos(a)) for a in [pi / 2 * i / 5 for i in range(6)]][::-1]; sisi = [(.43 - k, -.2), (.43 - k, .10), (.465 - k, .16), (.495 - k, .24), (.50 - k, .32), (.475 - k, .40 - k * .4), (.42 - k * .7, .462 - k * .8)]
        P = bw + [(-x, z) for x, z in bw[::-1]] + sisi + [(x, .5 - k - .03 * (x / .4) ** 4) for x in [.36 - .015 * i for i in range(49)]] + [(-x, z) for x, z in sisi[::-1]]
        return [(x, min([z] + [f - max(r * r - (x - e) ** 2, 0) ** .5 + dalam for e, f, r in ((.05, .51, .155), (.24, .42, .175), (.44, .46, .165)) if abs(x - e) < r])) for x, z in P] if gigit else P
    kr = mat('kulit roti', '#bd7631', .7, benjol=.4, frek=16, ragam=.35, gelap='#94561f', frek2=5); r = mat('isi roti', '#fbe8c4', .95, benjol=.8, frek=24, jarak=.02, ragam=.25, gelap='#efd3a0', frek2=18)
    with Kumpul() as g: profil(garis(0, -.035), .17, kr, 0, .02); profil(garis(.055, 0), .185, r, 0, .012)
    return g.isi
def _telur(x, y, z, u=1):
    """Telur mata sapi."""
    P = _tutup([(.72 * (1 + .16 * sin(3 * a + 1) + .10 * sin(5 * a)) * cos(a), .66 * (1 + .14 * sin(2 * a) + .08 * cos(5 * a)) * sin(a)) for a in [2 * pi * i / 14 for i in range(14)]], 5)
    with Kumpul() as g: _lembar_bentuk(P, .07, lambda a, b: (a, b, .10 * (1 - math.exp(-_jarak_tepi(a, b, P) / .06))), mat('putih telur', '#fffdf5', .3, sss=.3, lapis=.5)); bola(.27, (.04, .02, .08), mat('kuning telur', '#f5a417', .18, sss=.3, lapis=.8), (1, 1, .72), 32)
    return induk(g.isi, (x, y, z), (0, 0, 0), u)
def _pisang_sisir(pos, rot=0, u=1, n=4):
    m = mat('kulit pisang', '#f2c52e', .5, lapis=.25, ragam=.25, gelap='#d99a1c', frek=5); h = mat('ujung pisang', '#5a4420', .8)
    with Kumpul() as g:
        for i in range(n):
            q = (i - (n - 1) / 2) * .34; P = [(-1.0 + .0 * i, .06 * q, .50), (-.62, q * .55, .34), (0, q * 1.05, .20), (.6, q * 1.15, .30), (1.02, q * 1.05, .62)]; pipa(P, .17, m, ujung=lambda t: .42 + .62 * max(0, sin(pi * min(1, .1 + t * .95))) ** .55); bola(.07, P[-1], h, seg=14)
        antara((-1.32, 0, .60), (-.92, 0, .47), .09, h, .13)
    return induk(g.isi, pos, (0, 0, rot), u)
def c8s_sarapan_pagi():
    """Senin pukul 07.00: seorang anak berseragam duduk di meja makan dan mengunyah gigitan pertama rotinya."""
    from adegan_tatasurya7 import _jam_dinding
    from adegan_campuran8 import _piring
    def isi(): induk(_roti(), (-.02, -1.0, 1.50), (-.22, 0, .03), .98)
    T = (((-.54, -1.12, 1.36), (1, .16, .42), (.1, 1, .25), .22), ((.54, -1.12, 1.36), (-1, .16, .42), (-.1, 1, .25), .22))
    _boneka((.1, 1.0, 1.55), -.12, 1, tangan=T, kaki=((-.3, -1.05, -1.2), (.3, -1.05, -1.2)), kepala=(0, .05, .05), kerah='#ffffff', rompi='#2b4180', kutub=((-.8, .1, -1), (.8, .1, -1)), isi=isi, raut='senyum', kunyah=1)
    k = kayu('kursi', '#b06d3a', '#7a4623', .9, 'Z', .5, .3); [antara((x, 1.62, .4), (x, 1.75, 3.72), .11, k, .09) for x in (-.72, .92)]; [kubus((1.62, .12, .34), (.1, 1.72, z), kayu('kursi datar', '#b06d3a', '#7a4623', .9, 'X', .5, .3), .05) for z in (3.45, 2.75)]
    # hidangan di meja
    z = 2.0; kubus((14, 4.6, .22), (0, -1.75, z - .11), kayu('meja makan', '#c98d52', '#96612f', .6, 'X', .4, .3), .06); kubus((2.6, 1.6, .03), (-2.15, -1.15, z + .015), mat('alas piring', '#2f8f86', .9, benjol=.4, frek=50, jarak=.01), .012)
    _piring(-2.15, -1.1, z + .03, .86); _telur(-2.38, -1.24, z + .08, .68)
    with Kumpul() as g: [setattr(o, 'location', (0, 0, 0)) for o in _roti(False)]
    induk(g.isi, (-1.74, -.86, z + .19), (pi / 2 - .16, 0, .5), .78)
    _gelas((1.62, -1.0, z), .32, .95, .74, mat('susu', '#fdfaf2', .3, sss=.3)); _pisang_sisir((2.46, -1.05, z), .30, .62)
    # jam, jendela, dan cahaya pagi
    from adegan_campuran8 import _gradasi
    w = 3.4; _jam_dinding((2.55, w - .1, 4.58), .78, 7, 0, '#d9493a'); _jendela(-2.95, w, 4.35, 2.2, 2.3, _gradasi('#ffcf8c', '#a9d8f8', 3.7, 5.2), tirai='#e9785a')
    for x, zz, q, c in ((-3.75, 3.35, .50, '#7fb95c'), (-3.15, 3.22, .42, '#94c96c'), (-2.4, 3.3, .46, '#74ad54'), (-1.95, 3.3, .34, '#94c96c')): bola(q, (x, w - .06, zz), pijar('kebun' + c, c, .95), (1, .04, .9), 28, goyang=.12)
    bola(.30, (-2.62, w - .05, 3.86), pijar('matahari pagi', '#ffd257', 2.0), (1, .03, 1), 32)
    kubus((60, .3, 26), (0, w + .15, 9), mat('dinding pagi', '#f3d592', .95), 0); langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .62); lampu((-7.5, -4.5, 8), 900, 2.2, '#ffdca0', (.2, 1, 3)); lampu((7, -6, 6), 260, 5, '#dbe8ff', (0, 1, 3)); kamera((0, -9.4, 4.75), (0, 0, 3.37), 46); return dict(terang=.22)

def _daun_pepaya(u=1, sudut=(-2.30, -1.55, -.78, 0, .78, 1.55, 2.30), panjang=(.70, .86, .96, 1.05, .96, .86, .70)):
    """Garis tepi dan tulang daun pepaya: tujuh cuping yang masing-masing bercangap lagi. Pangkal tangkainya di (0, 0), cuping tengahnya ke +y."""
    sisi = [(.24, .050), (.36, .085), (.47, .165), (.585, .225), (.555, .125), (.60, .100), (.68, .150), (.775, .195), (.735, .095), (.79, .075), (.90, .115), (.870, .048)]; P, T = [], []
    for a, L in zip(sudut, panjang):
        d, e = (sin(a), cos(a)), (cos(a), -sin(a)); q = lambda t, w: ((d[0] * t + e[0] * w) * L * u, (d[1] * t + e[1] * w) * L * u)
        P += [q(t, -w) for t, w in sisi] + [q(1, 0)] + [q(t, w) for t, w in reversed(sisi)]; T.append(([q(.0, 0), q(.33, 0), q(.66, 0), q(.985, 0)], .022))
        for t0, (t1, w1) in ((.36, (.565, .205)), (.56, (.755, .175)), (.75, (.885, .100))): T += [([q(t0, 0), q((t0 + t1) / 2, s * w1 * .45), q(t1, s * w1)], .012) for s in (-1, 1)]
    return P + [(.05 * u, -.10 * u), (0, -.05 * u), (-.05 * u, -.10 * u)], T
def _pasang_daun(m, tulang, angkat, u, **w):
    P, T = _daun_pepaya(u, **w); o = _lembar_bentuk(P, .055 * u, angkat, m, .014 * u)
    for Q, r in T:
        H = []
        for a, b in zip(Q, Q[1:]): H += [(a[0] + (b[0] - a[0]) * t / 6, a[1] + (b[1] - a[1]) * t / 6) for t in range(6)]
        pipa([tuple(V(angkat(*q)) + V((0, 0, .010 * u))) for q in H + [Q[-1]]], r * u, tulang, sisi=3, ujung=lambda t: 1 - .7 * t)
    return o
def c8s_daun_pepaya():
    """Sepotong daging di talenan, separuhnya tertutup daun pepaya. Di belakangnya pepaya muda yang digores dan mengeluarkan getah putih."""
    A, B, R, H, z0 = 2.15, 1.25, .55, 1.0, .34      # setengah panjang dan lebar daging, lengkung sudutnya, tebalnya, tinggi talenan
    def jarak(x, y): a, b = max(abs(x) - A + R, 0), max(abs(y) - B + R, 0); return math.hypot(a, b) + min(max(abs(x) - A, abs(y) - B) + R, 0) - R, (math.copysign(a, x), math.copysign(b, y))
    def selimut(x, y):
        """Daun rebah di atas daging lalu turun mengikuti sisinya."""
        d, (a, b) = jarak(x, y); g = .05 * noise.noise(Vector((x * 1.3, y * 1.3, 3)))
        if d <= 0 or (a, b) == (0, 0): return x, y, z0 + H + .035 + g * .6
        k = math.hypot(a, b); ux, uy = a / k, b / k; turun = min(d, (H + .02) / .93); h = z0 + H + .035 - turun * .93 - .10 * (1 - math.exp(-d / .2)) * 0; datar = max(d - turun, 0); s = turun * .38 + datar * .98; q = d - s; return x - ux * q, y - uy * q, max(h, z0 + .05) + (g + .06 * sin(5 * d) if datar else g * .4)
    # daging: badan merah, urat lemak, dan lapisan lemak di satu sisi
    m = mat('daging', '#c4474a', .38, lapis=.35, sss=.2, benjol=.35, frek=7, jarak=.03); _marmer(m)
    d = lebur([kubus((2 * A - .1, 2 * B - .1, H), (0, 0, z0 + H / 2), None, .34, seg=6), bola(.75, (1.35, .25, z0 + .62), None, (1, 1.1, .62)), bola(.7, (-1.2, -.3, z0 + .60), None, (1.1, 1, .62)), bola(.62, (1.62, -.70, z0 + .42), None, (1.05, .85, .72)), bola(.5, (.3, -1.0, z0 + .42), None, (1.6, .6, .8)), bola(.55, (2.05, .35, z0 + .46), None, (.7, 1.1, .75))], m, .05, 8, 'daging')
    lebur([pipa([(.1, 1.12, z0 + .80), (.9, 1.16, z0 + .84), (1.65, 1.02, z0 + .80), (2.18, .60, z0 + .70), (2.27, -.02, z0 + .60), (2.16, -.62, z0 + .50)], .19, mat('x', '#ffffff'), ujung=lambda t: .35 + .75 * sin(pi * t) ** .6)], mat('lemak', '#efd3b4', .42, lapis=.35, sss=.3, benjol=.35, frek=7, ragam=.3, gelap='#e0ab8c', frek2=4), .04, 5, 'lemak')
    hijau = mat('daun pepaya', '#4f9c3c', .55, lapis=.2, sss=.1, ragam=.4, gelap='#37792b', frek=5, benjol=.25); hijau2 = mat('daun pepaya bawah', '#5dab47', .6, sss=.1, ragam=.3, gelap='#438a33', frek=5, benjol=.25); tl = mat('tulang daun', '#cfe08c', .6)
    P = V((-1.05, .25, 0)); c, s = cos(-2.0), sin(-2.0); putar = lambda x, y: (x * c - y * s, x * s + y * c)
    def atas(x, y): x, y = putar(x, y); return selimut(x + P.x, y + P.y)
    _pasang_daun(hijau, tl, atas, 2.75)
    def bawah(x, y): x, y = putar(-x, y); return x - 1.6, y - .25, z0 + .035 + .06 * (1 + noise.noise(Vector((x * .9, y * .9, 8)))) + .05 * max(0, math.hypot(x, y) - 1.8)
    _pasang_daun(hijau2, tl, bawah, 3.0); q = Vector(selimut(P.x, P.y)); pipa([tuple(q), tuple(q + V((-.1, .5, .28))), tuple(q + V((-.6, 1.4, .30))), tuple(q + V((-1.3, 2.5, -.25)))], .075, mat('tangkai daun', '#b9d47a', .5, lapis=.3), ujung=lambda t: .85 + .35 * t)
    kubus((8.4, 5.0, .34), (0, 0, .17), kayu('talenan', '#dba96a', '#ab7440', .6, 'X', .5, .2), .12); _pisau((3.45, .15, z0 + .03), 1.45, .95)
    _pepaya_muda((2.7, 3.5, 1.02), .12)
    _dapur('#e9e2d2'); kamera((-.1, -9.6, 7.0), (0, .55, .75), 43); return dict(terang=.1)
def _pisau(pos, rot=0, u=1):
    """Pisau dapur rebah; gagangnya ke -x, ujungnya ke +x, panjangnya 4 u."""
    from adegan_gerak import profil
    with Kumpul() as g: o = lempeng([(-.1, .24), (-.1, -.29)] + _lengkung([(.9, -.30), (1.45, -.26), (1.92, -.14), (2.26, .03), (2.50, .215)], 6) + [(2.44, .24)], .05, _besi('#dfe4ec', .14), tumpul=.010); kubus((1.55, .40, .20), (-.85, -.01, .02), kayu('gagang pisau', '#7a4a2c', '#4d2c18', 1.2, 'X', .4, .4), .09); [silinder(.05, .012, (x, -.01, .12), _besi('#dfe4ec', .2), .004, seg=20) for x in (-1.3, -.85, -.4)]
    return induk(g.isi, pos, (0, 0, rot), u)
def _marmer(m):
    """Urat lemak tipis di badan daging."""
    n = m.node_tree.nodes; l = m.node_tree.links; p = n['Principled BSDF']; k = n.new('ShaderNodeTexCoord'); g = n.new('ShaderNodeMapping'); g.inputs['Scale'].default_value = (.38, 1.2, 1.3); l.new(k.outputs['Object'], g.inputs[0]); t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = 1.25; t.inputs['Detail'].default_value = 4; t.inputs['Distortion'].default_value = .9; l.new(g.outputs[0], t.inputs['Vector'])
    from kit import _jenjang
    r = _jenjang(n, [(.0, '#a8343a'), (.42, '#c0474a'), (.492, '#cb5654'), (.506, '#e9b5a4'), (.518, '#cc5a58'), (.62, '#bd4246'), (1, '#a8343a')]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color'])
def _pepaya_muda(pos, rot=0, u=1):
    """Pepaya muda hijau yang rebah, digores tiga kali; getah putihnya menetes."""
    L = [(0, .10), (.04, .30), (.12, .55), (.28, .80), (.48, .96), (.66, .98), (.82, .80), (.93, .48), (.985, .20), (1, .04)]
    def rr(t):
        for (a, b), (c, d) in zip(L, L[1:]):
            if t <= c: k = (t - a) / (c - a); k = k * k * (3 - 2 * k); return b + (d - b) * k
        return L[-1][1]
    f = lambda t, a, e=0: ((t - .5) * 4.2, -(rr(t) * (1 + .018 * cos(5 * a)) + e) * cos(a), (rr(t) * (1 + .018 * cos(5 * a)) + e) * sin(a))
    with Kumpul() as g:
        lembar(lambda i, j: f(j, 2 * pi * i), 72, 60, mat('pepaya muda', '#5f9f3e', .42, lapis=.4, benjol=.12, frek=8, ragam=.5, gelap='#3f7d2c', frek2=2.2)); antara((-2.35, 0, .02), (-2.05, 0, 0), .10, mat('tangkai buah', '#8aa04c', .7), .13)
        gt = mat('getah', '#fffef8', .25, sss=.4, lapis=.7)
        for i, t in enumerate((.36, .48, .60)):
            pipa([f(t + .035 * (a - .55), a, .012) for a in (.95, .75, .55, .35, .15)], .035, gt, sisi=4, ujung=lambda q: .5 + sin(pi * q) * .7)
            for a0, a1, b in ((.12, -.42 - .10 * i, .040), (.52, .05 - .2 * (i % 2), .034)): P = [f(t + .035 * (a - .55) * (a > .15), a, .018) for a in [a0 + (a1 - a0) * k / 6 for k in range(7)]]; pipa(P, b, gt, sisi=4, ujung=lambda q: .7 + .3 * q); bola(b * 1.7, P[-1], gt, (1, .8, 1.25), 18)
    return induk(g.isi, pos, (0, 0, rot), u)
def _dapur(meja='#e9e2d2'):
    """Meja dapur dan dinding keramik; cahaya hangat dari kiri."""
    kubus((44, 30, .4), (0, 4, -.2), mat('meja dapur', meja, .35, lapis=.4), .05); t = mat('ubin dinding', '#7fc0bb', .18, lapis=.9); kubus((60, .3, 26), (0, 8.2, 9), mat('nat', '#e9f1ee', .9), 0); [kubus((1.52, .16, 1.52), (-14.4 + 1.6 * i, 8.02, .86 + 1.6 * j), t, .05) for i in range(19) for j in range(4)]
    langit([(-1, '#c9b8a5'), (0, '#fff1de'), (1, '#e6f0ff')], .62); lampu((-7, -5, 10), 1100, 3.5, '#fff0d8', (0, 1, 0)); lampu((8, -3, 7), 300, 5, '#dbe8ff', (0, 1, 0))

def _handuk(x, y, a, b, H, m, tekan, r):
    """Lap handuk berjonjot: bantalan bertepi bulat, permukaannya penuh jari-jari kecil. tekan: letak tangan yang menekannya."""
    def h(u, v):
        q = (abs(u) / a) ** 6 + (abs(v) / b) ** 6; return H * max(0, 1 - q) ** .4 * (1 - .42 * math.exp(-((u - tekan[0]) ** 2 / 1.6 + (v - tekan[1]) ** 2 / 1.9))) * (1 + .22 * noise.noise(Vector((u * .9, v * .9, 2))))
    def alas(i, j): u, v = i * 2 - 1, j * 2 - 1; k = max(abs(u), abs(v)) / max((u ** 6 + v ** 6) ** (1 / 6), 1e-6) * .995; return x + u * k * a, y + v * k * b, h(u * k * a, v * k * b)
    lembar(alas, 70, 60, m); D = []; e = .03; l = .105
    for i in range(int(2 * a / l)):
        for j in range(int(2 * b / l)):
            u, v = -a + (i + .5 + r.uniform(-.3, .3)) * l, -b + (j + .5 + r.uniform(-.3, .3)) * l; z = h(u, v)
            if z < .02: continue
            n = V((-(h(u + e, v) - h(u - e, v)) / (2 * e), -(h(u, v + e) - h(u, v - e)) / (2 * e), 1)).normalized(); d = (u - tekan[0]) ** 2 / 1.5 + (v - tekan[1]) ** 2 / 1.9; D.append(((x + u, y + v, z - .02), n + V((r.uniform(-.35, .35), r.uniform(-.35, .35), 0)), r.uniform(.17, .25) * (1 - .55 * math.exp(-d)), .050))
    _jonjot(D, m)
def halus_(x, a, b): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def c8s_lap_handuk():
    """Teh tumpah di meja putih. Lap licin biru hanya mendorong genangannya; lap handuk kuning sudah mengisap sampai separuhnya cokelat."""
    r = _acak(6); kulit = mat('kulit', '#c98d62', .55, sss=.15)
    # genangan
    P = _tutup([(-1.62, 1.9), (-.9, 2.5), (.1, 2.75), (.9, 2.35), (1.75, 1.95), (2.2, 1.1), (2.05, .1), (2.25, -.9), (1.5, -1.75), (.5, -1.55), (-.3, -2.05), (-1.25, -1.75), (-1.60, -.9), (-1.72, .4)], 6); teh = mat('teh', '#c85f14', .02, lapis=1, tembus=1, ior=1.33)
    tinggi = lambda x, y: .15 * (1 - math.exp(-_jarak_tepi(x, y, P) / .10)) * (1 + .35 * math.exp(-(x + 1.5) ** 2 / .12)); tanpa_bayang(_lembar_bentuk(P, .11, lambda x, y: (x, y, .004 + tinggi(x, y)), teh))
    for x, y, q in ((-5.9, .9, .10), (-6.3, -.4, .14), (-5.6, -1.5, .08), (-6.1, 1.9, .07), (-5.2, 2.2, .11), (-4.3, 2.35, .08), (-5.7, .2, .06), (-6.6, 1.2, .06), (-6.0, -1.0, .06), (-3.4, 2.45, .13), (-2.5, 2.35, .09), (-5.0, -2.1, .07), (-6.7, .3, .08), (-.4, -2.55, .10), (.5, -2.3, .07)): tanpa_bayang(bola(q, (x, y, 0), teh, (1.25, .95, .42), 24))
    # lap licin biru
    biru = mat('lap licin', '#2f74e6', .16, lapis=1); g = lambda u, v: .10 + (.10 + .10 * halus_(u, .2, 1.6)) * max(0, sin(u * 5.2 + .9 * sin(v * 1.3) + .6)) ** 2 * (1 - math.exp(-((u + 0) ** 2 + (v + .2) ** 2) / 1.6)) + .05 * noise.noise(Vector((u * 1.1, v * 1.1, 5)))
    def lap(i, j): u, v = (i * 2 - 1) * 1.72, (j * 2 - 1) * 2.0; w = 1 + .035 * sin(v * 2.2); return -3.30 + u * w + .06 * sin(v * 3), .15 + v * (1 + .02 * sin(u * 3)), g(u, v) * (1 if max(abs(i * 2 - 1), abs(j * 2 - 1)) < .97 else .72)
    lembar(lap, 90, 90, biru, tebal=.07); k = [mat('jahitan lap', '#1f51b0', .3, lapis=.6)][0]
    for q in (.035, .965): pipa([tuple(V(lap(q, t / 30)) + V((0, 0, .035))) for t in range(1, 30)], .022, k, sisi=3); pipa([tuple(V(lap(t / 30, q)) + V((0, 0, .035))) for t in range(1, 30)], .022, k, sisi=3)
    # lap handuk kuning
    kun = _campur_letak(mat('handuk', '#f7c838', .95, sss=.15), '#a35a1f', 0, 2.75, 4.15, .5, .9, .5); _handuk(3.66, .15, 1.88, 2.05, .42, kun, (.18, -.25), r)
    # kedua tangan menekan lapnya
    w = '#dfa27c'; _telapak((-3.35, -.30, .50), (.10, 1, -.05), (0, -.05, -1), kulit, 1, .10, 6.2, .15, .011, w, .10, (-4.5, -6.0, 1.7)); _telapak((3.86, -.35, .68), (-.10, 1, -.05), (0, -.05, -1), kulit, -1, .10, 6.2, .15, .011, w, .10, (4.86, -6.0, 1.9))
    kaus = mat('lengan kaus', '#e5604f', .85, benjol=.2, frek=12); [antara((q * 4.18, -3.5, z), (q * 4.8, -7.0, z + .85), 1.0, kaus, 1.2, tumpul=.1) for q, z in ((-1, 1.12), (1.09, 1.3))]
    # tatakan dan kantong teh
    from adegan_campuran8 import _piring
    _piring(-2.9, 4.4, .02, 1.25); kubus((.62, .85, .14), (-2.75, 4.3, .25), mat('kantong teh', '#b98a5a', .9, benjol=.5, frek=18, ragam=.4, gelap='#7a4c25'), .07, (.05, 0, .5)); pipa([(-2.95, 4.68, .30), (-3.3, 5.0, .40), (-3.9, 4.6, .32), (-4.35, 3.75, .06)], .016, mat('benang', '#f3efe6', .9), sisi=3); kubus((.5, .42, .03), (-4.42, 3.6, .04), mat('label teh', '#e0a82e', .7), .01, (0, 0, .5))
    _gelas_rebah((.35, 3.6, .74), -.95); _meja_putih(); kamera((.16, -9.4, 9.7), (.16, .28, .2), 39.5); return dict(terang=.05)
def _gelas_rebah(pos, rot):
    """Gelas teh rebah; mulutnya menghadap -y sebelum diputar, masih ada sedikit teh di dalamnya."""
    with Kumpul() as g:
        o = wadah(.74, 2.3, .07, kaca('kaca gelas', '#fbfdff', 0, 1.46), (0, 1.15, 0), dasar=.16, bulat=.12, rot=(pi / 2, 0, 0)); tanpa_bayang(o)
        t = silinder(.655, 2.0, (0, .95, 0), mat('sisa teh', '#d98436', .02, lapis=1, tembus=1, ior=1.33), .01, (pi / 2, 0, 0)); belah(t, (0, 0, -.36), (0, 0, 1)); tanpa_bayang(t)
    return induk(g.isi, pos, (0, 0, rot))
def _meja_putih():
    kubus((60, 40, .4), (0, 6, -.2), mat('meja putih', '#f4f3ef', .28, lapis=.5), .05); kubus((60, .3, 26), (0, 9, 9), mat('dinding hijau', '#57a99a', .95), 0); langit([(-1, '#c9c3bb'), (0, '#fff6ea'), (1, '#e6f0ff')], .55); lampu((-6, 3, 10), 900, 3.5, '#fff0d8', (0, 0, 0)); lampu((8, -2, 9), 420, 5, '#dbe8ff', (0, 0, 0))

# ---------- pembuka 5 sampai 8 ----------
def _kotak_susu(pos, rot=0, u=1):
    """Kotak susu berbelang sapi, tanpa tulisan; tingginya 1,75 u."""
    from adegan_gerak import profil
    p, b, h = mat('kotak susu', '#fdfdfb', .45, lapis=.3), mat('biru susu', '#2f74d9', .45, lapis=.3), mat('belang sapi', '#23252d', .5, lapis=.3)
    with Kumpul() as g:
        kubus((.86, .86, 1.2), (0, 0, .60), p, .02); kubus((.875, .875, .26), (0, 0, .13), b, .02); profil([(-.43, 1.19), (.43, 1.19), (.05, 1.56), (.05, 1.74), (-.05, 1.74), (-.05, 1.56)], .86, b, 0, .012)
        for x, z, a, c, f in ((-.20, .86, .19, .16, 1), (.22, .62, .17, .20, 2), (.24, 1.05, .13, .09, 3), (-.24, .44, .12, .12, 4)): P = _tutup([(x + a * (1 + .28 * sin(3 * t + f)) * cos(t), z + c * (1 + .24 * cos(2 * t + f)) * sin(t)) for t in [2 * pi * i / 10 for i in range(10)]], 4); P = [(max(-.425, min(.425, q)), max(.275, min(1.17, w))) for q, w in P]; jala('belang', [(q, -.4335, w) for q, w in P], [tuple(range(len(P)))], h, halus=False); jala('belang', [(.4335, q, w) for q, w in P], [tuple(range(len(P)))], h, halus=False)
    return induk(g.isi, pos, (0, 0, rot), u)
def c8s_uks():
    """Tiga anak duduk di bangku UKS: yang kiri memegang dada, yang tengah memegang perut sambil memegang segelas susu, yang kanan memegang perut bawah."""
    d = ((-.30, -1.02, -1.18), (.30, -1.02, -1.18)); w = dict(kerah='#ffffff', kancing=True, sabuk='#22242c', kaki=d, celana='#27408a'); X = (-2.75, 0, 2.75); z = 1.46
    _boneka((X[0], 0, z), .16, 1, pendek=True, tangan=(((-.10, -.52, 1.14), (1, -.02, .30), (0, 1, .05), .10), ((.46, -.72, .36), (-.15, -1, -.25), (0, .1, -1), .25)), kepala=(-.10, .10, -.06), raut='meringis', **w)
    def susu(): _gelas((.34, -.78, .20), .20, .60, .42, mat('susu', '#fdfaf2', .3, sss=.3))
    _boneka((X[1], 0, z), .0, 1, pendek=False, rok=True, leher=(0, -.10, 1.74), tangan=(((-.12, -.56, .62), (1, -.05, -.05), (0, 1, 0), .12), ((.60, -.80, .45), (-.42, -1, .02), (-1, .34, 0), .50)), kepala=(.0, .14, .07), raut='meringis', gaya='bob', isi=susu, **w)
    _kotak_susu((1.36, -.16, 1.05), .22, .62)
    _boneka((X[2], 0, z), -.18, 1, rok=True, lengan='panjang', leher=(0, -.30, 1.70), tangan=(((-.17, -.66, .32), (1, -.10, -.12), (0, 1, .1), .12), ((.15, -.72, .24), (-1, -.10, -.12), (0, 1, .1), .12)), kepala=(.10, .16, .05), raut='meringis', gaya='jilbab', **{**w, 'kerah': None, 'kancing': False})
    # bangku, mangkuk kosong, ranjang, lemari obat, poster, jendela
    k = kayu('bangku', '#d19a5e', '#9f6a38', .7, 'X', .45, .3); kubus((8.9, 1.25, .18), (.1, .12, .96), k, .06); [kubus((.16, 1.0, .9), (x, .12, .45), kayu('kaki bangku', '#c08a50', '#8f5f32', .7, 'Z', .45, .3), .04) for x in (-3.9, -1.38, 1.38, 4.1)]
    bubut([(0, 0), (.17, 0), (.19, .04), (.33, .20), (.38, .36), (.355, .36), (.30, .20), (.15, .07), (0, .06)], _keramik('#e8f0f6'), (-3.86, -.10, 1.05), seg=48); o = _sendok_makan((-3.90, -.14, 1.20), 0, .24); o.rotation_euler = (rad(52), 0, rad(-62))
    w_ = 3.7; pt = mat('besi putih', '#f1f4f5', .3, lapis=.6); sp = mat('seprai', '#fbfcfd', .9, benjol=.12, frek=4); sl = mat('selimut', '#5b9bd5', .9, benjol=.2, frek=9)
    lebur([kubus((4.6, 1.9, .42), (6.3, 2.55, 1.62), None, .14)], sp, .06, 3, 'kasur'); kubus((4.7, 2.0, .16), (6.3, 2.55, 1.36), pt, .04); lebur([kubus((1.0, 1.45, .32), (4.75, 2.55, 1.98), None, .14)], mat('bantal', '#ffffff', .9, sss=.1), .04, 8, 'bantal'); kubus((1.9, 1.96, .10), (7.2, 2.52, 1.87), sl, .04)
    for x in (3.92, 8.6): [antara((x, y, 0), (x, y, 2.9 if x < 5 else 2.4), .075, pt) for y in (1.62, 3.45)]; [antara((x, 1.62, h), (x, 3.45, h), .055, pt) for h in ((2.15, 2.52, 2.88) if x < 5 else (2.35,))]
    lm = mat('lemari', '#ffffff', .4, lapis=.4); x0 = -5.15; kubus((2.3, .9, 5.0), (x0, w_ - .5, 2.5), lm, .06); kubus((2.06, .06, 2.7), (x0, w_ - .97, 3.38), mat('dalam lemari', '#cfe6e8', .8, pijar=.12), .01)
    r = _acak(12); [kubus((2.04, .30, .07), (x0, w_ - 1.035, h), lm, .01) for h in (2.05, 2.98, 3.91)]
    for h in (2.09, 3.02, 3.95):
        for i in range(5):
            x = x0 - .80 + .40 * i; c = r.choice(('#d9843b', '#7fb95c', '#e8c84a', '#5b9bd5', '#c56a8f')); t = r.uniform(.36, .52); (silinder(.13, t, (x, w_ - 1.06, h), mat('botol obat' + c, c, .25, lapis=.8), .03, seg=28), silinder(.085, .13, (x, w_ - 1.06, h + t - .01), mat('tutup putih', '#fafafa', .5), .02, seg=24)) if r.random() < .62 else kubus((.30, .2, t * .8), (x, w_ - 1.06, h + t * .4), mat('kotak obat' + c, campur(c, '#ffffff', .35), .7), .02)
    [kubus(u, (x0 + q * .53, w_ - 1.24, 3.38), lm, .02) for q in (-1, 1) for u in ((.09, .06, 2.86),)]; [kubus((.09, .06, 2.86), (x0 + q * 1.04, w_ - 1.24, 3.38), lm, .02) for q in (-1, 1)]; [kubus((2.2, .06, .10), (x0, w_ - 1.225, h), lm, .02) for h in (2.0, 4.78)]; tanpa_bayang(kubus((2.0, .02, 2.7), (x0, w_ - 1.25, 3.38), mat('kaca lemari', '#e6f6fa', .03, lapis=1, alfa=.12), 0)); [kubus((1.04, .06, 1.6), (x0 + q * .54, w_ - .97, .98), lm, .03) for q in (-1, 1)]; [bola(.06, (x0 + q * .12, w_ - 1.04, 1.1), _besi(), seg=16) for q in (-1, 1)]
    _jendela(-1.42, w_, 5.0, 1.9, 1.75, tirai='#f4d06a')
    kubus((1.75, .05, 1.35), (1.45, w_ - .04, 4.72), mat('bingkai poster', '#ffffff', .6), .02); kubus((1.60, .03, 1.20), (1.45, w_ - .07, 4.72), mat('poster', '#ffe9b8', .8), .005); a = mat('apel poster', '#e2483d', .6); [bola(.24, (1.12 + q * .10, w_ - .10, 4.66), a, (.9, .1, 1), 28) for q in (-1, 1)]; pipa([(1.12, w_ - .13, 4.86), (1.14, w_ - .13, 5.0), (1.20, w_ - .13, 5.06)], .025, mat('tangkai poster', '#6b4a2c', .8), sisi=3); bola(.09, (1.27, w_ - .12, 5.02), mat('daun poster', '#5fae3f', .7), (1.3, .12, .6), 18, (0, .4, 0))
    antara((1.62, w_ - .10, 4.40), (1.92, w_ - .10, 4.95), .05, mat('wortel', '#f08a2e', .7), .16, tumpul=.05); [bola(.10, (1.97 + a_, w_ - .11, 5.08 + b), mat('daun poster', '#5fae3f', .7), (.5, .12, 1.3), 16, (0, q, 0)) for a_, b, q in ((-.07, 0, -.4), (.02, .04, .1), (.11, -.02, .7))]
    kubus((60, .3, 26), (0, w_ + .15, 9), mat('dinding uks', '#8fcdb8', .95), 0); kubus((60, .08, 1.5), (0, w_ - .02, .75), mat('lis dinding', '#f1f5f0', .6), .02); kubus((60, 40, .2), (0, 0, -.1), mat('lantai uks', '#e3d6be', .35, lapis=.3), 0)
    langit([(-1, '#c9b8a5'), (0, '#fff6ea'), (1, '#e6f0ff')], .66); lampu((-6, -9, 9), 1150, 4, '#fff0d8', (0, 0, 2.5)); lampu((8, -6, 7), 380, 5, '#dbe8ff', (0, 1, 2)); kamera((.1, -13.4, 4.2), (.1, 0, 2.55), 41.5); return dict(terang=.12)

def _stetoskop(tele, telinga, m='#23366e'):
    """Stetoskop di sumbu tokoh: dua ujung telinga di `telinga` (x, y, z), kepala stetoskop di `tele` menempel di dada."""
    b, sl = _besi('#d6dae2', .18), mat('selang stetoskop', m, .35, lapis=.5); x, y, z = telinga; J = V((.0, -.60, 1.52))
    for q in (-1, 1): bola(.05, (q * x, y, z), mat('ujung telinga', '#2b2f3a', .5), (.9, 1, 1), 18); pipa([(q * x, y, z), (q * (x + .06), y - .10, z - .10), (q * (x - .02), y - .33, z - .42), (q * .26, -.60, z - .72), (q * .10, -.62, J.z + .10)], .024, b, sisi=4); pipa([(q * .115, -.62, J.z + .16), (q * .06, -.62, J.z + .05), (0, -.62, J.z - .06)], .036, sl, sisi=4)
    t = V(tele); pipa([(0, -.62, J.z - .03), (.05, -.64, J.z - .14), (.34, -.66, J.z - .20), (.60, -.62, J.z - .48), (.56, -.60, J.z - .86), (t.x + .10, -.58, t.z - .36), (t.x + .01, t.y - .07, t.z - .17)], .036, sl, sisi=4)
    with Kumpul() as g: silinder(.175, .05, (0, 0, 0), b, .02, seg=48); silinder(.150, .012, (0, 0, .048), mat('selaput', '#2b2f3a', .35, lapis=.6), .004, seg=48); silinder(.075, .10, (0, 0, .045), b, .02, seg=32); antara((0, -.03, .10), (0, -.17, .09), .035, b)
    induk(g.isi, tele, (pi / 2 + .12, 0, 0))
def c8s_stetoskop():
    """Seorang anak menempelkan stetoskop ke dada kirinya sendiri dan mendengarkan sambil memejamkan mata."""
    T = (.21, -.435, 1.12); _boneka((0, 0, 1.45), 0, 1, celana='#33415c', baju='#ffc93c', tangan=(((-.115, -.60, 1.03), (1, -.02, .20), (0, 1, .05), .16), ((.70, -.10, .16), (.05, -.2, -1), (-1, 0, 0), .3)), kaki=((-.3, -1.0, -1.2), (.3, -1.0, -1.2)), kepala=(-.06, .07, .10), mata='pejam', raut='senyum', gaya='bob', isi=lambda: (_stetoskop(T, (.605, -.10, 2.42)), _kerah_kaus('#f08a2e')))
    _kamar_belajar(); kamera((0, -8.6, 3.85), (0, 0, 3.30), 50, 4.0, (0, -.5, 3.3)); return dict(terang=.12)
def _kerah_kaus(w):
    """Lis leher kaus."""
    pipa([(.27 * cos(a), .235 * sin(a) - .02, 1.655 - .05 * (sin(a) < 0) * abs(sin(a))) for a in [2 * pi * i / 24 for i in range(24)]], .042, mat('lis kaus', w, .85, benjol=.2, frek=20), siklik=True, sisi=4)
def _kamar_belajar():
    w = 3.6; _jendela(-3.7, w, 4.3, 2.3, 2.5, tirai='#fff1d6'); r = _acak(21); rk = kayu('rak', '#d9a566', '#a9743f', .7, 'X', .5, .3)
    for z in (2.85, 4.55): kubus((3.6, .8, .10), (3.7, w - .42, z), rk, .03)
    x = 2.1
    while x < 4.1: b, h = r.uniform(.16, .27), r.uniform(.85, 1.2); c = r.choice(('#d9493a', '#2f9a7a', '#f0a02e', '#2f74d9', '#e6e0d2', '#c2578f')); kubus((b * .94, .55, h), (x + b / 2, w - .40, 4.60 + h / 2), mat('buku rak' + c, c, .7, lapis=.1), .02); x += b
    bola(.42, (2.72, w - .45, 3.52), mat('bola dunia', '#3f8fd0', .35, lapis=.6, ragam=.75, gelap='#5fae4f', frek2=2.2), seg=40); bubut([(0, 0), (.28, 0), (.28, .05), (.06, .10), (.05, .22), (0, .22)], _besi('#c9983f', .3), (2.72, w - .45, 2.90)); bubut([(0, 0), (.24, 0), (.33, .48), (.29, .48), (.22, .06), (0, .06)], mat('pot', '#d9683f', .7), (3.78, w - .45, 2.90)); dn = mat('daun pot', '#4f9c4a', .55, lapis=.2)
    for i in range(11): a = i * 2.4; lembar(lambda u, v, a=a, i=i: ((u - .5) * .20 * sin(pi * min(1, v + .05)) * -sin(a) + (.02 + v * .42 * (1 + .3 * (i % 3))) * cos(a) + 3.78, (u - .5) * .20 * sin(pi * min(1, v + .05)) * cos(a) + (.02 + v * .30) * sin(a) + w - .45, 3.36 + .75 * v - .55 * v * v + (i % 3) * .06 * v), 6, 12, dn, tebal=.012)
    kubus((60, .3, 26), (0, w + .15, 9), mat('dinding ungu', '#8d83cf', .95), 0); langit([(-1, '#c9b8a5'), (0, '#fff6ea'), (1, '#e6f0ff')], .62); lampu((-5.5, -7, 7.5), 820, 3, '#fff0d8', (0, 0, 3)); lampu((6.5, -5, 6), 240, 4, '#dbe8ff', (0, 0, 3))

def _galon(x, y, z, isi=1, t=1.80, R=.50):
    """Galon air 19 liter: badan beruas, bahu membulat, leher bertutup. isi: bagian yang terisi."""
    s_ = t / 1.80; H = [(0, 0), (.40, 0), (.47, .05), (.50, .12)]
    for a in (.22, .44, .66, .88): H += [(.50, a), (.475, a + .035), (.475, a + .07), (.50, a + .105)]
    H += [(.50, 1.08), (.485, 1.20), (.42, 1.34), (.30, 1.45), (.17, 1.53), (.14, 1.58), (.14, 1.70)]; H = [(r * R / .5, h * s_) for r, h in H]
    tanpa_bayang(bubut(H, mat('galon', '#8cc8f5', .05, lapis=1, alfa=.24), (x, y, z), seg=48)); T = .05 + isi * 1.44; A = [(0, .03)] + [(max(r * .955 - .008, 0), h) for r, h in H if .03 < h < T * s_]
    q = next(((a[0] + (b[0] - a[0]) * (T * s_ - a[1]) / max(b[1] - a[1], 1e-6)) for a, b in zip(H, H[1:]) if a[1] <= T * s_ <= b[1] and b[1] > a[1]), .14); A += [(q * .955 - .008, T * s_), (0, T * s_)]; tanpa_bayang(bubut(A, mat('air galon', '#1093e8', .04, lapis=1, alfa=.46), (x, y, z), seg=48))
    silinder(.175 * R / .5, .20 * s_, (x, y, z + 1.62 * s_), mat('tutup galon', '#2f6fe0', .4, lapis=.5), .04, seg=32)
def _jeriken(pos, rot=0, u=1):
    """Jeriken 5 liter berisi air bening; tingginya 1,05 u."""
    m = mat('jeriken', '#eef6fb', .22, lapis=.6, alfa=.38); a = mat('air jeriken', '#1093e8', .05, lapis=1, alfa=.62)
    with Kumpul() as g:
        o = lebur([kubus((.72, .46, .74), (0, 0, .39), None, .10), kubus((.52, .30, .14), (-.03, 0, .78), None, .06), pipa([(-.30, 0, .72), (-.31, 0, .95), (-.18, 0, 1.0), (.02, 0, 1.0), (.10, 0, .93), (.10, 0, .74)], .055, mat('x', '#ffffff'))], m, .022, 4, 'jeriken'); tanpa_bayang(o)
        tanpa_bayang(kubus((.66, .40, .62), (0, 0, .345), a, .08)); silinder(.10, .13, (.26, 0, .78), mat('tutup jeriken', '#e5484d', .4, lapis=.4), .03, seg=28)
    return induk(g.isi, pos, (0, 0, rot), u)
def c8s_galon():
    """Lima belas galon air penuh di rak tiga tingkat, satu galon terisi separuh, dan satu jeriken 5 liter di dekat seorang anak yang heran."""
    x0, dx, y0 = -5.0, 1.14, .6; Z = (.36, 2.42, 4.48); b = mat('besi rak', '#e9742e', .45, lapis=.4)
    for z in Z:
        kubus((5.95, 1.25, .12), (x0 + 2 * dx, y0, z - .06), b, .03); [_galon(x0 + i * dx, y0, z) for i in range(5)]
    for x in (x0 - .64, x0 + 4 * dx + .64):
        for y in (y0 - .58, y0 + .58): kubus((.13, .13, 6.55), (x, y, 3.27), b, .02)
    [kubus((5.95, .06, .10), (x0 + 2 * dx, y0 + .58, z), b, .02) for z in (1.3, 3.4, 5.5)]
    _galon(1.55, -.35, 0, .5)
    _boneka((3.45, -.2, 2.33), -.22, 1, pendek=True, luar=True, celana='#3b4a6b', baju='#38a169', sepatu='#f2f2ee', tangan=(((-.38, -.14, 2.86), (.62, .25, .45), (.55, .45, -.75), .35), ((.575, -.10, .20), (-.55, -.35, -.75), (-1, .2, .3), .3)), kutub=((-1, .1, .1), (1, .5, .0)), kepala=(-.42, -.10, .08), raut='terbuka', isi=lambda: _kerah_kaus('#f4f4ee'))
    _jeriken((5.15, -.95, 0), .12, 1.0)
    kubus((60, .3, 26), (0, 3.0, 9), mat('dinding depot', '#ffd27a', .95), 0); kubus((60, .10, 1.1), (0, 2.82, .55), mat('lis depot', '#f7efe0', .7), .02); kubus((60, 40, .2), (0, 0, -.1), mat('lantai depot', '#d8cbb6', .5, lapis=.2, ragam=.15, gelap='#c4b59d', frek=2), 0)
    for x, y, u in ((-7.6, 1.9, 1.15), (7.4, 1.7, 1.25)): bubut([(0, 0), (.42, 0), (.58, .85), (.52, .85), (.40, .08), (0, .08)], mat('pot besar', '#c9603a', .75, benjol=.3, frek=8), (x, y, 0)); _tanaman_pot(x, y, .8, u)
    langit([(-1, '#c9b8a5'), (0, '#fff6ea'), (1, '#e6f0ff')], .72); lampu((-6, -9, 10), 1400, 4, '#fff0d8', (0, 0, 3)); lampu((8, -7, 7), 420, 5, '#dbe8ff', (0, 1, 3)); kamera((-.1, -15.6, 4.1), (-.1, 0, 3.12), 40); return dict(terang=.15)
def _tanaman_pot(x, y, z, u=1, w='#4f9c4a'):
    """Tanaman berdaun lebar di dalam pot."""
    m = mat('daun' + w, w, .5, lapis=.25, ragam=.3, gelap=campur(w, '#1f4a22', .4), frek=4)
    for i in range(13):
        a = i * 2.399; l = u * (1.25 + .45 * (i % 3)); c, s = cos(a), sin(a); f = .35 + .09 * (i % 4)
        lembar(lambda p, v, c=c, s=s, l=l, f=f: (x + c * l * f * v * (1 + .5 * v) - s * (p - .5) * .46 * u * sin(pi * min(1, .06 + v * .94)) ** .8, y + s * l * f * v * (1 + .5 * v) + c * (p - .5) * .46 * u * sin(pi * min(1, .06 + v * .94)) ** .8, z + l * (1.35 * v - .62 * v * v) - .10 * abs(p - .5) * u), 8, 16, m, tebal=.014)
def c8s_donor():
    """Seorang dewasa bersandar di kursi donor, lengannya lurus di sandaran; darahnya mengalir lewat selang ke kantong di timbangan. Petugas mendampingi."""
    S = 1.12; P0 = V((-1.55, .1, 2.02)); dunia = lambda q: tuple(P0 + V((-q[1], q[0], q[2])) * S)      # sumbu tokoh ke sumbu dunia (diputar 90 derajat)
    L = V((0, .98, 1.42)); telapak = V((-.70, -.60, .80)); jari = V((-.02, -1, -.10)); gel = telapak - jari.normalized() * .17; bahu = L * .855 + V((-.47, 0, 0)); siku = _tekuk(bahu, gel, .80, .76, (-.3, .3, -1)); arah = (gel - siku).normalized(); T = siku + arah * .24 + V((0, .02, .125))
    def bola_remas(): bola(.125, tuple(telapak + jari.normalized() * .12 + V((0, 0, .13))), mat('bola remas', '#f2b632', .5, benjol=.2, frek=10), seg=28); kubus((.20, .16, .03), tuple(T + V((0, .0, .012))), mat('plester', '#f7f3ea', .8), .012, (-.18, 0, 0))
    _boneka(tuple(P0), pi / 2, S, leher=tuple(L), celana='#4a5a78', baju='#f08a3c', sepatu='#ececea', kaki=((-.22, -2.02, -.42), (.22, -2.02, -.42)), tangan=((tuple(telapak), tuple(jari), (0, 0, 1), .62), ((.42, -.52, .42), (-.55, -1, -.1), (-.1, 0, -1), .2)), kepala=(-.70, -.34, .0), rebah=True, raut='senyum', kumis='#2a1d18', besar=.95, isi=bola_remas)
    # kursi donor: dudukan, sandaran, sandaran kaki, dan sandaran lengan
    m = mat('jok', '#2f8f9d', .45, lapis=.35, benjol=.1, frek=6); r = _besi('#d3d8e0', .25); kubus((1.9, 1.55, .36), (-1.05, .1, 1.40), m, .15, (0, .04, 0), 6); kubus((2.95, 1.55, .36), (-2.72, .1, 2.46), m, .15, (0, rad(55.5), 0), 6); kubus((.62, 1.0, .30), (-3.46, .1, 3.90), mat('bantal kepala', '#f4f6f7', .85, sss=.1), .13, (0, rad(55.5), 0), 6); kubus((1.75, 1.45, .30), (.62, .1, 1.18), m, .13, (0, .24, 0), 6)
    kubus((2.6, 1.0, .22), (-.9, .1, 1.12), mat('rangka kursi', '#e9ecef', .4, lapis=.4), .06); antara((-.9, .1, .1), (-.9, .1, 1.1), .20, r); kubus((2.0, 1.5, .14), (-.9, .1, .10), mat('rangka kursi', '#e9ecef', .4, lapis=.4), .06)
    t = V(dunia(telapak)); e = V(dunia(siku)); u = (t - e).normalized(); c = (t + e) * .5 + V((.02, -.02, -.30)); kubus((2.05, .50, .20), tuple(c), m, .09, (0, -math.atan2(u.z, u.x), 0), 6); antara((c.x, c.y + .1, 1.15), (c.x, c.y + .05, c.z - .08), .06, r)
    # selang dan kantong darah di timbangan
    d = mat('darah', '#7d1a1f', .12, lapis=1, sss=.1); T = V(dunia(T)); B = V((2.25, -1.45, 1.86)); pipa([tuple(T + V((-.02, 0, .03))), tuple(T + V((.18, -.10, .06))), tuple(T + V((.42, -.36, -.30))), (T.x + .75, T.y - .62, 1.9), (T.x + 1.5, T.y - .70, 1.45), (1.30, -1.55, 1.62), (1.55, -1.48, 1.98), (1.80, -1.45, 1.97)], .027, d, sisi=5)
    _kantong_darah(tuple(B), d); kubus((1.55, 1.15, .12), (2.35, -1.45, 1.70), mat('nampan timbangan', '#dfe5ea', .3, lapis=.6), .05); kubus((1.25, .95, .34), (2.35, -1.42, 1.47), mat('badan timbangan', '#f7f8fa', .35, lapis=.6), .09); kubus((.52, .03, .20), (2.22, -1.905, 1.47), mat('layar timbangan', '#1d3a36', .15, lapis=1), .02); [silinder(.045, .03, (x, -1.90, 1.47), mat('tombol' + w, w, .4), .01, (pi / 2, 0, 0), 20) for x, w in ((2.66, '#37a06b'), (2.80, '#e0a82e'))]
    kubus((1.9, 1.35, .10), (2.35, -1.42, 1.25), mat('meja kecil', '#f4f6f7', .35, lapis=.5), .04); [antara((2.35 + x, -1.42 + y, .10), (2.35 + x, -1.42 + y, 1.22), .05, r) for x in (-.82, .82) for y in (-.55, .55)]; kubus((1.75, 1.2, .07), (2.35, -1.42, .52), mat('meja kecil', '#f4f6f7', .35, lapis=.5), .03); [bola(.09, (2.35 + x, -1.42 + y, .09), mat('roda', '#3a3f4a', .5), seg=18) for x in (-.82, .82) for y in (-.55, .55)]
    # petugas
    def papan(): kubus((.62, .05, .82), (.05, -.80, 1.02), kayu('papan jepit', '#b98046', '#8a5a30', 1.2, 'Z'), .02, (-.32, 0, 0)); kubus((.52, .02, .68), (.05, -.835, 1.02), mat('kertas', '#fffef8', .9), .004, (-.32, 0, 0)); kubus((.24, .05, .08), (.05, -.72, 1.42), _besi(), .015, (-.32, 0, 0))
    _boneka((2.15, 1.9, 2.33), -.42, 1.0, baju='#eef4f8', jas='#eef4f8', celana='#4f7f9a', lengan='panjang', gaya='jilbab', kerudung='#8fc7c0', sarung='#5b9fe0', sepatu='#f2f2ee', tangan=(((-.36, -.82, .92), (.9, .1, .35), (.2, 1, 0), .30), ((.44, -.80, .86), (-.9, .1, .35), (-.2, 1, 0), .30)), kepala=(.10, .12, -.05), raut='senyum', isi=papan)
    # ruang: poster setetes darah, jendela, meja kudapan
    w = 4.2; _jendela(-4.7, w, 5.15, 2.5, 2.3, tirai='#ffffff'); kubus((1.65, .05, 2.05), (5.1, w - .04, 5.0), mat('bingkai poster', '#ffffff', .6), .02); kubus((1.5, .03, 1.9), (5.1, w - .07, 5.0), mat('poster biru', '#cfe8f7', .8), .005); o = bubut(_lengkung([(0, -.52), (.26, -.46), (.43, -.26), (.44, -.02), (.32, .26), (.14, .52), (0, .74)], 8), mat('tetes', '#d5202b', .35, lapis=.5), (5.1, w - .10, 4.95), seg=48); o.scale = (1, .10, 1); lempeng([(.0125 * 16 * sin(t) ** 3, .0125 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))) for t in [2 * pi * i / 60 for i in range(60)]], .03, mat('hati putih', '#fff4f2', .6), (5.1, w - .16, 4.90), (pi / 2, 0, 0), tumpul=.008)
    kubus((1.9, 1.0, .10), (-5.6, 2.2, 1.75), kayu('meja kudapan', '#d19a5e', '#9f6a38', .7, 'X', .45, .3), .04); [antara((-5.6 + x, 2.2 + y, 0), (-5.6 + x, 2.2 + y, 1.72), .06, kayu('kaki kudapan', '#c08a50', '#8f5f32', .7, 'Z')) for x in (-.8, .8) for y in (-.38, .38)]; from adegan_campuran8 import _piring; _piring(-5.95, 2.05, 1.80, .42); [silinder(.17, .07, (-5.95 + a, 2.05 + b, 1.88 + c), mat('biskuit', '#d9a04e', .85, benjol=.4, frek=18), .02, seg=24) for a, b, c in ((-.12, 0, 0), (.13, .05, .02), (0, -.13, .06))]; _gelas((-5.15, 2.05, 1.80), .17, .52, .40, mat('sari buah', '#f28a1e', .1, lapis=1, alfa=.85))
    kubus((60, .3, 26), (0, w + .15, 9), mat('dinding donor', '#a9cfe8', .95), 0); kubus((60, 40, .2), (0, 0, -.1), mat('lantai donor', '#e8e2d6', .3, lapis=.4), 0); langit([(-1, '#c9b8a5'), (0, '#fff6ea'), (1, '#e6f0ff')], .66); lampu((-6, -9, 9), 1150, 4, '#fff0d8', (0, 0, 2.5)); lampu((8, -6, 7), 420, 5, '#dbe8ff', (0, 1, 2)); kamera((.05, -14.0, 5.0), (.05, 0, 2.60), 42); return dict(terang=.12)
def _kantong_darah(pos, d, u=1):
    """Kantong darah rebah: bantal bening berisi darah merah gelap, etiket kosong, dan dua ujung selang."""
    b = mat('plastik kantong', '#f3f6f8', .15, lapis=1, alfa=.55)
    with Kumpul() as g:
        def f(i, j, k=1): x, y = i * 2 - 1, j * 2 - 1; q = max(abs(x), abs(y)) / max((x ** 4 + y ** 4) ** .25, 1e-6); x, y = x * q, y * q; return .56 * x, .40 * y, k * .17 * max(0, 1 - x ** 4) ** .5 * max(0, 1 - y ** 4) ** .5
        lembar(lambda i, j: f(i, j), 40, 30, d); kubus((1.36, .92, .035), (0, 0, 0), b, .016); kubus((.50, .34, .02), (.08, -.02, .172), mat('etiket kantong', '#fbfbf7', .7), .006); [antara((-.62, y, .02), (-.84, y, .03), .045, d if y == 0 else b) for y in (-.2, 0, .2)]
    return induk(g.isi, pos, (.0, 0, .0), u)

# ---------- pembuka 9 dan panel cerita ----------
def _lokal(p, pos, putar, s=1):
    """Titik dunia p di sumbu tokoh yang berdiri di pos, diputar sebesar putar, dan berskala s."""
    d = (V(p) - V(pos)) / s; c, q = cos(putar), sin(putar); return V((d.x * c + d.y * q, -d.x * q + d.y * c, d.z))
def _dunia(p, pos, putar, s=1): c, q = cos(putar), sin(putar); x, y, z = p; return V(pos) + V((x * c - y * q, x * q + y * c, z)) * s
def _putar_ke(d, putar): c, q = cos(putar), sin(putar); return (d[0] * c + d[1] * q, -d[0] * q + d[1] * c, d[2])
def c8s_posyandu():
    """Petugas melilitkan manset di lengan atas seorang remaja; di meja ada alat ukur berjarum, kartu kosong, dan pensil."""
    zm = 2.12; A, tA = (-1.45, .75, 1.50), .24; B, tB = (1.72, .95, 1.52), -.66
    telapak = V((1.33, -1.04, .69)); jari = V((.66, -.74, -.05)).normalized(); gel = telapak - jari * .17; bahu = V((.47, 0, 1.75 * .855)); siku = _tekuk(bahu, gel, .80, .76, (1, .5, -.35)); u = (siku - bahu).normalized(); m0, m1 = bahu + u * .30, bahu + u * .71
    def manset():
        n = mat('manset', '#2c4a9a', .85, benjol=.35, frek=30, jarak=.01); antara(tuple(m0), tuple(m1), .225, n, .215, tumpul=.05); antara(tuple(m0 + u * .035), tuple(m0 + u * .06), .231, mat('lis manset', '#8fb0ea', .8), .231); antara(tuple(m1 - u * .06), tuple(m1 - u * .035), .223, mat('lis manset', '#8fb0ea', .8), .222)
    _boneka(A, tA, 1, baju='#f08a3c', celana='#3b4a6b', gulung=(.62, .28), tangan=(((-.42, -.80, .72), (.35, -1, -.15), (0, 0, -1), .15), (tuple(telapak), tuple(jari), (0, .05, 1), .18)), kutub=((-.7, .75, -.45), (1, .5, -.35)), kaki=((-.3, -1.0, -1.2), (.3, -1.0, -1.2)), kepala=(.20, .10, .06), raut='senyum', isi=lambda: (manset(), _kerah_kaus('#f7f1e4')))
    M = _dunia((m0 + m1) * .5, A, tA); P1 = M + V((.17, -.30, .02)); P2 = M + V((.26, .02, .25))
    _boneka(B, tB, 1, baju='#8f6fc4', celana='#4b3f78', lengan='panjang', gaya='jilbab', kerudung='#f2c3cf', tangan=((tuple(_lokal(P1, B, tB)), _putar_ke((-.95, .12, .10), tB), _putar_ke((-.1, .95, .1), tB), .42), (tuple(_lokal(P2, B, tB)), _putar_ke((-.95, -.12, -.05), tB), _putar_ke((-.1, .1, -1), tB), .42)), kutub=((-.9, .3, -.9), (.9, .3, -.9)), kaki=((-.3, -1.0, -1.2), (.3, -1.0, -1.2)), kepala=(-.14, .22, -.05), raut='senyum', jilbab_lebar=1.13)
    # meja dan alat ukur
    kubus((8.6, 2.9, .16), (.35, -1.15, zm - .08), kayu('meja posyandu', '#d9a566', '#a9743f', .6, 'X', .42, .3), .05); [kubus((.16, .16, zm - .1), (.35 + x, -1.15 + y, zm / 2 - .05), kayu('kaki meja', '#c08a50', '#8f5f32', .7, 'Z'), .03) for x in (-4.0, 4.0) for y in (-1.25, 1.25)]
    D = V((1.72, -1.55, zm + .50)); _pengukur(tuple(D), .46); kt = mat('selang karet', '#2b2f3a', .45, lapis=.3); q = _dunia((m0 + m1) * .5, A, tA) + V((.06, -.12, -.12)); pipa([tuple(q), tuple(q + V((.10, -.12, -.16))), tuple(q + V((.24, -.42, -.42))), (.66, -1.28, zm + .05), (1.02, -1.52, zm + .045), (1.35, -1.52, zm + .06), (1.62, -1.46, zm + .10)], .033, kt, sisi=4); pipa([(1.66, -1.46, zm + .10), (2.0, -1.62, zm + .05), (2.35, -1.9, zm + .06), (2.62, -1.82, zm + .12)], .033, kt, sisi=4)
    lebur([bola(.17, (2.98, -1.74, zm + .17), None, (1.35, 1, 1), 24), antara((2.62, -1.82, zm + .13), (2.85, -1.77, zm + .16), .06, None, .12)], kt, .025, 4, 'balon karet'); antara((2.58, -1.83, zm + .125), (2.68, -1.805, zm + .135), .05, _besi('#d6dae2', .2))
    kubus((1.05, .74, .022), (-.62, -2.0, zm + .012), mat('kartu', '#fff6df', .85), .006, (0, 0, .16)); [kubus((.72, .010, .004), (-.62 - (.16 - i * .15) * sin(.16) * -1, -2.0 + (.16 - i * .15), zm + .026), mat('garis kartu', '#c9b99a', .9), 0, (0, 0, .16)) for i in range(3)]; kubus((1.05, .12, .006), (-.66, -1.70, zm + .024), mat('kepala kartu', '#e5748f', .8), 0, (0, 0, .16))
    _pensil((.24, -2.36, zm + .055), .42, .92)
    # pendopo: tiang, balok, bendera segitiga, timbangan bayi bersarung, halaman
    kubus((40, 12, .2), (0, .5, -.1), mat('lantai pendopo', '#d9b48c', .4, lapis=.3), 0); y = 4.2; t = kayu('tiang', '#a4673a', '#6d3f20', .8, 'Z', .5, .3)
    for x in (-5.0, 5.2): kubus((.34, .34, 9), (x, y, 4.5), t, .04); kubus((.62, .62, .5), (x, y, .25), mat('umpak', '#b9b3a6', .85, benjol=.4, frek=8), .06)
    kubus((26, .3, .36), (0, y, 6.35), kayu('balok', '#a4673a', '#6d3f20', .7, 'X', .5, .3), .04); kubus((26, .16, 1.0), (0, y, .5), kayu('pagar', '#b9793f', '#7f4d26', .7, 'X', .5, .3), .03)
    W = ('#e5484d', '#ffc93c', '#2f9a7a', '#2f74d9', '#f08a3c'); lk = lambda x: 5.38 - .30 * (1 - (x / 5.1) ** 2); pipa([(x, y - .22, lk(x)) for x in [-5.0 + .5 * i for i in range(21)]], .015, mat('tali bendera', '#f4efe2', .9), sisi=3)
    for i in range(17): x = -4.75 + .594 * i; jala('bendera', [(x - .21, y - .23, lk(x - .21)), (x + .21, y - .23, lk(x + .21)), (x, y - .25, lk(x) - .50)], [(0, 1, 2)], mat('bendera' + W[i % 5], W[i % 5], .85), halus=False)
    _padang_(); [pohon(a, b, 0, c) for a, b, c in ((-8.5, 13, 1.7), (-2.4, 16, 1.9), (3.4, 14, 1.6), (9.5, 15, 1.9))]; rumah(-14.5, 21, 0, 6, 5, 3.4, '#f7ead2', '#c9583a'); rumah(12.5, 25, 0, 6, 5, 3.4, '#dff0e6', '#b9502f')
    _cerah((.55, .55, -.75), 2.7); lampu((-5, -9, 8), 900, 4, '#fff0d8', (0, 0, 2.8)); lampu((7, -8, 6), 300, 4, '#e6efff', (1, 0, 2.8)); kamera((.22, -11.2, 4.75), (.22, 0, 2.92), 49.5); return dict(terang=.08)
def _padang_(): kubus((160, 120, .2), (0, 66, -.22), mat('halaman', '#8dbb66', .95, ragam=.35, gelap='#6fa04f', frek=1), 0)
def _kerah_v(w):
    """Lis leher V di baju petugas."""
    m = mat('lis v', w, .8); pipa([(-.25, -.13, 1.66), (-.20, -.27, 1.60), (0, -.425, 1.30), (.20, -.27, 1.60), (.25, -.13, 1.66)], .035, m, jenis='POLY', sisi=4)
def _pengukur(pos, r):
    """Alat ukur tekanan darah berjarum: piringan bergaris tanpa angka, menghadap kamera."""
    x, y, z = pos
    with Kumpul() as g:
        silinder(r, .20, (0, 0, 0), mat('badan pengukur', '#22314f', .35, lapis=.6), .05, (pi / 2, 0, 0), 64); bubut([(r * .88, 0), (r * 1.02, 0), (r * 1.02, .05), (r * .88, .05), (r * .88, 0)], _besi('#dfe3ea', .16), (0, -.185, 0), rot=(pi / 2, 0, 0)); silinder(r * .90, .012, (0, -.20, 0), mat('muka pengukur', '#fdfcf5', .5), .003, (pi / 2, 0, 0), 64); h = mat('garis pengukur', '#22262f', .6)
        T = lambda k, a: (k * r * sin(a), -.216, k * r * cos(a)); [antara(T(.66 if i % 4 else .56, a), T(.80, a), .008 if i % 4 else .014, h, tumpul=.001) for i, a in ((i, -2.35 + 4.7 * i / 24) for i in range(25))]; a = .55; antara((-.16 * r * sin(a), -.235, -.16 * r * cos(a)), (.70 * r * sin(a), -.235, .70 * r * cos(a)), .020, mat('jarum', '#d8322f', .4), .006); silinder(.05, .03, (0, -.225, 0), _besi(), .01, (pi / 2, 0, 0), 24)
    induk(g.isi, pos, (-.20, 0, -.10)); kubus((.50, .42, .07), (x, y + .14, z - r - .02), mat('kaki pengukur', '#22314f', .4, lapis=.4), .03)
def _pensil(pos, rot=0, u=1):
    with Kumpul() as g: silinder(.052, 1.1, (0, 0, 0), mat('pensil', '#f2b632', .4, lapis=.4), .006, (0, pi / 2, 0), 6); antara((1.1, 0, 0), (1.27, 0, 0), .050, mat('kayu pensil', '#eccfa0', .8), .010, 6); antara((1.24, 0, 0), (1.30, 0, 0), .016, mat('grafit', '#33353c', .5), .003, 8); silinder(.054, .10, (-.10, 0, 0), _besi('#d8c27a', .3), .004, (0, pi / 2, 0), 24); silinder(.050, .12, (-.21, 0, 0), mat('penghapus', '#e5748f', .7), .02, (0, pi / 2, 0), 24)
    return induk(g.isi, pos, (0, 0, rot), u)

def _hati(pos, u=1):
    """Peraga hati: lobus kanan besar di kiri gambar, lobus kiri meruncing ke kanan, kantong empedu hijau mengintip di tepi bawah. Lebarnya 2 u."""
    m = mat('hati', '#9c4030', .28, lapis=.7, sss=.15, benjol=.10, frek=5, ragam=.25, gelap='#7f2f24', frek2=3)
    with Kumpul() as g:
        lebur([bola(.62, (-.40, 0, .02), None, (1.02, .66, .98), 40), bola(.50, (-.42, .02, -.30), None, (.92, .62, .80), 32), bola(.46, (.06, 0, .16), None, (1.25, .70, .78), 32), bola(.36, (.52, -.02, .22), None, (1.35, .66, .62), 32), bola(.20, (.90, -.02, .24), None, (1.3, .7, .6), 24)], m, .035, 9, 'hati'); bola(.15, (-.12, -.20, -.30), mat('empedu', '#5f9a3f', .3, lapis=.7), (.85, .8, 1.35), 28, (0, .25, 0))
        pipa([(.13, -.335, .52), (.10, -.36, .28), (.06, -.33, .02), (.03, -.24, -.14)], .022, mat('ligamen', '#e7b9a2', .5), sisi=4)
    return induk(g.isi, pos, (0, 0, 0), u)
def _roti_romawi(pos, u=1):
    """Roti bundar Romawi yang ditoreh menjadi delapan juring."""
    m = mat('roti romawi', '#c98a45', .8, benjol=.5, frek=12, ragam=.5, gelap='#94591f', frek2=4); f = lambda i, j: (lambda t, q: (q * cos(t), q * sin(t), .42 * (1 - q ** 3.2) ** .5 * (1 - .20 * max(0, 1 - abs(((t / (2 * pi) * 8) % 1) - .5) * 2 * 1.0) ** 6 * 0 - .28 * math.exp(-((((t / (2 * pi) * 8 + .5) % 1) - .5) * q / .045) ** 2) * (q > .06))))(2 * pi * i, j ** .8)
    with Kumpul() as g: lembar(f, 200, 26, m)
    return induk(g.isi, pos, (0, 0, .2), u)
def _anggur(pos, u=1, w='#6a3f8f'):
    r = _acak(4); m = mat('anggur', w, .25, lapis=.7, sss=.2); T = [(r.gauss(0, .24), r.gauss(0, .16), 0) for _ in range(34)]
    with Kumpul() as g:
        for i, (a, b, _) in enumerate(T): d = (a * a / .10 + b * b / .05); bola(.095, (a, b, .09 + max(0, .26 - .10 * d) * r.uniform(.4, 1)), m, seg=20)
        pipa([(.45, .05, .10), (.62, .10, .22), (.72, .08, .26)], .02, mat('tangkai anggur', '#8a9a4a', .8), sisi=3)
    return induk(g.isi, pos, (0, 0, .4), u)
def _pilar(x, y, t=8.5, r=.55):
    m = mat('marmer', '#f3ead9', .45, lapis=.25, ragam=.25, gelap='#dccfb8', frek2=1.4); lembar(lambda i, j: ((r * (1 - .12 * j) * (1 - .055 * abs(cos(10 * 2 * pi * i)) ** .7)) * cos(2 * pi * i) + x, (r * (1 - .12 * j) * (1 - .055 * abs(cos(10 * 2 * pi * i)) ** .7)) * sin(2 * pi * i) + y, .55 + (t - 1.1) * j), 240, 4, m, sudut=0)
    bubut([(0, 0), (r * 1.42, 0), (r * 1.42, .18), (r * 1.25, .24), (r * 1.32, .34), (r * 1.22, .44), (r * 1.05, .50), (r * 1.02, .58), (0, .58)], m, (x, y, 0)); bubut([(0, 0), (r * .90, 0), (r * .98, .10), (r * 1.25, .34), (r * 1.30, .42), (0, .42)], m, (x, y, t - .62)); kubus((r * 2.9, r * 2.9, .24), (x, y, t - .08), m, .04)
def c8s_galen():
    """Ruang berpilar di Roma. Seorang tabib berjubah menunjuk peraga hati di meja batu; di sebelahnya sepiring makanan."""
    H = V((-1.02, -1.05, 3.02)); G, tG = (.46, .62, 2.33), -.26; tuju = H + V((.50, .30, .93)); kr = '#8b8178'
    _boneka(G, tG, 1.04, baju='#f6efdf', jubah=True, serong='#b8433c', kulit='#d9a074', rambut=kr, gaya='ikal', janggut=kr, besar=.94, sepatu='#8a5a38', tangan=((tuple(_lokal(tuju, G, tG, 1.04)), _putar_ke((-.55, -.35, -.62), tG), _putar_ke((-.6, .1, -.8), tG), (0, .85, .9, .95)), ((.50, -.62, 1.10), (-.35, -.85, .35), (-.7, .2, .7), .35)), kutub=((-.7, .2, -1), (.8, .5, -.8)), kepala=(-.16, .10, .05), raut='terbuka')
    # lipatan toga yang tergantung dari lengan kiri
    lembar(lambda i, j: (G[0] + .30 + .62 * i + .05 * sin(i * 25), G[1] - .52 + .10 * i + .07 * sin(i * 25 + .8), 3.36 - 1.7 * j - .10 * sin(i * pi)), 60, 12, mat('toga', '#b8433c', .9, benjol=.12, frek=6), tebal=.03)
    # meja batu, peraga hati, dan makanan
    bt = mat('batu meja', '#e2d5bd', .5, lapis=.3, ragam=.3, gelap='#cbbb9c', frek2=2); kubus((7.2, 2.0, .24), (-.35, -1.15, 2.13), bt, .06); kubus((6.7, 1.7, .10), (-.35, -1.15, 1.97), bt, .03); [kubus((.8, 1.4, 1.95), (-.35 + x, -1.15, .97), bt, .08) for x in (-2.5, 2.5)]; k = mat('perunggu', '#b98638', .3, logam=1); silinder(.55, .07, (H.x, H.y, 2.25), k, .02); antara((H.x, H.y, 2.3), (H.x, H.y, 2.62), .07, k); _hati(tuple(H + V((0, 0, .08))), 1.02)
    bubut([(0, 0), (.80, 0), (.98, .12), (1.02, .18), (.96, .18), (.78, .07), (0, .06)], mat('piring tanah', '#c4683a', .55, lapis=.3), (1.72, -1.35, 2.25)); _roti_romawi((1.45, -1.25, 2.31), .52); _anggur((2.12, -1.52, 2.32), .80); [bola(.11, (1.75 + a, -1.86 + b, 2.42), mat('zaitun', '#6f8a35', .3, lapis=.6), (1, .8, .8), 20) for a, b in ((-.12, .02), (.12, .10), (.0, .22))]
    bubut([(0, 0), (.20, 0), (.22, .05), (.42, .42), (.44, .72), (.30, 1.02), (.17, 1.18), (.17, 1.38), (.26, 1.48), (.22, 1.48), (.13, 1.38), (0, 1.36)], mat('kendi romawi', '#b5562e', .5, lapis=.3), (-2.85, -1.0, 2.25)); [pipa([(-2.85 + q * .16, -1.0, 3.55), (-2.85 + q * .46, -1.0, 3.52), (-2.85 + q * .50, -1.0, 3.12), (-2.85 + q * .40, -1.0, 2.90)], .045, mat('kendi romawi', '#b5562e', .5, lapis=.3), sisi=4) for q in (-1, 1)]; [silinder(rr, .05, (-2.85, -1.0, zz), mat('lis kendi', '#2d1c16', .5), .01) for zz, rr in ((2.72, .435), (2.90, .442))]
    # ruang: pilar, dinding rendah, langit dan bukit
    [_pilar(x, 3.6) for x in (-4.6, -1.75, 2.75, 5.6)]; kubus((60, .5, 1.5), (0, 4.6, .75), mat('dinding rendah', '#e6d6b8', .8, ragam=.2, gelap='#d3c09c', frek2=1.5), .04); kubus((60, .9, 1.4), (0, 3.6, 9.0), mat('balok marmer', '#efe4cf', .6), .05); kubus((40, 14, .2), (0, 0, -.1), mat('lantai marmer', '#d8c5a4', .3, lapis=.4, ragam=.2, gelap='#c4ae88', frek2=1), 0)
    for x, yy, r, c in ((-9, 40, 9, '#7fa86a'), (4, 46, 11, '#8fb478'), (17, 42, 9, '#7aa365'), (-22, 44, 10, '#8fb478')): bola(r, (x, yy, -r * .38), mat('bukit' + str(x), c, .95, ragam=.25, gelap='#6b9558', frek2=.6), (1.6, .6, .85), 40)
    [cemara(x, 24 + (i % 2) * 3, -1.0, tt, '#3f6b45') for i, (x, tt) in enumerate(((-7.6, 7.2), (-5.6, 5.8), (-.2, 6.6), (1.4, 5.6), (7.6, 7.0), (9.4, 5.8)))]
    kubus((160, 60, .2), (0, 38, -1.1), mat('ladang', '#8fb478', .95, ragam=.3, gelap='#7aa365', frek=.8), 0); _cerah((.5, .6, -.75), 2.6); lampu((-5, -9, 8), 1050, 4, '#ffeccb', (0, 0, 3)); lampu((7, -8, 6), 300, 4, '#e6efff', (1, 0, 3)); kamera((-.35, -11.6, 4.55), (-.35, 0, 3.42), 48); return dict(terang=.05)
def _kertas_coret(pos, u, rot=0, b=1, w='#f3e6c6', tinta='#4a3524', jaring=False):
    """Kertas tua berisi coretan garis yang tidak terbaca; jaring: gambar pembuluh bercabang."""
    r = _acak(b)
    with Kumpul() as g:
        lembar(lambda i, j: ((i - .5) * u[0], (j - .5) * u[1], .012 + .05 * max(0, abs(i - .5) * 2 - .8) ** 1.5 * 5 + .010 * sin(7 * i + 3 * j)), 24, 20, mat('kertas tua', w, .92, ragam=.2, gelap=campur(w, '#b8965a', .5), frek=4), tebal=.006); t = mat('tinta', tinta, .9)
        if jaring:
            m = mat('tinta merah', '#a8382c', .9)
            def cabang(x, y, a, l, d):
                if d == 0 or l < .05: return
                q = (x + l * cos(a), y + l * sin(a)); n = ((x + q[0]) / 2 + .10 * l * sin(a), (y + q[1]) / 2 - .10 * l * cos(a)); pipa([(x, y, .032), (*n, .032), (*q, .032)], .005 + .0032 * d, m, sisi=2); [cabang(*q, a + e * r.uniform(.35, .75), l * r.uniform(.66, .82), d - 1) for e in (-1, 1)]
            cabang(-u[0] * .42, 0, .1, u[0] * .24, 6)
        else:
            for k in range(7):
                y = u[1] * (.36 - .115 * k); x0 = -u[0] * .40; x1 = u[0] * r.uniform(.05, .38); n = int((x1 - x0) / .035)
                if k in (2, 5): x1 = -u[0] * .02
                pipa([(x0 + (x1 - x0) * i / n, y + r.uniform(-.028, .028), .030) for i in range(n + 1)], .0075, t, sisi=2, jenis='POLY')
            for k in range(4): y = u[1] * (.28 - .13 * k); pipa([(u[0] * .20, y, .030), (u[0] * .27, y + .02, .030), (u[0] * .36, y - .01, .030)], .0075, t, sisi=2)
            pipa([(u[0] * .16, -u[1] * .26, .030), (u[0] * .42, -u[1] * .26, .030)], .009, t, sisi=2)
    return induk(g.isi, pos, (0, 0, rot))
def _jam_pasir(pos, u=1):
    k = kayu('jam pasir', '#9a6236', '#5d3a20', 1.4, 'Z', .4, .4); c = kaca('kaca jam', '#fbfdff', 0, 1.3); ps = mat('pasir jam', '#e9c98c', .9, benjol=.5, frek=40, jarak=.01)
    with Kumpul() as g:
        [silinder(.40, .10, (0, 0, z), k, .03) for z in (0, 1.30)]; [antara((.32 * cos(a), .32 * sin(a), .08), (.32 * cos(a), .32 * sin(a), 1.32), .035, k) for a in (.5, 2.6, 4.7)]; P = [(.02, .10), (.24, .13), (.27, .30), (.20, .52), (.04, .70), (.20, .88), (.27, 1.08), (.24, 1.27), (.02, 1.30)]; tanpa_bayang(bubut(_lengkung(P, 6), c, seg=48)); bubut([(0, .115), (.225, .135), (.235, .22), (.10, .38), (0, .42)], ps, seg=40); bubut([(0, .72), (.03, .74), (.15, .88), (.16, .92), (0, .90)], ps, seg=40); antara((0, 0, .40), (0, 0, .73), .010, ps)
    return induk(g.isi, pos, (0, 0, .3), u)
def _neraca(pos, u=1, miring=.07):
    """Timbangan dua lengan dari kuningan."""
    b = mat('kuningan', '#c9983f', .26, logam=1)
    with Kumpul() as g:
        bubut([(0, 0), (.50, 0), (.52, .06), (.44, .12), (.12, .18), (.07, .30), (.07, .30), (0, .30)], b, seg=56); antara((0, 0, .25), (0, 0, 1.95), .048, b); bola(.09, (0, 0, 2.0), b, seg=24); c, s_ = cos(miring), sin(miring); L = .92; antara((-L * c, 0, 1.86 - L * s_), (L * c, 0, 1.86 + L * s_), .034, b)
        for q in (-1, 1):
            x, z = q * L * c, 1.86 + q * L * s_; [antara((x, 0, z), (x + .30 * cos(a), .30 * sin(a), z - .95), .008, b) for a in (.5, 2.6, 4.7)]; bubut([(0, 0), (.20, .02), (.32, .10), (.33, .13), (.20, .05), (0, .03)], b, (x, 0, z - 1.05), seg=40)
        silinder(.13, .17, (-L * c, 0, 1.86 - L * s_ - 1.02), b, .02, seg=28); silinder(.09, .12, (L * c + .05, 0, 1.86 + L * s_ - 1.02), b, .02, seg=28)
    return induk(g.isi, pos, (0, 0, .25), u)
def _ruang_tua(dinding='#6f7f5f', lis='#7a4c2a', y=4.2, jendela=-3.2):
    """Ruang kerja abad ke-17: dinding berwarna, panel kayu, dan jendela berkisi yang terang di kiri."""
    kubus((60, .3, 26), (0, y + .15, 9), mat('dinding ' + dinding, dinding, .95, benjol=.15, frek=3), 0); k = kayu('panel', lis, campur(lis, '#1c1008', .4), .7, 'X', .45, .3); kubus((60, .12, .16), (0, y - .06, 1.9), k, .03); kubus((60, .06, 3.2), (0, y - .02, .25), kayu('panel bawah', lis, campur(lis, '#1c1008', .35), .5, 'Z', .5, .25), .02)
    kz = kayu('kusen tua', '#8a5a34', '#543218', 1, 'Z', .5, .2); w, h, x, z = 2.2, 3.0, jendela, 3.75; kubus((w, .04, h), (x, y - .03, z), pijar('siang di luar', '#fff0cc', 2.4), 0)
    for q in (-1, 1): kubus((.17, .26, h + .34), (x + q * (w / 2 + .085), y - .12, z), kz, .03); kubus((w, .25, .17), (x, y - .12, z + q * (h / 2 + .085)), k, .03)
    [kubus((.05, .08, h), (x - w / 2 + w * i / 4, y - .07, z), kz, .01) for i in (1, 2, 3)]; [kubus((w, .07, .05), (x, y - .058, z - h / 2 + h * i / 5), k, .01) for i in (1, 2, 3, 4)]; kubus((w + .8, .5, .12), (x, y - .24, z - h / 2 - .22), k, .03)
def c8s_harvey():
    """William Harvey mengamati lengan yang diikat kain di atas siku; pembuluh vena di lengan bawahnya menonjol. Di meja ada kertas hitungan, jam pasir, dan timbangan."""
    B, tB, sB = (2.42, .62, -.80), -.92, 1.10; telapak = V((.70, -1.35, .92)); kl = '#d99c70'
    T = _lokal((.62, -.62, .20), B, tB, sB); jari = V(_putar_ke((-1, -.16, .02), tB)); hadap = V(_putar_ke((0, -.45, 1), tB)); gel = T - jari * .17; bahu = V((.47, 0, 1.75 * .855)); siku = _tekuk(bahu, gel, .80, .76, _putar_ke((.3, -.3, -1), tB)); u = (siku - bahu).normalized(); v = (gel - siku).normalized()
    def ikat():
        p = bahu + u * .52; m = mat('kain ikat', '#d8423a', .85, benjol=.35, frek=18); antara(tuple(p - u * .075), tuple(p + u * .075), .188, m, .184, tumpul=.03); n = V(_putar_ke((-.15, -1, .35), tB)); n = (n - u * n.dot(u)).normalized(); q = p + n * .19; bola(.075, tuple(q), m, seg=20); w = u.cross(n); [pipa([tuple(q), tuple(q + n * .06 + w * k * .12 + V((0, 0, -.05))), tuple(q + n * .06 + w * k * .20 + V((0, 0, -.24)))], .045, m, sisi=4, ujung=lambda t: .7 + .5 * t) for k in (-1, 1)]
        # vena menonjol di sisi dalam lengan bawah, dengan simpul katup
        h = (hadap - v * hadap.dot(v)).normalized(); w = v.cross(h); mv = mat('vena', campur(kl, '#3f7a96', .64), .5, sss=.2); r = lambda t: .142 + (.112 - .142) * t; L = (gel - siku).length; titik_ = lambda t, a: siku + v * L * t + (h * cos(a) + w * sin(a)) * (r(t) - .010)
        def jalur(P, tb):
            Q = _lengkung(P, 5); pipa([tuple(titik_(*q)) for q in Q], tb, mv, sisi=4, ujung=lambda q: min(1, .4 + 6 * min(q, 1 - q)))
        jalur([(-.05, .12), (.15, .32), (.35, .16), (.55, .36), (.76, .20), (1.0, .30)], .025); jalur([(.04, -.62), (.25, -.46), (.46, -.66), (.68, -.48), (.98, -.58)], .023); jalur([(.35, .16), (.41, -.06), (.44, -.36), (.46, -.66)], .018); jalur([(.55, .36), (.66, .74), (.84, .92), (.98, .98)], .019)
        for t, a in ((.15, .32), (.55, .36), (.25, -.46), (.68, -.48)): bola(.034, tuple(titik_(t, a)), mv, (1, 1, 1), 18)
    _boneka(B, tB, sB, baju='#efe3cc', kulit=kl, celana='#6a4a34', rambut='#7a4a28', gulung=(.62, .34), tangan=(((-.42, -.55, .22), (.5, -1, -.1), (0, 0, -1), .2), (tuple(T), tuple(jari), tuple(hadap), .12)), kutub=((-.7, .75, -.45), tuple(V(_putar_ke((.3, -.3, -1), tB)))), kaki=((-.3, -1.0, -1.2), (.3, -1.0, -1.2)), kepala=(.10, .18, .04), besar=.94, raut='tenang', isi=ikat)
    H, tH, sH = (-.72, 1.10, -.50), .60, 1.12; rb = '#8d8074'; tuju = _dunia(siku + v * .30, B, tB, sB) + V((-.13, .10, .34))
    _boneka(H, tH, sH, leher=(.16, -.42, 1.68), baju='#3d4660', lengan='panjang', celana='#2c3246', kulit='#e3b08a', rambut=rb, gaya='gondrong', janggut=None, kumis=rb, jenggot=rb, besar=.94, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', tangan=((tuple(_lokal(tuju, H, tH, sH)), _putar_ke((.45, -.12, -.80), tH), _putar_ke((-.8, .1, -.45), tH), (.0, .8, .9, .95)), (tuple(_lokal((-.30, -.30, .16), H, tH, sH)), _putar_ke((.5, -1, -.1), tH), (0, 0, -1), .15)), kutub=((-.9, .2, -.6), (.9, .4, -.4)), kepala=(.10, .34, .06), raut='tenang', isi=None)
    _kertas_coret((-1.05, -1.60, .01), (1.5, 1.05), .16, 5); _kertas_coret((-1.95, -1.15, .005), (1.35, .95), -.28, 8); _pena((-.38, -1.72, .06), .95); _jam_pasir((-2.95, -.55, 0), .84); _neraca((-2.42, .95, 0), 1.0)
    kubus((40, 24, .4), (0, 6, -.2), kayu('meja harvey', '#a37248', '#6c472d', .5, 'X', .45, .25), .05); _ruang_tua('#7d8f63', '#8a5730'); langit([(-1, '#5a4c3a'), (0, '#d6c29e'), (1, '#f4ead4')], .62); lampu((-6, -4, 6.5), 900, 2.6, '#ffe6b4', (0, 0, 1)); lampu((5, -7, 6), 380, 4, '#ffe9cc', (.6, 0, 1)); kamera((-.12, -9.1, 3.5), (-.12, 0, 1.24), 47); return dict(terang=.25)
def _pena(pos, rot=0, u=1):
    """Pena bulu dan ujungnya."""
    m = mat('bulu pena', '#fbf7ec', .8)
    with Kumpul() as g: pipa([(0, 0, 0), (.5, .02, .05), (1.05, .10, .16)], .014, mat('tulai', '#efe0bd', .5), sisi=3); lembar(lambda i, j: (.35 + .75 * j, .03 + .06 * j * j + (i - .5) * .20 * sin(pi * min(1, .08 + j * .92)) ** .7, .04 + .10 * j * j + .03 * abs(i - .5)), 8, 24, m, tebal=.008)
    return induk(g.isi, pos, (0, 0, rot), u)
def _letak_kepala(pos, putar, s, leher, kepala, besar, p):
    """Letak dunia sebuah titik p di sumbu kepala tokoh (misalnya matanya)."""
    L = V(leher); u = L.normalized(); kep = L + (u * .4 + V((0, 0, .6))).normalized() * .72 + V((0, -.05, 0)); q = Euler((kepala[1], kepala[2], kepala[0])).to_matrix() @ V(p) * besar; return _dunia(kep + q, pos, putar, s)
def _mikroskop(E, a, C):
    """Mikroskop tabung kuningan berkaki tiga. E: ujung lensa mata, a: arah tabungnya ke atas, C: tengah alasnya di meja."""
    b, k = mat('kuningan mikroskop', '#d1a044', .22, logam=1), mat('kulit tabung', '#7a2f2a', .5, lapis=.35, benjol=.35, frek=26); L = (V(E) - V(C)).length
    with Kumpul() as g:
        z = lambda q: L - q     # q: jarak dari lensa mata
        bubut([(0, z(.02)), (.10, z(.02)), (.15, z(0)), (.165, z(.03)), (.12, z(.13)), (.115, z(.24)), (0, z(.24))], b, seg=48); silinder(.125, .34, (0, 0, z(.56)), k, .01, seg=48); [bubut([(.10, 0), (.155, 0), (.165, .03), (.155, .06), (.10, .06), (.10, 0)], b, (0, 0, z(q)), seg=48) for q in (.27, .60, 1.06)]; silinder(.105, .50, (0, 0, z(1.04)), b, .01, seg=48)
        bubut([(.03, z(1.36)), (.055, z(1.36)), (.07, z(1.22)), (.12, z(1.06)), (0, z(1.05)), (0, z(1.36)), (.03, z(1.36))], b, seg=40)
    induk(g.isi, tuple(C), _arah(a, (0, -1, 0))); R = V(C) + V(a) * (L - 1.03)
    for t in (.6, 2.7, 4.8): q = V((cos(t), sin(t), 0)); pipa([tuple(R + q * .13), tuple(R + q * .42 + V((0, 0, -.02))), (C.x + q.x * .55, C.y + q.y * .55, .38), (C.x + q.x * .48, C.y + q.y * .48, .16), (C.x + q.x * .62, C.y + q.y * .62, .04)], .036, b, sisi=5); bola(.06, (C.x + q.x * .62, C.y + q.y * .62, .05), b, seg=20)
    silinder(.46, .05, (C.x, C.y, .20), b, .02, seg=56); silinder(.17, .012, (C.x, C.y, .252), mat('kaca sediaan', '#dff0f5', .1, lapis=1), .003, seg=32); bola(.07, (C.x, C.y, .262), mat('sediaan', '#c9544e', .4, lapis=.5), (1.3, 1, .25), 16)
def _katak_kecil(pos, rot=0, u=1):
    """Katak hijau duduk menghadap -y: badan, mata menonjol, dan empat kaki terlipat. Panjangnya sekitar 1 u."""
    h, p = mat('katak', '#63a83f', .3, lapis=.7, ragam=.5, gelap='#3f7f2c', frek=9), mat('perut katak', '#eef0c4', .45, lapis=.4)
    with Kumpul() as g:
        lebur([bola(.34, (0, .12, .30), None, (.95, 1.25, .80), 32), bola(.26, (0, -.26, .42), None, (1.10, .95, .72), 32), *[bola(.105, (q * .15, -.24, .60), None, seg=20) for q in (-1, 1)], *[o for q in (-1, 1) for o in (bola(.19, (q * .28, .26, .20), None, (.72, 1.35, .85), 24, (0, 0, q * .25)), pipa([(q * .33, .44, .12), (q * .46, .20, .06), (q * .42, -.08, .04), (q * .52, -.20, .03)], .055, h), pipa([(q * .20, -.18, .30), (q * .30, -.30, .16), (q * .27, -.44, .05), (q * .34, -.54, .03)], .055, h))]], h, .022, 5, 'katak'); bola(.215, (0, -.285, .345), p, (1.05, .92, .62), 28)
        for q in (-1, 1): bola(.072, (q * .175, -.305, .625), mat('mata katak', '#f0b93a', .15, lapis=1), seg=20); bola(.045, (q * .19, -.352, .632), mat('manik katak', '#14161c', .1, lapis=1), (1.25, .6, .85), 16); [bola(.035, (q * x, y, .03), h, seg=12) for x, y in ((.40, -.57), (.33, -.60), (.27, -.56), (.58, -.24), (.53, -.28), (.47, -.25))]
        pipa([(-.21, -.44, .405), (-.12, -.505, .375), (0, -.525, .368), (.12, -.505, .375), (.21, -.44, .405)], .010, mat('mulut katak', '#3a5f24', .6), sisi=3)
    return induk(g.isi, pos, (0, 0, rot), u)
def c8s_malpighi():
    """Marcello Malpighi mengintip mikroskop tabung kuningan. Di meja ada lilin, bola kaca pemusat cahaya, seekor katak di stoples, dan gambar pembuluh bercabang."""
    M, tM, sM = (-1.42, .95, -.78), .86, 1.12; L = (.10, -.52, 1.64); K = (.02, .34, .05); bs = .94; rb = '#3b2a20'
    mata_ = _letak_kepala(M, tM, sM, L, K, bs, (-.205, -.60, .035)); a = V((-.36, .20, 1)).normalized(); E = mata_ + V((-.01, -.05, .035)); C = E - a * (E.z / a.z); T1 = E - a * .72 + V((-.05, -.13, 0)); T2 = V((C.x - .50, C.y + .42, .16))
    _boneka(M, tM, sM, leher=L, baju='#5a3d6b', lengan='panjang', celana='#3a2a44', kulit='#dda67c', rambut=rb, gaya='gondrong', kumis=rb, besar=bs, kerah_lebar='#fdfcf6', ujung_lengan='#fdfcf6', kepala=K, raut='senyum', mata='intip',
        tangan=((tuple(_lokal(T1, M, tM, sM)), _putar_ke((.9, .25, .25), tM), _putar_ke((.1, 1, -.1), tM), .55), (tuple(_lokal(T2, M, tM, sM)), _putar_ke((.9, -.5, -.1), tM), (0, 0, -1), .2)), kutub=((-.9, .1, -.9), (.9, .3, -.5)))
    _mikroskop(E, a, C)
    # lilin, bola kaca, katak di stoples, gambar pembuluh, buku
    b = mat('kuningan lilin', '#c9983f', .26, logam=1); X, Y = C.x + 1.62, C.y + .75; bubut([(0, 0), (.42, 0), (.46, .05), (.42, .10), (.12, .13), (.07, .22), (.07, .42), (.15, .50), (.16, .58), (0, .58)], b, (X, Y, 0), seg=56); silinder(.125, .95, (X, Y, .55), mat('lilin', '#fbf1d8', .45, sss=.5), .03, seg=40); antara((X, Y, 1.48), (X, Y, 1.58), .014, mat('sumbu', '#2a2420', .9)); bubut([(0, 0), (.055, .06), (.075, .16), (.045, .30), (0, .42)], pijar('api lilin', '#ffb347', 15), (X, Y, 1.53), seg=32); titik((X, Y - .05, 1.75), 90, '#ffb457', .10)
    x, y = C.x + .92, C.y + .28; tanpa_bayang(bola(.30, (x, y, .98), kaca('bola air', '#f4fbff', 0, 1.33), seg=64)); bubut([(0, 0), (.27, 0), (.29, .04), (.24, .09), (.05, .14), (.04, .55), (.10, .64), (.19, .72), (.17, .73), (.06, .66), (0, .64)], b, (x, y, 0), seg=48)
    x, y = C.x + 2.02, C.y - .52; tanpa_bayang(bubut(_lengkung([(.02, .0), (.55, .01), (.62, .08), (.63, .6), (.62, 1.10), (.50, 1.24), (.47, 1.32), (.53, 1.38)], 5) + [(.50, 1.38), (.44, 1.32), (.47, 1.22), (.58, 1.09), (.59, .6), (.58, .10), (.52, .05), (.02, .04)], kaca('stoples', '#f6fcfb', 0, 1.40), (x, y, 0), seg=80)); silinder(.55, .10, (x, y, .05), mat('lumut', '#7fae4a', .95, benjol=1, frek=12, jarak=.05), .03); _katak_kecil((x - .02, y + .06, .13), -.30, .86); lembar(lambda i, j: (x + (.02 + .56 * j) * cos(2 * pi * i), y + (.02 + .56 * j) * sin(2 * pi * i), 1.41 - .16 * max(0, (j - .82) / .18) ** 1.2 + .015 * sin(14 * pi * i) * j), 90, 14, mat('kain penutup', '#efe2c6', .9, benjol=.3, frek=30), tebal=.02); pipa([(x + .555 * cos(t), y + .555 * sin(t), 1.29) for t in [2 * pi * i / 40 for i in range(40)]], .022, mat('tali penutup', '#a8743f', .9), siklik=True, sisi=3)
    _kertas_coret((C.x - .85, C.y - 1.18, .01), (1.75, 1.15), .12, 3, jaring=True); _pena((C.x + .12, C.y - 1.42, .06), .75)
    with Kumpul() as g: buku((0, 0, 0), (1.35, .95, .22), '#2f5a52', 0); buku((.05, .02, .22), (1.2, .85, .20), '#8a3b2c', .18)
    induk(g.isi, (C.x - 2.55, C.y - .55, 0), (0, 0, .25), 1)
    kubus((40, 24, .4), (0, 6, -.2), kayu('meja malpighi', '#a37248', '#6c472d', .5, 'X', .45, .25), .05); _ruang_tua('#5f7f99', '#80502e', jendela=2.6); langit([(-1, '#4a4458'), (0, '#c3bcc0'), (1, '#eef0f8')], .60); lampu((-5.5, -5, 6.5), 720, 3, '#fff0d4', (0, 0, 1)); lampu((5, -6, 6), 330, 4, '#ffe2b8', (.6, 0, 1)); kamera((C.x + .12, -9.2, 3.35), (C.x + .12, 0, 1.16), 47); return dict(terang=.25)

# ========== benda alat dan diagram (awalan c8_), latarnya tembus ==========
# ---------- pembantu organ ----------
def _mulus(P, n=120):
    """n titik berjarak sama di sepanjang kurva halus (Catmull-Rom) yang lewat titik-titik 3D di P."""
    P = [V(p) for p in P]; Q = [P[0] * 2 - P[1], *P, P[-1] * 2 - P[-2]]; H = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(24): t = i / 24; H.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    H.append(P[-1]); s = [0]
    for a, b in zip(H, H[1:]): s.append(s[-1] + (b - a).length)
    O, j = [], 0
    for i in range(n):
        q = s[-1] * i / (n - 1)
        while j < len(s) - 2 and s[j + 1] < q: j += 1
        O.append(H[j].lerp(H[j + 1], (q - s[j]) / max(s[j + 1] - s[j], 1e-9)))
    return O
def _tabung(H, jari, m, sisi=36, tutup=True, nama='tabung'):
    """Tabung di sepanjang titik-titik H. jari(t, a): jari-jari di t = 0..1 dan sudut a; a = 0 selalu menghadap kamera (-y)."""
    n = len(H); v, f = [], []
    for i in range(n):
        T = (H[min(i + 1, n - 1)] - H[max(i - 1, 0)]).normalized(); d = V((0, -1, 0)); u = (d - T * T.dot(d)).normalized(); w = T.cross(u)
        for k in range(sisi): a = 2 * pi * k / sisi; v.append(H[i] + (u * cos(a) + w * sin(a)) * jari(i / (n - 1), a))
    for i in range(n - 1):
        for k in range(sisi): a, b = i * sisi + k, i * sisi + (k + 1) % sisi; f.append((a, b, b + sisi, a + sisi))
    if tutup: f += [tuple(range(sisi))[::-1], tuple((n - 1) * sisi + k for k in range(sisi))]
    return jala(nama, v, f, m, sudut=60)
def _tumpul(t, u): """Jari-jari ujung tabung yang membulat; u = bagian panjang yang dibulatkan."""; q = min(t, 1 - t) / u; return 1 if q >= 1 else max(1 - (1 - q) ** 2, .0004) ** .5
def _organ(nama, w, gelap=None, **k): return mat(nama, w, **{**dict(kasar=.34, lapis=.55, sss=.18, benjol=.10, frek=4, ragam=.22 if gelap else 0, gelap=gelap, frek2=2.2), **k})
def _usus_besar(P, r, m, pita, n=None, N=26, dalam=.17, ujung=.012, tebal=.045):
    """Usus besar berkantong-kantong di sepanjang P dengan pita otot memanjang di depannya."""
    H = _mulus(P, n or 14 * N); j = lambda t, a: r * _tumpul(t, ujung) * (1 - dalam + dalam * 1.45 * abs(sin(pi * N * t)) ** .55 * (.62 + .38 * min(1, abs(sin(a)) * 2.2)))
    o = _tabung(H, j, m, 40, nama='usus besar'); L = len(H); pipa([tuple(H[i] + V((0, -1, 0)) * (j(i / (L - 1), 0) - .012)) for i in range(4, L - 4)], tebal, pita, sisi=4); return o
