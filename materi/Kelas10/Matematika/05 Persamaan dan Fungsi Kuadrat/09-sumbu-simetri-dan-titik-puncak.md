---
judul: Sumbu Simetri dan Titik Puncak
soal: 3, 11
ringkas: Cari dua titik yang sama tinggi, ambil tengahnya. Di situlah parabola bisa dilipat tepat menjadi dua.
pola: matematika
sampul: gambar/gapura.webp
skrip: kuadrat
---

## Teka-teki | Di mana puncak gapura ini?

![Gapura taman berbentuk parabola yang ditumbuhi bunga, dengan jalan setapak di tengahnya](gambar/gapura.webp)

Gapura ini digambar di kertas berpetak. Kaki kirinya di $x = 2$ dan kaki kanannya di $x = 8$.

:::tebak puncak
Puncaknya tepat di atas titik mana?
- $x = 4$
- * $x = 5$
- $x = 6$
terbukti: Kedua kakinya sama tinggi, jadi puncaknya tepat di tengah.
meleset: Kedua kaki gapura sama tinggi, jadi puncaknya tepat di tengah 2 dan 8, yaitu 5.
:::

## Cari polanya | Dua titik yang sama tinggi

:::alat lipat Naik turunkan garisnya
Titik hijau adalah tengah dari dua titik jingga.
misi: lima | Coba lima ketinggian. Di mana titik hijaunya berbaris?
misi: satu | Pertemukan kedua titik jingga pada $x^2 - 4x - 1$
misi: dua | Pertemukan kedua titik jingga pada $-x^2 - 2x + 5$
:::

Titik tengahnya selalu berada di satu garis tegak. Garis itu disebut **sumbu simetri**, dan tempat kedua titik bertemu disebut **titik puncak**.

## Kenapa begitu | Sama jauh dari tengah

Rumus ABC menyembunyikan jawabannya. Kedua akar sebenarnya satu titik tengah yang ditambah dan dikurangi bilangan yang sama.

$$x = -\frac{b}{2a} \pm \frac{\sqrt{D}}{2a}$$

Jadi titik tengahnya selalu $-\frac{b}{2a}$, dan nilai $c$ tidak ikut menentukan.

## Rumus dan syaratnya | Cari x dulu, baru y

:::rumus Titik puncak
$$x_p = -\frac{b}{2a}$$
$$y_p = f(x_p)$$

Sumbu simetrinya garis $x = x_p$. Puncaknya titik terendah kalau $a$ positif, dan titik tertinggi kalau $a$ negatif.
:::

:::svg gambar/bagian-parabola.svg
Grafik $f(x) = x^2 - 5x + 4$. Kedua akarnya sama jauh dari sumbu simetri.
:::

## Contoh bertahap | Dua hitungan pendek

:::bertahap
### Titik terendah
Tentukan titik puncak $f(x) = x^2 - 8x + 10$.
1. $x_p = -\frac{-8}{2 \times 1} = 4$
2. $y_p = 4^2 - 8 \times 4 + 10 = -6$
3. Puncaknya $(4, -6)$. Karena $a$ positif, itu titik terendahnya.
### Titik tertinggi
Tentukan titik puncak $f(x) = -2x^2 + 12x - 11$.
1. $x_p = -\frac{12}{2 \times (-2)} =$ [[3]]
2. $y_p = -18 + 36 - 11 =$ [[7]]
3. Karena $a$ negatif, itu titik [[tertinggi|maksimum]].
### Nilai terkecil
Berapa nilai terkecil $f(x) = 3x^2 + 6x - 2$?
jawab: -5
keliru: -1 | $-1$ adalah letak sumbu simetrinya. Masukkan ke fungsinya.
keliru: 7 | Periksa tandanya. Sumbu simetrinya di $-1$, bukan 1.
bahas: $x_p = -\frac{6}{6} = -1$ dan $f(-1) = 3 - 6 - 2 = -5$.
:::

## Jebakan umum | Salah tanda, salah sumbu

:::jebakan
### Tanda minus di depan b
salah: $f(x) = x^2 + 6x$, jadi sumbu simetrinya $x = 3$
benar: Sumbu simetrinya $x = -3$
Kalau $a$ dan $b$ sama tanda, sumbunya di kiri titik asal.
### Letak puncak dan nilai puncak
salah: Nilai maksimumnya 3
benar: Nilai maksimumnya 7, dicapai saat $x = 3$
"Di mana" dijawab dengan $x_p$. "Berapa nilainya" dijawab dengan $y_p$.
:::

## Cek | Uji pemahamanmu

:::cek
Sumbu simetri grafik $f(x) = 2x^2 + 10x - 1$ adalah …

- [ ] $x = 5$
- [ ] $x = -5$
- [ ] $x = 2,5$
- [x] $x = -2,5$

Petunjuk: Penyebutnya $2a$, yaitu 4.
Pembahasan: $x_p = -\frac{10}{4} = -2,5$. Jawaban $-5$ muncul kalau pembaginya hanya $a$.
:::

:::cek
Sebuah parabola melalui $(-1, 6)$ dan $(7, 6)$. Sumbu simetrinya adalah …

- [ ] $x = 4$
- [x] $x = 3$
- [ ] $x = 6$
- [ ] $x = 8$

Petunjuk: Kedua titik itu sama tinggi.
Pembahasan: Tengah dari $-1$ dan 7 adalah $\frac{-1 + 7}{2} = 3$. Jawaban 4 adalah setengah jaraknya, bukan titik tengahnya.
:::

:::cek
Titik puncak grafik $f(x) = -x^2 - 4x + 1$ adalah …

- [ ] $(2, -11)$
- [ ] $(-2, -3)$
- [x] $(-2, 5)$
- [ ] $(-4, 1)$

Petunjuk: $x_p = -\frac{-4}{2 \times (-1)}$.
Pembahasan: $x_p = -2$, lalu $f(-2) = -4 + 8 + 1 = 5$.
:::
