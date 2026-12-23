---
judul: Eliminasi: Hilangkan Satu Huruf
soal: 3, 7
ringkas: Dua struk belanja hampir sama. Selisih harganya ternyata membocorkan harga satu barang.
pola: matematika
skrip: spldv
---
## Teka-teki | Dua struk yang hampir sama

:::svg gambar/dua-struk.svg
Dua pembeli di warung yang sama. Isi belanjanya hanya berbeda dua roti.
:::

:::tebak struk
Tanpa menulis persamaan, berapa harga satu roti?
- Rp10.000
- * Rp5.000
- Rp8.000
terbukti: Bedanya 2 roti dan Rp10.000, jadi satu roti Rp5.000. Jusnya sama, sehingga tidak berpengaruh.
meleset: Jus di kedua struk sama banyak. Yang berbeda hanya 2 roti, dan bedanya Rp10.000. Jadi satu roti Rp5.000.
:::

:::tanya
Bagaimana kalau tidak ada barang yang jumlahnya sama?
:::

## Cari polanya | Kurangkan, jumlahkan, atau kalikan dulu

:::alat eliminasi Hilangkan satu huruf
Pilih sistemnya, lalu atur pengali dan operasinya. Bilangan di struk ditulis dalam ribuan rupiah.
misi: kurang | Hilangkan satu huruf dari dua struk
misi: tambah | Hilangkan satu huruf dari sistem yang beda tanda
misi: kali | Hilangkan satu huruf dari sistem yang belum sama
:::

## Kenapa begitu | Kedua ruas tetap seimbang

Di struk pertama, belanjaan dan uangnya senilai. Di struk kedua juga. Kalau dua hal yang senilai dikurangkan dari dua hal yang senilai, sisanya pasti tetap senilai.

Mengalikan juga aman, asalkan **semua** suku ikut. Belanja dua kali lipat berarti bayarnya dua kali lipat.

:::info Cara ini sudah berumur sekitar dua ribu tahun
Kitab Tiongkok *Jiuzhang Suanshu* ("Sembilan Bab"), yang disusun kira-kira antara 100 SM dan 50 M, menyelesaikan soal hasil panen dengan menghapus satu bilangan demi satu. Sumber: [Clark University](https://mathcs.clarku.edu/~djoyce/ma105/simultaneous.html).
:::

## Rumus dan syaratnya | Langkah eliminasi

:::alur Metode eliminasi
Pilih huruf yang mau dihilangkan
Kalikan persamaannya sampai koefisien huruf itu sama besar
**Tandanya sama: kurangkan. Tandanya berlawanan: jumlahkan**
Selesaikan huruf yang tersisa
Ulangi untuk huruf yang lain, lalu periksa
:::

Pengalinya dicari dengan KPK. Untuk $4y$ dan $6y$, KPK-nya 12, jadi pengalinya 3 dan 2.

## Contoh bertahap | Dari langsung sampai dikali dua-duanya

:::bertahap
### Tandanya berlawanan
Selesaikan $5x + 2y = 24$ dan $3x - 2y = 8$.
1. Koefisien $y$ adalah 2 dan $-2$. Besarnya sama dan tandanya berlawanan, jadi jumlahkan.
2. Hasilnya $8x = 32$, jadi $x = 4$.
3. Sekarang hilangkan $x$. Kalikan persamaan pertama dengan 3 dan persamaan kedua dengan 5: $15x + 6y = 72$ dan $15x - 10y = 40$.
4. Tandanya sama, jadi kurangkan: $16y = 32$ dan $y = 2$.
5. Periksa: $5 \times 4 + 2 \times 2 = 24$ dan $3 \times 4 - 2 \times 2 = 8$. Benar.
### Dikalikan dulu
Hilangkan $x$ dari $2x + 5y = 26$ dan $3x + 4y = 25$.
1. KPK dari 2 dan 3 adalah [[6]]
2. Persamaan pertama dikali 3: $6x + 15y =$ [[78]]
3. Persamaan kedua dikali 2: $6x + 8y =$ [[50]]
4. Kurangkan: $7y = 28$, jadi $y =$ [[4]]
### Kerjakan sendiri
Selesaikan $4x - 3y = 6$ dan $2x + 5y = 16$. Berapa nilai $x$?
jawab: 3
keliru: 2 | Itu nilai $y$. Yang ditanyakan $x$.
keliru: -3 | Periksa tandanya saat kedua persamaan dikurangkan.
bahas: Hilangkan $y$: persamaan pertama dikali 5 dan persamaan kedua dikali 3, menjadi $20x - 15y = 30$ dan $6x + 15y = 48$. Jumlahkan: $26x = 78$, jadi $x = 3$.
:::

## Jebakan umum | Tanda dan pengali

:::jebakan
### Ada suku yang lupa dikali
salah: $2x + 5y = 26$ dikali 3 menjadi $6x + 15y = 26$
benar: $6x + 15y = 78$
Ruas kanan juga harus dikali.
### Mengurangkan bilangan negatif
salah: $6y - (-10y)$ dihitung $-4y$
benar: $6y - (-10y) = 16y$
Kalau ragu, ubah dulu semua tanda di persamaan bawah, lalu jumlahkan.
### Hurufnya tidak hilang
salah: $3y$ dan $-3y$ dikurangkan
benar: $3y$ dan $-3y$ dijumlahkan
Kalau dikurangkan, hasilnya $6y$.
:::

## Cek | Uji pemahamanmu

:::cek
Pada $7x + 4y = 1$ dan $3x + 4y = 13$, cara tercepat menghilangkan satu huruf adalah …
- [ ] Menjumlahkan kedua persamaan
- [x] Mengurangkan kedua persamaan
- [ ] Mengalikan keduanya dengan 4
- [ ] Mengalikan yang pertama dengan 3 dan yang kedua dengan 7
Petunjuk: Lihat koefisien $y$: besarnya dan tandanya.
Pembahasan: Koefisien $y$ sama besar dan sama tanda, jadi dikurangkan: $4x = -12$ dan $x = -3$. Pilihan terakhir juga bisa, tetapi lebih panjang.
:::

:::cek
Penyelesaian dari $x + 3y = 1$ dan $2x - 3y = 20$ adalah …
- [ ] $(7, 2)$
- [ ] $(-2, 7)$
- [ ] $(1, 0)$
- [x] $(7, -2)$
Petunjuk: Koefisien $y$ berlawanan tanda.
Pembahasan: Jumlahkan: $3x = 21$, jadi $x = 7$. Dari persamaan pertama, $3y = 1 - 7 = -6$, jadi $y = -2$.
:::

:::cek
Untuk menghilangkan $y$ dari $5x + 6y = 28$ dan $2x + 9y = 31$, pasangan pengali yang **terkecil** adalah …
- [x] 3 untuk yang pertama, 2 untuk yang kedua
- [ ] 9 untuk yang pertama, 6 untuk yang kedua
- [ ] 2 untuk yang pertama, 5 untuk yang kedua
- [ ] 2 untuk yang pertama, 3 untuk yang kedua
Petunjuk: Berapa KPK dari 6 dan 9?
Pembahasan: KPK dari 6 dan 9 adalah 18. Persamaan pertama dikali $18 : 6 = 3$, persamaan kedua dikali $18 : 9 = 2$. Pengali 9 dan 6 juga menghilangkan $y$, tetapi bilangannya lebih besar.
:::
