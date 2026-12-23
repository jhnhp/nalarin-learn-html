---
judul: Pangkat Nol dan Negatif
soal: 1
ringkas: Dua dikalikan sebanyak nol kali itu berapa? Turuni tangganya satu per satu, dan jawabannya muncul sendiri.
pola: matematika
sampul: gambar/tangga-pangkat.webp
skrip: pangkat
---

## Teka-teki | Tangga yang belum selesai

![Enam tiang yang tingginya selalu setengah dari sebelumnya; tiga pertama berlabel 2 pangkat 3, 2 pangkat 2, dan 2 pangkat 1, sisanya tanda tanya](gambar/tangga-pangkat.webp)

Tiang pertama tingginya $2^3 = 8$, lalu $2^2 = 4$, lalu $2^1 = 2$. Setiap tiang setengah dari tiang di kirinya.

:::tanya
Label apa yang cocok untuk tiga tiang jingga?
:::

## Cari polanya | Turun satu per satu

:::alat tangga Turuni tangganya
Setiap turun satu anak tangga, bilangannya dibagi basisnya.
misi: nol | Cari nilai pangkat nol untuk basis 2, 3, dan 10
misi: sembilan | Temukan anak tangga yang nilainya $\frac19$
misi: seribu | Temukan anak tangga yang nilainya seperseribu
:::

## Kenapa begitu | Sifat pembagian tetap berlaku

Sifat $\frac{a^m}{a^n} = a^{m-n}$ harus tetap benar, apa pun selisihnya.

:::sisi
### Selisihnya nol
$$\frac{2^3}{2^3} = 2^{3-3} = 2^0$$

Bilangan dibagi dirinya sendiri hasilnya 1. Jadi $2^0 = 1$.
### Selisihnya negatif
$$\frac{2^2}{2^5} = 2^{2-5} = 2^{-3}$$

Kalau faktornya dicoret, sisanya $\frac{1}{2 \times 2 \times 2}$. Jadi $2^{-3} = \frac{1}{2^3}$.
:::

## Rumus dan syaratnya | Dua aturan baru

:::rumus Pangkat nol dan negatif
$$a^0 = 1 \qquad a^{-n} = \frac{1}{a^n}$$

Keduanya berlaku untuk $a \neq 0$, karena tidak ada pembagian dengan nol.
:::

Pecahan yang dipangkatkan negatif cukup **dibalik**: $\left(\frac23\right)^{-2} = \left(\frac32\right)^2 = \frac94$.

## Contoh bertahap | Ubah menjadi pecahan dulu

:::bertahap
### Satu per satu
Hitung $3^{-2} + 7^0$.
1. $3^{-2} = \frac{1}{3^2} = \frac19$.
2. $7^0 = 1$.
3. Jumlahnya $\frac19 + 1 = \frac{10}{9}$.
### Pecahan yang dibalik
Hitung $\left(\frac12\right)^{-3} - 5^0$.
1. Balik pecahannya: $\left(\frac12\right)^{-3} = 2^3 =$ [[8]].
2. Nilai $5^0 =$ [[1]].
3. Selisihnya [[7]].
### Coba sendiri
Hitung $10^{-1} + 5^{-1}$. Tulis dalam bentuk desimal.
jawab: 0,3
keliru: -15 | Pangkat negatif tidak membuat bilangannya negatif.
keliru: 0,02 | Itu hasil kalinya. Soalnya penjumlahan.
bahas: $\frac{1}{10} + \frac15 = 0,1 + 0,2 = 0,3$.
:::

:::nyata
### Tulisan untuk yang sangat kecil
ikon: penggaris
Satu mikrometer adalah $10^{-6}$ meter, dan satu nanometer $10^{-9}$ meter. Tanpa pangkat negatif, nol di depannya harus dihitung satu per satu.
:::

## Jebakan umum | Tanda minus di pangkat

:::jebakan
### Hasilnya dikira negatif
salah: $2^{-3} = -8$
benar: $2^{-3} = \frac18$
Minus di pangkat berarti dibagi, bukan lawan bilangannya.
### Pangkat nol dikira nol
salah: $6^0 = 0$
benar: $6^0 = 1$
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $5^{-2} \times 5^3$ adalah …

- [x] 5
- [ ] $\frac15$
- [ ] $-5$
- [ ] $5^{-6}$

Petunjuk: Basisnya sama, jadi pangkatnya dijumlahkan.
Pembahasan: $-2 + 3 = 1$, jadi hasilnya $5^1 = 5$.
:::

:::cek
Bentuk $\dfrac{x^{-3}}{y^{-2}}$ dengan pangkat positif adalah …

- [ ] $\dfrac{x^3}{y^2}$
- [ ] $-\dfrac{x^3}{y^2}$
- [x] $\dfrac{y^2}{x^3}$
- [ ] $x^3y^2$

Petunjuk: Yang berpangkat negatif berpindah tempat, dari atas ke bawah atau sebaliknya.
Pembahasan: $x^{-3}$ turun menjadi $x^3$, dan $y^{-2}$ naik menjadi $y^2$.
:::

:::cek
Urutan dari yang terkecil adalah …

- [ ] $4^0, 4^{-1}, 4^1$
- [x] $4^{-1}, 4^0, 4^1$
- [ ] $4^{-1}, 4^1, 4^0$
- [ ] $4^1, 4^0, 4^{-1}$

Petunjuk: Tulis nilainya satu per satu.
Pembahasan: Nilainya $\frac14$, 1, dan 4. Makin kecil pangkatnya, makin kecil nilainya.
:::
