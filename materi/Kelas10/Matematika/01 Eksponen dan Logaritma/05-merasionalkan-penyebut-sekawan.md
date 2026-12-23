---
judul: Merasionalkan Penyebut
soal: 11
ringkas: Membagi dengan 1,41421356 itu merepotkan. Kalikan atas dan bawah dengan bilangan yang tepat, dan pembaginya menjadi 2.
pola: matematika
sampul: gambar/dua-kertas.webp
skrip: pangkat
---

## Teka-teki | Mana yang lebih mudah dihitung?

![Dua lembar catatan: 1 dibagi akar 2, dan akar 2 dibagi 2](gambar/dua-kertas.webp)

Kamu tahu $\sqrt2 \approx 1,414$. Tanpa kalkulator, coba hitung kedua pecahan di gambar itu.

:::tanya
Yang kanan jauh lebih mudah. Mungkinkah hasil keduanya sama?
:::

Pecahan kiri: 1 dibagi 1,414 kira-kira 0,707. Pecahan kanan: 1,414 dibagi 2 adalah 0,707. Hasilnya memang sama.

## Cari polanya | Pilih pengalinya

:::alat sekawan Hilangkan akar di penyebut
Pengali di atas dan di bawah sama, jadi nilainya tidak berubah.
misi: satu | Hilangkan akar di penyebut $\frac{1}{\sqrt3}$
misi: dua | Hilangkan akar di penyebut $\frac{4}{3 - \sqrt5}$
misi: tiga | Hilangkan akar di penyebut $\frac{2}{\sqrt7 + \sqrt3}$
:::

## Kenapa begitu | Suku tengahnya saling menghapus

Kalikan $(a + b)$ dengan $(a - b)$:

$$(a + b)(a - b) = a^2 - ab + ab - b^2 = a^2 - b^2$$

Yang tersisa hanya kuadratnya, jadi semua akar kuadrat hilang. Pasangan seperti $3 + \sqrt5$ dan $3 - \sqrt5$ disebut **sekawan**.

## Rumus dan syaratnya | Kalikan dengan sekawannya

:::rumus Merasionalkan penyebut
$$\frac{c}{\sqrt b} \times \frac{\sqrt b}{\sqrt b} = \frac{c\sqrt b}{b}$$
$$\frac{c}{\sqrt a - \sqrt b} \times \frac{\sqrt a + \sqrt b}{\sqrt a + \sqrt b} = \frac{c\left(\sqrt a + \sqrt b\right)}{a - b}$$
:::

| Penyebut | Kalikan dengan |
|:--:|:--:|
| $\sqrt b$ | $\sqrt b$ |
| $a + \sqrt b$ | $a - \sqrt b$ |
| $\sqrt a - \sqrt b$ | $\sqrt a + \sqrt b$ |

## Contoh bertahap | Dari satu akar ke dua akar

:::bertahap
### Penyebut dua akar
Rasionalkan $\dfrac{8}{\sqrt7 - \sqrt5}$.
1. Sekawannya $\sqrt7 + \sqrt5$.
2. Penyebutnya menjadi $7 - 5 = 2$.
3. Pembilangnya $8(\sqrt7 + \sqrt5)$, lalu dibagi 2.
4. Hasilnya $4(\sqrt7 + \sqrt5) = 4\sqrt7 + 4\sqrt5$.
### Penyebut bilangan dan akar
Rasionalkan $\dfrac{10}{4 + \sqrt6}$.
1. Sekawannya $4 - \sqrt6$.
2. Penyebutnya $16 -$ [[6]] $=$ [[10]].
3. Setelah dibagi, hasilnya [[4]] $- \sqrt6$.
### Satu akar
Bentuk $\dfrac{15}{\sqrt5}$ sama dengan $k\sqrt5$. Berapa nilai $k$?
jawab: 3
keliru: 15 | Penyebutnya belum dibagi. $\sqrt5 \times \sqrt5 = 5$.
keliru: 5 | 5 adalah penyebutnya, bukan hasil baginya.
bahas: $\frac{15}{\sqrt5} \times \frac{\sqrt5}{\sqrt5} = \frac{15\sqrt5}{5} = 3\sqrt5$.
:::

## Jebakan umum | Salah memilih pasangan

:::jebakan
### Dikalikan dengan dirinya sendiri
salah: $(\sqrt5 - \sqrt3)^2 = 5 - 3$
benar: $(\sqrt5 - \sqrt3)(\sqrt5 + \sqrt3) = 5 - 3$
Kalau dikuadratkan, suku tengah $-2\sqrt{15}$ masih tersisa.
### Hanya penyebut yang dikalikan
salah: $\frac{1}{\sqrt3} = \frac{1}{3}$
benar: $\frac{1}{\sqrt3} = \frac{\sqrt3}{3}$
Pembilangnya harus dikalikan bilangan yang sama.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk rasional $\dfrac{14}{\sqrt7}$ adalah …

- [ ] $\sqrt2$
- [x] $2\sqrt7$
- [ ] $7\sqrt2$
- [ ] $14\sqrt7$

Petunjuk: Kalikan atas dan bawah dengan $\sqrt7$.
Pembahasan: $\frac{14\sqrt7}{7} = 2\sqrt7$.
:::

:::cek
Sekawan dari $\sqrt{11} - 3$ adalah …

- [ ] $3 - \sqrt{11}$
- [ ] $\sqrt{11} - 3$
- [ ] $-\sqrt{11} + 3$
- [x] $\sqrt{11} + 3$

Petunjuk: Kedua sukunya sama, hanya tanda di tengahnya yang berbeda.
Pembahasan: $(\sqrt{11} - 3)(\sqrt{11} + 3) = 11 - 9 = 2$, dan akarnya hilang.
:::

:::cek
Bentuk rasional $\dfrac{9}{\sqrt{10} + 1}$ adalah …

- [x] $\sqrt{10} - 1$
- [ ] $\sqrt{10} + 1$
- [ ] $9\sqrt{10} - 9$
- [ ] $1 - \sqrt{10}$

Petunjuk: Penyebutnya menjadi $10 - 1$.
Pembahasan: $\frac{9(\sqrt{10} - 1)}{9} = \sqrt{10} - 1$.
:::
