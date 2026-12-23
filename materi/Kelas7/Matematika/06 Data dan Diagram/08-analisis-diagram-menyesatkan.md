---
judul: Diagram yang Menipu
soal: 13
ringkas: Angkanya benar, gambarnya tetap bisa menipu. Yang diubah hanya awal sumbunya.
pola: matematika
sampul: gambar/dua-botol.webp
skrip: data
---

## Teka-teki | Naik dua kali lipat?

![Botol jus kecil dan botol jus besar yang dua kali lebih tinggi dan dua kali lebih lebar](gambar/dua-botol.webp)

Sebuah poster memakai gambar ini untuk menunjukkan penjualan jus yang naik dua kali lipat (contoh).

:::tebak dua-botol
Apakah gambarnya jujur?
- ya, karena botolnya dua kali lebih tinggi
- * tidak, botol besarnya tampak jauh lebih dari dua kali
- tidak, karena warnanya sama
terbukti: Botol kanan juga dua kali lebih lebar, jadi luas gambarnya empat kali.
meleset: Botol kanan dua kali lebih tinggi **dan** dua kali lebih lebar, jadi luas gambarnya empat kali.
:::

## Cari polanya | Geser awal sumbunya

:::alat sumbu Penjualan dua toko
Toko A menjual 62 roti dan Toko B 68 roti (data contoh). Angka itu tidak pernah berubah.
misi: dua | Buat batang B tampak dua kali batang A
misi: empat | Buat batang B tampak empat kali batang A
misi: jujur | Kembalikan supaya diagramnya jujur
:::

## Kenapa begitu | Mata membandingkan panjang

Diagram batang mengandalkan panjang batangnya. Kalau sumbunya dimulai dari 56, yang tergambar hanya sisanya: 6 untuk A dan 12 untuk B. Batang B tampak dua kali lebih tinggi, padahal penjualannya hanya lebih banyak sekitar 10%.

## Rumus dan syaratnya | Lima hal yang diperiksa

1. **Awal sumbu.** Batang harus mulai dari 0.
2. **Jarak skala.** 0, 10, 20, 50 dengan jarak yang sama itu keliru.
3. **Ukuran gambar.** Gambar yang membesar ke dua arah melebih-lebihkan.
4. **Jumlah persen.** Diagram lingkaran harus berjumlah 100%.
5. **Judul dan sumber.** Tanpa keduanya, datanya tidak bisa diperiksa.

:::rumus Kenaikan yang sebenarnya
$$\text{kenaikan} = \frac{\text{baru} - \text{lama}}{\text{lama}} \times 100\%$$
:::

Diagram garis boleh tidak dimulai dari 0, asalkan awal sumbunya ditulis jelas.

## Contoh bertahap | Tampak dan sebenarnya

:::bertahap
### Pengunjung kolam
Pengunjung naik dari 400 menjadi 440. Sumbu diagram batangnya mulai dari 380. Berapa kali batangnya tampak lebih tinggi?
1. Tinggi batang pertama $400 - 380 = 20$.
2. Tinggi batang kedua $440 - 380 = 60$.
3. Tampaknya $60 : 20 = 3$ kali.
4. Kenaikan sebenarnya $40 : 400 = 0{,}1$, atau 10%.
### Harga beras
Harga naik dari 12.500 menjadi 13.000 rupiah per kilogram. Sumbunya mulai dari 12.000.
1. Tinggi batang pertama mewakili [[500]] rupiah.
2. Tinggi batang kedua mewakili [[1000|1.000]] rupiah.
3. Batangnya tampak [[2]] kali lebih tinggi.
4. Kenaikan sebenarnya $500 : 12.500 = 0{,}04$, atau [[4]]%.
### Gambar yang membesar
Gambar pohon dibuat 3 kali lebih tinggi dan 3 kali lebih lebar. Berapa kali luas gambarnya?
jawab: 9
satuan: kali
keliru: 3 | Lebarnya juga menjadi 3 kali.
keliru: 6 | Kedua perbesaran dikalikan, bukan dijumlahkan.
bahas: Luasnya $3 \times 3 = 9$ kali.
:::

## Jebakan umum | Terlalu percaya, terlalu curiga

:::jebakan
### Melihat batang tanpa membaca sumbu
salah: Batang B dua kali lebih tinggi, jadi dua kali lebih banyak
benar: Baca angkanya, lalu hitung perbandingannya
Tinggi batang baru bisa dipercaya kalau sumbunya mulai dari 0.
### Menganggap angkanya palsu
salah: Diagramnya menipu, jadi datanya pasti bohong
benar: Datanya bisa benar, penyajiannya yang keliru
Gambar ulang datanya dengan sumbu dari 0, lalu nilai sendiri.
:::

## Cek | Uji pemahamanmu

:::cek
Diagram batang menunjukkan suara calon P 520 dan calon Q 560, dengan sumbu mulai dari 500. Batang Q tampak setinggi … batang P.

- [ ] 1,08 kali
- [ ] 1,5 kali
- [ ] 2 kali
- [x] 3 kali

Petunjuk: Kurangi setiap nilai dengan 500.
Pembahasan: Tinggi batangnya 20 dan 60, jadi tampak 3 kali. Sebenarnya hanya sekitar 1,08 kali.
:::

:::cek
Skala sebuah diagram bertuliskan 0, 5, 10, 50, 100 dengan jarak yang sama. Akibatnya …

- [ ] data kecil tidak tergambar
- [x] tinggi batang tidak bisa dibandingkan
- [ ] semua batang sama tinggi
- [ ] diagramnya harus diubah menjadi lingkaran

Petunjuk: Berapa nilai satu jarak di bagian bawah dan di bagian atas?
Pembahasan: Jarak yang sama kadang mewakili 5 dan kadang 50. Tinggi batang tidak lagi sebanding dengan nilainya.
:::

:::cek
Uang jajan naik dari 8.000 menjadi 10.000 rupiah. Kenaikannya adalah …

- [ ] 2%
- [ ] 20%
- [x] 25%
- [ ] 80%

Petunjuk: Bandingkan kenaikannya dengan nilai awal.
Pembahasan: Kenaikannya $2.000 : 8.000 = 0{,}25$, atau 25%. 20% muncul kalau dibagi dengan nilai baru.
:::
