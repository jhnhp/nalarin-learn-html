from kit import *
from adegan_fisika import lilin, kertas, buku

SENG = lambda: mat('seng', '#b9c4d2', .34, logam=1, benjol=.25, frek=26, jarak=.004, ragam=.35, gelap='#8a97a8')
TEMBAGA = lambda: mat('tembaga', '#e58d58', .36, logam=1, benjol=.18, frek=20, jarak=.004, ragam=.35, gelap='#b05d33')
KAIN = lambda: mat('kain', '#e9dcc0', .75, benjol=1, frek=90, jarak=.006, ragam=.3, lapis=.35)
def meja(m, y0=-1.6, n=9, l=6, t=.09, w=.4, z=0):
    for i in range(n): kubus((l, w * .985, t), (random.uniform(-.1, .1), y0 + i * w, z - t / 2), m, .01)

def kimia_baterai():
    layar('#f2b45a', 30, 5.5, 14, 4)
    a0, a1 = rad(-52), rad(232)   # bagian depan dibuka
    def tubuh():
        with Kumpul() as g:
            z = mat('seng', '#aebccd', .32, logam=1, benjol=.12, frek=14, jarak=.01); k = mat('kulit', '#1f58c9', .32, lapis=.7); p = mat('pita', '#ffd24a', .3, lapis=.6); h = mat('campuran', '#2c2c30', .62, benjol=1, frek=26, jarak=.05, ragam=.9, gelap='#101012'); q = mat('pasta', '#d8d3c4', .7, benjol=.4, frek=20)
            c = mat('karbon', '#4a4c55', .38, benjol=.15, frek=30, ragam=.4, gelap='#33353c'); e = mat('kuningan', '#e0b660', .2, logam=1); s = mat('segel', '#8a5a36', .6)
            H = 3.3
            bubut([(1.0, .12), (1.045, .12), (1.045, 2.35), (1.0, 2.35), (1.0, .12)], k, a0=a0, a1=a1, sudut=30); bubut([(1.0, 2.35), (1.045, 2.35), (1.045, H - .02), (1.0, H - .02), (1.0, 2.35)], p, a0=a0, a1=a1, sudut=30)
            bubut([(0, 0), (1.0, 0), (1.0, H), (.90, H), (.90, .1), (0, .1), (0, 0)], z, a0=a0, a1=a1, sudut=30)
            bubut([(0, .1), (.90, .1), (.90, H - .42), (.83, H - .42), (.83, .19), (0, .19), (0, .1)], q, a0=a0, a1=a1, sudut=30)
            bubut([(0, .19), (.83, .19), (.83, H - .5), (0, H - .5), (0, .19)], h, a0=a0, a1=a1, sudut=30)
            bubut([(0, H - .28), (.90, H - .28), (.90, H - .12), (0, H - .12), (0, H - .28)], s, a0=a0, a1=a1, sudut=30)
            silinder(.2, H - .36, (0, 0, .32), c, .02); bubut([(0, H - .06), (.22, H - .06), (.24, H - .04), (.24, H + .1), (.2, H + .15), (0, H + .15)], e)
        return g.isi
    induk(tubuh(), (-.25, 0, 0), (0, 0, 0))
    with Kumpul() as u:   # baterai utuh rebah
        H = 3.3; k = mat('kulit', '#1f58c9', .3, lapis=.7); p = mat('pita', '#ffd24a', .3, lapis=.6); e = mat('kuningan', '#e0b660', .2, logam=1); z = mat('seng', '#aebccd', .3, logam=1)
        bubut([(0, .02), (.98, .02), (1.045, .08), (1.045, 2.35), (0, 2.35)], k); bubut([(0, 2.35), (1.045, 2.35), (1.045, H - .06), (.98, H), (0, H)], p); bubut([(0, 0), (.86, 0), (.86, .03), (0, .03)], z); bubut([(0, H), (.8, H), (.8, H + .02), (.24, H + .03), (.24, H + .14), (.2, H + .17), (0, H + .17)], e)
        t = mat('putih', '#ffffff', .5)
    induk(u.isi, (1.95, -.55, 1.05), (pi / 2, 0, rad(116)))
    # lampu senter kecil menyala, dihubungkan kabel
    kb = mat('kabel merah', '#d8392f', .35, lapis=.4); kh = mat('kabel hitam', '#26262c', .35, lapis=.4); lx, ly = -4.35, .3
    bubut([(0, 0), (.62, 0), (.66, .05), (.6, .22), (.36, .3), (.36, .55), (.33, .6), (0, .6)], kayu('dudukan', '#c98d53', '#8a5a30', arah='X'), (lx, ly, 0)); bubut([(0, .58), (.27, .58), (.27, .86), (0, .86)], mat('ulir', '#d9c48a', .3, logam=1), (lx, ly, 0))
    o = bubut([(.2, .84), (.22, .95), (.42, 1.25), (.5, 1.55), (.42, 1.86), (.2, 2.04), (0, 2.08)], kaca('bohlam', '#fff6dc'), (lx, ly, 0)); tanpa_bayang(o); pijar_ = pijar('kawat', '#ffcf6e', 40)
    pipa([(lx - .16, ly, 1.3), (lx - .08, ly, 1.5), (lx, ly, 1.38), (lx + .08, ly, 1.5), (lx + .16, ly, 1.3)], .022, pijar_); titik((lx, ly - .05, 1.45), 90, '#ffcb74', .12)
    for s in (-1, 1): antara((lx + s * .07, ly, .86), (lx + s * .16, ly, 1.3), .012, mat('tiang', '#888888', .4, logam=1))
    pipa([(-.25, -.02, 3.44), (-.4, -.05, 4.05), (-1.6, -.1, 4.3), (-2.9, .1, 3.1), (-3.1, .2, 1.4), (-3.5, .3, .62), (-4.05, .3, .66)], .055, kb)
    pipa([(-1.24, -.4, .10), (-1.7, -.8, .06), (-2.6, -1.0, .06), (-3.4, -.6, .08), (-4.0, -.1, .12), (-4.1, .1, .3)], .055, kh)
    langit([(-1, '#c98a3a'), (0, '#ffe6bd'), (1, '#ffffff')], .55); lampu((-5, -6, 8), 1150, 3, '#fff2dc', (0, 0, 1.4)); lampu((6, -5, 5), 420, 4, '#dfeaff', (1, 0, 1.5)); lampu((1, 3.5, 7), 260, 3, '#ffffff', (0, 0, 2)); lampu((.2, -7, 2.2), 170, 3, '#ffffff', (-.2, 0, 1.6))
    kamera((.4, -13.6, 5.0), (.05, .3, 1.78), 50)

def kimia_1():
    m = kayu('meja', '#b07a48', '#6d4527', 1.2, 'X', .5); meja(m); layar('#7a4a3a', 12, 2.2, 6, .4, -.8)
    kn = mat('kuningan', '#e0ac4a', .2, logam=1, benjol=.1, frek=10); b = mat('besi', '#6f747e', .42, logam=1, benjol=.4, frek=22, jarak=.006, ragam=.6); k = kayu('penyangga', '#8d5b34', '#573419', 1, 'Z')
    for x in (-1.25, 1.25): kubus((.26, .62, .1), (x, .2, .05), k, .02); kubus((.15, .15, 1.55), (x, .2, .85), k, .02); bola(.1, (x, .2, 1.7), k)
    antara((-1.42, .2, 1.45), (1.42, .2, 1.45), .045, b)
    for i, x in enumerate((-.62, -.05, .55)):
        t = .72 + .12 * (i % 2); pipa([(x, .2 + .0, 1.32)] + [(x, .2 + .085 * sin(a), 1.44 + .085 * cos(a)) for a in [rad(-150 + 300 * q / 12) for q in range(13)]], .02, kn)
        pipa([(x, .13, 1.40), (x, .16, 1.3), (x, .2, 1.45 - t * .55), (x, .2, 1.45 - t), (x, .13, 1.45 - t - .12), (x, .02, 1.45 - t - .10), (x, -.03, 1.45 - t + .03)], .02, kn, ujung=lambda q: 1 if q < .9 else .55)
    antara((-1.05, -.62, .035), (.25, -.80, .035), .035, b); pipa([(.62, -.72, .022), (.78, -.70, .022), (1.0, -.66, .022), (1.18, -.66, .022), (1.27, -.75, .022), (1.21, -.86, .022), (1.1, -.86, .022)], .022, kn); 
    lilin((1.75, .1, 0), .42, 6); g = lilin((-1.95, .45, 0), .28, 5)
    kertas((-1.55, -.55, .002), (.62, .82), .28, baris=10); buku((1.75, -.45, 0), (.62, .46, .12), '#2f5d50', -.35); buku((1.73, -.43, .12), (.55, .4, .09), '#8a3a2c', -.1)
    langit([(-1, '#3a2a20'), (0, '#7a6552'), (1, '#c9dde6')], .4); lampu((-3, -2.6, 3.8), 230, 1.3, '#ffe0b4', (0, 0, .7)); lampu((3.2, -2.4, 2.6), 60, 2, '#b8d4f8', (0, 0, .7)); lampu((0, 1.4, 3.4), 70, 1, '#ffe9cc', (0, 1.6, .6)); kamera((-.55, -4.7, 1.95), (.02, .1, .76), 50, 5.6, (0, .0, .9)); return dict(terang=.25)

def kimia_2():
    layar('#2f7f86', 12, 3.2, 8, 2); r = 1.0
    def keping(z, m, t, miring): return bubut(tab(r, t, .025), m, (0, 0, z), rot=miring, seg=128)
    R1 = (rad(-9), rad(7), 0); keping(.42, TEMBAGA(), .15, R1)
    kn = KAIN(); v = lambda a, b: ((a) , 0, 0); n = 96
    vv, ff = [(0, 0, 0)], []
    for j in range(1, 25):
        for i in range(n): a = 2 * pi * i / n; q = j / 24 * r * 1.0 * (1 + .012 * sin(a * 23)); vv.append((q * cos(a), q * sin(a), .045 * (j / 24) ** 3 * sin(a * 5 + 1) + .018 * noise.noise(Vector((q * cos(a) * 3, q * sin(a) * 3, 2)))))
    for i in range(n): ff.append((0, 1 + i, 1 + (i + 1) % n))
    for j in range(23):
        for i in range(n): a = 1 + j * n + i; b = 1 + j * n + (i + 1) % n; ff.append((a, a + n, b + n, b))
    o = jala('kain', vv, ff, kn, (0, 0, 1.36), R1, sudut=0); s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = .10; b = o.modifiers.new('b', 'BEVEL'); b.width = .03; b.segments = 3; b.limit_method = 'ANGLE'
    keping(2.12, SENG(), .15, R1)
    ar = mat('tetes', '#cfeaff', .0, tembus=1, ior=1.33)
    for i in range(9):
        a = rad(200 + i * 19 + random.uniform(-5, 5)); d = random.uniform(.93, 1.02); z = 1.36 - .10 - random.uniform(.02, .30) * (i % 3 == 0); tanpa_bayang(bola(random.uniform(.028, .05), (d * cos(a), d * sin(a), z - .03), ar, (1, 1, 1.25), 24))
    langit([(-1, '#1f5a60'), (0, '#cfe9ea'), (1, '#ffffff')], .6); lampu((-3, -3.4, 5), 300, 1.6, '#fff0da', (0, 0, 1.2)); lampu((3.6, -2.6, 2.8), 110, 2.6, '#cfe4ff', (0, 0, 1.2)); lampu((.6, 2.6, 4.2), 120, 1.2, '#ffffff', (0, 0, 1.6)); lampu((0, -4, .6), 40, 2, '#ffffff', (0, 0, 1)); lampu((1.6, 2.4, 1.1), 60, 1.4, '#ffe9d2', (0, 0, .5)); lampu((-2.4, 1.6, 1.0), 45, 1.2, '#ffe9d2', (0, 0, .5)); kamera((-.5, -6.0, 3.3), (0, 0, 1.24), 50, 8, (0, -.6, 1.4)); return dict(terang=.25)

def kimia_3():
    m = kayu('meja', '#b98352', '#7a4e2c', 1.1, 'X', .5); meja(m); layar('#3b4f86', 12, 2.6, 6, .4, -.8); k = kayu('kayu', '#7d4a2a', '#4a2915', 1.4, 'X', .35, .4)
    bubut([(0, 0), (.62, 0), (.66, .03), (.66, .09), (.6, .13), (.52, .15), (0, .15)], k); z = .15; r = .40; a, b, c = SENG(), KAIN(), TEMBAGA(); n = 11
    for i in range(n):
        for mm, t, rr in ((c, .034, r), (a, .034, r), (b, .036, r * .985)):
            if i == n - 1 and mm is b: continue
            bubut(tab(rr, t, .007), mm, (random.uniform(-.008, .008), random.uniform(-.008, .008), z), seg=72); z += t
    bubut([(0, z), (.5, z), (.56, z + .03), (.56, z + .08), (.48, z + .12), (.2, z + .15), (.12, z + .21), (.14, z + .27), (.08, z + .33), (0, z + .34)], k)
    kc = kaca('batang', '#eefaf6')
    for i in range(4): t = rad(45 + 90 * i); tanpa_bayang(antara((.49 * cos(t), .49 * sin(t), .1), (.49 * cos(t), .49 * sin(t), z + .09), .034, kc))
    kb = mat('kawat', '#c9824f', .3, logam=1); pipa([(-.38, -.05, .165), (-.62, -.2, .17), (-.95, -.45, .05), (-1.35, -.62, .02), (-1.62, -.60, .10), (-1.68, -.58, .16)], .014, kb); pipa([(.36, -.05, z - .01), (.62, -.12, z + .02), (1.05, -.3, .95), (1.28, -.5, .42), (1.45, -.62, .22), (1.55, -.62, .15)], .014, kb)
    for x in (-1.72, 1.62):
        o = bubut([(0, 0), (.13, 0), (.2, .05), (.235, .16), (.222, .16), (.188, .058), (.12, .014), (0, .014)], kc, (x, -.6, 0)); tanpa_bayang(o); bubut([(0, .0145), (.12, .0145), (.189, .058), (.213, .118), (0, .118)], mat('air garam', '#bfe3ee', .02, tembus=.9, ior=1.33), (x, -.6, 0))
    kertas((-1.2, .55, .002), (.6, .8), .4); buku((1.35, .65, 0), (.62, .46, .12), '#8a3a2c', -.3)
    langit([(-1, '#2a2430'), (0, '#8a8fa8'), (1, '#dfe8f6')], .45); lampu((-3, -2.8, 3.6), 220, 1.2, '#ffe2ba', (0, 0, .8)); lampu((3, -2.4, 2.4), 90, 2, '#bcd6fb', (0, 0, .8)); lampu((.3, 1.7, 3.4), 90, 1, '#fff4e4', (0, 1.8, .6)); kamera((-.5, -5.7, 2.15), (0, 0, .80), 50, 5.6, (0, -.3, .9)); return dict(terang=.3)

def gelas_kimia(x, y, w, tinggi=.95, r=.46, isi=.62):
    kc = kaca('gelas', '#f6fbff'); o = wadah(r, tinggi, .022, kc, (x, y, 0), bibir=.03); tanpa_bayang(o); a = mat('larutan', w[0], .02, tembus=w[1], ior=1.33); s = bubut([(0, .0225), (r - .045, .0225), (r - .0222, .045), (r - .0218, isi), (0, isi)], a, (x, y, 0)); tanpa_bayang(s)
    t = mat('garis', '#ffffff', .6, pijar=.4)
    return s
def kimia_4():
    m = kayu('meja', '#c08a58', '#80522f', 1.0, 'X', .5); meja(m); layar('#5b4a8f', 12, 2.6, 6, .4, -.8)
    gelas_kimia(-.72, 0, ('#eef6f8', .97)); gelas_kimia(.72, 0, ('#2f8fe6', .80)); kubus((.36, .035, 1.02), (-.86, .02, .62), SENG(), .008); kubus((.36, .035, 1.02), (.86, .02, .62), TEMBAGA(), .008)
    # jembatan garam
    kc = kaca('jembatan', '#fbfaf2'); j = [(-.42, -.02, .24), (-.42, -.02, .7), (-.42, -.02, .98), (-.3, -.02, 1.2), (0, -.02, 1.25), (.3, -.02, 1.2), (.42, -.02, .98), (.42, -.02, .7), (.42, -.02, .24)]; pipa(j, .062, mat('gel', '#f3ecd8', .25, sss=.4, tembus=.35)); 
    kp = mat('kapas', '#ffffff', .95, sss=.4)
    for x in (-.42, .42): bola(.066, (x, -.02, .23), kp, seg=20, goyang=.2)
    # voltmeter
    b = mat('badan', '#23262f', .4, lapis=.3); kubus((1.16, .42, .92), (0, .92, .46 + 1.0), b, .07); kubus((.9, .3, 1.0), (0, .95, .5), kayu('balok', '#a9713f', '#6d4324', 1, 'X'), .02); kubus((.94, .02, .52), (0, .705, 1.58), mat('muka', '#fbf6e6', .6), .01); t = mat('tinta', '#22222a', .7)
    c = Vector((0, .69, 1.40))
    for i in range(21):
        a = rad(150 - 6 * i); l = .05 if i % 5 == 0 else .028; antara(c + Vector((cos(a) * .32, 0, sin(a) * .32)), c + Vector((cos(a) * (.32 + l), 0, sin(a) * (.32 + l))), .004 if i % 5 else .006, t, seg=8)
    a = rad(62); antara(c + Vector((0, -.006, 0)), c + Vector((cos(a) * .33, -.006, sin(a) * .33)), .006, mat('jarum', '#d8392f', .4), seg=12); silinder(.03, .02, tuple(c + Vector((0, .0, 0))), t, .004, (pi / 2, 0, 0)); teks('V', .12, tuple(c + Vector((0, -.004, .13))), t)
    mr, ht = mat('merah', '#d8392f', .35, lapis=.5), mat('hitam', '#1b1b20', .35, lapis=.5)
    for x, mm in ((-.33, ht), (.33, mr)): silinder(.05, .06, (x, .70, 1.17), mm, .01, (pi / 2, 0, 0)); 
    pipa([(-.33, .62, 1.17), (-.36, .45, 1.14), (-.62, .25, 1.35), (-.86, .1, 1.42), (-.88, .02, 1.2), (-.86, .02, 1.10)], .018, ht); pipa([(.33, .62, 1.17), (.36, .45, 1.14), (.62, .25, 1.35), (.86, .1, 1.42), (.88, .02, 1.2), (.86, .02, 1.10)], .018, mr)
    for x, mm in ((-.86, ht), (.86, mr)): kubus((.12, .10, .14), (x, .02, 1.12), mm, .02)
    langit([(-1, '#2a2430'), (0, '#a8a4c0'), (1, '#eef2fb')], .6); lampu((-3, -2.6, 3.6), 190, 1.4, '#fff0d8', (0, 0, .7)); lampu((3, -2.2, 2.6), 100, 2, '#cfe0ff', (0, 0, .7)); lampu((0, 1.7, 3.4), 90, 1.2, '#ffffff', (0, 1.9, .8)); kamera((-.35, -4.9, 1.95), (0, .1, .83), 50, 8, (0, 0, .8)); return dict(terang=.25)
