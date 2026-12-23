---
judul: Ruang Sampel dan Peluang
soal: 1, 2, 3, 8
ringkas: Sebelum menebak hasil lemparan, daftarkan dulu semua yang mungkin terjadi.
pola: matematika
sampul: gambar/dua-dadu.webp
skrip: peluang
---

## Teka-teki | Jumlah mana yang paling sering?

![Dadu merah bermata 5 dan dadu putih bermata 2 di atas papan permainan](gambar/dua-dadu.webp)

Dalam banyak permainan papan, kamu melempar dua dadu lalu melangkah sebanyak jumlah matanya. Jumlahnya bisa 2 sampai 12.

:::tebak jumlah
Jumlah mana yang paling sering muncul?
- 2
- 12
- * 7
- Semuanya sama sering
terbukti: Jumlah 7 punya cara paling banyak.
meleset: Jumlah 7. Ada enam pasangan mata dadu yang menghasilkannya, lebih banyak daripada jumlah lain.
:::

## Cari polanya | Tiga puluh enam pasangan

:::alat pasangan-dadu Dadu merah dan dadu putih
Angka pertama milik dadu merah.
misi: banyak | Cari jumlah yang paling banyak caranya
misi: tiga | Cari dua jumlah yang masing-masing punya tepat 3 cara
misi: enam | Hitung pasangan yang memuat angka 6
:::

## Kenapa begitu | (2, 5) berbeda dari (5, 2)

Setiap mata dadu merah bisa berpasangan dengan enam mata dadu putih, jadi ada $6 \times 6 = 36$ pasangan. Merah 2 dan putih 5 berbeda dari merah 5 dan putih 2.

Daftar semua hasil yang mungkin disebut **ruang sampel**. Sebagian dari daftar itu, misalnya "jumlahnya 4", disebut **kejadian**.

## Rumus dan syaratnya | Asalkan sama mungkin

:::rumus Peluang
$$P(A) = \frac{\text{banyak hasil yang diinginkan}}{\text{banyak semua hasil}}$$

Rumus ini berlaku kalau semua hasilnya sama mungkin. Nilainya dari 0 (mustahil) sampai 1 (pasti).
:::

:::info Isi kartu remi
Satu set berisi 52 kartu: sekop, hati, wajik, dan keriting, masing-masing 13 kartu. Hati dan wajik berwarna merah. Kartu bergambar adalah J, Q, dan K.
:::

## Contoh bertahap | Daftar, hitung, bagi

:::bertahap
### Satu dadu
Berapa peluang muncul angka lebih dari 4?
1. Ruang sampelnya 1, 2, 3, 4, 5, 6.
2. Yang lebih dari 4 adalah 5 dan 6, jadi ada 2 hasil.
3. Peluangnya $\frac{2}{6} = \frac13$.
### Dua dadu
Berapa peluang jumlah matanya 4?
1. Pasangannya (1, 3), (2, 2), dan (3, 1), jadi ada [[3]] hasil.
2. Semua pasangannya [[36]].
3. Peluangnya $\frac{3}{36}$, atau 1 dari [[12]].
### Kartu remi
Peluang terambil satu kartu 10 yang berwarna merah adalah $\frac1n$. Berapa nilai $n$?
jawab: 26
keliru: 13 | Ada empat kartu 10, tetapi yang merah hanya dua.
keliru: 52 | Kartu 10 yang merah ada dua, bukan satu.
bahas: Ada 2 kartu, yaitu 10 hati dan 10 wajik. Peluangnya $\frac{2}{52} = \frac{1}{26}$.
:::

## Jebakan umum | Menghitung yang tidak setara

:::jebakan
### Semua jumlah dianggap sama mungkin
salah: Ada 11 jumlah yang mungkin, jadi peluang jumlah 2 adalah $\frac{1}{11}$
benar: Peluangnya $\frac{1}{36}$
Jumlah 2 hanya punya satu cara, yaitu (1, 1). Jumlah 7 punya enam cara.
### Pasangan yang ditukar tidak dihitung
salah: Jumlah 3 hanya punya satu cara, 1 dan 2
benar: Ada dua cara, (1, 2) dan (2, 1)
:::

## Cek | Uji pemahamanmu

:::cek
Tiga koin dilempar bersamaan. Banyak anggota ruang sampelnya adalah …

- [ ] 3
- [ ] 6
- [x] 8
- [ ] 9

Petunjuk: Setiap koin punya dua kemungkinan.
Pembahasan: $2 \times 2 \times 2 = 8$. Angka 6 muncul kalau dijumlahkan, bukan dikalikan.
:::

:::cek
Dua dadu dilempar. Peluang jumlah matanya kurang dari 5 adalah …

- [x] $\frac16$
- [ ] $\frac19$
- [ ] $\frac{5}{36}$
- [ ] $\frac{4}{11}$

Petunjuk: Hitung cara untuk jumlah 2, 3, dan 4.
Pembahasan: Caranya $1 + 2 + 3 = 6$, jadi peluangnya $\frac{6}{36} = \frac16$.
:::

:::cek
Satu huruf dipilih acak dari kata MATEMATIKA. Peluang terpilih huruf A adalah …

- [ ] $\frac15$
- [ ] $\frac16$
- [ ] $\frac{1}{10}$
- [x] $\frac{3}{10}$

Petunjuk: Hitung semua huruf, termasuk yang sama.
Pembahasan: Ada 10 huruf, dan tiga di antaranya A. Jawaban $\frac16$ muncul kalau huruf yang sama hanya dihitung sekali.
:::
