# Rencana Nalarin Learn

Diperbarui 23 Desember 2026. Isinya: menulis ulang semua materi Learn dengan gaya baru, mempertahankan soalnya, dan memastikan setiap kuis di Learn selalu ada di aplikasi Kuis.

**Posisi sekarang:** gaya halaman baru sudah disetujui, dengan [10 halaman contoh dan Main simulasi](../contoh/README.md) sebagai patokannya. Berikutnya menulis ulang [Kelas 7](kelas-7.md) di branch `SMP`.

Dokumen lain: [bentuk halaman untuk semua mapel](semua-mapel.md) dan [kotak masuk](kotak-masuk.md) untuk catatan baru.

## 1. Ringkasan

1. **Materi memang perlu dibuat ulang.** Semua 182 bab berstatus "lengkap", tetapi 319 pelajaran berisi kurang dari 60 kata, 1.158 tidak punya gambar atau simulasi, dan 3 kosong sama sekali. Paling parah di SMP.
2. **Gayanya sudah disetujui:** sedikit teks, banyak ilustrasi, dan siswa mencoba dulu sebelum membaca penjelasannya ([bagian 6](#6-standar-pelajaran-baru)).
3. **Soal dipertahankan dan menjadi patokan.** Setiap bab baru disusun mundur dari soal kuisnya, sehingga semua yang ditanyakan pasti diajarkan.
4. **Halaman yang sudah ada didahulukan, bertahap mulai Kelas 7.** Sesudahnya Kelas 8, 9, TKA SMP, Kelas 10 sampai 12, dan TKA SMA. Mapel baru menyusul ([bagian 8](#8-tahapan)).
5. **Aplikasi Kuis menjadi sumber, Learn memakai salinan pilihan.** Semua kuis Learn sudah ada di Kuis, dengan soal dan kunci yang identik. Yang belum ada adalah penjaganya.
6. **Materi ditulis sebagai teks biasa dengan rumus LaTeX**, lalu skrip memeriksa dan mengubahnya menjadi halaman ([bagian 9](#9-perubahan-aplikasi-dan-skrip)).

## 2. Keputusan

**Sudah diputuskan (23 Desember 2026)**

| Tentang | Keputusan |
|---|---|
| Gaya halaman | Mengikuti 10 halaman contoh |
| Gambar | Semua benda dan latar dari Blender. Untuk `SMP` dirender lewat Google Colab, untuk `SMA` langsung di laptop |
| Urutan | Halaman yang sudah ada ditulis ulang dulu, bertahap mulai Kelas 7 |
| Simulasi | Ada halaman khusus untuk memainkan semua simulasi |
| Tempat rencana | Rencana dan pembuat halaman ada di repo Learn, supaya bisa dibuka dari HP. Repo ini publik, jadi jangan menulis nama orang atau sekolah di sini |
| Pembagian kerja | `SMP` dikerjakan Claude Chat, `SMA` dikerjakan Claude Code di laptop, bersamaan |
| Branch | `SD`, `SMP`, `SMA`, dan `SMK`. Claude di HP bekerja di branch jenjangnya. Claude Code di laptop memeriksa, lalu merge ke `main` |
| Jenjang | SMA dan SMK tampil terpisah di beranda |

**Masih dibutuhkan darimu**

| # | Pertanyaan | Rekomendasi | Alasan |
|---:|---|---|---|
| 1 | Berapa bab per minggu yang sanggup kamu tinjau? | 5 | Sekitar 2,5 jam seminggu. Kelas 7 selesai akhir Januari, dan semuanya selesai sebelum musim TKA SMA 2027 ([bagian 8](#8-tahapan)) |
| 2 | Tarik 24 paket tambahan Kelas 7 dan 3 Try Out TKA SMP Matematika ke Learn? | Ya | Semuanya memenuhi aturan jumlah dan tingkat kesulitan soal. Jawaban untuk paket Kelas 7 dibutuhkan paling dulu. Paket tambahan Kelas 11 sudah kamu setujui (24 Desember 2026): Matematika sudah disalin, dan Fisika disalin per bab setelah babnya selesai ditulis |
| 3 | Setelah Kelas 7, Matematika 8–9 dan TKA SMP Matematika mendahului IPA 8–9? | Ya | TKA SMP dijadwalkan mulai 29 Maret 2027. Dengan 5 bab per minggu, bahannya siap 21 Februari, bukan 7 Maret |
| 4 | Buat TKA SMP Bahasa Indonesia untuk ujian 2027? | Tidak | Materi dan soalnya harus dibuat dari nol, dan halaman yang sudah ada didahulukan. Siapkan untuk siklus 2028 |
| 5 | TKA Matematika dan Fisika dibuat ringkas? | Ya | Materi intinya sudah ada di kelas reguler |
| 6 | Mapel baru mana yang pertama di Fase 9? | Bahasa Indonesia SMP | Sebagian kuisnya sudah ada, dan ikut diuji di TKA SMP |
| 7 | Kapan SD dan SMK dimulai? | Setelah halaman yang sudah ada selesai | Keduanya mulai dari nol, termasuk kuisnya |
| 8 | Terbitkan versi halaman jadi (`_situs/`)? | Ya | Di jaringan HP yang lambat pelajaran tampil hampir 3 kali lebih cepat (0,46 detik dibanding 1,31 detik), dan isinya bisa ditemukan mesin pencari. Tanpa ini, cara terbit yang lama tetap jalan |
| 9 | Rumus di soal kuis ikut memakai LaTeX? | Ya | Sekitar 1.100 dari 7.845 soal di Kuis memuat pangkat, akar, atau rumus yang diketik biasa, misalnya 2^(x + 1). Yang berubah hanya tampilannya; kalimat, angka, dan kunci tetap |

## 3. Keadaan sebelum ditulis ulang

Semua angka di bagian ini dihitung sebelum ada yang diubah. Sesudahnya, 66 pelajaran yang menampilkan LaTeX mentah atau tulisan `[object Object]` sudah dibetulkan. Masalah di bawah hilang bertahap saat tiap babnya ditulis ulang.

| | SMP (Kelas 7–9) | SMA (Kelas 10–12) | TKA | Semua |
|---|---:|---:|---:|---:|
| Bab | 36 | 78 | 68 | 182 |
| Pelajaran | 356 | 775 | 447 | 1.578 |
| Rata-rata kata materi per pelajaran | 105 | 203 | 290 | 206 |
| Pelajaran tipis, di bawah 60 kata | 188 (53%) | 75 (10%) | 56 (13%) | 319 (20%) |
| Pelajaran tanpa gambar atau simulasi | 233 (65%) | 536 (69%) | 389 (87%) | 1.158 (73%) |
| Pelajaran dengan kartu bertumpuk (3 jenis atau lebih) | 54 (15%) | 283 (37%) | 371 (83%) | 708 (45%) |

"Kata materi" dihitung dengan aturan `scripts/cek_kualitas.py`: teks dan kartu, tanpa contoh dan cek pemahaman.

Masalah yang paling merugikan siswa:

| Masalah | Jumlah | Contoh |
|---|---|---|
| Pelajaran tanpa isi materi (0 kata) | 98 pelajaran, 3 di antaranya halaman kosong | "Pangkat Nol dan Pangkat Bulat Negatif" (Kelas 8) hanya berisi subjudul |
| Catatan kerangka tampil sebagai materi | 293 kartu "Konsep Esensial" di 71 bab dan 168 paragraf di 65 bab | "Soal umur, keliling kebun, batas muatan lift, batas anggaran belanja, dan optimasi sederhana." Itu daftar topik, bukan penjelasan |
| Contoh atau cek sama dengan soal kuis babnya | 47 di 19 bab | 3√2 + 5√8 − √18 dibahas di materi Kelas 8, lalu muncul lagi sebagai soal nomor 9 |
| Materi di luar jenjang | Ditemukan di 1 bab, belum dicari menyeluruh | Pelajaran pertama Bilangan Berpangkat Kelas 8 memuat sejarah dan rumus logaritma, materi Kelas 10 |
| Soal yang tidak pernah diajarkan | Belum diukur | Soal nomor 16 di bab yang sama, tentang 2^(x + 1) = 32, tidak dibahas di pelajaran mana pun |

Tiga halaman kosong itu: "Bidang Miring, Baji, dan Sekrup" (Kelas 8 IPA bab 3), "Operasi Hitung Penjumlahan, Pengurangan, dan Perkalian Bentuk Akar" (Kelas 8 Matematika bab 1), dan "Menentukan Persamaan Garis Melalui Dua Titik (x1, y1) dan (x2, y2)" (Kelas 8 Matematika bab 5).

Selain itu, 4 bab Bahasa Indonesia Kelas 7 sudah punya kuis di Learn tetapi belum punya materi. Begitu katalog dibuat ulang, keempatnya akan tampil sebagai draf berisi teks contoh, jadi keempatnya menjadi bab baru yang pertama (Fase 9). Sampai saat itu jangan jalankan `buat-katalog.py`.

Yang sudah bagus dan tetap dipakai:

- **281 simulasi** (256 terpasang di materi), semuanya punya petunjuk tugas.
- **Bab [Vektor](../materi/Kelas11/Fisika/01%20Vektor/bab.json) Kelas 11**, bab lama yang mutunya paling baik.
- **[Kerangka pedagogis](../docs/pedagogical-framework.md)** dan skrip pemeriksa di `scripts/`.

## 4. Kuis: Learn mengambil dari Kuis

Aturannya tiga:

1. Kuis hanya dibuat dan diubah di repo [Kuis](https://github.com/jhnhp/Kuis).
2. Folder `Kuis/` di repo ini adalah salinan pilihan. Isinya disalin skrip, tidak pernah diedit langsung.
3. Kuis baru di Kuis masuk ke Learn hanya kalau ditulis di daftar pilihan.

Keadaan 352 kuis di aplikasi Kuis:

| Kelompok | Kuis | Di Learn |
|---|---:|---|
| Sudah dipakai Learn | 233 | Ada, soal dan kuncinya identik |
| Paket 2 dan 3 untuk 12 bab Kelas 7 | 24 | Usul: tarik |
| Paket 2 dan 3 untuk 6 bab Fisika Kelas 11 | 12 | Disetujui, disalin setelah babnya selesai ditulis |
| Try Out TKA SMP Matematika (3 × 40 soal) | 3 | Usul: tarik di Fase 4 |
| Latihan AAS/ASAS dan kuis khusus Kelas 7 | 36 | Tetap hanya di Kuis |
| Latihan dan tes diagnostik Kelas 9 | 13 | Tetap hanya di Kuis |
| UTBK | 21 | Tetap hanya di Kuis |
| Olimpiade (4), Try Out IPA (3), Fisika 11 "08 Dinamika, Rotasi, Momentum, dan Tumbukan" (3) | 10 | Tetap hanya di Kuis |

Penjaganya satu skrip Python, `scripts/sinkron_kuis.py` di Learn:

| Perintah | Yang dilakukan |
|---|---|
| `--cek` (bawaan) | Gagal kalau ada kuis atau gambar di Learn yang tidak ada, atau berbeda, di Kuis. Dijalankan sebelum setiap commit |
| `--salin` | Menyalin kuis yang tertulis di `kuis-learn.json` beserta kode aplikasi kuis, lalu memperbarui `daftar.json` dan `katalog.json` |

Isi awal `kuis-learn.json` adalah semua kuis yang sekarang ada di Learn, jadi tidak ada yang hilang.

Yang ikut dibereskan:

- **Kode aplikasi kuis di Learn tertinggal** 8 berkas dari Kuis dan belum mendukung soal esai dan UTBK. Kode versi Kuis sudah bisa mengenali kapan ia berjalan di dalam Learn, jadi cukup satu versi untuk dua tempat.
- **Dua kuis sedikit menyimpang dari aturan Learn:** Rasio dan Perbandingan Kelas 7 (40 soal, seharusnya 20 untuk kuis bab) dan Matriks TKA SMA (5/10/5, seharusnya 6 mudah, 10 sedang, 4 sulit). Tidak mendesak.

## 5. Yang dibuat ulang dan yang tetap

| Bagian | Keputusan |
|---|---|
| Isi pelajaran | Ditulis ulang |
| Tampilan pelajaran | Mengikuti halaman contoh. Kerangka situs, beranda, dan daftar bab tetap |
| Gambar | Dibuat baru. 124 SVG lama dipakai bila masih pas, dan 66 SVG dari latihan AAS/ASAS Kelas 7 milikmu bisa dipakai ulang |
| Simulasi | Dipertahankan, dicoba satu per satu saat babnya dikerjakan, dan ditambah alat baru |
| Contoh dan cek pemahaman | Yang bagus dipakai lagi. Diganti: 199 contoh generik, 64 latihan templat, 47 yang sama dengan soal kuis |
| Soal kuis | Tidak diubah |
| Nama folder bab | Tidak diubah, karena nama itu yang menghubungkan materi dengan kuisnya |
| Alamat pelajaran | Tautan lama tetap terbuka, juga kalau dua pelajaran digabung |

Bab lama tetap tampil sampai penggantinya selesai, jadi situs tidak pernah setengah jadi.

## 6. Standar pelajaran baru

Patokannya [halaman contoh](../contoh/README.md). Kalau ragu, buka contohnya, bukan daftar ini.

**Urutan isi mengikuti pola mapelnya** ([15 pola](semua-mapel.md#2-pola-halaman)). Kelas 7–12 paling sering memakai dua ini:

- Sains: Masalah → Cerita penemuannya → Tebak dulu → **Simulasi** → Konsep dan contoh → Di dunia nyata → Cek
- Matematika: Teka-teki → Cari polanya → Kenapa begitu → Rumus dan syaratnya → **Contoh bertahap** → Jebakan umum → Cek

**Yang membuatnya terasa sama:**

- Pembukanya masalah yang bisa dibayangkan siswa, bukan "Pada pelajaran ini kita akan belajar…".
- Siswa menebak, menggeser, atau menghitung dulu. Penjelasannya datang sesudah itu, dan membahas yang baru saja mereka lihat.
- Satu ide per pelajaran. Kalimatnya pendek, sapaannya "kamu".
- Benda dan latar dibuat di Blender, termasuk yang ada di alat 2D dan diagram. Panah, label, angka, dan grafik tetap digambar kode ([caranya](../contoh/README.md#benda-dan-latar-dari-blender)).
- Alat 2D dipasang di dalam pelajaran dan punya halaman penuh di Main simulasi. 3D hanya kalau bentuk atau letaknya yang dipelajari.
- Setiap alat punya misi yang bisa dicentang.
- Diagram digambar sesuai skala. Ilustrasi disebut "Ilustrasi", dan tokoh, teks, atau data rekaan disebut contoh.
- Angka dan cerita sungguhan punya tautan sumber. Mapel sains punya satu cerita penemuan per bab.

**Batas yang diperiksa skrip:**

| Ukuran | Syarat | Halaman contoh |
|---|---|---|
| Panjang | 100–650 kata per pelajaran, di luar soal, contoh, dan teks bacaan * | 271–647 |
| Paragraf berturut-turut | Paling banyak 50 kata sebelum ada gambar, alat, kotak, atau rumus * | Paling banyak 48 |
| Gambar, alat, dan latihan | Minimal 3, dan minimal 1 bisa dicoba siswa * | 4–6, dan 2–4 bisa dicoba |
| Cek pemahaman | Minimal 2, menguji isi pelajaran itu sendiri * | 3 |
| Contoh berlangkah | Minimal 1 bila ada yang dihitung * | Ada |
| Kartu berwarna | Maksimal 4, dan maksimal 2 jenis dari konteks, sejarah, definisi, rumus | 0–3 |
| Hubungan dengan kuis | Semua soal di semua paket punya pelajaran yang mengajarkannya. Tidak ada contoh atau cek yang sama dengan soal | – |
| Rumus | Semua ditulis dengan LaTeX. Yang gagal, atau yang diketik biasa, ditolak | Lolos |
| Hitungan | Semua persamaan dihitung ulang program | – |

\* Kecuali pelajaran rangkuman.

**Jumlah pelajaran per bab:**

| Jenis bab | Isinya |
|---|---|
| Bab reguler | Biasanya 8–12 pelajaran |
| TKA versi penuh | Sama seperti bab reguler, karena mapelnya belum punya kelas reguler di Learn |
| TKA versi ringkas | 3–4 pelajaran: ringkasan konsep, contoh soal gaya TKA, strategi dan kesalahan umum. Tiap konsep menautkan ke pelajaran reguler |
| Evaluasi Akhir (4 bab) dan Simulasi TKA (8 bab) | 1–3 pelajaran rangkuman, lalu kuis |

**Yang dinilai langsung di browser**, karena skrip tidak tahu apakah tampilannya enak dilihat:

- Rapi di HP (390 px) dan laptop, di tema terang dan gelap. Semua kendali bisa dipakai dengan jari.
- Gambar dan alat dirancang selebar 360 satuan supaya tulisannya terbaca di HP. Arti warnanya tetap dalam satu bab.
- Rumus tidak perlu digeser di HP. Rumus panjang dipecah menjadi beberapa baris.
- Satuan ditulis di luar rumus (`$a = 3$ m/s²`), kecuali satuannya ikut dihitung.

Cara menulisnya ada di [README Learn](../README.md#menulis-materi) dan [README halaman contoh](../contoh/README.md#menulis-naskah).

## 7. Dua bab percontohan

Keduanya dibuat sebelum gayanya diputuskan. Isi, peta soal, dan hitungannya dipakai lagi. Tampilannya disesuaikan di Fase 1 (Gerak dan Gaya) dan Fase 2 (Bilangan Berpangkat): dari 21 pelajarannya, hanya 1 yang sudah punya tiga gambar atau latihan, dan 4 yang punya sesuatu untuk dicoba.

| | Bilangan Berpangkat (Matematika 8) | Gerak dan Gaya (IPA 7) |
|---|---:|---:|
| Naskah | [folder](../materi/Kelas8/Matematika/01%20Bilangan%20Berpangkat) | [folder](../materi/Kelas7/IPA/04%20Gerak%20dan%20Gaya) |
| Pelajaran | 10 | 11 |
| Kata materi | 1.392 | 1.886 |
| Contoh berlangkah | 16 | 14 |
| Cek pemahaman | 21 | 24 |
| Gambar | 10 | 14 |
| Simulasi | 2 | 2 |
| Kekeliruan buku yang diluruskan | 4 | 7 |

**Bilangan Berpangkat, Kelas 8**

| Pelajaran | Soal | Visual | Isi yang lama |
|---|---|---|---|
| 1. Pangkat sebagai Perkalian Berulang | 5, 13 | Kertas yang dilipat | 452 kata, 343 di antaranya di kartu yang membahas logaritma |
| 2. Mengalikan dan Membagi Pangkat | 1, 6, 12, 19, 20 | Faktor yang berjajar | Hanya kartu kerangka |
| 3. Pangkat dari Pangkat | 7, 16 | Kelompok di dalam kelompok | Hanya kartu "Kesalahan yang sering terjadi" |
| 4. Pangkat Nol dan Pangkat Negatif | 2, 14 | Tangga pembagian, simulasi pola pangkat | Hanya subjudul |
| 5. Bentuk Baku | 4, 11, 17, 18 | Pergeseran koma, simulasi skala semesta | 60 kata |
| 6. Akar dan Pangkat Pecahan | 8 | Sisi persegi, rusuk kubus | 137 kata, sebagian rangkuman yang salah tempat |
| 7. Menyederhanakan Akar | 3, 15 | Lantai persegi dari ubin | Satu kartu kerangka |
| 8. Menghitung dengan Akar | 9 | Batang akar yang disambung | Kosong |
| 9. Merasionalkan Penyebut | 10 | Titik yang sama di garis bilangan | Hanya kartu kerangka |
| 10. Rangkuman dan Latihan Campuran | semua | Lembar rangkuman, 1 halaman cetak | Kartu kerangka |

**Gerak dan Gaya, Kelas 7**

| Pelajaran | Soal | Visual |
|---|---|---|
| 1. Titik Acuan, Jarak, dan Perpindahan | 8 | Peta rute dari rumah ke sekolah |
| 2. Kelajuan dan Kecepatan | 2, 4, 7, 15 | Jarak dalam satu detik |
| 3. Gerak Lurus Beraturan dan Grafiknya | 17 | Tiga gambar grafik gerak |
| 4. Percepatan dan GLBB | 9, 18 | Posisi mobil tiap detik, simulasi gerak mobil |
| 5. Gaya dan Resultan Gaya | 1, 5, 10 | Dinamometer, tiga keadaan resultan gaya |
| 6. Jenis Gaya, Massa, dan Berat | 3, 11 | Gaya sentuh dan tak sentuh, berat tas di Bumi, Mars, dan Bulan |
| 7. Gaya Gesek (baru, dipisah dari pelajaran 6) | 6, 14, 19 | Kotak yang didorong makin kuat, simulasi dorong kotak |
| 8. Hukum I Newton | 12, 20 | Buku diam dan kotak yang kecepatannya tetap |
| 9. Hukum II Newton | 16 | Tiga gerobak dengan gaya dan massa berbeda |
| 10. Hukum III Newton | 13 | Dua anak di papan luncur yang saling mendorong |
| 11. Rangkuman dan Latihan Campuran | semua | Bagan alir, lembar rangkuman, 1 halaman cetak |

## 8. Tahapan

| Fase | Isi | Bab | Branch |
|---|---|---:|---|
| 0 | Persiapan aplikasi yang tidak bergantung pada bab ([bagian 9](#9-perubahan-aplikasi-dan-skrip)) | – | – |
| 1 | **Kelas 7** ([rencananya](kelas-7.md)), didahului memasang gaya barunya ke Learn | 13 | `SMP` |
| 2 | Kelas 8 ([rencananya](kelas-8.md)) | 13 | `SMP` |
| 3 | Kelas 9 | 10 | `SMP` |
| 4 | TKA SMP Matematika, versi ringkas ([rencananya](tka-smp.md)) | 8 | `SMP` |
| 5 | Kelas 10: Matematika, IPA ([rencananya](kelas-10.md)) | 15 | `SMA` |
| 6 | Kelas 11: Matematika, Fisika, Kimia, Biologi | 28 | `SMA` |
| 7 | Kelas 12: Matematika, Fisika, Kimia, Biologi | 35 | `SMA` |
| 8 | TKA SMA: 20 bab ringkas (Fisika, Matematika) dan 40 bab penuh (mapel lain) | 60 | `SMA` |
| | **Jumlah halaman yang sudah ada** | **182** | |
| 9 | Mapel baru, termasuk SD dan SMK ([bagian 10](#10-mapel-baru-fase-9) dan [semua mapel](semua-mapel.md)) | – | Sesuai jenjangnya |

- **SMP dulu** karena paling lemah: 53% pelajarannya tipis; khusus Matematika SMP 65%.
- **Di tiap kelas, bab semester genap didahulukan.** Untuk Kelas 9: Matematika bab 1 dan 4, IPA bab 1, 2, dan 6. Ini dugaan dari cakupan kuis latihan semester ganjilmu; ubah kalau sekolahmu berbeda.
- **TKA SMA terakhir** karena bab ringkasnya menautkan ke pelajaran Kelas 10–12 yang harus jadi dulu. Tahun 2026 ujiannya 26 Oktober–8 November. Kalau jadwal 2027 mirip, semua perlu selesai sebelum akhir Oktober 2027.

Yang menentukan kecepatan adalah tinjauanmu. Menulis satu bab beserta alat dan gambarnya kira-kira satu jam kerja Claude di laptop, dan meninjaunya kira-kira 30 menit. Perkiraan selesai kalau mulai Senin, 4 Januari 2027:

| Bab ditinjau per minggu | Kelas 7 | Kelas 8 | Kelas 9 | TKA SMP | Semua |
|---:|---|---|---|---|---|
| 3 | 7 Februari | 7 Maret | 28 Maret | 18 April | Maret 2028 |
| 5 | 24 Januari | 14 Februari | 28 Februari | 7 Maret | September 2027 |
| 7 | 17 Januari | 31 Januari | 14 Februari | 21 Februari | Juli 2027 |
| 10 | 17 Januari | 24 Januari | 31 Januari | 7 Februari | Mei 2027 |

**Dampaknya ke TKA SMP.** Simulasinya 1–4 Februari dan ujiannya 29 Maret–1 April 2027. Dengan urutan ini, 3 bab per minggu sudah terlambat. Kalau Matematika 8–9 dan TKA SMP Matematika mendahului IPA 8–9 (keputusan 3), bahannya siap 21 Maret, 21 Februari, 7 Februari, atau 31 Januari untuk 3, 5, 7, atau 10 bab per minggu.

## 9. Perubahan aplikasi dan skrip

Materi baru ditulis sebagai naskah `.md`, satu berkas per pelajaran, dengan rumus LaTeX. `node scripts/bangun.js` memeriksanya, lalu membuat `bab.json` yang dibaca situs. Bab lama tetap memakai `bab.json`-nya sampai ditulis ulang, dan soal kuis tetap JSON.

**Sudah jadi**

| Perubahan | Hasil |
|---|---|
| Pengubah naskah `scripts/bangun.js` | Salah tulis dilaporkan dengan nama berkas dan nomor baris. `--lihat` menampilkan naskah langsung di browser, `--situs` membuat halaman siap terbit |
| Pemeriksa bab baru di `cek_kualitas.py` | Panjang, visual, latihan, kartu, dan catatan `soal:` di tiap pelajaran. Batasnya masih yang lama |
| Hitung ulang persamaan, `cek_hitungan.py` | 297 hitungan di bab percontohan, tidak ada yang salah |
| Halaman contoh, `contoh/` | 10 pelajaran dari 10 mapel, 13 simulasi di Main simulasi, dan pemeriksa yang membuka semua halaman serta memainkan semua misinya |
| Bekerja tanpa CDN dan GPU | Pembuat dan penguji halaman bisa jalan di Claude Code cloud ([caranya](../contoh/README.md#di-komputer-cloud)) |
| 66 pelajaran rusak | 26 yang menampilkan LaTeX mentah dan 40 yang menampilkan `[object Object]` sudah tampil benar |
| Tampilan di HP | Semua 1.579 halaman pas di layar 320–390 px. Rumus yang harus digeser turun dari 1.056 menjadi 233, semuanya di bab lama |
| Tema gelap dan cetak | Gambar dan simulasi ikut gelap. Cetakan selalu terang, dan lembar rangkuman muat 1 halaman |
| Beranda, di Learn dan Kuis | SMA dan SMK terpisah, dengan tombol untuk melompat ke jenjangnya |
| Ikon dan warna, di Learn dan Kuis | Setiap mapel di `_Source` dan setiap judul bab punya ikon berwarna. Aturannya di bawah |

**Aturan ikon (diputuskan 23 Desember 2026, berlaku di Learn dan Kuis)**

- Kelas 7–12 memakai angka. TKA SMP, TKA SMA Wajib dan Pilihan, UTBK, Olimpiade, dan kelompok lain yang bukan kelas memakai ikon.
- Semua kotaknya berwarna penuh, termasuk kotak angka kelas, supaya setara.
- Setiap mapel punya ikon dan warna sendiri, sama di semua halaman.
- Setiap bab memakai ikon sesuai topiknya, dan warna kotaknya mengikuti topik, bukan mapel, supaya halaman dalam tidak sewarna semua. Nomor bab tetap ditulis kecil, misalnya "Bab 3".
- Gambar, warna, dan aturan pemilihannya hanya diubah di `scripts/buat_ikon.py`. Jalankan skrip itu setelah menambah mapel atau bab: hasilnya ditulis ke Learn dan kedua salinan Kuis, dan judul bab yang belum punya ikon dilaporkan.

**Belum**

| Perubahan | Alasan | Kapan |
|---|---|---|
| Gaya halaman contoh dipasang ke Learn | Tanpa ini bab baru belum bisa memakai alat, tebakan, dan contoh bertahap ([rinciannya](kelas-7.md#tahap-1-pasang-gayanya-ke-learn)) | Awal Fase 1 |
| Halaman Main simulasi di Learn | Halamannya baru ada di `contoh/`. Daftarnya bisa dibuat otomatis: 256 simulasi yang terpasang sudah punya judul dan tugas. Tambahannya pencarian, saringan kelas dan mapel, serta gambar kecil | Fase 0 |
| `scripts/sinkron_kuis.py` dan `kuis-learn.json` | Menjaga aturan kuis di bagian 4 | Fase 0 |
| Kode aplikasi kuis di Learn disamakan dengan Kuis | Belum mendukung esai dan UTBK. Setelah disalin, pastikan menu Belajar dan Kelas masih muncul | Fase 0 |
| LaTeX di aplikasi Kuis | Keputusan 9. Dikerjakan setelah sinkron kuis supaya cukup sekali | Fase 0 |
| Cara terbit `_situs/` | Keputusan 8 | Fase 0 |
| Istilah | "UTBK-TKA" masih dipakai di 9 bab, termasuk TKA SMP, padahal keduanya ujian berbeda. Di kerangka pedagogis: "Tes Kompetensi Akademik" menjadi "Tes Kemampuan Akademik", PUEBI menjadi EYD Edisi V | Fase 0 dan saat babnya dikerjakan |
| Rumus kimia seperti H₂O | Lebih mudah ditulis dengan tambahan KaTeX bernama mhchem. Perlu izinmu karena harus diunduh | Sebelum bab Kimia |
| Gambar lama di HP | Tulisannya masih kecil. Diganti saat babnya ditulis ulang | Fase 1–8 |
| Cetak satu pelajaran penuh | Pilihan jawaban dan langkah contoh belum ikut tercetak | Bila dibutuhkan |
| Opsional: tanda pelajaran selesai, dan saran pelajaran dari soal yang salah ("Salah di nomor 5? Baca pelajaran 1") | Memakai catatan `soal:` di tiap pelajaran | Setelah Fase 1 |

## 10. Mapel baru (Fase 9)

Buku resminya sudah tersimpan di laptop, dan tautannya ada di `buku.json`. Tiap bab baru perlu kuis 20 soal yang dibuat di Kuis dulu, baru materinya ditulis.

| Gelombang | Mapel | Bab buku | Kuis yang sudah ada |
|---|---|---:|---|
| A | Bahasa Indonesia 7, 8, dan 9 | 16 | Kelas 7 bab 2, 3, 4, dan 6 (masing-masing 3 paket) |
| B | TKA SMP Bahasa Indonesia | sesuai kisi-kisi | Belum ada |
| C | Bahasa Inggris 7–9 | 15 | Belum ada |
| D | IPS, Pendidikan Pancasila, Informatika 7–9 | 40 | Pancasila 7 bab 3 (3 paket) |
| E | Matematika Tingkat Lanjut 11–12 | 10 | Hanya versi TKA |
| F | Bahasa Indonesia dan Bahasa Inggris 10–12 | 32 | Hanya versi TKA |
| G | IPS 10; Ekonomi, Geografi, Sosiologi, Sejarah 11–12 | 34 | Hanya Ekonomi versi TKA |
| H | Pendidikan Pancasila dan Informatika 10–12 | 30 | Belum ada |

Jumlahnya 177 bab di luar TKA, hampir sebanyak Learn sekarang. Jadi putuskan per gelombang, jangan sekaligus.

## 11. Alur kerja

Langkah menulis satu bab sama untuk semua kelas: [cara mengerjakan satu bab](kelas-7.md#cara-mengerjakan-satu-bab). Setiap kelas berikutnya mendapat rencana sendiri seperti `kelas-7.md` sebelum babnya ditulis.

**Dari HP.** Claude Code di cloud bekerja di branch jenjangnya dan tidak menyentuh `main`. Catatan singkat, misalnya ide atau koreksi, bisa ditulis di [kotak masuk](kotak-masuk.md) lewat GitHub.

**Dari laptop.** Kalau satu bagian sudah selesai, tulis "**Periksa dan merge branch SMP**". Claude Code memeriksa isinya, menguji halamannya, mencocokkan yang perlu dengan buku resmi, lalu merge ke `main`. Aturannya di [`CLAUDE.md`](../CLAUDE.md).

## Lampiran A. Daftar bab

Ganti ☐ menjadi ☑ saat bab baru masuk ke `main`. Kolom **Tipis**, **Tanpa visual**, dan **Bertumpuk** menghitung pelajaran di materi yang lama. **Tambahan** adalah paket di aplikasi Kuis yang belum ditarik ke Learn.

### Fase 1: Kelas 7 (13 bab)

Urutan mengerjakannya ada di [rencana Kelas 7](kelas-7.md).

**Kelas 7 · Matematika** (buku: [Matematika Kelas 7](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika-BS-KLS-VII.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Bilangan Bulat | 12 | – | 6 | – | 1 | +2 |
| ☐ | 02 Bilangan Rasional | 10 | 5 | 7 | – | 1 | +2 |
| ☐ | 03 Rasio dan Perbandingan | 11 | 9 | 8 | – | 1 | +2 |
| ☐ | 04 Bentuk Aljabar | 11 | 7 | 8 | 1 | 1 | +2 |
| ☐ | 05 Kesebangunan | 10 | 7 | 6 | 1 | 1 | +2 |
| ☐ | 06 Data dan Diagram | 9 | 6 | 5 | – | 1 | +2 |

**Kelas 7 · IPA** (buku: [IPA Kelas 7](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/IPA_BS_KLS_VII_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Hakikat Ilmu Sains dan Metode Ilmiah | 8 | 3 | 4 | 2 | 1 | +2 |
| ☐ | 02 Zat dan Perubahannya | 8 | 1 | 4 | 7 | 4 | – |
| ☐ | 03 Suhu, Kalor, dan Pemuaian | 8 | 5 | 4 | 1 | 1 | +2 |
| ☐ | 04 Gerak dan Gaya **(percontohan, sudah memakai gaya baru di `SMP`)** | 10 | 8 | 7 | – | 1 | +2 |
| ☐ | 05 Karakteristik dan Klasifikasi Makhluk Hidup | 9 | – | 6 | 8 | 1 | +2 |
| ☐ | 06 Ekologi dan Pelestarian Lingkungan | 9 | 5 | 5 | – | 1 | +2 |
| ☐ | 07 Bumi dan Tata Surya | 10 | 1 | 7 | 9 | 1 | +2 |

### Fase 2: Kelas 8 (13 bab)

**Kelas 8 · Matematika** (buku: [Matematika Kelas 8](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika-BS-KLS-VIII-Baru.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Bilangan Berpangkat **(percontohan, tinggal disesuaikan)** | 10 | 7 | 7 | 1 | 1 | – |
| ☐ | 02 Teorema Pythagoras | 9 | 7 | 6 | – | 1 | – |
| ☐ | 03 Persamaan dan Pertidaksamaan Linear | 9 | 6 | 7 | – | 1 | – |
| ☐ | 04 Relasi dan Fungsi | 9 | 7 | 7 | – | 1 | – |
| ☐ | 05 Persamaan Garis Lurus | 11 | 9 | 8 | 1 | 1 | – |
| ☐ | 06 Statistika | 9 | 6 | 6 | – | 1 | – |

**Kelas 8 · IPA** (buku: [IPA Kelas 8](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/IPA_BS_KLS_VIII_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Sistem Pencernaan dan Peredaran Darah | 10 | 6 | 6 | 2 | 1 | – |
| ☐ | 02 Sistem Pernapasan dan Ekskresi | 11 | 7 | 9 | 1 | 1 | – |
| ☐ | 03 Usaha, Energi, dan Pesawat Sederhana | 11 | 8 | 8 | 1 | 1 | – |
| ☐ | 04 Tekanan pada Zat | 10 | 1 | 6 | 9 | 1 | – |
| ☐ | 05 Gelombang dan Cahaya | 11 | 7 | 8 | 1 | 1 | – |
| ☐ | 06 Pemisahan Campuran | 9 | 5 | 6 | 2 | 1 | – |
| ☐ | 07 Tanah bagi Kehidupan Berkelanjutan | 9 | 6 | 6 | – | 1 | – |

### Fase 3: Kelas 9 (10 bab)

**Kelas 9 · Matematika** (buku: [Matematika Kelas 9](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika_BS_KLS_IX.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Sistem Persamaan Linear Dua Variabel | 9 | 8 | 6 | – | 1 | – |
| ☐ | 02 Bangun Ruang | 10 | 8 | 5 | 1 | 1 | – |
| ☐ | 03 Transformasi | 11 | 5 | 5 | 1 | 4 | – |
| ☐ | 04 Peluang dan Pemilihan Sampel | 11 | 8 | 8 | – | 1 | – |

**Kelas 9 · IPA** (buku: [IPA Kelas 9](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/IPA_BS_KLS_IX_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Sistem Koordinasi dan Homeostasis Tubuh Manusia | 10 | 4 | 7 | 1 | 1 | – |
| ☐ | 02 Zat Aditif dan Zat Adiktif | 9 | 1 | 7 | 1 | 1 | – |
| ☐ | 03 Sistem Reproduksi Manusia | 10 | 3 | 5 | 1 | 1 | – |
| ☐ | 04 Pewarisan Sifat dan Bioteknologi | 10 | 4 | 7 | 1 | 1 | – |
| ☐ | 05 Listrik, Magnet, dan Energi Alternatif | 14 | 7 | 11 | – | 1 | – |
| ☐ | 06 Isu-Isu Lingkungan | 9 | 1 | 5 | 1 | 1 | – |

### Fase 4: TKA SMP (8 bab)

**TKA SMP · Matematika** (versi ringkas; acuan: kerangka TKA dan pelajaran reguler)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Bilangan | 7 | 1 | 7 | 6 | 3 | – |
| ☐ | 02 Persamaan dan Pertidaksamaan | 6 | 1 | 5 | 5 | 3 | – |
| ☐ | 03 Bentuk Aljabar | 6 | 1 | 6 | 5 | 3 | – |
| ☐ | 04 Fungsi | 7 | 1 | 6 | 6 | 3 | – |
| ☐ | 05 Baris dan Deret | 6 | 1 | 6 | 5 | 3 | – |
| ☐ | 06 Geometri dan Pengukuran | 8 | 1 | 6 | 7 | 3 | – |
| ☐ | 07 Data dan Peluang | 7 | 1 | 5 | 6 | 3 | – |
| ☐ | 08 Simulasi TKA | 3 | 2 | 3 | – | 3 | – |

### Fase 5: Kelas 10 (15 bab)

**Kelas 10 · Matematika** (buku: [Matematika Kelas 10](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika_BS_KLS_X_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Eksponen dan Logaritma | 15 | 1 | 13 | 14 | 1 | – |
| ☐ | 02 Barisan dan Deret | 11 | 1 | 8 | – | 1 | – |
| ☐ | 03 Perbandingan Trigonometri | 11 | – | 9 | – | 1 | – |
| ☐ | 04 Sistem Persamaan dan Pertidaksamaan Linear | 10 | 1 | 6 | – | 1 | – |
| ☐ | 05 Persamaan dan Fungsi Kuadrat | 12 | – | 8 | – | 1 | – |
| ☐ | 06 Representasi dan Interpretasi Data | 12 | – | 7 | – | 1 | – |
| ☐ | 07 Peluang | 10 | – | 7 | – | 1 | – |

**Kelas 10 · IPA** (buku: [IPA Kelas 10](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/IPA_BS_KLS_X_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Sistem Pengukuran dalam Kerja Ilmiah | 9 | 1 | 7 | 8 | 1 | – |
| ☐ | 02 Virus dan Peranannya | 10 | 5 | 7 | 1 | 1 | – |
| ☐ | 03 Struktur Atom Fakta di Balik Materi | 13 | 7 | 9 | 2 | 1 | – |
| ☐ | 04 Hukum Dasar Kimia di Sekitar Kita | 10 | 7 | 8 | 1 | 1 | – |
| ☐ | 05 Kimia Hijau dalam Pembangunan Berkelanjutan 2030 | 9 | 4 | 6 | 1 | 1 | – |
| ☐ | 06 Keanekaragaman Makhluk Hidup, Interaksi, dan Peranannya di Alam | 9 | 3 | 5 | 2 | 1 | – |
| ☐ | 07 Energi Terbarukan | 10 | 6 | 8 | – | 1 | – |
| ☐ | 08 Perubahan Iklim | 9 | 3 | 6 | 1 | 1 | – |

### Fase 6: Kelas 11 (28 bab)

**Kelas 11 · Matematika** (buku: [Matematika Kelas 11](https://static.sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika_BS_KLS_XI_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Analisis Data Bivariat | 10 | – | 7 | – | 3 | – |
| ☐ | 02 Komposisi Fungsi dan Fungsi Invers | 11 | – | 9 | – | 3 | – |
| ☐ | 03 Transformasi Fungsi | 10 | 1 | 5 | – | 3 | – |
| ☐ | 04 Lingkaran | 12 | – | 7 | – | 3 | – |

**Kelas 11 · Fisika** (buku: [Fisika Kelas 11](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Fisika-BS-KLS-XI.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Vektor | 8 | – | 2 | – | 1 | +2 |
| ☐ | 02 Kinematika | 9 | – | 4 | – | 1 | +2 |
| ☐ | 03 Dinamika Gerak Partikel | 12 | – | 8 | – | 1 | +2 |
| ☐ | 04 Fluida | 11 | – | 8 | 1 | 1 | +2 |
| ☐ | 05 Gelombang, Bunyi, dan Cahaya | 11 | – | 7 | – | 3 | – |
| ☐ | 06 Kalor | 10 | – | 5 | – | 1 | +2 |
| ☐ | 07 Termodinamika | 11 | – | 8 | – | 1 | +2 |

**Kelas 11 · Kimia** (buku: [Kimia Kelas 11](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Kimia-BS-KLS-XI.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Struktur Atom dan Sistem Periodik Unsur | 10 | – | 5 | 10 | 1 | – |
| ☐ | 02 Ikatan Kimia | 11 | – | 8 | 11 | 1 | – |
| ☐ | 03 Stoikiometri | 11 | – | 8 | 11 | 1 | – |
| ☐ | 04 Hidrokarbon | 10 | – | 7 | 10 | 1 | – |
| ☐ | 05 Termokimia | 11 | – | 5 | 11 | 2 | – |
| ☐ | 06 Kinetika Kimia | 10 | – | 6 | 10 | 1 | – |
| ☐ | 07 Kesetimbangan Kimia | 11 | 1 | 8 | 10 | 1 | – |
| ☐ | 08 Evaluasi Akhir | 6 | – | 1 | 6 | 1 | – |

**Kelas 11 · Biologi** (buku: [Biologi Kelas 11](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Biologi-BS-KLS-XI.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Menjelajah Sel | 11 | – | 9 | 11 | 1 | – |
| ☐ | 02 Pergerakan Zat melalui Membran Sel | 10 | – | 6 | 10 | 1 | – |
| ☐ | 03 Proses Pengaturan pada Tumbuhan | 10 | – | 8 | 10 | 1 | – |
| ☐ | 04 Transpor dan Pertukaran Zat pada Manusia | 10 | – | 7 | 10 | 7 | – |
| ☐ | 05 Sistem Pertahanan Tubuh terhadap Penyakit | 12 | – | 10 | 12 | 1 | – |
| ☐ | 06 Mobilitas pada Manusia | 11 | – | 8 | 11 | 1 | – |
| ☐ | 07 Hormon dalam Reproduksi Manusia | 9 | – | 7 | 9 | 1 | – |
| ☐ | 08 Tumbuh Kembang Makhluk Hidup | 9 | – | 7 | 9 | 1 | – |
| ☐ | 09 Evaluasi Akhir | 5 | – | 1 | 5 | 1 | – |

### Fase 7: Kelas 12 (35 bab)

**Kelas 12 · Matematika** (buku: [Matematika Kelas 12](https://static.sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Matematika_BS_KLS_XII_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Barisan dan Deret | 7 | 1 | 5 | – | 1 | – |
| ☐ | 02 Investasi dan Pinjaman | 8 | – | 3 | – | 1 | – |
| ☐ | 03 Kaidah Pencacahan | 10 | – | 5 | 1 | 1 | – |
| ☐ | 04 Peluang | 8 | – | 4 | – | 1 | – |

**Kelas 12 · Fisika** (buku: [Fisika Kelas 12](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Fisika_BS_KLS_XII.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Listrik Statis | 9 | 1 | 4 | – | 1 | – |
| ☐ | 02 Listrik Arus Searah | 9 | 1 | 5 | 1 | 1 | – |
| ☐ | 03 Kemagnetan | 12 | – | 7 | – | 1 | – |
| ☐ | 04 Arus Bolak-Balik | 9 | 1 | 5 | – | 1 | – |
| ☐ | 05 Gelombang Elektromagnetik | 9 | 1 | 7 | – | 1 | – |
| ☐ | 06 Pengantar Instrumentasi Digital | 12 | 1 | 9 | – | 1 | – |
| ☐ | 07 Relativitas | 9 | 1 | 7 | – | 1 | – |
| ☐ | 08 Gejala Kuantum | 9 | 1 | 6 | – | 1 | – |
| ☐ | 09 Fisika Inti dan Radioaktivitas | 11 | 1 | 8 | – | 1 | – |

**Kelas 12 · Kimia** (buku: [Kimia Kelas 12](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Kimia_BS_KLS_XII.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Asam dan Basa | 7 | 1 | 5 | 1 | 1 | – |
| ☐ | 02 Hidrolisis Garam dan Larutan Penyangga | 10 | 1 | 8 | – | 1 | – |
| ☐ | 03 Stoikiometri Larutan, Titrasi, dan Kelarutan | 11 | 1 | 9 | 1 | 1 | – |
| ☐ | 04 Sifat Koligatif Larutan | 10 | 1 | 9 | – | 1 | – |
| ☐ | 05 Koloid | 10 | 1 | 8 | – | 1 | – |
| ☐ | 06 Elektrolit dan Reaksi Redoks | 8 | 1 | 5 | – | 1 | – |
| ☐ | 07 Sel Elektrokimia | 11 | – | 9 | – | 1 | – |
| ☐ | 08 Gugus Fungsi Senyawa Karbon | 11 | – | 9 | – | 1 | – |
| ☐ | 09 Polimer | 8 | – | 6 | – | 1 | – |
| ☐ | 10 Polimer Alam dan Biomolekul | 12 | – | 10 | – | 1 | – |
| ☐ | 11 Evaluasi Akhir | 6 | 4 | 1 | 1 | 1 | – |

**Kelas 12 · Biologi** (buku: [Biologi Kelas 12](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Biologi_BS_KLS_XII_Rev.pdf))

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Enzim | 9 | – | 7 | 9 | 1 | – |
| ☐ | 02 Respirasi Seluler dan Fermentasi | 10 | – | 8 | 9 | 1 | – |
| ☐ | 03 Fotosintesis | 11 | – | 10 | 11 | 1 | – |
| ☐ | 04 Materi Genetik dan Sintesis Protein | 10 | 1 | 9 | 9 | 1 | – |
| ☐ | 05 Pembelahan Sel | 10 | – | 8 | 9 | 1 | – |
| ☐ | 06 Pewarisan Sifat | 11 | – | 9 | 11 | 1 | – |
| ☐ | 07 Asal-Usul Kehidupan dan Teori Evolusi | 10 | – | 9 | 9 | 1 | – |
| ☐ | 08 Mekanisme dan Bukti Evolusi | 10 | 1 | 8 | 9 | 1 | – |
| ☐ | 09 Bioteknologi Konvensional | 9 | 5 | 7 | 1 | 1 | – |
| ☐ | 10 Bioteknologi Modern dan Bioetika | 11 | 4 | 10 | 2 | 1 | – |
| ☐ | 11 Evaluasi Akhir | 6 | 4 | 2 | 2 | 1 | – |

### Fase 8: TKA SMA (60 bab)

**TKA SMA · Matematika** (versi ringkas; acuan: kerangka TKA dan pelajaran reguler)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Bilangan | 8 | 1 | 6 | 7 | 1 | – |
| ☐ | 02 Persamaan dan Pertidaksamaan | 8 | 1 | 6 | 7 | 1 | – |
| ☐ | 03 Fungsi | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 04 Baris dan Deret | 7 | 1 | 5 | 6 | 1 | – |
| ☐ | 05 Geometri dan Trigonometri | 8 | 1 | 6 | 7 | 1 | – |
| ☐ | 06 Data dan Peluang | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 07 Simulasi TKA | 3 | – | 3 | – | 1 | – |

**TKA SMA · Fisika** (versi ringkas; acuan: kerangka TKA dan pelajaran reguler)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Pengukuran dan Gerak Lurus | 9 | – | 7 | 8 | 1 | – |
| ☐ | 02 Gerak Parabola dan Gerak Melingkar | 9 | – | 7 | 8 | 1 | – |
| ☐ | 03 Hukum Newton tentang Gerak | 9 | – | 7 | 8 | 1 | – |
| ☐ | 04 Momentum dan Impuls | 7 | – | 7 | 7 | 1 | – |
| ☐ | 05 Dinamika Rotasi dan Kesetimbangan | 8 | – | 8 | 7 | 1 | – |
| ☐ | 06 Fluida Statis dan Dinamis | 8 | – | 6 | 7 | 1 | – |
| ☐ | 07 Gelombang dan Bunyi | 8 | 1 | 5 | 7 | 1 | – |
| ☐ | 08 Cahaya dan Alat Optik | 8 | 1 | 7 | 7 | 1 | – |
| ☐ | 09 Kalor dan Pemanasan Global | 7 | 1 | 4 | 6 | 1 | – |
| ☐ | 10 Gas Ideal dan Termodinamika | 8 | 1 | 5 | 7 | 1 | – |
| ☐ | 11 Listrik Statis | 7 | – | 2 | 6 | 1 | – |
| ☐ | 12 Rangkaian Arus Searah | 7 | 1 | 5 | 6 | 1 | – |
| ☐ | 13 Simulasi TKA | 3 | – | 3 | – | 1 | – |

**TKA SMA · Bahasa Indonesia** (versi penuh; acuan: kerangka TKA dan buku resmi)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Strategi Membaca dan Bentuk Soal TKA | 6 | 1 | 6 | 5 | 1 | – |
| ☐ | 02 Kosakata dan Kata Serapan | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 03 Gagasan Pokok, Kerangka, dan Hubungan Antarkalimat | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 04 Teks Informasi Tunggal dan Jamak | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 05 Teks Fiksi Cerpen dan Novel | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 06 Puisi dan Drama | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 07 Simulasi TKA | 3 | 2 | 3 | 1 | 1 | – |

**TKA SMA · Bahasa Inggris** (versi penuh; acuan: kerangka TKA dan buku resmi)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Strategi Membaca dan Bentuk Soal TKA | 6 | – | 5 | 5 | 1 | – |
| ☐ | 02 Descriptive Text | 7 | – | 6 | 6 | 1 | – |
| ☐ | 03 Recount Text | 7 | – | 6 | 6 | 1 | – |
| ☐ | 04 Narrative Text | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 05 Procedure Text | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 06 Analytical Exposition Text | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 07 Simulasi TKA | 3 | – | 3 | 2 | 1 | – |

**TKA SMA · Bahasa Inggris Tingkat Lanjut** (versi penuh; acuan: kerangka TKA dan buku resmi)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Strategi Membaca Teks Argumentatif | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 02 Analytical Exposition Text | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 03 Hortatory Exposition Text | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 04 Discussion Text | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 05 Menilai Argumen dan Kredibilitas Informasi | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 06 Membaca Data dan Sintesis Informasi | 7 | 1 | 6 | 6 | 1 | – |
| ☐ | 07 Simulasi TKA | 3 | – | 3 | 2 | 1 | – |

**TKA SMA · Matematika Tingkat Lanjut** (versi penuh; acuan: kerangka TKA dan buku resmi)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Matriks | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 02 Program Linear | 6 | 1 | 5 | 5 | 1 | – |
| ☐ | 03 Polinomial | 6 | 1 | 6 | 5 | 1 | – |
| ☐ | 04 Fungsi dan Grafiknya | 5 | 1 | 5 | 4 | 1 | – |
| ☐ | 05 Vektor | 6 | 1 | 4 | 5 | 1 | – |
| ☐ | 06 Lingkaran | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 07 Transformasi Geometri | 7 | 1 | 3 | 6 | 1 | – |
| ☐ | 08 Limit Fungsi | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 09 Simulasi TKA | 3 | 1 | 3 | – | 1 | – |

**TKA SMA · Ekonomi** (versi penuh; acuan: kerangka TKA dan buku resmi)

| | Bab | Pelajaran | Tipis | Tanpa visual | Bertumpuk | Kuis | Tambahan |
|---|---|---:|---:|---:|---:|---:|---:|
| ☐ | 01 Konsep Dasar Ilmu Ekonomi | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 02 Permintaan, Penawaran, dan Keseimbangan Pasar | 8 | 1 | 8 | 7 | 1 | – |
| ☐ | 03 Pendapatan Nasional dan Pembangunan Ekonomi | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 04 Ketenagakerjaan dan Inflasi | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 05 Bank Sentral dan Kebijakan Moneter | 6 | 1 | 6 | 5 | 1 | – |
| ☐ | 06 Kebijakan Fiskal dan Perpajakan | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 07 Manajemen Badan Usaha | 6 | 1 | 6 | 5 | 1 | – |
| ☐ | 08 Ekonomi Internasional | 6 | 1 | 6 | 5 | 1 | – |
| ☐ | 09 Akuntansi Keuangan Dasar | 7 | 1 | 7 | 6 | 1 | – |
| ☐ | 10 Simulasi TKA | 3 | 1 | 3 | 2 | 1 | – |

### Fase 9: bab baru yang kuisnya sudah ada di Learn (4 bab)

**Kelas 7 · Bahasa Indonesia** (buku: [Bahasa Indonesia Kelas 7](https://static-sc.cloudapp.web.id/content/pdf/bukuteks/kurikulum21/Bahasa_Indonesia_BS_KLS_VII_Rev.pdf); kuis sudah ada, materi belum)

| | Bab | Pelajaran | Kuis |
|---|---|---:|---:|
| ☐ | 02 Cerita Fiksi | – | 3 |
| ☐ | 03 Teks Prosedur | – | 3 |
| ☐ | 04 Teks Berita | – | 3 |
| ☐ | 06 Surat Pribadi | – | 3 |

## Lampiran B. Sumber

Angka tentang aplikasi dihitung 23 Desember 2026 dari `katalog.json`, semua `bab.json`, dan semua berkas soal di kedua repo. "Contoh atau cek sama dengan soal" berarti kalimatnya sama, atau hampir sama dengan angka dan jawaban yang sama; yang hanya mirip tidak dihitung. Semua 12.952 rumus di materi lolos KaTeX. Waktu tampil pelajaran diukur di komputer ini dengan jaringan tiruan 1,6 Mbps dan jeda 150 milidetik.

Tanggal TKA SMP 2027 berasal dari pemberitaan media dan belum ditemukan di situs resmi. Cek lagi setelah pedoman resminya terbit.

- Jadwal TKA SD dan SMP 2027: [Pojoksatu](https://pojoksatu.id/edugov/jadwal-tka-sd-dan-smp-2027-lengkap-pendaftaran-dibuka-6-januari-ini-sesi-dan-materi-ujiannya), [Bloomberg Technoz](https://www.bloombergtechnoz.com/detail-news/128137/jadwal-tka-sd-dan-smp-2027-cek-pembagian-sesi-ujiannya/2)
- TKA SD dan SMP hanya menguji Bahasa Indonesia dan Matematika: [BBPMP Jawa Timur, Kemendikdasmen](https://bbpmpjatim.kemendikdasmen.go.id/main/jadwal-tka-tingkat-sd-smp-dan-mata-pelajaran-yang-diujikan/) (siklus 2026), [Pojoksatu](https://pojoksatu.id/edugov/tka-sd-smp-2027-hanya-uji-2-mata-pelajaran-ini-daftar-mapel-jadwal-dan-sesi-ujiannya) (siklus 2027)
- Jadwal TKA SMA 2026: [BBPMP Jawa Timur, Kemendikdasmen](https://bbpmpjatim.kemendikdasmen.go.id/main/15012-2/)
- Capaian Pembelajaran yang berlaku (Keputusan Kepala BSKAP 046/H/KR/2025, yang berubah hanya mapel Agama): [siaran pers Kemendikdasmen](https://www.kemendikdasmen.go.id/siaran-pers/15636-capaian-pembelajaran-baru-telah-terbit-yang-berubah-hanya-mata-pelajaran-agama-dan-budi-pekerti)
- EYD Edisi V: [Keputusan 0424/I/BS.00.01/2022](https://id.wikisource.org/wiki/Keputusan_Kepala_Badan_Pengembangan_dan_Pembinaan_Bahasa_Nomor_0424/I/BS.00.01/2022)
- Buku resmi: tautannya di [`buku.json`](../buku.json)
