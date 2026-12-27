"""Gambar untuk IPA 3 Kelas 8, Usaha, Energi, dan Pesawat Sederhana. Awalan u8s_ untuk pembuka dan cerita, u8_ untuk benda alat dan diagram.
Tokohnya dari _boneka: remaja berbaju kuning (AKU) dan temannya berbaju merah bata (TEMAN). Orang setinggi 1,5 m = 2,8 satuan. Kendaraan dibuat dalam meter, lalu dikalikan U."""
import math
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import kapsul, profil, cakram, cincin
from adegan_gelombang8 import _cerah
from adegan_campuran8 import _acak, _butiran, _lengkung, _besi, _gradasi, _kotak_sel, _terang
from adegan_tatasurya7 import _pisang, _kelapa
from adegan_kesebangunan import lempeng
from bentuk_organik import lebur, lubangi, belah

U = 1.7   # satuan per meter untuk kendaraan
AKU, TEMAN = dict(baju='#f8c93a', celana='#33456e', kulit='#c98d62', rambut='#2a1d18'), dict(baju='#bf4a30', celana='#4b4a45', kulit='#b97b52', rambut='#17130f')

# ---------- tokoh ----------
def _tekuk(p, q, a, b, arah):
    """Letak siku atau lutut di antara p dan q untuk dua ruas sepanjang a dan b, menonjol ke `arah`. Ruasnya memanjang sedikit kalau tidak sampai."""
    p, q, t = Vector(p), Vector(q), Vector(arah); d = q - p; L = max(d.length, .05); k = max(1, L / (a + b) * 1.001); a, b = a * k, b * k; u = d / L; n = t - u * t.dot(u); n = n.normalized() if n.length > 1e-4 else Vector((0, 0, 1))
    x = max(-a, min(a, (a * a - b * b + L * L) / (2 * L))); return p + u * x + n * max(a * a - x * x, 0) ** .5
def _boneka(pinggul, kaki, tangan=(None, None), leher=(.03, 1.75), hadap=0, pandang=None, s=1, baju='#f8c93a', celana='#33456e', kulit='#c98d62', rambut='#2a1d18', sepatu='#f2f2ee', gaya='pendek', lengan=1,
            siku=((-.5, -.3, -1), (-.5, .3, -1)), lutut=((1, 0, .1), (1, 0, .1)), jinjit=(0, 0), maju=.07, tas=None, topi=None, rok=None, jas=None, kerah=None):
    """Tokoh mainan sebentuk orang(), tetapi tangan dan kakinya ditaruh di titik dunia (x, y, z); siku dan lututnya dihitung. Indeks 0 = kanan tokoh, 1 = kirinya.
    pinggul: tengah panggul, 1,33 s di atas telapak kalau berdiri tegak. kaki: titik lantai di bawah mata kaki. hadap: 0 ke kanan gambar, pi ke kiri, -pi/2 ke kamera.
    leher: (maju, naik) dari panggul dalam satuan orang(). pandang: titik dunia yang dilihat. lengan < 1: lengan baju pendek. tangan 'lepas': lengannya dibuat sendiri di adegannya. jinjit: tumit terangkat (radian)."""
    u = .5 * s; P = Vector(pinggul); R = Matrix.Rotation(-hadap, 3, 'Z'); L = lambda q: (R @ (Vector(q) - P)) / u; lx, lz = leher
    b, c, k, t = mat('baju ' + baju, baju, .75, benjol=.15, frek=18), mat('celana ' + celana, celana, .8, benjol=.15, frek=18), mat('kulit ' + kulit, kulit, .55, sss=.15), mat('sepatu ' + sepatu, sepatu, .5)
    n = Vector((lx, 0, lz)).normalized(); m = Vector((n.z, 0, -n.x)); B = lambda a, y, h: n * h + m * a + Vector((0, y, 0)); K = Vector((lx, 0, lz)) + (n * .4 + Vector((0, 0, .6))).normalized() * .78 + Vector((maju, 0, 0))
    f = (L(pandang) - K).normalized() if pandang else Vector((1, 0, -.02)).normalized(); w = (Vector((0, 0, 1)) - f * f.z).normalized(); q = w.cross(f); T = lambda a, y, h: K + f * a + q * y + w * h; ke_atas = w.to_track_quat('Z', 'Y').to_euler()
    with Kumpul() as g:
        kapsul((0, 0, .1), (lx * .92, 0, lz * .86), .43, b, .47); kapsul((0, -.13, 0), (0, .13, 0), .40, c); kapsul((lx * .1, -.13, .24), (lx * .1, .13, .24), .425, b); antara((lx * .9, 0, lz * .88), K, .17, k); bola(.60, K, k, (1, .95, 1.06)); bola(.10, T(.60, 0, -.06), k); [bola(.065, T(.545, y, .02), mat('mata', '#1c1512', .2)) for y in (-.24, .24)]
        r = mat('rambut ' + rambut, rambut, .7, benjol=.5, frek=9, jarak=.05)
        if gaya != 'kerudung': bola(.635, T(-.12, 0, .13), r, (1, 1, .98), goyang=.05)
        if gaya == 'kuncir': bola(.3, T(-.74, 0, .26), r); kapsul(T(-.85, 0, .15), T(-1.0, 0, -.7), .23, r, .1)
        if gaya == 'sanggul': bola(.31, T(-.70, 0, .06), r, (.9, 1, 1), goyang=.06); bola(.6, T(-.12, 0, -.08), r, (.92, 1.0, .9), goyang=.05)
        for i, y in enumerate((-1, 1)):
            F = L(kaki[i]) + Vector((0, 0, .294)); H = Vector((0, .24 * y, 0)); l = _tekuk(H, F, 1.17, 1.17, lutut[i]); a = jinjit[i]; ((kapsul(H, l, .30, c, .25), kapsul(l, F, .25, c, .19)) if not rok else kapsul(F, F + Vector((0, 0, .5)), .17, k)); bola(.27, F + Vector((.15 * cos(a) - .1 * sin(a), 0, -.15 * sin(a) - .1 * cos(a))), t, (1.55, .85, .72), rot=(0, a, 0))
            if tangan[i] == 'lepas': continue
            S = Vector((lx * .9, .44 * y, lz * .86)); G = L(tangan[i]) if tangan[i] else S + Vector((.1, .12 * y, -1.42)); e = _tekuk(S, G, .74, .86, siku[i]); o = S + (e - S) * lengan
            kapsul(S, o, .215, b, .18 + .03 * (1 - lengan)); (kapsul(o, e, .165, k, .15) if lengan < 1 else None); kapsul(e, G, .15, k, .13); bola(.18, G, k)
        if rok:
            z0, z1 = .28, min(L(kaki[0]).z, L(kaki[1]).z) + .22; pusat = (L(kaki[0]) + L(kaki[1])) / 2; km = mat('rok ' + rok, rok, .85, benjol=.2, frek=14, ragam=.25)
            lembar(lambda i, j: ((.45 + .22 * j) * cos(2 * pi * i) * (1 + .03 * j * sin(18 * pi * i)) + pusat.x * j, (.47 + .14 * j) * sin(2 * pi * i) * (1 + .03 * j * sin(18 * pi * i)) + pusat.y * j, z0 + (z1 - z0) * j), 72, 12, km, tebal=.03)
        if jas:
            z0, z1 = .35, jas[1]; km = mat('jas ' + jas[0], jas[0], .8, benjol=.2, frek=16)
            lembar(lambda i, j: ((.50 + .20 * j) * cos(.45 + (2 * pi - .9) * i) - .10 * j, (.585 + .07 * j) * sin(.45 + (2 * pi - .9) * i), z0 + (z1 - z0) * j), 60, 12, km, tebal=.05)
        if kerah:
            kp, kd, d = mat('kemeja', '#fbf7ec', .7), mat('dasi ' + kerah, kerah, .6), math.atan2(lx, lz); bola(1, B(.37, 0, lz * .70), kp, (.13, .20, .44), 32, (0, d, 0)); antara(B(.02, 0, lz * .86 + .30), B(.05, 0, lz * .86 + .50), .27, kp, .24); [bola(1, B(.40, y * .12, lz * .90 + .10), kd, (.10, .15, .10), 20, (y * .4, d, 0)) for y in (-1, 1)]; bola(.075, B(.45, 0, lz * .90 + .10), kd, seg=16)
            [pipa([B(.20, y * .30, lz * .98 + .16), B(.40, y * .27, lz * .82), B(.475, y * .12, lz * .52), B(.47, y * .02, lz * .30)], .055, b) for y in (-1, 1)]; [bola(1, T(.09, y * .545, -.13), r, (.10, .05, .24), 20) for y in (-1, 1)]
        if tas:
            h = lz * .5; kt, kg = mat('tas ' + tas, tas, .8, benjol=.3, frek=26), mat('tas tua ' + tas, campur(tas, '#000000', .3), .8, benjol=.3, frek=26); d = -math.atan2(lx, lz)
            kubus((.56, .92, 1.18), B(-.70, 0, h), kt, .2, (0, -d, 0), 5); kubus((.2, .66, .5), B(-1.02, 0, h - .24), kg, .09, (0, -d, 0), 4); [pipa([B(-.44, y * .3, h + .5), B(-.1, y * .3, lz * .9 + .44), B(.36, y * .32, lz * .78), B(.5, y * .34, lz * .5), B(.3, y * .44, lz * .22), B(-.4, y * .4, h - .45)], .06, kg) for y in (-1, 1)]
        if topi == 'caping': bubut([(1.3, 0), (.8, .27), (.42, .5), (.16, .72), (0, .8), (0, .74), (.15, .66), (.4, .45), (.8, .21), (1.28, -.04), (1.3, 0)], mat('caping', '#dcb86a', .85, benjol=.7, frek=22, ragam=.35, gelap='#b98f45'), T(-.04, 0, .3), rot=ke_atas)
        if topi and topi[0] == 'm':
            hp = mat('helm ' + topi, topi[1:], .2, lapis=1); bola(.76, T(-.06, 0, .06), hp, (1.04, .98, 1)); bola(.60, T(.22, 0, -.26), hp, (1, 1, .72)); W = lambda i, j: (2.5 * (i - .5), -.20 + .62 * j)
            lembar(lambda i, j: tuple(T(-.06 + .83 * cos(W(i, j)[1]) * cos(W(i, j)[0]), .80 * cos(W(i, j)[1]) * sin(W(i, j)[0]), .06 + .79 * sin(W(i, j)[1]))), 24, 10, mat('kaca helm', '#1a2130', .06, lapis=1), tebal=.03); [pipa([tuple(T(-.06 + .80 * cos(a), y, .06 + .77 * sin(a))) for a in [.7 + 2.0 * i / 10 for i in range(11)]], .045, mat('garis helm', '#d8322a', .3, lapis=.6)) for y in (-.12, .12)]
        if topi and topi[0] == '#':
            h = mat('helm ' + topi, topi, .25, lapis=1); d = mat('lubang helm', '#20242e', .6); N = lambda t, a, k=1: tuple(T(-.08 + .79 * k * cos(t), .665 * k * sin(t) * sin(a), .20 + .60 * k * sin(t) * cos(a))); bola(1, T(-.08, 0, .20), h, (.79, .665, .60), rot=ke_atas)
            [pipa([N(rad(t0 + (t1 - t0) * i / 6), a, .94) for i in range(7)], .062, d, ujung=lambda t: .5 + .6 * sin(pi * t)) for a in (-1.0, -.36, .36, 1.0) for t0, t1 in ((42, 76), (96, 134))]; [pipa([T(.02, y * .62, .0), T(.10, y * .56, -.32), T(.20, y * .2, -.60)], .026, d) for y in (-1, 1)]
    return induk(g.isi, tuple(P), (0, 0, hadap), u)
def _berdiri(x, y, z=0, hadap=0, s=1, langkah=.0, **w):
    """Tokoh berdiri santai di lantai setinggi z; langkah = jarak kaki depan ke kaki belakang."""
    c, d = cos(hadap), sin(hadap); K = [(x + c * a - d * b, y + d * a + c * b, z) for a, b in ((-langkah / 2, -.14 * s), (langkah / 2, .14 * s))]; return _boneka((x, y, z + 1.32 * s), K, hadap=hadap, s=s, **w)
def _tempat(pos, rot=0, s=U):
    """Fungsi yang mengubah titik benda (meter) menjadi titik dunia setelah diputar `rot`, diperbesar s, dan ditaruh di pos."""
    c, d = cos(rot), sin(rot); return lambda x, y, z: (pos[0] + s * (c * x - d * y), pos[1] + s * (d * x + c * y), pos[2] + s * z)

# ---------- kendaraan (meter, menghadap kanan, jalan di z = 0) ----------
def _busur(x, z, r, a, b, n=16): return [(x + r * cos(rad(a + (b - a) * i / n)), z + r * sin(rad(a + (b - a) * i / n))) for i in range(n + 1)]
def _badan(P, w, m, r=.08, sempit=None, n=5, sudut=34, lipat=None):
    """Badan kendaraan: garis tepi P (x, z) ditebalkan selebar w ke arah y, rusuk sampingnya membulat sejauh r. sempit(x, z) = pengali lebarnya, lipat = ketinggian tempat lebarnya mulai berubah."""
    P = [Vector(p) for p in P]; N = len(P); s = 1 if sum(P[i - 1].x * P[i].y - P[i].x * P[i - 1].y for i in range(N)) > 0 else -1; D = []
    for i in range(N): t = (P[(i + 1) % N] - P[i - 1]).normalized(); D.append(Vector((-t.y, t.x)) * s)
    r = min(r, w * .49); Y = [(w / 2 - r + r * sin(pi / 2 * i / n), r * (1 - cos(pi / 2 * i / n))) for i in range(n + 1)] if r > .001 else [(w / 2, 0)]; Y = [(-y, d) for y, d in Y[::-1]] + Y; k = sempit or (lambda x, z: 1)
    v = [(p.x + e.x * d, y * k(p.x, p.y), p.y + e.y * d) for y, d in Y for p, e in zip(P, D)]; q = len(Y); f = [(j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i) for j in range(q - 1) for i in range(N)] + [tuple(range(N)), tuple(range((q - 1) * N, q * N))]
    me = bpy.data.meshes.new('badan'); me.from_pydata(v, [], f); bm = bmesh.new(); bm.from_mesh(me); (bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, lipat), plane_no=(0, 0, 1)) if lipat else None); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return dari_bm('badan', bm, m, (0, 0, 0), (0, 0, 0), True, sudut)
def _roda(x, y, z, r, t, velg='#cfd4dc', jari=6, sisi=-1):
    """Roda sejajar bidang (x, z); mukanya yang berjari-jari menghadap sisi y = sisi."""
    b, v, g = mat('karet ban', '#24262d', .8, benjol=.2, frek=40), mat('velg' + velg, velg, .28, logam=.85), mat('dalam velg', '#33363f', .7); q = t * .32; h = r * .66
    with Kumpul() as k:
        bubut([(h, -t / 2), (r - q, -t / 2)] + [(r - q + q * sin(a), -t / 2 + q - q * cos(a)) for a in [pi / 2 * i / 5 for i in range(1, 6)]] + [(r - q + q * cos(a), t / 2 - q + q * sin(a)) for a in [pi / 2 * i / 5 for i in range(6)]] + [(h, t / 2)], b, seg=72); bubut([(h, -t * .46), (h * 1.03, -t * .5), (h * 1.03, t * .53), (h * .9, t * .5), (h * .88, t * .2), (0, t * .2), (0, -t * .46)], g, seg=64); bubut([(h * 1.04, t * .4), (h * 1.04, t * .54), (h * .92, t * .56), (h * .86, t * .42)], v, seg=64)
        for i in range(jari): a = 2 * pi * (i + .5) / jari; kubus((h * .86, h * .24, t * .16), (h * .48 * cos(a), h * .48 * sin(a), t * .42), v, t * .05, (0, 0, a))
        silinder(h * .24, t * .3, (0, 0, t * .3), v, t * .05)
    return induk(k.isi, (x, y, z), (pi / 2 if sisi < 0 else -pi / 2, 0, 0))
def _mpv(w='#2f9a5b', jari=6):
    """Mobil keluarga, panjang 4,2 dan tinggi 1,72 m. Roda berjari-jari 0,33 di x = -1,3 dan 1,35. Muka belakangnya di x = -2,1, tinggi 0,4 sampai 1,1."""
    c, g, d, h = mat('cat ' + w, w, .28, lapis=1), mat('kaca mobil', '#22303f', .05, lapis=1), mat('plastik mobil', '#2a2d35', .6), mat('kolong', '#17181d', .9); W = 1.72; k = lambda x, z: 1 - .17 * max(0, min(1, (z - 1.08) / .65))
    atas = _lengkung([(2.05, .38), (2.13, .52), (2.12, .72), (2.05, .86), (1.86, .97), (1.5, 1.05), (1.14, 1.13), (.78, 1.38), (.45, 1.60), (.12, 1.69), (-.7, 1.73), (-1.45, 1.68), (-1.80, 1.59), (-1.93, 1.36), (-2.05, 1.08), (-2.12, .9), (-2.13, .6), (-2.07, .38)], 5)
    _badan([(-1.98, .30)] + _busur(-1.3, .33, .41, 184, -4) + [(-.8, .24), (.85, .24)] + _busur(1.35, .33, .41, 184, -4) + [(1.95, .30)] + atas, W, c, .1, k, lipat=1.08); kubus((3.9, 1.2, .5), (0, 0, .62), h, .02)
    _badan([(-.86, .2), (.92, .2), (.92, .33), (-.86, .33)], W + .03, d, .03, k); _badan([(1.80, .27), (2.09, .33), (2.155, .5), (2.13, .56), (1.8, .5)], W * .96, d, .04, k); _badan([(-1.75, .27), (-2.07, .33), (-2.155, .5), (-2.14, .58), (-1.75, .5)], W * .97, d, .04, k)
    for Q in ([(1.0, 1.15), (.72, 1.36), (.42, 1.545), (.05, 1.60), (.05, 1.13)], [(-.03, 1.13), (-.03, 1.602), (-.82, 1.625), (-.88, 1.13)], [(-.97, 1.13), (-.91, 1.62), (-1.42, 1.585), (-1.66, 1.51), (-1.84, 1.16)]): _badan(Q, W + .016, g, .012, k)
    _badan([(1.12, 1.165), (.47, 1.605), (.44, 1.55), (1.06, 1.12)], W * .86, g, .02, k); _badan([(-1.875, 1.53), (-2.055, 1.13), (-2.0, 1.11), (-1.82, 1.50)], W * .82, g, .02, k)
    for x, z0, z1 in ((.01, .36, 1.12), (-.92, .72, 1.12), (.98, .70, 1.12)): _badan([(x - .006, z0), (x + .006, z0), (x + .006, z1), (x - .006, z1)], W + .006, d, 0, k)
    for x in (-.14, -1.04): kubus((.2, W + .05, .035), (x, 0, .96), c, .015)
    m, p = mat('lampu merah', '#d8261c', .15, lapis=1, pijar=.35), mat('lampu putih', '#fff6da', .1, lapis=1, pijar=.7)
    for s in (-1, 1): kubus((.16, .15, .34), (-2.03, s * .735, .97), m, .05); kubus((.30, .30, .13), (1.96, s * .66, .80), p, .05, (0, .25, -s * .28)); kubus((.14, .2, .15), (.90, s * .99, 1.17), c, .06); [_roda(x, s * .76, .33, .33, .22, jari=jari, sisi=s) for x in (-1.3, 1.35)]
    kubus((.03, .5, .15), (-2.145, 0, .74), mat('pelat nomor', '#f1f1ec', .6), .01); kubus((.04, .8, .035), (-2.125, 0, .9), d, .012); kubus((.03, 1.0, .14), (2.135, 0, .66), d, .03); return U
def _motor(cat='#d8322a', roda=True, tegak=False, knalpot=-1):
    """Motor bebek tanpa pengendara, panjang 1,9 m. Roda berjari-jari 0,29 di x = -0,62 dan 0,62; jok setinggi 0,78 di x = -0,35; gagang setir (0,34; ±0,28; 1,0); pijakan kaki (0,02; ±0,2; 0,3). knalpot = 1: di sisi jauh, supaya roda belakangnya tampak utuh."""
    c, d, e, l = mat('cat motor ' + cat, cat, .25, lapis=1), mat('plastik motor', '#25272e', .55), mat('mesin', '#6d727d', .4, logam=.8), _besi('#d5dae2', .2)
    if roda: [_roda(x, 0, .29, .29, .1, '#d9dde4', 5) for x in (-.62, .62)]
    for s in (-1, 1): antara((.62, s * .075, .29), (.40, s * .075, .93), .024, l); antara((.56, s * .075, .47), (.42, s * .075, .87), .034, d); antara((-.02, s * .07, .36), (-.62, s * .085, .29), .026, d); antara((-.50, s * .1, .36), (-.44, s * .1, .66), .028, l); cakram(.62, s * .02, .29, .04, .2, e); cakram(-.62, s * .02, .29, .05, .24, e)
    _badan([(.62 + .335 * cos(a), .29 + .335 * sin(a)) for a in [rad(18 + 150 * i / 16) for i in range(17)]] + [(.62 + .305 * cos(a), .29 + .305 * sin(a)) for a in [rad(168 - 150 * i / 16) for i in range(17)]], .13, c, .02)
    _badan(_lengkung([(.50, 1.0), (.505, .88), (.44, .70), (.36, .50), (.24, .34), (.17, .36), (.22, .52), (.29, .72), (.33, .92), (.40, 1.03), (.50, 1.0)], 4)[:-1], .30, c, .05, lambda x, z: 1 - .35 * max(0, (.62 - z) / .3)); _badan(_lengkung([(.33, 1.0), (.38, 1.09), (.47, 1.08), (.53, .97), (.50, .87), (.40, .86), (.33, 1.0)], 4)[:-1], .26, c, .06)
    _badan(_lengkung([(.26, .44), (.05, .46), (-.02, .60), (-.08, .70), (-.45, .725), (-.80, .78), (-.98, .84), (-.90, .72), (-.66, .60), (-.36, .52), (-.18, .40), (.05, .34), (.22, .36), (.26, .44)], 4)[:-1], .23, c, .05); _badan(_lengkung([(.0, .70), (-.03, .765), (-.2, .765), (-.36, .775), (-.5, .81), (-.78, .845), (-.86, .81), (-.6, .74), (-.3, .70), (0, .70)], 4)[:-1], .25, mat('jok', '#1f2127', .65, benjol=.2, frek=30), .045)
    kubus((.30, .2, .20), (-.02, 0, .33), e, .05); silinder(.095, .22, (.14, 0, .33), e, .02, (0, pi / 2 - .12, 0)); [silinder(.115, .02, (.10 + .045 * i, 0, .33), e, .005, (0, pi / 2 - .12, 0)) for i in range(5)]; cakram(-.05, -.09, .32, .10, .08, l)
    k = -knalpot; pipa([(.2, -.08 * k, .28), (.14, -.13 * k, .2), (-.1, -.14 * k, .19), (-.34, -.145 * k, .24)], .022, l); kapsul((-.36, -.15 * k, .25), (-.88, -.16 * k, .36), .05, l, .062); kubus((.3, .02, .07), (-.62, -.215 * k, .32), d, .01, (0, .21, 0)); [antara((.02, 0, .29), (.02, s * .25, .29), .022, d) for s in (-1, 1)]
    antara((.36, -.24, 1.0), (.36, .24, 1.0), .02, d); [(antara((.36, s * .2, 1.0), (.34, s * .35, 1.0), .028, d), pipa([(.38, s * .2, 1.02), (.37, s * .27, 1.12), (.36, s * .3, 1.22)], .009, d), bola(.07, (.355, s * .31, 1.25), d, (.35, 1.15, .8), 24), bola(.035, (.52, s * .1, .90), mat('sein', '#f3a52c', .2, lapis=1), (.8, 1, .8), 20)) for s in (-1, 1)]
    bola(.085, (.485, 0, 1.0), mat('lampu putih', '#fff6da', .1, lapis=1, pijar=.8), (.6, 1.15, .85), 32); kubus((.05, .15, .07), (-.955, 0, .80), mat('lampu merah', '#d8261c', .15, lapis=1, pijar=.35), .02); _badan([(-.72, .64), (-.98, .60), (-1.02, .44), (-.99, .44), (-.95, .57), (-.7, .60)], .12, d, .01); kubus((.015, .2, .1), (-1.02, 0, .53), mat('pelat motor', '#f1f1ec', .6), .005, (0, -.2, 0))
    if tegak: pipa([(-.06, .1, .28), (-.12, .22, .12), (-.14, .30, .01)], .016, d)
def _pengendara(T, s=1, **w):
    """Tokoh yang duduk di motor; T dari _tempat."""
    j = T(-.36, 0, .78); return _boneka((j[0], j[1], j[2] + .17 * s), [T(.0, -.21, .31), T(.0, .21, .31)], [T(.345, -.29, 1.02), T(.345, .29, 1.02)], leher=(.42, 1.68), s=s, siku=((-.6, -.8, -.6), (-.6, .8, -.6)), **w)

# ---------- pemandangan ----------
def _awan(x, y, z, s=1, benih=1):
    """Awan gembul dari bola-bola putih; lebarnya kira-kira 5 s."""
    m = mat('awan', '#ffffff', 1, pijar=.32); a = _acak(benih); tanpa_bayang(*[bola(r * s, (x + dx * s + a.uniform(-.2, .2) * s, y + a.uniform(-.5, .5) * s, z + r * .55 * s), m, (1, .8, .82), 28, goyang=.1) for dx, r in ((-2.0, .55), (-1.2, .85), (-.3, 1.15), (.7, 1.0), (1.5, .7), (2.2, .45))])
def _bukit(daftar, w='#7fae6a', g='#5f9455'):
    """Bukit jauh: (x, y, jari-jari, tinggi)."""
    m = mat('bukit ' + w, w, 1, ragam=.4, gelap=g, frek=.8); [bola(1, (x, y, -.2), m, (r, r * .5, h), 48, goyang=.12) for x, y, r, h in daftar]
def _medan(fn, x0, x1, y0, y1, nx, ny, m, z=0): return lembar(lambda i, j: (x0 + (x1 - x0) * i, y0 + (y1 - y0) * j, z + fn(x0 + (x1 - x0) * i, y0 + (y1 - y0) * j)), nx, ny, m)
def _gumpal(x, y, z, r, w='#8a5732'): return bola(r, (x, y, z), mat('gumpal ' + w, w, .4, lapis=.4, benjol=.6, frek=6, jarak=.05), (1.25, 1, .7), 28, goyang=.3)
def _derau(x, y, f, b=0): return noise.noise(Vector((x * f, y * f, 7.3 + b)))


# ---------- alam dan bangunan ----------
def _padi(x0, x1, y0, y1, dx=.5, dy=.8, n=9, tinggi=(.55, .85), z=0, w='#7fbf45', g='#4f9a33'):
    """Rumpun padi berbaris."""
    r = _acak(5); v, f = [], []; y = y0
    while y < y1:
        x = x0 + r.uniform(0, dx)
        while x < x1:
            for _ in range(n):
                q, h, b = r.uniform(0, 2 * pi), r.uniform(*tinggi), r.uniform(.08, .32); c, s = cos(q), sin(q); a = .028; i = len(v); X, Y = x + .06 * c, y + .06 * s
                v += [(X - s * a, Y + c * a, z), (X + s * a, Y - c * a, z), (X - s * a + c * b * .4, Y + c * a + s * b * .4, z + h * .65), (X + s * a + c * b * .4, Y - c * a + s * b * .4, z + h * .65), (X + c * b, Y + s * b, z + h)]; f += [(i, i + 1, i + 3, i + 2), (i + 2, i + 3, i + 4)]
            x += dx * r.uniform(.85, 1.15)
        y += dy
    return jala('padi', v, f, mat('padi', w, .7, ragam=.5, gelap=g, frek=1.5), sudut=0)
def _tetes(titik, r=.05, m=None):
    """Tetes air: bola kecil berekor lancip ke atas."""
    m = m or mat('tetes', '#cfeeff', .05, lapis=1, pijar=.35); [bubut([(0, -r), (r * .7, -r * .7), (r, 0), (r * .75, r * .8), (r * .3, r * 1.9), (0, r * 2.8)], m, p, seg=20, rot=q) for p, q in titik]

# ---------- pembuka ----------
def u8s_mogok():
    """Dua orang mendorong mobil hijau yang roda belakangnya terbenam di jalan berlumpur."""
    t = .0688; ox, oz = 2.0, -.215; T = lambda x, y, z: (ox + U * (x * cos(t) - z * sin(t)), U * y, oz + U * (x * sin(t) + z * cos(t))); xr = T(-1.3, 0, .33)[0]; r = _acak(4)
    with Kumpul() as g:
        _mpv(); cp = mat('cipratan lumpur', '#8a5732', .6, benjol=.4, frek=8)
        for _ in range(120): a, d = r.uniform(.05, 2.5), .43 + r.random() ** 2.2 * .55; q = r.uniform(.006, .034) * (1.25 - d); (bola(q * 1.5, (-1.3 - d * cos(a), -.861, .33 + d * sin(a) * .8), cp, (1.5, .14, 1), 14, (0, -a, 0), goyang=.35) if -2.05 < -1.3 - d * cos(a) and .33 + d * sin(a) * .8 < 1.05 else None)
    induk(g.isi, (ox, 0, oz), (0, -t, 0), U)
    C = ((4.6, -3.4, 1.7, .22), (-1.6, -3.9, 1.35, .2), (-7.4, -1.6, 1.5, .2), (8.4, -2.0, 1.6, .2), (-6.6, 2.4, 1.4, .16), (6.4, 2.4, 1.2, .16))
    def tanah(x, y):
        z = .10 * _derau(x, y, .45) + .05 * _derau(x, y, 1.6, 3) + .02 * _derau(x, y, 5, 5) + .03
        for c in (-1.3, 1.3):
            z -= .17 * math.exp(-((y - c - .12 * _derau(x, 0, .5, c)) / .32) ** 2) * (1 if x > xr else .75); d = ((x - xr) ** 2 + ((y - c) * 1.25) ** 2) ** .5; z += .24 * math.exp(-((d - .78) / .24) ** 2) * (1 if x < xr + .3 else .6)
        for a, b, q, h in C: d = (((x - a) / 1.45) ** 2 + (y - b) ** 2) ** .5 / q * (1 + .3 * _derau(x, y, .9, 8)); z -= h * max(0, 1 - d ** 2.2) if d < 1 else 0
        return z + (.32 * min(1, max(0, (y - 3.3) / 1.0)) if y > 3.3 else 0)
    _medan(tanah, -16, 40, -9, 5, 460, 140, mat('lumpur', '#b0774a', .42, lapis=.35, benjol=.9, frek=5, jarak=.07, ragam=.7, gelap='#7a4a2a', frek2=1.1)); kubus((56, 13.4, .02), (12, -2.2, -.105), mat('genangan', '#a9c6da', .03, logam=.75, benjol=.05, frek=2, jarak=.02), 0)
    [_gumpal(xr + dx, -1.72 + dy, dz, q) for dx, dy, dz, q in ((-.62, .1, .06, .16), (-.3, -.12, .05, .2), (.1, -.14, .02, .17), (.5, 0, .02, .14), (-.95, .25, .04, .13))]
    kubus((90, 40, .1), (0, 25, .28), mat('sawah', '#7a9a4a', .9), 0); _padi(-13, 24, 5.2, 15, .58, .8, 9, z=.3); rumput(-14, 24, 3.7, 5.2, 11000, mat('rumput tepi', '#86b84e', .8, ragam=.5, gelap='#5a9038'), (.12, .34), .3, .025)
    # yang mendorong
    X = T(-2.13, 0, .95)[0]; m = dict(sepatu='#6b4a34'); a = X - 1.40
    _boneka((a, -.72, 1.02), [(a - .80, -.88, .07), (a + .18, -.56, .0)], [(X - .08, -.96, 1.42), (X - .08, -.48, 1.40)], leher=(1.2, 1.25), jinjit=(.55, 0), pandang=(X + 2, -1.0, 1.0), **AKU, **m); b = a - .02
    _boneka((b, .78, .98), [(b + .22, .62, .0), (b - .84, .96, .07)], [(X - .08, .54, 1.22), (X - .08, 1.02, 1.24)], leher=(1.3, 1.13), jinjit=(0, .55), pandang=(X + 1, .3, .3), **TEMAN, **m)
    for x, y, s in ((-3, 22, 2.1), (6.5, 24, 2.3), (15.5, 21, 2.2), (24, 22, 2.4), (-9, 25, 2.6)): pohon(x, y, .2, s)
    _kelapa(11, 21, .2, 5.4, 1.1, 1.3); _kelapa(1.4, 23, .2, 6.0, -1.0, 1.35); _bukit(((-8, 60, 20, 6.5), (22, 70, 30, 9), (52, 62, 20, 6)), '#86b48a', '#6d9f78'); _awan(53, 43, 6.6, 1.5, 2); _awan(44, 52, 8.6, 1.1, 5)
    _cerah((.45, .6, -.72), 3.3); kamera((-7.6, -10.6, 3.5), (.62, 0, 1.28), 39); return dict(terang=.12)
def _aspal8(y0, y1, w='#5c616d', henti=(99, 99)):
    """Jalan aspal dua lajur sejajar sumbu x di antara y0 dan y1; garis putusnya berhenti di antara henti[0] dan henti[1]."""
    kubus((120, y1 - y0, .1), (0, (y0 + y1) / 2, -.05), mat('aspal', w, .95, benjol=.35, frek=26, ragam=.2, gelap='#4d525d'), 0); g = mat('marka', '#f6f3ea', .8); [kubus((120, .13, .02), (0, y, .003), g, 0) for y in (y0 + .28, y1 - .28)]
    [kubus((1.9, .16, .02), (-40 + 3.8 * i, (y0 + y1) / 2, .003), g, 0) for i in range(24) if not henti[0] - 1 < -40 + 3.8 * i < henti[1] + 1]
def _rambu(x, y, z, r, angka, t=3.9):
    """Rambu bulat bertepi merah menghadap kamera."""
    antara((x, y + .08, z), (x, y + .08, t + r * .7), .06, mat('tiang rambu', '#c3c9d3', .35, logam=.8)); cakram(x, y, t, r, .06, mat('rambu merah', '#dd2418', .45, lapis=.3), .015); cakram(x, y - .035, t, r * .79, .05, mat('rambu putih', '#fdfcf7', .5), .01); teks(angka, r * 1.12, (x, y - .075, t), mat('angka rambu', '#15171d', .7), tebal=.006)
def _bendera(x, y, z, t, s=1):
    """Tiang bendera merah putih."""
    antara((x, y, z), (x, y, z + t), .05 * s, _besi('#dfe3ea', .3)); bola(.09 * s, (x, y, z + t), mat('puncak tiang', '#e8c24a', .3, logam=.8), seg=20)
    for w, a, b in (('#d6261f', .5, 1), ('#fbfaf6', 0, .5)): lembar(lambda i, j: (x + .05 + 2.1 * s * i, y + .16 * s * sin(5.5 * i) * i ** .5, z + t - 1.5 * s + 1.4 * s * (a + (b - a) * j) - .10 * s * sin(3 * i) * i), 24, 6, mat('kain ' + w, w, .8), tebal=.02)
def _sekolah(x, y, l=24, dua=True):
    """Gedung sekolah berteras dengan dinding dua warna; mukanya di y."""
    d1, d2, h, a = mat('dinding krem', '#fbeec6', .85, benjol=.1, frek=20), mat('dinding hijau', '#7fc4a4', .85), mat('kusen putih', '#ffffff', .6), mat('atap genting', '#c9502f', .75, ragam=.5, gelap='#9a3a22', frek2=3); k = mat('kaca jendela', '#8fc6df', .08, lapis=.7); p = kayu('pintu sekolah', '#9a6238', '#6b4123', 1, 'Z')
    for i in range(2 if dua else 1):
        z = 3.7 * i; kubus((l, 5, 3.6), (x, y + 2.5, z + 1.8), d1, .03); kubus((l + .02, .1, 1.15), (x, y - .01, z + .6), d2, .01); kubus((l + .6, 7.1, .25), (x, y + 1.5, z + 3.62), h, .04); n = int(l / 4)
        for j in range(n + 1): kubus((.26, .26, 3.6), (x - l / 2 + l * j / n, y - 1.8, z + 1.8), h, .04)
        for j in range(n):
            c = x - l / 2 + l * (j + .5) / n
            if j % 3 == 1: kubus((1.15, .12, 2.5), (c, y - .03, z + 1.27), p, .02)
            else: kubus((2.4, .12, 1.45), (c, y - .02, z + 2.05), h, .02); [kubus((.68, .14, 1.2), (c + e, y - .04, z + 2.05), k, .01) for e in (-.78, 0, .78)]
        if i: kubus((l, .1, .1), (x, y - 1.8, z + 1.0), h, .02); [antara((x - l / 2 + .3 * j, y - 1.8, z), (x - l / 2 + .3 * j, y - 1.8, z + 1.0), .025, h, seg=8) for j in range(int(l / .3))]
    z = 7.45 if dua else 3.75; [kubus((l + 1.6, .62, .12), (x, y - 2.3 + 4.5 * (i + .5) / 9, z + 2.3 * (i + .5) / 9), a, .04, (.47, 0, 0)) for i in range(9)]
def _pagar(x0, x1, y, w='#2f8f6b'):
    """Pagar sekolah: tembok rendah, pilar, dan jeruji."""
    t, b, q = mat('tembok pagar', '#f5e3b5', .85), mat('jeruji ' + w, w, .4, lapis=.5), mat('topi pilar', '#c9502f', .7); kubus((x1 - x0, .3, .7), ((x0 + x1) / 2, y, .35), t, .03); [kubus((x1 - x0, .06, .08), ((x0 + x1) / 2, y, z), b, .02) for z in (.95, 1.75)]; n = max(1, round((x1 - x0) / 3.4))
    for i in range(n + 1): x = x0 + (x1 - x0) * i / n; kubus((.44, .44, 2.05), (x, y, 1.02), t, .04); kubus((.58, .58, .14), (x, y, 2.1), q, .04)
    [antara((x0 + .24 * i, y, .7), (x0 + .24 * i, y, 2.0), .028, b, seg=8) for i in range(1, int((x1 - x0) / .24))]
def u8s_rem():
    """Motor merah melaju ke kanan di depan sekolah, mendekati zebra cross; dua murid menunggu di seberang; rambu 30."""
    _aspal8(-4.9, 2.3, henti=(2.2, 6.4)); z = mat('zebra', '#fbf9f1', .8); [kubus((3.1, .62, .02), (4.4, -4.3 + 1.03 * i, .004), z, 0) for i in range(7)]
    kubus((120, .34, .3), (0, 2.47, .05), mat('tepi trotoar', '#e9e3d6', .85), .04); kubus((120, 3.2, .26), (0, 4.2, .05), mat('trotoar', '#d8c7a6', .9, benjol=.2, frek=8, ragam=.3, gelap='#c6b38f'), .02); [kubus((.03, 3.2, .02), (-24 + 1.6 * i, 4.2, .175), mat('nat', '#b7a585', .9), 0) for i in range(32)]
    X, Y = -3.1, .75
    with Kumpul() as g: _motor()
    induk(g.isi, (X, Y, 0), skala=U); _pengendara(_tempat((X, Y, 0)), topi='m#f4f4ef', baju='#7b4fa8', celana='#3a3f4c', pandang=(X + 8, Y, 1.6))
    _berdiri(3.75, 3.1, .18, -pi / 2 - .25, tas='#2f9a7a', langkah=.12, pandang=(X, Y, 1.9), tangan=((3.45, 2.76, 1.42), None), **AKU); _berdiri(5.05, 3.25, .18, -pi / 2 - .3, tas='#7a4a8c', langkah=.1, pandang=(X, Y, 1.9), gaya='kuncir', **TEMAN)
    _rambu(.75, 2.95, .1, .78, '30', 4.05); _pagar(-24, 1.6, 6.0); _pagar(7.6, 28, 6.0); kubus((120, 60, .1), (0, 35, -.02), mat('halaman', '#9ecb6c', .95, ragam=.3, gelap='#82b554', frek=1), 0); kubus((6, 12, .06), (4.6, 11, .03), mat('jalan masuk', '#dccfae', .9), .01)
    _sekolah(3.5, 13.0, 32, False); _bendera(8.9, 9.0, 0, 6.5, 1.15); [pohon(x, y, 0, s) for x, y, s in ((-7.2, 9.4, 1.35), (-14, 10, 1.6), (14.8, 9.6, 1.5), (-24, 14, 2.2), (26, 14, 2.2))]; rumput(-24, 28, 6.3, 7.4, 6000, mat('rumput sekolah', '#86c04e', .8, ragam=.5, gelap='#5a9038'), (.2, .5), 0, .03)
    _awan(-13, 60, 12.7, 1.5, 2); _awan(17, 62, 13.4, 1.2, 4); _cerah((.5, .62, -.72), 3.3); kamera((-1.6, -13.0, 3.1), (.7, 0, 1.95), 37); return dict(terang=.1)
def _perosotan(P, w, lebar=1.6, dalam=.40):
    """Perosotan berbentuk palung yang mengikuti titik-titik P (x, z); pengunjungnya duduk di garis P."""
    H = [Vector((x, 0, z)) for x, z in _lengkung(P, 10)]; m = mat('perosotan ' + w, w, .38, lapis=.35, pijar=.10); N = len(H); T = [(H[min(i + 1, N - 1)] - H[max(i - 1, 0)]).normalized() for i in range(N)]; A = [Vector((-t.z, 0, t.x)) * (1 if t.x > 0 else -1) for t in T]
    lembar(lambda i, j: tuple(H[round(i * (N - 1))] + A[round(i * (N - 1))] * dalam * (1 - cos(pi * (j - .5) * .96)) + Vector((0, lebar / 2 * sin(pi * (j - .5) * .96), 0))), N - 1, 20, m, tebal=.09); [pipa([tuple(h + a * dalam * .94 + Vector((0, s * lebar / 2, 0))) for h, a in zip(H[::3] + [H[-1]], A[::3] + [A[-1]])], .085, m) for s in (-1, 1)]; return H, T, A
def _cipratan(x, y, z, R=1.0, H=1.7, n=420, benih=6):
    """Air yang terlempar dari kolam: mahkota air, tetesan, dan buih."""
    r = _acak(benih); m = mat('air cipratan', '#dff5ff', .08, lapis=1, pijar=.3, sss=.2); b = mat('buih', '#ffffff', .7, pijar=.35, benjol=.8, frek=5, jarak=.08); D = []
    for i in range(18):
        a = 2 * pi * i / 18 + r.uniform(-.1, .1); h = H * r.uniform(.55, 1); q = R * r.uniform(.75, 1.05); c, s = cos(a), sin(a); P = [(x + c * q * k, y + s * q * k, z + h * (1 - (1 - v) ** 2)) for k, v in ((.72, 0), (.86, .4), (1.06, .75), (1.32, 1.0))]; pipa(P, .20, m, ujung=lambda t: 1.15 - 1.05 * t, sisi=4); D += [(P[-1][0] + c * r.uniform(-.1, .5), P[-1][1] + s * r.uniform(-.1, .5), P[-1][2] + r.uniform(-.25, .35), r.uniform(.03, .09)) for _ in range(5)]
    for _ in range(n): a, v, t = r.uniform(0, 2 * pi), r.uniform(.5, 1), r.uniform(.12, .98); q = R * (.5 + 1.7 * t * r.uniform(.4, 1)); D.append((x + q * cos(a), y + q * sin(a), z + 4 * H * 1.15 * v * t * (1 - t), r.uniform(.015, .055)))
    _butiran(D, m, bulat=2); bubut([(R * .55, -.05), (R * .8, .16), (R * 1.0, .24), (R * 1.2, .14), (R * 1.45, -.05)], b, (x, y, z), seg=64); [bola(r.uniform(.1, .22), (x + R * 1.35 * cos(a) * r.uniform(.7, 1.15), y + R * 1.35 * sin(a) * r.uniform(.7, 1.15), z), b, (1.3, 1.3, .45), 14, goyang=.2) for a in [2 * pi * i / 26 for i in range(26)]]
def _payung(x, y, z, r, t, w1, w2='#ffffff'):
    """Payung kolam bergaris dua warna."""
    antara((x, y, z), (x, y, z + t), .05, mat('tiang payung', '#f4f4f0', .4)); [bubut([(0, r * .42), (r * .35, r * .36), (r * .75, r * .16), (r, 0), (r * .98, -.03), (r * .74, r * .13), (0, r * .39)], mat('payung ' + w, w, .8), (x, y, z + t - r * .30), a0=2 * pi * i / 12, a1=2 * pi * (i + 1) / 12, seg=6) for i, w in enumerate((w1, w2) * 6)]
def u8s_perosotan():
    """Dua perosotan setinggi yang sama dari satu menara: biru yang curam ke kiri dan kuning yang landai ke kanan. Seorang anak dengan ban merah meluncur di yang landai; air di ujung yang curam baru saja terciprat."""
    h = 3.75; air = mat('air kolam', '#2fb6d8', .06, lapis=1, benjol=.25, frek=1.6, jarak=.08, ragam=.35, gelap='#1f9cc6', frek2=.6, pijar=.12); _medan(lambda x, y: .05 * _derau(x, y, .7) + .025 * _derau(x, y, 2.2, 2) + sum(.05 * sin(5.5 * d - .5) * math.exp(-d * .45) for d in [((x + 5.05) ** 2 + (y / 1.0) ** 2) ** .5] if d > 1), -16, 18, -11, 4.2, 220, 130, air)
    _perosotan([(-.55, h + .02), (-1.05, h - .08), (-1.65, h - .95), (-2.25, 1.75), (-2.8, .85), (-3.4, .46), (-4.05, .40)], '#2f7be0'); H, T, A = _perosotan([(.75, h + .02), (1.4, h - .10), (2.6, h - .85), (3.9, h - 1.65), (5.2, h - 2.35), (6.4, .82), (7.2, .48), (7.9, .40)], '#ffb30f')
    # menara
    p, q = mat('tiang menara', '#f4f6f8', .35, lapis=.6), mat('lantai menara', '#e4573c', .5, lapis=.3); kubus((1.75, 1.9, .16), (.1, .05, h - .10), q, .05); [antara((x, y, -.4), (x, y, h + (2.0 if y > 0 else 1.05)), .085, p) for x in (-.68, .88) for y in (-.82, .92)]
    [antara((-.68, y, z), (.88, y, z), .05, p) for y in (-.82, .92) for z in (h + .5, h + 1.02)]; bubut([(0, .8), (1.0, .27), (1.55, 0), (1.5, -.04), (.95, .2), (0, .72)], mat('atap menara', '#e4573c', .7), (.1, .92, h + 1.95), seg=4 * 12)
    [kubus((1.1, .46, .09), (.1, 1.25 + .42 * i, h - .32 - .37 * i), q, .02) for i in range(9)]; [antara((x, 1.0, h - .05), (x, 5.0, .1), .06, p) for x in (-.5, .7)]
    for x, z in ((-2.3, 1.45), (-3.6, .30), (2.9, h - 1.2), (5.2, h - 2.52), (7.2, .32)): [antara((x, y, -.5), (x, y, z), .07, p) for y in (-.5, .5)]; kubus((.16, 1.3, .1), (x, 0, z - .02), p, .03)
    # anak di ban
    i = round(len(H) * .47); c = H[i] + A[i] * .46; t, a = T[i], A[i]; g = lambda e, y, n: tuple(c + t * e + a * n + Vector((0, y, 0))); mr, pt = mat('ban renang', '#e2362c', .3, lapis=.8), mat('pita ban', '#ffffff', .4, lapis=.6)
    pipa([g(.58 * cos(b), .55 * sin(b), 0) for b in [2 * pi * j / 32 for j in range(32)]], .235, mr, siklik=True); [pipa([tuple(c + (t * cos(b) + Vector((0, sin(b), 0))) * (.56 + .235 * cos(v)) + a * .235 * sin(v)) for v in [2 * pi * j / 12 for j in range(12)]], .035, pt, siklik=True) for b in (.8, 2.35, 3.9, 5.5)]
    d = c + Vector((-.05, 0, .30)); _boneka(tuple(d), [g(1.02, -.2, .22), g(1.02, .2, .22)], [(d.x + .30, -.62, d.z + 1.52), (d.x + .1, .66, d.z + 1.55)], leher=(-.18, 1.72), lengan=.5, sepatu='#c98d62', siku=((.3, -1, 0), (.3, 1, 0)), **{**AKU, 'celana': '#2f8f7a'})
    _cipratan(-5.05, .1, .02, 1.05, 1.9, 520)
    # bola pantai dan tepi kolam
    for i, w in enumerate(('#e4573c', '#fdfcf7', '#f2b632', '#fdfcf7', '#2f9a7a', '#fdfcf7')): bubut([(.52 * sin(pi * j / 24), -.52 * cos(pi * j / 24)) for j in range(25)], mat('bola pantai %d' % i, w, .3, lapis=.7), (4.9, -4.6, .34), a0=2 * pi * i / 6, a1=2 * pi * (i + 1) / 6, seg=10, rot=(.5, .35, .3), tutup=False)
    kubus((60, 1.0, .5), (0, 4.7, .02), mat('tepi kolam', '#fbf6ea', .7, benjol=.1), .08); kubus((60, 30, .3), (0, 20, .05), mat('lantai kolam', '#ecd9b4', .85, benjol=.15, frek=6, ragam=.25, gelap='#dcc59b'), .02); [kubus((.44, .06, .16), (-20 + .5 * i, 4.19, .12), mat('ubin tepi', '#2c86c8', .3, lapis=.6), .01) for i in range(84)]
    _payung(-8.4, 8.6, .2, 1.9, 3.3, '#e4573c'); _payung(11.2, 9.2, .2, 2.0, 3.4, '#2f9a7a')
    for x, w in ((-7.0, '#f2b632'), (12.3, '#e4573c')): kubus((.85, 2.3, .14), (x, 8.0, .62), mat('kursi kolam ' + w, w, .7), .05); kubus((.85, 1.2, .14), (x, 9.5, 1.0), mat('kursi kolam ' + w, w, .7), .05, (.75, 0, 0)); [antara((x + e, y, .2), (x + e, y, .6), .04, p) for e in (-.35, .35) for y in (7.1, 8.9)]
    for x, y, t, d in ((-11.5, 13, 6.6, 1.0), (-3.6, 15, 7.6, -.9), (3.6, 15.5, 7.0, -.8), (10.6, 14, 6.8, .9), (17, 14, 7, .8)): _kelapa(x, y, .2, t, d, 1.4)
    pm = mat('pagar tanaman', '#5fa84a', .9, benjol=1, frek=4, jarak=.15, ragam=.6, gelap='#3f8436'); [bola(1.35, (-20 + 2.0 * i, 17.5, 1.0), pm, (1, .8, 1), 24, goyang=.16) for i in range(21)]; _awan(-10, 60, 16, 2.6, 2); _awan(15, 66, 20, 3.0, 4); _awan(30, 60, 13, 2.2, 7)
    _cerah((.45, .7, -.72), 3.4); kamera((1.0, -15.5, 4.3), (1.05, 0, 2.36), 35.5); return dict(terang=.1)
def u8s_tangga():
    """Tangga sekolah: seorang anak berjalan santai di tangga bawah, temannya berlari melangkahi dua anak tangga di tangga atas."""
    n1, n2, dx, dz = 7, 8, .66, .34; x1 = -7.4; z0 = 0; xb = x1 + n1 * dx; zb = n1 * dz; xc = xb + 2.5; xd = xc + n2 * dx; zd = zb + n2 * dz; y0, y1 = -1.25, 1.75
    tr, mk, sm = mat('teraso', '#f3eadb', .4, lapis=.35, ragam=.25, gelap='#ddd0bb', frek2=9), mat('muka anak tangga', '#58b394', .6, lapis=.2), mat('sisi tangga', '#fdf8ec', .8)
    for a, b, n in ((x1, z0, n1), (xc, zb, n2)):
        for i in range(n): x, z = a + dx * i, b + dz * (i + 1); kubus((dx + .06, y1 - y0, .09), (x + dx / 2 - .03, (y0 + y1) / 2, z - .045), tr, .02); kubus((.05, y1 - y0, dz - .08), (x + .03, (y0 + y1) / 2, z - dz / 2 - .05), mk, .005)
        P = [(a, b - .28)] + [q for i in range(n) for q in ((a + dx * i, b + dz * (i + 1) - .1), (a + dx * (i + 1), b + dz * (i + 1) - .1))] + [(a + dx * n, b + dz * n - .55), (a + .35, b - .28)]; profil(P, y1 - y0 - .04, sm, (y0 + y1) / 2, 0)
    kubus((xc - xb + .1, y1 - y0, .42), ((xb + xc) / 2 + .05, (y0 + y1) / 2, zb - .21), sm, .02); kubus((xc - xb, y1 - y0 + .04, .07), ((xb + xc) / 2, (y0 + y1) / 2, zb - .03), tr, .02); kubus((9, y1 - y0, .46), (xd + 4.5, (y0 + y1) / 2, zd - .23), sm, .02); kubus((9, y1 - y0 + .04, .07), (xd + 4.5, (y0 + y1) / 2, zd - .03), tr, .02)
    # pegangan tangga di sisi dinding
    hj = mat('pegangan', '#1f9a6e', .3, lapis=.8); yp = y1 - .22; tp = 1.55; J = [(x1 - .1, z0), (xb + .15, zb), (xc, zb), (xd + .1, zd), (xd + 9, zd)]; pipa([(x, yp, z + tp) for x, z in J], .075, hj, jenis='POLY'); pipa([(x, yp, z + tp * .52) for x, z in J], .035, hj, jenis='POLY')
    for (a, b), (c, d) in zip(J, J[1:]): k = max(1, round((c - a) / 1.32)); [antara((a + (c - a) * i / k, yp, b + (d - b) * i / k - .05), (a + (c - a) * i / k, yp, b + (d - b) * i / k + tp), .04, hj) for i in range(k + 1)]
    # dinding, jendela, lantai bawah
    dd, yw = mat('dinding kuning', '#fbe39a', .9, benjol=.08, frek=14), 2.0; W = [(-7.2, -3.0, 4.1, 7.6), (-.9, 3.0, 6.0, 9.2)]; xs = [-16, -7.2, -3.0, -.9, 3.0, 16]; zs = [-1, 4.1, 6.0, 7.6, 9.2, 13]
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(zs, zs[1:]):
            if not any(p <= a and b <= q and r <= c and d <= s for p, q, r, s in W): kubus((b - a, .3, d - c), ((a + b) / 2, yw + .15, (c + d) / 2), dd, 0)
    ks = mat('kusen jendela', '#ffffff', .5, lapis=.3)
    for a, b, c, d in W: [kubus((.12, .34, d - c), (x, yw + .1, (c + d) / 2), ks, .02) for x in (a, (2 * a + b) / 3, (a + 2 * b) / 3, b)]; [kubus((b - a + .3, .4, .14), ((a + b) / 2, yw + .08, z), ks, .03) for z in (c, d)]; kubus((b - a, .3, .07), ((a + b) / 2, yw + .1, c + (d - c) * .62), ks, .01)
    kubus((40, 12, .2), (0, -2, z0 - .1), mat('lantai bawah', '#e9d9c0', .35, lapis=.4, ragam=.2, gelap='#d9c5a6'), 0); kubus((40, .08, 1.5), (0, yw - .03, .75), mat('dinding bawah', '#8fd0b2', .85), .01); kubus((40, .1, .1), (0, yw - .04, 1.52), ks, .01)
    p = kayu('pintu kelas', '#b8743f', '#7f4c28', 1, 'Z'); kubus((1.75, .14, 3.5), (3.6, yw - .06, 1.75), ks, .02); kubus((1.5, .16, 3.34), (3.6, yw - .09, 1.67), p, .02); kubus((.9, .18, .8), (3.6, yw - .1, 2.5), mat('kaca pintu', '#bfe3ef', .1, lapis=.6), .02); bola(.075, (4.15, yw - .24, 1.55), _besi('#e2c15a', .25), seg=20)
    bubut([(0, 0), (.42, 0), (.55, .75), (.6, .78), (.6, .9), (.5, .9), (.48, .8), (0, .8)], mat('pot', '#d2653a', .7), (6.3, .9, 0)); [lembar(lambda i, j, a=a, L=L: (6.3 + cos(a) * L * j * .75 + sin(a) * .20 * (i - .5) * 2 * sin(pi * min(1, j + .05)) ** .7, .9 + sin(a) * L * j * .75 - cos(a) * .20 * (i - .5) * 2 * sin(pi * min(1, j + .05)) ** .7, .75 + L * (1.35 * j - .75 * j * j)), 4, 12, mat('daun pot', '#4fa04a', .5, ragam=.4, gelap='#2f7a38')) for a, L in [(2.4 * k, 1.5 + .35 * (k % 3)) for k in range(13)]]
    for x, w in ((-2.15, '#3fa35a'), (-1.25, '#f0c02e'), (-.35, '#d9483b')): bubut([(0, 0), (.30, 0), (.38, .95), (.34, .95), (.28, .06), (0, .06)], mat('tong ' + w, w, .4, lapis=.5), (x, 1.35, 0)); bubut([(.41, .94), (.41, 1.02), (.30, 1.14), (.12, 1.2), (0, 1.2), (0, .98), (.36, .94), (.41, .94)], mat('tutup ' + w, campur(w, '#000000', .2), .4, lapis=.5), (x, 1.35, 0))
    # dinding berjendela di belakang kamera: tidak terlihat, tetapi cahaya paginya jatuh berpetak di dinding
    for a, b in zip([-60] + [-13.4 + 3.3 * i + e for i in range(8) for e in (0, 2.7)], [-13.4 + 3.3 * i + e for i in range(8) for e in (0, 2.7)] + [60]):
        for c, d in ((-3, 6.4), (6.4, 9.0), (9.0, 9.3), (9.3, 12.2), (12.2, 30)):
            if b - a > 1 and b - a < 2.75 and (c, d) in ((6.4, 9.0), (9.3, 12.2)): continue
            q = kubus((b - a, .1, d - c), ((a + b) / 2, -7.5, (c + d) / 2), mat('sekat', '#ffffff', 1), 0); q.visible_camera = q.visible_diffuse = q.visible_glossy = q.visible_transmission = False
    # dua anak
    f = lambda i, s=0: (x1 + dx * (i + .5), z0 + dz * (i + 1)) if s == 0 else (xc + dx * (i + .5), zb + dz * (i + 1))
    (a, za), (b, zb_) = f(2), f(3); hp = (a + .22, .0, za + 1.36); _boneka(hp, [(a - .02, -.14, za), (b, .16, zb_)], [(hp[0] - .30, -.55, hp[2] + .12), (hp[0] + .42, .52, hp[2] + .22)], leher=(.12, 1.75), tas='#d8322a', **AKU)
    (a, za), (b, zb_) = f(2, 1), f(4, 1); hp = (a + .72, .1, za + 1.30); _boneka(hp, [(a - .06, -.05, za + .10), (b - .02, .27, zb_)], [(hp[0] + .82, -.30, hp[2] + .98), (hp[0] - .32, .62, hp[2] + .42)], leher=(.75, 1.60), jinjit=(.6, 0), siku=((-.5, -.2, -1), (-1, .3, -.2)), tas='#3f8f86', pandang=(hp[0] + 6, -.6, hp[2] + 2.4), **TEMAN)
    kubus((90, .2, 60), (0, 30, 0), pijar('langit luar', '#8ccaff', 1.7), 0); [bola(r, (x, 9, z), mat('daun luar', '#6fb552', .9, benjol=.8, frek=3, jarak=.2, ragam=.6, pijar=.15), goyang=.18) for x, z, r in ((-7.4, 4.6, 1.9), (-4.8, 4.0, 1.6), (3.4, 6.4, 1.7))]
    langit([(-1, '#e6d8bd'), (0, '#fff4df'), (1, '#e9f2ff')], .62); matahari((.55, .95, -.52), 4.6, '#ffdc98', .7); lampu((-6, -7, 7), 480, 6, '#fff1da', (0, 0, 3)); lampu((8, -7, 5), 300, 6, '#e4eeff', (1, 0, 3)); kamera((-1.2, -14.6, 2.6), (-.25, 0, 3.55), 36.5); return dict(terang=.05)
def _pikap(w='#f7f8fa'):
    """Pikap bak terbuka, panjang 4,3 m. Lantai baknya setinggi 0,98 dari x = -2,1 sampai 0,66; pintu belakangnya terbuka mendatar sampai x = -2,52. Roda berjari-jari 0,31 di x = -1,3 dan 1,36."""
    c, g, d, h = mat('cat pikap', w, .3, lapis=1), mat('kaca mobil', '#22303f', .05, lapis=1), mat('plastik mobil', '#2a2d35', .6), mat('rangka pikap', '#3a3e48', .6, logam=.3); W = 1.62; k = lambda x, z: 1 - .13 * max(0, min(1, (z - 1.12) / .7)); lt = mat('lantai bak', '#8f98a6', .45, logam=.5, benjol=.2, frek=30)
    _badan([(.80, .36)] + _busur(1.36, .31, .40, 176, 4) + [(1.98, .36)] + _lengkung([(2.13, .42), (2.17, .62), (2.15, .95), (2.08, 1.12), (1.93, 1.42), (1.74, 1.76), (1.58, 1.87), (1.2, 1.91), (.86, 1.90), (.76, 1.82), (.74, 1.5), (.74, .5)], 5), W, c, .09, k, lipat=1.12); kubus((1.2, 1.1, .5), (1.36, 0, .62), h, .02)
    _badan([(.92, 1.16), (1.93, 1.16), (1.70, 1.66), (1.58, 1.74), (.92, 1.74)], W + .016, g, .012, k); _badan([(2.095, 1.16), (1.765, 1.76), (1.72, 1.72), (2.04, 1.13)], W * .86, g, .02, k); _badan([(.70, 1.2), (.76, 1.2), (.76, 1.72), (.70, 1.72)], W * .78, g, .02, k)
    for x, z0, z1 in ((.86, .5, 1.16), (1.86, .74, 1.16)): _badan([(x - .006, z0), (x + .006, z0), (x + .006, z1), (x - .006, z1)], W + .006, d, 0, k)
    kubus((.2, W + .05, .035), (1.02, 0, 1.02), d, .012); _badan([(1.98, .36), (2.16, .40), (2.2, .52), (2.18, .62), (1.98, .62)], W * .98, d, .04)
    # bak: lantai, dinding berusuk, pagar depan, pintu belakang yang terbuka
    z = .98; kubus((2.80, W, .07), (-.72, 0, z - .035), lt, .01); [kubus((2.74, .05, .025), (-.72, y, z + .008), c, .008) for y in (-.6, -.3, 0, .3, .6)]; [kubus((3.0, .09, .13), (-.62, y, .80), h, .02) for y in (-.42, .42)]; [kubus((.08, W * .96, .08), (x, 0, .90), h, .02) for x in (-2.0, -1.55, -1.0, -.4, .2, .6)]
    for s in (-1, 1): kubus((2.80, .045, .36), (-.72, s * (W / 2 - .02), z + .17), c, .012); [kubus((.06, .03, .34), (-2.02 + .43 * i, s * (W / 2 + .012), z + .17), c, .01) for i in range(7)]; kubus((2.84, .075, .05), (-.72, s * (W / 2 - .02), z + .37), c, .02)
    kubus((.05, W, .52), (.67, 0, z + .25), c, .012); [antara((.67, y, z + .5), (.67, y, z + .95), .02, d) for y in (-.72, -.36, 0, .36, .72)]; antara((.67, -.76, z + .95), (.67, .76, z + .95), .025, d)
    kubus((.40, W - .1, .05), (-2.32, 0, z - .03), c, .012); [kubus((.03, W - .14, .035), (-2.18 - .1 * i, 0, z + .006), lt, .006) for i in range(4)]; [pipa([(-2.1, s * (W / 2 - .03), z + .33), (-2.26, s * (W / 2 - .04), z + .15), (-2.46, s * (W / 2 - .08), z + .0)], .012, d) for s in (-1, 1)]
    # lampu, spatbor, roda
    m, p, o = mat('lampu merah', '#d8261c', .15, lapis=1, pijar=.35), mat('lampu putih', '#fff6da', .1, lapis=1, pijar=.7), mat('lampu sein', '#f3a52c', .15, lapis=1, pijar=.3); kubus((.06, W * .92, .07), (-2.10, 0, .62), d, .02); kubus((.02, .42, .13), (-2.14, 0, .64), mat('pelat nomor', '#f1f1ec', .6), .005)
    for s in (-1, 1):
        kubus((.06, .26, .12), (-2.11, s * .62, .78), m, .02); kubus((.065, .09, .12), (-2.11, s * .43, .78), o, .02); kubus((.07, .34, .17), (2.13, s * .58, .84), p, .04, (0, .05, 0)); kubus((.1, .2, .16), (1.95, s * 1.0, 1.24), d, .05); antara((1.92, s * .78, 1.18), (1.94, s * .95, 1.22), .018, d)
        [_roda(x, s * .69, .31, .31, .2, '#e8eaee', 8, s) for x in (-1.3, 1.36)]; pipa([(-1.3 + .42 * cos(a), s * .69, .33 + .42 * sin(a)) for a in [pi * i / 8 for i in range(9)]], .025, d)
    return U
def _tiru(isi, pos, rot=0, s=1):
    """Salinan sekelompok benda yang memakai jala yang sama."""
    b = []
    for o in isi:
        n = o.copy(); n.parent = None; kol.objects.link(n); b.append(n)
    return induk(b, pos, (0, 0, rot), s)
def u8s_bak():
    """Halaman bengkel: pikap putih dengan pintu bak terbuka, motor merah yang mogok di belakangnya, dan dua orang yang memandangi baknya."""
    X = -2.7
    with Kumpul() as g: _pikap()
    induk(g.isi, (X, .4, 0), (0, 0, pi), U); T = _tempat((X, .4, 0), pi)
    mx, my = 5.0, .3; Q = _tempat((mx, my, 0), pi)
    with Kumpul() as g: _motor(tegak=True)
    induk(g.isi, (mx, my, 0), (0, 0, pi), U)
    kn, kr = Q(.345, .29, 1.02), Q(.345, -.29, 1.02)
    # AKU memegang setir dari sisi dekat kamera, TEMAN berpikir di samping bak
    _boneka((mx + .10, my - 1.10, 1.32), [(mx + .16, my - 1.02, 0), (mx + .02, my - 1.24, 0)], [(kn[0] + .02, kn[1] - .02, kn[2] + .06), Q(-.25, .13, .84)], leher=(.18, 1.74), hadap=pi - .35, pandang=T(-1.2, 0, 1.3), siku=((-.3, -.6, -1), (-.3, .8, -.8)), **AKU)
    tx, ty = 2.35, -.75; _boneka((tx, ty, 1.32), [(tx + .10, ty + .15, 0), (tx - .06, ty - .15, 0)], [(tx - .02, ty + .46, 1.36), (tx - .40, ty - .12, 2.14)], hadap=pi - .12, pandang=T(-.9, 0, 1.3), siku=((.6, 1, .2), (.1, -.35, -1)), **TEMAN)
    # dinding bengkel, pintu gulung, papan perkakas
    d1, d2, bs = mat('dinding bengkel', '#5fb3a8', .85, benjol=.12, frek=12), mat('dinding bengkel bawah', '#2f7f7a', .85), mat('besi abu', '#aab2be', .4, logam=.6); y = 6.0; kubus((60, .3, 8.5), (0, y + .15, 4.25), d1, 0); kubus((60, .06, 1.35), (0, y - .02, .67), d2, .01)
    pg = mat('pintu gulung', '#e8b83a', .45, lapis=.3); kubus((6.6, .2, 6.2), (-7.4, y - .04, 3.1), mat('kusen gulung', '#f4efe2', .7), .03); [kubus((6.0, .1, .27), (-7.4, y - .16, .16 + .3 * i), pg, .06) for i in range(20)]
    kp = kayu('papan perkakas', '#d9a868', '#b07f45', .7, 'X'); G = -1.55; kubus((4.4, .12, 2.3), (1.7 + G, y - .08, 4.35), kp, .03); [kubus((4.6, .16, .1), (1.7 + G, y - .1, z), bs, .02) for z in (3.18, 5.52)]
    for i, (w, l) in enumerate((('#cfd5de', 1.5), ('#cfd5de', 1.3), ('#cfd5de', 1.1))): x = -.05 + G + .48 * i; m = _besi(w); antara((x, y - .2, 5.0), (x, y - .2, 5.0 - l), .05, m); pipa([(x - .13, y - .2, 5.27), (x - .16, y - .2, 5.08), (x, y - .2, 4.97), (x + .16, y - .2, 5.08), (x + .13, y - .2, 5.27)], .055, m); cincin_ = pipa([(x + .11 * cos(a), y - .2, 5.0 - l - .1 + .11 * sin(a)) for a in [2 * pi * j / 10 for j in range(10)]], .045, m, siklik=True)
    for x, w in ((1.75, '#d8322a'), (2.2, '#f0c02e'), (2.65, '#2f9a5b')): x += G; antara((x, y - .2, 5.2), (x, y - .2, 4.55), .095, mat('gagang obeng ' + w, w, .3, lapis=.6)); antara((x, y - .2, 4.55), (x, y - .2, 3.7), .03, _besi('#dfe3ea'))
    antara((3.25 + G, y - .2, 5.15), (3.25 + G, y - .2, 3.75), .05, kayu('gagang palu', '#c98a4b', '#8e5a2c', 1, 'Z')); kubus((.55, .2, .24), (3.25 + G, y - .2, 5.15), _besi('#7d8490', .35), .05)
    # papan panjang dan gulungan tali yang bersandar, ban bekas, peti perkakas
    pp = kayu('papan panjang', '#e6b473', '#bd8347', .7, 'Z'); kubus((.74, .13, 5.5), (3.75, y - .72, 2.70), pp, .02, (-.20, -.07, 0)); tl, r = mat('tali tambang', '#e9d3a0', .95, benjol=1, frek=26, jarak=.04, ragam=.4, gelap='#c2a468', frek2=18), _acak(2)
    antara((6.75, y - .1, 4.35), (6.75, y - .5, 4.42), .06, _besi('#7d8490', .35)); [pipa([(6.75 + e + a * cos(q), y - .16 - .05 * k + .03 * sin(3 * q), 4.42 - c + c * sin(q)) for q in [2 * pi * v / 18 for v in range(18)]], .058, tl, siklik=True) for k, (a, c, e) in enumerate([(.50 + r.uniform(-.07, .07), .78 + r.uniform(-.06, .10), r.uniform(-.04, .04)) for _ in range(8)])]; [pipa([(6.75 + e + .10 * cos(q), y - .36 + .30 * cos(q), 2.92 + .20 * sin(q)) for q in [2 * pi * v / 12 for v in range(12)]], .058, tl, siklik=True) for e in (-.22, -.10, .02, .14)]
    for z, dx in ((0, 0), (.42, .06), (.84, -.05)): bubut([(.38, 0), (.72, 0), (.82, .08), (.82, .32), (.72, .4), (.38, .4), (.44, .34), (.46, .2), (.44, .06), (.38, 0)], mat('ban bekas', '#2b2d34', .85, benjol=.5, frek=14), (8.0 + dx, y - 1.1, z), seg=48)
    kubus((60, 30, .2), (0, -4, -.1), mat('lantai semen', '#d2ccc0', .8, benjol=.25, frek=5, ragam=.35, gelap='#b9b2a5', frek2=.8), 0); [kubus((60, .035, .012), (0, -9 + 3.2 * i, .002), mat('nat semen', '#a8a195', .9), 0) for i in range(5)]; [kubus((.035, 30, .012), (-14 + 3.4 * i, -4, .002), mat('nat semen', '#a8a195', .9), 0) for i in range(10)]
    langit([(-1, '#cbbfae'), (0, '#fdf3df'), (1, '#bfe0ff')], .75); matahari((.42, .72, -.72), 3.3, '#ffe6bd', 1.5); kamera((4.2, -13.6, 4.3), (.45, 0, 1.92), 36.5); return dict(terang=.1)
def _kol(w='#8fc85a', g='#5f9f45', hati='#cfe69a', n=9):
    """Tanaman kol: hati di tengah dan daun lebar yang membuka; jari-jarinya 0,5."""
    m = mat('daun kol ' + w, w, .55, benjol=.35, frek=8, jarak=.03, ragam=.45, gelap=g, frek2=3); bola(.25, (0, 0, .28), mat('hati kol ' + hati, hati, .5, benjol=.4, frek=6, jarak=.03), (1, 1, .92), 24, goyang=.1)
    for k in range(n):
        a = 2.4 * k; t = .55 + .5 * (k / n); lembar(lambda i, j: ((.10 + .46 * t * j) * cos(a + (i - .5) * 1.7 * sin(pi * min(1, .25 + j * .72))), (.10 + .46 * t * j) * sin(a + (i - .5) * 1.7 * sin(pi * min(1, .25 + j * .72))), .08 + .40 * (1.15 - .55 * t) * j ** .8 + .10 * (1 - j) + .03 * sin(9 * i + k) * j), 8, 7, m, tebal=.012)
def _cabai():
    """Tanaman cabai setinggi 1,3 dengan buah merah."""
    r = _acak(9); b, d, c = mat('batang cabai', '#6f9a4a', .7), mat('daun cabai', '#4f9d45', .55, ragam=.4, gelap='#35752f'), mat('cabai', '#d9251c', .25, lapis=.8); antara((0, 0, 0), (0, 0, .75), .03, b)
    for k in range(26): a, q, z = r.uniform(0, 6.3), r.uniform(.1, .42), r.uniform(.5, 1.25); lembar(lambda i, j: ((i - .5) * .16 * sin(pi * min(1, .1 + j)), j * .34, -.12 * j * j), 4, 6, d, (q * cos(a), q * sin(a), z), (r.uniform(-.3, .5), 0, a - pi / 2))
    for k in range(9): a, q, z = 2.4 * k, r.uniform(.24, .40), r.uniform(.6, 1.0); pipa([(q * cos(a), q * sin(a), z), (q * 1.12 * cos(a), q * 1.12 * sin(a), z - .11), (q * 1.1 * cos(a), q * 1.1 * sin(a), z - .25)], .035, c, ujung=lambda t: 1.1 - .85 * t)
def u8s_batu():
    """Kebun sayur pagi hari: petani bercaping dan seorang anak memandangi batu besar yang setengah terbenam. Sebatang kayu dan sebuah batu kecil tergeletak di dekatnya."""
    r = _acak(8)
    def tanah(x, y):
        q = (x + 30.6) % 2.6 - 1.3; b = min(1, max(0, (y - 2.6) / .7)); z = .34 * b * max(0, 1 - (abs(q) / .92) ** 4) + .05 * _derau(x, y, .9) + .025 * _derau(x, y, 3, 2); d = ((x + .1) ** 2 + (y - .1) ** 2 * 2.6) ** .5; return z + .09 * math.exp(-((d - .47) / .18) ** 2) * (1 + .5 * _derau(x, y, 1.4, 5))
    _medan(tanah, -20, 20, -8, 26, 360, 260, mat('tanah kebun', '#8a5a3a', .95, benjol=1, frek=7, jarak=.09, ragam=.6, gelap='#5f3a24', frek2=1.6)); bt = r.uniform
    [_gumpal(bt(-8, 8), bt(-4.5, 2.2), .03, bt(.05, .13), '#7a4d30') for _ in range(60)]
    # batu
    b = mat('batu kali', '#9aa1a8', .85, benjol=.9, frek=4, jarak=.07, ragam=.6, gelap='#6b7178', frek2=1.6); bola(.54, (-.1, .1, .27), b, (1.06, .56, .82), 96, (0, .10, .12), goyang=.22, frek=2.0); bola(.23, (2.50, -1.75, .11), b, (1.2, .95, .8), 40, goyang=.26, frek=1.7)
    pipa([(-3.35, -1.75, .15), (-1.6, -2.0, .16), (.2, -2.1, .15), (1.85, -2.3, .15)], .11, mat('kayu bulat', '#cf9c66', .8, benjol=.8, frek=9, jarak=.03, ragam=.5, gelap='#94683c', frek2=5), ujung=lambda t: 1.12 - .22 * t); [silinder(q, .02, p, mat('ujung kayu', '#f0cf9a', .8), .004, (0, pi / 2, a)) for p, q, a in (((-3.355, -1.75, .15), .115, -.14), ((1.855, -2.3, .15), .092, -.14))]
    # petani dan anak
    px, py = -1.52, .20; _boneka((px, py, 1.47), [(px - .12, py - .20, .02), (px + .10, py + .24, .02)], [(px + .30, py - .62, 1.72), (px - .30, py + .62, 1.42)], hadap=-.18, pandang=(1.0, -.1, 1.0), s=1.12, topi='caping', baju='#f3ead4', celana='#7a5a40', sepatu='#a5734d', kulit='#a5734d', lengan=1, siku=((-.6, -.6, -1), (-1, .7, 0)))
    c = kayu('gagang cangkul', '#d29a5c', '#99642f', 1, 'Z'); antara((px + .30, py - .62, 2.35), (px + .36, py - .66, .1), .055, c); lembar(lambda i, j: (px + .38 - .72 * j, py - .66 + (i - .5) * .5, .30 - .20 * j - .06 * j * j), 4, 8, _besi('#8f97a3', .35), tebal=.05); silinder(.1, .16, (px + .355, py - .66, .22), _besi('#7a828f', .4), .02)
    ax, ay = 1.40, .35; _boneka((ax, ay, 1.10), [(ax + .06, ay + .24, .02), (ax - .02, ay - .24, .02)], [(ax - .46, ay + .26, .80), (ax - .50, ay - .24, .80)], leher=(1.12, 1.28), hadap=pi + .10, pandang=(-.2, -.2, .5), lutut=((1, .2, 0), (1, -.2, 0)), siku=((-.2, -.7, .4), (-.2, .7, .4)), topi=None, **AKU)
    # sayuran di bedengan
    with Kumpul() as k1: _kol()
    with Kumpul() as k2: _kol('#a5669a', '#7a4478', '#c99ac0')
    with Kumpul() as k3: _cabai()
    with Kumpul() as k4: _kol('#b9dd5f', '#86b53f', '#e6f3a8', 12)
    J = {-4: k1, -3: k4, -2: k3, -1: k1, 0: k2, 1: k4, 2: k1, 3: k3, 4: k2, 5: k1, -5: k2, 6: k4, -6: k1}
    for j, k in J.items():
        x = 2.6 * j - .6 + 0; x = -30.6 + 1.3 + 2.6 * round((2.6 * j + 29.3) / 2.6); y = 3.6
        while y < 24:
            for e in ((-.42, .42) if k is not k3 else (0,)): _tiru(k.isi, (x + e + r.uniform(-.06, .06), y + r.uniform(-.08, .08), .30), r.uniform(0, 6.3), r.uniform(1.0, 1.25) * (.95 if k is not k3 else 1.15))
            y += 1.12 if y < 12 else 1.5
    for k in (k1, k2, k3, k4): [bpy.data.objects.remove(o_, do_unlink=True) for o_ in k.isi]
    kubus((160, 60, .2), (0, 56, -.05), mat('ladang jauh', '#8fbf62', .95, ragam=.4, gelap='#6fa04a', frek=.6), 0); _bukit(((-34, 100, 30, 6), (10, 110, 36, 7.2), (50, 102, 28, 5.4)), '#8fc0ae', '#74a596'); [pohon(x, y, 0, s) for x, y, s in ((-13, 29, 2.6), (15, 30, 2.8), (-21, 34, 3.0), (24, 33, 2.8))]
    # gubuk
    km = kayu('gubuk', '#c08a52', '#8a5c30', .7, 'Z'); [kubus((.22, .22, 3.0), (7.2 + a, 27.5 + e, 1.5), km, .03) for a in (-1.7, 1.7) for e in (-1.2, 1.2)]; kubus((3.9, 3.0, .2), (7.2, 27.5, 1.2), km, .03); [kubus((4.9, 2.35, .28), (7.2, 27.5 + s * .95, 3.55), mat('atap rumbia', '#c9a15a', .95, benjol=1, frek=10, jarak=.08, ragam=.5, gelap='#94713a'), .06, (-s * .62, 0, 0)) for s in (-1, 1)]; _pisang(-6.4, 27, 0, 1.9); _pisang(-8.2, 28.5, 0, 1.6)
    _awan(-15, 80, 10.6, 1.5, 2); _awan(8.5, 84, 11.4, 1.7, 5); langit([(-1, '#a98f6c'), (0, '#ffe6bf'), (.16, '#ffe9cf'), (.5, '#9fd0f4'), (1, '#5fa6e4')], .8, ([(-1, '#d9c9a4'), (0, '#ffe0a8'), (.035, '#ffe6c4'), (.10, '#a5d6f7'), (.25, '#6fb4ee'), (1, '#3f8bdc')], 1.05)); matahari((.72, .30, -.50), 3.6, '#ffd79a', 1.5); lampu((5, -9, 6), 260, 6, '#dfeaff', (0, 0, 1)); kamera((-.3, -9.9, 2.95), (.0, 0, 1.40), 36); return dict(terang=.12)
def _bus(w='#f7c52e'):
    """Bus kecil, panjang 7 dan tinggi 2,9 m; jalan di z = 0."""
    c, g, d = mat('cat bus', w, .3, lapis=.8), mat('kaca mobil', '#22303f', .05, lapis=1), mat('plastik mobil', '#2a2d35', .6); W = 2.2; _badan([(-3.45, .4), (3.35, .4), (3.5, .7), (3.48, 1.5), (3.25, 2.6), (3.0, 2.86), (-3.2, 2.9), (-3.48, 2.65), (-3.5, .7)], W, c, .16); [_badan([(a, 1.5), (a + 1.02, 1.5), (a + 1.02, 2.35), (a, 2.35)], W + .03, g, .02) for a in (-3.2, -2.05, -.9, .25, 1.4)]; _badan([(3.52, 1.45), (3.30, 2.55), (3.22, 2.5), (3.44, 1.42)], W * .88, g, .02); _badan([(-3.4, .95), (3.42, .95), (3.42, 1.12), (-3.4, 1.12)], W + .03, mat('pita bus', '#ffffff', .4), .02); [_roda(x, s * .98, .46, .46, .28, sisi=s) for x in (-2.1, 2.2) for s in (-1, 1)]; return U
def _pita(H, a, b, m, dz=0, tebal=0):
    """Pita sepanjang jalan H (titik x, y, z) di antara jarak a dan b ke kiri arah jalannya."""
    N = len(H); v = []
    for i in range(N): t = H[min(i + 1, N - 1)] - H[max(i - 1, 0)]; n = Vector((-t.y, t.x, 0)).normalized(); v += [H[i] + n * a + Vector((0, 0, dz)), H[i] + n * b + Vector((0, 0, dz))]
    return jala('pita', v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(N - 1)], m, sudut=0)
def u8s_kelok():
    """Jalan aspal berkelok lima kali di lereng hijau sampai ke menara pandang di puncak; mobil merah dan bus kuning di dua kelokan yang berbeda."""
    import numpy as np
    r = _acak(12); puncak = lambda x, y: 10.8 * math.exp(-((x / 12.5) ** 2 + ((y - 21) / 12.2) ** 2)) + 3.6 * math.exp(-(((x + 15) / 8) ** 2 + ((y - 27) / 9) ** 2)) + 4.4 * math.exp(-(((x - 17) / 8) ** 2 + ((y - 29) / 9) ** 2)) + .45 * _derau(x, y, .16) + .12 * _derau(x, y, .6, 3)
    P = [(-17, -1.5), (-9, -.6), (0, .9), (7.0, 2.3), (9.6, 3.9), (8.2, 5.7), (1, 6.4), (-5.6, 7.3), (-7.6, 8.9), (-6.2, 10.5), (0, 10.7), (4.7, 11.4), (6.9, 13.1), (5.3, 14.8), (.4, 14.9), (-3.0, 15.6), (-4.2, 16.8), (-2.9, 17.9), (.4, 18.0), (2.1, 18.9), (1.3, 20.0)]
    Q = _lengkung(P, 24); J, sisa = [Q[0]], .30
    for a, b in zip(Q, Q[1:]):
        l = math.dist(a, b); t = sisa
        while t <= l: J.append((a[0] + (b[0] - a[0]) * t / l, a[1] + (b[1] - a[1]) * t / l)); t += .30
        sisa = t - l
    z = [puncak(x, y) for x, y in J]
    for _ in range(90): z = [z[0]] + [(z[i - 1] + 2 * z[i] + z[i + 1]) / 4 for i in range(1, len(z) - 1)] + [z[-1]]
    for i in range(1, len(z)): z[i] = max(z[i], z[i - 1] + .006)
    H = [Vector((x, y, q)) for (x, y), q in zip(J, z)]; A = np.array([(p.x, p.y, p.z) for p in H]); nx, ny = 330, 230; x0, x1, y0, y1 = -30, 30, -9, 38; gx, gy = np.meshgrid(np.linspace(x0, x1, nx + 1), np.linspace(y0, y1, ny + 1)); G = np.array([puncak(a, b) for a, b in zip(gx.ravel(), gy.ravel())])
    d = ((gx.ravel()[:, None] - A[None, :, 0]) ** 2 + (gy.ravel()[:, None] - A[None, :, 1]) ** 2) ** .5; k = d.argmin(1); d = d.min(1); w = np.clip((d - 1.15) / 1.15, 0, 1); w = w * w * (3 - 2 * w); Z = (A[k, 2] - .13) * (1 - w) + G * w
    jala('lereng', list(zip(gx.ravel(), gy.ravel(), Z)), [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)], mat('lereng', '#8cc957', .95, benjol=.8, frek=5, jarak=.12, ragam=.6, gelap='#5fa03c', frek2=.7), sudut=0)
    putih = mat('marka', '#ffffff', .7, pijar=.15); _pita(H, -1.06, 1.06, mat('bahu jalan', '#d9c79f', .95), -.02); _pita(H, -.90, .90, mat('aspal gunung', '#5d6370', .9, benjol=.2, frek=12)); [_pita(H, s * .81, s * .73, putih, .015) for s in (-1, 1)]; [_pita(H[i:i + 5], -.045, .045, putih, .012) for i in range(0, len(H) - 5, 8)]
    # patok merah putih di tikungan
    for i in range(3, len(H) - 3, 2):
        a, b = (H[i] - H[i - 3]), (H[i + 3] - H[i]); q = a.x * b.y - a.y * b.x; t = (H[i + 1] - H[i - 1]).normalized(); n = Vector((-t.y, t.x, 0))
        if abs(q) / (a.length * b.length) > .22: p = H[i] - n * (1.16 if q > 0 else -1.16); kubus((.10, .10, .36), (p.x, p.y, p.z + .16), putih, .02); kubus((.11, .11, .12), (p.x, p.y, p.z + .30), mat('patok merah', '#dd2f22', .5), .02)
    def di_jalan(buat, i, s, balik=False):
        t = (H[i + 2] - H[i - 2]).normalized(); t = -t if balik else t; n = Vector((-t.y, t.x, 0)).normalized(); p = H[i] + n * .42
        with Kumpul() as g: buat()
        induk(g.isi, tuple(p), (0, -math.asin(t.z), math.atan2(t.y, t.x)), s)
    n = len(H); di_jalan(lambda: _mpv('#e0342a'), round(n * .47), .45); di_jalan(_bus, round(n * .835), .42)
    # menara pandang
    mx, my, mz = .3, 21.4, puncak(.3, 21.4) - .1; kt, ma, kl = mat('menara', '#fdf6e4', .6), mat('atap menara', '#d9472f', .7), kayu('lantai menara', '#c98a4b', '#8e5a2c'); q = 1.5
    [antara((mx + a * .95, my + b * .95, mz - .3), (mx + a * .62, my + b * .62, mz + q), .11, kt) for a in (-1, 1) for b in (-1, 1)]; [antara((mx - a * .86, my - .86, mz + .2), (mx + a * .68, my - .68, mz + 1.25), .06, kt) for a in (-1, 1)]; kubus((2.2, 2.2, .18), (mx, my, mz + q), kl, .03)
    for e in (-1, 1): kubus((2.2, .09, .10), (mx, my + e * 1.05, mz + q + .68), kl, .02); kubus((.09, 2.2, .10), (mx + e * 1.05, my, mz + q + .68), kl, .02); [antara((mx + a * .35, my + e * 1.05, mz + q), (mx + a * .35, my + e * 1.05, mz + q + .68), .035, kt) for a in range(-3, 4)]; [antara((mx + e * 1.0, my + b * 1.0, mz + q), (mx + e * 1.0, my + b * 1.0, mz + q + 1.75), .08, kt) for b in (-1, 1)]
    bubut([(0, 1.05), (1.95, 0), (1.9, -.07), (0, .9)], ma, (mx, my, mz + q + 1.7), seg=4, rot=(0, 0, pi / 4), sudut=20)
    # pohon di lereng, menjauhi jalan
    n = 0
    for _ in range(900):
        x, y = r.uniform(-24, 24), r.uniform(-4.5, 30); dj = min((x - p.x) ** 2 + (y - p.y) ** 2 for p in H[::3]) ** .5
        if dj < 1.75 or ((x - mx) ** 2 + (y - my) ** 2) ** .5 < 2.8 or any(abs(x - p.x) < 1.0 and 0 < p.y - y < 2.9 for p in H[::3]): continue
        q = puncak(x, y); (pohon(x, y, q - .1, r.uniform(.42, .66), r.choice(('#5fa84a', '#74b84c', '#4f9a4e'))) if r.random() < .5 else cemara(x, y, q - .1, r.uniform(1.5, 2.5), r.choice(('#3f8a4f', '#4b9a55')))); n += 1
        if n > 95: break
    _bukit(((-46, 75, 34, 13), (4, 95, 40, 17), (50, 80, 34, 14)), '#86bfae', '#6ba596'); _awan(-17, 40, 12.6, 1.6, 2); _awan(18, 44, 14.0, 1.9, 5); _awan(-12.5, 24, 6.6, .8, 8); _awan(13.5, 22, 7.4, .8, 9)
    _cerah((.55, .55, -.62), 3.5); kamera((-1.0, -21.5, 11.4), (.0, 10, 6.05), 34); return dict(terang=.1)
def _timba(m, s=1):
    """Ember seng bergagang, jari-jari mulut 0,46 dan tinggi 0,72; gagangnya memuncak di z = 1,2."""
    bubut([(0, 0), (.33, 0), (.34, .03), (.45, .68), (.48, .70), (.48, .74), (.44, .73), (.43, .68), (.32, .07), (0, .07)], m, seg=64); [cincin_datar(z, q, .018, m) for z, q in ((.22, .372), (.50, .420))]; pipa([(-.46, 0, .66), (-.45, 0, .95), (-.22, 0, 1.18), (0, 0, 1.22), (.22, 0, 1.18), (.45, 0, .95), (.46, 0, .66)], .024, m); [bola(.05, (s_ * .47, 0, .65), m, seg=16) for s_ in (-1, 1)]
def cincin_datar(z, r, t, m): return pipa([(r * cos(2 * pi * i / 28), r * sin(2 * pi * i / 28), z) for i in range(28)], t, m, siklik=True)
def _katrol(r, rg, t, m, mp=None):
    """Roda katrol sejajar bidang (x, z) berpusat di titik nol; r = jari-jari luar, rg = dasar alurnya, t = tebal."""
    h = t / 2; d = rg * .80; bubut([(d, -h * .7), (r * .95, -h), (r, -h * .80), (r * .99, -h * .62), (rg, -h * .16), (rg, h * .16), (r * .99, h * .62), (r, h * .80), (r * .95, h), (d, h * .7), (d, -h * .7)], m, rot=(pi / 2, 0, 0), seg=80, sudut=30); silinder(r * .24, t * 1.35, (0, t * .675, 0), mp or m, .02, (pi / 2, 0, 0))
    for i in range(5): a = 2 * pi * i / 5 + .3; antara((r * .15 * cos(a), 0, r * .15 * sin(a)), (d * 1.04 * cos(a), 0, d * 1.04 * sin(a)), t * .26, m, t * .20)
def _lilit(C, u, rg, akhir, n=20):
    """Tali yang naik tegak di sisi kiri katrol, melingkari alurnya, lalu menuju titik `akhir` di bidang yang sama. C = pusat katrol, u = arah mendatar bidangnya."""
    d = Vector(akhir) - C; p, q = d.dot(u), d.z; a = math.atan2(q, p) + math.acos(rg / (p * p + q * q) ** .5); return [C + u * rg * cos(pi - (pi - a) * i / n) + Vector((0, 0, rg * sin(pi - (pi - a) * i / n))) for i in range(n + 1)]
def u8s_sumur():
    """Halaman belakang rumah desa: seorang ibu menarik tali ke bawah lewat satu katrol di atas sumur; ember yang menetes baru muncul di bibir sumur."""
    r = _acak(5); random.seed(4); bt = [mat('bata sumur %d' % i, w, .85, benjol=.4, frek=10) for i, w in enumerate(('#c9583a', '#b94c30', '#d56a45', '#c25a3c'))]; mr = mat('adukan', '#d9ccb5', .95, benjol=.4, frek=14); R = 1.28
    bubut([(R - .22, 0), (R + .16, 0), (R + .16, 1.30), (R - .22, 1.30), (R - .22, 0)], mr, seg=72)
    for i in range(5):
        for j in range(22): a = 2 * pi * (j + .5 * (i % 2)) / 22; kubus((2 * pi * (R + .1) / 22 * .90, .34, .225), ((R + .05) * cos(a), (R + .05) * sin(a), .14 + .26 * i), bt[r.randrange(4)], .035, (0, 0, a + pi / 2))
    bubut([(R - .26, 1.30), (R + .26, 1.30), (R + .28, 1.34), (R + .26, 1.44), (R - .22, 1.46), (R - .28, 1.40), (R - .26, 1.30)], mat('bibir sumur', '#e4dccb', .8, benjol=.3, frek=9), seg=72); silinder(R - .2, .02, (0, 0, .35), mat('dalam sumur', '#1f3a44', .1, lapis=1), 0)
    # tiang, palang, katrol
    k = kayu('tiang sumur', '#a8713f', '#6f4524', .9, 'Z'); kp = kayu('palang sumur', '#a8713f', '#6f4524', .9, 'X'); u = Vector((cos(-.22), sin(-.22), 0)); rg = .37; C = Vector((0, 0, 4.02)) + u * rg; yb = C.y
    for x in (-2.05, 2.25): antara((x, yb, -.1), (x, yb, 5.15), .125, k, .115); bubut([(0, 0), (.34, 0), (.30, .22), (0, .22)], mat('umpak', '#b9b3a7', .9), (x, yb, 0), seg=32)
    antara((-2.45, yb, 5.02), (2.65, yb, 5.02), .13, kp, .125); [antara((x, yb, 4.25), (x + d, yb, 4.92), .06, k) for x, d in ((-2.05, .62), (2.25, -.62))]
    b, bg = mat('katrol besi', '#d8492f', .35, lapis=.5), _besi('#8f98a6', .3); tl = mat('tali timba', '#efdcae', .9, benjol=.8, frek=30, jarak=.03)
    with Kumpul() as g: _katrol(.52, rg, .24, b, bg); [antara((0, s * .17, -.02), (0, s * .17, .66), .035, bg) for s in (-1, 1)]; kubus((.12, .42, .07), (0, 0, .67), bg, .02); antara((0, -.24, 0), (0, .24, 0), .05, bg)
    induk(g.isi, tuple(C), (0, 0, -.22)); pipa([(C.x, yb, C.z + .66), (C.x, yb, C.z + .80), (C.x, yb, 4.9)], .04, bg); cincin_ = pipa([(C.x, yb + .155 * cos(a), 5.02 + .155 * sin(a)) for a in [2 * pi * i / 16 for i in range(16)]], .035, bg, siklik=True)
    # ibu yang menarik tali
    q = 2.52; I = u * q; t1 = u * 1.93 + Vector((0, 0, 2.62)); t2 = t1 + (t1 - (C + u * rg * .5)).normalized() * .66
    L = _lilit(C, u, rg + .045, tuple(t1)); gr = Vector((0, 0, 1.52)); pipa([(0, 0, gr.z + 1.24)] + [(0, 0, z) for z in (3.0, 3.6)] + [tuple(p) for p in L] + [tuple(t1)], .045, tl, jenis='POLY'); pipa([tuple(t1), tuple((t1 + t2) / 2), tuple(t2), (t2.x - .06, t2.y - .16, 1.75), (t2.x - .22, t2.y - .26, 1.2), (t2.x - .28, t2.y - .32, .5), (t2.x - .30, t2.y - .42, .10), (t2.x - .1, t2.y - .75, .09), (t2.x + .4, t2.y - .85, .09), (t2.x + .5, t2.y - .55, .09), (t2.x + .1, t2.y - .45, .10), (t2.x - .4, t2.y - .65, .10), (t2.x - .2, t2.y - 1.0, .09), (t2.x + .25, t2.y - 1.0, .09)], .045, tl)
    h = -.22 + pi; _boneka((I.x + .06, I.y, 1.42), [(I.x + .22, I.y + .16, 0), (I.x - .10, I.y - .18, 0)], [tuple(t1 + Vector((0, .05, 0))), tuple(t2 + Vector((0, -.05, 0)))], leher=(-.10, 1.74), hadap=h, s=1.08, pandang=(0, -.3, 2.3), siku=((-.4, -1, -.5), (-.5, .9, -.6)), baju='#c93a78', rok='#7a4a30', gaya='sanggul', sepatu='#8a5a3a', kulit='#c08457')
    with Kumpul() as g: _timba(_besi('#c3cbd6', .3)); silinder(.42, .02, (0, 0, .64), mat('air timba', '#8fd0ea', .04, lapis=1, pijar=.1), 0)
    induk(g.isi, tuple(gr), (.04, .05, .5)); _tetes([((x, y, z), (0, 0, 0)) for x, y, z in ((-.30, -.36, 1.62), (.10, -.46, 1.68), (.36, -.30, 1.55))], .065, mat('tetes timba', '#8fd6ff', .05, lapis=1, pijar=.45)); [pipa([(x, y, 1.53), (x * 1.02, y * 1.02, 1.53 - l)], .022, mat('alir', '#cfeeff', .05, lapis=1, pijar=.3), ujung=lambda t: .5 + t) for x, y, l in ((-.10, -.36, .14), (.26, -.32, .10))]
    # lantai semen basah, ember lain, rumah, jemuran, pisang
    bubut([(0, .05), (3.0, .05), (3.1, .0)], mat('lantai sumur', '#cfc8ba', .55, lapis=.25, benjol=.3, frek=6, ragam=.5, gelap='#a9a294', frek2=1), seg=80); kubus((160, 120, .2), (0, 45, -.12), mat('halaman desa', '#a9cf6d', .95, ragam=.4, gelap='#86b352', frek=.9), 0); kubus((40, 9, .05), (0, 1.5, -.02), mat('tanah halaman', '#cda56f', .95, benjol=.6, frek=7, jarak=.04, ragam=.5, gelap='#b58a56', frek2=.9), 0)
    with Kumpul() as g: _timba(mat('ember merah', '#d8352a', .35, lapis=.5))
    induk(g.isi, (-2.6, -1.35, .04), (0, 0, .8), 1.0); bubut([(0, 0), (.62, 0), (.82, .38), (.86, .40), (.84, .44), (.76, .40), (.58, .06), (0, .06)], mat('baskom', '#2fa38f', .35, lapis=.5), (-3.35, .1, .02), seg=64)
    rumah(8.8, 9.5, 0, 8.5, 5, 3.9, '#fbeccb', '#cf5a38'); [_pisang(x, y, 0, s, 10) for x, y, s in ((-7.6, 8.2, 2.3), (-5.5, 9.4, 1.9), (3.1, 11, 2.0))]; T = [antara((x, 6.6, 0), (x, 6.6, 3.5), .07, k) for x in (-5.0, 2.7)]; pipa([(-5.0 + 7.7 * i / 10, 6.6, 3.4 - .28 * sin(pi * i / 10)) for i in range(11)], .02, mat('tali jemuran', '#f4f4f0', .8))
    for x, w, l, t in ((-4.0, '#f8c93a', 1.0, 1.25), (-2.65, '#ffffff', 1.1, 1.5), (-1.25, '#5bb8a6', 1.05, 1.2), (.95, '#d9483b', .95, 1.35), (2.05, '#8a63c0', .85, 1.15)): z = 3.4 - .28 * sin(pi * (x + 5) / 7.7); lembar(lambda i, j: (x + (i - .5) * l * (1 + .06 * j), 6.6 + .10 * sin(7 * i + 9 * x) * j, z + .03 - t * j), 14, 10, mat('kain jemur ' + w, w, .85, benjol=.2, frek=20), tebal=.03); [kubus((.06, .1, .16), (x + s * l * .36, 6.58, z + .03), kayu('jepit', '#e0b070', '#b98546'), .01) for s in (-1, 1)]
    [pohon(x, y, 0, s) for x, y, s in ((-13, 17, 2.7), (-7.2, 21, 2.5), (17, 20, 2.9))]; rumput(-14, 14, 5.4, 8, 7000, mat('rumput desa', '#86c04e', .8, ragam=.5, gelap='#5a9038'), (.12, .36), 0, .03); _awan(-10, 60, 16.5, 2.0, 2); _awan(9, 64, 20, 2.2, 5)
    _cerah((.45, .6, -.72), 3.3); kamera((-.5, -13.0, 3.5), (.35, 0, 2.42), 38); return dict(terang=.12)
def _gir(r, m, t=.012, gigi=None, lubang=0, jarak=.026, lebar=.006):
    """Gir bergigi sejajar bidang (x, z), berpusat di titik nol; r = jari-jari lingkaran rantainya, jarak = jarak antargigi, lubang = banyak lubang peringannya."""
    n = gigi or max(8, round(2 * pi * r / jarak)); P = []
    for i in range(n): a = 2 * pi * i / n; b = 2 * pi / n; P += [((r - lebar) * cos(a + b * k), (r - lebar) * sin(a + b * k)) if k in (0, .5) else ((r + lebar) * cos(a + b * k), (r + lebar) * sin(a + b * k)) for k in (0, .5, .66, .84)]
    o = lempeng(P, t, m, (0, t / 2, 0), (pi / 2, 0, 0), lubang=[[(r * .60 * cos(2 * pi * i / lubang) + r * .20 * cos(2 * pi * j / 14), r * .60 * sin(2 * pi * i / lubang) + r * .20 * sin(2 * pi * j / 14)) for j in range(14)] for i in range(lubang)], tumpul=.002); return o
def _rantai(P, m, m2, y=0, jarak=.026, t=.018):
    """Rantai: mata rantai berselang-seling di sepanjang garis tertutup P (x, z)."""
    L = [0]; Q = P + [P[0]]
    for a, b in zip(Q, Q[1:]): L.append(L[-1] + math.dist(a, b))
    n = 2 * round(L[-1] / jarak / 2); H = []; k = 0
    for i in range(n + 1):
        s = min(L[-1] * i / n, L[-1] - 1e-9)
        while L[k + 1] < s: k += 1
        f = (s - L[k]) / max(L[k + 1] - L[k], 1e-9); H.append((Q[k][0] + (Q[k + 1][0] - Q[k][0]) * f, Q[k][1] + (Q[k + 1][1] - Q[k][1]) * f))
    for i, (a, b) in enumerate(zip(H, H[1:])):
        w = math.atan2(b[1] - a[1], b[0] - a[0]); kubus((math.dist(a, b) * 1.28, t * (1.0 if i % 2 else .62), .017), ((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), m if i % 2 else m2, .006, (0, -w, 0), 2)
def _roda_sepeda(x, z, r=.34, n=28):
    """Roda sepeda gunung bergerigi di titik (x, z)."""
    b, v, j = mat('ban gunung', '#26282f', .85, benjol=.2, frek=40), mat('pelek gunung', '#33363f', .35, logam=.6), _besi('#dfe3ea', .22)
    with Kumpul() as g:
        bubut([(r - .052 + .032 * cos(a), .030 * sin(a)) for a in [2 * pi * i / 14 for i in range(15)]], b, seg=96); bubut([(r - .098, -.013), (r - .070, -.017), (r - .070, .017), (r - .098, .013), (r - .098, -.013)], v, seg=96)
        bm = bmesh.new()
        for i in range(52):
            a = 2 * pi * i / 52
            for s, w in ((-.017, .4), (.0, 0), (.017, -.4)): bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Rotation(a + (.06 if s == 0 else 0), 4, 'Z') @ Matrix.Translation((r - .023 - abs(s) * .35, 0, s)) @ Matrix.Diagonal((.016, .020, .013, 1)))
        dari_bm('kembang ban', bm, b, (0, 0, 0), (0, 0, 0), False); silinder(.030, .10, (0, 0, -.05), v, .006)
        for i in range(n): a = 2 * pi * i / n; s = 1 if i % 2 else -1; antara((.026 * cos(a + s * .9), .026 * sin(a + s * .9), s * .034), ((r - .094) * cos(a), (r - .094) * sin(a), 0), .0024, j, seg=6)
    return induk(g.isi, (x, 0, z), (pi / 2, 0, 0))
def _sepeda_gunung(w='#e0322a', putar=-.55, besar=1.6):
    """Sepeda gunung menghadap kanan (meter). Roda berjari-jari 0,34 di x = -0,54 dan 0,56; poros engkol (-0,09; 0,31); sadel setinggi 0,93 di x = -0,31; gagang setir (0,30; ±0,31; 1,0). Gir dan rantainya diperbesar `besar` kali.
    Mengembalikan letak kedua pedal: (x, z) kanan lalu kiri."""
    c, d, l = mat('rangka gunung', w, .25, lapis=1), mat('hitam sepeda', '#25272e', .55), _besi('#c9ced8', .24); R = (-.54, .34); F = (.56, .34); E = (-.09, .31); S = (-.25, .76); A, B = (.29, .80), (.335, .645)
    _roda_sepeda(*R); _roda_sepeda(*F); T = lambda p, q, r, m=c, y=0, y2=None, r2=None: antara((p[0], y, p[1]), (q[0], y if y2 is None else y2, q[1]), r, m, r2)
    T(E, B, .027); T(S, A, .021); T(E, (-.27, .82), .020); T(A, B, .026); [(T(E, R, .012, c, s * .035, s * .062), T((-.245, .735), R, .011, c, s * .02, s * .062)) for s in (-1, 1)]; T((-.265, .80), (-.30, .91), .014, l)
    profil([(-.45, .925), (-.44, .955), (-.33, .945), (-.20, .950), (-.14, .935), (-.16, .915), (-.30, .905)], .10, d, 0, .02)
    for s in (-1, 1): T((.325, .625), (.44, .50), .017, l, s * .058); T((.415, .535), F, .024, d, s * .058)
    kubus((.075, .15, .05), (.335, 0, .635), d, .015, (0, .7, 0)); T((.285, .815), (.265, .885), .022, d); T((.265, .885), (.325, .925), .020, d); antara((.325, -.30, .955), (.325, .30, .955), .0125, d); [(antara((.325, s * .19, .955), (.315, s * .33, .955), .021, mat('grip', '#3a3d46', .8)), pipa([(.335, s * .18, .95), (.375, s * .20, .945), (.385, s * .27, .935)], .007, l)) for s in (-1, 1)]
    # gir, engkol, rantai
    r1, r2, y0 = .098 * besar, .092 * besar, -.052; g1, g2 = mat('gir depan', '#eceff4', .3, logam=.7), mat('gir belakang', '#6f7785', .35, logam=.7)
    for i, q in enumerate((.106, .092, .077, .061, .045, .030)): _gir(q * besar, g2 if i % 2 else g1, .007, lubang=0).location = (R[0], -.040 - .0125 * i, R[1])
    _gir(r1, g1, .010, lubang=5).location = (E[0], y0, E[1]); silinder(.016 * besar, .16, (E[0], .06, E[1]), d, .004, (pi / 2, 0, 0)); cakram(R[0], -.115, R[1], .016, .03, l)
    V = Vector((E[0] - R[0], E[1] - R[1])); D = V.length; bs = math.atan2(V.y, V.x); ph = math.acos((r2 - r1) / D); G, K, rp = Vector((R[0] + .045, R[1] - r2 - .034)), Vector((R[0] + .075, R[1] - r2 - .098)), .022
    ling = lambda p, r, a, b, n: [(p[0] + r * cos(a + (b - a) * i / n), p[1] + r * sin(a + (b - a) * i / n)) for i in range(n + 1)]; dk = Vector((E[0] - K.x, E[1] - K.y)); bk = math.atan2(dk.y, dk.x); pk = math.acos((rp - r1) / dk.length)
    _rantai(ling(R, r2, bs + ph, rad(284), 40) + ling(G, rp, rad(30), rad(-35), 5) + ling(K, rp, rad(150), rad(360) + bk - pk, 8) + ling(E, r1, bk - pk, bs + ph, 40), mat('rantai a', '#8d95a3', .3, logam=.9), mat('rantai b', '#5c626e', .35, logam=.9), y0)
    for p in (G, K): cakram(p.x, y0 - .006, p.y, .020, .012, d, .003); cakram(p.x, y0 - .012, p.y, .008, .014, l, .002)
    kapsul((G.x, y0 - .016, G.y), (K.x, y0 - .016, K.y), .011, l); T((R[0], R[1] - .01), (G.x + .02, G.y + .03), .013, d, y0 - .022, y0 - .018); H = []
    for i, s in enumerate((-1, 1)): a = putar + pi * i; p = (E[0] + .17 * cos(a), E[1] + .17 * sin(a)); kapsul((E[0], s * .082, E[1]), (p[0], s * .092, p[1]), .016, d, .012); kubus((.10, .085, .022), (p[0], s * .145, p[1]), d, .006); H.append(p)
    return H
def u8s_tanjakan():
    """Remaja berhelm mengayuh sepeda gunung merah di jalan desa yang menanjak ke kanan; rantainya di gir belakang yang besar. Sawah berundak dan pohon kelapa di belakang."""
    q, ub, r = rad(8), 1.5, _acak(3)
    with Kumpul() as luar:
        with Kumpul() as g: H = _sepeda_gunung()
        induk(g.isi, (0, 0, 0), skala=ub); W = lambda x, y, z: (ub * x, ub * y, ub * z)
        _boneka(W(-.265, 0, 1.0), [W(H[0][0] - .05, -.15, H[0][1] + .012), W(H[1][0] - .05, .15, H[1][1] + .012)], [W(.318, -.27, .985), W(.318, .27, .985)], leher=(1.02, 1.46), pandang=(9, 0, 2.0), siku=((-.5, -.9, -.6), (-.5, .9, -.6)), lutut=((1, -.12, .2), (1, .12, .2)), topi='#f5f5f0', lengan=.6, **AKU)
    induk(luar.isi, (-.35, 0, -.35 * math.tan(q)), (0, -q, 0))
    # jalan menanjak dan bahunya
    with Kumpul() as j:
        kubus((60, 2.5, .3), (0, .15, -.15), mat('aspal desa', '#6a6f7b', .95, benjol=.45, frek=22, ragam=.3, gelap='#585d68', frek2=3), 0); [kubus((60, .10, .02), (0, y, .003), mat('marka', '#f6f3ea', .8), 0) for y in (-.92, 1.22)]; kubus((60, 1.0, .28), (0, 1.85, -.16), mat('bahu rumput', '#8cc653', .95, benjol=.8, frek=8, ragam=.4, gelap='#66a03c'), .06); kubus((60, 6.0, .28), (0, -4.0, -.17), mat('bahu tanah', '#b98a56', .95, benjol=.8, frek=7, ragam=.5, gelap='#94683c'), .06)
        rumput(-8, 9, 1.5, 2.4, 5200, mat('rumput tanjakan', '#8ac84e', .8, ragam=.5, gelap='#5c9a37'), (.07, .24), -.02, .02); rumput(-5, 5, -2.2, -1.12, 2600, mat('rumput tanjakan', '#8ac84e', .8, ragam=.5, gelap='#5c9a37'), (.05, .15), -.02, .016)
    induk(j.isi, (0, 0, 0), (0, -q, 0))
    # sawah berundak
    st = .62; dasar = lambda x, y: math.tan(q) * x + .125 * (y - 3.0) + .8 * _derau(x, y, .085, 2) + .25 * _derau(x, y, .24, 4); f = lambda x, y: (dasar(x, y) / st) % 1
    def undak(x, y): b = dasar(x, y) / st; k = math.floor(b); e = b - k; s = max(0, min(1, (e - .84) / .16)); return st * (k + s * s * (3 - 2 * s)) - .30
    _medan(undak, -24, 34, 2.3, 44, 520, 330, mat('undakan', '#7cb548', .9, benjol=.5, frek=6, ragam=.5, gelap='#57933a', frek2=1.2)); K = [([], []), ([], []), ([], [])]
    for _ in range(19000):
        y = 2.7 + 36 * r.random() ** 1.8; x = r.uniform(-12 - y * .3, 14 + y * .45)
        if f(x, y) > .80: continue
        z = undak(x, y); v, fc = K[(math.floor(dasar(x, y) / st) * 2 + (_derau(x * .4, 0, .3, 6) > .1)) % 3]
        for _ in range(4): a, h, b = r.uniform(0, 6.3), r.uniform(.22, .40) * (1 + y * .012), r.uniform(.03, .14); c, s = cos(a), sin(a); e = .016 * (1 + y * .06); i = len(v); X, Y = x + .04 * c, y + .04 * s; v += [(X - s * e, Y + c * e, z), (X + s * e, Y - c * e, z), (X + c * b, Y + s * b, z + h)]; fc.append((i, i + 1, i + 2))
    for (v, fc), (a, b) in zip(K, (('#9bd74f', '#63a83a'), ('#6fbf45', '#458a34'), ('#dfd05a', '#a8a83c'))): jala('padi undak', v, fc, mat('padi undak ' + a, a, .7, ragam=.5, gelap=b, frek=1.2), sudut=0)
    for x, y, t, d in ((-6.6, 12, 4.6, .8), (-4.3, 16, 5.4, -.7), (4.7, 12, 4.2, .8), (8.2, 15, 5.0, -.8)): _kelapa(x, y, undak(x, y) - .1, t, d, 1.15)
    for x, y, s in ((-13, 24, 1.8), (15.5, 25, 1.9), (22, 28, 2.2)): pohon(x, y, undak(x, y) - .2, s)
    _bukit(((-26, 70, 28, 13), (12, 84, 34, 19), (44, 76, 28, 19)), '#86bfae', '#6ba596'); _awan(-13, 60, 14.5, 1.9, 2); _awan(12, 64, 20.0, 2.0, 5)
    _cerah((.45, .6, -.72), 3.3); kamera((-.9, -7.4, 1.72), (.22, 0, 1.37), 37); return dict(terang=.12)
def _tas_belanja(w='#f3dfb4', garis='#2f9a7a', L=.92, t=.56):
    """Tas kain berisi sayur; mulutnya di z = 0, dasarnya di z = -t, dan kedua talinya bertemu di (0, 0, 0,44)."""
    m = mat('kanvas ' + w, w, .9, benjol=.5, frek=34, jarak=.012); n = 72; g = mat('pita tas', garis, .85, benjol=.3, frek=34, jarak=.01)
    def f(i, j):
        a = 2 * pi * i; k = 1 - j; c, s = cos(a), sin(a); e = .55; p = (abs(c) ** e) * (1 if c > 0 else -1); q = (abs(s) ** e) * (1 if s > 0 else -1); b = 1 + .10 * sin(pi * min(1, k * 1.05)) ** 1.4 - .05 * j; z = -t * k - .035 * sin(pi * i * 2) ** 2 * (1 - k) * 0 - .05 * (1 - abs(p) ** 2) * k ** 3
        return L / 2 * p * b + .012 * sin(9 * a + 6 * k), .215 * q * b * (1 + .25 * sin(pi * k) ** 2) + .010 * sin(7 * a + 4 * k), z
    lembar(f, n, 30, m, tebal=.018); jala('dasar tas', [f(i / n, 0) for i in range(n)], [tuple(range(n))], m); lembar(lambda i, j: tuple(Vector(f(i, .30 + .13 * j)) * 1.0 + Vector((0, 0, 0)) + Vector((f(i, .36)[0], f(i, .36)[1], 0)).normalized() * .012), n, 4, g, tebal=.008)
    for y, u in ((-.20, 0), (.20, .02)): lembar(lambda i, j, y=y, u=u: ((lambda s, p: (p[0], p[1] + 0, p[2]))(0, _tali_tas(i, y, u, j))), 40, 3, mat('tali tas', campur(w, '#b98a4a', .35), .85, benjol=.4, frek=40, jarak=.01), tebal=.014)
def _tali_tas(i, y, u, j):
    """Pita tali tas selebar 0,06 yang naik dari mulut tas ke genggaman."""
    s = abs(2 * i - 1); a = 1 if i > .5 else -1; x = a * (.27 * s ** 1.15 + .0); z = .44 - u - .53 * s ** 1.6; return x + (j - .5) * .055 * (.35 + .65 * s), y * s ** .8 + (j - .5) * .05 * (1 - s), z + (j - .5) * .02 * a
def _tas_sayur():
    """Tas kain dari _tas_belanja berisi sawi, wortel, daun bawang, dan tomat."""
    _tas_belanja(); r = _acak(6); hj = [mat('sawi %d' % i, w, .55, ragam=.4, gelap=campur(w, '#1f4a1c', .35), benjol=.3, frek=10, jarak=.02) for i, w in enumerate(('#6cbf4a', '#4fa53f', '#8ed65a'))]; bt = mat('batang sawi', '#e9f2cf', .5)
    for i in range(15): x, y, a, h, w = -.30 + r.uniform(-.13, .17), r.uniform(-.12, .10), r.uniform(-.65, .25), r.uniform(.24, .34), r.uniform(.14, .20); y2 = r.uniform(-.25, .1); pipa([(x, y, -.3), (x + a * .10, y, 0), (x + a * .26, y + y2 * .3, h * .55)], .020, bt); lembar(lambda i_, j_, x=x, y=y, a=a, h=h, w=w, y2=y2: (x + a * (.12 + .55 * j_) + (i_ - .5) * w * sin(pi * min(1, .12 + j_ * .86)) ** .6, y + y2 * j_ - .25 * w * ((i_ - .5) * 2) ** 2 + .02 * sin(8 * j_ + 5 * i_), h * (.25 + 1.0 * j_ - .30 * j_ * j_)), 8, 10, hj[i % 3], tebal=.008)
    wo = mat('wortel', '#f07d22', .45, benjol=.4, frek=14, jarak=.01); [(antara((x, y, -.25), (x + a, y - .02, .13), .030, wo, .066), bola(.066, (x + a, y - .02, .13), wo, seg=24), [pipa([(x + a, y - .02, .17), (x + a + .06 * cos(k), y - .02 + .05 * sin(k), .25), (x + a + .13 * cos(k), y + .09 * sin(k), .31)], .010, hj[1]) for k in (0, 1.3, 2.6, 3.9, 5.2)]) for x, y, a in ((.02, -.10, .0), (.15, -.08, .06), (.10, .06, .0))]
    [(antara((x, .05, -.2), (x + a, .05, .52), .026, bt), [pipa([(x + a, .05, .50), (x + a + b * .3, .05, .72), (x + a + b, .05, .80)], .022, hj[0], ujung=lambda t: 1.1 - .9 * t) for b in (-.10, .07, .20)]) for x, a in ((.26, .06), (.31, .10), (.22, .02))]; [bola(.088, (x, y, z), mat('tomat', '#e0322a', .22, lapis=.8), (1.05, 1.05, .9), 32) for x, y, z in ((.36, -.09, .05), (.29, .10, .08))]; [bubut([(0, .02)] + [(.045 if k % 2 else .015, 0) for k in range(2)], hj[1], (.36, -.09, .125)) for _ in (0,)]
def u8s_belanjaan():
    """Dapur yang terang: seorang remaja menahan tas kain berisi sayur; lengan bawahnya mendatar, sikunya terlihat."""
    X = -.98; hz = 1.32; kl, bj = mat('kulit lengan', AKU['kulit'], .5, sss=.18, benjol=.03, frek=20), mat('baju lengan', AKU['baju'], .8, benjol=.2, frek=22)
    S = Vector((X + .04, -.23, 2.055)); E = Vector((X + .0, -.335, 1.50)); G = Vector((X + .72, -.36, 1.535)); _boneka((X, 0, hz), [(X - .05, -.14, 0), (X + .06, .14, 0)], ['lepas', (X + .10, .36, 1.32)], leher=(.05, 1.74), pandang=(.35, -.35, 1.35), siku=((-1, 0, 0), (-.7, .4, -1)), **AKU)
    lebur([kapsul_(S, E, .115, .092, kl), kapsul_(E, E + (G - E) * .30, .094, .102, kl), kapsul_(E + (G - E) * .30, G - Vector((.09, 0, 0)), .102, .062, kl), bola(.098, tuple(E), kl)], kl, .018, 6); lebur([kapsul_(S + Vector((-.01, .02, .02)), S + (E - S) * .46, .152, .146, bj)], bj, .02, 3)
    # tangan yang menggenggam tali
    J = [bola(.082, tuple(G + Vector((-.02, 0, .0))), kl, (1.15, .62, 1.0))]
    for i in range(4): a = -.052 + .036 * i; c = G + Vector((.052, 0, .045 - .036 * i)); J += [pipa([tuple(c + Vector((-.06, -.040, 0))), tuple(c + Vector((.012, -.062, 0))), tuple(c + Vector((.050, -.020, -.002))), tuple(c + Vector((.040, .030, -.004))), tuple(c + Vector((-.01, .046, -.004)))], .0235, kl)]
    J += [pipa([tuple(G + Vector((-.055, -.02, .055))), tuple(G + Vector((-.005, -.045, .088))), tuple(G + Vector((.050, -.040, .086))), tuple(G + Vector((.078, -.018, .072)))], .025, kl)]; lebur(J, kl, .009, 4)
    with Kumpul() as g: _tas_sayur()
    induk(g.isi, tuple(G + Vector((.045, .0, -.455))), (0, 0, .06))
    # dapur: dinding keramik, meja, kompor, rak, jendela
    kr = [mat('ubin dapur %d' % i, w, .25, lapis=.6) for i, w in enumerate(('#7fcdbd', '#8ed6c6', '#74c4b4'))]; Y = 2.3; kubus((14, .2, 7), (0, Y + .14, 2.5), mat('nat ubin', '#eef7f2', .8), 0); [kubus((.40, .06, .40), (-4.6 + .42 * i, Y + .02, 1.27 + .42 * j), kr[(i * 7 + j * 5 + i * j) % 3], .02) for i in range(23) for j in range(5)]; kubus((14, .06, 2.4), (0, Y + .03, 4.58), mat('dinding dapur', '#fff0cf', .9), 0); kubus((14, .10, .07), (0, Y - .01, 3.36), mat('lis ubin', '#fffaf0', .4, lapis=.5), .02)
    kubus((12, 1.0, .12), (0, Y - .45, .98), kayu('meja dapur', '#d99d5c', '#a86d35', .6, 'X', .35, .4), .03); kubus((12, .9, 1.0), (0, Y - .40, .45), mat('lemari dapur', '#fdfaf2', .5, lapis=.3), .02)
    kc, wh = mat('panci', '#e4472f', .25, lapis=.9), mat('gagang panci', '#2b2d35', .5); PX = 1.62; bubut([(0, 0), (.36, 0), (.41, .05), (.42, .40), (.44, .42), (.41, .44), (.39, .40), (.38, .06), (0, .05)], kc, (PX, Y - .50, 1.10), seg=72); bubut([(.43, .42), (.40, .47), (.20, .55), (0, .57)], kc, (PX, Y - .50, 1.10), seg=72); bola(.05, (PX, Y - .50, 1.71), wh, seg=24); [pipa([(PX + s * .42, Y - .50, 1.40), (PX + s * .53, Y - .50, 1.42), (PX + s * .53, Y - .50, 1.34), (PX + s * .42, Y - .50, 1.32)], .022, wh) for s in (-1, 1)]; kubus((1.25, .72, .09), (PX, Y - .5, 1.06), mat('kompor', '#c9ced8', .3, logam=.7), .03)
    rk = kayu('rak dapur', '#d99d5c', '#a86d35', .8, 'X'); kubus((2.5, .34, .07), (1.55, Y - .18, 2.52), rk, .015); [kubus((.05, .28, .2), (x, Y - .16, 2.40), rk, .01) for x in (.55, 2.55)]
    for x, w, h in ((.62, '#e9b23a', .36), (1.02, '#b5472f', .44), (1.42, '#f3ead6', .38), (1.82, '#8a5a34', .42), (2.22, '#6fb24a', .36)): silinder(.135, h * .74, (x, Y - .18, 2.565), mat('isi stoples ' + w, w, .8, benjol=.6, frek=40), .02); tanpa_bayang(silinder(.150, h, (x, Y - .18, 2.558), kaca('stoples dapur', '#ffffff', 0, 1.2), .03)); silinder(.155, .06, (x, Y - .18, 2.558 + h), kayu('tutup dapur', '#c98d52', '#965f33', 1, 'X'), .015)
    kubus((2.1, .10, 1.9), (-2.75, Y - .02, 2.62), pijar('jendela dapur', '#a9dcff', 1.6), 0); jf = mat('kusen dapur', '#ffffff', .5, lapis=.3); [kubus((.09, .2, 2.05), (x, Y - .08, 2.62), jf, .02) for x in (-3.8, -2.75, -1.7)]; [kubus((2.25, .22, .09), (-2.75, Y - .08, z), jf, .02) for z in (1.62, 2.62, 3.62)]
    P = [(-3.76, 1.64)] + [(-3.76 + 2.02 * i / 60, 1.98 + .26 * abs(sin(2.6 * pi * i / 60 + .5)) ** .7 + .05 * sin(i * .5)) for i in range(61)] + [(-1.74, 1.64)]; profil(P, .02, mat('daun jendela', '#7cc25c', .9, benjol=.6, frek=6, ragam=.4, pijar=.25), Y - .08, 0)
    bubut([(0, 0), (.13, 0), (.17, .26), (.18, .28), (.15, .28), (0, .24)], mat('pot dapur', '#d2653a', .7), (-2.35, Y - .30, 1.05)); [pipa([(-2.35, Y - .30, 1.28), (-2.35 + .16 * cos(k), Y - .30 + .12 * sin(k), 1.55), (-2.35 + .30 * cos(k), Y - .30 + .2 * sin(k), 1.60 + .1 * sin(3 * k))], .022, mat('daun bawang', '#4fa53f', .5), ujung=lambda t: 1.2 - t) for k in [2 * pi * i / 11 for i in range(11)]]
    langit([(-1, '#d9cbb5'), (0, '#fff4e2'), (1, '#eaf3ff')], .75); lampu((-3.4, -4.6, 4.8), 260, 1.8, '#fff0d6', (0, 0, 1.7)); lampu((3.8, -3.6, 3.2), 90, 2.2, '#dfeaff', (0, 0, 1.6)); lampu((-2.7, 1.9, 3.0), 60, 1.6, '#e8f5ff', (0, -1, 1.5)); kamera((-.05, -6.4, 1.86), (.0, 0, 1.655), 44); return dict(terang=.1)
def kapsul_(p, q, a, b, m):
    """Seperti kapsul(), tetapi satu benda yang bisa dimasukkan ke lebur()."""
    n = 14; p, q = Vector(p), Vector(q); return pipa([tuple(p + (q - p) * i / n) for i in range(n + 1)], 1, m, ujung=lambda t: a + (b - a) * t)

# ---------- cerita penemuan ----------
JOULE = dict(baju='#9a5f33', celana='#4d5668', kulit='#e3b08b', rambut='#5b3a24', sepatu='#2b2622', kerah='#2f6f5a')
def _api(r, h, m, pos=(0, 0, 0)):
    """Nyala api setetes air terbalik: lebar di bawah, runcing di atas."""
    return bubut([(0, 0)] + [(r * sin(pi * (i / 24) ** .55) ** .85 * (1 - .15 * i / 24), h * i / 24) for i in range(1, 24)] + [(0, h)], m, pos, seg=40)
def _tong(x, y, z, r=.55, h=1.5, rot=(0, 0, 0)):
    """Tong kayu bersimpai besi; alasnya di (x, y, z), sumbunya tegak sebelum diputar."""
    P = [(r * (.80 + .20 * sin(pi * i / 16)), h * i / 16) for i in range(17)]; k = kayu('papan tong', '#d1935a', '#8c5a30', 1.1, 'Z', .5, .25)
    with Kumpul() as g:
        bubut([(0, .05), (r * .74, .05), (r * .76, 0)] + P + [(r * .76, h), (r * .74, h - .05), (0, h - .05)], k, seg=48); b = _besi('#59606c', .4)
        for q in (.06, .24, .76, .94): a = r * (.80 + .20 * sin(pi * q)) + .012; bubut([(a - .01, h * q - .045), (a + .012, h * q - .045), (a + .012, h * q + .045), (a - .01, h * q + .045)], b, seg=48)
        silinder(r * .735, .012, (0, 0, h - .052), kayu('tutup tong', '#e0a96c', '#b07a45', .8, 'X', .5, .2), .002); [kubus((2 * (r * .72) * math.sqrt(max(.05, 1 - (.34 * j) ** 2)), .016, .012), (0, r * .72 * .34 * j, h - .042), mat('celah tong', '#6b4526', .9), 0) for j in (-2, -1, 0, 1, 2)]
    return induk(g.isi, (x, y, z), rot)
def _termometer(p, q, r=.07, isi=.6):
    """Termometer kaca panjang dari p (tandon) ke q, bilahnya putih supaya terbaca; isi = bagian yang terisi cairan merah."""
    p, q = Vector(p), Vector(q); d = q - p; m = mat('cairan termometer', '#e0281e', .2, lapis=.8, pijar=.5); a = p + d * .07; antara(a, q, r, mat('bilah termometer', '#f7fbff', .15, lapis=1, pijar=.22)); bola(r, q, mat('bilah termometer', '#f7fbff', .15, lapis=1, pijar=.22), seg=24); antara(p, p + d * isi - Vector((0, r * .72, 0)), r * .40, m); antara(p + d * .08 - Vector((0, r * .80, 0)), p + d * isi - Vector((0, r * .80, 0)), r * .36, m); bola(r * 1.45, p, m, (1, 1, 1.4), 24)
    [kubus((r * (.95 if i % 5 == 0 else .55), .010, .012), tuple(p + d * (.24 + .70 * i / 25) + Vector((r * (.45 if i % 5 == 0 else .62), -r * .82, 0))), mat('garis skala', '#24303c', .7), 0) for i in range(26)]
def _lampu_minyak(x, y, z, s=1):
    """Lampu minyak kuningan bersemprong kaca, menyala."""
    k = mat('kuningan cerah', '#efb13e', .28, logam=.6)
    with Kumpul() as g:
        bubut([(0, 0), (.42, 0), (.44, .05), (.30, .12), (.10, .20), (.09, .42), (.26, .52), (.34, .66), (.30, .84), (.14, .92), (.15, 1.0), (0, 1.0)], k, seg=64); silinder(.19, .07, (0, 0, 1.0), k, .02); cakram(.21, .03, .96, .06, .05, k)
        tanpa_bayang(bubut([(.17, 1.05), (.25, 1.22), (.25, 1.36), (.13, 1.66), (.12, 2.0), (.105, 2.0), (.115, 1.65), (.235, 1.35), (.235, 1.23), (.155, 1.05)], mat('semprong', '#fff3d6', .03, lapis=1, alfa=.20, pijar=.4), seg=48)); _api(.115, .56, pijar('api', '#ffb23e', 6), (0, 0, 1.06)); _api(.062, .30, pijar('inti api', '#fff2c4', 16), (0, -.07, 1.08))
    induk(g.isi, (x, y, z), skala=s); titik((x, y - .30, z + 1.30 * s), 46 * s * s, '#ffb45e', .14)
def _kursi_kayu(x, y, z=.60, hadap=1):
    k = kayu('kursi tua', '#b0703c', '#734422', 1, 'Z', .45, .3); kubus((.86, .84, .09), (x, y, z - .045), k, .03); [antara((x + a * .36, y + b * .34, 0), (x + a * .34, y + b * .32, z - .06), .045, k) for a in (-1, 1) for b in (-1, 1)]; h = -hadap; [antara((x + h * .36, y + b * .34, z - .05), (x + h * .50, y + b * .34, z + 1.32), .045, k) for b in (-1, 1)]; [kubus((.06, .72, .15), (x + h * (.40 + .085 * j), y, z + .34 + .36 * j), k, .02, (0, h * .09, 0)) for j in range(3)]
def u8s_joule_meja():
    """Malam hari, 1840-an: Joule muda mengamati termometer panjang di gelas air. Lampu minyak dan buku catatan di meja; di balik pintu terlihat tong-tong kayu."""
    zt = 1.22; xa, xb = -.98, 2.12; mj = kayu('meja joule', '#ae7040', '#734626', .7, 'X', .42, .35); kubus((xb - xa, 1.9, .12), ((xa + xb) / 2, .15, zt - .06), mj, .03); kubus((xb - xa - .3, 1.65, .18), ((xa + xb) / 2, .15, zt - .20), mj, .02); [antara((x, y, 0), (x, y, zt - .12), .07, mj, .09) for x in (xa + .22, xb - .22) for y in (-.58, .90)]
    # Joule duduk, menulis sambil melihat termometer; ekor jasnya menjuntai di sisi kursi
    hx, hy, hz = -1.50, .02, .92; _kursi_kayu(hx - .06, hy, .72); _boneka((hx, hy, hz), [(hx + .60, hy - .18, 0), (hx + .48, hy + .20, 0)], [(-.66, -.42, zt + .13), (-.64, .14, zt + .10)], leher=(.42, 1.70), pandang=(.62, .06, 2.15), siku=((-.2, -.9, -.7), (-.2, .9, -.7)), lutut=((.5, 0, 1), (.5, 0, 1)), **JOULE)
    def ekor(e):
        def f(i, j):
            t = min(1, j / .42); u = max(0, (j - .42) / .58); return (hx + .15 + .10 * t - (.27 + .20 * t + .06 * u) * i, hy + e * (.10 + .37 * sin(pi / 2 * t) + .02 * u + .022 * u * sin(11 * i)), hz + .24 - .38 * t ** 2.2 - (.56 + .06 * i) * u)
        return f
    [lembar(ekor(e), 20, 24, mat('jas joule', '#9a5f33', .8, benjol=.2, frek=16), tebal=.045) for e in (-1, 1)]
    antara((-.665, -.45, zt + .05), (-.80, -.53, zt + .40), .020, mat('pensil', '#f0c040', .5), .020); antara((-.655, -.445, zt + .02), (-.665, -.45, zt + .05), .004, mat('ujung pensil', '#2b2622', .6), .018)
    # buku catatan terbuka
    with Kumpul() as g:
        kubus((1.12, .80, .035), (0, 0, .018), mat('sampul catatan', '#b5372f', .6), .012); [lembar(lambda i, j, e=e: (e * (.02 + .50 * i), (j - .5) * .72, .045 + .055 * sin(pi * min(1, i * .9 + .1)) ** .8), 14, 2, mat('halaman', '#fff6df', .85)) for e in (-1, 1)]
    induk(g.isi, (-.36, -.32, zt), (0, 0, .08), .92)
    # gelas air dan termometer pada statif kuningan
    gx, k = .66, mat('kuningan cerah', '#efb13e', .28, logam=.6); tanpa_bayang(wadah(.36, .90, .030, mat('gelas joule', '#d5f1ff', .05, alfa=.13, pijar=.15), (gx, .10, zt), dasar=.05, bulat=.06), silinder(.325, .62, (gx, .10, zt + .055), mat('air joule', '#1f9fe8', .15, alfa=.46, pijar=.22), .02), *[pipa([(gx + r_ * cos(a), .10 + r_ * sin(a), z_) for a in [2 * pi * i / 40 for i in range(40)]], .014, mat('bibir gelas', '#e9f8ff', .1, lapis=1, pijar=.35), siklik=True) for r_, z_ in ((.352, zt + .90), (.330, zt + .02))]); _termometer((gx, .02, zt + .20), (gx, .02, zt + 2.05), .070, .52)
    silinder(.27, .06, (gx + .54, .46, zt), k, .02); antara((gx + .54, .46, zt), (gx + .54, .46, zt + 1.72), .028, k); bola(.045, (gx + .54, .46, zt + 1.72), k, seg=16); antara((gx + .54, .46, zt + 1.50), (gx + .06, .08, zt + 1.50), .022, k); pipa([(gx + .10 * cos(a), .02 + .10 * sin(a), zt + 1.50) for a in [2 * pi * i / 18 for i in range(18)]], .022, k, siklik=True); bola(.05, (gx + .54, .46, zt + 1.50), k, seg=20)
    _lampu_minyak(1.70, .02, zt, .92)
    # ruangan: dinding, jendela malam, pintu terbuka
    y = 3.0; dw = mat('dinding joule', '#478d94', .9, benjol=.08, frek=10); a, b, t = 2.92, 4.46, 3.62; kd = kayu('kusen joule', '#96633b', '#613a20', 1, 'Z')
    kubus((12, .2, 8), (a - 6, y + .1, 4), dw, 0); kubus((12, .2, 8), (b + 6, y + .1, 4), dw, 0); kubus((b - a, .2, 8 - t), ((a + b) / 2, y + .1, (8 + t) / 2), dw, 0); [kubus((.17, .34, t), (x, y, t / 2), kd, .02) for x in (a, b)]; kubus((b - a + .40, .40, .19), ((a + b) / 2, y, t + .09), kayu('kusen atas', '#96633b', '#613a20', 1, 'X'), .02)
    kubus((12, .07, 1.16), (a - 6.09, y - .03, .58), kayu('panel kayu', '#9c6840', '#694224', .6, 'Z'), .01); kubus((12, .11, .08), (a - 6.09, y - .05, 1.19), kd, .02); H, E = Vector((b + .10, y - .16)), Vector((b + .62, y - 1.58)); d = E - H; M = (H + E) / 2; q = math.atan2(d.y, d.x); dp = kayu('daun pintu', '#a87043', '#6d4526', .8, 'Z')
    with Kumpul() as g: kubus((d.length, .08, t - .1), (0, 0, t / 2), dp, .02); [kubus((d.length - .5, .10, u), (0, 0, z), kayu('panel pintu', '#96623a', '#5f3b20', .8, 'Z'), .03) for z, u in ((.78, .95), (2.35, 1.75))]
    induk(g.isi, (M.x, M.y, 0), (0, 0, q))
    # gudang: tong-tong kayu
    kubus((30, 30, .1), (0, 0, -.05), kayu('lantai joule', '#a87548', '#6d4628', .35, 'X', .5, .25), 0); kubus((9, .2, 8), (4.2, 7.0, 4), mat('dinding gudang', '#e0a368', .95, benjol=.3, frek=5), 0); [_tong(x, 5.90, z, .47, 1.15, (pi / 2, 0, 0)) for x, z in ((3.72, 1.93), (4.68, 1.93), (4.20, 2.75))]; kubus((2.6, 1.3, .13), (4.2, 5.3, 1.40), kayu('rak tong', '#8a5631', '#57351d', 1, 'X'), .02); [antara((x, 4.8, 0), (x, 4.8, 1.36), .07, kayu('rak tong', '#8a5631', '#57351d', 1, 'X')) for x in (3.05, 5.35)]; [_tong(x, u, 0, .46, 1.10) for x, u in ((3.68, 4.45), (4.72, 4.75))]; lampu((3.9, 3.5, 5.0), 230, 1.0, '#ffd08c', (4.2, 5.2, 1.5))
    # jendela
    wx, wz = -2.32, 3.16; kubus((1.72, .06, 2.0), (wx, y - .01, wz), _gradasi('#4c82d0', '#1a3a7c', wz - 1, wz + 1), 0); [bola(q, (wx + u, y - .05, wz + v), pijar('bintang malam', '#ffffff', 3), seg=10) for u, v, q in ((-.55, .62, .018), (-.2, .30, .014), (.12, .75, .016), (-.62, -.20, .014), (.46, -.35, .013), (-.25, -.55, .012))]; bubut([(0, 0), (.21, 0), (.21, .01), (0, .01)], pijar('bulan malam', '#fff3cf', 2.4), (wx + .44, y - .045, wz + .45), rot=(pi / 2, 0, 0))
    ks = mat('kusen malam', '#f0e4cc', .6); [kubus((.09, .16, 2.12), (wx + e, y - .07, wz), ks, .02) for e in (-.88, 0, .88)]; [kubus((1.80, .12, .09), (wx, y - .06, wz + e), ks, .02) for e in (-1.02, 0, 1.02)]; kubus((2.1, .30, .08), (wx, y - .14, wz - 1.10), ks, .02)
    langit([(-1, '#6a5644'), (0, '#a59685'), (1, '#a9bbdb')], .75); lampu((-3.6, -6.2, 5.6), 560, 2.6, '#ffdcae', (.2, 0, 1.4)); lampu((5.2, -5.6, 4.6), 230, 3, '#a9c0ff', (.8, 0, 1.4)); kamera((.6, -9.0, 2.75), (.86, 0, 1.84), 49.5); return dict(terang=.34)
def _bata(x0, x1, z0, z1, y, W=('#86a9ae', '#7a9da4', '#94b5b8'), nat='#c3d0cd'):
    """Dinding bata bercat, menghadap kamera."""
    kubus((x1 - x0, .3, z1 - z0), ((x0 + x1) / 2, y + .20, (z0 + z1) / 2), mat('nat bata', nat, .95), 0); r = _acak(4); B = [bmesh.new() for _ in W]; z, k = z0, 0
    while z < z1:
        x = x0 - (.36 if k % 2 else 0)
        while x < x1: b = B[r.randrange(len(W))]; bmesh.ops.create_cube(b, size=1, matrix=Matrix.Translation((x + .36, y + .04 + r.uniform(-.012, .012), z + .15)) @ Matrix.Diagonal((.68, .12, .262, 1))); x += .72
        z += .30; k += 1
    for b, w in zip(B, W): o = dari_bm('bata', b, mat('bata ' + w, w, .9, benjol=.5, frek=9, jarak=.03, ragam=.2, gelap=campur(w, '#4c6f78', .4)), (0, 0, 0), (0, 0, 0), False); e = o.modifiers.new('t', 'BEVEL'); e.width = .018; e.segments = 2
def u8s_joule_kincir():
    """Percobaan roda kincir Joule di ruang bawah tanah: dua beban turun memutar kincir di dalam air lewat dua katrol; Joule membungkuk membaca termometernya."""
    k, tb = mat('kuningan cerah', '#efb13e', .28, logam=.6), mat('tembaga cerah', '#e2824a', .28, logam=.6); kb = kayu('bangku joule', '#b57a45', '#7a4d29', .8, 'X', .45, .3); tl = mat('tali joule', '#fff0c4', .85, benjol=.4, frek=40, jarak=.01)
    zb = .92; kubus((2.7, 1.7, .14), (0, 0, zb - .07), kb, .03); [antara((x * 1.12, y * .62, 0), (x * 1.05, y * .55, zb - .1), .085, kb) for x in (-1, 1) for y in (-1, 1)]; kubus((2.2, .10, .14), (0, -.58, .42), kb, .02)
    # bejana terpotong, air, kincir
    R, H = 1.0, 1.50; a0, a1 = rad(-28), rad(208); bubut([(0, .05), (R - .07, .05), (R - .07, H), (R, H), (R, 0), (0, 0)], tb, (0, 0, zb), a0, a1, seg=80, tutup=True); bubut([(0, 0), (R, 0), (R, .05), (0, .05)], tb, (0, 0, zb), seg=80); [bubut([(R, z), (R + .035, z + .02), (R + .035, z + .07), (R, z + .09)], tb, (0, 0, zb), a0, a1, seg=80) for z in (.03, H - .12)]; bubut([(.10, H - .01), (R + .05, H - .01), (R + .05, H + .07), (.10, H + .07), (.10, H - .01)], tb, (0, 0, zb), seg=80)
    bubut([(R - .075, .055), (R - .075, 1.24), (R - .085, 1.24), (R - .085, .055)], mat('air belakang', '#4fb4e6', .5, pijar=.22), (0, 0, zb), a0, a1, seg=80); silinder(R - .085, .014, (0, 0, zb + .054), mat('air bawah', '#3a9fd2', .5, pijar=.14), .002); tanpa_bayang(bubut([(0, .072), (R - .09, .072), (R - .09, 1.24), (0, 1.24)], mat('air bejana', '#6fd0f8', .2, alfa=.07, pijar=.08), (0, 0, zb), seg=80)); kd = mat('kincir', '#f09a0c', .32, logam=.35, lapis=.4)
    antara((0, 0, zb + .10), (0, 0, 3.10), .045, k)
    for z in (.38, .90):
        antara((0, 0, zb + z - .13), (0, 0, zb + z + .13), .085, kd); [kubus((.66, .035, .36), (.46 * cos(a), .46 * sin(a), zb + z), kd, .010, (0, 0, a)) for a in [2 * pi * i / 6 + .28 for i in range(6)]]
    # rol kayu berengkol, tali, katrol, pemberat, penggaris
    zr = 3.52; kr = kayu('rol joule', '#e0a562', '#a56c38', 1.2, 'Z', .4, .3); silinder(.27, .78, (0, 0, 3.12), kr, .03); [silinder(.34, .07, (0, 0, z), kr, .02) for z in (3.09, 3.86)]; [pipa([(.282 * cos(a), .282 * sin(a), zr - .12 + .055 * j) for a in [2 * pi * i / 20 for i in range(20)]], .029, tl, siklik=True) for j in range(6)]; antara((0, 0, 3.90), (0, 0, 4.12), .035, k); antara((0, 0, 4.12), (.34, -.1, 4.12), .030, k); antara((.34, -.1, 4.10), (.34, -.1, 4.36), .045, kr)
    rg = .32; zk = zr - rg; hx = 2.78
    for s, zw in ((-1, 1.45), (1, 1.45)):
        yy = s * .282; C = Vector((s * hx, yy, zk))
        with Kumpul() as g: _katrol(.43, rg, .20, mat('katrol joule', '#d8492f', .35, lapis=.5), k)
        induk(g.isi, tuple(C)); antara((s * hx, yy, zk), (s * hx, yy + .42, zk), .045, k); kubus((.24, .24, 3.45), (s * hx, yy + .46, 1.725), kayu('tiang joule', '#b57a45', '#7a4d29', .9, 'Z'), .03); kubus((.95, .7, .14), (s * hx, yy + .46, .07), kb, .03)
        rt = rg + .028; pipa([(0, yy, zr + .028)] + [(C.x + s * rt * sin(b), yy, C.z + rt * cos(b)) for b in [pi / 2 * i / 10 for i in range(11)]] + [(C.x + s * rt, yy, zw + .74)], .028, tl, jenis='POLY'); x = C.x + s * rt; pb = mat('timah', '#7d8796', .35, logam=.6)
        silinder(.33, .60, (x, yy, zw), pb, .05); silinder(.11, .08, (x, yy, zw + .60), pb, .02); pipa([(x + .07 * cos(b), yy, zw + .73 + .07 * sin(b)) for b in [2 * pi * i / 14 for i in range(14)]], .020, k, siklik=True)
        px = s * 3.72; kubus((.32, .07, 3.1), (px, yy + .02, 1.60), mat('penggaris', '#ffe9b4', .6), .015); kubus((.62, .5, .10), (px, yy + .02, .05), kb, .02); [kubus((.18 if i % 5 == 0 else .10, .01, .020), (px - s * (.16 - (.09 if i % 5 == 0 else .05)), yy - .02, .25 + .093 * i), mat('garis penggaris', '#3a2c1c', .8), 0) for i in range(31)]
    _termometer((-.60, -.36, zb + .60), (-.60, -.36, 3.32), .066, .66); silinder(.10, .10, (-.60, -.36, zb + H + .05), mat('gabus', '#d6a872', .9), .02)
    # Joule membungkuk
    jx, jy = -1.86, -.16; _boneka((jx, jy, 1.31), [(jx - .28, jy - .20, .02), (jx + .18, jy + .18, 0)], [(-1.10, -.64, 1.98), (-1.12, .10, 2.02)], leher=(.74, 1.58), pandang=(-.60, -.36, 2.72), siku=((-.2, -.7, -.9), (-.2, .7, -.9)), jinjit=(.25, 0), jas=('#9a5f33', -1.30), **JOULE)
    with Kumpul() as g: kubus((.50, .38, .05), (0, 0, 0), mat('sampul catatan', '#d8372c', .6), .012); kubus((.46, .34, .03), (.0, 0, .035), mat('halaman', '#fff6df', .85), .005)
    induk(g.isi, (-1.06, -.50, 2.12), (.45, -.10, .25))
    # ruang bawah tanah
    _bata(-8, 8, 0, 7.2, 2.4); kubus((30, 20, .1), (0, -3, -.05), mat('lantai batu', '#cbb596', .85, benjol=.6, frek=4, jarak=.05, ragam=.4, gelap='#a68f70', frek2=1.2), 0); [kubus((.03, 20, .012), (-9 + 1.8 * i, -3, .002), mat('celah lantai', '#7d6b55', .9), 0) for i in range(11)]; [kubus((30, .03, .012), (0, -8 + 1.8 * i, .002), mat('celah lantai', '#7d6b55', .9), 0) for i in range(6)]
    kubus((18, .5, .42), (0, .9, 5.62), kayu('balok loteng', '#9a6238', '#643d20', .8, 'X'), .04); lx, ly = 1.42, 1.55; pipa([(lx, ly, 5.5), (lx, ly, 5.02)], .02, _besi('#3a3f4a', .5)); lh = _besi('#3a3f4a', .45); bubut([(0, .72), (.10, .66), (.26, .52), (.28, .50), (0, .50)], lh, (lx, ly, 4.32), seg=32); silinder(.28, .06, (lx, ly, 4.26), lh, .02); [antara((lx + .24 * cos(a), ly + .24 * sin(a), 4.3), (lx + .24 * cos(a), ly + .24 * sin(a), 4.84), .016, lh) for a in (.8, 2.37, 3.94, 5.5)]; _api(.105, .42, pijar('api', '#ffb23e', 6), (lx, ly, 4.33)); _api(.055, .22, pijar('inti api', '#fff2c4', 16), (lx, ly - .07, 4.35)); titik((lx, ly - .2, 4.55), 70, '#ffb45e', .14)
    kubus((1.5, .06, .95), (-1.45, 2.36, 4.62), _gradasi('#d6efff', '#7cc0f0', 4.15, 5.1), 0); jk = mat('kusen bawah tanah', '#8a5a34', .7); [kubus((.10, .18, 1.05), (-1.45 + e, 2.32, 4.62), jk, .02) for e in (-.78, 0, .78)]; [kubus((1.60, .14, .10), (-1.45, 2.33, 4.62 + e), jk, .02) for e in (-.50, .50)]; _tong(1.72, 1.55, 0, .55, 1.35)
    langit([(-1, '#6a5a4a'), (0, '#c9bfae'), (1, '#e4ebf4')], .65); lampu((-5.0, -7.5, 7.0), 950, 3, '#ffe6c2', (0, 0, 2)); lampu((6.5, -7, 5.0), 380, 3.5, '#cfe0ff', (0, 0, 2)); kamera((.30, -13.2, 3.10), (0, 0, 2.52), 53); return dict(terang=.22)
def _keping_j(x, y, s=1, q=76):
    """Keping kuningan bertuliskan J yang berdiri menghadap kamera; tepi atasnya bersandar pada papan yang mukanya di y."""
    k, d = mat('kuningan keping', '#f0b63c', .30, logam=.55, lapis=.3), mat('kuningan dalam', '#dc9a26', .45, logam=.4); r = .62; J = [(-.13, .36), (.24, .36), (.24, .27), (.135, .27), (.135, -.12)] + [(-.085 + .22 * cos(rad(a)), -.12 + .22 * sin(rad(a))) for a in range(-10, -176, -15)] + [(-.085 + .095 * cos(rad(a)), -.12 + .095 * sin(rad(a))) for a in range(-160, 0, 20)] + [(.01, -.12), (.01, .27), (-.13, .27)]
    with Kumpul() as g:
        bubut([(0, 0), (r - .02, 0), (r, .02), (r, .12), (r - .02, .15), (r - .08, .15), (r - .10, .11), (0, .11)], k, seg=96); silinder(r - .11, .012, (0, 0, .106), d, .002); lempeng([(a * 1.10 - .03, b * 1.10 - .01) for a, b in J], .05, mat('huruf keping', '#4a2a08', .5), (0, 0, .128), tumpul=.006)
    a = rad(q); induk(g.isi, (x, y - r * s * cos(a), r * s * sin(a)), (a, 0, 0), s)
def u8s_joule_satuan():
    """Pemberat di katrol, lilin menyala, baterai dengan lampu, dan roti berderet di undakan kayu; di depan masing-masing ada keping kuningan yang sama bertuliskan J."""
    X = (-4.28, -1.42, 1.44, 4.30); zu, yb, w = 1.45, 1.30, 1.25; k = mat('kuningan cerah', '#efb13e', .28, logam=.6); kw = kayu('alas alat', '#dda15c', '#a26a35', 1, 'X', .4, .3)
    kubus((11.9, 2.4, .16), (0, 1.36, zu - .08), kayu('papan undakan', '#c98a52', '#8a5630', .5, 'X', .4, .3), .04); kubus((11.6, 2.15, zu - .16), (0, 1.38, (zu - .16) / 2), kayu('muka undakan', '#a86c3e', '#6d4224', .5, 'X', .45, .25), .02)
    with Kumpul() as G:
        # pemberat di katrol
        with Kumpul() as g:
            kubus((1.9, 1.2, .14), (0, 0, .07), kw, .04); antara((-.72, 0, .1), (-.72, 0, 3.52), .075, k); antara((-.88, 0, 3.40), (.40, 0, 3.40), .06, k); bola(.10, (-.72, 0, 3.58), k, seg=24); bola(.075, (.42, 0, 3.40), k, seg=20); C = Vector((.18, 0, 2.62)); tl = mat('tali satuan', '#fff0c4', .85, benjol=.4, frek=40, jarak=.01)
            with Kumpul() as h: _katrol(.50, .37, .20, mat('katrol satuan', '#d8492f', .35, lapis=.5), k); [antara((0, e * .14, -.02), (0, e * .14, .62), .028, k) for e in (-1, 1)]; kubus((.09, .34, .05), (0, 0, .62), k, .015); antara((0, 0, .62), (0, 0, .78), .028, k)
            induk(h.isi, tuple(C)); rt = .397; px = C.x + rt; pl = C.x - rt; pipa([(px, 0, 1.58)] + [(C.x + rt * cos(a), 0, C.z + rt * sin(a)) for a in [pi * i / 16 for i in range(17)]] + [(pl, 0, 1.4), (pl, 0, .32)], .028, tl, jenis='POLY'); antara((pl, 0, .12), (pl, 0, .34), .035, k); antara((pl - .13, 0, .30), (pl + .13, 0, .30), .035, k)
            bubut([(0, 0), (.36, 0), (.40, .04), (.40, .52), (.36, .56), (.12, .62), (.10, .72), (0, .72)], mat('timah', '#7d8796', .35, logam=.6), (px, 0, .78), seg=64); pipa([(px + .075 * cos(a), 0, 1.55 + .075 * sin(a)) for a in [2 * pi * i / 14 for i in range(14)]], .022, k, siklik=True)
        induk(g.isi, (X[0], yb, zu), skala=w)
        # lilin
        with Kumpul() as g:
            bubut([(0, 0), (.62, 0), (.86, .10), (.90, .16), (.86, .18), (.62, .09), (.34, .09), (.32, .42), (.26, .42), (.25, .10), (0, .10)], k, seg=80); pipa([(.82, 0, .14), (1.12, 0, .20), (1.18, 0, .42), (.98, 0, .46), (.84, 0, .20)], .045, k); ln = mat('lilin', '#fff4dc', .5, sss=.4, pijar=.16); bubut([(0, .1), (.275, .1), (.27, 2.08), (.25, 2.15), (.15, 2.12), (0, 2.08)], ln, seg=48)
            [pipa([(.262 * cos(a), .262 * sin(a), 2.12), (.290 * cos(a), .290 * sin(a), 2.1 - l * .5), (.290 * cos(a), .290 * sin(a), 2.1 - l)], .038, ln, ujung=lambda t: .7 + .5 * t) for a, l in ((-1.75, .34), (-1.15, .78), (-.55, .22), (.3, .5), (2.6, .45))]; [bola(.050, (.290 * cos(a), .290 * sin(a), 2.1 - l), ln, (1, 1, 1.25), 20) for a, l in ((-1.75, .34), (-1.15, .78), (-.55, .22), (.3, .5), (2.6, .45))]; pipa([(0, 0, 2.05), (.01, 0, 2.24), (.035, 0, 2.34)], .016, mat('sumbu', '#2a211a', .9)); _api(.175, .96, pijar('api lilin', '#ff9c1e', 2.6), (.02, 0, 2.22)); _api(.095, .50, pijar('inti api', '#fff0b4', 7), (.12, -.139, 2.25))
        induk(g.isi, (X[1], yb, zu), (0, 0, -.62), w); titik((X[1], yb - .55, zu + 3.35), 95, '#ffb45e', .20); titik((X[1], yb + .8, zu + 3.35), 60, '#ffb45e', .20)
        # baterai dan lampu
        with Kumpul() as g:
            bx, lx = -.64, .48; silinder(.42, 1.36, (bx, 0, .0), mat('baterai hijau', '#2f9a5b', .3, lapis=.7), .05); [silinder(.424, .10, (bx, 0, z), mat('baterai pita', '#fff3d2', .35, lapis=.5), .02) for z in (.14, 1.10)]; silinder(.40, .05, (bx, 0, 1.35), mat('tutup baterai', '#d7dde6', .3, logam=.8), .02); silinder(.13, .13, (bx, 0, 1.39), mat('tutup baterai', '#d7dde6', .3, logam=.8), .03)
            silinder(.56, .20, (lx, 0, 0), kw, .04); silinder(.23, .44, (lx, 0, .20), k, .03); [bubut([(.23, z), (.255, z + .03), (.23, z + .06)], k, (lx, 0, 0), seg=40) for z in (.30, .39, .48)]; tanpa_bayang(bubut([(.16, .62), (.165, .72), (.19, .82), (.225, .90), (.27, .962)] + [(.54 * cos(rad(a)), 1.43 + .54 * sin(rad(a))) for a in range(-55, 90, 5)] + [(0, 1.97)], mat('kaca bohlam', '#ffd75e', .03, lapis=1, alfa=.34, pijar=1.1), (lx, 0, 0), seg=64)); [antara((lx + e * .06, 0, .62), (lx + e * .17, 0, 1.30), .014, k) for e in (-1, 1)]; pipa([(lx - .17 + .34 * i / 24, 0, 1.30 + .065 * sin(pi * i / 1.5)) for i in range(25)], .034, pijar('kawat pijar', '#fff0b8', 30))
            ka, kh = mat('kabel merah', '#d8322a', .4, lapis=.4), mat('kabel biru', '#2f6fd0', .4, lapis=.4); pipa([(bx, 0, 1.48), (bx + .05, -.05, 1.80), (bx + .42, -.24, 1.82), (bx + .72, -.34, 1.20), (lx - .40, -.36, .50), (lx - .20, -.10, .32)], .040, ka); pipa([(bx + .05, -.40, .06), (bx + .20, -.62, .045), (lx - .10, -.74, .045), (lx + .26, -.60, .08), (lx + .30, -.40, .26), (lx + .16, -.17, .32)], .040, kh)
        induk(g.isi, (X[2], yb, zu), skala=w); titik((X[2] + .60, yb - .95, zu + 1.75), 60, '#ffc866', .22); titik((X[2] + .60, yb + .95, zu + 1.85), 70, '#ffc866', .22)
        # roti
        with Kumpul() as g:
            kubus((2.1, 1.5, .12), (0, .05, .06), kw, .05); S = _lengkung([(-.72, 0), (-.74, .62), (-.92, .84), (-.88, 1.18), (-.52, 1.40), (0, 1.46), (.52, 1.40), (.88, 1.18), (.92, .84), (.74, .62), (.72, 0)], 6); ku, dl = mat('kulit roti', '#c8763a', .7, benjol=.4, frek=10, jarak=.02, ragam=.4, gelap='#9c5422'), mat('isi roti', '#ffeabf', .9, sss=.2, benjol=1, frek=16, jarak=.05); f = 1.02
            o = _badan([(a * f + .10, b * f + .12) for a, b in S], .80, ku, .10); o.location = (0, .30, 0); o = _badan([(a * f - .10, b * f + .12) for a, b in S], .26, ku, .05); o.location = (0, -.32, 0); c = Vector((-.10, .70 * f + .12)); o = _badan([(c.x + (a * f - .10 - c.x) * .88, c.y + (b * f + .12 - c.y) * .89) for a, b in S], .04, dl, .01); o.location = (0, -.445, 0)
            r = _acak(3); _butiran([(r.uniform(-.95, .95), -.64 + r.uniform(-.04, .10), .13, r.uniform(.014, .038)) for _ in range(34)], mat('remah', '#f3cf90', .9))
        induk(g.isi, (X[3], yb, zu), skala=w)
    [_keping_j(x, .30, 1.28) for x in X]
    kubus((44, 26, .4), (0, 4, -.2), kayu('meja satuan', '#8f5a34', '#5d3a20', .4, 'X', .42, .3), .05); dp = mat('dinding papan', '#4aa0bd', .7, benjol=.12, frek=6); [kubus((1.27, .2, 12), (-9.1 + 1.3 * i, 3.7, 5.6), dp, .03) for i in range(15)]; kubus((30, .1, 14), (0, 3.85, 6), mat('celah papan', '#2a6c84', .9), 0)
    langit([(-1, '#5a4c40'), (0, '#c4bdb0'), (1, '#e4ecf5')], .65); lampu((-6, -9, 9), 1350, 3.2, '#ffe4ba', (0, 0, 2.2)); lampu((8, -9, 6), 480, 4, '#d5e3ff', (0, 0, 2.2)); kamera((0, -17.5, 4.9), (0, 0, 3.02), 51); return dict(terang=.18)

# ---------- benda untuk alat dan diagram (berlatar tembus) ----------
TS = 3.04   # skala tokoh di lembar alat: tinggi berdirinya 9 satuan = 1,5 m
def _sikap8(X, Z, pinggul, kaki, tangan, leher=(.03, 1.75), mata=(7, 6.5), **w):
    """Satu sikap tokoh alat. (X, Z) = titik berdirinya; semua titik ditulis (x, z) dari sana. Indeks 0 = sisi dekat kamera."""
    T = lambda p, y: (X + p[0], y, Z + p[1]); return _boneka(T(pinggul, 0), [T(p, s * .42) for s, p in zip((-1, 1), kaki)], [T(p, s * .50) for s, p in zip((-1, 1), tangan)] if tangan else (None, None), leher=leher, pandang=T(mata, 0), s=TS, **{**AKU, **w})
def u8_tokoh():
    """Tokoh untuk alat dalam 16 sikap, 96 x 28 satuan: 8 kolom x 2 baris kotak 12 x 14; kotak ke-i ada di kolom i % 8, baris i // 8. Dua sikap yang berpasangan ditampilkan bergantian supaya tokohnya tampak bergerak.
    Letak di dalam kotak (satuan, dari kiri atas): lantai y = 13, titik berdiri x = 5, ubun-ubun y = 4. Telapak yang menyentuh benda:
    0-1 mendorong: muka telapak x = 8,0, y = 9,4 sampai 10,3 (benda yang didorong mulai di x = 8,0). 2-3 berjalan memeluk benda: alas benda (6,75; 9,0). 4 jongkok: alas benda (6,75; 13). 5 setengah berdiri: alas benda (6,75; 10,6) = 0,4 m.
    6 berdiri memegang benda di dada: alas benda (6,75; 8,2) = 0,8 m. 14 mengangkat benda: alas benda (6,75; 5,8) = 1,2 m. Gambar bendanya ditaruh di bawah gambar tokoh, jadi tangannya tampak di depan benda.
    7-8 naik tangga: titik jalurnya (5; 12,36), yaitu garis yang menghubungkan tengah anak-anak tangga setinggi 1,29 dan sedalam 1,99. 9-10 menarik tali tegak di x = 6,7 ke bawah; tangan di y = 5,65 dan 7,55 (9), 6,45 dan 7,3 (10).
    11 tergantung di tali x = 6,7: tangan y = 3,95 dan 4,95, telapak kaki 1,2 di atas lantai. 12-13 membungkuk menarik tali tegak di x = 8,6 ke atas; tangan y = 8,9 dan 9,85 (12), 9,4 dan 10,3 (13); ujung sepatunya x = 5,7. 15 berdiri."""
    J = dict(celana='#3f5f9e')
    def t(i, *a, **w): _sikap8(-43 + 12 * (i % 8), (1, -13)[i // 8], *a, **w, **J)
    P = ((2.726, 2.95), (2.726, 3.35)); t(0, (-.75, 3.05), ((-3.0, .2), (.35, 0)), P, (1.245, 1.23), (7, 3.6), jinjit=(.5, 0)); t(1, (-.72, 3.12), ((-.80, .50), (-1.75, .08)), P, (1.245, 1.23), (7, 3.6), jinjit=(.30, .22))
    P = ((1.85, 4.85), (1.80, 4.85)); q = dict(siku=((-.5, -.5, -1), (-.5, .5, -1))); t(2, (0, 3.80), ((1.2, .05), (-1.2, .22)), P, (-.05, 1.75), jinjit=(-.12, .5), **q); t(3, (.02, 3.98), ((-.45, .62), (.05, 0)), P, (-.07, 1.75), jinjit=(.55, 0), **q)
    t(4, (-1.25, 1.60), ((-.15, 0), (.10, 0)), ((1.80, .85), (1.75, .85)), (1.22, 1.25), (3.2, 1.6))
    t(5, (-.95, 2.95), ((-.15, 0), (.10, 0)), ((1.85, 3.25), (1.80, 3.25)), (.75, 1.58), (4, 3.4), siku=((-.6, -.4, -1), (-.6, .4, -1)))
    t(6, (0, 3.98), ((-.10, 0), (.12, 0)), ((1.85, 5.65), (1.80, 5.65)), **q)
    q = dict(siku=((-1, 0, -.4), (-1, 0, -.4))); t(7, (.05, 4.10), ((1.0, 1.29), (-1.0, .22)), ((-.95, 4.55), (1.55, 5.15)), (.30, 1.72), (6, 8), jinjit=(0, .5), **q); t(8, (.0, 4.56), ((-.05, .645), (.10, 1.85)), ((.62, 5.0), (-.30, 4.85)), (.20, 1.73), (6, 8.4), jinjit=(0, .35), **q)
    q = dict(siku=((-.3, -1, -.6), (-.3, 1, -.6))); t(9, (-.12, 3.88), ((.55, 0), (-.60, 0)), ((1.7, 7.35), (1.7, 5.45)), (-.12, 1.74), (4, 8.6), **q); t(10, (-.22, 3.68), ((.55, 0), (-.60, 0)), ((1.7, 5.70), (1.7, 6.55)), (-.16, 1.74), (4, 7.4), **q)
    t(11, (.30, 4.85), ((-.10, 1.20), (.62, 1.42)), ((1.7, 9.05), (1.7, 8.05)), (-.04, 1.75), (4, 9.8), jinjit=(.6, .55), siku=((-.2, -1, -.5), (.2, 1, -.8)))
    q = dict(siku=((-.3, -.4, -1), (-.3, .4, -1))); t(12, (-.95, 3.45), ((-.15, 0), (-1.15, 0)), ((3.6, 4.10), (3.6, 3.15)), (1.66, .62), (4.4, 1.5), **q); t(13, (-1.0, 3.32), ((-.15, 0), (-1.15, 0)), ((3.6, 2.70), (3.6, 3.60)), (1.69, .50), (4.4, .8), **q)
    t(14, (.05, 3.98), ((-.25, 0), (.35, 0)), ((1.85, 8.05), (1.80, 8.05)), (-.02, 1.75), (3, 9.6), siku=((.4, -1, -.6), (.4, 1, -.6))); t(15, (0, 4.0), ((-.10, 0), (.12, 0)), None)
    _terang(2.6); kamera_datar(96, 4); return dict(tembus=True)
def _di(isi, x, z, k=1, y=0, rot=(0, 0, 0)):
    """Menaruh sekelompok benda (dari Kumpul) di (x, y, z), diperbesar k kali."""
    return induk(isi, (x, y, z), rot, k)
def _peti8(L=1.0, papan=5):
    """Peti kayu bersisi L; alasnya di z = 0, berpusat di x = y = 0. Muka depannya berbingkai dengan satu palang miring."""
    a, b, c, d = kayu('papan peti', '#efbd7c', '#cf9654', 5.0 / L, 'X', .55, .1), kayu('bingkai peti', '#d3924f', '#a96d36', 5.0 / L, 'Z', .5, .15), kayu('palang peti', '#d3924f', '#a96d36', 5.0 / L, 'X', .5, .15), mat('dalam peti', '#5e3a1e', .95); n = mat('paku peti', '#4d525d', .35, logam=.9); t = .035 * L; h = L / papan
    kubus((L * .86, L * .86, L * .94), (0, 0, L / 2), d, 0)
    for i in range(papan): z = h * (i + .5); [kubus((L - 2 * t, t, h * .93), (0, s * (L / 2 - 1.5 * t), z), a, .012 * L) for s in (-1, 1)]; [kubus((t, L - 2 * t, h * .93), (s * (L / 2 - 1.5 * t), 0, z), a, .012 * L) for s in (-1, 1)]; kubus((L - 2 * t, h * .93, t), (0, -L / 2 + h * (i + .5), L - t / 2), a, .012 * L)
    w = .13 * L
    for s in (-1, 1):
        for q in (-1, 1): kubus((w, t, L), (q * (L / 2 - w / 2), s * (L / 2 - t / 2), L / 2), b, .012 * L); kubus((t, w, L), (q * (L / 2 - t / 2), s * (L / 2 - w / 2 - t), L / 2), b, .01 * L)
        [kubus((L - 2 * w, t, w), (0, s * (L / 2 - t / 2), z), c, .012 * L) for z in (w / 2, L - w / 2)]
    e = L - 2 * w; kubus((e * 2 ** .5 * .985, t * .8, w * .9), (0, -L / 2 + t * .62, L / 2), c, .01 * L, (0, -pi / 4, 0)); [bola(.012 * L, (q * (L / 2 - w / 2), -L / 2 - .002, z), n, (1, .5, 1), 12) for q in (-1, 1) for z in (w * .3, w * .72, L - w * .3, L - w * .72)]
def _galon(h=1.0, isi=.80):
    """Galon air 19 liter berdiri, tinggi h (27 x 49 cm pada ukuran asli); alasnya di z = 0. isi = tinggi airnya sebagai bagian dari h."""
    k = h / 49; P = [(0, .8), (9.5, .8), (10.8, 0), (12.6, 0), (13.5, 1.2), (13.5, 6.4), (12.7, 7.3), (12.7, 8.5), (13.5, 9.4), (13.5, 14.8), (12.5, 15.9), (12.5, 19.1), (13.5, 20.2), (13.5, 25.6), (12.7, 26.5), (12.7, 27.7), (13.5, 28.6), (13.5, 33.0), (13.1, 35.0), (11.9, 37.2), (9.6, 39.2), (6.6, 41.0), (4.2, 42.4), (3.1, 43.6), (2.9, 44.6), (2.9, 47)]
    m, a, t = mat('plastik galon', '#9fd4fb', .08, lapis=1, alfa=.36, pijar=.06), mat('air galon', '#3f9fe6', .12, lapis=1, pijar=.10, ragam=0), mat('tutup galon', '#1f66d0', .35, lapis=.6); tanpa_bayang(bubut([(r * k, z * k) for r, z in P], m, seg=80, sudut=60)); q = isi * 49
    W = [(max(0, r - .55), z) for r, z in P if z < q]; r1 = W[-1][0]; bubut([(0, .012 * h)] + [(r * k, max(z, .6) * k) for r, z in W[1:]] + [(r1 * k, q * k), (0, q * k)], a, seg=80, sudut=60); bubut([(0, 44.6 * k), (3.5 * k, 44.6 * k), (3.7 * k, 45.0 * k), (3.7 * k, 48.4 * k), (3.3 * k, 49 * k), (0, 49 * k)], t, seg=48); bubut([(3.75 * k, 44.4 * k), (4.0 * k, 44.4 * k), (4.0 * k, 45.2 * k), (3.75 * k, 45.2 * k)], t, seg=48)
def _karung(h=7.0):
    """Karung beras yang mulutnya diikat; alasnya di z = 0, ikatannya di z = 0,83 h, lebarnya 0,74 h."""
    k = h / 7; Z = [(0, 1.75), (.22, 2.22), (.9, 2.48), (2.0, 2.60), (3.2, 2.50), (4.2, 2.18), (4.9, 1.62), (5.4, .98), (5.82, .50), (6.15, .72), (6.6, 1.02), (7.0, 1.24)]; H = _lengkung(Z, 6); n = len(H) - 1
    def f(i, j, e=0):
        z, r = H[min(n, round(j * n))]; a = 2 * pi * i; c, s = cos(a), sin(a); p = max(0, (z - 3.6) / 2.2); q = 1 + .10 * min(1, p) ** 2 * sin(13 * a) + .030 * noise.noise(Vector((c * 1.6, s * 1.6, z * .9))) * 1.6 + (.10 * sin(7 * a + 1) if z > 6.1 else 0); r = r * q + e; g = .74
        return r * (abs(c) ** g) * (1 if c > 0 else -1) * k, r * .62 * (abs(s) ** g) * (1 if s > 0 else -1) * k, z * k
    m = mat('kain karung', '#f6efdd', .9, benjol=.55, frek=34 / k, jarak=.02 * k); lembar(f, 104, n, m); jala('alas karung', [f(i / 60, 0) for i in range(60)], [tuple(range(60))], m); g = mat('garis karung', '#2f9a5b', .85, benjol=.4, frek=34 / k, jarak=.02 * k)
    for a, b in ((.105, .150), (.180, .200), (.505, .550), (.450, .470)): lembar(lambda i, j: f(i, a + (b - a) * j, .022), 104, 6, g)
    pipa([(.56 * k * cos(2 * pi * i / 20), .40 * k * sin(2 * pi * i / 20), 5.82 * k) for i in range(20)], .085 * k, mat('tali karung', '#d8402f', .7), siklik=True); pipa([(.1 * k, -.42 * k, 5.80 * k), (.25 * k, -.62 * k, 5.4 * k), (.12 * k, -.80 * k, 4.95 * k)], .06 * k, mat('tali karung', '#d8402f', .7))
    # gambar bulir padi di muka karung
    muka = lambda x, z: (x * k, -(1.615 * (max(0, 1 - (abs(x) / 2.6) ** (2 / .74))) ** .37 + .03) * k, z * k); pd, dn = mat('bulir karung', '#e8a81f', .6), mat('daun karung', '#2f9a5b', .7); T = [(-.35, 1.75), (-.12, 2.3), (.02, 2.75), (.28, 3.1), (.62, 3.18)]; pipa([muka(*q) for q in T], .05 * k, dn)
    for x, z, w in ((-.02, 2.95, .5), (.26, 2.82, -.5), (.12, 3.25, .8), (.48, 2.92, -.7), (.40, 3.38, 1.2), (.74, 3.02, -1.0), (.80, 3.30, 1.7)): bola(.17 * k, muka(x, z), pd, (.62, .35, 1.25), 20, (0, w, 0))
    [lembar(lambda i, j, a=a: muka(-.30 + a * (1.0 * j) + (i - .5) * .30 * sin(pi * min(1, j * .95 + .05)), 1.95 + .85 * j - .35 * j * j), 4, 10, dn) for a in (-1, .95)]
def _batu8(h=1.0):
    """Batu dari gambar pembuka batu-kebun; lebarnya h, tingginya kira-kira 0,75 h, alasnya di z = 0."""
    with Kumpul() as g: bola(.54, (-.1, .1, .27), mat('batu kali', '#9aa1a8', .85, benjol=.9, frek=4, jarak=.07, ragam=.6, gelap='#6b7178', frek2=1.6), (1.06, .56, .82), 96, (0, .10, .12), goyang=.22, frek=2.0)
    k = h / 1.17; return induk(g.isi, (.1 * k, -.1 * k, (.44 - .27) * k), (0, 0, 0), k)
def _ember8(h=1.0, air=True):
    """Ember seng; alasnya di z = 0, puncak gagangnya di z = h, mulutnya selebar 0,79 h setinggi 0,6 h."""
    with Kumpul() as g:
        _timba(_besi('#c9d1db', .32))
        if air: silinder(.435, .02, (0, 0, .70), mat('air ember', '#58bdea', .05, lapis=1, pijar=.15), 0)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), h / 1.244)
def _pot_bunga(h=1.0):
    """Pot tanah liat dengan bunga; alasnya di z = 0, tingginya h, potnya setinggi 0,42 h."""
    k = h / 7; b = mat('pot tanah', '#d2693c', .75, benjol=.25, frek=12, ragam=.25, gelap='#b4532c'); r = _acak(3)
    with Kumpul() as g:
        bubut([(0, 0), (1.28, 0), (1.36, .08), (1.72, 2.2), (1.95, 2.22), (2.0, 2.30), (2.05, 2.86), (1.98, 2.94), (1.80, 2.92), (1.74, 2.6), (0, 2.6)], b, seg=72); silinder(1.76, .1, (0, 0, 2.62), mat('tanah pot', '#5b3a26', .95, benjol=.9, frek=8, jarak=.08), .02)
        dn, bt = mat('daun bunga', '#4fa53f', .55, ragam=.3, gelap='#357a2c', frek=2), mat('tangkai bunga', '#5cae48', .6)
        for i, (x, y, z, w) in enumerate(((-1.45, -.3, 5.3, '#e8447a'), (.05, -.65, 6.15, '#f3b52c'), (1.5, -.2, 5.35, '#e8447a'), (-.75, .5, 6.45, '#ffffff'), (.95, .55, 6.6, '#8a5bd0'))):
            pipa([(x * .18, y * .3, 2.6), (x * .45, y * .5, 3.8), (x * .95, y * .9, z - .1)], .07, bt); m = mat('kelopak ' + w, w, .6, sss=.2); n = Vector((x * .12, -1, .38)).normalized(); q = n.to_track_quat('Z', 'Y')
            with Kumpul() as f: [bola(.34, (.40 * cos(a), .40 * sin(a), 0), m, (1.0, .62, .28), 20, (0, 0, a)) for a in [2 * pi * j / 7 for j in range(7)]]; bola(.25, (0, 0, .08), mat('putik', '#f7c52e' if w != '#f3b52c' else '#8a4b22', .7, benjol=.5, frek=20), (1, 1, .6), 24)
            induk(f.isi, (x, y, z), q.to_euler())
        for i in range(13):
            a = 2 * pi * i / 13 + r.uniform(-.2, .2); l, t = r.uniform(1.5, 2.1), r.uniform(.5, 1.5); c, s = cos(a), sin(a); lembar(lambda u, v, c=c, s=s, l=l, t=t: (c * l * v * .95 - s * (u - .5) * .85 * sin(pi * min(1, .06 + .94 * v)) ** .7, (s * l * v * .95 + c * (u - .5) * .85 * sin(pi * min(1, .06 + .94 * v)) ** .7) * .8, 2.65 + t * 1.6 * sin(pi * .62 * v) - .15 * abs(u - .5)), 6, 10, dn, tebal=.03)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), k)
def _tembok8(w=3.0, h=7.2, t=2.0, n=12):
    """Tembok bata berpenutup; sisi kirinya lurus di x = -w/2, alasnya di z = 0."""
    W = [mat('bata tembok %d' % i, c, .88, benjol=.5, frek=5, jarak=.04, ragam=.3, gelap=campur(c, '#5a2a1a', .4)) for i, c in enumerate(('#c9593a', '#b94d31', '#d66c47', '#c2603f'))]; r = _acak(9); tp = .38; b = (h - tp) / n; kubus((w - .06, t - .06, h - tp), (0, 0, (h - tp) / 2), mat('adukan tembok', '#e3d8c6', .95, benjol=.4, frek=12), 0)
    for i in range(n):
        B = [0, .5, 1] if i % 2 == 0 else [0, .25, .75, 1]
        for u, v in zip(B, B[1:]): kubus(((v - u) * w - .07 * (1 if 0 < u or v < 1 else 0) - (.0 if u == 0 or v == 1 else .0), t, b - .075), (-w / 2 + (u + v) / 2 * w + (.0175 if u == 0 else -.0175 if v == 1 else 0) * -1, 0, b * (i + .5)), W[r.randrange(4)], .035)
    kubus((w + .34, t + .34, tp), (0, 0, h - tp / 2), mat('topi tembok', '#e9dfcc', .85, benjol=.3, frek=8), .07)
def _anak_ban(s=1.0):
    """Anak duduk di ban renang merah, menghadap kanan; dasar bannya di titik nol. Pada s = 1 bannya selebar 1,59 dan tinggi seluruhnya kira-kira 2,3."""
    mr, pt = mat('ban renang', '#e2362c', .3, lapis=.8), mat('pita ban', '#ffffff', .4, lapis=.6); q = .235
    with Kumpul() as k:
        pipa([(.58 * cos(b), .55 * sin(b), q) for b in [2 * pi * j / 32 for j in range(32)]], q, mr, siklik=True); [pipa([((.57 + q * 1.0 * cos(v)) * cos(b), (.55 + q * cos(v)) * sin(b), q + q * sin(v)) for v in [2 * pi * j / 12 for j in range(12)]], .035, pt, siklik=True) for b in (-.75, -2.35, .8, 2.35)]
        _boneka((-.10, 0, q + .28), [(.86, -.2, q + .10), (.86, .2, q + .10)], [(.42, -.60, q + 1.62), (.12, .66, q + 1.62)], leher=(-.10, 1.74), lengan=.5, sepatu='#c98d62', siku=((.3, -1, 0), (.3, 1, 0)), pandang=(6, 0, 1.4), **{**AKU, 'celana': '#2f8f7a'})
    return induk(k.isi, (0, 0, 0), (0, 0, 0), s)
def u8_benda():
    """Sembilan benda, 72 x 8 satuan, kotak 8 x 8; alas semuanya di y = 7,6. Batasnya di dalam kotak (satuan):
    0 peti: muka depan x = 0,7 sampai 7,3, y = 1,0 sampai 7,6 (6,6 x 6,6). 1 galon x = 2,05 sampai 5,95, tutupnya y = 0,4. 2 karung x = 1,35 sampai 6,6, ikatannya (4; 1,8). 3 batu x = 0,5 sampai 7,4, y = 1,9.
    4 ember: puncak gagang (4; 0,6), bibirnya y = 3,5. 5 pot bunga: potnya x = 1,95 sampai 6,05, bibirnya y = 4,8. 6 tas sayur: genggaman talinya (4; 2,4). 7 tembok: muka batanya x = 2,5 sampai 5,5, puncaknya y = 0,3.
    8 anak di ban: dasar ban yang menyentuh lintasan (3,1; 7,6); berputar terhadap titik itu."""
    X = _kotak_sel(9, 8); m = rad(5); A = lambda r=0: (-3.6 + r * sin(m)) / cos(m)
    def taruh(i, z, isi, dx=0): induk(isi, (X[i] + dx, 0, z))
    for i, fn, z in ((0, lambda: _peti8(6.6), A(3.3)), (1, lambda: _galon(7.1), A(1.8)), (2, lambda: _karung(7.0), A(1.2)), (3, lambda: _batu8(7.0), A(.6) + .16), (4, lambda: _ember8(7.0), A(1.85)), (5, lambda: _pot_bunga(6.8), A(1.3)), (7, lambda: _tembok8(), A(1.0))):
        with Kumpul() as g: fn()
        taruh(i, z, g.isi)
    with Kumpul() as g: _tas_sayur()
    induk(g.isi, (X[6], 0, A(.6) + .61 * 5.0), (0, 0, 0), 5.0); _di([_anak_ban(3.15)], X[8] - .9, A(2.3)); _terang(2.5); kamera_datar(72, 5); return dict(tembus=True)
def _kereta8(L=8.4):
    """Kereta mainan merah menghadap kanan, panjang baknya L; tanah di z = 0. Lantai baknya di z = 0,25 L, cincin talinya di (0,56 L; 0,26 L) dari tengah bak."""
    k = L / 8.4; c, d, r = mat('cat kereta', '#d9352b', .3, lapis=.8), mat('cat kereta tua', '#a9241d', .35, lapis=.6), _besi('#d5dae2', .25); kd = kayu('lantai kereta', '#e0a765', '#b27a40', 1, 'X')
    with Kumpul() as g:
        kubus((8.4, 4.4, .34), (0, 0, 1.95), kd, .06)
        for s in (-1, 1): [kubus((8.4, .24, .62), (0, s * 2.2, z), c, .08) for z in (2.42, 3.24)]; [kubus((.24, 4.4, .62), (s * 4.1, 0, z), c, .08) for z in (2.42, 3.24)]; [kubus((.36, .34, 1.72), (x, s * 2.22, 2.76), d, .07) for x in (-3.98, -1.35, 1.35, 3.98)]
        for x in (-2.75, 2.75):
            antara((x, -2.3, 1.15), (x, 2.3, 1.15), .13, r); kubus((.5, 3.4, .55), (x, 0, 1.55), d, .06)
            for s in (-1, 1): _roda(x, s * 2.15, 1.15, 1.15, .52, '#fbf4e4', 5, s); cakram(x, s * 2.46, 1.15, .27, .16, c, .05)
        kubus((.62, .30, .22), (4.45, 0, 2.16), r, .05); cincin(4.80, 0, 2.18, .22, .065, r)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), k)
def _beruang(w='#b57b45'):
    """Boneka beruang duduk menghadap kanan, serong ke kamera; tingginya 4,6, alasnya di z = 0."""
    m, t, h = mat('bulu beruang', w, .95, benjol=.9, frek=42, jarak=.03, ragam=.3, gelap=campur(w, '#5a3818', .35), frek2=6), mat('moncong beruang', '#f0d9b4', .95, benjol=.7, frek=42, jarak=.02), mat('mata beruang', '#17120f', .15, lapis=1)
    with Kumpul() as g:
        bola(1.12, (0, 0, 1.15), m, (1, .95, 1.08), goyang=.03); bola(.80, (0, -.48, 1.15), t, (.85, .75, .95)); bola(1.0, (0, -.05, 3.05), m, (1.08, .98, .96), goyang=.02); bola(.46, (0, -.92, 2.82), t, (1.05, .75, .8)); bola(.15, (0, -1.26, 2.98), h, (1.25, .8, .85), 24); [bola(.105, (q * .36, -.93, 3.26), h, seg=20) for q in (-1, 1)]
        for q in (-1, 1): bola(.40, (q * .86, .05, 3.80), m, (1, .55, 1)); bola(.24, (q * .86, -.16, 3.80), t, (1, .4, 1), 24); kapsul((q * .85, -.05, 1.85), (q * 1.35, -.62, 1.05), .36, m, .33); kapsul((q * .55, -.35, .48), (q * 1.05, -1.45, .46), .46, m, .44); bola(.30, (q * 1.10, -1.86, .50), t, (1, .3, 1), 24)
        pipa([(-.62, -.62, 2.18), (-.2, -.86, 2.12), (.2, -.86, 2.12), (.62, -.62, 2.18)], .12, mat('pita beruang', '#2f9a7a', .6)); [bola(.26, (q * .27, -.96, 2.10), mat('pita beruang', '#2f9a7a', .6), (1.1, .45, .75), 20, (0, q * .4, 0)) for q in (-1, 1)]
    return g.isi
def u8_tarik_kereta():
    """Anak berjalan ke kanan menarik kereta merah berisi boneka beruang; 36 x 20 satuan. Tanah di y = 16. Talinya lurus dari cincin kereta (14,2; 13,7) ke genggaman (21,55; 9,45), jadi naik tepat 30 derajat sepanjang 8,5.
    Kepala boneka paling tinggi y = 9,7, kepala anak y = 3,2; di atas tali dan di kiri atas kosong untuk panah dan label."""
    G = 4.0; X = lambda x: x - 18; Z = lambda z: z - 10 + G; tl = mat('tali tarik', '#f3e2b4', .85, benjol=.8, frek=20, jarak=.03)
    cx = 9.4; induk([_kereta8()], (X(cx), 0, Z(0))); induk(_beruang(), (X(cx - 1.2), .1, Z(2.1)), (0, 0, .75), .98)
    a = (X(cx + 4.80), 0, Z(2.30)); s = 4.40; dx = 7.35; b = (a[0] + dx, -.45, a[2] + dx * math.tan(pi / 6)); pipa([a, tuple((Vector(a) + Vector(b)) / 2), b], .115, tl, jenis='POLY'); pipa([b, (b[0] + .25, b[1] - .05, b[2] - .35), (b[0] + .20, b[1] - .1, b[2] - 1.1), (b[0] + .34, b[1] - .1, b[2] - 1.7)], .115, tl)
    hx = b[0] + 2.35; _boneka((hx, 0, Z(5.45)), [(hx - 1.75, -.62, Z(.32)), (hx + 1.75, .62, Z(.05))], [b, (hx + 1.9, 1.3, Z(6.5))], leher=(.20, 1.74), pandang=(hx + 14, 0, Z(9.5)), s=s, jinjit=(.55, -.15), siku=((-.4, -.3, -1), (-1, .3, -.6)), **{**AKU, 'celana': '#3f5f9e'})
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def _peta(W, H, m=4):
    """Pengubah letak SVG (x, y) menjadi titik dunia di kedalaman d, untuk gambar W x H satuan dengan kamera_datar(W, m) berpusat di titik nol."""
    a = rad(m); return lambda x, y, d=0: Vector((x / 10 - W / 2, d, (H / 2 - y / 10 - d * sin(a)) / cos(a)))
def u8_motor():
    """Motor merah dan pengendara berhelm menghadap kanan, dua kotak 16 x 12: tanpa muatan, dan dengan dua galon di belakang pengendara. Jalannya di y = 11,7.
    Pusat roda belakang (4,57; 10,0) dan roda depan (11,83; 10,0); jari-jari bannya 1,70, bagian dalam peleknya 1,03 (polos, jari-jarinya digambar kode). 1 m = 5,85 satuan."""
    P = _peta(32, 12); K = 5.85; km = mat('karet ikat', '#1f2127', .7)
    for i in (0, 1):
        with Kumpul() as g:
            with Kumpul() as h:
                _motor(roda=False, knalpot=1); [_roda(x, 0, .29, .29, .1, '#d9dde4', 0) for x in (-.62, .62)]
                if i:
                    kubus((.70, .32, .028), (-.80, 0, .868), mat('rak motor', '#3a3e48', .5, logam=.4), .01); [antara((a, s * .13, b), (c, s * .13, .86), .012, mat('rak motor', '#3a3e48', .5, logam=.4)) for s in (-1, 1) for a, b, c in ((-.50, .66, -.50), (-.64, .40, -1.06), (-.60, .62, -.80))]
                    for x in (-.655, -.935):
                        with Kumpul() as b: _galon(.49)
                        induk(b.isi, (x, 0, .884))
                    [pipa([(-.795 + .287 * cos(a) * (abs(cos(a)) ** -.35 if abs(cos(a)) > .01 else 1), .150 * sin(a) * (abs(sin(a)) ** -.35 if abs(sin(a)) > .01 else 1), z) for a in [2 * pi * j / 28 for j in range(28)]], .011, km, siklik=True) for z in (1.015, 1.165)]
            induk(h.isi, skala=U); _pengendara(_tempat((0, 0, 0)), topi='m#f4f4ef', baju='#7b4fa8', celana='#4b5470', pandang=(12, 0, 1.9))
        induk(g.isi, tuple(P(82 + 160 * i, 117)), skala=K / U)
    _terang(2.7); kamera_datar(32, 4); return dict(tembus=True)
def u8_tepi_jalan():
    """Pagar, pohon, warung, dan rumah berderet, 72 x 9 satuan; ujung kirinya menyambung dengan ujung kanannya. Tepi bawah kanstinnya (batas jalan) di y = 8,85."""
    P = _peta(72, 9); z0 = P(0, 88)[2]; r = _acak(12); kt, kp = mat('kanstin hitam', '#3a3e48', .8), mat('kanstin putih', '#f4f1e8', .8); [kubus((1.5, .5, .62), (-36.75 + 1.5 * i, 0, z0 + .30), kp if i % 2 else kt, .05) for i in range(50)]
    kubus((80, 2.4, .5), (0, 1.35, z0 + .25), mat('trotoar rata', '#dccfb4', .9), 0); kubus((80, 16, .4), (0, 10.4, z0 + .28), mat('halaman rata', '#8fc65f', .95), 0)
    # rumah dan warung
    rumah(-27, 9.0, z0 + .4, 9.4, 5, 3.7, '#fff3d2', '#c9502f'); rumah(-8.4, 9.4, z0 + .4, 8.6, 5, 3.6, '#c6eede', '#a8543a'); rumah(27.2, 9.0, z0 + .4, 9.4, 5, 3.8, '#ffdccb', '#3f7f8c')
    x = 9.6; kubus((7.4, 4.0, 4.0), (x, 8.2, z0 + 2.4), mat('dinding warung', '#ffe08a', .85), .05); kubus((7.9, 4.6, .3), (x, 8.0, z0 + 4.5), mat('atap warung', '#8a5a3a', .8), .06); kubus((5.6, .1, 1.9), (x - .5, 6.18, z0 + 2.75), mat('dalam warung', '#5b3a26', .9), 0); kubus((6.0, .9, .22), (x - .5, 5.9, z0 + 1.72), kayu('meja warung', '#d99d5c', '#a86d35', .8, 'X'), .04)
    for i in range(12): kubus((.5, 1.9, .07), (x - 3.25 + .5 * i, 5.35, z0 + 3.92), mat('tenda %d' % (i % 2), ('#d8402f', '#fdfaf2')[i % 2], .8), .01, (.42, 0, 0))
    W = ('#e4472f', '#f3b52c', '#2f9a5b', '#3f7fd6', '#f7f3e6', '#d26a2e')
    for i in range(9): silinder(.19, .52 + .12 * (i % 3), (x - 2.9 + .58 * i, 5.85, z0 + 1.83), mat('stoples warung ' + W[i % 6], W[i % 6], .4, lapis=.5), .05, seg=24)
    for i in range(6): kubus((.52, .3, .62), (x - 2.3 + .74 * i, 6.35, z0 + 3.0 + .02), mat('dagangan ' + W[(i + 2) % 6], W[(i + 2) % 6], .6), .06)
    kubus((5.4, .5, .08), (x - .5, 6.4, z0 + 2.66), kayu('rak warung', '#c98d52', '#965f33', .8, 'X'), .02); kubus((3.0, .7, .16), (x - .9, 3.7, z0 + 1.05), kayu('bangku', '#c98d52', '#965f33', .8, 'X'), .04); [kubus((.16, .6, .62), (x - .9 + e, 3.7, z0 + .72), kayu('bangku', '#c98d52', '#965f33', .8, 'X'), .03) for e in (-1.2, 1.2)]
    # pagar: tiap petak 18 satuan punya gaya sendiri, pilarnya sama di setiap batas
    pl, tp, t1, pt, bs = mat('pilar rata', '#f4e6c6', .85), mat('topi pilar rata', '#c9502f', .7), mat('tembok rata', '#e9d3a4', .85), mat('pagar putih', '#fbfaf5', .6), mat('pagar hijau', '#2f8f6b', .45, lapis=.4); y = 3.1
    for x in (-36, -18, 0, 18, 36): kubus((.72, .72, 2.5), (x, y, z0 + 1.6), pl, .05); kubus((.96, .96, .2), (x, y, z0 + 2.92), tp, .05)
    kubus((17.3, .4, 1.0), (-27, y, z0 + .9), t1, .04); kubus((17.3, .1, .12), (-27, y, z0 + 2.35), bs, .02); [antara((-35.3 + .46 * i, y, z0 + 1.3), (-35.3 + .46 * i, y, z0 + 2.5), .045, bs, seg=8) for i in range(37)]
    for z in (1.05, 1.95): kubus((17.3, .12, .16), (-9, y, z0 + z), pt, .02)
    for i in range(29): x = -17.4 + .6 * i; kubus((.34, .1, 1.7), (x, y - .1, z0 + 1.35), pt, .03); jala('ujung pagar', [(x - .17, y - .15, z0 + 2.19), (x + .17, y - .15, z0 + 2.19), (x, y - .15, z0 + 2.45), (x - .17, y - .05, z0 + 2.19), (x + .17, y - .05, z0 + 2.19), (x, y - .05, z0 + 2.45)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], pt, halus=False)
    h = mat('pagar perdu', '#5fa84a', .9, benjol=1, frek=4, jarak=.12, ragam=.6, gelap='#3f8436'); [bola(.95, (19.4 + 1.37 * i, y + .15, z0 + 1.15), h, (1.05, .7, .95), 24, goyang=.12) for i in range(12)]
    for x, y_, s, w in ((-32.0, 5.3, 2.35, '#5f9a4a'), (-18.6, 5.2, 2.15, '#6aa845'), (-1.2, 5.0, 2.45, '#5f9a4a'), (17.0, 5.4, 2.3, '#4f9348'), (33.0, 5.2, 1.95, '#6aa845')): pohon(x, y_, z0 + .4, s, w)
    _pisang(-13.4, 5.2, z0 + .4, 2.0, 9); [_kol8(x, 3.9, z0 + .45) for x in (-24.5, -22.6)]; [bola(.42, (x, 3.75, z0 + .82), mat('bunga pagar ' + w, w, .7, benjol=.6, frek=6), (1.2, .8, .8), 20, goyang=.2) for x, w in ((-30.4, '#e8447a'), (-28.9, '#f3b52c'), (-26.6, '#e8447a'))]
    _terang(2.5); kamera_datar(72, 4); return dict(tembus=True)
def _kol8(x, y, z, s=.8):
    """Perdu kecil dari lembaran daun."""
    m = mat('perdu kecil', '#4fa53f', .6, ragam=.4, gelap='#2f7a2c', frek=2); [bola(.5 * s, (x + a * s, y + b * s, z + c * s), m, (1, .8, .8), 20, goyang=.25) for a, b, c in ((-.4, 0, .3), (.4, .1, .3), (0, -.1, .62))]
def u8_kincir_tempat():
    """Tempat kincir air, 36 x 27,6 satuan: tebing di kiri, dua tiang talang, dudukan kincir, kolam, generator di bawah atap, dan papan lampu kosong.
    Sumbu kincir (20; 20); muka air kolam y = 24,3; tanahnya habis di y = 25 (di bawahnya kosong). Bagian dalam papan lampu x = 26 sampai 35,4, y = 2 sampai 19. Tiang talang di x = 12,8 dan 15,2, dari y = 4,4 sampai 24,3."""
    P = _peta(36, 27.6); r = _acak(21); X = lambda x: x / 10 - 18
    # tebing berlapis
    tb = lapisan('tebing kincir', [(0, '#7a5a42'), (.22, '#9a7654'), (.40, '#8b8078'), (.58, '#a79a8c'), (.74, '#9a7a58'), (1, '#b08a60')], P(0, 246)[2], P(0, 46)[2], .55, .30); zb, zt = P(0, 243)[2], P(0, 47)[2]
    def f(i, j):
        z = zb + (zt - zb) * j; xr = X(121) + 1.3 * (1 - j) ** 2 + .55 * _derau(j * 9, 2, .9) + .35 * _derau(j * 9, 5, 2.3); t = 1.4; L = xr - X(-12) - t; s = i * (L + t * pi / 2 + 3)
        if s < L: x, y = X(-12) + s, -1.6
        elif s < L + t * pi / 2: a = (s - L) / t; x, y = xr - t + t * sin(a), -1.6 + t * (1 - cos(a))
        else: x, y = xr, -1.6 + t + s - L - t * pi / 2
        b = .42 * _derau(x + 3, z, .55) + .22 * _derau(x, z, 1.5, 3); u = z * 1.15 + .5 * _derau(x, 1, .3, 4); y2 = y - b + .26 * abs((u % 1) - .5); return x + .25 * _derau(y, z, 1.1, 8) * min(1, max(0, (s - L) / t)), y2, z
    lembar(f, 150, 170, tb, sudut=0); rp = mat('rumput tebing', '#79bb4c', .95, benjol=.8, frek=5, jarak=.1, ragam=.4, gelap='#4f8f34')
    lembar(lambda i, j: (X(-12) + (X(125) - X(-12)) * i, -2.0 + 6.2 * j, zt - .1 + .42 * (1 - (2 * j - 1) ** 6) + .22 * _derau(i * 9, j * 4, 1) - .5 * max(0, i - .93) / .07 * .5), 60, 24, rp, tebal=.5); rumput(X(1), X(118), -1.7, 1.6, 900, mat('helai tebing', '#6fb544', .8, ragam=.4, gelap='#4a8a2f'), (.3, .75), zt + .25, .05)
    pohon(X(22), 1.6, zt + .1, 1.18, '#5f9a4a'); _kol8(X(62), .2, zt + .25, 1.0); _kol8(X(92), .4, zt + .25, .8)
    # sungai kecil di atas tebing, tiang talang
    k = kayu('tiang talang', '#c98d52', '#8c5a30', .9, 'Z', .6, .1); kx = kayu('palang talang', '#c98d52', '#8c5a30', .9, 'X', .6, .1); pk = mat('pasak', '#5b3a22', .8)
    for x in (128, 152): a, b = P(x, 243, .75), P(x, 44, .75); antara(tuple(a), tuple(b), .30, k, .27); [cakram(X(x), .47, P(0, 200 - 18 * i, .5)[2] - .30, .085, .06, pk, .01) for i in range(2, 9)]
    for y1, y2 in ((232, 196), (150, 114)): antara(tuple(P(128, y1, .8)), tuple(P(152, y2, .8)), .11, kx)
    # tanah, kolam
    zg = P(0, 243)[2]; kubus((X(362) - X(-4), 6.4, .62), ((X(362) + X(-4)) / 2, 1.0, zg - .36), lapisan('tanah kincir', [(0, '#6b4630'), (.5, '#8a5e3c'), (1, '#9a6b42')], zg - .8, zg, .2, .8), .08); kubus((X(362) - X(108), 6.3, .22), ((X(362) + X(108)) / 2, 1.05, zg - .10), rp, .1)
    air = mat('air kolam kincir', '#3fb0dc', .06, lapis=1, benjol=.3, frek=2.2, jarak=.06, pijar=.10); lembar(lambda i, j: (X(136) + (X(250) - X(136)) * i, -2.32 + 3.9 * j, zg + .06 + .05 * _derau(i * 9, j * 4, 1.2)), 60, 20, air); kubus((X(250) - X(136), .25, .58), ((X(250) + X(136)) / 2, -2.25, zg - .26), mat('muka air kolam', '#2f94c6', .12, lapis=1, pijar=.08), .03)
    [_batu_kali(X(x) + r.uniform(-.1, .1), y, zg + .05, q) for x, y, q in ((133, -2.0, .42), (139, .9, .36), (253, -1.9, .46), (247, 1.0, .36), (262, -2.1, .28), (126, -1.7, .30))]; rumput(X(256), X(358), -2.0, -.4, 420, mat('helai kincir', '#6fb544', .8, ragam=.4, gelap='#4a8a2f'), (.2, .45), zg, .045)
    # dudukan kincir (di belakang kincir), sabuk ke generator
    d = 1.35; c = P(200, 200, d); [antara(tuple(P(200 + s * 25, 243, d)), tuple(P(200 + s * 1.5, 199, d)), .27, k, .24) for s in (-1, 1)]; antara(tuple(P(184, 226, d)), tuple(P(216, 226, d)), .17, kx); kubus((1.25, .7, .95), (c.x, d, c.z), mat('bantalan', '#5b6472', .45, logam=.6), .12); antara((c.x, -.2, c.z + (d + .2) * .07), (c.x, d, c.z), .22, _besi('#b9c1cd', .3))
    gx, gy = 276, 226; g0 = P(gx, gy, .55); w0 = P(200, 200, .55); [cakram(q.x, .55, q.z, rr, .34, mat('puli', '#e2a63a', .4, logam=.5), .05) for q, rr in ((g0, .62), (w0, .95))]; v = Vector((g0.x - w0.x, g0.z - w0.z)); al = math.atan2(v.y, v.x); be = math.acos((.95 - .62) / v.length)
    for s in (1, -1): a = al + s * be; antara((w0.x + 1.0 * cos(a), .55, w0.z + 1.0 * sin(a)), (g0.x + .67 * cos(a), .55, g0.z + .67 * sin(a)), .075, mat('sabuk', '#2b2d35', .8))
    # generator hijau di bawah atap kecil
    gh = mat('generator', '#2f9a5b', .35, lapis=.7); b = _besi('#5b6472', .4); antara((g0.x, .5, g0.z), (g0.x, 1.2, g0.z), .16, b)
    with Kumpul() as q: silinder(1.18, 2.6, (0, 0, -1.3), gh, .16, seg=48); [silinder(1.25, .14, (0, 0, -1.0 + .4 * i), mat('sirip generator', '#257a48', .4, lapis=.5), .04, seg=48) for i in range(6)]
    induk(q.isi, (g0.x, 2.4, g0.z), (pi / 2, 0, 0)); kubus((2.9, 3.0, .5), (g0.x, 2.2, zg + .22), mat('alas beton', '#cfc8ba', .85, benjol=.3, frek=6), .06)
    for x in (254, 344): antara(tuple(P(x, 243, 3.4)), tuple(P(x, 203, 3.4)), .20, k); antara(tuple(P(x, 243, .2)), tuple(P(x, 203, .2)), .20, k)
    kubus((10.6, 5.4, .28), (X(299), 1.9, P(0, 201, 1.9)[2]), mat('atap generator', '#c9502f', .75, ragam=.5, gelap='#9a3a22', frek2=3), .06, (.10, 0, 0)); kubus((3.0, 1.6, 2.3), (X(322), 2.4, zg + 1.25), mat('panel listrik', '#e8ecf2', .4, lapis=.5), .1); jala('petir', [(X(322) + a, 1.56, zg + 1.3 + b) for a, b in ((-.10, .75), (.42, .75), (.12, .18), (.45, .18), (-.28, -.80), (-.04, -.10), (-.40, -.10))], [(0, 1, 2, 5, 6), (2, 3, 4, 5)], mat('petir', '#f2a51c', .5, pijar=.2), halus=False)
    pipa([(g0.x + 1.2, 2.4, g0.z), (g0.x + 1.9, 1.7, g0.z - .9), (X(306), 1.8, zg + .7), (X(310), 2.2, zg + 1.0)], .09, mat('kabel', '#23252c', .6))
    # papan lampu
    dp = 3.9; a, b = P(256.5, 17, dp), P(357.5, 193, dp); cx, cz = (a.x + b.x) / 2, (a.z + b.z) / 2; w, h = b.x - a.x, a.z - b.z; kubus((w, .5, h), (cx, dp + .1, cz), kayu('bingkai papan lampu', '#c98d52', '#8c5a30', .7, 'Z', .5, .2), .12); kubus((w - .7, .3, h - .7), (cx, dp - .06, cz), mat('muka papan lampu', '#2a3355', .7), .05)
    [antara((x, dp + .1, zg), (x, dp + .1, b.z + .2), .24, k) for x in (a.x + .8, b.x - .8)]; pipa([(X(334), 2.6, zg + 2.3), (X(338), 3.0, zg + 3.6), (X(338), 3.6, b.z - .1), (X(338), 3.8, b.z + .4)], .09, mat('kabel', '#23252c', .6))
    _terang(2.5); kamera_datar(36, 4); return dict(tembus=True)
def _batu_kali(x, y, z, r): return bola(r, (x, y, z), mat('batu kolam', '#a3a8ad', .85, benjol=.7, frek=5, jarak=.05, ragam=.4, gelap='#767b81'), (1.25, .95, .75), 28, goyang=.3, frek=1.7)
def _kincir8():
    """Kincir air kayu bersudu 12 sejajar bidang (x, z), jari-jari 3,6; muka depannya terbuka sehingga kantong-kantongnya terlihat. Berputar berlawanan arah jarum jam (sisi kirinya turun). Bentuknya berulang setiap 30 derajat."""
    a, b, c, l, d = kayu('pelek kincir', '#c98d52', '#94602f', 1.0, 'X', .6, .1), kayu('sudu kincir', '#a5673a', '#6d4325', 1.0, 'Y', .6, .1), kayu('jari kincir', '#d9a365', '#a26c39', 1.0, 'X', .6, .1), _besi('#8f98a6', .35), kayu('dinding kincir', '#e6bd84', '#c39257', .8, 'X', .6, .1); T = lambda r, q, y: (r * cos(q), y, r * sin(q))
    def cincin_(R1, R2, y, t, m, n=96): return jala('pelek', [T(r, 2 * pi * i / n, y + e) for i in range(n) for r, e in ((R1, -t), (R2, -t), (R2, t), (R1, t))], [(4 * i + j, 4 * i + (j + 1) % 4, 4 * ((i + 1) % n) + (j + 1) % 4, 4 * ((i + 1) % n) + j) for i in range(n) for j in range(4)], m, sudut=30)
    cincin_(2.50, 3.58, .95, .09, d); cincin_(2.52, 2.64, 0, .95, b); cincin_(2.40, 2.72, -.98, .08, a); cincin_(2.36, 2.62, .80, .08, a)
    for i in range(12):
        q = 2 * pi * i / 12 + rad(15); p0, p1, p2 = (Vector(T(r, q + rad(w), 0)) for r, w in ((2.60, 7), (3.0, 6), (3.62, -5)))
        for u, v in ((p0, p1), (p1, p2)): e = v - u; kubus((e.length + .06, 1.92, .13), tuple((u + v) / 2), b, .03, (0, -math.atan2(e.z, e.x), 0))
        for y in (-.86, .70): w = 2 * pi * i / 12; o = kubus((2.0, .16, .19), (0, 0, 0), c, .03); o.location = T(1.45, w, y); o.rotation_euler = (0, -w, 0)
    silinder(.56, 2.1, (0, 1.05, 0), kayu('naf kincir', '#a86d38', '#704522', 1.2, 'Z'), .06, (pi / 2, 0, 0)); silinder(.22, 2.5, (0, 1.25, 0), l, .04, (pi / 2, 0, 0)); cakram(0, -1.06, 0, .38, .08, l, .02)
def u8_kincir_roda():
    """Enam sikap kincir (kotak 9 x 9), lalu talang kayu di kotak 18 x 9; 72 x 9 satuan. Sumbu kincir di tengah kotaknya, jari-jari luarnya 3,6; kotak ke-i diputar 5i derajat berlawanan arah jarum jam.
    Talang: x = 54,5 sampai 71,5; mulut airnya (ujung kanan dasar talang) di (71,5; 4,5), bibir dindingnya y = 3,3."""
    for i in range(6):
        with Kumpul() as g: _kincir8()
        induk(g.isi, (-31.5 + 9 * i, 0, 0), (0, -rad(5 * i), 0))
    x0, x1 = 18.5, 35.5; a, b = kayu('papan talang', '#d39a5c', '#9a6434', .8, 'X', .55, .15), kayu('dasar talang', '#b87a42', '#7d4d28', .8, 'X', .55, .1); kubus((x1 - x0, 2.2, .20), ((x0 + x1) / 2, 0, -.10), b, .03)
    [kubus((x1 - x0 - .5, .17, 1.25), ((x0 + x1) / 2 - .25, s * 1.02, .55), a, .04) for s in (-1, 1)]; [(kubus((.26, 2.5, .22), (x, 0, 1.28), b, .04), [kubus((.26, .16, 1.75), (x, s * 1.18, .45), b, .03) for s in (-1, 1)], kubus((.26, 2.5, .20), (x, 0, -.32), b, .03)) for x in (19.4, 23.4, 27.4, 31.4, 34.2)]
    _terang(2.6); kamera_datar(72, 5); return dict(tembus=True)
def _palung8(P, F, x0, x1, w, tepi, n=150, dalam=1.05):
    """Lintasan luncur yang sisi dekatnya terbuka: garis tepinya (warna `tepi`) tepat di F(x), x dan F dalam meter (18 satuan SVG per meter, permukaan air di y = 182). Dinding jauhnya setinggi `dalam`. Mengembalikan titik-titiknya."""
    H = [P(18 + 18 * x, 182 - 18 * F(x)) for x in [x0 + (x1 - x0) * i / n for i in range(n + 1)]]; T = [(H[min(i + 1, n)] - H[max(i - 1, 0)]).normalized() for i in range(n + 1)]; A = [Vector((-t.z, 0, t.x)) for t in T]
    C = _lengkung([(-1.0, 0), (-.3, 0), (.45, .02), (.86, .22), (1.02, .62), (1.05, dalam)], 4); k = len(C) - 1; m = mat('palung ' + w, w, .34, lapis=.45, pijar=.14); e = mat('tepi palung ' + tepi, tepi, .35, lapis=.5, pijar=.22)
    lembar(lambda i, j: tuple(H[round(i * n)] + A[round(i * n)] * (C[round(j * k)][1] - .08) + Vector((0, C[round(j * k)][0], 0))), n, k, m, tebal=.14); pipa([tuple(h - a * .13 + Vector((0, -1.0, 0)) + Vector((0, 0, sin(rad(4)) * 1.0))) for h, a in zip(H, A)], .13, e, jenis='POLY'); pipa([tuple(h + a * dalam + Vector((0, 1.05, 0))) for h, a in zip(H, A)], .12, e, jenis='POLY'); return H, A
def _kolam8(P, x0, x1=364):
    """Penampang kolam: airnya mulai di x0 (satuan SVG), permukaannya di y = 182."""
    X = lambda x: x / 10 - 18; z = P(0, 182)[2]; zb = P(0, 197)[2]; a, b, u, c = mat('air kolam depan', '#3aa9dc', .10, lapis=1, pijar=.14), mat('air kolam atas', '#5cc6ee', .45, benjol=.35, frek=1.8, jarak=.06, pijar=.22), mat('ubin kolam', '#e9f6fb', .4, lapis=.5), mat('garis ubin', '#5bb7d8', .4)
    kubus((X(x1) - X(x0), 4.4, z - zb - .05), ((X(x0) + X(x1)) / 2, .6, (z + zb) / 2 - .03), a, .02); lembar(lambda i, j: (X(x0) + (X(x1) - X(x0)) * i, -1.62 + 4.4 * j, z + .035 * sin(i * (x1 - x0) * .32 + 3 * j) + .02), 160, 12, b); kubus((X(x1) - X(x0) + .3, 4.6, .30), ((X(x0) + X(x1)) / 2 - .15, .6, zb - .12), u, .04)
    kubus((.34, 4.6, z - zb + .55), (X(x0) - .17, .6, (z + zb) / 2 + .06), u, .06); [kubus((.36, 4.62, .035), (X(x0) - .17, .6, zb + .35 * i), c, 0) for i in range(1, 5)]; [kubus((.035, 4.62, .31), (X(x0) + .75 * i, .6, zb - .12), c, 0) for i in range(1, 33) if X(x0) + .75 * i < X(x1)]
def _tanah8(P, x0, x1, y=182):
    """Lantai semen di atas tanah, dari x0 sampai x1 (satuan SVG); permukaannya di ketinggian y."""
    X = lambda x: x / 10 - 18; z = P(0, y)[2]; zb = P(0, 199)[2]; kubus((X(x1) - X(x0), 4.6, z - zb - .3), ((X(x0) + X(x1)) / 2, .6, (z - .3 + zb) / 2), mat('tanah kolam', '#b98a5c', .95, benjol=.7, frek=5, jarak=.06, ragam=.4, gelap='#94683f'), .06); kubus((X(x1) - X(x0) + .1, 4.7, .34), ((X(x0) + X(x1)) / 2, .6, z - .17), mat('lantai kolam tepi', '#f0e2c4', .8, benjol=.15, frek=8), .06)
def _menara8(P, w='#e4573c', x0=3, x1=37):
    """Menara dan tangga panjat di kiri; lantainya di y = 38 dari x0 sampai x1."""
    X = lambda x: x / 10 - 18; p, q = mat('tiang menara', '#f4f6f8', .35, lapis=.6), mat('lantai menara', w, .5, lapis=.3); z = P(0, 38)[2]; zg = P(0, 182)[2]; a, b = X(x0) + .28, X(x1) - .35
    kubus((X(x1) - X(x0), 2.5, .34), ((X(x0) + X(x1)) / 2, 0, z - .17), q, .08); [antara((x, y, zg), (x, y, z + (1.55 if y > 0 else -.2)), .15, p) for x in (a, b) for y in (-1.05, 1.1)]; [antara((a, 1.1, z + h), (b, 1.1, z + h), .09, p) for h in (.75, 1.5)]; [antara((a, y, z + h), (a, 1.1, z + h), .09, p) for y, h in ((-1.05, .75), (-1.05, 1.5))]; antara((a, -1.05, z - .2), (a, -1.05, z + 1.55), .15, p)
    for i in range(3): u, v = zg + 4.6 * i + .4, zg + 4.6 * i + 4.2; [antara((a, 1.1, u), (b, 1.1, v), .08, p), antara((b, 1.1, u), (a, 1.1, v), .08, p)]
    [antara((c, -1.25, zg), (c, -1.25, z + .5), .10, q) for c in (a + .42, b - .42)]; [antara((a + .42, -1.25, zg + .62 * (i + 1)), (b - .42, -1.25, zg + .62 * (i + 1)), .075, q, seg=12) for i in range(23)]
    antara((a, 1.1, z + 1.4), (a, 1.1, z + 3.3), .07, p); lembar(lambda i, j: (a + 1.9 * i, 1.1 + .16 * sin(6 * i) * i, z + 3.2 - 1.05 * j * (1 - .82 * i) - .5 * i * .9), 16, 6, mat('bendera menara', '#2f9a7a', .8), tebal=.03)
def _tiang_luncur(P, H, A, X, w='#f4f6f8'):
    """Tiang penyangga dari tanah ke bawah palung di letak-letak x (satuan SVG)."""
    p = mat('tiang menara', w, .35, lapis=.6); zg = P(0, 182)[2]
    for x in X: i = min(range(len(H)), key=lambda i: abs(H[i].x - (x / 10 - 18))); h = H[i] - A[i] * .28; [antara((h.x, y, zg), (h.x, y, h.z), .13, p) for y in (-.55, .65)]; kubus((.32, 1.9, .16), (h.x, 0, h.z), p, .04, (0, -math.atan2(-A[i].x, A[i].z), 0)); silinder(.34, .14, (h.x, -.55, zg), p, .04)
def u8_luncur_curam():
    """Perosotan biru yang curam: 8 m turun dalam 5 m mendatar, lalu kolam; 36 x 20 satuan."""
    P = _peta(36, 20); F = lambda x: 8 if x < 1 else 4 * (1 + cos(pi * (min(x, 6) - 1) / 5)); _tanah8(P, -6, 113.4); _kolam8(P, 117); H, A = _palung8(P, F, .7, 6.0, '#2f7be0', '#bfe0ff'); _menara8(P); _tiang_luncur(P, H, A, (62, 84, 108)); _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def u8_luncur_landai():
    """Perosotan kuning yang landai: 8 m turun dalam 13 m mendatar, lalu kolam; 36 x 20 satuan."""
    P = _peta(36, 20); F = lambda x: 8 if x < 1 else 4 * (1 + cos(pi * (min(x, 14) - 1) / 13)); _tanah8(P, -6, 257.4); _kolam8(P, 261); H, A = _palung8(P, F, .7, 14.0, '#ffc21a', '#fff3b8'); _menara8(P); _tiang_luncur(P, H, A, (72, 112, 152, 192, 232)); _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def u8_luncur_mangkuk():
    """Lintasan kayu berbentuk mangkuk dengan rangka terbuka; 36 x 20 satuan."""
    P = _peta(36, 20); F = lambda x: 8 * ((x - 9) / 8) ** 2; X = lambda x: x / 10 - 18; k, kt, l = kayu('triplek', '#efbd7c', '#cf9654', .5, 'X', .45, .35), kayu('rangka mangkuk', '#d3924f', '#a96d36', .8, 'Z', .6, .1), kayu('balok mangkuk', '#d3924f', '#a96d36', .8, 'X', .6, .1); n = 160; H = [P(18 + 18 * x, 182 - 18 * F(x)) for x in [1 + 16 * i / n for i in range(n + 1)]]; T = [(H[min(i + 1, n)] - H[max(i - 1, 0)]).normalized() for i in range(n + 1)]; A = [Vector((-t.z, 0, t.x)) for t in T]; zg = P(0, 192)[2]
    lembar(lambda i, j: tuple(H[round(i * n)] - A[round(i * n)] * .10 + Vector((0, -1.3 + 3.0 * j, 0))), n, 4, k, tebal=.20); pipa([tuple(h - a * .12 + Vector((0, -1.32, sin(rad(4)) * 1.32))) for h, a in zip(H, A)], .12, mat('tepi mangkuk', '#fff3d6', .4, lapis=.5, pijar=.2), jenis='POLY')
    v = [tuple(h - a * e + Vector((0, y, sin(rad(4)) * -y))) for y in (-1.28, -1.12) for h, a in zip(H, A) for e in (.24, .80)]; m_ = n + 1; f = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)] + [(2 * m_ + 2 * i, 2 * m_ + 2 * i + 1, 2 * m_ + 2 * i + 3, 2 * m_ + 2 * i + 2) for i in range(n)] + [(2 * i + o, 2 * m_ + 2 * i + o, 2 * m_ + 2 * i + 2 + o, 2 * i + 2 + o) for i in range(n) for o in (0, 1)]; jala('rusuk mangkuk', v, f, kayu('rusuk mangkuk', '#e0a765', '#bd8347', .5, 'X', .5, .2), sudut=30)
    for i in range(17):
        x = 1 + i; h = H[round((x - 1) / 16 * n)]
        for y in (-1.0, 1.4): antara((h.x, y, zg), (h.x, y, h.z - .34), .13, kt, seg=16)
        kubus((.20, 2.8, .22), (h.x, .2, h.z - .36), l, .03)
    for z in (P(0, 146)[2], P(0, 110)[2], P(0, 74)[2]):
        for s in (-1, 1): v = ((z - P(0, 182)[2]) / 14.4 * 1.0) ** .5 * 14.4; antara((s * v, 1.4, z), (s * 14.4, 1.4, z), .09, l, seg=16)
    kubus((36.2, 3.3, .42), (0, .2, zg - .21), l, .08)
    for s in (-1, 1): kubus((3.1, 3.0, .34), (s * 16.05, .2, P(0, 38)[2] - .17), l, .06); [antara((s * x, y, zg), (s * x, y, P(0, 38)[2] - .3), .15, kt) for x in (17.3,) for y in (-1.0, 1.4)]; [antara((s * x, 1.5, P(0, 38)[2]), (s * x, 1.5, P(0, 16)[2]), .10, kt) for x in (14.8, 17.3)]; [antara((s * 14.7, 1.5, P(0, y)[2]), (s * 17.4, 1.5, P(0, y)[2]), .09, l) for y in (17, 27)]
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def u8_gedung_tangga():
    """Potongan gedung dengan tangga zigzag, 36 x 31,6 satuan; 1 m = 28 satuan SVG.

    Garis tengah pijakan lewat tepat di (60, 300), (190, 216), (60, 132), dan
    (190, 48). Dindingnya sampai x = 222 dan diteruskan ke atas melewati tepi
    gambar; di kanannya tembus supaya tulisan alat terbaca di kedua tema.
    """
    P = _peta(36, 31.6); X = lambda x: x / 10 - 18; Z = lambda y: P(0, y)[2]; dd, dh, bt, pl = mat('dinding gedung', '#ffe7a8', .9, benjol=.08, frek=10, pijar=.16), mat('dinding hijau gedung', '#86d0ac', .9, pijar=.10), mat('beton gedung', '#f3eee2', .75, benjol=.12, frek=8), mat('potongan gedung', '#a9826a', .85, benjol=.2, frek=8); rl, kc, kp = mat('pegangan tangga', '#2f9a6a', .4, lapis=.5), mat('kaca gedung', '#a9dcf5', .1, lapis=.8, pijar=.25), mat('kusen gedung', '#ffffff', .5, lapis=.3)
    def balok(x0, x1, y0, y1, m, d0=-1.5, d1=1.9, t=.04): kubus((X(x1) - X(x0), d1 - d0, Z(y0) - Z(y1)), ((X(x0) + X(x1)) / 2, (d0 + d1) / 2, (Z(y0) + Z(y1)) / 2), m, t)
    balok(14, 219, -12, 303, dd, 1.9, 2.1, 0)
    for y in (300, 216, 132): balok(14, 219, y - 21, y, dh, 1.86, 1.92, 0)
    # dinding yang terpotong, atap, tanah
    balok(8, 15, -12, 306, pl); balok(215, 222, -12, 306, pl); balok(0, 230, 300, 308, bt, -2.0, 2.6, .06); balok(0, 230, 308, 315, mat('tanah gedung', '#b07a4e', .95, benjol=.6, frek=5, ragam=.4, gelap='#8d5c36'), -2.0, 2.6, .1)
    # bordes
    balok(185.4, 215, 216, 222, bt); balok(15, 64.6, 132, 138, bt); balok(185.4, 215, 48, 54, bt)
    # tangga: 14 anak tangga, tengah pijakannya tepat di garis antarlantai
    q = 130 / 14
    for (xa, ya, s) in ((60, 300, 1), (190, 216, -1), (60, 132, 1)):
        Q = [(xa + s * q * .5, ya)]
        for n in range(1, 15): Q += [(xa + s * q * (n - .5), ya - 6 * n), (xa + s * q * (n + .5 if n < 14 else n - .4), ya - 6 * n)]
        Q += [(xa + s * q * 13.6, ya - 78), (xa + s * q * 13.6, ya - 75), (xa + s * q * 1.45, ya + (6 if ya < 300 else 0)), (xa + s * q * .5, ya + (6 if ya < 300 else 0))]; o = profil([(X(x), Z(y)) for x, y in Q], 2.6, bt, 0, 0); [kubus((q / 10 + .04, 2.7, .10), (X(xa + s * q * n), 0, Z(ya - 6 * n) - .02), mat('pijakan', '#d9774f', .7), .03) for n in range(1, 14)]
        for n in range(0, 15, 2): antara((X(xa + s * q * n), 1.25, Z(ya - 6 * n)), (X(xa + s * q * n), 1.25, Z(ya - 6 * n - 24)), .055, rl, seg=12)
        antara((X(xa), 1.25, Z(ya - 24)), (X(xa + s * 130), 1.25, Z(ya - 84 - 24)), .10, rl); [bola(.10, (X(xa + s * 130 * e), 1.25, Z(ya - 84 * e - 24)), rl, seg=16) for e in (0, 1)]
    for xa, xb, y in ((190, 214, 216), (190, 214, 48), (16, 60, 132)): antara((X(xa), 1.25, Z(y - 24)), (X(xb), 1.25, Z(y - 24)), .10, rl)
    # pintu kelas di setiap bordes dan jendela
    pt = kayu('pintu gedung', '#b06a3c', '#7d4726', 1, 'Z', .45, .3)
    for x, y in ((203, 216), (32, 132), (203, 48), (32, 300)): balok(x - 11.4, x + 11.4, y - 59, y, kp, 1.80, 1.95, .02); balok(x - 9.6, x + 9.6, y - 57, y, pt, 1.74, 1.9, .02); balok(x - 5.8, x + 5.8, y - 50, y - 33, kc, 1.70, 1.8, .01); bola(.11, (X(x + 7.2), 1.68, Z(y - 26)), mat('gagang pintu', '#e8c24a', .3, logam=.8), seg=16)
    for x, y in ((104, 240), (146, 240), (146, 156), (104, 72), (62, 72)): balok(x - 15, x + 15, y - 24, y, kp, 1.80, 1.95, .02); [balok(x + e - 6.2, x + e + 6.2, y - 22, y - 2, kc, 1.74, 1.9, .01) for e in (-6.9, 6.9)]; balok(x - 17, x + 17, y, y + 2, kp, 1.6, 1.95, .02)
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def _tangan8(W, f, n, u=3.0, jari=(20, 40, 30), ibu=((.28, .27, -.05), (.44, .33, -.09), (.58, .31, -.12)), lengan=(0, 0, 1), L=1.2, sisi=1, baju='#f8c93a', renggang=3, kulit=AKU['kulit'], manset=.42, gemuk=1.0, utuh=True):
    """Tangan berjari yang panjangnya u (pergelangan sampai ujung jari tengah), dengan lengan bawah dan ujung lengan baju. W = pergelangan, f = arah jari, n = arah punggung tangan, lengan = arah pergelangan ke siku sepanjang L u.
    jari: tekukan tiga ruas (derajat, ke arah telapak), satu untuk semua atau empat (telunjuk sampai kelingking). ibu: tiga titik ibu jari (maju, menyamping, ke punggung) dalam u. sisi: -1 membalik letak ibu jarinya."""
    W, f, n = Vector(W), Vector(f).normalized(), Vector(n); n = (n - f * n.dot(f)).normalized(); q = f.cross(n) * sisi; T = lambda a, b, c: W + (f * a + q * b + n * c) * u; k = mat('kulit tangan', kulit, .55, sss=.12) if isinstance(kulit, str) else kulit; J = [jari] * 4 if not hasattr(jari[0], '__len__') else jari; g = gemuk
    with Kumpul() as K:
        for b, a0, a1, r0, r1 in ((.130, .07, .47, .078, .070), (.045, .03, .49, .092, .074), (-.045, .03, .47, .090, .070), (-.128, .06, .43, .076, .062)): kapsul(T(a0, b * .72, 0), T(a1, b * 1.15, 0), r0 * u, k, r1 * u)
        for i, (a, b, l, r) in enumerate(((.49, .168, .40, .058), (.51, .056, .45, .060), (.49, -.056, .41, .057), (.45, -.164, .32, .050))):
            p, A, s = T(a, b, 0), 0, rad((1.5 - i) * renggang)
            for t, (w, h) in enumerate(zip(J[i], (.46, .30, .24))): A += rad(w); e = p + ((f * cos(s) + q * sin(s)) * cos(A) - n * sin(A)) * l * h * u; kapsul(p, e, r * g * u * (1 - .07 * t), k, r * g * u * (1 - .07 * (t + 1))); p = e
        P = [T(.08, .11, -.01)] + [T(*v) for v in ibu]; [kapsul(a, b, r0 * u, k, r1 * u) for a, b, r0, r1 in zip(P, P[1:], (.085, .068, .062), (.068, .062, .054))]
        d = Vector(lengan).normalized(); e = W + d * L * u; kapsul(T(.08, 0, 0), W + d * .10 * u, .112 * u, k, .118 * u); kapsul(W + d * .10 * u, W + d * .62 * u, .118 * u, k, .165 * u); kapsul(W + d * .62 * u, e, .165 * u, k, .170 * u)
    if not utuh: return K.isi   # belum dilebur, untuk disambung ke lengan
    lebur(K.isi, k, .017 * u, 4, 'tangan')
    if manset: b = mat('lengan baju ' + baju, baju, .8, benjol=.15, frek=16); B1 = [(.0, .196), (.015, .212), (.05, .216), (.08, .212), (.09, .200), (manset - .04, .214), (manset + .10, .218), (manset + .17, .190), (manset + .19, .0)]; o = bubut([(0, 0)] + [(r * u, z * u) for z, r in B1], b, tuple(e - d * manset * u), seg=40); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
def _batu_tumpu(h=3.2, w=5.2):
    """Batu ganjalan berpuncak tumpul; puncaknya di z = 0 dan alasnya di z = -h."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1)
    for v in bm.verts:
        c = v.co; z = (c.z + 1) / 2; q = (1 - z ** 1.5) * .84 + .16; r = Vector((c.x, c.y)).length; a = min(1, r * (1.5 if z > .5 else 2.6)); k = q * a / max(r, .01); x, y = c.x * k, c.y * k; b = 1 + .10 * noise.noise(Vector((x * 1.7, y * 1.7, z * 2.3 + 4))) * (1 - z)
        v.co = Vector((x * w / 2 * b, y * 1.9 * b, -h + h * (z if z > .06 else .0)))
    return dari_bm('batu tumpu', bm, mat('batu tumpu', '#8f979f', .85, benjol=.8, frek=3, jarak=.06, ragam=.5, gelap='#666d75', frek2=1.2), (0, 0, 0), (0, 0, 0), True, 0)
def _pelek_katrol(r, rg, t, w='#d8492f'):
    """Roda katrol berjari-jari luar r dan dasar alur rg, sumbunya di titik nol."""
    b, l = mat('katrol ' + w, w, .35, lapis=.6), _besi('#b9c1cd', .3); _katrol(r, rg, t, b, l)
def u8_bagian():
    """Bagian-bagian alat `tuas`, `papan`, dan `katrol`; lembar 60 x 15 satuan (600 x 150 satuan SVG). Letak dalam satuan SVG, dari kiri atas lembar:
    batang kayu x 5-315, sumbunya y = 10, tebal 12. Papan landai x 330-590, muka atasnya y = 7, tebal 6. Tanah x 0-360, mukanya y = 24, dasarnya y = 38. Balok beban x 368-452, y 26-34. Cincin pengikat: pusatnya (480; 32), dudukannya y = 24.
    Batu tumpu: puncak (35; 48), alas y = 80. Engsel: pasaknya (105; 54), alas y = 92. Tangan menekan: muka atas batang di (175; 136). Tangan menarik: sumbu batang di (245; 132).
    Roda katrol: pusat (300; 60), alur 12, tepi 13,6. Penggantung katrol tetap: poros (340; 76), dudukan y = 55. Penggantung katrol bergerak: poros (380; 58), lubang bawahnya (380; 80). Kait: lubang atas (415; 48), dasar bagian dalam kaitnya (415; 65). Panggung: lantai y = 50, x 450-530, tiangnya sampai y = 150."""
    P = _peta(60, 15); X = lambda x: x / 10 - 30; ks = 1 / 10
    # batang, papan, balok beban, tanah; tidak menjatuhkan bayangan ke gambar di bawahnya
    with Kumpul() as g:
        k = kayu('batang tuas', '#d39a5c', '#93602f', .7, 'Z', .55, .15); a, b = P(5, 10), P(315, 10); o = silinder(.60, 31.0, tuple(a), k, .10, (0, pi / 2, 0), 48); o.scale = (1, 1.15, 1); [cakram_x(a.x + e, a.z, .605, .10, mat('gelang batang', '#5f6774', .4, logam=.8)) for e in (.55, 30.45)]
        c = P(460, 10); kubus((26.0, 2.6, .60), tuple(c), kayu('papan landai', '#e2b173', '#b67f44', .6, 'X', .55, .15), .05); [bola(.07, (c.x + q * 12.6, -1.31, c.z + .0), mat('paku papan', '#5b626e', .4, logam=.8), seg=12) for q in (-1, 1)]
        c = P(410, 30); kubus((8.4, 1.0, .8), tuple(c), mat('balok beban', '#3f4652', .4, logam=.5, lapis=.3), .10); [cakram(c.x + q * 3.9, -.5, c.z, .16, .1, _besi('#c9d1db', .3), .03) for q in (-1, 1)]
        # tanah berumput
        zt = P(0, 24)[2]; zb = P(0, 38)[2]; kubus((36.2, 3.0, zt - zb - .12), (X(179), 0, (zt + zb) / 2 - .06), lapisan('tanah bagian', [(0, '#7a5136'), (.5, '#9a6b42'), (1, '#ad7d4f')], zb, zt, .15, .9), .04); kubus((36.2, 3.05, .30), (X(179), 0, zt - .15), mat('rumput bagian', '#7dbb4e', .95, benjol=.8, frek=6, jarak=.08, ragam=.4, gelap='#55953a'), .08); rumput(X(-1), X(359.5), -1.5, -.6, 700, mat('helai bagian', '#74b848', .8, ragam=.4, gelap='#4c8c33'), (.12, .30), zt - .06, .045)
    tanpa_bayang(*g.isi)
    for o in g.isi: o.visible_diffuse = o.visible_glossy = False   # warnanya tidak memantul ke gambar lain
    # cincin pengikat tali
    l = _besi('#aab3c0', .3); c = P(480, 32); cincin(c.x, 0, c.z, .34, .11, l); antara((c.x, 0, c.z + .34), (c.x, 0, P(0, 24)[2]), .13, l); cakram_z(c.x, 0, P(0, 24)[2], .42, .14, l)
    # penumpu, engsel
    _batu_tumpu(3.2, 5.0).location = tuple(P(35, 48)); c = P(105, 54); bj, bt = mat('engsel', '#4b5361', .4, logam=.5, lapis=.3), _besi('#d5dbe4', .25); z0 = P(0, 92)[2]
    kubus((4.6, 2.2, .45), (c.x, 0, z0 + .22), bj, .10); [cakram_z(c.x + q * 1.8, -.7, z0 + .50, .22, .14, bt) for q in (-1, 1)]
    for s in (-1, 1): profil([(c.x - 1.7, z0 + .40), (c.x + 1.7, z0 + .40), (c.x + 1.02, c.z + .1), (c.x + .80, c.z + .72), (c.x + .3, c.z + 1.02), (c.x - .3, c.z + 1.02), (c.x - .80, c.z + .72), (c.x - 1.02, c.z + .1)], .30, bj, s * .95, .06)
    cakram(c.x, -1.05, c.z, .46, .22, bt, .06); cakram(c.x, -1.2, c.z, .20, .16, mat('pasak engsel', '#e2a63a', .35, logam=.7), .04)
    # tangan
    c = P(175, 136); _tangan8((c.x + .25, .95, c.z + .46), (-.10, -1, -.02), (0, .02, 1), 3.5, ((14, 72, 16), (14, 74, 16), (16, 74, 16), (20, 72, 16)), ((.20, .28, -.03), (.33, .38, -.06), (.47, .40, -.12)), (.10, .12, 1), 1.90)
    c = P(245, 132); _tangan8((c.x, -.95, c.z + 1.55), (0, .02, -1), (0, -1, 0), 3.5, ((6, 92, 62), (6, 92, 62), (6, 92, 62), (6, 88, 62)), ((.20, .28, -.06), (.33, .36, -.18), (.42, .35, -.34)), (.05, .10, 1), 1.62)
    # katrol
    c = P(300, 60); induk([o for o in _isi(lambda: _pelek_katrol(1.36, 1.02, .62))], tuple(c)); bg = mat('besi penggantung', '#4b5361', .4, logam=.5, lapis=.3)
    c = P(340, 76); zt = P(0, 55)[2]; [kapsul((c.x, s * .52, c.z), (c.x, s * .52, zt - .55), .20, bg) for s in (-1, 1)]; kubus((.62, 1.45, .42), (c.x, 0, zt - .50), bg, .08); kubus((2.0, 1.5, .26), (c.x, 0, zt - .13), bg, .06); [cakram_z(c.x + q * .72, -.45, zt - .30, .14, .12, bt) for q in (-1, 1)]; cakram(c.x, -.70, c.z, .30, .22, bt, .05)
    c = P(380, 58); e = P(380, 80); [kapsul((c.x, s * .52, c.z), (c.x, s * .52, e.z + .75), .20, bg) for s in (-1, 1)]; kubus((.62, 1.45, .42), (c.x, 0, e.z + .72), bg, .08); cincin(c.x, 0, e.z, .40, .14, bt); cakram(c.x, -.70, c.z, .30, .22, bt, .05)
    c = P(415, 48); d = P(415, 68); cincin(c.x, 0, c.z, .30, .11, bt); kt = mat('kait', '#e2a63a', .35, logam=.3, lapis=.6); antara((c.x, 0, c.z - .34), (c.x, 0, c.z - .74), .18, kt); R = .46; m = (c.x, 0, d.z + R)
    pipa([(c.x, 0, c.z - .66), (c.x + .04, 0, m[2] + .54)] + [(m[0] + R * cos(rad(w)), 0, m[2] + R * sin(rad(w))) for w in (40, 0, -45, -90, -135, -180)] + [(m[0] - R * 1.02, 0, m[2] + .24)], .145, kt, ujung=lambda t: 1.1 - .55 * max(0, t - .55) / .45)
    # panggung
    k1, k2 = kayu('tiang panggung', '#b9793f', '#7c4c26', .8, 'Z', .55, .1), kayu('papan panggung', '#dfae70', '#b07a41', .7, 'X', .55, .15); zt = P(0, 50)[2]
    for y in (-1.2, 1.5): kubus((8.0, .9, .55), (X(490), y, zt - .275), k2, .06)
    kubus((8.0, 3.4, .5), (X(490), .15, zt - .26), k2, .06)
    for x in (456, 490, 524): kubus((.75, .7, 11), (X(x), -1.0, zt - .5 - 5.5), k1, .06); kubus((.75, .7, 11), (X(x), 1.4, zt - .5 - 5.5), k1, .06)
    kubus((7.6, .22, .7), (X(490), -1.3, zt - 1.05), kayu('palang panggung', '#c98d52', '#8c5a30', .8, 'X', .55, .1), .05)
    _terang(2.6); kamera_datar(60, 4); return dict(tembus=True)
def _isi(fn):
    with Kumpul() as g: fn()
    return g.isi
def cakram_x(x, z, r, t, m, y=0): return silinder(r, t, (x - t / 2, y, z), m, .03, (0, pi / 2, 0))
def cakram_z(x, y, z, r, t, m): return silinder(r, t, (x, y, z - t / 2), m, .03, seg=32)
def _boneka_kiri(X, Z, pinggul, kaki, tangan, k=1, leher=(.03, 1.75), mata=(12, 5), **w):
    """Seperti _sikap8, tetapi menghadap kiri: titik (maju, naik) dihitung dari titik berdirinya, dikalikan k."""
    T = lambda p, y: (X - k * p[0], y * k, Z + k * p[1]); return _boneka(T(pinggul, 0), [T(p, s * .42) for s, p in zip((1, -1), kaki)], [T(p, s * .50) for s, p in zip((1, -1), tangan)], leher=leher, hadap=pi, pandang=T(mata, 0), s=TS * k, **{**AKU, 'celana': '#3f5f9e', **w})
def u8_mesin_kotak():
    """Mesin tertutup di antara penarik tali dan karung, 36 x 23 satuan; 1 m = 23 satuan SVG di semua arah. Letak dalam satuan SVG:
    tanah y = 158 (tebalnya sampai y = 166). Rak x 6-50, papannya y = 135, tepat 1 m di atas tanah; karung digantung di depannya pada tali tegak x = 28 dari roda (28; 52). Lemari mesin x 56-98, y 84-158; tali tarikannya keluar di (99; 140), jadi tangan ada di x = 104 + 23 s, y = 140.
    Baris bawah (y 170-230): empat langkah orang menarik sambil mundur ke kanan, kotak 60 x 60 mulai x = 0; genggamannya (14; 36) dan telapaknya y = 54 di dalam kotak."""
    P = _peta(36, 23); X = lambda x: x / 10 - 18; kz, kx = kayu('tiang rak', '#c98d52', '#8c5a30', .9, 'Z', .55, .1), kayu('papan rak', '#e0ad6c', '#b07a41', .8, 'X', .55, .15); zg = P(0, 158)[2]
    with Kumpul() as g:
        kubus((36.4, 4.6, .9), (0, .7, zg - .45), mat('lantai mesin', '#d9d2c4', .85, benjol=.25, frek=5, ragam=.25, gelap='#bdb4a3', frek2=1.2), .08); [kubus((.05, 4.64, .92), (-18 + 4.5 * i, .7, zg - .448), mat('nat lantai', '#a59c8b', .9), 0) for i in range(1, 8)]
    # rak setinggi 1 m
    for d in (1.0, 2.7): [kubus((.42, .42, P(0, 137, d)[2] - zg), (X(x), d, (P(0, 137, d)[2] + zg) / 2), kz, .05) for x in (10, 46)]
    kubus((4.4, 2.6, .34), (X(28), 1.85, P(0, 135, .56)[2] - .17), kx, .05); antara((X(10), 1.0, zg + .35), (X(46), 1.0, P(0, 139, 1.0)[2]), .13, kz)
    # lemari mesin yang terkunci
    c1, c2, c3, bs, em = mat('papan lemari', '#2f8f8a', .5, lapis=.35, benjol=.12, frek=9), mat('bingkai lemari', '#1f6a69', .45, lapis=.4), mat('celah lemari', '#123f40', .9), mat('besi lemari', '#4b5361', .4, logam=.6), mat('gembok', '#e2a63a', .3, logam=.7); z0, z1 = P(0, 156)[2], P(0, 84)[2]; h = z1 - z0; xm = X(77); y0 = -.2
    kubus((3.96, 3.0, h - .2), (xm, y0 + 1.7, (z0 + z1) / 2), c3, 0); [kubus((.60, .22, h - .5), (xm - 1.62 + .648 * i, y0 + .16, (z0 + z1) / 2), c1, .05) for i in range(6)]
    for q in (-1, 1): kubus((.36, .40, h), (xm + q * 1.92, y0 + .12, (z0 + z1) / 2), c2, .06)
    for z in (z0 + .22, (z0 + z1) / 2, z1 - .22): kubus((4.2, .42, .42), (xm, y0 + .10, z), c2, .06)
    kubus((4.5, 3.6, .24), (xm, y0 + 1.6, z1 + .10), c2, .06); [kubus((.8, 3.2, .26), (xm + q * 1.55, y0 + 1.6, zg + .13), kz, .05) for q in (-1, 1)]
    [bola(.075, (xm + q * 1.92, y0 - .09, z), mat('paku lemari', '#cfd6e0', .3, logam=.8), seg=12) for q in (-1, 1) for z in (z0 + .22, (z0 + z1) / 2, z1 - .22)]
    zl = (z0 + z1) / 2 + .02; kubus((1.05, .10, .34), (xm - .1, y0 - .16, zl + .05), bs, .04); pipa([(xm - .17, y0 - .30, zl - .10), (xm - .17, y0 - .30, zl + .22), (xm, y0 - .30, zl + .36), (xm + .17, y0 - .30, zl + .22), (xm + .17, y0 - .30, zl - .10)], .055, _besi('#d5dbe4', .25)); kubus((.60, .26, .54), (xm, y0 - .32, zl - .30), em, .07); silinder(.07, .05, (xm, y0 - .43, zl - .28), c3, .01, (pi / 2, 0, 0))
    # lubang tali di dinding kanan
    e = P(98, 140); antara((e.x - .1, 0, e.z), (e.x + .16, 0, e.z), .34, bs); antara((e.x + .1, 0, e.z), (e.x + .19, 0, e.z), .22, c3)
    # tiang, balok, dua roda, dan talinya
    yb = .9; zb = P(0, 37.5, yb)[2]; [kubus((.44, .44, zb - z1), (X(x), yb, (zb + z1) / 2), kz, .05) for x in (60.5, 93.5)]; kubus((8.8, .62, .66), (X(57), yb, zb), kx, .06); antara((X(60.5), yb, P(0, 68, yb)[2]), (X(41), yb, zb), .15, kz)
    tl = mat('tali mesin', '#efdcae', .85, benjol=.8, frek=20, jarak=.03); R = .70; A, B = P(35, 52), P(70, 52)
    for q in (A, B): induk(_isi(lambda: _pelek_katrol(.86, .62, .40)), tuple(q)); [kapsul((q.x, s * .36, q.z), (q.x, .36 if s > 0 else -.36, zb - .1), .12, bs) for s in (-1, 1)]; kubus((.42, 1.3, .16), (q.x, .30, zb - .36), bs, .04); cakram(q.x, -.48, q.z, .19, .12, _besi('#d5dbe4', .25), .03)
    pipa([(A.x - R, 0, A.z)] + [(A.x + R * cos(rad(w)), 0, A.z + R * sin(rad(w))) for w in range(165, 89, -15)] + [(B.x + R * cos(rad(w)), 0, B.z + R * sin(rad(w))) for w in range(90, -1, -15)] + [(B.x + R, 0, z1 + .1)], .115, tl, jenis='POLY'); c = P(77, 84); bubut([(.16, 0), (.36, 0), (.36, .10), (.16, .10), (.16, 0)], bs, (c.x, 0, z1 + .20), seg=32)
    # orang yang menarik sambil mundur
    k = 34.5 / 90; Zk = P(0, 224)[2]; tg = ((2.60, 4.74), (2.05, 4.66)); sk = dict(siku=((-.3, -.9, -.6), (-.3, .9, -.6)))
    for i, (pg, kk, jj) in enumerate((((-1.30, 3.42), ((1.05, 0), (-1.35, .10)), (-.25, .45)), ((-1.30, 3.62), ((.10, .55), (-1.05, 0)), (.35, 0)), ((-1.30, 3.42), ((-1.35, .10), (1.05, 0)), (.45, -.25)), ((-1.30, 3.62), ((-1.05, 0), (.10, .55)), (0, .35)))):
        _boneka_kiri(X(60 * i + 14) + k * 2.33, Zk, pg, kk, tg, k, leher=(-.60, 1.64), jinjit=jj, **sk)
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def u8_katrol_tempat():
    """Dua kotak 26 x 27 satuan untuk alat `katrol`, dipasang tepat bertumpuk; 1 m = 50 satuan SVG. Letak dalam satuan SVG di dalam kotak:
    kotak 0: balok x 4-252, y 13-27; tiang x 8-18 dan 236-246; lantai y = 262 (tebalnya sampai y = 270). Kotak 1: balkon untuk katrol bergerak; lantainya y = 100, x 88-236, pagarnya di sisi jauh sampai y = 55, kakinya di x = 98 dan 226."""
    P = _peta(52, 27); X = lambda x: x / 10 - 26; kz, kx, kp = kayu('tiang gawangan', '#c98d52', '#8c5a30', .7, 'Z', .55, .1), kayu('balok gawangan', '#d39a5c', '#93602f', .6, 'X', .55, .15), kayu('papan balkon', '#e0ad6c', '#b07a41', .8, 'X', .55, .15); bs, bt = mat('besi gawangan', '#4b5361', .4, logam=.6), mat('baut gawangan', '#cfd6e0', .3, logam=.8); zg = P(0, 262)[2]
    d = .9; za, zb = P(0, 13, d - .7)[2], P(0, 27, d - .7)[2]; kubus((24.8, 1.4, za - zb), (X(128), d, (za + zb) / 2), kx, .10)
    for x, s in ((13, 1), (241, -1)): kubus((1.0, 1.0, zb - zg), (X(x), d, (zb + zg) / 2), kz, .08); kubus((1.7, 1.7, .55), (X(x), d, zg + .27), bs, .08); antara((X(x), d, P(0, 48, d)[2]), (X(x + s * 19), d, zb + .1), .28, kz, seg=24); [cakram(X(x), d - .5, P(0, y, 0)[2], .16, .14, bt, .04) for y in (17, 23)]
    kubus((25.2, 5.4, .8), (X(126), .8, zg - .4), mat('lantai gawangan', '#d9d2c4', .85, benjol=.25, frek=5, ragam=.25, gelap='#bdb4a3', frek2=1.2), .08); [kubus((.06, 5.44, .82), (X(42 * i), .8, zg - .398), mat('nat lantai', '#a59c8b', .9), 0) for i in range(1, 6)]
    # balkon
    X2 = lambda x: X(x + 260); d0, d1 = -1.2, 2.6; zt = P(0, 100, d0)[2]
    kubus((14.8, d1 - d0, .5), (X2(162), (d0 + d1) / 2, zt - .25), kp, .06); kubus((14.4, .4, .7), (X2(162), d0 + .35, zt - .82), kayu('gelagar balkon', '#b9793f', '#7c4c26', .7, 'X', .55, .1), .05)
    for x in (98, 226):
        for y in (d0 + .5, d1 - .4): kubus((.72, .72, zt - .5 - zg), (X2(x), y, (zt - .5 + zg) / 2), kz, .06)
        kubus((1.3, 1.3, .4), (X2(x), d0 + .5, zg + .2), bs, .06)
    antara((X2(98), d0 + .5, P(0, 142, 0)[2]), (X2(124), d0 + .5, zt - .6), .24, kz, seg=24); antara((X2(226), d0 + .5, P(0, 142, 0)[2]), (X2(200), d0 + .5, zt - .6), .24, kz, seg=24)
    hj = mat('pagar balkon', '#2f9a6a', .4, lapis=.5); dr = d1 - .3; zr = P(0, 55, dr)[2]
    for y in (55, 77): z = P(0, y, dr)[2]; antara((X2(91), dr, z), (X2(233), dr, z), .15 if y == 55 else .10, hj)
    [antara((X2(x), dr, zt), (X2(x), dr, zr), .13, hj) for x in (91, 126, 162, 198, 233)]; [bola(.17, (X2(x), dr, zr), hj, seg=16) for x in (91, 233)]; [antara((X2(233), dr, P(0, y, dr)[2]), (X2(233), d0 + .3, P(0, y, dr)[2]), .13, hj) for y in (55, 77)]; antara((X2(233), d0 + .3, zt), (X2(233), d0 + .3, zr), .13, hj)
    _terang(2.6); kamera_datar(52, 4); return dict(tembus=True)
def _ulir(L, r, jarak, dalam, runcing=0, m=None, keliling=40, halus=16, sisi=1):
    """Batang berulir di sepanjang sumbu Z, dari z = 0 turun ke z = -L. r = jari-jari puncak ulir, jarak = jarak antarulir, dalam = dalam alurnya, runcing = panjang ujung yang meruncing. sisi = 1: ulir kanan (biasa)."""
    n = round(L / jarak * halus)
    def f(i, j):
        z = -L * j; a = 2 * pi * i; t = (z / jarak - sisi * i) % 1; g = abs(2 * t - 1); g = min(1, g * 1.25); k = min(1, max(0, (L + z) / runcing)) if runcing else 1; q = (r - dalam * g) * (k ** .75 if runcing else 1) + .002; return q * cos(a), q * sin(a), z
    return lembar(f, keliling, n, m, sudut=50)
def _kepala_sekrup(R, h, m, alur=None):
    """Kepala sekrup beralur; alasnya di z = 0, puncaknya di z = h."""
    return bubut([(0, 0), (R * .45, 0), (R, h * .42), (R, h * .60), (R * .82, h * .90), (R * .5, h), (0, h)], m, seg=64)
def _kapak(m_=None, L=9.0, k=1.0):
    """Kapak: mata pisaunya di titik nol menghadap ke bawah (sepanjang X), kepalanya ke atas, gagangnya sepanjang L ke arah +X dari kepala. Tebal kepalanya ke arah Y, jadi dari sisi Y tampak pipinya dan dari sisi X tampak bajinya."""
    b, t, h = _besi('#c5ccd7', .28), mat('cat kapak', '#d8402f', .4, lapis=.6), kayu('gagang kapak', '#e0ad6c', '#a86f3a', .8, 'X', .5, .2)
    # penampang baji: (tinggi, setengah tebal, setengah lebar)
    H = [(0, .02, 1.75), (.35, .12, 1.72), (.8, .24, 1.55), (1.5, .40, 1.25), (2.3, .55, 1.05), (3.0, .62, 1.0), (3.9, .60, 1.0)]; v, f = [], []
    for z, d, w in H: z2 = lambda e: z + (.22 * (e / 1.75) ** 2 if z < .5 else 0); v += [(-w, -d, z2(w)), (0, -d, z), (w, -d, z2(w)), (w, d, z2(w)), (0, d, z), (-w, d, z2(w))]
    for i in range(len(H) - 1): f += [(6 * i + j, 6 * i + (j + 1) % 6, 6 * i + 6 + (j + 1) % 6, 6 * i + 6 + j) for j in range(6)]
    f += [tuple(range(6))[::-1], tuple(range(6 * len(H) - 6, 6 * len(H)))]
    with Kumpul() as g:
        o = jala('kepala kapak', v, f, b, sudut=30); o.data.materials.append(t)
        for p in o.data.polygons: p.material_index = 1 if p.center.z > 1.4 else 0
        q = o.modifiers.new('b', 'BEVEL'); q.width = .035; q.segments = 2; q.limit_method = 'ANGLE'
        P = [(-.9 + (L + .9) * i / 16, 0, 3.05 + .22 * sin(pi * 1.6 * i / 16) - (.30 * max(0, i - 13) / 3)) for i in range(17)]; o = pipa(P, .40, h, jenis='POLY', ujung=lambda u: (1.0 if u < .85 else 1.0 + 1.6 * (u - .85))); o.scale = (1, .72, 1)
    return induk(g.isi, (0, 0, 0), (0, 0, 0), k)
def u8_enam_pesawat():
    """Enam pesawat sederhana dalam kisi 3 x 2, kotak 12 x 13 satuan (36 x 26). Pusat kotak x = 60, 180, 300 (satuan SVG); alas benda y = 104 dan 234, jadi namanya ditulis di y = 122 dan 252."""
    m_ = 8; P = _peta(36, 26, m_); X = lambda x: x / 10 - 18; z1, z2 = P(0, 104)[2], P(0, 234)[2]; tn = mat('alas pesawat', '#d9d2c4', .9, benjol=.2, frek=5); R = lambda *a: tuple(rad(v) for v in a)
    [kubus((10.6, 4.6, .34), (X(x), .5, z - .17), tn, .12) for x in (60, 180, 300) for z in (z1, z2)]
    # 1 linggis mengungkit peti di atas ganjalan
    L = 4.7; a = rad(11); x0 = X(13); c = Vector((x0 + L / 2 * cos(a) - L / 2 * sin(a) * 0, .6, z1)); pt = _isi(lambda: _peti8(L)); e = induk(pt, (L / 2, 0, 0)); induk([e], (x0, .6, z1), (0, -a, 0))
    lg, pg = mat('linggis', '#2f6fb8', .35, lapis=.6, logam=.2), mat('pegangan linggis', '#23262e', .7); r = .20; xf = x0 + 5.75; zf = z1 + .86; K = Vector((x0 + L * cos(a), 0, z1 + L * sin(a) - r * 1.06)); d = (Vector((xf, 0, zf + r)) - K).normalized(); up = Vector((-d.z, 0, d.x))
    kubus((1.9, 2.0, .64), (xf, 0, z1 + .32), kayu('ganjalan', '#b9793f', '#7c4c26', 1.0, 'X', .55, .1), .08); antara((xf, -.95, zf - .24), (xf, .95, zf - .24), .24, kayu('ganjalan', '#b9793f', '#7c4c26', 1.0, 'Y', .55, .1))
    T = [K - d * 1.15, K - d * .5, K, K + d * 3.0, K + d * 5.75]; pipa([tuple(v) for v in T], r, lg, jenis='POLY', ujung=lambda u: .45 if u < .05 else 1); bola(.235, tuple(T[-1]), pg); antara(tuple(K + d * 4.4), tuple(K + d * 5.72), .27, pg, tumpul=.05)
    # 2 papan miring dengan peti
    kb, kp = kayu('panggung kecil', '#b9793f', '#7c4c26', .9, 'X', .55, .1), kayu('papan kecil', '#e6b776', '#b98546', .7, 'X', .55, .15); xk, zt = X(203), z1 + 3.7
    for i in range(4): kubus((2.9, 3.4, .88), (X(217.5), .5, z1 + .46 + .925 * i), kb, .06)
    p, q = Vector((X(133), .5, z1 + .12)), Vector((xk + .15, .5, zt + .10)); d = (q - p).normalized(); w = math.atan2(d.z, d.x); up = Vector((-d.z, 0, d.x)); kubus(((q - p).length + .2, 2.5, .26), tuple((p + q) / 2), kp, .05, (0, -w, 0)); s = p + d * 4.0 + up * .13; e = induk(_isi(lambda: _peti8(2.7)), tuple(s), (0, -w, 0))
    # 3 kapak menancap di balok kayu yang mulai retak
    kl, kt = mat('kulit kayu', '#8a5a36', .95, benjol=1, frek=6, jarak=.14, ragam=.5, gelap='#5b3820'), kayu('teras kayu', '#e8bd82', '#c8955a', .8, 'X', .7, 0); cx = X(297); rb = 2.55; hb = 4.0
    bubut([(0, 0), (rb * 1.05, 0), (rb, .3), (rb * .97, hb * .6), (rb, hb - .12), (rb - .12, hb), (0, hb)], kl, (cx, .5, z1), seg=72); silinder(rb - .10, .06, (cx, .5, z1 + hb - .02), kt, .02); [cincin_datar_(cx, .5, z1 + hb + .045, v, .03, mat('lingkar tahun', '#b9824a', .8)) for v in (.6, 1.1, 1.6, 2.05)]
    jala('retak', [(cx - .55, .5 - rb * 1.0 - .02, z1 + hb + .06), (cx - .15, .5 - rb * 1.0 - .04, z1 + hb + .06), (cx - .30, .5 - rb - .05, z1 + hb - 1.0), (cx - .42, .5 - rb - .05, z1 + hb - 2.1)], [(0, 3, 2, 1)], mat('dalam retak', '#3f2716', .95), halus=False)
    o = _kapak(L=7.0, k=.98); o.location = (cx - .35, .35, z1 + hb - .85); o.rotation_euler = R(0, -16, -24)
    # 4 sekrup besar di balok yang dibelah
    cx = X(60); bl = _besi('#c9d1dc', .26); zb = z2 + 3.6; kubus((7.4, 2.4, 3.6), (cx, 1.2 + .5, z2 + 1.8), kayu('balok belah', '#d9a261', '#b67a40', .6, 'X', .7, .05), .05); kubus((7.42, .10, 3.58), (cx, .47, z2 + 1.8), kayu('muka belah', '#f0cb94', '#d6a263', .7, 'X', .75, 0), .02)
    with Kumpul() as g: _ulir(6.6, .80, .74, .30, 1.7, bl); lubangi(_kepala_sekrup(1.45, .95, bl), [kubus((3.2, .36, .8), (0, 0, .95), None, 0)], mat('alur sekrup', '#3a404b', .5))
    induk(g.isi, (cx, .42, z2 + 7.35), (0, 0, .5))
    # 5 katrol dengan ember
    cx = X(183); kz, kx = kayu('tiang katrol', '#c98d52', '#8c5a30', .8, 'Z', .55, .1), kayu('palang katrol', '#d39a5c', '#93602f', .7, 'X', .55, .15); zp = z2 + 9.1; kubus((9.0, .9, .85), (cx - .3, .9, zp), kx, .08); [kubus((.72, .72, 8.8), (cx - .3 + e, .9, z2 + 4.4), kz, .07) for e in (-3.9, 3.9)]
    r = 1.12; C = Vector((cx - .15, 0, zp - 2.15)); bs = mat('besi katrol kecil', '#4b5361', .4, logam=.6); induk(_isi(lambda: _pelek_katrol(1.42, 1.0, .66)), tuple(C)); [kapsul((C.x, s * .52, C.z), (C.x, s * .52 + (.3 if s < 0 else 0), zp - .3), .16, bs) for s in (-1, 1)]; kubus((.7, 1.6, .25), (C.x, .15, zp - .48), bs, .06); cakram(C.x, -.66, C.z, .27, .2, _besi('#d5dbe4', .25), .04); tl = mat('tali kecil', '#efdcae', .85, benjol=.8, frek=16, jarak=.04)
    ze = z2 + 3.75; pipa([(C.x - r, 0, ze)] + [(C.x + r * cos(rad(w)), 0, C.z + r * sin(rad(w))) for w in range(180, 24, -13)] + [(C.x + 2.35, 0, z2 + 1.9)], .15, tl, jenis='POLY'); bola(.26, (C.x + 2.36, 0, z2 + 1.85), tl); e = induk(_isi(lambda: _ember8(3.3)), (C.x - r, 0, ze - 3.28), (0, 0, .5))
    # 6 kerekan berengkol
    cx = X(296); v = -28; g = Kumpul()
    with g:
        for e in (-2.9, 2.9): [antara((e, s * 1.35, 0), (e, 0, 6.3), .25, kz) for s in (-1, 1)]; antara((e, -.95, 1.9), (e, .95, 1.9), .17, kz); cakram_x(e, 6.2, .52, .46, kz)
        antara((-3.6, 0, 6.2), (3.75, 0, 6.2), .16, bl); silinder(.98, 4.7, (-2.35, 0, 6.2), kayu('teromol', '#d39a5c', '#93602f', .8, 'Z', .5, .2), .08, (0, pi / 2, 0)); [cakram_x(e, 6.2, 1.28, .22, mat('pipi teromol', '#d8492f', .4, lapis=.5)) for e in (-2.2, 2.2)]
        n = 6; pipa([(-1.4 + 2.0 * i / (n * 24), 1.12 * cos(2 * pi * i / 24 + pi), 6.2 + 1.12 * sin(2 * pi * i / 24 + pi)) for i in range(n * 24 + 1)] + [(.62, -1.12, 5.4), (.62, -1.12, 3.9)], .16, tl, jenis='POLY')
        w = rad(-38); ey, ez = 2.0 * cos(w), 2.0 * sin(w); kapsul((3.75, 0, 6.2), (3.75, -ey, 6.2 - ez * 0 + 2.0 * sin(rad(38))), .19, mat('engkol', '#4b5361', .4, logam=.6)); ye, ze_ = -ey, 6.2 + 2.0 * sin(rad(38)); antara((3.7, ye, ze_), (5.1, ye, ze_), .12, bl); antara((3.95, ye, ze_), (5.15, ye, ze_), .25, mat('pegangan engkol', '#e2a63a', .5, lapis=.4), tumpul=.06)
        e = induk(_isi(lambda: _ember8(2.9)), (.62, -1.12, 1.12), (0, 0, .5))
    induk(g.isi, (cx, .4, z2), (0, 0, rad(v)))
    _terang(2.6); kamera_datar(36, m_); return dict(tembus=True)
def cincin_datar_(x, y, z, r, t, m): o = cincin_datar(0, r, t, m); o.location = (x, y, z); return o
def _pasir(x, y, z, rx, ry, h, benih=1, tepi=0):
    """Gundukan pasir selonjong rx x ry setinggi h; alasnya di z."""
    m = mat('pasir', '#e6c68c', .95, benjol=.7, frek=26, jarak=.03, ragam=.35, gelap='#cda565', frek2=3); f = lambda i, j: (lambda a, r: (x + rx * r * cos(a), y + ry * r * sin(a), z + h * max(0, 1 - r ** 1.7) * (1 + .22 * _derau(r * cos(a) * 2, r * sin(a) * 2, 1.1, benih)) - tepi * (r > .999)))(2 * pi * i, 1 - j)
    return lembar(f, 72, 26, m)
def _belahan_gunting(t, w='#d8402f'):
    """Satu belahan gunting sejajar bidang (x, z), porosnya di titik nol, mata pisaunya ke -x, lubang gagangnya ke +x. t = 1: bilahnya di bawah dan gagangnya di atas (digambar mendatar; putar terhadap titik nol)."""
    b, g = _besi('#cfd6e0', .22), mat('gagang gunting ' + w, w, .35, lapis=.7); y = -.20 * t
    B = [(-9.3, -.02 * t), (-8.2, .34 * t), (-5.5, .62 * t), (-1.0, .78 * t), (1.2, .70 * t), (1.9, .52 * t), (1.9, -.52 * t), (.6, -.60 * t), (-.8, -.42 * t), (-9.0, -.08 * t)]; profil(B if t > 0 else B[::-1], .26, b, y, .03)
    c = (7.9, 1.75 * t); R = lambda a, rx, rz: (c[0] + rx * cos(a) * cos(.18 * t) - rz * sin(a) * sin(.18 * t), c[1] + rx * cos(a) * sin(.18 * t) + rz * sin(a) * cos(.18 * t))
    pipa([(p[0], y, p[1]) for p in [R(2 * pi * i / 40, 2.35, 1.55) for i in range(40)]], .42, g, siklik=True); pipa([(.9, y, .0), (2.4, y, .10 * t), (4.0, y, .42 * t), (5.4, y, .95 * t), (6.0, y, 1.35 * t)], .50, g, ujung=lambda u: 1.0 + .12 * u)
def u8_tiga_jenis():
    """Tiga jenis tuas, 36 x 33 satuan, tiga baris setinggi 110 satuan SVG; bendanya di x < 246, tulisannya di kanan. Letak titiknya (satuan SVG):
    gunting T (122; 56), B (62; 56) di kertas, K (204; 31) di puncak lubang jari. Gerobak T (46; 190) di poros roda, B (112; 146) di muatan, K (221; 154) di gagang yang dekat. Sekop T (200; 257) di ujung gagang, K (134; 281) di tengah batang, B (48; 300) di pasirnya."""
    m_ = 10; P = _peta(36, 33, m_); X = lambda x: x / 10 - 18; tn = mat('alas tiga', '#d9d2c4', .9, benjol=.2, frek=5)
    # 1 gunting memotong kertas mendatar yang dilihat hampir dari tepinya
    c = P(122, 56); w = rad(13)
    for t in (1, -1): induk(_isi(lambda: _belahan_gunting(t)), tuple(c), (0, -w * t, 0))
    cakram(c.x, -.30, c.z, .52, .22, _besi('#8f98a6', .3), .06); kubus((.62, .06, .12), (c.x, -.53, c.z), mat('alur poros', '#4b5361', .5), .02, (0, .6, 0))
    kr = mat('kertas kuning', '#ffcf4a', .75, pijar=.10); xk, xb, x0 = X(92), X(62), X(7); mk = rad(24)   # kertasnya miring ke kamera supaya terlihat sebagai lembaran; di kanan B sudah terpotong
    for q in (-1, 1): lembar(lambda i, j: (lambda x, y: (x, y * cos(mk), c.z + y * sin(mk) + .10 * sin(2.6 * i) * (1 - i) + q * max(0, x - xb) * .15 - .16 * (abs(y) / 3.6) ** 2))(x0 + (xk - x0) * i, q * 3.6 * j), 60, 20, kr, tebal=.05)
    # 2 gerobak pasir yang diangkat gagangnya
    z0 = P(0, 212)[2]; kubus((23.6, 5.0, .34), (X(126), .4, z0 - .17), tn, .12); a = P(46, 190); r = (a.z - z0); hj, bs, kt = mat('bak gerobak pasir', '#2f8f6b', .4, lapis=.6), mat('rangka gerobak pasir', '#4b5361', .4, logam=.5, lapis=.3), mat('ban gerobak pasir', '#23262e', .8, benjol=.3, frek=14)
    pipa([(a.x + (r - .42) * cos(2 * pi * i / 40), 0, a.z + (r - .42) * sin(2 * pi * i / 40)) for i in range(40)], .42, kt, siklik=True); cakram(a.x, -.12, a.z, r - .72, .24, mat('pelek gerobak pasir', '#f2b72e', .4, lapis=.6), .05); cakram(a.x, -.62, a.z, .34, .3, _besi('#cfd6e0', .25), .05); antara((a.x, -1.0, a.z), (a.x, 1.0, a.z), .16, _besi('#cfd6e0', .25))
    G = P(232, 150)
    for s in (-1, 1): pipa([(a.x - .2, s * .85, a.z + .05), (a.x + 2.3, s * 1.25, a.z + .95), (X(120), s * 1.65, a.z + 1.75), (X(172), s * 1.9, a.z + 2.55), (X(205), s * 2.0, G.z - .35), (G.x, s * 2.0, G.z + .02)], .22, bs); antara((X(212), s * 2.0, G.z - .12), (G.x + .1, s * 2.0, G.z + .05), .34, mat('karet gagang', '#d8402f', .6), tumpul=.08); pipa([(X(150), s * 1.75, a.z + 2.2), (X(156), s * 1.75, z0 + 1.1), (X(170), s * 1.75, z0 + .95), (X(174), s * 1.8, a.z + 2.5)], .18, bs)
    A = [(X(80), 1.2, a.z + 1.3), (X(148), 1.35, a.z + 2.2)]; B = [(X(56), 2.2, a.z + 3.55), (X(176), 2.5, a.z + 5.1)]; n = 7; V = [(x, s * y, z) for (x, y, z) in A + B for s in (-1, 1)]
    o = jala('bak pasir', V, [(0, 1, 3, 2), (0, 2, 6, 4), (1, 5, 7, 3), (0, 4, 5, 1), (2, 3, 7, 6)], hj, halus=False); q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = .16; q.offset = 0; q = o.modifiers.new('b', 'BEVEL'); q.width = .07; q.segments = 3
    pipa([V[4], V[6], V[7], V[5]], .15, hj, siklik=True, jenis='POLY'); u = Vector(B[1]) - Vector(B[0]); e = _pasir(0, 0, 0, 5.9, 2.2, 2.3, 3); e.location = ((B[0][0] + B[1][0]) / 2 + .05, 0, (B[0][2] + B[1][2]) / 2 - .35); e.rotation_euler = (0, -math.atan2(u.z, u.x), 0)
    # tangan yang mengangkat kedua gagangnya
    for y, dx, a_, L in ((2.0, .35, .62, .98), (-2.0, 0, .16, .92)): _tangan8((X(221) + dx, y - .72, G.z + 1.30), (0, .02, -1), (0, -1, .0), 2.8, ((8, 88, 66),) * 4, ((.20, .27, -.10), (.34, .30, -.24), (.44, .24, -.36)), (a_, .10, 1), L, -1, manset=.32)
    # 3 sekop mengangkat pasir
    z1 = P(0, 322)[2]; kubus((23.6, 5.0, .34), (X(126), .4, z1 - .17), tn, .12); _pasir(X(42), 1.2, z1 - .02, 3.6, 2.0, 2.0, 5); p, q = P(78, 302), P(200, 257); d = (q - p).normalized(); up = Vector((-d.z, 0, d.x)); kb = kayu('batang sekop', '#e0ad6c', '#a86f3a', .8, 'Z', .5, .2)
    antara(tuple(p - d * .3), tuple(q - d * 1.4), .27, kb, .30); mr = mat('gagang sekop', '#d8402f', .4, lapis=.6); [pipa([tuple(q - d * 1.7), tuple(q - d * 1.4), tuple(q - d * 1.0 + Vector((0, s * .62, 0))), tuple(q + Vector((0, s * .72, 0)))], .18, mr) for s in (-1, 1)]; antara(tuple(q + Vector((0, -.86, 0))), tuple(q + Vector((0, .86, 0))), .24, mr, tumpul=.06); antara(tuple(p - d * .7), tuple(p + d * 1.6), .38, bs, .33)
    # daun sekop hampir mendatar, menampung pasir
    f = (Vector((-1, 0, -.16))).normalized(); g = Vector((-f.z, 0, f.x)) * -1; g = Vector((0, 0, 1)) - f * f.z; g.normalize(); b0 = p - d * .55
    lembar(lambda i, j: tuple(b0 + f * (4.7 * j) + Vector((0, (2 * i - 1) * (1.55 * (1 - .55 * max(0, j - .55) ** 2 / .2) if j > .0 else 1.55), 0)) + g * (.42 * abs(2 * i - 1) ** 2.2 - .02)), 24, 24, mat('daun sekop', '#8f98a6', .35, logam=.8), tebal=.12); e = _pasir(0, 0, 0, 2.0, 1.2, 1.7, 8, .3); e.location = tuple(b0 + f * 2.55 + g * .12); e.rotation_euler = (0, .16, 0)
    # tangan bawah (kuasa) dan tangan atas (tumpu)
    k = P(134, 281.3); _tangan8(tuple(k + up * 1.18 + Vector((0, -.66, 0))), tuple(-up), (0, -1, 0), 2.7, ((8, 90, 66),) * 4, ((.20, .27, -.10), (.34, .30, -.24), (.44, .24, -.36)), tuple(up * .85 + d * .45 + Vector((0, .1, 0))), 1.02, -1, manset=.34)
    f = Vector((-.86, 0, -.50)).normalized(); g = Vector((-.50, 0, .86)); _tangan8(tuple(q - f * 1.20 + g * .42), tuple(f), tuple(g), 2.7, ((30, 78, 60),) * 4, ((.22, .24, -.10), (.36, .20, -.20), (.46, .10, -.28)), (.90, .0, .40), 1.02, 1, manset=.34)
    _terang(2.6); kamera_datar(36, m_); return dict(tembus=True)
def u8_kapak():
    """Kapak dilihat tepat sepanjang mata pisaunya, jadi kepalanya tampak sebagai baji di balok kayu yang mulai terbelah; gagangnya lurus menjauh sehingga tersembunyi di belakang kepalanya. Di kiri atas ada kapak yang sama dari samping. 36 x 20 satuan. Letak dalam satuan SVG:
    baji: ujungnya (180; 150), sisi-sisinya lewat (171; 108) dan (189; 108) di permukaan balok sampai (161; 62) dan (199; 62), tepi atas muka depannya y = 46. Balok x 70-290, y 108-194; mulut celahnya menempel di baji (di y = 108) dan ujungnya di (180; 178). Kapak kecil dari samping: x 8-112, y 18-62."""
    m_ = 6; P = _peta(36, 20, m_); X = lambda x: x / 10 - 18; d0 = -2.6; Z = lambda y, d=d0: P(0, y, d)[2]; H = lambda *a: [(X(x), Z(y)) for x, y in a]; r = _acak(4)
    # balok yang terbelah: baji menekan kayu di mulut celah (x = 170,7 dan 189,3), lalu retakannya berlanjut di bawah ujung baji
    k = kayu('balok terbelah', '#dca566', '#b0733c', .5, 'Z', .7, .05); ki = [(170.6, 107), (171.6, 114), (172.4, 124), (174.2, 137), (175.7, 150), (177.6, 163), (179.4, 178)]; ka = [(181.6, 165), (184.0, 151), (186.1, 137), (187.7, 124), (188.4, 114), (189.4, 107)]
    kiri = [(72, 194), (70.5, 172), (70.8, 150), (69.0, 128), (67.5, 109)]; kanan = [(292.5, 109), (291.0, 128), (289.6, 150), (289.8, 172), (288, 194)]
    profil(H(*kiri, *ki, *ka, *kanan), 5.2, k, 0, .07); jala('dalam celah', [(X(x), e, Z(y, e)) for e in (2.45,) for x, y in ((169.5, 103.4), (180, 172), (190.5, 103.4))], [(0, 1, 2)], mat('dalam celah', '#4a2c16', .95), halus=False); jala('dinding celah', [(X(x), e, Z(y, e)) for e in (.4,) for x, y in ((170, 109), (180, 184), (190, 109))], [(0, 1, 2)], mat('dalam celah', '#4a2c16', .95), halus=False)
    for x0, x1 in ((69, 165), (195, 291)): [antara((X(x0 + (x1 - x0) * i / 9 + r.uniform(-3, 3)), d0 - .005, Z(112 + r.uniform(0, 8))), (X(x0 + (x1 - x0) * i / 9 + r.uniform(-3, 3)), d0 - .005, Z(188 - r.uniform(0, 10))), .022, mat('serat balok', '#a06a38', .9), seg=6) for i in range(1, 9)]
    # kepala kapak; muka depannya di y0
    y0 = -2.5; ZK = lambda y: Z(y, y0); b, t = _besi('#d3dae4', .30), mat('cat baji', '#d8402f', .45, lapis=.4); S = [(150, .5), (142, 2.6), (128, 5.2), (108, 9.0), (84, 14.2)]; A = [(84, 14.2), (62, 19.0), (52, 20.2), (46, 20.2)]
    for Q, m, e in ((S, b, 4.8), (A, t, 4.4)): profil([(X(180 - w), ZK(y)) for y, w in Q] + [(X(180 + w), ZK(y)) for y, w in Q[::-1]], e, m, y0 + e / 2, .07)
    # ujung gagang di lubang kepala, lalu gagangnya menjauh
    gk, gm = kayu('gagang baji', '#e6b87a', '#b57d43', .9, 'Z', .5, .2), mat('pasak gagang', '#8f98a6', .35, logam=.8); c = P(180, 66, y0 - .12); o = silinder(1.0, 1.2, (c.x, y0 + 1.0, c.z), gk, .12, (pi / 2, 0, 0), 48); o.scale = (1.0, 1.35, 1); kubus((.16, .10, 1.7), (c.x, y0 - .22, c.z), gm, .02)
    o = _kapak(L=7.4, k=1.0); o.location = tuple(P(93, 60)); o.rotation_euler = (0, 0, pi + rad(9))
    _terang(2.6); kamera_datar(36, m_); return dict(tembus=True)
def _susun_tali(P, X0, tl, r=1.0):
    """Titik tali di sekitar roda: pusat (x, y) SVG, dari sudut a ke b (derajat, 0 = kanan, 90 = atas)."""
    return lambda x, y, a, b, n=12: [tuple(P(x, y) + Vector((r * cos(rad(a + (b - a) * i / n)), 0, r * sin(rad(a + (b - a) * i / n))))) for i in range(n + 1)]
def u8_susunan_katrol():
    """Empat susunan katrol di bawah satu balok dengan peti yang sama; 36 x 24 satuan. Letak dalam satuan SVG:
    tetap: tali beban x = 28, tali tarik x = 48 (ujungnya y = 146). Bergerak: tali terikat x = 92, tali tarik x = 112 (ujungnya y = 66). Majemuk 2: tali x = 160 dan 180, tali tarik x = 200. Majemuk 4: tali x = 252, 272, 292, 312, tali tarik x = 332; ujung tali tarik y = 146.
    Katrol tetap y = 44, katrol bergerak y = 126, jari-jari alurnya 10. Peti 32 x 32, y 164-196, tengahnya x = 28, 102, 170, 282; di y > 200 kosong. Garis potong tali: y = 104."""
    P = _peta(36, 24); X = lambda x: x / 10 - 18; tl = mat('tali susunan', '#efdcae', .85, benjol=.8, frek=16, jarak=.03); bs, bt = mat('besi susunan', '#4b5361', .4, logam=.5, lapis=.3), _besi('#d5dbe4', .25); ts = .115; L = _susun_tali(P, X, tl)
    zb = P(0, 14, .4)[2]; kubus((35.4, 1.2, 1.2), (0, .5, zb), kayu('balok susunan', '#d39a5c', '#93602f', .6, 'X', .55, .15), .08); zd = P(0, 20)[2]
    def roda(x, y, atas):
        c = P(x, y); induk(_isi(lambda: _pelek_katrol(1.24, .92, .52)), tuple(c)); z1 = zd - .02 if atas else P(x, y + 22)[2]
        [kapsul((c.x, s * .44, c.z), (c.x, s * .44, z1 - (.3 if atas else -.35)), .15, bs) for s in (-1, 1)]; kubus((.5, 1.2, .32), (c.x, 0, z1 + (-.28 if atas else .30)), bs, .06); cakram(c.x, -.58, c.z, .23, .16, bt, .04); (kubus((1.5, 1.2, .18), (c.x, 0, z1 - .06), bs, .04) if atas else None)
    def ikat(x): c = P(x, 27); cincin(c.x, 0, c.z, .26, .09, bt); antara((c.x, 0, c.z + .26), (c.x, 0, zd + .1), .10, bt); cakram_z(c.x, 0, zd - .04, .32, .12, bt); return P(x, 30)
    def sambung(x): a_, b_ = P(x, 146), P(x, 154); antara(tuple(a_), tuple(b_), .13, bt); cincin(a_.x, 0, b_.z - .02, .17, .07, bt)
    def tali(T): pipa([tuple(v) for v in T], ts, tl, jenis='POLY')
    def peti(x, y1): e = induk(_isi(lambda: _peti8(3.2)), tuple(P(x, 196, 0))); c, z2 = P(x, 164), P(x, y1); q = P(x, 156); [pipa([(q.x, 0, q.z), (q.x + s * 1.25, d, c.z + .02)], .07, tl, jenis='POLY') for s in (-1, 1) for d in (-1.1, 1.1)]; cincin(q.x, 0, q.z + .12, .20, .08, bt); return q
    def ujung(T): bola(.20, tuple(T), tl); bola(.15, tuple(Vector(T) + Vector((0, 0, -.3 if T[2] < 3 else .3))), tl)
    # tetap
    q = peti(28, 156); e = P(48, 146); tali([tuple(q + Vector((0, 0, .3)))] + L(38, 44, 180, 0) + [e]); roda(38, 44, 1); ujung(e)
    # bergerak
    a = ikat(92); e = P(112, 66); peti(102, 148); tali([a] + L(102, 126, 180, 360) + [e]); roda(102, 126, 0); sambung(102); ujung(e)
    # majemuk 2 tali
    a = ikat(160); e = P(200, 146); peti(170, 148); tali([a] + L(170, 126, 180, 360) + L(190, 44, 180, 0) + [e]); roda(170, 126, 0); sambung(170); roda(190, 44, 1); ujung(e)
    # majemuk 4 tali dengan balok beban
    a = ikat(252); e = P(332, 146); tali([a] + L(262, 126, 180, 360) + L(282, 44, 180, 0) + L(302, 126, 180, 360) + L(322, 44, 180, 0) + [e]); [roda(x, 126, 0) for x in (262, 302)]; [roda(x, 44, 1) for x in (282, 322)]; ujung(e)
    c = P(282, 149); kubus((5.4, .9, .55), tuple(c), mat('balok beban', '#3f4652', .4, logam=.5, lapis=.3), .08); peti(282, 151)
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def _gelang(R1, R2, t, m, y=0, bulat=.0):
    """Gelang sejajar bidang (x, z) berpusat di titik nol: jari-jari dalam R1, luar R2, tebal t."""
    h = t / 2; b = min(bulat, h * .9, (R2 - R1) * .45); return bubut([(R1, -h + b), (R1 + b, -h), (R2 - b, -h), (R2, -h + b), (R2, h - b), (R2 - b, h), (R1 + b, h), (R1, h - b), (R1, -h + b)], m, (0, y, 0), rot=(pi / 2, 0, 0), seg=128, sudut=30)
def u8_gir_tempat():
    """Bagian belakang sepeda dari sisi kanannya, dua kotak 38 x 21,5 satuan yang dipasang bertumpuk (76 x 21,5). Letak dalam satuan SVG di dalam kotak:
    kotak 0: ban dan pelek belakang berpusat di (110; 112), jari-jari luar 95 dan dalam 79. Kotak 1: rangka merah saja: ujung belakang di (110; 112), poros engkol (240; 112).
    Jalan (muka y = 207), kembang ban, dan lubang peleknya digambar kode, karena ikut bergerak. Kotaknya 2 satuan lebih lebar daripada bidangnya, supaya pipa rangkanya tetap sampai ke tepi saat sepedanya dimiringkan 4 derajat di tanjakan.
    Urutan memasang: kotak 0, jari-jari yang berputar, engkol jauh, kotak 1, gir, rantai, engkol dekat, pedal."""
    P = _peta(76, 21.5); c = P(110, 112); b, v = mat('ban gir', '#2a2d36', .85, benjol=.2, frek=20), mat('pelek gir', '#c4ccd8', .3, logam=.75, lapis=.4)
    with Kumpul() as g: pipa([(9.02 * cos(2 * pi * i / 96), 0, 9.02 * sin(2 * pi * i / 96)) for i in range(96)], .47, b, siklik=True); _gelang(7.9, 8.62, .62, v, 0, .12)
    induk(g.isi, tuple(c))
    # rangka: pipa-pipanya keluar dari tepi atas dan kanan gambar
    Q = lambda x, y, d=0: tuple(P(x + 380, y, d)); m, l, h = mat('rangka gir', '#e0322a', .28, lapis=1), _besi('#c9d1db', .26), mat('hitam rangka', '#2a2d36', .55); T = lambda p, q, r1, r2=None, d=0, d2=None, mm=m: antara(Q(*p, d), Q(*q, d if d2 is None else d2), r1, mm, r2, seg=40)
    E, R = (240, 112), (110, 112); T(E, (201, -20), .92); T(E, (392, -14), 1.08)
    for s in (1, -1): T(R, (205, -6), .34, .44, s * 1.05, s * .5); T(R, (232, 112), .38, .56, s * 1.05, s * .8); [profil([(Q(*p)[0], Q(*p)[2]) for p in [(110 + 8.2 * cos(rad(a)), 112 - 8.2 * sin(rad(a))) for a in range(100, 341, 20)] + [(126, 115.5), (128, 108.5), (118, 98)]], .22, m, s * 1.05, .06)]
    silinder(1.28, 3.0, (Q(*E)[0], 1.5, Q(*E)[2]), m, .12, (pi / 2, 0, 0)); cakram(Q(*E)[0], -1.45, Q(*E)[2], 1.02, .3, l, .08); cakram(Q(*E)[0], -1.6, Q(*E)[2], .5, .3, h, .06); cakram(Q(*R)[0], -1.25, Q(*R)[2], .46, .34, l, .08)
    _terang(2.6); kamera_datar(76, 4); return dict(tembus=True)
def u8_pesepeda():
    """Remaja berhelm mengayuh sepeda gunung merah ke kanan, dilihat tepat dari samping. Delapan kotak 3,6 x 3,6 satuan berderet (28,8 x 3,6); di kotak ke-k engkolnya sudah berputar 45k derajat searah jarum jam, mulai dari pedal dekat di depan.
    Letak dalam satuan SVG di dalam kotak 36 x 36: tanah y = 34,5; tengah kedua roda x = 18."""
    P = _peta(28.8, 3.6); k = 1.62; J = {**AKU, 'celana': '#3f5f9e'}
    for i in range(8):
        with Kumpul() as luar:
            with Kumpul() as g: H = _sepeda_gunung(putar=-rad(45 * i), besar=1.25)
            induk(g.isi, (0, 0, 0), skala=k); W = lambda x, y, z: (k * x, k * y, k * z)
            _boneka(W(-.265, 0, 1.0), [W(H[0][0] - .05, -.15, H[0][1] + .012), W(H[1][0] - .05, .15, H[1][1] + .012)], [W(.318, -.27, .985), W(.318, .27, .985)], leher=(1.02, 1.46), s=k / 1.5, pandang=(9, 0, 2.0), siku=((-.5, -.9, -.6), (-.5, .9, -.6)), lutut=((1, -.12, .2), (1, .12, .2)), topi='#f5f5f0', lengan=.6, **J)
        c = P(18 + 36 * i, 34.5); induk(luar.isi, (c.x - .01 * k, 0, c.z))
    _terang(2.6); kamera_datar(28.8, 4); return dict(tembus=True)
def u8_gir_roda():
    """Bagian sepeda yang diputar kode, 56 x 20 satuan. Letak dalam satuan SVG: jari-jari roda dan as di kotak (0; 0) 200 x 200, pusat (100; 100), sampai jari-jari 81, dengan satu pemantul jingga supaya putarannya terlihat.
    Engkol dekat di kotak (200; 0) 120 x 120, pusat (260; 60), ujungnya (308; 60). Engkol jauh di kotak (320; 70) 120 x 120, pusat (380; 130), ujungnya (428; 130). Pedal dekat berpusat di (230; 150), pedal jauh di (290; 150), masing-masing kotak 60 x 40; pedalnya tidak ikut miring.
    Gir 42, 28, 21, dan 14 gigi di kotak 60 x 60 mulai x = 320, 380, 440, 500 (y = 0), berpusat di tengahnya, jari-jari rantainya 25,5; 17; 12,7; 8,5; satu titik kuning menandai putarannya."""
    P = _peta(56, 20); l, h, j = _besi('#cfd6e0', .26), mat('hitam engkol', '#3a3f4b', .45, lapis=.4), mat('jari sepeda', '#a7b0bf', .3, logam=.6); kn = mat('tanda putar', '#f7b52c', .45, pijar=.15)
    with Kumpul() as g:
        silinder(.62, 2.0, (0, 1.0, 0), l, .08, (pi / 2, 0, 0)); [_gelang(.30, 1.02, .16, l, s * .72, .05) for s in (-1, 1)]; n = 32
        for i in range(n): a = 2 * pi * i / n; s = 1 if i % 2 else -1; q = 1 if (i // 2) % 2 else -1; antara((.88 * cos(a + q * 1.15), s * .72, .88 * sin(a + q * 1.15)), (8.12 * cos(a), s * .06, 8.12 * sin(a)), .052, j, seg=10)
        a = 2 * pi * 5.5 / n; e = kubus((.55, .22, 1.9), (6.2 * cos(a), -.42, 6.2 * sin(a)), mat('pemantul', '#ff8a1f', .3, lapis=.8, pijar=.2), .10); e.rotation_euler = (0, -a, 0)
        a = 2 * pi * 21.5 / n; antara((7.2 * cos(a), 0, 7.2 * sin(a)), (8.1 * cos(a), 0, 8.1 * sin(a)), .13, h, .16)
    induk(g.isi, tuple(P(100, 100)))
    def engkol(c, m, m2):
        with Kumpul() as k: kapsul((0, 0, 0), (4.8, 0, 0), .56, m, .40); cakram(0, -.50, 0, .74, .34, m, .10); cakram(0, -.72, 0, .34, .22, m2, .05); cakram(4.8, -.36, 0, .24, .20, m2, .05)
        for o in k.isi: o.scale = (o.scale[0], o.scale[1] * .9, o.scale[2])
        induk(k.isi, tuple(c))
    engkol(P(260, 60), mat('engkol dekat', '#5b6472', .35, logam=.6, lapis=.4), l); engkol(P(380, 130), mat('engkol jauh', '#3d434f', .5, logam=.4), h)
    for x, m, y in ((230, h, 0), (290, mat('pedal jauh', '#2a2e38', .6), 0)):
        c = P(x, 150); kubus((3.9, 1.6, .30), (c.x, 0, c.z + .55), m, .06); kubus((3.9, 1.6, .30), (c.x, 0, c.z - .55), m, .06); [kubus((.34, 1.6, 1.3), (c.x + s * 1.78, 0, c.z), m, .06) for s in (-1, 1)]; antara((c.x, -.9, c.z), (c.x, .9, c.z), .34, l); (kubus((1.0, .06, .62), (c.x + 1.0, -.83, c.z), mat('pemantul pedal', '#ff8a1f', .3, lapis=.8, pijar=.2), .02), kubus((1.0, .06, .62), (c.x - 1.0, -.83, c.z), mat('pemantul pedal', '#ff8a1f', .3, lapis=.8, pijar=.2), .02)) if x == 230 else None
    for i, (n, r, w) in enumerate(((42, 2.55, '#dfe5ee'), (28, 1.70, '#c9d1dd'), (21, 1.27, '#b4bfcd'), (14, .85, '#a3aebf'))):
        c = P(350 + 60 * i, 30); m = _besi(w, .30); q = 2 * pi * r / n
        with Kumpul() as k:
            _gir(r, m, .22, n, 5 if n > 21 else 0, 1, .115); _gelang(.18, .52 if n > 14 else .42, .36, h, 0, .05); cakram(0, -.20, 0, .20, .16, l, .04); a = pi / 2 - (pi / 5 if n > 21 else 0); cakram(r * .82 * cos(a), -.11, r * .82 * sin(a), max(.13, r * .075), .06, kn, .02)
        induk(k.isi, tuple(c))
    _terang(2.6); kamera_datar(56, 4); return dict(tembus=True)
def _obeng(m, b, h, Lg=21.0, Lb=26.0, depan=False):
    """Obeng plus sepanjang sumbu Z: gagang beralur di z = -Lg sampai 0 berjari-jari 4,2, batang bulat berjari-jari 0,84 sampai z = Lb. depan: untuk dilihat dari ujungnya, bagian paling lebar ada di dekat batang."""
    n = 8; H = [(-1, 4.2), (-.22, 4.2), (-.16, 4.16), (-.11, 4.05), (-.07, 3.86), (-.04, 3.55), (-.015, 3.0), (0, 2.3)] if depan else [(-1, 1.6), (-.985, 2.9), (-.95, 3.75), (-.88, 4.15), (-.62, 4.2), (-.36, 4.0), (-.20, 3.62), (-.10, 3.86), (-.04, 3.7), (-.01, 3.1), (0, 2.3)]
    def f(i, j):
        q = j * (len(H) - 1); k = min(int(q), len(H) - 2); t = q - k; z = (H[k][0] + (H[k + 1][0] - H[k][0]) * t) * Lg; r = H[k][1] + (H[k + 1][1] - H[k][1]) * t; r -= .24 * cos(n * pi * i) ** 10 * min(1, max(0, (r - 3.0) / .6)); return r * cos(2 * pi * i), r * sin(2 * pi * i), z
    lembar(f, 160, 60, m, sudut=50); silinder(2.32, .3, (0, 0, -.1), h, .10); bubut([(0, .1), (1.75, .1), (1.65, .7), (1.15, 1.5), (.95, 1.9), (0, 1.9)], h, seg=64); silinder(.84, Lb - 1.6, (0, 0, .5), b, .03)
    def u(i, j): g = min(1, j * 1.6); r = (.84 - .42 * j ** 1.3) * (1 - .52 * g * (.5 - .5 * cos(8 * pi * i)) ** .7); return r * cos(2 * pi * i), r * sin(2 * pi * i), Lb - 1.2 + 1.7 * j
    lembar(u, 96, 16, b, sudut=35); r = .42; jala('ujung obeng', [(r * (1 - .52 * (.5 - .5 * cos(8 * pi * i / 96)) ** .7) * cos(2 * pi * i / 96), r * (1 - .52 * (.5 - .5 * cos(8 * pi * i / 96)) ** .7) * sin(2 * pi * i / 96), Lb + .5) for i in range(96)], [tuple(range(96))], b, halus=False)
def _roda_keran(m, b):
    """Roda pemutar keran sejajar bidang (x, y), sumbunya Z, jari-jari luar 4,2; ujung poros besinya berjari-jari 0,8 dengan sekrup kecil di tengahnya."""
    pipa([(3.68 * cos(2 * pi * i / 80), 3.68 * sin(2 * pi * i / 80), 0) for i in range(80)], .52, m, siklik=True)
    for i in range(4): a = 2 * pi * i / 4 + pi / 4; antara((.8 * cos(a), .8 * sin(a), .16), (3.5 * cos(a), 3.5 * sin(a), 0), .54, m, .42)
    bubut([(0, -.7), (1.55, -.7), (1.62, -.5), (1.55, .30), (1.35, .48), (0, .48)], m, seg=64); silinder(.80, .8, (0, 0, .1), b, .07); silinder(.36, .1, (0, 0, .87), mat('sekrup keran', '#8d97a6', .4, logam=.8), .03); kubus((.52, .10, .06), (0, 0, .975), mat('alur sekrup', '#3b414d', .6), 0, (0, 0, .7))
def _setir(h, k, b):
    """Setir mobil sejajar bidang (x, y), sumbunya Z, jari-jari luar 4,4; ujung porosnya berjari-jari 0,8 dan bermur di tengahnya."""
    pipa([(3.94 * cos(2 * pi * i / 96), 3.94 * sin(2 * pi * i / 96), 0) for i in range(96)], .46, h, siklik=True)
    for a in (8, 172, 270): d = Vector((cos(rad(a)), sin(rad(a)), 0)); g = (sin(rad(a)), -cos(rad(a))); lembar(lambda i, j: (lambda s, w: (d.x * s + g[0] * w, d.y * s + g[1] * w, -.10 - .28 * (1 - ((s - 1.2) / 2.7)) ** 2))(1.2 + 2.7 * i, (j - .5) * (1.55 - .75 * sin(pi * min(1, i * .9)) ** 1)), 20, 8, k, tebal=.30, sudut=40)
    bubut([(0, -.9), (1.75, -.9), (1.85, -.6), (1.75, .08), (1.5, .26), (0, .26)], h, seg=72); silinder(.80, .75, (0, 0, -.1), b, .06); silinder(.44, .24, (0, 0, .60), mat('mur setir', '#6b7482', .35, logam=.8), .04, seg=6)
def u8_poros():
    """Obeng, keran, dan setir: di atas dilihat tepat sepanjang sumbunya, di bawah benda yang sama dari samping; 36 x 23 satuan, kolom selebar 12. Letak dalam satuan SVG:
    sumbunya (62; 52), (180; 52), (298; 52). Jari-jari roda R = 42, 42, 44; jari-jari poros r = 8,4; 8; 8. Gambar samping di y 104-160; di bawah y = 164 kosong untuk nama dan keterangannya."""
    P = _peta(36, 23, 0); mo, mk, h, b = mat('gagang obeng', '#2fa06d', .32, lapis=.7), mat('roda keran', '#d8402f', .4, lapis=.6), mat('hitam poros', '#2b2f39', .5, lapis=.3), _besi('#dbe1ea', .24); ks = mat('jari setir', '#8f98a8', .35, logam=.6); kn = mat('kuningan keran', '#f0bf55', .28, logam=.75, lapis=.3)
    muka = (pi / 2, 0, 0)
    induk(_isi(lambda: _obeng(mat('gagang obeng ujung', '#2fa06d', .55), b, h, 6, 9, True)), tuple(P(62, 52)), muka); c = P(180, 52); induk(_isi(lambda: _roda_keran(mk, b)), tuple(c), muka); cakram(c.x, 1.9, c.z, 2.25, .9, kn, .12); cakram(c.x, 1.2, c.z, 1.55, .8, kn, .1); induk(_isi(lambda: _setir(h, ks, b)), tuple(P(298, 52)), muka)
    # dari samping
    induk(_isi(lambda: _obeng(mo, b, h)), tuple(P(55, 134)), (0, pi / 2, 0), .212)
    # keran: pipa dari dinding, badan, corong ke bawah, roda di ujung porosnya
    c = P(177, 141); A = lambda x, z: (c.x + x, 0, c.z + z); antara(A(-3.9, 0), A(1.2, 0), .56, kn, tumpul=.05); antara(A(-4.2, 0), A(-3.65, 0), 1.15, kn, tumpul=.08); bola(1.05, A(0, 0), kn, (1.2, .9, .95)); pipa([A(.6, 0), A(1.9, .05), A(2.9, -.10), A(3.25, -.85), A(3.25, -1.45)], .56, kn); antara(A(3.25, -1.75), A(3.25, -1.30), .70, kn, tumpul=.05); antara(A(0, .7), A(0, 1.45), .66, kn, .52); antara(A(0, 1.3), A(0, 2.75), .15, b); [cakram_z(A(0, 0)[0], 0, c.z + z, r, t, kn) for z, r, t in ((1.45, .62, .22), (.78, .80, .20))]
    induk(_isi(lambda: _roda_keran(mk, b)), A(0, 2.62), (0, 0, .25), .52)
    # setir: diputar sedikit supaya lingkarannya masih terlihat, porosnya turun ke belakang
    c = P(284, 131); d = Vector((.80, .42, -.36)).normalized(); induk(_isi(lambda: _setir(h, ks, b)), tuple(c), tuple((-d).to_track_quat('Z', 'Y').to_euler()), .60); antara(tuple(c + d * .2), tuple(c + d * 5.0), .30, b, tumpul=.04); antara(tuple(c + d * .5), tuple(c + d * 2.7), .80, h, .66, tumpul=.08); antara(tuple(c + d * 4.6), tuple(c + d * 5.3), .52, h, tumpul=.08)
    _terang(2.6); kamera_datar(36, 0); return dict(tembus=True)

# ---------- rangka dan otot (1 satuan = 2 cm) ----------
def _ruas(P, m, n=6):
    """Tabung halus lewat titik-titik P = (x, y, z, jari-jari)."""
    Q = [P[0], *P, P[-1]]; H = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(n): t = i / n; H.append([.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(4)])
    H.append(P[-1]); e = len(H) - 1; return pipa([h[:3] for h in H], 1, m, jenis='POLY', ujung=lambda t: max(H[round(t * e)][3], .01))
def _bahan_tubuh():
    """Bahan model peraga: kulit, daging di balik kulit, tulang, otot berserat tegak, dan urat."""
    return dict(k=mat('kulit peraga', AKU['kulit'], .55, sss=.12, lapis=.1), d=mat('dalam peraga', '#eeb9a4', .85, pijar=.10), t=mat('tulang peraga', '#fbeecb', .5, sss=.12, lapis=.2, benjol=.10, frek=5, pijar=.10), o=kayu('otot peraga', '#d9493d', '#9a231e', 1.5, 'Z', .42, .35), u=mat('urat peraga', '#fdf8ee', .35, lapis=.5))
def _jendela(kulit, rongga, m, voksel=.14, k=.30, dalam=(0, -.9, -1.8, -2.7, -3.6)):
    """Badan kulit yang bagian depannya dibuka: rongga(k, y) membuat bentuk yang mengecil sejauh k dan digeser y ke arah kamera."""
    a = lebur(kulit, m['k'], voksel, 6, 'kulit'); b = lebur([o for y in dalam for o in rongga(k, y)], m['d'], voksel, 6, 'rongga'); return lubangi(a, [b], m['d'])
def _lengan8(th, m, jari=(20, 48, 34), lengan_baju=True):
    """Lengan kanan dilihat dari sisi luarnya, menghadap kanan; siku di titik nol, lengan bawah menengadah pada sudut th (derajat) dari mendatar. Bagian depan kulitnya dibuka: tulang lengan atas, tulang pengumpil dan hasta, otot bisep dan uratnya.
    Bisep menempel 2 satuan (4 cm) dari siku; pangkal jari 18 satuan (36 cm) dari siku. Bahunya di z = 15."""
    a = rad(th); q = (th + 20) / 43; F = lambda u, v=0, y=0, r=None: (u * cos(a) - v * sin(a), y, u * sin(a) + v * cos(a)) + (() if r is None else (r,)); v3 = lambda u, v=0, y=0: Vector(F(u, v, y))
    # otot: ujung atasnya tetap, ujung bawahnya mengikuti titik tempelnya di tulang pengumpil
    T = F(2.0, .34, -.62); zb = T[2] + 3.1; za = 12.2; rb = 1.10 * ((12.2 - 2.75) / (za - zb)) ** 1.9; xb = .30 + rb; n = 9
    # kulit
    def atas(k, y): return [_ruas([(-.55, y, 13.6 if k else 15.2, 2.35 - k), (-.62, y, 11, 2.25 - k), (-.62, y, 7, 2.02 - k), (-.55, y, 3.4, 1.72 - k), (-.40, y, 1.2, 1.55 - k), (-.30 - .15 * q, y, -.05, 1.42 - k)], m['k']), _ruas([(.75, y, 13.2, 1.75 - k), (.72 + .25 * rb, y, 10.6, 1.58 + .45 * (rb - 1) - k), (xb - .10, y, (za + zb) / 2 - .3, rb + .62 - k), (xb - .28, y, zb + .6, .85 + .30 * (rb - 1) + .5 - k), (1.05, y, 1.6 + .5 * q, 1.35 - k), F(1.6, .15, y, 1.45 - k)], m['k']), _ruas([(-.45, y, 1.6, 1.55 - k), F(-.62, .10, y, 1.62 - k), F(-.55, -.45, y, 1.60 - k), F(.9, -.40, y, 1.62 - k)], m['k'])]
    def bawah(k, y, u1): return [_ruas([F(-.35, -.22, y, 1.42 - k), F(1.2, -.18, y, 1.72 - k), F(3.4, -.05, y, 1.92 - k), F(6.0, .05, y, 1.66 - k), F(9.0, .05, y, 1.34 - k)] + ([F(11.4, .02, y, 1.14), F(13.3, 0, y, .95)] if u1 > 12 else [F(u1, .02, y, 1.13 - k), F(u1 + .45, .02, y, .45)]), m['k'])]
    tg = _tangan8(F(13.1), tuple(v3(1)), tuple(v3(0, -1)), 9.2, jari, ((.22, .25, -.06), (.33, .33, -.11), (.42, .37, -.17)), tuple(v3(-1)), .72, -1, None, 4, m['k'], 0, utuh=False)
    _jendela(atas(0, 0) + [bola(2.35, (-.45, 0, 14.9), m['k'], (1.05, .95, 1.0))] + bawah(0, 0, 12.7) + tg, lambda k, y: atas(k, y) + bawah(k, y, 11.0), m)
    # tulang
    lebur([_ruas([(-.30, .10, 14.6, .80), (-.40, .05, 13.2, .56), (-.42, 0, 10, .50), (-.42, 0, 6, .48), (-.36, 0, 3.2, .50), (-.22, -.05, 1.3, .60), (-.08, 0, .3, .52)], m['t']), bola(1.12, (-.35, .2, 15.0), m['t']), bola(.60, (0, -.55, 0), m['t'], (1, .9, 1)), bola(.62, (0, .30, 0), m['t'], (1, 1.2, 1)), bola(.42, (-.30, -.80, .72), m['t'])], m['t'], .075, 5, 'tulang lengan atas')
    lebur([_ruas([F(-.98, -.42, .10, .50), F(.2, -.98, .10, .50), F(1.6, -.98, .05, .50), F(4, -.86, .05, .40), F(8, -.62, .20, .34), F(11, -.45, .35, .33), F(12.3, -.36, .40, .40)], m['t']), bola(.52, F(-1.12, -.22, .05), m['t']), bola(.36, F(-1.05, .28, .05), m['t'], (1, 1, 1.2)), bola(.34, F(.92, -.56, .05), m['t'])], m['t'], .065, 5, 'tulang hasta')
    lebur([antara(F(.72, .02, -.62), F(1.12, .03, -.62), .56, m['t'], .54, tumpul=.1), _ruas([F(1.05, .03, -.62, .36), F(1.7, .04, -.62, .32), F(3.2, .10, -.66, .37), F(6.0, .32, -.72, .40), F(9.0, .20, -.50, .42), F(11.0, .10, -.20, .50), F(12.5, .04, .0, .55)], m['t']), bola(.34, F(2.0, .24, -.62), m['t'], (1.2, 1, 1))], m['t'], .065, 5, 'tulang pengumpil')
    # bisep dan uratnya
    B = [(xb - .16 * cos(pi * t) * (1 if t < .5 else .8), -.35, za + (zb - za) * t, max(.16, rb * sin(pi * min(1, t ** .92)) ** .72)) for t in [i / n for i in range(n + 1)]]; B[0] = (B[0][0] - .05, *B[0][1:]); lebur([_ruas(B, m['o'])], m['o'], .075, 4, 'bisep')
    lebur([_ruas([(B[-2][0], -.42, B[-2][2] + .1, .30), (B[-1][0], -.45, B[-1][2] + .1, .22), (B[-1][0] * .45 + T[0] * .55, -.55, T[2] + 1.5, .17), (T[0], -.62, T[2] + .30, .17), (T[0], -.62, T[2], .22)], m['u']), _ruas([(B[1][0], -.45, B[1][2] - .1, .28), (B[0][0], -.45, B[0][2] + .1, .20), (1.05, -.75, 13.6, .17), (.6, -.8, 14.8, .16)], m['u'])], m['u'], .05, 3, 'urat bisep')
    if lengan_baju:
        b = mat('lengan baju peraga', AKU['baju'], .85, benjol=.2, frek=14); R = [(12.40, 2.80), (12.9, 2.82), (13.7, 2.88), (14.7, 2.92), (15.6, 2.78), (16.4, 2.32), (17.0, 1.55), (17.28, .75), (17.34, .02)]; R = _lengkung(R, 5)
        def lipat(i, j): t = j * (len(R) - 1); e = min(int(t), len(R) - 2); t -= e; w = 2 * pi * i; z = R[e][0] + (R[e + 1][0] - R[e][0]) * t; r = R[e][1] + (R[e + 1][1] - R[e][1]) * t + .11 * (1 - j) ** 2 * sin(5 * w + 1.2 + 1.5 * j) + .05 * sin(9 * w + 5 * j) * (1 - j); return r * cos(w) - .02 - .05 * (z - 12.4), r * sin(w), z + .10 * (1 - j) ** 3 * sin(3 * w)
        lembar(lipat, 120, 40, b, tebal=.10); pipa([Vector(lipat(i / 48, 0)) + Vector((0, 0, .04)) for i in range(48)], .11, b, siklik=True); pipa([Vector(lipat(i / 48, .055)) * 1.0 + Vector((.05 * cos(2 * pi * i / 48), .05 * sin(2 * pi * i / 48), 0)) for i in range(48)], .035, mat('jahitan baju', '#d9a62a', .8), siklik=True)
def _tas_gantung(belakang=True, depan=True, s=12.0):
    """Tas sayur kecil yang digantung di lengan, dilihat dari sisi sempitnya; puncak talinya (yang menempel di lengan) di titik nol. Belakang: tas dan tali di balik lengan. Depan: tali yang lewat di muka lengan."""
    H = .53 * s; tl = mat('tali tas gantung', campur('#f3dfb4', '#b98a4a', .35), .85, benjol=.4, frek=30, jarak=.02); R = 1.45
    def tali(sx, sy, naik=0):
        A = [(sx * (.34 + .16 * t), sy * R * sin(pi / 2 * t), -R + R * cos(pi / 2 * t)) for t in [i / 8 for i in range(9)]] + [(sx * (.50 + 1.35 * t), sy * (R + 1.2 * t), -R + (-H - .75 + R) * t) for t in [i / 10 for i in range(1, 11)]]
        lembar(lambda i, j: (lambda p: (p[0] + (j - .5) * .62, p[1], p[2]))(A[round(i * 18)]), 18, 3, tl, tebal=.12)
    if depan: [tali(sx, -1) for sx in (-1, 1)]
    if not belakang: return
    [tali(sx, 1) for sx in (-1, 1)]
    with Kumpul() as g:
        _tas_belanja(L=.50)
        hj = [mat('sawi g%d' % i, w, .55, ragam=.4, gelap=campur(w, '#1f4a1c', .35), benjol=.3, frek=10, jarak=.02) for i, w in enumerate(('#6cbf4a', '#4fa53f', '#8ed65a'))]
        for k, (x, y, a, h) in enumerate(((-.12, -.10, -.17, .15), (-.10, .10, -.20, .18), (-.14, .0, -.12, .20), (.13, .10, .17, .17), (.12, -.02, .20, .14), (-.05, .12, -.05, .19))): lembar(lambda i, j, x=x, y=y, a=a, h=h: (x + a * j + .3 * (i - .5) * .16 * sin(pi * min(1, .15 + j * .83)) ** .6, y + (i - .5) * .20 * sin(pi * min(1, .15 + j * .83)) ** .6 - .06 * j, h * (1.5 * j - .95 * j * j) * 1.35 + .012 * sin(9 * i + 4 * j) - .05), 8, 10, hj[k % 3], tebal=.010)
        [bola(.080, (x, y, z), mat('tomat g', '#e0322a', .22, lapis=.8), (1.05, 1.05, .9), 32) for x, y, z in ((-.03, -.13, .045), (.13, -.11, .035), (.05, .06, .05))]; [bubut([(0, .018), (.040, 0), (.014, 0)], hj[1], (x, y, z)) for x, y, z in ((-.03, -.13, .114), (.13, -.11, .104), (.05, .06, .12))]
        wo = mat('wortel g', '#f07d22', .45, benjol=.4, frek=14, jarak=.01); [(antara((x, y, -.2), (x, y, .055), .045, wo, .058), bola(.058, (x, y, .055), wo, seg=24)) for x, y in ((-.15, -.13), (.05, -.05))]
    for o in list(g.isi):
        if o.data and o.data.materials and o.data.materials[0].name.startswith('tali tas'): g.isi.remove(o); bpy.data.objects.remove(o, do_unlink=True)
    induk(g.isi, (0, 0, -H), (0, 0, 0), s)
LETAK_LENGAN = [-20 + 3.581 * i for i in range(13)]
def u8_lengan():
    """Lengan peraga dengan tulang dan otot bisep, 5 x 3 kotak 25 x 25 satuan (1250 x 750 satuan SVG). Letak dalam satuan SVG di dalam kotak 250 x 250:
    kotak 0-12: sikunya (43; 180); 5 satuan = 1 cm. Sudut lengan bawah dari -20 sampai 23 derajat, satu kotak untuk setiap otot memendek 0,25 cm (3,581 derajat). Bisep menempel 20 satuan dari siku, pangkal jari (tempat beban) 180 satuan dari siku; ujung bawah lengan baju 124 satuan di atas siku.
    Kotak 13: tas sayur dan tali di balik lengan; kotak 14: tali yang lewat di muka lengan. Titik gantungnya (125; 25) di kedua kotak."""
    m = _bahan_tubuh()
    for i, t in enumerate(LETAK_LENGAN): induk(_isi(lambda: _lengan8(t, m)), (-62.5 + 25 * (i % 5) + 4.3, 0, 37.5 - 25 * (i // 5) - 18.0))
    [induk(_isi(lambda: _tas_gantung(k == 13, k == 14)), (-62.5 + 25 * (k % 5) + 12.5, 0, 37.5 - 50 - 2.5)) for k in (13, 14)]
    _terang(2.6); kamera_datar(125, 0); return dict(tembus=True)
def _cm(P): return [tuple(v / 2 for v in p) for p in P]
def _kaki8(m, celana=True):
    """Kaki kiri yang berjinjit dilihat dari sisi dalamnya, jari ke kanan (1 satuan = 2 cm). Titik nol = lantai di bawah pangkal ibu jari (tumpu). Sendi pergelangan (beban) di (-3,46; 7,55), tempel urat tumit di tulang tumit (kuasa) di (-6,8; 7,4). Kaki celananya mulai z = 20,5."""
    al = rad(38); A = Vector((-6.93, 15.14)); d = rad(6); e1, e2 = Vector((sin(d), cos(d))), Vector((-cos(d), sin(d)))
    R = lambda x, z, y, r: (x * cos(al) + z * sin(al), y, -x * sin(al) + z * cos(al) + 1.6, r)   # telapak yang terangkat, cm
    S = lambda h, b, y, r: (A.x + e1.x * h + e2.x * b, y, A.y + e1.y * h + e2.y * b, r)              # tungkai: h naik, b ke belakang, cm
    def kulit(k, y):
        k *= 2; y *= 2; at = 27 if k else 33
        return [_ruas(_cm(P), m['k']) for P in ([S(at, .3, y, 4.0 - k), S(24, .3, y, 3.7 - k), S(14, .3, y, 3.2 - k), S(6, .2, y, 3.1 - k), S(0, .4, y, 3.3 - k), R(-11.5, 4.2, y, 3.0 - k)], [S(at, 4.0, y, 3.3 - k), S(23, 4.6, y, 3.35 - k), S(17, 4.4, y, 2.7 - k), S(11, 3.7, y, 1.95 - k), S(5, 4.0, y, 1.55 - k), S(1, 5.4, y, 1.75 - k), R(-18.3, 2.2, y, 2.35 - k), R(-17.6, .9, y, 2.45 - k), R(-15.6, .9, y, 2.3 - k)], [S(20, 2.2, y, 2.6 - k), S(10, 2.0, y, 2.3 - k), S(3, 2.6, y, 2.2 - k), S(-1.5, 3.8, y, 2.2 - k)],
            [R(-16.8, 2.4, y, 2.5 - k), R(-13.6, 3.6, y, 3.2 - k), R(-10.0, 3.7, y, 2.85 - k), R(-6.0, 2.0, y, 2.35 - k), R(-2.6, .8, y, 1.95 - k), (0, y, 1.55, 1.62 - k * .8), (2.6, y, 1.32, 1.28 - k * .7), (4.6, y, 1.15, 1.10 - k * .7), (5.7, y, 1.05, .85 - k * .6)], [R(-15.6, 1.0, y, 2.3 - k), R(-12.6, 2.0, y, 2.25 - k), R(-9.0, 2.6, y, 2.2 - k)])] + [bola((r - k) / 2, tuple(v / 2 for v in R(u, v_, y, 0)[:3]), m['k'], seg=32) for u, v_, r in ((-15.6, .95, 2.35), (-17.7, 1.2, 2.5))]
    j = [_ruas(_cm([R(-5.5, 1.6, yy, 1.9), R(-2.2, .4, yy + .3, 1.7), (-.2, yy + .5, 1.35, 1.35), (2.2 - q, yy + .5, 1.15, 1.0), (4.6 - q, yy + .3, 1.0, .85)]), m['k']) for yy, q in ((2.6, .2), (4.6, 1.2))]
    j += [bola(.43, (2.875, 0, .525), m['k'], seg=32)]
    _jendela(kulit(0, 0) + j, kulit, m, .13, .27, (0, -.8, -1.6, -2.4, -3.2))
    t = m['t']; B = lambda r, p, s=(1, 1, 1), a=0: bola(r / 2, tuple(v / 2 for v in p[:3]), t, s, 32, (0, a, 0))
    lebur([_ruas(_cm([S(30, -.1, .2, 2.4), S(26, -.1, .2, 1.7), S(18, -.2, .1, 1.35), S(9, -.2, 0, 1.25), S(4, 0, 0, 1.5), S(1.6, .1, 0, 2.0), S(1.0, .1, 0, 1.9)]), t), B(1.05, S(-.4, .3, -1.9, 0), (1, .8, 1.5))], t, .055, 5, 'tulang kering')
    lebur([_ruas(_cm([S(28, 2.1, 2.6, .8), S(16, 1.9, 2.5, .62), S(5, 1.7, 2.3, .62), S(-1.2, 1.4, 2.2, .95)]), t)], t, .055, 4, 'tulang betis')
    lebur([B(1.95, R(-13.9, 6.0, .1, 0), (1.12, 1, .92), al), B(1.35, R(-11.7, 5.0, -.2, 0), (1.1, 1, 1), al), B(1.3, R(-15.2, 5.0, .2, 0), (1, 1, .8), al)], t, .055, 4, 'tulang loncat')
    def tl(P, v=.045, n='tulang'): P = _cm(P); return lebur([_ruas(P, t), bola(P[0][3] * .98, P[0][:3], t, seg=24), bola(P[-1][3] * .98, P[-1][:3], t, seg=24)], t, v, 3, n)
    lebur([_ruas(_cm([R(-11.9, 2.5, .6, 1.0), R(-13.6, 2.7, .5, 1.30), R(-15.8, 2.4, .4, 1.55), R(-17.3, 2.3, .3, 1.62)]), t), B(1.62, R(-17.35, 2.3, .3, 0), (1, .9, 1.12), al), B(1.15, R(-17.3, 1.1, .3, 0), (1, 1, .9), al), B(1.05, R(-11.8, 2.6, .5, 0), (.9, 1, 1.1), al), B(.9, R(-13.4, 3.9, -.2, 0), (1.1, 1, .7), al)], t, .055, 5, 'tulang tumit')
    lebur([B(1.55, R(-9.75, 4.6, -.3, 0), (.66, 1, 1.05), al)], t, .05, 3, 'navikular'); lebur([B(1.4, R(-7.85, 3.55, -.3, 0), (.88, 1, 1.0), al), B(.8, R(-7.6, 2.4, -.3, 0), (1, 1, 1), al)], t, .05, 3, 'tulang baji')
    tl([R(-6.05, 2.60, -.3, 1.12), R(-5.2, 2.2, -.3, .86), R(-3.4, 1.35, -.3, .70), R(-1.6, .55, -.3, .82), R(-.2, .0, -.3, 1.05)], n='tulang telapak 1'); tl([(1.55, -.3, 1.45, .78), (2.3, -.3, 1.36, .58), (3.05, -.3, 1.28, .66)], .04, 'ruas jari 1'); tl([(4.25, -.3, 1.16, .60), (4.8, -.3, 1.10, .46), (5.2, -.3, 1.06, .44)], .04, 'ruas jari 2')
    [tl([R(-5.6, 1.9 - .3 * q, 1.4 + 1.3 * q, .70), R(-3.2, .9 - .1 * q, 1.4 + 1.3 * q, .52), R(-.8 - .4 * q, .2, 1.4 + 1.3 * q, .68)], n='telapak lain') for q in (0, 1)]
    # otot betis dan urat tumit
    lebur([_ruas(_cm([S(31, 3.4, -.3, 2.6), S(27, 3.9, -.3, 2.75), S(22.5, 4.3, -.3, 2.7), S(17.5, 4.2, -.3, 2.0), S(13.5, 3.85, -.3, 1.15), S(11.2, 3.75, -.3, .55)]), m['o'])], m['o'], .07, 4, 'otot betis'); K = R(-18.75, 1.9, -.3, .42)
    lebur([_ruas(_cm([S(14.5, 3.95, -.75, .95), S(12, 3.8, -.6, .68), S(8, 3.95, -.4, .50), S(4, 4.75, -.4, .50), (K[0] + .45, -.4, K[2] + 1.9, .52), (K[0] + .05, -.4, K[2] + .8, .52), K]), m['u'])], m['u'], .045, 3, 'urat tumit')
    if celana:
        b = mat('celana peraga', AKU['celana'], .85, benjol=.2, frek=14); c0, c1 = S(25.4, 2.1, 0, 0), S(36, 1.7, 0, 0); W = Vector((c1[0] - c0[0], 0, c1[2] - c0[2])) / 2; O = Vector((c0[0], 0, c0[2])) / 2; u = W.normalized(); q = Vector((u.z, 0, -u.x))
        def f(i, j): w = 2 * pi * i; r = 1 + .02 * sin(5 * w + 2) * (1 - j) + .012 * sin(8 * w + 7 * j); return tuple(O + W * j + q * (3.12 + .05 * j) * r * cos(w) + Vector((0, 1, 0)) * 3.0 * r * sin(w))
        lembar(f, 96, 20, b, tebal=.12); pipa([Vector(f(i / 48, 0)) for i in range(48)], .16, b, siklik=True); pipa([Vector(f(i / 48, .085)) for i in range(48)], .05, mat('jahitan celana', '#5a73ad', .8), siklik=True)
def _kepala8(m, rambut=True):
    """Kepala dan leher dari samping, menghadap kanan (1 satuan = 2 cm). Titik nol = sendi antara tengkorak dan tulang leher pertama (tumpu). Titik berat kepala (1,25; 2,5), tempel otot leher belakang di tengkorak (-2,75; .15). Ubun-ubun z = 7,9; kerah baju mulai z = -6,3."""
    t = m['t']; E = lambda c, r, y, k, mm: bola(1, (c[0] / 2, c[1] / 2 + y, c[2] / 2), mm, tuple(max(v - k * 2, .2) / 2 for v in r), 48)
    def kulit(k, y):
        q = 2 * k; Y = 2 * y; mk = m['k']
        return [E((-.5, 0, 7.0), (10.0, 7.9, 8.5), y, k, mk), E((5.6, 0, 6.6), (4.5, 6.2, 4.6), y, k, mk), E((5.8, 0, .4), (4.7, 6.2, 5.2), y, k, mk), E((6.6, 0, -3.6), (3.9, 5.0, 3.5), y, k, mk), E((8.0, 0, -6.2), (2.35, 3.2, 2.0), y, k, mk)] + [_ruas(_cm(P), mk) for P in ([(9.2, Y, 4.6, 1.5 - q), (10.3, Y, 2.0, 1.25 - q), (11.35, Y, .1, 1.25 - q), (10.4, Y, -.7, 1.4 - q)], [(9.2, Y, -2.2, 1.75 - q), (9.3, Y, -3.5, 1.75 - q), (9.0, Y, -4.8, 1.6 - q)],
            [(-1.4, Y, 3.0, 6.0 - q), (-1.5, Y, -2.0, 5.85 - q), (-1.3, Y, -7.0, 5.7 - q), (-1.5, Y, -12.0, 5.95 - q), (-1.6, Y, -15.5 if k else -16.5, 6.1 - q)], [(5.4, Y, -5.6, 2.6 - q), (3.4, Y, -7.6, 2.6 - q), (1.6, Y, -9.6, 3.2 - q)])]
    _jendela(kulit(0, 0) + [bola(.72, (5.12, 0, -.80), m['k']), bola(.80, (4.75, 0, -1.05), m['k'])], kulit, m, .15, .27, (0, -.9, -1.8, -2.7, -3.6, -4.5))
    # tengkorak
    L = lambda r, p, s=(1, 1, 1), rot=0: bola(r / 2, tuple(v / 2 for v in p), t, s, 40, (0, rot, 0)); T = lambda P: _ruas(_cm(P), t)
    a = [E((-.6, 0, 7.2), (8.9, 6.9, 7.2), 0, 0, t), L(4.3, (-5.0, 0, 4.6), (1, 1.2, 1)), L(2.6, (6.5, 0, 6.0), (.9, 1.9, 1)), L(2.6, (4.6, 0, 1.8), (1.2, 1.9, 1.4)), L(2.4, (6.9, 0, -.2), (1, 1.6, 1)), L(1.7, (7.6, 0, -1.6), (1.1, 1.7, .9)), T([(8.2, 0, 6.2, 1.0), (9.1, 0, 4.6, .75), (9.9, 0, 3.3, .45)]), L(1.05, (.0, -2.0, .35), (1.2, 1, .9))]
    a += [L(1.5, (5.7, s * 5.1, 1.0), (1, .7, 1)) for s in (-1,)] + [T([(6.6, -4.7, 1.6, 1.0), (4.8, -5.9, 1.4, .62), (2.4, -6.7, 1.9, .48), (-.2, -6.5, 2.3, .55)]), L(1.35, (-1.5, -5.6, .6), (.9, .8, 1.5), .25), T([(7.9, -3.2, 5.6, .8), (6.5, -5.2, 5.0, .75), (5.6, -5.6, 3.4, .70), (5.6, -5.4, 1.6, .9)])]
    k = lebur(a, t, .085, 6, 'tengkorak'); gl = mat('rongga mata', '#6a4a3c', .9); lubangi(k, [bola(.98, (3.62, -2.35, 1.72), gl, (.86, 1.1, 1.0), 32), bola(.62, (4.95, 0, .55), gl, (.85, 1.6, 1.25), 24), bola(.26, (-.10, -3.35, 1.05), gl, (1, 1.6, 1.1), 20)], gl)
    # rahang bawah dan gigi
    lebur([T([(1.0, -5.5, 1.6, .75), (1.3, -5.5, -.6, .95), (1.5, -5.3, -3.0, 1.05), (2.2, -5.1, -4.5, 1.05), (4.2, -4.4, -5.2, 1.0), (6.6, -3.0, -5.7, 1.05), (8.2, -1.2, -5.8, 1.25), (8.4, 0, -5.8, 1.3)]), T([(2.6, -5.2, -2.6, .9), (3.3, -5.3, -.8, .62), (3.5, -5.3, .8, .40)]), T([(2.4, -4.9, -3.4, .8), (5.0, -3.8, -4.2, .85), (8.0, -1.4, -4.6, .75)])], t, .065, 5, 'rahang bawah')
    gg = mat('gigi', '#ffffff', .3, lapis=.7, pijar=.12)
    for i in range(8): u = i / 7; x, y, w = 8.75 - 4.4 * u ** 1.15, -.6 - 3.3 * u ** .8, .84 + .20 * u; [kubus((w / 2 * .92, .42, h / 2), (x / 2, y / 2 - .12, z / 2), gg, .09, (0, 0, .75 - .35 * u)) for z, h in ((-2.75, 1.15), (-3.95, 1.05))]
    # tulang leher: badan, bantalan, dan taju di belakangnya
    bt = mat('bantalan leher', '#a9cfd8', .5, lapis=.3); V = [(.35, -1.35, .12), (.9, -3.4, .10), (1.05, -5.25, .06), (1.0, -7.1, 0), (.75, -8.95, -.08), (.25, -10.85, -.16), (-.5, -12.8, -.24), (-1.5, -14.8, -.30)]
    for i, (x, z, r) in enumerate(V):
        if i == 0: lebur([T([(1.3, -.4, -1.4, .55), (.2, -1.9, -1.25, .85), (-1.2, -2.2, -1.4, .62), (-2.8, -1.2, -1.9, .55), (-3.7, -.3, -2.1, .62)]), L(.95, (.05, -1.8, -1.2), (1.1, 1, .72))], t, .055, 4, 'tulang leher 1'); continue
        p = [kubus((.92, .95, .60), (x / 2, -.35, z / 2), t, .16, (0, r, 0)), L(.85, (x - 1.55, -1.7, z + .1), (.95, .8, 1.05), r)]; n = (3.4, 2.7, 2.7, 3.0, 3.6, 4.4, 4.6)[i - 1]; p += [T([(x - 1.4, -.9, z, .62), (x - 2.3, -.5, z - .35, .50), (x - 1.2 - n, -.3, z - 1.0, .62 if i in (1, 6) else .48)])]
        if i == 1: p += [T([(x, -.6, z + .2, .75), (x + .05, -.6, z + 1.5, .55), (x + .05, -.6, z + 2.5, .42)])]
        lebur(p, t, .055, 4, 'tulang leher %d' % (i + 1)); x2, z2, r2 = V[i - 1]; (kubus((.84, .86, .24), ((x + x2) / 4, -.32, (z + z2) / 4), bt, .08, (0, (r + r2) / 2, 0)) if i > 1 else None)
    # otot leher belakang, menempel di belakang bawah tengkorak
    lebur([_ruas(_cm([(-5.2, -1.6, .2, .75), (-5.35, -1.6, -1.4, 1.15), (-5.35, -1.5, -4.0, 1.45), (-5.35, -1.4, -7.0, 1.5), (-5.7, -1.3, -10.0, 1.6), (-6.2, -1.2, -13.0, 1.8), (-6.6, -1.2, -15.5, 1.9)]), m['o'])], m['o'], .07, 4, 'otot leher'); lebur([_ruas(_cm([(-5.35, -1.8, .75, .55), (-5.25, -2.0, .1, .72), (-5.3, -2.1, -.9, .70)]), m['u'])], m['u'], .05, 3, 'urat leher')
    if rambut:
        h = mat('rambut peraga', AKU['rambut'], .7, benjol=.5, frek=5, jarak=.05); o = lebur([E((-.75, 0, 7.45), (10.4, 8.4, 8.75), 0, 0, h), E((5.0, 0, 9.6), (4.8, 6.6, 3.8), 0, 0, h), E((-5.7, 0, 3.4), (4.9, 7.4, 4.8), 0, 0, h)], h, .15, 5, 'rambut'); c = lebur([b for y in (0, -.9, -1.8, -2.7, -3.6, -4.5) for b in kulit(-.02, y)] + [kubus((12, 12, 12), (4.7 + 6, 0, 4.9 - 6), h, 0), kubus((8, 12, 8), (.6 + 4, 0, 1.0 - 4), h, 0)], h, .15, 4, 'c'); lubangi(o, [c], h)
    # kerah dan bahu
    b = mat('baju peraga', AKU['baju'], .85, benjol=.2, frek=14); H = _lengkung([(3.10, -6.30), (3.30, -6.55), (3.75, -6.95), (4.45, -7.45), (5.05, -8.05), (5.35, -8.75), (5.42, -9.5)], 5); xb = lambda x, z: z - .13 * x * max(0, 1 + (z + 6.3) / 3.2)
    def f(i, j): w = 2 * pi * i; r, z = H[round(j * (len(H) - 1))]; r *= 1 + .012 * sin(7 * w + 9 * j) * j; x = r * cos(w) * (.98 if cos(w) > 0 else 1.02); return x - .75 - .10 * (r - 3.1), r * sin(w) * 1.15, xb(x, z)
    lembar(f, 96, len(H) - 1, b, tebal=.12); jala('dasar baju', [f(i / 96, 1) for i in range(96)], [tuple(range(96))], b, halus=False); pipa([Vector(f(i / 48, 0)) + Vector((0, 0, .02)) for i in range(48)], .19, b, siklik=True); pipa([Vector(f(i / 48, .14)) for i in range(48)], .045, mat('jahitan baju', '#d9a62a', .8), siklik=True)
def u8_tiga_tubuh():
    """Tiga tuas di tubuh sebagai model peraga: kepala dan leher, kaki yang berjinjit, dan lengan yang menahan bola besi; 36 x 39 satuan. Letak dalam satuan SVG:
    kepala (kiri atas): T sendi tengkorak dan tulang leher (84; 86), B titik berat kepala (96; 62), K tempel otot leher belakang (57; 84). Kaki (kanan atas): T lantai di bawah pangkal jari (278; 178), B sendi pergelangan (250; 116), K tempel urat tumit (222; 117).
    Lengan (bawah): T siku (48; 352), K tempel bisep (63; 350), B pusat bola (178,6; 321), jari-jarinya 17,6. Kosong untuk tulisan: y 182-220 dan kanan lengan (x > 206)."""
    m = _bahan_tubuh(); P = _peta(36, 39, 0)
    induk(_isi(lambda: _kepala8(m)), tuple(P(84, 86)), (0, 0, 0), .97); induk(_isi(lambda: _kaki8(m)), tuple(P(278, 178)), (0, 0, 0), .82)
    induk(_isi(lambda: (_lengan8(3, m, (26, 44, 30)), bola(2.35, (17.6 * cos(rad(3)) - 3.2 * sin(rad(3)), -.1, 17.6 * sin(rad(3)) + 3.2 * cos(rad(3))), mat('bola besi', '#8b95a5', .32, logam=.85, lapis=.2)))), tuple(P(48, 352)), (0, 0, 0), .75)
    _terang(2.6); kamera_datar(39, 0); return dict(tembus=True)
def _ulir_baut(L, r, jarak, dalam, m, keliling=96, puncak=.18, lereng=.26):
    """Batang berulir (ulir kanan) di sepanjang sumbu Z dari z = 0 turun ke -L. Baris jaringnya mengikuti lilitan, jadi puncak ulirnya licin. puncak dan lereng = lebarnya terhadap jarak ulir."""
    T = (0, puncak * .5, puncak, puncak + lereng * .5, puncak + lereng, .5 + (puncak + lereng) / 2, 1 - lereng, 1 - lereng * .5); R = (0, 0, 0, .5, 1, 1, 1, .5); n = len(T); N = round(L / jarak) + 1
    def f(i, j): k = round(j * N * n); q, w = divmod(k, n); z = max(-L, min(0, -(q + T[w] - i) * jarak)); a = 2 * pi * i + pi / 2; e = min(r - dalam * R[w], r - dalam * .9 + dalam * max(0, L + z) / .55); return e * cos(a), e * sin(a), z
    return lembar(f, keliling, N * n, m, sudut=28)
def u8_baut():
    """Dua baut mendatar yang sama besar, 26 x 12 satuan: atas berulir rapat (40 lilitan), bawah berulir renggang (20 lilitan). Letak dalam satuan SVG: sumbunya y = 30 dan 90; ulirnya x = 36 sampai 236 (4 cm, 50 satuan per cm), setebal 30 (y 15-45 dan 75-105); kepalanya x 16-36, y 3-57 dan 63-117."""
    P = _peta(26, 12, 0); b = _besi('#cdd5e0', .27)
    for y, jr in ((30, .5), (90, 1.0)):
        a, e = P(36, y), P(236, y); o = _ulir_baut(20.0, 1.5, jr, .31, b, puncak=.18 if jr < .8 else .16, lereng=.30 if jr < .8 else .24); o.location = tuple(a); o.rotation_euler = (0, -pi / 2, 0); antara((e.x - .5, 0, e.z), (e.x + .34, 0, e.z), 1.19, b, .98, tumpul=.10, seg=64)
        silinder(2.70, 1.9, (a.x - 1.98, 0, a.z), b, .16, (0, pi / 2, 0), 6); antara((a.x - .12, 0, a.z), (a.x + .05, 0, a.z), 2.26, b, tumpul=.03); antara((a.x - 2.10, 0, a.z), (a.x - 1.9, 0, a.z), 1.9, b, 2.16, tumpul=.05)
    _terang(2.7); kamera_datar(26, 0); return dict(tembus=True)
def _pinggir_tangan(k, d, up, lengan, u=2.7, L=1.0, sisi=-1, dekat=.66):
    """Tangan berlengan baju kuning yang menggenggam batang di titik k. d = arah batang, up = arah datangnya tangan (tegak lurus batang); punggung tangannya menghadap kamera."""
    k, up, d = Vector(k), Vector(up).normalized(), Vector(d).normalized(); _tangan8(tuple(k + up * 1.18 * u / 2.7 + Vector((0, -dekat * u / 2.7, 0))), tuple(-up), (0, -1, 0), u, ((8, 90, 66),) * 4, ((.20, .27, -.10), (.34, .30, -.24), (.44, .24, -.36)), tuple(lengan), L, sisi, manset=.34)
def _alat_tang():
    b, g = _besi('#bcc5d2', .30), mat('gagang tang', '#f2b02e', .4, lapis=.6); gl = mat('gerigi tang', '#8b95a4', .45, logam=.7); w = rad(11); X = -3.2; zz = [(-6.5 + .17 * i, .20 if i % 2 else .07) for i in range(19)]
    for t in (1, -1):
        with Kumpul() as k:
            _badan([(x, z * t) for x, z in [(-6.6, .22), (-3.2, .22), (-1.4, .05), (.6, -1.1), (1.9, -1.75), (2.4, -1.05), (1.5, .2), (.5, 1.35), (-1.0, 1.75), (-3.2, 1.45), (-5.2, 1.0), (-6.6, .62)]], .95, b, .12); _badan([(x, z * t) for x, z in zz + [(-3.4, .45), (-6.55, .45)]], .99, gl, .02)
            pipa([(1.3, 0, -.95 * t), (2.6, 0, -1.70 * t), (5.6, 0, -2.35 * t), (9.4, 0, -2.2 * t), (12.0, 0, -1.55 * t)], .52, b); pipa([(3.2, 0, -1.95 * t), (5.8, 0, -2.40 * t), (9.4, 0, -2.25 * t), (12.3, 0, -1.50 * t)], .70, g, ujung=lambda u: 1.0 + .12 * sin(pi * u)); bola(.70, (12.3, 0, -1.50 * t), g, (.6, 1, 1), 28)
        induk(k.isi, (X, -.20 * t, 0), (0, w * t, 0))
    cakram(X, -1.0, 0, .85, .5, b, .10); cakram(X, -1.28, 0, .40, .2, _besi('#8f98a6', .3), .05); kn = mat('mur tang', '#e3b350', .28, logam=.8); lubangi(silinder(1.16, 2.4, (X - 4.75, 1.2, 0), kn, .10, (pi / 2, 0, 0), 6), [silinder(.54, 4, (X - 4.75, 2, 0), None, 0, (pi / 2, 0, 0), 32)], mat('lubang mur', '#6e5520', .6))
def _alat_jungkat():
    pv = (0, 0, -2.9); a = rad(9); z0 = -7.15; pl, tg, kk = mat('papan jungkit', '#2f9a7a', .45, lapis=.5), mat('pegangan jungkit', '#f2b72e', .4, lapis=.6), mat('kaki jungkit', '#d8402f', .4, lapis=.6); kubus((22.4, 5.4, .36), (0, .4, z0 - .18), mat('alas jungkit', '#d9d2c4', .9, benjol=.2, frek=5), .12)
    with Kumpul() as k:
        kubus((21.2, 1.7, .50), (0, 0, .25), pl, .16, seg=4)
        for s in (-1, 1): kubus((2.5, 1.9, .22), (s * 9.0, 0, .56), mat('dudukan jungkit', '#f7e3b0', .6), .08); antara((s * 6.4, 0, .4), (s * 6.4, 0, 2.3), .16, tg); antara((s * 6.4, -1.0, 2.3), (s * 6.4, 1.0, 2.3), .16, tg)
    induk(k.isi, pv, (0, a, 0)); silinder(.55, 2.6, (0, 1.3, pv[2] - .1), _besi('#aab3c0', .3), .08, (pi / 2, 0, 0)); [antara((sx * 2.0, sy * 1.1, z0), (sx * .15, sy * 1.0, pv[2] - .05), .30, kk) for sx in (-1, 1) for sy in (-1, 1)]; antara((-1.2, -1.08, -5.6), (1.2, -1.08, -5.6), .20, kk)
    T = lambda x, z, y=0: (pv[0] + x * cos(a) + z * sin(a), y, pv[2] - x * sin(a) + z * cos(a)); s = 3.15
    for q, w, jj in ((-1, dict(TEMAN, gaya='kuncir'), (.4, .4)), (1, AKU, (0, 0))):
        p = T(q * 9.0, 1.55); g = T(q * 6.4, 2.35); kz = max(z0, p[2] - 4.35); _boneka(p, [(p[0] - q * 1.1, s_ * 1.25, kz) for s_ in ((-1, 1) if q < 0 else (1, -1))], [(g[0], s_ * .78, g[2]) for s_ in ((-1, 1) if q < 0 else (1, -1))], leher=(.10, 1.74), hadap=0 if q < 0 else pi, pandang=(0, -1.5, p[2] + 3.4), s=s, jinjit=jj, siku=((-.5, -.6, -.8), (-.5, .6, -.8)), **w)
def _alat_palu():
    kw = kayu('papan paku', '#e0ad6c', '#b0763e', .6, 'X', .6, .1); z0 = -6.0; kubus((21, 4.6, 2.5), (0, .4, z0 - 1.25), kw, .14); T = Vector((3.0, 0, z0)); w = rad(18); h, c = Vector((sin(w), 0, cos(w))), Vector((-cos(w), 0, sin(w))); E = T + c * 3.75 + h * 1.18; Q = lambda p, q, y=0: tuple(E + c * p + h * q + Vector((0, y, 0))); b = mat('kepala palu', '#8792a3', .30, logam=.85, lapis=.2)
    L = [Q(p, q) for p, q in _lengkung([(1.0, -1.18), (2.6, -1.10), (4.2, -.58), (5.6, .30), (6.5, 1.25)], 6)] + [Q(p, q) for p, q in _lengkung([(6.36, 1.36), (5.2, .86), (3.9, .70), (2.5, .92), (1.0, 1.10)], 6)]
    _badan([(p[0], p[2]) for p in L], 1.5, b, .12); _badan([Q(p, q)[::2] for p, q in ((-1.25, -1.18), (1.25, -1.18), (1.25, 1.12), (-1.25, 1.12))], 1.7, b, .24); antara(Q(-1.1, 0), Q(-2.3, 0), .80, b, .84); antara(Q(-2.2, 0), Q(-3.77, 0), 1.06, b, 1.18, tumpul=.12); gg = kayu('gagang palu', '#e6b87a', '#b57d43', .9, 'Z', .5, .25)
    pipa([Q(0, -.9), Q(0, 1), Q(0, 4.5), Q(0, 8.5), Q(0, 11.8)], .58, gg, ujung=lambda t: 1.0 if t < .3 else .85 + .45 * max(0, t - .3)); antara(Q(0, 5.6), Q(0, 11.9), .70, mat('karet palu', '#2f6f63', .6, benjol=.4, frek=10), .78, tumpul=.24); n = Vector(Q(5.15, .86)); pk = _besi('#c5ccd8', .28); antara((n.x, .0, z0 - .2), (n.x, .0, n.z + .26), .20, pk); cakram_z(n.x, 0, n.z + .30, .66, .22, pk); cakram_z(n.x, 0, z0 + .02, .36, .03, mat('lubang paku', '#8a5a30', .9))
    _pinggir_tangan(Q(0, 8.9), h, Vector((h.z, 0, -h.x)), (1, .1, -.15), 3.2, .95)
def _alat_kemiri():
    b, g = _besi('#bcc5d2', .30), mat('gagang kemiri', '#2f9a7a', .4, lapis=.6); a = rad(8.5); X = -9.6
    for t in (1, -1):
        with Kumpul() as k:
            _badan([(x, z * t) for x, z in _lengkung([(-.6, .1), (1.2, .04), (2.7, .06)], 3)[:-1] + _lengkung([(2.8, .10), (3.4, .62), (4.4, .86), (5.4, .62), (6.0, .10)], 5) + [(8.6, .12), (8.9, 1.05), (6.2, 1.55), (4.4, 1.75), (2.4, 1.50), (.4, 1.05), (-.6, .85)]], 1.5, b, .16); [kubus((.10, 1.55, .16), (4.4 + 1.25 * sin(v), 0, (.86 + .36 - 1.25 * (1 - cos(v)) - .36) * t), mat('gerigi kemiri', '#5d6674', .5, logam=.6), 0) for v in [-.6 + .2 * i for i in range(7)]]
            pipa([(7.6, 0, .58 * t), (11, 0, .98 * t), (15, 0, 1.12 * t), (19.4, 0, .74 * t)], .52, b); pipa([(9.6, 0, .85 * t), (12.5, 0, 1.08 * t), (16, 0, 1.10 * t), (19.7, 0, .72 * t)], .74, g, ujung=lambda u: 1.0 + .10 * sin(pi * u)); bola(.74, (19.7, 0, .72 * t), g, (.6, 1, 1), 28)
        induk(k.isi, (X, 0, 0), (0, -a * t, 0))
    cakram(X, -.95, 0, 1.05, .5, b, .12); cakram(X, -1.25, 0, .46, .2, _besi('#8f98a6', .3), .05); m = mat('kulit kemiri', '#94704e', .85, benjol=1, frek=4, jarak=.12, ragam=.6, gelap='#5a4030', frek2=1.6); bola(1.42, (X + 4.4, -.1, 0), m, (1.0, .98, .94), 48, goyang=.10, frek=2.4); pipa([(X + 3.75, -1.32, .55), (X + 4.1, -1.48, .22), (X + 4.35, -1.50, -.05), (X + 4.75, -1.46, -.25), (X + 5.0, -1.36, -.62)], .06, mat('retak kemiri', '#f4e3bd', .7), jenis='POLY')
def _alat_botol():
    kb = mat('botol hijau', '#2f8f5b', .12, lapis=1); X = -4.6; Z = 1.9; G = _lengkung([(4.35, -10.4), (4.35, -9.6), (3.95, -8.2), (2.85, -6.4), (2.12, -4.6), (1.80, -3.0), (1.70, -2.05)], 6); bubut([(0, -10.4)] + G + [(1.95, -1.95), (1.98, -1.50), (1.72, -1.38), (1.70, -.7), (0, -.7)], kb, (X, 0, Z), seg=96); lembar(lambda i, j: (X + 4.40 * sin((i - .5) * 1.7), -4.40 * cos((i - .5) * 1.7), Z - 10.4 + .85 * j), 24, 2, mat('etiket botol', '#fbf1d6', .8), tebal=.02)
    tp = mat('tutup botol', '#d8402f', .35, logam=.2, lapis=.6); n = 21
    with Kumpul() as k: lembar(lambda i, j: (lambda r, z: (r * cos(2 * pi * i), r * sin(2 * pi * i), z))(*(lambda t: ((1.80 + (.34 + .11 * cos(n * 2 * pi * i)) * t ** 1.3, 1.12 - 1.12 * t) if j > .3 else (1.80 * (j / .3), 1.12 + .08 * (1 - (j / .3) ** 2))))((j - .3) / .7 if j > .3 else 0)), 168, 20, tp, tebal=.09)
    induk(k.isi, (X + .12, 0, Z - 1.06), (0, rad(-7), 0)); b = _besi('#c5cdd9', .30); O = Vector((X + .1, 0, Z + .26)); s = rad(20); d, up = Vector((cos(s), 0, sin(s))), Vector((-sin(s), 0, cos(s))); Q = lambda p, q: tuple(O + d * p + up * q)
    _badan([Q(p, q)[::2] for p, q in _lengkung([(-.55, .30), (-.42, -.02), (.0, -.10), (.6, .02)], 3) + _lengkung([(1.7, .10), (2.25, -.10), (2.36, -.8), (2.22, -1.62)], 4) + [(1.42, -1.66), (1.42, -2.10)] + _lengkung([(2.72, -2.10), (3.12, -1.6), (3.22, -.7), (3.7, -.10), (4.6, .06)], 4) + [(7.4, .06), (7.4, .72)] + _lengkung([(3.4, .78), (.6, .80), (-.35, .62), (-.55, .30)], 4)[:-1]], 1.8, b, .10)
    pipa([Q(p, q) for p, q in ((7.0, .38), (9.5, .46), (12.5, .40), (15.6, .30))], .82, mat('gagang pembuka', '#f2b02e', .4, lapis=.6), ujung=lambda t: .92 + .16 * sin(pi * t)); [bola(.76, Q(p, q), mat('gagang pembuka', '#f2b02e', .4, lapis=.6), (.7, 1, 1), 28, rot=(0, -s, 0)) for p, q in ((7.05, .38), (15.6, .30))]; _pinggir_tangan(Q(13.0, .38), d, -up, (.55, .05, -1), 2.9, .95, 1, .80)
def _alat_potong():
    n0 = set(bpy.data.objects)
    with Kumpul() as k:
        dk, gr, b = mat('meja potong', '#dfe4ea', .6, lapis=.3), mat('garis potong', '#7f8ba0', .7), mat('bilah potong', '#b9c3d1', .42, logam=.75); kubus((20.4, 9.4, .9), (0, 0, -.45), dk, .16); [kubus((.06, 8.6, .02), (-9 + 1.5 * i, 0, .005), gr, 0) for i in range(13)]; [kubus((19.6, .06, .02), (0, -3.6 + 1.5 * i, .005), gr, 0) for i in range(6)]; [kubus((1.6, 1.4, .5), (x, y, -1.1), mat('kaki potong', '#3a404b', .7), .1) for x in (-8.6, 8.6) for y in (-3.6, 3.6)]
        kn = mat('kertas potong', '#ffd45a', .8, pijar=.06); lembar(lambda i, j: (-5.6 + 9.6 * i, -6.7 + 9.6 * j, .10 - .55 * max(0, .20 - j) ** 1.2 * (1 if i < .52 else .2)), 40, 24, kn, tebal=.05); [kubus((8.0, .10, .03), (-.9, -3.2 + 1.1 * i, .15), mat('garis kertas', '#d9a62a', .8), 0) for i in range(5)]
        for q in set(bpy.data.objects) - n0: q.visible_glossy = False
        pt = mat('punggung pisau', '#d8402f', .4, lapis=.6); w = rad(15)
        with Kumpul() as g:
            _badan([(x, z) for x, z in [(-.9, .75), (17.4, .75)] + _lengkung([(17.4, -.35), (13, -1.15), (8, -1.45), (3.5, -1.15), (.6, -.55), (-.9, -.45)], 5)], .16, b, .03); kubus((18.8, .55, .8), (8.4, .12, .72), pt, .12); antara((17.6, 0, .55), (21.0, 0, .55), .62, mat('pegangan potong', '#4d5668', .55, benjol=.3, frek=12), .70, tumpul=.25)
        induk(g.isi, (-9.3, -4.95, .55), (0, -w, 0)); antara((-9.3, -5.5, .62), (-9.3, -4.2, .62), .62, _besi('#8f98a6', .3), tumpul=.08); kubus((1.5, 1.0, 1.2), (-9.3, -4.3, .3), dk, .12)
    induk(k.isi, (-.4, 0, -3.2), (rad(16), 0, 0))
def _alat_sapu():
    z0 = -8.3; kubus((22.6, 5.4, .36), (0, .6, z0 - .18), mat('ubin sapu', '#d9d2c4', .9, benjol=.2, frek=5), .12); A, B = Vector((7.0, 0, 8.6)), Vector((-1.6, 0, -3.5)); d = (B - A).normalized(); up = Vector((-d.z, 0, d.x)); antara(tuple(A), tuple(B), .34, kayu('tongkat sapu', '#e6b87a', '#b57d43', .9, 'Z', .5, .25), tumpul=.12); [antara(tuple(A + d * q), tuple(A + d * (q + .5)), .38, mat('gelang sapu', '#d8402f', .4, lapis=.6), tumpul=.08) for q in (.0, 13.6)]
    m = mat('kepala sapu', '#2f9a7a', .5, lapis=.4); q = Vector((-d.z, 0, d.x)); O = lambda s, t, y=0: tuple(B + d * s + q * t + Vector((0, y, 0))); _badan([O(s, t)[::2] for s, t in ((-.5, -.55), (-.5, .55), (.9, 1.75), (1.6, 1.9), (1.6, -1.9), (.9, -1.75))], 1.5, m, .20)
    r = _acak(5); ij = [mat('ijuk %d' % i, w, .85) for i, w in enumerate(('#6b4a33', '#86603f', '#523826'))]
    for i in range(210): v = r.uniform(-1, 1); y0 = r.uniform(-.62, .62); a = Vector(O(1.4, 1.72 * v, y0)); e = Vector((-5.05 + 2.35 * v * (1 if q.x > 0 else -1) + r.uniform(-.25, .25), y0 * 2.0, z0 + .06)); pipa([tuple(a), tuple(a + d * 1.5), tuple(a + (e - a) * .62 + d * .55), tuple(e)], .055, ij[i % 3], sisi=1)
    for x, y, a, w, u in ((-9.9, -1.3, .35, '#c98a2e', 2.5), (-8.7, .9, 2.0, '#8fae3c', 2.2), (-10.2, 1.0, 2.7, '#b5642a', 2.0)): lembar(lambda i, j, x=x, y=y, a=a, u=u: (lambda p, v: (x + p * cos(a) - v * sin(a), y + p * sin(a) + v * cos(a), z0 + .08 + .55 * (2 * i - 1) ** 2 * sin(pi * j) + .35 * j ** 2))((j - .5) * u, (i - .5) * 1.1 * sin(pi * min(1, .04 + .94 * j)) ** .8), 8, 12, mat('daun ' + w, w, .7), tebal=.05)
    _pinggir_tangan(A + d * 1.7, d, -up if up.x < 0 else up, (1, .1, -.10), 2.8, .85, 1); _pinggir_tangan(A + d * 7.3, d, -up if up.x < 0 else up, (1, .1, .30), 2.8, .95)
def _alat_jepit():
    b, g = _besi('#c5cdd9', .28), mat('bantalan jepit', '#2f9a7a', .5, lapis=.3); J = _lengkung([(-10.2, .34), (-9.4, .62), (-6.5, 1.75), (-2.0, 2.95), (2.5, 3.30), (5.6, 3.00), (7.4, 2.30), (8.6, 1.42), (9.6, 1.30)], 8); n = len(J) - 1; q = lambda s: (lambda u, i: (J[i][0] + (J[min(n, i + 1)][0] - J[i][0]) * (u - i), J[i][1] + (J[min(n, i + 1)][1] - J[i][1]) * (u - i)))(s * n, min(n, int(s * n)))
    for t in (1, -1):
        lembar(lambda i, j: (lambda p, w: (p[0], (j - .5) * w, t * (p[1] - .34 * (2 * j - 1) ** 2 * min(1, i * 6))))(q(i), 1.5 + .9 * max(0, i - .7) / .3), 80, 8, b, tebal=.30); lembar(lambda i, j: (lambda p: (p[0], (j - .5) * 2.1, t * (p[1] + .16)))(q(.36 + .27 * i)), 30, 6, g, tebal=.52); [antara((q(s)[0], -1.02, t * (q(s)[1] + .44)), (q(s)[0], 1.02, t * (q(s)[1] + .44)), .13, mat('rusuk jepit', '#257a61', .5)) for s in [.385 + .031 * i for i in range(8)]]
        [antara((x, -1.15, t * (1.18 + .02 * i)), (x, 1.15, t * (1.18 + .02 * i)), .16, b) for i, x in enumerate((8.7, 9.05, 9.4))]
    antara((-10.3, -.85, 0), (-10.3, .85, 0), .62, b, tumpul=.10); antara((-10.3, -.95, 0), (-10.3, -.80, 0), .28, _besi('#8f98a6', .3), tumpul=.04); m = mat('gorengan', '#e0962f', .75, benjol=1, frek=5, jarak=.10, ragam=.6, gelap='#a65a1c', frek2=1.3); r = _acak(8); X = 8.9
    lebur([bola(1.02, (X + x, y, z), m, seg=24, goyang=.25) for x, y, z in ((0, 0, .1), (-1.0, .4, .25), (1.0, -.3, .15), (.2, .7, -.35), (-.5, -.7, -.2), (1.7, .4, -.2), (-1.7, -.1, -.1), (.7, -.9, .30), (-.2, -.2, .32), (.4, .1, -.36))], m, .12, 1, 'gorengan'); [bola(.10, (X + r.uniform(-1.8, 1.8), -1.72 + r.uniform(-.1, .2), r.uniform(-.7, .75)), mat('daun gorengan', '#4fa53f', .7), (1.7, .5, 1), 10) for _ in range(9)]
def _alat_joran():
    A, B = Vector((9.9, 0, -6.9)), Vector((-8.9, 0, 6.1)); m = mat('bambu joran', '#dcb95c', .45, lapis=.4, ragam=.25, gelap='#b98f3a', frek=4); P = [(9.9, -6.9), (6.6, -4.75), (3.2, -2.35), (-1.0, .85), (-5.0, 4.05), (-7.4, 5.55), (-9.0, 5.85), (-9.7, 5.55)]; J = _lengkung(P, 8); L = len(J) - 1; pipa([(x, 0, z) for x, z in J], .36, m, jenis='POLY', ujung=lambda t: 1.0 - .82 * t); [antara((J[i][0], 0, J[i][1]), (J[i + 1][0], 0, J[i + 1][1]), .36 * (1.0 - .82 * i / L) + .035, mat('ruas joran', '#a87c30', .6), tumpul=.02) for i in range(3, L - 6, 6)]
    e = J[-1]; antara((e[0], 0, e[1]), (e[0], 0, -.55), .055, mat('senar', '#8b98ac', .5)); d = Vector((J[8][0] - J[0][0], 0, J[8][1] - J[0][1])).normalized(); up = Vector((-d.z, 0, d.x)); up = up if up.z > 0 else -up
    with Kumpul() as k: _ikan_joran()
    induk(k.isi, (e[0], 0, -.55), (0, 0, 0)); pt = lambda q: Vector((J[q][0], 0, J[q][1])); _pinggir_tangan(pt(2), d, up, (.62, .1, 1), 2.8, .85, 1); _pinggir_tangan(pt(13), d, up, (.75, .1, 1), 2.8, .95, 1)
def _ikan_joran():
    """Ikan nila yang tergantung di mulutnya; mulut di titik nol, ekor di bawah, sisi badannya menghadap kamera."""
    m, s, p = mat('badan ikan joran', '#e8873a', .35, lapis=.7, ragam=.25, gelap='#c9621f', frek=3), mat('sirip ikan joran', '#d9581f', .5, lapis=.3), mat('perut ikan joran', '#fbe3c0', .4, lapis=.6)
    H = [(0, .12), (-.35, .42), (-.95, .78), (-1.8, 1.08), (-2.8, 1.10), (-3.8, .80), (-4.6, .42), (-5.1, .30)]; H = _lengkung(H, 5); lembar(lambda i, j: (lambda z, r: (r * cos(2 * pi * i) * 1.0, r * sin(2 * pi * i) * .46, z))(*H[round(j * (len(H) - 1))]), 40, len(H) - 1, m); bola(.12, (0, 0, -.02), m, (1, .5, 1), 16)
    profil([(-.30, -4.95), (-1.05, -6.35), (-.55, -6.15), (0, -5.85), (.55, -6.15), (1.05, -6.35), (.30, -4.95)], .12, s, 0, .04); profil([(.85, -1.5), (1.75, -2.2), (1.80, -3.3), (1.15, -4.1), (.75, -3.9)], .10, s, 0, .03); profil([(-.95, -2.9), (-1.55, -3.6), (-1.0, -4.15), (-.65, -4.0)], .10, s, 0, .03); profil([(-.10, -1.75), (.62, -2.5), (.05, -2.95), (-.25, -2.3)], .06, s, -.56, .02); bola(.17, (.20, -.36, -.72), mat('mata ikan putih', '#ffffff', .2, lapis=1), (1, .5, 1), 20); bola(.10, (.20, -.44, -.72), mat('mata ikan', '#17130f', .1, lapis=1), (1, .5, 1), 16); pipa([(-.55, -.42, -1.05), (-.05, -.54, -1.42), (.55, -.42, -1.15)], .035, s)
ALAT9 = ('tang', 'jungkat', 'palu', 'kemiri', 'botol', 'potong', 'sapu', 'jepit', 'joran')
def u8_alat_tuas():
    """Sembilan tuas dari samping, 3 x 3 kotak 24 x 18 satuan (72 x 54). Titik tumpu T, beban B, dan kuasa K dalam satuan SVG di kotaknya (240 x 180), sudah diuji dengan garis bantu:
    tang T(88;91) B(41;91) K(165;56) dan (165;124) | jungkat-jungkit T(120;119) B(32;98) K(210;127) | palu T(150;149) B(73;100) K(148;45)
    pemecah kemiri T(24;91) B(68;90) K(176;60) dan (176;122) | pembuka botol T(74;68) B(96;78) K(197;25) | pemotong kertas T(23;136) B(110;123) K(208;84)
    sapu T(181;18) K(150;65) B(69;172) | penjepit gorengan T(17;90) K(136;57) dan (136;124) B(210;90) | joran T(213;150) K(167;118) B(23;34)"""
    m = rad(6)
    for i, n in enumerate(ALAT9): induk(_isi(globals()['_alat_' + n]), (-24 + 24 * (i % 3), 0, (18 - 18 * (i // 3)) / cos(m)))
    _terang(2.6); kamera_datar(72, 6); return dict(tembus=True)
def u8_rumah_potong(pot=False):
    """Rumah dua lantai yang dibelah, 36 x 24,6 satuan; 1 m = 40 satuan SVG. Letak dalam satuan SVG (kedalaman 0):
    tanah y = 228, lantai atas y = 108 (3 m), meja y = 76 (0,8 m di atas lantai atas), papan rak dinding y = 44 (1,6 m di atas lantai atas).
    Tempat pot: tanah x = 300, lantai atas x = 196, meja x = 130, rak x = 50. Rumahnya x 8-236; di kanannya tembus sampai y = 228.
    pot = True: pot setinggi 30 satuan (0,75 m) ada di meja, untuk latar acuan.svg."""
    P = _peta(36, 24.6); X = lambda x: x / 10 - 18; Z = lambda y: P(0, y)[2]; pl, bt, kp, kc = mat('potongan rumah', '#a9826a', .85, benjol=.2, frek=8), mat('beton rumah', '#f3eee2', .75, benjol=.12, frek=8), mat('kusen rumah', '#ffffff', .5, lapis=.3), mat('kaca rumah', '#a9dcf5', .1, lapis=.8, pijar=.25)
    ka, kb, kd = mat('tembok atas', '#c4e8f7', .9, benjol=.08, frek=10, pijar=.24), mat('tembok bawah', '#ffe6ae', .9, benjol=.08, frek=10, pijar=.22), mat('lis rumah', '#fffaf0', .6)
    def balok(x0, x1, y0, y1, m, d0=-1.6, d1=1.9, t=.04): return kubus((X(x1) - X(x0), d1 - d0, Z(y0) - Z(y1)), ((X(x0) + X(x1)) / 2, (d0 + d1) / 2, (Z(y0) + Z(y1)) / 2), m, t)
    balok(14, 230, -10, 110, ka, 1.9, 2.1, 0); balok(14, 230, 110, 230, kb, 1.9, 2.1, 0); [balok(16, 228, y - 4, y, kd, 1.82, 1.95, .01) for y in (108, 228)]
    balok(8, 16, -10, 232, pl); balok(228, 236, -10, 232, pl); lt = kayu('lantai rumah', '#c98d55', '#a06a38', .7, 'X', .55, .1); balok(16, 228, 112, 118, pl); balok(15.5, 228.5, 108, 112.5, lt, -1.66, 1.9, .03); balok(15.5, 228.5, 228, 231, lt, -1.66, 1.9, .03); balok(16, 228, -10, 5, bt)
    # tanah dan rumput halaman
    balok(-4, 364, 235, 250, mat('tanah rumah', '#a8744a', .95, benjol=.6, frek=5, ragam=.4, gelap='#865632'), -2.4, 2.6, .05); balok(0, 236, 230.6, 236, bt, -2.0, 2.6, .05); rp = mat('rumput rumah', '#6dbb3f', .9, benjol=.8, frek=9, jarak=.08, ragam=.35, gelap='#4c9430', frek2=1.2); balok(236, 364, 228, 236, rp, -2.4, 2.6, .10); r = _acak(4)
    for i in range(130): x = r.uniform(238, 360); y = r.choice((r.uniform(1.6, 2.5), r.uniform(-2.35, -1.9))); h = r.uniform(.22, .5) if y > 0 else r.uniform(.12, .22); antara((X(x), y, Z(228.6)), (X(x) + r.uniform(-.14, .14), y, Z(228.6) + h), .05, rp, .012, seg=6)
    # atap yang tampak ujungnya
    g, ks = mat('genting rumah', '#d8543a', .7, benjol=.2, frek=8), kayu('kasau rumah', '#c98d55', '#8f5c30', .7, 'X', .55, .1); A, B = Vector((X(226), 0, Z(-6))), Vector((X(268), 0, Z(19))); d = (B - A).normalized(); u = Vector((-d.z, 0, d.x)); L = (B - A).length
    for y in (-1.5, .1, 1.7): o = kubus((L, .34, .42), tuple((A + B) / 2 + Vector((0, y, 0))), ks, .04, (0, math.asin(-d.z), 0))
    kubus((L + .1, 4.6, .12), tuple((A + B) / 2 + u * .27 + Vector((0, .1, 0))), ks, .03, (0, math.asin(-d.z), 0)); k = (L + .5) / 4
    for i in range(4): c = A + d * (k * (i + .5) + .05) + u * .50; [antara(tuple(c - d * k * .56 + Vector((0, -2.05 + .54 * j, 0)) - u * .06), tuple(c + d * k * .56 + Vector((0, -2.05 + .54 * j, 0)) + u * .10), .25, g, .29, seg=20, tumpul=.05) for j in range(9)]
    # lantai atas: meja, rak, jendela, karpet
    ky = kayu('mebel rumah', '#d99a58', '#a9682f', .8, 'X', .5, .25); balok(103, 157, 76, 80, ky, -1.15, 1.25, .08); [balok(x - 2, x + 2, 80, 108, ky, d, d + .42, .05) for x in (108, 152) for d in (-1.0, .7)]; balok(108, 152, 81, 87, ky, -.85, -.65, .03)
    balok(32, 82, 44, 47.5, ky, .15, 1.9, .06); [balok(x - 1.2, x + 1.2, 47, 56, ky, .9, 1.9, .03) for x in (39, 75)]
    for x, w, h, c in ((70.4, 4.4, 17, '#d8402f'), (74.6, 3.4, 19, '#2f7fd1'), (78.2, 3.4, 15, '#3fa066')): balok(x - w / 2, x + w / 2, 44 - h, 44, mat('buku ' + c, c, .6), .55, 1.7, .04)
    balok(168, 218, 26, 71, kp, 1.74, 1.95, .02); [balok(x, x + 22, 29, 68, kc, 1.68, 1.9, .01) for x in (170.5, 193.5)]; balok(165, 221, 71, 74, kp, 1.4, 1.95, .02)
    for a, b in ((161, 175), (211, 225)): lembar(lambda i, j, a=a, b=b: (X(a + (b - a) * i), 1.12 + .13 * sin(i * 6 * pi), Z(22 + 55 * j)), 48, 2, mat('tirai rumah', '#ffd15a', .85, pijar=.05), tebal=.06)
    antara((X(158), 1.12, Z(21)), (X(228), 1.12, Z(21)), .10, mat('batang tirai', '#8a5a35', .5)); lembar(lambda i, j: (X(168 + 56 * i), -1.45 + 2.9 * j, Z(108) + .05), 2, 2, mat('karpet atas', '#ee8a6a', .95, benjol=.5, frek=20), tebal=.06)
    # lantai bawah: sofa, jendela, pintu, lampu
    sf, bs = mat('sofa rumah', '#2f9a8a', .9, benjol=.5, frek=18), mat('bantal rumah', '#ffc23d', .85, benjol=.4, frek=18); balok(34, 112, 178, 214, sf, .6, 1.5, .35); balok(34, 112, 204, 222, sf, -1.2, 1.2, .25); [balok(x, x + 13, 192, 222, sf, -1.35, 1.4, .35) for x in (28, 105)]; [balok(x, x + 31, 198, 206, sf, -1.25, .75, .25) for x in (41.5, 73.5)]; [antara((X(x), y, Z(221.5)), (X(x), y, Z(228)), .16, ky) for x in (36, 110) for y in (-1.0, 1.0)]
    for x, a in ((50, .25), (97, -.25)): kubus((1.45, .55, 1.35), (X(x), .35, Z(190)), bs, .26, (-.25, a, 0))
    pt = kayu('pintu rumah', '#b06a3c', '#7d4726', 1, 'Z', .45, .3); balok(176.4, 213.6, 143, 228, kp, 1.78, 1.95, .02); balok(179, 211, 146, 228, pt, 1.70, 1.9, .02); [balok(x, x + 11, y, y + 27, mat('panel pintu', '#9c5a30', .7), 1.62, 1.8, .05) for x in (182.5, 196.5) for y in (152, 187)]; bola(.17, (X(206.5), 1.52, Z(184)), mat('gagang pintu rumah', '#e8c24a', .3, logam=.8), seg=20)
    balok(122, 166, 148, 188, kp, 1.74, 1.95, .02); [balok(x, x + 19, 151, 185, kc, 1.68, 1.9, .01) for x in (124.5, 144.5)]; balok(119, 169, 188, 191, kp, 1.4, 1.95, .02); balok(48, 96, 138, 168, ky, 1.76, 1.92, .03); balok(51, 93, 141, 165, mat('lukisan langit', '#8fd0f0', .7), 1.70, 1.86, .01)
    profil([(X(51), Z(165)), (X(64), Z(149)), (X(70), Z(156)), (X(79), Z(145)), (X(93), Z(161)), (X(93), Z(165))], .06, mat('lukisan gunung', '#4d9a5a', .8), 1.68, 0); cakram(X(57), 1.66, Z(148), .33, .06, mat('lukisan matahari', '#ffd23f', .6), 0)
    antara((X(115), 0, Z(118)), (X(115), 0, Z(133)), .05, mat('kabel lampu', '#3a404b', .6)); bubut([(.22, .95), (.34, .85), (1.15, .05), (1.20, -.05), (1.08, -.02), (.30, .72), (0, .74)], mat('kap lampu', '#d8402f', .5, lapis=.5), (X(115), 0, Z(142)), seg=48); bola(.36, (X(115), 0, Z(142) + .06), mat('bohlam rumah', '#fff3c4', .3, pijar=2.2), seg=24)
    if pot: induk(_isi(lambda: _pot_bunga(3.0)), (X(130), 0, Z(76)))
    _terang(2.6); kamera_datar(36, 4); return dict(tembus=True)
def u8_rumah_pot(): return u8_rumah_potong(True)
