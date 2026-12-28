---
judul: Frekuensi Relatif dan Harapan
soal: 5, 12, 17
ringkas: Sepuluh lemparan bisa mengejutkan. Sepuluh ribu lemparan hampir selalu kembali ke peluangnya.
pola: matematika
sampul: gambar/koin-melayang.webp
skrip: peluang
---

## Teka-teki | Apakah koin ini curang?

![Dua koin berputar di udara di atas meja yang penuh koin](gambar/koin-melayang.webp)

Sebuah koin dilempar 10 kali. Sisi angka muncul 7 kali, padahal peluangnya $\frac12$.

:::tebak curang
Apa yang bisa disimpulkan?
- Koinnya pasti curang
- * Belum bisa disimpulkan
- Lemparan berikutnya pasti gambar
terbukti: Sepuluh lemparan terlalu sedikit untuk menilai koin.
meleset: Belum bisa disimpulkan. Dengan 10 lemparan saja, hasil seperti itu masih sering terjadi pada koin yang adil.
:::

## Cari polanya | Lempar lebih banyak

:::alat lempar-koin Dari 10 sampai 10.000 lemparan
Garis hijau putus-putus menunjukkan peluangnya, 0,5.
misi: jauh | Lempar 10 kali sampai hasilnya meleset paling sedikit 0,2. Tekan Ulang kalau belum
misi: dekat | Dengan paling sedikit 2.000 lemparan, buat frekuensi relatifnya antara 0,49 dan 0,51
:::

## Kenapa begitu | Kelebihannya tenggelam

Koin tidak punya ingatan, jadi ia tidak berusaha menyeimbangkan hasilnya. Selisih beberapa lemparan di awal tetap ada, tetapi menjadi sangat kecil dibanding ribuan lemparan sesudahnya.

## Rumus dan syaratnya | Dari percobaan dan untuk percobaan

:::rumus Frekuensi relatif
$$\text{frekuensi relatif} = \frac{\text{banyak kemunculan}}{\text{banyak percobaan}}$$
:::

:::rumus Frekuensi harapan
$$F_h = n \times P(A)$$

$n$ adalah banyak percobaan. $P(A)$ boleh dari perhitungan, boleh juga dari frekuensi relatif percobaan yang cukup banyak.
:::

Frekuensi harapan adalah perkiraan, bukan janji. Hasil sebenarnya biasanya di sekitar angka itu.

## Contoh bertahap | Dadu dan benih

:::bertahap
### Paku payung
Paku payung dijatuhkan 40 kali, dan 26 kali ujungnya menghadap ke atas. Perkirakan peluangnya.
1. Peluangnya tidak bisa dihitung dari bentuknya, jadi pakai hasil percobaan.
2. Frekuensi relatifnya $\frac{26}{40} = 0,65$.
3. Peluang ujungnya ke atas kira-kira 0,65.
### Dua dadu 360 kali
Berapa kali diharapkan muncul jumlah 4?
1. Banyak cara mendapat jumlah 4 adalah [[3]] dari 36.
2. Peluangnya 1 dari [[12]].
3. $F_h = 360 : 12 =$ [[30]] kali.
### Benih padi
Dari 250 benih yang diuji, 215 tumbuh. Petani menanam 1.200 benih yang sama. Berapa benih yang diharapkan tumbuh?
jawab: 1.032|1032
satuan: benih
keliru: 215 | 215 adalah hasil ujinya, bukan untuk 1.200 benih.
keliru: 1.165 | Yang tidak tumbuh bukan 35 benih, tetapi 14% dari semuanya.
bahas: Frekuensi relatifnya $\frac{215}{250} = 0,86$, jadi $F_h = 1200 \times 0,86 = 1032$.
:::

## Jebakan umum | Merasa sudah gilirannya

:::jebakan
### Menunggu giliran
salah: Sudah lima kali gambar, jadi lemparan berikutnya pasti angka
benar: Peluangnya tetap $\frac12$
Koin tidak tahu hasil lemparan sebelumnya.
### Harapan dikira kepastian
salah: Dadu dilempar 60 kali, jadi angka 6 pasti muncul 10 kali
benar: Angka 6 diharapkan muncul sekitar 10 kali
:::

## Cek | Uji pemahamanmu

:::cek
Sebuah dadu dilempar 90 kali. Frekuensi harapan muncul angka lebih dari 4 adalah …

- [ ] 15
- [x] 30
- [ ] 45
- [ ] 60

Petunjuk: Angka yang lebih dari 4 ada dua.
Pembahasan: Peluangnya $\frac26 = \frac13$, jadi $90 \times \frac13 = 30$. Angka 15 hanya untuk satu mata dadu.
:::

:::cek
Seorang pemain memasukkan 36 dari 48 tembakan bebas. Dari 20 tembakan berikutnya, ia diharapkan memasukkan sekitar …

- [ ] 12
- [ ] 16
- [ ] 18
- [x] 15

Petunjuk: Cari frekuensi relatifnya dulu.
Pembahasan: $\frac{36}{48} = 0,75$, jadi $20 \times 0,75 = 15$.
:::

:::cek
Dua siswa memperkirakan peluang sebuah tutup botol jatuh terbuka. Ani mencoba 20 kali, Budi 500 kali. Perkiraan yang lebih bisa dipercaya adalah milik …

- [x] Budi, karena percobaannya lebih banyak
- [ ] Ani, karena lebih cepat selesai
- [ ] keduanya sama, karena tutup botolnya sama
- [ ] yang hasilnya lebih dekat ke 0,5

Petunjuk: Ingat grafik lemparan koin.
Pembahasan: Makin banyak percobaan, makin kecil pengaruh kebetulan. Peluang tutup botol tidak harus 0,5.
:::
