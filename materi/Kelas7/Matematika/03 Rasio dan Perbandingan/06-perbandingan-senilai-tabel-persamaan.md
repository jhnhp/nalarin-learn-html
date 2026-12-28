---
judul: Perbandingan Senilai dan Grafiknya
soal: 13
lama: grafik-perbandingan-senilai
ringkas: Akuarium diisi dari keran yang sama derasnya. Setelah 5 menit, setinggi apa airnya?
pola: matematika
sampul: gambar/akuarium.webp
skrip: nilai
---
## Teka-teki | Setinggi apa airnya nanti?

![Akuarium sedang diisi air dari keran. Penggaris di sisinya menunjukkan air setinggi 6 cm, pewaktu menunjukkan 2 menit, dan ikan mas menunggu di mangkuk kaca](gambar/akuarium.webp)

Akuarium kosong diisi dari keran. Setelah 2 menit, airnya setinggi 6 cm.

:::tebak tinggi
Setinggi apa airnya setelah 5 menit?
- 9 cm
- * 15 cm
- 30 cm
terbukti: Airnya naik 3 cm setiap menit, jadi $5 \times 3 = 15$ cm.
meleset: Dalam 2 menit airnya naik 6 cm, berarti 3 cm setiap menit. Setelah 5 menit, $5 \times 3 = 15$ cm.
:::

## Cari polanya | Isi sambil melihat grafiknya

:::alat isi Buka kerannya
Geser waktunya dan lihat titiknya. Lalu coba akuarium yang sudah berisi air.
misi: lima | Isi akuarium kosong dengan 3 cm per menit sampai menit ke-5
misi: awal | Pilih Sudah 4 cm, lalu hitung tinggi dibagi waktu di dua menit yang berbeda
misi: landai | Kembali ke akuarium kosong, lalu buat grafiknya paling landai
:::

## Kenapa begitu | Hasil baginya selalu sama

:::svg gambar/grafik-senilai.svg
Senilai berarti garisnya lurus dan mulai dari $(0, 0)$. Kedua syarat itu harus terpenuhi.
:::

Di akuarium yang mulanya kosong, tinggi dibagi waktu selalu 3. Waktunya dua kali lipat, tingginya juga dua kali lipat.

## Rumus dan syaratnya | Satu bilangan untuk semua pasangan

:::rumus Perbandingan senilai
$$y = k \times x$$

$$k = \frac{y}{x}$$

Bilangan $k$ disebut konstanta. Nilainya sama untuk semua pasangan $x$ dan $y$. Makin besar $k$, makin curam garisnya.
:::

## Contoh bertahap | Dari cerita ke persamaan

:::bertahap
### Tulis persamaannya
Harga 4 gelas es teh Rp14.000. Berapa harga 9 gelas?
1. $k = 14.000 : 4 = 3.500$, yaitu harga satu gelas.
2. Persamaannya $y = 3.500 \times x$.
3. Untuk 9 gelas, $y = 3.500 \times 9 = 31.500$ rupiah.
### Senilai atau bukan?
Ongkos taksi untuk 2 km Rp16.000 dan untuk 5 km Rp31.000. Apakah ongkosnya senilai dengan jarak?
1. Perjalanan pertama $16.000 : 2 =$ [[8.000]] rupiah per km.
2. Perjalanan kedua $31.000 : 5 =$ [[6.200]] rupiah per km.
3. Hasil baginya berbeda, jadi bukan senilai. Ada tarif awal Rp6.000 yang dibayar sebelum taksi berjalan.
### Giliranmu
Mainan yang diisi daya 6 menit bisa dipakai 15 menit, dan keduanya senilai. Diisi 10 menit, mainan itu bisa dipakai berapa menit?
satuan: menit
jawab: 25
keliru: 19 | Selisihnya tidak tetap. Cari dulu $15 : 6$.
keliru: 4 | Terbalik. Makin lama diisi, makin lama bisa dipakai.
bahas: $k = 15 : 6 = 2,5$, jadi $2,5 \times 10 = 25$ menit.
:::

## Jebakan umum | Naik saja belum cukup

:::jebakan
### Semua garis lurus dianggap senilai
salah: Grafiknya lurus, jadi pasti senilai
benar: Grafiknya lurus dan lewat $(0, 0)$, jadi senilai
Akuarium yang sudah berisi air juga naik lurus, tetapi hasil baginya berubah-ubah.
### Naik bersama dianggap senilai
salah: Umur dan tinggi badan sama-sama bertambah, jadi senilai
benar: Umur dua kali lipat, tinggi badannya tidak, jadi bukan senilai
Periksa hasil baginya, bukan hanya naik atau turunnya.
:::

## Cek | Uji pemahamanmu

:::cek
Persamaan yang menunjukkan perbandingan senilai adalah …

- [x] $y = 4 \times x$
- [ ] $y = x + 4$
- [ ] $y = 4 : x$
- [ ] $y = 10 - x$

Petunjuk: Coba $x = 1$, lalu $x = 2$. Mana yang nilai $y$-nya menjadi dua kali lipat?
Pembahasan: Pada $y = 4 \times x$, hasil bagi $y : x$ selalu 4. Pada persamaan lain, hasil baginya berubah-ubah.
:::

:::cek
Mesin mengemas 84 botol dalam 7 menit. Dalam 25 menit, botol yang dikemas …

- [ ] 102
- [x] 300
- [ ] 588
- [ ] 2.100

Petunjuk: Cari dulu banyak botol dalam 1 menit.
Pembahasan: $84 : 7 = 12$ botol setiap menit, jadi $12 \times 25 = 300$ botol.
:::

:::cek
Grafik perbandingan senilai melewati titik $(2, 5)$. Titik lain yang juga dilewatinya adalah …

- [ ] $(5, 8)$
- [ ] $(6, 10)$
- [x] $(8, 20)$
- [ ] $(0, 3)$

Petunjuk: Hitung $k$ dari titik yang diketahui.
Pembahasan: $k = 5 : 2 = 2,5$, dan $2,5 \times 8 = 20$. Titik $(0, 3)$ tidak mungkin, karena grafik senilai lewat $(0, 0)$.
:::
