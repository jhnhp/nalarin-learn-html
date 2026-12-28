---
judul: Tumbuh dan Meluruh
soal: 9, 10, 17, 18, 19
ringkas: Bakteri, tabungan, dan motor bekas memakai rumus yang sama. Yang berbeda hanya pengalinya.
pola: matematika
sampul: gambar/cawan-bakteri.webp
skrip: pangkat
---

## Teka-teki | Lima bakteri di piring

![Empat cawan petri dengan titik koloni yang makin banyak](gambar/cawan-bakteri.webp)

Di sisa makanan ada 5 bakteri. Setiap 20 menit, masing-masing membelah menjadi dua.

:::tanya
Kapan jumlahnya pertama kali melewati 500?
:::

## Cari polanya | Hitung pembelahannya dulu

:::alat koloni Biarkan membelah
Mulai dari 5 bakteri. Setiap titik adalah satu bakteri.
misi: delapan | Cari waktu saat jumlahnya 8 kali semula
misi: limaratus | Cari waktu pertama kali jumlahnya lebih dari 500
:::

Pangkatnya bukan menit, melainkan **banyak pembelahan**. Dalam 60 menit ada $60 : 20 = 3$ pembelahan, jadi jumlahnya $5 \times 2^3 = 40$.

## Kenapa begitu | Persen menjadi pengali

Barang yang nilainya susut 15% masih tersisa 85%. Jadi nilai barunya nilai lama **dikali 0,85**. Yang naik 20% menjadi 120%, jadi dikali 1,2.

:::alat nilai Naik atau turun sekian persen
Nilai awalnya 100.
misi: setengah | Dengan susut 15% per tahun, cari tahun pertama nilainya kurang dari setengah
misi: dua | Dengan kenaikan 20% per tahun, cari tahun pertama nilainya lebih dari dua kali lipat
:::

## Rumus dan syaratnya | Satu rumus untuk keduanya

:::rumus Pertumbuhan dan peluruhan
$$N = N_0 (1 + p)^n$$
$$N = N_0 (1 - p)^n$$

$N_0$ nilai awal, $p$ perubahan setiap periode dalam desimal, dan $n$ banyak periode. Yang atas untuk tumbuh, yang bawah untuk meluruh.
:::

## Contoh bertahap | Tentukan pengali dan periodenya

:::bertahap
### Laptop bekas
Laptop seharga Rp8.000.000 susut 25% setiap tahun. Berapa nilainya setelah 3 tahun?
1. Setiap tahun tersisa 75%, jadi pengalinya 0,75.
2. Setelah 3 tahun: $8.000.000 \times 0,75^3 = 8.000.000 \times 0,421875$.
3. Nilainya Rp3.375.000.
### Kaca film
Setiap lapis kaca film meneruskan 70% cahaya. Berapa lapis paling sedikit supaya cahaya yang lolos kurang dari 30%?
1. Setelah 2 lapis, yang lolos $0,7^2 =$ [[0,49]].
2. Setelah 3 lapis, yang lolos [[0,343]].
3. Setelah 4 lapis, yang lolos 0,2401. Jadi perlu [[4]] lapis.
### Ragi roti
Sebanyak 300 sel ragi menjadi dua kali lipat setiap 90 menit. Berapa selnya setelah 6 jam?
jawab: 4800
satuan: sel
keliru: 2400 | 6 jam berisi 4 periode, bukan 3.
keliru: 19200 | 6 jam bukan 6 periode. Setiap periode 90 menit.
bahas: $360 : 90 = 4$ periode, jadi $300 \times 2^4 = 4.800$ sel.
:::

:::nyata
### Tabungan
ikon: bank
Uang Rp2.000.000 dengan bunga 5% per tahun yang tidak diambil menjadi $2.000.000 \times 1,05^2 =$ Rp2.205.000 setelah 2 tahun. Bunga tahun kedua dihitung dari uang yang sudah bertambah.
### Batas waktu makanan
ikon: jam
Dalam 2 jam, bakteri yang membelah setiap 20 menit sudah menjadi 64 kali semula. Karena itu makanan matang tidak boleh lama dibiarkan di suhu ruang.
:::

## Jebakan umum | Persen dan waktu

:::jebakan
### Susutnya dikira tetap
salah: Susut 10% selama 5 tahun berarti tersisa 50%
benar: Tersisa $0,9^5$, kira-kira 59%
Setiap tahun, 10%-nya dihitung dari nilai yang sudah lebih kecil.
### Persennya dijadikan pengali
salah: Susut 30%, jadi dikali 0,3
benar: Susut 30%, jadi dikali 0,7
:::

## Cek | Uji pemahamanmu

:::cek
Harga sewa naik 8% setiap tahun. Pengalinya setiap tahun adalah …

- [ ] 0,08
- [x] 1,08
- [ ] 0,92
- [ ] 1,8

Petunjuk: Harga barunya 108% dari harga lama.
Pembahasan: $1 + 0,08 = 1,08$.
:::

:::cek
Zat 160 gram tersisa setengahnya setiap 3 hari. Setelah 12 hari tersisa …

- [ ] 40 gram
- [ ] 20 gram
- [x] 10 gram
- [ ] 5 gram

Petunjuk: Hitung dulu ada berapa kali 3 hari.
Pembahasan: Ada 4 periode, jadi $160 \times \left(\frac12\right)^4 = 10$ gram.
:::

:::cek
Kadar suatu zat 500 mg dan tersisa 60% setiap jam. Kadarnya pertama kali di bawah 70 mg setelah …

- [ ] 2 jam
- [ ] 3 jam
- [ ] 5 jam
- [x] 4 jam

Petunjuk: Kalikan 0,6 berulang-ulang dan catat setiap jamnya.
Pembahasan: Urutannya 300, 180, 108, lalu 64,8 mg. Jadi setelah 4 jam.
:::
