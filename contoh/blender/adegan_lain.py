from kit import *
from adegan_fisika import kertas, buku

def ekonomi_cabai():
    """Cabai rawit di tampah; tumpukannya dijatuhkan dengan simulasi benda tegar."""
    m = kayu('meja', '#8f6a4a', '#5a3d28', 1.0, 'X', .7, .05)
    for i in range(9): kubus((9, .56, .1), (0, -2.0 + i * .57, -.05), m, .02)
    layar('#3f8f86', 14, 3.4, 9, .6, -1); R = 1.5; an = mat('anyam', '#d9b06a', .75, benjol=.2, frek=30, ragam=.4, gelap='#a87c3c'); an2 = mat('anyam gelap', '#c2934c', .75, ragam=.4)
    # tampah: anyaman bambu sebagai mangkuk dangkal
    z = lambda r: .10 + .26 * (r / R) ** 4
    dasar = bubut([(0, .06)] + [(R * i / 24, z(R * i / 24) - .02) for i in range(1, 25)] + [(R * i / 24, z(R * i / 24) - .05) for i in range(24, 0, -1)] + [(0, .06)], an2, seg=96)
    for k in range(-15, 16):
        d = k * .1; L = math.sqrt(max(0, (R - .02) ** 2 - d * d))
        if L < .15: continue
        for ax in (0, 1):
            n = 44; v = []; f = []
            for i in range(n + 1):
                t = -L + 2 * L * i / n; r = math.hypot(t, d); up = .010 * (1 if (round((t + 10) / .1) + k + ax) % 2 else -1) + z(r) - .006
                for s in (-.043, .043): p = (t, d + s) if ax == 0 else (d + s, t); v.append((p[0], p[1], up))
            f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; o = jala('bilah', v, f, an if ax else an2, sudut=0); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .012
    for dz, r in ((.0, .055), (.075, .045)): pipa([((R + .02) * cos(2 * pi * i / 64), (R + .02) * sin(2 * pi * i / 64), z(R) + dz) for i in range(64)], r, an, True)
    # cetakan cabai
    w = [mat('cabai merah', '#d3201a', .16, lapis=.8, ragam=.25, gelap='#a80f10', sss=.12), mat('cabai merah tua', '#b51214', .16, lapis=.8, sss=.1), mat('cabai jingga', '#ea5a1c', .18, lapis=.8, sss=.12), mat('cabai hijau', '#5d9a2c', .2, lapis=.7, sss=.1)]; tk = mat('tangkai', '#6f9a3c', .5, ragam=.4)
    def cetak(L, r, b, wm):
        v, f = [], []; n = 14; nz = 22
        for j in range(nz + 1):
            q = j / nz; rr = r * (min(1, (q / .07 + .25)) if q < .07 else (1 - ((q - .07) / .93) ** 2.3) ** .62 if q < 1 else 0) + .0015; c = Vector((b * (q ** 2) * L, 0, -L / 2 + q * L))
            for i in range(n): a = 2 * pi * i / n; v.append(c + Vector((rr * cos(a), rr * sin(a), 0)))
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(nz) for i in range(n)] + [tuple(reversed(range(n))), tuple(nz * n + i for i in range(n))]
        o = jala('cabai', v, f, wm, sudut=0); k = len(o.data.vertices); bm = bmesh.new(); bm.from_mesh(o.data); awal = len(bm.faces)
        # kelopak dan tangkai
        prof = [(r * .95, -L / 2 + .035), (r * .9, -L / 2 + .005), (r * .35, -L / 2 - .02), (r * .22, -L / 2 - .07), (r * .2, -L / 2 - .17), (r * .27, -L / 2 - .19), (0, -L / 2 - .19)]; cc = []
        for u, zz in prof: cc.append([bm.verts.new((u * cos(2 * pi * i / 10) + (.10 * ((-L / 2 - zz) / .19) ** 2 * .5 if zz < -L / 2 else 0), u * sin(2 * pi * i / 10), zz)) for i in range(10)])
        for a, b_ in zip(cc, cc[1:]):
            for i in range(10): q = bm.faces.new((a[i], b_[i], b_[(i + 1) % 10], a[(i + 1) % 10])); q.material_index = 1; q.smooth = True
        bm.normal_update(); bm.to_mesh(o.data); bm.free(); o.data.materials.append(tk); return o.data
    ck = [cetak(random.uniform(.46, .66), random.uniform(.062, .082), random.uniform(.05, .4), w[0 if i < 5 else 1 if i < 8 else 2 if i < 10 else 3]) for i in range(12)]
    for o in [o for o in kol.objects if o.name.startswith('cabai')]: bpy.data.objects.remove(o)
    sc.rigidbody_world or bpy.ops.rigidbody.world_add(); sc.rigidbody_world.collection = bpy.data.collections.new('tegar'); sc.rigidbody_world.point_cache.frame_end = 150; tg = sc.rigidbody_world.collection
    # pagar tak terlihat supaya cabai tidak tumpah
    pg = bubut([(R - .05, 0), (R + .4, 0), (R + .4, 3), (R - .05, 3), (R - .05, 0)], None, seg=48); pg.hide_render = True
    for o in (dasar, pg): tg.objects.link(o); o.rigid_body.type = 'PASSIVE'; o.rigid_body.collision_shape = 'MESH'; o.rigid_body.friction = .8
    for i in range(170):
        o = bpy.data.objects.new('cabai', random.choice(ck)); kol.objects.link(o); a, r = random.uniform(0, 2 * pi), 1.0 * math.sqrt(random.random()); o.location = (r * cos(a), r * sin(a), .55 + i * .022); o.rotation_euler = (random.uniform(1.2, 1.9), random.uniform(-.3, .3), random.uniform(0, 6.3)); tg.objects.link(o); b = o.rigid_body; b.collision_shape = 'CAPSULE'; b.friction = .75; b.linear_damping = .25; b.angular_damping = .5; b.mass = .05
    for fr in range(1, 111): sc.frame_set(fr)
    # papan harga
    kubus((.05, .05, .8), (1.02, .86, .95), kayu('tusuk', '#d9b27a', '#a87c48', 1, 'Z'), .01, (0, 0, .12)); rt = rad(-8); kubus((1.32, .05, .74), (1.02, .82, 1.62), mat('papan', '#fffaf0', .7), .03, (rad(-4), 0, rt)); t = mat('tinta', '#22222a', .8); mr = mat('merah', '#c81e1e', .7)
    f = Vector((sin(rt), -cos(rt), 0)) * -.034; teks('Cabai rawit', .20, tuple(Vector((1.02, .82, 1.79)) + Vector((sin(rt) * .034, -.034, 0))), t, (rad(86), 0, rt), .002); teks('Rp ... /kg', .26, tuple(Vector((1.02, .82, 1.50)) + Vector((sin(rt) * .034, -.036, 0))), mr, (rad(86), 0, rt), .002)
    # bawang merah dan putih di sampingnya
    bw = mat('bawang', '#9c3a55', .3, lapis=.4, ragam=.5, gelap='#6b2038'); bp = mat('bawang putih', '#f1e8d6', .5, sss=.3, ragam=.2)
    def bawang(x, y, r, mm): bubut([(0, 0), (r * .5, .02 * r), (r * .95, r * .42), (r, r * .75), (r * .8, r * 1.2), (r * .35, r * 1.55), (r * .14, r * 1.85), (r * .1, r * 2.2), (0, r * 2.22)], mm, (x, y, 0), seg=32, rot=(random.uniform(-.25, .25), random.uniform(-.25, .25), 0), sudut=0)
    for x, y, r in ((-2.35, -.9, .20), (-2.02, -1.22, .17), (-2.55, -.45, .18), (-2.0, -.72, .16), (-2.72, -1.0, .15)): bawang(x, y, r, bw)
    for x, y, r in ((2.15, -1.0, .24), (2.62, -.72, .22), (2.45, -1.32, .19)): bawang(x, y, r, bp)
    langit([(-1, '#6a5a4a'), (0, '#ffe9cc'), (1, '#e7f4ff')], .6); lampu((-3.6, -3, 5), 420, 1.6, '#fff0d6', (0, 0, .4)); lampu((3.8, -2.6, 3), 120, 2.4, '#d6e6ff', (0, 0, .5)); lampu((.5, 3.0, 4.2), 190, 1.6, '#ffffff', (0, 0, .5)); kamera((-.35, -5.9, 3.7), (.08, -.02, .62), 50, 9, (0, -.6, .5)); return dict(terang=.15)

def lain_lemari():
    """Teka-teki Pythagoras: lemari 2,4 x 0,7 m didirikan di kamar setinggi 2,45 m."""
    k = kayu('lantai', '#c99a66', '#94683d', .7, 'X', .5, .2)
    for i in range(32): kubus((14, .295, .06), (random.uniform(-.2, .2), -7.0 + i * .3, -.03), k, .006)
    dd = mat('dinding', '#8fc0c4', .95, benjol=.08, frek=30, jarak=.004); kubus((14, .1, 2.45), (0, 2.3, 1.225), dd, 0); kubus((.1, 10, 2.45), (4.4, -2.7, 1.225), dd, 0); kubus((14, 10, .14), (0, -2.2, 2.52), mat('langit-langit', '#fbfaf6', .9), .0); pt = mat('putih', '#ffffff', .6)
    kubus((14, .05, .14), (0, 2.24, .07), pt, .01); kubus((14, .06, .08), (0, 2.23, 2.41), pt, .01); kubus((.05, 10, .14), (4.34, -2.7, .07), pt, .01); kubus((.06, 10, .08), (4.33, -2.7, 2.41), pt, .01)
    # lemari: panjang 2,4, dalam 0,7, lebar 1,1; berputar pada rusuk bawahnya
    a = kayu('lemari', '#b9793f', '#7d4a24', 1.0, 'X', .42, .3); b = kayu('pintu', '#cf9254', '#91602f', 1.0, 'X', .4, .3); kn = mat('gagang', '#e0b85a', .2, logam=1); H, D, W = 2.4, .7, 1.15
    with Kumpul() as g:
        kubus((H, W, D), (H / 2, 0, D / 2), a, .012)
        for s in (-1, 1): kubus((H - .16, W / 2 - .06, .03), (H / 2, s * (W / 4 - .005), D + .008), b, .01); kubus((H - .5, W / 2 - .22, .02), (H / 2, s * (W / 4 - .005), D + .026), a, .008); antara((H * .46, s * .055, D + .06), (H * .60, s * .055, D + .06), .014, kn)
        kubus((.06, W + .05, D + .05), (H - .01, 0, D / 2), a, .012); kubus((.07, W + .02, D + .02), (.03, 0, D / 2), a, .01)
    sd = 50.0; e = induk(g.isi, (-1.0, .75, .0), (0, -rad(sd), 0))
    # garis bantu: tinggi pojok dan jarak ke langit-langit
    mr = pijar('merah', '#ff4b3e', 1.3); th = rad(sd); px = -1.0 + H * cos(th) - D * sin(th); pz = H * sin(th) + D * cos(th); y = .75 - W / 2 - .02
    ku = pijar('kuning', '#ffd23c', 1.2); antara((-1.0 , y, .0), (px, y, pz), .012, ku); 
    # lampu gantung, jendela, karpet, tanaman, alat
    kubus((1.5, .06, 1.25), (2.9, 2.24, 1.45), pt, .02); kubus((1.32, .06, 1.07), (2.9, 2.22, 1.45), pijar('kaca', '#d8f0ff', 1.5), .01); kubus((.05, .08, 1.07), (2.9, 2.20, 1.45), pt, .005); kubus((1.32, .08, .05), (2.9, 2.20, 1.45), pt, .005)
    bubut([(0, 0), (.21, 0), (.24, .04), (.26, .40), (.22, .40), (.20, .34), (0, .34)], mat('pot', '#e9e4da', .5, lapis=.3), (3.0, 1.55, 0)); dn = mat('daun', '#4f9a55', .5, lapis=.2)
    for i in range(16):
        q = 2 * pi * i / 16 * 2.4; L = random.uniform(.5, .95); v = []; 
        for j in range(9): t = j / 8; w = .075 * sin(pi * (t * .92 + .06)); p = Vector((cos(q) * L * .55 * t ** 1.3, sin(q) * L * .55 * t ** 1.3, .36 + L * (t - .30 * t * t))); n = Vector((-sin(q), cos(q), 0)) * w; v += [p - n, p + Vector((0, 0, -.012)), p + n]
        jala('daun', [x + Vector((3.0, 1.55, 0)) for x in v], [(3 * j + c, 3 * j + c + 1, 3 * j + c + 4, 3 * j + c + 3) for j in range(8) for c in (0, 1)], dn, sudut=0)
    kubus((.62, .30, .24), (2.05, .15, .12), mat('kotak alat', '#d8392f', .35, lapis=.4), .03, (0, 0, .3)); pipa([(1.88, .10, .24), (1.90, .11, .36), (2.20, .20, .36), (2.22, .21, .24)], .018, mat('hitam', '#26262c', .4)); mt = mat('logam', '#c9ced6', .3, logam=1)
    antara((1.15, -.55, .02), (1.55, -.38, .02), .016, mat('obeng', '#ffb020', .35)); antara((1.55, -.38, .02), (1.85, -.25, .02), .007, mt); bubut([(.06, 0), (.095, 0), (.095, .05), (.06, .05), (.06, 0)], mat('meteran', '#ffd24a', .35, lapis=.4), (.75, -.75, 0)); kubus((.55, .022, .003), (1.05, -.82, .012), mat('pita', '#ffe98a', .5), 0, (0, 0, .1))
    langit([(-1, '#c9b79a'), (0, '#fff6e6'), (1, '#ffffff')], .75); lampu((-2.6, -3.4, 2.1), 170, 1.8, '#fff0d8', (0, .8, 1.0)); lampu((3.6, -2.8, 1.8), 90, 2.2, '#dbe8ff', (0, .8, 1.0)); lampu((2.9, 1.9, 1.5), 40, 1.0, '#e8f6ff', (0, 0, .8)); lampu((0, -1.2, 2.38), 40, 1.6, '#ffffff', (0, .6, 0)); kamera((-3.9, -4.3, 1.52), (.12, .85, 1.20), 33); return dict(terang=.1)

def lain_matriks():
    """Satu ubin satuan dan hasilnya setelah diubah matriks."""
    layar('#5b3fb0', 14, 6, 12, 3, -.1); u = 1.0; bd = mat('kisi', '#efeaff', .6); gr = mat('garis', '#b9a8f0', .7); kubus((9, 6, .1), (1.2, .8, -.05), bd, .05)
    for i in range(-3, 6): kubus((.022, 6, .004), (i + .2, .8, .002), gr, 0)
    for j in range(-2, 4): kubus((9, .022, .004), (1.2, j, .002), gr, 0)
    for v in (((.2, -2.2), (.2, 3.8)),): kubus((.05, 6, .006), (.2, .8, .003), mat('sumbu', '#7d62d6', .6), 0)
    kubus((9, .05, .006), (1.2, 0, .003), mat('sumbu', '#7d62d6', .6), 0)
    def pelat(a, b, z, t, m):
        a, b = Vector((*a, 0)), Vector((*b, 0)); s = .035; q = [Vector((.2, 0, 0)), Vector((.2, 0, 0)) + a, Vector((.2, 0, 0)) + a + b, Vector((.2, 0, 0)) + b]; bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p + Vector((0, 0, z))) for p in q]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, vec=(0, 0, t), verts=[x for x in e['geom'] if isinstance(x, bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=s, segments=4, profile=.5, affect='EDGES'); dari_bm('pelat', bm, m, (0, 0, 0), (0, 0, 0), True, 40)
    A, B = (3, 1), (1, 2); pelat(A, B, .02, .22, mat('jingga', '#ff9a2e', .3, lapis=.6)); pelat((1, 0), (0, 1), .30, .26, mat('biru', '#2f6fe0', .28, lapis=.7))
    def panah(v, m, z):
        p = Vector((.2, 0, z)); q = p + Vector((*v, 0)); d = (q - p).normalized(); antara(p, q - d * .26, .052, m); antara(q - d * .30, q, .15, m, .004)
    panah(A, mat('merah', '#e0322e', .3, lapis=.6), .66); panah(B, mat('hijau', '#17a673', .3, lapis=.6), .66); bola(.10, (.2, 0, .66), mat('putih', '#ffffff', .3, lapis=.6))
    langit([(-1, '#5a4a9a'), (0, '#e9e2ff'), (1, '#ffffff')], .6); lampu((-4, -4, 7), 700, 2, '#fff2de', (1, 1, 0)); lampu((6, -3, 5), 260, 3, '#dfe6ff', (1, 1, 0)); lampu((1, 6, 6), 220, 2.4, '#ffffff', (1, 1, 0)); kamera((.9, -5.6, 7.6), (1.95, 1.22, .1), 50); return dict(terang=.1)

def lain_koran():
    m = kayu('meja', '#b5834f', '#7a5230', 1.0, 'X', .5, .2)
    for i in range(12): kubus((7, .39, .1), (0, -2.0 + i * .4, -.05), m, .012)
    kr = mat('kertas', '#f3efe4', .95, benjol=.15, frek=60, jarak=.003); t = mat('tinta', '#26262b', .95); ab = mat('abu', '#8b8b90', .95)
    with Kumpul() as g:
        for i in range(5): kubus((2.5, 1.75, .018), (random.uniform(-.012, .012), random.uniform(-.012, .012), .01 + i * .02), kr, .006)
        z = .1115; teks('KABAR SEKOLAH', .27, (0, .70, z), t, (0, 0, 0), .001, huruf='C:/Windows/Fonts/georgiab.ttf')
        for y, h in ((.53, .012), (.50, .004)): kubus((2.3, h, .002), (0, y, z), t, 0)
        teks('Bazar buku bekas sumbang 1.200 buku', .125, (-1.14, .40, z), t, (0, 0, 0), .001, 'LEFT', 'C:/Windows/Fonts/georgiab.ttf')
        def kolom_(x0, w, y0, n, d=.045):
            for i in range(n): l = w * (random.uniform(.9, 1) if (i + 1) % 6 else random.uniform(.4, .75)); kubus((l, .013, .0012), (x0 + l / 2, y0 - i * d, z), ab, 0)
        kolom_(-1.14, .50, .28, 23); kolom_(-.56, .50, .28, 5); kolom_(-.56, .50, -.50, 6); kolom_(.02, .50, .28, 5); kolom_(.02, .50, -.50, 6); kolom_(.64, .50, .28, 23); kubus((.006, 1.1, .001), (.58, -.24, z), ab, 0)
        # foto: tumpukan buku
        kubus((1.08, .56, .002), (-.02, -.17, z), mat('foto', '#cfe3ea', .8), 0); w = ['#d8553c', '#2f7fd0', '#f0b23a', '#3f9a5f', '#7a4fb0', '#e07a2e']
        for k, (x0, n) in enumerate(((-.42, 4), (-.10, 6), (.24, 3))):
            for i in range(n): kubus((.27 + random.uniform(-.03, .03), .062, .002), (x0 + .08 + random.uniform(-.02, .02), -.405 + i * .068, z + .002), mat('punggung', w[(i * 2 + k) % 6], .7), 0)
    induk(g.isi, (-.25, .15, 0), (0, 0, rad(9)))
    # teh dan kacamata
    kc = kaca('gelas', '#f8fdff'); o = wadah(.27, .52, .02, kc, (1.62, .75, .05), bibir=.0); tanpa_bayang(o); s = bubut([(0, .021), (.24, .021), (.2502, .04), (.2502, .40), (0, .40)], mat('teh', '#b8511a', .02, tembus=.9, ior=1.33), (1.62, .75, .05)); tanpa_bayang(s); bubut([(0, 0), (.38, 0), (.46, .03), (.45, .045), (.37, .02), (0, .02)], mat('tatakan', '#ffffff', .2, lapis=.6), (1.62, .75, .0)); pipa([(1.86, .70, .42), (2.03, .66, .40), (2.03, .66, .20), (1.86, .70, .18)], .025, kc)
    b = mat('bingkai', '#23232a', .25, lapis=.6)
    with Kumpul() as q:
        for sx in (-1, 1): pipa([(sx * .215 + .175 * cos(2 * pi * i / 24), .145 * sin(2 * pi * i / 24), .0) for i in range(24)], .016, b, True); pipa([(sx * .39, .02, 0), (sx * .42, .06, .01), (sx * .40, .40, .05), (sx * .30, .72, .02)], .014, b); bola(.165, (sx * .215, 0, 0), kaca('lensa', '#f2fbff'), (1, .82, .06), 32)
        pipa([(-.045, .03, 0), (0, .06, .01), (.045, .03, 0)], .013, b)
    induk(q.isi, (1.55, -.72, .10), (rad(-4), 0, rad(-24)))
    langit([(-1, '#8a6a4a'), (0, '#fff0dc'), (1, '#e6f3ff')], .6); lampu((-3.4, 1.8, 4.6), 330, 1.4, '#fff0d4', (0, 0, 0)); lampu((3.6, -2.8, 3.6), 120, 2.6, '#d9e7ff', (0, 0, 0)); kamera((.25, -3.6, 4.1), (.26, .02, .02), 50); return dict(terang=.1)

def lain_catatan():
    m = kayu('meja', '#a97a4e', '#6d4a2c', 1.0, 'X', .5, .2)
    for i in range(12): kubus((7, .39, .1), (0, -2.0 + i * .4, -.05), m, .012)
    s = mat('sampul', '#2f6f7a', .6, lapis=.2, benjol=.3, frek=50, jarak=.003); kr = mat('kertas', '#fbf6e8', .95); g_ = mat('garis', '#a9c4dc', .95); t = mat('tinta', '#27408a', .8)
    with Kumpul() as g:
        for sx in (-1, 1): kubus((1.16, 1.62, .03), (sx * .585, 0, .015), s, .02); lembar(lambda a, b, sx=sx: (sx * (.02 + 1.10 * a), (b - .5) * 1.54, .04 + .085 * sin(min(1, a * 1.25) * pi) ** .8 * (1 - .3 * a) + .012), 40, 2, kr, tebal=.012, sudut=0)
        zz = lambda x: .04 + .085 * sin(min(1, (abs(x) - .02) / 1.10 * 1.25) * pi) ** .8 * (1 - .3 * (abs(x) - .02) / 1.10) + .0205
        for sx in (-1, 1):
            for i in range(14): pipa([(sx * (.10 + .94 * k / 16), .58 - i * .093, zz(.10 + .94 * k / 16)) for k in range(17)], .0018, g_, jenis='POLY', sisi=1)
            for i in range(13 if sx < 0 else 7):
                x = .12; y = .60 - i * .093; ak = .92 if (i + 1) % 5 else .5
                while x < ak:
                    l = random.uniform(.05, .15); n = int(l / .008) + 4; x0 = x if sx > 0 else -(1.10 - x); pipa([(x0 + l * k / n, y - .005 + .017 * sin(k * 1.9 + i) * (1.6 if (k * 7 + i) % 9 == 0 else 1), zz(x0 + l * k / n) + .001) for k in range(n + 1)], .0028, t, jenis='NURBS', sisi=1); x += l + .035
        # foto tempel di halaman kanan
        with Kumpul() as f:
            kubus((.62, .50, .008), (0, 0, 0), mat('bingkai foto', '#ffffff', .6), .002); kubus((.55, .36, .004), (0, .035, .005), mat('langit foto', '#8fd0f2', .6), 0); kubus((.55, .12, .004), (0, -.085, .0062), mat('laut foto', '#2f93c4', .5), 0); kubus((.55, .05, .004), (0, -.125, .0072), mat('pasir', '#f0d9a0', .8), 0); silinder(.042, .002, (.16, .13, .008), mat('surya', '#ffe07a', .6), 0); jala('gunung foto', [(-.27, -.025, .0085), (-.02, -.025, .0085), (-.14, .11, .0085)], [(0, 1, 2)], mat('gunung f', '#4f8a5a', .8), halus=False)
        induk(f.isi, (.60, -.42, .125), (rad(2), rad(3), rad(-6)))
    induk(g.isi, (-.30, .05, 0), (0, 0, rad(7)))
    # tiket, pena, kamera
    with Kumpul() as h:
        kubus((.98, .42, .008), (0, 0, .004), mat('tiket', '#ffcf5a', .7), .002); kubus((.004, .42, .003), (.24, 0, .009), mat('putus', '#c98a1a', .8), 0); d = mat('tinta tiket', '#3a2a10', .8); teks('TRAIN TICKET', .085, (-.12, .12, .010), d, (0, 0, 0), .001); teks('BANDUNG  to  GARUT', .055, (-.12, .01, .010), d, (0, 0, 0), .001, huruf='C:/Windows/Fonts/segoeui.ttf'); teks('Sat 07.15', .055, (-.12, -.09, .010), d, (0, 0, 0), .001, huruf='C:/Windows/Fonts/segoeui.ttf'); teks('12A', .11, (.365, .0, .010), d, (0, 0, 0), .001)
    induk(h.isi, (1.45, -.62, .002), (0, 0, rad(-14)))
    with Kumpul() as c:
        hb = mat('badan', '#2a2c33', .5, lapis=.2, benjol=.5, frek=70, jarak=.003); lg = mat('logam', '#cfd3da', .28, logam=1); kubus((.86, .30, .44), (0, 0, .25), hb, .05); kubus((.84, .31, .12), (0, 0, .50), lg, .035); kubus((.24, .24, .09), (0, .0, .59), lg, .025); silinder(.05, .05, (.30, 0, .555), lg, .012); silinder(.065, .035, (-.28, 0, .555), hb, .012)
        for r, y0, l, mm in ((.20, -.15, .07, lg), (.18, -.22, .10, hb), (.165, -.31, .03, lg)): bubut([(r - .035, 0), (r, 0), (r, l), (r - .035, l), (r - .035, 0)], mm, (0, y0, .26), rot=(rad(90), 0, 0))
        bola(.14, (0, -.20, .26), mat('lensa', '#1d2f55', .02, lapis=1), (1, .6, 1), 40)
    induk(c.isi, (1.42, .62, 0), (0, 0, rad(-22)), 1.05); antara((.42, -1.15, .035), (1.25, -1.28, .035), .028, mat('pena', '#1f4fae', .25, lapis=.7)); antara((.42, -1.15, .035), (.30, -1.13, .02), .02, mat('ujung', '#cfd3da', .25, logam=1), .004)
    langit([(-1, '#8a6a4a'), (0, '#fff0dc'), (1, '#e6f3ff')], .6); lampu((-3.4, 1.8, 4.6), 330, 1.4, '#fff0d4', (0, 0, 0)); lampu((3.6, -2.8, 3.6), 120, 2.6, '#d9e7ff', (0, 0, 0)); kamera((.35, -3.75, 3.7), (.36, .0, .06), 50); return dict(terang=.1)

def lain_ponsel():
    m = kayu('meja', '#b98a58', '#80582f', 1.0, 'X', .5, .2)
    for i in range(7): kubus((9, .39, .1), (0, -1.4 + i * .4, -.05), m, .012)
    kubus((9, .1, 4), (0, 2.2, 1.6), mat('dinding', '#e9dcc4', .95), 0); p = mat('papan tulis', '#2c5a4b', .85, benjol=.15, frek=6, jarak=.004, ragam=.18, gelap='#234a3e'); kubus((6.4, .06, 2.7), (0, 2.12, 2.05), p, .0); k = kayu('bingkai', '#b07a48', '#7a4d2a', 1, 'X')
    for z in (.70, 3.42): kubus((6.7, .14, .13), (0, 2.10, z), k, .02)
    kp = mat('kapur', '#f4f7f2', 1, pijar=.10); teks('Phones: in or out?', .58, (0, 2.075, 2.38), kp, huruf='C:/Windows/Fonts/segoepr.ttf'); pipa([(-2.1, 2.07, 1.95), (-.7, 2.07, 1.90), (.8, 2.07, 1.96), (2.1, 2.07, 1.92)], .012, kp)
    # kotak kayu bersekat untuk ponsel
    w = kayu('kotak', '#cf9a62', '#96683a', 1, 'X', .5, .2); n = 6; W = 3.3; kubus((W, .95, .06), (0, 0, .03), w, .012)
    for y in (-.46, .46): kubus((W, .05, .46 if y > 0 else .30), (0, y, .26 if y > 0 else .18), w, .012)
    for i in range(n + 1): kubus((.045, .92, .36), (-W / 2 + .02 + i * (W - .04) / n, 0, .21), w, .01)
    cs = ['#2f6fe0', '#e0503a', '#23252c', '#f0b23a', '#17a673', '#8a5fd0']; hz = mat('hitam', '#0f1116', .12, lapis=1)
    for i in range(n):
        if i == 3: continue
        x = -W / 2 + .02 + (i + .5) * (W - .04) / n
        with Kumpul() as g:
            kubus((.40, .045, .84), (0, 0, .42), mat('kasing', cs[i], .35, lapis=.4), .022); kubus((.365, .01, .80), (0, -.022, .42), hz, .004); kubus((.33, .004, .74), (0, -.028, .42), pijar('layar', campur(cs[i], '#ffffff', .25), .55) if i in (0, 4) else hz, .002); silinder(.012, .004, (0, -.029, .77), mat('lubang', '#000000', .2), 0, (rad(90), 0, 0), 16)
        induk(g.isi, (x, .06 + random.uniform(-.03, .03), .09), (rad(-13), 0, rad(random.uniform(-3, 3))))
    # satu ponsel di luar kotak
    with Kumpul() as g: kubus((.40, .84, .045), (0, 0, .0225), mat('kasing', cs[3], .35, lapis=.4), .02); kubus((.365, .80, .008), (0, 0, .044), hz, .003); kubus((.33, .74, .003), (0, 0, .049), pijar('layar', '#ffe3a0', .7), .001); [kubus((.24, .05, .002), (0, .22 - q * .10, .051), pijar('pesan', '#ffffff', .9), 0) for q in range(3)]
    induk(g.isi, (.75, -.98, .0), (0, 0, rad(-28)))
    pl = mat('pensil', '#ffb020', .45); antara((-1.55, -1.02, .03), (-.75, -.88, .03), .024, pl, seg=6); antara((-.75, -.88, .03), (-.67, -.865, .03), .022, mat('kayu pensil', '#e9c898', .8), .004, 6); buku((-2.35, -.25, 0), (.95, .70, .15), '#2f6f7a', .25); buku((-2.33, -.22, .15), (.86, .62, .12), '#c8553d', .05); buku((2.45, -.1, 0), (.95, .70, .13), '#7a4fb0', -.2)
    langit([(-1, '#8a7a6a'), (0, '#fff4e4'), (1, '#f2f8ff')], .65); lampu((-3.6, -3.2, 4.2), 330, 1.8, '#fff0d8', (0, 0, .5)); lampu((3.8, -2.8, 3), 130, 2.6, '#d9e7ff', (0, 0, .5)); lampu((0, .6, 4.6), 110, 2.4, '#ffffff', (0, 2.2, 1.6)); kamera((.2, -5.4, 2.35), (.02, .4, 1.02), 44); return dict(terang=.1)
