---
judul: Dari Gambar ke Pertidaksamaan
soal: 10, 13
ringkas: Sekarang dibalik. Daerahnya sudah tergambar, dan kamu yang mencari kalimat matematikanya.
pola: matematika
sampul: gambar/kebun.webp
skrip: sistem-linear
---

## Teka-teki | Kebun di pojok halaman

![Kebun bunga berbentuk segitiga di pojok halaman, dibatasi dua pagar putih dan satu papan kayu](gambar/kebun.webp)

Dua sisi kebun ini menempel pada pagar. Sisi ketiganya papan miring yang lurus.

:::tebak titik
Paling sedikit berapa titik di papan itu yang perlu diketahui untuk menulis persamaan garisnya?
- Satu
- * Dua
- Tiga
terbukti: Lewat dua titik hanya ada satu garis lurus.
meleset: Dua. Lewat satu titik ada banyak garis, tetapi lewat dua titik hanya ada satu.
:::

## Cari polanya | Tempelkan garisnya

:::alat kebun Cari pertidaksamaan kebunnya
Kedua pagarnya adalah sumbu koordinat. Cari tepi yang miring.
misi: mawar | Cocokkan kebun mawar
misi: melati | Cocokkan kebun melati
misi: lavender | Cocokkan kebun lavender
:::

Tepi kebun mawar melalui $(8, 0)$ dan $(0, 6)$, jadi garisnya $6x + 8y = 48$.

## Kenapa begitu | Koefisiennya bertukar tempat

Di $(8, 0)$ hanya suku $x$ yang tersisa, dan di $(0, 6)$ hanya suku $y$. Supaya hasilnya sama, kalikan silang: $6 \times 8$ dan $8 \times 6$.

## Rumus dan syaratnya | Garis dulu, tanda kemudian

:::rumus Garis yang melalui (a, 0) dan (0, b)
$$bx + ay = ab$$
:::

Rumus ini dipakai kalau kedua titiknya ada di sumbu dan bukan titik asal. Untuk dua titik lain, cari kemiringannya, lalu pakai $y = mx + c$.

:::alur Menentukan tandanya
Ambil satu titik di dalam arsiran, misalnya (0, 0)
Masukkan ke ruas kiri, lalu bandingkan dengan ruas kanan
**Pilih tanda yang membuatnya benar**
- Garis utuh: $\leq$ atau $\geq$
- Garis putus-putus: $<$ atau $>$
:::

## Contoh bertahap | Dua titik, satu uji

:::bertahap
### Kedua titik di sumbu
Daerah di bawah garis yang melalui $(5, 0)$ dan $(0, 3)$, termasuk garisnya.
1. Garisnya $3x + 5y = 15$.
2. Titik $(0, 0)$ ada di daerah itu, dan ruas kirinya 0.
3. $0 \leq 15$ benar, jadi pertidaksamaannya $3x + 5y \leq 15$.
### Garis yang naik
Garis utuh melalui $(0, 1)$ dan $(3, 4)$. Yang diarsir sisi yang memuat $(0, 0)$.
1. Kemiringannya $\frac{4 - 1}{3 - 0} =$ [[1]], jadi garisnya $y = x + 1$.
2. Pindahkan $y$: $x - y =$ [[-1]].
3. Uji $(0, 0)$: ruas kirinya 0, lebih [[besar]] daripada $-1$.
4. Jadi pertidaksamaannya $x - y \geq -1$.
### Ruas kanannya
Garis yang melalui $(4, 0)$ dan $(0, 7)$ ditulis $7x + 4y = c$. Berapa nilai $c$?
jawab: 28
keliru: 11 | Dikalikan, bukan dijumlahkan. Masukkan $(4, 0)$ ke ruas kirinya.
keliru: 7 | Masukkan $(4, 0)$: $7 \times 4 + 4 \times 0$.
bahas: $7 \times 4 + 4 \times 0 = 28$, dan $7 \times 0 + 4 \times 7 = 28$.
:::

## Jebakan umum | Angkanya tertukar

:::jebakan
### Menulis titik potong langsung sebagai koefisien
salah: Melalui $(8, 0)$ dan $(0, 6)$, jadi $8x + 6y = 48$
benar: $6x + 8y = 48$
Uji dengan $(8, 0)$: $8 \times 8 = 64$, bukan 48.
### Menyederhanakan setengah-setengah
salah: Hanya ruas kirinya yang dibagi 2
benar: $6x + 8y \leq 48$ menjadi $3x + 4y \leq 24$
:::

## Cek | Uji pemahamanmu

:::cek
Pertidaksamaan daerah di bawah garis yang melalui $(9, 0)$ dan $(0, 3)$, termasuk garisnya, adalah …

- [ ] $3x + y \leq 9$
- [x] $x + 3y \leq 9$
- [ ] $x + 3y \geq 9$
- [ ] $3x + 9y \leq 9$

Petunjuk: Tulis $3x + 9y = 27$, lalu sederhanakan.
Pembahasan: Dibagi 3 menjadi $x + 3y = 9$. Titik $(0, 0)$ memenuhi $0 \leq 9$. Pilihan terakhir tidak membagi ruas kanannya dengan benar.
:::

:::cek
Garis batasnya $2x + y = 6$ dan putus-putus. Daerah yang diarsir tidak memuat $(0, 0)$. Pertidaksamaannya …

- [ ] $2x + y \geq 6$
- [ ] $2x + y < 6$
- [x] $2x + y > 6$
- [ ] $2x + y \leq 6$

Petunjuk: Di $(0, 0)$ pertidaksamaannya harus salah.
Pembahasan: $0 > 6$ salah, jadi $(0, 0)$ memang di luar. Garis putus-putus berarti tandanya tanpa sama dengan.
:::

:::cek
Daerah yang memuat $(0, 0)$ dibatasi garis utuh $x + y = 5$ dan $2x - y = -2$. Sistemnya …

- [ ] $x + y \leq 5$ dan $2x - y \leq -2$
- [ ] $x + y \geq 5$ dan $2x - y \geq -2$
- [ ] $x + y \geq 5$ dan $2x - y \leq -2$
- [x] $x + y \leq 5$ dan $2x - y \geq -2$

Petunjuk: Uji $(0, 0)$ ke masing-masing garis.
Pembahasan: $0 \leq 5$ benar dan $0 \geq -2$ benar. Bilangan 0 lebih besar daripada $-2$, jadi tanda yang kedua $\geq$.
:::
