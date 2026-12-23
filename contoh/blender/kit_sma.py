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
