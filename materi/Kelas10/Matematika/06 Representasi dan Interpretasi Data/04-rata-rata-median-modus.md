---
judul: Rata-Rata, Median, dan Modus
soal: 1, 2, 8, 16, 17
ringkas: Rata-rata adalah titik seimbang. Satu data yang jauh bisa menggesernya, sedangkan median hampir tidak bergerak.
pola: matematika
sampul: gambar/jungkat-jungkit.webp
skrip: data
---

## Teka-teki | Empat melawan dua

![Papan jungkat-jungkit seimbang: empat peti di dekat tumpuan sebelah kiri, dua peti di ujung kanan](gambar/jungkat-jungkit.webp)

Keenam peti ini sama berat. Ada empat di kiri dan dua di kanan, tetapi papannya tetap datar.

:::tebak seimbang
Kenapa bisa seimbang?
- Tumpuannya dipaku
- * Dua peti di kanan letaknya lebih jauh
- Peti di kanan pasti lebih berat
terbukti: Jarak ikut berpengaruh. Dua peti yang jauh mengimbangi empat peti yang dekat.
meleset: Semua petinya sama berat. Dua peti di kanan letaknya lebih jauh, jadi pengaruhnya lebih besar.
:::

## Cari polanya | Pindahkan peti dan tumpuannya

:::alat jungkat Titik seimbang lima data
Letak setiap peti adalah satu data.
misi: datar | Geser tumpuannya sampai papan datar
misi: enam | Pindahkan peti ungu sampai rata-ratanya 6
misi: beda | Buat rata-rata dan median berselisih paling sedikit 2
:::

## Kenapa begitu | Jarak dan urutan

Rata-rata adalah tempat tumpuan supaya papannya datar. Jumlah jarak ke kiri sama dengan jumlah jarak ke kanan, jadi satu peti yang jauh bisa menariknya.

Median hanya melihat urutan. Peti paling kanan boleh digeser makin jauh, tetapi peti yang berada di tengah tetap yang itu.

## Rumus dan syaratnya | Tiga cara mencari pusat

:::rumus Rata-rata
$$\bar{x} = \frac{\text{jumlah semua data}}{\text{banyak data}}$$
:::

| Ukuran | Cara mencarinya |
|---|---|
| Median, banyak data ganjil | Urutkan, ambil yang tepat di tengah |
| Median, banyak data genap | Urutkan, ambil tengah dari dua data di tengah |
| Modus | Data yang paling sering muncul; bisa lebih dari satu |

## Contoh bertahap | Memakai jumlahnya

:::bertahap
### Ketiganya sekaligus
Datanya 5, 8, 4, 8, 10, 7.
1. Rata-ratanya $\frac{5 + 8 + 4 + 8 + 10 + 7}{6} = \frac{42}{6} = 7$.
2. Urutkan: 4, 5, 7, 8, 8, 10. Dua data di tengah 7 dan 8, jadi mediannya 7,5.
3. Yang paling sering muncul 8, jadi modusnya 8.
### Ada siswa baru
Rata-rata nilai 8 siswa adalah 75. Dua siswa baru mendapat 80 dan 90. Berapa rata-rata sekarang?
1. Jumlah nilai 8 siswa $8 \times 75 =$ [[600]].
2. Jumlah setelah ditambah dua siswa [[770]].
3. Rata-rata 10 siswa [[77]].
### Data yang hilang
Rata-rata lima bilangan adalah 12. Empat di antaranya 9, 10, 13, dan 14. Berapa bilangan yang kelima?
jawab: 14
keliru: 11,5 | 11,5 adalah rata-rata empat bilangan itu.
keliru: 12 | Kalau yang kelima 12, jumlahnya baru 58.
bahas: Jumlah kelimanya $5 \times 12 = 60$, dan empat yang diketahui berjumlah 46. Jadi yang kelima $60 - 46 = 14$.
:::

## Jebakan umum | Dua yang sering terlewat

:::jebakan
### Lupa mengurutkan
salah: Median dari 5, 8, 4, 8, 10 adalah 4
benar: Setelah diurutkan menjadi 4, 5, 8, 8, 10, mediannya 8
### Merata-ratakan dua rata-rata
salah: 20 siswa rata-ratanya 70 dan 30 siswa rata-ratanya 80, jadi gabungannya 75
benar: $\frac{1400 + 2400}{50} = 76$
Kelompok yang anggotanya lebih banyak menarik lebih kuat.
:::

## Cek | Uji pemahamanmu

:::cek
Median dari 14, 9, 21, 12, 17, 15, 10, 18 adalah …

- [ ] 14
- [ ] 15
- [ ] 16
- [x] 14,5

Petunjuk: Urutkan dulu. Ada delapan data, jadi ada dua yang di tengah.
Pembahasan: Urutannya 9, 10, 12, 14, 15, 17, 18, 21. Tengahnya $\frac{14 + 15}{2} = 14,5$.
:::

:::cek
Rata-rata berat 6 anak adalah 40 kg. Seorang anak seberat 47 kg ikut ditimbang. Rata-ratanya menjadi …

- [x] 41 kg
- [ ] 43,5 kg
- [ ] 42 kg
- [ ] 47 kg

Petunjuk: Cari jumlah berat enam anak dulu.
Pembahasan: $\frac{240 + 47}{7} = \frac{287}{7} = 41$. Angka 43,5 muncul kalau 40 dan 47 langsung dirata-ratakan.
:::

:::cek
Rata-rata 2, 5, 5, 6, 9, dan $x$ adalah 6. Pernyataan yang benar adalah …

- [ ] $x = 6$ dan modusnya 5
- [ ] $x = 6$ dan modusnya 6
- [x] $x = 9$ dan modusnya 5 dan 9
- [ ] $x = 9$ dan modusnya hanya 9

Petunjuk: Jumlah keenam bilangan harus 36.
Pembahasan: Lima bilangan pertama berjumlah 27, jadi $x = 9$. Sekarang 5 dan 9 sama-sama muncul dua kali.
:::
