---
judul: Persamaan Keadaan Gas Ideal
soal: 8 | | 7
ringkas: Tabung sekecil ini cukup untuk bernapas dua jam. Satu rumus bisa menghitung berapa banyak molekul yang dijejalkan ke dalamnya.
pola: sains
sampul: gambar/tabung-selam.webp
skrip: termo
---
## Masalah | Dua jam udara di dalam tabung kecil

![Dua tabung selam, sirip, dan masker di dermaga kayu di tepi laut](gambar/tabung-selam.webp)

Volume tabung ini hanya 12 liter, sebesar galon kecil. Padahal kamu menghirup sekitar 20 liter udara setiap menit saat menyelam.

:::tanya
Bagaimana udara untuk dua jam bisa muat di dalam tabung 12 liter?
:::

## Tebak dulu | Dikeluarkan semuanya

:::tebak isi-tabung-selam
Tabung 12 liter diisi sampai tekanannya 200 kali tekanan udara luar. Kalau seluruh isinya dikeluarkan di permukaan laut, volumenya menjadi …
- 200 liter
- 1.200 liter
- * 2.400 liter
terbukti: Suhunya sama, jadi hasil kali tekanan dan volumenya tetap: $200 \times 12$.
meleset: 2.400 liter. Suhunya sama, jadi hasil kali tekanan dan volumenya tetap: $200 \times 12$.
:::

## Simulasi | Bawa tabungnya menyelam

:::alat selam Tabung 12 liter
Suhunya 27 °C, dan satu menit bernapas memakai 20 L udara. Kubusnya sebesar udara dari tabung itu, dibandingkan dengan penyelamnya.
misi: penuh | Di permukaan, buat udaranya mengembang menjadi 2.400 L
misi: sejam | Tabung penuh, 200 bar: sedalam apa supaya cukup 60 menit?
misi: hemat | Di kedalaman 20 m, isi tabungnya supaya cukup 30 menit
:::

## Konsep dan contoh | Empat besaran, satu rumus

:::svg gambar/satu-mol.svg
**Hukum Avogadro:** pada suhu dan tekanan yang sama, gas yang volumenya sama punya jumlah molekul yang sama, apa pun gasnya. Yang berbeda massanya.
:::

:::rumus Persamaan keadaan gas ideal
$$pV = nRT$$
$$pV = NkT$$

- $p$ dalam Pa, $V$ dalam m³, $T$ dalam K
- $n$: jumlah mol, $R = 8,31$ J/(mol·K)
- $N$: banyak molekul, $k = 1,38 \times 10^{-23}$ J/K
- satu mol berisi $6,02 \times 10^{23}$ molekul
:::

:::contoh Berapa massa udara di kamarmu?
Kamar berisi 30 m³ udara, bersuhu 27 °C, bertekanan $1,0 \times 10^5$ Pa. Satu mol udara bermassa 0,029 kg.

1. $n = \frac{pV}{RT} = \frac{1,0 \times 10^5 \times 30}{8,31 \times 300}$
2. $n \approx 1.203$ mol
3. $m = 1.203 \times 0,029 \approx 35$ kg

Jawaban: Sekitar 35 kg, seberat 35 liter air.
:::

:::bertahap
### Satu tarikan napas
Sekali bernapas kamu menghirup 0,50 L udara bersuhu 23 °C dan bertekanan $1,0 \times 10^5$ Pa. Berapa molekulnya?
1. $V = 0,50 \times 10^{-3}$ m³ dan $T = 296$ K
2. $N = \frac{pV}{kT} = \frac{1,0 \times 10^5 \times 0,50 \times 10^{-3}}{1,38 \times 10^{-23} \times 296}$
3. $N \approx 1,2 \times 10^{22}$ molekul
### Tabung selam penuh
Tabung 12 L diisi sampai 200 bar pada 27 °C. Satu bar sama dengan $10^5$ Pa.
1. $V = 12$ L $=$ [[0,012]] m³
2. $T =$ [[300]] K
3. $n = \frac{2,0 \times 10^7 \times 0,012}{8,31 \times 300} \approx$ [[96]] mol
### Balon pesta
Balon berisi 5,0 L helium pada tekanan $1,0 \times 10^5$ Pa dan suhu 28 °C. Berapa mol heliumnya?
jawab: 0,2|0,20
satuan: mol
keliru: 200 | Ubah liter ke meter kubik dulu: 5,0 L = 0,005 m³.
keliru: 2,1 | Ubah suhunya ke kelvin dulu.
keliru: 2,15 | Ubah suhunya ke kelvin dulu.
bahas: $n = \frac{1,0 \times 10^5 \times 0,005}{8,31 \times 301} \approx 0,20$ mol.
:::

:::info Gas nyata
Kalau gasnya sangat padat atau sangat dingin, ukuran molekul dan tarikan antarmolekul tidak bisa diabaikan. Rumusnya dikoreksi:

$$\left(p + \frac{an^2}{V^2}\right)(V - nb) = nRT$$

$a$ mewakili tarikan antarmolekul, $b$ mewakili ukuran molekul.
:::

## Di dunia nyata | Banyak, tetapi tidak terlihat

:::nyata
### Gas elpiji 3 kg
ikon: api
Di dalam tabungnya, elpiji sebagian besar berupa cairan, jadi rumus gas ideal tidak berlaku. Kalau seluruhnya menjadi gas pada suhu ruang, volumenya sekitar 1.500 liter.
### Terengah-engah di puncak gunung
ikon: awan-matahari
Di Puncak Jaya, 4.884 m, tekanan udara tinggal sekitar 54 persen. Sekali menarik napas, molekul oksigen yang masuk juga tinggal sekitar setengahnya.
:::

## Cek | Uji pemahamanmu

:::cek
Tabung A berisi helium dan tabung B berisi karbon dioksida. Volume, tekanan, dan suhunya sama. Pernyataan yang benar adalah …

- [ ] molekul di A lebih banyak karena helium ringan
- [ ] molekul di B lebih banyak karena massanya lebih besar
- [ ] massa gas di kedua tabung sama
- [x] jumlah molekul di kedua tabung sama

Petunjuk: Adakah jenis gas di dalam rumus $pV = NkT$?
Pembahasan: $p$, $V$, dan $T$ sama, jadi $N$ juga sama. Massanya berbeda karena molekul karbon dioksida lebih berat.
:::

:::cek
Tabung kaku 8,31 L berisi 2 mol gas ideal bersuhu 300 K. Tekanannya adalah …

- [x] $6,0 \times 10^5$ Pa
- [ ] $3,0 \times 10^5$ Pa
- [ ] $6,0 \times 10^2$ Pa
- [ ] $1,2 \times 10^5$ Pa

Petunjuk: 8,31 L sama dengan 0,00831 m³.
Pembahasan: $p = \frac{nRT}{V} = \frac{2 \times 8,31 \times 300}{0,00831} = 6,0 \times 10^5$ Pa.
:::

:::cek
Gas nyata paling mirip gas ideal pada keadaan …

- [ ] tekanan tinggi dan suhu rendah
- [x] tekanan rendah dan suhu tinggi
- [ ] tekanan tinggi dan suhu tinggi
- [ ] saat hampir mengembun

Petunjuk: Kapan molekulnya berjauhan dan bergerak cepat?
Pembahasan: Saat renggang dan panas, ukuran molekul dan tarikan antarmolekul hampir tidak berpengaruh.
:::
