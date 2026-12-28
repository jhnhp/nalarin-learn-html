---
judul: Dua Mesin Berurutan
soal: 2, 7 | 3, 8 | 3
ringkas: Keluaran mesin pertama langsung masuk ke mesin kedua. Kalau urutannya ditukar, hasilnya bisa berbeda.
pola: matematika
sampul: gambar/dua-mesin.webp
skrip: komposisi
---

## Teka-teki | Cat dulu atau bungkus dulu?

![Kubus putih masuk ke mesin cat biru, lalu ke mesin bungkus, dan keluar sebagai kado](gambar/dua-mesin.webp)

Kubus dicat biru, lalu dibungkus. Kalau kedua mesinnya ditukar, yang tercat malah bungkusnya.

:::tebak urutan-mesin
Mesin $g$ menambah 5, dan mesin $f$ mengalikan 2. Angka 4 melewati keduanya. Urutan mana yang hasilnya lebih besar?
- $f$ dulu
- * $g$ dulu
- Sama saja
terbukti: Kalau $g$ dulu, 4 menjadi 9, lalu 18. Kalau $f$ dulu, 4 menjadi 8, lalu 13.
meleset: Kalau $g$ dulu, 4 menjadi 9, lalu 18. Kalau $f$ dulu, 4 menjadi 8, lalu 13. Yang ditambahkan lebih awal ikut dikalikan 2.
:::

## Cari polanya | Jalankan mesinnya

:::alat dua-mesin Sambungkan dua mesin
Mesin biru $g$, mesin jingga $f$. Geser masukannya, lalu tukar urutannya.
misi: enambelas | Dengan $f(x) = 2x$, buat keluaran 16
misi: tujuh | Dengan $f(x) = x^2$, buat keluaran 7
misi: sama | Dengan $f(x) = x^2$, cari masukan yang hasilnya sama walau urutannya ditukar
:::

Kedua urutan hampir selalu memberi hasil yang berbeda. Satu masukan yang kebetulan sama tidak membuat kedua fungsinya sama.

## Kenapa begitu | Dimasukkan utuh

Masukan mesin kedua bukan lagi $x$, melainkan seluruh $g(x)$. Jadi setiap $x$ di rumus $f$ diganti $g(x)$, lengkap dengan kurungnya.

$$f(g(x)) = 2(x + 5) = 2x + 10$$
$$g(f(x)) = 2x + 5$$

:::svg gambar/rantai-komposisi.svg
$g$ membawa $x$ ke $g(x)$, lalu $f$ membawanya ke $f(g(x))$. Komposisi $f \circ g$ menempuh keduanya sekaligus.
:::

## Rumus dan syaratnya | Mulai dari yang dekat dengan x

:::rumus Komposisi fungsi
$$(f \circ g)(x) = f(g(x))$$
$$(g \circ f)(x) = g(f(x))$$

$f \circ g$ dibaca "f komposisi g" atau "f bundaran g". Yang dikerjakan lebih dulu adalah fungsi yang paling dekat dengan $x$, yaitu yang kanan.
:::

## Contoh bertahap | Angkanya, rumusnya, lalu tabelnya

:::bertahap
### Mencari nilainya
Diketahui $f(x) = 4x - 1$ dan $g(x) = x^2 + 5$. Tentukan $(f \circ g)(3)$.
1. Kerjakan $g$ dulu: $g(3) = 9 + 5 = 14$.
2. Masukkan 14 ke $f$: $f(14) = 56 - 1 = 55$.
3. Jadi $(f \circ g)(3) = 55$.
### Mencari rumusnya
Dengan kedua fungsi tadi, tentukan $(g \circ f)(x)$.
1. Masukkan $4x - 1$ ke $g$: $(4x - 1)^2 +$ [[5]].
2. Buka kuadratnya. Koefisien $x$-nya [[-8]].
3. Konstantanya $1 + 5 =$ [[6]], jadi $(g \circ f)(x) = 16x^2 - 8x + 6$.
### Dari daftar nilai
Diketahui $g(1) = 4$, $g(2) = 5$, $f(4) = 7$, dan $f(5) = 1$. Berapa $(f \circ g)(2)$?
jawab: 1
keliru: 5 | 5 baru keluaran $g$. Masukkan lagi ke $f$.
keliru: 7 | 7 adalah $(f \circ g)(1)$. Mulailah dari $g(2)$.
bahas: $g(2) = 5$, lalu $f(5) = 1$.
:::

## Jebakan umum | Terbalik, atau tidak utuh

:::jebakan
### Mengerjakan yang kiri dulu
salah: $(f \circ g)(3)$ dimulai dari $f(3)$
benar: Dimulai dari $g(3)$
Tulisan $f(g(3))$ dibuka dari kurung yang paling dalam.
### Kurungnya hilang
salah: $f(x) = x^2$ dan $g(x) = x + 3$, jadi $f(g(x)) = x^2 + 3$
benar: $f(g(x)) = (x + 3)^2$
Yang dikuadratkan seluruh $x + 3$. Bentuk $x^2 + 3$ adalah $g(f(x))$.
:::

## Cek | Uji pemahamanmu

:::cek
Diketahui $f(x) = 5 - 2x$ dan $g(x) = x^2 - 1$. Nilai $(f \circ g)(2)$ adalah …

- [ ] 0
- [ ] 3
- [ ] 11
- [x] $-1$

Petunjuk: Hitung $g(2)$ dulu.
Pembahasan: $g(2) = 4 - 1 = 3$, lalu $f(3) = 5 - 6 = -1$. Jawaban 0 adalah $(g \circ f)(2)$.
:::

:::cek
Diketahui $f(x) = x^2 + x$ dan $g(x) = 3x$. Rumus $(f \circ g)(x)$ adalah …

- [ ] $3x^2 + 3x$
- [x] $9x^2 + 3x$
- [ ] $9x^2 + x$
- [ ] $3x^3 + 3x^2$

Petunjuk: Ganti setiap $x$ di rumus $f$ dengan $3x$.
Pembahasan: $(3x)^2 + 3x = 9x^2 + 3x$. Bentuk $3x^2 + 3x$ adalah $(g \circ f)(x)$.
:::

:::svg gambar/baca-grafik.svg
Garis biru adalah grafik $g$, dan parabola jingga adalah grafik $f$.
:::

:::cek
Dari grafik di atas, nilai $(f \circ g)(1)$ adalah …

- [ ] 0
- [ ] 4
- [x] 2
- [ ] 3

Petunjuk: Baca $g(1)$ di garis biru. Angka itu menjadi masukan untuk parabola jingga.
Pembahasan: Di garis biru, $g(1) = 3$. Di parabola jingga, $f(3) = 2$. Jawaban 4 adalah $(g \circ f)(1)$.
:::
