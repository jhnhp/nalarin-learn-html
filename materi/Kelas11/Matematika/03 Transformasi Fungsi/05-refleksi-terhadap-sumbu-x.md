---
judul: Cermin Mendatar
soal: 3, 11 | 4 | 9
ringkas: Danau yang tenang membalik gunung tanpa mengubah bentuknya. Grafik juga bisa dibalik begitu, bahkan kalau cerminnya bukan sumbu x.
pola: matematika
sampul: gambar/danau.webp
skrip: transformasi
---

## Teka-teki | Gunung di dalam danau

![Gunung bersalju dan pepohonan dengan bayangannya yang terbalik di danau yang tenang](gambar/danau.webp)

Permukaan danau bekerja seperti cermin mendatar. Puncak yang paling tinggi tampak paling dalam, dan tepi danau tetap di tempatnya.

:::tebak cermin
Sekarang cerminnya garis $y = 2$. Berapa tinggi bayangan dari titik yang tingginya 5?
- $-5$
- $-3$
- * $-1$
- 1
terbukti: Titik itu 3 satuan di atas cermin, jadi bayangannya 3 satuan di bawah cermin: $2 - 3 = -1$.
meleset: Ukur jaraknya ke cermin, bukan ke sumbu $x$. Titik itu 3 satuan di atas $y = 2$, jadi bayangannya di $2 - 3 = -1$.
:::

## Cari polanya | Pindahkan cerminnya

:::alat cermin Cermin mendatar
Garis jingga di kedua sisi cermin selalu sama panjang.
misi: sumbu | Taruh cermin tepat di sumbu $x$
misi: sentuh | Buat parabola dan bayangannya bersentuhan di satu titik
misi: asimtot | Pada grafik $2^x$, buat asimtot bayangannya menjadi $y = 6$
:::

## Kenapa begitu | Cermin ada di tengah

:::svg gambar/jarak-cermin.svg
Jarak titik ke cermin sama dengan jarak bayangannya ke cermin.
:::

Karena cerminnya tepat di tengah, tinggi titik ditambah tinggi bayangannya selalu $2c$. Jadi bayangan dari tinggi $f(x)$ ada di tinggi $2c - f(x)$.

## Rumus dan syaratnya | Sumbu x dan garis lain

:::rumus Pencerminan terhadap garis mendatar
Terhadap sumbu $x$:

$$y = -f(x)$$

Terhadap garis $y = c$:

$$y = 2c - f(x)$$

Titik $(p, q)$ pindah ke $(p, 2c - q)$.
:::

Pencerminan disebut juga **refleksi**. Sumbu $x$ adalah garis $y = 0$, jadi rumus pertama sama dengan rumus kedua untuk $c = 0$. Titik yang tepat di cermin tidak pindah.

## Contoh bertahap | Balik semua nilainya

:::bertahap
### Terhadap sumbu x
Cerminkan $y = x^2 - 4x + 1$ terhadap sumbu $x$.
1. Seluruh rumusnya dikali $-1$: $y = -(x^2 - 4x + 1)$.
2. Jadi $y = -x^2 + 4x - 1$.
3. Periksa satu titik: $(0, 1)$ pindah ke $(0, -1)$. Cocok.
### Terhadap garis lain
Cerminkan $y = (x - 2)^2 + 3$ terhadap garis $y = 1$.
1. $2c =$ [[2]].
2. $y = 2 - \left((x - 2)^2 + 3\right)$, jadi $y = -(x - 2)^2 + k$ dengan $k =$ [[-1]].
3. Puncaknya pindah dari $(2, 3)$ ke $(2,$ [[-1]]$)$.
### Tinggi bayangan
Titik $(4, 9)$ dicerminkan terhadap garis $y = 5$. Berapa tinggi bayangannya?
jawab: 1
keliru: -9 | Itu bayangannya terhadap sumbu $x$.
keliru: 4 | 4 adalah jaraknya ke cermin. Turun 4 lagi dari 5.
keliru: -4 | $5 - 9$ hanya selisihnya. Hitung dari cermin, di tinggi 5.
bahas: $2 \times 5 - 9 = 1$. Titiknya 4 satuan di atas cermin, bayangannya 4 satuan di bawahnya.
:::

## Jebakan umum | Yang ikut dibalik

:::jebakan
### Hanya suku pertama yang dibalik
salah: Bayangan $x^2 + 7$ terhadap sumbu $x$ adalah $-x^2 + 7$
benar: Bayangan $x^2 + 7$ terhadap sumbu $x$ adalah $-x^2 - 7$
Titik setinggi 7 harus menjadi titik setinggi $-7$.
### Memakai c, bukan 2c
salah: Bayangan $x^2$ terhadap garis $y = 3$ adalah $3 - x^2$
benar: Bayangan $x^2$ terhadap garis $y = 3$ adalah $6 - x^2$
Puncaknya 3 satuan di bawah cermin, jadi bayangannya 3 satuan di atas cermin, di tinggi 6.
:::

## Cek | Uji pemahamanmu

:::cek
Bayangan $y = \sqrt{x} - 2$ terhadap sumbu $x$ adalah …

- [ ] $y = -\sqrt{x} - 2$
- [x] $y = -\sqrt{x} + 2$
- [ ] $y = \sqrt{-x} - 2$
- [ ] $y = \sqrt{x} + 2$

Petunjuk: Kalikan seluruh rumusnya dengan $-1$.
Pembahasan: $-(\sqrt{x} - 2) = -\sqrt{x} + 2$. Pangkalnya pindah dari $(0, -2)$ ke $(0, 2)$.
:::

:::cek
Grafik $y = x^2 + 1$ dicerminkan sehingga menjadi $y = -x^2 + 7$. Cerminnya adalah garis …

- [ ] $y = 3$
- [ ] $y = 6$
- [ ] $y = 8$
- [x] $y = 4$

Petunjuk: Cermin ada tepat di tengah kedua puncaknya.
Pembahasan: Puncaknya di tinggi 1 dan 7, jadi cerminnya di $\frac{1 + 7}{2} = 4$.
:::

:::cek
Daerah hasil fungsi $f$ adalah $y \ge -3$. Daerah hasil $y = -f(x)$ adalah …

- [ ] $y \ge 3$
- [ ] $y \le -3$
- [x] $y \le 3$
- [ ] $y \ge -3$

Petunjuk: Nilai terkecil berubah menjadi nilai terbesar.
Pembahasan: Nilai terkecilnya $-3$ menjadi 3. Nilai lain yang lebih besar menjadi lebih kecil dari 3.
:::
