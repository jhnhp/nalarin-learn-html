---
judul: Menjumlahkan Lewat Komponen
soal: 7, 13, 17, 18 | 7, 13, 17 | 9, 13, 17, 18
ringkas: Tiga operan bola bisa dijumlahkan tanpa penggaris dan busur. Cukup dua kolom angka.
pola: sains
sampul: gambar/sepak-bola.webp
skrip: vektor
---

## Masalah | Tiga operan

![Tiga anak berbaju merah mengoper bola di lapangan, dengan gawang di sebelah kanan](gambar/sepak-bola.webp)

Gawang lawan ada di kanan. Bola dioper 20 m ke kanan, lalu 15 m dengan arah 90°, lalu 25 m dengan arah 143°.

:::tanya
Setelah tiga operan itu, apakah bolanya lebih dekat ke garis gawang?
:::

## Tebak dulu | Maju atau mundur

:::tebak maju
Dibanding tempat asalnya, jarak bola ke garis gawang sekarang …
- 20 m lebih dekat
- * sama saja
- 20 m lebih jauh
terbukti: Operan ketiga mundur 20 m, sejauh operan pertama maju. Bolanya hanya bergeser 30 m ke samping.
meleset: Sama saja. Operan ketiga mundur 20 m, sejauh operan pertama maju.
:::

## Simulasi | Atur serangannya

:::alat operan Papan taktik
Pilih satu operan, atur jarak dan arahnya, lalu lihat kolomnya di tabel.
misi: teman | Antar bola ke teman yang menunggu, 45 m ke kanan dan 15 m ke atas
misi: kembali | Kembalikan bola ke penendang pertama
misi: datar | Buat jumlah y nol tanpa satu pun operan mendatar
:::

## Konsep dan contoh | Jumlahkan per sumbu

Ketiga operan itu **sebidang**, artinya terletak di satu bidang datar. Jumlahkan komponen x dengan x, dan y dengan y. Cara ini disebut **metode analitis**.

:::rumus Resultan dari komponen
$$R_x = A_x + B_x + C_x$$
$$R_y = A_y + B_y + C_y$$
$$R = \sqrt{R_x^2 + R_y^2}$$
$$\tan\theta = \frac{R_y}{R_x}$$
:::

:::info Catatan buku
Di halaman 18, arah resultan ditulis $\tan\alpha = F_y : F_x$. Yang dibagi seharusnya komponen **resultannya**, $R_y : R_x$.
:::

Di kertas berpetak, hitung petaknya dari pangkal ke ujung panah. Ke kiri dan ke bawah bernilai negatif.

:::svg gambar/tiga-panah-petak.svg
Untuk mengurangkan sebuah vektor, balik dulu tanda kedua komponennya, lalu jumlahkan.
:::

:::bertahap
### Ada sudut tumpul
Cincin ditarik 14 N dengan arah 0° dan $8\sqrt{2}$ N dengan arah 135°. Tentukan resultannya.
1. Gaya pertama hanya punya komponen x, yaitu 14 N.
2. Gaya kedua: $8\sqrt{2}\cos 135^\circ = -8$ dan $8\sqrt{2}\sin 135^\circ = 8$.
3. $R_x = 14 + (-8) = 6$ N dan $R_y = 0 + 8 = 8$ N.
4. $R = \sqrt{6^2 + 8^2} = 10$ N. Arahnya $\tan^{-1}(8 : 6) \approx 53^\circ$.
### Dari kertas berpetak
Jumlahkan ketiga gaya pada gambar di atas.
1. $R_x = 5 + (-3) + 2 =$ [[4]] N.
2. $R_y = 2 + 4 + (-2) =$ [[4]] N.
3. Kedua komponennya sama besar, jadi arahnya [[45]]°.
### Coba sendiri
Dari titik A, bola dioper 24 m ke kanan, 12 m ke atas, lalu 8 m ke kiri. Berapa meter operan lurus yang mengembalikannya ke A?
jawab: 20
satuan: m
keliru: 44 | Itu panjang ketiga operannya. Jumlahkan dulu per sumbu.
keliru: 28 | 16 m dan 12 m saling tegak lurus, jadi tidak bisa langsung dijumlahkan.
bahas: Bola ada di 16 m ke kanan dan 12 m ke atas, jadi jaraknya $\sqrt{16^2 + 12^2} = 20$ m. Operan pulangnya 16 m ke kiri dan 12 m ke bawah.
:::

Arah pulang sering disebut dengan mata angin.

:::svg gambar/mata-angin.svg
**35° dari barat ke selatan**: mulai dari barat, lalu berputar 35° ke arah selatan. Arahnya $180^\circ + 35^\circ = 215^\circ$.
:::

## Di dunia nyata | Menjumlahkan gerak kecil

:::nyata
### Tetikus komputer
ikon: lintasan
Setiap gerakan kecil tetikus dilaporkan sebagai [selisih x dan selisih y](https://developer.mozilla.org/docs/Web/API/MouseEvent/movementX). Letak kursor adalah jumlah semuanya.
### Kapal sebelum ada satelit
ikon: kompas
Navigator mencatat [kecepatan, arah, dan pengaruh arus](https://timeandnavigation.si.edu/multimedia-asset/dead-reckoning-at-sea), lalu menjumlahkannya untuk memperkirakan letak kapal.
:::

## Cek | Uji pemahamanmu

:::cek
Sebuah kotak ditarik 9 N ke timur, 4 N ke barat, dan 12 N ke utara. Besar resultannya …

- [ ] 25 N
- [ ] 17 N
- [ ] 7 N
- [x] 13 N

Petunjuk: Satukan dulu gaya yang sejajar.
Pembahasan: $R_x = 9 - 4 = 5$ N dan $R_y = 12$ N, jadi $R = \sqrt{25 + 144} = 13$ N.
:::

:::cek
Untuk $\vec{A} = 4\hat{i} - 3\hat{j}$, $\vec{B} = -6\hat{i} + \hat{j}$, dan $\vec{C} = \hat{i} + 5\hat{j}$, jumlah ketiganya adalah …

- [ ] $11\hat{i} + 9\hat{j}$
- [x] $-\hat{i} + 3\hat{j}$
- [ ] $\hat{i} - 3\hat{j}$
- [ ] $-\hat{i} + 9\hat{j}$

Petunjuk: Perhatikan tanda setiap komponen.
Pembahasan: Suku $\hat{i}$: $4 - 6 + 1 = -1$. Suku $\hat{j}$: $-3 + 1 + 5 = 3$.
:::

:::cek
Sebuah kapal berada 15 km di barat dan 8 km di selatan pelabuhan. Untuk pulang lurus, ia harus berlayar …

- [x] 17 km, 28° dari timur ke utara
- [ ] 17 km, 28° dari barat ke selatan
- [ ] 23 km, 28° dari timur ke utara
- [ ] 17 km, 62° dari timur ke utara

Petunjuk: Arah pulang kebalikan dari arah berangkat.
Pembahasan: Pulangnya 15 km ke timur dan 8 km ke utara. Jaraknya $\sqrt{225 + 64} = 17$ km, dan $\tan^{-1}(8 : 15) \approx 28^\circ$.
:::
