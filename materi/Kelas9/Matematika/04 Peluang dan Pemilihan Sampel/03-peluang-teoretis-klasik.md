---
judul: Menghitung Peluang
soal: 3, 8, 10, 11
ringkas: Kamu ingin permen merah, tetapi matamu tertutup. Toples mana yang sebaiknya dipilih?
pola: matematika
sampul: gambar/dua-toples.webp
skrip: peluang
---
## Teka-teki | Toples mana yang kamu pilih?

![Dua toples berisi permen merah dan kuning](gambar/dua-toples.webp)

Toples kiri berisi 4 permen merah dan 8 kuning. Toples kanan berisi 3 merah dan 4 kuning. Kamu mengambil satu permen dengan mata tertutup.

:::tebak toples
Toples mana yang lebih mungkin memberimu permen merah?
- Toples kiri
- * Toples kanan
- Sama saja
terbukti: Di kiri merahnya 4 dari 12, kira-kira 0,33. Di kanan 3 dari 7, kira-kira 0,43.
meleset: Bandingkan bagiannya, bukan banyaknya. Di kiri merahnya 4 dari 12, kira-kira 0,33. Di kanan 3 dari 7, kira-kira 0,43.
:::

## Cari polanya | Isi toplesmu sendiri

:::alat toples Atur isinya
Geser banyak permennya, lalu baca peluang terambilnya yang merah.
misi: seperempat | Buat peluang merah $\frac{1}{4}$
misi: lain | Buat $\frac{1}{4}$ sekali lagi dengan isi yang berbeda
misi: dua | Pakai 2 permen merah saja, tetapi buat peluangnya lebih dari $\frac{1}{2}$
:::

## Kenapa begitu | Semua hasil harus sama mungkin

:::svg gambar/dua-roda.svg
latar: gambar/dua-roda.webp
Kedua roda punya tiga warna. Peluang merahnya $\frac{1}{3}$ di roda kiri saja, karena hanya di situ ketiga bagiannya sama besar.
:::

## Rumus dan syaratnya | Bagian dari semua hasil

:::rumus Peluang teoretis
$$P(A) = \frac{n(A)}{n(S)}$$
Syaratnya, semua hasil di $S$ **sama mungkin**. Nilai $P(A)$ selalu dari 0 sampai 1.
:::

| Peluang | Artinya |
|---|---|
| 0 | mustahil |
| 0,5 | terjadi dan tidak terjadi sama mungkinnya |
| 1 | pasti |

Peluang boleh ditulis sebagai pecahan, desimal, atau persen: $\frac{3}{4} = 0,75 = 75\%$.

## Contoh bertahap | Huruf, bilangan, dan tanggal

:::bertahap
### Kartu huruf
Huruf-huruf pada kata KATAK ditulis di lima kartu. Satu kartu diambil acak. Berapa peluang terambil huruf K?
1. Yang sama mungkin adalah kartunya, bukan hurufnya. Kartunya ada 5.
2. Kartu berhuruf K ada 2, jadi peluangnya $\frac{2}{5}$.
### Kelipatan 6
Sebuah bilangan dipilih acak dari 10 sampai 29. Berapa peluang terpilih kelipatan 6?
1. Banyak bilangannya $29 - 10 + 1 = {}$ [[20]].
2. Kelipatan 6 di antaranya 12, 18, dan 24, jadi $n(A) = {}$ [[3]].
3. Peluangnya $\frac{3}{20} = {}$ [[0,15]].
### Giliranmu
Satu tanggal di bulan Juni dipilih acak. Berapa peluang tanggal itu memuat angka 2? Tulis dalam desimal.
jawab: 0,4
keliru: 0,1 | Tanggal 20 sampai 29 semuanya memuat angka 2.
keliru: 12 | Itu banyak tanggalnya. Bagi dengan banyak hari di bulan Juni.
bahas: Tanggal yang memuat angka 2 adalah 2, 12, dan 20 sampai 29, jadi ada 12. Bulan Juni punya 30 hari: $\frac{12}{30} = 0,4$.
:::

## Jebakan umum | Dua hasil belum tentu setengah

:::jebakan
### Ya atau tidak
salah: Hasilnya terpilih atau tidak terpilih, jadi peluangnya $\frac{1}{2}$
benar: Satu dari 30 siswa diundi, jadi peluang terpilih $\frac{1}{30}$
Banyak hasil hanya boleh dihitung kalau semuanya sama mungkin.
### Bilangan 1 dikira prima
salah: Bilangan prima di bawah 10 ada 5: 1, 2, 3, 5, dan 7
benar: Bilangan prima di bawah 10 ada 4: 2, 3, 5, dan 7
Bilangan 1 hanya punya satu faktor. Kalau daftarnya keliru, peluangnya ikut keliru.
:::

## Cek | Uji pemahamanmu

:::cek
Roda dibagi menjadi 10 bagian sama besar yang bernomor 1 sampai 10. Peluang jarumnya berhenti di kelipatan 4 adalah …

- [ ] $\frac{1}{10}$
- [x] $\frac{1}{5}$
- [ ] $\frac{1}{4}$
- [ ] $\frac{2}{5}$

Petunjuk: Nomor di roda hanya sampai 10.
Pembahasan: Kelipatan 4 di roda itu 4 dan 8, jadi peluangnya $\frac{2}{10} = \frac{1}{5}$.
:::

:::cek
Adik, kakak, dan ayah berdiri berjajar dengan urutan acak. Peluang adik berada di tengah adalah …

- [x] $\frac{1}{3}$
- [ ] $\frac{1}{6}$
- [ ] $\frac{1}{2}$
- [ ] $\frac{2}{3}$

Petunjuk: Daftarkan semua urutannya.
Pembahasan: Ada $3 \times 2 \times 1 = 6$ urutan. Adik berada di tengah pada 2 urutan, jadi peluangnya $\frac{2}{6} = \frac{1}{3}$.
:::

:::cek
Kantong berisi 6 bola hijau dan beberapa bola putih. Peluang terambil bola hijau $\frac{3}{8}$. Banyak bola putihnya …

- [ ] 2
- [ ] 8
- [ ] 16
- [x] 10

Petunjuk: Ubah $\frac{3}{8}$ menjadi pecahan yang pembilangnya 6.
Pembahasan: $\frac{3}{8} = \frac{6}{16}$, jadi semua bolanya ada 16. Bola putihnya $16 - 6 = 10$.
:::
