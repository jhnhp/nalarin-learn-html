---
judul: Vektor
ringkasan: Besaran yang punya arah, dari petunjuk jalan di kampung sampai perahu di sungai, kapal tunda, dan kunci roda.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa Fisika Kelas XI (Kemendikbudristek, 2022), Bab 1, halaman 1–26. Seluruh bab dibaca di PDF resmi sebelum daftar pelajarannya disusun.
Kuis: paket 1 (20 soal), lihat baris "soal:" di tiap berkas. Paket 2 dan 3 ada di repo Kuis dan belum disalin ke sini saat bab ini ditulis.
Ke-60 soal dari ketiga paket sudah dikerjakan dengan rumus di pelajaran bab ini, dan semuanya cocok dengan kuncinya.

Pelajaran yang menjawab soal paket 2 dan 3:

| Pelajaran | Paket 2 | Paket 3 |
|---|---|---|
| 1 Skalar dan vektor | 1 | 1 |
| 2 Vektor negatif dan kelipatan | 2 | 2 |
| 3 Penjumlahan dengan gambar | | 4 |
| 4 Rentang resultan | 6 | 6 |
| 5 Komponen vektor | 3 | 3 |
| 6 Besar dan arah dari komponen | 14 | 14 |
| 7 Vektor di ruang | 4, 5, 10 | 5, 10 |
| 8 Menjumlahkan lewat komponen | 7, 13, 17 | 9, 13, 17, 18 |
| 9 Rumus kosinus dan sinus | 8, 9, 16 | 7, 8 |
| 10 Kesetimbangan dan tegangan tali | 15, 19, 20 | 15 |
| 11 Perkalian titik dan usaha | 11, 18 | 11, 12, 19 |
| 12 Perkalian silang dan momen gaya | 12 | 16, 20 |

Kekeliruan buku (dicocokkan dengan PDF resmi, 24 Desember 2026):
- Halaman 5: besar vektor disebut "dapat bernilai 0 dan selalu bernilai positif". Yang benar, besar vektor nol atau positif, tidak pernah negatif (pelajaran 1).
- Halaman 6: subbab "Menggambar Vektor" diberi nomor 1, padahal nomor 1 sudah dipakai. Seharusnya nomor 2.
- Halaman 12: teksnya menunjuk Gambar 1.19, padahal gambarnya bernomor 1.21.
- Halaman 13: tertulis "Phytagoras", seharusnya Pythagoras.
- Halaman 15: pada metode jajargenjang tertulis "perpotongan proyeksi masing-masing vektor". Yang dimaksud adalah perpotongan garis yang sejajar dengan vektor yang lain.
- Halaman 18, persamaan 1.3: tertulis Fy/Fx, seharusnya komponen resultannya, yaitu FRy/FRx (pelajaran 8). Lambang alfa di halaman 18–19 juga dipakai untuk tiga sudut yang berbeda.
- Halaman 23: momen gaya disebut memerlukan gaya yang tegak lurus terhadap perpindahan. Seharusnya terhadap lengannya (pelajaran 12). Lambang r dipakai untuk perpindahan di persamaan 1.8 dan untuk lengan di persamaan 1.9.
- Halaman 23, Gambar 1.35: panah gaya 180.000 N digambar lebih panjang daripada panah 880.000 N.
- Halaman 26 nomor 4: "arah 60° dari arah tendanya" bisa dibaca dengan dua cara.

Dari buku: percobaan dua pegas (halaman 20–21) menjadi alat tiga gaya, tali kemah, dan meja gaya; pertanyaan halaman 23 tentang perkalian skalar yang negatif dijawab di pelajaran 11.

Yang tidak dijelaskan di buku tetapi ditanyakan di kuis, jadi tetap diajarkan: rentang resultan (pelajaran 4), besar vektor di ruang (pelajaran 7; buku hanya menuliskan bentuknya di persamaan 1.2), kesetimbangan dan tegangan tali (pelajaran 10), serta perkalian titik dan silang lewat komponen (pelajaran 11 dan 12).

Susunan yang berubah dari bab lama:
- Vektor negatif, rentang resultan, besar dan arah dari komponen, vektor di ruang, serta rumus kosinus dan sinus menjadi pelajaran sendiri. Kedelapan alamat pelajaran lama tetap dipakai.
- Simulasi lama di folder sim/ diganti alat baru, karena hurufnya terlalu kecil di HP. Berkasnya tetap ada; perkalian.html dan komponen.html masih dipakai TKA SMA Matematika Tingkat Lanjut bab Vektor.

Sumber angka dan cerita:
- Rambu dan arah angin (pelajaran 1): BMKG Banyuwangi.
- Pertunjukan 22.580 drone (pelajaran 2): Guinness World Records.
- Sejarah penjumlahan vektor (pelajaran 3): Linda Hall Library tentang Simon Stevin; Universitas North Carolina, A Tale of Two Vectors; Trinity College Dublin tentang jembatan Broome; Smithsonian Libraries, Elements of Vector Analysis; kamus istilah MacTutor.
- Komponen angin dan arah dari dua sumbu (pelajaran 5–6): MST Radar Facility NERC; spesifikasi Gamepad W3C; dokumentasi sensor Android.
- Drone pengantar darah di Rwanda (pelajaran 7): ITU.
- Gerak tetikus dan navigasi duga (pelajaran 8): MDN, MouseEvent.movementX; Smithsonian, Time and Navigation.
- Tenaga tarik kapal tunda di Indonesia dan bentuk molekul air (pelajaran 9): Riviera Maritime Media; LibreTexts Chemistry.
- Andongan kabel dan tabel tali pengangkat (pelajaran 10): Jurnal Electrical Technology UISU; OSHA 1918 Appendix II.
- Sistem rekomendasi (pelajaran 11): Google for Developers.
- Torsi mur roda 80–120 N·m (pelajaran 12): Carmudi. Arah hadap permukaan 3D: OpenGL Wiki, Khronos.
Alamat lengkapnya ada di tiap pelajaran.

Alat 2D ada di alat/vektor.js, langkah misinya di uji-alat.js. Lab 3D: sim/drone.js (pelajaran 7) dan sim/silang.js (pelajaran 12). Gambar benda dan latarnya dirender dari contoh/blender/adegan_f11_vektor.py, daftarnya daftar-render-sma-11-fis1.json (ilustrasi). Besar gaya, jarak, dan ukuran bendanya adalah angka contoh.
Arti warna di seluruh bab: biru gaya atau vektor pertama, jingga perpindahan atau vektor kedua, hijau komponen atau kecepatan, ungu resultan dan hasil kali silang.
