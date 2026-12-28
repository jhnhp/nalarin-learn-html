---
judul: Faktor dan Bilangan Prima
soal: 5
ringkas: Pot sebanyak 24 bisa disusun dengan banyak cara. Pot sebanyak 23 hanya punya satu.
pola: matematika
sampul: gambar/pot-pecah.webp
skrip: faktor
---
## Teka-teki | Satu pot pecah

![Pot tanaman berjajar rapi di halaman. Satu pot di barisan depan pecah](gambar/pot-pecah.webp)

Tadinya ada 24 pot, 4 baris berisi 6. Satu pot pecah, jadi tinggal 23.

:::tebak susun
Bisakah 23 pot disusun menjadi beberapa baris yang sama panjang?
- Bisa, 3 baris
- Bisa, 4 baris
- * Tidak bisa, kecuali satu baris panjang
terbukti: Hanya 1 dan 23 yang membagi habis 23. Bilangan seperti ini disebut bilangan prima.
meleset: Kalau 23 dibagi 3 sisanya 2, dan kalau dibagi 4 sisanya 3. Selalu ada pot yang tidak kebagian baris.
:::

## Cari polanya | Susun potnya

:::alat susun Pot yang berbaris
Atur banyak pot dan banyak barisnya. Cari yang tidak bersisa.
misi: semua | Temukan semua susunan 24 pot
misi: prima | Temukan bilangan antara 24 dan 30 yang hanya punya satu susunan
misi: persegi | Susun lebih dari 20 pot menjadi persegi
:::

## Kenapa begitu | Faktor datang berpasangan

:::svg gambar/pasangan.svg
Setiap lengkungan menghubungkan dua faktor yang hasil kalinya 24.
:::

Setelah 4 dan 6 tidak ada pasangan baru. Jadi untuk mencari semua faktor, cukup mencoba dari 1 sampai pasangannya bertemu di tengah.

## Rumus dan syaratnya | Uraikan sampai prima

:::definisi Faktor, kelipatan, dan prima
- **Faktor** 12 membagi habis 12: 1, 2, 3, 4, 6, 12.
- **Kelipatan** 12 habis dibagi 12: 12, 24, 36, …
- **Bilangan prima** punya tepat dua faktor, yaitu 1 dan dirinya sendiri: 2, 3, 5, 7, 11, 13, …
:::

Setiap bilangan bulat yang lebih dari 1 dan bukan prima bisa ditulis sebagai perkalian bilangan prima. Bentuk itu disebut **faktorisasi prima**.

:::alat pohon Pohon faktor
Bagi bilangannya dengan bilangan prima sampai semua ujungnya hijau.
misi: tamat | Uraikan satu bilangan sampai semuanya prima
misi: beda | Uraikan lagi dengan urutan pembagi yang berbeda
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Faktorisasi prima
Tulis faktorisasi prima dari 140.
1. Bagi 2 selama masih bisa: $140 : 2 = 70$, lalu $70 : 2 = 35$.
2. Lanjut dengan 5: $35 : 5 = 7$. Bilangan 7 sudah prima.
3. $140 = 2^2 \times 5 \times 7$
### Prima atau bukan?
Apakah 91 dan 97 bilangan prima?
1. Coba bilangan prima dari yang terkecil: 2, 3, dan 5 tidak membagi habis keduanya.
2. $91 : 7 =$ [[13]], jadi 91 bukan prima.
3. $97 : 7$ bersisa [[6]]. Berikutnya 11, tetapi $11 \times 11 =$ [[121]] sudah lebih dari 97.
4. Jadi tidak perlu mencoba lagi: 97 prima.
### Giliranmu
Hasil kali dua bilangan bulat $-30$ dan jumlahnya 7. Berapa bilangan yang lebih besar?
jawab: 10
keliru: -3 | Itu bilangan yang lebih kecil.
keliru: 15 | $15 \times (-2) = -30$, tetapi jumlahnya 13.
keliru: 6 | $6 \times (-5) = -30$, tetapi jumlahnya 1.
bahas: Pasangan faktor 30 adalah 1 dan 30, 2 dan 15, 3 dan 10, serta 5 dan 6. Tandanya berbeda, dan yang selisihnya 7 adalah 3 dan 10. Jadi $10 + (-3) = 7$.
:::

## Jebakan umum | Satu dan sembilan

:::jebakan
### Satu dikira prima
salah: 1 bilangan prima
benar: 1 bukan bilangan prima
Faktor 1 hanya satu, sedangkan bilangan prima punya tepat dua faktor.
### Belum selesai diuraikan
salah: Faktorisasi prima dari 90 adalah $2 \times 5 \times 9$
benar: Faktorisasi prima dari 90 adalah $2 \times 3^2 \times 5$
Bilangan 9 masih bisa dibagi 3.
:::

## Cek | Uji pemahamanmu

:::cek
Faktorisasi prima dari 156 adalah $2^2 \times 3 \times 13$. Bilangan mana yang **bukan** faktor 156?

- [ ] 12
- [ ] 26
- [ ] 39
- [x] 9

Petunjuk: Bisakah bilangan itu dibuat dari bola 2, 2, 3, dan 13?
Pembahasan: $12 = 2^2 \times 3$, $26 = 2 \times 13$, dan $39 = 3 \times 13$ bisa dibuat. Untuk $9 = 3^2$ perlu dua faktor 3, padahal hanya ada satu.
:::

:::cek
Berapa banyak faktor positif dari 45?

- [ ] 5
- [x] 6
- [ ] 4
- [ ] 3

Petunjuk: Tulis pasangannya mulai dari $1 \times 45$.
Pembahasan: $1 \times 45$, $3 \times 15$, dan $5 \times 9$. Faktornya 1, 3, 5, 9, 15, dan 45.
:::

:::cek
Manakah bilangan prima?

- [ ] 51
- [ ] 57
- [x] 53
- [ ] 49

Petunjuk: Coba bagi masing-masing dengan 3 dan 7.
Pembahasan: $51 = 3 \times 17$, $57 = 3 \times 19$, dan $49 = 7 \times 7$. Bilangan 53 tidak habis dibagi 2, 3, 5, atau 7, dan $11 \times 11$ sudah lebih dari 53.
:::
