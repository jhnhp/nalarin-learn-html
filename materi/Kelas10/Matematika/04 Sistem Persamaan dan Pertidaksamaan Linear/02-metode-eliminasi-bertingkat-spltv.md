---
judul: Eliminasi Bertingkat
soal: 5, 8
ringkas: Tiga huruf terlalu banyak untuk sekali jalan. Hilangkan satu dulu, sampai yang tersisa hanya satu.
pola: matematika
sampul: gambar/tiga-timbangan.webp
skrip: sistem-linear
---

## Teka-teki | Tiga buah, tiga timbangan

![Tiga timbangan: semangka dan labu 10 kg, semangka dan kelapa 8 kg, labu dan kelapa 6 kg](gambar/tiga-timbangan.webp)

Setiap timbangan memuat dua buah. Buah yang jenisnya sama beratnya juga sama.

:::tebak ketiganya
Berapa berat satu semangka, satu labu, dan satu kelapa kalau ditimbang bersama?
- 24 kg
- * 12 kg
- 16 kg
terbukti: Jumlah ketiga timbangan memuat setiap buah dua kali, jadi dibagi dua.
meleset: 12 kg. Jumlah ketiganya $10 + 8 + 6 = 24$ kg, tetapi setiap buah terhitung dua kali.
:::

## Cari polanya | Pilih pengalinya

Menjumlahkan persamaan bisa menghilangkan huruf. Kalau belum hilang, kalikan dulu.

:::alat eliminasi Hilangkan satu huruf
Hilangkan z dari dua pasangan persamaan. Hasilnya dua persamaan baru tanpa z.
misi: empat | Buat persamaan (4) dari (1) dan (2)
misi: lima | Buat persamaan (5) dari (1) dan (3)
misi: akhir | Sisakan satu huruf dari (4) dan (5)
:::

## Kenapa begitu | Yang sama boleh ditambahkan

Kedua ruas sebuah persamaan bernilai sama. Menambahkannya ke persamaan lain tidak mengubah penyelesaiannya. Pengali dipilih supaya koefisien satu huruf menjadi berlawanan, misalnya $2z$ dan $-2z$.

:::sejarah Dikerjakan dengan tabel sejak 2.000 tahun lalu
Buku Tiongkok kuno *Sembilan Bab Seni Matematika* punya satu bab khusus untuk sistem persamaan. Isinya 18 soal, ada yang sampai enam persamaan dengan enam bilangan. Koefisiennya disusun dalam kolom, lalu kolom dikurangkan dari kolom lain. Cara yang sama sekarang disebut eliminasi Gauss. Sumber: [MacTutor, Universitas St Andrews](https://mathshistory.st-andrews.ac.uk/HistTopics/Nine_chapters/).
:::

## Rumus dan syaratnya | Tiga huruf, dua huruf, satu huruf

:::alur Eliminasi bertingkat
Beri nomor ketiga persamaannya
Pilih huruf yang koefisiennya paling mudah
**Hilangkan huruf itu dua kali**, dari dua pasangan berbeda
Selesaikan dua persamaan yang tersisa
Masukkan kembali, lalu periksa ke semua persamaan
:::

Huruf yang dihilangkan di kedua pasangan harus **sama**, dan ketiga persamaan harus terpakai.

## Contoh bertahap | Dari yang bisa dijumlahkan langsung

:::bertahap
### Berpasangan
Diketahui $a + b = 14$, $b + c = 17$, dan $a + c = 15$. Tentukan $a + b + c$, lalu $c$.
1. Jumlahkan ketiganya: $2a + 2b + 2c = 46$.
2. Bagi dua: $a + b + c = 23$.
3. Kurangi dengan $a + b = 14$: $c = 23 - 14 = 9$.
### Hilangkan y
Selesaikan $x + y + z = 2$ (1), $x - y + 2z = 7$ (2), dan $2x + y - z = 3$ (3).
1. Jumlahkan (1) dan (2): $2x + 3z =$ [[9]].
2. Jumlahkan (2) dan (3): $3x + z =$ [[10]].
3. Tiga kali persamaan kedua itu dikurangi yang pertama: $7x = 21$, jadi $x =$ [[3]].
4. $z = 10 - 3 \times 3 =$ [[1]].
5. Dari (1), $y = 2 - 3 - 1 =$ [[-2]].
### Satu langkah saja
Diketahui $x + y + z = 9$, $x - y + z = 1$, dan $2x + y - z = 5$. Berapa nilai $y$?
jawab: 4
keliru: 8 | Itu nilai $2y$. Masih harus dibagi 2.
keliru: 5 | Kurangkan persamaan kedua dari yang pertama. Huruf apa yang tersisa?
bahas: Persamaan pertama dikurangi yang kedua: $2y = 8$, jadi $y = 4$. Penyelesaian lengkapnya $(2, 4, 3)$.
:::

## Jebakan umum | Hurufnya muncul lagi

:::jebakan
### Menghilangkan huruf yang berbeda
salah: Dari (1) dan (2) hilangkan $z$, dari (1) dan (3) hilangkan $y$
benar: Hilangkan $z$ dari kedua pasangan
Kalau hurufnya berbeda, hasilnya masih memuat tiga huruf.
### Ruas kanan lupa dikalikan
salah: $2 \times (x + 2y - z = 5)$ menjadi $2x + 4y - 2z = 5$
benar: Hasilnya $2x + 4y - 2z = 10$
### Mengurangkan bilangan negatif
salah: $3z$ dikurangi $-2z$ menjadi $z$
benar: $3z - (-2z) = 5z$
:::

## Cek | Uji pemahamanmu

:::cek
Huruf $z$ dihilangkan dari $2x + y - z = 3$ dan $x - 3y + 2z = 1$. Hasilnya …

- [ ] $3x - 2y = 4$
- [ ] $5x - y = 4$
- [ ] $5x + 5y = 7$
- [x] $5x - y = 7$

Petunjuk: Kalikan persamaan pertama dengan 2, termasuk ruas kanannya.
Pembahasan: $4x + 2y - 2z = 6$ ditambah $x - 3y + 2z = 1$ menjadi $5x - y = 7$. Pilihan kedua lupa mengalikan ruas kanan.
:::

:::cek
Diketahui $x + y = 11$, $y + z = 8$, dan $x + z = 9$. Nilai $z$ adalah …

- [ ] 5
- [x] 3
- [ ] 6
- [ ] 14

Petunjuk: Cari jumlah ketiganya dulu.
Pembahasan: $x + y + z = 28 : 2 = 14$, jadi $z = 14 - 11 = 3$.
:::

:::cek
Penyelesaian sistem $x + y - z = 0$, $x - y + z = 4$, dan $2x + y + z = 10$ adalah …

- [x] $(2, 2, 4)$
- [ ] $(2, 4, 2)$
- [ ] $(4, 2, 2)$
- [ ] $(1, 3, 4)$

Petunjuk: Jumlahkan dua persamaan pertama.
Pembahasan: $2x = 4$, jadi $x = 2$. Yang tersisa $y - z = -2$ dan $y + z = 6$, sehingga $y = 2$ dan $z = 4$.
:::
