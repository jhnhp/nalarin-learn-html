---
judul: Membandingkan Dua Kelompok
soal: 9, 14
ringkas: Gaji rata-ratanya tinggi, tetapi hampir semua pekerja digaji di bawahnya. Pilih ukuran yang jujur.
pola: matematika
sampul: gambar/tumpukan-koin.webp
skrip: data
---

## Teka-teki | Iklan yang tidak bohong, tetapi menipu

![Delapan tumpukan koin pendek dan satu tumpukan yang sangat tinggi](gambar/tumpukan-koin.webp)

Sebuah iklan lowongan menulis "gaji rata-rata Rp8 juta". Hitungannya benar. Tetapi dari sembilan orang di sana, hanya satu yang gajinya di atas Rp8 juta.

:::tebak jujur
Angka mana yang paling menggambarkan gaji pekerjanya?
- Rata-rata
- * Median
- Gaji tertinggi
terbukti: Median tidak ikut tertarik oleh satu gaji yang sangat besar.
meleset: Median. Rata-ratanya tertarik oleh satu gaji yang sangat besar.
:::

## Cari polanya | Naikkan gaji direkturnya

:::alat gaji Sembilan orang di satu kantor
Delapan orang digaji Rp4 juta sampai Rp7 juta. Titik jingga adalah direkturnya. Angkanya contoh.
misi: enam | Buat rata-ratanya tepat Rp6 juta
misi: dua | Buat rata-ratanya dua kali median
:::

## Kenapa begitu | Ekor yang menarik rata-rata

Kalau ada sebagian kecil data yang sangat besar, sebarannya punya ekor di kanan. Rata-rata tertarik ke arah ekor itu, sedangkan median tetap di tengah urutan.

:::svg gambar/bentuk-sebaran.svg
Garis hijau median, garis merah putus-putus rata-rata.
:::

## Rumus dan syaratnya | Pilih menurut datanya

| Keadaan datanya | Ukuran pusat | Ukuran sebaran |
|---|---|---|
| Hampir simetris | Rata-rata | Simpangan baku |
| Ada pencilan atau menceng | Median | Jangkauan antarkuartil |
| Berupa kategori | Modus | – |

Saat membandingkan dua kelompok, sebutkan **pusatnya** dan **sebarannya**. Rata-rata saja tidak cukup.

## Contoh bertahap | Pusat dan sebaran

:::bertahap
### Dua mesin pengisi botol
Rata-rata isi kedua mesin 600 mL. Simpangan baku mesin A 2 mL dan mesin B 9 mL. Mana yang lebih baik?
1. Pusatnya sama, jadi bandingkan sebarannya.
2. Isi botol dari mesin A jarang jauh dari 600 mL.
3. Mesin A lebih baik, karena hasilnya lebih seragam.
### Dua kelas dari box plot
Kelas A: $Q_1$ 70, median 75, $Q_3$ 80. Kelas B: $Q_1$ 62, median 78, $Q_3$ 85.
1. Median yang lebih tinggi milik kelas [[B]].
2. Jangkauan antarkuartil A adalah [[10]] dan B adalah [[23]].
3. Kelas yang nilainya lebih seragam adalah [[A]].
### Selisih rata-rata dan median
Gaji lima orang 3, 3, 4, 4, dan 16 juta rupiah. Berapa juta selisih rata-rata dan mediannya?
jawab: 2
keliru: 6 | 6 adalah rata-ratanya. Kurangi dengan median.
keliru: 4 | 4 adalah mediannya.
bahas: Rata-ratanya $\frac{30}{5} = 6$ dan mediannya 4, jadi selisihnya 2 juta rupiah.
:::

## Jebakan umum | Gambar yang melebih-lebihkan

:::jebakan
### Sumbu yang tidak mulai dari nol
salah: Batang Juni tiga kali lebih tinggi, jadi penjualannya tiga kali lipat
benar: Penjualannya 950 menjadi 1.050, naik sekitar 11%
Kalau sumbunya mulai dari 900, selisih kecil tampak besar.
### Hanya melihat rata-rata
salah: Rata-rata kedua kelas sama, jadi kemampuannya sama
benar: Periksa juga sebarannya
:::

## Cek | Uji pemahamanmu

:::cek
Sebagian besar harga rumah di suatu kota hampir sama, tetapi ada beberapa yang sangat mahal. Pernyataan yang benar adalah …

- [ ] rata-ratanya lebih kecil daripada mediannya
- [x] rata-ratanya lebih besar daripada mediannya
- [ ] rata-rata dan mediannya pasti sama
- [ ] ekornya memanjang ke kiri

Petunjuk: Rata-rata tertarik ke arah nilai yang sangat besar.
Pembahasan: Rumah yang sangat mahal membentuk ekor di kanan dan menarik rata-rata ke atas median.
:::

:::cek
Bus A rata-rata tiba dalam 10 menit dengan simpangan baku 1 menit. Bus B rata-rata 9 menit dengan simpangan baku 6 menit. Untuk berangkat ujian, sebaiknya pilih …

- [ ] bus B, karena rata-ratanya lebih cepat
- [ ] bus B, karena simpangan bakunya lebih besar
- [x] bus A, karena waktunya lebih bisa diandalkan
- [ ] yang mana saja, karena rata-ratanya mirip

Petunjuk: Bayangkan hari terburuk dari setiap bus.
Pembahasan: Bus B bisa jauh lebih lambat dari 9 menit. Bus A hampir selalu tiba di sekitar 10 menit.
:::

:::cek
Toko ingin tahu merek sepatu yang paling banyak dibeli. Ukuran yang dipakai adalah …

- [ ] rata-rata
- [ ] median
- [ ] simpangan baku
- [x] modus

Petunjuk: Merek bukan angka, jadi tidak bisa dijumlahkan atau diurutkan.
Pembahasan: Untuk data kategori, yang bisa dicari adalah yang paling sering muncul, yaitu modus.
:::
