---
judul: Memilih yang Terbaik
soal: 11, 17, 18
ringkas: Papan dan waktunya terbatas, tetapi untungnya ingin sebesar mungkin. Jawabannya selalu ada di pojok.
pola: matematika
sampul: gambar/bengkel.webp
skrip: sistem-linear
---

## Teka-teki | Mobil atau robot?

![Mobil dan robot mainan dari kayu di meja bengkel, dengan papan dan kaleng cat](gambar/bengkel.webp)

Hari ini ada 16 papan dan 24 jam kerja. Satu robot untungnya Rp30.000, satu mobil Rp20.000.

| | Papan | Jam kerja |
|---|:--:|:--:|
| Mobil | 1 | 3 |
| Robot | 2 | 2 |

:::tebak terbaik
Rencana mana yang untungnya paling besar?
- Robot saja, karena untungnya lebih besar
- Mobil saja, karena papannya hemat
- * Campuran keduanya
terbukti: Campuran memakai papan dan waktu sampai habis.
meleset: Campuran. Robot saja menghabiskan papan, tetapi menyisakan waktu. Mobil saja sebaliknya.
:::

## Cari polanya | Susun rencana kerjanya

:::alat bengkel Rencana hari ini
Garis ungu memuat semua rencana yang untungnya sama.
misi: dua | Dapatkan Rp200.000 dengan dua rencana berbeda
misi: kurang | Buat rencana yang papannya cukup, tetapi jamnya kurang
misi: maks | Dapatkan keuntungan terbesar
:::

Makin besar untungnya, makin jauh garis ungu dari titik asal.

## Kenapa begitu | Pojoklah yang terakhir disentuh

Tepi daerahnya lurus, dan garis untungnya juga lurus. Saat digeser menjauh, yang terakhir disentuhnya pasti titik pojok, atau satu sisi penuh.

## Rumus dan syaratnya | Kendala dan tujuannya

Batas bahan dan waktu disebut **kendala**. Yang ingin dibuat sebesar atau sekecil mungkin disebut **fungsi tujuan**.

:::rumus Model bengkel mainan
$$x + 2y \leq 16$$
$$3x + 2y \leq 24$$
$$x \geq 0, \quad y \geq 0$$
$$f(x, y) = 20x + 30y$$
:::

Buat tabelnya dulu. Setiap **bahan** menjadi satu pertidaksamaan, bukan setiap barang. "Tersedia" atau "paling banyak" berarti $\leq$, dan "paling sedikit" berarti $\geq$.

## Contoh bertahap | Uji semua pojoknya

:::bertahap
### Keuntungan terbesar
Tentukan keuntungan terbesar bengkel itu.
1. Kurangkan kedua garis: $2x = 8$, jadi $x = 4$ dan $y = 6$.
2. Titik pojoknya $(0, 0)$, $(8, 0)$, $(4, 6)$, dan $(0, 8)$.
3. Nilai $f$ berturut-turut 0, 160, 260, dan 240.
4. Terbesar 260, jadi untungnya Rp260.000 dengan 4 mobil dan 6 robot.
### Kalau untung mobil naik
Untung satu mobil naik menjadi Rp50.000, dan robot tetap Rp30.000. Jadi $f = 50x + 30y$.
1. Di $(8, 0)$ nilainya [[400]].
2. Di $(4, 6)$ nilainya [[380]].
3. Di $(0, 8)$ nilainya [[240]].
4. Sekarang yang terbaik membuat [[8]] mobil saja.
### Bahannya dihabiskan
Satu meja kecil butuh 1 lembar kayu dan 2 jam. Satu lemari butuh 3 lembar dan 1 jam. Ada 24 lembar kayu dan 18 jam, dan semuanya dihabiskan. Berapa meja yang dibuat?
jawab: 6
keliru: 9 | Itu kalau semua waktunya untuk meja. Kayunya akan bersisa.
keliru: 24 | Kedua persamaan harus dipenuhi bersama.
bahas: $x + 3y = 24$ dan $2x + y = 18$. Dari yang kedua $y = 18 - 2x$, jadi $x + 54 - 6x = 24$ dan $x = 6$. Lemarinya juga 6.
:::

## Jebakan umum | Membaca tabel

:::jebakan
### Mencampur kedua bahan
salah: Papan dan jam sebuah mobil ditulis dalam satu pertidaksamaan
benar: Papan: $x + 2y \leq 16$. Jam: $3x + 2y \leq 24$
Baca tabelnya per kolom bahan.
### Hanya mencoba perpotongannya
salah: Titik potong kedua garis pasti yang terbaik
benar: Bandingkan nilai $f$ di semua titik pojok
### Lupa bahwa barang tidak bisa negatif
salah: Modelnya cukup dua pertidaksamaan
benar: Tambahkan $x \geq 0$ dan $y \geq 0$
:::

## Cek | Uji pemahamanmu

:::cek
Satu kaus butuh 2 m kain dan 1 jam kerja. Satu jaket butuh 3 m kain dan 2 jam. Tersedia 36 m kain dan 22 jam. Untuk $x$ kaus dan $y$ jaket, kendalanya selain $x \geq 0$ dan $y \geq 0$ adalah …

- [ ] $2x + y \leq 36$ dan $3x + 2y \leq 22$
- [ ] $2x + 3y \geq 36$ dan $x + 2y \geq 22$
- [ ] $x + 2y \leq 36$ dan $2x + 3y \leq 22$
- [x] $2x + 3y \leq 36$ dan $x + 2y \leq 22$

Petunjuk: Tulis dulu satu pertidaksamaan khusus untuk kain.
Pembahasan: Kain: $2x + 3y \leq 36$. Jam: $x + 2y \leq 22$. Pilihan pertama mencampur kain dan jam dalam satu ruas.
:::

:::cek
Titik pojok sebuah daerah adalah $(0, 0)$, $(6, 0)$, $(4, 4)$, dan $(0, 6)$. Nilai terbesar $f = 5x + 4y$ adalah …

- [x] 36
- [ ] 30
- [ ] 24
- [ ] 54

Petunjuk: Hitung $f$ di setiap pojok.
Pembahasan: Nilainya 0, 30, 36, dan 24. Angka 54 berasal dari $(6, 6)$, dan titik itu tidak ada di daerahnya.
:::

:::cek
Semua kursi dan kain terpakai habis kalau $x + y = 12$ dan $3x + y = 26$. Nilai $y$ adalah …

- [ ] 7
- [x] 5
- [ ] 6
- [ ] 12

Petunjuk: Kurangkan kedua persamaan.
Pembahasan: $2x = 14$, jadi $x = 7$ dan $y = 5$. Angka 7 adalah nilai $x$.
:::
