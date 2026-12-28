---
judul: Desimal Berhenti dan Desimal Berulang
soal: 6
ringkas: Kalkulator menulis 0,3333333 untuk 1 dibagi 3. Ke mana angka-angka sisanya?
pola: matematika
sampul: gambar/kalkulator.webp
skrip: pecahan
---
## Teka-teki | Layar yang kehabisan tempat

![Kalkulator menampilkan angka 0.3333333 di samping kue yang terbagi tiga sama besar](gambar/kalkulator.webp)

Kue dibagi tiga sama besar. Kalkulator menghitung 1 : 3. Di layarnya, titik berarti koma.

:::tebak tepat
Apakah 0,3333333 di layar itu tepat sama dengan $\frac{1}{3}$?
- Ya, tepat sama
- * Tidak, sedikit lebih kecil
- Tidak, sedikit lebih besar
terbukti: Kalikan 3, hasilnya 0,9999999. Masih kurang sedikit dari 1, karena angka 3 seharusnya tidak pernah berhenti.
meleset: Kalikan 0,3333333 dengan 3. Hasilnya 0,9999999, masih kurang sedikit dari 1. Angka 3 seharusnya tidak pernah berhenti.
:::

## Cari polanya | Ikuti sisanya

:::alat roda Lingkaran sisa pembagian
Setiap langkah menghasilkan satu angka di belakang koma dan satu sisa baru.
misi: tujuh | Bagi 1 dengan 7 sampai angkanya ketahuan berulang
misi: henti | Temukan tiga penyebut yang pembagiannya berhenti
misi: panjang | Selain 7, temukan penyebut yang enam angkanya berulang
:::

## Kenapa begitu | Sisanya terbatas

Kalau dibagi 7, sisanya hanya mungkin 0 sampai 6. Begitu sisanya 0, pembagiannya berhenti. Kalau tidak pernah 0, suatu saat ada sisa yang muncul lagi. Sejak itu angkanya berulang.

| Pecahan paling sederhana | Faktor prima penyebut | Desimalnya |
|---|---|---|
| $\frac{1}{8}$ | 2 | berhenti |
| $\frac{7}{20}$ | 2 dan 5 | berhenti |
| $\frac{5}{6}$ | 2 dan 3 | berulang |
| $\frac{1}{7}$ | 7 | berulang |

Desimalnya berhenti hanya kalau faktor prima penyebutnya 2 dan 5 saja, karena $10 = 2 \times 5$.

## Rumus dan syaratnya | Kembali menjadi pecahan

:::rumus Angka yang berulang sejak di belakang koma
$$0,777\ldots = \frac{7}{9} \qquad 0,2727\ldots = \frac{27}{99}$$

Satu angka berulang: per 9. Dua angka berulang: per 99.
:::

:::svg gambar/himpunan.svg
Bilangan irasional punya desimal yang tidak berhenti dan tidak berulang.
:::

:::info Catatan buku
Di halaman 46, angka $\pi$ tertulis 3,141592564… Yang benar 3,141592653…
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Pecahan ke desimal
Tulis $\frac{5}{11}$ sebagai desimal.
1. $50 = 4 \times 11 + 6$. Angka pertamanya 4, sisanya 6.
2. $60 = 5 \times 11 + 5$. Angka keduanya 5, dan sisanya 5 lagi.
3. Jadi angka 45 berulang: $\frac{5}{11} = 0,4545\ldots$
### Desimal ke pecahan
Tulis 0,2727… sebagai pecahan paling sederhana.
1. Dua angka berulang, jadi $\frac{27}{99}$.
2. FPB dari 27 dan 99 adalah [[9]].
3. Hasilnya 3 per [[11]].
### Giliranmu
$\frac{1}{7} = 0,142857142857\ldots$ Angka ke-20 di belakang koma adalah …
jawab: 4
keliru: 2 | Itu sisa dari $20 : 6$. Ambil angka kedua dari 142857.
keliru: 7 | Itu angka ke-18. Lanjutkan dua angka lagi.
keliru: 1 | Itu angka ke-19. Maju satu angka lagi.
bahas: Yang berulang 6 angka. $20 = 3 \times 6 + 2$, jadi ambil angka kedua dari 142857, yaitu 4.
:::

## Jebakan umum | Hampir sama belum tentu sama

:::jebakan
### Sepertiga ditulis 0,3
salah: $\frac{1}{3} = 0,3$
benar: $\frac{1}{3} = 0,333\ldots$
0,3 adalah tiga persepuluh, sedikit di bawah sepertiga.
### Semua tanda akar dikira irasional
salah: $\sqrt{25}$ irasional karena memakai akar
benar: $\sqrt{25} = 5$, jadi rasional
Hitung dulu akarnya, baru tentukan.
:::

## Cek | Uji pemahamanmu

:::cek
Pecahan mana yang desimalnya berhenti?

- [ ] $\frac{7}{12}$
- [ ] $\frac{4}{21}$
- [ ] $\frac{5}{18}$
- [x] $\frac{9}{15}$

Petunjuk: Sederhanakan dulu, lalu lihat faktor prima penyebutnya.
Pembahasan: $\frac{9}{15} = \frac{3}{5} = 0,6$. Penyebut yang lain masih punya faktor 3 atau 7 setelah disederhanakan.
:::

:::cek
Bentuk pecahan dari 0,444… adalah …

- [ ] $\frac{2}{5}$
- [x] $\frac{4}{9}$
- [ ] $\frac{11}{25}$
- [ ] $\frac{1}{4}$

Petunjuk: Satu angka yang berulang.
Pembahasan: Satu angka berulang ditulis per 9, jadi $\frac{4}{9}$. Coba bagi: $4 : 9 = 0,444\ldots$ Sedangkan $\frac{2}{5}$ tepat 0,4.
:::

:::cek
Mana yang bilangan irasional?

- [ ] $\sqrt{49}$
- [ ] $\frac{22}{7}$
- [x] $\sqrt{10}$
- [ ] 0,313131…

Petunjuk: Singkirkan yang bisa ditulis sebagai pecahan.
Pembahasan: $\sqrt{49} = 7$, $\frac{22}{7}$ sudah berbentuk pecahan, dan $0,313131\ldots = \frac{31}{99}$. Desimal $\sqrt{10}$ tidak berhenti dan tidak berulang.
:::
