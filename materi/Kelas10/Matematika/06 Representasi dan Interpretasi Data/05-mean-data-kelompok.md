---
judul: Rata-Rata dari Histogram
soal: 7
ringkas: Histogram tidak menyimpan angka aslinya. Titik tengah setiap kelas sudah cukup untuk memperkirakan rata-ratanya.
pola: matematika
sampul: gambar/histogram-seimbang.webp
skrip: data
---

## Teka-teki | Angka aslinya hilang

![Histogram dari balok kayu di atas papan yang seimbang di atas satu rol](gambar/histogram-seimbang.webp)

Tabel waktu tempuh hanya menyebut ada 14 siswa di kelas 11–20. Waktu tepat masing-masing siswa tidak tercatat lagi.

:::tebak hilang
Masih bisakah rata-ratanya dicari?
- Tidak bisa sama sekali
- * Bisa, tetapi hasilnya perkiraan
- Bisa, dan hasilnya pasti tepat
terbukti: Setiap siswa dianggap berada di titik tengah kelasnya.
meleset: Bisa diperkirakan. Setiap siswa dianggap berada di titik tengah kelasnya.
:::

## Cari polanya | Pindahkan ke titik tengah

:::alat wakil Satu wakil untuk satu kelas
Setiap titik adalah satu siswa.
misi: pindah | Dengan lebar 10, pindahkan semua siswa ke titik tengah kelasnya
misi: kasar | Ulangi dengan lebar 25. Selisihnya menjadi berapa?
:::

## Kenapa begitu | Yang kurang ditutup yang lebih

Di dalam satu kelas, sebagian siswa berada di bawah titik tengah dan sebagian di atasnya. Selisihnya hampir saling menutup, jadi rata-ratanya tidak jauh meleset. Makin lebar kelasnya, makin kasar perkiraannya.

## Rumus dan syaratnya | Kalikan dulu, baru jumlahkan

:::rumus Rata-rata data kelompok
$$\bar{x} = \frac{\sum f \times x}{\sum f}$$

$f$ adalah frekuensi kelas dan $x$ titik tengahnya. Tanda $\sum$ berarti dijumlahkan untuk semua kelas.
:::

| Kelas | $f$ | $x$ | $f \times x$ |
|:--:|:--:|:--:|:--:|
| 1–10 | 6 | 5,5 | 33 |
| 11–20 | 14 | 15,5 | 217 |
| 21–30 | 17 | 25,5 | 433,5 |
| 31–40 | 9 | 35,5 | 319,5 |
| 41–50 | 4 | 45,5 | 182 |
| Jumlah | 50 | | 1.185 |

## Contoh bertahap | Tiga kolom

:::bertahap
### Waktu tempuh
Hitung rata-rata dari tabel di atas.
1. Jumlah $f \times x$ adalah 1.185.
2. Jumlah datanya 50.
3. $\bar{x} = \frac{1185}{50} = 23,7$ menit. Rata-rata data aslinya 23,58 menit.
### Berat 40 paket
Kelasnya 1–5 (5 paket), 6–10 (9), 11–15 (14), 16–20 (8), dan 21–25 (4).
1. Titik tengah kelas 11–15 adalah [[13]].
2. Untuk kelas 16–20, $f \times x =$ [[144]].
3. Jumlah semua $f \times x$ adalah 505, jadi rata-ratanya [[12,625|12,63|12,6]] kg.
### Coba sendiri
Nilai 1–5 ada 2 siswa dan nilai 6–10 ada 3 siswa. Berapa perkiraan rata-ratanya?
jawab: 6
keliru: 5,5 | Itu rata-rata kedua titik tengah. Banyak siswanya belum dihitung.
keliru: 30 | 30 baru jumlah $f \times x$. Bagi dengan 5 siswa.
bahas: $\frac{2 \times 3 + 3 \times 8}{5} = \frac{30}{5} = 6$.
:::

## Jebakan umum | Salah pembagi

:::jebakan
### Membagi dengan banyak kelas
salah: $\bar{x} = \frac{1185}{5}$
benar: $\bar{x} = \frac{1185}{50}$
Pembaginya banyak data, bukan banyak baris.
### Memakai batas bawah sebagai wakil
salah: Kelas 11–20 diwakili 11
benar: Kelas 11–20 diwakili 15,5
Kalau memakai batas bawah, semua siswa dianggap lebih cepat dari kenyataannya.
:::

## Cek | Uji pemahamanmu

:::cek
Kelas 10–14 berisi 4 data dan kelas 15–19 berisi 6 data. Perkiraan rata-ratanya adalah …

- [ ] 14,5
- [ ] 14
- [x] 15
- [ ] 17

Petunjuk: Titik tengahnya 12 dan 17.
Pembahasan: $\frac{4 \times 12 + 6 \times 17}{10} = \frac{150}{10} = 15$. Angka 14,5 muncul kalau frekuensinya diabaikan.
:::

:::cek
Rata-rata dari tabel kelompok disebut perkiraan karena …

- [ ] jumlah datanya tidak diketahui
- [x] nilai asli di dalam kelas diganti titik tengahnya
- [ ] frekuensinya dibulatkan
- [ ] kelasnya selalu terlalu lebar

Petunjuk: Apa yang hilang saat data dikelompokkan?
Pembahasan: Jumlah data dan frekuensinya tetap tepat. Yang hilang hanya nilai asli setiap data.
:::

:::cek
Semua frekuensi di sebuah tabel digandakan. Rata-ratanya …

- [ ] menjadi dua kali
- [ ] menjadi setengahnya
- [ ] bertambah 2
- [x] tetap sama

Petunjuk: Pembilang dan penyebutnya sama-sama berubah.
Pembahasan: Jumlah $f \times x$ dan jumlah $f$ sama-sama menjadi dua kali, jadi hasil baginya tetap.
:::
