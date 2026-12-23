---
judul: Nilai Terbesar dan Terkecil
soal: 15, 17, 18, 19, 20
ringkas: Kandang paling luas, harga paling menguntungkan, dan bola paling tinggi dijawab dengan cara yang sama.
pola: matematika
sampul: gambar/domba-sungai.webp
skrip: kuadrat
---

## Teka-teki | Kandang di tepi sungai

![Kandang domba di tepi sungai; pagarnya hanya di tiga sisi](gambar/domba-sungai.webp)

Ada 60 m pagar untuk membuat kandang persegi panjang. Sisi yang menghadap sungai tidak perlu dipagari.

:::tebak kandang
Ukuran mana yang paling luas?
- $20 \times 20$ m
- * $15 \times 30$ m
- $10 \times 40$ m
terbukti: Luasnya 450 m². Dua yang lain hanya 400 m².
meleset: Yang $15 \times 30$ m luasnya 450 m². Dua yang lain sama-sama 400 m².
:::

## Cari polanya | Pagarnya tetap, luasnya berubah

:::alat kandang Atur lebar kandangnya
Pagarnya selalu 60 m.
misi: dua | Buat kandang 400 m² dengan dua ukuran berbeda
misi: besar | Buat kandang yang paling luas
:::

Dua ukuran yang luasnya sama berada di kiri dan kanan puncak grafik. Luas terbesarnya tepat di tengah.

## Kenapa begitu | Luasnya fungsi kuadrat

Kalau lebarnya $x$, pagar yang tersisa untuk panjangnya $60 - 2x$.

$$L(x) = x(60 - 2x) = -2x^2 + 60x$$

Nilai $a$ negatif, jadi grafiknya punya titik tertinggi. Letaknya $x_p = \frac{60}{4} = 15$, dan luasnya $15 \times 30 = 450$ m².

## Rumus dan syaratnya | Yang ditanya x atau y?

Tulis yang ingin dibuat paling besar atau paling kecil sebagai fungsi kuadrat, lalu cari puncaknya.

| Pertanyaannya | Jawabannya |
|---|---|
| Kapan, ukuran berapa, atau harga berapa | $x_p = -\frac{b}{2a}$ |
| Setinggi, seluas, atau sebesar apa | $y_p = f(x_p)$ |

:::alat jus Harga segelas jus
Di harga Rp8.000 terjual 120 gelas sehari. Setiap harga naik Rp1.000, penjualannya turun 10 gelas. Semua angka contoh.
misi: maks | Cari harga dengan pendapatan terbesar
misi: nol | Cari harga yang membuat tidak ada pembeli
:::

:::alat lempar Bola yang dilempar ke atas
Daerah hijau menunjukkan selama apa bola berada di atas batas.
misi: empatlima | Buat bola mencapai tepat 45 m
misi: dua | Buat bola berada di atas 15 m selama tepat 2 s
:::

## Contoh bertahap | Harga dan ketinggian

:::bertahap
### Harga jus
Tentukan harga jus yang pendapatannya terbesar.
1. Setelah naik $n$ kali, harganya $8 + n$ ribu rupiah dan terjual $120 - 10n$ gelas.
2. $R(n) = (8 + n)(120 - 10n) = -10n^2 + 40n + 960$
3. $n_p = -\frac{40}{2 \times (-10)} = 2$, jadi harganya Rp10.000.
4. $R(2) = 10 \times 100 = 1000$ ribu, jadi pendapatannya Rp1.000.000.
### Selama apa di atas 25 m?
Tinggi sebuah bola $h(t) = -5t^2 + 30t$ meter. Berapa lama bola berada di atas 25 m?
1. Cari saat tingginya tepat 25 m: $-5t^2 + 30t = 25$, atau $t^2 - 6t + 5 = 0$.
2. $(t - 1)(t - 5) = 0$, jadi $t = 1$ dan $t =$ [[5]].
3. Di antara kedua waktu itu bola berada di atas 25 m, yaitu selama [[4]] sekon.
### Setinggi apa?
Berapa tinggi terbesar bola pada contoh sebelumnya?
jawab: 45
satuan: m
keliru: 3 | 3 sekon adalah waktunya. Masukkan ke $h(t)$.
keliru: 30 | 30 adalah kecepatan awalnya, bukan tingginya.
bahas: $t_p = -\frac{30}{2 \times (-5)} = 3$ dan $h(3) = -45 + 90 = 45$ m.
:::

## Jebakan umum | Menulis fungsinya

:::jebakan
### Memagari sisi yang tidak perlu
salah: Pagar 60 m, jadi panjangnya $30 - x$
benar: Sisi sungai tidak dipagari, jadi panjangnya $60 - 2x$
### Berhenti di letak puncak
salah: Pendapatan terbesarnya 2
benar: 2 adalah banyak kenaikan harga. Pendapatannya Rp1.000.000
Baca lagi pertanyaannya setelah selesai menghitung.
:::

## Cek | Uji pemahamanmu

:::cek
Jumlah dua bilangan adalah 18. Hasil kali terbesar yang mungkin adalah …

- [ ] 72
- [ ] 80
- [x] 81
- [ ] 324

Petunjuk: Kalau yang satu $x$, yang lain $18 - x$.
Pembahasan: Hasil kalinya $-x^2 + 18x$, dan puncaknya di $x = 9$. Jadi hasil kali terbesarnya $9 \times 9 = 81$.
:::

:::cek
Keuntungan sebuah usaha $K(x) = -3x^2 + 24x - 20$ juta rupiah, dengan $x$ banyak barang dalam ribuan. Keuntungan terbesar dicapai kalau terjual …

- [x] 4.000 barang
- [ ] 8.000 barang
- [ ] 28.000 barang
- [ ] 28 barang

Petunjuk: Yang ditanyakan banyak barangnya, bukan keuntungannya.
Pembahasan: $x_p = \frac{24}{6} = 4$, jadi 4.000 barang. Keuntungannya $-48 + 96 - 20 = 28$ juta rupiah.
:::

:::cek
Roket mainan meluncur dengan ketinggian $h(t) = -5t^2 + 40t + 2$ meter. Roket itu mencapai titik tertinggi setelah …

- [ ] 2 s
- [x] 4 s
- [ ] 8 s
- [ ] 82 s

Petunjuk: Cari $t_p = -\frac{b}{2a}$.
Pembahasan: $t_p = \frac{40}{10} = 4$. Angka 82 adalah tinggi terbesarnya dalam meter.
:::
