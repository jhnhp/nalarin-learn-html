---
judul: Membaca Kemiringan dari Persamaan
soal: 1, 2
ringkas: Kemiringan sudah tertulis di dalam persamaannya. Kamu hanya perlu tahu bentuk yang membuatnya terlihat.
pola: matematika
sampul: gambar/buka-tanaman.webp
---
## Teka-teki | Angka mana yang membuat garis miring?

![Empat pot tanaman, setiap pot lebih tinggi sama banyak dari pot sebelumnya](gambar/buka-tanaman.webp)

Tanaman ini tingginya 2 cm saat ditanam, lalu bertambah 5 cm setiap minggu. Tingginya setelah $x$ minggu adalah $y = 5x + 2$.

:::tebak angka
Pada $y = 5x + 2$, angka mana yang mengatur kemiringan?
- * 5
- 2
- 7
terbukti: Setiap $x$ naik 1, $5x$ naik 5.
meleset: Angka 2 hanya menggeser garis ke atas. Setiap $x$ naik 1, yang membuat $y$ berubah adalah $5x$.
:::

## Cari polanya | Ubah $m$, lalu ubah $c$

:::sim sim/garis-mc.html 640 Grafik y = mx + c
Geser $m$ dan $c$ satu per satu. Yang mana memutar garis, dan yang mana menggesernya?
:::

## Kenapa begitu | $m$ memutar, $c$ menggeser

Saat $x = 0$, bagian $mx$ hilang dan tersisa $c$. Jadi garis memotong sumbu $y$ di $c$. Setelah itu, setiap $x$ naik 1, $y$ berubah sebesar $m$.

## Rumus dan syaratnya | Buat $y$ sendirian dulu

:::rumus Membaca $y = mx + c$
- Kemiringannya $m$, yaitu angka di depan $x$.
- Titik potong dengan sumbu $y$ adalah $(0, c)$.

Syaratnya, $y$ sendirian di satu ruas dan angka di depannya 1.
:::

:::svg gambar/ubah-bentuk.svg
Kemiringan $6x + 3y = 12$ baru terlihat setelah $y$ sendirian.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### $y$ bertanda negatif
Tentukan kemiringan garis $7x - y = 4$.
1. Pindahkan $7x$: $-y = -7x + 4$.
2. Kalikan semuanya dengan $-1$: $y = 7x - 4$.
3. Kemiringannya 7, dan garis memotong sumbu $y$ di $-4$.
### Hasilnya pecahan
Tentukan kemiringan garis $3x - 5y = 15$. Lengkapi.
1. $-5y = -3x +$ [[15]]
2. Bagi semua dengan $-5$: $y = \frac35 x -$ [[3]]
3. Kemiringannya $\frac35$, atau [[0,6]] dalam desimal.
### Giliranmu
Berapa kemiringan garis $8x + 2y - 10 = 0$?
jawab: -4
keliru: 8 | $y$ belum sendirian. Pindahkan $8x$, lalu bagi 2.
keliru: 4 | Saat $8x$ pindah ruas, tandanya berubah.
keliru: 5 | Itu titik potong dengan sumbu $y$.
bahas: $2y = -8x + 10$, jadi $y = -4x + 5$. Kemiringannya $-4$.
:::

:::info Catatan buku
Langkah terakhir Contoh 5.1 di halaman 214 tertulis $4y = 9$. Dari $-y = 9$, kalikan kedua ruas dengan $-1$, sehingga yang benar $y = -9$.
:::

## Jebakan umum | Terlalu cepat membaca

:::jebakan
### Angka di depan $x$ langsung diambil
salah: Kemiringan $6x + 3y = 12$ adalah 6
benar: Kemiringan $6x + 3y = 12$ adalah $-2$
Ubah dulu menjadi $y = -2x + 4$.
### Urutan $y = 5 - 3x$ menipu
salah: Kemiringan $y = 5 - 3x$ adalah 5
benar: Kemiringan $y = 5 - 3x$ adalah $-3$
Yang dilihat angka di depan $x$, bukan angka yang ditulis pertama.
:::

## Cek | Uji pemahamanmu

:::cek
Kemiringan garis $4x - 6y = 9$ adalah …

- [ ] $4$
- [ ] $-\frac23$
- [x] $\frac23$
- [ ] $\frac32$

Petunjuk: Pindahkan $4x$, lalu bagi semua suku dengan $-6$.
Pembahasan: $-6y = -4x + 9$, jadi $y = \frac{4}{6}x - \frac{9}{6}$. Kemiringannya $\frac46 = \frac23$.
:::

:::cek
Garis mana yang paling curam?

- [x] $y = -6x + 1$
- [ ] $y = 4x + 9$
- [ ] $x + y = 20$
- [ ] $2y = 10x$

Petunjuk: Curamnya garis dilihat dari besar angkanya, tanpa memedulikan tanda.
Pembahasan: Kemiringannya berturut-turut $-6$, $4$, $-1$, dan $5$. Tanpa tanda, 6 yang paling besar. Tanda negatif hanya berarti garisnya turun.
:::

:::cek
Garis $-3y = 6x + 12$ …

- [ ] kemiringannya 6 dan memotong sumbu $y$ di 12
- [ ] kemiringannya 2 dan memotong sumbu $y$ di 4
- [ ] kemiringannya $-2$ dan memotong sumbu $y$ di 4
- [x] kemiringannya $-2$ dan memotong sumbu $y$ di $-4$

Petunjuk: Bagi kedua ruas dengan $-3$.
Pembahasan: $y = -2x - 4$. Suku 12 juga ikut dibagi $-3$.
:::
