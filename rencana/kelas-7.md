# Rencana tulis ulang Kelas 7

Dibuat 23 Desember 2026. Isinya urutan, cara kerja, dan daftar pelajaran untuk menulis ulang 13 bab Kelas 7 dengan gaya [halaman contoh](../contoh/README.md). Standar isinya ada di [rencana utama, bagian 6](nalarin-learn.md#6-standar-pelajaran-baru).

Yang tidak berubah: soal dan kunci kuis, nama folder bab, dan alamat pelajaran lama.

## Urutan dan status

Bab semester genap didahulukan karena dipakai mulai Januari. Cakupannya menurut AAS Ganjil 2026: semester ganjil memuat Matematika bab 1–4 dan IPA bab 1, 2, 3, dan 5.

| | Tahap | Bab | Pelajaran | Halaman buku |
|---|---|---|---:|---|
| ☑ | 1 | Pasang gayanya ke Learn | – | – |
| ☑ | 1 | IPA 4 Gerak dan Gaya ✔ | 11 | 111–134 |
| ☑ | 2 | Matematika 5 Kesebangunan ✔ | 10 | 159–184 |
| ☑ | 2 | Matematika 6 Data dan Diagram ✔ | 9 | 185–akhir |
| ☑ | 2 | IPA 6 Ekologi dan Pelestarian Lingkungan ✔ | 9 | 159–182 |
| ☑ | 2 | IPA 7 Bumi dan Tata Surya ✔ | 10 | 183–akhir |
| ☑ | 3 | Matematika 1 Bilangan Bulat | 12 | 1–34 |
| ☑ | 3 | Matematika 2 Bilangan Rasional | 10 | 35–82 |
| ☑ | 3 | Matematika 3 Rasio dan Perbandingan | 10 | 83–122 |
| ☑ | 3 | Matematika 4 Bentuk Aljabar | 10 | 123–158 |
| ☑ | 4 | IPA 1 Hakikat Ilmu Sains dan Metode Ilmiah | 10 | 1–44 |
| ☑ | 4 | IPA 2 Zat dan Perubahannya | 10 | 45–80 |
| ☑ | 4 | IPA 3 Suhu, Kalor, dan Pemuaian | 10 | 81–110 |
| ☑ | 4 | IPA 5 Karakteristik dan Klasifikasi Makhluk Hidup | 10 | 135–158 |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, dan tulis ✔ di belakang judulnya setelah masuk `main`.

## Cara mengerjakan satu bab

1. **Baca semua paket soalnya.** Paket 1 di `Kuis/Kelas7/<Mapel>/<Bab>/` repo ini. Paket 2 dan 3 (kecuali IPA 2) baru ada di repo [Kuis](https://github.com/jhnhp/Kuis), folder yang namanya sama. Di cloud, clone repo itu di luar folder repo ini.
2. **Petakan setiap soal ke satu pelajaran** dan tulis petanya di `bab.md`, seperti [dua bab percontohan](nalarin-learn.md#7-dua-bab-percontohan). Daftar pelajaran di bawah boleh diubah kalau petanya menunjukkan yang lebih baik; tulis alasannya di `bab.md`.
3. **Cocokkan dengan buku resmi.** Di laptop PDF-nya ada di `_Source/`. Di cloud, ambil dari tautan di `buku.json`, simpan di luar folder repo, dan jangan pernah di-commit. Kalau servernya tidak bisa dibuka, lanjutkan saja dan kumpulkan yang belum pasti di `bab.md`, di bawah judul "Perlu dicek di buku".
4. **Tulis pelajarannya**, buat alat dan gambarnya, lalu pasang lagi simulasi lama yang disebut di bawah.
5. **Periksa** dengan perintah di `CLAUDE.md`, lalu lihat tangkapan layar setiap pelajaran di HP (390 px) dan laptop, tema terang dan gelap. Mainkan setiap alat sampai misinya selesai.
6. **Kerjakan kuisnya** hanya dengan bekal materi bab itu. Yang tidak bisa dijawab berarti belum diajarkan.
7. Satu bab satu commit di branch `SMP`, lalu perbarui tabel di atas. Selesaikan satu bab dulu sebelum mulai bab berikutnya.

Untuk Matematika 5, bab pertama yang ditulis dari nol, tunjukkan dulu pelajaran pertamanya kepada pemilik sebelum menulis sisanya.

Alur branch, serah terima, dan merge ada di [`CLAUDE.md`](../CLAUDE.md).

## Tahap 1. Pasang gayanya ke Learn

Kotak, alat, dan tampilan baru sekarang hanya ada di `contoh/`. Pindahkan ke Learn supaya bab sungguhan bisa memakainya.

| Yang dipasang | Dari | Ke |
|---|---|---|
| Bagian `## Nama \| Judul` dan kotak `tanya`, `tebak`, `cerita`, `lab`, `alat`, `nyata`, `bertahap`, `jebakan`, `sisi`, `svg` | `contoh/buat.js` | `scripts/markdown.js` (membaca naskah) dan `js/blok.js` (bentuknya) |
| Tombol, isian, dan perkakas `Alat` | `contoh/aset/contoh.js` | `js/pelajaran.js` dan `js/alat.js` |
| Tampilan | `contoh/aset/contoh.css` | `css/learn.css` |
| Kerangka simulasi 3D | `contoh/simulasi/kerangka.js` | `js/sim3d.js`; simulasinya di folder `sim/` tiap bab |
| Kepala naskah pelajaran: `ringkas`, `pola`, `sampul`, `skrip` | `contoh/buat.js` | `scripts/markdown.js` |

Tambahan yang belum ada di `contoh/`:

- `lama: alamat-1, alamat-2` di kepala pelajaran. Alamat lama yang pelajarannya digabung diteruskan ke pelajaran baru. Sekarang alamat yang tidak dikenal membuka pelajaran pertama.
- Alat 2D per bab di `materi/<bab>/alat/<skrip>.js`.
- Batas baru di `scripts/cek_kualitas.py` untuk pelajaran yang punya `pola`. Bab lain memakai batas lama.
- `contoh/uji/cek.js` bisa memeriksa pelajaran Learn, bukan hanya halaman contoh.

Kotak untuk bahasa dan ekonomi (`bacaan`, `tulis`, `rumpang`, `argumen`, dan seterusnya) dipasang nanti, saat bab pertamanya ditulis.

Branch lain baru mulai setelah tahap ini masuk `main`, supaya semuanya memakai mesin yang sama.

**Selesai bila:**

- Semua pemeriksa di `CLAUDE.md` lolos, dan setiap kotak baru punya satu uji benar dan satu uji salah di `scripts/uji_markdown.js`.
- `bab.json` semua bab lama tidak berubah sedikit pun, dan lima pelajaran lama dari mapel berbeda tampak sama seperti sebelumnya.
- Naskah `contoh/naskah/matematika.md` dan `ipa.md` tampil sama di Learn dan di `contoh/`.
- `contoh/buat.js` memakai kode yang sama dengan Learn, jadi tidak ada dua versi.
- IPA 4 sudah disesuaikan dan lolos batas baru. Benda di semua alat, simulasi, dan diagramnya sudah dari Blender, masih pratinjau. Render akhirnya di laptop: `python contoh/blender/render_akhir.py "Kelas7/IPA/04"`, lalu `node scripts/bangun.js`.

## Cara membaca daftar pelajaran

- **Asal** adalah nomor pelajaran lama di `bab.json`. Kolom terakhir berisi usul pembuka atau alat; pastikan angka dan ceritanya tidak sama dengan soal kuis.
- **Belum diajarkan** adalah hal yang ditanyakan di kuis tetapi katanya tidak ada di materi lama. `2:8` berarti paket 2 nomor 8, dan paket 1 adalah `soal.json`. Daftar ini dari pencarian kata, jadi peta per soal tetap harus dibuat.

## Matematika

### Matematika 5 · Kesebangunan

Selesai 23 Desember 2026, 10 pelajaran. Gambarnya masih pratinjau; render akhirnya dengan `render_akhir.py Kesebangunan`.

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Garis dan Jenis Sudut | 1 | Busur yang diputar |
| 2 | Penyiku, Pelurus, dan Bertolak Belakang | 2 | Gunting yang dibuka: sudut seberangnya selalu sama |
| 3 | Garis Sejajar yang Dipotong | 3 | Simulasi lama `sudut-sejajar` |
| 4 | Sudut Dalam dan Luar Segitiga | baru | Sobek tiga sudut segitiga, susun menjadi garis lurus |
| 5 | Kongruen | 4 | Tumpuk dua bangun: geser, putar, balik |
| 6 | Sebangun | 5 | Tarik sudut foto. Kapan gambarnya tidak gepeng? |
| 7 | Segitiga Sebangun | 6, 7 | Simulasi lama `segitiga-sebangun` |
| 8 | Sisi, Garis Tinggi, dan Luas | 8 | Sisinya dua kali lipat, luasnya jadi berapa? |
| 9 | Mengukur yang Tak Terjangkau | 9 | Tinggi pohon dari bayangan, cermin di tanah, dan lebar sungai |
| 10 | Rangkuman | 10 | – |

### Matematika 6 · Data dan Diagram

Selesai 23 Desember 2026, 9 pelajaran. Gambarnya masih pratinjau; render akhirnya dengan `render_akhir.py "06 Data"`.

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Pertanyaan yang Dijawab Data | 1 | Pilah data: kategori, diskret, atau kontinu |
| 2 | Turus dan Tabel Frekuensi | 2 | Kendaraan lewat satu per satu, hitung dengan turus |
| 3 | Diagram Batang | 3 | Simulasi lama `diagram-data` |
| 4 | Diagram Garis | 4 | Tinggi kecambah dari hari ke hari |
| 5 | Diagram Lingkaran | 5 | Geser juringnya: persen dan derajat berubah bersama |
| 6 | Diagram Titik dan Batang-Daun | 6 | Simulasi lama `line-plot` |
| 7 | Memilih Diagram yang Tepat | 7 | Satu data, empat diagram. Mana yang menjawab pertanyaannya? |
| 8 | Diagram yang Menipu | 8 | Geser awal sumbu, lihat selisihnya membesar |
| 9 | Rangkuman | 9 | – |

### Matematika 1 · Bilangan Bulat

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Di Bawah Nol | 1 | Lift yang turun ke lantai bawah tanah |
| 2 | Garis Bilangan dan Nilai Mutlak | 2 | Geser titiknya, baca jaraknya dari nol |
| 3 | Menjumlahkan | 3 | Simulasi lama `garis-bilangan`, ditambah keping positif dan negatif yang saling menghapus |
| 4 | Mengurangi Berarti Menambah Lawannya | 4 | Keping yang sama, kali ini diambil |
| 5 | Perkalian dan Aturan Tanda | 5 | Pola yang diteruskan sampai tandanya berbalik |
| 6 | Pembagian | 6 | Membagi utang sama rata, lalu membaca sisanya |
| 7 | Sifat Operasi | 7 | Model luas untuk sifat distributif |
| 8 | Urutan Operasi dan Pangkat | 8 | Satu hitungan, dua jawaban. Mana yang benar? |
| 9 | Bilangan Prima dan Faktor | 9 | Simulasi lama `pohon-faktor` |
| 10 | FPB dan KPK | 10 | Simulasi lama `fpb-kpk` |
| 11 | Kapan FPB, Kapan KPK | 11 | Pilah cerita: membagi habis atau bertemu lagi? |
| 12 | Rangkuman | 12 | – |

Belum diajarkan: bilangan yang bersisa sama saat dibagi beberapa angka (2:19), ubin persegi terbesar (3:12), dan bilangan yang habis dibagi dua angka sekaligus (3:20).

### Matematika 2 · Bilangan Rasional

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Di Antara Dua Bilangan Bulat | 1 | Garis bilangan yang bisa diperbesar terus |
| 2 | Pecahan Senilai | 2 | Batang cokelat yang dipotong lagi |
| 3 | Pecahan, Desimal, dan Persen | 3 | Kisi 10 × 10 yang diwarnai |
| 4 | Desimal Berulang | 4 | Pembagian yang tidak pernah selesai: lacak sisanya |
| 5 | Membandingkan dan Mengurutkan | 5 | Simulasi lama `pecahan-garis` |
| 6 | Menjumlahkan dan Mengurangkan | 6 | Dua batang yang potongannya disamakan |
| 7 | Mengalikan dan Membagi | 7 | Simulasi lama `model-luas` |
| 8 | Menghitung Desimal | 8 | Struk belanja yang komanya hilang |
| 9 | Pecahan dalam Cerita | 9 | Diskon beruntun, sisa dari sisa, kurs, dan dua keran |
| 10 | Rangkuman | 10 | – |

Selesai 28 Desember 2026. Yang dulu belum diajarkan sekarang ada: kurs mata uang (1:19) di pelajaran 8, jumlah pecahan berantai (3:17) di pelajaran 6, serta sisa dari sisa (2:20) dan dua keran (3:18) di pelajaran 9.

### Matematika 3 · Rasio dan Perbandingan

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Apa Itu Rasio | 1 | Dua kendi sirup: mana yang lebih manis? |
| 2 | Rasio Senilai | 2 | Menakar beras dan air |
| 3 | Bagian dan Keseluruhan | 3 | Upah mencuci mobil dipotong menjadi bagian yang sama |
| 4 | Rasio Tiga Bagian | baru | Menyamakan balok, memindahkan kelereng |
| 5 | Harga Satuan dan Laju | 4 | Kepadatan komodo, kemasan hemat, dan dua mobil |
| 6 | Perbandingan Senilai dan Grafiknya | 5, 6 | Akuarium yang diisi sambil melihat grafiknya |
| 7 | Perbandingan Berbalik Nilai dan Grafiknya | 7, 8 | Bekal nasi kemah dan roda gigi |
| 8 | Pekerja, Pakan, dan Kecepatan | 10 | Pilah cerita, lalu tembok 60 bata |
| 9 | Skala dan Denah | 9 | Satu pulau dengan tiga skala, dan denah kamar |
| 10 | Rangkuman | 11 | – |

Selesai 28 Desember 2026. Pelajaran 4 ditambahkan karena rasio tiga bagian dan rasio yang berubah diminta tujuh soal di paket 2 dan 3 (2:11, 2:12, 2:17, 2:20, 3:11, 3:12, 3:17), sedangkan pelajaran 3 sudah memegang delapan soal paket 1. Kuis utamanya 40 soal, jadi bab ini punya 80 soal.

### Matematika 4 · Bentuk Aljabar

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Dari Pola ke Huruf | 1 | Rangka jembatan dari stik: berapa stik untuk 9 segitiga? |
| 2 | Unsur dan Suku Sejenis | 2, 3 | Kantong kelereng, lalu memilah isi keranjang |
| 3 | Menjumlahkan dan Mengurangkan | 4 | Dua nampan donat, ubin yang mengisi lubang |
| 4 | Mengalikan ke Dalam Kurung | 5 | Kolam bersekat, tiga cara menghitung ubin di tepinya |
| 5 | Mengalikan Dua Suku Dua | 6 | Kebun yang diperlebar ke dua arah |
| 6 | Kuadrat dan Selisih Kuadrat | baru | Bingkai batik, memotong pojok papan lalu menempelkannya |
| 7 | Membagi dan Memfaktorkan | 7, 8 | Balok dan kubus yang disusun menjadi baris yang sama |
| 8 | Mengganti Huruf dengan Angka | 9 | Mesin angka: masukkan, lihat keluarnya |
| 9 | Menyusun dari Cerita | 10 | Trik menebak angka, menyusun kartu dari kalimat |
| 10 | Rangkuman | 11 | – |

Selesai 28 Desember 2026. Pelajaran 6 ditambahkan karena kuadrat suku dua dan selisih kuadrat diminta lima soal di paket 2 dan 3 (2:13, 2:19, 2:20, 3:7, 3:8). Yang dulu belum diajarkan, luas permukaan balok (3:19), sekarang ada di pelajaran 5.

## IPA

Setiap bab IPA punya satu cerita penemuan yang bersumber, di pelajaran yang paling cocok. Pelajaran lain langsung masuk ke masalahnya.

### IPA 4 · Gerak dan Gaya

Sebelas pelajaran, soal, dan hitungannya tetap ([petanya](nalarin-learn.md#7-dua-bab-percontohan)). Yang ditambah: pembuka yang membuat penasaran, tebakan sebelum penjelasan, satu cerita penemuan, dan satu alat di pelajaran yang belum punya. Simulasi lama `gerak-mobil` (pelajaran 4) dan `dorong-kotak` (pelajaran 7) tetap.

### IPA 6 · Ekologi dan Pelestarian Lingkungan

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Penghuni Ekosistem | 1 | Ketuk satu kolam: mana yang hidup, mana yang tidak? Lalu tutup kolamnya sampai gelap |
| 2 | Rantai dan Jaring Makanan | 2 | Hilangkan satu makhluk dari jaring makanan. Cerita: perburuan burung gereja di Tiongkok tahun 1958 |
| 3 | Energi yang Hilang di Tiap Tingkat | 3 | Piramida yang digeser dari bawah |
| 4 | Hubungan Antarmakhluk | 4 | Siapa untung, siapa rugi? |
| 5 | Daur Air, Karbon, dan Nitrogen | 5 | Ikuti perjalanan satu atom karbon |
| 6 | Naik Turunnya Populasi | 6 | 29 rusa di pulau tanpa pemangsa, 1944–1966 |
| 7 | Pencemaran | 7 | Lacak sumbernya dari hilir ke hulu |
| 8 | Menjaga Lingkungan | 8 | Pilih tindakan, lihat akibatnya beberapa tahun kemudian |
| 9 | Rangkuman | 9 | – |

Simulasi lama `jaring-makanan` dan `mangsa-pemangsa` tidak dipakai lagi di bab ini, tetapi berkasnya tetap ada karena `mangsa-pemangsa` masih dipakai Kelas 10 IPA bab 6.

### IPA 7 · Bumi dan Tata Surya

Selesai 23 Desember 2026, 10 pelajaran.

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Dari Bumi di Pusat ke Matahari di Pusat | 1 | Mars yang berjalan mundur: Bumi menyalip Mars, lalu Venus di teleskop Galileo. Cerita: Ptolemaeus, Copernicus, Galileo |
| 2 | Kalau Bumi Sebesar Kelereng | 2 | Bola mana yang jadi Jupiter? Umurmu di planet lain |
| 3 | Batu dari Langit | 3 | Meteorit yang menembus atap di Kolang. Batu yang masuk atmosfer, ekor komet |
| 4 | Bumi Berputar, Jam Berbeda | 4 | Panggilan video Jayapura dan Banda Aceh. Simulasi 3D `rotasi` |
| 5 | Salju di Bulan Juli | 4 | Simulasi 3D `musim`, dan untuk apa ada 29 Februari |
| 6 | Kenapa Bentuk Bulan Berubah? | 5 | Dari `contoh/naskah/ipa.md`. Simulasi 3D `bulan`, dan Bulan pada tanggal pilihan |
| 7 | Siang yang Mendadak Gelap | 6 | Palu, 9 Maret 2016. Simulasi 3D `gerhana` sepanjang 2028, dan pasang di dermaga |
| 8 | Perjalanan ke Pusat Bumi | 7, 8 | Lubang bor Kola. Turun ke pusat Bumi, lalu tiga gerakan lempeng |
| 9 | Saat Bumi Berguncang | 8, 9 | Mencari pusat gempa dari tiga stasiun, belahan gunung api, dan dua puluh menit sebelum tsunami |
| 10 | Rangkuman | 10 | – |

Simulasi lama `tata-surya` dan `fase-bulan` sudah diganti dan dihapus. Alamat lama `lempeng-tektonik-gempa` diarahkan ke pelajaran 8.

Lapisan Bumi, gempa, dan gunung api hampir tidak dibahas di buku resmi Kelas 7, tetapi 12 soal menanyakannya: 2:5, 2:6, 2:11, 2:12, 2:15, 2:20, 3:5, 3:6, 3:10, 3:12, 3:15, dan 3:19. Karena itu materinya dipadatkan menjadi dua pelajaran, dengan sumber yang ditautkan di pelajarannya. Seismograf (2:6, 3:15), hiposentrum (2:12), dan tahun kabisat (2:18), yang dulu belum diajarkan, sekarang ada.

### IPA 1 · Hakikat Ilmu Sains dan Metode Ilmiah

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Cara Kerja Sains | 1 | Tabung misteri. Ceritanya Semmelweis dan cuci tangan, 1847 |
| 2 | Aman di Laboratorium | 2 | Satu meja lab, temukan yang berbahaya |
| 3 | Besaran dan Satuan | 3 | Merakit besaran turunan, tangga satuan |
| 4 | Satuan Luas, Volume, dan Kecepatan | baru | Kubus satuan, dan mobil yang berjalan satu detik sungguhan |
| 5 | Mengukur Volume, Massa, dan Waktu | 4 | Gelas ukur, neraca, dan mengukur waktu reaksimu |
| 6 | Jangka Sorong dan Mikrometer | baru | Kedua alatnya bisa digeser dan dibaca |
| 7 | Percobaan yang Adil | 5 | Merancang percobaan parasut mainan |
| 8 | Dari Data ke Grafik | 6 | Taruh titik, lalu tarik garisnya |
| 9 | Menyimpulkan dengan Jujur | 7 | Kesimpulan mana yang melebihi datanya? |
| 10 | Rangkuman | 8 | – |

Selesai 28 Desember 2026. Yang dulu belum diajarkan, mengukur berulang lalu mengambil rata-ratanya (1:19, 3:17), sekarang ada di pelajaran 5.

### IPA 2 · Zat dan Perubahannya

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Tiga Wujud Zat | 1 | Tiga suntikan yang ujungnya disumbat |
| 2 | Perubahan Wujud | 2 | Botol dingin tertutup di atas timbangan: angkanya naik |
| 3 | Titik Leleh dan Titik Didih | 3 | Panci berisi es yang apinya dibesarkan |
| 4 | Massa Jenis | 4 | Emas asli dan tembaga yang disepuh. Ditambah sifat intensif dan ekstensif |
| 5 | Terapung, Melayang, dan Tenggelam | 5 | Jeruk utuh dan jeruk yang dikupas |
| 6 | Perubahan Fisika dan Kimia | 6 | Piring pecah dan roti gosong |
| 7 | Unsur, Senyawa, dan Campuran | 7 | Natrium dan klorin. Ceritanya dua ribu tahun air dikira unsur |
| 8 | Asam, Basa, dan Indikator | baru | Teh bunga telang yang ditetesi jeruk nipis |
| 9 | Kromatografi | baru | Garis spidol hijau yang terpisah menjadi dua warna |
| 10 | Rangkuman | 8 | – |

Selesai 29 Desember 2026. Pelajaran 8 dan 9 ditambahkan karena asam, basa, indikator, dan kromatografi diminta 27 dari 80 soal, tetapi tidak dibahas di buku Kelas 7. Rujukannya ada di `bab.md`. Sifat intensif dan ekstensif masuk ke pelajaran 4.

### IPA 3 · Suhu, Kalor, dan Pemuaian

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Suhu dan Termometer | 1 | Dahi diraba dengan tangan: seberapa sering keliru? |
| 2 | Empat Skala Suhu | 2 | Termometer Celsius tahun 1742 yang nolnya di atas |
| 3 | Kalor dan Kalor Jenis | 3 | Lantai kolam renang menyengat, airnya sejuk |
| 4 | Melebur dan Menguap | 4 | Dua kotak minuman 0 °C, berisi es dan berisi air |
| 5 | Mencampur Air Panas dan Dingin | 5 | Satu gayung air mendidih untuk mandi |
| 6 | Pemuaian Zat Padat | 6 | Rel baja yang berkelok di siang terik |
| 7 | Pemuaian Zat Cair dan Gas | baru | Domba, bebek, dan ayam di balon Versailles. Ceritanya Montgolfier 1783 |
| 8 | Konduktor dan Isolator | 7 | Es balok dari Boston ke Batavia, 1846 |
| 9 | Konveksi dan Radiasi | baru | Perahu nelayan sebelum Matahari terbit |
| 10 | Rangkuman | 8 | – |

Selesai 29 Desember 2026. Pemuaian dan perpindahan kalor masing-masing dibagi dua, karena keduanya ditanyakan 10 dari 60 soal. Yang dulu belum diajarkan, warna gelap yang lebih banyak menyerap panas (2:6) dan termometer berskala X (2:20), sekarang ada di pelajaran 9 dan 2.

### IPA 5 · Karakteristik dan Klasifikasi Makhluk Hidup

| # | Pelajaran | Asal | Pembuka atau alat |
|---:|---|---|---|
| 1 | Ciri Makhluk Hidup | 1 | Robot penyedot debu berkeliling, kacang hijau kering diam saja |
| 2 | Mikroskop | 2 | Kulit bawang yang tampak kosong. Ceritanya Hooke dan Leeuwenhoek, 1665 sampai 1677 |
| 3 | Mengelompokkan Makhluk Hidup | 3 | Toko yang raknya ditata menurut warna |
| 4 | Nama Ilmiah | 4 | Dua keranjang "gedang": pisang di Jawa, pepaya di Sunda |
| 5 | Kunci Determinasi | baru | Kumbang tanpa nama hinggap di buku tulis |
| 6 | Monera dan Protista | 5 | Setetes air kolam di bawah mikroskop |
| 7 | Jamur | 6 | Bintik hijau di satu sisi roti |
| 8 | Tumbuhan | 7 | Pohon raksasa dan lumut di kakinya |
| 9 | Hewan | 8 | Penghuni di balik kayu lapuk |
| 10 | Rangkuman | 9 | – |

Selesai 29 Desember 2026. Kunci determinasi menjadi pelajaran sendiri karena ditanyakan 10 dari 60 soal. Yang dulu belum diajarkan, virus (2:19), kaki semu (2:9), dan *Plasmodium* (3:10), sekarang ada di pelajaran 1 dan 6. Soal bagal (3:20) terjawab dari batasan spesies di pelajaran 3.

## Keputusan yang dibutuhkan dari pemilik

| Pertanyaan | Usul | Sampai diputuskan |
|---|---|---|
| Paket 2 dan 3 ikut dipasang di Learn saat babnya ditulis ulang? | Ya. Soalnya sudah ada di aplikasi Kuis dan semuanya diajarkan di bab yang baru | Petanya tetap dibuat untuk semua paket di `bab.md`, tetapi baris `soal:` hanya memuat paket yang sudah ada di Learn |
