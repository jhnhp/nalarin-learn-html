---
judul: Derajat Kebebasan dan Energi Dalam
soal: | 3, 9
ringkas: Udara di kamarmu menyimpan energi setara sepertiga liter bensin. Bagikan energi ke dua gas, dan lihat di mana ia bersembunyi.
pola: sains
sampul: gambar/kamar.webp
skrip: termo
---
## Masalah | Bensin tersembunyi di kamarmu

![Kamar tidur dengan ranjang, jendela, dan lampu meja](gambar/kamar.webp)

Udara di kamar bervolume 50 m³ menyimpan energi gerak sekitar 12,7 juta joule. Itu lebih dari energi di dalam sepertiga liter bensin.

:::tanya
Di mana energi sebanyak itu disimpan?
:::

## Tebak dulu | Dua gas, energi yang sama

:::tebak seribu-joule
Satu mol helium dan satu mol oksigen berada di tabung kaku. Keduanya diberi energi 1.000 J. Mana yang suhunya naik lebih banyak?
- * helium
- oksigen
- sama
terbukti: Suhu helium naik sekitar 80 K, oksigen hanya 48 K. Sebagian energi oksigen dipakai untuk berputar.
meleset: Helium, sekitar 80 K. Oksigen hanya naik 48 K, karena sebagian energinya dipakai untuk berputar.
:::

## Simulasi | Tuang energinya

:::alat kebebasan Tempat menyimpan energi
Setiap tabung mewakili satu cara bergerak. Isi gasnya 0,1 mol.
misi: energi | Beri kedua gas energi yang sama, minimal 1.000 J
misi: suhu | Buat suhu kedua gas sama
misi: getar | Buat oksigen sangat panas sampai bergetar, lalu samakan suhunya dengan helium
:::

## Konsep dan contoh | Menghitung cara bergerak

:::svg gambar/derajat-kebebasan.svg
Molekul dua atom punya beberapa cara menyimpan energi. Banyaknya cara itu disebut **derajat kebebasan**, $f$. Setiap derajat mendapat energi rata-rata $\frac12 kT$. Pembagian merata ini disebut **teorema ekipartisi**.
:::

| Gas | $f$ |
|---|---|
| Satu atom (monoatomik): helium, neon, argon | 3 |
| Dua atom (diatomik), suhu ruang: nitrogen, oksigen | 5 |
| Dua atom (diatomik), suhu sangat tinggi | 7 |

:::rumus Energi dalam gas ideal
$$U = \frac f2 nRT$$
$$\Delta U = \frac f2 nR \, \Delta T$$

**Energi dalam** adalah jumlah energi gerak semua molekul. Untuk gas ideal, nilainya hanya bergantung pada suhu dan jumlah mol.
:::

:::bertahap
### Nitrogen di tabung
Berapa energi dalam 3 mol nitrogen pada suhu 400 K?
1. Nitrogen punya dua atom, jadi $f = 5$.
2. $U = \frac52 \times 3 \times 8,31 \times 400$
3. $U = 24.930$ J
### Nitrogen dipanaskan
Suhu 0,4 mol nitrogen naik dari 17 °C menjadi 67 °C.
1. $\Delta T =$ [[50]] K, sama dengan selisih Celsiusnya.
2. $f =$ [[5]]
3. $\Delta U =$ [[415,5]] J, dari $\frac52 \times 0,4 \times 8,31 \times 50$
### Argon di dalam lampu
Suhu 0,2 mol argon naik dari 27 °C menjadi 227 °C. Berapa kenaikan energi dalamnya?
jawab: 498,6
satuan: J
keliru: 831 | Argon hanya punya satu atom, jadi $f = 3$.
keliru: 1246,5 | Pakai selisih suhunya, bukan suhu akhirnya.
bahas: $\Delta U = \frac32 \times 0,2 \times 8,31 \times 200 = 498,6$ J.
:::

:::tips Jadi, di mana energinya?
Di gerak setiap molekul udara: berpindah tempat dan berputar. Arahnya acak, jadi kamu tidak merasakannya sebagai dorongan ke satu arah.
:::

## Di dunia nyata | Energi yang masuk lewat putaran

:::nyata
### Cara oven microwave memanaskan sup
ikon: gelombang
Gelombang mikro memutar molekul air bolak-balik. Molekul yang berputar menyenggol tetangganya, dan energinya terbagi ke semua gerak. Supnya jadi panas.
### Lampu berisi argon
ikon: lampu
Lampu pijar diisi argon, gas satu atom yang tidak bereaksi. Kawatnya yang sangat panas jadi tidak cepat habis menguap.
:::

## Cek | Uji pemahamanmu

:::cek
Gas ideal dimampatkan pelan-pelan sambil suhunya dijaga tetap. Energi dalamnya …

- [ ] naik karena tekanannya naik
- [x] tetap karena suhunya tetap
- [ ] turun karena volumenya mengecil
- [ ] naik karena molekulnya lebih rapat

Petunjuk: Besaran apa saja yang ada di rumus energi dalam?
Pembahasan: $U = \frac f2 nRT$. Suhu dan jumlah molnya tetap, jadi $U$ tetap.
:::

:::cek
Satu mol neon dan satu mol nitrogen sama-sama bersuhu 300 K. Perbandingan energi dalam neon dan nitrogen adalah …

- [ ] 1 : 1
- [ ] 5 : 3
- [x] 3 : 5
- [ ] 3 : 7

Petunjuk: Neon satu atom, nitrogen dua atom.
Pembahasan: $U$ sebanding dengan $f$ kalau $n$ dan $T$ sama. Neon 3, nitrogen 5.
:::

:::cek
Energi dalam 0,2 mol gas dua atom pada suhu ruang adalah 1.246,5 J. Suhunya …

- [ ] 180 K
- [ ] 500 K
- [ ] 750 K
- [x] 300 K

Petunjuk: $T = \frac{2U}{fnR}$
Pembahasan: $T = \frac{2 \times 1.246,5}{5 \times 0,2 \times 8,31} = 300$ K.
:::
