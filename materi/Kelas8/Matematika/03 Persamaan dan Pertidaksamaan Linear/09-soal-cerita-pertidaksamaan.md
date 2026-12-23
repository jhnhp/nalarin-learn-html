---
judul: Soal Cerita dengan Pertidaksamaan
soal: 12, 13, 14, 16, 18, 20
ringkas: Berapa kali perahu harus menyeberang? Hasil hitungnya 5,75, tetapi jawabannya bukan 5,75.
pola: matematika
sampul: gambar/buka-perahu.webp
skrip: persamaan
---
## Teka-teki | Berapa kali menyeberang?

![Lima anak berbaris di dermaga kayu di samping perahu yang masih kosong](gambar/buka-perahu.webp)

Rombongannya 23 anak. Perahu ini memuat 4 anak sekali jalan.

:::tebak kali
Paling sedikit berapa kali perahunya harus jalan?
- 5 kali
- 5,75 kali
- * 6 kali
terbukti: Lima kali jalan baru membawa 20 anak. Tiga anak lagi butuh satu perjalanan.
meleset: Lima kali jalan baru membawa 20 anak, dan perahu tidak bisa jalan 0,75 kali. Jadi perlu 6 kali.
:::

## Cari polanya | Ubah jumlah penumpangnya

:::alat perahu Menyeberang
Satu perahu di gambar berarti satu kali jalan.
misi: penuh | Buat semua perahunya penuh, paling sedikit 3 kali jalan
misi: sendiri | Buat perjalanan terakhir hanya membawa 1 anak
:::

## Kenapa begitu | Bulatkan ke dalam arsiran

:::svg gambar/arah-bulat.svg
Jawabannya bilangan bulat pertama di dalam daerah arsiran.
:::

Untuk perahu, $4k \ge 23$ menghasilkan $k \ge 5,75$. Bilangan bulat pertamanya 6.

## Rumus dan syaratnya | Tanda menentukan arahnya

| Yang ditanyakan | Contoh hasil hitung | Jawaban bulat |
|---|---|---|
| paling sedikit | $k \ge 5,75$ | naik menjadi 6 |
| paling banyak | $k \le 5,75$ | turun menjadi 5 |

:::info Kalau hasil hitungnya sudah bulat
$k \ge 6$ berarti paling sedikit 6. Tetapi $k > 6$ berarti paling sedikit 7, karena 6 tidak ikut.
:::

## Contoh bertahap | Dari melihat sampai bisa sendiri

:::bertahap
### Paling banyak
Uangmu 45 ribu rupiah. Harga semangkuk bakso 7 ribu rupiah. Paling banyak berapa mangkuk yang bisa dibeli?
1. Dalam ribu rupiah: $7b \le 45$
2. $b \le 6,43$, jadi bilangan bulat terbesarnya 6.
3. Periksa: 6 mangkuk 42 ribu, sedangkan 7 mangkuk 49 ribu. Paling banyak 6 mangkuk.
### Lebih dari
Kelasmu ingin mengumpulkan **lebih dari** 150 botol bekas. Setiap minggu terkumpul 8 botol. Paling sedikit berapa minggu?
1. $8m > 150$, jadi $m > 18,75$
2. Bilangan bulat terkecilnya [[19]]
3. Periksa: 18 minggu baru [[144]] botol, sedangkan 19 minggu [[152]] botol.
### Giliranmu
Tanpa kartu anggota, sekali berenang 15 ribu rupiah. Dengan kartu anggota seharga 60 ribu rupiah, sekali berenang 9 ribu rupiah. Paling sedikit berapa kali berenang supaya kartu anggota lebih murah?
jawab: 11
satuan: kali
keliru: 10 | Untuk 10 kali, biayanya sama-sama 150 ribu rupiah. Belum lebih murah.
keliru: 4 | Dengan kartu anggota kamu tetap membayar 9 ribu rupiah setiap kali berenang.
bahas: $60 + 9k < 15k$, lalu $60 < 6k$, jadi $k > 10$. Paling sedikit 11 kali.
:::

## Jebakan umum | Jangan langsung membulatkan

:::jebakan
### Dibulatkan seperti biasa
salah: $k \ge 7,2$, jadi paling sedikit 7
benar: $k \ge 7,2$, jadi paling sedikit 8
Bilangan 7 kurang dari 7,2, jadi tidak memenuhi.
### Biaya tetap terlupa
salah: Uang 50, ongkos kirim 8, harga satuan 6: beli $50 : 6$, dapat 8
benar: Uang 50, ongkos kirim 8, harga satuan 6: beli $(50 - 8) : 6 = 7$
Kurangi dulu bagian yang tetap, baru dibagi.
:::

## Cek | Uji pemahamanmu

:::cek
Satu kardus memuat paling banyak 12 botol. Untuk 100 botol diperlukan paling sedikit …

- [ ] 8 kardus
- [x] 9 kardus
- [ ] 10 kardus
- [ ] 12 kardus

Petunjuk: Berapa botol yang termuat di 8 kardus?
Pembahasan: $12k \ge 100$, jadi $k \ge 8,33$. Delapan kardus baru memuat 96 botol, jadi perlu 9.
:::

:::cek
Setiap gantungan kunci memakai tali 35 cm. Dari tali 500 cm bisa dibuat paling banyak …

- [ ] 15 gantungan
- [ ] 14,3 gantungan
- [ ] 13 gantungan
- [x] 14 gantungan

Petunjuk: Hasil baginya tidak bulat. Ke arah mana dibulatkan?
Pembahasan: $35g \le 500$, jadi $g \le 14,29$. Untuk 15 gantungan perlu 525 cm, jadi paling banyak 14.
:::

:::cek
Tiga kali sebuah bilangan bulat ditambah 5 hasilnya tidak lebih dari 30. Bilangan terbesar yang memenuhi adalah …

- [x] 8
- [ ] 9
- [ ] 10
- [ ] 11

Petunjuk: Tidak lebih dari 30 berarti 30 masih boleh.
Pembahasan: $3n + 5 \le 30$, jadi $3n \le 25$ dan $n \le 8,33$. Bilangan bulat terbesarnya 8.
:::
