"""Bentuk lunak (organ, akar, hewan) untuk adegan ilustrasi: benda yang dilebur menjadi satu, dilubangi, lalu dibelah."""
from kit import *

def _jala_satu(daftar):
    """Menyatukan beberapa objek (beserta pengubah dan letaknya) menjadi satu bmesh, lalu menghapus objek aslinya."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
    for o in daftar:
        e = o.evaluated_get(dg); me = bpy.data.meshes.new_from_object(e, depsgraph=dg); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    for o in daftar: bpy.data.objects.remove(o, do_unlink=True)
    return bm
def _pakai_pengubah(o):
    """Mengganti jala objek dengan hasil semua pengubahnya."""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); o.modifiers.clear(); lama = o.data; o.data = me; bpy.data.meshes.remove(lama); return o
def lebur(daftar, m, voksel=.08, ratakan=8, nama='lebur'):
    """Beberapa bola, pipa, atau kubus yang bertumpuk dilebur menjadi satu bentuk mulus. voksel: makin kecil makin rinci (mulai dari 1/40 ukuran bendanya)."""
    bm = _jala_satu(daftar); me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nama, me); kol.objects.link(o)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voksel; s = o.modifiers.new('s', 'SMOOTH'); s.iterations = ratakan; s.factor = .5
    _pakai_pengubah(o); o.data.materials.clear(); o.data.materials.append(m); o.data.shade_smooth(); return o
def lubangi(o, daftar, m=None):
    """Mengurangi benda o dengan benda-benda di daftar (dilebur dulu kalau bertumpuk). m: bahan dinding rongganya."""
    for k in daftar:
        k.data.materials.clear(); k.data.materials.append(m or o.data.materials[0]); b = o.modifiers.new('b', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = k; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'
    _pakai_pengubah(o); [bpy.data.objects.remove(k, do_unlink=True) for k in daftar]; o.data.shade_smooth(); return o
def belah(o, titik=(0, 0, 0), arah=(0, -1, 0), m=None):
    """Membuang bagian benda di sisi `arah` dari bidang yang lewat `titik`, lalu menutup muka potongannya (berlubang pun boleh) dengan bahan m."""
    bpy.context.view_layer.update(); bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(o.matrix_world); n = Vector(arah).normalized()
    g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=titik, plane_no=n, clear_outer=True)
    tepi = [e for e in g['geom_cut'] if isinstance(e, bmesh.types.BMEdge)]; t = bmesh.ops.triangle_fill(bm, edges=tepi, use_beauty=True, use_dissolve=False, normal=n)
    o.data.materials.append(m or o.data.materials[0]); i = len(o.data.materials) - 1
    for f in t['geom']:
        if isinstance(f, bmesh.types.BMFace): f.material_index = i; f.smooth = False; f.normal_update(); (f.normal_flip() if f.normal.dot(n) < 0 else None)
    bm.to_mesh(o.data); bm.free(); o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1); return o

SILUET = [(.8, 4.3, 2.3), (2.0, 4.42, 2.4), (3.6, 4.2, 2.3), (5.4, 3.75, 2.1), (6.9, 3.6, 2.05), (8.6, 3.8, 2.15), (10.6, 4.2, 2.3), (12.0, 4.5, 2.3), (13.1, 4.45, 2.0), (13.9, 3.3, 1.75), (14.5, 2.2, 1.6), (15.1, 1.62, 1.5), (15.8, 1.42, 1.42), (16.6, 1.38, 1.42), (17.2, 1.42, 1.65), (17.9, 1.62, 2.0), (18.9, 1.86, 2.25), (20.1, 1.96, 2.35), (21.2, 1.75, 2.1), (22.0, 1.2, 1.45), (22.4, .55, .7)]   # z, setengah lebar, setengah tebal
def _badan(k=0, m=None, lengan=True):
    """Badan boneka dari SILUET; k = pengecilan ke dalam (untuk rongganya)."""
    Q = [SILUET[0], *SILUET, SILUET[-1]]; H = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]):
        for i in range(5): t = i / 5; H.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(3)))
    H.append(SILUET[-1]); n = 64; v = [(max(w - k, .05) * cos(2 * pi * i / n), max(d - k, .05) * sin(2 * pi * i / n), min(max(z, .8 + k), 22.45 - k)) for z, w, d in H for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(H) - 1) for i in range(n)] + [tuple(range(n))[::-1], tuple((len(H) - 1) * n + i for i in range(n))]
    b = [jala('badan', v, f, m)]
    if lengan: b += [pipa([(s * 3.4, 0, 12.75), (s * 4.5, 0, 12.35), (s * 5.05, 0, 11.0), (s * 5.3, 0, 9.4), (s * 5.42, 0, 8.0)], 1.12 - k, m or mat('x', '#ffffff')) for s in (-1, 1)]
    return b
def torso(kulit='#e6b893', rongga='#fff1e4', y=0, tebal=.34, lengan=True):
    """Torso boneka polos seperti alat peraga sekolah: bagian depannya dibuka sampai bidang y, rongganya dangkal, dan organ ditaruh di dalamnya (y antara -1,2 dan 1).
    1 satuan = 4 cm pada tubuh setinggi 170 cm; tengah tubuh di x = 0, selangkangan di z = 0, potongan bawahnya di z = 0,8.
    Letak penting (z): pusar 5,5; puncak diafragma 10; ujung bawah tulang dada 9,8; lekuk leher 14,7; jakun 16,5; dagu 17; mulut 18,2; hidung 19,2; mata 20; ubun-ubun 22,5.
    Lebar bahu 13 (dengan lengan), pinggang 7,2, pinggul 8,8. Kiri pemilik tubuh ada di x positif."""
    a = mat('kulit torso', kulit, .55, sss=.12, lapis=.15); b = mat('rongga torso', rongga, .8, pijar=.42)
    o = belah(lebur(_badan(0, a, lengan), a, .14, 6, 'torso'), (0, y, 0), (0, -1, 0), a)
    d = belah(lebur(_badan(tebal, b, lengan), b, .14, 6, 'rongga'), (0, y, 0), (0, -1, 0), b); d.scale = (1, .35, 1); d.location = (0, y * .65 - .02, 0); return o
