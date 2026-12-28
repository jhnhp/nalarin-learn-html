---
judul: Dua Pergeseran Sekaligus
soal: 7 | 7 | 7
ringkas: Satu cetakan gapura bisa dipasang di undakan mana pun. Dua bilangan cukup untuk memberi tahu letaknya.
pola: matematika
sampul: gambar/tiga-gapura.webp
skrip: transformasi
---

## Teka-teki | Satu cetakan, tiga gapura

![Tiga gapura batu yang sama bentuknya di bukit berundak, makin ke kanan makin tinggi](gambar/tiga-gapura.webp)

Ketiga gapura dibuat dari cetakan yang sama. Dari satu gapura ke gapura berikutnya, letaknya bergeser ke kanan dan ke atas.

:::tanya
Kalau gapura pertama mengikuti $y = f(x)$, apa rumus dua gapura lainnya?
:::

## Cari polanya | Pasang gapuranya

:::alat gapura Pindahkan ke tanda hijau
Gapura asalnya $f(x) = 4 - x^2$. Atur $h$ dan $k$.
misi: satu | Pasang gapura di tempat 1
misi: dua | Pasang gapura di tempat 2
misi: tiga | Pasang gapura di tempat 3, yang lebih rendah
:::

## Kenapa begitu | Keduanya tidak saling mengganggu

:::svg gambar/dua-jalan.svg
Lewat jalan mana pun, titiknya sampai di tempat yang sama.
:::

Pergeseran horizontal hanya mengubah $x$. Pergeseran vertikal hanya mengubah $y$. Karena itu, urutannya boleh ditukar.

## Rumus dan syaratnya | Ke mana dan setinggi apa

:::rumus Dua pergeseran
$$y = f(x - h) + k$$

Grafiknya pindah $h$ satuan ke kanan dan $k$ satuan ke atas. Titik $(p, q)$ pindah ke $(p + h, q + k)$.
:::

Asimtot juga ikut pindah. Untuk $y = \frac{1}{x + 5} - 2$, asimtot tegaknya $x = -5$ dan asimtot datarnya $y = -2$.

## Contoh bertahap | Baca pergeserannya

:::bertahap
### Lengkapkan kuadratnya
Grafik $y = x^2 + 8x + 13$ adalah $y = x^2$ yang digeser. Ke mana?
1. Lengkapkan kuadratnya: $x^2 + 8x = (x + 4)^2 - 16$.
2. Jadi $y = (x + 4)^2 - 16 + 13 = (x + 4)^2 - 3$.
3. Grafiknya digeser 4 satuan ke kiri dan 3 satuan ke bawah.
### Cari grafik asalnya
Sebuah grafik digeser 3 satuan ke kanan dan 1 satuan ke atas. Hasilnya $y = (x - 5)^2 + 6$. Apa rumus asalnya?
1. Kembalikan: geser 3 satuan ke [[kiri|ke kiri]] dan 1 satuan ke [[bawah|ke bawah]].
2. Ganti $x$ dengan $x + 3$: $(x + 3 - 5)^2 = (x - 2)^2$.
3. Kurangi 1, jadi rumus asalnya $y = (x - 2)^2 +$ [[5]].
### Ikuti satu titik
Titik $(-2, 9)$ terletak pada grafik $y = f(x)$. Pada grafik $y = f(x - 7) - 4$, titik itu pindah ke $(m, n)$. Berapa $m + n$?
jawab: 10
keliru: -4 | Tanda kurang di dalam kurung menggeser ke kanan.
keliru: 18 | Bilangan $-4$ di luar kurung menurunkan titiknya.
bahas: $m = -2 + 7 = 5$ dan $n = 9 - 4 = 5$, jadi $m + n = 10$.
:::

:::info Catatan buku
Di halaman 142 nomor 1, "$y - x^2$" seharusnya $y = x^2$. Di halaman 143 nomor 2b, "$y = 2^x = 3$" tampaknya $y = 2^x - 3$. Di nomor 3 halaman yang sama, grafik asalnya terbuka ke bawah, jadi rumusnya $y = -x^2$.
:::

## Jebakan umum | Bilangan yang tertukar

:::jebakan
### h dan k tertukar
salah: $(x - 1)^2 + 6$ digeser 6 ke kanan dan 1 ke atas
benar: $(x - 1)^2 + 6$ digeser 1 ke kanan dan 6 ke atas
Bilangan yang menempel pada $x$ mengatur kanan dan kiri.
### Dibaca sebelum kuadratnya dilengkapkan
salah: $x^2 - 10x + 28$ digeser 10 ke kanan dan 28 ke atas
benar: $x^2 - 10x + 28 = (x - 5)^2 + 3$ digeser 5 ke kanan dan 3 ke atas
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = \sqrt{x}$ digeser 6 satuan ke kiri dan 1 satuan ke atas. Rumusnya menjadi …

- [ ] $y = \sqrt{x - 6} + 1$
- [ ] $y = \sqrt{x + 1} + 6$
- [x] $y = \sqrt{x + 6} + 1$
- [ ] $y = \sqrt{x + 6} - 1$

Petunjuk: Ke kiri mengubah isi akar, ke atas menambah di luar.
Pembahasan: $h = -6$ dan $k = 1$, jadi $y = \sqrt{x - (-6)} + 1 = \sqrt{x + 6} + 1$.
:::

:::cek
Asimtot datar grafik $y = 3^{x - 2} + 5$ adalah …

- [x] $y = 5$
- [ ] $y = 2$
- [ ] $y = 3$
- [ ] $y = 0$

Petunjuk: Asimtot $y = 3^x$ adalah $y = 0$. Pergeseran mana yang memindahkannya?
Pembahasan: Pergeseran ke kanan tidak mengubah garis mendatar. Naik 5 memindahkannya dari $y = 0$ ke $y = 5$.
:::

:::cek
Grafik $y = x^2$ digeser sampai menjadi $y = x^2 - 4x + 9$. Puncaknya pindah ke …

- [ ] $(4, 9)$
- [ ] $(-2, 5)$
- [ ] $(2, 9)$
- [x] $(2, 5)$

Petunjuk: Lengkapkan kuadratnya dulu.
Pembahasan: $x^2 - 4x + 9 = (x - 2)^2 + 5$, jadi grafiknya digeser 2 ke kanan dan 5 ke atas.
:::
