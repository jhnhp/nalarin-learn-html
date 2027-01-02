---
judul: Garis dari Dua Titik
soal: 8, 9
ringkas: Dua struk cucian menyimpan rahasia yang sama. Dari keduanya kamu bisa tahu harga per kilogram dan biaya antarnya.
pola: matematika
sampul: gambar/buka-binatu.webp
skrip: garis
---
## Teka-teki | Bongkar tarif cucian

![Tiga mesin cuci dan dua keranjang berisi pakaian terlipat](gambar/buka-binatu.webp)

:::svg gambar/dua-struk.svg
latar: gambar/cucian.webp
Contoh dua struk dari tempat cuci yang sama.
:::

:::tanya
Tarifnya harga per kilogram ditambah biaya antar yang tetap. Berapa masing-masing?
:::

## Cari polanya | Lewatkan satu garis ke kedua struk

:::alat struk Cari tarifnya
Setiap struk menjadi satu titik. Atur harga dan biaya antarnya.
misi: satu | Buat garis yang hanya melewati satu struk
misi: dua | Buat garis yang melewati kedua struk
:::

Melewati satu titik bisa dengan banyak cara. Melewati keduanya hanya ada satu cara.

## Kenapa begitu | Selisih struk menghapus biaya antar

Kedua struk sama-sama memuat biaya antar. Saat dikurangkan, biaya itu hilang. Sisanya, 2 kg seharga 10 ribu, atau 5 ribu per kilogram. Itulah kemiringannya.

## Rumus dan syaratnya | Cari $m$, lalu $c$

:::rumus Garis melalui dua titik
1. Hitung kemiringannya: $m = \dfrac{y_2 - y_1}{x_2 - x_1}$.
2. Pakai salah satu titik: $y - y_1 = m(x - x_1)$.

Keduanya bisa ditulis sekaligus:

$$\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$$
:::

Rumus gabungan ini tidak bisa dipakai kalau garisnya mendatar atau tegak, karena ada pembagian dengan 0. Garis mendatar cukup ditulis $y = y_1$, dan garis tegak $x = x_1$.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Dua langkah
Tentukan persamaan garis melalui $(2, 1)$ dan $(5, 10)$.
1. $m = \frac{10 - 1}{5 - 2} = 3$.
2. Pakai $(2, 1)$: $y - 1 = 3(x - 2)$.
3. $y - 1 = 3x - 6$, jadi $y = 3x - 5$.
4. Periksa titik lainnya: $3 \times 5 - 5 = 10$.
### Dari titik potong sumbu
Garis memotong sumbu $x$ di $(6, 0)$ dan sumbu $y$ di $(0, 2)$. Lengkapi.
1. $m = \frac{2 - 0}{0 - 6} = -\frac13$, dan $c =$ [[2]]
2. Persamaannya $y = -\frac13 x + 2$. Kalikan semua dengan 3: $3y = -x +$ [[6]]
3. Jadi $x + 3y =$ [[6]]
### Giliranmu
Garis melalui $(-1, 7)$ dan $(3, -5)$. Berapa nilai $y$ di garis itu saat $x = 10$?
jawab: -26
keliru: 34 | Garisnya turun, jadi kemiringannya $-3$.
keliru: -30 | Jangan lupa menambahkan $c$.
keliru: -34 | Periksa $c$: $7 = -3 \times (-1) + c$.
bahas: $m = \frac{-5 - 7}{3 - (-1)} = -3$. Dari $(-1, 7)$, $7 = 3 + c$ sehingga $c = 4$. Untuk $x = 10$, $y = -30 + 4 = -26$.
:::

:::info Catatan buku
Dua baris di Tabel 5.4, halaman 241, tidak cocok dengan titiknya. Garis melalui $(2, -4)$ dan $(-1, 1)$ bukan $y = -3x - 2$, tetapi $3y = -5x - 2$. Garis melalui $(-2, 2)$ dan $(1, 0)$ bukan $y = -2x - 2$, tetapi $3y = -2x + 2$.
:::

## Jebakan umum | Hanya satu titik yang diperiksa

:::jebakan
### Tidak memeriksa titik kedua
salah: $y = 4x - 7$ melalui $(2, 1)$ dan $(5, 10)$
benar: $y = 3x - 5$ melalui $(2, 1)$ dan $(5, 10)$
$y = 4x - 7$ cocok untuk $(2, 1)$, tetapi untuk $x = 5$ hasilnya 13.
### Selisih $y$ dianggap kemiringan
salah: Dari 3 kg ke 5 kg naik 10 ribu, jadi 10 ribu per kg
benar: Dari 3 kg ke 5 kg naik 10 ribu, jadi 5 ribu per kg
Kenaikan 10 ribu itu untuk 2 kg.
:::

## Cek | Uji pemahamanmu

:::cek
Persamaan garis melalui $(-2, 1)$ dan $(4, 4)$ adalah …

- [x] $y = \frac12 x + 2$
- [ ] $y = 2x + 5$
- [ ] $y = \frac12 x - 2$
- [ ] $y = -\frac12 x$

Petunjuk: Kemiringannya $\frac{4 - 1}{4 - (-2)}$.
Pembahasan: $m = \frac36 = \frac12$. Dari $(4, 4)$, $4 = 2 + c$ sehingga $c = 2$. Untuk $(-2, 1)$, $-1 + 2 = 1$ juga cocok.
:::

:::cek
Garis yang memotong sumbu $x$ di 3 dan sumbu $y$ di $-6$ adalah …

- [ ] $y = -2x - 6$
- [ ] $y = 3x - 6$
- [x] $y = 2x - 6$
- [ ] $y = \frac12 x - 6$

Petunjuk: Titiknya $(3, 0)$ dan $(0, -6)$.
Pembahasan: $m = \frac{-6 - 0}{0 - 3} = 2$ dan $c = -6$. Periksa: $2 \times 3 - 6 = 0$.
:::

:::cek
Tukang listrik menagih 90 ribu rupiah untuk 2 jam dan 180 ribu rupiah untuk 5 jam. Kalau tagihannya mengikuti garis lurus, persamaannya (ribu rupiah) …

- [ ] $y = 30x + 90$
- [x] $y = 30x + 30$
- [ ] $y = 45x$
- [ ] $y = 36x$

Petunjuk: Cari dulu kenaikan tagihan setiap jam.
Pembahasan: Kemiringannya $\frac{180 - 90}{5 - 2} = 30$. Dari $90 = 30 \times 2 + c$, $c = 30$. Persamaan $y = 45x$ hanya cocok untuk 2 jam.
:::
