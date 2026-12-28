---
judul: Persamaan Eksponen
soal: 4, 7
ringkas: Yang dicari bersembunyi di pangkat. Samakan basisnya, dan soalnya berubah menjadi persamaan biasa.
pola: matematika
sampul: gambar/neraca-delapan.webp
skrip: pangkat
---

## Teka-teki | Neraca yang seimbang

![Neraca kuningan yang seimbang: satu balok bertuliskan 8 dan tiga balok bertuliskan 2](gambar/neraca-delapan.webp)

Balok 8 seimbang dengan $2 \times 2 \times 2$. Jadi 8 hanyalah nama lain dari $2^3$.

:::tanya
Kalau $4^x = 8$, berapa nilai $x$?
:::

Pangkat 1 menghasilkan 4, dan pangkat 2 menghasilkan 16. Jadi jawabannya di antara 1 dan 2.

## Cari polanya | Geser sampai seimbang

:::alat timbang Cari nilai x
Angka di balok adalah nilai setiap ruas.
misi: satu | Seimbangkan $2^x = 16$
misi: dua | Seimbangkan $9^x = 27$
misi: tiga | Seimbangkan $2^{x+3} = 4^x$
:::

## Kenapa begitu | Basis sama, pangkat pasti sama

Grafik $2^x$ selalu naik, jadi tidak pernah kembali ke nilai yang sama. Dua pangkat dengan basis yang sama hanya bisa sama besar kalau pangkatnya sama.

Untuk $4^x = 8$, tulis keduanya dengan basis 2: $2^{2x} = 2^3$. Jadi $2x = 3$ dan $x = \frac32$.

## Rumus dan syaratnya | Samakan basisnya

:::rumus Persamaan eksponen
$$a^{f(x)} = a^{g(x)}$$
$$f(x) = g(x)$$

Kalau baris pertama benar, baris kedua juga benar. Berlaku untuk $a > 0$ dan $a \neq 1$.
:::

| Basis | Pangkat yang perlu dikenali |
|:--:|---|
| 2 | 4, 8, 16, 32, 64, 128 |
| 3 | 9, 27, 81, 243 |
| 5 | 25, 125, 625 |

## Contoh bertahap | Tulis ulang, lalu coret basisnya

:::bertahap
### Satu ruas berupa bilangan
Selesaikan $5^{x + 2} = 625$.
1. $625 = 5^4$.
2. Pangkatnya sama: $x + 2 = 4$.
3. Jadi $x = 2$.
### Kedua basis berbeda
Selesaikan $25^x = 125^{x - 2}$.
1. Tulis dengan basis 5: $5^{2x} = 5^{3(x - 2)}$.
2. Pangkatnya $2x = 3x -$ [[6]].
3. Jadi $x =$ [[6]].
### Hasilnya pecahan
Selesaikan $2^{x - 1} = \dfrac18$.
jawab: -2
keliru: 4 | $\frac18$ adalah $2^{-3}$, bukan $2^3$.
keliru: -3 | $-3$ baru pangkatnya. Selesaikan $x - 1 = -3$.
bahas: $\frac18 = 2^{-3}$, jadi $x - 1 = -3$ dan $x = -2$.
:::

## Jebakan umum | Terlalu cepat menyamakan

:::jebakan
### Pangkat disamakan sebelum basisnya
salah: $4^x = 2^6$, jadi $x = 6$
benar: $2^{2x} = 2^6$, jadi $x = 3$
### Hanya sebagian pangkat yang dikalikan
salah: $9^{x+1} = 3^{2x+1}$
benar: $9^{x+1} = 3^{2x+2}$
Angka 2 dari $9 = 3^2$ mengalikan seluruh pangkatnya.
:::

## Cek | Uji pemahamanmu

:::cek
Nilai $x$ yang memenuhi $2^{3x} = 64$ adalah …

- [ ] 3
- [ ] 6
- [x] 2
- [ ] 32

Petunjuk: 64 adalah 2 pangkat berapa?
Pembahasan: $64 = 2^6$, jadi $3x = 6$ dan $x = 2$.
:::

:::cek
Nilai $x$ yang memenuhi $9^{x - 1} = 3^x$ adalah …

- [ ] 1
- [x] 2
- [ ] $\frac12$
- [ ] $-1$

Petunjuk: Tulis 9 sebagai $3^2$, lalu kalikan dengan seluruh pangkatnya.
Pembahasan: $2(x - 1) = x$, jadi $2x - 2 = x$ dan $x = 2$.
:::

:::cek
Nilai $x$ yang memenuhi $7^{2x - 6} = 1$ adalah …

- [x] 3
- [ ] 0
- [ ] 6
- [ ] $\frac72$

Petunjuk: Pangkat berapa yang hasilnya 1?
Pembahasan: $1 = 7^0$, jadi $2x - 6 = 0$ dan $x = 3$.
:::
