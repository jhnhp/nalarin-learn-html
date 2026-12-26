---
judul: Hukum Pascal
soal: | 9 | 2, 8
ringkas: Minyak di ruang tertutup meneruskan tekanan. Karena itu satu tangan bisa mengangkat mobil.
pola: sains
sampul: gambar/dongkrak.webp
skrip: statis
---

## Masalah | Satu tangan, satu mobil

![Montir menekan gagang dongkrak hidrolik dengan satu tangan, bagian depan mobil terangkat dari lantai bengkel](gambar/dongkrak.webp)

Bagian depan mobil beratnya ribuan newton. Montir ini mengangkatnya dengan satu tangan, tanpa mesin. Di dalam dongkraknya hanya ada minyak.

:::tanya
Dari mana datangnya gaya sebesar itu?
:::

## Tebak dulu | Kantong air berlubang

:::tebak kantong
Kantong plastik penuh air dilubangi kecil-kecil di atas, samping, dan bawah. Kantongnya lalu diremas dari atas. Air menyembur lewat lubang yang mana?
- Lubang bawah saja, searah dengan tekanan tangan
- * Semua lubang, ke segala arah
- Lubang yang paling dekat dengan tangan
terbukti: Air meneruskan tekanan tanganmu ke segala arah, termasuk ke samping dan ke atas.
meleset: Airnya menyembur dari semua lubang. Tekanan tangan diteruskan air ke segala arah, termasuk ke samping dan ke atas.
:::

## Simulasi | Angkat mobil dengan minyak

:::alat dongkrak Dongkrak hidrolik
Luas pengisap kecil selalu 10 cm². Panah biru kecil adalah tekanan minyak.
misi: mobil | Angkat mobil dengan gaya 250 N atau kurang
misi: dua | Naikkan motor 2 cm dengan sekali tekan
misi: kecil | Cari gaya paling kecil yang masih bisa mengangkat motor
:::

## Konsep dan contoh | Tekanannya sama, gayanya tidak

:::definisi Hukum Pascal
Tekanan yang diberikan pada zat cair di ruang tertutup diteruskan ke segala arah dengan sama besar.
:::

:::svg gambar/pascal.svg
Pengisap yang luas menerima gaya lebih besar, tetapi geraknya lebih pendek.
:::

:::rumus Dongkrak hidrolik
$$\frac{F_1}{A_1} = \frac{F_2}{A_2}$$

$$A_1 h_1 = A_2 h_2$$

Persamaan kedua berlaku karena volume minyak yang pindah dari pengisap kecil sama dengan yang masuk ke pengisap besar.
:::

:::contoh Mengangkat 9.600 N
Luas pengisap dongkrak 6 cm² dan 240 cm². Beban 9.600 N harus naik 1,5 cm. Berapa gaya tekannya, dan seberapa jauh pengisap kecil turun?

1. Perbandingan luas kedua pengisap $\frac{240}{6} = 40$.
2. Gayanya 40&nbsp;kali lebih kecil: $F_1 = \frac{9.600}{40} = 240$ N.
3. Jaraknya 40&nbsp;kali lebih jauh: $h_1 = 40 \times 1,5 = 60$ cm, misalnya tiga kali tekan sejauh 20 cm.

Jawaban: 240 N, sejauh 60 cm
:::

:::awas Luas mengikuti kuadrat diameter
Diameter 2&nbsp;kali membuat luasnya 4&nbsp;kali, dan diameter 3&nbsp;kali membuat luasnya 9&nbsp;kali.
:::

:::bertahap
### Kursi pasien
Pedal kursi pasien menekan pengisap 5 cm². Kursi dan pasien seberat 1.200 N ditopang pengisap 150 cm². Berapa gaya di pedal?
1. Perbandingan luasnya $\frac{150}{5} = 30$.
2. Gaya di pedal $\frac{1.200}{30} = 40$ N.
### Rem mobil
Pedal rem mendorong pengisap 3 cm² dengan gaya 300 N. Pengisap di roda luasnya 12 cm².
1. Tekanan minyak rem $\frac{300}{3} =$ [[100]] N/cm².
2. Gaya di roda $100 \times 12 =$ [[1.200|1200]] N.
### Diameter yang diketahui
Diameter kedua pengisap 3 cm dan 30 cm. Berapa gaya untuk mengangkat beban 18.000 N?
jawab: 180
satuan: N
keliru: 1800 | Diameternya 10&nbsp;kali. Berapa kali luasnya?
keliru: 1800000 | Gaya di pengisap kecil harus lebih kecil daripada bebannya.
bahas: Diameternya 10&nbsp;kali, jadi luasnya $10^2 = 100$&nbsp;kali. Gayanya $\frac{18.000}{100} = 180$ N.
:::

## Di dunia nyata | Tenaga dari minyak

:::nyata
### Rem mobil
ikon: spidometer
Satu injakan di pedal diteruskan minyak rem ke keempat roda dengan tekanan yang sama. Kalau ada gelembung udara di selangnya, rem menjadi lembek, karena udara bisa dimampatkan.
### Ekskavator
ikon: gir
Lengan ekskavator digerakkan beberapa silinder berisi minyak. Pompanya memberi tekanan ratusan kali tekanan udara.
:::

## Cek | Uji pemahamanmu

:::cek
Pengisap besar 50&nbsp;kali lebih luas daripada pengisap kecil. Yang sama besar di kedua pengisap adalah …

- [ ] gayanya
- [ ] jarak geraknya
- [x] tekanannya
- [ ] luasnya

Petunjuk: Apa yang diteruskan oleh minyak?
Pembahasan: Minyak meneruskan tekanan, bukan gaya. Gayanya 50&nbsp;kali lebih besar di pengisap besar, dan jarak geraknya 50&nbsp;kali lebih pendek.
:::

:::cek
Pengisap seluas 4 cm² ditekan dengan gaya 60 N. Gaya di pengisap seluas 100 cm² adalah …

- [x] 1.500 N
- [ ] 60 N
- [ ] 240 N
- [ ] 2,4 N

Petunjuk: Hitung dulu tekanannya dalam N/cm².
Pembahasan: Tekanannya $\frac{60}{4} = 15$ N/cm². Gaya di pengisap besar $15 \times 100 = 1.500$ N.
:::

:::cek
Pengisap kecil ditekan sejauh 30 cm, tetapi mobil hanya naik 1 cm. Artinya …

- [ ] minyaknya bocor
- [ ] diameter pengisap besar 30&nbsp;kali diameter pengisap kecil
- [x] luas pengisap besar 30&nbsp;kali luas pengisap kecil
- [ ] tekanan di pengisap besar 30&nbsp;kali lebih besar

Petunjuk: Volume minyak yang pindah sama: $A_1 h_1 = A_2 h_2$.
Pembahasan: Dari $A_1 \times 30 = A_2 \times 1$, luas pengisap besar 30&nbsp;kali luas pengisap kecil. Tekanannya tetap sama.
:::
