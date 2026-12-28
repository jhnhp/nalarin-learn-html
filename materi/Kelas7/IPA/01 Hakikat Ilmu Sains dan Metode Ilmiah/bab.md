---
judul: Hakikat Ilmu Sains dan Metode Ilmiah
ringkasan: Hipotesis dan metode ilmiah, keselamatan di laboratorium, besaran dan satuan, alat ukur, variabel percobaan, grafik, dan cara menyimpulkan dengan jujur.
status: lengkap
---
Catatan untuk penulis. Bagian ini tidak tampil di situs.

Sumber: buku siswa IPA Kelas VII Edisi Revisi (Kemendikbudristek, 2023), Bab I, halaman 1–44.
Kuis: satu paket, 20 soal; lihat baris "soal:" di tiap berkas. Paket 2 dan 3 hanya ada di aplikasi Kuis; petanya di bawah.
Rencana menulis 9 pelajaran. Dipecah menjadi 10, karena 17 dari 60 soal menanyakan satuan dan separuhnya luas, volume, kecepatan, dan massa jenis. Pelajaran 4 dan 6 baru; delapan alamat lainnya tidak berubah.
Benang merah: percobaan parasut mainan dirancang di pelajaran 7, digambar grafiknya di pelajaran 8, dan disimpulkan di pelajaran 9.

Kekeliruan buku (dicocokkan dengan gambar halaman PDF resmi, 28 Desember 2026). Yang diberi nomor pelajaran sudah diluruskan di sana; yang lain hanya dihindari:
- 11: simbol bahaya masih berlatar jingga, bentuk lama sebelum GHS (pelajaran 2). Di Uni Eropa bentuk lama tidak dipakai lagi sejak 1 Juni 2017: https://www.bmimi.gv.at/en/topics/climate-environment/chemicals-policy-biocide/hazard-pictograms.html
- 17–18: awan disebut uap air. Awan adalah titik-titik air dan es.
- 22–23: contoh percobaan pupuk, tetapi pupuknya tidak ada di daftar bahan dan di langkahnya (pelajaran 7).
- 27: lambang kandela ditulis Cd; seharusnya cd (pelajaran 3).
- 37: titik Gambar 1.20 (57,5; 52,5; 50) tidak sama dengan Tabel 1.8 di halaman 36 (58; 53; 51) (pelajaran 8).
- 37: sumbu tegak Gambar 1.19 mulai dari 56, jadi selisihnya tampak jauh lebih besar. Datanya 62, 58, 60, 61 (pelajaran 9).
- 37: grafik pengguna internet disebut 24 tahun; keterangan gambarnya 11 tahun.
- 38: teks menyebut 1880–2022, keterangan gambarnya 1880–2020.
- 39: Gambar 1.23 tentang hidrogen peroksida (H2O2), tetapi sumbunya ditulis H2O.
- 40: turun 3 °C disebut antara menit ke-2 dan ke-3; menurut tabelnya antara menit ke-2 dan ke-4 (pelajaran 9).

Cerita (pelajaran 1), satu untuk bab ini: Ignaz Semmelweis, Wina 1840–1848. Angka 98,4 dan 36,2 (1840–1846) serta 12,7 dan 13,3 (1848) dari 1.000 kelahiran dari Loudon 2013; di pelajaran dibulatkan. Alasan udara kotor diragukan, kematian rekannya, dan penolakan dari Science History Institute. Gambarnya ilustrasi buatan sendiri.

Fakta yang dipakai alat, tetapi tidak bertautan di pelajaran:
- Waktu jatuh parasut dihitung, bukan diukur: percepatan = g − ½ρCdA v²/m, dengan ρ = 1,2 kg/m³ dan Cd = 1,3. Untuk 3 m dan 10 g hasilnya 1,6; 2,3; 3,1; 3,8; 4,5 s pada lebar 20 sampai 60 cm. Kalau suatu saat ada data percobaan sungguhan, ganti angkanya di alat "parasut", "titik", "simpul", tabel pelajaran 8, dan kedua grafiknya.
- Batas mencuri start 0,1 detik: tautannya di pelajaran 5. Makalah yang sama mencatat median waktu reaksi 0,129 detik di kejuaraan dunia 2022; tidak dipakai karena berlaku untuk nomor tertentu saja.

Angka dan benda contoh: gelang lompat dan sepuluh datanya (pelajaran 9), massa apel, batu, dan mangga, ukuran biji kopi, kancing, tutup botol, kawat, karton, dan manik, serta waktu jatuh tiga jenis kain di gambar batang-garis (pelajaran 8).

Alat, langkah ujinya di uji-alat.js:
- alat/cara.js (pelajaran 1 dan 2): "tabung" (isinya dua tali yang melewati satu cincin; model A dua tali lurus, B dua tali menyilang), "cabang", "bahaya", "rak".
- alat/satuan.js (pelajaran 3 dan 4): "rakit", "tangga", "kubik", "laju" (mobil berjalan satu detik sungguhan).
- alat/ukur.js (pelajaran 5 dan 6): "batu", "neraca", "reaksi", "sorong" (nonius 10 garis, 0,1 mm), "mikrometer". Waktu reaksi ikut dipengaruhi layar dan HP, jadi hanya untuk dibandingkan dengan diri sendiri.
- alat/percobaan.js (pelajaran 7 sampai 9): "parasut", "pilah", "titik", "buang", "simpul". Parasutnya digambar kira-kira tiga kali lebih besar daripada dindingnya.

Gambar: dari Blender, adegannya di contoh/blender/adegan_ilmiah7.py (pembuka dan cerita) dan adegan_ilmiah7_alat.py (benda alat), ukuran akhirnya di contoh/blender/daftar-render.json. Jangka sorong dan mikrometernya memakai bentuk yang sama dengan bab Pengukuran Kelas 10 (adegan_ipa10_ukur.py). Diagram SVG digambar kode. Simbol bahaya digambar ulang menurut GHS.

Peta paket kuis yang tidak dipasang di Learn (paket:nomor → pelajaran):
- 1: 2:1, 3:1, 3:5
- 2: 2:2, 2:5, 2:16, 3:2, 3:4, 3:15, 3:16
- 3: 2:3, 2:4, 2:7, 3:3, 3:6, 3:7
- 4: 2:13, 2:14, 2:19, 3:13
- 5: 2:17, 3:17
- 6: 2:8, 2:9, 2:10, 3:8, 3:9, 3:10
- 7: 2:6, 2:11, 2:12, 3:11, 3:12, 3:18
- 8: 2:15, 2:20, 3:14
- 9: 2:18, 3:19, 3:20
