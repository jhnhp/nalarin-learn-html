---
judul: Grafik yang Dicerminkan
soal: 6 | 13, 16 | 11
ringkas: Grafik fungsi invers adalah bayangan cermin grafik asalnya. Cerminnya garis miring y = x.
pola: matematika
sampul: gambar/danau.webp
skrip: komposisi
---

## Teka-teki | Gunung di dalam danau

![Gunung bersalju dan deretan pohon di tepi danau, bayangannya terbalik di permukaan air](gambar/danau.webp)

Danau mencerminkan gunung ke bawah. Grafik fungsi juga punya bayangan, tetapi cerminnya miring.

:::tebak letak-bayangan
Titik $(1, 5)$ ada di grafik $f$. Titik mana yang pasti ada di grafik $f^{-1}$?
- $(-1, 5)$
- $(1, -5)$
- * $(5, 1)$
terbukti: $f$ membawa 1 ke 5, jadi $f^{-1}$ membawa 5 kembali ke 1.
meleset: $f$ membawa 1 ke 5. Fungsi inversnya membawa 5 kembali ke 1, jadi titiknya $(5, 1)$.
:::

## Cari polanya | Gambar bayangannya

:::alat cermin Titik dan bayangannya
Titik biru ada di grafik $f$. Geser titiknya, dan bayangannya menggambar grafik $f^{-1}$.
misi: tetap | Dengan $f(x) = 2x - 4$, cari titik yang tidak berpindah
misi: akar | Dengan $f(x) = x^2$, buat bayangan di $(4, 2)$
misi: log | Dengan $f(x) = 2^x$, cari bayangan yang menunjukkan ${}^2\!\log 8 = 3$
:::

Invers fungsi kuadrat adalah fungsi akar. Invers fungsi eksponen adalah fungsi logaritma.

## Kenapa begitu | Kedua angkanya ditukar

Titik $(a, b)$ di grafik $f$ menjadi $(b, a)$ di grafik $f^{-1}$. Jarak keduanya ke garis $y = x$ sama, seperti benda dan bayangannya.

:::svg gambar/baca-invers.svg
Tanpa mencerminkan pun, $f^{-1}(3)$ bisa dibaca dari grafik $f$: mulai dari $y = 3$, lalu turun ke $x = 5$.
:::

Bayangan itu belum tentu fungsi. Grafik $f$ sendiri bisa memberi tahu.

:::alat mendatar Uji garis mendatar
Naikkan garis jingganya, lalu potong bagian kiri grafiknya.
misi: dua | Buat garis yang memotong grafik di dua titik
misi: puncak | Tanpa memotong grafiknya, buat garis yang bertemu grafik di satu titik
misi: potong | Cari domain terluas yang lolos uji untuk setiap garis mendatar
:::

## Rumus dan syaratnya | Cermin miring

:::rumus Grafik fungsi invers
Grafik $f^{-1}$ adalah bayangan grafik $f$ terhadap garis

$$y = x$$

Syaratnya, setiap garis mendatar memotong grafik $f$ paling banyak sekali. Ini disebut **uji garis mendatar**.
:::

:::info Catatan buku
Halaman 118 menulis bahwa invers suatu fungsi pasti fungsi juga. Halaman 114 menunjukkan contoh yang bukan, yaitu invers $y = \frac{1}{2}x^2 - 8$. Yang selalu ada hanya **relasi inversnya**.
:::

## Contoh bertahap | Dari rumus dan dari titik

:::bertahap
### Parabola yang dipotong
Diketahui $f(x) = x^2 + 2x - 8$ dengan domain $x \geq -1$. Tentukan $f^{-1}(x)$.
1. Lengkapkan kuadratnya: $y = (x + 1)^2 - 9$, jadi $y + 9 = (x + 1)^2$.
2. Karena $x \geq -1$, $x + 1$ tidak negatif. Jadi $x + 1 = \sqrt{y + 9}$.
3. Tukar namanya: $f^{-1}(x) = -1 + \sqrt{x + 9}$ dengan $x \geq -9$.
### Membaca dari titik
Grafik $f$ melewati $(2, 7)$, $(3, 3)$, dan $(5, 11)$.
1. $f^{-1}(7) =$ [[2]].
2. $f^{-1}(11) =$ [[5]].
3. Titik $(3, 3)$ ada di garis cermin, jadi $f^{-1}(3) =$ [[3]].
### Domain terluas
Fungsi $f(x) = (x - 6)^2 + 2$ diberi domain $x \geq p$. Berapa $p$ terkecil supaya $f$ bisa dibalik?
jawab: 6
keliru: 2 | Itu tinggi puncaknya. Yang dipotong adalah nilai $x$.
keliru: -6 | Cari $x$ yang membuat isi kurungnya nol.
bahas: Puncaknya di $x = 6$. Kalau $p$ lebih kecil dari 6, masih ada garis mendatar yang memotong dua kali.
:::

## Jebakan umum | Cermin dan tanda akar

:::jebakan
### Cerminnya tertukar
salah: Grafik $f^{-1}$ adalah bayangan grafik $f$ terhadap sumbu $x$
benar: Bayangannya terhadap garis $y = x$
Sumbu $x$ mengubah $(1, 5)$ menjadi $(1, -5)$, bukan $(5, 1)$.
### Kedua tanda akar dipakai
salah: Invers $f(x) = x^2$ adalah $\pm\sqrt{x}$
benar: Dengan domain $x \geq 0$, inversnya $\sqrt{x}$ saja
Domain $f$ tidak memuat bilangan negatif, jadi range $f^{-1}$ juga tidak.
:::

## Cek | Uji pemahamanmu

:::svg gambar/grafik-g.svg
Grafik $g$ melewati empat titik yang ditandai.
:::

:::cek
Dari grafik di atas, nilai $g^{-1}(1)$ adalah …

- [x] 4
- [ ] 3
- [ ] 1
- [ ] 0

Petunjuk: Mulai dari $y = 1$, bukan dari $x = 1$.
Pembahasan: Grafiknya setinggi 1 di $x = 4$, jadi $g(4) = 1$ dan $g^{-1}(1) = 4$.
:::

:::cek
Grafik $f$ melewati $(-2, 6)$. Grafik $f^{-1}$ pasti melewati …

- [ ] $(2, 6)$
- [ ] $(-2, -6)$
- [ ] $(-6, 2)$
- [x] $(6, -2)$

Petunjuk: Tukar kedua angkanya, tandanya tetap.
Pembahasan: $f(-2) = 6$, jadi $f^{-1}(6) = -2$.
:::

:::cek
Fungsi mana yang punya invers tanpa domainnya dibatasi?

- [ ] $f(x) = x^2 + 5$
- [x] $f(x) = x^3$
- [ ] $f(x) = (x - 2)^2$
- [ ] $f(x) = 4$

Petunjuk: Bayangkan grafiknya, lalu lakukan uji garis mendatar.
Pembahasan: Grafik $x^3$ selalu naik, jadi setiap garis mendatar memotongnya sekali. Parabola dipotong dua kali, dan grafik $f(x) = 4$ berimpit dengan satu garis mendatar.
:::
