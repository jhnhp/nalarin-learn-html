---
judul: Peluang dan Pemilihan Sampel
ringkasan: Menghitung seberapa mungkin suatu kejadian, mencobanya sampai ribuan kali, lalu menaksir satu sekolah atau seisi kolam dari sampel kecil.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa Matematika Kelas IX (Kemendikbudristek, 2022), Bab 4, halaman 215–282.
Kuis: hanya ada satu paket (20 soal), terhubung lewat baris "soal:".

Pelajaran 4 (Dua Dadu) dan 6 (Dua Kali Mengambil) baru. Empat soal kuis memakai dua dadu dan satu soal memakai pengambilan tanpa pengembalian, tetapi pelajaran lamanya tidak membahas keduanya tersendiri. Pengertian populasi dan sampel digabung ke pelajaran 9, dan salah kaprah tentang peluang ke pelajaran 7. Alamat lama keduanya dialihkan.

Kekeliruan buku (sudah dilihat di gambar halaman PDF resminya). Tidak ada yang mengubah isi pelajaran, jadi hanya dicatat di sini:
- Halaman 238, Gambar 4.14: puncak sumbu frekuensi relatif tertulis 0,1, mestinya 1.
- Halaman 245 no. 5: "grafik fungsi relatif", mestinya "frekuensi relatif".
- Halaman 245 no. 6 menunjuk Gambar 4.20, mestinya Gambar 4.22. Halaman 246 no. 8 menunjuk Gambar 4.22 (a) dan (b), mestinya Gambar 4.24.
- Halaman 251: nomor Tabel 4.7 sudah dipakai di halaman 247.
- Halaman 253 no. 5: tertulis 50 lemparan, tetapi setiap deretnya hanya berisi 40 huruf.
- Halaman 263: judul beritanya 73%, sedangkan 39 dari 54 adalah 72%.

Sumber cerita dan angka di luar buku:
- Buffon: https://gtfp.cs.rhul.ac.uk/pulskamp/Buffon/buffon.html (2.048 permainan yang dimainkan seorang anak; 4.040 lemparan adalah jumlah dari tabelnya).
- Kerrich: https://en.wikipedia.org/wiki/John_Edmund_Kerrich dan https://futilitycloset.com/2021/11/13/just-checking (10.000 lemparan, 5.067 kepala, kamp tawanan di Denmark). Satu sumber lain menulis Belgia, jadi negaranya mengikuti dua sumber ini.
- Penelitian 350.757 lemparan: https://arxiv.org/html/2310.04153v4 dan https://www.uva.nl/en/news/2023/heads-or-tails-pure-chance.
- Literary Digest 1936: https://math.oxford.emory.edu/site/math117/historicalBlunders/ dan https://about.proquest.com/en/blog/2016/That-Time-the-Literary-Digest-Poll-Got-1936-Election-Wrong/.
- Tandai dan tangkap lagi: https://en.wikipedia.org/wiki/Mark_and_recapture.
- Sikap gelas kertas yang dilempar: https://tasks.illustrativemathematics.org/content-standards/tasks/1047 dan https://blogs.acu.edu/cornerstonef13/2013/09/06/cup-drop-results.
Peluang ketiga sikap gelas di alat lempar, tinggi badan 400 siswa di alat sampel, isi kolam di alat kolam, dan soal cerita lain adalah contoh rekaan.

Hitungan yang dicek dengan Python: 160 putaran dengan peluang 1/8 menghasilkan lebih dari 20 pemenang pada 44% percobaan (pelajaran 8), dan sepuluh lemparan koin menghasilkan sedikitnya tujuh angka pada 17% percobaan (pelajaran 7).

Gaya baru dipasang 29 Desember 2026. Alatnya di alat/peluang.js (pelajaran 1 sampai 6) dan alat/sampel.js (pelajaran 7 sampai 10), langkah misinya di uji-alat.js. Di seluruh bab, biru berarti anggota kejadian yang ditanyakan dan jingga berarti sisanya. Stan bazarnya sengaja gratis supaya tidak menyerupai judi.
Semua gambar dirender dari contoh/blender/adegan_peluang9.py (ilustrasi).
Gambar lama pohon-tiga-koin.svg dan dua-dadu.svg dihapus karena diganti alat dan diagram baru. Simulasi sim/percobaan.html dan sim/sampel.html tidak dipakai lagi di bab ini, tetapi jangan dihapus: TKA SMP Matematika 7 masih memakainya.
