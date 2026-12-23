---
judul: Tiga Harga dari Tiga Struk
soal: 7, 12, 15, 19, 20
ringkas: Struknya hanya menulis jumlah akhir. Dengan tiga struk, harga setiap barangnya bisa ditemukan.
pola: matematika
sampul: gambar/warung.webp
skrip: sistem-linear
---

## Teka-teki | Harga yang tidak ditulis

![Bakso, es teh, dan kerupuk di meja warung, dengan tiga lembar struk di depannya](gambar/warung.webp)

Kamu ingin tahu harga semangkuk bakso, segelas es teh, dan sebuah kerupuk. Di struk hanya ada jumlah akhirnya.

:::tebak berapa-struk
Berapa struk berbeda yang paling sedikit dibutuhkan?
- Satu
- Dua
- * Tiga
terbukti: Ada tiga harga yang belum diketahui, jadi butuh tiga keterangan.
meleset: Tiga. Ada tiga harga yang belum diketahui, jadi butuh tiga keterangan yang tidak saling mengulang.
:::

## Cari polanya | Tebak harganya

:::alat struk Cocokkan dengan struknya
misi: satu | Cocokkan satu struk
misi: semua | Cocokkan ketiga struknya
:::

Mencocokkan satu struk mudah, dan caranya banyak. Mencocokkan ketiganya hanya bisa dengan satu susunan harga.

## Kenapa begitu | Satu struk, satu persamaan

Misalkan harga bakso $x$, es teh $y$, dan kerupuk $z$ (dalam ribu rupiah). Struk pertama berbunyi $2x + 2y + z = 40$. Banyak barang menjadi koefisien, dan jumlah bayarnya menjadi ruas kanan.

## Rumus dan syaratnya | Dari cerita ke persamaan

:::alur Menyusun modelnya
Tulis arti setiap huruf, lengkap dengan satuannya
Ubah setiap keterangan menjadi satu persamaan
**Sederhanakan** kalau semua sukunya habis dibagi bilangan yang sama
Selesaikan, lalu jawab yang ditanyakan
:::

| Kalimatnya | Persamaannya |
|---|---|
| Jumlah tiga bilangan 30 | $a + b + c = 30$ |
| $a$ lebih besar 5 daripada $c$ | $a = c + 5$ |
| $a$ dua kali $b$ | $a = 2b$ |
| $a$ ditambah tiga kali $b$ sama dengan 24 | $a + 3b = 24$ |

## Contoh bertahap | Cari jalan pintasnya

:::bertahap
### Paket yang mirip
Harga dalam ribu rupiah: 2 roti, 1 telur, 1 susu 22. Lalu 1 roti, 2 telur, 1 susu 18. Lalu 1 roti, 1 telur, 2 susu 20. Berapa harga satu roti?
1. $2r + t + s = 22$, $r + 2t + s = 18$, dan $r + t + 2s = 20$.
2. Jumlahkan ketiganya: $4r + 4t + 4s = 60$, jadi $r + t + s = 15$.
3. Kurangkan dari persamaan pertama: $r = 22 - 15 = 7$. Harganya Rp7.000.
### Angka yang besar
Penjualan tiket (ribu rupiah): $10x + 20y + 20z = 1000$, $5x + 10y + 20z = 650$, dan $4x + 3y + 2z = 210$.
1. Bagi yang pertama dengan 10: $x + 2y + 2z =$ [[100]].
2. Bagi yang kedua dengan 5: $x + 2y + 4z =$ [[130]].
3. Kurangkan keduanya: $2z = 30$, jadi $z =$ [[15]].
4. Tersisa $x + 2y = 70$ dan $4x + 3y = 180$, jadi $y =$ [[20]] dan $x =$ [[30]].
### Tiga bilangan
Jumlah tiga bilangan 30. Bilangan pertama dua kali bilangan kedua. Jumlah bilangan pertama dan kedua 6 lebih besar daripada bilangan ketiga. Berapa bilangan kedua?
jawab: 6
keliru: 12 | Itu bilangan pertama dan juga bilangan ketiga.
keliru: 18 | Itu jumlah bilangan pertama dan kedua.
bahas: $a + b = c + 6$ dan $a + b + c = 30$, jadi $2c + 6 = 30$ dan $c = 12$. Lalu $3b = 18$, jadi $b = 6$.
:::

## Jebakan umum | Salah menerjemahkan

:::jebakan
### Hurufnya dikira barangnya
salah: $x$ adalah bakso
benar: $x$ adalah harga semangkuk bakso, dalam ribu rupiah
### Menyederhanakan sebagian
salah: $10x + 20y + 20z = 1000$ menjadi $x + 2y + 2z = 1000$
benar: Hasilnya $x + 2y + 2z = 100$
Ruas kanannya juga harus dibagi.
### Tertukar siapa yang lebih besar
salah: $a$ lebih besar 5 daripada $c$, jadi $a + 5 = c$
benar: $a = c + 5$
:::

## Cek | Uji pemahamanmu

:::cek
Penjualan 5 tiket dewasa, 15 remaja, dan 10 anak menghasilkan Rp450.000. Dengan harga $x$, $y$, dan $z$ ribu rupiah, persamaan sederhananya …

- [ ] $x + 3y + 2z = 450$
- [x] $x + 3y + 2z = 90$
- [ ] $5x + 3y + 2z = 90$
- [ ] $x + 15y + 10z = 90$

Petunjuk: Semua suku habis dibagi 5.
Pembahasan: $5x + 15y + 10z = 450$ dibagi 5 menjadi $x + 3y + 2z = 90$. Pilihan pertama lupa membagi ruas kanan.
:::

:::cek
Harga 1 pulpen, 1 buku, dan 1 penggaris Rp10.000. Harga 1 pulpen dan 2 penggaris Rp7.000. Harga 3 pulpen dan 1 buku Rp14.000. Harga satu buku adalah …

- [ ] Rp2.000
- [ ] Rp3.000
- [ ] Rp4.000
- [x] Rp5.000

Petunjuk: Dari yang ketiga, $b = 14 - 3p$. Masukkan ke yang pertama.
Pembahasan: $p + 14 - 3p + g = 10$ memberi $g = 2p - 4$. Lalu $p + 2(2p - 4) = 7$, jadi $p = 3$, $g = 2$, dan $b = 5$.
:::

:::cek
"Bilangan pertama 4 lebih kecil daripada dua kali bilangan kedua" ditulis …

- [ ] $a = 4 - 2b$
- [ ] $a - 4 = 2b$
- [x] $a = 2b - 4$
- [ ] $2a = b - 4$

Petunjuk: Coba dengan $b = 10$. Berapa seharusnya $a$?
Pembahasan: Kalau $b = 10$, dua kalinya 20, dan 4 lebih kecil berarti 16. Hanya $a = 2b - 4$ yang menghasilkan 16.
:::
