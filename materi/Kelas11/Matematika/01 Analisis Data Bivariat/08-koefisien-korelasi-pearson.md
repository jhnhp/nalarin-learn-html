---
judul: Koefisien Korelasi
soal: 10 | 9, 14 | 5, 9, 15
ringkas: Dua siswa mengukur meja yang sama dan mendapat kovarians yang berbeda, padahal keduanya benar. Yang dibutuhkan angka tanpa satuan.
pola: matematika
sampul: gambar/pita-ukur.webp
skrip: bivariat
---

## Teka-teki | Dua jawaban, dua-duanya benar

![Pita ukur di atas meja kayu, satu tepinya bersatuan sentimeter dan tepi lainnya inci](gambar/pita-ukur.webp)

Dua siswa mengukur panjang dan lebar lima meja yang sama. Yang memakai sentimeter mendapat kovarians 51,6. Yang memakai inci mendapat 8.

:::tanya
Adakah ukuran hubungan yang hasilnya sama, apa pun satuannya?
:::

## Cari polanya | Tebak angkanya dari titiknya

Ada: **koefisien korelasi**, $r$. Nilainya dari $-1$ (lurus menurun) sampai $1$ (lurus menaik).

:::alat tebakr Berapa r-nya?
misi: satu | Tebak satu gambar dengan selisih paling banyak 0,2
misi: tiga | Tebak tiga gambar dengan selisih paling banyak 0,2
:::

## Kenapa begitu | Satuannya habis dibagi

Kovarians masih membawa satuan $x$ dan $y$. Simpangan bakunya juga. Kalau dibagi, satuannya hilang, dan yang tersisa hanya arah dan rapatnya titik ke garis lurus.

:::svg gambar/skala-r.svg
Tanda menunjukkan arah. Jarak dari nol menunjukkan kekuatan. Tepat $1$ atau $-1$ disebut sempurna.
:::

## Rumus dan syaratnya | Dua bentuk, satu hasil

:::rumus Koefisien korelasi Pearson
$$r = \frac{\text{Cov}(X, Y)}{\sigma_x \times \sigma_y}$$
Kalau datanya lengkap, bentuk ini lebih cepat:
$$r = \frac{SS_{xy}}{\sqrt{SS_{xx} \times SS_{yy}}}$$
:::

| Lambang | Yang dijumlahkan |
|:--|:--|
| $SS_{xy}$ | $(x - \bar{x})(y - \bar{y})$ |
| $SS_{xx}$ | $(x - \bar{x})^2$ |
| $SS_{yy}$ | $(y - \bar{y})^2$ |

:::awas Hanya untuk pola lurus
Titik yang membentuk parabola rapi bisa punya $r$ mendekati 0. Lihat dulu diagram pencarnya.
:::

:::info Catatan buku
Tabel 1.4 di halaman 75 menulis $0,3 < r \le -0,7$. Tanda minusnya keliru, yang benar $0,3 < r \le 0,7$. Halaman 72 menulis Karl Pearson hidup 1895–1980. Itu tahun hidup [anaknya, Egon](https://mathshistory.st-andrews.ac.uk/Biographies/Pearson_Egon.html). Karl Pearson hidup [1857–1936](https://mathshistory.st-andrews.ac.uk/Biographies/Pearson/).
:::

## Contoh bertahap | Dari data dan dari kovarians

:::bertahap
### Kecambah dan lampu
Jaraknya 1, 2, 3, 4, 5 dm dan tingginya 2, 4, 3, 6, 5 cm. Dari [pelajaran kovarians](#kovarians-dan-arah-korelasi), $SS_{xy} = 8$. Berapa $r$?
1. $SS_{xx} = 4 + 1 + 0 + 1 + 4 = 10$.
2. $SS_{yy} = 4 + 0 + 1 + 4 + 1 = 10$.
3. $r = \frac{8}{\sqrt{10 \times 10}} = 0,8$, jadi korelasinya positif kuat.
### Kain yang dijemur
Lama dijemur 0, 1, 2, 3, 4 jam dan beratnya 9, 7, 6, 4, 4 ons. Diketahui $SS_{xy} = -13$ dan $SS_{xx} = 10$.
1. Simpangan beratnya 3, 1, 0, $-2$, $-2$, jadi $SS_{yy} =$ [[18]].
2. Penyebutnya $\sqrt{10 \times 18} = \sqrt{180} \approx 13,4$.
3. $r = \frac{-13}{\sqrt{180}} \approx$ [[-0,97]] (dua angka di belakang koma), jadi korelasinya negatif [[kuat]].
### Dari kovarians
Diketahui $\text{Cov}(X, Y) = 9$, $\sigma_x = 3$, dan $\sigma_y = 6$. Berapa $r$?
jawab: 0,5
keliru: 1 | Simpangan bakunya dikalikan, bukan dijumlahkan.
keliru: 162 | Kovariansnya dibagi, bukan dikali.
bahas: $r = \frac{9}{3 \times 6} = 0,5$, jadi korelasinya positif sedang.
:::

## Jebakan umum | Salah membaca r

:::jebakan
### Tanda dikira kekuatan
salah: $r = 0,3$ lebih kuat daripada $r = -0,9$
benar: $r = -0,9$ lebih kuat, karena lebih jauh dari nol
### Hasil di luar batas dibiarkan
salah: Hasil hitunganku $r = 1,4$, berarti sangat kuat
benar: $r$ tidak pernah lewat dari 1 atau $-1$. Periksa lagi hitungannya
:::

## Cek | Uji pemahamanmu

:::cek
Hubungan linear yang paling lemah ditunjukkan oleh …

- [ ] $r = -0,85$
- [ ] $r = 0,62$
- [ ] $r = -0,55$
- [x] $r = 0,15$

Petunjuk: Abaikan tandanya dulu. Mana yang paling dekat dengan nol?
Pembahasan: Kekuatan dilihat dari jaraknya ke nol. Yang paling dekat 0,15.
:::

:::cek
Tinggi badan semula dicatat dalam meter, lalu diganti ke sentimeter. Koefisien korelasinya dengan berat badan …

- [ ] menjadi 100 kali lipat
- [x] tetap sama
- [ ] menjadi seperseratusnya
- [ ] berubah tanda

Petunjuk: Apa yang terjadi pada satuan saat kovarians dibagi simpangan baku?
Pembahasan: Kovarians dan simpangan bakunya sama-sama menjadi 100 kali lipat, jadi hasil baginya tetap.
:::

:::cek
Sebuah data punya $r = 0$. Yang pasti benar adalah …

- [ ] kedua variabel tidak punya hubungan apa pun
- [ ] semua titiknya sama tinggi
- [x] tidak ada hubungan yang mengikuti garis lurus
- [ ] datanya terlalu sedikit

Petunjuk: $r$ hanya mengukur pola garis lurus.
Pembahasan: Titik yang melengkung bisa punya $r = 0$ walaupun hubungannya jelas.
:::
