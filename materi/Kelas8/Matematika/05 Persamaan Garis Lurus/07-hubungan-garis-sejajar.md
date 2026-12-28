---
judul: Garis Sejajar
soal: 10, 15
ringkas: Dua rel kereta tidak pernah bertemu, sejauh apa pun memanjang. Angka apa yang harus sama supaya dua garis begitu?
pola: matematika
sampul: gambar/buka-rel.webp
skrip: garis
---
## Teka-teki | Rel yang tidak pernah bertemu

![Rel kereta lurus yang tampak menyempit di kejauhan](gambar/buka-rel.webp)

Di kejauhan kedua rel tampak bertemu. Itu hanya karena jauh.

:::svg gambar/jarak-rel.svg
latar: gambar/rel.webp
Jarak kedua batang rel selalu sama.
:::

:::tebak sama
Dua garis berbeda ditulis $y = mx + c$. Supaya tidak pernah bertemu, apa yang harus sama?
- * $m$ saja
- $c$ saja
- $m$ dan $c$
terbukti: Kalau miringnya sama, jaraknya tidak pernah berubah.
meleset: Kalau $c$ yang sama, keduanya bertemu di sumbu $y$. Kalau keduanya sama, garisnya hanya satu. Coba di alat.
:::

## Cari polanya | Atur garis jingga

:::alat sejajar Tiga kemungkinan dua garis
Garis biru tetap $y = 0,5x + 1$.
misi: sejajar | Buat garis jingga sejajar dengan garis biru
misi: impit | Buat keduanya berimpit
misi: sumbu | Buat keduanya bertemu tepat di sumbu $y$
:::

## Kenapa begitu | Naiknya sama cepat

Kalau kemiringannya sama, setiap $x$ naik 1 kedua garis naik sama banyak. Selisih tingginya tetap, jadi keduanya tidak pernah bertemu. Kalau berbeda, selisihnya terus berubah dan suatu saat menjadi 0.

:::svg gambar/sejajar-potong.svg
Miringnya menentukan bertemu atau tidak.
:::

## Rumus dan syaratnya | $m$ sama, $c$ berbeda

:::rumus Syarat dua garis sejajar
$$m_1 = m_2$$

- $c_1 \ne c_2$: sejajar.
- $c_1 = c_2$: berimpit, sebenarnya satu garis.

Dua garis tegak juga sejajar, walaupun tidak punya kemiringan.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Garis sejajar melalui sebuah titik
Tentukan garis yang melalui $(2, 5)$ dan sejajar dengan $4x + y = 9$.
1. Ubah bentuknya: $y = -4x + 9$, jadi $m = -4$.
2. Garis baru punya kemiringan sama: $y = -4x + c$.
3. Masukkan $(2, 5)$: $5 = -8 + c$, jadi $c = 13$.
4. Garisnya $y = -4x + 13$.
### Sejajar atau tidak?
Periksa $2x - 4y = 7$ dan $y = \frac12 x + 3$.
1. $-4y = -2x + 7$, jadi kemiringannya [[0,5]].
2. Kemiringan garis kedua [[0,5]].
3. $c$ garis pertama $-1,75$ dan garis kedua [[3]]. Berbeda, jadi keduanya sejajar.
### Giliranmu
Garis $kx - 3y = 6$ sejajar dengan $y = 4x + 1$. Berapa nilai $k$?
jawab: 12
keliru: 4 | Kemiringan garis pertama $\frac{k}{3}$, bukan $k$.
keliru: -12 | $-3y = -kx + 6$, lalu dibagi $-3$. Kemiringannya positif.
keliru: 1,33 | Dari $\frac{k}{3} = 4$, kalikan kedua ruas dengan 3.
bahas: $y = \frac{k}{3}x - 2$. Supaya sejajar, $\frac{k}{3} = 4$, jadi $k = 12$.
:::

## Jebakan umum | Bentuknya belum sama

:::jebakan
### Membandingkan angka di depan $x$ terlalu cepat
salah: $2x + y = 1$ dan $2x - y = 1$ sejajar karena sama-sama $2x$
benar: $2x + y = 1$ dan $2x - y = 1$ berpotongan
Kemiringannya $-2$ dan $2$.
### Lupa memeriksa $c$
salah: $y = 3x + 1$ dan $2y = 6x + 2$ sejajar
benar: $y = 3x + 1$ dan $2y = 6x + 2$ berimpit
Garis kedua dibagi 2 menjadi $y = 3x + 1$ juga.
:::

## Cek | Uji pemahamanmu

:::cek
Garis yang sejajar dengan $3x + 2y = 8$ adalah …

- [ ] $2x + 3y = 8$
- [ ] $3x - 2y = 1$
- [ ] $y = \frac32 x + 5$
- [x] $6x + 4y = 5$

Petunjuk: Kemiringan $3x + 2y = 8$ adalah $-\frac32$.
Pembahasan: $6x + 4y = 5$ menjadi $y = -\frac32 x + \frac54$. Kemiringannya sama dan $c$-nya berbeda dengan 4.
:::

:::cek
Garis melalui $(-3, 2)$ dan sejajar dengan $y = -2x + 5$ adalah …

- [x] $y = -2x - 4$
- [ ] $y = -2x + 8$
- [ ] $y = 2x + 8$
- [ ] $y = -2x + 2$

Petunjuk: Masukkan $(-3, 2)$ ke $y = -2x + c$.
Pembahasan: $2 = -2 \times (-3) + c = 6 + c$, jadi $c = -4$.
:::

:::cek
Garis $y = (k - 1)x + 2$ sejajar dengan $y = 3x - 7$. Nilai $k$ adalah …

- [ ] $3$
- [x] $4$
- [ ] $2$
- [ ] $-7$

Petunjuk: Samakan kemiringan kedua garis.
Pembahasan: $k - 1 = 3$, jadi $k = 4$.
:::
