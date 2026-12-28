# Rencana tulis ulang TKA SMP Matematika

Dibuat 23 Desember 2026. Isinya urutan dan daftar pelajaran untuk menulis ulang 8 bab TKA SMP Matematika dalam versi ringkas. Cara mengerjakan satu bab sama dengan [rencana Kelas 7](kelas-7.md#cara-mengerjakan-satu-bab); yang ditulis di sini hanya yang berbeda.

Yang tidak berubah: soal dan kunci kuis, nama folder bab, dan alamat pelajaran lama. TKA SMP Bahasa Indonesia tidak termasuk ([keputusan 4](nalarin-learn.md#2-keputusan), memakai rekomendasinya).

## Urutan dan status

| | Bab | Pelajaran | Lama | Menautkan ke |
|---|---|---:|---:|---|
| ☑ | 1 Bilangan | 4 | 7 | Kelas 7 bab 1–3, Kelas 8 bab 1 |
| ☑ | 2 Persamaan dan Pertidaksamaan | 3 | 6 | Kelas 8 bab 3, Kelas 9 bab 1 |
| ☐ | 3 Bentuk Aljabar | 3 | 6 | Kelas 7 bab 4 |
| ☐ | 4 Fungsi | 3 | 7 | Kelas 8 bab 4 dan 5 |
| ☐ | 5 Baris dan Deret | 3 | 6 | Kelas 10 bab 2 (di SMP belum ada babnya) |
| ☐ | 6 Geometri dan Pengukuran | 4 | 8 | Kelas 7 bab 5, Kelas 8 bab 2, Kelas 9 bab 2 dan 3 |
| ☐ | 7 Data dan Peluang | 4 | 7 | Kelas 7 bab 6, Kelas 8 bab 6, Kelas 9 bab 4 |
| ☐ | 8 Simulasi TKA | 3 | 3 | Bab 1–7 |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, dan tulis ✔ di belakang judulnya setelah masuk `main`.

Bab 1 dikerjakan dulu sebagai contoh, karena `contoh/` belum punya halaman berpola `tka`. Bab 2–8 menunggu bentuknya disetujui pemilik.

## Yang berbeda dari kelas reguler

- **Pola `tka`** di `scripts/pola.json`: Peta konsep, Bedah contoh soal, Jebakan umum, Latihan berwaktu. Tanpa cerita penemuan.
- **Peta konsep** berupa tabel "tanda di soal → cara yang dipakai". Tiap cara menautkan ke pelajaran reguler yang menjelaskan alasannya.
- **Latihan berwaktu** berisi 3–4 soal dengan jatah 2,5 menit per soal, sesuai TKA: 30 soal dalam 75 menit.
- **Lembar rangkuman** semua bab dikumpulkan di bab 8, supaya cukup sekali cetak. Bab 1–7 tidak punya pelajaran rangkuman sendiri.
- Kuisnya 3 paket per bab dan semuanya sudah ada di Learn, jadi baris `soal:` memuat ketiganya.
- **Tautan** memakai alamat pelajaran yang ada sekarang. Alamat Matematika 8 sudah ditetapkan di [rencana Kelas 8](kelas-8.md). Setelah bab reguler ditulis ulang, cocokkan lagi: isi pelajaran tujuannya bisa bergeser walaupun alamatnya tetap.

## Daftar pelajaran

**Alamat** adalah alamat lama yang dipakai lagi. Alamat lama lainnya diteruskan lewat `lama:`. Peta per soal dibuat di `bab.md` saat babnya dikerjakan.

### 1 · Bilangan

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Menghitung, FPB, dan KPK | `operasi-bilangan-bulat-hierarki` | Dua bus yang berangkat bersama lagi |
| 2 | Perbandingan | `perbandingan-senilai-berbalik-nilai` | Kucing bertambah, makanannya makin cepat habis |
| 3 | Persen dan Uang | `aritmetika-sosial-keuangan` | Dua perubahan harga berturut-turut |
| 4 | Pangkat, Akar, dan Bentuk Baku | `pangkat-dan-notasi-ilmiah-smp` | Persegi yang sisinya sebuah akar |

### 2 · Persamaan dan Pertidaksamaan

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Persamaan dan Pertidaksamaan Satu Variabel | `plsv-konsep-dan-teknik-pindah-ruas` | Garis bilangan yang tandanya berbalik |
| 2 | Dua Persamaan Sekaligus | `spldv-tiga-metode-penyelesaian` | Dua garis: berpotongan, sejajar, berimpit |
| 3 | Dari Cerita ke Persamaan | `pemodelan-soal-cerita-spldv` | Harga, umur, jumlah kepala dan kaki, titik impas |

### 3 · Bentuk Aljabar

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Menyederhanakan dan Mengalikan | `unsur-aljabar-dan-suku-sejenis` | Model luas |
| 2 | Kuadrat Istimewa dan Faktor | `rumus-kuadrat-istimewa-selisih-kuadrat` | Hitung cepat dengan selisih kuadrat |
| 3 | Pecahan Aljabar dan Penerapan | `penyederhanaan-pecahan-aljabar` | Karton yang pojoknya dipotong |

### 4 · Fungsi

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Relasi dan Fungsi | `relasi-dan-fungsi-pemetaan` | Diagram panah yang bisa diubah |
| 2 | Gradien dan Persamaan Garis | `gradien-kemiringan-garis` | Garis lewat dua titik |
| 3 | Fungsi Linear dalam Cerita | `aplikasi-tarif-linear` | Dua tarif, kapan yang satu lebih murah |

### 5 · Baris dan Deret

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Pola Gambar dan Bilangan | `ragam-pola-bilangan-geometris` | Pola yang tumbuh tahap demi tahap |
| 2 | Aritmetika: Bertambah Tetap | `barisan-aritmetika-smp` | Tangga yang dipasangkan menjadi persegi panjang |
| 3 | Geometri: Dikali Tetap | `barisan-dan-deret-geometri-smp` | Pantulan bola |

Buku SMP di `buku.json` tidak punya bab barisan dan deret, jadi bab ini harus bisa dipelajari tanpa pelajaran reguler. Boleh lebih panjang dari bab ringkas lain, asal masih dalam batas 650 kata per pelajaran.

### 6 · Geometri dan Pengukuran

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Sudut, Pythagoras, dan Kesebangunan | `teorema-pythagoras-tripel` | Segitiga di dalam segitiga |
| 2 | Keliling, Luas, dan Lingkaran | `bangun-datar-keliling-luas` | Juring dan busur |
| 3 | Bangun Ruang | `bangun-ruang-sisi-datar` | Simulasi lama `bangun-3d` |
| 4 | Transformasi | baru | Geser, cermin, putar satu titik |

Transformasi ditanyakan di ketiga paket (1:4, 1:9, 1:10, 2:5, 2:14, 3:5, 3:14), tetapi tidak punya pelajaran di materi lama.

### 7 · Data dan Peluang

| # | Pelajaran | Alamat | Alat |
|---:|---|---|---|
| 1 | Membaca Diagram | `penyajian-data-diagram` | Persen, derajat, dan banyak data |
| 2 | Mean, Median, dan Modus | `ukuran-pemusatan-data-tunggal` | Titik data yang digeser |
| 3 | Sebaran dan Kesimpulan | `ukuran-penyebaran-jangkauan-kuartil` | Dua kelompok dengan rata-rata sama |
| 4 | Peluang | `ruang-sampel-dan-peluang-teoretik` | Simulasi lama `percobaan` |

### 8 · Simulasi TKA

| # | Pelajaran | Alamat | Isi |
|---:|---|---|---|
| 1 | Lembar Rumus Matematika SMP | `formula-sheet-matematika-smp` | Rangkuman bab 1–7, siap cetak |
| 2 | Strategi Mengerjakan | `strategi-eliminasi-opsi-smp` | Membagi waktu, menaksir, mencoret pilihan, dan tiga bentuk soal TKA |
| 3 | Simulasi 40 Soal | `simulasi-mandiri-40-smp` | Ajakan mengerjakan tiga paket simulasi |

## Yang cocok dirender di Blender (bab 1 dan 2)

Belum dikerjakan. Menunggu contoh gaya di Kelas 7 IPA 4 disetujui pemilik. Usulannya: benda dan latar dirender, sedangkan angka, label, garis bantu, dan grafik tetap digambar kode di atasnya. Pratinjau dibuat di cloud, render akhir di laptop.

| Pelajaran | Sekarang | Usul render | Prioritas |
|---|---|---|---|
| 2.3 alat parkir | 24 ikon mobil dan motor | Satu mobil dan satu motor latar transparan, dari sudut yang memperlihatkan roda; latar lahan parkir | Tinggi |
| 1.1 alat bus | Titik di dua garis waktu | Dua bus dan latar terminal; garis waktunya tetap kode | Tinggi |
| 1.2 alat kucing | 30 ikon kepala kucing dan dua batang | Satu kucing, mangkuk, dan karung makanan; batangnya tetap kode | Tinggi |
| 1.2 gambar bagian campuran | Kotak-kotak 2 : 5 | Ember semen dan ember pasir berjajar | Sedang |
| 2.1 (belum ada gambarnya) | Soal timbangan hanya teks | Timbangan dua lengan dengan kotak dan beban, untuk konsep kesetaraan | Sedang |
| 1.3 gambar untung dari modal | Batang persen | Satu barang dagangan dengan label harga; batangnya tetap kode | Rendah |
| 1.4 alat akar | Persegi dengan sisi berubah | Ubin lantai sebagai tekstur persegi | Rendah |

Tetap digambar kode karena isinya diagram atau grafik: 1.1 faktor bersama, 1.3 alat perubahan beruntun, 1.4 rasional dan irasional, 2.1 bulatan dan alat garis bilangan, 2.2 tiga keadaan dan alat dua garis.

## Yang belum pasti

- **Bentuk TKA 2027.** 30 soal dalam 75 menit adalah ketentuan 2026 ([BBPMP Jawa Timur](https://bbpmpjatim.kemendikdasmen.go.id/main/ini-jadwal-lengkap-tka-sd-dan-smp-2026-dan-sesinya/)). Beberapa situs menulis 2027 tetap sama, tetapi POS resminya belum ditemukan. Periksa lagi sebelum bab 8.
- **Pilihan ganda kompleks.** Menurut situs persiapan TKA, ada soal dengan lebih dari satu jawaban benar dan soal benar/salah per pernyataan. Kuis dan kotak `:::cek` hanya mendukung satu jawaban, jadi latihannya memakai bentuk "pernyataan yang benar adalah …".
- Simulasi kuis berisi 40 soal, TKA yang asli 30 soal. Bab 8 harus menyebut perbedaan ini.
