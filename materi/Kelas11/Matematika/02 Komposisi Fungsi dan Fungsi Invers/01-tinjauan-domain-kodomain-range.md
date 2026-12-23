---
judul: Masukan yang Boleh
soal: 4
ringkas: Kalkulator bisa menolak hitungan. Setiap fungsi juga punya masukan yang harus ditolaknya.
pola: matematika
sampul: gambar/kalkulator.webp
skrip: komposisi
---

## Teka-teki | Kalkulator yang menolak

![Kalkulator bertuliskan Error di samping kertas berisi hitungan 1 dibagi 0 dan akar dari minus 4](gambar/kalkulator.webp)

Kalkulator ini tidak rusak. Kedua hitungan di kertas itu memang tidak punya hasil.

:::tebak ditolak
Kalkulator diminta menghitung $\sqrt{x - 6}$. Nilai $x$ mana yang membuatnya menolak?
- 10
- 6
- * 2
terbukti: $2 - 6 = -4$, dan tidak ada bilangan real yang kuadratnya $-4$.
meleset: Untuk 10 hasilnya 2, dan untuk 6 hasilnya 0. Yang ditolak 2, karena $2 - 6 = -4$ tidak punya akar real.
:::

## Cari polanya | Cari batasnya

:::alat masukan Masukan mana yang ditolak?
Titik hijau berarti diterima, tanda silang merah berarti ditolak.
misi: nol | Temukan satu-satunya masukan yang ditolak $\frac{6}{x - 1}$
misi: kecil | Temukan masukan terkecil yang diterima $\sqrt{x + 4}$
misi: besar | Temukan masukan terbesar yang diterima $\sqrt{6 - 2x}$
:::

Kumpulan semua masukan yang diterima disebut **domain**. Penyebab penolakannya hanya dua: pembaginya nol, atau bilangan di bawah akarnya negatif.

## Kenapa begitu | Satu masukan, satu keluaran

Fungsi memberi tepat satu keluaran untuk setiap masukan di domainnya. Di grafik, periksa dengan **uji garis tegak**: garis tegak tidak boleh memotong grafiknya lebih dari sekali.

:::svg gambar/garis-tegak.svg
Di kiri, setiap garis tegak bertemu grafiknya satu kali. Di kanan, satu masukan punya dua keluaran, jadi lingkaran bukan grafik fungsi.
:::

## Rumus dan syaratnya | Domain dan range

:::rumus Syarat masukan
$$\frac{p(x)}{q(x)} \quad \text{perlu} \quad q(x) \neq 0$$
$$\sqrt{p(x)} \quad \text{perlu} \quad p(x) \geq 0$$

Kalau satu rumus memuat keduanya, kedua syaratnya harus dipenuhi.
:::

:::svg gambar/domain-range.svg
Domain dibaca di sumbu $x$. **Range** adalah semua keluaran yang benar-benar muncul, dibaca di sumbu $y$.
:::

Ada juga **kodomain**, yaitu himpunan tempat keluarannya berada. Range selalu menjadi bagian dari kodomain, tetapi tidak harus memenuhinya.

:::info Catatan buku
Halaman 87 menyebut $\mathbb{R}$ himpunan bilangan bulat positif. Seharusnya himpunan bilangan real (riil), seperti yang tertulis satu kalimat sebelumnya.
:::

## Contoh bertahap | Syaratnya menjadi pertidaksamaan

:::bertahap
### Satu akar
Tentukan domain $f(x) = \sqrt{8 - 4x}$.
1. Isi akarnya tidak boleh negatif: $8 - 4x \geq 0$.
2. Pindahkan 8: $-4x \geq -8$.
3. Bagi dengan $-4$, dan tandanya berbalik: $x \leq 2$.
### Akar dan pembagi
Tentukan domain $f(x) = \sqrt{x - 1} + \frac{4}{x - 7}$.
1. Syarat akar: $x - 1 \geq 0$, jadi $x \geq$ [[1]].
2. Syarat pembagi: $x - 7 \neq 0$, jadi $x \neq$ [[7]].
3. Di antara 0, 4, dan 7, yang boleh hanya [[4]].
### Batasnya negatif
Berapa bilangan bulat terkecil yang diterima $f(x) = \sqrt{2x + 9}$?
jawab: -4
keliru: -5 | $2(-5) + 9 = -1$, jadi $-5$ ditolak.
keliru: -4,5 | Itu batasnya. Yang ditanya bilangan bulat terkecil.
keliru: 4 | Periksa tandanya: $2x \geq -9$.
bahas: $2x + 9 \geq 0$, jadi $x \geq -4,5$. Bilangan bulat terkecil yang memenuhi adalah $-4$.
:::

## Jebakan umum | Tanda yang tidak dibalik

:::jebakan
### Lupa membalik tanda
salah: Tandanya dibiarkan: $x \geq 5$
benar: Tandanya dibalik: $x \leq 5$
Dari $-2x \geq -10$, kedua ruas dibagi $-2$. Coba $x = 6$: hasilnya $-12$, lebih kecil dari $-10$, jadi 6 memang harus ditolak.
### Mengira akar punya dua hasil
salah: $\sqrt{9}$ hasilnya $3$ dan $-3$
benar: $\sqrt{9} = 3$
Lambang akar hanya memberi hasil yang tidak negatif. Karena itu, range $f(x) = \sqrt{x}$ adalah $y \geq 0$.
:::

## Cek | Uji pemahamanmu

:::cek
Domain $f(x) = \frac{5}{3x + 12}$ adalah …

- [ ] $x \neq 4$
- [ ] $x > -4$
- [x] $x \neq -4$
- [ ] $x \neq 0$

Petunjuk: Cari $x$ yang membuat penyebutnya nol.
Pembahasan: $3x + 12 = 0$ saat $x = -4$. Hanya bilangan itu yang ditolak, jadi domainnya $x \neq -4$.
:::

:::cek
Fungsi $f(x) = x^2 + 3$ diberi domain $-2 \leq x \leq 1$. Rangenya adalah …

- [ ] $4 \leq y \leq 7$
- [ ] $y \geq 3$
- [ ] $0 \leq y \leq 7$
- [x] $3 \leq y \leq 7$

Petunjuk: Jangan hanya menghitung kedua ujungnya. Lihat juga $x = 0$.
Pembahasan: Di ujungnya, $f(-2) = 7$ dan $f(1) = 4$. Nilai terkecilnya di tengah, $f(0) = 3$, jadi rangenya $3 \leq y \leq 7$.
:::

:::cek
Ember berisi 12 liter air bocor 3 liter setiap menit. Sisa airnya setelah $t$ menit adalah $V(t) = 12 - 3t$ liter. Domain yang masuk akal adalah …

- [x] $0 \leq t \leq 4$
- [ ] $t \geq 0$
- [ ] $0 \leq t \leq 12$
- [ ] semua bilangan real

Petunjuk: Kapan embernya kosong?
Pembahasan: Embernya kosong saat $12 - 3t = 0$, yaitu $t = 4$. Waktu juga tidak mungkin negatif, jadi $0 \leq t \leq 4$.
:::
