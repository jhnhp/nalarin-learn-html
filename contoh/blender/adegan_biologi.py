from kit import *
from adegan_fisika import lilin, kertas, buku

def biologi_1():
    m = kayu('meja', '#9a6238', '#57331b', 1.2, 'X', .45, .3)
    for i in range(6): kubus((6, .39, .1), (0, -1.5 + i * .4, -.05), m, .012)
    layar('#3d5c4a', 12, 2.2, 6, .4, -.8); kn = mat('kuningan', '#e2b355', .2, logam=1); kl = mat('kulit', '#7a2a26', .42, lapis=.35, benjol=.4, frek=40, jarak=.004); k = kayu('kaki', '#7a4a2a', '#432412', 1, 'X', .35, .4); hj = mat('hijau tua', '#28493c', .45, lapis=.3, benjol=.3, frek=40, jarak=.004)
    # mikroskop: kaki, tiang, tabung miring bergelang
    bubut([(0, 0), (.40, 0), (.44, .03), (.43, .07), (.36, .10), (.10, .12), (0, .12)], k, (-.62, .15, 0)); antara((-.90, .22, .1), (-.90, .22, 1.52), .035, kn); bola(.06, (-.90, .22, 1.55), kn)
    with Kumpul() as g:
        for r, a, b, mm in ((.10, .0, .34, hj), (.135, .34, .82, kl), (.115, .82, 1.16, hj)): bubut([(r - .03, a), (r, a), (r, b), (r - .03, b), (r - .03, a)], mm)
        for r, z, h in ((.055, -.20, .10), (.085, -.10, .10), (.12, -.01, .06), (.155, .31, .06), (.150, .56, .03), (.155, .79, .06), (.135, 1.13, .06), (.085, 1.19, .05)): bubut([(0, z), (r - .01, z), (r, z + .012), (r, z + h - .012), (r - .01, z + h), (0, z + h)], kn)
    p = Vector((-.62, .10, .52)); arah = Vector((-.34, .10, 1)).normalized(); e = induk(g.isi, tuple(p)); e.rotation_euler = arah.to_track_quat('Z', 'Y').to_euler(); q = p + arah * .66; antara((-.90, .22, float(q.z)), tuple(q), .028, kn); bubut([(.14, -.03), (.17, -.03), (.17, .03), (.14, .03), (.14, -.03)], kn, tuple(q)).rotation_euler = arah.to_track_quat('Z', 'Y').to_euler()
    antara((-.62, .08, .12), (-.60, .07, .24), .02, kn); silinder(.09, .015, (-.60, .07, .235), mat('alas', '#23252c', .3), .004); gb = mat('gabus', '#c99a63', .9, benjol=.8, frek=60, jarak=.006, ragam=.6); silinder(.05, .008, (-.60, .07, .25), gb, .002)
    # gabus utuh dan irisan
    with Kumpul() as s: bubut([(0, 0), (.105, 0), (.12, .015), (.135, .30), (.125, .315), (0, .315)], gb)
    induk(s.isi, (.02, -.62, .118), (rad(90), 0, rad(38)))
    for x, y, r in ((.38, -.86, .2), (.56, -.70, 1.1)): silinder(.105, .010, (x, y, .001), gb, .003, seg=48)
    # yang terlihat lewat mikroskop: piringan besar bersekat
    c = Vector((.98, .55, .95)); R = .74; ds = mat('dasar lihat', '#f0dcae', .9, sss=.2, pijar=.12); sk = mat('sekat', '#a8703a', .8, ragam=.4, frek=10)
    with Kumpul() as v:
        silinder(R, .03, (0, 0, -.03), ds, .004, seg=96); bubut([(R - .01, -.05), (R + .06, -.05), (R + .075, -.03), (R + .075, .06), (R + .05, .085), (R + .0, .085), (R - .01, .07), (R - .01, -.05)], kn, seg=128)
        pts = []; u = .118
        for j in range(-9, 10):
            for i in range(-9, 10): pts.append((((i + (.5 if j % 2 else 0)) * u * 1.12) + random.uniform(-.018, .018), j * u * .93 + random.uniform(-.016, .016)))
        def potong(poli, a, b):   # sisakan sisi yang lebih dekat ke a daripada ke b
            mx, my, nx, ny = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2, b[0] - a[0], b[1] - a[1]; f = lambda p: (p[0] - mx) * nx + (p[1] - my) * ny; o = []
            for i in range(len(poli)):
                p, q = poli[i], poli[(i + 1) % len(poli)]; fp, fq = f(p), f(q)
                if fp <= 0: o.append(p)
                if (fp < 0) != (fq < 0) and fp != fq: t = fp / (fp - fq); o.append((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t))
            return o
        for a in pts:
            if math.hypot(*a) > R + .05: continue
            poli = [(a[0] - .3, a[1] - .3), (a[0] + .3, a[1] - .3), (a[0] + .3, a[1] + .3), (a[0] - .3, a[1] + .3)]
            for b in pts:
                if b is not a and math.hypot(b[0] - a[0], b[1] - a[1]) < .36: poli = potong(poli, a, b)
            poli = [(x, y) if math.hypot(x, y) < R - .004 else (x * (R - .004) / math.hypot(x, y), y * (R - .004) / math.hypot(x, y)) for x, y in poli]
            pipa([(x, y, .012) for x, y in poli], .0125, sk, True, 'POLY', 2)
    induk(v.isi, tuple(c), (rad(78), 0, rad(-14))); antara((1.0, .72, 0), (.99, .70, .30), .03, kn); bubut([(0, 0), (.24, 0), (.26, .02), (.24, .05), (.05, .07), (0, .07)], k, (1.0, .72, 0)); lilin((-1.75, .35, 0), .36, 6); buku((-1.62, -.45, 0), (.62, .46, .12), '#7b3b2e', .3)
    langit([(-1, '#2a2620'), (0, '#8a8570'), (1, '#e2ecdf')], .45); lampu((-3, -3, 3.6), 230, 1.3, '#ffe4ba', (0, 0, .7)); lampu((3.2, -2.6, 2.6), 90, 2, '#c4dcff', (0, 0, .7)); lampu((0, 1.4, 3.6), 80, 1, '#fff4e4', (0, 1.8, .6)); kamera((-.2, -5.2, 1.9), (.08, .1, .80), 50, 8, (0, -.1, .8)); return dict(terang=.25)

def biologi_2():
    m = kayu('meja', '#9a6238', '#57331b', 1.6, 'X', .45, .3)
    for i in range(6): kubus((4, .26, .06), (0, -1.0 + i * .264, -.03), m, .008)
    layar('#355f72', 10, 1.7, 5, .4, -.6); kn = mat('kuningan', '#e6b85c', .24, logam=1, benjol=.12, frek=16, jarak=.004, ragam=.25, gelap='#b98a3a'); bs = mat('besi', '#8b929c', .32, logam=1)
    with Kumpul() as g:
        # dua pelat kuningan dengan satu lensa mungil
        def pelat(y):
            w, h, r = .30, .66, .10; v = []
            for cx, cz, a0 in ((w - r, h - r, 0), (-(w - r), h - r, 90), (-(w - r), -(h - r), 180), (w - r, -(h - r), 270)): v += [(cx + r * cos(rad(a0 + 90 * i / 10)), y, cz + r * sin(rad(a0 + 90 * i / 10))) for i in range(11)]
            bm = bmesh.new(); q = [bm.verts.new(x) for x in v]; f = bm.faces.new(q); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, .022, 0), verts=[x for x in e['geom'] if isinstance(x, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); dari_bm('pelat', bm, kn, (0, 0, 0), (0, 0, 0), True, 30)
        pelat(-.024); pelat(.004)
        for x, z in ((-.2, .54), (.2, .54), (-.2, -.54), (.2, -.54), (-.2, .1), (.2, .1)): silinder(.022, .014, (x, -.024, z), bs, .005, (rad(90), 0, 0), 24)
        bubut([(.030, 0), (.062, 0), (.066, .006), (.060, .016), (.034, .010), (.030, 0)], kn, (0, -.022, .30), rot=(rad(90), 0, 0)); bola(.032, (0, -.026, .30), mat('lensa', '#bfe6ff', 0, tembus=.6, lapis=1, pijar=.35), (1, .55, 1), 32)
        # penyangga contoh dan ulirnya di belakang pelat
        def ulir(a, b, r): 
            a, b = Vector(a), Vector(b); antara(a, b, r * .82, bs, seg=20); d = b - a; n = int(d.length / .022); u = d.normalized().orthogonal().normalized(); w = d.normalized().cross(u); pipa([a + d * (i / (n * 10)) + (u * cos(2 * pi * i / 10) + w * sin(2 * pi * i / 10)) * r * .86 for i in range(n * 10 + 1)], r * .2, bs, jenis='POLY', sisi=2)
        kubus((.20, .16, .05), (0, .10, -.50), kn, .01); ulir((0, .12, -1.02), (0, .12, .02), .028); bubut([(0, 0), (.05, 0), (.085, .02), (.085, .05), (.05, .07), (0, .07)], kn, (0, .12, -1.09)); kubus((.15, .13, .15), (0, .12, .10), kn, .015); ulir((0, .02, .10), (0, .34, .10), .02); antara((0, .12, .17), (0, .075, .285), .010, bs, .003, 16)
    e = induk(g.isi, (-.22, .12, 1.10), (rad(-6), 0, rad(38))); 
    bubut([(0, 0), (.20, 0), (.22, .02), (.20, .05), (.06, .07), (.05, .09), (0, .09)], kayu('dudukan', '#7a4a2a', '#432412', 1, 'X', .35, .4), (-.17, .24, 0))
    # setetes air dengan makhluk bersel satu, diperbesar
    c = Vector((1.02, .25, .72)); R = .58; tr = mat('air', '#d7f2ff', 0, tembus=1, ior=1.12); o = bola(R, tuple(c), tr, seg=96); tanpa_bayang(o); hj = mat('hijau', '#5fae4e', .4, sss=.5); hj2 = mat('hijau muda', '#a6d472', .4, sss=.5); br = mat('bening', '#f5e2b8', .35, sss=.6); it = mat('inti', '#6b4fc0', .4)
    def renang(p, s, m, arah, lonjong=1.9):
        with Kumpul() as h:
            bola(.10 * s, (0, 0, 0), m, (lonjong, 1, .9), 32, goyang=.12); bola(.034 * s, (.02 * s, -.055 * s, .02 * s), it, seg=20); n = 34
            for i in range(n): a = 2 * pi * i / n; p0 = Vector((.10 * s * lonjong * cos(a), 0, .09 * s * sin(a))); pipa([p0, p0 * 1.12 + Vector((-.012 * s, 0, 0)), p0 * 1.24 + Vector((-.034 * s, 0, 0))], .0022 * s, m, sisi=2)
            pipa([(.18 * s, 0, 0), (.26 * s, 0, .04 * s), (.33 * s, 0, -.03 * s), (.42 * s, 0, .03 * s)], .0035 * s, m, sisi=2)
        induk(h.isi, tuple(c + Vector(p)), arah)
    renang((-.12, -.18, .16), 1.35, hj, (.2, .5, .3)); renang((.20, -.22, -.12), 1.15, br, (.1, -.6, -.5), 1.5); renang((-.22, -.10, -.24), .95, hj2, (0, .9, .4)); renang((.16, -.02, .30), .8, br, (.4, .2, 1.2), 1.7); renang((.02, -.30, -.36), .7, hj, (0, -.2, .2))
    bubut([(.40, 0), (.44, 0), (.45, .02), (.40, .10), (.36, .10), (.40, 0)], kn, (1.02, .25, .05)); bubut([(0, 0), (.44, 0), (.46, .02), (.44, .05), (0, .06)], kayu('alas', '#7a4a2a', '#432412', 1, 'X', .35, .4), (1.02, .25, 0)); lilin((-1.35, .5, 0), .30, 4); kertas((-1.05, -.45, .002), (.5, .66), .35)
    langit([(-1, '#2a2620'), (0, '#8a9aa0'), (1, '#e6f2f8')], .6); lampu((-2.4, -2.6, 3.0), 130, 1.2, '#ffe9c8', (0, 0, .7)); lampu((2.6, -2.2, 2.2), 60, 1.8, '#cfe4ff', (0, 0, .7)); lampu((1.0, 1.5, 2.4), 45, .8, '#ffffff', (1.0, .2, .7)); lampu((-1.6, 1.4, 2.6), 40, .9, '#ffffff', (0, 0, .8)); kamera((-.15, -4.5, 1.6), (.18, .1, .90), 50, 8, (.1, 0, .8)); return dict(terang=.25)

def _organel(p, s, jenis, rot=0):
    x, y, z = p
    if jenis == 'mito':
        a = mat('mito', '#e0533f', .32, lapis=.4, sss=.3); bola(.13 * s, p, a, (1.9, 1, .85), 32, (0, 0, rot)); c = Vector((cos(rot), sin(rot), 0)); n = Vector((-sin(rot), cos(rot), 0)); pipa([Vector(p) + c * (-.19 + .38 * i / 24) * s + n * .062 * s * sin(i * 1.25) + Vector((0, 0, .098 * s)) for i in range(25)], .012 * s, mat('krista', '#ffc0a0', .4), sisi=3)
    if jenis == 'kloro':
        bola(.16 * s, p, mat('kloroplas', '#3f9a3a', .35, lapis=.4, sss=.3), (1.7, 1, .7), 32, (0, 0, rot)); c = Vector((cos(rot), sin(rot), 0)); g = mat('grana', '#8fd35a', .4)
        for i in range(-2, 3): silinder(.042 * s, .05 * s, tuple(Vector(p) + c * i * .088 * s + Vector((0, 0, .08 * s))), g, .008, seg=24)
def biologi_3():
    layar('#e9a27c', 14, 3.6, 9, 2.4)
    # sel tumbuhan: berdinding tebal dan bersudut
    dn = mat('dinding sel', '#6fae45', .55, benjol=.35, frek=9, jarak=.02, ragam=.3, sss=.2); mb = mat('membran', '#c8e08a', .4, sss=.4); si = mat('sitoplasma', '#e3efb4', .45, sss=.5, benjol=.3, frek=6, jarak=.02); O = Vector((-1.42, 0, 0)); R = 1.18; H = .95
    def segi(r, z, bulat=.22):
        v = []
        for i in range(6):
            a = rad(60 * i + 12); p = Vector((r * cos(a), r * .92 * sin(a), 0)); q0 = Vector((r * cos(a - rad(60)), r * .92 * sin(a - rad(60)), 0)); q1 = Vector((r * cos(a + rad(60)), r * .92 * sin(a + rad(60)), 0)); s0, s1 = p + (q0 - p).normalized() * bulat, p + (q1 - p).normalized() * bulat
            for k in range(8): t = k / 7; w = s0 * (1 - t) ** 2 + p * 2 * t * (1 - t) + s1 * t * t; v.append(Vector((w.x, w.y, z)))
        return v
    def cincin(r1, r2, z0, z1, m):
        a, b, c, d = segi(r1, z0), segi(r1, z1), segi(r2, z1), segi(r2, z0); n = len(a); v = a + b + c + d; f = []
        for k in range(4):
            for i in range(n): j = (i + 1) % n; p, q = k * n, ((k + 1) % 4) * n; f.append((p + i, p + j, q + j, q + i))
        o = jala('cincin', v, f, m, tuple(O), sudut=35); b_ = o.modifiers.new('b', 'BEVEL'); b_.width = .03; b_.segments = 3; b_.limit_method = 'ANGLE'
    cincin(R, R - .15, 0, H, dn); cincin(R - .155, R - .20, .02, H - .05, mb); v = segi(R - .16, .52); jala('dasar', v, [tuple(range(len(v)))], si, tuple(O), halus=False)
    vk = mat('vakuola', '#7ec8ee', .06, tembus=.55, lapis=1, ior=1.2, sss=.2, pijar=.08); bola(.50, (O.x + .13, O.y - .02, .56), vk, (1.18, 1.0, .62), 64, goyang=.12)
    it = mat('inti', '#7a5bd0', .34, lapis=.4, sss=.3, benjol=.3, frek=16, jarak=.01); nk = mat('nukleolus', '#4b2fa3', .4); bola(.23, (O.x - .60, O.y + .33, .66), it, (1, 1, .85), 48); bola(.09, (O.x - .56, O.y + .20, .80), nk, seg=24)
    for x, y, r in ((-.70, -.28, 1.2), (-.42, -.66, .3), (.20, -.72, -.1), (.72, -.38, 1.0), (.82, .22, 1.7), (.36, .70, 2.9), (-.16, .74, .2)): _organel((O.x + x, O.y + y, .63), 1, 'kloro', r)
    for x, y, r in ((-.86, .02, 1.4), (.50, -.62, .8), (.70, .52, 2.2)): _organel((O.x + x, O.y + y, .60), .66, 'mito', r)
    # sel hewan: bulat, tanpa dinding
    P = Vector((1.42, 0, 0)); kl = mat('membran hewan', '#f0a48a', .42, sss=.4, lapis=.3, benjol=.45, frek=9, jarak=.02); td = mat('tepi', '#ffd9c2', .3, sss=.5, lapis=.4); sh = mat('sitoplasma hewan', '#f9d5bf', .4, sss=.6, benjol=.3, frek=6, jarak=.02); rj = lambda a: 1.12 * (1 + .05 * sin(a * 2 + 1) + .035 * sin(a * 3 + .5)); n = 128; v, f = [], []; nz = 18
    for j in range(nz + 1):
        ph = pi / 2 * j / nz
        for i in range(n): a = 2 * pi * i / n; r = rj(a) * (cos(ph) ** .55 if j < nz else 0.001); v.append((P.x + r * cos(a), P.y + r * sin(a), .80 - .80 * sin(ph)))
    for j in range(nz):
        for i in range(n): a = j * n + i; b = j * n + (i + 1) % n; f.append((a, a + n, b + n, b))
    jala('kulit', v, f, kl, sudut=0); pipa([(P.x + (rj(2 * pi * i / n) - .05) * cos(2 * pi * i / n), P.y + (rj(2 * pi * i / n) - .05) * sin(2 * pi * i / n), .80) for i in range(n)], .055, td, True); v = [(P.x + (rj(2 * pi * i / n) - .06) * cos(2 * pi * i / n), P.y + (rj(2 * pi * i / n) - .06) * sin(2 * pi * i / n), .70) for i in range(n)]; jala('isi', v, [tuple(range(n))], sh, halus=False)
    bola(.36, (P.x - .12, P.y + .10, .80), it, (1, 1, .85), 64); bola(.13, (P.x - .08, P.y - .10, 1.03), nk, seg=24)
    for x, y, r in ((-.70, -.36, .5), (.28, -.70, 2.8), (.72, .12, 1.4), (-.62, .58, 2.4), (.38, .68, .4)): _organel((P.x + x, P.y + y, .78), 1, 'mito', r)
    ls = mat('lisosom', '#3fae6a', .25, lapis=.6, sss=.4)
    for x, y, r in ((-.28, -.72, .09), (.62, -.40, .11), (-.86, .12, .08), (.02, .80, .08)): bola(r, (P.x + x, P.y + y, .77), ls, seg=28)
    rb = mat('ribosom', '#3a5fc0', .4)
    for _ in range(80):
        a, q = random.uniform(0, 2 * pi), .95 * math.sqrt(random.random()); x, y = q * cos(a), q * sin(a)
        if math.hypot(x + .12, y - .10) > .42: bola(.017, (P.x + x, P.y + y, .715), rb, seg=10)
    langit([(-1, '#c98a72'), (0, '#ffe9dc'), (1, '#ffffff')], .6); lampu((-4, -3.6, 6), 560, 1.6, '#fff0dc', (0, 0, .5)); lampu((4.4, -3.4, 3.6), 130, 3, '#dbe8ff', (0, 0, .5)); lampu((0, 4.4, 5), 200, 2, '#ffffff', (0, 0, .5)); kamera((0, -6.2, 5.1), (0, .02, .42), 50); return dict(terang=.05)

def biologi_4():
    layar('#3f8fbe', 14, 3.6, 9, 2.4); mb = bpy.data.metaballs.new('sel'); mb.resolution = .05; mb.render_resolution = .035; mb.threshold = .6
    for x, r in ((-.98, 1.36), (.98, 1.36), (-.32, .62), (.32, .62)): e = mb.elements.new(); e.co = (x, 0, 0); e.radius = r
    o = bpy.data.objects.new('sel', mb); kol.objects.link(o); o.location = (0, 0, 1.12); o.rotation_euler = (0, 0, rad(12)); sc.view_layers[0].update()
    m = mat('membran', '#ffdccb', .03, tembus=1, ior=1.09, lapis=1, benjol=.10, frek=5, jarak=.03); mb.materials.append(m); o.visible_shadow = False
    it = mat('inti', '#8a6ae0', .4, tembus=.35, sss=.3, ior=1.1); kr = [mat('kromosom', c, .35, lapis=.4) for c in ('#4b2fa3', '#d9483b', '#1f7ac0', '#e58a1f')]; O = o.matrix_world
    for s in (-1, 1):
        c = Vector((s * 1.02, 0, 0))
        for i in range(8):
            a = 2 * pi * i / 8; q = c + Vector((s * .02, .30 * cos(a), .30 * sin(a))); t = Vector((s * .20, .10 * cos(a), .10 * sin(a))); u = Vector((0, -sin(a), cos(a))) * .085
            pipa([O @ (q - t * .9 + u), O @ (q + t * .35 + u * .35), O @ (q + t * .75), O @ (q + t * .35 - u * .35), O @ (q - t * .9 - u)], .042, kr[i % 4])
        p = c + Vector((s * .48, 0, 0)); sn = mat('sentriol', '#12a5a0', .3, lapis=.4)
        for d in (Vector((0, .10, .02)), Vector((.02, 0, .10))): antara(O @ (p - d), O @ (p + d), .045, sn, tumpul=.01)
        bn = mat('benang', '#ffffff', .5, pijar=.15)
        for i in range(10): a = 2 * pi * i / 10; pipa([O @ p, O @ (c + Vector((s * .30, .22 * cos(a), .22 * sin(a)))), O @ (c + Vector((s * .16, .30 * cos(a), .30 * sin(a))))], .007, bn, sisi=2)
        for x, y, z, r in ((.15, -.55, .30, .4), (-.30, -.50, -.42, 2.0), (.40, .40, -.48, 1.0), (-.10, .50, .50, .2)): _organel(tuple(O @ (c + Vector((s * x, y, z)))), .72, 'mito', r)
    langit([(-1, '#3f7a9a'), (0, '#dff1fa'), (1, '#ffffff')], .75); lampu((-3.6, -3.6, 5), 330, 1.8, '#fff2de', (0, 0, 1)); lampu((4, -3, 3), 150, 2.6, '#d5e6ff', (0, 0, 1)); lampu((0, 3.2, 4.4), 230, 1.6, '#ffffff', (0, 0, 1.2)); kamera((-.2, -6.0, 2.5), (0, 0, 1.06), 50); return dict(terang=.1)
