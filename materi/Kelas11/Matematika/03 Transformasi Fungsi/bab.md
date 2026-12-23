---
judul: Transformasi Fungsi
ringkasan: Menggeser, mencerminkan, dan meregangkan grafik fungsi, lalu memakainya untuk menulis rumus lintasan bola, sisa obat, dan suhu teh.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa Matematika Kelas XI Edisi Revisi (Kemendikbudristek, 2024), Bab 3, halaman 129–176. Urutannya mengikuti buku: ingat fungsi (131–132), pergeseran (132–143), pencerminan (144–157), peregangan dan pemampatan (158–165), lalu pemodelan (166–172). Uji kompetensinya di halaman 172–175.

Kuis: satu paket di Learn, 20 soal; lihat baris "soal:" di tiap berkas. Di repo Kuis ada dua paket lagi (soal_paket_2.json dan soal_paket_3.json) yang belum disalin ke Learn. Keduanya sudah dicocokkan, dan contoh di sini tidak memakai angka soalnya. Pembagiannya, siap menjadi baris "soal:" kalau paketnya disalin:

| Pelajaran | Paket 2 | Paket 3 |
|---|---|---|
| 1 Fungsi dasar | 1 | 1 |
| 2 Atas dan bawah | 2 | 3 |
| 3 Kanan dan kiri | 3 | 2 |
| 4 Dua pergeseran | 7 | 7 |
| 5 Cermin mendatar | 4 | 9 |
| 6 Cermin tegak | 6, 11 | 4, 14 |
| 7 Meregangkan ke atas | 5 | 5 |
| 8 Meregangkan ke samping | 10, 16 | 6 |
| 9 Urutan | 8, 12, 13, 14, 15 | 10, 11, 12, 13, 15 |
| 10 Dari grafik ke rumus | 9, 17, 18 | 8, 16, 17, 18 |
| 11 Tumbuh dan meluruh | 19, 20 | 19, 20 |

Kekeliruan buku (dicocokkan dengan PDF resmi, 23 Desember 2026):
- Halaman 142 nomor 1: "y − x²", seharusnya y = x² (diluruskan di pelajaran 4).
- Halaman 143 nomor 2b: "y = 2ˣ = 3". Yang dimaksud tidak bisa dipastikan, kemungkinan besar y = 2ˣ − 3 (pelajaran 4).
- Halaman 143 nomor 3: teksnya menulis y = x², tetapi grafik asalnya terbuka ke bawah, jadi y = −x² (pelajaran 4).
- Halaman 163 nomor 11: "secara vertikal dengan faktor b", seharusnya horizontal (pelajaran 8).
- Halaman 173 nomor 5: "y + 3ˣ + 1", seharusnya y = 3ˣ + 1 (pelajaran 9).
- Halaman 174 nomor 8b dan 8c: f(2x) yang pertama seharusnya f(2x − 6) (pelajaran 9).

Perbedaan lambang: buku menulis y = a·f((x − h)/b) + k, jadi b langsung menjadi faktor peregangan horizontal. Soal kuis menulis f(bx), dan faktornya 1/b. Pelajaran 8 menjelaskan keduanya. Rumus di pelajaran 11 memakai cara buku, dengan T sebagai b.

Yang berubah dari bab lama:
- Membaca rumus dari grafik (pelajaran 10) dan memodelkan tumbuh dan meluruh (pelajaran 11) menjadi pelajaran sendiri. Semua alamat lama tetap dipakai.
- Fungsi dasarnya enam, bukan tiga seperti di buku, karena soal kuis juga memakai |x|, √x, dan 1/x.
- Simulasi lama cocokkan-grafik.html pindah dari pelajaran 1 ke rangkuman sebagai latihan acak. Simulasi transformasi-fungsi.html diganti sebelas alat, tetapi berkasnya tetap ada di folder sim.
- Rotasi dan matriks di lembar rangkuman lama dihapus, karena tidak ada di bab ini, baik di buku maupun di kuis.

Cerita D'Arcy Thompson (pelajaran 8): MacTutor, Universitas St Andrews (menjadi profesor di Dundee tahun 1884); Embryo Project, Arizona State University (isi buku On Growth and Form, 1917); dan jurnal Development, 2017 (caranya menjadi dasar geometric morphometrics, dan bentuk paruh burung finch Darwin terbagi menjadi tiga kelompok yang di dalamnya hanya berbeda skala panjang dan tebal). Gambarnya ilustrasi.

Alat 2D ada di alat/transformasi.js, langkah misinya di uji-alat.js. Gambar benda dan latarnya dirender dari contoh/blender/adegan_m11_transformasi.py (ilustrasi), daftarnya di daftar-render-sma-11-mtk3.json.

Angka contoh, bukan data: tarif ojek, jam ramai stasiun, letak bola voli, dosis obat, suhu teh dan sup, banyak bakteri, serta massa zat radioaktif.
