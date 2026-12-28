# Halaman contoh

Sepuluh halaman pelajaran dan halaman **Main simulasi** yang gayanya sudah disetujui pemilik (23 Desember 2026). Halaman ini patokan untuk semua bab yang ditulis ulang. Naskahnya dibaca `scripts/markdown.js`, bloknya digambar `js/blok.js`, dan tampilannya `css/learn.css`, sama dengan pelajaran Learn. Jadi perubahan di sana langsung berlaku di sini setelah `node buat.js`.

- Daftar contoh: <https://jhnhp.github.io/nalarin-learn-html/contoh/>
- Main simulasi: <https://jhnhp.github.io/nalarin-learn-html/contoh/main.html>

## Perintah

Jalankan dari folder `contoh/`. Perlu Node.js 22 atau lebih baru.

| Perintah | Gunanya |
|---|---|
| `node buat.js` | Mengubah naskah menjadi halaman. Salah tulis dilaporkan dengan nama berkas dan nomor baris |
| `node uji/cek.js` | Membuka semua halaman di lebar HP dan laptop, tema terang dan gelap, lalu memainkan semua misi |
| `node uji/cek.js halaman matematika` | Hanya tampilan, hanya halaman yang namanya mengandung "matematika" |
| `node uji/cek.js misi lemari` | Hanya misi, hanya simulasi "lemari" |
| `node uji/cek.js learn IPA/04` | Tampilan dan misi pelajaran gaya baru di Learn yang alamatnya mengandung "IPA/04" |
| `node uji/potret.js tugas.json` | Mengambil tangkapan layar. Isi `tugas.json` dijelaskan di baris pertama skripnya |

Yang ada di `*.html` dan `simulasi/*.html` adalah hasil. Ubah sumbernya, lalu jalankan `node buat.js`.

Pemeriksa tidak tahu apakah halamannya enak dilihat, jadi tangkapan layarnya tetap harus dilihat.

## Isi folder

| Letak | Isi |
|---|---|
| `naskah/<id>.md` | Teks halaman. Susunan bagian untuk 15 kelompok mapel dan urutan halamannya ada di `../scripts/pola.json` |
| `aset/gambar/` | Ilustrasi `.webp` dan diagram `.svg` |
| `aset/alat/<skrip>.js` | Alat 2D yang menempel di pelajaran |
| `simulasi/<id>.js` | Simulasi 3D. Kerangka bersamanya `../js/sim3d.js`, bingkai halamannya `../scripts/halaman_sim.js` |
| `aset/main.js` | Daftar Main simulasi dan misi alat 2D. Misi simulasi 3D ditulis di naskahnya |
| `aset/contoh.css`, `aset/contoh.js` | Hanya daftar contoh, Main simulasi, dan kotak bahasa serta ekonomi yang belum dipasang di Learn |
| `blender/` | Adegan ilustrasi (`adegan_*.py`) dan perkakasnya (`kit.py`) |
| `uji/` | Pemeriksa. Langkah menyelesaikan tiap misi ada di `uji/main_misi.js` |

## Menulis naskah

Patokannya `naskah/ipa.md` untuk pola Sains dan `naskah/matematika.md` untuk pola Matematika. Rumus, satuan, gambar, dan kotak yang sudah ada di Learn ditulis sama seperti di [README Learn](../README.md#menulis-materi).

Kepalanya:

```markdown
---
mapel: Matematika
kelas: Kelas 8
bab: 2 Teorema Pythagoras
judul: Teorema Pythagoras
ringkas: Satu atau dua kalimat yang membuat penasaran.
pola: matematika
sampul: aset/gambar/lain-lemari.webp
menonjol: Keterangan untuk daftar contoh, tidak tampil di halamannya.
skrip: pythagoras
---
## Teka-teki | Lemarinya lebih pendek dari kamarnya. Kenapa tersangkut?
```

Bagian ditulis `## NamaBagian | Judulnya`. Nama bagian mengikuti pola mapelnya. Bagian yang tidak cocok boleh dilewati, tetapi urutannya tidak ditukar.

Kotak pelajarannya (`tanya`, `tebak`, `cerita`, `lab`, `alat`, `nyata`, `bertahap`, `jebakan`, `sisi`, `svg`) sama dengan di Learn, dan dijelaskan di [README Learn](../README.md#pelajaran-gaya-baru). Yang masih khusus halaman contoh:

| Kotak | Isinya |
|---|---|
| `bacaan <Judul>` | Teks yang diketuk: `label: kunci=Pertanyaan; …`, `perintah:`, `catatan: kunci \| teks`, lalu teks berisi `{kunci: potongan}` |
| `banding`, `teks <Judul>` | Teks yang dibandingkan (`###`, `nilai: baik`), dan bacaan biasa |
| `tulis <id>` | Tugas menulis: `mulai:`, beberapa `periksa:`, lalu `---` dan contoh jadinya |
| `rumpang`, `susun` | Satu kalimat per baris, petunjuknya setelah `//`. Rumpang: `She [[went\|go]] home. // …` |
| `argumen` | `### sisi`, lalu `- klaim \| alasan \| bukti \| keterangan` |
| `peran <Pertanyaan>` | Pilihan `###` yang masing-masing membuka akibatnya |

## Menambah alat 2D

1. Tulis `Alat.buat('nama', isi => { … })` di `aset/alat/<skrip>.js`. Perkakasnya ada di `../js/alat.js`: `Alat.svg`, `Alat.el`, `Alat.tulis` (angka Indonesia), `Alat.seret`, dan `Alat.lapor` untuk memberi tahu keadaan alat.
2. Lebar gambarnya 360 satuan, huruf minimal 12, dan warnanya memakai variabel CSS (`var(--ink)`, `var(--c)`, `var(--surface)`, dan seterusnya) supaya ikut tema.
3. Semua kendali bisa dipakai dengan jari dan papan ketik.
4. Kalau alatnya masuk Main simulasi, tambahkan tiga misi di `aset/main.js` dan langkah penyelesaiannya di `uji/main_misi.js`. Tidak ada misi yang selesai dengan sendirinya saat halaman dibuka.

## Menambah simulasi 3D

Pakai 3D hanya kalau bentuk atau posisinya yang dipelajari. Tulis `simulasi/<id>.js` dengan `Sim(async S => { … })`, contohnya `simulasi/ipa.js`. Simulasi yang butuh tangkapan layar untuk kartunya memakai gambar 1200 × 675 di `aset/gambar/sim-<id>.webp`.

## Membuat ilustrasi

Tiap adegan satu fungsi di `blender/adegan_*.py`. Ukuran akhirnya 960 × 640 untuk gambar biasa dan 1440 × 760 untuk gambar pembuka. Tidak ada orang sungguhan, dan gambarnya disebut "Ilustrasi" di keterangannya.

```bash
blender -b --factory-startup -P blender/jalan.py -- ipa_bulan 480 320 24 blender/keluaran/ipa_bulan.png   # pratinjau
blender -b --factory-startup -P blender/jalan.py -- ipa_bulan 1440 760 96 blender/keluaran/ipa_bulan.png  # jadi
python3 blender/webp.py ipa_bulan                                                                         # menjadi .webp di aset/gambar/
```

Urutannya nama adegan, lebar, tinggi, dan jumlah sampel. Blender memakai GPU kalau ada, dan CPU kalau tidak ada.

## Benda dan latar dari Blender

Disetujui pemilik 23 Desember 2026. Patokannya pelajaran [Hukum I Newton](../materi/Kelas7/IPA/04%20Gerak%20dan%20Gaya/08-hukum-1-newton.md).

| Dibuat di Blender | Tetap digambar kode |
|---|---|
| Benda, tempat, dan latar, termasuk yang ada di dalam alat 2D dan diagram | Panah, garis bantu, label, angka, sumbu, grafik, dan bangun geometri yang diukur siswa |

Yang bukan benda, misalnya garis bilangan atau grafik garis, tidak perlu dipaksa memakai render.

- **Diagram:** render bendanya dengan latar tembus, lalu timpa dengan SVG lewat `:::svg gambar/x.svg` dan baris `latar: gambar/x.webp`. Ukuran keduanya harus sebanding. Warna di SVG memakai `var(--ink)`, `var(--w-d)`, dan seterusnya supaya ikut tema.
- **Alat 2D:** pasang rendernya sekali sebagai `<image>`, lalu ubah letak atau potongannya saja. Benda yang berputar dibuat satu lembar berisi banyak sikap (lihat `gaya_putaran` dan alat `gelinding`). Alamat gambarnya dihitung dari `document.currentScript.src`.
- **Panah di atas gambar** memakai `Alat.panahTepi`, supaya tetap terbaca di atas kayu atau rumput. Arti warnanya tidak berubah.
- **Adegan berlatar tembus:** kembalikan `dict(tembus=True)`, dan pakai `kamera_datar(lebar, miring)` supaya ukurannya sama di seluruh gambar. Satu satuan Blender = 10 satuan SVG. Bayangan benda yang bergerak digambar kode.
- Skala tetap jujur: bandingan panjang yang dibaca siswa harus benar. Kalau bendanya diperbesar supaya terlihat, tulis di komentar kodenya.

Setiap gambar didaftarkan di [`blender/daftar-render.json`](blender/daftar-render.json) (untuk SMA di `daftar-render-sma.json`, supaya kedua branch tidak bentrok): `berkas`, `adegan`, `ukuran` akhir, `sampel`, dan `jadi`. Di cloud cukup pratinjaunya, dan yang jadi dirender di laptop:

```bash
python3 blender/render_akhir.py --pratinjau gaya_nol   # cloud: setengah ukuran, 32 sampel
python3 blender/render_akhir.py                        # laptop: semua yang belum jadi
python3 blender/render_akhir.py "Kelas7/IPA/04"        # laptop: satu bab
```

Tiap jenjang menaruh adegannya di `blender/adegan_*.py` sendiri. Nama adegannya harus unik.

### Gambar pembuka dan sampul

Sama di semua jenjang (pemilik, 23 Desember 2026). Patokannya Matematika 5 dan 6 Kelas 10 di branch `SMA`.

- Setiap pelajaran selain rangkuman dibuka dengan satu gambar Blender, tepat di bawah judul bagian pertamanya. Gambar yang sama dipakai untuk `sampul:`.
- Ukurannya 1440 × 760, berlatar penuh (tempatnya kelihatan, bukan benda di latar kosong), dan menunjukkan kejadian yang ditanyakan di teka-teki atau masalahnya. Jawabannya jangan terbaca dari gambar.
- Pengecualian: kalau teka-tekinya sendiri berupa diagram di atas render, misalnya jalan sejajar di Kesebangunan, diagram itu sudah menjadi pembukanya.
- Setiap pelajaran punya 3 cek pemahaman.
- Lalu lintasnya di kiri, seperti di Indonesia.

Perkakas yang bisa dipakai lagi ada di `blender/adegan_pembuka7.py`: `_tokoh` (orang berdiri di lantai), `_motor`, `_aspal`, `_padang`, `_hutan`, `_siang`, dan `_dalam`.

## Di komputer cloud

Untuk Claude Code di cloud: Linux tanpa GPU, dan CDN (`cdnjs`, `jsdelivr`) belum tentu bisa dibuka. Pembuat halamannya jalan tanpa internet. Yang perlu disiapkan hanya pengujinya:

```bash
npm install --prefix /tmp/pustaka katex@0.16.9 three@0.188.0 world-atlas@2.0.2
export PUSTAKA=/tmp/pustaka/node_modules
cd contoh && node buat.js && node uji/cek.js halaman ipa && node uji/cek.js misi
```

- Pemeriksa mencari Chrome sendiri. Kalau letaknya lain, isi variabel `PERAMBAN`.
- Tanpa GPU, simulasi 3D digambar CPU. Pemeriksanya otomatis bekerja satu per satu dengan batas waktu lebih panjang.
- Blender bisa dipasang dari PyPI, versinya sama dengan yang dipakai di laptop. Perlu Python 3.11:

```bash
uv run --python 3.11 --with bpy==4.5.10 python blender/jalan.py -- ipa_bulan 480 320 24 blender/keluaran/ipa_bulan.png
```

Kecepatan rendernya diukur di laptop dengan 4 inti CPU: 7–18 detik untuk 600 × 338 dengan 32 sampel. Gambar akhir kira-kira 6–15 kali lebih lama, dan CPU cloud bisa lebih lambat lagi. Kalau satu gambar lewat 15 menit, simpan pratinjaunya dan catat supaya dirender ulang di laptop.

**Hasil uji di Claude Code cloud, 23 Desember 2026** (Linux, 4 inti CPU, tanpa GPU, Node.js 22, Python 3.13):

| Yang diuji | Hasil |
|---|---|
| `bangun.js`, `validate_content.py`, `cek_kualitas.py --wajib-katex`, `uji_markdown.js` | Lolos |
| `cek_hitungan.py` | 297 hitungan: 289 benar, 0 salah, 8 perlu dilihat |
| `node uji/cek.js halaman` | 100 dari 100 pemeriksaan lolos, sekitar 1,5 menit |
| `node uji/cek.js misi` | 13 dari 13 simulasi lolos, sekitar 1,5 menit |
| Blender lewat `bpy` 4.5.10, `ipa_bulan` 480 × 320 dengan 24 sampel | Lolos, 5 detik render. Gambar ukuran akhir belum dicoba |
| Server buku resmi (`static-sc.cloudapp.web.id`) | Bisa dibuka setelah diizinkan di pengaturan jaringan cloud. PDF-nya disimpan di `/tmp`, jangan di repo |
| CDN (`cdnjs`, `jsdelivr`) | Diblokir, jadi `PUSTAKA` wajib dipakai |

Paket npm `three` tidak memuat `three.module.min.js` (di situs, berkas itu dibuat jsDelivr). `scripts/pustaka.js` memakai `three.module.js` sebagai gantinya, jadi simulasi 3D juga jalan di cloud.
