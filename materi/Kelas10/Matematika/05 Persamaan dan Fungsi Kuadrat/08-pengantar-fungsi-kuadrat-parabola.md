---
judul: Bentuk Parabola
soal: 5
ringkas: Tiga bilangan sudah cukup untuk menentukan ke mana parabola terbuka, seberapa ramping, dan di mana ia memotong sumbu.
pola: matematika
sampul: gambar/bola-basket.webp
skrip: kuadrat
---

## Teka-teki | Jalur yang selalu melengkung

![Seorang pemain melempar bola basket; tujuh kedudukan bola membentuk lengkungan sampai ke ring](gambar/bola-basket.webp)

Bola yang dilempar naik, melambat, lalu turun. Turunnya melengkung sama seperti naiknya.

:::tanya
Rumus seperti apa yang grafiknya melengkung seperti jalur bola itu?
:::

Garis lurus jelas tidak cocok. Coba $f(x) = x^2$.

| $x$ | $-3$ | $-2$ | $-1$ | 0 | 1 | 2 | 3 |
|:--:|:--:|:--:|:--:|:--:|:--:|:--:|:--:|
| $x^2$ | 9 | 4 | 1 | 0 | 1 | 4 | 9 |

Nilainya turun lalu naik lagi, dan kiri sama dengan kanan. Grafik seperti ini disebut **parabola**.

## Cari polanya | Ubah satu per satu

:::alat parabola Peran a, b, dan c
Ubah satu penggeser dulu, amati, baru ubah yang lain.
misi: bawah | Buat parabola yang terbuka ke bawah dan memotong sumbu $y$ di 4
misi: singgung | Dengan $b$ bukan nol, buat parabola yang hanya menyentuh sumbu $x$ di satu titik
misi: lurus | Cari nilai $a$ yang membuat grafiknya bukan parabola lagi
:::

## Kenapa begitu | Kuadrat tidak pernah negatif

Karena $x^2$ tidak pernah negatif, tanda $a$ menentukan arahnya. Kalau $a$ positif, kedua ujungnya naik. Kalau negatif, keduanya turun. Di $x = 0$, suku $ax^2$ dan $bx$ hilang, jadi yang tersisa hanya $c$.

:::svg gambar/lebar-parabola.svg
Makin besar $a$, makin cepat nilainya naik, jadi parabolanya makin ramping.
:::

## Rumus dan syaratnya | Baca dari rumusnya

:::rumus Fungsi kuadrat
$$f(x) = ax^2 + bx + c, \quad a \neq 0$$
:::

| Yang ingin diketahui | Lihat |
|---|---|
| Terbuka ke atas atau ke bawah | Tanda $a$ |
| Ramping atau lebar | Besar $a$, tanpa tandanya |
| Titik potong sumbu $y$ | $c$ |
| Titik potong sumbu $x$ | Akar $ax^2 + bx + c = 0$ |

## Contoh bertahap | Membaca ciri grafik

:::bertahap
### Terbuka ke atas
Baca ciri grafik $f(x) = 2x^2 - 4x - 6$.
1. $a = 2$ positif, jadi terbuka ke atas.
2. $c = -6$, jadi memotong sumbu $y$ di $(0, -6)$.
3. $2x^2 - 4x - 6 = 2(x - 3)(x + 1)$, jadi memotong sumbu $x$ di $(3, 0)$ dan $(-1, 0)$.
### Terbuka ke bawah
Baca ciri grafik $f(x) = -x^2 + 5x - 4$.
1. $a$ negatif, jadi terbuka ke [[bawah]].
2. Grafiknya memotong sumbu $y$ di [[-4]].
3. $-x^2 + 5x - 4 = -(x - 1)(x - 4)$, jadi memotong sumbu $x$ di 1 dan [[4]].
### Titik pada grafik
Titik $(3, k)$ terletak pada grafik $f(x) = x^2 - 5x + 10$. Berapa nilai $k$?
jawab: 4
keliru: 34 | Suku tengahnya $-5 \times 3 = -15$, jadi dikurangkan.
keliru: 10 | 10 adalah nilai fungsinya di $x = 0$.
bahas: $f(3) = 9 - 15 + 10 = 4$.
:::

## Jebakan umum | Salah membaca angka

:::jebakan
### c dikira titik potong sumbu x
salah: $f(x) = x^2 - 7x + 12$ memotong sumbu $x$ di 12
benar: Grafiknya memotong sumbu $y$ di 12
Titik potong sumbu $x$-nya adalah akarnya, 3 dan 4.
### a yang besar dikira lebih lebar
salah: Grafik $3x^2$ lebih lebar daripada $x^2$
benar: Grafik $3x^2$ lebih ramping
Untuk $x$ yang sama, nilainya tiga kali lebih tinggi.
:::

## Cek | Uji pemahamanmu

:::cek
Grafik yang terbuka ke bawah dan memotong sumbu $y$ di atas titik asal adalah …

- [ ] $f(x) = x^2 - 3x + 2$
- [ ] $f(x) = -x^2 + 2x - 1$
- [x] $f(x) = -3x^2 + x + 4$
- [ ] $f(x) = 2x^2 - 5$

Petunjuk: Lihat tanda $a$ dan tanda $c$.
Pembahasan: Terbuka ke bawah berarti $a$ negatif, dan memotong di atas titik asal berarti $c$ positif. Hanya pilihan ketiga yang memenuhi keduanya.
:::

:::cek
Parabola yang paling lebar adalah …

- [ ] $y = 3x^2$
- [ ] $y = -2x^2$
- [ ] $y = x^2$
- [x] $y = -\frac14x^2$

Petunjuk: Bandingkan besar $a$ tanpa melihat tandanya.
Pembahasan: Besar $a$ yang terkecil adalah $\frac14$. Tanda negatifnya hanya membuat parabola terbuka ke bawah.
:::

:::cek
Salah satu titik potong $f(x) = x^2 - 2x - 8$ dengan sumbu $x$ adalah …

- [x] $(4, 0)$
- [ ] $(2, 0)$
- [ ] $(-4, 0)$
- [ ] $(0, -8)$

Petunjuk: Di sumbu $x$, nilai fungsinya nol.
Pembahasan: $(x - 4)(x + 2) = 0$, jadi titik potongnya $(4, 0)$ dan $(-2, 0)$. Titik $(0, -8)$ terletak di sumbu $y$.
:::
