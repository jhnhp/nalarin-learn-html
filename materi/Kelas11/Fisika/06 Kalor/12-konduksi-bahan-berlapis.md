---
judul: Konduksi di Bahan Berlapis
soal: | 12 | 12
ringkas: Kalor melewati lapisan demi lapisan. Lapisan yang paling sulit dilewati menentukan hasilnya.
pola: sains
sampul: gambar/kotak-es.webp
skrip: kalor
---

## Masalah | Kotak es nelayan

![Kotak es nelayan yang dibelah. Dindingnya papan kayu, busa putih tebal, dan plastik tipis; di dalamnya es dan ikan](gambar/kotak-es.webp)

Kotak ini dijemur matahari berjam-jam, tetapi esnya masih utuh. Dindingnya tiga lapis: papan, busa, dan plastik tipis.

:::tanya
Lapisan mana yang paling berjasa?
:::

## Tebak dulu | Suhu di sambungan

:::tebak sambungan
Batang tembaga dan batang besi sama panjang, lalu disambung. Ujung tembaga 100 °C, ujung besi 20 °C. Suhu di sambungannya …
- tepat di tengah, 60 °C
- * lebih dekat ke 100 °C
- lebih dekat ke 20 °C
terbukti: Sekitar 91 °C. Tembaga hampir tidak menahan kalor, jadi suhunya cuma turun sedikit di sana.
meleset: Sekitar 91 °C. Tembaga hampir tidak menahan kalor, jadi suhunya cuma turun sedikit di sana.
:::

## Simulasi | Sambung dua batang

:::alat sambung Dua batang, satu aliran kalor
Penampangnya 4 cm². Sisi batangnya dibungkus, jadi kalor tidak bocor ke samping.
misi: tengah | Buat suhu sambungannya 60 °C dengan dua bahan yang berbeda
misi: tinggi | Buat suhu sambungannya lebih dari 95 °C
misi: deras | Alirkan kalor lebih dari 60 W
:::

## Konsep dan contoh | Yang masuk sama dengan yang keluar

Setelah suhunya tidak berubah lagi (keadaan **tunak**), laju kalor di kedua batang **sama besar**. Kalau tidak, sambungannya akan terus memanas atau mendingin.

:::rumus Dua batang yang disambung
$$\frac{k_1 (T_1 - T)}{L_1} = \frac{k_2 (T - T_2)}{L_2}$$

$T$ suhu di sambungan. Luas penampangnya sama, jadi tidak perlu ditulis.
:::

:::bertahap
### Panjangnya sama
Batang aluminium ($k = 200$) dan besi ($k = 50$) sama panjang. Ujung aluminium 100 °C, ujung besi 25 °C. Berapa suhu sambungannya?
1. $200(100 - T) = 50(T - 25)$, lalu bagi kedua sisi dengan 50.
2. $4(100 - T) = T - 25$, jadi $5T = 425$ dan $T = 85$ °C.
### Panjangnya berbeda
Batang tembaga ($k = 400$, 50 cm) disambung ke besi ($k = 50$, 25 cm). Ujungnya 90 °C dan 15 °C.
1. Bandingkan $\frac{k}{L}$: tembaga $\frac{400}{50} = 8$, dan besi $\frac{50}{25} =$ [[2]].
2. $8(90 - T) = 2(T - 15)$, jadi $T =$ [[75]] °C.
### Kuningan dan besi
Batang kuningan ($k = 120$, 20 cm) disambung ke besi ($k = 60$, 15 cm). Ujung kuningan 80 °C, ujung besi 30 °C. Berapa suhu sambungannya?
jawab: 60
satuan: °C
keliru: 55 | Itu titik tengahnya. Hitung dulu $\frac{k}{L}$ tiap batang.
keliru: 50 | Tertukar. Batang dengan $\frac{k}{L}$ lebih besar menarik $T$ ke suhu ujungnya.
bahas: $\frac{k}{L}$ kuningan $\frac{120}{20} = 6$ dan besi $\frac{60}{15} = 4$. Dari $6(80 - T) = 4(T - 30)$, didapat $10T = 600$ dan $T = 60$ °C.
:::

Untuk dinding dengan banyak lapisan, lebih mudah memakai **hambatan termal**.

:::rumus Hambatan termal
$$R = \frac{L}{kA}$$

$$H = \frac{\Delta T}{R_1 + R_2 + \dots}$$

Hambatan lapisan yang berurutan tinggal dijumlahkan, seperti hambatan seri di rangkaian listrik.
:::

:::contoh Dinding kotak es
Luas dindingnya 1 m². Papan 2 cm ($k = 0{,}13$) dilapisi busa 4 cm ($k = 0{,}04$). Di luar 30 °C, di dalam 0 °C. Berapa laju kalornya, dengan dan tanpa busa?
1. $R_{\text{papan}} = \frac{0{,}02}{0{,}13 \times 1} \approx 0{,}154$ °C/W.
2. $R_{\text{busa}} = \frac{0{,}04}{0{,}04 \times 1} = 1$ °C/W.
3. Dengan busa: $H = \frac{30}{0{,}154 + 1} \approx 26$ W.
4. Tanpa busa: $H = \frac{30}{0{,}154} \approx 195$ W.
Jawaban: 26 W dengan busa, 195 W tanpa busa.
:::

:::svg gambar/lapisan.svg
Garis ungu menunjukkan suhu di dalam dinding. Hampir semua penurunannya terjadi di **busa**.
:::

## Di dunia nyata | Satu lapis yang menentukan

:::nyata
### Kaca ganda
ikon: gedung
Dua lembar kaca mengapit udara diam. Kalor yang lewat jauh lebih sedikit daripada lewat selembar kaca.
### Kerak di dasar ketel
ikon: tetes
Kapur menghantarkan kalor jauh lebih buruk daripada logam. Lapisan tipis saja sudah membuat air lebih lama mendidih.
:::

## Cek | Uji pemahamanmu

:::cek
Dua batang yang berbeda disambung, dan suhunya sudah tetap. Yang pasti sama besar di kedua batang adalah …

- [x] laju kalornya
- [ ] penurunan suhunya
- [ ] konduktivitas termalnya
- [ ] suhu rata-ratanya

Petunjuk: Kalor tidak menumpuk di sambungan.
Pembahasan: Kalor yang masuk ke sambungan tiap detik sama dengan yang keluar. Penurunan suhunya bisa berbeda.
:::

:::cek
Dinding tiga lapis punya hambatan 0,1, 0,2, dan 0,5 °C/W. Beda suhu luar dan dalamnya 16 °C. Laju kalornya …

- [ ] 160 W
- [ ] 80 W
- [ ] 32 W
- [x] 20 W

Petunjuk: Jumlahkan dulu semua hambatannya.
Pembahasan: Hambatan totalnya $0{,}1 + 0{,}2 + 0{,}5 = 0{,}8$ °C/W, jadi $H = \frac{16}{0{,}8} = 20$ W.
:::

:::cek
Lapisan busa di kotak es dipindah ke sisi luar, dan papannya di sisi dalam. Luas dan tebalnya tetap. Laju kalornya …

- [ ] naik, karena busanya kena panas lebih dulu
- [ ] turun, karena papannya dekat es
- [x] tetap
- [ ] menjadi nol

Petunjuk: Hitung jumlah hambatannya sebelum dan sesudah ditukar.
Pembahasan: Jumlah hambatannya tidak berubah saat urutannya ditukar, jadi laju kalornya tetap. Yang berubah hanya suhu di antara kedua lapisannya.
:::
