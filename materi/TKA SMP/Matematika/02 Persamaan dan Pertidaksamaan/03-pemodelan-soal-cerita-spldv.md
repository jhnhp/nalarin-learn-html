---
judul: Dari Cerita ke Persamaan
soal: 2, 5, 8, 11, 12, 13, 15, 16, 17, 18, 19 | 3, 6, 8, 10, 13, 15, 16, 17, 18, 19, 20 | 6, 9, 10, 13, 14, 16, 17, 18, 19, 20
ringkas: Lebih dari separuh soal bab ini berbentuk cerita. Hitungannya pendek, asal kalimatnya sudah menjadi persamaan yang benar.
pola: tka
skrip: persamaan
lama: latihan-dan-kuis-smp-02
---
## Peta konsep | Terjemahkan kalimat demi kalimat

:::alur Empat langkah untuk semua cerita
Misalkan yang belum diketahui dengan huruf, lengkap dengan satuannya
**Ubah tiap kalimat menjadi satu persamaan atau pertidaksamaan**
Selesaikan
Baca lagi pertanyaannya, lalu periksa jawabannya di cerita
:::

| Cerita | Kalimat matematikanya |
|---|---|
| Umur 5 tahun lagi, atau 5 tahun lalu | **Setiap** orang ditambah 5, atau dikurangi 5 |
| Kepala dan kaki, atau tiket dua harga | Satu persamaan untuk [banyaknya](/Kelas9/Matematika/01 Sistem Persamaan Linear Dua Variabel#pemodelan-soal-cerita-spldv), satu untuk jumlah nilainya |
| Biaya tetap dan biaya per satuan | biaya tetap ditambah $n$ kali biaya per satuan |
| "Lebih hemat" atau "sudah melebihi" | [Pertidaksamaan](/Kelas8/Matematika/03 Persamaan dan Pertidaksamaan Linear#pemodelan-soal-cerita-plsv-ptlsv) antara dua biaya |
| Rata-rata 4 nilai paling sedikit 75 | Jumlahnya paling sedikit $4 \times 75$ |

## Bedah contoh soal | Berapa mobil, berapa motor?

Di tempat parkir ada 24 kendaraan, dan jumlah rodanya 66. Ganti motor dengan mobil satu per satu.

:::alat parkir Kendaraan tetap, roda berubah
Setiap kali satu motor diganti mobil, jumlah rodanya bertambah berapa?
misi: tepat | Buat jumlah rodanya tepat 66
misi: motor | Cari jumlah roda paling sedikit yang mungkin untuk 24 kendaraan
:::

Kalau semuanya motor, rodanya $24 \times 2 = 48$. Kurangnya $66 - 48 = 18$, dan tiap mobil menambah 2 roda. Jadi ada $18 : 2 = 9$ mobil. Cara ini sama dengan eliminasi, dan sering lebih cepat.

:::bertahap
### Umur dulu dan nanti
Empat tahun lalu umur Paman 5 kali umur Sari. Enam tahun lagi umur Paman sama dengan 2 kali umur Sari ditambah 5 tahun. Berapa umur Sari sekarang?
1. Misalkan umur **sekarang**: Paman $p$ tahun dan Sari $s$ tahun.
2. Empat tahun lalu: $p - 4 = 5(s - 4)$, jadi $p = 5s - 16$.
3. Enam tahun lagi: $p + 6 = 2(s + 6) + 5$, jadi $p = 2s + 11$.
4. Samakan: $5s - 16 = 2s + 11$, jadi $3s = 27$ dan $s = 9$. Umur Sari sekarang 9 tahun.
### Kapan langganan lebih hemat?
Menyewa film Rp10.000 per judul. Dengan langganan, bayar Rp90.000 sebulan lalu Rp4.000 per judul. Paling sedikit berapa judul supaya langganan lebih hemat?
1. Misalkan $n$ banyak judul. Langganan lebih hemat berarti $90.000 + 4.000n < 10.000n$.
2. Kurangi kedua sisi dengan $4.000n$: 90.000 lebih kecil daripada [[6.000|6000]] kali $n$.
3. Jadi $n$ harus lebih dari [[15]].
4. Pada judul ke-15 biayanya masih sama, jadi paling sedikit [[16]] judul.
### Patungan sewa lapangan
Sewa lapangan Rp600.000 dibagi rata kepada semua peserta. Tiap peserta juga membayar minum Rp12.000. Supaya setiap orang membayar tidak lebih dari Rp52.000, paling sedikit berapa pesertanya?
jawab: 15
satuan: orang
keliru: 12 | Uang minum belum kamu kurangkan. Untuk sewa, tiap orang hanya boleh menanggung Rp40.000.
keliru: 50 | Kamu membagi dengan uang minum. Bagi dengan sisa jatah tiap orang setelah membayar minum.
bahas: Jatah sewa tiap orang paling banyak $52.000 - 12.000 = 40.000$. Pesertanya paling sedikit $600.000 : 40.000 = 15$ orang.
:::

:::contoh Dua harga yang belum diketahui
Empat mangkuk bakso dan 3 gelas es teh seharga Rp75.000. Dua mangkuk bakso dan 5 gelas es teh seharga Rp55.000. Cukupkah Rp100.000 untuk 5 bakso dan 4 es teh?
1. Dalam ribuan rupiah: $4b + 3t = 75$ dan $2b + 5t = 55$.
2. Kalikan persamaan kedua dengan 2: $4b + 10t = 110$. Kurangkan yang pertama: $7t = 35$, jadi $t = 5$.
3. Masukkan ke persamaan pertama: $4b = 60$, jadi $b = 15$.
4. Harga pesanannya $5 \times 15 + 4 \times 5 = 95$, yaitu Rp95.000.
Jawaban: Cukup, sisanya Rp5.000
:::

:::contoh Mengejar poin
Sebuah tim punya 27 poin dengan 8 pertandingan tersisa. Menang bernilai 3 dan seri bernilai 1. Kalau tim itu tidak pernah kalah lagi, paling sedikit berapa kemenangan untuk mencapai 45 poin?
1. Misalkan menang $w$ kali, jadi seri $8 - w$ kali.
2. Poin akhirnya $27 + 3w + (8 - w) = 35 + 2w$.
3. $35 + 2w \ge 45$, jadi $w \ge 5$.
Jawaban: 5 kemenangan
:::

## Jebakan umum | Persamaannya benar, jawabannya belum

:::jebakan
### Hanya satu orang yang bertambah umur
salah: Umur mereka berdua 40 tahun, jadi 5 tahun lagi jumlahnya 45 tahun
benar: Lima tahun lagi jumlahnya 50 tahun
Keduanya bertambah 5 tahun.
### Membulatkan ke arah yang salah
salah: Uangnya cukup untuk 12,6 km, jadi dibulatkan menjadi 13 km
benar: Paling jauh 12 km
"Paling banyak" dibulatkan ke bawah, "paling sedikit" dibulatkan ke atas.
### Sama hematnya belum lebih hemat
salah: Kedua biaya sama di $n = 15$, jadi jawabannya 15
benar: Lebih hemat baru terjadi di $n = 16$
Bedakan "sama" dengan "lebih hemat", dan "mencapai" dengan "melebihi".
:::

## Latihan berwaktu | Tiga soal, 7,5 menit

:::cek
Suhu dalam Fahrenheit adalah $F = \frac95 C + 32$. Pada suhu berapa angka di kedua termometer itu sama?
- [ ] $-32$°C
- [ ] $0$°C
- [x] $-40$°C
- [ ] $40$°C
Petunjuk: Ganti $F$ dengan $C$, lalu selesaikan.
Pembahasan: $C = \frac95 C + 32$, jadi $-\frac45 C = 32$ dan $C = -40$. Pada $-40$°C, termometer Fahrenheit juga menunjuk $-40$.
:::

:::cek
Tabungan Tio Rp300.000 dan bertambah Rp20.000 tiap minggu. Tabungan Nia Rp150.000 dan bertambah Rp35.000 tiap minggu. Berapa tabungan masing-masing saat jumlahnya sama?
- [x] Rp500.000
- [ ] Rp450.000
- [ ] Rp350.000
- [ ] Rp1.000.000
Petunjuk: Cari dulu minggu ke berapa keduanya sama. Selisihnya berkurang berapa tiap minggu?
Pembahasan: Selisih 150.000 berkurang 15.000 tiap minggu, jadi sama setelah 10 minggu. Tabungannya $300.000 + 10 \times 20.000 = 500.000$ rupiah.
:::

:::cek
Pedagang membeli 30 kg salak seharga Rp360.000, tetapi 4 kg busuk. Ia ingin untung paling sedikit Rp90.000, dan harga per kg harus kelipatan Rp500. Berapa harga jual terendahnya?
- [ ] Rp15.000
- [x] Rp17.500
- [ ] Rp17.000
- [ ] Rp18.000
Petunjuk: Berapa kilogram yang benar-benar bisa dijual?
Pembahasan: Uang yang harus didapat $360.000 + 90.000 = 450.000$ dari 26 kg. Harga $26 \times 17.000 = 442.000$ belum cukup, sedangkan $26 \times 17.500 = 455.000$ sudah cukup.
:::
