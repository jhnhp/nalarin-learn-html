"""Gambar untuk IPA 3 Kelas 8, Usaha, Energi, dan Pesawat Sederhana. Awalan u8s_ untuk pembuka dan cerita, u8_ untuk benda alat dan diagram.
Tokohnya dari _boneka: remaja berbaju kuning (AKU) dan temannya berbaju merah bata (TEMAN). Orang setinggi 1,5 m = 2,8 satuan. Kendaraan dibuat dalam meter, lalu dikalikan U."""
import math
from kit import *
from adegan_fisika import pohon, cemara, rumah
from adegan_gerak import kapsul, profil, cakram
from adegan_gelombang8 import _cerah
from adegan_campuran8 import _acak, _butiran, _lengkung, _besi
from adegan_tatasurya7 import _pisang, _kelapa

U = 1.7   # satuan per meter untuk kendaraan
AKU, TEMAN = dict(baju='#f8c93a', celana='#33456e', kulit='#c98d62', rambut='#2a1d18'), dict(baju='#bf4a30', celana='#4b4a45', kulit='#b97b52', rambut='#17130f')

# ---------- tokoh ----------
def _tekuk(p, q, a, b, arah):
    """Letak siku atau lutut di antara p dan q untuk dua ruas sepanjang a dan b, menonjol ke `arah`. Ruasnya memanjang sedikit kalau tidak sampai."""
    p, q, t = Vector(p), Vector(q), Vector(arah); d = q - p; L = max(d.length, .05); k = max(1, L / (a + b) * 1.001); a, b = a * k, b * k; u = d / L; n = t - u * t.dot(u); n = n.normalized() if n.length > 1e-4 else Vector((0, 0, 1))
    x = max(-a, min(a, (a * a - b * b + L * L) / (2 * L))); return p + u * x + n * max(a * a - x * x, 0) ** .5
def _boneka(pinggul, kaki, tangan=(None, None), leher=(.03, 1.75), hadap=0, pandang=None, s=1, baju='#f8c93a', celana='#33456e', kulit='#c98d62', rambut='#2a1d18', sepatu='#f2f2ee', gaya='pendek', lengan=1,
            siku=((-.5, -.3, -1), (-.5, .3, -1)), lutut=((1, 0, .1), (1, 0, .1)), jinjit=(0, 0), maju=.07, tas=None, topi=None, rok=None, jas=None):
    """Tokoh mainan sebentuk orang(), tetapi tangan dan kakinya ditaruh di titik dunia (x, y, z); siku dan lututnya dihitung. Indeks 0 = kanan tokoh, 1 = kirinya.
    pinggul: tengah panggul, 1,33 s di atas telapak kalau berdiri tegak. kaki: titik lantai di bawah mata kaki. hadap: 0 ke kanan gambar, pi ke kiri, -pi/2 ke kamera.
    leher: (maju, naik) dari panggul dalam satuan orang(). pandang: titik dunia yang dilihat. lengan < 1: lengan baju pendek. jinjit: tumit terangkat (radian)."""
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
            F = L(kaki[i]) + Vector((0, 0, .294)); H = Vector((0, .24 * y, 0)); l = _tekuk(H, F, 1.17, 1.17, lutut[i]); a = jinjit[i]; kapsul(H, l, .30, c, .25); kapsul(l, F, .25, c, .19); bola(.27, F + Vector((.15 * cos(a) - .1 * sin(a), 0, -.15 * sin(a) - .1 * cos(a))), t, (1.55, .85, .72), rot=(0, a, 0))
            S = Vector((lx * .9, .44 * y, lz * .86)); G = L(tangan[i]) if tangan[i] else S + Vector((.1, .12 * y, -1.42)); e = _tekuk(S, G, .74, .86, siku[i]); o = S + (e - S) * lengan
            kapsul(S, o, .215, b, .18 + .03 * (1 - lengan)); (kapsul(o, e, .165, k, .15) if lengan < 1 else None); kapsul(e, G, .15, k, .13); bola(.18, G, k)
        if rok:
            z0, z1 = .28, min(L(kaki[0]).z, L(kaki[1]).z) + .22; pusat = (L(kaki[0]) + L(kaki[1])) / 2; km = mat('rok ' + rok, rok, .85, benjol=.2, frek=14, ragam=.25)
            lembar(lambda i, j: ((.45 + .17 * j) * cos(2 * pi * i) * (1 + .03 * j * sin(18 * pi * i)) + pusat.x * j, (.47 + .11 * j) * sin(2 * pi * i) * (1 + .03 * j * sin(18 * pi * i)) + pusat.y * j, z0 + (z1 - z0) * j), 72, 12, km, tebal=.03)
        if jas:
            z0, z1 = .35, jas[1]; km = mat('jas ' + jas[0], jas[0], .8, benjol=.2, frek=16)
            lembar(lambda i, j: ((.47 + .22 * j) * cos(.45 + (2 * pi - .9) * i) - .10 * j, (.47 + .16 * j) * sin(.45 + (2 * pi - .9) * i), z0 + (z1 - z0) * j), 60, 12, km, tebal=.05)
        if tas:
            h = lz * .5; kt, kg = mat('tas ' + tas, tas, .8, benjol=.3, frek=26), mat('tas tua ' + tas, campur(tas, '#000000', .3), .8, benjol=.3, frek=26); d = -math.atan2(lx, lz)
            kubus((.56, .92, 1.18), B(-.70, 0, h), kt, .2, (0, -d, 0), 5); kubus((.2, .66, .5), B(-1.02, 0, h - .24), kg, .09, (0, -d, 0), 4); [pipa([B(-.44, y * .3, h + .5), B(-.1, y * .3, lz * .9 + .44), B(.36, y * .32, lz * .78), B(.5, y * .34, lz * .5), B(.3, y * .44, lz * .22), B(-.4, y * .4, h - .45)], .06, kg) for y in (-1, 1)]
        if topi == 'caping': bubut([(1.3, 0), (.8, .27), (.42, .5), (.16, .72), (0, .8), (0, .74), (.15, .66), (.4, .45), (.8, .21), (1.28, -.04), (1.3, 0)], mat('caping', '#dcb86a', .85, benjol=.7, frek=22, ragam=.35, gelap='#b98f45'), T(-.04, 0, .3), rot=ke_atas)
        if topi and topi[0] == 'm':
            hp = mat('helm ' + topi, topi[1:], .2, lapis=1); bola(.76, T(-.06, 0, .06), hp, (1.04, .98, 1)); bola(.60, T(.22, 0, -.26), hp, (1, 1, .72)); W = lambda i, j: (2.5 * (i - .5), -.20 + .62 * j)
            lembar(lambda i, j: tuple(T(-.06 + .83 * cos(W(i, j)[1]) * cos(W(i, j)[0]), .80 * cos(W(i, j)[1]) * sin(W(i, j)[0]), .06 + .79 * sin(W(i, j)[1]))), 24, 10, mat('kaca helm', '#1a2130', .06, lapis=1), tebal=.03); [pipa([tuple(T(-.06 + .80 * cos(a), y, .06 + .77 * sin(a))) for a in [.7 + 2.0 * i / 10 for i in range(11)]], .045, mat('garis helm', '#d8322a', .3, lapis=.6)) for y in (-.12, .12)]
        if topi and topi[0] == '#':
            h = mat('helm ' + topi, topi, .25, lapis=1); d = mat('lubang helm', '#1e222b', .6); bola(.72, T(-.08, 0, .20), h, (1.08, .96, .84), rot=ke_atas); [antara(T(-.52 + .1 * abs(y), y * .2, .76 - .05 * abs(y)), T(.18, y * .2, .84 - .05 * abs(y)), .05, d, .035) for y in (-1.6, 0, 1.6)]; kubus((.34, .8, .07), T(.62, 0, .34), d, .03, ke_atas); [antara(T(.0, y * .6, .1), T(.12, y * .34, -.52), .025, d) for y in (-1, 1)]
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
def _motor(cat='#d8322a', roda=True, tegak=False):
    """Motor bebek tanpa pengendara, panjang 1,9 m. Roda berjari-jari 0,29 di x = -0,62 dan 0,62; jok setinggi 0,78 di x = -0,35; gagang setir (0,34; ±0,28; 1,0); pijakan kaki (0,02; ±0,2; 0,3)."""
    c, d, e, l = mat('cat motor ' + cat, cat, .25, lapis=1), mat('plastik motor', '#25272e', .55), mat('mesin', '#6d727d', .4, logam=.8), _besi('#d5dae2', .2)
    if roda: [_roda(x, 0, .29, .29, .1, '#d9dde4', 5) for x in (-.62, .62)]
    for s in (-1, 1): antara((.62, s * .075, .29), (.40, s * .075, .93), .024, l); antara((.56, s * .075, .47), (.42, s * .075, .87), .034, d); antara((-.02, s * .07, .36), (-.62, s * .085, .29), .026, d); antara((-.50, s * .1, .36), (-.44, s * .1, .66), .028, l); cakram(.62, s * .02, .29, .04, .2, e); cakram(-.62, s * .02, .29, .05, .24, e)
    _badan([(.62 + .335 * cos(a), .29 + .335 * sin(a)) for a in [rad(18 + 150 * i / 16) for i in range(17)]] + [(.62 + .305 * cos(a), .29 + .305 * sin(a)) for a in [rad(168 - 150 * i / 16) for i in range(17)]], .13, c, .02)
    _badan(_lengkung([(.50, 1.0), (.505, .88), (.44, .70), (.36, .50), (.24, .34), (.17, .36), (.22, .52), (.29, .72), (.33, .92), (.40, 1.03), (.50, 1.0)], 4)[:-1], .30, c, .05, lambda x, z: 1 - .35 * max(0, (.62 - z) / .3)); _badan(_lengkung([(.33, 1.0), (.38, 1.09), (.47, 1.08), (.53, .97), (.50, .87), (.40, .86), (.33, 1.0)], 4)[:-1], .26, c, .06)
    _badan(_lengkung([(.26, .44), (.05, .46), (-.02, .60), (-.08, .70), (-.45, .725), (-.80, .78), (-.98, .84), (-.90, .72), (-.66, .60), (-.36, .52), (-.18, .40), (.05, .34), (.22, .36), (.26, .44)], 4)[:-1], .23, c, .05); _badan(_lengkung([(.0, .70), (-.03, .765), (-.2, .765), (-.36, .775), (-.5, .81), (-.78, .845), (-.86, .81), (-.6, .74), (-.3, .70), (0, .70)], 4)[:-1], .25, mat('jok', '#1f2127', .65, benjol=.2, frek=30), .045)
    kubus((.30, .2, .20), (-.02, 0, .33), e, .05); silinder(.095, .22, (.14, 0, .33), e, .02, (0, pi / 2 - .12, 0)); [silinder(.115, .02, (.10 + .045 * i, 0, .33), e, .005, (0, pi / 2 - .12, 0)) for i in range(5)]; cakram(-.05, -.09, .32, .10, .08, l)
    pipa([(.2, -.08, .28), (.14, -.13, .2), (-.1, -.14, .19), (-.34, -.145, .24)], .022, l); kapsul((-.36, -.15, .25), (-.88, -.16, .36), .05, l, .062); kubus((.3, .02, .07), (-.62, -.215, .32), d, .01, (0, .21, 0)); [antara((.02, 0, .29), (.02, s * .25, .29), .022, d) for s in (-1, 1)]
    antara((.36, -.24, 1.0), (.36, .24, 1.0), .02, d); [(antara((.36, s * .2, 1.0), (.34, s * .35, 1.0), .028, d), pipa([(.38, s * .2, 1.02), (.37, s * .27, 1.12), (.36, s * .3, 1.22)], .009, d), bola(.07, (.355, s * .31, 1.25), d, (.35, 1.15, .8), 24), bola(.035, (.52, s * .1, .90), mat('sein', '#f3a52c', .2, lapis=1), (.8, 1, .8), 20)) for s in (-1, 1)]
    bola(.085, (.485, 0, 1.0), mat('lampu putih', '#fff6da', .1, lapis=1, pijar=.8), (.6, 1.15, .85), 32); kubus((.05, .15, .07), (-.955, 0, .80), mat('lampu merah', '#d8261c', .15, lapis=1, pijar=.35), .02); _badan([(-.72, .64), (-.98, .60), (-1.02, .44), (-.99, .44), (-.95, .57), (-.7, .60)], .12, d, .01); kubus((.015, .2, .1), (-1.02, 0, .53), mat('pelat motor', '#f1f1ec', .6), .005, (0, -.2, 0))
    if tegak: pipa([(-.06, .1, .28), (-.12, .22, .12), (-.14, .30, .01)], .016, d)
def _pengendara(T, s=1, **w):
    """Tokoh yang duduk di motor; T dari _tempat."""
    j = T(-.36, 0, .78); return _boneka((j[0], j[1], j[2] + .17 * s), [T(.0, -.21, .31), T(.0, .21, .31)], [T(.345, -.29, 1.02), T(.345, .29, 1.02)], leher=(.42, 1.68), s=s, siku=((-.6, -.8, -.6), (-.6, .8, -.6)), **w)

# ---------- pemandangan ----------
def _awan(x, y, z, s=1, benih=1):
    """Awan gembul dari bola-bola putih; lebarnya kira-kira 5 s."""
    m = mat('awan', '#ffffff', 1, pijar=.32); a = _acak(benih); [bola(r * s, (x + dx * s + a.uniform(-.2, .2) * s, y + a.uniform(-.5, .5) * s, z + r * .55 * s), m, (1, .8, .82), 28, goyang=.1) for dx, r in ((-2.0, .55), (-1.2, .85), (-.3, 1.15), (.7, 1.0), (1.5, .7), (2.2, .45))]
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
