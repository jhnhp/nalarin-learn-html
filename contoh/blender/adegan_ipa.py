from kit import *
from adegan_fisika import cemara, lilin, kertas, buku, pohon

SENJA = [(-1, '#2a2350'), (-.02, '#ff9e5e'), (.04, '#f7836a'), (.13, '#b35b86'), (.28, '#5a4390'), (.5, '#2a2a6b'), (1, '#141a44')]
def ipa_bulan():
    # Bulan yang sama pada enam malam: arah cahaya dihitung dari umur Bulan
    kam = Vector((0, -26, 4.4)); n = 6; umur = [3.2, 5.4, 7.4, 9.6, 12.0, 14.7]
    for i, h in enumerate(umur):
        x = 16.6 - 33.2 * i / (n - 1); p = Vector((x, 40, 11.2 + 5.0 * sin(pi * (i + .25) / (n - .5)))); f = 2 * pi * h / 29.53; ke = (kam - p).normalized(); kanan = Vector((1, 0, -.35)).normalized()
        L = (kanan * sin(f) - ke * cos(f)); bola(2.25, tuple(p), bulan_bahan('bulan', L, 2.2, .06, .16, 2.25, .10), seg=128)
    # sawah bertingkat: airnya memantulkan langit senja
    air = mat('air sawah', '#8d7fb8', .03, logam=1); tn = mat('padi', '#2c4a34', .95, benjol=1, frek=9, jarak=.1, ragam=.6); pm = mat('pematang', '#1c2029', .95, ragam=.5)
    def tepi(k, x): return -9 + k * 5.0 + 2.0 * sin(x * .11 + k * 1.1) + .9 * sin(x * .27 + k * 2.3)
    for k in range(9):
        z = -2.4 + k * .20; N = 120; xs = [-44 + 88 * i / N for i in range(N + 1)]
        v = [(x, tepi(k, x), z) for x in xs] + [(x, tepi(k + 1, x) + .6, z) for x in xs]; f = [(i, i + 1, N + 2 + i, N + 1 + i) for i in range(N)]; jala('petak', v, f, air, sudut=0)
        pipa([(x, tepi(k, x), z + .02) for x in xs[::2]], .15, pm)
        for x0 in range(-36, 40, 9):
            if random.random() < .5: q = x0 + random.uniform(-3, 3); pipa([(q + d * .3, tepi(k, q) + d * (tepi(k + 1, q) - tepi(k, q)) , z + .02) for d in (0, .5, 1)], .10, pm)
        bm = bmesh.new()
        for _ in range(900):
            x = random.uniform(-32, 32); a, b = tepi(k, x) + .5, tepi(k + 1, x) - .2
            if noise.noise(Vector((x * .10, k * 5, 0))) < .06: continue
            y = random.uniform(a, b); t = random.uniform(.3, .62)
            for j in range(5):
                w = random.uniform(0, 2 * pi); d = Vector((cos(w), sin(w), 0)); q = [bm.verts.new(Vector((x, y, z)) + d * o + Vector((0, 0, h))) for o, h in ((.0, 0), (.06, 0), (.16, t))]; bm.faces.new(q)
        dari_bm('padi', bm, tn, (0, 0, 0), (0, 0, 0), False)
    g = mat('gunung', '#4a3f78', 1, pijar=.10); g2 = mat('gunung depan', '#232c4e', 1, pijar=.03)
    lembar(lambda a, b: ((a - .5) * 150, 62, -3 + b * (4.2 + 8.6 * math.exp(-((a - .30) * 8) ** 2) + 5.4 * math.exp(-((a - .69) * 7) ** 2) + .8 * noise.noise(Vector((a * 14, 0, 3))))), 240, 1, g); lembar(lambda a, b: ((a - .5) * 130, 42, -3 + b * (3.4 + 1.5 * noise.noise(Vector((a * 9, 2, 0))) + .7 * noise.noise(Vector((a * 40, 5, 0))) + .35 * noise.noise(Vector((a * 150, 5, 0))))), 500, 1, g2)
    s = mat('siluet', '#12182e', 1)
    def kelapa(x, y, t, l=1):
        pipa([(x, y, -3), (x + .15 * l, y, t * .4), (x + .7 * l, y, t)], .15, s, ujung=lambda q: 1.2 - .6 * q)
        for i in range(12):
            a = 2 * pi * i / 12 + .3; r = random.uniform(1.8, 2.4); j = [Vector((x + .7 * l + r * q * cos(a), y + r * q * sin(a), t + .75 * sin(q * 2.0) - 1.25 * q * q)) for q in [k / 9 for k in range(10)]]; v = []
            for q, p in enumerate(j): w = .26 * sin(pi * min(1, (q + .6) / 9.6)); v += [p + Vector((-sin(a) * w, cos(a) * w, -w * .7)), p, p + Vector((sin(a) * w, -cos(a) * w, -w * .7))]
            jala('daun', v, [(3 * q + k, 3 * q + k + 1, 3 * q + k + 4, 3 * q + k + 3) for q in range(9) for k in range(2)], s, halus=False)
    kelapa(-11.0, 6, 7.6); kelapa(-13.4, 9, 6.0, -1); kelapa(15.6, 14, 6.4, -1)
    with Kumpul() as r:
        kubus((3.4, 2.4, 1.7), (0, 0, .85), s, .02); jala('atap', [(-2.3, -1.7, 1.6), (2.3, -1.7, 1.6), (2.3, 1.7, 1.6), (-2.3, 1.7, 1.6), (-1.1, 0, 3.0), (1.1, 0, 3.0)], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], s, halus=False); kubus((.6, .1, .7), (-.2, -1.24, .95), pijar('lampu rumah', '#ffc46b', 6), .01)
    induk(r.isi, (11.6, 12, -1.7))
    L = [(-1, '#ff9e5e'), (-.02, '#ffa565'), (.03, '#fb8a68'), (.09, '#d9688a'), (.16, '#9a4f95'), (.26, '#5a4390'), (.5, '#2a2a6b'), (1, '#141a44')]; langit(L, 1.0, (L, 1.0)); bintang(160, 300, .42, 2.5); kamera(tuple(kam), (0, 40, 6.6), 50); return dict(terang=.15)

def kolom(x, y, z, t, r, m):
    v, f = [], []; n = 80; nz = 14
    for j in range(nz + 1):
        q = j / nz; rr = r * (1 - .17 * q ** 1.3)
        for i in range(n): a = 2 * pi * i / n; k = rr * (1 - .055 * abs(sin(a * 10)) ** .8 * 1.0); v.append((x + k * cos(a), y + k * sin(a), z + t * q))
    for j in range(nz):
        for i in range(n): a = j * n + i; b = j * n + (i + 1) % n; f.append((a, b, b + n, a + n))
    jala('kolom', v, f, m, sudut=30); bubut([(0, z + t), (r * .86, z + t), (r * 1.15, z + t + .18), (r * 1.15, z + t + .22), (0, z + t + .22)], m, (x, y, 0)); kubus((r * 2.5, r * 2.5, .18), (x, y, z + t + .31), m, .02)
def ipa_1():
    m = mat('marmer', '#f3e7d2', .62, benjol=.25, frek=6, jarak=.02, ragam=.14, gelap='#dccbb0'); w, d, z = 5.0, 8.2, 0
    for i in range(3): kubus((2 * (w - i * .38), 2 * (d - i * .38), .38), (0, 0, .19 + i * .38), m, .03)
    z = 1.14; t = 5.2
    for i in range(6):
        for y in (-7.0, 7.0): kolom(-4 + 1.6 * i * 1.0, y, z, t, .46, m)
    for j in range(1, 7):
        for x in (-4, 4): kolom(x, -7 + 2.0 * j, z, t, .46, m)
    zt = z + t + .4; kubus((9.2, 15.2, .62), (0, 0, zt + .31), m, .03); 
    for i in range(23): kubus((.24, .06, .5), (-4.4 + i * .4, -7.62, zt + .92), m, .01)
    kubus((9.3, 15.3, .56), (0, 0, zt + .90), m, .02); kubus((10.0, 16.0, .18), (0, 0, zt + 1.26), m, .03)
    a = zt + 1.35; p = mat('atap', '#c9744d', .75, ragam=.5); v = [(-5.0, -7.9, a), (5.0, -7.9, a), (0, -7.9, a + 1.75)]; v2 = [(x, 7.9, zz) for x, y, zz in v]; jala('atap', v + v2, [(0, 1, 2), (4, 3, 5), (0, 2, 5, 3), (1, 4, 5, 2)], p, halus=False)
    v = [(-4.7, -7.94, a + .04), (4.7, -7.94, a + .04), (0, -7.94, a + 1.60)]; jala('tympanon', v, [(0, 1, 2)], m, halus=False)
    for s in (-1, 1): antara((s * 5.05, -8.0, a + .02), (0, -8.0, a + 1.80), .12, m)
    kubus((6, 11, t), (0, 1, z + t / 2), mat('bilik', '#c99a72', .8), .02)
    b = mat('bukit', '#a99a62', .95, benjol=1, frek=1.2, jarak=.3, ragam=.6, frek2=.4); lembar(lambda x, y: ((x - .5) * 130, (y - .35) * 120, -.02 - max(0, math.hypot((x - .5) * 130 * .75, (y - .35) * 120 * .8) - 11) * .16 + .5 * noise.noise(Vector((x * 20, y * 20, 0))) * min(1, max(0, math.hypot((x - .5) * 130, (y - .35) * 120) - 11) / 6)), 160, 160, b)
    for x, y, tt in [(-9.6, -3.5, 5.6), (-11.4, 1.5, 6.6), (9.8, -4.6, 5.0), (11.8, .5, 6.4)]: cemara(x, y, -.6, tt, '#38523f')
    kam = Vector((-9.5, -29, 2.6)); pb = Vector((-15.5, 60, 38)); ps = Vector((86, 70, 15)); arah = (ps - pb).normalized(); ke = (kam - pb).normalized()
    bola(6.6, tuple(pb), bulan_bahan('bulan', (arah * .9 + ke * .45), 1.7, .10, .35, 6.6), seg=128); bola(6.0, tuple(ps), pijar('matahari', '#ffe2a0', 9), seg=64); halo(tuple(ps + Vector((0, 6, 0))), 30, '#ffc27a', 3.0, kam)
    L = [(-1, '#8a5a6a'), (-.02, '#ffc58a'), (.08, '#ffab7d'), (.24, '#c97a9a'), (.5, '#5f5aa8'), (1, '#2f3a80')]; langit(L, .75, (L, 1.0)); matahari((-.86, .30, -.30), 4.8, '#ffc88c', 1.2); lampu((-14, -20, 10), 1500, 9, '#a9b4ff', (0, 0, 4)); kamera(tuple(kam), (1.6, 0, 7.4), 30); return dict(terang=.1)

def ipa_2():
    def ombak(x, y): d = max(.25, 1 - math.hypot(x, y) / 260); return (.17 * noise.noise(Vector((x * .5, y * .8, 0))) + .09 * noise.noise(Vector((x * 1.3, y * 2.2, 5))) + .035 * noise.noise(Vector((x * 4, y * 6, 2)))) * d * 1.15
    lembar(lambda a, b: ((a - .5) * (20 + 240 * b * b), -9 + 200 * b ** 2.4, ombak((a - .5) * (20 + 240 * b * b), -9 + 200 * b ** 2.4)), 420, 420, mat('laut', '#0b2347', .10, lapis=.8, ior=1.33), sudut=0)
    k = kayu('lambung', '#9a5f35', '#5a331a', 1.3, 'X', .5); kt = kayu('tepi', '#c98d53', '#8a5a30', 1, 'X')
    def lam(u, v):   # u sepanjang perahu, v dari tepi ke tepi
        x = (u - .5) * 6.0; b = max(0, 1 - abs(2 * u - 1) ** 2.6) ** .75; s = (v - .5) * 2; naik = 1.0 * abs(2 * u - 1) ** 2.6; y = 1.02 * b * math.copysign(abs(s) ** .62, s); return (x * (1 + .05 * s * s), y, -.38 + 1.02 * abs(s) ** 2.1 * (1 if b > 0 else 1) + naik * .95)
    with Kumpul() as g:
        lembar(lam, 60, 28, k, tebal=.07)
        for s in (0, 1): pipa([lam(i / 40, s) for i in range(41)], .055, kt)
        for x in (-1.5, .2, 1.6): kubus((.34, 1.75, .07), (x, 0, .34), kt, .02)
        antara((.1, 0, -.3), (.1, 0, 5.1), .075, kt, .045); antara((-1.9, 0, 1.25), (2.0, 0, 1.15), .05, kt); antara((-1.55, 0, 4.72), (1.65, 0, 4.62), .05, kt)
        ly = mat('layar', '#f6e6c6', .85, sss=.35, benjol=.25, frek=5, jarak=.03)
        lembar(lambda a, b: (-1.85 + a * 3.85 + (.3 - .35 * a) * b * (1 - a) * 1.0 - .35 * b * a, .02 + .62 * sin(pi * a) ** .8 * sin(pi * (b * .86 + .09)), 1.22 + b * 3.46), 40, 40, ly, tebal=.02)
        for i in range(1, 5): pipa([(-1.85 + a * 3.85 + (.3 - .35 * a) * (i / 5) * (1 - a) - .35 * (i / 5) * a, -.0 + .62 * sin(pi * a) ** .8 * sin(pi * (i / 5 * .86 + .09)) - .025, 1.22 + i / 5 * 3.46) for a in [q / 16 for q in range(17)]], .012, mat('jahit', '#c9ab7a', .9))
        for a, b in (((.1, 0, 5.0), (2.95, 0, 1.45)), ((.1, 0, 5.0), (-2.95, 0, 1.45))): pipa([a, b], .012, mat('tali', '#d9c49a', .9), jenis='POLY')
        titik((-1.9, 0, 1.0), 26, '#ffb35c', .05); bola(.09, (-1.9, -.1, .95), pijar('lentera', '#ffc873', 26), (1, 1, 1.4), 20)
    induk(g.isi, (-1.35, 1.0, .20), (rad(-4), rad(-3), rad(14)))
    kam = Vector((0, -13.5, 2.6)); pb = Vector((26, 150, 44)); ke = (kam - pb).normalized(); bola(10.5, tuple(pb), bulan_bahan('bulan', ke + Vector((.55, 0, .12)), 2.6, .03, .3, 10.5), seg=128); halo(tuple(pb + Vector((0, 20, 0))), 52, '#5d86e0', 1.5, kam)
    pl = mat('pulau', '#101a38', 1); lembar(lambda a, b: (-190 + a * 210, 170, -2 + b * (4 + 13 * sin(pi * a) ** 1.4 + 3.5 * noise.noise(Vector((a * 12, 0, 0))))), 160, 1, pl)
    L = [(-1, '#081228'), (0, '#33508f'), (.10, '#223a78'), (.4, '#101d4c'), (1, '#070c26')]; langit(L, .8, (L, 1.0)); matahari((-.16, -1, -.32), 1.5, '#b9ccff', 3); lampu((-7, -10, 9), 520, 5, '#8fb0ff', (-1, 1, 2)); bintang(340, 330, .55, 4); kamera(tuple(kam), (.6, 6, 3.35), 38); return dict(terang=.2)

def ipa_3():
    m = kayu('meja', '#8f5c36', '#54321b', 1.2, 'X', .45, .3)
    for i in range(6): kubus((6, .39, .1), (0, -1.5 + i * .4, -.05), m, .012)
    d = mat('dinding', '#8f5a4c', .92, benjol=.3, frek=5, jarak=.02); y = 1.9
    for u, p in (((3.4, .3, 5), (-2.35 - .9, y, 1.6)), ((3.4, .3, 5), (3.45 + .55, y, 1.6)), ((8, .3, 1.8), (0, y, -.35)), ((8, .3, 1.6), (0, y, 3.95))): kubus(u, p, d, .0)
    k = kayu('kusen', '#b9804c', '#7a4d2a', 1, 'Z', .5); x0, x1, z0, z1 = -1.55, 2.3, .55, 3.15
    for x in (x0, x1): kubus((.16, .44, z1 - z0 + .16), (x, y - .04, (z0 + z1) / 2), k, .02)
    kubus((.08, .1, z1 - z0), ((x0 + x1) / 2, y - .02, (z0 + z1) / 2), k, .01)
    for z in (z0, z1): kubus((x1 - x0 + .16, .44, .16), ((x0 + x1) / 2, y - .04, z), kayu('kusen', '#b9804c', '#7a4d2a', 1, 'X', .5), .02)
    kubus((x1 - x0, .08, .06), ((x0 + x1) / 2, y - .02, 2.0), k, .01)
    # teleskop: tabung kulit bergelang kuningan
    kl = mat('kulit', '#8c2f2a', .42, lapis=.35, benjol=.4, frek=40, jarak=.004); kn = mat('kuningan', '#e2b355', .2, logam=1); k2 = mat('kertas tua', '#d9b98a', .7, ragam=.4)
    with Kumpul() as g:
        for r, a, b, mm in ((.115, .0, 1.05, kl), (.098, 1.05, 1.75, k2), (.082, 1.75, 2.2, kl)): bubut([(r - .02, a), (r, a), (r, b), (r - .02, b), (r - .02, a)], mm)
        for r, z, h in ((.135, -.03, .11), (.128, .45, .05), (.13, 1.0, .09), (.112, 1.70, .08), (.105, 2.13, .10)): bubut([(r - .035, z), (r - .008, z), (r, z + .012), (r, z + h - .012), (r - .008, z + h), (r - .035, z + h), (r - .035, z)], kn)
        silinder(.1, .012, (0, 0, .02), mat('lensa', '#9fd0ea', .02, lapis=1, logam=.2), .003)
    pb = Vector((1.98, 4.6, 2.98)); P = Vector((-.12, .05, 1.10)); arah = (pb - P).normalized(); e = induk(g.isi, tuple(P + arah * 1.15)); e.rotation_euler = (-arah).to_track_quat('Z', 'Y').to_euler()
    bubut([(0, 0), (.42, 0), (.45, .03), (.43, .07), (.16, .11), (.07, .2), (.055, .5), (.08, .56), (.05, .62), (.045, .86), (0, .86)], kayu('tiang', '#7a4a2a', '#452613', 1, 'Z', .4, .4), (-.12, .05, 0)); bola(.075, (-.12, .05, .9), kn); antara((-.12, .05, .9), tuple(P + arah * .02), .035, kn); bubut([(.12, -.05), (.145, -.05), (.145, .05), (.12, .05), (.12, -.05)], kn, tuple(P)).rotation_euler = arah.to_track_quat('Z', 'Y').to_euler()
    # gambar Bulan di kertas
    def lukis(x, y, rot, fase):
        with Kumpul() as h:
            lembar(lambda a, b: ((a - .5) * .78, (b - .5) * .58, .002 + .012 * (abs(a - .5) * 2) ** 5), 16, 4, mat('kertas', '#f1e6cc', .92))
            for i, f in enumerate(fase):
                cx = -.19 + .38 * i; silinder(.145, .001, (cx, .02, .006), mat('tinta', '#6b4c33', .95, ragam=.8, frek=18), 0, seg=48); n = 40; q = [Vector((cx + .138 * sin(t) * (1 if t >= 0 else 1), .02 + .138 * cos(t), .0085)) for t in [pi * i2 / n for i2 in range(n + 1)]] + [Vector((cx + .138 * f * sin(t), .02 + .138 * cos(t), .0085)) for t in [pi * i2 / n for i2 in reversed(range(1, n))]]; jala('terang', q, [tuple(range(len(q)))], mat('terang', '#f7efdb', .95, ragam=.35, frek=30, gelap='#c9b08a'), halus=False)
        return induk(h.isi, (x, y, .001), (0, 0, rot))
    lukis(1.12, -.62, -.16, (.55, -.1)); lukis(-1.30, -.72, .22, (.0, -.55)); lilin((1.62, .15, 0), .42, 7); lilin((-1.75, .35, 0), .26, 6); buku((1.55, .72, 0), (.62, .46, .12), '#2f5d50', .15)
    antara((.42, -.95, .012), (.92, -.80, .03), .008, mat('pena', '#e9e2d2', .6), .002); bubut([(0, 0), (.09, 0), (.1, .02), (.095, .09), (.05, .12), (.055, .14), (.04, .14), (.035, .11), (0, .1)], mat('tinta botol', '#1d2a3f', .15, lapis=.8), (.30, -.78, 0))
    kam = Vector((-.75, -6.1, 2.35)); ke = (kam - pb).normalized(); bola(.40, tuple(pb), bulan_bahan('bulan', ke * .25 + Vector((1, 0, .1)), 2.4, .05, .2, .40), seg=128); halo(tuple(pb + Vector((0, .8, 0))), 1.7, '#7fa2ee', 1.3, kam)
    L = [(-1, '#0b1431'), (0, '#29447f'), (.3, '#142356'), (1, '#0a1030')]; langit(L, .5, (L, 1.0)); bintang(500, 300, .5, 4); lampu((-3.4, -3.4, 3.6), 210, 1.4, '#ffd9a6', (0, 0, .7)); lampu((3.2, -2.8, 2.4), 60, 2, '#a9c4ff', (0, 0, .7)); lampu((2.6, 3.4, 4.2), 120, 1.2, '#9fb9ff', (0, 0, .8)); kamera(tuple(kam), (.16, .3, 1.42), 42, 9, (-.1, 0, 1.1)); return dict(terang=.35)

def ipa_4():
    kw = []
    for _ in range(420):
        r = .16 + 2.0 * random.random() ** 6; kw.append((random.uniform(-17, 17), random.uniform(-9, 24), r, random.uniform(.7, 1)))
    kw += [(-3.4, 1.6, 2.5, 1.1), (4.6, 5.8, 3.0, 1), (1.7, -2.4, 1.15, 1.1), (-7.8, 8.4, 2.6, 1)]
    def z(x, y):
        h = .45 * noise.fractal(Vector((x * .16, y * .16, 2)), 1, 2.1, 5) + .05 * noise.fractal(Vector((x * 1.6, y * 1.6, 7)), 1, 2.2, 4)
        for cx, cy, r, k in kw:
            dx, dy = x - cx, y - cy
            if abs(dx) > r * 1.9 or abs(dy) > r * 1.9: continue
            q = math.hypot(dx, dy) / r
            if q < 1.9: h += k * r * (.30 * (min(1, q) ** 2.6 - 1) * (1 if q < 1 else 0) + .13 * math.exp(-((q - 1.02) / (.16 if q < 1 else .30)) ** 2)) + (.10 * k * r * math.exp(-(q / .13) ** 2) if r > 1.5 else 0)
        for gx, gy, gr, gt in ((8.8, 13, 3.0, 3.3), (5.4, 15.5, 2.5, 2.3), (-2.4, 17.5, 3.6, 2.6), (-12.5, 16, 3.2, 3.0)):
            d = math.hypot(x - gx, y - gy) / gr
            if d < 1.4: h += gt * max(0, 1 - d) ** 1.25 * (1 + .35 * noise.fractal(Vector((x * .9, y * .9, 4)), 1, 2.1, 4))
        return h
    n = 520; lembar(lambda a, b: ((a - .5) * 34, -9 + 33 * b, z((a - .5) * 34, -9 + 33 * b)), n, n, mat('bulan', '#b9b4aa', 1, benjol=.7, frek=14, jarak=.05, ragam=.35, gelap='#8d887f'), sudut=0)
    langit([(-1, '#05060c'), (1, '#05060c')], .25, ([(-1, '#05070f'), (1, '#05070f')], 1)); matahari((-1, .22, -.235), 6.2, '#fff4e2', .5); lampu((6, -16, 14), 420, 10, '#7f93d8', (0, 4, 0)); bintang(620, 300, .45, 5); kamera((-1.2, -13.6, 5.6), (.6, 6, .55), 34); return dict(terang=.1)
