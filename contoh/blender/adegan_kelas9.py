"""Ilustrasi bab Kelas 9. Jalankan dari folder contoh/:
   uv run --python 3.11 --with bpy==4.5.10 python blender/adegan_kelas9.py -- k9_warung 1200 675 64 /tmp/k9_warung.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from kit import *
import kit

def _meja():
    m = kayu('meja', '#b98753', '#7d5230', 1.0, 'X', .55, .15)
    for i in range(10): kubus((9, .56, .1), (0, -2.2 + i * .57, -.05), m, .02)

def k9_warung():
    """Segelas jus jeruk, sepiring roti, dan uang logam."""
    _meja(); layar('#2f8f8a', 14, 3.6, 9, .6, -1)
    o = wadah(.36, 1.0, .025, kaca('gelas', '#f6fdff'), (-1.15, .1, 0)); tanpa_bayang(o)
    j = bubut([(0, .03), (.325, .03), (.334, .06), (.334, .80), (0, .80)], mat('jus', '#ff9a1f', .15, sss=.4), (-1.15, .1, 0)); tanpa_bayang(j)
    antara((-1.2, .1, .1), (-.92, .22, 1.42), .035, mat('sedotan', '#e8443a', .4)); kl = mat('kulit', '#f08a1c', .5, benjol=.3, frek=40, jarak=.01); dg = mat('daging', '#ffb84a', .35, sss=.3)
    silinder(.27, .05, (-1.42, .02, .86), kl, .015, (pi / 2, .2, .2)); silinder(.235, .056, (-1.42, .017, .86), dg, .01, (pi / 2, .2, .2))
    bola(.27, (-1.95, .45, .27), kl, (1, 1, .95), goyang=.03); bola(.25, (-2.3, .05, .25), kl, (1, 1, .95), goyang=.03)
    bubut([(0, 0), (.6, 0), (.95, .10), (1.0, .13), (.96, .14), (.6, .045), (0, .045)], mat('piring', '#f7f4ee', .25, lapis=.5), (.65, .15, 0))
    wj = mat('wijen', '#f6e6bf', .5); rt = mat('roti', '#cf8433', .5, lapis=.12, ragam=.7, gelap='#a85c1c', benjol=.12, frek=9)
    for x, y, z, r in ((.33, .32, .05, .3), (1.0, .32, .05, -.4), (.66, -.12, .05, .1), (.67, .22, .36, .8)):
        bola(.36, (x, y, z + .19), rt, (1.12, .9, .62), rot=(0, 0, r), goyang=.02, frek=1.4)
        for _ in range(34):   # wijen di punggung roti
            q, t = random.uniform(0, 2 * pi), random.uniform(.0, .95); d = Vector((sin(t) * cos(q) * .403, sin(t) * sin(q) * .324, cos(t) * .223)); bola(.017, tuple(Vector((x, y, z + .19)) + Matrix.Rotation(r, 3, 'Z') @ d), wj, (1.5, .8, .5), 10, (0, 0, random.uniform(0, 3)))
    lg = mat('logam', '#d3d6db', .25, logam=1); em = mat('emas', '#d9b45a', .28, logam=1)
    for x, y, n, m in ((-.32, -.75, 4, lg), (.02, -.9, 2, em), (-.62, -.95, 1, em), (.34, -.8, 1, lg)):
        for i in range(n): silinder(.125, .024, (x + random.uniform(-.012, .012), y, i * .025), m, .006)
    langit([(-1, '#6a5a4a'), (0, '#ffeed6'), (1, '#eaf6ff')], .65); lampu((-3.4, -3, 4.6), 330, 1.8, '#fff0d6', (0, 0, .4)); lampu((3.6, -2.6, 3), 110, 2.4, '#d6e6ff', (0, 0, .4)); lampu((.4, 2.8, 4), 150, 1.6, '#ffffff', (0, 0, .4))
    kamera((-.1, -5.6, 2.7), (-.25, .0, .48), 52, 8, (-.2, -.3, .4)); return dict(terang=.1)

def k9_timbangan():
    """Timbangan dua lengan: melon dan tiga jeruk di kiri, anak timbangan di kanan."""
    _meja(); layar('#5a6fb5', 14, 3.8, 9, .6, -1); kn = mat('kuningan', '#d6a748', .25, logam=1); hj = mat('dasar', '#2f3d55', .4, lapis=.4)
    silinder(.62, .12, (0, .3, 0), hj, .03); antara((0, .3, .1), (0, .3, 2.1), .055, kn, .04); bola(.1, (0, .3, 2.15), kn); antara((-1.5, .3, 2.0), (1.5, .3, 2.0), .04, kn); bola(.06, (-1.5, .3, 2.0), kn); bola(.06, (1.5, .3, 2.0), kn)
    for s in (-1, 1):
        for a in range(3): q = 2 * pi * a / 3 + pi / 2; antara((s * 1.5, .3, 1.98), (s * 1.5 + .8 * cos(q), .3 + .8 * sin(q), .62), .010, kn, tumpul=.001)
        bubut([(0, .5), (.6, .52), (.84, .62), (.86, .64), (.82, .64), (.6, .555), (0, .535)], kn, (s * 1.5, .3, 0))
    ml = mat('melon', '#a9c77a', .6, ragam=.5, gelap='#dfe3b4', frek2=9, benjol=.5, frek=16, jarak=.02); bola(.40, (-1.62, .48, .97), ml, (1, 1, .97)); antara((-1.62, .48, 1.34), (-1.58, .46, 1.5), .025, mat('tangkai', '#6f8a3c', .6))
    kl = mat('kulit', '#f08a1c', .45, benjol=.3, frek=40, jarak=.008)
    for x, y in ((-1.85, -.04), (-1.48, -.10), (-1.13, .10)): bola(.175, (x, y, .74), kl, (1, 1, .94), goyang=.03)
    bj = mat('baja', '#aeb4bd', .3, logam=1)
    for x, y, r, h in ((1.35, .4, .25, .52), (1.78, .22, .18, .36)): silinder(r, h, (x, y, .56), bj, .03); antara((x, y, .56 + h), (x, y, .56 + h + .1), r * .3, bj); bola(r * .45, (x, y, .56 + h + .15), bj)
    langit([(-1, '#4a4a5a'), (0, '#fff0dc'), (1, '#eaf2ff')], .7); lampu((-3.4, -3.2, 4.6), 360, 1.8, '#fff0d6', (0, 0, .8)); lampu((3.8, -2.6, 3), 130, 2.4, '#d6e6ff', (0, 0, .8)); lampu((.4, 2.8, 4), 150, 1.6, '#ffffff', (0, 0, .8))
    kamera((.2, -6.6, 2.2), (0, .15, 1.02), 50, 11, (0, 0, .9)); return dict(terang=.1)

def _perahu(x, y, rot, L, W, w, bangku):
    n, k = 28, 10; f = lambda u: (1 - abs(2 * u - 1) ** 2.6) ** .7 if 0 < u < 1 else 0
    def badan(u, v): a = (v - .5) * pi; lb = W / 2 * f(u) + .01; naik = .22 * abs(2 * u - 1) ** 3; return ((u - .5) * L, sin(a) * lb, .42 - .40 * cos(a) * (.35 + .65 * f(u)) + naik)
    with Kumpul() as g:
        lembar(badan, n, k, mat('lambung', w, .4, lapis=.3, ragam=.25), tebal=.05)
        for s in (0, 1): pipa([badan(i / 24, s) for i in range(25)], .035, mat('tepi', '#f6ead2', .5))
        for i in range(bangku): u = (i + 1) / (bangku + 1); kubus((.22, W * f(u) * .92, .05), ((u - .5) * L, 0, .30), kayu('bangku', '#c8965c', '#8d6035', 1, 'Y'), .01)
    induk(g.isi, (x, y, .0), (0, 0, rot))

def k9_perahu():
    """Perahu kecil dan besar di danau saat pagi."""
    air = lambda x, y: .02 * noise.noise(Vector((x * .8, y * 1.6, 0))) + .008 * noise.noise(Vector((x * 3, y * 5, 2)))
    lembar(lambda u, v: ((u - .5) * 90, -6 + v ** 2 * 90, air((u - .5) * 90, -6 + v ** 2 * 90)), 260, 260, mat('air', '#2f7f98', .08, lapis=.3))
    for x, y, r, L, W, w, b in ((-2.7, .6, .35, 2.5, 1.05, '#2f6fc4', 2), (.1, -.4, .22, 3.7, 1.35, '#e07a2a', 3), (3.1, 1.6, .5, 2.5, 1.05, '#2f6fc4', 2), (-.9, 3.6, .15, 3.7, 1.35, '#d9493a', 3), (4.4, 5.2, .3, 3.7, 1.35, '#e07a2a', 3), (-4.9, 4.6, .4, 2.5, 1.05, '#3f9a6a', 2)): _perahu(x, y, r, L, W, w, b)
    for k, (y, t, w) in enumerate(((58, 5, '#4f8a5c'), (72, 10, '#6f9fa0'))):
        lembar(lambda u, v: ((u - .5) * 170, y + v * 6, -.5 + v * (t * (.55 + .5 * noise.noise(Vector((u * 7 + k * 9, k, 0)))) + 1.4 * noise.noise(Vector((u * 40, k, 1))))), 260, 6, mat('bukit', w, .95))
    langit([(-1, '#5b7f8a'), (0, '#ffe3bd'), (.12, '#cfe6f2'), (1, '#6fb0dc')], .8); matahari((.5, .75, -.5), 3.2, '#ffe7c4', 2); kamera((-.3, -7.6, 3.3), (.3, 2.6, .1), 38); return dict(terang=.1)

if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--') + 1:]; o = globals()[a[0]]() or {}; kit.render(a[4], int(a[1]), int(a[2]), int(a[3]), **o)
