---
judul: Satu Persamaan, Banyak Jawaban
soal: 1, 6
ringkas: Uangmu harus habis pas di warung. Ternyata ada lebih dari satu cara, dan semuanya berbaris rapi.
pola: matematika
sampul: gambar/warung.webp
skrip: spldv
---
## Teka-teki | Habiskan uangnya, jangan sampai sisa

![Segelas jus jeruk dan sepiring roti di meja kayu, dengan beberapa keping uang logam](gambar/warung.webp "Ilustrasi. Satu jus dan beberapa roti di meja warung.")

Kamu punya Rp24.000. Segelas jus harganya Rp4.000 dan sebuah roti Rp3.000. Penjualnya tidak punya uang kembalian, jadi belanjamu harus pas.

:::alat belanja Belanja sampai pas
Ada tiga cara. Titik di gambar bergerak mengikuti isi keranjangmu.
misi: satu | Temukan satu belanja yang pas Rp24.000
misi: semua | Temukan ketiganya
:::

:::tanya
Kenapa titik-titik yang pas selalu berbaris lurus?
:::

## Cari polanya | Dari kalimat ke persamaan

Tulis banyak jus dengan $x$ dan banyak roti dengan $y$. Dalam ribuan rupiah, jus seharga $4x$ dan roti seharga $3y$. Jumlahnya harus 24:

$$4x + 3y = 24$$

Satu persamaan ini dipenuhi beberapa pasangan. Pasangan ditulis berurutan, $x$ dulu baru $y$.

| Jus $x$ | Roti $y$ | $4x + 3y$ | Pas? |
|:--:|:--:|:--:|:--:|
| 0 | 8 | 24 | ya |
| 3 | 4 | 24 | ya |
| 6 | 0 | 24 | ya |
| 4 | 3 | 25 | tidak |

Lihat dua baris yang mirip: $(3, 4)$ pas, tetapi $(4, 3)$ tidak. **Urutannya penting.**

:::tebak isi-garis
Sekarang gantilah jus dan roti dengan beras dan gula yang boleh ditimbang setengah kilogram, atau berapa pun. Berapa banyak pasangan yang pas?
- Tetap tiga
- Sekitar sepuluh
- * Tak hingga banyaknya
terbukti: Di antara dua titik selalu ada titik lain, misalnya $(1,5; 6)$. Semuanya mengisi garis lurus itu.
meleset: Kalau pecahan boleh, $(1,5; 6)$ juga pas, begitu pula $(0,75; 7)$. Di antara dua titik selalu ada titik lain, jadi jumlahnya tak hingga.
:::

## Kenapa begitu | Naik tiga, turun empat

Tiga jus seharga empat roti, sama-sama Rp12.000. Jadi setiap menambah 3 jus, kamu harus mengurangi 4 roti.

:::svg gambar/tangga-garis.svg
Dari titik mana pun, langkahnya selalu sama: 3 ke kanan, 4 ke bawah. Langkah yang tetap menghasilkan garis lurus.
:::

## Rumus dan syaratnya | Bentuk umumnya

:::rumus Persamaan linear dua variabel
$$ax + by = c$$
- $x$, $y$: dua variabel, masing-masing berpangkat satu
- $a$, $b$: koefisien, keduanya bukan nol
- $c$: konstanta
:::

Pasangan $(x, y)$ yang membuat persamaannya benar disebut **penyelesaian**. Banyaknya bergantung pada bilangan yang diizinkan: gelas jus harus bilangan cacah, sedangkan berat gula boleh pecahan.

## Contoh bertahap | Menulis dan memeriksa

:::bertahap
### Memeriksa pasangan
Apakah $(5, -2)$ penyelesaian dari $2x - 3y = 16$?
1. Pasangan $(5, -2)$ berarti $x = 5$ dan $y = -2$.
2. Ganti kedua huruf di ruas kiri: $2 \times 5 - 3 \times (-2)$.
3. Hitung: $10 + 6 = 16$.
4. Hasilnya sama dengan ruas kanan, jadi $(5, -2)$ adalah penyelesaiannya.
### Mencari pasangannya
Sebuah persamaan berbunyi $5x + 2y = 30$. Kalau $x = 4$, berapa $y$?
1. Ganti $x$ dengan 4. Suku pertamanya menjadi $5 \times 4 =$ [[20]]
2. Sisanya untuk $2y$: $30 - 20 =$ [[10]]
3. Bagi dua, jadi $y =$ [[5]]
### Karcis parkir
Karcis sepeda Rp1.000 dan karcis motor Rp2.500. Petugas mengumpulkan Rp40.000, dan 14 di antaranya karcis motor. Berapa banyak karcis sepeda?
jawab: 5
satuan: karcis
keliru: 35 | Itu uang dari karcis motor dalam ribuan rupiah. Berapa sisanya untuk sepeda?
keliru: 2 | Periksa lagi harga tiap karcis: yang Rp2.500 karcis motor, bukan sepeda.
keliru: 26 | Yang dikurangkan uangnya, bukan banyak karcisnya. Kalikan dulu 14 dengan harganya.
bahas: Dengan $x$ karcis sepeda dan $y$ karcis motor, dalam ribuan rupiah $x + 2,5y = 40$. Untuk $y = 14$, $x = 40 - 2,5 \times 14 = 40 - 35 = 5$.
:::

## Jebakan umum | Yang sering tertukar

:::jebakan
### Huruf bukan nama barang
salah: $4x$ berarti "4 jus"
benar: $4x$ berarti Rp4.000 dikali banyak jus
Di sini $x$ adalah **banyaknya** jus. Di soal lain, $x$ bisa berarti harganya. Tulis dulu artinya sebelum membuat persamaan.
### Dua suku yang berbeda tidak digabung
salah: $4x + 3y = 7xy$
benar: $4x + 3y$ dibiarkan
Harga jus dan harga roti baru bisa dijumlahkan setelah $x$ dan $y$ diketahui.
:::

## Cek | Uji pemahamanmu

:::cek
Harga 4 donat dan 1 kopi Rp23.000. Kalau $d$ harga sebuah donat dan $k$ harga secangkir kopi, persamaannya adalah …
- [ ] $4d \times k = 23.000$
- [ ] $d + 4k = 23.000$
- [ ] $5dk = 23.000$
- [x] $4d + k = 23.000$
Petunjuk: Berapa uang untuk empat donat saja?
Pembahasan: Empat donat seharga $4d$ dan satu kopi seharga $k$. Keduanya dijumlahkan: $4d + k = 23.000$.
:::

:::cek
Pasangan mana yang **bukan** penyelesaian $x + 2y = 9$?
- [ ] $(9, 0)$
- [x] $(3, 6)$
- [ ] $(5, 2)$
- [ ] $(-1, 5)$
Petunjuk: Bilangan pertama menggantikan $x$, bilangan kedua menggantikan $y$.
Pembahasan: Untuk $(3, 6)$, $3 + 2 \times 6 = 15$, bukan 9. Kalau $y = 6$, yang cocok $x = -3$.
:::

:::cek
Tali 20 m dipotong menjadi $x$ potong sepanjang 3 m dan $y$ potong sepanjang 4 m sampai habis. Ada berapa cara, kalau kedua ukuran harus ada?
- [x] Satu cara
- [ ] Dua cara
- [ ] Lima cara
- [ ] Tak hingga
Petunjuk: $x$ dan $y$ harus bilangan asli. Coba $y = 1$, $2$, $3$, dan $4$.
Pembahasan: Persamaannya $3x + 4y = 20$. Hanya $y = 2$ yang menyisakan kelipatan 3: $20 - 4 \times 2 = 12$, jadi $x = 4$.
:::
