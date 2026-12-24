---
judul: Vektor di Ruang
soal: 5, 10 | 4, 5, 10 | 5, 10
ringkas: Drone tidak hanya bergerak ke timur dan utara, tetapi juga naik. Satu huruf tambahan cukup untuk menuliskannya.
pola: sains
sampul: gambar/obat.webp
skrip: vektor
---

## Masalah | Kiriman ke atap rumah sakit

![Drone membawa kotak obat menuju atap rumah sakit yang bertanda H, disambut seorang perawat](gambar/obat.webp)

Dari pangkalan drone, atap rumah sakit ini ada di 20 m ke timur, 60 m ke utara, dan 30 m ke atas.

:::tanya
Berapa jauh drone harus terbang kalau lintasannya lurus?
:::

## Tebak dulu | Lintasan lurus

:::tebak lintasan
Pilih jarak yang menurutmu paling masuk akal.
- 110 m
- * 70 m
- 63 m
terbukti: $\sqrt{20^2 + 60^2 + 30^2} = 70$ m.
meleset: Jaraknya 70 m. Angka 110 m berarti terbang berbelok mengikuti ketiga arah, dan 63 m baru jarak di tanah.
:::

## Simulasi | Menerbangkan drone

:::lab drone gambar/sim-drone.webp Drone pengantar obat
alt: Tampilan simulasi: drone di atap rumah sakit, dengan panah ke timur, ke utara, ke atas, dan panah lurus dari pangkalan
Atur tiga geseran untuk memindahkan drone. Satu petak di tanah panjangnya 10 m.
misi: atap | Daratkan drone di atap rumah sakit
misi: sembilan | Cari posisi yang jaraknya tepat 90 m, dan ketiga komponennya tidak nol
misi: lurus | Buat jarak drone sama dengan ketinggiannya
### Hasil
- Atap rumah sakit tercapai dengan 20 m ke timur, 60 m ke utara, dan 30 m ke atas.
- Jarak 90 m tercapai misalnya dengan 80 m, 40 m, dan 10 m, dalam urutan apa pun.
- Kalau drone naik tepat di atas pangkalan, jaraknya sama dengan ketinggiannya.
:::

## Konsep dan contoh | Huruf ketiga

Arah ke atas punya vektor satuan sendiri, yaitu $\hat{k}$.

:::rumus Vektor di ruang
$$\vec{A} = A_x\hat{i} + A_y\hat{j} + A_z\hat{k}$$
$$|\vec{A}| = \sqrt{A_x^2 + A_y^2 + A_z^2}$$
:::

:::svg gambar/balok-ruang.svg
Pythagoras dipakai dua kali: dulu di tanah, lalu dari tanah ke atap.
:::

:::rumus Vektor satuan searah A
$$\hat{A} = \frac{\vec{A}}{|\vec{A}|}$$

Panjangnya selalu 1. Untuk atap rumah sakit tadi, $\hat{r} = \frac{2\hat{i} + 6\hat{j} + 3\hat{k}}{7}$.
:::

Menjumlahkan, mengurangkan, dan mengalikan dengan bilangan dikerjakan **per huruf**, seperti suku sejenis di aljabar.

:::bertahap
### Kecepatan rata-rata
Dalam 2 s, drone berpindah dari $\vec{r}_1 = 2\hat{i} + 5\hat{j} + \hat{k}$ ke $\vec{r}_2 = 8\hat{i} + 2\hat{j} + 3\hat{k}$ (dalam meter).
1. Perpindahannya $\vec{r}_2 - \vec{r}_1 = 6\hat{i} - 3\hat{j} + 2\hat{k}$ m.
2. Besarnya $\sqrt{36 + 9 + 4} = 7$ m.
3. Besar kecepatan rata-ratanya $7 : 2 = 3,5$ m/s.
### Dikali, lalu dikurangi
Diketahui $\vec{A} = 4\hat{i} - \hat{j} + 3\hat{k}$ dan $\vec{B} = 2\hat{i} - 5\hat{j} - 4\hat{k}$. Hitung $3\vec{A} - \vec{B}$.
1. Suku $\hat{i}$: $3 \times 4 - 2 =$ [[10]].
2. Suku $\hat{j}$: $3 \times (-1) - (-5) =$ [[2]].
3. Suku $\hat{k}$: $3 \times 3 - (-4) =$ [[13]].
### Coba sendiri
Besar gaya $\vec{F} = 4\hat{i} + p\hat{j} - 4\hat{k}$ adalah 9 N, dan $p$ positif. Berapa $p$?
jawab: 7
satuan: N
keliru: 1 | Setiap komponen dikuadratkan dulu, baru dijumlahkan.
keliru: 49 | Itu baru $p^2$.
bahas: $9^2 = 4^2 + p^2 + (-4)^2$, jadi $p^2 = 81 - 32 = 49$ dan $p = 7$ N.
:::

## Di dunia nyata | Bergerak di tiga sumbu

:::nyata
### Drone obat
ikon: jantung
Di Rwanda, [drone mengantar darah dan obat](https://www.itu.int/hub/2020/04/how-medical-delivery-drones-are-improving-lives-in-rwanda/) ke rumah sakit, lalu menjatuhkan kotaknya dengan parasut.
### Printer 3D
ikon: kubus
Setiap perintah gerak printer 3D berisi tiga angka: x, y, dan z. Mesinnya menjalankan ketiganya bersamaan.
:::

## Cek | Uji pemahamanmu

:::cek
Besar vektor $2\hat{i} - 10\hat{j} + 11\hat{k}$ adalah …

- [ ] 3
- [ ] 23
- [x] 15
- [ ] 13

Petunjuk: Tanda minus hilang saat komponennya dikuadratkan.
Pembahasan: $\sqrt{4 + 100 + 121} = \sqrt{225} = 15$.
:::

:::cek
Vektor satuan yang searah dengan $6\hat{j} + 8\hat{k}$ adalah …

- [x] $0,6\hat{j} + 0,8\hat{k}$
- [ ] $\hat{j} + \hat{k}$
- [ ] $6\hat{j} + 8\hat{k}$
- [ ] $\frac{6\hat{j} + 8\hat{k}}{14}$

Petunjuk: Bagi vektornya dengan panjangnya.
Pembahasan: Panjangnya $\sqrt{36 + 64} = 10$, jadi setiap komponennya dibagi 10.
:::

:::cek
Kalau $\vec{P} = 5\hat{i} - 2\hat{k}$ dan $\vec{Q} = -\hat{i} + 3\hat{j} - 6\hat{k}$, maka $\vec{P} - \vec{Q}$ adalah …

- [ ] $4\hat{i} + 3\hat{j} - 8\hat{k}$
- [x] $6\hat{i} - 3\hat{j} + 4\hat{k}$
- [ ] $6\hat{i} + 3\hat{j} + 4\hat{k}$
- [ ] $4\hat{i} - 3\hat{j} - 8\hat{k}$

Petunjuk: Huruf yang tidak ditulis komponennya nol.
Pembahasan: Suku $\hat{i}$: $5 - (-1) = 6$. Suku $\hat{j}$: $0 - 3 = -3$. Suku $\hat{k}$: $-2 - (-6) = 4$.
:::
