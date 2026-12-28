---
judul: Tangki Bocor
soal: 14 | 14 | 17, 18
ringkas: Makin dalam lubangnya, makin deras airnya. Namun, pancaran terjauh berasal dari lubang di tengah.
pola: sains
sampul: gambar/tandon.webp
skrip: dinamis
---

## Masalah | Tandon yang bocor

![Tandon air jingga di atas tiang bata bocor di dindingnya. Air memancar mendatar lalu jatuh ke ember, dan seorang anak memperhatikannya](gambar/tandon.webp)

Tandon di halaman bocor, dan embernya harus tepat di tempat air jatuh.

:::tanya
Bisakah letak ember dihitung sebelum airnya memancar?
:::

## Tebak dulu | Tiga lubang

:::tebak tiga-lubang
Sebuah tangki penuh air punya tiga lubang: dekat muka air, tepat di tengah, dan dekat lantai. Air dari lubang mana yang jatuh paling jauh?
- dekat muka air
- * tepat di tengah
- dekat lantai
terbukti: Air dari lubang bawah memang paling deras, tetapi ia terlalu cepat menyentuh lantai.
meleset: Yang di tengah. Air dari lubang bawah memang paling deras, tetapi ia terlalu cepat menyentuh lantai.
:::

## Simulasi | Pindahkan lubangnya

:::alat tangki Satu lubang, banyak pancaran
Geser lubangnya naik dan turun. Pancaran sebelumnya tetap terlihat tipis.
misi: jauh | Coba beberapa lubang. Pancaran mana yang paling jauh?
misi: sama | Temukan dua lubang yang airnya jatuh di tempat yang sama
misi: enam | Buat air keluar dengan laju 6 m/s
:::

## Konsep dan contoh | Laju dan jarak pancaran

:::svg gambar/lubang-tangki.svg
$h_1$ diukur dari muka air ke lubang, $h_2$ dari lubang ke lantai.
:::

:::rumus Teorema Torricelli
$$v = \sqrt{2 g h_1}$$
$$x = 2\sqrt{h_1 h_2}$$

$v$ laju air saat keluar, dan $x$ jarak jatuhnya atau **jangkauan**. Berlaku untuk tangki terbuka dengan lubang yang kecil.
:::

:::info Dari mana rumusnya?
Di muka air dan di lubang, tekanannya sama-sama tekanan udara. Muka air hampir diam, jadi persamaan Bernoulli tinggal $\rho g h_1 = \frac{1}{2}\rho v^2$.

Setelah keluar, air jatuh seperti benda yang dilempar mendatar: $h_2 = \frac{1}{2} g t^2$ dan $x = v t$.
:::

:::contoh Botol berlubang
Botol di atas meja berlubang 20 cm di bawah muka airnya. Lubang itu 45 cm di atas lantai. Berapa jauh airnya jatuh?

1. $v = \sqrt{2 \times 10 \times 0,2} = 2$ m/s.
2. $t = \sqrt{\frac{2 h_2}{g}} = \sqrt{\frac{2 \times 0,45}{10}} = 0,3$ s.
3. $x = v t = 2 \times 0,3 = 0,6$ m.

Jawaban: 0,6 m
:::

:::bertahap
### Menara air
Muka air di menara 7,2 m di atas keran. Berapa laju air yang keluar dari keran?
1. $v = \sqrt{2 \times 10 \times 7,2} = \sqrt{144}$.
2. $v = 12$ m/s.
### Laju dan debit
Keran seluas 3 cm² terpasang 1,8 m di bawah muka air tangki.
1. $v^2 = 2 \times 10 \times 1,8 = 36$, jadi $v =$ [[6]] m/s.
2. $Q = 3 \times 10^{-4} \times 6 = 1,8 \times 10^{-3}$ m³/s, atau [[1,8]] L/s.
### Lubang dekat lantai
Air di sebuah tangki setinggi 2 m. Tangki itu bocor 0,2 m di atas lantai. Berapa jauh airnya jatuh?
jawab: 1,2
satuan: m
keliru: 0,6 | Akarnya sudah benar. Kalikan dengan 2.
keliru: 1,26 | Kedalaman lubang bukan 2 m. Ukur dari muka air ke lubang.
bahas: $h_1 = 2 - 0,2 = 1,8$ m, jadi $x = 2\sqrt{1,8 \times 0,2} = 2 \times 0,6 = 1,2$ m.
:::

## Di dunia nyata | Air dari tandon

:::nyata
### Keran lantai bawah lebih deras
ikon: gedung
Keran di lantai satu lebih jauh di bawah tandon daripada keran di lantai dua. $h_1$-nya lebih besar, jadi airnya lebih deras.
### Tandon yang hampir kosong
ikon: tetes
Saat muka airnya turun, $h_1$ mengecil. Karena itu, pancuran makin lama makin lemah.
:::

:::info Catatan buku
Buku tidak menuliskan rumus ini. Namun, soal nomor 1 dan 2 di halaman 112 hanya bisa dikerjakan dengannya.
:::

## Cek | Uji pemahamanmu

:::cek
Tangki pertama berisi air dan tangki kedua berisi minyak yang lebih ringan. Keduanya bocor 0,5 m di bawah permukaannya. Kalau kekentalannya diabaikan, laju keluarnya …

- [ ] minyak lebih cepat, karena lebih ringan
- [ ] air lebih cepat, karena lebih berat
- [x] sama
- [ ] bergantung pada besar tangkinya

Petunjuk: Apakah massa jenis ada di rumus $v = \sqrt{2 g h_1}$?
Pembahasan: Massa jenis tidak ada di rumusnya. Kedalaman lubangnya sama, jadi lajunya sama.
:::

:::cek
Air keluar 1,4 m/s dari lubang sedalam 0,1 m. Supaya lajunya dua kali, lubangnya harus sedalam …

- [ ] 0,2 m
- [x] 0,4 m
- [ ] 0,8 m
- [ ] 1,4 m

Petunjuk: Laju sebanding dengan akar kedalaman.
Pembahasan: Akar dari 4 adalah 2. Jadi, kedalamannya harus empat kali, yaitu 0,4 m.
:::

:::cek
Air di tangki setinggi 1 m. Air dari lubang setinggi 0,3 m jatuh di sebuah titik. Air dari lubang lain jatuh di titik yang sama. Tinggi lubang itu dari lantai …

- [ ] 0,15 m
- [ ] 0,5 m
- [ ] 0,6 m
- [x] 0,7 m

Petunjuk: Tukar nilai $h_1$ dan $h_2$ di rumus $x$.
Pembahasan: Lubang pertama punya $h_1 = 0,7$ m dan $h_2 = 0,3$ m. Lubang setinggi 0,7 m hanya menukar keduanya, jadi $x$ tetap.
:::
