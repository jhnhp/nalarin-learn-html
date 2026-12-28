---
judul: Tabel Silang dan Matriks
soal: 3, 6, 8 | 3 | 2, 3, 17
ringkas: Catatan dua belas pembeli bisa diringkas menjadi enam angka saja, tanpa kehilangan hubungannya.
pola: matematika
sampul: gambar/botol-kantin.webp
skrip: bivariat
---

## Teka-teki | Siapa yang masih membeli air?

![Meja kantin dengan botol minum, gelas air, gelas teh, dan gelas jus](gambar/botol-kantin.webp)

Penjaga kantin mencatat dua hal dari setiap pembeli: membawa botol minum atau tidak, dan minuman apa yang dibeli.

:::tanya
Apakah pembeli yang membawa botol lebih jarang membeli air?
:::

## Cari polanya | Masukkan satu per satu

:::alat silang Antrean di kantin
Baca kartunya, lalu ketuk sel yang cocok. Datanya contoh.
misi: urut | Masukkan kedua belas pembeli
misi: seperempat | Ketuk sel yang berisi seperempat dari semua pembeli
:::

## Kenapa begitu | Satu sel, dua syarat

Sekarang terlihat: hanya 1 dari 7 pembawa botol yang membeli air, sedangkan dari yang tidak membawa botol 3 dari 5.

Setiap sel menghitung orang yang memenuhi **dua kategori sekaligus**, kategori barisnya dan kategori kolomnya. Namanya **tabel silang**, tabulasi silang, atau tabel kontingensi.

:::svg gambar/tabel-ke-matriks.svg
Lima puluh anggota klub musik (contoh). Tanpa judul dan jumlahnya, tabel menjadi **matriks**. Elemen baris 3 kolom 2 adalah 10.
:::

## Rumus dan syaratnya | Ordo, penjumlahan, dan persen

:::rumus Ordo matriks
$$\text{ordo} = \text{baris} \times \text{kolom}$$
Banyak baris selalu disebut lebih dulu, lalu banyak kolom.
:::

Dua matriks boleh dijumlahkan kalau **ordonya sama**. Yang dijumlahkan elemen yang letaknya sama.

:::rumus Frekuensi relatif
$$\frac{\text{isi sel}}{\text{jumlah semua}} \times 100\%$$
Pembaginya semua orang di tabel.
:::

:::info Catatan buku
Halaman 22 buku menyebut matriks membentuk bangun persegi. Yang benar **persegi panjang**. Matriks disebut persegi hanya kalau banyak baris dan kolomnya sama.
:::

## Contoh bertahap | Membaca dan menjumlahkan

:::bertahap
### Klub musik
Berapa persen dari semua anggota klub musik di atas yang mahir bermain drum?
1. Drum ada di baris 2 dan mahir di kolom 2. Isi selnya 9.
2. Jumlah semua anggota 50.
3. Frekuensi relatifnya $\frac{9}{50} \times 100\% = 18\%$.
### Dua toko sandal
Baris menunjukkan ukuran (kecil, besar) dan kolom menunjukkan warna (hitam, cokelat). Toko pertama $\begin{bmatrix} 9 & 14 \\ 11 & 6 \end{bmatrix}$ dan toko kedua $\begin{bmatrix} 5 & 8 \\ 7 & 13 \end{bmatrix}$. Berapa sandal besar cokelat yang terjual di kedua toko?
1. Sandal besar ada di baris 2, dan cokelat ada di kolom [[2]].
2. Di toko pertama isinya 6. Di toko kedua isinya [[13]].
3. Elemen seletaknya dijumlahkan: [[19]] pasang.
### Pemula di piano
Berapa persen dari semua anggota klub musik yang masih pemula di piano?
jawab: 16
satuan: %
keliru: 32 | Itu 8 dari 25 pemula. Pembaginya harus semua anggota.
keliru: 8 | 8 adalah banyak orangnya. Bagi dengan 50, lalu ubah ke persen.
bahas: Selnya baris 3 kolom 1, isinya 8. Jadi $\frac{8}{50} \times 100\% = 16\%$.
:::

## Jebakan umum | Letak yang tertukar

:::jebakan
### Baris dan kolom tertukar
salah: Tabel klub musik berordo $2 \times 3$
benar: Ordonya $3 \times 2$, karena ada 3 baris dan 2 kolom
### Jumlah ikut ditulis
salah: Baris dan kolom "Jumlah" ikut masuk ke matriks
benar: Matriks hanya memuat isi selnya
Kalau jumlahnya ikut, setiap orang terhitung lebih dari sekali.
:::

## Cek | Uji pemahamanmu

:::cek
Pada matriks $\begin{bmatrix} 7 & 4 & 9 \\ 2 & 8 & 5 \end{bmatrix}$, elemen baris 1 kolom 3 adalah …

- [ ] 2
- [ ] 5
- [ ] 8
- [x] 9

Petunjuk: Cari barisnya dulu, dari atas. Lalu cari kolomnya, dari kiri.
Pembahasan: Baris 1 berisi 7, 4, dan 9. Kolom ketiganya 9.
:::

:::cek
Matriks P punya 3 baris dan 4 kolom. Matriks Q punya 4 baris dan 3 kolom. Keduanya …

- [ ] bisa dijumlahkan, karena sama-sama berisi 12 elemen
- [x] tidak bisa dijumlahkan, karena ordonya berbeda
- [ ] bisa dijumlahkan, hasilnya 7 baris dan 7 kolom
- [ ] tidak bisa dijumlahkan, karena bukan matriks persegi

Petunjuk: Setiap elemen harus punya pasangan di letak yang sama.
Pembahasan: Elemen baris 1 kolom 4 di P tidak punya pasangan di Q. Banyak elemen yang sama belum cukup.
:::

:::cek
Dari 80 pengunjung museum, 30 adalah anak-anak. Lukisan dilihat oleh 48 pengunjung, 12 di antaranya anak-anak. Frekuensi relatif sel "anak dan lukisan" adalah …

- [x] 15%
- [ ] 25%
- [ ] 40%
- [ ] 12%

Petunjuk: Pembaginya semua pengunjung.
Pembahasan: $\frac{12}{80} \times 100\% = 15\%$. Kalau dibagi 48 atau 30, hasilnya menjawab pertanyaan lain.
:::
