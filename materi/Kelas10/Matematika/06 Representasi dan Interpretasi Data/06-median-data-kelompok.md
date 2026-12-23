---
judul: Median dan Modus Data Kelompok
soal: 15
ringkas: Belah histogramnya sampai luas kiri dan kanan sama. Di situlah mediannya.
pola: matematika
sampul: gambar/kue-berundak.webp
skrip: data
lama: modus-data-kelompok
---

## Teka-teki | Dibelah dua sama banyak

![Kue berundak yang dipotong tegak dengan pisau di dekat undakan tertingginya](gambar/kue-berundak.webp)

Kue berundak ini akan dibagi untuk dua orang dengan satu potongan tegak. Keduanya harus mendapat bagian yang sama banyak.

:::tebak potongan
Di mana pisaunya diletakkan?
- Tepat di tengah panjang kue
- * Di tempat luas kiri dan kanannya sama
- Di undakan yang paling tinggi
terbukti: Yang dibagi dua adalah banyaknya, bukan panjangnya.
meleset: Undakannya tidak sama tinggi, jadi yang harus sama adalah luas kiri dan kanannya.
:::

## Cari polanya | Potong histogramnya

:::alat belah Waktu tempuh 50 siswa
Geser garisnya dan bandingkan kedua luasnya.
misi: tengah | Belah luasnya menjadi dua sama besar
misi: seperempat | Sisakan seperempat luas di sebelah kiri
:::

## Kenapa begitu | Maju sebagian ke dalam kelas

Separuh dari 50 adalah 25 siswa. Dua kelas pertama baru memuat 20 siswa, jadi masih kurang 5 dari 17 siswa di kelas ketiga. Potongannya maju $\frac{5}{17}$ dari panjang kelas itu, dengan anggapan datanya tersebar rata.

## Rumus dan syaratnya | Median dan modus

:::rumus Median
$$Me = T_b + \frac{\frac{n}{2} - F}{f} \times p$$

$T_b$ tepi bawah kelas median, $F$ jumlah data sebelum kelas itu, $f$ frekuensi kelas itu, dan $p$ panjang kelasnya.
:::

:::rumus Modus
$$Mo = T_b + \frac{d_1}{d_1 + d_2} \times p$$

Pakai kelas yang frekuensinya paling besar. $d_1$ selisihnya dengan kelas sebelumnya, dan $d_2$ dengan kelas sesudahnya.
:::

## Contoh bertahap | Cari kelasnya dulu

:::bertahap
### Median waktu tempuh
Frekuensinya 6, 14, 17, 9, 4 dengan panjang kelas 10.
1. $\frac{n}{2} = 25$. Data ke-25 berada di kelas 21–30.
2. $T_b = 20,5$, $F = 20$, $f = 17$, dan $p = 10$.
3. $Me = 20,5 + \frac{5}{17} \times 10 \approx 23,4$ menit.
### Median berat paket
Kelasnya 1–5 (5), 6–10 (9), 11–15 (14), 16–20 (8), dan 21–25 (4).
1. $\frac{n}{2} =$ [[20]], jadi kelas mediannya 11–15.
2. Tepi bawahnya [[10,5]] dan jumlah data sebelumnya [[14]].
3. $Me = 10,5 + \frac{6}{14} \times 5 \approx 12,6$ kg.
### Modus umur
Umur 30 anggota klub: 16–20 ada 4, 21–25 ada 10, 26–30 ada 8, dan 31–35 ada 8. Berapa modusnya?
jawab: 24,25
keliru: 23 | 23 adalah titik tengah kelasnya. Modusnya condong ke tetangga yang lebih tinggi.
keliru: 21,75 | $d_1$ dan $d_2$ tertukar.
bahas: $d_1 = 6$ dan $d_2 = 2$, jadi $Mo = 20,5 + \frac{6}{8} \times 5 = 24,25$.
:::

## Jebakan umum | Kelas yang salah

:::jebakan
### Kelas tengah dikira kelas median
salah: Ada 5 kelas, jadi kelas mediannya pasti kelas ke-3
benar: Kelas median memuat data ke-$\frac{n}{2}$
### Memakai batas, bukan tepi
salah: Untuk kelas 21–30, $T_b = 21$
benar: $T_b = 20,5$
:::

## Cek | Uji pemahamanmu

:::cek
Kelas 1–5 berisi 4 data, 6–10 berisi 10, dan 11–15 berisi 6. Mediannya adalah …

- [ ] 8
- [ ] 7,5
- [ ] 10
- [x] 8,5

Petunjuk: Data ke-10 berada di kelas 6–10, dan $F = 4$.
Pembahasan: $Me = 5,5 + \frac{10 - 4}{10} \times 5 = 8,5$. Angka 8 adalah titik tengah kelasnya.
:::

:::cek
Kelas 10–19 berisi 3 data, 20–29 berisi 9, dan 30–39 berisi 7. Modusnya adalah …

- [ ] 24,5
- [x] 27
- [ ] 22
- [ ] 29,5

Petunjuk: $d_1 = 6$ dan $d_2 = 2$.
Pembahasan: $Mo = 19,5 + \frac{6}{8} \times 10 = 27$. Angka 24,5 adalah titik tengah kelasnya.
:::

:::cek
Frekuensi lima kelas berturut-turut 5, 8, 10, 15, dan 12. Kelas mediannya adalah kelas …

- [x] keempat
- [ ] ketiga
- [ ] kedua
- [ ] kelima

Petunjuk: Jumlah datanya 50. Di kelas mana data ke-25?
Pembahasan: Kumulatifnya 5, 13, 23, lalu 38. Data ke-25 baru tercapai di kelas keempat.
:::
