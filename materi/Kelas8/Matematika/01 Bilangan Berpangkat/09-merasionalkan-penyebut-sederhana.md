---
judul: Merasionalkan Penyebut
soal: 10
---
Coba hitung $\dfrac{1}{\sqrt2}$ tanpa kalkulator. Kamu harus membagi 1 dengan 1,41421… Repot, bukan? Sekarang hitung $\dfrac{\sqrt2}{2}$, yaitu setengah dari 1,41421… Hasilnya langsung terlihat: sekitar 0,707.

Ternyata keduanya bilangan yang sama.

![Satu per akar 2 dikalikan akar 2 per akar 2 menjadi akar 2 per 2. Keduanya ada di titik 0,707 pada garis bilangan](gambar/rasional.svg "Bentuknya berubah, nilainya tetap."){520}

Caranya, kalikan dengan $\dfrac{\sqrt2}{\sqrt2}$. Nilainya 1, jadi bilangannya tidak berubah. Yang berubah hanya penyebutnya, karena $\sqrt2 \times \sqrt2 = 2$.

Langkah ini disebut **merasionalkan penyebut**: penyebut yang berupa akar diubah menjadi bilangan rasional.

:::rumus Penyebut satu akar
$$\frac{a}{\sqrt{b}} = \frac{a}{\sqrt{b}} \times \frac{\sqrt{b}}{\sqrt{b}} = \frac{a\sqrt{b}}{b}$$
:::

:::contoh
Rasionalkan penyebut $\dfrac{15}{\sqrt5}$.

1. Kalikan dengan $\dfrac{\sqrt5}{\sqrt5}$: $\dfrac{15}{\sqrt5} \times \dfrac{\sqrt5}{\sqrt5} = \dfrac{15\sqrt5}{5}$.
2. Sederhanakan pecahannya: $\dfrac{15}{5} = 3$, jadi hasilnya $3\sqrt5$.
3. Periksa dengan $\sqrt5 \approx 2,236$: $15 : 2,236 \approx 6,71$ dan $3 \times 2,236 \approx 6,71$. Cocok.

Jawaban: $3\sqrt5$
:::

## Kalau penyebutnya dua suku

Untuk penyebut seperti $3 - \sqrt5$, kalikan dengan pasangannya, yaitu $3 + \sqrt5$. Hanya tanda di tengahnya yang dibalik. Akarnya hilang karena

$$(a - b)(a + b) = a^2 - b^2$$

:::contoh
Rasionalkan penyebut $\dfrac{4}{3 - \sqrt5}$.

1. Kalikan dengan pasangannya: $\dfrac{4}{3 - \sqrt5} \times \dfrac{3 + \sqrt5}{3 + \sqrt5}$.
2. Hitung penyebutnya: $3^2 - (\sqrt5)^2 = 9 - 5 = 4$.
3. Sederhanakan: $\dfrac{4(3 + \sqrt5)}{4} = 3 + \sqrt5$.

Jawaban: $3 + \sqrt5$
:::

:::cek
Bentuk rasional dari $\dfrac{14}{\sqrt7}$ adalah …

- [ ] $\sqrt2$
- [x] $2\sqrt7$
- [ ] $7\sqrt2$
- [ ] $14\sqrt7$

Petunjuk: Kalikan dengan $\dfrac{\sqrt7}{\sqrt7}$, lalu sederhanakan pecahannya.
Pembahasan: $\dfrac{14\sqrt7}{7} = 2\sqrt7$. $14\sqrt7$ muncul kalau lupa membagi dengan 7, dan $\sqrt2$ kalau 14 langsung dibagi 7 di dalam akar.
:::

:::cek
Untuk merasionalkan penyebut $\dfrac{1}{4 + \sqrt3}$, pecahan itu dikalikan dengan …

- [ ] $\dfrac{\sqrt3}{\sqrt3}$
- [ ] $\dfrac{4 + \sqrt3}{4 + \sqrt3}$
- [x] $\dfrac{4 - \sqrt3}{4 - \sqrt3}$
- [ ] $\dfrac{1}{4 - \sqrt3}$

Petunjuk: Balik tanda di tengahnya. Ingat, pengalinya harus bernilai 1.
Pembahasan: $(4 + \sqrt3)(4 - \sqrt3) = 16 - 3 = 13$, jadi akarnya hilang. $\dfrac{1}{4 - \sqrt3}$ nilainya bukan 1, sehingga nilai pecahannya ikut berubah.
:::
