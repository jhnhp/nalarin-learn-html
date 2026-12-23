# Rencana tulis ulang Kelas 10

Dibuat 23 Desember 2026. Isinya urutan dan daftar pelajaran untuk menulis ulang 15 bab Kelas 10 di branch `SMA`, dengan gaya [halaman contoh](../contoh/README.md). Standar isinya ada di [rencana utama, bagian 6](nalarin-learn.md#6-standar-pelajaran-baru), dan langkahnya di [cara mengerjakan satu bab](kelas-7.md#cara-mengerjakan-satu-bab).

Yang tidak berubah: soal dan kunci kuis, nama folder bab, dan alamat pelajaran lama. Pelajaran yang digabung diteruskan dengan `lama:`.

`SMA` dibangun di atas `SMP`, karena gaya barunya dipasang di sana. Jadi `SMP` perlu masuk `main` lebih dulu. Benda dan latarnya dirender langsung di laptop, tidak lewat pratinjau.

## Urutan dan status

Bab yang diduga semester genap didahulukan. Ubah kalau sekolahmu berbeda.

**Pembagian kerja (23 Desember 2026):** beberapa sesi Claude Code di laptop bekerja di branch `SMA`, dan masing-masing hanya mengubah folder babnya sendiri. Sesi pertama: Matematika 5, 6, 7 dan IPA 5–8. Sesi kedua: IPA 1–4, gambarnya didaftarkan di `contoh/blender/daftar-render-sma-ipa.json`. Matematika 1–4 dikerjakan sesi yang diberi promptnya oleh pemilik, gambarnya di `contoh/blender/daftar-render-sma-mtk.json`. Daftarnya dipisah supaya tidak bentrok.

| | Urutan | Bab | Pelajaran | Halaman buku |
|---|---:|---|---:|---|
| ☑ | 1 | Matematika 5 Persamaan dan Fungsi Kuadrat | 12 | 129–176 |
| ☑ | 2 | Matematika 6 Representasi dan Interpretasi Data | 12 | 177–238 |
| ☑ | 3 | Matematika 7 Peluang | 11 | 239–270 |
| ☑ | 4 | IPA 5 Kimia Hijau | 10 | 149–172 |
| ☑ | 5 | IPA 6 Keanekaragaman Makhluk Hidup | 10 | 173–206 |
| ☑ | 6 | IPA 7 Energi Terbarukan | 12 | 207–230 |
| ☐ | 7 | IPA 8 Perubahan Iklim | 10 | 231–akhir |
| ☑ | 8 | Matematika 1 Eksponen dan Logaritma | 13 | 1–34 |
| ☑ | 9 | Matematika 2 Barisan dan Deret | 10 | 35–70 |
| ☑ | 10 | Matematika 3 Perbandingan Trigonometri | 11 | 71–106 |
| ☑ | 11 | Matematika 4 Sistem Persamaan dan Pertidaksamaan Linear | 9 | 107–128 |
| ☑ | 12 | IPA 1 Sistem Pengukuran | 10 | 1–40 |
| ☑ | 13 | IPA 2 Virus dan Peranannya | 9 | 41–66 |
| ☑ | 14 | IPA 3 Struktur Atom | 12 | 67–114 |
| ☑ | 15 | IPA 4 Hukum Dasar Kimia | 9 | 115–148 |

Ganti ☐ menjadi ☑ saat babnya lolos semua pemeriksaan, dan tulis ✔ di belakang judulnya setelah masuk `main`.

Semua bab punya satu paket kuis berisi 20 soal, dan semuanya sudah ada di Learn.

## Cara membaca daftar pelajaran

**Asal** adalah nomor pelajaran lama di `bab.json`. **Soal** adalah nomor soal kuis yang harus terjawab dengan bekal pelajaran itu. Pembuka dan alatnya masih usul; angkanya tidak boleh sama dengan soal kuis. Peta akhirnya ditulis di `bab.md` masing-masing.

## Matematika

### Matematika 5 · Persamaan dan Fungsi Kuadrat

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Persamaan yang Punya Kuadrat | 1 | 2, 6 | Taman persegi panjang yang luasnya sudah ditentukan |
| 2 | Memfaktorkan | 2 | 1 | Susun ubin aljabar menjadi persegi panjang |
| 3 | Melengkapkan Kuadrat | 3 | 7 | Persegi yang kurang satu pojok |
| 4 | Rumus ABC | 4 | 8 | Satu rumus untuk semua persamaan kuadrat |
| 5 | Diskriminan | 4 | 4, 9, 10 | Berapa kali parabola menyentuh sumbu x? |
| 6 | Jumlah dan Hasil Kali Akar | 5, 6 | 14 | Menebak akar tanpa menyelesaikan persamaannya |
| 7 | Dari Cerita ke Persamaan | baru | 16 | Bingkai foto, dan kendaraan yang dipercepat |
| 8 | Bentuk Parabola | 7 | 5 | Ubah a, b, dan c satu per satu |
| 9 | Sumbu Simetri dan Titik Puncak | 8 | 3, 11 | Lipat parabola tepat di tengah |
| 10 | Dari Grafik ke Rumus | 9, 10 | 12, 13 | Cocokkan parabola dengan lengkung jembatan |
| 11 | Nilai Terbesar dan Terkecil | 11 | 15, 17–20 | Kandang di tepi sungai, harga jus, dan bola yang dilempar |
| 12 | Rangkuman | 12 | semua | – |

### Matematika 6 · Representasi dan Interpretasi Data

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Mengelompokkan Data | 1 | 4 | Ubah lebar kelasnya, lihat ceritanya berubah |
| 2 | Histogram dan Poligon | 2 | 3, 5 | Ubah tinggi batangnya |
| 3 | Ogive | 3 | – | Berapa orang yang nilainya di bawahmu? |
| 4 | Rata-Rata, Median, dan Modus | baru | 1, 2, 8, 16, 17 | Papan jungkat-jungkit: rata-rata adalah titik seimbangnya |
| 5 | Rata-Rata dari Histogram | 4 | 7 | Titik tengah sebagai wakil kelas |
| 6 | Median dan Modus Data Kelompok | 5, 6 | 15 | Belah luas histogram tepat di tengah |
| 7 | Kuartil dan Persentil | 7 | 10 | Potong antrean menjadi empat |
| 8 | Box Plot dan Pencilan | 8 | 11, 12, 18 | Geser data terbesar sampai menjadi pencilan |
| 9 | Ragam dan Simpangan Baku | 9 | 6, 13 | Dua pemanah dengan rata-rata yang sama |
| 10 | Diagram Pencar | 10 | 19, 20 | Tarik garis di antara titik-titik |
| 11 | Membandingkan Dua Kelompok | 11 | 9, 14 | Gaji rata-rata yang menipu |
| 12 | Rangkuman | 12 | semua | – |

### Matematika 7 · Peluang

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Ruang Sampel dan Peluang | 1 | 1, 2, 3, 8 | Tabel 36 pasangan dadu |
| 2 | Frekuensi Relatif dan Harapan | 2 | 5, 12, 17 | Lempar 10, 100, lalu 10.000 kali |
| 3 | Kejadian Sebaliknya | baru | 4 | Lebih mudah menghitung yang bukan |
| 4 | Irisan dan Gabungan | 3 | 10 | Pindahkan siswa ke diagram Venn |
| 5 | "Atau": Menjumlahkan Peluang | 4, 5 | 6, 7, 9 | Kartu yang terhitung dua kali |
| 6 | "Dan": Mengalikan Peluang | 6 | 11, 13, 19, 20 | Dua lampu lalu lintas dalam satu persegi |
| 7 | Tanpa Dikembalikan | 7 | 14 | Kantong bola yang isinya berkurang |
| 8 | Paling Sedikit Satu | baru | 15, 16, 18 | Dadu yang tidak pernah keluar 6 |
| 9 | Tabel Dua Arah | 8 | – | Ganti pertanyaannya, ganti pembaginya |
| 10 | Memutuskan dengan Peluang | 9 | – | Hasil tes positif, seberapa yakin? |
| 11 | Rangkuman | 10 | semua | – |

### Matematika 1 · Eksponen dan Logaritma

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Pangkat dan Sifatnya | 1, 2 | 2, 8 | Video yang dibagikan ke tiga orang, lalu tiga lagi |
| 2 | Pangkat Nol dan Negatif | 3 | 1 | Turuni tangga pangkat sampai lewat nol |
| 3 | Pangkat Pecahan | 4 | 3 | Setengah langkah di antara 1 dan 4 |
| 4 | Menghitung dengan Akar | 5 | 6 | Akar yang sejenis bisa disatukan |
| 5 | Merasionalkan Penyebut | 6 | 11 | Pasangan sekawan |
| 6 | Grafik Fungsi Eksponen | 7 | 14 | Simulasi lama `fungsi-eksponen` |
| 7 | Tumbuh dan Meluruh | 8 | 9, 10, 17, 18, 19 | Koloni bakteri dan nilai motor bekas |
| 8 | Persamaan Eksponen | 9 | 4, 7 | Samakan basisnya |
| 9 | Apa Itu Logaritma | 10 | 5 | Dua pangkat berapa? |
| 10 | Sifat-Sifat Logaritma | 11, 13 | 12, 13 | Mistar hitung: menjumlahkan untuk mengalikan |
| 11 | Mengganti Basis | 12 | 15 | Satu tombol di kalkulator untuk semua basis |
| 12 | Mencari Waktunya | 14 | 16, 20 | pH, skala gempa, desibel, dan tabungan |
| 13 | Rangkuman | 15 | semua | Simulasi lama `logaritma` |

### Matematika 2 · Barisan dan Deret

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Menebak Suku Berikutnya | 1 | 5 | Pola batu di taman |
| 2 | Barisan Aritmetika | 2 | 1, 7 | Anak tangga yang naiknya tetap |
| 3 | Tiga Suku Berurutan | 3 | 16 | Suku tengah adalah rata-ratanya |
| 4 | Deret Aritmetika | 4 | 4, 9, 17, 18 | Dua tumpukan yang saling melengkapi |
| 5 | Barisan Geometri | 5, 6 | 2, 3, 8 | Kertas yang dilipat terus |
| 6 | Deret Geometri | 7 | 10 | Butir beras di papan catur |
| 7 | Menjumlahkan Tanpa Akhir | 8 | 6 | Persegi yang selalu disisakan setengah |
| 8 | Bola yang Memantul | 9 | 14, 15 | Naik turun yang makin pendek |
| 9 | Bunga dan Penyusutan | 10 | 11, 12, 13, 19, 20 | Simulasi lama `bunga` |
| 10 | Rangkuman | 11 | semua | Simulasi lama `barisan` |

### Matematika 3 · Perbandingan Trigonometri

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Depan, Samping, dan Miring | 1 | – | Pindah sudut, pindah nama sisinya |
| 2 | Sinus, Kosinus, dan Tangen | 2 | 1, 4, 12 | Simulasi lama `segitiga-trig` |
| 3 | Kosekan, Sekan, dan Kotangen | 3 | – | Dibalik pembilang dan penyebutnya |
| 4 | Sudut Istimewa | 4 | 2, 3, 6 | Belah persegi dan segitiga sama sisi |
| 5 | Mencari Sisi dan Sudut | 5 | 7, 8, 9, 14, 19, 20 | Tangga, layang-layang, dan bidang landai |
| 6 | Sudut Elevasi dan Depresi | 6 | 5, 10, 11 | Mendongak dan menunduk |
| 7 | Dua Sudut Pandang | baru | 15, 16, 17, 18 | Mengukur sungai tanpa menyeberang |
| 8 | Membuat Klinometer | 10 | – | Simulasi lama `elevasi` |
| 9 | Lingkaran Satuan | 7, 8 | – | Kincir yang tingginya sinus |
| 10 | Identitas | 9 | 13 | Pythagoras di lingkaran satuan |
| 11 | Rangkuman | 11 | semua | – |

### Matematika 4 · Sistem Persamaan dan Pertidaksamaan Linear

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Tiga Persamaan, Tiga Bidang | 1, 4 | – | Simulasi 3D tiga bidang yang bertemu |
| 2 | Eliminasi Bertingkat | 2 | 5, 8 | Simulasi lama `spltv` |
| 3 | Substitusi dan Campuran | 3 | 1 | Mulai dari persamaan yang paling pendek |
| 4 | Tiga Harga dari Tiga Struk | 5 | 7, 12, 15, 19, 20 | Struk belanja yang harganya hilang |
| 5 | Separuh Bidang | 6 | 2, 3, 4, 6 | Ketuk titiknya: memenuhi atau tidak? |
| 6 | Memenuhi Semuanya | 7 | 9, 14, 16 | Simulasi lama `daerah-penyelesaian` |
| 7 | Dari Gambar ke Pertidaksamaan | 8 | 10, 13 | Baca dua titik potongnya |
| 8 | Memilih yang Terbaik | 9 | 11, 17, 18 | Dapur roti yang bahannya terbatas |
| 9 | Rangkuman | 10 | semua | – |

## IPA

Setiap bab IPA punya satu cerita penemuan yang bersumber.

### IPA 5 · Kimia Hijau

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Mencegah, Bukan Membersihkan | 1 | 1, 2, 14 | Dua pabrik, satu produk. Cerita lahirnya kimia hijau |
| 2 | Membaca Persamaan Reaksi | baru | 3, 4, 6 | Molekul yang bisa dihitung atomnya |
| 3 | Menyetarakan Reaksi | baru | 7, 13, 15 | Gas kompor, dan empat reaksi yang disetarakan |
| 4 | Dua Belas Prinsip | 2, 3 | 5, 9, 10, 16 | Dua belas kasus dan ikonnya |
| 5 | Atom Ekonomi | 4 | 17, 18 | Adonan kue yang tersisa |
| 6 | Katalis | 5 | 8 | Bukit energi yang diturunkan |
| 7 | Pelarut yang Lebih Aman | 6 | – | Kopi tanpa kafein dari karbon dioksida |
| 8 | Yang Belum Hijau di Sekitarmu | 7 | 11 | Membakar sampah, dan nyala yang kekurangan udara |
| 9 | Bahan Bakar dari Tumbuhan | 8 | 12, 19, 20 | Campuran biodiesel yang bisa diatur |
| 10 | Rangkuman | 9 | semua | – |

### IPA 6 · Keanekaragaman Makhluk Hidup

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Tiga Tingkat Keanekaragaman | 1 | 1, 20 | Satu kebun yang ditanami satu jenis saja |
| 2 | Garis yang Memisahkan Hewan | 2 | 2 | Cerita Wallace dan peta fauna Indonesia |
| 3 | Kenapa Spesies Hilang | 3 | 8 | Hutan yang terpotong menjadi pulau-pulau |
| 4 | Menjaga di Tempatnya atau di Luar | 4 | 19 | Anggrek dari sepotong jaringan |
| 5 | Mengelompokkan Makhluk Hidup | 5 | 9, 10, 15 | Simulasi lama `lima-kingdom` |
| 6 | Bakteri dan Archaea | 6 | 3, 11, 12 | Pewarnaan Gram langkah demi langkah |
| 7 | Jamur | 7 | 4, 13 | Benang yang menguraikan daun |
| 8 | Hidup Bersama | 8 | 5, 6, 7, 17, 18 | Simulasi lama `mangsa-pemangsa` |
| 9 | Aliran Energi | 2 | 14, 16 | Simulasi lama `piramida-energi` |
| 10 | Rangkuman | 9 | semua | – |

### IPA 7 · Energi Terbarukan

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Kenapa Harus Beralih? | 1 | 1, 13 | Alat bak: keran masuk dan keran keluar |
| 2 | Energi Gerak dan Energi Ketinggian | 2 | 7, 8, 16 | Alat kelapa jatuh |
| 3 | Energi Tidak Pernah Hilang | 2 | 3 | Alat bola di lintasan |
| 4 | Kalor | 5 | 2, 9 | Alat ketel listrik |
| 5 | Daya dan Tagihan Listrik | 5, 6 | 4, 10, 14, 15 | Alat listrik satu rumah |
| 6 | Listrik dari Cahaya | 3 | 5 | Cerita sel surya, alat panel dan Matahari |
| 7 | Listrik dari Angin | 4 | 19 | Alat kincir angin |
| 8 | Listrik dari Air dan Laut | 5 | 6, 11 | Alat mikrohidro dan bendungan pasang surut |
| 9 | Listrik dari Perut Bumi | 6 | 12 | Alat sumur panas bumi |
| 10 | Gas dari Kandang | 7 | 17, 18 | Alat pencerna biogas |
| 11 | Menyimpan dan Merancang | 8, 9 | 20 | Alat panel dan baterai |
| 12 | Rangkuman | 10 | semua | – |

### IPA 8 · Perubahan Iklim

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Cuaca atau Iklim | 1 | 1, 2 | Satu hari dingin bukan bukti |
| 2 | Efek Rumah Kaca | 2 | 5, 8 | Cerita penemuannya, dan simulasi lama `efek-rumah-kaca` |
| 3 | Dari Mana Karbonnya | 3 | 10, 12, 13, 19, 20 | Ikuti satu liter bensin |
| 4 | Es yang Memantulkan | 5 | 7 | Lingkaran yang menguatkan dirinya sendiri |
| 5 | Laut yang Memanas dan Naik | 4 | 14, 16 | Karang yang memutih |
| 6 | El Niño dan La Niña | baru | 17, 18 | Simulasi lama `enso` |
| 7 | Panen, Air, dan Penyakit | 6 | 11 | Nyamuk yang pindah ke gunung |
| 8 | Lubang Ozon | 7 | 3, 4, 9 | Simulasi lama `ozon` |
| 9 | Mitigasi dan Adaptasi | 8 | 6, 15 | Susun rencana kotamu |
| 10 | Rangkuman | 9 | semua | – |

### IPA 1 · Sistem Pengukuran

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Kenapa Harus Mengukur | 1 | – | Cerita lahirnya meter |
| 2 | Besaran dan Satuan | 2 | 1, 14 | Pesawat antariksa yang hilang karena salah satuan |
| 3 | Dimensi | 2 | 12, 16 | Menemukan rumus yang pasti salah |
| 4 | Jangka Sorong dan Mikrometer | 3 | 3, 7, 19 | Simulasi `alat-ukur` |
| 5 | Mengukur Volume, Massa, dan Suhu | 4 | 4, 5 | Mata miring, hasil meleset |
| 6 | Angka Penting | 5 | 2, 9, 10, 11, 17, 18, 20 | Angka mana yang boleh dipercaya? |
| 7 | Ketidakpastian | 6 | 6, 8, 15 | Simulasi lama `ketidakpastian` |
| 8 | Kesalahan Sistematis dan Acak | 7 | 13 | Timbangan yang tidak mulai dari nol |
| 9 | Membaca Grafik Percobaan | 8 | – | Tarik garis terbaik |
| 10 | Rangkuman | 9 | semua | – |

### IPA 2 · Virus dan Peranannya

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Penyakit yang Lolos Saringan | 1 | 1 | Cerita penemuan virus dari daun tembakau |
| 2 | Bentuk dan Bagian Virus | 2, 3 | 2, 3 | Bongkar bakteriofag dalam 3D |
| 3 | Hidup atau Tidak? | 2 | 4, 5 | Kristal yang bisa berkembang biak |
| 4 | Dua Cara Memperbanyak Diri | 4, 5 | 7, 8 | Simulasi lama `replikasi` |
| 5 | Kunci dan Gemboknya | baru | 9, 10, 16 | Kenapa sabun ampuh |
| 6 | Penyakit pada Manusia | 6 | 6, 17, 18 | Baca data demam berdarah |
| 7 | Virus Lain, Merugikan dan Berguna | 7, 8 | 14 | Virus yang memangsa bakteri |
| 8 | Vaksin dan Antivirus | 9 | 11, 12, 13, 15, 19, 20 | Simulasi lama `uji-vaksin` |
| 9 | Rangkuman | 10 | semua | – |

### IPA 3 · Struktur Atom

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Dari Demokritos sampai Thomson | 1 | 1, 2 | Belokkan sinar katode |
| 2 | Inti yang Sangat Kecil | 2 | – | Cerita Rutherford dan simulasi lama `rutherford` |
| 3 | Proton, Neutron, Elektron | 3 | 3 | Simulasi lama `atom-bohr` |
| 4 | Ion dan Isotop | 4 | 4, 5, 7, 15, 16, 20 | Tambah satu, ganti nama atau ganti massa? |
| 5 | Warna Nyala dan Atom Bohr | 5 | 12 | Kembang api berwarna |
| 6 | Kulit Elektron | 6 | 8, 9, 17 | Isi kulitnya dari dalam |
| 7 | Awan Elektron | 7 | – | Simulasi 3D orbital |
| 8 | Cerita Tabel Periodik | 8 | – | Kotak kosong yang diramalkan |
| 9 | Membaca Tabel Periodik | 9 | 6, 14, 19 | Tabel yang bisa diketuk |
| 10 | Jari-Jari Atom dan Energi Ionisasi | 10, 11 | 10, 18 | Simulasi lama `keperiodikan` |
| 11 | Menarik Elektron | 12 | 11, 13 | Tarik tambang dua atom |
| 12 | Rangkuman | 13 | semua | – |

### IPA 4 · Hukum Dasar Kimia

| # | Pelajaran | Asal | Soal | Pembuka atau alat |
|---:|---|---|---|---|
| 1 | Tanda-Tanda Reaksi | 1 | 1 | Empat gelas, mana yang bereaksi? |
| 2 | Menyetarakan Reaksi | 2 | 2, 7, 19 | Simulasi lama `setarakan` |
| 3 | Massa yang Tidak Hilang | 3 | 3, 4, 8, 13, 17 | Cerita Lavoisier dan simulasi lama `kekekalan-massa` |
| 4 | Massa Atom, Molekul, dan Mol | 4 | 6, 14, 15 | Menghitung dengan menimbang |
| 5 | Perbandingan Tetap | 5 | 9, 10 | Simulasi lama `perbandingan` |
| 6 | Perbandingan Berganda | 6 | 11 | Dua gas dari dua unsur yang sama |
| 7 | Volume Gas | 7, 8 | 5, 12, 16 | Balon yang jumlah molekulnya sama |
| 8 | Hitungan di Pabrik dan Kantong Udara | 9 | 18, 20 | Dari ton batu kapur sampai seperseribu detik |
| 9 | Rangkuman | 10 | semua | – |
