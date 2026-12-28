---
judul: Intensitas dan Taraf Intensitas
soal: 12 | 12, 17 | 4, 12
ringkas: Sumbernya seratus kali lipat, tetapi tarafnya hanya naik 20 desibel.
pola: sains
sampul: gambar/garmen.webp
skrip: bunyi
---

## Masalah | Ruang jahit yang ramai

![Deretan penjahit bekerja dengan mesin jahit di sebuah ruangan pabrik](gambar/garmen.webp)

Satu mesin jahit terdengar 70 dB dari jarak 1 m. Di pabrik, seratus mesin bisa menyala bersamaan.

:::tanya
Kalau semua mesin menyala, berapa desibel yang terdengar?
:::

## Tebak dulu | Sepuluh kali lipat

:::tebak sepuluh-mesin
Satu mesin 70 dB. Sepuluh mesin di jarak yang sama menjadi …
- 700 dB
- 71 dB
- * 80 dB
terbukti: Tarafnya hanya naik 10 dB. Coba juga 100 mesin di alat berikut.
meleset: Jawabannya 80 dB. Desibel tidak dijumlahkan seperti meter atau kilogram. Coba di alat berikut.
:::

## Simulasi | Tambah mesin, lalu menjauh

:::alat desibel Berapa desibel di sini?
Angkanya contoh. Bunyi dari ponselmu hanya untuk membandingkan, bukan desibel sungguhan.
misi: sepuluh | Naikkan tarafnya menjadi 80 dB, tetap di jarak 1 m
misi: aman | Nyalakan 100 mesin, lalu menjauh sampai tarafnya di bawah 85 dB
misi: sama | Buat 100 mesin terdengar sekeras 1 mesin di jarak 1 m
:::

## Konsep dan contoh | Dari kali lipat ke desibel

:::svg gambar/kuadrat-jarak.svg
Energi yang sama menyebar ke petak yang makin banyak. Jaraknya 2 kali, intensitasnya tinggal seperempat.
:::

:::rumus Intensitas dan tarafnya
$$I = \frac{P}{4\pi r^2}$$
$$TI = 10 \log \frac{I}{I_0}$$
$P$ daya bunyi (W), $r$ jarak (m), dan $I_0 = 10^{-12}$ W/m² ambang dengar. Berlaku untuk **sumber titik**, yang memancar sama kuat ke segala arah.
:::

:::svg gambar/tangga-desibel.svg
Setiap intensitasnya 10 kali lipat, tarafnya bertambah 10 dB.
:::

:::tips Jalan pintas
Ada $n$ sumber yang sama:
$$TI_n = TI_1 + 10 \log n$$
Jaraknya berubah dari $r_1$ ke $r_2$:
$$TI_2 = TI_1 - 20 \log \frac{r_2}{r_1}$$
:::

:::contoh Pengeras suara di lapangan
Pengeras suara memancarkan daya bunyi $0,16\pi$ W ke segala arah. Berapa taraf intensitasnya di jarak 2 m?

1. Intensitasnya $I = \frac{0,16\pi}{4\pi \times 2^2} = 0,01 = 10^{-2}$ W/m².
2. Dibandingkan ambang dengar: $\frac{10^{-2}}{10^{-12}} = 10^{10}$ kali.
3. Tarafnya $TI = 10 \log 10^{10} = 100$ dB.

Jawaban: 100 dB
:::

:::bertahap
### Seribu jangkrik
Satu jangkrik terdengar 30 dB. Berapa taraf 1.000 jangkrik di jarak yang sama?
1. Tambahannya: $10 \log 1.000 = 30$ dB
2. Tarafnya: $30 + 30 = 60$ dB
### Menjauh dari pengeras suara
Tarafnya 96 dB di jarak 1 m. Berapa di jarak 4 m? Pakai $\log 4 \approx 0,6$.
1. Turunnya: $20 \times 0,6 =$ [[12]] dB
2. Tarafnya tinggal [[84]] dB
### Konvoi motor
Satu motor terdengar 80 dB di jarak 2 m. Berapa taraf 100 motor di jarak 200 m?
jawab: 60
satuan: dB
keliru: 100 | Itu baru 100 motor di jarak 2 m. Sekarang hitung turunnya karena jarak.
keliru: 40 | Itu satu motor di jarak 200 m. Motornya ada 100.
keliru: 80 | Jaraknya 100 kali, jadi turunnya $20 \log 100 = 40$ dB.
bahas: 100 motor: $80 + 20 = 100$ dB. Jaraknya 100 kali lipat: $100 - 40 = 60$ dB.
:::

## Di dunia nyata | Menjaga telinga

:::nyata
### Batas di tempat kerja
ikon: megafon
Lembaga kesehatan kerja Amerika Serikat menyarankan paling banyak [85 dB selama 8 jam](https://www.cdc.gov/niosh/noise/prevent/understand.html). Naik 3 dB saja berarti intensitasnya dua kali lipat, jadi waktunya harus dibagi dua.
### Menjauh itu ampuh
ikon: penggaris
Jarak dari pengeras suara dua kali lipat berarti intensitasnya tinggal seperempat. Tarafnya turun sekitar 6 dB.
:::

## Cek | Uji pemahamanmu

:::cek
Satu radio terdengar 60 dB. Sepuluh radio yang sama, di jarak yang sama, terdengar …

- [ ] 600 dB
- [x] 70 dB
- [ ] 61 dB
- [ ] 120 dB

Petunjuk: Intensitasnya 10 kali lipat.
Pembahasan: $60 + 10 \log 10 = 70$ dB.
:::

:::cek
Kamu berjalan dari jarak 2 m ke 20 m dari pengeras suara. Tarafnya …

- [ ] turun 10 dB
- [ ] tinggal sepersepuluhnya
- [ ] turun 18 dB
- [x] turun 20 dB

Petunjuk: Jaraknya 10 kali lipat, jadi intensitasnya tinggal seperseratus.
Pembahasan: Turunnya $20 \log \frac{20}{2} = 20 \log 10 = 20$ dB.
:::

:::cek
Bunyi 50 dB dibandingkan dengan bunyi 30 dB. Intensitas bunyi 50 dB itu …

- [ ] 20 kalinya
- [ ] 2 kalinya
- [x] 100 kalinya
- [ ] 1,7 kalinya

Petunjuk: Setiap naik 10 dB, intensitasnya 10 kali lipat.
Pembahasan: Selisihnya 20 dB, yaitu dua kali naik 10 dB. Intensitasnya $10 \times 10 = 100$ kali.
:::
