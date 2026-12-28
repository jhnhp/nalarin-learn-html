---
judul: Box Plot dan Pencilan
soal: 11, 12, 18
ringkas: Lima angka sudah cukup untuk menggambar sebaran ratusan data, sekaligus menemukan yang tidak wajar.
pola: matematika
sampul: gambar/bunga-matahari.webp
skrip: data
---

## Teka-teki | Satu yang menjulang

![Sebaris bunga matahari yang hampir sama tinggi, dengan satu bunga jauh lebih tinggi](gambar/bunga-matahari.webp)

Hampir semua bunga ini setinggi pagar. Satu bunga jauh lebih tinggi daripada yang lain.

:::tanya
Seberapa jauh sebuah data harus berbeda sampai pantas disebut tidak wajar?
:::

## Cari polanya | Geser data yang terbesar

:::alat kotak Lama antre 12 pelanggan
Sebelas pelanggan tetap. Geser pelanggan yang paling lama. Angkanya contoh.
misi: belum | Cari waktu terlama yang belum menjadi pencilan
misi: sudah | Cari waktu tersingkat yang sudah menjadi pencilan
:::

## Kenapa begitu | Diukur dengan lebar kotaknya

Kotaknya memuat separuh data yang di tengah. Lebar kotak itu dipakai sebagai penggaris: data yang jaraknya lebih dari 1,5 kali lebar kotak dari tepinya dianggap terlalu jauh.

:::svg gambar/bagian-boxplot.svg
Setiap bagian memuat sekitar 25% data, walaupun panjangnya berbeda.
:::

## Rumus dan syaratnya | Dua batas

:::rumus Batas pencilan
$$\text{batas bawah} = Q_1 - 1,5 \times JAK$$
$$\text{batas atas} = Q_3 + 1,5 \times JAK$$

Data di luar kedua batas itu disebut **pencilan**.
:::

Pencilan digambar sebagai titik terpisah, dan garisnya berhenti di data terjauh yang masih wajar. Pencilan belum tentu salah catat. Cari dulu penyebabnya sebelum membuangnya.

## Contoh bertahap | Memeriksa satu data

:::bertahap
### Pelanggan yang antre 27 menit
Datanya 5, 7, 8, 8, 9, 10, 10, 11, 12, 13, 14, 27.
1. $Q_1 = 8$ dan $Q_3 = 12,5$, jadi $JAK = 4,5$.
2. Batas atasnya $12,5 + 1,5 \times 4,5 = 19,25$.
3. 27 lebih dari 19,25, jadi pencilan.
### Data yang terlalu kecil
Diketahui $Q_1 = 40$ dan $Q_3 = 52$. Apakah 20 pencilan?
1. $JAK =$ [[12]]
2. Batas bawahnya $40 - 1,5 \times 12 =$ [[22]].
3. 20 lebih kecil dari batas itu, jadi pencilan: [[ya]].
### Coba sendiri
Diketahui $Q_1 = 14$ dan $Q_3 = 20$. Berapa batas atas pencilannya?
jawab: 29
keliru: 26 | JAK-nya belum dikalikan 1,5.
keliru: 9 | 9 adalah $1,5 \times JAK$. Tambahkan ke $Q_3$.
bahas: $JAK = 6$, jadi batas atasnya $20 + 1,5 \times 6 = 29$.
:::

## Jebakan umum | Salah membaca kotaknya

:::jebakan
### Bagian yang panjang dikira isinya lebih banyak
salah: Kotak kanannya lebih lebar, jadi datanya lebih banyak
benar: Isinya sama, sekitar 25%, hanya lebih menyebar
### Garis di dalam kotak dikira rata-rata
salah: Garis di dalam kotak menunjukkan rata-rata
benar: Garis itu menunjukkan median
Rata-rata tidak terlihat di box plot biasa.
:::

## Cek | Uji pemahamanmu

:::cek
Sebuah box plot menunjukkan minimum 12, $Q_1$ 20, median 26, $Q_3$ 35, dan maksimum 48. Bagian data yang berada di antara 20 dan 48 adalah sekitar …

- [ ] 25%
- [ ] 50%
- [x] 75%
- [ ] 90%

Petunjuk: Dari $Q_1$ sampai maksimum ada tiga bagian.
Pembahasan: Setiap bagian memuat sekitar 25%, jadi tiga bagian memuat 75%.
:::

:::cek
Diketahui $Q_1 = 31$ dan $Q_3 = 39$. Data yang merupakan pencilan adalah …

- [ ] 20
- [ ] 45
- [ ] 50
- [x] 52

Petunjuk: Hitung kedua batasnya dulu.
Pembahasan: $JAK = 8$, jadi batasnya $31 - 12 = 19$ dan $39 + 12 = 51$. Hanya 52 yang berada di luar.
:::

:::cek
Median nilai dua kelas sama-sama 75. Kotak kelas A dari 70 sampai 80, kotak kelas B dari 60 sampai 90. Kesimpulan yang tepat adalah …

- [ ] nilai tertinggi ada di kelas A
- [x] nilai di kelas A lebih seragam
- [ ] kelas B siswanya lebih banyak
- [ ] rata-rata kelas B lebih tinggi

Petunjuk: Lebar kotak menunjukkan seberapa menyebar datanya.
Pembahasan: Separuh nilai kelas A hanya berselisih 10, sedangkan kelas B 30. Nilai tertinggi, banyak siswa, dan rata-ratanya tidak bisa diketahui dari kotaknya.
:::
