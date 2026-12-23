# lembar.py <keluaran.jpg> <kolom> <lebar per gambar> berkas... : lembar kontak
import sys
from PIL import Image
k, w = int(sys.argv[2]), int(sys.argv[3]); g = [Image.open(f).convert('RGB') for f in sys.argv[4:]]
g = [x.resize((w, round(x.height * w / x.width)), Image.LANCZOS) for x in g]; h = max(x.height for x in g); b = -(-len(g) // k)
o = Image.new('RGB', (k * w + (k - 1) * 6, b * h + (b - 1) * 6), '#888')
for i, x in enumerate(g): o.paste(x, ((i % k) * (w + 6), (i // k) * (h + 6)))
o.save(sys.argv[1], quality=90)
