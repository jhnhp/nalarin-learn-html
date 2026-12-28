---
judul: Persamaan Garis Lurus dan Grafiknya
soal: 3, 6, 14
ringkas: Lilin yang menyala memendek sama banyak setiap jam. Kalau ujung-ujungnya dihubungkan, bentuk apa yang muncul?
pola: matematika
sampul: gambar/buka-lilin.webp
skrip: garis
---
## Teka-teki | Ujung lilin yang berbaris

![Lima lilin menyala, tingginya makin pendek dari kiri ke kanan](gambar/buka-lilin.webp)

:::svg gambar/lilin-ujung.svg
latar: gambar/lilin-baris.webp
Lilin yang sama, dilihat setiap jam. Angkanya tinggi dalam sentimeter (contoh).
:::

:::tebak lilin
Berapa tinggi lilin setelah 5 jam?
- 3 cm
- * 2 cm
- 1 cm
- 0 cm
terbukti: Setiap jam lilin berkurang 2 cm, jadi dari 4 cm menjadi 2 cm.
meleset: Setiap jam lilin berkurang 2 cm. Dari 4 cm menjadi 2 cm.
:::

## Cari polanya | Titik mana yang cocok?

:::alat cari-titik Uji titiknya
Titik $(x, y)$ memenuhi persamaan kalau angkanya cocok saat dimasukkan.
misi: satu | Temukan 4 titik yang memenuhi $x + y = 5$
misi: dua | Temukan 4 titik yang memenuhi $y = 2x - 3$
:::

## Kenapa begitu | Naik sama banyak, jadi lurus

Pada $y = 2x - 3$, setiap $x$ bertambah 1, $y$ selalu bertambah 2. Karena langkahnya selalu sama, titik-titiknya berbaris lurus. Semua titik di garis itu memenuhi persamaannya.

## Rumus dan syaratnya | Dua bentuk yang sering dipakai

:::definisi Persamaan garis lurus
- Bentuk $y = mx + c$, misalnya $y = 2x - 3$.
- Bentuk $ax + by = c$, misalnya $x + y = 5$.

Pangkat $x$ dan $y$ paling tinggi 1, dan keduanya tidak saling dikalikan.
:::

Untuk menggambar garis, dua titik sudah cukup. Yang paling mudah adalah titik potong dengan sumbu:

- Sumbu $y$: masukkan $x = 0$.
- Sumbu $x$: masukkan $y = 0$.

:::svg gambar/tiga-titik.svg
Garis $y = x + 2$. Titik ketiga dipakai untuk memeriksa.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Titik potong dengan kedua sumbu
Tentukan titik potong garis $2x + 5y = 20$ dengan kedua sumbu.
1. Sumbu $x$: masukkan $y = 0$. Didapat $2x = 20$, jadi $x = 10$. Titiknya $(10, 0)$.
2. Sumbu $y$: masukkan $x = 0$. Didapat $5y = 20$, jadi $y = 4$. Titiknya $(0, 4)$.
3. Hubungkan $(10, 0)$ dan $(0, 4)$ dengan garis lurus.
### Periksa sebuah titik
Apakah $(4, -1)$ terletak pada garis $3x + 2y = 10$? Lengkapi.
1. $3 \times 4 =$ [[12]]
2. $2 \times (-1) =$ [[-2]]
3. Jumlahnya [[10]], sama dengan ruas kanan. Jadi titik itu terletak pada garis.
### Giliranmu
Garis $5x - 2y = 30$ memotong sumbu $y$ di $y$ berapa?
jawab: -15
keliru: 6 | Itu titik potong dengan sumbu $x$. Untuk sumbu $y$, masukkan $x = 0$.
keliru: 15 | Perhatikan tandanya: $-2y = 30$.
keliru: 30 | Bagi dulu dengan $-2$.
bahas: Masukkan $x = 0$: $-2y = 30$, jadi $y = -15$.
:::

## Jebakan umum | Sumbu dan urutan tertukar

:::jebakan
### Nol dimasukkan ke huruf yang salah
salah: Titik potong sumbu $y$ dicari dengan $y = 0$
benar: Titik potong sumbu $y$ dicari dengan $x = 0$
Semua titik di sumbu $y$ jaraknya 0 ke kanan dan ke kiri.
### Urutan koordinat terbalik
salah: Garis memotong sumbu $y$ di 4, ditulis $(4, 0)$
benar: Garis memotong sumbu $y$ di 4, ditulis $(0, 4)$
Bilangan pertama selalu $x$.
:::

## Cek | Uji pemahamanmu

:::cek
Titik yang terletak pada garis $y = 4 - 3x$ adalah …

- [ ] $(1, 7)$
- [x] $(2, -2)$
- [ ] $(-1, 1)$
- [ ] $(4, 0)$

Petunjuk: Masukkan bilangan pertama sebagai $x$, lalu lihat apakah hasilnya sama dengan bilangan kedua.
Pembahasan: $4 - 3 \times 2 = -2$, jadi $(2, -2)$ cocok. Untuk $x = 1$ hasilnya 1, untuk $x = -1$ hasilnya 7, dan untuk $x = 4$ hasilnya $-8$.
:::

:::cek
Mana yang **bukan** persamaan garis lurus?

- [ ] $y = 7x$
- [ ] $x + 6y = 0$
- [ ] $2y - 9 = x$
- [x] $y = x^2 + 1$

Petunjuk: Lihat pangkat $x$ dan $y$.
Pembahasan: Pada $y = x^2 + 1$, pangkat $x$ adalah 2. Untuk $x = 0, 1, 2$ hasilnya 1, 2, 5. Kenaikannya tidak sama, jadi titiknya tidak berbaris lurus.
:::

:::cek
Garis $3x + 7y = 21$ memotong sumbu $x$ di titik …

- [x] $(7, 0)$
- [ ] $(0, 3)$
- [ ] $(3, 0)$
- [ ] $(21, 0)$

Petunjuk: Di sumbu $x$, nilai $y$ adalah 0.
Pembahasan: $3x = 21$, jadi $x = 7$. Titik $(0, 3)$ adalah titik potong dengan sumbu $y$.
:::
