---
judul: Memutuskan dengan Peluang
ringkas: Hasil tesnya positif, dan tesnya cukup teliti. Ternyata kemungkinan besar orang itu tetap sehat.
pola: matematika
sampul: gambar/tes-cepat.webp
skrip: peluang
---

## Teka-teki | Positif berarti sakit?

![Tiga alat tes cepat di meja laboratorium dengan rak tabung di belakangnya](gambar/tes-cepat.webp)

Suatu penyakit diderita 2% penduduk. Tesnya menemukan 95% orang yang sakit, tetapi 10% orang sehat juga dinyatakan positif. Semua angka contoh.

:::tebak positif
Hasil tes seseorang positif. Seberapa besar peluang ia benar-benar sakit?
- Lebih dari 90%
- Sekitar 50%
- * Kurang dari 20%
terbukti: Orang sehat jauh lebih banyak, jadi positif palsunya juga banyak.
meleset: Hanya sekitar 16%. Orang sehat jauh lebih banyak, jadi positif palsunya juga banyak.
:::

## Cari polanya | Bayangkan seribu orang

:::alat tes Seribu orang dites
Satu titik mewakili satu orang.
misi: tesnya | Dengan 2% yang sakit, buat peluangnya lebih dari 0,5
misi: penyakitnya | Dengan 10% orang sehat dinyatakan positif, buat peluangnya lebih dari 0,5
:::

## Kenapa begitu | Kelompok sehat yang sangat besar

Dari 1.000 orang, hanya 20 yang sakit, dan 19 di antaranya terdeteksi. Yang sehat 980 orang, dan 10% di antaranya, yaitu 98 orang, ikut dinyatakan positif. Titik jingga jauh lebih banyak daripada titik merah.

## Rumus dan syaratnya | Isi tabelnya

| | Positif | Negatif | Jumlah |
|---|:--:|:--:|:--:|
| Sakit | 19 | 1 | 20 |
| Sehat | 98 | 882 | 980 |
| Jumlah | 117 | 883 | 1.000 |

:::rumus Peluang sakit kalau hasilnya positif
$$P(\text{sakit} \mid \text{positif}) = \frac{19}{117} \approx 0,16$$
:::

Peluangnya naik dari 0,02 menjadi 0,16, jadi tesnya tetap berguna. Karena itulah hasil positif biasanya diperiksa lagi dengan tes lain sebelum diputuskan.

## Contoh bertahap | Memutuskan dengan angka

:::bertahap
### Kalau hasilnya negatif
Seseorang dites dan hasilnya negatif. Berapa peluang ia sakit?
1. Yang hasilnya negatif 883 orang.
2. Yang sakit di antaranya hanya 1 orang.
3. Peluangnya $\frac{1}{883} \approx 0,001$. Hasil negatif sangat bisa dipercaya.
### Penyaring surel
Dari 1.000 surel, 200 adalah spam. Penyaring menandai 180 spam dan 16 surel biasa.
1. Surel yang ditandai seluruhnya [[196]].
2. Spam di antaranya [[180]].
3. Jadi peluang surel yang ditandai memang spam kira-kira [[0,92]].
### Membawa payung
Kalau ramalan menyebut hujan, dari 50 hari ternyata hujan turun di 35 hari. Berapa peluang hujan saat ramalannya hujan?
jawab: 0,7|35/50|7/10
keliru: 0,3 | Itu peluang tidak hujan.
keliru: 35 | 35 adalah banyak harinya. Bagi dengan 50.
bahas: $\frac{35}{50} = 0,7$, jadi membawa payung adalah pilihan yang masuk akal.
:::

## Jebakan umum | Dua peluang yang tertukar

:::jebakan
### Teliti dikira pasti
salah: Tesnya menemukan 95% orang sakit, jadi peluang sakit kalau positif juga 95%
benar: Dari yang positif, hanya sekitar 16% yang sakit
95% dihitung dari orang sakit. 16% dihitung dari orang yang hasilnya positif.
### Mengabaikan yang jarang terjadi
salah: Penyakitnya jarang, jadi tesnya tidak berguna
benar: Tesnya menyaring 1.000 orang menjadi 117 orang yang perlu diperiksa lagi
:::

## Cek | Uji pemahamanmu

:::cek
Dari 500 barang, 10 cacat. Alat pemeriksa menandai 9 barang cacat dan 21 barang baik. Peluang barang yang ditandai memang cacat adalah …

- [ ] 0,9
- [x] 0,3
- [ ] 0,02
- [ ] 0,06

Petunjuk: Yang ditandai seluruhnya 30 barang.
Pembahasan: $\frac{9}{30} = 0,3$. Angka 0,9 adalah peluang barang cacat ditandai.
:::

:::cek
Cara yang paling langsung untuk mengurangi positif palsu adalah …

- [x] mengulang yang hasilnya positif dengan tes lain yang lebih teliti
- [ ] mengetes lebih banyak orang sehat
- [ ] menganggap semua hasil positif benar
- [ ] tidak melakukan tes sama sekali

Petunjuk: Orang sehat jarang mendapat dua hasil positif palsu berturut-turut.
Pembahasan: Tes kedua menyaring lagi kelompok yang positif, sehingga orang sehat yang tersisa jauh lebih sedikit.
:::

:::cek
Kalau suatu penyakit makin umum, sedangkan tesnya sama, peluang benar-benar sakit saat hasilnya positif …

- [ ] makin kecil
- [ ] tetap
- [ ] pasti menjadi 1
- [x] makin besar

Petunjuk: Coba geser penggeser pertama di alat.
Pembahasan: Orang sakit bertambah dan orang sehat berkurang, jadi bagian positif yang benar makin besar. Peluangnya tidak menjadi tepat 1 selama masih ada positif palsu.
:::
