---
judul: Apa Itu Logaritma?
soal: 5
ringkas: Enam belas peserta, dan setiap babak tersisa setengahnya. Berapa babak sampai juara? Pertanyaan itu punya nama sendiri.
pola: matematika
sampul: gambar/turnamen.webp
skrip: pangkat
---

## Teka-teki | Berapa babak sampai juara?

![Papan pertandingan sistem gugur dengan 16 peserta di kiri dan piala di kanan](gambar/turnamen.webp)

Dalam sistem gugur, setiap babak menyisakan setengah peserta: 16, 8, 4, 2, lalu 1. Jadi 16 peserta memerlukan 4 babak, karena $2^4 = 16$.

:::tanya
Kalau pesertanya 1.024, berapa babak yang diperlukan?
:::

Di sini basis dan hasilnya diketahui. Yang ditanyakan **pangkatnya**.

## Cari polanya | Satu fakta, dua tulisan

:::alat balik Pangkat dan logaritma
Warna yang sama menunjukkan bilangan yang sama.
misi: tiga | Temukan nilai ${}^3\!\log 81$
misi: nol | Buat logaritma yang hasilnya nol
misi: negatif | Temukan nilai ${}^5\!\log \frac{1}{25}$
:::

## Kenapa begitu | Kebalikan dari memangkatkan

Pembagian membatalkan perkalian. Logaritma membatalkan pemangkatan: ia bertanya *basisnya dipangkatkan berapa supaya menjadi bilangan ini?*

$$2^{10} = 1.024 \quad \text{ditulis juga} \quad {}^2\!\log 1.024 = 10$$

Jadi pertandingan dengan 1.024 peserta memerlukan 10 babak.

## Rumus dan syaratnya | Tiga bilangan yang sama

:::definisi Logaritma
$${}^a\!\log b = c \quad \text{berarti} \quad a^c = b$$

$a$ disebut basis, $b$ disebut **numerus**, dan $c$ hasil logaritmanya. Syaratnya $a > 0$, $a \neq 1$, dan $b > 0$.
:::

Numerus tidak boleh nol atau negatif, karena basis positif dipangkatkan berapa pun hasilnya selalu positif. Kalau basisnya tidak ditulis, basisnya 10: $\log 100 = 2$.

## Contoh bertahap | Tanyakan pangkatnya

:::bertahap
### Bilangan bulat
Hitung ${}^4\!\log 64$.
1. Tanyakan: 4 pangkat berapa menjadi 64?
2. $4^3 = 64$.
3. Jadi ${}^4\!\log 64 = 3$.
### Pecahan
Hitung ${}^3\!\log \frac19$.
1. $\frac19$ adalah 3 pangkat [[-2]].
2. Jadi ${}^3\!\log \frac19 =$ [[-2]].
### Hasilnya bukan bilangan bulat
Hitung ${}^{25}\!\log 5$. Tulis dalam bentuk desimal.
jawab: 0,5
keliru: 2 | Itu ${}^5\!\log 25$. Basisnya di sini 25.
keliru: 5 | Logaritma menanyakan pangkat, bukan akarnya.
bahas: $25^{\frac12} = \sqrt{25} = 5$, jadi hasilnya 0,5.
:::

## Jebakan umum | Tiga bilangan yang tertukar

:::jebakan
### Dikira pembagian
salah: ${}^2\!\log 16 = 8$
benar: ${}^2\!\log 16 = 4$
Yang ditanyakan pangkatnya: $2^4 = 16$.
### Basis dan numerus tertukar
salah: ${}^3\!\log 9 = 2$ berarti $9^2 = 3$
benar: ${}^3\!\log 9 = 2$ berarti $3^2 = 9$
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk logaritma dari $6^3 = 216$ adalah …

- [ ] ${}^3\!\log 216 = 6$
- [ ] ${}^6\!\log 3 = 216$
- [ ] ${}^{216}\!\log 6 = 3$
- [x] ${}^6\!\log 216 = 3$

Petunjuk: Hasil logaritma adalah pangkatnya.
Pembahasan: Basisnya 6, hasil pangkatnya 216, dan pangkatnya 3.
:::

:::cek
Nilai $\log 0,001$ adalah …

- [x] $-3$
- [ ] 3
- [ ] $-2$
- [ ] 0,3

Petunjuk: Tanpa basis berarti basisnya 10.
Pembahasan: $0,001 = 10^{-3}$, jadi logaritmanya $-3$.
:::

:::cek
Yang **tidak** punya nilai adalah …

- [ ] ${}^5\!\log 1$
- [ ] ${}^2\!\log \frac14$
- [x] ${}^3\!\log (-9)$
- [ ] ${}^{10}\!\log 10$

Petunjuk: Lihat syarat numerusnya.
Pembahasan: $3^c$ selalu positif, jadi tidak pernah menjadi $-9$. Yang lain bernilai 0, $-2$, dan 1.
:::
