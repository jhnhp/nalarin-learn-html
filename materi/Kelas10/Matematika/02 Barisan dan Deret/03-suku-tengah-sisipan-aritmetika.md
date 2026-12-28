---
judul: Tiga Suku Berurutan
soal: 16
ringkas: Pindahkan buku dari tumpukan tinggi ke tumpukan rendah sampai rata. Tinggi ratanya adalah suku yang hilang di tengah.
pola: matematika
sampul: gambar/tumpukan-buku.webp
skrip: barisan
---

## Teka-teki | Tumpukan yang hilang

![Tumpukan 4 buku di kiri, tempat kosong bertanda tanya di tengah, dan tumpukan 10 buku di kanan](gambar/tumpukan-buku.webp)

Ketiga tumpukan ini seharusnya naik dengan beda yang sama.

:::tanya
Berapa buku yang harus ada di tengah?
:::

## Cari polanya | Ratakan keduanya

:::alat tengah Pindahkan baloknya
Garis putus-putus adalah tinggi suku tengahnya.
misi: rata | Ratakan tumpukan 4 dan 10
misi: duabelas | Atur dua suku yang berbeda dengan suku tengah 12
misi: koma | Temukan suku tengah yang tidak bulat
:::

## Kenapa begitu | Bedanya saling menghapus

Kalau suku tengahnya $m$, tetangganya $m - b$ dan $m + b$. Jumlah kedua tetangga adalah $2m$, karena $-b$ dan $+b$ hilang. Jadi suku tengah selalu **rata-rata** kedua tetangganya.

## Rumus dan syaratnya | Tengah dan sisipan

:::rumus Suku tengah
$$U_t = \frac{U_1 + U_n}{2}$$

Berlaku untuk barisan aritmetika yang banyak sukunya ganjil.
:::

**Menyisipkan** $k$ bilangan di antara dua suku berarti membagi jaraknya menjadi $k + 1$ langkah.

## Contoh bertahap | Misalkan dari tengah

Untuk tiga bilangan aritmetika, misalkan $m - b$, $m$, dan $m + b$. Jumlahnya langsung $3m$.

:::alat tiga Tiga bilangan berjumlah 36
Suku tengahnya pasti 12. Ubah bedanya.
misi: cari | Temukan beda yang hasil kalinya 1.428
:::

:::bertahap
### Jumlah dan hasil kali
Tiga bilangan aritmetika berjumlah 27, dan hasil kalinya 585. Tentukan ketiganya.
1. $3m = 27$, jadi suku tengahnya 9.
2. $9(9 - b)(9 + b) = 585$, jadi $81 - b^2 = 65$.
3. $b^2 = 16$, jadi $b = 4$. Bilangannya 5, 9, dan 13.
### Menyisipkan
Sisipkan tiga bilangan di antara 5 dan 29.
1. Tiga sisipan membuat [[4]] langkah.
2. Bedanya $\frac{29 - 5}{4} =$ [[6]].
3. Bilangannya 11, [[17]], dan 23.
### Yang belum diketahui
Bilangan $x$, $x + 7$, dan 26 membentuk barisan aritmetika. Berapa nilai $x$?
jawab: 12
keliru: 19 | 19 adalah suku tengahnya, $x + 7$.
keliru: 7 | 7 adalah bedanya.
bahas: Bedanya 7, jadi suku ketiga $x + 14 = 26$ dan $x = 12$.
:::

## Jebakan umum | Berapa langkahnya?

:::jebakan
### Banyak sisipan dikira banyak langkah
salah: 4 sisipan di antara 3 dan 23, jadi $b = \frac{20}{4}$
benar: 4 sisipan di antara 3 dan 23, jadi $b = \frac{20}{5}$
### Suku tengah dari banyak suku genap
salah: 2, 5, 8, 11 punya suku tengah 6,5
benar: 2, 5, 8, 11 tidak punya suku tengah
Rata-ratanya 6,5, tetapi bilangan itu tidak ada di barisannya.
:::

## Cek | Uji pemahamanmu

:::cek
Suku tengah dari barisan 8, …, 50 yang terdiri dari 7 suku adalah …

- [x] 29
- [ ] 21
- [ ] 25
- [ ] 58

Petunjuk: Rata-ratakan suku pertama dan suku terakhir.
Pembahasan: $\frac{8 + 50}{2} = 29$, yaitu suku ke-4.
:::

:::cek
Tiga bilangan aritmetika berjumlah 45, dan yang terbesar 22. Yang terkecil adalah …

- [ ] 15
- [ ] 7
- [x] 8
- [ ] 1

Petunjuk: Suku tengahnya sepertiga dari jumlahnya.
Pembahasan: Suku tengahnya 15, jadi bedanya 7 dan yang terkecil $15 - 7 = 8$.
:::

:::cek
Lima bilangan disisipkan di antara 10 dan 34. Bedanya adalah …

- [ ] 4,8
- [x] 4
- [ ] 6
- [ ] 24

Petunjuk: Lima sisipan membuat enam langkah.
Pembahasan: $\frac{34 - 10}{6} = 4$.
:::
