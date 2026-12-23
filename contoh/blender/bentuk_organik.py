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
