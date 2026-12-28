"""Merender gambar pelajaran dari daftar-render*.json, lalu menyimpannya sebagai WebP di folder babnya.
Tiap jenjang boleh punya daftar sendiri (misalnya daftar-render-sma.json), supaya tidak bentrok saat branch digabung.

    python render_akhir.py                      # semua yang masih pratinjau, ukuran dan sampel akhir (di laptop)
    python render_akhir.py "IPA/04"             # hanya yang alamatnya memuat teks itu
    python render_akhir.py --pratinjau gaya_nol # setengah ukuran, 32 sampel (di cloud)
    python render_akhir.py --ulang gaya_nol     # render lagi walaupun sudah jadi

Butuh Pillow, dan Blender 4.5: dari PATH, dari variabel BLENDER, atau lewat `uv` (bpy 4.5.10).
"""
import glob, json, os, shutil, subprocess, sys, tempfile, time
from PIL import Image

SINI = os.path.dirname(os.path.abspath(__file__)); AKAR = os.path.dirname(os.path.dirname(SINI)); DAFTAR = sorted(glob.glob(os.path.join(SINI, 'daftar-render*.json')))

def blender():
    for p in [os.environ.get('BLENDER'), shutil.which('blender'), *sorted(glob.glob(r'C:\Program Files\Blender Foundation\Blender 4.*\blender.exe'), reverse=True)]:
        if p and os.path.exists(p): return [p, '-b', '--factory-startup', '-P', os.path.join(SINI, 'jalan.py'), '--']
    if shutil.which('uv'): return ['uv', 'run', '--python', '3.11', '--with', 'bpy==4.5.10', 'python', os.path.join(SINI, 'jalan.py'), '--']
    sys.exit('Blender tidak ditemukan. Isi variabel BLENDER dengan alamat blender.exe.')

def main():
    opsi = {a for a in sys.argv[1:] if a.startswith('--')}; cari = [a for a in sys.argv[1:] if not a.startswith('--')]; coba = '--pratinjau' in opsi
    semua = {p: json.load(open(p, encoding='utf8')) for p in DAFTAR}
    pilih = [g for daftar in semua.values() for g in daftar if (not cari or any(c in g['berkas'] or c == g['adegan'] for c in cari)) and (coba or '--ulang' in opsi or not g.get('jadi'))]
    perintah, gagal = blender(), 0; print(f'{len(pilih)} gambar akan dirender.', flush=True)
    for n, g in enumerate(pilih, 1):
        w, h = [v // 2 for v in g['ukuran']] if coba else g['ukuran']; mulai = time.time(); png = os.path.join(tempfile.gettempdir(), g['adegan'] + '.png')
        if os.path.exists(png): os.remove(png)
        r = subprocess.run([*perintah, g['adegan'], str(w), str(h), str(32 if coba else g['sampel']), png], capture_output=True, text=True, encoding='utf8', errors='replace')
        if not os.path.exists(png): gagal += 1; print(f'{n}. GAGAL {g["adegan"]}\n' + (r.stdout + r.stderr)[-800:], flush=True); continue
        with Image.open(png) as im: im.save(os.path.join(AKAR, g['berkas']), 'WEBP', quality=86, method=6, alpha_quality=90)
        g['jadi'] = not coba
        p, daftar = next((p, d) for p, d in semua.items() if any(x is g for x in d))
        with open(p, 'w', encoding='utf8', newline='\n') as f: f.write('[\n' + ',\n'.join('  ' + json.dumps(x, ensure_ascii=False) for x in daftar) + '\n]\n')
        print(f'{n}. {g["berkas"]} {w}x{h}, {time.time() - mulai:.0f} detik', flush=True)
    print(f'Selesai, {gagal} gagal. Jalankan node scripts/bangun.js supaya ukuran gambarnya terbaca lagi.')
    return 1 if gagal else 0

if __name__ == '__main__': sys.exit(main())
