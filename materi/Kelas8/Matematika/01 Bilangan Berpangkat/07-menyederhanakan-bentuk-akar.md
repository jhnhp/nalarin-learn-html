---
judul: Menyederhanakan Akar
soal: 3, 15
ringkas: Lantai yang sama bisa ditulis dengan dua cara. Tutup dengan ubin yang tepat, dan akarnya menjadi lebih sederhana.
pola: matematika
sampul: gambar/buka-ukur.webp
skrip: berpangkat
---
## Teka-teki | Satu lantai, dua jawaban

![Dua anak berdiri di kedua sisi lantai persegi berwarna biru](gambar/buka-ukur.webp)

Dua anak mengukur sisi lantai persegi seluas 45. Yang satu menulis $\sqrt{45}$, yang lain $3\sqrt5$.

:::tebak siapa
Siapa yang benar?
- Hanya $\sqrt{45}$
- Hanya $3\sqrt5$
- * Keduanya, karena nilainya sama
terbukti: Keduanya sekitar 6,71. Alat di bawah menunjukkan dari mana angka 3 itu.
meleset: Keduanya benar, sekitar 6,71. Alat di bawah menunjukkan dari mana angka 3 itu.
:::

## Cari polanya | Tutup lantainya dengan ubin persegi

:::alat ubin-akar Berapa ubin di satu sisi?
Cari susunan yang luas tiap ubinnya bilangan bulat dan tidak bisa dipecah lagi.
misi: a | Sederhanakan $\sqrt{45}$
misi: b | Sederhanakan $\sqrt{48}$ sampai tidak bisa dipecah lagi
misi: c | Sederhanakan $\sqrt{98}$
:::

## Kenapa begitu | Bilangan kuadrat bisa keluar dari akar

:::svg gambar/ubin-akar.svg
latar: gambar/ubin-akar.webp
Lantai yang sama, dua cara menulis sisinya.
:::

Dari luasnya, sisi lantai $\sqrt{45}$. Dari ubinnya, ada 3 ubin berjajar yang panjangnya $\sqrt5$, yaitu $3\sqrt5$. Angka 3 bisa keluar karena $45 = 9 \times 5$, dan $\sqrt9 = 3$.

## Rumus dan syaratnya | Cari bilangan kuadrat terbesar

:::rumus Akar dari perkalian
$$\sqrt{a \times b} = \sqrt{a} \times \sqrt{b}, \quad a, b \ge 0$$
:::

Cari **bilangan kuadrat terbesar** yang membagi isi akarnya. Yang sering dipakai: 4, 9, 16, 25, 36, 49, 64, 81, dan 100.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Akar 48
Sederhanakan $\sqrt{48}$.
1. Bilangan kuadrat terbesar yang membagi 48 adalah 16, karena $48 = 16 \times 3$.
2. Pisahkan akarnya: $\sqrt{48} = \sqrt{16} \times \sqrt3$.
3. Keluarkan $\sqrt{16} = 4$, sehingga hasilnya $4\sqrt3$.
### Pagar taman
Taman berbentuk persegi luasnya 200 m². Pagarnya dipasang mengelilingi taman. Tulis kelilingnya dalam bentuk akar paling sederhana.
1. Bilangan kuadrat terbesar yang membagi 200 adalah [[100]]
2. Sisinya $\sqrt{200} = k\sqrt2$ dengan $k =$ [[10]]
3. Keliling persegi 4 kali sisinya, jadi angka di depan $\sqrt2$ menjadi [[40]]
### Giliranmu
$\sqrt{147}$ disederhanakan menjadi $k\sqrt3$. Berapa nilai $k$?
jawab: 7
keliru: 49 | 49 masih harus ditarik akarnya sebelum keluar.
keliru: 21 | Bagi 147 dengan 3 dulu, lalu tarik akar hasilnya.
bahas: $147 = 49 \times 3$, jadi $\sqrt{147} = 7\sqrt3$.
:::

Dengan $\sqrt2 \approx 1,414$, pagar taman tadi kira-kira 56,6 m.

## Jebakan umum | Kapan akar boleh dipecah

:::jebakan
### Akar dari penjumlahan
salah: $\sqrt{9 + 16} = 3 + 4$
benar: $\sqrt{9 + 16} = \sqrt{25} = 5$
Akar hanya boleh dipecah pada perkalian dan pembagian.
### Berhenti terlalu cepat
salah: Berhenti di $2\sqrt{12}$
benar: $\sqrt{48} = 4\sqrt3$
$2\sqrt{12}$ nilainya benar, tetapi 12 masih bisa dibagi 4.
:::

## Cek | Uji pemahamanmu

:::cek
Bentuk paling sederhana dari $\sqrt{108}$ adalah …

- [ ] $2\sqrt{27}$
- [ ] $3\sqrt{12}$
- [ ] $36\sqrt3$
- [x] $6\sqrt3$

Petunjuk: Apakah 108 bisa dibagi 36?
Pembahasan: $108 = 36 \times 3$, jadi $\sqrt{108} = 6\sqrt3$. Dua pilihan pertama nilainya sama, tetapi isi akarnya masih bisa disederhanakan. Pada $36\sqrt3$, angka 36 lupa ditarik akarnya.
:::

:::cek
Nilai dari $\sqrt{36 + 64}$ adalah …

- [x] 10
- [ ] 14
- [ ] 50
- [ ] 100

Petunjuk: Jumlahkan dulu isi akarnya.
Pembahasan: $\sqrt{36 + 64} = \sqrt{100} = 10$. Angka 14 muncul kalau akarnya dipecah menjadi $6 + 8$, padahal akar tidak boleh dipecah pada penjumlahan.
:::

:::cek
Bentuk $3\sqrt6$ sama dengan …

- [x] $\sqrt{54}$
- [ ] $\sqrt{18}$
- [ ] $\sqrt{162}$
- [ ] $\sqrt{324}$

Petunjuk: Ubah 3 menjadi akar dulu.
Pembahasan: $3 = \sqrt9$, jadi $3\sqrt6 = \sqrt{9 \times 6} = \sqrt{54}$.
:::
