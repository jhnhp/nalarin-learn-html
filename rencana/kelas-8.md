# Rencana tulis ulang Kelas 8

Dibuat 23 Desember 2026. Isinya urutan dan daftar pelajaran untuk menulis ulang 13 bab Kelas 8. Cara mengerjakan satu bab, standar isi, dan arti kolomnya sama dengan [rencana Kelas 7](kelas-7.md#cara-mengerjakan-satu-bab); yang ditulis di sini hanya yang berbeda.

Yang tidak berubah: soal dan kunci kuis, nama folder bab, dan alamat pelajaran lama.

## Urutan dan status

Matematika didahulukan supaya bahan TKA SMP siap lebih awal ([keputusan 3](nalarin-learn.md#2-keputusan), memakai rekomendasinya). Di tiap mapel, bab semester genap lebih dulu. Pembagian semesternya masih dugaan dari urutan bab di buku.

| | Tahap | Bab | Pelajaran | Halaman buku |
|---|---|---|---:|---|
| ☑ | 1 | Matematika 1 Bilangan Berpangkat | 10 | 1–44 |
| ☑ | 2 | Matematika 4 Relasi dan Fungsi | 9 | 137–206 |
| ☑ | 2 | Matematika 5 Persamaan Garis Lurus | 11 | 207–254 |
| ☑ | 2 | Matematika 6 Statistika | 8 | 255–288 |
| ☑ | 3 | Matematika 2 Teorema Pythagoras | 10 | 45–96 |
| ☑ | 3 | Matematika 3 Persamaan dan Pertidaksamaan Linear | 10 | 97–136 |
| ☑ | 4 | IPA 5 Gelombang dan Cahaya | 11 | 135–162 |
| ☑ | 4 | IPA 6 Pemisahan Campuran | 10 | 163–190 |
| ☑ | 4 | IPA 7 Tanah bagi Kehidupan Berkelanjutan (gambarnya masih pratinjau) | 9 | 191–226 |
| ☑ | 5 | IPA 1 Sistem Pencernaan dan Peredaran Darah (gambarnya masih pratinjau) | 10 | 1–48 |
| ☑ | 5 | IPA 2 Sistem Pernapasan dan Ekskresi (gambarnya masih pratinjau) | 11 | 49–74 |
| ☑ | 5 | IPA 3 Usaha, Energi, dan Pesawat Sederhana (gambarnya masih pratinjau) | 11 | 75–104 |
| ☑ | 5 | IPA 4 Tekanan pada Zat (gambarnya masih pratinjau) | 10 | 105–134 |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, dan tulis ✔ di belakang judulnya setelah masuk `main`.

## Yang berbeda dari Kelas 7

- Setiap bab hanya punya satu paket kuis, 20 soal, dan sama dengan yang ada di repo Kuis.
- Kode bersama (`scripts/`, `js/`, `css/`, `contoh/`) dipasang di Tahap 1 Kelas 7. Di sini hanya dipakai.
- **Alamat** adalah nama berkas pelajaran tanpa nomornya. Semuanya alamat lama, kecuali yang ditandai *baru*.
- **Soal** adalah usul peta dari membaca soalnya. Peta akhirnya ditulis di `bab.md` saat babnya dikerjakan.

## Matematika

### Matematika 1 · Bilangan Berpangkat

Sepuluh pelajaran, soal, dan hitungannya tetap ([petanya](nalarin-learn.md#7-dua-bab-percontohan)). Yang ditambah: teka-teki pembuka, satu alat di setiap pelajaran, dan contoh bertahap. Simulasi lama `pola-pangkat` (pelajaran 4) dan `skala-semesta` (pelajaran 5) tetap.

**Gambar Blender:** 13 adegan `k8_*` di `contoh/blender/adegan_kelas8.py`, sudah dirender ukuran akhir. Garis bilangan, tangga pangkat, geseran koma, dan simulasi `skala-semesta` tetap digambar kode.

### Matematika 4 · Relasi dan Fungsi

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Relasi dan Cara Menyajikannya | `memahami-konsep-relasi` | 7 | Siapa suka jajanan apa: panah, titik, dan pasangan sekaligus |
| 2 | Kapan Relasi Menjadi Fungsi | `definisi-fungsi-pemetaan` | 1, 11, 13 | Mesin minuman yang satu tombolnya mengeluarkan dua minuman, lalu simulasi lama `diagram-panah` |
| 3 | Domain, Kodomain, dan Range | `domain-kodomain-range` | 3, 8 | Saring anggota yang benar-benar terpakai |
| 4 | Menghitung Nilai Fungsi | `notasi-dan-rumus-fungsi` | 2, 10, 14 | Simulasi lama `mesin-fungsi` |
| 5 | Menebak Rumus Fungsi | `menentukan-bentuk-fungsi` | 4, 9, 15 | Mesin tertutup: masukkan angka, tebak rumusnya |
| 6 | Korespondensi Satu-Satu | `korespondensi-satu-satu` | 5, 6, 16 | Pasangkan kunci dan loker, lalu hitung semua caranya |
| 7 | Grafik Fungsi | `grafik-fungsi-linear` | – | Titik demi titik sampai garisnya terlihat |
| 8 | Fungsi dalam Kehidupan | `penerapan-fungsi-kehidupan` | 12, 17, 18, 19, 20 | Tarif, ongkos kirim, dan pesan sandi yang dibalik |
| 9 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 7 adegan di `contoh/blender/adegan_kelas8.py`, sudah dirender ukuran akhir.

### Matematika 5 · Persamaan Garis Lurus

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Persamaan dan Grafiknya | `bentuk-umum-grafik-pgl` | 3, 6, 14 | Titik yang memenuhi persamaan ternyata berbaris |
| 2 | Kemiringan | `pengertian-kemiringan-gradien` | 5, 12, 13 | Tanjakan mana yang lebih berat? |
| 3 | Kemiringan dari Dua Titik | `menghitung-gradien-dua-titik` | 4 | Simulasi lama `dua-titik` |
| 4 | Membaca Kemiringan dari Persamaan | `menentukan-gradien-dari-persamaan` | 1, 2 | Simulasi lama `garis-mc` |
| 5 | Garis dari Satu Titik dan Kemiringan | `persamaan-garis-gradien-titik` | 7 | Garis yang diputar pada satu paku |
| 6 | Garis dari Dua Titik | `persamaan-garis-dua-titik` | 8, 9 | Dua struk, satu tarif |
| 7 | Garis Sejajar | `hubungan-garis-sejajar` | 10, 15 | Rel yang tidak pernah bertemu |
| 8 | Garis Tegak Lurus | `hubungan-garis-tegak-lurus` | 11, 16 | Putar garis 90°, lihat kemiringannya |
| 9 | Titik Potong Dua Garis | `titik-potong-dua-garis` | – | Kapan dua tarif sama mahal? |
| 10 | Garis dalam Kehidupan | `penerapan-pgl-kontekstual` | 17, 18, 19, 20 | Arti kemiringan dan titik awal di dunia nyata |
| 11 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 7 adegan di `contoh/blender/adegan_kelas8.py`, sudah dirender ukuran akhir.

### Matematika 6 · Statistika

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Mean | `ukuran-pemusatan-mean` | 1, 6, 7, 9, 15 | Papan jungkat-jungkit yang seimbang di mean |
| 2 | Median dan Modus | `ukuran-pemusatan-median-modus` | 2, 3, 5, 8, 16, 17 | Simulasi lama `pusat-data` |
| 3 | Pencilan | `pengaruh-pencilan-outlier` | 14, 18 | Satu gaji raksasa masuk. Siapa yang bergeser? |
| 4 | Jangkauan | `ukuran-penyebaran-jangkauan` | 4 | Dua kelas, rata-ratanya sama |
| 5 | Kuartil dan Jangkauan Antarkuartil | `kuartil-data-tunggal`, `jangkauan-interkuartil-iqr` | 10, 11 | Barisan data yang dipotong empat |
| 6 | Diagram Kotak Garis | `diagram-kotak-garis-boxplot` | 12, 13 | Simulasi lama `kuartil` |
| 7 | Membandingkan Dua Data | `interpretasi-pengambilan-keputusan` | 19, 20 | Pilih pemain dari datanya |
| 8 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 4 adegan alat di `adegan_kelas8.py` dan 7 gambar pembuka di `adegan_sampul8.py`, sudah dirender ukuran akhir.

**Pola bab:** setiap pelajaran selain rangkuman dibuka dengan gambar pemandangan 1440 x 760 yang juga menjadi `sampul`, dan punya 3 cek pemahaman. Ini mengikuti materi SMA.

### Matematika 2 · Teorema Pythagoras

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Teorema Pythagoras | `sejarah-pembuktian-luas` | 1 | Sudah jadi di `contoh/naskah/matematika.md`, beserta tiga alatnya |
| 2 | Mencari Sisi yang Belum Diketahui | `menghitung-hipotenusa-sisi-tegak` | 2, 14 | Mana sisi miringnya? Segitiganya diputar-putar |
| 3 | Tripel Pythagoras | `tripel-pythagoras` | 3 | Tali bersimpul 12 untuk membuat sudut siku-siku |
| 4 | Lancip, Siku-Siku, atau Tumpul | `kebalikan-teorema-pythagoras` | 4 | Tarik sisi terpanjang, lihat sudutnya |
| 5 | Segitiga 45°-45°-90° | `segitiga-istimewa-45-45-90` | 5, 11 | Persegi yang dilipat. Simulasi lama `persegi-sisi` |
| 6 | Segitiga 30°-60°-90° | `segitiga-istimewa-30-60-90` | 6, 10 | Segitiga sama sisi yang dibelah |
| 7 | Jarak Dua Titik | `jarak-dua-titik-cartesius` | 9, 17, 18 | Simulasi lama `jarak-titik` |
| 8 | Pythagoras di Sekitarmu | `penerapan-pythagoras-2d-3d` | 7, 8, 12, 13, 15, 19, 20 | Gambar dulu, baru hitung |
| 9 | Diagonal Ruang | `diagonal-ruang` *baru* | 16 | Tongkat terpanjang yang muat di kotak; 3D |
| 10 | Rangkuman | `ringkasan-peta-konsep` | – | – |

### Matematika 3 · Persamaan dan Pertidaksamaan Linear

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Kalimat yang Belum Tentu Benar | `konsep-kalimat-terbuka-plsv` | 1 | Pilah kalimat: benar, salah, atau tergantung |
| 2 | Menjaga Timbangan Seimbang | `konsep-kesetaraan-persamaan` | 2 | Alat `neraca`, pengganti simulasi lama `timbangan` |
| 3 | Menyelesaikan Persamaan | `menyelesaikan-plsv-bertahap` | 3 | Buka bungkusnya dari yang paling luar |
| 4 | Kurung dan Pecahan | `plsv-tanda-kurung-pecahan` | 7, 8 | Dua cara, satu jawaban |
| 5 | Paling Sedikit, Paling Banyak | `konsep-pertidaksamaan-linear` | 4 | Rambu tinggi maksimal dan umur minimal |
| 6 | Garis Bilangan | `grafik-himpunan-solusi-ptlsv` | 6 | Alat `garis`: bulatan kosong atau penuh |
| 7 | Kenapa Tandanya Berbalik | `sifat-ptlsv-pembalikan-tanda` | 5, 9, 10 | Kalikan −1, lihat letak dua titik bertukar; simulasi lama `pertidaksamaan` |
| 8 | Persamaan dari Cerita | `pemodelan-soal-cerita-plsv-ptlsv` | 11, 15, 17, 19 | Dari kalimat ke persamaan, sepotong demi sepotong |
| 9 | Pertidaksamaan dari Cerita | `soal-cerita-pertidaksamaan` *baru* | 12, 13, 14, 16, 18, 20 | Dibulatkan ke atas atau ke bawah? |
| 10 | Rangkuman | `ringkasan-peta-konsep` | – | – |

## IPA

Setiap bab IPA punya satu cerita penemuan yang bersumber. Kolom terakhir hanya usul; ceritanya dipilih setelah sumbernya ketemu.

### IPA 5 · Gelombang dan Cahaya

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Getaran | `getaran-frekuensi-periode` | 1, 7 | Dua ayunan di taman, lalu bandul: apa yang mengubah periodenya? |
| 2 | Gelombang Transversal dan Longitudinal | `karakteristik-gelombang` | 2 | Bola di tengah ombak, lalu tali bermanik dan slinki |
| 3 | Cepat Rambat Gelombang | `besaran-kecepatan-gelombang` | 8, 15, 17, 18 | Kirim gelombang di tali longgar dan tali tegang |
| 4 | Bunyi | `karakteristik-bunyi` | 3, 19 | Pukul delapan pipa bambu, lalu cari bunyi yang tidak kita dengar |
| 5 | Gema, Gaung, dan Sonar | `pemantulan-bunyi` | 4, 9, 10, 20 | Petakan dasar laut dengan pantulan bunyi |
| 6 | Cahaya, Warna, dan Cermin Datar | `sifat-cahaya-cermin-datar` | 13 | Buah di bawah lampu berwarna, lalu sinar laser ke sasaran; **cerita**: dari mana cahaya penglihatan datang |
| 7 | Cermin Cekung dan Cembung | `cermin-cekung-cembung` | 11 | Dua sisi sendok, lalu geser lilin di depan cermin |
| 8 | Pembiasan | `pembiasan-hukum-snellius` | 5 | Sedotan patah di gelas, lalu laser ke air, kaca, dan intan |
| 9 | Lensa | `lensa-cembung-cekung` | – | Panah yang berbalik, lalu lilin, lensa, dan layar |
| 10 | Mata dan Alat Optik | `mata-alat-optik` | 6, 12, 14, 16 | Pasang kacamata yang tepat |
| 11 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 32 gambar dari `contoh/blender/adegan_gelombang8.py`, sudah dirender ukuran akhir.

### IPA 6 · Pemisahan Campuran

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Larutan, Koloid, dan Suspensi | `campuran-larutan-suspensi` | 1, 2, 5, 12 | Senter menembus tiga gelas |
| 2 | Melarutkan Zat | `melarutkan-zat` *baru* | 7, 11 | Lomba melarutkan gula, lalu garam di atas timbangan |
| 3 | Mengayak, Memakai Magnet, dan Menyaring | `filtrasi-penyaringan` | 3, 6, 19, 20 | Ayakan dengan lubang yang bisa diubah, lalu dua koin dan satu magnet |
| 4 | Menguapkan dan Mengkristalkan | `kristalisasi-evaporasi` | 4 | Tambak garam, lalu dua larutan yang didinginkan |
| 5 | Distilasi (Penyulingan) | `distilasi-penyulingan` | 8, 9, 15, 17, 18 | Suling minyak nilam, lalu ganti labu saat suhunya naik |
| 6 | Menyublim dan Menghablur | `sublimasi` | – | Kapur barus yang mengecil, lalu tiga cawan di udara terbuka |
| 7 | Kromatografi Kertas | `kromatografi-kertas` | 10 | Pena siapa yang menulis surat?; **cerita**: dari tabung kapur ke kertas saring |
| 8 | Dekantasi, Sentrifugasi, dan Ekstraksi | `ekstraksi-dekantasi-sentrifugasi` | 13, 14 | Putar tabung darah, lalu tutup keran corong pisah tepat waktu |
| 9 | Menyusun Urutan dan Mengolah Air | `pengolahan-limbah-air` | 16 | Dari sungai ke keran, lalu empat zat di satu mangkuk |
| 10 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 41 gambar dari `contoh/blender/adegan_campuran8.py`, sudah render akhir.

### IPA 7 · Tanah bagi Kehidupan Berkelanjutan

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Hidup dari Tanah | `peran-tanah-ekosistem` | 16 | Hilangkan semua tanah dari meja sarapan, lalu pintu air di kebun gambut |
| 2 | Dari Batu Menjadi Tanah | `proses-pembentukan-tanah` | – | Pecahkan satu batu, lalu mesin waktu 10.000 tahun |
| 3 | Isi Segenggam Tanah | `komponen-penyusun-tanah` | 7 | Bongkar 100 cm³ tanah dengan air, oven, dan tanur |
| 4 | Lapisan Tanah | `profil-horizon-tanah` | 1, 9, 17, 18 | Gali sampai batu, lalu hujan yang mencuci unsur hara |
| 5 | Tekstur dan Pori | `sifat-fisika-tanah` | 2, 3, 8, 15 | Tanah dikocok di stoples, lalu siram empat tabung (pengganti `infiltrasi`) |
| 6 | Asam, Basa, dan Unsur Hara | `sifat-kimia-tanah` | 10 | Tabur kapur, lihat pH, jagung, dan hortensianya |
| 7 | Makhluk di Dalam Tanah | `biologi-tanah-mikroba` | 5, 11, 13 | Perbesar tanah seribu kali, lalu pot tanpa nitrogen; **cerita**: Darwin menunggu cacing 29 tahun |
| 8 | Erosi dan Cara Mencegahnya | `degradasi-dan-konservasi-tanah` | 4, 6, 12, 14, 19, 20 | Hujan setahun di satu lereng (pengganti `erosi`) |
| 9 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 39 gambar dari `contoh/blender/adegan_tanah8.py`, baru pratinjau. Render akhirnya: `python3 contoh/blender/render_akhir.py "Kelas8/IPA/07"`, lalu `node scripts/bangun.js`.

### IPA 1 · Sistem Pencernaan dan Peredaran Darah

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Zat Gizi dan Uji Makanan | `nutrisi-uji-makanan` | 1, 2, 7, 16 | Empat uji untuk delapan makanan, lalu susun sepiring sarapan (pengganti `sarapan-gizi`) |
| 2 | Perjalanan Makanan | `saluran-pencernaan-organ` | 8 | Ikuti sepotong roti selama 28 jam, lalu menelan sambil terbalik |
| 3 | Enzim Pencernaan | `kelenjar-enzim-pencernaan` | 3, 9, 19, 20 | Atur suhu dan pH tiga enzim, lalu bedakan kerja empedu dan lipase |
| 4 | Penyerapan di Usus Halus | `pencernaan-mekanik-kimiawi` | 10 | Tambah lipatan, vili, dan mikrovili, lalu kunyah sampai halus |
| 5 | Gangguan Pencernaan | `gangguan-pencernaan` | 11 | Atur serat, minum, dan infeksi di usus besar, lalu cari organ yang bermasalah |
| 6 | Isi Darah dan Golongan Darah | `komponen-darah-golongan` | 4, 6 | Putar tabung darah, lalu kenali golongan empat sampel dan beri darah yang aman |
| 7 | Jantung | `anatomi-fisiologi-jantung` | 12, 17, 18 | Satu denyut yang diperlambat, dengan bunyi lup-dup |
| 8 | Pembuluh dan Peredaran Darah | `pembuluh-darah-sirkulasi` | 5, 13, 15 | Ikuti satu sel darah merah (pengganti `peredaran-darah`), lalu pompa di betis; **cerita**: hitungan Harvey |
| 9 | Tekanan Darah dan Gangguannya | `tekanan-darah-gangguan-darah` | 14 | Pompa mansetnya dan dengarkan arterinya |
| 10 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 32 gambar dari `contoh/blender/adegan_cerna8.py`, baru pratinjau. Render akhirnya: `python3 contoh/blender/render_akhir.py "Kelas8/IPA/01"`, lalu `node scripts/bangun.js`.

### IPA 2 · Sistem Pernapasan dan Ekskresi

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Jalan Udara | `organ-saluran-pernapasan` | 1, 2, 7 | Menelan sambil tertawa, lalu lihat silia menyapu debu |
| 2 | Kenapa Udara Mau Masuk | `mekanisme-pernapasan-dada-perut` | 8, 9 | Botol, balon, dan karet sebagai rongga dada (pengganti `model-paru`) |
| 3 | Seberapa Banyak Udara di Paru-Paru | `volume-kapasitas-paru` | – | Tiup spirometer lonceng yang menggambar napasmu |
| 4 | Pertukaran Gas | `pertukaran-gas-respirasi-sel` | 3, 17, 18 | Lepaskan molekulnya di paru-paru dan di otot kaki, lalu tebalkan dindingnya |
| 5 | Rokok dan Penyakit Paru-Paru | `gangguan-pernapasan` | 6, 10, 11, 15 | Karbon monoksida dan oksigen berebut 100 tempat di hemoglobin |
| 6 | Membuang Sisa | `konsep-ekskresi-organ` | – | Pasangkan tujuh zat dengan pintu keluarnya |
| 7 | Ginjal dan Nefron | `anatomi-ginjal-nefron` | 5 | Perbesar ginjal sampai satu nefron, lalu ikuti setetes darah |
| 8 | Dari Darah Menjadi Urine | `proses-pembentukan-urine` | 12, 13, 19, 20 | Jalankan tiga tahap di nefron, lalu atur minum dan cuaca (pengganti `keseimbangan-air`) |
| 9 | Kulit, Hati, dan Paru-Paru | `organ-ekskresi-lain` | 4, 14 | Berlari di udara lembap: keringatnya menguap atau menetes? |
| 10 | Gangguan Ginjal | `gangguan-ekskresi` | 16 | Cuci darah jam demi jam di satu serat; **cerita**: mesin buatan Willem Kolff |
| 11 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 32 gambar dari `contoh/blender/adegan_napas8.py`, baru pratinjau. Render akhirnya: `python3 contoh/blender/render_akhir.py "Kelas8/IPA/02"`, lalu `node scripts/bangun.js`.

### IPA 3 · Usaha, Energi, dan Pesawat Sederhana

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Usaha | `konsep-usaha-ilmiah` | 1, 2 | Dorong tembok, bawa galon, angkat galon; usahanya digambar sebagai luas kotak |
| 2 | Energi Kinetik dan Potensial | `energi-kinetik-potensial` | 3, 8, 9, 16 | Rem motor pada dua kecepatan, lalu pindahkan garis nol sebuah pot |
| 3 | Kekekalan Energi | `kekekalan-energi-mekanik` | 13, 15 | Tiga lintasan luncur (pengganti `energi-lintasan`); **cerita**: Joule dan air yang diaduk beban jatuh |
| 4 | Daya dan Efisiensi | `konsep-daya-efisiensi` | 6, 7, 19, 20 | Naik tangga pelan atau cepat, lalu kincir air dan lampunya |
| 5 | Pesawat Sederhana | `prinsip-pesawat-sederhana` | – | Karung 500 N naik ke rak lewat mesin di dalam kotak |
| 6 | Tuas | `tuas-pengungkit` | 10, 14, 17, 18 | Geser tumpu, beban, dan kuasanya; golongkan sembilan alat di rumah |
| 7 | Bidang Miring, Baji, dan Sekrup | `bidang-miring-sekrup` | 5, 11 | Papan pendek atau panjang, lalu ulir baut yang diluruskan |
| 8 | Katrol | `katrol-tetap-bebas-majemuk` | 4, 12 | Lima susunan katrol, tariknya dengan jari |
| 9 | Roda Berporos dan Gir | `roda-bergandar-gir` | – | Pindahkan rantai sepeda ke gir yang lain |
| 10 | Tuas di Tubuhmu | `pesawat-sederhana-tubuh-manusia` | – | Otot bisep, siku, dan tas belanja |
| 11 | Rangkuman | `ringkasan-peta-konsep` | – | – |

**Gambar Blender:** 40 gambar dari `contoh/blender/adegan_usaha8.py`, baru pratinjau. Render akhirnya: `python3 contoh/blender/render_akhir.py "Kelas8/IPA/03"`, lalu `node scripts/bangun.js`.

### IPA 4 · Tekanan pada Zat

| # | Pelajaran | Alamat | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Tekanan | `tekanan-zat-padat` | 1, 2, 3, 8, 14, 17, 18 | Satu paku atau seratus paku |
| 2 | Tekanan di Dalam Air | `tekanan-hidrostatis` | 5, 7, 12, 19, 20 | Botol berlubang tiga, lalu alat ukur penyelam |
| 3 | Bejana Berhubungan | `hukum-utama-hidrostatis-bejana` | – | Miringkan bejananya, lalu tuangi minyak |
| 4 | Hukum Pascal | `hukum-pascal` | 4, 11, 16 | Pompa dongkraknya sampai mobil naik |
| 5 | Gaya Apung | `hukum-archimedes-gaya-apung` | 9, 10 | Timbang bola besi di udara dan di air |
| 6 | Terapung, Melayang, Tenggelam | `terapung-melayang-tenggelam` | 15 | Plastisin yang dibentuk menjadi perahu, lalu kapal selam |
| 7 | Tekanan Udara | `tekanan-gas-atmosfer` | 13 | Botol dan bungkus keripik yang dibawa naik turun gunung |
| 8 | Tekanan dan Volume Gas | `hukum-boyle-gas` | – | Suntikan yang ujungnya ditutup |
| 9 | Tekanan pada Makhluk Hidup | `tekanan-biologi` | 6 | Naikkan air sampai ke pucuk kelapa |
| 10 | Rangkuman | `ringkasan-peta-konsep` | – | – |

Simulasi lama `sim/hidrolik.html` dan `sim/tekanan-cair.html` jangan dihapus, karena bab Fluida Kelas 11 masih memakainya.

**Gambar Blender:** 38 gambar dari `contoh/blender/adegan_tekanan8.py`, baru pratinjau. Render akhirnya: `python3 contoh/blender/render_akhir.py "Kelas8/IPA/04"`, lalu `node scripts/bangun.js`.

Pelajaran tanpa nomor soal tetap ada karena dibahas di buku resmi atau menjadi bekal pelajaran sesudahnya. Kalau saat babnya dikerjakan ternyata tidak begitu, pelajarannya digabung dan alamat lamanya diteruskan lewat `lama:`.
