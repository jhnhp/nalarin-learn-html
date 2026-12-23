---
judul: Analisis Data Bivariat
ringkasan: Mencari hubungan dua hal dengan tabel silang dan diagram pencar, mengukurnya dengan koefisien korelasi, lalu meramalkannya dengan garis best-fit.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa Matematika Kelas XI Edisi Revisi (Kemendikbudristek, 2024), Bab 1, halaman 1–80. Seluruh babnya dibaca dari PDF resmi pada 23 Desember 2026 sebelum daftar pelajarannya disusun.
Kuis: satu paket, 20 soal; lihat baris "soal:" di tiap berkas. Dua paket tambahan di repo Kuis juga bisa dikerjakan dengan materi bab ini.

Urutannya mengikuti buku: data kategorikal dan numerikal (halaman 6–10), data bivariat (11–16), tabel silang, matriks, dan frekuensi relatif (17–36), lalu diagram pencar, korelasi, garis best-fit, interpolasi, ekstrapolasi, dan pencilan (36–58). Buku menaruh persamaan garis regresi (65–72) dan koefisien korelasi (72–79) di bagian Pengayaan. Di sini keduanya masuk ke pelajaran biasa (8 dan 9), karena ditanyakan di kuis (10, 11, 12, 15).

Ada 14 pelajaran, lebih banyak daripada bab biasa, karena babnya 80 halaman dan alamat lama tidak dihapus. Kovarians (7), residual (10), dan koefisien determinasi (11) hanya pengayaan: tidak ada di buku dan tidak ditanyakan di kuis, tetapi sudah ada di materi lama.

Istilah mengikuti buku: tabel silang (tabulasi silang, tabel kontingensi), asosiasi, garis best-fit, variabel tersembunyi, interpolasi dan ekstrapolasi. Batas kekuatan r dari Tabel 1.4: sampai 0,3 lemah, sampai 0,7 sedang, lebih dari 0,7 kuat. Paket kuis 2 memasukkan r = 0,7 ke "kuat", jadi pelajaran tidak memakai nilai yang tepat di batas.

Kekeliruan buku (dicocokkan dengan PDF resmi, 23 Desember 2026):
- Halaman 22: matriks disebut membentuk "bangun persegi", seharusnya persegi panjang (dibahas di pelajaran 3).
- Halaman 72: Karl Pearson ditulis hidup 1895–1980. Itu tahun hidup anaknya, Egon. Karl Pearson 1857–1936 (pelajaran 8).
- Halaman 75, Tabel 1.4: tertulis "0,3 < r ≤ −0,7", seharusnya 0,3 < r ≤ 0,7 (pelajaran 8).
- Halaman 74: keterangan Gambar 1.13b berhenti di "r =". Yang dimaksud r = 0. Tidak dibahas.
- Halaman 70: langkah 1 dan 2 untuk Excel sama. Pelajaran 11 menulis langkahnya sendiri.
- Halaman 65–66: jumlah kuadrat ditulis sebagai selisih "x̄ terhadap rata-ratanya", seharusnya x. Tidak dibahas.
- Halaman 56: keempat diagram Anscombe sumbunya ditulis X1 dan y1. Tidak dibahas.
- Halaman 64: sumbu mendatar melompat dari 40 ke 78 tanpa tanda potong. Tidak dibahas.
- Halaman 55: pencilan yang memunculkan korelasi "tidak digunakan". Pelajaran 13 menambahkan: periksa dulu sebabnya, lalu tulis hasilnya dengan dan tanpa titik itu.

Data sungguhan dan sumbernya:
- Kelas berat telur (pelajaran 1): SNI 3926:2023, dari balai pengujian standar instrumen pertanian.
- Panjang telapak kaki dan tinggi badan (2, 11): 149 remaja putri, R² = 0,405, dari jurnal di PubMed Central (PMC3227567).
- Bangau dan bayi di 17 negara (6): jurnal Teaching Statistics 22(2), Juni 2000, halaman 36–38, Tabel 1. r = 0,62 untuk angka aslinya; per 1.000 km² korelasi positifnya hilang.
- Empat kelompok data Anscombe (10): jurnal The American Statistician 27(1), 1973, halaman 17–21.
- Manusia tertinggi 272 cm (12): Guinness World Records.

Cerita penemuan (pelajaran 9), satu untuk bab ini: Galton, dari biji ercis sampai indeks korelasi, lalu Pearson. Tahunnya dari MacTutor (Universitas St Andrews) dan Universitas York. Siapa yang pertama menerbitkan metode kuadrat terkecil dan tahunnya berbeda di beberapa sumber, jadi tidak ditulis.

Data lainnya angka contoh: isi delapan kartu dan berat telur (1), sepuluh siswa (2), pembeli kantin dan klub musik (3), kedai es krim (4), enam lilin (5, 12), kecambah dan lampu (7, 8), kain yang dijemur (7, 8, 9, 10, 12), lima pemain basket (9, 10, 11), tinggi seorang anak (12), delapan warung dan swalayan (13).

Susunan yang berubah dari bab lama:
- Pelajaran 1 (jenis data), 4 (asosiasi), 6 (sebab-akibat), dan 13 (titik berpengaruh) baru, karena ditanyakan di kuis dan dibahas di buku. Sepuluh alamat lama tidak berubah.
- Simulasi lama tabel-silang.html dan garis-best-fit.html diganti alat kelompok, garis, dan pencilan, karena hurufnya terlalu kecil di HP. Berkasnya tidak dihapus.

Alat 2D ada di alat/bivariat.js, langkah misinya di uji-alat.js. Gambar bendanya ilustrasi yang dirender dari contoh/blender/adegan_m11_bivariat.py.
