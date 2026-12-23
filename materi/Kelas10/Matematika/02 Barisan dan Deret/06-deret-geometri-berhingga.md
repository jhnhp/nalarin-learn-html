---
judul: Deret Geometri
soal: 10
ringkas: Satu butir beras di petak pertama, dua di petak kedua, dan terus berlipat dua. Permintaan sederhana ini tidak sanggup dipenuhi siapa pun.
pola: matematika
sampul: gambar/papan-catur.webp
skrip: barisan
---

## Teka-teki | Hadiah di papan catur

![Papan catur dengan butir beras yang berlipat dua dari petak ke petak di baris depan](gambar/papan-catur.webp)

Menurut [legenda](https://en.wikipedia.org/wiki/Wheat_and_chessboard_problem), penemu catur meminta hadiah gandum kepada raja: 1 butir untuk petak pertama, 2 untuk petak kedua, 4 untuk petak ketiga, dan seterusnya sampai petak ke-64. Di gambar ini kita pakai beras.

:::tanya
Cukupkah satu karung? Satu gudang?
:::

## Cari polanya | Isi petaknya

:::alat catur Isi papan caturnya
Bandingkan jumlah seluruhnya dengan isi petak berikutnya.
misi: seribu | Cari petak pertama yang membuat jumlah seluruhnya lebih dari 1.000
misi: penuh | Penuhi seluruh papan
:::

## Kenapa begitu | Kalikan, geser, lalu kurangkan

Tulis jumlahnya, lalu tulis lagi setelah dikali rasionya:

$$S = 1 + 2 + 4 + 8$$
$$2S = 2 + 4 + 8 + 16$$

Kalau dikurangkan, semua yang di tengah hilang. Sisanya $S = 16 - 1 = 15$.

## Rumus dan syaratnya | Jumlah n suku pertama

:::rumus Deret geometri
$$S_n = \frac{a(r^n - 1)}{r - 1}, \quad r \neq 1$$

Untuk $r < 1$, lebih mudah memakai $S_n = \frac{a(1 - r^n)}{1 - r}$. Hasilnya sama.
:::

Kalau $r = 1$, semua sukunya sama, jadi $S_n = n \times a$.

## Contoh bertahap | Hitung pangkatnya dulu

:::bertahap
### Rasio lebih dari 1
Hitung jumlah 6 suku pertama dari $5 + 15 + 45 + \dots$
1. $a = 5$, $r = 3$, dan $n = 6$.
2. $3^6 = 729$.
3. $S_6 = \frac{5 \times 728}{2} = 1.820$.
### Rasio kurang dari 1
Hitung jumlah 5 suku pertama dari $80 + 40 + 20 + \dots$
1. $r^5 = \left(\frac12\right)^5 = \frac{1}{32}$.
2. $80\left(1 - \frac{1}{32}\right) =$ [[77,5]].
3. Dibagi $1 - \frac12$, hasilnya [[155]].
### Mencari banyak suku
Jumlah $3 + 6 + 12 + \dots$ adalah 381. Ada berapa suku?
jawab: 7
keliru: 128 | 128 adalah $2^n$, bukan $n$.
keliru: 127 | $2^n - 1 = 127$. Tambahkan 1, lalu cari pangkatnya.
bahas: $3(2^n - 1) = 381$, jadi $2^n = 128$ dan $n = 7$.
:::

:::nyata
### Pesan berantai
ikon: globe
Kalau setiap orang meneruskan pesan ke 5 orang baru, enam putaran pertama menjangkau $5 + 25 + \dots + 5^6 = 19.530$ orang. Inilah sebabnya kabar bohong sulit dikejar setelah menyebar.
:::

## Jebakan umum | Kurung dan pangkat

:::jebakan
### Yang dipangkatkan rasionya
salah: $S_4 = \frac{(2 \times 3)^4 - 1}{3 - 1}$
benar: $S_4 = \frac{2(3^4 - 1)}{3 - 1}$
### Memakai rumus aritmetika
salah: $2 + 6 + 18 + 54 = 112$, dari dua kali $2 + 54$
benar: $2 + 6 + 18 + 54 = 80$
Pasangannya tidak sama besar: $2 + 54$ berbeda dari $6 + 18$.
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah 5 suku pertama dari $4 + 12 + 36 + \dots$ adalah …

- [x] 484
- [ ] 324
- [ ] 972
- [ ] 160

Petunjuk: $3^5 = 243$.
Pembahasan: $\frac{4(243 - 1)}{2} = 2 \times 242 = 484$. Pilihan 324 hanya suku ke-5.
:::

:::cek
Nilai $1 + 2 + 4 + \dots + 512$ adalah …

- [ ] 1.024
- [ ] 511
- [ ] 5.130
- [x] 1.023

Petunjuk: Jumlahnya satu kurang dari suku berikutnya.
Pembahasan: Suku berikutnya 1.024, jadi jumlahnya 1.023.
:::

:::cek
Seorang pelari berlatih 2 km di minggu pertama, lalu 1,5 kali jarak minggu sebelumnya. Jarak selama 4 minggu adalah …

- [ ] 6,75 km
- [x] 16,25 km
- [ ] 17,5 km
- [ ] 11 km

Petunjuk: Tulis keempat sukunya, atau hitung $1,5^4 = 5,0625$.
Pembahasan: $2 + 3 + 4,5 + 6,75 = 16,25$ km.
:::
