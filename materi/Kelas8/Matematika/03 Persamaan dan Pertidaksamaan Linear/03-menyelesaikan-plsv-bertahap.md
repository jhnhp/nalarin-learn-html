---
judul: Menyelesaikan Persamaan Linear
soal: 3
ringkas: Persamaan seperti kado berlapis. Buka dari lapisan terluar, selalu di kedua ruas.
pola: matematika
sampul: gambar/buka-kado.webp
skrip: persamaan
---
## Teka-teki | Kado di dalam kado

![Kotak biru besar dan kotak hijau sedang yang sudah terbuka, di samping kado jingga kecil yang masih terbungkus](gambar/buka-kado.webp)

Kado jingga tadinya ada di dalam kotak hijau, dan kotak hijau ada di dalam kotak biru.

:::tebak urutan
Kotak mana yang dibuka paling dulu?
- Kotak hijau
- * Kotak biru
- Yang mana saja boleh
terbukti: Yang dibungkus terakhir dibuka pertama. Persamaan dibuka dengan urutan yang sama.
meleset: Kotak lain masih ada di dalam kotak biru. Yang dibungkus terakhir dibuka pertama.
:::

## Cari polanya | Buka bungkusnya

:::alat bungkus Tiga persamaan berlapis
Bilangan $x$ dibungkus dua kali. Pilih hitungan yang membuka kotak terluar.
misi: satu | Buka satu persamaan sampai tersisa $x$
misi: semua | Buka ketiga persamaan
:::

## Kenapa begitu | Urutannya dibalik

:::svg gambar/lapisan.svg
Dibungkus dari kiri ke kanan, dibuka dari kanan ke kiri.
:::

Setiap hitungan punya lawan. Tambah lawannya kurang, kali lawannya bagi. Lawan hitungan menghapus satu lapisan tanpa mengubah penyelesaiannya.

## Rumus dan syaratnya | Tiga langkah

:::rumus Menyelesaikan persamaan linear
1. **Kumpulkan** suku bervariabel di satu ruas dan bilangan di ruas lain, dengan menambah atau mengurangi kedua ruas.
2. **Bagi** kedua ruas dengan bilangan di depan variabelnya.
3. **Periksa** dengan memasukkan hasilnya ke persamaan awal.
:::

Langkah pertama sering disingkat "pindah ruas, ganti tanda". Tandanya berganti karena kedua ruas dikurangi atau ditambah suku yang sama.

:::info Catatan buku
Halaman 117 menulis "dibagi 3" padahal kedua ruas dibagi 4, dan "dikurangi 3" padahal dikurangi 13. Pemeriksaan $4x + 9 = 29$ di sana juga tertulis $+7$, seharusnya $+9$.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Dua langkah
Selesaikan $4x - 9 = 23$.
1. Tambah kedua ruas dengan 9: $4x = 32$
2. Bagi kedua ruas dengan 4: $x = 8$
3. Periksa: $4 \times 8 - 9 = 32 - 9 = 23$.
### Variabel di kedua ruas
Selesaikan $7x + 2 = 4x + 17$.
1. Kurangi kedua ruas dengan $4x$, sehingga $3x + 2 =$ [[17]]
2. Kurangi kedua ruas dengan 2: $3x =$ [[15]]
3. Bagi kedua ruas dengan 3: $x =$ [[5]]
4. Periksa: $7 \times 5 + 2 = 37$ dan $4 \times 5 + 17 =$ [[37]]
### Giliranmu
Selesaikan $50 - 6x = 8$. Berapa $x$?
jawab: 7
keliru: -7 | $-42$ dibagi $-6$ hasilnya positif.
keliru: 42 | Itu nilai $6x$. Bagi 6 lagi.
keliru: 9,67 | Kamu menjumlahkan 50 dan 8. Kurangi kedua ruas dengan 50.
bahas: $-6x = 8 - 50 = -42$, jadi $x = 7$. Periksa: $50 - 6 \times 7 = 8$.
:::

## Jebakan umum | Pakai lawan yang tepat

:::jebakan
### Lawan hitungannya tertukar
salah: $5x - 3 = 12$ menjadi $5x = 9$
benar: $5x - 3 = 12$ menjadi $5x = 15$
Lawan dari dikurangi 3 adalah ditambah 3.
### Angka di depan variabel dikurangkan
salah: $4x = 20$ menjadi $x = 16$
benar: $4x = 20$ menjadi $x = 5$
$4x$ berarti 4 dikali $x$, jadi lawannya dibagi 4.
:::

## Cek | Uji pemahamanmu

:::cek
Penyelesaian $6a + 11 = 35$ adalah …

- [ ] $a = 24$
- [ ] $a = 18$
- [x] $a = 4$
- [ ] $a = 3$

Petunjuk: Lapisan terluarnya $+ 11$.
Pembahasan: $6a = 24$, jadi $a = 4$. Periksa: $6 \times 4 + 11 = 35$.
:::

:::cek
Penyelesaian $9x - 4 = 5x + 20$ adalah …

- [ ] $x = 4$
- [x] $x = 6$
- [ ] $x = 12$
- [ ] $x = 24$

Petunjuk: Kurangi kedua ruas dengan $5x$.
Pembahasan: $4x - 4 = 20$, lalu $4x = 24$, jadi $x = 6$. Kedua ruasnya sama-sama 50.
:::

:::cek
Penyelesaian $\frac{x}{5} - 2 = 4$ adalah …

- [ ] $x = 10$
- [ ] $x = 28$
- [ ] $x = 22$
- [x] $x = 30$

Petunjuk: Buka $- 2$ dulu, baru dibagi 5.
Pembahasan: $\frac{x}{5} = 6$, jadi $x = 5 \times 6 = 30$.
:::
