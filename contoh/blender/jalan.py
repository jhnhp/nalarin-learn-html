# blender -b --factory-startup -P jalan.py -- <adegan> <lebar> <tinggi> <sampel> <keluaran.png>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
a = sys.argv[sys.argv.index('--') + 1:]
import kit, importlib, glob, re
# adegannya dicari di semua adegan_*.py, jadi berkas baru tidak perlu didaftarkan
for p in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'adegan_*.py'))):
    if re.search(rf'^def {re.escape(a[0])}\(', open(p, encoding='utf8').read(), re.M):
        fn = getattr(importlib.import_module(os.path.basename(p)[:-3]), a[0]); break
else: sys.exit(f'adegan tidak ditemukan: {a[0]}')
o = fn() or {}
kit.render(a[4], int(a[1]), int(a[2]), int(a[3]), **o)
