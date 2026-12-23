---
judul: Barisan Aritmetika
soal: 1, 7
ringkas: Setiap anak tangga naik sama tinggi. Kamu tidak perlu menaikinya satu per satu untuk tahu tinggi yang keseratus.
pola: matematika
sampul: gambar/anak-tangga.webp
skrip: barisan
---

## Teka-teki | Setinggi apa anak tangga ke-20?

![Tangga dengan tujuh anak tangga berpinggiran merah yang naiknya sama tinggi](gambar/anak-tangga.webp)

Lantai anak tangga pertama setinggi 20 cm dari tanah. Setiap anak tangga berikutnya naik 18 cm.

:::tanya
Setinggi apa anak tangga ke-20 dari tanah?
:::

## Cari polanya | Berapa kali naik?

:::alat tangga Atur tangganya
Garis jingga menunjukkan tambahan di setiap langkah.
misi: empatpuluh | Mulai dari 5, buat suku ke-6 bernilai 40, lalu lihat sukunya
misi: turun | Buat barisan yang sukunya makin kecil
:::

## Kenapa begitu | Satu kali lebih sedikit

Suku pertama belum naik sama sekali. Suku kedua naik sekali, dan suku ke-20 naik **19 kali**. Jadi tingginya $20 + 19 \times 18 = 362$ cm.

## Rumus dan syaratnya | Suku ke-n

:::rumus Barisan aritmetika
$$U_n = a + (n - 1)b$$

$a$ suku pertama, dan $b$ beda, yaitu $b = U_2 - U_1$. Beda harus sama di sepanjang barisan.
:::

Kalau yang diketahui dua suku yang berjauhan, selisihnya terdiri dari beberapa beda:

$$U_9 - U_4 = 5b$$

## Contoh bertahap | Cari beda, lalu suku pertama

:::bertahap
### Langsung ke rumus
Tentukan suku ke-30 dari 9, 13, 17, 21, …
1. $a = 9$ dan $b = 13 - 9 = 4$.
2. $U_{30} = 9 + 29 \times 4 = 9 + 116$.
3. Jadi $U_{30} = 125$.
### Dua suku diketahui
Suku ke-4 adalah 17 dan suku ke-9 adalah 47. Tentukan suku ke-15.
1. Dari suku ke-4 ke suku ke-9 ada 5 beda, jadi $b = \frac{30}{5} =$ [[6]].
2. Suku pertamanya $17 - 3 \times 6 =$ [[-1]].
3. $U_{15} = -1 + 14 \times 6 =$ [[83]].
### Banyak suku
Barisan 50, 47, 44, … berakhir di 5. Ada berapa suku?
jawab: 16
keliru: 15 | 15 adalah banyak langkahnya. Suku pertamanya belum terhitung.
keliru: 45 | 45 baru selisih suku pertama dan terakhir.
bahas: $5 = 50 + (n - 1)(-3)$, jadi $n - 1 = 15$ dan $n = 16$.
:::

:::nyata
### Tahun kabisat
ikon: kalender
2024, 2028, 2032, … adalah barisan aritmetika dengan beda 4. Barisan ini terputus di tahun 2100, karena tahun abad yang tidak habis dibagi 400 bukan tahun kabisat.
:::

## Jebakan umum | Salah hitung langkah

:::jebakan
### Memakai n, bukan n − 1
salah: Suku ke-10 dari 4, 7, 10, … adalah $4 + 10 \times 3$
benar: Suku ke-10 dari 4, 7, 10, … adalah $4 + 9 \times 3$
### Beda yang terbalik
salah: 30, 26, 22, … bedanya 4
benar: 30, 26, 22, … bedanya $-4$
Beda adalah suku sesudah dikurangi suku sebelum.
:::

## Cek | Uji pemahamanmu

:::cek
Suku ke-25 dari 6, 11, 16, 21, … adalah …

- [ ] 131
- [ ] 125
- [x] 126
- [ ] 150

Petunjuk: Dari suku pertama ke suku ke-25 ada 24 langkah.
Pembahasan: $6 + 24 \times 5 = 126$.
:::

:::cek
Suku ke-5 adalah 22 dan suku ke-11 adalah 40. Bedanya adalah …

- [ ] 18
- [x] 3
- [ ] 6
- [ ] 1,8

Petunjuk: Ada $11 - 5$ langkah di antara keduanya.
Pembahasan: $\frac{40 - 22}{6} = 3$.
:::

:::cek
Rumus suku ke-$n$ dari 12, 9, 6, 3, … adalah …

- [ ] $U_n = 3n + 9$
- [ ] $U_n = 12 - 3n$
- [ ] $U_n = 9 - 3n$
- [x] $U_n = 15 - 3n$

Petunjuk: Mulai dari $12 + (n - 1)(-3)$, lalu uraikan.
Pembahasan: $12 - 3n + 3 = 15 - 3n$. Uji: $n = 1$ menghasilkan 12.
:::
