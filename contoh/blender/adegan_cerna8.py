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
    """Tangan dengan empat jari dan jempol. p: tengah telapak; jari: arah jarinya; hadap: arah telapak menghadap; sisi: -1 tangan kanan, 1 tangan kiri pemiliknya; genggam: 0 lurus, 1 mengepal."""
    B = [kubus((.28, .13, .25), (0, 0, 0), m, .06), bola(.12, (0, 0, -.13), m, (1, .7, 1), 20)]; K = []
    for i, l in enumerate((.17, .19, .18, .14)):
        x = sisi * (.102 - .068 * i); e = sisi * renggang * (1.5 - i); a = V((x, 0, .09)); t1 = genggam * 1.25; t2 = t1 + genggam * 1.6; d1 = V((e, sin(t1), cos(t1))).normalized(); d2 = V((e, sin(t2), cos(t2))).normalized(); b = a + d1 * l * .62; c = b + d2 * l * .55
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
def _kepala(kulit, rambut='#2a1d18', gaya='pendek', raut='senyum', kerudung='#f4f4f0', janggut=None, mata='buka', lirik=(0, 0), kunyah=0, kumis=None):
    """Kepala boneka menghadap -y, pusatnya di titik nol, jari-jarinya kira-kira 0,6. raut: senyum, tenang, meringis, terbuka. mata: buka atau pejam."""
    k = _kulit_wajah(kulit); g = mat('mata', '#1c1512', .15, lapis=.8); al = mat('alis', campur(rambut, '#000000', .15), .8); bibir = mat('bibir', campur(kulit, '#8a2f28', .62), .6)
    if kunyah: lebur([bola(.60, (0, 0, 0), None, (1, .95, 1.05), 64), bola(.27, (kunyah * .305, -.285, -.20), None, (1, .95, .92), 40)], k, .03, 14, 'kepala')
    else: bola(.60, (0, 0, 0), k, (1, .95, 1.05), 64)
    bola(.095, (0, -.585, -.09), k, (.95, .9, .85), 24)
    if gaya != 'jilbab': [bola(.13, (s * .585, .03, -.05), k, (.45, .9, 1.15), 24) for s in (-1, 1)]
    muka = lambda x, z, d=0: (x, -(max(.0, 1 - (x / .60) ** 2 - (z / .63) ** 2)) ** .5 * .57 - d, z)
    for s in (-1, 1):
        x, z = s * .205 + lirik[0], .035 + lirik[1]
        if mata == 'pejam': pipa([muka(x + a, z - .012 - .035 * (1 - (a / .085) ** 2), .008) for a in (-.085, -.045, 0, .045, .085)], .016, g)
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
    elif gaya == 'jilbab': _jilbab(kerudung)
    if janggut: _janggut(janggut)
    if kumis: m = mat('kumis', kumis, .75, benjol=.6, frek=9); lebur([pipa([muka(q * a, -.205 - .03 * a * a / .04, .012) for a in (.01, .08, .15, .21)], .042, m, ujung=lambda t: 1.1 - .75 * t) for q in (-1, 1)], m, .014, 3, 'kumis')
def _jilbab(w):
    """Kerudung sekolah: membingkai wajah, lalu menutup leher, bahu, dan dada bagian atas."""
    m = mat('kerudung', w, .85, benjol=.12, frek=5, jarak=.04); o = lebur([bola(.70, (0, .165, .035), None, (1, 1, 1.03), 48), bubut([(0, -.2), (.55, -.25), (.52, -.55), (.60, -.85), (.78, -1.12), (.86, -1.36), (.80, -1.42), (0, -1.38)], None, (0, .10, 0), seg=64)], m, .04, 10, 'kerudung'); o.scale = (1, .95, 1)
    a = bola(.52, (0, -.50, -.02), None, (.94, 1, 1.05), 40); lubangi(o, [a], m)
def _janggut(w):
    m = mat('janggut', w, .75, benjol=.7, frek=9, jarak=.05); lebur([*[bola(b, (x, y, z), None, seg=18) for x, y, z, b in ((-.46, -.25, -.22, .13), (.46, -.25, -.22, .13), (-.36, -.36, -.40, .17), (.36, -.36, -.40, .17), (-.17, -.44, -.52, .19), (.17, -.44, -.52, .19), (0, -.46, -.62, .2), (0, -.42, -.78, .15))], *[bola(.075, (s * .1, -.565, -.205), None, (1.5, .7, .6), 18, (0, s * .3, 0)) for s in (-1, 1)]], m, .03, 4, 'janggut')

def _boneka(pos=(0, 0, 0), putar=0, s=1, leher=(0, 0, 1.75), tangan=None, kaki=None, kepala=(0, 0, 0), baju='#f3f3ee', celana='#26386f', kulit='#c98d62', lengan='pendek', kerah=None, pendek=False, rok=False, sepatu='#2b2b33', kaus='#f3f3ee', sabuk=None, rompi=None, kancing=False, jas=None, sarung=None, besar=1, rebah=False, puntir=0, isi=None, kutub=None, lebar=1, **wajah):
    """Tokoh mainan setinggi kira-kira 5,6 satuan (s = 1) yang menghadap kamera (-y); pinggulnya di titik nol, tangan kanannya di x negatif.
    leher: pangkal leher. tangan: dua (tengah telapak, arah jari, arah telapak menghadap, genggam), kanan lalu kiri. kaki: dua letak mata kaki.
    kepala: (toleh, tunduk, miring) dalam radian. isi: fungsi yang membuat benda pegangan di sumbu tokoh yang sama."""
    tangan = tangan or (((-.66, -.12, .12), (.05, -.12, -1), (1, 0, 0), .3), ((.66, -.12, .12), (-.05, -.12, -1), (-1, 0, 0), .3)); kaki = kaki or ((-.21, 0, -2.08), (.21, 0, -2.08)); kutub = kutub or ((-.7, .75, -.45), (.7, .75, -.45))
    b, c, k, sp = mat('baju', baju, .8, benjol=.16, frek=16), mat('celana', celana, .85, benjol=.16, frek=16), mat('kulit', kulit, .55, sss=.15), mat('sepatu', sepatu, .45, lapis=.3); L = V(leher); u = L.normalized(); R = Matrix.Rotation(puntir, 3, 'Z')
    with Kumpul() as g:
        o = bubut([(0, -.12), (.34, -.10), (.425, .02), (.435, .30), (.425, .65), (.455, 1.05), (.47, 1.32), (.43, 1.52), (.31, 1.67), (.19, 1.75), (0, 1.76)], mat('rompi', rompi, .9, benjol=.25, frek=22) if rompi else b, seg=64, sudut=0); o.scale = (1.06 * lebar, .86 * lebar, L.length / 1.75); o.rotation_euler = _arah(u, R @ V((0, 1, 0)))
        if kancing: _kancing((1.06 * lebar, .86 * lebar, L.length / 1.75), _arah(u, R @ V((0, 1, 0))), kerah or baju)
        if jas: _jas(jas, lebar)
        kapsul((-.17, 0, -.03), (.17, 0, -.03), .36 if jas else .395, c); kep = L + (u * .67 if rebah else (u * .4 + V((0, 0, .6))).normalized() * .72) + V((0, -.05, 0)); antara(tuple(L - u * .12), tuple(kep), .175, k)
        if sabuk: o = bubut([(.40, 0), (.462, 0), (.462, .11), (.40, .11), (.40, 0)], mat('sabuk', sabuk, .5), (0, 0, -.01), seg=64); o.scale = (1.06 * lebar, .88 * lebar, 1); kubus((.15, .04, .13), (0, -.41 * lebar, .045), _besi('#d8c27a', .3), .015)
        if kerah: _kerah(L, u, mat('kerah', kerah, .8), R)
        with Kumpul() as h: _kepala(kulit, **wajah)
        induk(h.isi, tuple(kep), (kepala[1], kepala[2], kepala[0]), besar)
        for i, q in enumerate((-1, 1)):
            p, f, hd, gg = (*tangan[i], .35)[:4]; f = V(f).normalized(); bahu = L * .855 + R @ V((q * .47 * lebar, 0, 0)); gel = V(p) - f * .17; siku = _tekuk(bahu, gel, .80, .76, kutub[i])
            if lengan == 'panjang': kapsul(tuple(bahu), tuple(siku), .215, b, .19); antara(tuple(siku), tuple(gel - (gel - siku).normalized() * .05), .19, b, .155); antara(tuple(siku), tuple(gel), .12, k)
            else: t = bahu.lerp(siku, .62); kapsul(tuple(bahu), tuple(siku), .15, k, .147); bola(.225, tuple(bahu), b, seg=28); antara(tuple(bahu), tuple(t), .222, b, .235, tumpul=.03); kapsul(tuple(siku), tuple(gel), .142, k, .112)
            _telapak(p, f, hd, mat('sarung tangan', sarung, .4, lapis=.4) if sarung else k, q, gg)
            a = V(kaki[i]); pangkal = V((q * .20, 0, -.04)); lt = _tekuk(pangkal, a, 1.035, 1.02, (q * .12, -1, .35)); hadap = V((q * .10, -1, 0)).normalized()
            if rok: pass
            elif pendek: kapsul(tuple(pangkal), tuple(lt), .205, k, .172); antara(tuple(pangkal), tuple(pangkal.lerp(lt, .78)), .285, c, .29, tumpul=.03); kapsul(tuple(lt), tuple(a), .165, k, .125)
            else: kapsul(tuple(pangkal), tuple(lt), .23 if jas else .29, c, .22 if jas else .245); antara(tuple(lt), tuple(lt.lerp(a, .93)), .245, c, .215, tumpul=.03)
            antara(tuple(lt.lerp(a, .62 if pendek else .8)), tuple(a), .152, mat('kaus kaki', kaus, .9), .135)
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
    def f(i, j): a = 2 * pi * i; q = j ** .8; return .46 * q * cos(a) * (1 - .10 * sin(a)), .68 * q * sin(a), .20 * q ** 2.4
    with Kumpul() as g: lembar(f, 48, 12, b, tebal=.035); pipa([(0, .60, .19), (0, .86, .25), (0, 1.3, .30), (0, 2.1, .24), (0, 2.9, .10)], .07, b, ujung=lambda t: .75 + 1.0 * t ** 2)
    return induk(g.isi, pos, (0, 0, rot), u)
def _bakso():
    """Satu butir bakso; dipakai dua kali supaya keduanya persis sama."""
    m = mat('bakso', '#b3a18d', .46, lapis=.45, sss=.15, benjol=.6, frek=13, jarak=.03, ragam=.2, gelap='#a08f7b', frek2=9); return bola(.82, (0, 0, 0), m, (1, 1, .97), 96, goyang=.04, frek=3.5)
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
    lebur([pipa([(-.2, 1.10, z0 + .74), (.7, 1.16, z0 + .80), (1.6, 1.06, z0 + .76), (2.28, .55, z0 + .62), (2.36, -.25, z0 + .52), (2.12, -.85, z0 + .42)], .25, mat('x', '#ffffff'), ujung=lambda t: .45 + .6 * sin(pi * t) ** .7)], mat('lemak', '#ecc9a4', .42, lapis=.35, sss=.3, benjol=.35, frek=7, ragam=.35, gelap='#dca588', frek2=4), .05, 4, 'lemak')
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
    with Kumpul() as g: o = lempeng([(-.1, -.28), (1.5, -.30), (2.1, -.12), (2.42, .22), (-.1, .24)], .05, _besi('#dfe4ec', .14), tumpul=.012); kubus((1.55, .40, .20), (-.85, -.01, .02), kayu('gagang pisau', '#7a4a2c', '#4d2c18', 1.2, 'X', .4, .4), .09); [silinder(.05, .012, (x, -.01, .12), _besi('#dfe4ec', .2), .004, seg=20) for x in (-1.3, -.85, -.4)]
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
    bubut([(0, 0), (.17, 0), (.19, .04), (.33, .20), (.38, .36), (.355, .36), (.30, .20), (.15, .07), (0, .06)], _keramik('#e8f0f6'), (-3.86, -.10, 1.05), seg=48); _sendok_makan((-3.84, -.02, 1.22), -.9, .19)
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
    _boneka((3.45, -.2, 2.33), -.22, 1, pendek=True, celana='#3b4a6b', baju='#38a169', sepatu='#f2f2ee', tangan=(((-.38, -.14, 2.86), (.62, .25, .45), (.55, .45, -.75), .35), ((.60, -.10, .16), (-.55, -.35, -.75), (-1, .2, .3), .3)), kutub=((-1, .1, .1), (1, .5, .0)), kepala=(-.42, -.10, .08), raut='terbuka', isi=lambda: _kerah_kaus('#f4f4ee'))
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
    w = 4.2; _jendela(-4.7, w, 5.15, 2.5, 2.3, tirai='#ffffff'); kubus((1.65, .05, 2.05), (5.1, w - .04, 5.0), mat('bingkai poster', '#ffffff', .6), .02); kubus((1.5, .03, 1.9), (5.1, w - .07, 5.0), mat('poster biru', '#cfe8f7', .8), .005); o = bubut(_lengkung([(0, -.52), (.26, -.46), (.43, -.26), (.44, -.02), (.32, .26), (.14, .52), (0, .74)], 8), mat('tetes', '#d5202b', .35, lapis=.5), (5.1, w - .10, 4.95), seg=48); o.scale = (1, .10, 1); [bola(.17, (5.1 + q * .11, w - .16, 4.93), mat('hati putih', '#fff4f2', .6), (.82, .12, 1.12), 24, (0, q * .62, 0)) for q in (-1, 1)]
    kubus((1.9, 1.0, .10), (-5.6, 2.2, 1.75), kayu('meja kudapan', '#d19a5e', '#9f6a38', .7, 'X', .45, .3), .04); [antara((-5.6 + x, 2.2 + y, 0), (-5.6 + x, 2.2 + y, 1.72), .06, kayu('kaki kudapan', '#c08a50', '#8f5f32', .7, 'Z')) for x in (-.8, .8) for y in (-.38, .38)]; from adegan_campuran8 import _piring; _piring(-5.95, 2.05, 1.80, .42); [silinder(.17, .07, (-5.95 + a, 2.05 + b, 1.88 + c), mat('biskuit', '#d9a04e', .85, benjol=.4, frek=18), .02, seg=24) for a, b, c in ((-.12, 0, 0), (.13, .05, .02), (0, -.13, .06))]; _gelas((-5.15, 2.05, 1.80), .17, .52, .40, mat('sari buah', '#f28a1e', .1, lapis=1, alfa=.85))
    kubus((60, .3, 26), (0, w + .15, 9), mat('dinding donor', '#a9cfe8', .95), 0); kubus((60, 40, .2), (0, 0, -.1), mat('lantai donor', '#e8e2d6', .3, lapis=.4), 0); langit([(-1, '#c9b8a5'), (0, '#fff6ea'), (1, '#e6f0ff')], .66); lampu((-6, -9, 9), 1150, 4, '#fff0d8', (0, 0, 2.5)); lampu((8, -6, 7), 420, 5, '#dbe8ff', (0, 1, 2)); kamera((.05, -14.0, 5.0), (.05, 0, 2.60), 42); return dict(terang=.12)
def _kantong_darah(pos, d, u=1):
    """Kantong darah rebah: bantal bening berisi darah merah gelap, etiket kosong, dan dua ujung selang."""
    b = mat('plastik kantong', '#f3f6f8', .15, lapis=1, alfa=.55)
    with Kumpul() as g:
        def f(i, j, k=1): x, y = i * 2 - 1, j * 2 - 1; q = max(abs(x), abs(y)) / max((x ** 4 + y ** 4) ** .25, 1e-6); x, y = x * q, y * q; return .56 * x, .40 * y, k * .17 * max(0, 1 - x ** 4) ** .5 * max(0, 1 - y ** 4) ** .5
        lembar(lambda i, j: f(i, j), 40, 30, d); kubus((1.36, .92, .035), (0, 0, 0), b, .016); kubus((.50, .34, .02), (.08, -.02, .172), mat('etiket kantong', '#fbfbf7', .7), .006); [antara((-.62, y, .02), (-.84, y, .03), .045, d if y == 0 else b) for y in (-.2, 0, .2)]
    return induk(g.isi, pos, (.0, 0, .0), u)
