---
judul: Tiga Persamaan, Tiga Bidang
ringkas: Persamaan dengan tiga huruf bisa digambar sebagai bidang datar. Tempat ketiganya bertemu adalah penyelesaiannya.
pola: matematika
sampul: gambar/pojok-ruang.webp
lama: kasus-khusus-spltv
---

## Teka-teki | Satu titik di pojok kamar

![Pojok kamar tempat lantai dan dua dinding bertemu, ditandai bola merah](gambar/pojok-ruang.webp)

Lantai kamar ini datar, begitu juga kedua dindingnya. Bola merah berada tepat di pojoknya.

:::tebak pojok
Berapa titik yang terletak di lantai dan di kedua dinding sekaligus?
- * Satu
- Banyak, sepanjang satu garis
- Tidak ada
terbukti: Dua dinding bertemu di satu garis tegak, dan garis itu menembus lantai di satu titik.
meleset: Hanya satu. Dua dinding bertemu di satu garis tegak, dan garis itu menembus lantai di satu titik.
:::

## Cari polanya | Geser satu bidangnya

Sekarang ganti lantai dan dinding dengan tiga persamaan. Setiap persamaan menjadi satu bidang.

:::lab tiga-bidang gambar/sim-tiga-bidang.webp Tiga bidang di dalam kubus
alt: Tampilan simulasi: bidang biru, hijau, dan jingga di dalam kubus, bertemu di satu titik merah
Putar kubusnya, lalu geser bidang jingga.
misi: titik | Buat ketiganya bertemu di (1, 1, 1)
misi: garis | Buat ketiganya bertemu di satu garis
misi: kosong | Buat susunan yang tidak punya titik temu
### Hasil
- Tiga bidang yang arahnya berlainan bertemu di satu titik.
- Kalau bidang ketiga memuat garis temu dua bidang lain, penyelesaiannya seluruh garis itu.
- Kalau ada bidang yang sejajar, atau garis temunya sejajar, tidak ada titik yang memenuhi ketiganya.
:::

## Kenapa begitu | Satu titik, tiga persamaan yang benar

Semua titik di bidang biru membuat persamaan biru benar. Jadi titik yang berada di ketiga bidang membuat ketiga persamaannya benar **sekaligus**. Itulah arti penyelesaian sebuah sistem.

## Rumus dan syaratnya | Bentuk umumnya

:::definisi Sistem persamaan linear tiga variabel
$$a_1x + b_1y + c_1z = d_1$$
$$a_2x + b_2y + c_2z = d_2$$
$$a_3x + b_3y + c_3z = d_3$$
Penyelesaiannya adalah $(x, y, z)$ yang memenuhi ketiganya.
:::

Setiap huruf berpangkat satu dan tidak saling dikalikan. Jadi $x^2 + y + z = 5$ dan $xy + z = 5$ bukan persamaan linear.

Tanpa menggambar pun, banyaknya penyelesaian terlihat saat huruf-hurufnya dihilangkan:

| Yang tersisa | Artinya |
|---|---|
| Satu nilai, misalnya $x = 3$ | Tepat satu penyelesaian |
| $0 = 5$ yang selalu salah | Tidak ada penyelesaian |
| Selalu benar, yaitu $0 = 0$, tanpa pertentangan lain | Tak hingga banyak penyelesaian |

## Contoh bertahap | Memeriksa dan mengenali

:::bertahap
### Memeriksa penyelesaian
Apakah $(2, -1, 3)$ penyelesaian dari $x + y + z = 4$, $2x - y + z = 8$, dan $x + 3y - z = -4$?
1. Yang pertama: $2 - 1 + 3 = 4$, benar.
2. Yang kedua: $4 + 1 + 3 = 8$, benar.
3. Yang ketiga: $2 - 3 - 3 = -4$, benar. Jadi $(2, -1, 3)$ penyelesaiannya.
### Dua persamaan yang bertentangan
Sebuah sistem memuat $x + y + z = 4$ dan $2x + 2y + 2z = 13$. Berapa banyak penyelesaiannya?
1. Kalikan yang pertama dengan 2. Ruas kanannya menjadi [[8]].
2. Kurangi dengan persamaan kedua. Ruas kirinya habis menjadi [[0]], dan ruas kanannya $-5$.
3. $0 = -5$ selalu salah, jadi banyak penyelesaiannya [[0|tidak ada|nol]].
### Bidang yang berimpit
Persamaan $x + 2y - z = 5$ dan $3x + 6y - 3z = k$ menggambarkan bidang yang sama. Berapa nilai $k$?
jawab: 15
keliru: 5 | Semua koefisien di ruas kiri dikalikan 3. Ruas kanannya juga harus.
keliru: 8 | Dikalikan 3, bukan ditambah 3.
bahas: Ruas kiri yang kedua tiga kali ruas kiri yang pertama. Supaya bidangnya sama, $k = 3 \times 5 = 15$.
:::

## Jebakan umum | Terlalu cepat menyimpulkan

:::jebakan
### Hanya memeriksa satu persamaan
salah: $(2, 2, 0)$ memenuhi $x + y + z = 4$, jadi itu penyelesaiannya
benar: Penyelesaian harus memenuhi ketiga persamaan
### Setiap dua bidang bertemu, jadi ketiganya bertemu
salah: Kalau tidak ada bidang yang sejajar, pasti ada titik temunya
benar: Ketiga garis temunya bisa sejajar, seperti rusuk tegak sebuah tenda
:::

## Cek | Uji pemahamanmu

:::cek
Penyelesaian sistem $x + y + z = 2$, $x - y = 4$, dan $x + 2z = 3$ adalah …

- [x] $(3, -1, 0)$
- [ ] $(4, 0, -2)$
- [ ] $(1, -3, 4)$
- [ ] $(2, 0, 0)$

Petunjuk: Masukkan tiap pilihan ke persamaan ketiga dulu.
Pembahasan: $3 + 0 = 3$, $3 - (-1) = 4$, dan $3 - 1 + 0 = 2$. Pilihan $(4, 0, -2)$ memenuhi dua persamaan pertama saja.
:::

:::cek
Dua dari tiga persamaan dalam sebuah sistem menghasilkan $0 = 0$, dan persamaan ketiganya tidak bertentangan dengan yang lain. Banyak penyelesaiannya …

- [ ] tidak ada
- [ ] tepat satu
- [x] tak hingga
- [ ] tepat tiga

Petunjuk: Dua persamaan itu sebenarnya satu bidang yang sama.
Pembahasan: Yang tersisa hanya dua bidang berbeda, dan keduanya bertemu di satu garis. Garis memuat tak hingga banyak titik.
:::

:::cek
Bidang $x + y + z = 1$ dan $x + y + z = 6$ sejajar. Sistem yang memuat keduanya …

- [ ] punya satu penyelesaian
- [x] tidak punya penyelesaian
- [ ] punya tak hingga penyelesaian
- [ ] tergantung persamaan ketiganya

Petunjuk: Bisakah jumlah tiga bilangan yang sama bernilai 1 dan 6 sekaligus?
Pembahasan: Tidak ada titik yang berada di dua bidang sejajar, apa pun bidang ketiganya.
:::
