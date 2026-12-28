"""IPA Kelas 10 bab 2, Virus dan Peranannya. Gambar untuk alat: 1 satuan Blender = 10 satuan SVG. Warna virus hanya ilustrasi."""
import kit
from kit import *
from adegan_gerak import _selesai, ban
from adegan_kuadrat import _siang, _padang, _meja_studio
from adegan_ipa10_ukur import tulis, baja, _lab, _air, _labu

# ---------- bentuk virus ----------
def _muka20(r, m, pos=(0, 0, 0), panjang=1, tumpul=.05):
    """Kepala dua puluh sisi, tepinya ditumpulkan."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(0, 3, 'X')); bmesh.ops.scale(bm, vec=(1, 1, panjang), verts=bm.verts); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=tumpul * r, segments=3, profile=.6, affect='EDGES'); return dari_bm('kepala', bm, m, pos, (0, 0, 0), True, 30)
def _fag(pos=(0, 0, 0), rot=(0, 0, 0), s=1, kepala='#4a7fe0', ekor='#8aa0c8', kaki='#5a6b92', serabut=True, isi=False):
    """Bakteriofag; ujung ekornya di titik (0, 0, 0), tingginya kira-kira 4,3 satuan."""
    k, e, q = mat('kepala' + kepala, kepala, .35, lapis=.4, sss=.15), mat('ekor' + ekor, ekor, .4, lapis=.3), mat('serabut' + kaki, kaki, .45, lapis=.2)
    with Kumpul() as g:
        _muka20(.95, k, (0, 0, 3.3), 1.28); silinder(.42, .12, (0, 0, 2.05), e, .03); silinder(.17, 1.9, (0, 0, .2), e, .02)
        for i in range(11): silinder(.27, .125, (0, 0, .38 + i * .15), e, .05)
        silinder(.46, .16, (0, 0, .14), e, .05, seg=6)
        for i in range(6):
            a = 2 * pi * i / 6 + .26; c, d = cos(a), sin(a); antara((.4 * c, .4 * d, .16), (.46 * c, .46 * d, -.06), .035, q)
            if serabut: pipa([(.36 * c, .36 * d, .24), (.9 * c, .9 * d, .92), (1.32 * c, 1.32 * d, 1.3)], .05, q, jenis='POLY'); pipa([(1.32 * c, 1.32 * d, 1.3), (1.62 * c, 1.62 * d, .6), (1.86 * c, 1.86 * d, -.08)], .05, q, jenis='POLY'); bola(.075, (1.32 * c, 1.32 * d, 1.3), q, seg=16)
    return induk(g.isi, pos, rot, s)
def _batang(pos, rot, s=1, n=430, w='#37a06b', panjang=7.0):
    """Virus berbentuk heliks: butir protein tersusun seperti pegas."""
    m = [mat(f'butir{i}' + w, campur(w, '#ffffff', t), .45, lapis=.3) for i, t in enumerate((0, .16))]
    with Kumpul() as g:
        for i in range(n): a = 2 * pi * i / 16.34; z = panjang * i / n - panjang / 2; bola(.2, (.56 * cos(a), .56 * sin(a), z), m[int(i / 16.34) % 2], (1.45, .92, 1), 14, rot=(0, 0, a))
    return induk(g.isi, pos, rot, s)
def _adeno(pos, s=1, w='#e07a2f'):
    m, q = mat('adeno' + w, w, .42, lapis=.3), mat('serat', '#a34f16', .4, lapis=.3); g_ = (1 + 5 ** .5) / 2; P = [Vector(p).normalized() * 1.5 for a in (-1, 1) for b in (-g_, g_) for p in ((0, a, b), (a, b, 0), (b, 0, a))]
    with Kumpul() as g:
        _muka20(1.36, mat('inti adeno', campur(w, '#000000', .3), .6)); ada = set()
        for i in range(12):
            for j in range(12):
                for k in range(12):
                    if not (i < j < k) or max((P[i] - P[j]).length, (P[j] - P[k]).length, (P[i] - P[k]).length) > 1.7: continue
                    n = 5
                    for a in range(n + 1):
                        for b in range(n + 1 - a):
                            p = (P[i] * a + P[j] * b + P[k] * (n - a - b)) / n; t = tuple(round(x, 2) for x in p)
                            if t in ada: continue
                            ada.add(t); bola(.165, p * (1.02 if max(a, b, n - a - b) < n else 1.0), m, seg=14)
        for p in P: u = p.normalized(); antara(u * 1.45, u * 2.05, .035, q); bola(.1, u * 2.08, q, seg=14)
    return induk(g.isi, pos, (.35, .1, .3), s)
def _amplop(pos, s=1, w='#d9493a', duri=150):
    m, a, b = mat('amplop' + w, campur(w, '#ffffff', .35), .5, sss=.2, benjol=.3, frek=10), mat('duri a', '#c8372d', .4, lapis=.3), mat('duri b', '#f0a02e', .4, lapis=.3)
    with Kumpul() as g:
        bola(1.42, (0, 0, 0), m, seg=64, goyang=.03, frek=2)
        for i in range(duri):
            z = 1 - 2 * (i + .5) / duri; r = (1 - z * z) ** .5; t = i * 2.39996; u = Vector((r * cos(t), r * sin(t), z)); c = b if i % 6 == 0 else a; antara(u * 1.38, u * 1.68, .035, c, .05, seg=10); bola(.085 if c is a else .1, u * 1.7, c, (1, 1, .8), 12)
    return induk(g.isi, pos, (0, 0, 0), s)
def _studio(w='#dfe8f2', f='#b9cbe0'): layar(w, 40, 9, 24, 5, 0, mat('layar studio', w, .75)); langit([(-1, f), (0, '#eef4fb'), (1, '#ffffff')], .7); lampu((-6, -6, 9), 900, 4, '#fff2de', (0, 0, 1)); lampu((7, -4, 5), 330, 5, '#d5e4ff', (0, 0, 1)); lampu((0, 7, 8), 420, 4, '#ffffff', (0, 0, 1.5))

def i10_empat_virus():
    """Empat bentuk virus berdampingan. Ukurannya tidak sebanding satu sama lain."""
    _batang((-5.4, 0, 2.35), (.12, .16, 0), .62, 430); _adeno((-1.9, 0, 1.75), .82); _amplop((1.85, 0, 1.6), .92); _fag((5.35, 0, .12), (0, 0, .25), .98); _studio(); kamera((0, -14.5, 3.6), (-.1, 0, 2.05), 36); return dict(terang=.1)

# ---------- cerita penemuan ----------
def _daun(L, W, m, pos, rot, lengkung=.5, benih=1):
    f = lambda u, v: (L * (u - .5), W * (v - .5) * 2 * (sin(pi * min(1, max(0, u)) ** .8) ** .75 + .001), lengkung * sin(pi * u) - .25 * abs(v - .5) * W * .25 + .07 * sin(u * 17 + benih) * abs(v - .5) * 2)
    with Kumpul() as g:
        lembar(f, 60, 24, m, tebal=.03); t = mat('tulang daun', '#cfdf9a', .6); pipa([(L * (u - .5), 0, lengkung * sin(pi * u) + .03) for u in [i / 12 for i in range(-1, 12)]], .05, t, ujung=lambda q: 1.3 - q)
        for i in range(1, 8):
            for s in (1, -1): u = i / 9; pipa([f(u + d * .16, .5 + s * d * .42) [:2] + (f(u + d * .16, .5 + s * d * .42)[2] + .02,) for d in (0, .35, .7, 1)], .02, t, ujung=lambda q: 1.2 - q)
    return induk(g.isi, pos, rot)
def _mosaik():
    m, n, l, p = kit._dasar('mosaik'); t = kit._tekstur(n, l, 1.5, 3, acak=False, distorsi=.4); r = kit._jenjang(n, [(.40, '#3f8a35'), (.49, '#6aa63f'), (.54, '#c9cf5a'), (.66, '#e2dc7a')]); l.new(t.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = .5; return m
def i10_daun():
    """Daun tembakau sehat dan daun yang belang karena mosaik."""
    _daun(7.0, 1.55, mat('daun sehat', '#3f8a35', .5, lapis=.15, ragam=.2, gelap='#2f6d2a', frek=5), (-.8, 1.5, .1), (0, 0, .16)); _daun(7.2, 1.6, _mosaik(), (.6, -1.4, .15), (0, 0, -.08), benih=3)
    _meja_studio('#b98a5c', '#8a5f38'); kamera((-.4, -8.4, 8.2), (0, -.1, .1), 40); return dict(terang=.1)
def i10_saring_porselen():
    """Saringan porselen di atas labu, cairannya menetes."""
    k = kaca(); silinder(2.3, .1, (0, .6, 0), kayu('alas', '#a8703f', '#6b4123'), .03); _labu(-.1, .6, '#c9b45a', 1.25)
    antara((1.9, 1.2, 0), (1.9, 1.2, 7.6), .08, baja()); silinder(1.0, .12, (1.9, 1.2, .1), mat('kaki statif', '#3a404c', .5)); antara((1.9, 1.2, 6.2), (.4, .7, 6.2), .06, baja())
    p = mat('porselen', '#f4f1ea', .55, sss=.15, benjol=.15, frek=40); bubut([(0, 4.75), (.12, 4.75), (.16, 5.2), (.5, 5.45), (.55, 7.4), (.62, 7.45), (.62, 7.55), (.47, 7.55), (.44, 5.55), (0, 5.45)], p, (-.1, .6, 0)); bola(.07, (-.1, .6, 4.62), _air('#d8c268'), (1, 1, 1.4), 20)
    wadah(.72, 1.5, .05, k, (-3.1, .2, 0), bibir=.06); bubut([(0, .06), (.66, .06), (.66, 1.0), (0, .96)], _air('#b9a040'), (-3.1, .2, 0)); _daun(2.8, .7, _mosaik(), (3.7, -.9, .1), (0, 0, .5), .3); _lab(); kamera((-.9, -13.0, 5.2), (.1, 0, 3.7), 37); return dict(terang=.15)
def i10_kristal():
    """Kristal berbentuk jarum di cawan kaca."""
    random.seed(4); m = mat('kristal', '#e4f2ff', .06, tembus=.75, ior=1.5, lapis=1); wadah(3.4, .75, .08, kaca(), (0, 0, 0), bulat=.2); silinder(3.3, .1, (0, 0, .09), _air('#cfe9f2'), .02)
    for _ in range(230):
        r, a = 3.0 * random.random() ** .5, random.uniform(0, 2 * pi); q, L = random.uniform(0, pi), random.uniform(.35, 1.0); v = Vector((cos(q), sin(q), random.uniform(-.1, .5))) * L / 2; p = Vector((r * cos(a) * .86, r * sin(a) * .86, .32 + random.uniform(0, .2))); antara(p - v, p + v, .035, m, .012, seg=6)
    kubus((14, 10, .1), (0, 0, -.06), mat('kain gelap', '#23304f', .85, benjol=.2, frek=50), .02); langit([(-1, '#33415f'), (0, '#a9bde0'), (1, '#ffffff')], .55); lampu((-5, -4, 7), 700, 2, '#ffffff', (0, 0, 0)); lampu((6, 4, 5), 500, 2, '#bcd4ff', (0, 0, 0)); kamera((-.6, -7.4, 6.2), (0, -.1, .2), 42); return dict(terang=.1)

# ---------- bakteri ----------
def _bakteri(L=6, r=1.45, m=None, bulu=True, pos=(0, 0, 0), rot=(0, 0, 0), s=1):
    m = m or mat('bakteri', '#7cc49a', .45, sss=.3, benjol=.35, frek=7, lapis=.25)
    with Kumpul() as g:
        antara((-L / 2, 0, 0), (L / 2, 0, 0), r, m, tumpul=0, seg=64); bola(r, (-L / 2, 0, 0), m, seg=64); bola(r, (L / 2, 0, 0), m, seg=64)
        if bulu:
            random.seed(7); q = mat('bulu', '#a9dcbc', .5)
            for _ in range(130): x, a = random.uniform(-L / 2 - .9, L / 2 + .9), random.uniform(0, 2 * pi); k = r if abs(x) < L / 2 else max(.2, r * r - (abs(x) - L / 2) ** 2) ** .5; u = Vector((0, cos(a), sin(a))); antara(Vector((x, 0, 0)) + u * k * .97, Vector((x + random.uniform(-.1, .1), 0, 0)) + u * (k + .5), .022, q, .012, seg=6)
    return induk(g.isi, pos, rot, s)
def i10_bakteri_fag():
    """Bakteri berbentuk batang yang dihinggapi bakteriofag."""
    _bakteri(7, 1.75, pos=(0, 0, 1.9), rot=(0, 0, .12))
    for x, a, b in ((-3.1, -.5, .2), (-1.2, -.15, 0), (.7, -.75, .1), (2.4, -.2, -.1), (3.6, -.6, -.35)): u = Vector((0, sin(a), cos(a))); _fag(Vector((x, x * .12, 1.9)) + u * 1.8, (-a, b, x), .42)
    _fag((5.6, -2.4, .1), (.25, .3, .4), .42); _fag((-5.4, -2.2, .1), (-.2, -.25, 1), .42); _studio('#dfeee6', '#b7d5c4'); kamera((-1.0, -13.4, 5.6), (0, 0, 2.55), 37); return dict(terang=.1)
def i10_lisis():
    """Sel bakteri pecah dan bakteriofag baru berhamburan."""
    random.seed(12); m = mat('bakteri', '#7cc49a', .45, sss=.3, benjol=.35, frek=7, lapis=.25); d = mat('dalam', '#b9e2c8', .6)
    for s in (-1, 1):
        prof = [(.05, 0)] + [(1.7 * sin(a), 1.7 - 1.7 * cos(a)) for a in [pi / 2 * i / 10 for i in range(1, 11)]] + [(1.7, 2.6)]; prof += [(r - .12 if r > .2 else .05, z + (.12 if z < 1.6 else 0)) for r, z in prof[::-1]]; o = bubut(prof, m, (s * 4.9, 0, 1.8), rot=(0, -s * pi / 2, 0), seg=72); o.data.materials.append(d)
        for i in range(12): a = 2 * pi * i / 12; antara((s * 2.35, 1.62 * cos(a), 1.8 + 1.62 * sin(a)), (s * (1.75 - .5 * random.random()), 1.75 * cos(a + .1), 1.8 + 1.75 * sin(a + .1)), .2, m, .04)
    for i in range(19):
        a, r = i * 2.4, .7 + 2.6 * (i / 19) ** .7; p = Vector((r * cos(a) * 1.15, -.9 + random.uniform(-1.3, .8), 1.9 + r * sin(a) * .72)); _fag(p, (random.uniform(-.9, .9), a + random.uniform(-.5, .5), random.uniform(0, 3)), .36)
    _studio('#dfeee6', '#b7d5c4'); kamera((0, -13.6, 3.6), (0, 0, 2.05), 42); return dict(terang=.1)
def i10_sel():
    """Sel bakteri tembus pandang untuk alat, 24 × 13 satuan."""
    t = mat('tepi sel', '#3f8f66', .45, lapis=.3); L, r = 11, 5.2
    P = [(L / 2 + r * cos(a), 0, r * sin(a)) for a in [-pi / 2 + pi * i / 24 for i in range(25)]] + [(-L / 2 - r * cos(a), 0, -r * sin(a)) for a in [-pi / 2 + pi * i / 24 for i in range(25)]]
    jala('isi sel', P, [tuple(range(len(P)))], mat('isi sel', '#bfe6cf', .8, alfa=.75), (0, .6, 0), halus=False); pipa(P, .3, t, siklik=True, jenis='POLY'); return _selesai(24, 0)
def i10_fag(): _fag((0, 0, -2.2), (0, 0, .26), 1.0); return _selesai(5, 4)
def i10_fag_kosong(): _fag((0, 0, -2.2), (0, 0, .26), 1.0, '#c3cbdd', '#aab6cf', '#7d8aa8'); return _selesai(5, 4)

# ---------- pelajaran 5 sampai 8 ----------
def i10_sabun():
    """Sabun batang berbusa di dekat keran."""
    random.seed(9); kubus((4.0, 2.5, 1.0), (-.5, -.2, .75), mat('sabun', '#7fc8c2', .35, sss=.35, lapis=.4), .45); tulis('SABUN', .62, (-.5, -.25, 1.26), mat('cap sabun', '#5aa8a2', .5), (0, 0, 0), tebal=.01); silinder(3.0, .22, (-.5, -.2, 0), mat('tatakan', '#f7f7fb', .25, lapis=.8), .1); b = mat('busa', '#ffffff', .08, alfa=.38, lapis=1); bp = mat('busa putih', '#ffffff', .5, sss=.4)
    for _ in range(150):
        a, q = random.uniform(0, 2 * pi), random.random() ** .5; r = random.uniform(.1, .36); x, y = -.5 + 2.6 * q * cos(a) * 1.05, -.2 + 1.9 * q * sin(a); z = 1.3 if abs(x + .5) < 1.9 and abs(y + .2) < 1.1 else .35; bola(r, (x, y, z + r * .4), b if r > .2 else bp, seg=24)
    k = baja('krom', '#dfe4ec', .07); antara((4.2, 2.2, 0), (4.2, 2.2, 3.6), .3, k); pipa([(4.2, 2.2, 3.4), (4.2, 2.2, 4.5), (3.6, 1.6, 4.9), (2.9, .9, 4.7), (2.7, .7, 4.0)], .26, k); antara((4.2, 2.2, 3.4), (5.3, 2.4, 3.8), .12, k); antara((2.7, .7, 3.9), (2.7, .7, 0), .12, _air('#d5f0fb'), .16)
    kubus((30, 20, .3), (0, 3, -.15), mat('wastafel', '#eef2f5', .2, lapis=.8), .02); layar('#cfe4ea', dalam=8, z=0); langit([(-1, '#c9dbe2'), (0, '#ffffff'), (1, '#ffffff')], .6); lampu((-6, -5, 9), 800, 4, '#fff3e0', (0, 0, 1)); lampu((7, -3, 6), 300, 4, '#dbe8ff', (0, 0, 1)); kamera((-.6, -11.6, 5.6), (1.1, 0, 1.9), 38); return dict(terang=.1)
def _nyamuk(pos, rot, s=1):
    h, p, c = mat('nyamuk', '#23252c', .5), mat('belang', '#f2f2ee', .6), mat('sayap', '#dfe8f2', .2, alfa=.35, lapis=.6)
    with Kumpul() as g:
        bola(.3, (0, 0, 0), h, (1.1, .9, 1)); bola(.17, (.42, 0, -.08), h); [bola(.15 - .012 * i, (-.35 - .2 * i, 0, -.05 - .07 * i), p if i % 2 else h, (1.1, 1, 1), 20) for i in range(7)]; pipa([(.52, 0, -.12), (.85, 0, -.42), (1.05, 0, -.75)], .02, h)
        for t in (1, -1):
            lembar(lambda u, v, t=t: (-.15 - 1.25 * u, t * (.16 + .5 * u + (v - .5) * .5 * sin(pi * min(1, u * .97 + .03)) ** .6), .28 + .28 * u), 14, 6, c)
            for x, k in ((.2, .75), (0, .1), (-.18, -.7)):
                P = [Vector((x, t * .15, -.1)), Vector((x + k * .5, t * .8, .32)), Vector((x + k * 1.0, t * 1.15, -.55)), Vector((x + k * 1.35, t * 1.35, -.98))]
                for i, (a, b) in enumerate(zip(P, P[1:])): antara(a, a.lerp(b, .8), .026, h); antara(a.lerp(b, .8), b, .032, p)
    return induk(g.isi, pos, rot, s)
def i10_ban():
    """Ban bekas dan kaleng berisi air hujan, dengan nyamuk Aedes (diperbesar)."""
    m = mat('ban bekas', '#25272d', .85, benjol=.5, frek=14); pipa([(2.0 * cos(a), 2.0 * sin(a), .62) for a in [2 * pi * i / 40 for i in range(40)]], .62, m, siklik=True); [kubus((.16, .5, .14), (2.62 * cos(a), 2.62 * sin(a), .62), m, .03, (0, 0, a)) for a in [2 * pi * i / 44 for i in range(44)]]
    silinder(1.9, .5, (0, 0, .06), mat('air ban', '#5f8f8a', .03, lapis=1, tembus=.4, ior=1.33), .01); k = baja('kaleng', '#b9b2a6', .35); wadah(.75, 1.7, .05, k, (4.2, -.4, .02)); silinder(.7, .08, (4.2, -.4, 1.35), mat('air kaleng', '#6f9f9a', .03, lapis=1), .01); [bubut([(.75, z), (.79, z + .04), (.75, z + .08)], k, (4.2, -.4, .02)) for z in (.4, .8, 1.2)]
    _nyamuk((-.6, -2.05, 2.35), (0, 0, .35), .95); [silinder(.2, .012, (x, y, .56), mat('daun kering', '#a9743f', .8), 0) for x, y in ((.7, .5), (-.6, .9))]; _padang('#7ba85a', '#5a8640'); rumput(-12, 12, -3, 14, 5200, mat('rumput', '#6fa04f', .8, ragam=.3), (.15, .42), 0, .03); [bola(r, (x, y, .3), mat('semak', '#4f8a3f', .9, benjol=1, frek=9, jarak=.2), (1.3, 1, .9), goyang=.3) for x, y, r in ((-7, 9, 2.2), (-2, 11, 1.8), (4, 10, 2.4), (9, 9, 2))]
    _siang(); kamera((-1.2, -10.6, 5.2), (.7, 0, 1.05), 40); return dict(terang=.1)
def i10_padi():
    """Rumpun padi sehat di kiri, rumpun kerdil menguning di kanan."""
    random.seed(8)
    def rumpun(x, y, t, w, n, malai):
        m = mat('padi' + w, w, .6, ragam=.2)
        for i in range(n):
            a = random.uniform(0, 2 * pi); h = t * random.uniform(.75, 1); b = random.uniform(.2, .5) * h; P = [(x + .1 * cos(a) + b * cos(a) * u * u, y + .1 * sin(a) + b * sin(a) * u * u, h * (u - .28 * u ** 3)) for u in (0, .3, .6, .85, 1)]; pipa(P, .05, m, sisi=2, ujung=lambda q: 1.1 - q)
            if malai and i % 4 == 0: q = Vector(P[-1]); [bola(.055, q + Vector((cos(a) * .07 * j, sin(a) * .07 * j, .1 - .03 * j * j * .3)), mat('gabah', '#d9b64a', .5), (1, 1, 1.6), 10) for j in range(9)]
    for j in range(4):
        for i in range(5): rumpun(-6.2 + i * 1.35, .2 + j * 1.8, 2.9, '#5fa044', 26, True)
        for i in range(4): rumpun(1.7 + i * 1.35, .2 + j * 1.8, 1.55, '#e0a83a', 15, False)
    kubus((60, 40, .1), (0, 10, -.05), mat('air sawah', '#7f9a8a', .06, lapis=1), 0); [bola(6, (x, 40, -2), mat('bukit', '#7fae72', 1), (2.2, 1, 1), 32) for x in (-22, -6, 12, 28)]; _siang(); kamera((-.6, -8.6, 4.0), (-.3, 1, 1.35), 38); return dict(terang=.1)
def i10_cawan():
    """Cawan petri penuh bakteri dilihat dari atas, 26 × 26 satuan."""
    silinder(12.6, .8, (0, 0, 0), mat('kaca cawan', '#dfe7f0', .15, lapis=1, alfa=.55), .2); silinder(12.0, .5, (0, 0, .5), mat('agar', '#e9d9a6', .4, lapis=.6, benjol=.35, frek=2.5, jarak=.05, ragam=.25, gelap='#dcc88a'), .05); bubut([(12.0, 0), (12.7, 0), (12.7, 1.5), (12.0, 1.5), (12.0, 0)], mat('bibir cawan', '#c7d3e0', .1, lapis=1, alfa=.6)); lampu((-14, -10, 24), 9000, 10, '#fff4e4', (0, 0, 0)); langit([(-1, '#cfd8e6'), (1, '#ffffff')], .8); kamera_datar(26, 90); return dict(tembus=True)
def i10_vaksin():
    """Botol vaksin dan alat suntik di nampan."""
    kubus((9.4, 4.6, .18), (0, 0, .09), baja('nampan', '#d5dbe4', .3), .12)
    def botol(x, y, w, s=1):
        with Kumpul() as g: k = kaca(); wadah(.62, 1.55, .05, k, (0, 0, 0), bulat=.12); bubut([(0, .06), (.56, .06), (.56, .95), (0, .93)], _air(w), (0, 0, 0)); bubut([(.6, 1.5), (.62, 1.56), (.34, 1.78), (.34, 1.95)], k); silinder(.42, .26, (0, 0, 1.92), baja('tutup', '#c3cad6', .3), .04); silinder(.24, .05, (0, 0, 2.16), mat('karet' + w, w, .5), .01); bubut([(.632, .5), (.64, .5), (.64, 1.2), (.632, 1.2)], mat('label', '#ffffff', .6)); tulis('VAKSIN', .2, (0, -.655, .92), mat('huruf', '#2f62d9', .6))
        induk(g.isi, (x, y, .18), (0, 0, 0), s)
    botol(-3.2, .7, '#7fd0e8', 1.15); botol(-1.5, 1.15, '#f0b8c8', 1.15); botol(.2, .8, '#7fd0e8', 1.15); p, q = Vector((-.6, -1.35, .62)), Vector((3.2, -.75, .62)); d = (q - p).normalized()
    k = kaca(); antara(p, q, .36, mat('tabung suntik', '#eef6fb', .05, alfa=.32, lapis=1)); antara(p + d * .1, p + d * 2.1, .31, mat('isi suntik', '#7fd0e8', .1, alfa=.8, lapis=1)); antara(p + d * 2.1, p + d * 2.35, .32, mat('karet', '#2b2f38', .6)); antara(p + d * 2.35, q + d * 1.3, .1, mat('batang', '#f3f5f9', .4)); antara(q + d * 1.3, q + d * 1.42, .42, mat('batang', '#f3f5f9', .4)); antara(q - d * .05, q + d * .08, .62, mat('batang', '#f3f5f9', .4)); antara(p - d * .3, p, .1, mat('pangkal', '#e07a2f', .4), .2); antara(p - d * 1.7, p - d * .3, .022, baja())
    t = mat('garis suntik', '#2b3a55', .6); [antara(p + d * (.3 + .3 * i) + Vector((0, -.37, .1)), p + d * (.3 + .3 * i) + Vector((0, -.33, .22 if i % 5 else .3)), .012, t) for i in range(11)]; bola(.42, (3.6, 1.1, .5), mat('kapas', '#ffffff', 1, benjol=.8, frek=9, jarak=.08), goyang=.2); bola(.36, (4.1, .6, .46), mat('kapas', '#ffffff', 1, benjol=.8, frek=9, jarak=.08), goyang=.2)
    _meja_studio('#dfe7ea', '#c7d3d8'); kamera((-.6, -9.8, 5.4), (.35, -.1, .95), 38); return dict(terang=.1)
