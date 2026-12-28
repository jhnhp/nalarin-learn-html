---
judul: Urutan Transformasi
soal: 10, 13, 14, 15 | 8, 12, 13, 14, 15 | 10, 11, 12, 13, 15
ringkas: Kado yang dibungkus dulu lalu diberi pita berbeda dari kado yang diberi pita dulu. Pada grafik, urutan kadang juga mengubah hasilnya.
pola: matematika
sampul: gambar/kado.webp
skrip: transformasi
---

## Teka-teki | Kertas dulu atau pita dulu?

![Dua kado dengan kertas yang sama; pita kado kiri tampak di luar, pita kado kanan tertutup kertas](gambar/kado.webp)

Langkahnya sama: membungkus dan memasang pita. Urutannya berbeda, jadi hasilnya berbeda.

:::tebak urutan
Sebuah titik digeser 3 ke atas, lalu diregangkan vertikal dengan faktor 2. Kalau tinggi awalnya 1, berapa tingginya sekarang?
- 5
- 6
- 7
- * 8
terbukti: $1 + 3 = 4$, lalu $2 \times 4 = 8$.
meleset: Kerjakan berurutan: $1 + 3 = 4$, lalu $2 \times 4 = 8$. Hasil 5 didapat kalau diregangkan dulu, baru digeser.
:::

## Cari polanya | Rakit urutannya

:::alat urutan Mesin transformasi
Mulai dari $y = x^2$. Pilih langkahnya satu per satu sampai grafiknya menimpa garis hijau.
misi: satu | Buat $y = 2x^2 + 6$ dalam dua langkah
misi: dua | Buat $y = -x^2 + 3$
misi: tiga | Buat $y = (2x - 2)^2$
:::

## Kenapa begitu | Kapan urutan berpengaruh

:::svg gambar/urutan.svg
Kalau digeser dulu, hasil gesernya ikut diregangkan.
:::

Dua langkah yang sama-sama mengubah $y$ bisa saling memengaruhi. Begitu juga dua langkah yang sama-sama mengubah $x$. Langkah pada $x$ dan langkah pada $y$ boleh ditukar.

## Rumus dan syaratnya | Urutan yang selalu aman

:::rumus Semua transformasi sekaligus
$$y = a \cdot f(b(x - h)) + k$$

1. Regangkan dan cerminkan dulu dengan $a$ dan $b$.
2. Baru geser $h$ satuan ke kanan dan $k$ satuan ke atas.

Titik $(p, q)$ pindah ke $\left(\frac{p}{b} + h, aq + k\right)$.
:::

Keluarkan dulu bilangan di depan $x$: $f(3x - 12) = f(3(x - 4))$. Jadi geserannya 4, bukan 12. Kalau $b$ negatif, grafiknya juga dicerminkan terhadap sumbu $y$.

## Contoh bertahap | Pisahkan x dan y

:::bertahap
### Ikuti satu titik
Titik $(6, -1)$ terletak pada grafik $y = f(x)$. Di mana letaknya pada $y = -3f(2x - 8) + 5$?
1. Keluarkan 2: $2x - 8 = 2(x - 4)$, jadi $b = 2$ dan $h = 4$.
2. Horizontal: $\frac62 + 4 = 7$.
3. Vertikal: $-3 \times (-1) + 5 = 8$.
4. Titiknya pindah ke $(7, 8)$.
### Baca langkahnya
Bagaimana mendapatkan $y = -\frac12(x + 3)^2 + 4$ dari $y = x^2$?
1. Mampatkan vertikal dengan faktor [[1/2|0,5]], lalu cerminkan terhadap sumbu [[x]].
2. Geser 3 satuan ke [[kiri|ke kiri]] dan 4 satuan ke [[atas|ke atas]].
3. Puncaknya di $x = -3$ dengan tinggi [[4]]. Grafiknya terbuka ke [[bawah|ke bawah]].
### Cari asimtotnya
Asimtot datar grafik $y = -2 \cdot 4^{x + 3} + 7$ adalah garis $y = n$. Berapa nilai $n$?
jawab: 7
keliru: 0 | Itu asimtot $4^x$, sebelum digeser ke atas.
keliru: -2 | Faktor $-2$ tidak memindahkan asimtot, karena $-2 \times 0 = 0$.
keliru: 5 | Bagian eksponennya mendekati 0, bukan 1.
bahas: Asimtot $4^x$ adalah $y = 0$. Yang memindahkannya hanya geseran 7 ke atas, jadi $n = 7$.
:::

:::info Catatan buku
Di halaman 173 nomor 5, "$y + 3^x + 1$" seharusnya $y = 3^x + 1$. Di halaman 174 nomor 8b dan 8c, $f(2x)$ yang pertama seharusnya $f(2x - 6)$.
:::

## Jebakan umum | Dibaca terlalu cepat

:::jebakan
### Bilangan di depan x belum dikeluarkan
salah: $f(2x - 10)$ berarti dimampatkan, lalu digeser 10 ke kanan
benar: $f(2x - 10) = f(2(x - 5))$ berarti dimampatkan, lalu digeser 5 ke kanan
### Urutannya dianggap bebas
salah: $x^2$ digeser 1 ke atas, lalu diregangkan 5 kali, menjadi $5x^2 + 1$
benar: $x^2$ digeser 1 ke atas, lalu diregangkan 5 kali, menjadi $5x^2 + 5$
Yang diregangkan adalah seluruh $x^2 + 1$.
:::

## Cek | Uji pemahamanmu

:::cek
Titik $(-1, 4)$ terletak pada grafik $y = f(x)$. Pada grafik $y = 2f(x + 3) - 5$, titik itu pindah ke …

- [x] $(-4, 3)$
- [ ] $(2, 3)$
- [ ] $(-4, -2)$
- [ ] $(-4, 13)$

Petunjuk: Hitung $x$ dan $y$ sendiri-sendiri.
Pembahasan: $x = -1 - 3 = -4$ dan $y = 2 \times 4 - 5 = 3$. Pilihan $(-4, -2)$ didapat kalau digeser dulu, baru diregangkan.
:::

:::cek
Grafik $y = \sqrt{-x} + 2$ didapat dari $y = \sqrt{x}$ dengan …

- [ ] mencerminkan terhadap sumbu $x$, lalu menggeser 2 ke atas
- [ ] menggeser 2 ke kiri, lalu mencerminkan terhadap sumbu $x$
- [x] mencerminkan terhadap sumbu $y$, lalu menggeser 2 ke atas
- [ ] mencerminkan terhadap sumbu $y$, lalu menggeser 2 ke kanan

Petunjuk: Tanda minusnya di dalam akar, dan angka 2 di luar.
Pembahasan: Minus di dalam akar mengubah $x$ menjadi $-x$, yaitu pencerminan terhadap sumbu $y$. Angka 2 di luar menaikkan grafiknya.
:::

:::cek
Daerah hasil $y = -3|x + 1| + 6$ adalah …

- [ ] $y \ge 6$
- [ ] $y \ge -3$
- [ ] $y \le -1$
- [x] $y \le 6$

Petunjuk: Grafiknya V terbalik. Di mana sudutnya?
Pembahasan: Sudutnya di $(-1, 6)$ dan grafiknya terbuka ke bawah, jadi 6 adalah nilai terbesarnya.
:::
