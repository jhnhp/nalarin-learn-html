---
judul: Merasionalkan Penyebut
soal: 10
ringkas: Membagi dengan 1,41421… itu repot. Ada cara mengganti bentuknya tanpa mengubah nilainya.
pola: matematika
sampul: gambar/buka-papan-tulis.webp
skrip: berpangkat
---
## Teka-teki | Dua pecahan, mana yang lebih mudah dihitung?

![Papan tulis berisi pecahan 1 per akar 2 dan akar 2 per 2](gambar/buka-papan-tulis.webp)

Hitung $\dfrac{1}{\sqrt2}$ tanpa kalkulator. Kamu harus membagi 1 dengan 1,41421… Sekarang hitung $\dfrac{\sqrt2}{2}$, yaitu setengah dari 1,41421… Hasilnya langsung terlihat: sekitar 0,707.

:::tanya
Ternyata keduanya bilangan yang sama. Bagaimana mengubah yang pertama menjadi yang kedua?
:::

## Cari polanya | Pilih pengalinya

:::alat pengali Kalikan 1/√2 dengan apa?
Cari pengali yang membuat penyebutnya bulat, tetapi titiknya tidak pindah.
misi: tepat | Temukan pengali yang memenuhi kedua syarat itu
misi: berubah | Temukan pengali yang malah mengubah nilainya
:::

## Kenapa begitu | Mengalikan dengan 1

![Satu per akar 2 dikalikan akar 2 per akar 2 menjadi akar 2 per 2. Keduanya ada di titik 0,707 pada garis bilangan](gambar/rasional.svg "Bentuknya berubah, nilainya tetap."){520}

$\dfrac{\sqrt2}{\sqrt2}$ nilainya 1, jadi bilangannya tidak berubah. Penyebutnya menjadi bulat karena $\sqrt2 \times \sqrt2 = 2$. Langkah ini disebut **merasionalkan penyebut**.

Untuk penyebut seperti $3 - \sqrt5$, kalikan dengan pasangannya, $3 + \sqrt5$. Hanya tanda di tengahnya yang dibalik. Akarnya hilang karena:

$$(a - b)(a + b) = a^2 - b^2$$

## Rumus dan syaratnya | Kalikan atas dan bawah

:::rumus Merasionalkan penyebut
$$\frac{a}{\sqrt{b}} = \frac{a}{\sqrt{b}} \times \frac{\sqrt{b}}{\sqrt{b}} = \frac{a\sqrt{b}}{b}$$

Berlaku untuk $b > 0$.
:::

:::contoh Penyebut dua suku
Rasionalkan penyebut $\dfrac{4}{3 - \sqrt5}$.

1. Kalikan dengan pasangannya: $\dfrac{4}{3 - \sqrt5} \times \dfrac{3 + \sqrt5}{3 + \sqrt5}$.
2. Hitung penyebutnya: $3^2 - (\sqrt5)^2 = 9 - 5 = 4$.
3. Sederhanakan: $\dfrac{4(3 + \sqrt5)}{4} = 3 + \sqrt5$.

Jawaban: $3 + \sqrt5$
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Lima belas per akar lima
Rasionalkan penyebut $\dfrac{15}{\sqrt5}$.
1. Kalikan dengan $\dfrac{\sqrt5}{\sqrt5}$: $\dfrac{15}{\sqrt5} \times \dfrac{\sqrt5}{\sqrt5} = \dfrac{15\sqrt5}{5}$.
2. Sederhanakan pecahannya: $\dfrac{15}{5} = 3$, jadi hasilnya $3\sqrt5$.
3. Periksa dengan $\sqrt5 \approx 2,236$: $15 : 2,236 \approx 6,71$ dan $3 \times 2,236 \approx 6,71$. Cocok.
### Isi langkahnya
Rasionalkan $\dfrac{12}{\sqrt6}$ menjadi $k\sqrt6$.
1. Kalikan atas dan bawah dengan $\sqrt6$. Penyebutnya menjadi [[6]]
2. Bagi 12 dengan penyebut itu, jadi $k =$ [[2]]
### Penyebut dua suku
Bentuk $\dfrac{1}{4 + \sqrt3}$ dirasionalkan. Berapa penyebutnya sekarang?
jawab: 13
keliru: 19 | Itu $16 + 3$. Rumusnya $a^2 - b^2$, jadi dikurangkan.
keliru: 7 | Kuadratkan angka 4 dulu: $4^2 = 16$.
keliru: 1 | $4^2 = 16$ dan $(\sqrt3)^2 = 3$, bukan $4 - 3$.
bahas: Pasangannya $4 - \sqrt3$. Penyebutnya $4^2 - (\sqrt3)^2 = 16 - 3 = 13$.
:::

## Jebakan umum | Pengalinya harus bernilai 1

:::jebakan
### Hanya penyebut yang dikalikan
salah: $\dfrac{15}{\sqrt5} = \dfrac{15}{5}$
benar: $\dfrac{15}{\sqrt5} = \dfrac{15\sqrt5}{5}$
Kalau pembilangnya tidak ikut dikalikan, nilainya berubah. Titiknya pindah, seperti di alat tadi.
### Tanda tidak dibalik
salah: $4 + \sqrt3$ dikalikan $4 + \sqrt3$
benar: $4 + \sqrt3$ dikalikan $4 - \sqrt3$
Kalau tandanya sama, akarnya masih tersisa di tengah.
:::

## Cek | Uji pemahamanmu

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
Pecahan $\dfrac{2}{\sqrt7 - 1}$ dikalikan dengan apa supaya penyebutnya rasional dan nilainya tetap?

- [ ] $\dfrac{\sqrt7}{\sqrt7}$
- [ ] $\dfrac{\sqrt7 - 1}{\sqrt7 - 1}$
- [x] $\dfrac{\sqrt7 + 1}{\sqrt7 + 1}$
- [ ] $\dfrac{1}{\sqrt7 + 1}$

Petunjuk: Balik tanda di tengahnya. Ingat, pengalinya harus bernilai 1.
Pembahasan: $(\sqrt7 - 1)(\sqrt7 + 1) = 7 - 1 = 6$, jadi akarnya hilang. $\dfrac{1}{\sqrt7 + 1}$ nilainya bukan 1, sehingga nilai pecahannya ikut berubah.
:::

:::cek
Bentuk rasional dari $\sqrt{\dfrac35}$ adalah …

- [ ] $\dfrac{\sqrt{15}}{3}$
- [ ] $\dfrac{\sqrt3}{5}$
- [ ] $\dfrac{3\sqrt5}{5}$
- [x] $\dfrac{\sqrt{15}}{5}$

Petunjuk: Tulis dulu sebagai $\frac{\sqrt3}{\sqrt5}$.
Pembahasan: $\frac{\sqrt3}{\sqrt5} \times \frac{\sqrt5}{\sqrt5} = \frac{\sqrt{15}}{5}$.
:::
