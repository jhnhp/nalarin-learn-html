---
judul: Paling Sedikit Satu
soal: 15, 16, 18
ringkas: Peluang gagal terus lebih mudah dihitung daripada peluang berhasil paling sedikit sekali.
pola: matematika
sampul: gambar/empat-dadu.webp
skrip: peluang
---

## Teka-teki | Empat dadu, satu angka 6

![Empat dadu yang baru dituang dari gelas kulit; dadu merah menunjukkan angka 6](gambar/empat-dadu.webp)

Empat dadu dilempar bersamaan. Kamu menang kalau ada angka 6, satu atau lebih.

:::tebak empat-dadu
Mana yang lebih mungkin?
- * Menang
- Kalah
- Sama saja
terbukti: Peluang menangnya kira-kira 0,52, sedikit lebih dari separuh.
meleset: Menang, walaupun hanya sedikit. Peluangnya kira-kira 0,52.
:::

## Cari polanya | Tambah lemparannya

:::alat enam Angka 6 yang ditunggu
Garis hijau putus-putus menunjukkan 0,5.
misi: setengah | Cari banyak lemparan paling sedikit yang peluangnya lebih dari 0,5
misi: sembilan | Cari banyak lemparan paling sedikit yang peluangnya lebih dari 0,9
:::

Peluangnya terus mendekati 1, tetapi tidak pernah tepat 1. Angka 6 tidak pernah dijamin muncul.

## Kenapa begitu | Satu cara untuk gagal

"Paling sedikit satu" mencakup satu, dua, tiga, atau empat angka 6. Menghitung semuanya panjang. Kebalikannya hanya satu keadaan: tidak ada angka 6 sama sekali.

## Rumus dan syaratnya | Lewat kebalikannya

:::rumus Paling sedikit satu
$$P(\text{paling sedikit satu}) = 1 - P(\text{tidak ada sama sekali})$$
:::

Kalau setiap percobaan saling bebas, peluang tidak ada sama sekali adalah hasil kali semua peluang gagalnya.

:::rumus Berhasil pertama kali di percobaan ke-n
$$P = \underbrace{P(\text{gagal}) \times \dots \times P(\text{gagal})}_{n - 1 \text{ kali}} \times P(\text{berhasil})$$
:::

## Contoh bertahap | Gagal dulu, baru dikurangi

:::bertahap
### Empat dadu
Berapa peluang muncul paling sedikit satu angka 6?
1. Peluang satu dadu tidak 6 adalah $\frac56$.
2. Keempatnya tidak 6: $\left(\frac56\right)^4 = \frac{625}{1296}$.
3. Kebalikannya $1 - \frac{625}{1296} = \frac{671}{1296} \approx 0,52$.
### Tiga koin
Tiga koin dilempar. Berapa peluang muncul paling sedikit satu gambar?
1. Tidak ada gambar berarti ketiganya angka: 1 dari [[8]].
2. Kebalikannya $1 - \frac18$, yaitu [[7]] dari 8.
### Dua tembakan
Peluang satu tembakan masuk 0,6. Seorang pemain menembak dua kali. Berapa peluang paling sedikit satu masuk?
jawab: 0,84
keliru: 1,2 | Peluang tidak pernah lebih dari 1. Hitung dulu peluang keduanya gagal.
keliru: 0,36 | Itu peluang keduanya masuk.
bahas: Keduanya gagal $0,4 \times 0,4 = 0,16$, jadi $1 - 0,16 = 0,84$.
:::

:::contoh Baru berhasil di lemparan ketiga
Sebuah dadu dilempar berulang kali. Berapa peluang angka 6 pertama kali muncul di lemparan ketiga?

1. Dua lemparan pertama gagal: $\frac56 \times \frac56$.
2. Lemparan ketiga berhasil: $\frac16$.
3. Kalikan semuanya: $\frac56 \times \frac56 \times \frac16 = \frac{25}{216}$.

Jawaban: $\frac{25}{216}$, kira-kira 0,12
:::

## Jebakan umum | Menjumlahkan peluang berhasil

:::jebakan
### Peluang dikali banyak percobaan
salah: Empat dadu, jadi peluangnya $\frac46$
benar: Peluangnya $1 - \left(\frac56\right)^4 \approx 0,52$
Kalau caranya dijumlahkan, enam dadu akan pasti menang, padahal tidak.
### Lawan yang salah
salah: Lawan dari "paling sedikit satu" adalah "tepat satu"
benar: Lawannya "tidak ada sama sekali"
:::

## Cek | Uji pemahamanmu

:::cek
Peluang sebuah alarm berbunyi saat ada asap 0,9. Dua alarm dipasang dan bekerja sendiri-sendiri. Peluang paling sedikit satu berbunyi adalah …

- [ ] 0,81
- [ ] 0,9
- [ ] 1,8
- [x] 0,99

Petunjuk: Hitung peluang keduanya gagal.
Pembahasan: $1 - 0,1 \times 0,1 = 0,99$. Angka 0,81 adalah peluang keduanya berbunyi.
:::

:::cek
Dua dadu dilempar. Peluang muncul paling sedikit satu angka ganjil adalah …

- [ ] $\frac14$
- [x] $\frac34$
- [ ] $\frac12$
- [ ] 1

Petunjuk: Kebalikannya: kedua dadu genap.
Pembahasan: $1 - \frac12 \times \frac12 = \frac34$.
:::

:::cek
Peluang seorang pemanah mengenai pusat 0,2. Peluang ia baru berhasil pada tembakan kedua adalah …

- [x] 0,16
- [ ] 0,04
- [ ] 0,36
- [ ] 0,4

Petunjuk: Tembakan pertama gagal, tembakan kedua berhasil.
Pembahasan: $0,8 \times 0,2 = 0,16$. Angka 0,36 adalah peluang paling sedikit satu dari dua tembakan.
:::
