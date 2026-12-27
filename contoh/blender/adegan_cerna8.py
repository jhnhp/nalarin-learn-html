"""Gambar untuk IPA 1 Kelas 8, Sistem Pencernaan dan Peredaran Darah.
Awalan c8s_ untuk pembuka (1440 x 760) dan panel cerita (1200 x 800), c8_ untuk benda alat dan diagram."""
import math, random
from kit import *
from bentuk_organik import lebur, lubangi, belah, torso
from adegan_fisika import pohon, cemara, rumah, buku, lilin
from adegan_gerak import kapsul
from adegan_kesebangunan import lempeng
from adegan_gelombang8 import _cerah, _meja_tua, _terang
from adegan_campuran8 import _lengkung, _piring, _acak, _butiran, _gundukan, _uap, _keramik, _besi, _gelas, _sendok, _kotak_sel, _kc, _kaca_tembus, _selubung, _lab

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
def _jonjot(daftar, m, sisi=6, nama='jonjot', C=((0, 1), (.55, 1.0), (.82, .86), (.96, .5))):
    """Banyak jari kecil dalam satu jala. daftar: [(pangkal, arah, panjang, jari-jari)]. C: bentuk jarinya (bagian panjang, bagian jari-jari)."""
    v, f = [], []; K = len(C) - 1
    for p, d, l, r in daftar:
        p, d = V(p), V(d).normalized(); a = d.orthogonal().normalized(); b = d.cross(a); i = len(v)
        for t, k in C: v += [tuple(p + d * l * t + (a * cos(2 * pi * j / sisi) + b * sin(2 * pi * j / sisi)) * r * k) for j in range(sisi)]
        v.append(tuple(p + d * l)); f += [(i + q * sisi + j, i + q * sisi + (j + 1) % sisi, i + (q + 1) * sisi + (j + 1) % sisi, i + (q + 1) * sisi + j) for q in range(K) for j in range(sisi)] + [(i + K * sisi + j, i + K * sisi + (j + 1) % sisi, i + (K + 1) * sisi) for j in range(sisi)]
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

def _roti(gigit=True, s=1, terang=0):
    """Selembar roti tawar tegak (bidang xz), lebarnya 1 dan tingginya 1; tengahnya di titik nol. Gigitannya di tepi atas."""
    from adegan_gerak import profil
    def garis(k, dalam):
        c = .07 - k * .6; bw = [(-.43 + k + c - c * sin(a), -.5 + k + c - c * cos(a)) for a in [pi / 2 * i / 5 for i in range(6)]][::-1]; sisi = [(.43 - k, -.2), (.43 - k, .10), (.465 - k, .16), (.495 - k, .24), (.50 - k, .32), (.475 - k, .40 - k * .4), (.42 - k * .7, .462 - k * .8)]
        P = bw + [(-x, z) for x, z in bw[::-1]] + sisi + [(x, .5 - k - .03 * (x / .4) ** 4) for x in [.36 - .015 * i for i in range(49)]] + [(-x, z) for x, z in sisi[::-1]]
        return [(x, min([z] + [f - max(r * r - (x - e) ** 2, 0) ** .5 + dalam for e, f, r in ((.05, .51, .155), (.24, .42, .175), (.44, .46, .165)) if abs(x - e) < r])) for x, z in P] if gigit else P
    kr = mat('kulit roti', '#bd7631', .7, benjol=.4, frek=16, ragam=.35, gelap='#94561f', frek2=5); r = mat('isi roti', '#fbe8c4', .95, benjol=.8, frek=24, jarak=.02, ragam=.25, gelap='#efd3a0', frek2=18, pijar=terang)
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
def _mulut(x=0, z=18.0, u=1):
    """Mulut terbuka dilihat dari depan: bibir, rongga gelap, dua deret gigi, dan lidah. Lebarnya 2,2 u."""
    with Kumpul() as g:
        bola(1, (0, .12, 0), mat('rongga mulut', '#8a2b33', .5), (.98, .30, .60), 40); pipa([(1.0 * cos(a), -.10, .62 * sin(a)) for a in [2 * pi * i / 28 for i in range(28)]], .15, mat('bibir', '#d9736c', .42, sss=.2, lapis=.4), siklik=True, sisi=5)
        gg = mat('gigi', '#fffdf4', .22, lapis=.7); [kubus((w, .16, .27), (.96 * sin(q) * .86, -.18, s * (.47 * cos(q) - .055)), gg, .07, (0, s * q * .5, 0)) for s in (1, -1) for q, w in ((-1.02, .17), (-.66, .20), (-.36, .21), (-.12, .22), (.12, .22), (.36, .21), (.66, .20), (1.02, .17))]
        bola(.5, (0, -.12, -.20), mat('lidah', '#ec7f88', .4, sss=.2, lapis=.4), (1.02, .5, .52), 36); pipa([(0, -.385, -.02), (0, -.40, -.20), (0, -.33, -.38)], .018, mat('alur lidah', '#c9565f', .5), sisi=3)
    return induk(g.isi, (x, 0, z), (0, 0, 0), u)
def _tinggi_kembung(P, langkah=.06):
    """Fungsi f(x, z) = 0 di tepi P dan 1 di bagian paling lebar, tanpa lipatan (akar penyelesaian Poisson di dalam P)."""
    import numpy as np
    x0, x1, z0, z1 = min(q[0] for q in P), max(q[0] for q in P), min(q[1] for q in P), max(q[1] for q in P); h = max(langkah, max(x1 - x0, z1 - z0) / 110); xs, zs = np.arange(x0 - 2 * h, x1 + 2.5 * h, h), np.arange(z0 - 2 * h, z1 + 2.5 * h, h); X, Z = np.meshgrid(xs, zs, indexing='ij'); D = np.zeros(X.shape, bool)
    for (a, b), (c, d) in zip(P, list(P[1:]) + [P[0]]):
        if b != d: D ^= ((b > Z) != (d > Z)) & (X < (c - a) * (Z - b) / (d - b) + a)
    u = np.zeros(X.shape)
    for _ in range(int(1.2 * max(X.shape) ** 2 / 2)): u[1:-1, 1:-1] = np.where(D[1:-1, 1:-1], (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2]) / 4 + 1, 0)
    u /= u.max()
    def f(x, z):
        i, j = min(max((x - xs[0]) / h, 0), len(xs) - 1.001), min(max((z - zs[0]) / h, 0), len(zs) - 1.001); a, b = int(i), int(j); p, q = i - a, j - b
        return float((u[a, b] * (1 - p) * (1 - q) + u[a + 1, b] * p * (1 - q) + u[a, b + 1] * (1 - p) * q + u[a + 1, b + 1] * p * q)) ** .5
    return f
def _kembung(P, tebal, m, langkah=.1, y=0, belakang=.3, tambah=None, nama='kembung', halus_=4):
    """Bentuk menggembung dari garis tepi P (x, z), misalnya hati atau otot. Muka depannya setinggi `tebal` ke arah kamera di bagian paling lebar. Mengembalikan benda dan f(x, z) = letak y muka depannya."""
    f = _tinggi_kembung(P); g = lambda x, z: y - tebal * f(x, z) - (tambah(x, z) if tambah else 0)
    a = _lembar_bentuk(P, langkah, lambda x, z: (x, g(x, z), z), m, nama=nama); T = [v.co.copy() for v in a.data.vertices]; F = [tuple(q.vertices) for q in a.data.polygons]; bpy.data.objects.remove(a, do_unlink=True); n = len(P)
    v = [tuple(q) for q in T] + [(q.x, y + tebal * belakang * f(q.x, q.z), q.z) for q in T[n:]]; k = lambda i: i if i < n else i + len(T) - n
    o = jala(nama, v, F + [tuple(k(i) for i in reversed(q)) for q in F], m, sudut=0); s = o.modifiers.new('s', 'SMOOTH'); s.iterations = halus_; return o, g
def _garis(g, P, r, m, n=40, angkat=.4, **w): """Garis atau pembuluh tipis yang menempel di muka g(x, z), lewat titik-titik P (x, z)."""; return pipa([(q.x, g(q.x, q.z) - r * angkat, q.z) for q in _mulus([(x, 0, z) for x, z in P], n)], r, m, sisi=4, **w)
USUS_HALUS = [(1.45, 4.95), (2.02, 4.46), (1.5, 4.12), (.9, 4.38), (.3, 4.12), (-.3, 4.38), (-.9, 4.12), (-1.5, 4.36), (-2.06, 4.06), (-1.78, 3.60), (-1.2, 3.76), (-.6, 3.50), (0, 3.76), (.6, 3.50), (1.2, 3.76), (1.82, 3.62), (2.06, 3.20), (1.5, 2.90), (.9, 3.14), (.3, 2.90), (-.3, 3.12), (-.85, 2.92), (-1.32, 2.98), (-1.42, 2.56), (-.9, 2.34), (-.3, 2.50), (.3, 2.28), (.9, 2.50), (1.45, 2.28), (1.3, 1.80), (.6, 1.72), (-.1, 1.88), (-.8, 1.70), (-1.45, 1.78), (-1.80, 2.22), (-1.98, 2.72), (-2.45, 3.02)]
USUS_BESAR = [(-2.72, 1.98), (-2.82, 3.0), (-2.98, 4.4), (-3.0, 5.55), (-2.62, 6.16), (-1.9, 5.74), (-1.05, 5.22), (0, 4.98), (1.0, 5.24), (1.85, 5.95), (2.5, 6.9), (3.0, 7.25), (3.18, 6.5), (3.18, 5.1), (3.15, 3.8), (3.05, 2.75), (2.55, 1.98), (1.80, 1.72), (1.10, 1.98), (.50, 2.36), (.02, 2.20)]
HATI = [(-3.28, 8.5), (-3.12, 9.45), (-2.45, 10.12), (-1.45, 10.34), (-.35, 10.18), (.55, 10.08), (1.45, 10.12), (2.20, 10.02), (2.42, 9.74), (2.05, 9.42), (1.15, 9.08), (.45, 8.62), (-.25, 7.98), (-1.05, 7.52), (-1.85, 7.10), (-2.55, 6.78), (-3.02, 7.05), (-3.22, 7.75)]
def c8_torso_cerna():
    """Torso peraga tanpa lengan dengan saluran pencernaan, 18 x 22,5 satuan: x_svg = 20 (x + 9), y_svg = 20 (22,9 - z). Letak organnya dicatat di rancangan.md."""
    torso(lengan=False, rongga='#ffeede'); X = lambda P, y: [(x, y, z) for x, z in P]
    kr = _organ('kerongkongan', '#e8a06f'); lm = _organ('lambung', '#ef8f94', '#e47f86'); ht = _organ('hati', '#93392c', '#7d2d23', kasar=.28, lapis=.7); em = _organ('empedu', '#5c9c3d'); dj = _organ('dua belas jari', '#f0943c'); pk = _organ('pankreas', '#f2c94c', benjol=.7, frek=5, jarak=.07); uh = _organ('usus halus', '#f6b19f', '#ee9d8b'); ub = _organ('usus besar', '#bf6f55', '#ad6049'); pt = _organ('pita otot', '#e0a184'); rk = _organ('rektum', '#a9525a', '#97464e'); lu = _organ('kelenjar ludah', '#f3c95f', benjol=.6, frek=7, jarak=.05)
    _mulut(); [lebur([bola(.40, (s * 1.32, -.10, 18.35), None, (.72, .7, 1.2), 24, goyang=.3, frek=3), bola(.2, (s * 1.12, -.15, 18.0), None, seg=20)], lu, .03, 4) for s in (-1, 1)]; [bola(.30, (s * .72, -.15, 17.08), lu, (1.25, .7, .85), 28, goyang=.3, frek=3) for s in (-1, 1)]
    _tabung(_mulus([(0, .05, 17.35), (0, .05, 16.4), (.05, .05, 14.5), (.10, .0, 12.0), (.18, -.05, 10.7), (.50, -.10, 9.85), (1.05, -.15, 9.45)], 90), lambda t, a: .30 + .22 * max(0, 1 - t / .10) ** 1.5, kr)
    # lambung: dasar di atas kiri tubuh, badan, lalu menyempit ke pilorus
    L = [(1.65, -.35, 9.85), (1.98, -.4, 9.2), (2.08, -.45, 8.45), (1.80, -.5, 7.75), (1.12, -.55, 7.32), (.35, -.55, 7.25), (-.3, -.5, 7.42), (-.78, -.45, 7.50)]; J = [.78, .95, 1.02, .94, .78, .58, .40, .30]
    lebur([pipa(L, 1, mat('x', '#ffffff'), ujung=lambda t: J[round(t * 7)]), bola(.90, (1.72, -.36, 9.72), None, (1, .9, 1), 32), antara((.85, -.18, 9.62), (1.5, -.3, 9.2), .30, None, .5)], lm, .06, 9, 'lambung')
    _, h = _kembung(_tutup(HATI, 6), 1.0, ht, .075, -.42, .5, lambda x, z: .55 * max(0, min(1, (x + .2) / 1.6)), 'hati', 14); _garis(h, [(-.30, 10.12), (-.44, 9.5), (-.54, 8.8), (-.60, 8.2), (-.62, 7.84)], .04, _organ('ligamen hati', '#d9a08c'))
    lebur([bola(.31, (-1.98, -.95, 6.92), None, (.95, .8, 1.25), 28), antara((-1.95, -.9, 7.1), (-1.72, -.6, 7.7), .23, None, .10)], em, .03, 5, 'empedu')
    _tabung(_mulus([(-.74, -.42, 7.50), (-1.22, -.40, 7.40), (-1.60, -.34, 6.92), (-1.64, -.25, 6.1), (-1.30, -.1, 5.42), (-.5, .05, 5.2), (.5, .05, 5.25), (1.45, -.1, 4.95)], 80), lambda t, a: .35, dj)
    lebur([bola(.58, (-.78, .0, 6.22), None, (1, .6, 1.0), 28), bola(.32, (-.82, .0, 5.75), None, (1, .6, 1), 20), pipa([(-.8, .05, 6.24), (0, .08, 6.36), (1.0, .12, 6.52), (2.1, .2, 6.95), (2.85, .2, 7.55)], .46, mat('x', '#ffffff'), ujung=lambda t: 1 - .50 * t), *[bola(.17, (-1.05 + .30 * i, -.26 + .02 * i, 6.20 + .055 * i + (.27 if i % 2 else -.23) * (1 - i * .05)), None, seg=16) for i in range(11)]], pk, .04, 9, 'pankreas')
    _tabung(_mulus([(x, -.40 + (.20 * sin(i * 2.4) if i < 33 else -.12), z) for i, (x, z) in enumerate(USUS_HALUS)], 340), lambda t, a: .315 * _tumpul(t, .01), uh, 28)
    _usus_besar(X(USUS_BESAR, -.75), .50, ub, pt, N=33, ujung=.032); _tabung(_mulus([(.30, -.72, 2.32), (.03, -.74, 2.02), (0, -.74, 1.6), (0, -.74, 1.2), (0, -.74, .90)], 50), lambda t, a: .43 - .20 * max(0, (t - .55) / .45) ** 1.5 + .05 * sin(pi * min(1, t / .8)), rk); bola(.15, (0, -.80, .92), mat('lubang anus', '#6d2b33', .5), (1, 1, .35), 20)
    _tabung(_mulus([(-2.60, -.80, 2.22), (-2.34, -.90, 1.92), (-2.28, -.92, 1.60), (-2.06, -.92, 1.38), (-1.74, -.90, 1.40)], 40), lambda t, a: .15 * _tumpul(t, .08), ub, 20)
    _terang(2.6); lampu((-10, -30, 24), 5200, 12, '#fff4e6', (0, 0, 9)); kamera_datar(22.5, 4, (0, 0, 11.65)); return dict(tembus=True)
def _mosaik(nama, w, garis, skala=1.6, dalam=.5, jarak=.06, **k):
    """Bahan permukaan yang tersusun dari sel-sel: petak Voronoi dengan garis tepi yang lebih gelap dan cekung."""
    m = mat(nama, w, **{**dict(kasar=.42, lapis=.4, sss=.15), **k}); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; c = n.new('ShaderNodeTexCoord'); t = n.new('ShaderNodeTexVoronoi'); t.feature = 'DISTANCE_TO_EDGE'; t.inputs['Scale'].default_value = skala; l.new(c.outputs['Object'], t.inputs['Vector'])
    from kit import _jenjang
    r = _jenjang(n, [(0, garis), (.045, garis), (.12, w), (1, w)]); l.new(t.outputs['Distance'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); q = n.new('ShaderNodeMapRange'); q.interpolation_type = 'SMOOTHSTEP'; q.inputs[2].default_value = .22; l.new(t.outputs['Distance'], q.inputs[0]); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = dalam; b.inputs['Distance'].default_value = jarak; l.new(q.outputs[0], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal']); return m
def _gradasi_sumbu(nama, daftar, a, b, sumbu='X', **k):
    """Bahan yang warnanya berubah menurut letaknya di dunia: daftar [(0..1, warna)] dari a sampai b."""
    from kit import _jenjang
    m = mat(nama, daftar[0][1], **{**dict(kasar=.3, lapis=.6, sss=.1), **k}); n, l = m.node_tree.nodes, m.node_tree.links; g = n.new('ShaderNodeNewGeometry'); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = a; q.inputs[2].default_value = b; l.new(g.outputs['Position'], s.inputs[0]); l.new(s.outputs[sumbu], q.inputs[0]); r = _jenjang(n, daftar); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], n['Principled BSDF'].inputs['Base Color']); return m
def _sel_epitel(p, sudut, u, m, inti, sikat=None, mekar=0, seg=2):
    """Satu sel tiang: pangkalnya di p, ujung bebasnya ke arah `sudut` (0 = ke atas). u = (lebar, tebal, tinggi); mekar: ujungnya lebih lebar sekian kali (di lengkungan)."""
    a, b, h = u; d = V((sin(sudut), 0, cos(sudut))); o = kubus((a * .95, b, h), tuple(V(p) + d * h / 2), m, min(a, b) * .26, (0, sudut, 0), seg)
    for v in o.data.vertices: v.co.x *= 1 + mekar * (v.co.z / h + .5)
    bola(a * .27, tuple(V(p) + d * h * .34 + V((0, -b / 2 - .01, 0))), inti, (1, .45, 1.35), 16, (0, sudut, 0))
    if sikat: kubus((a * .95 * (1 + mekar), b * .96, h * .14), tuple(V(p) + d * h * 1.03), sikat, a * .08, (0, sudut, 0), 1)
def _jari_vilus(x, y, z, t, r, m, miring=0): return bubut([(0, -.4), (r * 1.75, -.4), (r * 1.62, .10), (r * 1.18, .75), (r * 1.0, 1.7)] + [(r * (1.0 + .06 * sin(pi * q)), 1.7 + (t - r * 1.7 - 1.7) * q) for q in (.25, .5, .75, 1)] + [(r * cos(a) * 1.02, t - r * 1.05 + r * 1.05 * sin(a)) for a in [pi / 2 * i / 10 for i in range(1, 11)]], m, (x, y, z), seg=64, rot=(0, miring, 0), sudut=0)
VILUS = [(-18.6, 0, 6.6), (-13, 0, 6.6), (-8, 0, 6.6), (-5.4, 0, 6.8), (-4.0, 0, 8.4), (-3.55, 0, 11), (-3.45, 0, 15), (-3.5, 0, 19), (-3.2, 0, 21.8), (-1.9, 0, 23.6), (0, 0, 24.2), (1.9, 0, 23.6), (3.2, 0, 21.8), (3.5, 0, 19), (3.45, 0, 15), (3.55, 0, 11), (4.0, 0, 8.4), (5.4, 0, 6.8), (8, 0, 6.6), (13, 0, 6.6), (18.6, 0, 6.6)]
def c8_vilus():
    """Potongan dinding usus halus, 36 x 28 satuan. Vilus tengah dibelah: tepi luarnya x 13,2 sampai 22,8, puncaknya y 2,4; satu lapis sel di x 13,8 dan 22,2.
    Arteri kecil x 15,8, vena kecil x 20,2 (y 7 sampai 22), pembuluh limfa x 18 dari y 7,5; di alasnya arteri keluar kiri dan vena keluar kanan di y 23,8, limfa keluar kanan di y 25,8. Bidang x 0-12 dan 24-36 di atas y 8,5 kosong untuk nama."""
    lu = _mosaik('epitel', '#f3a58f', '#e08f7a', 2.1, .45, .05); lb = _mosaik('epitel jauh', '#f7bdab', '#ecab98', 2.1, .35, .05); sl = mat('sel epitel', '#f6ab92', .38, lapis=.45, sss=.2); sl2 = mat('sel epitel 2', '#f09d85', .38, lapis=.45, sss=.2); it = mat('inti sel', '#7a4a86', .4, lapis=.4); sk = mat('mikrovili', '#ffe4d6', .6); ja = mat('jaringan dalam', '#ffdccf', .7, sss=.2, benjol=.12, frek=3, pijar=.22); ot = mat('otot polos', '#dd7d70', .5, lapis=.25, benjol=.5, frek=2.2, jarak=.10)
    H = _mulus(VILUS, 96); N = len(H); T = [(H[min(i + 1, N - 1)] - H[max(i - 1, 0)]).normalized() for i in range(N)]; A = [math.atan2(-t.z, t.x) for t in T]; ds = (H[1] - H[0]).length
    for i, p in enumerate(H): _sel_epitel(tuple(p), A[i], (.80, 1.5, 1.25), sl if i % 2 else sl2, it, sk, 1.25 * (A[min(i + 1, N - 1)] - A[max(i - 1, 0)]) / (2 * ds) if 0 < i < N - 1 else 0)
    lempeng([(-18.6, 1.2)] + [(p.x, p.z - .05) for p in H] + [(18.6, 1.2)], 7, ja, (0, 4.0, 0), (pi / 2, 0, 0), tumpul=.03); kubus((37.2, 7.4, 1.6), (0, 3.7, .55), ot, .05)
    for x, y, t, r, q in ((-8.6, 3.4, 11.4, 2.05, -.03), (-13.0, 3.2, 9.6, 1.95, .02), (-17.2, 3.5, 11.0, 2.0, .03), (8.6, 3.4, 10.6, 2.05, .03), (13.0, 3.2, 11.6, 2.0, -.02), (17.2, 3.5, 9.8, 1.95, -.03)): _jari_vilus(x, y, 6.9, t, r, lu, q)
    for x, t in ((-15.2, 11.6), (-10.9, 11.0), (-6.4, 9.6), (6.4, 9.8), (10.9, 11.2), (15.2, 11.0)): _jari_vilus(x, 9.0, 6.9, t, 1.9, lb)
    kubus((37.2, 10, .9), (0, 6.1, 7.1), lu, .3)
    # pembuluh: arteri kecil naik di kiri, jaring kapiler, vena kecil turun di kanan, pembuluh limfa di tengah
    g = _gradasi_sumbu('kapiler', [(0, '#dc2f38'), (.30, '#d43546'), (.52, '#8a4a9c'), (.74, '#3f68cc'), (1, '#2f5fc9')], -2.4, 2.4); y = -.22; lf = mat('limfa', '#2fb59c', .3, lapis=.6, sss=.1); P = lambda *q: [(a, y + c, b) for a, b, c in q]
    pipa(P((-18.6, 4.2, 0), (-9, 4.25, 0), (-4.2, 4.2, 0), (-2.5, 4.9, 0), (-2.2, 7.5, 0), (-2.25, 11, 0), (-2.1, 15, 0), (-2.2, 18.5, 0), (-2.0, 20.6, 0)), .36, g, ujung=lambda t: 1.25 - .62 * t); pipa(P((2.0, 20.6, 0), (2.2, 18.5, 0), (2.1, 15, 0), (2.25, 11, 0), (2.2, 7.5, 0), (2.5, 4.9, 0), (4.2, 4.2, 0), (9, 4.25, 0), (18.6, 4.2, 0)), .36, g, ujung=lambda t: .63 + .62 * t)
    for k in range(6): z = 8.8 + 2.05 * k; q = (-1) ** k; pipa(P((-2.15, z, 0), (-1.7, z + .95, -.05), (-1.25, z + .35, -.12), (-.75, z + 1.25, -.55), (0, z + .75 + .3 * q, -.70), (.75, z + 1.25, -.55), (1.25, z + .35, -.12), (1.7, z + .95, -.05), (2.15, z, 0)), .15, g, sisi=5)
    for s_ in (-1, 1): pipa(P(*[(s_ * (1.28 + .22 * sin(k * 2.3)), 9.3 + .82 * k, -.14) for k in range(15)]), .13, g, sisi=5)
    pipa(P((-2.0, 20.4, 0), (-1.75, 21.5, 0), (-1.0, 22.35, 0), (0, 22.6, 0), (1.0, 22.35, 0), (1.75, 21.5, 0), (2.0, 20.4, 0)), .20, g); pipa(P((-2.05, 19.8, 0), (-1.1, 21.0, -.1), (0, 21.5, -.1), (1.1, 21.0, -.1), (2.05, 19.8, 0)), .15, g)
    pipa(P((0, 20.0, .05), (0, 17, .05), (0, 12, .05), (0, 7, .05), (.02, 3.9, .05), (.5, 2.3, .05), (3, 2.2, .05), (10, 2.2, .05), (18.6, 2.2, .05)), .52, lf); bola(.52, (0, y + .05, 20.0), lf, seg=32)
    _terang(2.7); lampu((-14, -34, 30), 5200, 12, '#fff4e6', (0, 0, 12)); kamera_datar(36, 6, (0, 0, 14)); return dict(tembus=True, terang=.05)
def _pipa_terbuka(R, tebal, L, m, a0=285, a1=535, lipat=0, jarak=1.35, seg=80):
    """Pipa mendatar (sumbu x) sepanjang L yang bagian depan-atasnya dibuang. Dindingnya setebal `tebal`; lipat: tinggi lipatan melingkar di dinding dalamnya."""
    zs = [-L / 2 + L * i / 160 for i in range(161)]; n = int(L / jarak); d = [(i - (n - 1) / 2) * jarak for i in range(n)]; q = lambda z: R - tebal - lipat * sum(math.exp(-((z - k) / .21) ** 2) for k in d)
    o = bubut([(R, zs[0]), (R, zs[-1])] + [(q(z), z) for z in reversed(zs)] + [(R, zs[0])], m, a0=rad(a0), a1=rad(a1), seg=seg, sudut=50); o.rotation_euler = (0, pi / 2, 0); return o
def c8_usus_lapis():
    """Enam kotak 11 x 11 satuan: pipa, lempeng, dan sel yang rata (baris atas), lalu berlipat, bervili, dan bermikrovili (baris bawah). Isinya memenuhi lingkaran r 5 di pusat kotak."""
    X = _kotak_sel(3, 11); mr = 18; c = cos(rad(mr)); Z = (5.5 / c, -5.5 / c); ot = mat('otot usus', '#cf6b60', .45, lapis=.35, sss=.1, benjol=.15, frek=5); sb = mat('jaringan ikat', '#ffd9cb', .6, sss=.2, pijar=.12); mk = mat('selaput lendir', '#f39f8a', .32, lapis=.6, sss=.2, benjol=.06, frek=4, pijar=.08)
    sl = mat('sel usus', '#f6ab92', .36, lapis=.5, sss=.2); sl2 = mat('sel usus 2', '#f09d85', .36, lapis=.5, sss=.2); it = mat('inti sel usus', '#7a4a86', .35, lapis=.5); mv = mat('mikrovili', '#ffd3bf', .5, sss=.2, lapis=.2); a = _acak(5)
    for b, z in enumerate(Z):
        mundur = lambda isi, d: induk(isi, (0, (d + 90 * (1 - b)) * c, -(d + 90 * (1 - b)) * sin(rad(mr))))     # digeser searah pandangan supaya tidak saling membayangi
        with Kumpul() as g: _pipa_terbuka(3.2, .40, 8.0, ot); _pipa_terbuka(2.8, .52, 8.0, mk, 283, 537, .80 if b else 0, 1.28)
        mundur([induk(g.isi, (X[0], 0, z), (0, 0, rad(-14)))], 60)
        with Kumpul() as g:
            x = X[1]; h = -2.7; [kubus((10.9, 18.5, t), (x, 4.75, z + h + q), k, w) for t, q, k, w in ((1.0, -1.5, ot, .06), (.8, -.6, sb, .04), (.55, .02, mk, .12))]
            if b: _jonjot([((x - 4.9 + 1.09 * i + (.54 if j % 2 else 0) * .9 + a.uniform(-.10, .10), -3.95 + .98 * j, z + h + .1), (a.uniform(-.08, .08), a.uniform(-.08, .08), 1), 3.1 * a.uniform(.90, 1.08), .46) for j in range(18) for i in range(10)], mk, 16, 'vili', ((0, 1.25), (.08, 1.02), (.4, 1), (.72, 1.04), (.82, .99), (.90, .82), (.955, .58), (.988, .30)))
        mundur(g.isi, 30)
        with Kumpul() as g:
            x = X[2]; h = -4.2; t = 6.2
            for j in range(3):
                for i in range(5): _sel_epitel((x - 4.36 + 2.18 * i, 1.0 + 2.1 * j, z + h), 0, (2.18, 2.1, t), sl if (i + j) % 2 else sl2, it, None, 0, 4)
            kubus((10.9, 6.6, .5), (x, 3.1, z + h - .2), sb, .05)
            if b: _jonjot([((x - 5.3 + .265 * i + (.13 if j % 2 else 0), .12 + .30 * j, z + h + t - .05), (a.uniform(-.05, .05), a.uniform(-.05, .05), 1), 1.35 * a.uniform(.94, 1.05), .098) for j in range(20) for i in range(40)], mv, 6)
        mundur(g.isi, 0)
    _terang(2.6); lampu((-14, -34, 26), 4600, 12, '#fff4e6', (0, 0, 0)); kamera_datar(33, mr, (0, 0, 0)); return dict(tembus=True, terang=.05)
def _palung(H, luar, tebal, m, buka=56, sisi=30, tutup=(True, True), nama='palung'):
    """Tabung di sepanjang H yang dinding depannya dibuang selebar 2 x buka derajat. luar(t, a) = jari-jari luar, tebal(t) = tebal dinding; m = (luar, dalam, tepi potongan)."""
    n = len(H); v, f, w = [], [], []; b = rad(buka)
    for i in range(n):
        T = (H[min(i + 1, n - 1)] - H[max(i - 1, 0)]).normalized(); u = V((0, -1, 0)); u = (u - T * T.dot(u)).normalized(); s = T.cross(u); t = i / (n - 1)
        for dl in (0, 1):
            for k in range(sisi + 1): a = b + (2 * pi - 2 * b) * k / sisi; r = max(luar(t, a) - dl * tebal(t), .02); v.append(H[i] + (u * cos(a) + s * sin(a)) * r)
    K = sisi + 1; p = lambda i, dl, k: (2 * i + dl) * K + k
    for i in range(n - 1):
        for k in range(sisi): f += [(p(i, 0, k), p(i, 0, k + 1), p(i + 1, 0, k + 1), p(i + 1, 0, k)), (p(i, 1, k), p(i + 1, 1, k), p(i + 1, 1, k + 1), p(i, 1, k + 1))]; w += [0, 1]
        f += [(p(i, 0, 0), p(i + 1, 0, 0), p(i + 1, 1, 0), p(i, 1, 0)), (p(i, 0, sisi), p(i, 1, sisi), p(i + 1, 1, sisi), p(i + 1, 0, sisi))]; w += [2, 2]
    for i, ya in zip((0, n - 1), tutup):
        if ya: f += [(p(i, 0, k), p(i, 1, k), p(i, 1, k + 1), p(i, 0, k + 1)) for k in range(sisi)]; w += [2] * sisi
    o = jala(nama, v, f, m[0], sudut=50); [o.data.materials.append(q) for q in m[1:]]
    for q, j in zip(o.data.polygons, w): q.material_index = j
    return o
KOLON = [(72, 232), (72, 205), (72, 160), (72, 108), (82, 76), (110, 62), (148, 72), (184, 82), (220, 74), (254, 60), (281, 76), (290, 106), (290, 150), (289, 192), (278, 226), (249, 243), (221, 230), (203, 211), (178, 212), (164, 234), (161, 262), (161, 296)]
def _dari_svg(P, w=36, h=30, y=0): """Titik SVG (x, y) menjadi titik dunia untuk kamera tanpa kemiringan; satu satuan = 10."""; return [(a / 10 - w / 2, y, h - b / 10) for a, b in P]
def c8_kolon():
    """Usus besar sendirian, dinding depannya terbuka, 36 x 30 satuan. Garis tengah salurannya persis KOLON (satuan SVG), jari-jari dalamnya sekitar 2,1; usus halus masuk di (8,8; 20,3), apendiks (7,8; 22,6) sampai (11,7; 27,1)."""
    ub = _organ('usus besar', '#bf6f55', '#ad6049'); dl = mat('selaput usus besar', '#fac9b6', .32, lapis=.55, sss=.2, benjol=.12, frek=2.5); tp = mat('tepi potongan', '#cf7a62', .4, lapis=.45); uh = _organ('usus halus', '#f6b19f', '#ee9d8b')
    H = _mulus(_dari_svg(KOLON), 640); N = 31; akhir = .80; kan = lambda t: abs(sin(pi * N * t)) ** .5 if t < akhir else 1
    def luar(t, a): k = max(0, min(1, (t - akhir) / .02)); r = 2.72 * (.84 + .16 * kan(t)) * (1 - k) + 2.35 * k; return r * _tumpul(min(t, .5), .040) * (1 - .60 * max(0, (t - .945) / .055) ** 1.5)
    _palung(H, luar, lambda t: .40 + (.40 * (1 - kan(t)) ** 1.6 if t < akhir else .04), (ub, dl, tp), 60)
    o = _tabung(_mulus(_dari_svg([(127, 232), (121, 219), (112, 209), (95, 203)], y=.2), 60), lambda t, a: .95 - .12 * t, uh, 32, False); bola(.98, (8.72 - 18, 1.55, 30 - 20.3), mat('bibir muara', '#ee9d88', .35, lapis=.5), (.62, .45, 1.0), 32, (0, 0, .7)); bola(.62, (8.58 - 18, 1.22, 30 - 20.3), mat('muara', '#8e3f36', .6), (.55, .45, 1.05), 28, (0, 0, .7)); bola(.82, (12.7 - 18, .2, 30 - 23.15), mat('lubang usus', '#8e3f36', .6), (1, 1, .35), 24, (0, .38, 0))
    _tabung(_mulus(_dari_svg([(78, 226), (86, 243), (89, 260), (101, 272), (117, 271)], y=-.2), 50), lambda t, a: .55 * _tumpul(max(t, .5), .1), ub, 24)
    _terang(2.6); lampu((-14, -34, 30), 5200, 12, '#fff4e6', (0, 0, 14)); kamera_datar(36, 0, (0, 0, 15)); return dict(tembus=True, terang=.05)
def _sel_merah(r, m, pos=(0, 0, 0), hadap=(0, -1, 0), seg=56, tebal=1):
    """Sel darah merah berjari-jari r: cakram cekung di kedua sisinya, bentuknya dari persamaan Evans dan Fung. hadap: arah muka lebarnya."""
    t = lambda q: .5 * tebal * max(1 - q * q, 0) ** .5 * (.207 + 2.003 * q * q - 1.123 * q ** 4); Q = [sin(pi / 2 * i / 22) for i in range(23)]
    o = bubut([(q * r, t(q) * r) for q in Q] + [(q * r, -t(q) * r) for q in reversed(Q[:-1])], m, pos, seg=seg, sudut=0, nama='sel darah merah'); o.rotation_euler = V(hadap).to_track_quat('Z', 'Y').to_euler(); return o
def _daun_katup(R, H, n, t, x0, buka, m, tebal=.09, maju=1.0):
    """Satu daun katup berbentuk kantong di dalam pipa berjari-jari R (sumbu x), menghadap arah aliran +x. n: arah dinding tempatnya menempel, t: arah melintang; buka: jarak tepi bebasnya dari tengah pipa (0 = tertutup)."""
    n, t = V(n), V(t)
    def f(i, j):
        a = (i - .5) * pi; w = t * sin(a) * R + n * cos(a) * R; b = t * sin(a) * R * .97 + n * (buka + (R - buka) * (1 - cos(a)) * .12); q = w.lerp(b, j ** .85) - n * sin(pi * j) * .10 * R * cos(a) * 0; x = x0 - H * cos(a) ** .8 * (1 - j) + maju * j * cos(a) ** .5 if cos(a) > 0 else x0
        return x, q.y, q.z
    return lembar(f, 40, 20, m, tebal=tebal, nama='daun katup')
def c8_pembuluh():
    """Arteri, kapiler, dan vena yang dinding depannya dibuka, 36 x 16 satuan; pusatnya (7; 8), (18; 8), (29; 8). Arteri y 3,4 sampai 12,6, kapiler y 5 sampai 11, vena y 4 sampai 12."""
    X = (-11, 0, 11); buka = 56; a0, a1 = 270 + buka, 270 - buka + 360; L = 7.7
    def pipa_(R, t, m): return _pipa_terbuka(R, t, L, m, a0, a1)
    lu = mat('selubung arteri', '#ee9a8e', .5, lapis=.3, sss=.15, benjol=.2, frek=6); ot = mat('otot arteri', '#cf3a3c', .42, lapis=.4, sss=.12, benjol=.25, frek=7); dl = mat('lapisan dalam arteri', '#ffb3a2', .28, lapis=.7, sss=.15)
    with Kumpul() as g: pipa_(4.40, .36, lu); pipa_(4.05, 1.10, ot); pipa_(2.96, .26, dl)
    induk(g.isi, (X[0], 0, 0), (0, 0, rad(-24)))
    kp = _mosaik('sel kapiler', '#ec8f8a', '#c05c66', .55, .4, .08); it = mat('inti sel kapiler', '#7a4a86', .35, lapis=.5); sm = mat('sel darah merah', '#d7262b', .42, lapis=.30, sss=.15)
    with Kumpul() as g:
        pipa_(2.75, .28, kp); [_sel_merah(2.0, sm, (-2.95 + 1.97 * i, .15, -.02), (.80, -.58, .12 + .05 * (-1) ** i)) for i in range(4)]
        for x, a in ((-2.6, 214), (-.4, 206), (1.9, 214), (-1.7, 330), (.8, 334), (3.0, 329), (.2, 100), (-2.8, 130), (2.8, 90)): r = 2.73; bola(.38, (x, r * sin(rad(a)), -r * cos(rad(a))), it, (1.5, .75, .55), 24, (rad(a) - pi, 0, 0))
    induk(g.isi, (X[1], 0, 0), (0, 0, rad(-24)))
    vl = mat('selubung vena', '#7f9ad6', .5, lapis=.3, sss=.1, benjol=.2, frek=6); vo = mat('otot vena', '#4f70bd', .42, lapis=.4, benjol=.2, frek=7); vd = mat('lapisan dalam vena', '#cfdcf7', .28, lapis=.7, sss=.1); kt = mat('daun katup', '#fff3e6', .4, lapis=.5, sss=.3)
    with Kumpul() as g:
        pipa_(4.35, .20, vl); pipa_(4.16, .26, vo); pipa_(3.91, .16, vd); [_daun_katup(3.75, 2.5, (0, 0, s), (0, s, 0), -.5, .42, kt, tebal=.12, maju=1.7) for s in (-1, 1)]
    o = induk(g.isi, (X[2], 0, 0), (0, 0, rad(-24))); o.scale = (1, 1, .88)
    _terang(2.6); lampu((-14, -34, 26), 4200, 12, '#fff4e6', (0, 0, 0)); kamera_datar(36, 8, (0, 0, 0)); return dict(tembus=True, terang=.05)
def _dalam_pipa(o, R):
    """Menarik titik-titik benda yang keluar dari pipa berjari-jari R (sumbu x) kembali ke dindingnya."""
    for v in o.data.vertices:
        r = math.hypot(v.co.y, v.co.z)
        if r > R: v.co.y *= R / r; v.co.z *= R / r
    return o
def c8_arteri_plak():
    """Tiga arteri terbelah memanjang, 36 x 13 satuan; pusatnya x 6,2, 18, dan 29,8, masing-masing selebar 10,8. Dinding y 2,8 sampai 10,2, rongga y 4 sampai 9. Di arteri kedua celahnya y 4,8 sampai 6,4 (x 17,5)."""
    X = (-11.8, 0, 11.8); L = 10.8; a0, a1 = 362, 538; lu = mat('selubung arteri', '#ee9a8e', .5, lapis=.3, sss=.15, benjol=.2, frek=6); ot = mat('otot arteri', '#cf3a3c', .42, lapis=.4, sss=.12, benjol=.25, frek=7); dl = mat('lapisan dalam arteri', '#ffcabb', .3, lapis=.6, sss=.15, pijar=.06)
    pk = _organ('plak', '#f5c84a', '#e3ab35', benjol=.4, frek=3, jarak=.05); pb = mat('plak terbelah', '#ffdc72', .5, lapis=.3, benjol=.6, frek=4, jarak=.06, ragam=.5, gelap='#eeb033', frek2=1.5, pijar=.10); bk = mat('gumpalan darah', '#8a1c22', .32, lapis=.55, sss=.1, benjol=.4, frek=3, jarak=.08); bb = mat('gumpalan terbelah', '#9c262c', .5, lapis=.3, benjol=.9, frek=3.2, jarak=.1, ragam=.5, gelap='#6b131a', frek2=1.8)
    e = lambda x, z, a, c, b=2.4: bola(1, (x, .2, z), None, (a, b, c), 40, goyang=.06, frek=3)
    for n, x in enumerate(X):
        with Kumpul() as g: _pipa_terbuka(3.78, .30, L, lu, a0, a1); _pipa_terbuka(3.49, .75, L, ot, a0, a1); _pipa_terbuka(2.75, .25, L, dl, a0, a1)
        induk(g.isi, (x, 0, 0))
        if n == 1: A = [e(x + .1, -2.75, 3.9, 2.0), e(x - .5, -2.4, 2.2, 2.55), e(x + 1.1, -2.6, 1.9, 2.3), e(x - .2, 2.9, 3.0, 1.05), e(x + .6, 2.8, 1.6, 1.15)]
        if n == 2: A = [e(x + .1, -2.75, 4.1, 2.3), e(x - .5, -2.3, 2.3, 2.75), e(x + 1.1, -2.5, 2.0, 2.5), e(x - .2, 2.9, 3.4, 1.35), e(x + .5, 2.75, 1.9, 1.55)]
        if n: belah(_dalam_pipa(lebur(A, pk, .07, 5, 'plak'), 2.6), (0, .14, 0), (0, -1, 0), pb)
        if n == 2: belah(lebur([e(x - .3, .75, 2.4, 1.15), e(x - 2.0, .25, 1.8, 1.75), e(x + 1.5, .65, 1.6, 1.25), e(x - 3.0, -.35, 1.2, 1.35), e(x + 2.6, .30, 1.0, 1.1)], bk, .06, 5, 'gumpalan'), (0, .22, 0), (0, -1, 0), bb)
    _terang(2.6); lampu((-14, -34, 26), 4200, 12, '#fff4e6', (0, 0, 0)); kamera_datar(36, 10, (0, 0, 0)); return dict(tembus=True, terang=.08)
def _otot(nama, a='#c9474a', b='#a12f36', arah='Z', skala=1.1): """Bahan otot dengan serat memanjang."""; return kayu(nama, a, b, skala, arah, .42, .35)
def _susut(P, d):
    """Garis tepi tertutup P (x, z) yang dimundurkan ke dalam sejauh d."""
    n = len(P); L = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])); s = 1 if L > 0 else -1; H = []
    for i in range(n): a, b = V(P[i - 1]), V(P[(i + 1) % n]); t = (b - a).normalized(); H.append((P[i][0] - s * t.y * d, P[i][1] + s * t.x * d))
    return H
def c8_betis():
    """Tungkai bawah terpotong memanjang dari samping, dua kotak 18 x 30 satuan: otot lemas dengan telapak menapak, lalu otot menguncup dengan tumit terangkat.
    Saluran vena kosong lurus di x 9 kotaknya: lebar 2,6 dari y 0 sampai 21 (kiri); di kanan menyempit menjadi 1,4 di y 4 sampai 11 dan kembali 2,6 mulai y 15, berakhir di y 19."""
    kl = mat('kulit betis', '#e6b893', .55, sss=.12, lapis=.15); lk = mat('lemak betis', '#ffe9cf', .7, sss=.2, pijar=.18); tl = mat('tulang', '#f3e8cb', .45, lapis=.3, benjol=.2, frek=5); ur = mat('urat', '#fbf7f0', .35, lapis=.5, benjol=.3, frek=9); sl = mat('saluran vena', '#fffaf4', .6, pijar=.4); lt = kayu('lantai', '#d9a566', '#a9743f', .6, 'X', .45, .25)
    LUAR = ([(46, -30), (40, 20), (36, 70), (38, 115), (48, 165), (58, 205), (62, 240), (56, 262), (50, 280), (56, 293), (76, 296), (110, 294), (140, 296), (163, 296), (172, 289), (168, 279), (150, 270), (128, 258), (118, 240), (116, 210), (124, 160), (134, 100), (140, 50), (138, 10), (138, -30)],
            [(42, -30), (34, 10), (26, 50), (26, 85), (36, 130), (50, 170), (58, 200), (54, 218), (50, 234), (58, 246), (76, 254), (100, 272), (122, 288), (140, 296), (163, 296), (172, 289), (168, 279), (152, 268), (136, 248), (124, 222), (117, 200), (122, 165), (132, 110), (139, 60), (139, 20), (138, -30)])
    OTOT = ([(66, -34), (52, 0), (45, 50), (44, 95), (52, 145), (62, 188), (66, 196), (72, 186), (76, 150), (77, 100), (77, 40), (77, 0), (76, -34)], [(64, -34), (46, -4), (34, 35), (31, 75), (40, 120), (52, 152), (57, 162), (66, 156), (77, 135), (83, 110), (83, 50), (80, 15), (77, -10), (76, -34)])
    DALAM = ([(103, -34), (103, 60), (103, 150), (100, 205), (104, 214), (111, 190), (117, 140), (121, 80), (122, 20), (121, -34)], [(103, -34), (101, 0), (97, 45), (97, 110), (101, 145), (101, 180), (105, 186), (112, 165), (118, 125), (122, 70), (123, 20), (121, -34)])
    TULANG = ([(129, -34), (128, 50), (122, 140), (109, 215), (101, 238)], [(129, -34), (128, 40), (121, 125), (109, 182), (102, 204)]); TUMIT = (((93, 255), (88, 262), (67, 278)), ((92, 221), (86, 226), (65, 236))); KAKI = (((104, 260), (138, 283)), ((103, 229), (138, 280))); URAT = ([(64, 150, .9), (66, 178, .55), (67, 200, .2), (67, 232, .1), (63, 262, .1), (61, 276, .2)], [(52, 125, 1.0), (56, 148, .55), (59, 168, .2), (62, 196, .1), (59, 222, .1), (59, 233, .2)])
    for n, x0 in enumerate(_kotak_sel(2, 18)):
        T = lambda P: [(x0 + (x - 90) / 10, 30 - y / 10) for x, y in P]; T3 = lambda P, y: [(x, y, z) for x, z in T(P)]; W = _tutup(T(LUAR[n]), 6)
        lempeng(W, 3.0, kl, (0, 1.7, 0), (pi / 2, 0, 0), tumpul=.30); lempeng(_susut(W, .52), 1.0, lk, (0, .62, 0), (pi / 2, 0, 0), tumpul=.05); lempeng(T([(77, -34), (77, 0), (78, 60), (78, 190), (82, 222 - 26 * n), (100, 222 - 26 * n), (103, 180), (103, 0), (103, -34)]), .4, sl, (0, .24, 0), (pi / 2, 0, 0), tumpul=.02)
        m1, m2 = (_otot('otot betis kuat', '#d8393e', '#ab262f'), _otot('otot dalam kuat', '#c93a42', '#9a2530')) if n else (_otot('otot betis', '#d4605c', '#b0434a'), _otot('otot betis dalam', '#c4555a', '#9f3d47'))
        pipa([(x0 + (x - 90) / 10, y, 30 - z / 10) for x, z, y in URAT[n]], .42, ur, ujung=lambda t: 1.35 - .55 * sin(pi * t) ** .7); _kembung(_tutup(T(OTOT[n]), 5), 1.9 if n else 1.3, m1, .12, .15, .1, halus_=8); _kembung(_tutup(T(DALAM[n]), 5), 1.2 if n else .9, m2, .12, .15, .1, halus_=8)
        u = T3(TULANG[n], .15); lebur([pipa(u, .62, tl, ujung=lambda t: 1 + .35 * max(0, (t - .6) / .4) ** 2), bola(.98, u[-1], None, (1, .9, .8), 28), bola(.62, (u[-1][0] + .55, u[-1][1], u[-1][2] - .55), None, (.8, .8, 1), 24)], tl, .06, 6); a, b, c = T3(TUMIT[n], .1); lebur([bola(.95, a, None, seg=24), bola(.75, b, None, seg=24), antara(b, c, .72, None, .95), bola(.98, c, None, seg=24)], tl, .06, 6); a, b = T3(KAKI[n], .1); lebur([bola(.72, a, None, seg=24), antara(a, b, .50, None, .42), bola(.55, b, None, seg=24)], tl, .06, 4); a, b = T3([(145, 287), (163, 289.5)], .1); lebur([antara(a, b, .36, None, .28), bola(.42, a, None, seg=20), bola(.33, b, None, seg=20)], tl, .05, 3)
        kubus((16.8, 5, .5), (x0, 1.7, .08), lt, .06)
    _terang(2.6); lampu((-14, -34, 30), 4200, 12, '#fff4e6', (0, 0, 14)); kamera_datar(36, 0, (0, 0, 15)); return dict(tembus=True, terang=.05)
# ---------- jantung terbelah: satu permukaan yang ketinggiannya dihitung dari jarak ke tepi setiap ruang ----------
JAN = dict(
    ra=[(-5.6, 13.5), (-4.2, 13.5), (-3.05, 12.7), (-2.6, 11.4), (-2.65, 10.3), (-3.3, 9.6), (-4.6, 9.0), (-6.0, 9.1), (-7.1, 10.0), (-7.4, 11.4), (-6.9, 12.8)],
    rv=[(-4.7, 8.35), (-3.6, 8.75), (-2.4, 9.25), (-1.6, 9.6), (-.5, 9.6), (-.05, 8.6), (.15, 7.4), (.62, 5.8), (1.12, 4.3), (1.25, 3.25), (.5, 2.8), (-1.1, 3.4), (-3.0, 4.6), (-4.35, 6.0), (-4.9, 7.4)],
    lv=[(1.75, 9.3), (1.5, 8.2), (1.75, 6.9), (2.25, 5.4), (2.9, 4.1), (3.6, 3.35), (4.3, 3.8), (5.0, 5.0), (5.5, 6.7), (5.55, 8.2), (5.1, 9.2), (4.0, 9.45), (2.7, 9.5)],
    la=[(3.3, 13.4), (2.7, 12.5), (2.65, 11.2), (3.0, 10.3), (4.0, 9.95), (5.3, 9.95), (6.2, 10.4), (6.75, 11.5), (6.5, 12.8), (5.6, 13.5), (4.4, 13.65)])
KATUP = dict(tri=((-3.5, 9.05), (.45, -1), 1.30), mit=((4.1, 9.65), (-.1, -1), 1.30), pul=((-1.05, 10.1), (.35, 1), .95), aor=((1.6, 10.3), (-.3, 1), .95))     # pusat, arah aliran, jari-jari
def _lembut(t): t = max(0, min(1, t)); return t * t * (3 - 2 * t)
def _ciut(P, s, c, w): return [(x + (1 - s) * w(x, z) * (c[0] - x), z + (1 - s) * w(x, z) * (c[1] - z)) for x, z in P]
def _ruang_jantung(sa, sv):
    """Garis tepi keempat ruang kalau serambinya tinggal sa dan biliknya tinggal sv dari ukuran penuh; lubang katupnya tetap di tempat."""
    return dict(ra=_ciut(JAN['ra'], sa, (-5.5, 11.3), lambda x, z: _lembut((z - 8.9) / 1.4)), la=_ciut(JAN['la'], sa, (4.5, 11.7), lambda x, z: _lembut((z - 9.7) / 1.4)), rv=_ciut(JAN['rv'], sv, (-.25, 7.0), lambda x, z: _lembut((9.0 - z) / 2.0)), lv=_ciut(JAN['lv'], sv, (3.55, 7.2), lambda x, z: _lembut((9.3 - z) / 2.0)))
def _jarak_bertanda(P, X, Z):
    """Jarak bertanda dari titik-titik (X, Z) ke garis tepi tertutup P; negatif di dalam."""
    import numpy as np
    m = np.full(X.shape, 1e9); d = np.zeros(X.shape, bool)
    for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
        u, v = c - a, e - b; t = np.clip(((X - a) * u + (Z - b) * v) / (u * u + v * v + 1e-12), 0, 1); m = np.minimum(m, (X - a - t * u) ** 2 + (Z - b - t * v) ** 2)
        if b != e: d ^= ((b > Z) != (e > Z)) & (X < u * (Z - b) / v + a)
    return np.sqrt(m) * np.where(d, -1, 1)
def _jarak_kotak(c, arah, R, l0, l1, X, Z, bulat=.15):
    """Jarak bertanda ke saluran lurus: berpusat di c, searah `arah`, setengah lebarnya R, dari l0 sampai l1."""
    import numpy as np
    k = math.hypot(*arah); ex, ez = arah[0] / k, arah[1] / k; u = (X - c[0]) * ex + (Z - c[1]) * ez - (l0 + l1) / 2; w = (X - c[0]) * ez - (Z - c[1]) * ex; a, b = abs(u) - (l1 - l0) / 2 + bulat, abs(w) - R + bulat; return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - bulat
def _satu(a, b, k=.3):
    import numpy as np
    h = np.maximum(k - abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k / 4
def _bahan_jantung():
    """Dinding merah muda (makin tua kalau menguncup), tepi rongga terang, rongga kanan kebiruan dan rongga kiri kemerahan; dibaca dari atribut dalam, sisi, dan tegang."""
    from kit import _jenjang
    m = mat('jantung terbelah', '#e98f87', .36, lapis=.45, sss=.12, benjol=.10, frek=3); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']
    def baca(q): a = n.new('ShaderNodeAttribute'); a.attribute_name = q; return a.outputs['Fac']
    def aduk(f, a, b):
        x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; l.new(f, x.inputs[0])
        for i, c in ((6, a), (7, b)):
            if isinstance(c, str): x.inputs[i].default_value = warna(c)
            else: l.new(c, x.inputs[i])
        return x.outputs[2]
    d = baca('dalam'); q = n.new('ShaderNodeMapRange'); q.inputs[2].default_value = 1.9; l.new(d, q.inputs[0]); R = []
    for dft in ([(0, '#dfe6fb'), (.10, '#dfe6fb'), (.17, '#8fa9e2'), (.6, '#5f82d2'), (1, '#4a6fc6')], [(0, '#ffe0d6'), (.10, '#ffe0d6'), (.17, '#ef8078'), (.6, '#dd4a4e'), (1, '#c93640')]): r = _jenjang(n, dft); l.new(q.outputs[0], r.inputs[0]); R.append(r.outputs[0])
    b = n.new('ShaderNodeMapRange'); b.interpolation_type = 'SMOOTHSTEP'; b.inputs[1].default_value = .03; b.inputs[2].default_value = .10; l.new(d, b.inputs[0]); l.new(aduk(b.outputs[0], aduk(baca('tegang'), '#f4948a', '#cf5450'), aduk(baca('sisi'), R[0], R[1])), p.inputs['Base Color']); return m
def _permukaan_rongga(kn, kr, lr, X, Z, h, tegang, m, dalam=1.75, halus=55):
    """Permukaan organ terbelah dari tiga medan jarak bertanda: rongga kanan kn, rongga kiri kr, dan batas luar lr. Rongganya cekung, tepi luarnya membulat, dan nilai tegang (0-1) menuakan warna dindingnya."""
    import numpy as np
    cv = np.minimum(kn, kr); t = np.clip(-cv / dalam, 0, 1); d = 1.085 * dalam * np.sqrt(1 - (1 - t) ** 2); w = np.clip((-cv - .25) / .3, 0, 1)
    for _ in range(halus): e = d.copy(); e[1:-1, 1:-1] = (d[2:, 1:-1] + d[:-2, 1:-1] + d[1:-1, 2:] + d[1:-1, :-2]) / 4; d = d + w * (e - d)
    r = .55; e = np.clip(-lr, 0, r); y = d + r - np.sqrt(np.maximum(r * r - (r - e) ** 2, 0)) - .22 * np.clip(-lr / 2.5, 0, 1) ** .5 * (cv > 0) * np.clip(cv / .5, 0, 1)
    gx, gz = np.gradient(lr, h); g = gx ** 2 + gz ** 2 + 1e-9; dl = lr < 0; tetangga = dl.copy(); tetangga[1:] |= dl[:-1]; tetangga[:-1] |= dl[1:]; u = tetangga.copy(); tetangga[:, 1:] |= u[:, :-1]; tetangga[:, :-1] |= u[:, 1:]; tepi = tetangga & ~dl; X2, Z2 = np.where(tepi, X - lr * gx / g, X), np.where(tepi, Z - lr * gz / g, Z)
    no = -np.ones(X.shape, int); no[tetangga] = np.arange(tetangga.sum()); a, b, c, e = no[:-1, :-1], no[1:, :-1], no[1:, 1:], no[:-1, 1:]; ada = (a >= 0) & (b >= 0) & (c >= 0) & (e >= 0) & (dl[:-1, :-1] | dl[1:, :-1] | dl[1:, 1:] | dl[:-1, 1:]); f = np.stack([a[ada], b[ada], c[ada], e[ada]], 1)
    o = jala('organ terbelah', np.stack([X2[tetangga], y[tetangga], Z2[tetangga]], 1).tolist(), f.tolist(), m, sudut=0)
    for nama, v in (('dalam', d), ('sisi', (kr < kn).astype(float)), ('tegang', tegang * np.ones(X.shape))): o.data.attributes.new(nama, 'FLOAT', 'POINT').data.foreach_set('value', v[tetangga].astype('f'))
    return o
def _petak_titik(x0, x1, z0, z1, h): import numpy as np; return np.meshgrid(np.arange(x0, x1, h), np.arange(z0, z1, h), indexing='ij')
def _permukaan_jantung(R, sa, sv, ta, tv, m, h=.06):
    import numpy as np
    X, Z = _petak_titik(-9, 9, .6, 15.4, h); D = {k: _jarak_bertanda(_tutup(P, 6), X, Z) for k, P in R.items()}; K = KATUP
    tri, mit = _jarak_kotak(*K['tri'], -.7, .6, X, Z), _jarak_kotak(*K['mit'], -.6, .6, X, Z); pul, aor = _jarak_kotak(*K['pul'], -1.0, 1.25, X, Z), _jarak_kotak(*K['aor'], -1.2, 1.25, X, Z)
    vka, vkb = _jarak_kotak((-4.9, 13.6), (0, 1), .84, -1.6, .7, X, Z), _jarak_kotak((-6.4, 9.0), (0, 1), .80, -.7, 1.7, X, Z); p1, p2 = _jarak_kotak((6.5, 12.35), (1, .12), .46, -1.4, .85, X, Z), _jarak_kotak((6.5, 10.95), (1, -.10), .46, -1.4, .85, X, Z)
    kn = _satu(_satu(_satu(D['ra'], vka), vkb, .7), _satu(_satu(tri, D['ra'], .2), _satu(D['rv'], pul, .5), .2)); kr = _satu(_satu(_satu(D['la'], p1), p2), _satu(_satu(mit, D['la'], .2), _satu(D['lv'], aor, .5), .2))
    lr = D['ra'] - .40 - .45 * (1 - sa)
    for a, k in ((D['la'] - .40 - .45 * (1 - sa), .6), (D['rv'] - .54 - .75 * (1 - sv), .6), (D['lv'] - 1.5 - 1.3 * (1 - sv), .8), (pul - .38, .5), (aor - .38, .5), (vka - .32, .4), (vkb - .32, .4), (p1 - .28, .3), (p2 - .28, .3), (tri - .5, .5), (mit - .6, .5)): lr = _satu(lr, a, k)
    at = np.minimum(D['ra'] - .4, D['la'] - .4); bl = np.minimum(D['rv'] - .5, D['lv'] - 1.5); q = np.clip(.5 + (at - bl) / 1.2, 0, 1); return _permukaan_rongga(kn, kr, lr, X, Z, h, tv * q + ta * (1 - q), m)
def _katup(c, arah, R, buka, maju, H, kubah, m, tebal=.13, dalam=1.15, takik=.55, lebar=1):
    """Separuh belakang katup berdaun dua di saluran berjari-jari R yang berpusat di c. buka: jarak tepi bebasnya dari tengah, maju: letak tepi bebasnya searah aliran, H: dalamnya kantong, kubah: gembungan (negatif = melawan aliran), lebar: bagian setengah lingkaran yang ditutup tiap daun (1 = sampai bertemu di belakang)."""
    k = math.hypot(*arah); e, s = V((arah[0] / k, 0, arah[1] / k)), V((arah[1] / k, 0, -arah[0] / k)); c = V((c[0], 0, c[1])); O = []
    for q in (-1, 1):
        def f(i, j): a = pi / 2 * i * lebar; u = j ** .9; w = R * cos(a) * (1 - u) + buka * cos(a) * u; h = -H * cos(a) ** .8 * (1 - j) + maju * (1 - takik * sin(a) ** 2 if lebar == 1 else 1 - .85 * i ** 2.2) * j + kubah * sin(pi * j) * (.35 + .65 * cos(a)); return tuple(c + s * q * w + e * h + V((0, dalam * R * sin(a) * (1 - .06 * j) - .03, 0)))
        O.append(lembar(f, 22, 18, m, tebal=tebal, nama='daun katup'))
    return O
def _cincin(R, r, pos, arah, m, seg=56):
    """Cincin bulat berjari-jari R setebal r di pos, menghadap `arah`."""
    o = bubut([(R + r * cos(2 * pi * i / 16), r * sin(2 * pi * i / 16)) for i in range(17)], m, tuple(pos), seg=seg); o.rotation_euler = V(arah).to_track_quat('Z', 'Y').to_euler(); return o
def _buluh(P, r, m, rim, lumen, n=70, terbuka=(0, 1), y=0, kerah=None):
    """Pembuluh utuh lewat titik-titik P (x, y, z); ujung yang disebut di `terbuka` (0 pangkal, 1 ujung) terlihat terpotong dan berongga."""
    H = _mulus([(a, b + y, c) for a, b, c in P], n); _tabung(H, lambda t, a: r, m, 32, nama='pembuluh')
    if kerah: _cincin(r * .97, .17, H[0], H[1] - H[0], kerah)
    for q in terbuka: p, d = (H[-1], H[-1] - H[-3]) if q else (H[0], H[0] - H[2]); d.normalize(); k = d.to_track_quat('Z', 'Y').to_euler(); bubut([(r * 1.03, -.10), (r * 1.06, .0), (r * .98, .07), (r * .80, .05), (r * .76, -.12)], rim, tuple(p), seg=40).rotation_euler = k; o = silinder(r * .80, .05, tuple(p - d * .02), lumen, .01, seg=40); o.rotation_euler = k
SIKAP_JANTUNG = [(1.0, .85, 1, 0, 0, 0), (.70, 1.0, 1, 0, 1, 0), (.75, 1.0, 0, 0, .3, .45), (.85, .80, 0, 1, 0, .8), (.95, .55, 0, 1, 0, 1), (1.0, .55, 0, 0, 0, .6), (.90, .70, 1, 0, 0, 0), (.95, .78, 1, 0, 0, 0)]     # serambi, bilik, katup serambi-bilik terbuka, katup arteri terbuka, tegang serambi, tegang bilik
def _jantung(n):
    """Jantung terbelah pada sikap n (0-7), tampak depan; x -10 sampai 10, z 0 sampai 22. Letak dalam sel 200 x 220 satuan SVG: serambi kanan (50, 107), bilik kanan (87, 160), serambi kiri (146, 102), bilik kiri (136, 152), sekat (111, 155), vena kava atas (51, 60) dan bawah (35, 165), aorta (122, 43), arteri pulmonalis (124, 74), vena pulmonalis (182, 94) dan (182, 113); katup kanan (65, 130), katup kiri (141, 124), pangkal arteri pulmonalis (90, 119), pangkal aorta (116, 117)."""
    sa, sv, av, sl, ta, tv = SIKAP_JANTUNG[n]; kt = mat('daun katup jantung', '#fff6ec', .4, lapis=.5, sss=.25); pp = mat('otot penegang', '#ee9f94', .4, lapis=.4, sss=.1); tl = mat('tali katup', '#fffaf2', .5, lapis=.3); _permukaan_jantung(_ruang_jantung(sa, sv), sa, sv, ta, tv, _bahan_jantung())
    mr, bi = _organ('arteri merah', '#d93a40', '#c42f36', kasar=.3), _organ('vena biru', '#5580d8', '#4871c8', kasar=.3); rm, rb = mat('tepi merah', '#f7a89c', .4, lapis=.4), mat('tepi biru', '#b9c9f2', .4, lapis=.4); kr = mat('kerah jantung', '#f7a89f', .4, lapis=.4, sss=.1); lm, lb = mat('lubang merah', '#8c1f27', .6), mat('lubang biru', '#2f4a92', .6)
    _katup(*KATUP['tri'], *((.80, 2.0, 0, .0) if av else (.02, .35, 0, -.42)), kt, lebar=.68 if av else 1); _katup(*KATUP['mit'], *((.80, 2.0, 0, .0) if av else (.02, .35, 0, -.42)), kt, lebar=.68 if av else 1)
    [_katup(*KATUP[k], *((.80, 1.05, .30, .02) if sl else (.02, .22, .50, -.34)), kt, .11, takik=.0, lebar=.62 if sl else 1) for k in ('pul', 'aor')]
    # otot penegang dan tali katup ikut bergerak bersama dinding bilik
    for g, c, w0, pasang in (('tri', (-.25, 7.0), 9.0, (((-2.6, 4.9), (-2.95, 6.2), -1), ((-.15, 4.5), (-.95, 5.9), 1))), ('mit', (3.55, 7.2), 9.3, (((2.55, 4.55), (3.0, 6.0), -1), ((4.75, 4.75), (4.55, 6.1), 1)))):
        (cx, cz), ar, R = KATUP[g]; k = math.hypot(*ar); ex, ez = ar[0] / k, ar[1] / k
        for p, q, sisi in pasang:
            (px, pz), (qx, qz) = _ciut([p, q], sv, c, lambda x, z: _lembut((w0 - z) / 2.0)); lebur([antara((px, .75, pz), (qx, .55, qz), .42, None, .26), bola(.26, (qx, .55, qz), None, seg=16)], pp, .05, 4); sx, sz = ez * -sisi, -ex * -sisi; bk, mj = (.80, 1.9) if av else (.32, .40)
            for d in (-.22, .22): u = (cx + sx * (bk + d * (.5 if av else 1)) + ex * mj, cz + sz * (bk + d * (.5 if av else 1)) + ez * mj); antara((qx + sx * d * .5, .50, qz + .15), (u[0], .22, u[1]), .035, tl, seg=8)
    _buluh([(-4.9, .15, 13.9), (-4.9, .15, 15.6), (-4.75, .05, 17.3), (-4.6, -.9, 18.6)], 1.13, bi, rb, lb, terbuka=(1,), kerah=kr); _buluh([(-6.45, .25, 8.6), (-6.5, .3, 6.5), (-6.55, .2, 4.4), (-6.55, -.8, 3.0)], 1.15, bi, rb, lb, terbuka=(1,), kerah=kr)
    _buluh([(6.9, .15, 12.40), (8.0, .1, 12.62), (9.1, -.55, 12.85)], .74, mr, rm, lm, 40, (1,), kerah=kr); _buluh([(6.9, .15, 10.92), (8.0, .1, 10.75), (9.1, -.55, 10.55)], .74, mr, rm, lm, 40, (1,), kerah=kr)
    _buluh([(1.28, .15, 11.35), (.98, .15, 12.3), (.35, .6, 13.7), (-.12, .9, 15.0), (.0, 1.0, 16.4), (.9, 1.1, 17.5), (2.6, 1.3, 17.75), (4.1, 1.7, 16.7), (4.6, 2.2, 15.0), (4.6, 2.6, 13.4)], 1.24, mr, rm, lm, 120, (), kerah=kr)
    for P, r in (([(.35, 1.0, 17.2), (.0, .8, 18.6), (-.35, .0, 19.9)], .48), ([(1.6, 1.1, 17.9), (1.65, .8, 19.2), (1.7, .0, 20.4)], .42), ([(2.9, 1.3, 17.8), (3.3, .9, 18.9), (3.7, .1, 20.0)], .44)): _buluh(P, r, mr, rm, lm, 30, (1,))
    _buluh([(-.62, -.05, 11.25), (-.10, -.75, 12.4), (.95, -1.0, 13.6), (2.4, -.6, 14.6), (4.2, -.1, 15.1), (6.0, -.1, 15.15), (7.6, -.8, 15.0)], 1.10, bi, rb, lb, 110, (1,), kerah=kr); _buluh([(1.3, -.5, 14.0), (.4, 1.4, 14.7), (-1.6, 2.7, 14.85), (-4.6, 2.7, 14.7), (-6.6, 1.9, 14.6), (-8.0, .8, 14.5)], .98, bi, rb, lb, 90, (1,))
def c8_jantung_sikap():
    """Delapan sikap jantung terbelah dalam satu denyut, 4 x 2 sel 20 x 22 satuan."""
    for n in range(8):
        with Kumpul() as g: _jantung(n)
        induk(g.isi, (-30 + 20 * (n % 4), 0, 0 if n < 4 else -22))
    _cahaya_jantung(); kamera_datar(80, 0, (0, 0, 0)); return dict(tembus=True, terang=.05)
def _cahaya_jantung(): _terang(2.2); matahari((.42, 1, -.62), 2.6, '#fff4e6', 9)
def c8_jantung_belah():
    """Jantung terbelah saat beristirahat, 36 x 30 satuan; letaknya sama dengan _jantung ditambah (80, 40) satuan SVG."""
    with Kumpul() as g: _jantung(0)
    induk(g.isi, (0, 0, 4)); _cahaya_jantung(); kamera_datar(36, 0, (0, 0, 15)); return dict(tembus=True, terang=.05)
# ---------- lembar organ untuk peta peredaran darah: lima sel 12 x 12 satuan, titik asalnya di tengah sel ----------
def _skema_jantung():
    """Jantung empat ruang yang disederhanakan, terbelah, 12 x 12 satuan. Letak dalam sel 120 x 120 satuan SVG: serambi kanan (27, 35), bilik kanan (40, 78), serambi kiri (93, 35), bilik kiri (85, 78), katup (29, 56) dan (89, 56), katup pangkal arteri (53, 51) dan (69, 51). Mulut pembuluh selebar 11: vena kava (0, 36), vena pulmonalis (120, 36), arteri pulmonalis (53, 5), aorta (69, 5)."""
    import numpy as np
    X, Z = _petak_titik(-6, 6, -6, 6, .045); D = lambda P: _jarak_bertanda(_tutup(P, 6), X, Z)
    ra = D([(-4.3, 4.0), (-3.0, 4.15), (-2.0, 3.5), (-1.8, 2.3), (-2.1, 1.2), (-3.2, .75), (-4.4, .95), (-5.05, 1.9), (-5.0, 3.2)]); la = D([(4.2, 4.0), (3.0, 4.15), (2.05, 3.5), (1.85, 2.3), (2.1, 1.2), (3.1, .75), (4.2, .95), (4.85, 1.9), (4.8, 3.2)])
    rv = D([(-4.35, -.2), (-3.0, .1), (-1.6, .2), (-.75, -.1), (-.6, -1.4), (-.3, -2.9), (.05, -4.2), (-.4, -4.75), (-1.6, -4.2), (-3.2, -2.9), (-4.3, -1.4)]); lv = D([(1.15, -.1), (2.3, .1), (3.4, -.1), (3.75, -1.2), (3.45, -2.6), (2.55, -3.85), (1.75, -3.5), (1.2, -2.2), (1.0, -1.0)])
    tri, mit = _jarak_kotak((-3.1, .4), (0, 1), .95, -.9, .9, X, Z), _jarak_kotak((2.9, .4), (0, 1), .90, -.9, .9, X, Z); pul, aor = _jarak_kotak((-.72, 2.2), (-.02, 1), .56, -3.2, 3.6, X, Z), _jarak_kotak((.92, 2.2), (.02, 1), .56, -3.0, 3.6, X, Z); vk, vp = _jarak_kotak((-5.2, 2.4), (1, 0), .56, -2.0, 1.2, X, Z), _jarak_kotak((5.0, 2.4), (1, 0), .56, -1.2, 2.0, X, Z)
    kn = _satu(_satu(_satu(ra, vk, .5), tri, .3), _satu(rv, pul, .5), .3); kr = _satu(_satu(_satu(la, vp, .5), mit, .3), _satu(lv, aor, .5), .3); lr = ra - .42
    for a, k in ((la - .42, .7), (rv - .5, .7), (lv - 1.15, .8), (pul - .34, .5), (aor - .34, .5), (vk - .34, .5), (vp - .34, .5), (tri - .5, .5), (mit - .6, .5)): lr = _satu(lr, a, k)
    batas = np.maximum(np.maximum(abs(X) - 5.92, Z - 5.55), -Z - 5.9); lr = np.maximum(lr, batas); _permukaan_rongga(kn, kr, lr, X, Z, .045, .25, _bahan_jantung(), 1.2, 40)
    kt = mat('daun katup jantung', '#fff6ec', .4, lapis=.5, sss=.25); [_katup((c, .55), (0, -1), .95, .50, 1.55, 0, .10, kt, .13, lebar=.36) for c in (-3.1, 2.9)]; [_katup((c, .9), (0, 1), .56, .02, .16, .38, -.22, kt, .10, takik=0) for c in (-.70, .94)]
def _dekat_garis(P):
    """Fungsi jarak dari titik (x, z) ke garis patah P."""
    T = list(zip(P, P[1:]))
    def f(x, z):
        r = 1e9
        for (a, b), (c, e) in T: u, v = c - a, e - b; t = max(0, min(1, ((x - a) * u + (z - b) * v) / (u * u + v * v))); r = min(r, math.hypot(x - a - t * u, z - b - t * v))
        return r
    return f
def _paru():
    """Sepasang paru-paru dengan batang tenggorokan, tampak depan: paru kanan (kiri gambar) tiga gelambir, paru kiri dua gelambir dengan lekuk tempat jantung."""
    a = _organ('paru', '#f0988f', '#e27f79', kasar=.40, lapis=.4); tr = mat('batang tenggorokan', '#f6e6d2', .5, lapis=.25, sss=.1); cc = mat('cincin tenggorokan', '#dcbf9f', .5, lapis=.2); K = lambda G: (lambda x, z: -.62 * sum(math.exp(-(q(x, z) / .13) ** 2) for q in G))
    for P, G in (([(-.85, 2.9), (-1.0, 3.9), (-1.75, 4.75), (-2.75, 4.65), (-3.85, 3.6), (-4.75, 1.9), (-5.3, -.4), (-5.6, -2.9), (-5.65, -4.9), (-5.1, -5.05), (-3.9, -4.35), (-2.4, -3.95), (-1.1, -3.95), (-.72, -3.3), (-.75, -.5), (-1.15, .9), (-1.05, 2.0)], ([(-.2, 1.35), (-2.4, 1.05), (-6, 1.0)], [(-6, .75), (-3.6, -.7), (-2.2, -2.2), (-1.5, -4.4)])),
                 ([(.85, 2.9), (1.0, 3.9), (1.75, 4.75), (2.75, 4.65), (3.85, 3.6), (4.75, 1.9), (5.3, -.4), (5.6, -2.9), (5.65, -4.9), (5.1, -5.05), (3.9, -4.4), (2.7, -4.0), (2.0, -3.4), (1.95, -2.4), (2.05, -1.4), (1.5, -.4), (1.15, .9), (1.05, 2.0)], ([(.6, 2.2), (2.3, 1.2), (3.8, -.6), (4.5, -2.6), (4.6, -5.2)],))): _kembung(_tutup(P, 6), 1.9, a, .055, tambah=K([_dekat_garis(q) for q in G]), halus_=3)
    _tabung(_mulus([(0, -.5, 5.8), (0, -.45, 4.4), (0, -.4, 3.0)], 30), lambda t, a: .60, tr, 28); [_tabung(_mulus([(0, -.4, 3.25), (s * .45, -.45, 2.6), (s * 1.1, -.55, 2.05), (s * 1.6, .2, 1.6)], 30), lambda t, a: .46 - .06 * t, tr, 24) for s in (-1, 1)]; [_cincin(.59, .10, (0, -.47, 5.5 - .40 * i), (0, 0, 1), cc, 40) for i in range(6)]
def _otak():
    """Otak dari samping, dahinya ke kiri gambar: otak besar berlipat, otak kecil, dan batang otak."""
    from mathutils import noise
    m = mat('otak besar', '#f6b2a6', .36, lapis=.5, sss=.2, ragam=.2, gelap='#ea9a92', frek2=1.6); q = mat('otak kecil', '#e58f88', .40, lapis=.4, sss=.15); bt = mat('batang otak', '#f7d3bd', .4, lapis=.4, sss=.2)
    o = lebur([bola(1, (-.2, 0, 1.55), None, (5.1, 3.2, 3.35)), bola(1, (-3.0, 0, .85), None, (2.6, 2.7, 2.4)), bola(1, (3.1, 0, .9), None, (2.35, 2.6, 2.3))], None, .07, 10); t = lebur([bola(1, (-1.35, -1.75, -1.35), None, (2.75, 1.55, 1.25), rot=(0, rad(-14), 0)), bola(1, (1.0, -1.7, -.75), None, (2.1, 1.5, 1.15), rot=(0, rad(-20), 0))], None, .07, 12); o = lebur([o, t], m, .055, 5, nama='otak besar'); o.data.update(); N = [v.normal.copy() for v in o.data.vertices]
    for v, n in zip(o.data.vertices, N): p = v.co * .40; f = noise.noise(p + V((3, 0, 5))) + .30 * noise.noise(p * 2.3 + V((7, 3, 1))); v.co -= n * .46 * (1 - abs(sin(9.5 * f)) ** .62)
    c = bola(1, (0, 0, 0), q, (1, 1, 1), 200)
    for v in c.data.vertices: x, y, z = v.co; v.co = V((2.0 * x, 2.0 * y, 1.45 * z)); v.co += v.normal * .16 * (abs(sin(5.2 * (v.co.z + .12 * v.co.x ** 2))) ** .6 - 1)
    c.location = (2.95, 0, -2.45); c.rotation_euler = (0, rad(16), 0); _tabung(_mulus([(.9, 0, -.9), (1.0, 0, -2.3), (1.3, 0, -3.7), (1.75, 0, -5.4)], 40), lambda t, a: .82 - .36 * t + .30 * math.exp(-((t - .36) / .13) ** 2), bt, 36)
def _usus_potong():
    """Sepotong usus halus berkelok lima, kedua ujungnya terpotong dan berongga."""
    P = [(-5.0, 3.9), (-3.4, 4.35), (0, 4.35), (3.1, 4.35), (4.35, 3.3), (3.1, 2.25), (0, 2.25), (-3.1, 2.25), (-4.35, 1.2), (-3.1, .15), (0, .15), (3.1, .15), (4.35, -.9), (3.1, -1.95), (0, -1.95), (-3.1, -1.95), (-4.35, -3.0), (-3.1, -4.05), (0, -4.05), (3.4, -4.05), (5.0, -3.6)]
    H = _mulus([(x, .12 * sin(1.3 * x + z) - (1.5 if i in (0, len(P) - 1) else 0), z) for i, (x, z) in enumerate(P)], 520); m = _organ('usus potong', '#f3a283', '#e08367'); dl = mat('dalam usus potong', '#b5494b', .45, lapis=.4); tp = mat('tepi usus potong', '#f8c6b6', .4, lapis=.4)
    _tabung(H, lambda t, a: 1.0 * (1 + .045 * sin(2 * pi * t * 62) + .02 * sin(a * 3 + t * 40)), m, 40)
    for p, d in ((H[0], H[0] - H[3]), (H[-1], H[-1] - H[-4])): d.normalize(); _cincin(.80, .20, p, d, tp); o = silinder(.70, .06, tuple(p + d * .06), dl, .01, seg=40); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
def _tungkai_otot():
    """Tungkai dari samping, telapaknya ke kanan gambar: kulit tinggal di tepi dan di kaki, di dalamnya otot paha depan dan belakang, otot betis dengan urat putih ke tumit, dan tempurung lutut."""
    k = mat('kulit tungkai', '#d39a70', .5, lapis=.15, sss=.15); l = mat('dasar tungkai', '#f3c9a6', .6, sss=.1); m, m2 = _otot('otot tungkai', '#dc5a5c', '#ad353b', 'Z', 1.5), _otot('otot tungkai belakang', '#c64549', '#98292f', 'Z', 1.5); u = mat('urat tungkai', '#fff6e8', .4, lapis=.4, sss=.15)
    A = [(-3.6, 5.85), (-1.2, 5.92), (1.75, 5.85), (2.05, 4.0), (2.2, 2.4), (2.3, 1.3), (2.5, .5), (2.25, -.5), (1.95, -1.7), (1.55, -3.1), (1.4, -4.0)]; B = [(-1.05, -4.0), (-1.45, -3.0), (-2.15, -1.7), (-2.1, -.6), (-1.6, .3), (-1.95, 1.4), (-2.7, 3.0), (-3.4, 4.6)]
    lempeng(_tutup(A + [(2.1, -4.5), (3.3, -4.78), (4.4, -4.92), (4.95, -5.25), (4.85, -5.72), (4.3, -5.9), (1.5, -5.9), (-.8, -5.9), (-1.55, -5.6), (-1.5, -4.9)] + B, 6), .9, k, (0, .25, 0), (pi / 2, 0, 0), tumpul=.28); lempeng(_susut(_tutup(A + [(.3, -4.6), (-.25, -5.45), (-1.35, -5.55), (-1.4, -4.8)] + B, 6), .30), .12, l, (0, -.24, 0), (pi / 2, 0, 0), tumpul=.03)
    for P, t, b in (([(-.80, 5.70), (1.50, 5.70), (1.82, 4.0), (1.98, 2.5), (1.92, 1.45), (1.05, 1.15), (.15, 2.4), (-.50, 4.1)], 1.0, m), ([(-3.35, 5.70), (-.85, 5.70), (-.62, 4.1), (0, 2.4), (.62, 1.15), (.15, .55), (-1.35, .45), (-1.75, 1.45), (-2.5, 3.1), (-3.2, 4.6)], .95, m2), ([(-1.5, .50), (-.1, .70), (.42, -.5), (.25, -1.9), (-.35, -3.2), (-.85, -3.6), (-1.22, -2.9), (-1.95, -1.7), (-1.92, -.5)], 1.1, m), ([(1.32, -.15), (2.05, -.45), (1.75, -1.8), (1.35, -3.1), (1.15, -4.05), (.70, -3.9), (.88, -2.1), (1.12, -.95)], .7, m), ([(.35, .35), (1.25, .10), (1.05, -1.2), (.80, -2.4), (.68, -4.05), (-.15, -4.1), (-.10, -2.8), (.38, -1.3)], .7, m2)): _kembung(_tutup(P, 6), t, b, .06, -.24, halus_=2)
    _tabung(_mulus([(-.82, -.75, -2.9), (-.74, -.60, -3.7), (-.80, -.52, -4.5), (-.95, -.45, -5.3)], 30), lambda t, a: .25 + .08 * t, u, 24); bola(.62, (1.72, -.52, .62), u, (.80, .75, 1.1)); _tabung(_mulus([(1.72, -.6, .3), (1.76, -.6, -.3), (1.72, -.5, -.85)], 20), lambda t, a: .25 - .06 * t, u, 20); _tabung(_mulus([(1.35, -.85, 2.0), (1.6, -.75, 1.35), (1.72, -.6, .9)], 20), lambda t, a: .2 + .08 * t, u, 20)
def c8_organ_peta():
    """Lima organ untuk peta peredaran darah: paru-paru, jantung skema, otak, usus halus, dan otot tungkai. Lima sel 12 x 12 satuan."""
    for i, f in enumerate((_paru, _skema_jantung, _otak, _usus_potong, _tungkai_otot)):
        with Kumpul() as g: f()
        induk(g.isi, (-24 + 12 * i, 0, 0))
    _cahaya_jantung(); kamera_datar(60, 0, (0, 0, 0)); return dict(tembus=True, terang=.05)
# ---------- darah: sel darah, kartu uji golongan, kantong darah, dan pengukuran tekanan darah ----------
def _kotak_bulat(l, t, r, n=10): return [(sx * (l / 2 - r) + r * cos(a0 + pi / 2 * i / n), sz * (t / 2 - r) + r * sin(a0 + pi / 2 * i / n)) for sx, sz, a0 in ((1, 1, 0), (-1, 1, pi / 2), (-1, -1, pi), (1, -1, 1.5 * pi)) for i in range(n + 1)]
def c8_sel_darah():
    """Sel darah merah dari depan, miring 45 derajat, dan dari samping; sel darah putih, keping darah, dan gumpalan enam sel darah merah. Sel 6 x 6 satuan, 3 x 2."""
    X, Z = (-6, 0, 6), (3, -3); m = mat('sel darah merah besar', '#d3262c', .36, lapis=.45, sss=.22, benjol=.12, frek=5, ragam=.25, gelap='#b51c25', frek2=2)
    _sel_merah(2.62, m, (X[0], 0, Z[0]), (.06, -1, -.05), 96, 1.45); _sel_merah(2.62, m, (X[1], 0, Z[0]), (-.60, -.74, .30), 96, 1.25); _sel_merah(2.62, m, (X[2], 0, Z[0]), (1, -.10, .10), 96)
    b = mat('sel darah putih', '#e9defb', .28, lapis=.6, sss=.3, pijar=.10, benjol=.5, frek=8, jarak=.05, ragam=.45, gelap='#c9b4ee', frek2=4); it = mat('inti sel darah putih', '#7446a8', .34, lapis=.55, sss=.15, benjol=.3, frek=6, ragam=.35, gelap='#5b338c', frek2=2.2)
    bola(2.55, (X[0], 0, Z[1]), b, (1, .8, 1), 160, goyang=.12, frek=1.2); L = ((-1.02, .62, 1.02), (.30, 1.18, .92), (1.12, .02, .86), (.36, -1.12, .92)); lebur([bola(1, (X[0] + a, -1.42, Z[1] + c), None, (r, .62, r * .94), rot=(c * .30, 0, a * .28)) for a, c, r in L] + [antara((X[0] + a, -1.55, Z[1] + c), (X[0] + a2, -1.55, Z[1] + c2), .46, None) for (a, c, r), (a2, c2, r2) in zip(L, L[1:])], it, .05, 14)
    k = mat('keping darah', '#f8dc86', .38, lapis=.45, sss=.25, pijar=.05, benjol=.3, frek=5, ragam=.35, gelap='#e9bf5c', frek2=1.8); q = lambda a: .13 * sin(9 * a) + .09 * sin(14 * a + 1) + .12 * sin(5 * a + 2) + .14 * sin(2 * a + .6); P = [((1.95 + q(a)) * cos(a), (1.80 + q(a)) * sin(a)) for a in [2 * pi * i / 140 for i in range(140)]]; o, g = _kembung(P, 1.05, k, .06, halus_=2); o.location = (X[1], 0, Z[1]); o.visible_glossy = False
    r = 1.32
    for x, y, z, h in ((-1.05, .35, 1.0, (-.35, -.9, .3)), (.95, .55, 1.12, (.45, -.8, .5)), (1.32, .1, -.55, (.7, -.7, -.2)), (-1.3, .0, -.75, (-.7, -.75, -.25)), (.05, .25, -1.35, (.1, -.85, -.6)), (.02, -.85, .05, (.12, -1, .14))): _sel_merah(r, m, (X[2] + x, y, Z[1] + z), h, 72)
    _terang(2.2); matahari((.42, 1, -.62), 2.6, '#fff4e6', 9); kamera_datar(18, 0, (0, 0, 0)); return dict(tembus=True, terang=.05)
def c8_kartu_uji():
    """Kartu uji golongan darah, 30 x 12 satuan: tiga lekukan kosong berjari-jari 4 di x -9, 0, dan 9."""
    p, d, b = mat('kartu uji', '#ffffff', .35, lapis=.4, pijar=.35), mat('lekuk kartu uji', '#eef4fc', .25, lapis=.6, pijar=.18), mat('garis kartu uji', '#7f9cc6', .45, pijar=.1); X = (-9, 0, 9); L = [[(x + 3.98 * cos(2 * pi * i / 96), 3.98 * sin(2 * pi * i / 96)) for i in range(96)] for x in X]
    lempeng(_kotak_bulat(29.3, 11.3, 1.1), .5, p, (0, 0, 0), (pi / 2, 0, 0), L, .10)
    for x in X: bubut([(4.0 * sin(pi / 2 * q), -.80 * cos(pi / 2 * q) ** 1.15) for q in [i / 24 for i in range(24)]] + [(4.0, 0), (4.10, .30), (4.0, .20), (3.9, -.9), (0, -1.05)], d, (x, .10, 0), seg=120, rot=(pi / 2, 0, 0), sudut=0); bubut([(4.17, 0), (4.17, .03), (4.28, .03), (4.28, 0)], b, (x, -.248, 0), seg=120, rot=(pi / 2, 0, 0))
    _terang(2.1); matahari((.55, 1, -.75), 2.5, '#fff6ea', 6); kamera_datar(30, 0, (0, 0, 0)); return dict(tembus=True, terang=.40)
def c8_kantong():
    """Kantong darah tergantung, 10 x 14 satuan; labelnya kosong di x -2,8 sampai 2,8 dan z -2,5 sampai 2,5."""
    pl = mat('plastik kantong bening', '#eaf1f8', .18, lapis=1, alfa=.62); d = mat('isi kantong', '#7c0e1a', .14, lapis=1, sss=.05); l = mat('label kantong', '#ffffff', .55, lapis=.2, pijar=.28); sl = mat('selang kantong', '#8c1420', .2, lapis=.9); tp = mat('tutup selang', '#f3f6fa', .3, lapis=.5)
    U = [(x, z + .15) for x, z in _kotak_bulat(8.9, 11.5, 1.5)]
    lempeng(U, .22, pl, (0, .1, 0), (pi / 2, 0, 0), ([(1.0 * cos(a), 5.28 + .24 * sin(a)) for a in [2 * pi * i / 32 for i in range(32)]], [(-3.55 + .22 * cos(a), 5.28 + .22 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]], [(3.55 + .22 * cos(a), 5.28 + .22 * sin(a)) for a in [2 * pi * i / 24 for i in range(24)]]), .09)
    o, g = _kembung(_tutup([(-3.75, 3.6), (-3.2, 4.45), (-1.6, 4.62), (0, 4.6), (1.6, 4.62), (3.2, 4.45), (3.75, 3.6), (3.95, 1.0), (3.98, -1.8), (3.8, -4.0), (3.0, -4.95), (1.4, -5.15), (0, -5.18), (-1.4, -5.15), (-3.0, -4.95), (-3.8, -4.0), (-3.98, -1.8), (-3.95, 1.0)], 6), 1.75, d, .08)
    def muka(i, j): x, z = -2.8 + 5.6 * i, -2.5 + 5.0 * j; return x, g(x, z) - .07, z
    lembar(muka, 40, 36, l, tebal=.04)
    for x, r, t in ((-1.9, .34, 1.15), (0, .30, 1.35), (1.9, .34, 1.15)): antara((x, -.05, -4.9), (x, -.05, -5.35 - t * .45), r, pl if x else sl, r); antara((x, -.05, -5.35 - t * .45), (x, -.05, -5.35 - t), r * 1.18, tp if x else sl, r * 1.18 if x else r)
    _terang(2.1); matahari((.42, 1, -.62), 2.4, '#fff4e6', 9); kamera_datar(14, 0, (0, 0, 0)); return dict(tembus=True, terang=.03)
def c8_lengan_manset():
    """Mengukur tekanan darah, dilihat dari atas meja, 36 x 20 satuan: manset x 40-150, kepala stetoskop (195, 112), bola pompa (265, 160), piringan putih r 34 di (312, 58) tanpa angka dan jarum."""
    kl = mat('kulit lengan', '#c98d62', .5, lapis=.12, sss=.2, benjol=.12, frek=10, ragam=.15, gelap='#b87b52', frek2=.6); lempeng(_kotak_bulat(35.8, 19.8, 1.1), .8, mat('meja periksa', '#c3e2ea', .45, lapis=.25), (0, 3.6, 0), (pi / 2, 0, 0), tumpul=.15)
    H = _mulus([(-17.8, 0, -.8), (-10, 0, -.9), (-3, 0, -1.05), (1.5, .1, -1.2), (6, .35, -1.55), (9.4, .7, -2.0), (12.3, .9, -2.5)], 140)
    def r_(t, a): x = -17.8 + 30.1 * t; k = ((-17.8, 2.75), (-9, 2.95), (-2, 2.60), (1.3, 2.45), (4.6, 2.50), (8.3, 1.76), (10.6, 1.36), (11.5, 1.36), (12.3, .55)); i = next(i for i in range(8) if x <= k[i + 1][0] + 1e-6); u = _lembut((x - k[i][0]) / (k[i + 1][0] - k[i][0])); return (k[i][1] * (1 - u) + k[i + 1][1] * u) * (1 - .14 * abs(cos(a)) ** 2 * _lembut((x - 5) / 6))
    _tabung(H, r_, kl, 56, nama='lengan'); _telapak((13.55, .85, -2.80), (1, .02, -.10), (-.03, -1, 0), kl, 1, (.16, .14, .17, .22), 12.4, .30, .010, None, .05)
    for x0, a, b in ((.95, 1.5, .10), (1.75, 1.2, -.05)): pipa([(x0 + .35 * (1 - (q / a) ** 2) + b * q, .1 - (2.43 ** 2 - q * q) ** .5 + .02, -1.2 + q) for q in [-a + 2 * a * i / 14 for i in range(15)]], .045, mat('lipatan siku', '#a96f49', .7, sss=.1))
    # lengan baju, manset, dan dua selang karetnya
    bj = mat('lengan baju pasien', '#f6b84a', .8, benjol=.3, frek=8); _tabung(_mulus([(-17.95, 0, -.8), (-16.4, 0, -.82), (-15.2, 0, -.84)], 30), lambda t, a: 3.25 + .12 * sin(5 * a + 2) * t + .1 * t, bj, 56); _tabung(_mulus([(-15.75, 0, -.83), (-15.0, 0, -.84)], 12), lambda t, a: 3.40 + .12 * sin(5 * a + 2), bj, 56)
    mb, mt, mp = mat('manset', '#26407f', .72, benjol=.35, frek=28, jarak=.02), mat('tepi manset', '#5f7fc4', .6), mat('perekat manset', '#1b2f63', .85, benjol=.5, frek=40); M = _mulus([(-14.0, 0, -.86), (-8.5, 0, -.94), (-3.0, 0, -1.05)], 90); R = lambda t: 3.30 + .42 * (1 - (2 * t - 1) ** 4); _tabung(M, lambda t, a: R(t) * (1 if .012 < t < .988 else .93), mb, 72, nama='manset')
    for t in (.03, .97): i = round(t * 89); _cincin(R(t) + .02, .09, M[i], (1, 0, -.02), mt, 72)
    lembar(lambda i, j: (lambda t, a: (M[round(t * 89)].x, M[round(t * 89)].y - (R(t) + .07) * cos(a), M[round(t * 89)].z + (R(t) + .07) * sin(a)))(.10 + .80 * i, .15 + .55 * j), 60, 16, mp, tebal=.10)
    pipa([(M[round((.10 + .80 * i / 30) * 89)].x, M[round((.10 + .80 * i / 30) * 89)].y - (R(.10 + .80 * i / 30) + .13) * cos(.15), M[round((.10 + .80 * i / 30) * 89)].z + (R(.10 + .80 * i / 30) + .13) * sin(.15)) for i in range(31)], .035, mt)
    kr = mat('selang karet', '#2c3140', .4, lapis=.4); besi = _besi('#dfe4ec', .16); pipa([(-4.6, -.6, 1.9), (-4.2, .6, 3.4), (-2.4, 2.4, 4.9), (1.5, 2.85, 5.6), (6, 2.85, 5.0), (8.4, 2.8, 4.5), (9.6, 2.6, 4.3)], .27, kr, sisi=5); pipa([(-6.0, -.6, -4.1), (-5.6, .8, -5.3), (-3.6, 2.6, -6.9), (-.2, 2.85, -7.5), (3.4, 2.7, -6.8), (5.6, 2.2, -6.15), (6.2, 2.0, -6.05)], .27, kr, sisi=5)
    bubut([(0, -2.2), (.55, -2.2), (.62, -1.95), (1.0, -1.6), (1.36, -.8), (1.45, 0), (1.32, .9), (.85, 1.65), (.35, 1.95), (0, 2.0)], mat('bola pompa', '#30384a', .38, lapis=.5), (8.5, 1.75, -6.0), rot=(0, pi / 2, .0), seg=64, sudut=0); silinder(.42, .75, (6.02, 1.85, -6.03), besi, .08, (0, pi / 2, 0), 32); silinder(.30, .55, (6.35, 1.4, -5.55), besi, .10, (0, 0, 0), 24)
    # piringan pengukur: muka putih kosong
    silinder(3.80, .9, (13.2, 3.2, 4.2), mat('badan pengukur besar', '#22314f', .35, lapis=.6), .22, (pi / 2, 0, 0), 96); bubut([(3.40, 0), (3.74, 0), (3.74, .16), (3.56, .26), (3.40, .10), (3.40, 0)], besi, (13.2, 2.31, 4.2), rot=(pi / 2, 0, 0), seg=128); silinder(3.45, .02, (13.2, 2.30, 4.2), mat('muka pengukur besar', '#ffffff', .55, pijar=.30), .004, (pi / 2, 0, 0), 128); silinder(.42, .8, (9.55, 2.85, 4.3), besi, .08, (0, pi / 2, 0), 32)
    # stetoskop
    st = mat('selang stetoskop besar', '#7c2a4a', .35, lapis=.5); pipa([(1.62, -3.05, -1.9), (2.1, -2.7, -3.0), (2.75, -.4, -4.6), (2.7, 1.6, -6.3), (2.0, 2.3, -8.0), (1.5, 2.75, -9.75)], .30, st, sisi=5)
    with Kumpul() as g: silinder(1.32, .36, (0, 0, 0), besi, .10, seg=72); silinder(1.02, .10, (0, 0, .33), mat('muka stetoskop', '#c3cad6', .25, logam=.9), .03, seg=64); silinder(.62, .42, (0, 0, .36), besi, .14, seg=48); antara((0, -.1, .55), (.10, -.95, .52), .27, besi)
    induk(g.isi, (1.5, -2.42, -1.2), (pi / 2, 0, 0))
    _terang(2.0); matahari((.38, 1, -.55), 2.7, '#fff4e6', 6); kamera_datar(36, 0, (0, 0, 0)); return dict(tembus=True, terang=.03)
# ---------- makanan: menu sarapan, piring, bahan yang diuji, dan meja ujinya ----------
def _siang_atas(kuat=2.5): langit([(-1, '#c4c9d6'), (0, '#eef1f8'), (1, '#ffffff')], .50); matahari((.36, -.40, -1), kuat, '#fff4e4', 9)
def _bayang_lembut(benda_, geser=(.36, -.40), kuat=.34, lebar=.85, z=-.02, langkah=.14, batas=None):
    """Bayangan lembut di lantai z untuk gambar berlatar tembus: menghilang sejauh `lebar` dari bayangan bendanya, jadi tidak pernah terpotong. geser: arah bayangan per satuan tinggi. batas: (x0, x1, y0, y1)."""
    from mathutils.kdtree import KDTree
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); T = []
    for o in benda_:
        if o.type not in ('MESH', 'CURVE'): continue
        e = o.evaluated_get(dg); me = e.to_mesh(); M = o.matrix_world; w = [M @ q.co for q in me.vertices]; v = [(q.x + (q.z - z) * geser[0], q.y + (q.z - z) * geser[1]) for q in w]; T += v; T += [(q.x + (q.z - z) * geser[0] * h, q.y + (q.z - z) * geser[1] * h) for q in w if q.z - z > .3 for h in (.35, .7)] if len(w) < 20000 else []
        for q in me.edges:
            a, b = v[q.vertices[0]], v[q.vertices[1]]; n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / .22); T += [(a[0] + (b[0] - a[0]) * i / (n + 1), a[1] + (b[1] - a[1]) * i / (n + 1)) for i in range(1, n + 1)]
        e.to_mesh_clear()
    T = list({(round(x, 2), round(y, 2)) for x, y in T}); k = KDTree(len(T)); [k.insert((x, y, 0), i) for i, (x, y) in enumerate(T)]; k.balance(); X, Y = [q[0] for q in T], [q[1] for q in T]; x0, x1, y0, y1 = min(X) - lebar, max(X) + lebar, min(Y) - lebar, max(Y) + lebar
    if batas: x0, x1, y0, y1 = max(x0, batas[0]), min(x1, batas[1]), max(y0, batas[2]), min(y1, batas[3])
    nx, ny = max(int((x1 - x0) / langkah), 2), max(int((y1 - y0) / langkah), 2); P = [(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    A = [kuat * (1 - _lembut(k.find((x, y, 0))[2] / lebar)) ** 1.7 * (min(1, 2.2 * min(x - x0, x1 - x, y - y0, y1 - y) / lebar) if batas else 1) for x, y in P]
    m = bpy.data.materials.new('bayang lembut'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); c = n.new('ShaderNodeAttribute'); c.attribute_name = 'pekat'; t, e, x, o_ = (n.new(f'ShaderNode{q}') for q in ('BsdfTransparent', 'Emission', 'MixShader', 'OutputMaterial')); e.inputs[0].default_value = warna('#10131c'); e.inputs[1].default_value = .6; l.new(c.outputs['Fac'], x.inputs[0]); l.new(t.outputs[0], x.inputs[1]); l.new(e.outputs[0], x.inputs[2]); l.new(x.outputs[0], o_.inputs[0])
    o = jala('bayang lembut', [(x, y, z) for x, y in P], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], m, sudut=0); w = o.data.attributes.new('pekat', 'FLOAT', 'POINT'); [setattr(w.data[i], 'value', q) for i, q in enumerate(A)]; tanpa_bayang(o); o.visible_diffuse = o.visible_glossy = o.visible_transmission = False; return o
def _kubah(r, h, m, n, b=5, l=.46, w=.088, dasar=None, tabur=True):
    """Gundukan nasi yang dicetak mangkuk: n butir rebah acak di permukaan kubah berjari-jari r dan setinggi h."""
    a = _acak(b); f = lambda q: h * max(1 - q ** 2.7, 0) ** .52; T = []; bubut([((r - .10) * q, max(f(q) - .10, 0)) for q in [1 - i / 26 for i in range(27)]], dasar or m, seg=72, sudut=0)
    while len(T) < n:
        q = a.uniform(0, 1) ** .5 if len(T) % 3 else a.uniform(.80, 1); s = a.uniform(0, 2 * pi); e = .012; g = (f(min(q + e, 1)) - f(max(q - e, 0))) / ((min(q + e, 1) - max(q - e, 0)) * r); N = V((-g * cos(s), -g * sin(s), 1)).normalized(); d = N.cross(V((a.uniform(-1, 1), a.uniform(-1, 1), a.uniform(-1, 1)))).normalized(); d = (d + N * a.uniform(-.10, .50)).normalized()
        k = l * a.uniform(.75, 1.15); T.append((V((r * q * cos(s), r * q * sin(s), f(q))) - d * k / 2 - N * .02, d, k, w * a.uniform(.85, 1.15)))
    for _ in range(n // 90 if tabur else 0): s, q = a.uniform(0, 2 * pi), r * a.uniform(1.02, 1.16); d = a.uniform(0, 6.28); T.append((V((q * cos(s), q * sin(s), .09)), (cos(d), sin(d), a.uniform(-.05, .2)), l, w))
    return _jonjot(T, m, 7, 'butir nasi', ((0, .30), (.10, .78), (.35, 1.0), (.70, .92), (.92, .55)))
def _nasi_bahan(p=.38): return mat('nasi', '#fffcf2', .42, lapis=.25, sss=.25, pijar=p), mat('sela nasi', '#e2d5b4', .8, sss=.2)
def _alas_daun(r, b=2, w=('#52a838', '#2c7d28')):
    """Potongan daun pisang bundar; uratnya sejajar."""
    a = _acak(b); P = _tutup([(r * a.uniform(.955, 1.03) * cos(2 * pi * i / 22), r * a.uniform(.955, 1.03) * sin(2 * pi * i / 22)) for i in range(22)], 4); return _lembar_bentuk(P, .3, lambda x, y: (x, y, .04 + .05 * sin(x * 1.1 + 1) + .10 * max(0, math.hypot(x, y) / r - .72) * sin(3 * math.atan2(y, x) + b)), kayu('daun pisang alas', *w, .8, 'Y', .38, .35), .05)
def _isi_nasi(): _alas_daun(4.15); _kubah(3.15, 2.1, *_nasi_bahan()[:1], 2600, dasar=_nasi_bahan()[1])
def _isi_roti():
    for i, (x, y, z, q, e) in enumerate(((-1.95, -.55, .42, .17, .0), (.05, .02, .95, .0, .10), (2.05, .50, 1.50, -.16, .13))):
        with Kumpul() as g: _roti(False, 1, .26)
        induk(g.isi, (x, y, z), (-pi / 2, e, q), 4.35)
def _singkong(L, r, b, berdiri=False):
    """Sepotong singkong rebus di sepanjang sumbu x: dagingnya merekah memanjang, muka potongannya bersumbu."""
    a = _acak(b); K = [(a.uniform(0, 6.28), a.uniform(.07, .12), a.uniform(.14, .24)) for _ in range(5)] + [(-pi / 2 + .30, .13, .46), (-pi / 2 - .75, .09, .26)]; H = _mulus([(-L / 2, 0, 0), (-L / 6, .10, 0), (L / 6, -.06, 0), (L / 2, 0, 0)], 60); sd = lambda p, q: (p - q + pi) % (2 * pi) - pi
    j = lambda t, s: r * (1 - .07 * (2 * t - 1) ** 2) * (1 + .035 * sin(2 * s + b) + .02 * sin(5 * s + 7 * t)) - sum(d * math.exp(-(sd(s, k + .22 * sin(3 * t + k)) / w) ** 2) * (.45 + .55 * sin(pi * t) ** .5) for k, w, d in K)
    with Kumpul() as g:
        _tabung(H, j, kayu('singkong', '#fff0b8', '#eec56e', .9, 'X', .5, .15), 110)
        for s in (-1, 1):
            for k, (q, w) in enumerate(((.92, '#f3d995'), (.80, '#fff6d8'), (.13, '#b98f4c'))): silinder(r * q, .05, (s * (L / 2 - .005 + k * .012), 0, 0), mat(f'muka singkong{k}', w, .6, sss=.2, benjol=.5, frek=9, jarak=.03), .02, (0, pi / 2, 0), 48)
            for q in range(5): o = 2 * pi * q / 5 + .2 + a.uniform(-.2, .2); pipa([(s * (L / 2 + .045), r * k * cos(o + e), r * k * sin(o + e)) for k, e in ((.10, 0), (.34, .10), (.58, -.06), (.80, .05))], .055, mat('rekah singkong', '#d9b265', .8), sisi=3, ujung=lambda t: 1.1 - .8 * t)
    return g.isi
def _isi_singkong(): induk(_singkong(5.9, 1.30, 3), (-.45, 1.15, 1.25), (0, 0, .36)); induk(_singkong(2.6, 1.38, 8), (1.75, -1.75, 1.30), (0, -pi / 2 + .20, -.2))
def _telur_belah(u=1):
    """Separuh telur rebus dengan muka potongannya ke atas; panjangnya 2,66 u di sumbu x."""
    p = [(0, -1.33)] + [(sin(a) * (1 - .10 * cos(a)), -cos(a) * 1.33) for a in [pi * i / 30 for i in range(1, 30)]] + [(0, 1.33)]
    with Kumpul() as g:
        o = bubut(p, mat('putih telur rebus', '#fffdf6', .32, lapis=.45, sss=.3, pijar=.42), a0=0, a1=pi, seg=48, rot=(0, 0, 0), sudut=50); o.data.transform(Matrix.Rotation(pi / 2, 4, 'Y') @ Matrix.Rotation(-pi / 2, 4, 'Z')) 
        bola(.60, (.10, 0, -.02), mat('kuning telur rebus', '#ffb000', .62, sss=.12, benjol=.45, frek=22, jarak=.02, ragam=.22, gelap='#f59a00', frek2=6, pijar=.10), (1.06, 1, .20), 40); bubut([(.60, 0), (.645, .022), (.69, 0)], mat('tepi kuning telur', '#f3dc9c', .5, sss=.3), (.10, 0, 0), seg=64)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), u)
def _isi_telur():
    for x, y, q, e in ((-1.15, 1.45, .28, .05), (1.05, -1.45, .20, -.06)): o = _telur_belah(1.98); o.location = (x, y, 1.95); o.rotation_euler = (e, .04, q)
def _bahan_tempe():
    """Kedelai cokelat muda di antara jamur putih, seperti muka irisan tempe."""
    from kit import _jenjang
    m = mat('tempe', '#d9ac66', .62, sss=.10, lapis=.12, pijar=.0); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']; c = n.new('ShaderNodeTexCoord'); t, t2 = n.new('ShaderNodeTexVoronoi'), n.new('ShaderNodeTexVoronoi'); t.feature = 'DISTANCE_TO_EDGE'
    u = n.new('ShaderNodeMapping'); u.inputs['Scale'].default_value = (.80, 1.12, 1); l.new(c.outputs['Object'], u.inputs[0])
    for q in (t, t2): q.inputs['Scale'].default_value = 1.85; l.new(u.outputs[0], q.inputs['Vector'])
    r = _jenjang(n, [(0, '#c98a3c'), (.45, '#e0ac5c'), (1, '#b87a35')]); s = n.new('ShaderNodeSeparateColor'); l.new(t2.outputs['Color'], s.inputs[0]); l.new(s.outputs[0], r.inputs[0]); k = n.new('ShaderNodeMapRange'); k.interpolation_type = 'SMOOTHSTEP'; k.inputs[1].default_value = .02; k.inputs[2].default_value = .075; l.new(t.outputs['Distance'], k.inputs[0])
    e = n.new('ShaderNodeMapRange'); e.interpolation_type = 'SMOOTHSTEP'; e.inputs[1].default_value = .66; e.inputs[2].default_value = .50; l.new(t2.outputs['Distance'], e.inputs[0]); g = n.new('ShaderNodeMath'); g.operation = 'MULTIPLY'; l.new(k.outputs[0], g.inputs[0]); l.new(e.outputs[0], g.inputs[1]); k = g
    x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.inputs[6].default_value = warna('#fff8e6'); l.new(k.outputs[0], x.inputs[0]); l.new(r.outputs[0], x.inputs[7]); l.new(x.outputs[2], p.inputs['Base Color']); b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = .5; b.inputs['Distance'].default_value = .05; l.new(k.outputs[0], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal']); return m
def _isi_tempe():
    m = _bahan_tempe(); kubus((5.3, 3.6, 1.05), (-.85, .95, .53), m, .20, (0, 0, .20)); kubus((5.3, 3.6, 1.05), (.85, -1.05, 1.18), m, .20, (.20, 0, .06))
def _isi_ikan():
    """Potongan ikan bagian ekor: badan kecokelatan yang digores tiga kali, muka potongannya putih, sirip dan ekornya kering."""
    H = _lengkung([(-5.2, 1.70), (-3.9, 1.84), (-2.6, 1.80), (-1.3, 1.54), (-.1, 1.14), (.9, .76), (1.7, .52), (2.3, .47), (2.75, .56)], 8); x0, x1 = H[0][0], H[-1][0]
    def r(x): x = max(x0, min(x1, x)); return next(a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0] + 1e-9) for a, b in zip(H, H[1:]) if x <= b[0] + 1e-6)
    def el(t, a): A = r(x0 + (x1 - x0) * t); B = .50 * A; return A * B / math.hypot(B * cos(a), A * sin(a))
    muka = lambda x, y: .50 * max(r(x) ** 2 - y * y, 0) ** .5; m = _warna_lokal('ikan', [(0, '#f3d9a4'), (.30, '#e0a55a'), (.62, '#b06f34'), (1, '#6d4220')], -1.8, 1.8, 'Y', kasar=.42, lapis=.45, benjol=.55, frek=16, jarak=.03)
    d, c = V((-.72, 0, .69)), V((-3.55, 0, 0)); dg = mat('daging ikan', '#fbe6c8', .5, lapis=.2, sss=.3, benjol=.6, frek=5, jarak=.06, ragam=.35, gelap='#efc79c', frek2=3); o = _tabung([V((x0 + (x1 - x0) * i / 90, 0, 0)) for i in range(91)], el, m, 64, nama='ikan'); belah(o, tuple(c), tuple(d), dg)
    e = V((d.z, 0, -d.x)); [bola(1, tuple(c + e * u + V((0, v, 0)) + d * .01), mat('t' + w, w, .5), k, 20, (0, math.atan2(d.x, d.z), 0)) for u, v, k, w in ((0, .05, (.22, .22, .04), '#fffaf0'), (0, .05, (.09, .09, .07), '#a86f48'), (0, .92, (.09, .62, .03), '#c07a58'), (0, -.88, (.07, .55, .03), '#cf946e'))]
    s = _warna_lokal('sirip ikan', [(0, '#c98a4a'), (1, '#7a4a26')], 1.6, 4.4, 'X', kasar=.55, lapis=.25, benjol=.4, frek=10); g = mat('jari sirip', '#5e3819', .6)
    for P in ([(2.45, .42), (3.05, 1.02), (3.75, 1.62), (4.45, 1.98), (4.22, 1.15), (3.72, .42), (3.55, 0), (3.72, -.42), (4.22, -1.15), (4.45, -1.98), (3.75, -1.62), (3.05, -1.02), (2.45, -.42)], [(-2.75, 1.55), (-2.55, 2.45), (-1.75, 2.42), (-.55, 1.92), (.35, 1.28), (.30, .85)], [(-1.45, -1.35), (-1.30, -2.12), (-.55, -1.92), (.35, -1.28), (.40, -.80)]): lempeng(_tutup(P, 4), .13, s, (0, 0, .04), tumpul=.03)
    for y in (-1.72, -1.30, -.88, -.45, 0, .45, .88, 1.30, 1.72): pipa([(2.6, y * .20, .12), (3.2, y * .62, .13), (3.52 + abs(y) * .46, y, .12)], .028, g, sisi=3)
    for x in (-2.3, -1.6, -.9, -.2): pipa([(x, r(x) * .96, .13), (x + .22, r(x) + .55 - .12 * (x + 2.3), .13)], .024, g, sisi=3)
    gl, dl = mat('goresan ikan', '#4a2a12', .7), mat('daging goresan', '#fdeccb', .5, sss=.3)
    for x in (-2.35, -1.2, -.12):
        for w, mm, dz in ((.17, gl, .015), (.085, dl, .055)): lembar(lambda i, j: (lambda q, k: (q[0], q[1], muka(*q) + dz))((x + .30 * (2 * j - 1) + (i - .5) * 2 * w * sin(pi * j) ** .7, r(x) * (.70 * (2 * j - 1) + .06)), 0), 4, 26, mm)
def _warna_lokal(nama, daftar, a, b, sumbu='X', **k):
    """Seperti _gradasi_sumbu, tetapi menurut letak di bendanya sendiri, jadi ikut berpindah bersama bendanya."""
    m = _gradasi_sumbu(nama, daftar, a, b, sumbu, **k); n, l = m.node_tree.nodes, m.node_tree.links; s = next(q for q in n if q.type == 'SEPXYZ'); c = n.new('ShaderNodeTexCoord'); l.new(c.outputs['Object'], s.inputs[0]); return m
def _isi_bayam():
    """Bayam rebus: daun hijau tua yang layu bertumpuk dan tangkai hijau muda."""
    a = _acak(12); P = _tutup([(0, -1.0), (.34, -.86), (.62, -.45), (.70, -.02), (.56, .42), (.30, .78), (0, 1.02), (-.30, .78), (-.56, .42), (-.70, -.02), (-.62, -.45), (-.34, -.86)], 3); M = [mat(f'bayam{i}', w, .34, lapis=.55, sss=.12, ragam=.3, gelap=g, frek=5, benjol=.3) for i, (w, g) in enumerate((('#3f8f36', '#2c6d28'), ('#4c9f40', '#357f2f'), ('#357f30', '#235a22')))]; tl, tk = mat('tulang bayam', '#79b455', .5), mat('tangkai bayam', '#b9dc86', .4, lapis=.4, sss=.2)
    bola(1, (0, 0, .25), mat('dasar bayam', '#235a22', .6), (3.0, 2.7, .95), 32, goyang=.1)
    for i in range(9): q = 2 * pi * i / 9 + .3; pipa([(1.3 * cos(q), 1.2 * sin(q), 1.0), (2.6 * cos(q + .1), 2.4 * sin(q + .1), .62), (3.75 * cos(q + .22), 3.45 * sin(q + .22), .20)], .15, tk, sisi=4)
    for i in range(22):
        ring = 0 if i < 11 else 1 if i < 18 else 2; q = 2 * pi * i / (11, 7, 4)[ring] + .35 * ring + a.uniform(-.15, .15); R = (2.55, 1.45, .55)[ring] * a.uniform(.92, 1.08); z = (.55, 1.05, 1.42)[ring]; u = a.uniform(1.25, 1.55); k = a.uniform(.25, .55); b = a.uniform(0, 6)
        def angkat(x, y): return x * u * .92, y * u, u * (k * abs(x) * .9 - .30 * (y + .2) ** 2 + .07 * sin(4 * y + b) * (1 + abs(x)) + .05 * sin(7 * x + b))
        with Kumpul() as g: _lembar_bentuk(P, .13, angkat, M[i % 3], .05); pipa([tuple(V(angkat(0, y)) + V((0, 0, .045))) for y in (-1.25, -.6, 0, .5, .95)], .045, tl, sisi=3, ujung=lambda t: 1.4 - t); [pipa([tuple(V(angkat(s * x, y + x * .55)) + V((0, 0, .035))) for x in (0, .2, .42)], .02, tl, sisi=3) for y in (-.55, -.2, .15, .45) for s in (-1, 1)]
        induk(g.isi, (R * cos(q), R * .94 * sin(q), z), (a.uniform(-.25, .1), a.uniform(-.15, .15), q - pi / 2 + a.uniform(-.35, .35)))
def _isi_buncis():
    """Buncis potong dan irisan wortel."""
    a = _acak(21); h, h2, dl = mat('buncis', '#4f9d35', .32, lapis=.6, sss=.12, ragam=.2, gelap='#3c8429', frek=5), mat('buncis muda', '#6bb545', .32, lapis=.6, sss=.12), mat('dalam buncis', '#cfe6a0', .5); w, w2 = mat('wortel', '#f06a05', .34, lapis=.55, sss=.15), mat('tengah wortel', '#fb9f3a', .4, lapis=.4, sss=.15); bola(1, (0, 0, .1), mat('dasar tumis', '#3f7f2c', .7), (2.9, 2.6, .75), 32)
    H = lambda q: 1.15 * max(1 - (q / 3.6) ** 2, 0) ** .7
    def bebas(n, jarak, R, T):
        while len(T) < n:
            q, s = R * a.uniform(0, 1) ** .5, a.uniform(0, 6.28); p = (q * cos(s), .93 * q * sin(s))
            if all(math.hypot(p[0] - x, p[1] - y) > jarak for x, y in T): T.append(p)
        return T
    for i, (x, y) in enumerate(bebas(26, .92, 3.35, [])):
        q, L = a.uniform(0, pi), a.uniform(1.0, 1.35); z = H(math.hypot(x, y)) + .32; dx, dy, dz = cos(q) * L, sin(q) * L, a.uniform(-.22, .22); k = a.uniform(-.18, .18); m = h if i % 3 else h2
        pipa([(x - dx, y - dy, z - dz), (x - dy * k, y + dx * k, z + .06), (x + dx, y + dy, z + dz)], .29, m); [silinder(.215, .03, (x + s * dx * 1.005, y + s * dy * 1.005, z + s * dz * 1.005), dl, .01, seg=20).__setattr__('rotation_euler', V((dx, dy, dz)).to_track_quat('Z', 'Y').to_euler()) for s in (-1, 1)]
    for i, (x, y) in enumerate(bebas(12, 1.45, 3.15, [])):
        z = H(math.hypot(x, y)) + .78; r = a.uniform(.74, .92); R = (a.uniform(-.45, .30), a.uniform(-.4, .4), 0)
        with Kumpul() as g: silinder(r, .26, (0, 0, 0), w, .07, seg=48); silinder(r * .46, .03, (0, 0, .245), w2, .012, seg=24); [antara((r * .50 * cos(t), r * .50 * sin(t), .255), (r * .82 * cos(t), r * .82 * sin(t), .255), .024, w2) for t in [2 * pi * j / 10 for j in range(10)]]
        induk(g.isi, (x, y, z), R)
def _pisang_buah(m, P=None, r=.92, pucuk='#3f3018', tangkai=None):
    """Sebuah pisang rebah bersudut lima di sepanjang P; pucuknya di awal, tangkainya di akhir."""
    H = _mulus(P or [(-3.75, 1.35, 0), (-2.75, .15, 0), (-1.2, -.72, 0), (.6, -.82, 0), (2.2, -.05, 0), (3.2, 1.05, 0), (3.72, 2.05, 0)], 90); K = ((0, .20), (.035, .26), (.10, .62), (.24, .93), (.48, 1.0), (.68, .90), (.80, .62), (.88, .36), (.94, .27), (1, .31))
    def j(t, a): i = next(i for i in range(len(K) - 1) if t <= K[i + 1][0] + 1e-9); u = _lembut((t - K[i][0]) / (K[i + 1][0] - K[i][0])); return r * (K[i][1] * (1 - u) + K[i + 1][1] * u) * (1 + .085 * abs(cos(2.5 * a + .35)) ** 3 * min(1, 6 * t * (1 - t)) - .04)
    with Kumpul() as g: _tabung(H, j, m, 60, nama='pisang'); bola(r * .245, tuple(H[0]), mat('pucuk pisang', pucuk, .85), (1, 1, .9), 20); o = silinder(r * .30, .10, tuple(H[-1]), mat('potongan tangkai', tangkai or '#8a6a34', .85), .02, seg=24); o.rotation_euler = (H[-1] - H[-3]).to_track_quat('Z', 'Y').to_euler()
    return g.isi
def _isi_pisang(): induk(_pisang_buah(mat('kulit pisang kuning', '#f8d408', .40, lapis=.4, ragam=.06, gelap='#efb808', frek=4, frek2=2.5, pijar=.10)), (0, -.35, .90), (0, 0, .10))
def _isi_pepaya():
    """Sepotong pepaya memanjang: kulit hijau kekuningan, daging jingga, dan biji hitam di cekungannya."""
    X = 4.1; w = lambda x: 1.90 * max(1 - abs(x / X) ** 2.2, 0) ** .62; naik = lambda x: .55 * (x / X) ** 2; tepi = 1.35
    daging, dalam, kulit = mat('daging pepaya', '#f57a1c', .30, lapis=.5, sss=.2, ragam=.18, gelap='#ec6412', frek=5, benjol=.12), mat('rongga pepaya', '#dd3f10', .38, lapis=.45, sss=.2, benjol=.4, frek=7), _warna_lokal('kulit pepaya', [(0, '#7fa83a'), (.55, '#c3bf3c'), (1, '#eab22e')], -4, 4, 'X', kasar=.38, lapis=.5)
    x_ = lambda i: X * sin(pi * (i - .5)) * .9995; zt = lambda x: tepi * max(1 - abs(x / X) ** 2.4, 0) ** .5 + naik(x)
    for s in (-1, 1): lembar(lambda i, j: (lambda x: (x, s * w(x) * (.40 + .60 * j), zt(x) - .62 * (1 - j) * max(1 - abs(x / X) ** 2, 0)))(x_(i)), 60, 10, daging)
    lembar(lambda i, j: (lambda x, q: (x, w(x) * .40 * q, zt(x) - (.62 + .42 * (1 - q * q)) * max(1 - abs(x / X) ** 2, 0)))(x_(i), 2 * j - 1), 60, 14, dalam)
    lembar(lambda i, j: (lambda x, b: (x, w(x) * 1.045 * cos(b), naik(x) + .02 + (zt(x) - naik(x) + .05) * (1 - 1.0 * sin(b)) - .02))(x_(i), pi * j), 60, 26, kulit); a = _acak(4); bj = mat('biji pepaya', '#23231f', .18, lapis=1)
    for i in range(17): x = -2.75 + 5.5 * i / 16 + a.uniform(-.06, .06); y = .27 * (1 if i % 2 else -1) * a.uniform(.7, 1.1) * w(x) / 1.9; bola(.185, (x, y, zt(x) - (.62 + .36) * max(1 - abs(x / X) ** 2, 0) + .13), bj, (1.2, .95, .9), 18, (0, 0, a.uniform(0, 3)))
def _sendok_takar(w, l, g, b):
    """Sendok menghadap ke atas; cekungannya berpusat di titik nol (setengah lebar w, setengah panjang l), gagangnya sepanjang g ke arah +y. Mengembalikan tinggi permukaan f(q), q = 0 di tengah dan 1 di bibir."""
    f = lambda q: .62 * w * q ** 2.6 - .62 * w
    lembar(lambda i, j: (w * j * cos(2 * pi * i), l * j * sin(2 * pi * i) * (1 + .06 * sin(2 * pi * i)), f(j)), 72, 18, b, tebal=.09); bubut([(1.0, 0), (1.045, .03), (1.0, .06), (.965, .03), (1.0, 0)], b, (0, 0, -.03), seg=96).scale = (w, l, 1)
    lembar(lambda i, j: ((i - .5) * 2 * (.30 + .16 * _lembut((j - .45) / .55) + .12 * (1 - _lembut(j / .16))) * (1 if j < .93 else max(1 - ((j - .93) / .07) ** 2, 0) ** .5), l * .97 + g * j, .30 * sin(pi * min(1, j * 1.15)) + .06 * (1 - ((i - .5) * 2) ** 2)), 12, 40, b, tebal=.12); return f
def _isi_minyak():
    b = _besi('#c5ccd8', .20)
    with Kumpul() as k: _sendok_takar(1.75, 2.25, 4.4, b); silinder(1, .04, (0, 0, -.20), mat('minyak goreng', '#f0cf10', .04, lapis=1, pijar=.20), .015, seg=72).scale = (1.55, 2.02, 1); pipa([(1.18 * cos(q), 1.60 * sin(q), -.14) for q in [2.0 + 1.25 * i / 10 for i in range(11)]], .11, mat('kilau minyak', '#fff3c2', .1, lapis=1, pijar=.7), ujung=lambda t: max(sin(pi * t), .05) ** .6); bola(.13, (-1.02, -.72, -.15), mat('kilau minyak', '#fff3c2', .1, lapis=1, pijar=.7), (1, 1, .3), 16)
    induk(k.isi, (-1.75, -2.0, 1.1), (0, 0, -.68), .98)
def _isi_gula():
    b = _besi('#c5ccd8', .20); a = _acak(9)
    with Kumpul() as k:
        _sendok_takar(1.95, 2.5, 4.0, b); g = mat('gula pasir putih', '#ffffff', .7, sss=.25, pijar=.36, benjol=.8, frek=12, jarak=.08); f = lambda q: 1.25 * max(1 - q ** 1.7, 0); bubut([(1.0 * q, f(q) - .10) for q in [1 - i / 20 for i in range(21)]], g, seg=72, sudut=0).scale = (1.72, 2.22, 1)
        T = []
        for _ in range(900): q, s = a.uniform(0, 1) ** .5, a.uniform(0, 6.28); T.append((1.70 * q * cos(s), 2.20 * q * sin(s), f(q) - .06, a.uniform(.045, .075)))
        _butiran(T, mat('butir gula', '#ffffff', .25, lapis=.6, pijar=.12), kotak=True)
    induk(k.isi, (-1.65, -1.75, 1.2), (0, 0, -.68), .98)
MENU = (_isi_nasi, _isi_roti, _isi_singkong, _isi_telur, _isi_ikan, _isi_tempe, _isi_bayam, _isi_buncis, _isi_pisang, _isi_pepaya, _isi_minyak, _isi_gula)
def c8_menu():
    """Dua belas makanan sarapan tanpa piring, dilihat dari atas; masing-masing satu porsi. Sel 10 x 10 satuan, 6 x 2: nasi, roti, singkong, telur, ikan, tempe; bayam, buncis dan wortel, pisang, pepaya, minyak, gula."""
    c = 72; k = sin(rad(c))
    for i, f in enumerate(MENU):
        with Kumpul() as g: f()
        y = (5 if i < 6 else -5) / k; p = (-25 + 10 * (i % 6) + (.55 if i > 9 else 0), y + (.10 if i > 9 or i == 7 else -.35), 0); induk(g.isi, p, skala=.88 if i == 7 else .94); _bayang_lembut(g.isi, batas=(-29.95 + 10 * (i % 6), -20.05 + 10 * (i % 6), y - 4.95 / k, y + 4.95 / k))
    _siang_atas(); kamera_datar(60, c, (0, 0, 0)); return dict(tembus=True, terang=.16)
def c8_piring():
    """Piring putih kosong dari atas, 24 x 24 satuan: tepi luarnya berjari-jari 11,4, bagian datarnya 9,5."""
    p, b = mat('porselen piring', '#ffffff', .20, lapis=.8, pijar=.42), mat('bibir piring', '#dfe7f1', .20, lapis=.8, pijar=.10)
    with Kumpul() as g:
        bubut([(0, .30), (9.30, .30), (9.62, .36), (9.86, .62), (9.86, .1), (0, 0)], p, seg=200); bubut([(9.84, .60), (10.05, .92), (10.5, 1.24), (11.0, 1.40), (11.28, 1.44), (11.40, 1.34), (11.30, 1.20), (10.3, .80), (9.84, .30)], b, seg=200)
        r = mat('garis piring', '#3f78c4', .25, lapis=.7); bubut([(11.02, 1.41), (11.26, 1.452), (11.26, 1.475), (11.02, 1.43), (11.02, 1.41)], r, seg=200); bubut([(9.44, .30), (9.60, .37), (9.72, .50), (9.66, .56), (9.52, .42), (9.40, .33), (9.44, .30)], mat('lengkung piring', '#c3cddb', .3, lapis=.6), seg=200)
    _bayang_lembut(g.isi, (.22, -.26), .50, .62); langit([(-1, '#c4c9d6'), (0, '#eef1f8'), (1, '#ffffff')], .55); matahari((.62, -.68, -.80), 3.0, '#fff4e4', 6); kamera_datar(24, 90, (0, 0, 0)); return dict(tembus=True, terang=.30)
def c8_tabung():
    """Tabung reaksi kosong, 8 x 24 satuan: rongganya x 2,2 sampai 5,8 dan y 1,8 sampai 22,2; dasarnya setengah bola berjari-jari 1,8."""
    z0, R, t = -8.4, 2.1, .30; tanpa_bayang(_selubung([(.02, z0 - R)] + [(R * sin(a), z0 - R * cos(a)) for a in [pi / 2 * i / 16 for i in range(1, 17)]] + [(R, 9.75), (R + .10, 9.95), (R + .32, 10.12), (R + .34, 10.26), (R + .22, 10.36)], t, _kc(), seg=128)); _lab(); kamera_datar(24, 4, (0, 0, 0)); return dict(tembus=True)
def _mangkuk_polos(w, r=3.75, h=2.9):
    """Mangkuk berwarna yang bagian dalamnya putih."""
    luar = _lengkung([(.42 * r, 0), (.44 * r, .09 * h), (.41 * r, .15 * h), (.62 * r, .27 * h), (.85 * r, .54 * h), (.96 * r, .81 * h), (r, h)], 8); m = mat('mangkuk' + w, w, .22, lapis=.8); bubut([(0, .04 * h), (.37 * r, .04 * h), (.40 * r, 0)] + luar + [(.985 * r, h * 1.03), (.965 * r, h * 1.02), (.95 * r, .98 * h)], m, seg=128)
    bubut([(.955 * r, .985 * h), (.91 * r, .80 * h), (.79 * r, .56 * h), (.56 * r, .32 * h), (.2 * r, .23 * h), (0, .22 * h)], _keramik('#fbfaf5'), seg=128)
def _uji_nasi():
    _mangkuk_polos('#e8663d'); m, d = _nasi_bahan(.10)
    with Kumpul() as g: _kubah(3.42, 2.35, m, 1700, 8, .62, .125, d, False)
    induk(g.isi, (0, 0, 2.2))
def _uji_telur():
    for x, y, z, q, e in ((-1.55, 1.25, 1.95, -.22, .72), (1.45, -1.35, 1.72, .20, .62)): o = _telur_belah(1.66); o.location = (x, y, z); o.rotation_euler = (e, 0, q)
def _uji_pisang(m, tangkai):
    A = [(-3.75, 1.35, 0), (-2.75, .10, 0), (-1.2, -.80, 0), (.6, -.92, 0), (2.2, -.10, 0), (3.15, 1.10, 0), (3.55, 2.10, 0)]; B = [(-3.05, 2.55, -.85), (-2.2, 1.35, -1.0), (-.85, .55, -1.0), (.8, .38, -.9), (2.2, .82, -.6), (3.05, 1.55, -.3), (3.50, 2.25, -.10)]
    induk(_pisang_buah(m, B, .84, tangkai=tangkai) + _pisang_buah(m, A, .92, tangkai=tangkai), (0, .2, 2.0), (rad(56), 0, 0))
def _uji_susu():
    silinder(2.75, .30, (0, 0, 0), mat('tatakan', '#2f9d8c', .5, lapis=.4), .12, seg=96); silinder(2.35, .06, (0, 0, .27), mat('tatakan muda', '#4db8a6', .5, lapis=.4), .02, seg=96)
    p = [(0, 0), (1.55, 0), (1.66, .10), (2.12, 6.3), (2.17, 6.42), (2.10, 6.50), (2.01, 6.42), (1.545, .42), (1.42, .30), (0, .30)]; tanpa_bayang(bubut(p, _kc(), (0, 0, .36), seg=128)); bubut([(0, .32), (1.40, .32), (1.53, .44), (1.905, 5.35), (1.93, 5.42), (1.86, 5.38), (0, 5.36)], mat('susu gelas', '#fffcf4', .30, lapis=.4, sss=.2, pijar=.32), (0, 0, .36), seg=128)
def _keripik(r, b, m, t):
    """Sekeping keripik singkong: cakram tipis melengkung yang tepinya kecokelatan."""
    a = _acak(b); f1, f2, k = a.uniform(0, 6.28), a.uniform(0, 6.28), a.uniform(.16, .30); R = lambda s: r * (1 + .05 * sin(3 * s + f1) + .03 * sin(5 * s + f2)); z = lambda q, s: r * (k * q * q * sin(2 * s + f1) + .07 * q ** 3 * sin(5 * s + f2) + .03 * sin(3 * q * cos(s) * 2 + f2))
    with Kumpul() as g:
        lembar(lambda i, j: (.90 * j * R(2 * pi * i) * cos(2 * pi * i), .90 * j * R(2 * pi * i) * sin(2 * pi * i), z(.90 * j, 2 * pi * i)), 56, 12, m, tebal=.09); lembar(lambda i, j: ((.88 + .12 * j) * R(2 * pi * i) * cos(2 * pi * i), (.88 + .12 * j) * R(2 * pi * i) * sin(2 * pi * i), z(.88 + .12 * j, 2 * pi * i) + .012 * (1 - j)), 56, 4, t, tebal=.10)
    return g.isi
def _uji_keripik():
    m, t = mat('keripik', '#f7d668', .50, lapis=.3, sss=.1, benjol=.7, frek=5, jarak=.06, ragam=.3, gelap='#eabc42', frek2=2.5, pijar=.05), mat('tepi keripik', '#c98429', .55, lapis=.3, benjol=.5, frek=8)
    for i, (x, y, z, r, e, f) in enumerate(((-2.35, .9, .62, 1.55, .35, -.35), (2.3, 1.1, .62, 1.5, .30, .40), (0, 1.9, .75, 1.6, .55, .05), (-1.35, -1.25, .55, 1.6, .12, -.20), (1.45, -1.35, .55, 1.55, .10, .25), (.05, .15, 1.05, 1.7, .30, .05), (-1.75, .25, 1.75, 1.5, .48, -.42), (1.65, .35, 1.85, 1.55, .52, .38), (.0, 1.05, 2.45, 1.6, .80, .02), (.15, -.45, 2.15, 1.45, .42, -.10))): induk(_keripik(r, i + 3, m, t), (x, y, z), (e, f, i * 1.1))
def c8_uji_bahan():
    """Delapan bahan yang diuji, 4 x 2 sel 9 x 9 satuan: bakso di mangkuk biru, bakso di mangkuk hijau, nasi, telur rebus; pisang hijau, pisang kuning, susu, keripik singkong. Dilihat dari depan atas (30 derajat)."""
    k = rad(30); b = _bakso(); hj = mat('kulit pisang hijau', '#6fae1f', .40, lapis=.4, ragam=.16, gelap='#4f8f14', frek=4, frek2=2.5, pijar=.04); kn = mat('kulit pisang kuning', '#f8d408', .40, lapis=.4, ragam=.06, gelap='#efb808', frek=4, frek2=2.5, pijar=.10)
    F = ((lambda: _mangkuk_kuah(0, 0, '#2f62d9', 3, b), 1.92, -1.55), (lambda: _mangkuk_kuah(0, 0, '#2fa05a', 8, b), 1.92, -1.55), (_uji_nasi, .98, -1.90), (_uji_telur, 1.0, -1.35), (lambda: _uji_pisang(hj, '#7fae3a'), .98, -1.85), (lambda: _uji_pisang(kn, '#a9893f'), .98, -1.85), (_uji_susu, .95, -2.55), (_uji_keripik, .98, -.95))
    for i, (f, u, dz) in enumerate(F):
        with Kumpul() as g: f()
        v = 4.5 if i < 4 else -4.5; p = (-13.5 + 9 * (i % 4), (v + dz) / sin(k), 0); induk(g.isi, p, skala=u); _bayang_lembut(g.isi, (.30, .22), .34, 1.0, batas=(p[0] - 4.45, p[0] + 4.45, (v - 4.45) / sin(k), (v + 4.45) / sin(k)))
    for q in bpy.data.materials:
        if q.name.startswith('keramik#f8f5ee'): q.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = warna('#d5dfec')
    b.location = (0, 0, -90); b.hide_render = True; langit([(-1, '#c4c9d6'), (0, '#eef1f8'), (1, '#ffffff')], .55); matahari((.42, .55, -.85), 2.5, '#fff4e4', 9); _kaca_tembus(); kamera_datar(36, 30, (0, 0, 0)); return dict(tembus=True, terang=.16)
def c8_pasien():
    """Lima orang dengan keluhan di perutnya, dari pinggang ke atas, untuk alat `gejala`. Lima sel 3,3 x 3,3 satuan (100 x 100 di SVG): anak laki-laki memegang dada, anak perempuan memegang segelas susu, anak berkerudung memegang perut bawah (ketiganya sama dengan di c8s_uks), remaja dengan kain kompres di dahi memegang perut kanan bawahnya, dan lelaki dewasa memegang ulu hati."""
    w = dict(kerah='#ffffff', kancing=True, sabuk='#22242c', celana='#27408a', raut='meringis'); X = [-6.6 + 3.3 * i for i in range(5)]; z = 0
    _boneka((X[0], 0, z), .10, 1, tangan=(((-.10, -.52, 1.14), (1, -.02, .30), (0, 1, .05), .10), ((.62, -.40, .10), (-.1, -.6, -1), (-1, .1, 0), .25)), kepala=(-.06, .10, -.06), **w)
    def susu(): _gelas((.34, -.78, .30), .20, .60, .42, mat('susu', '#fdfaf2', .3, sss=.3))
    _boneka((X[1], 0, z), .0, 1, rok=True, leher=(0, -.10, 1.74), tangan=(((-.12, -.56, .62), (1, -.05, -.05), (0, 1, 0), .12), ((.60, -.80, .55), (-.42, -1, .02), (-1, .34, 0), .50)), kepala=(.0, .14, .07), gaya='bob', isi=susu, **w)
    _boneka((X[2], 0, z), -.10, 1, rok=True, lengan='panjang', leher=(0, -.16, 1.74), tangan=(((-.17, -.62, .42), (1, -.10, -.12), (0, 1, .1), .12), ((.15, -.68, .34), (-1, -.10, -.12), (0, 1, .1), .12)), kepala=(.08, .14, .05), gaya='jilbab', **{**w, 'kerah': None, 'kancing': False})
    def kompres(): c = V((-.07, -.19, 2.46)); e = lambda v: .40 + .42 * v; R = lambda v: .755 + .10 * v; lembar(lambda u, v: (c.x + R(v) * cos(e(v)) * sin(1.36 * (u - .5)), c.y - R(v) * cos(e(v)) * cos(1.36 * (u - .5)), c.z + R(v) * sin(e(v))), 20, 10, mat('kain kompres', '#6fbdf2', .8, benjol=.25, frek=16), tebal=.055)
    _boneka((X[3], 0, z), .06, 1, baju='#f08a2e', celana='#33415c', leher=(-.06, -.12, 1.74), tangan=(((-.30, -.50, .34), (.75, -.05, -.65), (.1, 1, .1), .15), ((.62, -.42, .16), (-.1, -.6, -1), (-1, .1, 0), .25)), kepala=(-.04, .12, -.08), raut='meringis', isi=lambda: (kompres(), _kerah_kaus('#c9661a')))
    _boneka((X[4], 0, z), -.06, 1, baju='#4f8f7a', celana='#3a3f4e', lebar=1.06, leher=(0, -.12, 1.76), tangan=(((-.62, -.40, .10), (.1, -.6, -1), (1, .1, 0), .25), ((.10, -.55, .92), (-1, -.05, .16), (0, 1, .1), .15)), kepala=(.05, .12, .06), raut='meringis', kumis='#2a1d18', isi=lambda: _kerah_kaus('#3d7362'))
    _terang(2.0); matahari((.42, 1, -.62), 2.0, '#fff4e6', 9); kamera_datar(16.5, 3, (0, 0, 1.68)); return dict(tembus=True, terang=.10)
def c8_uji_meja():
    """Meja uji makanan, 36 x 20 satuan. Tiga tabung kosong berpusat di x 11,0; 17,5; 24,0 (rongga selebar 2,8; terbuka y 8,4 sampai 14,9 di bawah papan rak; mulutnya y 6,5). Yang tengah berdiri di gelas penangas (rongga x 15,2-19,8, y 10,8-15,8) di atas pemanas; lampu penandanya (17,5; 16,9). Piring kecil berpusat di (4,5; 16,3) selebar 6,9. Kertas buram x 27,5-34,5 dan y 8,5-16, bola lampu di belakangnya (31; 7,3). Sisi depan meja y 17,8-20 kosong untuk nama."""
    zc = 7.035; k1, k2 = kayu('meja uji', '#e8c594', '#d3a873', .35, 'X', .45, .3), kayu('rak uji', '#b8763f', '#8a5228', .9, 'X', .45, .35); kubus((35.7, 12, 2.6), (0, 0, -1.3), k1, .28)
    # rak: dua tiang berkaki dan papan berlubang
    k3 = kayu('tiang rak', '#b8763f', '#8a5228', .9, 'Z', .45, .35); X = (-7, -.5, 6)
    for x in (-9.35, 8.35): kubus((.8, .8, 10.0), (x, .4, 5.0), k3, .12); kubus((1.0, 5.0, .55), (x, .2, .27), k2, .14)
    kubus((18.5, .55, .75), (-.5, -1.95, 9.15), k2, .12); kubus((18.5, .55, .75), (-.5, 2.35, 9.15), k2, .12); [kubus((.8, 4.3, .75), (x, .2, 9.15), k2, .10) for x in (-9.35, 8.35)]
    kc = _kc(); R, t = 1.6, .20
    for x in X: tanpa_bayang(_selubung([(.02, 1.9)] + [(R * sin(a), 1.9 + R - R * cos(a)) for a in [pi / 2 * i / 16 for i in range(1, 17)]] + [(R, 10.0), (R + .08, 10.2), (R + .28, 10.36), (R + .30, 10.48), (R + .20, 10.56)], t, kc, (x, .2, 0), seg=112))
    # pemanas listrik dan gelas penangas untuk tabung tengah
    silinder(2.95, .85, (-.5, .2, 0), mat('badan pemanas', '#3d4a63', .42, lapis=.5), .16, seg=96); silinder(2.55, .10, (-.5, .2, .84), mat('muka pemanas', '#20283a', .35, lapis=.4), .03, seg=96); silinder(.26, .12, (-.5, -2.72, .42), mat('lampu pemanas', '#c9d2e2', .3, lapis=.6), .04, (pi / 2, 0, 0), 32)
    tanpa_bayang(wadah(2.38, 5.4, .14, kc, (-.5, .2, .96), dasar=.20, bulat=.45, bibir=.20))
    # piring kecil, kertas buram di penjepit kayu, dan lampu di belakangnya
    _piring(-13.5, -.3, .02, 3.45, '#fbfcfe', .13); bubut([(3.36, 0), (3.50, .04), (3.50, .09), (3.36, .06), (3.36, 0)], mat('bibir piring kecil', '#3f78c4', .25, lapis=.7), (-13.5, -.3, .02 + .155 * 3.45), seg=96)
    kubus((7.6, 2.3, .6), (13.0, -.2, .30), k2, .15); kr = mat('kertas buram', '#dcbc88', .92, benjol=.35, frek=22, jarak=.02, ragam=.25, gelap='#cfa970', frek2=9, pijar=.10); kubus((7.0, .06, 7.75), (13.0, -.2, 4.62), kr, .02)
    for x in (10.3, 15.7): kubus((.95, .55, .95), (x, -.25, .95), mat('penjepit kertas', '#2f62d9', .4, lapis=.5), .12)
    antara((13.0, 2.4, 0), (13.0, 2.4, 7.0), .20, _besi('#b7bdc8')); silinder(1.5, .3, (13.0, 2.4, 0), mat('kaki lampu', '#3d4a63', .45, lapis=.4), .1); silinder(.62, .9, (13.0, 2.4, 6.9), _besi('#c9ced8'), .1); bubut([(.45, 0)] + _lengkung([(.50, .2), (.66, .62), (1.10, 1.22), (1.34, 1.90), (1.17, 2.58), (.66, 3.03), (0, 3.18)], 8), mat('bola lampu', '#ffdf8a', .2, lapis=.8, pijar=2.4), (13.0, 2.4, 7.55), seg=64, sudut=0); titik((13.0, 1.2, 8.4), 260, '#ffd489', .9)
    _lab(2.0); kamera_datar(36, 8, (0, 0, zc)); return dict(tembus=True, terang=.10)
