# blender -b --factory-startup -P jalan.py -- <adegan> <lebar> <tinggi> <sampel> <keluaran.png>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
a = sys.argv[sys.argv.index('--') + 1:]
import kit, importlib
for nama in ('fisika', 'kimia', 'biologi', 'ipa', 'gaya', 'main', 'lain'):  # ekonomi ikut adegan_lain
    if a[0].startswith(nama + '_') or nama == 'lain':
        m = importlib.import_module('adegan_' + nama); fn = getattr(m, a[0]); break
o = fn() or {}
kit.render(a[4], int(a[1]), int(a[2]), int(a[3]), **o)
