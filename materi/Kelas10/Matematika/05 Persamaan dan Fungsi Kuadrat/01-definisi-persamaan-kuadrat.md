---
judul: Persamaan yang Punya Kuadrat
soal: 2, 6
ringkas: Luasnya sudah ditentukan, panjang sisinya belum. Persamaan seperti ini bisa punya dua jawaban.
pola: matematika
sampul: gambar/kolam.webp
skrip: kuadrat
---

## Teka-teki | Berapa lebar kolam ini?

![Kolam ikan persegi panjang di taman, dengan ikan koi dan teratai](gambar/kolam.webp)

Sebuah kolam ikan dirancang 3 m lebih panjang daripada lebarnya. Luasnya harus tepat 28 m².

:::tebak lebar-kolam
Kalau lebarnya $x$ meter, persamaan mana yang menggambarkan kolam itu?
- $x + 3 = 28$
- * $x(x + 3) = 28$
- $2x + 3 = 28$
terbukti: Luas adalah lebar dikali panjang, dan panjangnya $x + 3$.
meleset: Luas adalah lebar dikali panjang. Panjangnya $x + 3$, jadi persamaannya $x(x + 3) = 28$.
:::

## Cari polanya | Ubah lebarnya, lihat luasnya

:::alat kolam Rancang kolamnya
Panjangnya selalu 3 m lebih dari lebarnya.
misi: sepuluh | Buat kolam seluas 10 m²
misi: duadelapan | Buat kolam seluas 28 m²
:::

Lebar 4 m memenuhi, karena $4 \times 7 = 28$. Ada satu bilangan lagi yang memenuhi hitungannya, yaitu $-7$, karena $-7 \times (-4) = 28$. Kolam tidak mungkin selebar $-7$ m, jadi jawaban itu dibuang.

## Kenapa begitu | Ada x yang dikali x

Buka kurungnya, lalu pindahkan semua ke satu ruas.

$$x(x + 3) = 28$$
$$x^2 + 3x - 28 = 0$$

Suku $x^2$ muncul karena $x$ dikalikan dengan dirinya sendiri. Di persamaan linear, $x$ hanya dikalikan dengan bilangan.

## Rumus dan syaratnya | Bentuk umumnya

:::rumus Persamaan kuadrat
$$ax^2 + bx + c = 0, \quad a \neq 0$$

Nilai $x$ yang membuat persamaannya benar disebut **akar** atau penyelesaian.
:::

Nilai $b$ dan $c$ boleh nol. Yang tidak boleh nol hanya $a$, karena tanpa $x^2$ persamaannya menjadi linear.

:::alat pilah Kuadrat atau bukan?
Rapikan dulu persamaannya di kertas, baru pilih.
misi: habis | Kelompokkan keenam persamaan
misi: bersih | Kelompokkan semuanya tanpa salah sekali pun
:::

## Contoh bertahap | Kalau tidak ada suku x

Kalau $b = 0$, sendirikan $x^2$, lalu akarkan.

:::bertahap
### Sendirikan, lalu akarkan
Selesaikan $3x^2 - 48 = 0$.
1. Pindahkan 48: $3x^2 = 48$.
2. Bagi dengan 3: $x^2 = 16$.
3. Bilangan yang kuadratnya 16 ada dua, jadi $x = 4$ atau $x = -4$.
### Akar positif dan negatif
Selesaikan $2x^2 - 98 = 0$.
1. Setelah dipindah dan dibagi 2, $x^2 =$ [[49]].
2. Akar positifnya [[7]].
3. Akar negatifnya [[-7]].
### Kuadrat di dalam kurung
Selesaikan $(x - 1)^2 = 36$. Tuliskan akar yang positif.
jawab: 7
keliru: 37 | Ruas kanan masih harus diakarkan dulu.
keliru: 6 | 6 adalah nilai $x - 1$. Tambahkan 1 di kedua ruas.
bahas: $x - 1 = 6$ atau $x - 1 = -6$, jadi $x = 7$ atau $x = -5$. Yang positif 7.
:::

## Jebakan umum | Satu akar yang hilang

:::jebakan
### Hanya menulis akar positif
salah: $x^2 = 16$, jadi $x = 4$
benar: $x = 4$ atau $x = -4$
Kuadrat dari $-4$ juga 16.
### Membagi kedua ruas dengan x
salah: $x^2 = 7x$, jadi $x = 7$
benar: $x = 0$ atau $x = 7$
Membagi dengan $x$ membuang akar 0. Pindahkan semuanya ke satu ruas dulu.
:::

## Cek | Uji pemahamanmu

:::cek
Persamaan $(x - 2)(x + 6) = 3x$ ditulis dalam bentuk umum $ax^2 + bx + c = 0$ dengan $a = 1$. Nilai $b$ adalah …

- [ ] $-12$
- [ ] 4
- [ ] 7
- [x] 1

Petunjuk: Buka kurungnya, lalu pindahkan $3x$ ke ruas kiri.
Pembahasan: Ruas kiri menjadi $x^2 + 4x - 12$. Setelah $3x$ dipindahkan, persamaannya $x^2 + x - 12 = 0$, jadi $b = 1$. Jawaban 4 muncul kalau $3x$ lupa dipindahkan.
:::

:::cek
Salah satu akar $x^2 + kx - 10 = 0$ adalah 2. Nilai $k$ adalah …

- [x] 3
- [ ] $-3$
- [ ] 5
- [ ] 7

Petunjuk: Akar membuat persamaannya benar. Masukkan $x = 2$.
Pembahasan: $4 + 2k - 10 = 0$, jadi $2k = 6$ dan $k = 3$.
:::

:::cek
Dua taplak persegi yang sama besar luasnya seluruhnya 72 dm². Panjang sisi satu taplak adalah …

- [ ] 6 dm atau $-6$ dm
- [x] 6 dm
- [ ] 18 dm
- [ ] 36 dm

Petunjuk: Misalkan sisinya $x$, lalu tulis luas dua taplak.
Pembahasan: $2x^2 = 72$, jadi $x^2 = 36$. Akar $-6$ dibuang karena panjang tidak mungkin negatif.
:::
