---
judul: Cermin Tegak
soal: 4, 8 | 6, 11 | 4, 14
ringkas: Di cermin, layar kanan perahu menjadi layar kiri. Di rumusnya, yang berganti tanda bukan hasilnya, melainkan x-nya.
pola: matematika
sampul: gambar/cermin.webp
skrip: transformasi
---

## Teka-teki | Layar yang pindah sisi

![Perahu mainan di samping cermin tegak; layar merahnya di kanan tiang, sedangkan di cermin layar merahnya di kiri tiang](gambar/cermin.webp)

Layar merah perahu ini ada di kanan tiang. Di bayangannya, layar itu ada di kiri tiang. Tingginya tidak berubah.

:::tanya
Kalau tingginya tetap, bagian mana dari rumus $y = f(x)$ yang harus diubah?
:::

## Cari polanya | Geser cerminnya

:::alat cermin-tegak Cermin tegak
Setiap titik pindah mendatar, sama jauh dari cermin.
misi: turun | Cerminkan $2^x$ terhadap sumbu $y$. Grafiknya naik atau turun?
misi: pangkal | Buat bayangan $\sqrt{x}$ berpangkal di $x = 4$
misi: genap | Cari grafik yang tidak berubah saat dicerminkan terhadap sumbu $y$
:::

## Kenapa begitu | Kiri mengambil nilai kanan

Tinggi bayangan di $x = -4$ harus sama dengan tinggi grafik asalnya di $x = 4$. Jadi yang dimasukkan ke $f$ adalah lawan dari $x$, yaitu $-x$.

:::svg gambar/tiga-akar.svg
Tanda minus di luar akar membalik ke bawah. Tanda minus di dalam akar membalik ke kiri.
:::

## Rumus dan syaratnya | Sumbu y dan garis lain

:::rumus Pencerminan terhadap garis tegak
Terhadap sumbu $y$:

$$y = f(-x)$$

Terhadap garis $x = c$:

$$y = f(2c - x)$$

Titik $(p, q)$ pindah ke $(2c - p, q)$.
:::

Untuk eksponen, $5^{-x} = \left(\frac15\right)^x$. Jadi grafik $\left(\frac15\right)^x$ adalah bayangan $5^x$ terhadap sumbu $y$.

Kalau $f(-x) = f(x)$, grafiknya sama dengan bayangannya sendiri. Fungsi seperti ini, misalnya $x^2$ dan $|x|$, disebut **fungsi genap**.

## Contoh bertahap | Ganti x-nya

:::bertahap
### Terhadap sumbu y
Cerminkan $y = (x - 3)^2 + 1$ terhadap sumbu $y$.
1. Ganti $x$ dengan $-x$: $y = (-x - 3)^2 + 1$.
2. $(-x - 3)^2 = (x + 3)^2$, karena kuadrat sebuah bilangan sama dengan kuadrat lawannya.
3. Jadi $y = (x + 3)^2 + 1$, dan puncaknya pindah dari $(3, 1)$ ke $(-3, 1)$.
### Terhadap garis lain
Cerminkan $y = \sqrt{x}$ terhadap garis $x = 3$.
1. $2c =$ [[6]], jadi ganti $x$ dengan $6 - x$.
2. Rumusnya $y = \sqrt{6 - x}$.
3. Isi akar tidak boleh negatif, jadi daerah asalnya $x \le$ [[6]].
### Letak bayangan
Titik $(-7, 2)$ dicerminkan terhadap garis $x = 1$. Berapa koordinat $x$ bayangannya?
jawab: 9
keliru: 7 | Itu bayangannya terhadap sumbu $y$.
keliru: 8 | 8 adalah jaraknya ke cermin. Hitung lagi dari $x = 1$.
bahas: $2 \times 1 - (-7) = 9$. Tingginya tetap 2.
:::

## Jebakan umum | Letak tanda minus

:::jebakan
### Minusnya ditaruh di luar
salah: Bayangan $\sqrt{x}$ terhadap sumbu $y$ adalah $-\sqrt{x}$
benar: Bayangan $\sqrt{x}$ terhadap sumbu $y$ adalah $\sqrt{-x}$
Grafik $\sqrt{-x}$ punya nilai untuk $x \le 0$, karena di sana $-x$ tidak negatif.
### Konstantanya ikut dibalik
salah: Bayangan $3x + 8$ terhadap sumbu $y$ adalah $-3x - 8$
benar: Bayangan $3x + 8$ terhadap sumbu $y$ adalah $-3x + 8$
Hanya $x$ yang diganti. Titik $(0, 8)$ ada di cermin, jadi tidak pindah.
:::

## Cek | Uji pemahamanmu

:::cek
Bayangan $y = x^3 + x^2$ terhadap sumbu $y$ adalah …

- [ ] $y = -x^3 - x^2$
- [ ] $y = x^3 - x^2$
- [x] $y = -x^3 + x^2$
- [ ] $y = x^3 + x^2$

Petunjuk: Hitung $(-x)^3$ dan $(-x)^2$.
Pembahasan: $(-x)^3 = -x^3$ dan $(-x)^2 = x^2$. Hanya suku berpangkat ganjil yang berganti tanda.
:::

:::cek
Yang **bukan** fungsi genap adalah …

- [ ] $y = x^2 + 5$
- [x] $y = 2x + 1$
- [ ] $y = |x| - 1$
- [ ] $y = x^4$

Petunjuk: Bandingkan nilainya di $x = 1$ dan $x = -1$.
Pembahasan: Untuk $2x + 1$, nilainya 3 di $x = 1$ dan $-1$ di $x = -1$. Ketiga fungsi lain bernilai sama di kedua sisi.
:::

:::cek
Parabola berpuncak di $(2, -4)$ dicerminkan terhadap garis $x = 5$. Puncak bayangannya di …

- [x] $(8, -4)$
- [ ] $(-2, -4)$
- [ ] $(3, -4)$
- [ ] $(8, 4)$

Petunjuk: Jarak puncaknya ke cermin 3 satuan.
Pembahasan: Puncaknya 3 satuan di kiri cermin, jadi bayangannya 3 satuan di kanannya: $5 + 3 = 8$. Tingginya tetap.
:::
