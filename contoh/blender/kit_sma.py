"""Bahan dan benda bersama untuk adegan SMA. Dipisah dari kit.py supaya tidak bentrok dengan branch SMP."""
from kit import *

def kaca_jernih(nama='kaca jernih', w='#9cc3d4', kilap=.6, kasar=.03, pangkat=2.6):
    """Kaca yang isinya tetap terlihat: bening di tengah, sedikit berwarna di tepi, dan memantulkan lampu."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    def hitung(op, a, b):
        k = n.new('ShaderNodeMath'); k.operation = op; k.inputs[1].default_value = b; l.new(a, k.inputs[0]); return k.outputs[0]
    out = n.new('ShaderNodeOutputMaterial'); lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; hadap = lw.outputs['Facing']
    c = n.new('ShaderNodeMix'); c.data_type = 'RGBA'; c.inputs[6].default_value = warna('#fbfdfe'); c.inputs[7].default_value = warna(w); l.new(hitung('POWER', hadap, pangkat), c.inputs[0])
    tb = n.new('ShaderNodeBsdfTransparent'); l.new(c.outputs[2], tb.inputs[0])
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = kasar
    b = n.new('ShaderNodeMixShader'); l.new(hitung('ADD', hitung('MULTIPLY', hitung('POWER', hadap, 5), kilap), .025), b.inputs[0]); l.new(tb.outputs[0], b.inputs[1]); l.new(gl.outputs[0], b.inputs[2]); l.new(b.outputs[0], out.inputs[0]); return m

def nyala_bahan(nama, w, kuat=2, pekat=.85, pangkat=1.6, dalam=True, w2=None):
    """Bahan menyala yang tembus pandang (api, cahaya). dalam: pekat di tengah dan pudar di tepi; kalau tidak, sebaliknya."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; v = lw.outputs['Facing']
    if dalam: s = n.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[0].default_value = 1; l.new(v, s.inputs[1]); v = s.outputs[0]
    p = n.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = pangkat; l.new(v, p.inputs[0]); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = pekat; l.new(p.outputs[0], q.inputs[0])
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = warna(w); e.inputs[1].default_value = kuat
    if w2:   # w di bawah, w2 di atas (menurut tinggi benda)
        k = n.new('ShaderNodeTexCoord'); x = n.new('ShaderNodeSeparateXYZ'); l.new(k.outputs['Generated'], x.inputs[0]); r = _jenjang_dua(n, w, w2); l.new(x.outputs['Z'], r.inputs[0]); l.new(r.outputs[0], e.inputs[0])
    t = n.new('ShaderNodeBsdfTransparent'); b = n.new('ShaderNodeMixShader'); l.new(q.outputs[0], b.inputs[0]); l.new(t.outputs[0], b.inputs[1]); l.new(e.outputs[0], b.inputs[2]); l.new(b.outputs[0], out.inputs[0]); return m
def _jenjang_dua(n, a, b):
    r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .25; r.color_ramp.elements[0].color = warna(a); r.color_ramp.elements[1].position = .8; r.color_ramp.elements[1].color = warna(b); return r
def asap_bahan(nama, w, pekat=.5, pangkat=1.4):
    """Asap: bola pudar di tepi, warnanya kena cahaya."""
    m = bpy.data.materials.get(nama)
    if m: return m
    m = bpy.data.materials.new(nama); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    out = n.new('ShaderNodeOutputMaterial'); lw = n.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = .5; s = n.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[0].default_value = 1; l.new(lw.outputs['Facing'], s.inputs[1])
    p = n.new('ShaderNodeMath'); p.operation = 'POWER'; p.inputs[1].default_value = pangkat; l.new(s.outputs[0], p.inputs[0]); q = n.new('ShaderNodeMath'); q.operation = 'MULTIPLY'; q.inputs[1].default_value = pekat; l.new(p.outputs[0], q.inputs[0])
    d = n.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = warna(w); t = n.new('ShaderNodeBsdfTransparent'); b = n.new('ShaderNodeMixShader'); l.new(q.outputs[0], b.inputs[0]); l.new(t.outputs[0], b.inputs[1]); l.new(d.outputs[0], b.inputs[2]); l.new(b.outputs[0], out.inputs[0]); return m
def kepulan(x, y, z, tinggi, r=.5, w='#8d9096', n=9, arah=(.5, 0), pekat=.5, benih=1):
    """Asap yang naik dan melebar searah angin."""
    a = random.Random(benih); m = asap_bahan('asap ' + w + str(pekat), w, pekat); isi = []
    for i in range(n):
        q = i / max(1, n - 1); o = bola(r * (.6 + 1.5 * q) * a.uniform(.85, 1.15), (x + arah[0] * tinggi * q ** 1.3 + a.uniform(-.2, .2) * r, y + arah[1] * tinggi * q + a.uniform(-.2, .2) * r, z + tinggi * q), m, goyang=.35, frek=1.6, seg=32); o.visible_shadow = False; isi.append(o)
    return isi
def cairan(nama, w, alfa=.6, kasar=.05): return mat(nama, w, kasar, lapis=.8, alfa=alfa)

# ---------- tubuh hewan: kapsul-kapsul yang dilebur menjadi satu kulit ----------
def lebur(ruas, m, voksel=.05, halus=10, nama='tubuh'):
    """ruas: [(p, q, r1, r2)] kapsul dari p ke q. Semuanya dilebur (remesh) lalu dihaluskan, jadi sambungannya tidak terlihat."""
    bm = bmesh.new()
    for p, q, a, b in ruas:
        p, q = Vector(p), Vector(q); n = max(2, int((q - p).length / max(.08, min(a, b) * .45)) + 1)
        for i in range(n + 1):
            t = i / n; r = a + (b - a) * t; bmesh.ops.create_icosphere(bm, subdivisions=3, radius=r, matrix=Matrix.Translation(p.lerp(q, t)))
    o = dari_bm(nama, bm, m, (0, 0, 0), (0, 0, 0), True, 0); k = o.modifiers.new('lebur', 'REMESH'); k.mode = 'VOXEL'; k.voxel_size = voksel; k.use_smooth_shade = True
    h = o.modifiers.new('halus', 'SMOOTH'); h.factor = .5; h.iterations = halus; return o
def pasang(ruas):
    """Menggandakan ruas ke sisi seberangnya (y dibalik)."""
    return ruas + [((p[0], -p[1], p[2]), (q[0], -q[1], q[2]), a, b) for p, q, a, b in ruas]
def loreng(nama, dasar, garis, skala=2.2, tebal=.42, kasar=.7, arah='X', distorsi=3.5):
    """Bahan bergaris seperti harimau."""
    m, n, l, p = _dasar_sma(nama); k = n.new('ShaderNodeTexCoord'); w = n.new('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = arah; w.inputs['Scale'].default_value = skala; w.inputs['Distortion'].default_value = distorsi; w.inputs['Detail'].default_value = 2; w.inputs['Detail Scale'].default_value = 1.2
    l.new(k.outputs['Object'], w.inputs['Vector']); r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = tebal - .06; r.color_ramp.elements[0].color = warna(garis); r.color_ramp.elements[1].position = tebal + .06; r.color_ramp.elements[1].color = warna(dasar); l.new(w.outputs['Fac'], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = kasar; return m
def _dasar_sma(nama):
    m = bpy.data.materials.new(nama); m.use_nodes = True; return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes['Principled BSDF']
def dua_warna(nama, atas, bawah, z=0, lebar=.15, kasar=.5, lapis=.3):
    """Punggung satu warna, perut warna lain, menurut tinggi di benda itu."""
    m, n, l, p = _dasar_sma(nama); k = n.new('ShaderNodeTexCoord'); s = n.new('ShaderNodeSeparateXYZ'); q = n.new('ShaderNodeMapRange'); q.inputs[1].default_value = z - lebar; q.inputs[2].default_value = z + lebar; r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = warna(bawah); r.color_ramp.elements[1].color = warna(atas)
    l.new(k.outputs['Object'], s.inputs[0]); l.new(s.outputs['Z'], q.inputs[0]); l.new(q.outputs[0], r.inputs[0]); l.new(r.outputs[0], p.inputs['Base Color']); p.inputs['Roughness'].default_value = kasar; p.inputs['Coat Weight'].default_value = lapis; return m
