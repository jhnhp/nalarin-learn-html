---
judul: Mean sebagai Titik Seimbang
soal: 1, 6, 7, 9, 15
ringkas: Rata-rata bukan sekadar hasil bagi. Di papan jungkat-jungkit, rata-rata adalah tempat papannya seimbang.
pola: matematika
sampul: gambar/gelas-sirup.webp
skrip: data
---
## Teka-teki | Kalau dibagi rata, dapat berapa?

![Lima gelas berisi sirup dengan tinggi yang berbeda](gambar/gelas-sirup.webp)

Tinggi sirup di lima gelas ini 2, 6, 3, 5, dan 4 garis. Sirupnya dituang dari gelas ke gelas sampai semuanya sama tinggi.

:::tebak sama-tinggi
Berapa garis tinggi sirup di setiap gelas?
- 3 garis
- * 4 garis
- 5 garis
terbukti: Seluruhnya 20 garis untuk 5 gelas. Menuang tidak mengubah jumlahnya.
meleset: Jumlahnya tetap 20 garis. Dibagi ke 5 gelas, setiap gelas berisi 4 garis.
:::

## Cari polanya | Seimbangkan papannya

:::alat jungkat Papan jungkat-jungkit
Setiap beban sama berat dan duduk di angka datanya. Geser tumpuannya sampai papan mendatar.
misi: awal | Seimbangkan beban di 2, 3, 5, dan 10
misi: tambah | Tambahkan beban sampai paling sedikit ada lima, lalu seimbangkan lagi
:::

## Kenapa begitu | Selisihnya saling menghapus

Papan tadi seimbang di 5. Beban di kiri berjarak 3 dan 2. Beban di kanan berjarak 5. Jumlah jarak kiri dan kanannya sama.

| Beban | 2 | 3 | 5 | 10 |
|---|---|---|---|---|
| Selisih dari 5 | $-3$ | $-2$ | $0$ | $+5$ |

Karena itu satu beban yang jauh bisa mengimbangi beberapa beban yang dekat.

## Rumus dan syaratnya | Jumlah dibagi banyaknya

:::rumus Mean atau rata-rata
$$\bar{x} = \frac{\text{jumlah semua data}}{\text{banyak data}}$$

Kalau ada data yang berulang, kalikan setiap nilai $x$ dengan frekuensinya, $f$:

$$\bar{x} = \frac{f_1 x_1 + f_2 x_2 + \dots + f_n x_n}{f_1 + f_2 + \dots + f_n}$$
:::

Mean hanya bisa dihitung untuk data berupa angka.

:::info Catatan buku
Di halaman 274, suku terakhir penyebut rumus ini tercetak $f_1$. Seharusnya frekuensi yang terakhir, sama seperti di pembilangnya.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Data biasa
Tentukan mean dari 12, 17, 9, dan 14.
1. Jumlahkan: $12 + 17 + 9 + 14 = 52$.
2. Ada 4 data, jadi $52 : 4 = 13$.
3. Periksa: 13 ada di antara 9 dan 17. Masuk akal.
### Data dalam tabel
Tiga siswa membaca 1 buku, lima siswa membaca 2 buku, empat siswa membaca 3 buku, dan dua siswa membaca 5 buku. Berapa rata-ratanya?
1. Jumlah buku: $3 \times 1 + 5 \times 2 + 4 \times 3 + 2 \times 5 =$ [[35]]
2. Banyak siswa: $3 + 5 + 4 + 2 =$ [[14]]
3. Rata-ratanya $35 : 14 =$ [[2,5]] buku.
### Giliranmu
Rata-rata empat ulanganmu 78. Berapa nilai ulangan kelima supaya rata-ratanya menjadi 80?
jawab: 88
keliru: 82 | Ulangan kelima harus menaikkan keempat nilai sebelumnya juga, bukan hanya dirinya sendiri.
keliru: 80 | Kalau nilainya 80, rata-ratanya naik sedikit tetapi belum sampai 80.
bahas: Jumlah yang dibutuhkan $5 \times 80 = 400$. Jumlah sekarang $4 \times 78 = 312$. Jadi nilainya $400 - 312 = 88$.
:::

## Jebakan umum | Dibagi dengan apa?

:::jebakan
### Lupa frekuensinya
salah: Nilai 6 ada 1 siswa dan nilai 9 ada 5 siswa, jadi mean-nya $(6 + 9) : 2$
benar: $(1 \times 6 + 5 \times 9) : 6 = 8,5$
Setiap siswa dihitung, bukan setiap baris tabel.
### Data bernilai 0 dilewatkan
salah: Mean dari 0, 4, dan 8 adalah $(4 + 8) : 2$
benar: $(0 + 4 + 8) : 3 = 4$
Nol tetap satu data.
:::

## Cek | Uji pemahamanmu

:::cek
Rata-rata berat 6 semangka adalah 4 kg. Rata-rata berat 4 semangka lain adalah 5,5 kg. Rata-rata berat kesepuluh semangka itu …

- [ ] 4,75 kg
- [ ] 5 kg
- [ ] 4,4 kg
- [x] 4,6 kg

Petunjuk: Cari dulu berat seluruhnya dari setiap kelompok.
Pembahasan: Berat seluruhnya $6 \times 4 + 4 \times 5,5 = 46$ kg, jadi $46 : 10 = 4,6$ kg. Hasil 4,75 muncul kalau kedua kelompok dianggap sama banyak.
:::

:::cek
Mean dari 1, 4, 4, 7, dan 9 adalah 5. Bilangan mana yang bisa ditambahkan tanpa mengubah mean-nya?

- [ ] 0
- [x] 5
- [ ] 4
- [ ] 25

Petunjuk: Di papan jungkat-jungkit, di mana beban baru tidak membuat papan miring?
Pembahasan: Beban tepat di atas tumpuan tidak memiringkan papan. Periksa: $(25 + 5) : 6 = 5$.
:::

:::cek
Dua siswa mendapat nilai 7, lima siswa mendapat 8, dan tiga siswa mendapat 10. Mean nilainya …

- [x] 8,4
- [ ] 8,3
- [ ] 8
- [ ] 28

Petunjuk: Kalikan setiap nilai dengan banyak siswanya. Ada berapa siswa?
Pembahasan: $(2 \times 7 + 5 \times 8 + 3 \times 10) : 10 = 84 : 10 = 8,4$. Hasil 8,3 muncul kalau banyak siswanya diabaikan.
:::
