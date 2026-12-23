from kit import *

def prisma(titik, z, tebal, m, tumpul=.03):
    """Lempeng dari sebuah bidang banyak, tepinya sedikit bulat."""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, y, z)) for x, y in titik]); bm.normal_update()
    if f.normal.z < 0: f.normal_flip()
    e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, tebal), verts=[v for v in e['geom'] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=tumpul, segments=3, profile=.5, affect='EDGES')
    return dari_bm('prisma', bm, m, (0, 0, 0), (0, 0, 0), True, 50)

def main_persegi():
    """Segitiga 3-4-5 dengan ubin di ketiga sisinya: 9 + 16 = 25 bisa dihitung langsung."""
    layar('#2a57c9', 16, 6.5, 12, 3, -.12); u = .5; bd = mat('papan', '#f3efe6', .6); kubus((9.4, 6.6, .12), (.45, .15, -.06), bd, .06)
    C = Vector((-.55, -.75, 0)); B = C + Vector((4 * u, 0, 0)); A = C + Vector((0, 3 * u, 0)); kt = kayu('segitiga', '#d9a566', '#a06d36', 1.3, 'X', .42, .3)
    prisma([(C.x, C.y), (B.x, B.y), (A.x, A.y)], .0, .16, kt, .02)
    def ubin(p, d, n, k, w, w2):
        m = [mat('ubin', w, .42, lapis=.35), mat('ubin tua', w2, .42, lapis=.35)]; r = math.atan2(d.y, d.x); s = k * u
        q = p + d * s / 2 + n * s / 2; kubus((s, s, .05), (q.x, q.y, .025), mat('alas', campur(w, '#1c1c28', .55), .6), .01, (0, 0, r))
        for i in range(k):
            for j in range(k):
                q = p + d * (i + .5) * u + n * (j + .5) * u; kubus((u * .93, u * .93, .17), (q.x, q.y, .115), m[(i + j) % 2], .035, (0, 0, r))
    ubin(C, Vector((1, 0, 0)), Vector((0, -1, 0)), 4, '#ff9a14', '#f58606'); ubin(C, Vector((0, 1, 0)), Vector((-1, 0, 0)), 3, '#12a56c', '#0c8f5c'); d = (A - B).normalized(); ubin(B, d, Vector((.6, .8, 0)), 5, '#2f6cff', '#2059ea')
    langit([(-1, '#4a5a9a'), (0, '#e6ecff'), (1, '#ffffff')], .6); lampu((-4, -4, 7), 720, 2, '#fff2de', (.3, .2, 0)); lampu((6, -3, 5), 260, 3, '#dfe6ff', (.3, .2, 0)); lampu((1, 6, 6), 220, 2.4, '#ffffff', (.3, .2, 0))
    kamera((-.45, -6.3, 7.5), (.30, -.44, .1), 48); return dict(terang=.0)

def main_geser():
    """Empat segitiga kayu di dalam baki persegi; satu sedang diangkat."""
    layar('#c8563f', 16, 6.5, 12, 3, -.12); a, b, u = 3, 5, .47; n = (a + b) * u; k = kayu('baki', '#c08a52', '#855a2d', 1.0, 'X', .45, .25); mj = kayu('meja', '#e3c49a', '#bf9560', .8, 'X', .55, .15)
    for i in range(12): kubus((12, .74, .12), (0, -3.6 + i * .755, -.06), mj, .015)
    x0, y0 = -n / 2, -n / 2; kubus((n + .3, n + .3, .08), (0, 0, .04), k, .02); kubus((n, n, .012), (0, 0, .086), mat('kain', '#ffc14d', .95, benjol=.3, frek=90, jarak=.003), 0)
    for s in (-1, 1): kubus((n + .44, .20, .36), (0, s * (n / 2 + .11), .18), k, .03); kubus((.20, n + .10, .36), (s * (n / 2 + .11), 0, .18), k, .03)
    g = .012; bl = [mat('biru', '#2f6fe8', .34, lapis=.5), mat('biru muda', '#4a86f5', .34, lapis=.5)]; q = lambda x, y: (x0 + x * u, y0 + y * u); N = a + b
    keping = [[(0, 0), (a, 0), (0, b)], [(N, N), (b, N), (N, a)], [(0, N), (0, b), (b, N)], [(N, 0), (N, a), (a, 0)]]
    for i, t in enumerate(keping):
        c = Vector((sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3)); t = [(p[0] + (c.x - p[0]) * g, p[1] + (c.y - p[1]) * g) for p in t]
        if i != 3: prisma([q(*p) for p in t], .095, .20, bl[i % 2], .022); continue
        o = [Vector(q(*p)) for p in t]; m = sum(o, Vector((0, 0))) / 3; e = prisma([(p.x - m.x, p.y - m.y) for p in o], -.1, .20, bl[1], .022); e.location = (m.x + .34, m.y - .20, .66); e.rotation_euler = (rad(9), rad(-13), rad(7))
    langit([(-1, '#9a5a4a'), (0, '#fff0e2'), (1, '#ffffff')], .6); lampu((-4, -4, 7), 640, 1.6, '#fff2de', (0, 0, 0)); lampu((6, -3, 5), 230, 3, '#dfe6ff', (0, 0, 0)); lampu((1, 6, 6), 190, 2.4, '#ffffff', (0, 0, 0))
    kamera((-.9, -6.2, 6.5), (.12, -.16, .1), 47); return dict(terang=.05)

def main_redaktur():
    """Naskah berita di meja redaktur: kalimat yang dibuang dicoret merah."""
    m = kayu('meja', '#8a5f3c', '#573922', 1.0, 'X', .5, .2)
    for i in range(12): kubus((8, .39, .1), (0, -2.0 + i * .4, -.05), m, .012)
    kr = mat('kertas', '#fbf8ef', .95, benjol=.12, frek=60, jarak=.002); t = mat('tinta', '#2a2a31', .95); ab = mat('abu', '#85858c', .95); mr = mat('merah', '#e0322e', .7); hj = mat('hijau', '#179a5f', .7)
    for i, (dx, dy, r) in enumerate(((-.10, .06, 7), (.07, .02, -3))): kubus((2.5, 3.1, .010), (-.35 + dx, .02 + dy, .006 + i * .011), kr, .004, (0, 0, rad(r + 5)))
    with Kumpul() as g:
        kubus((2.5, 3.1, .012), (0, 0, .034), kr, .004); z = .0415; teks('NASKAH BERITA', .19, (-1.04, 1.26, z), t, (0, 0, 0), .001, 'LEFT', 'C:/Windows/Fonts/georgiab.ttf'); kubus((2.1, .008, .002), (0, 1.09, z), t, 0)
        y = .88
        for blok, n in enumerate((2, 2, 1, 3, 2)):
            dibuang = blok in (1, 4)
            for i in range(n):
                w = 1.72 if i < n - 1 or n == 1 else random.uniform(.75, 1.3); x = -.78
                while x < -.78 + w - .06:
                    l = min(random.uniform(.10, .30), -.78 + w - x); kubus((l, .046, .0014), (x + l / 2, y, z), ab, 0); x += l + .045
                if dibuang: pipa([(-.80 + (w + .06) * k / 10, y + .010 * sin(k * 2.1), z + .006) for k in range(11)], .0075, mr)
                y -= .125
            if not dibuang: pipa([(-1.08, y + .19, z + .006), (-1.02, y + .13, z + .006), (-.90, y + .27, z + .006)], .014, hj, jenis='POLY')
            else: [pipa([(-1.07 + s * .15, y + .13, z + .006), (-.92 - s * .15, y + .27, z + .006)], .014, mr, jenis='POLY') for s in (0, 1)]
            y -= .115
    induk(g.isi, (-.35, .02, 0), (0, 0, rad(5)))
    # pensil merah, penghapus, cap, kopi
    pl = mat('cat merah', '#d92d2a', .3, lapis=.6); p, q = Vector((1.05, -1.18, .07)), Vector((1.72, .28, .07)); d = (q - p).normalized(); antara(p, q, .062, pl, seg=6); antara(p, p - d * .17, .060, mat('kayu pensil', '#e8c592', .8), .018, 6); antara(p - d * .165, p - d * .215, .019, mr, .003, 12); antara(q, q + d * .10, .066, mat('logam', '#d8dbe0', .25, logam=1)); antara(q + d * .10, q + d * .22, .060, mat('penghapus', '#f08fa0', .8))
    kubus((.42, .24, .15), (1.62, -.98, .075), mat('penghapus putih', '#f4f4f6', .8), .035, (0, 0, .5)); kubus((.25, .245, .155), (1.55, -1.02, .078), mat('selongsong', '#2f6fe0', .5), .01, (0, 0, .5))
    ck = mat('cangkir', '#f4f1ea', .22, lapis=.8); c = (1.72, 1.02, 0); wadah(.36, .50, .035, ck, c, bulat=.09); silinder(.32, .02, (1.72, 1.02, .42), mat('kopi', '#3a1f10', .08, lapis=1), .002); pipa([(2.06, 1.02, .40), (2.24, 1.02, .38), (2.26, 1.02, .20), (2.05, 1.02, .13)], .035, ck)
    langit([(-1, '#6a4a34'), (0, '#fff0dc'), (1, '#e6f3ff')], .6); lampu((-3.4, 1.8, 4.6), 330, 1.4, '#fff0d4', (0, 0, 0)); lampu((3.6, -2.8, 3.6), 120, 2.6, '#d9e7ff', (0, 0, 0)); kamera((.30, -3.7, 4.5), (.30, -.02, .02), 48); return dict(terang=.1)
