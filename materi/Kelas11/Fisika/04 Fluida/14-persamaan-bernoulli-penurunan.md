---
judul: Persamaan Bernoulli
soal: 6 | 13 | 6, 13, 20
ringkas: Saat air dipercepat atau dinaikkan, tekanannya turun. Jumlah ketiga energinya tetap.
pola: sains
sampul: gambar/dua-kapal.webp
skrip: dinamis
---

## Masalah | Dua kapal yang saling tertarik

![Kapal penumpang besar bercerobong empat dan kapal perang yang lebih kecil berlayar sejajar, sangat berdekatan](gambar/dua-kapal.webp)

Tahun 1911, kapal penumpang Olympic dan kapal perang Hawke berlayar sejajar. Haluan Hawke tiba-tiba berbelok ke arah Olympic, lalu menabraknya. [Sumber: Wikipedia](https://en.wikipedia.org/wiki/Olympic%E2%80%93Hawke_collision)

:::tanya
Apa yang mendorong Hawke ke arah kapal besar itu?
:::

## Tebak dulu | Tekanan di bagian yang sempit

:::tebak tekanan-sempit
Air mengalir makin cepat saat masuk ke bagian pipa yang sempit. Tekanan airnya di sana …
- lebih besar, karena airnya terjepit
- sama saja
- * lebih kecil
terbukti: Air hanya bisa dipercepat kalau tekanan di belakangnya lebih besar daripada di depannya.
meleset: Tekanannya lebih kecil. Air hanya bisa dipercepat kalau tekanan di belakangnya lebih besar daripada di depannya.
:::

## Simulasi | Dua tabung penunjuk tekanan

:::alat bernoulli Tabung tegak dan batang energi
Makin besar tekanan air, makin tinggi air di tabung tegaknya. Ubah luas dan tinggi bagian kanan.
misi: sempit | Sempitkan bagian kanan tanpa menaikkannya. Ke mana perginya tekanan?
misi: naik | Turunkan tekanan di kanan 1,5 kPa hanya dengan menaikkan pipanya
misi: lebih | Buat tekanan di kanan lebih besar daripada di kiri
:::

## Konsep dan contoh | Tekanan berubah menjadi gerak

:::svg gambar/dorongan.svg
Tekanan di belakang lebih besar daripada di depan. Selisih itulah yang mempercepat air.
:::

:::rumus Persamaan Bernoulli
$$p + \frac{1}{2}\rho v^2 + \rho g h = \text{tetap}$$

$p$ tekanan, $\frac{1}{2}\rho v^2$ energi gerak (kinetik), dan $\rho g h$ energi ketinggian. Semuanya dihitung untuk tiap m³ fluida ideal. Suku $\frac{1}{2}\rho v^2$ juga disebut **tekanan dinamik**.
:::

:::info Dari mana rumusnya?
Selisih tekanan melakukan usaha pada air bervolume $V$. Usaha itu menjadi energi gerak dan energi ketinggian:

$$(p_1 - p_2)V = \frac{1}{2}\rho V (v_2^2 - v_1^2) + \rho V g (h_2 - h_1)$$

Bagi semuanya dengan $V$, lalu kumpulkan yang bernomor sama.
:::

:::contoh Pipa mendatar
Air mengalir 3 m/s dengan tekanan 150 kPa, lalu masuk ke bagian sempit dan menjadi 5 m/s. Berapa tekanannya di sana?

1. Pipanya mendatar, jadi $\rho g h$ tidak berubah.
2. Energi geraknya bertambah $\frac{1}{2} \times 1000 \times (25 - 9) = 8000$ Pa, atau 8 kPa.
3. Tekanannya turun sebanyak itu: $p_2 = 150 - 8 = 142$ kPa.

Jawaban: 142 kPa
:::

:::bertahap
### Naik ke lantai atas
Air bertekanan 200 kPa naik 5 m lewat pipa yang luasnya tetap. Berapa tekanannya di atas?
1. Luasnya tetap, jadi lajunya tetap.
2. Kenaikannya memakai $1000 \times 10 \times 5 = 50000$ Pa, atau 50 kPa.
3. $p_2 = 200 - 50 = 150$ kPa.
### Pipa mendatar yang menyempit
Air bertekanan 100 kPa mengalir 1 m/s, lalu menjadi 5 m/s.
1. $\frac{1}{2} \times 1000 \times (25 - 1) =$ [[12000]] Pa, atau 12 kPa.
2. Tekanannya turun menjadi $100 - 12 =$ [[88]] kPa.
### Menyempit sekaligus naik
Air bertekanan 250 kPa mengalir 1 m/s. Pipanya naik 6 m dan menyempit, sehingga lajunya menjadi 3 m/s. Berapa tekanannya di atas?
jawab: 186
satuan: kPa
keliru: 190 | Pipanya juga menyempit. Kurangi lagi karena airnya dipercepat.
keliru: 246 | Pipanya juga naik 6 m. Kurangi lagi karena ketinggiannya.
bahas: Percepatannya memakai $\frac{1}{2} \times 1000 \times (9 - 1) = 4000$ Pa. Kenaikannya memakai $1000 \times 10 \times 6 = 60000$ Pa. Jadi $250 - 4 - 60 = 186$ kPa.
:::

## Di dunia nyata | Celah yang menarik

:::nyata
### Olympic dan Hawke
ikon: gelombang
Air mengalir lebih cepat di celah antara kedua kapal. Tekanannya di sana turun, jadi air di sisi luar mendorong kedua kapal saling mendekat.
### Coba: dua kertas
ikon: penggaris
Pegang dua helai kertas sejajar, lalu tiup celahnya. Keduanya merapat, bukan menjauh.
### Botol penyemprot
ikon: corong
Udara dipercepat di leher penyemprot, jadi tekanannya turun. Udara di dalam botol lalu mendorong cairan naik lewat pipa kecil, dan cairan itu tersembur menjadi kabut.
:::

:::info Catatan buku
Di halaman 111, setelah semua dibagi $V$, buku masih menulis $\frac{1}{2}(\rho V)v^2$. $V$-nya seharusnya sudah hilang, tinggal $\frac{1}{2}\rho v^2$.
:::

## Cek | Uji pemahamanmu

:::cek
Di pipa mendatar yang menyempit, energi gerak air bertambah. Tambahan energi itu berasal dari …

- [ ] gravitasi
- [x] tekanan, yang turun di bagian sempit
- [ ] dinding pipa
- [ ] debit, yang bertambah di bagian sempit

Petunjuk: Lihat batang energi di simulasi. Bagian mana yang memendek?
Pembahasan: Panjang seluruh batangnya tetap. Saat bagian gerak memanjang, bagian tekanan memendek.
:::

:::cek
Pipa dengan diameter tetap naik dari lantai satu ke lantai dua. Dibanding di lantai satu, air di lantai dua …

- [ ] lajunya lebih kecil, tekanannya sama
- [ ] laju dan tekanannya lebih kecil
- [ ] lajunya sama, tekanannya lebih besar
- [x] lajunya sama, tekanannya lebih kecil

Petunjuk: Tentukan lajunya dulu dari persamaan kontinuitas.
Pembahasan: Luasnya tetap, jadi lajunya tetap. $\rho g h$ bertambah, jadi tekanannya harus turun.
:::

:::cek
Angin kencang bertiup di atas atap seng, sedangkan udara di dalam rumah diam. Atap itu bisa terangkat, karena …

- [x] tekanan di atas atap lebih kecil daripada di dalam rumah
- [ ] tekanan di atas atap lebih besar daripada di dalam rumah
- [ ] udara di dalam rumah menjadi lebih ringan
- [ ] angin membuat massa atap berkurang

Petunjuk: Udara di sisi mana yang bergerak lebih cepat?
Pembahasan: Udara yang dipercepat melewati atap bertekanan lebih kecil. Udara diam di dalam rumah mendorong atap ke atas.
:::
