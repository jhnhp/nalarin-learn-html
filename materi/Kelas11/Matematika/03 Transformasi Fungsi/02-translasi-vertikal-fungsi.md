---
judul: Menggeser ke Atas dan ke Bawah
soal: 2, 6 | 2 | 3
ringkas: Untaian lampu yang dipasang lebih tinggi tetap melengkung sama. Di rumusnya, yang berubah hanya satu bilangan di ujung.
pola: matematika
sampul: gambar/dua-untaian.webp
skrip: transformasi
---

## Teka-teki | Dua untaian yang sama

![Dua untaian lampu dengan lengkungan yang sama di halaman saat senja; yang satu dipasang lebih tinggi](gambar/dua-untaian.webp)

Kedua untaian lampu ini sama panjang dan sama lengkungnya. Bedanya hanya tinggi pemasangannya.

:::tanya
Kalau untaian bawah mengikuti $y = f(x)$, apa rumus untaian atas?
:::

## Cari polanya | Naikkan untaiannya

:::alat naik Pindahkan ke atas dan ke bawah
Perhatikan titik jingga dan bilangan di ujung rumusnya.
misi: tiga | Buat titik terendah untaian setinggi 3
misi: satu | Buat kedua ujung untaian setinggi 1
misi: asimtot | Pada grafik $2^x$, buat asimtotnya menjadi $y = -2$
:::

## Kenapa begitu | Setiap nilai berubah sama banyak

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|:--:|:--:|:--:|:--:|:--:|:--:|
| $x^2$ | $4$ | $1$ | $0$ | $1$ | $4$ |
| $x^2 - 2$ | $2$ | $-1$ | $-2$ | $-1$ | $2$ |

Untuk $x$ yang sama, setiap nilainya berkurang 2. Jadi setiap titik turun 2 satuan, dan bentuknya tidak berubah.

:::svg gambar/naik-turun.svg
Semua garis jingganya sama panjang.
:::

## Rumus dan syaratnya | Bilangan di luar

:::rumus Pergeseran vertikal
$$y = f(x) + k$$

Kalau $k$ positif, grafiknya naik $k$ satuan. Kalau $k$ negatif, grafiknya turun. Titik $(p, q)$ pindah ke $(p, q + k)$.
:::

Pergeseran disebut juga **translasi**. Daerah asalnya tetap, sedangkan daerah hasil dan asimtot datarnya ikut naik atau turun.

## Contoh bertahap | Tulis rumus barunya

:::bertahap
### Digeser ke atas
Grafik $y = 4^x$ digeser 2 satuan ke atas. Tentukan rumus dan asimtotnya.
1. Naik 2 berarti $k = 2$, dan ditulis di luar pangkat.
2. Rumusnya $y = 4^x + 2$.
3. Asimtotnya ikut naik, dari $y = 0$ ke $y = 2$.
### Digeser ke bawah
Grafik $y = \frac1x$ digeser 4 satuan ke bawah.
1. Turun 4 berarti $k =$ [[-4]].
2. Rumusnya $y = \frac1x - 4$, dan asimtot datarnya $y =$ [[-4]].
3. Titik $(1, 1)$ turun ke tinggi [[-3]].
### Ikuti satu titik
Titik $(3, -7)$ terletak pada grafik $y = f(x)$. Pada grafik $y = f(x) + 9$, titik itu pindah ke $(3, n)$. Berapa nilai $n$?
jawab: 2
keliru: 16 | Tinggi awalnya $-7$, bukan 7.
keliru: -16 | Tandanya tambah, jadi titiknya naik.
bahas: $n = -7 + 9 = 2$.
:::

## Jebakan umum | Di luar atau di dalam

:::jebakan
### Ditambahkan di dalam kurung
salah: $x^2$ digeser 3 ke atas menjadi $(x + 3)^2$
benar: $x^2$ digeser 3 ke atas menjadi $x^2 + 3$
Yang bertambah adalah nilai $y$, jadi bilangannya ditulis di luar.
### Bilangannya ada di ruas kiri
salah: Grafik $y - 2 = x^2$ didapat dengan menurunkan $x^2$ sejauh 2
benar: Grafik $y - 2 = x^2$ didapat dengan menaikkan $x^2$ sejauh 2
Sendirikan $y$ dulu: $y = x^2 + 2$.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik $y = \sqrt{x}$ digeser 3 satuan ke bawah. Titik pangkalnya sekarang di …

- [ ] $(-3, 0)$
- [ ] $(3, 0)$
- [ ] $(0, 3)$
- [x] $(0, -3)$

Petunjuk: Pangkal $\sqrt{x}$ ada di $(0, 0)$, dan yang berubah hanya tingginya.
Pembahasan: Rumusnya menjadi $y = \sqrt{x} - 3$. Di $x = 0$ nilainya $-3$.
:::

:::cek
Grafik $y = x^2 - 1$ digeser 6 satuan ke atas. Rumusnya menjadi …

- [x] $y = x^2 + 5$
- [ ] $y = x^2 - 7$
- [ ] $y = (x + 6)^2 - 1$
- [ ] $y = x^2 + 6$

Petunjuk: Tambahkan 6 ke seluruh rumusnya.
Pembahasan: $x^2 - 1 + 6 = x^2 + 5$. Puncaknya naik dari $-1$ ke 5.
:::

:::cek
Daerah hasil $y = |x| + 4$ adalah …

- [ ] $y \ge 0$
- [x] $y \ge 4$
- [ ] $y \ge -4$
- [ ] $x \ge 4$

Petunjuk: Nilai terkecil $|x|$ adalah 0.
Pembahasan: Nilai terkecilnya $0 + 4 = 4$, dan semua nilai di atasnya juga muncul.
:::
