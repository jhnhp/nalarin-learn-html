---
judul: Berapa Persen yang Dijelaskan?
soal: | 13 | 12
ringkas: Tinggi setiap orang berbeda. Sebagian perbedaan itu bisa dibaca dari panjang telapak kakinya. Seberapa besar bagiannya?
pola: matematika
sampul: gambar/baki-kelereng.webp
skrip: bivariat
---

## Teka-teki | Empat puluh dari seratus

![Baki kayu berisi seratus kelereng, empat puluh biru dan sisanya abu-abu](gambar/baki-kelereng.webp)

Bayangkan semua perbedaan tinggi badan [149 remaja putri](https://pmc.ncbi.nlm.nih.gov/articles/PMC3227567) sebagai seratus kelereng. Yang biru, sekitar 40 kelereng, bisa dijelaskan oleh panjang telapak kakinya.

:::tebak persen-r
Koefisien korelasi di penelitian itu sekitar 0,64. Dari mana 40 kelereng itu berasal?
- 0,64 dikurangi 0,24
- * 0,64 dikuadratkan
- 0,64 dibagi dua, lalu dibulatkan
terbukti: $0,64^2 \approx 0,41$, sekitar 40 dari 100. Alasannya terlihat di alat berikutnya.
meleset: Dari kuadratnya: $0,64^2 \approx 0,41$, sekitar 40 dari 100. Alasannya terlihat di alat berikutnya.
:::

## Cari polanya | Putar garisnya dari mendatar

Tanpa mengetahui lama latihan, tebakan terbaik untuk setiap pemain adalah rata-ratanya, 5 lemparan. Itulah garis mendatar di awal.

:::alat jelas Kecilkan sisanya
misi: separuh | Hapus sekitar separuh dari kuadrat mula-mula
misi: habis | Hapus sebanyak yang bisa dihapus garis lurus
:::

## Kenapa begitu | Berapa yang berhasil dihapus

Dengan garis mendatar, jumlah kuadrat melesetnya 18. Dengan garis best-fit, yang tersisa 3,6. Jadi yang terhapus $18 - 3,6 = 14,4$, atau 80% dari 18.

Angka 0,8 itu sama dengan kuadrat koefisien korelasinya. Namanya **koefisien determinasi**.

## Rumus dan syaratnya | Kuadratkan r

:::rumus Koefisien determinasi
$$r^2 = 1 - \frac{\text{kuadrat yang tersisa}}{\text{kuadrat mula-mula}}$$
Untuk garis best-fit, hasilnya sama dengan $r$ dikuadratkan.
:::

- $r^2$: bagian variasi $y$ yang dijelaskan oleh $x$.
- $1 - r^2$: sisanya, dari faktor lain atau kebetulan.

:::tips Hitung dengan Excel
Klik titik di diagram pencar, pilih **Add Trendline**, lalu centang **Display Equation** dan **Display R-squared**. Untuk $r$ saja, pakai rumus `=CORREL` dengan dua kolom datanya.
:::

## Contoh bertahap | Dari r ke persen, dan sebaliknya

:::bertahap
### Umur dan harga motor
Koefisien korelasi umur dan harga motor bekas $r = -0,7$ (contoh). Berapa persen variasi harganya dijelaskan oleh umurnya?
1. Kuadratkan: $r^2 = (-0,7)^2 = 0,49$.
2. Jadi 49% variasi harga dijelaskan oleh umur motor.
3. Sisanya $100\% - 49\% = 51\%$ dari faktor lain, misalnya merek dan perawatannya.
### Lama membaca dan kosakata
Koefisien korelasinya $r = 0,5$ (contoh).
1. $r^2 = 0,5^2 =$ [[0,25]].
2. Yang dijelaskan oleh lama membaca [[25]]%.
3. Yang berasal dari faktor lain [[75]]%.
### Dari persen kembali ke r
Sebuah garis best-fit turun ke kanan dan $r^2 = 0,36$. Berapa $r$?
jawab: -0,6
keliru: 0,6 | Garisnya turun, jadi tanda $r$ negatif.
keliru: 0,18 | Cari akarnya, bukan separuhnya.
keliru: -0,18 | Cari akarnya, bukan separuhnya.
bahas: $\sqrt{0,36} = 0,6$. Tanda $r$ sama dengan arah garisnya, jadi $r = -0,6$.
:::

## Jebakan umum | Persen yang keliru

:::jebakan
### r langsung dibaca persen
salah: $r = 0,5$, jadi 50% variasinya dijelaskan
benar: $r^2 = 0,25$, jadi 25% variasinya dijelaskan
### Dijelaskan dikira disebabkan
salah: 80% kemampuan melempar disebabkan oleh latihan
benar: 80% variasinya mengikuti lama latihan. Sebabnya perlu diuji dengan percobaan
:::

## Cek | Uji pemahamanmu

:::cek
Koefisien korelasi panjang ikan dan beratnya $r = 0,9$. Variasi berat yang dijelaskan oleh panjangnya …

- [ ] 90%
- [ ] 9%
- [x] 81%
- [ ] 19%

Petunjuk: Kuadratkan $r$, lalu ubah ke persen.
Pembahasan: $0,9^2 = 0,81 = 81\%$. Sisanya, 19%, dari faktor lain.
:::

:::cek
Jumlah kuadrat meleset dari rata-rata adalah 50. Dari garis best-fit, tersisa 20. Koefisien determinasinya …

- [x] 0,6
- [ ] 0,4
- [ ] 2,5
- [ ] 0,3

Petunjuk: Berapa bagian dari 50 yang berhasil dihapus?
Pembahasan: Yang terhapus $50 - 20 = 30$, jadi $r^2 = \frac{30}{50} = 0,6$.
:::

:::cek
Hubungan lama hujan dan debit sungai punya $r^2 = 0,64$ dan garisnya naik. Koefisien korelasinya …

- [ ] $-0,8$
- [ ] $0,32$
- [ ] $0,64$
- [x] $0,8$

Petunjuk: Cari akarnya, lalu lihat arah garisnya.
Pembahasan: $\sqrt{0,64} = 0,8$, dan garisnya naik, jadi $r = 0,8$.
:::
