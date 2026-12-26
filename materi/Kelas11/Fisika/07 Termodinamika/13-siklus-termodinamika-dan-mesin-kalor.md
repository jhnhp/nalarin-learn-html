---
judul: Siklus Termodinamika dan Mesin Kalor
soal: 12, 19, 20 | 19, 20 | 4, 19, 20
ringkas: Dari 100 J kalor batu bara, berapa yang menjadi listrik? Jalankan mesin pengangkat beban, lalu cari ke mana sisanya pergi.
pola: sains
sampul: gambar/pltu-pantai.webp
skrip: termo
---
## Masalah | Mengapa harus di tepi laut?

![Pembangkit listrik di tepi laut. Pipa biru mengambil air laut, pipa jingga mengembalikan air yang hangat dan beruap](gambar/pltu-pantai.webp)

Pembangkit listrik ini membakar batu bara. Pipa biru mengambil air laut yang dingin. Pipa jingga mengembalikannya dalam keadaan lebih hangat.

:::tanya
Untuk apa pembangkit listrik ikut menghangatkan laut?
:::

## Tebak dulu | Berapa yang menjadi listrik?

:::tebak seratus-joule
Dari setiap 100 J kalor batu bara, kira-kira berapa yang menjadi listrik?
- sekitar 95 J
- sekitar 70 J
- * sekitar 40 J
terbukti: Lebih dari separuhnya terbuang sebagai kalor, antara lain ke air laut.
meleset: Sekitar 40 J. Lebih dari separuhnya terbuang sebagai kalor, antara lain ke air laut.
:::

## Simulasi | Mesin pengangkat beban

:::alat mesin Satu putaran mesin
Jalankan mesinnya. Setelah itu, ubah banyak beban dan volume terbesarnya.
misi: putar | Jalankan satu putaran, sampai gasnya kembali seperti semula
misi: usaha | Buat mesin yang melakukan usaha 800 J setiap putaran
misi: efisien | Buat efisiensinya lebih dari 25%
:::

## Konsep dan contoh | Yang masuk, yang dipakai, yang dibuang

:::svg gambar/aliran-mesin.svg
Mesin kalor mengambil kalor dari tempat panas, mengubah sebagian menjadi usaha, lalu membuang sisanya ke tempat dingin. Kedua tempat itu disebut **reservoir**.
:::

:::rumus Mesin kalor
Setelah satu siklus, gas kembali ke keadaan semula, jadi $\Delta U = 0$ dan:
$$W = Q_h - Q_c$$
Efisiensinya adalah bagian kalor yang menjadi usaha:
$$\eta = \frac{W}{Q_h} \times 100\%$$
:::

:::info Membaca siklus di grafik
Usaha satu siklus sama dengan luas daerah di dalam lintasannya. Lintasan searah jarum jam adalah mesin kalor. Kalau arahnya terbalik, usahanya negatif: itu mesin pendingin.

Buku lain menulis $Q_1$ dan $T_1$ untuk $Q_h$ dan $T_h$, serta $Q_2$ dan $T_2$ untuk $Q_c$ dan $T_c$.
:::

:::bertahap
### Siklus persegi panjang
Tekanan gas berubah antara $3 \times 10^5$ dan $7 \times 10^5$ Pa, volumenya antara 5 L dan 9 L. Gas menerima 10.000 J setiap siklus.
1. Tinggi: $\Delta p = 4 \times 10^5$ Pa. Lebar: $\Delta V = 4 \times 10^{-3}$ m³.
2. $W = 400.000 \times 0,004 = 1.600$ J
3. $\eta = \frac{1.600}{10.000} \times 100\% = 16\%$
### Kalor yang dibuang
Sebuah mesin menerima kalor 3.000 J setiap siklus. Efisiensinya 28%.
1. $W =$ [[840]] J, dari $0,28 \times 3.000$
2. $Q_c =$ [[2160|2.160]] J, dari $3.000 - 840$
### Siklus segitiga
Grafik siklusnya segitiga siku-siku. Alasnya dari 1 L sampai 7 L, tingginya dari $2 \times 10^5$ sampai $5 \times 10^5$ Pa. Gas menerima 7.500 J setiap siklus. Berapa efisiensinya?
jawab: 12
satuan: %
keliru: 24 | Itu luas persegi panjang. Luas segitiga hanya setengahnya.
keliru: 900 | Itu usahanya. Bandingkan dengan kalor yang masuk.
keliru: 0,12 | Tulis dalam persen.
bahas: $W = \frac{1}{2} \times 6 \times 10^{-3} \times 3 \times 10^5 = 900$ J, jadi $\eta = \frac{900}{7.500} \times 100\% = 12\%$.
:::

:::jebakan
### Kalor yang terbuang
salah: Efisiensi mesin 25%, jadi 75% energinya lenyap.
benar: Energinya masih ada. Yang 75% pindah ke tempat dingin sebagai kalor.
:::

## Di dunia nyata | Semua mesin membuang kalor

:::nyata
### Laut sebagai tempat dingin
ikon: gelombang
Uap yang keluar dari turbin harus menjadi air lagi supaya bisa dipompa kembali ke ketel. Air laut mengambil kalornya, karena itu suhunya naik.
### Pembangkit terbaik pun begitu
ikon: petir
Rata-rata efisiensi pembangkit batu bara [41,6% di Jepang dan 37,4% di Amerika Serikat](https://www.powermag.com/who-has-the-worlds-most-efficient-coal-power-plant-fleet).
### Mobil bensin
ikon: spidometer
Hanya [12% sampai 30% energi bensin](https://www.fueleconomy.gov/FEG/atv.shtml) dipakai untuk menggerakkan mobil. Radiator dan knalpot membuang sisanya.
:::

## Cek | Uji pemahamanmu

:::cek
Setelah satu siklus, energi dalam gas …

- [ ] bertambah sebesar $Q_h$
- [ ] berkurang sebesar $W$
- [ ] menjadi nol
- [x] sama seperti semula

Petunjuk: Tekanan, volume, dan suhunya kembali ke nilai awal.
Pembahasan: Energi dalam hanya bergantung pada suhu. Suhunya kembali, jadi $\Delta U = 0$.
:::

:::cek
Setiap siklus, sebuah mesin menerima kalor 800 J dan membuang 520 J. Efisiensinya …

- [x] 35%
- [ ] 54%
- [ ] 65%
- [ ] 100%

Petunjuk: Hitung dulu usahanya.
Pembahasan: $W = 800 - 520 = 280$ J, jadi $\eta = \frac{280}{800} \times 100\% = 35\%$.
:::

:::cek
Dua mesin punya siklus dengan volume yang sama. Usaha mesin B lebih besar kalau …

- [ ] lintasannya lebih tipis
- [x] daerah di dalam lintasannya lebih luas
- [ ] arah lintasannya berlawanan jarum jam
- [ ] siklusnya tidak kembali ke titik awal

Petunjuk: Usaha satu siklus dibaca sebagai luas.
Pembahasan: Usaha satu siklus adalah luas daerah di dalam lintasan yang searah jarum jam.
:::
