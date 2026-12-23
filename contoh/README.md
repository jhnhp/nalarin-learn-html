# Halaman contoh

Sepuluh halaman pelajaran dan halaman **Main simulasi** yang gayanya sudah disetujui pemilik (23 Desember 2026). Halaman ini patokan untuk semua bab yang ditulis ulang. Gayanya belum dipasang ke Learn; langkahnya ada di [rencana Kelas 7](../rencana/kelas-7.md#tahap-1-pasang-gayanya-ke-learn).

- Daftar contoh: <https://jhnhp.github.io/nalarin-learn-html/contoh/>
- Main simulasi: <https://jhnhp.github.io/nalarin-learn-html/contoh/main.html>

## Perintah

Jalankan dari folder `contoh/`. Perlu Node.js 22 atau lebih baru.

| Perintah | Gunanya |
|---|---|
| `node buat.js` | Mengubah naskah menjadi halaman. Salah tulis dilaporkan dengan nama berkas dan nomor baris |
| `node buat.js --segarkan` | Sama, ditambah menyalin ulang CSS dan logo dari Learn |
| `node uji/cek.js` | Membuka semua halaman di lebar HP dan laptop, tema terang dan gelap, lalu memainkan semua misi |
| `node uji/cek.js halaman matematika` | Hanya tampilan, hanya halaman yang namanya mengandung "matematika" |
| `node uji/cek.js misi lemari` | Hanya misi, hanya simulasi "lemari" |
| `node uji/potret.js tugas.json` | Mengambil tangkapan layar. Isi `tugas.json` dijelaskan di baris pertama skripnya |

Yang ada di `*.html`, `simulasi/*.html`, `aset/learn.css`, dan `aset/mapel.css` adalah hasil. Ubah sumbernya, lalu jalankan `node buat.js`.

Pemeriksa tidak tahu apakah halamannya enak dilihat, jadi tangkapan layarnya tetap harus dilihat.

## Isi folder

| Letak | Isi |
|---|---|
| `naskah/<id>.md` | Teks halaman. `naskah/pola.json` berisi susunan bagian untuk 15 kelompok mapel dan urutan halamannya |
| `aset/gambar/` | Ilustrasi `.webp` dan diagram `.svg` |
| `aset/alat/<skrip>.js` | Alat 2D yang menempel di pelajaran |
| `simulasi/<id>.js` | Simulasi 3D. Kerangka bersamanya `simulasi/kerangka.js` |
| `aset/main.js` | Daftar Main simulasi dan misi alat 2D. Misi simulasi 3D ditulis di naskahnya |
| `aset/contoh.css`, `aset/contoh.js` | Tampilan dan tombol halaman contoh |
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

Kotak tambahan, dibuka `:::nama` dan ditutup `:::`:

| Kotak | Isinya |
|---|---|
| `tanya` | Pertanyaan besar yang dijawab halaman itu |
| `tebak <id>` | Pertanyaan, pilihan `- …` dengan satu `- * …` yang benar, lalu `terbukti:` dan `meleset:` |
| `cerita` | Tiap panel `### Tahun · Tempat`, baris `gambar: berkas teks alternatif`, lalu teksnya. Panel terakhir `### Sumber` |
| `lab <id> <foto> <Judul>` | Kartu simulasi 3D: `alt:`, kalimat pembuka, beberapa `misi: kunci \| kalimat`, lalu `### Hasil` untuk yang tidak bisa membukanya |
| `alat <nama> <Judul>` | Alat 2D di dalam halaman. Isinya satu kalimat petunjuk |
| `nyata` | Kartu contoh sehari-hari: `### Judul`, `ikon:` atau `gambar:`, lalu teks |
| `bertahap` | Tepat tiga `###`: contoh jadi (langkah `1.`), langkah rumpang (`[[jawaban\|jawaban lain]]`), dan soal sendiri (`jawab:`, `satuan:`, beberapa `keliru: angka \| petunjuk`, `bahas:`). Boleh `gambar: berkas.svg` |
| `jebakan` | Tiap `### Judul` punya `salah:`, `benar:`, lalu alasannya |
| `sisi` | Satu kejadian dari beberapa sisi, satu tab per `###`, boleh `gambar: berkas.svg` |
| `svg <berkas>` | Diagram yang warnanya ikut tema, diikuti keterangan |
| `bacaan <Judul>` | Teks yang diketuk: `label: kunci=Pertanyaan; …`, `perintah:`, `catatan: kunci \| teks`, lalu teks berisi `{kunci: potongan}` |
| `banding`, `teks <Judul>` | Teks yang dibandingkan (`###`, `nilai: baik`), dan bacaan biasa |
| `tulis <id>` | Tugas menulis: `mulai:`, beberapa `periksa:`, lalu `---` dan contoh jadinya |
| `rumpang`, `susun` | Satu kalimat per baris, petunjuknya setelah `//`. Rumpang: `She [[went\|go]] home. // …` |
| `argumen` | `### sisi`, lalu `- klaim \| alasan \| bukti \| keterangan` |
| `peran <Pertanyaan>` | Pilihan `###` yang masing-masing membuka akibatnya |

## Menambah alat 2D

1. Tulis `Alat.buat('nama', isi => { … })` di `aset/alat/<skrip>.js`. Perkakasnya ada di `aset/contoh.js`: `Alat.svg`, `Alat.el`, `Alat.tulis` (angka Indonesia), `Alat.seret`, dan `Alat.lapor` untuk memberi tahu keadaan alat.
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
| `node uji/cek.js halaman ipa` dengan perintah di atas | **Gagal** di `simulasi/ipa`, 4 dari 8 pemeriksaan |
| `node uji/cek.js misi ipa` dengan perintah di atas | **Gagal**, 0 dari 3 misi |
| Semua halaman dan misi, setelah penyebab di bawah diakali di folder sementara | 100 dari 100 pemeriksaan tampilan dan 13 dari 13 simulasi lolos, masing-masing sekitar 1,5 menit |
| Blender lewat `bpy` 4.5.10, `ipa_bulan` 480 × 320 dengan 24 sampel | Lolos, 5 detik render. Gambar ukuran akhir belum dicoba |
| CDN (`cdnjs`, `jsdelivr`) dan server buku resmi (`static-sc.cloudapp.web.id`) | Diblokir pengaturan jaringan cloud |

Penyebab gagalnya: halaman 3D meminta `three/build/three.module.min.js`, padahal paket npm `three@0.188.0` hanya memuat `three.module.js`. Yang terkena `fisika`, `kimia`, `biologi`, dan `ipa`. **Belum dibetulkan di repo.** Yang sudah terbukti cukup: menyalin `three.module.js` menjadi `three.module.min.js` di dalam folder `PUSTAKA`.
