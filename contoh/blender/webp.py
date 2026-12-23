# hasil render -> WebP di folder aset; dipakai ulang setiap ada render baru
import sys, os, glob
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='../aset/gambar/'; tot=0
nama=sys.argv[1:] or [os.path.basename(p)[:-4] for p in glob.glob('keluaran/*.png')]
for n in nama:
    p=f'keluaran/{n}.png'; im=Image.open(p).convert('RGB')
    if im.size[0] < 900: print('LEWAT (masih pratinjau)', n, im.size); continue
    t=T+n.replace('_','-')+'.webp'; im.save(t,'WEBP',quality=84,method=6); tot+=os.path.getsize(t); print(f'{n:16s} {im.size} {os.path.getsize(t)//1024} KB')
print('jumlah', tot//1024, 'KB')
