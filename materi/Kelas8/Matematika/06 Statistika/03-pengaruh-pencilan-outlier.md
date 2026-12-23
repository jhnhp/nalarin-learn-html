---
judul: Saat Satu Data Jauh Sendiri
soal: 14, 18
ringkas: Satu angka yang sangat besar bisa menarik rata-rata sampai tidak mewakili siapa pun. Median hampir tidak terganggu.
pola: matematika
sampul: gambar/rumah-besar.webp
skrip: data
---
## Teka-teki | Satu rumah makin mahal

![Enam rumah kecil di tepi jalan dan satu rumah besar bertingkat tiga](gambar/rumah-besar.webp)

Enam rumah di jalan ini harganya hampir sama. Satu rumah jauh lebih mahal.

:::tebak naik
Harga rumah besar itu naik lagi menjadi dua kali lipat. Harga enam rumah lain tetap. Apa yang terjadi pada ketujuh harga itu?
- Mean dan median naik
- * Mean naik, median tetap
- Keduanya tetap
terbukti: Jumlah harganya bertambah, jadi mean naik. Rumah di urutan tengah tetap rumah yang sama.
meleset: Jumlah harganya bertambah, jadi mean naik. Urutannya tidak berubah, jadi rumah di tengah tetap sama.
:::

## Cari polanya | Geser satu gaji

:::alat gaji Tujuh gaji
Geser gaji orang ketujuh, titik jingga. Perhatikan segitiga mean dan garis median. Angkanya rekaan.
misi: sama | Buat mean dan median sama
misi: lewat | Buat mean lebih besar daripada enam gaji lainnya
:::

## Kenapa begitu | Mean menghitung jarak, median menghitung urutan

:::svg gambar/mean-tertarik.svg
Data terbesar menjauh dari 8 ke 36. Mean ikut tertarik, median tidak.
:::

Di papan jungkat-jungkit, beban yang jauh punya pengaruh besar. Median hanya melihat siapa yang berada di urutan tengah.

## Rumus dan syaratnya | Pilih ukuran yang cocok

:::definisi Pencilan
Data yang letaknya jauh dari kebanyakan data lain. Bisa jauh lebih besar atau jauh lebih kecil.
:::

| Datamu | Ukuran yang cocok |
|---|---|
| Angka tanpa pencilan | Mean |
| Angka dengan pencilan | Median |
| Kategori, misalnya warna | Modus |

Pencilan jangan langsung dibuang. Periksa dulu apakah itu salah catat atau memang kejadian sungguhan.

:::info Catatan buku
Halaman 270 menyebut rata-rata sebagai ukuran pemusatan yang paling baik. Itu bergantung pada datanya. Kalau ada pencilan, median biasanya lebih mewakili.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Ada pencilan
Waktu lari lima anak (detik): 14, 15, 15, 16, 40. Anak terakhir berhenti mengikat tali sepatu. Berapa mean dan mediannya?
1. Mean: $100 : 5 = 20$ detik.
2. Median: data ke-3, yaitu 15 detik.
3. Empat dari lima anak lebih cepat dari 20 detik. Median lebih mewakili mereka.
### Tanpa pencilan
Hitung lagi tanpa waktu 40 detik.
1. Jumlah empat waktu: $14 + 15 + 15 + 16 =$ [[60]]
2. Mean: $60 : 4 =$ [[15]] detik.
3. Mediannya [[15]] detik. Mean turun 5 detik, mediannya tidak berubah.
### Giliranmu
Harga enam rumah (juta rupiah): 300, 320, 350, 380, 400, 2.450. Berapa harga yang paling mewakili rumah di sana?
jawab: 365
satuan: juta rupiah
keliru: 700 | Itu mean. Lima dari enam rumah harganya jauh di bawah 700 juta.
keliru: 350 | Datanya ada enam, jadi ada dua data di tengah.
keliru: 380 | Datanya ada enam, jadi ada dua data di tengah.
bahas: Harga 2.450 juta adalah pencilan, jadi pakai median: $(350 + 380) : 2 = 365$ juta rupiah.
:::

## Jebakan umum | Rata-rata bukan "kebanyakan orang"

:::jebakan
### Mengira separuh orang di atas rata-rata
salah: Rata-rata gaji 10 juta berarti separuh karyawan bergaji di atas 10 juta
benar: Median gaji 10 juta berarti paling sedikit separuh karyawan bergaji 10 juta atau lebih
Mean tidak menjamin berapa orang yang ada di atasnya.
### Pencilan pasti besar
salah: Pada data 2, 41, 43, 44, 45 tidak ada pencilan
benar: Pada data 2, 41, 43, 44, 45, pencilannya 2
Pencilan yang kecil menarik mean ke bawah.
:::

## Cek | Uji pemahamanmu

:::cek
Data 10, 12, 12, 13, 14 salah ketik. Angka 14 tertulis 140. Apa akibatnya?

- [ ] Mean, median, dan modus naik
- [x] Mean naik, median dan modus tetap
- [ ] Median naik, mean dan modus tetap
- [ ] Mean dan median naik, modus tetap

Petunjuk: Apakah data yang di tengah berubah?
Pembahasan: Data di tengah tetap 12 dan yang paling sering tetap 12. Hanya jumlahnya yang bertambah, jadi hanya mean yang naik.
:::

:::cek
Waktu perjalanan ke sekolah selama tujuh hari (menit): 18, 20, 21, 19, 22, 20, 65. Satu hari jalannya banjir. Berapa lama biasanya perjalanan itu?

- [ ] Sekitar 26 menit, karena semua hari dihitung
- [ ] 65 menit, karena itu yang terlama
- [ ] 47 menit, selisih terlama dan tercepat
- [x] 20 menit, karena mediannya tidak tertarik hari banjir

Petunjuk: Cari pencilannya, lalu pilih ukuran yang tidak mudah tertarik.
Pembahasan: Urutannya 18, 19, 20, 20, 21, 22, 65, jadi mediannya 20 menit. Mean sekitar 26 menit lebih lama daripada enam hari lainnya.
:::

:::cek
Untuk data 3, 48, 50, 51, 53, pernyataan yang benar adalah …

- [ ] Pencilannya 53, dan mean lebih besar daripada median
- [ ] Tidak ada pencilan, karena tidak ada data yang sangat besar
- [x] Pencilannya 3, dan mean lebih kecil daripada median
- [ ] Pencilannya 3, tetapi mean dan median sama

Petunjuk: Bandingkan mean dengan data ke-3.
Pembahasan: Mean $205 : 5 = 41$ dan mediannya 50. Angka 3 menarik mean ke bawah.
:::
