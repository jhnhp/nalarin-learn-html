---
judul: Membaca Garis di Dunia Nyata
soal: 17, 18, 19, 20
ringkas: Tangki yang bocor, tagihan, dan harga barang bekas bisa ditulis sebagai garis. Dua angkanya selalu bercerita.
pola: matematika
sampul: gambar/buka-tandon.webp
skrip: garis
---
## Teka-teki | Kapan tangkinya habis?

![Tangki air biru di atas menara, airnya mengalir ke ember](gambar/buka-tandon.webp)

Sebuah tangki berisi 80 liter. Setiap menit airnya berkurang 10 liter.

:::tebak menit
Pada menit ke berapa tangkinya kosong?
- 7
- * 8
- 10
terbukti: 80 liter dibagi 10 liter per menit adalah 8 menit.
meleset: 80 liter dibagi 10 liter per menit adalah 8 menit. Buktikan di alat.
:::

## Cari polanya | Atur tangkinya

:::alat tandon Isi tangki dan grafiknya
Titik jingga menunjukkan isi awal. Titik hijau menunjukkan isi sekarang.
misi: habis | Buat tangki habis tepat pada menit ke-8
misi: naik | Mulai dari 20 liter, lalu buat isinya 80 liter pada menit ke-6
misi: tetap | Buat isinya tidak berubah sampai menit ke-10
:::

## Kenapa begitu | Dua angka, dua cerita

:::svg gambar/baca-grafik.svg
$c$ bercerita tentang awalnya, $m$ tentang perubahannya.
:::

Satuan $m$ selalu berbentuk "per". Kalau $y$ dalam liter dan $x$ dalam menit, satuan $m$ liter per menit. Tanda negatif berarti berkurang.

## Rumus dan syaratnya | Arti $m$ dan $c$

:::rumus Garis dalam cerita
$$y = mx + c$$

- $m$: perubahan $y$ untuk setiap $x$ bertambah 1.
- $c$: nilai $y$ di awal, saat $x = 0$.

Rumusnya hanya berlaku selama perubahannya tetap dan nilainya masuk akal.
:::

Isi tangki tidak bisa negatif. Setelah menit ke-8, garisnya berhenti bercerita.

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Menyusun persamaan
Contoh: tinggi sebuah tanaman 12 cm, lalu bertambah 1,5 cm setiap minggu. Kapan tingginya 30 cm?
1. Awalnya 12 dan perubahannya 1,5, jadi $y = 1,5x + 12$.
2. Tingginya 30: $1,5x + 12 = 30$.
3. $1,5x = 18$, jadi $x = 12$. Setelah 12 minggu.
### Dari dua catatan
Contoh: baterai ponsel 86% pada menit ke-10 dan 74% pada menit ke-40, dengan laju tetap. Lengkapi.
1. Perubahannya $74 - 86 =$ [[-12]] persen dalam 30 menit.
2. $m = -12 : 30 =$ [[-0,4]] persen per menit.
3. Di menit ke-0, baterainya $86 + 10 \times 0,4 =$ [[90]] persen.
### Giliranmu
Contoh: harga sebuah laptop baru 9 juta rupiah dan dianggap turun 1,2 juta setiap tahun. Setelah berapa tahun harganya 4,2 juta rupiah?
jawab: 4
satuan: tahun
keliru: 3,5 | Itu $4,2 : 1,2$. Yang dibagi adalah penurunannya, $9 - 4,2$.
keliru: 11 | Harganya turun, jadi $4,2$ dikurangkan dari 9.
keliru: 7,5 | Itu waktu sampai harganya 0.
bahas: $-1,2x + 9 = 4,2$, jadi $1,2x = 4,8$ dan $x = 4$.
:::

## Jebakan umum | Awal dan laju tertukar

:::jebakan
### Letak $m$ dan $c$ terbalik
salah: Tinggi awal 12, naik 1,5 per minggu: $y = 12x + 1,5$
benar: Tinggi awal 12, naik 1,5 per minggu: $y = 1,5x + 12$
Yang berulang setiap minggu dikalikan $x$.
### Berkurang ditulis positif
salah: Isi 80 liter, berkurang 10 per menit: $y = 10x + 80$
benar: Isi 80 liter, berkurang 10 per menit: $y = -10x + 80$
Kalau nilainya turun, kemiringannya negatif.
:::

## Cek | Uji pemahamanmu

:::cek
Suhu air mengikuti $T = 6t + 25$, dengan $T$ dalam °C dan $t$ dalam menit. Arti angka 25 adalah …

- [ ] kenaikan suhu tiap menit
- [x] suhu air saat mulai diukur
- [ ] waktu sampai air mendidih
- [ ] suhu tertinggi air

Petunjuk: Berapa $T$ saat $t = 0$?
Pembahasan: Saat $t = 0$, $T = 25$. Jadi 25 °C adalah suhu awalnya, dan kenaikannya 6 °C per menit.
:::

:::cek
Seorang anak punya tabungan Rp150.000 dan mengambil Rp12.000 setiap minggu. Setelah berapa minggu tabungannya tersisa Rp54.000?

- [ ] 4,5 minggu
- [ ] 12,5 minggu
- [x] 8 minggu
- [ ] 17 minggu

Petunjuk: Persamaannya $y = -12.000x + 150.000$.
Pembahasan: $12.000x = 150.000 - 54.000 = 96.000$, jadi $x = 8$. Hasil 12,5 adalah waktu sampai tabungannya habis.
:::

:::cek
Tinggi air di kolam mengikuti $h = 120 - 8t$, dengan $h$ dalam cm dan $t$ dalam jam. Arti $-8$ adalah …

- [ ] air habis setelah 8 jam
- [ ] tinggi air mula-mula 8 cm
- [ ] air naik 8 cm setiap jam
- [x] air turun 8 cm setiap jam

Petunjuk: Angka di depan $t$ menunjukkan perubahan setiap jam.
Pembahasan: Setiap $t$ bertambah 1, $h$ berkurang 8. Air baru habis setelah 15 jam.
:::
